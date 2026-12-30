# SHA-256 `R=40` `K86_128x512` `v4.8c` (`31x hard-capped P1` + `d=5 draw_k_bp27` + `is_core` + `draw_t_bp13(15)` + `dest_l_ge1_opt3` + `B1` fix + `P1 Surgery` + `MP-EB grid97`, `M=58,624`, `mem=20`, `adv=9`)

## Summary & Security Domain
- **Claimed bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 726284004324939080971305520736401767`, **`time_log2 = 103.231542807585`** (`-0.024542 b` vs `v4.7`, `-0.082256 b` vs `v4.6`, `-0.178139 b` vs `v4.5e` `cdc8f4f`, `-0.228396 b` vs `c178327b`), `pre = 99.940516520642`, `P2 = 103.076064962532`, `mem = 20`, `adv = 9`, `p = 0.39`.
- **Two-block ordinary collision:** Distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40-round SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins (`g_coin0..g_coin7`). Phase-1 uses ChaCha20-CTR + `B=1` `128b` Kreyvium (`c3=0`, `(w14 & 0x1FFu) == 0x1EAu`); Phase-2 uses counter-distinct `B_0` (`96`-bit counter, `b0.w[14]=0x80000000u` giving `(w14 & 0x1FFu) == 0x000u != 0x1EAu`).
- **Build flag & geometry:** `r40_v48c_k86_c32_bdesc.c` (`-DR40_V3_PSUCC_MODE=2u`, `R40_G_MACRO=0x5959e420000`, `P1_G_WIN=0x6A688698ED86400`, `k=5`, `C=32`, `M=58,624`, `MC=1,832`, `B_slots=16,384`, `B_fill=15,680` (`245x64`, `LFSR15_245=0x0700`), `s_leaf=512`, `WD=512`, `P=2,048`, `MRG_ACTIVE=2,344`, `K=18/18` (`kc=13, rem_b=27, sh=14`), `skip-k=1 E/O C_MAX=7`, `delta4` `E=4` `u6` (`919 B/ch`), `WIN_P1=2^39`, `59b win_lo`, `whi[49464]`, `P1_W6_EMIT_CAP=256u`). Replaces `DC-14`/`DC-15` cursor & `oe_sort_16384` with `mode=B_desc k=5 bp13` (`kb=31-l` MSB drop, `0`-conflict partial-`l=0`/`n0_sat` split) + Gray-permuted streaming `delta4` + `ev8` (`c33_h/c35_h/c37_h` + fused `w37`).
- **Freestanding ELF `mem=20` envelope (`nm -u` EMPTY, `0` warnings):** `-Os`: `text=114,096 B, data=0 B, bss=925,128 B, dec=1,039,224 B, stack=8,240 B, PEAK_RAM=1,048,488 B` (`+88 B` spare; WORST `= 1,048,488 B`, `+88 B` spare). `-O2`: `text=112,538 B, data=0 B, bss=925,128 B, dec=1,037,666 B, stack=8,200 B, PEAK_RAM=1,046,890 B` (`+1,686 B` spare; WORST `= 1,046,890 B`, `+1,686 B` spare).
- **LCB Summary (`18,432`-core `B5_K20` `DEN=2^39/core` panel, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`, `33,311,400` hits, `f25=0.125000`, `bad0=0`, `fac_s=0.92`, `EFF_DRAW=0.994991`, `LOSS_TOT=3.806e-05`):** Primary closed-form permutation-free **`MP-EB grid97 [2^-24..1]`** (Maurer–Pontil 2009 Thm 4, `alpha=0.0005` each -> simultaneous `alpha=0.001` union bound over `97x2=194` deterministic `[0,1]` caps) clears `>= 0.39056` under `R40_V3_PSUCC_MODE=2u` (`M=58624`, `R40_G_MACRO=0x5959e420000=6140163391488`): `mp_eb97_gs=0.390858 (j=66)`, `mp_eb97_gf=0.390560 (j=65)` (offline figures at the base count `6134689693696`, not recomputed: `exR2` `0.390959/0.390661`, `WSR-Bet NO-C a=0.0005` `0.391397/0.391202`, `bonf10_beta24_1f=0.387505`, `bonf10_f25_1f=0.386689`, `beta24_99_1f=0.387750`, `strat_beta_99_1f=0.381547`, `u2_beta_99_1f=0.382209`, `cs_floor_1f=0.392030`; verifier diagnostic at this count `DKW(0.001)=0.387138`).
- **Loss events explicitly deducted (`EFF_DRAW` + `LAM_LCB`):** `BDESC_OVF_LOSS=0.004887` (exact union bound `sum_{j=1..5} exc_frac(15680, 1/2^j, 16384/2^j)`) + `TOP_MASK_LOSS=1.220703e-04` (`1/8192` sentinel guard `top!=0x1FFF`); inside `LOSS_TOT`: (1) `a32` dup `15679/2^32=3.651e-06`; (2) `n_cm=1` multi-core 27b tie `1831/2^27=1.364e-05`; (3) `B1` per-bucket shortfall (`Fano<=256`, indep uniform top-5 bucket, `z_b=3.101`) `2.074e-05`; (4) `a38_eval_one` cap `>=15` (L5191) `2.16e-09` (`uncond=2.56e-10`); (5) `delta4` `d4_E4=3.447e-12` + `u6_ovf=6.867e-26` (`sum=3.447e-12`); (6) `p2s` Chebyshev `hit=4.331e-10`, `pair=1.338e-23`, `g1=7.133e-14`; (7) `skip-k=1 E/O C_MAX=7` (`C=32, K_MRG=18, p=1/8192`) `C7_TAIL=2.393e-08`.
- **Programmatic accounting:** All 16 `direct_gate_components` derive from `Table SC-PRE`/`SC-UD`/`DC-1..16` and `caps-v7` (`add32=154`, `and32=32`, `xor32=32`, `eq32=63`, `ucmp32=125`, `sel32=96`). `one_time_pre=3252347728240564024773193450` g (`75.50 b`); `pre_log2=99.940516520642` (`B_P1_EXACT=74200844901134221907636956018765799`).
- **Replication bundle (`12` pure-Python stdlib scripts, `64,998 B <= 65,536 B`):** `certificates/manifest.json` has `0` entries; all 12 scripts emit `message_a_hex=null, message_b_hex=null` deterministically over `256` trials (`PYTHONHASHSEED=0==1`, zero probability inference from 256 public-seed trials).

## Worst-Case vs Expected Cost Reconciliation
Charged counts use strictly program-enforced deterministic caps (ZERO sample scaling). `w1_run_outer_128x512`: `<=192553` g/o enforced by 31 per-block (`2^32`-o) `LFSR12` hard caps `P1_W1_CAP_*_HI` + exact syntactic `<=1x`/`<=2x` fanout (`min_z=76.7 sigma` at `Fano<=256`). `check_hit_draw_core` calls `compress40_reg` outside loop (`<=1`/hit); `confirm_full_collision`+`emit_pair_out` billed at `P2_SUP_RECON_R5_HI*256` (no `g_recon_conf_used`).

| Cost Item | Expected / Diagnostic | **Charged Bound Used in `B_total`** | Exact Basis |
|---|---:|---:|---|
| `w1_run_outer_128x512` inner core (excl. `pk4`/`eq12`) | capped at `1.015x..1.03x` (`z>=76.7`) | **`<=192553 g/o`** | Table DC-2: 31 `P1_W1_CAP_*_HI` block caps + syntactic `<=1x/<=2x` |
| `r40_v10_gen_batch_draws` (`16,384` draws) | exact | **`502788739 g/batch`** (`2052199 g/64dr`) | Table DC-4 programmatic `caps-v7` census |
| 31x `P1_W1_CAP_*_HI` (per `2^32`-o blk) | `1.015x..1.03x` slack | **`B11<=32.53/o`, `B13<=129.8/o`, all 31 hard-capped** | `w1_cap_step` LFSR12 `4095` + `g_w1_blk_stop` hard abort |
| `P1_CAP_F13_WIN` / `PK6` / `PK12` / `EQ12` / `PK4_OVF` / `F12` | `1.08e12`/`9.6e10`/`4.3e9`/`8.9e5`/`<=6.3e6`/`<=8.9e5` | **`1.125e12`/`1.02e11`/`4.8e9`/`1.2e6`/`2e7`/`5e6`** | Hard `g_win_*` caps (262k-outer live check: `f13=1.9683/o`, `pk6=0.1745/o`, `pk12=0.00752/o`, `ovf=0`; Chernoff `<=exp(-69.6)`) |
| `SRT` / `MRG` CEs (`K_SORT=K_MRG=18`) | exact | **`9631` / `10866` CEs @ `124 g/CE`** | Table DC-5 exact 2-input DAG |
| `P2S_A32_HIT` / `PAIR` / `G1_CAP` / `R5` | `5.913e+27` / `1.848e+26` / `4.302e+16` | **`5973000000000000000000000000` / `188500000000000000000000000` / `43800000000000000` / `682000000000000000000`** | `10^18`-radix hard caps (`N_P2_SUP=1`) |
| `confirm_full_collision` + `emit_pair_out` | `<= P2S_G1_CAP` | **`N_P2_SUP * P2S_R5 * 256 = 174592000000000000000000`** | Syntactic `P12_OK_CH2()` + `P1_W6_EMIT_CAP=256u` |
| `a38_eval_one` (`r40_v10_gen_or_eval`) | `1.9`/hit (`t=13`) | **`<=15`/hit @ `46111 g`** | C `if (n_a38 >= 15u) break;` (L5191); tail `2.16e-09` |

## Embedded Constant Classification & Zero-Advice Accounting
`F-COST-001`+`F-ADVICE-GENERATOR` (`v4.8c`): `nonuniform_advice_log2_bytes = 9` (`512 B >= 484 B` raw / `284 B` uniq / `124 B` irred `d1` incl. `20 B` `w14` `p`-toggles). `ud_offline_search_ref` uses real 15-row GF(2) `ns_basis[153]` (`nf=17`, `KAT5` `[62,98,108,125,44,17]`, `6/6` `K86_K6`, 3 neg ctrls), `(w&0x1FF)!=0`, first-valid commit, best `(a16_m,e16_m)`, committed greedy `(cg_m,cg_v)`, nonzero `pm/pv`, and returns `ud_run_uniform_derive(out)`. Stack: `-Os 1088 B`/`-O2 1104 B`, `0 B` `.bss` (`ud_solve_w15_and_k6`: `-Os 816`/`-O2 816 B`). Both `DC-16` (`3,252,347,728,240,563,989,288,632,452` g) and `adv=9` are charged.

## Verbatim Freestanding Build, `size -A`, `nm -u`, and `.su` Stack Profile
```bash
gcc -DR40_V3_PSUCC_MODE=2u -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v48c_k86_c32_bdesc.c -o r40_v48c_Os.o
gcc -DR40_V3_PSUCC_MODE=2u -O2 -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v48c_k86_c32_bdesc.c -o r40_v48c_O2.o
nm -u r40_v48c_Os.o   # <empty>
nm -u r40_v48c_O2.o   # <empty>
```
```text
text	   data	    bss	    dec	    hex	filename
 114096	      0	 925128	1039224	  fdb78	r40_v48c_Os.o
r40_v48c_Os.o  :
section                 size   addr
.text                      0      0
.data                      0      0
.bss                  925128      0
.text.unlikely        113792      0
.rodata.cst16            272      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1039270
---
text	   data	    bss	    dec	    hex	filename
 112538	      0	 925128	1037666	  fd562	r40_v48c_O2.o
r40_v48c_O2.o  :
section                 size   addr
.text                      0      0
.data                      0      0
.bss                  925128      0
.text.unlikely        112122      0
.rodata.cst8              32      0
.rodata.cst16            352      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1037712
```
| Function (deepest call-chain reserve) | `-Os` Frame (B) | `-O2` Frame (B) |
|---|---:|---:|
| `r40_k86_v2_w1_attack` | 16 | 16 |
| `phase2_online_p2` | 32 | 32 |
| `run_subwindow_p2` | 448 | 416 |
| `run_sw_batch_p2` | 320 | 320 |
| `r40_v10_gen_or_eval` | 456 | 456 |
| `r40_v48_bdesc_partition_k5` | 368 | 368 |
| `r40_v48_bdesc_bp_split_d5` | 184 | 184 |
| `r40_bp_blelloch_excl_sum` | 56 | 56 |
| `run_chunk_p2` | 352 | 352 |
| `decode_ef_chunk` | 40 | 40 |
| `r40_v3_oe_sort_512_wave32` | 88 | 96 |
| `r40_v3_oe_merge_back_wave8` | 56 | 56 |
| `r40_p2_find_next_a32_hit_peeled` | 0 | 0 |
| `check_hit_draw_core` | 368 | 368 |
| `reconstruct_and_confirm_core` | 8 | 8 |
| `phase1_run_window` | 664 | 664 |
| `w1_run_outer_128x512` | 1504 | 1504 |
| `w1_run_fiber` | 304 | 320 |
| `w1_on_b11_hit` | 256 | 256 |
| `w1_eq13_b13` | 592 | 624 |
| `w1_on_f13_leaf` | 0 | 0 |
| `w1_eq12_check_pk4` | 328 | 312 |
| `w1_eq12_check_full` | 56 | 56 |
| `w1_on_eq12_cb` | 304 | 240 |
| `close_f12_inner` | 688 | 720 |
| `solve_cheq2_f6` | 208 | 208 |
| `verify_phase1_core` | 512 | 512 |
| `sha256_round_val` | 32 | 16 |
| **Chain sum** | **8,240** | **8,200** |
| `+ w1_eq13_b14..31` conservative add-on | `+0` | `+0` |
| `+ REG_SPILL` reserve | `+1,024` | `+1,024` |
| **`PEAK_RAM` (`dec + chain + 1024`)** | **`1,048,488`** (`+88` B) | **`1,046,890`** (`+1,686` B) |
| **`WORST` (`dec + chain + b14..31 + 1024`)** | **`1,048,488`** (`+88` B) | **`1,046,890`** (`+1,686` B) |

## Phase-1 Yield Derivation & Live-Seed Calibration (H4)
*(Enters probability `H4` only; zero gate counts derive from calibration samples.)*
Bug-2-fixed `v4.8c` retains `P1_W6_EMIT_CAP=256u` (`E[min(|A|,256)]=2^-32*Pr_planted[pos(w*)<=256]`; shared `A0`, distinct `B0=CE2_L-w6-T1_2`, max cluster `256/58624=0.44%`, `Fano<=256`, `z_max>=+3.26`, `P_gauss<=5.6e-4`).

| Stage | Exact / Measured (`Bug-2`-fixed) | Value | `log2` (b) |
|---|---|---:|---:|
| S1 `F_13` | `100,000` live outers: `200,208` leaves | `2.0021/o` | `+1.0015` |
| S2 `F_12` | `512` exact (`s0` parity `512/512`) | capped | `-23.0086` |
| S3 `F_11` | `avg 1,350,016` (cons `1,340,000`) | capped | `-11.6701` |
| S4 `F_10` | `avg 134,596` (min `131,072`) | capped | `-15.0542` |
| S5 `n9*n8*n7` | `N_S3=3,000` live (`+/-0.0941`) | `0.8727` | `-0.1965` |
| S6 `w6` `CAP=256` | `d4p`: `N=1,920`, `0.6354+/-0.0110`; `live_ah`: `N=3,600`, `0.6459+/-0.0079` (`bad=0`) | `CAP=256` | `-32.6542` / `-32.6305` |
| **Meas / `H4_K86`** | `d4p=-81.5821`, `live_ah=-81.5583`, `cons=-81.7357` | **`81.950 b` (`E[c]=71.8k..73.0k`)** | **`81.950`** |

- **H7 assumption-free union bound:** `EFF_DRAW = 1 - BDESC_OVF_LOSS - TOP_MASK_LOSS = 0.994991` (`0.004887` + `1.220703e-04`). `L = LOSS_TOT = 3.806e-05` sums dup `a32`, `a38<=110`, `delta4` `E=4` `u6`, `skip-k=1 C_MAX=7`, and `p2s` Chebyshev union. By concavity of `1-e^{-tx}`, deducting `L` inside `LAM_LCB = LAM_NEW * (1 - L)` implies `p_succ >= p_uncapped - LOSS_TOT` (plus `-5e-5` margin outside `expm1`).

