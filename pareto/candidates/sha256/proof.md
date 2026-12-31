# SHA-256 `R=40` `K86_128x512` `C=48` `v13d` (`M=56928`, `MAC=5490000000000`, `P1SC`-Free Direct Ledger, `mem=20`, `adv=9`)

## Summary & Security Domain
- **Bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total=700763332659315668920355855457760301`, **`time_log2=103.179936289189`**, `preprocessing_log2=100.151108222993`, `P2_log2=102.991362881957`, `memory_log2_bytes=20`, `nonuniform_advice_log2_bytes=9`, `success_probability=0.39`.
- **Domain:** Two distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40R SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins. Phase-1: ChaCha20-CTR + `B=1` `128b` Kreyvium (`(w14&0x1FFu)==0x1EAu`); Phase-2: counter-distinct `B_0` (`b0.w[14]=0x80000000u`, `(w14&0x1FFu)==0x000u`).
- **Engine (`r40_v13d_sp_c48.c`):** `220424 B`, `3729 lines`, sha256 `9495ca6493e14d16fef4e96108fe06bb1e06703322aba28056a469b69e4925bf`, `plain_static=0` (0 plain static function defs), `static inline`: `79` occurrences / `76` function defs (`0` fwd decls; 3 occurrences in `#define ALWAYS_INLINE`), `ALWAYS_INLINE`: `102` occurrences / `97` defs (5 in `#ifndef`/`#define`), `noinline`: `38` occurrences / `36` defs (`2` fwd decls at `C:1181`, `C:1778`), `extern` keyword: `0` (`4` external-linkage defs: `r40_v12_c48_attack`, `g_r40_out_m0`, `g_r40_out_m1`, `g_r40_found`), `0` signed variables, `nm -u` EMPTY, `0` warnings (`-Wall -Wextra -Werror`).
- **Step-0 real `W[17..25]` expansion (`WE`) & `18,432`-core panel:** Disjoint real-code `P1`-emitted witness check passed with `bad_s1=0, bad0=0`: `P1A` (`2^39`) `2045.00+/-45.22`, `P1B` (`2^38`) `2050.00+/-64.03`, `P2_FULL_ML_WEXP` (`2^37`) `2004.00+/-89.53`. Fresh disjoint `18,432`-core `#include`-bound `panel18k_v12_realcode.csv` (`base_ci=600000, stride=8192, seed=0x20261231d1000000ULL`, sha256 `62df38ea70bbeb721a81fe35f67b330899e88414f74d1f61307dc0af66fa30da`, `holdout_nonce=null`, zero retuning after split): `tot_bad_s1=0`, `tot_bad0=0`, `tot_h26=589311`, `tot_f25=73245`, `f25/h26=0.124289`, `mean*2^39=2046.22+/-5.97`, `fano=5.0094`. At `MAC=5490000000000` (`N_P2_SUP=5`), `R2_floor=18.635436` (`panel_288` min; unshipped full CSV sha256 `9eebc5a713f0729beeb5a86f1708103f2a32a955ef3250c4d01e53dd2eb12726`, exhibited 288-value `R2` column sha256 `abf85d21638d02cbb47728cd13c7c36a01db9779c820ea006b79280362ee582d`), `tie_loss=(MC-1)/2^27=8.829e-06`: **Rigorous simultaneous Maurer-Pontil (2009) Thm 4 empirical-Bernstein over fixed a-priori 97-point cap grid `2^(-k/4)` (`k=0..96`, `clip y=min(g,gc)<=g`, union `alpha/97`, `alpha_s=alpha_f=0.0005`, total `alpha=0.001`, ZERO empirical max!) clears `2/2 >= 0.3901`:** `mp97_s=0.394929` (`gc=2.158e-05`), `mp97_f=0.390152` (`gc=3.052e-05`). Range-free `DKW(alpha=0.0005)` reported: `dkw_s=0.390722, dkw_f=0.385526`. (`0.875x` sensitivity: `mp97_s=0.355680, mp97_f=0.351254, dkw_s=0.351789, dkw_f=0.346955`).
- **Truncations & Output (`FOUND_OUT_G`):** `cfc_cap=16` (`K=6.7109e16`, `Pr[>=16]<=4.499e-53`, union `2.264e-36`). `FOUND_OUT_G`: `256*write(ab=7,w=8)+96=851552` + `rd_core_wlo=960` (`found_output_serial_shift` disclosed: emitted 128B+128B message pair written sequentially via `emit_pair_out` into `g_r40_out_m0/m1[128]`).
- **Exact Ledger Summation Check:** `direct_gate_components (14) = 684749014111215675655962048408925517` + `categories (73) = 15481033815561150484166268563439584` + `target_compressions (7722273053648277972538134400 x 69058) = 533284732538842780227538485395200` = **`700763332659315668920355855457760301`** (`time_log2 = 103.179936289189`, `PRE_log2 = 100.151108222993`, `P2_log2 = 102.991362881957`).

## Direct Gate Components (`DC-1` .. `DC-14`)
| ID | Gate Count | C Anchor | Decomposition |
|---|---:|---|---|
| `p1_bool_kreyvium` | `9110242541337341155278348877824` | `C:2835` | FSE-2016 B=1 128b Kreyvium: 2^23 halves/WIN_P1 x (36 init + 1024*4 out)*512 g/step x P1_MULT=513345506956059567 |
| `p1_bool_eq13_bs` | `59981430657366351018940291790929920` | `C:2790` | v13 u4-hoisted HEAD/BR split w1_eq13_b13..b31 (B13_31_BLK=718235196456960; program-enforced guard BEFORE br on b16/17/19/21/23/27/29, rcb=0/1 on b15/19/20/21) + lo_b0..b11 + W[15] K=64 cube hoist (w1_build_oc=17410, w1_oc_delta_w15=6938, amort=7254) + make/delta_p_blk (9996) |
| `p1_bool_p1_caps_inc` | `6214187765032167725177041656891912` | `C:397` | 10 LFSR12_TICK_OK guards (3 XOR + 11 AND/OR(lo12==1) + 1 cached ok-bit = 15 g/tick; hi++(154 g)+bcmp once per 4,095 ticks!) + Phase-1 loop counters |
| `p2_bool_a3a_q6_32b` | `409976904013206860888801280000000000` | `C:3249` | Clean-room MODE=3 C27Z=0 W14_FIXED=1 Gray(qhi): greedy-Wallace eval_lane=31690 g/dr (s1=54, CH=64, 100/100 bit-exact) + hoist=696 g/dr (lin_qlo3_wp=200, hoist_sub3=1646, sflip_w26=80/77/74, r16_k0..4=(808, 731, 650, 569, 488) sum=18352, r16_k5=180, flip_q3..5=0) = 32386 g/dr |
| `p2_bool_ce_w_4b` | `144834516255959266508144640000000000` | `C:3428` | KEY27 Batcher sort(16384)=758783 x CAS(18,27)=159 + 48 x merge(1186,512,P=2048,voff=862)=8480 x ch-aware CAS(19-d,29) (Chernoff-KL avg_drop=2.292, avg_CAS=164.125 g, union<=9.74e-10) |
| `p2_bool_oe_ctrl15` | `13442474476615924658995200000000000` | `C:3460` | Tiled sort (75274 iters) + 48 x clipped/tiled merge (1281 iters) x 127 g + 48 x r40_mrg_prefix_mask xor_span check (607 g/ch) |
| `p2_bool_adj_a32` | `35135463279992601923788800000000000` | `C:3636` | single-pass fixed-index peel6_U16 (499093 g/ch, zero q-indexed mrg_k reads, compile-time R40_MRG_ACTIVE=1698u, lam_p6=0.3109 over 5461.3 keys, cond_FN=1.421e-07, pois=9.618e-07) + barrel_U8 (277637 g/ch) + tblk64_U32 (2046/blk, 0 loops) + a38_eval_one non-TC wrapper (128 g; compress40_reg moved to target_compressions) + delta4/a39 rescan (593*962) |
| `p2_bool_ef_decode` | `7783441599869154377072640000000000` | `C:3495` | Fixed-width delta4 U=4 decode (E=6 u8 esc, 593 B/ch, 149*127+593*322=209869 g/ch) |
| `p1_ctrl_wb_frame_direct` | `7298542611955965123156049845704704` | `C:734` | Exhibited Boolean CALL_RET=599 g/call direct-call/return circuit (incl. 6 cold P1 fiber/bw/eq12 helpers + P1S/P2S_COLD_CR) + b12 pi/fiber muxes + ChaCha20 (61984 g) + krey32_init |
| `p2_ctrl_wb_frame_direct` | `72943159191756958125409227582600` | `C:3701` | Exhibited Boolean CALL_RET=599 g/call direct-call/return circuit + batch(7390) + sw(SW_TOT_G=26228: init=2680+SW_15R_G=20970+setup=2578) + P2S(441) + 5 exact bcmp_p2_*_lt |
| `top_level_dispatcher` | `751141012392672528` | `C:3722` | Entry/coin latch + P1 sort M=56928 env (6000000000) + p1_ef_u RMW (56928r+56952w@ab15) + rd/wr_core_wlo shifts (23245327680) + p1_has_core dedup (R40_P1_DEDUP_CAP=1048576 x M=56928 x 12583317 = 751140151152869376) + p1_store_core (56928 x 12976122 = 738704673216) |
| `preprocessing_path_witness_generation` | `35757934029` | `C:894` | Bottom-up itemized pp_s0_T/pp_carry_compat/pp_parity32/pp_gf_*/pp_build_sheet/preprocess_select_path_and_witness/bind_preproc_sel: 37494551 + 35720439478 = 35757934029 g |
| `p2_out_w_stores_direct` | `36407386080388065272800` | `C:1249` | FOUND_OUT_G: 256*write(ab=7,w=8)+96=851552 + rd_core_wlo (960) = 852512 g/G1 (found_output_serial_shift disclosed) |
| `ud_offline_search_dc16_dedup` | `49447880995383981323059200` | `C:882` | DC-16 conservative 2^64 advice-search envelope (2^64*(64*41882+127)=2^64*2680575 g; 7.1e-11 share); K86_A16_M/K86_E16_M derivation carried as declared nonuniform advice (64 u32 words = 256 B <= adv=9 = 512 B); ud_offline_search_ref is a reduced 2^16 structural stub (g_ud_run_search=0u) |

## `Table SC-1`: Signed-32b Comparison, Macro Evaluation, & `DC-16` Advice-Envelope Closure
- `r40_v13d_sp_c48.c` contains **`0` signed integer variables** (`grep` verified: zero `int`, `int8/16/32/64_t`, `signed`, `short`, `long`, `char`, `float`, or `double` type tokens). All loop bounds, counters, masks, and `bcmp_*_lt` helpers are strictly unsigned (`u8`/`u16`/`u32`/`u64`/`b1`). Linkage: `plain_static=0` (0 plain static function defs), `79` `static inline` occurrences / `76` defs, `102` `ALWAYS_INLINE` occurrences / `97` defs, `38` `noinline` occurrences / `36` defs (`2` fwd decls at `C:1181`, `C:1778`), `0` `extern` keyword (`4` external-linkage defs: `r40_v12_c48_attack`, `g_r40_out_m0`, `g_r40_out_m1`, `g_r40_found`).
- **Macro evaluation note:** `R40_BAR_CPY1`, `R40_BAR_MUX1`, and `R40_BAR_TAG1` evaluate `(i)` 3x and are called solely with constant `(i)+0u..7u`; non-trivial macros (`R40_SD`, `R40_SM_M`) bind arguments to locals once.
- `DC-16` (`C:882`): billed conservatively over a `2^64` envelope (`49447880995383981323059200 g`, `7.06e-11` share); the derivation of `K86_A16_M`/`K86_E16_M` (`0x9e3ec10c`/`0xe1796865`) is carried as declared nonuniform advice (`64` `u32` words = `256 B <= adv=9 = 512 B`); `ud_offline_search_ref` is a reduced `2^16` structural stub (`g_ud_run_search=0u`), not the full 32-bit search.

## Exhibited Boolean Fixed-Depth Direct-Call/Return Circuit (`CALL_RET = 599` g/call)
All `36` `noinline` definitions in `r40_v13d_sp_c48.c` form a strictly acyclic static direct-call DAG (**`0` recursion**, **`0` cycles**, **`0` function pointers**, **`MAX_NOINLINE_DEPTH = 10`**, **`K_max = 6`** static call sites at `pp_build_sheet` `C:909,944,950,953,959,961`, so return-site ID width `b = ceil(log2(6)) = 3` bits). Because every callee has at most `1` active frame at any instant, its return-site ID lives in a dedicated per-callee wire (no memory stack array needed; callee bodies are charged separately). Every gate below is an exhibited 2-input Boolean `AND`/`OR`/`XOR` gate (`NOT` free per `caps-v7` `integer_caps_by_width.32.not = 0`):
| Step | Boolean Circuit Stage | Gate Equation (per bit / site) | 2-Input Gates |
|---|---|---|---:|
| 1 | 32-bit SP frame alloc (`sp -= frame`) | `d=a^b^bin`, `bout=(~a&b)\|(bin&(~a^b))` (32 ripple FS x 5 g) | `160` |
| 2 | 32-bit SP limit guard (`sp < stack_lo`) | `b_i=(~a_i&s_i)\|((~a_i^s_i)&b_{i-1})` (32 x 4 g) | `128` |
| 3 | 32-bit `ret_id` write `2:1` mux (`sel=call_en`) | `o=(s&a)\|(~s&b)` (32 x 3 g, covers `b=3` bits) | `96` |
| 4 | `K_max=6`-way 3-bit `ret_id == k` decoder | `6 * (3 XNOR + 2 AND)` | `30` |
| 5 | `valid_ret` 6-input `OR` tree | `eq_0 \| eq_1 \| ... \| eq_5` | `5` |
| 6 | `K_max=6` x 3-bit return-PC enable gates | `en_{k,j} = eq_k & ret_bit[j]` | `18` |
| 7 | 32-bit SP frame free (`sp += frame`) | `s=a^b^cin`, `cout=(a&b)\|(cin&(a^b))` (32 ripple FA x 5 g) | `160` |
| 8 | Trap/return enable combine | `trap_ok=~underflow&valid_ret`, `ret_en=done&trap_ok` | `2` |
- **Exact Boolean `CALL_RET` Sum:** `160 + 128 + 96 + 30 + 5 + 18 + 160 + 2 = 599` g/call.
- **Application Across `DC-9`, `DC-10`, and `DC-12`:** `DC-9` (`p1_ctrl_wb_frame_direct = 7298542611955965123156049845704704` g) bills `CALL_RET_G=599` at `P1_CR_WIN=1518771465037824` + `P1_CHACHA_WIN` (`2*CALL_RET_G`) times `P1_MULT=513345506956059567` plus `P1S_COLD_CR=10853764333100000000000000000` and `P2S_COLD_CR=1085762375000000000000000000`. `DC-10` (`p2_ctrl_wb_frame_direct = 72943159191756958125409227582600` g) bills `(1+C*2)*CALL_RET_G` per batch (`BAT=772648811070750720000000000`), `CALL_RET_G` per subwindow (`MAC*K_MAC=193162202767687680000000000`), and `(P2S_HIT+P2S_FP+P2S_PAIR)*CALL_RET_G` per `N_P2_SUP=5`. `DC-12` (`preprocessing_path_witness_generation = 35757934029` g) bills `CALL_RET_G=599` at every `pp_*`, `ud_offline_search_ref`, `preprocess_select_path_and_witness`, and `bind_preproc_sel` call site itemized below.

## Bottom-Up `preprocessing_path_witness_generation` (`DC-12`) Itemization
Every primitive cost maps directly to a published `hashsmash-operation-gate-caps-v7.json` key: `add/sub=154` (`integer_caps_by_width.32.add`/`subtract`), `and/or/xor=32` (`integer_caps_by_width.32.and`/`or`/`xor`), `eq/neq=63` (`integer_caps_by_width.32.equal`/`not_equal`), `select=96` (`integer_caps_by_width.32.select`, also used for `assign_mux32`), `ucmp=125` (`integer_caps_by_width.32.unsigned_compare`), `not32=32` (`x ^ 0xFFFFFFFFu`, `integer_caps_by_width.32.xor=32`; `caps-v7` sets `not=0`), `global_zero_init`/`assign=32` (`v ^ v`, `integer_caps_by_width.32.xor=32`; `local_global_access=0`), loop control `127` (`integer_caps_by_width.32.signed_compare=127`, `+2` g conservative vs `unsigned_compare=125`), and `CALL_RET=599` (exhibited 8-stage Boolean direct-call/return circuit above).
| Function | Anchor | Basis | Gates (per call) |
|---|---|---|---:|
| `pp_s0_T (inlined)` | `C:778` | 2*or32 + 2*xor32 (shifts free) | `128` |
| `pp_carry_compat` | `C:779` | 4*and32(32) + 2*xor32(32) + not32(xor32=32) + 2*eq32(63) + CALL_RET(599) | `949` |
| `pp_parity32 (inlined)` | `C:780` | 5*xor32 + and32 | `192` |
| `pp_gf_get` | `C:781` | 31*ucmp32(125) + 31*sel32(96) + CALL_RET(599) | `7450` |
| `pp_gf_set` | `C:787` | 31*eq32(63) + 32*select32(caps-v7 select=96) + CALL_RET(599) | `5624` |
| `pp_gf_init` | `C:797` | 34*xor32_zero_init(v^v, caps-v7 xor=32; local_global_access=0) + CALL_RET(599) | `1687` |
| `pp_gf_add` | `C:803` | entry(sub+and) + 32*(get(7450)+set(5624)+5*add/sub(154)+9*bit(32)+2*eq(63)+loop(127)) + eq32(63) + CALL_RET(599) | `461168` |
| `pp_gf_solve` | `C:812` | entry(not32+and) + 32*(get(7450)+parity(192)+6*bit(32)+not32(xor32=32)+2*eq(63)+add(154)+sel(96)+loop(127)) + CALL_RET(599) | `268471` |
| `pp_gf_fixed_u` | `C:820` | solve(268471) + not32(xor32=32) + 32*(solve(268471)+3*bit(32)+eq(63)+add(154)+loop(127)) + 2*not32(xor32=32) + and(32) + CALL_RET(599) | `8874350` |
| `pp_build_sheet` | `C:825` | s0(64) + 2*cc(949) + init(1687) + 3*bit(32) + 31*(2*pp_gf_add(461168)+s0_T(128)+6*bit(32)+2*eq(63)+2*sel(96)+add(154)+loop(127)) + CALL_RET(599) | `28625249` |
| `preprocess_select_path_and_witness` | `C:894` | head(54*xor32+2&+5|+4*not32+12*add+2*eq) + ud_stub(726) + build(28625249) + solve(268471) + 4*did(2148863: 2*w16+10*add+bit+ds0+ds1+2*eq+256*cid(8381)+loop) + CALL_RET(599) | `37494551` |
| `unpack_outer_b5k20 (inlined)` | `C:758` | 44*and32(32)+44*or32(32) | `2816` |
| `k86_* helpers (inlined)` | `C:685` | w16/d11=384 d9=480 d13=480 w14=1120 rd=480 did=480 rc=1728 vvu=1408 ds0=372 ds1=362 | `384` |
| `bind_preproc_sel` | `C:937` | 2*unpack(2816) + head(14&+11|+18^+6*not32+15*add+4*eq) + build(28625249) + 512*t*(did(480)+w16(384)+rc(1728)+vvu(1408)+14*add+5*eq+bit+2*build(28625249)+fixed_u(8874350)+loop(127)) + 32*p*(d9(480)+d13(480)+rd(480)+10*bit+6*add+6*eq+2*build(28625249)+4*m4(2882)+loop(127)) + CALL_RET(599) | `35720439478` |
- **Exact `DC-12` Sum:** `preprocess_select_path_and_witness (37494551) + bind_preproc_sel (35720439478) = 35757934029` g (nested `pp_s0_T`, `pp_carry_compat`, `pp_parity32`, `pp_gf_get`, `pp_gf_set`, `pp_gf_init`, `pp_gf_add`, `pp_gf_solve`, `pp_gf_fixed_u`, `pp_build_sheet`, `k86_*`, `unpack_outer_b5k20`, `ud_offline_search_ref` stub at `C:882`/`C:908` with full `2^64` envelope in `DC-14`/`DC-16`, and all fixed loop bounds `4`, `31`, `32`, `256` (`PREPROC_P5_RING=256u`), `512` included).

## Exact `target_compressions` Call-Site Partition (`compress40_reg` & `sha256_round_val`)
| Site | C Anchor | Hard Cap & Loop Multiplicity | `N_40` Equivalents |
|---|---|---|---:|
| `candidate_eval` | `a38_eval_one (C:3381 via check_hit_draw_core)` | N_P2_SUP(5) * P2S_FP(1508337651000000000000000000) * 1 | `7541688255000000000000000000` |
| `first_block_confirm` | `check_hit_draw_core cv1 (C:3625)` | N_P2_SUP(5) * P2S_PAIR(35998151000000000000000000) * 1 | `179990755000000000000000000` |
| `final_collision_confirm` | `confirm_emit_if_match (C:1255)` | N_P2_SUP(5) * P2S_G1(8541202019534755) * 16 cfc * (4*16) * 2 | `87461908680035891200` |
| `cfc_partial_rounds` | `confirm_full_collision (C:1260)` | N_P2_SUP(5) * P2S_G1(8541202019534755) * 16 cfc * 8 N40 eq | `5466369292502243200` |
| `reconstruction_direct` | `reconstruct_and_confirm_core (C:3543)` | 0 direct (phase1_run_window in P1_MULT; nested cfc above) | `0` |
| `verify_phase1_core_partial` | `verify_phase1_core (C:1199, cap C:1190)` | 256 * (N_P1_SUP*P1_SUP_R5 + N_P2_SUP*P2_SUP_RECON_R5) * 2 N40 eq | `593950720000000000000000` |
| `p2_subwindow_15r` | `run_subwindow_p2 (C:3689)` | 0 additional (15 rounds < 1 N40; itemized in DC-10 SW_15R_G) | `0` |
- **Exact `target_compressions` Sum:** `7541688255000000000000000000 + 179990755000000000000000000 + 87461908680035891200 + 5466369292502243200 + 0 + 593950720000000000000000 + 0 = 7722273053648277972538134400` (`x 69058 = 533284732538842780227538485395200` g; `a38_eval_one` `N_40` moved from `DC-7` `ADJ_FP` so zero double-counting occurs).

## Flat Addressed-Memory Map (`ab=15`, `mem=20 = 1,048,576 B`)
- `g_pay_a39[56928]` (`227712 B`), `g_pay_wlo[56928]` (`227712 B`), `g_pay_whi[48033]` (`192132 B`), `g_ef_lo[56928]` (`113856 B`), `g_scr` union (`max(113856, 107912) B`), `g_ef_hi_d4[48][593]` (`28464 B`), `g_ef_esc[48][6]` (`288 B`), `g_ef_base[48]` (`96 B`). Total `28254 <= 32,768` 256-bit words (`ab=15`).
- **Data-oblivious barrel (`r40_load_b_barrel`):** `est=(ch*1365u)>>2u` drifts in `[-4,0]`, `base_ch=max(0,est-352u)` depends only on loop index `ch=0..47`, 11 fixed probes `MC+64..MC+704` (`BAR_SPAN=704`, `BARREL_LEN=1216`). Tails: `lr=1.582e-07, avg=2.284e-08, worst=3.767e-07, ef_ovf_48=1.032e-07, fn_p6_cond=1.421e-07, fn_p6_pois=9.618e-07, ch_kl_union=9.745e-10`.
- **Zeroed `p2_*` rows (all `14` individually justified):** `p2_int32_add`: All Phase-2 hot-path 32b adds itemized at gate level in DC-4..8,10 (eval_lane C:3249, SW_TOT_G C:3681, P2_BAT_OVH_G). `p2_int32_and`: All Phase-2 hot-path 32b ANDs itemized explicitly in DC-4..DC-8 and DC-10 (r40_mrg_prefix_mask billed in DC-6). `p2_int32_equal`: All Phase-2 hot-path 32b equalities (eq4/eq16/eq18/eq32 in peel6 C:3636, tblk64 C:3549, rescan) itemized in DC-6..DC-8. `p2_int32_or`: All Phase-2 hot-path 32b ORs (3 non-rotate ORs in eval_lane C:3249, tblk64 mask OR C:3549, found_core OR) itemized in DC-4, DC-7. `p2_int32_select`: All Phase-2 hot-path 32b selects (barrel mux C:3512, delta4 escape queue, prefix-mask fallback, matched idx) itemized in DC-6..DC-8. `p2_int32_subtract`: All Phase-2 hot-path 32b subtracts (0 in eval_lane; r16_step/init_b0/SW_INIT_G C:3681) itemized in DC-4, DC-10. `p2_int32_ucompare`: All 5 Phase-2 constant-CAP compares use exact borrow_cmp bcmp_p2_*_lt (26..63 g) billed in DC-10; Batcher/peel6 compares in DC-5, DC-7. `p2_int32_xor`: All Phase-2 hot-path 32b XORs (lin_qlo3_wp=200 g, sflip_w26=548 g, eval_lane, xor_span check) itemized in DC-4..DC-8, DC-10. `p2_int64_add`: All Phase-2 64b macro/super-macro increments (SUP_HL_INC=314 g) itemized explicitly in DC-10 (P2S_OVH_G, C:3701). `p2_int64_and`: No Phase-2 hot-path 64b AND operations remain unbilled outside DC-10 (C:3701). `p2_int64_equal`: No Phase-2 hot-path 64b equalities remain unbilled outside DC-10 (bcmp_p2_g1_lt=63 g in DC-10). `p2_int64_ucompare`: g_p2s_g1 < P2_SUP_G1_CAP uses exact borrow_cmp bcmp_p2_g1_lt (63 g) in DC-10; mi_lo < R40_G_MACRO_LO billed in DC-10. `p2_mem_r256_ab15`: Zero dynamic ab=15 256b reads: delta4, tblk64 (C:3549), and single-pass fixed-index peel6 (C:3636, compile-time R40_MRG_ACTIVE=1698u, constant mrg_k[0..5] + loop-counter mrg_k[i+6], zero local buffer, zero q-indexed reads, zero re-entry) use sequential fixed-bound loops over g_ef_hi_d4/g_scr.p2. `p2_mem_r32_ab14`: Zero dynamic ab=14 32b reads: r40_load_b_barrel (C:3512) reads fixed offsets from per-chunk base_ch=max(0,est-352u) where est=(ch*1365u)>>2u depends only on loop index ch=0..47 (data-oblivious); r40_tblk64_mask (C:3549) scans sequentially; a38_eval_one performs zero array reads.

## Provenance, `WE`, & Fano Check
- **Supplementary offline C (`measure_fano_w15_v12.c`, NOT CI-executed, sha256 `ff54eeb93af1c955bcd8dffb2548d1a9ee9465969ae726720e6bfe75ffa6dc4b`):** `FANO_W15_V12: NG=256 K=64 NI=16384 | CUBE f13=31614 eq12=0 mean/o=1.9296 fano_grp=107.821 | IID f13=33692 eq12=0 mean/o=2.0564 fano_iid=45.652 | ratio=2.362 | E=71802.2 M=56928 z=3.4700 P_gauss=2.602e-04`.
- **Constants (`derive_stats_provenance_v13.py`, sha256 `ebd1c7d6b53a5c0ab282c15be6d9ff10a64b797a6d6b6b5d552a5ce5f718bcf8`):** `R2_floor=18.635436` (min of 288 rows, row 58, `mean=18.747801, sd=0.035516`), `BASE_HIT=(141056*202752*0.125)/2^128`, `LAM_NEW=35959.5177*(56928/36864)=55531.2344`.

## Heuristic Index (`H1`, `H2`, `H4`, `H6`, `H8`, `H9`, `H10`)
- **`H1` (`H1-b0-uniform-cv1`):** Phase-1/2 generator uniformity (`ChaCha20-CTR` + `Kreyvium`, `(w14&0x1FF)=0x1EA` vs `0x000`) and tail bounds.
- **`H2` (`H2-fiber-indep`):** `k6`, `W[15]` `K=64` cube, and `f6` fiber independence.
- **`H4` (`H4-p1-core-yield`):** Phase-1 yield (`P1_W6_EMIT_CAP=256`, `P1_W15_CUBE_K=64`, `E=71,802.2` vs `M=56928`, `z=3.4700`, `P_gauss=2.602e-04` using conservative literal `F_cap=256`; measured `107.821`/`45.652` would give `z=5.3468`/`8.2171`), Step-0 `WE` real-expansion verified.
- **`H6` (`H6-panel-transfer`):** Disjoint `18,432`-core real-code panel (`panel18k_v12_realcode.csv`, `holdout_nonce=null`, zero retuning after split) transfer to `M=56928` at `1.000x`: simultaneous MP-EB grid97 (`alpha=0.0005` each, fixed `2^(-k/4)` cap grid, zero empirical max, `tie_loss=8.829e-06`) clears `2/2 >= 0.3901`; range-free `DKW(alpha=0.0005)` and `0.875x` sensitivity disclosed.
- **`H8` (`H8-lfsr12-cap-guard`):** Maximal `LFSR12` period-`4095` `LFSR12_TICK_OK` guards enforce exact hard block caps with zero wraparound.
- **`H9` (`H9-deterministic-replay-scope`):** Deterministic replay of the pinned `18,432`-core split-half histogram adds zero independent statistical power (`adds_statistical_power=0`, `holdout_nonce=null`).
- **`H10` (`H10-campbell-composition`):** Phase-1 bank (`M=56928`) to Phase-2 shared-draw matching across `MAC=5490000000000` obeys Campbell/Poisson union composition minus `5e-5` tail reserve.

## Freestanding Builds & `mem=20` Envelope (`<= 1,048,576 B`)
All 7 builds measured directly on final `r40_v13d_sp_c48.c` (`MC=1186`, `M=56928`, `MAC=5.490T`): `-std=c99 -ffreestanding -fno-builtin -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror`, `0` warnings, `nm -u` EMPTY. Max Call-Chain Stack sums `-fstack-usage` across the deepest non-recursive call path (`r40_v12_c48_attack -> phase2_online_p2 -> run_subwindow_p2 -> [run_sw_batch_p2 ->] check_hit_draw_core -> phase1_run_window -> w1_run_fiber -> w1_eq13_* -> w1_eq12_* -> w1_on_eq12_direct -> extract_lsbeq_fiber -> scan_ch_s0_all -> f6_emit_try_w6 -> verify_phase1_core -> confirm_full_collision -> confirm_emit_if_match`); sibling frames are not summed. **Headroom note:** `MC=1,186` is retained (`MC=1,186` sizes `R40_MAX_CORES`/`VOFF=862`/`merge_ces=8,480`). Single-pass loop `r40_scan_a27_hits_peel6_pass` widens x86-64 `-O2` headroom by `~7x` vs `v13c` (`+6,336 B` on `gcc 15.2.0 -O2` and `+6,269 B` on `clang 21.1.8 -O2`, summing exact `-fstack-usage` / `-Wframe-larger-than` across the deepest non-recursive call chain in `r40_v13d_sp_c48.c`, including `run_sw_batch_p2` when not inlined).
| Toolchain | `.text` | `.data` | `.bss` | `dec` | Max Stack+Guard | `PEAK_RAM` | Spare vs 1,048,576 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gcc 15.2.0 -Os` (x86-64, `v13d`) | 109,056 | 52 | 908,200 | 1,017,308 | 7,264 | 1,024,572 | `+24,004` |
| `gcc 15.2.0 -O2` (x86-64, `v13d`) | 126,564 | 52 | 908,200 | 1,034,816 | 7,424 | 1,042,240 | `+6,336` |
| `clang 21.1.8 -Os` (x86-64, `v13d`) | 117,545 | 30 | 908,088 | 1,025,663 | 8,056 | 1,033,719 | `+14,857` |
| `clang 21.1.8 -O2` (x86-64, `v13d`) | 125,613 | 30 | 908,088 | 1,033,731 | 8,576 | 1,042,307 | `+6,269` |
| Apple `clang -Os` (arm64, `v13d`) | 96,016 | 30 | 907,804 | 1,003,850 | 7,888 | 1,011,738 | `+36,838` |
| Apple `clang -O2` (arm64, `v13d`) | 105,520 | 30 | 907,804 | 1,013,354 | 8,272 | 1,021,626 | `+26,950` |
| Apple `clang -O3` (arm64, `v13d`) | 109,496 | 32 | 907,844 | 1,017,372 | 8,256 | 1,025,628 | `+22,948` |
- **Unshipped local build-time checks (not bundled in this package):** `ASan+UBSan -Werror` `KAT1..KAT9` and `b13..b31` differential checks were run offline during build only; no KAT harness or vectors are shipped in `cand/` (`certificates/manifest.json` is empty). Sub-items covered by shipped experiments: `lin_qlo3_g=200` and `mrg_prefix_mask` (`ok_m=1`) in `experiments/verify_ledger_circuits_and_caps.py`, and `LFSR12` period `4095` bijection in `experiments/verify_k86_h8_live_window.py`; `sflip_w26_29/30/31` and `r16_k0..k4` are not re-executed inside the package.

## Ledger Categories (`73` Rows; `P1SC`-Free Direct AST & Cap Billing, `WIN_P1=2^39`, `P1_MULT=513345506956059567`, `N_P1_SUP=26753`, `N_P2_SUP=5`)
- `p1_int1_and`[a1=1]:`427404282254517810650262000000000`(F13*b1_and(lo6+s4)+EQHI*b1_and(hi+chk_full))->`427404282254517810650262000000000`
- `p1_int1_or`[o1=1]:`319440535304561098876224000000000`(F13*b1_or(lo6+s4)+EQHI*b1_or(hi+chk_full))->`319440535304561098876224000000000`
- `p1_int1_xor`[x1=1]:`494533960853654764167285000000000`(F13*b1_xor(lo6+s4)+EQHI*b1_xor(hi+chk_full))->`494533960853654764167285000000000`
- `p1_int1_equal`[e1=1]:`1853690625618331096437000000000`(F13*3+EQHI*2 (b1 flags & stop/ovf))->`1853690625618331096437000000000`
- `p1_int1_select`[s1=3]:`154026239289123936720948000000000`(F13*(4*s4_push+20)+EQHI*(4*s4_push_hi+104+512))->`462078717867371810162844000000000`
- `p1_int8_add`[a8=34]:`2887568476627835064375000000000`(F13*5 (fast_lo6 u8 adds))->`98177328205346392188750000000000`
- `p1_int8_subtract`[s8=34]:`9817732820534639218875000000000`(F13*17 (fast_lo6 u8 subs))->`333802915898177733441750000000000`
- `p1_int8_and`[a8=8]:`8085191734557938180250000000000`(F13*14 (fast_lo6 u8 ands))->`64681533876463505442000000000000`
- `p1_int8_or`[o8=8]:`3465082171953402077250000000000`(F13*6 (fast_lo6 u8 ors))->`27720657375627216618000000000000`
- `p1_int8_xor`[x8=8]:`5775136953255670128750000000000`(F13*10 (fast_lo6 u8 xors))->`46201095626045361030000000000000`
- `p1_int8_equal`[e8=15]:`105161907172990538657352000000000`((F13*s4_push_lo6+EQHI*s4_push_hi)*4 (u8 p0..3 dedup))->`1577428607594858079860280000000000`
- `p1_int8_select`[s8=24]:`105161907172990538657352000000000`(s4_push u8 writes (unrolled pk_step_free_4/fix_4, 0 loop muxes))->`2523885772151772927776448000000000`
- `p1_int32_add`[a32=154]:`4240233887457052023420000000000`(EQHI*(resume_hi 6+26 + check_full 6+32))->`652996018668386011606680000000000`
- `p1_int32_subtract`[s32=154]:`2059542173907710982804000000000`(EQHI*(resume_hi 17 + check_full 17))->`317169494781787491351816000000000`
- `p1_int32_and`[a32=32]:`2059542173907710982804000000000`(EQHI*(resume_hi 7 + check_full 27))->`65905349565046751449728000000000`
- `p1_int32_or`[o32=32]:`2120116943728526011710000000000`(EQHI*(check_full 3 + 32 cur=n0|n1))->`67843742199312832374720000000000`
- `p1_int32_xor`[x32=32]:`1211495396416300578120000000000`(EQHI*(resume_hi 2 + check_full 6 + s0/s1 12))->`38767852685321618499840000000000`
- `p1_int32_select`[s32=96]:`2604715102295046242958000000000`(EQHI*(resume_hi 2+26 + check_full 15))->`250052649820324439323968000000000`
- `p1_int32_ucompare`[u32=125]:`3513336649607271676548000000000`(EQHI*(26+32) (unrolled pk_step_free_4/fix_4: 0 loops))->`439167081200908959568500000000000`
- `p1_int64_add`[a64=314]:`1276176930292764083562000000000`(F13*2 (win_f13,f13_cnt) + EQHI*2 (win_eq12_hi,eq12_cnt))->`400719556111927922238468000000000`
- `p1_int64_or`[o64=64]:`1938392634266080924992000000000`(EQHI*32 (check_full cur=n0|n1))->`124057128593029179199488000000000`
- `p1_int64_equal`[e64=127]:`1938392634266080924992000000000`(EQHI*32 (check_full if(!cur)))->`246175864551792277473984000000000`
- `p1_int64_ucompare`[u64=253]:`638088465146382041781000000000`(F13*1 (g_win_f13>=cap) + EQHI*1 (g_win_eq12_hi>=cap))->`161436381682034656570593000000000`
- `p1_sort_int32_add`[a32=154]:`9035495`(sort65536: 16+131054+120+851987+2*3997695+56928)->`1391466230`
- `p1_sort_int32_and`[a32=32]:`13961740`(sort65536: 4*3461971+2*56928)->`446775680`
- `p1_sort_int32_equal`[e32=63]:`13961740`(sort65536: 4*3461971+2*56928)->`879589620`
- `p1_sort_int32_or`[o32=32]:`6923942`(sort65536: 2*3461971)->`221566144`
- `p1_sort_int32_select`[s32=96]:`55391536`(sort65536: 16*3461971)->`5317587456`
- `p1_sort_int32_ucompare`[u32=125]:`8052318`(sort65536: 2*3997695+56928)->`1006539750`
- `p1_sort_mem_r256_ab15`[r256@15]:`62543194`(sort65536: 18*3461971+4*56928+4)->`1573902979428864`
- `p1_sort_mem_w256_ab15`[w256@15]:`27923480`(sort65536: 8*3461971+4*56928)->`704547320485840`
- `p1s_int32_add`[a32=154]:`3192538714631296000000000000000`(p1s: direct AST x C caps (dfs=4194304, s3=41943040, w6=207692544))->`491650962053219584000000000000000`
- `p1s_int32_subtract`[s32=154]:`2085289546887424000000000000000`(p1s: direct AST sub x C caps)->`321134590220663296000000000000000`
- `p1s_int32_and`[a32=32]:`8990194296001195841312000000000`(p1s: direct AST and x C caps)->`287686217472038266921984000000000`
- `p1s_int32_or`[o32=32]:`3551932971556997718432000000000`(p1s: direct AST or x C caps)->`113661855089823926989824000000000`
- `p1s_int32_xor`[x32=32]:`2855969898102535624576000000000`(p1s: direct AST xor x C caps)->`91391036739281139986432000000000`
- `p1s_int32_equal`[e32=63]:`1670385024882051812288000000000`(p1s: direct AST equal x C caps)->`105234256567569264174144000000000`
- `p1s_int32_select`[s32=96]:`2089876685764764592160000000000`(p1s: direct AST select x C caps)->`200628161833417400847360000000000`
- `p1s_int32_ucompare`[u32=125]:`1789550779610112000000000000000`(p1s: direct AST ucompare x C caps)->`223693847451264000000000000000000`
- `p1s_mem_r8_ab6`[r8@6]:`156909740276736000000000000000`(p1s: ext_stk_su/f6_stk_su u8 read @ ab=6)->`237247527298424832000000000000000`
- `p1s_mem_w8_ab6`[w8@6]:`156909740276736000000000000000`(p1s: ext_stk_su/f6_stk_su u8 write @ ab=6)->`260783988339935232000000000000000`
- `p1s_mem_r32_ab5`[r32@5]:`111127972592640000000000000000`(p1s: g_f6_vnext u32 read @ ab=5)->`330716846435696640000000000000000`
- `p1s_mem_r64_ab6`[r64@6]:`45781767684096000000000000000`(p1s: g_ext_valid u64 read @ ab=6)->`553776261906825216000000000000000`
- `p1s_mem_r256_ab6`[r256@6]:`732818176000000000000000`(p1s: r11_10/s3 ring read @ ab=6)->`35456674627584000000000000000`
- `p1s_mem_w256_ab6`[w256@6]:`732818176000000000000000`(p1s: r11_10/s3 ring write @ ab=6)->`36111814076928000000000000000`
- `p2s_int32_add`[a32=154]:`3666594045600000000000000000000`(p2s: direct AST x C caps (dfs=4194304, s3=41943040, w6=207692544))->`564655483022400000000000000000000`
- `p2s_int32_subtract`[s32=154]:`2400580590400000000000000000000`(p2s: direct AST sub x C caps)->`369689410921600000000000000000000`
- `p2s_int32_and`[a32=32]:`9627194457600000000000000000000`(p2s: direct AST and x C caps)->`308070222643200000000000000000000`
- `p2s_int32_or`[o32=32]:`3993634841600000000000000000000`(p2s: direct AST or x C caps)->`127796314931200000000000000000000`
- `p2s_int32_xor`[x32=32]:`2968990952000000000000000000000`(p2s: direct AST xor x C caps)->`95007710464000000000000000000000`
- `p2s_int32_equal`[e32=63]:`1851367930400000000000000000000`(p2s: direct AST equal x C caps)->`116636179615200000000000000000000`
- `p2s_int32_select`[s32=96]:`2048260009600000000000000000000`(p2s: direct AST select x C caps)->`196632960921600000000000000000000`
- `p2s_int32_ucompare`[u32=125]:`2105693395200000000000000000000`(p2s: direct AST ucompare x C caps)->`263211674400000000000000000000000`
- `p2s_mem_r8_ab6`[r8@6]:`148262777600000000000000000000`(p2s: ext_stk_su/f6_stk_su u8 read @ ab=6)->`224173319731200000000000000000000`
- `p2s_mem_w8_ab6`[w8@6]:`148262777600000000000000000000`(p2s: ext_stk_su/f6_stk_su u8 write @ ab=6)->`246412736371200000000000000000000`
- `p2s_mem_r32_ab5`[r32@5]:`129807840000000000000000000000`(p2s: g_f6_vnext u32 read @ ab=5)->`386308131840000000000000000000000`
- `p2s_mem_r64_ab6`[r64@6]:`18454937600000000000000000000`(p2s: g_ext_valid u64 read @ ab=6)->`223230925209600000000000000000000`
- `p2s_mem_r256_ab6`[r256@6]:`321600000000000000000000`(p2s: r11_10/s3 ring read @ ab=6)->`15560294400000000000000000000`
- `p2s_mem_w256_ab6`[w256@6]:`321600000000000000000000`(p2s: r11_10/s3 ring write @ ab=6)->`15847804800000000000000000000`
- `p2_int32_add`[a32=154]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_and`[a32=32]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_equal`[e32=63]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_or`[o32=32]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_select`[s32=96]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_subtract`[s32=154]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_ucompare`[u32=125]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int32_xor`[x32=32]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int64_add`[a64=314]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int64_and`[a64=64]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int64_equal`[e64=127]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_int64_ucompare`[u64=253]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_mem_r256_ab15`[r256@15]:`0`(0 (itemized in DC-4..8,10))->`0`
- `p2_mem_r32_ab14`[r32@14]:`0`(0 (itemized in DC-4..8,10))->`0`
- `target_compressions`: `count=7722273053648277972538134400`, `N_40=69058` (`1.132x` `D_40=60998`), `gates=533284732538842780227538485395200`.

## Pinned `18,432`-Core Panel (`panel18k_v12_realcode.csv`, sha256 `62df38ea70bbeb721a81fe35f67b330899e88414f74d1f61307dc0af66fa30da`, `raw_sha256=eb3c44f5e8c593997d7b68999c40ddcc487c7f5f0feae90d5c56f84ec7c9fe88`, `26690 B`)
```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;E(@PCtUyu35?`f908pv%jgK@fl>5ZP+$EuF9r2UrYtz2^BX4^sdyHEHW#p!fZf0=4yp}7XELd`I6f1G+Ac(2uFavN_Wtylmr^uGbwtvOg6l5brCPOY_fO<_CU0&EbMBwgTA)^VL)(@caRO5QT{ad-(a;ZV<(&0io87u~HQ5Up4}G>KnFdGFq@cK!y}0<-)(q(64>anwMHfZe3<+6hKdv1SRvvCX2c~=lV;-rP)?(iovyBZ64*h;Xz-@PKnIM%4Tta4OgWVa?gV0z<zu$&W9PjldZ!(4^GM+)Vsb=aE)F=~7YhxRbT&%+`3CYy!YqL{>B-Bn{HK`kswxP*-2*SAvC~{``!|7q8FJfAdsuKtst)=dWV~P-M#d5qKY+On1HC>Qf{$U{9jPqZlJ*FO1QW)V|jD|8~$@RCjot)95h$*4bGjU@boJyaRrgoo-gxM4^4&0m*&8%ZcA8X5!)aNUM{hSkgO|F}lwg{+HTqLzaz47RS1twYML5|^OwGUlVHuUG$(<50GC|vP^n(dgs`*9e_5(WC1D_D1?NGYRq5hyh9?P71DJoSl3e#zGN3MUC=lZPO(G6h;U|GWQ(-?F9?v$`l`U9*!#t63>E2ndQLaeknvHX4%9F`OLcC&N63e6-Soic~Q5$3wr)6fD24T{_&`c?p8}kTSF=D=MSNCnxM6YI|g?$0GaqqV<!GEHM@*zEz{#B2lce$orMVxDVL(aAVQmaLj4MGO~qW3FQS;!Ee?8F0&oDQIJb)V8W1$n`omf_l*;E`LcVRj_xPi&fu56H-^LgQgyPwe(p#NplS-clG#fq*Nr)c=tw@NUI^$fJ$LKiu|)vOaW6&+zd;ZXb?o_V>cOzxdz=1a|E&Y}c*fDK!gMw<&)0@x>d$E)-s15ew&mhTY;5#kmHVxEQ4Q3OT(gj9II1S8KHz7SmK4&mH4!C)GyIEIYp6zVbi!s3Y}ft+(%bx%?=a8ckfoVf^4cE`&D6l*wn5Dyu+tupV;3Q!NV<z$^tbBP?|5*-f}>1bBA}_)rq*7sUJR<v|A;<OR!BWGf>J<KrzB_MKsMU`+4$e)wxgxIaM-qz6e!qe^17pwmT$uUZTdt0PbKqEmh8kP^t+u8D^h;N8&(pocKK|HXUL35EMg+Nsl)A?SLN(v2O#G7kfbmd)`iJW9`gIs+A^LbiPs2TJ-mSsm*_<a)vO;tsunow!Qu9BH$SAA%8D1jxso)QPk{RFIf#Xxev**Bhmh%#TXLb<1;>@=229)f$sC#n5FBP3>u5=0x_XC5%|RxdQ|0FAHHy!n*!uBM4_onuDu7@OQ^^j}86h`1jfAEHqJ0$jdk2vNErP$;ejA3XtYsLo_;ibO0>~@(fj`%3ZAL}lPfrfbMsT)-+meKerh1E$pKCA0b>4rJVi|)JvRt1C_wF{*k%8-CGot?MuhXz9QY>0~cx6Mms~r?%&*9qkkLMQaqV|yhz~pChlZsLBmUL3AkSJM31$yG8Yva>8jsW<*V>?Y-{PxA+b3#XBPryqGTOA|Bs%Xt)VSAmBuSYqvQ@4PJQam-By{J;(9uB;^r;v?+9x)#oK3rc=Q1|H#QJ)ypMWVct+fg!1*7Oc(CeKCK-iwS+9a{Fi{uNI5CzLuh-SbtmI!mF3cSJF{5wQ)WTJNF0$-e{|YzD^utqE><uiCm<393NhZukBNLr6O%h@h$<Dj@~A%=dnO$W5yLtSLGD9!VQde>mVYbvym!uTcRe0`er{;Hnki@8k(O4T?HgVWd(f^GA0~xLZ>!?_|CWs)>zHMP?U1)>cwRdXyo3()sJ4Y1WiOhpowc${}#iARRE>k(h8xF40O+iElT}%TuZljgkoQVlPyzt^c(LT2~p~0^(?vccKzD4M|d07S1i4)vh<BS7wx|4dTUE>FxS9#W4biee1}gQ;0nNLZ9?9DGd-G8mhMh^Af<nUNH(!e+=heDLRkM{h_Cip$L$AsE?NZ`*><+IRZ1i?s1asuD1i8(!vC{K{Yy|?gW8B&$#9MGH|#ZBGd?PmRyhxKG;tgtZ_+XC;gHm7jV<rgUR{L50Z&3y=9=fTe=Z7Jsxn}lQn&p7gi&y0yVkLK|BeW;vQ0<^ZiZc9{~QR`!(mG#F<4u&!;XS>iyi=Nd;A<6;!e-aVqpx^LVVa@IzNviNLuT*k`T;1=$&vy9}4KE+c`ugt#S<$f6MoHdi(@4fn@>7IlVm+fwdR;k}f7tb_Hw|0@X;i@Mso;15f}1FW&wKioAMoWenFfdt6>AUFZx5pX2<vGQ-rSZK=P5N-v71$Ay#7MM)yZ(BjaKjjJ_wt~IUH)eE&fnmHyn{Y0Oo}L*~odAUOR&@vK%MfsN7T~-TM-mU1n~k)_6JwNYdLhr>+`#6c?i`o(KrrP%1f|wPUo-y!`i3ECA4LP%I%UgBx@Fe^&ql9QxBw83xFY~w=>7gI>cQY|>}~4=87ZsLSLpOs;4>=2sZFly)E_ebcWNA$?fMpK0B%dQ@@tRtCxWBrM8amDjn;9ZAJ27nxj#+6{zxZ_ssO!WNI`@YDCR$ks`NR|=C(>zpv$2k-WBGBd{x15@5ylOFz|h-H@j~^T{UpBZs4id<wxsrz4s_&IyIn&NQ)yb#Us?`l7V+Nf8s=<ubF16T7qzhaOs`5w`;hBv|9dDk6vr!h?}n?ki@xX02b=|8|#M^@^3H5irSgr=z6mgfv=Fwe4JFl#A7@k_7ocB@;y5V3=5vH$iJ5OR+;-6JWwU$L)|KAKjm=)j1HIvk10_A4ouCTE+*7C#hSk<0f_sT0;FoT&fcY8#>AlwvKi|B>7PPI686dvs^U_{4>l@M_z1ySn>b9CGEX-Tahy5(4i8XNDq7eWI)Oeoyq&4cj%QQ~UdRFApc;=m)mue;r+&_xP)VI9-{Fx?#w@RPuR1rM*8+J(P#5Lq_UW|fgKk1+3}0j2jmvNILFHknt<nP$+E@7dm&ldvcgDeN0kkN^cwxRIyS%5}M4{uXuCLSHQ2nHxY+54jZcbuiwjL(&&X#%I$nVd-M~%k(D#Jb@?Us4<+2YW@FiZAtR}xqy2`~^3^q$U51`Ec0@@)kNsV17&!{|1eH2e_V0=`jsAu&3`5CCUZldbaX^kZzpOU0FyK#D9i4Xn%;;hPgMgEg2T!osQy`(~tnDy*mueyP^&X%uSmYgd=a+LP(6`h6v~?M?a4&$)R=Vy|fJl}pucULsK+u6v}{^xr>DJ{}33OfauRnodxbmrMd~C5bD9$Lr2uitG+AuZPR!(YD>2X{PVONw#cDJqZp|n%xEg9np&1N3rwf_8Olc2M*$m<nT*Hbm6@p41G*iCZ8}SUNFil`@6VV6BDt+TG!_QpfmNNM0xuqAAwJ`Cr03KeE3vWF>RsyG^Hix62|*3!o+u(k;3|^097)UH2H9hL=H*wod(XmZ$91RoNi9b@XxA}HA&hMm6|fOsd(!t9G}U}-m_k+JOf8`lw0mDBW%3MN>!g``Z4_){0wF54qr*+_klE@=t}+%4WDX~-Obg%tI*?qZjE^RS)Uk9`;!i^r=GAi{ora(^!Q5?@OS%AikUN{X|U3vMt!)zuW(GahfrT&#}VQ)S_5GD?<IRS3RDX;$v1~KLzqkH9k)lSxGXBV0AUY(I)2P}(44G7wwU2F({ub1GAjEILJ7U+Ecfidw^M>uWFYa|pA}@TNJ*_*lo7OQg#*sB&+VBt7eA8*ro{H1SXbUglO_XM%cj!%Q$||S-yPL;(6Ah+rs^VchzxrIyf#yW<j46^RY|K-epSS(Tgl|1&wI-pfdE<ZsTf^EAkp&PcGw*<?0qwl&Bx@AybR*P$J4PLP6C2im4Ra}8mRvM*Jff%<Cd-K1z~5iun6?V71WzB^wRsj<{`k|AWwCy_s&MD((>;X*ALr?lcaZmQy|G13rmpwcd9T+w0X(O7-iaTK;y~f!3EhcF@b{zvoei!W`Z#)$o3tSj(M2~(d9EYE@Ua+>6y7jTw8^NmP&e}J}C(ge!}zS41!Srsxw`C%V{}&#{WPP@XEe&#;0(#B+b0syyEM|Og2Iis9N~Rm`))L(ZOu812;x;7bg|aY&JS`K+PJU9oL07n+v}5K@2;tI*YkgMG%I&L&K?owFXOo_Ggt$Sj9zm$C6vH?Qb7H`J>a)K}+pg0s+)_Qo2lvo70$JO8Aq*Y9VP25z9EG7UZ!HTJ{9y#c?LIQGvPzGzwOsd@|+Xw~$vaD%nORCrVcsrmjB>4tTysY*;5D$l9V-00PJ_zD?LwFbZv_!YUxUop)pEWt&m=w$+_#D@SPRnWENb7SV$paDu5KJr0yj`ouU0&;A`op)s#C0F~y$;gOdvwtJE>xsi;IJQu)(s+3+FVxvH?^d;2lo=4jORO+;J5>`_1ag|ydg!5;hidEg<q2I6v<Xk5MZNjmR^nyPqvwRhB6r?~pb1SlTYm%q_d`&Vsu?se3(@QHuI#A}LOp|ZTC?EHM`cXI;T+vKP4f8)r4?@=#o2GysfE6#^A3ZHpSv~VjR;5f5K^%kip-kg#;WGGTyP|inbP)u#uQ$FK8m`e`f|Ob<=jo_>k0tjxH_lJDQNQju_<;HTj31of<&VI!$zGE}eE$ZH2+HH(MG$kZX#Vm)_XF)B4yOU^dHf1cu$Q&3>Sedq)nbT6_E(DJ?7ww18inT@A(1Eb$RA<jK&-}P+A<y?b^uFE26HIME#h)P;ge@W?=O^c{Q2Ciy($$fE2E&ThNqah-y8Pr*4*H=H65drzYP!n2QBD+Sd#*3wsCT}2#7{`M0M|@R;iAkCOVmrZPD#Q>TkhA1)ewHqbOg9k!!<qU4jh4ORKxliYDL^Th#Q3QbBAcib9>{<D0I0K>I!sWK;c2zFuy;VEPasWF85eeX+<D;R8W7R<an^b%Y@aVXiUI3pdfj34l;&Up5SN&Xp6JAz4@mv{(qPoum8LeH*kW(<j1whemWjpP1d>t{m08ld!Y|zFtHsW@9;gW(K&$;P6db`!{g|P)9`E9}wG+^l=_8#Iu%xqmYL`vHKuGRJ?@fLZd_9kBfF>Dy=L84i&Ku>JYln#f6ej==m!EUofIpY~{obI5ym8LInUeUy*x3U<?I$$n+3vAb~Ab+{PL24^7C}0<GY(?*;#R6IG_oJ(AocMnZ(M>talgbt0}Ih?)!l79tIB5Vxmt8V_qIDR;BsMl=+{235an(aLfd5Nw>{%Xc|ZGL-ZWd{`*$(NISkatAH{kSg$+u&g(N)H$;7b?vbEA51Y%tjHC7=-LP!DiuceQ0yO@`Xdq~FgU)beH4b`5s(7~ipp09K3K?Bj;`E=o5o7}yjuX+p=uQQrqM}aMU@2K*YT*}w3zpTx2jLT>d}&AFWLb>>JZfHDEJ3*i=N66MNs=+{B2k$4^Fg&4`+8pitg~A=_Xnx(2{CO2`oI;8r%pjsxu+dvt4=_PQfhokA)$mI>jd!q<Fi>8Q<D8r0Jjm@DSgUc!Sauqka9ZVl`%^y)t~%*#XLp#$(4QQG&fGvG!y1z|btioom)AJ$_^f^(=i(btrmiC&V{`uiU{_VKjDP4mo%-$NrNtyBI>l{SooqH$ORaut?MX_<f|)dAtfK(9h10q_WefxJf1ri#yuVw`_<8vA@sS;dHF?=sY~$X&B(A>V@MZL%EV(Rhs4(SPQLDqNa$K_;`c#cKZ(ns^@X4-gqqpXr}5w3W}frZA2!;ckhI3kdNXCaj|I*bch(fLI8dB$RKR-`u)?!gDo1JafSN-tXA^7<!AJdre9C%vEpCs8kxQ9lporLU(oq^Ft5KaWH~JvpW1C=mMl7kN(%kbm$-#xe!QVb)!3@%Y@2h6&f@u3C$z)~Y7%Gn;NM3I+*`eg2$OXYc?+r2p-kvSe2d#cIf9C4`hsGH#9>QsbK9;1_`S(B+WWSt6670ey!&czv6(rI?H&fl6Bk*ra|Ot%b{ix|i4qn&%CjWfX6v8-4>3<f5HMpIe;o`NZYiWcYDew9vZZ3GKHBAIimu>_z2m|Exb-->nBkb3W7k*Z9DCS{nnWb+)&v%RO$l~Dof>yL&*`2z-HS}?4_EP|A4_~&*<~h?@d}~Z`&;Xx14mQVCB4E~XcH5BV~whD=@ij+Z+ESB>bel)FaU{vsc<io^K-F6wz8)PqI?j*;)(#6w4IDpXQkYR)#^HXFmb=EY_SDcULSkVQ<>|KmY@WpKCOTXQOH|-Y}p~JE4yy!nG2Ls+>4}0X!h1sU@UNrqyO4;pUkj6ZZ4Ll6-kcBedq+ZeN%sHNQ5-OwK!5mHU=<!;yH)-^i}+QdK^NS<Q1y=iHh)DJXw?MH;sk2pb872hR7llH~F7)6vig8tUIp~p|eiRLW>Ax?R+g<VCX&mk<9~n(%)4j)^PUQuY27($CKu(BJ^VbOkZ`ZBLgjPzHk8i4ofMM$iw`3ctEOZ8UxsDrrn!U%D|)mE|UCbuXM`6u1`ii@}mEAwi?8eAw&y(C`E6$xovl;>KP!b*w^(+Cu`*G&ReHE3{||+;F2L_EUO0~2VPzhPr+rEBy*>oJh<vMZZSWf)b*GA@^BSn271VHWobE+Hn*oJ&}v*ag*Ztodwr4vf#)3$O@=1&(lAq%({tNIa*%^XDzGXV&HJL(3|2gqQz!Utk+a*7w#dDJuVIHe5q7_g>bBRhEWZFDVEla~IE6IAEvH%y;@@-xcA{c??K)c+03rjjZdmo@Bux@3e?_-Zm7)fD`@GOcD4M~(v3i@RaHW`^|I4%1rF$*6bW5{~APRXXrbB2qUbKsgO?3DE&rr;np@XRzT<rZ5ty2J}=Z3*jkT+%DnCmuKTD<hy<IQ7+mN)5lanQpIEQ}Bf541s=GpO9K2wqTwP&AYetJm2;0lN`X2MpRy?i<$6OP<9O=yTG4Mjm;&;M>PhT)ft?X-0M!+8>ox(3)KS*%RtWAd7?WYC&laat2Du(-ktf>Al;^60HpC0wqJxMI8Pbq~Yt;umQMFFr9yhBaUCJ4yX3y{P3!}IX3Ow!46aA-tFS26V7*)M}<D}$6ZS3v#C!;-Q_!0FHA^QyM^8S2k1rW)nu{xXs;y7&j8Ec)PM(F{zG;~Ih!kdLF09G+uO-co|GGP<f2}$q`df#mdkWyL4(^#p_zRm6qwb&(@UCvxOlP^j;o~_vT5MbZy|&qO_nI4h7`8gm`T7EIV&rYaiQ<OCglYn)r&c<u~={!?kWkkV;YfoFRBva7@Do7)+r?Qud^&aSaJy;dKY(BYy{p|k{Kv!`G5m=tj3Oo7a_iT$wbMVc1Mu3lOZOxo3HD2YxcsoQr{CV?`fOd&w~lcQpnj-g(ai6qureR*uivi`L~u8yoGdWP#K82rS|}bIpR!DeIPc;Pi9RjPtU>gkXw{(?4|DrHu_c$e|RhV9P<n-R1mci)8)EBQJJLyX|%i7QOzJK0lD>}Y}r^ttF{4{`J7q0laA%&#=i$x?Dgh1`Zb;fCgoMbs@QT4O0wRGiR!zmKsPcSFN}u`j$Td>2*9oNC$^I1f`B`>59-EBoT>*Dbn-YjA`SJ*`cv5IxAEBROT^NhW>#xJ);t)|T&Sr*8xdW|wmDjmLxV%!@)Hk1F*xfomAUT#gBOWu5rbwhT<UoNqKn-J$r?i&oP84Yqw7m!BIjiv9ACkH3zJ29_qK3;i00vmYQg}ZLW9j6FsB+JU;QkkVXFw@?z=7`?8O~fA_=mR1&?GX&$&JLT#&23rX^BvqjT|VTIH=UZj~%>X{{91-8P&9i?h?K))U>XGK6>+4tt4nLI?PjOT9MkIOqp(#1QljMz6`#_EzDIL*X52%Ws?2Yj+(1!7wHS#<!5xEZ@v1dhwlaRyEFW#%pv&{K4wDk9rDnbV}`au-|j#JET;-I%$jBzo@+U`7Mf5B-GWSm;!e47n+bozR7E0VqZ~v5xy}*0#zF0A<ZO{*DWvH=x`TsxsH~`Ov2Jd!ZQ(W3PKrPVgo;|L<qQr4=*ZDBjxsrAd{@3y3tDuX$(U6=723g3;WCslzIQn2(dS<@n$X?r{wi#_SUPwL%63Ql?`6cYg7|!QbDb*;INozyrdn@M>D)bv2&2f!>28`D#QTS8lmFI@3OeMwg@>E!xV@P#?aGJxCE_?M%g)MgqgV~ji_R`uI>;*fCKp)g&=NtoT1XEJ2azg@=~M1i&<g1#%)dv^{Xzq+*be$w;qlOe2Sb1=wKT{ecnu@u35q-UOjX>TdZ*`mAFCBgSr4rZjSLZ1^*iPyw%sg>Ahu_c>iBO)e~ftHb7x-VN|_q@%b-LnU<qfR?M$GRl?lZ{ej!pW;~54GXQp<${f6$2y>i}v>P6Y7w@{Q=CVPpO{)(My#flh(e7Elk>lm+U8)k{TJrK}s;&GxEhl4;-LUfp0HJ-8sehdof*^9Xk4#DBZJb0bq&X-%W2%vs6KaqDfa$u3s-8YO4(+*eGN5GD^3_)6s!Wo>&vG`lG|fsVS2xFDg5ds}=R5Nt-^g5+Q=|<8!D0Jiz<K^l%#Cxe*iw9ax`mF$h#mzr=}_!=z4AFQ=C)**COwUzSaZey7njZbO86a-wrT|a44s>MnOLx!B8L1QzW&>if#&TrLBpy9(o#9}Uve|h%E?EdCzO1z`b6^?@7r~8aTZE}IFjA|1?AdIHQ~h;@Po(#Kx_iT#D=>hdapx^z4edhg0g~{8*BDy#J?Bz>9XVA4zrD%o)9hh))DYOzbwcQnky_29VgA|?5{pZaueFwWx|F6_M!*5c*3^dQizt3JW^IqrC&Tcvho;_1(;)5VDr&m@h+3Yn0>5pXPo)o+`gd#r$!{gr5E&BOSW1(=Lip}vU=@<QMI5Bbz@x#c_``_!=K0;zA87Rw7y3z0kx#$4PgE^hh}s6qYnQ4ldS~$01bK(=ODa<6l%b%Ti{!g+fO1UX8AFUy9RCSw5q1x?GeDA3F;YK6>SQ{vz&mp3F-`tI9Uor@to^rJ>Gh9fxqET35Ra_gdlM?1(?d+ys6)*ORme%_$a?Iu7shOFh|Vfm0Cx5ytjz2BjF}IGl#-%$Th;<>#QvNvVpi01fnO!CQ%z$?}F^xCZ0cdWOpFLoqR;WWl7xj+*&KLW%C}C5+qlPP}b5`jcD;aX9Ua=F%N4q9*-CxtAubj{hRZ5>V2WcpH2T7ugYzXa7|Q|El&xb!4LCFygZhuN>Fl4w@cF2N=wML{Knd2Ny(|c$kFyo>m0KWS}CphNi}M))_uE&f?R`#X7+Q=D{MPI(5-;Eg5KKqzPKGk<p@v+^H1I~a|(=J&a$ACQS0JNUkgB&A%KOI(3B_|fupT#ozbZ&J4pjQO@6m`)*FWWC1|II%fmA~{~^`wbU{HJ=bPu@j#gREMYF8+e)HJL3hJ0+whmr2Z_Z+l*f5`7H)7`6Ljf-!*#B|N3Z-8EmQBE2ds4s){K8pDhUZ5+E0y@5M4PC7rWHW6pTC2}%}fU8hwB*zOK6>^z?Uyt4Ly~^UfLR3V**qM3pCm>dr*&FK9_3qA16^#bS~Xqf1(K*^$(n0&gUpUZCSKJ8e*;U#qQqZuV-n1@P=gJQsd)a@sUf^#4i80sv%^d$Y{p$nQux!f9DV!^>Z3wxQEV2!*r|DwEzr2$86%dfnA`s06CtKiYB1XALAmi@<S}@(K4{UYfQd{GXai=adf_HN8Tf%)b33G)YXi(J4vmH`MoOHT`oScERza1gE~~&ORxQx&CT)mgq<Xum;dzhcDQo38)yU@l<~%&;E(prk>F@L3|RBkeD7qXxPLUUiK#moW>SULOFwDDe`-RjK}1C@ALgtg2oB`dJs!y~;s`cvalEt`)-cml@xW$y;+4IGhF2Pk8sYjXk}dCXe#TIaKe4MlAH@MQcNSg0Wg|_FCy~aR5HpyLYBa>5Br<|SX(sN=@q!oN^gAKSJE7zBf!X4IHuEyCmJGBP0$0BTWrrgp1|`5b$=6~+Q|jxb`zWDjHg2-Q673|yfZ1z-t(m0LlA_Oje4B^uiqa*ZTw0jj!&Kz%c_f&Car#M|xPwKlfr~v;9r#sv3Dv}^uL>Z`(N*9;eAKFPj!7wohcj;A%z`zr*sK#pKAXlE%wCCx!#lO*CK`d;FY=(&JYi^yCV5xsksKc_mb8u>YcEpMECG|{pRLNHSQQ$4ESHS5o?&Q5x2&zaflvQ<>cR%pO0>;`nuzoZ11g8N%u)uuePEDvGNXVj$YqvLCVFo%sv&{izp(@Phy-{AE3N}%v0P1Z{cG8&uOjZ#UCYBir#k?j1PSz|ng0hz5?jI)CCE#3vAxDiYxN@)m)#*RgUHUc;T)$2a20L$4@ADpMkSk^w1hLND_Aoo^wl+_&CKy@RP*gWHAcd9MkMAJ25_e;k^+Z!!FE|A{9@4v<|*EocU=b@k3)ef@N`E@c5F>*7UD1xQcU!dfgH6uQYY--ehj7;qn@a&JYBmAP!>~+4JD|%%O9&b;>rr-o_WCDNw4}pLk42B9#6NXjYxK6a+$47M%~J1mKr@v6-KC*hCTh$5hXHx-v=o2=vpF(C?n=^Y2FcJH4ZFt^Xyu^DUg^-OCe%`ce|{4Q0-`UuR}vl+O~%_TsgitvjA*nvqz-Z-_W|TlTaol7hQ68D(O*&x;l2PMnUmTtVKR&yv&zAm-~?~^JV!xP#0<E$$1rO>ol0qKop~aexXu^yge=Y+{03*+5o^0p<irW3(2Np6*CCOj+Yg4L0WC2cp7cWPbzn1(tnH}HQLv=cp+BgEF=zL!)R&v?@-OG7MYunWRBwXNWn5QCsl!~%lj}UH)`seZs7<Lg?IDjUSX6BTb~@Yoe7fBI9fi1b|}YYT^8giF?Lf?$i3ECNUs#JQw`m1G%cSg1peI-Gi)T34j2BKh$J;PZ%x&<YdFA2dp=DfwKFRC*xO+hv{0yJ_4loTxc-&0eJU=K!mQK71C1>rRnPXVP3ZT%<|cK@%+h?9(Z$scg6Dwd9CeH<PJU64{YzE4!r}&gl`2ca_Dnlvprh_>jj)>ZRRi+n*_U#aRH|M;0n-f<3X$V9n+KB8bn)U2pS8bQ)up>r@+_7L^_!Xso*y$u%ICx38ULozjBwrBU*QS(ktQZ~&;`Y2xz9mLvWUV+g;hRxvg3RVRbF-&HXY|3f5tYg+Bc!)yCMCTdy@2(0c|PwH@`L00eu$}u$!O)p4w91O&SSFhLg;hssx#dtVp-t9Wnd{J=!zo7ffYl@6KM=@Kf70iHLu8ZRAgBk^WXW41)J&>dmLicXn#H&wW9iB(d({1P-0q!+dsQh~S0^-mb`(Mi6V{M7Lk9_Um-@no`v3bLnH28laT(;NxUnW5h1)Rx*~i{0?uce?vb~D9aN7C`wcu!C>Lmf$+ULbb?s0%ff6Ve&;|~&$jBDA`123051W7#uq5lDYBRhMXf=R?di7ZTL@+1`84&AQso+|G&2{?)RY*!Zbdrsv;)=D!wkg++Q1;Q4x3QyE63gj33W|eQ=(==0NL8=1xoq>lR^Z`!S+rREDWLgNb=)SznIbe1zt#s0~~-Ll9k*0Tiw6?^|fm2-z$aZs;vd!x!W40+2O05V%A;?>Zu>0nc~Za{II&l*uLd6_^~N=KCR>78rTWjbx_l&hvB#o<Z0;-Tdkbzp7u(tr+>%eT0<Y_w{0Eb?6DArMOBILocw9!$<@gp=#E`XGgZOF?SQ>FqT=F@z8|-*4GlP7X;lTD>o=rPimqp&50Fbzl^*(%x+=AL3War4+-Cm%DV@ClqnpAHyBD>fL%K9m{p9JupT)ZYb5ulSbanImKrwczGSUixaB30Fmgim4(M}}LI~!O%Q5;8MI*7M;WB8-+Q7o{LO^_)Y0QHHvP^ansFBHo$<%g*JmNQ%*YXX+Ha?G>|b{LxGzCa6-P@1e8TmQ{^+hBDQNs<hAZkXq)p;KmPFK!t|R9Iay;$C7rRaDGz8H`9=!C79BD2I3K<UL{1GC+PmZiyPgBc6s3O_t)0_AB^7==!XnYYCto9V(96UQn96n_Sl;!Z&p>iLB#xWYr8C3;dW_#VtK3#86gVNUI$ALvYaM+-FV!?@RX7t__YM<|V_BgNDp$Ry;^ufjmkhxRY`I7_;s`0@q}<95E)i-$<$(tp$Qst<_mf-XtKto(N<<Tr-Tp`K`iaA4Bi)B%TzpHmy+<mnL+!@33)NO*`acys=8BFC-7pzS9(eNgb3i*xb0+`!iXaW#C*gX0%8XWJ3gzO1Q`AF?f(!xvt<HdSU0A_IS3@Q=SDE(7`_3UdEo2p@~)Z_k|-vnZ&XdLHyDPU(i$+H325Cc`G%RWybtVk1W=%TQo?CAVFLR{#?Tvh&n+;8k;PL>n*O8w+vW|%F4q$-dh(lpXV2ydno}VD!8{(WwA$svvtPU-dcHCB^S5}jdq5Zb5r?w?FAb-90@6EPpeP74U>U^{6V>l5EG1^skx=puX%A95V9a(dLAb5U=7L1x1(qs3|zm2CBAD@sE0ml`F9;VPV0=zA&N$wO~90FcSNg_v3u|MpszwDoT-2)>x!G`(V?3cdE!l*Lk>hZ@HOCmfO+yx@<y}%JYU9e1IdZhrL5m2oX&{<2Gum`SwcB_SY}JiH3!R~uPW#=_f-C^)(|JJ^07J`#WR-jGCwzjkYYM0BGLZgf_l`Yju})I&OR!Ntq27=93tjL?bSsuIw$~L3CBY!_TJ=`|5LSEvBMG*2`ix(u=ex*l3NbacU~PF{G3`ebw;tETMsJUI~)Dybr>8s3`q_scp^WPdgL`hf7Bp|je76H@q-%D5dk@~Sx1+AU^BxFzyxBgV3VC;LU_h5y&?jDJ>y|YIuWdGT{h)P<g*IoL_}27jI7@~PF2vm_dueNg&lghDkl_O!!y@H=#-vlrcVh<8w4HwflAQ#SdC=f&H+Tq>bk<Iq9oQE@3T(?npNA(1)oH@4x*}XAq<G?jnuWeqKk}20`639Je&5eAV`Ogcj7=x9?$ALgqd0c2o3UC&9I~+1Qi8rEzN}_!)7MMg$|nWkD}wz16Nx->Fqd)2&((xUP=(<KYV?D!&`oLDUbp<tbP@)5PVicfE93KYx$ZclC)i4iNr5JGBhbibfutN2oiypy?>LTTY~(2T(42t5H(X5J4?O?e}LYhp!3FLCTO+yiWOMBin9xGnyrK-HgC3UJZW)i<wRwHoPzS=#O;tf3pOYvo>`xalE%A4D#oE8PAZ{voIJIcmm&#+Qb&{B8?mHQE?J_&s)nAiW;K;t!k={9e}f4juS$CoKz>3NPtsf)|3od(YiM{Y7yFpOgnTe4)`*-&JNf>s%8wEUH;jSg3%+;G-$hdo>5z_s?@c|x9&aE5#Cl6KBxWI;R|#J*aK04y6&>xJeXJ_WdIoaC3|q6FyaO$VWc*{JM|BS_btBe>%zjPINLO#2|5_BL{1g%LDhhO{hzMOa>|Zw^?oz$N>D8XqHFQryy!aqbhO9OdT8@PgiYBN70X9A|BKyzT#fGcrG_W8BGv=-ILIp7OyL13X0=kDOI$=*KljRmFkQ)wZh!v4LYB7aIt!}9Z1m3C7qpbwkic3!~?A@}OnLE8gGSmH6cd@;Kc)nq<F0#^PgTHing__D%O#D|)qzX2!W1l`;gVlDAds#%!vptOz{Bu8!24LxIdh{BdUq-??P3Q_wzBPbWoa~)b5WzJrJEAlL`f`L_m~h}0)NMh-c6rZy@&A>{*KaB4w-g2Ikd~_lh#Mb0<GqUuLbZ_k2U@}Hr3uw`l+YF+X$~{pYa=tqlFhbHho#_arJ*gQZJ{ZM5L=y!&)+!-iTR_bFVkgTzN|Ts|6N7L#?l6K|E|=1;$_IApck@<cX(jGUk><J>PrNT2MJQqViWD@rX&V1Nrdn=-h{koZ1@K02@kW-=0MKo`Nl%4yeb;-ZLDdHma(El(`?#T)WN9xx((0~Jvhyo&7uwituF7~w>-=dOT0|++eQ}WK(D-pOXP(E|Ei650?O?qn!B*aFnf!#xZWMS0|}0|9tExE)G(Gd3<a3O*tHEf?<l{t)3#{isS;m#DxhHg$yZ3SL7G)e3l}53@8IF7GYBKi$vJY<5rGtj3bMt{a#$JeI)`O@PF=y8KDLJ(HV}$OVYEbw5VaPS<Vh*%{Xy(*YpLPCu%yzt?@!Jun=C}AQeKv{5m`>K@dRWLBnV9!>9{HA>Oc>{z6i*@WsrC#vFWp=W&teOr<fI6aZ=V`!2L28HA<}EhwElrdhN#YbIzL^n|S7jcI-6hZ^`ka7SR4Xq9!duO}*JXW5Ip7P2@G?L1)q`84TMPKk@OB+l#k@jlm6Wro*DyIlp&b5v9Pvy5s>7bQU5SGY2u3&dTE7cI!O;*XUS9#N`PK#Tm_v<vOtXIppa#zOmHU*w*!8&XCd<2j!btySZHfN4069Hx6!8T;ni=(S)t#)v2ZW+i@(OIBZk+j?imsS#vcZ()=mdnTno&Q%Ou;ecyb<nED(8yzn?S;trIQrAH9LmJhlEsO`XH${1|!pU$k-O#h=M%K*!(<SsDy^aLyhWjq<QTkGVU#w&?ouY}&O<)MKyIyKysPtF?17C7TYSXsQv8DE>@I@-21Ma+<>nZHZl^CoqvY^Vtdrl_~k`05XUj$Ibgqyc{vk&>y-9nXS*X~?T06~3Rk_o}U1?p0_J7;_&#a_Ym;bD&sQu*H_auUs@krdD^Ov~5FC8@Y1tm-@7vK(V59{k_<UszI_}ruV6Ta@3-SQNjq1-yLa-sum2<8h=Y$h|&5Aa)L98{OiVeYzDPZ=(A9+!oFO0@Sj*+_WzUyOmKxr8x;k<cR|13L#<|zAV}pM6?576^~7>f(LWNwL!7XBTb-3SAY5mVOSDYnEnv1QjA2iw<<#7(PE)l=E~B>v7kfVcHi<(N*Nff4RO5`z42XfLTWl}96}a>EzIjy4Nj4ybd%`>U$P9Tqjx&e?8?g6Ss*nYRjJ=adGfDloO#f#0IRCe>p9SMsIFk$-9QN_sZM~TZc;lF-J7b+Vi&07;SM%+(T3iE{;#It_#pYwFOxI6+2rR)jza1Z)sYT$qB4xgK2{h^YJYO1VWrOY6x3U&4NS>%u$MO}`YC%8_M1O<CED<MuOya?Pw1RQJD5S3z$ujo|4Y@9o8T#8C^xj8x7K?kqdq2nkL;j6xk@c~3ZV8uYJIu-KmNw3jzOjozHV-)-2v#d)Kcr<xsQA?GGkS`6b06D*V7fKyQCCznY~8*!ZdKNx0=1V`+-5KX_AkGwldDMnOe_09xUUv<ckb2qg6rm~lDpV`Lty;Mts<J%TWI`lE=c`eD?J<T<aS*-sVc~DSoY|8wkNJH$$u0Fn7E;`DkDrq1aC^iy6TuM;9%2Uz(V{J3P6R0r64>Wv}TBf$nf$YshP_$Rj-*IzKd{s%?e`bmO<kHic8lT7GY_-cd#IVO{&IPE(V@7&$HFNSI0K(+!Ri_XcBn8N+Rux?sVRYv7)5G-Q?lK-XXO(H_Ghc7KTfS+2FbRgfa2l)6y}ZSB?5taeA@Wg5>zQ+30)>&7s0r@Q$#nv+5*zXOb*&S(Z(&ULs6rV&-+jf_n0onFdvCVsGfIcS@aOocXW+Ul{zbSPOGUFFfG)ccd$vZUnF(>Pyon%JNLy9RpKak9Semv*uRE!Rvn}SYFYo7V(<x8^r2;Jk^MqrgSkl_5Ok13#5!aw*q@)!$RazhiFgNUtuE^D27!jm#O>6L;o*7o5DeC?&bp0*(n2<H^2SK7?#&nD}PK_|JA+8LywN<{6nuLFMiZiS(u3Q<E-n@-hR%<HygO#l#S3$R5IjZ<dgO@J5EGazO3`>e;y_2=3TDU85HtuSNks0p$DIi3JC=0|Cpocw&#-&w~4~2I;8F_&dBFf!qvzDVcjB|%x&TSA;Z4+gPK+`W;g|*-9AdgXdQYdXxs-Oh5OIDI2$I1O4*&7>~~U?F_8cgT_UlS6q5cbQyDFF@Q0F_50ee4nJkkHcZezve#|u+t+Ld<)53c^Jaw_4{+Kf)d6JQorY;YotB-d?&@N|b!YO&R^aF_Kwa9?8F;4BFj9-`hAhj*sK(<UlJ=z~1_G^yQBHJqlN$12w@C`(Jl+@4>-*s~=QtKTJs=AOxFmbDnkX5gqzal|@okE?tz!i>M+6L_p5TjTN?bPPJOTkM@@VYcTB6+%%luo<rI!5iFCTo)GIWtRi4q3h8+>|hQKD|3%i+~N4R0Eq_BKT|v=4EMTe>*>67x1{y!V!glvJS&m#31XQr7!6|bTG^h4<}A}CWn9VMBZd{s@tQ`&+iBh0>yEiDSkSw%ZZ!HNryFbAs8(V9X_SUiOa^1%62CHiZ!0-WNiFkr+sn4#Bk8;8Fe4!eg^t6EM`;;qH`)^KMih`RZv6n>aNfmbfe<=i`{B5z3KTR9TNj5b}8Lh!-P}R(uLwvjRe;772iJwI+%DamFS|a*KHgGP}!AUg7+f+673?q!;?)^Y_RhXn-p@7Pdh)F6m5zVYrL(@A4__N@O%n9dggI_2FO9~b*Te+UHQ$*@`r!~leYJMy-u2(Wc93v!F4T=>K<=RzzgR#*X!MMpWEQ$D&0Ddxh7PocMjNepeiC*N(%{hjthp4|NC}c<6OhNkk6hoM(YRYI77XS8Ygc1gz5*%x)kai#hRJj!^gOLZ7dZ1UO#s=4|~zK&~cv$Du5%oZO)mVUP_3c!<pL}CC_or9Zge;TJmdKbhaP6W0P$4k{xHzahgQxPR7#C-eX5j{pTsJ-(S7bjYc9{)>wC*eBUTP$rAk=ekSIq>^e>I`nK*$Oz@BQ=vve5JK%&jrSf|r>=N;a{g^@T5)X|4A4tsEWs3nraifps3Jp1b%3d=lVB+zR_w>K=MKxY>V4R=#`=*-$YGDl~Fbh#LUL-68C<SY|-&yITbv+_~&&f%a+JHpU$KP=7emTIDKfp<4JRh{(Ml9m4Z;iN{3}1}4w$6%-_kUG2iDc4`Ni>2jVsRZZS&>7$HtNWFNxBu}tpbm`3Fn~Q=_YR_E6@w)ek%el!CLF1i2NZxd6Znp%xxTn<@uMzGsT>*1Bppl{a6r_>qQN4_F?i0cM;ge7>u*g=|&SnCQ<(7RHcIcwALri!h+-CrnBXcjl>Cp*Hn_cEv&R`+=8ob+5ynoi_q1c3DG^W52%f;qu@`9%jH3#U5P!o-A|U(ufmL8Z}3NlU;s=af@V?zor)VfD&7`U$WZQwd&cR>)sV7_Nb1nWQx=llB_xhC$CfnW2pT0X%!J$qy6W|Uzmvej#?43yux(AgJsoeA1`)g-FE$cRhbZvFw105ZT_PZc^4xY$bER2z6Fuax*7H%KCi-feTZfTLT|1UM@7$0;2~Q#N`lAP)Y5$9{c)qCBtyZ+Ov>lL{F~4!;Soz2r^q__|1dB24;@pnvIzrt6QKyLjS`Vsx9o+^uNQWR^2L{PCaQB>s70T3Yc1_wMrRByrPvL;;;2JB?7g04gk1Uxl<VXC=!aLAQh~-(e<=Em=1kl+VrnZCv*pqd6figtaGneXb^$;p~Sw@FZ$0VRIO5CRgamC@QKVa3*<|rIOmfA4i*e>)Cs=;dwoO<Q@)oWJ3s`SgQ{CCPe)Fna@V6yQm!Fh)AgZGoP#u(@@N$tTm{iZ*x&E%bSpXij|*ODDgX7OZPbKlTJ=;4GVYR?4Rrf}J&hja_5`=6OM<aDs;Sn2<wdSV%beP_hKrff-g(1o){!~ibKQj@VQP`Yj#{1KLWau5Hw^XId??mzYipa&=hBaJAB4o$47<yfTzOB!g|Z@39YD@n?8NxXRzZtQ1>-3M8l^#*xexPj$%DW&Q>q`>)R;-N=UTI!;A;l|X$mxx$<Zu%<9VFk+^+TDuw6x9OwdfVz8+$5nCHO0H!{NhMv3>Wai_iGt*+A&qGf=yW}S8^Pgc@CHQu=fwnIaPKjY_q7LPAqf;KywC|ICafWjN_&Dt)+k*y1vgltSBFf4RW$)4*_=Zo8J0f7fafb2G7PNBXhZ^z?z{E1oSG?&&D7;b}|Eb*Y01^UZ&K4&B}&eW0J;(uHXCyRqMZJ-+iR4yejXb6NT!0AlrsDHbaz3uQQQ<8dd#Fi3!QtgrY!^)?ErTLfpGVQpH58dA%k5kd|jJcgmZ{g`~ovBC6DO;DBLTP|7M)xC&<V<F7O%jB}lm6K7VMjlkrpYqLW3_5_0;eR$F>F{~DBXQh`~5L;)Hj9P^-f*Ojzm~O};g?oWa6EXtyS~iPvwJ;+=gyI2lOVK}q&|r2|%<2mm^}9p3^`MKt9HtBY^Zsv#>|Fno&hQ2^k`VQL*0u*rSlRAlR;=M)mvydB*jzOg#B^bFoa=r>nQnym^jv*jO?4xe<eb^~-6&pNjJN8<klK1KKxjoJAIp8;fdD(o1^<)d+N{6_YzG#gWSDOQ!nbPdKmw7ZJ!48`c2QyY9G&QfJFZV|*y>#~NxmrWW!cLU<Dl&hDt0LCwTm#1*KxPrW38X*(i4r9L6az7ky{)Kp~ooIl3LMxym<)Y@*5c2sFX2NHk*Nn5|)=~#-0)K;=rT|bpRynp36(xRtl{K4N1qGz@jv^@oPkAHjbr9khZNXxud<=b9=i37@a4rj!$89{U$E+)Yw&ORYaGyNCdX-iSo9o=_KVU>q+N{-qMA_`&7u0iGhf4W=(2UQ>z@Bf{J7sjLk-e+rOz0bFm4mJ(Ftb%I*3+d)1OWOlz&HMCyRyXy{F&LctuGo}N)I{nLYc;d!%2S9<wAfU$In9s*fCij0U+sRp(d<saE~jV^da1BkY>#^aS!XTE})?Vm<OypY(HlWg}AoM5>P7kA64Md%s0wo{N@%B@+M4&O-C3Vn7@YP4TZj#Z+O6ZRT+#hglfc8C5aSY|qzyMdTWwOJ5#*l$Is0(`!S{Z1od?=aeVO6n^v6uRa)FgQel7d0T#Zi*Eu^k@%ZU*7uMMK~%nr&-uh9SiBIWGUT_kXfZ&j7zc-J5X=_^d^C9V(bcOU>L)>wPE0UEEcL#T)5Zu&QVtx!|Q0s#CHqyxO0-1G|$=Kc2z-uTAWEKp8f-5@W5S?;pu^hCb8@tk%CSoL=OkyS<SPIbx26^tOvkkbVg-rM&Qp}<ZT^bTO5_D9%ei`_W-XQ$Uz%vmrv+9fdo0@t<fSbylc>hGSXI@x29?mV?cK5K_6326)LoBO)Ag@+zQw?ISZ$F9Ay<e2<9pDOCv>|+xLCCQ<op#+o%F)?lHxcmJ!HjW~g(5A(non-<0y6Ov}b5D?Fjq+y9P7u>`n~A4PzVl5ZN$bZfh8JeO$j*_U7sAlXGSjQmhERt{$(Udm%DYI9wPaIlMYL{((?3u9hRxGOthH?m<QRSy}Br82-HWn7T=zM}HjFc-f;_{^dslaRZ%mK8Q%voA6tEg@~FRB9yhxH;ZFK-X|AX?wnj#ySB~Wl?A@*n_jBkCNbt4N@!fgI7y>c*u07VBTzZfo6ojMZ-<Z>r=<10Xg>gg!`k{EA9lwd{4!`<IXd+M9NQ(gI>D>5!}ZLi0<q1OkwxcHXpWEKC&)$UaYQNFHERFijm-&@Xs5e%>%u)4aP+xK<)*wrD~<HnT|bFEg4R@a2;@`B8plix+EcFyXW{*VD?lXJ_-bg#S{m8h$W`A-PrqD0MXc*(K0GtEN0t~`1ldeJ@)NVb(H*|F0B1(D+kYbm^;s}QcaC*GE7s2^1jLLJ8KVW#8+HF-rZOf7W4<pW~8F+r=?>F(kMd&*}PUpEmfZ`dn~yoq6q^N;y*V1XMMOTI;B9Xp|>bJyX|th2A?-rx}HL-0qQUnpYug|!2Lj(1!>~|S>EpyJN(9F;y2b>OLXrSFo6+11R+F^LO&4qrf;xEpw<lPHHoMIotmP&+%Ts^KY%aUOZFV%u8ME1ukS9>JrDq*%W=GzCmOCaz$3*=wc7ah%CC~p`chHoD*4|S5KDH^IgD$h8O&x9lzqpw7w40L-{Rp|L+ME+Xd@8FVSzOw<J8PA(79MYAtXni+ZKooV>bZO@$!~?GO{7Me+!jxC4cAIT7i+ze;-AM76f~hA3D1^YZbT1cW=*3TX_FYtvCoim_Wix)g3oaBA~y80lYJZY+c%=L`yjN7DvBB1mX(|D8A&+vs8`&Q)}8mUX=|B9Tg60%eA-6nf-EU=)cO$4FZn>B_+Te^&GF>F?%?QR%MEl*?#b~Bs|RZz_p3T0RP!c@5#Go47oknD9!{{<eeQVxkSg2#3jZxerC-UPto8I|B7%?TDgmnP;-6x?_k)G=u?YdSptky>WXIG&+Np!GXM~!RvXL)k<G{_Oeo{sBK46)5Q6?`G`g{Z+Eab77l3EgWeJpiHS^h3whgd^01|~Sn6tPJ_XHk4n$T=gk{yhU0hjwIKop6#Xa>0hGL#>*E-mDFTG@o>F<e#`>D1{Y37NR?TvL@DN!)ZfgI#VPQZ)8JC5l<bI*IvgN^Q}A9)v{LBV*~qb*(7K%P-0oOzt*UG?=a&s*s))#mJ+7S$BAVpDh=8hjQG}0i;A*E*)ThRpV0*_ZJMgf&YPDXqC}Dz;8wt?O|H`$!9xRB;-lTTl}V_3#QB{xOhP#ReHX$x;hb~3oH5<5cIN~H5*6VsM>R1K9;tm@#=L!x~={SaBf-O)}65ngyJ+?-@myi!>jPxe~d!=YZ&ma|Mf%Q3JM4_iW1k9d&U1_SBDAaW}qA`QKC|^pyuS!#qHdL^cLs6-0ZYT%Fvo!dATA5+G?XW-`k6{a+YOEd_SD@BV*tj?=6SUumR6amH}-{+PlGR%^zW<cvY1uNd;9yd}@*4z?vT?BYfn*4^41*Yaccl2!pfEzW=FrXXAmY>VYf(j~asWVnZlEX>19}1g;4Ch|Tw`p)Gj&FS|DR-`>^2SN$l6Ui){V1^R7-CuW1tSB~zTo%}L-Y`B`%0hxRl5KVP~kN7y<kuIA&GKi5LlCU&26xzh-j{Hn1#zM})oh}@XVMo4;Ys~QT)L$ffz`9gejOy=J<Z9L+5v(D07Iv7QH6pwiUu{-f1amS0)fl&$PGj`N;k-V~ddRtvqcJV^gzUtLsZ=)f>Dg)%Vh-T7<DM7mU*rgw!Oh}Ur?6+LKU^yE0>6(nLpkO8cR7e0+@TPiW$&<Z_;i^MyLRKEt9!BCtA|S?0!W3%F|}CY>@$NJvTb#7ZhP!FmjziZ<<Qj}jc9F#`nz?Vc31oQ_0H>I{;JIvF`lz}@Bo`}r5DxH|A|U$fDNID?bS1m1#y#aTEG08OuN_RlVrR18`+(`sXHaZm+r#ujpmA<xHf=rwoCrLw*fw*TnFU6Ko1exxNF*34I!a@n1+=p57vUp2LZPjLp^Me8=l4miKeoU^<F|O{ME@xUpJLk6VIvjFt&)aoGGXdx#l)dZuq$DY@mY3?h7uKrY20=;&lB>#P*jeLonXzF0aljY2N3)??wtaV=ntMYf@eEfGCFiEIZy3QqaohwJQAY-aqa|FMtpkVT6~7cyHNk@0P;6>aKiv0THDPxw^Z=H{~t8DZ>*=r>a_j6^4A~of+Ue-q3cekW@J*qU=Fx0{V7xng$vG@kwZaDy1{E68?i9rL&Bs;wCzyS?|eAnS8>#!p%+yq>P#Yuj{sY*$t$}%vYit*i7tz{n_!X1cFgx*r!X0q>N)C?(x+$yhhhpyhd0gyb>&IHnxxqecSfCD*HI*W~9>mDy>>J=B%xGj>~o3qI7kSgq01P$2iztP~DcOUvSN#Kyh7Wdnm9n^jLNju~+aV$@gkfAhxMmOVEe-3RX5Xl)1(72lEPfez4TorbTG$yY7S~EDTQ?kP?VJ{VBfs#;igue}|>E2p1x7q<}TZ3xO!G0<1LHTlX9|n;*O>)j58%{(3;7yqCXCk<pnO&lmZ}{nRv>Jc+j7tMhfq6jnw3rg|2Vt_4Ehkmt&EKmUTlzIZz41d7|5rfMXy#WBPw&P{6<@pvRI<hBj*xZ(5OAch#ldd;;73W{q4KCjR_7Ou%w)luSqnCB}2g_Kg)Uja~|5PRJ>+<|h-$iTkcObjZXq&64leAL631VoQ=HCq<LgC(+>4k+8cLLl2aJvlSRyPQNWde;Hh>be7lQK>M>eSXlT3oAf@9FfC85`MaI^{A=^zGENOJ;^<SI{JV|x}(If<Em(K3LWyazhs^TJpyNGn9r|RX6i+V>4w}oDt@Qh`k=yORf5W-?ZIfUFl8}QRS-Yt`_tDv;Eh#{KWWbCPzv%vkE8jp_7in99@4SYllEYeKegFv2COwkPC#B`G;2i{>F=Y=%Crjl%-Y=K=w0b07Wj6J=6s|9O-&>E1;I4}99?IXpqmG%TG3$VaGnjZC8ES0e(KDoV6j3~Y!r07=d2zHT6KaQ;HEdVx}nO&(W=t|WoD)CO4|Bu7e|}eJ=%7aJ1=pK+kzjv8#Pm91(!^C;@Xs%@fIk9V&8P@QoP~QXjs@JnUET;++FYx?Pcjj_BQT!K@X&v)QFRT<5)|0l%~_@@ONU`%ouVM1TiKECYkq9up))1g5W`08pCZ@JOijRcPNiuNH+M@bO^XK)qIO%9T3j<fXA(BZYBG+=y2_8QnX0kq_W~zNUMN{$GOs+?s5H@l-yYVQuIWT4S*l0U0oO#aPYYaS_P8SA5uI=cIpcXiqlnT;m%MoeCknjv@9J31-?7w&j%Rvg&D1<(S2P1g1i2gjx~`k4f8TR1fppZf6#6kbiME2iVQ>SPR@;6sXUO+yY~w;apMe6DP?lzMCsb~zJFyXw6MPuyC65oPgS5o!&ankOP~M5d+SimKc4cj*b8jWK6|kO!&@)WxWt4E?CdwjLs0fVh74E-%^uFb`qoAlGmbI~mDusM=u3arIRJAO<0V-))_p8DAue<}IX$i~6PE#EOCV*i?QoZ(g1Aq4eMzCIFd&OGoQ!;f`ut+KQviZj`S_OT>grX;oj(TlWLaj-=|Bj0YG+5H{qnNwGUCfb{85RLuGwUBYJ<8itZ7)c-S5s080SeR=9+J#urhG-%g6v^Fa8LR>t62%ewxT7ZZ%0}`JSpYiwfCSH;QAYjymoEI|QgVhOY{22ZoM*fZ#spW~)5FlSvq2rVsH!?yJGuA-q1$X({VHM`+f>bs&>>+Qh-S>AC9e)f=;&jYCW{g?Hcf?Cft?pL)D$0zi)uHA@~9_o#16al9JoVE7GiV(aJI*`mzInZ+MFQ`!l7@!^@c_7yrq;`5c2>|H|L&|?s);+7FV^59#b_}6aOgj3?09DVhWpf1}TOdf|a)=95gYPdr9<8icZ69Ix-IlAab0xo_85K{i+vo|!DH`<+C{I|`H$89^DB7$&ZA+UT<>n)kd-j@zd?bE*kvr1b%(O*^dl*)k7Q}VFTHO7a@w4T)uFx1WBH<9Xlze@lw(J!YnRcK8>aoN&`dD~!HM3C;E?8a#nI>V4Z-(usqEKHGX<@Lwh19OGmF(ofQeLc+n`pA)_`v&GBLssrLu);AqztTu@-W^kyRnL;h$e#5^0KNOIwSY&v)K=EvE4>W8`?u8F%<_a-^Xq7EQ`e+ILghq5CdI#Ly?E<T4q7sro-}kP4unQI@~Hs%Y~8VL`zA`=M6w4O8tfef+FlFbPyKsow}^vHhz=E|xS^Tu@JdOnXT#@oSXH*_$<`a=Z;oEv4C|LI(O7q;3YLW&WtL~$oRi|vUpj!(bk_e6BB^I!aFYR7JNvW$pXSt!B?w~WELT1E1%A=-rx!6-MQjg?(<e+SWHkst2(VxL(g{sy#q7l9H_Jbxi_e@&Y0xqx*`K57P6A6+a~_`)GHo$8uSg<|!Ry>af$U63x4qvrEHQc@?u^G_bQ4tT7TDt8#z>9(9@upw+7=!Zil!0u%c1ID#4^WP?>wAvp@6?1y=+JQgpQC6re<&Y=TL`3pxC;F=>f0kj*eaCnPNiCJH=saBRHm`n`~q5BnMl8#*=6r2bWKaS0~zNr_RKiPFUuxvclnZQu79Ls$inb_aZ+r`WUzS)y819%;3W;xm$S-7Ky4*Ryb@3!Z1S{ek5uHdd6O9r49<*n6-$;FWB4AFCo>`!=*+l#glar$1@+374g;L&DCbq0vQQ#Dd-~`b22d#v@Zj3bEdQOVQ*}zG5($~hj#uqV=XD=lEa_|&gynm#tH?1IboZW8^^?>)*YSY!+Y0+2+B2ZCz`W#C~k7gCE*tr6{i$e`Mn<gxEaYl_3W(Zgu2Xcw<O|qH`g2dcgB>7$(|jk;}b8^we%A=Tja0~k}>Ivw?i79KXB9>A1&t2;bWC({Y#(1tw99qwU!Y8h9u(l2MBPlYdIAcNsYH}iw&W18w{9wj+raxVjXGQCr-8Xw8az+w62($NwNoI%U_%YDQ@Ab;0;RVO1_NmHE+M+A3ln^X?_MF8o$273paF>#EF^SLM9ee4d5u^_o<VtaiH4*N@h}5C?(r{miMOdHT`)Zh$h*{=4l;5a-HhxWq2YnM6Z~p7{b^Q0&mz^ilxPMr3#OlqBL%-x?4AHdmK|c)Z^(5u$`&fMXrB3camxJ;oWUHyBsVJEWuKmSsc5Y(+1hWR2DDVI9V|Td|=3%0e_>U8vKfr^Eav&h`ve(=Pp~}5XmLVCLCWQhp}rr*(O3dJ0;EgpJ=$F0KTb@WpmSzwaBt9_1d*kC9pAeufBceo`rJPm~`#)Zk!Ix3cNz~?sl}jY(y3(WG;|ZVf68wj_I;=M#k%Dgd<C@OvHb8x$Sr}J-GKY2W1vysh)w4k@D0smTDm3wL~B1;g6qq08MK19YwF*DU`DvlMQzg#Ot|HEz~&2PBx-~vG`m-JqS*NK0T)WMb|oT;NT5#EvSG|{Zh1xN)5)|hb~P*nDOhnebnH;y3-CS<iTnJg)A-U0^dPo&Q!^evP1%EFZ$kIE`R~Y0wwm`Qc*&h7@XWh9!>7aQz=0=tJAI)HBdaaG{`uC=10+!(d(P8atDox)FW(%%j>YQP(9yJJ>KWzbZ}<;Rz}ZTGLK%@_noOeE7*%XH#<apSs~=Yb3T<dl)Z@W{b0e$OP0AaLWvF!ZynVGPAFCew>YqONv1Z<Qg296F_At!wSKm?#0A~q*R7ugm7k#TzMzeeIOLu2vl0&e%7*(fk;l49g2c8<CXZ>t1GS7@n@}uEuL2%ePVjlS*uk|YH>y-s4J@>g%XRE#dS?&CW5tfgca=e_elnsG#@mnX%A=m=p&7T#Vio1P+;}vx%~)Pxf|kKL$snZ^$xkoAnv09HwCc@OjMN~_8hjm}C76w|SgZ2qxnk#44DFc?X~u-<Sn8a4^I7x<p-zQ;+Z`gVqM>_n-Wkt*mB^|iR0>E)>9PsKh^+_uOlGqOf1+c>5rxMK-uGSgDmqwBVW3yxM|Pj@Lt|%S+K0as#*Q{ErXe&K)zPPa=bxJVTZWTkEg3YdW4zo3$c`F)lUT=gpV!e+357jkbV0N#yO9Sif5<ix(YzV<Gh;@uw;xpmLY`o4uZFW%sPrhU(uDR;97;zvLUNY{`ZOdwziCmnt*=V~+^b_#3}^UwYdtDVt*uLxy;cphgP76TNgD;}$K<#cf^{!Oqmz%As=#rG^45x`=BS*!Jz=tuJ(1aXZ;%o7v6H<gxJ%$;OQteEOjeQ&Bd!2Wco$IUMSmdo*+|7%Y8}&dtzV1Ubgasx*9<C1!1+e@XUIoV8DHiI%_3KZ|7Um`)+&VnO#RYO@bQ^=U>VSF3)aYzMxSQ$6tzD129Zos^WB{j)NyKQ${0(F8i&Gvlz3iRq4vNOznLry4L{#AF^{utOX@@!SKSp3y$B4KUB*OxvEYp4dhq3qXg(KIo?Zq*FZYL}pMkWbm9G9oqg0syf((8`w|0otaSrk}(v7?LC99D%#h(URx!O9<mA9wL;me7$d)0yWX@s{UNi8{cL9`EUy$_O!7d>ItEic5;@~{rBXK=9IZ%pArH7`j{8|1^MMohMa`We7Bj_}R%urrzgS(BH_pri8}cg#bI%xzdfo>-59mjF{&H5Xo)v;5;-2pu^j1nvXA)&rzT$_Ll&3A}!EoPir^Us+j@HEQmm;O6FzpjqNsRIL^7B{~jpw?iu_jy>8A_nWd<Y)Y<wojFO7Z|6^O(xK2S!i@$L%}C;$axozQZ+x_W4b>iJFdtF1%A2`NJHHKRh!B;{kBZ{2L+=h8zp!cCVUr<TC7jjx!vOcUbmve>S$5;FiK3jkePU8+$a8P!)WpA5u6jOi!|72t_Cj?iiVpTSm~*2{@^L_;$kWD^pSIHtrJ%5paLiR(!dJzaA$vk38HU;jVh;^g{C&uAQeC{by+Hc*I)^~*0(?Lq2!Ml&y1J~j#m&L-Y3X$69w`Xo5xI)idQLjFgjZ{OD7?VN8%i|>RtZ3}A@8s;Da1Yl9a$&yOEQ^T>~5}9&g*n!J}~00#T(oGDooNWS(_k)q%>lEVP6H0dn0&pn)edR=UkGsuLIa)6{o~E`ej_4P+CO#O2N2XaaGXmM#1m=X8{N^!_SQKljcz?BhpNFGdcm=9fC|sFY0<Hh0me60DH2`2xKDhu~htXxw7+kMDOm)_p%xQ3jbn%Un|(zlvThl@!&HDx(@7MiVt6+=;B2pGyBV0$bp(7vXZ%evF}g<bGjsb#ovP)E*X6{zzy`hq)Q5v6nCA)`4yOHXZR4eL3Giufa@WO2F%Kz$<fNOH{(trA?`tdi%d7}cHY2g#hDT11beYQ<p{z*J+-2gP&faxZfU<)j;>dhc7O3#GXHz`<nHF*r8gcv6S@-e#{Hz*hFeUYPPj-?hIbEObtZC0*D*WiLGD^7;xJ}2EdMlodoCdL>z;v1%VtO(HZZB_GfKMt%dVQ09T0rA&N%GZab8c9Npf9<%MV$AK3h5Z_+g4;=%FM8erq7{GM;0tb#S>cuYXw$+r;5t<C=!YOl!p>EHVok=6ue`>K{d*1wOF|aL14I8Pg#|BAGbZV%E$Od8}A#W6^J77rK%${jgpS-z{(0_8BWKfyvokZ4^<J$J3&?{jq-V40GA*qBlY9({K0aLt~D>I_c1advzR6&08vmrnp99n;TPi!QuCm6*)B8AT?LDK)R!jTB}od&87L(kwab3H61-40>>}kQ!62k*U{?)A@kzgS&11;#HrweIo+uaX~x8M*qlxpl}b`<gXQGx`6?*%0L<DB)s*u%f?}mdzEPNV%B{RmUO+3N?NH3+ZQVqJVfB$t@c1V{t3;hEF$BdGzZe~KS`iPcu~)gDb_Z985mW8CY1oo9&lcy}?>M(#*e~Oa0MTU8m3}e{5>8j*13@^vaNB&Q*UsAT`+@$IQS$>3A)JK%!h88SX<av6F^d>B=EZTVQz|4kRkEq1i)~GjawwKHN7k=W3c*TdS2SecHA#HU0H;_E80kB6VywXlF<7TFYFUp@k+Zi@9<g8klVI}DUB2(X61ApZYI8y(+Zom~xS%GqJ)@hJ6PKz}&<-@VCx|tBb|k}A$6f5@o4$<`kd#@9EDbOUpLcG@m?kAf{rGs({)?QE_!V`yQPw9~Vw3;?yoqZZ_H|&000G0M0f3+a(R0qSvBYQl0ssI200dcD
```

## `panel_288` `R2` Column (min=`18.635436` at idx `58`, sha256 `abf85d21638d02cbb47728cd13c7c36a01db9779c820ea006b79280362ee582d`)
```text
18.766671,18.740215,18.693497,18.727648,18.835050,18.771386,18.782054,18.725468,18.747534,18.764205,18.674420,18.756629,18.767164,18.778468,18.740925,18.759470,18.697404,18.722913,18.728614,18.704230,18.748047,18.733053,18.759904,18.725103,18.727726,18.787504,18.763080,18.725221,18.806503,18.748126,18.719549,18.718750,18.717882,18.758069,18.733349,18.729798,18.827272,18.763849,18.755859,18.704190,18.720348,18.727746,18.730686,18.805279,18.746745,18.794014,18.676886,18.769995
18.776278,18.670573,18.735717,18.728821,18.739919,18.760999,18.777482,18.736229,18.762666,18.767243,18.635436,18.768269,18.755958,18.739208,18.791686,18.715515,18.817284,18.687796,18.657769,18.732402,18.829072,18.779731,18.802813,18.805023,18.745482,18.733546,18.792140,18.758108,18.729147,18.700087,18.785196,18.684186,18.746469,18.742168,18.719421,18.780599,18.741418,18.752417,18.793659,18.757142,18.713601,18.746074,18.813684,18.794231,18.714844,18.761600,18.724550,18.754932
18.759529,18.724767,18.769176,18.719342,18.776357,18.766720,18.725694,18.757260,18.698903,18.738479,18.716225,18.740836,18.749842,18.721966,18.751519,18.756747,18.695115,18.762902,18.788865,18.764836,18.772352,18.710622,18.770084,18.761245,18.740866,18.767637,18.781408,18.724886,18.754616,18.741300,18.714449,18.732225,18.786735,18.712023,18.762074,18.683633,18.751194,18.793620,18.699120,18.736289,18.754710,18.759233,18.726242,18.797447,18.758681,18.729522,18.748816,18.697068
18.766789,18.768900,18.721571,18.768782,18.704762,18.802004,18.748797,18.711016,18.806266,18.723110,18.740175,18.693734,18.713364,18.764875,18.716343,18.743450,18.760081,18.773960,18.757576,18.729778,18.771958,18.766197,18.741655,18.723840,18.750365,18.770912,18.738202,18.723090,18.732185,18.775055,18.816387,18.776515,18.831045,18.731929,18.678642,18.713621,18.720387,18.761521,18.791312,18.717882,18.715672,18.712733,18.664477,18.764323,18.736466,18.731080,18.780737,18.743588
18.728595,18.805634,18.754005,18.815952,18.685823,18.772022,18.744890,18.775253,18.831045,18.726405,18.741398,18.822108,18.761561,18.741813,18.755948,18.786162,18.765664,18.736821,18.707268,18.752762,18.758365,18.775765,18.719658,18.784446,18.759766,18.781645,18.769926,18.752545,18.773063,18.771149,18.763534,18.769334,18.725931,18.771465,18.714222,18.731120,18.778468,18.719914,18.679786,18.766177,18.719934,18.724037,18.767741,18.770557,18.751401,18.796747,18.760417,18.682765
18.766454,18.770291,18.744871,18.695174,18.680082,18.782256,18.730469,18.756353,18.756155,18.766858,18.742622,18.763336,18.769393,18.746814,18.725872,18.812638,18.712871,18.735085,18.699653,18.704151,18.784485,18.701330,18.741556,18.703579,18.748377,18.789220,18.698198,18.782207,18.756944,18.781013,18.769901,18.747001,18.799958,18.662899,18.752012,18.850418,18.750025,18.768229,18.717823,18.805398,18.784485,18.713739,18.679135,18.732481,18.699160,18.806917,18.719342,18.690952
```

## Provenance Script (`derive_stats_provenance_v13.py`, sha256 `ebd1c7d6b53a5c0ab282c15be6d9ff10a64b797a6d6b6b5d552a5ce5f718bcf8`)
```python
#!/usr/bin/env python3
"""First-principles statistical & constant provenance verifier for SHA-256 r=40 v13.
Simultaneous MP-EB grid97 (Maurer-Pontil 2009 Thm 4, fixed a-priori 97-point cap grid
2^(-k/4), k=0..96, clip y=min(g,gc)<=g, union alpha/97, ZERO empirical max!) +
range-free DKW (alpha_s=alpha_f=0.0005, total alpha=0.001) + exact tie_loss=(MC-1)/2^27.
Pure ASCII, stdlib Python 3 only, zero hardcoded host paths.
"""
import csv, hashlib, math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = 56928; C = 48; MC = 1186; WD = 512; B = 16384
MAC = 5490000000000; K_MAC = 1 << 45; WIN_P2 = 65536
BASE_HIT = (141056 * 202752 * 0.125) / (1 << 128)
LAM_NEW = 35959.5177 * (M / 36864.0)
TIE_LOSS = (MC - 1) / (1 << 27)
DED = 5e-5 + TIE_LOSS
GRID97 = [2.0 ** (-k / 4.0) for k in range(97)]

def mp_eb97_hist(cnt, n, scale, fac, a=0.0005):
    ln = math.log(2.0 * len(GRID97) / a)
    best = 0.0; best_gc = 1.0
    for gc in GRID97:
        s1 = 0.0; s2 = 0.0
        for v, c in cnt.items():
            g = 1.0 - math.exp(-fac * (scale * v / (1 << 33)))
            y = g if g < gc else gc
            s1 += c * y; s2 += c * y * y
        mu = s1 / n
        var = max(0.0, (s2 - n * mu * mu) / (n - 1))
        val = mu - math.sqrt(2.0 * var * ln / n) - 7.0 * gc * ln / (3.0 * (n - 1))
        if val > best:
            best = val; best_gc = gc
    return max(0.0, best), best_gc

def dkw_hist(cnt, n, scale, fac, a=0.0005):
    eps = math.sqrt(math.log(2.0 / a) / (2.0 * n))
    items = sorted((1.0 - math.exp(-fac * (scale * v / (1 << 33))), c) for v, c in cnt.items())
    prev = 0.0; q = 0.0; rem = n
    for g, c in items:
        tail = rem / n - eps
        if tail > 0.0:
            q += tail * (g - prev)
        prev = g; rem -= c
    return q

def lcb_all(rows, r2, mac=MAC, mult=1.0):
    n = len(rows)
    h26_c = Counter(int(r['h26']) for r in rows)
    f25_c = Counter(int(r['f25']) for r in rows)
    fac = mac * K_MAC * WIN_P2 * BASE_HIT * r2 * mult
    qs_mp, gcs = mp_eb97_hist(h26_c, n, 1.0, fac, 0.0005)
    qf_mp, gcf = mp_eb97_hist(f25_c, n, 8.0, fac, 0.0005)
    qs_dk = dkw_hist(h26_c, n, 1.0, fac, 0.0005)
    qf_dk = dkw_hist(f25_c, n, 8.0, fac, 0.0005)
    fn = lambda q: -math.expm1(-LAM_NEW * q) - DED
    return {
        'mp97_s': fn(qs_mp), 'mp97_f': fn(qf_mp), 'gc_s': gcs, 'gc_f': gcf,
        'dkw_s': fn(qs_dk), 'dkw_f': fn(qf_dk),
    }

def main():
    p288_path = HERE / 'panel_288_r40_b5_k20_2p39.csv'
    p288 = list(csv.DictReader(p288_path.open()))
    r2_min = min(float(r['R2']) for r in p288)
    p_path = HERE / 'panel18k_v12_realcode.csv'
    rows = list(csv.DictReader(p_path.open()))
    bs1 = sum(int(r['bad_s1']) for r in rows); b0 = sum(int(r['bad0']) for r in rows)
    th = sum(int(r['h26']) for r in rows); tf = sum(int(r['f25']) for r in rows)
    mp = sum(float(r['p']) for r in rows) / len(rows)
    print(f'panel18k_v12_realcode (n={len(rows)}, sha256={hashlib.sha256(p_path.read_bytes()).hexdigest()}):')
    print(f'  bad_s1={bs1}, bad0={b0}, tot_h26={th}, tot_f25={tf}, f25/h26={tf/th:.6f}, mean*2^39={mp*(1<<39):.2f}')
    print(f'  R2_floor={r2_min:.6f} (panel_288 sha256={hashlib.sha256(p288_path.read_bytes()).hexdigest()})')
    print(f'  TIE_LOSS=(MC-1)/2^27={TIE_LOSS:.10e}, DED=5e-5+TIE_LOSS={DED:.10e}')
    res1 = lcb_all(rows, r2_min, MAC, 1.000)
    res0 = lcb_all(rows, r2_min, MAC, 0.875)
    print('  1.000x LCBs (a=0.0005 each, total 0.001): ' + ' '.join(f'{k}={v:.6f}' if not k.startswith('gc_') else f'{k}={v:.6e}' for k, v in res1.items()))
    print('  0.875x LCBs (sensitivity):                 ' + ' '.join(f'{k}={v:.6f}' if not k.startswith('gc_') else f'{k}={v:.6e}' for k, v in res0.items()))
    assert bs1 == 0 and b0 == 0 and min(res1['mp97_s'], res1['mp97_f']) >= 0.390

if __name__ == '__main__':
    main()
```

## Real-Code Panel Harness (`b5k20_panel_v12_c48.c`, sha256 `2e44aceb5a5a0be60b669eaaf53999fa96c7bb801b905404559c006e064245aa`)
```c
/* Real-code SHA-256 r=40 B5_K20 panel runner bound directly to r40_v12_c48.c.
 *
 * #includes r40_v12_c48.c directly so K86_A16_M, K86_E16_M, K86_PM0..5, K86_PV0..5,
 * K86_CORE_*, B31_DK, k86_w16_at, k86_d11_at, and verify_phase1_core predicates come
 * verbatim from the audited freestanding C99 attack engine.
 *
 * Fresh disjoint 18,432-core panel:
 *   4,608 x 4 dids, ci = 600000 + 8192*did + idx, seed_tag = 0x20261231d1000000ULL
 *   DEN = 2^22 * 2^11 = 2^33 per core (32 lanes), zero overlap with prior archival panels.
 *   Note: holdout_nonce = null (non-holdout empirical heuristic scope, H6/H9).
 *
 * Pure ASCII, C99 + pthreads.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>

#include "r40_v12_c48.c"

static inline u64 sm64(u64 *st) {
  u64 z = (*st += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}

static inline void stp_arr(u32 s[8], u32 w, u32 k) {
  state8_t st = {{s[0],s[1],s[2],s[3],s[4],s[5],s[6],s[7]}};
  st = sha256_round_val(st, w, k);
  for (int i = 0; i < 8; i++) s[i] = st.w[i];
}

static u32 check_stage1_bad(const u32 SL[8], const u32 SR[8], u32 w16_val) {
  u32 bad = 0u;
  bad |= (SL[0] ^ SR[0]) | (SL[1] ^ SR[1]) | (SL[4] ^ SR[4]);
  bad |= ((SL[1] & g_pre_core_xa) ^ g_pre_core_xa);
  bad |= ((SL[2] & g_pre_core_m_a19) ^ g_pre_core_a1_19)
       | ((SR[2] & g_pre_core_m_a19) ^ g_pre_core_a2_19)
       | ((SL[2] ^ SR[2]) ^ g_pre_core_m_a19);
  bad |= ((SL[3] ^ SR[3]) ^ B31_DK);
  bad |= ((SL[5] & g_pre_core_m_e20) ^ g_pre_core_e1_20)
       | ((SR[5] & g_pre_core_m_e20) ^ g_pre_core_e2_20)
       | ((SL[5] ^ SR[5]) ^ g_pre_core_m_e20);
  bad |= ((SL[6] & g_pre_core_m_e19) ^ g_pre_core_e1_19)
       | ((SR[6] & g_pre_core_m_e19) ^ 0u)
       | ((SL[6] ^ SR[6]) ^ g_pre_core_m_e19);
  bad |= ((SL[7] - SR[7]) ^ g_pre_core_de18);
  bad |= ((SL[0] - w16_val) ^ (K86_A16_M + SHA256_K40_16))
       | ((SL[4] - w16_val) ^ (K86_E16_M + SHA256_K40_16));
  bad |= ((SL[1] & K86_PM0) ^ K86_PV0) | ((SL[2] & K86_PM1) ^ K86_PV1)
       | ((SL[5] & K86_PM2) ^ K86_PV2) | ((SL[6] & K86_PM3) ^ K86_PV3)
       | ((SR[7] & K86_PM4) ^ K86_PV4) | ((SL[3] & K86_PM5) ^ K86_PV5);
  return bad;
}

static inline void build_s17_core(int di, u64 *st, u32 SL[8], u32 SR[8]) {
  u32 w16 = k86_w16_at((u32)di);
  u32 a17 = K86_A16_M + SHA256_K40_16 + w16;
  u32 e17 = K86_E16_M + SHA256_K40_16 + w16;
  u32 u[6];
  for (int i = 0; i < 6; i++) u[i] = (u32)sm64(st);
  u32 bL = (u[0] & g_pre_u0_keep) | g_pre_u0_set;
  u32 cL = (u[1] & g_pre_m_a19_inv) | K86_CORE_A1_19;
  u32 cR = (u[1] & g_pre_m_a19_inv) | K86_CORE_A2_19;
  u32 dL = u[5], dR = u[5] ^ B31_DK;
  u32 fB = (u[2] & g_pre_u2_keep) | K86_CG_V2;
  u32 fL = fB | K86_CORE_E1_20, fR = fB | K86_CORE_E2_20;
  u32 gB = (u[3] & ~(K86_CORE_M_E19 | K86_CG_M3)) | K86_CG_V3;
  u32 gL = gB | K86_CORE_E1_19, gR = gB;
  u32 hR = (u[4] & ~K86_CG_M4) | K86_CG_V4, hL = hR + K86_CORE_DE18;
  bL = ((bL & ~K86_CG_M0) | K86_CG_V0) | K86_CORE_XA;
  cL = (cL & ~K86_CG_M1) | K86_CG_V1;
  cR = (cR & ~K86_CG_M1) | K86_CG_V1;
  dL = (dL & ~K86_CG_M5) | K86_CG_V5;
  dR = (dR & ~K86_CG_M5) | K86_CG_V5;
  SL[0]=a17; SL[1]=bL; SL[2]=cL; SL[3]=dL; SL[4]=e17; SL[5]=fL; SL[6]=gL; SL[7]=hL;
  SR[0]=a17; SR[1]=bL; SR[2]=cR; SR[3]=dR; SR[4]=e17; SR[5]=fR; SR[6]=gR; SR[7]=hR;
}

typedef struct {
  int did, ci;
  u32 bad_s1;
  u64 h19, h20, nB, h26, f25, bad0;
  double p19, p20_19, p26_20, p;
} res_t;

typedef struct {
  int n_per_did, n17_log2, n20_log2, lanes, threads;
  u64 base_ci, ci_stride, seed_tag;
} cfg_t;

typedef struct { int tid; const cfg_t *cfg; res_t *all; } wjob_t;

static void eval_core(const cfg_t *cfg, int di, int idx, res_t *out) {
  int ci = (int)(cfg->base_ci + cfg->ci_stride * (u64)di + (u64)idx);
  u32 w16 = k86_w16_at((u32)di);
  u32 d11 = k86_d11_at((u32)di);
  u32 t12 = (di == 0) ? 0x0040a000u : (di == 1) ? 0xffbf6000u : (di == 2) ? 0x003f6000u : 0xffc0a000u;
  u32 tgt25 = 0u - d11 - t12;
  u64 st0 = cfg->seed_tag ^ ((u64)(ci + 1) * 0x9e3779b97f4a7c15ULL);
  u32 SL[8], SR[8];
  build_s17_core(di, &st0, SL, SR);
  u32 bad_s1 = check_stage1_bad(SL, SR, w16);

  u32 s18Lb[8], s18Rb[8];
  for (int q = 0; q < 8; q++) { s18Lb[q] = SL[q]; s18Rb[q] = SR[q]; }
  stp_arr(s18Lb, 0u, sha256_k40_at(17u));
  stp_arr(s18Rb, 0u, sha256_k40_at(17u));
  u32 r18_kL = s18Lb[7] + sha256_k40_at(18u);
  u32 r18_kR = s18Rb[7] + sha256_k40_at(18u);

  u64 N17 = 1ULL << cfg->n17_log2;
  u64 N20 = 1ULL << cfg->n20_log2;
  int lanes = cfg->lanes;
  u64 per_lane = N17 / (u64)lanes;

  u64 h19 = 0, h20 = 0, nB = 0, h26 = 0, f25 = 0, bad0 = 0;
  for (int ln = 0; ln < lanes; ln++) {
    u64 st = (lanes == 1) ? st0 : (st0 ^ ((u64)(ln + 1) * 0xbf58476d1ce4e5b9ULL));
    for (u64 k = 0; k < per_lane; k++) {
      u32 w17 = (u32)sm64(&st);
      u32 a18L = s18Lb[0] + w17, a18R = s18Rb[0] + w17;
      u32 e18L = s18Lb[4] + w17, e18R = s18Rb[4] + w17;
      u32 t1Lb = r18_kL + S1(e18L) + CH(e18L, s18Lb[5], s18Lb[6]);
      u32 t1Rb = r18_kR + S1(e18R) + CH(e18R, s18Rb[5], s18Rb[6]);
      u32 t2L = S0(a18L) + MAJ(a18L, s18Lb[1], s18Lb[2]);
      u32 t2R = S0(a18R) + MAJ(a18R, s18Rb[1], s18Rb[2]);
      if ((t1Lb + t2L) != (t1Rb + t2R)) continue;
      h19++;
      u32 w18 = (u32)sm64(&st);
      u32 a19 = t1Lb + t2L + w18;
      u32 e19L = s18Lb[3] + t1Lb + w18, e19R = s18Rb[3] + t1Rb + w18;
      u32 r19_t1L = s18Lb[6] + S1(e19L) + CH(e19L, e18L, s18Lb[5]) + sha256_k40_at(19u);
      u32 r19_t1R = s18Rb[6] + S1(e19R) + CH(e19R, e18R, s18Rb[5]) + sha256_k40_at(19u);
      if (r19_t1L != r19_t1R) continue;
      h20++;
      u32 w19 = (u32)sm64(&st);
      u32 a20L = r19_t1L + w19 + S0(a19) + MAJ(a19, a18L, s18Lb[1]);
      u32 a20R = r19_t1R + w19 + S0(a19) + MAJ(a19, a18R, s18Rb[1]);
      if (a20L != a20R) { nB += N20; continue; }
      u32 s20L[8] = {a20L, a19, a18L, s18Lb[1], s18Lb[2] + r19_t1L + w19, e19L, e18L, s18Lb[5]};
      u32 s20R[8] = {a20R, a19, a18R, s18Rb[1], s18Rb[2] + r19_t1R + w19, e19R, e18R, s18Rb[5]};
      for (u64 q = 0; q < N20; q++) {
        u64 r0 = sm64(&st), r1 = sm64(&st), r2 = sm64(&st);
        u32 Wb[6] = {(u32)r0, (u32)(r0 >> 32), (u32)r1, (u32)(r1 >> 32), (u32)r2, (u32)(r2 >> 32)};
        u32 bL2[8], bR2[8];
        for (int z = 0; z < 8; z++) { bL2[z] = s20L[z]; bR2[z] = s20R[z]; }
        int ok = 1;
        for (u32 r = 20u; r <= 25u; r++) {
          u32 wr = Wb[r - 20u], kr = sha256_k40_at(r);
          stp_arr(bL2, wr, kr);
          stp_arr(bR2, (r == 25u) ? (wr + B31_DK) : wr, kr);
          if (r < 25u && bL2[0] != bR2[0]) { ok = 0; break; }
          if (r == 21u && (bL2[4] ^ bR2[4]) != B31_DK) { ok = 0; break; }
          if (r >= 22u && r < 25u && bL2[4] != bR2[4]) { ok = 0; break; }
          if (r == 25u && !(bL2[0]==bR2[0] && bL2[1]==bR2[1] && bL2[2]==bR2[2] && bL2[3]==bR2[3] &&
                            bL2[4]==bR2[4] && bL2[5]==bR2[5] && bL2[6]==bR2[6] && bL2[7]==bR2[7])) { ok = 0; break; }
        }
        if (ok) {
          h26++;
          if ((u32)(s1(Wb[5] + B31_DK) - s1(Wb[5])) == tgt25) f25++;
          u64 st_chk = st ^ 0x517cc1b727220a95ULL;
          u32 fL2[8], fR2[8];
          for (int z = 0; z < 8; z++) { fL2[z] = SL[z]; fR2[z] = SR[z]; }
          stp_arr(fL2, w17, sha256_k40_at(17u)); stp_arr(fR2, w17, sha256_k40_at(17u));
          stp_arr(fL2, w18, sha256_k40_at(18u)); stp_arr(fR2, w18, sha256_k40_at(18u));
          stp_arr(fL2, w19, sha256_k40_at(19u)); stp_arr(fR2, w19, sha256_k40_at(19u));
          for (u32 r = 20u; r <= 25u; r++) {
            u32 wr = Wb[r - 20u], kr = sha256_k40_at(r);
            stp_arr(fL2, wr, kr);
            stp_arr(fR2, (r == 25u) ? (wr + B31_DK) : wr, kr);
          }
          for (u32 r = 26u; r < 40u; r++) {
            u32 wr = (u32)sm64(&st_chk), kr = sha256_k40_at(r);
            stp_arr(fL2, wr, kr);
            stp_arr(fR2, wr, kr);
          }
          u32 diff = 0u;
          for (int z = 0; z < 8; z++) diff |= (fL2[z] ^ fR2[z]);
          if (diff != 0u) bad0++;
        }
      }
      nB += N20;
    }
  }
  double p19 = (double)h19 / (double)N17;
  double p20_19 = h19 ? (double)h20 / (double)h19 : 0.0;
  double p26_20 = nB ? (double)h26 / (double)nB : 0.0;
  double p = p19 * p20_19 * p26_20;
  *out = (res_t){di, ci, bad_s1, h19, h20, nB, h26, f25, bad0, p19, p20_19, p26_20, p};
}

static void *p3_worker(void *arg) {
  wjob_t *w = (wjob_t *)arg;
  int total = 4 * w->cfg->n_per_did;
  for (int g = w->tid; g < total; g += w->cfg->threads)
    eval_core(w->cfg, g / w->cfg->n_per_did, g % w->cfg->n_per_did, &w->all[g]);
  return NULL;
}

int main(int argc, char **argv) {
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 1;
  int threads = 32;
  const char *csv_path = "panel18k_v12_realcode.csv";
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--threads") && i + 1 < argc) threads = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--csv") && i + 1 < argc) csv_path = argv[++i];
  }
  cfg_t cfg = {4608, 22, 11, 32, threads, 600000ULL, 8192ULL, 0x20261231d1000000ULL};
  int N = 4 * cfg.n_per_did;
  res_t *all = (res_t *)calloc((size_t)N, sizeof(res_t));
  pthread_t *th = (pthread_t *)calloc((size_t)cfg.threads, sizeof(pthread_t));
  wjob_t *jobs = (wjob_t *)calloc((size_t)cfg.threads, sizeof(wjob_t));
  for (int t = 0; t < cfg.threads; t++) { jobs[t] = (wjob_t){t, &cfg, all}; pthread_create(&th[t], NULL, p3_worker, &jobs[t]); }
  for (int t = 0; t < cfg.threads; t++) pthread_join(th[t], NULL);
  free(th); free(jobs);
  FILE *fp = fopen(csv_path, "w");
  if (!fp) return 1;
  fprintf(fp, "did,ci,bad_s1,h19,h20,nB,h26,f25,bad0,p19,p20_19,p26_20,p\n");
  for (int i = 0; i < N; i++) {
    res_t *r = &all[i];
    fprintf(fp, "%d,%d,%u,%llu,%llu,%llu,%llu,%llu,%llu,%.12e,%.12e,%.12e,%.12e\n",
      r->did, r->ci, r->bad_s1,
      (unsigned long long)r->h19, (unsigned long long)r->h20, (unsigned long long)r->nB,
      (unsigned long long)r->h26, (unsigned long long)r->f25, (unsigned long long)r->bad0,
      r->p19, r->p20_19, r->p26_20, r->p);
  }
  fclose(fp); free(all);
  return 0;
}
```

## Fano Harness (`measure_fano_w15_v12.c`, sha256 `ff54eeb93af1c955bcd8dffb2548d1a9ee9465969ae726720e6bfe75ffa6dc4b`)
```c
/* Measures grouped-vs-IID Fano factor of the W[15] K=64 cube (bits [4,6,7,8,9,10])
 * directly on r40_v12_c48.c's w1_build_oc + w1_oc_delta_w15 + w1_run_outer_128x512.
 * Pure ASCII, C99.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include "r40_v12_c48.c"

void independent_uniform_random256(u8 out[32]) {
  for (int i = 0; i < 32; i++) out[i] = (u8)(i * 23u + 11u);
}

static inline u64 sm64(u64 *st) {
  u64 z = (*st += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}

static void reset_lfsr(void) {
  g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
  g_w1_lo_l12 = 1u; g_w1_lo_hi = 0u; g_w1_b17_l12 = 1u; g_w1_b17_hi = 0u;
  g_w1_b18_l12 = 1u; g_w1_b18_hi = 0u; g_w1_b20_l12 = 1u; g_w1_b20_hi = 0u;
  g_w1_b22_l12 = 1u; g_w1_b22_hi = 0u; g_w1_b24_l12 = 1u; g_w1_b24_hi = 0u;
  g_w1_b28_l12 = 1u; g_w1_b28_hi = 0u; g_w1_b30_l12 = 1u; g_w1_b30_hi = 0u;
  g_w1_b11_ok = 1u; g_w1_b13_ok = 1u; g_w1_lo_ok = 1u; g_w1_b17_ok = 1u; g_w1_b18_ok = 1u;
  g_w1_b20_ok = 1u; g_w1_b22_ok = 1u; g_w1_b24_ok = 1u; g_w1_b28_ok = 1u; g_w1_b30_ok = 1u;
  g_win_eq12_hi = 0ULL;
  g_w1_cb_mode_recon = 0u;
}

int main(void) {
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 1;
  const int NG = 256, K = 64, NI = NG * K;
  u64 rng = 0x20261231f1500001ULL;
  double sum_g = 0.0, sum2_g = 0.0, tot_g = 0.0;
  u64 tot_eq12_g = 0;
  for (int gi = 0; gi < NG; gi++) {
    u32 z[4]; for (int k = 0; k < 4; k++) z[k] = (u32)sm64(&rng);
    u32 u[6]; unpack_outer_b5k20(z[0], z[1], z[2], z[3], u);
    w1_oc_t oc; w1_build_oc(&oc, u);
    w1_oc_w15_base_t ocb; w1_oc_w15_save(&oc, &ocb);
    u64 gc = 0;
    for (u32 ci = 0; ci < (u32)K; ci++) {
      reset_lfsr();
      u32 dw = ((ci&1u)?0x10u:0u)|((ci&2u)?0x40u:0u)|((ci&4u)?0x80u:0u)|((ci&8u)?0x100u:0u)|((ci&16u)?0x200u:0u)|((ci&32u)?0x400u:0u);
      u32 w15 = W1_K86_W15 ^ dw;
      if (ci != 0u) w1_oc_delta_w15(&oc, &ocb, u, w15 - W1_K86_W15);
      w1_dfs_ctx_t ctx = {0};
      g_w1_stop = 0u; g_win_f12 = 0u; g_win_f13 = 0ULL;
      w1_run_outer_128x512(&oc, &ctx);
      gc += ctx.f13_cnt;
      tot_eq12_g += ctx.eq12_cnt;
    }
    double x = (double)gc;
    sum_g += x; sum2_g += x * x; tot_g += x;
  }
  double mg = sum_g / NG, vg = (sum2_g - NG * mg * mg) / (NG - 1);
  double fano_g = (mg > 0.0) ? (vg / mg) : 0.0;

  double sum_i = 0.0, sum2_i = 0.0, tot_i = 0.0;
  u64 tot_eq12_i = 0;
  for (int i = 0; i < NI; i++) {
    reset_lfsr();
    u32 z[4]; for (int k = 0; k < 4; k++) z[k] = (u32)sm64(&rng);
    u32 u[6]; unpack_outer_b5k20(z[0], z[1], z[2], z[3], u);
    w1_oc_t oc; w1_build_oc(&oc, u);
    w1_dfs_ctx_t ctx = {0};
    g_w1_stop = 0u; g_win_f12 = 0u; g_win_f13 = 0ULL;
    w1_run_outer_128x512(&oc, &ctx);
    double x = (double)ctx.f13_cnt;
    tot_eq12_i += ctx.eq12_cnt;
    sum_i += x; sum2_i += x * x; tot_i += x;
  }
  double mi = sum_i / NI, vi = (sum2_i - NI * mi * mi) / (NI - 1);
  double fano_i = (mi > 0.0) ? (vi / mi) : 0.0;
  double E_win = 70626.8, M_cap = (double)R40_MAX_CORES, F_cap = 256.0;
  double z_val = (E_win - M_cap) / sqrt(F_cap * E_win);
  double p_gauss = 0.5 * erfc(z_val / sqrt(2.0));
  printf("FANO_W15_V12: NG=%d K=%d NI=%d | CUBE f13=%.0f eq12=%llu mean/o=%.4f fano_grp=%.3f | IID f13=%.0f eq12=%llu mean/o=%.4f fano_iid=%.3f | ratio=%.3f | E=%.1f M=%.0f z=%.4f P_gauss=%.3e\n",
    NG, K, NI, tot_g, (unsigned long long)tot_eq12_g, tot_g / NI, fano_g, tot_i, (unsigned long long)tot_eq12_i, tot_i / NI, fano_i, (fano_i > 0.0) ? (fano_g / fano_i) : 0.0, E_win, M_cap, z_val, p_gauss);
  return 0;
}
```
```text
FANO_W15_V12: NG=256 K=64 NI=16384 | CUBE f13=31614 eq12=0 mean/o=1.9296 fano_grp=107.821 | IID f13=33692 eq12=0 mean/o=2.0564 fano_iid=45.652 | ratio=2.362 | E=71802.2 M=56928 z=3.4700 P_gauss=2.602e-04
```

## Standalone Freestanding C99 Engine (`r40_v13d_sp_c48.c`, sha256 `9495ca6493e14d16fef4e96108fe06bb1e06703322aba28056a469b69e4925bf`)
```c
/* Standalone freestanding C99: R=40 K86_128x512 v12 (mem=20, adv=9, single-fn inline=1)
 * C=48, MC=1186, M=56928, WD=512, P=2048, VOFF=862, D4_BYTES=593, D4_ESC=6, cfc_cap=16
 * MODE=3, C27Z=0, W14_FIXED=1, lin_qlo3_wp(200g), w26 Gray sflip, cached LFSR12 ok, ch-aware CAS(19-d,29)
 * MAC=5950000000000 (N_P2_SUP=6), P1_G_WIN=462914271723913344, P1_CAP_EQ12_HI=118000000000
 */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 1024u
#define P1_W15_CUBE_K 64u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
#define P1_W1_CAP_B11_HI 0x02400000u
#define P1_W1_CAP_B13_HI 0x12000000u
#define P1_W1_CAP_LO_HI  0x15C00000u
#define P1_W1_CAP_B14_HI 0x25000000u
#define P1_W1_CAP_B17_HI 0x09800000u
#define P1_W1_CAP_B18_HI 0x12C00000u
#define P1_W1_CAP_B20_HI 0x09400000u
#define P1_W1_CAP_B22_HI 0x04C00000u
#define P1_W1_CAP_B24_HI 0x04C00000u
#define P1_W1_CAP_B28_HI 0x01400000u
#define P1_W1_CAP_B30_HI 0x00C00000u
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b11_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = ((~(v >> 24u)) & 1u) & b;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 6 (NOT/const/shift free). */
static inline u32 bcmp_b13_lt(u32 v) {
    u32 b = (~(v >> 25u)) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_lo_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 8 (NOT/const/shift free). */
static inline u32 bcmp_b17_lt(u32 v) {
    u32 b = (~(v >> 23u)) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = (~(((v >> 27u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b18_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b20_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = (~(((v >> 27u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b22_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b24_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b28_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b30_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 28 (NOT/const/shift free). */
static inline u32 bcmp_p2_hit_lt(u32 v) {
    u32 b = (~(v >> 3u)) & 1u;
    b = ((~(v >> 4u)) & 1u) & b;
    b = (~(((v >> 5u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 9u)) & 1u) & b;
    b = ((~(v >> 10u)) & 1u) & b;
    b = ((~(v >> 11u)) & 1u) & b;
    b = ((~(v >> 12u)) & 1u) & b;
    b = ((~(v >> 13u)) & 1u) & b;
    b = (~(((v >> 14u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 15u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 16u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 17u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 19u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 22u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = (~(((v >> 30u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline u32 bcmp_p2_fp_lt(u32 v) {
    u32 b = (~(v >> 0u)) & 1u;
    b = (~(((v >> 1u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 2u)) & 1u) & b;
    b = ((~(v >> 3u)) & 1u) & b;
    b = (~(((v >> 4u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 5u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 9u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 10u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 11u)) & 1u) & b;
    b = ((~(v >> 12u)) & 1u) & b;
    b = (~(((v >> 13u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 14u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 15u)) & 1u) & b;
    b = (~(((v >> 16u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 17u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 19u)) & 1u) & b;
    b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 22u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = (~(((v >> 27u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = (~(((v >> 30u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 28 (NOT/const/shift free). */
static inline u32 bcmp_p2_cd_lt(u32 v) {
    u32 b = (~(v >> 3u)) & 1u;
    b = ((~(v >> 4u)) & 1u) & b;
    b = (~(((v >> 5u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 9u)) & 1u) & b;
    b = ((~(v >> 10u)) & 1u) & b;
    b = ((~(v >> 11u)) & 1u) & b;
    b = ((~(v >> 12u)) & 1u) & b;
    b = ((~(v >> 13u)) & 1u) & b;
    b = (~(((v >> 14u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 15u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 16u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 17u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 19u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 22u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = (~(((v >> 30u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline u32 bcmp_p2_pair_lt(u32 v) {
    u32 b = (~(v >> 0u)) & 1u;
    b = (~(((v >> 1u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 2u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 3u)) & 1u) & b;
    b = ((~(v >> 4u)) & 1u) & b;
    b = ((~(v >> 5u)) & 1u) & b;
    b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 9u)) & 1u) & b;
    b = ((~(v >> 10u)) & 1u) & b;
    b = (~(((v >> 11u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 12u)) & 1u) & b;
    b = ((~(v >> 13u)) & 1u) & b;
    b = (~(((v >> 14u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 15u)) & 1u) & b;
    b = (~(((v >> 16u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 17u)) & 1u) & b;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 19u)) & 1u) & b;
    b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 22u)) & 1u) & b;
    b = ((~(v >> 23u)) & 1u) & b;
    b = ((~(v >> 24u)) & 1u) & b;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* collision-gates-v3 exact 2-input Boolean gates: 63 (NOT/const/shift free). */
static inline u32 bcmp_p2_g1_lt(u64 v) {
    u64 b = (~(v >> 0u)) & 1ULL;
    b = (~(((v >> 1u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 2u)) & 1ULL) & b;
    b = ((~(v >> 3u)) & 1ULL) & b;
    b = ((~(v >> 4u)) & 1ULL) & b;
    b = (~(((v >> 5u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 6u)) & 1ULL) & b;
    b = (~(((v >> 7u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 8u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 9u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 10u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 11u)) & 1ULL) & b;
    b = ((~(v >> 12u)) & 1ULL) & b;
    b = ((~(v >> 13u)) & 1ULL) & b;
    b = (~(((v >> 14u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 15u)) & 1ULL) & b;
    b = ((~(v >> 16u)) & 1ULL) & b;
    b = ((~(v >> 17u)) & 1ULL) & b;
    b = (~(((v >> 18u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 19u)) & 1ULL) & b;
    b = (~(((v >> 20u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 21u)) & 1ULL) & b;
    b = (~(((v >> 22u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 23u)) & 1ULL) & b;
    b = ((~(v >> 24u)) & 1ULL) & b;
    b = ((~(v >> 25u)) & 1ULL) & b;
    b = ((~(v >> 26u)) & 1ULL) & b;
    b = ((~(v >> 27u)) & 1ULL) & b;
    b = (~(((v >> 28u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 29u)) & 1ULL) & b;
    b = ((~(v >> 30u)) & 1ULL) & b;
    b = (~(((v >> 31u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 32u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 33u)) & 1ULL) & b;
    b = (~(((v >> 34u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 35u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 36u)) & 1ULL) & b;
    b = (~(((v >> 37u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 38u)) & 1ULL) & b;
    b = ((~(v >> 39u)) & 1ULL) & b;
    b = ((~(v >> 40u)) & 1ULL) & b;
    b = ((~(v >> 41u)) & 1ULL) & b;
    b = ((~(v >> 42u)) & 1ULL) & b;
    b = (~(((v >> 43u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 44u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 45u)) & 1ULL) & b;
    b = (~(((v >> 46u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 47u)) & 1ULL) & b;
    b = ((~(v >> 48u)) & 1ULL) & b;
    b = (~(((v >> 49u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 50u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 51u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 52u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 53u)) & 1ULL) & b;
    b = ((~(v >> 54u)) & 1ULL) & b;
    b = ((~(v >> 55u)) & 1ULL) & b;
    b = ((~(v >> 56u)) & 1ULL) & b;
    b = ((~(v >> 57u)) & 1ULL) & b;
    b = ((~(v >> 58u)) & 1ULL) & b;
    b = ((~(v >> 59u)) & 1ULL) & b;
    b = ((~(v >> 60u)) & 1ULL) & b;
    b = ((~(v >> 61u)) & 1ULL) & b;
    b = ((~(v >> 62u)) & 1ULL) & b;
    b = ((~(v >> 63u)) & 1ULL) & b;
    return (u32)b;
}
#define P1_CAP_F13_WIN 1125000000000ULL
#define P1_W6_EMIT_CAP 256u
#define P1_CAP_F12_BW 1000000000u
#define P1_CAP_EQ12_HI 118000000000ULL
#define SUP_RADIX 1000000000000000000ULL
#define P1_SUP_EQ12_HI 165ULL
#define P1_SUP_EXT11 400000000000000000ULL
#define P1_SUP_BW_EQ10 120000000000000000ULL
#define P1_SUP_EQ10 8000000000000000ULL
#define P1_SUP_S3_CALLS 300000000000000000ULL
#define P1_SUP_CHEQ2 20000000000000000ULL
#define P1_SUP_R5 20000000000000000ULL
#define P2_SUP_RADIX 1000000000000000000ULL
#define P2_SUP_RECON_E12_HI 80000ULL
#define P2_SUP_RECON_F12_HI 80000ULL
#define P2_SUP_RECON_E11_HI 800ULL
#define P2_SUP_RECON_B10_HI 400ULL
#define P2_SUP_RECON_E10_HI 80ULL
#define P2_SUP_RECON_S3C_HI 2000ULL
#define P2_SUP_RECON_CH2_HI 125ULL
#define P2_SUP_RECON_R5_HI 125ULL
#define P2_SUP_A32_HIT_HI 1156563432ULL
#define P2_SUP_CD_HI      1156563432ULL
#define P2_SUP_FP_HI      1508337651ULL
#define P2_SUP_A32_PAIR_HI 35998151ULL
#define P2_SUP_G1_CAP 8541202019534755ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
#define LFSR12_TICK_OK(lo12, hi, ok, fn) do { u32 _fb=((lo12)^((lo12)>>6u)^((lo12)>>8u)^((lo12)>>11u))&1u; (lo12)=((lo12)>>1u)|(_fb<<11u); if((lo12)==1u){ (hi)++; (ok)=(u8)fn(hi); } } while(0)
#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 64u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 64u
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP 32u
#define P1_W9_CAP 128u
#endif
#ifndef P1_S3_BTUP
#define P1_S3_BTUP 64u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 41943040u
#define P1_S3_TOT_LEAVES 6400000u
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP 33554432u
#define P1_W6_DFS_ITERS 207692544u
#endif
#define R40_BATCH_DRAWS 16384u
#define R40_CORE_CHUNKS 48u
#define R40_CHUNK_CORES 1186u
#define R40_WIN_CHUNK_D 512u
#define R40_BARREL_EXTRA 704u
#define R40_BARREL_LEN 1216u
#define R40_MRG_ACTIVE 1698u
#define R40_MRG_BUF 2402u
#define R40_MRG_P 2048u
#define R40_MRG_VOFF 862u
#define R40_MAX_CORES 56928u
#define R40_PAY_WHI_WORDS 48033u
#define R40_SORT_PAD 65536u
#define R40_D4_BYTES 593u
#define R40_D4_ESC 6u
#define R40_KEY_SENT 0x08000000u
#define R40_KEY_DRAW 0x10000000u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_CFC_PER_G1 16u
#define R40_P1_DEDUP_CAP 1048576u
#define R40_N_P2_SUP 5u
#define R40_WIN_P1_LOG2 39u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x06880C20FB833D80ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x000004FE3D7FF400ULL
#endif
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K40_0 0x428a2f98u
#define SHA256_K40_1 0x71374491u
#define SHA256_K40_2 0xb5c0fbcfu
#define SHA256_K40_3 0xe9b5dba5u
#define SHA256_K40_4 0x3956c25bu
#define SHA256_K40_5 0x59f111f1u
#define SHA256_K40_6 0x923f82a4u
#define SHA256_K40_7 0xab1c5ed5u
#define SHA256_K40_8 0xd807aa98u
#define SHA256_K40_9 0x12835b01u
#define SHA256_K40_10 0x243185beu
#define SHA256_K40_11 0x550c7dc3u
#define SHA256_K40_12 0x72be5d74u
#define SHA256_K40_13 0x80deb1feu
#define SHA256_K40_14 0x9bdc06a7u
#define SHA256_K40_15 0xc19bf174u
#define SHA256_K40_16 0xe49b69c1u
#define SHA256_K40_17 0xefbe4786u
#define SHA256_K40_18 0x0fc19dc6u
#define SHA256_K40_19 0x240ca1ccu
#define SHA256_K40_20 0x2de92c6fu
#define SHA256_K40_21 0x4a7484aau
#define SHA256_K40_22 0x5cb0a9dcu
#define SHA256_K40_23 0x76f988dau
#define SHA256_K40_24 0x983e5152u
#define SHA256_K40_25 0xa831c66du
#define SHA256_K40_26 0xb00327c8u
#define SHA256_K40_27 0xbf597fc7u
#define SHA256_K40_28 0xc6e00bf3u
#define SHA256_K40_29 0xd5a79147u
#define SHA256_K40_30 0x06ca6351u
#define SHA256_K40_31 0x14292967u
#define SHA256_K40_32 0x27b70a85u
#define SHA256_K40_33 0x2e1b2138u
#define SHA256_K40_34 0x4d2c6dfcu
#define SHA256_K40_35 0x53380d13u
#define SHA256_K40_36 0x650a7354u
#define SHA256_K40_37 0x766a0abbu
#define SHA256_K40_38 0x81c2c92eu
#define SHA256_K40_39 0x92722c85u
#define B31_DK 0x80000000u
#define K86_DW15  0xf0ffe000u
#define K86_DW14  0x0a020000u
#define K86_DW10  0x14044aa8u
#define K86_DW4_R 0x8013bf80u
#define K86_DW13_R 0x7fec4080u
#define K86_W15_L 0xb0577440u
#define K86_X12   0x676597b4u
#define K86_X13   0x8014c080u
#define K86_X14   0x1e020000u
#define K86_A16_M 0x9e3ec10cu
#define K86_E16_M 0xe1796865u
#define K86_D11_0 0xffdfb000u
#define K86_D11_1 0x00205000u
#define K86_D11_2 0xffe05000u
#define K86_D11_3 0x001fb000u
#define K86_W16_0 0x23c28417u
#define K86_W16_1 0x23828515u
#define K86_W16_2 0x23828415u
#define K86_W16_3 0x23c28517u
#define K86_K6_0  0x00000080u
#define K86_K6_1  0x00000400u
#define K86_K6_2  0x00001000u
#define K86_K6_3  0x00010000u
#define K86_K6_4  0x00800010u
#define K86_K6_5  0x40200004u
#define K86_F14_B13 0x00002000u
#define K86_F14_B18 0x00040000u
#define K86_CORE_XA 0xa2140240u
#define K86_CORE_ME4_2Q 0x200c2000u
#define K86_CORE_VE4_2Q 0x20040000u
#define K86_CORE_M_A19 0x22140240u
#define K86_CORE_A1_19 0x02000040u
#define K86_CORE_A2_19 0x20140200u
#define K86_CORE_M_E20 0x00082200u
#define K86_CORE_E1_20 0x00000200u
#define K86_CORE_E2_20 0x00082000u
#define K86_CORE_M_E19 0x20040200u
#define K86_CORE_E1_19 0x20040200u
#define K86_CORE_DE18 0x7ffffe00u
#define K86_CORE_DE18_XOR 0x80000200u
#define K86_CG_M0 0x58a95c95u
#define K86_CG_V0 0x10095c01u
#define K86_CG_M1 0x40010000u
#define K86_CG_V1 0x00010000u
#define K86_CG_M2 0x56b59dbcu
#define K86_CG_V2 0x14111d08u
#define K86_CG_M3 0x40011000u
#define K86_CG_V3 0x40001000u
#define K86_CG_M4 0x40011200u
#define K86_CG_V4 0x40000200u
#define K86_CG_M5 0x40010000u
#define K86_CG_V5 0x00000000u
#define K86_PM0 0xfabd5ed5u
#define K86_PM1 0x62150240u
#define K86_PM2 0x56bdbfbcu
#define K86_PM3 0x60051200u
#define K86_PM4 0x40011200u
#define K86_PM5 0x40010000u
#define K86_PV0 0xb21d5e41u
#define K86_PV1 0x02010040u
#define K86_PV2 0x14111f08u
#define K86_PV3 0x60041200u
#define K86_PV4 0x40000200u
#define K86_PV5 0x00000000u
#define PREPROC_P5_RING 256u
#define ALWAYS_INLINE static inline __attribute__((always_inline))
typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;u32 EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;u32 EL9_b,ER9_b;u64 win_lo;u32 w13,w12,i12,d12,p5,t9,did,m4;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core128_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;} krey32_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;} eq_words_t;
typedef struct {
eq_words_t w;u32 i_A15,i_AL14,i_EL15,i_EL14,i_ER13,i_AL13;u32 d_st12,d_cr1,d_cr2,d_wlo12,d_t12,d_c11,d_mode,d_A0,d_B0;
u32 d_p5,d_did_flt,d_m4_flt,d_p0,d_t8,d_rd,d_dp;
u32 h_EL10_b,h_ER10_b,h_T10L_b,h_T10R_b,h_T9L_b,h_T9R_b,h_EL9_b,h_ER9_b,h_EL12,h_ER12;
u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;u64 win_lo;
} eq13_hi_ctx_t;
typedef struct { u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs; } pp_gf32_t;
static pp_gf32_t g_pp_gf;
static u32 g_pp_vm,g_pp_vv;
static u32 g_pre_rm_ref;
static u32 g_pre_w16_0,g_pre_w16_1,g_pre_w16_2,g_pre_w16_3;
static u32 g_pre_d11_0,g_pre_d11_1,g_pre_d11_2,g_pre_d11_3;
static u32 g_pre_w15_l,g_pre_w4_ref,g_pre_w5_ref;
static u32 g_pre_dw15,g_pre_dw14,g_pre_dw10,g_pre_dw4_r;
static u32 g_pre_f12_vm,g_pre_core_xa,g_pre_core_me4_2q,g_pre_core_ve4_2q;
static u32 g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20;
static u32 g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg25_mask_u0,g_pre_cg25_val_u0,g_pre_cg25_mask_u2,g_pre_cg25_val_u2,g_pre_cg25_mask_u4;
static u32 g_pre_k6_0,g_pre_k6_1,g_pre_k6_2,g_pre_k6_3,g_pre_k6_4,g_pre_k6_5;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a19_inv,g_pre_u2_keep,g_pre_m_e19_inv;
static u32 g_pre_kw15l,g_pre_kw15r;
static f12_surv_t g_surv_f12;
static eq_words_t g_eq12_w;
static recon_res_t g_recon_tmp;
static u32 g_coin0=0u,g_coin1=0u,g_coin2=0u,g_coin3=0u;
static u32 g_coin4=0u,g_coin5=0u,g_coin6=0u,g_coin7=0u;
static u32 g_pay_a39[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_wlo[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_whi[R40_PAY_WHI_WORDS] __attribute__((aligned(32)));
static u16 g_ef_lo[R40_MAX_CORES] __attribute__((aligned(32)));
static u8  g_ef_hi_d4[R40_CORE_CHUNKS][R40_D4_BYTES] __attribute__((aligned(32)));
static u8  g_ef_esc[R40_CORE_CHUNKS][R40_D4_ESC] __attribute__((aligned(16)));
static u16 g_ef_base[R40_CORE_CHUNKS] __attribute__((aligned(16)));
static u32 g_ncores=0u;
static u32 g_p1_dedup_calls=0u;
static u32 g_ef_hi_ovf=0u;
static u32 g_w1_b11_l12=1u, g_w1_b11_hi=0u, g_w1_b13_l12=1u, g_w1_b13_hi=0u;
static u32 g_w1_lo_l12=1u, g_w1_lo_hi=0u;
static u32 g_w1_b17_l12=1u, g_w1_b17_hi=0u;
static u32 g_w1_b18_l12=1u, g_w1_b18_hi=0u, g_w1_b20_l12=1u, g_w1_b20_hi=0u;
static u32 g_w1_b22_l12=1u, g_w1_b22_hi=0u, g_w1_b24_l12=1u, g_w1_b24_hi=0u;
static u32 g_w1_b28_l12=1u, g_w1_b28_hi=0u, g_w1_b30_l12=1u, g_w1_b30_hi=0u;
static u8 g_w1_b11_ok=1u, g_w1_b13_ok=1u, g_w1_lo_ok=1u, g_w1_b17_ok=1u, g_w1_b18_ok=1u;
static u8 g_w1_b20_ok=1u, g_w1_b22_ok=1u, g_w1_b24_ok=1u, g_w1_b28_ok=1u, g_w1_b30_ok=1u;
static u64 g_win_eq12_hi=0ULL;
static u64 g_w1_cb_win_lo=0ULL; static u32 g_w1_cb_mode_recon=0u, g_w1_cb_A0=0u, g_w1_cb_B0=0u;
static u64 g_p2s_cd_lo=0ULL, g_p2s_cd_hi=0ULL;
static u64 g_p2s_fp_lo=0ULL, g_p2s_fp_hi=0ULL;
static u32 g_ud_run_search=0u;
static union {
  u16 p1_a38_hi[R40_MAX_CORES];
  struct {
    u32 draw_k[R40_BATCH_DRAWS];
    u16 draw_t16[R40_BATCH_DRAWS];
    u32 mrg_k[R40_MRG_BUF];
  } p2;
} g_scr __attribute__((aligned(32)));
static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[24] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL;
static u32 g_win_f12=0u;
static u32 g_w1_stop=0u;
static u64 g_sup_eq12_lo=0ULL,g_sup_eq12_hi=0ULL,g_sup_ext11=0ULL,g_sup_bw_eq10=0ULL;
static u64 g_sup_eq10=0ULL,g_sup_s3_calls=0ULL,g_sup_cheq2=0ULL,g_sup_r5=0ULL;
static u64 g_p2s_e12_lo=0ULL,g_p2s_e12_hi=0ULL,g_p2s_f12_lo=0ULL,g_p2s_f12_hi=0ULL;
static u64 g_p2s_e11_lo=0ULL,g_p2s_e11_hi=0ULL,g_p2s_b10_lo=0ULL,g_p2s_b10_hi=0ULL;
static u64 g_p2s_e10_lo=0ULL,g_p2s_e10_hi=0ULL,g_p2s_s3c_lo=0ULL,g_p2s_s3c_hi=0ULL;
static u64 g_p2s_ch2_lo=0ULL,g_p2s_ch2_hi=0ULL,g_p2s_r5_lo=0ULL,g_p2s_r5_hi=0ULL;
static u64 g_p2s_a32_hit_lo=0ULL,g_p2s_a32_hit_hi=0ULL;
static u64 g_p2s_a32_pair_lo=0ULL,g_p2s_a32_pair_hi=0ULL;
static u64 g_p2s_g1=0ULL;
static u32 g_recon_cfc_left=0u;
static blk16_t g_recon_b0;
static state8_t g_recon_cv1;
u8 g_r40_out_m0[128];u8 g_r40_out_m1[128];u32 g_r40_found=0u;
ALWAYS_INLINE u32 ror1(u32 x){ return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rol1(u32 x){ return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 k86_d11_at(u32 did){ return (did&2u)?((did&1u)?g_pre_d11_3:g_pre_d11_2):((did&1u)?g_pre_d11_1:g_pre_d11_0);}
ALWAYS_INLINE u32 k86_w16_at(u32 did){ return (did&2u)?((did&1u)?g_pre_w16_3:g_pre_w16_2):((did&1u)?g_pre_w16_1:g_pre_w16_0);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
ALWAYS_INLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ u32 b=(idx>>3u); return sel8_u32(g_s3_union[(b<24u)?b:0u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u); if(w<24u) g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}
ALWAYS_INLINE u64 rd_core_wlo(u32 idx){
  u32 lo = g_pay_wlo[idx];
  u32 bp = (idx & 31u) * 27u, wi = (idx >> 5u) * 27u + (bp >> 5u), sh = bp & 31u;
  u32 hi = (g_pay_whi[wi] >> sh) & 0x07FFFFFFu;
  if (sh > 5u) hi |= (g_pay_whi[wi + 1u] << (32u - sh)) & 0x07FFFFFFu;
  return (u64)lo | ((u64)hi << 32u);
}
ALWAYS_INLINE void wr_core_wlo(u32 idx, u64 wlo){
  g_pay_wlo[idx] = (u32)wlo;
  u32 hi = (u32)(wlo >> 32u) & 0x07FFFFFFu;
  u32 bp = (idx & 31u) * 27u, wi = (idx >> 5u) * 27u + (bp >> 5u), sh = bp & 31u;
  g_pay_whi[wi] = (g_pay_whi[wi] & ~(0x07FFFFFFu << sh)) | (hi << sh);
  if (sh > 5u) { u32 r = 32u - sh; g_pay_whi[wi + 1u] = (g_pay_whi[wi + 1u] & ~(0x07FFFFFFu >> r)) | (hi >> r); }
}
ALWAYS_INLINE u32 p1_has_core(u32 a38, u32 a39){
  u16 lo = (u16)a38, hi = (u16)(a38 >> 16u);
  for (u32 i = 0u; i < g_ncores; i++) {
    if (g_ef_lo[i] == lo && g_scr.p1_a38_hi[i] == hi && g_pay_a39[i] == a39) return 1u;
  }
  return 0u;
}
ALWAYS_INLINE void p1_store_core(u32 idx, u64 win_lo, u32 a39, u32 a38){
  wr_core_wlo(idx, win_lo);
  g_pay_a39[idx] = a39;
  g_ef_lo[idx] = (u16)a38;
  g_scr.p1_a38_hi[idx] = (u16)(a38 >> 16u);
}
#define CHACHA20_QR(a, b, c, d) do { (a)+=(b);(d)^=(a);(d)=((d)<<16u)|((d)>>16u);(c)+=(d);(b)^=(c);(b)=((b)<<12u)|((b)>>20u);(a)+=(b);(d)^=(a);(d)=((d)<<8u)|((d)>>24u);(c)+=(d);(b)^=(c);(b)=((b)<<7u)|((b)>>25u); } while(0)
static __attribute__((noinline)) blk16_t chacha20_ctr_block(u32 c0,u32 c1,u32 c2,u32 c3){
u32 st0=0x61707865u,st1=0x3320646eu,st2=0x79622d32u,st3=0x6b206574u;u32 st4=g_coin0,st5=g_coin1,st6=g_coin2,st7=g_coin3;u32 st8=g_coin4,st9=g_coin5,st10=g_coin6,st11=g_coin7;u32 st12=c0,st13=c1,st14=c2,st15=c3;u32 x0=st0,x1=st1,x2=st2,x3=st3,x4=st4,x5=st5,x6=st6,x7=st7;u32 x8=st8,x9=st9,x10=st10,x11=st11,x12=st12,x13=st13,x14=st14,x15=st15;
for (u32 r=0u;r<10u;r++){
CHACHA20_QR(x0,x4,x8,x12);CHACHA20_QR(x1,x5,x9,x13);CHACHA20_QR(x2,x6,x10,x14);CHACHA20_QR(x3,x7,x11,x15);CHACHA20_QR(x0,x5,x10,x15);CHACHA20_QR(x1,x6,x11,x12);CHACHA20_QR(x2,x7,x8,x13);CHACHA20_QR(x3,x4,x9,x14);
}
blk16_t out;out.w[0]=x0+st0;out.w[1]=x1+st1;out.w[2]=x2+st2;out.w[3]=x3+st3;out.w[4]=x4+st4;out.w[5]=x5+st5;out.w[6]=x6+st6;out.w[7]=x7+st7;out.w[8]=x8+st8;out.w[9]=x9+st9;out.w[10]=x10+st10;out.w[11]=x11+st11;out.w[12]=x12+st12;out.w[13]=x13+st13;out.w[14]=x14+st14;out.w[15]=x15+st15;
return out;
}
#undef CHACHA20_QR
ALWAYS_INLINE u32 bitrev32_c(u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);
return (x<<16u)|(x>>16u);
}
ALWAYS_INLINE u32 krey32_step(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=t1^t2^t3;u32 n1=t1^(a90&a91)^b77^vw;u32 n2=t2^(b81&b82)^c86;u32 n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;
return z;
}
static inline krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r<36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE void unpack_outer_b5k20(u32 z0,u32 z1,u32 z2,u32 z3,u32 u[6]){
u[0]=((((z0>>0u)&0x1u)<<1u)|(((z0>>1u)&0x1u)<<3u)|(((z0>>2u)&0x1u)<<5u)|(((z0>>3u)&0x1u)<<8u)|(((z0>>4u)&0x1u)<<13u)|(((z0>>5u)&0x1u)<<15u)|(((z0>>6u)&0x1u)<<17u)|(((z0>>7u)&0x1u)<<22u)|(((z0>>8u)&0x1u)<<24u)|(((z0>>9u)&0x1u)<<26u))|0xb21d5e41u;
u[1]=(((z0>>10u)&0x3fu)|(((z0>>16u)&0x3u)<<7u)|(((z0>>18u)&0x3fu)<<10u)|(((z0>>24u)&0x1u)<<17u)|(((z0>>25u)&0x1u)<<19u)|(((z0>>26u)&0xfu)<<21u)|(((z0>>30u)&0x3u)<<26u)|(((z1>>0u)&0x1u)<<28u)|(((z1>>1u)&0x1u)<<31u))|0x02010040u;
u[2]=(((z1>>2u)&0x3u)|(((z1>>4u)&0x1u)<<6u)|(((z1>>5u)&0x1u)<<14u)|(((z1>>6u)&0x1u)<<17u)|(((z1>>7u)&0x1u)<<22u)|(((z1>>8u)&0x1u)<<24u)|(((z1>>9u)&0x1u)<<27u)|(((z1>>10u)&0x1u)<<29u)|(((z1>>11u)&0x1u)<<31u))|0x14111f08u;
u[3]=(((z1>>12u)&0x1ffu)|(((z1>>21u)&0x3u)<<10u)|(((z1>>23u)&0x7u)<<13u)|(((z1>>26u)&0x1u)<<17u)|(((z1>>27u)&0x1fu)<<19u)|(((z2>>0u)&0x1fu)<<24u)|(((z2>>5u)&0x1u)<<31u))|0x60041200u;
u[4]=(((z2>>6u)&0x1ffu)|(((z2>>15u)&0x3u)<<10u)|(((z2>>17u)&0x7u)<<13u)|(((z2>>20u)&0xfffu)<<17u)|(((z3>>0u)&0x1u)<<29u)|(((z3>>1u)&0x1u)<<31u))|0x40000200u;
u[5]=(((z3>>2u)&0xffffu)|(((z3>>18u)&0x1fffu)<<17u)|(((z3>>31u)&0x1u)<<31u))|0x00000000u;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
static inline u32 cold_S0(u32 x){ return S0(x);}
static inline u32 cold_S1(u32 x){ return S1(x);}
static inline u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
static inline u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
static inline u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
static inline state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
static __attribute__((noinline)) u32 pp_carry_compat(u32 d,u32 x){ u32 c=d^x; return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);}
ALWAYS_INLINE u32 pp_parity32(u32 x){ x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;}
static __attribute__((noinline)) u32 pp_gf_get(u32 i){
if(i<16u){ if(i<8u){ if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);} if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);}
if(i<24u){ if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
static __attribute__((noinline)) void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
static __attribute__((noinline)) void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;
g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;
g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;
g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
static __attribute__((noinline)) u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){ if(g_pp_gf.pv&bm){ m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));} else { pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;return 1u;} }
bm >>= 1u;
}
return (u32)(vm==0u);
}
static __attribute__((noinline)) u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){ u32 row=pp_gf_get(idx);if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;}
bm <<= 1u;
}
return x;
}
static __attribute__((noinline)) void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){ if(fm&bit) vary|=(pp_gf_solve(bit)^w0);bit <<= 1u;}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
static __attribute__((noinline)) u32 pp_build_sheet(u32 d,u32 x,u32 tgt){
u32 y=s0(x);if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
ALWAYS_INLINE u32 k86_d9_from_p(u32 p){
return 0xbffd843fu^(((p>>2u)&1u)*0x00000780u)^(((p>>3u)&1u)*0x0000f800u)^(((p>>4u)&1u)*0x80000000u);
}
ALWAYS_INLINE u32 k86_d13_from_p(u32 p){
return 0x80144080u^((p&1u)*0x001f8000u)^(((p>>1u)&1u)*0xffe07f00u)^(((p>>4u)&1u)*0x00007f00u);
}
ALWAYS_INLINE u32 k86_w14_from_pm(u32 p,u32 m4){
return 0x8b30c9eau^((p&1u)*0x40600200u)^(((p>>1u)&1u)*0xa1914a00u)^(((p>>2u)&1u)*0x00011000u)
^(((p>>3u)&1u)*0x40100200u)^(((p>>4u)&1u)*0x0000d000u)
^((m4&1u)*K86_F14_B13)^(((m4>>1u)&1u)*K86_F14_B18);
}
ALWAYS_INLINE u32 k86_rd_from_p(u32 p){
return 0x00000a00u^((p&1u)*0x0000c810u)^(((p>>1u)&1u)*0x00000280u)^(((p>>4u)&1u)*0x00000080u);
}
ALWAYS_INLINE u32 k86_did_from_t(u32 t){
u32 t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,s0v=t7^t1^t6,s1v=t8^t1^p8^t6;
return (s1v<<1u)|(s0v^s1v);
}
ALWAYS_INLINE u32 k86_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,c8=p8^(t1&t2&t3);
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1*0xE0u)|(t2<<8u)|(t3<<9u)|(c8*0xC00u)|((c8^1u)<<12u)
|(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)*0x60000u)|(3u<<20u)|(t6*0xC00000u)|((t6^1u)<<24u)
|(t7*0x1E000000u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
}
ALWAYS_INLINE u32 k86_vv_u_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3;
u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)*0x300u)|(p8<<10u)|(t4<<12u)
|((t5^1u)*0x18000u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)*0x3000000u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
return (~vv_w)&K86_X12;
}
ALWAYS_INLINE u32 ud_eval_2qsg_score(u32 a16_m, u32 e16_m, u32 w16_ref) {
  u64 s = ((u64)SHA256_K40_0 << 32u) | (u64)SHA256_K40_1;
  u32 hits = 0u;
  for (u32 i = 0u; i < 64u; i++) {
    s += 0x9E3779B97F4A7C15ULL;
    u64 z = (s ^ (s >> 30u)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27u)) * 0x94D049BB133111EBULL;
    u32 u = (u32)(z ^ (z >> 31u));
    u32 a17 = a16_m + SHA256_K40_16 + w16_ref;
    u32 e17 = e16_m + SHA256_K40_16 + w16_ref;
    if (((S0(a17 ^ u) ^ S1(e17 + u)) & 0xFFu) == 0u) hits++;
  }
  return hits;
}
static __attribute__((noinline)) u32 ud_offline_search_ref(u32 *out_a16, u32 *out_e16) {
  if (!g_ud_run_search) { *out_a16 = K86_A16_M; *out_e16 = K86_E16_M; return 1u; }
  u32 best_h = 0u, ba = K86_A16_M, be = K86_E16_M;
  for (u32 a = 0u; a < 0x100u; a++) {
    for (u32 e = 0u; e < 0x100u; e++) {
      u32 h = ud_eval_2qsg_score(a, e, K86_W16_0);
      if (h > best_h) { best_h = h; ba = a; be = e; }
    }
  }
  *out_a16 = ba; *out_e16 = be;
  return 1u;
}
static __attribute__((noinline)) u32 preprocess_select_path_and_witness(void){
g_pre_w16_0=K86_W16_0;g_pre_w16_1=K86_W16_1;g_pre_w16_2=K86_W16_2;g_pre_w16_3=K86_W16_3;
g_pre_d11_0=K86_D11_0;g_pre_d11_1=K86_D11_1;g_pre_d11_2=K86_D11_2;g_pre_d11_3=K86_D11_3;
g_pre_w15_l=K86_W15_L;g_pre_w5_ref=0x55555555u;
g_pre_dw15=K86_DW15;g_pre_dw14=K86_DW14;g_pre_dw10=K86_DW10;g_pre_dw4_r=K86_DW4_R;
g_pre_f12_vm=K86_X12;g_pre_core_xa=K86_CORE_XA;g_pre_core_me4_2q=K86_CORE_ME4_2Q;g_pre_core_ve4_2q=K86_CORE_VE4_2Q;
g_pre_core_m_a19=K86_CORE_M_A19;g_pre_core_a1_19=K86_CORE_A1_19;g_pre_core_a2_19=K86_CORE_A2_19;
g_pre_core_m_e20=K86_CORE_M_E20;g_pre_core_e1_20=K86_CORE_E1_20;g_pre_core_e2_20=K86_CORE_E2_20;
g_pre_core_m_e19=K86_CORE_M_E19;g_pre_core_e1_19=K86_CORE_E1_19;g_pre_core_de18=K86_CORE_DE18;g_pre_core_de18_xor=K86_CORE_DE18_XOR;
g_pre_cg25_mask_u0=K86_CG_M0;g_pre_cg25_val_u0=K86_CG_V0;g_pre_cg25_mask_u2=K86_CG_M2;g_pre_cg25_val_u2=K86_CG_V2;g_pre_cg25_mask_u4=K86_CG_M4;
g_pre_k6_0=K86_K6_0;g_pre_k6_1=K86_K6_1;g_pre_k6_2=K86_K6_2;g_pre_k6_3=K86_K6_3;g_pre_k6_4=K86_K6_4;g_pre_k6_5=K86_K6_5;
g_pre_u0_keep=~(K86_CORE_XA|K86_CG_M0);g_pre_u0_set=K86_CORE_XA|K86_CG_V0;g_pre_m_a19_inv=~K86_CORE_M_A19;
g_pre_u2_keep=~(K86_CORE_M_E20|K86_CG_M2);g_pre_m_e19_inv=~K86_CORE_M_E19;
g_pre_kw15l=SHA256_K40_15+K86_W15_L;g_pre_kw15r=g_pre_kw15l+K86_DW15;
u32 _ua=0u,_ue=0u; if(!ud_offline_search_ref(&_ua,&_ue)) return 0u; (void)_ua;(void)_ue;
  if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-(k86_rc_from_t(0u)-K86_DW4_R))) return 0u;
g_pre_w4_ref=pp_gf_solve(0u);
for (u32 did=0u;did<4u;did++){
u32 w16=k86_w16_at(did),d11=k86_d11_at(did);
u32 a17=K86_A16_M+SHA256_K40_16+w16,e17=K86_E16_M+SHA256_K40_16+w16;
if(ds0_add(w16,B31_DK)!=(0u-K86_DW15)||ds1_add(w16,B31_DK)!=(0u-d11)) return 0u;
(void)a17;(void)e17;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3),u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);
u32 w17=u0+u1;
u32 bL=(u0&g_pre_u0_keep)|g_pre_u0_set,cL=(u1&g_pre_m_a19_inv)|K86_CORE_A1_19,cR=(u1&g_pre_m_a19_inv)|K86_CORE_A2_19;
u32 a17_t=a17,e17_t=e17;
u32 dL=u5,dR=u5^B31_DK;
u32 fB=(u2&g_pre_u2_keep)|K86_CG_V2,fL=fB|K86_CORE_E1_20,fR=fB|K86_CORE_E2_20;
u32 gB=(u3&~(K86_CORE_M_E19|K86_CG_M3))|K86_CG_V3,gL=gB|K86_CORE_E1_19,gR=gB;
u32 hR=(u4&~K86_CG_M4)|K86_CG_V4,hL=hR+K86_CORE_DE18;
bL=((bL&~K86_CG_M0)|K86_CG_V0)|K86_CORE_XA; cL=(cL&~K86_CG_M1)|K86_CG_V1; cR=(cR&~K86_CG_M1)|K86_CG_V1;
dL=(dL&~K86_CG_M5)|K86_CG_V5; dR=(dR&~K86_CG_M5)|K86_CG_V5;
u32 t2L=S0(a17_t)+MAJ(a17_t,bL,cL),t2R=S0(a17_t)+MAJ(a17_t,bL,cR);
u32 t1L=hL+S1(e17_t)+CH(e17_t,fL,gL)+SHA256_K40_17+w17;
u32 t1R=hR+S1(e17_t)+CH(e17_t,fR,gR)+SHA256_K40_17+w17;
if((t2L^t2R)!=0u||((((dL+t1L)-(t1L+t2L))^((dR+t1R)-(t1R+t2R)))^B31_DK)!=0u) return 0u;
u32 kw_g=K86_W15_L^((cid&1u)?K86_K6_0:0u)^((cid&2u)?K86_K6_1:0u)^((cid&4u)?K86_K6_2:0u)^((cid&8u)?K86_K6_3:0u)^((cid&16u)?K86_K6_4:0u)^((cid&32u)?K86_K6_5:0u);
if(ds0_add(kw_g,K86_DW15)!=(0u-K86_DW14)||ds1_add(kw_g,K86_DW15)!=(0u-K86_DW10)) return 0u;
}
}
return 1u;
}
static __attribute__((noinline)) u32 bind_preproc_sel(void){
u32 um[6],u0_[6];
unpack_outer_b5k20(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,um);
unpack_outer_b5k20(0u,0u,0u,0u,u0_);
u32 wbad=((~(um[0]^u0_[0]))^K86_PM0)|(u0_[0]^K86_PV0)|((~(um[1]^u0_[1]))^K86_PM1)|(u0_[1]^K86_PV1)|((~(um[2]^u0_[2]))^K86_PM2)|(u0_[2]^K86_PV2)|((~(um[3]^u0_[3]))^K86_PM3)|(u0_[3]^K86_PV3)|((~(um[4]^u0_[4]))^K86_PM4)|(u0_[4]^K86_PV4)|((~(um[5]^u0_[5]))^K86_PM5)|(u0_[5]^K86_PV5);
if(wbad!=0u) return 0u;
u32 d12_0=k86_rc_from_t(0u)-K86_DW4_R;
if(!pp_build_sheet(K86_DW13_R,K86_X13,0u-d12_0)) return 0u;
u32 ref_pv=g_pp_gf.pv,ref_rhs=g_pp_gf.rhs;g_pre_rm_ref=ref_rhs;
u32 dc0=0u,dc1=0u,dc2=0u,dc3=0u;
for (u32 t=0u;t<512u;t++){
u32 did=k86_did_from_t(t),d11=k86_d11_at(did),d12=k86_rc_from_t(t)-K86_DW4_R,vvu=k86_vv_u_from_t(t);
if(did==0u) dc0++;else if(did==1u) dc1++;else if(did==2u) dc2++;else dc3++;
if(!pp_build_sheet(d12,K86_X12,0u-d11-d11)) return 0u;
pp_gf_fixed_u();
if(g_pp_vm!=K86_X12||g_pp_vv!=vvu) return 0u;
if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-d12)) return 0u;
}
if(dc0!=128u||dc1!=128u||dc2!=128u||dc3!=128u) return 0u;
for (u32 p=0u;p<32u;p++){
u32 d9=k86_d9_from_p(p),d13=k86_d13_from_p(p),d4_p=0u-d13,rd_p=k86_rd_from_p(p);
if((d13&0xFFu)!=0x80u||(d4_p+d13)!=0u||((rd_p>>4u)&1u)!=(p&1u)||((rd_p>>15u)&1u)!=(p&1u)) return 0u;
if(!pp_build_sheet(d13,K86_X13,0u-d12_0)) return 0u;
if(g_pp_gf.pv!=ref_pv||(g_pp_gf.rhs^ref_rhs)!=rd_p) return 0u;
if(!pp_build_sheet(d4_p,K86_X13,0u-d12_0)) return 0u;
for (u32 m4=0u;m4<4u;m4++){
u32 w14=k86_w14_from_pm(p,m4);
if((w14&0x1FFu)!=0x1EAu||(cold_ds0(w14,K86_DW14)+d13)!=0u||(ds1_add(w14,K86_DW14)+d9)!=B31_DK) return 0u;
}
}
return 1u;
}
ALWAYS_INLINE u32 sha256_k40_at(u32 r){
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
static inline state8_t compress40_reg(state8_t cv,blk16_t m){
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
for (u32 r=0u;r<40u;r++){
u32 wr=(r<16u)?w0:(s1(w14)+w9+s0(w1)+w0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,sha256_k40_at(r));w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15;w15=wr;
}
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){ g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){ g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);}
typedef struct { u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;} lsbeq_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;} bw_stream_t;
static inline u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
if(u==0u){ nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}
else { nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}
return nxt;
}
static inline u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL),v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1),m10=(u16)(t2&~t1),m11=(u16)(t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid),c1=(u16)(p_odd&mid);u16 c3=(u16)(p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)|((rhs&1u)<<4u)|((a1_mb&1u)<<5u)|((a1_mx&1u)<<6u)|((a2_mb&1u)<<7u)|((a2_mx&1u)<<8u)|((e1_cb&1u)<<9u)|((e1_ce&1u)<<10u)|((e2_cb&1u)<<11u)|((e2_ce&1u)<<12u)|((vfix&1u)<<13u)|((vval&1u)<<14u);
}
static __attribute__((noinline)) u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
static inline u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
static __attribute__((noinline)) bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)(st.ca1&1u),ba2=(u8)(st.ca2&1u),be1=(u8)(st.ce1&1u),be2=(u8)(st.ce2&1u),br=(u8)(st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=(st.a1_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 A0=(st.a1_mb&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=(st.e2_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 B0=(st.e2_cb&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=(st.a2_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~((st.a2_mb&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=(st.e1_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~((st.e1_cb&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1,ba2,be1,be2,1u):0ULL;st.cur=n0|n1;st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((X)>>24u))))
static __attribute__((noinline)) u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<8u;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12
static inline u32 extract_f12_bitslice_direct(lsbeq_t eq_not,u32 t9,u32 f12_vv,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=g_pre_f12_vm,vv=f12_vv;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if(!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u32 lim_e12_ok=use_eq12_cap?(u32)(g_sup_eq12_hi<P1_SUP_EQ12_HI):(u32)(g_p2s_e12_hi<P2_SUP_RECON_E12_HI);
if(!lim_e12_ok) return 0u;
if(use_eq12_cap) SUP_HL_INC(g_sup_eq12_lo,g_sup_eq12_hi); else SUP_HL_INC(g_p2s_e12_lo,g_p2s_e12_hi);
g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;
u32 cnt=0u;u32 t0=t9&1u,t1=(t9>>1u)&1u,t5=(t9>>5u)&1u,t6=(t9>>6u)&1u,t7=(t9>>7u)&1u,t8=(t9>>8u)&1u;
u32 fb0=f12_vv&0xB4u,fb1=(f12_vv>>8u)&0x97u,fb2=(f12_vv>>16u)&0x65u,fb3=(f12_vv>>24u)&0x67u;
for (u32 m0=0u;m0<16u&&cnt<P1_CAP_I12;m0++){
u32 u0b=m0&1u,u3b=(m0>>2u)&1u;
u32 ub0=fb0|u0b|(m0&2u)|(u3b<<3u)|(((m0>>3u)&1u)<<6u);
u32 s8=eq12_run_chunk(2u,0u,ub0);if(s8&0x80u) continue;
u32 u17=u0b^t1^t7,u20=u3b^t1^t6,u27=u3b^t5^t8,u31=u3b^t5^t7;
u32 ub2_b=fb2|(u17<<1u)|(u20<<4u),ub3_b=fb3|(u27<<3u)|(u31<<7u);
for (u32 m1=0u;m1<8u&&cnt<P1_CAP_I12;m1++){
u32 ub1=fb1|((m1&1u)<<3u)|((m1&6u)<<4u);
u32 s16=eq12_run_chunk(s8,1u,ub1);if(s16&0x80u) continue;
for (u32 m2=0u;m2<2u&&cnt<P1_CAP_I12;m2++){
u32 u23=m2^1u^t0^t1^t6^t7;u32 ub2=ub2_b|(m2<<3u)|(u23<<7u);
u32 s24=eq12_run_chunk(s16,2u,ub2);if(s24&0x80u) continue;
for (u32 m3=0u;m3<2u&&cnt<P1_CAP_I12;m3++){
u32 ub3=ub3_b|(m3<<4u);
u32 s32=eq12_run_chunk(s24,3u,ub3);if(s32&0x80u) continue;
u32 uval=ub0|(ub1<<8u)|(ub2<<16u)|(ub3<<24u);wr_r11_10(128u+cnt,~uval);cnt++;
}
}
}
}
return cnt;
}
static __attribute__((noinline)) u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b<32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL)?1u:0u;
}
static __attribute__((noinline)) u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters,u32 d11_val){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));if(!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
vnext=g_ext_reach[b]&bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for (u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc,ok=0u;
if(fmode==11u) ok=(((ds0_add(w,d11_val)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
else if(fmode==10u) ok=(((ds0_add(w,g_pre_dw10)+k86_d9_from_p(g_surv_f12.p5)-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
if(ok&&cnt<out_cap){ wr_r11_10((base_off+cnt)&255u,w);cnt++;}
sp--;acc<<=1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);continue;
}
u32 packed=(u32)g_ext_stk_su[sp],u=packed>>6u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);} continue;}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u,lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u),sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){ sp++;if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u,s2=odd?(src4>>1u):src4,out=(s2&1u)|((s2>>1u)&2u),q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u,q0=(((delta+odd)>>1u)-2u)&3u,t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);return odd?(p4<<1u):p4;
}
static inline u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;
u32 o00=s3_nib_fwd(lo4,dch_u+s0L_b-(s0R_b^dw_hi_b)),o01=s3_nib_fwd(lo4,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u)));
u32 o10=s3_nib_fwd(hi4,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u))),o11=s3_nib_fwd(hi4,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b));
return (o00|(dw_hi_b?0u:(o01|o10)))|((o11|(dw_hi_b?(o01|o10):0u))<<4u);
}
static inline u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu,t_mid=dw_hi_b?n_hi:n_lo;
return (s3_nib_bwd(n_lo,dch_u+s0L_b-(s0R_b^dw_hi_b))|s3_nib_bwd(t_mid,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u))))
|((s3_nib_bwd(t_mid,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u)))|s3_nib_bwd(n_hi,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b)))<<4u);
}
static __attribute__((noinline)) u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi_0=dW>>18u,k_lo_0=K_tgt,n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u,dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u,dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){ dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){ v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi>>=8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3(base_off+n_found,w);n_found++;} }
sp--;stk_su>>=5u;hi_acc<<=1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);continue;
}
u32 top=(u32)(stk_su&31ULL),wb=top>>3u;
if(wb>=2u){ sp--;stk_su>>=5u;if(sp<=11u){ hi_acc<<=1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);} continue;}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u,sr=wb+(dw_w&1u)+cw,rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)+((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){ u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns):bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);if(ok_v){ sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);} }
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)|((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
static __attribute__((noinline)) u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u,c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u,nx=0u;
u32 n0=cur&0xFu,n1=(cur>>4u)&0xFu,n2=(cur>>8u)&0xFu,n3=(cur>>12u)&0xFu;
#define F6_TR(src,ce1,ce2,u) do { u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);u32 out4=rm?s3_nib_fwd((src),6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(((src)!=0u)?4u:0u);u32 o16=(se2>>1u)?(out4<<4u):out4;o16=(se1>>1u)?(o16<<8u):o16;nx|=o16;} while(0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 p0=0u,p1=0u,p2=0u,p3=0u,t0=vnxt&0xFu,t1=(vnxt>>4u)&0xFu,t2=(vnxt>>8u)&0xFu,t3=(vnxt>>12u)&0xFu;
#define F6_BK(outv,ce1,ce2,u) do { u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2),nce1=se1>>1u,nce2=se2>>1u;u32 dst=nce1?(nce2?t3:t2):(nce2?t1:t0);(outv)|=rm?s3_nib_bwd(dst,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(((dst&4u)!=0u)?0xFu:0u);} while(0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1<<4u)|(p2<<8u)|(p3<<12u);
}
static inline u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;
for (u32 b=0u;b<32u;b++){ cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return 0u;ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}
return 1u;
}
typedef struct {
  u32 mode_recon, A0_tgt, B0_tgt;
  u32 d12_tw, p5, did, m4, d4_p, d9_p, d11_val, d13_p, w14_p;
  u32 AL3, AL2, A1, A0_s4, E3, EL4, ER4, CE2_L, T1_5_L, T1_4_L, rhs6, dW6;
  u32 w7, w8, w9, w10, w11, w7_R, w8_R, w9_R;
  u32 emitted;
} f6_emit_ctx_t;
static __attribute__((noinline)) u32 f6_emit_try_w6(u32 w6, f6_emit_ctx_t *ec);
static __attribute__((noinline)) root1_t solve_cheq2_f6_stream(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6,f6_emit_ctx_t *ec){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){ ec->emitted++;if(f6_emit_try_w6(w6,ec)){ res.ok=1u;res.w=w6;return res;} if(ec->emitted>=P1_W6_EMIT_CAP){ res.cap_hit=1u;return res; } } sp--;acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))-((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u),rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);} }
}
if(sp<=32u) res.cap_hit=1u;
return res;
}
static __attribute__((noinline)) ver_res_t verify_phase1_core(u32 d12_twin,u32 p5,u32 did,u32 m4){
u32 d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),w14_p=k86_w14_from_pm(p5,m4);
u32 d11_val=k86_d11_at(did),w16_val=k86_w16_at(did);
ver_res_t vr={0u,0u,0u};state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r=4u;r<16u;r++){
u32 kr=sha256_k40_at(r);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,w16_val,SHA256_K40_16);stR=sha256_round_val(stR,w16_val+B31_DK,SHA256_K40_16);
u32 bad=0u;bad|=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);
bad|=((stL.w[1]&g_pre_core_xa)^g_pre_core_xa);
bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);
bad|=((stL.w[3]^stR.w[3])^B31_DK);
bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|((stR.w[6]&g_pre_core_m_e19)^0u)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);
bad|=((stL.w[7]-stR.w[7])^g_pre_core_de18);
bad|=((stL.w[0]-w16_val)^(K86_A16_M+SHA256_K40_16))|((stL.w[4]-w16_val)^(K86_E16_M+SHA256_K40_16));
bad|=((stL.w[1]&K86_PM0)^K86_PV0)|((stL.w[2]&K86_PM1)^K86_PV1)|((stL.w[5]&K86_PM2)^K86_PV2)|((stL.w[6]&K86_PM3)^K86_PV3)|((stR.w[7]&K86_PM4)^K86_PV4)|((stL.w[3]&K86_PM5)^K86_PV5);
bad|=((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3],st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){ u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3),_nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;}
u32 A0=st0,B0=st1,a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0),cv2=e2s-a2+T2_1,T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2),cv3=e1s-a1+T2_0;
state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0],ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r=0u;r<4u;r++){ u32 kr=sha256_k40_at(r),_t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0-_t2,_wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;tg0=tg1;tg1=tg2;tg2=tg3;}
ml0=w16_val-s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-s0(ml1);u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11],ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];
u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11],mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];
u32 sbad=0u,m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml14)+ml9+s0(ml1)+ml0,nwr=s1(mr14)+mr9+s0(mr1)+mr0,d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;else if(t<20u) sbad|=d&P1_FIBER_MASK;else if(t<25u) sbad|=d&m20;else if(t==25u) sbad|=(d^B31_DK)&m20;else sbad|=d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;
mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
sbad|=(cold_ds0(g_recon_tmp.wl.w[12],d12_twin)+d11_val+d11_val)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[13],d13_p)+d12_twin)&P1_FIBER_MASK;
sbad|=(cold_ds0(w14_p,g_pre_dw14)+d13_p)&P1_FIBER_MASK;
sbad|=(ds1_add(w14_p,g_pre_dw14)+d9_p+B31_DK)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[15],g_pre_dw15)+g_pre_dw14)&P1_FIBER_MASK;
sbad|=(cold_ds0(w16_val,B31_DK)+g_pre_dw15)&P1_FIBER_MASK;
if(sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;return vr;
}
static inline void emit_u32_be(u32 off,u32 v0,u32 v1){ store_out_m0_u32(off,v0);store_out_m1_u32(off,v1);}
static __attribute__((noinline)) void emit_pair_out(void){
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(4u*wi,g_recon_b0.w[wi],g_recon_b0.w[wi]);}
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(64u+4u*wi,g_recon_tmp.wl.w[wi],g_recon_tmp.wr.w[wi]);}
}
static __attribute__((noinline)) u32 confirm_emit_if_match(u32 w15){
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(g_recon_cv1,g_recon_tmp.wl),hr=compress40_reg(g_recon_cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u) return 0u;
emit_pair_out();g_r40_found=1u;return 1u;
}
static __attribute__((noinline)) u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p,u32 did){
state8_t cv1=g_recon_cv1;u32 d11_val=k86_d11_at(did);
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3],s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,A0_tgt,B0_tgt),e2=s4_2-T2_1+cv1.w[2],w5p=g_pre_w5_ref+s4_6-e2;
u32 T2_0=cold_S0(A0_tgt)+cold_MAJ(A0_tgt,B0_tgt,cv1.w[2]),e1=s4_3-T2_0+cv1.w[3];
u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,d4_p)!=(0u-d12_twin)) return 0u;
state8_t sst=cv1;u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0,b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr=0u;rr<4u;rr++){ u32 kr=sha256_k40_at(rr),_t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0-_t2,_wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+d4_p;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-d11_val)) return 0u;
state8_t stL=sst,stR=sst;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr=4u;rr<15u;rr++){ u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];
u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];
u32 t1_15L_b=hL+cold_S1(eL)+cold_CH(eL,fL,gL)+SHA256_K40_15,a15L_b=t1_15L_b+cold_S0(aL)+cold_MAJ(aL,bL,cL),e15L_b=dL+t1_15L_b;
u32 t1_15R_b=hR+cold_S1(eR)+cold_CH(eR,fR,gR)+SHA256_K40_15+g_pre_dw15,a15R_b=t1_15R_b+cold_S0(aR)+cold_MAJ(aR,bR,cR),e15R_b=dR+t1_15R_b;
u32 r16L_k=gL+SHA256_K40_16+w16,r16R_k=gR+SHA256_K40_16+w16+B31_DK,w15=g_pre_w15_l;
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL),t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL),a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR),e16L=cL+t1_16L,e16R=cR+t1_16R;
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)(((a16L^a15L)&g_pre_core_xa)==0u)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&confirm_emit_if_match(w15)) return 1u;
u32 s=lo+1u,d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
static __attribute__((noinline)) u32 f6_emit_try_w6(u32 w6, f6_emit_ctx_t *ec){
u32 w6_R=w6+ec->dW6,E2=ec->CE2_L-w6,dW5_res=ec->rhs6-(cold_CH(ec->ER4,ec->E3,E2)-cold_CH(ec->EL4,ec->E3,E2));
u32 E1=(ec->T1_5_L-cold_S1(ec->EL4)-cold_CH(ec->EL4,ec->E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(ec->T1_4_L-cold_S1(ec->E3)-cold_CH(ec->E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=ec->AL3;g_recon_tmp.s4.w[1]=ec->AL2;g_recon_tmp.s4.w[2]=ec->A1;g_recon_tmp.s4.w[3]=ec->A0_s4;
g_recon_tmp.s4.w[4]=ec->E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=ec->w7;g_recon_tmp.wl.w[8]=ec->w8;g_recon_tmp.wl.w[9]=ec->w9;g_recon_tmp.wl.w[10]=ec->w10;g_recon_tmp.wl.w[11]=ec->w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=ec->w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+ec->d4_p;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=ec->w7_R;g_recon_tmp.wr.w[8]=ec->w8_R;g_recon_tmp.wr.w[9]=ec->w9_R;g_recon_tmp.wr.w[10]=ec->w10+g_pre_dw10;g_recon_tmp.wr.w[11]=ec->w11+ec->d11_val;g_recon_tmp.wr.w[12]=g_surv_f12.w12+ec->d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+ec->d13_p;g_recon_tmp.wr.w[14]=ec->w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(ec->d12_tw,ec->p5,ec->did,ec->m4);if(!vr.ok) return 0u;
if(ec->mode_recon){ if(vr.A0==ec->A0_tgt&&vr.B0==ec->B0_tgt){ if(g_recon_cfc_left==0u){ g_w1_stop=1u; return 0u; } g_recon_cfc_left--; if(confirm_full_collision(ec->A0_tgt,ec->B0_tgt,ec->d12_tw,ec->d4_p,ec->did)){ g_w1_stop=1u; return 1u; } } return 0u; }
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
if(g_p1_dedup_calls<R40_P1_DEDUP_CAP){ g_p1_dedup_calls++; if(!p1_has_core(A38_cv,A39_cv)&&g_ncores<R40_MAX_CORES){ p1_store_core(g_ncores,g_surv_f12.win_lo,A39_cv,A38_cv); g_ncores++; } }
g_w1_stop=1u; return 1u;
}
static inline u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 d12_tw=g_surv_f12.d12,p5=g_surv_f12.p5,did=g_surv_f12.did,m4=g_surv_f12.m4;
u32 d11_val=k86_d11_at(did),d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),d4_p=0u-d13_p,w14_p=k86_w14_from_pm(p5,m4);
u32 EL9=g_surv_f12.EL9_b-g_surv_f12.w13,ER9=g_surv_f12.ER9_b-g_surv_f12.w13;
u32 AL5=EL9-g_surv_f12.T1_9_L,AR5=ER9-g_surv_f12.T1_9_R;
u32 T1_8_L=g_surv_f12.T1_8_Lb-cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5),T1_8_R=g_surv_f12.T1_8_Rb-cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);
u32 CE8_L=g_surv_f12.CE8_Lb-cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9),CE8_R=g_surv_f12.CE8_Rb-cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);
u32 EL8=CE8_L-g_surv_f12.w12,ER8=CE8_R-(g_surv_f12.w12+d12_tw),AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
u32 T1_7_L=g_surv_f12.AL7-cold_S0(g_surv_f12.AL6)-cold_MAJ(g_surv_f12.AL6,AL5,AL4),T1_7_R=g_surv_f12.AR7-cold_S0(g_surv_f12.AR6)-cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L-cold_S1(g_surv_f12.EL10)-cold_CH(g_surv_f12.EL10,EL9,EL8)-SHA256_K40_11;
u32 CE7_R=g_surv_f12.T1_11_R-cold_S1(g_surv_f12.ER10)-cold_CH(g_surv_f12.ER10,ER9,ER8)-SHA256_K40_11;
u32 rhs11=((g_surv_f12.AR6-g_surv_f12.AL6)-(cold_S0(AR5)-cold_S0(AL5)))-((g_surv_f12.T1_10_R-g_surv_f12.T1_10_L)-(cold_S1(ER9)-cold_S1(EL9))-g_pre_dw10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-d11_val,CE7_L-T1_7_L,CE7_R-d11_val,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11)) return 0u;
if(mode_recon){ if(g_p2s_e11_hi>=P2_SUP_RECON_E11_HI) return 0u;SUP_HL_INC(g_p2s_e11_lo,g_p2s_e11_hi);}
else { if(g_sup_ext11>=P1_SUP_EXT11) return 0u;g_sup_ext11++;}
u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
if(n11==0u) return 0u;
#define P12_OK_ALL() (mode_recon?(g_p2s_b10_hi<P2_SUP_RECON_B10_HI&&g_p2s_e10_hi<P2_SUP_RECON_E10_HI&&g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_bw_eq10<P1_SUP_BW_EQ10&&g_sup_eq10<P1_SUP_EQ10&&g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_E10() (mode_recon?(g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_CH2() (mode_recon?(g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
for (u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&P12_OK_ALL();i11++){
u32 w11=rd_r11_10(i11),EL7=CE7_L-w11,ER7=CE7_R-(w11+d11_val),AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6-cold_S0(AL5)-cold_MAJ(AL5,AL4,AL3),T1_6_R=g_surv_f12.AR6-cold_S0(AR5)-cold_MAJ(AR5,AR4,AR3);
u32 CE6_L=g_surv_f12.T1_10_L-cold_S1(EL9)-cold_CH(EL9,EL8,EL7)-SHA256_K40_10,CE6_R=g_surv_f12.T1_10_R-cold_S1(ER9)-cold_CH(ER9,ER8,ER7)-SHA256_K40_10;
u32 rhs10=((AR5-AL5)-(cold_S0(AR4)-cold_S0(AL4)))-((g_surv_f12.T1_9_R-g_surv_f12.T1_9_L)-(cold_S1(ER8)-cold_S1(EL8))-d9_p);
lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R-T1_6_R-g_pre_dw10,CE6_L-T1_6_L,CE6_R-g_pre_dw10,CE6_L,rhs10};
if(mode_recon) SUP_HL_INC(g_p2s_b10_lo,g_p2s_b10_hi);else g_sup_bw_eq10++;
if(!bitwave_lsb_exists_full(eq10)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_e10_lo,g_p2s_e10_hi);else g_sup_eq10++;
u32 n10=extract_lsbeq_fiber(eq10,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
for (u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&P12_OK_E10();i10++){
u32 w10=rd_r11_10(64u+i10),EL6=CE6_L-w10,ER6=CE6_R-(w10+g_pre_dw10),AL2=EL6-T1_6_L,AR2=ER6-T1_6_R;
if(AL2!=AR2) continue;
u32 T1_5_L=AL5-cold_S0(AL4)-cold_MAJ(AL4,AL3,AL2),T1_5_R=AR5-cold_S0(AR4)-cold_MAJ(AR4,AR3,AL2);
u32 CE5_L=g_surv_f12.T1_9_L-cold_S1(EL8)-cold_CH(EL8,EL7,EL6)-SHA256_K40_9,CE5_R=g_surv_f12.T1_9_R-cold_S1(ER8)-cold_CH(ER8,ER7,ER6)-SHA256_K40_9;
if((CE5_R-CE5_L-d9_p)!=(T1_5_R-T1_5_L)) continue;
u32 s3_tup=0u,K9=(T1_8_R-T1_8_L)-(cold_S1(ER7)-cold_S1(EL7))-d4_p;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,d9_p,K9,0u,P1_W9_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i9++){
u32 w9=rd_s3(i9),w9_R=w9+d9_p,dW8=0u-cold_ds0(w9,d9_p),EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,128u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i8++){
u32 w8=rd_s3(128u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8),EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=d4_p) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L,CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,160u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&P12_OK_CH2();i7++){
u32 w7=rd_s3(160u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7),E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;
if(mode_recon) SUP_HL_INC(g_p2s_ch2_lo,g_p2s_ch2_hi);else g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_r5_lo,g_p2s_r5_hi);else g_sup_r5++;
f6_emit_ctx_t ec={mode_recon,A0_tgt,B0_tgt,d12_tw,p5,did,m4,d4_p,d9_p,d11_val,d13_p,w14_p,AL3,AL2,A1,A0_s4,E3,EL4,ER4,CE2_L,T1_5_L,T1_4_L,rhs6,dW6,w7,w8,w9,w10,w11,w7_R,w8_R,w9_R,0u};
root1_t r6=solve_cheq2_f6_stream(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6,&ec);
if(r6.ok) return 1u;
}
}
}
}
}
return 0u;
}
#undef P12_OK_CH2
#undef P12_OK_E10
#undef P12_OK_ALL
#ifndef K86_P1_WINNER1_C
#define K86_P1_WINNER1_C
typedef _Bool    b1;
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#define W1_DK        0x80000000u
#define W1_K40_12    0x72be5d74u
#define W1_K40_13    0x80deb1feu
#define W1_K40_14    0x9bdc06a7u
#define W1_K40_15    0xc19bf174u
#define W1_K86_D15   0xf0ffe000u
#define W1_K86_D14   0x0a020000u
#define W1_K86_D4_R  0x8013bf80u
#define W1_K86_D13_R 0x7fec4080u
#define W1_K86_W15   0xb0577440u
#define W1_K86_X12   0x676597b4u
#ifndef W1_K86_A16_M
#define W1_K86_A16_M 0x9e3ec10cu
#endif
#ifndef W1_K86_E16_M
#define W1_K86_E16_M 0xe1796865u
#endif
#define W1_CORE_XA      0xa2140240u
#define W1_CORE_M_A19   0x22140240u
#define W1_CORE_A1_19   0x02000040u
#define W1_CORE_A2_19   0x20140200u
#define W1_CORE_M_E20   0x00082200u
#define W1_CORE_E1_20   0x00000200u
#define W1_CORE_E2_20   0x00082000u
#define W1_CORE_M_E19   0x20040200u
#define W1_CORE_DE18    0x7ffffe00u
#define W1_CORE_E1_19   0x20040200u
ALWAYS_INLINE u32 w1_S0(u32 x) { return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u)); }
ALWAYS_INLINE u32 w1_S1(u32 x) { return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u)); }
ALWAYS_INLINE u32 w1_CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g); }
ALWAYS_INLINE u32 w1_MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c); }
#define _WB(X,B) ((b1)(((X)>>(B))&1u))
ALWAYS_INLINE u32 w1_k86_d13_from_p(u32 p) {
    return 0x80144080u ^ ((p&1u)?0x001f8000u:0u) ^ ((p&2u)?0xffe07f00u:0u) ^ ((p&16u)?0x00007f00u:0u);
}
ALWAYS_INLINE u32 w1_k86_w14_from_p(u32 p) {
    return 0x8b30c9eau ^ ((p&1u)?0x40600200u:0u) ^ ((p&2u)?0xa1914a00u:0u)
                       ^ ((p&4u)?0x00011000u:0u) ^ ((p&8u)?0x40100200u:0u) ^ ((p&16u)?0x0000d000u:0u);
}
ALWAYS_INLINE u32 w1_k86_d11_from_did(u32 did) {
    return (did&2u) ? ((did&1u) ? 0x001fb000u : 0xffe05000u)
                    : ((did&1u) ? 0x00205000u : 0xffdfb000u);
}
ALWAYS_INLINE u32 w1_k86_512_did_from_t(u32 t) {
    u32 t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3, s0v=t7^t1^t6, s1v=t8^t1^p8^t6;
    return (s1v<<1u) | (s0v^s1v);
}
ALWAYS_INLINE u32 w1_k86_512_d12_from_t(u32 t) {
    u32 t0=t&1u, t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t4=(t>>4u)&1u, t5=(t>>5u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3, c8=p8^(t1&t2&t3);
    u32 rc=(1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1?0xE0u:0u)|(t2<<8u)|(t3<<9u)|(c8?0xC00u:0u)|((c8^1u)<<12u)
          |(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)?0x60000u:0u)|(3u<<20u)|(t6?0xC00000u:0u)|((t6^1u)<<24u)
          |(t7?0x1E000000u:0u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
    return rc - W1_K86_D4_R;
}
ALWAYS_INLINE u32 w1_k86_512_vv_u_from_t(u32 t) {
    u32 t0=t&1u, t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t4=(t>>4u)&1u, t5=(t>>5u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3;
    u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)?0x300u:0u)|(p8<<10u)|(t4<<12u)
            |((t5^1u)?0x18000u:0u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)?0x3000000u:0u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
    return (~vv_w) & W1_K86_X12;
}
typedef struct {
    u32 h_EL10,h_ER10,h_T10L,h_T10R,AL8,AL7,AR8,AR7,EL12,EL11,ER12,ER11;
    u32 h_T9L,h_T9R,h_EL9,h_ER9,brhs,T12L,T12R,T11L,T11R;
    u32 e1e,e2e,al87_m,al87_x,ar87_m,ar87_x,el1211_m,el12_n,er1211_m,er12_n;
    u32 h_T1_8_L,h_T1_8_R,h_CE8_L,h_CE8_R,h_rhs12;
} w1_oc_t;
typedef struct {
    u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9;
    u32 a1m,a1x,a2m,a2x,e1b,e2b,ca1,ca2;
    u32 h_ER9_d,w14,dp;
    u32 du,a1m_k,e2b_k,na2m_k,ne1b_k,u4;
} w1_pb_t;
typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb;
    w1_pb_t pb18;
    b1 pb18_ok;
    u32 p, m4;
    b1 p0, np0, p1;
    u64 f13_cnt, eq12_cnt;
    const void *ud_unused;
} w1_dfs_ctx_t;
static inline void w1_build_oc(w1_oc_t *oc, const u32 u[6]) {
    u32 kw15l=W1_K40_15+W1_K86_W15, kw15r=kw15l+W1_K86_D15, kw13rm1=W1_K40_13-1u;
    u32 A15=u[0],AL14=u[1],AR14=(AL14&~W1_CORE_M_A19)|W1_CORE_A2_19;
    u32 EL15=u[2],ER15=(EL15&~W1_CORE_M_E20)|W1_CORE_E2_20;
    u32 EL14=u[3],ER14=EL14&~W1_CORE_M_E19,ER13=u[4],EL13=ER13+W1_CORE_DE18,AL13=u[5],AR13=AL13^W1_DK;
    u32 a16s=W1_K86_A16_M-w1_S0(A15);
    u32 T16aL=a16s-w1_MAJ(A15,AL14,AL13),T16aRp=a16s-w1_MAJ(A15,AR14,AR13),T16aR=T16aRp^W1_DK;
    u32 AL12=W1_K86_E16_M-T16aL,AR12=W1_K86_E16_M-T16aRp;
    u32 EL12=(T16aL-w1_CH(EL15,EL14,EL13))-w1_S1(EL15),ER12=(T16aR-w1_CH(ER15,ER14,ER13))-w1_S1(ER15);
    u32 T15L=A15-(w1_S0(AL14)+w1_MAJ(AL14,AL13,AL12)),T15R=A15-(w1_S0(AR14)+w1_MAJ(AR14,AR13,AR12));
    u32 AL11=EL15-T15L,AR11=ER15-T15R;
    u32 EL11=T15L-(kw15l+w1_S1(EL14))-w1_CH(EL14,EL13,EL12),ER11=T15R-(kw15r+w1_S1(ER14))-w1_CH(ER14,ER13,ER12);
    u32 AL10=(EL14-AL14)+w1_S0(AL13)+w1_MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+w1_S0(AR13)+w1_MAJ(AR13,AR12,AR11);
    u32 T13L=AL13-(w1_S0(AL12)+w1_MAJ(AL12,AL11,AL10)),T13R=AR13-(w1_S0(AR12)+w1_MAJ(AR12,AR11,AR10));
    u32 AL9=EL13-T13L,AR9=ER13-T13R;
    u32 T12L=AL12-(w1_S0(AL11)+w1_MAJ(AL11,AL10,AL9)),T12R=AR12-(w1_S0(AR11)+w1_MAJ(AR11,AR10,AR9));
    u32 AL8=EL12-T12L,AR8=ER12-T12R;
    u32 T11L=AL11-(w1_S0(AL10)+w1_MAJ(AL10,AL9,AL8)),T11R=AR11-(w1_S0(AR10)+w1_MAJ(AR10,AR9,AR8));
    u32 AL7=EL11-T11L,AR7=ER11-T11R;
    oc->h_EL10=(EL14-AL10)-(W1_K40_14+w1_S1(EL13))-w1_CH(EL13,EL12,EL11);
    oc->h_ER10=(ER14-AR10)-((W1_K40_14+W1_K86_D14)+w1_S1(ER13))-w1_CH(ER13,ER12,ER11);
    oc->h_T10L=AL10-(w1_S0(AL9)+w1_MAJ(AL9,AL8,AL7)); oc->h_T10R=AR10-(w1_S0(AR9)+w1_MAJ(AR9,AR8,AR7));
    oc->h_T9L=AL9-w1_S0(AL8); oc->h_T9R=AR9-w1_S0(AR8);
    oc->h_EL9=T13L-kw13rm1-w1_S1(EL12); oc->h_ER9=T13R-kw13rm1-w1_S1(ER12);
    oc->AL8=AL8; oc->AL7=AL7; oc->AR8=AR8; oc->AR7=AR7;
    oc->EL12=EL12; oc->EL11=EL11; oc->ER12=ER12; oc->ER11=ER11;
    oc->T12L=T12L; oc->T12R=T12R; oc->T11L=T11L; oc->T11R=T11R;
    oc->brhs=0u-T12R+w1_S1(ER11)+T12L-w1_S1(EL11)+AR8-w1_S0(AR7)-AL8+w1_S0(AL7);
    oc->e1e=~ER11; oc->e2e=~EL11;
    oc->al87_m=AL8&AL7; oc->al87_x=AL8^AL7;
    oc->ar87_m=AR8&AR7; oc->ar87_x=AR8^AR7;
    oc->el1211_m=EL12&EL11; oc->el12_n=~EL12;
    oc->er1211_m=ER12&ER11; oc->er12_n=~ER12;
    oc->h_T1_8_L=AL8-w1_S0(AL7); oc->h_T1_8_R=AR8-w1_S0(AR7);
    oc->h_CE8_L=T12L-w1_S1(EL11)-W1_K40_12; oc->h_CE8_R=T12R-w1_S1(ER11)-W1_K40_12;
    oc->h_rhs12=(AR7-AL7)-(T11R-T11L);
}
ALWAYS_INLINE void w1_pb_finish(const w1_oc_t *oc, u32 o_el, u32 o_er, u32 o_al, u32 o_ar,
                                u32 h_er9d, u32 w14_n, u32 dp_n, w1_pb_t *dst) {
    u32 T9L=oc->h_T9L-(oc->al87_m|(oc->al87_x&o_al));
    u32 T9R=oc->h_T9R-(oc->ar87_m|(oc->ar87_x&o_ar));
    u32 EL9=oc->h_EL9-(oc->el1211_m|(oc->el12_n&o_el));
    u32 ER9=h_er9d-(oc->er1211_m|(oc->er12_n&o_er));
    dst->EL10=o_el; dst->ER10=o_er; dst->AL6=o_al; dst->AR6=o_ar;
    dst->T9L=T9L; dst->T9R=T9R; dst->EL9=EL9; dst->ER9=ER9;
    dst->a1m=oc->AR7&o_ar; dst->a1x=oc->AR7^o_ar;
    dst->a2m=oc->AL7&o_al; dst->a2x=oc->AL7^o_al;
    dst->e1b=oc->ER11&o_er; dst->e2b=oc->EL11&o_el;
    dst->ca1=ER9-T9R; dst->ca2=EL9-T9L;
    dst->h_ER9_d=h_er9d; dst->w14=w14_n; dst->dp=dp_n;
    dst->du=dst->a1x^dst->a2x^oc->e1e^oc->e2e;
    dst->a1m_k=dst->a1m^(dst->a1x&dst->ca1);
    dst->e2b_k=dst->e2b^(oc->e2e&dst->EL9);
    dst->na2m_k=~(dst->a2m^(dst->a2x&dst->ca2));
    dst->ne1b_k=~(dst->e1b^(oc->e1e&dst->ER9));
    dst->u4=dst->a1m_k^dst->e2b_k^dst->na2m_k^dst->ne1b_k;
}
static inline void w1_make_p_blk_0(const w1_oc_t *oc, w1_pb_t *pb) {
    u32 w14=0x8b30c9eau, d13=0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    u32 AL6=EL10-oc->h_T10L, AR6=ER10-oc->h_T10R;
    w1_pb_finish(oc, EL10, ER10, AL6, AR6, oc->h_ER9-d13, w14, W1_K86_D13_R-d13, pb);
}
static inline void w1_delta_p_blk_q7(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x0000d000u, d13_n = 0x80144080u ^ 0x00007f00u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
static inline void w1_delta_p_blk_m1(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00002000u) ? 0x00002000u : 0xffffe000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00002000u, src->dp, dst);
}
static inline void w1_delta_p_blk_m2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00040000u) ? 0x00040000u : 0xfffc0000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00040000u, src->dp, dst);
}
ALWAYS_INLINE void w1_delta_p_blk_p2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00011000u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, w14_n, src->dp, dst);
}
ALWAYS_INLINE void w1_delta_p_blk_p09(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00700000u;
    u32 d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
ALWAYS_INLINE void w1_delta_p_blk_p(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = w1_k86_w14_from_p(p), d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
ALWAYS_INLINE u64 w1_bw_lsb_step_u(u32 E,u32 O,u16 A,u16 B,u16 C,u16 D,u16 bm,b1 ba1,b1 ba2,b1 be1,b1 be2,b1 u1_flag){
    u16 p1=A^B,g1=A&B,p2=C^D,g2=C&D,s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
    u16 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx),p_odd=s0_^bm,g_sub=(~s0_)&bm;
    u16 t1=k1^g_sub,t2=k2^((~k1)&g_sub);
    u32 po=(u32)p_odd|((u32)p_odd<<16u),t132=(u32)t1|((u32)t1<<16u),t232=(u32)t2|((u32)t2<<16u);
    u32 isO=O&po,act=(E&~po)|isO,u1=t132^isO,u2=t232^(t132&isO),an2=act&~u2,ay2=act&u2;
    u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
    u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
    if (!u1_flag) {
        nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL); nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
        nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL); nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
    } else {
        nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt; nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
        nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt; nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
    }
    return nxt;
}
static __attribute__((noinline)) u32 w1_eq12_check_full(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did), vv_u=w1_k86_512_vv_u_from_t(t);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
    u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
    u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
    u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    u32 rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    u32 CA1=(CE8_R-T1_8_R-d12)+1u, CA2=(CE8_L-T1_8_L)+1u, CE1=(CE8_R-d12)+1u, CE2=CE8_L+1u;
    u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10;
    u32 xf=W1_K86_X12;
    u64 cur=1ULL<<32u;
    for (u32 b=0u; b<32u; b++) {
        b1 ba1=(b1)(CA1&1u),ba2=(b1)(CA2&1u),be1=(b1)(CE1&1u),be2=(b1)(CE2&1u),br=(b1)(rhs12&1u);
        u32 E=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL),O=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
        u16 bm=br?0xFFFFu:0u;
        u16 A1x=(a1x&1u)?0xFFFFu:0u,A0=(a1m&1u)?0xFFFFu:(A1x&(ba1?0x00FFu:0xFF00u));
        u16 E2e=(e2e&1u)?0xFFFFu:0u,B0=(e2b&1u)?0xFFFFu:(E2e&(be2?0x5555u:0xAAAAu));
        u16 A2x=(a2x&1u)?0xFFFFu:0u,C0=(u16)~((a2m&1u)?0xFFFFu:(A2x&(ba2?0x0F0Fu:0xF0F0u)));
        u16 E1e=(e1e&1u)?0xFFFFu:0u,D0=(u16)~((e1b&1u)?0xFFFFu:(E1e&(be1?0x3333u:0xCCCCu)));
        b1 vf=(b1)(xf&1u), vb=(b1)(vv_u&1u);
        u64 n0=(!vf||!vb)?w1_bw_lsb_step_u(E,O,A0,B0,C0,D0,bm,ba1,ba2,be1,be2,0):0ULL;
        u64 n1=(!vf||vb)?w1_bw_lsb_step_u(E,O,(u16)(A0^A1x),(u16)(B0^E2e),(u16)(C0^A2x),(u16)(D0^E1e),bm,ba1,ba2,be1,be2,1):0ULL;
        cur=n0|n1; if (!cur) return 0u;
        CA1>>=1u; CA2>>=1u; CE1>>=1u; CE2>>=1u; rhs12>>=1u;
        a1m>>=1u; a1x>>=1u; a2m>>=1u; a2x>>=1u; e1b>>=1u; e1e>>=1u; e2b>>=1u; e2e>>=1u;
        xf>>=1u; vv_u>>=1u;
    }
    return 1u;
}
typedef struct {
    u8 p0, p1, p2, p3;
    b1 v0, v1, v2, v3, ovf;
} w1_pk_s4_t;
ALWAYS_INLINE b1 w1_s4_push(w1_pk_s4_t *d, u8 np) {
    if (d->v0 && d->p0 == np) return 1;
    if (!d->v0) { d->p0 = np; d->v0 = 1; return 1; }
    if (d->v1 && d->p1 == np) return 1;
    if (!d->v1) { d->p1 = np; d->v1 = 1; return 1; }
    if (d->v2 && d->p2 == np) return 1;
    if (!d->v2) { d->p2 = np; d->v2 = 1; return 1; }
    if (d->v3 && d->p3 == np) return 1;
    if (!d->v3) { d->p3 = np; d->v3 = 1; return 1; }
    d->ovf = 1;
    return 0;
}
ALWAYS_INLINE b1 w1_s4_one_free(w1_pk_s4_t *d, u8 pk, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 du) {
    b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
    b1 A0=m1^(x1&(b1)(ca1^ba1)), B0=b2e^(e2&(b1)(ce2^be2));
    b1 nC0=(b1)!(m2^(x2&(b1)(ca2^ba2))), nD0=(b1)!(b1e^(e1&(b1)(ce1^be1)));
    b1 t1_=A0^B0, s1_=t1_^nC0, t2_=s1_^nD0, p0=t2_^q0^nr, p1=p0^du, q0_nr=q0&nr;
    if (p0) {
        b1 c1_=(A0&B0)|(t1_&nC0), c2_=(s1_&nD0)^q0_nr, t3_=q1^c1_;
        u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)|((u8)(ca1&ba1)<<2u)|((u8)(ca2&ba2)<<3u)|((u8)(ce1&be1)<<4u)|((u8)(ce2&be2)<<5u));
        if (!w1_s4_push(d, np)) return 0;
    }
    if (p1) {
        b1 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)|((u8)(ca1|ba1)<<2u)|((u8)(ca2|ba2)<<3u)|((u8)(ce1|be1)<<4u)|((u8)(ce2|be2)<<5u));
        if (!w1_s4_push(d, np)) return 0;
    }
    return 1;
}
ALWAYS_INLINE b1 w1_s4_one_fix(w1_pk_s4_t *d, u8 pk, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                               b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
    b1 A=m1^(x1&(b1)(ca1^ba1^vv)), B=b2e^(e2&(b1)(ce2^be2^vv));
    b1 nC=(b1)!(m2^(x2&(b1)(ca2^ba2^vv))), nD=(b1)!(b1e^(e1&(b1)(ce1^be1^vv)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    if (!(t2_^q0^nr)) return 1;
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)
              |((u8)((ca1&ba1)|(vv&(ca1^ba1)))<<2u)|((u8)((ca2&ba2)|(vv&(ca2^ba2)))<<3u)
              |((u8)((ce1&be1)|(vv&(ce1^be1)))<<4u)|((u8)((ce2&be2)|(vv&(ce2^be2)))<<5u));
    return w1_s4_push(d, np);
}
static inline b1 w1_pk_step_free_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                    b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    b1 du=x1^x2^e1^e2;
    if (s->v0 && !w1_s4_one_free(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_free(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_free(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_free(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}
static inline b1 w1_pk_step_fix_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                   b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    if (s->v0 && !w1_s4_one_fix(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_fix(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_fix(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_fix(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}
static __attribute__((noinline)) u32 w1_eq12_resume_hi(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t, w1_pk_s4_t s) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did), vv_u=w1_k86_512_vv_u_from_t(t);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
    u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
    u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
    u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    u32 rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    u32 CA1=(CE8_R-T1_8_R-d12)+1u, CA2=(CE8_L-T1_8_L)+1u, CE1=(CE8_R-d12)+1u, CE2=CE8_L+1u;
    u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10;
    s.ovf=0;
    for (u32 b=6u; b<32u; b++) {
        b1 ok = ((0x989A6840u >> b) & 1u)
            ? w1_pk_step_free_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b))
            : w1_pk_step_fix_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b),_WB(vv_u,b));
        if (!ok) return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    }
    return 1u;
}
static __attribute__((noinline)) u32 w1_eq12_fast_lo6(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u8 d12_6 = (u8)(4u | ((t&1u)<<3u) | (((t&1u)^1u)<<4u) | (((t>>1u)&1u)<<5u));
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u8 EL9=(u8)((u8)pb->EL9 - 1u - (u8)w), ER9=(u8)((u8)pb->ER9 - 1u - (u8)w);
    u8 AL5=(u8)(EL9 - (u8)pb->T9L), AR5=(u8)(ER9 - (u8)pb->T9R);
    u8 al6_8=(u8)AL6, ar6_8=(u8)AR6, el10_8=(u8)EL10, er10_8=(u8)ER10;
    u8 T1_8_L=(u8)((u8)oc->h_T1_8_L - (u8)(((u8)oc->AL7&(al6_8|AL5))|(al6_8&AL5)));
    u8 T1_8_R=(u8)((u8)oc->h_T1_8_R - (u8)(((u8)oc->AR7&(ar6_8|AR5))|(ar6_8&AR5)));
    u8 CE8_L=(u8)((u8)oc->h_CE8_L - (u8)(((u8)oc->EL11&el10_8)|((u8)(~(u8)oc->EL11)&EL9)));
    u8 CE8_R=(u8)((u8)oc->h_CE8_R - (u8)(((u8)oc->ER11&er10_8)|((u8)(~(u8)oc->ER11)&ER9)));
    u8 s0r=(u8)((u8)(AR6>>2u)^(u8)(AR6>>13u)^(u8)(AR6>>22u));
    u8 s0l=(u8)((u8)(AL6>>2u)^(u8)(AL6>>13u)^(u8)(AL6>>22u));
    u8 s1r=(u8)((u8)(ER10>>6u)^(u8)(ER10>>11u)^(u8)(ER10>>25u));
    u8 s1l=(u8)((u8)(EL10>>6u)^(u8)(EL10>>11u)^(u8)(EL10>>25u));
    u8 rhs12=(u8)((u8)oc->h_rhs12 - (u8)(s0r - s0l) + (u8)(s1r - s1l));
    u8 CA1=(u8)(CE8_R - T1_8_R - d12_6 + 1u), CA2=(u8)(CE8_L - T1_8_L + 1u);
    u8 CE1=(u8)(CE8_R - d12_6 + 1u), CE2=(u8)(CE8_L + 1u);
    u8 a1m=(u8)(ar6_8&AR5), a1x=(u8)(ar6_8^AR5), a2m=(u8)(al6_8&AL5), a2x=(u8)(al6_8^AL5);
    u8 e1b=(u8)(er10_8&ER9), e2b=(u8)(el10_8&EL9);
    u8 e1e=(u8)(~er10_8), e2e=(u8)(~el10_8);
    w1_pk_s4_t s={0u,0u,0u,0u,0,0,0,0,0};
    {
        b1 ba1=_WB(CA1,0), ba2=_WB(CA2,0), be1=_WB(CE1,0), be2=_WB(CE2,0), nr=(b1)!_WB(rhs12,0);
        b1 m1=_WB(a1m,0), x1=_WB(a1x,0), m2=_WB(a2m,0), x2=_WB(a2x,0);
        b1 b1e=_WB(e1b,0), e1=_WB(e1e,0), b2e=_WB(e2b,0), e2=_WB(e2e,0);
        b1 A0=m1^(x1&ba1), B0=b2e^(e2&be2), nC0=(b1)!(m2^(x2&ba2)), nD0=(b1)!(b1e^(e1&be1));
        b1 t1_=A0^B0, s1_=t1_^nC0, t2_=s1_^nD0, p0=t2_^nr, p1=p0^(x1^x2^e1^e2);
        if (!(p0|p1)) return 0u;
        if (p0) {
            b1 c1_=(A0&B0)|(t1_&nC0), c2_=s1_&nD0;
            u8 np=(u8)((u8)(c1_|c2_)|((u8)((!c1_)^c2_)<<1u));
            s.p0=np; s.v0=1;
        }
        if (p1) {
            b1 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, u1=A1^B1, v1=u1^nC1;
            b1 c1_=(A1&B1)|(u1&nC1), c2_=v1&nD1;
            u8 np=(u8)((u8)(c1_|c2_)|((u8)((!c1_)^c2_)<<1u)|((u8)ba1<<2u)|((u8)ba2<<3u)|((u8)be1<<4u)|((u8)be2<<5u));
            (void)w1_s4_push(&s, np);
        }
    }
    if (!w1_pk_step_free_4(&s,_WB(CA1,1),_WB(CA2,1),_WB(CE1,1),_WB(CE2,1),(b1)!_WB(rhs12,1),
                           _WB(a1m,1),_WB(a1x,1),_WB(a2m,1),_WB(a2x,1),_WB(e1b,1),_WB(e1e,1),_WB(e2b,1),_WB(e2e,1)))
        goto lo6_fail;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,2),_WB(CA2,2),_WB(CE1,2),_WB(CE2,2),(b1)!_WB(rhs12,2),
                          _WB(a1m,2),_WB(a1x,2),_WB(a2m,2),_WB(a2x,2),_WB(e1b,2),_WB(e1e,2),_WB(e2b,2),_WB(e2e,2),(b1)!_WB(t,0)))
        goto lo6_fail;
    if (!w1_pk_step_free_4(&s,_WB(CA1,3),_WB(CA2,3),_WB(CE1,3),_WB(CE2,3),(b1)!_WB(rhs12,3),
                           _WB(a1m,3),_WB(a1x,3),_WB(a2m,3),_WB(a2x,3),_WB(e1b,3),_WB(e1e,3),_WB(e2b,3),_WB(e2e,3)))
        goto lo6_fail;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,4),_WB(CA2,4),_WB(CE1,4),_WB(CE2,4),(b1)!_WB(rhs12,4),
                          _WB(a1m,4),_WB(a1x,4),_WB(a2m,4),_WB(a2x,4),_WB(e1b,4),_WB(e1e,4),_WB(e2b,4),_WB(e2e,4),_WB(t,1)))
        goto lo6_fail;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,5),_WB(CA2,5),_WB(CE1,5),_WB(CE2,5),(b1)!_WB(rhs12,5),
                          _WB(a1m,5),_WB(a1x,5),_WB(a2m,5),_WB(a2x,5),_WB(e1b,5),_WB(e1e,5),_WB(e2b,5),_WB(e2e,5),(b1)!_WB(t,1)))
        goto lo6_fail;
    if (g_win_eq12_hi >= P1_CAP_EQ12_HI) return 0u;
    g_win_eq12_hi++;
    return w1_eq12_resume_hi(oc, pb, w, t, s);
lo6_fail:
    if (!s.ovf || g_win_eq12_hi >= P1_CAP_EQ12_HI) return 0u;
    g_win_eq12_hi++;
    return w1_eq12_check_full(oc,pb,w,t);
}
static const w1_pb_t *g_w1_cur_pb = 0;
static __attribute__((noinline)) void w1_on_eq12_direct(const w1_oc_t *oc, u32 p5, u32 m4, u32 t9, u32 w13);
static inline void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop) return;
    if (g_win_f13 >= P1_CAP_F13_WIN) return;
    g_win_f13++;
    ctx->f13_cnt++;
    if (w1_eq12_fast_lo6(ctx->oc, ctx->pb, w, t)) {
        ctx->eq12_cnt++;
        g_w1_cur_pb = ctx->pb; w1_on_eq12_direct(ctx->oc, ctx->p, ctx->m4, t, w);
    }
}
ALWAYS_INLINE b1 w1_eq13_lo_b0(const w1_oc_t *oc, const w1_pb_t *pb, b1 wb,
                                b1 *nq1, b1 *nq0, b1 *nca1, b1 *nca2, b1 *nce1, b1 *nce2, b1 *ncr1, b1 *ncr2) {
    b1 ba1=_WB(pb->ca1,0), ba2=_WB(pb->ca2,0), be1=_WB(pb->ER9,0), be2=_WB(pb->EL9,0);
    b1 ub=(b1)!wb;
    b1 A=_WB(pb->a1m,0)^(_WB(pb->a1x,0)&(b1)(ba1^ub));
    b1 B=_WB(pb->e2b,0)^(_WB(oc->e2e,0)&(b1)(be2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,0)^(_WB(pb->a2x,0)&(b1)(ba2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,0)^(_WB(oc->e1e,0)&(b1)(be1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 nr=(b1)!_WB(oc->brhs,0);
    if (!(t2_^nr)) return 0;
    b1 c1_=(A&B)|(t1_&nC), c2_=s1_&nD;
    *nq0=(b1)((!c1_)^c2_); *nq1=(b1)(c1_|c2_);
    *nca1=ub&ba1; *nca2=ub&ba2; *nce1=ub&be1; *nce2=ub&be2;
    *ncr1=0; *ncr2=0;
    return 1;
}
ALWAYS_INLINE b1 w1_eq13_lo_b1(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,1), br_b=_WB(oc->brhs,1);
    b1 ba1=_WB(pb->ca1,1), ba2=_WB(pb->ca2,1), be1=_WB(pb->ER9,1), be2=_WB(pb->EL9,1);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,1)^(_WB(pb->a1x,1)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,1)^(_WB(oc->e2e,1)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,1)^(_WB(pb->a2x,1)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,1)^(_WB(oc->e1e,1)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(0);
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
ALWAYS_INLINE b1 w1_eq13_lo_b2(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,2), br_b=_WB(oc->brhs,2);
    b1 ba1=_WB(pb->ca1,2), ba2=_WB(pb->ca2,2), be1=_WB(pb->ER9,2), be2=_WB(pb->EL9,2);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,2)^(_WB(pb->a1x,2)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,2)^(_WB(oc->e2e,2)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,2)^(_WB(pb->a2x,2)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,2)^(_WB(oc->e1e,2)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(1);
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
ALWAYS_INLINE void w1_eq13_lo_b3(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,3), br_b=_WB(oc->brhs,3);
    b1 ba1=_WB(pb->ca1,3), ba2=_WB(pb->ca2,3), be1=_WB(pb->ER9,3), be2=_WB(pb->EL9,3);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,3)^(_WB(pb->a1x,3)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,3)^(_WB(oc->e2e,3)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,3)^(_WB(pb->a2x,3)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,3)^(_WB(oc->e1e,3)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<0u);
}
ALWAYS_INLINE b1 w1_eq13_lo_b4(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,4), br_b=_WB(oc->brhs,4);
    b1 ba1=_WB(pb->ca1,4), ba2=_WB(pb->ca2,4), be1=_WB(pb->ER9,4), be2=_WB(pb->EL9,4);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,4)^(_WB(pb->a1x,4)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,4)^(_WB(oc->e2e,4)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,4)^(_WB(pb->a2x,4)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,4)^(_WB(oc->e1e,4)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)!_WB(t,0));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
ALWAYS_INLINE void w1_eq13_lo_b5(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,5), br_b=_WB(oc->brhs,5);
    b1 ba1=_WB(pb->ca1,5), ba2=_WB(pb->ca2,5), be1=_WB(pb->ER9,5), be2=_WB(pb->EL9,5);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,5)^(_WB(pb->a1x,5)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,5)^(_WB(oc->e2e,5)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,5)^(_WB(pb->a2x,5)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,5)^(_WB(oc->e1e,5)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<1u);
}
ALWAYS_INLINE b1 w1_eq13_lo_b6(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,6), br_b=_WB(oc->brhs,6);
    b1 ba1=_WB(pb->ca1,6), ba2=_WB(pb->ca2,6), be1=_WB(pb->ER9,6), be2=_WB(pb->EL9,6);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,6)^(_WB(pb->a1x,6)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,6)^(_WB(oc->e2e,6)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,6)^(_WB(pb->a2x,6)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,6)^(_WB(oc->e1e,6)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(_WB(t,1));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
ALWAYS_INLINE b1 w1_eq13_lo_b7(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,7), br_b=_WB(oc->brhs,7);
    b1 ba1=_WB(pb->ca1,7), ba2=_WB(pb->ca2,7), be1=_WB(pb->ER9,7), be2=_WB(pb->EL9,7);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,7)^(_WB(pb->a1x,7)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,7)^(_WB(oc->e2e,7)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,7)^(_WB(pb->a2x,7)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,7)^(_WB(oc->e1e,7)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(_WB(t,1));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
ALWAYS_INLINE void w1_eq13_lo_b8(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,8), br_b=_WB(oc->brhs,8);
    b1 ba1=_WB(pb->ca1,8), ba2=_WB(pb->ca2,8), be1=_WB(pb->ER9,8), be2=_WB(pb->EL9,8);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,8)^(_WB(pb->a1x,8)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,8)^(_WB(oc->e2e,8)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,8)^(_WB(pb->a2x,8)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,8)^(_WB(oc->e1e,8)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<2u);
}
ALWAYS_INLINE void w1_eq13_lo_b9(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,9), br_b=_WB(oc->brhs,9);
    b1 ba1=_WB(pb->ca1,9), ba2=_WB(pb->ca2,9), be1=_WB(pb->ER9,9), be2=_WB(pb->EL9,9);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,9)^(_WB(pb->a1x,9)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,9)^(_WB(oc->e2e,9)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,9)^(_WB(pb->a2x,9)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,9)^(_WB(oc->e1e,9)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<3u);
}
ALWAYS_INLINE b1 w1_eq13_lo_b10(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,10), br_b=_WB(oc->brhs,10);
    b1 ba1=_WB(pb->ca1,10), ba2=_WB(pb->ca2,10), be1=_WB(pb->ER9,10), be2=_WB(pb->EL9,10);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,10)^(_WB(pb->a1x,10)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,10)^(_WB(oc->e2e,10)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,10)^(_WB(pb->a2x,10)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,10)^(_WB(oc->e1e,10)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)(((_WB(t,1)&_WB(t,2))^_WB(t,3))^(_WB(t,1)&_WB(t,2)&_WB(t,3))));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
ALWAYS_INLINE b1 w1_eq13_lo_b11(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,11), br_b=_WB(oc->brhs,11);
    b1 ba1=_WB(pb->ca1,11), ba2=_WB(pb->ca2,11), be1=_WB(pb->ER9,11), be2=_WB(pb->EL9,11);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,11)^(_WB(pb->a1x,11)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,11)^(_WB(oc->e2e,11)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,11)^(_WB(pb->a2x,11)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,11)^(_WB(oc->e1e,11)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)(((_WB(t,1)&_WB(t,2))^_WB(t,3))^(_WB(t,1)&_WB(t,2)&_WB(t,3))));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}
static inline void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    (void)q1;
    b1 wb = (b1)((b1)!(_WB(t,7)^_WB(w,10)^_WB(w,27)));
    b1 ub = (b1)!wb;
    b1 rcb = (b1)!_WB(t,8);
    b1 dp_b = _WB(pb->dp,31), br_b = _WB(oc->brhs,31);
    b1 nnr = br_b ^ rcb ^ dp_b ^ cr1 ^ cr2;
    b1 t2_ = _WB(pb->u4,31) ^ (_WB(pb->a1x,31) & ca1) ^ (_WB(oc->e2e,31) & ce2) ^ (_WB(pb->a2x,31) & ca2) ^ (_WB(oc->e1e,31) & ce1) ^ (ub & _WB(pb->du,31));
    if (!(t2_ ^ q0 ^ (b1)!nnr)) return;
    w1_on_f13_leaf(ctx, w | ((u32)wb << 31u), t);
}
static inline void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b30_ok) return;
    LFSR12_TICK_OK(g_w1_b30_l12, g_w1_b30_hi, g_w1_b30_ok, bcmp_b30_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,30), a2x=_WB(pb->a2x,30), e1e=_WB(oc->e1e,30), e2e=_WB(oc->e2e,30);
    b1 ba1=_WB(pb->ca1,30), ba2=_WB(pb->ca2,30), be1=_WB(pb->ER9,30), be2=_WB(pb->EL9,30);
    b1 dp_b=_WB(pb->dp,30), br_b=_WB(oc->brhs,30);
    b1 wb = (b1)((b1)!(_WB(t,4)^_WB(w,15)^_WB(w,19)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,30)^(a1x&(ta1^ub)), B=_WB(pb->e2b,30)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,30)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,30)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!(_WB(w,4)^ctx->p0));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b31(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<30u),t|((u32)rcb<<8u));
}
static inline void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,29), a2x=_WB(pb->a2x,29), e1e=_WB(oc->e1e,29), e2e=_WB(oc->e2e,29);
    b1 dp_b=_WB(pb->dp,29), br_b=_WB(oc->brhs,29);
    b1 p_a1=a1x&ca1, p_e2=e2e&ce2, p_a2=a2x&ca2, p_e1=e1e&ce1;
    b1 t2_0=_WB(pb->u4,29)^p_a1^p_e2^p_a2^p_e1;
    b1 rcb = (b1)((b1)!_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,29);
    if (!(ok1 | ok0)) return;
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b30_ok) continue;
      b1 ba1=_WB(pb->ca1,29), ba2=_WB(pb->ca2,29), be1=_WB(pb->ER9,29), be2=_WB(pb->EL9,29);
      b1 A0=_WB(pb->a1m_k,29)^p_a1, B0=_WB(pb->e2b_k,29)^p_e2;
      b1 nC0=_WB(pb->na2m_k,29)^p_a2, nD0=_WB(pb->ne1b_k,29)^p_e1;
      b1 q0_nr = q0 & nr;
      b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
      b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 t1_0=A0^B0, s1_0=t1_0^nC0;
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<29u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b30(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}
static inline void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b28_ok) return;
    LFSR12_TICK_OK(g_w1_b28_l12, g_w1_b28_hi, g_w1_b28_ok, bcmp_b28_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,28), a2x=_WB(pb->a2x,28), e1e=_WB(oc->e1e,28), e2e=_WB(oc->e2e,28);
    b1 ba1=_WB(pb->ca1,28), ba2=_WB(pb->ca2,28), be1=_WB(pb->ER9,28), be2=_WB(pb->EL9,28);
    b1 dp_b=_WB(pb->dp,28), br_b=_WB(oc->brhs,28);
    b1 wb = (b1)((b1)!(_WB(t,6)^_WB(w,7)^_WB(w,24)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,28)^(a1x&(ta1^ub)), B=_WB(pb->e2b,28)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,28)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,28)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b29(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<28u),t);
}
static inline void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,27), a2x=_WB(pb->a2x,27), e1e=_WB(oc->e1e,27), e2e=_WB(oc->e2e,27);
    b1 dp_b=_WB(pb->dp,27), br_b=_WB(oc->brhs,27);
    b1 p_a1=a1x&ca1, p_e2=e2e&ce2, p_a2=a2x&ca2, p_e1=e1e&ce1;
    b1 t2_0=_WB(pb->u4,27)^p_a1^p_e2^p_a2^p_e1;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,27);
    if (!(ok1 | ok0)) return;
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b28_ok) continue;
      b1 ba1=_WB(pb->ca1,27), ba2=_WB(pb->ca2,27), be1=_WB(pb->ER9,27), be2=_WB(pb->EL9,27);
      b1 A0=_WB(pb->a1m_k,27)^p_a1, B0=_WB(pb->e2b_k,27)^p_e2;
      b1 nC0=_WB(pb->na2m_k,27)^p_a2, nD0=_WB(pb->ne1b_k,27)^p_e1;
      b1 q0_nr = q0 & nr;
      b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
      b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 t1_0=A0^B0, s1_0=t1_0^nC0;
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<27u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b28(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}
static inline void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,26), a2x=_WB(pb->a2x,26), e1e=_WB(oc->e1e,26), e2e=_WB(oc->e2e,26);
    b1 ba1=_WB(pb->ca1,26), ba2=_WB(pb->ca2,26), be1=_WB(pb->ER9,26), be2=_WB(pb->EL9,26);
    b1 dp_b=_WB(pb->dp,26), br_b=_WB(oc->brhs,26);
    b1 p8=(b1)((_WB(t,1)&_WB(t,2))^_WB(t,3));
    b1 wb = (b1)((b1)!(_WB(w,11)^_WB(w,15)^p8));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,26)^(a1x&(ta1^ub)), B=_WB(pb->e2b,26)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,26)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,26)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b27(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<26u),t);
}
static inline void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,25), a1x=_WB(pb->a1x,25), a2m=_WB(pb->a2m,25), a2x=_WB(pb->a2x,25);
    b1 e1b=_WB(pb->e1b,25), e1e=_WB(oc->e1e,25), e2b=_WB(pb->e2b,25), e2e=_WB(oc->e2e,25);
    b1 ba1=_WB(pb->ca1,25), ba2=_WB(pb->ca2,25), be1=_WB(pb->ER9,25), be2=_WB(pb->EL9,25);
    b1 dp_b=_WB(pb->dp,25), br_b=_WB(oc->brhs,25);
    b1 wb = (b1)(_WB(t,1)^_WB(t,2)^_WB(w,10)^_WB(w,14));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b26(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<25u),t|((u32)rcb_ref<<7u));
}
static inline void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b24_ok) return;
    LFSR12_TICK_OK(g_w1_b24_l12, g_w1_b24_hi, g_w1_b24_ok, bcmp_b24_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,24), a2x=_WB(pb->a2x,24), e1e=_WB(oc->e1e,24), e2e=_WB(oc->e2e,24);
    b1 ba1=_WB(pb->ca1,24), ba2=_WB(pb->ca2,24), be1=_WB(pb->ER9,24), be2=_WB(pb->EL9,24);
    b1 dp_b=_WB(pb->dp,24), br_b=_WB(oc->brhs,24);
    b1 wb = (b1)((b1)!(_WB(w,3)^_WB(w,20)^_WB(t,5)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,24)^(a1x&(ta1^ub)), B=_WB(pb->e2b,24)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,24)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,24)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b25(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<24u),t);
}
static inline void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,23), a2x=_WB(pb->a2x,23), e1e=_WB(oc->e1e,23), e2e=_WB(oc->e2e,23);
    b1 ba1=_WB(pb->ca1,23), ba2=_WB(pb->ca2,23), be1=_WB(pb->ER9,23), be2=_WB(pb->EL9,23);
    b1 dp_b=_WB(pb->dp,23), br_b=_WB(oc->brhs,23);
    b1 A0=_WB(pb->a1m_k,23)^(a1x&ca1), B0=_WB(pb->e2b_k,23)^(e2e&ce2);
    b1 nC0=_WB(pb->na2m_k,23)^(a2x&ca2), nD0=_WB(pb->ne1b_k,23)^(e1e&ce1);
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,23);
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b24_ok) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<23u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b24(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}
static inline void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b22_ok) return;
    LFSR12_TICK_OK(g_w1_b22_l12, g_w1_b22_hi, g_w1_b22_ok, bcmp_b22_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,22), a1x=_WB(pb->a1x,22), a2m=_WB(pb->a2m,22), a2x=_WB(pb->a2x,22);
    b1 e1b=_WB(pb->e1b,22), e1e=_WB(oc->e1e,22), e2b=_WB(pb->e2b,22), e2e=_WB(oc->e2e,22);
    b1 ba1=_WB(pb->ca1,22), ba2=_WB(pb->ca2,22), be1=_WB(pb->ER9,22), be2=_WB(pb->EL9,22);
    b1 dp_b=_WB(pb->dp,22), br_b=_WB(oc->brhs,22);
    b1 wb = (b1)((b1)!(_WB(t,1)^_WB(w,7)^_WB(w,11)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b23(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<22u),t|((u32)rcb_ref<<6u));
}
static inline void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,21), a2x=_WB(pb->a2x,21), e1e=_WB(oc->e1e,21), e2e=_WB(oc->e2e,21);
    b1 dp_b=_WB(pb->dp,21), br_b=_WB(oc->brhs,21);
    b1 p_a1=a1x&ca1, p_e2=e2e&ce2, p_a2=a2x&ca2, p_e1=e1e&ce1;
    b1 t2_0=_WB(pb->u4,21)^p_a1^p_e2^p_a2^p_e1;
    b1 s1b = (b1)!(dp_b ^ cr1);
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,21);
    if (!(ok1 | ok0)) return;
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b22_ok) continue;
      b1 ba1=_WB(pb->ca1,21), ba2=_WB(pb->ca2,21), be1=_WB(pb->ER9,21), be2=_WB(pb->EL9,21);
      b1 A0=_WB(pb->a1m_k,21)^p_a1, B0=_WB(pb->e2b_k,21)^p_e2;
      b1 nC0=_WB(pb->na2m_k,21)^p_a2, nD0=_WB(pb->ne1b_k,21)^p_e1;
      b1 q0_nr = q0 & nr;
      b1 ncr1 = dp_b | cr1;
      b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 t1_0=A0^B0, s1_0=t1_0^nC0;
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<21u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b22(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}
static inline void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b20_ok) return;
    LFSR12_TICK_OK(g_w1_b20_l12, g_w1_b20_hi, g_w1_b20_ok, bcmp_b20_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,20), a2x=_WB(pb->a2x,20), e1e=_WB(oc->e1e,20), e2e=_WB(oc->e2e,20);
    b1 ba1=_WB(pb->ca1,20), ba2=_WB(pb->ca2,20), be1=_WB(pb->ER9,20), be2=_WB(pb->EL9,20);
    b1 dp_b=_WB(pb->dp,20), br_b=_WB(oc->brhs,20);
    b1 wb = (b1)(ctx->p1);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,20)^(a1x&(ta1^ub)), B=_WB(pb->e2b,20)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,20)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,20)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 s1b = (b1)!(dp_b ^ cr1);
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = dp_b | cr1;
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b21(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<20u),t);
}
static inline void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,19), a2x=_WB(pb->a2x,19), e1e=_WB(oc->e1e,19), e2e=_WB(oc->e2e,19);
    b1 dp_b=_WB(pb->dp,19), br_b=_WB(oc->brhs,19);
    b1 p_a1=a1x&ca1, p_e2=e2e&ce2, p_a2=a2x&ca2, p_e1=e1e&ce1;
    b1 t2_0=_WB(pb->u4,19)^p_a1^p_e2^p_a2^p_e1;
    b1 s1b = dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,19);
    if (!(ok1 | ok0)) return;
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b20_ok) continue;
      b1 ba1=_WB(pb->ca1,19), ba2=_WB(pb->ca2,19), be1=_WB(pb->ER9,19), be2=_WB(pb->EL9,19);
      b1 A0=_WB(pb->a1m_k,19)^p_a1, B0=_WB(pb->e2b_k,19)^p_e2;
      b1 nC0=_WB(pb->na2m_k,19)^p_a2, nD0=_WB(pb->ne1b_k,19)^p_e1;
      b1 q0_nr = q0 & nr;
      b1 ncr1 = dp_b & cr1;
      b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 t1_0=A0^B0, s1_0=t1_0^nC0;
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<19u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b20(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}
static inline void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b18_ok) return;
    LFSR12_TICK_OK(g_w1_b18_l12, g_w1_b18_hi, g_w1_b18_ok, bcmp_b18_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,18), a2x=_WB(pb->a2x,18), e1e=_WB(oc->e1e,18), e2e=_WB(oc->e2e,18);
    b1 ba1=_WB(pb->ca1,18), ba2=_WB(pb->ca2,18), be1=_WB(pb->ER9,18), be2=_WB(pb->EL9,18);
    b1 dp_b=_WB(pb->dp,18), br_b=_WB(oc->brhs,18);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,18)^(a1x&(ta1^ub)), B=_WB(pb->e2b,18)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,18)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,18)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b19(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<18u),t);
}
static inline void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b17_ok) return;
    LFSR12_TICK_OK(g_w1_b17_l12, g_w1_b17_hi, g_w1_b17_ok, bcmp_b17_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,17), a2x=_WB(pb->a2x,17), e1e=_WB(oc->e1e,17), e2e=_WB(oc->e2e,17);
    b1 ba1=_WB(pb->ca1,17), ba2=_WB(pb->ca2,17), be1=_WB(pb->ER9,17), be2=_WB(pb->EL9,17);
    b1 dp_b=_WB(pb->dp,17), br_b=_WB(oc->brhs,17);
    b1 A0=_WB(pb->a1m_k,17)^(a1x&ca1), B0=_WB(pb->e2b_k,17)^(e2e&ce2);
    b1 nC0=_WB(pb->na2m_k,17)^(a2x&ca2), nD0=_WB(pb->ne1b_k,17)^(e1e&ce1);
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,17);
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b18_ok) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<17u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      for (u32 m2 = 0u; m2 < 2u; m2++) {
        const w1_pb_t *sv_pb = ctx->pb; u32 sv_m4 = ctx->m4;
        if (m2) {
          if (!ctx->pb18_ok) { w1_delta_p_blk_m2(oc, pb, &ctx->pb18); ctx->pb18_ok = 1; }
          ctx->pb = &ctx->pb18; ctx->m4 = sv_m4 | 2u;
        }
        w1_eq13_b18(ctx, nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2, nw, t);
        if (m2) { ctx->pb = sv_pb; ctx->m4 = sv_m4; }
      }
    }
}
static inline void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,16), a2x=_WB(pb->a2x,16), e1e=_WB(oc->e1e,16), e2e=_WB(oc->e2e,16);
    b1 dp_b=_WB(pb->dp,16), br_b=_WB(oc->brhs,16);
    b1 p_a1=a1x&ca1, p_e2=e2e&ce2, p_a2=a2x&ca2, p_e1=e1e&ce1;
    b1 t2_0=_WB(pb->u4,16)^p_a1^p_e2^p_a2^p_e1;
    b1 rcb = (b1)(_WB(w,1)^_WB(w,7)^_WB(w,11)^_WB(t,1)^ctx->p0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ _WB(pb->du,16);
    if (!(ok1 | ok0)) return;
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      if (g_w1_stop || !g_w1_b17_ok) continue;
      b1 ba1=_WB(pb->ca1,16), ba2=_WB(pb->ca2,16), be1=_WB(pb->ER9,16), be2=_WB(pb->EL9,16);
      b1 A0=_WB(pb->a1m_k,16)^p_a1, B0=_WB(pb->e2b_k,16)^p_e2;
      b1 nC0=_WB(pb->na2m_k,16)^p_a2, nD0=_WB(pb->ne1b_k,16)^p_e1;
      b1 q0_nr = q0 & nr;
      b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
      b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 t1_0=A0^B0, s1_0=t1_0^nC0;
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<16u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b17(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t|((u32)rcb<<5u));
    }
}
static inline void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,15), a2x=_WB(pb->a2x,15), e1e=_WB(oc->e1e,15), e2e=_WB(oc->e2e,15);
    b1 ba1=_WB(pb->ca1,15), ba2=_WB(pb->ca2,15), be1=_WB(pb->ER9,15), be2=_WB(pb->EL9,15);
    b1 dp_b=_WB(pb->dp,15), br_b=_WB(oc->brhs,15);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,15)^(a1x&(ta1^ub)), B=_WB(pb->e2b,15)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,15)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,15)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 s1b = dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = dp_b & cr1;
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b16(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<15u),t);
}
static inline void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,14), a2x=_WB(pb->a2x,14), e1e=_WB(oc->e1e,14), e2e=_WB(oc->e2e,14);
    b1 ba1=_WB(pb->ca1,14), ba2=_WB(pb->ca2,14), be1=_WB(pb->ER9,14), be2=_WB(pb->EL9,14);
    b1 dp_b=_WB(pb->dp,14), br_b=_WB(oc->brhs,14);
    b1 wb = (b1)(ctx->np0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,14)^(a1x&(ta1^ub)), B=_WB(pb->e2b,14)^(e2e&(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,14)^(a2x&(ta2^ub))), nD=(b1)!(_WB(pb->e1b,14)^(e1e&(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,4));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b15(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<14u),t);
}
static inline void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b13_ok) return;
    LFSR12_TICK_OK(g_w1_b13_l12, g_w1_b13_hi, g_w1_b13_ok, bcmp_b13_lt);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1x=_WB(pb->a1x,13), a2x=_WB(pb->a2x,13), e1e=_WB(oc->e1e,13), e2e=_WB(oc->e2e,13);
    b1 ba1=_WB(pb->ca1,13), ba2=_WB(pb->ca2,13), be1=_WB(pb->ER9,13), be2=_WB(pb->EL9,13);
    b1 dp_b=_WB(pb->dp,13), br_b=_WB(oc->brhs,13);
    b1 A0=_WB(pb->a1m_k,13)^(a1x&ca1), B0=_WB(pb->e2b_k,13)^(e2e&ce2);
    b1 nC0=_WB(pb->na2m_k,13)^(a2x&ca2), nD0=_WB(pb->ne1b_k,13)^(e1e&ce1);
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 dc = dp_b ^ cr1, bc = br_b ^ cr2, d_and = dp_b & cr1, b_and = br_b & cr2;
    for (u32 br = 0u; br < 2u; br++) {
      b1 nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2, rcb_ref; u32 nw;
      if (!br) {
        b1 rbit=t2_0^q0, rc_pb=rbit^bc; rcb_ref=rc_pb^dc;
        ncr1=d_and|(rcb_ref&dc); ncr2=b_and|(rc_pb&bc);
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^(q0&t2_0), t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|0x2000u;
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1, u2=v1^nD1;
        b1 rbit=u2^q0, rc_pb=rbit^bc; rcb_ref=rc_pb^dc;
        ncr1=d_and|(rcb_ref&dc); ncr2=b_and|(rc_pb&bc);
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^(q0&u2), t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b14(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t|((u32)rcb_ref<<4u));
    }
}
typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb0, *pq7;
    w1_dfs_ctx_t *ctx;
    u32 q7, p1, q9, p00;
    w1_pb_t b00, bp_p2, bp_p09, bp_p09_p2;
    w1_pb_t bp13_0, bp13_1, bp13_2, bp13_3;
    w1_pb_t pb18_00, pb18_01, pb18_10, pb18_11, pb18_20, pb18_21, pb18_30, pb18_31;
    b1 b00_ok, p2_ok, p09_ok, p09p2_ok;
    b1 m1_0, m1_1, m1_2, m1_3;
    b1 m2_00, m2_01, m2_10, m2_11, m2_20, m2_21, m2_30, m2_31;
    b1 any_b6, any_b8;
} w1_fib_t;
ALWAYS_INLINE void w1_on_b11_hit(w1_fib_t *f, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !g_w1_b11_ok) return;
    LFSR12_TICK_OK(g_w1_b11_l12, g_w1_b11_hi, g_w1_b11_ok, bcmp_b11_lt);
    if (!f->p2_ok) { w1_delta_p_blk_p2(f->oc, &f->b00, &f->bp_p2); f->p2_ok = 1; }
    if (!f->p09_ok) { w1_delta_p_blk_p09(f->oc, &f->b00, f->p00^9u, &f->bp_p09); f->p09_ok = 1; }
    if (!f->p09p2_ok) { w1_delta_p_blk_p2(f->oc, &f->bp_p09, &f->bp_p09_p2); f->p09p2_ok = 1; }
    const w1_oc_t *oc = f->oc;
    b1 t1t=_WB(t,1), t2t=_WB(t,2), t3t=_WB(t,3), p8=(b1)((t1t&t2t)^t3t), c8=(b1)(p8^(t1t&t2t&t3t));
    b1 rcb=(b1)!c8;
    u32 st = 0u;
    while (st < 16u) {
      u32 pi = st >> 2u, br = (st >> 1u) & 1u, m0 = st & 1u;
      const w1_pb_t *bp = (pi==0u)?&f->b00:(pi==1u)?&f->bp_p2:(pi==2u)?&f->bp_p09:&f->bp_p09_p2;
      w1_pb_t *bp13 = (pi==0u)?&f->bp13_0:(pi==1u)?&f->bp13_1:(pi==2u)?&f->bp13_2:&f->bp13_3;
      b1 *m1_ok = (pi==0u)?&f->m1_0:(pi==1u)?&f->m1_1:(pi==2u)?&f->m1_2:&f->m1_3;
      w1_pb_t *pb18_p = m0 ? ((pi==0u)?&f->pb18_01:(pi==1u)?&f->pb18_11:(pi==2u)?&f->pb18_21:&f->pb18_31)
                           : ((pi==0u)?&f->pb18_00:(pi==1u)?&f->pb18_10:(pi==2u)?&f->pb18_20:&f->pb18_30);
      b1 *m2_p = m0 ? ((pi==0u)?&f->m2_01:(pi==1u)?&f->m2_11:(pi==2u)?&f->m2_21:&f->m2_31)
                    : ((pi==0u)?&f->m2_00:(pi==1u)?&f->m2_10:(pi==2u)?&f->m2_20:&f->m2_30);
      u32 pv = (pi==0u)?f->p00:(pi==1u)?(f->p00|4u):(pi==2u)?(f->p00^9u):((f->p00^9u)|4u);
      b1 dp_b=_WB(bp->dp,12), br_b=_WB(oc->brhs,12);
      b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
      b1 a1m=_WB(bp->a1m,12), a1x=_WB(bp->a1x,12), a2m=_WB(bp->a2m,12), a2x=_WB(bp->a2x,12);
      b1 e1b=_WB(bp->e1b,12), e1e=_WB(oc->e1e,12), e2b=_WB(bp->e2b,12), e2e=_WB(oc->e2e,12);
      b1 ba1=_WB(bp->ca1,12), ba2=_WB(bp->ca2,12), be1=_WB(bp->ER9,12), be2=_WB(bp->EL9,12);
      b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
      b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
      b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
      b1 ok1=t2_0^q0^nr, ok0=ok1^(a1x^a2x^e1e^e2e);
      if (!(ok1|ok0)) { st = (st + 4u) & ~3u; continue; }
      if (!(*m1_ok)) { w1_delta_p_blk_m1(oc,bp,bp13); *m1_ok=1; }
      if (!(br ? ok0 : ok1)) { st = (st + 2u) & ~1u; continue; }
      w1_dfs_ctx_t *ctx = f->ctx;
      ctx->p = pv; ctx->p0 = (b1)(pv&1u); ctx->np0 = (b1)!ctx->p0; ctx->p1 = (b1)f->p1;
      b1 q0_nr=q0&nr;
      b1 ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
      b1 ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
      b1 nq1, nq0, ca1_, ca2_, ce1_, ce2_; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        ca1_=ca1&ba1; ca2_=ca2&ba2; ce1_=ce1&be1; ce2_=ce2&be2; nw=w|0x1000u;
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e, u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        ca1_=ca1|ba1; ca2_=ca2|ba2; ce1_=ce1|be1; ce2_=ce2|be2; nw=w;
      }
      ctx->pb = m0 ? bp13 : bp; ctx->m4 = m0; ctx->pb18_ok = *m2_p;
      if (*m2_p) ctx->pb18 = *pb18_p;
      w1_eq13_b13(ctx, nq1, nq0, ca1_, ca2_, ce1_, ce2_, ncr1, ncr2, nw, t);
      if (!*m2_p && ctx->pb18_ok) { *pb18_p = ctx->pb18; *m2_p = 1; }
      st++;
    }
}
static inline void w1_run_fiber(w1_fib_t *f) {
    const w1_oc_t *oc = f->oc;
    const w1_pb_t *pb0 = f->pb0;
    const w1_pb_t *pq7 = f->pq7;
    b1 q7 = (b1)f->q7, p1 = (b1)f->p1;
    for (u32 w0=0u;w0<2u;w0++){ b1 q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1;
      if(!w1_eq13_lo_b0(oc,pb0,(b1)w0,&q1_1,&q0_1,&a1_1,&a2_1,&e1_1,&e2_1,&r1_1,&r2_1)) continue;
    for (u32 w1=0u;w1<2u;w1++){ b1 q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2;
      if(g_w1_stop||!g_w1_lo_ok) continue;
      LFSR12_TICK_OK(g_w1_lo_l12,g_w1_lo_hi,g_w1_lo_ok,bcmp_lo_lt);
      if(!w1_eq13_lo_b1(oc,pb0,q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1,(b1)w1,&q1_2,&q0_2,&a1_2,&a2_2,&e1_2,&e2_2,&r1_2,&r2_2)) continue;
    for (u32 w2=0u;w2<2u;w2++){ b1 q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3;
      if(!w1_eq13_lo_b2(oc,pb0,q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2,(b1)w2,&q1_3,&q0_3,&a1_3,&a2_3,&e1_3,&e2_3,&r1_3,&r2_3)) continue;
    for (u32 w3=0u;w3<2u;w3++){ b1 q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4; u32 t4_;
      w1_eq13_lo_b3(oc,pb0,q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3,0u,(b1)w3,&q1_4,&q0_4,&a1_4,&a2_4,&e1_4,&e2_4,&r1_4,&r2_4,&t4_);
    for (u32 w4=0u;w4<2u;w4++){ b1 q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5;
      if(!w1_eq13_lo_b4(oc,pb0,q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4,t4_,(b1)w4,&q1_5,&q0_5,&a1_5,&a2_5,&e1_5,&e2_5,&r1_5,&r2_5)) continue;
    for (u32 w5=0u;w5<2u;w5++){ b1 q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6; u32 t6_;
      w1_eq13_lo_b5(oc,pb0,q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5,t4_,(b1)w5,&q1_6,&q0_6,&a1_6,&a2_6,&e1_6,&e2_6,&r1_6,&r2_6,&t6_);
      u32 ww5=w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u);
    for (u32 w6=0u;w6<2u;w6++){ b1 q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7;
      if(!w1_eq13_lo_b6(oc,pb0,q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6,t6_,(b1)w6,&q1_7,&q0_7,&a1_7,&a2_7,&e1_7,&e2_7,&r1_7,&r2_7)) continue;
      f->any_b6 = 1;
      b1 q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8;
      if(!w1_eq13_lo_b7(oc,pq7,q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7,t6_,q7,&q1_8,&q0_8,&a1_8,&a2_8,&e1_8,&e2_8,&r1_8,&r2_8)) continue;
      for (u32 w8=0u;w8<2u;w8++){ b1 q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9; u32 t9_;
        w1_eq13_lo_b8(oc,pq7,q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8,t6_,(b1)w8,&q1_9,&q0_9,&a1_9,&a2_9,&e1_9,&e2_9,&r1_9,&r2_9,&t9_);
        f->any_b8 = 1;
        if (!f->b00_ok) {
            if (f->p00 == 0u) f->b00 = *pb0;
            else if (f->p00 == 16u) f->b00 = *pq7;
            else w1_delta_p_blk_p(oc, pq7, f->p00, &f->b00);
            f->b00_ok = 1;
        }
        b1 wb9=(b1)((b1)w5^_WB(t9_,0)^(b1)!p1);
        b1 q1_10,q0_10,a1_10,a2_10,e1_10,e2_10,r1_10,r2_10; u32 t10_;
        w1_eq13_lo_b9(oc,&f->b00,q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9,t9_,wb9,&q1_10,&q0_10,&a1_10,&a2_10,&e1_10,&e2_10,&r1_10,&r2_10,&t10_);
        u32 ww9=ww5|(w6<<6u)|(f->q7<<7u)|(w8<<8u)|((u32)wb9<<9u);
        for (u32 w10=0u;w10<2u;w10++){ b1 q1_11,q0_11,a1_11,a2_11,e1_11,e2_11,r1_11,r2_11;
          if(!w1_eq13_lo_b10(oc,&f->b00,q1_10,q0_10,a1_10,a2_10,e1_10,e2_10,r1_10,r2_10,t10_,(b1)w10,&q1_11,&q0_11,&a1_11,&a2_11,&e1_11,&e2_11,&r1_11,&r2_11)) continue;
          for (u32 w11=0u;w11<2u;w11++){ b1 q1_12,q0_12,a1_12,a2_12,e1_12,e2_12,r1_12,r2_12;
            if(!w1_eq13_lo_b11(oc,&f->b00,q1_11,q0_11,a1_11,a2_11,e1_11,e2_11,r1_11,r2_11,t10_,(b1)w11,&q1_12,&q0_12,&a1_12,&a2_12,&e1_12,&e2_12,&r1_12,&r2_12)) continue;
            w1_on_b11_hit(f,q1_12,q0_12,a1_12,a2_12,e1_12,e2_12,r1_12,r2_12,ww9|(w10<<10u)|(w11<<11u),t10_);
          }
        }
      }
    }}}}}}}
}
static inline void w1_run_outer_128x512(const w1_oc_t *oc, w1_dfs_ctx_t *ctx) {
    w1_pb_t pb0; w1_make_p_blk_0(oc, &pb0);
    w1_pb_t pq7; b1 pq7_ok = 0;
    ctx->oc = oc;
    w1_fib_t f;
    f.oc = oc; f.pb0 = &pb0; f.ctx = ctx;
    for (u32 q7=0u; q7<2u; q7++) {
        if (q7 == 0u) { f.pq7 = &pb0; }
        else { if (!pq7_ok) { w1_delta_p_blk_q7(oc, &pb0, &pq7); pq7_ok = 1; } f.pq7 = &pq7; }
        f.q7 = q7; f.any_b6 = 0; f.any_b8 = 0;
        for (u32 p1=0u; p1<2u; p1++) {
            for (u32 q9=0u; q9<2u; q9++) {
                if ((p1 | q9) && !f.any_b8) { p1 = 2u; break; }
                u32 p4 = q7 ^ p1;
                f.p1 = p1; f.q9 = q9; f.p00 = (p1<<1u)|((q9^p1)<<3u)|(p4<<4u);
                f.b00_ok=0; f.p2_ok=0; f.p09_ok=0; f.p09p2_ok=0;
                f.m1_0=0; f.m1_1=0; f.m1_2=0; f.m1_3=0;
                f.m2_00=0; f.m2_01=0; f.m2_10=0; f.m2_11=0; f.m2_20=0; f.m2_21=0; f.m2_30=0; f.m2_31=0;
                w1_run_fiber(&f);
                if (q7 == 0u && !f.any_b6) return;
            }
        }
    }
}
#endif
static __attribute__((noinline)) void w1_on_eq12_direct(const w1_oc_t *oc, u32 p5, u32 m4, u32 t9, u32 w13) {
  if (g_w1_stop) return;
  if (g_win_f12 >= P1_CAP_F12_BW) return;
  if (g_w1_cb_mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
  const w1_pb_t *pb = g_w1_cur_pb;
  u32 did = k86_did_from_t(t9), d12_tw = k86_rc_from_t(t9) - g_pre_dw4_r;
  u32 f12_vv = k86_vv_u_from_t(t9), d11_val = k86_d11_at(did);
  u32 EL9_b = pb->EL9 - 1u, ER9_b = pb->ER9 - 1u;
  u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
  u32 AL5 = EL9 - pb->T9L, AR5 = ER9 - pb->T9R;
  u32 T1_8_L = oc->h_T1_8_L - cold_MAJ(oc->AL7, pb->AL6, AL5), T1_8_R = oc->h_T1_8_R - cold_MAJ(oc->AR7, pb->AR6, AR5);
  u32 CE8_L = oc->h_CE8_L - cold_CH(oc->EL11, pb->EL10, EL9), CE8_R = oc->h_CE8_R - cold_CH(oc->ER11, pb->ER10, ER9);
  u32 rhs12 = oc->h_rhs12 - (cold_S0(pb->AR6) - cold_S0(pb->AL6)) + (cold_S1(pb->ER10) - cold_S1(pb->EL10)) + d11_val;
  lsbeq_t eq12_not = {pb->AR6, AR5, pb->AL6, AL5, pb->ER10, ER9, pb->EL10, EL9, (CE8_R - T1_8_R - d12_tw) + 1u, (CE8_L - T1_8_L) + 1u, (CE8_R - d12_tw) + 1u, CE8_L + 1u, rhs12};
  u32 n12 = extract_f12_bitslice_direct(eq12_not, t9, f12_vv, g_w1_cb_mode_recon ? 0u : 1u);
  if (n12 == 0u) return;
  g_surv_f12.AL8 = oc->AL8; g_surv_f12.AR8 = oc->AR8; g_surv_f12.AL7 = oc->AL7; g_surv_f12.AR7 = oc->AR7;
  g_surv_f12.AL6 = pb->AL6; g_surv_f12.AR6 = pb->AR6;
  g_surv_f12.EL11 = oc->EL11; g_surv_f12.ER11 = oc->ER11; g_surv_f12.EL10 = pb->EL10; g_surv_f12.ER10 = pb->ER10;
  g_surv_f12.T1_12_L = oc->T12L; g_surv_f12.T1_12_R = oc->T12R; g_surv_f12.T1_11_L = oc->T11L; g_surv_f12.T1_11_R = oc->T11R;
  g_surv_f12.T1_10_L = oc->h_T10L; g_surv_f12.T1_10_R = oc->h_T10R; g_surv_f12.T1_9_L = pb->T9L; g_surv_f12.T1_9_R = pb->T9R;
  g_surv_f12.T1_8_Lb = oc->h_T1_8_L; g_surv_f12.T1_8_Rb = oc->h_T1_8_R;
  g_surv_f12.CE8_Lb = oc->h_CE8_L; g_surv_f12.CE8_Rb = oc->h_CE8_R;
  g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
  g_surv_f12.win_lo = g_w1_cb_win_lo; g_surv_f12.w13 = w13; g_surv_f12.d12 = d12_tw; g_surv_f12.p5 = p5; g_surv_f12.t9 = t9; g_surv_f12.did = did; g_surv_f12.m4 = m4;
  for (u32 i12 = 0u; i12 < n12 && i12 < P1_CAP_I12 && g_win_f12 < P1_CAP_F12_BW && (!g_w1_cb_mode_recon || g_p2s_f12_hi < P2_SUP_RECON_F12_HI); i12++) {
    g_surv_f12.w12 = rd_r11_10(128u + i12); g_surv_f12.i12 = i12; g_win_f12++;
    if (g_w1_cb_mode_recon) SUP_HL_INC(g_p2s_f12_lo, g_p2s_f12_hi);
    if (close_f12_inner(g_w1_cb_mode_recon, g_w1_cb_A0, g_w1_cb_B0)) return;
  }
}
typedef struct {
    u32 EL11, ER11, AL7, AR7, h_EL10, h_ER10, h_T10L, h_T10R, brhs;
} w1_oc_w15_base_t;
ALWAYS_INLINE void w1_oc_w15_save(const w1_oc_t *oc, w1_oc_w15_base_t *b) {
    b->EL11 = oc->EL11; b->ER11 = oc->ER11; b->AL7 = oc->AL7; b->AR7 = oc->AR7;
    b->h_EL10 = oc->h_EL10; b->h_ER10 = oc->h_ER10;
    b->h_T10L = oc->h_T10L; b->h_T10R = oc->h_T10R; b->brhs = oc->brhs;
}
ALWAYS_INLINE void w1_oc_delta_w15(w1_oc_t *oc, const w1_oc_w15_base_t *b, const u32 u[6], u32 w15_diff) {
    u32 EL11 = b->EL11 - w15_diff, ER11 = b->ER11 - w15_diff;
    u32 AL7 = b->AL7 - w15_diff, AR7 = b->AR7 - w15_diff;
    u32 EL13 = u[4] + W1_CORE_DE18, ER13 = u[4];
    u32 AL8 = oc->AL8, AR8 = oc->AR8;
    u32 AL9 = oc->h_T9L + w1_S0(AL8), AR9 = oc->h_T9R + w1_S0(AR8);
    u32 AL10 = b->h_T10L + w1_S0(AL9) + w1_MAJ(AL9, AL8, b->AL7);
    u32 AR10 = b->h_T10R + w1_S0(AR9) + w1_MAJ(AR9, AR8, b->AR7);
    oc->EL11 = EL11; oc->ER11 = ER11; oc->AL7 = AL7; oc->AR7 = AR7;
    oc->h_EL10 = b->h_EL10 + (w1_CH(EL13, oc->EL12, b->EL11) - w1_CH(EL13, oc->EL12, EL11));
    oc->h_ER10 = b->h_ER10 + (w1_CH(ER13, oc->ER12, b->ER11) - w1_CH(ER13, oc->ER12, ER11));
    oc->h_T10L = AL10 - (w1_S0(AL9) + w1_MAJ(AL9, AL8, AL7));
    oc->h_T10R = AR10 - (w1_S0(AR9) + w1_MAJ(AR9, AR8, AR7));
    oc->brhs = 0u - oc->T12R + w1_S1(ER11) + oc->T12L - w1_S1(EL11) + AR8 - w1_S0(AR7) - AL8 + w1_S0(AL7);
    oc->e1e = ~ER11; oc->e2e = ~EL11;
    oc->al87_m = AL8 & AL7; oc->al87_x = AL8 ^ AL7;
    oc->ar87_m = AR8 & AR7; oc->ar87_x = AR8 ^ AR7;
    oc->el1211_m = oc->EL12 & EL11; oc->er1211_m = oc->ER12 & ER11;
    oc->h_T1_8_L = AL8 - w1_S0(AL7); oc->h_T1_8_R = AR8 - w1_S0(AR7);
    oc->h_CE8_L = oc->T12L - w1_S1(EL11) - W1_K40_12;
    oc->h_CE8_R = oc->T12R - w1_S1(ER11) - W1_K40_12;
}
static inline u32 phase1_run_window(u64 win_lo, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  g_win_f13 = 0ULL; g_win_eq12_hi = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
      g_w1_lo_l12 = 1u; g_w1_lo_hi = 0u;
      g_w1_b17_l12 = 1u; g_w1_b17_hi = 0u;
      g_w1_b18_l12 = 1u; g_w1_b18_hi = 0u; g_w1_b20_l12 = 1u; g_w1_b20_hi = 0u;
      g_w1_b22_l12 = 1u; g_w1_b22_hi = 0u; g_w1_b24_l12 = 1u; g_w1_b24_hi = 0u;
      g_w1_b28_l12 = 1u; g_w1_b28_hi = 0u; g_w1_b30_l12 = 1u; g_w1_b30_hi = 0u;
      g_w1_b11_ok = 1u; g_w1_b13_ok = 1u; g_w1_lo_ok = 1u; g_w1_b17_ok = 1u; g_w1_b18_ok = 1u;
      g_w1_b20_ok = 1u; g_w1_b22_ok = 1u; g_w1_b24_ok = 1u; g_w1_b28_ok = 1u; g_w1_b30_ok = 1u;
      for (u32 pair = 0u; pair < P1_BLK_PAIRS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; pair++) {
        u32 c0 = (pair << 8u) | (sub << 4u) | blk | (((u32)win_lo & 0x1FFu) << 23u);
        u32 c1 = (u32)(win_lo >> 9u), c2 = (u32)(win_lo >> 41u), c3 = 0u;
        blk16_t cb = chacha20_ctr_block(c0, c1, c2, c3);
        for (u32 half = 0u; half < 2u && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; half++) {
    krey32_t ks = krey32_init_val(
      half ? cb.w[8] : cb.w[0], half ? cb.w[9] : cb.w[1],
      half ? cb.w[10] : cb.w[2], half ? cb.w[11] : cb.w[3],
      half ? cb.w[12] : cb.w[4], half ? cb.w[13] : cb.w[5],
      half ? cb.w[14] : cb.w[6], half ? cb.w[15] : cb.w[7]);
          for (u32 idx = 0u; idx < P1_KREY_OUTERS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; idx++) {
            u32 z0 = krey32_step(&ks), z1 = krey32_step(&ks), z2 = krey32_step(&ks), z3 = krey32_step(&ks);
            u32 u[6]; unpack_outer_b5k20(z0, z1, z2, z3, u);
            w1_oc_t oc; w1_build_oc(&oc, u);
            w1_oc_w15_base_t ocb; w1_oc_w15_save(&oc, &ocb);
            for (u32 ci = 0u; ci < P1_W15_CUBE_K && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; ci++) {
              u32 dw15_c = ((ci&1u)?0x10u:0u)|((ci&2u)?0x40u:0u)|((ci&4u)?0x80u:0u)|((ci&8u)?0x100u:0u)|((ci&16u)?0x200u:0u)|((ci&32u)?0x400u:0u);
              u32 w15_cur = W1_K86_W15 ^ dw15_c;
              g_pre_w15_l = w15_cur; g_pre_kw15l = SHA256_K40_15 + w15_cur; g_pre_kw15r = g_pre_kw15l + K86_DW15;
              if (ci != 0u) w1_oc_delta_w15(&oc, &ocb, u, w15_cur - W1_K86_W15);
              g_w1_cb_win_lo = win_lo; g_w1_cb_mode_recon = mode_recon; g_w1_cb_A0 = A0_tgt; g_w1_cb_B0 = B0_tgt;
              w1_dfs_ctx_t ctx; ctx.oc=0; ctx.pb=0; ctx.pb18_ok=0; ctx.p=0u; ctx.m4=0u; ctx.p0=0; ctx.np0=0; ctx.p1=0; ctx.f13_cnt=0ULL; ctx.eq12_cnt=0ULL; ctx.ud_unused=0;
              w1_run_outer_128x512(&oc, &ctx);
            }
            g_pre_w15_l = K86_W15_L; g_pre_kw15l = SHA256_K40_15 + K86_W15_L; g_pre_kw15r = g_pre_kw15l + K86_DW15;
          }
        }
      }
    }
  }
  return g_w1_stop ? (mode_recon ? g_r40_found : 1u) : 0u;
}
static inline void ce_core_asc(u32 ia, u32 ib) {
  if (ib >= R40_MAX_CORES) return;
  u32 ka = ((u32)g_scr.p1_a38_hi[ia] << 16u) | (u32)g_ef_lo[ia];
  u32 kb = ((u32)g_scr.p1_a38_hi[ib] << 16u) | (u32)g_ef_lo[ib];
  if (ka > kb) {
    u16 hia = g_scr.p1_a38_hi[ia], hib = g_scr.p1_a38_hi[ib];
    u16 loa = g_ef_lo[ia], lob = g_ef_lo[ib];
    u32 a39a = g_pay_a39[ia], a39b = g_pay_a39[ib];
    u64 wla = rd_core_wlo(ia), wlb = rd_core_wlo(ib);
    g_scr.p1_a38_hi[ia] = hib; g_scr.p1_a38_hi[ib] = hia;
    g_ef_lo[ia] = lob; g_ef_lo[ib] = loa;
    g_pay_a39[ia] = a39b; g_pay_a39[ib] = a39a;
    wr_core_wlo(ia, wlb); wr_core_wlo(ib, wla);
  }
}
static inline void phase1_sort_and_pack_ef(void) {
  if (g_ncores == 0u) return;
  u16 h0 = g_scr.p1_a38_hi[0], l0 = g_ef_lo[0]; u32 a0 = g_pay_a39[0]; u64 w0 = rd_core_wlo(0u);
  for (u32 m = g_ncores; m < R40_MAX_CORES; m++) {
    g_scr.p1_a38_hi[m] = h0; g_ef_lo[m] = l0; g_pay_a39[m] = a0; wr_core_wlo(m, w0);
  }
  for (u32 p = 1u; p < R40_SORT_PAD; p <<= 1u) {
    u32 blk = p << 1u;
    for (u32 g = 0u; g < R40_SORT_PAD; g += blk) { for (u32 t = 0u; t < p; t++) ce_core_asc(g + t, g + t + p); }
    for (u32 k = p >> 1u; k > 0u; k >>= 1u) {
      u32 lim = blk - k, step = k << 1u;
      for (u32 g = 0u; g < R40_SORT_PAD; g += blk) { for (u32 s = k; s < lim; s += step) { for (u32 t = 0u; t < k; t++) ce_core_asc(g + s + t, g + s + t + k); } }
    }
  }
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
    u32 base_i = ch * R40_CHUNK_CORES;
    u32 prev_hi = (u32)g_scr.p1_a38_hi[base_i];
    g_ef_base[ch] = (u16)prev_hi;
    for (u32 j = 0u; j < R40_D4_BYTES; j++) g_ef_hi_d4[ch][j] = 0u;
    for (u32 j = 0u; j < R40_D4_ESC; j++) g_ef_esc[ch][j] = 0u;
    u32 n_esc = 0u;
    for (u32 ci = 0u; ci < R40_CHUNK_CORES; ci++) {
      u32 cur_hi = (u32)g_scr.p1_a38_hi[base_i + ci];
      u32 d = cur_hi - prev_hi;
      prev_hi = cur_hi;
      u32 nib = d;
      if (d >= 15u) {
        nib = 15u;
        if (n_esc < R40_D4_ESC) {
          g_ef_esc[ch][n_esc] = (u8)((d <= 255u) ? d : 255u);
          if (d > 255u) g_ef_hi_ovf++;
          n_esc++;
        } else {
          g_ef_hi_ovf++;
        }
      }
      u32 byte_i = ci >> 1u;
      if ((ci & 1u) == 0u) g_ef_hi_d4[ch][byte_i] = (u8)(g_ef_hi_d4[ch][byte_i] | (u8)nib);
      else g_ef_hi_d4[ch][byte_i] = (u8)(g_ef_hi_d4[ch][byte_i] | (u8)(nib << 4u));
    }
  }
}
static inline u32 phase1_collect_routeB_cores(void) {
  const u64 lim_lo = P1_G_WIN_LO; u64 lo = 0ULL;
  while (lo < lim_lo) {
    if ((lo & 0xFFFFFFFFFFFULL) == 0ULL) {
      g_sup_eq12_lo = 0ULL; g_sup_eq12_hi = 0ULL; g_sup_ext11 = 0ULL; g_sup_bw_eq10 = 0ULL;
      g_sup_eq10 = 0ULL; g_sup_s3_calls = 0ULL; g_sup_cheq2 = 0ULL; g_sup_r5 = 0ULL;
    }
    (void)phase1_run_window(lo, 0u, 0u, 0u); lo++;
  }
  phase1_sort_and_pack_ef();
  return (g_ncores > 0u) ? 1u : 0u;
}
typedef struct { blk16_t b0; u32 a15,b15,c15,e15,f15,g15; u32 a16_base,e16_base,c26,c27,c28,c29,w14; u32 c_r16,c_r17,c_r18; } sw_hoist_t;
#define R40_V10_C27Z 0u
#define R40_V10_W14_FIXED 1u
#define R40_V10_MODE 3u
#define R40_V10_PACK_ORIG 0u
#define R40_V10_PACK_T8 0u
#define R40_V10_PACK_T16 1u
#define R40_V10_DRAW_K_ARR g_scr.p2.draw_k
#define R40_V10_DRAW_T16_ARR g_scr.p2.draw_t16
#ifndef R40_K86_P2_V10_C_INC
#define R40_K86_P2_V10_C_INC
#ifndef R40_V10_C27Z
#define R40_V10_C27Z 0u
#endif
#ifndef R40_V10_W14_FIXED
#define R40_V10_W14_FIXED 1u
#endif
#ifndef R40_V10_MODE
#define R40_V10_MODE 3u
#endif
#ifndef R40_V10_PACK_ORIG
#define R40_V10_PACK_ORIG 1u
#endif
#ifndef R40_V10_PACK_T8
#define R40_V10_PACK_T8 0u
#endif
#ifndef R40_V10_DRAW_K_ARR
#define R40_V10_DRAW_K_ARR g_draw_k
#endif
#ifndef R40_V10_DRAW_T8_ARR
#define R40_V10_DRAW_T8_ARR g_draw_t8
#endif
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef R40_V10_S0
#define R40_V10_ROTR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define R40_V10_S0(x) (R40_V10_ROTR((x),2u)^R40_V10_ROTR((x),13u)^R40_V10_ROTR((x),22u))
#define R40_V10_S1(x) (R40_V10_ROTR((x),6u)^R40_V10_ROTR((x),11u)^R40_V10_ROTR((x),25u))
#define R40_V10_s0(x) (R40_V10_ROTR((x),7u)^R40_V10_ROTR((x),18u)^((x)>>3u))
#define R40_V10_s1(x) (R40_V10_ROTR((x),17u)^R40_V10_ROTR((x),19u)^((x)>>10u))
#define R40_V10_CH(e,f,g) ((g)^((e)&((f)^(g))))
#define R40_V10_MAJ(a,b,c) (((a)&(b))^((a)&(c))^((b)&(c)))
#endif
#define R40_V10_FREE_BITS ((96u - (R40_V10_C27Z)) + (R40_V10_W14_FIXED ? 0u : 31u) + 32u)
#define R40_V10_M6_W17 0x003f7f80u
#define R40_V10_M3_W17 0x00387c00u
#define R40_V10_M6_W19 0xfff00fc0u
#define R40_V10_M3_W19 0x3b800e00u
#define R40_V10_M6_W21 0x07cfffffu
#define R40_V10_M3_W21 0x07cefff3u
#define R40_V10_M6_W23 0xffcff000u
#define R40_V10_M3_W23 0xfe0e5000u
#define R40_V10_M6_W24 0x007eff00u
#define R40_V10_M3_W24 0x0070f800u
#define R40_V10_M6_S1W24 0xffe01f80u
#define R40_V10_M3_S1W24 0x77001c00u
#define R40_V10_M6_S0W15 0x1ff83f00u
#define R40_V10_M3_S0W15 0x1dc03800u
typedef struct {
  u32 w17, w19, w21, w23, w25, s1w24, s1w25, s0w15, s0w17, s0w19, s0w21, s0w23;
} r40_v10_lin12_t;
typedef struct {
  u32 a15, b15, c15, e15, f15, g15;
  u32 a16_b0, e16_b0, c26, c27, c28, c29, w14;
  u32 c_r16, c_r17, c_r18, ef15_x, ab15_x;
  r40_v10_lin12_t lin_batch;
} r40_v10_batch_hoist_t;
typedef struct {
  u32 e16_top, a16_top, S1, S0, e17, a17;
} r40_v10_r16_st_t;
typedef struct {
  u32 w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
  u32 c_r17_h, c_r18_h, c_r19_h, c_r22_h;
  u32 c26_h, c27, c28_h, c29_h, c30_h, c31_h, c38_h, w14;
  r40_v10_lin12_t lin0;
} r40_v10_sub_hoist_t;
ALWAYS_INLINE u32 r40_v10_s0_inv(u32 y){
  static const u32 C[32] = {
    0x185744e9u, 0x30ae89d2u, 0x615d13a4u, 0xdaed63a1u, 0x9cd03a8eu, 0x08fdcc39u, 0x11fb9872u, 0x23f730e4u,
    0x5fb92521u, 0xbf724a42u, 0x57ee6948u, 0xafdcd290u, 0x76b358ecu, 0xf531f531u, 0xc36917aeu, 0xb78f9679u,
    0x4615d13eu, 0x947ce695u, 0x19a4740fu, 0x2b1facf7u, 0x4e681d07u, 0x84877ee7u, 0x385344ebu, 0x70a689d6u,
    0xf91a5745u, 0xc36917afu, 0xb78f967bu, 0x4615d13au, 0x8c2ba274u, 0x290afdcdu, 0x4a42bf73u, 0x94857ee6u
  };
  u32 x = 0u;
  for (u32 j = 0u; j < 32u; j++) { if ((y >> j) & 1u) x ^= C[j]; }
  return x;
}
ALWAYS_INLINE blk16_t r40_v10_init_b0(u32 c0, u32 c1_hi, u32 c2, u32 c3_lo){
  blk16_t b0;
  u32 w11 = c0;
  u32 w12 = (R40_V10_C27Z == 0u) ? r40_v10_s0_inv(c1_hi - w11) : r40_v10_s0_inv((c1_hi << R40_V10_C27Z) - w11);
  u32 w14 = R40_V10_W14_FIXED ? 0x80000000u : (0x80000000u | (c3_lo & 0x7FFFFFFFu));
  b0.w[7] = 0u; b0.w[8] = 0u; b0.w[9] = 0u; b0.w[10] = 0u;
  b0.w[11] = w11; b0.w[12] = w12; b0.w[13] = c2; b0.w[14] = w14; b0.w[15] = 0u;
  b0.w[6] = 0u;
  b0.w[5] = 0u - b0.w[14];
  b0.w[4] = 0u - b0.w[13] - R40_V10_s0(b0.w[5]);
  b0.w[3] = 0u - b0.w[12] - R40_V10_s0(b0.w[4]);
  b0.w[2] = 0u - b0.w[11] - R40_V10_s0(b0.w[3]);
  b0.w[1] = 0u - R40_V10_s0(b0.w[2]);
  b0.w[0] = 0u - R40_V10_s1(b0.w[14]) - R40_V10_s0(b0.w[1]);
  return b0;
}
ALWAYS_INLINE void r40_v10_lin_bl8(u32 w15_0, r40_v10_lin12_t *o){
  u32 w17=R40_V10_s1(w15_0), w19=R40_V10_s1(w17), w21=R40_V10_s1(w19), w23=R40_V10_s1(w21), w24=w17<<1u, w25=R40_V10_s1(w23);
  o->w17^=w17; o->w19^=w19; o->w21^=w21; o->w23^=w23; o->w25^=w25;
  o->s1w24^=R40_V10_s1(w24); o->s1w25^=R40_V10_s1(w25);
  o->s0w15^=R40_V10_s0(w15_0); o->s0w17^=R40_V10_s0(w17); o->s0w19^=R40_V10_s0(w19); o->s0w21^=R40_V10_s0(w21); o->s0w23^=R40_V10_s0(w23);
}
ALWAYS_INLINE void r40_v10_lin_qlo3(u32 q26, r40_v10_lin12_t *o){
  u32 m0 = 0u - ((q26 >> 26u) & 1u);
  u32 m1 = 0u - ((q26 >> 27u) & 1u);
  u32 m2 = 0u - ((q26 >> 28u) & 1u);
  u32 m01 = m0 ^ m1, m02 = m0 ^ m2, m12 = m1 ^ m2, m012 = m01 ^ m2;
  o->w17 ^= (m0 & 0x00010080u) ^ (m1 & 0x00020500u) ^ (m2 & 0x00040800u) ^ (m02 & 0x00000200u);
  o->w19 ^= (m0 & 0x21100040u) ^ (m1 & 0x42200080u) ^ (m2 & 0x04400100u) ^ (m02 & 0x80000000u);
  o->w21 ^= (m0 & 0x00000002u) ^ (m1 & 0x0040a154u) ^ (m2 & 0x00814200u) ^ (m02 & 0x000000a8u);
  o->w23 ^= (m0 & 0x00404000u) ^ (m1 & 0x44809000u) ^ (m2 & 0x89012000u);
  o->w25 ^= (m1 & 0x42110a04u) ^ (m01 & 0x08000010u) ^ (m2 & 0x84220500u) ^ (m02 & 0x20001008u) ^ (m12 & 0x100000c0u) ^ (m012 & 0x00000020u);
  o->s1w24 ^= (m0 & 0x42200080u) ^ (m1 & 0x84400100u) ^ (m2 & 0x08800200u);
  o->s1w25 ^= (m0 & 0x02011104u) ^ (m1 & 0xa4022208u) ^ (m01 & 0x00100000u) ^ (m2 & 0x40444410u) ^ (m02 & 0x08000000u) ^ (m12 & 0x00200000u);
  o->s0w15 ^= (m0 & 0x00880100u) ^ (m1 & 0x01100200u) ^ (m2 & 0x02200400u);
  o->s0w17 ^= (m0 & 0x40202200u) ^ (m1 & 0x814044aau) ^ (m2 & 0x02008900u) ^ (m02 & 0x00800055u);
  o->s0w19 ^= (m0 & 0x84100844u) ^ (m1 & 0x08005081u) ^ (m01 & 0x00200008u) ^ (m2 & 0x0000a122u) ^ (m02 & 0x11000000u) ^ (m12 & 0x00800010u) ^ (m012 & 0x00400000u);
  o->s0w21 ^= (m0 & 0x54000004u) ^ (m1 & 0x80441508u) ^ (m01 & 0x00008000u) ^ (m2 & 0x00802a80u) ^ (m02 & 0x00220000u) ^ (m12 & 0x00110060u) ^ (m012 & 0x00080010u);
  o->s0w23 ^= (m0 & 0x00008890u) ^ (m1 & 0x24010200u) ^ (m01 & 0x00080000u) ^ (m2 & 0x40220400u) ^ (m02 & 0x10000000u) ^ (m12 & 0x08100000u);
}
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
ALWAYS_INLINE void r40_v10_flip_q4(r40_v10_lin12_t *o){
  o->w17 ^= 0x00102800u;
  o->w19 ^= 0x11000400u;
  o->w21 ^= 0x02844aa1u;
  o->w23 ^= 0xac040000u;
  o->w25 ^= 0x802b4282u;
  o->s1w24 ^= 0x22000800u;
  o->s1w25 ^= 0xc9311ac0u;
  o->s0w15 ^= 0x08801000u;
  o->s0w17 ^= 0x0a022554u;
  o->s0w19 ^= 0x030204c8u;
  o->s0w21 ^= 0x50fdc160u;
  o->s0w23 ^= 0x14d8a301u;
}
ALWAYS_INLINE void r40_v10_flip_q3(r40_v10_lin12_t *o){
  o->w17 ^= 0x00081400u;
  o->w19 ^= 0x08800200u;
  o->w21 ^= 0x01422550u;
  o->w23 ^= 0x56025000u;
  o->w25 ^= 0x6215a155u;
  o->s1w24 ^= 0x11000400u;
  o->s1w25 ^= 0x64989820u;
  o->s0w15 ^= 0x04400800u;
  o->s0w17 ^= 0x050112aau;
  o->s0w19 ^= 0x01810264u;
  o->s0w21 ^= 0x297ec0b0u;
  o->s0w23 ^= 0x9e6c5b20u;
}
ALWAYS_INLINE r40_v10_batch_hoist_t r40_v10_hoist_batch(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh;
  bh.a15 = sw.a15; bh.b15 = sw.b15; bh.c15 = sw.c15;
  bh.e15 = sw.e15; bh.f15 = sw.f15; bh.g15 = sw.g15;
  bh.a16_b0 = sw.a16_base + batch_off; bh.e16_b0 = sw.e16_base + batch_off;
  bh.c26 = sw.c26; bh.c27 = sw.c27; bh.c28 = sw.c28; bh.c29 = sw.c29 + batch_off;
  bh.w14 = sw.w14;
  bh.c_r16 = sw.c_r16; bh.c_r17 = sw.c_r17; bh.c_r18 = sw.c_r18;
  bh.ef15_x = sw.e15 ^ sw.f15; bh.ab15_x = sw.a15 ^ sw.b15;
  u32 w17 = R40_V10_s1(batch_off), w19 = R40_V10_s1(w17), w21 = R40_V10_s1(w19);
  u32 w23 = R40_V10_s1(w21), w24 = w17 << 1u, w25 = R40_V10_s1(w23);
  bh.lin_batch.w17 = w17; bh.lin_batch.w19 = w19; bh.lin_batch.w21 = w21;
  bh.lin_batch.w23 = w23; bh.lin_batch.w25 = w25;
  bh.lin_batch.s1w24 = R40_V10_s1(w24); bh.lin_batch.s1w25 = R40_V10_s1(w25);
  bh.lin_batch.s0w15 = R40_V10_s0(batch_off); bh.lin_batch.s0w17 = R40_V10_s0(w17);
  bh.lin_batch.s0w19 = R40_V10_s0(w19); bh.lin_batch.s0w21 = R40_V10_s0(w21);
  bh.lin_batch.s0w23 = R40_V10_s0(w23);
  return bh;
}
ALWAYS_INLINE void r40_v10_sflip_gap(u32 base, u32 *out, u32 *p, u32 s, u32 lo, u32 hi){
  u32 pv = *p, ov = *out;
  for (u32 i = lo; i < hi; i++){
    u32 bi = (base >> i) & 1u;
    ov |= (bi ^ pv) << i;
    pv = pv & (bi ^ s);
  }
  *out = ov; *p = pv;
}
ALWAYS_INLINE void r40_v10_sflip_hit(u32 base, u32 *out, u32 *p, u32 *s, u32 s2, u32 i){
  u32 bi = (base >> i) & 1u, pv = *p, sv = *s;
  if (pv == 0u){ *out |= (bi ^ 1u) << i; *p = bi ^ s2; *s = s2; }
  else {
    u32 bp = bi ^ pv, bs2 = bi ^ s2, eq = (sv ^ s2) ^ 1u;
    *out |= (bp ^ 1u) << i; *p = bs2 ^ (pv & (eq ^ bs2)); *s = s2;
  }
}
ALWAYS_INLINE void r40_v10_r16_k5(const r40_v10_r16_st_t *st, u32 ef15_x31, u32 ab15_x31, u32 *e17_o, u32 *a17_o){
  u32 s1_6 = (st->S1 >> 6u) & 1u, s1_20 = (st->S1 >> 20u) & 1u, s1_25 = (st->S1 >> 25u) & 1u;
  u32 s0_9 = (st->S0 >> 9u) & 1u, s0_18 = (st->S0 >> 18u) & 1u, s0_29 = (st->S0 >> 29u) & 1u;
  u32 eb = st->e17, eo = eb & 0x3Fu, p, s;
  { u32 b6 = (eb >> 6u) & 1u; eo |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
  r40_v10_sflip_gap(eb, &eo, &p, s, 7u, 20u);
  r40_v10_sflip_hit(eb, &eo, &p, &s, s1_20, 20u);
  r40_v10_sflip_gap(eb, &eo, &p, s, 21u, 25u);
  r40_v10_sflip_hit(eb, &eo, &p, &s, s1_25, 25u);
  r40_v10_sflip_gap(eb, &eo, &p, s, 26u, 31u);
  eo |= (((eb >> 31u) & 1u) ^ p ^ ef15_x31) << 31u;
  u32 ab = st->a17, ao = ab & 0x3Fu;
  { u32 b6 = (ab >> 6u) & 1u; ao |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
  r40_v10_sflip_gap(ab, &ao, &p, s, 7u, 9u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_9, 9u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 10u, 18u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_18, 18u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 19u, 20u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s1_20, 20u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 21u, 25u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s1_25, 25u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 26u, 29u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_29, 29u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 30u, 31u);
  ao |= (((ab >> 31u) & 1u) ^ p ^ ef15_x31 ^ ab15_x31) << 31u;
  *e17_o = eo; *a17_o = ao;
}
static inline r40_v10_r16_st_t r40_v10_r16_step(const r40_v10_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x){
  r40_v10_r16_st_t n;
  u32 b = 26u + k, bit_add = 1u << b, m_top = 0u - bit_add;
  u32 d1 = bit_add, d0 = bit_add, c1 = p->e16_top & bit_add, c0 = p->a16_top & bit_add;
  c1 <<= 1u; d1 |= c1; c1 &= p->e16_top; c0 <<= 1u; d0 |= c0; c0 &= p->a16_top;
  c1 <<= 1u; d1 |= c1; c1 &= p->e16_top; c0 <<= 1u; d0 |= c0; c0 &= p->a16_top;
  c1 <<= 1u; d1 |= c1; c1 &= p->e16_top; c0 <<= 1u; d0 |= c0; c0 &= p->a16_top;
  c1 <<= 1u; d1 |= c1; c1 &= p->e16_top; c0 <<= 1u; d0 |= c0; c0 &= p->a16_top;
  c1 <<= 1u; d1 |= c1; c0 <<= 1u; d0 |= c0;
  u32 ne = p->e16_top ^ d1, na = p->a16_top ^ d0;
  u32 dS1 = R40_V10_S1(d1), dS0 = R40_V10_S0(d0);
  u32 dx1 = (dS1 & ~p->S1) - (dS1 & p->S1);
  u32 dx0 = (dS0 & ~p->S0) - (dS0 & p->S0);
  u32 dCH = ((f15 ^ (ne & ef15_x)) - (f15 ^ (p->e16_top & ef15_x))) & m_top;
  u32 dMJ = ((a15 ^ ((na ^ a15) & ab15_x)) - (a15 ^ ((p->a16_top ^ a15) & ab15_x))) & m_top;
  u32 dt1 = dx1 + dCH;
  n.e16_top = ne; n.a16_top = na; n.S1 = p->S1 ^ dS1; n.S0 = p->S0 ^ dS0;
  n.e17 = p->e17 + dt1;
  n.a17 = p->a17 + dt1 + dx0 + dMJ;
  return n;
}
static inline r40_v10_sub_hoist_t r40_v10_hoist_sub3(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18, const r40_v10_lin12_t *lin_bl, u32 qlo26){
  r40_v10_sub_hoist_t h;
  h.w15_0 = batch_off | bl18 | qlo26;
  h.a16_0 = bh->a16_b0 + bl18 + qlo26; h.e16_0 = bh->e16_b0 + bl18 + qlo26;
  h.xab16_lo = (h.a16_0 ^ bh->a15) & 0x1FFFFFFFu;
  h.xef16_lo = (h.e16_0 ^ bh->e15) & 0x1FFFFFFFu;
  r40_v10_lin12_t l0 = *lin_bl;
  r40_v10_lin_qlo3(qlo26, &l0);
  h.lin0 = l0;
  h.c_r17_h = bh->c_r17 + (l0.w17 & ~R40_V10_M3_W17);
  h.c_r18_h = bh->c_r18;
  h.c_r19_h = h.e16_0 + 0x240ca1ccu + (l0.w19 & ~R40_V10_M3_W19);
  h.c_r22_h = 0x5cb0a9dcu + h.w15_0;
  h.c26_h = bh->c26 + l0.s1w24 + l0.w19;
  h.c27 = (R40_V10_C27Z == 0u) ? bh->c27 : (bh->c27 & (0u - (1u << R40_V10_C27Z)));
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M3_W21);
  h.c29_h = bh->c29 + bl18 + qlo26;
  h.c30_h = (R40_V10_W14_FIXED ? 0x80000000u : bh->w14) + (l0.w23 & ~R40_V10_M3_W23) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M3_W24);
  h.c38_h = 0x81c2c92eu + h.w15_0;
  h.w14 = bh->w14;
  return h;
}
#define R40_V10_RND(w_expr, kval) do { \
  u32 _t1 = (h + (kval)) + (w_expr) + R40_V10_S1(e) + R40_V10_CH(e,f,g); \
  u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b); \
  xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while(0)
static inline void r40_v12_sflip_w26_29(u32 *w26p, const r40_v10_lin12_t *lq){
  u32 wb = *w26p, s1v = lq->s1w24, w19v = lq->w19, wo = wb & 0x1ffu, p, s;
  { u32 b0 = (wb >> 9u) & 1u, s2 = ((w19v >> 9u) & 1u) ^ 1u; wo |= (b0 ^ 1u) << 9u; p = b0 ^ s2; s = s2; }
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 10u) & 1u) ^ 1u, 10u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 11u, 23u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((w19v >> 23u) & 1u) ^ 1u, 23u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 24u) & 1u) ^ 1u, 24u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 25u, 27u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((w19v >> 27u) & 1u) ^ 1u, 27u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 28u) & 1u) ^ 1u, 28u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 29u, 31u);
  wo |= (((wb >> 31u) & 1u) ^ p) << 31u;
  *w26p = wo;
}
static inline void r40_v12_sflip_w26_30(u32 *w26p, const r40_v10_lin12_t *lq){
  u32 wb = *w26p, s1v = lq->s1w24, w19v = lq->w19, wo = wb & 0x3ffu, p, s;
  { u32 b0 = (wb >> 10u) & 1u, s2 = ((w19v >> 10u) & 1u) ^ 1u; wo |= (b0 ^ 1u) << 10u; p = b0 ^ s2; s = s2; }
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 11u) & 1u) ^ 1u, 11u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 12u, 24u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((w19v >> 24u) & 1u) ^ 1u, 24u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 25u) & 1u) ^ 1u, 25u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 26u, 28u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((w19v >> 28u) & 1u) ^ 1u, 28u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 29u) & 1u) ^ 1u, 29u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 30u, 31u);
  wo |= (((wb >> 31u) & 1u) ^ p) << 31u;
  *w26p = wo;
}
static inline void r40_v12_sflip_w26_31(u32 *w26p, const r40_v10_lin12_t *lq){
  u32 wb = *w26p, s1v = lq->s1w24, w19v = lq->w19, wo = wb & 0x7ffu, p, s;
  { u32 b0 = (wb >> 11u) & 1u, s2 = ((w19v >> 11u) & 1u) ^ 1u; wo |= (b0 ^ 1u) << 11u; p = b0 ^ s2; s = s2; }
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 12u) & 1u) ^ 1u, 12u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 13u, 25u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((w19v >> 25u) & 1u) ^ 1u, 25u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 26u) & 1u) ^ 1u, 26u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 27u, 29u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((w19v >> 29u) & 1u) ^ 1u, 29u);
  r40_v10_sflip_hit(wb, &wo, &p, &s, ((s1v >> 30u) & 1u) ^ 1u, 30u);
  r40_v10_sflip_gap(wb, &wo, &p, s, 31u, 31u);
  wo |= (((wb >> 31u) & 1u) ^ p) << 31u;
  *w26p = wo;
}
static inline u32 r40_v10_eval_lane(const r40_v10_batch_hoist_t *bh, const r40_v10_sub_hoist_t *sh, const r40_v10_lin12_t *lq, u32 q_hi_shifted, u32 e17, u32 a17, u32 w26_in){
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
  u32 mw17 = R40_V10_M3_W17, mw19 = R40_V10_M3_W19, mw21 = R40_V10_M3_W21, mw24 = R40_V10_M3_W24, ms1w24 = R40_V10_M3_S1W24;
  u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
  u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
  u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
  { u32 _t1 = sh->c_r17_h + (w17 & mw17) + R40_V10_S1(e) + (g ^ (e & xef));
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r18_h + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r19_h + q_hi_shifted + (w19 & mw19) + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(0u, 0x2de92c6fu);
  R40_V10_RND(w21, 0x4a7484aau);
  { u32 _t1 = h + sh->c_r22_h + q_hi_shifted + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(w23, 0x76f988dau);
  R40_V10_RND(w24, 0x983e5152u);
  R40_V10_RND(w25, 0xa831c66du);
  u32 w26 = w26_in; (void)ms1w24;
  R40_V10_RND(w26, 0xb00327c8u);
  u32 w27 = lq->s1w25 + sh->c27;
  R40_V10_RND(w27, 0xbf597fc7u);
  u32 w28 = R40_V10_s1(w26) + sh->c28_h + (w21 & mw21);
  R40_V10_RND(w28, 0xc6e00bf3u);
  u32 w29 = R40_V10_s1(w27) + sh->c29_h + q_hi_shifted;
  R40_V10_RND(w29, 0xd5a79147u);
  u32 w30 = R40_V10_s1(w28) + sh->c30_h + (w23 & R40_V10_M3_W23) + (lq->s0w15 & R40_V10_M3_S0W15);
  R40_V10_RND(w30, 0x06ca6351u);
  u32 w31 = R40_V10_s1(w29) + sh->c31_h + ((w24 & mw24) | q_hi_shifted);
  R40_V10_RND(w31, 0x14292967u);
  u32 w32 = R40_V10_s1(w30) + w25 + lq->s0w17;
  R40_V10_RND(w32, 0x27b70a85u);
  u32 w33 = R40_V10_s1(w31) + w26 + w17;
  R40_V10_RND(w33, 0x2e1b2138u);
  u32 w34 = R40_V10_s1(w32) + w27 + lq->s0w19;
  R40_V10_RND(w34, 0x4d2c6dfcu);
  u32 w35 = R40_V10_s1(w33) + w28 + w19;
  R40_V10_RND(w35, 0x53380d13u);
  u32 w36 = R40_V10_s1(w34) + w29 + lq->s0w21;
  R40_V10_RND(w36, 0x650a7354u);
  u32 w37 = R40_V10_s1(w35) + w30 + w21 + lq->s0w15;
  R40_V10_RND(w37, 0x766a0abbu);
  return h + sh->c38_h + q_hi_shifted + R40_V10_s1(w36) + w31 + lq->s0w23 + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_S0(a) + (((a ^ b) & xab) ^ b);
}
#undef R40_V10_RND
#if R40_V10_PACK_ORIG
#define R40_V10_STORE_PAIR_ORIG(bil, bih, ll, lh, hi_l, hi_h, sh) do { \
  g_draw_orig_lo[(bil) >> 1u] = ((ll) & 0xFFFFu) | (((lh) & 0xFFFFu) << 16u); \
  (hi_l) |= (((ll) >> 16u) & 0xFu) << (sh); \
  (hi_h) |= (((lh) >> 16u) & 0xFu) << (sh); \
} while(0)
#endif
ALWAYS_INLINE void r40_v10_store_one(u32 bi, u32 a38){
  u32 k27 = a38 >> 5u;
  R40_V10_DRAW_K_ARR[bi] = k27;
#if R40_V10_PACK_T16
  R40_V10_DRAW_T16_ARR[bi] = (u16)(k27 & 0xFFFFu);
#endif
}
ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
  for (u32 bl = 0u; bl < 256u; bl++){
    u32 bl18 = bl << 18u, bi_base = bl << 6u;
    r40_v10_lin12_t lin_bl = bh.lin_batch;
    r40_v10_lin_bl8(bl18, &lin_bl);
    u32 e16_bl = bh.e16_b0 + bl18, a16_bl = bh.a16_b0 + bl18;
    r40_v10_r16_st_t st0;
    st0.e16_top = e16_bl; st0.a16_top = a16_bl;
    st0.S1 = R40_V10_S1(e16_bl); st0.S0 = R40_V10_S0(a16_bl);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(e16_bl, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(a16_bl, bh.a15, bh.b15);
#if R40_V10_PACK_ORIG
    u32 ha0=0u,ha1=0u,ha2=0u,ha3=0u,ha4=0u,ha5=0u,ha6=0u,ha7=0u;
#endif
    for (u32 b2 = 0u; b2 < 2u; b2++){
      r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st0, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 bl1 = 0u; bl1 < 2u; bl1++){
        r40_v10_r16_st_t st1 = bl1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
#if R40_V10_PACK_ORIG
        u32 lp0=0u,lp1=0u,lp2=0u,lp3=0u,lp4=0u,lp5=0u,lp6=0u,lp7=0u;
#endif
        for (u32 b0 = 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (bl1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          r40_v10_r16_st_t sqh_1 = r40_v10_r16_step(&sq0, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sqh_2 = r40_v10_r16_step(&sq0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sqh_3 = r40_v10_r16_step(&sqh_2, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_lin12_t lq = sh.lin0; u32 w26_g = sh.c26_h;
          for (u32 gi = 0u; gi < 8u; gi++){
            u32 qhi = gi ^ (gi >> 1u);
            if (gi == 1u || gi == 3u || gi == 5u || gi == 7u) { r40_v10_flip_q3(&lq); r40_v12_sflip_w26_29(&w26_g, &lq); }
            else if (gi == 2u || gi == 6u) { r40_v10_flip_q4(&lq); r40_v12_sflip_w26_30(&w26_g, &lq); }
            else if (gi == 4u) { r40_v10_flip_q5(&lq); r40_v12_sflip_w26_31(&w26_g, &lq); }
            const r40_v10_r16_st_t *sqhp = ((qhi & 3u) == 0u) ? &sq0 : (((qhi & 3u) == 1u) ? &sqh_1 : (((qhi & 3u) == 2u) ? &sqh_2 : &sqh_3));
            u32 e17g = sqhp->e17, a17g = sqhp->a17;
            if (qhi & 4u) r40_v10_r16_k5(sqhp, ef31, ab31, &e17g, &a17g);
            u32 a38 = r40_v10_eval_lane(&bh, &sh, &lq, qhi << 29u, e17g, a17g, w26_g);
            u32 bib = bi_base | qlo | (qhi << 3u);
            r40_v10_store_one(bib, a38);
#if R40_V10_PACK_ORIG
            u32 lo16 = a38 & 0xFFFFu, hi4 = (a38 >> 16u) & 0xFu, shb = qlo << 2u;
            if (!b0){ if (qhi==0u) lp0=lo16; else if (qhi==1u) lp1=lo16; else if (qhi==2u) lp2=lo16; else if (qhi==3u) lp3=lo16; else if (qhi==4u) lp4=lo16; else if (qhi==5u) lp5=lo16; else if (qhi==6u) lp6=lo16; else lp7=lo16; }
            else { u32 lp = (qhi==0u)?lp0:(qhi==1u)?lp1:(qhi==2u)?lp2:(qhi==3u)?lp3:(qhi==4u)?lp4:(qhi==5u)?lp5:(qhi==6u)?lp6:lp7; g_draw_orig_lo[bib >> 1u] = lp | (lo16 << 16u); }
            if (qhi==0u) ha0|=hi4<<shb; else if (qhi==1u) ha1|=hi4<<shb; else if (qhi==2u) ha2|=hi4<<shb; else if (qhi==3u) ha3|=hi4<<shb; else if (qhi==4u) ha4|=hi4<<shb; else if (qhi==5u) ha5|=hi4<<shb; else if (qhi==6u) ha6|=hi4<<shb; else ha7|=hi4<<shb;
#endif
          }
        }
      }
    }
#if R40_V10_PACK_ORIG
    g_draw_orig_hi[(bi_base|0u)>>3u]=ha0;  g_draw_orig_hi[(bi_base|8u)>>3u]=ha1;
    g_draw_orig_hi[(bi_base|16u)>>3u]=ha2; g_draw_orig_hi[(bi_base|24u)>>3u]=ha3;
    g_draw_orig_hi[(bi_base|32u)>>3u]=ha4; g_draw_orig_hi[(bi_base|40u)>>3u]=ha5;
    g_draw_orig_hi[(bi_base|48u)>>3u]=ha6; g_draw_orig_hi[(bi_base|56u)>>3u]=ha7;
#endif
  }
}
#endif 
static inline u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 bi) {
  blk16_t bb = sw.b0;
  bb.w[15] = batch_off | ((bi & 0x3FC0u) << 12u) | ((bi & 0x3Fu) << 26u);
  state8_t iv = {{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
  return compress40_reg(iv, bb).w[1] - SHA256_IV_1;
}
#define R40_CE_MRG_PHYS(v) ((v) - R40_MRG_VOFF)
#define R40_SD(a, b) do { u32 _i=(a),_j=(b),_x=g_scr.p2.draw_k[_i],_y=g_scr.p2.draw_k[_j],_d=_x^_y,_m=_d&(0u-(u32)((_x>>9u)>(_y>>9u))); g_scr.p2.draw_k[_i]=_x^_m; g_scr.p2.draw_k[_j]=_y^_m; } while(0)
#define R40_SM_M(a, b) do { u32 _i=R40_CE_MRG_PHYS(a),_j=R40_CE_MRG_PHYS(b),_x=g_scr.p2.mrg_k[_i],_y=g_scr.p2.mrg_k[_j],_d=_x^_y,_m=_d&(0u-(u32)(((_x&msk_drop)>>9u)>((_y&msk_drop)>>9u))); g_scr.p2.mrg_k[_i]=_x^_m; g_scr.p2.mrg_k[_j]=_y^_m; } while(0)
ALWAYS_INLINE u32 r40_ch_drop_at(u32 ch) {
  static const u8 D[48] = {4u,4u,3u,3u,4u,2u,2u,3u,3u,3u,1u,1u,1u,1u,3u,3u,2u,2u,2u,2u,3u,3u,0u,0u,0u,0u,3u,3u,2u,2u,2u,2u,3u,3u,1u,1u,1u,1u,3u,3u,3u,2u,2u,4u,3u,3u,4u,4u};
  return (u32)D[ch];
}
ALWAYS_INLINE u32 r40_mrg_prefix_mask(u32 ch) {
  u32 d = r40_ch_drop_at(ch);
  u32 lo_a = g_scr.p2.mrg_k[0] & 0x07FFFE00u, hi_a = g_scr.p2.mrg_k[R40_CHUNK_CORES - 1u] & 0x07FFFE00u;
  u32 lo_b = g_scr.p2.mrg_k[R40_CHUNK_CORES], hi_b = g_scr.p2.mrg_k[R40_MRG_ACTIVE - 1u];
  if ((lo_b | hi_b) & R40_KEY_SENT) return 0x0FFFFE00u;
  u32 lb = lo_b & 0x07FFFE00u, hb = hi_b & 0x07FFFE00u;
  u32 span = (lo_a ^ hi_a) | (lb ^ hb) | (lo_a ^ lb);
  u32 keep = (0x07FFFE00u >> d) & 0x07FFFE00u;
  return ((span & ~keep) == 0u) ? (0x08000000u | keep) : 0x0FFFFE00u;
}
#define R40_BLK8(OP, base, st) do { \
  OP((base)+0u,(base)+0u+(st)); OP((base)+1u,(base)+1u+(st)); \
  OP((base)+2u,(base)+2u+(st)); OP((base)+3u,(base)+3u+(st)); \
  OP((base)+4u,(base)+4u+(st)); OP((base)+5u,(base)+5u+(st)); \
  OP((base)+6u,(base)+6u+(st)); OP((base)+7u,(base)+7u+(st)); \
} while(0)
#define R40_BLK16(OP, base, st) do { R40_BLK8(OP,(base),(st)); R40_BLK8(OP,(base)+8u,(st)); } while(0)
#define R40_SORT16_GREEN(OP, g) do { \
  OP((g)+0u,(g)+1u);OP((g)+2u,(g)+3u);OP((g)+4u,(g)+5u);OP((g)+6u,(g)+7u); \
  OP((g)+8u,(g)+9u);OP((g)+10u,(g)+11u);OP((g)+12u,(g)+13u);OP((g)+14u,(g)+15u); \
  OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u);OP((g)+4u,(g)+6u);OP((g)+5u,(g)+7u); \
  OP((g)+8u,(g)+10u);OP((g)+9u,(g)+11u);OP((g)+12u,(g)+14u);OP((g)+13u,(g)+15u); \
  OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); \
  OP((g)+8u,(g)+12u);OP((g)+9u,(g)+13u);OP((g)+10u,(g)+14u);OP((g)+11u,(g)+15u); \
  OP((g)+0u,(g)+8u);OP((g)+1u,(g)+9u);OP((g)+2u,(g)+10u);OP((g)+3u,(g)+11u); \
  OP((g)+4u,(g)+12u);OP((g)+5u,(g)+13u);OP((g)+6u,(g)+14u);OP((g)+7u,(g)+15u); \
  OP((g)+5u,(g)+10u);OP((g)+6u,(g)+9u);OP((g)+3u,(g)+12u);OP((g)+13u,(g)+14u); \
  OP((g)+7u,(g)+11u);OP((g)+1u,(g)+2u);OP((g)+4u,(g)+8u);OP((g)+1u,(g)+4u); \
  OP((g)+7u,(g)+13u);OP((g)+2u,(g)+8u);OP((g)+11u,(g)+14u);OP((g)+2u,(g)+4u); \
  OP((g)+5u,(g)+6u);OP((g)+9u,(g)+10u);OP((g)+11u,(g)+13u);OP((g)+3u,(g)+8u); \
  OP((g)+7u,(g)+12u);OP((g)+6u,(g)+8u);OP((g)+10u,(g)+12u);OP((g)+3u,(g)+5u); \
  OP((g)+7u,(g)+9u);OP((g)+3u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+7u,(g)+8u); \
  OP((g)+9u,(g)+10u);OP((g)+11u,(g)+12u);OP((g)+6u,(g)+7u);OP((g)+8u,(g)+9u); \
} while(0)
#define R40_K8_S(OP, g)  do { R40_BLK8(OP,(g),8u); } while(0)
#define R40_K4_S(OP, g)  do { OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); } while(0)
#define R40_K2_S(OP, g)  do { OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u); } while(0)
#define R40_K1_S(OP, g)  do { OP((g)+0u,(g)+1u); } while(0)
static __attribute__((noinline)) void r40_oddeven_sort_16384(void){
  for (u32 g = 0u; g < 16384u; g += 16u) R40_SORT16_GREEN(R40_SD, g);
  for (u32 p = 16u; p < 16384u; p <<= 1u){
    u32 blk = p << 1u;
    for (u32 g = 0u; g < 16384u; g += blk){
      for (u32 t = 0u; t < p; t += 16u) R40_BLK16(R40_SD, g + t, p);
    }
    for (u32 k = p >> 1u; k >= 16u; k >>= 1u){
      u32 lim = blk - k, step = k << 1u;
      for (u32 g = 0u; g < 16384u; g += blk){
        for (u32 s = k; s < lim; s += step){
          for (u32 t = 0u; t < k; t += 16u) R40_BLK16(R40_SD, g + s + t, k);
        }
      }
    }
    for (u32 g = 0u; g < 16384u; g += blk){
      for (u32 s = 8u; s + 16u <= blk; s += 16u) R40_K8_S(R40_SD, g + s);
      { u32 s = 4u; for (; s + 20u <= blk; s += 16u){ R40_K4_S(R40_SD, g+s); R40_K4_S(R40_SD, g+s+8u); } R40_K4_S(R40_SD, g+blk-12u); }
      { u32 s = 2u; for (; s + 18u <= blk; s += 16u){ R40_K2_S(R40_SD, g+s); R40_K2_S(R40_SD, g+s+4u); R40_K2_S(R40_SD, g+s+8u); R40_K2_S(R40_SD, g+s+12u); }
        R40_K2_S(R40_SD, g+blk-14u); R40_K2_S(R40_SD, g+blk-10u); R40_K2_S(R40_SD, g+blk-6u); }
      { u32 s = 1u; for (; s + 17u <= blk; s += 16u){
          R40_K1_S(R40_SD, g+s); R40_K1_S(R40_SD, g+s+2u); R40_K1_S(R40_SD, g+s+4u); R40_K1_S(R40_SD, g+s+6u);
          R40_K1_S(R40_SD, g+s+8u); R40_K1_S(R40_SD, g+s+10u); R40_K1_S(R40_SD, g+s+12u); R40_K1_S(R40_SD, g+s+14u);
        }
        R40_K1_S(R40_SD, g+blk-15u); R40_K1_S(R40_SD, g+blk-13u); R40_K1_S(R40_SD, g+blk-11u);
        R40_K1_S(R40_SD, g+blk-9u); R40_K1_S(R40_SD, g+blk-7u); R40_K1_S(R40_SD, g+blk-5u); R40_K1_S(R40_SD, g+blk-3u); }
    }
  }
}
#define R40_K8_M(OP, g)  do { R40_BLK8(OP,(g),8u); } while(0)
#define R40_K4_M(OP, g)  do { OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); } while(0)
#define R40_K2_M(OP, g)  do { OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u); } while(0)
ALWAYS_INLINE void r40_oddeven_merge_1186_512_kd0(u32 msk_drop){
  const u32 v_end = R40_MRG_P + R40_WIN_CHUNK_D;
  for (u32 k = 1024u; k >= 16u; k >>= 1u){
    u32 step = k << 1u, hi_lim = v_end - k, s0 = k;
    if (s0 + k <= R40_MRG_VOFF) s0 += ((R40_MRG_VOFF - s0 - k) / step + 1u) * step;
    for (u32 s = s0; s < hi_lim && s < 4096u - k; s += step){
      u32 vl = (s > R40_MRG_VOFF) ? s : R40_MRG_VOFF;
      u32 vh = (s + k < hi_lim) ? (s + k) : hi_lim;
      u32 i = vl;
      for (; i + 16u <= vh; i += 16u) R40_BLK16(R40_SM_M, i, k);
      for (; i < vh; i++) R40_SM_M(i, i + k);
    }
  }
  R40_SM_M(862u, 870u); R40_SM_M(863u, 871u);
  for (u32 s = 872u; s + 8u <= 2552u; s += 16u) R40_K8_M(R40_SM_M, s);
  R40_SM_M(862u, 866u); R40_SM_M(863u, 867u);
  for (u32 s = 868u; s + 4u <= 2556u; s += 8u) R40_K4_M(R40_SM_M, s);
  for (u32 s = 862u; s + 2u <= 2558u; s += 4u) R40_K2_M(R40_SM_M, s);
  { u32 s = 863u;
    for (; s + 16u <= 2559u; s += 16u){
      R40_SM_M(s+0u,s+1u); R40_SM_M(s+2u,s+3u); R40_SM_M(s+4u,s+5u); R40_SM_M(s+6u,s+7u); R40_SM_M(s+8u,s+9u); R40_SM_M(s+10u,s+11u); R40_SM_M(s+12u,s+13u); R40_SM_M(s+14u,s+15u);
    }
    for (; s < 2559u; s += 2u) R40_SM_M(s, s + 1u); }
}
#define R40_D4_NIB(nib, ci_expr) do { \
  u32 _nb = (nib), _ie = (u32)(_nb == 15u), _st = _ie ? e0 : _nb; \
  e0 = _ie ? e1 : e0; e1 = _ie ? e2 : e1; e2 = _ie ? e3 : e2; e3 = _ie ? e4 : e3; e4 = _ie ? e5 : e4; \
  cur_hi += _st; u32 _ci = (ci_expr); \
  g_scr.p2.mrg_k[_ci] = ((cur_hi << 16u) | (u32)g_ef_lo[base_i + _ci]) >> 5u; \
} while(0)
#define R40_D4_BYTE(bi_expr) do { \
  u32 _bb = (bi_expr), _pv = (u32)g_ef_hi_d4[ch][_bb]; \
  R40_D4_NIB(_pv & 0xFu, _bb << 1u); \
  R40_D4_NIB(_pv >> 4u, (_bb << 1u) | 1u); \
} while(0)
static __attribute__((noinline)) void decode_ef_chunk_d4(u32 ch){
  u32 base_i = ch * R40_CHUNK_CORES;
  u32 cur_hi = (u32)g_ef_base[ch];
  u32 e0 = (u32)g_ef_esc[ch][0], e1 = (u32)g_ef_esc[ch][1], e2 = (u32)g_ef_esc[ch][2];
  u32 e3 = (u32)g_ef_esc[ch][3], e4 = (u32)g_ef_esc[ch][4], e5 = (u32)g_ef_esc[ch][5];
  for (u32 b = 0u; b < 592u; b += 4u){
    R40_D4_BYTE(b + 0u); R40_D4_BYTE(b + 1u); R40_D4_BYTE(b + 2u); R40_D4_BYTE(b + 3u);
  } R40_D4_BYTE(592u);
}
#undef R40_D4_BYTE
#undef R40_D4_NIB
#define R40_BAR_CPY1(i) g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]=(base_ch+(i)<R40_BATCH_DRAWS)?g_scr.p2.draw_k[base_ch+(i)]:R40_KEY_SENT
#define R40_BAR_CPY8(i) do { R40_BAR_CPY1((i)+0u);R40_BAR_CPY1((i)+1u);R40_BAR_CPY1((i)+2u);R40_BAR_CPY1((i)+3u);R40_BAR_CPY1((i)+4u);R40_BAR_CPY1((i)+5u);R40_BAR_CPY1((i)+6u);R40_BAR_CPY1((i)+7u); } while(0)
#define R40_BAR_MUX1(i,c,d) g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]=(c)?g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)+(d)]:g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]
#define R40_BAR_MUX8(i,c,d) do { R40_BAR_MUX1((i)+0u,c,d);R40_BAR_MUX1((i)+1u,c,d);R40_BAR_MUX1((i)+2u,c,d);R40_BAR_MUX1((i)+3u,c,d);R40_BAR_MUX1((i)+4u,c,d);R40_BAR_MUX1((i)+5u,c,d);R40_BAR_MUX1((i)+6u,c,d);R40_BAR_MUX1((i)+7u,c,d); } while(0)
#define R40_BAR_TAG1(i,c) g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]=((c)?g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)+64u]:g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)])|R40_KEY_DRAW
#define R40_BAR_TAG8(i,c) do { R40_BAR_TAG1((i)+0u,c);R40_BAR_TAG1((i)+1u,c);R40_BAR_TAG1((i)+2u,c);R40_BAR_TAG1((i)+3u,c);R40_BAR_TAG1((i)+4u,c);R40_BAR_TAG1((i)+5u,c);R40_BAR_TAG1((i)+6u,c);R40_BAR_TAG1((i)+7u,c); } while(0)
static __attribute__((noinline)) void r40_load_b_barrel(u32 ch){
  u32 base_hi = (u32)g_ef_base[ch];
  u32 est = (ch * 1365u) >> 2u;
  u32 base_ch = (est > 352u) ? (est - 352u) : 0u;
  for (u32 i = 0u; i < R40_BARREL_LEN; i += 8u) R40_BAR_CPY8(i);
  u32 s = 0u;
  if (ch > 0u){
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 64u]  >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 128u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 192u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 256u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 320u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 384u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 448u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 512u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 576u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 640u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 704u] >> 11u) < base_hi);
  }
  u32 s8 = (s >> 3u) & 1u, s4 = (s >> 2u) & 1u, s2 = (s >> 1u) & 1u, s1 = s & 1u;
  for (u32 i = 0u; i < 704u; i += 8u) R40_BAR_MUX8(i, s8, 512u);
  for (u32 i = 0u; i < 704u; i += 8u) R40_BAR_MUX8(i, s4, 256u);
  for (u32 i = 0u; i < 576u; i += 8u) R40_BAR_MUX8(i, s2, 128u);
  for (u32 i = 0u; i < R40_WIN_CHUNK_D; i += 8u) R40_BAR_TAG8(i, s1);
}
#undef R40_BAR_TAG8
#undef R40_BAR_TAG1
#undef R40_BAR_MUX8
#undef R40_BAR_MUX1
#undef R40_BAR_CPY8
#undef R40_BAR_CPY1
static __attribute__((noinline)) u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx){
  if (core_idx >= R40_MAX_CORES) return 0u;
  u64 win_lo = rd_core_wlo(core_idx);
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u; g_recon_cfc_left = R40_CAP_CFC_PER_G1;
  return phase1_run_window(win_lo, 1u, cv1.w[0], cv1.w[1]);
}
static inline u32 r40_tblk64_mask(u32 base, u32 lo16, u32 *m_hi_out){
  u32 ml = ((u32)((u32)g_scr.p2.draw_t16[base + 0u] == lo16) << 0u) | ((u32)((u32)g_scr.p2.draw_t16[base + 1u] == lo16) << 1u) | ((u32)((u32)g_scr.p2.draw_t16[base + 2u] == lo16) << 2u) | ((u32)((u32)g_scr.p2.draw_t16[base + 3u] == lo16) << 3u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 4u] == lo16) << 4u) | ((u32)((u32)g_scr.p2.draw_t16[base + 5u] == lo16) << 5u) | ((u32)((u32)g_scr.p2.draw_t16[base + 6u] == lo16) << 6u) | ((u32)((u32)g_scr.p2.draw_t16[base + 7u] == lo16) << 7u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 8u] == lo16) << 8u) | ((u32)((u32)g_scr.p2.draw_t16[base + 9u] == lo16) << 9u) | ((u32)((u32)g_scr.p2.draw_t16[base + 10u] == lo16) << 10u) | ((u32)((u32)g_scr.p2.draw_t16[base + 11u] == lo16) << 11u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 12u] == lo16) << 12u) | ((u32)((u32)g_scr.p2.draw_t16[base + 13u] == lo16) << 13u) | ((u32)((u32)g_scr.p2.draw_t16[base + 14u] == lo16) << 14u) | ((u32)((u32)g_scr.p2.draw_t16[base + 15u] == lo16) << 15u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 16u] == lo16) << 16u) | ((u32)((u32)g_scr.p2.draw_t16[base + 17u] == lo16) << 17u) | ((u32)((u32)g_scr.p2.draw_t16[base + 18u] == lo16) << 18u) | ((u32)((u32)g_scr.p2.draw_t16[base + 19u] == lo16) << 19u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 20u] == lo16) << 20u) | ((u32)((u32)g_scr.p2.draw_t16[base + 21u] == lo16) << 21u) | ((u32)((u32)g_scr.p2.draw_t16[base + 22u] == lo16) << 22u) | ((u32)((u32)g_scr.p2.draw_t16[base + 23u] == lo16) << 23u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 24u] == lo16) << 24u) | ((u32)((u32)g_scr.p2.draw_t16[base + 25u] == lo16) << 25u) | ((u32)((u32)g_scr.p2.draw_t16[base + 26u] == lo16) << 26u) | ((u32)((u32)g_scr.p2.draw_t16[base + 27u] == lo16) << 27u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 28u] == lo16) << 28u) | ((u32)((u32)g_scr.p2.draw_t16[base + 29u] == lo16) << 29u) | ((u32)((u32)g_scr.p2.draw_t16[base + 30u] == lo16) << 30u) | ((u32)((u32)g_scr.p2.draw_t16[base + 31u] == lo16) << 31u);
  u32 mh = ((u32)((u32)g_scr.p2.draw_t16[base + 32u] == lo16) << 0u) | ((u32)((u32)g_scr.p2.draw_t16[base + 33u] == lo16) << 1u) | ((u32)((u32)g_scr.p2.draw_t16[base + 34u] == lo16) << 2u) | ((u32)((u32)g_scr.p2.draw_t16[base + 35u] == lo16) << 3u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 36u] == lo16) << 4u) | ((u32)((u32)g_scr.p2.draw_t16[base + 37u] == lo16) << 5u) | ((u32)((u32)g_scr.p2.draw_t16[base + 38u] == lo16) << 6u) | ((u32)((u32)g_scr.p2.draw_t16[base + 39u] == lo16) << 7u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 40u] == lo16) << 8u) | ((u32)((u32)g_scr.p2.draw_t16[base + 41u] == lo16) << 9u) | ((u32)((u32)g_scr.p2.draw_t16[base + 42u] == lo16) << 10u) | ((u32)((u32)g_scr.p2.draw_t16[base + 43u] == lo16) << 11u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 44u] == lo16) << 12u) | ((u32)((u32)g_scr.p2.draw_t16[base + 45u] == lo16) << 13u) | ((u32)((u32)g_scr.p2.draw_t16[base + 46u] == lo16) << 14u) | ((u32)((u32)g_scr.p2.draw_t16[base + 47u] == lo16) << 15u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 48u] == lo16) << 16u) | ((u32)((u32)g_scr.p2.draw_t16[base + 49u] == lo16) << 17u) | ((u32)((u32)g_scr.p2.draw_t16[base + 50u] == lo16) << 18u) | ((u32)((u32)g_scr.p2.draw_t16[base + 51u] == lo16) << 19u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 52u] == lo16) << 20u) | ((u32)((u32)g_scr.p2.draw_t16[base + 53u] == lo16) << 21u) | ((u32)((u32)g_scr.p2.draw_t16[base + 54u] == lo16) << 22u) | ((u32)((u32)g_scr.p2.draw_t16[base + 55u] == lo16) << 23u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 56u] == lo16) << 24u) | ((u32)((u32)g_scr.p2.draw_t16[base + 57u] == lo16) << 25u) | ((u32)((u32)g_scr.p2.draw_t16[base + 58u] == lo16) << 26u) | ((u32)((u32)g_scr.p2.draw_t16[base + 59u] == lo16) << 27u)
         | ((u32)((u32)g_scr.p2.draw_t16[base + 60u] == lo16) << 28u) | ((u32)((u32)g_scr.p2.draw_t16[base + 61u] == lo16) << 29u) | ((u32)((u32)g_scr.p2.draw_t16[base + 62u] == lo16) << 30u) | ((u32)((u32)g_scr.p2.draw_t16[base + 63u] == lo16) << 31u);
  *m_hi_out = mh; return ml;
}
static __attribute__((noinline)) u32 check_hit_draw_core(sw_hoist_t sw, u32 batch_off, u32 ch, u32 k27){
  u32 lo16 = k27 & 0xFFFFu;
  u32 matched_bi = 0u, matched_a38 = 0u, found_draw = 0u;
  for (u32 j = 0u; j < 256u && !found_draw; j++){
    u32 base = j << 6u;
    u32 mh = 0u, ml = r40_tblk64_mask(base, lo16, &mh);
    if ((ml | mh) != 0u){
      for (u32 o = 0u; o < 64u && !found_draw; o++){
        u32 bit = (o < 32u) ? (ml & 1u) : (mh & 1u); if (o < 32u) ml >>= 1u; else mh >>= 1u;
        if (bit){
          if (!bcmp_p2_fp_lt(g_p2s_fp_hi)) return 2u;
          SUP_HL_INC(g_p2s_fp_lo, g_p2s_fp_hi);
          u32 cand_a38 = a38_eval_one(sw, batch_off, base + o);
          if ((cand_a38 >> 5u) == k27){
            matched_bi = base + o; matched_a38 = cand_a38; found_draw = 1u;
          }
        }
      }
    }
  }
  if (!found_draw) return 0u;
  if (!bcmp_p2_cd_lt(g_p2s_cd_hi)) return 2u;
  SUP_HL_INC(g_p2s_cd_lo, g_p2s_cd_hi);
  u32 base_i = ch * R40_CHUNK_CORES, cur_hi = (u32)g_ef_base[ch];
  u32 e0 = (u32)g_ef_esc[ch][0], e1 = (u32)g_ef_esc[ch][1], e2 = (u32)g_ef_esc[ch][2];
  u32 e3 = (u32)g_ef_esc[ch][3], e4 = (u32)g_ef_esc[ch][4], e5 = (u32)g_ef_esc[ch][5];
  u32 matched_a39 = 0u, matched_idx = 0u, found_core = 0u;
  for (u32 b = 0u; b < R40_D4_BYTES; b++){
    u32 pv = (u32)g_ef_hi_d4[ch][b];
    u32 n0 = pv & 0xFu, n1 = pv >> 4u;
    {
      u32 is_e = (u32)(n0 == 15u), step = is_e ? e0 : n0;
      e0 = is_e ? e1 : e0; e1 = is_e ? e2 : e1; e2 = is_e ? e3 : e2; e3 = is_e ? e4 : e3; e4 = is_e ? e5 : e4;
      cur_hi += step;
      u32 ci = b << 1u, ck = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci];
      u32 m = (u32)(ck == matched_a38);
      matched_a39 = m ? g_pay_a39[base_i + ci] : matched_a39;
      matched_idx = m ? (base_i + ci) : matched_idx;
      found_core |= m;
    }
    {
      u32 is_e = (u32)(n1 == 15u), step = is_e ? e0 : n1;
      e0 = is_e ? e1 : e0; e1 = is_e ? e2 : e1; e2 = is_e ? e3 : e2; e3 = is_e ? e4 : e3; e4 = is_e ? e5 : e4;
      cur_hi += step;
      u32 ci = (b << 1u) | 1u, ck = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci];
      u32 m = (u32)(ck == matched_a38);
      matched_a39 = m ? g_pay_a39[base_i + ci] : matched_a39;
      matched_idx = m ? (base_i + ci) : matched_idx;
      found_core |= m;
    }
  }
  if (!found_core) return 0u;
  if (!bcmp_p2_pair_lt(g_p2s_a32_pair_hi)) return 2u;
  SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | ((matched_bi & 0x3FC0u) << 12u) | ((matched_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  if (matched_a39 == (cv1.w[0] - SHA256_IV_0)){
    if (!bcmp_p2_g1_lt(g_p2s_g1)) return 2u;
    g_p2s_g1++;
    if (reconstruct_and_confirm_core(b0, cv1, matched_idx)) return 1u;
  }
  return 0u;
}
/* Single-pass fixed-index peel6 scan (compile-time R40_MRG_ACTIVE=1698u):
 * reads mrg_k[0..5] once at constant offsets and mrg_k[i+6] strictly at loop counter i.
 * Zero q-indexed reads of mrg_k, zero re-entry, zero local buffer, 1 shared call site. */
static inline u32 r40_scan_a27_hits_peel6_pass(sw_hoist_t sw, u32 batch_off, u32 ch){
  u32 kq0 = g_scr.p2.mrg_k[0u], kq1 = g_scr.p2.mrg_k[1u], kq2 = g_scr.p2.mrg_k[2u];
  u32 kq3 = g_scr.p2.mrg_k[3u], kq4 = g_scr.p2.mrg_k[4u], kq5 = g_scr.p2.mrg_k[5u];
  u32 t0 = (u32)(((kq0 << 4u) >> 13u) == ((kq1 << 4u) >> 13u));
  u32 t1 = (u32)(((kq1 << 4u) >> 13u) == ((kq2 << 4u) >> 13u));
  u32 t2 = (u32)(((kq2 << 4u) >> 13u) == ((kq3 << 4u) >> 13u));
  u32 t3 = (u32)(((kq3 << 4u) >> 13u) == ((kq4 << 4u) >> 13u));
  u32 t4 = (u32)(((kq4 << 4u) >> 13u) == ((kq5 << 4u) >> 13u));
  for (u32 i = 0u; i + 1u < R40_MRG_ACTIVE; i++){
    u32 _kq6 = (i + 6u < R40_MRG_ACTIVE) ? g_scr.p2.mrg_k[i + 6u] : R40_KEY_SENT;
    u32 _t5 = (u32)(((kq5 << 4u) >> 13u) == ((_kq6 << 4u) >> 13u));
    u32 _lo0 = kq0 & 0x1FFu, _d0 = kq0 & R40_KEY_DRAW;
    u32 _sb = (u32)((kq0 & R40_KEY_SENT) == 0u) & t0;
    u32 _hit = _sb & (u32)(_lo0 == (kq1 & 0x1FFu)) & (u32)((_d0 ^ (kq1 & R40_KEY_DRAW)) != 0u);
    _sb &= t1; _hit |= _sb & (u32)(_lo0 == (kq2 & 0x1FFu)) & (u32)((_d0 ^ (kq2 & R40_KEY_DRAW)) != 0u);
    _sb &= t2; _hit |= _sb & (u32)(_lo0 == (kq3 & 0x1FFu)) & (u32)((_d0 ^ (kq3 & R40_KEY_DRAW)) != 0u);
    _sb &= t3; _hit |= _sb & (u32)(_lo0 == (kq4 & 0x1FFu)) & (u32)((_d0 ^ (kq4 & R40_KEY_DRAW)) != 0u);
    _sb &= t4; _hit |= _sb & (u32)(_lo0 == (kq5 & 0x1FFu)) & (u32)((_d0 ^ (kq5 & R40_KEY_DRAW)) != 0u);
    _sb &= _t5; _hit |= _sb & (u32)(_lo0 == (_kq6 & 0x1FFu)) & (u32)((_d0 ^ (_kq6 & R40_KEY_DRAW)) != 0u);
    if (_hit){
      if (!bcmp_p2_hit_lt(g_p2s_a32_hit_hi)) return 2u;
      SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
      u32 _rc = check_hit_draw_core(sw, batch_off, ch, kq0 & 0x07FFFFFFu);
      if (_rc != 0u) return _rc;
    }
    kq0 = kq1; kq1 = kq2; kq2 = kq3; kq3 = kq4; kq4 = kq5; kq5 = _kq6;
    t0 = t1; t1 = t2; t2 = t3; t3 = t4; t4 = _t5;
  }
  return 0u;
}
static inline u32 run_chunk_p2(sw_hoist_t sw, u32 batch_off, u32 ch){
  decode_ef_chunk_d4(ch);
  r40_load_b_barrel(ch);
  r40_oddeven_merge_1186_512_kd0(r40_mrg_prefix_mask(ch));
  return r40_scan_a27_hits_peel6_pass(sw, batch_off, ch);
}
static inline u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off){
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_oddeven_sort_16384();
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++){
    u32 rc = run_chunk_p2(sw, batch_off, ch);
    if (rc != 0u) return rc;
  }
  return 0u;
}
static __attribute__((noinline)) u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx){
  u32 p2_c0 = (u32)sw_idx;
  u32 p2_c1 = ((u32)(sw_idx >> 32u) & 0x1FFFu) | ((u32)(mi_lo & 0x7FFFFULL) << 13u);
  u32 p2_c2 = (u32)(mi_lo >> 19u); (void)mi_hi;
  blk16_t b0 = r40_v10_init_b0(p2_c0 ^ g_coin0, p2_c1 ^ g_coin1, p2_c2 ^ g_coin2, 0u);
  state8_t st15 = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
  u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
  for (u32 r=0u;r<15u;r++){ st15=sha256_round_val(st15,qb0,sha256_k40_at(r)); qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14; }
  sw_hoist_t swh; swh.b0=b0; swh.a15=st15.w[0]; swh.b15=st15.w[1]; swh.c15=st15.w[2]; swh.e15=st15.w[4]; swh.f15=st15.w[5]; swh.g15=st15.w[6];
  u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15, t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);
  swh.a16_base=t1_15_base+t2_15; swh.e16_base=st15.w[3]+t1_15_base;
  swh.c26=s0(b0.w[11]); swh.c27=s0(b0.w[12])+b0.w[11]; swh.c28=s0(b0.w[13])+b0.w[12]; swh.c29=s0(b0.w[14])+b0.w[13]; swh.w14=b0.w[14];
  swh.c_r16=st15.w[6]+SHA256_K40_16; swh.c_r17=st15.w[5]+SHA256_K40_17; swh.c_r18=st15.w[4]+SHA256_K40_18;
  for (u32 bi = 0u; bi < 4u; bi++){
    u32 rc = run_sw_batch_p2(swh, bi << 16u);
    if (rc != 0u) return rc;
  }
  return 0u;
}
static __attribute__((noinline)) u32 phase2_online_p2(void){
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)){
    if ((mi_lo & 0xFFFFFFFFFFULL) == 0ULL){
      g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
      g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
      g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
      g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
      g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
      g_p2s_fp_lo=0ULL; g_p2s_fp_hi=0ULL; g_p2s_cd_lo=0ULL; g_p2s_cd_hi=0ULL;
      g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_g1=0ULL;
    }
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++){
      u32 rc = run_subwindow_p2(mi_hi, mi_lo, sw);
      if (rc == 1u) return 1u;
      if (rc == 2u) return 0u;
    }
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  return 0u;
}
u32 r40_v12_c48_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7){
  g_coin0=coin0; g_coin1=coin1; g_coin2=coin2; g_coin3=coin3; g_coin4=coin4; g_coin5=coin5; g_coin6=coin6; g_coin7=coin7;
  g_r40_found=0u; g_ncores=0u; g_p1_dedup_calls=0u; g_ef_hi_ovf=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
}
```
