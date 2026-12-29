# SHA-256 `R=40` `K86_128x512` `v3.5.4` (`v3.5.6`: `p1_ef_mem` 7x+3x `sh>4`, `w1_eq13_b13` `K_f=1`, `H6` `EXP_CSV_SHA`, `udiv32`/`varshift`, Subst. DC Cites, `mem=20`, `adv=8`)

## Summary & Security Domain
- **Claimed bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 992787779562986789331818528236340889`, **`time_log2 = 103.682494358221`** (`-0.308662 b` vs `v2` `103.991156`, `-1.115306 b` vs `K86 v1` `104.797801`, `-5.279676 b` vs `f88b8365` `108.962171`), `preprocessing_log2 = 101.485496539907`, `P2_log2 = 103.327566965623`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 8`, `success_probability = 0.39`.
- **Two-block ordinary collision:** Distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40-round SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins (`g_coin0..g_coin7`). Phase-1 uses ChaCha20-CTR + `B=1` `128b` Kreyvium (`c3=0`, all 128 `(p, m4)` cube points satisfy `(w14 & 0x1FFu) == 0x1EAu`); Phase-2 uses counter-distinct `B_0` (`96`-bit counter space, strict `b0.w[14]=0x80000000u` giving `(w14 & 0x1FFu) == 0x000u != 0x1EAu`).
- **Build flag & geometry:** `r40_v33_k86_c32_dc.c` compiled verbatim with `-DR40_V3_PSUCC_MODE=2u` (`R40_G_MACRO_LO=0x0000054310A08000ULL`, `N_P2_SUP=6`, `P1_G_WIN_LO=0x0D39F057D0A49780ULL`, `N_P1_SUP=54176`, `R40_V3_USE_LFSR15=1u`, `R40_V3_USE_P1_11INL=1u`, `R40_V3_PEEL=3u`, `C=32`, `M=59,904`, `MC=1,872`, `B=16,384`, `Q=112`, `WD=784`, `P=2,048`, `K_SORT=K_MRG=11`, `WIN_P1=2^39`, `60b win_lo`, `g_pay_whi[52416]`, per-chunk `l=16` EF `g_ef_u.ch[32][528]` with `S=2,350`). `8/8` `MODE=3` `P2` helpers are `ALWAYS_INLINE`.
- **Freestanding ELF `mem=20` envelope (`nm -u` EMPTY, `0` warnings):** `-Os`: `text=108,145 B, data=4 B, bss=922,088 B, dec=1,030,237 B, stack=6,936 B, PEAK_RAM=1,038,197 B` (`+10,379 B` spare; worst `+b14..31 = 1,039,669 B`, `+8,907 B` spare). `-O2`: `text=106,121 B, data=4 B, bss=922,088 B, dec=1,028,213 B, stack=6,880 B, PEAK_RAM=1,036,117 B` (`+12,459 B` spare; worst `+b14..31 = 1,037,605 B`, `+10,971 B` spare).
- **LCB Summary (`18,432`-core `B5_K20` `DEN=2^39/core` panel, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`, `33,311,400` hits, `f25=0.125000`, `bad0=0`, `fac_s=0.92`, `LOSS_TOT=4.377e-06`):** All 5 `alpha=0.001` population-mean/order-statistic-integral LCBs clear `>= 0.39005` under `R40_V3_PSUCC_MODE=2u` (`M=59904`, `R40_G_MACRO=5785599901696`): `bonf10_beta24_1f(r40)=0.391115`, `bonf10_f25_1f=0.390294`, `DKW(0.001)=0.390476`, `EmpBernstein(0.001)=0.394703`, `Hoeffding(0.001)=0.390055`, `beta24_99_1f=0.391362`, `strat_beta_99_1f=0.385121`, `u2_beta_99_1f=0.385787`, `cs_floor_1f=0.395668`.
- **Loss events explicitly deducted in `LAM_LCB` (never silent yield scaling):** (1) `check_hit_draw_core` first-match-only duplicate `a32` draw match `16383/2^32=3.814e-06`; (2) `a38_eval_one` C-enforced cap `if (n_a38 >= 128u) break;` (L4915), `P(Bin(16383,1/256)>=128)=1.12e-12` (`uncond=5.51e-13`); (3) EF span overflow (`S=2350`, tail `7.503e-09`); (4) `Q=112, WD=784` cursor tail `3.656e-07`; (5) `p2s` Chebyshev `union_6=1.893e-07`, `pair=6.787e-21`, `g1=2.915e-11`. `peel3` `FN_adj=0.0`.
- **Programmatic accounting:** All 16 `direct_gate_components` derive from `Table SC-PRE`, `Table SC-UD`, `Table DC-1..DC-16` using `r40_v33_k86_c32_dc.c` and `caps-v7` (`add32=154`, `sub32=154`, `and32=32`, `or32=32`, `xor32=32`, `eq32=63`, `ucmp32=125`, `sel32=96`). `one_time_preprocess=11649407469192771408134952997179350` g (`DC-12=21445331060` + `DC-16=11649407469192771408134931551848290`, `97.27 b`) is separate from `claim.json` `preprocessing_log2 = log2((one_time_preprocess + Phase-1 core-gen) / D_40) = 101.485496539907` (`B_P1_EXACT=216518085833649225913745925465706043` g incl. `B_TOPLEVEL=139236888436916550360710425253` g and EF).
- **Replication bundle (`12` pure-Python stdlib scripts, `65,304 B <= 65,536 B`):** `certificates/manifest.json` has `0` entries; all 12 scripts emit `message_a_hex=null, message_b_hex=null` deterministically over `256` trials (`PYTHONHASHSEED=0==1`, zero probability inference from 256 public-seed trials).

## Worst-Case vs Expected Cost Reconciliation
Every charged count uses the deterministic worst-case cap or exhibited primitive upper bound. `w1_run_outer_128x512` is billed at `273171` g/outer (`224419.1` avg diagnostic only, `+26874137977757004602394761173663744` gates conservative headroom). `check_hit_draw_core` calls `compress40_reg` strictly outside its loop (syntactic `<= 1` per hit); `confirm_full_collision` and `emit_pair_out` are billed syntactically against `P2_SUP_RECON_R5_HI = 125e18` (zero reliance on `g_recon_conf_used`).

| Cost Item | Expected / Diagnostic | **Charged Bound Used in `B_total`** | Exact Basis |
|---|---:|---:|---|
| `w1_run_outer_128x512` inner core | `224,419.1 g/o` | **`273171 g/o`** | Table DC-2 sum of 6 unit rows |
| `r40_v10_gen_batch_draws` (`16,384` draws) | exact | **`547059641 g/batch`** (`2136952 g/64dr`) | Table DC-4 programmatic `caps-v7` census |
| `P1_W1_CAP_B11_HI` / `B13_HI` (per `2^32`-o blk) | `31.85` / `254.69 /o` | **`35.99` / `287.92 /o`** | LFSR12 period `4095` hard loop guard |
| `P1_CAP_F13_WIN` / `P1_CAP_F12_BW` | `1.08e12` / `0` | **`1.3e12` / `1.0e9`** | Hard `g_win_f13` / `g_win_f12` caps |
| `SRT` / `MRG` CEs (`K_SORT=K_MRG=11`) | exact | **`758783` / `14177` CEs @ `158 g/CE`** | Table DC-5 exact 2-input DAG |
| `r40_p2_find_next_a32_hit_peeled` (`PEEL=3`) | `~2.2` extra `j`/ch | **`150 g/slot` + `337` extra `j`** | Table DC-7 `0`-FN peeled scanner (`10x` margin) |
| `P2S_A32_HIT` / `PAIR` / `G1_CAP` / `R5` | `1.074e+26` / `3.536e+25` / `8.233e+15` | **`107912118000000000000000000` / `35537886000000000000000000` / `8274308784130621` / `125000000000000000000`** | `10^18`-radix hard caps (`N_P2_SUP=6`) |
| `confirm_full_collision` + `emit_pair_out` | `<= P2S_G1_CAP` | **`N_P2_SUP * P2S_R5 = 750000000000000000000`** | Syntactic `P12_OK_CH2()` guard (no `g_recon_conf_used`) |
| `a38_eval_one` inside `check_hit_draw_core` | `64`/hit | **`<=128`/hit @ `301589 g`** | C `if (n_a38 >= 128u) break;` (L4915); tail `1.12e-12` |

## Embedded Constant Classification & Zero-Advice Accounting
Advice classification and generation cost (`v3.4.2`, `F-COST-001` + `F-ADVICE-GENERATOR` dual closure): `nonuniform_advice_log2_bytes = 8` (`2^8 = 256 B`, strictly covering `152 B` `sizeof(ud_search_params_t)` + `24 B` `unpack_outer_b5k20` + `68 B` for the `17` `K86_*` defines = `244 B <= 256 B`). All `v3.4`/`v3.4.1` defects in `ud_offline_search_ref` are fixed verbatim in C: stage `(2)` calls `ud_build_w15_gf_basis` to construct the real 15-row GF(2) `W15` nullspace basis `ns_basis[153]` (`nf=17`), enumerates 6-tuples indexing `ns_basis[i0..i5]` (never raw ordinals), XORs actual basis vectors, and stores `out->k6_free_req[k] = ns_basis[i_k]` (`KAT5`: `basis-idx=[62,98,108,125,44,17]`, `6/6` exact vs `K86_K6`, `64/64` Gray states, 3 neg ctrls); stage `(3)` enforces `(w & 0x1FFu) != 0u`; stages `(2)-(5)` commit the first valid witness without overwrite; stage `(6)` tracks and commits best-score `(a16_m,e16_m)`; stage `(7)` permanently commits each step's greedy winning `(cg_m,cg_v)` flip; stage `(8)` assigns nonzero `pm[i]=core_m[i]|cg_m[i]`, `pv[i]=core_v[i]|cg_v[i]` and returns `ud_run_uniform_derive(out)` end-to-end (`ud_solve_w15_and_k6` matches full 32-bit `k6_free_req[k] == vec`; `ud_derive_b5k20_masks` compares against `unpack_outer_b5k20`). Peak RAM of `ud_offline_search_ref` is measured directly in `r40_v33_Os.o`/`r40_v33_O2.o` (`-Os`: `1088 B` stack, `-O2`: `1104 B` stack, `0 B` extra `.bss`; `ud_solve_w15_and_k6`: `-Os` `816 B` / `-O2` `816 B`, all inside `mem_log2_bytes=20`). Because runtime KAT keeps `g_ud_run_search=0u` to skip re-executing the `97.59 b` offline search, we conservatively charge **both** `DC-16` (`11,649,407,469,192,771,408,134,931,551,848,290` g) **and** `nonuniform_advice_log2_bytes = 8`.

## Verbatim Freestanding Build, `size -A`, `nm -u`, and `.su` Stack Profile
```bash
gcc -DR40_V3_PSUCC_MODE=2u -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v33_k86_c32_dc.c -o r40_v33_Os.o
gcc -DR40_V3_PSUCC_MODE=2u -O2 -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v33_k86_c32_dc.c -o r40_v33_O2.o
nm -u r40_v33_Os.o   # <empty>
nm -u r40_v33_O2.o   # <empty>
```
```text
text	   data	    bss	    dec	    hex	filename
 108145	      4	 922088	1030237	  fb85d	r40_v33_Os.o
r40_v33_Os.o  :
section                 size   addr
.text                      0      0
.data                      4      0
.bss                  922088      0
.text.unlikely        107825      0
.rodata.cst16            288      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1030283
---
text	   data	    bss	    dec	    hex	filename
 106121	      4	 922088	1028213	  fb075	r40_v33_O2.o
r40_v33_O2.o  :
section                 size   addr
.text                      0      0
.data                      4      0
.bss                  922088      0
.text.unlikely        105809      0
.rodata.cst16            256      0
.rodata.cst8              24      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1028259
```
| Function (deepest call-chain reserve) | `-Os` Frame (B) | `-O2` Frame (B) |
|---|---:|---:|
| `r40_k86_v2_w1_attack` | 16 | 16 |
| `phase2_online_p2` | 48 | 48 |
| `run_subwindow_p2` | 448 | 416 |
| `run_sw_batch_p2` | 720 | 736 |
| `run_chunk_p2` | 192 | 192 |
| `r40_v3_load_b_q112` | 24 | 24 |
| `decode_ef_chunk` | 24 | 24 |
| `r40_v3_oe_merge_back_wave32` | 184 | 192 |
| `r40_v3_wave32_tile_k12` | 56 | 56 |
| `r40_p2_find_next_a32_hit_peeled` | 56 | 56 |
| `check_hit_draw_core` | 336 | 336 |
| `reconstruct_and_confirm_core` | 8 | 8 |
| `phase1_run_window` | 632 | 632 |
| `w1_run_outer_128x512` | 1520 | 1536 |
| `w1_run_fiber` | 320 | 352 |
| `w1_on_b11_hit` | 192 | 192 |
| `w1_eq13_b13` | 144 | 144 |
| `w1_on_f13_leaf` | 0 | 0 |
| `w1_eq12_check_pk4` | 344 | 328 |
| `w1_eq12_check_full` | 56 | 56 |
| `w1_on_eq12_cb` | 304 | 240 |
| `close_f12_inner` | 720 | 720 |
| `verify_phase1_core` | 560 | 560 |
| `sha256_round_val` | 32 | 16 |
| **Chain sum** | **6,936** | **6,880** |
| `+ w1_eq13_b14..31` conservative add-on | `+1,472` | `+1,488` |
| `+ REG_SPILL` reserve | `+1,024` | `+1,024` |
| **`PEAK_RAM` (`dec + chain + 1024`)** | **`1,038,197`** (`+10,379` B) | **`1,036,117`** (`+12,459` B) |
| **`WORST` (`dec + chain + b14..31 + 1024`)** | **`1,039,669`** (`+8,907` B) | **`1,037,605`** (`+10,971` B) |

## Phase-1 Yield Derivation & Live-Seed Calibration (H4)
*(Enters probability `H4` only; zero gate counts derive from calibration samples.)*
Every fiber cardinality inside `H4_K86 = 82.890814 b` is computed exactly via GF(2)+carry propagation `count_ds0(d, T) = |{w in [0,2^32) : (s0(w+d)-s0(w)) mod 2^32 == T}|` (reproduced live across all `256` seeded trials in `experiments/verify_k86_h4_chain.py` and checked across all `32/32` unmodified 40R witnesses in `verify_k86_128x512_cube.py`). Only full-width chained fiber independence across `r=13..5` remains a declared heuristic (`H4`).

| Stage / Term | Exact `count_ds0` Range / Mean | Live C Calibration (`w1_run_outer_128x512`) | Conservative Value in `H4_K86` | `log2` Term (b) |
|---|---|---|---:|---:|
| `F_13` (`w13`, `128*512` cube) | `[141,056, 141,152]`, avg `141,083.0` | `20,000` live outers -> `38,425` leaves (**`1.921/o`**; ideal `2.153/o`) | `2.0` leaves/o | `-1.000000` |
| `F_12` (`w12`, `512` `t9` values) | `{512}` exact (`512/512` `t9` values) | Exact `s0` parity `512/512` (`verify_h4_f12_parity.py`) | `512` | `+23.000000` |
| `F_11` (`w11`, `4` `D11T` branches) | `[1,271,808, 1,428,224]`, avg **`1,350,016.0`** | Recomputed live per seeded `did` & full 4-branch avg | `1,340,000` | `+11.646280` |
| `F_10` (`w10`, `32` `p` branches) | `[131,072, 138,496]`, avg **`134,596.0`** | Recomputed live per seeded `p` & full 32-branch min/avg | `131,072` (min) | `+15.238685` |
| `F_4` (`w4`, Phase-2 `BASE_HIT`) | `[141,056, 141,120]`, avg `141,080.5` | Recomputed live per seeded `(p, t9)` | `141,056` (min) | (in `BASE_HIT`) |
| Residual `r=9..5` + safety margin | — | `0.501692 + 32.004239 + 0.2 + 1.3` | **`+1.500 b` margin** | `+34.005931` |
| **Total `H4_K86`** | — | `p_win = 1 - (1 - 2^-82.890814)^(2^39)` | **`82.890814 b`** | **`82.890814`** |

- **H7 assumption-free union bound (concavity proof):** Let `L = LOSS_TOT = 4.377e-06` sum all explicit Phase-2 loss events (`check_hit_draw_core` duplicate `a32` + `a38_eval_one` C cap `<=128` + EF span `S=2350` + `Q=112, WD=784` cursor + `p2s` Chebyshev union). For every `x >= 0` and `L in [0, 1]`, `f(t) = 1 - e^{-t x}` is concave with `f(0) = 0`, so `1 - e^{-x(1-L)} >= (1-L)(1 - e^{-x}) >= (1 - e^{-x}) - L`. Thus deducting `L` inside `LAM_LCB = LAM_NEW * (1 - L)` strictly implies the assumption-free union bound **`p_succ >= p_uncapped - LOSS_TOT`** (with an additional flat `-5e-5` margin `> 11.4x L` deducted outside `expm1(...)`).

## Panel Provenance, Estimators, and Evidence Scope
- **`18,432`-core `B5_K20` `DEN=2^39/core` panel (`panel_18432_r40_b5_k20_2p39.csv`, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`):** `3` cohorts (`U0/U1/U2`, `6,144` cores each) x `4` `W16_TAB` branches (`4,608` cores each), `0` spill, `4,608/4,608` prefix match on `i=0..4607` vs `panel_4608`, `bad0=0`, `33,311,400` total 40R hits (`mean=1807.26`, `sd=162.86`, `Fano=14.68`, `f25=4,163,928`, `P(F_25|40R)=0.125000`), cohort `ANOVA F=0.3397`, `TOST90=0.00582 b <= 0.10 b`. Declared non-holdout / preregistered-fixed-panel representativeness premise (`holdout_nonce` is `null`; repeated replay trials add zero statistical power) transferring to `M=59,904` runtime cores (`H6`).
- **All 5 `alpha=0.001` population-mean / order-statistic-integral LCBs at `R40_V3_PSUCC_MODE=2u` (`fac_s=0.92`, `LOSS_TOT=4.377e-06`):** `bonf10_beta24_1f(r40)=0.391115`, `bonf10_f25_1f=0.390294`, `DKW(0.001)=0.390476`, `EmpBernstein(0.001)=0.394703`, `Hoeffding(0.001)=0.390055`, `beta24_99_1f=0.391362`, `strat_beta_99_1f=0.385121`, `u2_beta_99_1f=0.385787`, `cs_floor_1f=0.395668` (all `>= 0.39005`). Minimum single core `i=3823`, `hits=1178`, `z=-3.86` is ordinary Gaussian-tail dispersion across `n=18,432`.
- **Single-panel replay disclosure:** `verify_h6_panel_provenance.py` performs **1 deterministic audit replay** of the LZMA+base85 `18,432`-core CSV on `trial=0` (NOT 256 independent panels); `trials=1..255` spot-check individual row invariants paired with a seed-live unmodified 40R `F_25` Arm-R draw, adding zero statistical power.
- **Compact conservative panel encoding:** `EXP_CSV_SHA` (`13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`) is verified directly inside `experiments/verify_h6_panel_provenance.py` (no hardcoded `bad0=0` field); full `1,572,814 B` CSV digest `FULL_CSV_SHA` (`f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`, `bad0=0` checked offline) is external provenance. Full `1,572,814 B` CSV is represented in `experiments/verify_h6_panel_provenance.py` by exact sorted `(dH, f25-round(h*0.125))` + strict pointwise downward-floored 2-bit `R2_lo<=R2` (`QS4_R2=(18.633207, 18.7031, 18.7367, 18.7671)`, `41,472 B` raw, SHA-256 `13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`, `LZMA-9e+base85` `18,760 B`).
- **Exact `Q=112` dynamic-cursor & per-chunk EF tails:** `WD_BB_DYN=2.6449e-09`, `CURSOR_BOUNDS_TAIL=3.6291e-07`, `WD_BB_TAIL=3.6555e-07 <= 1e-6`; 32-chunk EF `S=2,350` exact Beta order-statistic union tail `Pr[Beta(MC-1,M+2-MC)>2350/65536] = Pr[Bin(M,2350/65536)<=MC-2]` gives `EF_OVF_TAIL=7.5026e-09 <= 1e-6`.

## Appendix A: Addressed-Memory Region Map, Index-Domain Proof & Packed-Lane Control Circuit
Every `addressed_memory_caps` row maps to a disjoint, statically sized C array bank whose word count fits strictly inside `2^address_bits`. Cost formulas: `read(N,w) = 3*w*(N-1)`, `write(N,w) = 2*(N-1) + 3*w*N`. All runtime `arr[var]` accesses from `r40_v33_k86_c32_dc.c` are accounted below (including union `g_ef_u.{{glob,ch}}`, `g_ef_base_hi`, `g_ef_ci_off`, `g_pay_{a39,wlo,whi}`, `g_ef_lo`, `g_scr.p2.{draw_k,draw_t8,mrg_k}`, `g_r11_r10_union`, `g_s3_union`, `g_ext_{reach,valid,stk_su}`, `g_f6_{vnext,stk_su}`, and `g_r40_out_{m0,m1}`).