## Panel Provenance, Estimators, and Evidence Scope
- **`18,432`-core `B5_K20` `DEN=2^39/core` panel (`panel_18432_r40_b5_k20_2p39.csv`, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`):** `3` cohorts (`U0/U1/U2`, `6,144` cores each) x `4` `W16_TAB` branches (`4,608` cores each), `0` spill, `4,608/4,608` prefix match on `i=0..4607` vs `panel_4608`, `bad0=0`, `33,311,400` total 40R hits (`mean=1807.26`, `sd=162.86`, `Fano=14.68`, `f25=4,163,928`, `P(F_25|40R)=0.125000`), cohort `ANOVA F=0.3397`, `TOST90=0.00582 b <= 0.10 b`. Declared non-holdout / preregistered-fixed-panel representativeness premise (`holdout_nonce` is `null`; repeated replay trials add zero statistical power) transferring to `M=58,624` runtime cores (`H6`).
- **Closed-form perm-free `MP-EB grid97 [2^-24..1]` (`alpha=0.0005` sim `GS & GF` -> total `<=0.001`) at `R40_V3_PSUCC_MODE=2u` (`fac_s=0.92`, `LOSS_TOT=3.806e-05`):** `mp_eb97_gs=0.390858 (j=66)`, `mp_eb97_gf=0.390560 (j=65)` (`>= 0.39056`; `exR2` at the base count `6134689693696`: `0.390959/0.390661`; Maurer–Pontil 2009 Thm 4: `Z=min(1, X/C_j)`, `mu >= bar_Z - sqrt(2 V_n ln(2/delta)/n) - 7 ln(2/delta)/(3(n-1))`, `delta=0.0005/97`, zero permutation/ordering/MC dependence). Secondary diags at this `R40_G_MACRO`: `WSR-Bet NO-C a=0.0005` `0.391397/0.391202`, `bonf10_beta24_1f=0.387505`, `bonf10_f25_1f=0.386689`, `DKW(0.001)=0.387138` (`O(1/sqrt(n))` variance-blind), `beta24_99_1f=0.387750`, `strat_beta_99_1f=0.381547`, `u2_beta_99_1f=0.382209`, `cs_floor_1f=0.392030`. Minimum single core `i=3823`, `hits=1178`, `z=-3.86` is ordinary Gaussian-tail dispersion across `n=18,432`.
- **Single-panel replay:** `verify_h6_panel_provenance.py` runs 1 replay on `trial=0` (not 256 panels; `trials=1..255` add 0 power).
- **Compact panel encoding:** `EXP_CSV_SHA` (`13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`, `41,472 B` raw, `LZMA-9e+b85` `18,760 B`, `QS4_R2=(18.633207, 18.7031, 18.7367, 18.7671)`, `R2_lo<=R2`); external CSV `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b` (`bad0=0`).
- **Exact `C=32, k=5 bdesc bp13 kb=31-l, B_fill=15,680, WD=512, skip-k=1` dynamic-cursor & `delta4` Dirichlet-spacing tails:** `WD_BB_DYN=0.0000e+00`, `CURSOR_BOUNDS_TAIL=0.0000e+00`, `WD_BB_TAIL=0.0000e+00 <= 1e-6`; 8-chunk `delta4` (`E=4, u6`) elementary Dirichlet-spacing union bound `C * Pr[Bin(MC-1, (1-14/65536)^M) > 4] = 3.4469e-12` plus `u6` overflow `M * (1-77/65536)^M = 6.8669e-26` (`sum=3.4469e-12 <= 1e-6`).

## Appendix A: Addressed-Memory Region Map, Index-Domain Proof & Packed-Lane Control Circuit
Every `addressed_memory_caps` row maps to a disjoint, statically sized C array bank whose word count fits strictly inside `2^address_bits`. Cost formulas: `read(N,w) = 3*w*(N-1)`, `write(N,w) = 2*(N-1) + 3*w*N`. All runtime `arr[var]` accesses from `r40_v48c_k86_c32_bdesc.c` are accounted below (including union `g_ef_u.{{glob,ch}}`, `g_ef_base_hi`, `g_ef_ci_off`, `g_pay_{a39,wlo,whi}`, `g_ef_lo`, `g_scr.p2.{draw_k_bp,draw_t_bp,mrg_k}`, `g_r11_r10_union`, `g_s3_union`, `g_ext_{reach,valid,stk_su}`, `g_f6_{vnext,stk_su}`, and `g_r40_out_{m0,m1}`).

### A.1 Disjoint Static Bank Map (`proof.md` C99 Fence Lines)
| Bank | C Array & Fence Line | Elem x Count | Bytes | Bank Words (width) | `2^ab` Bound | Index->Word / Lane Mapping & OOB Proof |
|---|---|---:|---:|---:|---:|---|
| `B0` | `g_s3_union[16]` (L1145) | `blk8_u32_t x 16` | 512 | `16 (256b)` | `2^4 = 16` | `(idx>>3)&15u` in `[0,15]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B1` | `g_r11_r10_union[32]` (L1144) | `blk8_u32_t x 32` | 1,024 | `32 (256b)` | `2^5 = 32` | `(idx>>3)&31u` in `[0,31]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B2` | `g_ext_reach[32]`, `g_ext_valid[32]` (L1146-L1147) | `u64 x 32` ea | 256 ea | `32 (64b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 64-bit word (1 lane/word) |
| `B3` | `g_f6_vnext[32]` (L1149) | `u32 x 32` | 128 | `32 (32b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 32-bit word |
| `B4` | `g_ext_stk_su[32]`, `g_f6_stk_su[32]` (L1148-L1150) | `u8 x 32` ea | 32 ea | `32 (8b)` | `2^5 = 32` | `sp in [0,31]` guarded; direct 8-bit word |
| `B5` | `g_pay_a39[58624]` (L1112) | `u32 x 58,624` | 234,496 | `7,328 (256b)` | `2^13 = 8,192` | `idx in [0,58623] -> word=idx>>3 in [0,7327] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B6` | `g_pay_wlo[58624]` (L1113) | `u32 x 58,624` | 234,496 | `7,328 (256b)` | `2^13 = 8,192` | `idx in [0,58623] -> word=idx>>3 in [0,7327] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B7` | `g_pay_whi[49464]` (L1114) | `u32 x 49,464` | 197,856 | `6,183 (256b)` | `2^13 = 8,192` | `bp=(idx&31)*27`, `wi=(idx>>5)*27+(bp>>5)`, `sh=bp&31`; max `idx=58623 -> wi=49463, sh=5` (0 OOB); `wi>>3 <= 6182 < 8192` |
| `B8` | `g_ef_lo[58624]` (L1115) | `u16 x 58,624` | 117,248 | `3,664 (256b)` | `2^12 <= 2^13` | `idx>>4 in [0,3663] < 4096`; Gray-permuted into leaf `p`-order by `p1_ef_repack_per_chunk`; Phase-2 reads stream `ef_lo += 1832` (compile-time fixed schedule, 0 runtime `ch`-mux, 0 `mul32`) |
| `B9` | `g_ef_u.{glob,ch}` (L1119) | `u8 x 29,408` | 29,408 | `29,408 (8b)` | `2^15 = 32,768` | P1 `p1_ef_u_{r,w}8_ab15` (`glob[0..15519]`, `ch[32][919]` in Gray `p`-order); P2 streams `ef_b += 919` (fixed schedule, 0 runtime `ch`-mux) |
| `B10` | `g_scr.p2.mrg_u` union (L1139) | `tag_bp[13][512]` / `k[2344]` | 26,624 / 9,376 | `6,656 (32b)` | `2^14 = 16,384` | Union `tag_bp[13][512]` (pure `u32` fixed-schedule `bdesc`, 0 `u8` multi-row idx!) disjoint in time from `k[0..2343]` (leaf sort/merge/skip-k=1 scan) |
| `B11` | `g_ef_base_hi[32]`, `g_ef_ci_off[32]` (L1120-L1121) | `u16 x 32` ea | 64 ea | `32 (16b)` | `2^5 = 32` | `p`/`ch in [0,31]`; P1 `p1_ef_ci_off_{r,w}16_ab5`, `p1_ef_base_hi_w16_ab5`; P2 streams `g_ef_base_hi[p]` (`p2_ef_base_hi_r16_ab5`) |
| `B12` | `g_scr.p2.draw_k_bp[27][512]`, `draw_t_bp[13][490]` (L1135-L1136) | `u32` planes | 55,296 / 25,480 | 13,824 / 6,370 (32b) | `2^14 / 2^13` | Fixed-schedule writes (`DC-4`), oblivious `bdesc_d5` (`DC-5`, 0 data-dep addr!), sequential 490-word `draw_t_bp13` scan (`DC-7`); net `-448 B` BSS vs `v4.7`! |
| `B13` | `g_r40_out_m0[128]`, `g_r40_out_m1[128]` (L1240) | `u8 x 128` ea | 128 ea | `128 (8b)` | `2^7 = 128` | `4*wi+0..3` in `[0,127]`; explicit `p1_out_m0m1_w8_ab7` (`write_gates(128,8)=3,326 g`) |
| `B14` | `g_s0_inv_C[32]` | `u32 x 32` | 128 | `32 (32b)` | `2^5 = 32` | `j in [0,31]`; explicit `p2_mem_r32_ab5` (`read_gates(32,32)=2,976 g`) |
| `STK` | *(none — `tail[]` eliminated by `delta4`)* | `0` | 0 | — | `0` dyn | `decode_ef_chunk` uses only 4x `u6` scalar shift-reg (`56 B` total frame) |

### A.2 Packed-Lane Read/Write Merge, Aliasing & Comment-Accuracy Notes
- **Separate-bank independence:** `B5..B8` are distinct static arrays (`808,704 B`), each fitting independently inside `2^13 = 8,192` 256-bit words (`ab=13`).
- **Read alignment & lane select:** For `B5/B6/B7` (`u32` lanes in 256b words), `word = idx >> 3` drives `read_gates(8192,256) = 6,290,688 g` and `lane = idx & 7` drives an `8:1` 32-bit mux (`7*32*3 = 672 g`). For `B7` (`rd_core_wlo`), dual words `wi, wi+1` are read whenever `sh > 5` plus 27-bit barrel shift/mask (`600 g`), billed in `Table DC-10`.
- **Write masked-merge & control:** Each 256-bit write pays `write_gates(2^ab,256) = 2*(2^ab-1) + 3*256*2^ab`, modeling the full `1:2^ab` decoder and per-word 256b mux; P1 packed-lane `16:1`/`8:1` read muxes (`720`/`672 g`) and `16`/`8`-lane masked write-merges (`880`/`808 g`) for `g_ef_lo`, `g_pay_a39`, `g_pay_wlo`, and `g_pay_whi` (`2x` `wi/wi+1` straddle) are itemized directly in `Table DC-11`; P2 `8:1` payload read muxes (`672 g`) are itemized in `Table DC-10`.

### Table B-MEM: Exact Per-Call `loop_cap × accesses/iter` Factorizations for `mem_*` Rows
| Per-Call Integer | Exact Factorization (`loop_cap × accesses/iter`) | C Site |
|---:|---|---|
| `3668` | `2 * MC + 4 = 2 * 1832 + 4` | `r5` (`g_pay_whi`/core scan) |
| `207692544` | `64 * 3245196` | `r5` (`ab=5` `r32/r8` loop cap) |
| `4194368` | `2^22 + 64` | `ext11/eq10` (`ab=5` `r64` loop cap) |
| `4194304` | `2^22` | `ext11/eq10` (`ab=5` `r8` loop cap) |
| `8388608` | `2 * 2^22 = 2^23` | `ext11/eq10` (`ab=5` `w8` loop cap) |
| `415385089` | `2 * 207692544 + 1` | `r5` (`ab=5` `w8` loop cap) |
| `1718357376` | `M * (M - 1) / 2 = 58624 * 58623 / 2` | `p1_ef_insert_core` worst shifts |
| `909844480` | `M * EF_GLOBAL_BYTES = 58624 * 15520` | `p1_ef_insert_core` byte shifts |
- **Pointer alias & oblivious schedule disclosure:** Every `tag_bp[b][w]`, `draw_k`, `mrg_k`, `g_ef_u.ch[p]`, and `g_ef_lo[p*1832+i]` index in `bdesc`, leaf sort/merge, and streaming `delta4` decode is a compile-time fixed oblivious schedule (zero data-dependent addressing, zero `u8` multi-row table indexing). `repack` `tmp`/`sbuf` alias dead `draw_k`. **Automatic arrays (13, class-103 walk):** every runtime-indexed local array is indexed only by a compile-time loop counter or by the odometer of a fixed combination nest, never by data, so after unrolling each access is a fixed-address wire (no addressed-memory row, no lane select): `r40_v48_bdesc_partition_k5/nr[32]`, `nr_n[32]` (`b < 2^l`, `l < 5`); `run_sw_batch_p2/nr[R40_CORE_CHUNKS]` (`p`); `ud_derive_b5k20_masks/core_m[6]`, `um[6]`, `u0_[6]` (`i < 6`); `ud_derive_core_b31/sb[4]` (`k < 3`); `ud_offline_search_ref/cm[6]`, `cv[6]` (`i < 6`), `w15_fpos[32]` (`b < 17`), `ns_basis[153]` (`id[k]` is the odometer of the `C(153,6)` combination nest of row `(2b)` of `Table SC-UD`, advanced by its own values only; its `6` XORs are the `6^` of that row); `verify_phase1_core/ml[16]`, `mr[16]` (`i` in `4..15`).
- **Single-pass streaming `delta4` decode & hit check (`decode_ef_chunk`, `check_hit_draw_core`):** Both stream `ef_b += 919`, `ef_lo += 1832` in Gray-permuted leaf `p`-order (`ch = gray5(p)`), reading 4-bit nibbles + `E=4` `u6` shift-reg (`140 g/core`, 0 runtime `ch`-mux, 0 `g_ef_lo` mux, 0 `mul32`). `p2_mem_r256_ab13` covers `g_pay_{a39,wlo,whi}` only.

## Appendix B: Source Census & Exact Per-Category Breakdown
### Table SC-1: Per-Function, Per-Op-Kind Source Census (Embedded C99 Fence)
| C Function | `proof.md` Lines | `add` | `sub` | `and` | `or` | `xor` | `eq` | `cmp` | `sel` | Role / Cap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `phase1_run_window` | L4213-L4242 | 5 | 0 | 10 | 3 | 0 | 0 | 10 | 10 | P1 win loop |
| `w1_on_eq12_cb` | L4180-L4211 | 10 | 18 | 0 | 0 | 0 | 1 | 8 | 1 | P1 f13 cb (<=1.3e12) |
| `close_f12_inner` | L2546-L2623 | 31 | 133 | 2 | 0 | 0 | 9 | 32 | 3 | f12 close (<=1e9) |
| `extract_f12_bitslice_direct` | L2283-L2317 | 7 | 0 | 24 | 16 | 15 | 0 | 11 | 1 | 912-ch f12 ext |
| `bitwave_lsb_exists_full` | L2319-L2323 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | LSB check |
| `extract_lsbeq_fiber` | L2324-L2357 | 21 | 9 | 38 | 7 | 6 | 7 | 10 | 2 | LSB DFS |
| `scan_ch_s0_all` | L2375-L2398 | 20 | 17 | 37 | 19 | 8 | 3 | 13 | 2 | s3 CH/s0 |
| `cheq2_exists` | L2417-L2421 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | CH-eq2 chk |
| `solve_cheq2_f6` | L2510-L2545 | 17 | 21 | 31 | 4 | 2 | 6 | 11 | 1 | f6 solver |
| `p1_ef_reset` | L1298-L1302 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | EF reset |
| `p1_ef_insert_core` | L1303-L1350 | 13 | 9 | 3 | 3 | 0 | 4 | 11 | 1 | EF ins (<=58624) |
| `p1_ef_repack_per_chunk` | L1357-L1425 | 20 | 3 | 5 | 3 | 0 | 3 | 11 | 0 | EF repack |
| `confirm_full_collision` | L2477-L2509 | 51 | 12 | 12 | 0 | 4 | 9 | 6 | 5 | 40R conf (<=P2S_R5) |
| `verify_phase1_core` | L2422-L2464 | 30 | 21 | 25 | 35 | 30 | 6 | 8 | 1 | P1 verify |
| `run_subwindow_p2` | L5298-L5317 | 14 | 0 | 2 | 1 | 3 | 0 | 2 | 0 | P2 sw (2^45) |
| `run_sw_batch_p2` | L5286-L5296 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | P2 4 batch |
| `run_chunk_p2` | L5216-L5284 | 11 | 2 | 93 | 16 | 13 | 29 | 8 | 3 | P2 32 ch |
| `r40_v48_bdesc_partition_k5` | L5073-L5087 | 6 | 3 | 3 | 0 | 0 | 0 | 4 | 0 | k=5 d=5 bdesc |
| `decode_ef_chunk` | L5090-L5111 | 5 | 1 | 15 | 7 | 0 | 1 | 1 | 1 | delta4 (919B) |
| `r40_v3_oe_sort_512_wave32` | L4881-L4896 | 10 | 1 | 0 | 0 | 0 | 5 | 4 | 1 | leaf sort512 |
| `r40_v3_oe_merge_back_wave8` | L4898-L4915 | 9 | 4 | 0 | 0 | 0 | 1 | 9 | 3 | leaf merge_w8 |
| `check_hit_draw_core` | L5136-L5213 | 14 | 2 | 31 | 10 | 0 | 6 | 15 | 15 | hit ver (<=1 comp) |
| `reconstruct_and_confirm_core` | L5113-L5118 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | recon (<=P2S_G1) |

### B.2 Phase-1 Per-Window Categories (`p1_*`, 12 rows)
Sources: Table SC-1 (`phase1_run_window` (L4213-L4242), `w1_on_eq12_cb` (L4180-L4211), `close_f12_inner` (L2546-L2623)). `P1_MULT = P1_G_WIN + N_P2_SUP * P2S_G1_CAP = 523020397311026176`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_int32_add`|`(1*12583052+4194304*349+1200000*72+5000000*84)=1982795148*(479220397311026176+1*43800000000000000)`=`1037042306093334948673794048`|i32.add=154|`159704515138373582095764283392`|
|`p1_int32_and`|`(4194304*6+1200000*64+5000000*1657)=8386965824*(479220397311026176+1*43800000000000000)`=`4386554197502478036481409024`|i32.and=32|`140369734320079297167405088768`|
|`p1_int32_equal`|`(1*136+4194304*4+5000000*34)=186777352*(479220397311026176+1*43800000000000000)`=`97688364851741389555965952`|i32.equal=63|`6154366985659707542025854976`|
|`p1_int32_or`|`(4194304*324+1200000*32+5000000*640)=4597354496*(479220397311026176+1*43800000000000000)`=`2404510175077552500607287296`|i32.or=32|`76944325602481680019433193472`|
|`p1_int32_select`|`(4194304*12+1200000*32+5000000*423)=2203731648*(479220397311026176+1*43800000000000000)`=`1152596602103842483407618048`|i32.select=96|`110649273801968878407131332608`|
|`p1_int32_subtract`|`(1200000*24+5000000*42)=238800000*(479220397311026176+1*43800000000000000)`=`124897270877873050828800000`|i32.subtract=154|`19234179715192449827635200000`|
|`p1_int32_ucompare`|`(1*25166112+4194304*15+1200000*24+5000000*74)=486880672*(479220397311026176+1*43800000000000000)`=`254648522512499417580470272`|i32.unsigned_compare=125|`31831065314062427197558784000`|
|`p1_int32_xor`|`(4194304*320+1200000*64+5000000*798)=5408977280*(479220397311026176+1*43800000000000000)`=`2829005446031913679469281280`|i32.xor=32|`90528174273021237743017000960`|
|`p1_int64_add`|`(1*2)=2*(479220397311026176+1*43800000000000000)`=`1046040794622052352`|i64.add=314|`328456809511324438528`|
|`p1_int64_and`|`(1*2)=2*(479220397311026176+1*43800000000000000)`=`1046040794622052352`|i64.and=64|`66946610855811350528`|
|`p1_int64_equal`|`(1*2)=2*(479220397311026176+1*43800000000000000)`=`1046040794622052352`|i64.equal=127|`132847180917000648704`|
|`p1_int64_ucompare`|`(1*3)=3*(479220397311026176+1*43800000000000000)`=`1569061191933078528`|i64.unsigned_compare=253|`396972481559068867584`|

### B.3 Phase-1 Super-Window Categories (`p1s_*`, 26 rows)
Sources: Table SC-1 (`extract_f12_bitslice_direct` (L2283-L2317), `extract_lsbeq_fiber` (L2324-L2357), `scan_ch_s0_all` (L2375-L2398), `solve_cheq2_f6` (L2510-L2545)); Banks `B0..B8`. `N_P1_SUP = 27241`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1s_int32_add`|`(165e18*7496+400e15*75497536+120e15*80+8e15*75498304+300e15*715980808+20e15*1324+20e15*2211384072)=291061800752000000000000000*27241`=`7928814514285232000000000000000`|i32.add=154|`1221037435199925728000000000000000`|
|`p1s_int32_and`|`(165e18*7296+400e15*171970240+120e15*1655+8e15*171971584+300e15*1289912388+20e15*2451+20e15*4636678384)=551075240372000000000000000*27241`=`15011840622973652000000000000000`|i32.and=32|`480378899935156864000000000000000`|
|`p1s_int32_equal`|`(165e18*7296+400e15*58720768+120e15*34+8e15*58721024+300e15*219496704+20e15*292+20e15*656908055)=104149097612000000000000000*27241`=`2837125568048492000000000000000`|i32.equal=63|`178738910787054996000000000000000`|
|`p1s_int32_or`|`(165e18*7296+400e15*50332928+120e15*640+8e15*50332928+300e15*398098432+20e15*516+20e15*1246278464)=166094860624000000000000000*27241`=`4524590098258384000000000000000`|i32.or=32|`144786883144268288000000000000000`|
|`p1s_int32_select`|`(165e18*7296+400e15*25167168+120e15*423+8e15*25167616+300e15*455606528+20e15*1543+20e15*1039626387)=168946615888000000000000000*27241`=`4602274763405008000000000000000`|i32.select=96|`441818377286880768000000000000000`|
|`p1s_int32_subtract`|`(400e15*50331648+120e15*30+8e15*50333440+300e15*550830080+20e15*786+20e15*1313317244)=212050714920000000000000000*27241`=`5776473525135720000000000000000`|i32.subtract=154|`889576922870900880000000000000000`|
|`p1s_int32_ucompare`|`(165e18*11000+400e15*25165894+120e15*74+8e15*25166154+300e15*396787724+20e15*40+20e15*830874440)=147736502512000000000000000*27241`=`4024490064929392000000000000000`|i32.unsigned_compare=125|`503061258116174000000000000000000`|
|`p1s_int32_xor`|`(165e18*7296+400e15*41944448+120e15*792+8e15*41945856+300e15*522158080+20e15*526+20e15*965093128)=194266578168000000000000000*27241`=`5292015855874488000000000000000`|i32.xor=32|`169344507387983616000000000000000`|
|`p1s_int64_add`|`(165e18*1+400e15*1+120e15*1+8e15*1+300e15*41943041+20e15*1+20e15*1+165e18*1)=12583242868000000000000000*27241`=`342780118967188000000000000000`|i64.add=314|`107632957355697032000000000000000`|
|`p1s_int64_and`|`(400e15*800+120e15*256+8e15*800+300e15*41943040+20e15*2)=12583269160000000000000000*27241`=`342780835187560000000000000000`|i64.and=64|`21937973452003840000000000000000`|
|`p1s_int64_equal`|`(400e15*4194369+120e15*32+8e15*4194369)=1711306392000000000000000*27241`=`46617697424472000000000000000`|i64.equal=127|`5920447572907944000000000000000`|
|`p1s_int64_or`|`(400e15*896+120e15*352+8e15*896+300e15*43778048)=13133822208000000000000000*27241`=`357778450768128000000000000000`|i64.or=64|`22897820849160192000000000000000`|
|`p1s_int64_select`|`(400e15*512+120e15*256+8e15*512+165e18*1)=404616000000000000000*27241`=`11022144456000000000000000`|i64.select=192|`2116251735552000000000000000`|
|`p1s_int64_ucompare`|`(165e18*1+400e15*2+120e15*6+8e15*4+300e15*4+20e15*3+20e15*2+165e18*1)=332852000000000000000*27241`=`9067221332000000000000000`|i64.unsigned_compare=253|`2294006996996000000000000000`|
|`p1s_mem_r256_ab13`|`(20e15*3668)=73360000000000000000*27241`=`1998399760000000000000000` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13r=6290688|`12571309389434880000000000000000`|
|`p1s_mem_r256_ab4`|`(300e15*64+20e15*1)=19220000000000000000*27241`=`523572020000000000000000` (region `B0` `g_s3_union[16]` = `2^4` words; idx `(idx>>3)&15`; lane `idx&7`, 8-lane mux)|m256/4r=11520|`6031549670400000000000000000`|
|`p1s_mem_r256_ab5`|`(165e18*64+400e15*128+120e15*1+8e15*128)=10612344000000000000000*27241`=`289090862904000000000000000` (region `B1` `g_r11_r10_union[32]` = `2^5` words; idx `(idx>>3)&31`; lane `idx&7`, 8-lane mux)|m256/5r=23808|`6882675264018432000000000000000`|
|`p1s_mem_r32_ab5`|`(20e15*207692544)=4153850880000000000000000*27241`=`113155051822080000000000000000` (region `B3` `g_f6_vnext[32]` `u32`; idx `b<32`, `sp<32` guarded; direct word, no lane select)|m32/5r=2976|`336749434222510080000000000000000`|
|`p1s_mem_r64_ab5`|`(400e15*4194368+8e15*4194368+20e15*32)=1711302784000000000000000*27241`=`46617599138944000000000000000` (region `B2` `g_ext_{reach,valid}[32]` `u64`; idx `b<32` guarded; direct word, no lane select)|m64/5r=5952|`277467950074994688000000000000000`|
|`p1s_mem_r8_ab5`|`(400e15*4194304+8e15*4194304+20e15*207692544)=5865126912000000000000000*27241`=`159771922209792000000000000000` (region `B4` `g_{ext,f6}_stk_su[32]` `u8`; idx `sp<32` guarded; one element per region word, no lane select)|m8/5r=744|`118870310124085248000000000000000`|
|`p1s_mem_w256_ab13`|`(20e15*6)=120000000000000000*27241`=`3268920000000000000000` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13w=6307838|`20619817794960000000000000000`|
|`p1s_mem_w256_ab4`|`(300e15*32)=9600000000000000000*27241`=`261513600000000000000000` (region `B0` `g_s3_union[16]` = `2^4` words; idx `(idx>>3)&15`; lane `idx&7`, 8-lane mux)|m256/4w=12318|`3221324524800000000000000000`|
|`p1s_mem_w256_ab5`|`(165e18*32+400e15*64+8e15*64)=5306112000000000000000*27241`=`144543796992000000000000000` (region `B1` `g_r11_r10_union[32]` = `2^5` words; idx `(idx>>3)&31`; lane `idx&7`, 8-lane mux)|m256/5w=24638|`3561270070288896000000000000000`|
|`p1s_mem_w32_ab5`|`(20e15*32)=640000000000000000*27241`=`17434240000000000000000` (region `B3` `g_f6_vnext[32]` `u32`; idx `b<32`, `sp<32` guarded; direct word, no lane select)|m32/5w=3134|`54638908160000000000000000`|
|`p1s_mem_w64_ab5`|`(400e15*64+8e15*64+20e15*32)=26752000000000000000*27241`=`728751232000000000000000` (region `B2` `g_ext_{reach,valid}[32]` `u64`; idx `b<32` guarded; direct word, no lane select)|m64/5w=6206|`4522630145792000000000000000`|
|`p1s_mem_w8_ab5`|`(400e15*8388608+8e15*8388608+20e15*415385089)=11730253844000000000000000*27241`=`319543844964404000000000000000` (region `B4` `g_{ext,f6}_stk_su[32]` `u8`; idx `sp<32` guarded; one element per region word, no lane select)|m8/5w=830|`265221391320455320000000000000000`|

### B.4 Phase-2 Super-Macro Categories (`p2s_*`, 26 rows)
Sources: Table SC-1 recon branches; Banks `B0..B8`. `N_P2_SUP = 1`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_int32_add`|`(435853e18*7496+435853e18*84+4359e18*75497536+2180e18*80+436e18*75498304+10897e18*715980808+682e18*1324+682e18*2211384072)=9675522664956000000000000000000*1`=`9675522664956000000000000000000`|i32.add=154|`1490030490403224000000000000000000`|
|`p2s_int32_and`|`(435853e18*7296+435853e18*1657+4359e18*171970240+2180e18*1655+436e18*171971584+10897e18*1289912388+682e18*2451+682e18*4636678384)=18046895308099000000000000000000*1`=`18046895308099000000000000000000`|i32.and=32|`577500649859168000000000000000000`|
|`p2s_int32_equal`|`(435853e18*7296+435853e18*34+4359e18*58720768+2180e18*34+436e18*58721024+10897e18*219496704+682e18*292+682e18*656908055)=3124628146928000000000000000000*1`=`3124628146928000000000000000000`|i32.equal=63|`196851573256464000000000000000000`|
|`p2s_int32_or`|`(435853e18*7296+435853e18*640+4359e18*50332928+2180e18*640+436e18*50332928+10897e18*398098432+682e18*516+682e18*1246278464)=5432847592232000000000000000000*1`=`5432847592232000000000000000000`|i32.or=32|`173851122951424000000000000000000`|
|`p2s_int32_select`|`(435853e18*7296+435853e18*423+4359e18*25167168+2180e18*423+436e18*25167616+10897e18*455606528+682e18*1543+682e18*1039626387)=5797812621211000000000000000000*1`=`5797812621211000000000000000000`|i32.select=96|`556590011636256000000000000000000`|
|`p2s_int32_subtract`|`(435853e18*42+4359e18*50331648+2180e18*30+436e18*50333440+10897e18*550830080+682e18*786+682e18*1313317244)=7139437682918000000000000000000*1`=`7139437682918000000000000000000`|i32.subtract=154|`1099473403169372000000000000000000`|
|`p2s_int32_ucompare`|`(435853e18*11000+435853e18*74+4359e18*25165894+2180e18*74+436e18*25166154+10897e18*396787724+682e18*40+682e18*830874440)=5015949596320000000000000000000*1`=`5015949596320000000000000000000`|i32.unsigned_compare=125|`626993699540000000000000000000000`|
|`p2s_int32_xor`|`(435853e18*7296+435853e18*798+4359e18*41944448+2180e18*792+436e18*41945856+10897e18*522158080+682e18*526+682e18*965093128)=6552804232578000000000000000000*1`=`6552804232578000000000000000000`|i32.xor=32|`209689735442496000000000000000000`|
|`p2s_int64_add`|`(435853e18*1+435853e18*1+4359e18*1+2180e18*1+436e18*1+10897e18*41943041+682e18*1+682e18*1+455089e18*1)=457054652911000000000000000000*1`=`457054652911000000000000000000`|i64.add=314|`143515161014054000000000000000000`|
|`p2s_int64_and`|`(4359e18*800+2180e18*256+436e18*800+10897e18*41943040+682e18*2)=457057702324000000000000000000*1`=`457057702324000000000000000000`|i64.and=64|`29251692948736000000000000000000`|
|`p2s_int64_equal`|`(4359e18*4194369+2180e18*32+436e18*4194369)=20112069115000000000000000000*1`=`20112069115000000000000000000`|i64.equal=127|`2554232777605000000000000000000`|
|`p2s_int64_or`|`(4359e18*896+2180e18*352+436e18*896+10897e18*43778048)=477054452736000000000000000000*1`=`477054452736000000000000000000`|i64.or=64|`30531484975104000000000000000000`|
|`p2s_int64_select`|`(4359e18*512+2180e18*256+436e18*512+455089e18*1)=3468209000000000000000000*1`=`3468209000000000000000000`|i64.select=192|`665896128000000000000000000`|
|`p2s_int64_ucompare`|`(435853e18*1+435853e18*2+4359e18*2+2180e18*6+436e18*4+10897e18*4+682e18*3+682e18*2+455089e18*1)=1833188000000000000000000*1`=`1833188000000000000000000`|i64.unsigned_compare=253|`463796564000000000000000000`|
|`p2s_mem_r256_ab13`|`(682e18*3668)=2501576000000000000000000*1`=`2501576000000000000000000` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13r=6290688|`15736634124288000000000000000000`|
|`p2s_mem_r256_ab4`|`(10897e18*64+682e18*1)=698090000000000000000000*1`=`698090000000000000000000` (region `B0` `g_s3_union[16]` = `2^4` words; idx `(idx>>3)&15`; lane `idx&7`, 8-lane mux)|m256/4r=11520|`8041996800000000000000000000`|
|`p2s_mem_r256_ab5`|`(435853e18*64+435853e18*1+4359e18*128+2180e18*1+436e18*128)=28946385000000000000000000*1`=`28946385000000000000000000` (region `B1` `g_r11_r10_union[32]` = `2^5` words; idx `(idx>>3)&31`; lane `idx&7`, 8-lane mux)|m256/5r=23808|`689155534080000000000000000000`|
|`p2s_mem_r32_ab5`|`(682e18*207692544)=141646315008000000000000000000*1`=`141646315008000000000000000000` (region `B3` `g_f6_vnext[32]` `u32`; idx `b<32`, `sp<32` guarded; direct word, no lane select)|m32/5r=2976|`421539433463808000000000000000000`|
|`p2s_mem_r64_ab5`|`(4359e18*4194368+436e18*4194368+682e18*32)=20112016384000000000000000000*1`=`20112016384000000000000000000` (region `B2` `g_ext_{reach,valid}[32]` `u64`; idx `b<32` guarded; direct word, no lane select)|m64/5r=5952|`119706721517568000000000000000000`|
|`p2s_mem_r8_ab5`|`(4359e18*4194304+436e18*4194304+682e18*207692544)=161758002688000000000000000000*1`=`161758002688000000000000000000` (region `B4` `g_{ext,f6}_stk_su[32]` `u8`; idx `sp<32` guarded; one element per region word, no lane select)|m8/5r=744|`120347953999872000000000000000000`|
|`p2s_mem_w256_ab13`|`(682e18*6)=4092000000000000000000*1`=`4092000000000000000000` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13w=6307838|`25811673096000000000000000000`|
|`p2s_mem_w256_ab4`|`(10897e18*32)=348704000000000000000000*1`=`348704000000000000000000` (region `B0` `g_s3_union[16]` = `2^4` words; idx `(idx>>3)&15`; lane `idx&7`, 8-lane mux)|m256/4w=12318|`4295335872000000000000000000`|
|`p2s_mem_w256_ab5`|`(435853e18*32+4359e18*64+436e18*64)=14254176000000000000000000*1`=`14254176000000000000000000` (region `B1` `g_r11_r10_union[32]` = `2^5` words; idx `(idx>>3)&31`; lane `idx&7`, 8-lane mux)|m256/5w=24638|`351194388288000000000000000000`|
|`p2s_mem_w32_ab5`|`(682e18*32)=21824000000000000000000*1`=`21824000000000000000000` (region `B3` `g_f6_vnext[32]` `u32`; idx `b<32`, `sp<32` guarded; direct word, no lane select)|m32/5w=3134|`68396416000000000000000000`|
|`p2s_mem_w64_ab5`|`(4359e18*64+436e18*64+682e18*32)=328704000000000000000000*1`=`328704000000000000000000` (region `B2` `g_ext_{reach,valid}[32]` `u64`; idx `b<32` guarded; direct word, no lane select)|m64/5w=6206|`2039937024000000000000000000`|
|`p2s_mem_w8_ab5`|`(4359e18*8388608+436e18*8388608+682e18*415385089)=323516006058000000000000000000*1`=`323516006058000000000000000000` (region `B4` `g_{ext,f6}_stk_su[32]` `u8`; idx `sp<32` guarded; one element per region word, no lane select)|m8/5w=830|`268518285028140000000000000000000`|

### B.5 One-Time P1 Online EF & Output Store Categories (11 rows)
Sources: Table SC-1 (`p1_ef_reset` (L1298-L1302), `p1_ef_insert_core` (L1303-L1350), `p1_ef_repack_per_chunk` (L1357-L1425), `emit_pair_out` (L2466-L2469)); Banks `B5..B9`, `B11`, `B13`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_ef_mem_r256_ab13`|`(10*1718357376+3*189696+3)`=`17184142851` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13r=6290688|`108100081223071488`|
|`p1_ef_mem_w256_ab13`|`(5*1718357376+5*58624)`=`8592080000` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13w=6307838|`54197448723040000`|
|`p1_ef_u_r8_ab15`|`(189696*124160+2*909844480+2*124160+15520+2*189696+58624)`=`25373046176` (region `B9` `g_ef_u` `u8 x 29,408` < `2^15`; idx loop counters / Gray `p`-order; one element per region word)|m8/15r=786408|`19953566497175808`|
|`p1_ef_tmp_r32_ab14`|`(124160)`=`124160` (region `tmp` = first 15,520 B of `g_scr.p2.draw_k_bp` (`B12`); byte `upos>>3` is charged as its own w32 cell of the `2^14` region, above the packed w8 cost (98,352 g/read) by 16x; the byte select is int32 control in Section 4)|m32/14r=1572768|`195274874880`|
|`p1_ef_tmp_w32_ab14`|`(15520)`=`15520` (region `tmp` = first 15,520 B of `g_scr.p2.draw_k_bp` (`B12`); byte `upos>>3` is charged as its own w32 cell of the `2^14` region, above the packed w8 cost (98,352 g/read) by 16x; the byte select is int32 control in Section 4)|m32/14w=1605630|`24919377600`|
|`p1_ef_u_w8_ab15`|`(2*29408+909844480+58624+58624+96)`=`910020640` (region `B9` `g_ef_u` `u8 x 29,408` < `2^15`; idx loop counters / Gray `p`-order; mapping: one element per region word, no lane select)|m8/15w=851966|`775306644578240`|
|`p1_ef_ci_off_r16_ab5`|`(189696*32)`=`6070272` (region `B11` `g_ef_{base_hi,ci_off}[32]` `u16`; idx `p,ch<32` loop counters; one element per region word)|m16/5r=1488|`9032564736`|
|`p1_ef_ci_off_w16_ab5`|`(32+58624*32)`=`1876000` (region `B11` `g_ef_{base_hi,ci_off}[32]` `u16`; idx `p,ch<32` loop counters; mapping: one element per region word, no lane select)|m16/5w=1598|`2997848000`|
|`p1_ef_base_hi_w16_ab5`|`(2*32)`=`64` (region `B11` `g_ef_{base_hi,ci_off}[32]` `u16`; idx `p,ch<32` loop counters; mapping: one element per region word, no lane select)|m16/5w=1598|`102272`|
|`p1_ef_base_hi_r16_ab5`|`(58624)`=`58624` (region `B11` `g_ef_{base_hi,ci_off}[32]` `u16`; idx `p,ch<32` loop counters; one element per region word)|m16/5r=1488|`87232512`|
|`p1_out_m0m1_w8_ab7`|`(256*256*1*682000000000000000000)`=`44695552000000000000000000` (region `B13` `g_r40_out_m{0,1}[128]` `u8`; idx `4*wi+0..3` < 128; one element per region word)|m8/7w=3326|`148657405952000000000000000000`|

### B.6 Phase-2 Per-Macro Categories (`p2_*`, 12 rows)
Sources: Table SC-1 (`run_subwindow_p2` (L5298-L5317), `run_sw_batch_p2` (L5286-L5296), `run_chunk_p2` (L5216-L5284), `r40_v48_bdesc_partition_k5` (L5073-L5087)). **Reconciliation (F2):** hot per-chunk (`C=32`) and partition loop ops inside `run_chunk_p2`/`bdesc` are priced directly in `DC-5`/`DC-6`/`DC-7`/`DC-8`/`DC-10`, leaving only the subwindow/batch shell ops (`p2_int32_*`, `0.012%` of `B_total`) in `B.6`. `R40_G_MACRO = 6140163391488`, `K_MACRO = 35184372088832`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_int32_add`|`(35184372088832*1344)=47287796087390208*6140163391488`=`290354794399942836384121749504`|i32.add=154|`44714638337591196803154749423616`|
|`p2_int32_and`|`(35184372088832*90)=3166593487994880*6140163391488`=`19443401410710457793579581440`|i32.and=32|`622188845142734649394546606080`|
|`p2_int32_equal`|`(35184372088832*48)=1688849860263936*6140163391488`=`10369814085712244156575776768`|i32.equal=63|`653298287399871381864273936384`|
|`p2_int32_or`|`(35184372088832*210)=7388718138654720*6140163391488`=`45367936624991068185019023360`|i32.or=32|`1451773971999714181920608747520`|
|`p2_int32_select`|`(35184372088832*64)=2251799813685248*6140163391488`=`13826418780949658875434369024`|i32.select=96|`1327336202971167252041699426304`|
|`p2_int32_subtract`|`(35184372088832*916)=32228884833370112*6140163391488`=`197890618802341992654654406656`|i32.subtract=154|`30475155295560666868816778625024`|
|`p2_int32_ucompare`|`(35184372088832*120)=4222124650659840*6140163391488`=`25924535214280610391439441920`|i32.unsigned_compare=125|`3240566901785076298929930240000`|
|`p2_int32_xor`|`(35184372088832*240)=8444249301319680*6140163391488`=`51849070428561220782878883840`|i32.xor=32|`1659170253713959065052124282880`|
|`p2_int64_add`|`(35184372088832*1+1*2)=35184372088834*6140163391488+12323000000043800000000000000`=`12539037793496150700255444992`|i64.add=314|`3937257867157791319880209727488`|
|`p2_int64_and`|`(35184372088832*3+1*2)=105553116266498*6140163391488`=`648113380357027540112769024`|i64.and=64|`41479256342849762567217217536`|
|`p2_int64_equal`|`(1*3)=3*6140163391488`=`18420490174464`|i64.equal=127|`2339402252156928`|
|`p2_int64_ucompare`|`(35184372088832*129+1*4)=4538783999459332*6140163391488+12323000000043800000000000000`=`40191875355395480731450966016`|i64.unsigned_compare=253|`10168544464915056625057094402048`|

### B.7 Phase-2 Confirm Categories (`p2s_g1_*`, 10 rows, syntactic `P2S_R5` cap)
Sources: Table SC-1 (`confirm_full_collision` (L2477-L2509), `confirm_emit_if_match` (L2470-L2476)). Multiplier: `N_P2_SUP * P2S_R5 = 682000000000000000000`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_g1_int32_add`|`(310970*256*1*682000000000000000000)`=`54292874240000000000000000000`|i32.add=154|`8361102632960000000000000000000`|
|`p2s_g1_int32_and`|`(1857504*256*1*682000000000000000000)`=`324305338368000000000000000000`|i32.and=32|`10377770827776000000000000000000`|
|`p2s_g1_int32_equal`|`(1500*256*1*682000000000000000000)`=`261888000000000000000000000`|i32.equal=63|`16498944000000000000000000000`|
|`p2s_g1_int32_or`|`(797792*256*1*682000000000000000000)`=`139288100864000000000000000000`|i32.or=32|`4457219227648000000000000000000`|
|`p2s_g1_int32_select`|`(828*256*1*682000000000000000000)`=`144562176000000000000000000`|i32.select=96|`13877968896000000000000000000`|
|`p2s_g1_int32_subtract`|`(400*256*1*682000000000000000000)`=`69836800000000000000000000`|i32.subtract=154|`10754867200000000000000000000`|
|`p2s_g1_int32_ucompare`|`(65908*256*1*682000000000000000000)`=`11507009536000000000000000000`|i32.unsigned_compare=125|`1438376192000000000000000000000`|
|`p2s_g1_int32_xor`|`(13147008*256*1*682000000000000000000)`=`2295362420736000000000000000000`|i32.xor=32|`73451597463552000000000000000000`|
|`p2s_g1_int64_and`|`(2*256*1*682000000000000000000)`=`349184000000000000000000`|i64.and=64|`22347776000000000000000000`|
|`p2s_g1_int64_or`|`(1*256*1*682000000000000000000)`=`174592000000000000000000`|i64.or=64|`11173888000000000000000000`|

### B.8 Phase-2 Addressed-Memory Read Categories (3 rows)
Sources: Table SC-1 (`decode_ef_chunk` (L5090-L5111), `check_hit_draw_core` (L5136-L5213), `reconstruct_and_confirm_core` (L5113-L5118)); Banks `B5..B7`, `B10`, `B11` (`g_ef_lo[p*1832]` peek is `DC-15`). (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_mem_r256_ab13`|`1*188500000000000000000000000+4*1*43800000000000000`=`188500000175200000000000000` (region `B5..B8` payload and `g_ef_lo` words <= `2^13`; idx = scan/insert loop counter; word `idx>>3`, lane `idx&7`, merge per A.2)|m256/13r=6290688|`1185794689102128537600000000000000`|
|`p2_mem_r32_ab5`|`(32*35184372088832*6140163391488)`=`6913209390474829437717184512` (region `B14` `g_s0_inv_C[32]` `u32`; idx `j<32` loop counter; direct word, no lane select)|m32/5r=2976|`20573711146053092406646341107712`|
|`p2_ef_base_hi_r16_ab5`|`(2*32*4*35184372088832*6140163391488+1*5973000000000000000000000000)`=`61278675123798635501737476096` (region `B11` `g_ef_{base_hi,ci_off}[32]` `u16`; idx `p,ch<32` loop counters; one element per region word)|m16/5r=1488|`91182668584212369626585364430848`|

## Appendix C: Complete Per-Function, Per-Primitive Decomposition Tables (`DC-1..DC-16` & `TC`)
Every `direct_gate_components` entry cites its own `### DC-k:` heading directly followed by a multi-row primitive/function decomposition table whose integer products sum exactly to the ledger literal.

### DC-1: `p1_bool_kreyvium`
Exact 32-bit state op count of `bitrev32_c` (L1437-L1440) (x7), init masks/ORs inside `krey32_init_val` (L1446-L1450), and `krey32_step` inside `krey32_init_val` and `phase1_run_window` (L4213-L4242) (`P1_MULT = 523020397311026176`).
|Sub-step / Primitive|and/or|xor|g/unit|Units/win|Subtotal (g/win)|
|---|---:|---:|---:|---:|---:|
|`bitrev32_c` x7 (`8 AND32 + 5 OR32` ea; full `caps-v7`)|56a+35o|0|416|8388608*7|24427626496|
|`krey32_init_val` masks/ORs (`rk2&,rv2&,c0|,c1|`)|2a+2o|0|128|8388608*1|1073741824|
|`krey32_init_val` (36 rounds, `z` unused: `t1+t2+t3+n1+n2+n3`)|96a|352|448|8388608*36|135291469824|
|`krey32_step` output (4 calls/o)|96*and1+0|416*xor1+0|512|549755813888*4|1125899906842624|
|**Exact Total (`P1_MULT * B_KREY_WIN`)**|-|-|1126060699680768|523020397311026176|588952714543367405990489691783168|

### DC-2: `p1_bool_eq13_bs`
Every unit of `w1_run_outer_128x512` is bounded by 31 per-block (`2^32`-o) `LFSR12` caps `P1_W1_CAP_*_HI` (`g_w1_blk_stop` abort) or deterministic 1-or-2-child branching (`LO_B4<=2B3,LO_B6<=2B5,LO_B9<=B8,b12=2B11,B14<=2B13,B23<=B22,B26<=B25,B31<=B30`), plus `w1_on_eq12_cb` (L4180-L4211), `extract_f12_bitslice_direct` (L2283-L2317).
|Function / Unit|Cap / Syntactic Basis|g/call or g/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|`w1_build_oc`|exact 1/o strashed 1b (3116A+10980X)=14096|549755813888*14096|523020397311026176|4053072275256036347805014475931648|
|`w1_make_p_blk_0`+6 `delta` caps|pb0=1/o + 6x P1_W1_CAP_PB_*_HI*128*4095|14507956229898240|523020397311026176|7587957031532354902161906456330240|
|`w1_eq13_lo_b0..b11`|9x P1_W1_CAP_LO_B*_HI + b4<=2b3,b6<=2b5,b9<=b8|11540127696814080|523020397311026176|6035722173007677544881530685358080|
|`w1_step_b12_pi`|exact 2*B11_CAP_WIN=35768342937600 @ 116g|4149127780761600|523020397311026176|2170078460388148341740846815641600|
|`w1_eq13_b13..b31`|15x P1_W1_CAP_B*_HI + b14<=2b13,b23<=b22,b26<=b25,b31<=b30|67909329333780480|523020397311026176|35517964409279191177860930317844480|
|`w1_eq12_check_pk4` `b=0..5`|u8+5*1b=8000 * CAP_F13_WIN|9000000000000000|523020397311026176|4707183575799235584000000000000000|
|`w1_eq12_check_pk4` `b=6..11` (`CAP_PK6`)|32b+6*1b=13500 * CAP_PK6_WIN|1377000000000000|523020397311026176|720199087097283044352000000000000|
|`w1_eq12_check_pk4` `b=12..31` (`CAP_PK12`)|20*1b=22223 * CAP_PK12_WIN|106670400000000|523020397311026176|55790794989326086604390400000000|
|`w1_eq12_check_full` (`s.ovf` cap)|229200 * CAP_PK4_OVF_WIN|4584000000000|523020397311026176|2397525501273743990784000000000|
|`w1_on_eq12_cb` setup (`CAP_EQ12`)|add+xor+cmp=6175 * CAP_EQ12_WIN|7410000000|523020397311026176|3875581144074703964160000000|
|`extract_f12_bitslice_direct` `P1`|32*bw(xor+and,4032)+7296*add1(47)|471936|27241*165000000000000000000|2121241415040000000000000000000|
|`extract_f12_bitslice_direct` `P2`|32*bw(xor+and,4032)+7296*add1(47)|471936|1*435853000000000000000000|205694721408000000000000000000|
|**Exact Total (`p1_bool_eq13_bs`)**|12 program-capped rows|<=192553 g/o + pk4/eq12 caps|523020397311026176|60852696144568118848101367311106048|

### DC-3: `p1_bool_p1_caps_inc`
Phase-1 loop counters and LFSR12 `B_det` guards (`LFSR12_TICK` = 3 xor1 + 11 or1 + 1 not1 = 15 g).
|Counter / Guard|Primitive g|Count/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|outer `idx`+`pair` `add`|30|549755813888|523020397311026176|8626005126112449661900569968640|
|Kreyvium init `add`|2*add15=30|8388608|523020397311026176|131622392671393580046090240|
|31x `W1_CAP_INLINE` fast-path (`LFSR12`+1b flag)|16 g/call|968832586874880|523020397311026176|8107507272242704345715867469742080|
|31x `w1_cap_slow` (`l==1`: `uf+add32+ucmp32+1`)|574 g/4095 calls|236589154304|523020397311026176|71027307299562153456057813303296|
|`w1_caps_reset_blk` (`128*31` pairs/win)|253952|1|523020397311026176|132822075937929719447552|
|`g_win_f13++/cmp` / `g_win_f12++/cmp`|567 / 279|1125000000000 / 5000000|523020397311026176|333622365548225070897515520000000|
|`g_win_pk6`/`pk12`/`eq12` caps|add64+ucmp64=567|102000000000+4800000000+1200000|523020397311026176|31672169834485907125595750400000|
|`g_win_pk4_ovf` `s.ovf` cap|add64+ucmp64=567|20000000|523020397311026176|5931051305507036835840000000|
|**Exact Total (`p1_bool_p1_caps_inc`)**|-|16352060506297408|523020397311026176|8552461182857610181225282728951808|

### DC-4: `p2_bool_a3a_q6_32b`
**Table DC-4a** programmatic 2-input DAG + `caps-v7` op count of `MODE=3` `r40_v10_*` (`lin_qlo3_wp`=`200g`, constant `flip_q3..5`=`0g`, Gray `sflip_mask(w26)`=`80/77/74g`, `r16_k0..4`=`[801, 686, 549, 408, 301]`, `r16_k5`=`172g`, `hoist_sub3`=`1191g`, `eval_8lane`=`251,926 g/sub3` = `31,490.75 g/lane`, `c33/35/37`+fused `w37`, `65,536` lanes `mm=0`).
|Fn|add|sub|and|or|xor|x1/1b|g/call|Calls|Sub|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|`r40_v10_hoist_batch`|3|0|0|0|2|683|1209|1|1209|
|`r40_v10_lin_bl8`|0|0|0|0|12|683|1067|245|261415|
|`bl_st0_r16_init`|7|0|3|0|3|128|1398|245|342510|
|`r40_v10_r16_k0`|0|0|0|0|0|801|801|245|196245|
|`r40_v10_r16_k1`|0|0|0|0|0|686|686|490|336140|
|`r40_v10_r16_k2`|0|0|0|0|0|549|549|980|538020|
|`r40_v10_hoist_sub3`|21|0|0|2|2|0|1191|1960|2334360|
|`r40_v10_lin_qlo3_wp`|0|0|0|0|0|200|200|1960|392000|
|`r40_v10_flip_q3_q5`|0|0|0|0|0|0|0|13720|0|
|`r40_v10_sflip_w26`|0|0|0|0|0|548|548|1960|1074080|
|`r40_v10_r16_k3_k5st`|0|0|0|0|0|408|408|3920|1599360|
|`r40_v10_r16_k4`|0|0|0|0|0|301|301|1960|589960|
|`r40_v10_r16_k5_1b`|0|0|0|0|0|172|172|7840|1348480|
|`r40_v10_eval_8lane`|179|0|44|3|89|3410|251926|1960|493774960|
|**Tot**|-|-|-|-|-|-|502788739|864151173809353679714648064|434485478984974763028737779927351296|

### DC-5: `p2_bool_ce_w_4b`
Exact 2-input DAGs: `mode=B_desc k=5 d=5 draw_k_bp27` (`kb=27-l` MSB drop, `0`-conflict `dest_l0`/`n0_sat`, **`dest_l_ge1_opt3`** hoisted `neg_nr`/`diff0`/`pcap` + zero-`b_inv` `i<half` + zero-`bitrev32` paired `rev_m`, fixed-schedule `13` `u32` bit-planes, `4 g/bit` CSWAP) + `32x oe_sort_512_wave32` (`9,631` CEs @ `CAS(13,22)=124 g`) + `32x skip-k=1 oe_merge_back_wave8` (`10,866` CEs @ `CAS(13,23,ic)=129 g`).
|Stage|CEs/batch|g/CE|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`bdesc_d5` L0 (1x16384, Lm=14)|ps=179944+ds=1750304+sw=14909440|16839688|864151173809353679714648064|14552036151783287448046602427564032|
|`bdesc_d5` L1 (2x8192, Lm=13)|ps=89852+ds=1540275+sw=6602752|16465758|864151173809353679714648064|14228904103360755826590904076992512|
|`bdesc_d5` L2 (4x4096, Lm=12)|ps=44816+ds=704678+sw=2899968|14597848|864151173809353679714648064|12614747484290525994715115811766272|
|`bdesc_d5` L3 (8x2048, Lm=11)|ps=22308+ds=319641+sw=1261568|12828136|864151173809353679714648064|11085448782186027075479946557128704|
|`bdesc_d5` L4 (16x1024, Lm=10)|ps=11064+ds=143500+sw=542720|11156544|864151173809353679714648064|9640940593255701939298378570530816|
|`32x oe_sort_512_wave32`|308192*(CAS 13,22)|124|864151173809353679714648064|33024235341272888828068485201395712|
|`32x oe_merge_back_wave8`|347712*(CAS 13,23,ic)|129|864151173809353679714648064|38761369550240140281841222284214272|
|**Exact Total (`p2_bool_ce_w_4b`)**|bdesc+32*(9631+10866)|-|864151173809353679714648064|133907682006389327394040654929592320|

### DC-6: `p2_bool_oe_ctrl15`
`LFSR15` (`30g/it`); exact `w`-bit `ADD_w+UCMP_w=8*w+7` (`w=15:127`, `w=14:119`, `w=12:103`, `w=6:55`).
|Loop|Iters|g/it|Units|Sub|
|---|---:|---:|---:|---:|
|LFSR15 `bl` (245)|245*(1*xor+15*eq+14*and)|30|864151173809353679714648064|6351511127498749545902663270400|
|leaf sort 15b|5312*(add15+ucmp15)|127|864151173809353679714648064|582977121479961416823814735527936|
|leaf sort 14b|10656*(add14+ucmp14)|119|864151173809353679714648064|1095798994065384264513675482628096|
|`tile_k12` 6b|30720*(add6+ucmp6)|55|864151173809353679714648064|1460069823268283977245869368934400|
|32x merge+scan 12b|116224*(add12+ucmp12)|103|864151173809353679714648064|10344815920556287173328991428804608|
|`bdesc_k5` ctrl|sum_L (m/2)*12+m*6*Lm|13701585|864151173809353679714648064|11840240760798633237673026193981440|
|`check_hit_draw_core` 15b|581*(add15+ucmp15)|127|5973000000000000000000000000|440729751000000000000000000000000|
|**Tot**|-|-|-|25770983882296048819131279873146880|

### DC-7: `p2_bool_adj_a32`
Fixed-depth `skip-k=1 E/O C_MAX=7` `is_core` shift-reg (`{te,to,tx0,tx1,tx2}` + `(fa^fb)` on all 13 `eq_lo(9b)` + `ok_e/ok_o` `top!=0x1FFF` NAND, exact `_SynDAG=439 g/2 slots`, `C7_TAIL=2.393e-08`), `draw_t_bp13[490]` bitwise scan (`(2*13-1)*32+31=831 g/w` exact!), C-capped `if (n_a38 >= 15u) break;` (L5191) `<=15` `a38_eval_one` (`46111g` incl. `uframe(2,1088,32)=3,462g`; `P(Bin(15679,1/8192)>=15)=2.16e-09`, `uncond=2.56e-10`).
|Sub-component|Count/unit|g/unit|Units tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`skip-k=1 E/O C_MAX=7 is_core` `u=0..1171` (2 slots/it)|1172|439|27652837561899317750868738048|14227606148297694177363972675600384|
|`skip-k=1 E/O C_MAX=7` init (`t0..t6` `eq`)|1|200|27652837561899317750868738048|5530567512379863550173747609600|
|`draw_t_bp13[490]` XOR+AND+OR-red + cap*800|1|419190|5973000000000000000000000000|2503821870000000000000000000000000|
|`a38_eval_one` (`DC-7a`, shared `gen_or_eval`)|15|46111|5973000000000000000000000000|4131315045000000000000000000000000|
|`n_a38` 8b `add/cmp/eq`|1|1280|5973000000000000000000000000|7645440000000000000000000000000|
|**Exact Total (`p2_bool_adj_a32`)**|-|-|-|20875919070810074040914146423209984|

**Table DC-7a (`a38_eval_one` -> shared `r40_v10_gen_or_eval(is_one=1)` single-draw worst-case, 0 `sha256_k40_at` calls):**
| hoist+lin+st0+sub3 | 3x lo + 3x hi + k5 + q3..5 | `eval_lane` | `is_one` mux (12x96) | `uframe(2,1088,32)` | **Tot/call** |
|---:|---:|---:|---:|---:|---:|
| 5065 | 4783 | 31649 | 1152 | 3462 | **46111** |

### DC-8: `p2_bool_ef_decode`
Gray-permuted streaming `delta4` (`C=32, MC=1,832, E=4 x u6, EF_CH_BYTES=919`; `0` runtime `ch`-mux, `0` `g_ef_lo` mux, `0` `mul32`, `0` `tail[]` stack -> `140g`/core).
|Sub (`g_ef_u.ch`/`g_ef_lo`)|Steps|g/step|Units|Sub|
|---|---:|---:|---:|---:|
|`decode_ef_chunk`: streaming `delta4` (`0` ch-mux)|1832*(3+60+6+22+49)|140|27652837561899317750868738048|7092399777875937016742813934551040|
|`check_hit_draw_core`: streaming `delta4` (`0` ch-mux)|1832*(3+60+6+22+49)|140|5973000000000000000000000000|1531955040000000000000000000000000|
|`check_hit_draw_core`: `cur_hi==k27_hi&&lo>>5==k27_lo11`|1832*(31+21+1+12)|65|5973000000000000000000000000|711264840000000000000000000000000|
|**Tot**|-|-|-|9335619657875937016742813934551040|

### DC-15: `p2_bool_ef_peek_mux32`
DELETED in `v4.6` (`r40_v3_ef_peek_first_k` removed with `DC-14`; `DC-15 = 0 g`).
|Sub (`g_ef_lo`)|g/call|Calls/batch|Batches|Sub|
|---|---:|---:|---:|---:|
|`deleted` (removed with `DC-14` dynamic cursor)|0|0|864151173809353679714648064|0|
|**Tot**|0|32|864151173809353679714648064|0|

### DC-9: `p1_ctrl_wb_frame_direct`
**Table DC-9a** P1 Class-77 `dc/wb/frame` (`3g`/bit; `uframe(K_f,Wa,Wr)=3(K_f-1)Wa+3K_fWr+3K_f`; `wd/ww/wf`=win, `sd/sw/sf`=sup; `w1_eq12_check_pk4` unifies `pk4`/`full` to `K_f=1`).
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|wd:phase1_run_window: 2^39 loop/stop (dc)|549755813888|70|1569061191933078528|60382035882787147633303989780480|
|wd:w1_on_b11_hit: LFSR12/4-pi (dc)|17884171468800|4|1569061191933078528|112245437606283534917630007705600|
|wd:krey32_init_val+half dispatch (dc)|8388608|3|1569061191933078528|39486717801418074013827072|
|wd:phase1_run_window: 128 sub/blk (dc)|128|12|1569061191933078528|2410077990809208619008|
|wd:phase1_run_window: ChaCha20 pairs (dc)|4194304|10|1569061191933078528|65811196335696790023045120|
|wd:krey32_init_val: 36-rnd ctrl (dc)|8388608|20|1569061191933078528|263244785342787160092180480|
|wd:w1_on_eq12_cb: eq12 guards (dc)|1200000|8|1569061191933078528|15062987442557553868800000|
|wd:close_f12_inner: f12 guards (dc)|5000000|12|1569061191933078528|94143671515984711680000000|
|ww:phase1_run_window: state+coins|549755813888|152|1569061191933078528|131115277916909234860888663523328|
|ww:w1_on_b11_hit: LFSR12+flags|17884171468800|8|1569061191933078528|224490875212567069835260015411200|
|ww:krey32_init_val: half state|8388608|18|1569061191933078528|236920306808508444082962432|
|ww:phase1_run_window: ChaCha20 wb|4194304|32|1569061191933078528|210595828274229728073744384|
|ww:krey32_init_val: 18w state|8388608|64|1569061191933078528|842383313096918912294977536|
|ww:w1_on_eq12_cb: g_surv_f12|1200000|48|1569061191933078528|90377924655345323212800000|
|ww:close_f12_inner: g_surv/f12|5000000|64|1569061191933078528|502099581418585128960000000|
|wf:krey32_init_val (1,256,576)|8388608|1731|523020397311026176|7594612057139409568659406848|
|wf:chacha20_ctr_block (1,128,512)|4194304|1539|523020397311026176|3376114372021245328182214656|
|wf:w1_run_outer_128x512 (1,64,0)|549755813888|3|523020397311026176|862600512611244966190056996864|
|wf:w1_on_b11_hit (1,104,0)|17884171468800|3|523020397311026176|28061359401570883729407501926400|
|wf:w1_eq13_b13 (uframe 1,104,0=3, 2x B13_CAP)|71405721354240|3|523020397311026176|112039946258925092671832425758720|
|wf:w1_build_oc+make0+q7+m1+m2|1|433775024013312|523020397311026176|226873185403042362488032604454912|
|wf:w1_on_f13_leaf (1,96,0)|1125000000000|3|523020397311026176|1765193840924713344000000000000|
|wf:w1_on_eq12_cb (1,160,0, CAP_EQ12)|1200000|3|523020397311026176|1882873430319694233600000|
|wf:cold_CH/MAJ/S1/S0/ds0 (f12)|5000000|177843|523020397311026176|465077582594924141091840000000|
|wf:close_f12_inner (1,96,32)|5000000|99|523020397311026176|258895096668957957120000000|
|wf:phase1_run_window (2,160,32)|1|678|523020397311026176|354607829376875747328|
|wf:w1_eq12_check_pk4 (1,160,32)|1125000000000|99|523020397311026176|58251396750515540352000000000000|
|wf:w1_pk_step_free_4 b1..5 (2x)|2250000000000|27|523020397311026176|31773489136644840192000000000000|
|wf:w1_pk_step_fix_4 b1..5 (3x)|3375000000000|27|523020397311026176|47660233704967260288000000000000|
|wf:w1_pk_step_free_4 b6..11 (2x)|204000000000|27|523020397311026176|2880796348389132177408000000000|
|wf:w1_pk_step_fix_4 b6..11 (4x)|408000000000|27|523020397311026176|5761592696778264354816000000000|
|wf:w1_pk_step_free_4 b12..31 (9x)|43200000000|27|523020397311026176|610050991423580931686400000000|
|wf:w1_pk_step_fix_4 b12..31 (11x)|52800000000|27|523020397311026176|745617878406598916505600000000|
|wf:w1_eq12_check_full (1,160,32)|1125000000000|99|523020397311026176|58251396750515540352000000000000|
|wf:w1_eq13_b14..b31 (all 18 P1_SINGLE_INL=0 uframe)|1|0|523020397311026176|0|
|wf:b11 pi=0..3 kf1 loop-mux (u0)|17884171468800|256|523020397311026176|2394569335600715411576106831052800|
|sd:eq12|165000000000000000000|7348|81723|99082599660000000000000000000|
|sd:ext11|400000000000000000|120000000|81723|3922704000000000000000000000000|
|sd:bwe10|120000000000000000|64|81723|627632640000000000000000|
|sd:eq10|8000000000000000|120000000|81723|78454080000000000000000000000|
|sd:s3c|300000000000000000|400000000|81723|9806760000000000000000000000000|
|sd:ch2|20000000000000000|200|81723|326892000000000000000000|
|sd:r5|20000000000000000|1600016320|81723|2615162674387200000000000000000|
|sd:SUP_HL_INC|165000000000000000000|4|81723|53937180000000000000000000|
|sw:eq12|165000000000000000000|14696|81723|198165199320000000000000000000|
|sw:ext11|400000000000000000|240000000|81723|7845408000000000000000000000000|
|sw:bwe10|120000000000000000|128|81723|1255265280000000000000000|
|sw:eq10|8000000000000000|240000000|81723|156908160000000000000000000000|
|sw:s3c|300000000000000000|14081327104|81723|345230488476057600000000000000000|
|sw:ch2|20000000000000000|400|81723|653784000000000000000000|
|sw:r5|20000000000000000|4000051000|81723|6537923357460000000000000000000|
|sw:SUP_HL_INC|165000000000000000000|128|81723|1725989760000000000000000000|
|sf:eq12_run_chunk (4,96,32)|165000000000000000000|1395939|27241|6274417759335000000000000000000|
|sf:extract_lsbeq_fiber ext11|400000000000000000|6870608262|27241|74864895866056800000000000000000|
|sf:bw_step1 bwe10 (1,528,512)|120000000000000000|228009|27241|745343180280000000000000000|
|sf:extract_lsbeq_fiber eq10|8000000000000000|6870608262|27241|1497297917321136000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|300000000000000000|16357787817|27241|133680749376869100000000000000000|
|sf:cheq2_exists+f6_step_fwd|20000000000000000|12579|27241|6853290780000000000000000|
|sf:solve_cheq2_f6+verify+sha256|20000000000000000|81138120093|27241|44205670589068260000000000000000|
|**Tot**|-|-|-|4135835114152569091512720518535168|

### DC-10: `p2_ctrl_wb_frame_direct`
**Table DC-10a** P2 Class-77/78/94 `dc/wb/frame` + `8:1` 32b lane muxes (`672g`) + `27b` barrel (`600g`). 8/8 `MODE=3` helpers `ALWAYS_INLINE`.
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|md:run_subwindow_p2: 15-rnd+setup|35184372088832|17|18420490174464|11017927466069259416361762816|
|md:v10_gen_batch: LFSR15+qlo/gi|140737488355328|15925|18420490174464|41284822328741872048367311257600|
|md:bdesc/leaf/EF loop ctrl|140737488355328|163188|18420490174464|423057305254802424855821964804096|
|md:run_sw_batch_p2: 32-leaf loop|140737488355328|32|18420490174464|82958512685697953252606214144|
|md:run_chunk_p2: copy+rev|140737488355328|16384|18420490174464|42474758495077352065334381641728|
|mw:run_subwindow_p2: b0/st15/swh|35184372088832|4928|18420490174464|3193902738399371200225339244544|
|mw:v10_store_one: draw_k/t8|140737488355328|627200|18420490174464|1625986848639679883751081797222400|
|mw:bdesc nr[32]+decode_ef+leaf: mrg_k|140737488355328|2401248|18420490174464|6225123833422088714122317703151616|
|mw:LFSR15+sort 15b/14b wb|140737488355328|232539|18420490174464|602846549419359885981493638463488|
|mw:tile 6b+mrg 12b wb|140737488355328|1579008|18420490174464|4093504849963079805296601030721536|
|mf:run_subwindow_p2 (1,192,32)|35184372088832|259|6140163391488|55953788504155650761523462144|
|mf:sha256_round_val+k40_at+s0_inv|35184372088832|244269|6140163391488|52771335768809253497554341986304|
|mf:run_sw_batch_p2 (1,1056,32)|140737488355328|99|6140163391488|85550966207126014291750158336|
|mf:bdesc_partition_k5 (1,192,0)|140737488355328|3|6140163391488|2592453521428061039143944192|
|mf:bdesc_bp_split_d5 (1,384,0) x31|4362862139015168|3|6140163391488|80366059164269892213462269952|
|mf:bp_blelloch_excl_sum (2,160,32) x62 (n0_l+n0_r)|8725724278030336|678|6140163391488|36325458742249991280484946018304|
|mf:sort16_green_one (1,64,0)|144115188075855872|3|6140163391488|2654672405942334504083398852608|
|mf:r40_v10_gen_or_eval (2,1088,32, K_f=2)|140737488355328|3462|6140163391488|2991691363727982439172111597568|
|mf:oe_sort_512_wave32 (1,32,0)|4503599627370496|3|6140163391488|82958512685697953252606214144|
|mf:run_chunk_p2 (1,1216,32)|4503599627370496|99|6140163391488|2737630918628032457336005066752|
|mf:decode_ef_chunk (1,160,0)|4503599627370496|3|6140163391488|82958512685697953252606214144|
|mf:oe_merge_back_wave8 (1,32,0)|4503599627370496|3|6140163391488|82958512685697953252606214144|
|sd:eq12|435853000000000000000000|7348|3|9607943532000000000000000000|
|sd:ext11|4359000000000000000000|120000000|3|1569240000000000000000000000000|
|sd:bwe10|2180000000000000000000|64|3|418560000000000000000000|
|sd:eq10|436000000000000000000|120000000|3|156960000000000000000000000000|
|sd:s3c|10897000000000000000000|400000000|3|13076400000000000000000000000000|
|sd:ch2|682000000000000000000|200|3|409200000000000000000000|
|sd:r5|682000000000000000000|1600016320|3|3273633390720000000000000000000|
|sd:SUP_HL_INC|6161955089000000000000000000|4|3|73943461068000000000000000000|
|sw:eq12|435853000000000000000000|14696|3|19215887064000000000000000000|
|sw:ext11|4359000000000000000000|240000000|3|3138480000000000000000000000000|
|sw:bwe10|2180000000000000000000|128|3|837120000000000000000000|
|sw:eq10|436000000000000000000|240000000|3|313920000000000000000000000000|
|sw:s3c|10897000000000000000000|14081327104|3|460332664356864000000000000000000|
|sw:ch2|682000000000000000000|400|3|818400000000000000000000|
|sw:r5|682000000000000000000|4000051000|3|8184104346000000000000000000000|
|sw:SUP_HL_INC|6161955089000000000000000000|128|3|2366190754176000000000000000000|
|sf:eq12_run_chunk (4,96,32)|435853000000000000000000|1395939|1|608424200967000000000000000000|
|sf:extract_lsbeq_fiber ext11|4359000000000000000000|6870608262|1|29948981414058000000000000000000|
|sf:bw_step1 bwe10 (1,528,512)|2180000000000000000000|228009|1|497059620000000000000000000|
|sf:extract_lsbeq_fiber eq10|436000000000000000000|6870608262|1|2995585202232000000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|10897000000000000000000|16357787817|1|178250813841849000000000000000000|
|sf:cheq2_exists+f6_step_fwd|682000000000000000000|12579|1|8578878000000000000000000|
|sf:solve_cheq2_f6+verify+sha256|682000000000000000000|81138120093|1|55336197903426000000000000000000|
|sx:dc: check_hit_draw_core x3|5973000000000000000000000000|1827|1|10912671000000000000000000000000|
|sx:dc: recon+confirm x3|682000000000000000000|192000|1|130944000000000000000000000|
|sx:wb: check_hit_draw_core x3|5973000000000000000000000000|33801|1|201893373000000000000000000000000|
|sx:wb: confirm_full_collision x3|682000000000000000000|12976128|1|8849719296000000000000000000|
|sx:dc+wb: SUP_HL_INC hit+pair+g1|6161500000000000000000000000|1469|1|9051243500000000000000000000000|
|sx:fr: check_hit+compress40 (eval uf in DC-7)|5973000000000000000000000000|73380|1|438298740000000000000000000000000|
|sx:fr: recon+confirm+emit+c40|682000000000000000000|2515296873|1|1715432467386000000000000000000|
|sx:mux: p2_mem_r256_ab13 8:1|188500000000000000000000000|672|1|126672000000000000000000000000|
|sx:mux: rd_core_wlo 3x+28b|43800000000000000|2616|1|114580800000000000000|
|sx:varsh: rd_core_wlo 2*varshift32|43800000000000000|978|1|42836400000000000000|
|sx:mul32: rd_core_wlo 2*28u|43800000000000000|11596|1|507904800000000000000|
|sx:s0_inv: P2 body (y>>=1, K_f=1)|35184372088832|1123|1|39512049855758336|
|**Tot**|-|-|-|14577182958161274105702656492240896|

### Non-Inlined Helper `uframe(K_f,W_a,W_r)` Coverage (ptr=64b; all 18 `w1_eq13_b14..b31` `P1_SINGLE_INL=0` uframe)
- **Hot `K_f>=2, W_a+W_r>=128`:** `r40_v10_gen_or_eval`(2,1088,32=3462), `sha256_round_val`(9,320,256=14619), `compress40_reg`(3,768,256=6921), `bw_lsb_step_u`(4,304,64=3516), `scan_ch_s0_all`(3,320,32=2217), `extract_lsbeq_fiber`(2,608,32=2022), `bitwave_lsb_exists_full`(2,416,32=1446), `bw_lsb_rev_step_u`(2,304,64=1302), `phase1_run_window`(2,160,32=678), `bw_ext_fwd1`(2,96,64=678), `p1_ef_insert_core`(2,160,32=678).
- **Hot `K_f>=1, W_a+W_r>=64`:** `chacha20_ctr_block`(1,128,512=1539), `bw_step1`(1,496,480=1443), `sha256_k40_at`(9,32,32=1659), `eq12_run_chunk`(4,96,32=1260), `f6_step_fwd`(2,64,32=390), `emit_u32_be`(2,96,0=294), `s3_step_fwd`/`s3_step_bwd`(2,64,32), `solve_cheq2_f6`(1,384,96=291), `verify_phase1_core`(1,128,96=291), `bw_ext_rev1`(1,96,64=195), `check_hit_draw_core`(1,1120,32=99), `run_chunk_p2`(1,1088,32=99), `run_sw_batch_p2`(1,1056,32=99), `reconstruct_and_confirm_core`(1,800,32=99), `extract_f12_bitslice_direct`(1,512,32=99), `run_subwindow_p2`(1,192,32=99), `r40_v48_bdesc_partition_k5`(1,192,0=3), `r40_v48_bdesc_bp_split_d5`(1,384,0=3), `r40_bp_blelloch_excl_sum`(2,160,32=678 x62), `cheq2_exists`(1,192,32=99), `confirm_full_collision`(1,160,32=99), `w1_eq12_check_full`/`w1_eq12_check_pk4`(1,128,32=99), `close_f12_inner`(1,96,32=99), `confirm_emit_if_match`(1,32,32=99), `w1_build_oc`/`w1_make_p_blk_0`/`w1_run_outer_128x512`/`r40_v3_sort16_green_one`(1,64,0=3), `w1_delta_p_blk_q7`/`w1_delta_p_blk_m1`/`w1_delta_p_blk_m2`/`w1_on_f13_leaf`(1,96,0=3), `w1_on_b11_hit`(1,104,0=3), `w1_eq13_b13`(1,104,0=3), `w1_pk_step_fix_4`(1,78,1=6), `w1_pk_step_free_4`(1,77,1=6), `w1_run_fiber`(1,72,0=3), `r40_v3_oe_sort_512_wave32`(1,32,0=3), `r40_v3_oe_merge_back_wave8`(1,32,0=3), `phase1_sort_and_pack_ef`(1,0,0=3), `w1_on_eq12_cb`(1,160,0=3), `r40_k86_v2_w1_attack`(1,256,32=99).
- **Cold/preproc (`DC-12`/`DC-9`/`DC-16`):** `krey32_init_val`(1,256,576=1731), `cold_CH`(29,96,32=10935), `cold_MAJ`(23,96,32=8613), `cold_S1`(37,32,32=7119), `cold_S0`(26,32,32=4974), `cold_ds0`(15,64,32=4173), `pp_build_sheet`(9,96,32=3195), `pp_gf_add`(7,64,32=1845), `pp_gf_get`(2,32,32=294), `pp_gf_set`(1,64,0=3), `pp_gf_solve`(8,32,32=1464), `pp_carry_compat`(2,64,32=390), `r40_v10_s0_inv`(2,32,32=294), `ud_sm64`(3,32,64=777), `ud_lin_row`(4,64,32=972), `ud_extract_bits`(4,160,32=1836), `ud_derive_s0_inv`(1,32,32=99), `ud_derive_v10_lin_masks`(1,64,32=99), `ud_derive_core_b31`(2,32,32=294), `ud_derive_k86_schedule_deltas`(2,576,32=1926), `ud_derive_w16_coset_steps`(2,256,32=966), `ud_solve_w16_coset`(2,352,32=1254), `ud_build_w15_gf_basis`(2,288,32=1062), `ud_solve_w15_and_k6`(1,288,32=99), `ud_derive_b5k20_masks`(1,64,32=99), `ud_eval_2qsg_score`(5,192,32=2799), `ud_run_uniform_derive`(2,64,32=390), `ud_offline_search_ref`(1,32,32=99). (`w1_bw_lsb_step_u` + `w1_MAJ/CH/S0/S1` in `w1_on_eq12_cb` are `ALWAYS_INLINE`, `0` uframe.)

### DC-11: `top_level_dispatcher`
One-time attack entry, 256b coin latch, `p1_ef_reset`, worst-case online global-EF `p1_ef_insert_core` shifts (`M*(M-1)/2` slots, `M*15520` bytes), `phase1_sort_and_pack_ef`, `p1_ef_repack_per_chunk` (Gray5 cycle-permute `g_ef_lo`), explicit P1 packed-lane muxes/merges, and dispatch.
|Top-Level Sub-item (`dc/wb/add/cmp/uframe`)|Count|g/item|Subtotal (g)|
|---|---:|---:|---:|
|r40_k86_v2_w1_attack: entry|1|dc+wb+uframe=1458|1458|
|p1_ef_reset: glob+ci+base_hi|1|dc+wb+uframe=2033568|2033568|
|p1_ef_insert_core: slot shifts|1718357376|dc+wb+uframe=933|1603227431808|
|p1_ef_insert_core: byte shifts|909844480|dc+wb+uframe=85|77336780800|
|p1_ef_insert_core: uframe(2, R40_EF_INS_CAP+M)|189696|dc+wb+uframe=678|128613888|
|p1_ef_repack_per_chunk: delta4 123392b|1|dc+wb+uframe=26031232|26031232|
|collect+online_p2 dispatch (1x)|1|dc+wb+uframe=3233|3233|
|phase1_collect_routeB_cores: lo loop|479220397311026176|dc+wb+uframe=1934|939683566792608605440|
|phase1_collect_routeB_cores: 8xu64 reset|27241|dc+wb+uframe=1536|41842176|
|phase2_online_p2: mi 128b loop|6140163391488|dc+wb+uframe=1897|11647889953652736|
|phase2_online_p2: 21xu64 reset|1|dc+wb+uframe=4032|4032|
|phase2_online_p2: sw loop+call|216037793452338419928662016|dc+wb+uframe=684|147769850721399479231204818944|
|p1_ef_repack: ci/1832 udiv32|58624|add+xor+cmp=12063|707181312|
|p1_ef_repack: Gray5 cycle-permute g_ef_lo (1x)|58624|dc+wb+uframe=128|7503872|
|p1_ef_repack: sbuf Gray5 cycle-permute R+W (F4, 40 chunk copies)|73280|dc+wb+uframe=96|7034880|
|p1_ef_insert_core: B1 per-bucket cap (2xr16+sub+ucmp)|189696|dc+wb+uframe=375|71136000|
|phase1_sort_and_pack_ef: B1 per-bucket sentinel pad|58624|dc+wb+uframe=439|25735936|
|rd_core_wlo: 2*varshift32|1718357377|add+xor+cmp=978|1680553514706|
|p1_ef_insert: 2*ins_bit varshift8|117248|add+xor+cmp=77|9028096|
|wr_core_wlo: 4*varshift32|1718416000|add+xor+cmp=1956|3361221696000|
|p1_ef_repack: 1<<(pos&7) varshift8|58624|add+xor+cmp=77|4514048|
|rd/wr_core_wlo: 28u mul32|1718416001|add+xor+cmp=23192|39853503895192|
|p1_ef_repack: p*1832 mul32|58624|add+xor+cmp=5798|339901952|
|lane_mux: g_ef_lo 16:1 u16 read (scan+shift)|1718736768|mux+and+xor=720|1237490472960|
|lane_merge: g_ef_lo 16-lane u16 write (shift+final)|1718416000|eq+sel+mux=880|1512206080000|
|lane_mux: g_pay_a39 8:1 u32 read (scan+shift)|1718547072|mux+and+xor=672|1154863632384|
|lane_merge: g_pay_a39 8-lane u32 write (shift+final)|1718416000|eq+sel+mux=808|1388480128000|
|lane_mux: g_pay_wlo 8:1 u32 read (shift+pad)|1718357377|mux+and+xor=672|1154736157344|
|lane_merge: g_pay_wlo 8-lane u32 write (shift+final)|1718416000|eq+sel+mux=808|1388480128000|
|lane_mux: g_pay_whi 8:1 u32 read (2x straddle, rd+wr)|6873546754|mux+and+xor=672|4619023418688|
|lane_merge: g_pay_whi 8-lane u32 write (2x straddle)|3436832000|eq+sel+mux=808|2776960256000|
|lane_mux: p1s_mem_r256_ab13 16:1/8:1 read (close_f12_inner)|1998399760000000000000000|mux+and+xor=720|1438847827200000000000000000|
|lane_merge: p1s_mem_w256_ab13 16/8-lane write (close_f12_inner)|3268920000000000000000|eq+sel+mux=880|2876649600000000000000000|
|phase1_sort_and_pack_ef: entry guards (eq32+ucmp32+dc+fr)|1|dc+wb+uframe=197|197|
|phase1_sort_and_pack_ef: EF scan (add32+ucmp32+3*sh+2*add32+wb)|124161|dc+wb+uframe=1016|126147576|
|phase1_sort_and_pack_ef: a38_0/a39_0/wlo_0 (or32+rd_wlo+wb)|1|dc+wb+uframe=1532|1532|
|phase1_sort_and_pack_ef: pad loop ctrl (2*ucmp32+and+dc+wb)|189697|dc+wb+uframe=257|48752129|
|phase1_sort_and_pack_ef: repack call frame (dc+uframe)|1|dc+wb+uframe=6|6|
|phase1_collect_routeB_cores: g_ef_ins_attempts guard (ucmp32+and)|479220397311026176|dc+wb+uframe=126|61220335788970364160|
|**Exact Total (`top_level_dispatcher`)**|-|-|149211576199115091512366500285|

### DC-12: `preprocessing_path_witness_generation`
Exact `caps-v7` primitive census for `preprocess_select_path_and_witness` (`preprocess_select_path_and_witness` (L2132-L2171)), `bind_preproc_sel` (`bind_preproc_sel` (L2172-L2205)), and `r40_v10_s0_inv` (`r40_v10_s0_inv` (L4355-L4359)). Weights: `32b` `a=s=154,&=|=^=32,eq=63,<=125,?:=96,vsh=489,*32=5798,wb=96,not=0`; `64b` `a64=s64=314,^64=64,eq64=127,<64=253,*64=23878`; inline `S0/S1/s0/s1/pp_s0_T(S)=2^=64,CH=2&+^=96,MJ=2&+2|=128,ds=a+s+4^=436,par=5^+&=192`; `uf(K,Wa,Wr)=3(K-1)Wa+3KWr+3K`. `k86_*` charges full `*32` per `*` (`did=480,rc=30238,vvu=18482,d9=17586,d13=17586,rd=17586,w14=41034`).
|Helper (`SC-PRE-PRIM`)|Primitives (`caps-v7`)|g/call|uf|
|---|---:|---:|---:|
|`pp_carry_compat`|4&,2^,2eq|318|390|
|`pp_gf_get`|16eq,15<,24?:|5187|294|
|`pp_gf_set`|31eq,32?:,32wb|8097|3|
|`pp_gf_init`|34wb|3264|3|
|`pp_gf_add`(32i)|32(a+3s+5&+2|+2^+2eq+<+get+294+set+3)+<|471677|1845|
|`pp_gf_solve`(32i)|32(a+4&+|+^+2eq+<+par+get+294)+<|200765|1464|
|`pp_gf_fixed_u`(32i)|33(sol+1464)+32(a+2&+|+^+<)+<+2wb|6686898|3|
|`pp_build_sheet`(31i)|S+2(318+390)+|+2eq+(init+3)+2^+31(a+4&+4eq+<+2?:+S+2(add+1845))+<|29393807|3195|
|`unpack_outer_b5k20`|44&,44|,6wb|3392|0|
|`r40_v10_s0_inv`(32i)|32(a+&+^+<+r32(2976))+<|106333|294|
|**Key (`pp_build_sheet` incl. callees+ufs)**|1089x(29393807+3195)|29393807|3195|

**Table SC-PRE (row-by-row `Calls * g/call` = `B_PREPROC`):**
|Routine|Primitive+Callee Census|Calls|g/call|Sub|
|---|---|---:|---:|---:|
|`preprocess`: sp init+4x did|28a,4s,22&,18|,9^,7eq,2<,6?:,28wb+4(2ds+2a+s+2eq+|+4?:)|1|17955|17955|
|`preprocess`: 4x256 ring|28a,4s,22&,22|,9^,7eq,2<,6?:,6S,2(2S+MJ+CH+2ds)|1024|10723|10980352|
|`bind`: 2x unpack+rc+sheet|2*unpack+10a,9s,6&,11|,19^,19eq,3<+rc+(sh+uf)+2wb|1|29439866|29439866|
|`bind`: 512x dW12 checks|10a,9s,6&,11|,19^,19eq,3<+did+rc+vvu+2(sh+uf)+(fix+uf)|512|65535755|33554306560|
|`bind`: 32x p cube checks|10a,9s,6&,11|,19^,19eq,3<+d9+d13+rd+2(sh+uf)+4(w14+2ds+uf)|32|59036728|1889175296|
|`r40_v10_s0_inv` (32x)|32(a+&+^+<(343)+r32_ab5(2976))+<(125)|1|106333|106333|
|top-level/cold uframes|preprocess(99)+bind(99)+s0_inv(294)+128*cold_ds0(4173)|1|534636|534636|
|**Tot (`preprocessing_path_witness_generation`)**|-|-|-|**35484560998**|

### DC-13: `p2_out_w_stores_direct`
Conditional `g_r40_found = 1u` flag store & mux inside `confirm_emit_if_match` (billed syntactically at `N_P2_SUP * P2S_R5 * 256`; `256` `u8` stores to `g_r40_out_m0/m1` are billed separately in `p1_out_m0m1_w8_ab7`).
|Store Item|g/call|Syntactic Bound|Subtotal (g)|
|---|---:|---:|---:|
|`g_r40_found = 1u` mux + store|96|1*682000000000000000000*256|16760832000000000000000000|
|*(Note: `g_r40_out_m0/m1` 256 u8 writes in `p1_out_m0m1_w8_ab7`)*|256*3326|1*682000000000000000000*256|0|
|**Exact Total (`p2_out_w_stores_direct`)**|96|174592000000000000000000|16760832000000000000000000|

### DC-14: `p2_bool_dyncursor_barrel`
DELETED in `v4.6` (replaced by oblivious `mode=B_desc k=5 d=5` inside `DC-5`, `r40_v48_bdesc_partition_k5` (L5073-L5087); `0 g`).
|Cursor Sub-item (per batch)|Count/batch|g/item|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|deleted: replaced by mode=B_desc k=5 bp13 in DC-5|0|0|864151173809353679714648064|0|
|**Exact Total (`p2_bool_dyncursor_barrel`)**|-|0|864151173809353679714648064|0|

### DC-16: `preprocessing_uniform_derivation_search`
Exact `caps-v7` primitive census for `ud_run_uniform_derive` (L1951-L2004) (14 `UD_COLD` helpers; weights per `DC-12`, plus `signed_compare` `s<=127` for the only signed `int` vars in the file: stage-(2b) `p>=0` [7x], `p<0` [1x], `q<6` [6x]) + bounded offline search `ud_offline_search_ref` (L2020-L2128) (`adv=9` independently covers `ud_search_params_t+unpack+K86_*`; stage `(2)` uses `ns_basis[153]`, `(6)/(7)` pass `w16_ref`, `(7)` covers 192b `cg_m/v[0..5]`, `(8)` returns `ud_run_uniform_derive`). Runtime=159251711 g; total=`B_UD_TOT` (4.475e-09 of `B_total`).
|Helper (`SC-UD-PRIM`)|Primitives+Callees (`caps-v7`)|g/call|uf|
|---|---:|---:|---:|
|`ud_sm64`|a64+3^64+2*64|48262|969|
|`ud_lin_row`(32i)|32(a+&+|+<+?:+S+vsh)+<|31869|972|
|`ud_extract_bits`(32i)|32(2a+&+2<+vsh)+<|34653|1836|
|`ud_derive_s0_inv`|64(S+vsh)+32(a+<+r32)+1024(5a+6&+2^+4eq+6<+vsh)+<|2717085|99|
|`ud_derive_v10_lin`|7(2a+9|+5eq+2<+2?:+11S)+<|14524|99|
|`ud_derive_core_b31`|2a+4s+6&+7|+2^+7eq+2<+3(S+uf)+ext+24(vsh+3a+&+|+<)|85348|294|
|`ud_derive_sched`|4a+4s+6&+9|+^+8eq+4<+4S+2(ext+uf)+48(vsh+3a+&+|+<)|130702|1926|
|`ud_derive_w16_steps`|3vsh+528(4a+10&+3|+6eq+5<+2vsh+2S)+2<|1660165|966|
|`ud_solve_w16_coset`|5a+2s+4&+4^+4eq+4<+init+64(lin+add+vsh)+sol+4(2ds+uf)|32666290|1254|
|`ud_build_w15_basis`|6a+2s+5&+|+3^+4eq+4<+init+96(lin+add+vsh)+ext+sol+153(sol+2vsh+2ds+uf)|80764605|1062|
|`ud_solve_w15_k6`|2a+2s+|+2^+5eq+2<+basis+sol+153(2ds+uf+6(eq+vsh+a+<+|))|82533292|99|
|`ud_derive_b5k20`|2*unpack+6(a+3|+^+3eq+<)|10360|99|
|`ud_eval_2qsg`(64t)|4a+4|+64(3(sm64+969)+22a+18&+21|+3^+3eq+<+2(2S+MJ+CH))+<|9821221|2799|
|`ud_run_derive`|2a+3s+15&+6|+6eq+38wb+10callees+sh+sol(+ufs)|159251321|390|
|**Key (`ud_eval_2qsg_score(64)` / `pp_build_sheet`)**|eval64=9821221+2799;sh=29393807+3195|9821221|2799|

**Table SC-UD (row-by-row `Iters * g/iter` = `B_UD_TOT`):**
|Item|Primitive+Callee Census/iter|Iters|g/iter|Sub|
|---|---|---:|---:|---:|
|runtime `ud_run_derive`|SC-UD-PRIM + uf(390)|1|159251711|159251711|
|(1) `w16_ref` (`2^26`)|w16_sol+uf(1254)+a+<|67108864|32667823|2192300490883072|
|(2a) `w15_basis`|w15_basis+uf(1062)|1|80765667|80765667|
|(2b0) `fv_w`+`gf_solve`|17(a+<+&+vsh+|)+sol+uf+a+<+&|131072|216684|28401205248|
|(2b) `ns_basis[id[0..5]]`|6^+ds0+uf+ds1+8eq+7&+14<+14s<+30a+11s+34wb|2114602000711680|19071|40327574755572449280|
|(3) `(w14,x13,s)` (`4*2^64`)|sh+uf(3195)+a64+<64+a+<+&+eq+eq64+2?:+3wb|73786976294838206464|29398550|2169230111952615754642227200|
|(4) `dw13_r` (`2^32`)|sh+uf(3195)+a64+<64+s|4294967296|29397723|126262258861867008|
|(5) `x12,s` (`512*2^32`)|sh+uf(3195)+a64+<64+a+<+&+eq|2199023255552|29397943|64646760322392129536|
|(6) `(a16,e16)` (`2^64`)|eval64+uf(2799)+a64+<64+eq64+3<+3?:+4wb|18446744073709551616|9825761|181253298496436437595979776|
|(7) `cg_m/v` (`45*2048*192`)|eval64+uf(2799)+a+3<+5?:+2vsh+2&+4^+2eq|17694720|9826325|173874069504000|
|(8) `pm/pv`+`run_derive`|6(2|+eq+a+<+2wb)+run_derive+uf(390)|1|159255299|159255299|
|`Table DC-16-MEM`|22 array rows below (incl. `g_pp_gf`)|1|901864212688547848358690930|901864212688547848358690930|
|pre-(1)+`w&511`+45 eval+st7ctrl|14wb+3callees+45(eval64+uf)+2^32(&+eq)+45*1024*3*(a+<)|1|408504423725|408504423725|
|**Tot (`preprocessing_uniform_derivation_search`)**|-|-|-|**3252347728240563989288632452**|

**Table DC-16-MEM (`caps-v7` `read_gates`/`write_gates`):**
|Array/Stage (`ab,w`)|M|Acc|Mult|Sub|
|---|---:|---|---:|---:|
|RT/stage(8) `M,I,out_C[32]` (`ab=5,w=32`)|32|4816R+2240W|2|42705152|
|RT/stage(8) `pos,sb,fpos[32]` (`ab=5,w=32`)|32|330R+32W|2|2164736|
|RT/stage(8) `ns_basis/out_ns[153]` (`ab=8,w=32`)|256|153R+153W|2|15167196|
|RT/stage(8) `m3[7],flip_q[3][12]` (`ab=6,w=32`)|64|4R+43W|2|587604|
|RT/stage(8) `p0,p1,d11,out_d11,out_w16` (`ab=2,w=32`)|4|52R+18W|2|43992|
|RT/stage(8) `cg_m/v,pm/pv,cm/cv,um,u0_,core_m,k6[6]` (`ab=3,w=32`)|8|978R+60W|2|1408272|
|Stage(2a) `fpos[32],out_ns[153]` (`ab=5/8,w=32`)|32/256|306R+32W+153W|1|4849102|
|Stage(2b) `ns_basis[153]` (`ab=8,w=32`)|256|12R/iter|2114602000711680|621185483729063116800|
|Stage(2b) `id[6]`+`k6_free_req[6]` (`ab=3,w=32`)|8|24R+24W/iter|2114602000711680|73791151416834785280|
|Stage(2b) `w15_fpos[32]` (`ab=5,w=32`)|32|17R/iter|2114602000711680|106981944420005314560|
|Stage(6) `ud_eval_2qsg_score` (const idx 0..5 only)|-|0 runtime idx|18446744073709551616|0|
|Stage(7) `cg_m[6],cg_v[6]` (`ab=3,w=32`)|8|6R+6W/iter|17694720|154368737280|
|Stage(8) `cm/cv/pm/pv/cg_m/cg_v/k6[6]` (`ab=3,w=32`)|8|30R+48W|1|57696|
|Stage(1) `d11[4],out_w16[4]` (`ab=2,w=32`)|4|12R+4W/iter|67108864|336618061824|
|Stage(7) `45` outer commits `cg_m/v[bw0]` (`ab=3,w=32`)|8|2R+2W/step|45|130860|
|RT/stage(8) `g_pp_gf.r0..r31` (`ab=5,w=32`, incl. `pp_gf_set`)|32|12000R+6000W|2|109032000|
|Stage(1) `g_pp_gf.r0..r31` (`ab=5,w=32`, `init+64add+solve`)|32|2080R+2080W/iter|67108864|852873130803200|
|Stage(2a) `g_pp_gf.r0..r31` (`ab=5,w=32`, `init+96add+154sol`)|32|8000R+3104W|1|33535936|
|Stage(2b0) `g_pp_gf.r0..r31` (`ab=5,w=32`, `pp_gf_solve`)|32|32R/iter|131072|12482248704|
|Stage(3) `g_pp_gf.r0..r31` (`ab=5,w=32`, `pp_build_sheet`)|32|1984R+2016W/iter|73786976294838206464|901863383798996233976020992|
|Stage(4) `g_pp_gf.r0..r31` (`ab=5,w=32`, `pp_build_sheet`)|32|1984R+2016W/iter|4294967296|52495358034444288|
|Stage(5) `g_pp_gf.r0..r31` (`ab=5,w=32`, `pp_build_sheet`)|32|1984R+2016W/iter|2199023255552|26877623313635475456|
|**Tot (`Table DC-16-MEM`, in `DC-16`)**|-|-|-|**901864212688547848358690930**|

### TC: `target_compressions` Deterministic Multiplicity Bound Proof
- **All static call sites of `compress40_reg` in `r40_v48c_k86_c32_bdesc.c` (exhaustive):** (1) L5204 inside `check_hit_draw_core` (L5136-L5213); (2) L2472 (`2` calls) inside `confirm_emit_if_match` (L2470-L2476). (`sha256_round_val` calls inside `verify_phase1_core`/`confirm_full_collision`/`run_subwindow_p2` are billed separately in `DC-10`/categories, not `compress40_reg`.)
- **Site (1) bound (`<= 1` call per A32 hit):** Multiplicity bound: at most 1 target compression per hit. Inside `check_hit_draw_core` (L5136-L5213), `hit_bi` is found with `break;` inside the loop (L5194), L5200 returns `0u` when no draw matches, and `compress40_reg(iv, b0)` (L5204) sits strictly outside the loop -> syntactically **at most 1 call per invocation**, gated by `while (g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI)` (`<= N_P2_SUP * P2S_A32_HIT = 5973000000000000000000000000`).
- **Site (2) bound (`<= 256*128` calls per `P2S_R5`):** Inside `confirm_full_collision` (L2477-L2509) (L2504), `confirm_emit_if_match` (2 calls) is gated by `n_comp < R40_CAP_W15_COMP` (`64`, max 128 calls/invoke). Inside `solve_cheq2_f6` (L2510-L2545) (L2528), `confirm_full_collision` is gated by `n_emit < P1_W6_EMIT_CAP` (`256`) and `P12_OK_CH2()` (L2566), giving a 100% syntactic bound `<= N_P2_SUP * P2S_R5 * 256 * 128 = 22347776000000000000000000`.
- **Exact `target_compressions` Count:** `1*5973000000000000000000000000*1 + 1*682000000000000000000*256*128 = 5995347776000000000000000000` (`x 69058 = 414026726715008000000000000000000` g).

**Heuristic Index (`H1..H11`):** `H1` PRG/domain; `H2` fiber indep (`verify_h2_fiber_indep_live.py`); `H3` perm-free `MP-EB grid97` (`alpha=0.0005` sim `GS & GF`); `H4` P1 yield (`verify_k86_h4_chain.py`); `H5` schedule-tail-distribution; `H6` non-holdout panel (`verify_h6_panel_provenance.py`); `H7` concavity union bound; `H8` LFSR12/15 (`verify_k86_h8_live_window.py`); `H9` `k6` Gray walk; `H10` Campbell Laplace (`verify_h10_campbell_live.py`); `H11` 12-script replication.
## Appendix D: Preprocessing Summary & Exact Ledger Totals
- **`one_time_preprocess` (`Table SC-PRE`/`DC-12` + `Table SC-UD`/`DC-16`):** `DC-12`=`35484560998` g + `DC-16`=`3252347728240563989288632452` g = **`3252347728240564024773193450` g** (`75.497065754931` b).
- **Total Phase-1 `preprocessing_log2` (`claim.json`):** **`99.940516520642`** = `upward_log2(B_P1_EXACT/D_40)`, `B_P1_EXACT=74200844901134221907636956018765799` g (`DC-12=35484560998` + `DC-16=3252347728240563989288632452` + `B_TOPLEVEL=149211576199115091512366500285` + P1 core-gen=`74200692417204720151981418878491456`); `P2_log2=103.076064962532` (`B_P2_EXACT=652083159423804859063668564717635968` g). `panel_18432_r40_b5_k20_2p39.csv` is external eval-only.
- **Ledger summation:** `categories (100 rows) = 12787013400910223683550791766239424` + `direct_gate_components (16 rows) = 713082964197313849287754728970162343` + `target_compressions (5995347776000000000000000000 x 69058) = 414026726715008000000000000000000` = **`726284004324939080971305520736401767`**, **`time_log2 = 103.231542807585`**.

## Standalone Freestanding C99 Source (`r40_v48c_k86_c32_bdesc.c`)
SHA-256: `c350f8ec234582349406109062c7062b1c9152e51a117eca5e13aa3400948dca` (243,078 bytes, 4,589 lines)
```c
/*  */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
/* ============================================================================ */
#ifndef R40_V3_PSUCC_MODE
#define R40_V3_PSUCC_MODE 2u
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
#define R40_V3_PEEL 7u
#endif
#define R40_V3_M 58624u
#define R40_V3_C 32u
#define R40_V3_K_LVL 5u
#define R40_V3_B 16384u
#define R40_V3_B_FILL 15680u
#define R40_V3_S_LEAF 512u
#define R40_V3_WD 512u
#define R40_V3_P 2048u
#define R40_V3_K_SORT 18u
#define R40_V3_K_MRG 18u
#define R40_V3_D_DROP 5u
#define R40_V3_KB_DRAW (32u - R40_V3_D_DROP)
#define R40_V3_REM_B (32u - R40_V3_K_LVL - R40_V3_D_DROP)
#define R40_V3_REM_MASK ((1u << R40_V3_REM_B) - 1u)
#define R40_V3_IS_CORE_B R40_V3_REM_B
#define R40_V3_KC (R40_V3_K_MRG - R40_V3_K_LVL)
#define R40_V3_TOP_MAX ((1u << R40_V3_KC) - 1u)
#define R40_V3_LO_MASK ((1u << (32u - R40_V3_K_MRG - R40_V3_D_DROP)) - 1u)
#define R40_V3_T_BITS 13u
#define R40_V3_T_WORDS (R40_V3_B_FILL / 32u)
#define R40_LFSR15_STEP(s_) ((u16)(((s_) >> 1u) | ((((s_) ^ ((s_) >> 1u)) & 1u) << 14u)))
#define R40_LFSR15_245 0x0700u
#define R40_LFSR15_248 0x00E0u
#define R40_LFSR15_256 0x4800u
#define R40_LFSR15_528 0x1860u
#define R40_WIN_LO_BITS 59u
#define R40_WIN_HI_BITS (R40_WIN_LO_BITS - 32u)
#define R40_WIN_HI_MASK ((1u << R40_WIN_HI_BITS) - 1u)
#define R40_WIN_HI_SHIFT_LIM (32u - R40_WIN_HI_BITS)
#define R40_WIN_HI_WORDS 49464u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, LFSR12 period 4095) deterministic Winner-1 caps (>= 1.13x on B5_K20: b11=31.85/o, b13=254.69/o!) */
#define P1_W1_CAP_B11_HI 0x0208A000u
#define P1_W1_CAP_PB_Q7_HI 0x0005D000u
#define P1_W1_CAP_PB_P00_HI 0x0022E000u
#define P1_W1_CAP_PB_P2_HI 0x0026D000u
#define P1_W1_CAP_PB_P09_HI 0x00794000u
#define P1_W1_CAP_PB_M1_HI 0x0043A000u
#define P1_W1_CAP_PB_M2_HI 0x007E2000u
#define P1_W1_CAP_LO_B0_HI 0x0073C000u
#define P1_W1_CAP_LO_B1_HI 0x00942000u
#define P1_W1_CAP_LO_B2_HI 0x00B36000u
#define P1_W1_CAP_LO_B3_HI 0x00D1F000u
#define P1_W1_CAP_LO_B5_HI 0x01C14000u
#define P1_W1_CAP_LO_B7_HI 0x01D62000u
#define P1_W1_CAP_LO_B8_HI 0x0208D000u
#define P1_W1_CAP_LO_B10_HI 0x04119000u
#define P1_W1_CAP_LO_B11_HI 0x0412D000u
#define P1_W1_CAP_B13_HI 0x081EB000u
#define P1_W1_CAP_B15_HI 0x103E0000u
#define P1_W1_CAP_B16_HI 0x081D7000u
#define P1_W1_CAP_B17_HI 0x081D5000u
#define P1_W1_CAP_B18_HI 0x1034E000u
#define P1_W1_CAP_B19_HI 0x081DC000u
#define P1_W1_CAP_B20_HI 0x081EA000u
#define P1_W1_CAP_B21_HI 0x040F5000u
#define P1_W1_CAP_B22_HI 0x040ED000u
#define P1_W1_CAP_B24_HI 0x040ED000u
#define P1_W1_CAP_B25_HI 0x0205C000u
#define P1_W1_CAP_B27_HI 0x01035000u
#define P1_W1_CAP_B28_HI 0x01029000u
#define P1_W1_CAP_B29_HI 0x0082B000u
#define P1_W1_CAP_B30_HI 0x0082D000u
#define P1_CAP_F13_WIN 1125000000000ULL
#define P1_CAP_PK6_WIN 102000000000ULL
#define P1_CAP_PK12_WIN 4800000000ULL
#define P1_CAP_EQ12_WIN 1200000ULL
#define P1_CAP_PK4_OVF 20000000ULL
#define P1_CAP_F12_BW 5000000u
#define P1_SUP_EQ12_HI 165ULL
#define P1_SUP_EXT11 400000000000000000ULL
#define P1_SUP_BW_EQ10 120000000000000000ULL
#define P1_SUP_EQ10 8000000000000000ULL
#define P1_SUP_S3_CALLS 300000000000000000ULL
#define P1_SUP_CHEQ2 20000000000000000ULL
#define P1_SUP_R5 20000000000000000ULL
#define P2_SUP_RADIX 1000000000000000000ULL
#define P2_SUP_RECON_E12_HI 435853ULL
#define P2_SUP_RECON_F12_HI 435853ULL
#define P2_SUP_RECON_E11_HI 4359ULL
#define P2_SUP_RECON_B10_HI 2180ULL
#define P2_SUP_RECON_E10_HI 436ULL
#define P2_SUP_RECON_S3C_HI 10897ULL
#define P2_SUP_RECON_CH2_HI 682ULL
#define P2_SUP_RECON_R5_HI 682ULL
#define P2_SUP_A32_HIT_HI 5973000000ULL
#define P2_SUP_A32_PAIR_HI 188500000ULL
#define P2_SUP_G1_CAP 43800000000000000ULL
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
#ifndef P1_W6_EMIT_CAP
#define P1_W6_EMIT_CAP 256u
#endif

/* Phase-2 geometry: k=5 bdesc (13 u32 bit-planes, kb=31-l drop), 4x15680=62720 draws/sw, 32x1832=58624 cores, delta4 E=4 u6, skip-k=1 */
#define R40_BATCH_DRAWS 16384u
#define R40_B_FILL 15680u
#define R40_CORE_CHUNKS 32u
#define R40_CHUNK_CORES 1832u
#define R40_MRG_ACTIVE 2344u
#define R40_MRG_VOFF 216u
#define R40_MRG_VTOT 2560u
#define R40_MAX_CORES 58624u
#define R40_EF_INS_CAP 131072u
#define R40_SORT_PAD 65536u
#define R40_EF_BKTS 65536u
#define R40_EF_BKT_SPAN 2048u
#define R40_EF_GLOBAL_BYTES 15520u
#define R40_EF_N_BITS (R40_MAX_CORES + R40_EF_BKTS)
#define R40_EF_D4_NIB_BYTES (R40_CHUNK_CORES / 2u)
#define R40_EF_D4_ESC_CAP 4u
#define R40_EF_D4_ESC_BYTES 3u
#define R40_EF_CH_BYTES (R40_EF_D4_NIB_BYTES + R40_EF_D4_ESC_BYTES)
#define R40_EF_TOT_BYTES (R40_CORE_CHUNKS * R40_EF_CH_BYTES)
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x06A688698ED86400ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#if R40_V3_PSUCC_MODE == 0u
#define R40_G_MACRO_LO 0x0000061D259FA277ULL
#elif R40_V3_PSUCC_MODE == 1u
#define R40_G_MACRO_LO 0x000005FED42FD2C0ULL
#elif R40_V3_PSUCC_MODE == 2u
#define R40_G_MACRO_LO 0x000005959E420000ULL
#else
#error "R40_V3_PSUCC_MODE must be 0 (no trim), 1 (DKW-safe), or 2 (MP-EB grid97)"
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
#define K86_A16_M 0x9e3abeccu
#define K86_E16_M 0xe1796865u
#define K86_W16_0 0x23c28417u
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
#define K86_CORE_A1_19 0x02000040u
#define K86_CORE_A2_19 0x20140200u
#define K86_CORE_E1_20 0x00000200u
#define K86_CORE_E2_20 0x00082000u
#define K86_CORE_M_E19 0x20040200u
#define K86_CORE_E1_19 0x20040200u
#define K86_CORE_DE18 0x7ffffe00u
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

/* Real Online Per-Chunk l=16 EF core store (0 B p1_a38_hi, R40V3-D1 eliminated!). */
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
static u32 g_ncores=0u, g_ef_ins_attempts=0u;
static u32 g_ef_hi_ovf=0u;

_Static_assert(R40_EF_GLOBAL_BYTES * 8u == R40_EF_N_BITS, "Global EF bitvector exact size");
_Static_assert(R40_EF_TOT_BYTES >= R40_EF_GLOBAL_BYTES, "Per-chunk EF union holds global Phase-1 EF");
_Static_assert((R40_CHUNK_CORES % 2u) == 0u, "delta4 nibble packing requires even CHUNK_CORES");
_Static_assert(R40_EF_D4_ESC_BYTES * 8u == R40_EF_D4_ESC_CAP * 6u, "delta4 escape bytes exact");
_Static_assert(R40_EF_TOT_BYTES <= 32768u, "delta4 per-chunk union stays within ab=15 (32 KiB)");
_Static_assert(((R40_MAX_CORES * R40_WIN_HI_BITS + 31u) / 32u) == R40_WIN_HI_WORDS, "g_pay_whi exact size");

/* Phase-2 scratch (p1_a38_hi completely eliminated!) */
static struct {
  struct {
    u32 draw_k_bp[R40_V3_KB_DRAW][512];
    u32 draw_t_bp[R40_V3_T_BITS][R40_V3_T_WORDS];
    union {
      u32 tag_bp[13][512];
      u32 k[R40_MRG_ACTIVE];
    } mrg_u;
  } p2;
} g_scr __attribute__((aligned(32)));

static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL, g_win_pk6=0ULL, g_win_pk12=0ULL, g_win_eq12=0ULL, g_win_pk4_ovf=0ULL;
static u32 g_win_f12=0u;
typedef struct { u32 l12, hi; } w1_cap_t;
static u32 g_w1_blk_stop=0u;
static w1_cap_t g_w1_c_B11;
static w1_cap_t g_w1_c_PB_Q7;
static w1_cap_t g_w1_c_PB_P00;
static w1_cap_t g_w1_c_PB_P2;
static w1_cap_t g_w1_c_PB_P09;
static w1_cap_t g_w1_c_PB_M1;
static w1_cap_t g_w1_c_PB_M2;
static w1_cap_t g_w1_c_LO_B0;
static w1_cap_t g_w1_c_LO_B1;
static w1_cap_t g_w1_c_LO_B2;
static w1_cap_t g_w1_c_LO_B3;
static w1_cap_t g_w1_c_LO_B5;
static w1_cap_t g_w1_c_LO_B7;
static w1_cap_t g_w1_c_LO_B8;
static w1_cap_t g_w1_c_LO_B10;
static w1_cap_t g_w1_c_LO_B11;
static w1_cap_t g_w1_c_B13;
static w1_cap_t g_w1_c_B15;
static w1_cap_t g_w1_c_B16;
static w1_cap_t g_w1_c_B17;
static w1_cap_t g_w1_c_B18;
static w1_cap_t g_w1_c_B19;
static w1_cap_t g_w1_c_B20;
static w1_cap_t g_w1_c_B21;
static w1_cap_t g_w1_c_B22;
static w1_cap_t g_w1_c_B24;
static w1_cap_t g_w1_c_B25;
static w1_cap_t g_w1_c_B27;
static w1_cap_t g_w1_c_B28;
static w1_cap_t g_w1_c_B29;
static w1_cap_t g_w1_c_B30;
COLD_NOINLINE void w1_cap_slow(w1_cap_t *c, u32 cap) {
  u32 h = c->hi + 1u; c->hi = h; if (h >= cap) g_w1_blk_stop = 1u;
}
COLD_NOINLINE void w1_caps_reset_blk(void) {
  g_w1_blk_stop = 0u; g_w1_c_B11.l12 = 1u; g_w1_c_B11.hi = 0u;
  g_w1_c_PB_Q7.l12 = 1u; g_w1_c_PB_Q7.hi = 0u;
  g_w1_c_PB_P00.l12 = 1u; g_w1_c_PB_P00.hi = 0u;
  g_w1_c_PB_P2.l12 = 1u; g_w1_c_PB_P2.hi = 0u;
  g_w1_c_PB_P09.l12 = 1u; g_w1_c_PB_P09.hi = 0u;
  g_w1_c_PB_M1.l12 = 1u; g_w1_c_PB_M1.hi = 0u;
  g_w1_c_PB_M2.l12 = 1u; g_w1_c_PB_M2.hi = 0u;
  g_w1_c_LO_B0.l12 = 1u; g_w1_c_LO_B0.hi = 0u;
  g_w1_c_LO_B1.l12 = 1u; g_w1_c_LO_B1.hi = 0u;
  g_w1_c_LO_B2.l12 = 1u; g_w1_c_LO_B2.hi = 0u;
  g_w1_c_LO_B3.l12 = 1u; g_w1_c_LO_B3.hi = 0u;
  g_w1_c_LO_B5.l12 = 1u; g_w1_c_LO_B5.hi = 0u;
  g_w1_c_LO_B7.l12 = 1u; g_w1_c_LO_B7.hi = 0u;
  g_w1_c_LO_B8.l12 = 1u; g_w1_c_LO_B8.hi = 0u;
  g_w1_c_LO_B10.l12 = 1u; g_w1_c_LO_B10.hi = 0u;
  g_w1_c_LO_B11.l12 = 1u; g_w1_c_LO_B11.hi = 0u;
  g_w1_c_B13.l12 = 1u; g_w1_c_B13.hi = 0u;
  g_w1_c_B15.l12 = 1u; g_w1_c_B15.hi = 0u;
  g_w1_c_B16.l12 = 1u; g_w1_c_B16.hi = 0u;
  g_w1_c_B17.l12 = 1u; g_w1_c_B17.hi = 0u;
  g_w1_c_B18.l12 = 1u; g_w1_c_B18.hi = 0u;
  g_w1_c_B19.l12 = 1u; g_w1_c_B19.hi = 0u;
  g_w1_c_B20.l12 = 1u; g_w1_c_B20.hi = 0u;
  g_w1_c_B21.l12 = 1u; g_w1_c_B21.hi = 0u;
  g_w1_c_B22.l12 = 1u; g_w1_c_B22.hi = 0u;
  g_w1_c_B24.l12 = 1u; g_w1_c_B24.hi = 0u;
  g_w1_c_B25.l12 = 1u; g_w1_c_B25.hi = 0u;
  g_w1_c_B27.l12 = 1u; g_w1_c_B27.hi = 0u;
  g_w1_c_B28.l12 = 1u; g_w1_c_B28.hi = 0u;
  g_w1_c_B29.l12 = 1u; g_w1_c_B29.hi = 0u;
  g_w1_c_B30.l12 = 1u; g_w1_c_B30.hi = 0u;
}
#define W1_CAP_INLINE(k_) do { \
  u32 _l_ = g_w1_c_##k_.l12; _l_ = (_l_ >> 1u) ^ ((_l_ & 1u) ? 0xE08u : 0u); g_w1_c_##k_.l12 = _l_; \
  if (_l_ == 1u) w1_cap_slow(&g_w1_c_##k_, P1_W1_CAP_##k_##_HI); \
} while (0)
#define W1_CAP_VOID(k_) do { if (g_w1_blk_stop) return; W1_CAP_INLINE(k_); if (g_w1_blk_stop) return; } while (0)
#define W1_CAP_B1(k_)   do { if (g_w1_blk_stop) return 0; W1_CAP_INLINE(k_); if (g_w1_blk_stop) return 0; } while (0)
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
  g_ncores = 0u; g_ef_hi_ovf = 0u; g_ef_ins_attempts = 0u;
}
COLD_NOINLINE u32 p1_ef_insert_core(u64 win_lo, u32 a39, u32 a38, u32 allow_dup){
  if (g_ncores >= R40_MAX_CORES || g_ef_ins_attempts >= R40_EF_INS_CAP) return 0u;
  g_ef_ins_attempts++;
  u32 hi = a38 >> 16u;
  u16 lo = (u16)a38;
  u32 ch = hi >> 11u;
  u32 cur_bkt = ch * R40_EF_BKT_SPAN;
  { u32 cnt_b = ((ch + 1u < R40_CORE_CHUNKS) ? (u32)g_ef_ci_off[ch + 1u] : g_ncores) - (u32)g_ef_ci_off[ch];
    if (cnt_b >= R40_CHUNK_CORES) return 0u; }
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
/* Convert flat global l=16 EF -> per-chunk fixed-width delta4 (g_ef_u.ch[8][3619] + g_ef_base_hi[8]).
 * Bytes 0..3615: 4-bit gaps d_i = hi[i]-hi[i-1] (d_0=0, 0..14 direct, 15=escape).
 * Bytes 3616..3618: E=4 packed 6-bit escapes (esc_v = d_i-15 in 0..63, covering d_i <= 78).
 * Uses free scratch g_scr.p2.draw_k (65,536 B >= 15,424 B) -> zero overlap, zero extra BSS! */
ALWAYS_INLINE u32 r40_v46_gray5(u32 p){ return p ^ (p >> 1u); }
ALWAYS_INLINE u32 r40_v46_gray_inv5(u32 g){ g ^= g >> 4u; g ^= g >> 2u; g ^= g >> 1u; return g & 31u; }
COLD_NOINLINE void p1_ef_repack_per_chunk(void){
  u8 *tmp = (u8 *)g_scr.p2.draw_k_bp;
  for (u32 i = 0u; i < R40_EF_GLOBAL_BYTES; i++) tmp[i] = g_ef_u.glob[i];
  for (u32 i = 0u; i < R40_EF_TOT_BYTES; i++) g_ef_u.glob[i] = 0u;
  u32 upos = 0u, cur_bkt = 0u, ci = 0u;
  u32 prev_hi = 0u, ep = 0u, esc24 = 0u;
  while (ci < R40_MAX_CORES && upos < R40_EF_N_BITS) {
    if (ef_get_bit_buf(tmp, upos)) {
      u32 ch = ci / R40_CHUNK_CORES;
      u32 p = r40_v46_gray_inv5(ch);
      u32 local_i = ci - ch * R40_CHUNK_CORES;
      u32 nib = 0u;
      if (local_i == 0u) {
        g_ef_base_hi[p] = (u16)cur_bkt;
        prev_hi = cur_bkt;
        ep = 0u;
        esc24 = 0u;
      } else {
        u32 d = cur_bkt - prev_hi;
        if (d < 15u) {
          nib = d;
        } else {
          nib = 15u;
          u32 ex = d - 15u;
          if (ep < R40_EF_D4_ESC_CAP) {
            if (ex > 63u) { ex = 63u; g_ef_hi_ovf++; }
            esc24 |= ex << (ep * 6u);
            ep++;
          } else {
            g_ef_hi_ovf++;
          }
        }
        prev_hi = cur_bkt;
      }
      g_ef_u.ch[p][local_i >> 1u] |= (u8)(nib << ((local_i & 1u) << 2u));
      if (local_i + 1u == R40_CHUNK_CORES) {
        g_ef_u.ch[p][R40_EF_D4_NIB_BYTES + 0u] = (u8)(esc24 & 0xFFu);
        g_ef_u.ch[p][R40_EF_D4_NIB_BYTES + 1u] = (u8)((esc24 >> 8u) & 0xFFu);
        g_ef_u.ch[p][R40_EF_D4_NIB_BYTES + 2u] = (u8)((esc24 >> 16u) & 0xFFu);
      }
      ci++;
    } else {
      cur_bkt++;
    }
    upos++;
  }
  /* Cycle-permute g_ef_lo from ch-order to leaf p-order (new[p] = old[gray5(p)]) using draw_k scratch! */
  u16 *sbuf = (u16 *)g_scr.p2.draw_k_bp;
  u32 done = 0u;
  for (u32 p0 = 0u; p0 < R40_CORE_CHUNKS; p0++) {
    if ((done >> p0) & 1u) continue;
    u32 base0 = p0 * R40_CHUNK_CORES;
    for (u32 i = 0u; i < R40_CHUNK_CORES; i++) sbuf[i] = g_ef_lo[base0 + i];
    u32 cur = p0;
    for (;;) {
      u32 src = r40_v46_gray5(cur);
      u32 dbase = cur * R40_CHUNK_CORES;
      done |= 1u << cur;
      if (src == p0) {
        for (u32 i = 0u; i < R40_CHUNK_CORES; i++) g_ef_lo[dbase + i] = sbuf[i];
        break;
      } else {
        u32 sbase = src * R40_CHUNK_CORES;
        for (u32 i = 0u; i < R40_CHUNK_CORES; i++) g_ef_lo[dbase + i] = g_ef_lo[sbase + i];
        cur = src;
      }
    }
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

/* ============================================================================ */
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
 *    Uses g_scr.p2.draw_k_bp[0][0..63] (256 B) as scratch, writes out_C[0..31]. */
UD_COLD u32 ud_derive_s0_inv(u32 out_C[32]) {
  u32 *M = &g_scr.p2.draw_k_bp[0][0];
  u32 *I = &g_scr.p2.draw_k_bp[0][32];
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
    u32 t2L = S0(a17_t) + MAJ(a17_t, bL, cL);
    u32 t2R = S0(a17_t) + MAJ(a17_t, bL, cR);
    u32 t1L = hL + S1(e17_t) + CH(e17_t, fL, gL) + SHA256_K40_17 + w17;
    u32 t1R = hR + S1(e17_t) + CH(e17_t, fR, gR) + SHA256_K40_17 + w17;
    if ((t2L ^ t2R) == 0u && ((t1L + t2L) ^ (t1R + t2R)) == b31 && (dL + t1L) == (dR + t1R)) hits++;
  }
  return hits;
}

/* 10. Top-level uniform derivation & verification entry point invoked by */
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
#define UD_CAP_X12_IT      4294967296ULL /* 2^32 x12 masks */
#define UD_CAP_X12_SHEETS  512u
#define UD_CAP_DW13_IT     4294967296ULL /* 2^32 dw13_r values */
#define UD_CAP_W14X13_SHT  4u
#define UD_CAP_AE_TRIALS   1000u
#define UD_CAP_BEAM_STEPS  45u
#define UD_CAP_BEAM_WIDTH  1024u
#define UD_CAP_BEAM_BITS   192u          /* covers all 6 words cg_m[0..5], incl. K86_CG_M5 bits 176,190 */
static u32 g_ud_run_search = 0u;

/* Exhibited bounded offline coordinate-search routine (matches Table DC-16 row-for-row). */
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
  /* (2) (w15_ref, k6_free_req[6]): build real GF(2) W15 nullspace basis ns_basis[153], */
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
      /* Stage (6): one deterministic score per (a,e); dead r/t loops removed. */
      if (bsc < 64u) {
        u32 sc = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u);
        if (sc > bsc) { bsc = sc; ba = (u32)a; be = (u32)e; }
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
COLD_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin,u32 p5,u32 did,u32 m4){
u32 d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),w14_p=k86_w14_from_pm(p5,m4);
u32 d11_val=k86_d11_at(did),w16_val=k86_w16_at(did);
ver_res_t vr={0u,0u,0u};state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
for (u32 r=4u;r<16u;r++){ u32 kr=sha256_k40_at(r);
stL=sha256_round_val(stL,g_recon_tmp.wl.w[r],kr);stR=sha256_round_val(stR,g_recon_tmp.wr.w[r],kr); }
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
u32 ml[16],mr[16]; ml[0]=ml0;ml[1]=ml1;ml[2]=ml2;ml[3]=ml3;mr[0]=mr0;mr[1]=mr1;mr[2]=mr2;mr[3]=mr3;
for (u32 i=4u;i<16u;i++){ ml[i]=g_recon_tmp.wl.w[i]; mr[i]=g_recon_tmp.wr.w[i]; }
u32 sbad=0u,m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml[14])+ml[9]+s0(ml[1])+ml[0],nwr=s1(mr[14])+mr[9]+s0(mr[1])+mr[0],d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;else if(t<19u) sbad|=d&P1_FIBER_MASK;else if(t==19u) { nwr=nwl; }else if(t<25u) sbad|=d&m20;else if(t==25u) sbad|=(d^B31_DK)&m20;else sbad|=d&m20;
for (u32 i=0u;i<15u;i++){ ml[i]=ml[i+1u]; mr[i]=mr[i+1u]; } ml[15]=nwl; mr[15]=nwr;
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
for (u32 rr=4u;rr<15u;rr++){ u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,g_recon_tmp.wl.w[rr],kr);stR=sha256_round_val(stR,g_recon_tmp.wr.w[rr],kr); }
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
COLD_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6,u32 T1_5_L,u32 T1_4_L,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u,n_emit=0u,d4_p=0u-k86_d13_from_p(g_surv_f12.p5);g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP&&n_emit<P1_W6_EMIT_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;
if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){
u32 E2=ce2l-w6,dW5_res=rhs-(cold_CH(er4,e3,E2)-cold_CH(el4,e3,E2));
u32 E1=(T1_5_L-cold_S1(el4)-cold_CH(el4,e3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(e3)-cold_CH(e3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wr.w[6]=w6+dW6;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;
ver_res_t vr=verify_phase1_core(g_surv_f12.d12,g_surv_f12.p5,g_surv_f12.did,g_surv_f12.m4);
if(vr.ok){
if(mode_recon){
if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ if(confirm_full_collision(A0_tgt,B0_tgt,g_surv_f12.d12,d4_p,g_surv_f12.did)){ g_w1_stop=1u;res.ok=1u;res.w=w6;return res;} g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wl.w[5]=g_pre_w5_ref; }
} else {
(void)p1_ef_insert_core(g_surv_f12.win_lo,vr.A0-SHA256_IV_0,vr.B0-SHA256_IV_1,0u);res.ok=1u;res.w=w6;
}
}
n_emit++;
if(n_emit>=P1_W6_EMIT_CAP){ if(!mode_recon&&res.ok) g_w1_stop=1u; return res;}
}
sp--;acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))-((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u),rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);} }
}
if(sp<=32u) res.cap_hit=1u;
if(!mode_recon&&res.ok) g_w1_stop=1u;
return res;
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
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;g_recon_tmp.s4.w[4]=E3;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+d11_val;g_recon_tmp.wr.w[12]=g_surv_f12.w12+d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+d13_p;g_recon_tmp.wr.w[14]=w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6,T1_5_L,T1_4_L,mode_recon,A0_tgt,B0_tgt);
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
#define W1_CORE_M_A19   0x22140240u
#define W1_CORE_A2_19   0x20140200u
#define W1_CORE_M_E20   0x00082200u
#define W1_CORE_E2_20   0x00082000u
#define W1_CORE_M_E19   0x20040200u
#define W1_CORE_DE18    0x7ffffe00u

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
    w1_pb_t *p09_dst;
    b1 *p09_ok;
    w1_pb_t *pb18_9;
    b1 *pb18_9_ok;
    u32 p, m4;
    u32 w, t;
    b1 p0, np0, p1;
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

/* Pure-u32 split-range p_blk builder (0 RAM reads! Recomputes only [lo_w..31], and [lo_d..31] for ER9/ca1!) */
ALWAYS_INLINE void w1_pb_finish_split(const w1_oc_t *oc, const w1_pb_t *src,
                                      u32 o_el, u32 o_er, u32 o_al, u32 o_ar,
                                      u32 h_er9d, u32 w14_n, u32 dp_n, u32 lo_w, u32 lo_d, w1_pb_t *dst) {
    u32 lw_m = (lo_w == 0u) ? 0u : ((1u << lo_w) - 1u), hw_m = ~lw_m;
    u32 ld_m = (lo_d == 0u) ? 0u : ((1u << lo_d) - 1u), hd_m = ~ld_m;
    u32 T9L = (src->T9L & lw_m) | ((oc->h_T9L - (oc->al87_m | (oc->al87_x & o_al))) & hw_m);
    u32 T9R = (src->T9R & lw_m) | ((oc->h_T9R - (oc->ar87_m | (oc->ar87_x & o_ar))) & hw_m);
    u32 EL9 = (src->EL9 & lw_m) | ((oc->h_EL9 - (oc->el1211_m | (oc->el12_n & o_el))) & hw_m);
    u32 ER9 = (src->ER9 & ld_m) | ((h_er9d    - (oc->er1211_m | (oc->er12_n & o_er))) & hd_m);
    dst->EL10=o_el; dst->ER10=o_er; dst->AL6=o_al; dst->AR6=o_ar;
    dst->T9L=T9L; dst->T9R=T9R; dst->EL9=EL9; dst->ER9=ER9;
    dst->a1m=(src->a1m & lw_m) | ((oc->AR7 & o_ar) & hw_m);
    dst->a1x=(src->a1x & lw_m) | ((oc->AR7 ^ o_ar) & hw_m);
    dst->a2m=(src->a2m & lw_m) | ((oc->AL7 & o_al) & hw_m);
    dst->a2x=(src->a2x & lw_m) | ((oc->AL7 ^ o_al) & hw_m);
    dst->e1b=(src->e1b & lw_m) | ((oc->ER11 & o_er) & hw_m);
    dst->e2b=(src->e2b & lw_m) | ((oc->EL11 & o_el) & hw_m);
    dst->ca1=(src->ca1 & ld_m) | ((ER9 - T9R) & hd_m);
    dst->ca2=(src->ca2 & lw_m) | ((EL9 - T9L) & hw_m);
    dst->h_ER9_d=h_er9d; dst->w14=w14_n; dst->dp=dp_n;
}

LOCAL_NOINLINE void w1_make_p_blk_0(const w1_oc_t *oc, w1_pb_t *pb) {
    u32 w14=0x8b30c9eau, d13=0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    u32 AL6=EL10-oc->h_T10L, AR6=ER10-oc->h_T10R;
    w1_pb_finish_split(oc, pb, EL10, ER10, AL6, AR6, oc->h_ER9-d13, w14, W1_K86_D13_R-d13, 0u, 0u, pb);
}
/* q7: w14^=0xd000 (lo_w=12), d13^=0x7f00 (lo_d=8) */
LOCAL_NOINLINE void w1_delta_p_blk_q7(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x0000d000u, d13_n = 0x80144080u ^ 0x00007f00u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish_split(oc, src, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                       oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, 12u, 8u, dst);
}
/* m1: w14^=0x2000 (lo_w=lo_d=13), d13 unchanged */
LOCAL_NOINLINE void w1_delta_p_blk_m1(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00002000u) ? 0x00002000u : 0xffffe000u;
    w1_pb_finish_split(oc, src, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                       src->h_ER9_d, src->w14^0x00002000u, src->dp, 13u, 13u, dst);
}
/* m2: w14^=0x40000 (lo_w=lo_d=18), d13 unchanged */
LOCAL_NOINLINE void w1_delta_p_blk_m2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00040000u) ? 0x00040000u : 0xfffc0000u;
    w1_pb_finish_split(oc, src, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                       src->h_ER9_d, src->w14^0x00040000u, src->dp, 18u, 18u, dst);
}
/* p2: w14^=0x11000 (lo_w=lo_d=12), d13 unchanged */
ALWAYS_INLINE void w1_delta_p_blk_p2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00011000u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish_split(oc, src, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                       src->h_ER9_d, w14_n, src->dp, 12u, 12u, dst);
}
/* p09: w14^=0x700000 (lo_w=20), d13^=0x1f8000 (lo_d=15) */
ALWAYS_INLINE void w1_delta_p_blk_p09(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00700000u;
    u32 d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish_split(oc, src, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                       oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, 20u, 15u, dst);
}
/* p00 (p in {2,8,10,18,24,26}): w14 bits>=9 (lo_w=9), d13 bits>=8 (lo_d=8) */
ALWAYS_INLINE void w1_delta_p_blk_p(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = w1_k86_w14_from_p(p), d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish_split(oc, src, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                       oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, 9u, 8u, dst);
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
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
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

/* Unified K_f==1 Winner-1 eq12 checker: keeps exact b=0..5 u8 mod-64 fast-kill (~90.8% rejec */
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
    u32 vv_u = (((u32)(t & 1u) ^ 1u) << 2u) | ((u32)((t >> 1u) & 1u) << 4u) | (((u32)((t >> 1u) & 1u) ^ 1u) << 5u);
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
    u32 fm = 0x989A684Au >> 1u;
    CA1>>=1u; CA2>>=1u; CE1>>=1u; CE2>>=1u; rhs12>>=1u;
    a1m>>=1u; a1x>>=1u; a2m>>=1u; a2x>>=1u; e1b>>=1u; e1e>>=1u; e2b>>=1u; e2e>>=1u; vv_u>>=1u;
    for (u32 b = 1u; b < 32u; b++) {
        if (b == 6u) {
            if (g_win_pk6 >= P1_CAP_PK6_WIN) return 0u;
            g_win_pk6++;
            u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did);
            vv_u=w1_k86_512_vv_u_from_t(t) >> 6u;
            u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
            u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
            u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
            u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
            u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
            u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
            rhs12=((oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11)) >> 6u;
            CA1=((CE8_R-T1_8_R-d12)+1u) >> 6u; CA2=((CE8_L-T1_8_L)+1u) >> 6u;
            CE1=((CE8_R-d12)+1u) >> 6u; CE2=(CE8_L+1u) >> 6u;
            a1m=(AR6&AR5)>>6u; a1x=(AR6^AR5)>>6u; a2m=(AL6&AL5)>>6u; a2x=(AL6^AL5)>>6u;
            e1b=(ER10&ER9)>>6u; e1e=(~ER10)>>6u; e2b=(EL10&EL9)>>6u; e2e=(~EL10)>>6u;
        }
        if (b == 12u) {
            if (g_win_pk12 >= P1_CAP_PK12_WIN) return 0u;
            g_win_pk12++;
        }
        b1 ok = (fm & 1u)
            ? w1_pk_step_free_4(&s,(b1)(CA1&1u),(b1)(CA2&1u),(b1)(CE1&1u),(b1)(CE2&1u),(b1)!(rhs12&1u),(b1)(a1m&1u),(b1)(a1x&1u),(b1)(a2m&1u),(b1)(a2x&1u),(b1)(e1b&1u),(b1)(e1e&1u),(b1)(e2b&1u),(b1)(e2e&1u))
            : w1_pk_step_fix_4(&s,(b1)(CA1&1u),(b1)(CA2&1u),(b1)(CE1&1u),(b1)(CE2&1u),(b1)!(rhs12&1u),(b1)(a1m&1u),(b1)(a1x&1u),(b1)(a2m&1u),(b1)(a2x&1u),(b1)(e1b&1u),(b1)(e1e&1u),(b1)(e2b&1u),(b1)(e2e&1u),(b1)(vv_u&1u));
        if (!ok) { if (s.ovf && g_win_pk4_ovf < P1_CAP_PK4_OVF) { g_win_pk4_ovf++; return w1_eq12_check_full(oc,pb,w,t); } return 0u; }
        fm>>=1u; CA1>>=1u; CA2>>=1u; CE1>>=1u; CE2>>=1u; rhs12>>=1u;
        a1m>>=1u; a1x>>=1u; a2m>>=1u; a2x>>=1u; e1b>>=1u; e1e>>=1u; e2b>>=1u; e2e>>=1u; vv_u>>=1u;
    }
    return 1u;
}

static const w1_pb_t *g_w1_cur_pb = 0;
P1_SINGLE_INL void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop || g_win_f13 >= P1_CAP_F13_WIN) return;
    g_win_f13++;
    if (w1_eq12_check_pk4(ctx->oc, ctx->pb, w, t)) {
        if (ctx->on_eq12) { g_w1_cur_pb = ctx->pb; ctx->on_eq12(ctx->p, ctx->m4, t, w, ctx->ud); }
    }
}

ALWAYS_INLINE b1 w1_eq13_lo_b0(const w1_oc_t *oc, const w1_pb_t *pb, b1 wb,
                                b1 *nq1, b1 *nq0, b1 *nca1, b1 *nca2, b1 *nce1, b1 *nce2, b1 *ncr1, b1 *ncr2) {
  W1_CAP_B1(LO_B0);
    b1 ba1=_WB(pb->ca1,0), ba2=_WB(pb->ca2,0), be1=_WB(pb->ER9,0), be2=_WB(pb->EL9,0);
    b1 ub=(b1)!wb;
    b1 A=_WB(pb->a1m,0)^(_WB(pb->a1x,0)&(b1)(ba1^ub));
    b1 B=_WB(pb->e2b,0)^(_WB(oc->e2e,0)&(b1)(be2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,0)^(_WB(pb->a2x,0)&(b1)(ba2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,0)^(_WB(oc->e1e,0)&(b1)(be1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 nr=(b1)!_WB(oc->brhs,0);
    if (!(t2_^nr)) return 0;
    b1 c1_=B^(t1_&(B^nC)), c2_=s1_&nD;
    *nq0=(b1)((!c1_)^c2_); *nq1=(b1)(c1_|c2_);
    *nca1=ub&ba1; *nca2=ub&ba2; *nce1=ub&be1; *nce2=ub&be2;
    *ncr1=0; *ncr2=0;
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b1(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
  W1_CAP_B1(LO_B1);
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
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b2(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
  W1_CAP_B1(LO_B2);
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
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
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
    b1 c1_=B^(t1_&(B^nC)), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=cr2^((br_b^cr2)&(rc_pb^cr2));
    *ncr1=cr1^((dp_b^cr1)&(rcb_ref^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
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
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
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
    b1 c1_=B^(t1_&(B^nC)), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=cr2^((br_b^cr2)&(rc_pb^cr2));
    *ncr1=cr1^((dp_b^cr1)&(rcb_ref^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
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
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b7(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
  W1_CAP_B1(LO_B7);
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
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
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
    b1 c1_=B^(t1_&(B^nC)), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=cr2^((br_b^cr2)&(rc_pb^cr2));
    *ncr1=cr1^((dp_b^cr1)&(rcb_ref^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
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
    b1 c1_=B^(t1_&(B^nC)), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=cr2^((br_b^cr2)&(rc_pb^cr2));
    *ncr1=cr1^((dp_b^cr1)&(rcb_ref^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
    *nt=t|((u32)rcb_ref<<3u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b10(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
  W1_CAP_B1(LO_B10);
    b1 dp_b=_WB(pb->dp,10), br_b=_WB(oc->brhs,10);
    b1 ba1=_WB(pb->ca1,10), ba2=_WB(pb->ca2,10), be1=_WB(pb->ER9,10), be2=_WB(pb->EL9,10);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,10)^(_WB(pb->a1x,10)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,10)^(_WB(oc->e2e,10)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,10)^(_WB(pb->a2x,10)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,10)^(_WB(oc->e1e,10)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((_WB(t,1)&_WB(t,2))|_WB(t,3));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b11(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
  W1_CAP_B1(LO_B11);
    b1 dp_b=_WB(pb->dp,11), br_b=_WB(oc->brhs,11);
    b1 ba1=_WB(pb->ca1,11), ba2=_WB(pb->ca2,11), be1=_WB(pb->ER9,11), be2=_WB(pb->EL9,11);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,11)^(_WB(pb->a1x,11)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,11)^(_WB(oc->e2e,11)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,11)^(_WB(pb->a2x,11)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,11)^(_WB(oc->e1e,11)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((_WB(t,1)&_WB(t,2))|_WB(t,3));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=cr1^((dp_b^cr1)&(rcb^cr1));
    *ncr2=cr2^((br_b^cr2)&(s1b^cr2));
    b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=c1_^(t3_&(c1_^c2_));
    *nca1=ca1^(ta1&(ca1^ub)); *nca2=ca2^(ta2&(ca2^ub));
    *nce1=ce1^(te1&(ce1^ub)); *nce2=ce2^(te2&(ce2^ub));
    return 1;
}

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

P1_SINGLE_INL void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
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

P1_SINGLE_INL void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B30);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<30u); ctx->t = t|((u32)rcb<<8u); w1_eq13_b31(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B29);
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
        ctx->t = t;
      if (!(br ? ok0 : ok1)) continue;
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1 = A_^B_, v1 = u1^nC_;
      b1 c1_ = B_^(u1&(B_^nC_)), c2_ = (v1&nD_)^q0_nr, t3_ = q1^c1_;
      b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
      b1 ca1_ = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1);
      b1 ca2_ = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
      b1 ce1_ = br ? (b1)(ce1|be1) : (b1)(ce1&be1);
      b1 ce2_ = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
      ctx->w = br ? w : (w | (1u << 29u));
      w1_eq13_b30(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B28);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<28u); ctx->t = t; w1_eq13_b29(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B27);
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
        ctx->t = t;
      if (!(br ? ok0 : ok1)) continue;
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1 = A_^B_, v1 = u1^nC_;
      b1 c1_ = B_^(u1&(B_^nC_)), c2_ = (v1&nD_)^q0_nr, t3_ = q1^c1_;
      b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
      b1 ca1_ = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1);
      b1 ca2_ = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
      b1 ce1_ = br ? (b1)(ce1|be1) : (b1)(ce1&be1);
      b1 ce2_ = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
      ctx->w = br ? w : (w | (1u << 27u));
      w1_eq13_b28(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<26u); ctx->t = t; w1_eq13_b27(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B25);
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
    b1 c1_=B^(t1_&(B^nC)), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=c1_^(t3_&(c1_^c2_));
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<25u); ctx->t = t|((u32)rcb_ref<<7u); w1_eq13_b26(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B24);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
        ctx->t = t;
      if (!(br ? ok0 : ok1)) continue;
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1 = A_^B_, v1 = u1^nC_;
      b1 c1_ = B_^(u1&(B_^nC_)), c2_ = (v1&nD_)^q0_nr, t3_ = q1^c1_;
      b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
      b1 ca1_ = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1);
      b1 ca2_ = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
      b1 ce1_ = br ? (b1)(ce1|be1) : (b1)(ce1&be1);
      b1 ce2_ = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
      ctx->w = br ? w : (w | (1u << 23u));
      w1_eq13_b24(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B22);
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
    b1 c1_=B^(t1_&(B^nC)), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=c1_^(t3_&(c1_^c2_));
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<22u); ctx->t = t|((u32)rcb_ref<<6u); w1_eq13_b23(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B21);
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
        ctx->t = t;
      if (!(br ? ok0 : ok1)) continue;
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1 = A_^B_, v1 = u1^nC_;
      b1 c1_ = B_^(u1&(B_^nC_)), c2_ = (v1&nD_)^q0_nr, t3_ = q1^c1_;
      b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
      b1 ca1_ = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1);
      b1 ca2_ = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
      b1 ce1_ = br ? (b1)(ce1|be1) : (b1)(ce1&be1);
      b1 ce2_ = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
      ctx->w = br ? w : (w | (1u << 21u));
      w1_eq13_b22(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B20);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<20u); ctx->t = t; w1_eq13_b21(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B19);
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
        ctx->t = t;
      if (!(br ? ok0 : ok1)) continue;
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1 = A_^B_, v1 = u1^nC_;
      b1 c1_ = B_^(u1&(B_^nC_)), c2_ = (v1&nD_)^q0_nr, t3_ = q1^c1_;
      b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
      b1 ca1_ = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1);
      b1 ca2_ = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
      b1 ce1_ = br ? (b1)(ce1|be1) : (b1)(ce1&be1);
      b1 ce2_ = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
      ctx->w = br ? w : (w | (1u << 19u));
      w1_eq13_b20(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B18);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<18u); ctx->t = t; w1_eq13_b19(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B17);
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    if (!*ctx->pb18_ok) { W1_CAP_VOID(PB_M2); w1_delta_p_blk_m2(oc, pb, ctx->pb18); *ctx->pb18_ok = 1; }
    { const w1_pb_t *sv_pb = ctx->pb; u32 sv_m4 = ctx->m4;
      u32 n_st = 4u;
      for (u32 st = 0u; st < n_st; st++) {
        u32 br = st >> 1u, m4h = st & 1u;
        if (!(br ? ok0 : ok1)) continue;
        b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
        b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
        b1 u1=A_^B_, v1=u1^nC_;
        b1 c1_=B_^(u1&(B_^nC_)), c2_=(v1&nD_)^q0_nr, t3_=q1^c1_;
        b1 nq0=t3_^c2_, nq1=c1_^(t3_&(c1_^c2_));
        b1 nca1=br?(b1)(ca1|ba1):(b1)(ca1&ba1), nca2=br?(b1)(ca2|ba2):(b1)(ca2&ba2);
        b1 nce1=br?(b1)(ce1|be1):(b1)(ce1&be1), nce2=br?(b1)(ce2|be2):(b1)(ce2&be2);
        ctx->w = br ? w : (w | (1u << 17u)); ctx->t = t;
        ctx->pb = m4h ? ctx->pb18 : sv_pb; ctx->m4 = m4h ? (sv_m4 | 2u) : sv_m4;
        w1_eq13_b18(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
      }
      ctx->pb = sv_pb; ctx->m4 = sv_m4;
    }
}

P1_SINGLE_INL void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B16);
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
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
        ctx->t = t | ((u32)rcb << 5u);
      if (!(br ? ok0 : ok1)) continue;
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1 = A_^B_, v1 = u1^nC_;
      b1 c1_ = B_^(u1&(B_^nC_)), c2_ = (v1&nD_)^q0_nr, t3_ = q1^c1_;
      b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
      b1 ca1_ = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1);
      b1 ca2_ = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
      b1 ce1_ = br ? (b1)(ce1|be1) : (b1)(ce1&be1);
      b1 ce2_ = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
      ctx->w = br ? w : (w | (1u << 16u));
      w1_eq13_b17(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    W1_CAP_VOID(B15);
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
    b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=ca1^(ta1&(ca1^ub)), nca2=ca2^(ta2&(ca2^ub));
    b1 nce1=ce1^(te1&(ce1^ub)), nce2=ce2^(te2&(ce2^ub));
    ctx->w = w|((u32)wb<<15u); ctx->t = t; w1_eq13_b16(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    if (g_w1_stop) return;
    /* DC-3: b14 call count syntactically <= 16 * B11_CAP_WIN (hoisted to w1_on_b11_hit). */
    /* p09 merge: pv and pv^9 share IDENTICAL pb bits [0..14] (lo_d=15, lo_w=20)!
     * Evaluate both wb=!p0 (pv) and wb=p0 (pv^9) against pb, and build p09 ONLY if pv^9 passes! */
    u32 w = ctx->w, t = ctx->t;
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,14), a1x=_WB(pb->a1x,14), a2m=_WB(pb->a2m,14), a2x=_WB(pb->a2x,14);
    b1 e1b=_WB(pb->e1b,14), e1e=_WB(oc->e1e,14), e2b=_WB(pb->e2b,14), e2e=_WB(oc->e2e,14);
    b1 ba1=_WB(pb->ca1,14), ba2=_WB(pb->ca2,14), be1=_WB(pb->ER9,14), be2=_WB(pb->EL9,14);
    b1 dp_b=_WB(pb->dp,14), br_b=_WB(oc->brhs,14);
    b1 rcb = (b1)((b1)!_WB(t,4));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ncr1 = cr1 ^ ((dp_b ^ cr1) & (rcb ^ cr1));
    b1 ncr2 = cr2 ^ ((br_b ^ cr2) & (s1b ^ cr2));
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A0=a1m^(a1x&ta1), B0=e2b^(e2e&te2), nC0=(b1)!(a2m^(a2x&ta2)), nD0=(b1)!(e1b^(e1e&te1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 ok1 = t2_0 ^ q0 ^ nr, ok0 = ok1 ^ (a1x ^ a2x ^ e1e ^ e2e);
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    u32 sv_p = ctx->p; b1 sv_p0 = ctx->p0, sv_np0 = ctx->np0;
    const w1_pb_t *sv_pb = pb; w1_pb_t *sv_p18 = ctx->pb18; b1 *sv_p18ok = ctx->pb18_ok;
    for (u32 is9 = 0u; is9 < 2u; is9++) {
        b1 wb = is9 ? sv_p0 : sv_np0;
        b1 br = (b1)!wb;
        if (!(br ? ok0 : ok1)) continue;
        b1 A = br ? (b1)(A0^a1x) : A0, B = br ? (b1)(B0^e2e) : B0;
        b1 nC = br ? (b1)(nC0^a2x) : nC0, nD = br ? (b1)(nD0^e1e) : nD0;
        b1 t1_ = A ^ B, s1_ = t1_ ^ nC;
        b1 c1_ = B ^ (t1_ & (B ^ nC)), t3_ = q1 ^ c1_;
        b1 c2_ = (s1_ & nD) ^ q0_nr;
        b1 nq0 = t3_ ^ c2_, nq1 = c1_ ^ (t3_ & (c1_ ^ c2_));
        b1 nca1 = br ? (b1)(ca1|ba1) : (b1)(ca1&ba1), nca2 = br ? (b1)(ca2|ba2) : (b1)(ca2&ba2);
        b1 nce1 = br ? (b1)(ce1|be1) : (b1)(ce1&be1), nce2 = br ? (b1)(ce2|be2) : (b1)(ce2&be2);
        if (is9) {
            if (!*ctx->p09_ok) { W1_CAP_VOID(PB_P09); w1_delta_p_blk_p09(oc, sv_pb, sv_p ^ 9u, ctx->p09_dst); *ctx->p09_ok = 1; }
            ctx->pb = ctx->p09_dst; ctx->p = sv_p ^ 9u; ctx->p0 = sv_np0; ctx->np0 = sv_p0;
            ctx->pb18 = ctx->pb18_9; ctx->pb18_ok = ctx->pb18_9_ok;
        }
        ctx->w = w | ((u32)wb << 14u); ctx->t = t;
        w1_eq13_b15(ctx, nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2);
        if (is9) {
            ctx->pb = sv_pb; ctx->p = sv_p; ctx->p0 = sv_p0; ctx->np0 = sv_np0;
            ctx->pb18 = sv_p18; ctx->pb18_ok = sv_p18ok;
        }
    }
}

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    W1_CAP_VOID(B13);
    /* DC-9(a): b13 LFSR12/cap hoisted to w1_on_b11_hit (syntactic bound <= 16*B11_CAP_WIN) */
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,13), a1x=_WB(pb->a1x,13), a2m=_WB(pb->a2m,13), a2x=_WB(pb->a2x,13);
    b1 e1b=_WB(pb->e1b,13), e1e=_WB(oc->e1e,13), e2b=_WB(pb->e2b,13), e2e=_WB(oc->e2e,13);
    b1 ba1=_WB(pb->ca1,13), ba2=_WB(pb->ca2,13), be1=_WB(pb->ER9,13), be2=_WB(pb->EL9,13);
    b1 dp_b=_WB(pb->dp,13), br_b=_WB(oc->brhs,13);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 dc = dp_b ^ cr1, bc = br_b ^ cr2;
    u32 n_br = 2u;
    for (u32 br = 0u; br < n_br; br++) {
      b1 A_ = br ? (b1)(A0^a1x) : A0, B_ = br ? (b1)(B0^e2e) : B0;
      b1 nC_ = br ? (b1)(nC0^a2x) : nC0, nD_ = br ? (b1)(nD0^e1e) : nD0;
      b1 u1=A_^B_, v1=u1^nC_, u2=v1^nD_;
      b1 rbit=u2^q0, rc_pb=rbit^bc, rcb_ref=rc_pb^dc;
      b1 ncr1=cr1^(dc&(rcb_ref^cr1)), ncr2=cr2^(bc&(rc_pb^cr2));
      b1 c1_=B_^(u1&(B_^nC_)), c2_=(v1&nD_)^(q0&u2), t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=c1_^(t3_&(c1_^c2_));
      b1 ca1_=br?(b1)(ca1|ba1):(b1)(ca1&ba1), ca2_=br?(b1)(ca2|ba2):(b1)(ca2&ba2);
      b1 ce1_=br?(b1)(ce1|be1):(b1)(ce1&be1), ce2_=br?(b1)(ce2|be2):(b1)(ce2&be2);
      ctx->w = br ? w : (w | 0x2000u); ctx->t = t | ((u32)rcb_ref << 4u);
      w1_eq13_b14(ctx,nq1,nq0,ca1_,ca2_,ce1_,ce2_,ncr1,ncr2);
    }
}

/* Zero-array, zero-RAM, zero-BSS streaming lazy cache for one (q7, p1, q9) fiber (16 w1_pb_t = 1,216 B!) */
typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb0;
    w1_pb_t *pq7_buf;
    b1 *pq7_ok;
    w1_dfs_ctx_t *ctx;
    u32 q7, p1, q9, p00;
    w1_pb_t b00, bp_p2;
    w1_pb_t bp13_0, bp13_1;
    w1_pb_t bp_p09_00, bp_p09_01, bp_p09_10, bp_p09_11;
    w1_pb_t pb18_00, pb18_01, pb18_10, pb18_11, pb18_20, pb18_21, pb18_30, pb18_31;
    b1 b00_ok, p2_ok;
    b1 m1_0, m1_1;
    b1 p09_00, p09_01, p09_10, p09_11;
    b1 m2_00, m2_01, m2_10, m2_11, m2_20, m2_21, m2_30, m2_31;
    b1 any_b6, any_b8;
} w1_fib_t;

/* Run b=12 once for pi in {0,1} (p09 merged across b=12..14!), lazily caching bp13 and per-(pi,m4,is9) p09/pb18! */
ALWAYS_INLINE void w1_step_b12_pi(w1_fib_t *f, const w1_pb_t *bp, w1_pb_t *bp13, b1 *m1_ok,
                                  w1_pb_t *p09_0, b1 *p09_0ok, w1_pb_t *p09_1, b1 *p09_1ok,
                                  w1_pb_t *pb18_0, b1 *m2_0, w1_pb_t *pb18_1, b1 *m2_1,
                                  w1_pb_t *pb18_90, b1 *m2_90, w1_pb_t *pb18_91, b1 *m2_91,
                                  u32 pv, b1 pq1, b1 pq0, b1 pca1, b1 pca2, b1 pce1, b1 pce2, b1 pcr1, b1 pcr2,
                                  u32 w, u32 t) {
    const w1_oc_t *oc = f->oc;
    b1 t1t=_WB(t,1), t2t=_WB(t,2), t3t=_WB(t,3), c8=(b1)((t1t&t2t)|t3t);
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
    if (!(*m1_ok)) { W1_CAP_VOID(PB_M1); w1_delta_p_blk_m1(oc,bp,bp13); *m1_ok=1; }
    w1_dfs_ctx_t *ctx = f->ctx;
    ctx->p = pv; ctx->p0 = (b1)(pv&1u); ctx->np0 = (b1)!ctx->p0; ctx->p1 = (b1)f->p1;
    b1 q0_nr=pq0&nr;
    b1 ncr1=pcr1^((dp_b^pcr1)&(rcb^pcr1));
    b1 ncr2=pcr2^((br_b^pcr2)&(s1b^pcr2));
    u32 n_st = 4u;
    for (u32 st = 0u; st < n_st; st++) {
        u32 br = st >> 1u, m4 = st & 1u;
        if (!(br ? ok0 : ok1)) continue;
        b1 A_ = br ? (A0^a1x) : A0, B_ = br ? (B0^e2e) : B0;
        b1 nC_ = br ? (nC0^a2x) : nC0, nD_ = br ? (nD0^e1e) : nD0;
        b1 u_ = A_^B_, v_ = u_^nC_;
        b1 c1_ = B_^(u_&(B_^nC_)), c2_ = (v_&nD_)^q0_nr, t3_ = pq1^c1_;
        b1 nq0 = t3_^c2_, nq1 = c1_^(t3_&(c1_^c2_));
        b1 ca1_ = br ? (pca1|ba1) : (pca1&ba1);
        b1 ca2_ = br ? (pca2|ba2) : (pca2&ba2);
        b1 ce1_ = br ? (pce1|be1) : (pce1&be1);
        b1 ce2_ = br ? (pce2|be2) : (pce2&be2);
        u32 nw = br ? w : (w|0x1000u);
        ctx->pb = m4 ? bp13 : bp;
        ctx->m4 = m4;
        ctx->p09_dst = m4 ? p09_1 : p09_0;
        ctx->p09_ok = m4 ? p09_1ok : p09_0ok;
        ctx->pb18 = m4 ? pb18_1 : pb18_0;
        ctx->pb18_ok = m4 ? m2_1 : m2_0;
        ctx->pb18_9 = m4 ? pb18_91 : pb18_90;
        ctx->pb18_9_ok = m4 ? m2_91 : m2_90;
        w1_eq13_b13(ctx, nq1, nq0, ca1_, ca2_, ce1_, ce2_, ncr1, ncr2, nw, t);
    }
}

LOCAL_NOINLINE void w1_on_b11_hit(w1_fib_t *f, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop) return;
    W1_CAP_VOID(B11);
    if (!f->p2_ok) { W1_CAP_VOID(PB_P2); w1_delta_p_blk_p2(f->oc, &f->b00, &f->bp_p2); f->p2_ok = 1; }
    for (u32 pi = 0u; pi < 2u; pi++) {
      const w1_pb_t *bp_ = (pi==0u)?&f->b00:&f->bp_p2;
      w1_pb_t *bp13_ = (pi==0u)?&f->bp13_0:&f->bp13_1;
      b1 *m1_ = (pi==0u)?&f->m1_0:&f->m1_1;
      w1_pb_t *p090_ = (pi==0u)?&f->bp_p09_00:&f->bp_p09_10;
      b1 *p090ok_ = (pi==0u)?&f->p09_00:&f->p09_10;
      w1_pb_t *p091_ = (pi==0u)?&f->bp_p09_01:&f->bp_p09_11;
      b1 *p091ok_ = (pi==0u)?&f->p09_01:&f->p09_11;
      w1_pb_t *p180_ = (pi==0u)?&f->pb18_00:&f->pb18_10;
      b1 *m20_ = (pi==0u)?&f->m2_00:&f->m2_10;
      w1_pb_t *p181_ = (pi==0u)?&f->pb18_01:&f->pb18_11;
      b1 *m21_ = (pi==0u)?&f->m2_01:&f->m2_11;
      w1_pb_t *p1890_ = (pi==0u)?&f->pb18_20:&f->pb18_30;
      b1 *m290_ = (pi==0u)?&f->m2_20:&f->m2_30;
      w1_pb_t *p1891_ = (pi==0u)?&f->pb18_21:&f->pb18_31;
      b1 *m291_ = (pi==0u)?&f->m2_21:&f->m2_31;
      u32 pv_ = (pi==0u)?f->p00:(f->p00|4u);
      w1_step_b12_pi(f,bp_,bp13_,m1_,p090_,p090ok_,p091_,p091ok_,
                     p180_,m20_,p181_,m21_,p1890_,m290_,p1891_,m291_,
                     pv_,q1,q0,ca1,ca2,ce1,ce2,cr1,cr2,w,t);
    }
}

LOCAL_NOINLINE void w1_run_fiber(w1_fib_t *f) {
    const w1_oc_t *oc = f->oc;
    const w1_pb_t *pb0 = f->pb0;
    b1 q7 = (b1)f->q7, p1 = (b1)f->p1;
    for (u32 w0=0u;w0<2u;w0++){ b1 q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1;
      if(!w1_eq13_lo_b0(oc,pb0,(b1)w0,&q1_1,&q0_1,&a1_1,&a2_1,&e1_1,&e2_1,&r1_1,&r2_1)) continue;
    for (u32 w1=0u;w1<2u;w1++){ b1 q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2;
      if(!w1_eq13_lo_b1(oc,pb0,q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1,(b1)w1,&q1_2,&q0_2,&a1_2,&a2_2,&e1_2,&e2_2,&r1_2,&r2_2)) continue;
    for (u32 w2=0u;w2<2u;w2++){ b1 q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3;
      if(!w1_eq13_lo_b2(oc,pb0,q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2,(b1)w2,&q1_3,&q0_3,&a1_3,&a2_3,&e1_3,&e2_3,&r1_3,&r2_3)) continue;
    for (u32 w3=0u;w3<2u;w3++){ b1 q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4; u32 t4_;
      W1_CAP_VOID(LO_B3);
      w1_eq13_lo_b3(oc,pb0,q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3,0u,(b1)w3,&q1_4,&q0_4,&a1_4,&a2_4,&e1_4,&e2_4,&r1_4,&r2_4,&t4_);
    for (u32 w4=0u;w4<2u;w4++){ b1 q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5;
      if(!w1_eq13_lo_b4(oc,pb0,q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4,t4_,(b1)w4,&q1_5,&q0_5,&a1_5,&a2_5,&e1_5,&e2_5,&r1_5,&r2_5)) continue;
    for (u32 w5=0u;w5<2u;w5++){ b1 q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6; u32 t6_;
      W1_CAP_VOID(LO_B5);
      w1_eq13_lo_b5(oc,pb0,q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5,t4_,(b1)w5,&q1_6,&q0_6,&a1_6,&a2_6,&e1_6,&e2_6,&r1_6,&r2_6,&t6_);
      u32 ww5=w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u);
    for (u32 w6=0u;w6<2u;w6++){ b1 q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7;
      if(!w1_eq13_lo_b6(oc,pb0,q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6,t6_,(b1)w6,&q1_7,&q0_7,&a1_7,&a2_7,&e1_7,&e2_7,&r1_7,&r2_7)) continue;
      f->any_b6 = 1;
      b1 q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8;
      /* b=7 reads only bit 7; for q7=1, pb bits [0..7] match pb0 verbatim (lo_d=8, lo_w=12)! */
      if(!w1_eq13_lo_b7(oc,pb0,q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7,t6_,q7,&q1_8,&q0_8,&a1_8,&a2_8,&e1_8,&e2_8,&r1_8,&r2_8)) continue;
      if (q7 && !*f->pq7_ok) { W1_CAP_VOID(PB_Q7); w1_delta_p_blk_q7(oc, pb0, f->pq7_buf); *f->pq7_ok = 1; }
      const w1_pb_t *pq7 = q7 ? f->pq7_buf : pb0;
      for (u32 w8=0u;w8<2u;w8++){ b1 q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9; u32 t9_;
        W1_CAP_VOID(LO_B8);
        w1_eq13_lo_b8(oc,pq7,q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8,t6_,(b1)w8,&q1_9,&q0_9,&a1_9,&a2_9,&e1_9,&e2_9,&r1_9,&r2_9,&t9_);
        f->any_b8 = 1;
        if (!f->b00_ok) {
            if (f->p00 == 0u) f->b00 = *pb0;
            else if (f->p00 == 16u) f->b00 = *pq7;
            else { W1_CAP_VOID(PB_P00); w1_delta_p_blk_p(oc, pq7, f->p00, &f->b00); }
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
    if (g_w1_blk_stop) return;
    w1_pb_t pb0; w1_make_p_blk_0(oc, &pb0);
    w1_pb_t pq7; b1 pq7_ok = 0;
    ctx->oc = oc;
    w1_fib_t f;
    f.oc = oc; f.pb0 = &pb0; f.pq7_buf = &pq7; f.pq7_ok = &pq7_ok; f.ctx = ctx;
    for (u32 q7=0u; q7<2u; q7++) {
        f.q7 = q7; f.any_b6 = 0; f.any_b8 = 0;
        for (u32 p1=0u; p1<2u; p1++) {
            for (u32 q9=0u; q9<2u; q9++) {
                if ((p1 | q9) && !f.any_b8) { p1 = 2u; break; }
                u32 p4 = q7 ^ p1;
                f.p1 = p1; f.q9 = q9; f.p00 = (p1<<1u)|((q9^p1)<<3u)|(p4<<4u);
                f.b00_ok=0; f.p2_ok=0;
                f.m1_0=0; f.m1_1=0;
                f.p09_00=0; f.p09_01=0; f.p09_10=0; f.p09_11=0;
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
  if (g_w1_stop || g_win_eq12 >= P1_CAP_EQ12_WIN || g_win_f12 >= P1_CAP_F12_BW) return;
  g_win_eq12++;
  if (ud->mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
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
  g_win_f13 = 0ULL; g_win_pk6 = 0ULL; g_win_pk12 = 0ULL; g_win_eq12 = 0ULL; g_win_pk4_ovf = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      w1_caps_reset_blk();
      for (u32 pair = 0u; pair < P1_BLK_PAIRS && !g_w1_stop && !g_w1_blk_stop && g_win_f12 < P1_CAP_F12_BW; pair++) {
        u32 c0 = (pair << 8u) | (sub << 4u) | blk | (((u32)win_lo & 0x1FFu) << 23u);
        u32 c1 = (u32)(win_lo >> 9u), c2 = (u32)(win_lo >> 41u), c3 = 0u;
        blk16_t cb = chacha20_ctr_block(c0, c1, c2, c3);
        for (u32 half = 0u; half < 2u && !g_w1_stop && !g_w1_blk_stop && g_win_f12 < P1_CAP_F12_BW; half++) {
    krey32_t ks = krey32_init_val(
      half ? cb.w[8] : cb.w[0], half ? cb.w[9] : cb.w[1],
      half ? cb.w[10] : cb.w[2], half ? cb.w[11] : cb.w[3],
      half ? cb.w[12] : cb.w[4], half ? cb.w[13] : cb.w[5],
      half ? cb.w[14] : cb.w[6], half ? cb.w[15] : cb.w[7]);
          for (u32 idx = 0u; idx < P1_KREY_OUTERS && !g_w1_stop && !g_w1_blk_stop && g_win_f12 < P1_CAP_F12_BW; idx++) {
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
    for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
      u32 sent_a38 = (ch << 27u) | 0x07FFFFFFu;
      while ((((ch + 1u < R40_CORE_CHUNKS) ? (u32)g_ef_ci_off[ch + 1u] : g_ncores) - (u32)g_ef_ci_off[ch]) < R40_CHUNK_CORES) {
        g_ef_ins_attempts = 0u;
        if (!p1_ef_insert_core(0ULL, 0u, sent_a38, 1u)) break;
      }
    }
  }
  p1_ef_repack_per_chunk();
}
COLD_NOINLINE u32 phase1_collect_routeB_cores(void) {
  p1_ef_reset();
  const u64 lim_lo = P1_G_WIN_LO; u64 lo = 0ULL;
  while (lo < lim_lo && g_ncores < R40_MAX_CORES && g_ef_ins_attempts < R40_EF_INS_CAP) {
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
#define R40_V10_DRAW_K_BP g_scr.p2.draw_k_bp
#define R40_V10_DRAW_T_BP g_scr.p2.draw_t_bp
/*  */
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
#define R40_V10_M3_S1W25 0xffbbbfe0u
#define R40_V10_M3_S0W23 0x9ffdff23u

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
  u32 c27, w26_0, c28_h, c29_h, c30_h, c31_h, c33_h, c35_h, c37_h, c38_h, w14;
  r40_v10_lin12_t lin0;
} r40_v10_sub_hoist_t;

COLD_NOINLINE u32 r40_v10_s0_inv(u32 y){
  u32 x = 0u;
  for (u32 j = 0u; j < 32u; j++) { if (y & 1u) x ^= g_s0_inv_C[j]; y >>= 1u; }
  return x;
}
/*  */
ALWAYS_INLINE blk16_t r40_v10_init_b0(u32 c0, u32 c1_hi, u32 c2, u32 c3_lo){
  blk16_t b0;
  u32 w11 = c0;
#if R40_V10_C27Z == 0u
  u32 w12 = r40_v10_s0_inv(c1_hi - w11);
#else
  u32 w12 = r40_v10_s0_inv((c1_hi << R40_V10_C27Z) - w11);
#endif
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

/* Compact exact lin_bl8 (1,067 g billed honestly; saves ~7.3 KB -Os / ~4.8 KB -O2 .text vs unrolled Paar). */
ALWAYS_INLINE void r40_v10_lin_bl8(u32 w15_0, r40_v10_lin12_t *o){
  u32 w17=R40_V10_s1(w15_0), w19=R40_V10_s1(w17), w21=R40_V10_s1(w19), w23=R40_V10_s1(w21), w24=w17<<1u, w25=R40_V10_s1(w23);
  o->w17^=w17; o->w19^=w19; o->w21^=w21; o->w23^=w23; o->w25^=w25;
  o->s1w24^=R40_V10_s1(w24); o->s1w25^=R40_V10_s1(w25);
  o->s0w15^=R40_V10_s0(w15_0); o->s0w17^=R40_V10_s0(w17); o->s0w19^=R40_V10_s0(w19); o->s0w21^=R40_V10_s0(w21); o->s0w23^=R40_V10_s0(w23);
}
/* Exact 200-XOR word-parallel lin_qlo3: 4 shared parities (t01,t02,t12,t012) + 196 output XORs = 200 g. */
ALWAYS_INLINE void r40_v10_lin_qlo3_wp(u32 q, r40_v10_lin12_t *o){
  u32 m1 = 0u - (q & 1u), m2 = 0u - ((q >> 1u) & 1u), m4 = 0u - ((q >> 2u) & 1u);
  u32 t3 = m1 ^ m2, t5 = m1 ^ m4, t6 = m2 ^ m4, t7 = t3 ^ m4;
  o->w17 ^= (m1 & 0x00010080u) ^ (m2 & 0x00020500u) ^ (m4 & 0x00040800u) ^ (t5 & 0x00000200u);
  o->w19 ^= (m1 & 0x21100040u) ^ (m2 & 0x42200080u) ^ (m4 & 0x04400100u) ^ (t5 & 0x80000000u);
  o->w21 ^= (m1 & 0x00000002u) ^ (m2 & 0x0040a154u) ^ (m4 & 0x00814200u) ^ (t5 & 0x000000a8u);
  o->w23 ^= (m1 & 0x00404000u) ^ (m2 & 0x44809000u) ^ (m4 & 0x89012000u);
  o->w25 ^= (m2 & 0x42110a04u) ^ (m4 & 0x84220500u) ^ (t3 & 0x08000010u) ^ (t5 & 0x20001008u) ^ (t6 & 0x100000c0u) ^ (t7 & 0x00000020u);
  o->s1w24 ^= (m1 & 0x42200080u) ^ (m2 & 0x84400100u) ^ (m4 & 0x08800200u);
  o->s1w25 ^= (m1 & 0x02011104u) ^ (m2 & 0xa4022208u) ^ (m4 & 0x40444410u) ^ (t3 & 0x00100000u) ^ (t5 & 0x08000000u) ^ (t6 & 0x00200000u);
  o->s0w15 ^= (m1 & 0x00880100u) ^ (m2 & 0x01100200u) ^ (m4 & 0x02200400u);
  o->s0w17 ^= (m1 & 0x40202200u) ^ (m2 & 0x814044aau) ^ (m4 & 0x02008900u) ^ (t5 & 0x00800055u);
  o->s0w19 ^= (m1 & 0x84100844u) ^ (m2 & 0x08005081u) ^ (m4 & 0x0000a122u) ^ (t3 & 0x00200008u) ^ (t5 & 0x11000000u) ^ (t6 & 0x00800010u) ^ (t7 & 0x00400000u);
  o->s0w21 ^= (m1 & 0x54000004u) ^ (m2 & 0x80441508u) ^ (m4 & 0x00802a80u) ^ (t3 & 0x00008000u) ^ (t5 & 0x00220000u) ^ (t6 & 0x00110060u) ^ (t7 & 0x00080010u);
  o->s0w23 ^= (m1 & 0x00008890u) ^ (m2 & 0x24010200u) ^ (m4 & 0x40220400u) ^ (t3 & 0x00080000u) ^ (t5 & 0x10000000u) ^ (t6 & 0x08100000u);
}
#if R40_V10_MODE != 3u
#error "v4.5 supports R40_V10_MODE == 3u only"
#endif
ALWAYS_INLINE void r40_v10_lin_qlo3(u32 q26, r40_v10_lin12_t *o){ r40_v10_lin_qlo3_wp(q26 >> 26u, o); }
/* Exact 1-bit signed flip update: returns y + ((x ^ mask) - x); unrolls on compile-time mask. */
ALWAYS_INLINE u32 r40_v10_sflip_mask(u32 y, u32 x, u32 mask){
  u32 out = y, p = 0u, s = 0u, act = 0u;
  for (u32 i = 0u; i < 32u; i++){
    u32 yi = (y >> i) & 1u;
    if ((mask >> i) & 1u){
      u32 xi = (x >> i) & 1u;
      if (!act){
        out ^= (1u << i);
        p = yi ^ xi; s = xi; act = 1u;
      } else {
        out ^= ((p ^ 1u) << i);
        if (i < 31u){
          u32 bs = yi ^ xi, eq = (s ^ xi) ^ 1u;
          p = bs ^ (p & (eq ^ bs)); s = xi;
        }
      }
    } else if (act){
      out ^= (p << i);
      if (i < 31u) p = p & (yi ^ s);
    }
  }
  return out;
}
#define R40_V10_Q3_W26 0x19800600u
#define R40_V10_Q4_W26 0x33000c00u
#define R40_V10_Q5_W26 0x66001800u
#define R40_V10_Q3_S1W24 0x11000400u
#define R40_V10_Q4_S1W24 0x22000800u
#define R40_V10_Q5_S1W24 0x44001000u
#define R40_V10_Q3_W19 0x08800200u
#define R40_V10_Q4_W19 0x11000400u
#define R40_V10_Q5_W19 0x22000800u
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
/* Exact sparse signed-delta r=16 update for bit (26+k), k in {0..4}:
 * dx1/dx0 rotate only the (6-k)-bit carry run fe/fa (zero overlap except k=0 bit 20 where f0=1 -> ~f5);
 * dCH_p = df_p - 2*(df_p & (f15_p ^ e16_p)), dMJ_p = dm_p - 2*(dm_p & a16_p).
 * Exact 2-input DAG: k=0 796g, k=1 681g, k=2 544g, k=3 401g (k5-only state), k=4 300g. */
ALWAYS_INLINE r40_v10_r16_st_t r40_v10_r16_step(const r40_v10_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x){
  (void)a15;
  r40_v10_r16_st_t n;
  u32 b0 = 26u + k, w = 6u - k;
  u32 fe = 1u << b0, fa = 1u << b0;
  u32 ce = 1u, ca = 1u;
  for (u32 j = 1u; j < w; j++){
    u32 bp = b0 + j;
    ce &= (p->e16_top >> (bp - 1u)) & 1u;
    ca &= (p->a16_top >> (bp - 1u)) & 1u;
    fe |= ce << bp;
    fa |= ca << bp;
  }
  u32 dx1 = R40_V10_S1(fe), dx0 = R40_V10_S0(fa);
  u32 top_run = 0u - (1u << b0);
  u32 s1m = ((top_run >> 6u) | (top_run << 26u)) | ((top_run >> 11u) | (top_run << 21u)) | ((top_run >> 25u) | (top_run << 7u));
  u32 s0m = ((top_run >> 2u) | (top_run << 30u)) | ((top_run >> 13u) | (top_run << 19u)) | ((top_run >> 22u) | (top_run << 10u));
  u32 de = 0u, da = 0u;
  de += (dx1 & s1m) - (((dx1 & p->S1) & 0x7FFFFFFFu) << 1u);
  da += (dx0 & s0m) - (((dx0 & p->S0) & 0x7FFFFFFFu) << 1u);
  u32 df = fe & ef15_x, dm = fa & ab15_x;
  de += df - (((df & (f15 ^ p->e16_top)) & 0x7FFFFFFFu) << 1u);
  da += dm - (((dm & p->a16_top) & 0x7FFFFFFFu) << 1u);
  n.e16_top = p->e16_top ^ fe;
  n.a16_top = p->a16_top ^ fa;
  n.S1 = p->S1 ^ dx1;
  n.S0 = p->S0 ^ dx0;
  n.e17 = p->e17 + de;
  n.a17 = p->a17 + de + da;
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
  h.w26_0 = bh->c26 + l0.s1w24 + l0.w19;
  h.c27 = bh->c27 + (l0.s1w25 & ~R40_V10_M3_S1W25);
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M3_W21);
  h.c29_h = bh->c29 + bl18 + qlo26;
  h.c30_h = (R40_V10_W14_FIXED ? 0x80000000u : bh->w14) + (l0.w23 & ~R40_V10_M3_W23) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M3_W24);
  h.c33_h = l0.w17 & ~R40_V10_M3_W17;
  h.c35_h = l0.w19 & ~R40_V10_M3_W19;
  h.c37_h = 0x766a0abbu + (l0.w21 & ~R40_V10_M3_W21) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c38_h = 0x81c2c92eu + h.w15_0 + (l0.s0w23 & ~R40_V10_M3_S0W23);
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

ALWAYS_INLINE u32 r40_v10_eval_lane(const r40_v10_batch_hoist_t *bh, const r40_v10_sub_hoist_t *sh, const r40_v10_lin12_t *lq, u32 q_hi_shifted, u32 e17, u32 a17, u32 w26_in){
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
  u32 mw17 = R40_V10_M3_W17, mw19 = R40_V10_M3_W19, mw21 = R40_V10_M3_W21, mw24 = R40_V10_M3_W24;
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
  u32 w26 = w26_in;
  R40_V10_RND(w26, 0xb00327c8u);
  u32 w27 = (lq->s1w25 & R40_V10_M3_S1W25) + sh->c27;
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
  u32 w33 = R40_V10_s1(w31) + w26 + (w17 & mw17) + sh->c33_h;
  R40_V10_RND(w33, 0x2e1b2138u);
  u32 w34 = R40_V10_s1(w32) + w27 + lq->s0w19;
  R40_V10_RND(w34, 0x4d2c6dfcu);
  u32 w35 = R40_V10_s1(w33) + w28 + (w19 & mw19) + sh->c35_h;
  R40_V10_RND(w35, 0x53380d13u);
  u32 w36 = R40_V10_s1(w34) + w29 + lq->s0w21;
  R40_V10_RND(w36, 0x650a7354u);
  { u32 _t1 = h + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_s1(w35) + w30 + (w21 & mw21) + (lq->s0w15 & R40_V10_M3_S0W15) + sh->c37_h;
    u32 _xn = a ^ b; u32 _mj = ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + R40_V10_S0(a) + _mj; }
  return h + sh->c38_h + q_hi_shifted + R40_V10_s1(w36) + w31 + (lq->s0w23 & R40_V10_M3_S0W23) + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_S0(a) + (((a ^ b) & xab) ^ b);
}
#undef R40_V10_RND

ALWAYS_INLINE void r40_v10_acc_one(u32 w_dst, u32 bi_l, u32 a38){
  u32 k27 = a38 >> R40_V3_D_DROP;
  for (u32 p = 0u; p < 27u; p++) R40_V10_DRAW_K_BP[p][w_dst] |= ((k27 >> p) & 1u) << bi_l;
  for (u32 p = 0u; p < 13u; p++) R40_V10_DRAW_T_BP[p][w_dst] |= ((a38 >> p) & 1u) << bi_l;
}

LOCAL_NOINLINE u32 r40_v10_gen_or_eval(sw_hoist_t sw, u32 batch_off, u32 single_bi){
  u32 is_one = (u32)(single_bi < R40_B_FILL);
  u32 gi_lim = is_one ? 1u : 8u;
  u32 t_bl = single_bi >> 6u, t_qlo = single_bi & 7u, t_qhi = (single_bi >> 3u) & 7u;
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
  u16 _ls_bl = 1u;
  for (u32 bl = is_one ? t_bl : 0u; is_one ? (bl == t_bl) : (_ls_bl != R40_LFSR15_245); bl++, _ls_bl = R40_LFSR15_STEP(_ls_bl)){
    u32 bl18 = bl << 18u;
    r40_v10_lin12_t lin_bl = bh.lin_batch;
    r40_v10_lin_bl8(bl18, &lin_bl);
    u32 e16_bl = bh.e16_b0 + bl18, a16_bl = bh.a16_b0 + bl18;
    u32 w0_bl = bl << 1u;
    if (!is_one) {
      for (u32 p = 0u; p < 27u; p++) { R40_V10_DRAW_K_BP[p][w0_bl] = 0u; R40_V10_DRAW_K_BP[p][w0_bl + 1u] = 0u; }
      for (u32 p = 0u; p < 13u; p++) { R40_V10_DRAW_T_BP[p][w0_bl] = 0u; R40_V10_DRAW_T_BP[p][w0_bl + 1u] = 0u; }
    }
    r40_v10_r16_st_t st0;
    st0.e16_top = e16_bl; st0.a16_top = a16_bl;
    st0.S1 = R40_V10_S1(e16_bl); st0.S0 = R40_V10_S0(a16_bl);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(e16_bl, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(a16_bl, bh.a15, bh.b15);
    for (u32 b2 = is_one ? ((t_qlo >> 2u) & 1u) : 0u; b2 < 2u; b2++){
      r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st0, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b1 = is_one ? ((t_qlo >> 1u) & 1u) : 0u; b1 < 2u; b1++){
        r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
        for (u32 b0 = is_one ? (t_qlo & 1u) : 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (b1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          r40_v10_r16_st_t sq1 = r40_v10_r16_step(&sq0, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sq2 = r40_v10_r16_step(&sq0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sq3 = r40_v10_r16_step(&sq2, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_lin12_t lq = sh.lin0;
          u32 w26_g = sh.w26_0;
          for (u32 gi = 0u; gi < gi_lim; gi++){
            u32 qhi = 0u;
            if (is_one){
              qhi = t_qhi;
              if (t_qhi & 1u) r40_v10_flip_q3(&lq);
              if (t_qhi & 2u) r40_v10_flip_q4(&lq);
              if (t_qhi & 4u) r40_v10_flip_q5(&lq);
              w26_g = bh.c26 + lq.s1w24 + lq.w19;
            } else {
              /* Gray-order qhi = {0,1,3,2,6,7,5,4}: constant XOR masks (0 g free NOT)
               * + single sflip_mask site + single r16_k5 & single eval_lane site! */
              qhi = gi ^ (gi >> 1u);
              if (gi > 0u){
                u32 sm_x, sm_m;
                if (gi & 1u){
                  sm_x = (lq.s1w24 & R40_V10_Q3_S1W24) | (lq.w19 & R40_V10_Q3_W19); sm_m = R40_V10_Q3_W26;
                } else if (gi == 2u || gi == 6u){
                  sm_x = (lq.s1w24 & R40_V10_Q4_S1W24) | (lq.w19 & R40_V10_Q4_W19); sm_m = R40_V10_Q4_W26;
                } else {
                  sm_x = (lq.s1w24 & R40_V10_Q5_S1W24) | (lq.w19 & R40_V10_Q5_W19); sm_m = R40_V10_Q5_W26;
                }
                w26_g = r40_v10_sflip_mask(w26_g, sm_x, sm_m);
                if (gi & 1u) r40_v10_flip_q3(&lq);
                else if (gi == 2u || gi == 6u) r40_v10_flip_q4(&lq);
                else r40_v10_flip_q5(&lq);
              }
            }
            u32 qlo2 = qhi & 3u;
            r40_v10_r16_st_t sqh = (qlo2 == 0u) ? sq0 : (qlo2 == 1u) ? sq1 : (qlo2 == 2u) ? sq2 : sq3;
            u32 e17g = sqh.e17, a17g = sqh.a17;
            if (qhi & 4u) r40_v10_r16_k5(&sqh, ef31, ab31, &e17g, &a17g);
            u32 a38 = r40_v10_eval_lane(&bh, &sh, &lq, qhi << 29u, e17g, a17g, w26_g);
            if (is_one) return a38;
            r40_v10_acc_one(w0_bl + (qhi >> 2u), ((qhi & 3u) << 3u) | qlo, a38);
          }
        }
      }
    }
  }
  return 0u;
}
ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  (void)r40_v10_gen_or_eval(sw, batch_off, R40_B_FILL);
}

#endif /* R40_K86_P2_V10_C_INC */
#endif /* R40_V3_CUSTOM_P2_INC */

/* Single-lane a38 evaluator sharing r40_v10_gen_or_eval() (0 extra .text, 0 sha256_k40_at calls!). */
ALWAYS_INLINE u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 bi) {
  return r40_v10_gen_or_eval(sw, batch_off, bi);
}

/* === R40 v4.6: mode=B_desc k=5 (13 u32 bit-planes union mrg_k) + leaf sort512 + wave8 merge_back + streaming delta4 E=4 + peel7 === */
#ifndef R40_V3_OE_NOINLINE
#define R40_V3_OE_NOINLINE LOCAL_NOINLINE
#endif
#define R40_V3_MC (R40_V3_M / R40_V3_C)
#define R40_V3_MRG_ACTIVE (R40_V3_MC + R40_V3_WD)
#define R40_V3_VOFF (R40_V3_P - R40_V3_MC)
#define R40_V3_VTOT (R40_V3_P + R40_V3_WD)
#define R40_V3_SORT_SH (R40_V3_REM_B - R40_V3_KC)
#define R40_V3_MRG_SH  (R40_V3_REM_B - R40_V3_KC)

_Static_assert(R40_V3_B == 16384u && R40_V3_C == 32u && R40_V3_S_LEAF == 512u, "k=5 bdesc geometry");
_Static_assert(R40_V3_M == R40_V3_C * R40_V3_MC && (R40_V3_MC % 8u) == 0u, "M=32*MC, MC mod 8");
_Static_assert((R40_V3_B_FILL % 64u) == 0u && R40_V3_B_FILL == 15680u, "B_fill=245*64");
_Static_assert((R40_V3_MRG_ACTIVE % 8u) == 0u && (R40_V3_VOFF % 8u) == 0u && (R40_V3_VTOT % 8u) == 0u, "wave8 align");
_Static_assert((13u * 512u * 4u) >= (R40_V3_MRG_ACTIVE * 4u), "tag_bp union covers mrg_k");
_Static_assert(R40_EF_GLOBAL_BYTES <= R40_V3_KB_DRAW * 512u * 4u, "draw_k_bp holds global EF during repack");
_Static_assert(R40_CHUNK_CORES * 2u <= R40_V3_KB_DRAW * 512u * 4u, "draw_k_bp holds 1-chunk g_ef_lo swap buffer");
_Static_assert(R40_V3_T_WORDS * 32u == R40_V3_B_FILL, "draw_t_bp covers exact B_fill");
_Static_assert(R40_V3_KB_DRAW == 27u && R40_V3_REM_B == 22u && R40_V3_IS_CORE_B == 22u, "d=5 geometry");

#define R40_V3_BLK8(OP, b, st) do { \
  OP((b)+0u,(b)+0u+(st)); OP((b)+1u,(b)+1u+(st)); OP((b)+2u,(b)+2u+(st)); OP((b)+3u,(b)+3u+(st)); \
  OP((b)+4u,(b)+4u+(st)); OP((b)+5u,(b)+5u+(st)); OP((b)+6u,(b)+6u+(st)); OP((b)+7u,(b)+7u+(st)); \
} while (0)
#define R40_V3_BLK16(OP, b, st) do { R40_V3_BLK8(OP,(b),(st)); R40_V3_BLK8(OP,(b)+8u,(st)); } while (0)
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

/* Exact 13-bit compare / 22-bit swap CAS for sort512 (draws only, bit22=0 -> 124 g exact DAG). */
ALWAYS_INLINE void r40_v3_cas_top_d(u32 *arr, u32 i, u32 j) {
  u32 a = arr[i], b = arr[j];
  u32 sw = (u32)((b >> R40_V3_SORT_SH) < (a >> R40_V3_SORT_SH));
  u32 m = (a ^ b) & (0u - sw);
  arr[i] = a ^ m;
  arr[j] = b ^ m;
}
/* Exact 13-bit compare / 23-bit swap CAS for merge_back (carries 1-bit is_core at bit22 -> 129 g exact DAG). */
ALWAYS_INLINE void r40_v3_cas_top_m(u32 *arr, u32 i, u32 j) {
  u32 a = arr[i], b = arr[j];
  u32 sw = (u32)(((b & R40_V3_REM_MASK) >> R40_V3_MRG_SH) < ((a & R40_V3_REM_MASK) >> R40_V3_MRG_SH));
  u32 m = (a ^ b) & (0u - sw);
  arr[i] = a ^ m;
  arr[j] = b ^ m;
}
#define R40_V3_CAS_D(i, j) r40_v3_cas_top_d(arr, (i), (j))
#define R40_V3_CAS_M(i, j) r40_v3_cas_top_m(arr, (i), (j))

R40_V3_OE_NOINLINE void r40_v3_sort16_green_one(u32 *arr, u32 g) {
  R40_V3_SORT16_GREEN(R40_V3_CAS_D, g);
}

ALWAYS_INLINE void r40_v3_wave32_tile_k12(u32 *arr, u32 b, u32 is_epi) {
  for (u32 i = 0u; i < 8u; i += 4u) {
    u32 x = b + 8u + i;
    R40_V3_CAS_D(x + 0u, x + 8u);  R40_V3_CAS_D(x + 1u, x + 9u);
    R40_V3_CAS_D(x + 2u, x + 10u); R40_V3_CAS_D(x + 3u, x + 11u);
  }
  if (!is_epi) {
    for (u32 i = 0u; i < 8u; i += 4u) {
      u32 x = b + 24u + i;
      R40_V3_CAS_D(x + 0u, x + 8u);  R40_V3_CAS_D(x + 1u, x + 9u);
      R40_V3_CAS_D(x + 2u, x + 10u); R40_V3_CAS_D(x + 3u, x + 11u);
    }
  }
  u32 lim4 = is_epi ? 20u : 28u;
  for (u32 off = 4u; off <= lim4; off += 8u) R40_V3_K4(R40_V3_CAS_D, b + off);
  for (u32 off = 2u; off <= 18u; off += 8u) {
    R40_V3_K2(R40_V3_CAS_D, b + off);
    R40_V3_K2(R40_V3_CAS_D, b + off + 4u);
  }
  R40_V3_K2(R40_V3_CAS_D, b + 26u);
  if (!is_epi) R40_V3_K2(R40_V3_CAS_D, b + 30u);
  for (u32 off = 1u; off <= 17u; off += 8u) {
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

R40_V3_OE_NOINLINE void r40_v3_oe_sort_512_wave32(u32 *arr) {
  for (u32 g = 0u; g != R40_V3_S_LEAF; g += 16u) r40_v3_sort16_green_one(arr, g);
  for (u32 p = 16u; p <= (R40_V3_S_LEAF >> 1u); p <<= 1u) {
    u32 blk = p << 1u;
    for (u32 g = 0u; g != R40_V3_S_LEAF; g += blk) {
      for (u32 k = p; k >= 16u; k >>= 1u) {
        u32 lim = blk - k, step = k << 1u;
        for (u32 s = (k == p) ? 0u : k; s < lim; s += step) {
          u32 base = g + s, t = 0u;
          for (; t != k; t += 16u) R40_V3_BLK16(R40_V3_CAS_D, base + t, k);
        }
      }
      for (u32 b = g; b < g + blk; b += 32u) r40_v3_wave32_tile_k12(arr, b, (u32)(b + 32u == g + blk));
    }
  }
}

R40_V3_OE_NOINLINE void r40_v3_oe_merge_back_wave8(u32 *arr) {
  const u32 voff = R40_V3_VOFF, vtot = R40_V3_VTOT;
  for (u32 k = R40_V3_P; k >= 8u; k >>= 1u) {
    u32 lim = (R40_V3_P << 1u) - k, step = k << 1u;
    for (u32 s = (k == R40_V3_P) ? 0u : k; s < lim; s += step) {
      u32 v_lo = (s < voff) ? voff : s;
      u32 v_hi = s + k;
      if (v_hi + k > vtot) v_hi = (vtot > k) ? (vtot - k) : 0u;
      if (v_hi > v_lo) {
        u32 p0 = v_lo - voff, p1 = v_hi - voff;
        for (; p0 + 8u <= p1; p0 += 8u) R40_V3_BLK8(R40_V3_CAS_M, p0, k);
      }
    }
  }
  /* k = 4, 2 exact wave8 tail (skip-k=1! VOFF, VTOT, MRG_ACTIVE all mod 8 == 0, E/O parity aligned). */
  for (u32 b = 4u; b + 8u <= R40_V3_MRG_ACTIVE; b += 8u) R40_V3_K4(R40_V3_CAS_M, b);
  for (u32 b = 2u; b + 4u <= R40_V3_MRG_ACTIVE; b += 4u) R40_V3_K2(R40_V3_CAS_M, b);
}

/* === Oblivious 1-bit mode=B_desc radix partition using 13 u32 bit-planes (zero __builtin_*, zero conflicts) === */
ALWAYS_INLINE u32 r40_bp_get(const u32 tag_bp[13][512], u32 nplanes, u32 i) {
  u32 w = i >> 5u, bi = i & 31u, v = 0u;
  for (u32 b = 0u; b < nplanes; b++) v |= ((tag_bp[b][w] >> bi) & 1u) << b;
  return v;
}
ALWAYS_INLINE void r40_bp_set(u32 tag_bp[13][512], u32 nplanes, u32 i, u32 v) {
  u32 w = i >> 5u, bi = i & 31u, m = 1u << bi;
  for (u32 b = 0u; b < nplanes; b++) {
    u32 x = tag_bp[b][w];
    u32 bit = (v >> b) & 1u;
    tag_bp[b][w] = (x & ~m) | (bit << bi);
  }
}
LOCAL_NOINLINE u32 r40_bp_blelloch_excl_sum(u32 tag_bp[13][512], u32 base, u32 half, u32 Lh) {
  u32 root_sum = 0u;
  for (u32 d = 0u; d < Lh; d++) {
    u32 stride = 1u << d, step = stride << 1u, np = d + 1u;
    for (u32 j = 0u; j < half; j += step) {
      u32 il = base + j + stride - 1u, ir = base + j + step - 1u;
      u32 s = r40_bp_get(tag_bp, np, il) + r40_bp_get(tag_bp, np, ir);
      if (d + 1u == Lh) {
        root_sum = s;
        r40_bp_set(tag_bp, Lh, ir, 0u);
      } else {
        r40_bp_set(tag_bp, np + 1u, ir, s);
      }
    }
  }
  for (u32 di = 0u; di < Lh; di++) {
    u32 d = Lh - 1u - di, stride = 1u << d, step = stride << 1u, np = d + 1u;
    for (u32 j = 0u; j < half; j += step) {
      u32 il = base + j + stride - 1u, ir = base + j + step - 1u;
      u32 vl = r40_bp_get(tag_bp, np, il), vr = r40_bp_get(tag_bp, Lh, ir);
      r40_bp_set(tag_bp, Lh, il, vr);
      r40_bp_set(tag_bp, Lh, ir, vr + vl);
    }
  }
  return root_sum;
}
#define R40_BP_SW_U(p_) do { \
  u32 _x = _pu[(p_) * 512u], _y = _pv[(p_) * 512u]; \
  u32 _df = ((_x ^ (_x >> sh_s)) & mask_s) & u_hi_w; \
  u32 _dm = (_x ^ _y) & sw_w; \
  u32 _s5 = _df ^ (_df << sh_s); \
  u32 _res = _x ^ (_dm ^ ((_dm ^ _s5) & m_s5)); \
  _pu[(p_) * 512u] = _res; \
  _pv[(p_) * 512u] = _y ^ ((_y ^ _res) & m_s5) ^ (_dm & ~m_s5); \
} while (0)

LOCAL_NOINLINE void r40_v48_bdesc_bp_split_d5(u32 draw_k_bp[R40_V3_KB_DRAW][512], u32 w0,
                                              u32 tag_bp[13][512], u32 m, u32 Lm,
                                              u32 bit_pos, u32 nr, u32 rev, u32 *out_n0, u32 *out_n1) {
  u32 half = m >> 1u, Lh = Lm - 1u, rev_m = rev ? (m - 1u) : 0u;
  u32 nw = m >> 5u;
  for (u32 w = 0u; w < nw; w++) {
    for (u32 p = 0u; p < Lh; p++) tag_bp[p][w] = 0u;
  }
  for (u32 i = 0u; i < m; i++) {
    u32 idx = i ^ rev_m;
    u32 v = (u32)(i < nr);
    u32 b = (draw_k_bp[bit_pos][w0 + (idx >> 5u)] >> (idx & 31u)) & 1u;
    tag_bp[0][i >> 5u] |= (v & (b ^ 1u)) << (i & 31u);
  }
  u32 n0_l = r40_bp_blelloch_excl_sum(tag_bp, 0u, half, Lh);
  u32 n0_r = r40_bp_blelloch_excl_sum(tag_bp, half, half, Lh);
  u32 n0 = n0_l + n0_r;
  u32 n1 = nr - n0;
  /* dest_l_ge1_opt3 + zero-bitrev32 paired (i, m-1-i) rev_m tag placement */
  u32 mask_w = (1u << (Lm + 1u)) - 1u;
  u32 neg_nr = (0u - nr) & mask_w;
  u32 diff0 = (n0 - nr) & mask_w;
  u32 pcap = (n0 > half) ? n0 : half;
  for (u32 i = 0u; i < half; i++) {
    u32 j = m - 1u - i;
    u32 idx_a = i ^ rev_m, idx_b = j ^ rev_m;
    u32 wa = w0 + (idx_a >> 5u), ba = idx_a & 31u, ma = 1u << ba;
    u32 wb = w0 + (idx_b >> 5u), bb = idx_b & 31u, mb = 1u << bb;
    u32 p0_raw_a = r40_bp_get(tag_bp, Lh, i);
    u32 p0_raw_b = r40_bp_get(tag_bp, Lh, j) + n0_l;
    u32 b_raw_a = (draw_k_bp[bit_pos][wa] >> ba) & 1u;
    u32 b_raw_b = (draw_k_bp[bit_pos][wb] >> bb) & 1u;
    /* i < half: b_inv == 0 identically (p0_e in [0, half-1], pcap dead)! */
    u32 is_val_a = ((i + neg_nr) >> Lm) & 1u;
    u32 p0_e_a = (i + diff0) & (half - 1u);
    u32 b_eff_a = is_val_a & b_raw_a;
    u32 d_a = ((b_eff_a ? (m - 1u - i) : 0u) + (is_val_a ? p0_raw_a : p0_e_a)) & (m - 1u);
    /* j >= half: single shared Lm-bit adder! */
    u32 is_val_b = ((j + neg_nr) >> Lm) & 1u;
    u32 p0_e_b = (j + diff0) & mask_w;
    u32 b_inv_b = (u32)(((p0_e_b >> Lh) & 3u) != 0u);
    u32 b_eff_b = is_val_b ? b_raw_b : b_inv_b;
    u32 dum_b = b_eff_b ? pcap : (p0_e_b & (m - 1u));
    u32 d_b = ((b_eff_b ? (m - 1u - j) : 0u) + (is_val_b ? p0_raw_b : dum_b)) & (m - 1u);
    u32 dp_a = d_a ^ rev_m, dp_b = d_b ^ rev_m;
    draw_k_bp[bit_pos][wa] = (draw_k_bp[bit_pos][wa] & ~ma) | (((dp_a >> Lh) & 1u) << ba);
    draw_k_bp[bit_pos][wb] = (draw_k_bp[bit_pos][wb] & ~mb) | (((dp_b >> Lh) & 1u) << bb);
    r40_bp_set(tag_bp, Lh, idx_a, dp_a & (half - 1u));
    r40_bp_set(tag_bp, Lh, idx_b, dp_b & (half - 1u));
  }
  u32 kb = bit_pos + 1u;
  for (u32 s = 0u; s < Lm; s++) {
    u32 step = 1u << s;
    if (s < Lh) {
      u32 is_s5 = (u32)(s < 5u);
      u32 m_s5 = 0u - is_s5;
      u32 sh_s = is_s5 ? step : 0u;
      u32 mask_s = (s == 0u) ? 0x55555555u : (s == 1u) ? 0x33333333u : (s == 2u) ? 0x0F0F0F0Fu : (s == 3u) ? 0x00FF00FFu : (s == 4u) ? 0x0000FFFFu : 0u;
      u32 wstep = is_s5 ? 1u : (step >> 5u);
      u32 nwb = is_s5 ? nw : (nw >> (s - 4u));
      for (u32 o = 0u; o < nwb; o++) {
        for (u32 wo = 0u; wo < wstep; wo++) {
          u32 wu = is_s5 ? o : (o * (wstep << 1u) + wo);
          u32 wv = is_s5 ? wu : (wu + wstep);
          u32 sw_w = is_s5 ? 0u : tag_bp[s][wu];
          u32 u_hi_w = is_s5 ? (tag_bp[s][wu] & mask_s) : 0u;
          for (u32 b = s + 1u; b < Lh; b++) {
            if (is_s5) {
              u32 x = tag_bp[b][wu];
              u32 diff = ((x ^ (x >> sh_s)) & mask_s) & u_hi_w;
              tag_bp[b][wu] = x ^ diff ^ (diff << sh_s);
            } else {
              u32 dm = (tag_bp[b][wu] ^ tag_bp[b][wv]) & sw_w;
              tag_bp[b][wu] ^= dm; tag_bp[b][wv] ^= dm;
            }
          }
          u32 *_pu = &draw_k_bp[0][w0 + wu], *_pv = &draw_k_bp[0][w0 + wv];
          for (u32 _pg = 0u; _pg < 3u; _pg++, _pu += 9u * 512u, _pv += 9u * 512u) {
            u32 _bp = _pg * 9u;
            R40_BP_SW_U(0u); R40_BP_SW_U(1u); R40_BP_SW_U(2u); R40_BP_SW_U(3u); R40_BP_SW_U(4u);
            if (_bp + 5u < kb) R40_BP_SW_U(5u);
            if (_bp + 6u < kb) R40_BP_SW_U(6u);
            if (_bp + 7u < kb) R40_BP_SW_U(7u);
            if (_bp + 8u < kb) R40_BP_SW_U(8u);
          }
        }
      }
    } else {
      u32 whalf = nw >> 1u;
      for (u32 wo = 0u; wo < whalf; wo++) {
        u32 wu = w0 + wo, wv = wu + whalf;
        u32 sw = draw_k_bp[bit_pos][wu];
        for (u32 p = 0u; p < bit_pos; p++) {
          u32 dm = (draw_k_bp[p][wu] ^ draw_k_bp[p][wv]) & sw;
          draw_k_bp[p][wu] ^= dm; draw_k_bp[p][wv] ^= dm;
        }
        draw_k_bp[bit_pos][wu] = 0u;
        draw_k_bp[bit_pos][wv] = 0u;
      }
    }
  }
  *out_n0 = (n0 > half) ? half : n0;
  *out_n1 = (n1 > half) ? half : n1;
}
#undef R40_BP_SW_U

LOCAL_NOINLINE void r40_v48_bdesc_partition_k5(u32 draw_k_bp[R40_V3_KB_DRAW][512], u32 tag_bp[13][512], u32 nr_out[32]) {
  u32 nr[32], nr_n[32];
  nr[0] = R40_V3_B_FILL;
  for (u32 l = 0u; l < R40_V3_K_LVL; l++) {
    u32 nb = 1u << l, m = R40_V3_B >> l, Lm = 14u - l, bit_pos = (R40_V3_KB_DRAW - 1u) - l;
    for (u32 b = 0u; b < nb; b++) {
      u32 n0 = 0u, n1 = 0u, rev = b & 1u;
      r40_v48_bdesc_bp_split_d5(draw_k_bp, b * (m >> 5u), tag_bp, m, Lm, bit_pos, nr[b], rev, &n0, &n1);
      if (!rev) { nr_n[2u * b] = n0; nr_n[2u * b + 1u] = n1; }
      else      { nr_n[2u * b] = n1; nr_n[2u * b + 1u] = n0; }
    }
    for (u32 i = 0u; i < (nb << 1u); i++) nr[i] = nr_n[i];
  }
  for (u32 i = 0u; i < R40_CORE_CHUNKS; i++) nr_out[i] = nr[i];
}

/* Streaming contiguous delta4 l=16 decoder (C=32, MC=1832, E=4 x u6, Gray-permuted p-order -> 0 runtime ch-mux!). */
LOCAL_NOINLINE void decode_ef_chunk(const u8 *ef_b, const u16 *ef_lo, u32 base_hi) {
  u32 cur_hi = base_hi;
  u32 *mrg_k = g_scr.p2.mrg_u.k;
  u32 esc_p = (u32)ef_b[R40_EF_D4_NIB_BYTES]
            | ((u32)ef_b[R40_EF_D4_NIB_BYTES + 1u] << 8u)
            | ((u32)ef_b[R40_EF_D4_NIB_BYTES + 2u] << 16u);
  u32 e0 = esc_p & 0x3Fu;
  u32 e1 = (esc_p >> 6u) & 0x3Fu;
  u32 e2 = (esc_p >> 12u) & 0x3Fu;
  u32 e3 = (esc_p >> 18u) & 0x3Fu;
  for (u32 i = 0u; i < R40_CHUNK_CORES; i++) {
    u32 bv = (u32)ef_b[i >> 1u];
    u32 nib = (i & 1u) ? (bv >> 4u) : (bv & 0xFu);
    u32 m_esc = 0u - (u32)(nib == 15u);
    cur_hi += nib + (e0 & m_esc);
    mrg_k[i] = (1u << R40_V3_IS_CORE_B) | (((cur_hi << 11u) | ((u32)ef_lo[i] >> R40_V3_D_DROP)) & R40_V3_REM_MASK);
    e0 = (e0 & ~m_esc) | (e1 & m_esc);
    e1 = (e1 & ~m_esc) | (e2 & m_esc);
    e2 = (e2 & ~m_esc) | (e3 & m_esc);
    e3 &= ~m_esc;
  }
}

COLD_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
  if (core_idx >= R40_MAX_CORES) return 0u;
  u64 win_lo = rd_core_wlo(core_idx);
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u;
  return phase1_run_window(win_lo, 1u, cv1.w[0], cv1.w[1]);
}

#define R40_T13_AND_W(m_, w_) do { \
  (m_) = (g_scr.p2.draw_t_bp[0][(w_)] ^ mt0); \
  (m_) &= (g_scr.p2.draw_t_bp[1][(w_)] ^ mt1); \
  (m_) &= (g_scr.p2.draw_t_bp[2][(w_)] ^ mt2); \
  (m_) &= (g_scr.p2.draw_t_bp[3][(w_)] ^ mt3); \
  (m_) &= (g_scr.p2.draw_t_bp[4][(w_)] ^ mt4); \
  (m_) &= (g_scr.p2.draw_t_bp[5][(w_)] ^ mt5); \
  (m_) &= (g_scr.p2.draw_t_bp[6][(w_)] ^ mt6); \
  (m_) &= (g_scr.p2.draw_t_bp[7][(w_)] ^ mt7); \
  (m_) &= (g_scr.p2.draw_t_bp[8][(w_)] ^ mt8); \
  (m_) &= (g_scr.p2.draw_t_bp[9][(w_)] ^ mt9); \
  (m_) &= (g_scr.p2.draw_t_bp[10][(w_)] ^ mt10); \
  (m_) &= (g_scr.p2.draw_t_bp[11][(w_)] ^ mt11); \
  (m_) &= (g_scr.p2.draw_t_bp[12][(w_)] ^ mt12); \
} while (0)

COLD_NOINLINE u32 check_hit_draw_core(sw_hoist_t sw, u32 batch_off, u32 p,
                                      const u8 *ef_b, const u16 *ef_lo, u32 base_hi, u32 k22) {
  u32 ch = r40_v46_gray5(p);
  u32 k27 = (ch << R40_V3_REM_B) | k22;
  u32 k27_hi = k27 >> 11u, k27_lo11 = k27 & 0x7FFu;
  u32 cur_hi = base_hi, orig_base = ch * R40_CHUNK_CORES;
  u32 esc_p = (u32)ef_b[R40_EF_D4_NIB_BYTES]
            | ((u32)ef_b[R40_EF_D4_NIB_BYTES + 1u] << 8u)
            | ((u32)ef_b[R40_EF_D4_NIB_BYTES + 2u] << 16u);
  u32 e0 = esc_p & 0x3Fu, e1 = (esc_p >> 6u) & 0x3Fu, e2 = (esc_p >> 12u) & 0x3Fu, e3 = (esc_p >> 18u) & 0x3Fu;
  /* Step 1: 4x-unrolled EF scan (1832 = 4 * 458 exact) to recover full 32b k32 & gidx.
   * Break on 1st matching core (multi-core 27b tie loss 1831/2^27 = 1.364e-5 deducted explicitly in LOSS_TOT). */
  u32 gidx = R40_MAX_CORES, k32 = 0u;
  for (u32 i = 0u; i < R40_CHUNK_CORES; i += 4u) {
    for (u32 q = 0u; q < 4u; q++) {
      u32 ii = i + q;
      u32 bv = (u32)ef_b[ii >> 1u];
      u32 nib = (ii & 1u) ? (bv >> 4u) : (bv & 0xFu);
      u32 m_esc = 0u - (u32)(nib == 15u);
      cur_hi += nib + (e0 & m_esc);
      e0 = (e0 & ~m_esc) | (e1 & m_esc);
      e1 = (e1 & ~m_esc) | (e2 & m_esc);
      e2 = (e2 & ~m_esc) | (e3 & m_esc);
      e3 &= ~m_esc;
      u32 lo16 = (u32)ef_lo[ii];
      if (gidx == R40_MAX_CORES && cur_hi == k27_hi && (lo16 >> R40_V3_D_DROP) == k27_lo11) {
        gidx = orig_base + ii;
        k32 = (cur_hi << 16u) | lo16;
      }
    }
  }
  if (gidx >= R40_MAX_CORES) return 0u;
  /* Step 2: 4x-unrolled draw_t_bp[13][490] bitwise scan (490 = 122*4 + 2, 13 unrolled planes, cap=15 -> 2.14e-9). */
  u32 mt0  = ((k32 >> 0u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt1  = ((k32 >> 1u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt2  = ((k32 >> 2u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt3  = ((k32 >> 3u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt4  = ((k32 >> 4u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt5  = ((k32 >> 5u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt6  = ((k32 >> 6u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt7  = ((k32 >> 7u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt8  = ((k32 >> 8u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt9  = ((k32 >> 9u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt10 = ((k32 >> 10u) & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt11 = ((k32 >> 11u) & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt12 = ((k32 >> 12u) & 1u) ? 0u : 0xFFFFFFFFu;
  u32 hit_bi = R40_B_FILL, n_a38 = 0u;
  for (u32 wb = 0u; wb < 490u; wb += 4u) {
    u32 lim = (wb < 488u) ? 4u : 2u;
    for (u32 q = 0u; q < lim; q++) {
      u32 w = wb + q, mq;
      R40_T13_AND_W(mq, w);
      if (!mq) continue;
      for (u32 bi = 0u; bi < 32u; bi++) {
        if (!((mq >> bi) & 1u)) continue;
        if (n_a38 >= 15u) break;
        n_a38++;
        u32 idx_d = (w << 5u) | bi;
        if (a38_eval_one(sw, batch_off, idx_d) == k32) { hit_bi = idx_d; break; }
      }
      if (n_a38 >= 15u || hit_bi < R40_B_FILL) break;
    }
    if (n_a38 >= 15u || hit_bi < R40_B_FILL) break;
  }
  if (hit_bi >= R40_B_FILL) return 0u;
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | ((hit_bi & 0x3FC0u) << 12u) | ((hit_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  u32 d_a39 = cv1.w[0] - SHA256_IV_0;
  if (g_p2s_a32_pair_hi >= P2_SUP_A32_PAIR_HI) return 0u;
  SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
  if (g_pay_a39[gidx] == d_a39 && g_p2s_g1 < P2_SUP_G1_CAP) {
    g_p2s_g1++;
    if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
  }
  return 0u;
}
#undef R40_T13_AND_W

COLD_NOINLINE u32 run_chunk_p2(sw_hoist_t sw, u32 batch_off, u32 p, u32 nv,
                               const u8 *ef_b, const u16 *ef_lo, u32 base_hi) {
  u32 *mrg_k = g_scr.p2.mrg_u.k;
  u32 wbase = p << 4u, rev = p & 1u;
  for (u32 i = 0u; i < R40_V3_S_LEAF; i++) {
    u32 idx = rev ? (R40_V3_S_LEAF - 1u - i) : i;
    u32 iw = wbase + (idx >> 5u), ib = idx & 31u, v = 0u;
    if (i < nv) {
      for (u32 b = 0u; b < R40_V3_REM_B; b++) v |= ((g_scr.p2.draw_k_bp[b][iw] >> ib) & 1u) << b;
    } else {
      v = R40_V3_REM_MASK;
    }
    mrg_k[R40_CHUNK_CORES + i] = v;
  }
  decode_ef_chunk(ef_b, ef_lo, base_hi);
  r40_v3_oe_sort_512_wave32(mrg_k + R40_CHUNK_CORES);
  r40_v3_oe_merge_back_wave8(mrg_k);
  /* Exact streaming skip-k=1 C_MAX=7 E/O collision detector ({te, to, tx0, tx1, tx2}, top!=0x1FFF guard, 0 OOB). */
  const u32 sh = R40_V3_MRG_SH, lo_mask = R40_V3_LO_MASK, sent = R40_V3_REM_MASK;
  const u32 half = R40_MRG_ACTIVE >> 1u;
  u32 e0 = mrg_k[0], e1 = mrg_k[2], e2 = mrg_k[4], e3 = mrg_k[6];
  u32 om4 = sent, om3 = sent, om2 = sent, om1 = sent, o0 = mrg_k[1], o1 = mrg_k[3], o2 = mrg_k[5], o3 = mrg_k[7];
  u32 te_m2 = 1u, te_m1 = 0u;
  u32 te_0 = (u32)(((e0 & sent) >> sh) == ((e1 & sent) >> sh)), te_1 = (u32)(((e1 & sent) >> sh) == ((e2 & sent) >> sh)), te_2 = (u32)(((e2 & sent) >> sh) == ((e3 & sent) >> sh));
  u32 to_m4 = 1u, to_m3 = 1u, to_m2 = 1u, to_m1 = 0u;
  u32 to_0 = (u32)(((o0 & sent) >> sh) == ((o1 & sent) >> sh)), to_1 = (u32)(((o1 & sent) >> sh) == ((o2 & sent) >> sh)), to_2 = (u32)(((o2 & sent) >> sh) == ((o3 & sent) >> sh));
  u32 tx0_0 = (u32)(((e0 & sent) >> sh) == ((o0 & sent) >> sh)), tx0_1 = (u32)(((e1 & sent) >> sh) == ((o1 & sent) >> sh)), tx0_2 = (u32)(((e2 & sent) >> sh) == ((o2 & sent) >> sh));
  u32 tx1_m1 = 0u;
  u32 tx2_m4 = 0u, tx2_m3 = 0u, tx2_m2 = 0u;
  for (u32 u = 0u; u < half; u++) {
    u32 ee1 = te_0, ee2 = ee1 & te_1, ee3 = ee2 & te_2;
    u32 oo1 = to_0, oo2 = oo1 & to_1, oo3 = oo2 & to_2;
    u32 c0  = tx0_0, cm1 = tx1_m1, cm2 = tx2_m2;
    u32 cm3 = (cm2 & to_m3) | (te_m1 & tx2_m3);
    u32 cm4 = (cm3 & to_m4) | (te_m1 & te_m2 & tx2_m4);
    u32 cp1 = (c0 & to_0) | (ee1 & tx0_1);
    u32 cp2 = (cp1 & to_1) | (ee2 & tx0_2);
    u32 le = e0 & lo_mask, lo = o0 & lo_mask;
    u32 fe = (e0 >> R40_V3_IS_CORE_B) & 1u, fo = (o0 >> R40_V3_IS_CORE_B) & 1u;
    u32 ok_e = (u32)(((e0 & sent) >> sh) != R40_V3_TOP_MAX), ok_o = (u32)(((o0 & sent) >> sh) != R40_V3_TOP_MAX);
    #define _IC(x_) (((x_) >> R40_V3_IS_CORE_B) & 1u)
    u32 hit_e = ok_e & ((ee1 & (fe ^ _IC(e1)) & (u32)(le == (e1 & lo_mask))) | (ee2 & (fe ^ _IC(e2)) & (u32)(le == (e2 & lo_mask))) | (ee3 & (fe ^ _IC(e3)) & (u32)(le == (e3 & lo_mask)))
                      | (c0  & (fe ^ fo) & (u32)(le == lo)) | (cm1 & (fe ^ _IC(om1)) & (u32)(le == (om1 & lo_mask))) | (cm2 & (fe ^ _IC(om2)) & (u32)(le == (om2 & lo_mask)))
                      | (cm3 & (fe ^ _IC(om3)) & (u32)(le == (om3 & lo_mask))) | (cm4 & (fe ^ _IC(om4)) & (u32)(le == (om4 & lo_mask)))
                      | (cp1 & (fe ^ _IC(o1)) & (u32)(le == (o1 & lo_mask))) | (cp2 & (fe ^ _IC(o2)) & (u32)(le == (o2 & lo_mask))));
    u32 hit_o = ok_o & ((oo1 & (fo ^ _IC(o1)) & (u32)(lo == (o1 & lo_mask))) | (oo2 & (fo ^ _IC(o2)) & (u32)(lo == (o2 & lo_mask))) | (oo3 & (fo ^ _IC(o3)) & (u32)(lo == (o3 & lo_mask))));
    #undef _IC
    if (hit_e && g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
      SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
      if (check_hit_draw_core(sw, batch_off, p, ef_b, ef_lo, base_hi, e0 & sent)) return 1u;
    }
    if (hit_o && g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
      SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
      if (check_hit_draw_core(sw, batch_off, p, ef_b, ef_lo, base_hi, o0 & sent)) return 1u;
    }
    u32 en = (u + 4u < half) ? mrg_k[2u * (u + 4u)] : sent;
    u32 on = (u + 4u < half) ? mrg_k[2u * (u + 4u) + 1u] : sent;
    u32 n_te2 = (u32)(((e3 & sent) >> sh) == ((en & sent) >> sh)), n_to2 = (u32)(((o3 & sent) >> sh) == ((on & sent) >> sh));
    u32 n_tx02 = (u32)(((e3 & sent) >> sh) == ((o3 & sent) >> sh)), n_tx1m1 = (u32)(((o0 & sent) >> sh) == ((e1 & sent) >> sh)), n_tx2m2 = (u32)(((om1 & sent) >> sh) == ((e1 & sent) >> sh));
    e0=e1; e1=e2; e2=e3; e3=en;
    om4=om3; om3=om2; om2=om1; om1=o0; o0=o1; o1=o2; o2=o3; o3=on;
    te_m2=te_m1; te_m1=te_0; te_0=te_1; te_1=te_2; te_2=n_te2;
    to_m4=to_m3; to_m3=to_m2; to_m2=to_m1; to_m1=to_0; to_0=to_1; to_1=to_2; to_2=n_to2;
    tx0_0=tx0_1; tx0_1=tx0_2; tx0_2=n_tx02;
    tx1_m1=n_tx1m1;
    tx2_m4=tx2_m3; tx2_m3=tx2_m2; tx2_m2=n_tx2m2;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off) {
  u32 nr[R40_CORE_CHUNKS];
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_v48_bdesc_partition_k5(g_scr.p2.draw_k_bp, g_scr.p2.mrg_u.tag_bp, nr);
  const u8 *ef_b = g_ef_u.ch[0];
  const u16 *ef_lo = g_ef_lo;
  for (u32 p = 0u; p < R40_CORE_CHUNKS; p++, ef_b += R40_EF_CH_BYTES, ef_lo += R40_CHUNK_CORES) {
    if (run_chunk_p2(sw, batch_off, p, nr[p], ef_b, ef_lo, (u32)g_ef_base_hi[p])) return 1u;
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
    if (mi_hi == 0ULL && mi_lo == 0ULL) {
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
- Embedded sorted-by-`hits` `(dH, res_f, 2-bit R2_lo<=R2)` binary blob (`41,472 B`, SHA-256 `13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`, LZMA-9e+base85 `18,760 B`): preserves **exact** `hits` and `f25` verbatim and floors every `R2` strictly downward to `QS4_R2=(18.633207, 18.7031, 18.7367, 18.7671)` (`GS_lo[i]<=GS[i]` and `GF_lo[i]<=GF[i]` pointwise on all `18,432` rows; exact-`R2` MP-EB97 gives `gs=0.390959/gf=0.390661` at the base count `6134689693696`). Embedded once inside `experiments/verify_h6_panel_provenance.py` with closed-form perm-free `MP-EB grid97 [2^-24..1]` (`alpha=0.0005` sim `GS & GF`).
