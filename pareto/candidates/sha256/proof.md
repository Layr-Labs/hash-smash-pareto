# SHA-256 `R=40` `K86_128x512` `v5.4` (`r40_v4_c28z.h` + `0 w1_pb_t*` + `32 LFSR9 g_w1c_*` + `19 ab=11 d3` + `ST4 2+2+2+5` + `OrOffCompact k=8` + `MP-EB97`, `mem=20`, `adv=9`)

## Summary & Security Domain
- **Claimed bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 618492386778255393179334559167198662`, **`time_log2 = 102.999764837799`** (`-0.232684 b` vs `#1 6d618c55` `v4.8c` `103.232449`, `-0.409917 b` vs `cdc8f4f`, `-0.460174 b` vs `c178327b`), `pre = 100.253480049626`, `P2 = 102.766937917037`, `mem = 20`, `adv = 9`, `p = 0.39`.
- **Two-block ordinary collision:** Distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40-round SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins (`g_coin0..g_coin7`). Phase-1 uses ChaCha20-CTR + `B=1` `128b` Kreyvium (`c3=0`, `(w14 & 0x1FFu) == 0x1EAu`); Phase-2 uses counter-distinct `B_0` (`96`-bit counter, `b0.w[14]=(cw14<<1)|1u (odd, 2^111 draws)` giving `(w14 & 1u) == 1u != (0x1EAu & 1u)` (strictly odd, 100% disjoint from all `R=40 P1` `(w14 & 0x1FFu) == 0x1EAu`)).
- **Build flag & geometry:** `r40_v54_0ptr_c28z_standalone.c` (verbatim single-TU merge of `r40_v54_0ptr_c28z.c` + `r40_v4_c28z.h`; `-DR40_V3_PSUCC_MODE=2u`, `R40_G_MACRO=0x69D9CD00000`, `P1_G_WIN=0x718A1C2AEB3F400`, `k=8`, `C=256`, `m_grp=128`, `M=61,696`, `B_slots=16,384`, `B_fill=12,800` (`200x64`, `LFSR15_END=0x2E66`), `s_leaf=64`, `w_leaf=2`, `TW=8`, 19 named `ab=11` banks, `ST4=12101/3415/974/303`, `A38_CAP=14`, `WIN_P1=2^39`, `P1_W6_EMIT_CAP=256u`). Zero `w1_pb_t*`, 32 named scalar `g_w1c_*` `LFSR9` (`0x108u`, period `511`), scalar `g_w1_b8_0_0..1_7`, inlined zero-barrel-shift `_W1_EQ_SR`, exact `g_w1_hi_tag=0u/8u`, loop-free disjoint-wire `v54_pack/spread_st0..3` + `u16` `v54_cswap16` + zero-array `v54_tr_*` (`128 g/swap` full 32b), and `r40_v4_c28z.h` explicit 1-bit `fa1`/`ha1`/CSA/Wallace DAGs (`K_f==1` on all 24 `rw4_*` helpers; **`102.999764837799`**).
- **Freestanding ELF `mem=20` envelope (`nm -u` EMPTY, `0` warnings):** `-Os`: `text=96,296 B, data=8 B, bss=941,064 B, dec=1,037,368 B, stack=6,240 B, PEAK_RAM=1,044,632 B` (`+3,944 B` spare; WORST `= 1,044,632 B`, `+3,944 B` spare). `-O2`: `text=94,120 B, data=8 B, bss=941,064 B, dec=1,035,192 B, stack=6,160 B, PEAK_RAM=1,042,376 B` (`+6,200 B` spare; WORST `= 1,042,376 B`, `+6,200 B` spare).
- **LCB Summary (`18,432`-core `B5_K20` `DEN=2^39/core` panel, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`, `33,311,400` hits, `f25=0.125000`, `bad0=0`, `fac_s=0.92`, `EFF_DRAW=0.976613`, `LOSS_TOT=2.984e-06`):** Primary closed-form permutation-free **`MP-EB grid97 [2^-24..1]`** (Maurer–Pontil 2009 Thm 4, `alpha=0.0005` each -> simultaneous `alpha=0.001` union bound over `97x2=194` deterministic `[0,1]` caps) clears `>= 0.39029` under `R40_V3_PSUCC_MODE=2u` (`M=61696`, `R40_G_MACRO=0x69D9CD00000=7274010509312`): `mp_eb97_gs=0.390555 (j=66)`, `mp_eb97_gf=0.390290 (j=66)` (`exR2`: `0.390925/0.390659`; secondary diags: `WSR-Bet NO-C a=0.0005` `0.391359/0.391164`, `bonf10_beta24_1f=0.387467`, `bonf10_f25_1f=0.386651`, `DKW(0.001)=0.386833`, `beta24_99_1f=0.387713`, `strat_beta_99_1f=0.381510`, `u2_beta_99_1f=0.382172`, `cs_floor_1f=0.391992`).
- **Loss events explicitly deducted (`EFF_DRAW` + `LAM_LCB`):** `OC_OVF_LOSS=0.009207` (exact union bound `sum_{j=1..8} exc_frac(12800, 1/2^j, 16384/2^j)`, `0` sentinel mask loss); inside `LOSS_TOT`: (1) `a32` dup `14079/2^32=2.980e-06`; (2) `n_cm` tie `0` (checks all ties!); (3) `B1` shortfall `0` (natural unary EF!); (4) `a38_eval_one` cap `>=14` (L5134) `1.38e-09` (`uncond=1.42e-10`); (5) `ST0/ST1/ST2` cap tails `0.00e+00/0.00e+00/7.13e-13/2.27e-13` (`sum=9.40e-13`); (6) `p2s` Chebyshev `hit=2.668e-09`, `pair=1.195e-23`, `g1=9.868e-17`.
- **Programmatic accounting:** All 16 `direct_gate_components` derive from `Table SC-PRE`/`SC-UD`/`DC-1..16` and `caps-v7` (`add32=154`, `and32=32`, `xor32=32`, `eq32=63`, `ucmp32=125`, `sel32=96`). `one_time_pre=3252347728240564024773086823` g (`75.50 b`); `pre_log2=100.253480049626` (`B_P1_EXACT=92176509887674801214990483120043462`).
- **Replication bundle (`12` pure-Python stdlib scripts, `63,342 B <= 65,536 B`):** `certificates/manifest.json` has `0` entries; all 12 scripts emit `message_a_hex=null, message_b_hex=null` deterministically over `256` trials (`PYTHONHASHSEED=0==1`, zero probability inference from 256 public-seed trials).

## Notation, Cost-Symbol Glossary & F1 Parameter Classification
- **Cost primitives (`collision-gates-v3`, `caps-v7`):** `D_40=60,998`, `N_40=69,058`; `add32/sub32=154`, `xor32/and32/or32=32`, `eq32=94`, `ucmp32=125`, `sel32=96`, `add64=314`, `ucmp64=253`, `vsh32=489`, `mul32=5,798`; `read_gates(N,w)=3w(N-1)`, `write_gates(N,w)=2(N-1)+3wN`; `ab` = address bits (`2^ab` words). `dc` = loop/branch/stop-check control (`3g`/bit); `wb` = register/state write-back (`3g`/bit); `frame_1`/`uframe(K_f,W_a,W_r) = 3(K_f-1)W_a + 3K_f W_r + 3K_f` (`K_f` = static call sites, `W_a` = arg bits, `W_r` = return/out bits); `pcost_l`/`scost_l`/`pfix0_l` = un-CSE'd literal-AST per-call gate upper bounds on `w1_eq_hi_uni` (`mode=0..3`); `RW4_CNI` = `cold, noinline` (`rw4_r16_sflip`, `rw4_eval_one`); `LFSR9` = 9-bit Galois counter (`0x108u`, period `511`, `11g` fast-path); `LFSR15` = 15-bit stop counter (`0x2E66`=`200`); `ST4` = 4-stage `2+2+2+5` cascade; `EFF_DRAW=1-OC_OVF_LOSS`; `LOSS_TOT` = union-bound tail loss; `MP-EB97` = Maurer-Pontil 2009 Thm 4 empirical-Bernstein LCB over 97 caps (`alpha=0.0005` each for GS & GF).
- **F1 parameter classification:** *Compile-time fixed constants* (`M, C, TW, B_fill, ST4, A38_CAP, P1_W1_CAP_*_HI, P1_CAP_*_WIN, P1_G_WIN, R40_G_MACRO`); *uniform runtime coins* (`g_coin0..7`, 256b); *declared advice* (`adv=9`, `512 B >= 484 B` raw / `124 B` irred `d1`, closed jointly with `DC-16`). `mcH` is not applicable to R=40 `B5_K20` `MP-EB97`.

## Zero-Overshoot Cap & Stopping-Control Audit
Every cap-guarded accumulator in `r40_v54_0ptr_c28z_standalone.c` tests **strictly before** incrementing by `+1` or invoking its guarded body (**zero post-increment / post-trip overshoot**):
| Accumulator / Guard | Standalone C Site | Increment & Pre-Check Semantics | Max Executed / Unit |
|---|---|---|---|
| 32x `g_w1c_*` (`W1_CAP_VOID`) | L1232, L1275 | `l9` ticks `+1` step; at `l9==1` `w1_cap_slow` sets `g_w1_blk_stop=1` when `hi+1>=cap` and immediately `return`s BEFORE body; `w1_flush_b11_leaf_v53`/`pass`/`8`/`b8`/`run_outer` check `g_w1_blk_stop` on entry | `<= cap*511 - 1` ops (`cap*511` ticks, `cap` slow) / `2^32`-o blk |
| `g_win_pk6` / `pk12` / `pk4_ovf` / `f13` | L3117-L3142 | `if (cnt >= CAP) return` strictly BEFORE `cnt++` and body | `<= CAP` exact / `WIN_P1` |
| `g_win_eq12` / `g_win_f12` | L3583, L3610 | Checked `< CAP` before call and every loop iteration | `<= CAP` exact / `WIN_P1` |
| `n_comp` / `n_emit` | L2552, L2585 | `n_comp < 64` before `n_comp++`; `n_emit < 256` in loop header | `<= 64` / `<= 256` exact |
| `p12_ok_gate` / `g_p2s_e11` / `g_sup_ext11` | L2598-L2638 | Strict `< CAP` before `SUP_HL_INC` / `++` | `<= CAP` exact / sup |
| `st1a/b/c_cnt`, `st2_cnt` | L5217-L5229 | Strict `< CAP` before `cnt++` and plane ANDs | `<= 12101/3415/974/303` / batch |
| `n_a38` / `g_p2s_a32_hit/pair/g1` | L5134, L5149 | `if (n_a38 >= 14) break;` before `rw4_eval_one`; `< CAP` before `g_p2s_g1++` | `<= 14`/hit; `<= CAP` / sup |
| `d_max` / `max_iters` / `g_bkt_ovf` | L2377, L1401 | Loop headers bound `iter`, `sp<=32`, `vis<d_max`, `n_old<256` before write | exact bound |

## Worst-Case vs Expected Cost Reconciliation
Charged counts use strictly program-enforced deterministic caps (no measured averages). `w1_run_outer_128x512`: `<=255891` g/o enforced by 32 named scalar `g_w1c_*` `LFSR9` hard caps `P1_W1_CAP_*_HI` (`K=0`, `0` seen cache) + exact syntactic chk/upd split (`min_z=88.0 sigma` at `Fano<=256`). `run_sw_batch_p2`: `ST4` `12101/3415/974/303`, `A38_CAP=14` (19 named `ab=11` `d3` banks; `0` local runtime-indexed arrays; no `ST0_L7/L8` cap). `check_hit_v50` calls `compress40_reg` outside loop (`<=1`/hit); on any failed `g1` reconstruction (hard-capped at `g_p2s_g1 < P2_SUP_G1_CAP = 64,900,000,000,000,000` in C), **0 restorations occur structurally** (verified bit-exact by `KAT9`) (`DC-7`, `DC-8`, `DC-11`, `p2_mem_*`, and `target_compressions` are not re-entered during restoration). `confirm_full_collision`+`emit_pair_out` billed at `P2_SUP_RECON_R5_HI*256`. **Exhibited-DAG alignment:** both `p2_bool_a3a_q6_32b` (`r40_v4_c28z.h` explicit 1-bit `fa1`/`ha1`/CSA/Wallace DAGs, `K_f==1` on all 24 `RW4_NI`/`RW4_CNI` helpers, `r40_v4_gen_or_eval` `K_f=2 uframe=3,750 g/b`) and `p2_bool_ce_w_4b` (loop-free/varshift-free/array-free disjoint-wire `v54_pack/spread_st0..3` + `u16` `v54_cswap16` `64 g/stage` + zero-array `v54_tr_blk4/st2..4/ld_st4_v` full 32-bit `128 g/swap` + `K_f==1` `uframe`s + `v_bp` extra wb) match their exhibited C source 1:1.

| Cost Item | Expected / Diagnostic | **Charged Bound Used in `B_total`** | Exact Basis |
|---|---:|---:|---|
| `w1_run_outer_128x512` inner core (excl. `pk4`/`eq12`) | capped at `1.015x..1.03x` (`z>=88.0`) | **`<=255891 g/o`** | Table DC-2: 32 `P1_W1_CAP_*_HI` block caps + syntactic chk/upd |
| `r40_v4_gen_or_eval` (`12,800` draws) | exact | **`396291752 g/batch`** (`1981459 g/64dr`) | Table DC-4 `verify_r40_v4.c` + `audit_rw4_detail.c` |
| 32x `P1_W1_CAP_*_HI` (per `2^32`-o blk) | `1.07x..1.25x` slack | **`B11<=33.0/o`, `B13<=264.3/o`, all 32 hard-capped** | `W1_CAP_VOID` LFSR9 (`511`) + `g_w1_blk_stop` hard abort |
| `P1_CAP_F13_WIN` / `PK6` / `PK12` / `EQ12` / `PK4_OVF` / `F12` | `1.08e12`/`9.6e10`/`4.3e9`/`8.9e5`/`<=6.3e6`/`<=8.9e5` | **`1.125e12`/`1.02e11`/`4.8e9`/`1.2e6`/`2e7`/`5e6`** | Hard `g_win_*` caps (262k-outer live check: `f13=1.9683/o`, `pk6=0.1745/o`, `pk12=0.00752/o`, `ovf=0`; Chernoff `<=exp(-69.6)`) |
| `SRT` / `MRG` CEs (`K_SORT=K_MRG=18`) | exact | **`0` / `0` CEs @ `0 g/CE`** | Table DC-5 exact 2-input DAG |
| `P2S_A32_HIT` / `PAIR` / `G1_CAP` / `R5` | `6.023e+27` / `1.882e+26` / `4.383e+16` | **`6051000000000000000000000000` / `192200000000000000000000000` / `64900000000000000` / `685000000000000000000`** | `10^18`-radix hard caps (`N_P2_SUP=1`) |
| `confirm_full_collision` + `emit_pair_out` | `<= P2S_G1_CAP` | **`N_P2_SUP * P2S_R5 * 256 = 175360000000000000000000`** | Syntactic `P12_OK_CH2()` + `P1_W6_EMIT_CAP=256u` |
| `a38_eval_one` (`r40_v10_gen_or_eval`) | `1.72`/hit (`t=13`) | **`<=14`/hit @ `45498 g`** | C `if (n_a38 >= R40_V50_A38_CAP) break;` (L5134); tail `1.38e-09` |

## Embedded Constant Classification & Zero-Advice Accounting
`F-COST-001`+`F-ADVICE-GENERATOR` (`v5.1`): `nonuniform_advice_log2_bytes = 9` (`512 B >= 484 B` raw / `284 B` uniq / `124 B` irred `d1` incl. `20 B` `w14` `p`-toggles). `ud_offline_search_ref` uses real 15-row GF(2) `ns_basis[153]` (`nf=17`, `KAT5` `[62,98,108,125,44,17]`, `6/6` `K86_K6`, 3 neg ctrls), `(w&0x1FF)!=0`, first-valid commit, best `(a16_m,e16_m)`, committed greedy `(cg_m,cg_v)`, nonzero `pm/pv`, and returns `ud_run_uniform_derive(out)`. Stack: `-Os 1088 B`/`-O2 1104 B`, `0 B` `.bss` (`ud_solve_w15_and_k6`: `-Os 824`/`-O2 824 B`). Both `DC-16` (`3,252,347,728,240,563,989,288,632,452` g) and `adv=9` are charged.

## Verbatim Freestanding Build, `size -A`, `nm -u`, and `.su` Stack Profile
```bash
gcc -DR40_V3_PSUCC_MODE=2u -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v54_0ptr_c28z_standalone.c -o r40_v54_0ptr_c28z_gcc_Os.o
gcc -DR40_V3_PSUCC_MODE=2u -O2 -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v54_0ptr_c28z_standalone.c -o r40_v54_0ptr_c28z_gcc_O2.o
clang -DR40_V3_PSUCC_MODE=2u {-Os,-O2} ... -c r40_v54_0ptr_c28z_standalone.c   # nm -u empty on all 4!
```
- GCC `-Os`: `text=96,296 data=8 bss=941,064 dec=1,037,368 cg_stk=6,240 WORST=1,044,632` (`+3,944 B`, `nm -u` empty)
- GCC `-O2`: `text=94,120 data=8 bss=941,064 dec=1,035,192 cg_stk=6,160 WORST=1,042,376` (`+6,200 B`, `nm -u` empty)
- Clang `-Os`: `text=99,741 data=8 bss=940,984 dec=1,040,733 cg_stk=6,064 WORST=1,047,821` (`+755 B`, `nm -u` empty)
- Clang `-O2`: `text=99,939 data=8 bss=940,984 dec=1,040,931 cg_stk=6,064 WORST=1,048,019` (`+557 B`, `nm -u` empty)
| Function (deepest call-chain reserve) | `-Os` Frame (B) | `-O2` Frame (B) |
|---|---:|---:|
| `r40_k86_v2_w1_attack` | 16 | 16 |
| `phase2_online_p2` | 32 | 32 |
| `run_subwindow_p2` | 464 | 480 |
| `run_sw_batch_p2` | 592 | 592 |
| `check_hit_v50` | 368 | 368 |
| `reconstruct_and_confirm_core` | 16 | 16 |
| `phase1_run_window` | 632 | 632 |
| `w1_run_outer_128x512` | 536 | 544 |
| `w1_flush_b8_v49` | 352 | 320 |
| `w1_flush_b11_8_v53` | 648 | 656 |
| `w1_flush_b11_pass_v53` | 96 | 96 |
| `w1_flush_b11_leaf_v53` | 464 | 432 |
| `w1_on_eq12_cb` | 336 | 320 |
| `close_f12_inner` | 656 | 672 |
| `solve_cheq2_f6` | 256 | 256 |
| `verify_phase1_core` | 544 | 544 |
| `cold_inv4_and_fwd4` | 176 | 160 |
| `sha256_round_val` | 48 | 16 |
| **Chain sum** | **6,240** | **6,160** |
| `+ w1_eq13_b14..31` conservative add-on | `+0` | `+0` |
| `+ REG_SPILL` reserve | `+1,024` | `+1,024` |
| **`PEAK_RAM` (`dec + chain + 1024`)** | **`1,044,632`** (`+3,944` B) | **`1,042,376`** (`+6,200` B) |
| **`WORST` (`dec + max_cg_chain + 1024`)** | **`1,044,632`** (`+3,944` B) | **`1,042,376`** (`+6,200` B) |
| **Clang `-Os` / `-O2` `WORST` (full cg)** | **`1,047,821`** (`+755` B) | **`1,048,019`** (`+557` B) |

## Phase-1 Yield Derivation & Live-Seed Calibration (H4)
*(Enters probability `H4` only; zero gate counts derive from calibration samples.)*
Bug-2-fixed `v5.1` retains `P1_W6_EMIT_CAP=256u` (`E[min(|A|,256)]=2^-32*Pr_planted[pos(w*)<=256]`; shared `A0`, distinct `B0=CE2_L-w6-T1_2`, max cluster `256/61696=0.43%`, `Fano<=256`, `z_max>=+3.47`, `P_gauss<=2.62e-4`).

| Stage | Exact / Measured (`Bug-2`-fixed) | Value | `log2` (b) |
|---|---|---:|---:|
| S1 `F_13` | `100,000` live outers: `200,208` leaves | `2.0021/o` | `+1.0015` |
| S2 `F_12` | `512` exact (`s0` parity `512/512`) | capped | `-23.0086` |
| S3 `F_11` | `avg 1,350,016` (cons `1,340,000`) | capped | `-11.6701` |
| S4 `F_10` | `avg 134,596` (min `131,072`) | capped | `-15.0542` |
| S5 `n9*n8*n7` | `N_S3=3,000` live (`+/-0.0941`) | `0.8727` | `-0.1965` |
| S6 `w6` `CAP=256` | `d4p`: `N=1,920`, `0.6354+/-0.0110`; `live_ah`: `N=3,600`, `0.6459+/-0.0079` (`bad=0`) | `CAP=256` | `-32.6542` / `-32.6305` |
| **Meas / `H4_K86`** | `d4p=-81.5821`, `live_ah=-81.5583`, `cons=-81.7357` | **`81.950 b` (`E[c]=72.8k..74.0k`)** | **`81.950`** |

- **H7 assumption-free union bound:** `EFF_DRAW = 1 - OC_OVF_LOSS = 0.976613` (`0.009207`, `0` sentinel mask loss). `L = LOSS_TOT = 2.984e-06` sums dup `a32`, `a38<=14`, `ST0/ST1/ST2` cap tails, and `p2s` Chebyshev union. By concavity of `1-e^{-tx}`, deducting `L` inside `LAM_LCB = LAM_NEW * (1 - L)` implies `p_succ >= p_uncapped - LOSS_TOT` (plus `-5e-5` margin outside `expm1`).

## Panel Provenance, Estimators, and Evidence Scope
- **`18,432`-core `B5_K20` `DEN=2^39/core` panel (`panel_18432_r40_b5_k20_2p39.csv`, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`):** `3` cohorts (`U0/U1/U2`, `6,144` cores each) x `4` `W16_TAB` branches (`4,608` cores each), `0` spill, `4,608/4,608` prefix match on `i=0..4607` vs `panel_4608`, `bad0=0`, `33,311,400` total 40R hits (`mean=1807.26`, `sd=162.86`, `Fano=14.68`, `f25=4,163,928`, `P(F_25|40R)=0.125000`), cohort `ANOVA F=0.3397`, `TOST90=0.00582 b <= 0.10 b`. Declared non-holdout / preregistered-fixed-panel representativeness premise (`holdout_nonce` is `null`; repeated replay trials add zero statistical power) transferring to `M=61,696` runtime cores (`H6`).
- **Closed-form perm-free `MP-EB grid97 [2^-24..1]` (`alpha=0.0005` sim `GS & GF` -> total `<=0.001`) at `R40_V3_PSUCC_MODE=2u` (`fac_s=0.92`, `LOSS_TOT=2.984e-06`):** `mp_eb97_gs=0.390555 (j=66)`, `mp_eb97_gf=0.390290 (j=66)` (`>= 0.39029`; `exR2`: `0.390925/0.390659`; Maurer–Pontil 2009 Thm 4: `Z=min(1, X/C_j)`, `mu >= bar_Z - sqrt(2 V_n ln(2/delta)/n) - 7 ln(2/delta)/(3(n-1))`, `delta=0.0005/97`, zero permutation/ordering/MC dependence). Secondary diags at this `R40_G_MACRO`: `WSR-Bet NO-C a=0.0005` `0.391359/0.391164`, `bonf10_beta24_1f=0.387467`, `bonf10_f25_1f=0.386651`, `DKW(0.001)=0.386833` (`O(1/sqrt(n))` variance-blind), `beta24_99_1f=0.387713`, `strat_beta_99_1f=0.381510`, `u2_beta_99_1f=0.382172`, `cs_floor_1f=0.391992`. Minimum single core `i=3823`, `hits=1178`, `z=-3.86` is ordinary Gaussian-tail dispersion across `n=18,432`.
- **Single-panel replay:** `verify_h6_panel_provenance.py` runs 1 replay on `trial=0` (not 256 panels; `trials=1..255` add 0 power).
- **Compact panel encoding:** `EXP_CSV_SHA` (`13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`, `41,472 B` raw, `LZMA-9e+b85` `18,760 B`, `QS4_R2=(18.633207, 18.7031, 18.7367, 18.7671)`, `R2_lo<=R2`); external CSV `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b` (`bad0=0`).
- **Exact `v5.1` `C=256, k=8 OrOffCompact, B_fill=12,800, M=61,696` & `ST0/ST1/ST2` cap tails:** `OC_OVF_LOSS=0.009207` (union bound `j=1..8`), `A38_CAP=14` `1.38e-09`, `ST0_L7=0.00e+00`, `ST0_L8=0.00e+00`, `ST1=7.13e-13`, `ST2=2.27e-13`, natural unary EF `0` escape/overflow.

## Appendix A: Addressed-Memory Region Map, Index-Domain Proof & Packed-Lane Control Circuit
Every `addressed_memory_caps` row maps to a disjoint, statically sized C array bank whose word count fits strictly inside `2^address_bits`. Cost formulas: `read(N,w) = 3*w*(N-1)`, `write(N,w) = 2*(N-1) + 3*w*N`. All runtime `arr[var]` accesses from `r40_v54_0ptr_c28z_standalone.c` are accounted below (including 19 independent named `ab=11` banks `g_bkt_d_0..2[2048]` and `g_bkt_lo_bp_0..15[2048]`, `g_bkt_ci_off[257]`, `g_pay_{a39,wlo,whi}`, `g_scr.p2.{draw_k_bp,draw_t_bp,v_bp}`, `g_scr.p1.{tmp_ph,tmp_lo}`, `g_w1_b8_0_0..1_7` (16 scalar regs, zero array), `g_r11_r10_union`, `g_s3_union`, `g_ext_{reach,valid,stk_su}`, `g_f6_{vnext,stk_su}`, and `g_r40_out_{m0,m1}`). Scalar structs `g_d3` (`224 B`, 28 `u64` fields) and 32 named `g_w1c_*` caps (`264 B`, 32 `w1_cap_t`) have zero array indexing.

### A.1 Disjoint Static Bank Map (`proof.md` C99 Fence Lines)
| Bank | C Array & Fence Line | Elem x Count | Bytes | Bank Words (width) | `2^ab` Bound | Index->Word / Lane Mapping & OOB Proof |
|---|---|---:|---:|---:|---:|---|
| `B0` | `g_s3_union[16]` (L1182) | `blk8_u32_t x 16` | 512 | `16 (256b)` | `2^4 = 16` | `(idx>>3)&15u` in `[0,15]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B1` | `g_r11_r10_union[32]` (L1181) | `blk8_u32_t x 32` | 1,024 | `32 (256b)` | `2^5 = 32` | `(idx>>3)&31u` in `[0,31]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B2` | `g_ext_reach[32]`, `g_ext_valid[32]` (L1183-L1184) | `u64 x 32` ea | 256 ea | `32 (64b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 64-bit word (1 lane/word) |
| `B3` | `g_f6_vnext[32]` (L1186) | `u32 x 32` | 128 | `32 (32b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 32-bit word |
| `B4` | `g_ext_stk_su[32]`, `g_f6_stk_su[32]` (L1185-L1187) | `u8 x 32` ea | 32 ea | `32 (8b)` | `2^5 = 32` | `sp in [0,31]` guarded; direct 8-bit word |
| `B5` | `g_pay_a39[61696]` (L1124) | `u32 x 61,696` | 246,784 | `7,712 (256b)` | `2^13 = 8,192` | `idx in [0,61695] -> word=idx>>3 in [0,7711] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B6` | `g_pay_wlo[61696]` (L1125) | `u32 x 61,696` | 246,784 | `7,712 (256b)` | `2^13 = 8,192` | `idx in [0,61695] -> word=idx>>3 in [0,7711] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B7` | `g_pay_whi[52056]` (L1126) | `u32 x 52,056` | 208,224 | `6,507 (256b)` | `2^13 = 8,192` | `bp=(idx&31)*27`, `wi=(idx>>5)*27+(bp>>5)`, `sh=bp&31`; max `idx=61695 -> wi=52055, sh=5` (0 OOB); `wi>>3 <= 6506 < 8192` |
| `B8` | `g_bkt_lo_bp_0..15[2048]` (L1131-L1146) | `u32 x 2,048 x 16` (32,768) | 131,072 | `2,048 (32b) x 16` | `2^11 = 2,048` | 16 independent named banks (0 plane index!); P1 `p1_ef_u_{r,w}32_ab11`; P2 fixed `wi=p*8+tw` (`p=0..255, tw=0..7`) |
| `B9` | `g_bkt_d_0..2[2048]` (L1128-L1130) | `u32 x 2,048 x 3` (6,144) | 24,576 | `2,048 (32b) x 3` | `2^11 = 2,048` | 3 independent named banks (0 plane index!); P1 `p1_ef_u_{r,w}32_ab11`; P2 fixed `wi=p*8+tw` |
| `B10` | `g_scr.p2.v_bp[512]` (L1167) | `u32 x 512` | 2,048 | `512 (32b)` | `2^9 = 512` | `Butterfly-OrOffCompact` oblivious fixed-schedule scratch (`c4[4]/zw[4]` local regs, 0 data-dep addr!) |
| `B11` | `g_bkt_ci_off[257]` (L1147) | `u16 x 257` | 514 | `257 (16b)` | `2^9 = 512` | `p in [0,256]`; P1 `p1_ef_ci_off_{r,w}16_ab9`; P2 reads at fixed `p=0..255` (`DC-8`) |
| `B12` | `g_scr.p2.draw_k_bp[27][512]`, `draw_t_bp[13][400]` (L1165-L1166) | `u32` planes | 55,296 / 20,800 | 13,824 / 5,200 (32b) | `2^14 / 2^13` | Fixed-schedule writes (`DC-4`), `Butterfly-OrOffCompact k=8` (`DC-5`), fixed 400w `draw_t_bp13` scan (`DC-7`) |
| `B13` | `g_r40_out_m0[128]`, `g_r40_out_m1[128]` (L1288) | `u8 x 128` ea | 128 ea | `128 (8b)` | `2^7 = 128` | `4*wi+0..3` in `[0,127]`; explicit `p1_out_m0m1_w8_ab7` (`write_gates(128,8)=3,326 g`) |
| `B14` | *(deleted: `g_s0_inv_C` removed in `v5.4`)* | — | 0 | — | — | Closed-form `r40_v4_c28z.h` (`0` reads, `p2_mem_r32_ab5` deleted) |
| `B15` | `g_w1_b8_0_0..1_7` (L1178) | `16` scalar `u32` | 64 | scalar regs | — | Zero array; `w1_b8_push`/`w1_flush_b8_v49` `480g` scalar muxes billed in `DC-9` |
| `B16` | `g_scr.p1.tmp_ph[512]`, `tmp_lo[512]` (L1170) | `u32 x 512` ea | 2,048 ea (union) | `512 (32b)` | `2^9 = 512` | `p1_ef_insert_core` sorted buffer; explicit `p1_ef_tmp_{r,w}32_ab9` |
| `BSS-SC` | `d3_bkt_t g_d3` (28 `u64`) + 33 `g_w1c_*` (`w1_cap_t`) | scalars | 224 / 256 | — | scalar fields | Zero arrays, zero loops, zero pointer mux; `run_sw_batch_p2` `lb0..15` are 16 scalar `u32` regs |

### A.2 Packed-Lane Read/Write Merge, Aliasing & Comment-Accuracy Notes
- **Separate-bank independence:** `B5..B7` are distinct static arrays (`701,792 B`), each inside `2^13=8,192` 256b words (`ab=13`); `B8` (`16` named `g_bkt_lo_bp_0..15[2048]`) and `B9` (`3` named `g_bkt_d_0..2[2048]`) are 19 independent `ab=11` banks (`0` plane index). Zero `w1_pb_t*` exist in `r40_v54_0ptr_c28z_standalone.c`: P1 uses single `84 B` global `g_w1_pb` (`0` `m1/p09/m2` arrays, `0` `const u32 *buf` arg, `0` `on_eq12` fn ptr); `g_w1_b8_0_0..1_7` are 16 scalar registers (explicit `480g` muxes in `DC-9`).
- **Read alignment & lane select:** For `B5/B6/B7` (`u32` lanes in 256b words), `word = idx >> 3` drives `read_gates(8192,256) = 6,290,688 g` and `lane = idx & 7` drives an `8:1` 32-bit mux (`7*32*3 = 672 g`). For `B7` (`rd_core_wlo`), dual words `wi, wi+1` are read whenever `sh > 5` plus 27-bit barrel shift/mask (`600 g`), billed in `Table DC-10`.
- **Write masked-merge & control:** Each 256-bit write pays `write_gates(2^ab,256) = 2*(2^ab-1) + 3*256*2^ab`, modeling the full `1:2^ab` decoder and per-word 256b mux; P1 direct `u32` muxes (`672 g`) for the 19 independent `ab=11` banks `g_bkt_d_0..2`/`g_bkt_lo_bp_0..15`, plus `8`-lane masked write-merges (`808 g`) for `g_pay_a39`, `g_pay_wlo`, and `g_pay_whi` (`2x` `wi/wi+1` straddle) are itemized directly in `Table DC-11`; P2 `8:1` payload read muxes (`672 g`) are itemized in `Table DC-10`.

### Table B-MEM: Exact Per-Call `loop_cap × accesses/iter` Factorizations for `mem_*` Rows
| Per-Call Integer | Exact Factorization (`loop_cap × accesses/iter`) | C Site |
|---:|---|---|
| `486` | `2 * MC + 4 = 2 * 241 + 4` | `r5` (`g_pay_whi`/core scan) |
| `207692544` | `64 * 3245196` | `r5` (`ab=5` `r32/r8` loop cap) |
| `4194368` | `2^22 + 64` | `ext11/eq10` (`ab=5` `r64` loop cap) |
| `4194304` | `2^22` | `ext11/eq10` (`ab=5` `r8` loop cap) |
| `8388608` | `2 * 2^22 = 2^23` | `ext11/eq10` (`ab=5` `w8` loop cap) |
| `415385089` | `2 * 207692544 + 1` | `r5` (`ab=5` `w8` loop cap) |
| `1903167360` | `M * (M - 1) / 2 = 61696 * 61695 / 2` | `p1_ef_insert_core` worst shifts |
| `9377792` | `M * EF_GLOBAL_BYTES = 61696 * 0` | `p1_ef_insert_core` byte shifts |
- **Oblivious schedule disclosure:** Every `v_bp`, `draw_k_bp`, `draw_t_bp` index in `OrOffCompact` and `draw_t_bp13` scan is a compile-time fixed oblivious schedule; `g_bkt_d_0..2[wi]`, `g_bkt_lo_bp_0..15[wi]`, and `g_bkt_ci_off[p]` are read at compile-time fixed `wi=p*8+tw` (`p=0..255, tw=0..7`; zero plane variable, zero `idx_c`, zero `u8*` aliasing).
- **Zero `check_hit_v50` EF scan:** `run_sw_batch_p2` already holds `(gidx=idx_c, k32=(p<<24)|(h<<16)|lo16)` in registers on Stage-2 hit; `p2_mem_r256_ab13` covers `g_pay_{{a39,wlo,whi}}` random reads only.

## Appendix B: Source Census & Exact Per-Category Breakdown
### Table SC-1: Per-Function, Per-Op-Kind Source Census (Embedded C99 Fence)
| C Function | `proof.md` Lines | `add` | `sub` | `and` | `or` | `xor` | `eq` | `cmp` | `sel` | Role / Cap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `phase1_run_window` | L3617-L3646 | 5 | 0 | 10 | 3 | 0 | 0 | 10 | 10 | P1 win loop |
| `w1_on_eq12_cb` | L3581-L3615 | 4 | 15 | 1 | 0 | 0 | 1 | 8 | 1 | P1 f13 cb (<=1.2e6) |
| `close_f12_inner` | L2623-L2696 | 18 | 43 | 17 | 0 | 0 | 12 | 9 | 3 | f12 close (<=1e9) |
| `extract_f12_bitslice_direct` | L2319-L2353 | 7 | 0 | 24 | 16 | 15 | 0 | 11 | 1 | 912-ch f12 ext |
| `bitwave_lsb_exists_full` | L2355-L2359 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | LSB check |
| `extract_lsbeq_fiber` | L2364-L2397 | 21 | 9 | 103 | 7 | 6 | 7 | 10 | 2 | LSB DFS |
| `scan_ch_s0_all` | L2419-L2442 | 20 | 17 | 67 | 19 | 8 | 3 | 13 | 2 | s3 CH/s0 |
| `cheq2_exists` | L2466-L2470 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | CH-eq2 chk |
| `solve_cheq2_f6` | L2562-L2597 | 17 | 21 | 71 | 4 | 2 | 6 | 11 | 1 | f6 solver |
| `p1_ef_reset` | L1366-L1374 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | EF reset |
| `p1_ef_insert_core` | L1380-L1428 | 26 | 10 | 4 | 0 | 0 | 6 | 17 | 0 | EF ins (<=61696) |
| `confirm_full_collision` | L2526-L2557 | 48 | 7 | 17 | 0 | 4 | 9 | 4 | 5 | 40R conf (<=P2S_R5) |
| `verify_phase1_core` | L2471-L2513 | 27 | 15 | 34 | 35 | 30 | 9 | 5 | 4 | P1 verify |
| `run_subwindow_p2` | L5254-L5276 | 13 | 0 | 8 | 2 | 4 | 0 | 2 | 0 | P2 sw (2^45) |
| `run_sw_batch_p2` | L5188-L5252 | 10 | 11 | 43 | 22 | 13 | 4 | 9 | 0 | P2 4 batch |
| `r40_v51_bfly_partition_k8` | L5035-L5086 | 23 | 11 | 3 | 7 | 1 | 10 | 18 | 13 | k=8 OrOffCompact |
| `v51_bfly_oc_split_nw4` | L4994-L5034 | 14 | 10 | 23 | 7 | 0 | 10 | 11 | 14 | OC L0..L7 split |
| `check_hit_v50` | L5112-L5157 | 6 | 2 | 15 | 3 | 0 | 2 | 11 | 14 | hit ver (<=1 comp) |
| `reconstruct_and_confirm_core` | L5088-L5093 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | recon (<=P2S_G1) |

### B.2 Phase-1 Per-Window Categories (`p1_*`, 12 rows)
Sources: Table SC-1 (`phase1_run_window` (L3617-L3646), `w1_on_eq12_cb` (L3581-L3615), `close_f12_inner` (L2623-L2696)). `P1_MULT = P1_G_WIN + N_P2_SUP * P2S_G1_CAP = 576236415233307648`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_int32_add`|`(1*12583052+4194304*349+1200000*72+5000000*84)=1982795148*(511336415233307648+1*64900000000000000)`=`1142558768225515692445691904`|i32.add=154|`175954050306729416636636553216`|
|`p1_int32_and`|`(4194304*6+1200000*64+5000000*1657)=8386965824*(511336415233307648+1*64900000000000000)`=`4832875121106024230253821952`|i32.and=32|`154652003875392775368122302464`|
|`p1_int32_equal`|`(1*136+4194304*4+5000000*34)=186777352*(511336415233307648+1*64900000000000000)`=`107627911763249664694788096`|i32.equal=63|`6780558441084728875771650048`|
|`p1_int32_or`|`(4194304*324+1200000*32+5000000*640)=4597354496*(511336415233307648+1*64900000000000000)`=`2649163074331769804483985408`|i32.or=32|`84773218378616633743487533056`|
|`p1_int32_select`|`(4194304*12+1200000*32+5000000*423)=2203731648*(511336415233307648+1*64900000000000000)`=`1269870424979709367618043904`|i32.select=96|`121907560798052099291332214784`|
|`p1_int32_subtract`|`(1200000*24+5000000*42)=238800000*(511336415233307648+1*64900000000000000)`=`137605255957713866342400000`|i32.subtract=154|`21191209417487935416729600000`|
|`p1_int32_ucompare`|`(1*25166112+4194304*15+1200000*24+5000000*74)=486880672*(511336415233307648+1*64900000000000000)`=`280558373079663864440979456`|i32.unsigned_compare=125|`35069796634957983055122432000`|
|`p1_int32_xor`|`(4194304*320+1200000*64+5000000*798)=5408977280*(511336415233307648+1*64900000000000000)`=`3116849677905606967282237440`|i32.xor=32|`99739189692979422953031598080`|
|`p1_int64_add`|`(1*2)=2*(511336415233307648+1*64900000000000000)`=`1152472830466615296`|i64.add=314|`361876468766517202944`|
|`p1_int64_and`|`(1*2)=2*(511336415233307648+1*64900000000000000)`=`1152472830466615296`|i64.and=64|`73758261149863378944`|
|`p1_int64_equal`|`(1*2)=2*(511336415233307648+1*64900000000000000)`=`1152472830466615296`|i64.equal=127|`146364049469260142592`|
|`p1_int64_ucompare`|`(1*3)=3*(511336415233307648+1*64900000000000000)`=`1728709245699922944`|i64.unsigned_compare=253|`437363439162080504832`|

### B.3 Phase-1 Super-Window Categories (`p1s_*`, 26 rows)
Sources: Table SC-1 (`extract_f12_bitslice_direct` (L2319-L2353), `extract_lsbeq_fiber` (L2364-L2397), `scan_ch_s0_all` (L2419-L2442), `solve_cheq2_f6` (L2562-L2597)); Banks `B0..B8`. `N_P1_SUP = 29067`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1s_int32_add`|`(165e18*7496+400e15*75497536+120e15*80+8e15*75498304+300e15*715980808+20e15*1324+20e15*2211384072)=291061800752000000000000000*29067`=`8460293362458384000000000000000`|i32.add=154|`1302885177818591136000000000000000`|
|`p1s_int32_and`|`(165e18*7296+400e15*171970240+120e15*1655+8e15*171971584+300e15*1289912388+20e15*2451+20e15*4636678384)=551075240372000000000000000*29067`=`16018104011892924000000000000000`|i32.and=32|`512579328380573568000000000000000`|
|`p1s_int32_equal`|`(165e18*7296+400e15*58720768+120e15*34+8e15*58721024+300e15*219496704+20e15*292+20e15*656908055)=104149097612000000000000000*29067`=`3027301820288004000000000000000`|i32.equal=63|`190720014678144252000000000000000`|
|`p1s_int32_or`|`(165e18*7296+400e15*50332928+120e15*640+8e15*50332928+300e15*398098432+20e15*516+20e15*1246278464)=166094860624000000000000000*29067`=`4827879313757808000000000000000`|i32.or=32|`154492138040249856000000000000000`|
|`p1s_int32_select`|`(165e18*7296+400e15*25167168+120e15*423+8e15*25167616+300e15*455606528+20e15*1543+20e15*1039626387)=168946615888000000000000000*29067`=`4910771284016496000000000000000`|i32.select=96|`471434043265583616000000000000000`|
|`p1s_int32_subtract`|`(400e15*50331648+120e15*30+8e15*50333440+300e15*550830080+20e15*786+20e15*1313317244)=212050714920000000000000000*29067`=`6163678130579640000000000000000`|i32.subtract=154|`949206432109264560000000000000000`|
|`p1s_int32_ucompare`|`(165e18*11000+400e15*25165894+120e15*74+8e15*25166154+300e15*396787724+20e15*40+20e15*830874440)=147736502512000000000000000*29067`=`4294256918516304000000000000000`|i32.unsigned_compare=125|`536782114814538000000000000000000`|
|`p1s_int32_xor`|`(165e18*7296+400e15*41944448+120e15*792+8e15*41945856+300e15*522158080+20e15*526+20e15*965093128)=194266578168000000000000000*29067`=`5646746627609256000000000000000`|i32.xor=32|`180695892083496192000000000000000`|
|`p1s_int64_add`|`(165e18*1+400e15*1+120e15*1+8e15*1+300e15*41943041+20e15*1+20e15*1+165e18*1)=12583242868000000000000000*29067`=`365757120444156000000000000000`|i64.add=314|`114847735819464984000000000000000`|
|`p1s_int64_and`|`(400e15*800+120e15*256+8e15*800+300e15*41943040+20e15*2)=12583269160000000000000000*29067`=`365757884673720000000000000000`|i64.and=64|`23408504619118080000000000000000`|
|`p1s_int64_equal`|`(400e15*4194369+120e15*32+8e15*4194369)=1711306392000000000000000*29067`=`49742542896264000000000000000`|i64.equal=127|`6317302947825528000000000000000`|
|`p1s_int64_or`|`(400e15*896+120e15*352+8e15*896+300e15*43778048)=13133822208000000000000000*29067`=`381760810119936000000000000000`|i64.or=64|`24432691847675904000000000000000`|
|`p1s_int64_select`|`(400e15*512+120e15*256+8e15*512+165e18*1)=404616000000000000000*29067`=`11760973272000000000000000`|i64.select=192|`2258106868224000000000000000`|
|`p1s_int64_ucompare`|`(165e18*1+400e15*2+120e15*6+8e15*4+300e15*4+20e15*3+20e15*2+165e18*1)=332852000000000000000*29067`=`9675009084000000000000000`|i64.unsigned_compare=253|`2447777298252000000000000000`|
|`p1s_mem_r256_ab13`|`(20e15*486)=9720000000000000000*29067`=`282531240000000000000000`|m256/13r=6290688|`1777315881093120000000000000000`|
|`p1s_mem_r256_ab4`|`(300e15*64+20e15*1)=19220000000000000000*29067`=`558667740000000000000000`|m256/4r=11520|`6435852364800000000000000000`|
|`p1s_mem_r256_ab5`|`(165e18*64+400e15*128+120e15*1+8e15*128)=10612344000000000000000*29067`=`308469003048000000000000000`|m256/5r=23808|`7344030024566784000000000000000`|
|`p1s_mem_r32_ab5`|`(20e15*207692544)=4153850880000000000000000*29067`=`120739983528960000000000000000`|m32/5r=2976|`359322190982184960000000000000000`|
|`p1s_mem_r64_ab5`|`(400e15*4194368+8e15*4194368+20e15*32)=1711302784000000000000000*29067`=`49742438022528000000000000000`|m64/5r=5952|`296066991110086656000000000000000`|
|`p1s_mem_r8_ab5`|`(400e15*4194304+8e15*4194304+20e15*207692544)=5865126912000000000000000*29067`=`170481643951104000000000000000`|m8/5r=744|`126838343099621376000000000000000`|
|`p1s_mem_w256_ab13`|`(20e15*6)=120000000000000000*29067`=`3488040000000000000000`|m256/13w=6307838|`22001991257520000000000000000`|
|`p1s_mem_w256_ab4`|`(300e15*32)=9600000000000000000*29067`=`279043200000000000000000`|m256/4w=12318|`3437254137600000000000000000`|
|`p1s_mem_w256_ab5`|`(165e18*32+400e15*64+8e15*64)=5306112000000000000000*29067`=`154232757504000000000000000`|m256/5w=24638|`3799986679383552000000000000000`|
|`p1s_mem_w32_ab5`|`(20e15*32)=640000000000000000*29067`=`18602880000000000000000`|m32/5w=3134|`58301425920000000000000000`|
|`p1s_mem_w64_ab5`|`(400e15*64+8e15*64+20e15*32)=26752000000000000000*29067`=`777600384000000000000000`|m64/5w=6206|`4825787983104000000000000000`|
|`p1s_mem_w8_ab5`|`(400e15*8388608+8e15*8388608+20e15*415385089)=11730253844000000000000000*29067`=`340963288483548000000000000000`|m8/5w=830|`282999529441344840000000000000000`|

### B.4 Phase-2 Super-Macro Categories (`p2s_*`, 26 rows)
Sources: Table SC-1 recon branches; Banks `B0..B8`. `N_P2_SUP = 1`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_int32_add`|`(435853e18*7496+435853e18*84+4359e18*75497536+2180e18*80+436e18*75498304+10897e18*715980808+682e18*1324+685e18*2211384072)=9682156817172000000000000000000*1`=`9682156817172000000000000000000`|i32.add=154|`1491052149844488000000000000000000`|
|`p2s_int32_and`|`(435853e18*7296+435853e18*1657+4359e18*171970240+2180e18*1655+436e18*171971584+10897e18*1289912388+682e18*2451+685e18*4636678384)=18060805343251000000000000000000*1`=`18060805343251000000000000000000`|i32.and=32|`577945770984032000000000000000000`|
|`p2s_int32_equal`|`(435853e18*7296+435853e18*34+4359e18*58720768+2180e18*34+436e18*58721024+10897e18*219496704+682e18*292+685e18*656908055)=3126598871093000000000000000000*1`=`3126598871093000000000000000000`|i32.equal=63|`196975728878859000000000000000000`|
|`p2s_int32_or`|`(435853e18*7296+435853e18*640+4359e18*50332928+2180e18*640+436e18*50332928+10897e18*398098432+682e18*516+685e18*1246278464)=5436586427624000000000000000000*1`=`5436586427624000000000000000000`|i32.or=32|`173970765683968000000000000000000`|
|`p2s_int32_select`|`(435853e18*7296+435853e18*423+4359e18*25167168+2180e18*423+436e18*25167616+10897e18*455606528+682e18*1543+685e18*1039626387)=5800931500372000000000000000000*1`=`5800931500372000000000000000000`|i32.select=96|`556889424035712000000000000000000`|
|`p2s_int32_subtract`|`(435853e18*42+4359e18*50331648+2180e18*30+436e18*50333440+10897e18*550830080+682e18*786+685e18*1313317244)=7143377634650000000000000000000*1`=`7143377634650000000000000000000`|i32.subtract=154|`1100080155736100000000000000000000`|
|`p2s_int32_ucompare`|`(435853e18*11000+435853e18*74+4359e18*25165894+2180e18*74+436e18*25166154+10897e18*396787724+682e18*40+685e18*830874440)=5018442219640000000000000000000*1`=`5018442219640000000000000000000`|i32.unsigned_compare=125|`627305277455000000000000000000000`|
|`p2s_int32_xor`|`(435853e18*7296+435853e18*798+4359e18*41944448+2180e18*792+436e18*41945856+10897e18*522158080+682e18*526+685e18*965093128)=6555699511962000000000000000000*1`=`6555699511962000000000000000000`|i32.xor=32|`209782384382784000000000000000000`|
|`p2s_int64_add`|`(435853e18*1+435853e18*1+4359e18*1+2180e18*1+436e18*1+10897e18*41943041+682e18*1+685e18*1+455092e18*1)=457054652917000000000000000000*1`=`457054652917000000000000000000`|i64.add=314|`143515161015938000000000000000000`|
|`p2s_int64_and`|`(4359e18*800+2180e18*256+436e18*800+10897e18*41943040+685e18*2)=457057702330000000000000000000*1`=`457057702330000000000000000000`|i64.and=64|`29251692949120000000000000000000`|
|`p2s_int64_equal`|`(4359e18*4194369+2180e18*32+436e18*4194369)=20112069115000000000000000000*1`=`20112069115000000000000000000`|i64.equal=127|`2554232777605000000000000000000`|
|`p2s_int64_or`|`(4359e18*896+2180e18*352+436e18*896+10897e18*43778048)=477054452736000000000000000000*1`=`477054452736000000000000000000`|i64.or=64|`30531484975104000000000000000000`|
|`p2s_int64_select`|`(4359e18*512+2180e18*256+436e18*512+455092e18*1)=3468212000000000000000000*1`=`3468212000000000000000000`|i64.select=192|`665896704000000000000000000`|
|`p2s_int64_ucompare`|`(435853e18*1+435853e18*2+4359e18*2+2180e18*6+436e18*4+10897e18*4+682e18*3+685e18*2+455092e18*1)=1833197000000000000000000*1`=`1833197000000000000000000`|i64.unsigned_compare=253|`463798841000000000000000000`|
|`p2s_mem_r256_ab13`|`(685e18*486)=332910000000000000000000*1`=`332910000000000000000000`|m256/13r=6290688|`2094232942080000000000000000000`|
|`p2s_mem_r256_ab4`|`(10897e18*64+682e18*1)=698090000000000000000000*1`=`698090000000000000000000`|m256/4r=11520|`8041996800000000000000000000`|
|`p2s_mem_r256_ab5`|`(435853e18*64+435853e18*1+4359e18*128+2180e18*1+436e18*128)=28946385000000000000000000*1`=`28946385000000000000000000`|m256/5r=23808|`689155534080000000000000000000`|
|`p2s_mem_r32_ab5`|`(685e18*207692544)=142269392640000000000000000000*1`=`142269392640000000000000000000`|m32/5r=2976|`423393712496640000000000000000000`|
|`p2s_mem_r64_ab5`|`(4359e18*4194368+436e18*4194368+685e18*32)=20112016480000000000000000000*1`=`20112016480000000000000000000`|m64/5r=5952|`119706722088960000000000000000000`|
|`p2s_mem_r8_ab5`|`(4359e18*4194304+436e18*4194304+685e18*207692544)=162381080320000000000000000000*1`=`162381080320000000000000000000`|m8/5r=744|`120811523758080000000000000000000`|
|`p2s_mem_w256_ab13`|`(685e18*6)=4110000000000000000000*1`=`4110000000000000000000`|m256/13w=6307838|`25925214180000000000000000000`|
|`p2s_mem_w256_ab4`|`(10897e18*32)=348704000000000000000000*1`=`348704000000000000000000`|m256/4w=12318|`4295335872000000000000000000`|
|`p2s_mem_w256_ab5`|`(435853e18*32+4359e18*64+436e18*64)=14254176000000000000000000*1`=`14254176000000000000000000`|m256/5w=24638|`351194388288000000000000000000`|
|`p2s_mem_w32_ab5`|`(685e18*32)=21920000000000000000000*1`=`21920000000000000000000`|m32/5w=3134|`68697280000000000000000000`|
|`p2s_mem_w64_ab5`|`(4359e18*64+436e18*64+685e18*32)=328800000000000000000000*1`=`328800000000000000000000`|m64/5w=6206|`2040532800000000000000000000`|
|`p2s_mem_w8_ab5`|`(4359e18*8388608+436e18*8388608+685e18*415385089)=324762161325000000000000000000*1`=`324762161325000000000000000000`|m8/5w=830|`269552593899750000000000000000000`|

### B.5 One-Time P1 Tape & Output Store Categories (9 rows)
Sources: Table SC-1 (`p1_ef_reset` (L1366-L1374), `p1_ef_insert_core` (L1380-L1428), `emit_pair_out` (L2515-L2518)); Banks `B5..B9`, `B11`, `B13`, `B16`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_ef_mem_r256_ab13`|`(10*1903167360+3*131072+3)`=`19032066819`|m256/13r=6290688|`119724794353481472`|
|`p1_ef_mem_w256_ab13`|`(5*1903167360+5*61696)`=`9516145280`|m256/13w=6307838|`60026302810704640`|
|`p1_ef_u_r32_ab11`|`(2*19*131072*256)`=`1275068416`|m32/11r=196512|`250566244564992`|
|`p1_ef_u_w32_ab11`|`(2048*19+19*131072*264)`=`657496064`|m32/11w=200702|`131960775036928`|
|`p1_ef_tmp_r32_ab9`|`(6*131072*256)`=`201326592`|m32/9r=49056|`9876277297152`|
|`p1_ef_tmp_w32_ab9`|`(4*131072*256)`=`134217728`|m32/9w=50174|`6734240284672`|
|`p1_ef_ci_off_r16_ab9`|`(131072*257)`=`33685504`|m16/9r=24528|`826238042112`|
|`p1_ef_ci_off_w16_ab9`|`(257+61696*257)`=`15856129`|m16/9w=25598|`405885190142`|
|`p1_out_m0m1_w8_ab7`|`(256*256*1*685000000000000000000)`=`44892160000000000000000000`|m8/7w=3326|`149311324160000000000000000000`|

### B.6 Phase-2 Per-Macro Categories (`p2_*`, 12 rows)
Sources: Table SC-1 (`run_subwindow_p2` (L5254-L5276), `run_sw_batch_p2` (L5188-L5252), `r40_v51_bfly_partition_k8` (L5035-L5086)). Hot `C=256` and `OrOffCompact` loop ops are priced directly in `DC-5`/`DC-6`/`DC-7`/`DC-8`/`DC-10`, leaving only subwindow/batch shell ops in `B.6`. `R40_G_MACRO = 7274010509312`, `K_MACRO = 35184372088832`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_int32_add`|`(35184372088832*1344)=47287796087390208*7274010509312`=`343971925701879247754961616896`|i32.add=154|`52971676558089404154264089001984`|
|`p2_int32_and`|`(35184372088832*90)=3166593487994880*7274010509312`=`23033834310393699626448322560`|i32.and=32|`737082697932598388046346321920`|
|`p2_int32_equal`|`(35184372088832*48)=1688849860263936*7274010509312`=`12284711632209973134105772032`|i32.equal=63|`773936832829228307448663638016`|
|`p2_int32_or`|`(35184372088832*210)=7388718138654720*7274010509312`=`53745613390918632461712752640`|i32.or=32|`1719859628509396238774808084480`|
|`p2_int32_select`|`(35184372088832*64)=2251799813685248*7274010509312`=`16379615509613297512141029376`|i32.select=96|`1572443088922876561165538820096`|
|`p2_int32_subtract`|`(35184372088832*916)=32228884833370112*7274010509312`=`234433246981340320642518482944`|i32.subtract=154|`36102720035126409378947846373376`|
|`p2_int32_ucompare`|`(35184372088832*120)=4222124650659840*7274010509312`=`30711779080524932835264430080`|i32.unsigned_compare=125|`3838972385065616604408053760000`|
|`p2_int32_xor`|`(35184372088832*240)=8444249301319680*7274010509312`=`61423558161049865670528860160`|i32.xor=32|`1965553861153595701456923525120`|
|`p2_int64_add`|`(35184372088832*1+1*2)=35184372088834*7274010509312+12486400000064900000000000000`=`12742331492402622321648222208`|i64.add=314|`4001092088614423408997541773312`|
|`p2_int64_and`|`(35184372088832*3+1*2)=105553116266498*7274010509312`=`767794477013137868902629376`|i64.and=64|`49138846528840823609768280064`|
|`p2_int64_equal`|`(1*3)=3*7274010509312`=`21822031527936`|i64.equal=127|`2771398004047872`|
|`p2_int64_ucompare`|`(35184372088832*129+1*4)=4538783999459332*7274010509312+12486400000064900000000000000`=`45501562511629231893951299584`|i64.unsigned_compare=253|`11511895315442195669169678794752`|

### B.7 Phase-2 Confirm Categories (`p2s_g1_*`, 10 rows, syntactic `P2S_R5` cap)
Sources: Table SC-1 (`confirm_full_collision` (L2526-L2557), `confirm_emit_if_match` (L2519-L2525)). Multiplier: `N_P2_SUP * P2S_R5 = 685000000000000000000`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_g1_int32_add`|`(310970*256*1*685000000000000000000)`=`54531699200000000000000000000`|i32.add=154|`8397881676800000000000000000000`|
|`p2s_g1_int32_and`|`(1857504*256*1*685000000000000000000)`=`325731901440000000000000000000`|i32.and=32|`10423420846080000000000000000000`|
|`p2s_g1_int32_equal`|`(1500*256*1*685000000000000000000)`=`263040000000000000000000000`|i32.equal=63|`16571520000000000000000000000`|
|`p2s_g1_int32_or`|`(797792*256*1*685000000000000000000)`=`139900805120000000000000000000`|i32.or=32|`4476825763840000000000000000000`|
|`p2s_g1_int32_select`|`(828*256*1*685000000000000000000)`=`145198080000000000000000000`|i32.select=96|`13939015680000000000000000000`|
|`p2s_g1_int32_subtract`|`(400*256*1*685000000000000000000)`=`70144000000000000000000000`|i32.subtract=154|`10802176000000000000000000000`|
|`p2s_g1_int32_ucompare`|`(65908*256*1*685000000000000000000)`=`11557626880000000000000000000`|i32.unsigned_compare=125|`1444703360000000000000000000000`|
|`p2s_g1_int32_xor`|`(13147008*256*1*685000000000000000000)`=`2305459322880000000000000000000`|i32.xor=32|`73774698332160000000000000000000`|
|`p2s_g1_int64_and`|`(2*256*1*685000000000000000000)`=`350720000000000000000000`|i64.and=64|`22446080000000000000000000`|
|`p2s_g1_int64_or`|`(1*256*1*685000000000000000000)`=`175360000000000000000000`|i64.or=64|`11223040000000000000000000`|

### B.8 Phase-2 Addressed-Memory Read Categories (1 row)
Sources: Table SC-1 (`check_hit_v50` (L5112-L5157), `reconstruct_and_confirm_core` (L5088-L5093)); Banks `B5..B7` (`g_bkt_d_0..2`, `g_bkt_lo_bp_0..15`, `g_bkt_ci_off` are fixed-address `wi=p*8+tw` in `DC-8`). (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_mem_r256_ab13`|`1*192200000000000000000000000+4*1*64900000000000000`=`192200000259600000000000000`|m256/13r=6290688|`1209070235233062604800000000000000`|

## Appendix C: Complete Per-Function, Per-Primitive Decomposition Tables (`DC-1..DC-16` & `TC`)
Every `direct_gate_components` entry cites its own `### DC-k:` heading directly followed by a multi-row primitive/function decomposition table whose integer products sum exactly to the ledger literal.

### DC-1: `p1_bool_kreyvium`
Exact 32-bit state op count of `bitrev32_c` (L1441-L1444) (x7), init masks/ORs inside `krey32_init_val` (L1450-L1454), and `krey32_step` inside `krey32_init_val` and `phase1_run_window` (L3617-L3646) (`P1_MULT = 576236415233307648`).
|Sub-step / Primitive|and/or|xor|g/unit|Units/win|Subtotal (g/win)|
|---|---:|---:|---:|---:|---:|
|`bitrev32_c` x7 (`8 AND32 + 5 OR32` ea; full `caps-v7`)|56a+35o|0|416|8388608*7|24427626496|
|`krey32_init_val` masks/ORs (`rk2&,rv2&,c0|,c1|`)|2a+2o|0|128|8388608*1|1073741824|
|`krey32_init_val` (36 rounds, `z` unused: `t1+t2+t3+n1+n2+n3`)|96a|352|448|8388608*36|135291469824|
|`krey32_step` output (4 calls/o)|96*and1+0|416*xor1+0|512|549755813888*4|1125899906842624|
|**Exact Total (`P1_MULT * B_KREY_WIN`)**|-|-|1126060699680768|576236415233307648|648877180919155970114474332913664|

### DC-2: `p1_bool_eq13_bs`
Every unit of `w1_run_outer_128x512` is bounded by 32 per-block (`2^32`-o) `LFSR9` caps `P1_W1_CAP_*_HI` (`g_w1_blk_stop` abort) + exact syntactic chk/upd split (`b=0..31`, 0 measured averages!), plus `eq12_bw6_u8` (`1,906 g/leaf`, 0 loops), `w1_on_eq12_cb` (L3581-L3615), `extract_f12_bitslice_direct` (L2319-L2353).
|Function / Unit|Cap / Syntactic Basis|g/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|`w1_build_oc`|exact 1/o strashed 1b=14069|549755813888*14069|576236415233307648|4456908935320813793208335132000256|
|`w1_make_p_blk_0`+8 `PB_*`+`c25`+24b `pk11`+`pbd_m/m2d`|pb0+lo_skip(384/444)+592*B11+pbd(723/642/433/303)+m2d(B16+4*PB_P2)|73442654817404160|576236415233307648|42320332137198185822810834035015680|
|`b=0..11` (un-CSE'd LIT-AST `w1_eq_hi_uni`)|pair_fix1/0 (76g) + LFSR9 LO_B* caps|3374204827680896|576236415233307648|1944339694165760067244315140292608|
|`b=12` (8*B11 pair_fix1 LIT-AST)|pcost_l(3,0,8*B11,B13/2)|4866439789092224|576236415233307648|2804219819015236883463682836529152|
|`b=13..31` (un-CSE'd LIT-AST `w1_eq_hi_uni`)|16x LFSR9 B11..B30 caps (b13=76g/pair)|51258678138483840|576236415233307648|29537116940117843133112282996408320|
|`eq12_bw6_u8` `b=0..5`|branchless 8-lane=1906 * CAP_F13_WIN|2144250000000000|576236415233307648|1235594933364019924224000000000000|
|`pk4` `b=6..11` (`+663 pack8->s4`)|14163 * CAP_PK6_WIN|1444626000000000|576236415233307648|832446107592832294299648000000000|
|`pk4` `b=12..31` (`CAP_PK12`)|22223 * CAP_PK12_WIN|106670400000000|576236415233307648|61467368907503020135219200000000|
|`w1_eq12_check_full` (`s.ovf` cap)|229200 * CAP_PK4_OVF_WIN|4584000000000|576236415233307648|2641467727429482258432000000000|
|`w1_on_eq12_cb` setup (`CAP_EQ12`)|4821 * CAP_EQ12_WIN|5785200000|576236415233307648|3333642909407731405209600000|
|`extract_f12_bitslice_direct` `P1`|32*bw(4032)+7296*add1(47)|471936|29067*165000000000000000000|2263431012480000000000000000000|
|`extract_f12_bitslice_direct` `P2`|32*bw(4032)+7296*add1(47)|471936|1*435853000000000000000000|205694721408000000000000000000|
|**Exact Total (`p1_bool_eq13_bs`)**|12 program-capped rows (K=0, 0 seen cache)|<=255891 g/o + pk4/eq12 caps|576236415233307648|83197539862786421828488154549846016|

### DC-3: `p1_bool_p1_caps_inc`
Phase-1 loop counters and 32 named scalar `g_w1c_*` LFSR9 guards (`0x108u`, period `511`, `10g`+`1g` flag = `11g` fast-path, 0 cap array, 0 reset loop).
|Counter / Guard|Primitive g|Count/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|outer `idx`+`pair` `add`|30|549755813888|576236415233307648|9503679583454717022976050462720|
|Kreyvium init `add`|2*add15=30|8388608|576236415233307648|145014642081523392074219520|
|32x `W1_CAP_VOID` fast-path (`LFSR9`+1b)|11 g/call|983154953811968|576236415233307648|6231826548238242537389527771643904|
|32x `w1_cap_slow` (`l==1`)|574 g/511|1923982297088|576236415233307648|636375811899795626483114915659776|
|`w1_caps_reset_blk` (`128*32` pairs)|237568|1|576236415233307648|136895332694146431320064|
|`g_win_f13/f12` caps|567/279|1125000000000/5000000|576236415233307648|367567607216745366432168960000000|
|`g_win_pk6/pk12/eq12` caps|567|102000000000+4800000000+1200000|576236415233307648|34894733937559009351752499200000|
|`g_win_pk4_ovf` cap|567|20000000|576236415233307648|6534520948745708728320000000|
|**Exact Total (`p1_bool_p1_caps_inc`)**|-|12634007272172608|576236415233307648|7280175060548283416605807022505984|

### DC-4: `p2_bool_a3a_q6_32b`
**Table DC-4a** exact `r40_v4_c28z.h` bit-serial 1-bit `fa1`/`ha1`/CSA/Wallace DAG (`verify_r40_v4.c`: `1,075,200` lanes `mm=0`, `CT_GRAY` `min=max=1,852,606`/51,200L, `CT_BODY` `min=max=1,979,066`/64L; all 24 `RW4_NI`/`RW4_CNI` helpers have `K_f==1` live call site -> `0 g` `uframe`; `r40_v4_gen_or_eval` `K_f=2` billed `uframe(2,1184,32)=3,750 g/b`; total `30,960.293 g/l`). Total batch mult = `R40_G_MACRO*K_MACRO*4` = `1023725969350831094508814336` (`0` `g1`-restore).
|Component (`r40_v4_c28z.h`)|g/unit|Units/b|g/batch|Total (g)|
|---|---:|---:|---:|---:|
|`rw4_outer_init+step (Gray8/4)`|463152|1|463152|474140730156776123083946377347072|
|`rw4_body_64L (200x64L, CT_BODY)`|1979066|200|395813200|405204251851854378177036230538035200|
|`rw4_init_b0+r0..15+make_bh (/4)`|5250|1|5250|5374561339091863246171275264000|
|`batch_diff_fb (200x32 XOR1)`|32|200|6400|6551846203845319004856411750400|
|`r40_v4_gen_or_eval (K_f=2 uframe)`|3750|1|3750|3838972385065616604408053760000|
|**Tot (`30,960.293 g/l`)**|-|-|396291752|405694157961939157098975612656156672|

**Table DC-4b (`audit_rw4_detail.c` exact per-primitive/per-round 1-bit `A+X` counts):** `outer_init=4,412` (`724A+3,688X`), `outer_step(b=0/1/16/25)=2,331/2,295/2,182/2,114`, `step_trees(b=26..31)=744/776/743/785/749/720` (`b=31`: `p17=42,p19=44,p26=70,p29=90,p30=70,p31=23,p32=89,p34=70,p37=128,p38=94`), `r16_sflip(b=26..30)=776/670/559/412/265`, `r16_b31=165`, `r17p_6bits=63`, `eval_lane(r17..38)=29,891` (`q=0`; worst-case `q=63` = `29,909`, `add_top_c max=9 @ q=1`; `add3v_r17p=276, add3kc=366, add4k(r21..36)=500/434/473/444/497/514/516/512/516/512/516/516/514/516/512/516, add2_sp(w28)=144, add3_sp(w33/35/36)=257/291/306, add6v=764, add8v=1,073`).

### DC-5: `p2_bool_ce_w_4b`
Exact 2-input `_SynDAG` (`popcnt32=140`, `take_k_ones=745`, `0/1024` errs): 1-line `OrOffCompact k=8` (`C=256, s_leaf=64, 0 tag_bp, 0 mark_bp`). Exhibited C removes all loops/variable shifts/additions/runtime-indexed arrays from split/join & transpose: (a) `r40_v50_apply_sw5` (`K_f=1`) executes pure constant-mask/constant-shift disjoint-support wire routing `v54_pack_st0..3` / `v54_spread_st0..3` (every `|` satisfies `A & B == 0` across all 32 bits: `st=0`: `0x11111111&0x22222222=0`, `0x03030303&0x0C0C0C0C=0`, `0x000F000F&0x00F000F0=0`, `0x000000FF&0x0000FF00=0`; spread: `0x000000FF&0x00FF0000=0`, `0x000F000F&0x0F000F00=0`, `0x03030303&0x30303030=0`, `0x11111111&0x44444444=0`; `st=1..3` are suffixes; `st=4` is raw 16b slice; `0` OR1/ADD/loop/varshift) + literal `u16` `v54_cswap16` (`16 XOR1+16 AND1+16 XOR1+16 XOR1 = 64 g/stage = 4.000 g/pair`); (b) `v54_tr_blk4` + `v54_tr_sw4_st2..4` + `v54_tr_ld_st4_v` (all `K_f=1`, named scalar `g_tr.a0..b3`, ZERO `tile[32]`/`masks[5]`/`a[i]/a[j]`/loops/varshifts) execute `V54_TR_SW` billed at full 32-bit literal `128 g/swap` (`432x80x128 = 4,423,680 g/b`, `0` partial-word discount) + `98,496 g/b` transpose `uframe` + `301,056 g/b` `r40_v50_apply_sw5` `uframe` (+ `248,832 g/b` extra `v_bp` wb in `DC-10`). Total batch mult = `R40_G_MACRO*K_MACRO*4` = `1023725969350831094508814336` (`0` `g1`-restore).
|Level (`nb x m`)|prep g/blk|key_sw g/blk|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`BFLY` S0 (128x128, Lm=7, kb=27)|6845|48384|1023725969350831094508814336|7237038279843462466384295291256832|
|`BFLY` S1 (128x128, Lm=7, kb=26)|6845|46592|1023725969350831094508814336|7002220111897646233250241494122496|
|`BFLY` S2 (128x128, Lm=7, kb=25)|6845|44800|1023725969350831094508814336|6767401943951830000116187696988160|
|`BFLY` S3 (128x128, Lm=7, kb=24)|6845|43008|1023725969350831094508814336|6532583776006013766982133899853824|
|`BFLY` S4 (128x128, Lm=7, kb=23)|6845|41216|1023725969350831094508814336|6297765608060197533848080102719488|
|`BFLY` S5 (128x128, Lm=7, kb=22)|6845|39424|1023725969350831094508814336|6062947440114381300714026305585152|
|`BFLY` S6 (128x128, Lm=7, kb=21)|6845|37632|1023725969350831094508814336|5828129272168565067579972508450816|
|`BFLY` S7 (128x128, Lm=7, kb=20)|6845|35840|1023725969350831094508814336|5593311104222748834445918711316480|
|`v54_tr_blk4+st2..4` (432x80x128 full 32b)|4423680|0|1023725969350831094508814336|4528636096097884496156751801876480|
|`v51_bfly_oc_split_nw4+cswap` uframe|3072|0|1023725969350831094508814336|3144886177845753122331077640192|
|`v54_tr_*` K_f=1 uframe (432x76x3)|98496|0|1023725969350831094508814336|100832913077179459484740176838656|
|`r40_v50_apply_sw5` K_f=1 uframe (100352x3)|301056|0|1023725969350831094508814336|308198845428883805988445608738816|
|**Exact Total (`p2_bool_ce_w_4b`)**|11835584|43122688|1023725969350831094508814336|56262210277046638718073124675387392|

### DC-6: `p2_bool_oe_ctrl15`
`LFSR15_200=0x2E66` (`30g/it`), `OrOffCompact` `s4/s5/s6` (`word_sw_masks=447/w`, `mask_ge_zr=172/w`), `C=256` loop (`add8+ucmp8=71`), `check_hit_v50` 4x scan (`110` iters). Rows 1-2 include all `<=0` `g1` false-alarm restoration ticks (`tot_p2_bat=1023725969350831094508814336`).
|Loop|Iters/unit|g/it|Units|Sub|
|---|---:|---:|---:|---:|
|LFSR15 `bl` (200, incl. g1 restore)|200|30|1023725969350831094508814336|6142355816104986567052886016000|
|`OrOffCompact` s4/s5/s6 (incl. g1 restore)|L0..L7|4085760|1023725969350831094508814336|4182698616534851652700333261455360|
|`p=0..255` loop|256|71|1023725969350831094508814336|18607243218920705973792209371136|
|`check_hit_v50` 15b|100|127|6051000000000000000000000000|76847700000000000000000000000000|
|**Tot**|-|-|-|4284295915569877345241178356842496|

### DC-7: `p2_bool_adj_a32`
`m0/m1[1..8]` init at `h=0` (`256x8x128`; no `ST0_L7/L8` cap — `DC-8` walks the 19-plane `d3` tape directly), `ST1` (`3b, 12101`), `ST2` (`8b, 303`), Mode A `draw_t_bp13[400]` (`831 g/w`), `if (n_a38 >= R40_V50_A38_CAP) break;` (L5134, `<=14`, tail `1.38e-09`).
|Sub-component|Count/unit|g/unit|Units tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`m0/m1[1..8]` init at `h=0`|2048|128|1023725969350831094508814336|268363620509504266438918625296384|
|`ST1A` (`2b`, `lb15..14`)|12101|422|1023725969350831094508814336|5227781557058279785502790482132992|
|`ST1B` (`2b`, `lb13..12`)|3415|422|1023725969350831094508814336|1475322206210563215229487604039680|
|`ST1C` (`2b`, `lb11..10`)|974|422|1023725969350831094508814336|420780037730333403113768938897408|
|`ST2` (`5b`, `lb9..5`)|303|806|1023725969350831094508814336|250012308782921268238753619509248|
|`draw_t_bp13[400]`+cap*800|1|343600|6051000000000000000000000000|2079123600000000000000000000000000|
|`a38_eval_one` (`DC-7a`)|14|45498|6051000000000000000000000000|3854317572000000000000000000000000|
|`n_a38` ctrl + hit glue|1|2264|6051000000000000000000000000|13699464000000000000000000000000|
|**Exact Total (`p2_bool_adj_a32`)**|-|-|-|13589400366291601938523719269875712|

**Table DC-7a (`rw4_eval_one` -> `r40_v4_gen_or_eval(is_one=1)` worst-case `q=63`, 0 `sha256_k40_at` calls):**
| `outer_init` | 5 `sflip`+6 `step_trees`+`b31`+`r17p6` | `rw4_eval_lane(q=63)` | `uframe(2,1184,32)` | **Tot/call** |
|---:|---:|---:|---:|---:|
| 4412 | 7427 | 29909 | 3750 | **45498** |

### DC-8: `p2_bool_ef_decode`
100% compile-time fixed-address 19 independent named `ab=11` `u32` delta-3 banks (`g_bkt_d_0..2[2048]`, `g_bkt_lo_bp_0..15[2048]`, `g_bkt_ci_off[257]`, `wi=p*8+tw`, zero plane variable, zero `idx_c`, zero `ab13` `ST2` reads). Exact worst-case DP theorem for strictly increasing `0=h_0<h_1<...<256` (`d in 1..7`): `lv==sw_lv` runs `<=255x/bkt` (`64 g` XOR), `lv>sw_lv` crosses each mult of `2^(7-lv)` `<=1x` => `<=sum_{lv=1..7}(2^lv-1)=247x/bkt` (`128 g` XOR+AND), plus `cur_nz` (`63 g`) + exact `eq_m/gt_m` MSB priority decoder (`17` OR1 + `7` XOR1 = `24 g`) per `d!=0` transition. Lazy `lo16`: `0 g/tick`, `15` OR1 strictly on `P2S_A32_HIT`.
|Sub (fixed `p=0..255, tw=0..7, bi=0..31`)|Steps/b|g/step|Batches|Sub|
|---|---:|---:|---:|---:|
|fixed `u32` load (19 planes x 2048w)|38912|32|1023725969350831094508814336|1274727197420145265584863470157824|
|tick base (`d,sh,nh,sw_lv,nh>=256,d==7`)|65536|50|1023725969350831094508814336|3354545256368803330486482816204800|
|lazy `lo16` bit-pack (`15` OR1 on hit only)|6051000000000000000000000000|15|1|90765000000000000000000000000|
|`d!=0` `lv==sw_lv` (`<=255/bkt` x `64 g`)|256|16320|1023725969350831094508814336|4277045201870224246370265590661120|
|`d!=0` `lv>sw_lv` (`<=247/bkt` x `128 g`, DP thm)|256|31616|1023725969350831094508814336|8285726783230944226301612556025856|
|`d!=0` `cur_nz`+8x `lv` 3b cmp (`<=255/bkt`)|256|22185|1023725969350831094508814336|5814108321292336084909579787304960|
|fixed `g_bkt_ci_off[p]` `u16`|256|48|1023725969350831094508814336|12579544711383012489324310560768|
|`p` offset advance|256|103|1023725969350831094508814336|26993606359842714300008416411648|
|**Tot**|-|-|-|23045816676253678880442136947326976|

### DC-15: `p2_bool_ef_peek_mux32`
DELETED (`DC-15 = 0 g`).
|Sub|g/call|Calls/batch|Batches|Sub|
|---|---:|---:|---:|---:|
|`deleted`|0|0|1023725969350831094508814336|0|
|**Tot**|0|0|1023725969350831094508814336|0|

### DC-9: `p1_ctrl_wb_frame_direct`
**Table DC-9a** P1 Class-77 `dc/wb/frame` (`3g`/bit; `uframe(K_f,Wa,Wr)=3(K_f-1)Wa+3K_fWr+3K_f`; `wd/ww/wf`=win, `sd/sw/sf`=sup; `w1_eq12_check_pk4` unifies `pk4`/`full` to `K_f=1`).
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|wd:phase1_run_window: 2^39 loop/stop (dc)|549755813888|70|1728709245699922944|66525757084183019160832353239040|
|wd:w1_on_b11_hit: LFSR9/4-pi (dc)|18152541416576|4|1728709245699922944|125521864719142830697967217278976|
|wd:krey32_init_val+half dispatch (dc)|8388608|3|1728709245699922944|43504392624457017622265856|
|wd:phase1_run_window: 128 sub/blk (dc)|128|12|1728709245699922944|2655297401395081641984|
|wd:phase1_run_window: ChaCha20 pairs (dc)|4194304|10|1728709245699922944|72507321040761696037109760|
|wd:krey32_init_val: 36-rnd ctrl (dc)|8388608|20|1728709245699922944|290029284163046784148439040|
|wd:w1_on_eq12_cb: eq12 guards (dc)|1200000|8|1728709245699922944|16595608758719260262400000|
|wd:close_f12_inner: f12 guards (dc)|5000000|12|1728709245699922944|103722554741995376640000000|
|ww:phase1_run_window: state+coins|549755813888|152|1728709245699922944|144455929668511698749235967033344|
|ww:w1_on_b11_hit: LFSR9+flags|18152541416576|8|1728709245699922944|251043729438285661395934434557952|
|ww:krey32_init_val: half state|8388608|18|1728709245699922944|261026355746742105733595136|
|ww:phase1_run_window: ChaCha20 wb|4194304|32|1728709245699922944|232023427330437427318751232|
|ww:krey32_init_val: 18w state|8388608|64|1728709245699922944|928093709321749709275004928|
|ww:w1_on_eq12_cb: g_surv_f12|1200000|48|1728709245699922944|99573652552315561574400000|
|ww:close_f12_inner: g_surv/f12|5000000|64|1728709245699922944|553186958623975342080000000|
|wf:krey32_init_val (1,256,576)|8388608|1731|576236415233307648|8367344848103899722682466304|
|wf:chacha20_ctr_block (1,128,512)|4194304|1539|576236415233307648|3719625569391075006703730688|
|wf:w1_run_outer_128x512 (1,64,0)|549755813888|3|576236415233307648|950367958345471702297605046272|
|wf:w1_flush_b8_v49 (1,160,0, <=2+LO_B8/4)|1665772165248|3|576236415233307648|2879635743293797475693634650112|
|wf:w1_flush_b11_8_v53 (1,512,0, PB_P2)|2960657014784|3|576236415233307648|5118115154803434252041868804096|
|wf:w1_flush_b11_pass_v53 (1,512,0, 4*PB_P2)|11842628059136|3|576236415233307648|20472460619213737008167475216384|
|wf:w1_flush_b11_leaf_v53 (1,256,0, 8*B11)|145220331332608|3|576236415233307648|251043729438285661395934434557952|
|wf:w1_pbd_{snap_xor_m,undo_m} (1,64,0)|44828511814912|3|576236415233307648|77495462845406607226071990140928|
|wf:w1_m2d_{save,apply} (1,64,0)|105492995651456|3|576236415233307648|182366716939253752998466281406464|
|wf:w1_b8_push scalar mux (inlined, 480)|4530084299776|480|576236415233307648|1252991778051653211005983433687040|
|wf:w1_flush_b8_v49 scalar read mux (480)|1665772165248|480|576236415233307648|460741718927007596110981544017920|
|wf:w1_build_oc+pb_flip_lo+refresh_hi (1,512,0)|1|123298535421312|576236415233307648|71049106054693832777470991794176|
|wf:w1_on_f13_leaf (1,96,0)|1125000000000|3|576236415233307648|1944797901412413312000000000000|
|wf:w1_on_eq12_cb (1,160,0, CAP_EQ12)|1200000|3|576236415233307648|2074451094839907532800000|
|wf:cold_CH/MAJ/S1/S0/ds0 (f12)|5000000|177843|576236415233307648|512398063971685660216320000000|
|wf:close_f12_inner (1,96,32)|5000000|99|576236415233307648|285237025540487285760000000|
|wf:phase1_run_window (2,160,32)|1|678|576236415233307648|390688289528182585344|
|wf:w1_eq12_check_pk4 (1,160,32)|1125000000000|99|576236415233307648|64178330746609639296000000000000|
|wf:eq12_bw6_u8 b=0..5 (ALWAYS_INLINE, 0 uf)|1|0|576236415233307648|0|
|wf:w1_pk_step_free_4 b6..11 (2x)|204000000000|27|576236415233307648|3173910175105058525184000000000|
|wf:w1_pk_step_fix_4 b6..11 (4x)|408000000000|27|576236415233307648|6347820350210117050368000000000|
|wf:w1_pk_step_free_4 b12..31 (9x)|43200000000|27|576236415233307648|672122154728130040627200000000|
|wf:w1_pk_step_fix_4 b12..31 (11x)|52800000000|27|576236415233307648|821482633556603382988800000000|
|wf:w1_eq12_check_full (1,160,32)|1125000000000|99|576236415233307648|64178330746609639296000000000000|
|wf:w1_eq13_b14..b31 (all 18 P1_SINGLE_INL=0 uframe)|1|0|576236415233307648|0|
|wf:b11 flush_leaf br=0..1 loop-ctrl (0 pb ptr)|145220331332608|32|576236415233307648|2677799780675047054889967301951488|
|wf:mux: k86_d11_at 4:1 u32 (w1_on_eq12_cb, 5305d8fc)|1200000|288|576236415233307648|199147305104631123148800000|
|wf:k86_did/rc/vvu dedup uframe (Kf=2/4/2)|1200000|1272|576236415233307648|879567264212120793907200000|
|sd:eq12|165000000000000000000|7348|87201|105724236420000000000000000000|
|sd:ext11|400000000000000000|120000000|87201|4185648000000000000000000000000|
|sd:bwe10|120000000000000000|64|87201|669703680000000000000000|
|sd:eq10|8000000000000000|120000000|87201|83712960000000000000000000000|
|sd:s3c|300000000000000000|400000000|87201|10464120000000000000000000000000|
|sd:ch2|20000000000000000|200|87201|348804000000000000000000|
|sd:r5|20000000000000000|1600016320|87201|2790460462406400000000000000000|
|sd:SUP_HL_INC|165000000000000000000|4|87201|57552660000000000000000000|
|sw:eq12|165000000000000000000|14696|87201|211448472840000000000000000000|
|sw:ext11|400000000000000000|240000000|87201|8371296000000000000000000000000|
|sw:bwe10|120000000000000000|128|87201|1339407360000000000000000|
|sw:eq10|8000000000000000|240000000|87201|167425920000000000000000000000|
|sw:s3c|300000000000000000|14081327104|87201|368371741438771200000000000000000|
|sw:ch2|20000000000000000|400|87201|697608000000000000000000|
|sw:r5|20000000000000000|4000051000|87201|6976168945020000000000000000000|
|sw:SUP_HL_INC|165000000000000000000|128|87201|1841685120000000000000000000|
|sf:eq12_run_chunk (4,96,32)|165000000000000000000|1395939|29067|6695000220645000000000000000000|
|sf:extract_lsbeq_fiber ext11|400000000000000000|6870608262|29067|79883188140621600000000000000000|
|sf:bw_step1 bwe10 (1,528,512)|120000000000000000|228009|29067|795304512360000000000000000|
|sf:extract_lsbeq_fiber eq10|8000000000000000|6870608262|29067|1597663762812432000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|300000000000000000|16357787817|29067|142641545543021700000000000000000|
|sf:cheq2_exists+f6_step_fwd|20000000000000000|12579|29067|7312675860000000000000000|
|sf:solve_cheq2_f6+verify+sha256|20000000000000000|81138120093|29067|47168834734864620000000000000000|
|sf:mux: k86_d11_at/w16_at 4:1 u32 (5305d8fc)|5120000000000000000|864|29067|128583106560000000000000000|
|**Tot**|-|-|-|6412018211683125762355474544572416|

### DC-10: `p2_ctrl_wb_frame_direct`
**Table DC-10a** P2 Class-77/78/94 `dc/wb/frame` + `8:1` 32b lane muxes (`672g`) + `27b` barrel (`600g`). 8/8 `MODE=3` helpers `ALWAYS_INLINE`.
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|md:run_subwindow_p2: 15-rnd+setup|35184372088832|17|21822031527936|13052506109223096454987382784|
|md:v10_gen_batch: LFSR15+qlo/gi|140737488355328|13000|21822031527936|39925312804682412685843759104000|
|md:run_sw_batch_p2: p=0..255+caps|140737488355328|1280|21822031527936|3931107722307191402913847050240|
|mw:run_subwindow_p2: b0/st15/swh|35184372088832|4928|21822031527936|3783691182720671725304577785856|
|mw:v10_store_one: draw_k27+t13|140737488355328|170666|21822031527936|524145648855686818726323922403328|
|mw:Bfly-OrOffCompact v_bp/c4/zw/key wb + tape19|140737488355328|702122|21822031527936|2156341575157632689216153217662976|
|mw:LFSR15 15b wb + p=0..255 8b wb|140737488355328|5048|21822031527936|15503306079848986095241484304384|
|mf:run_subwindow_p2 (1,192,32)|35184372088832|259|7274010509312|66286256515466313369445728256|
|mf:sha256_round_val+k40_at|35184372088832|244170|7274010509312|62490792484098107086554299105280|
|mf:run_sw_batch_p2 (1,1056,32)|140737488355328|99|7274010509312|101348870965732278356372619264|
|mf:r40_v51_bfly_partition_k8 (1,32,0, K_f=1)|140737488355328|3|7274010509312|3071177908052493283526443008|
|mf:r40_v4_gen_or_eval (K_f=2,1184,32)|140737488355328|3750|7274010509312|3838972385065616604408053760000|
|mf:cold_S0/S1/s0/s1/CH/MAJ/k86 cold uframe cap|35184372088832|1000000|7274010509312|255931492337707773627203584000000|
|mf:OrOffCompact v_bp init (512w)|140737488355328|512|7274010509312|524147696307625520388512940032|
|mf:v54_tr_ld_st4_v extra v_bp wb (82,944w x 3g)|140737488355328|248832|7274010509312|254735780405506002908817288855552|
|sd:eq12|435853000000000000000000|7348|3|9607943532000000000000000000|
|sd:ext11|4359000000000000000000|120000000|3|1569240000000000000000000000000|
|sd:bwe10|2180000000000000000000|64|3|418560000000000000000000|
|sd:eq10|436000000000000000000|120000000|3|156960000000000000000000000000|
|sd:s3c|10897000000000000000000|400000000|3|13076400000000000000000000000000|
|sd:ch2|682000000000000000000|200|3|409200000000000000000000|
|sd:r5|685000000000000000000|1600016320|3|3288033537600000000000000000000|
|sd:SUP_HL_INC|6243655092000000000000000000|4|3|74923861104000000000000000000|
|sw:eq12|435853000000000000000000|14696|3|19215887064000000000000000000|
|sw:ext11|4359000000000000000000|240000000|3|3138480000000000000000000000000|
|sw:bwe10|2180000000000000000000|128|3|837120000000000000000000|
|sw:eq10|436000000000000000000|240000000|3|313920000000000000000000000000|
|sw:s3c|10897000000000000000000|14081327104|3|460332664356864000000000000000000|
|sw:ch2|682000000000000000000|400|3|818400000000000000000000|
|sw:r5|685000000000000000000|4000051000|3|8220104805000000000000000000000|
|sw:SUP_HL_INC|6243655092000000000000000000|128|3|2397563555328000000000000000000|
|sf:eq12_run_chunk (4,96,32)|435853000000000000000000|1395939|1|608424200967000000000000000000|
|sf:extract_lsbeq_fiber ext11|4359000000000000000000|6870608262|1|29948981414058000000000000000000|
|sf:bw_step1 bwe10 (1,528,512)|2180000000000000000000|228009|1|497059620000000000000000000|
|sf:extract_lsbeq_fiber eq10|436000000000000000000|6870608262|1|2995585202232000000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|10897000000000000000000|16357787817|1|178250813841849000000000000000000|
|sf:cheq2_exists+f6_step_fwd|682000000000000000000|12579|1|8578878000000000000000000|
|sf:solve_cheq2_f6+verify+sha256|685000000000000000000|81138120093|1|55579612263705000000000000000000|
|sf:mux: k86_d11_at/w16_at 4:1 u32 (5305d8fc)|175360000000000000000000|864|1|151511040000000000000000000|
|sx:dc: check_hit_v50 x3 (0 ef_scan!)|6051000000000000000000000000|381|1|2305431000000000000000000000000|
|sx:dc: recon+confirm x3|685000000000000000000|192000|1|131520000000000000000000000|
|sx:wb: check_hit_v50 x3 (0 ef_scan!)|6051000000000000000000000000|12132|1|73410732000000000000000000000000|
|sx:wb: confirm_full_collision x3|685000000000000000000|12976128|1|8888647680000000000000000000|
|sx:dc+wb: SUP_HL_INC hit+pair+g1|6243200000000000000000000000|1469|1|9171260800000000000000000000000|
|sx:fr: check_hit+compress40 (eval uf in DC-7)|6051000000000000000000000000|73380|1|444022380000000000000000000000000|
|sx:fr: recon+confirm+emit+c40|685000000000000000000|2515296873|1|1722978358005000000000000000000|
|sx:mux: p2_mem_r256_ab13 8:1|192200000000000000000000000|672|1|129158400000000000000000000000|
|sx:mux: rd_core_wlo 3x+28b|64900000000000000|2616|1|169778400000000000000|
|sx:varsh: rd_core_wlo 2*varshift32|64900000000000000|978|1|63472200000000000000|
|sx:mul32: rd_core_wlo 2*28u|64900000000000000|11596|1|752580400000000000000|
|sx:s0_inv: DELETED by r40_v4_c28z.h|35184372088832|0|1|0|
|sx:dc: g1_restore (ELIMINATED by fc_unalias)|0|0|1|0|
|**Tot**|-|-|-|4612087737151854200780616879144960|

### Non-Inlined Helper `uframe(K_f,W_a,W_r)` Coverage (ptr=64b; all 18 `w1_eq13_b14..b31` `P1_SINGLE_INL=0` uframe)
- **Hot `K_f>=2, W_a+W_r>=128`:** `r40_v4_gen_or_eval`(2,1184,32=3750), `sha256_round_val`(9,320,256=14619), `compress40_reg`(3,768,256=6921), `bw_lsb_step_u`(4,304,64=3516), `scan_ch_s0_all`(3,320,32=2217), `extract_lsbeq_fiber`(2,608,32=2022), `bitwave_lsb_exists_full`(2,416,32=1446), `bw_lsb_rev_step_u`(2,304,64=1302), `phase1_run_window`(2,160,32=678), `bw_ext_fwd1`(2,96,64=678), `p1_ef_insert_core`(2,160,32=678).
- **Hot `K_f>=1, W_a+W_r>=64`:** `chacha20_ctr_block`(1,128,512=1539), `bw_step1`(1,496,480=1443), `sha256_k40_at`(9,32,32=1659), `eq12_run_chunk`(4,96,32=1260), `f6_step_fwd`(2,64,32=390), `emit_u32_be`(2,96,0=294), `s3_step_fwd`/`s3_step_bwd`(2,64,32), `solve_cheq2_f6`(1,384,96=291), `verify_phase1_core`(1,128,96=291), `bw_ext_rev1`(1,96,64=195), `check_hit_v50`(1,1120,32=99), `run_sw_batch_p2`(1,1056,32=99), `reconstruct_and_confirm_core`(1,800,32=99), `extract_f12_bitslice_direct`(1,512,32=99), `run_subwindow_p2`(1,192,32=99), `r40_v51_bfly_partition_k8`(1,32,0=3), `v51_bfly_oc_split_nw4`(1,192,0=3), `cheq2_exists`(1,192,32=99), `confirm_full_collision`(1,160,32=99), `w1_eq12_check_full`/`w1_eq12_check_pk4`(1,160,32=99), `close_f12_inner`(1,96,32=99), `confirm_emit_if_match`(1,32,32=99), `w1_build_oc`/`w1_run_outer_128x512`(1,64,0=3), `w1_flush_b8_v49`(1,160,0=3), `w1_flush_b11_pass_v53`(1,512,0=3), `w1_flush_b11_leaf_v53`(1,256,0=3), `w1_pbd_{snap_xor_m,undo_m}`(1,64,0=3), `w1_m2d_{save,apply}`(1,64,0=3), `w1_pb_fill_v49`/`w1_pb_flip_lo`/`w1_pb_refresh_hi`(1,512,0=3), `w1_on_f13_leaf`(1,96,0=3), `w1_pk_step_fix_4`/`free_4`(1,78,1=6), `w1_on_eq12_cb`(1,160,0=3), `r40_k86_v2_w1_attack`(1,256,32=99).
- **Cold/preproc (`DC-12`/`DC-9`/`DC-16`):** `krey32_init_val`(1,256,576=1731), `cold_CH`(29,96,32=10935), `cold_MAJ`(23,96,32=8613), `cold_S1`(37,32,32=7119), `cold_S0`(26,32,32=4974), `cold_ds0`(15,64,32=4173), `pp_build_sheet`(9,96,32=3195), `pp_gf_add`(7,64,32=1845), `pp_gf_get`(2,32,32=294), `pp_gf_set`(1,64,0=3), `pp_gf_solve`(8,32,32=1464), `pp_carry_compat`(2,64,32=390), `ud_sm64`(3,32,64=777), `ud_lin_row`(4,64,32=972), `ud_extract_bits`(4,160,32=1836), `ud_derive_s0_inv`(1,32,32=99), `ud_derive_v10_lin_masks`(1,64,32=99), `ud_derive_core_b31`(2,32,32=294), `ud_derive_k86_schedule_deltas`(2,576,32=1926), `ud_derive_w16_coset_steps`(2,256,32=966), `ud_solve_w16_coset`(2,352,32=1254), `ud_build_w15_gf_basis`(2,288,32=1062), `ud_solve_w15_and_k6`(1,288,32=99), `ud_derive_b5k20_masks`(1,64,32=99), `ud_eval_2qsg_score`(5,192,32=2799), `ud_run_uniform_derive`(2,64,32=390), `ud_offline_search_ref`(1,32,32=99). (`w1_bw_lsb_step_u` + `w1_MAJ/CH/S0/S1` in `w1_on_eq12_cb` are `ALWAYS_INLINE`, `0` uframe.)

### DC-11: `top_level_dispatcher`
One-time attack entry, 256b coin latch, `p1_ef_reset`, worst-case 19-plane delta-3 `u32` tape `p1_ef_insert_core` shifts (`M*(M-1)/2` slots + `37.7M` 19-plane rebuilds; 0 repack, 0 Gray5, 0 sentinel pad), explicit P1 packed-lane muxes/merges, and dispatch.
|Top-Level Sub-item (`dc/wb/add/cmp/uframe`)|Count|g/item|Subtotal (g)|
|---|---:|---:|---:|
|r40_k86_v2_w1_attack: entry|1|dc+wb+uframe=1458|1458|
|p1_ef_reset: 19 named ab=11 tape banks + ci_off[257]|1|dc+wb+uframe=5170308|5170308|
|p1_ef_insert_core: pay slot shifts|1903167360|dc+wb+uframe=933|1775655146880|
|p1_ef_insert_core: bkt 19p rebuild+tmp_ph/lo|33554432|dc+wb+uframe=1044|35030827008|
|p1_ef_insert_core: uframe(2, R40_EF_INS_CAP)|131072|dc+wb+uframe=678|88866816|
|collect+online_p2 dispatch (1x)|1|dc+wb+uframe=3233|3233|
|phase1_collect_routeB_cores: lo loop|511336415233307648|dc+wb+uframe=1934|988924627061216991232|
|phase1_collect_routeB_cores: 8xu64 reset|29067|dc+wb+uframe=1536|44646912|
|phase2_online_p2: mi 128b loop|7274010509312|dc+wb+uframe=1897|13798797936164864|
|phase2_online_p2: 21xu64 reset|1|dc+wb+uframe=4032|4032|
|phase2_online_p2: sw loop+call|255931492337707773627203584|dc+wb+uframe=684|175057140758992117161007251456|
|rd_core_wlo: 2*varshift32|1903167361|add+xor+cmp=978|1861297679058|
|p1_ef_insert: bkt_set/get_slot varshift32|134217728|add+xor+cmp=489|65632468992|
|wr_core_wlo: 4*varshift32|1903229056|add+xor+cmp=1956|3722716033536|
|rd/wr_core_wlo: 28u mul32|1903229057|add+xor+cmp=23192|44139688289944|
|lane_mux: 19 named g_bkt_*_k direct u32 (ab=11, P1)|637534208|mux+and+xor=672|428422987776|
|lane_mux: g_pay_a39 8:1 u32 read (scan+shift)|1903298432|mux+and+xor=672|1279016546304|
|lane_merge: g_pay_a39 8-lane u32 write (shift+final)|1903229056|eq+sel+mux=808|1537809077248|
|lane_mux: g_pay_wlo 8:1 u32 read (shift+pad)|1903167361|mux+and+xor=672|1278928466592|
|lane_merge: g_pay_wlo 8-lane u32 write (shift+final)|1903229056|eq+sel+mux=808|1537809077248|
|lane_mux: g_pay_whi 8:1 u32 read (2x straddle, rd+wr)|7612792834|mux+and+xor=672|5115796784448|
|lane_merge: g_pay_whi 8-lane u32 write (2x straddle)|3806458112|eq+sel+mux=808|3075618154496|
|lane_mux: p1s_mem_r256_ab13 16:1/8:1 read (close_f12_inner)|282531240000000000000000|mux+and+xor=720|203422492800000000000000000|
|lane_merge: p1s_mem_w256_ab13 16/8-lane write (close_f12_inner)|3488040000000000000000|eq+sel+mux=880|3069475200000000000000000|
|phase1_collect_routeB_cores: g_ef_ins_attempts guard (ucmp32+and)|511336415233307648|dc+wb+uframe=126|64428388319396763648|
|**Exact Total (`top_level_dispatcher`)**|-|-|175263633780358997193117403489|

### DC-12: `preprocessing_path_witness_generation`
Exact `caps-v7` primitive census for `preprocess_select_path_and_witness` (`preprocess_select_path_and_witness` (L2157-L2196)) and `bind_preproc_sel` (`bind_preproc_sel` (L2197-L2230)); `r40_v10_s0_inv` and `g_s0_inv_C` deleted by closed-form `r40_v4_c28z.h` (`0 g`).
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
|`r40_v10_s0_inv` (deleted)|0 (closed-form `r40_v4_c28z.h`)|0|0|
|**Key (`pp_build_sheet` incl. callees+ufs)**|1089x(29393807+3195)|29393807|3195|

**Table SC-PRE (row-by-row `Calls * g/call` = `B_PREPROC`):**
|Routine|Primitive+Callee Census|Calls|g/call|Sub|
|---|---|---:|---:|---:|
|`preprocess`: sp init+4x did|28a,4s,22&,18|,9^,7eq,2<,6?:,28wb+4(2ds+2a+s+2eq+|+4?:)|1|17955|17955|
|`preprocess`: 4x256 ring|28a,4s,22&,22|,9^,7eq,2<,6?:,6S,2(2S+MJ+CH+2ds)|1024|10723|10980352|
|`bind`: 2x unpack+rc+sheet|2*unpack+10a,9s,6&,11|,19^,19eq,3<+rc+(sh+uf)+2wb|1|29439866|29439866|
|`bind`: 512x dW12 checks|10a,9s,6&,11|,19^,19eq,3<+did+rc+vvu+2(sh+uf)+(fix+uf)|512|65535755|33554306560|
|`bind`: 32x p cube checks|10a,9s,6&,11|,19^,19eq,3<+d9+d13+rd+2(sh+uf)+4(w14+2ds+uf)|32|59036728|1889175296|
|`r40_v10_s0_inv` (deleted)|0 (closed-form `r40_v4_c28z.h`)|0|0|0|
|top-level/cold uframes|preprocess(99)+bind(99)+s0_inv(294)+128*cold_ds0(4173)|1|534342|534342|
|**Tot (`preprocessing_path_witness_generation`)**|-|-|-|**35484454371**|

### DC-13: `p2_out_w_stores_direct`
Conditional `g_r40_found = 1u` flag store & mux inside `confirm_emit_if_match` (billed syntactically at `N_P2_SUP * P2S_R5 * 256`; `256` `u8` stores to `g_r40_out_m0/m1` are billed separately in `p1_out_m0m1_w8_ab7`).
|Store Item|g/call|Syntactic Bound|Subtotal (g)|
|---|---:|---:|---:|
|`g_r40_found = 1u` mux + store|96|1*685000000000000000000*256|16834560000000000000000000|
|*(Note: `g_r40_out_m0/m1` 256 u8 writes in `p1_out_m0m1_w8_ab7`)*|256*3326|1*685000000000000000000*256|0|
|**Exact Total (`p2_out_w_stores_direct`)**|96|175360000000000000000000|16834560000000000000000000|

### DC-14: `p2_bool_dyncursor_barrel`
DELETED (replaced by `OrOffCompact k=8` inside `DC-5`, `r40_v51_bfly_partition_k8` (L5035-L5086); `0 g`).
|Cursor Sub-item (per batch)|Count/batch|g/item|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|deleted: replaced by mode=B_desc k=5 bp13 in DC-5|0|0|1023725969350831094508814336|0|
|**Exact Total (`p2_bool_dyncursor_barrel`)**|-|0|1023725969350831094508814336|0|

### DC-16: `preprocessing_uniform_derivation_search`
Exact `caps-v7` primitive census for `ud_run_uniform_derive` (L1976-L2029) (14 `UD_COLD` helpers; weights per `DC-12`, plus `signed_compare` `s<=127` for the only signed `int` vars in the file: stage-(2b) `p>=0` [7x], `p<0` [1x], `q<6` [6x]) + bounded offline search `ud_offline_search_ref` (L2045-L2153) (`adv=9` independently covers `ud_search_params_t+unpack+K86_*`; stage `(2)` uses `ns_basis[153]`, `(6)/(7)` pass `w16_ref`, `(7)` covers 192b `cg_m/v[0..5]`, `(8)` returns `ud_run_uniform_derive`). Runtime=159251711 g; total=`B_UD_TOT` (5.259e-09 of `B_total`).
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
- **All static call sites of `compress40_reg` in `r40_v54_0ptr_c28z_standalone.c` (exhaustive):** (1) L5147 inside `check_hit_v50` (L5112-L5157); (2) L2521 (`2` calls) inside `confirm_emit_if_match` (L2519-L2525). (`sha256_round_val` calls inside `verify_phase1_core`/`confirm_full_collision`/`run_subwindow_p2` are billed separately in `DC-10`/categories, not `compress40_reg`.)
- **Site (1) bound (`<= 1` call per A32 hit):** Multiplicity bound: at most 1 target compression per hit. Inside `check_hit_v50` (L5112-L5157), `hit_bi` is found with `break;` inside the loop (L5137), L5143 returns `0u` when no draw matches, and `compress40_reg(iv, b0)` (L5147) sits strictly outside the loop -> syntactically **at most 1 call per invocation**, gated by `g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI` (`<= N_P2_SUP * P2S_A32_HIT = 6051000000000000000000000000`).
- **Site (2) bound (`<= 256*128` calls per `P2S_R5`):** Inside `confirm_full_collision` (L2526-L2557) (L2552), `confirm_emit_if_match` (2 calls) is gated by `n_comp < R40_CAP_W15_COMP` (`64`, max 128 calls/invoke). Inside `solve_cheq2_f6` (L2562-L2597) (L2580), `confirm_full_collision` is gated by `n_emit < P1_W6_EMIT_CAP` (`256`) and `P12_OK_CH2()` (L2598), giving a 100% syntactic bound `<= N_P2_SUP * P2S_R5 * 256 * 128 = 22446080000000000000000000`.
- **Exact `target_compressions` Count:** `1*6051000000000000000000000000*1 + 1*685000000000000000000*256*128 = 6073446080000000000000000000` (`x 69058 = 419420039392640000000000000000000` g).

**Heuristic Index (`H1..H11`):** `H1` PRG/domain; `H2` fiber indep (`verify_h2_fiber_indep_live.py`); `H3` perm-free `MP-EB grid97` (`alpha=0.0005` sim `GS & GF`); `H4` P1 yield (`verify_k86_h4_chain.py`); `H5` schedule-tail-distribution; `H6` non-holdout panel (`verify_h6_panel_provenance.py`); `H7` concavity union bound; `H8` LFSR9/15 (`verify_k86_h8_live_window.py`); `H9` `k6` Gray walk; `H10` Campbell Laplace (`verify_h10_campbell_live.py`); `H11` 12-script replication.
## Appendix D: Preprocessing Summary & Exact Ledger Totals
- **`one_time_preprocess` (`Table SC-PRE`/`DC-12` + `Table SC-UD`/`DC-16`):** `DC-12`=`35484454371` g + `DC-16`=`3252347728240563989288632452` g = **`3252347728240564024773086823` g** (`75.497065754931` b).
- **Total Phase-1 `preprocessing_log2` (`claim.json`):** **`100.253480049626`** = `upward_log2(B_P1_EXACT/D_40)`, `B_P1_EXACT=92176509887674801214990483120043462` g (`DC-12=35484454371` + `DC-16=3252347728240563989288632452` + `B_TOPLEVEL=175263633780358997193117403489` + P1 core-gen=`92176331371693292615429265229553150`); `P2_log2=102.766937917037` (`B_P2_EXACT=526315876890580591964344076047155200` g). `panel_18432_r40_b5_k20_2p39.csv` is external eval-only.
- **Ledger summation:** `categories (96 rows) = 13046208955856889420173042042136062` + `direct_gate_components (16 rows) = 605026757783005863759161517125062600` + `target_compressions (6073446080000000000000000000 x 69058) = 419420039392640000000000000000000` = **`618492386778255393179334559167198662`**, **`time_log2 = 102.999764837799`**.

## Standalone Freestanding C99 Source (`r40_v54_0ptr_c28z_standalone.c` = `r40_v54_0ptr_c28z.c` + `r40_v4_c28z.h`)
SHA-256: `eae3b30a8a24e82516c65a334d868d1340677cbc87e999bda10701908497a6db` (247,368 bytes, 4,613 lines)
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
#define R40_V3_M 61696u
#define R40_V3_C 256u
#define R40_V3_K_LVL 8u
#define R40_V3_B 16384u
#define R40_V3_B_FILL 12800u
#define R40_V3_S_LEAF 64u
#define R40_V3_W_LEAF 2u
#define R40_V3_D_DROP 5u
#define R40_V3_KB_DRAW (32u - R40_V3_D_DROP)
#define R40_V3_KB_LEAF (R40_V3_KB_DRAW - R40_V3_K_LVL)
#define R40_V3_T_BITS 13u
#define R40_V3_T_WORDS (R40_V3_B_FILL / 32u)
#define R40_V50_A38_CAP 14u
#define R40_V51_TW_BKT 8u
#define R40_V51_SLOTS_BKT 256u
#define R40_V51_TAPE_WORDS 2048u
#define R40_V51_N_GROUPS (12800u >> 8u)
#define R40_V50_ST1_CAP 12101u
#define R40_V50_ST2_CAP 303u
#define R40_V52B_ST1A_CAP 12101u
#define R40_V52B_ST1B_CAP 3415u
#define R40_V52B_ST1C_CAP 974u
#define R40_V52B_ST2_CAP 303u
#define R40_LFSR15_STEP(s_) ((u16)(((s_) >> 1u) | ((((s_) ^ ((s_) >> 1u)) & 1u) << 14u)))
#define R40_LFSR15_END 0x2E66u
#define R40_WIN_LO_BITS 59u
#define R40_WIN_HI_BITS (R40_WIN_LO_BITS - 32u)
#define R40_WIN_HI_MASK ((1u << R40_WIN_HI_BITS) - 1u)
#define R40_WIN_HI_SHIFT_LIM (32u - R40_WIN_HI_BITS)
#define R40_WIN_HI_WORDS 52056u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, LFSR9 1-tap period 511, 0x108u) deterministic Winner-1 caps (>= 1.13x on B5_K20: b11=31.85/o, b13=254.69/o!) */
#define P1_W1_CAP_PB_RST_HI 0x0109742Bu
#define P1_W1_CAP_PB_Q7_HI 0x018C2D5Fu
#define P1_W1_CAP_PB_P00_HI 0x028A9CB7u
#define P1_W1_CAP_PB_P2_HI 0x02B2AE40u
#define P1_W1_CAP_PB_M1_L_HI 0x0564DC47u
#define P1_W1_CAP_PB_P09_L_HI 0x0AC93855u
#define P1_W1_CAP_PB_M2_L_HI 0x0874B34Au
#define P1_W1_CAP_PB_HI_HI 0x03FDBF20u
#define P1_W1_CAP_LO_B1_HI 0x0083396Du
#define P1_W1_CAP_LO_B2_HI 0x0083396Du
#define P1_W1_CAP_LO_B3_HI 0x0082B935u
#define P1_W1_CAP_LO_B5_HI 0x0106F312u
#define P1_W1_CAP_LO_B7_HI 0x020EE694u
#define P1_W1_CAP_LO_B8_HI 0x0210673Cu
#define P1_W1_CAP_LO_B10_HI 0x1080B8C5u
#define P1_W1_CAP_LO_B11_HI 0x1072B2A2u
#define P1_W1_CAP_B11_HI 0x108ABD27u
#define P1_W1_CAP_B13_HI 0x846BF2DAu
#define P1_W1_CAP_B15_HI 0x83AF2039u
#define P1_W1_CAP_B16_HI 0x4217EC47u
#define P1_W1_CAP_B17_HI 0x4224F1F9u
#define P1_W1_CAP_B18_HI 0x84B994D3u
#define P1_W1_CAP_B19_HI 0x42759543u
#define P1_W1_CAP_B20_HI 0x42478119u
#define P1_W1_CAP_B21_HI 0x21420DCFu
#define P1_W1_CAP_B22_HI 0x216BA000u
#define P1_W1_CAP_B24_HI 0x21328704u
#define P1_W1_CAP_B25_HI 0x10B04D97u
#define P1_W1_CAP_B27_HI 0x084A20A9u
#define P1_W1_CAP_B28_HI 0x0852242Bu
#define P1_W1_CAP_B29_HI 0x0427D189u
#define P1_W1_CAP_B30_HI 0x042851C1u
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
#define P2_SUP_RECON_R5_HI 685ULL
#define P2_SUP_A32_HIT_HI 6051000000ULL
#define P2_SUP_A32_PAIR_HI 192200000ULL
#define P2_SUP_G1_CAP 64900000000000000ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)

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

/* Phase-2 v5.4 (0 w1_pb_t*, r40_v4_c28z.h 2^111 draws, LFSR9 1-tap, Z3 pair-XAG, m2_on parity, b8 scalars): 19 named ab=11 d3 tape banks, 32 named scalar g_w1c_* caps, K=0 P1 (v5.1c exact, 0 w1_seen), lazy lo16, ST4 2+2+2+5 cascade, compact eq_step, 0 runtime-indexed local arrays in 4 flagged fns. */
#define R40_BATCH_DRAWS 16384u
#define R40_B_FILL 12800u
#define R40_CORE_CHUNKS 256u
#define R40_MAX_CORES 61696u
#define R40_EF_INS_CAP 131072u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0718A1C2AEB3F400ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#if R40_V3_PSUCC_MODE == 0u
#define R40_G_MACRO_LO 0x0000061D259FA277ULL
#elif R40_V3_PSUCC_MODE == 1u
#define R40_G_MACRO_LO 0x000005FED42FD2C0ULL
#elif R40_V3_PSUCC_MODE == 2u
#define R40_G_MACRO_LO 0x0000069D9CD00000ULL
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
#if defined(__clang__)
#define LOCAL_NOINLINE static __attribute__((noinline, minsize))
#else
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#if defined(__clang__)
#define COLD_NOINLINE static __attribute__((cold, noinline, minsize))
#else
#define COLD_NOINLINE static __attribute__((cold, noinline))
#endif
/* === R=40 v5.3: XOR-delta+b11_8sc+dw (0 ptrs) + AS-KBW u128 (Thm A1) + DEN=2^44 === */
#ifndef R40_V53_ENABLE_BENCH
#define R40_V53_ENABLE_BENCH 0u
#endif
#ifndef R40_V53_BENCH_LOG2
#define R40_V53_BENCH_LOG2 44u
#endif
#ifndef R40_V53_THR44
#define R40_V53_THR44 51200u
#endif
#ifndef R40_V53_BENCH_CAP_CHUNK
#define R40_V53_BENCH_CAP_CHUNK 1024u
#endif
#ifndef R40_V53_USE_K4_ASSOC
#define R40_V53_USE_K4_ASSOC 0u
#endif
#define R40_V53_N_CHUNKS 100u
#define R40_V53_B_TOT_LO 0x0000000000000000ULL
#define R40_V53_B_TOT_HI 0x0076AFBED86341C7ULL
#define R40_V53_B_P1_MAX_LO 0x5850000000000000ULL
#define R40_V53_B_P1_MAX_HI 0x0014908A5EC80702ULL
#define R40_V53_DB_P1_LO 0x1A7BAE147AE147AEULL
#define R40_V53_DB_P1_HI 0x000034A539448F6EULL
#define R40_V53_G_P1_WIN 187938522297939241ULL
#define R40_V53_G_P2_MAC_LO 0x784C4D70D83EE247ULL
#define R40_V53_G_P2_MAC_HI 0x0000000000000FCCULL
#define R40_V53_BENCH_SEED 0x4269426969426942ULL
#if R40_V53_ENABLE_BENCH
typedef struct { u64 lo, hi; } v53_u128_t;
COLD_NOINLINE u32 v53_u128_lt(v53_u128_t a, v53_u128_t b) {
  return (a.hi < b.hi) || (a.hi == b.hi && a.lo < b.lo);
}
COLD_NOINLINE v53_u128_t v53_u128_sub(v53_u128_t a, v53_u128_t b) {
  v53_u128_t r; r.lo = a.lo - b.lo; r.hi = a.hi - b.hi - (u64)(a.lo < b.lo); return r;
}
ALWAYS_INLINE v53_u128_t v53_u128_min(v53_u128_t a, v53_u128_t b) {
  return v53_u128_lt(a, b) ? a : b;
}
ALWAYS_INLINE v53_u128_t v53_u128_mul64(u64 a, u64 b) {
  u64 a0 = a & 0xFFFFFFFFULL, a1 = a >> 32u, b0 = b & 0xFFFFFFFFULL, b1 = b >> 32u;
  u64 p00 = a0 * b0, p01 = a0 * b1, p10 = a1 * b0, p11 = a1 * b1;
  u64 mid = (p00 >> 32u) + (p01 & 0xFFFFFFFFULL) + (p10 & 0xFFFFFFFFULL);
  v53_u128_t r; r.lo = (p00 & 0xFFFFFFFFULL) | (mid << 32u);
  r.hi = p11 + (p01 >> 32u) + (p10 >> 32u) + (mid >> 32u); return r;
}
#endif
#if R40_V53_USE_K4_ASSOC
#define P1_W1_CAP_DM_CMP_HI 0x0C857ABEu
#define P1_W1_CAP_DM_INS_HI 0x05023119u
#endif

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
/* 19 independent named ab=11 (2048 x u32) delta-3 tape banks (0 variable plane index!). */
static u32 g_bkt_d_0[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_d_1[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_d_2[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_0[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_1[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_2[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_3[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_4[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_5[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_6[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_7[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_8[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_9[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_10[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_11[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_12[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_13[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_14[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp_15[R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u16 g_bkt_ci_off[R40_CORE_CHUNKS + 1u] __attribute__((aligned(32)));
typedef struct { u64 k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11,k12,k13,k14,k15,k16,k17,k18,m0,m1,m2,m3,m4,m5,m6,m7,m8; } d3_bkt_t;
static d3_bkt_t g_d3 __attribute__((aligned(32)));
static u32 g_ncores=0u, g_ef_ins_attempts=0u, g_bkt_ovf=0u;

_Static_assert(((R40_MAX_CORES * R40_WIN_HI_BITS + 31u) / 32u) == R40_WIN_HI_WORDS, "g_pay_whi exact size");
_Static_assert(R40_MAX_CORES == 61696u && R40_CORE_CHUNKS == 256u && R40_V51_TW_BKT == 8u && R40_V51_SLOTS_BKT == 256u && R40_V51_TAPE_WORDS == 2048u && R40_B_FILL == 12800u, "v5.2 geometry");

/* Single 84 B P1 state struct (0 fiber table, 0 pb ptr selection, 0 m1/p09/m2 arrays). */
typedef _Bool v51_b1;
typedef struct {
    u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9;
    u32 a1_0,a1x,a2_0,a2x,e1_0,e2_0,ca1,ca2;
    u32 k0,du,h_ER9_d,w14,dp;
} w1_pb_t;

static union {
  struct {
    u32 draw_k_bp[R40_V3_KB_DRAW][512];
    u32 draw_t_bp[R40_V3_T_BITS][R40_V3_T_WORDS];
    u32 v_bp[512];
  } p2;
  struct {
    u32 tmp_ph[512];
    u32 tmp_lo[512];
  } p1;
} g_scr __attribute__((aligned(32)));

/* Single unaliased P1 state (0 g_scr.p2 clobber, 0 fiber array, 0 pb ptr mux, K=0!). */
static w1_pb_t g_w1_pb __attribute__((aligned(32)));
static u32 g_w1_c25 = 0u, g_w1_hi_tag = 0xFFu;
static u32 g_w1_b8_0_0,g_w1_b8_0_1,g_w1_b8_0_2,g_w1_b8_0_3,g_w1_b8_0_4,g_w1_b8_0_5,g_w1_b8_0_6,g_w1_b8_0_7;
static u32 g_w1_b8_1_0,g_w1_b8_1_1,g_w1_b8_1_2,g_w1_b8_1_3,g_w1_b8_1_4,g_w1_b8_1_5,g_w1_b8_1_6,g_w1_b8_1_7;

static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL, g_win_pk6=0ULL, g_win_pk12=0ULL, g_win_eq12=0ULL, g_win_pk4_ovf=0ULL;
static u32 g_win_f12=0u;
typedef struct { u32 l9, hi; } w1_cap_t;
static u32 g_w1_blk_stop=0u;
/* 32 named scalar LFSR9 cap structs (0 cap array, 0 void_id helper, 0 reset loop!). */
static w1_cap_t g_w1c_PB_RST;
static w1_cap_t g_w1c_PB_Q7;
static w1_cap_t g_w1c_PB_P00;
static w1_cap_t g_w1c_PB_P2;
static w1_cap_t g_w1c_PB_M1_L;
static w1_cap_t g_w1c_PB_P09_L;
static w1_cap_t g_w1c_PB_M2_L;
static w1_cap_t g_w1c_PB_HI;
static w1_cap_t g_w1c_LO_B1;
static w1_cap_t g_w1c_LO_B2;
static w1_cap_t g_w1c_LO_B3;
static w1_cap_t g_w1c_LO_B5;
static w1_cap_t g_w1c_LO_B7;
static w1_cap_t g_w1c_LO_B8;
static w1_cap_t g_w1c_LO_B10;
static w1_cap_t g_w1c_LO_B11;
static w1_cap_t g_w1c_B11;
static w1_cap_t g_w1c_B13;
static w1_cap_t g_w1c_B15;
static w1_cap_t g_w1c_B16;
static w1_cap_t g_w1c_B17;
static w1_cap_t g_w1c_B18;
static w1_cap_t g_w1c_B19;
static w1_cap_t g_w1c_B20;
static w1_cap_t g_w1c_B21;
static w1_cap_t g_w1c_B22;
static w1_cap_t g_w1c_B24;
static w1_cap_t g_w1c_B25;
static w1_cap_t g_w1c_B27;
static w1_cap_t g_w1c_B28;
static w1_cap_t g_w1c_B29;
static w1_cap_t g_w1c_B30;
#if R40_V53_USE_K4_ASSOC
static w1_cap_t g_w1c_DM_CMP;
static w1_cap_t g_w1c_DM_INS;
static u16 g_v53_k4_0 = 0u, g_v53_k4_1 = 0u, g_v53_k4_2 = 0u, g_v53_k4_3 = 0u;
static u32 g_v53_k4_n = 0u, g_v53_k4_hit = 0u;
#endif
COLD_NOINLINE void w1_cap_slow(w1_cap_t *c, u32 cap) {
  u32 h = c->hi + 1u; c->hi = h; if (h >= cap) g_w1_blk_stop = 1u;
}
COLD_NOINLINE void w1_caps_reset_blk(void) {
  g_w1_blk_stop = 0u;
  g_w1c_PB_RST.l9 = 1u; g_w1c_PB_RST.hi = 0u;
  g_w1c_PB_Q7.l9 = 1u; g_w1c_PB_Q7.hi = 0u;
  g_w1c_PB_P00.l9 = 1u; g_w1c_PB_P00.hi = 0u;
  g_w1c_PB_P2.l9 = 1u; g_w1c_PB_P2.hi = 0u;
  g_w1c_PB_M1_L.l9 = 1u; g_w1c_PB_M1_L.hi = 0u;
  g_w1c_PB_P09_L.l9 = 1u; g_w1c_PB_P09_L.hi = 0u;
  g_w1c_PB_M2_L.l9 = 1u; g_w1c_PB_M2_L.hi = 0u;
  g_w1c_PB_HI.l9 = 1u; g_w1c_PB_HI.hi = 0u;
  g_w1c_LO_B1.l9 = 1u; g_w1c_LO_B1.hi = 0u;
  g_w1c_LO_B2.l9 = 1u; g_w1c_LO_B2.hi = 0u;
  g_w1c_LO_B3.l9 = 1u; g_w1c_LO_B3.hi = 0u;
  g_w1c_LO_B5.l9 = 1u; g_w1c_LO_B5.hi = 0u;
  g_w1c_LO_B7.l9 = 1u; g_w1c_LO_B7.hi = 0u;
  g_w1c_LO_B8.l9 = 1u; g_w1c_LO_B8.hi = 0u;
  g_w1c_LO_B10.l9 = 1u; g_w1c_LO_B10.hi = 0u;
  g_w1c_LO_B11.l9 = 1u; g_w1c_LO_B11.hi = 0u;
  g_w1c_B11.l9 = 1u; g_w1c_B11.hi = 0u;
  g_w1c_B13.l9 = 1u; g_w1c_B13.hi = 0u;
  g_w1c_B15.l9 = 1u; g_w1c_B15.hi = 0u;
  g_w1c_B16.l9 = 1u; g_w1c_B16.hi = 0u;
  g_w1c_B17.l9 = 1u; g_w1c_B17.hi = 0u;
  g_w1c_B18.l9 = 1u; g_w1c_B18.hi = 0u;
  g_w1c_B19.l9 = 1u; g_w1c_B19.hi = 0u;
  g_w1c_B20.l9 = 1u; g_w1c_B20.hi = 0u;
  g_w1c_B21.l9 = 1u; g_w1c_B21.hi = 0u;
  g_w1c_B22.l9 = 1u; g_w1c_B22.hi = 0u;
  g_w1c_B24.l9 = 1u; g_w1c_B24.hi = 0u;
  g_w1c_B25.l9 = 1u; g_w1c_B25.hi = 0u;
  g_w1c_B27.l9 = 1u; g_w1c_B27.hi = 0u;
  g_w1c_B28.l9 = 1u; g_w1c_B28.hi = 0u;
  g_w1c_B29.l9 = 1u; g_w1c_B29.hi = 0u;
  g_w1c_B30.l9 = 1u; g_w1c_B30.hi = 0u;
#if R40_V53_USE_K4_ASSOC
  g_w1c_DM_CMP.l9 = 1u; g_w1c_DM_CMP.hi = 0u;
  g_w1c_DM_INS.l9 = 1u; g_w1c_DM_INS.hi = 0u;
  g_v53_k4_n = 0u; g_v53_k4_hit = 0u;
  g_v53_k4_0 = 0u; g_v53_k4_1 = 0u; g_v53_k4_2 = 0u; g_v53_k4_3 = 0u;
#endif
}
#define W1_CAP_VOID(nm) do { u32 _l_=g_w1c_##nm.l9; _l_=(_l_>>1u)^((_l_&1u)?0x108u:0u); g_w1c_##nm.l9=_l_; if(_l_==1u) w1_cap_slow(&g_w1c_##nm, P1_W1_CAP_##nm##_HI); if(g_w1_blk_stop) return; } while(0)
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
COLD_NOINLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
COLD_NOINLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
COLD_NOINLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
COLD_NOINLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
COLD_NOINLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
COLD_NOINLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
COLD_NOINLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
COLD_NOINLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
COLD_NOINLINE u32 k86_d11_at(u32 did){ return (did&2u)?((did&1u)?g_pre_d11_3:g_pre_d11_2):((did&1u)?g_pre_d11_1:g_pre_d11_0);}
COLD_NOINLINE u32 k86_w16_at(u32 did){ return (did&2u)?((did&1u)?g_pre_w16_3:g_pre_w16_2):((did&1u)?g_pre_w16_1:g_pre_w16_0);}
COLD_NOINLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
COLD_NOINLINE u32 bit_u16_const(u32 x,u32 idx){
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

/* 59-bit win_lo packed accessors (32b g_pay_wlo + 27b packed g_pay_whi, 0 wasted bits!). */
COLD_NOINLINE u64 rd_core_wlo(u32 idx) {
  u32 lo = g_pay_wlo[idx];
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  u32 hi = (g_pay_whi[wi] >> sh) & R40_WIN_HI_MASK;
  if (sh > R40_WIN_HI_SHIFT_LIM) hi |= (g_pay_whi[wi + 1u] << (32u - sh)) & R40_WIN_HI_MASK;
  return (u64)lo | ((u64)hi << 32u);
}
COLD_NOINLINE void wr_core_wlo(u32 idx, u64 wlo) {
  g_pay_wlo[idx] = (u32)wlo;
  u32 hi = (u32)(wlo >> 32u) & R40_WIN_HI_MASK;
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  g_pay_whi[wi] = (g_pay_whi[wi] & ~(R40_WIN_HI_MASK << sh)) | (hi << sh);
  if (sh > R40_WIN_HI_SHIFT_LIM) { u32 r = 32u - sh; g_pay_whi[wi + 1u] = (g_pay_whi[wi + 1u] & ~(R40_WIN_HI_MASK >> r)) | (hi >> r); }
}
COLD_NOINLINE u32 bkt_get_d(u32 wi, u32 sh) {
  return ((g_bkt_d_0[wi] >> sh) & 1u) | (((g_bkt_d_1[wi] >> sh) & 1u) << 1u) | (((g_bkt_d_2[wi] >> sh) & 1u) << 2u);
}
COLD_NOINLINE void bkt_set_slot(u32 wi, u32 sh, u32 d, u32 lo16) {
  u32 m = ~(1u << sh);
  g_bkt_d_0[wi] = (g_bkt_d_0[wi] & m) | ((d & 1u) << sh);
  g_bkt_d_1[wi] = (g_bkt_d_1[wi] & m) | (((d >> 1u) & 1u) << sh);
  g_bkt_d_2[wi] = (g_bkt_d_2[wi] & m) | (((d >> 2u) & 1u) << sh);
  g_bkt_lo_bp_0[wi] = (g_bkt_lo_bp_0[wi] & m) | (((lo16 >> 0u) & 1u) << sh);
  g_bkt_lo_bp_1[wi] = (g_bkt_lo_bp_1[wi] & m) | (((lo16 >> 1u) & 1u) << sh);
  g_bkt_lo_bp_2[wi] = (g_bkt_lo_bp_2[wi] & m) | (((lo16 >> 2u) & 1u) << sh);
  g_bkt_lo_bp_3[wi] = (g_bkt_lo_bp_3[wi] & m) | (((lo16 >> 3u) & 1u) << sh);
  g_bkt_lo_bp_4[wi] = (g_bkt_lo_bp_4[wi] & m) | (((lo16 >> 4u) & 1u) << sh);
  g_bkt_lo_bp_5[wi] = (g_bkt_lo_bp_5[wi] & m) | (((lo16 >> 5u) & 1u) << sh);
  g_bkt_lo_bp_6[wi] = (g_bkt_lo_bp_6[wi] & m) | (((lo16 >> 6u) & 1u) << sh);
  g_bkt_lo_bp_7[wi] = (g_bkt_lo_bp_7[wi] & m) | (((lo16 >> 7u) & 1u) << sh);
  g_bkt_lo_bp_8[wi] = (g_bkt_lo_bp_8[wi] & m) | (((lo16 >> 8u) & 1u) << sh);
  g_bkt_lo_bp_9[wi] = (g_bkt_lo_bp_9[wi] & m) | (((lo16 >> 9u) & 1u) << sh);
  g_bkt_lo_bp_10[wi] = (g_bkt_lo_bp_10[wi] & m) | (((lo16 >> 10u) & 1u) << sh);
  g_bkt_lo_bp_11[wi] = (g_bkt_lo_bp_11[wi] & m) | (((lo16 >> 11u) & 1u) << sh);
  g_bkt_lo_bp_12[wi] = (g_bkt_lo_bp_12[wi] & m) | (((lo16 >> 12u) & 1u) << sh);
  g_bkt_lo_bp_13[wi] = (g_bkt_lo_bp_13[wi] & m) | (((lo16 >> 13u) & 1u) << sh);
  g_bkt_lo_bp_14[wi] = (g_bkt_lo_bp_14[wi] & m) | (((lo16 >> 14u) & 1u) << sh);
  g_bkt_lo_bp_15[wi] = (g_bkt_lo_bp_15[wi] & m) | (((lo16 >> 15u) & 1u) << sh);
}
COLD_NOINLINE u32 bkt_get_lo(u32 wi, u32 sh) {
  return ((g_bkt_lo_bp_0[wi] >> sh) & 1u) | (((g_bkt_lo_bp_1[wi] >> sh) & 1u) << 1u) | (((g_bkt_lo_bp_2[wi] >> sh) & 1u) << 2u) | (((g_bkt_lo_bp_3[wi] >> sh) & 1u) << 3u) | (((g_bkt_lo_bp_4[wi] >> sh) & 1u) << 4u) | (((g_bkt_lo_bp_5[wi] >> sh) & 1u) << 5u) | (((g_bkt_lo_bp_6[wi] >> sh) & 1u) << 6u) | (((g_bkt_lo_bp_7[wi] >> sh) & 1u) << 7u) | (((g_bkt_lo_bp_8[wi] >> sh) & 1u) << 8u) | (((g_bkt_lo_bp_9[wi] >> sh) & 1u) << 9u) | (((g_bkt_lo_bp_10[wi] >> sh) & 1u) << 10u) | (((g_bkt_lo_bp_11[wi] >> sh) & 1u) << 11u) | (((g_bkt_lo_bp_12[wi] >> sh) & 1u) << 12u) | (((g_bkt_lo_bp_13[wi] >> sh) & 1u) << 13u) | (((g_bkt_lo_bp_14[wi] >> sh) & 1u) << 14u) | (((g_bkt_lo_bp_15[wi] >> sh) & 1u) << 15u);
}
COLD_NOINLINE void p1_ef_reset(void) {
  for (u32 i = 0u; i < R40_V51_TAPE_WORDS; i++) {
    g_bkt_d_0[i] = 0xFFFFFFFFu; g_bkt_d_1[i] = 0xFFFFFFFFu; g_bkt_d_2[i] = 0xFFFFFFFFu;
    g_bkt_lo_bp_0[i] = 0u; g_bkt_lo_bp_1[i] = 0u; g_bkt_lo_bp_2[i] = 0u; g_bkt_lo_bp_3[i] = 0u; g_bkt_lo_bp_4[i] = 0u; g_bkt_lo_bp_5[i] = 0u; g_bkt_lo_bp_6[i] = 0u; g_bkt_lo_bp_7[i] = 0u;
    g_bkt_lo_bp_8[i] = 0u; g_bkt_lo_bp_9[i] = 0u; g_bkt_lo_bp_10[i] = 0u; g_bkt_lo_bp_11[i] = 0u; g_bkt_lo_bp_12[i] = 0u; g_bkt_lo_bp_13[i] = 0u; g_bkt_lo_bp_14[i] = 0u; g_bkt_lo_bp_15[i] = 0u;
  }
  for (u32 c = 0u; c <= R40_CORE_CHUNKS; c++) g_bkt_ci_off[c] = 0u;
  g_ncores = 0u; g_ef_ins_attempts = 0u; g_bkt_ovf = 0u;
}
/* Direct sorted insert into bucket p's 19-plane delta-3 u32 tape (full lo16 -> 0 ab13 reads on ST2 hits!). */
#if R40_V53_ENABLE_BENCH
static u32 g_v53_bench_dropped = 0u;
static __attribute__((cold, noinline, unused)) u32 r40_v53_bench_core_2p44(u64 win_lo, u32 a39, u32 a38, u32 log2_trials, u32 thr_hits);
#endif
COLD_NOINLINE u32 p1_ef_insert_core(u64 win_lo, u32 a39, u32 a38, u32 allow_dup) {
  if (g_ncores >= R40_MAX_CORES || g_ef_ins_attempts >= R40_EF_INS_CAP) return 0u;
  g_ef_ins_attempts++;
#if R40_V53_ENABLE_BENCH
  if (!r40_v53_bench_core_2p44(win_lo, a39, a38, R40_V53_BENCH_LOG2, R40_V53_THR44)) { g_v53_bench_dropped++; return 0u; }
#endif
  u32 p = a38 >> 24u, th = (a38 >> 16u) & 255u, lo16 = a38 & 0xFFFFu;
  u32 wbase = p * R40_V51_TW_BKT;
  u32 ci0 = (u32)g_bkt_ci_off[p], ci_end = (u32)g_bkt_ci_off[p + 1u], n_old = ci_end - ci0;
  u32 *ph_arr = g_scr.p1.tmp_ph, *lo_arr = g_scr.p1.tmp_lo;
  u32 h = 0u, k = 0u, ins_k = n_old;
  for (u32 sl = 0u; sl < R40_V51_SLOTS_BKT && k < n_old; sl++) {
    u32 wi = wbase + (sl >> 5u), sh = sl & 31u, d = bkt_get_d(wi, sh);
    h += d;
    if (h >= 256u) break;
    if (d == 7u) continue;
    u32 old_lo = bkt_get_lo(wi, sh);
    if (!allow_dup && h == th && old_lo == lo16 && g_pay_a39[ci0 + k] == a39) return 0u;
    if (ins_k == n_old && (h > th || (h == th && old_lo > lo16))) ins_k = k;
    ph_arr[k] = h; lo_arr[k] = old_lo; k++;
  }
  if (n_old >= R40_V51_SLOTS_BKT) { g_bkt_ovf++; return 0u; }
  for (u32 j = n_old; j > ins_k; j--) { ph_arr[j] = ph_arr[j - 1u]; lo_arr[j] = lo_arr[j - 1u]; }
  ph_arr[ins_k] = th; lo_arr[ins_k] = lo16;
  u32 n_new = n_old + 1u, sl = 0u, ch = 0u;
  for (u32 j = 0u; j < n_new; j++) {
    while (ph_arr[j] - ch >= 7u) { sl++; ch += 7u; }
    sl++; ch = ph_arr[j];
  }
  if (sl > R40_V51_SLOTS_BKT) { g_bkt_ovf++; return 0u; }
  for (u32 tw = 0u; tw < R40_V51_TW_BKT; tw++) {
    u32 cw = wbase + tw;
    g_bkt_d_0[cw] = 0xFFFFFFFFu; g_bkt_d_1[cw] = 0xFFFFFFFFu; g_bkt_d_2[cw] = 0xFFFFFFFFu;
    g_bkt_lo_bp_0[cw] = 0u; g_bkt_lo_bp_1[cw] = 0u; g_bkt_lo_bp_2[cw] = 0u; g_bkt_lo_bp_3[cw] = 0u; g_bkt_lo_bp_4[cw] = 0u; g_bkt_lo_bp_5[cw] = 0u; g_bkt_lo_bp_6[cw] = 0u; g_bkt_lo_bp_7[cw] = 0u;
    g_bkt_lo_bp_8[cw] = 0u; g_bkt_lo_bp_9[cw] = 0u; g_bkt_lo_bp_10[cw] = 0u; g_bkt_lo_bp_11[cw] = 0u; g_bkt_lo_bp_12[cw] = 0u; g_bkt_lo_bp_13[cw] = 0u; g_bkt_lo_bp_14[cw] = 0u; g_bkt_lo_bp_15[cw] = 0u;
  }
  sl = 0u; ch = 0u;
  for (u32 j = 0u; j < n_new; j++) {
    while (ph_arr[j] - ch >= 7u) { sl++; ch += 7u; }
    bkt_set_slot(wbase + (sl >> 5u), sl & 31u, ph_arr[j] - ch, lo_arr[j]);
    ch = ph_arr[j]; sl++;
  }
  u32 ci = ci0 + ins_k;
  for (u32 i = g_ncores; i > ci; i--) { g_pay_a39[i] = g_pay_a39[i - 1u]; wr_core_wlo(i, rd_core_wlo(i - 1u)); }
  g_pay_a39[ci] = a39; wr_core_wlo(ci, win_lo);
  for (u32 c = p + 1u; c <= R40_CORE_CHUNKS; c++) g_bkt_ci_off[c]++;
  g_ncores++;
  return 1u;
}
/* p1_ef_repack_per_chunk() and Gray5 permutation DELETED; v5.1 uses fixed-address 19-plane d3 u32 tape. */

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
COLD_NOINLINE u32 bitrev32_c(u32 x){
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
COLD_NOINLINE void unpack_outer_b5k20(u32 z0,u32 z1,u32 z2,u32 z3,u32 u[6]){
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
COLD_NOINLINE u32 cold_s0(u32 x){ return s0(x);}
COLD_NOINLINE u32 cold_s1(u32 x){ return s1(x);}
COLD_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
COLD_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
COLD_NOINLINE u32 sha256_k40_at(u32 r);
COLD_NOINLINE state8_t cold_sha_range(state8_t st, const u32 *w, u32 r0, u32 r1) { for (u32 r = r0; r < r1; r++) st = sha256_round_val(st, w[r], sha256_k40_at(r)); return st; }
COLD_NOINLINE u32 cold_inv4_and_fwd4(state8_t cv1, u32 s4_0, u32 s4_1, u32 s4_2, u32 s4_3, u32 *bw0, u32 *bw1, u32 *bw2, u32 *bw3, state8_t *sst_out) {
  state8_t sst = cv1;
  for (u32 rr = 0u; rr < 4u; rr++) {
    u32 rt = (rr == 0u) ? s4_3 : (rr == 1u) ? s4_2 : (rr == 2u) ? s4_1 : s4_0;
    u32 kr = (rr == 0u) ? SHA256_K40_0 : (rr == 1u) ? SHA256_K40_1 : (rr == 2u) ? SHA256_K40_2 : SHA256_K40_3;
    u32 _t2 = cold_S0(sst.w[0]) + cold_MAJ(sst.w[0], sst.w[1], sst.w[2]);
    u32 _t1 = rt - _t2;
    u32 _wr = _t1 - sst.w[7] - cold_S1(sst.w[4]) - cold_CH(sst.w[4], sst.w[5], sst.w[6]) - kr;
    sst = sha256_round_val(sst, _wr, kr);
    if (rr == 0u) *bw0 = _wr; else if (rr == 1u) *bw1 = _wr; else if (rr == 2u) *bw2 = _wr; else *bw3 = _wr;
  }
  *sst_out = sst;
  return 1u;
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
COLD_NOINLINE u32 k86_d9_from_p(u32 p){
return 0xbffd843fu^(((p>>2u)&1u)*0x00000780u)^(((p>>3u)&1u)*0x0000f800u)^(((p>>4u)&1u)*0x80000000u);
}
COLD_NOINLINE u32 k86_d13_from_p(u32 p){
return 0x80144080u^((p&1u)*0x001f8000u)^(((p>>1u)&1u)*0xffe07f00u)^(((p>>4u)&1u)*0x00007f00u);
}
COLD_NOINLINE u32 k86_w14_from_pm(u32 p,u32 m4){
return 0x8b30c9eau^((p&1u)*0x40600200u)^(((p>>1u)&1u)*0xa1914a00u)^(((p>>2u)&1u)*0x00011000u)
^(((p>>3u)&1u)*0x40100200u)^(((p>>4u)&1u)*0x0000d000u)
^((m4&1u)*K86_F14_B13)^(((m4>>1u)&1u)*K86_F14_B18);
}
ALWAYS_INLINE u32 k86_rd_from_p(u32 p){
return 0x00000a00u^((p&1u)*0x0000c810u)^(((p>>1u)&1u)*0x00000280u)^(((p>>4u)&1u)*0x00000080u);
}
COLD_NOINLINE u32 k86_did_from_t(u32 t){
u32 t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,s0v=t7^t1^t6,s1v=t8^t1^p8^t6;
return (s1v<<1u)|(s0v^s1v);
}
COLD_NOINLINE u32 k86_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,c8=p8^(t1&t2&t3);
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1*0xE0u)|(t2<<8u)|(t3<<9u)|(c8*0xC00u)|((c8^1u)<<12u)
|(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)*0x60000u)|(3u<<20u)|(t6*0xC00000u)|((t6^1u)<<24u)
|(t7*0x1E000000u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
}
COLD_NOINLINE u32 k86_vv_u_from_t(u32 t){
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
#if defined(__clang__)
#define UD_COLD static __attribute__((cold, noinline, minsize))
#else
#define UD_COLD static __attribute__((cold, noinline))
#endif
#endif

#ifndef UD_PP_PV
#define UD_PP_PV g_pp_gf.pv
#endif
#ifndef UD_PP_RHS
#define UD_PP_RHS g_pp_gf.rhs
#endif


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
  u32 _s0_inv_chk[32]; if (!ud_derive_s0_inv(_s0_inv_chk)) return 0u;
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
COLD_NOINLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)|((rhs&1u)<<4u)|((a1_mb&1u)<<5u)|((a1_mx&1u)<<6u)|((a2_mb&1u)<<7u)|((a2_mx&1u)<<8u)|((e1_cb&1u)<<9u)|((e1_ce&1u)<<10u)|((e2_cb&1u)<<11u)|((e2_ce&1u)<<12u)|((vfix&1u)<<13u)|((vval&1u)<<14u);
}
COLD_NOINLINE u64 bw_ext_dir(u64 cur,u32 f,u32 is_rev){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;
u16 br_m=br_?(u16)0xFFFFu:(u16)0u;
u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));
u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));
u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));
u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));
u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL),O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u; u64 acc=0ULL;
for (u32 u=0u;u<2u;u++){
  if (vf && vv!=u) continue;
  u16 a=(u16)(A0^(u?a1_mx:0u)),b=(u16)(B0^(u?e2_ce:0u)),c=(u16)(C0^(u?a2_mx:0u)),d=(u16)(D0^(u?e1_ce:0u));
  acc |= is_rev ? bw_lsb_rev_step_u(cur,a,b,c,d,br_m,ba1_,ba2_,be1_,be2_,u) : bw_lsb_step_u(E_lanes,O_lanes,a,b,c,d,br_m,ba1_,ba2_,be1_,be2_,u);
}
return acc;
}
#define bw_ext_fwd1(c_,f_) bw_ext_dir((c_),(f_),0u)
#define bw_ext_rev1(c_,f_) bw_ext_dir((c_),(f_),1u)
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
__attribute__((unused)) ALWAYS_INLINE u32 eq13_step_force_rcb(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 brhs_b,u32 c_rhs,u32 ubit,u32 *out_rcb,u32 *out_ncr){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 lhs=6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u)))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u))));
u32 rbit=lhs&1u,rcb=rbit^brhs_b^c_rhs;*out_rcb=rcb;*out_ncr=(brhs_b+rcb+c_rhs)>>1u;
return ((((lhs-rbit)>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
COLD_NOINLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
st.cur=bw_ext_dir(st.cur,pack_bw_flags(st.a1_mb,st.a1_mx,st.a2_mb,st.a2_mx,st.e1_cb,st.e1_ce,st.e2_cb,st.e2_ce,st.ca1,st.ca2,st.ce1,st.ce2,st.rhs,vfix,vval),0u);
st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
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
COLD_NOINLINE void cold_rot13(u32 *a0,u32 *a1,u32 *a2,u32 *a3,u32 *a4,u32 *a5,u32 *a6,u32 *a7,u32 *a8,u32 *a9,u32 *a10,u32 *a11,u32 *a12,u32 left){
if(left){*a0=rol1(*a0);*a1=rol1(*a1);*a2=rol1(*a2);*a3=rol1(*a3);*a4=rol1(*a4);*a5=rol1(*a5);*a6=rol1(*a6);*a7=rol1(*a7);*a8=rol1(*a8);*a9=rol1(*a9);*a10=rol1(*a10);*a11=rol1(*a11);*a12=rol1(*a12);}
else{*a0=ror1(*a0);*a1=ror1(*a1);*a2=ror1(*a2);*a3=ror1(*a3);*a4=ror1(*a4);*a5=ror1(*a5);*a6=ror1(*a6);*a7=ror1(*a7);*a8=ror1(*a8);*a9=ror1(*a9);*a10=ror1(*a10);*a11=ror1(*a11);*a12=ror1(*a12);}
}
COLD_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters,u32 d11_val){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));if(!cur) return 0u;
cold_rot13(&a1_mb_w,&a1_mx_w,&a2_mb_w,&a2_mx_w,&e1_cb_w,&e1_ce_w,&e2_cb_w,&e2_ce_w,&ca1_w,&ca2_w,&ce1_w,&ce2_w,&rhs_w,0u);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;cold_rot13(&a1_mb_w,&a1_mx_w,&a2_mb_w,&a2_mx_w,&e1_cb_w,&e1_ce_w,&e2_cb_w,&e2_ce_w,&ca1_w,&ca2_w,&ce1_w,&ce2_w,&rhs_w,1u);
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
sp--;acc<<=1u;cold_rot13(&a1_mb_w,&a1_mx_w,&a2_mb_w,&a2_mx_w,&e1_cb_w,&e1_ce_w,&e2_cb_w,&e2_ce_w,&ca1_w,&ca2_w,&ce1_w,&ce2_w,&rhs_w,1u);continue;
}
u32 packed=(u32)g_ext_stk_su[sp],u=packed>>6u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;cold_rot13(&a1_mb_w,&a1_mx_w,&a2_mb_w,&a2_mx_w,&e1_cb_w,&e1_ce_w,&e2_cb_w,&e2_ce_w,&ca1_w,&ca2_w,&ce1_w,&ce2_w,&rhs_w,1u);} continue;}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u,lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u),sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){ sp++;if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);cold_rot13(&a1_mb_w,&a1_mx_w,&a2_mb_w,&a2_mx_w,&e1_cb_w,&e1_ce_w,&e2_cb_w,&e2_ce_w,&ca1_w,&ca2_w,&ce1_w,&ce2_w,&rhs_w,0u);}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
COLD_NOINLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u,s2=odd?(src4>>1u):src4,out=(s2&1u)|((s2>>1u)&2u),q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;return out;
}
COLD_NOINLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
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
COLD_NOINLINE void cold_rot6(u32 *a0,u32 *a1,u32 *a2,u32 *a3,u32 *a4,u32 *a5,u32 left){
if(left){*a0=rol1(*a0);*a1=rol1(*a1);*a2=rol1(*a2);*a3=rol1(*a3);*a4=rol1(*a4);*a5=rol1(*a5);}
else{*a0=ror1(*a0);*a1=ror1(*a1);*a2=ror1(*a2);*a3=ror1(*a3);*a4=ror1(*a4);*a5=ror1(*a5);}
}
COLD_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi_0=dW>>18u,k_lo_0=K_tgt,n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u,dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u,dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){ dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));cold_rot6(&dw_w,&kl_w,&cr_w,&cl_w,&sl_w,&sr_w,0u);}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){ v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;cold_rot6(&dw_w,&kl_w,&cr_w,&cl_w,&sl_w,&sr_w,1u);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi>>=8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;} }
sp--;stk_su>>=5u;hi_acc<<=1u;cold_rot6(&dw_w,&kl_w,&cr_w,&cl_w,&sl_w,&sr_w,1u);continue;
}
u32 top=(u32)(stk_su&31ULL),wb=top>>3u;
if(wb>=2u){ sp--;stk_su>>=5u;if(sp<=11u){ hi_acc<<=1u;cold_rot6(&dw_w,&kl_w,&cr_w,&cl_w,&sl_w,&sr_w,1u);} continue;}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u,sr=wb+(dw_w&1u)+cw,rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)+((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){ u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns):bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);if(ok_v){ sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);cold_rot6(&dw_w,&kl_w,&cr_w,&cl_w,&sl_w,&sr_w,0u);} }
}
}
return n_found;
}
COLD_NOINLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)|((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
COLD_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u,c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u,nx=0u;
for (u32 k=0u;k<8u;k++){
  u32 ci=k>>1u,u=k&1u,t=(ci&1u)?(cur>>4u):cur; t=(ci&2u)?(t>>8u):t; u32 src=t&0xFu;
  u32 se1=be1+u+(ci>>1u),se2=be2+u+(ci&1u);
  u32 out4=rm?s3_nib_fwd(src,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(src?4u:0u);
  u32 o16=(se2>>1u)?(out4<<4u):out4; o16=(se1>>1u)?(o16<<8u):o16; nx|=o16;
}
return nx;
}
COLD_NOINLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 out=0u;
for (u32 k=0u;k<8u;k++){
  u32 ci=k>>1u,u=k&1u,se1=be1+u+(ci>>1u),se2=be2+u+(ci&1u);
  u32 t=(se2>>1u)?(vnxt>>4u):vnxt; t=(se1>>1u)?(t>>8u):t; u32 dst=t&0xFu;
  u32 pv=rm?s3_nib_bwd(dst,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):((dst&4u)?0xFu:0u);
  u32 o16=(ci&1u)?(pv<<4u):pv; o16=(ci&2u)?(o16<<8u):o16; out|=o16;
}
return out;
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
stL=cold_sha_range(stL,g_recon_tmp.wl.w,4u,16u);stR=cold_sha_range(stR,g_recon_tmp.wr.w,4u,16u);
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
for (u32 r=0u;r<4u;r++){ u32 _kr=(r==0u)?SHA256_K40_3:(r==1u)?SHA256_K40_2:(r==2u)?SHA256_K40_1:SHA256_K40_0; u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3),_nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-_kr;st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;}
u32 A0=st0,B0=st1,a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0),cv2=e2s-a2+T2_1,T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2),cv3=e1s-a1+T2_0;
state8_t sst0={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}},sst;
u32 mlw0,mlw1,mlw2,mlw3; (void)cold_inv4_and_fwd4(sst0,g_recon_tmp.s4.w[0],g_recon_tmp.s4.w[1],g_recon_tmp.s4.w[2],g_recon_tmp.s4.w[3],&mlw0,&mlw1,&mlw2,&mlw3,&sst); (void)mlw0;
u32 ml0=w16_val-cold_s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-cold_s0(mlw1);
u32 ql[16],qr[16];
ql[0]=qr[0]=ml0; ql[1]=qr[1]=mlw1; ql[2]=qr[2]=mlw2; ql[3]=qr[3]=mlw3;
for (u32 i=4u;i<16u;i++){ ql[i]=g_recon_tmp.wl.w[i]; qr[i]=g_recon_tmp.wr.w[i]; }
u32 sbad=0u,m20=(ql[5]==qr[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 j0=t&15u,j1=(t+1u)&15u,j9=(t+9u)&15u,j14=(t+14u)&15u;
u32 nwl=cold_s1(ql[j14])+ql[j9]+cold_s0(ql[j1])+ql[j0],nwr=cold_s1(qr[j14])+qr[j9]+cold_s0(qr[j1])+qr[j0],d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;else if(t<19u) sbad|=d&P1_FIBER_MASK;else if(t==19u) { nwr=nwl; }else if(t<25u) sbad|=d&m20;else if(t==25u) sbad|=(d^B31_DK)&m20;else sbad|=d&m20;
ql[j0]=nwl; qr[j0]=nwr;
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
state8_t sst; u32 bw0,bw1,bw2,bw3; (void)cold_inv4_and_fwd4(cv1,s4_0,s4_1,s4_2,s4_3,&bw0,&bw1,&bw2,&bw3,&sst);
g_recon_tmp.wl.w[0]=bw0;g_recon_tmp.wr.w[0]=bw0;g_recon_tmp.wl.w[1]=bw1;g_recon_tmp.wr.w[1]=bw1;g_recon_tmp.wl.w[2]=bw2;g_recon_tmp.wr.w[2]=bw2;g_recon_tmp.wl.w[3]=bw3;g_recon_tmp.wr.w[3]=bw3;
g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+d4_p;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=cold_s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+cold_s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-d11_val)) return 0u;
state8_t stL=cold_sha_range(sst,g_recon_tmp.wl.w,4u,15u),stR=cold_sha_range(sst,g_recon_tmp.wr.w,4u,15u);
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
COLD_NOINLINE void cold_rot8(u32 *a0,u32 *a1,u32 *a2,u32 *a3,u32 *a4,u32 *a5,u32 *a6,u32 *a7,u32 left){
if(left){*a0=rol1(*a0);*a1=rol1(*a1);*a2=rol1(*a2);*a3=rol1(*a3);*a4=rol1(*a4);*a5=rol1(*a5);*a6=rol1(*a6);*a7=rol1(*a7);}
else{*a0=ror1(*a0);*a1=ror1(*a1);*a2=ror1(*a2);*a3=ror1(*a3);*a4=ror1(*a4);*a5=ror1(*a5);*a6=ror1(*a6);*a7=ror1(*a7);}
}
COLD_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6,u32 T1_5_L,u32 T1_4_L,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;cold_rot8(&ce1_w,&ce2_w,&rhs_w,&msk_w,&ec1,&ee1,&ec2,&ee2,0u);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;cold_rot8(&ce1_w,&ce2_w,&rhs_w,&msk_w,&ec1,&ee1,&ec2,&ee2,1u);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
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
sp--;acc<<=1u;cold_rot8(&ce1_w,&ce2_w,&rhs_w,&msk_w,&ec1,&ee1,&ec2,&ee2,1u);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;cold_rot8(&ce1_w,&ce2_w,&rhs_w,&msk_w,&ec1,&ee1,&ec2,&ee2,1u);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))-((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u),rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);cold_rot8(&ce1_w,&ce2_w,&rhs_w,&msk_w,&ec1,&ee1,&ec2,&ee2,0u);} }
}
if(sp<=32u) res.cap_hit=1u;
if(!mode_recon&&res.ok) g_w1_stop=1u;
return res;
}
COLD_NOINLINE u32 p12_ok_gate(u32 mode_recon, u32 lvl) {
  if (lvl == 0u) return mode_recon ? (g_p2s_b10_hi<P2_SUP_RECON_B10_HI && g_p2s_e10_hi<P2_SUP_RECON_E10_HI && g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI && g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI && g_p2s_r5_hi<P2_SUP_RECON_R5_HI) : (g_sup_bw_eq10<P1_SUP_BW_EQ10 && g_sup_eq10<P1_SUP_EQ10 && g_sup_s3_calls<P1_SUP_S3_CALLS && g_sup_cheq2<P1_SUP_CHEQ2 && g_sup_r5<P1_SUP_R5);
  if (lvl == 1u) return mode_recon ? (g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI && g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI && g_p2s_r5_hi<P2_SUP_RECON_R5_HI) : (g_sup_s3_calls<P1_SUP_S3_CALLS && g_sup_cheq2<P1_SUP_CHEQ2 && g_sup_r5<P1_SUP_R5);
  return mode_recon ? (g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI && g_p2s_r5_hi<P2_SUP_RECON_R5_HI) : (g_sup_cheq2<P1_SUP_CHEQ2 && g_sup_r5<P1_SUP_R5);
}
COLD_NOINLINE void p12_inc_hl(u32 mode_recon, u64 *pl, u64 *ph, u64 *ps) {
  if (mode_recon) { (*pl)++; if (*pl >= P2_SUP_RADIX) { *pl = 0ULL; (*ph)++; } } else (*ps)++;
}
COLD_NOINLINE u32 p12_t1_sub(u32 base, u32 a, u32 b, u32 c) { return base - cold_S0(a) - cold_MAJ(a, b, c); }
COLD_NOINLINE u32 p12_ce_sub(u32 base, u32 e, u32 f, u32 g, u32 k) { return base - cold_S1(e) - cold_CH(e, f, g) - k; }
COLD_NOINLINE u32 p12_rhs_sub(u32 aR, u32 aL, u32 mR, u32 mL, u32 tR, u32 tL, u32 eR, u32 eL, u32 dw) {
  return ((aR - aL) - (cold_S0(mR) - cold_S0(mL))) - ((tR - tL) - (cold_S1(eR) - cold_S1(eL)) - dw);
}
COLD_NOINLINE u32 p12_scan_pair(u32 er, u32 er2, u32 el, u32 el2, u32 cer, u32 cel, u32 dw, u32 t1r, u32 t1l, u32 off, u32 mode, u32 k_sub) {
  p12_inc_hl(mode, &g_p2s_s3c_lo, &g_p2s_s3c_hi, &g_sup_s3_calls);
  return scan_ch_s0_all(er, er2, el, el2, cer, cel, dw, (t1r - t1l) - (cold_S1(er2) - cold_S1(el2)) - k_sub, off, P1_S3_CAP);
}
COLD_NOINLINE void p12_init_eq(lsbeq_t *o, u32 a5r, u32 a4r, u32 a5l, u32 a4l, u32 e9r, u32 e8r, u32 e9l, u32 e8l, u32 c7r, u32 t7r, u32 c7l, u32 t7l, u32 d, u32 rhs) {
  o->a1p=a5r; o->a1q=a4r; o->a2p=a5l; o->a2q=a4l;
  o->e1p=e9r; o->e1q=e8r; o->e2p=e9l; o->e2q=e8l;
  o->CA1=c7r-t7r-d; o->CA2=c7l-t7l; o->CE1=c7r-d; o->CE2=c7l; o->rhs=rhs;
}
/* p12_fill_recon inlined at sole call site in close_f12_inner (0 local arrays, 0 copy loops). */
/* Iterative 5-stage (r=11..7) stackless-recursion closer (saves ~2.5 KiB cold .text, 0 hot/gate change!) */
COLD_NOINLINE void p12_set_pair(u32 i,u32 v,u32 d){ g_recon_tmp.wl.w[i]=v; g_recon_tmp.wr.w[i]=v+d; }
COLD_NOINLINE u32 close_f12_inner(u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  const f12_surv_t *sv = &g_surv_f12;
  u32 d12_tw=sv->d12, p5=sv->p5, did=sv->did, m4=sv->m4;
  u32 d11_val=k86_d11_at(did), d9_p=k86_d9_from_p(p5), d13_p=k86_d13_from_p(p5), d4_p=0u-d13_p, w14_p=k86_w14_from_pm(p5,m4);
  u32 EL9=sv->EL9_b-sv->w13, ER9=sv->ER9_b-sv->w13, AL5=EL9-sv->T1_9_L, AR5=ER9-sv->T1_9_R;
  u32 T1_8_L=sv->T1_8_Lb-cold_MAJ(sv->AL7,sv->AL6,AL5), T1_8_R=sv->T1_8_Rb-cold_MAJ(sv->AR7,sv->AR6,AR5);
  u32 CE8_L=sv->CE8_Lb-cold_CH(sv->EL11,sv->EL10,EL9), CE8_R=sv->CE8_Rb-cold_CH(sv->ER11,sv->ER10,ER9);
  u32 EL8=CE8_L-sv->w12, ER8=CE8_R-(sv->w12+d12_tw), AL4=EL8-T1_8_L, AR4=ER8-T1_8_R;
  u32 T1_7_L=p12_t1_sub(sv->AL7,sv->AL6,AL5,AL4), T1_7_R=p12_t1_sub(sv->AR7,sv->AR6,AR5,AR4);
  u32 CE7_L=p12_ce_sub(sv->T1_11_L,sv->EL10,EL9,EL8,SHA256_K40_11), CE7_R=p12_ce_sub(sv->T1_11_R,sv->ER10,ER9,ER8,SHA256_K40_11);
  lsbeq_t eq;
  p12_init_eq(&eq,AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R,T1_7_R,CE7_L,T1_7_L,d11_val,
              p12_rhs_sub(sv->AR6,sv->AL6,AR5,AL5,sv->T1_10_R,sv->T1_10_L,ER9,EL9,g_pre_dw10));
  if (!bitwave_lsb_exists_full(eq)) return 0u;
  if (mode_recon) { if (g_p2s_e11_hi>=P2_SUP_RECON_E11_HI) return 0u; SUP_HL_INC(g_p2s_e11_lo,g_p2s_e11_hi); }
  else { if (g_sup_ext11>=P1_SUP_EXT11) return 0u; g_sup_ext11++; }
  u32 n11=extract_lsbeq_fiber(eq,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
  for (u32 i11=0u; i11<n11 && i11<P1_CAP_I11 && p12_ok_gate(mode_recon,0u); i11++) {
    u32 w11=rd_r11_10(i11), EL7=CE7_L-w11, ER7=CE7_R-(w11+d11_val), AL3=EL7-T1_7_L, AR3=ER7-T1_7_R;
    if (AL3!=AR3) continue;
    u32 T1_6_L=p12_t1_sub(sv->AL6,AL5,AL4,AL3), T1_6_R=p12_t1_sub(sv->AR6,AR5,AR4,AR3);
    u32 CE6_L=p12_ce_sub(sv->T1_10_L,EL9,EL8,EL7,SHA256_K40_10), CE6_R=p12_ce_sub(sv->T1_10_R,ER9,ER8,ER7,SHA256_K40_10);
    p12_init_eq(&eq,AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R,T1_6_R,CE6_L,T1_6_L,g_pre_dw10,
                p12_rhs_sub(AR5,AL5,AR4,AL4,sv->T1_9_R,sv->T1_9_L,ER8,EL8,d9_p));
    p12_inc_hl(mode_recon,&g_p2s_b10_lo,&g_p2s_b10_hi,&g_sup_bw_eq10);
    if (!bitwave_lsb_exists_full(eq)) continue;
    p12_inc_hl(mode_recon,&g_p2s_e10_lo,&g_p2s_e10_hi,&g_sup_eq10);
    u32 n10=extract_lsbeq_fiber(eq,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
    for (u32 i10=0u; i10<n10 && i10<P1_CAP_I10 && p12_ok_gate(mode_recon,1u); i10++) {
      u32 w10=rd_r11_10(64u+i10), EL6=CE6_L-w10, ER6=CE6_R-(w10+g_pre_dw10), AL2=EL6-T1_6_L, AR2=ER6-T1_6_R;
      if (AL2!=AR2) continue;
      u32 T1_5_L=p12_t1_sub(AL5,AL4,AL3,AL2), T1_5_R=p12_t1_sub(AR5,AR4,AR3,AL2);
      u32 CE5_L=p12_ce_sub(sv->T1_9_L,EL8,EL7,EL6,SHA256_K40_9), CE5_R=p12_ce_sub(sv->T1_9_R,ER8,ER7,ER6,SHA256_K40_9);
      if ((CE5_R-CE5_L-d9_p)!=(T1_5_R-T1_5_L)) continue;
      u32 s3_tup=0u, dW[3]={d9_p,0u,0u}, n_s3[3]={0u,0u,0u}, i_s3[3]={0u,0u,0u}, w_s3[3]={0u,0u,0u};
      u32 eL_s[5]={EL7,EL6,0u,0u,0u}, eR_s[5]={ER7,ER6,0u,0u,0u}, cL_s[4]={CE5_L,0u,0u,0u}, cR_s[4]={CE5_R,0u,0u,0u};
      u32 tL_s[4]={T1_8_L,T1_7_L,T1_6_L,T1_5_L}, tR_s[4]={T1_8_R,T1_7_R,T1_6_R,T1_5_R};
      u32 k_s[3]={d4_p,B31_DK,0u-g_pre_dw15}, kc_s[3]={SHA256_K40_8,SHA256_K40_7,SHA256_K40_6};
      u32 T1_4_L=0u, T1_4_R=0u, A1=0u, A0_s4=0u, rhs6=0u, lv=0u;
      n_s3[0]=p12_scan_pair(eR_s[0],eR_s[1],eL_s[0],eL_s[1],cR_s[0],cL_s[0],dW[0],tR_s[0],tL_s[0],0u,mode_recon,k_s[0]);
      for (;;) {
        if (i_s3[lv]>=n_s3[lv] || s3_tup>=P1_S3_BTUP || !p12_ok_gate(mode_recon,(lv==2u)?2u:1u)) {
          if (!lv) break;
          lv--; continue;
        }
        u32 wl=rd_s3((lv<<5u)+i_s3[lv]++), dw=dW[lv], el=cL_s[lv]-wl, er=cR_s[lv]-(wl+dw);
        u32 dwn=((lv==0u)?0u:(lv==1u)?B31_DK:(0u-g_pre_dw15))-cold_ds0(wl,dw);
        w_s3[lv]=wl; eL_s[lv+2u]=el; eR_s[lv+2u]=er;
        if (lv==0u) { A1=el-T1_5_L; T1_4_L=p12_t1_sub(AL4,AL3,AL2,A1); T1_4_R=p12_t1_sub(AR4,AR3,AR2,A1); }
        else if (lv==1u) { if ((er-el)!=d4_p) continue; rhs6=(T1_5_R-T1_5_L)-(cold_S1(er)-cold_S1(el)); if (rhs6&0x7Fu&P1_R5_MASK) continue; A0_s4=el-T1_4_L; }
        u32 cL=p12_ce_sub(tL_s[lv],eL_s[lv],eL_s[lv+1u],el,kc_s[lv]);
        u32 cR=p12_ce_sub(tR_s[lv],eR_s[lv],eR_s[lv+1u],er,kc_s[lv]);
        if (lv==0u) { if ((cR-cL-dwn)!=(T1_4_R-T1_4_L)) continue; }
        else if ((cR-cL)!=dwn) continue;
        if (lv<2u) {
          lv++; dW[lv]=dwn; cL_s[lv]=cL; cR_s[lv]=cR; i_s3[lv]=0u;
          n_s3[lv]=p12_scan_pair(eR_s[lv],eR_s[lv+1u],eL_s[lv],eL_s[lv+1u],cR,cL,dwn,tR_s[lv],tL_s[lv],lv<<5u,mode_recon,k_s[lv]);
        } else {
          s3_tup++;
          p12_inc_hl(mode_recon,&g_p2s_ch2_lo,&g_p2s_ch2_hi,&g_sup_cheq2);
          if (!cheq2_exists(eR_s[3],eL_s[3],el,cR-dwn,cL,rhs6)) continue;
          p12_inc_hl(mode_recon,&g_p2s_r5_lo,&g_p2s_r5_hi,&g_sup_r5);
          p12_set_pair(4u,g_pre_w4_ref,d4_p); p12_set_pair(5u,g_pre_w5_ref,0u-g_pre_w5_ref); p12_set_pair(6u,0u,0u);
          p12_set_pair(7u,w_s3[2],dW[2]); p12_set_pair(8u,w_s3[1],dW[1]); p12_set_pair(9u,w_s3[0],d9_p);
          p12_set_pair(10u,w10,g_pre_dw10); p12_set_pair(11u,w11,d11_val); p12_set_pair(12u,sv->w12,d12_tw);
          p12_set_pair(13u,sv->w13,d13_p); p12_set_pair(14u,w14_p,g_pre_dw14); p12_set_pair(15u,g_pre_w15_l,g_pre_dw15);
          g_recon_tmp.s4.w[0]=AL3; g_recon_tmp.s4.w[1]=AL2; g_recon_tmp.s4.w[2]=A1; g_recon_tmp.s4.w[3]=A0_s4; g_recon_tmp.s4.w[4]=el;
          if (solve_cheq2_f6(eR_s[3],eL_s[3],el,cR-dwn,cL,rhs6,dwn,T1_5_L,T1_4_L,mode_recon,A0_tgt,B0_tgt).ok) return 1u;
        }
      }
    }
  }
  return 0u;
}
#ifndef K86_P1_WINNER1_C
#define K86_P1_WINNER1_C

typedef _Bool    b1;

#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef LOCAL_NOINLINE
#if defined(__clang__)
#define LOCAL_NOINLINE static __attribute__((noinline, minsize))
#else
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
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
#define w1_S0 cold_S0
#define w1_S1 cold_S1
#define w1_CH cold_CH
#define w1_MAJ cold_MAJ
#define _WB(X,B) ((b1)(((X)>>(B))&1u))

/* Pure-Boolean cube/twin formulas (0 RAM reads, 0 BSS!) */
ALWAYS_INLINE u32 w1_k86_d13_from_p(u32 p) {
    return 0x80144080u ^ ((p&1u)?0x001f8000u:0u) ^ ((p&2u)?0xffe07f00u:0u) ^ ((p&16u)?0x00007f00u:0u);
}
ALWAYS_INLINE u32 w1_k86_w14_from_p(u32 p) {
    return 0x8b30c9eau ^ ((p&1u)?0x40600200u:0u) ^ ((p&2u)?0xa1914a00u:0u)
                       ^ ((p&4u)?0x00011000u:0u) ^ ((p&8u)?0x40100200u:0u) ^ ((p&16u)?0x0000d000u:0u);
}
COLD_NOINLINE u32 w1_k86_d11_from_did(u32 did) {
    return (did&2u) ? ((did&1u) ? 0x001fb000u : 0xffe05000u)
                    : ((did&1u) ? 0x00205000u : 0xffdfb000u);
}
_Static_assert(W1_K86_D4_R == K86_DW4_R && W1_K86_X12 == K86_X12, "k86_512 constants match");
#define w1_k86_512_did_from_t(t_)   k86_did_from_t(t_)
#define w1_k86_512_d12_from_t(t_)   (k86_rc_from_t(t_) - K86_DW4_R)
#define w1_k86_512_vv_u_from_t(t_)  k86_vv_u_from_t(t_)

typedef struct {
    u32 h_EL10,h_ER10,h_T10L,h_T10R,AL8,AL7,AR8,AR7,EL12,EL11,ER12,ER11;
    u32 h_T9L,h_T9R,h_EL9,h_ER9,brhs,T12L,T12R,T11L,T11R;
    u32 e1e,e2e,e12_x,al87_m,al87_x,ar87_m,ar87_x,el1211_m,el12_n,er1211_m,er12_n;
    u32 h_T1_8_L,h_T1_8_R,h_CE8_L,h_CE8_R,h_rhs12;
} w1_oc_t;

/* 84 B differential pb_v49_t: keeps T9L, T9R, h_ER9_d + k0, du, a1_0..e2_0.
 * Enables exact 2-XOR-gate borrow_i = A_i ^ B_i ^ D_i (zero [0..lo_d) comparators!)
 * and provides T9L, T9R directly to w1_on_eq12_cb without recomputation. */
/* single global g_w1_pb above g_scr */
_Static_assert(sizeof(w1_pb_t) == 84u, "pb_v49_t must be 84 B");

typedef struct {
    const w1_oc_t *oc;
    u32 p, m4;
    void *ud;
} w1_dfs_ctx_t;

/* Wallace-fused outer context builder (14,069 g, called ONCE per outer) */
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
    oc->brhs=(T12L-T12R)+(w1_S1(ER11)-w1_S1(EL11))+(AR8-AL8)+(w1_S0(AL7)-w1_S0(AR7));
    oc->e1e=~ER11; oc->e2e=~EL11; oc->e12_x=oc->e1e^oc->e2e;
    oc->al87_m=AL8&AL7; oc->al87_x=AL8^AL7;
    oc->ar87_m=AR8&AR7; oc->ar87_x=AR8^AR7;
    oc->el1211_m=EL12&EL11; oc->el12_n=~EL12;
    oc->er1211_m=ER12&ER11; oc->er12_n=~ER12;
    oc->h_T1_8_L=AL8-w1_S0(AL7); oc->h_T1_8_R=AR8-w1_S0(AR7);
    oc->h_CE8_L=T12L-w1_S1(EL11)-W1_K40_12; oc->h_CE8_R=T12R-w1_S1(ER11)-W1_K40_12;
    oc->h_rhs12=(AR7-AL7)-(T11R-T11L);
}

/* Zero-shift word-parallel split-range single-g_w1_pb updater (0 pb ptrs, 0 loops, 0 varshift!) */
LOCAL_NOINLINE void w1_pb_fill_v49(const w1_oc_t *oc, u32 o_el, u32 o_er, u32 o_al, u32 o_ar,
                                   u32 h_er9d, u32 w14n, u32 dn, u32 mode, u32 *c_io) {
    u32 lo_md = 0u, bd = 0u, lo_mw = 0u, bw = 0u, hi_m = 0xFFFFFFFFu, bh = 0u;
    u32 is_cont = 0u;
    switch (mode) {
        case 0u: break; /* make_p_blk_0: [0..32) */
        case 1u: lo_md=0xFFu;    bd=1u<<8;  lo_mw=0xFFFu;   bw=1u<<12; break; /* q7: 12,8,32 */
        case 2u: lo_md=0xFFu;    bd=1u<<8;  lo_mw=0x1FFu;   bw=1u<<9;  break; /* p: 9,8,32 */
        case 3u: lo_md=0xFFFu;   bd=1u<<12; lo_mw=0xFFFu;   bw=1u<<12; break; /* p2: 12,12,32 */
        case 4u: lo_md=0x1FFFu;  bd=1u<<13; lo_mw=0x1FFFu;  bw=1u<<13; hi_m=0x01FFFFFFu; bh=1u<<25; break; /* m1_lo */
        case 5u: lo_md=0x3FFFFu; bd=1u<<18; lo_mw=0x3FFFFu; bw=1u<<18; hi_m=0x01FFFFFFu; bh=1u<<25; break; /* m2_lo */
        case 6u: lo_md=0x7FFFu;  bd=1u<<15; lo_mw=0xFFFFFu; bw=1u<<20; hi_m=0x01FFFFFFu; bh=1u<<25; break; /* p09_lo */
        case 7u: default: lo_md=0x01FFFFFFu; lo_mw=0x01FFFFFFu; is_cont=1u; break; /* hi: 25,25,32 */
    }
    u32 b_t9l=0u, b_t9r=0u, b_el9=0u, b_er9=0u, b_ca1=0u, b_ca2=0u;
    if (is_cont) {
        u32 ci = *c_io;
        b_t9l=ci&1u; b_t9r=(ci>>1u)&1u; b_el9=(ci>>2u)&1u;
        b_er9=(ci>>3u)&1u; b_ca1=(ci>>4u)&1u; b_ca2=(ci>>5u)&1u;
    } else {
        if (bd) {
            u32 m_t9r_s = oc->ar87_m | (oc->ar87_x & g_w1_pb.AR6);
            u32 m_er9_s = oc->er1211_m | (oc->er12_n & g_w1_pb.ER10);
            b_t9r = ((oc->h_T9R ^ m_t9r_s ^ g_w1_pb.T9R) & bd) != 0u;
            b_er9 = ((g_w1_pb.h_ER9_d ^ m_er9_s ^ g_w1_pb.ER9) & bd) != 0u;
            b_ca1 = ((g_w1_pb.ER9 ^ g_w1_pb.T9R ^ g_w1_pb.ca1) & bd) != 0u;
        }
        if (bw) {
            u32 m_t9l_s = oc->al87_m | (oc->al87_x & g_w1_pb.AL6);
            u32 m_el9_s = oc->el1211_m | (oc->el12_n & g_w1_pb.EL10);
            b_t9l = ((oc->h_T9L ^ m_t9l_s ^ g_w1_pb.T9L) & bw) != 0u;
            b_el9 = ((oc->h_EL9 ^ m_el9_s ^ g_w1_pb.EL9) & bw) != 0u;
            b_ca2 = ((g_w1_pb.EL9 ^ g_w1_pb.T9L ^ g_w1_pb.ca2) & bw) != 0u;
        }
    }
    u32 mask_w = hi_m & ~lo_mw, mask_d = hi_m & ~lo_md;
    u32 er_s = (g_w1_pb.ER10 & ~mask_w) | (o_er & mask_w);
    u32 ar_s = (g_w1_pb.AR6  & ~mask_w) | (o_ar & mask_w);
    u32 el_s = (g_w1_pb.EL10 & ~mask_w) | (o_el & mask_w);
    u32 al_s = (g_w1_pb.AL6  & ~mask_w) | (o_al & mask_w);
    u32 m_t9r = oc->ar87_m | (oc->ar87_x & ar_s);
    u32 m_er9 = oc->er1211_m | (oc->er12_n & er_s);
    u32 t9r_f = (oc->h_T9R & ~lo_md) - ((m_t9r & ~lo_md) | (b_t9r ? lo_md : 0u));
    u32 er9_f = (h_er9d    & ~lo_md) - ((m_er9 & ~lo_md) | (b_er9 ? lo_md : 0u));
    u32 ca1_f = (er9_f     & ~lo_md) - ((t9r_f & ~lo_md) | (b_ca1 ? lo_md : 0u));
    u32 a1x_f = oc->AR7 ^ ar_s, a10_f = ar_s ^ (a1x_f & (ar_s ^ ca1_f));
    u32 e10_f = er9_f ^ (oc->ER11 & (er_s ^ er9_f));
    u32 m_t9l = oc->al87_m | (oc->al87_x & al_s);
    u32 m_el9 = oc->el1211_m | (oc->el12_n & el_s);
    u32 t9l_f = (oc->h_T9L & ~lo_mw) - ((m_t9l & ~lo_mw) | (b_t9l ? lo_mw : 0u));
    u32 el9_f = (oc->h_EL9 & ~lo_mw) - ((m_el9 & ~lo_mw) | (b_el9 ? lo_mw : 0u));
    u32 ca2_f = (el9_f     & ~lo_mw) - ((t9l_f & ~lo_mw) | (b_ca2 ? lo_mw : 0u));
    u32 a2x_f = oc->AL7 ^ al_s, a20_f = al_s ^ (a2x_f & (al_s ^ ca2_f));
    u32 e20_f = el9_f ^ (oc->EL11 & (el_s ^ el9_f));
    u32 k0_w = ~0u ^ a10_f ^ a20_f ^ e10_f ^ e20_f ^ dn ^ oc->brhs;
    u32 du_w = a1x_f ^ a2x_f ^ oc->e12_x;
    u32 mask_mid = mask_d & ~mask_w;
    u32 k0_m = g_w1_pb.k0 ^ g_w1_pb.a1_0 ^ g_w1_pb.e1_0 ^ g_w1_pb.dp ^ a10_f ^ e10_f ^ dn;
    u32 du_m = g_w1_pb.du ^ g_w1_pb.a1x ^ a1x_f;
    g_w1_pb.EL10 = el_s; g_w1_pb.ER10 = er_s; g_w1_pb.AL6 = al_s; g_w1_pb.AR6 = ar_s;
    g_w1_pb.h_ER9_d = (g_w1_pb.h_ER9_d & ~mask_d) | (h_er9d & mask_d);
    g_w1_pb.dp = (g_w1_pb.dp & ~mask_d) | (dn & mask_d);
    g_w1_pb.w14 = w14n;
    g_w1_pb.T9R = (g_w1_pb.T9R & ~mask_d) | (t9r_f & mask_d);
    g_w1_pb.ER9 = (g_w1_pb.ER9 & ~mask_d) | (er9_f & mask_d);
    g_w1_pb.ca1 = (g_w1_pb.ca1 & ~mask_d) | (ca1_f & mask_d);
    g_w1_pb.a1_0 = (g_w1_pb.a1_0 & ~mask_d) | (a10_f & mask_d);
    g_w1_pb.a1x = (g_w1_pb.a1x & ~mask_d) | (a1x_f & mask_d);
    g_w1_pb.e1_0 = (g_w1_pb.e1_0 & ~mask_d) | (e10_f & mask_d);
    g_w1_pb.T9L = (g_w1_pb.T9L & ~mask_w) | (t9l_f & mask_w);
    g_w1_pb.EL9 = (g_w1_pb.EL9 & ~mask_w) | (el9_f & mask_w);
    g_w1_pb.ca2 = (g_w1_pb.ca2 & ~mask_w) | (ca2_f & mask_w);
    g_w1_pb.a2_0 = (g_w1_pb.a2_0 & ~mask_w) | (a20_f & mask_w);
    g_w1_pb.a2x = (g_w1_pb.a2x & ~mask_w) | (a2x_f & mask_w);
    g_w1_pb.e2_0 = (g_w1_pb.e2_0 & ~mask_w) | (e20_f & mask_w);
    g_w1_pb.k0 = (g_w1_pb.k0 & ~mask_d) | (k0_m & mask_mid) | (k0_w & mask_w);
    g_w1_pb.du = (g_w1_pb.du & ~mask_d) | (du_m & mask_mid) | (du_w & mask_w);
    if (bh && c_io) {
        u32 bo_t9l = ((oc->h_T9L ^ m_t9l ^ t9l_f) & bh) != 0u;
        u32 bo_t9r = ((oc->h_T9R ^ m_t9r ^ t9r_f) & bh) != 0u;
        u32 bo_el9 = ((oc->h_EL9 ^ m_el9 ^ el9_f) & bh) != 0u;
        u32 bo_er9 = ((h_er9d    ^ m_er9 ^ er9_f) & bh) != 0u;
        u32 bo_ca1 = ((er9_f ^ t9r_f ^ ca1_f) & bh) != 0u;
        u32 bo_ca2 = ((el9_f ^ t9l_f ^ ca2_f) & bh) != 0u;
        *c_io = bo_t9l | (bo_t9r<<1u) | (bo_el9<<2u) | (bo_er9<<3u) | (bo_ca1<<4u) | (bo_ca2<<5u);
    }
}

ALWAYS_INLINE void w1_make_p_blk_0(const w1_oc_t *oc) {
    u32 w14 = 0x8b30c9eau, d13 = 0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    w1_pb_fill_v49(oc, EL10, ER10, EL10-oc->h_T10L, ER10-oc->h_T10R,
                   oc->h_ER9-d13, w14, W1_K86_D13_R-d13, 0u, 0);
}
/* In-place single-g_w1_pb involution wrapper (mode=1..6 use exact delta dw on [0..24]; mode=3 recomputes d13n). */
/* Explicit XOR-delta undo structs (0 struct copy g_w1_pb=sv; every undo bit is strictly 1 XOR1 gate!). */
typedef struct { u32 a1_0,a1x,a2_0,a2x,e1_0,e2_0,ca1,ca2,ER9,EL9,k0,du; } w1_m2d_t;
typedef struct { u32 m2_ok, m2_on, m2_c, sv_c; w1_m2d_t m2_d; } w1_m2_cache_t;
typedef struct {
    u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9;
    u32 a1_0,a1x,a2_0,a2x,e1_0,e2_0,ca1,ca2;
    u32 k0,du,h_ER9_d,dp;
} w1_pbd_t;
/* Exact active-range XOR-delta snap/undo (0 w14 snap, skip EL10..AR6 on q7/p2, skip h_ER9_d/dp on m1!):
 *   mode 1 (q7):  md=0xFFFFFF00 (24b), mw=0xFFFFF000 (20b), no EL10..AR6 (restored by caller!), w14^=0xD000
 *   mode 3 (p2):  md=0xFFFFF000 (20b), mw=0xFFFFF000 (20b), no EL10..AR6 (cl_el..cl_ar!), w14^=0x11000
 *   mode 4 (m1):  md=0x01FFE000 (12b), mw=0x01FFE000 (12b), no h_ER9_d/dp (unchanged!), w14^=0x2000
 *   mode 6 (p09): md=0x01FF8000 (10b), mw=0x01F00000 (5b), w14^=0x700000
 */
LOCAL_NOINLINE void w1_pbd_snap_xor_m(w1_pbd_t *d, w1_pb_t b, u32 md, u32 mw, u32 sv_el, u32 sv_hd) {
    if (sv_el) {
        d->EL10=(b.EL10^g_w1_pb.EL10)&mw; d->ER10=(b.ER10^g_w1_pb.ER10)&mw;
        d->AL6=(b.AL6^g_w1_pb.AL6)&mw; d->AR6=(b.AR6^g_w1_pb.AR6)&mw;
    }
    d->T9L=(b.T9L^g_w1_pb.T9L)&mw; d->EL9=(b.EL9^g_w1_pb.EL9)&mw; d->ca2=(b.ca2^g_w1_pb.ca2)&mw;
    d->a2_0=(b.a2_0^g_w1_pb.a2_0)&mw; d->a2x=(b.a2x^g_w1_pb.a2x)&mw; d->e2_0=(b.e2_0^g_w1_pb.e2_0)&mw;
    d->T9R=(b.T9R^g_w1_pb.T9R)&md; d->ER9=(b.ER9^g_w1_pb.ER9)&md; d->ca1=(b.ca1^g_w1_pb.ca1)&md;
    d->a1_0=(b.a1_0^g_w1_pb.a1_0)&md; d->a1x=(b.a1x^g_w1_pb.a1x)&md; d->e1_0=(b.e1_0^g_w1_pb.e1_0)&md;
    d->k0=(b.k0^g_w1_pb.k0)&md; d->du=(b.du^g_w1_pb.du)&md;
    if (sv_hd) { d->h_ER9_d=(b.h_ER9_d^g_w1_pb.h_ER9_d)&md; d->dp=(b.dp^g_w1_pb.dp)&md; }
}
LOCAL_NOINLINE void w1_pbd_undo_m(const w1_pbd_t *d, u32 w14_m, u32 rs_el, u32 rs_hd) {
    if (rs_el) { g_w1_pb.EL10^=d->EL10; g_w1_pb.ER10^=d->ER10; g_w1_pb.AL6^=d->AL6; g_w1_pb.AR6^=d->AR6; }
    g_w1_pb.T9L^=d->T9L; g_w1_pb.EL9^=d->EL9; g_w1_pb.ca2^=d->ca2;
    g_w1_pb.a2_0^=d->a2_0; g_w1_pb.a2x^=d->a2x; g_w1_pb.e2_0^=d->e2_0;
    g_w1_pb.T9R^=d->T9R; g_w1_pb.ER9^=d->ER9; g_w1_pb.ca1^=d->ca1;
    g_w1_pb.a1_0^=d->a1_0; g_w1_pb.a1x^=d->a1x; g_w1_pb.e1_0^=d->e1_0;
    g_w1_pb.k0^=d->k0; g_w1_pb.du^=d->du;
    if (rs_hd) { g_w1_pb.h_ER9_d^=d->h_ER9_d; g_w1_pb.dp^=d->dp; }
    g_w1_pb.w14^=w14_m;
}
LOCAL_NOINLINE void w1_m2d_save(w1_pb_t base, w1_m2d_t *d) {
    d->a1_0=base.a1_0^g_w1_pb.a1_0; d->a1x=base.a1x^g_w1_pb.a1x; d->a2_0=base.a2_0^g_w1_pb.a2_0; d->a2x=base.a2x^g_w1_pb.a2x;
    d->e1_0=base.e1_0^g_w1_pb.e1_0; d->e2_0=base.e2_0^g_w1_pb.e2_0; d->ca1=base.ca1^g_w1_pb.ca1; d->ca2=base.ca2^g_w1_pb.ca2;
    d->ER9=base.ER9^g_w1_pb.ER9; d->EL9=base.EL9^g_w1_pb.EL9; d->k0=base.k0^g_w1_pb.k0; d->du=base.du^g_w1_pb.du;
}
LOCAL_NOINLINE void w1_m2d_apply(const w1_m2d_t *d) {
    g_w1_pb.a1_0^=d->a1_0; g_w1_pb.a1x^=d->a1x; g_w1_pb.a2_0^=d->a2_0; g_w1_pb.a2x^=d->a2x;
    g_w1_pb.e1_0^=d->e1_0; g_w1_pb.e2_0^=d->e2_0; g_w1_pb.ca1^=d->ca1; g_w1_pb.ca2^=d->ca2;
    g_w1_pb.ER9^=d->ER9; g_w1_pb.EL9^=d->EL9; g_w1_pb.k0^=d->k0; g_w1_pb.du^=d->du;
    g_w1_pb.w14^=0x00040000u;
}
/* Full-dw involution wrapper: ALL modes 1..6 use exact delta dw on g_w1_pb.EL10..AR6 (-8.1k g/o vs oc->h_*!). */
COLD_NOINLINE void w1_pb_flip_lo(const w1_oc_t *oc, u32 mode, u32 mask_w14, u32 p_new, u32 *co) {
    u32 w14n = g_w1_pb.w14 ^ mask_w14;
    u32 dw = g_w1_pb.w14 - w14n;
    u32 el = g_w1_pb.EL10 + dw, er = g_w1_pb.ER10 + dw, al = g_w1_pb.AL6 + dw, ar = g_w1_pb.AR6 + dw;
    u32 h_er9 = g_w1_pb.h_ER9_d, dn = g_w1_pb.dp;
    if (mode <= 3u) {
        u32 d13n = (mode == 1u) ? (0x80144080u ^ (p_new ? 0x7f00u : 0u)) : w1_k86_d13_from_p(p_new);
        h_er9 = oc->h_ER9 - d13n; dn = W1_K86_D13_R - d13n;
    } else if (mode == 6u) {
        u32 d13n = w1_k86_d13_from_p(p_new); h_er9 = oc->h_ER9 - d13n; dn = W1_K86_D13_R - d13n;
    }
    w1_pb_fill_v49(oc, el, er, al, ar, h_er9, w14n, dn, mode, co);
}
ALWAYS_INLINE u32 w1_pb_c25_from_full(const w1_oc_t *oc) {
    u32 bh = 1u << 25u;
    u32 m_t9r = oc->ar87_m | (oc->ar87_x & g_w1_pb.AR6);
    u32 m_er9 = oc->er1211_m | (oc->er12_n & g_w1_pb.ER10);
    u32 m_t9l = oc->al87_m | (oc->al87_x & g_w1_pb.AL6);
    u32 m_el9 = oc->el1211_m | (oc->el12_n & g_w1_pb.EL10);
    u32 bo_t9l = ((oc->h_T9L ^ m_t9l ^ g_w1_pb.T9L) & bh) != 0u;
    u32 bo_t9r = ((oc->h_T9R ^ m_t9r ^ g_w1_pb.T9R) & bh) != 0u;
    u32 bo_el9 = ((oc->h_EL9 ^ m_el9 ^ g_w1_pb.EL9) & bh) != 0u;
    u32 bo_er9 = ((g_w1_pb.h_ER9_d ^ m_er9 ^ g_w1_pb.ER9) & bh) != 0u;
    u32 bo_ca1 = ((g_w1_pb.ER9 ^ g_w1_pb.T9R ^ g_w1_pb.ca1) & bh) != 0u;
    u32 bo_ca2 = ((g_w1_pb.EL9 ^ g_w1_pb.T9L ^ g_w1_pb.ca2) & bh) != 0u;
    return bo_t9l | (bo_t9r<<1u) | (bo_el9<<2u) | (bo_er9<<3u) | (bo_ca1<<4u) | (bo_ca2<<5u);
}
/* Full-32b EL10/ER10/AL6/AR6/d13n refresh of bits [25..31] using saved 6-bit g_w1_c25 (zero undo needed!). */
COLD_NOINLINE void w1_pb_refresh_hi(const w1_oc_t *oc, u32 p_cur) {
    u32 ci = g_w1_c25, w14n = g_w1_pb.w14;
    u32 el = oc->h_EL10 - w14n, er = oc->h_ER10 - w14n;
    u32 al = el - oc->h_T10L, ar = er - oc->h_T10R;
    u32 d13n = w1_k86_d13_from_p(p_cur);
    w1_pb_fill_v49(oc, el, er, al, ar, oc->h_ER9 - d13n, w14n, W1_K86_D13_R - d13n, 7u, &ci);
}

/* Exact 0-table, 0-varshift 32-bit fallback (shift-register loop!) */
typedef struct { u32 CA1,CA2,CE1,CE2,rhs12,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,vv_u; } w1_eq12_p_t;
COLD_NOINLINE void w1_eq12_prep32(const w1_oc_t *oc, u32 w, u32 t, w1_eq12_p_t *o) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did);
    u32 EL10=g_w1_pb.EL10,ER10=g_w1_pb.ER10,AL6=g_w1_pb.AL6,AR6=g_w1_pb.AR6;
    u32 EL9=g_w1_pb.EL9-1u-w, ER9=g_w1_pb.ER9-1u-w, AL5=EL9-g_w1_pb.T9L, AR5=ER9-g_w1_pb.T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5), T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9), CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    o->rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    o->CA1=(CE8_R-T1_8_R-d12)+1u; o->CA2=(CE8_L-T1_8_L)+1u;
    o->CE1=(CE8_R-d12)+1u; o->CE2=CE8_L+1u;
    o->a1m=AR6&AR5; o->a1x=AR6^AR5; o->a2m=AL6&AL5; o->a2x=AL6^AL5;
    o->e1b=ER10&ER9; o->e1e=~ER10; o->e2b=EL10&EL9; o->e2e=~EL10;
    o->vv_u=w1_k86_512_vv_u_from_t(t);
}
COLD_NOINLINE u32 w1_eq12_check_full(const w1_oc_t *oc, u32 w, u32 t) {
    w1_eq12_p_t q; w1_eq12_prep32(oc, w, t, &q);
    u32 xf = W1_K86_X12;
    u64 cur = 1ULL << 32u;
    for (u32 b = 0u; b < 32u; b++) {
        cur = bw_ext_fwd1(cur, pack_bw_flags(q.a1m,q.a1x,q.a2m,q.a2x,q.e1b,q.e1e,q.e2b,q.e2e,q.CA1,q.CA2,q.CE1,q.CE2,q.rhs12,xf,q.vv_u));
        if (!cur) return 0u;
        q.CA1>>=1u; q.CA2>>=1u; q.CE1>>=1u; q.CE2>>=1u; q.rhs12>>=1u;
        q.a1m>>=1u; q.a1x>>=1u; q.a2m>>=1u; q.a2x>>=1u; q.e1b>>=1u; q.e1e>>=1u; q.e2b>>=1u; q.e2e>>=1u;
        xf>>=1u; q.vv_u>>=1u;
    }
    return 1u;
}
typedef struct { u8 p0,p1,p2,p3; b1 v0,v1,v2,v3,ovf; } w1_pk_s4_t;
COLD_NOINLINE b1 w1_s4_push(w1_pk_s4_t *d, u8 np) {
    if (d->v0 && d->p0 == np) return 1;
    if (!d->v0) { d->p0 = np; d->v0 = 1; return 1; }
    if (d->v1 && d->p1 == np) return 1;
    if (!d->v1) { d->p1 = np; d->v1 = 1; return 1; }
    if (d->v2 && d->p2 == np) return 1;
    if (!d->v2) { d->p2 = np; d->v2 = 1; return 1; }
    if (d->v3 && d->p3 == np) return 1;
    if (!d->v3) { d->p3 = np; d->v3 = 1; return 1; }
    d->ovf = 1; return 0;
}
COLD_NOINLINE b1 w1_pk_step_4(w1_pk_s4_t *s, u32 is_free, u32 cv, b1 vv) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    b1 ba1=cv&1u,ba2=(cv>>1u)&1u,be1=(cv>>2u)&1u,be2=(cv>>3u)&1u,nr=(cv>>4u)&1u;
    b1 m1=(cv>>5u)&1u,x1=(cv>>6u)&1u,m2=(cv>>7u)&1u,x2=(cv>>8u)&1u;
    b1 b1e=(cv>>9u)&1u,e1=(cv>>10u)&1u,b2e=(cv>>11u)&1u,e2=(cv>>12u)&1u;
    u8 ps[4]={s->p0,s->p1,s->p2,s->p3}, vs[4]={s->v0,s->v1,s->v2,s->v3};
    for (u32 i=0u; i<4u; i++) {
        if (!vs[i]) continue;
        u8 pk=ps[i];
        b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
        for (u32 u=0u; u<(is_free?2u:1u); u++) {
            b1 uv=is_free?(b1)u:vv;
            b1 A=m1^(x1&(b1)(ca1^ba1^uv)), B=b2e^(e2&(b1)(ce2^be2^uv));
            b1 nC=(b1)!(m2^(x2&(b1)(ca2^ba2^uv))), nD=(b1)!(b1e^(e1&(b1)(ce1^be1^uv)));
            b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
            if (!(t2_^q0^nr)) continue;
            b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
            u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)
                      |((u8)((ca1&ba1)|(uv&(ca1^ba1)))<<2u)|((u8)((ca2&ba2)|(uv&(ca2^ba2)))<<3u)
                      |((u8)((ce1&be1)|(uv&(ce1^be1)))<<4u)|((u8)((ce2&be2)|(uv&(ce2^be2)))<<5u));
            if (!w1_s4_push(&d, np)) { s->ovf=1; return 0; }
        }
    }
    *s=d; return d.v0;
}

/* Branchless 8-lane bit-sliced eq12 b=0..5 (0 loops, 0 ctzll, 0 overflow, 1,906 g/leaf!)
 * Lanes 0..7 correspond to (u0, u1, u3) in {0,1}^3 (b=2,4,5 fixed). */
COLD_NOINLINE u8 w1_eq12_bw6_u8_step(u32 b, u8 mask, u8 um,
                                     u32 CA1,u32 CA2,u32 CE1,u32 CE2,u32 rhs12,
                                     u32 a1m,u32 a1x,u32 a2m,u32 a2x,u32 e1b,u32 e1e,u32 e2b,u32 e2e,
                                     u8 *q1,u8 *q0,u8 *c1,u8 *c2,u8 *c3,u8 *c4,u8 al) {
    u8 ba1=((CA1>>b)&1u)?mask:0u, ba2=((CA2>>b)&1u)?mask:0u;
    u8 be1=((CE1>>b)&1u)?mask:0u, be2=((CE2>>b)&1u)?mask:0u;
    u8 nr=((rhs12>>b)&1u)?0u:mask;
    u8 m1=((a1m>>b)&1u)?mask:0u, x1=((a1x>>b)&1u)?mask:0u;
    u8 m2=((a2m>>b)&1u)?mask:0u, x2=((a2x>>b)&1u)?mask:0u;
    u8 b1e=((e1b>>b)&1u)?mask:0u, e1=((e1e>>b)&1u)?mask:0u;
    u8 b2e=((e2b>>b)&1u)?mask:0u, e2=((e2e>>b)&1u)?mask:0u;
    u8 A=m1^(x1&(*c1^ba1^um)), B=b2e^(e2&(*c4^be2^um));
    u8 nC=(u8)~(m2^(x2&(*c2^ba2^um)))&mask, nD=(u8)~(b1e^(e1&(*c3^be1^um)))&mask;
    u8 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    al &= (u8)(t2_^(*q0)^nr);
    if (!al) return 0u;
    u8 cc1=B^(t1_&(B^nC)), cc2=(s1_&nD)^((*q0)&nr), t3_=(*q1)^cc1;
    *q1=((*q1)&cc1)|(t3_&cc2); *q0=t3_^cc2;
    *c1=((*c1)&ba1)|(um&((*c1)^ba1)); *c2=((*c2)&ba2)|(um&((*c2)^ba2));
    *c3=((*c3)&be1)|(um&((*c3)^be1)); *c4=((*c4)&be2)|(um&((*c4)^be2));
    return al;
}

COLD_NOINLINE u32 w1_eq12_check_pk4(const w1_oc_t *oc, u32 w, u32 t) {
    w1_eq12_p_t q; w1_eq12_prep32(oc, w, t, &q);
    u8 q1,q0,c1,c2,c3,c4,al;
    {
        u8 ba1=q.CA1&1u, ba2=q.CA2&1u, be1=q.CE1&1u, be2=q.CE2&1u, nr=(u8)!(q.rhs12&1u);
        u8 m1=q.a1m&1u, x1=q.a1x&1u, m2=q.a2m&1u, x2=q.a2x&1u;
        u8 b1e=q.e1b&1u, e1=q.e1e&1u, b2e=q.e2b&1u, e2=q.e2e&1u;
        u8 A0=m1^(x1&ba1), B0=b2e^(e2&be2), nC0=(u8)!(m2^(x2&ba2)), nD0=(u8)!(b1e^(e1&be1));
        u8 t1_0=A0^B0, s1_0=t1_0^nC0, ok0=s1_0^nD0^nr, ok1=ok0^(x1^x2^e1^e2);
        al=(u8)(ok0|(ok1<<1u)); if (!al) return 0u;
        u8 cc1_0=(u8)((A0&B0)|(t1_0&nC0)), cc2_0=(u8)(s1_0&nD0);
        u8 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, t1_1=A1^B1, s1_1=t1_1^nC1;
        u8 cc1_1=(u8)((A1&B1)|(t1_1&nC1)), cc2_1=(u8)(s1_1&nD1);
        q1=(u8)((cc1_0|cc2_0)|((cc1_1|cc2_1)<<1u));
        q0=(u8)(((!cc1_0)^cc2_0)|(((!cc1_1)^cc2_1)<<1u));
        c1=(u8)(ba1<<1u); c2=(u8)(ba2<<1u); c3=(u8)(be1<<1u); c4=(u8)(be2<<1u);
    }
    for (u32 b = 1u; b < 6u; b++) {
        if (b == 1u || b == 3u) { u32 sh = (b == 1u) ? 2u : 4u; q1|=(u8)(q1<<sh); q0|=(u8)(q0<<sh); c1|=(u8)(c1<<sh); c2|=(u8)(c2<<sh); c3|=(u8)(c3<<sh); c4|=(u8)(c4<<sh); al|=(u8)(al<<sh); }
        u8 mask = (b < 3u) ? 0x0Fu : 0xFFu;
        u8 um = (b == 1u) ? 0x0Cu : (b == 3u) ? 0xF0u : (((q.vv_u >> b) & 1u) ? mask : 0u);
        al = w1_eq12_bw6_u8_step(b,mask,um,q.CA1,q.CA2,q.CE1,q.CE2,q.rhs12,q.a1m,q.a1x,q.a2m,q.a2x,q.e1b,q.e1e,q.e2b,q.e2e,&q1,&q0,&c1,&c2,&c3,&c4,al);
        if (!al) return 0u;
    }
    if (g_win_pk6 >= P1_CAP_PK6_WIN) return 0u;
    g_win_pk6++;
    w1_pk_s4_t s={0u,0u,0u,0u,0,0,0,0,0};
    for (u32 k = 0u; k < 8u; k++) {
        if (!((al >> k) & 1u)) continue;
        u8 np = (u8)(((q1>>k)&1u)|(((q0>>k)&1u)<<1u)|(((c1>>k)&1u)<<2u)|(((c2>>k)&1u)<<3u)|(((c3>>k)&1u)<<4u)|(((c4>>k)&1u)<<5u));
        if (!w1_s4_push(&s, np)) { if (g_win_pk4_ovf < P1_CAP_PK4_OVF) { g_win_pk4_ovf++; return w1_eq12_check_full(oc,w,t); } return 0u; }
    }
    u32 fm = 0x989A684Au >> 6u;
    for (u32 b = 6u; b < 32u; b++) {
        if (b == 12u) { if (g_win_pk12 >= P1_CAP_PK12_WIN) return 0u; g_win_pk12++; }
        u32 cv = ((q.CA1>>b)&1u)|(((q.CA2>>b)&1u)<<1u)|(((q.CE1>>b)&1u)<<2u)|(((q.CE2>>b)&1u)<<3u)|((((q.rhs12>>b)&1u)^1u)<<4u)
               |(((q.a1m>>b)&1u)<<5u)|(((q.a1x>>b)&1u)<<6u)|(((q.a2m>>b)&1u)<<7u)|(((q.a2x>>b)&1u)<<8u)
               |(((q.e1b>>b)&1u)<<9u)|(((q.e1e>>b)&1u)<<10u)|(((q.e2b>>b)&1u)<<11u)|(((q.e2e>>b)&1u)<<12u);
        if (!w1_pk_step_4(&s, fm & 1u, cv, (b1)((q.vv_u >> b) & 1u))) {
            if (s.ovf && g_win_pk4_ovf < P1_CAP_PK4_OVF) { g_win_pk4_ovf++; return w1_eq12_check_full(oc,w,t); }
            return 0u;
        }
        fm >>= 1u;
    }
    return 1u;
}

COLD_NOINLINE void w1_on_eq12_cb(u32 p5, u32 m4, u32 t9, u32 w13, void *ud_raw);
P1_SINGLE_INL void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop || g_win_f13 >= P1_CAP_F13_WIN) return;
    g_win_f13++;
    if (w1_eq12_check_pk4(ctx->oc, w, t)) {
        w1_on_eq12_cb(ctx->p, ctx->m4, t, w, ctx->ud);
    }
}



/* Zero-barrel-shift, single unified inline eq-step core (shift-register bit-0 taps ONLY; 0 runtime >> b!).
 * Single global g_w1_sr (64 B .bss, 0 spilled locals) + 1 load site per fn (0u / 9u / 12u / 25u). */
typedef struct { u32 a1x,a2x,e1e,e2e,dp,br,k0,du,a10,e20,a20,e10,ca1,ca2,er9,el9; } w1_sr_t;
static w1_sr_t g_w1_sr;
#define _W1_SR_LD(SH) do { \
  g_w1_sr.a1x=g_w1_pb.a1x>>(SH); g_w1_sr.a2x=g_w1_pb.a2x>>(SH); g_w1_sr.e1e=oc->e1e>>(SH); g_w1_sr.e2e=oc->e2e>>(SH); \
  g_w1_sr.dp=g_w1_pb.dp>>(SH); g_w1_sr.br=oc->brhs>>(SH); g_w1_sr.k0=g_w1_pb.k0>>(SH); g_w1_sr.du=g_w1_pb.du>>(SH); \
  g_w1_sr.a10=g_w1_pb.a1_0>>(SH); g_w1_sr.e20=g_w1_pb.e2_0>>(SH); g_w1_sr.a20=g_w1_pb.a2_0>>(SH); g_w1_sr.e10=g_w1_pb.e1_0>>(SH); \
  g_w1_sr.ca1=g_w1_pb.ca1>>(SH); g_w1_sr.ca2=g_w1_pb.ca2>>(SH); g_w1_sr.er9=g_w1_pb.ER9>>(SH); g_w1_sr.el9=g_w1_pb.EL9>>(SH); \
} while (0)
#define _W1_SR_SH1 do { \
  g_w1_sr.a1x>>=1u; g_w1_sr.a2x>>=1u; g_w1_sr.e1e>>=1u; g_w1_sr.e2e>>=1u; \
  g_w1_sr.dp>>=1u; g_w1_sr.br>>=1u; g_w1_sr.k0>>=1u; g_w1_sr.du>>=1u; \
  g_w1_sr.a10>>=1u; g_w1_sr.e20>>=1u; g_w1_sr.a20>>=1u; g_w1_sr.e10>>=1u; \
  g_w1_sr.ca1>>=1u; g_w1_sr.ca2>>=1u; g_w1_sr.er9>>=1u; g_w1_sr.el9>>=1u; \
} while (0)
#define _W1_EQ_SR(is_b31, mode, wb_in, rcb_in, st, s0_o, s1_o, orc_o, mk_out) do { \
    u32 _q1=(st)&1u, _q0=((st)>>1u)&1u, _ca1=((st)>>2u)&1u, _ca2=((st)>>3u)&1u; \
    u32 _ce1=((st)>>4u)&1u, _ce2=((st)>>5u)&1u, _cr1=((st)>>6u)&1u, _cr2=((st)>>7u)&1u; \
    u32 _a1x=g_w1_sr.a1x&1u, _a2x=g_w1_sr.a2x&1u, _e1e=g_w1_sr.e1e&1u, _e2e=g_w1_sr.e2e&1u; \
    u32 _p1=_a1x&_ca1, _p2=_a2x&_ca2, _p3=_e1e&_ce1, _p4=_e2e&_ce2; \
    u32 _rcb=(((mode)==1u)||((mode)==3u))?0u:(rcb_in); \
    u32 _t_rc=_rcb^_cr1, _r_part=_t_rc^_cr2; \
    u32 _orc1=(((g_w1_sr.k0&1u)^_p1^_p2^_p3^_p4^_q0^_r_part)^1u); \
    u32 _orc0=_orc1^(g_w1_sr.du&1u); \
    u32 _mk=0u, _do0=0u, _do1=0u; \
    if ((mode)==2u) { _do0=(_orc0^1u); _do1=(_orc1^1u); _mk=_do0|(_do1<<1u); } \
    else if ((mode)==3u) { _do0=1u; _do1=1u; _mk=3u; *(orc_o)=_orc0|(_orc1<<1u); } \
    else { \
        u32 _orc=(wb_in)?_orc1:_orc0; \
        if ((mode)==1u) { _t_rc=_cr1^_orc; _r_part=_t_rc^_cr2; *(orc_o)=_orc; } \
        if ((mode)==1u || !_orc) { \
            if (is_b31) { _mk=256u; } \
            else if (wb_in) { _do1=1u; _mk=2u; } else { _do0=1u; _mk=1u; } \
        } \
    } \
    if (_do0 || _do1) { \
        u32 _dp_b=g_w1_sr.dp&1u, _br_b=g_w1_sr.br&1u, _t_dp=_dp_b^_cr1; \
        u32 _A0=(g_w1_sr.a10&1u)^_p1, _B0=(g_w1_sr.e20&1u)^_p4; \
        u32 _nC0=((g_w1_sr.a20&1u)^_p2)^1u, _nD0=((g_w1_sr.e10&1u)^_p3)^1u; \
        u32 _bs=((g_w1_sr.ca1&1u)<<2u)|((g_w1_sr.ca2&1u)<<3u)|((g_w1_sr.er9&1u)<<4u)|((g_w1_sr.el9&1u)<<5u); \
        for (u32 _wb = _do0 ? 0u : 1u; _wb <= (_do1 ? 1u : 0u); _wb++) { \
            u32 _trc=((mode)==3u)?(_cr1^(_wb?_orc1:_orc0)):_t_rc, _rp=((mode)==3u)?(_trc^_cr2):_r_part; \
            u32 _t_rd=_rp^_dp_b, _nr=(_br_b^_t_rd)^1u; \
            u32 _A=_wb?_A0:(_A0^_a1x), _B=_wb?_B0:(_B0^_e2e), _nC=_wb?_nC0:(_nC0^_a2x), _nD=_wb?_nD0:(_nD0^_e1e); \
            u32 _t1=_A^_B, _c1=_B^(_t1&(_B^_nC)), _c2=_q0^((_q0^_nr)&(_q0^_nD)), _t3=_q1^_c1; \
            u32 _ns=((_q1&_c1)|(_t3&_c2))|((_t3^_c2)<<1u)|(_wb?((st)&_bs):(((st)|_bs)&0x3Cu)) \
                   |((_cr1^(_t_dp&_trc))<<6u)|((_cr2^((_br_b^_cr2)&_t_rd))<<7u); \
            if (_wb) *(s1_o)=_ns; else *(s0_o)=_ns; \
        } \
    } \
    (mk_out)=_mk; \
} while (0)

/* Merged ultra-compact single-site iterative b=12..31 DFS (0 runtime barrel shifts, 0 uframe, 2 load sites!). */
COLD_NOINLINE void w1_flush_b11_leaf_v53(w1_dfs_ctx_t *ctx, u32 pk11, u32 p1, u32 p00,
                                          u32 pi, u32 m4_0, u32 is9_f, w1_m2_cache_t *mc) {
  const w1_oc_t *oc = ctx->oc;
  if (g_w1_stop || g_w1_blk_stop) return;
  u32 pv = pi ? (p00 | 4u) : p00, p0_0 = pv & 1u, base_tag = (pi << 3u) | (m4_0 << 2u) | (is9_f << 1u);
  u32 p_cur = is9_f ? (pv ^ 9u) : pv;
  u32 wb14 = is9_f ? p0_0 : (p0_0 ^ 1u), p014 = is9_f ? (p0_0 ^ 1u) : p0_0;
  /* Cut H: 24-bit pk11 (recompute rcb10 = (t1&t2)|t3 from t10 bits 1..3!). */
  u32 ww11 = pk11 & 0xFFFu, t10 = (pk11 >> 12u) & 0xFu, st11 = (pk11 >> 16u) & 0xFFu;
  u32 rcb10 = (((t10 >> 1u) & (t10 >> 2u)) | (t10 >> 3u)) & 1u;
  u32 d = 12u, dm = 1u << 12u, st = st11, w = ww11, t = t10, pend = 0u, pend_hi = 0u;
  u32 x12_s=0u, x13_s=0u, x13_o=0u, w12_c=0u, x16_s=0u, br16_c=0u, t16=0u, t17_sv=0u, in_hi=0u, ps=0u, kk=0u;
  u32 s_ok=0u; u64 sv0=0ULL, sv1=0ULL, sv2=0ULL, sv3=0ULL;
  u64 x19=0ULL, x21=0ULL, x23=0ULL, x27=0ULL, x29=0ULL;
  u32 need_ld = 1u;
  for (;;) {
    if (d==25u) {
      W1_CAP_VOID(B25);
      u32 tag = base_tag | mc->m2_on;
      if (g_w1_hi_tag != tag) { W1_CAP_VOID(PB_HI); g_w1_hi_tag = tag; w1_pb_refresh_hi(oc, p_cur); need_ld = 1u; }
    }
    if (need_ld) {
      u32 _shb;
      if (d >= 25u) { _W1_SR_LD(25u); _shb = 25u; } else { _W1_SR_LD(12u); _shb = 12u; }
      for (u32 _k = _shb; _k < d; _k++) _W1_SR_SH1;
      need_ld = 0u;
    }
    u32 md = 0u, wb = 0u, rcb = 0u, adv = 0u;
    if (d==12u) { md=2u; rcb=(rcb10 ^ 1u); }
    else if (d==13u) { W1_CAP_VOID(B13); md=3u; }
    else if (d==14u) { wb=wb14; rcb=!_WB(t,4); }
    else if (d==15u) { W1_CAP_VOID(B15); wb=p014&1u; }
    else if (d==16u) { W1_CAP_VOID(B16); md=2u; rcb=_WB(t,5); }
    else if (d==17u) { W1_CAP_VOID(B17); md=2u; rcb=!_WB(t,5); }
    else if (d==18u) { W1_CAP_VOID(B18); wb=p014&1u; rcb=!_WB(t,5); }
    else if (d==19u) { W1_CAP_VOID(B19); md=2u; }
    else if (d==20u) { W1_CAP_VOID(B20); wb=p1&1u; rcb=1u; }
    else if (d==21u) { W1_CAP_VOID(B21); md=2u; rcb=1u; }
    else if (d==22u) { W1_CAP_VOID(B22); md=1u; wb=(!(_WB(t,1)^_WB(w,7)^_WB(w,11)))&1u; }
    else if (d==23u) { md=2u; rcb=_WB(t,6); }
    else if (d==24u) { W1_CAP_VOID(B24); wb=(!(_WB(w,3)^_WB(w,20)^_WB(t,5)))&1u; rcb=!_WB(t,6); }
    else if (d==25u) {
      md=1u; wb=(_WB(t,1)^_WB(t,2)^_WB(w,10)^_WB(w,14))&1u;
    }
    else if (d==26u) { wb=(!(_WB(w,11)^_WB(w,15)^((_WB(t,1)&_WB(t,2))^_WB(t,3))))&1u; rcb=_WB(t,7); }
    else if (d==27u) { W1_CAP_VOID(B27); md=2u; rcb=_WB(t,7); }
    else if (d==28u) { W1_CAP_VOID(B28); wb=(!(_WB(t,6)^_WB(w,7)^_WB(w,24)))&1u; rcb=_WB(t,7); }
    else if (d==29u) { W1_CAP_VOID(B29); md=2u; rcb=!_WB(t,7); }
    else if (d==30u) { W1_CAP_VOID(B30); wb=(!(_WB(t,4)^_WB(w,15)^_WB(w,19)))&1u; rcb=!(_WB(w,4)^p014); t|=rcb<<8u; }
    else { wb=(!(_WB(t,7)^_WB(w,10)^_WB(w,27)))&1u; rcb=!_WB(t,8); }
    u32 s0=0u, s1=0u, orc=0u, mk=0u;
    _W1_EQ_SR(d==31u, md, wb, rcb, st, &s0, &s1, &orc, mk);
    if (d==12u) {
      if (mk) {
        if (mk==3u) { x12_s=s1; pend|=1u; }
        w12_c=(mk&1u)?0u:1u; st=w12_c?s1:s0; w=ww11|(w12_c<<12u); t=t10; d=13u; dm=1u<<13u; adv=1u;
      }
    } else if (d==13u) {
      x13_s=s1; x13_o=(orc>>1u)&1u; pend|=2u;
      st=s0; w=ww11|(w12_c<<12u); t=t10|((orc&1u)<<4u); d=14u; dm=1u<<14u; adv=1u;
    } else if (d==14u) {
      if (mk) {
        st=wb14?s1:s0; w|=(wb14<<14u); s_ok=0u; pend&=3u; d=15u; dm=1u<<15u; adv=1u;
      }
    } else if (d==15u) {
      if (mk) {
        w|=(wb<<15u); st=wb?s1:s0;
        t|=(_WB(w,1)^_WB(w,7)^_WB(w,11)^_WB(t,1)^p014)<<5u; t16=t; d=16u; dm=1u<<16u; adv=1u;
      }
    } else if (d==16u) {
      if (mk) {
        if (mk==3u) { x16_s=s1; pend|=4u; }
        br16_c=(mk&1u)?0u:1u; st=br16_c?s1:s0; d=17u; dm=1u<<17u; adv=1u;
      }
    } else if (d==17u) {
      u32 ww=w|(br16_c<<16u);
      if (!br16_c) {
        if (mk&1u) { s_ok|=1u; sv0=(u64)s0|((u64)ww<<32u); }
        if (mk&2u) { s_ok|=2u; sv1=(u64)s1|((u64)(ww|(1u<<17u))<<32u); }
      } else {
        if (mk&1u) { s_ok|=4u; sv2=(u64)s0|((u64)ww<<32u); }
        if (mk&2u) { s_ok|=8u; sv3=(u64)s1|((u64)(ww|(1u<<17u))<<32u); }
      }
      if (pend&4u) { pend^=4u; br16_c=1u; st=x16_s; d=17u; dm=1u<<17u; adv=1u; need_ld=1u; }
      else if (s_ok) { in_hi=1u; ps=0u; kk=0u; t17_sv=t16; }
    } else if (mk) {
      if (d==31u) { ctx->p=p_cur; ctx->m4=m4_0|(mc->m2_on<<1u); w1_on_f13_leaf(ctx, w|(wb?dm:0u), t); }
      else if (md==2u) {
        u32 wn=w|dm;
        if (mk==3u) {
          u64 pk=(u64)s1|((u64)t<<8u)|((u64)wn<<17u);
          if (d==19u) { x19=pk; pend_hi|=1u; }
          else if (d==21u) { x21=pk; pend_hi|=2u; }
          else if (d==23u) { x23=pk; pend_hi|=4u; }
          else if (d==27u) { x27=pk; pend_hi|=8u; }
          else { x29=pk; pend_hi|=16u; }
        }
        if (mk&1u) st=s0; else { st=s1; w=wn; }
        d++; dm<<=1u; adv=1u;
      } else {
        if (wb) w|=dm;
        st=wb?s1:s0;
        if (md==1u) { if (d==22u) t|=orc<<6u; else t|=orc<<7u; }
        d++; dm<<=1u; adv=1u;
      }
    }
    if (adv) { if (!need_ld) _W1_SR_SH1; }
    else {
      if (g_w1_stop || g_w1_blk_stop) return;
      if (in_hi) {
        if (pend_hi) {
          u64 pk;
          if (pend_hi&16u) { pend_hi^=16u; d=30u; dm=1u<<30u; pk=x29; }
          else if (pend_hi&8u) { pend_hi^=8u; d=28u; dm=1u<<28u; pk=x27; }
          else if (pend_hi&4u) { pend_hi^=4u; d=24u; dm=1u<<24u; pk=x23; }
          else if (pend_hi&2u) { pend_hi^=2u; d=22u; dm=1u<<22u; pk=x21; }
          else { pend_hi^=1u; d=20u; dm=1u<<20u; pk=x19; }
          st=(u32)(pk&255ULL); t=(u32)((pk>>8u)&511ULL); w=(u32)(pk>>17u); need_ld=1u;
          continue;
        }
        u32 launched = 0u;
        while (ps < 2u && !launched) {
          while (kk < 4u) {
            u32 c_k = kk++;
            if (!((s_ok>>c_k)&1u)) continue;
            u64 sv=(c_k==0u)?sv0:(c_k==1u)?sv1:(c_k==2u)?sv2:sv3;
            st=(u32)sv; w=(u32)(sv>>32u); t=t17_sv; d=18u; dm=1u<<18u; launched=1u; need_ld=1u; break;
          }
          if (!launched) {
            ps++; kk = 0u;
            if (ps == 1u) {
              if (!mc->m2_ok) {
                w1_pb_t base = g_w1_pb;
                W1_CAP_VOID(PB_M2_L); w1_pb_flip_lo(oc, 5u, 0x00040000u, 0u, &mc->m2_c);
                w1_m2d_save(base, &mc->m2_d);
                g_w1_pb.EL10 = base.EL10; g_w1_pb.ER10 = base.ER10; g_w1_pb.AL6 = base.AL6;
                g_w1_pb.AR6  = base.AR6;  g_w1_pb.T9L  = base.T9L;  g_w1_pb.T9R = base.T9R;
                mc->m2_ok = 1u; mc->m2_on = 1u;
              } else {
                w1_m2d_apply(&mc->m2_d); mc->m2_on ^= 1u;
              }
              g_w1_c25 = mc->m2_on ? mc->m2_c : mc->sv_c;
            }
          }
        }
        if (launched) continue;
        in_hi = 0u;
      }
      if (pend & 2u) { pend^=2u; st=x13_s; w=ww11|(w12_c<<12u)|(1u<<13u); t=t10|(x13_o<<4u); d=14u; dm=1u<<14u; need_ld=1u; }
      else if (pend & 1u) { pend^=1u; w12_c=1u; st=x12_s; w=ww11|(1u<<12u); t=t10; d=13u; dm=1u<<13u; need_ld=1u; }
      else return;
    }
  }
}

COLD_NOINLINE void w1_flush_b11_pass_v53(w1_dfs_ctx_t *ctx, u32 n,
                                          u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7,
                                          u32 p1, u32 p00, u32 pi, u32 m4, u32 is9_f, w1_m2_cache_t *mc) {
  mc->m2_ok = 0u; mc->m2_on = 0u; mc->m2_c = 0u; mc->sv_c = g_w1_c25;
  for (u32 _i = 0u; _i < n; _i++) {
    u32 _c = (_i==0u)?c0:(_i==1u)?c1:(_i==2u)?c2:(_i==3u)?c3:(_i==4u)?c4:(_i==5u)?c5:(_i==6u)?c6:c7;
    w1_flush_b11_leaf_v53(ctx, _c, p1, p00, pi, m4, is9_f, mc);
  }
  if (!g_w1_stop && !g_w1_blk_stop && mc->m2_on) {
    w1_m2d_apply(&mc->m2_d); g_w1_c25 = mc->sv_c; mc->m2_on = 0u;
  }
}

/* 8-scalar b=11 flush-at-8 (exact active-range pbd, 1 reused mc & d_p09!). */
COLD_NOINLINE void w1_flush_b11_8_v53(w1_dfs_ctx_t *ctx, u32 n,
                                       u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7,
                                       u32 p1, u32 p00) {
  const w1_oc_t *oc = ctx->oc;
  if (!n || g_w1_stop || g_w1_blk_stop) return;
  w1_m2_cache_t mc;
  w1_pbd_t d_p2 = {0}, d_m1 = {0}, d_p09 = {0};
  w1_pb_t b_sv;
  u32 cl_el = g_w1_pb.EL10, cl_er = g_w1_pb.ER10, cl_al = g_w1_pb.AL6, cl_ar = g_w1_pb.AR6;
  for (u32 pi = 0u; pi < 2u; pi++) {
    if (pi) {
      g_w1_pb.EL10 = cl_el; g_w1_pb.ER10 = cl_er; g_w1_pb.AL6 = cl_al; g_w1_pb.AR6 = cl_ar;
      b_sv = g_w1_pb; W1_CAP_VOID(PB_P2); w1_pb_flip_lo(oc, 3u, 0x00011000u, p00 | 4u, 0); g_w1_hi_tag = 8u;
      w1_pbd_snap_xor_m(&d_p2, b_sv, 0xFFFFF000u, 0xFFFFF000u, 0u, 1u);
    }
    u32 pv = pi ? (p00 | 4u) : p00;
    u32 sv_c0 = 0u, sv_c1 = 0u;
    g_w1_c25 = w1_pb_c25_from_full(oc);
    for (u32 stp = 0u; stp < 4u; stp++) {
      if (stp == 1u) {
        sv_c0 = g_w1_c25; b_sv = g_w1_pb; W1_CAP_VOID(PB_P09_L);
        w1_pb_flip_lo(oc, 6u, 0x00700000u, pv ^ 9u, &g_w1_c25);
        w1_pbd_snap_xor_m(&d_p09, b_sv, 0x01FF8000u, 0x01F00000u, 1u, 1u);
      } else if (stp == 2u) {
        w1_pbd_undo_m(&d_p09, 0x00700000u, 1u, 1u); g_w1_c25 = sv_c0;
        b_sv = g_w1_pb; W1_CAP_VOID(PB_M1_L);
        w1_pb_flip_lo(oc, 4u, 0x00002000u, 0u, &g_w1_c25);
        w1_pbd_snap_xor_m(&d_m1, b_sv, 0x01FFE000u, 0x01FFE000u, 1u, 0u);
      } else if (stp == 3u) {
        sv_c1 = g_w1_c25; b_sv = g_w1_pb; W1_CAP_VOID(PB_P09_L);
        w1_pb_flip_lo(oc, 6u, 0x00700000u, pv ^ 9u, &g_w1_c25);
        w1_pbd_snap_xor_m(&d_p09, b_sv, 0x01FF8000u, 0x01F00000u, 1u, 1u);
      }
      w1_flush_b11_pass_v53(ctx, n, c0,c1,c2,c3,c4,c5,c6,c7, p1, p00, pi, stp >> 1u, stp & 1u, &mc);
      if (g_w1_stop || g_w1_blk_stop) return;
    }
    w1_pbd_undo_m(&d_p09, 0x00700000u, 1u, 1u); g_w1_c25 = sv_c1;
    w1_pbd_undo_m(&d_m1, 0x00002000u, 1u, 0u);
    if (pi) w1_pbd_undo_m(&d_p2, 0x00011000u, 0u, 1u);
  }
  g_w1_pb.EL10 = cl_el; g_w1_pb.ER10 = cl_er; g_w1_pb.AL6 = cl_al; g_w1_pb.AR6 = cl_ar;
}

COLD_NOINLINE void w1_flush_b8_v49(w1_dfs_ctx_t *ctx, u32 q7, u32 nbuf) {
  const w1_oc_t *oc = ctx->oc;
  if (!nbuf || g_w1_stop || g_w1_blk_stop) return;
  /* Cut E: read 20-bit named scalar regs (0 ab=3 RAM!). */
  u32 k0 = q7 ? g_w1_b8_1_0 : g_w1_b8_0_0, k1 = q7 ? g_w1_b8_1_1 : g_w1_b8_0_1;
  u32 k2 = q7 ? g_w1_b8_1_2 : g_w1_b8_0_2, k3 = q7 ? g_w1_b8_1_3 : g_w1_b8_0_3;
  u32 k4 = q7 ? g_w1_b8_1_4 : g_w1_b8_0_4, k5 = q7 ? g_w1_b8_1_5 : g_w1_b8_0_5;
  u32 k6 = q7 ? g_w1_b8_1_6 : g_w1_b8_0_6, k7 = q7 ? g_w1_b8_1_7 : g_w1_b8_0_7;
  W1_CAP_VOID(PB_RST); w1_make_p_blk_0(oc);
  if (q7) { W1_CAP_VOID(PB_Q7); w1_pb_flip_lo(oc, 1u, 0x0000d000u, 1u, 0); }
  for (u32 p1 = 0u; p1 < 2u; p1++) {
    for (u32 q9 = 0u; q9 < 2u; q9++) {
      u32 p4 = q7 ^ p1, p00 = (p1 << 1u) | ((q9 ^ p1) << 3u) | (p4 << 4u);
      W1_CAP_VOID(PB_P00); w1_pb_flip_lo(oc, 2u, g_w1_pb.w14 ^ w1_k86_w14_from_p(p00), p00, 0); g_w1_hi_tag = 0u;
      u32 c0=0u,c1=0u,c2=0u,c3=0u,c4=0u,c5=0u,c6=0u,c7=0u,nc=0u;
      for (u32 bi = 0u; bi < nbuf; bi++) {
        u32 pk = (bi==0u)?k0:(bi==1u)?k1:(bi==2u)?k2:(bi==3u)?k3:(bi==4u)?k4:(bi==5u)?k5:(bi==6u)?k6:k7;
        u32 ww8 = pk & 0x1FFu, st8 = (pk >> 12u) & 255u;
        u32 wb9 = (((ww8 >> 5u) & 1u) ^ ((pk >> 9u) & 1u) ^ (p1 ^ 1u));
        u32 ww9 = 0u, t10 = 0u, rcb10 = 0u, b_d = 9u, st_d = st8, pd10 = 0u, x10_s = 0u, w10_c = 0u, need_ld = 1u;
        for (;;) {
          if (need_ld) { _W1_SR_LD(9u); for (u32 _k = 9u; _k < b_d; _k++) _W1_SR_SH1; need_ld = 0u; }
          if (b_d == 10u) W1_CAP_VOID(LO_B10); else if (b_d == 11u) W1_CAP_VOID(LO_B11);
          u32 q0=0u, q1=0u, oq=0u, mk=0u;
          _W1_EQ_SR(0u, (b_d==9u)?1u:2u, wb9, rcb10, st_d, &q0, &q1, &oq, mk);
          if (b_d == 9u) {
            ww9 = ww8 | (wb9 << 9u); t10 = ((pk >> 9u) & 7u) | (oq << 3u);
            rcb10 = (((pk >> 10u) & 1u) & ((pk >> 11u) & 1u)) | oq;
            st_d = wb9 ? q1 : q0; b_d = 10u; _W1_SR_SH1;
          } else if (b_d == 10u) {
            if (!mk) break;
            if (mk == 3u) { x10_s = q1; pd10 = 1u; }
            w10_c = (mk & 1u) ? 0u : 1u; st_d = w10_c ? q1 : q0; b_d = 11u; _W1_SR_SH1;
          } else {
            for (u32 w11 = 0u; w11 < 2u; w11++) {
              if (!((mk >> w11) & 1u)) continue;
              W1_CAP_VOID(B11);
              u32 pk11 = (ww9 | (w10_c << 10u) | (w11 << 11u)) | (t10 << 12u) | (((w11 ? q1 : q0) & 255u) << 16u);
              c0=(nc==0u)?pk11:c0; c1=(nc==1u)?pk11:c1; c2=(nc==2u)?pk11:c2; c3=(nc==3u)?pk11:c3;
              c4=(nc==4u)?pk11:c4; c5=(nc==5u)?pk11:c5; c6=(nc==6u)?pk11:c6; c7=(nc==7u)?pk11:c7;
              nc++;
              if (nc == 8u) {
                w1_flush_b11_8_v53(ctx, 8u, c0,c1,c2,c3,c4,c5,c6,c7, p1, p00);
                nc = 0u;
                if (g_w1_stop || g_w1_blk_stop) return;
              }
            }
            if (!pd10) break;
            pd10 = 0u; w10_c = 1u; st_d = x10_s; b_d = 11u; need_ld = 1u;
          }
        }
      }
      if (nc && !g_w1_stop && !g_w1_blk_stop) w1_flush_b11_8_v53(ctx, nc, c0,c1,c2,c3,c4,c5,c6,c7, p1, p00);
      if (g_w1_stop || g_w1_blk_stop) return;
    }
  }
}

/* Single-site iterative b=0..8 (inlined zero-barrel-shift _W1_EQ_SR; ZERO w1_eq_pair_lo uframe!). */
ALWAYS_INLINE void w1_b8_push(u32 q7, u32 nb, u32 pk) {
  if (!q7) {
    if (nb==0u) g_w1_b8_0_0=pk; else if (nb==1u) g_w1_b8_0_1=pk; else if (nb==2u) g_w1_b8_0_2=pk; else if (nb==3u) g_w1_b8_0_3=pk;
    else if (nb==4u) g_w1_b8_0_4=pk; else if (nb==5u) g_w1_b8_0_5=pk; else if (nb==6u) g_w1_b8_0_6=pk; else g_w1_b8_0_7=pk;
  } else {
    if (nb==0u) g_w1_b8_1_0=pk; else if (nb==1u) g_w1_b8_1_1=pk; else if (nb==2u) g_w1_b8_1_2=pk; else if (nb==3u) g_w1_b8_1_3=pk;
    else if (nb==4u) g_w1_b8_1_4=pk; else if (nb==5u) g_w1_b8_1_5=pk; else if (nb==6u) g_w1_b8_1_6=pk; else g_w1_b8_1_7=pk;
  }
}
W1_API __attribute__((cold, noinline)) void w1_run_outer_128x512(const w1_oc_t *oc, w1_dfs_ctx_t *ctx) {
  if (g_w1_blk_stop) return;
  g_w1_c25 = 0u; g_w1_hi_tag = 0xFFu;
  w1_make_p_blk_0(oc); ctx->oc = oc;
  u32 nb8_0 = 0u, nb8_1 = 0u, d = 0u, dm = 1u, st = 1u, w = 0u, t = 0u, pend = 0u;
  u32 xs0=0u,xs1=0u,xs2=0u,xs3=0u,xs4=0u,xs5=0u,xs6=0u,xs7=0u;
  u32 xw0=0u,xw1=0u,xw2=0u,xw3=0u,xw4=0u,xw5=0u,xw6=0u,xw7=0u;
  u32 xt3=0u,xt4=0u,xt5=0u,xt6=0u,xt7=0u,xo3=0u,xo5=0u;
  w1_pbd_t d_q7 = {0}; u32 cl_el=0u, cl_er=0u, cl_al=0u, cl_ar=0u, q7_act = 0u, need_ld = 1u;
  for (;;) {
    u32 adv = 0u;
    if (d == 1u) W1_CAP_VOID(LO_B1);
    else if (d == 2u) W1_CAP_VOID(LO_B2);
    else if (d == 3u) W1_CAP_VOID(LO_B3);
    else if (d == 5u) W1_CAP_VOID(LO_B5);
    else if (d == 7u) W1_CAP_VOID(LO_B7);
    else if (d == 8u) {
      if (w & 128u) {
        cl_el=g_w1_pb.EL10; cl_er=g_w1_pb.ER10; cl_al=g_w1_pb.AL6; cl_ar=g_w1_pb.AR6;
        w1_pb_t b_q7 = g_w1_pb; W1_CAP_VOID(PB_Q7); w1_pb_flip_lo(oc, 1u, 0x0000d000u, 1u, 0);
        w1_pbd_snap_xor_m(&d_q7, b_q7, 0xFFFFFF00u, 0xFFFFF000u, 0u, 1u);
        q7_act = 1u; need_ld = 1u;
      }
      W1_CAP_VOID(LO_B8);
    }
    if (need_ld) { _W1_SR_LD(0u); for (u32 _k = 0u; _k < d; _k++) _W1_SR_SH1; need_ld = 0u; }
    u32 is0 = (d == 3u || d == 5u || d == 8u) ? 1u : 0u;
    u32 rcb = (d==2u)?1u:(d==4u)?((t&1u)^1u):(d>=6u)?((t>>1u)&1u):0u;
    u32 q0=0u, q1=0u, om=0u, mk=0u;
    _W1_EQ_SR(0u, is0 ? 3u : 2u, 0u, is0 ? 0u : rcb, st, &q0, &q1, &om, mk);
    if (is0) {
      u32 o0 = om & 1u, o1 = (om >> 1u) & 1u;
      if (d == 8u) {
        u32 u7 = (w >> 7u) & 1u;
        for (u32 u8 = 0u; u8 < 2u; u8++) {
          u32 pk = ((w | (u8 ? 256u : 0u)) | ((t | ((u8 ? o1 : o0) << 2u)) << 9u) | ((u8 ? q1 : q0) << 12u)) & 0xFFFFFu;
          u32 nbc;
          nbc = u7 ? (++nb8_1) : (++nb8_0); w1_b8_push(u7, nbc - 1u, pk);
          if (nbc == 8u) {
            w1_flush_b8_v49(ctx, u7, 8u);
            if (!u7) nb8_0 = 0u; else nb8_1 = 0u;
            if (g_w1_stop || g_w1_blk_stop) return;
            W1_CAP_VOID(PB_RST); w1_make_p_blk_0(oc);
            if (u7) { W1_CAP_VOID(PB_Q7); w1_pb_flip_lo(oc, 1u, 0x0000d000u, 1u, 0); }
          }
        }
        if (q7_act) {
          w1_pbd_undo_m(&d_q7, 0x0000d000u, 0u, 1u);
          g_w1_pb.EL10=cl_el; g_w1_pb.ER10=cl_er; g_w1_pb.AL6=cl_al; g_w1_pb.AR6=cl_ar;
          q7_act = 0u;
        }
      } else {
        u32 wn = w | dm;
        if (d == 3u) { xs3=q1; xw3=wn; xo3=o1; xt3=t; pend|=8u; t|=o0; }
        else { xs5=q1; xw5=wn; xo5=o1; xt5=t; pend|=32u; t|=(o0<<1u); }
        st = q0; d++; dm <<= 1u; adv = 1u;
      }
    } else if (mk) {
        u32 wn = w | dm;
        if (mk == 3u) {
          pend |= dm;
          if (d==0u) { xs0=q1; xw0=wn; }
          else if (d==1u) { xs1=q1; xw1=wn; }
          else if (d==2u) { xs2=q1; xw2=wn; }
          else if (d==4u) { xs4=q1; xw4=wn; xt4=t; }
          else if (d==6u) { xs6=q1; xw6=wn; xt6=t; }
          else { xs7=q1; xw7=wn; xt7=t; }
        }
        if (mk & 1u) st = q0; else { st = q1; w = wn; }
        d++; dm <<= 1u; adv = 1u;
    }
    if (adv) { _W1_SR_SH1; }
    else {
      if (g_w1_stop || g_w1_blk_stop || !pend) break;
      need_ld = 1u;
      if (pend & 128u) { pend^=128u; d=8u; dm=256u; st=xs7; w=xw7; t=xt7; }
      else if (pend & 64u) { pend^=64u; d=7u; dm=128u; st=xs6; w=xw6; t=xt6; }
      else if (pend & 32u) { pend^=32u; d=6u; dm=64u; st=xs5; w=xw5; t=xt5|(xo5<<1u); }
      else if (pend & 16u) { pend^=16u; d=5u; dm=32u; st=xs4; w=xw4; t=xt4; }
      else if (pend & 8u) { pend^=8u; d=4u; dm=16u; st=xs3; w=xw3; t=xt3|xo3; }
      else if (pend & 4u) { pend^=4u; d=3u; dm=8u; st=xs2; w=xw2; t=0u; }
      else if (pend & 2u) { pend^=2u; d=2u; dm=4u; st=xs1; w=xw1; t=0u; }
      else { pend^=1u; d=1u; dm=2u; st=xs0; w=xw0; t=0u; }
    }
  }
  if (nb8_0 && !g_w1_stop && !g_w1_blk_stop) w1_flush_b8_v49(ctx, 0u, nb8_0);
  if (nb8_1 && !g_w1_stop && !g_w1_blk_stop) w1_flush_b8_v49(ctx, 1u, nb8_1);
}
#undef _W1_SR_LD
#undef _W1_SR_SH1
#undef _W1_EQ_SR

#endif

typedef struct { u64 win_lo; u32 mode_recon, A0_tgt, B0_tgt; const w1_oc_t *oc; } w1_cb_ud_t;
COLD_NOINLINE void w1_on_eq12_cb(u32 p5, u32 m4, u32 t9, u32 w13, void *ud_raw) {
  w1_cb_ud_t *ud = (w1_cb_ud_t *)ud_raw;
  if (g_w1_stop || g_win_eq12 >= P1_CAP_EQ12_WIN || g_win_f12 >= P1_CAP_F12_BW) return;
  g_win_eq12++;
  if (ud->mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
  const w1_oc_t *oc = ud->oc; /* direct single global g_w1_pb (0 pointer select!) */
  u32 did = k86_did_from_t(t9), d12_tw = k86_rc_from_t(t9) - g_pre_dw4_r;
  u32 f12_vv = k86_vv_u_from_t(t9), d11_val = k86_d11_at(did);
  /* Recompute EL10..T9R from (oc, g_w1_pb.w14) since m2_lo XOR-delta kept them clean (0.002/o!). */
  u32 _el10 = oc->h_EL10 - g_w1_pb.w14, _er10 = oc->h_ER10 - g_w1_pb.w14;
  u32 _al6 = _el10 - oc->h_T10L, _ar6 = _er10 - oc->h_T10R;
  g_w1_pb.EL10 = _el10; g_w1_pb.ER10 = _er10; g_w1_pb.AL6 = _al6; g_w1_pb.AR6 = _ar6;
  g_w1_pb.T9L = oc->h_T9L - w1_MAJ(oc->AL8, oc->AL7, _al6);
  g_w1_pb.T9R = oc->h_T9R - w1_MAJ(oc->AR8, oc->AR7, _ar6);
  u32 EL9_b = g_w1_pb.EL9 - 1u, ER9_b = g_w1_pb.ER9 - 1u;
  w1_eq12_p_t q12; w1_eq12_prep32(oc, w13, t9, &q12);
  (void)d12_tw; (void)d11_val;
  lsbeq_t eq12_not = {g_w1_pb.AR6, (ER9_b - w13) - g_w1_pb.T9R, g_w1_pb.AL6, (EL9_b - w13) - g_w1_pb.T9L, g_w1_pb.ER10, ER9_b - w13, g_w1_pb.EL10, EL9_b - w13, q12.CA1, q12.CA2, q12.CE1, q12.CE2, q12.rhs12};
  u32 n12 = extract_f12_bitslice_direct(eq12_not, t9, f12_vv, ud->mode_recon ? 0u : 1u);
  if (n12 == 0u) return;
  g_surv_f12.AL8 = oc->AL8; g_surv_f12.AR8 = oc->AR8; g_surv_f12.AL7 = oc->AL7; g_surv_f12.AR7 = oc->AR7;
  g_surv_f12.AL6 = g_w1_pb.AL6; g_surv_f12.AR6 = g_w1_pb.AR6;
  g_surv_f12.EL11 = oc->EL11; g_surv_f12.ER11 = oc->ER11; g_surv_f12.EL10 = g_w1_pb.EL10; g_surv_f12.ER10 = g_w1_pb.ER10;
  g_surv_f12.T1_12_L = oc->T12L; g_surv_f12.T1_12_R = oc->T12R; g_surv_f12.T1_11_L = oc->T11L; g_surv_f12.T1_11_R = oc->T11R;
  g_surv_f12.T1_10_L = oc->h_T10L; g_surv_f12.T1_10_R = oc->h_T10R; g_surv_f12.T1_9_L = g_w1_pb.T9L; g_surv_f12.T1_9_R = g_w1_pb.T9R;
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
            ctx.ud = &ud;
            w1_run_outer_128x512(&oc, &ctx);
          }
        }
      }
    }
  }
  return g_w1_stop ? (mode_recon ? g_r40_found : 1u) : 0u;
}

/* v5.1: fixed-address 19-plane d3 u32 tape requires NO per-chunk sentinel pad and NO repack! */
ALWAYS_INLINE void phase1_sort_and_pack_ef(void) { }

/* Exact Q=46 Bellman stopping ladder (0 B .rodata, 0 memory reads, 0 float/double). */
#if R40_V53_ENABLE_BENCH
LOCAL_NOINLINE u64 r40_v53_askbw_thr_q46(u32 t) {
  if (t == 0u || t >= 100u) return 0x7FFFFFFFFFFFFFFFULL;
  return 0x0000400000000000ULL;
}

LOCAL_NOINLINE u32 r40_v53_kept_clears_thr(u32 kept, u32 t) {
  if (kept >= R40_MAX_CORES) return 1u;
  if (kept == 0u || t == 0u || t >= R40_V53_N_CHUNKS) return 0u;
  v53_u128_t lhs; lhs.lo = ((u64)kept) << 46u; lhs.hi = ((u64)kept) >> 18u;
  v53_u128_t rhs = v53_u128_mul64(r40_v53_askbw_thr_q46(t), (u64)R40_MAX_CORES);
  return v53_u128_lt(lhs, rhs) ? 0u : 1u;
}

LOCAL_NOINLINE u64 r40_v53_sm64(u64 *st) {
  u64 s = (*st) + 0x9E3779B97F4A7C15ULL; *st = s;
  s = (s ^ (s >> 30u)) * 0xBF58476D1CE4E5B9ULL;
  s = (s ^ (s >> 27u)) * 0x94D049BB133111EBULL;
  return s ^ (s >> 31u);
}

static u32 g_v53_bench_used = 0u, g_v53_bench_last_hits = 0u, g_v53_bench_last_f25 = 0u, g_v53_stop_chunk = 0u;
static u64 g_v53_p2_macros_used = 0ULL;
static v53_u128_t g_v53_last_b_rem = { 0ULL, 0ULL };

static __attribute__((cold, noinline, unused)) u32 r40_v53_bench_core_2p44(u64 win_lo, u32 a39, u32 a38, u32 log2_trials, u32 thr_hits) {
  if (g_v53_bench_used >= R40_V53_BENCH_CAP_CHUNK) return 0u;
  g_v53_bench_used++;
  u64 n_trials = (log2_trials >= 63u) ? (1ULL << 62u) : (1ULL << log2_trials);
  u64 st = R40_V53_BENCH_SEED ^ win_lo ^ (((u64)a39) << 32u) ^ (u64)a38;
  u32 hits = 0u, f25 = 0u, tgt_a = a39 + SHA256_IV_0, tgt_b = a38 + SHA256_IV_1;
  u32 d11_0 = g_pre_d11_0, w16_0 = g_pre_w16_0, dw15 = g_pre_dw15;
  for (u64 ti = 0ULL; ti < n_trials; ti++) {
    u64 r0 = r40_v53_sm64(&st), r1 = r40_v53_sm64(&st), r2 = r40_v53_sm64(&st);
    u64 r3 = r40_v53_sm64(&st), r4 = r40_v53_sm64(&st);
    state8_t sL, sR;
    sL.w[0] = tgt_a; sL.w[1] = tgt_b; sL.w[2] = (u32)r0; sL.w[3] = (u32)(r0 >> 32u);
    sL.w[4] = (u32)r1; sL.w[5] = (u32)(r1 >> 32u); sL.w[6] = (u32)r2; sL.w[7] = (u32)(r2 >> 32u);
    sR = sL;
    u32 wl17 = (u32)r3, wl18 = (u32)(r3 >> 32u), wl19 = (u32)r4, wl20 = (u32)(r4 >> 32u);
    u32 wr17 = wl17 + dw15, wr18 = wl18, wr19 = wl19, wr20 = wl20 + d11_0;
    u32 f25_ok = (u32)(((cold_s1(wl20 + 0x80000000u) - cold_s1(wl20)) & 0x7u) == 0u);
    u32 w_a = wl17, w_b = wl18, w_c = wl19, w_d = wl20, x_a = wr17, x_b = wr18, x_c = wr19, x_d = wr20;
    for (u32 r = 17u; r < 40u; r++) {
      u32 kr = sha256_k40_at(r), nwL, nwR;
      if (r < 21u) {
        nwL = (r == 17u) ? (wl17 ^ w16_0) : (r == 18u) ? wl18 : (r == 19u) ? wl19 : wl20;
        nwR = (r == 17u) ? (wr17 ^ w16_0) : (r == 18u) ? wr18 : (r == 19u) ? wr19 : wr20;
      } else {
        nwL = cold_s1(w_d) + w_b + cold_s0(w_a) + w_c; nwR = cold_s1(x_d) + x_b + cold_s0(x_a) + x_c;
        w_a = w_b; w_b = w_c; w_c = w_d; w_d = nwL; x_a = x_b; x_b = x_c; x_c = x_d; x_d = nwR;
      }
      sL = sha256_round_val(sL, nwL, kr); sR = sha256_round_val(sR, nwR, kr);
    }
    u32 eq_hi = (u32)((((sL.w[0] ^ sR.w[0]) | (sL.w[4] ^ sR.w[4])) & 0xFFFF0000u) == 0u);
    hits += eq_hi; f25 += (eq_hi & f25_ok);
  }
  g_v53_bench_last_hits = hits; g_v53_bench_last_f25 = f25;
  return (hits >= thr_hits) ? 1u : 0u;
}

#if R40_V53_USE_K4_ASSOC
LOCAL_NOINLINE u32 r40_v53_k4_lookup(u16 key16, u32 is_hit) {
  u32 n = g_v53_k4_n;
  u32 m0 = (n > 0u && g_v53_k4_0 == key16) ? 1u : 0u;
  u32 m1 = (n > 1u && g_v53_k4_1 == key16) ? 1u : 0u;
  u32 m2 = (n > 2u && g_v53_k4_2 == key16) ? 1u : 0u;
  u32 m3 = (n > 3u && g_v53_k4_3 == key16) ? 1u : 0u;
  u32 l_ = g_w1c_DM_CMP.l9; l_ = (l_ >> 1u) ^ ((l_ & 1u) ? 0x108u : 0u); g_w1c_DM_CMP.l9 = l_;
  if (l_ == 1u) w1_cap_slow(&g_w1c_DM_CMP, P1_W1_CAP_DM_CMP_HI);
  if (m0 | m1 | m2 | m3) {
    u32 idx_m = m0 ? 0u : (m1 ? 1u : (m2 ? 2u : 3u));
    if (is_hit) g_v53_k4_hit |= (1u << idx_m);
    return ((g_v53_k4_hit >> idx_m) & 1u) ? 0u : 1u;
  }
  if (n < 4u) {
    u32 li_ = g_w1c_DM_INS.l9; li_ = (li_ >> 1u) ^ ((li_ & 1u) ? 0x108u : 0u); g_w1c_DM_INS.l9 = li_;
    if (li_ == 1u) w1_cap_slow(&g_w1c_DM_INS, P1_W1_CAP_DM_INS_HI);
    g_v53_k4_0 = (n == 0u) ? key16 : g_v53_k4_0;
    g_v53_k4_1 = (n == 1u) ? key16 : g_v53_k4_1;
    g_v53_k4_2 = (n == 2u) ? key16 : g_v53_k4_2;
    g_v53_k4_3 = (n == 3u) ? key16 : g_v53_k4_3;
    if (is_hit) g_v53_k4_hit |= (1u << n);
    g_v53_k4_n = n + 1u;
  }
  return 0u;
}
#endif

COLD_NOINLINE v53_u128_t phase1_collect_routeB_cores_askbw(v53_u128_t b_tot_in, v53_u128_t db_p1_in, u64 g_p1_win_in) {
  p1_ef_reset(); g_v53_bench_dropped = 0u; g_v53_stop_chunk = R40_V53_N_CHUNKS;
  v53_u128_t b_rem = b_tot_in, g_win = { g_p1_win_in, 0ULL };
  u64 lo = 0ULL;
  for (u32 t = 1u; t <= R40_V53_N_CHUNKS; t++) {
    v53_u128_t chunk_cap = v53_u128_min(db_p1_in, b_rem), chunk_rem = chunk_cap;
    g_v53_bench_used = 0u;
    while (!v53_u128_lt(chunk_rem, g_win) && g_ncores < R40_MAX_CORES && g_ef_ins_attempts < R40_EF_INS_CAP) {
      chunk_rem = v53_u128_sub(chunk_rem, g_win);
      if ((lo & 0xFFFFFFFFFFFULL) == 0ULL) {
        g_sup_eq12_lo = 0ULL; g_sup_eq12_hi = 0ULL; g_sup_ext11 = 0ULL; g_sup_bw_eq10 = 0ULL;
        g_sup_eq10 = 0ULL; g_sup_s3_calls = 0ULL; g_sup_cheq2 = 0ULL; g_sup_r5 = 0ULL;
      }
      (void)phase1_run_window(lo, 0u, 0u, 0u); lo++;
    }
    b_rem = v53_u128_sub(b_rem, chunk_cap);
    if (t < R40_V53_N_CHUNKS && (g_ncores >= R40_MAX_CORES || r40_v53_kept_clears_thr(g_ncores, t))) {
      g_v53_stop_chunk = t; break;
    }
  }
  phase1_sort_and_pack_ef(); g_v53_last_b_rem = b_rem; return b_rem;
}

#endif

static __attribute__((cold, noinline, unused)) u32 phase1_collect_routeB_cores(void) {
#if R40_V53_ENABLE_BENCH
  v53_u128_t b_tot = { R40_V53_B_TOT_LO, R40_V53_B_TOT_HI };
  v53_u128_t db_p1 = { R40_V53_DB_P1_LO, R40_V53_DB_P1_HI };
  (void)phase1_collect_routeB_cores_askbw(b_tot, db_p1, R40_V53_G_P1_WIN);
#else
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
#endif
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
#ifndef R40V4_C28Z_H
#define R40V4_C28Z_H
/*
 * Compact freestanding C99 R=40 P2 v4 (z=16, c28=0, c27=0, c3=0, odd w14 => 2^111 draws!):
 *   w15 free_bits = [0..7, 16, 25, 26..31] (0xfe0100ffu, 16 bits)
 *   batch_off (2b snake Gray) = {16, 25}
 *   bl8 (200-step snake Gray8) = [0, 1, 2, 3, 6, 4, 7, 5] (cheapest-first at Gray LSB!)
 *   hi6 (inner unified 5-level DFS + paired bit 31) = [26, 27, 28, 29, 30, 31]
 *   w14 = (cw14 << 1u) | 1u (strictly odd => 100% disjoint from R=40 P1 (w14 & 0x1FFu) == 0x1EAu)
 *   Ports all bcfe6e27 v4 wins (bh-hoisted r=16, CT sflip + b=30 mod-4 fusion, r=17/18 prefix
 *   + pair-shared col-6, sparse prop_sp_step, p37_k+add6v, p38_k+add8v, sparse w28=add2_sp)!
 *   Firewall: ZERO t64_t, ZERO switch(idx), ZERO '[', ZERO __builtin_*, ZERO static arrays,
 *             ZERO fn ptrs, <stdint.h> only, constant-time!
 */
#include <stdint.h>

typedef uint32_t rw4_u32;

#ifndef RW4_AI
#if defined(__GNUC__) || defined(__clang__)
#define RW4_AI static __inline__ __attribute__((always_inline, unused))
#else
#define RW4_AI static __inline__
#endif
#endif
#ifndef RW4_NI
#if defined(__GNUC__) || defined(__clang__)
#if defined(__clang__)
#define RW4_NI static __attribute__((noinline, minsize))
#define RW4_CNI static __attribute__((cold, noinline, minsize))
#else
#define RW4_NI static __attribute__((noinline))
#define RW4_CNI static __attribute__((cold, noinline))
#endif
#else
#define RW4_NI static
#define RW4_CNI static
#endif
#endif

#ifdef R40W4_COUNT_GATES
static uint64_t g_rw4_and = 0ULL;
static uint64_t g_rw4_xor = 0ULL;
#define RW4_GA(n) (g_rw4_and += (uint64_t)(n))
#define RW4_GX(n) (g_rw4_xor += (uint64_t)(n))
#else
#define RW4_GA(n) ((void)0)
#define RW4_GX(n) ((void)0)
#endif

#define RW4_M_W17    0x003f7f80u
#define RW4_M_W19    0xfff00fc0u
#define RW4_M_W21    0x07cfffffu
#define RW4_M_W23    0xffcff000u
#define RW4_M_W24    0x007eff00u
#define RW4_M_S0W15  0x1ff83f00u
#define RW4_A_W15    0xfe0100ffu
#define RW4_A_W17    0xa07fffc0u
#define RW4_A_W19    0xfff85fffu
#define RW4_A_W21    0x2fdfffffu
#define RW4_A_W23    0xfffff01fu
#define RW4_A_W24    0x40ffff80u
#define RW4_A_W25    0xfe3fffffu
#define RW4_A_W27    0xffffffffu
#define RW4_A_S015   0xffffff9fu
#define RW4_A_S017   0xffffffffu
#define RW4_A_S019   0xffffffffu
#define RW4_A_S023   0xffffffffu
#define RW4_A_S124   0xfff03fffu
#define RW4_A_S127   0xffffffffu
#define RW4_K19      0x240ca1ccu
#define RW4_K37      0x766a0abbu
#define RW4_K38      0x81c2c92eu

RW4_AI rw4_u32 rw4_rr(rw4_u32 x,rw4_u32 n){return (x>>n)|(x<<(32u-n));}
RW4_AI rw4_u32 rw4_S0(rw4_u32 x){RW4_GX(64u);return rw4_rr(x,2u)^rw4_rr(x,13u)^rw4_rr(x,22u);}
RW4_AI rw4_u32 rw4_S1(rw4_u32 x){RW4_GX(64u);return rw4_rr(x,6u)^rw4_rr(x,11u)^rw4_rr(x,25u);}
RW4_AI rw4_u32 rw4_s0(rw4_u32 x){RW4_GX(61u);return rw4_rr(x,7u)^rw4_rr(x,18u)^(x>>3u);}
RW4_AI rw4_u32 rw4_s1(rw4_u32 x){RW4_GX(54u);return rw4_rr(x,17u)^rw4_rr(x,19u)^(x>>10u);}
RW4_AI rw4_u32 rw4_ch(rw4_u32 e,rw4_u32 f,rw4_u32 g){RW4_GA(32u);RW4_GX(64u);return g^(e&(f^g));}
RW4_AI rw4_u32 rw4_chx(rw4_u32 e,rw4_u32 g,rw4_u32 xef){RW4_GA(32u);RW4_GX(32u);return g^(e&xef);}
RW4_AI rw4_u32 rw4_maj_x(rw4_u32 a,rw4_u32 b,rw4_u32 xbc,rw4_u32 *xn){RW4_GA(32u);RW4_GX(64u);rw4_u32 t=a^b;*xn=t;return b^(t&xbc);}
RW4_AI void rw4_fa1(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 *s,rw4_u32 *co){RW4_GA(1u);RW4_GX(4u);rw4_u32 t=a^b;*s=t^c;*co=a^(t&(a^c));}
RW4_AI void rw4_ha1(rw4_u32 a,rw4_u32 b,rw4_u32 *s,rw4_u32 *co){RW4_GA(1u);RW4_GX(1u);*s=a^b;*co=a&b;}
RW4_AI void rw4_csa32(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 *s,rw4_u32 *co){RW4_GA(31u);RW4_GX(126u);rw4_u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
RW4_AI void rw4_csa32_c0z(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 *s,rw4_u32 *co){RW4_GA(31u);RW4_GX(123u);rw4_u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
RW4_AI rw4_u32 rw4_add32(rw4_u32 a,rw4_u32 b){RW4_GA(31u);RW4_GX(123u);return a+b;}
RW4_AI rw4_u32 rw4_add32_lsb0(rw4_u32 a,rw4_u32 b){RW4_GA(30u);RW4_GX(119u);return a+b;}
RW4_AI rw4_u32 rw4_add32_lsb1(rw4_u32 a,rw4_u32 b){RW4_GA(29u);RW4_GX(115u);return a+b;}
RW4_AI rw4_u32 rw4_add3v(rw4_u32 a,rw4_u32 b,rw4_u32 c){rw4_u32 s,co;rw4_csa32(a,b,c,&s,&co);return rw4_add32_lsb0(s,co);}
RW4_AI rw4_u32 rw4_add3_k_c(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 kv){rw4_u32 s0,c0,s1,c1,t=a^b;RW4_GA(31u);RW4_GX(32u);s0=t^kv;c0=((a&b)|(kv&t))<<1u;rw4_csa32_c0z(s0,c,c0,&s1,&c1);return rw4_add32_lsb0(s1,c1);}

/* Exact 2-tree Wallace 6-input adder (152A + 612X = 764g, saves 56g vs add6_k=820g on r=37!). */
RW4_NI rw4_u32 rw4_add6v(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 d,rw4_u32 e,rw4_u32 f){
    rw4_u32 s0,c0,s1,c1,s2,c2,s3,c3;
    rw4_csa32(a,b,c,&s0,&c0);
    rw4_csa32(d,e,f,&s1,&c1);
    rw4_csa32_c0z(s0,s1,c0,&s2,&c2);
    {rw4_u32 t=s2^c1;s3=t^c2;c3=(s2^(t&(s2^c2)))<<1u;RW4_GA(30u);RW4_GX(122u);}
    return rw4_add32_lsb1(s3,c3);
}

/* Exact 3-tree Wallace 8-input adder (213A + 857X = 1,070g, saves 54g vs add8_k=1,124g on r=38!). */
RW4_NI rw4_u32 rw4_add8v(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 d,rw4_u32 e,rw4_u32 f,rw4_u32 g,rw4_u32 h){
    rw4_u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;
    rw4_csa32(a,b,c,&s0,&c0);
    rw4_csa32(d,e,f,&s1,&c1);
    /* Layer 2: (s0,s1,g) and (c0,c1,h) [c0[0]=c1[0]=0 -> col0 is 1X s2[0]=s0[0]^s1[0]^g[0], c3[0]=0!] */
    rw4_csa32(s0,s1,g,&s2,&c2);
    {rw4_u32 t=c0^c1;s3=t^h;c3=(c0^(t&(c0^h)))<<1u;RW4_GA(30u);RW4_GX(122u);}
    /* Layer 3: (s2,s3,c2) [c2[0]=0] -> (s4,c4) [c4[0]=0]; then (s4,c3,c4) [c3[0]=c4[0]=0] -> (s5,c5) [c5[1:0]=0]! */
    rw4_csa32_c0z(s2,s3,c2,&s4,&c4);
    {rw4_u32 t=s4^c3;s5=t^c4;c5=(s4^(t&(s4^c4)))<<1u;RW4_GA(30u);RW4_GX(122u);}
    return rw4_add32_lsb1(s5,c5);
}

/* Exact r=17 add3v reusing hoisted 6-bit sc05 and pair-shared col-6 (s6, cm7). */
RW4_NI rw4_u32 rw4_add3v_r17p(rw4_u32 s17,rw4_u32 S1v,rw4_u32 chv,rw4_u32 sc05,rw4_u32 s6,rw4_u32 cm7){
    rw4_u32 out=0u,ct=0u,cm=cm7,i,sm;
    rw4_ha1(sc05&1u,S1v&1u,&sm,&ct);out|=sm;
    for(i=1u;i<6u;i++){rw4_fa1((sc05>>i)&1u,(S1v>>i)&1u,ct,&sm,&ct);out|=sm<<i;}
    {rw4_u32 t6;rw4_fa1(s6,(S1v>>6u)&1u,ct,&t6,&ct);out|=t6<<6u;}
    for(i=7u;i<31u;i++){
        rw4_u32 s_i,cm_n,t_i;
        rw4_fa1((s17>>i)&1u,(chv>>i)&1u,(S1v>>i)&1u,&s_i,&cm_n);
        rw4_fa1(s_i,cm,ct,&t_i,&ct);
        out|=t_i<<i;cm=cm_n;
    }
    RW4_GX(4u);
    out|=(((s17>>31u)^(chv>>31u)^(S1v>>31u)^cm^ct)&1u)<<31u;
    return out;
}

RW4_NI rw4_u32 rw4_add2_sp(rw4_u32 a,rw4_u32 b,rw4_u32 wm){
    rw4_u32 out=0u,c=0u,cnz=0u,i;
    for(i=0u;i<32u;i++){
        rw4_u32 ai=(a>>i)&1u,hb=(wm>>i)&1u,bi=hb?((b>>i)&1u):0u;
        if(!hb&&!cnz)out|=ai<<i;
        else if(!hb){if(i==31u){RW4_GX(1u);out|=(ai^c)<<31u;}else{rw4_u32 sm,co;rw4_ha1(ai,c,&sm,&co);out|=sm<<i;c=co;}}
        else if(!cnz){if(i==31u){RW4_GX(1u);out|=(ai^bi)<<31u;}else{rw4_u32 sm,co;rw4_ha1(ai,bi,&sm,&co);out|=sm<<i;c=co;cnz=1u;}}
        else{if(i==31u){RW4_GX(2u);out|=(ai^bi^c)<<31u;}else{rw4_u32 sm,co;rw4_fa1(ai,bi,c,&sm,&co);out|=sm<<i;c=co;}}
    }
    return out;
}

RW4_NI rw4_u32 rw4_add4_k_sp(rw4_u32 a,rw4_u32 b,rw4_u32 c,rw4_u32 wk,rw4_u32 kv,rw4_u32 wm){
    rw4_u32 out=0u,cstk=0u,nc=0u,i;
    for(i=0u;i<32u;i++){
        rw4_u32 vstk=((a>>i)&1u)|(((b>>i)&1u)<<1u)|(((c>>i)&1u)<<2u),nv=3u,hk=(kv>>i)&1u;
        rw4_u32 ocstk=0u,onc=0u,sm,co;
        if((wm>>i)&1u){vstk|=((wk>>i)&1u)<<nv;nv++;}
        while(nc){vstk|=(cstk&1u)<<nv;cstk>>=1u;nv++;nc--;}
        while(nv+hk>=3u){
            rw4_u32 x=vstk&1u,y=(vstk>>1u)&1u;
            if(hk){
                vstk>>=2u;nv-=2u;hk=0u;
                if(i==31u){RW4_GX(1u);sm=x^y^1u;}else{RW4_GA(1u);RW4_GX(1u);sm=x^y^1u;ocstk=(ocstk<<1u)|(x|y);onc++;}
            }else{
                rw4_u32 z=(vstk>>2u)&1u;vstk>>=3u;nv-=3u;
                if(i==31u){RW4_GX(2u);sm=x^y^z;}else{rw4_fa1(x,y,z,&sm,&co);ocstk=(ocstk<<1u)|co;onc++;}
            }
            vstk|=sm<<nv;nv++;
        }
        if(nv+hk==2u){
            rw4_u32 x=vstk&1u,y=(vstk>>1u)&1u;
            if(hk){sm=x^1u;if(i<31u){ocstk=(ocstk<<1u)|x;onc++;}}
            else if(i==31u){RW4_GX(1u);sm=x^y;}
            else{rw4_ha1(x,y,&sm,&co);ocstk=(ocstk<<1u)|co;onc++;}
            out|=sm<<i;
        }else out|=(hk?1u:(vstk&1u))<<i;
        cstk=ocstk;nc=onc;
    }
    return out;
}

RW4_NI rw4_u32 rw4_add3_sp(rw4_u32 a,rw4_u32 b,rw4_u32 wk,rw4_u32 wm){
    rw4_u32 out=0u,cstk=0u,nc=0u,i;
    for(i=0u;i<32u;i++){
        rw4_u32 vstk=((a>>i)&1u)|(((b>>i)&1u)<<1u),nv=2u;
        rw4_u32 ocstk=0u,onc=0u,sm,co;
        if((wm>>i)&1u){vstk|=((wk>>i)&1u)<<nv;nv++;}
        while(nc){vstk|=(cstk&1u)<<nv;cstk>>=1u;nv++;nc--;}
        while(nv>=3u){
            rw4_u32 x=vstk&1u,y=(vstk>>1u)&1u,z=(vstk>>2u)&1u;vstk>>=3u;nv-=3u;
            if(i==31u){RW4_GX(2u);sm=x^y^z;}else{rw4_fa1(x,y,z,&sm,&co);ocstk=(ocstk<<1u)|co;onc++;}
            vstk|=sm<<nv;nv++;
        }
        if(nv==2u){
            rw4_u32 x=vstk&1u,y=(vstk>>1u)&1u;
            if(i==31u){RW4_GX(1u);sm=x^y;}else{rw4_ha1(x,y,&sm,&co);ocstk=(ocstk<<1u)|co;onc++;}
            out|=sm<<i;
        }else out|=(vstk&1u)<<i;
        cstk=ocstk;nc=onc;
    }
    return out;
}

RW4_NI rw4_u32 rw4_add_const_rng(rw4_u32 x,rw4_u32 kv,rw4_u32 lo){
    rw4_u32 out=x&((1u<<lo)-1u),c=0u,st=0u,i;
    for(i=lo;i<32u;i++){
        rw4_u32 xi=(x>>i)&1u,ki=(kv>>i)&1u;
        if(!st){if(!ki)out|=xi<<i;else{out|=(xi^1u)<<i;c=xi;st=1u;}}
        else if(i==31u){RW4_GX(1u);out|=(xi^ki^c)<<31u;}
        else if(!ki){rw4_u32 si,co;rw4_ha1(xi,c,&si,&co);out|=si<<i;c=co;}
        else{RW4_GA(1u);RW4_GX(1u);out|=(xi^c^1u)<<i;c=xi|c;}
    }
    return out;
}
RW4_AI rw4_u32 rw4_add_const_full(rw4_u32 x,rw4_u32 kv){return rw4_add_const_rng(x,kv,0u);}
RW4_NI rw4_u32 rw4_add_top_c(rw4_u32 x,rw4_u32 q){
    if(!q)return x;
    rw4_u32 kv=q<<26u,out=x&0x03ffffffu,c=0u,st=0u;
    for(rw4_u32 i=26u;i<32u;i++){
        rw4_u32 xi=(x>>i)&1u,ki=(kv>>i)&1u;
        if(!st){if(!ki)out|=xi<<i;else{out|=(xi^1u)<<i;c=xi;st=1u;}}
        else if(i==31u){RW4_GX(1u);out|=(xi^ki^c)<<31u;}
        else if(!ki){rw4_u32 si,co;rw4_ha1(xi,c,&si,&co);out|=si<<i;c=co;}
        else{RW4_GA(1u);RW4_GX(1u);out|=(xi^c^1u)<<i;c=xi|c;}
    }
    return out;
}

typedef struct {rw4_u32 a,b,s,c,p;} rw4_prop_t;
typedef struct {rw4_u32 ak,bk,p,s0,c0,p0,s,c1;} rw4_prop3k_t;
typedef struct {rw4_u32 w17,w19,w21,w23,w25,w27,s1w24,s1w25,s1w27,s0w15,s0w17,s0w19,s0w21,s0w23;} rw4_lin_t;
typedef struct {rw4_u32 a15,b15,c15,e15,f15,g15,a16_b0,e16_b0,c26,c29,c_r16,c_r17,c_r18,ef15_x,ab15_x,cr16p,dr16p,w14;} rw4_bh_t;
typedef struct {rw4_u32 w15_0,w14,a16_0,e16_0,xab16_lo,xef16_lo,c_r17_h,c_r18_h,c_r19_h,c26_h,c29_h;rw4_lin_t lin0;} rw4_sh_t;
typedef struct {rw4_u32 e16_top,a16_top,S1v,S0v,e17,a17;} rw4_r16_st_t;
typedef struct {rw4_u32 ch05,mj05,sc05,xab05,xef05,c_sc,c_sc_bits;} rw4_r17p_t;
typedef struct {
    rw4_prop_t p17h,p19h,p17,p19,p29,p31,p32,p34;
    rw4_prop3k_t p26,p30,p37,p38;
    rw4_r16_st_t st0;
    rw4_u32 e16_k19;
} rw4_gray_t;
/* Live DFS node for 10 inner trees (NO t64_t, NO switch, NO array!). */
typedef struct {
    rw4_prop_t p17,p19,p29,p31,p32,p34;
    rw4_prop3k_t p26,p30,p37,p38;
} rw4_tnode_t;

RW4_AI void rw4_copy_prop(rw4_prop_t *d,const rw4_prop_t *s){d->a=s->a;d->b=s->b;d->s=s->s;d->c=s->c;d->p=s->p;}
RW4_AI void rw4_copy_p3k(rw4_prop3k_t *d,const rw4_prop3k_t *s){d->ak=s->ak;d->bk=s->bk;d->p=s->p;d->s0=s->s0;d->c0=s->c0;d->p0=s->p0;d->s=s->s;d->c1=s->c1;}
RW4_AI void rw4_copy_lin(rw4_lin_t *d,const rw4_lin_t *s){d->w17=s->w17;d->w19=s->w19;d->w21=s->w21;d->w23=s->w23;d->w25=s->w25;d->w27=s->w27;d->s1w24=s->s1w24;d->s1w25=s->s1w25;d->s1w27=s->s1w27;d->s0w15=s->s0w15;d->s0w17=s->s0w17;d->s0w19=s->s0w19;d->s0w21=s->s0w21;d->s0w23=s->s0w23;}
RW4_AI void rw4_copy_r16(rw4_r16_st_t *d,const rw4_r16_st_t *s){d->e16_top=s->e16_top;d->a16_top=s->a16_top;d->S1v=s->S1v;d->S0v=s->S0v;d->e17=s->e17;d->a17=s->a17;}

RW4_AI void rw4_init_b0(rw4_u32 c26,rw4_u32 c29,rw4_u32 cw14,
    rw4_u32 *w0,rw4_u32 *w1,rw4_u32 *w2,rw4_u32 *w3,rw4_u32 *w4,rw4_u32 *w5,rw4_u32 *w6,rw4_u32 *w7,
    rw4_u32 *w8,rw4_u32 *w9,rw4_u32 *w10,rw4_u32 *w11,rw4_u32 *w12,rw4_u32 *w13,rw4_u32 *w14,rw4_u32 *w15){
    *w15=0u;*w14=(cw14<<1u)|1u;
    *w13=c29-rw4_s0(*w14);*w12=0u-rw4_s0(*w13);*w11=0u-rw4_s0(*w12);
    *w10=c26-rw4_s0(*w11);*w9=0u-rw4_s0(*w10);
    *w8=0u-rw4_s0(*w9);*w7=0u-rw4_s0(*w8);*w6=0u-rw4_s0(*w7);*w5=0u-(*w14+rw4_s0(*w6));
    *w4=0u-(*w13+rw4_s0(*w5));*w3=0u-(*w12+rw4_s0(*w4));*w2=0u-(*w11+rw4_s0(*w3));
    *w1=0u-(*w10+rw4_s0(*w2));*w0=0u-(rw4_s1(*w14)+*w9+rw4_s0(*w1));
}

RW4_AI rw4_u32 rw4_w15lo_from_bl(rw4_u32 bl){
    rw4_u32 g=bl^(bl>>1u);
    return (((g>>0u)&1u)<<0u)|(((g>>1u)&1u)<<1u)|(((g>>2u)&1u)<<2u)|(((g>>3u)&1u)<<3u)|(((g>>4u)&1u)<<6u)|(((g>>5u)&1u)<<4u)|(((g>>6u)&1u)<<7u)|(((g>>7u)&1u)<<5u);
}

RW4_CNI void rw4_prop_init0_bm(rw4_prop_t *nd,rw4_u32 a,rw4_u32 b,rw4_u32 bm){
    rw4_u32 c=0u,s=0u,cnz=0u,i;
    nd->a=a;nd->b=b;nd->p=a^b;
    for(i=0u;i<32u;i++){
        rw4_u32 ai=(a>>i)&1u,hb=(bm>>i)&1u,bi=hb?((b>>i)&1u):0u,ci=(c>>i)&1u;
        if(!hb&&!cnz)s|=ai<<i;
        else if(!hb){if(i==31u){RW4_GX(1u);s|=(ai^ci)<<31u;}else{rw4_u32 sm,co;rw4_ha1(ai,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
        else if(!cnz){if(i==31u){RW4_GX(1u);s|=(ai^bi)<<31u;}else{rw4_u32 sm,co;rw4_ha1(ai,bi,&sm,&co);s|=sm<<i;c|=co<<(i+1u);cnz=1u;}}
        else{if(i==31u){RW4_GX(2u);s|=(ai^bi^ci)<<31u;}else{rw4_u32 sm,co;rw4_fa1(ai,bi,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
    }
    nd->s=s;nd->c=c;
}
RW4_AI void rw4_prop_init0(rw4_prop_t *nd,rw4_u32 a,rw4_u32 b){
    rw4_prop_init0_bm(nd,a,b,0xffffffffu);
}

RW4_CNI void rw4_prop_init0_3k(rw4_prop3k_t *nd,rw4_u32 a,rw4_u32 b,rw4_u32 kv){
    rw4_u32 s0=a^b^kv,c0=((a&b)|(a&kv)|(b&kv))<<1u,s=0u,c1=0u,i;
    nd->ak=a^kv;nd->bk=b^kv;nd->p=a^b;
    nd->s0=s0;nd->c0=c0;nd->p0=s0^c0;
    for(i=0u;i<32u;i++){
        rw4_u32 x=(s0>>i)&1u,y=(c0>>i)&1u,ci=(c1>>i)&1u;
        s|=(x^y^ci)<<i;
        if(i<31u)c1|=((x&y)|(x&ci)|(y&ci))<<(i+1u);
    }
    RW4_GA(61u);RW4_GX(341u);
    nd->s=s;nd->c1=c1;
}

#define _RW4_PROP_SP_BODY(par, dst, ma, mb, act_a, act_b) do { \
    rw4_u32 na=(par)->a^(ma),nb=(par)->b^(mb),p=(par)->p^((ma)^(mb)),s=(par)->s,c=(par)->c; \
    rw4_u32 c_act=0u,cp=0u,dc=0u,dcnz=0u,i; \
    for(i=0u;i<31u;i++){ \
        rw4_u32 ha=((act_a)>>i)&1u,hb=((act_b)>>i)&1u,cn=(ha+hb+cp>=2u)?1u:0u; \
        if(cn)c_act|=1u<<(i+1u); \
        cp=cn; \
    } \
    for(i=0u;i<32u;i++){ \
        rw4_u32 fa=((ma)>>i)&1u,fb=((mb)>>i)&1u,ha=((act_a)>>i)&1u,hb=((act_b)>>i)&1u,hc=(c_act>>i)&1u; \
        if(!fa&&!fb){ \
            if(!dcnz)continue; \
            RW4_GX(1u);c^=dc<<i;s^=dc<<i; \
            if(i<31u){ \
                if(!ha&&!hb){dc=0u;dcnz=0u;} \
                else{RW4_GA(1u);dc&=((ha&&hb)?(par)->p:(ha?(par)->a:(par)->b))>>i;} \
            } \
        }else if(fa^fb){ \
            rw4_u32 xf=fa?(par)->a:(par)->b,of=fa?(par)->b:(par)->a,ho=fa?hb:ha; \
            if(!dcnz){ \
                s^=1u<<i; \
                if(i<31u){ \
                    if(!ho&&!hc){dc=0u;dcnz=0u;} \
                    else if(ho&&hc){RW4_GX(1u);dc=((of>>i)^((par)->c>>i))&1u;dcnz=1u;} \
                    else{dc=((ho?of:(par)->c)>>i)&1u;dcnz=1u;} \
                } \
            }else{ \
                RW4_GX(1u);c^=dc<<i;s^=(1u^dc)<<i; \
                if(i<31u){ \
                    rw4_u32 xi=(xf>>i)&1u,oi=(of>>i)&1u,ci=((par)->c>>i)&1u,pi=((par)->p>>i)&1u; \
                    if(!ho&&!hc){RW4_GA(1u);dc&=(xi^1u);} \
                    else if(ho&&hc){RW4_GA(1u);RW4_GX(2u);dc=(oi^ci)^(dc&(pi^1u));} \
                    else{RW4_GA(1u);RW4_GX(1u);dc=(ho?oi:ci)^(dc&(xi^1u));} \
                } \
            } \
        }else{ \
            if(!dcnz){ \
                if(i<31u){dc=(ha||hb)?((((par)->p>>i)&1u)^1u):1u;dcnz=1u;} \
            }else{ \
                RW4_GX(1u);c^=dc<<i;s^=dc<<i; \
                if(i<31u){ \
                    if(!ha&&!hb)dc=1u; \
                    else{RW4_GA(1u);dc|=(((ha&&hb)?(par)->p:(ha?(par)->a:(par)->b))>>i&1u)^1u;} \
                } \
            } \
        } \
    } \
    (dst)->a=na;(dst)->b=nb;(dst)->s=s;(dst)->c=c;(dst)->p=p; \
} while(0)

#define _RW4_PROP3K_BODY(par, dst, ma, mb, kv, act_b) do { \
    rw4_u32 fs_w=(ma)^(mb),s0=(par)->s0^fs_w,c0=(par)->c0,p0=(par)->p0^fs_w,s=(par)->s^fs_w,c1=(par)->c1; \
    rw4_u32 dc=0u,fc=0u,fc_st=0u,dc_live=0u,i; \
    for(i=0u;i<32u;i++){ \
        rw4_u32 fa=((ma)>>i)&1u,fb=((mb)>>i)&1u,fs=fa^fb,hb=((act_b)>>i)&1u,ki=((kv)>>i)&1u; \
        rw4_u32 nfc=0u,nfc_st=0u; \
        if(i<31u){ \
            if(fa&&!fb){if(!hb){nfc_st=ki;nfc=ki;}else{nfc_st=2u;nfc=((par)->bk>>i)&1u;}} \
            else if(!fa&&fb){nfc_st=2u;nfc=((par)->ak>>i)&1u;} \
            else if(fa&&fb){nfc_st=2u;nfc=(((par)->p>>i)&1u)^1u;} \
        } \
        if(fc_st<2u){ \
            rw4_u32 f_c=fc_st; \
            if(f_c){c0^=1u<<i;p0^=1u<<i;s^=1u<<i;} \
            if(!fs&&!f_c&&!dc_live){ \
            }else if(!dc_live){ \
                if(i<31u){ \
                    if(fs&&f_c)dc=(((par)->p0>>i)&1u)^1u; \
                    else if(f_c){RW4_GX(1u);dc=(((par)->s0>>i)^((par)->c1>>i))&1u;} \
                    else{RW4_GX(1u);dc=(((par)->c0>>i)^((par)->c1>>i))&1u;} \
                    dc_live=1u; \
                } \
            }else{ \
                RW4_GX(1u);c1^=dc<<i;s^=dc<<i; \
                if(i<31u){ \
                    if(fs&&f_c){RW4_GA(1u);dc|=(((par)->p0>>i)&1u)^1u;} \
                    else if(!fs&&!f_c){RW4_GA(1u);dc&=((par)->p0>>i)&1u;} \
                    else if(f_c){RW4_GA(1u);RW4_GX(2u);dc=((((par)->s0>>i)^((par)->c1>>i))&1u)^(dc&((((par)->p0>>i)&1u)^1u));} \
                    else{RW4_GA(1u);RW4_GX(2u);dc=((((par)->c0>>i)^((par)->c1>>i))&1u)^(dc&((((par)->p0>>i)&1u)^1u));} \
                } \
            } \
        }else{ \
            if(!dc_live){ \
                RW4_GX(1u);c0^=fc<<i;p0^=fc<<i;s^=fc<<i; \
                if(i<31u){ \
                    if(!fs){RW4_GA(1u);RW4_GX(1u);dc=fc&((((par)->s0>>i)^((par)->c1>>i))&1u);} \
                    else{RW4_GA(1u);RW4_GX(3u);dc=((((par)->c0>>i)^((par)->c1>>i))&1u)^(fc&(((((par)->s0>>i)^((par)->c1>>i))&1u)^1u));} \
                    dc_live=1u; \
                } \
            }else{ \
                RW4_GX(2u);c0^=fc<<i;p0^=fc<<i;c1^=dc<<i;s^=(fc^dc)<<i; \
                if(i<31u){ \
                    rw4_u32 _a=(((par)->s0>>i)&1u)^fs,_b=(((par)->c0>>i)&1u)^fc,_c=(((par)->c1>>i)&1u)^dc,_t=_a^_b,_co=_a^(_t&(_a^_c)); \
                    RW4_GA(1u);RW4_GX(4u); \
                    dc=_co^(((par)->c1>>(i+1u))&1u); \
                } \
            } \
        } \
        if(i<31u){fc_st=nfc_st;fc=nfc;} \
    } \
    (dst)->ak=(par)->ak^(ma);(dst)->bk=(par)->bk^(mb); \
    (dst)->p=(par)->p^fs_w;(dst)->s0=s0;(dst)->c0=c0;(dst)->p0=p0;(dst)->s=s;(dst)->c1=c1; \
} while(0)

RW4_NI void rw4_prop_sp_step(const rw4_prop_t *par,rw4_prop_t *dst,
    rw4_u32 ma,rw4_u32 mb,rw4_u32 act_a,rw4_u32 act_b){
    _RW4_PROP_SP_BODY(par,dst,ma,mb,act_a,act_b);
}
RW4_NI void rw4_prop3k_k_step(const rw4_prop3k_t *par,rw4_prop3k_t *dst,
    rw4_u32 ma,rw4_u32 mb,rw4_u32 kv,rw4_u32 act_b){
    _RW4_PROP3K_BODY(par,dst,ma,mb,kv,act_b);
}
RW4_CNI void rw4_prop_sp_cold(const rw4_prop_t *par,rw4_prop_t *dst,
    rw4_u32 ma,rw4_u32 mb,rw4_u32 act_a,rw4_u32 act_b){
    _RW4_PROP_SP_BODY(par,dst,ma,mb,act_a,act_b);
}
RW4_CNI void rw4_prop3k_k_cold(const rw4_prop3k_t *par,rw4_prop3k_t *dst,
    rw4_u32 ma,rw4_u32 mb,rw4_u32 kv,rw4_u32 act_b){
    _RW4_PROP3K_BODY(par,dst,ma,mb,kv,act_b);
}

RW4_NI void rw4_lin_from_w15lo(rw4_u32 x,rw4_lin_t *o){
    rw4_u32 w17,w19,w21,w23,w24,w25,w27,s0w15;
    RW4_GX(8u);
    w17=rw4_rr(x,17u)^rw4_rr(x,19u)^(x>>10u);
    w19=rw4_s1(w17);w21=rw4_s1(w19);w23=rw4_s1(w21);w24=w17<<1u;w25=rw4_s1(w23);w27=rw4_s1(w25);
    o->w17=w17;o->w19=w19;o->w21=w21;o->w23=w23;o->w25=w25;o->w27=w27;
    o->s1w24=rw4_s1(w24);o->s1w25=rw4_s1(w25);o->s1w27=rw4_s1(w27);
    RW4_GX(3u);
    s0w15=rw4_rr(x,7u)^rw4_rr(x,18u)^(x>>3u);
    o->s0w15=s0w15;o->s0w17=rw4_s0(w17);o->s0w19=rw4_s0(w19);
    o->s0w21=rw4_s0(w21);o->s0w23=rw4_s0(w23);
}

RW4_NI void rw4_flip_b(rw4_lin_t *o,rw4_u32 b){
    if(b==26u){o->w17^=0x00010280u;o->w19^=0xa1100040u;o->w21^=0x000000aau;o->w23^=0x00404000u;o->w25^=0x28001038u;o->w27^=0x0a111104u;o->s1w24^=0x42200080u;o->s1w25^=0x0a111104u;o->s1w27^=0xaaa0000eu;o->s0w15^=0x00880100u;o->s0w17^=0x40a02255u;o->s0w19^=0x9570084cu;o->s0w21^=0x542a8014u;o->s0w23^=0x10088890u;}
    else if(b==27u){o->w17^=0x00020500u;o->w19^=0x42200080u;o->w21^=0x0040a154u;o->w23^=0x44809000u;o->w25^=0x5a110af4u;o->w27^=0xa4322208u;o->s1w24^=0x84400100u;o->s1w25^=0xa4322208u;o->s1w27^=0x556c4a17u;o->s0w15^=0x01100200u;o->s0w17^=0x814044aau;o->s0w19^=0x08e05099u;o->s0w21^=0x805d9578u;o->s0w23^=0x2c190200u;}
    else if(b==28u){o->w17^=0x00040a00u;o->w19^=0x84400100u;o->w21^=0x008142a8u;o->w23^=0x89012000u;o->w25^=0xb42215e8u;o->w27^=0x48644410u;o->s1w24^=0x08800200u;o->s1w25^=0x48644410u;o->s1w27^=0xaa98342fu;o->s0w15^=0x02200400u;o->s0w17^=0x02808955u;o->s0w19^=0x11c0a132u;o->s0w21^=0x00bb2af0u;o->s0w23^=0x58320400u;}
    else if(b==29u){o->w17^=0x00081400u;o->w19^=0x08800200u;o->w21^=0x01422550u;o->w23^=0x56025000u;o->w25^=0x6215a155u;o->w27^=0x64989820u;o->s1w24^=0x11000400u;o->s1w25^=0x64989820u;o->s1w27^=0x5f0d18f9u;o->s0w15^=0x04400800u;o->s0w17^=0x050112aau;o->s0w19^=0x01810264u;o->s0w21^=0x297ec0b0u;o->s0w23^=0x9e6c5b20u;}
    else if(b==30u){o->w17^=0x00102800u;o->w19^=0x11000400u;o->w21^=0x02844aa1u;o->w23^=0xac040000u;o->w25^=0x802b4282u;o->w27^=0xc9311ac0u;o->s1w24^=0x22000800u;o->s1w25^=0xc9311ac0u;o->s1w27^=0xae0a31f8u;o->s0w15^=0x08801000u;o->s0w17^=0x0a022554u;o->s0w19^=0x030204c8u;o->s0w21^=0x50fdc160u;o->s0w23^=0x14d8a301u;}
    else if(b==31u){o->w17^=0x00205000u;o->w19^=0x22000800u;o->w21^=0x05089542u;o->w23^=0x58080000u;o->w25^=0x00162505u;o->w27^=0xd6222580u;o->s1w24^=0x44001000u;o->s1w25^=0xd6222580u;o->s1w27^=0x5645f95cu;o->s0w15^=0x11002000u;o->s0w17^=0x14044aa8u;o->s0w19^=0x06040990u;o->s0w21^=0xa1fb82c0u;o->s0w23^=0x0bb10602u;}
}

RW4_CNI void rw4_add_flip1(rw4_u32 *s_io,rw4_u32 *a_io,rw4_u32 bit,rw4_u32 dir){
    rw4_u32 a=*a_io,s=*s_io,c=1u,i;
    for(i=bit;i<32u;i++){
        rw4_u32 si=(s>>i)&1u;
        if(i==bit){RW4_GX(1u);s^=1u<<i;if(i<31u)c=dir?si:(si^1u);}
        else{RW4_GX(1u);s^=c<<i;if(i<31u){RW4_GA(1u);c&=dir?si:(si^1u);}}
    }
    *a_io=a^(1u<<bit);*s_io=s;
}

RW4_AI void rw4_sflip_gap(rw4_u32 base,rw4_u32 *out,rw4_u32 *p,rw4_u32 s,rw4_u32 lo,rw4_u32 hi){
    rw4_u32 pv=*p,ov=*out,i;
    for(i=lo;i<hi;i++){RW4_GA(1u);RW4_GX(2u);rw4_u32 bi=(base>>i)&1u;ov|=(bi^pv)<<i;pv&=(bi^s);}
    *out=ov;*p=pv;
}
RW4_AI void rw4_sflip_hit(rw4_u32 base,rw4_u32 *out,rw4_u32 *p,rw4_u32 *s,rw4_u32 s2,rw4_u32 i){
    rw4_u32 bi=(base>>i)&1u,pv=*p,sv=*s;
    RW4_GA(1u);RW4_GX(4u);
    *out|=((bi^pv)^1u)<<i;
    *p=(bi^s2)^(pv&((bi^sv)^1u));
    *s=s2;
}

RW4_NI void rw4_r16_b31(const rw4_r16_st_t *st,rw4_u32 ef31,rw4_u32 ab31,rw4_u32 *e17_o,rw4_u32 *a17_o){
    rw4_u32 s1_6=(st->S1v>>6u)&1u,s1_20=(st->S1v>>20u)&1u,s1_25=(st->S1v>>25u)&1u;
    rw4_u32 s0_9=(st->S0v>>9u)&1u,s0_18=(st->S0v>>18u)&1u,s0_29=(st->S0v>>29u)&1u;
    for(rw4_u32 ps=0u;ps<2u;ps++){
        rw4_u32 base=ps?st->a17:st->e17,out=base&0x3fu,hm=ps?0x22140200u:0x02100000u;
        rw4_u32 b6=(base>>6u)&1u,p=b6^s1_6,s=s1_6;
        RW4_GX(1u);out|=(b6^1u)<<6u;
        for(rw4_u32 i=7u;i<31u;i++){
            if((hm>>i)&1u){
                rw4_u32 s2=(i==9u)?s0_9:(i==18u)?s0_18:(i==20u)?s1_20:(i==25u)?s1_25:s0_29;
                rw4_sflip_hit(base,&out,&p,&s,s2,i);
            }else rw4_sflip_gap(base,&out,&p,s,i,i+1u);
        }
        if(!ps){RW4_GX(2u);*e17_o=out|((((base>>31u)&1u)^p^ef31)<<31u);}
        else{RW4_GX(3u);*a17_o=out|((((base>>31u)&1u)^p^ef31^ab31)<<31u);}
    }
}

RW4_AI void rw4_sf_apply(rw4_u32 *w_io,rw4_u32 *p_io,rw4_u32 *s_io,rw4_u32 *pz_io,
    rw4_u32 i,rw4_u32 kind,rw4_u32 dv,rw4_u32 sv){
    rw4_u32 bi=(*w_io>>i)&1u,pv=*p_io,sp=*s_io,pz=*pz_io,ob;
    if(kind==0u){
        if(!pz)return;
        RW4_GX(1u);ob=bi^pv;
        if(i<31u){RW4_GA(1u);RW4_GX(1u);pv&=(bi^sp);}
    }else if(kind==1u){
        if(!pz){
            ob=bi^1u;
            if(i<31u){RW4_GX(1u);pv=bi^sv;sp=sv;pz=1u;}
        }else{
            RW4_GX(1u);ob=(bi^pv)^1u;
            if(i<31u){RW4_GA(1u);RW4_GX(3u);pv=(bi^sv)^(pv&((bi^sp)^1u));sp=sv;}
        }
    }else{
        if(!pz){
            RW4_GX(1u);ob=bi^dv;
            if(i<31u){RW4_GA(1u);RW4_GX(1u);pv=dv&(bi^sv);sp=sv;pz=1u;}
        }else{
            RW4_GX(2u);ob=bi^pv^dv;
            if(i<31u){
                rw4_u32 ts=bi^sp,td=bi^sv,t1=pv&ts,t2=dv&(pv^td),t3=dv&(ts^td);
                RW4_GA(3u);RW4_GX(5u);
                pv=t1^t2;sp^=t3;
            }
        }
    }
    *w_io=(*w_io&~(1u<<i))|(ob<<i);*p_io=pv;*s_io=sp;*pz_io=pz;
}

RW4_CNI void rw4_r16_sflip(const rw4_r16_st_t *st,rw4_u32 f15,rw4_u32 ef15_x,rw4_u32 ab15_x,
    rw4_u32 bit_idx,rw4_u32 dir_inc,rw4_r16_st_t *out){
    rw4_u32 bm=~((1u<<bit_idx)-1u),de=1u<<bit_idx,da=1u<<bit_idx,dneg=dir_inc^1u;
    rw4_u32 e16_1=st->e16_top^(1u<<bit_idx),a16_1=st->a16_top^(1u<<bit_idx);
    rw4_u32 ce=((st->e16_top>>bit_idx)&1u)^dneg,ca=((st->a16_top>>bit_idx)&1u)^dneg;
    rw4_u32 dS1,dS0,s1m=0u,s0m=0u,ovm,eo,ao,pe=0u,se=0u,pze=0u,pa=0u,sa=0u,pza=0u,i;
    for(i=bit_idx+1u;i<32u;i++){
        de|=ce<<i;da|=ca<<i;RW4_GX(2u);e16_1^=ce<<i;a16_1^=ca<<i;
        if(i<31u){RW4_GA(2u);ce&=((st->e16_top>>i)&1u)^dneg;ca&=((st->a16_top>>i)&1u)^dneg;}
    }
    dS1=rw4_rr(de,6u)^rw4_rr(de,11u)^rw4_rr(de,25u);
    dS0=rw4_rr(da,2u)^rw4_rr(da,13u)^rw4_rr(da,22u);
    for(i=0u;i<32u;i++){
        rw4_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u);
        rw4_u32 c1=(((i+6u)&31u)==bit_idx?1u:0u)+(((i+11u)&31u)==bit_idx?1u:0u)+(((i+25u)&31u)==bit_idx?1u:0u);
        rw4_u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u);
        rw4_u32 c0=(((i+2u)&31u)==bit_idx?1u:0u)+(((i+13u)&31u)==bit_idx?1u:0u)+(((i+22u)&31u)==bit_idx?1u:0u);
        if(t1){s1m|=1u<<i;RW4_GX(((t1-c1)>1u?(t1-c1-1u):0u)+1u);}(void)c1;
        if(t0){s0m|=1u<<i;RW4_GX(((t0-c0)>1u?(t0-c0-1u):0u)+1u);}(void)c0;
    }
    ovm=s1m&s0m;
    out->e16_top=e16_1;out->a16_top=a16_1;out->S1v=st->S1v^dS1;out->S0v=st->S0v^dS0;
    eo=st->e17;ao=st->a17;
    /* Single unified pass loop covering BOTH bit_idx==30 (mod-4) and bit_idx in 26..29! (0 ? &, ~1.5 KB smaller!) */
    /* Make sf_apply single-line per bit cleanly; avoid duplicate ps==0/1 e16_top setup. */
    rw4_u32 is30=(bit_idx==30u)?1u:0u,has_ov=(!is30&&(ovm||(s0m&bm)))?1u:0u,np=is30?2u:4u;
    for(rw4_u32 ps=0u;ps<np;ps++){
        if(ps==2u&&!has_ov)continue;
        if(ps>=2u){pa=0u;sa=0u;pza=0u;}
        rw4_u32 lo=(ps==3u)?bit_idx:0u,hi=is30?30u:((ps==3u)?31u:32u);
        for(i=lo;i<hi;i++){
            rw4_u32 knd=0u,dv=0u,sv=0u,use_s=0u;
            if(ps==3u){
                rw4_u32 ab_i=(ab15_x>>i)&1u;
                if(i==bit_idx)dv=ab_i;else{RW4_GA(1u);dv=((da>>i)&1u)&ab_i;}
                RW4_GA(1u);sv=((st->a16_top>>i)&1u)&ab_i;knd=2u;
            }else if(ps==2u){
                if(((i>=bit_idx?s0m:ovm)>>i)&1u)use_s=2u;
            }else if(!is30&&i>=bit_idx){
                rw4_u32 ef_i=(ef15_x>>i)&1u;
                if(ps==0u){
                    if(i==bit_idx)dv=ef_i;else{RW4_GA(1u);dv=((de>>i)&1u)&ef_i;}
                    if(i<31u){RW4_GA(1u);RW4_GX(1u);sv=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&ef_i);}
                }else{
                    dv=(i==bit_idx)?ef_i:(((de>>i)&1u)&ef_i);
                    if(i<31u)sv=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&ef_i);
                }
                knd=2u;
            }else if((s1m>>i)&1u)use_s=1u;
            else if(ps==1u&&(((is30?s0m:(s0m&~ovm))>>i)&1u))use_s=2u;
            if(use_s){
                rw4_u32 a_sh=(use_s==1u)?6u:2u,b_sh=(use_s==1u)?11u:13u,c_sh=(use_s==1u)?25u:22u;
                rw4_u32 r1=(i+a_sh)&31u,r2=(i+b_sh)&31u,r3=(i+c_sh)&31u;
                rw4_u32 tt=((bm>>r1)&1u)+((bm>>r2)&1u)+((bm>>r3)&1u);
                rw4_u32 isc=(r1==bit_idx||r2==bit_idx||r3==bit_idx)?1u:0u;
                knd=(tt==1u&&isc)?1u:2u;
                dv=((use_s==1u?dS1:dS0)>>i)&1u;sv=((use_s==1u?st->S1v:st->S0v)>>i)&1u;
            }
            rw4_u32 wo=ps?ao:eo,po=ps?pa:pe,so=ps?sa:se,pzo=ps?pza:pze;
            rw4_sf_apply(&wo,&po,&so,&pzo,i,knd,dv,sv);
            if(ps){ao=wo;pa=po;sa=so;pza=pzo;}else{eo=wo;pe=po;se=so;pze=pzo;}
        }
    }
    if(is30){
            rw4_u32 ef30=(ef15_x>>30u)&1u,ef31=(ef15_x>>31u)&1u,ab30=(ab15_x>>30u)&1u,ab31=(ab15_x>>31u)&1u;
            rw4_u32 fe30=((f15>>30u)^(st->e16_top>>30u))&1u;
            rw4_u32 dch31=((de>>31u)&1u)&ef31,dmj31=((da>>31u)&1u)&ab31;
            rw4_u32 mj30=((st->a16_top>>30u)&1u)&ab30;
            rw4_u32 e30=(eo>>30u)&1u,e31=(eo>>31u)&1u,te=pe^e30,eo30=te^ef30;
            rw4_u32 ce_o=(pe&(e30^se))^(ef30&(fe30^te)),eo31=e31^dch31^ce_o;
            rw4_u32 a30=(ao>>30u)&1u,a31=(ao>>31u)&1u,ta=pa^a30,ao30=ta^ef30^ab30;
            rw4_u32 ca_o=(pa&(a30^sa))^(ab30&(mj30^ta))^(ef30&(fe30^ab30^ta)),ao31=a31^dch31^dmj31^ca_o;
            RW4_GA(8u);RW4_GX(20u);
            eo=(eo&0x3fffffffu)|(eo30<<30u)|(eo31<<31u);
            ao=(ao&0x3fffffffu)|(ao30<<30u)|(ao31<<31u);
        }else{
            rw4_u32 dmj31=((da>>31u)&1u)&((ab15_x>>31u)&1u);
            RW4_GA(1u);RW4_GX(2u);
            ao^=(dmj31^pa)<<31u;
        }
    out->e17=eo;out->a17=ao;
}

RW4_AI void rw4_r17p_bit(const rw4_r17p_t *in,rw4_u32 i,rw4_u32 e17,rw4_u32 a17,
    const rw4_bh_t *bh,const rw4_sh_t *sh,rw4_r17p_t *out){
    rw4_u32 ei=(e17>>i)&1u,ai=(a17>>i)&1u,xe=(sh->xef16_lo>>i)&1u,xa=(sh->xab16_lo>>i)&1u;
    rw4_u32 g_i=(bh->e15>>i)&1u,b_i=(sh->a16_0>>i)&1u,f_i=(sh->e16_0>>i)&1u;
    rw4_u32 ch_i,xab_i,mj_i,xef_i,sc_i,cn,c_in=(i==0u)?0u:((in->c_sc_bits>>i)&1u);
    RW4_GA(2u);RW4_GX(4u);
    ch_i=g_i^(ei&xe);xab_i=ai^b_i;mj_i=b_i^(xab_i&xa);xef_i=ei^f_i;
    if(i==0u)rw4_ha1((sh->c_r17_h>>i)&1u,ch_i,&sc_i,&cn);
    else rw4_fa1((sh->c_r17_h>>i)&1u,ch_i,c_in,&sc_i,&cn);
    rw4_u32 mb=~(1u<<i);
    out->ch05=(in->ch05&mb)|(ch_i<<i);out->mj05=(in->mj05&mb)|(mj_i<<i);
    out->sc05=(in->sc05&mb)|(sc_i<<i);out->xab05=(in->xab05&mb)|(xab_i<<i);
    out->xef05=(in->xef05&mb)|(xef_i<<i);out->c_sc=cn;
    out->c_sc_bits=(in->c_sc_bits&~(1u<<(i+1u)))|(cn<<(i+1u));
}

RW4_CNI void rw4_outer_init_or_step(const rw4_bh_t *bh,rw4_sh_t *sh,rw4_gray_t *gs,
    rw4_u32 w15_new,rw4_u32 b,rw4_u32 is_init){
    rw4_u32 fw=0u,dw17=0u,dw19=0u,dw21=0u,dw23=0u,dw24=0u,dw25=0u,dw27=0u;
    rw4_u32 ds1w24=0u,ds1w27=0u,ds0w15=0u,ds0w17=0u,ds0w19=0u,ds0w23=0u;
    if(is_init){
        rw4_lin_t l0;
        rw4_lin_from_w15lo(w15_new,&l0);
        sh->w15_0=w15_new;sh->w14=bh->w14;
        sh->a16_0=bh->a16_b0+w15_new;sh->e16_0=bh->e16_b0+w15_new;
        RW4_GX(52u);
        sh->c26_h=bh->c26;sh->c29_h=bh->c29+w15_new;
        sh->c_r18_h=bh->c_r18;
        gs->e16_k19=rw4_add_const_full(sh->e16_0,RW4_K19);
        rw4_copy_lin(&sh->lin0,&l0);
    }else{
        rw4_u32 dir=(w15_new>>b)&1u;
        fw=1u<<b;
        dw17=rw4_rr(fw,17u)^rw4_rr(fw,19u)^(fw>>10u);
        dw19=rw4_rr(dw17,17u)^rw4_rr(dw17,19u)^(dw17>>10u);
        dw21=rw4_rr(dw19,17u)^rw4_rr(dw19,19u)^(dw19>>10u);
        dw23=rw4_rr(dw21,17u)^rw4_rr(dw21,19u)^(dw21>>10u);
        dw24=dw17<<1u;
        dw25=rw4_rr(dw23,17u)^rw4_rr(dw23,19u)^(dw23>>10u);
        dw27=rw4_rr(dw25,17u)^rw4_rr(dw25,19u)^(dw25>>10u);
        ds1w24=rw4_rr(dw24,17u)^rw4_rr(dw24,19u)^(dw24>>10u);
        rw4_u32 ds1w25=rw4_rr(dw25,17u)^rw4_rr(dw25,19u)^(dw25>>10u);
        ds1w27=rw4_rr(dw27,17u)^rw4_rr(dw27,19u)^(dw27>>10u);
        ds0w15=rw4_rr(fw,7u)^rw4_rr(fw,18u)^(fw>>3u);
        ds0w17=rw4_rr(dw17,7u)^rw4_rr(dw17,18u)^(dw17>>3u);
        ds0w19=rw4_rr(dw19,7u)^rw4_rr(dw19,18u)^(dw19>>3u);
        rw4_u32 ds0w21=rw4_rr(dw21,7u)^rw4_rr(dw21,18u)^(dw21>>3u);
        ds0w23=rw4_rr(dw23,7u)^rw4_rr(dw23,18u)^(dw23>>3u);
        sh->lin0.w17^=dw17;sh->lin0.w19^=dw19;sh->lin0.w21^=dw21;sh->lin0.w23^=dw23;sh->lin0.w25^=dw25;sh->lin0.w27^=dw27;
        sh->lin0.s1w24^=ds1w24;sh->lin0.s1w25^=ds1w25;sh->lin0.s1w27^=ds1w27;
        sh->lin0.s0w15^=ds0w15;sh->lin0.s0w17^=ds0w17;sh->lin0.s0w19^=ds0w19;
        sh->lin0.s0w21^=ds0w21;sh->lin0.s0w23^=ds0w23;
        for(rw4_u32 k=0u;k<4u;k++){
            rw4_u32 dw=sh->w15_0;
            rw4_u32 sv=(k==0u)?sh->a16_0:(k==1u)?sh->e16_0:(k==2u)?sh->c29_h:gs->e16_k19;
            rw4_add_flip1(&sv,&dw,b,dir);
            if(k==0u)sh->a16_0=sv;else if(k==1u)sh->e16_0=sv;else if(k==2u)sh->c29_h=sv;else gs->e16_k19=sv;
        }
        RW4_GX(2u*(26u-b));
        sh->w15_0=w15_new;
    }
    sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu;
    sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu;
    {rw4_u32 _s1=rw4_S1(sh->e16_0),_s0=rw4_S0(sh->a16_0),_t1;RW4_GA(64u);RW4_GX(32u);
      _t1=rw4_add3v(bh->cr16p,_s1,bh->f15^(sh->e16_0&bh->ef15_x));
      gs->st0.e16_top=sh->e16_0;gs->st0.a16_top=sh->a16_0;gs->st0.S1v=_s1;gs->st0.S0v=_s0;
      gs->st0.e17=rw4_add32(bh->dr16p,_t1);gs->st0.a17=rw4_add3v(_t1,_s0,sh->a16_0&bh->ab15_x);}
    if(!is_init){
        for(rw4_u32 k=0u;k<4u;k++){
            rw4_prop_t pi,po;
            if(k==0u)rw4_copy_prop(&pi,&gs->p17h);
            else if(k==1u)rw4_copy_prop(&pi,&gs->p31);
            else if(k==2u)rw4_copy_prop(&pi,&gs->p32);
            else rw4_copy_prop(&pi,&gs->p34);
            rw4_u32 ma=(k==0u)?0u:(k==1u)?dw24:(k==2u)?dw25:dw27;
            rw4_u32 mb=(k==0u)?(dw17&~RW4_M_W17):(k==1u)?fw:(k==2u)?ds0w17:ds0w19;
            rw4_u32 aa=(k==0u)?0xffffffffu:(k==1u)?RW4_A_W24:(k==2u)?RW4_A_W25:RW4_A_W27;
            rw4_u32 ab=(k==0u)?(RW4_A_W17&~RW4_M_W17):(k==1u)?RW4_A_W15:(k==2u)?RW4_A_S017:RW4_A_S019;
            rw4_prop_sp_cold(&pi,&po,ma,mb,aa,ab);
            if(k==0u)rw4_copy_prop(&gs->p17h,&po);
            else if(k==1u)rw4_copy_prop(&gs->p31,&po);
            else if(k==2u)rw4_copy_prop(&gs->p32,&po);
            else rw4_copy_prop(&gs->p34,&po);
        }
        sh->c_r17_h=gs->p17h.s;
    }
    for(rw4_u32 k=0u;k<8u;k++){
        if(!is_init&&(k==0u||k>=5u))continue;
        rw4_prop_t po;
        rw4_u32 a=(k==0u)?bh->c_r17:(k==1u)?gs->e16_k19:(k==2u)?sh->c_r17_h:(k==3u)?sh->c_r19_h:
                  (k==4u)?sh->c29_h:(k==5u)?(sh->lin0.w17<<1u):(k==6u)?sh->lin0.w25:sh->lin0.w27;
        rw4_u32 bv=(k==0u)?(sh->lin0.w17&~RW4_M_W17):(k==1u)?(sh->lin0.w19&~RW4_M_W19):
                   (k==2u)?(sh->lin0.w17&RW4_M_W17):(k==3u)?(sh->lin0.w19&RW4_M_W19):
                   (k==4u)?sh->lin0.s1w27:(k==5u)?w15_new:(k==6u)?sh->lin0.s0w17:sh->lin0.s0w19;
        rw4_u32 bm=(k==0u)?(~RW4_M_W17):(k==1u)?(~RW4_M_W19):(k==2u)?RW4_M_W17:(k==3u)?RW4_M_W19:0xffffffffu;
        rw4_prop_init0_bm(&po,a,bv,bm);
        if(k==0u){rw4_copy_prop(&gs->p17h,&po);sh->c_r17_h=po.s;}
        else if(k==1u){rw4_copy_prop(&gs->p19h,&po);sh->c_r19_h=po.s;}
        else if(k==2u)rw4_copy_prop(&gs->p17,&po);
        else if(k==3u)rw4_copy_prop(&gs->p19,&po);
        else if(k==4u)rw4_copy_prop(&gs->p29,&po);
        else if(k==5u)rw4_copy_prop(&gs->p31,&po);
        else if(k==6u)rw4_copy_prop(&gs->p32,&po);
        else rw4_copy_prop(&gs->p34,&po);
    }
    if(is_init){
        for(rw4_u32 k=0u;k<4u;k++){
            rw4_prop3k_t po;
            rw4_u32 a=(k==0u)?sh->lin0.s1w24:(k==1u)?sh->lin0.w23:(k==2u)?sh->lin0.s0w15:sh->lin0.s0w23;
            rw4_u32 bv=(k==0u)?sh->lin0.w19:(k==1u)?sh->lin0.s0w15:(k==2u)?sh->lin0.w21:w15_new;
            rw4_u32 kv=(k==0u)?sh->c26_h:(k==1u)?sh->w14:(k==2u)?RW4_K37:RW4_K38;
            rw4_prop_init0_3k(&po,a,bv,kv);
            if(k==0u)rw4_copy_p3k(&gs->p26,&po);
            else if(k==1u)rw4_copy_p3k(&gs->p30,&po);
            else if(k==2u)rw4_copy_p3k(&gs->p37,&po);
            else rw4_copy_p3k(&gs->p38,&po);
        }
    }else{
        for(rw4_u32 k=0u;k<4u;k++){
            rw4_prop3k_t pi,po;
            if(k==0u)rw4_copy_p3k(&pi,&gs->p26);
            else if(k==1u)rw4_copy_p3k(&pi,&gs->p30);
            else if(k==2u)rw4_copy_p3k(&pi,&gs->p37);
            else rw4_copy_p3k(&pi,&gs->p38);
            rw4_u32 ma=(k==0u)?ds1w24:(k==1u)?dw23:(k==2u)?ds0w15:ds0w23;
            rw4_u32 mb=(k==0u)?dw19:(k==1u)?ds0w15:(k==2u)?dw21:fw;
            rw4_u32 kv=(k==2u)?RW4_K37:(k==3u)?RW4_K38:0u;
            rw4_u32 ab=(k==2u)?RW4_A_W21:(k==3u)?RW4_A_W15:0xffffffffu;
            rw4_prop3k_k_cold(&pi,&po,ma,mb,kv,ab);
            if(k==0u)rw4_copy_p3k(&gs->p26,&po);
            else if(k==1u)rw4_copy_p3k(&gs->p30,&po);
            else if(k==2u)rw4_copy_p3k(&gs->p37,&po);
            else rw4_copy_p3k(&gs->p38,&po);
        }
    }
}
RW4_AI void rw4_outer_init(const rw4_bh_t *bh,rw4_u32 w15_lo,rw4_sh_t *sh,rw4_gray_t *gs){
    rw4_outer_init_or_step(bh,sh,gs,w15_lo,0u,1u);
}
RW4_AI void rw4_outer_step(const rw4_bh_t *bh,rw4_sh_t *sh,rw4_gray_t *gs,rw4_u32 w15_new,rw4_u32 b){
    rw4_outer_init_or_step(bh,sh,gs,w15_new,b,0u);
}

/* Step all 10 inner trees on a single bit flip b in [26..31] (K_f=1 loop on prop_sp_step & prop3k_k_step, 0 pointer muxes, CT XOR tables!). */
RW4_NI void rw4_step_trees(const rw4_tnode_t *p,rw4_tnode_t *d,rw4_u32 b){
    rw4_u32 fw=0u,dw17=0u,dw19=0u,dw21=0u,dw23=0u,dw24=0u,dw25=0u,dw27=0u;
    rw4_u32 ds1w24=0u,ds1w27=0u,ds0w15=0u,ds0w17=0u,ds0w19=0u,ds0w23=0u;
    if(b==26u){dw17=0x00010280u;dw19=0xa1100040u;dw21=0x000000aau;dw23=0x00404000u;dw24=0x00020500u;dw25=0x28001038u;dw27=0x0a111104u;ds1w24=0x42200080u;ds1w27=0xaaa0000eu;ds0w15=0x00880100u;ds0w17=0x40a02255u;ds0w19=0x9570084cu;ds0w23=0x10088890u;fw=0x04000000u;}
    else if(b==27u){dw17=0x00020500u;dw19=0x42200080u;dw21=0x0040a154u;dw23=0x44809000u;dw24=0x00040a00u;dw25=0x5a110af4u;dw27=0xa4322208u;ds1w24=0x84400100u;ds1w27=0x556c4a17u;ds0w15=0x01100200u;ds0w17=0x814044aau;ds0w19=0x08e05099u;ds0w23=0x2c190200u;fw=0x08000000u;}
    else if(b==28u){dw17=0x00040a00u;dw19=0x84400100u;dw21=0x008142a8u;dw23=0x89012000u;dw24=0x00081400u;dw25=0xb42215e8u;dw27=0x48644410u;ds1w24=0x08800200u;ds1w27=0xaa98342fu;ds0w15=0x02200400u;ds0w17=0x02808955u;ds0w19=0x11c0a132u;ds0w23=0x58320400u;fw=0x10000000u;}
    else if(b==29u){dw17=0x00081400u;dw19=0x08800200u;dw21=0x01422550u;dw23=0x56025000u;dw24=0x00102800u;dw25=0x6215a155u;dw27=0x64989820u;ds1w24=0x11000400u;ds1w27=0x5f0d18f9u;ds0w15=0x04400800u;ds0w17=0x050112aau;ds0w19=0x01810264u;ds0w23=0x9e6c5b20u;fw=0x20000000u;}
    else if(b==30u){dw17=0x00102800u;dw19=0x11000400u;dw21=0x02844aa1u;dw23=0xac040000u;dw24=0x00205000u;dw25=0x802b4282u;dw27=0xc9311ac0u;ds1w24=0x22000800u;ds1w27=0xae0a31f8u;ds0w15=0x08801000u;ds0w17=0x0a022554u;ds0w19=0x030204c8u;ds0w23=0x14d8a301u;fw=0x40000000u;}
    else if(b==31u){dw17=0x00205000u;dw19=0x22000800u;dw21=0x05089542u;dw23=0x58080000u;dw24=0x0040a000u;dw25=0x00162505u;dw27=0xd6222580u;ds1w24=0x44001000u;ds1w27=0x5645f95cu;ds0w15=0x11002000u;ds0w17=0x14044aa8u;ds0w19=0x06040990u;ds0w23=0x0bb10602u;fw=0x80000000u;}
    for(rw4_u32 k=0u;k<6u;k++){
        rw4_prop_t pi,po; rw4_u32 ma=0u,mb=0u,aa=0xffffffffu,ab=0xffffffffu;
        if(k==0u){rw4_copy_prop(&pi,&p->p17);mb=dw17&RW4_M_W17;ab=RW4_M_W17;}
        else if(k==1u){rw4_copy_prop(&pi,&p->p19);mb=dw19&RW4_M_W19;ab=RW4_M_W19;}
        else if(k==2u){rw4_copy_prop(&pi,&p->p29);mb=ds1w27;ab=RW4_A_S127;}
        else if(k==3u){rw4_copy_prop(&pi,&p->p31);ma=dw24;mb=fw;aa=RW4_A_W24;ab=RW4_A_W15;}
        else if(k==4u){rw4_copy_prop(&pi,&p->p32);ma=dw25;mb=ds0w17;aa=RW4_A_W25;ab=RW4_A_S017;}
        else{rw4_copy_prop(&pi,&p->p34);ma=dw27;mb=ds0w19;aa=RW4_A_W27;ab=RW4_A_S019;}
        rw4_prop_sp_step(&pi,&po,ma,mb,aa,ab);
        if(k==0u)rw4_copy_prop(&d->p17,&po);
        else if(k==1u)rw4_copy_prop(&d->p19,&po);
        else if(k==2u)rw4_copy_prop(&d->p29,&po);
        else if(k==3u)rw4_copy_prop(&d->p31,&po);
        else if(k==4u)rw4_copy_prop(&d->p32,&po);
        else rw4_copy_prop(&d->p34,&po);
    }
    for(rw4_u32 k=0u;k<4u;k++){
        rw4_prop3k_t pi,po; rw4_u32 ma,mb,kv=0u,ab=0xffffffffu;
        if(k==0u){rw4_copy_p3k(&pi,&p->p26);ma=ds1w24;mb=dw19;}
        else if(k==1u){rw4_copy_p3k(&pi,&p->p30);ma=dw23;mb=ds0w15;}
        else if(k==2u){rw4_copy_p3k(&pi,&p->p37);ma=ds0w15;mb=dw21;kv=RW4_K37;ab=RW4_A_W21;}
        else{rw4_copy_p3k(&pi,&p->p38);ma=ds0w23;mb=fw;kv=RW4_K38;ab=RW4_A_W15;}
        rw4_prop3k_k_step(&pi,&po,ma,mb,kv,ab);
        if(k==0u)rw4_copy_p3k(&d->p26,&po);
        else if(k==1u)rw4_copy_p3k(&d->p30,&po);
        else if(k==2u)rw4_copy_p3k(&d->p37,&po);
        else rw4_copy_p3k(&d->p38,&po);
    }
}

RW4_NI rw4_u32 rw4_eval_lane_from_r16(
    const rw4_bh_t *bh,const rw4_sh_t *sh,const rw4_lin_t *lq,const rw4_r17p_t *rp,
    rw4_u32 q_const,rw4_u32 a16,rw4_u32 e16,rw4_u32 a17,rw4_u32 e17,
    rw4_u32 ch6,rw4_u32 mj6,rw4_u32 xab6,rw4_u32 xef6,rw4_u32 s6,rw4_u32 cm7,
    rw4_u32 s17,rw4_u32 s19,rw4_u32 w26,rw4_u32 s29,rw4_u32 s30,
    rw4_u32 s31,rw4_u32 s32,rw4_u32 s34,rw4_u32 p37,rw4_u32 p38){
    rw4_u32 q_sh=q_const<<26u,xab,xef16,a=a17,b=a16,c=bh->a15,d=bh->b15,e=e17,f=e16,g=bh->e15,h=bh->f15;
    rw4_u32 w17=lq->w17,w19=lq->w19,w21=lq->w21,w23=lq->w23,w24=w17<<1u,w25=lq->w25,w27=lq->w27;
    rw4_u32 w28=0u,w29=0u,w30=0u,w31=0u,w32=0u,w33=0u,w34=0u,w35=0u,w36=0u;
    RW4_GX(12u);
    xab=sh->xab16_lo|((a16^bh->a15)&0xfc000000u);
    xef16=sh->xef16_lo|((e16^bh->e15)&0xfc000000u);
    /* r=17 reusing hoisted bits 0..5 + pair-shared col-6 (s6, cm7). */
    {
        rw4_u32 ch_hi=((g^(e&xef16))&0xffffff80u),mj_hi,xn_hi,ch17,mj17,xn,_t1,_na;
        RW4_GA(25u);RW4_GX(25u);
        ch17=rp->ch05|(ch6<<6u)|ch_hi;
        xn_hi=(a^b)&0xffffff80u;mj_hi=(b^(xn_hi&xab))&0xffffff80u;
        RW4_GA(25u);RW4_GX(50u);
        xn=rp->xab05|(xab6<<6u)|xn_hi;
        mj17=rp->mj05|(mj6<<6u)|mj_hi;
        _t1=rw4_add3v_r17p(s17,rw4_S1(e),ch17,rp->sc05,s6,cm7);
        xab=xn;_na=rw4_add3v(_t1,rw4_S0(a),mj17);
        h=g;g=f;f=e;e=rw4_add32(d,_t1);d=c;c=b;b=a;a=_na;
    }
    /* r=18 reusing hoisted xef05 & xef6. */
    {
        rw4_u32 xfg_hi=(f^g)&0xffffff80u,xfg,ch18,_t1,_xn,_mj,_na;
        RW4_GX(25u);
        xfg=rp->xef05|(xef6<<6u)|xfg_hi;
        ch18=rw4_chx(e,g,xfg);
        _t1=rw4_add3v(sh->c_r18_h,rw4_S1(e),ch18);
        _mj=rw4_maj_x(a,b,xab,&_xn);xab=_xn;_na=rw4_add3v(_t1,rw4_S0(a),_mj);
        h=g;g=f;f=e;e=rw4_add32(d,_t1);d=c;c=b;b=a;a=_na;
    }
    /* Compact single-site r=19..36 loop (K_f=1 on add_top_c, add3_sp, add4_k_sp, 0 uframe!). */
    for(rw4_u32 r=19u;r<=36u;r++){
        rw4_u32 _t1,wx=0u,kv=0u,wm=0xffffffffu,_atc=0u;
        if(r==19u||r==29u)_atc=rw4_add_top_c((r==19u)?s19:s29,q_const);
        if(r==28u)w28=rw4_add2_sp(rw4_s1(w26),w21,RW4_A_W21);
        else if(r==29u)w29=_atc;
        else if(r==30u)w30=rw4_add32(rw4_s1(w28),s30);
        else if(r==31u)w31=rw4_add32(rw4_s1(w29),s31);
        else if(r==32u)w32=rw4_add32(rw4_s1(w30),s32);
        else if(r==34u)w34=rw4_add32(rw4_s1(w32),s34);
        else if(r==33u||r==35u||r==36u){
            rw4_u32 _s3a=(r==33u)?rw4_s1(w31):(r==35u)?rw4_s1(w33):rw4_s1(w34);
            rw4_u32 _s3b=(r==33u)?w26:(r==35u)?w28:w29;
            rw4_u32 _s3c=(r==33u)?w17:(r==35u)?w19:lq->s0w21;
            rw4_u32 _s3m=(r==33u)?RW4_A_W17:(r==35u)?RW4_A_W19:0xffffffffu;
            rw4_u32 _s3r=rw4_add3_sp(_s3a,_s3b,_s3c,_s3m);
            if(r==33u)w33=_s3r;else if(r==35u)w35=_s3r;else w36=_s3r;
        }
        if(r==19u)_t1=rw4_add3v(_atc,rw4_S1(e),rw4_ch(e,f,g));
        else if(r==20u)_t1=rw4_add3_k_c(h,rw4_S1(e),rw4_ch(e,f,g),0x2de92c6fu);
        else{
            if(r==21u){wx=w21;kv=0x4a7484aau;wm=RW4_A_W21;}
            else if(r==22u){wx=sh->w15_0|q_sh;kv=0x5cb0a9dcu;wm=RW4_A_W15;}
            else if(r==23u){wx=w23;kv=0x76f988dau;wm=RW4_A_W23;}
            else if(r==24u){wx=w24;kv=0x983e5152u;wm=RW4_A_W24;}
            else if(r==25u){wx=w25;kv=0xa831c66du;wm=RW4_A_W25;}
            else if(r==26u){wx=w26;kv=0xb00327c8u;}
            else if(r==27u){wx=w27;kv=0xbf597fc7u;}
            else if(r==28u){wx=w28;kv=0xc6e00bf3u;}
            else if(r==29u){wx=w29;kv=0xd5a79147u;}
            else if(r==30u){wx=w30;kv=0x06ca6351u;}
            else if(r==31u){wx=w31;kv=0x14292967u;}
            else if(r==32u){wx=w32;kv=0x27b70a85u;}
            else if(r==33u){wx=w33;kv=0x2e1b2138u;}
            else if(r==34u){wx=w34;kv=0x4d2c6dfcu;}
            else if(r==35u){wx=w35;kv=0x53380d13u;}
            else{wx=w36;kv=0x650a7354u;}
            _t1=rw4_add4_k_sp(h,rw4_S1(e),rw4_ch(e,f,g),wx,kv,wm);
        }
        rw4_u32 _xn,_mj=rw4_maj_x(a,b,xab,&_xn),_na;
        xab=_xn;_na=rw4_add3v(_t1,rw4_S0(a),_mj);
        h=g;g=f;f=e;e=rw4_add32(d,_t1);d=c;c=b;b=a;a=_na;
    }
    /* r=37 using p37_k = s0w15 + w21 + K37 + Wallace 2-tree add6v (764g vs add6_k 820g!). */
    {rw4_u32 _t1=rw4_add6v(h,rw4_s1(w35),w30,rw4_S1(e),rw4_ch(e,f,g),p37),_xn,_mj=rw4_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=rw4_add3v(_t1,rw4_S0(a),_mj);h=g;g=f;f=e;e=rw4_add32(d,_t1);d=c;c=b;b=a;a=_na;}
    /* r=38 using p38_k = s0w23 + w15 + K38 + Wallace 3-tree add8v (1,070g vs add8_k 1,124g!). */
    {rw4_u32 _xn,_mj=rw4_maj_x(a,b,xab,&_xn);(void)_xn;return rw4_add8v(h,rw4_S1(e),rw4_ch(e,f,g),rw4_S0(a),_mj,rw4_s1(w36),w31,p38);}
}
RW4_NI void rw4_init_tnode(rw4_tnode_t *t,const rw4_gray_t *gs){
    rw4_copy_prop(&t->p17,&gs->p17);rw4_copy_prop(&t->p19,&gs->p19);rw4_copy_p3k(&t->p26,&gs->p26);
    rw4_copy_prop(&t->p29,&gs->p29);rw4_copy_p3k(&t->p30,&gs->p30);rw4_copy_prop(&t->p31,&gs->p31);
    rw4_copy_prop(&t->p32,&gs->p32);rw4_copy_prop(&t->p34,&gs->p34);rw4_copy_p3k(&t->p37,&gs->p37);rw4_copy_p3k(&t->p38,&gs->p38);
}
RW4_NI void rw4_col6_setup(const rw4_bh_t *bh,const rw4_sh_t *sh,const rw4_r17p_t *rp,
    const rw4_r16_st_t *st,const rw4_tnode_t *tn,
    rw4_u32 *ch6,rw4_u32 *mj6,rw4_u32 *xa6,rw4_u32 *xf6,rw4_u32 *s6,rw4_u32 *cm7){
    rw4_u32 xe=(sh->xef16_lo>>6u)&1u,xa=(sh->xab16_lo>>6u)&1u;
    rw4_u32 c0=((bh->e15>>6u)&1u)^(((st->e17>>6u)&1u)&xe);
    rw4_u32 x0=((st->a17>>6u)^(sh->a16_0>>6u))&1u;
    rw4_u32 s17_6=(tn->p17.s>>6u)&1u,t6=s17_6^rp->c_sc;
    *ch6=c0;*mj6=((sh->a16_0>>6u)&1u)^(x0&xa);*xa6=x0;*xf6=((st->e17>>6u)^(sh->e16_0>>6u))&1u;
    *s6=t6^c0;*cm7=s17_6^(t6&(s17_6^c0));
    RW4_GA(3u);RW4_GX(8u);
}

/* Single-state 6-bit reflected Gray code (b=31 LSB -> exact (32,16,8,4,2,1) flip counts!
 * ZERO 5-way pointer muxes, ZERO rw4_copy_tnode, -1,640 B stack, K_f=1 on rw4_r16_sflip,
 * rw4_step_trees, rw4_eval_lane_from_r16, rw4_add4_k_sp, rw4_add3_sp, rw4_add2_sp, add6v, add8v!).
 * Also handles is_one=1 (single q_tgt in [0..63]) sharing the exact same call sites! */
#define RW4_GRAY64_OR_ONE(bh_ptr,sh_ptr,gs_ptr,is_one,q_tgt,q_out,w_out,cb_stmt) do{ \
    const rw4_bh_t *_bh=(bh_ptr);const rw4_sh_t *_sh=(sh_ptr);const rw4_gray_t *_gs=(gs_ptr); \
    rw4_tnode_t _t;rw4_r16_st_t _s;rw4_r17p_t _r;rw4_lin_t _l; \
    rw4_copy_r16(&_s,&_gs->st0);rw4_copy_lin(&_l,&_sh->lin0);rw4_init_tnode(&_t,_gs); \
    _r.ch05=0u;_r.mj05=0u;_r.sc05=0u;_r.xab05=0u;_r.xef05=0u;_r.c_sc=0u;_r.c_sc_bits=0u; \
    rw4_u32 _q=0u,_lim=(is_one)?7u:64u,_r17_go=1u,_r17_rs=0u; \
    for(rw4_u32 _gi=0u;_gi<_lim;_gi++){ \
      rw4_u32 _b=0u,_qm=0u,_do_st=0u,_do_ev=0u; \
      if(is_one){ \
        if(_gi==6u){_do_ev=1u;} \
        else{rw4_u32 _bm=(_gi==0u)?1u:(_gi==1u)?2u:(_gi==2u)?4u:(_gi==3u)?8u:(_gi==4u)?16u:32u;if((q_tgt)&_bm){_b=26u+_gi;_qm=_bm;_do_st=1u;}} \
      }else{ \
        _do_ev=1u; \
        if(_gi>0u){ \
          _do_st=1u; \
          if(_gi&1u){_b=31u;_qm=32u;} \
          else if(_gi&2u){_b=30u;_qm=16u;} \
          else if(_gi&4u){_b=29u;_qm=8u;} \
          else if(_gi&8u){_b=28u;_qm=4u;} \
          else if(_gi&16u){_b=27u;_qm=2u;} \
          else{_b=26u;_qm=1u;} \
        } \
      } \
      if(_do_st){ \
        _q^=_qm;rw4_u32 _dir=(_q&_qm)?1u:0u; \
        if(_b==31u){ \
          rw4_u32 _e1,_a1;rw4_r16_b31(&_s,(_bh->ef15_x>>31u)&1u,(_bh->ab15_x>>31u)&1u,&_e1,&_a1); \
          _s.e17=_e1;_s.a17=_a1;_s.e16_top^=0x80000000u;_s.a16_top^=0x80000000u; \
          _s.S1v^=0x02100040u;_s.S0v^=0x20040200u; \
        }else{ \
          rw4_r16_st_t _sn;rw4_r16_sflip(&_s,_bh->f15,_bh->ef15_x,_bh->ab15_x,_b,_dir,&_sn);rw4_copy_r16(&_s,&_sn); \
          if(!_r17_go){_r17_go=1u;_r17_rs=_b-25u;}else if((_b-25u)<_r17_rs)_r17_rs=_b-25u; \
        } \
        rw4_flip_b(&_l,_b); \
        rw4_step_trees(&_t,&_t,_b); \
      } \
      if(_do_ev){ \
        if(_r17_go){for(rw4_u32 _ri=_r17_rs;_ri<6u;_ri++)rw4_r17p_bit(&_r,_ri,_s.e17,_s.a17,_bh,_sh,&_r);_r17_go=0u;} \
        rw4_u32 _ch6,_mj6,_xa6,_xf6,_s6,_cm7; \
        rw4_col6_setup(_bh,_sh,&_r,&_s,&_t,&_ch6,&_mj6,&_xa6,&_xf6,&_s6,&_cm7); \
        (w_out)=rw4_eval_lane_from_r16(_bh,_sh,&_l,&_r,_q,_s.a16_top,_s.e16_top,_s.a17,_s.e17, \
          _ch6,_mj6,_xa6,_xf6,_s6,_cm7, \
          _t.p17.s,_t.p19.s,_t.p26.s,_t.p29.s,_t.p30.s,_t.p31.s,_t.p32.s,_t.p34.s,_t.p37.s,_t.p38.s); \
        (q_out)=_q;cb_stmt; \
      } \
    } \
}while(0)

#endif


ALWAYS_INLINE blk16_t r40_v10_init_b0(u32 c26, u32 c29, u32 cw14, u32 unused_pad) {
  (void)unused_pad;
  blk16_t b0;
  rw4_init_b0(c26, c29, cw14 & 0x7FFFFFFFu,
    &b0.w[0],&b0.w[1],&b0.w[2],&b0.w[3],&b0.w[4],&b0.w[5],&b0.w[6],&b0.w[7],
    &b0.w[8],&b0.w[9],&b0.w[10],&b0.w[11],&b0.w[12],&b0.w[13],&b0.w[14],&b0.w[15]);
  return b0;
}
ALWAYS_INLINE void r40_v4_make_bh(sw_hoist_t sw, rw4_bh_t *bh) {
  bh->a15 = sw.a15; bh->b15 = sw.b15; bh->c15 = sw.c15;
  bh->e15 = sw.e15; bh->f15 = sw.f15; bh->g15 = sw.g15;
  bh->a16_b0 = sw.a16_base; bh->e16_b0 = sw.e16_base;
  bh->c26 = sw.c26; bh->c29 = sw.c29; bh->w14 = sw.w14;
  bh->c_r16 = sw.c_r16; bh->c_r17 = sw.c_r17; bh->c_r18 = sw.c_r18;
  bh->ab15_x = sw.a15 ^ sw.b15; bh->ef15_x = sw.e15 ^ sw.f15;
  u32 ab15 = sw.a15 & sw.b15;
  bh->cr16p = sw.c_r16 + ab15; bh->dr16p = sw.c15 - ab15;
}
ALWAYS_INLINE void r40_v4_acc_one(u32 w0_bl, u32 q, u32 a0) {
  u32 k0 = a0 >> R40_V3_D_DROP, wi = w0_bl + ((q >> 5u) & 1u), m = 1u << (q & 31u);
  for (u32 p = 0u; p < 27u; p++) {
    R40_V10_DRAW_K_BP[p][wi] |= (0u - (k0 & 1u)) & m;
    k0 >>= 1u;
  }
  for (u32 p = 0u; p < 13u; p++) {
    R40_V10_DRAW_T_BP[p][wi] |= (0u - (a0 & 1u)) & m;
    a0 >>= 1u;
  }
}
static rw4_sh_t g_rw4_sh;
static rw4_gray_t g_rw4_gs;
static u32 g_rw4_dirty = 1u;
/* Unified 6-bit reflected Gray batch generator AND single-lane evaluator (K_f=1 on ALL inner rw4_* helpers!). */
COLD_NOINLINE u32 r40_v4_gen_or_eval(sw_hoist_t sw, u32 batch_off, u32 bi, u32 single_bi, rw4_sh_t *sh, rw4_gray_t *gs) {
  rw4_bh_t bh; r40_v4_make_bh(sw, &bh);
  u32 is_one = (u32)(single_bi < R40_B_FILL);
  u32 is_rev = bi & 1u, bl_s = is_one ? (single_bi >> 6u) : 0u, bl_e = is_one ? (bl_s + 1u) : 200u;
  u32 q_tgt = single_bi & 0x3Fu, out_one = 0u;
  for (u32 bl = bl_s; bl < bl_e; bl++) {
    u32 br = is_rev ? (199u - bl) : bl;
    u32 w15_lo = batch_off | rw4_w15lo_from_bl(br);
    u32 _do_init = (is_one || g_rw4_dirty || (bi == 0u && bl == 0u)) ? 1u : 0u;
    u32 _fb = 0u;
    if (_do_init) { g_rw4_dirty = is_one; }
    else { u32 diff = sh->w15_0 ^ w15_lo; while (((diff >> _fb) & 1u) == 0u) _fb++; }
    rw4_outer_init_or_step(&bh, sh, gs, w15_lo, _fb, _do_init);
    u32 w0_bl = bl << 1u;
    if (!is_one) {
      for (u32 p = 0u; p < 27u; p++) { R40_V10_DRAW_K_BP[p][w0_bl] = 0u; R40_V10_DRAW_K_BP[p][w0_bl + 1u] = 0u; }
      for (u32 p = 0u; p < 13u; p++) { R40_V10_DRAW_T_BP[p][w0_bl] = 0u; R40_V10_DRAW_T_BP[p][w0_bl + 1u] = 0u; }
    }
    u32 oq, oa;
    RW4_GRAY64_OR_ONE(&bh, sh, gs, is_one, q_tgt, oq, oa, { if (is_one) out_one = oa; else r40_v4_acc_one(w0_bl, oq, oa); });
  }
  return out_one;
}
/* Single-lane a38 evaluator sharing r40_v4_gen_or_eval() & g_rw4_sh/gs (-500 B cg_stk, K_f=1!). */
ALWAYS_INLINE u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 is_rev, u32 idx_d) {
  return r40_v4_gen_or_eval(sw, batch_off, is_rev, idx_d, &g_rw4_sh, &g_rw4_gs);
}

/* === R40 v5.0: 1-line OrOffCompact k=8 (C=256, s_leaf=64, 0 tag_bp, 0 mark_bp) + natural unary EF + pruned prefix tree + Mode A draw_t_bp[13] === */
_Static_assert(R40_V3_B == 16384u && R40_V3_C == 256u && R40_V3_S_LEAF == 64u && R40_V3_W_LEAF == 2u, "k=8 OrOffCompact geometry");
_Static_assert((R40_V3_B_FILL % 64u) == 0u && R40_V3_T_WORDS * 32u == R40_V3_B_FILL, "B_fill=N*64, draw_t_bp exact");
_Static_assert(R40_V3_KB_DRAW == 27u && R40_V3_KB_LEAF == 19u && (R40_V3_T_WORDS % 4u) == 0u, "d=5 k=8 leaf & 4x unroll exact");

ALWAYS_INLINE u32 r40_v50_popcnt32(u32 x) {
  x = x - ((x >> 1u) & 0x55555555u);
  x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
  x = (x + (x >> 4u)) & 0x0F0F0F0Fu;
  x = x + (x >> 8u);
  x = x + (x >> 16u);
  return x & 0x3Fu;
}
COLD_NOINLINE u32 r40_v50_take_k_ones(u32 x, u32 k, u32 *out_pop) {
  u32 s1 = (x & 0x55555555u) + ((x >> 1u) & 0x55555555u);
  u32 s2 = (s1 & 0x33333333u) + ((s1 >> 2u) & 0x33333333u);
  u32 s4 = (s2 & 0x0F0F0F0Fu) + ((s2 >> 4u) & 0x0F0F0F0Fu);
  u32 s8 = (s4 & 0x00FF00FFu) + ((s4 >> 8u) & 0x00FF00FFu);
  u32 pop = (s8 & 0x1Fu) + ((s8 >> 16u) & 0x1Fu);
  *out_pop = pop;
  u32 rem = k, pos = 0u, v4 = s4, v2 = s2, v1 = s1, vx = x;
  u32 c16 = s8 & 0x1Fu, g16 = (u32)(rem >= c16), m16 = 0u - g16;
  rem -= c16 & m16; pos += 16u & m16;
  v4 = g16 ? (v4 >> 16u) : v4; v2 = g16 ? (v2 >> 16u) : v2; v1 = g16 ? (v1 >> 16u) : v1; vx = g16 ? (vx >> 16u) : vx;
  u32 c8 = v4 & 0x0Fu, g8 = (u32)(rem >= c8), m8 = 0u - g8;
  rem -= c8 & m8; pos += 8u & m8;
  v2 = g8 ? (v2 >> 8u) : v2; v1 = g8 ? (v1 >> 8u) : v1; vx = g8 ? (vx >> 8u) : vx;
  u32 c4 = v2 & 0x07u, g4 = (u32)(rem >= c4), m4 = 0u - g4;
  rem -= c4 & m4; pos += 4u & m4;
  v1 = g4 ? (v1 >> 4u) : v1; vx = g4 ? (vx >> 4u) : vx;
  u32 c2 = v1 & 0x03u, g2 = (u32)(rem >= c2), m2 = 0u - g2;
  rem -= c2 & m2; pos += 2u & m2;
  vx = g2 ? (vx >> 2u) : vx;
  pos += (u32)(rem >= (vx & 1u));
  u32 b = 1u;
  b = (pos & 1u) ? (b << 1u) : b;
  b = (pos & 2u) ? (b << 2u) : b;
  b = (pos & 4u) ? (b << 4u) : b;
  b = (pos & 8u) ? (b << 8u) : b;
  b = (pos & 16u) ? (b << 16u) : b;
  u32 all_m = 0u - (u32)(k >= pop);
  return ((b - 1u) | all_m) & x;
}
ALWAYS_INLINE u32 r40_v50_mask_ge_zr_w(u32 zR_rel, u32 sw_all_mask) {
  u32 gt0 = 0u - (u32)(zR_rel > 0u);
  u32 lt32 = 0u - (u32)(zR_rel < 32u);
  u32 b = 1u;
  b = (zR_rel & 1u) ? (b << 1u) : b;
  b = (zR_rel & 2u) ? (b << 2u) : b;
  b = (zR_rel & 4u) ? (b << 4u) : b;
  b = (zR_rel & 8u) ? (b << 8u) : b;
  b = (zR_rel & 16u) ? (b << 16u) : b;
  u32 lt_m = ((b - 1u) & gt0 & lt32) | (~lt32);
  return (~lt_m) ^ sw_all_mask;
}
ALWAYS_INLINE u32 r40_v50_mask_ge_small(u32 zR, u32 swa, u32 w_bits) {
  u32 b = 1u;
  if (w_bits >= 1u) b = (zR & 1u) ? (b << 1u) : b;
  if (w_bits >= 2u) b = (zR & 2u) ? (b << 2u) : b;
  if (w_bits >= 3u) b = (zR & 4u) ? (b << 4u) : b;
  if (w_bits >= 4u) b = (zR & 8u) ? (b << 8u) : b;
  return (~(b - 1u)) ^ swa;
}
COLD_NOINLINE void r40_v50_word_sw_masks(u32 mark_w, u32 z32, u32 sw_out[5]) {
  u32 s1 = (mark_w & 0x55555555u) + ((mark_w >> 1u) & 0x55555555u);
  u32 s2 = (s1 & 0x33333333u) + ((s1 >> 2u) & 0x33333333u);
  u32 s4 = (s2 & 0x0F0F0F0Fu) + ((s2 >> 4u) & 0x0F0F0F0Fu);
  u32 s8 = (s4 & 0x00FF00FFu) + ((s4 >> 8u) & 0x00FF00FFu);
  u32 mL16 = s8 & 0x1Fu, zL16 = z32 & 15u, zR16 = (zL16 + mL16) & 15u;
  sw_out[4] = r40_v50_mask_ge_small(zR16, 0u - (((z32 + mL16) >> 4u) & 1u), 4u) & 0x0000FFFFu;
  u32 mL8_0 = s4 & 0x0Fu, mL8_1 = (s4 >> 16u) & 0x0Fu;
  u32 zL8_0 = zL16 & 7u, zL8_1 = zR16 & 7u;
  u32 zR8_0 = (zL8_0 + mL8_0) & 7u, zR8_1 = (zL8_1 + mL8_1) & 7u;
  u32 m8_0 = r40_v50_mask_ge_small(zR8_0, 0u - (((zL16 + mL8_0) >> 3u) & 1u), 3u);
  u32 m8_1 = r40_v50_mask_ge_small(zR8_1, 0u - (((zR16 + mL8_1) >> 3u) & 1u), 3u);
  sw_out[3] = (m8_0 & 0x00FFu) | ((m8_1 & 0x00FFu) << 16u);
  u32 z8[4] = { zL8_0, zR8_0, zL8_1, zR8_1 }, z4[8], sw2 = 0u;
  for (u32 n = 0u; n < 4u; n++) {
    u32 mL = (s2 >> (n * 8u)) & 7u, z = z8[n], zL = z & 3u, zR = (zL + mL) & 3u;
    sw2 |= (r40_v50_mask_ge_small(zR, 0u - (((z + mL) >> 2u) & 1u), 2u) & 0xFu) << (n * 8u);
    z4[2u * n] = zL; z4[2u * n + 1u] = zR;
  }
  sw_out[2] = sw2;
  u32 z2[16], sw1 = 0u;
  for (u32 n = 0u; n < 8u; n++) {
    u32 mL = (s1 >> (n * 4u)) & 3u, z = z4[n], zL = z & 1u, zR = (zL + mL) & 1u;
    sw1 |= (((3u ^ zR) ^ (0u - (((z + mL) >> 1u) & 1u))) & 3u) << (n * 4u);
    z2[2u * n] = zL; z2[2u * n + 1u] = zR;
  }
  sw_out[1] = sw1;
  u32 z0_mask = 0u;
  for (u32 n = 0u; n < 16u; n++) z0_mask |= z2[n] << (n * 2u);
  u32 m0 = mark_w & 0x55555555u, m1 = (mark_w >> 1u) & 0x55555555u;
  sw_out[0] = (m0 ^ m1) & (m1 ^ z0_mask);
}
/* Pure 0-gate compile-time wire permutations (ZERO loops, ZERO variable shifts, ZERO additions, ZERO runtime arrays!):
 * Every `&` is a compile-time constant bit-selection mask, every `<<`/`>>` is a constant wire rename,
 * and every `|` combines strictly bit-disjoint supports (proved pairwise AND == 0 across all 32 bits).
 * Literal caps-v7 cost of each u16 CSWAP stage = 16 XOR1 + 16 AND1 + 16 XOR1 + 16 XOR1 = 64 g (4.000 g/pair!). */
ALWAYS_INLINE u16 v54_pack_st0(u32 x) {
  u32 t = x & 0x55555555u;
  t = (t & 0x11111111u) | ((t >> 1u) & 0x22222222u);
  t = (t & 0x03030303u) | ((t >> 2u) & 0x0C0C0C0Cu);
  t = (t & 0x000F000Fu) | ((t >> 4u) & 0x00F000F0u);
  return (u16)((t & 0x000000FFu) | ((t >> 8u) & 0x0000FF00u));
}
ALWAYS_INLINE u16 v54_pack_st1(u32 x) {
  u32 t = x & 0x33333333u;
  t = (t & 0x03030303u) | ((t >> 2u) & 0x0C0C0C0Cu);
  t = (t & 0x000F000Fu) | ((t >> 4u) & 0x00F000F0u);
  return (u16)((t & 0x000000FFu) | ((t >> 8u) & 0x0000FF00u));
}
ALWAYS_INLINE u16 v54_pack_st2(u32 x) {
  u32 t = x & 0x0F0F0F0Fu;
  t = (t & 0x000F000Fu) | ((t >> 4u) & 0x00F000F0u);
  return (u16)((t & 0x000000FFu) | ((t >> 8u) & 0x0000FF00u));
}
ALWAYS_INLINE u16 v54_pack_st3(u32 x) {
  u32 t = x & 0x00FF00FFu;
  return (u16)((t & 0x000000FFu) | ((t >> 8u) & 0x0000FF00u));
}
ALWAYS_INLINE u32 v54_spread_st0(u16 v) {
  u32 t = (u32)v;
  t = (t & 0x000000FFu) | ((t << 8u) & 0x00FF0000u);
  t = (t & 0x000F000Fu) | ((t << 4u) & 0x0F000F00u);
  t = (t & 0x03030303u) | ((t << 2u) & 0x30303030u);
  return (t & 0x11111111u) | ((t << 1u) & 0x44444444u);
}
ALWAYS_INLINE u32 v54_spread_st1(u16 v) {
  u32 t = (u32)v;
  t = (t & 0x000000FFu) | ((t << 8u) & 0x00FF0000u);
  t = (t & 0x000F000Fu) | ((t << 4u) & 0x0F000F00u);
  return (t & 0x03030303u) | ((t << 2u) & 0x30303030u);
}
ALWAYS_INLINE u32 v54_spread_st2(u16 v) {
  u32 t = (u32)v;
  t = (t & 0x000000FFu) | ((t << 8u) & 0x00FF0000u);
  return (t & 0x000F000Fu) | ((t << 4u) & 0x0F000F00u);
}
ALWAYS_INLINE u32 v54_spread_st3(u16 v) {
  u32 t = (u32)v;
  return (t & 0x000000FFu) | ((t << 8u) & 0x00FF0000u);
}
ALWAYS_INLINE void v54_cswap16(u16 *lo, u16 *hi, u16 sw16) {
  u16 d = (u16)((*lo ^ *hi) & sw16);
  *lo = (u16)(*lo ^ d);
  *hi = (u16)(*hi ^ d);
}
static struct { u32 x, s0, s1, s2, s3, s4; } g_sw5;
COLD_NOINLINE void r40_v50_apply_sw5(void) {
  u32 x = g_sw5.x;
  u16 lo, hi;
  lo = v54_pack_st0(x); hi = v54_pack_st0(x >> 1u); v54_cswap16(&lo, &hi, v54_pack_st0(g_sw5.s0));
  x = v54_spread_st0(lo) | (v54_spread_st0(hi) << 1u);
  lo = v54_pack_st1(x); hi = v54_pack_st1(x >> 2u); v54_cswap16(&lo, &hi, v54_pack_st1(g_sw5.s1));
  x = v54_spread_st1(lo) | (v54_spread_st1(hi) << 2u);
  lo = v54_pack_st2(x); hi = v54_pack_st2(x >> 4u); v54_cswap16(&lo, &hi, v54_pack_st2(g_sw5.s2));
  x = v54_spread_st2(lo) | (v54_spread_st2(hi) << 4u);
  lo = v54_pack_st3(x); hi = v54_pack_st3(x >> 8u); v54_cswap16(&lo, &hi, v54_pack_st3(g_sw5.s3));
  x = v54_spread_st3(lo) | (v54_spread_st3(hi) << 8u);
  lo = (u16)x; hi = (u16)(x >> 16u); v54_cswap16(&lo, &hi, (u16)g_sw5.s4);
  g_sw5.x = (u32)lo | ((u32)hi << 16u);
}
/* Hypercube Butterfly-OrOffCompact (m_grp=128, nw=4, 56 stages) + 32x32 round-robin transpose! */
/* Zero local/parameter arrays, zero runtime loops, zero variable shifts!
 * Full 32-bit literal caps-v7 cost per V54_TR_SW = 32 XOR1 + 32 AND1 + 32 XOR1 + 32 XOR1 = 128 g.
 * 432 tiles x (8*4 + 4*4 + 4*4 + 4*4 = 80 swaps/tile) x 128 g = 4,423,680 g/batch. */
#define V54_TR_SW(i_, j_, sh_, m_) do { \
  u32 _t = (((i_) >> (sh_)) ^ (j_)) & (m_); \
  (i_) ^= (_t << (sh_)); (j_) ^= _t; \
} while (0)
static struct { u32 a0, a1, a2, a3, b0, b1, b2, b3; } g_tr;
COLD_NOINLINE void v54_tr_blk4(void) {
  V54_TR_SW(g_tr.a0, g_tr.a1, 1u, 0x55555555u); V54_TR_SW(g_tr.a2, g_tr.a3, 1u, 0x55555555u);
  V54_TR_SW(g_tr.a0, g_tr.a2, 2u, 0x33333333u); V54_TR_SW(g_tr.a1, g_tr.a3, 2u, 0x33333333u);
}
COLD_NOINLINE void v54_tr_sw4_st2(void) {
  V54_TR_SW(g_tr.a0, g_tr.b0, 4u, 0x0F0F0F0Fu); V54_TR_SW(g_tr.a1, g_tr.b1, 4u, 0x0F0F0F0Fu);
  V54_TR_SW(g_tr.a2, g_tr.b2, 4u, 0x0F0F0F0Fu); V54_TR_SW(g_tr.a3, g_tr.b3, 4u, 0x0F0F0F0Fu);
}
COLD_NOINLINE void v54_tr_sw4_st3(void) {
  V54_TR_SW(g_tr.a0, g_tr.b0, 8u, 0x00FF00FFu); V54_TR_SW(g_tr.a1, g_tr.b1, 8u, 0x00FF00FFu);
  V54_TR_SW(g_tr.a2, g_tr.b2, 8u, 0x00FF00FFu); V54_TR_SW(g_tr.a3, g_tr.b3, 8u, 0x00FF00FFu);
}
COLD_NOINLINE void v54_tr_sw4_st4(void) {
  V54_TR_SW(g_tr.a0, g_tr.b0, 16u, 0x0000FFFFu); V54_TR_SW(g_tr.a1, g_tr.b1, 16u, 0x0000FFFFu);
  V54_TR_SW(g_tr.a2, g_tr.b2, 16u, 0x0000FFFFu); V54_TR_SW(g_tr.a3, g_tr.b3, 16u, 0x0000FFFFu);
}
COLD_NOINLINE void v54_tr_ld_st4_v(u32 ob, u32 op) {
  if (op < 2u) {
    u32 w0 = g_scr.p2.v_bp[ob], w1 = g_scr.p2.v_bp[ob + 2u], w2 = g_scr.p2.v_bp[ob + 4u], w3 = g_scr.p2.v_bp[ob + 6u];
    if (op) { g_tr.b0 = w0; g_tr.b1 = w1; g_tr.b2 = w2; g_tr.b3 = w3; }
    else    { g_tr.a0 = w0; g_tr.a1 = w1; g_tr.a2 = w2; g_tr.a3 = w3; }
  } else {
    u32 sb = op & 1u;
    g_scr.p2.v_bp[ob]      = sb ? g_tr.b0 : g_tr.a0;
    g_scr.p2.v_bp[ob + 2u] = sb ? g_tr.b1 : g_tr.a1;
    g_scr.p2.v_bp[ob + 4u] = sb ? g_tr.b2 : g_tr.a2;
    g_scr.p2.v_bp[ob + 6u] = sb ? g_tr.b3 : g_tr.a3;
  }
}
COLD_NOINLINE void v51_cswap_pair(u32 wa, u32 wb, u32 sw, u32 bit_pos) {
  u32 dm = (g_scr.p2.v_bp[wa] ^ g_scr.p2.v_bp[wb]) & sw;
  g_scr.p2.v_bp[wa] ^= dm; g_scr.p2.v_bp[wb] ^= dm;
  for (u32 p = 0u; p < bit_pos; p++) {
    dm = (g_scr.p2.draw_k_bp[p][wa] ^ g_scr.p2.draw_k_bp[p][wb]) & sw;
    g_scr.p2.draw_k_bp[p][wa] ^= dm; g_scr.p2.draw_k_bp[p][wb] ^= dm;
  }
}
COLD_NOINLINE void v51_bfly_oc_split_nw4(u32 wa, u32 wb, u32 bit_pos) {
  u32 *v_bp = g_scr.p2.v_bp;
  u32 wi[4]; wi[0] = wa; wi[1] = wa + 1u; wi[2] = wb; wi[3] = wb + 1u;
  u32 n1 = 0u, n0 = 0u;
  for (u32 i = 0u; i < 4u; i++) {
    u32 w = wi[i], vw = v_bp[w], bw = g_scr.p2.draw_k_bp[bit_pos][w], m1 = vw & bw;
    g_scr.p2.draw_k_bp[bit_pos][w] = m1;
    for (u32 _q = 0u; _q < 2u; _q++) { u32 _pc = r40_v50_popcnt32(_q ? (vw & ~bw) : m1); if (_q) n0 += _pc; else n1 += _pc; }
  }
  u32 c1 = (u32)(n1 > 64u), c0 = (u32)(n0 > 64u), mc1 = 0u - c1, mc0 = 0u - c0, mca = ~(mc1 | mc0);
  u32 rem = c1 ? (n1 - 64u) : (c0 ? (n0 - 64u) : (64u - n1));
  u8 c4[4];
  for (u32 i = 0u; i < 4u; i++) {
    u32 w = wi[i], vw = v_bp[w], m1 = g_scr.p2.draw_k_bp[bit_pos][w], m0 = vw & ~m1;
    u32 src = (m1 & mc1) | (m0 & mc0) | ((~vw) & mca), pop = 0u;
    u32 sel = r40_v50_take_k_ones(src, rem, &pop);
    rem = (rem > pop) ? (rem - pop) : 0u;
    u32 mk = (m1 & ~(sel & mc1)) | ((~vw) & mc0) | (sel & (mca | mc0));
    g_scr.p2.draw_k_bp[bit_pos][w] = mk; v_bp[w] = vw & ~(sel & (mc1 | mc0));
    c4[i] = (u8)r40_v50_popcnt32(mk);
  }
  u32 mL64 = (u32)c4[0] + (u32)c4[1], zR64 = mL64 & 63u;
  u32 zw[4]; zw[0] = 0u; zw[1] = (u32)c4[0] & 31u; zw[2] = zR64 & 31u; zw[3] = (zR64 + (u32)c4[2]) & 31u;
  for (u32 i = 0u; i < 4u; i++) {
    u32 w = wi[i], sw5[5];
    r40_v50_word_sw_masks(g_scr.p2.draw_k_bp[bit_pos][w], zw[i], sw5);
    g_sw5.s0 = sw5[0]; g_sw5.s1 = sw5[1]; g_sw5.s2 = sw5[2]; g_sw5.s3 = sw5[3]; g_sw5.s4 = sw5[4];
    for (u32 p = 0u; p <= bit_pos; p++) {
      if (p == bit_pos) g_sw5.x = v_bp[w]; else g_sw5.x = g_scr.p2.draw_k_bp[p][w];
      r40_v50_apply_sw5();
      if (p == bit_pos) v_bp[w] = g_sw5.x; else g_scr.p2.draw_k_bp[p][w] = g_sw5.x;
    }
  }
  u32 zb = zR64 + (u32)c4[2], swa6 = 0u - (((64u + mL64) >> 6u) & 1u);
  for (u32 q = 0u; q < 4u; q++) {
    u32 xa = (q == 1u) ? wi[2] : wi[q & 1u], xb = (q == 0u) ? wi[1] : ((q == 2u) ? wi[2] : wi[3]);
    u32 zr = (q == 0u) ? ((u32)c4[0] & 31u) : ((q == 1u) ? (zb & 31u) : ((q == 2u) ? ((zR64 >= 32u) ? 32u : zR64) : ((zR64 <= 32u) ? 0u : (zR64 - 32u))));
    u32 swa = (q == 0u) ? (0u - (((u32)c4[0] >> 5u) & 1u)) : ((q == 1u) ? (0u - ((zb >> 5u) & 1u)) : swa6);
    v51_cswap_pair(xa, xb, r40_v50_mask_ge_zr_w(zr, swa), bit_pos);
  }
}
COLD_NOINLINE void r40_v51_bfly_partition_k8(void) {
  for (u32 p = 0u; p < R40_V3_KB_DRAW; p++) {
    for (u32 sub = 0u; sub < 4u; sub++) {
      for (u32 q_hi = 0u; q_hi < 2u; q_hi++) {
        for (u32 g_hi = 0u; g_hi < 2u; g_hi++) {
          u32 base = (g_hi << 8u) | (sub << 1u) | q_hi, ob = (sub << 7u) | (q_hi << 6u) | g_hi;
          for (u32 st = 1u; st < 5u; st++) {
            u32 n_c = (st == 1u) ? 8u : 4u;
            u32 sh = (st == 2u) ? 2u : ((st == 3u) ? 3u : 4u);
            u32 d = 2u << sh, hm = (1u << (sh - 2u)) - 1u;
            for (u32 c = 0u; c < n_c; c++) {
              u32 oa = ob + (c << 3u), oc = oa, n_ph = 1u;
              if (st == 1u) {
                u32 cb = base + (c << 5u), cg = (g_hi << 5u) | (c << 2u);
                g_tr.a0 = ((cg + 0u) < R40_V51_N_GROUPS) ? g_scr.p2.draw_k_bp[p][cb + (0u << 3u)] : 0u;
                g_tr.a1 = ((cg + 1u) < R40_V51_N_GROUPS) ? g_scr.p2.draw_k_bp[p][cb + (1u << 3u)] : 0u;
                g_tr.a2 = ((cg + 2u) < R40_V51_N_GROUPS) ? g_scr.p2.draw_k_bp[p][cb + (2u << 3u)] : 0u;
                g_tr.a3 = ((cg + 3u) < R40_V51_N_GROUPS) ? g_scr.p2.draw_k_bp[p][cb + (3u << 3u)] : 0u;
                v54_tr_blk4();
              } else {
                u32 lo = c & hm, hi = c >> (sh - 2u);
                oa = ob + (((hi << (sh - 1u)) | lo) << 3u); oc = oa + d; n_ph = 4u;
              }
              for (u32 ph = 0u; ph < n_ph; ph++) {
                u32 ob_p = (st == 1u) ? oa : ((ph & 1u) ? oc : oa);
                u32 op_p = (st == 1u) ? 2u : ph;
                v54_tr_ld_st4_v(ob_p, op_p);
                if (st != 1u && ph == 1u) {
                  if (st == 2u) v54_tr_sw4_st2();
                  else if (st == 3u) v54_tr_sw4_st3();
                  else v54_tr_sw4_st4();
                }
              }
            }
          }
        }
      }
    }
    for (u32 w = 0u; w < 512u; w++) g_scr.p2.draw_k_bp[p][w] = g_scr.p2.v_bp[w];
  }
  u32 tail_g = R40_V51_N_GROUPS - 32u;
  u32 tail_m = (R40_V51_N_GROUPS <= 32u) ? 0u : ((tail_g >= 32u) ? 0xFFFFFFFFu : ((1u << tail_g) - 1u));
  u32 lo_m = (R40_V51_N_GROUPS >= 32u) ? 0xFFFFFFFFu : ((1u << R40_V51_N_GROUPS) - 1u);
  for (u32 c = 0u; c < 256u; c++) { g_scr.p2.v_bp[c << 1u] = lo_m; g_scr.p2.v_bp[(c << 1u) | 1u] = tail_m; }
  for (u32 t = 0u; t < R40_V3_K_LVL; t++) {
    u32 stride = 1u << (R40_V3_K_LVL - 1u - t), bit_pos = (R40_V3_KB_DRAW - 1u) - t;
    for (u32 h = 0u; h < 256u; h++) {
      if (h & stride) continue;
      v51_bfly_oc_split_nw4(h << 1u, (h ^ stride) << 1u, bit_pos);
    }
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

/* Mode A hit verifier: gidx and FULL 32-bit k32 are ALREADY in registers (ZERO ef_scan, ZERO n_cm tie loss!). */
COLD_NOINLINE u32 check_hit_v50(sw_hoist_t sw, u32 batch_off, u32 is_rev, u32 gidx, u32 k32) {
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
  for (u32 wb = 0u; wb < R40_V3_T_WORDS; wb += 4u) {
    for (u32 q = 0u; q < 4u; q++) {
      u32 w = wb + q, mq;
      R40_T13_AND_W(mq, w);
      if (!mq) continue;
      for (u32 bi = 0u; bi < 32u; bi++) {
        if (!((mq >> bi) & 1u)) continue;
        if (n_a38 >= R40_V50_A38_CAP) break;
        n_a38++;
        u32 idx_d = (w << 5u) | bi;
        if (a38_eval_one(sw, batch_off, is_rev, idx_d) == k32) { hit_bi = idx_d; break; }
      }
      if (n_a38 >= R40_V50_A38_CAP || hit_bi < R40_B_FILL) break;
    }
    if (n_a38 >= R40_V50_A38_CAP || hit_bi < R40_B_FILL) break;
  }
  if (hit_bi >= R40_B_FILL) return 0u;
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | rw4_w15lo_from_bl(is_rev ? (199u - (hit_bi >> 6u)) : (hit_bi >> 6u)) | ((hit_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  u32 d_a39 = cv1.w[0] - SHA256_IV_0;
  if (g_p2s_a32_pair_hi >= P2_SUP_A32_PAIR_HI) return 0u;
  SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
  if (g_pay_a39[gidx] == d_a39 && g_p2s_g1 < P2_SUP_G1_CAP) {
    g_p2s_g1++;
    if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
    /* Single g_w1_pb / scalar g_w1_b8_0_0..1_7 are unaliased from g_scr.p2 (0 seen cache): ZERO restore needed! */
  }
  return 0u;
}
#undef R40_T13_AND_W

/* 23:33Z-clean 100% compile-time fixed-address delta-3 u32 bit-plane tape scan! */
ALWAYS_INLINE void d3_load_bkt(u32 w0) {
  d3_bkt_t *s = &g_d3;
  s->m0 = (u64)g_scr.p2.v_bp[w0] | ((u64)g_scr.p2.v_bp[w0 + 1u] << 32u);
  for (u32 q = 0u; q < 19u; q++) {
    u64 v = (u64)g_scr.p2.draw_k_bp[q][w0] | ((u64)g_scr.p2.draw_k_bp[q][w0 + 1u] << 32u);
    if (q==0u) s->k0=v; else if (q==1u) s->k1=v; else if (q==2u) s->k2=v; else if (q==3u) s->k3=v;
    else if (q==4u) s->k4=v; else if (q==5u) s->k5=v; else if (q==6u) s->k6=v; else if (q==7u) s->k7=v;
    else if (q==8u) s->k8=v; else if (q==9u) s->k9=v; else if (q==10u) s->k10=v; else if (q==11u) s->k11=v;
    else if (q==12u) s->k12=v; else if (q==13u) s->k13=v; else if (q==14u) s->k14=v; else if (q==15u) s->k15=v;
    else if (q==16u) s->k16=v; else if (q==17u) s->k17=v; else s->k18=v;
  }
  s->m1 = s->m0 & ~s->k18; s->m2 = s->m1 & ~s->k17; s->m3 = s->m2 & ~s->k16; s->m4 = s->m3 & ~s->k15;
  s->m5 = s->m4 & ~s->k14; s->m6 = s->m5 & ~s->k13; s->m7 = s->m6 & ~s->k12; s->m8 = s->m7 & ~s->k11;
}
ALWAYS_INLINE void d3_step_all(u32 eq_m, u32 gt_m, u32 nh) {
  d3_bkt_t *s = &g_d3;
  for (u32 lv = 0u; lv < 8u; lv++) {
    u32 bm = 128u >> lv;
    if (!((eq_m | gt_m) & bm)) continue;
    u64 par = (lv==0u)?s->m0:(lv==1u)?s->m1:(lv==2u)?s->m2:(lv==3u)?s->m3:(lv==4u)?s->m4:(lv==5u)?s->m5:(lv==6u)?s->m6:s->m7;
    u64 cur = (lv==0u)?s->m1:(lv==1u)?s->m2:(lv==2u)?s->m3:(lv==3u)?s->m4:(lv==4u)?s->m5:(lv==5u)?s->m6:(lv==6u)?s->m7:s->m8;
    u64 kk  = (lv==0u)?s->k18:(lv==1u)?s->k17:(lv==2u)?s->k16:(lv==3u)?s->k15:(lv==4u)?s->k14:(lv==5u)?s->k13:(lv==6u)?s->k12:s->k11;
    u64 nx = (eq_m & bm) ? (par ^ cur) : (par & (kk ^ ((u64)((nh >> (7u - lv)) & 1u) - 1ULL)));
    if (lv==0u) s->m1=nx; else if (lv==1u) s->m2=nx; else if (lv==2u) s->m3=nx; else if (lv==3u) s->m4=nx;
    else if (lv==4u) s->m5=nx; else if (lv==5u) s->m6=nx; else if (lv==6u) s->m7=nx; else s->m8=nx;
  }
}
LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off, u32 bi, rw4_sh_t *sh, rw4_gray_t *gs) {
  u32 is_rev = bi & 1u;
  (void)r40_v4_gen_or_eval(sw, batch_off, bi, R40_B_FILL, sh, gs);
  r40_v51_bfly_partition_k8();
  u32 st1a_cnt = 0u, st1b_cnt = 0u, st1c_cnt = 0u, st2_cnt = 0u;
  d3_bkt_t *s = &g_d3;
  for (u32 p = 0u; p < R40_CORE_CHUNKS; p++) {
    u32 w0 = p << 1u, ci = (u32)g_bkt_ci_off[p];
    d3_load_bkt(w0);
    u32 cur_nz = (s->m8 != 0ULL), h = 0u, active = 1u, wbase = p * R40_V51_TW_BKT;
    for (u32 tw = 0u; tw < R40_V51_TW_BKT; tw++) {
      u32 wi = wbase + tw;
      u32 dd0 = g_bkt_d_0[wi], dd1 = g_bkt_d_1[wi], dd2 = g_bkt_d_2[wi];
      u32 lb0=g_bkt_lo_bp_0[wi],lb1=g_bkt_lo_bp_1[wi],lb2=g_bkt_lo_bp_2[wi],lb3=g_bkt_lo_bp_3[wi],lb4=g_bkt_lo_bp_4[wi],lb5=g_bkt_lo_bp_5[wi],lb6=g_bkt_lo_bp_6[wi],lb7=g_bkt_lo_bp_7[wi],lb8=g_bkt_lo_bp_8[wi],lb9=g_bkt_lo_bp_9[wi],lb10=g_bkt_lo_bp_10[wi],lb11=g_bkt_lo_bp_11[wi],lb12=g_bkt_lo_bp_12[wi],lb13=g_bkt_lo_bp_13[wi],lb14=g_bkt_lo_bp_14[wi],lb15=g_bkt_lo_bp_15[wi];
      for (u32 bi = 0u; bi < 32u; bi++) {
        u32 d = (dd0 & 1u) | ((dd1 & 1u) << 1u) | ((dd2 & 1u) << 2u);
        dd0 >>= 1u; dd1 >>= 1u; dd2 >>= 1u;
        if (d != 0u) {
          u32 nh = h + d;
          if (nh >= 256u) { active = 0u; cur_nz = 0u; break; }
          u32 diff = h ^ nh;
          u32 mb_ = diff | (diff >> 1u); mb_ |= (mb_ >> 2u); mb_ |= (mb_ >> 4u);
          h = nh;
          u32 gt_m = mb_ >> 1u, eq_m = mb_ ^ gt_m;
          d3_step_all(eq_m, gt_m, nh);
          cur_nz = (s->m8 != 0ULL);
        }
        if (d != 7u) {
          u32 cur_ci = ci++;
          if (cur_nz && st1a_cnt < R40_V52B_ST1A_CAP) {
            st1a_cnt++; u64 sm = s->m8;
            sm &= (s->k10 ^ ((u64)(lb15&1u) - 1ULL));
            sm &= (s->k9 ^ ((u64)(lb14&1u) - 1ULL));
            if (sm && st1b_cnt < R40_V52B_ST1B_CAP) {
              st1b_cnt++;
              sm &= (s->k8 ^ ((u64)(lb13&1u) - 1ULL));
              sm &= (s->k7 ^ ((u64)(lb12&1u) - 1ULL));
              if (sm && st1c_cnt < R40_V52B_ST1C_CAP) {
                st1c_cnt++;
                sm &= (s->k6 ^ ((u64)(lb11&1u) - 1ULL));
                sm &= (s->k5 ^ ((u64)(lb10&1u) - 1ULL));
                if (sm && st2_cnt < R40_V52B_ST2_CAP) {
                  st2_cnt++;
                  sm &= (s->k4 ^ ((u64)(lb9&1u) - 1ULL));
                  sm &= (s->k3 ^ ((u64)(lb8&1u) - 1ULL));
                  sm &= (s->k2 ^ ((u64)(lb7&1u) - 1ULL));
                  sm &= (s->k1 ^ ((u64)(lb6&1u) - 1ULL));
                  sm &= (s->k0 ^ ((u64)(lb5&1u) - 1ULL));
                  if (sm && g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
                    SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
                    u32 lo16 = (lb0&1u) | ((lb1&1u)<<1u) | ((lb2&1u)<<2u) | ((lb3&1u)<<3u) | ((lb4&1u)<<4u) | ((lb5&1u)<<5u) | ((lb6&1u)<<6u) | ((lb7&1u)<<7u) | ((lb8&1u)<<8u) | ((lb9&1u)<<9u) | ((lb10&1u)<<10u) | ((lb11&1u)<<11u) | ((lb12&1u)<<12u) | ((lb13&1u)<<13u) | ((lb14&1u)<<14u) | ((lb15&1u)<<15u);
                    if (check_hit_v50(sw, batch_off, is_rev, cur_ci, (p << 24u) | (h << 16u) | lo16)) return 1u;
                  }
                }
              }
            }
          }
        }
        lb0>>=1u; lb1>>=1u; lb2>>=1u; lb3>>=1u; lb4>>=1u; lb5>>=1u; lb6>>=1u; lb7>>=1u; lb8>>=1u; lb9>>=1u; lb10>>=1u; lb11>>=1u; lb12>>=1u; lb13>>=1u; lb14>>=1u; lb15>>=1u;
      }
      if (!active) break;
    }
  }
  return 0u;
}

COLD_NOINLINE u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx) {
  /* 95-bit distinct counter domain (c28=c27=c3=0, w14=(cw14<<1)|1u odd => (w14&0x1FFu)!=0x1EAu, 2^111 draws!) */
  u32 p2_c0 = (u32)sw_idx;
  u32 p2_c1 = ((u32)(sw_idx >> 32u) & 0x1FFFu) | ((u32)(mi_lo & 0x7FFFFULL) << 13u);
  u32 p2_c2 = (u32)(mi_lo >> 19u) & 0x7FFFFFFFu; (void)mi_hi;
  blk16_t b0 = r40_v10_init_b0(p2_c0 ^ g_coin0, p2_c1 ^ g_coin1, (p2_c2 ^ g_coin2) & 0x7FFFFFFFu, 0u);
  state8_t st15 = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
  u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
  for (u32 r=0u;r<15u;r++){ st15=sha256_round_val(st15,qb0,sha256_k40_at(r)); qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14; }
  sw_hoist_t swh; swh.b0=b0; swh.a15=st15.w[0]; swh.b15=st15.w[1]; swh.c15=st15.w[2]; swh.e15=st15.w[4]; swh.f15=st15.w[5]; swh.g15=st15.w[6];
  u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15, t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);
  swh.a16_base=t1_15_base+t2_15; swh.e16_base=st15.w[3]+t1_15_base;
  swh.c26=s0(b0.w[11])+b0.w[10]; swh.c27=0u; swh.c28=0u; swh.c29=s0(b0.w[14])+b0.w[13]; swh.w14=b0.w[14];
  swh.c_r16=st15.w[6]+SHA256_K40_16; swh.c_r17=st15.w[5]+SHA256_K40_17; swh.c_r18=st15.w[4]+SHA256_K40_18;
  g_rw4_dirty = 1u;
  for (u32 bi = 0u; bi < 4u; bi++) {
    u32 gbi = bi ^ (bi >> 1u);
    u32 boff = ((gbi & 1u) << 16u) | (((gbi >> 1u) & 1u) << 25u);
    if (run_sw_batch_p2(swh, boff, bi, &g_rw4_sh, &g_rw4_gs)) return 1u;
  }
  return 0u;
}

#if R40_V53_ENABLE_BENCH
COLD_NOINLINE u32 phase2_online_p2_capped(v53_u128_t b_rem_in, v53_u128_t g_mac) {
  v53_u128_t b_rem = b_rem_in; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  g_v53_p2_macros_used = 0ULL;
  g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
  g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
  g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
  g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
  g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
  g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_g1=0ULL;
  while (!v53_u128_lt(b_rem, g_mac)) {
    b_rem = v53_u128_sub(b_rem, g_mac); g_v53_p2_macros_used++;
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) if (run_subwindow_p2(mi_hi, mi_lo, sw)) { g_v53_last_b_rem = b_rem; return 1u; }
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  g_v53_last_b_rem = b_rem; return 0u;
}

#endif

static __attribute__((cold, noinline, unused)) u32 phase2_online_p2(void) {
#if R40_V53_ENABLE_BENCH
  v53_u128_t g_mac = { R40_V53_G_P2_MAC_LO, R40_V53_G_P2_MAC_HI };
  return phase2_online_p2_capped(g_v53_last_b_rem, g_mac);
#else
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
  g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
  g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
  g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
  g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
  g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_g1=0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) if (run_subwindow_p2(mi_hi, mi_lo, sw)) return 1u;
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  return 0u;
#endif
}

u32 r40_k86_v2_w1_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7) {
  g_coin0=coin0; g_coin1=coin1; g_coin2=coin2; g_coin3=coin3; g_coin4=coin4; g_coin5=coin5; g_coin6=coin6; g_coin7=coin7;
  g_r40_found=0u; g_ncores=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
#if R40_V53_ENABLE_BENCH
  v53_u128_t b_tot = { R40_V53_B_TOT_LO, R40_V53_B_TOT_HI };
  v53_u128_t db_p1 = { R40_V53_DB_P1_LO, R40_V53_DB_P1_HI };
  v53_u128_t g_mac = { R40_V53_G_P2_MAC_LO, R40_V53_G_P2_MAC_HI };
  v53_u128_t b_rem = phase1_collect_routeB_cores_askbw(b_tot, db_p1, R40_V53_G_P1_WIN);
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2_capped(b_rem, g_mac);
#else
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
#endif
}
```

## `18,432`-Core `B5_K20` `DEN=2^39/core` Panel Provenance (Conservative Payload in `experiments/verify_h6_panel_provenance.py`)
- Full uncompressed CSV (`panel_18432_r40_b5_k20_2p39.csv`, 18,433 lines, 1,572,814 B): SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b` (`bad0=0`, `18,432` unique seeds, `4,608/4,608` prefix match with `panel_4608`).
- Embedded sorted-by-`hits` `(dH, res_f, 2-bit R2_lo<=R2)` binary blob (`41,472 B`, SHA-256 `13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec`, LZMA-9e+base85 `18,760 B`): preserves **exact** `hits` and `f25` verbatim and floors every `R2` strictly downward to `QS4_R2=(18.633207, 18.7031, 18.7367, 18.7671)` (`GS_lo[i]<=GS[i]` and `GF_lo[i]<=GF[i]` pointwise on all `18,432` rows; exact-`R2` MP-EB97 gives `gs=0.390925/gf=0.390659`). Embedded once inside `experiments/verify_h6_panel_provenance.py` with closed-form perm-free `MP-EB grid97 [2^-24..1]` (`alpha=0.0005` sim `GS & GF`).