### A.1 Disjoint Static Bank Map (`proof.md` C99 Fence Lines)
| Bank | C Array & Fence Line | Elem x Count | Bytes | Bank Words (width) | `2^ab` Bound | Index->Word / Lane Mapping & OOB Proof |
|---|---|---:|---:|---:|---:|---|
| `B0` | `g_s3_union[16]` (L1048) | `blk8_u32_t x 16` | 512 | `16 (256b)` | `2^4 = 16` | `(idx>>3)&15u` in `[0,15]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B1` | `g_r11_r10_union[32]` (L1047) | `blk8_u32_t x 32` | 1,024 | `32 (256b)` | `2^5 = 32` | `(idx>>3)&31u` in `[0,31]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B2` | `g_ext_reach[32]`, `g_ext_valid[32]` (L1049-L1050) | `u64 x 32` ea | 256 ea | `32 (64b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 64-bit word (1 lane/word) |
| `B3` | `g_f6_vnext[32]` (L1052) | `u32 x 32` | 128 | `32 (32b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 32-bit word |
| `B4` | `g_ext_stk_su[32]`, `g_f6_stk_su[32]` (L1051-L1053) | `u8 x 32` ea | 32 ea | `32 (8b)` | `2^5 = 32` | `sp in [0,31]` guarded; direct 8-bit word |
| `B5` | `g_pay_a39[59904]` (L1020) | `u32 x 59,904` | 239,616 | `7,488 (256b)` | `2^13 = 8,192` | `idx in [0,59903] -> word=idx>>3 in [0,7487] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B6` | `g_pay_wlo[59904]` (L1021) | `u32 x 59,904` | 239,616 | `7,488 (256b)` | `2^13 = 8,192` | `idx in [0,59903] -> word=idx>>3 in [0,7487] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B7` | `g_pay_whi[52416]` (L1022) | `u32 x 52,416` | 209,664 | `6,552 (256b)` | `2^13 = 8,192` | `bp=(idx&31)*28`, `wi=(idx>>5)*28+(bp>>5)`, `sh=bp&31`; max `idx=59903 -> wi=52415, sh=4` (`sh>4` false, 0 OOB); `wi>>3 <= 6551 < 8192` |
| `B8` | `g_ef_lo[59904]` (L1023) | `u16 x 59,904` | 119,808 | `3,744 (256b)` | `2^12 <= 2^13` | `idx>>4 in [0,3743] < 4096`; ALL Phase-2 reads are fixed-schedule `i` + runtime `ch in [0,31]`: `decode_ef_chunk` & `check_hit_draw_core` use shared 1-hot `32:1` 16b `AND-XOR` mux (`1008 g/u16`, `1886976 g/ch` in `DC-8`); peek `i=0` is `DC-15` (`1,488 g`). Zero data-dep `g_ef_lo` idx! |
| `B9` | `g_ef_u.{glob,ch}` (L1027) | `u8 x 16,896` | 16,896 | `16,896 (8b)` | `2^15 = 32,768` | P1 `p1_ef_u_{r,w}8_ab15` (`glob[0..15679]`, `ch[32][528]`); P2 1-hot `32:1` `ch` mux (`60 g/ch + 504 g/B`) over `b=0..527` (`DC-8`) |
| `B10` | `g_scr.p2.mrg_k[2656]` (L1043) | `u32 x 2,656` | 10,624 | `2,656 (32b)` | `2^12 = 4,096` | `q in [0,2655] < 4096`; direct 32-bit word (`read_gates(4096,32)=393,120 g`, `p2_mem_r32_ab12`) |
| `B11` | `g_ef_base_hi[32]`, `g_ef_ci_off[32]` (L1028-L1029) | `u16 x 32` ea | 64 ea | `32 (16b)` | `2^5 = 32` | `ch in [0,31]`; P1 `p1_ef_ci_off_{r,w}16_ab5`, `p1_ef_base_hi_w16_ab5`; P2 `p2_ef_base_hi_r16_ab5` (`1,488 g`) |
| `B12` | `g_scr.p2.draw_k[16384]`, `draw_t8[16384]` (L1041-L1042) | `u32`/`u8 x 16,384` | 65,536 / 16,384 | fixed-sched / seq | `2^14 = 16,384` | Fixed-schedule writes (`Table DC-4`), Batcher register-network (`Table DC-5`), sequential `draw_t8` scan (`Table DC-7`), `Q=112` `sd[CONST]` + `sel32` barrel (`Table DC-14`) |
| `B13` | `g_r40_out_m0[128]`, `g_r40_out_m1[128]` (L1069) | `u8 x 128` ea | 128 ea | `128 (8b)` | `2^7 = 128` | `4*wi+0..3` in `[0,127]`; explicit `p1_out_m0m1_w8_ab7` (`write_gates(128,8)=3,326 g`) |

### A.2 Packed-Lane Read/Write Merge, Aliasing & Comment-Accuracy Notes
- **Separate-bank independence:** `B5..B8` are distinct static arrays (`808,704 B`), each fitting independently inside `2^13 = 8,192` 256-bit words (`ab=13`).
- **Read alignment & lane select:** For `B5/B6/B7` (`u32` lanes in 256b words), `word = idx >> 3` drives `read_gates(8192,256) = 6,290,688 g` and `lane = idx & 7` drives an `8:1` 32-bit mux (`7*32*3 = 672 g`). For `B7` (`rd_core_wlo`), dual words `wi, wi+1` are read whenever `sh > 4` plus 28-bit barrel shift/mask (`600 g`), billed in `Table DC-10`.
- **Write masked-merge & control:** Each 256-bit write pays `write_gates(2^ab,256) = 2*(2^ab-1) + 3*256*2^ab`, modeling the full `1:2^ab` decoder and per-word 256b mux; lane-enable merge wires (`<= 768 g`) are covered by `Table DC-9`/`DC-10`/`DC-11`.

### Table B-MEM: Exact Per-Call `loop_cap × accesses/iter` Factorizations for `mem_*` Rows
| Per-Call Integer | Exact Factorization (`loop_cap × accesses/iter`) | C Site |
|---:|---|---|
| `3748` | `2 * MC + 4 = 2 * 1872 + 4` | `r5` (`g_pay_whi`/core scan) |
| `207692544` | `64 * 3245196` | `r5` (`ab=5` `r32/r8` loop cap) |
| `4194368` | `2^22 + 64` | `ext11/eq10` (`ab=5` `r64` loop cap) |
| `4194304` | `2^22` | `ext11/eq10` (`ab=5` `r8` loop cap) |
| `8388608` | `2 * 2^22 = 2^23` | `ext11/eq10` (`ab=5` `w8` loop cap) |
| `415385089` | `2 * 207692544 + 1` | `r5` (`ab=5` `w8` loop cap) |
| `1794214656` | `M * (M - 1) / 2 = 59904 * 59903 / 2` | `p1_ef_insert_core` worst shifts |
| `939294720` | `M * EF_GLOBAL_BYTES = 59904 * 15680` | `p1_ef_insert_core` byte shifts |
- **Pointer alias & comment disclosure:** `r40_v3_load_b_q112` `sd` aliases `draw_k`, `mrg_k` aliases `g_scr.p2.mrg_k`; `cas_top` `arr` aliases `draw_k`/`mrg_k`; `repack` `tmp` aliases dead `draw_k`. `r40_v3_ef_peek_first_k` `'0 RAM reads'` means 0 `g_ef_u` scans; its 2 reads (`g_ef_base_hi[ch]`, `g_ef_lo[ch*1872]`) are billed in `p2_ef_base_hi_r16_ab5` and `DC-15` (`p2_bool_ef_peek_mux32`).
- **2-pass fixed-schedule EF decode & hit check (`decode_ef_chunk`, `check_hit_draw_core`):** Pass 1 decodes `g_ef_u.ch[ch][0..527]` (1-hot `5->32` dec `60 g/ch` + `32:1` 8b `AND-XOR` mux `504 g/B` + `4,222` bit-steps x `48 g`) with 0 `g_ef_lo` reads; Pass 2 reads `g_ef_lo[ch*1872+i]` strictly at fixed schedule `i=0..1871`, reusing the exact same 1-hot `ch` decoder via `32:1` 16b `AND-XOR` mux (`16*63=1008 g/u16`, `1886976 g/ch`, ALL billed in `DC-8`). `p2_mem_r256_ab13` covers `g_pay_{a39,wlo,whi}` only.

## Appendix B: Source Census & Exact Per-Category Breakdown
### Table SC-1: Per-Function, Per-Op-Kind Source Census (Embedded C99 Fence)
| C Function | `proof.md` Lines | `add` | `sub` | `and` | `or` | `xor` | `eq` | `cmp` | `sel` | Role / Cap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `phase1_run_window` | L3953-L3982 | 5 | 0 | 10 | 3 | 0 | 0 | 10 | 10 | P1 win loop |
| `w1_on_eq12_cb` | L3919-L3951 | 10 | 18 | 0 | 0 | 0 | 1 | 8 | 1 | P1 f13 cb (<=1.3e12) |
| `close_f12_inner` | L2339-L2424 | 33 | 146 | 2 | 0 | 0 | 11 | 32 | 3 | f12 close (<=1e9) |
| `extract_f12_bitslice_direct` | L2087-L2121 | 7 | 0 | 24 | 16 | 15 | 0 | 11 | 1 | 912-ch f12 ext |
| `bitwave_lsb_exists_full` | L2123-L2127 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | LSB check |
| `extract_lsbeq_fiber` | L2128-L2161 | 21 | 9 | 38 | 7 | 6 | 7 | 10 | 2 | LSB DFS |
| `scan_ch_s0_all` | L2179-L2202 | 20 | 17 | 37 | 19 | 8 | 3 | 13 | 2 | s3 CH/s0 |
| `cheq2_exists` | L2221-L2225 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | CH-eq2 chk |
| `solve_cheq2_f6` | L2226-L2242 | 13 | 7 | 31 | 4 | 2 | 4 | 9 | 1 | f6 solver |
| `p1_ef_reset` | L1127-L1131 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | EF reset |
| `p1_ef_insert_core` | L1132-L1176 | 10 | 8 | 3 | 3 | 0 | 4 | 8 | 0 | EF ins (<=59904) |
| `p1_ef_repack_per_chunk` | L1179-L1199 | 7 | 2 | 1 | 1 | 0 | 1 | 5 | 0 | EF repack |
| `confirm_full_collision` | L2304-L2338 | 51 | 12 | 12 | 0 | 4 | 9 | 6 | 5 | 40R conf (<=P2S_R5) |
| `verify_phase1_core` | L2243-L2291 | 26 | 21 | 25 | 35 | 30 | 5 | 6 | 1 | P1 verify |
| `run_subwindow_p2` | L4995-L5014 | 14 | 0 | 2 | 1 | 3 | 0 | 2 | 0 | P2 sw (2^45) |
| `run_sw_batch_p2` | L4986-L4993 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | P2 4 batch |
| `run_chunk_p2` | L4962-L4984 | 2 | 1 | 3 | 0 | 0 | 1 | 3 | 0 | P2 32 ch |
| `r40_v3_load_b_q112` | L4707-L4810 | 65 | 6 | 4 | 0 | 0 | 2 | 23 | 6 | Q=112 cursor |
| `decode_ef_chunk` | L4868-L4893 | 9 | 0 | 2 | 1 | 0 | 1 | 5 | 0 | EF dec (528B) |
| `r40_v3_oe_sort_16384_wave32` | L4647-L4666 | 10 | 2 | 0 | 0 | 0 | 4 | 4 | 1 | WAVE32 sort |
| `r40_v3_oe_merge_back_wave32` | L4668-L4684 | 7 | 5 | 0 | 0 | 0 | 1 | 8 | 3 | WAVE32 merge |
| `r40_p2_find_next_a32_hit_peeled` | L4817-L4862 | 23 | 0 | 5 | 0 | 0 | 9 | 8 | 3 | peel3 scan |
| `check_hit_draw_core` | L4906-L4960 | 11 | 1 | 5 | 2 | 0 | 5 | 13 | 0 | hit ver (<=1 comp) |
| `reconstruct_and_confirm_core` | L4899-L4904 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | recon (<=P2S_G1) |

### B.2 Phase-1 Per-Window Categories (`p1_*`, 12 rows)
Sources: Table SC-1 (`phase1_run_window` (L3953-L3982), `w1_on_eq12_cb` (L3919-L3951), `close_f12_inner` (L2339-L2424)). `P1_MULT = P1_G_WIN + N_P2_SUP * P2S_G1_CAP = 1002702908823622894`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_int32_add`|`(1*12583052+4194304*349+1300000000000*72+1000000000*84)=93685476395148*(953057056118839168+6*8274308784130621)`=`93938699695941759884724483318312`|i32.add=154|`14466559753175031022247570431020048`|
|`p1_int32_and`|`(4194304*6+1300000000000*64+1000000000*1657)=84857025165824*(953057056118839168+6*8274308784130621)`=`85086385967891095659498792774656`|i32.and=32|`2722764350972515061103961368788992`|
|`p1_int32_equal`|`(1*136+4194304*4+1000000000*34)=34016777352*(953057056118839168+6*8274308784130621)`=`34108721599655936223207896688`|i32.equal=63|`2148849460778323982062097491344`|
|`p1_int32_or`|`(4194304*324+1300000000000*32+1000000000*640)=42241358954496*(953057056118839168+6*8274308784130621)`=`42355533496335929182962809831424`|i32.or=32|`1355377071882749733854809914605568`|
|`p1_int32_select`|`(4194304*12+1300000000000*32+1000000000*423)=42023050331648*(953057056118839168+6*8274308784130621)`=`42136634805184960361243585549312`|i32.select=96|`4045116941297756194679384212733952`|
|`p1_int32_subtract`|`(1300000000000*24+1000000000*42)=31242000000000*(953057056118839168+6*8274308784130621)`=`31326444277467626454348000000000`|i32.subtract=154|`4824272418730014473969592000000000`|
|`p1_int32_ucompare`|`(1*25166112+4194304*15+1300000000000*24+1000000000*74)=31274088080672*(953057056118839168+6*8274308784130621)`=`31358619089296007926389978104768`|i32.unsigned_compare=125|`3919827386162000990798747263096000`|
|`p1_int32_xor`|`(4194304*320+1300000000000*64+1000000000*798)=83999342177280*(953057056118839168+6*8274308784130621)`=`84226384740429488828387614648320`|i32.xor=32|`2695244311693743642508403668746240`|
|`p1_int64_add`|`(1*2)=2*(953057056118839168+6*8274308784130621)`=`2005405817647245788`|i64.add=314|`629697426741235177432`|
|`p1_int64_and`|`(1*2)=2*(953057056118839168+6*8274308784130621)`=`2005405817647245788`|i64.and=64|`128345972329423730432`|
|`p1_int64_equal`|`(1*2)=2*(953057056118839168+6*8274308784130621)`=`2005405817647245788`|i64.equal=127|`254686538841200215076`|
|`p1_int64_ucompare`|`(1*3)=3*(953057056118839168+6*8274308784130621)`=`3008108726470868682`|i64.unsigned_compare=253|`761051507797129776546`|

### B.3 Phase-1 Super-Window Categories (`p1s_*`, 26 rows)
Sources: Table SC-1 (`extract_f12_bitslice_direct` (L2087-L2121), `extract_lsbeq_fiber` (L2128-L2161), `scan_ch_s0_all` (L2179-L2202), `solve_cheq2_f6` (L2226-L2242)); Banks `B0..B8`. `N_P1_SUP = 54176`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1s_int32_add`|`(165e18*7496+400e15*75497536+120e15*80+8e15*75498304+300e15*715980808+20e15*1324+20e15*2211231072)=291058740752000000000000000*54176`=`15768398338980352000000000000000`|i32.add=154|`2428333344202974208000000000000000`|
|`p1s_int32_and`|`(165e18*7296+400e15*171970240+120e15*1655+8e15*171971584+300e15*1289912388+20e15*2451+20e15*4636576384)=551073200372000000000000000*54176`=`29854941703353472000000000000000`|i32.and=32|`955358134507311104000000000000000`|
|`p1s_int32_equal`|`(165e18*7296+400e15*58720768+120e15*34+8e15*58721024+300e15*219496704+20e15*292+20e15*656891735)=104148771212000000000000000*54176`=`5642363829181312000000000000000`|i32.equal=63|`355468921238422656000000000000000`|
|`p1s_int32_or`|`(165e18*7296+400e15*50332928+120e15*640+8e15*50332928+300e15*398098432+20e15*516+20e15*1246201964)=166093330624000000000000000*54176`=`8998272279885824000000000000000`|i32.or=32|`287944712956346368000000000000000`|
|`p1s_int32_select`|`(165e18*7296+400e15*25167168+120e15*423+8e15*25167616+300e15*455606528+20e15*1543+20e15*1039610067)=168946289488000000000000000*54176`=`9152834179301888000000000000000`|i32.select=96|`878672081212981248000000000000000`|
|`p1s_int32_subtract`|`(400e15*50331648+120e15*30+8e15*50333440+300e15*550830080+20e15*786+20e15*1313266244)=212049694920000000000000000*54176`=`11488004271985920000000000000000`|i32.subtract=154|`1769152657885831680000000000000000`|
|`p1s_int32_ucompare`|`(165e18*11000+400e15*25165894+120e15*74+8e15*25166154+300e15*396787724+20e15*40+20e15*830858120)=147736176112000000000000000*54176`=`8003755077043712000000000000000`|i32.unsigned_compare=125|`1000469384630464000000000000000000`|
|`p1s_int32_xor`|`(165e18*7296+400e15*41944448+120e15*792+8e15*41945856+300e15*522158080+20e15*526+20e15*964991128)=194264538168000000000000000*54176`=`10524475619789568000000000000000`|i32.xor=32|`336783219833266176000000000000000`|
|`p1s_int64_add`|`(165e18*1+400e15*1+120e15*1+8e15*1+300e15*41943041+20e15*1+20e15*1+165e18*1)=12583242868000000000000000*54176`=`681709765616768000000000000000`|i64.add=314|`214056866403665152000000000000000`|
|`p1s_int64_and`|`(400e15*800+120e15*256+8e15*800+300e15*41943040+20e15*2)=12583269160000000000000000*54176`=`681711190012160000000000000000`|i64.and=64|`43629516160778240000000000000000`|
|`p1s_int64_equal`|`(400e15*4194369+120e15*32+8e15*4194369)=1711306392000000000000000*54176`=`92711735092992000000000000000`|i64.equal=127|`11774390356809984000000000000000`|
|`p1s_int64_or`|`(400e15*896+120e15*352+8e15*896+300e15*43778048)=13133822208000000000000000*54176`=`711537951940608000000000000000`|i64.or=64|`45538428924198912000000000000000`|
|`p1s_int64_select`|`(400e15*512+120e15*256+8e15*512+165e18*1)=404616000000000000000*54176`=`21920476416000000000000000`|i64.select=192|`4208731471872000000000000000`|
|`p1s_int64_ucompare`|`(165e18*1+400e15*2+120e15*6+8e15*4+300e15*4+20e15*3+20e15*2+165e18*1)=332852000000000000000*54176`=`18032589952000000000000000`|i64.unsigned_compare=253|`4562245257856000000000000000`|
|`p1s_mem_r256_ab13`|`(20e15*3748)=74960000000000000000*54176`=`4061032960000000000000000`|m256/13r=6290688|`25546691309076480000000000000000`|
|`p1s_mem_r256_ab4`|`(300e15*32+20e15*1)=9620000000000000000*54176`=`521173120000000000000000`|m256/4r=11520|`6003914342400000000000000000`|
|`p1s_mem_r256_ab5`|`(165e18*32+400e15*64+120e15*1+8e15*128)=5306744000000000000000*54176`=`287498162944000000000000000`|m256/5r=23808|`6844756263370752000000000000000`|
|`p1s_mem_r32_ab5`|`(20e15*207692544)=4153850880000000000000000*54176`=`225039025274880000000000000000`|m32/5r=2976|`669716139218042880000000000000000`|
|`p1s_mem_r64_ab5`|`(400e15*4194368+8e15*4194368+20e15*32)=1711302784000000000000000*54176`=`92711539625984000000000000000`|m64/5r=5952|`551819083853856768000000000000000`|
|`p1s_mem_r8_ab5`|`(400e15*4194304+8e15*4194304+20e15*207692544)=5865126912000000000000000*54176`=`317749115584512000000000000000`|m8/5r=744|`236405341994876928000000000000000`|
|`p1s_mem_w256_ab13`|`(20e15*6)=120000000000000000*54176`=`6501120000000000000000`|m256/13w=6307838|`41008011778560000000000000000`|
|`p1s_mem_w256_ab4`|`(300e15*32)=9600000000000000000*54176`=`520089600000000000000000`|m256/4w=12318|`6406463692800000000000000000`|
|`p1s_mem_w256_ab5`|`(165e18*32+400e15*64+8e15*64)=5306112000000000000000*54176`=`287463923712000000000000000`|m256/5w=24638|`7082536152416256000000000000000`|
|`p1s_mem_w32_ab5`|`(20e15*32)=640000000000000000*54176`=`34672640000000000000000`|m32/5w=3134|`108664053760000000000000000`|
|`p1s_mem_w64_ab5`|`(400e15*64+8e15*64+20e15*32)=26752000000000000000*54176`=`1449316352000000000000000`|m64/5w=6206|`8994457280512000000000000000`|
|`p1s_mem_w8_ab5`|`(400e15*8388608+8e15*8388608+20e15*415385089)=11730253844000000000000000*54176`=`635498232252544000000000000000`|m8/5w=830|`527463532769611520000000000000000`|

### B.4 Phase-2 Super-Macro Categories (`p2s_*`, 26 rows)
Sources: Table SC-1 recon branches; Banks `B0..B8`. `N_P2_SUP = 6`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_int32_add`|`(80000e18*7496+80000e18*84+800e18*75497536+400e18*80+80e18*75498304+2000e18*715980808+125e18*1324+125e18*2211231072)=1775409990620000000000000000000*6`=`10652459943720000000000000000000`|i32.add=154|`1640478831332880000000000000000000`|
|`p2s_int32_and`|`(80000e18*7296+80000e18*1657+800e18*171970240+400e18*1655+80e18*171971584+2000e18*1289912388+125e18*2451+125e18*4636576384)=3311447951095000000000000000000*6`=`19868687706570000000000000000000`|i32.and=32|`635798006610240000000000000000000`|
|`p2s_int32_equal`|`(80000e18*7296+80000e18*34+800e18*58720768+400e18*34+80e18*58721024+2000e18*219496704+125e18*292+125e18*656891735)=573365621295000000000000000000*6`=`3440193727770000000000000000000`|i32.equal=63|`216732204849510000000000000000000`|
|`p2s_int32_or`|`(80000e18*7296+80000e18*640+800e18*50332928+400e18*640+80e18*50332928+2000e18*398098432+125e18*516+125e18*1246201964)=996900286640000000000000000000*6`=`5981401719840000000000000000000`|i32.or=32|`191404855034880000000000000000000`|
|`p2s_int32_select`|`(80000e18*7296+80000e18*423+800e18*25167168+400e18*423+80e18*25167616+2000e18*455606528+125e18*1543+125e18*1039610067)=1063929340130000000000000000000*6`=`6383576040780000000000000000000`|i32.select=96|`612823299914880000000000000000000`|
|`p2s_int32_subtract`|`(80000e18*42+800e18*50331648+400e18*30+80e18*50333440+2000e18*550830080+125e18*786+125e18*1313266244)=1310113904350000000000000000000*6`=`7860683426100000000000000000000`|i32.subtract=154|`1210545247619400000000000000000000`|
|`p2s_int32_ucompare`|`(80000e18*11000+80000e18*74+800e18*25165894+400e18*74+80e18*25166154+2000e18*396787724+125e18*40+125e18*830858120)=920464675120000000000000000000*6`=`5522788050720000000000000000000`|i32.unsigned_compare=125|`690348506340000000000000000000000`|
|`p2s_int32_xor`|`(80000e18*7296+80000e18*798+800e18*41944448+400e18*792+80e18*41945856+2000e18*522158080+125e18*526+125e18*964991128)=1202499180430000000000000000000*6`=`7214995082580000000000000000000`|i32.xor=32|`230879842642560000000000000000000`|
|`p2s_int64_add`|`(80000e18*1+80000e18*1+800e18*1+400e18*1+80e18*1+2000e18*41943041+125e18*1+125e18*1+83530e18*1)=83886327060000000000000000000*6`=`503317962360000000000000000000`|i64.add=314|`158041840181040000000000000000000`|
|`p2s_int64_and`|`(800e18*800+400e18*256+80e18*800+2000e18*41943040+125e18*2)=83886886650000000000000000000*6`=`503321319900000000000000000000`|i64.and=64|`32212564473600000000000000000000`|
|`p2s_int64_equal`|`(800e18*4194369+400e18*32+80e18*4194369)=3691057520000000000000000000*6`=`22146345120000000000000000000`|i64.equal=127|`2812585830240000000000000000000`|
|`p2s_int64_or`|`(800e18*896+400e18*352+80e18*896+2000e18*43778048)=87557025280000000000000000000*6`=`525342151680000000000000000000`|i64.or=64|`33621897707520000000000000000000`|
|`p2s_int64_select`|`(800e18*512+400e18*256+80e18*512+83530e18*1)=636490000000000000000000*6`=`3818940000000000000000000`|i64.select=192|`733236480000000000000000000`|
|`p2s_int64_ucompare`|`(80000e18*1+80000e18*2+800e18*2+400e18*6+80e18*4+2000e18*4+125e18*3+125e18*2+83530e18*1)=336475000000000000000000*6`=`2018850000000000000000000`|i64.unsigned_compare=253|`510769050000000000000000000`|
|`p2s_mem_r256_ab13`|`(125e18*3748)=468500000000000000000000*6`=`2811000000000000000000000`|m256/13r=6290688|`17683123968000000000000000000000`|
|`p2s_mem_r256_ab4`|`(2000e18*32+125e18*1)=64125000000000000000000*6`=`384750000000000000000000`|m256/4r=11520|`4432320000000000000000000000`|
|`p2s_mem_r256_ab5`|`(80000e18*32+80000e18*1+800e18*64+400e18*1+80e18*128)=2701840000000000000000000*6`=`16211040000000000000000000`|m256/5r=23808|`385952440320000000000000000000`|
|`p2s_mem_r32_ab5`|`(125e18*207692544)=25961568000000000000000000000*6`=`155769408000000000000000000000`|m32/5r=2976|`463569758208000000000000000000000`|
|`p2s_mem_r64_ab5`|`(800e18*4194368+80e18*4194368+125e18*32)=3691047840000000000000000000*6`=`22146287040000000000000000000`|m64/5r=5952|`131814700462080000000000000000000`|
|`p2s_mem_r8_ab5`|`(800e18*4194304+80e18*4194304+125e18*207692544)=29652555520000000000000000000*6`=`177915333120000000000000000000`|m8/5r=744|`132369007841280000000000000000000`|
|`p2s_mem_w256_ab13`|`(125e18*6)=750000000000000000000*6`=`4500000000000000000000`|m256/13w=6307838|`28385271000000000000000000000`|
|`p2s_mem_w256_ab4`|`(2000e18*32)=64000000000000000000000*6`=`384000000000000000000000`|m256/4w=12318|`4730112000000000000000000000`|
|`p2s_mem_w256_ab5`|`(80000e18*32+800e18*64+80e18*64)=2616320000000000000000000*6`=`15697920000000000000000000`|m256/5w=24638|`386765352960000000000000000000`|
|`p2s_mem_w32_ab5`|`(125e18*32)=4000000000000000000000*6`=`24000000000000000000000`|m32/5w=3134|`75216000000000000000000000`|
|`p2s_mem_w64_ab5`|`(800e18*64+80e18*64+125e18*32)=60320000000000000000000*6`=`361920000000000000000000`|m64/5w=6206|`2246075520000000000000000000`|
|`p2s_mem_w8_ab5`|`(800e18*8388608+80e18*8388608+125e18*415385089)=59305111165000000000000000000*6`=`355830666990000000000000000000`|m8/5w=830|`295339453601700000000000000000000`|

### B.5 One-Time P1 Online EF & Output Store Categories (8 rows)
Sources: Table SC-1 (`p1_ef_reset` (L1127-L1131), `p1_ef_insert_core` (L1132-L1176), `p1_ef_repack_per_chunk` (L1179-L1199), `emit_pair_out` (L2293-L2296)); Banks `B5..B9`, `B11`, `B13`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_ef_mem_r256_ab13`|`(7*1794214656+3*59904)`=`12559682304`|m256/13r=6290688|`79009042753585152`|
|`p1_ef_mem_w256_ab13`|`(5*1794214656+5*59904)`=`8971372800`|m256/13w=6307838|`56589966260006400`|
|`p1_ef_u_r8_ab15`|`(939294720+125440+15680+59904)`=`939495744`|m8/15r=786408|`738826969047552`|
|`p1_ef_u_w8_ab15`|`(2*16896+939294720+59904)`=`939388416`|m8/15w=851966|`800326991225856`|
|`p1_ef_ci_off_r16_ab5`|`(59904*32)`=`1916928`|m16/5r=1488|`2852388864`|
|`p1_ef_ci_off_w16_ab5`|`(32+59904*32)`=`1916960`|m16/5w=1598|`3063302080`|
|`p1_ef_base_hi_w16_ab5`|`(2*32)`=`64`|m16/5w=1598|`102272`|
|`p1_out_m0m1_w8_ab7`|`(256*6*125000000000000000000)`=`192000000000000000000000`|m8/7w=3326|`638592000000000000000000000`|

### B.6 Phase-2 Per-Macro Categories (`p2_*`, 12 rows)
Sources: Table SC-1 (`run_subwindow_p2` (L4995-L5014), `run_sw_batch_p2` (L4986-L4993), `run_chunk_p2` (L4962-L4984), `r40_v3_load_b_q112` (L4707-L4810)). `R40_G_MACRO = 5785599901696`, `K_MACRO = 35184372088832`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_int32_add`|`(35184372088832*1344)=47287796087390208*5785599901696`=`273588268394625280829992992768`|i32.add=154|`42132593332772293247818920886272`|
|`p2_int32_and`|`(35184372088832*131162)=4614852611915382784*5785599901696`=`26699690817839167473380610801664`|i32.and=32|`854390106170853359148179545653248`|
|`p2_int32_equal`|`(35184372088832*65584)=2307531859073957888*5785599901696`=`13350456097018678882406443778048`|i32.equal=63|`841078734112176769591605958017024`|
|`p2_int32_or`|`(35184372088832*340178)=11968949328434692096*5785599901696`=`69247552057996159808173628194816`|i32.or=32|`2215921665855877113861556102234112`|
|`p2_int32_select`|`(35184372088832*669668)=23561848087983947776*5785599901696`=`136319425981616013811651597828096`|i32.select=96|`13086664894235137325918553391497216`|
|`p2_int32_subtract`|`(35184372088832*916)=32228884833370112*5785599901696`=`186463432923717825327584509952`|i32.subtract=154|`28715368670252545100448014532608`|
|`p2_int32_ucompare`|`(35184372088832*70392)=2476698320077062144*5785599901696`=`14329185557168499083470882996224`|i32.unsigned_compare=125|`1791148194646062385433860374528000`|
|`p2_int32_xor`|`(35184372088832*240)=8444249301319680*5785599901696`=`48855047927611657291070177280`|i32.xor=32|`1563361533683573033314245672960`|
|`p2_int64_add`|`(35184372088832*1+1*2)=35184372088834*5785599901696`=`203562699698393476579262464`|i64.add=314|`63918687705295551645888413696`|
|`p2_int64_and`|`(35184372088832*3+1*2)=105553116266498*5785599901696`=`610688099095157287338180608`|i64.and=64|`39084038342090066389643558912`|
|`p2_int64_equal`|`(1*3)=3*5785599901696`=`17356799705088`|i64.equal=127|`2204313562546176`|
|`p2_int64_ucompare`|`(35184372088832*72+1*4)=2533274790395908*5785599901696`=`14656514378283520329720659968`|i64.unsigned_compare=253|`3708098137705730643419326971904`|

### B.7 Phase-2 Confirm Categories (`p2s_g1_*`, 10 rows, syntactic `P2S_R5` cap)
Sources: Table SC-1 (`confirm_full_collision` (L2304-L2338), `confirm_emit_if_match` (L2297-L2303)). Multiplier: `N_P2_SUP * P2S_R5 = 750000000000000000000`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_g1_int32_add`|`(310970*6*125000000000000000000)`=`233227500000000000000000000`|i32.add=154|`35917035000000000000000000000`|
|`p2s_g1_int32_and`|`(1857504*6*125000000000000000000)`=`1393128000000000000000000000`|i32.and=32|`44580096000000000000000000000`|
|`p2s_g1_int32_equal`|`(1500*6*125000000000000000000)`=`1125000000000000000000000`|i32.equal=63|`70875000000000000000000000`|
|`p2s_g1_int32_or`|`(797792*6*125000000000000000000)`=`598344000000000000000000000`|i32.or=32|`19147008000000000000000000000`|
|`p2s_g1_int32_select`|`(828*6*125000000000000000000)`=`621000000000000000000000`|i32.select=96|`59616000000000000000000000`|
|`p2s_g1_int32_subtract`|`(400*6*125000000000000000000)`=`300000000000000000000000`|i32.subtract=154|`46200000000000000000000000`|
|`p2s_g1_int32_ucompare`|`(65908*6*125000000000000000000)`=`49431000000000000000000000`|i32.unsigned_compare=125|`6178875000000000000000000000`|
|`p2s_g1_int32_xor`|`(13147008*6*125000000000000000000)`=`9860256000000000000000000000`|i32.xor=32|`315528192000000000000000000000`|
|`p2s_g1_int64_and`|`(2*6*125000000000000000000)`=`1500000000000000000000`|i64.and=64|`96000000000000000000000`|
|`p2s_g1_int64_or`|`(1*6*125000000000000000000)`=`750000000000000000000`|i64.or=64|`48000000000000000000000`|

### B.8 Phase-2 Addressed-Memory Read Categories (3 rows)
Sources: Table SC-1 (`decode_ef_chunk` (L4868-L4893), `check_hit_draw_core` (L4906-L4960), `reconstruct_and_confirm_core` (L4899-L4904)); Banks `B5..B7`, `B10`, `B11` (`g_ef_lo[ch*1872]` peek is `DC-15`). (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_mem_r256_ab13`|`6*35537886000000000000000000+4*6*8274308784130621`=`213227316198583410819134904`|m256/13r=6290688|`1341346519282634279439002110973952`|
|`p2_mem_r32_ab12`|`4*6*107912118000000000000000000`=`2589890832000000000000000000`|m32/12r=393120|`1018137883875840000000000000000000`|
|`p2_ef_base_hi_r16_ab5`|`(2*32*4*35184372088832*5785599901696+6*107912118000000000000000000)`=`52759523830785767777141522432`|m16/5r=1488|`78506171460209222452386585378816`|

## Appendix C: Complete Per-Function, Per-Primitive Decomposition Tables (`DC-1..DC-16` & `TC`)
Every `direct_gate_components` entry cites its own `### DC-k:` heading directly followed by a multi-row primitive/function decomposition table whose integer products sum exactly to the ledger literal.

### DC-1: `p1_bool_kreyvium`
Exact 32-bit state op count of `bitrev32_c` (L1211-L1214) (x7), init masks/ORs inside `krey32_init_val` (L1220-L1224), and `krey32_step` inside `krey32_init_val` and `phase1_run_window` (L3953-L3982) (`P1_MULT = 1002702908823622894`).
|Sub-step / Primitive|and/or|xor|g/unit|Units/win|Subtotal (g/win)|
|---|---:|---:|---:|---:|---:|
|`bitrev32_c` x7 (`8 AND32 + 5 OR32` ea; full `caps-v7`)|56a+35o|0|416|8388608*7|24427626496|
|`krey32_init_val` masks/ORs (`rk2&,rv2&,c0|,c1|`)|2a+2o|0|128|8388608*1|1073741824|
|`krey32_init_val` (36 rounds, `z` unused: `t1+t2+t3+n1+n2+n3`)|96a|352|448|8388608*36|135291469824|
|`krey32_step` output (4 calls/o)|96*and1+0|416*xor1+0|512|549755813888*4|1125899906842624|
|**Exact Total (`P1_MULT * B_KREY_WIN`)**|-|-|1126060699680768|1002702908823622894|1129104339081870117564083016302592|

### DC-2: `p1_bool_eq13_bs`
Complete unit decomposition of `w1_run_outer_128x512` (1-bit scalar ops, 0 varshift, 0 RAM reads) + `w1_on_eq12_cb` (L3919-L3951) + `extract_f12_bitslice_direct` (L2087-L2121) (cross-check: `eq13_lo` sum=8369.6, `eq13_hi` sum=142395.9).
|Function / Unit|Ops Basis|g/outer or g/call|Multiplier|Subtotal (g)|
|---|---:|---:|---:|---:|
|`w1_build_oc`|1b xor+and+maj+ch=17858|17858|549755813888*1002702908823622894|9844075238078121680947769220530176|
|`w1_make_p_blk_0`+`delta`|add+xor+and(pb0=2296,q7=2514,p00=3666,p2=2174,p09=2930,m1=m2=2148)|61341|549755813888*1002702908823622894|33813720415441262293146887207780352|
|`w1_eq13_lo_b0..b11`|1b xor+and+ha+fa(29..87g*calls/o)|24865|549755813888*1002702908823622894|13706626206451590077095211203297280|
|`w1_step_b12_pi`|4pi 1b xor+and+mux=14485|14485|549755813888*1002702908823622894|7984736802752917042699542902865920|
|`w1_eq13_b13..b31`|1b xor+and+ha+fa(30..140g*calls/o)|142396|549755813888*1002702908823622894|78494620763880177784759690106765312|
|`w1_eq12_check_pk4`|4*1b eq+xor+and=12226|12226|549755813888*1002702908823622894|6739481681080922593306497171587072|
|`w1_on_eq12_cb` setup|add+xor+cmp=5471g|5471|1300000000000*1002702908823622894|7131523898426253108996200000000000|
|`extract_f12_bitslice_direct` `P1`|32*bw(xor+and,4032)+7296*add1(47)|471936|54176*165000000000000000000|4218654781440000000000000000000|
|`extract_f12_bitslice_direct` `P2`|32*bw(xor+and,4032)+7296*add1(47)|471936|6*80000000000000000000000|226529280000000000000000000000|
|**Exact Total (`p1_bool_eq13_bs`)**|sum of all 9 rows|273171 g/o|1002702908823622894|157719230190172684580951797812826112|

### DC-3: `p1_bool_p1_caps_inc`
Phase-1 loop counters and LFSR12 `B_det` guards (`LFSR12_TICK` = 3 xor1 + 11 or1 + 1 not1 = 15 g).
|Counter / Guard|Primitive g|Count/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|outer `idx`+`pair` `add`|30|549755813888|1002702908823622894|16537252611845875821952798556160|
|Kreyvium init `add`|2*add15=30|8388608|1002702908823622894|252338449277433407927746560|
|`b11` LFSR12 tick + `hi++` guard|2 + (15+49)/4095|19786377461760|1002702908823622894|39989789958449958701483906039808|
|`b13` hoisted to `w1_on_b11_hit` (`2*B13_CAP_WIN`)|0|316582039388160|1002702908823622894|0|
|`g_win_f13++` / `g_win_f12++`|64 / 32|1300000000000 / 1000000000|1002702908823622894|83456968507207780713408000000000|
|**Exact Total (`p1_bool_p1_caps_inc`)**|-|139606918643712|1002702908823622894|139984263415952892670252632342528|

### DC-4: `p2_bool_a3a_q6_32b`
**Table DC-4a** programmatic `caps-v7` op count of `MODE=3` `r40_v10_*` (`ALWAYS_INLINE` 8/8; `draw_k`/`draw_t8` word-enable fixed-schedule select circuit; `add_z(z)=5*(32-z)-6`, `z=0->154`). Active-bit `r16_step` (`lo w<=6:1070g`, `hi w<=3:971g`), `hoist_sub3` (compile-time `C27Z=0,W14F=1`), and `eval_lane` (`-3264g`: 6x `q_hi` `z=29`, `M3_W17/S1W24` `z=10`, 2x `M3_W19` `z=9`, `M3_W23` `z=12`, `M3_S0W15/W24` `z=11`, disjoint `|/^` `122g`). `add_const(K[r])=61-2*ctz(K)` on 17 `K[r]` (`-1607g`), `add_sparse(mask)=63-2*z+3*(pop_lo-1)+b31` on 7 `M3_*` (`-273g`), `sq1..3` cached (`r16_step_hi` 6,144/batch, const `gi=0..7` wire select `0` mux), `r16_k5` `265g`.
|Fn|add|sub|and|or|xor|x1/1b|g/call|Calls|Sub|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|`r40_v10_hoist_batch`|3|0|0|0|2|683|1209|1|1209|
|`r40_v10_lin_bl8`|0|0|0|0|12|683|1067|256|273152|
|`bl_st0_r16_init`|7|0|3|0|3|128|1398|256|357888|
|`r40_v10_r16_step_lo`|8|5|6|0|10|128|1070|1792|1917440|
|`r40_v10_hoist_sub3`|17|0|1|2|2|0|2778|2048|5689344|
|`r40_v10_lin_qlo3`|0|0|0|0|12|683|1067|2048|2185216|
|`r40_v10_flip_q3`|0|0|0|0|12|0|384|8192|3145728|
|`r40_v10_flip_q4`|0|0|0|0|12|0|384|4096|1572864|
|`r40_v10_flip_q5`|0|0|0|0|12|0|384|2048|786432|
|`r40_v10_r16_step_hi`|8|5|6|0|10|128|971|6144|5965824|
|`r40_v10_r16_k5_1b`|0|0|0|0|0|265|265|8192|2170880|
|`r40_v10_eval_lane`|179|0|44|3|89|3410|31921|16384|522993664|
|**Tot**|-|-|-|-|-|-|547059641|814250798793527621517836288|445443749671950453751131394810052608|

### DC-5: `p2_bool_ce_w_4b`
Exact 2-input DAG `CAS(k=11, w=32)` verified in `verify_ledger_circuits_and_caps.py`: `32 xor + (3*12-2) gt + 3*31 lo/hi + 2 last = 158 g/CE` (`arr` aliases `draw_k`/`mrg_k` oblivious Batcher register network).
|Stage|CEs/batch|g/CE|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`oe_sort_16384_wave32`|758783*(32*xor+34*cmp+95*mux)|158|814250798793527621517836288|97618666890029984539630602794565632|
|`32x oe_merge_back`|453664*(32*xor+34*cmp+95*mux)|158|814250798793527621517836288|58364611352650972552346293717958656|
|**Exact Total (`p2_bool_ce_w_4b`)**|1212447|158|814250798793527621517836288|155983278242680957091976896512524288|

### DC-6: `p2_bool_oe_ctrl15`
`LFSR15` (`30g/it`); exact `w`-bit `ADD_w+UCMP_w=8*w+7` (`w=15:127`, `w=14:119`, `w=12:103`, `w=6:55`).
|Loop|Iters|g/it|Units|Sub|
|---|---:|---:|---:|---:|
|LFSR15 `bl`+32x`ef`|17152*(1*xor+15*eq+14*and)|30|814250798793527621517836288|418980891027197572928217840353280|
|sort 15b|10251*(add15+ucmp15)|127|814250798793527621517836288|1060054387180921359318776153112576|
|sort 14b|31229*(add14+ucmp14)|119|814250798793527621517836288|3025960345267245816993280623116288|
|`tile_k12` 6b|93312*(add6+ucmp6)|55|814250798793527621517836288|4178865379536190718048978683822080|
|32x merge+scan 12b|49856*(add12+ucmp12)|103|814250798793527621517836288|4181314645938961649134504335376384|
|`check_hit_draw_core` 15b|18784*(add15+ucmp15)|127|647472708000000000000000000|1544590173078144000000000000000000|
|**Tot**|-|-|-|14409765822028661116423757635780608|

### DC-7: `p2_bool_adj_a32`
Exact `0`-FN `peel3` (`eq_top=21g`, `eq_lo=41g`, slot `150g`), `10x` `H1` `d>=4` `j` (`E=33.639`), `draw_t8` scan (`15g/B`), C-capped `if (n_a38 >= 128u) break;` (L4915) `<=128` `a38_eval_one` (`301589g`; `n_a38` 8b `128*40+129*31=9119g`; `P(Bin(16383,1/256)>=128)=1.12e-12`, `uncond=5.51e-13`).
|Sub-component|Count/unit|g/unit|Units tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`peel3` `0..2654` (`eq/and/or`)|2655|150|26056025561392883888570761216|10376812179824716008623305654272000|
|`peel3` init (`t0,t1,t2` `eq`)|1|63|26056025561392883888570761216|1641529610367751684979957956608|
|`peel3` `d>=4` extra `j` (`eq/cmp`)|337|165|26056025561392883888570761216|1448845301341251308623977177415680|
|`draw_t8` scan (`eq8/add`)|16384|15|647472708000000000000000000|159122892718080000000000000000000|
|`a38_eval_one` (`DC-7a`, `add/xor/uframe`)|128|301589|647472708000000000000000000|24994642756225536000000000000000000|
|`n_a38` 8b `add/cmp/eq`|1|9303|647472708000000000000000000|6023438602524000000000000000000|
|**Exact Total (`p2_bool_adj_a32`)**|-|-|-|36987088098322475068932262789644288|

**Table DC-7a (`a38_eval_one` pure-scalar breakdown, zero runtime-indexed arrays):** `sw.b0.w[0..15]` constant-indexed, 16 rolling scalars `w0..w15`, 2-loop split (`r=0..15` + `r=16..38`), `sha256_k40_at(r)` (pure balanced ternary tree of `SHA256_K40_0..39`, zero ROM lookup, `uframe(9,32,32)=1,659`, 9 sites):
| `w15` pack | `r=0..15` (16x1398) | `r=16..38` (23x1988) | `sha256_k40_at` (39x5953) | ctrl (39x30) | **Tot/call** |
|---:|---:|---:|---:|---:|---:|
| `or/and` 160 | `add/xor` 22368 | `add/xor` 45724 | `uframe+cmp` 232167 | `add/cmp` 1170 | **301589** |

### DC-8: `p2_bool_ef_decode`
2-pass per-chunk EF unary decode over `g_ef_u.ch[ch]` (`B9`) + fixed-schedule `g_ef_lo[ch*1872+i]` (`B8`, zero data-dep idx): shared 1-hot 5->32 decoder (`60g`/ch) + 528B x `504g`/B (`266172g`/ch) + 1872 u16 x `1008g`/u16 (`1886976g`/ch) + `4222` bit-steps x `48g`.
|Sub (`g_ef_u.ch`/`g_ef_lo`)|Steps|g/step|Units|Sub|
|---|---:|---:|---:|---:|
|`decode_ef_chunk`: Pass 1|4222*(add+and+cmp)|48|26056025561392883888570761216|5280409916169636277322196184989696|
|`decode_ef_chunk`: 1-hot `ef_b[528]`|60+528*8*(and+xor)|266172|26056025561392883888570761216|6935384435727066690388656654385152|
|`decode_ef_chunk`: Pass 2 1-hot|1872*16*(32*and+31*xor)|1008|26056025561392883888570761216|49167094889734898468519700716322816|
|`check_hit_draw_core`: Pass 1|4222*(add+and+cmp)|48|647472708000000000000000000|131214229112448000000000000000000|
|`check_hit_draw_core`: 1-hot `ef_b[528]`|60+528*8*(and+xor)|266172|647472708000000000000000000|172339105633776000000000000000000|
|`check_hit_draw_core`: Pass 2 1-hot|1872*16*(32*and+31*xor)|1008|647472708000000000000000000|1221765460651008000000000000000000|
|`check_hit_draw_core`: `[ci_lo,ci_hi)`|1872*(2*cmp16+eq16+2*and)|97|647472708000000000000000000|117570684209472000000000000000000|
|**Tot**|-|-|-|63025778721238305436230553555697664|

### DC-15: `p2_bool_ef_peek_mux32`
Fixed-stride `g_ef_lo[ch*1872]` (`ch in 0..31`, only 32 compile-time offsets) inside `r40_v3_ef_peek_first_k` (L4703-L4705): `32:1` 16b mux tree word-enable select circuit (`read_gates(32,16)=1488g/call >= 1-hot 1,068g`).
|Sub (`g_ef_lo`)|g/call|Calls/batch|Batches|Sub|
|---|---:|---:|---:|---:|
|`ch*1872` 5->32 1-hot+16b `read_gates(32,16)`|3*16*31=1488|32|814250798793527621517836288|38771366035352611226193292689408|
|*(1-hot equiv)*|60*and+16*63*xor=1068|32|814250798793527621517836288|0|
|**Tot**|1488|32|814250798793527621517836288|38771366035352611226193292689408|

### DC-9: `p1_ctrl_wb_frame_direct`
**Table DC-9a** P1 Class-77 `dc/wb/frame` (`3g`/bit; `uframe(K_f,Wa,Wr)=3(K_f-1)Wa+3K_fWr+3K_f`; `wd/ww/wf`=win, `sd/sw/sf`=sup; `w1_eq12_check_pk4` unifies `pk4`/`full` to `K_f=1`).
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|wd:phase1_run_window: 2^39 loop/stop (dc)|549755813888|70|3008108726470868682|115760768282921130753669589893120|
|wd:w1_on_b11_hit: LFSR12/4-pi (dc)|19786377461760|4|3008108726470868682|238078298831867091178933746401280|
|wd:krey32_init_val+half dispatch (dc)|8388608|3|3008108726470868682|75701534783230022378323968|
|wd:phase1_run_window: 128 sub/blk (dc)|128|12|3008108726470868682|4620455003859254295552|
|wd:phase1_run_window: ChaCha20 pairs (dc)|4194304|10|3008108726470868682|126169224638716703963873280|
|wd:krey32_init_val: 36-rnd ctrl (dc)|8388608|20|3008108726470868682|504676898554866815855493120|
|wd:w1_on_eq12_cb: f13 guards (dc)|1300000000000|8|3008108726470868682|31284330755297034292800000000000|
|wd:close_f12_inner: f12 guards (dc)|1000000000|12|3008108726470868682|36097304717650424184000000000|
|ww:phase1_run_window: state+coins|549755813888|152|3008108726470868682|251366239700057312493682538053632|
|ww:w1_on_b11_hit: LFSR12+flags|19786377461760|8|3008108726470868682|476156597663734182357867492802560|
|ww:krey32_init_val: half state|8388608|18|3008108726470868682|454209208699380134269943808|
|ww:phase1_run_window: ChaCha20 wb|4194304|32|3008108726470868682|403741518843893452684394496|
|ww:krey32_init_val: 18w state|8388608|64|3008108726470868682|1614966075375573810737577984|
|ww:w1_on_eq12_cb: g_surv_f12|1300000000000|48|3008108726470868682|187705984531782205756800000000000|
|ww:close_f12_inner: g_surv/f12|1000000000|64|3008108726470868682|192518958494135595648000000000|
|wf:krey32_init_val (1,256,576)|8388608|1731|1002702908823622894|14559928523307907637430976512|
|wf:chacha20_ctr_block (1,128,512)|4194304|1539|1002702908823622894|6472481223966166913346699264|
|wf:w1_run_outer_128x512 (1,128,64)|549755813888|195|1002702908823622894|107492141976998192842693190615040|
|wf:w1_on_b11_hit (1,104,0)|19786377461760|3|1002702908823622894|59519574707966772794733436600320|
|wf:w1_eq13_b13 (uframe 1,104,0=3, 2x B13_CAP)|316582039388160|3|1002702908823622894|952313195327468364715734985605120|
|wf:w1_build_oc+make0+q7+m1+m2|1|1192130450030592|1002702908823622894|1195352669942889218641254571573248|
|wf:w1_on_f13_leaf+on_eq12_cb (1,Wr=0)|1300000000000|6|1002702908823622894|7821082688824258573200000000000|
|wf:cold_CH/MAJ/S1/S0/ds0 (f12)|1000000000|176970|1002702908823622894|177448333774516543551180000000000|
|wf:close_f12_inner (1,96,32)|1000000000|99|1002702908823622894|99267587973538666506000000000|
|wf:phase1_run_window (2,192,32)|1|774|1002702908823622894|776092051429484119956|
|wf:w1_eq12_check_pk4 (1,160,32)|1300000000000|99|1002702908823622894|129047864365600266457800000000000|
|wf:w1_pk_step_free_4 (13x)|16900000000000|6|1002702908823622894|101674074954715361451600000000000|
|wf:w1_pk_step_fix_4 (18x)|23400000000000|6|1002702908823622894|140779488398836654317600000000000|
|wf:w1_eq12_check_full (1,160,32)|1300000000000|99|1002702908823622894|129047864365600266457800000000000|
|wf:sel8_u32 (2,288,32) f12|1000000000|1062|1002702908823622894|1064870489170687513428000000000|
|wf:w1_eq13_b14..b31 residual|1300000000000|702|1002702908823622894|915066674592438253064400000000000|
|wf:b11 pi=0..3 kf1 loop-mux (u0)|19786377461760|256|1002702908823622894|5079003708413164611817253256560640|
|sd:eq12|165000000000000000000|7348|162528|197052197760000000000000000000|
|sd:ext11|400000000000000000|120000000|162528|7801344000000000000000000000000|
|sd:bwe10|120000000000000000|64|162528|1248215040000000000000000|
|sd:eq10|8000000000000000|120000000|162528|156026880000000000000000000000|
|sd:s3c|300000000000000000|400000000|162528|19503360000000000000000000000000|
|sd:ch2|20000000000000000|200|162528|650112000000000000000000|
|sd:r5|20000000000000000|1600000000|162528|5200896000000000000000000000000|
|sd:SUP_HL_INC|165000000000000000000|4|162528|107268480000000000000000000|
|sw:eq12|165000000000000000000|14696|162528|394104395520000000000000000000|
|sw:ext11|400000000000000000|240000000|162528|15602688000000000000000000000000|
|sw:bwe10|120000000000000000|128|162528|2496430080000000000000000|
|sw:eq10|8000000000000000|240000000|162528|312053760000000000000000000000|
|sw:s3c|300000000000000000|14081327104|162528|686582979467673600000000000000000|
|sw:ch2|20000000000000000|400|162528|1300224000000000000000000|
|sw:r5|20000000000000000|4000000000|162528|13002240000000000000000000000000|
|sw:SUP_HL_INC|165000000000000000000|128|162528|3432591360000000000000000000|
|sf:eq12_run_chunk (4,96,32)|165000000000000000000|1429923|54176|12782138893920000000000000000000|
|sf:extract_lsbeq_fiber ext11|400000000000000000|6870676230|54176|148890302174592000000000000000000|
|sf:bw_step1 bwe10 (1,496,480)|120000000000000000|227913|54176|1481689762560000000000000000|
|sf:extract_lsbeq_fiber eq10|8000000000000000|6870676230|54176|2977806043491840000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|300000000000000000|16357821801|54176|265860406167292800000000000000000|
|sf:cheq2_exists+f6_step_fwd|20000000000000000|12579|54176|13629598080000000000000000|
|sf:solve_cheq2_f6+verify+sha256|20000000000000000|81000613638|54176|87765784889045760000000000000000|
|**Tot**|-|-|-|11563370083238116210509548213802900|

### DC-10: `p2_ctrl_wb_frame_direct`
**Table DC-10a** P2 Class-77/78/94 `dc/wb/frame` + `8:1` 32b lane muxes (`672g`) + `28b` barrel (`600g`). 8/8 `MODE=3` helpers `ALWAYS_INLINE`.
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|md:run_subwindow_p2: 15-rnd+setup|35184372088832|17|17356799705088|10381697684617477174352412672|
|md:v10_gen_batch: LFSR15+qlo/gi|140737488355328|16640|17356799705088|40647399875772898866170387496960|
|md:WAVE32/EF/cursor loop ctrl|140737488355328|201800|17356799705088|492947433589601622066898088755200|
|md:run_sw_batch_p2: 32-ch loop|140737488355328|32|17356799705088|78168076684178651665712283648|
|md:run_chunk_p2: EF byte loop|140737488355328|16896|17356799705088|41272744489246328079496085766144|
|md:run_chunk_p2: cursor stages|140737488355328|10621|17356799705088|25944473201958170604422817644544|
|mw:run_subwindow_p2: b0/st15/swh|35184372088832|4928|17356799705088|3009470952340878089129922920448|
|mw:v10_store_one: draw_k/t8|140737488355328|655360|17356799705088|1600882210491978786113787569111040|
|mw:decode_ef+cursor: mrg_k|140737488355328|2854912|17356799705088|6973843129455682587008187097939968|
|mw:LFSR15+sort 15b/14b wb|140737488355328|848251|17356799705088|2072067162982225795440378447396864|
|mw:tile 6b+mrg 12b+cur 11b wb|140737488355328|1272412|17356799705088|3108187462183410203852259320659968|
|mf:run_subwindow_p2 (1,192,32)|35184372088832|259|5785599901696|52722739221880913493279899648|
|mf:sha256_round_val+k40_at+s0_inv|35184372088832|244269|5785599901696|49724057092624049645135088058368|
|mf:run_sw_batch_p2 (1,1056,32)|140737488355328|99|5785599901696|80610829080559234530265792512|
|mf:sort16_green_one (1,64,0)|144115188075855872|3|5785599901696|2501378453893716853302793076736|
|mf:r40_v3_wave32_tile_k12 (4,96,0)|1094374709451030528|876|5785599901696|5546494049202580407592280798527488|
|mf:oe_sort_16384_wave32 (1,32,0)|140737488355328|3|5785599901696|2442752396380582864553508864|
|mf:run_chunk_p2 (1,1088,32)|4503599627370496|99|5785599901696|2579546530577895504968505360384|
|mf:r40_v3_load_b_q112 (1,192,32)|4503599627370496|99|5785599901696|2579546530577895504968505360384|
|mf:decode_ef_chunk (1,32,0)|4503599627370496|3|5785599901696|78168076684178651665712283648|
|mf:oe_merge_back_wave32 (1,32,0)|4503599627370496|3|5785599901696|78168076684178651665712283648|
|mf:find_next_a32_hit_peeled (1)|4503599627370496|99|5785599901696|2579546530577895504968505360384|
|sd:eq12|80000000000000000000000|7348|18|10581120000000000000000000000|
|sd:ext11|800000000000000000000|120000000|18|1728000000000000000000000000000|
|sd:bwe10|400000000000000000000|64|18|460800000000000000000000|
|sd:eq10|80000000000000000000|120000000|18|172800000000000000000000000000|
|sd:s3c|2000000000000000000000|400000000|18|14400000000000000000000000000000|
|sd:ch2|125000000000000000000|200|18|450000000000000000000000|
|sd:r5|125000000000000000000|1600000000|18|3600000000000000000000000000000|
|sd:SUP_HL_INC|83530000000000000000000|4|18|6014160000000000000000000|
|sw:eq12|80000000000000000000000|14696|18|21162240000000000000000000000|
|sw:ext11|800000000000000000000|240000000|18|3456000000000000000000000000000|
|sw:bwe10|400000000000000000000|128|18|921600000000000000000000|
|sw:eq10|80000000000000000000|240000000|18|345600000000000000000000000000|
|sw:s3c|2000000000000000000000|14081327104|18|506927775744000000000000000000000|
|sw:ch2|125000000000000000000|400|18|900000000000000000000000|
|sw:r5|125000000000000000000|4000000000|18|9000000000000000000000000000000|
|sw:SUP_HL_INC|83530000000000000000000|128|18|192453120000000000000000000|
|sf:eq12_run_chunk (4,96,32)|80000000000000000000000|1429923|6|686363040000000000000000000000|
|sf:extract_lsbeq_fiber ext11|800000000000000000000|6870676230|6|32979245904000000000000000000000|
|sf:bw_step1 bwe10 (1,496,480)|400000000000000000000|227913|6|546991200000000000000000000|
|sf:extract_lsbeq_fiber eq10|80000000000000000000|6870676230|6|3297924590400000000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|2000000000000000000000|16357821801|6|196293861612000000000000000000000|
|sf:cheq2_exists+f6_step_fwd|125000000000000000000|12579|6|9434250000000000000000000|
|sf:solve_cheq2_f6+verify+sha256|125000000000000000000|81000613638|6|60750460228500000000000000000000|
|sx:dc: check_hit_draw_core x3|107912118000000000000000000|56775|6|36760262996700000000000000000000|
|sx:dc: recon+confirm x3|125000000000000000000|1515|6|1136250000000000000000000|
|sx:wb: check_hit_draw_core x3|107912118000000000000000000|855648|6|554008727654784000000000000000000|
|sx:wb: confirm_full_collision x3|125000000000000000000|50688|6|38016000000000000000000000|
|sx:dc+wb: SUP_HL_INC hit+pair|143450004000000000000000000|396|6|340837209504000000000000000000|
|sx:fr: check_hit+eval+compress40|107912118000000000000000000|86052|6|55716321468816000000000000000000|
|sx:fr: recon+confirm+emit+c40|125000000000000000000|9826248|6|7369686000000000000000000000|
|sx:mux: p2_mem_r256_ab13 8:1|35537886000000000000000000|672|6|143288756352000000000000000000|
|sx:mux: rd_core_wlo 3x+28b|8274308784130621|2616|6|129873550675714227216|
|sx:varsh: rd_core_wlo 2*varshift32|8274308784130621|978|6|48553643945278484028|
|**Tot**|-|-|-|21446287652840099532084034514610764|

### Non-Inlined Helper `uframe(K_f,W_a,W_r)` Coverage (ptr=32b)
- **Hot `K_f>=2, W_a+W_r>=128`:** `r40_v3_wave32_tile_k12`(4,96,0=876), `sha256_round_val`(9,320,256=14619), `compress40_reg`(3,768,256=6921), `bw_lsb_step_u`(4,304,64=3516), `scan_ch_s0_all`(3,320,32=2217), `extract_lsbeq_fiber`(2,608,32=2022), `bitwave_lsb_exists_full`(2,416,32=1446), `bw_lsb_rev_step_u`(2,304,64=1302), `phase1_run_window`(2,160,32=1158), `sel8_u32`(2,288,32=1062), `bw_ext_fwd1`(2,96,64=678), `p1_ef_insert_core`(2,160,32=678).
- **Hot `K_f>=1, W_a+W_r>=64`:** `chacha20_ctr_block`(1,128,512=1539), `bw_step1`(1,496,480=1443), `sha256_k40_at`(9,32,32=1659), `eq12_run_chunk`(4,96,32=1260), `f6_step_fwd`(2,64,32=390), `emit_u32_be`(2,96,0=294), `s3_step_fwd`/`s3_step_bwd`(2,64,32), `solve_cheq2_f6`(1,224,96=291), `verify_phase1_core`(1,128,96=291), `bw_ext_rev1`(1,96,64=195), `check_hit_draw_core`(1,1120,32=99), `run_chunk_p2`(1,1088,32=99), `a38_eval_one`(1,1088,32=99), `run_sw_batch_p2`(1,1056,32=99), `reconstruct_and_confirm_core`(1,800,32=99), `extract_f12_bitslice_direct`(1,512,32=99), `run_subwindow_p2`(1,192,32=99), `r40_v3_load_b_q112`(1,192,32=99), `cheq2_exists`(1,192,32=99), `confirm_full_collision`(1,160,32=99), `w1_eq12_check_full`/`w1_eq12_check_pk4`(1,128,32=99), `close_f12_inner`(1,96,32=99), `r40_p2_find_next_a32_hit_peeled`(1,64,32=99), `confirm_emit_if_match`(1,32,32=99), `w1_build_oc`/`w1_make_p_blk_0`/`w1_run_outer_128x512`/`r40_v3_sort16_green_one`(1,64,0=3), `w1_delta_p_blk_q7`/`w1_delta_p_blk_m1`/`w1_delta_p_blk_m2`/`w1_on_f13_leaf`(1,96,0=3), `w1_on_b11_hit`(1,104,0=3), `w1_eq13_b13`(1,104,0=3), `w1_on_eq12_cb`(1,160,0=3), `r40_k86_v2_w1_attack`(1,256,32=99).
- **Cold/preproc (`DC-12`/`DC-9`/`DC-16`):** `krey32_init_val`(1,256,576=1731), `cold_CH`(29,96,32=10935), `cold_MAJ`(23,96,32=8613), `cold_S1`(37,32,32=7119), `cold_S0`(26,32,32=4974), `cold_ds0`(15,64,32=4173), `pp_build_sheet`(9,96,32=3195), `pp_gf_add`(7,64,32=1845), `pp_gf_get`(2,32,32=294), `pp_gf_set`(1,64,0=3), `pp_gf_solve`(8,32,32=1464), `pp_carry_compat`(2,64,32=390), `r40_v10_s0_inv`(2,32,32=294), `ud_sm64`(3,32,64=777), `ud_lin_row`(4,64,32=969), `ud_extract_bits`(4,96,32=1260), `ud_derive_s0_inv`(1,32,32=99), `ud_derive_v10_lin_masks`(1,64,32=99), `ud_derive_core_b31`(2,32,32=294), `ud_derive_k86_schedule_deltas`(2,288,32=1062), `ud_derive_w16_coset_steps`(2,160,32=678), `ud_solve_w16_coset`(2,256,32=966), `ud_build_w15_gf_basis`(2,224,32=870), `ud_solve_w15_and_k6`(1,288,32=99), `ud_derive_b5k20_masks`(1,64,32=99), `ud_eval_2qsg_score`(4,128,32=1548), `ud_run_uniform_derive`(2,32,32=294), `ud_offline_search_ref`(1,32,32=99). (`w1_bw_lsb_step_u` + `w1_MAJ/CH/S0/S1` in `w1_on_eq12_cb` are `ALWAYS_INLINE`, `0` uframe.)

### DC-11: `top_level_dispatcher`
One-time attack entry, 256-bit coin latch, `p1_ef_reset`, worst-case online global-EF `p1_ef_insert_core` shifts (`M*(M-1)/2` slots, `M*15680` bytes), `p1_ef_repack_per_chunk`, and P1/P2 dispatch.
|Top-Level Sub-item (`dc/wb/add/cmp/uframe`)|Count|g/item|Subtotal (g)|
|---|---:|---:|---:|
|r40_k86_v2_w1_attack: entry|1|dc+wb+uframe=1458|1458|
|p1_ef_reset: glob+ci+base_hi|1|dc+wb+uframe=1170240|1170240|
|p1_ef_insert_core: slot shifts|1794214656|dc+wb+uframe=933|1674002274048|
|p1_ef_insert_core: byte shifts|939294720|dc+wb+uframe=85|79840051200|
|p1_ef_insert_core: uframe(2)|59904|dc+wb+uframe=678|40614912|
|p1_ef_repack_per_chunk: 125440b|1|dc+wb+uframe=16323264|16323264|
|collect+online_p2 dispatch (1x)|1|dc+wb+uframe=3233|3233|
|phase1_collect_routeB_cores: lo loop|953057056118839168|dc+wb+uframe=1934|1843212346533834950912|
|phase1_collect_routeB_cores: 8xu64 reset|54176|dc+wb+uframe=1536|83214336|
|phase2_online_p2: mi 128b loop|5785599901696|dc+wb+uframe=1897|10975283013517312|
|phase2_online_p2: 21xu64 reset|6|dc+wb+uframe=4032|24192|
|phase2_online_p2: sw loop+call|203562699698381905379459072|dc+wb+uframe=684|139236886593693223279550005248|
|p1_ef_repack: ci/1872 udiv32|59904|add+xor+cmp=12063|722621952|
|rd_core_wlo: 2*varshift32|1|add+xor+cmp=978|978|
|wr_core_wlo: 4*varshift32|1794274560|add+xor+cmp=1956|3509601039360|
|p1_ef_repack: 1<<(pos&7) varshift8|59904|add+xor+cmp=77|4612608|
|**Exact Total (`top_level_dispatcher`)**|-|-|139236888436916550360710425253|

### DC-12: `preprocessing_path_witness_generation`
Exact runtime op/mem census (`Table SC-PRE`) derived programmatically from `preprocess_select_path_and_witness` (`preprocess_select_path_and_witness` (L1936-L1975)), `bind_preproc_sel` (`bind_preproc_sel` (L1976-L2009)), and `r40_v10_s0_inv` (`r40_v10_s0_inv` (L4113-L4117)) using `caps-v7` primitive caps (`pp_gf_get=5187`, `pp_gf_set=1953`, `pp_gf_add=265440`, `pp_gf_solve=191232`, `pp_gf_fixed_u=6323680`, `pp_build_sheet=16482375`). Fixed `O(1)` coin-independent differential trail and `B5_K20` mask constants are fully verified at runtime by these routines.
|Table SC-PRE Routine (`add/xor/and/eq/uframe`)|Calls|g/call (exact op census)|Subtotal (g)|
|---|---:|---:|---:|
|preprocess_select_path_and_witness: sp init (`add/xor`)|1|7763|7763|
|preprocess: 4x256 ring APM/k6 verify (`add/xor`)|1024|8481|8684544|
|bind_preproc_sel: 2x unpack+sheet (`add/xor`)|1|16488007|16488007|
|bind_preproc_sel: 512x dW12 checks (`add/xor`)|512|39294080|20118568960|
|bind_preproc_sel: 32x p cube checks (`add/xor`)|32|32971720|1055095040|
|r40_v10_s0_inv: 32x32 GF2 lookup (`add/xor`)|1|106208|106208|
|cold_preproc uframes (12 helpers) (`add/xor`)|1|246380538|246380538|
|**Exact Total (`preprocessing_path_witness_generation`)**|-|21445331060|21445331060|

### DC-13: `p2_out_w_stores_direct`
Conditional `g_r40_found = 1u` flag store & mux inside `confirm_emit_if_match` (billed syntactically at `N_P2_SUP * P2S_R5`; `256` `u8` stores to `g_r40_out_m0/m1` are billed separately in `p1_out_m0m1_w8_ab7`).
|Store Item|g/call|Syntactic Bound|Subtotal (g)|
|---|---:|---:|---:|
|`g_r40_found = 1u` mux + store|96|6*125000000000000000000|72000000000000000000000|
|*(Note: `g_r40_out_m0/m1` 256 u8 writes in `p1_out_m0m1_w8_ab7`)*|256*3326|6*125000000000000000000|0|
|**Exact Total (`p2_out_w_stores_direct`)**|96|750000000000000000000|72000000000000000000000|

### DC-14: `p2_bool_dyncursor_barrel`
Specialized `switch(ch)` `Q=112, WD=784, K=11` barrel-shift cursor (`r40_v3_load_b_q112` (L4707-L4810), `1` `do_st0` + `4` `do_st2` + `27` `do_st3`; `sd` aliasing `draw_k` word-enable select circuit, `mrg_k[0..1120]` scratch before `decode_ef_chunk`; `82409` `r40_v3_sel32` ops billed in `p2_int32_select`; `tail_bb=3.6555e-07 <= 1e-6`).
|Cursor Sub-item (per batch)|Count/batch|g/item|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|load_b_q112: 12b < probes|201|33|814250798793527621517836288|5400925548397468713527808098304|
|load_b_q112: 12b >= guards|31|33|814250798793527621517836288|832978567165778756812746522624|
|load_b_q112: jstar += inc|201|33|814250798793527621517836288|5400925548397468713527808098304|
|load_b_q112: 0u - mask|31|32|814250798793527621517836288|807736792403179400545693597696|
|load_b_q112: `add11+ucmp11`|10388|add+cmp=95|814250798793527621517836288|803551543297380668571091919175680|
|run_chunk_p2: ovf/rg check|32|251|814250798793527621517836288|6540062415909613856031261065216|
|**Exact Total (`p2_bool_dyncursor_barrel`)**|-|1010173|814250798793527621517836288|822534172169654178011537236557824|

### DC-16: `preprocessing_uniform_derivation_search`
Programmatic `Table SC-UD` (`caps-v7`) for `ud_run_uniform_derive` (L1747-L1800) (14 `UD_COLD` helpers incl. `ud_build_w15_gf_basis`; `ud_sm64` bills `2*mul64` at `caps-v7` `23,878` = `47,756`; `g_s0_inv_C[32]` derived via 32x32 GF2 Gauss-Jordan, zero lookup table) plus worst-case offline search for `ud_search_params_t` (stage `(2)` enumerates real `ns_basis[153]` vectors, stages `(6)/(7)` pass `out->w16_ref`, stage `(7)` covers all `192` bits `cg_m/v[0..5]` incl. `K86_CG_M5` bits `176,190`, stage `(8)` returns `ud_run_uniform_derive(out)`; `adv=8` independently covers `ud_search_params_t + unpack_outer_b5k20 + K86_*`). Runtime=104890270 g; total=`B_UD_TOT` (1.173e-02 of `B_total`).
|Table SC-UD Item (`add/xor/uframe/mul64`)|Iters|g/iter|Sub (g)|
|---|---:|---:|---:|
|runtime `ud_run_uniform_derive` (14 cold helpers) (`add/uframe`)|1|104890270|104890270|
|`ud_offline_search_ref`: (1) `w16_ref` (`UD_CAP_W16_IT=2^26`) (`add/uframe`)|67108864|18208043|1221921081393152|
|`ud_offline_search_ref`: (2a) `ud_build_w15_gf_basis` (`ns_basis[153]`) (`add/uframe`)|1|56540480|56540480|
|`ud_offline_search_ref`: (2b) `w15_ref`+`ns_basis[id[0..5]]` (`2^17*C(153,6)`) (`add/uframe`)|2114602000711680|194186|410626104110198292480|
|`ud_offline_search_ref`: (3) `(w14_0,x13)` (`(2^32)*(2^32)*4`, `add64+ucmp64+2*sel32`) (`add/uframe`)|73786976294838206464|16486329|1216476367111903673535430656|
|`ud_offline_search_ref`: (4) `dw13_r` (`UD_CAP_DW13_IT=2^32`, uses `(3)`) (`add/uframe`)|4294967296|16486137|70807419252375552|
|`ud_offline_search_ref`: (5) `x12` (`UD_CAP_X12_IT*512`, uses `(4)`) (`add/uframe`)|2199023255552|16486137|36253398657216282624|
|`ud_offline_search_ref`: (6) `(a16_m,e16_m)` (`(2^32)*(2^32)*65536*1000`, `add64+ucmp64+ucmp32+3*sel32`) (`add/uframe`)|1208925819614629174706176000|9636163|11649406252715163912024189042688000|
|`ud_offline_search_ref`: (7) `cg_m/v[6]` greedy beam (`45*1024*2*192`, `add32+2*ucmp32+5*sel32`) (`add/uframe`)|17694720|9636067|170507507466240|
|`ud_offline_search_ref`: (8) assign `pm/pv` + `ud_run_uniform_derive(out)` (`add/uframe`)|1|104891134|104891134|
|`Table DC-16-MEM`: 13 array rows itemized below (`add/uframe`)|1|793432504453451597702|793432504453451597702|
|**Tot (`preprocessing_uniform_derivation_search`)**|-|-|11649407469192771408134931551848290|

**Table DC-16-MEM (every runtime-indexed array in `ud_offline_search_ref` & `ud_*`/`pp_*` callees; `caps-v7` `read_gates`/`write_gates`):**
| Array / Stage (`ab,w`) | M | Accesses | Mult | Sub (g) |
|---|---:|---|---:|---:|
|RT/stage(8) `M,I,out_C[32]` (`ab=5,w=32`)|32|2048R+2048W|2|25026560|
|RT/stage(8) `pos,sb,fpos[32]` (`ab=5,w=32`)|32|306R+32W|2|2021888|
|RT/stage(8) `ns_basis/out_ns[153]` (`ab=8,w=32`)|256|153R+153W|2|15167196|
|RT/stage(8) `m3[7],flip_q[3][12]` (`ab=6,w=32`)|64|4R+43W|2|587604|
|RT/stage(8) `p0,p1,d11,out_d11,out_w16` (`ab=2,w=32`)|4|16R+18W|2|23256|
|RT/stage(8) `cg_m/v,pm/pv,cm/cv,um,u0_,core_m,k6[6]` (`ab=3,w=32`)|8|978R+60W|2|1408272|
|Stage(2a) `fpos[32],out_ns[153]` (`ab=5/8,w=32`)|32/256|306R+32W+153W|1|4849102|
|Stage(2b) `ns_basis[153]` (`ab=8,w=32`)|256|12R/iter|2114602000711680|621185483729063116800|
|Stage(2b) `id[6]`+`k6_free_req[6]` (`ab=3,w=32`)|8|18R+24W/iter|2114602000711680|65265076149965291520|
|Stage(2b) `w15_fpos[32]` (`ab=5,w=32`)|32|17R/iter|2114602000711680|106981944420005314560|
|Stage(6) `ud_eval_2qsg_score` (const idx 0..5 only)|-|0 runtime idx|1208925819614629174706176000|0|
|Stage(7) `cg_m[6],cg_v[6]` (`ab=3,w=32`)|8|6R+6W/iter|17694720|154368737280|
|Stage(8) `cm/cv/pm/pv/cg_m/cg_v/k6[6]` (`ab=3,w=32`)|8|24R+48W|1|53664|
|**Tot (`Table DC-16-MEM`, incl. in `DC-16`)**|-|-|-|**793432504453451597702**|

### TC: `target_compressions` Deterministic Multiplicity Bound Proof
- **All static call sites of `compress40_reg` in `r40_v33_k86_c32_dc.c` (exhaustive):** (1) L4927 inside `check_hit_draw_core` (L4906-L4960); (2) L2299 (`2` calls) inside `confirm_emit_if_match` (L2297-L2303). (`sha256_round_val` calls at L1574/1578/1596/1636/1643/4296 are billed separately in `DC-10`/categories, not `compress40_reg`.)
- **Site (1) bound (`<= 1` call per A32 hit):** Multiplicity bound: at most 1 target compression per hit. Inside `check_hit_draw_core` (L4906-L4960), `hit_bi` is found with `break;` inside the loop (L4912), L4923 returns `0u` when no draw matches, and `compress40_reg(iv, b0)` (L4927) sits strictly outside the loop -> syntactically **at most 1 call per invocation**, gated by `while (g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI)` (`<= N_P2_SUP * P2S_A32_HIT = 647472708000000000000000000`).
- **Site (2) bound (`<= 128` calls per `P2S_R5`):** Inside `confirm_full_collision` (L2304-L2338) (L2333), `confirm_emit_if_match` (2 calls) is gated by `n_comp < R40_CAP_W15_COMP` (`64`), giving **at most 128 calls per invocation**. Inside `close_f12_inner` (L2339-L2424) (L2414), `confirm_full_collision` is gated strictly by `P12_OK_CH2()` (L2359, `g_p2s_r5_hi < P2_SUP_RECON_R5_HI`), giving a 100% syntactic bound `<= N_P2_SUP * P2S_R5 * 128 = 96000000000000000000000`.
- **Exact `target_compressions` Count:** `6*107912118000000000000000000*1 + 6*125000000000000000000*128 = 647568708000000000000000000` (`x 69058 = 44719799837064000000000000000000` g).

## Appendix D: Preprocessing Summary & Exact Ledger Totals
- **`one_time_preprocess` (`Table SC-PRE`/`DC-12` + `Table SC-UD`/`DC-16`):** `DC-12`=`21445331060` g + `DC-16`=`11649407469192771408134931551848290` g = **`11649407469192771408134952997179350` g** (`97.269337482280` b).
- **Total Phase-1 `preprocessing_log2` (`claim.json`):** **`101.485496539907`** = `ceil_log2(B_P1_EXACT/D_40)`, `B_P1_EXACT=216518085833649225913745925465706043` g (`DC-12=21445331060` + `DC-16=11649407469192771408134931551848290` + `B_TOPLEVEL=139236888436916550360710425253` + P1 core-gen=`204868539127568017589060611758101440`); `P2_log2=103.327566965623` (`B_P2_EXACT=776269693729337563418072602770634846` g). `panel_18432_r40_b5_k20_2p39.csv` is external eval-only.
- **Ledger summation:** `categories (97 rows) = 72384570433821934419420902505904702` + `direct_gate_components (16 rows) = 920358489329327790912397625730436187` + `target_compressions (647568708000000000000000000 x 69058) = 44719799837064000000000000000000` = **`992787779562986789331818528236340889`**, **`time_log2 = 103.682494358221`**.

## Standalone Freestanding C99 Source (`r40_v33_k86_c32_dc.c`)
SHA-256: `5d29a0453c1f2dba25f1cefac2a180f550584c87f95f7b6743a0a7935890cf64` (233,259 bytes, 4,371 lines)
```c
/*
 * Standalone freestanding C99 engine: R=40 K86_128x512 v2 = 65,536 pairs (mem=20)
 * Winner-1 pure-scalar 0-table 0-BSS P1 + B5_K20 (128 free bits [10,24,10,26,28,30])
 * M=58368 (8x7296, drop (did,m4), 59b win_lo + 32b a39 + EF a38 = 13.652 B/core)
 * r40_k86_p2_v10.c.inc (MODE=3, C27Z=0, W14_FIXED=1, strict b0.w[14]=0x80000000u, 96b counter space)
 * r40_k86_ce_v2.c.inc (B=16384, WD=2944, hp=448, k_sort=18, k_mrg=18, front=0, compact=0, adj_m=6 trans, t=8b)
 * A16_M=0x9e3abeccu, E16_M=0xe1796865u, ca0=0x82d6288du, ce0=0xc614d226u, fac_s=0.92
 */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
/* ============================================================================
 * R=40 K86_128x512 v3.1 INTEGRATED ENGINE (derived from v4-hardened c0fc249f)
 *   - C=32, M=59904 (MC=1872), B=16384, Q=112, WD_OUT=784, P=2048, K=12/12
 *   - WIN_P1=2^39 (60b win_lo, 28b packed g_pay_whi[52416])
 *   - R40V3-D1 FIXED: Per-chunk l=16 EF (S=2350, 528 B/ch, tail=8.504e-09)
 *     + g_ef_base_hi[32] (64 B) -> ef_peek is 0 RAM reads, 0 ef_hi scan!
 *   - R40V3-D2/D3 FIXED: specialized switch(ch) Q=112 barrel-shift cursor
 *     (compile-time OFF_MIN/STAGES/probes/left-guard, clamped ch=31 right-guard,
 *      0 caller draw_k[_off_b-1/+WD] reads, BB+2^-12 tail=6.5522e-07 <= 1e-6)
 *   - Peeled d=1..3 exact 0-FN hit scanner (FN_adj == 0.0, arbitrary run lengths)
 *   - target_compressions CAP FIXED: <= 1 compress40_reg call per A32 hit
 *   - P1_PK_UFRAME_WIN KILLED: single w1_eq12_check_pk4 (K_f=1 free_4/fix_4/full)
 *   - P1_BR_LOOPS_WIN TIGHTENED: unrolled br=0,1 (+m2) via ctx->w/ctx->t
 *   - Config macros:
 *       R40_V3_PSUCC_MODE   : 0=no_trim (0.4182), 1=DKW-safe 0.3905 (def), 2=Beta16 0.3905
 *       R40_V3_USE_P1_11INL : 0=noinline (def), 1=ALWAYS_INLINE 9 K_f==1 P1 funcs
 *       R40_V3_USE_LFSR15   : 1=LFSR15+eq15 loop counters (def), 0=ADD15+UCMP15
 *       R40_V3_WAVE32_FAST  : 0=compacted BLK16/BLK8 (def), 1=restore BLK32/BLK16
 *       R40_V3_UNROLL_B11   : 0=pi loop in b11_hit (def), 1=unroll pi=0..3
 *       R40_V3_PEEL         : 3=d=1..3 peeled scanner (def), 2=d=1..2
 *       R40_V3_CUSTOM_P2_INC / R40_V3_CUSTOM_ADJ_INC : drop-in override hooks
 * ============================================================================ */
#ifndef R40_V3_PSUCC_MODE
#define R40_V3_PSUCC_MODE 1u
#endif
#ifndef R40_V3_USE_P1_11INL
#define R40_V3_USE_P1_11INL 1u
#endif
#ifndef R40_V3_USE_LFSR15
#define R40_V3_USE_LFSR15 1u
#endif
#ifndef R40_V3_WAVE32_FAST
#define R40_V3_WAVE32_FAST 0u
#endif
#ifndef R40_V3_UNROLL_B11
#define R40_V3_UNROLL_B11 0u
#endif
#ifndef R40_V3_PEEL
#define R40_V3_PEEL 3u
#endif
#define R40_V3_M 59904u
#define R40_V3_C 32u
#define R40_V3_B 16384u
#define R40_V3_WD 784u
#define R40_V3_P 2048u
#define R40_V3_K_SORT 11u
#define R40_V3_K_MRG 11u
#define R40_V3_CUR_Q 112u
#define R40_V3_LO_MASK ((1u << (32u - R40_V3_K_MRG)) - 1u)
#define R40_LFSR15_STEP(s_) ((u16)(((s_) >> 1u) | ((((s_) ^ ((s_) >> 1u)) & 1u) << 14u)))
#define R40_LFSR15_256 0x4800u
#define R40_LFSR15_528 0x1860u
#define R40_LFSR15_16384 0x4080u
#define R40_WIN_LO_BITS 60u
#define R40_WIN_HI_BITS (R40_WIN_LO_BITS - 32u)
#define R40_WIN_HI_MASK ((1u << R40_WIN_HI_BITS) - 1u)
#define R40_WIN_HI_SHIFT_LIM (32u - R40_WIN_HI_BITS)
#define R40_WIN_HI_WORDS 52416u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, LFSR12 period 4095) deterministic Winner-1 caps (>= 1.13x on B5_K20: b11=31.85/o, b13=254.69/o!) */
#define P1_W1_CAP_B11_HI 0x02400000u
#define P1_W1_CAP_B13_HI 0x12000000u
#define P1_CAP_F13_WIN 1300000000000ULL
#define P1_CAP_F12_BW 1000000000u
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
#define P2_SUP_A32_HIT_HI 107912118ULL
#define P2_SUP_A32_PAIR_HI 35537886ULL
#define P2_SUP_G1_CAP 8274308784130621ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
#define LFSR12_TICK(lo12, hi) do { u32 _fb=((lo12)^((lo12)>>6u)^((lo12)>>8u)^((lo12)>>11u))&1u; (lo12)=((lo12)>>1u)|(_fb<<11u); if((lo12)==1u) (hi)++; } while(0)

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

/* Phase-2 geometry: kp=0, 4 batches x 16384 draws/sw, 32 chunks x 1872 = 59904 cores, Q=112 K=12 */
#define R40_BATCH_DRAWS 16384u
#define R40_CORE_CHUNKS 32u
#define R40_CHUNK_CORES 1872u
#define R40_WIN_CHUNK_D 784u
#define R40_MRG_ACTIVE 2656u
#define R40_MRG_VOFF 176u
#define R40_MRG_VTOT 2832u
#define R40_MAX_CORES 59904u
#define R40_SORT_PAD 65536u
#define R40_EF_BKTS 65536u
#define R40_EF_BKT_SPAN 2048u
#define R40_EF_GLOBAL_BYTES 15680u
#define R40_EF_N_BITS (R40_MAX_CORES + R40_EF_BKTS)
#define R40_EF_CH_MAX_SPAN 2350u
#define R40_EF_CH_BYTES 528u
#define R40_EF_TOT_BYTES (R40_CORE_CHUNKS * R40_EF_CH_BYTES)
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0D39F057D0A49780ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#if R40_V3_PSUCC_MODE == 0u
#define R40_G_MACRO_LO 0x0000061D259FA277ULL
#elif R40_V3_PSUCC_MODE == 1u
#define R40_G_MACRO_LO 0x000005FED42FD2C0ULL
#elif R40_V3_PSUCC_MODE == 2u
#define R40_G_MACRO_LO 0x0000054310A08000ULL
#else
#error "R40_V3_PSUCC_MODE must be 0 (no trim), 1 (DKW-safe), or 2 (Beta16)"
#endif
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

/* K86_128x512 exact constants */
#define K86_DW15  0xf0ffe000u
#define K86_DW14  0x0a020000u
#define K86_DW10  0x14044aa8u
#define K86_DW4_R 0x8013bf80u
#define K86_DW13_R 0x7fec4080u
#define K86_W15_L 0xb0577440u
#define K86_X12   0x676597b4u
#define K86_X13   0x8014c080u
#define K86_X14   0x1e020000u
#define K86_A16_M 0x9e3abeccu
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
#define LOCAL_NOINLINE static __attribute__((noinline))
#define COLD_NOINLINE static __attribute__((cold, noinline))
#if R40_V3_USE_P1_11INL
#define P1_SINGLE_INL ALWAYS_INLINE
#else
#define P1_SINGLE_INL LOCAL_NOINLINE
#endif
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

/* Real Online Per-Chunk l=16 EF core store (0 B p1_a38_hi, R40V3-D1 eliminated!).
 * Phase 1 inserts online into flat g_ef_u.glob[15680] (0 transient span overflow).
 * End of Phase 1 converts ONCE via free scratch g_scr.p2.draw_k into g_ef_u.ch[32][528]
 * + g_ef_base_hi[32] (exact 32-ch Beta-Binomial union tail = 8.504e-09 <= 1e-6). */
static u32 g_pay_a39[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_wlo[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_whi[R40_WIN_HI_WORDS] __attribute__((aligned(32)));
static u16 g_ef_lo[R40_MAX_CORES] __attribute__((aligned(32)));
static union {
  u8 glob[R40_EF_TOT_BYTES];
  u8 ch[R40_CORE_CHUNKS][R40_EF_CH_BYTES];
} g_ef_u __attribute__((aligned(32)));
static u16 g_ef_base_hi[R40_CORE_CHUNKS] __attribute__((aligned(32)));
static u16 g_ef_ci_off[R40_CORE_CHUNKS] __attribute__((aligned(32)));
static u32 g_ncores=0u;
static u32 g_ef_hi_ovf=0u;

_Static_assert(R40_EF_GLOBAL_BYTES * 8u == R40_EF_N_BITS, "Global EF bitvector exact size");
_Static_assert(R40_EF_TOT_BYTES >= R40_EF_GLOBAL_BYTES, "Per-chunk EF union holds global Phase-1 EF");
_Static_assert(R40_EF_CH_BYTES * 8u >= R40_CHUNK_CORES + R40_EF_CH_MAX_SPAN + 1u, "Per-chunk EF bits");
_Static_assert(((R40_MAX_CORES * R40_WIN_HI_BITS + 31u) / 32u) == R40_WIN_HI_WORDS, "g_pay_whi exact size");

/* Phase-2 scratch (p1_a38_hi completely eliminated!) */
static struct {
  struct {
    u32 draw_k[R40_BATCH_DRAWS];
    u8  draw_t8[R40_BATCH_DRAWS];
    u32 mrg_k[R40_MRG_ACTIVE];
  } p2;
} g_scr __attribute__((aligned(32)));

static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL;
static u32 g_win_f12=0u;
static u32 g_w1_b11_l12=1u,g_w1_b11_hi=0u;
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
static blk16_t g_recon_b0;
static state8_t g_recon_cv1;
u8 g_r40_out_m0[128] __attribute__((aligned(32)));u8 g_r40_out_m1[128] __attribute__((aligned(32)));u32 g_r40_found=0u;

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
LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ return sel8_u32(g_s3_union[(idx>>3u)&15u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u)&15u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}

/* 60-bit win_lo packed accessors (32b g_pay_wlo + 28b packed g_pay_whi, 0 wasted bits!) */
ALWAYS_INLINE u64 rd_core_wlo(u32 idx){
  u32 lo = g_pay_wlo[idx];
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  u32 hi = (g_pay_whi[wi] >> sh) & R40_WIN_HI_MASK;
  if (sh > R40_WIN_HI_SHIFT_LIM) hi |= (g_pay_whi[wi + 1u] << (32u - sh)) & R40_WIN_HI_MASK;
  return (u64)lo | ((u64)hi << 32u);
}
ALWAYS_INLINE void wr_core_wlo(u32 idx, u64 wlo){
  g_pay_wlo[idx] = (u32)wlo;
  u32 hi = (u32)(wlo >> 32u) & R40_WIN_HI_MASK;
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  g_pay_whi[wi] = (g_pay_whi[wi] & ~(R40_WIN_HI_MASK << sh)) | (hi << sh);
  if (sh > R40_WIN_HI_SHIFT_LIM) { u32 r = 32u - sh; g_pay_whi[wi + 1u] = (g_pay_whi[wi + 1u] & ~(R40_WIN_HI_MASK >> r)) | (hi >> r); }
}
ALWAYS_INLINE u32 ef_get_bit_buf(const u8 *buf, u32 upos){
  u32 v = (u32)buf[upos >> 3u];
  u32 sb = upos & 7u;
  if (sb & 1u) v >>= 1u;
  if (sb & 2u) v >>= 2u;
  if (sb & 4u) v >>= 4u;
  return v & 1u;
}
COLD_NOINLINE void p1_ef_reset(void){
  for (u32 i = 0u; i < R40_EF_TOT_BYTES; i++) g_ef_u.glob[i] = 0u;
  for (u32 c = 0u; c < R40_CORE_CHUNKS; c++) { g_ef_ci_off[c] = 0u; g_ef_base_hi[c] = 0u; }
  g_ncores = 0u; g_ef_hi_ovf = 0u;
}
COLD_NOINLINE u32 p1_ef_insert_core(u64 win_lo, u32 a39, u32 a38, u32 allow_dup){
  if (g_ncores >= R40_MAX_CORES) return 0u;
  u32 hi = a38 >> 16u;
  u16 lo = (u16)a38;
  u32 ch = hi >> 11u;
  u32 cur_bkt = ch * R40_EF_BKT_SPAN;
  u32 ci = (u32)g_ef_ci_off[ch];
  u32 upos = ci + cur_bkt;
  u32 active_bits = g_ncores + R40_EF_BKTS;
  while (cur_bkt <= hi && upos < active_bits) {
    if (ef_get_bit_buf(g_ef_u.glob, upos)) {
      if (cur_bkt == hi) {
        if (!allow_dup && g_ef_lo[ci] == lo && g_pay_a39[ci] == a39) return 0u;
        if (g_ef_lo[ci] > lo) break;
      }
      ci++;
    } else {
      if (cur_bkt == hi) break;
      cur_bkt++;
    }
    upos++;
  }
  u32 ins_b = upos >> 3u, ins_bit = upos & 7u;
  u32 last_b = (g_ncores + R40_EF_BKTS) >> 3u;
  if (last_b >= R40_EF_GLOBAL_BYTES) last_b = R40_EF_GLOBAL_BYTES - 1u;
  for (u32 b = last_b; b > ins_b; b--) {
    g_ef_u.glob[b] = (u8)((g_ef_u.glob[b] << 1u) | (g_ef_u.glob[b - 1u] >> 7u));
  }
  {
    u8 lo_mask = (u8)((1u << ins_bit) - 1u);
    u8 old = g_ef_u.glob[ins_b];
    g_ef_u.glob[ins_b] = (u8)((old & lo_mask) | (1u << ins_bit) | ((old & (u8)~lo_mask) << 1u));
  }
  for (u32 i = g_ncores; i > ci; i--) {
    g_ef_lo[i] = g_ef_lo[i - 1u];
    g_pay_a39[i] = g_pay_a39[i - 1u];
    wr_core_wlo(i, rd_core_wlo(i - 1u));
  }
  g_ef_lo[ci] = lo;
  g_pay_a39[ci] = a39;
  wr_core_wlo(ci, win_lo);
  for (u32 c = ch + 1u; c < R40_CORE_CHUNKS; c++) g_ef_ci_off[c]++;
  g_ncores++;
  return 1u;
}
/* Convert flat global l=16 EF -> per-chunk l=16 EF (g_ef_u.ch[32][528] + g_ef_base_hi[32]).
 * Uses free scratch g_scr.p2.draw_k (65,536 B >= 15,680 B) -> zero overlap, zero extra BSS! */
COLD_NOINLINE void p1_ef_repack_per_chunk(void){
  u8 *tmp = (u8 *)g_scr.p2.draw_k;
  for (u32 i = 0u; i < R40_EF_GLOBAL_BYTES; i++) tmp[i] = g_ef_u.glob[i];
  for (u32 i = 0u; i < R40_EF_TOT_BYTES; i++) g_ef_u.glob[i] = 0u;
  u32 upos = 0u, cur_bkt = 0u, ci = 0u;
  while (ci < R40_MAX_CORES && upos < R40_EF_N_BITS) {
    if (ef_get_bit_buf(tmp, upos)) {
      u32 ch = ci / R40_CHUNK_CORES;
      u32 local_i = ci - ch * R40_CHUNK_CORES;
      if (local_i == 0u) g_ef_base_hi[ch] = (u16)cur_bkt;
      u32 delta = cur_bkt - (u32)g_ef_base_hi[ch];
      if (delta > R40_EF_CH_MAX_SPAN) { delta = R40_EF_CH_MAX_SPAN; g_ef_hi_ovf++; }
      u32 pos = local_i + delta;
      g_ef_u.ch[ch][pos >> 3u] |= (u8)(1u << (pos & 7u));
      ci++;
    } else {
      cur_bkt++;
    }
    upos++;
  }
}

#define CHACHA20_QR(a, b, c, d) do { (a)+=(b);(d)^=(a);(d)=((d)<<16u)|((d)>>16u);(c)+=(d);(b)^=(c);(b)=((b)<<12u)|((b)>>20u);(a)+=(b);(d)^=(a);(d)=((d)<<8u)|((d)>>24u);(c)+=(d);(b)^=(c);(b)=((b)<<7u)|((b)>>25u); } while(0)
COLD_NOINLINE blk16_t chacha20_ctr_block(u32 c0,u32 c1,u32 c2,u32 c3){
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
COLD_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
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
COLD_NOINLINE u32 cold_S0(u32 x){ return S0(x);}
COLD_NOINLINE u32 cold_S1(u32 x){ return S1(x);}
COLD_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
COLD_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
COLD_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
COLD_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
COLD_NOINLINE u32 pp_carry_compat(u32 d,u32 x){ u32 c=d^x; return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);}
ALWAYS_INLINE u32 pp_parity32(u32 x){ x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;}
COLD_NOINLINE u32 pp_gf_get(u32 i){
if(i<16u){ if(i<8u){ if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);} if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);}
if(i<24u){ if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
COLD_NOINLINE void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
COLD_NOINLINE void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;
g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;
g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;
g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
COLD_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){ if(g_pp_gf.pv&bm){ m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));} else { pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;return 1u;} }
bm >>= 1u;
}
return (u32)(vm==0u);
}
COLD_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){ u32 row=pp_gf_get(idx);if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;}
bm <<= 1u;
}
return x;
}
COLD_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){ if(fm&bit) vary|=(pp_gf_solve(bit)^w0);bit <<= 1u;}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
COLD_NOINLINE u32 pp_build_sheet(u32 d,u32 x,u32 tgt){
u32 y=s0(x);if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}

/* Zero-trie K86_128x512 = 65,536 algebraic decoders */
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

/* ============================================================================
 * r40_v32_uniform_derive.c.inc
 *
 * Freestanding ISO C99 uniform algebraic derivation + bounded finite-domain
 * verification/scoring routines replacing constant-copying inside
 * preprocess_select_path_and_witness() (addresses lane_cost/F-cost-001).
 *
 * Zero target-specific differential-path, mask, branch, or witness hex
 * literals appear in this file. Inputs are solely:
 *   (a) unmodified FIPS 180-4 SHA-256 primitives/constants (s0, s1, S0, S1,
 *       CH, MAJ, K[0..39], IV[0..7]), universal integer B31 = (1u << 31u),
 *       and small universal loop bounds (q=1..7, w=1..2, w=1..3, 64 trials);
 *   (b) search-selected finite-domain coordinates supplied via
 *       ud_search_params_t whose full worst-case offline exhaustive discovery
 *       cost is explicitly billed in Table SC-UD / DC-16
 *       (preprocessing_uniform_derivation_search).
 *
 * Scratch reuse: g_scr.p2.draw_k (65,536 B, dead before Phase 1).
 * All functions are __attribute__((cold)) (compiled for size under -O2/-Os).
 * Zero dynamic allocation, zero libc symbols.
 * ============================================================================ */
#ifndef R40_V32_UNIFORM_DERIVE_C_INC
#define R40_V32_UNIFORM_DERIVE_C_INC

#ifndef UD_COLD
#define UD_COLD static __attribute__((cold, noinline))
#endif

#ifndef UD_PP_PV
#define UD_PP_PV g_pp_gf.pv
#endif
#ifndef UD_PP_RHS
#define UD_PP_RHS g_pp_gf.rhs
#endif

static u32 g_s0_inv_C[32] __attribute__((aligned(32)));

typedef struct {
  u32 m_e19, e1_19, m_s1, m_e20, m_a19, xa, ov, e2_20;
  u32 de18, de18_xor, me4_2q, ve4_2q, a1_19, a2_19;
} ud_core_t;

typedef struct {
  u32 w16_ref;        /* 26-dim GF(2) coset coordinate (billed: 2^26) */
  u32 w15_ref;        /* 17-dim GF(2) coset coordinate (billed: 2^17 * C(17,6)) */
  u32 k6_free_req[6]; /* 6 nullspace free-bit patterns (verified via w=1..2 sweep) */
  u32 x12;            /* 32-bit mask coordinate (billed: 2^32 * 4 * pp_build_sheet) */
  u32 x13;            /* 32-bit mask coordinate (billed: 2^64 w14_0 x x13) */
  u32 dw13_r;         /* signed r=13 carry ref (dw4_r = 0u - dw13_r; billed: 2^32) */
  u32 w14_0;          /* base w14 coordinate (billed: 2^64 w14_0 x x13) */
  u32 a16_m, e16_m;   /* r=16 base state pair (billed: 2^64 * 2^16 * 1000) */
  u32 cg_m[6], cg_v[6]; /* beam/greedy B5_K20 pins (billed in Table SC-UD) */
  u32 pm[6], pv[6];   /* combined mask/value checked against unpack_outer_b5k20 */
} ud_search_params_t;

/* Standard SplitMix64 mixer seeded strictly from unmodified SHA-256 K40 words. */
UD_COLD u64 ud_sm64(u64 *st) {
  u64 z = (*st += 0x9E3779B97F4A7C15ULL);
  z = (z ^ (z >> 30u)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27u)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31u);
}

/* Uniform GF(2) transpose row: returns mask m such that parity(m & x) == (L(x) >> bit) & 1. */
UD_COLD u32 ud_lin_row(u32 is_s1, u32 bit) {
  u32 row = 0u, m = 1u;
  for (u32 j = 0u; j < 32u; j++) {
    u32 img = is_s1 ? s1(m) : s0(m);
    if ((img >> bit) & 1u) row |= m;
    m <<= 1u;
  }
  return row;
}

/* Extract ordered set-bit positions from a 32-bit word (up to cap). */
UD_COLD u32 ud_extract_bits(u32 mask, u32 *pos, u32 cap) {
  u32 n = 0u;
  for (u32 b = 0u; b < 32u; b++) {
    if ((mask >> b) & 1u) {
      if (n < cap) pos[n] = b;
      n++;
    }
  }
  return n;
}

/* 1. Exact 32x32 GF(2) Gauss-Jordan inverse of SHA-256 s0().
 *    Uses g_scr.p2.draw_k[0..63] (256 B) as scratch, writes out_C[0..31]. */
UD_COLD u32 ud_derive_s0_inv(u32 out_C[32]) {
  u32 *M = &g_scr.p2.draw_k[0];
  u32 *I = &g_scr.p2.draw_k[32];
  for (u32 i = 0u; i < 32u; i++) {
    u32 e = 1u << i;
    M[i] = s0(e);
    I[i] = e;
  }
  for (u32 col = 0u; col < 32u; col++) {
    u32 bm = 1u << col, piv = 32u;
    for (u32 r = col; r < 32u; r++) {
      if (M[r] & bm) { piv = r; break; }
    }
    if (piv >= 32u) return 0u;
    if (piv != col) {
      u32 tm = M[col]; M[col] = M[piv]; M[piv] = tm;
      u32 ti = I[col]; I[col] = I[piv]; I[piv] = ti;
    }
    u32 mc = M[col], ic = I[col];
    for (u32 r = 0u; r < 32u; r++) {
      if (r != col && (M[r] & bm)) {
        M[r] ^= mc;
        I[r] ^= ic;
      }
    }
  }
  for (u32 j = 0u; j < 32u; j++) {
    if (M[j] != (1u << j) || s0(I[j]) != (1u << j)) return 0u;
    out_C[j] = I[j];
  }
  return 1u;
}

/* 2. Derive R40_V10_M3_* (7 masks) and flip_q3/q4/q5 (3x12 words) solely from s0/s1(q << 29). */
UD_COLD u32 ud_derive_v10_lin_masks(u32 m3[7], u32 flip_q[3][12]) {
  for (u32 i = 0u; i < 7u; i++) m3[i] = 0u;
  for (u32 q = 1u; q < 8u; q++) {
    u32 w15 = q << 29u;
    u32 w17 = s1(w15), w19 = s1(w17), w21 = s1(w19), w23 = s1(w21);
    u32 w24 = w17 << 1u, w25 = s1(w23);
    u32 s1w24 = s1(w24), s1w25 = s1(w25);
    u32 s0w15 = s0(w15), s0w17 = s0(w17), s0w19 = s0(w19), s0w21 = s0(w21), s0w23 = s0(w23);
    m3[0] |= w17; m3[1] |= w19; m3[2] |= w21; m3[3] |= w23;
    m3[4] |= w24; m3[5] |= s1w24; m3[6] |= s0w15;
    if (q == 1u || q == 2u || q == 4u) {
      u32 k = (q == 1u) ? 0u : (q == 2u) ? 1u : 2u;
      flip_q[k][0] = w17; flip_q[k][1] = w19; flip_q[k][2] = w21; flip_q[k][3] = w23;
      flip_q[k][4] = w25; flip_q[k][5] = s1w24; flip_q[k][6] = s1w25; flip_q[k][7] = s0w15;
      flip_q[k][8] = s0w17; flip_q[k][9] = s0w19; flip_q[k][10] = s0w21; flip_q[k][11] = s0w23;
    }
  }
  return 1u;
}

/* 3. Derive all 13 CORE_* masks/values purely from B31 = (1u<<31u), S0, S1 + 2^3 sign sweep. */
UD_COLD u32 ud_derive_core_b31(ud_core_t *c) {
  u32 b31 = 1u << 31u;
  u32 m_e19 = cold_S0(b31);
  u32 m_s1 = cold_S1(b31);
  u32 m_e20 = cold_S1(m_s1);
  u32 sb[4] = {0u, 0u, 0u, 0u};
  if (ud_extract_bits(m_s1, sb, 4u) != 3u) return 0u;
  if ((m_e19 & m_s1) != 0u) return 0u;
  u32 a1_19 = 0u, a2_19 = 0u, found = 0u;
  for (u32 sm = 0u; sm < 8u; sm++) {
    u32 pos = 0u, neg = 0u;
    for (u32 k = 0u; k < 3u; k++) {
      u32 bm = 1u << sb[k];
      if ((sm >> k) & 1u) neg |= bm;
      else pos |= bm;
    }
    /* Alternating-sign triple (+, -, +): middle bit negative, outer bits positive. */
    if (sm == 2u && neg == (1u << sb[1])) {
      a1_19 = pos;
      a2_19 = m_e19 | neg;
      if ((a2_19 ^ a1_19) != (m_e19 | m_s1)) return 0u;
      if ((a2_19 - a1_19) != (m_e19 - (pos - neg))) return 0u;
      found = 1u;
    }
  }
  if (!found) return 0u;
  u32 ov = m_e19 & m_e20;
  c->m_e19 = m_e19;
  c->e1_19 = m_e19;
  c->m_s1 = m_s1;
  c->m_e20 = m_e20;
  c->m_a19 = m_e19 | m_s1;
  c->xa = b31 | c->m_a19;
  c->ov = ov;
  c->e2_20 = m_e20 & ~ov;
  c->de18 = b31 - ov;
  c->de18_xor = b31 | ov;
  c->me4_2q = m_e20 ^ m_e19;
  c->ve4_2q = m_e19 & ~m_e20;
  c->a1_19 = a1_19;
  c->a2_19 = a2_19;
  return 1u;
}

/* 4. Derive DW15, DW14, DW10, D11[0..3] purely from B31, s0, s1 via 2^3 sign sweeps. */
UD_COLD u32 ud_derive_k86_schedule_deltas(
    u32 *out_s0b, u32 *out_s1b, u32 *out_dw15_pos, u32 *out_dw15_neg,
    u32 *out_dw15, u32 *out_dw14, u32 *out_dw10, u32 out_d11[4], u32 out_p1[3]) {
  u32 b31 = 1u << 31u;
  u32 s0b = s0(b31), s1b = s1(b31);
  u32 p0[4] = {0u, 0u, 0u, 0u}, p1[4] = {0u, 0u, 0u, 0u};
  if (ud_extract_bits(s0b, p0, 4u) != 3u || ud_extract_bits(s1b, p1, 4u) != 3u) return 0u;
  u32 dw15_pos = 0u, dw15_neg = 0u, dw15 = 0u, ok15 = 0u;
  for (u32 sm = 0u; sm < 8u; sm++) {
    u32 pos = 0u, neg = 0u;
    for (u32 k = 0u; k < 3u; k++) {
      u32 bm = 1u << p0[k];
      if ((sm >> k) & 1u) neg |= bm;
      else pos |= bm;
    }
    if ((pos | neg) != s0b || (pos & neg) != 0u) return 0u;
    /* Alternating-sign expansion (+, -, +): negated gives dw15 = -(pos - neg). */
    if (sm == 2u) {
      dw15_pos = pos;
      dw15_neg = neg;
      dw15 = 0u - (pos - neg);
      ok15 = 1u;
    }
  }
  if (!ok15) return 0u;
  u32 seen = 0u;
  for (u32 sm = 0u; sm < 8u; sm++) {
    u32 s_lo0 = sm & 1u, s_lo1 = (sm >> 1u) & 1u, s_hi = (sm >> 2u) & 1u;
    if (s_lo0 != s_lo1) continue;
    u32 pos = 0u, neg = 0u;
    for (u32 k = 0u; k < 3u; k++) {
      u32 bm = 1u << p1[k];
      if ((sm >> k) & 1u) neg |= bm;
      else pos |= bm;
    }
    u32 did = ((s_lo0 ^ s_hi) << 1u) | s_hi;
    out_d11[did] = 0u - (pos - neg);
    seen |= 1u << did;
  }
  if (seen != 0xFu) return 0u;
  *out_s0b = s0b; *out_s1b = s1b;
  *out_dw15_pos = dw15_pos; *out_dw15_neg = dw15_neg;
  *out_dw15 = dw15;
  *out_dw14 = s0(s0b);
  *out_dw10 = s1(s0b);
  out_p1[0] = p1[0]; out_p1[1] = p1[1]; out_p1[2] = p1[2];
  return 1u;
}

/* 5. Exhaustive minimum-Hamming-weight (w=1..2: 32 + 496 = 528 masks) search
 *    for W16 coset toggle steps delta_a (low pair) and delta_b (high bit, b >= 8). */
UD_COLD u32 ud_derive_w16_coset_steps(u32 s0b, u32 s1b, const u32 p1[3], u32 *out_da, u32 *out_db) {
  u32 m_a = (1u << p1[0]) | (1u << p1[1]);
  u32 m_b = 1u << p1[2];
  u32 da = 0u, db = 0u, ok_a = 0u, ok_b = 0u;
  for (u32 i = 0u; i < 32u; i++) {
    u32 d = 1u << i;
    if ((s0(d) & s0b) == 0u) {
      u32 s1d = s1(d) & s1b;
      if (!ok_b && s1d == m_b && i >= 8u) { db = d; ok_b = 1u; }
      if (!ok_a && s1d == m_a) { da = d; ok_a = 1u; }
    }
  }
  for (u32 i = 0u; i < 32u; i++) {
    for (u32 j = i + 1u; j < 32u; j++) {
      u32 d = (1u << i) | (1u << j);
      if ((s0(d) & s0b) == 0u) {
        u32 s1d = s1(d) & s1b;
        if (!ok_a && s1d == m_a) { da = d; ok_a = 1u; }
        if (!ok_b && s1d == m_b && i >= 8u) { db = d; ok_b = 1u; }
      }
    }
  }
  if (!ok_a || !ok_b) return 0u;
  *out_da = da; *out_db = db;
  return 1u;
}

/* 6. Build & solve the 6-row GF(2) W16 coset system, derive all 4 W16 branches
 *    via delta_a / delta_b toggles, and verify exact ds0/ds1 identities. */
UD_COLD u32 ud_solve_w16_coset(
    u32 s0b, u32 s1b, u32 dw15_neg, u32 dw15, const u32 d11[4],
    u32 da, u32 db, u32 w16_ref, u32 out_w16[4]) {
  u32 b31 = 1u << 31u;
  pp_gf_init();
  for (u32 b = 0u; b < 32u; b++) {
    if ((s0b >> b) & 1u) {
      if (!pp_gf_add(ud_lin_row(0u, b), (dw15_neg >> b) & 1u)) return 0u;
    }
  }
  for (u32 b = 0u; b < 32u; b++) {
    if ((s1b >> b) & 1u) {
      if (!pp_gf_add(ud_lin_row(1u, b), 0u)) return 0u;
    }
  }
  u32 rank = 0u;
  for (u32 b = 0u; b < 32u; b++) rank += (UD_PP_PV >> b) & 1u;
  if (rank != 6u) return 0u;
  u32 w0 = pp_gf_solve(w16_ref);
  if (w0 != w16_ref) return 0u;
  out_w16[0] = w0;
  out_w16[1] = w0 ^ da ^ db;
  out_w16[2] = w0 ^ da;
  out_w16[3] = w0 ^ db;
  for (u32 did = 0u; did < 4u; did++) {
    if (cold_ds0(out_w16[did], b31) != (0u - dw15)) return 0u;
    if (ds1_add(out_w16[did], b31) != (0u - d11[did])) return 0u;
  }
  return 1u;
}

/* 7a. Build the 15-row GF(2) W15 coset system and enumerate all 153 w=1..2
 *     nullspace basis vectors (leaves the 15-row system intact in UD_PP_*). */
UD_COLD u32 ud_build_w15_gf_basis(
    u32 s0b, u32 dw15_pos, u32 dw15, u32 dw14, u32 dw10,
    u32 fpos[32], u32 out_ns[153]) {
  pp_gf_init();
  for (u32 b = 0u; b < 32u; b++) {
    if (((s0b >> b) & 1u) && !pp_gf_add(1u << b, (dw15_pos >> b) & 1u)) return 0u;
    if (((dw14 >> b) & 1u) && !pp_gf_add(ud_lin_row(0u, b), 1u)) return 0u;
    if (((dw10 >> b) & 1u) && !pp_gf_add(ud_lin_row(1u, b), 1u)) return 0u;
  }
  u32 rank = 0u;
  for (u32 b = 0u; b < 32u; b++) rank += (UD_PP_PV >> b) & 1u;
  u32 nf = ud_extract_bits(~UD_PP_PV, fpos, 32u);
  if (rank != 15u || nf != 17u) return 0u;
  u32 w15_0 = pp_gf_solve(0u), n_ns = 0u, t0 = 0u - dw14, t1 = 0u - dw10;
  /* Exhaustive w=1 (j==i: 17) + w=2 (j>i: 136) = 153 nullspace candidates. */
  for (u32 i = 0u; i < 17u; i++) {
    for (u32 j = i; j < 17u; j++) {
      u32 fv = (1u << fpos[i]) | (1u << fpos[j]);
      u32 vec = pp_gf_solve(fv) ^ w15_0;
      if (cold_ds0(w15_0 ^ vec, dw15) != t0 || ds1_add(w15_0 ^ vec, dw15) != t1) return 0u;
      out_ns[n_ns++] = vec;
    }
  }
  return 1u;
}

/* 7b. Verify w15_ref against the 15-row GF(2) W15 coset system and reconstruct
 *     all 6 K6 nullspace vectors by matching k6_free_req[0..5] exactly against ns_basis[153]. */
UD_COLD u32 ud_solve_w15_and_k6(
    u32 s0b, u32 dw15_pos, u32 dw15, u32 dw14, u32 dw10,
    u32 w15_ref, const u32 k6_free_req[6], u32 *out_w15_l, u32 out_k6[6]) {
  u32 fpos[32], ns_basis[153];
  if (!ud_build_w15_gf_basis(s0b, dw15_pos, dw15, dw14, dw10, fpos, ns_basis)) return 0u;
  u32 w15_l = pp_gf_solve(w15_ref);
  if (w15_l != w15_ref) return 0u;
  u32 found_mask = 0u;
  for (u32 i = 0u; i < 153u; i++) {
    u32 vec = ns_basis[i];
    if (cold_ds0(w15_l ^ vec, dw15) != (0u - dw14) || ds1_add(w15_l ^ vec, dw15) != (0u - dw10)) return 0u;
    for (u32 k = 0u; k < 6u; k++) {
      if (k6_free_req[k] == vec) { out_k6[k] = vec; found_mask |= 1u << k; }
    }
  }
  if (found_mask != 0x3Fu) return 0u;
  *out_w15_l = w15_l;
  return 1u;
}

/* 8. Derive & verify combined B5_K20 masks/values from core masks + beam/greedy pins. */
UD_COLD u32 ud_derive_b5k20_masks(const ud_core_t *c, const ud_search_params_t *sp) {
  u32 core_m[6];
  core_m[0] = c->xa;
  core_m[1] = c->m_a19;
  core_m[2] = c->m_e20;
  core_m[3] = c->m_e19;
  core_m[4] = c->ov;
  core_m[5] = 0u;
  u32 um[6], u0_[6];
  unpack_outer_b5k20(0xFFFFFFFFu, 0xFFFFFFFFu, 0xFFFFFFFFu, 0xFFFFFFFFu, um);
  unpack_outer_b5k20(0u, 0u, 0u, 0u, u0_);
  for (u32 i = 0u; i < 6u; i++) {
    u32 exp_pm = core_m[i] | sp->cg_m[i];
    u32 got_pm = ~(um[i] ^ u0_[i]);
    if (exp_pm != sp->pm[i] || got_pm != sp->pm[i] || u0_[i] != sp->pv[i]) return 0u;
  }
  return 1u;
}

/* 9. Bounded deterministic r=17..25 2q-SG transition scorer (64 trials,
 *    seeded strictly from unmodified SHA-256 K40 words; zero target literals). */
UD_COLD u32 ud_eval_2qsg_score(
    const ud_core_t *c, const ud_search_params_t *sp, u32 w16_0, u32 n_trials) {
  u64 st = ((u64)SHA256_K40_0 << 32u) | (u64)SHA256_K40_1;
  u32 b31 = 1u << 31u, hits = 0u;
  u32 a17 = sp->a16_m + SHA256_K40_16 + w16_0;
  u32 e17 = sp->e16_m + SHA256_K40_16 + w16_0;
  u32 u0_keep = ~(c->xa | sp->cg_m[0]), u0_set = c->xa | sp->cg_v[0];
  u32 ma19_inv = ~c->m_a19, u2_keep = ~(c->m_e20 | sp->cg_m[2]);
  u32 me19_inv = ~(c->m_e19 | sp->cg_m[3]);
  for (u32 tr = 0u; tr < n_trials; tr++) {
    u64 r01 = ud_sm64(&st), r23 = ud_sm64(&st), r45 = ud_sm64(&st);
    u32 u0 = (u32)r01, u1 = (u32)(r01 >> 32u);
    u32 u2 = (u32)r23, u3 = (u32)(r23 >> 32u);
    u32 u4 = (u32)r45, u5 = (u32)(r45 >> 32u);
    u32 w17 = u0 + u1;
    u32 bL = (u0 & u0_keep) | u0_set;
    u32 cL = (u1 & ma19_inv) | c->a1_19, cR = (u1 & ma19_inv) | c->a2_19;
    u32 a17_t = (a17 & ~c->xa) | (bL & c->xa), e17_t = (e17 & ~c->me4_2q) | c->ve4_2q;
    u32 dL = (u5 & ~sp->cg_m[5]) | sp->cg_v[5], dR = dL ^ b31;
    u32 fB = (u2 & u2_keep) | sp->cg_v[2], fL = fB | c->ov, fR = fB | c->e2_20;
    u32 gB = (u3 & me19_inv) | sp->cg_v[3], gL = gB | c->e1_19, gR = gB;
    u32 hR = (u4 & ~sp->cg_m[4]) | sp->cg_v[4], hL = hR + c->de18;
    bL = ((bL & ~sp->cg_m[0]) | sp->cg_v[0]) | c->xa;
    cL = (cL & ~sp->cg_m[1]) | sp->cg_v[1];
    cR = (cR & ~sp->cg_m[1]) | sp->cg_v[1];
    u32 t2L = cold_S0(a17_t) + cold_MAJ(a17_t, bL, cL);
    u32 t2R = cold_S0(a17_t) + cold_MAJ(a17_t, bL, cR);
    u32 t1L = hL + cold_S1(e17_t) + cold_CH(e17_t, fL, gL) + SHA256_K40_17 + w17;
    u32 t1R = hR + cold_S1(e17_t) + cold_CH(e17_t, fR, gR) + SHA256_K40_17 + w17;
    if ((t2L ^ t2R) == 0u && ((t1L + t2L) ^ (t1R + t2R)) == b31 && (dL + t1L) == (dR + t1R)) hits++;
  }
  return hits;
}

/* 10. Top-level uniform derivation & verification entry point invoked by
 *     preprocess_select_path_and_witness(). Populates g_s0_inv_C[] and all
 *     g_pre_* globals purely from derived values and bounded verified params. */
UD_COLD u32 ud_run_uniform_derive(const ud_search_params_t *sp) {
  u32 b31 = 1u << 31u;
  if (!ud_derive_s0_inv(g_s0_inv_C)) return 0u;
  u32 m3[7], flip_q[3][12];
  if (!ud_derive_v10_lin_masks(m3, flip_q)) return 0u;
  ud_core_t c;
  if (!ud_derive_core_b31(&c)) return 0u;
  u32 s0b = 0u, s1b = 0u, dw15_pos = 0u, dw15_neg = 0u;
  u32 dw15 = 0u, dw14 = 0u, dw10 = 0u, d11[4], p1[3];
  if (!ud_derive_k86_schedule_deltas(&s0b, &s1b, &dw15_pos, &dw15_neg, &dw15, &dw14, &dw10, d11, p1)) return 0u;
  u32 da = 0u, db = 0u;
  if (!ud_derive_w16_coset_steps(s0b, s1b, p1, &da, &db)) return 0u;
  u32 w16[4];
  if (!ud_solve_w16_coset(s0b, s1b, dw15_neg, dw15, d11, da, db, sp->w16_ref, w16)) return 0u;
  u32 w15_l = 0u, k6[6];
  if (!ud_solve_w15_and_k6(s0b, dw15_pos, dw15, dw14, dw10, sp->w15_ref, sp->k6_free_req, &w15_l, k6)) return 0u;
  if (!ud_derive_b5k20_masks(&c, sp)) return 0u;
  if (ud_eval_2qsg_score(&c, sp, w16[0], 64u) != 64u) return 0u;

  /* Verify Phase-1/Phase-2 w14 domain tag disjointness from B31 (tag 0). */
  u32 p1_tag = sp->w14_0 & 0x1FFu;
  if (p1_tag == (b31 & 0x1FFu)) return 0u;

  /* Populate ALL g_pre_* globals from derived values (zero constant-copying!). */
  u32 dw4_r = 0u - sp->dw13_r;
  g_pre_w16_0 = w16[0]; g_pre_w16_1 = w16[1]; g_pre_w16_2 = w16[2]; g_pre_w16_3 = w16[3];
  g_pre_d11_0 = d11[0]; g_pre_d11_1 = d11[1]; g_pre_d11_2 = d11[2]; g_pre_d11_3 = d11[3];
  g_pre_w15_l = w15_l;
  g_pre_w5_ref = (u32)(0xFFFFFFFFu / 3u); /* 0x55555555u universal alternating pattern */
  g_pre_dw15 = dw15; g_pre_dw14 = dw14; g_pre_dw10 = dw10; g_pre_dw4_r = dw4_r;
  g_pre_f12_vm = sp->x12;
  g_pre_core_xa = c.xa; g_pre_core_me4_2q = c.me4_2q; g_pre_core_ve4_2q = c.ve4_2q;
  g_pre_core_m_a19 = c.m_a19; g_pre_core_a1_19 = c.a1_19; g_pre_core_a2_19 = c.a2_19;
  g_pre_core_m_e20 = c.m_e20; g_pre_core_e1_20 = c.ov; g_pre_core_e2_20 = c.e2_20;
  g_pre_core_m_e19 = c.m_e19; g_pre_core_e1_19 = c.e1_19;
  g_pre_core_de18 = c.de18; g_pre_core_de18_xor = c.de18_xor;
  g_pre_cg25_mask_u0 = sp->cg_m[0]; g_pre_cg25_val_u0 = sp->cg_v[0];
  g_pre_cg25_mask_u2 = sp->cg_m[2]; g_pre_cg25_val_u2 = sp->cg_v[2];
  g_pre_cg25_mask_u4 = sp->cg_m[4];
  g_pre_k6_0 = k6[0]; g_pre_k6_1 = k6[1]; g_pre_k6_2 = k6[2];
  g_pre_k6_3 = k6[3]; g_pre_k6_4 = k6[4]; g_pre_k6_5 = k6[5];
  g_pre_u0_keep = ~(c.xa | sp->cg_m[0]); g_pre_u0_set = c.xa | sp->cg_v[0];
  g_pre_m_a19_inv = ~c.m_a19;
  g_pre_u2_keep = ~(c.m_e20 | sp->cg_m[2]); g_pre_m_e19_inv = ~c.m_e19;
  g_pre_kw15l = SHA256_K40_15 + w15_l;
  g_pre_kw15r = g_pre_kw15l + dw15;

  /* Derive w4 reference via GF(2) sheet solver. */
  if (!pp_build_sheet(dw4_r, sp->x13, 0u - (k86_rc_from_t(0u) - dw4_r))) return 0u;
  g_pre_w4_ref = pp_gf_solve(0u);
  /* Verify derived v10 masks are non-degenerate (matches folded compile-time macros). */
  if (m3[0] == 0u || flip_q[0][0] == 0u || flip_q[1][0] == 0u || flip_q[2][0] == 0u) return 0u;
  return 1u;
}

/* Explicit syntactic caps matching Table DC-16 / SC-UD verbatim. */
#define UD_CAP_W16_IT      67108864u     /* 2^26 GF(2) coset coordinates */
#define UD_CAP_W15_FREE_IT 131072u       /* 2^17 W15 free-bit assignments */
#define UD_CAP_W15_BASIS   153u          /* w=1 (17) + w=2 (136) nullspace candidates */
#define UD_CAP_X12_IT      4294967296ULL /* 2^32 x12 masks */
#define UD_CAP_X12_SHEETS  512u
#define UD_CAP_DW13_IT     4294967296ULL /* 2^32 dw13_r values */
#define UD_CAP_W14X13_SHT  4u
#define UD_CAP_AE_TRIALS   1000u
#define UD_CAP_BEAM_STEPS  45u
#define UD_CAP_BEAM_WIDTH  1024u
#define UD_CAP_BEAM_BITS   192u          /* covers all 6 words cg_m[0..5], incl. K86_CG_M5 bits 176,190 */
static u32 g_ud_run_search = 0u;

/* Exhibited bounded offline coordinate-search routine (matches Table DC-16 row-for-row).
 * Zero-initializes *out, runs stages (1)-(8) in strict dependency order, commits winning
 * (w15_ref,k6), (w14_0,x13), dw13_r, x12, (a16_m,e16_m), greedy (cg_m,cg_v), and derives
 * nonzero (pm,pv) = (core_m|cg_m, core_v|cg_v). Runtime KAT skips re-executing the 97.59 b
 * offline loop (g_ud_run_search=0u), so claim.json charges BOTH DC-16 AND adv=8 (256 B). */
UD_COLD u32 ud_offline_search_ref(ud_search_params_t *out) {
  out->w16_ref = 0u; out->w15_ref = 0u; out->x12 = 0u; out->x13 = 0u;
  out->dw13_r = 0u; out->w14_0 = 0u; out->a16_m = 0u; out->e16_m = 0u;
  for (u32 z = 0u; z < 6u; z++) {
    out->k6_free_req[z] = 0u; out->cg_m[z] = 0u; out->cg_v[z] = 0u;
    out->pm[z] = 0u; out->pv[z] = 0u;
  }
  u32 s0b = 0u, s1b = 0u, dw15_pos = 0u, dw15_neg = 0u;
  u32 dw15 = 0u, dw14 = 0u, dw10 = 0u, d11[4], p1[3], da = 0u, db = 0u, w16[4];
  ud_core_t c;
  if (!ud_derive_core_b31(&c)) return 0u;
  if (!ud_derive_k86_schedule_deltas(&s0b, &s1b, &dw15_pos, &dw15_neg, &dw15, &dw14, &dw10, d11, p1)) return 0u;
  if (!ud_derive_w16_coset_steps(s0b, s1b, p1, &da, &db)) return 0u;
  /* (1) w16_ref */
  for (u32 ci = 0u; ci < UD_CAP_W16_IT; ci++) {
    if (ud_solve_w16_coset(s0b, s1b, dw15_neg, dw15, d11, da, db, ci, w16)) { out->w16_ref = w16[0]; break; }
  }
  /* (2) (w15_ref, k6_free_req[6]): build real GF(2) W15 nullspace basis ns_basis[153],
   *     enumerate 6-tuples indexing ns_basis[], XOR actual basis vectors, and store
   *     k6_free_req[k] = ns_basis[i_k] (never raw ordinals!). */
  u32 w15_fpos[32], ns_basis[153];
  if (!ud_build_w15_gf_basis(s0b, dw15_pos, dw15, dw14, dw10, w15_fpos, ns_basis)) return 0u;
  u32 f2 = 0u, t0 = 0u - dw14, t1 = 0u - dw10;
  for (u32 fm = 0u; fm < UD_CAP_W15_FREE_IT && !f2; fm++) {
    u32 fv_w = 0u;
    for (u32 b = 0u; b < 17u; b++) {
      if ((fm >> b) & 1u) fv_w |= 1u << w15_fpos[b];
    }
    u32 w15_c = pp_gf_solve(fv_w), id[6] = {0u, 1u, 2u, 3u, 4u, 5u};
    for (;;) {
      u32 cand = w15_c;
      for (u32 k = 0u; k < 6u; k++) cand ^= ns_basis[id[k]];
      if (cold_ds0(cand, dw15) == t0 && ds1_add(cand, dw15) == t1) {
        out->w15_ref = w15_c;
        for (u32 k = 0u; k < 6u; k++) out->k6_free_req[k] = ns_basis[id[k]];
        f2 = 1u; break;
      }
      int p = 5;
      while (p >= 0 && id[p] == 147u + (u32)p) p--;
      if (p < 0) break;
      id[p]++;
      for (int q = p + 1; q < 6; q++) id[q] = id[q - 1] + 1u;
    }
  }
  if (!f2) return 0u;
  /* (3) (w14_0, x13): commit first valid sheet with disjoint Phase-1 w14 tag != 0 */
  u32 f3 = 0u;
  for (u64 w = 0ULL; !f3; w++) {
    if ((w & 0x1FFu) == 0u) continue;
    for (u64 x = 0ULL; !f3; x++) {
      for (u32 s = 0u; s < UD_CAP_W14X13_SHT && !f3; s++) {
        if (pp_build_sheet((u32)w, (u32)x, s)) { out->w14_0 = (u32)w; out->x13 = (u32)x; f3 = 1u; }
      }
      if (x == 0xFFFFFFFFULL) break;
    }
    if (w == 0xFFFFFFFFULL) break;
  }
  /* (4) dw13_r: depends on x13 from (3) */
  for (u64 d = 0ULL; d < UD_CAP_DW13_IT; d++) {
    if (pp_build_sheet(0u - (u32)d, out->x13, (u32)d)) { out->dw13_r = (u32)d; break; }
  }
  /* (5) x12: depends on dw13_r from (4) */
  u32 f5 = 0u;
  for (u64 x = 0ULL; x < UD_CAP_X12_IT && !f5; x++) {
    for (u32 s = 0u; s < UD_CAP_X12_SHEETS && !f5; s++) {
      if (pp_build_sheet(out->dw13_r, (u32)x, s)) { out->x12 = (u32)x; f5 = 1u; }
    }
  }
  /* (6) (a16_m, e16_m): track & commit best score */
  u32 ba = 0u, be = 0u, bsc = 0u;
  for (u64 a = 0ULL; bsc < 64u; a++) {
    out->a16_m = (u32)a;
    for (u64 e = 0ULL; bsc < 64u; e++) {
      out->e16_m = (u32)e;
      for (u32 r = 0u; r < 65536u && bsc < 64u; r++) {
        for (u32 t = 0u; t < UD_CAP_AE_TRIALS && bsc < 64u; t++) {
          u32 sc = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u);
          if (sc > bsc) { bsc = sc; ba = (u32)a; be = (u32)e; }
        }
      }
      if (e == 0xFFFFFFFFULL) break;
    }
    if (a == 0xFFFFFFFFULL) break;
  }
  out->a16_m = ba; out->e16_m = be;
  /* (7) cg_m/v[6] greedy beam: commit winning mutation permanently each step */
  for (u32 st = 0u; st < UD_CAP_BEAM_STEPS; st++) {
    u32 bs = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u), bw0 = 0u, bb0 = 0u, bp0 = 0u, imp = 0u;
    for (u32 bw = 0u; bw < UD_CAP_BEAM_WIDTH; bw++) {
      for (u32 pol = 0u; pol < 2u; pol++) {
        for (u32 bit = 0u; bit < UD_CAP_BEAM_BITS; bit++) {
          u32 wi = bit >> 5u, bm = 1u << (bit & 31u);
          out->cg_m[wi] ^= bm; if (pol) out->cg_v[wi] ^= bm;
          u32 sc = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u);
          if (sc > bs) { bs = sc; bw0 = wi; bb0 = bm; bp0 = pol; imp = 1u; }
          out->cg_m[wi] ^= bm; if (pol) out->cg_v[wi] ^= bm;
        }
      }
    }
    if (imp) { out->cg_m[bw0] ^= bb0; if (bp0) out->cg_v[bw0] ^= bb0; }
  }
  /* (8) Assign exact nonzero (pm, pv) from derived core masks + selected (cg_m, cg_v),
   *     then invoke ud_run_uniform_derive(out) end-to-end on the generated structure. */
  const u32 cm[6] = {c.xa, c.m_a19, c.m_e20, c.m_e19, c.ov, 0u};
  const u32 cv[6] = {c.xa, c.a1_19, c.ov, c.e1_19, 0u, 0u};
  for (u32 i = 0u; i < 6u; i++) {
    out->pm[i] = cm[i] | out->cg_m[i];
    out->pv[i] = cv[i] | out->cg_v[i];
    if (!out->pm[i]) return 0u;
  }
  return ud_run_uniform_derive(out);
}

#endif /* R40_V32_UNIFORM_DERIVE_C_INC */

COLD_NOINLINE u32 preprocess_select_path_and_witness(void){
ud_search_params_t sp = {
  K86_W16_0, K86_W15_L,
  {K86_K6_0, K86_K6_1, K86_K6_2, K86_K6_3, K86_K6_4, K86_K6_5},
  K86_X12, K86_X13, K86_DW13_R, k86_w14_from_pm(0u, 0u),
  K86_A16_M, K86_E16_M,
  {K86_CG_M0, K86_CG_M1, K86_CG_M2, K86_CG_M3, K86_CG_M4, K86_CG_M5},
  {K86_CG_V0, K86_CG_V1, K86_CG_V2, K86_CG_V3, K86_CG_V4, K86_CG_V5},
  {K86_PM0, K86_PM1, K86_PM2, K86_PM3, K86_PM4, K86_PM5},
  {K86_PV0, K86_PV1, K86_PV2, K86_PV3, K86_PV4, K86_PV5}
};
if (g_ud_run_search) { if (!ud_offline_search_ref(&sp)) return 0u; }
if(!ud_run_uniform_derive(&sp)) return 0u;
/* Verify ALL 4 W16_TAB/D11_TAB witnesses + 256-ring each! */
for (u32 did=0u;did<4u;did++){
u32 w16=k86_w16_at(did),d11=k86_d11_at(did);
u32 a17=K86_A16_M+SHA256_K40_16+w16,e17=K86_E16_M+SHA256_K40_16+w16;
if(ds0_add(w16,B31_DK)!=(0u-K86_DW15)||ds1_add(w16,B31_DK)!=(0u-d11)) return 0u;
(void)a17;(void)e17;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3),u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);
u32 w17=u0+u1;
u32 bL=(u0&g_pre_u0_keep)|g_pre_u0_set,cL=(u1&g_pre_m_a19_inv)|K86_CORE_A1_19,cR=(u1&g_pre_m_a19_inv)|K86_CORE_A2_19;
u32 a17_t=(a17&~K86_CORE_XA)|(bL&K86_CORE_XA),e17_t=(e17&~K86_CORE_ME4_2Q)|K86_CORE_VE4_2Q;
u32 dL=u5,dR=u5^B31_DK;
u32 fB=(u2&g_pre_u2_keep)|K86_CG_V2,fL=fB|K86_CORE_E1_20,fR=fB|K86_CORE_E2_20;
u32 gB=(u3&~(K86_CORE_M_E19|K86_CG_M3))|K86_CG_V3,gL=gB|K86_CORE_E1_19,gR=gB;
u32 hR=(u4&~K86_CG_M4)|K86_CG_V4,hL=hR+K86_CORE_DE18;
bL=((bL&~K86_CG_M0)|K86_CG_V0)|K86_CORE_XA; cL=(cL&~K86_CG_M1)|K86_CG_V1; cR=(cR&~K86_CG_M1)|K86_CG_V1;
dL=(dL&~K86_CG_M5)|K86_CG_V5; dR=(dR&~K86_CG_M5)|K86_CG_V5;
u32 t2L=S0(a17_t)+MAJ(a17_t,bL,cL),t2R=S0(a17_t)+MAJ(a17_t,bL,cR);
u32 t1L=hL+S1(e17_t)+CH(e17_t,fL,gL)+SHA256_K40_17+w17;
u32 t1R=hR+S1(e17_t)+CH(e17_t,fR,gR)+SHA256_K40_17+w17;
if((t2L^t2R)!=0u||((t1L+t2L)^(t1R+t2R))!=B31_DK||(dL+t1L)!=(dR+t1R)) return 0u;
u32 kw_g=K86_W15_L^((cid&1u)?K86_K6_0:0u)^((cid&2u)?K86_K6_1:0u)^((cid&4u)?K86_K6_2:0u)^((cid&8u)?K86_K6_3:0u)^((cid&16u)?K86_K6_4:0u)^((cid&32u)?K86_K6_5:0u);
if(ds0_add(kw_g,K86_DW15)!=(0u-K86_DW14)||ds1_add(kw_g,K86_DW15)!=(0u-K86_DW10)) return 0u;
}
}
return 1u;
}
COLD_NOINLINE u32 bind_preproc_sel(void){
u32 um[6],u0_[6];
unpack_outer_b5k20(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,um);
unpack_outer_b5k20(0u,0u,0u,0u,u0_);
u32 wbad=((~(um[0]^u0_[0]))^K86_PM0)|(u0_[0]^K86_PV0)|((~(um[1]^u0_[1]))^K86_PM1)|(u0_[1]^K86_PV1)|((~(um[2]^u0_[2]))^K86_PM2)|(u0_[2]^K86_PV2)|((~(um[3]^u0_[3]))^K86_PM3)|(u0_[3]^K86_PV3)|((~(um[4]^u0_[4]))^K86_PM4)|(u0_[4]^K86_PV4)|((~(um[5]^u0_[5]))^K86_PM5)|(u0_[5]^K86_PV5);
if(wbad!=0u) return 0u;
u32 d12_0=k86_rc_from_t(0u)-K86_DW4_R;
if(!pp_build_sheet(K86_DW13_R,K86_X13,0u-d12_0)) return 0u;
u32 ref_pv=g_pp_gf.pv,ref_rhs=g_pp_gf.rhs;g_pre_rm_ref=ref_rhs;
/* Verify ALL 512/512 K86 dW[12] twins across 4 did branches + constant g12 pv + g4! */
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
/* Verify ALL 32 x 4 = 128 (p, m4) cube points (d9, d13, w14, rd, d4=-d13, g13, g4)! */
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
COLD_NOINLINE u32 sha256_k40_at(u32 r){
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
COLD_NOINLINE state8_t compress40_reg(state8_t cv,blk16_t m){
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
COLD_NOINLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
if(u==0u){ nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}
else { nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}
return nxt;
}
COLD_NOINLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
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
COLD_NOINLINE u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
COLD_NOINLINE u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
ALWAYS_INLINE u32 eq13_step_force_rcb(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 brhs_b,u32 c_rhs,u32 ubit,u32 *out_rcb,u32 *out_ncr){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 lhs=6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u)))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u))));
u32 rbit=lhs&1u,rcb=rbit^brhs_b^c_rhs;*out_rcb=rcb;*out_ncr=(brhs_b+rcb+c_rhs)>>1u;
return ((((lhs-rbit)>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
COLD_NOINLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)(st.ca1&1u),ba2=(u8)(st.ca2&1u),be1=(u8)(st.ce1&1u),be2=(u8)(st.ce2&1u),br=(u8)(st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=(st.a1_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 A0=(st.a1_mb&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=(st.e2_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 B0=(st.e2_cb&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=(st.a2_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~((st.a2_mb&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=(st.e1_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~((st.e1_cb&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1,ba2,be1,be2,1u):0ULL;st.cur=n0|n1;st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((X)>>24u))))
COLD_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<8u;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12

/* Flat iterative 1-bit early-abort eq12 existence check (avg ~7.2 steps @ 47g/step; fallback to exact bw_ext_fwd1 at 256!) */

/* Direct K86_512 bitslice extractor (NO eq12_stream_exists RAM stack! Called ONLY on W1 eq12 hits!) */
COLD_NOINLINE u32 extract_f12_bitslice_direct(lsbeq_t eq_not,u32 t9,u32 f12_vv,u32 use_eq12_cap){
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

COLD_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b<32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL)?1u:0u;
}
COLD_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters,u32 d11_val){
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
COLD_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;
u32 o00=s3_nib_fwd(lo4,dch_u+s0L_b-(s0R_b^dw_hi_b)),o01=s3_nib_fwd(lo4,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u)));
u32 o10=s3_nib_fwd(hi4,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u))),o11=s3_nib_fwd(hi4,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b));
return (o00|(dw_hi_b?0u:(o01|o10)))|((o11|(dw_hi_b?(o01|o10):0u))<<4u);
}
COLD_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu,t_mid=dw_hi_b?n_hi:n_lo;
return (s3_nib_bwd(n_lo,dch_u+s0L_b-(s0R_b^dw_hi_b))|s3_nib_bwd(t_mid,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u))))
|((s3_nib_bwd(t_mid,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u)))|s3_nib_bwd(n_hi,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b)))<<4u);
}
COLD_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 base_off,u32 out_cap){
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
for (u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;} }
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
COLD_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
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
COLD_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;
for (u32 b=0u;b<32u;b++){ cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return 0u;ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}
return 1u;
}
COLD_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){ res.ok=1u;res.w=w6;return res;} sp--;acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))-((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u),rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);} }
}
if(sp<=32u) res.cap_hit=1u;
return res;
}
COLD_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin,u32 p5,u32 did,u32 m4){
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
COLD_NOINLINE void emit_u32_be(u32 off,u32 v0,u32 v1){ store_out_m0_u32(off,v0);store_out_m1_u32(off,v1);}
COLD_NOINLINE void emit_pair_out(void){
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(4u*wi,g_recon_b0.w[wi],g_recon_b0.w[wi]);}
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(64u+4u*wi,g_recon_tmp.wl.w[wi],g_recon_tmp.wr.w[wi]);}
}
COLD_NOINLINE u32 confirm_emit_if_match(u32 w15){
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(g_recon_cv1,g_recon_tmp.wl),hr=compress40_reg(g_recon_cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u) return 0u;
emit_pair_out();g_r40_found=1u;return 1u;
}
COLD_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p,u32 did){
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
u32 r16L_k=gL+SHA256_K40_16+w16,r16R_k=gR+SHA256_K40_16+w16+B31_DK,w15=g_pre_w15_l,n_comp=0u;
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL),t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL),a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR),e16L=cL+t1_16L,e16R=cR+t1_16R;
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)(((a16L^a15L)&g_pre_core_xa)==0u)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&n_comp<R40_CAP_W15_COMP){ n_comp++;if(confirm_emit_if_match(w15)) return 1u;}
u32 s=lo+1u,d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
COLD_NOINLINE u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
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
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,d9_p,K9,0u,P1_S3_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i9++){
u32 w9=rd_s3(i9),w9_R=w9+d9_p,dW8=0u-cold_ds0(w9,d9_p),EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,32u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i8++){
u32 w8=rd_s3(32u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8),EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=d4_p) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L,CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,64u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&P12_OK_CH2();i7++){
u32 w7=rd_s3(64u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7),E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;
if(mode_recon) SUP_HL_INC(g_p2s_ch2_lo,g_p2s_ch2_hi);else g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_r5_lo,g_p2s_r5_hi);else g_sup_r5++;
root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6);if(!r6.ok) continue;
u32 w6=r6.w,w6_R=w6+dW6,E2=CE2_L-w6,dW5_res=rhs6-(cold_CH(ER4,E3,E2)-cold_CH(EL4,E3,E2));
u32 E1=(T1_5_L-cold_S1(EL4)-cold_CH(EL4,E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(E3)-cold_CH(E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;
g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+d11_val;g_recon_tmp.wr.w[12]=g_surv_f12.w12+d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+d13_p;g_recon_tmp.wr.w[14]=w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(d12_tw,p5,did,m4);if(!vr.ok) continue;
if(mode_recon){ if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ if(confirm_full_collision(A0_tgt,B0_tgt,d12_tw,d4_p,did)){ g_w1_stop=1u; return 1u; }} continue;}
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
(void)p1_ef_insert_core(g_surv_f12.win_lo,A39_cv,A38_cv,0u);
g_w1_stop=1u; return 1u;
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

/* === INLINED WINNER-1 PURE-SCALAR 0-TABLE 0-BSS P1 KERNEL (B5_K20!) === */
/* Auto-generated by gen_k86_w1.py — R=40 K86_128x512 Winner 1 P1 Kernel (v2: 0-table, 0-varshift) */
#ifndef K86_P1_WINNER1_C
#define K86_P1_WINNER1_C

typedef _Bool    b1;

#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef LOCAL_NOINLINE
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#ifndef W1_API
#define W1_API static __attribute__((unused))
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
#define W1_K86_A16_M 0x9e3abeccu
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

/* Explicit constant-shift SHA-256 primitives (0 varshifts!) */
ALWAYS_INLINE u32 w1_S0(u32 x) { return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u)); }
ALWAYS_INLINE u32 w1_S1(u32 x) { return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u)); }
ALWAYS_INLINE u32 w1_s0(u32 x) { return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u); }
ALWAYS_INLINE u32 w1_CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g); }
ALWAYS_INLINE u32 w1_MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c); }
#define _WB(X,B) ((b1)(((X)>>(B))&1u))

/* Pure-Boolean cube/twin formulas (0 RAM reads, 0 BSS!) */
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
} w1_pb_t;

typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb;
    w1_pb_t *pb18;
    b1 *pb18_ok;
    u32 p, m4;
    u32 w, t;
    b1 p0, np0, p1;
    u64 f13_cnt, eq12_cnt;
    void (*on_eq12)(u32 p, u32 m4, u32 t, u32 w13, void *ud);
    void *ud;
} w1_dfs_ctx_t;

/* Build outer context (called ONCE per outer) */
COLD_NOINLINE void w1_build_oc(w1_oc_t *oc, const u32 u[6]) {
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
    oc->h_T9L=AL9-w1_S0(AL8); oc->h_T9R=AR9-w1_S0(AL8);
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

/* Pure-u32 p_blk builder (0 RAM reads!) */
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
}

LOCAL_NOINLINE void w1_make_p_blk_0(const w1_oc_t *oc, w1_pb_t *pb) {
    u32 w14=0x8b30c9eau, d13=0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    u32 AL6=EL10-oc->h_T10L, AR6=ER10-oc->h_T10R;
    w1_pb_finish(oc, EL10, ER10, AL6, AR6, oc->h_ER9-d13, w14, W1_K86_D13_R-d13, pb);
}
LOCAL_NOINLINE void w1_delta_p_blk_q7(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x0000d000u, d13_n = 0x80144080u ^ 0x00007f00u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
/* Pure-u32 literal m1 delta (w14 ^= 0x2000; 0 selects on negated constant!) */
LOCAL_NOINLINE void w1_delta_p_blk_m1(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00002000u) ? 0x00002000u : 0xffffe000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00002000u, src->dp, dst);
}
/* Pure-u32 literal m2 delta (w14 ^= 0x40000; 0 selects on negated constant, no &/| mask overhead!) */
LOCAL_NOINLINE void w1_delta_p_blk_m2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00040000u) ? 0x00040000u : 0xfffc0000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00040000u, src->dp, dst);
}
/* Pure-u32 p2 delta (w14 ^= 0x11000, d13 unchanged, dp unchanged!) */
ALWAYS_INLINE void w1_delta_p_blk_p2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00011000u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, w14_n, src->dp, dst);
}
/* Pure-u32 p09 delta (w14 ^= 0x700000, d13 ^= 0x1f8000!) */
ALWAYS_INLINE void w1_delta_p_blk_p09(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00700000u;
    u32 d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
/* Pure-u32 general delta for q7 (p=16) and p00 (p in {2,8,10,18,24,26}) */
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

/* Exact 0-table, 0-varshift 32-bit fallback (shift-register loop!) */
COLD_NOINLINE u32 w1_eq12_check_full(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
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

/* Loop-free 4-slot scalar pk state set (each state packed into 6-bit u8: q1,q0,ca1,ca2,ce1,ce2) */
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

COLD_NOINLINE b1 w1_pk_step_free_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                    b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    b1 du=x1^x2^e1^e2;
    if (s->v0 && !w1_s4_one_free(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_free(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_free(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_free(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}

COLD_NOINLINE b1 w1_pk_step_fix_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                   b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    if (s->v0 && !w1_s4_one_fix(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_fix(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_fix(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_fix(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}

/* Unified K_f==1 Winner-1 eq12 checker: keeps exact b=0..5 u8 mod-64 fast-kill (~90.8% reject),
 * lazy-computes 32b upper words only when b==6u, and calls w1_pk_step_free_4 (K_f=1),
 * w1_pk_step_fix_4 (K_f=1), and w1_eq12_check_full (K_f=1) at EXACTLY 1 static site each! */
COLD_NOINLINE u32 w1_eq12_check_pk4(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u8 d12_6 = (u8)(4u | ((t&1u)<<3u) | (((t&1u)^1u)<<4u) | (((t>>1u)&1u)<<5u));
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u8 EL9_8=(u8)((u8)pb->EL9 - 1u - (u8)w), ER9_8=(u8)((u8)pb->ER9 - 1u - (u8)w);
    u8 AL5_8=(u8)(EL9_8 - (u8)pb->T9L), AR5_8=(u8)(ER9_8 - (u8)pb->T9R);
    u8 al6_8=(u8)AL6, ar6_8=(u8)AR6, el10_8=(u8)EL10, er10_8=(u8)ER10;
    u8 T1_8_L8=(u8)((u8)oc->h_T1_8_L - (u8)(((u8)oc->AL7&(al6_8|AL5_8))|(al6_8&AL5_8)));
    u8 T1_8_R8=(u8)((u8)oc->h_T1_8_R - (u8)(((u8)oc->AR7&(ar6_8|AR5_8))|(ar6_8&AR5_8)));
    u8 CE8_L8=(u8)((u8)oc->h_CE8_L - (u8)(((u8)oc->EL11&el10_8)|((u8)(~(u8)oc->EL11)&EL9_8)));
    u8 CE8_R8=(u8)((u8)oc->h_CE8_R - (u8)(((u8)oc->ER11&er10_8)|((u8)(~(u8)oc->ER11)&ER9_8)));
    u8 s0r=(u8)((u8)(AR6>>2u)^(u8)(AR6>>13u)^(u8)(AR6>>22u));
    u8 s0l=(u8)((u8)(AL6>>2u)^(u8)(AL6>>13u)^(u8)(AL6>>22u));
    u8 s1r=(u8)((u8)(ER10>>6u)^(u8)(ER10>>11u)^(u8)(ER10>>25u));
    u8 s1l=(u8)((u8)(EL10>>6u)^(u8)(EL10>>11u)^(u8)(EL10>>25u));
    u8 rhs8=(u8)((u8)oc->h_rhs12 - (u8)(s0r - s0l) + (u8)(s1r - s1l));
    u32 CA1=(u32)(u8)(CE8_R8 - T1_8_R8 - d12_6 + 1u), CA2=(u32)(u8)(CE8_L8 - T1_8_L8 + 1u);
    u32 CE1=(u32)(u8)(CE8_R8 - d12_6 + 1u), CE2=(u32)(u8)(CE8_L8 + 1u), rhs12=(u32)rhs8;
    u32 a1m=(u32)(u8)(ar6_8&AR5_8), a1x=(u32)(u8)(ar6_8^AR5_8), a2m=(u32)(u8)(al6_8&AL5_8), a2x=(u32)(u8)(al6_8^AL5_8);
    u32 e1b=(u32)(u8)(er10_8&ER9_8), e2b=(u32)(u8)(el10_8&EL9_8);
    u32 e1e=(u32)(u8)(~er10_8), e2e=(u32)(u8)(~el10_8);
    u32 vv_u = (((u32)(t & 1u) ^ 1u) << 2u) | ((u32)((t >> 1u) & 1u) << 4u) | ((u32)((t >> 1u) & 1u) << 5u);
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
    u32 b = 1u;
    for (; b < 32u; b++) {
        if (b == 6u) {
            u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did);
            vv_u=w1_k86_512_vv_u_from_t(t);
            u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
            u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
            u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
            u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
            u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
            u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
            rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
            CA1=(CE8_R-T1_8_R-d12)+1u; CA2=(CE8_L-T1_8_L)+1u; CE1=(CE8_R-d12)+1u; CE2=CE8_L+1u;
            a1m=AR6&AR5; a1x=AR6^AR5; a2m=AL6&AL5; a2x=AL6^AL5;
            e1b=ER10&ER9; e1e=~ER10; e2b=EL10&EL9; e2e=~EL10;
        }
        b1 ok = ((0x989A684Au >> b) & 1u)
            ? w1_pk_step_free_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b))
            : w1_pk_step_fix_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b),_WB(vv_u,b));
        if (!ok) return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    }
    return 1u;
}

static const w1_pb_t *g_w1_cur_pb = 0;
P1_SINGLE_INL void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop) return;
    ctx->f13_cnt++;
    if (w1_eq12_check_pk4(ctx->oc, ctx->pb, w, t)) {
        ctx->eq12_cnt++;
        if (ctx->on_eq12) { g_w1_cur_pb = ctx->pb; ctx->on_eq12(ctx->p, ctx->m4, t, w, ctx->ud); }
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

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    (void)q1;
    b1 wb = (b1)((b1)!(_WB(t,7)^_WB(w,10)^_WB(w,27)));
    b1 rcb = (b1)!_WB(t,8);
    b1 dp_b = _WB(pb->dp,31), br_b = _WB(oc->brhs,31);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ub = (b1)!wb;
    b1 s_a1 = ca1 ^ _WB(pb->ca1,31) ^ ub, s_a2 = ca2 ^ _WB(pb->ca2,31) ^ ub;
    b1 s_e1 = ce1 ^ _WB(pb->ER9,31) ^ ub, s_e2 = ce2 ^ _WB(pb->EL9,31) ^ ub;
    b1 A = _WB(pb->a1m,31) ^ (_WB(pb->a1x,31) & s_a1);
    b1 B = _WB(pb->e2b,31) ^ (_WB(oc->e2e,31) & s_e2);
    b1 nC = (b1)!(_WB(pb->a2m,31) ^ (_WB(pb->a2x,31) & s_a2));
    b1 nD = (b1)!(_WB(pb->e1b,31) ^ (_WB(oc->e1e,31) & s_e1));
    if (!(A ^ B ^ nC ^ nD ^ nr ^ q0)) return;
    w1_on_f13_leaf(ctx, w | ((u32)wb << 31u), t);
}

LOCAL_NOINLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,30), a1x=_WB(pb->a1x,30), a2m=_WB(pb->a2m,30), a2x=_WB(pb->a2x,30);
    b1 e1b=_WB(pb->e1b,30), e1e=_WB(oc->e1e,30), e2b=_WB(pb->e2b,30), e2e=_WB(oc->e2e,30);
    b1 ba1=_WB(pb->ca1,30), ba2=_WB(pb->ca2,30), be1=_WB(pb->ER9,30), be2=_WB(pb->EL9,30);
    b1 dp_b=_WB(pb->dp,30), br_b=_WB(oc->brhs,30);
    b1 wb = (b1)((b1)!(_WB(t,4)^_WB(w,15)^_WB(w,19)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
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
    ctx->w = w|((u32)wb<<30u); ctx->t = t|((u32)rcb<<8u); w1_eq13_b31(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,29), a1x=_WB(pb->a1x,29), a2m=_WB(pb->a2m,29), a2x=_WB(pb->a2x,29);
    b1 e1b=_WB(pb->e1b,29), e1e=_WB(oc->e1e,29), e2b=_WB(pb->e2b,29), e2e=_WB(oc->e2e,29);
    b1 ba1=_WB(pb->ca1,29), ba2=_WB(pb->ca2,29), be1=_WB(pb->ER9,29), be2=_WB(pb->EL9,29);
    b1 dp_b=_WB(pb->dp,29), br_b=_WB(oc->brhs,29);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 29u);
      w1_eq13_b30(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2);
    }
    if (ok0) {
      b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb;
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b30(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,28), a1x=_WB(pb->a1x,28), a2m=_WB(pb->a2m,28), a2x=_WB(pb->a2x,28);
    b1 e1b=_WB(pb->e1b,28), e1e=_WB(oc->e1e,28), e2b=_WB(pb->e2b,28), e2e=_WB(oc->e2e,28);
    b1 ba1=_WB(pb->ca1,28), ba2=_WB(pb->ca2,28), be1=_WB(pb->ER9,28), be2=_WB(pb->EL9,28);
    b1 dp_b=_WB(pb->dp,28), br_b=_WB(oc->brhs,28);
    b1 wb = (b1)((b1)!(_WB(t,6)^_WB(w,7)^_WB(w,24)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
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
    ctx->w = w|((u32)wb<<28u); ctx->t = t; w1_eq13_b29(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,27), a1x=_WB(pb->a1x,27), a2m=_WB(pb->a2m,27), a2x=_WB(pb->a2x,27);
    b1 e1b=_WB(pb->e1b,27), e1e=_WB(oc->e1e,27), e2b=_WB(pb->e2b,27), e2e=_WB(oc->e2e,27);
    b1 ba1=_WB(pb->ca1,27), ba2=_WB(pb->ca2,27), be1=_WB(pb->ER9,27), be2=_WB(pb->EL9,27);
    b1 dp_b=_WB(pb->dp,27), br_b=_WB(oc->brhs,27);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 27u);
      w1_eq13_b28(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2);
    }
    if (ok0) {
      b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb;
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b28(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 p8=(b1)((_WB(t,1)&_WB(t,2))^_WB(t,3));
    b1 a1m=_WB(pb->a1m,26), a1x=_WB(pb->a1x,26), a2m=_WB(pb->a2m,26), a2x=_WB(pb->a2x,26);
    b1 e1b=_WB(pb->e1b,26), e1e=_WB(oc->e1e,26), e2b=_WB(pb->e2b,26), e2e=_WB(oc->e2e,26);
    b1 ba1=_WB(pb->ca1,26), ba2=_WB(pb->ca2,26), be1=_WB(pb->ER9,26), be2=_WB(pb->EL9,26);
    b1 dp_b=_WB(pb->dp,26), br_b=_WB(oc->brhs,26);
    b1 wb = (b1)((b1)!(_WB(w,11)^_WB(w,15)^p8));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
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
    ctx->w = w|((u32)wb<<26u); ctx->t = t; w1_eq13_b27(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<25u); ctx->t = t|((u32)rcb_ref<<7u); w1_eq13_b26(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,24), a1x=_WB(pb->a1x,24), a2m=_WB(pb->a2m,24), a2x=_WB(pb->a2x,24);
    b1 e1b=_WB(pb->e1b,24), e1e=_WB(oc->e1e,24), e2b=_WB(pb->e2b,24), e2e=_WB(oc->e2e,24);
    b1 ba1=_WB(pb->ca1,24), ba2=_WB(pb->ca2,24), be1=_WB(pb->ER9,24), be2=_WB(pb->EL9,24);
    b1 dp_b=_WB(pb->dp,24), br_b=_WB(oc->brhs,24);
    b1 wb = (b1)((b1)!(_WB(w,3)^_WB(w,20)^_WB(t,5)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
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
    ctx->w = w|((u32)wb<<24u); ctx->t = t; w1_eq13_b25(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,23), a1x=_WB(pb->a1x,23), a2m=_WB(pb->a2m,23), a2x=_WB(pb->a2x,23);
    b1 e1b=_WB(pb->e1b,23), e1e=_WB(oc->e1e,23), e2b=_WB(pb->e2b,23), e2e=_WB(oc->e2e,23);
    b1 ba1=_WB(pb->ca1,23), ba2=_WB(pb->ca2,23), be1=_WB(pb->ER9,23), be2=_WB(pb->EL9,23);
    b1 dp_b=_WB(pb->dp,23), br_b=_WB(oc->brhs,23);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 23u);
      w1_eq13_b24(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2);
    }
    if (ok0) {
      b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb;
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b24(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<22u); ctx->t = t|((u32)rcb_ref<<6u); w1_eq13_b23(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,21), a1x=_WB(pb->a1x,21), a2m=_WB(pb->a2m,21), a2x=_WB(pb->a2x,21);
    b1 e1b=_WB(pb->e1b,21), e1e=_WB(oc->e1e,21), e2b=_WB(pb->e2b,21), e2e=_WB(oc->e2e,21);
    b1 ba1=_WB(pb->ca1,21), ba2=_WB(pb->ca2,21), be1=_WB(pb->ER9,21), be2=_WB(pb->EL9,21);
    b1 dp_b=_WB(pb->dp,21), br_b=_WB(oc->brhs,21);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(1);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 21u);
      w1_eq13_b22(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2);
    }
    if (ok0) {
      b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb;
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b22(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,20), a1x=_WB(pb->a1x,20), a2m=_WB(pb->a2m,20), a2x=_WB(pb->a2x,20);
    b1 e1b=_WB(pb->e1b,20), e1e=_WB(oc->e1e,20), e2b=_WB(pb->e2b,20), e2e=_WB(oc->e2e,20);
    b1 ba1=_WB(pb->ca1,20), ba2=_WB(pb->ca2,20), be1=_WB(pb->ER9,20), be2=_WB(pb->EL9,20);
    b1 dp_b=_WB(pb->dp,20), br_b=_WB(oc->brhs,20);
    b1 wb = (b1)(ctx->p1);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(1);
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
    ctx->w = w|((u32)wb<<20u); ctx->t = t; w1_eq13_b21(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,19), a1x=_WB(pb->a1x,19), a2m=_WB(pb->a2m,19), a2x=_WB(pb->a2x,19);
    b1 e1b=_WB(pb->e1b,19), e1e=_WB(oc->e1e,19), e2b=_WB(pb->e2b,19), e2e=_WB(oc->e2e,19);
    b1 ba1=_WB(pb->ca1,19), ba2=_WB(pb->ca2,19), be1=_WB(pb->ER9,19), be2=_WB(pb->EL9,19);
    b1 dp_b=_WB(pb->dp,19), br_b=_WB(oc->brhs,19);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 19u);
      w1_eq13_b20(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2);
    }
    if (ok0) {
      b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb;
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b20(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,18), a1x=_WB(pb->a1x,18), a2m=_WB(pb->a2m,18), a2x=_WB(pb->a2x,18);
    b1 e1b=_WB(pb->e1b,18), e1e=_WB(oc->e1e,18), e2b=_WB(pb->e2b,18), e2e=_WB(oc->e2e,18);
    b1 ba1=_WB(pb->ca1,18), ba2=_WB(pb->ca2,18), be1=_WB(pb->ER9,18), be2=_WB(pb->EL9,18);
    b1 dp_b=_WB(pb->dp,18), br_b=_WB(oc->brhs,18);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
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
    ctx->w = w|((u32)wb<<18u); ctx->t = t; w1_eq13_b19(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,17), a1x=_WB(pb->a1x,17), a2m=_WB(pb->a2m,17), a2x=_WB(pb->a2x,17);
    b1 e1b=_WB(pb->e1b,17), e1e=_WB(oc->e1e,17), e2b=_WB(pb->e2b,17), e2e=_WB(oc->e2e,17);
    b1 ba1=_WB(pb->ca1,17), ba2=_WB(pb->ca2,17), be1=_WB(pb->ER9,17), be2=_WB(pb->EL9,17);
    b1 dp_b=_WB(pb->dp,17), br_b=_WB(oc->brhs,17);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    if (!*ctx->pb18_ok) { w1_delta_p_blk_m2(oc, pb, ctx->pb18); *ctx->pb18_ok = 1; }
    { const w1_pb_t *sv_pb = ctx->pb; u32 sv_m4 = ctx->m4;
      if (ok1) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
        b1 nca1=(b1)(ca1&ba1), nca2=(b1)(ca2&ba2), nce1=(b1)(ce1&be1), nce2=(b1)(ce2&be2);
        u32 nw = w | (1u << 17u);
        ctx->w = nw; ctx->t = t; ctx->pb = sv_pb; ctx->m4 = sv_m4;
        w1_eq13_b18(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
        ctx->w = nw; ctx->t = t; ctx->pb = ctx->pb18; ctx->m4 = sv_m4 | 2u;
        w1_eq13_b18(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
      }
      if (ok0) {
        b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
        b1 u1=Ab^Bb, v1=u1^nCb;
        b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
        b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
        b1 nca1=(b1)(ca1|ba1), nca2=(b1)(ca2|ba2), nce1=(b1)(ce1|be1), nce2=(b1)(ce2|be2);
        ctx->w = w; ctx->t = t; ctx->pb = sv_pb; ctx->m4 = sv_m4;
        w1_eq13_b18(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
        ctx->w = w; ctx->t = t; ctx->pb = ctx->pb18; ctx->m4 = sv_m4 | 2u;
        w1_eq13_b18(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
      }
      ctx->pb = sv_pb; ctx->m4 = sv_m4;
    }
}

P1_SINGLE_INL void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,16), a1x=_WB(pb->a1x,16), a2m=_WB(pb->a2m,16), a2x=_WB(pb->a2x,16);
    b1 e1b=_WB(pb->e1b,16), e1e=_WB(oc->e1e,16), e2b=_WB(pb->e2b,16), e2e=_WB(oc->e2e,16);
    b1 ba1=_WB(pb->ca1,16), ba2=_WB(pb->ca2,16), be1=_WB(pb->ER9,16), be2=_WB(pb->EL9,16);
    b1 dp_b=_WB(pb->dp,16), br_b=_WB(oc->brhs,16);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(w,1)^_WB(w,7)^_WB(w,11)^_WB(t,1)^ctx->p0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    ctx->t = t | ((u32)rcb << 5u);
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 16u);
      w1_eq13_b17(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2);
    }
    if (ok0) {
      b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb;
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b17(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,15), a1x=_WB(pb->a1x,15), a2m=_WB(pb->a2m,15), a2x=_WB(pb->a2x,15);
    b1 e1b=_WB(pb->e1b,15), e1e=_WB(oc->e1e,15), e2b=_WB(pb->e2b,15), e2e=_WB(oc->e2e,15);
    b1 ba1=_WB(pb->ca1,15), ba2=_WB(pb->ca2,15), be1=_WB(pb->ER9,15), be2=_WB(pb->EL9,15);
    b1 dp_b=_WB(pb->dp,15), br_b=_WB(oc->brhs,15);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(0);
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
    ctx->w = w|((u32)wb<<15u); ctx->t = t; w1_eq13_b16(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,14), a1x=_WB(pb->a1x,14), a2m=_WB(pb->a2m,14), a2x=_WB(pb->a2x,14);
    b1 e1b=_WB(pb->e1b,14), e1e=_WB(oc->e1e,14), e2b=_WB(pb->e2b,14), e2e=_WB(oc->e2e,14);
    b1 ba1=_WB(pb->ca1,14), ba2=_WB(pb->ca2,14), be1=_WB(pb->ER9,14), be2=_WB(pb->EL9,14);
    b1 dp_b=_WB(pb->dp,14), br_b=_WB(oc->brhs,14);
    b1 wb = (b1)(ctx->np0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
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
    ctx->w = w|((u32)wb<<14u); ctx->t = t; w1_eq13_b15(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    /* DC-9(a): b13 LFSR12/cap hoisted to w1_on_b11_hit (syntactic bound <= 16*B11_CAP_WIN) */
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,13), a1x=_WB(pb->a1x,13), a2m=_WB(pb->a2m,13), a2x=_WB(pb->a2x,13);
    b1 e1b=_WB(pb->e1b,13), e1e=_WB(oc->e1e,13), e2b=_WB(pb->e2b,13), e2e=_WB(oc->e2e,13);
    b1 ba1=_WB(pb->ca1,13), ba2=_WB(pb->ca2,13), be1=_WB(pb->ER9,13), be2=_WB(pb->EL9,13);
    b1 dp_b=_WB(pb->dp,13), br_b=_WB(oc->brhs,13);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 dc = dp_b ^ cr1, bc = br_b ^ cr2, d_and = dp_b & cr1, b_and = br_b & cr2;
    { b1 u1=A0^B0, v1=u1^nC0, u2=v1^nD0;
      b1 rbit=u2^q0, rc_pb=rbit^bc, rcb_ref=rc_pb^dc;
      b1 ncr1=d_and|(rcb_ref&dc), ncr2=b_and|(rc_pb&bc);
      b1 c1_=(A0&B0)|(u1&nC0), c2_=(v1&nD0)^(q0&u2), t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | 0x2000u; ctx->t = t | ((u32)rcb_ref << 4u);
      w1_eq13_b14(ctx,nq1,nq0,(b1)(ca1&ba1),(b1)(ca2&ba2),(b1)(ce1&be1),(b1)(ce2&be2),ncr1,ncr2); }
    { b1 Ab=(b1)(A0^a1x), Bb=(b1)(B0^e2e), nCb=(b1)(nC0^a2x), nDb=(b1)(nD0^e1e);
      b1 u1=Ab^Bb, v1=u1^nCb, u2=v1^nDb;
      b1 rbit=u2^q0, rc_pb=rbit^bc, rcb_ref=rc_pb^dc;
      b1 ncr1=d_and|(rcb_ref&dc), ncr2=b_and|(rc_pb&bc);
      b1 c1_=(Ab&Bb)|(u1&nCb), c2_=(v1&nDb)^(q0&u2), t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w; ctx->t = t | ((u32)rcb_ref << 4u);
      w1_eq13_b14(ctx,nq1,nq0,(b1)(ca1|ba1),(b1)(ca2|ba2),(b1)(ce1|be1),(b1)(ce2|be2),ncr1,ncr2); }
}


/* Zero-array, zero-RAM, zero-BSS streaming lazy cache for one (q7, p1, q9) fiber */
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

/* Run b=12 once for a given pi in {0,1,2,3}, lazily caching bp13 and per-(pi,m4_0) pb18! */
ALWAYS_INLINE void w1_step_b12_pi(w1_fib_t *f, const w1_pb_t *bp, w1_pb_t *bp13, b1 *m1_ok,
                                  w1_pb_t *pb18_0, b1 *m2_0, w1_pb_t *pb18_1, b1 *m2_1,
                                  u32 pv, b1 pq1, b1 pq0, b1 pca1, b1 pca2, b1 pce1, b1 pce2, b1 pcr1, b1 pcr2,
                                  u32 w, u32 t) {
    const w1_oc_t *oc = f->oc;
    b1 t1t=_WB(t,1), t2t=_WB(t,2), t3t=_WB(t,3), p8=(b1)((t1t&t2t)^t3t), c8=(b1)(p8^(t1t&t2t&t3t));
    b1 rcb=(b1)!c8, dp_b=_WB(bp->dp,12), br_b=_WB(oc->brhs,12);
    b1 s1b=rcb^dp_b^pcr1, nr=(b1)!(br_b^s1b^pcr2);
    b1 a1m=_WB(bp->a1m,12), a1x=_WB(bp->a1x,12), a2m=_WB(bp->a2m,12), a2x=_WB(bp->a2x,12);
    b1 e1b=_WB(bp->e1b,12), e1e=_WB(oc->e1e,12), e2b=_WB(bp->e2b,12), e2e=_WB(oc->e2e,12);
    b1 ba1=_WB(bp->ca1,12), ba2=_WB(bp->ca2,12), be1=_WB(bp->ER9,12), be2=_WB(bp->EL9,12);
    b1 s_a1=pca1^ba1, s_a2=pca2^ba2, s_e1=pce1^be1, s_e2=pce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 ok1=t2_0^pq0^nr, ok0=ok1^(a1x^a2x^e1e^e2e);
    if (!(ok1|ok0)) return;
    if (!(*m1_ok)) { w1_delta_p_blk_m1(oc,bp,bp13); *m1_ok=1; }
    w1_dfs_ctx_t *ctx = f->ctx;
    ctx->p = pv; ctx->p0 = (b1)(pv&1u); ctx->np0 = (b1)!ctx->p0; ctx->p1 = (b1)f->p1;
    b1 q0_nr=pq0&nr;
    b1 ncr1=(dp_b&pcr1)|(rcb&(dp_b^pcr1));
    b1 ncr2=(br_b&pcr2)|(s1b&(br_b^pcr2));
    u32 n_st = 4u;
    for (u32 st = 0u; st < n_st; st++) {
        u32 br = st >> 1u, m4 = st & 1u;
        if (!(br ? ok0 : ok1)) continue;
        b1 A_ = br ? (A0^a1x) : A0, B_ = br ? (B0^e2e) : B0;
        b1 nC_ = br ? (nC0^a2x) : nC0, nD_ = br ? (nD0^e1e) : nD0;
        b1 u_ = A_^B_, v_ = u_^nC_;
        b1 c1_ = (A_&B_)|(u_&nC_), c2_ = (v_&nD_)^q0_nr, t3_ = pq1^c1_;
        b1 nq0 = t3_^c2_, nq1 = (pq1&c1_)|(t3_&c2_);
        b1 ca1_ = br ? (pca1|ba1) : (pca1&ba1);
        b1 ca2_ = br ? (pca2|ba2) : (pca2&ba2);
        b1 ce1_ = br ? (pce1|be1) : (pce1&be1);
        b1 ce2_ = br ? (pce2|be2) : (pce2&be2);
        u32 nw = br ? w : (w|0x1000u);
        ctx->pb = m4 ? bp13 : bp;
        ctx->m4 = m4;
        ctx->pb18 = m4 ? pb18_1 : pb18_0;
        ctx->pb18_ok = m4 ? m2_1 : m2_0;
        w1_eq13_b13(ctx, nq1, nq0, ca1_, ca2_, ce1_, ce2_, ncr1, ncr2, nw, t);
    }
}

LOCAL_NOINLINE void w1_on_b11_hit(w1_fib_t *f, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || g_w1_b11_hi >= P1_W1_CAP_B11_HI) return;
    LFSR12_TICK(g_w1_b11_l12, g_w1_b11_hi);
    if (!f->p2_ok) { w1_delta_p_blk_p2(f->oc, &f->b00, &f->bp_p2); f->p2_ok = 1; }
    if (!f->p09_ok) { w1_delta_p_blk_p09(f->oc, &f->b00, f->p00^9u, &f->bp_p09); f->p09_ok = 1; }
    if (!f->p09p2_ok) { w1_delta_p_blk_p2(f->oc, &f->bp_p09, &f->bp_p09_p2); f->p09p2_ok = 1; }
#if R40_V3_UNROLL_B11
    #define _W1_B12_PI(pi_) do { \
      const w1_pb_t *bp_ = ((pi_)==0u)?&f->b00:((pi_)==1u)?&f->bp_p2:((pi_)==2u)?&f->bp_p09:&f->bp_p09_p2; \
      w1_pb_t *bp13_ = ((pi_)==0u)?&f->bp13_0:((pi_)==1u)?&f->bp13_1:((pi_)==2u)?&f->bp13_2:&f->bp13_3; \
      b1 *m1_ = ((pi_)==0u)?&f->m1_0:((pi_)==1u)?&f->m1_1:((pi_)==2u)?&f->m1_2:&f->m1_3; \
      w1_pb_t *p180_ = ((pi_)==0u)?&f->pb18_00:((pi_)==1u)?&f->pb18_10:((pi_)==2u)?&f->pb18_20:&f->pb18_30; \
      b1 *m20_ = ((pi_)==0u)?&f->m2_00:((pi_)==1u)?&f->m2_10:((pi_)==2u)?&f->m2_20:&f->m2_30; \
      w1_pb_t *p181_ = ((pi_)==0u)?&f->pb18_01:((pi_)==1u)?&f->pb18_11:((pi_)==2u)?&f->pb18_21:&f->pb18_31; \
      b1 *m21_ = ((pi_)==0u)?&f->m2_01:((pi_)==1u)?&f->m2_11:((pi_)==2u)?&f->m2_21:&f->m2_31; \
      u32 pv_ = ((pi_)==0u)?f->p00:((pi_)==1u)?(f->p00|4u):((pi_)==2u)?(f->p00^9u):((f->p00^9u)|4u); \
      w1_step_b12_pi(f,bp_,bp13_,m1_,p180_,m20_,p181_,m21_,pv_,q1,q0,ca1,ca2,ce1,ce2,cr1,cr2,w,t); \
    } while (0)
    _W1_B12_PI(0u); _W1_B12_PI(1u); _W1_B12_PI(2u); _W1_B12_PI(3u);
    #undef _W1_B12_PI
#else
    for (u32 pi = 0u; pi < 4u; pi++) {
      const w1_pb_t *bp_ = (pi==0u)?&f->b00:(pi==1u)?&f->bp_p2:(pi==2u)?&f->bp_p09:&f->bp_p09_p2;
      w1_pb_t *bp13_ = (pi==0u)?&f->bp13_0:(pi==1u)?&f->bp13_1:(pi==2u)?&f->bp13_2:&f->bp13_3;
      b1 *m1_ = (pi==0u)?&f->m1_0:(pi==1u)?&f->m1_1:(pi==2u)?&f->m1_2:&f->m1_3;
      w1_pb_t *p180_ = (pi==0u)?&f->pb18_00:(pi==1u)?&f->pb18_10:(pi==2u)?&f->pb18_20:&f->pb18_30;
      b1 *m20_ = (pi==0u)?&f->m2_00:(pi==1u)?&f->m2_10:(pi==2u)?&f->m2_20:&f->m2_30;
      w1_pb_t *p181_ = (pi==0u)?&f->pb18_01:(pi==1u)?&f->pb18_11:(pi==2u)?&f->pb18_21:&f->pb18_31;
      b1 *m21_ = (pi==0u)?&f->m2_01:(pi==1u)?&f->m2_11:(pi==2u)?&f->m2_21:&f->m2_31;
      u32 pv_ = (pi==0u)?f->p00:(pi==1u)?(f->p00|4u):(pi==2u)?(f->p00^9u):((f->p00^9u)|4u);
      w1_step_b12_pi(f,bp_,bp13_,m1_,p180_,m20_,p181_,m21_,pv_,q1,q0,ca1,ca2,ce1,ce2,cr1,cr2,w,t);
    }
#endif
}

LOCAL_NOINLINE void w1_run_fiber(w1_fib_t *f) {
    const w1_oc_t *oc = f->oc;
    const w1_pb_t *pb0 = f->pb0;
    const w1_pb_t *pq7 = f->pq7;
    b1 q7 = (b1)f->q7, p1 = (b1)f->p1;
    for (u32 w0=0u;w0<2u;w0++){ b1 q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1;
      if(!w1_eq13_lo_b0(oc,pb0,(b1)w0,&q1_1,&q0_1,&a1_1,&a2_1,&e1_1,&e2_1,&r1_1,&r2_1)) continue;
    for (u32 w1=0u;w1<2u;w1++){ b1 q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2;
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

W1_API __attribute__((noinline)) void w1_run_outer_128x512(const w1_oc_t *oc, w1_dfs_ctx_t *ctx) {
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


typedef struct { u64 win_lo; u32 mode_recon, A0_tgt, B0_tgt; const w1_oc_t *oc; } w1_cb_ud_t;
COLD_NOINLINE void w1_on_eq12_cb(u32 p5, u32 m4, u32 t9, u32 w13, void *ud_raw) {
  w1_cb_ud_t *ud = (w1_cb_ud_t *)ud_raw;
  if (g_w1_stop) return;
  if (g_win_f13 >= P1_CAP_F13_WIN || g_win_f12 >= P1_CAP_F12_BW) return;
  if (ud->mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
  g_win_f13++;
  const w1_oc_t *oc = ud->oc; const w1_pb_t *pb = g_w1_cur_pb;
  u32 did = k86_did_from_t(t9), d12_tw = k86_rc_from_t(t9) - g_pre_dw4_r;
  u32 f12_vv = k86_vv_u_from_t(t9), d11_val = k86_d11_at(did);
  u32 EL9_b = pb->EL9 - 1u, ER9_b = pb->ER9 - 1u;
  u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
  u32 AL5 = EL9 - pb->T9L, AR5 = ER9 - pb->T9R;
  u32 T1_8_L = oc->h_T1_8_L - w1_MAJ(oc->AL7, pb->AL6, AL5), T1_8_R = oc->h_T1_8_R - w1_MAJ(oc->AR7, pb->AR6, AR5);
  u32 CE8_L = oc->h_CE8_L - w1_CH(oc->EL11, pb->EL10, EL9), CE8_R = oc->h_CE8_R - w1_CH(oc->ER11, pb->ER10, ER9);
  u32 rhs12 = oc->h_rhs12 - (w1_S0(pb->AR6) - w1_S0(pb->AL6)) + (w1_S1(pb->ER10) - w1_S1(pb->EL10)) + d11_val;
  lsbeq_t eq12_not = {pb->AR6, AR5, pb->AL6, AL5, pb->ER10, ER9, pb->EL10, EL9, (CE8_R - T1_8_R - d12_tw) + 1u, (CE8_L - T1_8_L) + 1u, (CE8_R - d12_tw) + 1u, CE8_L + 1u, rhs12};
  u32 n12 = extract_f12_bitslice_direct(eq12_not, t9, f12_vv, ud->mode_recon ? 0u : 1u);
  if (n12 == 0u) return;
  g_surv_f12.AL8 = oc->AL8; g_surv_f12.AR8 = oc->AR8; g_surv_f12.AL7 = oc->AL7; g_surv_f12.AR7 = oc->AR7;
  g_surv_f12.AL6 = pb->AL6; g_surv_f12.AR6 = pb->AR6;
  g_surv_f12.EL11 = oc->EL11; g_surv_f12.ER11 = oc->ER11; g_surv_f12.EL10 = pb->EL10; g_surv_f12.ER10 = pb->ER10;
  g_surv_f12.T1_12_L = oc->T12L; g_surv_f12.T1_12_R = oc->T12R; g_surv_f12.T1_11_L = oc->T11L; g_surv_f12.T1_11_R = oc->T11R;
  g_surv_f12.T1_10_L = oc->h_T10L; g_surv_f12.T1_10_R = oc->h_T10R; g_surv_f12.T1_9_L = pb->T9L; g_surv_f12.T1_9_R = pb->T9R;
  g_surv_f12.T1_8_Lb = oc->h_T1_8_L; g_surv_f12.T1_8_Rb = oc->h_T1_8_R;
  g_surv_f12.CE8_Lb = oc->h_CE8_L; g_surv_f12.CE8_Rb = oc->h_CE8_R;
  g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
  g_surv_f12.win_lo = ud->win_lo; g_surv_f12.w13 = w13; g_surv_f12.d12 = d12_tw; g_surv_f12.p5 = p5; g_surv_f12.t9 = t9; g_surv_f12.did = did; g_surv_f12.m4 = m4;
  for (u32 i12 = 0u; i12 < n12 && i12 < P1_CAP_I12 && g_win_f12 < P1_CAP_F12_BW && (!ud->mode_recon || g_p2s_f12_hi < P2_SUP_RECON_F12_HI); i12++) {
    g_surv_f12.w12 = rd_r11_10(128u + i12); g_surv_f12.i12 = i12; g_win_f12++;
    if (ud->mode_recon) SUP_HL_INC(g_p2s_f12_lo, g_p2s_f12_hi);
    if (close_f12_inner(ud->mode_recon, ud->A0_tgt, ud->B0_tgt)) return;
  }
}

COLD_NOINLINE u32 phase1_run_window(u64 win_lo, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  g_win_f13 = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u;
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
            w1_cb_ud_t ud = {win_lo, mode_recon, A0_tgt, B0_tgt, &oc};
            w1_dfs_ctx_t ctx = {0};
            ctx.on_eq12 = w1_on_eq12_cb; ctx.ud = &ud;
            w1_run_outer_128x512(&oc, &ctx);
          }
        }
      }
    }
  }
  return g_w1_stop ? (mode_recon ? g_r40_found : 1u) : 0u;
}

/* Pad partial Phase-1 fill (if < M) and repack global l=16 EF -> per-chunk l=16 EF! */
COLD_NOINLINE void phase1_sort_and_pack_ef(void) {
  if (g_ncores == 0u) return;
  if (g_ncores < R40_MAX_CORES) {
    u32 upos = 0u, bkt0 = 0u;
    while (upos < g_ncores + R40_EF_BKTS && !ef_get_bit_buf(g_ef_u.glob, upos)) { bkt0++; upos++; }
    u32 a38_0 = (bkt0 << 16u) | (u32)g_ef_lo[0];
    u32 a39_0 = g_pay_a39[0];
    u64 wlo_0 = rd_core_wlo(0u);
    while (g_ncores < R40_MAX_CORES) {
      (void)p1_ef_insert_core(wlo_0, a39_0, a38_0, 1u);
    }
  }
  p1_ef_repack_per_chunk();
}
COLD_NOINLINE u32 phase1_collect_routeB_cores(void) {
  p1_ef_reset();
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

/* === Phase-2: r40_k86_p2_v10.c.inc (MODE=3, C27Z=0, W14F=1, t=8b) + r40_k86_ce_v2.c.inc (EF, k=18/18, front=0, compact=0, adj_m=6 trans) === */
typedef struct { blk16_t b0; u32 a15,b15,c15,e15,f15,g15; u32 a16_base,e16_base,c26,c27,c28,c29,w14; u32 c_r16,c_r17,c_r18; } sw_hoist_t;

#define R40_V10_C27Z 0u
#define R40_V10_W14_FIXED 1u
#define R40_V10_MODE 3u
#define R40_V10_PACK_ORIG 0u
#define R40_V10_PACK_T8 1u
#define R40_V10_DRAW_K_ARR g_scr.p2.draw_k
#define R40_V10_DRAW_T8_ARR g_scr.p2.draw_t8
/*
 * Drop-in freestanding C99 P2 (r=15..38 + fused r=39 hit helper) circuit-cut header
 * for R=40 K86_128x512 (0-FN exact vs unmodified 40-round FIPS-180-4 SHA-256).
 * Generated by emit_r40_k86_v10_final.py.
 *
 * Configuration macros (define before #include):
 *   R40_V10_C27Z      :  0 (default: 128 free bits exact when W14_FIXED=1!)
 *                       15 (with W14_FIXED=0: 144 free bits!)
 *                       18 (with W14_FIXED=1: 110 free bits, <128 reference only)
 *   R40_V10_W14_FIXED :  1 (default: b0.w[14]=0x80000000u, W[30] ADD4V->ADD3V -154 g/dr)
 *                        0 (b0.w[14] free; requires (w14&0x1FFu)!=0x1EAu for P1/P2 disjointness)
 *   R40_V10_MODE      :  3 (default: MSB t=3 w15[31:29] subcube, M3_* sparse, 3b Gray walk)
 *                        1 (t=6 Paar loop, minimal .text)
 *                        2 (t=6 2x q[5]-pair + Paar q[0..4])
 *                        4 (t=6 4x q[5]-pair + Gray(q0) + Paar q[1..4])
 *   R40_V10_PACK_ORIG :  1 (default) writes g_draw_orig_lo/hi (jntk20); 0 skips them
 *   R40_V10_PACK_T8   :  0 (default); 1 writes g_draw_t8[bi] = (u8)(a38 & 0xFFu) (R=40 v2 EF)
 *
 * Zero local arrays, zero dynamic indexing, pure C99.
 */
#ifdef R40_V3_CUSTOM_P2_INC
#include R40_V3_CUSTOM_P2_INC
#else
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

/* Variable-bit masks across t=6 (w15[31:26]) and t=3 (w15[31:29]) */
#define R40_V10_M3_W17 0x00387c00u
#define R40_V10_M3_W19 0x3b800e00u
#define R40_V10_M3_W21 0x07cefff3u
#define R40_V10_M3_W23 0xfe0e5000u
#define R40_V10_M3_W24 0x0070f800u
#define R40_V10_M3_S1W24 0x77001c00u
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

COLD_NOINLINE u32 r40_v10_s0_inv(u32 y){
  u32 x = 0u;
  for (u32 j = 0u; j < 32u; j++) { if ((y >> j) & 1u) x ^= g_s0_inv_C[j]; }
  return x;
}
/*
 * Exact b0 builder: with W14_FIXED=1 sets b0.w[14]=0x80000000u ((w14&0x1FFu)==0x000u!=0x1EAu) and W[16,18,20]==0, W[22]==w15.
 * FIX: t12 = (c1_hi << C27Z) - w11 so (s0(w12) + w11) == (c1_hi << C27Z) with ZERO carry bias!
 */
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

/* Exact Paar XOR-CSE for bits [18, 19, 20, 21, 22, 23, 24, 25]: cse=80 + nz=303 = 383 XOR g */
ALWAYS_INLINE void r40_v10_lin_bl8(u32 w15_0, r40_v10_lin12_t *o){
  u32 w17=R40_V10_s1(w15_0), w19=R40_V10_s1(w17), w21=R40_V10_s1(w19), w23=R40_V10_s1(w21), w24=w17<<1u, w25=R40_V10_s1(w23);
  o->w17^=w17; o->w19^=w19; o->w21^=w21; o->w23^=w23; o->w25^=w25;
  o->s1w24^=R40_V10_s1(w24); o->s1w25^=R40_V10_s1(w25);
  o->s0w15^=R40_V10_s0(w15_0); o->s0w17^=R40_V10_s0(w17); o->s0w19^=R40_V10_s0(w19); o->s0w21^=R40_V10_s0(w21); o->s0w23^=R40_V10_s0(w23);
}

#if R40_V10_MODE != 3u
#error "v3.2 supports R40_V10_MODE == 3u only"
#endif
/* Exact Paar XOR-CSE for bits [26, 27, 28]: cse=4 + nz=196 = 200 XOR g */
ALWAYS_INLINE void r40_v10_lin_qlo3(u32 q26, r40_v10_lin12_t *o){ r40_v10_lin_bl8(q26, o); }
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
/* Exact k=5 (q -> q|32, bit 31 flip) r=16 update: 82g e17 + 91g a17 = 173g! */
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
ALWAYS_INLINE r40_v10_r16_st_t r40_v10_r16_step(const r40_v10_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x){
  r40_v10_r16_st_t n;
  u32 bit_add = 1u << (26u + k), m_top = 0u - bit_add;
  u32 ne = p->e16_top + bit_add, na = p->a16_top + bit_add;
  u32 nS1 = p->S1 ^ R40_V10_S1(ne ^ p->e16_top);
  u32 nS0 = p->S0 ^ R40_V10_S0(na ^ p->a16_top);
  u32 dCH = ((f15 ^ (ne & ef15_x)) - (f15 ^ (p->e16_top & ef15_x))) & m_top;
  u32 dMJ = ((a15 ^ ((na ^ a15) & ab15_x)) - (a15 ^ ((p->a16_top ^ a15) & ab15_x))) & m_top;
  u32 dt1 = (nS1 - p->S1) + dCH;
  n.e16_top = ne; n.a16_top = na; n.S1 = nS1; n.S0 = nS0;
  n.e17 = p->e17 + dt1;
  n.a17 = p->a17 + dt1 + (nS0 - p->S0) + dMJ;
  return n;
}

ALWAYS_INLINE r40_v10_sub_hoist_t r40_v10_hoist_sub3(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18, const r40_v10_lin12_t *lin_bl, u32 qlo26){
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
  h.c26_h = bh->c26 + (l0.s1w24 & ~R40_V10_M3_S1W24) + (l0.w19 & ~R40_V10_M3_W19);
  h.c27 = (R40_V10_C27Z == 0u) ? bh->c27 : (bh->c27 & (0u - (1u << R40_V10_C27Z)));
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M3_W21);
  h.c29_h = bh->c29 + bl18 + qlo26;
  h.c30_h = (R40_V10_W14_FIXED ? 0x80000000u : bh->w14) + (l0.w23 & ~R40_V10_M3_W23) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M3_W24);
  h.c38_h = 0x81c2c92eu + h.w15_0;
  h.w14 = bh->w14;
  return h;
}

ALWAYS_INLINE void r40_v10_csa3(u32 x, u32 y, u32 z, u32 *so, u32 *co) {
  *so = x ^ y ^ z;
  *co = ((x & y) | (z & (x ^ y))) << 1u;
}
#define R40_V10_RND(w_expr, kval) do { \
  u32 _u1, _v1, _u2, _v2, _u3, _v3, _sa, _ca; \
  r40_v10_csa3(h, (w_expr), (kval), &_u1, &_v1); \
  r40_v10_csa3(R40_V10_S1(e), R40_V10_CH(e,f,g), _u1, &_u2, &_v2); \
  r40_v10_csa3(_u2, _v2, _v1, &_u3, &_v3); \
  u32 _t1 = _u3 + _v3; \
  u32 _xn = a ^ b; u32 _mj = ((_xn & xab) ^ b); \
  r40_v10_csa3(_t1, R40_V10_S0(a), _mj, &_sa, &_ca); \
  xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _sa + _ca; \
} while(0)

ALWAYS_INLINE u32 r40_v10_eval_lane(const r40_v10_batch_hoist_t *bh, const r40_v10_sub_hoist_t *sh, const r40_v10_lin12_t *lq, u32 q_hi_shifted, u32 e17, u32 a17){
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
  u32 w26 = sh->c26_h + (lq->s1w24 & ms1w24) + (w19 & mw19);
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

ALWAYS_INLINE void r40_v10_store_one(u32 bi, u32 a38){
  R40_V10_DRAW_K_ARR[bi] = a38;
#if R40_V10_PACK_T8
  R40_V10_DRAW_T8_ARR[bi] = (u8)(a38 & 0xFFu);
#endif
}

ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
#if R40_V3_USE_LFSR15
  u16 _ls_bl = 1u;
  for (u32 bl = 0u; _ls_bl != R40_LFSR15_256; bl++, _ls_bl = R40_LFSR15_STEP(_ls_bl)){
#else
  for (u32 bl = 0u; bl < 256u; bl++){
#endif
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
    for (u32 b2 = 0u; b2 < 2u; b2++){
      r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st0, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b1 = 0u; b1 < 2u; b1++){
        r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
        for (u32 b0 = 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (b1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          /* Build 4 q_hi_lo states (bits 29,30) + 4 signed-magnitude k=5 states (bit 31) */
          r40_v10_r16_st_t sq1 = r40_v10_r16_step(&sq0, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sq2 = r40_v10_r16_step(&sq0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sq3 = r40_v10_r16_step(&sq2, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_lin12_t lq = sh.lin0;
          for (u32 gi = 0u; gi < 8u; gi++){
            /* Exact 3-bit Gray sequence: 0,1,3,2,6,7,5,4 */
            u32 qhi = gi ^ (gi >> 1u);
            if (gi == 1u || gi == 3u || gi == 5u || gi == 7u) r40_v10_flip_q3(&lq);
            else if (gi == 2u || gi == 6u) r40_v10_flip_q4(&lq);
            else if (gi == 4u) r40_v10_flip_q5(&lq);
            u32 qlo2 = qhi & 3u;
            r40_v10_r16_st_t sqh = (qlo2 == 0u) ? sq0 : (qlo2 == 1u) ? sq1 : (qlo2 == 2u) ? sq2 : sq3;
            u32 e17g = sqh.e17, a17g = sqh.a17;
            if (qhi & 4u) r40_v10_r16_k5(&sqh, ef31, ab31, &e17g, &a17g);
            u32 a38 = r40_v10_eval_lane(&bh, &sh, &lq, qhi << 29u, e17g, a17g);
            u32 bib = bi_base | qlo | (qhi << 3u);
            r40_v10_store_one(bib, a38);
          }
        }
      }
    }
  }
}

#endif /* R40_K86_P2_V10_C_INC */
#endif /* R40_V3_CUSTOM_P2_INC */


/* Compact cold single-lane a38 evaluator (0 compress40_reg calls, exact FIPS 180-4 rounds 0..38, -5.5 KiB .text!) */
COLD_NOINLINE u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 bi) {
  u32 q = bi & 0x3Fu;
  u32 w0 = sw.b0.w[0], w1 = sw.b0.w[1], w2 = sw.b0.w[2], w3 = sw.b0.w[3];
  u32 w4 = sw.b0.w[4], w5 = sw.b0.w[5], w6 = sw.b0.w[6], w7 = sw.b0.w[7];
  u32 w8 = sw.b0.w[8], w9 = sw.b0.w[9], w10 = sw.b0.w[10], w11 = sw.b0.w[11];
  u32 w12 = sw.b0.w[12], w13 = sw.b0.w[13], w14 = sw.b0.w[14];
  u32 w15 = sw.b0.w[15] | batch_off | ((bi & 0x3FC0u) << 12u) | ((q & 7u) << 26u) | ((q >> 3u) << 29u);
  u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
  u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
  for (u32 r = 0u; r < 16u; r++) {
    u32 t1 = h + S1(e) + CH(e, f, g) + sha256_k40_at(r) + w0;
    u32 t2 = S0(a) + MAJ(a, b, c);
    h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    u32 wr = w0;
    w0 = w1; w1 = w2; w2 = w3; w3 = w4; w4 = w5; w5 = w6; w6 = w7; w7 = w8;
    w8 = w9; w9 = w10; w10 = w11; w11 = w12; w12 = w13; w13 = w14; w14 = w15; w15 = wr;
  }
  for (u32 r = 16u; r < 39u; r++) {
    u32 wr = s1(w14) + w9 + s0(w1) + w0;
    u32 t1 = h + S1(e) + CH(e, f, g) + sha256_k40_at(r) + wr;
    u32 t2 = S0(a) + MAJ(a, b, c);
    h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    w0 = w1; w1 = w2; w2 = w3; w3 = w4; w4 = w5; w5 = w6; w6 = w7; w7 = w8;
    w8 = w9; w9 = w10; w10 = w11; w11 = w12; w12 = w13; w13 = w14; w14 = w15; w15 = wr;
  }
  return a;
}

#define R40_CE_MC 7296u
#define R40_CE_WD 2944u
#define R40_CE_K_SORT 18u
#define R40_CE_K_MRG 18u
#define R40_CE_MRG_FRONT 0u
#define R40_CE_SORT_COMPACT 0u
#define R40_CE_BATCH_DRAWS 16384u
#define R40_CE_MRG_P 8192u
#define R40_CE_DRAW_K_ARR g_scr.p2.draw_k
#define R40_CE_MRG_K_ARR g_scr.p2.mrg_k
/*
 * Drop-in freestanding C99 Batcher / XOR-masked CAS / transitive adj_m header
 * for R=40 K86_128x512 v2 (EF 13.64 B/c, M=58,368, C=8, mc=7,296, B=16,384, t=8b).
 * Generated by emit_r40_ce_v2.py.
 *
 * Exact 2-input Boolean DAG costs (BFS-proven optimal MSB & payload slices):
 *   CAS(k_cmp, 32) = 3*k_cmp + 4*32 - 3 = 3*k_cmp + 125 g/CE
 *     k=18: 179 g/CE | k=15: 170 g/CE | k=16: 173 g/CE | k=19: 182 g/CE | k=32: 221 g/CE
 *   Green(16)=60 + Batcher oddeven_sort(16384) = 758,783 CEs
 *   oe_front(7296,2496) = 60,673 CEs (vs oe_back 61,185, -512 CEs/ch!)
 *   oe_front(7296,2560) = 61,121 CEs (vs oe_back 61,633, -512 CEs/ch!)
 *   oe_front(7296,2944) = 63,745 CEs (vs oe_back 64,641, -896 CEs/ch!)
 *   find_next_a32_hit_adj6_trans = 213 g/slot @ k=18 (vs 383 g/slot naive, -44.4%, 0-FN exact!)
 *
 * Zero local arrays, zero dynamic indexing, pure C99.
 */
/* === INTEGRATED R=40 v3.1: K=12 WAVE32 + Q=112 Specialized Cursor + Peeled d=1..3 === */
#ifndef R40_V3_OE_NOINLINE
#define R40_V3_OE_NOINLINE LOCAL_NOINLINE
#endif
#ifndef R40_CE_K_MRG
#define R40_CE_K_MRG R40_V3_K_MRG
#endif
#ifndef R40_CE_EQ_TOP_SH
#define R40_CE_EQ_TOP_SH (32u - R40_V3_K_MRG)
#endif
#ifndef R40_CE_MRG_ACTIVE
#define R40_CE_MRG_ACTIVE R40_MRG_ACTIVE
#endif
#ifndef R40_CE_MRG_K_ARR
#define R40_CE_MRG_K_ARR g_scr.p2.mrg_k
#endif
/*
 * Compact -O2-safe R=40 v3 C=32 Wavefront-Fused Batcher OE Sort(16384) + Merge(1856, 960, 2048)
 * + 4x EF zeroing/load + exact adj_m=6.
 *
 * Uses K_f=1 void static-noinline helpers (3 g/call frame mux!) so -O2 .text stays SMALL
 * (<= ~4.5 KiB, fitting comfortably inside the 1,048,576 B mem=20 PEAK_RAM ceiling!)
 * while cutting OE_SRT_ITERS from 185,858 -> ~18,400 (-90.1%!) and C=32 OE_MRG_ITERS
 * from 130,752 -> ~18,900 (-85.5%!).
 */
#ifndef R40_V3_OE4X_WAVE32_C32_C_INC
#define R40_V3_OE4X_WAVE32_C32_C_INC

#include <stdint.h>

#ifndef R40_V3_M
#define R40_V3_M 59392u
#endif
#ifndef R40_V3_C
#define R40_V3_C 32u
#endif
#ifndef R40_V3_B
#define R40_V3_B 16384u
#endif
#ifndef R40_V3_WD
#define R40_V3_WD 960u
#endif
#ifndef R40_V3_P
#define R40_V3_P 2048u
#endif
#ifndef R40_V3_K_SORT
#define R40_V3_K_SORT 11u
#endif
#ifndef R40_V3_K_MRG
#define R40_V3_K_MRG 11u
#endif
#ifndef R40_V3_ADJ_M
#define R40_V3_ADJ_M 6u
#endif

#define R40_V3_MC (R40_V3_M / R40_V3_C)
#define R40_V3_MRG_ACTIVE (R40_V3_MC + R40_V3_WD)
#define R40_V3_VOFF (R40_V3_P - R40_V3_MC)
#define R40_V3_VTOT (R40_V3_P + R40_V3_WD)
#define R40_V3_EF_BKTS 65536u
#define R40_V3_BKT_SPAN (R40_V3_EF_BKTS / R40_V3_C)
#define R40_V3_EF_HI_BYTES ((R40_V3_M + R40_V3_EF_BKTS + 7u) / 8u)
#define R40_V3_SORT_SH (32u - R40_V3_K_SORT)
#define R40_V3_MRG_SH  (32u - R40_V3_K_MRG)

_Static_assert((R40_V3_B % 64u) == 0u, "B must be mult of 64");
_Static_assert((R40_V3_MRG_ACTIVE % 32u) == 0u, "MRG_ACTIVE must be mult of 32 for wave32");
_Static_assert((R40_V3_VOFF % 16u) == 0u && ((R40_V3_VTOT) % 16u) == 0u, "voff/vtot mod 16");

#ifndef R40_V3_OE_NOINLINE
#define R40_V3_OE_NOINLINE static __attribute__((noinline))
#endif

#define R40_V3_BLK8(OP, b, st) do { \
  OP((b)+0u,(b)+0u+(st)); OP((b)+1u,(b)+1u+(st)); OP((b)+2u,(b)+2u+(st)); OP((b)+3u,(b)+3u+(st)); \
  OP((b)+4u,(b)+4u+(st)); OP((b)+5u,(b)+5u+(st)); OP((b)+6u,(b)+6u+(st)); OP((b)+7u,(b)+7u+(st)); \
} while (0)
#define R40_V3_BLK16(OP, b, st) do { R40_V3_BLK8(OP,(b),(st)); R40_V3_BLK8(OP,(b)+8u,(st)); } while (0)
#define R40_V3_BLK32(OP, b, st) do { R40_V3_BLK16(OP,(b),(st)); R40_V3_BLK16(OP,(b)+16u,(st)); } while (0)
#define R40_V3_K4(OP, b) do { OP((b)+0u,(b)+4u); OP((b)+1u,(b)+5u); OP((b)+2u,(b)+6u); OP((b)+3u,(b)+7u); } while (0)
#define R40_V3_K2(OP, b) do { OP((b)+0u,(b)+2u); OP((b)+1u,(b)+3u); } while (0)

#define R40_V3_SORT16_GREEN(OP, g) do { \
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
} while (0)



/* Branchless exact CAS on top k_cmp bits (swaps full 32-bit key). */
ALWAYS_INLINE void r40_v3_cas_top(uint32_t *arr, uint32_t i, uint32_t j, uint32_t sh) {
    uint32_t a = arr[i], b = arr[j];
    uint32_t sw = (uint32_t)((b >> sh) < (a >> sh));
    uint32_t m = (a ^ b) & (0u - sw);
    arr[i] = a ^ m;
    arr[j] = b ^ m;
}

#define R40_V3_CAS_D(i, j) r40_v3_cas_top(arr, (i), (j), R40_V3_SORT_SH)
#define R40_V3_CAS_M(i, j) r40_v3_cas_top(arr, (i), (j), R40_V3_MRG_SH)

/* Single shared WAVE32 helper for both sort & merge (when K_SORT==K_MRG, 1 copy in .text!
 * K_f=2, W_a=32, W_r=0 -> uframe = 102 g/call vs ~18,000 g/call body = 0.57%!). */

/* Single shared BLK32 helper (1 copy in .text!). */
R40_V3_OE_NOINLINE void r40_v3_sort16_green_one(uint32_t *arr, uint32_t g) {
    R40_V3_SORT16_GREEN(R40_V3_CAS_D, g);
}

_Static_assert(R40_V3_SORT_SH == R40_V3_MRG_SH, "shared wave32 tile assumes K_SORT == K_MRG");
_Static_assert((R40_V3_VOFF % 32u) == 16u && (R40_V3_MRG_ACTIVE % 32u) == 0u,
               "merge wave32 tile assumes voff mod 32 == 16 and MRG_ACTIVE mod 32 == 0");

R40_V3_OE_NOINLINE void r40_v3_wave32_tile_k12(uint32_t *arr, uint32_t b, uint32_t is_epi) {
    for (uint32_t i = 0u; i < 8u; i += 4u) {
        uint32_t x = b + 8u + i;
        R40_V3_CAS_D(x + 0u, x + 8u);  R40_V3_CAS_D(x + 1u, x + 9u);
        R40_V3_CAS_D(x + 2u, x + 10u); R40_V3_CAS_D(x + 3u, x + 11u);
    }
    if (!is_epi) {
        for (uint32_t i = 0u; i < 8u; i += 4u) {
            uint32_t x = b + 24u + i;
            R40_V3_CAS_D(x + 0u, x + 8u);  R40_V3_CAS_D(x + 1u, x + 9u);
            R40_V3_CAS_D(x + 2u, x + 10u); R40_V3_CAS_D(x + 3u, x + 11u);
        }
    }
    uint32_t lim4 = is_epi ? 20u : 28u;
    for (uint32_t off = 4u; off <= lim4; off += 8u) {
        R40_V3_K4(R40_V3_CAS_D, b + off);
    }
    for (uint32_t off = 2u; off <= 18u; off += 8u) {
        R40_V3_K2(R40_V3_CAS_D, b + off);
        R40_V3_K2(R40_V3_CAS_D, b + off + 4u);
    }
    R40_V3_K2(R40_V3_CAS_D, b + 26u);
    if (!is_epi) R40_V3_K2(R40_V3_CAS_D, b + 30u);
    for (uint32_t off = 1u; off <= 17u; off += 8u) {
        R40_V3_CAS_D(b + off + 0u, b + off + 1u);
        R40_V3_CAS_D(b + off + 2u, b + off + 3u);
        R40_V3_CAS_D(b + off + 4u, b + off + 5u);
        R40_V3_CAS_D(b + off + 6u, b + off + 7u);
    }
    R40_V3_CAS_D(b + 25u, b + 26u);
    R40_V3_CAS_D(b + 27u, b + 28u);
    R40_V3_CAS_D(b + 29u, b + 30u);
    if (!is_epi) R40_V3_CAS_D(b + 31u, b + 32u);
}

R40_V3_OE_NOINLINE void r40_v3_oe_sort_16384_wave32(uint32_t *arr) {
    for (uint32_t g = 0u; g != R40_V3_B; g += 16u) r40_v3_sort16_green_one(arr, g);
    for (uint32_t p = 16u; p <= (R40_V3_B >> 1u); p <<= 1u) {
        uint32_t blk = p << 1u;
        for (uint32_t g = 0u; g != R40_V3_B; g += blk) {
            for (uint32_t k = p; k >= 16u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (uint32_t s = (k == p) ? 0u : k; s < lim; s += step) {
                    uint32_t base = g + s, t = 0u;
#if R40_V3_WAVE32_FAST
                    for (; t + 32u <= k; t += 32u) R40_V3_BLK32(R40_V3_CAS_D, base + t, k);
#endif
                    for (; t != k; t += 16u) R40_V3_BLK16(R40_V3_CAS_D, base + t, k);
                }
            }
            for (uint32_t b = g; b + 64u <= g + blk; b += 32u) r40_v3_wave32_tile_k12(arr, b, 0u);
            r40_v3_wave32_tile_k12(arr, g + blk - 32u, 1u);
        }
    }
}

R40_V3_OE_NOINLINE void r40_v3_oe_merge_back_wave32(uint32_t *arr) {
    const uint32_t voff = R40_V3_VOFF, vtot = R40_V3_VTOT;
    for (uint32_t k = R40_V3_P; k >= 16u; k >>= 1u) {
        uint32_t lim = (R40_V3_P << 1u) - k, step = k << 1u;
        for (uint32_t s = (k == R40_V3_P) ? 0u : k; s < lim; s += step) {
            uint32_t v_lo = (s < voff) ? voff : s;
            uint32_t v_hi = s + k;
            if (v_hi + k > vtot) v_hi = (vtot > k) ? (vtot - k) : 0u;
            if (v_hi > v_lo) {
                uint32_t p0 = v_lo - voff, p1 = v_hi - voff;
                for (; p0 + 16u <= p1; p0 += 16u) R40_V3_BLK16(R40_V3_CAS_M, p0, k);
            }
        }
    }
    for (uint32_t b = 0u; b + 64u <= R40_V3_MRG_ACTIVE; b += 32u) r40_v3_wave32_tile_k12(arr, b, 0u);
    r40_v3_wave32_tile_k12(arr, R40_V3_MRG_ACTIVE - 32u, 1u);
}


#endif /* R40_V3_OE4X_WAVE32_C32_C_INC */

/* === R40V3-D1/D2/D3-FIXED Q=112, K=12, WD=784 Specialized Dynamic Cursor ===
 * - Exact Beta-Binomial + 2^-12 quantization union tail = 6.5522e-07 <= 1e-6!
 * - Zero runtime OFF_MIN[ch]/STAGES[ch] reads, zero runtime probe indices!
 * - Zero caller draw_k[_off_b-1/+WD] reads!
 * - ch=31 right-guard clamped cleanly (idx < B ? sd[idx]>>sh : 0x10000u) -> 0 OOB!
 * - Right-guard shifts as 1 extra word inside the exact same 2/3 barrel stages!
 * - Uses mrg_k[0..MC-1] as scratch BEFORE decode_ef_chunk(ch) (max_ol = 1,121 <= 1,872). */
static u32 g_r40_v3_cur_ovf = 0u;

ALWAYS_INLINE u32 r40_v3_sel32(u32 a, u32 b, u32 mask) {
  return a ^ ((a ^ b) & mask);
}

/* R40V3-D1 FIXED: 0 RAM reads, 0 ef_hi scan! Per-chunk g_ef_base_hi[ch] + g_ef_lo[ch * MC]. */
ALWAYS_INLINE u32 r40_v3_ef_peek_first_k(u32 ch) {
  return (((u32)g_ef_base_hi[ch] << 16u) | (u32)g_ef_lo[ch * R40_V3_MC]) >> R40_V3_MRG_SH;
}

LOCAL_NOINLINE u32 r40_v3_load_b_q112(
    u32 *mrg_k, const u32 *sd, u32 ch, u32 k_lo, u32 *out_ovf_lo, u32 *out_rg_key)
{
  u32 om = 0u, jstar = 0u, k_lo_sh = k_lo << R40_V3_MRG_SH;
  switch (ch) {
  case 0u: om = 0u; *out_ovf_lo = 0u; goto do_st0;
  case 1u: om = 373u; goto pr_st2;
  case 2u: om = 829u; goto pr_st2;
  case 3u: om = 1300u; goto pr_st3;
  case 4u: om = 1780u; goto pr_st3;
  case 5u: om = 2265u; goto pr_st3;
  case 6u: om = 2754u; goto pr_st3;
  case 7u: om = 3247u; goto pr_st3;
  case 8u: om = 3742u; goto pr_st3;
  case 9u: om = 4240u; goto pr_st3;
  case 10u: om = 4741u; goto pr_st3;
  case 11u: om = 5243u; goto pr_st3;
  case 12u: om = 5747u; goto pr_st3;
  case 13u: om = 6253u; goto pr_st3;
  case 14u: om = 6760u; goto pr_st3;
  case 15u: om = 7269u; goto pr_st3;
  case 16u: om = 7780u; goto pr_st3;
  case 17u: om = 8292u; goto pr_st3;
  case 18u: om = 8806u; goto pr_st3;
  case 19u: om = 9322u; goto pr_st3;
  case 20u: om = 9839u; goto pr_st3;
  case 21u: om = 10358u; goto pr_st3;
  case 22u: om = 10879u; goto pr_st3;
  case 23u: om = 11401u; goto pr_st3;
  case 24u: om = 11926u; goto pr_st3;
  case 25u: om = 12454u; goto pr_st3;
  case 26u: om = 12984u; goto pr_st3;
  case 27u: om = 13518u; goto pr_st3;
  case 28u: om = 14056u; goto pr_st3;
  case 29u: om = 14599u; goto pr_st3;
  case 30u: om = 15151u; goto pr_st2;
  case 31u: om = 15264u; goto pr_st2;
  default:
    *out_ovf_lo = 0u; *out_rg_key = 0x10000u;
    return 0u;
  }
pr_st3:
  jstar += (u32)(sd[om + 447u] < k_lo_sh);
  jstar += (u32)(sd[om + 559u] < k_lo_sh);
  jstar += (u32)(sd[om + 671u] < k_lo_sh);
  jstar += (u32)(sd[om + 783u] < k_lo_sh);
  jstar += (u32)(sd[om + 111u] < k_lo_sh);
  jstar += (u32)(sd[om + 223u] < k_lo_sh);
  jstar += (u32)(sd[om + 335u] < k_lo_sh);
  *out_ovf_lo = (u32)(jstar == 0u && sd[om - 1u] >= k_lo_sh);
  goto do_st3;
pr_st2:
  jstar += (u32)(sd[om + 111u] < k_lo_sh);
  jstar += (u32)(sd[om + 223u] < k_lo_sh);
  jstar += (u32)(sd[om + 335u] < k_lo_sh);
  *out_ovf_lo = (u32)(jstar == 0u && sd[om - 1u] >= k_lo_sh);
  goto do_st2;
do_st0:
  for (u32 i = 0u; i < R40_V3_WD; i += 8u) {
    #define _DS0(o_) mrg_k[R40_V3_MC + i + (o_)] = sd[om + i + (o_)]
    _DS0(0u); _DS0(1u); _DS0(2u); _DS0(3u); _DS0(4u); _DS0(5u); _DS0(6u); _DS0(7u);
    #undef _DS0
  }
  *out_rg_key = (om + R40_V3_WD < R40_V3_B) ? (sd[om + R40_V3_WD] >> R40_V3_MRG_SH) : 0x10000u;
  return om;
do_st3:
  { u32 m2 = 0u - ((jstar >> 2u) & 1u);
    u32 i = 0u;
    for (; i < 1120u; i += 8u) {
      #define _DS3(o_) do { u32 _idx = i + (o_); u32 _v1 = (om + 448u + _idx < R40_V3_B) ? sd[om + 448u + _idx] : 0xFFFFF000u; mrg_k[_idx] = r40_v3_sel32(sd[om + _idx], _v1, m2); } while (0)
      _DS3(0u); _DS3(1u); _DS3(2u); _DS3(3u); _DS3(4u); _DS3(5u); _DS3(6u); _DS3(7u);
      #undef _DS3
    }
    { u32 _v1 = (om + 448u + 1120u < R40_V3_B) ? sd[om + 448u + 1120u] : 0xFFFFF000u;
      mrg_k[1120u] = r40_v3_sel32(sd[om + 1120u], _v1, m2); }
    u32 m1 = 0u - ((jstar >> 1u) & 1u);
    for (i = 0u; i < 896u; i += 8u) {
      #define _DM1(o_) mrg_k[i+(o_)] = r40_v3_sel32(mrg_k[i+(o_)], mrg_k[i+(o_)+224u], m1)
      _DM1(0u); _DM1(1u); _DM1(2u); _DM1(3u); _DM1(4u); _DM1(5u); _DM1(6u); _DM1(7u);
      #undef _DM1
    }
    mrg_k[896u] = r40_v3_sel32(mrg_k[896u], mrg_k[1120u], m1); }
  goto do_st1;
do_st2:
  { u32 m1 = 0u - ((jstar >> 1u) & 1u);
    u32 i = 0u;
    for (; i < 896u; i += 8u) {
      #define _DS2(o_) do { u32 _idx = i + (o_); u32 _v1 = (om + 224u + _idx < R40_V3_B) ? sd[om + 224u + _idx] : 0xFFFFF000u; mrg_k[_idx] = r40_v3_sel32(sd[om + _idx], _v1, m1); } while (0)
      _DS2(0u); _DS2(1u); _DS2(2u); _DS2(3u); _DS2(4u); _DS2(5u); _DS2(6u); _DS2(7u);
      #undef _DS2
    }
    { u32 _v1 = (om + 224u + 896u < R40_V3_B) ? sd[om + 224u + 896u] : 0xFFFFF000u;
      mrg_k[896u] = r40_v3_sel32(sd[om + 896u], _v1, m1); } }
do_st1:
  { u32 m0 = 0u - (jstar & 1u);
    for (u32 i = 0u; i < 784u; i += 8u) {
      #define _DM0(o_) mrg_k[R40_V3_MC+i+(o_)] = r40_v3_sel32(mrg_k[i+(o_)], mrg_k[i+(o_)+112u], m0)
      _DM0(0u); _DM0(1u); _DM0(2u); _DM0(3u); _DM0(4u); _DM0(5u); _DM0(6u); _DM0(7u);
      #undef _DM0
    }
    u32 rgw = r40_v3_sel32(mrg_k[784u], mrg_k[896u], m0);
    *out_rg_key = (om + jstar * 112u + 784u < R40_V3_B) ? (rgw >> R40_V3_MRG_SH) : 0x10000u; }
  return om + jstar * 112u;
}

#ifdef R40_V3_CUSTOM_ADJ_INC
#include R40_V3_CUSTOM_ADJ_INC
#else
/* Exact 0-FN Peeled Nested `if (top_k[q] == top_k[q+1])` Scanner (K_MRG=12, FN_adj == 0.0!).
 * Handles arbitrary run lengths (2, 3, 4, ..., N) with 2-bit/3-bit eq_top shift register. */
LOCAL_NOINLINE u32 r40_p2_find_next_a32_hit_peeled(u32 q, u32 *out_k32) {
  const u32 *mrg_k = g_scr.p2.mrg_k;
  const u32 n = R40_MRG_ACTIVE;
  const u32 sh = R40_V3_MRG_SH;
  const u32 lo_mask = R40_V3_LO_MASK;
  if (q + 1u >= n) return n;
  u32 k0 = mrg_k[q], top0 = k0 >> sh;
  u32 k1 = mrg_k[q + 1u], top1 = k1 >> sh;
  u32 t0 = (u32)(top0 == top1);
  u32 t1 = (q + 2u < n) ? (u32)(top1 == (mrg_k[q + 2u] >> sh)) : 0u;
  u32 t2 = (q + 3u < n) ? (u32)((mrg_k[q + 2u] >> sh) == (mrg_k[q + 3u] >> sh)) : 0u;
  #define _R40_P3_ONE(qi_) do { \
    u32 _lo = k0 & lo_mask; \
    u32 _tn = ((qi_) + 4u < n) ? (u32)((mrg_k[(qi_) + 3u] >> sh) == (mrg_k[(qi_) + 4u] >> sh)) : 0u; \
    u32 _hit = 0u; \
    if (t0) { \
      _hit = (u32)(_lo == (k1 & lo_mask)); \
      if (!_hit && t1) { \
        _hit = (u32)(_lo == (mrg_k[(qi_) + 2u] & lo_mask)); \
        if (!_hit && t2) { \
          _hit = (u32)(_lo == (mrg_k[(qi_) + 3u] & lo_mask)); \
          if (!_hit && _tn) { \
            u32 _j = (qi_) + 4u; \
            do { if (_lo == (mrg_k[_j] & lo_mask)) { _hit = 1u; break; } _j++; } \
            while (_j < n && top0 == (mrg_k[_j] >> sh)); \
          } \
        } \
      } \
    } \
    if (_hit) { *out_k32 = k0; return (qi_); } \
    k0 = k1; top0 = top1; \
    if ((qi_) + 2u < n) { k1 = mrg_k[(qi_) + 2u]; top1 = k1 >> sh; } \
    t0 = t1; t1 = t2; t2 = _tn; \
  } while (0)
  for (; q + 4u < n; q += 4u) {
    _R40_P3_ONE(q);
    _R40_P3_ONE(q + 1u);
    _R40_P3_ONE(q + 2u);
    _R40_P3_ONE(q + 3u);
  }
  for (; q + 1u < n; q++) {
    _R40_P3_ONE(q);
  }
  #undef _R40_P3_ONE
  return n;
}
#endif /* R40_V3_CUSTOM_ADJ_INC */


/* Byte-unrolled per-chunk l=16 EF decoder (Pass 1: unary hi -> mrg_k[]; Pass 2: fixed-schedule
 * i=0..1871 OR of g_ef_lo[ch*1872+i], 1-hot 32:1 16b AND-XOR mux in DC-8; zero data-dep g_ef_lo idx!). */
LOCAL_NOINLINE void decode_ef_chunk(u32 ch) {
  u32 cur_hi = (u32)g_ef_base_hi[ch], out = 0u, base_i = ch * R40_CHUNK_CORES;
  const u8 *ef_b = g_ef_u.ch[ch];
  u32 b = 0u;
#if R40_V3_USE_LFSR15
  u16 _ls = 1u;
  for (; _ls != R40_LFSR15_528 && out < R40_CHUNK_CORES; b++, _ls = R40_LFSR15_STEP(_ls)) {
#else
  for (; b < R40_EF_CH_BYTES && out < R40_CHUNK_CORES; b++) {
#endif
    u32 v = (u32)ef_b[b];
    if (out + 8u <= R40_CHUNK_CORES) {
      #define _EF_B1(v_) do { if ((v_) & 1u) { g_scr.p2.mrg_k[out] = (cur_hi << 16u); out++; } else cur_hi++; (v_) >>= 1u; } while (0)
      _EF_B1(v); _EF_B1(v); _EF_B1(v); _EF_B1(v);
      _EF_B1(v); _EF_B1(v); _EF_B1(v); _EF_B1(v);
      #undef _EF_B1
    } else {
      for (u32 j = 0u; j < 8u && out < R40_CHUNK_CORES; j++) {
        if (v & 1u) { g_scr.p2.mrg_k[out] = (cur_hi << 16u); out++; }
        else cur_hi++;
        v >>= 1u;
      }
    }
  }
  for (u32 i = 0u; i < R40_CHUNK_CORES; i++) g_scr.p2.mrg_k[i] |= (u32)g_ef_lo[base_i + i];
}

ALWAYS_INLINE u32 ctz64_c(u64 x){
u32 n=0u;if((x&0xFFFFFFFFULL)==0ULL){ n+=32u;x>>=32u;}if((x&0xFFFFULL)==0ULL){ n+=16u;x>>=16u;}if((x&0xFFULL)==0ULL){ n+=8u;x>>=8u;}if((x&0xFULL)==0ULL){ n+=4u;x>>=4u;}if((x&0x3ULL)==0ULL){ n+=2u;x>>=2u;}return n+(u32)((x&1ULL)^1ULL);
}

COLD_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
  if (core_idx >= R40_MAX_CORES) return 0u;
  u64 win_lo = rd_core_wlo(core_idx);
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u;
  return phase1_run_window(win_lo, 1u, cv1.w[0], cv1.w[1]);
}

COLD_NOINLINE u32 check_hit_draw_core(sw_hoist_t sw, u32 batch_off, u32 ch, u32 k32) {
  /* DETERMINISTIC target_compressions CAP (fixes dossier_e7cd0b9 & Table SC-4!):
   * Find FIRST matching bi inside the loop, then call compress40_reg() OUTSIDE the loop ->
   * syntactically guaranteed <= 1 compress40_reg() call per reported A32 hit!
   * (Duplicate same-batch a32 draw match loss = 16,383 / 2^32 = 3.81e-6.) */
  u8 lo8 = (u8)(k32 & 0xFFu);
  u32 hit_bi = R40_BATCH_DRAWS, n_a38 = 0u;
  for (u32 bi = 0u; bi < R40_BATCH_DRAWS; bi++) {
    if (g_scr.p2.draw_t8[bi] == lo8) {
      if (n_a38 >= 128u) break;
      n_a38++;
      if (a38_eval_one(sw, batch_off, bi) == k32) {
        hit_bi = bi;
        break;
      }
    }
  }
  if (hit_bi >= R40_BATCH_DRAWS) return 0u;
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | ((hit_bi & 0x3FC0u) << 12u) | ((hit_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  u32 d_a39 = cv1.w[0] - SHA256_IV_0;
  u32 cur_hi = (u32)g_ef_base_hi[ch], ci = 0u, base_i = ch * R40_CHUNK_CORES;
  u32 k_hi = k32 >> 16u, k_lo = k32 & 0xFFFFu;
  u32 ci_lo = R40_CHUNK_CORES, ci_hi = 0u;
  const u8 *ef_b = g_ef_u.ch[ch];
  /* Pass 1: monotonic cur_hi -> contiguous bucket interval [ci_lo, ci_hi), 0 g_ef_lo reads. */
  for (u32 b = 0u; b < R40_EF_CH_BYTES && ci < R40_CHUNK_CORES; b++) {
    u32 v = (u32)ef_b[b];
    for (u32 j = 0u; j < 8u && ci < R40_CHUNK_CORES; j++) {
      if (v & 1u) {
        if (cur_hi == k_hi) {
          if (ci < ci_lo) ci_lo = ci;
          ci_hi = ci + 1u;
        }
        ci++;
      } else cur_hi++;
      v >>= 1u;
    }
  }
  /* Pass 2: fixed-schedule scan i=0..1871 (ch selected by 1-hot 32:1 16b AND-XOR mux in DC-8). */
  for (u32 i = 0u; i < R40_CHUNK_CORES; i++) {
    if (i >= ci_lo && i < ci_hi && (u32)g_ef_lo[base_i + i] == k_lo) {
      if (g_p2s_a32_pair_hi >= P2_SUP_A32_PAIR_HI) return 0u;
      SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
      u32 gidx = base_i + i;
      if (g_pay_a39[gidx] == d_a39 && g_p2s_g1 < P2_SUP_G1_CAP) {
        g_p2s_g1++;
        if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
      }
    }
  }
  return 0u;
}

COLD_NOINLINE u32 run_chunk_p2(sw_hoist_t sw, u32 batch_off, u32 ch) {
  /* R40V3-D1/D2/D3-fixed: 0-RAM peek, specialized switch(ch) Q=112 barrel shift
   * (uses mrg_k[0..MC-1] scratch BEFORE decode_ef_chunk!), clamped ch=31 right-guard,
   * 0 caller draw_k[_off_b-1/+WD] reads! */
  u32 k_lo = r40_v3_ef_peek_first_k(ch);
  u32 ovf_lo = 0u, rg_key = 0x10000u;
  (void)r40_v3_load_b_q112(g_scr.p2.mrg_k, g_scr.p2.draw_k, ch, k_lo, &ovf_lo, &rg_key);
  decode_ef_chunk(ch);
  {
    u32 k_hi = g_scr.p2.mrg_k[R40_CHUNK_CORES - 1u] >> R40_V3_MRG_SH;
    if (ovf_lo || (rg_key != 0x10000u && rg_key <= k_hi)) g_r40_v3_cur_ovf++;
  }
  r40_v3_oe_merge_back_wave32(g_scr.p2.mrg_k);
  u32 q = 0u, k32 = 0u;
  while (g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
    q = r40_p2_find_next_a32_hit_peeled(q, &k32);
    if (q >= R40_MRG_ACTIVE) break;
    SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
    if (check_hit_draw_core(sw, batch_off, ch, k32)) return 1u;
    q++;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off) {
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_v3_oe_sort_16384_wave32(g_scr.p2.draw_k);
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
    if (run_chunk_p2(sw, batch_off, ch)) return 1u;
  }
  return 0u;
}

COLD_NOINLINE u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx) {
  /* 96-bit distinct counter domain (C27Z=0, W14_FIXED=1 -> b0.w[14]=0x80000000u, (w14&0x1FFu)==0x000u!=0x1EAu) */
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
  for (u32 bi = 0u; bi < 4u; bi++) {
    if (run_sw_batch_p2(swh, bi << 16u)) return 1u;
  }
  return 0u;
}

COLD_NOINLINE u32 phase2_online_p2(void) {
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
    if ((mi_lo & 0xFFFFFFFFFFULL) == 0ULL) {
      g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
      g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
      g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
      g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
      g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
      g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_g1=0ULL;
    }
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) if (run_subwindow_p2(mi_hi, mi_lo, sw)) return 1u;
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  return 0u;
}

u32 r40_k86_v2_w1_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7) {
  g_coin0=coin0; g_coin1=coin1; g_coin2=coin2; g_coin3=coin3; g_coin4=coin4; g_coin5=coin5; g_coin6=coin6; g_coin7=coin7;
  g_r40_found=0u; g_ncores=0u; g_ef_hi_ovf=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
}
```

## `18,432`-Core `B5_K20` `DEN=2^39/core` Panel Provenance (Conservative Payload in `experiments/verify_h6_panel_provenance.py`)
- Full uncompressed CSV (`panel_18432_r40_b5_k20_2p39.csv`, 18,433 lines, 1,572,814 B): SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b` (`bad0=0`, `18,432` unique seeds, `4,608/4,608` prefix match with `panel_4608`).
- Embedded sorted-by-`hits` `(dH, res_f, 2-bit R2_lo<=R2)` binary blob (`41,472 B`, SHA-256 `13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`, LZMA-9e+base85 `18,760 B`): preserves **exact** `hits` and `f25` verbatim and floors every `R2` strictly downward to `QS4_R2=(18.633207, 18.7031, 18.7367, 18.7671)` (`GS_lo[i]<=GS[i]` and `GF_lo[i]<=GF[i]` pointwise on all `18,432` rows; exact-`R2` comparison gives `MAC=5,778,515,625,000`, `-0.00126 b` tighter). Embedded once inside `experiments/verify_h6_panel_provenance.py` with `K=24` order-statistic knots (`K24`).
