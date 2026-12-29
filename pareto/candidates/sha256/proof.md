# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_sf_r9h_m4096` R9h_v2: Wave-25 Kissat-SAT + `f13_8cos` DAG + `ring64x64` `dc=3` + `Batcher(4096,4096,k=21,d=4)` + `Table DC-1..DC-25`)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (`D_41 = 62,927`, `N_41 = 70,987`, `mem = 20` cap `1,048,576 B`, `p_succ >= 0.39`, `adv = 0`).
- **R9h Clean-Room Architecture (Forked From `R9g_v4` `929cc607`):**
  1. **Phase-1 `M6+M2` 8-Twin + 16 S6 Cuts + Wave-25 Kissat-Optimal `s12_car` (`44/44/64 g` strict `ncw=1`):** Pair-Diff `b14_chk` with lazy `s=1` fill (`s1p`), `s12_nce12p_pair_opt`/`s12_nca8_pair_opt`, `sub3_y0/y1/dyn_opt`, `add4_opt`, `ceq16_opt`/`ceq26_dyn`, `B=31` dead-carry strip, `14` `u32` + `1` `u64` nested `ror64 $1` `ring64x64` counters (`strict dc=3` on both `if` branches; `pc0/pc1` dropped via exact 1-to-1 bijection `n_c0 + n_c1 + n_pdyn <= 1,760`), single entry `abort_w15` (`+1` window overshoot explicitly billed), `f13_8cos_prefix_dag_opt` (`988 g/leaf`, zero early-exit, zero `D7_IDX` ROM read), `D3` fixed `g_rnd[0..5]` wiring (`0 g`), `D4` `ch14_7/ch14p_7`, `D6` `u16 lo11` filter, packed `39b ab=5` `rch` stack, and `W7_CAP = 2,048` (`H5_RES = 0.839`, `MP99_b4 = 0.839508`).
  2. **Phase-2 `v10_b0 (t=4, c1=0)` + `Batcher(4096, 4096, k=21, d=4, f=0.68, tie_tag=0)`:** Power-of-2 zero-move odd-even merge (`49,153` CEs x `197 g`), `sort(4096)` (`138,495` CEs x `193 g`), `bool_r40_a0_lo21_folded` (`8 x add21 = 1,107 g/dr` exact), `E1` `K[26,28,29,30,31,38]` fold, `5`-reg streaming shift window (`508 g/dr` incl. 64-bit sentinel check), straight-line ROM-free `s0_inv`, `0%` HT drop, zero Bloom/HT.
  3. **Full AST-Audited Honesty:** Every `ch32` priced at `96 g` (`3*32`), every `maj32` at `128 g` (`4*32`), `mode=3` `c1_recomp` (`+7 g`) billed in `DC-3`, `s12_fill_b15_s1` at `16 g` in `DC-2`, `mode=3` `lin14` branch in `DC-6`, `lo7_mask!=0` 32b setup (`1,244 g`) + 32b `dck_11` (`924 g`) in `DC-9`, `2` `rch` writes/iter (`ab=5, w=39`) in `p1_rch_mem_w39_ab5`, `v10_hoist_sub4/16 = 248 g/dr` + `122 g` Gray allowance in `DC-18`, `v10_hoist_batch = 25,174 g` in `DC-24`, and `63 g` sentinel valid-bit OR tree in `DC-23`.
- **Headline Resource Summary (`M = 4096, N_DRAWS = 4096, k = 21, d = 4, f = 0.6800, lam_eff = 2785.2800`):**
  - `P1_G_WIN = 2^38 * 63227291365 = 17379785512149644738560`, `P1_WIN_OUTERS = 2^35`, `P1_OUTERS = 597164883089418678481069361070080`, `PRE = 182112489352078823648631098865060573275` (**`preprocessing_log2 = 111.156705927430`**, **`304,961.82 g/out`**, `51.49%` of `TOT`).
  - `P2_G_MAC = 2^40 * 777341445768 = 854695958374122906451968`, `P2_DRAWS = 3670891189240235215895669954838528` (`2^111.499757`), `P2_BATCHES = 896213669248104300755778797568` (`P2_DRAWS / 4096`), `ONL = 171603460935425032869082462617587417402` (**`online_log2 = 111.070954710796`**, **`46,747.08 g/dr`**).
  - Exact Integer Sums: `P0 (3255914621) + P1 (182112489352078823648631098861804654651) + top (4003) == PRE (182112489352078823648631098865060573275)`; `P2 (171081925771157557876545952930099888442) + TC (521535164267474992536509687487528960) == ONL (171603460935425032869082462617587417402)`; `PRE + ONL == TOT (353715950287503856517713561482647990677)`.
  - **`time_log2 = 112.114467337746`** (Locked: `eq14 = 7.966898`, `H4 = 1.00`, `H5 = 0.839` [`MP99_b4 = 0.839508`], `q_LCB = 32-cell mix_4k = 2^-123.86358`, `P2 = 1.023x`; **`-0.081840 b` vs `540ea7e0` (`112.196307`)**, **`-0.243819 b` vs `R9g_v4` (`112.358286`)**).

### Transparent Reserve & Counter-Regime Sensitivity Matrix (`M=4096, N=4096, k=21, f=0.68, W7=2048`)
| Regime | `time_log2` | `Delta` vs `540ea7e0` (`112.1963`) | `Delta` vs `R9g_v4` (`112.3583`) |
|---|---:|---:|---:|
| Conservative `(H4=0.50 / H5=0.839 / P2=1.35)` | `112.854256` | `+0.6579` | `+0.4960` |
| Cal `(H4=0.90 / H5=0.839 / P2=1.05)` | `112.212092` | `+0.0158` | `-0.1462` |
| `ringDC3` + `P2=1.05x` `(1.00 / 0.839 / 1.05)` | `112.132823` | `-0.0635` | `-0.2255` |
| **LOCKED CLAIM `ringDC3` `(1.00 / 0.839 / 1.023)`** | **`112.114467337746`** | **`-0.0818`** | **`-0.2438`** |
| `ringDC3` + `P2=1.00x` (`SM64` `4k+2d` passes `>0.39`) | `112.098645` | `-0.0977` | `-0.2596` |
| `ringNoDC` (`1.00 / 0.839 / 1.00`, no `dc=3` on `if`) | `112.076865` | `-0.1194` | `-0.2814` |
| `LFSR-7` fallback (`ZERO fixed_rotate=0`, `P2=1.023x`) | `112.141553` | `-0.0548` | `-0.2167` |
| `LFSR-7` fallback (`ZERO fixed_rotate=0`, `P2=1.00x`) | `112.126026` | `-0.0703` | `-0.2323` |
| `d=5` window (`h7` `d=5` miss `7.55e-15`) | `112.115784` | `-0.0805` | `-0.2425` |

## 2. Sign-Flipped Route B `s=26`, `M6+M2` 8-Twin Fork & `Batcher(4096, 4096, k=21, d=4)`
- `M6 = 0x09fe0000`, `M2 = 0xf9fe0000` (`W16_M2 = W16_M6 ^ 0x40200000`, `64/64/96/96`, sorted `FNV-1a-64`: `TW0=24baaef3a1044fe5`, `TW1=09551ecf28044fe5`, `TW2=67e1dc829a957cc5`, `TW3=54ba532b74d57cc5`; `0` collisions across all `640` words). `B=0..15` shared identically; `B=16` pair-shared (`is_m2 = s ^ b12 ^ 1`, `c15p_z=1`). `is_m2` rides in bit 2 of `g_c_br[ci]`.
- `15`-counter `ring64x64` Phase-1 partition (`2^35`-outer window, `stride=4,096`, `hi_cap = units * 2^23` exact): `13` `w15` buckets (`lp0f=156, lp0d=204, ls0f=148, lp1f=132, lp1d=66, ls1f=132, ls1d=132, mpf=132, mpd=66, msd=263, hpf=17, hsf=66, hsd=247`, sum `n_all = 1761`, `n_pair = 773`, `n_sng = 988`), `pdyn = 650` (`r41_tick64_t` since `650*2^23 > UINT32_MAX`), and `s1p = 470` (`r41_tick32_t` since `470*2^23 = 3,942,645,760 < UINT32_MAX`). `pc0/pc1` dropped via exact 1-to-1 bijection: every `s12_car_p1_c0/c1/dyn` invokes `NEXT`, which ticks a `w15` bucket at `B=1..31`, so `n_c0 + n_c1 + n_pdyn <= n_all - 1 = 1,760`.
- `P1_MULT_M6=3.11540x`, `P1_MULT_M6M2=6.23729x` (`AVG_MULT_PER_EQ14=3.11864x`).
- `v10_b0 (t=4, c1=0, w14=0x80000000, bl<<20, batch_idx<2^20)` + Gray-code `q` basis XOR + `bool_r40_a0_lo21_folded` (`1,107 g/dr`) + `Batcher(4096,4096,k=21,d=4,tie_tag=0)` (`g_c_sorted[4096]` `u64`, `g_d_buf[4096]` `u64`, `g_mrg_buf[8192]` `u64`, power-of-2 zero-move odd-even merge `49,153` CEs, `0%` HT drop, zero Bloom/HT).

## 3. Verification Tiers, Calibration & Tail Union (`H1..H12`)
- **32-Cell `M6+M2` Mixture Panjer (`M = 4096, f = 0.6800, lam = 2785.280, P2 = 1.023x, 0% HT drop, ded = 2.0e-3, cv_mix = 0.584597, P(tail) = 0.0592`):**
  - Unbiased `F_NZ_mix(cap=2048)` (`1.0/m` un-size-biasing from `W7_M6` + independent `W7_M2_ind`, `123` atoms, `EB_mix = 13.6038`, `FN_mix = 173.7513`).
  - `32w = 0.401234` (`fix = 0.403008`) | `192w = 0.400608` | `192k = 0.399855` | `400w = 0.400363` | **`4k+2d = 0.396926`** | `pool = 0.398290` | **`CC20_32w (M6_CC20+M2_CC20) = 0.390288`** (all `> 0.39`).
- **Pure-Pairwise Cantelli + Markov Tail Union (`H7`, `1.432e-03 << 2.000e-3`):**
  - `rch_iter_next` Markov (`2^32` per `2^35`-outer window): `7.520e-04`
  - `FP_MACRO = 8,595,838` Cantelli (`E=Var=8,388,608`, `+71.55 sigma`): `1.953e-04`
  - `MATCH_MACRO = 7,011` Cantelli (`E=Var=4,096`, `+45.55 sigma`): `4.818e-04`
  - `W12/C1/C2/INS/F5`: `3.25e-06` | `Batcher(4096,4096,k=21,d=4)` `d=4` miss: `9.661e-12` (`mu=0.003905`; `d=5`: `7.550e-15`).
- **Calibration Provenance:** `M6+M2` `S12+F13` census (`16,777,216` outers + `R9h` `1,000,000`-outer bucket census, Sec. 8.1); `H5` OS-seeded RFC 8439 ChaCha20-CTR re-scored at `W7_CAP=2048` (`W9_64` `pt=0.997267, b4=0.991296`; `W8_64` `pt=0.995702, b4=0.989173`; `W7_M6_2048` `pt=0.883858, b4=0.851788`; `W7_M2_ind_2048` `pt=0.891743, b4=0.860500` -> `H5_mix_b4 = 0.839508`, Sec. 8.2); `HO_M6` `393,216` SM64 + `65,536` CC20 cores (job `7533`, Sec. 8.3) + `HO_M2` `393,216` SM64 + `65,536` CC20 cores (Sec. 8.4; **`917,504` total fresh OS-seeded `ho4096` cores = `14x ho4096`**). Combined 32-cell SM64 `mix_pt=2^-123.82671`, `mix_32w=2^-123.85257`, `mix_4k=2^-123.86358`.

## 4. Freestanding C99 Memory, Stack & Static-Hygiene Audit (`PEAK_RAM = 725,488 B <= 1,048,576 B`)
- **Source:** `r41_4br_sf_r9h_m4096.c` (`129,791` B, `1986` lines, SHA-256 `6b3d833a4d345b4b0010cbdaafe8c34c3c8388527aae57a138cf34c54b037bc9`), embedded verbatim in Section 7.
- **`-Os` (`clang`):** `711,680` + `COMMON 256` (`g_r41_out_m0`, `g_r41_out_m1`) + `42` frames (`12,528`: `_r41_4br_sf_r9h_m4096_attack` `1,040 B` + `_s12_b31_dead_strip` `816 B` + `_phase1_close_w13_cand` `560 B` + `_phase1_close_f13_coset` `384 B` + `_s12_m2_b25` `384 B` + `_s12_m6_b25` `368 B` + `_s12_m2_b19` `336 B` + `_s12_m2_b23` `336 B` + 34 smaller) + `1,024` = **`725,488 B`** (`const+lit = 292 B < 1 KiB`).
- **`-O2` (`clang`):** `717,252` + `COMMON 256` + `39` frames (`12,256`: `_r41_4br_sf_r9h_m4096_attack` `1,024 B` + `_s12_b31_dead_strip` `576 B` + `_phase1_close_w13_cand` `560 B` + `_phase1_close_f13_coset` `384 B` + `_s12_m2_b25` `384 B` + `_s12_m6_b25` `384 B` + `_s12_m2_b29` `352 B` + `_s12_m6_b29` `352 B` + 31 smaller) + `1,024` = **`730,788 B`** (`const+lit = 260 B < 1 KiB`).
- **Floating-Point & ROM/Shift Audit:** `0` source-level FP ops (`float`/`double`), `0` source FP ops (`0` `xmm` under `-Os`; `-O2` emits integer-SIMD `xmm` auto-vectorization only) on GNU `gcc 15.2.0` x86-64 (Apple `clang` arm64 emitted `5` [`-Os`] / `8` [`-O2`] non-arithmetic GPR<->FPR `fmov`/`fneg` register moves). `0` runtime indexed `static const` ROM reads (`SHA256_IV`/`SHA256_K` use literal or unrolled `r in 0..14` indices only; `s0_inv` unrolled ROM-free; `F13_LEAF` unrolled with zero `D7_IDX` table; `F13_T` passed as compile-time literal args). `0` runtime variable shifts.
- **Second Independent Toolchain (GNU `gcc 15.2.0`):** `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, `-std=c99 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096`: `0` warnings, `0` source FP ops (`0` `xmm` under `-Os`; `-O2` emits integer-SIMD `xmm` auto-vectorization only), `nm -u = independent_uniform_random256` ONLY, `COMMON = empty` on `-Os` (`.text=112,191, .data=0, .bss=567,680, .rodata=224, .eh_frame=26,536, size_dec=706,663 B`), `-O2` (`text=181,983, data=0, bss=567,680, size_dec=749,663 B`), and `LFSR-7 -Os` (`text=139,066, data=0, bss=567,680, size_dec=706,746 B`).
- **`ASan+UBSan -Werror` KATs & `50,000`-Outer Fork Parity:**
```text
PASS ring64x64 period=4096 exact & abort latch at hi==3
PASS s0_inv unroll: 100,037/100,037 bit-exact
PASS f13_8cos_prefix_dag_opt: 200,000/200,000 exact bit-mask parity
PASS s12 Wave-25 primitives (nce12p, nca8, sub3_y0/y1/dyn, add4_opt) exhaustive
PASS rch packed 39b ab=5: 10,000 instances (4528 solutions) exact parity, max sp<=31
PASS Batcher(4096,4096) CEs: sort=138495 merge=49153
PASS v10_b0 (1,600 draws + 4,096 Gray-code phase2_run_batch vs 41R FIPS) & Batcher 100/100 batches
CENSUS NOUT=200000:
  lp0f=152.13 lp0d=199.25 ls0f=144.31 lp1f=128.22 lp1d=64.06 ls1f=127.95 ls1d=127.97
  mpf=128.30 mpd=64.21 msd=256.08 hpf=16.02 hsf=64.18 hsd=240.06 | w15_tot=1712.73
  pdyn=631.75 s1p=457.69 | eq14=8.0673 mid18=0.5144 lo11_pass=0.0603 hi32=0.003100 w13=0
ALL KAT CHECKS PASSED!
                 U independent_uniform_random256
   text	   data	    bss	    dec	    hex	filename
PASS s12_car_p1_dyn ncw14p MAJ: 8/8 (bad=0)
EXACT_50K_PARITY_ZERO_DIFF vs R9g_v4 (TOT eq=411697 m18=26808 h32=204 rch=0 nc=0)
PASS verify_match a0/hi11/br/is_m2=0 cm=1 cf5=0
PASS verify_match a0/hi11/br/is_m2=1 cm=1 cf5=0
```

## 5. Gate Basis Summary
Basis (`collision-gates-v3`): 2-input `AND/OR/XOR = 1` g; `NOT`/constants/fixed-wiring = `0` g; `mux1 = 3` g; `add[32] = 154` g, `add[64] = 314` g, `unsigned_compare[32] = 125` g, `unsigned_compare[64] = 253` g; `ch32 = 96` g, `maj32 = 128` g, `bool_add32_const(tz) = 61 - 2*tz` g. Fixed-rotate `ror64 $1 = 0` g (exact `LFSR-7` zero-`fixed_rotate` fallback disclosed in Sec. 1 and compiled via `-DR9H_USE_LFSR7=1`).

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`, `74` Rows)
`absolute_gate_work_bound = 353715950287503856517713561482647990677`, **`time_log2 = 112.114467337746`** (`preprocessing_log2 = 111.156705927430`, `online_log2 = 111.070954710796`).
### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
| Category ID | Exact Count | Basis | Unit Cap | Citation Anchor |
|---|---|---|---|---|
| `rand_uniform256_draws` | `597164883944114636855192267522048` | `worst_case` | `0` g | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w64_ab12` | `4096` | `exact` | `794622` g | `[LEDGER-CITE:p0_mem_w64_ab12]` |
| `p0_int32_ctrl` | `4096` | `exact` | `154` g | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `4097` | `exact` | `125` g | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_int32_add` | `46578860880974656921523410163466240` | `worst_case` | `154` g | `[LEDGER-CITE:p1_outer_int32_add]` |
| `p1_outer_int32_bit` | `108086843839184780805073554353684480` | `worst_case` | `32` g | `[LEDGER-CITE:p1_outer_int32_bit]` |
| `p1_outer_int32_ucmp` | `34759571024299289477120` | `worst_case` | `125` g | `[LEDGER-CITE:p1_outer_int32_ucmp]` |
| `p1_outer_int64_add` | `1194329766178837356962138722140160` | `worst_case` | `314` g | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_ucmp` | `1194329766178837356962138722140160` | `worst_case` | `253` g | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_rch_init_w39_ab5` | `1148456226642848524324044800` | `program_enforced_limit` | `3806` g | `[LEDGER-CITE:p1_rch_init_w39_ab5]` |
| `p1_rch_mem_r39_ab5` | `74645610386177334810133670133760` | `program_enforced_limit` | `3627` g | `[LEDGER-CITE:p1_rch_mem_r39_ab5]` |
| `p1_rch_mem_w39_ab5` | `149291220772354669620267340267520` | `program_enforced_limit` | `3806` g | `[LEDGER-CITE:p1_rch_mem_w39_ab5]` |
| `p1_rch_inc_add64` | `74645610386177335373083623555072` | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_rch_inc_add64]` |
| `p1_rch_cap_ucmp64` | `74647897844027302460725533868032` | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_rch_cap_ucmp64]` |
| `p1_rch_step_add32` | `1045038545406482687341871381872640` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_step_add32]` |
| `p1_rch_step_bit32` | `4628027843942994758228287548293120` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_step_bit32]` |
| `p1_rch_ctrl_scmp32` | `74646758842403977658657994178560` | `program_enforced_limit` | `127` g | `[LEDGER-CITE:p1_rch_ctrl_scmp32]` |
| `p1_rch_ctrl_ucmp32` | `223936831158532004430401010401280` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_ctrl_ucmp32]` |
| `p1_rch_sols_add32` | `895776036039794088934712142725120` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_sols_add32]` |
| `p1_rch_sols_bit32` | `1492958145972612410143646364467200` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_sols_bit32]` |
| `p1_rch_sols_eq32` | `149291220772354669620267340267520` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_rch_sols_eq32]` |
| `p1_rch_sols_ucmp32` | `74647034138206490109030652968960` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_sols_ucmp32]` |
| `p1_w9w8w7_int32_add` | `40242722683331775967619186688` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_w9w8w7_int32_add]` |
| `p1_w9w8w7_int32_bit` | `110667487379162383910952763392` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_w9w8w7_int32_bit]` |
| `p1_w9w8w7_int32_eq` | `30182042012498831975714390016` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_w9w8w7_int32_eq]` |
| `p1_w9w8w7_int32_ucmp` | `10060680670832943991904796672` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_w9w8w7_int32_ucmp]` |
| `p1_ins_mem_w32_ab12` | `106496` | `program_enforced_limit` | `401406` g | `[LEDGER-CITE:p1_ins_mem_w32_ab12]` |
| `p1_ins_mem_w64_ab12` | `4096` | `program_enforced_limit` | `794622` g | `[LEDGER-CITE:p1_ins_mem_w64_ab12]` |
| `p1_ins_mem_w16_ab12` | `4096` | `program_enforced_limit` | `204798` g | `[LEDGER-CITE:p1_ins_mem_w16_ab12]` |
| `p1_ins_alu_add32` | `65536` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_alu_add32]` |
| `p1_ins_alu_bit32` | `118784` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_alu_bit32]` |
| `p1_ins_guard_ucmp` | `16384` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_guard_ucmp]` |
| `p1_f13_int64_inc` | `359045385944304343447509223342080` | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_f13_int64_cap` | `718090771888608686895018446684160` | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p2_mac_loop_int64` | `1709391916751544347787265` | `worst_case` | `314` g | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_mac_setup_mem` | `13675135333985966503231488` | `worst_case` | `1566` g | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_alu` | `1709391916748245812903936000` | `worst_case` | `154` g | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_fp_a0_r16_ab12` | `7346827997438703895950271709184` | `program_enforced_limit` | `196560` g | `[LEDGER-CITE:p2_fp_a0_r16_ab12]` |
| `p2_match_core_r32_ab12` | `149806834104024392428368691200` | `program_enforced_limit` | `393120` g | `[LEDGER-CITE:p2_match_core_r32_ab12]` |
| `p2_match_b0_w32_ab4` | `7346827997438703895950271709184` | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_b0_w32_ab4]` |
| `p2_match_blk_r32_ab4` | `117550560772011324987988657569792` | `program_enforced_limit` | `1440` g | `[LEDGER-CITE:p2_match_blk_r32_ab4]` |
| `p2_match_cv_rw32_ab3` | `117550560772011324987988657569792` | `program_enforced_limit` | `782` g | `[LEDGER-CITE:p2_match_cv_rw32_ab3]` |
| `p2_match_f5_m1_w32_ab4` | `875208661375101856206815232` | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_f5_m1_w32_ab4]` |
| `p2_match_f5_out_w8_ab7` | `3500834645500407424827260928` | `program_enforced_limit` | `3326` g | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_alu_add32` | `164581108440479480989297410048` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_match_alu_add32]` |
| `p2_match_alu_bit32` | `282265904340929212224481787904` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_match_alu_bit32]` |
| `p2_match_alu_eq32` | `7358826219302359833311044435968` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_match_alu_eq32]` |
| `top_level_frame_add64` | `2` | `exact` | `314` g | `[LEDGER-CITE:top_level_frame_add64]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gates | Decomposition / Citation Anchor |
|---|---|---|
| `p1_s12_hdr_bool` | `3661815063104315336445917322081730560` g | `Table DC-1` / `[LEDGER-CITE:p1_s12_hdr_bool]` |
| `p1_s12_b15_bool` | `41136897301381062581093619470350417920` g | `Table DC-2` / `[LEDGER-CITE:p1_s12_b15_bool]` |
| `p1_s12_b14_chk_bool` | `37126337946552683154484366988206407680` g | `Table DC-3` / `[LEDGER-CITE:p1_s12_b14_chk_bool]` |
| `p1_s12_car_bool` | `54007592026607372877538156008072806400` g | `Table DC-4` / `[LEDGER-CITE:p1_s12_car_bool]` |
| `p1_s12_cnt_ring_bool` | `7136255210725944730297919868439101440` g | `Table DC-5` / `[LEDGER-CITE:p1_s12_cnt_ring_bool]` |
| `p1_s12_ctrl_bool` | `10197187543634913353742740409632686080` g | `Table DC-6` / `[LEDGER-CITE:p1_s12_ctrl_bool]` |
| `p1_eq14_lo7_bool` | `7035199487676441451185478142766612480` g | `Table DC-7` / `[LEDGER-CITE:p1_eq14_lo7_bool]` |
| `p1_f13_8cos_bool` | `5014990688184938061884020494266531840` g | `Table DC-8` / `[LEDGER-CITE:p1_f13_8cos_bool]` |
| `p1_f13_mid18_bool` | `1647606277787045678315422553106022400` g | `Table DC-9` / `[LEDGER-CITE:p1_f13_mid18_bool]` |
| `p1_f13_hi32_bool` | `5804442635248655004916110317322240` g | `Table DC-10` / `[LEDGER-CITE:p1_f13_hi32_bool]` |
| `p1_ctrl_we_eq14` | `1182685050958593692731757869599293440` g | `Table DC-11` / `[LEDGER-CITE:p1_ctrl_we_eq14]` |
| `p1_ctrl_we_outer` | `650312557684376940865884534205317120` g | `Table DC-12` / `[LEDGER-CITE:p1_ctrl_we_outer]` |
| `p1_ctrl_we_rch` | `190724049783825327848536527668772864` g | `Table DC-13` / `[LEDGER-CITE:p1_ctrl_we_rch]` |
| `p1_rch_mux32_bool` | `83304501190973905648109175869276160` g | `Table DC-14` / `[LEDGER-CITE:p1_rch_mux32_bool]` |
| `p1_ctrl_we_w987` | `2042318176179087630356673724416` g | `Table DC-15` / `[LEDGER-CITE:p1_ctrl_we_w987]` |
| `p1_ctrl_we_ins` | `16056320` g | `Table DC-16` / `[LEDGER-CITE:p1_ctrl_we_ins]` |
| `p1_sort_cores_batcher_bool` | `27283515` g | `Table DC-17` / `[LEDGER-CITE:p1_sort_cores_batcher_bool]` |
| `p2_v10_draw_bool` | `130030307705267611817456421140290338816` g | `Table DC-18` / `[LEDGER-CITE:p2_v10_draw_bool]` |
| `p2_r40_a0_lo21_bool` | `4063676546488940383996506640006250496` g | `Table DC-19` / `[LEDGER-CITE:p2_r40_a0_lo21_bool]` |
| `p2_batcher_sort_bool` | `23955374639645627590702115821851770880` g | `Table DC-20` / `[LEDGER-CITE:p2_batcher_sort_bool]` |
| `p2_batcher_mrg_bool` | `8678163325456757926924612661661401088` g | `Table DC-21` / `[LEDGER-CITE:p2_batcher_mrg_bool]` |
| `p2_bi_oe_bool` | `679114870009443514940698941645127680` g | `Table DC-22` / `[LEDGER-CITE:p2_bi_oe_bool]` |
| `p2_adj_win4_bool` | `1864812724134039489675000337057972224` g | `Table DC-23` / `[LEDGER-CITE:p2_adj_win4_bool]` |
| `p2_ctrl_we_batch` | `34277624073597657365975175096434688` g | `Table DC-24` / `[LEDGER-CITE:p2_ctrl_we_batch]` |
| `top_level_call_ctrl_bool` | `3375` g | `Table DC-25` / `[LEDGER-CITE:top_level_call_ctrl_bool]` |
### 6.3 Target Compressions (`N_41 = 70,987` g)
| Item | Exact Count | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `7346910902946666185872197550080` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 Disjointness & Top-Level Derivation
- Zero overlapping rows: `p1_s12_cnt_ring_bool` exclusively owns all `15` nested `ror64 $1` counters (`14` `u32` + `1` `u64`, strict `dc=3`, `+874 g/win` overshoot); `DC-1..DC-4, DC-6` match C expressions line-for-line (`ncw=1`, `mode=3 c1_recomp`, `s1p=16+25`, `pdyn` `+20 g/win` overshoot); `sha256_compress41` internal gates live exclusively in `target_compressions` (`N_41 = 70,987` g); `phase1_sort_cores_r9h` performs zero repack; `rch_iter_next` uses packed `39b` `ab=5` (`1` read + `2` writes/iter); `g_rnd[0..5]` are fixed-address scalar reads (`0` g per `ADDRESSED_MEMORY.md`).

## 7. Verbatim Freestanding C99 Source (`r41_4br_sf_r9h_m4096.c`, SHA-256 `6b3d833a4d345b4b0010cbdaafe8c34c3c8388527aae57a138cf34c54b037bc9`)
```c
/* r41_4br_sf_r9h_m4096.c -- Freestanding C99 SHA-256 r=41 Ordinary Collision
 * R9h_v2 (S6_ringDC3): Clean-room derivation from R9g_v4 (zero code copied from 540ea7e0).
 *   - Sign-flipped Route B s=26 + 4x-d11 TW0..TW3 (64/64/96/96)
 *   - M6 (0x09fe0000) + M2 (0xf9fe0000) 8-twin B=0..15 shared, B=16 pair-shared fork
 *   - Straight-line SSA s12_pre_b15/s12_car_p1 (0-wb, zero write-back):
 *       * r41_ring64x64_tick (period 4,096 exact via ror64 $1; LFSR-7 fallback compile flag)
 *       * 13 fix/dyn w15 buckets (zero extra ticks!) + pdyn (pc0/pc1 dropped by 1-to-1 bijection)
 *       * Pair-Diff b14_chk + lazy s=1 out[1]/recompute gated by s1p counter
 *       * sub3_noch14 (y0 5g, y1 5g, gen 8g; be11<=2 closed) + add4_opt (7g) + ceq16_opt (16g)
 *       * nca8/nca8p & nce12/nce12p disjoint-XOR; B=31 dead-carry strip; single entry abort_w15
 *       * D1 abort_f13 (drop c_f13_lo7==c_eq14); D2 abort_w15 in outer; D3 fixed g_rnd[0..5]
 *       * D4 ch14_7/ch14p_7; D5 f13_8cos_prefix_dag_opt (988 g/leaf); D6 f13_pre u16 lo11 w/ g1
 *       * Outer K+RW prefold, add32_const, shared S0(a16/al15/ar15), 7b KA6_K7/OUT_K7
 *       * rch packed 39b ab=5 stack (b==31 direct return, zero sp=32)
 *   - W7=2048 (H5_RES=0.839, 917,504-core M6+M2 ho4096 Q4K=2^-123.86358)
 *   - M=4096 (ab=12), B=4096 (bl=256, q=16, t=4, batch_idx<2^20), k=21, d=4
 *   - Batcher(4096, 4096, k=21, d=4, tie_tag=0): 138,495 sort + 49,153 merge CEs (zero moves)
 *   - Unrolled ROM-free s0_inv, Gray-code q basis (zero runtime indexed ROM reads/var shifts)
 * Concept credit only (zero code copied) for 540ea7e0: ring64x64/fixed_rotate=0,
 *   1-to-1 counter drop + redundant overflow-guard drop (+1 overshoot billed), f13_pre u16.
 * Basis: freestanding C99, external symbol independent_uniform_random256 only.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

#ifndef R9H_USE_LFSR7
#define R9H_USE_LFSR7 0
#endif

/* ===================== Parameters & Window Bounds ======================== */
#define R41_M_MAX               4096u
#define R41_N_DRAWS             4096u
#define R41_MRG_SIZE            8192u
#define R41_K_BITS              21u
#define R41_K_MASK              ((1u << R41_K_BITS) - 1u)
#define R41_ADJ_D               4u
#define K40_PLUS_IV0            0x0cc9cf08u

/* Window / Attack Loop Bounds (synced with gate-ledger.json) */
#ifndef R41_P1_G_WIN_HI
#define R41_P1_G_WIN_HI         (1ULL << 38u)
#endif
#ifndef R41_P1_G_WIN_LO
#define R41_P1_G_WIN_LO         63227291365ULL
#endif
#define R41_P1_WIN_OUTERS       (1ULL << 35u)
#ifndef R41_P2_G_MAC_HI
#define R41_P2_G_MAC_HI         (1ULL << 40u)
#endif
#ifndef R41_P2_G_MAC_LO
#define R41_P2_G_MAC_LO         777341445768ULL
#endif

/* Program-enforced Phase-1 caps (per 2^35-outer window; ring64x64 period = 4,096 = 2^12, HI step = 2^23) */
#if R9H_USE_LFSR7
#define R9H_TICK_STRIDE         (127ULL * 64ULL)
#else
#define R9H_TICK_STRIDE         4096ULL
#endif
#define R9H_HI_CAP(units)       (((uint64_t)(units) * R41_P1_WIN_OUTERS) / R9H_TICK_STRIDE)

#define P1_CAP_W15_LP0F_HI      R9H_HI_CAP(156u)   /* B=5,7,8,9,11,15 (mean ~152) */
#define P1_CAP_W15_LP0D_HI      R9H_HI_CAP(204u)   /* B=0..3,6,10,12,13,16 (mean ~199) */
#define P1_CAP_W15_LS0F_HI      R9H_HI_CAP(148u)   /* B=4,14 (mean ~144) */
#define P1_CAP_W15_LP1F_HI      R9H_HI_CAP(132u)   /* B=18 M6+M2 (mean ~128) */
#define P1_CAP_W15_LP1D_HI      R9H_HI_CAP(66u)    /* B=20 M6+M2 (mean ~64) */
#define P1_CAP_W15_LS1F_HI      R9H_HI_CAP(132u)   /* B=19 M6+M2 (mean ~128) */
#define P1_CAP_W15_LS1D_HI      R9H_HI_CAP(132u)   /* B=17 M6+M2 (mean ~128) */
#define P1_CAP_W15_MPF_HI       R9H_HI_CAP(132u)   /* B=22 M6+M2 (mean ~128) */
#define P1_CAP_W15_MPD_HI       R9H_HI_CAP(66u)    /* B=24 M6+M2 (mean ~64) */
#define P1_CAP_W15_MSD_HI       R9H_HI_CAP(263u)   /* B=21,23 M6+M2 (mean ~256) */
#define P1_CAP_W15_HPF_HI       R9H_HI_CAP(17u)    /* B=30 M6+M2 (mean ~16) */
#define P1_CAP_W15_HSF_HI       R9H_HI_CAP(66u)    /* B=26 M6+M2 (mean ~64) */
#define P1_CAP_W15_HSD_HI       R9H_HI_CAP(247u)   /* B=25,27,28,29,31 M6+M2 (mean ~240) */
#define P1_CAP_PASS_DYN_HI      R9H_HI_CAP(650u)   /* B14_MODE in {2,3} passes M6+M2 (mean ~631) */
#define P1_CAP_S1_PASS_HI       R9H_HI_CAP(470u)   /* surviving s=1 pair slots (mean ~457) */
/* Sum of 13 w15 caps = 1,761 (vs 1M-outer mean 1,711.79; >350 sigma safe at 2^35 outers). */
#define P1_BDET_EQ14            65536u
#define P1_CAP_EQ14             292057776128ULL    /* 8.5 * 2^35 M6+M2 eq14/win */
#define P1_CAP_F13_MID18        18210661335ULL     /* 0.530 * 2^35 lo7-pass cosets (D6 lo11 entry) */
#define P1_CAP_F13_LO11_PASS    2276332667ULL      /* 0.06625 * 2^35 lo11-pass cosets (32b mid18 entry) */
#define P1_CAP_F13_HI32         171798691ULL       /* 0.005 * 2^35 mid18-pass w13 cands */
#define P1_CAP_W13              65536u
#define P1_CAP_W12              512u
#define P1_CAP_C1               32u
#define P1_CAP_C2_GLOBAL        (1ULL << 49u)
#define P1_CAP_RCH_NODES_WIN    (1ULL << 32u)
#define P1_CAP_W9_SOLS          64u
#define P1_CAP_W8_SOLS          64u
#define P1_CAP_W7_SOLS          2048u
#define P1_CAP_INS_ATTEMPTS     4096u

/* Program-enforced Phase-2 caps (per 4096-draw batch / 2^32-draw macro) */
#define P2_CAP_FP_MACRO         8595838u           /* 8,388,608 + 71.5 sigma (pure Cantelli 1.953e-4) */
#define P2_CAP_MATCH_MACRO      7011u              /* M=4096: mean 4096, Cantelli 4.82e-4 */
#define P2_CAP_F5_MACRO         16u                /* exact F5 cap/macro */

/* Differential & Outer Family Constants (Sign-Flipped Route B s=26) */
#define DW17_CONST              0x80000000u
#define DW16_CONST              0xeeffe000u
#define DW15_M6                 0x09fe0000u
#define DW15_M2                 0xf9fe0000u
#define DW15_M2_XOR_MASK        0xf0000000u
#define DW14_B0                 0x7eabbe80u
#define DW13_CONST              0x20c810a2u
#define DW12_REF                0xffdfd000u
#define DW12_TWIN_E05           0xffe05000u
#define DW12_TWIN_E03           0xffe03000u
#define DW12_TWIN_DFB           0xffdfb000u
#define DW11_TW0                0x0c03b9a8u
#define DW11_XOR_B0             0x00007000u
#define DW11_XOR_B1             0xe00000c0u
#define F13_G1                  0x00000080u
#define F13_G2                  0x00440000u

/* b7 148-bit outer family + prefolded K[16,17] + RW constants */
#define B7_RCA                  0x0b4d133cu
#define B7_RCE                  0x8aa5001au
#define B7_RW17                 0x9f925b84u
#define B7_RW16                 0xfd0c39adu
#define B7_A18_CONST            (B7_RCA + B7_RW17)
#define B7_E18_CONST            (B7_RCE + B7_RW17)
#define B7_K17_W17              (0xefbe4786u + B7_RW17)
#define B7_K17_W17P             (0xefbe4786u + (B7_RW17 ^ DW17_CONST))
#define B7_K16_W16              (0xe49b69c1u + B7_RW16)
#define B7_K16_W16P             (0xe49b69c1u + (B7_RW16 + DW16_CONST))
#define B7_CXA                  0xa2140240u
#define B7_MA19                 0x22140240u
#define B7_A1_19                0x02000040u
#define B7_A2_19                0x20140200u
#define B7_ME20                 0x00082200u
#define B7_E1_20                0x00000200u
#define B7_E2_20                0x00082000u
#define B7_ME19                 0x20040200u
#define B7_DE18                 0x7ffffe00u
#define B7_C0M                  0x58a91495u
#define B7_C0V                  0x50081084u
#define B7_C2M                  0x50a11494u
#define B7_C2V                  0x40001084u
#define B7_C4V                  0x40000200u

/* v10_b0 t=4 (w15[31:28]) compile-time masks */
#define M4_W17                  0x003c7e00u
#define M4_W19                  0xbfc00f00u
#define M4_W21                  0x07cffffbu
#define M4_W23                  0xff0f7000u
#define M4_S1W24                0x7f801e00u
#define M4_S1W27                0xffdffdffu
#define M4_S0W15                0x1fe03c00u
#define M4_S0W24                0x3f0ffffeu
#define M4_QHI                  0xf0000000u
#define M4_W24                  (M4_W17 << 1u)

static const uint32_t SHA256_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};
static const uint32_t SHA256_K[41] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u,
    0xa2bfe8a1u
};

/* ===================== Static RAM (ab=12 core bank, zero Bloom/HT) ======= */
static uint16_t g_c_a0_hi11[R41_M_MAX]; /* (a0 - K40_PLUS_IV0) >> 21 (ab=12, w=16) */
static uint32_t g_c_a0[R41_M_MAX];
static uint32_t g_c_a1[R41_M_MAX];
static uint32_t g_c_br[R41_M_MAX];
static uint32_t g_c_dw11[R41_M_MAX];
static uint32_t g_c_dw12[R41_M_MAX];
static uint32_t g_c_s7_a7[R41_M_MAX], g_c_s7_a6[R41_M_MAX], g_c_s7_a5[R41_M_MAX], g_c_s7_a4[R41_M_MAX];
static uint32_t g_c_s7_e7[R41_M_MAX], g_c_s7_e6[R41_M_MAX], g_c_s7_e5[R41_M_MAX], g_c_s7_e4[R41_M_MAX];
static uint32_t g_c_w7[R41_M_MAX], g_c_w8[R41_M_MAX], g_c_w9[R41_M_MAX], g_c_w10[R41_M_MAX];
static uint32_t g_c_w11[R41_M_MAX], g_c_w12[R41_M_MAX], g_c_w13[R41_M_MAX], g_c_w14[R41_M_MAX], g_c_w15[R41_M_MAX];
static uint32_t g_c_dw7[R41_M_MAX], g_c_dw8[R41_M_MAX], g_c_dw9[R41_M_MAX], g_c_dw10[R41_M_MAX];
/* 26 * 4096 * 4 + 4096 * 2 = 434,176 B (g_c_br bit 2 = is_m2) */

static uint64_t g_c_sorted[R41_M_MAX];   /* 32,768 B: (k21 << 13) | ci12 (tag=0, 33 live bits) */
static uint64_t g_d_buf[R41_N_DRAWS];    /* 32,768 B: (k21 << 12) | bi12 (33 live bits) */
static uint64_t g_mrg_buf[R41_MRG_SIZE]; /* 65,536 B: (k21 << 13) | (is_draw << 12) | idx12 (34 live bits) */

static uint32_t g_ncores;
static uint32_t g_p1_ins_attempts;
static uint32_t g_rnd[8];
static uint32_t g_b0_w[16];
static uint32_t g_m1_w[16], g_m1p_w[16];
static uint32_t g_cv1[8], g_cv2[8], g_dig0[8], g_dig1[8];
static uint32_t g_pad_w[16];
uint8_t g_r41_out_m0[128];
uint8_t g_r41_out_m1[128];

/* Packed 39-bit ab=5 rch stack: sp in 0..31 (32 entries exact, zero sp=32).
 * Layout: bits[31:0]=w, [33:32]=nwb(0..2), [34]=bw_c, [35]=cy_e, [36]=bw_ka, [38:37]=c_eq+2(0..3). */
typedef struct {
    uint32_t E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt;
    int32_t  sp;
    uint64_t stk[32];
} rch_iter_t;

static rch_iter_t g_rch12, g_rch11, g_rch10;

/* Nested ring64x64 (period 4,096) or LFSR-7 3-tier fallback counter state.
 * 14 buckets use uint32_t hi (max 470*2^23 = 3.94e9 < 2^32); pdyn uses uint64_t hi (650*2^23 = 5.45e9 > 2^32). */
typedef struct {
    uint64_t x, y;
    uint32_t hi, lfsr, mid6;
} r41_tick32_t;
typedef struct {
    uint64_t x, y, hi;
    uint32_t lfsr, mid6;
} r41_tick64_t;

typedef struct {
    uint32_t C15, C15p, T1_11, T1_11p, C14, C14p, K10, K10p;
    uint32_t DCONST0, DCONST1, DCONST2, DCONST3;
    uint32_t E14, E14p, E13, E13p, A12, A12p, A11, A11p, A10, A10p, A9, A9p;
    uint32_t T1_13, T1_13p, T1_12, T1_12p, C13_base, C13p_base;
    uint32_t CH14_0, CH14p_0, NE14, NE14p, NE13, NE13p;
    uint32_t MJ10_0, MJ10_X, MJ10p_0, MJ10p_X;
    uint32_t P14_0, P14p_0, KM10_0, KM10p_0, NE13_DA9_XOR;
    uint32_t DA7, DA7P, DPAR0;
    uint32_t KA6_K7, KA6p_K7, OUT_K7;
    /* 13 fix/dyn w15 + 1 pdyn + 1 s1p ring64x64 counters (pc0/pc1 dropped by 1-to-1 bijection) */
    r41_tick32_t t_lp0f, t_lp0d, t_ls0f, t_lp1f, t_lp1d, t_ls1f, t_ls1d;
    r41_tick32_t t_mpf, t_mpd, t_msd, t_hpf, t_hsf, t_hsd;
    r41_tick64_t t_pdyn;
    r41_tick32_t t_s1p;
    uint32_t abort_w15, abort_f13;
    uint32_t u_eq14;
    uint64_t c_eq14, c_f13_mid18, c_f13_lo11_pass, c_f13_hi32, c_c2_global, c_rch_nodes;
    uint32_t c_w13, c_w12, c_c1;
} p1_ctx_t;

static p1_ctx_t g_p1;

typedef struct {
    uint32_t w17, w19, w21, w23, w25;
    uint32_t s1w24, s1w25, s1w27;
    uint32_t s0w15, s0w17, s0w19, s0w21, s0w23, s0w24, s0w25;
} lin15_t;

typedef struct {
    uint32_t a15, b15, c15, e15, f15, g15;
    uint32_t a16_b0, e16_b0, c26, c28, c29;
    uint32_t c_r16, c_r17, c_r18, ef15_x, ab15_x;
    lin15_t  lin_batch;
} v10_bh_t;

typedef struct {
    uint32_t w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
    uint32_t c_r17_h, c_r18_h, c_r19_h, c_r22_h;
    uint32_t c26_h, c28_h, c29_h, c30_h, c31_h;
    lin15_t  lin0;
} v10_sh_t;

/* ===================== Branchless Word & Boolean Helpers ================= */
static inline uint32_t rotr(uint32_t x, uint32_t n) { return (x >> n) | (x << (32u - n)); }
#if !R9H_USE_LFSR7
static inline uint64_t ror64_1(uint64_t x) { return (x >> 1u) | (x << 63u); }
#endif
static inline uint32_t S0(uint32_t x) { return rotr(x, 2u) ^ rotr(x, 13u) ^ rotr(x, 22u); }
static inline uint32_t S1(uint32_t x) { return rotr(x, 6u) ^ rotr(x, 11u) ^ rotr(x, 25u); }
static inline uint32_t s0(uint32_t x) { return rotr(x, 7u) ^ rotr(x, 18u) ^ (x >> 3u); }
static inline uint32_t s1(uint32_t x) { return rotr(x, 17u) ^ rotr(x, 19u) ^ (x >> 10u); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g) { return g ^ (e & (f ^ g)); }
static inline uint32_t maj32(uint32_t a, uint32_t b, uint32_t c) { return b ^ ((a ^ b) & (c ^ b)); }
static inline uint32_t bool_mux1(uint32_t s, uint32_t a, uint32_t b) { return a ^ (s & (a ^ b)); }

static inline uint32_t bitmask32_fixed(uint32_t b) {
    uint32_t x = 1u;
    x ^= (0u - (b & 1u)) & (x ^ (x << 1u));
    x ^= (0u - ((b >> 1u) & 1u)) & (x ^ (x << 2u));
    x ^= (0u - ((b >> 2u) & 1u)) & (x ^ (x << 4u));
    x ^= (0u - ((b >> 3u) & 1u)) & (x ^ (x << 8u));
    x ^= (0u - ((b >> 4u) & 1u)) & (x ^ (x << 16u));
    return x;
}

static inline uint32_t bool_get_bit32(uint32_t x, uint32_t b) {
    uint32_t m = bitmask32_fixed(b);
    return ((x & m) != 0u) ? 1u : 0u;
}

static inline uint32_t bool_add32_const(uint32_t x, uint32_t k, uint32_t tz) {
    uint32_t lo = x & ((1u << tz) - 1u);
    uint32_t out = lo | ((((x >> tz) & 1u) ^ 1u) << tz);
    uint32_t c = (x >> tz) & 1u;
    for (uint32_t i = tz + 1u; i < 31u; i++) {
        uint32_t xi = (x >> i) & 1u;
        uint32_t ki = (k >> i) & 1u;
        out |= (xi ^ ki ^ c) << i;
        c = ki ? (xi | c) : (xi & c);
    }
    if (tz < 31u) {
        out |= (((x >> 31u) ^ (k >> 31u) ^ c) & 1u) << 31u;
    }
    return out;
}

static inline uint32_t bool_addW(uint32_t x, uint32_t y, uint32_t W) {
    uint32_t s = 0u, c = 0u;
    for (uint32_t i = 0u; i < W; i++) {
        uint32_t xi = (x >> i) & 1u, yi = (y >> i) & 1u;
        s |= (xi ^ yi ^ c) << i;
        c = (xi & yi) | ((xi ^ yi) & c);
    }
    return s;
}

static inline uint32_t bool_subW(uint32_t x, uint32_t y, uint32_t W) {
    uint32_t mask = (W == 32u) ? ~0u : ((1u << W) - 1u);
    uint32_t ny = (~y) & mask, s = 0u, c = 1u;
    for (uint32_t i = 0u; i < W; i++) {
        uint32_t xi = (x >> i) & 1u, yi = (ny >> i) & 1u;
        s |= (xi ^ yi ^ c) << i;
        c = (xi & yi) | ((xi ^ yi) & c);
    }
    return s;
}

/* Nested u64 ror64 $1 tick (exact period 4,096; LFSR-7 x^7+x^6+1 period 127*64 fallback). */
static inline void r41_tick_reset(r41_tick32_t *t) {
    t->x = 1ULL; t->y = 1ULL; t->hi = 0u; t->lfsr = 1u; t->mid6 = 0u;
}
static inline void r41_tick64_reset(r41_tick64_t *t) {
    t->x = 1ULL; t->y = 1ULL; t->hi = 0ULL; t->lfsr = 1u; t->mid6 = 0u;
}
#if R9H_USE_LFSR7
static inline void r41_tick_step(r41_tick32_t *t, uint32_t cap_hi) {
    uint32_t s = t->lfsr;
    uint32_t fb = ((s >> 6u) ^ (s >> 5u)) & 1u;
    s = ((s << 1u) | fb) & 0x7fu;
    t->lfsr = s;
    if (s == 1u) {
        uint32_t m = (t->mid6 + 1u) & 63u;
        t->mid6 = m;
        if (m == 0u) {
            t->hi++;
            if (t->hi >= cap_hi) { g_p1.abort_w15 = 1u; }
        }
    }
}
static inline void r41_tick64_step(r41_tick64_t *t, uint64_t cap_hi) {
    uint32_t s = t->lfsr;
    uint32_t fb = ((s >> 6u) ^ (s >> 5u)) & 1u;
    s = ((s << 1u) | fb) & 0x7fu;
    t->lfsr = s;
    if (s == 1u) {
        uint32_t m = (t->mid6 + 1u) & 63u;
        t->mid6 = m;
        if (m == 0u) {
            t->hi++;
            if (t->hi >= cap_hi) { g_p1.abort_w15 = 1u; }
        }
    }
}
#else
static inline void r41_tick_step(r41_tick32_t *t, uint32_t cap_hi) {
    t->x = ror64_1(t->x);
    if (t->x & 1ULL) {
        t->y = ror64_1(t->y);
        if (t->y & 1ULL) {
            t->hi++;
            if (t->hi >= cap_hi) { g_p1.abort_w15 = 1u; }
        }
    }
}
static inline void r41_tick64_step(r41_tick64_t *t, uint64_t cap_hi) {
    t->x = ror64_1(t->x);
    if (t->x & 1ULL) {
        t->y = ror64_1(t->y);
        if (t->y & 1ULL) {
            t->hi++;
            if (t->hi >= cap_hi) { g_p1.abort_w15 = 1u; }
        }
    }
}
#endif

#define DEF_P1_TICK(NAME, FLD, CAP) static inline void p1_tick_##NAME(void) { r41_tick_step(&g_p1.FLD, (uint32_t)(CAP)); }
DEF_P1_TICK(lp0f, t_lp0f, P1_CAP_W15_LP0F_HI)
DEF_P1_TICK(lp0d, t_lp0d, P1_CAP_W15_LP0D_HI)
DEF_P1_TICK(ls0f, t_ls0f, P1_CAP_W15_LS0F_HI)
DEF_P1_TICK(lp1f, t_lp1f, P1_CAP_W15_LP1F_HI)
DEF_P1_TICK(lp1d, t_lp1d, P1_CAP_W15_LP1D_HI)
DEF_P1_TICK(ls1f, t_ls1f, P1_CAP_W15_LS1F_HI)
DEF_P1_TICK(ls1d, t_ls1d, P1_CAP_W15_LS1D_HI)
DEF_P1_TICK(mpf,  t_mpf,  P1_CAP_W15_MPF_HI)
DEF_P1_TICK(mpd,  t_mpd,  P1_CAP_W15_MPD_HI)
DEF_P1_TICK(msd,  t_msd,  P1_CAP_W15_MSD_HI)
DEF_P1_TICK(hpf,  t_hpf,  P1_CAP_W15_HPF_HI)
DEF_P1_TICK(hsf,  t_hsf,  P1_CAP_W15_HSF_HI)
DEF_P1_TICK(hsd,  t_hsd,  P1_CAP_W15_HSD_HI)
static inline void p1_tick_pdyn(void) { r41_tick64_step(&g_p1.t_pdyn, P1_CAP_PASS_DYN_HI); }
DEF_P1_TICK(s1p,  t_s1p,  P1_CAP_S1_PASS_HI)

/* Clean-room R9h Wave-25 Kissat-optimal carry/borrow & pair helpers (exhaustive verified;
 * be11,be11p,ca7,ca7p in {0,1,2}, ceq_u in 0..5, p==c^ch, kms==k^mj, a7==e^kms^(ca&1)). */
static inline void s12_nce12p_pair_opt(uint32_t w15p0, uint32_t ce12p, uint32_t c15pb,
                                       uint32_t *ep0_out, uint32_t *nce0_out, uint32_t *nce1_out) {
    uint32_t d  = c15pb ^ ce12p;
    uint32_t q  = w15p0 ^ ce12p;
    uint32_t n0 = w15p0 ^ (d & q);
    *ep0_out  = w15p0 ^ d;
    *nce0_out = n0;
    *nce1_out = n0 ^ (d ^ 1u);
}
static inline void s12_nca8_pair_opt(uint32_t t11b, uint32_t ca8, uint32_t e0,
                                     uint32_t *a8_0_out, uint32_t *nca0_out, uint32_t *nca1_out) {
    uint32_t q8  = t11b ^ ca8;
    uint32_t tc8 = t11b & ca8;
    uint32_t n0  = tc8 ^ ((e0 ^ 1u) & q8);
    *a8_0_out = e0 ^ q8;
    *nca0_out = n0;
    *nca1_out = n0 ^ q8;
}
static inline uint32_t s12_sub3_y0_opt(uint32_t c, uint32_t p, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t t0 = c ^ b0;
    uint32_t t1 = p & (t0 ^ 1u);
    uint32_t t2 = b1 & t1;
    uint32_t t3 = b1 ^ t1;
    uint32_t t4 = b0 ^ t3;
    return t4 | (t2 << 1u);
}
static inline uint32_t s12_sub3_y1_opt(uint32_t c, uint32_t p, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t t0 = c ^ b0;
    uint32_t t1 = b0 | b1;
    uint32_t t2 = p & t0;
    uint32_t t3 = b1 ^ t2;
    uint32_t t4 = t1 & t3;
    return (t3 ^ 1u) | (t4 << 1u);
}
static inline uint32_t s12_sub3_dyn_opt(uint32_t c, uint32_t p, uint32_t y, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t t0 = (c ^ 1u) & p;
    uint32_t t1 = (p ^ 1u) & y;
    uint32_t t2 = p ^ y;
    uint32_t t3 = t0 ^ t1;
    uint32_t t4 = b0 & (t2 ^ 1u);
    uint32_t t5 = b1 ^ t3;
    uint32_t t6 = t4 ^ t5;
    uint32_t t7 = t3 & (t6 ^ 1u);
    return t6 | (t7 << 1u);
}
static inline uint32_t s12_add4_opt(uint32_t e, uint32_t k, uint32_t kms, uint32_t ca, uint32_t a7) {
    uint32_t ca0 = ca & 1u, ca1 = (ca >> 1u) & 1u;
    uint32_t t0 = (e ^ 1u) & kms;
    uint32_t t1 = k | kms;
    uint32_t t2 = ca0 & (a7 ^ 1u);
    uint32_t t3 = t0 ^ t1;
    uint32_t t4 = ca1 ^ t2;
    uint32_t t5 = t3 & t4;
    uint32_t t6 = t3 ^ t4;
    return t6 | (t5 << 1u);
}
static inline uint32_t s12_ceq_comb_opt(uint32_t c1, uint32_t c2, uint32_t s1v,
                                        uint32_t u1, uint32_t u2) {
    uint32_t t0 = s1v ^ u1;
    uint32_t t1 = c2 ^ t0;
    uint32_t t2 = s1v & (t0 ^ 1u);
    uint32_t t3 = c1 ^ t1;
    uint32_t t4 = u2 ^ t2;
    uint32_t t5 = t0 ^ t3;
    uint32_t t6 = t1 | t5;
    uint32_t t7 = t3 ^ t6;
    uint32_t t8 = t4 ^ t7;
    uint32_t t9 = t7 & (t8 ^ 1u);
    return t3 | (t8 << 1u) | (t9 << 2u);
}
static inline uint32_t s12_ceq16_opt(uint32_t dcb, uint32_t ch, uint32_t mjp, uint32_t chp, uint32_t mj,
                                     uint32_t p1, uint32_t s1v, uint32_t p2, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t c1 = (dcb & ch) | (p1 & mjp);
    uint32_t c2 = ((chp ^ 1u) & (mj ^ 1u)) | (p2 & u0);
    return s12_ceq_comb_opt(c1, c2, s1v, u1, u2);
}
static inline void s12_c1_dyn_b14_opt(uint32_t dcb, uint32_t p1_0, uint32_t s1v_0,
                                      uint32_t ne, uint32_t mxp, uint32_t b14,
                                      uint32_t *c1_out, uint32_t *s1v_out) {
    uint32_t t0 = ne ^ mxp;
    uint32_t t1 = ne & b14;
    uint32_t t2 = b14 & t0;
    uint32_t t3 = p1_0 ^ t1;
    uint32_t t4 = s1v_0 ^ t2;
    uint32_t t5 = dcb ^ t4;
    uint32_t t6 = t3 & (t5 ^ 1u);
    *c1_out  = dcb ^ t6;
    *s1v_out = t4;
}
static inline uint32_t s12_c2_dyn_b14_opt(uint32_t chpz, uint32_t mjz,
                                          uint32_t nep, uint32_t mx,
                                          uint32_t u0, uint32_t b14) {
    uint32_t fchp = b14 & nep;
    uint32_t fmj  = b14 & mx;
    uint32_t chp  = chpz ^ fchp;
    uint32_t mj   = mjz ^ fmj;
    uint32_t nu0  = u0 ^ 1u;
    return u0 ^ ((chp ^ nu0) & (mj ^ nu0));
}

/* Folded r=40 low-21-bit a0 (K[40]+IV[0] folded in Phase-1; 1,107 g exact) */
static inline uint32_t bool_r40_a0_lo21_folded(uint32_t a, uint32_t b, uint32_t c,
                                                uint32_t e, uint32_t f, uint32_t g, uint32_t h,
                                                uint32_t w38, uint32_t w33, uint32_t s0w25, uint32_t w24) {
    uint32_t mask = R41_K_MASK;
    uint32_t s1_38 = s1(w38) & mask;
    uint32_t w40_l = bool_addW(bool_addW(s1_38, w33 & mask, R41_K_BITS),
                               bool_addW(s0w25 & mask, w24 & mask, R41_K_BITS), R41_K_BITS);
    uint32_t t1_l = bool_addW(bool_addW(h & mask, S1(e) & mask, R41_K_BITS),
                              bool_addW(ch32(e, f, g) & mask, w40_l, R41_K_BITS), R41_K_BITS);
    uint32_t t2_l = bool_addW(S0(a) & mask, maj32(a, b, c) & mask, R41_K_BITS);
    return bool_addW(t1_l, t2_l, R41_K_BITS);
}

/* Unrolled 41-round FIPS-180-4 SHA-256: 16 scalar shift registers (zero ab=6 RAM) */
static void sha256_compress41(const uint32_t cv_in[8], const uint32_t blk[16], uint32_t cv_out[8]) {
    uint32_t w0=blk[0],  w1=blk[1],  w2=blk[2],  w3=blk[3];
    uint32_t w4=blk[4],  w5=blk[5],  w6=blk[6],  w7=blk[7];
    uint32_t w8=blk[8],  w9=blk[9],  w10=blk[10], w11=blk[11];
    uint32_t w12=blk[12], w13=blk[13], w14=blk[14], w15=blk[15];
    uint32_t a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    uint32_t e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    uint32_t t1, t2, nw;
    #define R41_RND(KV, WV) do {         t1 = h + S1(e) + ch32(e, f, g) + (KV) + (WV);         t2 = S0(a) + maj32(a, b, c);         h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;     } while (0)
    #define R41_EXP(KV) do {         nw = s1(w14) + w9 + s0(w1) + w0;         w0=w1; w1=w2; w2=w3; w3=w4; w4=w5; w5=w6; w6=w7; w7=w8;         w8=w9; w9=w10; w10=w11; w11=w12; w12=w13; w13=w14; w14=w15; w15=nw;         R41_RND((KV), nw);     } while (0)
    R41_RND(0x428a2f98u, w0);  R41_RND(0x71374491u, w1);  R41_RND(0xb5c0fbcfu, w2);  R41_RND(0xe9b5dba5u, w3);
    R41_RND(0x3956c25bu, w4);  R41_RND(0x59f111f1u, w5);  R41_RND(0x923f82a4u, w6);  R41_RND(0xab1c5ed5u, w7);
    R41_RND(0xd807aa98u, w8);  R41_RND(0x12835b01u, w9);  R41_RND(0x243185beu, w10); R41_RND(0x550c7dc3u, w11);
    R41_RND(0x72be5d74u, w12); R41_RND(0x80deb1feu, w13); R41_RND(0x9bdc06a7u, w14); R41_RND(0xc19bf174u, w15);
    R41_EXP(0xe49b69c1u); R41_EXP(0xefbe4786u); R41_EXP(0x0fc19dc6u); R41_EXP(0x240ca1ccu);
    R41_EXP(0x2de92c6fu); R41_EXP(0x4a7484aau); R41_EXP(0x5cb0a9dcu); R41_EXP(0x76f988dau);
    R41_EXP(0x983e5152u); R41_EXP(0xa831c66du); R41_EXP(0xb00327c8u); R41_EXP(0xbf597fc7u);
    R41_EXP(0xc6e00bf3u); R41_EXP(0xd5a79147u); R41_EXP(0x06ca6351u); R41_EXP(0x14292967u);
    R41_EXP(0x27b70a85u); R41_EXP(0x2e1b2138u); R41_EXP(0x4d2c6dfcu); R41_EXP(0x53380d13u);
    R41_EXP(0x650a7354u); R41_EXP(0x766a0abbu); R41_EXP(0x81c2c92eu); R41_EXP(0x92722c85u);
    R41_EXP(0xa2bfe8a1u);
    #undef R41_EXP
    #undef R41_RND
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

static void sha256_complete_2blk_r41(const uint32_t b0[16], const uint32_t b1[16], uint32_t digest_out[8]) {
    uint32_t i;
    sha256_compress41(SHA256_IV, b0, g_cv1);
    sha256_compress41(g_cv1, b1, g_cv2);
    g_pad_w[0] = 0x80000000u;
    for (i = 1u; i < 15u; i++) { g_pad_w[i] = 0u; }
    g_pad_w[15] = 1024u;
    sha256_compress41(g_cv2, g_pad_w, digest_out);
}

static inline void store_be32(uint8_t *dst, uint32_t v) {
    dst[0] = (uint8_t)(v >> 24u); dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);  dst[3] = (uint8_t)(v);
}

/* ===================== Batcher(4096, 4096, k=21, tie_tag=0) ============== */
static inline void xor_cas_sort64(uint64_t *pa, uint64_t *pb) {
    uint64_t a = *pa, b = *pb, d = a ^ b;
    uint64_t sw = ((a >> 12u) > (b >> 12u)) ? 1ULL : 0ULL;
    uint64_t m = d & (0ULL - sw);
    *pa = a ^ m; *pb = b ^ m;
}
static inline void xor_cas_mrg64(uint64_t *pa, uint64_t *pb) {
    uint64_t a = *pa, b = *pb, d = a ^ b;
    uint64_t sw = ((a >> 13u) > (b >> 13u)) ? 1ULL : 0ULL;
    uint64_t m = d & (0ULL - sw);
    *pa = a ^ m; *pb = b ^ m;
}
static void batcher_green16_sort64(uint64_t *arr, uint32_t g) {
    #define OP(i, j) xor_cas_sort64(&arr[g + (i)], &arr[g + (j)])
    OP(0,1);OP(2,3);OP(4,5);OP(6,7);OP(8,9);OP(10,11);OP(12,13);OP(14,15);
    OP(0,2);OP(1,3);OP(4,6);OP(5,7);OP(8,10);OP(9,11);OP(12,14);OP(13,15);
    OP(0,4);OP(1,5);OP(2,6);OP(3,7);OP(8,12);OP(9,13);OP(10,14);OP(11,15);
    OP(0,8);OP(1,9);OP(2,10);OP(3,11);OP(4,12);OP(5,13);OP(6,14);OP(7,15);
    OP(5,10);OP(6,9);OP(3,12);OP(13,14);OP(7,11);OP(1,2);OP(4,8);OP(1,4);
    OP(7,13);OP(2,8);OP(11,14);OP(2,4);OP(5,6);OP(9,10);OP(11,13);OP(3,8);
    OP(7,12);OP(6,8);OP(10,12);OP(3,5);OP(7,9);OP(3,4);OP(5,6);OP(7,8);
    OP(9,10);OP(11,12);OP(6,7);OP(8,9);
    #undef OP
}
static void batcher_green16_mrg64(uint64_t *arr, uint32_t g) {
    #define OP(i, j) xor_cas_mrg64(&arr[g + (i)], &arr[g + (j)])
    OP(0,1);OP(2,3);OP(4,5);OP(6,7);OP(8,9);OP(10,11);OP(12,13);OP(14,15);
    OP(0,2);OP(1,3);OP(4,6);OP(5,7);OP(8,10);OP(9,11);OP(12,14);OP(13,15);
    OP(0,4);OP(1,5);OP(2,6);OP(3,7);OP(8,12);OP(9,13);OP(10,14);OP(11,15);
    OP(0,8);OP(1,9);OP(2,10);OP(3,11);OP(4,12);OP(5,13);OP(6,14);OP(7,15);
    OP(5,10);OP(6,9);OP(3,12);OP(13,14);OP(7,11);OP(1,2);OP(4,8);OP(1,4);
    OP(7,13);OP(2,8);OP(11,14);OP(2,4);OP(5,6);OP(9,10);OP(11,13);OP(3,8);
    OP(7,12);OP(6,8);OP(10,12);OP(3,5);OP(7,9);OP(3,4);OP(5,6);OP(7,8);
    OP(9,10);OP(11,12);OP(6,7);OP(8,9);
    #undef OP
}
/* Exact 138,495 CEs (256*60 + 2*50,303 + 22,529) */
static void batcher_sort_4096_d64(uint64_t arr[R41_N_DRAWS]) {
    uint32_t g, p, k, s, t;
    for (g = 0u; g < R41_N_DRAWS; g += 16u) { batcher_green16_sort64(arr, g); }
    for (p = 16u; p <= (R41_N_DRAWS >> 1u); p <<= 1u) {
        uint32_t blk = p << 1u;
        for (g = 0u; g < R41_N_DRAWS; g += blk) {
            for (k = p; k >= 1u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (s = (k == p) ? 0u : k; s < lim; s += step) {
                    for (t = 0u; t < k; t++) {
                        xor_cas_sort64(&arr[g + s + t], &arr[g + s + t + k]);
                    }
                }
            }
        }
    }
}
static void batcher_sort_4096_c64(uint64_t arr[R41_M_MAX]) {
    uint32_t g, p, k, s, t;
    for (g = 0u; g < R41_M_MAX; g += 16u) { batcher_green16_mrg64(arr, g); }
    for (p = 16u; p <= (R41_M_MAX >> 1u); p <<= 1u) {
        uint32_t blk = p << 1u;
        for (g = 0u; g < R41_M_MAX; g += blk) {
            for (k = p; k >= 1u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (s = (k == p) ? 0u : k; s < lim; s += step) {
                    for (t = 0u; t < k; t++) {
                        xor_cas_mrg64(&arr[g + s + t], &arr[g + s + t + k]);
                    }
                }
            }
        }
    }
}
/* Exact power-of-2 zero-move odd-even merge(4096, 4096): 4,096*12 + 1 = 49,153 CEs. */
static void batcher_merge_4096_4096(uint64_t arr[R41_MRG_SIZE]) {
    uint32_t k, s, t;
    for (k = 4096u; k >= 1u; k >>= 1u) {
        uint32_t lim = R41_MRG_SIZE - k, step = k << 1u;
        for (s = (k == 4096u) ? 0u : k; s < lim; s += step) {
            for (t = 0u; t < k; t++) {
                xor_cas_mrg64(&arr[s + t], &arr[s + t + k]);
            }
        }
    }
}

/* ===================== Phase 0: Initialization =========================== */
static void phase0_init_r41(void) {
    uint32_t i;
    for (i = 0u; i < R41_M_MAX; i++) {
        g_c_sorted[i] = 0xffffffffffffffffULL;
    }
    g_ncores = 0u;
    g_p1_ins_attempts = 0u;
    g_p1.c_c2_global = 0ULL;
}

/* ===================== Phase-1 Packed 39b ab=5 Iterative Solver ========== */
static void rch_iter_init(rch_iter_t *it, uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE, uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np,
                          uint32_t K_a, uint32_t has_maj, uint32_t tgt) {
    it->E = E; it->Ep = Ep; it->F = F; it->Fp = Fp; it->C = C; it->dE = dE;
    it->M = M; it->Mp = Mp; it->N = N; it->Np = Np; it->K_a = K_a;
    it->has_maj = has_maj; it->tgt = tgt;
    it->sp = 0;
    it->stk[0] = (2ULL << 37u); /* w=0, nwb=0, bw_c=0, cy_e=0, bw_ka=0, c_eq=0 (+2 bias) */
}
static uint32_t rch_iter_next(rch_iter_t *it, uint32_t *w_out) {
    while (it->sp >= 0) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { g_p1.abort_f13 = 1u; return 0u; }
        g_p1.c_rch_nodes++;
        uint32_t sp = (uint32_t)it->sp;
        uint64_t ent = it->stk[sp];
        uint32_t w   = (uint32_t)(ent & 0xffffffffULL);
        uint32_t wb  = (uint32_t)((ent >> 32u) & 3ULL);
        if (wb >= 2u) { it->sp--; continue; }
        it->stk[sp] = (ent & ~(3ULL << 32u)) | ((uint64_t)(wb + 1u) << 32u);
        uint32_t b = sp; /* exact invariant b == sp in 0..31 (never pushes sp=32!) */
        uint32_t eb  = bool_get_bit32(it->E, b),  epb = bool_get_bit32(it->Ep, b);
        uint32_t fb  = bool_get_bit32(it->F, b),  fpb = bool_get_bit32(it->Fp, b);
        uint32_t cb  = bool_get_bit32(it->C, b),  deb = bool_get_bit32(it->dE, b);
        uint32_t mb  = bool_get_bit32(it->M, b),  mpb = bool_get_bit32(it->Mp, b);
        uint32_t nb  = bool_get_bit32(it->N, b),  npb = bool_get_bit32(it->Np, b);
        uint32_t kab = bool_get_bit32(it->K_a, b), tb = bool_get_bit32(it->tgt, b);
        uint32_t bw_c = (uint32_t)((ent >> 34u) & 1ULL);
        uint32_t cy_e = (uint32_t)((ent >> 35u) & 1ULL);
        uint32_t bw_ka = (uint32_t)((ent >> 36u) & 1ULL);
        int32_t  c_eq = (int32_t)((ent >> 37u) & 3ULL) - 2;
        uint32_t gb     = cb ^ wb ^ bw_c;
        uint32_t nbw_c  = ((~cb & 1u) & (wb | bw_c)) | (wb & bw_c);
        uint32_t gpb    = gb ^ deb ^ cy_e;
        uint32_t ncy_e  = (gb & deb) | (gb & cy_e) | (deb & cy_e);
        uint32_t c0     = gb ^ (eb & (fb ^ gb));
        uint32_t c1     = gpb ^ (epb & (fpb ^ gpb));
        uint32_t ab     = gb ^ kab ^ bw_ka;
        uint32_t nbw_ka = ((~gb & 1u) & (kab | bw_ka)) | (kab & bw_ka);
        uint32_t m0     = it->has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)));
        uint32_t m1     = it->has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)));
        int32_t  s      = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + c_eq;
        if (s & 1) { continue; }
        uint32_t nw = w | ((0u - wb) & bitmask32_fixed(b));
        if (b == 31u) { *w_out = nw; return 1u; }
        uint32_t nsp = sp + 1u;
        uint32_t nceq_b = (uint32_t)((s >> 1) + 2) & 3u;
        it->stk[nsp] = (uint64_t)nw
                     | ((uint64_t)nbw_c << 34u)
                     | ((uint64_t)ncy_e << 35u)
                     | ((uint64_t)nbw_ka << 36u)
                     | ((uint64_t)nceq_b << 37u);
        it->sp = (int32_t)nsp;
    }
    return 0u;
}

/* ===================== Phase-1 Core Insert & Sort ======================== */
static void insert_core_r41(uint32_t br, uint32_t dw11_k, uint32_t dw12,
                            uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
                            uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4,
                            uint32_t w7, uint32_t w8, uint32_t w9, uint32_t w10,
                            uint32_t w11, uint32_t w12, uint32_t w13, uint32_t w14, uint32_t w15,
                            uint32_t dw7, uint32_t dw8, uint32_t dw9, uint32_t dw10) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_f13 = 1u; g_p1.abort_w15 = 1u; return; }
    g_p1_ins_attempts++;
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = S0(a4) + maj32(a4, a3, a2) - (a5 - e5);
    uint32_t a0   = S0(a3) + maj32(a3, a2, a1) - (a4 - e4);
    uint32_t ci   = g_ncores;
    uint32_t a0f = a0 - K40_PLUS_IV0;
    g_c_a0_hi11[ci] = (uint16_t)(a0f >> 21u);
    g_c_a0[ci] = a0; g_c_a1[ci] = a1; g_c_br[ci] = br; g_c_dw11[ci] = dw11_k; g_c_dw12[ci] = dw12;
    g_c_s7_a7[ci] = a7; g_c_s7_a6[ci] = a6; g_c_s7_a5[ci] = a5; g_c_s7_a4[ci] = a4;
    g_c_s7_e7[ci] = e7; g_c_s7_e6[ci] = e6; g_c_s7_e5[ci] = e5; g_c_s7_e4[ci] = e4;
    g_c_w7[ci] = w7; g_c_w8[ci] = w8; g_c_w9[ci] = w9; g_c_w10[ci] = w10;
    g_c_w11[ci] = w11; g_c_w12[ci] = w12; g_c_w13[ci] = w13; g_c_w14[ci] = w14; g_c_w15[ci] = w15;
    g_c_dw7[ci] = dw7; g_c_dw8[ci] = dw8; g_c_dw9[ci] = dw9; g_c_dw10[ci] = dw10;
    g_c_sorted[ci] = ((uint64_t)(a0f & R41_K_MASK) << 13u) | (uint64_t)ci;
    g_ncores = ci + 1u;
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_f13 = 1u; g_p1.abort_w15 = 1u; }
}

static void phase1_sort_cores_r9h(void) {
    batcher_sort_4096_c64(g_c_sorted);
}

/* ===================== Phase-1 Closure (eq14 -> DAG-CSE -> u16 lo11 -> 18b -> W13..W7) */
static void step_bwd_s(uint32_t a1, uint32_t a0, uint32_t b0, uint32_t c0,
                       uint32_t e1, uint32_t e0, uint32_t f0, uint32_t g0,
                       uint32_t kw, uint32_t *d0_out, uint32_t *h0_out) {
    uint32_t t1 = a1 - (S0(a0) + maj32(a0, b0, c0));
    *d0_out = e1 - t1;
    *h0_out = t1 - S1(e0) - ch32(e0, f0, g0) - kw;
}

static uint32_t phase1_close_w13_cand(uint32_t is_m2, uint32_t dw15, uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13, uint32_t dw12,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_ref, uint32_t dK8) {
    if (g_p1.c_f13_hi32 >= P1_CAP_F13_HI32) { g_p1.abort_f13 = 1u; return 1u; }
    g_p1.c_f13_hi32++;
    uint32_t cap_sat = (g_p1.c_f13_hi32 >= P1_CAP_F13_HI32);
    if (cap_sat) { g_p1.abort_f13 = 1u; }
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = (dC12_ref - (dw12 - DW12_REF)) - dCh12;
    uint32_t dA5   = dE9 + dK8 + (maj32(a8p, a7p, a6p) - maj32(a8, a7, a6));
    if (dA5 != 0u) { return cap_sat; }
    g_p1.c_w13++;
    if (g_p1.c_w13 >= P1_CAP_W13) { g_p1.abort_f13 = 1u; cap_sat = 1u; }

    uint32_t t2_8      = S0(a8)  + maj32(a8,  a7,  a6);
    uint32_t t2_8p     = S0(a8p) + maj32(a8p, a7p, a6p);
    uint32_t c12       = g_p1.T1_12  - S1(e12)  - ch32(e12,  e11,  e10)  - SHA256_K[12];
    uint32_t c12p      = g_p1.T1_12p - S1(e12p) - ch32(e12p, e11p, e10p) - SHA256_K[12];
    uint32_t dC11_base = (g_p1.T1_11p - S1(e11p)) - (g_p1.T1_11 - S1(e11));
    uint32_t dK7       = (S0(a7p) - a8p) - (S0(a7) - a8);
    uint32_t tw;
    for (tw = 0u; tw < 4u; tw++) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { g_p1.abort_f13 = 1u; cap_sat = 1u; break; }
        uint32_t dw11_k = DW11_TW0 ^ ((tw & 1u) ? DW11_XOR_B0 : 0u) ^ ((tw & 2u) ? DW11_XOR_B1 : 0u);
        uint32_t ds0_w12_tgt = 0u - dw11_k;
        uint32_t dC11 = dC11_base - dw11_k;
        rch_iter_init(&g_rch12, e11, e11p, e10, e10p, c12, dE9,
                      a7, a7p, a6, a6p, g_p1.A9 - t2_8, 1u, dC11 + dK7);
        uint32_t w12;
        while (rch_iter_next(&g_rch12, &w12)) {
            if ((uint32_t)(s0(w12 + dw12) - s0(w12)) != ds0_w12_tgt) { continue; }
            uint32_t e9  = c12  - w12;
            uint32_t e9p = c12p - (w12 + dw12);
            uint32_t a5v = e9  - (g_p1.A9  - t2_8);
            uint32_t a5p = e9p - (g_p1.A9p - t2_8p);
            if (a5v != a5p) { continue; }
            uint32_t c11  = g_p1.T1_11  - S1(e11)  - ch32(e11,  e10,  e9)  - SHA256_K[11];
            uint32_t c11p = g_p1.T1_11p - S1(e11p) - ch32(e11p, e10p, e9p) - SHA256_K[11];
            uint32_t dE8  = c11p - c11 - dw11_k;
            uint32_t dA4  = dE8 + dK7 + (maj32(a7p, a6p, a5v) - maj32(a7, a6, a5v));
            if (dA4 != 0u) { continue; }
            if (g_p1.c_w12 >= P1_CAP_W12) { continue; }
            g_p1.c_w12++;

            uint32_t dC10 = (t1_10p - S1(e10p)) - (t1_10 - S1(e10)) - d10;
            uint32_t dK6  = (S0(a6p) - a7p) - (S0(a6) - a7);
            uint32_t t2_7  = S0(a7)  + maj32(a7,  a6,  a5v);
            uint32_t t2_7p = S0(a7p) + maj32(a7p, a6p, a5v);
            rch_iter_init(&g_rch11, e10, e10p, e9, e9p, c11, dE8,
                          a6, a6p, a5v, a5v, a8 - t2_7, 1u, dC10 + dK6);
            uint32_t w11;
            while (rch_iter_next(&g_rch11, &w11)) {
                if ((uint32_t)(s0(w11 + dw11_k) - s0(w11)) != ds1_15) { continue; }
                uint32_t e8  = c11  - w11;
                uint32_t e8p = c11p - (w11 + dw11_k);
                uint32_t a4v = e8  - (a8  - t2_7);
                uint32_t a4p = e8p - (a8p - t2_7p);
                if (a4v != a4p) { continue; }
                uint32_t c10  = t1_10  - S1(e10)  - ch32(e10,  e9,  e8)  - SHA256_K[10];
                uint32_t c10p = t1_10p - S1(e10p) - ch32(e10p, e9p, e8p) - SHA256_K[10];
                uint32_t dE7  = c10p - c10 - d10;
                uint32_t dA3  = dE7 + dK6 + (maj32(a6p, a5v, a4v) - maj32(a6, a5v, a4v));
                if (dA3 != 0u) { continue; }
                if (g_p1.c_c1 >= P1_CAP_C1) { continue; }
                g_p1.c_c1++;

                uint32_t t1_9  = g_p1.A10  - t2_9;
                uint32_t t1_9p = g_p1.A10p - t2_9p;
                uint32_t dC9   = (t1_9p - S1(e9p)) - (t1_9 - S1(e9)) - d9;
                rch_iter_init(&g_rch10, e9, e9p, e8, e8p, c10, dE7, 0u, 0u, 0u, 0u, 0u, 0u, dC9 - d5);
                uint32_t w10;
                while (rch_iter_next(&g_rch10, &w10)) {
                    if ((uint32_t)(s0(w10 + d10) - s0(w10)) != c2_tgt) { continue; }
                    uint32_t e7  = c10  - w10;
                    uint32_t e7p = c10p - (w10 + d10);
                    uint32_t c9  = t1_9  - S1(e9)  - ch32(e9,  e8,  e7)  - SHA256_K[9];
                    uint32_t c9p = t1_9p - S1(e9p) - ch32(e9p, e8p, e7p) - SHA256_K[9];
                    if ((uint32_t)(c9p - c9 - d9) != d5) { continue; }
                    if (g_p1.c_c2_global >= P1_CAP_C2_GLOBAL) { continue; }
                    g_p1.c_c2_global++;

                    uint32_t t1_8  = g_p1.A9  - t2_8;
                    uint32_t t1_8p = g_p1.A9p - t2_8p;
                    uint32_t dC8_b = (t1_8p - S1(e8p)) - (t1_8 - S1(e8));
                    uint32_t t1_7  = a8  - t2_7;
                    uint32_t t1_7p = a8p - t2_7p;
                    uint32_t dC7_b = (t1_7p - S1(e7p)) - (t1_7 - S1(e7));
                    uint32_t n_w9 = 0u, w9 = 0u;
                    do {
                        uint32_t e6  = c9 - w9;
                        uint32_t e6p = e6 + d5;
                        uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
                        uint32_t dE5 = dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8;
                        if (dE5 == 0u) {
                            n_w9++;
                            uint32_t c8  = t1_8 - S1(e8) - ch32(e8, e7, e6) - SHA256_K[8];
                            uint32_t n_w8 = 0u, w8 = 0u;
                            do {
                                uint32_t e5  = c8 - w8;
                                uint32_t dw7 = (0u - DW16_CONST) - (s0(w8 + dw8) - s0(w8));
                                uint32_t dE4 = dC7_b - (ch32(e7p, e6p, e5) - ch32(e7, e6, e5)) - dw7;
                                if (dE4 == 0u) {
                                    n_w8++;
                                    uint32_t c7 = t1_7 - S1(e7) - ch32(e7, e6, e5) - SHA256_K[7];
                                    uint32_t tgt_dch6 = (e7p - e7) - (S1(e6p) - S1(e6));
                                    uint32_t n_w7 = 0u, w7 = 0u;
                                    do {
                                        if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == (0u - dw15)) {
                                            uint32_t e4 = c7 - w7;
                                            if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt_dch6) {
                                                n_w7++;
                                                insert_core_r41(br | (is_m2 << 2u), dw11_k, dw12, a7, a6, a5v, a4v, e7, e6, e5, e4,
                                                                w7, w8, w9, w10, w11, w12, w13, w14, w15,
                                                                dw7, dw8, d9, d10);
                                                if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_f13 = 1u; g_p1.abort_w15 = 1u; return 1u; }
                                            }
                                        }
                                        w7++;
                                    } while (w7 != 0u && n_w7 < P1_CAP_W7_SOLS);
                                }
                                w8++;
                            } while (w8 != 0u && n_w8 < P1_CAP_W8_SOLS);
                        }
                        w9++;
                    } while (w9 != 0u && n_w9 < P1_CAP_W9_SOLS);
                }
            }
        }
    }
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { g_p1.abort_f13 = 1u; cap_sat = 1u; }
    return cap_sat;
}

/* Wave-25 pure prefix-tree DAG over 8 F13 cosets d7 = [0,1,4,5,8,9,12,13] (988 g/leaf exact).
 * Zero early-exit, zero extra caps, zero static-const array reads (leaves unrolled compile-time).
 * Bit c of return mask matches F13_T[c] ordering (c=0..3 -> d7=8,9,12,13; c=4..7 -> d7=0,1,4,5). */
static inline void f13_step_bit_(
    uint32_t b, uint32_t db, uint32_t bw_zero, uint32_t is_msb,
    uint32_t dck_7, uint32_t be10, uint32_t be10p, uint32_t ba6, uint32_t ba6p,
    uint32_t ne12, uint32_t ne12p, uint32_t mj_x, uint32_t mjp_x,
    const uint32_t ch0_0[7], const uint32_t ch1_0[7],
    const uint32_t mj0_0[7], const uint32_t mj1_0[7],
    uint32_t c1, uint32_t c2, uint32_t c3,
    uint32_t bw0, uint32_t bw1, uint32_t bw2, uint32_t bw3,
    uint32_t *eqb, uint32_t *nc1, uint32_t *nc2, uint32_t *nc3,
    uint32_t *nb0, uint32_t *nb1, uint32_t *nb2, uint32_t *nb3) {
    uint32_t b0 = (be10 >> b) & 1u, b1 = (be10p >> b) & 1u;
    uint32_t b2 = (ba6 >> b) & 1u,  b3 = (ba6p >> b) & 1u;
    uint32_t k0 = (ne12 >> b) & 1u, k1 = (ne12p >> b) & 1u;
    uint32_t k2 = (mj_x >> b) & 1u, k3 = (mjp_x >> b) & 1u;
    uint32_t c0v, c1v, m0v, m1v;
    if (bw_zero && db == 0u) {
        c0v = ch0_0[b]; c1v = ch1_0[b]; m0v = mj0_0[b]; m1v = mj1_0[b];
        *nb0 = 0u; *nb1 = 0u; *nb2 = 0u; *nb3 = 0u;
    } else if (bw_zero && db == 1u) {
        c0v = ch0_0[b] ^ k0; c1v = ch1_0[b] ^ k1;
        m0v = mj0_0[b] ^ k2; m1v = mj1_0[b] ^ k3;
        *nb0 = b0 ^ 1u; *nb1 = b1 ^ 1u; *nb2 = b2 ^ 1u; *nb3 = b3 ^ 1u;
    } else if (!bw_zero && db == 0u) {
        c0v = ch0_0[b] ^ (k0 & bw0); c1v = ch1_0[b] ^ (k1 & bw1);
        m0v = mj0_0[b] ^ (k2 & bw2); m1v = mj1_0[b] ^ (k3 & bw3);
        if (!is_msb) {
            *nb0 = bw0 & (b0 ^ 1u); *nb1 = bw1 & (b1 ^ 1u);
            *nb2 = bw2 & (b2 ^ 1u); *nb3 = bw3 & (b3 ^ 1u);
        } else { *nb0 = 0u; *nb1 = 0u; *nb2 = 0u; *nb3 = 0u; }
    } else {
        c0v = ch0_0[b] ^ (k0 & (bw0 ^ 1u)); c1v = ch1_0[b] ^ (k1 & (bw1 ^ 1u));
        m0v = mj0_0[b] ^ (k2 & (bw2 ^ 1u)); m1v = mj1_0[b] ^ (k3 & (bw3 ^ 1u));
        if (!is_msb) {
            *nb0 = bw0 | (b0 ^ 1u); *nb1 = bw1 | (b1 ^ 1u);
            *nb2 = bw2 | (b2 ^ 1u); *nb3 = bw3 | (b3 ^ 1u);
        } else { *nb0 = 0u; *nb1 = 0u; *nb2 = 0u; *nb3 = 0u; }
    }
    uint32_t dk = (dck_7 >> b) & 1u;
    if (b == 0u) {
        uint32_t t  = dk ^ c0v;  *nc1 = dk & c0v;
        uint32_t sl = t ^ m1v;   *nc2 = t & m1v;
        uint32_t sr = c1v ^ m0v; *nc3 = c1v & m0v;
        *eqb = sl ^ sr;
    } else if (is_msb) {
        uint32_t t  = dk ^ c0v ^ c1;
        uint32_t sl = t ^ m1v ^ c2;
        uint32_t sr = c1v ^ m0v ^ c3;
        *eqb = sl ^ sr; *nc1 = 0u; *nc2 = 0u; *nc3 = 0u;
    } else {
        uint32_t pa = dk ^ c0v,  t  = pa ^ c1;  *nc1 = (dk & c0v) | (pa & c1);
        uint32_t pb = t ^ m1v,   sl = pb ^ c2;  *nc2 = (t & m1v)  | (pb & c2);
        uint32_t pc = c1v ^ m0v, sr = pc ^ c3;  *nc3 = (c1v & m0v) | (pc & c3);
        *eqb = sl ^ sr;
    }
}
static inline uint32_t f13_8cos_prefix_dag_opt(
    uint32_t dck_7, uint32_t be10, uint32_t be10p, uint32_t ba6, uint32_t ba6p,
    uint32_t ch_m, uint32_t ne12, uint32_t chp_m, uint32_t ne12p,
    uint32_t mj_m, uint32_t mj_x, uint32_t mjp_m, uint32_t mjp_x) {
    uint32_t ch0_0[7], ch1_0[7], mj0_0[7], mj1_0[7], b;
    for (b = 0u; b < 7u; b++) {
        ch0_0[b] = ((ch_m  >> b) & 1u) ^ (((ne12  >> b) & 1u) & ((be10  >> b) & 1u));
        ch1_0[b] = ((chp_m >> b) & 1u) ^ (((ne12p >> b) & 1u) & ((be10p >> b) & 1u));
        mj0_0[b] = ((mj_m  >> b) & 1u) ^ (((mj_x  >> b) & 1u) & ((ba6   >> b) & 1u));
        mj1_0[b] = ((mjp_m >> b) & 1u) ^ (((mjp_x >> b) & 1u) & ((ba6p  >> b) & 1u));
    }
    uint32_t ef1[2], c1_1[2], c2_1[2], c3_1[2], bw_1[2][4];
    uint32_t d0, d2, e, nc1, nc2, nc3, nb0, nb1, nb2, nb3;
    for (d0 = 0u; d0 < 2u; d0++) {
        f13_step_bit_(0u, d0, 1u, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,
                      ch0_0,ch1_0,mj0_0,mj1_0, 0u,0u,0u,0u,0u,0u,0u,
                      &e, &nc1,&nc2,&nc3, &nb0,&nb1,&nb2,&nb3);
        ef1[d0] = e;
        f13_step_bit_(1u, 0u, (d0 == 0u), 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,
                      ch0_0,ch1_0,mj0_0,mj1_0, nc1,nc2,nc3, nb0,nb1,nb2,nb3,
                      &e, &c1_1[d0],&c2_1[d0],&c3_1[d0],
                      &bw_1[d0][0],&bw_1[d0][1],&bw_1[d0][2],&bw_1[d0][3]);
        ef1[d0] |= e;
    }
    uint32_t ef2[4], c1_2[4], c2_2[4], c3_2[4], bw_2[4][4];
    for (d0 = 0u; d0 < 2u; d0++) {
        for (d2 = 0u; d2 < 2u; d2++) {
            uint32_t idx = (d0 << 1u) | d2;
            f13_step_bit_(2u, d2, (d0 == 0u), 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,
                          ch0_0,ch1_0,mj0_0,mj1_0, c1_1[d0],c2_1[d0],c3_1[d0],
                          bw_1[d0][0],bw_1[d0][1],bw_1[d0][2],bw_1[d0][3],
                          &e, &c1_2[idx],&c2_2[idx],&c3_2[idx],
                          &bw_2[idx][0],&bw_2[idx][1],&bw_2[idx][2],&bw_2[idx][3]);
            ef2[idx] = ef1[d0] | e;
        }
    }
    uint32_t mask = 0u;
    #define F13_LEAF(CI, DV) do {         uint32_t _d0 = (DV) & 1u, _d2 = ((DV) >> 2u) & 1u, _d3 = ((DV) >> 3u) & 1u;         uint32_t _p2 = (_d0 << 1u) | _d2;         uint32_t _ef = ef2[_p2], _bz = (_d0 == 0u && _d2 == 0u);         uint32_t _c1 = c1_2[_p2], _c2 = c2_2[_p2], _c3 = c3_2[_p2];         uint32_t _bw0 = bw_2[_p2][0], _bw1 = bw_2[_p2][1], _bw2 = bw_2[_p2][2], _bw3 = bw_2[_p2][3];         f13_step_bit_(3u, _d3, _bz, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, _c1,_c2,_c3, _bw0,_bw1,_bw2,_bw3,                       &e, &nc1,&nc2,&nc3, &nb0,&nb1,&nb2,&nb3);         _ef |= e; _bz = (_bz && _d3 == 0u);         f13_step_bit_(4u, 0u, _bz, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, nc1,nc2,nc3, nb0,nb1,nb2,nb3,                       &e, &_c1,&_c2,&_c3, &_bw0,&_bw1,&_bw2,&_bw3);         _ef |= e;         f13_step_bit_(5u, 0u, _bz, 0u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, _c1,_c2,_c3, _bw0,_bw1,_bw2,_bw3,                       &e, &nc1,&nc2,&nc3, &nb0,&nb1,&nb2,&nb3);         _ef |= e;         f13_step_bit_(6u, 0u, _bz, 1u, dck_7,be10,be10p,ba6,ba6p,ne12,ne12p,mj_x,mjp_x,                       ch0_0,ch1_0,mj0_0,mj1_0, nc1,nc2,nc3, nb0,nb1,nb2,nb3,                       &e, &_c1,&_c2,&_c3, &_bw0,&_bw1,&_bw2,&_bw3);         _ef |= e;         mask |= (_ef ^ 1u) << (CI);     } while (0)
    F13_LEAF(4u, 0u);  F13_LEAF(5u, 1u);  F13_LEAF(6u, 4u);  F13_LEAF(7u, 5u);
    F13_LEAF(0u, 8u);  F13_LEAF(1u, 9u);  F13_LEAF(2u, 12u); F13_LEAF(3u, 13u);
    #undef F13_LEAF
    return mask;
}

/* D6: narrowed W-bit delta (used at W=11 for u16 early filter and W=18 for mid18) */
static inline uint32_t f13_delta_W(uint32_t w_lo, uint32_t W, uint32_t mW,
                                   uint32_t c13_W, uint32_t c13p_W, uint32_t cmk_W, uint32_t cmkp_W,
                                   uint32_t e12, uint32_t e12p, uint32_t e11_W, uint32_t e11p_W,
                                   uint32_t a8, uint32_t a8p, uint32_t a7_W, uint32_t a7p_W) {
    uint32_t w_p   = (w_lo + DW13_CONST) & mW;
    uint32_t e10m  = bool_subW(c13_W, w_lo, W);
    uint32_t e10pm = bool_subW(c13p_W, w_p, W);
    uint32_t a6m   = bool_subW(cmk_W, w_lo, W);
    uint32_t a6pm  = bool_subW(cmkp_W, w_p, W);
    uint32_t ch0m  = ch32(e12, e11_W, e10m) & mW;
    uint32_t ch1m  = ch32(e12p, e11p_W, e10pm) & mW;
    uint32_t mj0m  = maj32(a8, a7_W, a6m) & mW;
    uint32_t mj1m  = maj32(a8p, a7p_W, a6pm) & mW;
    return bool_subW(bool_addW(ch1m, mj0m, W), bool_addW(ch0m, mj1m, W), W);
}

/* Compile-time literal coset closure (zero runtime indexed F13_T[c][tt] ROM read!) */
static void phase1_close_f13_coset(uint32_t is_m2, uint32_t dw15, uint32_t w15, uint32_t w14, uint32_t br,
                                   uint32_t t0, uint32_t t1, uint32_t t2, uint32_t is_hi,
                                   uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                   uint32_t e12, uint32_t e12p, uint32_t ch14, uint32_t ch14p,
                                   uint32_t a8, uint32_t a8p, uint32_t d14, uint32_t *abort_hit) {
    if (g_p1.c_f13_mid18 >= P1_CAP_F13_MID18) { g_p1.abort_f13 = 1u; *abort_hit = 1u; return; }
    g_p1.c_f13_mid18++;
    if (g_p1.c_f13_mid18 >= P1_CAP_F13_MID18) { g_p1.abort_f13 = 1u; }

    /* D6: narrowed u16 lo11 pre-filter (7/8 of lo7-pass cosets exit before 32b setup!) */
    uint32_t dw0 = is_hi ? DW12_TWIN_E03 : DW12_REF;
    uint32_t dw1 = is_hi ? DW12_TWIN_DFB : DW12_TWIN_E05;
    uint32_t m11 = 0x7ffu;
    uint32_t e11_11  = (uint16_t)(g_p1.C14  - ch14  - w14) & m11;
    uint32_t e11p_11 = (uint16_t)(g_p1.C14p - ch14p - (w14 + d14)) & m11;
    uint32_t c13_11  = (uint16_t)(g_p1.C13_base  - ch32(g_p1.E13,  e12,  e11_11)) & m11;
    uint32_t c13p_11 = (uint16_t)(g_p1.C13p_base - ch32(g_p1.E13p, e12p, e11p_11)) & m11;
    uint32_t t1_10_11  = (uint16_t)(g_p1.A11  - (S0(g_p1.A10)  + maj32(g_p1.A10,  g_p1.A9,  a8))) & m11;
    uint32_t t1_10p_11 = (uint16_t)(g_p1.A11p - (S0(g_p1.A10p) + maj32(g_p1.A10p, g_p1.A9p, a8p))) & m11;
    uint32_t a7_11  = (e11_11  - t1_10_11) & m11;
    uint32_t a7p_11 = (e11p_11 - t1_10p_11) & m11;
    uint32_t ka6_11  = (uint16_t)(g_p1.A10  - (S0(g_p1.A9)  + maj32(g_p1.A9,  a8,  a7_11))) & m11;
    uint32_t ka6p_11 = (uint16_t)(g_p1.A10p - (S0(g_p1.A9p) + maj32(g_p1.A9p, a8p, a7p_11))) & m11;
    uint32_t cmk_11  = (c13_11  - ka6_11) & m11;
    uint32_t cmkp_11 = (c13p_11 - ka6p_11) & m11;
    uint32_t dck_11  = (uint16_t)(((g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_REF)
                                + ((S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9))) & m11;
    uint32_t dck11_0 = bool_addW(dck_11, (0u - (dw0 - DW12_REF)) & m11, 11u);
    uint32_t dck11_1 = bool_addW(dck_11, (0u - (dw1 - DW12_REF)) & m11, 11u);
    /* All tt in 0..2 share identical low 17 bits; dw0 and dw1 share low 11 bits (0x000)! */
    uint32_t g1_mask = 0u;
    uint32_t del11_0 = f13_delta_W(t0 & m11, 11u, m11, c13_11, c13p_11, cmk_11, cmkp_11,
                                   e12, e12p, e11_11, e11p_11, a8, a8p, a7_11, a7p_11);
    uint32_t del11_1 = f13_delta_W((t0 ^ F13_G1) & m11, 11u, m11, c13_11, c13p_11, cmk_11, cmkp_11,
                                   e12, e12p, e11_11, e11p_11, a8, a8p, a7_11, a7p_11);
    if (del11_0 == dck11_0 || del11_0 == dck11_1) { g1_mask |= 1u; }
    if (del11_1 == dck11_0 || del11_1 == dck11_1) { g1_mask |= 2u; }
    if (!g1_mask) { return; }
    if (g_p1.c_f13_lo11_pass >= P1_CAP_F13_LO11_PASS) { g_p1.abort_f13 = 1u; *abort_hit = 1u; return; }
    g_p1.c_f13_lo11_pass++;
    if (g_p1.c_f13_lo11_pass >= P1_CAP_F13_LO11_PASS) { g_p1.abort_f13 = 1u; }

    /* Full 32b setup + 18b F13_G2 filter (runs only on the 1/8 lo11-pass cosets!) */
    uint32_t e11  = g_p1.C14  - ch14  - w14;
    uint32_t e11p = g_p1.C14p - ch14p - (w14 + d14);
    uint32_t c13  = g_p1.C13_base  - ch32(g_p1.E13,  e12,  e11);
    uint32_t c13p = g_p1.C13p_base - ch32(g_p1.E13p, e12p, e11p);
    uint32_t t1_10  = g_p1.A11  - (S0(g_p1.A10)  + maj32(g_p1.A10,  g_p1.A9,  a8));
    uint32_t t1_10p = g_p1.A11p - (S0(g_p1.A10p) + maj32(g_p1.A10p, g_p1.A9p, a8p));
    uint32_t a7   = e11  - t1_10;
    uint32_t a7p  = e11p - t1_10p;
    uint32_t t2_9  = S0(g_p1.A9)  + maj32(g_p1.A9,  a8,  a7);
    uint32_t t2_9p = S0(g_p1.A9p) + maj32(g_p1.A9p, a8p, a7p);
    uint32_t ka6 = g_p1.A10 - t2_9, ka6p = g_p1.A10p - t2_9p;
    uint32_t dC12_ref = (g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_REF;
    uint32_t dK8 = (S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9);
    uint32_t dck_18 = (dC12_ref + dK8) & 0x3ffffu;
    uint32_t c13_18 = c13 & 0x3ffffu, c13p_18 = c13p & 0x3ffffu;
    uint32_t cmk_18 = (c13 - ka6) & 0x3ffffu, cmkp_18 = (c13p - ka6p) & 0x3ffffu;
    uint32_t e11_18 = e11 & 0x3ffffu, e11p_18 = e11p & 0x3ffffu;
    uint32_t a7_18 = a7 & 0x3ffffu, a7p_18 = a7p & 0x3ffffu;
    uint32_t dck_dw0 = bool_addW(dck_18, (0u - (dw0 - DW12_REF)) & 0x3ffffu, 18u);
    uint32_t dck_dw1 = bool_addW(dck_18, (0u - (dw1 - DW12_REF)) & 0x3ffffu, 18u);
    uint32_t ts[3] = {t0, t1, t2};
    int tt, g1, di;
    for (tt = 0; tt < 3; tt++) {
        int nd = (tt == 1) ? 2 : 1;
        for (g1 = 0; g1 < 2; g1++) {
            if (!((g1_mask >> g1) & 1u)) { continue; }
            uint32_t w_lo = ts[tt] ^ (g1 ? F13_G1 : 0u);
            uint32_t del18 = f13_delta_W(w_lo & 0x3ffffu, 18u, 0x3ffffu, c13_18, c13p_18, cmk_18, cmkp_18,
                                         e12, e12p, e11_18, e11p_18, a8, a8p, a7_18, a7p_18);
            for (di = 0; di < nd; di++) {
                uint32_t dw12 = (tt == 0) ? (is_hi ? dw0 : dw1) : (tt == 2) ? (is_hi ? dw1 : dw0) : (di ? dw1 : dw0);
                uint32_t tgt18 = (dw12 == dw0) ? dck_dw0 : dck_dw1;
                if (del18 != tgt18) { continue; }
                if (phase1_close_w13_cand(is_m2, dw15, w15, w14, br, w_lo, dw12, d5, ds1_15, d10, d9, c2_tgt,
                                          c13, c13p, ka6, ka6p, t1_10, t1_10p, t2_9, t2_9p,
                                          a8, a8p, a7, a7p, e12, e12p, e11, e11p, dC12_ref, dK8)) { *abort_hit = 1u; return; }
                if (phase1_close_w13_cand(is_m2, dw15, w15, w14, br, w_lo ^ F13_G2, dw12, d5, ds1_15, d10, d9, c2_tgt,
                                          c13, c13p, ka6, ka6p, t1_10, t1_10p, t2_9, t2_9p,
                                          a8, a8p, a7, a7p, e12, e12p, e11, e11p, dC12_ref, dK8)) { *abort_hit = 1u; return; }
            }
        }
    }
}

static void phase1_close_eq14_hit(uint32_t is_m2, uint32_t w15, uint32_t w14, uint32_t br) {
    if (g_p1.abort_f13) { return; }
    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t e12  = g_p1.C15  - w15;
    uint32_t dw15 = DW15_M6 | ((0u - is_m2) & DW15_M2_XOR_MASK);
    uint32_t e12p = g_p1.C15p - (w15 + dw15);
    /* D4: 7-bit ch14_7/ch14p_7 for lo7 preamble; full 32b deferred until lo7 pass! */
    uint32_t ch14_7  = (g_p1.CH14_0  ^ (g_p1.NE14  & e12))  & 127u;
    uint32_t ch14p_7 = (g_p1.CH14p_0 ^ (g_p1.NE14p & e12p)) & 127u;

    uint32_t e11_7  = bool_subW(bool_subW(g_p1.C14 & 127u, ch14_7, 7u), w14 & 127u, 7u);
    uint32_t e11p_7 = bool_subW(bool_subW(g_p1.C14p & 127u, ch14p_7, 7u),
                                bool_addW(w14 & 127u, d14 & 127u, 7u), 7u);
    uint32_t ch13_7  = (e11_7  ^ (g_p1.E13  & (e12  ^ e11_7)))  & 127u;
    uint32_t ch13p_7 = (e11p_7 ^ (g_p1.E13p & (e12p ^ e11p_7))) & 127u;
    uint32_t c13_7  = bool_subW(g_p1.C13_base & 127u, ch13_7, 7u);
    uint32_t c13p_7 = bool_subW(g_p1.C13p_base & 127u, ch13p_7, 7u);
    uint32_t a8     = e12  - g_p1.T1_11;
    uint32_t a8p    = e12p - g_p1.T1_11p;
    uint32_t mj10_7  = (g_p1.MJ10_0  ^ (g_p1.MJ10_X  & a8))  & 127u;
    uint32_t mj10p_7 = (g_p1.MJ10p_0 ^ (g_p1.MJ10p_X & a8p)) & 127u;
    uint32_t a7_7   = bool_addW(bool_addW(e11_7, g_p1.K10 & 127u, 7u), mj10_7, 7u);
    uint32_t a7p_7  = bool_addW(bool_addW(e11p_7, g_p1.K10p & 127u, 7u), mj10p_7, 7u);
    uint32_t mj9_7  = ((a8 & 127u) ^ ((g_p1.A9 ^ a8) & (a7_7 ^ a8))) & 127u;
    uint32_t mj9p_7 = ((a8p & 127u) ^ ((g_p1.A9p ^ a8p) & (a7p_7 ^ a8p))) & 127u;
    uint32_t ka6_7  = bool_subW(g_p1.KA6_K7, mj9_7, 7u);
    uint32_t ka6p_7 = bool_subW(g_p1.KA6p_K7, mj9p_7, 7u);
    uint32_t dck_7  = bool_addW(bool_subW(bool_addW(g_p1.OUT_K7, S1(e12) & 127u, 7u), S1(e12p) & 127u, 7u),
                                bool_subW(S0(a8p) & 127u, S0(a8) & 127u, 7u), 7u);
    uint32_t cmk_7  = bool_subW(c13_7, ka6_7, 7u);
    uint32_t cmkp_7 = bool_subW(c13p_7, ka6p_7, 7u);
    uint32_t be10   = bool_subW(c13_7, 0x70u, 7u);
    uint32_t be10p  = bool_subW(c13p_7, 0x12u, 7u);
    uint32_t ba6    = bool_subW(cmk_7, 0x70u, 7u);
    uint32_t ba6p   = bool_subW(cmkp_7, 0x12u, 7u);
    uint32_t e12_7 = e12 & 127u, e12p_7 = e12p & 127u, a8_7 = a8 & 127u, a8p_7 = a8p & 127u;
    uint32_t ch_m = e12_7 & e11_7, ne12 = (~e12_7) & 127u;
    uint32_t chp_m = e12p_7 & e11p_7, ne12p = (~e12p_7) & 127u;
    uint32_t mj_m = a8_7 & a7_7, mj_x = a8_7 ^ a7_7;
    uint32_t mjp_m = a8p_7 & a7p_7, mjp_x = a8p_7 ^ a7p_7;

    uint32_t lo7_mask = f13_8cos_prefix_dag_opt(dck_7, be10, be10p, ba6, ba6p,
                                                ch_m, ne12, chp_m, ne12p, mj_m, mj_x, mjp_m, mjp_x);
    if (!lo7_mask) { return; }
    uint32_t ch14  = g_p1.CH14_0  ^ (g_p1.NE14  & e12);
    uint32_t ch14p = g_p1.CH14p_0 ^ (g_p1.NE14p & e12p);
    uint32_t d5 = 0u - d14;
    uint32_t ds1_15 = s1(w15 + dw15) - s1(w15);
    uint32_t d10 = 0x80000000u - ds1_15;
    uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
    uint32_t d9 = DW16_CONST - ds1_14;
    uint32_t c2_tgt = ds1_14 - DW16_CONST;
    uint32_t abort_hit = 0u;
            if ((lo7_mask >> 0u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x8f387c78u, 0x8f3a7c78u, 0x8fbc7c78u, 0u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 1u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x8f3a7479u, 0x8f387479u, 0x8fbe7479u, 0u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 2u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0xcfb87e7cu, 0xcfba7e7cu, 0xcf3c7e7cu, 0u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 3u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0xcfba767du, 0xcfb8767du, 0xcf3e767du, 0u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 4u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x0f3a7870u, 0x0fbc7870u, 0x0fbe7870u, 1u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 5u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x0f387071u, 0x0fbe7071u, 0x0fbc7071u, 1u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 6u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x4fba7a74u, 0x4f3c7a74u, 0x4f3e7a74u, 1u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
            if ((lo7_mask >> 7u) & 1u) { phase1_close_f13_coset(is_m2, dw15, w15, w14, br, 0x4fb87275u, 0x4f3e7275u, 0x4f3c7275u, 1u, d5, ds1_15, d10, d9, c2_tgt, e12, e12p, ch14, ch14p, a8, a8p, d14, &abort_hit); if (abort_hit) { return; } }
}

/* ===================== Phase-1 Straight-Line s12_pre_b15 / s12_car_p1 ==== */
/* Pair-Diff + lazy s=1 out[1] + disjoint-XOR nce12/nce12p/nca8/nca8p + sub3_noch14 + add4_opt + ceq16_opt */
typedef struct {
    uint32_t e12, nce12, e12p, nce12p, ncw15p, a8, nca8, a8p, nca8p;
    uint32_t p14, p14p, km10s, km10ps;
    uint32_t ch13_0, ch13p0, mj9_0, mj9x, mj9p0, mj9px;
} s12_b15_t;

static inline void s12_pre_b15_s0(uint32_t B, uint32_t c15p_z, uint32_t dw15b,
                                  uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                                  s12_b15_t *o) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t e13b = (g_p1.E13 >> B) & 1u, e13pb = (g_p1.E13p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t a9b = (g_p1.A9 >> B) & 1u, a9pb = (g_p1.A9p >> B) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> B) & 1u, p14p_0 = (g_p1.P14p_0 >> B) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> B) & 1u, km10p_0 = (g_p1.KM10p_0 >> B) & 1u;

    uint32_t w15p0 = c15p_z ? 0u : (dw15b ^ cw15p);
    o->ncw15p = c15p_z ? 0u : (dw15b ? cw15p : 0u);
    uint32_t e0 = c15b ^ ce12;
    o->e12 = e0;
    o->nce12 = (c15b ^ 1u) & ce12;
    uint32_t ep0, nce12p0;
    if (c15p_z) {
        ep0 = c15pb ^ ce12p;
        nce12p0 = (c15pb ^ 1u) & ce12p;
    } else {
        uint32_t _nce12p1;
        s12_nce12p_pair_opt(w15p0, ce12p, c15pb, &ep0, &nce12p0, &_nce12p1);
    }
    o->e12p = ep0;
    o->nce12p = nce12p0;
    uint32_t _a8_0, _nca8_0, _nca8_1, _a8p_0, _nca8p_0, _nca8p_1;
    s12_nca8_pair_opt(t11b, ca8, e0, &_a8_0, &_nca8_0, &_nca8_1);
    s12_nca8_pair_opt(t11pb, ca8p, ep0, &_a8p_0, &_nca8p_0, &_nca8p_1);
    o->a8 = _a8_0; o->nca8 = _nca8_0;
    o->a8p = _a8p_0; o->nca8p = _nca8p_0;
    o->p14 = p14_0 ^ (ne14b & e0);
    o->p14p = p14p_0 ^ (ne14pb & ep0);
    o->km10s = km10_0 ^ (mj10_x & o->a8);
    o->km10ps = km10p_0 ^ (mj10px & o->a8p);
    o->ch13_0 = e13b & e0;
    o->ch13p0 = e13pb & ep0;
    o->mj9_0 = a9b & o->a8;
    o->mj9p0 = a9pb & o->a8p;
    o->mj9x = a9b ^ o->a8;
    o->mj9px = a9pb ^ o->a8p;
}

/* Lazy s=1 completion: executed ONLY when s=1 survives Pair-Diff b14_chk (gated by p1_tick_s1p). */
static inline void s12_fill_b15_s1(uint32_t B, uint32_t c15p_z, uint32_t dw15b,
                                   uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                                   const s12_b15_t *s0, s12_b15_t *s1) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t e13b = (g_p1.E13 >> B) & 1u, e13pb = (g_p1.E13p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t a9b = (g_p1.A9 >> B) & 1u, a9pb = (g_p1.A9p >> B) & 1u;

    s1->e12 = s0->e12 ^ 1u;
    s1->e12p = s0->e12p ^ 1u;
    s1->a8 = s0->a8 ^ 1u;
    s1->a8p = s0->a8p ^ 1u;
    s1->ncw15p = c15p_z ? 0u : (dw15b ? 1u : cw15p);
    s1->nce12 = s0->nce12 ^ ((c15b ^ ce12) ^ 1u);
    s1->nce12p = s0->nce12p ^ ((c15pb ^ ce12p) ^ 1u);
    s1->nca8 = s0->nca8 ^ (t11b ^ ca8);
    s1->nca8p = s0->nca8p ^ (t11pb ^ ca8p);
    s1->p14 = s0->p14 ^ ne14b;
    s1->p14p = s0->p14p ^ ne14pb;
    s1->km10s = s0->km10s ^ mj10_x;
    s1->km10ps = s0->km10ps ^ mj10px;
    s1->ch13_0 = e13b & s1->e12;
    s1->ch13p0 = e13pb & s1->e12p;
    s1->mj9_0 = a9b & s1->a8;
    s1->mj9p0 = a9pb & s1->a8p;
    s1->mj9x = s0->mj9x ^ 1u;
    s1->mj9px = s0->mj9px ^ 1u;
}

static inline void s12_pre_b15_single(uint32_t B, uint32_t c15p_z, uint32_t dw15b, uint32_t b15,
                                      uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                                      s12_b15_t *o) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t e13b = (g_p1.E13 >> B) & 1u, e13pb = (g_p1.E13p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t a9b = (g_p1.A9 >> B) & 1u, a9pb = (g_p1.A9p >> B) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> B) & 1u, p14p_0 = (g_p1.P14p_0 >> B) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> B) & 1u, km10p_0 = (g_p1.KM10p_0 >> B) & 1u;

    uint32_t w15pb = c15p_z ? b15 : (b15 ^ dw15b ^ cw15p);
    o->ncw15p = c15p_z ? 0u : (dw15b ? (b15 | cw15p) : (b15 & cw15p));
    uint32_t q12 = b15 ^ ce12;
    o->e12 = c15b ^ q12; o->nce12 = (b15 & ce12) | ((c15b ^ 1u) & q12);
    uint32_t q12p = w15pb ^ ce12p;
    o->e12p = c15pb ^ q12p; o->nce12p = (w15pb & ce12p) | ((c15pb ^ 1u) & q12p);
    uint32_t q8 = t11b ^ ca8;
    o->a8 = o->e12 ^ q8; o->nca8 = (t11b & ca8) | ((o->e12 ^ 1u) & q8);
    uint32_t q8p = t11pb ^ ca8p;
    o->a8p = o->e12p ^ q8p; o->nca8p = (t11pb & ca8p) | ((o->e12p ^ 1u) & q8p);
    o->p14 = p14_0 ^ (ne14b & o->e12);
    o->p14p = p14p_0 ^ (ne14pb & o->e12p);
    o->km10s = km10_0 ^ (mj10_x & o->a8);
    o->km10ps = km10p_0 ^ (mj10px & o->a8p);
    o->ch13_0 = e13b & o->e12; o->ch13p0 = e13pb & o->e12p;
    o->mj9_0 = a9b & o->a8; o->mj9x = a9b ^ o->a8;
    o->mj9p0 = a9pb & o->a8p; o->mj9px = a9pb ^ o->a8p;
}

/* Purely branchless Wave-25 Kissat-optimal carry updates (44/44/62 g strict ncw=1) */
static inline void s12_car_p1_c0(uint32_t B, uint32_t c14p_z, uint32_t dw14b,
                                 const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                 uint32_t ch13_0, uint32_t ch13p0, uint32_t mj9_0, uint32_t mj9p0,
                                 uint32_t p1, uint32_t s1v, uint32_t p2,
                                 uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                 uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                 uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                 uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    *ncw14p = c14p_z ? 0u : (dw14b & cw14p);
    *nbe11  = s12_sub3_y0_opt(c14b, s->p14, be11);
    *nbe11p = c14p_z ? s12_sub3_y0_opt(c14pb, s->p14p, be11p) : s12_sub3_dyn_opt(c14pb, s->p14p, t_dw, be11p);
    *nca7   = s12_add4_opt(e11b0, k10b, s->km10s, ca7, a7b0);
    *nca7p  = s12_add4_opt(e11pb0, k10pb, s->km10ps, ca7p, a7pb0);
    *nceq_u = s12_ceq16_opt(dcb, ch13_0, mj9p0, ch13p0, mj9_0, p1, s1v, p2, ceq_u);
}
static inline void s12_car_p1_c1(uint32_t B, uint32_t c14p_z, uint32_t dw14b,
                                 const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                 uint32_t ch13_1, uint32_t ch13p1, uint32_t mj9_1, uint32_t mj9p1,
                                 uint32_t p1, uint32_t s1v, uint32_t p2,
                                 uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                 uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                 uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                 uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    *ncw14p = c14p_z ? 0u : (dw14b | cw14p);
    *nbe11  = s12_sub3_y1_opt(c14b, s->p14, be11);
    *nbe11p = c14p_z ? s12_sub3_y1_opt(c14pb, s->p14p, be11p) : s12_sub3_dyn_opt(c14pb, s->p14p, t_dw ^ 1u, be11p);
    *nca7   = s12_add4_opt(e11b0 ^ 1u, k10b, s->km10s, ca7, a7b0 ^ 1u);
    *nca7p  = s12_add4_opt(e11pb0 ^ 1u, k10pb, s->km10ps, ca7p, a7pb0 ^ 1u);
    *nceq_u = s12_ceq16_opt(dcb, ch13_1, mj9p1, ch13p1, mj9_1, p1, s1v, p2, ceq_u);
}
static inline void s12_car_p1_dyn(uint32_t B, uint32_t c14p_z, uint32_t dw14b, uint32_t b14,
                                  const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0, uint32_t a7b0, uint32_t a7pb0,
                                  uint32_t ch13pz, uint32_t mj9_z, uint32_t p1_0, uint32_t s1v_0,
                                  uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                  uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                  uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                  uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    (void)cw14p;
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    uint32_t ne13b = (g_p1.NE13 >> B) & 1u, ne13pb = (g_p1.NE13p >> B) & 1u;
    uint32_t tdw_y = t_dw ^ b14;
    uint32_t e11 = e11b0 ^ b14, a7 = a7b0 ^ b14;
    uint32_t e11p = e11pb0 ^ b14, a7p = a7pb0 ^ b14;
    uint32_t c1, s1v, c2;
    *ncw14p = c14p_z ? 0u : (dw14b ^ (t_dw & (dw14b ^ b14)));
    *nbe11  = s12_sub3_dyn_opt(c14b, s->p14, b14, be11);
    *nbe11p = c14p_z ? s12_sub3_dyn_opt(c14pb, s->p14p, b14, be11p) : s12_sub3_dyn_opt(c14pb, s->p14p, tdw_y, be11p);
    *nca7   = s12_add4_opt(e11, k10b, s->km10s, ca7, a7);
    *nca7p  = s12_add4_opt(e11p, k10pb, s->km10ps, ca7p, a7p);
    s12_c1_dyn_b14_opt(dcb, p1_0, s1v_0, ne13b, s->mj9px, b14, &c1, &s1v);
    c2 = s12_c2_dyn_b14_opt(ch13pz, mj9_z, ne13pb, s->mj9x, ceq_u & 1u, b14);
    *nceq_u = s12_ceq_comb_opt(c1, c2, s1v, (ceq_u >> 1u) & 1u, (ceq_u >> 2u) & 1u);
}

static void s12_b32_core(uint32_t is_m2, uint32_t w15, uint32_t w14) {
    if (g_p1.u_eq14 >= P1_BDET_EQ14) { g_p1.abort_w15 = 1u; return; }
    g_p1.u_eq14++;
    uint32_t b1 = ((w14 >> 20u) & 1u) ^ 1u;
    uint32_t b0 = ((w14 >> 24u) & 1u) ^ 1u;
    phase1_close_eq14_hit(is_m2, w15, w14, (b0 << 1u) | b1);
}

static void s12_b31_dead_strip(uint32_t is_m2, uint32_t dw15b, uint32_t sv, uint32_t b14f,
                               uint32_t w15, uint32_t w14,
                               uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                               uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)dw15b;
    uint32_t b1_br = ((w14 >> 20u) & 1u) ^ 1u, b0_br = ((w14 >> 24u) & 1u) ^ 1u;
    uint32_t dcb = bool_mux1(b0_br,
        bool_mux1(b1_br, (g_p1.DCONST0 >> 31u) & 1u, (g_p1.DCONST1 >> 31u) & 1u),
        bool_mux1(b1_br, (g_p1.DCONST2 >> 31u) & 1u, (g_p1.DCONST3 >> 31u) & 1u));
    uint32_t dw14b = b0_br; /* DW14B(0..3, 31) = 0,0,1,1 */
    uint32_t t_dw = dw14b ^ cw14p;
    uint32_t c15b = (g_p1.C15 >> 31u) & 1u, c15pb = (g_p1.C15p >> 31u) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> 31u) & 1u, t11pb = (g_p1.T1_11p >> 31u) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> 31u) & 1u, ne14pb = (g_p1.NE14p >> 31u) & 1u;
    uint32_t e13b = (g_p1.E13 >> 31u) & 1u, e13pb = (g_p1.E13p >> 31u) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> 31u) & 1u, mj10px = (g_p1.MJ10p_X >> 31u) & 1u;
    uint32_t a9b = (g_p1.A9 >> 31u) & 1u, a9pb = (g_p1.A9p >> 31u) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> 31u) & 1u, p14p_0 = (g_p1.P14p_0 >> 31u) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> 31u) & 1u, km10p_0 = (g_p1.KM10p_0 >> 31u) & 1u;
    uint32_t ne13b = (g_p1.NE13 >> 31u) & 1u, ne13pb = (g_p1.NE13p >> 31u) & 1u;
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> 31u) & 1u;
    /* DW15_M6[31]=0, DW15_M2[31]=1 */
    uint32_t w15pb = sv ^ is_m2 ^ cw15p;
    uint32_t e12 = c15b ^ sv ^ ce12, e12p = c15pb ^ w15pb ^ ce12p;
    uint32_t a8 = e12 ^ t11b ^ ca8, a8p = e12p ^ t11pb ^ ca8p;
    uint32_t e11b0 = p14_0 ^ (ne14b & e12) ^ (be11 & 1u);
    uint32_t e11pb0 = p14p_0 ^ (ne14pb & e12p) ^ t_dw ^ (be11p & 1u);
    uint32_t a7b0 = e11b0 ^ km10_0 ^ (mj10_x & a8) ^ (ca7 & 1u);
    uint32_t a7pb0 = e11pb0 ^ km10p_0 ^ (mj10px & a8p) ^ (ca7p & 1u);
    uint32_t ch13_z = (e13b & e12) ^ (ne13b & e11b0), ch13pz = (e13pb & e12p) ^ (ne13pb & e11pb0);
    uint32_t mj9_z = (a9b & a8) ^ ((a9b ^ a8) & a7b0), mj9pz = (a9pb & a8p) ^ ((a9pb ^ a8p) & a7pb0);
    uint32_t parf = dcb ^ ch13_z ^ mj9pz ^ ch13pz ^ mj9_z ^ (ceq_u & 1u) ^ (b14f & (lin14_b ^ a8 ^ a8p));
    if (!parf) { s12_b32_core(is_m2, w15 | (sv << 31u), w14 | (b14f << 31u)); }
}
static void s12_m6_b31(uint32_t w15, uint32_t w14,
                       uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                       uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    if (g_p1.abort_w15) { return; }
    p1_tick_hsd();
    uint32_t b0_br = ((w14 >> 24u) & 1u) ^ 1u;
    s12_b31_dead_strip(0u, 0u, ((w15 >> 10u) ^ b0_br) & 1u, (((w14 >> 10u) ^ (w14 >> 27u)) ^ 1u) & 1u,
                       w15, w14, ce12, cw15p, ce12p, ca8, ca8p, be11, cw14p, be11p, ca7, ca7p, ceq_u);
}
static void s12_m2_b31(uint32_t w15, uint32_t w14,
                       uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                       uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    if (g_p1.abort_w15) { return; }
    p1_tick_hsd();
    uint32_t b0_br = ((w14 >> 24u) & 1u) ^ 1u;
    s12_b31_dead_strip(1u, 1u, ((w15 >> 10u) ^ b0_br ^ 1u) & 1u, (((w14 >> 10u) ^ (w14 >> 27u)) ^ 1u) & 1u,
                       w15, w14, ce12, cw15p, ce12p, ca8, ca8p, be11, cw14p, be11p, ca7, ca7p, ceq_u);
}

#define DW14B(br, bit) (((((br)==0)?0x7eabbe80u:((br)==1)?0x7ecbbe80u:((br)==2)?0x80abbe80u:0x80cbbe80u) >> (bit)) & 1u)

/* Note: single abort_w15 check at entry (+1 overshoot on pdyn/s1p per window billed explicitly in ledger).
 * B15_FREE==1 uses Pair-Diff b14_chk + lazy s=1 fill gated by p1_tick_s1p!
 * B==31 skips carry outputs (dead-carry strip). */
#define DEF_S12_LVL_M(PFX, DW15C, IS_M2, B, NEXT, B15_FREE, B15_EXPR, B14_MODE, B14_EXPR, D0, D1, D2, D3, W15_TK) static void s12_##PFX##b##B(uint32_t w15, uint32_t w14,                      uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,                      uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {     if (g_p1.abort_w15) { return; }     p1_tick_##W15_TK();     uint32_t b1_br = ((B) > 20) ? (((w14 >> 20u) & 1u) ^ 1u) : 0u;     uint32_t b0_br = ((B) > 24) ? (((w14 >> 24u) & 1u) ^ 1u) : 0u;     uint32_t dcb = ((B) <= 20) ? ((g_p1.DCONST0 >> (B##u)) & 1u)         : ((B) <= 24) ? bool_mux1(b1_br, (g_p1.DCONST0 >> (B##u)) & 1u, (g_p1.DCONST1 >> (B##u)) & 1u)         : bool_mux1(b0_br,             bool_mux1(b1_br, (g_p1.DCONST0 >> (B##u)) & 1u, (g_p1.DCONST1 >> (B##u)) & 1u),             bool_mux1(b1_br, (g_p1.DCONST2 >> (B##u)) & 1u, (g_p1.DCONST3 >> (B##u)) & 1u));     uint32_t dw14b = (((D0) == (D1)) && ((D0) == (D2)) && ((D0) == (D3))) ? (D0)         : (((D0) == (D2)) && ((D1) == (D3))) ? bool_mux1(b1_br, (D0), (D1))         : (((D0) == (D1)) && ((D2) == (D3))) ? bool_mux1(b0_br, (D0), (D2))         : bool_mux1(b0_br, bool_mux1(b1_br, (D0), (D1)), bool_mux1(b1_br, (D2), (D3)));     uint32_t dw15b = ((DW15C) >> (B##u)) & 1u;     uint32_t c15p_z = ((B) <= 16) ? 1u : 0u, c14p_z = ((B) <= 6) ? 1u : 0u;     uint32_t t_dw = c14p_z ? 0u : (dw14b ^ cw14p);     uint32_t ne13b = (g_p1.NE13 >> (B##u)) & 1u, ne13pb = (g_p1.NE13p >> (B##u)) & 1u;     uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> (B##u)) & 1u;     if (B15_FREE) {         s12_b15_t s0, s1;         s12_pre_b15_s0(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0);         uint32_t e11b0 = s0.p14 ^ (be11 & 1u);         uint32_t e11pb0 = c14p_z ? (s0.p14p ^ (be11p & 1u)) : (s0.p14p ^ t_dw ^ (be11p & 1u));         uint32_t a7b0 = e11b0 ^ s0.km10s ^ (ca7 & 1u);         uint32_t a7pb0 = e11pb0 ^ s0.km10ps ^ (ca7p & 1u);         uint32_t diff_s = ((g_p1.DPAR0 >> (B##u)) & 1u) ^ a7b0 ^ a7pb0                         ^ (((g_p1.DA7 >> (B##u)) & 1u) & s0.a8)                         ^ (((g_p1.DA7P >> (B##u)) & 1u) & s0.a8p);         if ((B14_MODE) == 1) {             uint32_t ch13_1 = s0.ch13_0 ^ (ne13b & (e11b0 ^ 1u));             uint32_t ch13p1 = s0.ch13p0 ^ (ne13pb & (e11pb0 ^ 1u));             uint32_t mj9_1  = s0.mj9_0 ^ (s0.mj9x & (a7b0 ^ 1u));             uint32_t mj9p1  = s0.mj9p0 ^ (s0.mj9px & (a7pb0 ^ 1u));             uint32_t p1 = dcb ^ ch13_1, s1v = p1 ^ mj9p1, p2 = ch13p1 ^ mj9_1;             uint32_t par1_0 = s1v ^ p2 ^ (ceq_u & 1u);             uint32_t par1_1 = par1_0 ^ diff_s;             if (!par1_0) {                 uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                 s12_car_p1_c1(B##u, c14p_z, dw14b, &s0, e11b0, e11pb0, a7b0, a7pb0,                               ch13_1, ch13p1, mj9_1, mj9p1, p1, s1v, p2,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                 NEXT(w15, w14 | (1u << (B##u)), s0.nce12, s0.ncw15p, s0.nce12p,                      s0.nca8, s0.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);             }             if (!par1_1) {                 p1_tick_s1p();                 s12_fill_b15_s1(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &s1);                 uint32_t e11_1 = s1.p14 ^ (be11 & 1u);                 uint32_t e11p_1 = c14p_z ? (s1.p14p ^ (be11p & 1u)) : (s1.p14p ^ t_dw ^ (be11p & 1u));                 uint32_t a7_1 = e11_1 ^ s1.km10s ^ (ca7 & 1u);                 uint32_t a7p_1 = e11p_1 ^ s1.km10ps ^ (ca7p & 1u);                 uint32_t ch13_1b = s1.ch13_0 ^ (ne13b & (e11_1 ^ 1u));                 uint32_t ch13p1b = s1.ch13p0 ^ (ne13pb & (e11p_1 ^ 1u));                 uint32_t mj9_1b  = s1.mj9_0 ^ (s1.mj9x & (a7_1 ^ 1u));                 uint32_t mj9p1b  = s1.mj9p0 ^ (s1.mj9px & (a7p_1 ^ 1u));                 uint32_t p1b = dcb ^ ch13_1b, s1vb = p1b ^ mj9p1b, p2b = ch13p1b ^ mj9_1b;                 uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                 s12_car_p1_c1(B##u, c14p_z, dw14b, &s1, e11_1, e11p_1, a7_1, a7p_1,                               ch13_1b, ch13p1b, mj9_1b, mj9p1b, p1b, s1vb, p2b,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                 NEXT(w15 | (1u << (B##u)), w14 | (1u << (B##u)), s1.nce12, s1.ncw15p, s1.nce12p,                      s1.nca8, s1.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);             }         } else if ((B14_MODE) == 0) {             uint32_t ch13_z = s0.ch13_0 ^ (ne13b & e11b0);             uint32_t ch13pz = s0.ch13p0 ^ (ne13pb & e11pb0);             uint32_t mj9_z  = s0.mj9_0 ^ (s0.mj9x & a7b0);             uint32_t mj9pz  = s0.mj9p0 ^ (s0.mj9px & a7pb0);             uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z;             uint32_t par0_0 = s1v ^ p2 ^ (ceq_u & 1u);             uint32_t par0_1 = par0_0 ^ diff_s;             if (!par0_0) {                 uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                 s12_car_p1_c0(B##u, c14p_z, dw14b, &s0, e11b0, e11pb0, a7b0, a7pb0,                               ch13_z, ch13pz, mj9_z, mj9pz, p1, s1v, p2,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                 NEXT(w15, w14, s0.nce12, s0.ncw15p, s0.nce12p,                      s0.nca8, s0.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);             }             if (!par0_1) {                 p1_tick_s1p();                 s12_fill_b15_s1(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &s1);                 uint32_t e11_1 = s1.p14 ^ (be11 & 1u);                 uint32_t e11p_1 = c14p_z ? (s1.p14p ^ (be11p & 1u)) : (s1.p14p ^ t_dw ^ (be11p & 1u));                 uint32_t a7_1 = e11_1 ^ s1.km10s ^ (ca7 & 1u);                 uint32_t a7p_1 = e11p_1 ^ s1.km10ps ^ (ca7p & 1u);                 uint32_t ch13_zb = s1.ch13_0 ^ (ne13b & e11_1);                 uint32_t ch13pzb = s1.ch13p0 ^ (ne13pb & e11p_1);                 uint32_t mj9_zb  = s1.mj9_0 ^ (s1.mj9x & a7_1);                 uint32_t mj9pzb  = s1.mj9p0 ^ (s1.mj9px & a7p_1);                 uint32_t p1b = dcb ^ ch13_zb, s1vb = p1b ^ mj9pzb, p2b = ch13pzb ^ mj9_zb;                 uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                 s12_car_p1_c0(B##u, c14p_z, dw14b, &s1, e11_1, e11p_1, a7_1, a7p_1,                               ch13_zb, ch13pzb, mj9_zb, mj9pzb, p1b, s1vb, p2b,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                 NEXT(w15 | (1u << (B##u)), w14, s1.nce12, s1.ncw15p, s1.nce12p,                      s1.nca8, s1.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);             }         } else {             /* B14_MODE == 3 (free; lin14(1)==lin14(0) identically!) */             uint32_t ch13_z = s0.ch13_0 ^ (ne13b & e11b0);             uint32_t ch13pz = s0.ch13p0 ^ (ne13pb & e11pb0);             uint32_t mj9_z  = s0.mj9_0 ^ (s0.mj9x & a7b0);             uint32_t mj9pz  = s0.mj9p0 ^ (s0.mj9px & a7pb0);             uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z;             uint32_t par0_0 = s1v ^ p2 ^ (ceq_u & 1u);             uint32_t par0_1 = par0_0 ^ diff_s;             uint32_t lin14  = lin14_b ^ s0.a8 ^ s0.a8p;             if (lin14) {                 p1_tick_pdyn();                 uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                 s12_car_p1_dyn(B##u, c14p_z, dw14b, par0_0, &s0, e11b0, e11pb0, a7b0, a7pb0,                                ch13pz, mj9_z, p1, s1v,                                dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                 NEXT(w15, w14 | (par0_0 << (B##u)), s0.nce12, s0.ncw15p, s0.nce12p,                      s0.nca8, s0.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);             } else if (!par0_0) {                 uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;                 uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;                 s12_car_p1_c0(B##u, c14p_z, dw14b, &s0, e11b0, e11pb0, a7b0, a7pb0,                               ch13_z, ch13pz, mj9_z, mj9pz, p1, s1v, p2,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);                 NEXT(w15, w14, s0.nce12, s0.ncw15p, s0.nce12p,                      s0.nca8, s0.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0);                 uint32_t ch13_1 = ch13_z ^ ne13b, ch13p1 = ch13pz ^ ne13pb;                 uint32_t mj9_1 = mj9_z ^ s0.mj9x, mj9p1 = mj9pz ^ s0.mj9px;                 uint32_t p1_1 = dcb ^ ch13_1, s1v_1 = p1_1 ^ mj9p1, p2_1 = ch13p1 ^ mj9_1;                 s12_car_p1_c1(B##u, c14p_z, dw14b, &s0, e11b0, e11pb0, a7b0, a7pb0,                               ch13_1, ch13p1, mj9_1, mj9p1, p1_1, s1v_1, p2_1,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);                 NEXT(w15, w14 | (1u << (B##u)), s0.nce12, s0.ncw15p, s0.nce12p,                      s0.nca8, s0.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1);             }             if (lin14 || !par0_1) {                 p1_tick_s1p();                 s12_fill_b15_s1(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, &s0, &s1);                 uint32_t e11_1 = s1.p14 ^ (be11 & 1u);                 uint32_t e11p_1 = c14p_z ? (s1.p14p ^ (be11p & 1u)) : (s1.p14p ^ t_dw ^ (be11p & 1u));                 uint32_t a7_1 = e11_1 ^ s1.km10s ^ (ca7 & 1u);                 uint32_t a7p_1 = e11p_1 ^ s1.km10ps ^ (ca7p & 1u);                 uint32_t ch13_zb = s1.ch13_0 ^ (ne13b & e11_1);                 uint32_t ch13pzb = s1.ch13p0 ^ (ne13pb & e11p_1);                 uint32_t mj9_zb  = s1.mj9_0 ^ (s1.mj9x & a7_1);                 uint32_t mj9pzb  = s1.mj9p0 ^ (s1.mj9px & a7p_1);                 if (lin14) {                     p1_tick_pdyn();                     uint32_t p1b = dcb ^ ch13_zb, s1vb = p1b ^ mj9pzb;                     uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                     s12_car_p1_dyn(B##u, c14p_z, dw14b, par0_1, &s1, e11_1, e11p_1, a7_1, a7p_1,                                    ch13pzb, mj9_zb, p1b, s1vb,                                    dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                    &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                     NEXT(w15 | (1u << (B##u)), w14 | (par0_1 << (B##u)), s1.nce12, s1.ncw15p, s1.nce12p,                          s1.nca8, s1.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);                 } else {                     uint32_t p1b = dcb ^ ch13_zb, s1vb = p1b ^ mj9pzb, p2b = ch13pzb ^ mj9_zb;                     uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;                     uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;                     s12_car_p1_c0(B##u, c14p_z, dw14b, &s1, e11_1, e11p_1, a7_1, a7p_1,                                   ch13_zb, ch13pzb, mj9_zb, mj9pzb, p1b, s1vb, p2b,                                   dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                   &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);                     NEXT(w15 | (1u << (B##u)), w14, s1.nce12, s1.ncw15p, s1.nce12p,                          s1.nca8, s1.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0);                     uint32_t ch13_1b = ch13_zb ^ ne13b, ch13p1b = ch13pzb ^ ne13pb;                     uint32_t mj9_1b = mj9_zb ^ s1.mj9x, mj9p1b = mj9pzb ^ s1.mj9px;                     uint32_t p1b1 = dcb ^ ch13_1b, s1vb1 = p1b1 ^ mj9p1b, p2b1 = ch13p1b ^ mj9_1b;                     s12_car_p1_c1(B##u, c14p_z, dw14b, &s1, e11_1, e11p_1, a7_1, a7p_1,                                   ch13_1b, ch13p1b, mj9_1b, mj9p1b, p1b1, s1vb1, p2b1,                                   dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                   &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);                     NEXT(w15 | (1u << (B##u)), w14 | (1u << (B##u)), s1.nce12, s1.ncw15p, s1.nce12p,                          s1.nca8, s1.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1);                 }             }         }     } else {         s12_b15_t ps;         uint32_t sv = (B15_EXPR);         s12_pre_b15_single(B##u, c15p_z, dw15b, sv, ce12, cw15p, ce12p, ca8, ca8p, &ps);         uint32_t e11b0 = ps.p14 ^ (be11 & 1u);         uint32_t e11pb0 = c14p_z ? (ps.p14p ^ (be11p & 1u)) : (ps.p14p ^ t_dw ^ (be11p & 1u));         uint32_t a7b0 = e11b0 ^ ps.km10s ^ (ca7 & 1u);         uint32_t a7pb0 = e11pb0 ^ ps.km10ps ^ (ca7p & 1u);         if ((B14_MODE) == 1) {             uint32_t ch13_1 = ps.ch13_0 ^ (ne13b & (e11b0 ^ 1u));             uint32_t ch13p1 = ps.ch13p0 ^ (ne13pb & (e11pb0 ^ 1u));             uint32_t mj9_1  = ps.mj9_0 ^ (ps.mj9x & (a7b0 ^ 1u));             uint32_t mj9p1  = ps.mj9p0 ^ (ps.mj9px & (a7pb0 ^ 1u));             uint32_t p1 = dcb ^ ch13_1, s1v = p1 ^ mj9p1, p2 = ch13p1 ^ mj9_1;             uint32_t par1 = s1v ^ p2 ^ (ceq_u & 1u);             if (!par1) {                 uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                 s12_car_p1_c1(B##u, c14p_z, dw14b, &ps, e11b0, e11pb0, a7b0, a7pb0,                               ch13_1, ch13p1, mj9_1, mj9p1, p1, s1v, p2,                               dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                               &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                 NEXT(w15 | (sv << (B##u)), w14 | (1u << (B##u)), ps.nce12, ps.ncw15p, ps.nce12p,                      ps.nca8, ps.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);             }         } else {             uint32_t ch13_z = ps.ch13_0 ^ (ne13b & e11b0);             uint32_t ch13pz = ps.ch13p0 ^ (ne13pb & e11pb0);             uint32_t mj9_z  = ps.mj9_0 ^ (ps.mj9x & a7b0);             uint32_t mj9pz  = ps.mj9p0 ^ (ps.mj9px & a7pb0);             uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z;             uint32_t par0 = s1v ^ p2 ^ (ceq_u & 1u);             if ((B14_MODE) == 0) {                 if (!par0) {                     uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                     s12_car_p1_c0(B##u, c14p_z, dw14b, &ps, e11b0, e11pb0, a7b0, a7pb0,                                   ch13_z, ch13pz, mj9_z, mj9pz, p1, s1v, p2,                                   dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                   &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                     NEXT(w15 | (sv << (B##u)), w14, ps.nce12, ps.ncw15p, ps.nce12p,                          ps.nca8, ps.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);                 }             } else if ((B14_MODE) == 2) {                 uint32_t b14f = (B14_EXPR);                 uint32_t parf = par0 ^ (b14f & (lin14_b ^ ps.a8 ^ ps.a8p));                 if (!parf) {                     p1_tick_pdyn();                     uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                     s12_car_p1_dyn(B##u, c14p_z, dw14b, b14f, &ps, e11b0, e11pb0, a7b0, a7pb0,                                    ch13pz, mj9_z, p1, s1v,                                    dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                    &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                     NEXT(w15 | (sv << (B##u)), w14 | (b14f << (B##u)), ps.nce12, ps.ncw15p, ps.nce12p,                          ps.nca8, ps.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);                 }             } else {                 uint32_t lin14 = lin14_b ^ ps.a8 ^ ps.a8p;                 if (lin14) {                     p1_tick_pdyn();                     uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;                     s12_car_p1_dyn(B##u, c14p_z, dw14b, par0, &ps, e11b0, e11pb0, a7b0, a7pb0,                                    ch13pz, mj9_z, p1, s1v,                                    dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                    &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);                     NEXT(w15 | (sv << (B##u)), w14 | (par0 << (B##u)), ps.nce12, ps.ncw15p, ps.nce12p,                          ps.nca8, ps.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq);                 } else if (!par0) {                     uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;                     uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;                     s12_car_p1_c0(B##u, c14p_z, dw14b, &ps, e11b0, e11pb0, a7b0, a7pb0,                                   ch13_z, ch13pz, mj9_z, mj9pz, p1, s1v, p2,                                   dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                   &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);                     NEXT(w15 | (sv << (B##u)), w14, ps.nce12, ps.ncw15p, ps.nce12p,                          ps.nca8, ps.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0);                     uint32_t ch13_1 = ch13_z ^ ne13b, ch13p1 = ch13pz ^ ne13pb;                     uint32_t mj9_1 = mj9_z ^ ps.mj9x, mj9p1 = mj9pz ^ ps.mj9px;                     uint32_t p1_1 = dcb ^ ch13_1, s1v_1 = p1_1 ^ mj9p1, p2_1 = ch13p1 ^ mj9_1;                     s12_car_p1_c1(B##u, c14p_z, dw14b, &ps, e11b0, e11pb0, a7b0, a7pb0,                                   ch13_1, ch13p1, mj9_1, mj9p1, p1_1, s1v_1, p2_1,                                   dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,                                   &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);                     NEXT(w15 | (sv << (B##u)), w14 | (1u << (B##u)), ps.nce12, ps.ncw15p, ps.nce12p,                          ps.nca8, ps.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1);                 }             }         }     } }

/* M6 upper half (B=17..31, DW15_M6 = 0x09fe0000, is_m2 = 0) */
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 30, s12_m6_b31, 1, 0u, 1, 0u, 1u,1u,0u,0u, hpf)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 29, s12_m6_b30, 0, (w15>>8u)&1u, 2, ((w14>>10u)&1u)^1u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 28, s12_m6_b29, 0, ((w15>>13u)&1u)^1u, 3, 0u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 27, s12_m6_b28, 0, 0u, 3, 0u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 26, s12_m6_b27, 0, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0, 0u, 1u,1u,0u,0u, hsf)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 25, s12_m6_b26, 0, 0u, 2, (w14>>10u)&1u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 24, s12_m6_b25, 1, 0u, 3, 0u, 0u,0u,0u,0u, mpd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 23, s12_m6_b24, 0, ((w15>>6u)^b1_br)&1u, 2, ((w14>>12u)&1u)^1u, 1u,1u,1u,1u, msd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 22, s12_m6_b23, 1, 0u, 1, 0u, 0u,1u,0u,1u, mpf)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 21, s12_m6_b22, 0, ((w15>>0u)&1u)^1u, 3, 0u, 1u,0u,1u,0u, msd)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 20, s12_m6_b21, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp1d)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 19, s12_m6_b20, 0, (w15>>10u)&1u, 1, 0u, 1u,1u,1u,1u, ls1f)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 18, s12_m6_b19, 1, 0u, 1, 0u, 0u,0u,0u,0u, lp1f)
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 17, s12_m6_b18, 0, 1u, 3, 0u, 1u,1u,1u,1u, ls1d)

/* M2 upper half (B=17..31, DW15_M2 = 0xf9fe0000, is_m2 = 1) */
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 30, s12_m2_b31, 1, 0u, 1, 0u, 1u,1u,0u,0u, hpf)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 29, s12_m2_b30, 0, (w15>>8u)&1u, 2, ((w14>>10u)&1u)^1u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 28, s12_m2_b29, 0, ((w15>>13u)&1u)^1u, 3, 0u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 27, s12_m2_b28, 0, 1u, 3, 0u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 26, s12_m2_b27, 0, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0, 0u, 1u,1u,0u,0u, hsf)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 25, s12_m2_b26, 0, 0u, 2, (w14>>10u)&1u, 1u,1u,0u,0u, hsd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 24, s12_m2_b25, 1, 0u, 3, 0u, 0u,0u,0u,0u, mpd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 23, s12_m2_b24, 0, ((w15>>6u)^b1_br^1u)&1u, 2, ((w14>>12u)&1u)^1u, 1u,1u,1u,1u, msd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 22, s12_m2_b23, 1, 0u, 1, 0u, 0u,1u,0u,1u, mpf)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 21, s12_m2_b22, 0, ((w15>>0u)&1u)^1u, 3, 0u, 1u,0u,1u,0u, msd)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 20, s12_m2_b21, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp1d)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 19, s12_m2_b20, 0, (w15>>10u)&1u, 1, 0u, 1u,1u,1u,1u, ls1f)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 18, s12_m2_b19, 1, 0u, 1, 0u, 0u,0u,0u,0u, lp1f)
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 17, s12_m2_b18, 0, 1u, 3, 0u, 1u,1u,1u,1u, ls1d)

/* Shared B=16 pair-share fork with Pair-Diff b14_chk + lazy s=1 fill (s==b12^1 -> M6, s==b12 -> M2) */
static void s12_b16(uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    if (g_p1.abort_w15) { return; }
    p1_tick_lp0d();
    uint32_t dcb = (g_p1.DCONST0 >> 16u) & 1u;
    uint32_t t_dw = 1u ^ cw14p;
    uint32_t ne13b = (g_p1.NE13 >> 16u) & 1u, ne13pb = (g_p1.NE13p >> 16u) & 1u;
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> 16u) & 1u;
    uint32_t b12 = (w15 >> 12u) & 1u;
    s12_b15_t s0, s1;
    s12_pre_b15_s0(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, &s0);
    uint32_t e11b0 = s0.p14 ^ (be11 & 1u);
    uint32_t e11pb0 = s0.p14p ^ t_dw ^ (be11p & 1u);
    uint32_t a7b0 = e11b0 ^ s0.km10s ^ (ca7 & 1u);
    uint32_t a7pb0 = e11pb0 ^ s0.km10ps ^ (ca7p & 1u);
    uint32_t ch13_z = s0.ch13_0 ^ (ne13b & e11b0);
    uint32_t ch13pz = s0.ch13p0 ^ (ne13pb & e11pb0);
    uint32_t mj9_z  = s0.mj9_0 ^ (s0.mj9x & a7b0);
    uint32_t mj9pz  = s0.mj9p0 ^ (s0.mj9px & a7pb0);
    uint32_t p1 = dcb ^ ch13_z, s1v = p1 ^ mj9pz, p2 = ch13pz ^ mj9_z;
    uint32_t par0_0 = s1v ^ p2 ^ (ceq_u & 1u);
    uint32_t diff_s = ((g_p1.DPAR0 >> 16u) & 1u) ^ a7b0 ^ a7pb0
                    ^ (((g_p1.DA7 >> 16u) & 1u) & s0.a8)
                    ^ (((g_p1.DA7P >> 16u) & 1u) & s0.a8p);
    uint32_t par0_1 = par0_0 ^ diff_s;
    uint32_t lin14  = lin14_b ^ s0.a8 ^ s0.a8p;
    uint32_t is_m2_s0 = b12 ^ 1u;
    if (lin14) {
        p1_tick_pdyn();
        uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;
        s12_car_p1_dyn(16u, 0u, 1u, par0_0, &s0, e11b0, e11pb0, a7b0, a7pb0,
                       ch13pz, mj9_z, p1, s1v, dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                       &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);
        if (!is_m2_s0) { s12_m6_b17(w15, w14 | (par0_0 << 16u), s0.nce12, s0.ncw15p, s0.nce12p, s0.nca8, s0.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
        else           { s12_m2_b17(w15, w14 | (par0_0 << 16u), s0.nce12, s0.ncw15p, s0.nce12p, s0.nca8, s0.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
    } else if (!par0_0) {
        uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;
        uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;
        s12_car_p1_c0(16u, 0u, 1u, &s0, e11b0, e11pb0, a7b0, a7pb0,
                      ch13_z, ch13pz, mj9_z, mj9pz, p1, s1v, p2,
                      dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                      &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);
        if (!is_m2_s0) { s12_m6_b17(w15, w14, s0.nce12, s0.ncw15p, s0.nce12p, s0.nca8, s0.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
        else           { s12_m2_b17(w15, w14, s0.nce12, s0.ncw15p, s0.nce12p, s0.nca8, s0.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
        uint32_t ch13_1 = ch13_z ^ ne13b, ch13p1 = ch13pz ^ ne13pb;
        uint32_t mj9_1 = mj9_z ^ s0.mj9x, mj9p1 = mj9pz ^ s0.mj9px;
        uint32_t p1_1 = dcb ^ ch13_1, s1v_1 = p1_1 ^ mj9p1, p2_1 = ch13p1 ^ mj9_1;
        s12_car_p1_c1(16u, 0u, 1u, &s0, e11b0, e11pb0, a7b0, a7pb0,
                      ch13_1, ch13p1, mj9_1, mj9p1, p1_1, s1v_1, p2_1,
                      dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                      &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);
        if (!is_m2_s0) { s12_m6_b17(w15, w14 | (1u << 16u), s0.nce12, s0.ncw15p, s0.nce12p, s0.nca8, s0.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
        else           { s12_m2_b17(w15, w14 | (1u << 16u), s0.nce12, s0.ncw15p, s0.nce12p, s0.nca8, s0.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
    }
    if (lin14 || !par0_1) {
        p1_tick_s1p();
        s12_fill_b15_s1(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, &s0, &s1);
        uint32_t e11_1 = s1.p14 ^ (be11 & 1u);
        uint32_t e11p_1 = s1.p14p ^ t_dw ^ (be11p & 1u);
        uint32_t a7_1 = e11_1 ^ s1.km10s ^ (ca7 & 1u);
        uint32_t a7p_1 = e11p_1 ^ s1.km10ps ^ (ca7p & 1u);
        uint32_t ch13_zb = s1.ch13_0 ^ (ne13b & e11_1);
        uint32_t ch13pzb = s1.ch13p0 ^ (ne13pb & e11p_1);
        uint32_t mj9_zb  = s1.mj9_0 ^ (s1.mj9x & a7_1);
        uint32_t mj9pzb  = s1.mj9p0 ^ (s1.mj9px & a7p_1);
        uint32_t is_m2_s1 = b12;
        if (lin14) {
            p1_tick_pdyn();
            uint32_t p1b = dcb ^ ch13_zb, s1vb = p1b ^ mj9pzb;
            uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq;
            s12_car_p1_dyn(16u, 0u, 1u, par0_1, &s1, e11_1, e11p_1, a7_1, a7p_1,
                           ch13pzb, mj9_zb, p1b, s1vb, dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                           &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);
            if (!is_m2_s1) { s12_m6_b17(w15 | (1u << 16u), w14 | (par0_1 << 16u), s1.nce12, s1.ncw15p, s1.nce12p, s1.nca8, s1.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
            else           { s12_m2_b17(w15 | (1u << 16u), w14 | (par0_1 << 16u), s1.nce12, s1.ncw15p, s1.nce12p, s1.nca8, s1.nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
        } else {
            uint32_t p1b = dcb ^ ch13_zb, s1vb = p1b ^ mj9pzb, p2b = ch13pzb ^ mj9_zb;
            uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;
            uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;
            s12_car_p1_c0(16u, 0u, 1u, &s1, e11_1, e11p_1, a7_1, a7p_1,
                          ch13_zb, ch13pzb, mj9_zb, mj9pzb, p1b, s1vb, p2b,
                          dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                          &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);
            if (!is_m2_s1) { s12_m6_b17(w15 | (1u << 16u), w14, s1.nce12, s1.ncw15p, s1.nce12p, s1.nca8, s1.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
            else           { s12_m2_b17(w15 | (1u << 16u), w14, s1.nce12, s1.ncw15p, s1.nce12p, s1.nca8, s1.nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
            uint32_t ch13_1b = ch13_zb ^ ne13b, ch13p1b = ch13pzb ^ ne13pb;
            uint32_t mj9_1b = mj9_zb ^ s1.mj9x, mj9p1b = mj9pzb ^ s1.mj9px;
            uint32_t p1b1 = dcb ^ ch13_1b, s1vb1 = p1b1 ^ mj9p1b, p2b1 = ch13p1b ^ mj9_1b;
            s12_car_p1_c1(16u, 0u, 1u, &s1, e11_1, e11p_1, a7_1, a7p_1,
                          ch13_1b, ch13p1b, mj9_1b, mj9p1b, p1b1, s1vb1, p2b1,
                          dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                          &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);
            if (!is_m2_s1) { s12_m6_b17(w15 | (1u << 16u), w14 | (1u << 16u), s1.nce12, s1.ncw15p, s1.nce12p, s1.nca8, s1.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
            else           { s12_m2_b17(w15 | (1u << 16u), w14 | (1u << 16u), s1.nce12, s1.ncw15p, s1.nce12p, s1.nca8, s1.nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
        }
    }
}

/* Shared lower half (B=0..15, DW15_M6 == DW15_M2 on bits 0..27) */
DEF_S12_LVL_M(, DW15_M6, 0u, 15, s12_b16, 1, 0u, 1, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 14, s12_b15, 0, ((w15>>10u)&1u)^1u, 0, 0u, 0u,0u,0u,0u, ls0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 13, s12_b14, 1, 0u, 3, 0u, 1u,1u,1u,1u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 12, s12_b13, 1, 0u, 3, 0u, 1u,1u,1u,1u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 11, s12_b12, 1, 0u, 0, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 10, s12_b11, 1, 0u, 3, 0u, 1u,1u,1u,1u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 9, s12_b10, 1, 0u, 1, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 8, s12_b9, 1, 0u, 0, 0u, 0u,0u,0u,0u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 7, s12_b8, 1, 0u, 1, 0u, 1u,1u,1u,1u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 6, s12_b7, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 5, s12_b6, 1, 0u, 0, 0u, 0u,0u,0u,0u, lp0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 4, s12_b5, 0, ((w15>>0u)&1u)^1u, 0, 0u, 0u,0u,0u,0u, ls0f)
DEF_S12_LVL_M(, DW15_M6, 0u, 3, s12_b4, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 2, s12_b3, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 1, s12_b2, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0d)
DEF_S12_LVL_M(, DW15_M6, 0u, 0, s12_b1, 1, 0u, 3, 0u, 0u,0u,0u,0u, lp0d)

/* ===================== Phase 1: Outer Setup & Window Loop ================ */
static void phase1_run_outer(void) {
    if (g_p1.abort_w15) { return; }
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) { return; }

    independent_uniform_random256(g_rnd);
    /* D3: fixed-address scalar reads of g_rnd[0..5] (0 g per ADDRESSED_MEMORY.md) */
    uint32_t a16  = (g_rnd[0] & ~(B7_CXA | B7_C0M)) | (B7_CXA | B7_C0V);
    uint32_t db   = g_rnd[1] & ~B7_MA19;
    uint32_t al15 = db | B7_A1_19, ar15 = db | B7_A2_19;
    uint32_t gb   = g_rnd[2] & ~(B7_ME20 | B7_C2M);
    uint32_t el16 = gb | (B7_E1_20 | B7_C2V), er16 = gb | (B7_E2_20 | B7_C2V);
    uint32_t hb   = g_rnd[3] & ~B7_ME19;
    uint32_t el15 = hb | B7_ME19, er15 = hb;
    uint32_t er14 = g_rnd[4] | B7_C4V, el14 = bool_add32_const(er14, B7_DE18, 9u);
    uint32_t al14 = g_rnd[5], ar14 = al14 ^ DW17_CONST;

    /* Prefolded K+RW + shared S0(a16) */
    uint32_t s0a16 = S0(a16);
    uint32_t t1_17  = bool_add32_const(0u - (s0a16 + maj32(a16, al15, al14)), B7_A18_CONST, 6u);
    uint32_t t1_17p = bool_add32_const(0u - (s0a16 + maj32(a16, ar15, ar14)), B7_A18_CONST, 6u);
    uint32_t d17  = bool_add32_const(0u - t1_17,  B7_E18_CONST, 1u);
    uint32_t d17p = bool_add32_const(0u - t1_17p, B7_E18_CONST, 1u);
    uint32_t h17  = t1_17  - S1(el16) - ch32(el16, el15, el14) - B7_K17_W17;
    uint32_t h17p = t1_17p - S1(er16) - ch32(er16, er15, er14) - B7_K17_W17P;
    uint32_t d16, h16, d16p, h16p;
    step_bwd_s(a16, al15, al14, d17,  el16, el15, el14, h17,  B7_K16_W16,  &d16,  &h16);
    step_bwd_s(a16, ar15, ar14, d17p, er16, er15, er14, h17p, B7_K16_W16P, &d16p, &h16p);

    uint32_t A16=al15, A15=al14, A14=d17,  A13=d16,  E16=el15, E15=el14, E14=h17,  E13=h16;
    uint32_t A16p=ar15,A15p=ar14,A14p=d17p,A13p=d16p,E16p=er15,E15p=er14,E14p=h17p,E13p=h16p;
    g_p1.E14=E14; g_p1.E13=E13; g_p1.E14p=E14p; g_p1.E13p=E13p;

    uint32_t T1_15  = A16  - (S0(A15)  + maj32(A15,  A14,  A13));
    uint32_t T1_15p = A16p - (S0(A15p) + maj32(A15p, A14p, A13p));
    uint32_t A12 = E16 - T1_15, A12p = E16p - T1_15p;
    g_p1.A12 = A12; g_p1.A12p = A12p;
    g_p1.C15  = bool_add32_const(T1_15  - S1(E15)  - ch32(E15,  E14,  E13),  0u - SHA256_K[15], 2u);
    g_p1.C15p = bool_add32_const(T1_15p - S1(E15p) - ch32(E15p, E14p, E13p), 0u - SHA256_K[15], 2u);
    uint32_t T1_14  = A15  - (S0(A14)  + maj32(A14,  A13,  A12));
    uint32_t T1_14p = A15p - (S0(A14p) + maj32(A14p, A13p, A12p));
    uint32_t A11 = E15 - T1_14, A11p = E15p - T1_14p;
    g_p1.A11 = A11; g_p1.A11p = A11p;
    g_p1.C14  = bool_add32_const(T1_14  - S1(E14),  0u - SHA256_K[14], 0u);
    g_p1.C14p = bool_add32_const(T1_14p - S1(E14p), 0u - SHA256_K[14], 0u);
    uint32_t T1_13  = A14  - (S0(A13)  + maj32(A13,  A12,  A11));
    uint32_t T1_13p = A14p - (S0(A13p) + maj32(A13p, A12p, A11p));
    uint32_t A10 = E14 - T1_13, A10p = E14p - T1_13p;
    g_p1.T1_13 = T1_13; g_p1.T1_13p = T1_13p;
    g_p1.C13_base  = bool_add32_const(T1_13  - S1(E13),  0u - SHA256_K[13], 1u);
    g_p1.C13p_base = bool_add32_const(T1_13p - S1(E13p), 0u - SHA256_K[13], 1u);
    uint32_t dC13 = bool_add32_const((T1_13p - S1(E13p)) - (T1_13 - S1(E13)), 0u - DW13_CONST, 1u);
    uint32_t s0a10 = S0(A10), s0a10p = S0(A10p);
    uint32_t T1_12  = A13  - (S0(A12)  + maj32(A12,  A11,  A10));
    uint32_t T1_12p = A13p - (S0(A12p) + maj32(A12p, A11p, A10p));
    uint32_t A9 = E13 - T1_12, A9p = E13p - T1_12p;
    uint32_t s0a9 = S0(A9), s0a9p = S0(A9p);
    g_p1.T1_12 = T1_12; g_p1.T1_12p = T1_12p;
    g_p1.T1_11  = A12  - (S0(A11)  + maj32(A11,  A10,  A9));
    g_p1.T1_11p = A12p - (S0(A11p) + maj32(A11p, A10p, A9p));
    g_p1.K10  = s0a10  - A11;
    g_p1.K10p = s0a10p - A11p;
    uint32_t dK9 = (s0a9p - A10p) - (s0a9 - A10);
    uint32_t base_dc = dC13 + dK9;
    g_p1.DCONST0 = bool_add32_const(base_dc, 0u - 0x81544180u, 7u);
    g_p1.DCONST1 = bool_add32_const(base_dc, 0u - 0x81344180u, 7u);
    g_p1.DCONST2 = bool_add32_const(base_dc, 0u - 0x7f544180u, 7u);
    g_p1.DCONST3 = bool_add32_const(base_dc, 0u - 0x7f344180u, 7u);
    g_p1.A10 = A10; g_p1.A10p = A10p; g_p1.A9 = A9; g_p1.A9p = A9p;
    g_p1.CH14_0 = E14 & E13; g_p1.CH14p_0 = E14p & E13p;
    g_p1.NE14 = ~E14; g_p1.NE14p = ~E14p; g_p1.NE13 = ~E13; g_p1.NE13p = ~E13p;
    g_p1.MJ10_0 = A10 & A9; g_p1.MJ10_X = A10 ^ A9;
    g_p1.MJ10p_0 = A10p & A9p; g_p1.MJ10p_X = A10p ^ A9p;
    g_p1.P14_0 = g_p1.C14 ^ g_p1.CH14_0; g_p1.P14p_0 = g_p1.C14p ^ g_p1.CH14p_0;
    g_p1.KM10_0 = g_p1.K10 ^ g_p1.MJ10_0; g_p1.KM10p_0 = g_p1.K10p ^ g_p1.MJ10p_0;
    g_p1.NE13_DA9_XOR = g_p1.NE13 ^ g_p1.NE13p ^ A9 ^ A9p;
    /* Pair-Diff outer constants (DA7, DA7P, DPAR0) */
    uint32_t da7  = g_p1.NE14  ^ g_p1.MJ10_X;
    uint32_t da7p = g_p1.NE14p ^ g_p1.MJ10p_X;
    g_p1.DA7  = da7;
    g_p1.DA7P = da7p;
    g_p1.DPAR0 = (E13  ^ (g_p1.NE13  & g_p1.NE14))
               ^ (E13p ^ (g_p1.NE13p & g_p1.NE14p))
               ^ (A9   ^ da7  ^ (A9  & da7))
               ^ (A9p  ^ da7p ^ (A9p & da7p));
    g_p1.KA6_K7  = bool_subW(A10, s0a9, 7u);
    g_p1.KA6p_K7 = bool_subW(A10p, s0a9p, 7u);
    /* DW12_REF & 127u == 0u! */
    g_p1.OUT_K7  = bool_subW(bool_addW(T1_12p, A9, 7u), bool_addW(T1_12, A9p, 7u), 7u);

    g_p1.u_eq14 = 0u;
    s12_b0(0u, 0u, 0u,0u,0u,0u,0u, 0u,0u,0u,0u,0u, 2u);
    g_p1.c_eq14 += (uint64_t)g_p1.u_eq14;
}

static void phase1_build_cores_r41(void) {
    uint64_t wh, wl, out;
    for (wh = 0ULL; wh < R41_P1_G_WIN_HI; wh++) {
        for (wl = 0ULL; wl < R41_P1_G_WIN_LO; wl++) {
            r41_tick_reset(&g_p1.t_lp0f); r41_tick_reset(&g_p1.t_lp0d); r41_tick_reset(&g_p1.t_ls0f);
            r41_tick_reset(&g_p1.t_lp1f); r41_tick_reset(&g_p1.t_lp1d);
            r41_tick_reset(&g_p1.t_ls1f); r41_tick_reset(&g_p1.t_ls1d);
            r41_tick_reset(&g_p1.t_mpf);  r41_tick_reset(&g_p1.t_mpd);  r41_tick_reset(&g_p1.t_msd);
            r41_tick_reset(&g_p1.t_hpf);  r41_tick_reset(&g_p1.t_hsf);  r41_tick_reset(&g_p1.t_hsd);
            r41_tick64_reset(&g_p1.t_pdyn); r41_tick_reset(&g_p1.t_s1p);
            g_p1.abort_w15 = 0u; g_p1.abort_f13 = 0u;
            g_p1.c_eq14 = 0ULL;
            g_p1.c_f13_mid18 = 0ULL; g_p1.c_f13_lo11_pass = 0ULL; g_p1.c_f13_hi32 = 0ULL;
            g_p1.c_w13 = 0u; g_p1.c_w12 = 0u; g_p1.c_c1 = 0u;
            g_p1.c_rch_nodes = 0ULL;
            if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { g_p1.abort_w15 = 1u; g_p1.abort_f13 = 1u; }
            for (out = 0ULL; out < R41_P1_WIN_OUTERS; out++) {
                phase1_run_outer();
            }
        }
    }
    phase1_sort_cores_r9h();
}

/* ===================== Phase 2: v10_b0 (t=4, c1=0) + Batcher(4096,4096) == */
/* Straight-line branchless ROM-free GF(2) inverse of sigma0 (0 loops, 0 variable shifts). */
static uint32_t s0_inv(uint32_t y) {
    uint32_t x = 0u, b, m;
    b = y & 1u; m = 0u - b; x ^= m & 0x185744e9u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x30ae89d2u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x615d13a4u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xdaed63a1u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x9cd03a8eu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x08fdcc39u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x11fb9872u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x23f730e4u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x5fb92521u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xbf724a42u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x57ee6948u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xafdcd290u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x76b358ecu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xf531f531u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xc36917aeu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xb78f9679u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4615d13eu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x947ce695u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x19a4740fu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x2b1facf7u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4e681d07u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x84877ee7u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x385344ebu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x70a689d6u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xf91a5745u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xc36917afu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0xb78f967bu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4615d13au; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x8c2ba274u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x290afdcdu; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x4a42bf73u; y >>= 1u;
    b = y & 1u; m = 0u - b; x ^= m & 0x94857ee6u;
    return x;
}

static void v10_init_b0_c1z(uint32_t c0, uint32_t c2, uint32_t c3_lo, uint32_t out_w[16]) {
    out_w[10] = c3_lo; out_w[11] = c0; out_w[12] = s0_inv(0u - c0);
    out_w[13] = c2; out_w[14] = 0x80000000u; out_w[15] = 0u;
    out_w[9] = 0u - s0(out_w[10]); out_w[8] = 0u - s0(out_w[9]);
    out_w[7] = 0u - s0(out_w[8]);  out_w[6] = 0u - s0(out_w[7]);
    out_w[5] = 0u - out_w[14] - s0(out_w[6]);
    out_w[4] = 0u - out_w[13] - s0(out_w[5]);
    out_w[3] = 0u - out_w[12] - s0(out_w[4]);
    out_w[2] = 0u - out_w[11] - s0(out_w[3]);
    out_w[1] = 0u - out_w[10] - s0(out_w[2]);
    out_w[0] = 0u - s1(out_w[14]) - out_w[9] - s0(out_w[1]);
}
static inline void v10_lin_of(uint32_t x, lin15_t *o) {
    uint32_t w17 = s1(x), w19 = s1(w17), w21 = s1(w19), w23 = s1(w21);
    uint32_t w24 = w17 << 1u, w25 = s1(w23), w27 = s1(w25);
    o->w17 = w17; o->w19 = w19; o->w21 = w21; o->w23 = w23; o->w25 = w25;
    o->s1w24 = s1(w24); o->s1w25 = s1(w25); o->s1w27 = s1(w27);
    o->s0w15 = s0(x); o->s0w17 = s0(w17); o->s0w19 = s0(w19);
    o->s0w21 = s0(w21); o->s0w23 = s0(w23); o->s0w24 = s0(w24); o->s0w25 = s0(w25);
}
static inline void v10_lin_xor(lin15_t *a, const lin15_t *b) {
    a->w17 ^= b->w17; a->w19 ^= b->w19; a->w21 ^= b->w21; a->w23 ^= b->w23; a->w25 ^= b->w25;
    a->s1w24 ^= b->s1w24; a->s1w25 ^= b->s1w25; a->s1w27 ^= b->s1w27;
    a->s0w15 ^= b->s0w15; a->s0w17 ^= b->s0w17; a->s0w19 ^= b->s0w19;
    a->s0w21 ^= b->s0w21; a->s0w23 ^= b->s0w23; a->s0w24 ^= b->s0w24; a->s0w25 ^= b->s0w25;
}
static void v10_hoist_batch(const uint32_t b0[16], uint32_t batch_off, v10_bh_t *bh) {
    uint32_t a=SHA256_IV[0], b=SHA256_IV[1], c=SHA256_IV[2], d=SHA256_IV[3];
    uint32_t e=SHA256_IV[4], f=SHA256_IV[5], g=SHA256_IV[6], h=SHA256_IV[7], r;
    for (r = 0u; r < 15u; r++) {
        uint32_t t1 = h + S1(e) + ch32(e, f, g) + SHA256_K[r] + b0[r];
        uint32_t t2 = S0(a) + maj32(a, b, c);
        h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    }
    bh->a15=a; bh->b15=b; bh->c15=c; bh->e15=e; bh->f15=f; bh->g15=g;
    bh->ef15_x = e ^ f;
    bh->ab15_x = a ^ b;
    uint32_t t1_15 = h + S1(e) + ch32(e, f, g) + SHA256_K[15];
    uint32_t t2_15 = S0(a) + maj32(a, b, c);
    bh->e16_b0 = d + t1_15 + batch_off;
    bh->a16_b0 = t1_15 + t2_15 + batch_off;
    bh->c_r16 = g + SHA256_K[16];
    bh->c_r17 = f + SHA256_K[17];
    bh->c_r18 = e + SHA256_K[18];
    bh->c26 = s0(b0[11]) + b0[10];
    bh->c28 = s0(b0[13]) + b0[12];
    bh->c29 = s0(b0[14]) + b0[13];
    v10_lin_of(batch_off, &bh->lin_batch);
}
static void v10_hoist_sub4(const v10_bh_t *bh, uint32_t batch_off, uint32_t bl20, v10_sh_t *sh) {
    sh->w15_0 = batch_off | bl20;
    sh->a16_0 = bh->a16_b0 + bl20;
    sh->e16_0 = bh->e16_b0 + bl20;
    sh->xab16_lo = (sh->a16_0 ^ bh->a15) & 0x0fffffffu;
    sh->xef16_lo = (sh->e16_0 ^ bh->e15) & 0x0fffffffu;
    sh->lin0 = bh->lin_batch;
    lin15_t ls; v10_lin_of(bl20, &ls); v10_lin_xor(&sh->lin0, &ls);
    sh->c_r17_h = bh->c_r17 + (sh->lin0.w17 & ~M4_W17);
    sh->c_r18_h = bh->c_r18;
    sh->c_r19_h = sh->e16_0 + SHA256_K[19] + (sh->lin0.w19 & ~M4_W19);
    sh->c_r22_h = SHA256_K[22] + sh->w15_0;
    sh->c26_h = bh->c26 + (sh->lin0.s1w24 & ~M4_S1W24) + (sh->lin0.w19 & ~M4_W19);
    sh->c28_h = bh->c28 + (sh->lin0.w21 & ~M4_W21);
    sh->c29_h = bh->c29 + sh->w15_0 + (sh->lin0.s1w27 & ~M4_S1W27);
    sh->c30_h = 0x80000000u + (sh->lin0.w23 & ~M4_W23) + (sh->lin0.s0w15 & ~M4_S0W15);
    sh->c31_h = sh->w15_0 + ((sh->lin0.w17 << 1u) & ~M4_W24);
}
static uint32_t v10_eval_lo21(const v10_bh_t *bh, const v10_sh_t *sh, const lin15_t *lq, uint32_t qhi) {
    uint32_t a16 = sh->a16_0 + qhi, e16 = sh->e16_0 + qhi;
    uint32_t xab = sh->xab16_lo | ((a16 ^ bh->a15) & M4_QHI);
    uint32_t xef = sh->xef16_lo | ((e16 ^ bh->e15) & M4_QHI);
    uint32_t t1_16 = bh->c_r16 + S1(e16) + (bh->f15 ^ (e16 & bh->ef15_x));
    uint32_t a = t1_16 + S0(a16) + (bh->a15 ^ ((a16 ^ bh->a15) & bh->ab15_x));
    uint32_t b = a16, c = bh->a15, d = bh->b15;
    uint32_t e = bh->c15 + t1_16, f = e16, g = bh->e15, h = bh->f15;
    uint32_t w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
    uint32_t _xn, _t1, _t2;
    #define RNDS(T1V) do { _xn = a^b; _t2 = S0(a)+((_xn&xab)^b); xab=_xn; h=g;g=f;f=e;e=d+(T1V);d=c;c=b;b=a;a=(T1V)+_t2; } while (0)
    #define RNDC(WX, KV, TZ) do { _t1 = (h+bool_add32_const((WX),(KV),(TZ)))+S1(e)+ch32(e,f,g); RNDS(_t1); } while (0)
    _t1 = sh->c_r17_h + (w17 & M4_W17) + S1(e) + (g ^ (e & xef)); RNDS(_t1);
    _t1 = sh->c_r18_h + S1(e) + ch32(e,f,g); RNDS(_t1);
    _t1 = sh->c_r19_h + qhi + (w19 & M4_W19) + S1(e) + ch32(e,f,g); RNDS(_t1);
    _t1 = bool_add32_const(h, 0x2de92c6fu, 0u) + S1(e) + ch32(e,f,g); RNDS(_t1);
    RNDC(w21, 0x4a7484aau, 1u);
    _t1 = h + sh->c_r22_h + qhi + S1(e) + ch32(e,f,g); RNDS(_t1);
    RNDC(w23, 0x76f988dau, 1u);
    RNDC(w24, 0x983e5152u, 1u);
    RNDC(w25, 0xa831c66du, 0u);
    uint32_t w26 = sh->c26_h + (lq->s1w24 & M4_S1W24) + (w19 & M4_W19); RNDC(w26, 0xb00327c8u, 3u);
    uint32_t w27 = lq->s1w25; RNDC(w27, 0xbf597fc7u, 0u);
    uint32_t w28 = s1(w26) + sh->c28_h + (w21 & M4_W21); RNDC(w28, 0xc6e00bf3u, 0u);
    uint32_t w29 = sh->c29_h + qhi + (lq->s1w27 & M4_S1W27); RNDC(w29, 0xd5a79147u, 0u);
    uint32_t w30 = s1(w28) + sh->c30_h + (w23 & M4_W23) + (lq->s0w15 & M4_S0W15); RNDC(w30, 0x06ca6351u, 0u);
    uint32_t w31 = s1(w29) + sh->c31_h + ((w24 & M4_W24) | qhi); RNDC(w31, 0x14292967u, 0u);
    uint32_t w32 = s1(w30) + w25 + lq->s0w17; RNDC(w32, 0x27b70a85u, 0u);
    uint32_t w33 = s1(w31) + w26 + w17;       RNDC(w33, 0x2e1b2138u, 3u);
    uint32_t w34 = s1(w32) + w27 + lq->s0w19; RNDC(w34, 0x4d2c6dfcu, 2u);
    uint32_t w35 = s1(w33) + w28 + w19;       RNDC(w35, 0x53380d13u, 0u);
    uint32_t w36 = s1(w34) + w29 + lq->s0w21; RNDC(w36, 0x650a7354u, 2u);
    uint32_t w37 = s1(w35) + w30 + w21 + lq->s0w15; RNDC(w37, 0x766a0abbu, 0u);
    uint32_t w38 = s1(w36) + w31 + lq->s0w23 + (sh->w15_0 | qhi);
    _t1 = h + bool_add32_const(w38, 0x81c2c92eu, 1u) + S1(e) + ch32(e,f,g); RNDS(_t1);
    uint32_t w39 = s1(w37) + w32 + w23;
    _t1 = h + bool_add32_const(lq->s0w24, 0x92722c85u, 0u) + w39 + S1(e) + ch32(e,f,g);
    _t2 = S0(a) + maj32(a, b, c);
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2;
    #undef RNDC
    #undef RNDS
    return bool_r40_a0_lo21_folded(a, b, c, e, f, g, h, w38, w33, lq->s0w25, w24);
}

static uint32_t phase2_verify_match(uint32_t ci, uint32_t w15_b0, uint32_t *cmatch_io, uint32_t *cf5_io) {
    g_b0_w[15] = w15_b0;
    sha256_compress41(SHA256_IV, g_b0_w, g_cv1);
    uint32_t a0 = g_cv1[0], b0 = g_cv1[1], c0 = g_cv1[2], d0 = g_cv1[3];
    uint32_t e0 = g_cv1[4], f0 = g_cv1[5], g0 = g_cv1[6], h0 = g_cv1[7];
    if ((uint16_t)((a0 - K40_PLUS_IV0) >> 21u) != g_c_a0_hi11[ci]) { return 0u; }
    if (*cmatch_io >= P2_CAP_MATCH_MACRO) { return 0u; }
    (*cmatch_io)++;
    if (a0 != g_c_a0[ci]) { return 0u; }

    uint32_t a7 = g_c_s7_a7[ci], a6 = g_c_s7_a6[ci], a5 = g_c_s7_a5[ci], a4 = g_c_s7_a4[ci];
    uint32_t e7 = g_c_s7_e7[ci], e6 = g_c_s7_e6[ci], e5 = g_c_s7_e5[ci], e4 = g_c_s7_e4[ci];
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = g_c_a1[ci];
    uint32_t e3 = a3 + b0 - (S0(a2) + maj32(a2, a1, a0));
    uint32_t e2 = a2 + c0 - (S0(a1) + maj32(a1, a0, b0));
    uint32_t e1 = a1 + d0 - (S0(a0) + maj32(a0, b0, c0));
    uint32_t w6 = t1_6 - S1(e6) - ch32(e6, e5, e4) - SHA256_K[6] - e3;
    uint32_t w5 = t1_5 - S1(e5) - ch32(e5, e4, e3) - SHA256_K[5] - e2;
    uint32_t br_tag = g_c_br[ci];
    uint32_t br = br_tag & 3u, is_m2 = (br_tag >> 2u) & 1u;
    uint32_t dw15 = DW15_M6 | ((0u - is_m2) & DW15_M2_XOR_MASK);
    uint32_t db = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db, d5 = 0u - d14;
    if ((uint32_t)(s0(w5 + d5) - s0(w5)) != (0u - DW13_CONST)) { return 0u; }
    if (*cf5_io >= P2_CAP_F5_MACRO) { return 0u; }
    (*cf5_io)++;

    uint32_t w4 = (e5 - a1) - e1 - S1(e4) - ch32(e4, e3, e2) - SHA256_K[4];
    uint32_t w3 = (e4 - a0) - e0 - S1(e3) - ch32(e3, e2, e1) - SHA256_K[3];
    uint32_t w2 = (e3 - b0) - f0 - S1(e2) - ch32(e2, e1, e0) - SHA256_K[2];
    uint32_t w1 = (e2 - c0) - g0 - S1(e1) - ch32(e1, e0, f0) - SHA256_K[1];
    uint32_t w0 = (e1 - d0) - h0 - S1(e0) - ch32(e0, f0, g0) - SHA256_K[0];

    g_m1_w[0]=w0; g_m1_w[1]=w1; g_m1_w[2]=w2; g_m1_w[3]=w3; g_m1_w[4]=w4; g_m1_w[5]=w5; g_m1_w[6]=w6;
    g_m1_w[7]=g_c_w7[ci]; g_m1_w[8]=g_c_w8[ci]; g_m1_w[9]=g_c_w9[ci]; g_m1_w[10]=g_c_w10[ci];
    g_m1_w[11]=g_c_w11[ci]; g_m1_w[12]=g_c_w12[ci]; g_m1_w[13]=g_c_w13[ci]; g_m1_w[14]=g_c_w14[ci]; g_m1_w[15]=g_c_w15[ci];

    g_m1p_w[0]=w0; g_m1p_w[1]=w1; g_m1p_w[2]=w2; g_m1p_w[3]=w3; g_m1p_w[4]=w4; g_m1p_w[5]=w5+d5; g_m1p_w[6]=w6;
    g_m1p_w[7]=g_m1_w[7]+g_c_dw7[ci]; g_m1p_w[8]=g_m1_w[8]+g_c_dw8[ci];
    g_m1p_w[9]=g_m1_w[9]+g_c_dw9[ci]; g_m1p_w[10]=g_m1_w[10]+g_c_dw10[ci];
    g_m1p_w[11]=g_m1_w[11]+g_c_dw11[ci]; g_m1p_w[12]=g_m1_w[12]+g_c_dw12[ci];
    g_m1p_w[13]=g_m1_w[13]+DW13_CONST; g_m1p_w[14]=g_m1_w[14]+d14;
    g_m1p_w[15]=g_m1_w[15]+dw15;

    sha256_complete_2blk_r41(g_b0_w, g_m1_w,  g_dig0);
    sha256_complete_2blk_r41(g_b0_w, g_m1p_w, g_dig1);
    uint32_t diff_d = (g_dig0[0]^g_dig1[0]) | (g_dig0[1]^g_dig1[1]) | (g_dig0[2]^g_dig1[2]) | (g_dig0[3]^g_dig1[3])
                    | (g_dig0[4]^g_dig1[4]) | (g_dig0[5]^g_dig1[5]) | (g_dig0[6]^g_dig1[6]) | (g_dig0[7]^g_dig1[7]);
    if (diff_d != 0u) { return 0u; }

    uint32_t i;
    for (i = 0u; i < 16u; i++) {
        store_be32(&g_r41_out_m0[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m0[64u + i * 4u], g_m1_w[i]);
        store_be32(&g_r41_out_m1[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m1[64u + i * 4u], g_m1p_w[i]);
    }
    return 1u;
}

static uint32_t phase2_run_batch(uint32_t batch_off, const v10_bh_t *bh,
                                 uint32_t *cfp_io, uint32_t *cmatch_io, uint32_t *cf5_io) {
    v10_sh_t sh;
    uint32_t bl, qi, prev_q, i, o;
    for (bl = 0u; bl < 256u; bl++) {
        uint32_t bl20 = bl << 20u;
        v10_hoist_sub4(bh, batch_off, bl20, &sh);
        lin15_t lq = sh.lin0;
        prev_q = 0u;
        for (qi = 0u; qi < 16u; qi++) {
            /* Gray-code sweep: single compile-time basis XOR per draw, zero ROM read */
            uint32_t q = qi ^ (qi >> 1u);
            uint32_t diff = q ^ prev_q;
            if (diff == 1u)      { lq.w17 ^= 0x00040a00u; lq.w19 ^= 0x84400100u; lq.w21 ^= 0x008142a8u; lq.w23 ^= 0x89012000u; lq.w25 ^= 0xb42215e8u; lq.s1w24 ^= 0x08800200u; lq.s1w25 ^= 0x48644410u; lq.s1w27 ^= 0xaa98342fu; lq.s0w15 ^= 0x02200400u; lq.s0w17 ^= 0x02808955u; lq.s0w19 ^= 0x11c0a132u; lq.s0w21 ^= 0x00bb2af0u; lq.s0w23 ^= 0x58320400u; lq.s0w24 ^= 0x050112aau; lq.s0w25 ^= 0x42962b9eu; }
            else if (diff == 2u) { lq.w17 ^= 0x00081400u; lq.w19 ^= 0x08800200u; lq.w21 ^= 0x01422550u; lq.w23 ^= 0x56025000u; lq.w25 ^= 0x6215a155u; lq.s1w24 ^= 0x11000400u; lq.s1w25 ^= 0x64989820u; lq.s1w27 ^= 0x5f0d18f9u; lq.s0w15 ^= 0x04400800u; lq.s0w17 ^= 0x050112aau; lq.s0w19 ^= 0x01810264u; lq.s0w21 ^= 0x297ec0b0u; lq.s0w23 ^= 0x9e6c5b20u; lq.s0w24 ^= 0x0a022554u; lq.s0w25 ^= 0xced3c7edu; }
            else if (diff == 4u) { lq.w17 ^= 0x00102800u; lq.w19 ^= 0x11000400u; lq.w21 ^= 0x02844aa1u; lq.w23 ^= 0xac040000u; lq.w25 ^= 0x802b4282u; lq.s1w24 ^= 0x22000800u; lq.s1w25 ^= 0xc9311ac0u; lq.s1w27 ^= 0xae0a31f8u; lq.s0w15 ^= 0x08801000u; lq.s0w17 ^= 0x0a022554u; lq.s0w19 ^= 0x030204c8u; lq.s0w21 ^= 0x50fdc160u; lq.s0w23 ^= 0x14d8a301u; lq.s0w24 ^= 0x14044aa8u; lq.s0w25 ^= 0xc5a59edfu; }
            else if (diff == 8u) { lq.w17 ^= 0x00205000u; lq.w19 ^= 0x22000800u; lq.w21 ^= 0x05089542u; lq.w23 ^= 0x58080000u; lq.w25 ^= 0x00162505u; lq.s1w24 ^= 0x44001000u; lq.s1w25 ^= 0xd6222580u; lq.s1w27 ^= 0x5645f95cu; lq.s0w15 ^= 0x11002000u; lq.s0w17 ^= 0x14044aa8u; lq.s0w19 ^= 0x06040990u; lq.s0w21 ^= 0xa1fb82c0u; lq.s0w23 ^= 0x0bb10602u; lq.s0w24 ^= 0x28089550u; lq.s0w25 ^= 0x8343a8efu; }
            prev_q = q;
            uint32_t qhi = q << 28u;
            uint32_t lo21 = v10_eval_lo21(bh, &sh, &lq, qhi);
            uint32_t bi = (q << 8u) | bl;
            g_d_buf[bi] = ((uint64_t)lo21 << 12u) | (uint64_t)bi;
        }
    }
    batcher_sort_4096_d64(g_d_buf);
    for (i = 0u; i < R41_M_MAX; i++) { g_mrg_buf[i] = g_c_sorted[i]; }
    for (i = 0u; i < R41_N_DRAWS; i++) {
        uint64_t v = g_d_buf[i];
        g_mrg_buf[R41_M_MAX + i] = ((v >> 12u) << 13u) | (1ULL << 12u) | (v & 0xfffULL);
    }
    batcher_merge_4096_4096(g_mrg_buf);

    /* 5-register streaming shift window (d=4, zero random-access reads) */
    uint64_t w0 = 0xffffffffffffffffULL, w1 = 0xffffffffffffffffULL;
    uint64_t w2 = 0xffffffffffffffffULL, w3 = 0xffffffffffffffffULL;
    for (i = 0u; i < R41_MRG_SIZE; i++) {
        uint64_t vi = g_mrg_buf[i];
        uint32_t ki = (uint32_t)(vi >> 13u), ti = (uint32_t)((vi >> 12u) & 1ULL), idxi = (uint32_t)(vi & 0xfffu);
        uint64_t prev[4] = {w0, w1, w2, w3};
        for (o = 0u; o < R41_ADJ_D; o++) {
            uint64_t vj = prev[o];
            if (vj != 0xffffffffffffffffULL && ki == (uint32_t)(vj >> 13u) && ti != (uint32_t)((vj >> 12u) & 1ULL)) {
                if (*cfp_io >= P2_CAP_FP_MACRO) { return 0u; }
                (*cfp_io)++;
                uint32_t ci = ti ? (uint32_t)(vj & 0xfffu) : idxi;
                uint32_t bi = ti ? idxi : (uint32_t)(vj & 0xfffu);
                if (ci < g_ncores) {
                    uint32_t w15_b0 = batch_off | (bi << 20u);
                    if (phase2_verify_match(ci, w15_b0, cmatch_io, cf5_io)) { return 1u; }
                }
            }
        }
        w3 = w2; w2 = w1; w1 = w0; w0 = vi;
    }
    return 0u;
}

static uint32_t phase2_online_r41(void) {
    uint64_t mh, ml;
    for (mh = 0ULL; mh < R41_P2_G_MAC_HI; mh++) {
        for (ml = 0ULL; ml < R41_P2_G_MAC_LO; ml++) {
            independent_uniform_random256(g_rnd);
            uint32_t c0 = g_rnd[0], c2 = g_rnd[1], c3 = g_rnd[2], boff_mask = g_rnd[3] & 0x000fffffu;
            v10_init_b0_c1z(c0, c2, c3, g_b0_w);
            uint32_t cfp = 0u, cmatch = 0u, cf5 = 0u, batch_idx = 0u;
            do {
                uint32_t batch_off = boff_mask ^ batch_idx;
                v10_bh_t bh;
                v10_hoist_batch(g_b0_w, batch_off, &bh);
                if (phase2_run_batch(batch_off, &bh, &cfp, &cmatch, &cf5)) { return 1u; }
                batch_idx++;
            } while (batch_idx < (1u << 20u));
        }
    }
    return 0u;
}

/* ===================== Top-Level Entry Point ============================= */
uint32_t r41_4br_sf_r9h_m4096_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```

## 8. Embedded Calibration Summaries & Verbatim Logs
### 8.1 `M6+M2` `S12+F13` Censuses (`16,777,216` Outers + `R9h` `1,000,000`-Outer 15-Bucket Census)
```text
396e5fa2a39ed58ea0961b6076b7d10e7ff9807b47c22be9ba4d92c17bdfe1d0  s12_m6m2_16m.log
S12_M6M2_CENSUS NOUT=16777216 NT=12 wall_s=108.21 OS_SEED=4ef6d6bc789dc1eea1577f6d20b98170cae609b65527847b1e804badf2c5511d sm_tag=0x4ef6d6bc789dc1ee bad=0
BUCKETS_MEAN: lp0=286.9568 ls0=143.9767 b16p=64.0073 lp1=192.0258 ls1=256.0265 mp=192.0605 ms=256.0863 hp=15.9946 hs=304.0536 | pc0=232.0221 pc1=432.0683 pdyn=1046.0978
LEG_M6_MEAN:  lp1=96.0039 ls1=128.0201 mp=96.0149 ms=128.0212 hp=7.9879 hs=152.0002 | pc0=52.0061 pc1=168.0099 pdyn=324.0167
LEG_M2_MEAN:  lp1=96.0219 ls1=128.0064 mp=96.0457 ms=128.0651 hp=8.0067 hs=152.0534 | pc0=52.0324 pc1=168.0549 pdyn=324.1058
EQ14_M6 mean=3.996347 sd=25.8167 se=0.006303 CI99=[3.980112, 4.012582] max=5668 ge14=0 ge17=0 ds1_ok=67047575
F13_M6  lo7_pass=0.250115 (4196237) mid18_eval=1.500691 (25177422) hi32_eval=0.001954 (32780) w13_dA5z=0.00000000 (0)
EQ14_M2 mean=3.996943 sd=25.7679 se=0.006291 CI99=[3.980738, 4.013148] max=7080 ge14=0 ge17=0 ds1_ok=67057576
F13_M2  lo7_pass=0.249647 (4188388) mid18_eval=1.497884 (25130328) hi32_eval=0.001996 (33480) w13_dA5z=0.00000048 (8)
EQ14_SUM mean=7.993290 sd=41.9673 se=0.010246 CI99=[7.966898, 8.019682] ratio=2.000149x max=9201 ge14=0 ge17=0
BY_B_SHARED_0_16: B,cpair,csng,steps,pc0,pc1,pdyn
  SH B= 0 1.00000 0.00000 2.00000 0.00000 0.00000 1.99983
  SH B= 1 1.99983 0.00000 3.99965 0.00000 0.00000 3.99925
  SH B= 2 3.99925 0.00000 7.99849 0.00000 0.00000 7.99912
  SH B= 3 7.99912 0.00000 15.99825 0.00000 0.00000 15.99853
  SH B= 4 0.00000 15.99853 15.99853 7.99946 0.00000 0.00000
  SH B= 5 7.99946 0.00000 15.99892 7.99975 0.00000 0.00000
  SH B= 6 7.99975 0.00000 15.99950 0.00000 0.00000 15.99970
  SH B= 7 15.99970 0.00000 31.99939 0.00000 15.99950 0.00000
  SH B= 8 15.99950 0.00000 31.99900 15.99795 0.00000 0.00000
  SH B= 9 15.99795 0.00000 31.99590 0.00000 15.99666 0.00000
  SH B=10 15.99666 0.00000 31.99333 0.00000 0.00000 31.99200
  SH B=11 31.99200 0.00000 63.98399 31.99232 0.00000 0.00000
  SH B=12 31.99232 0.00000 63.98463 0.00000 0.00000 63.98713
  SH B=13 63.98713 0.00000 127.97425 0.00000 0.00000 127.97818
  SH B=14 0.00000 127.97818 127.97818 63.99416 0.00000 0.00000
  SH B=15 63.99416 0.00000 127.98831 0.00000 64.00729 0.00000
  SH B=16 64.00729 0.00000 128.01459 0.00000 0.00000 128.02157
BY_B_M6_17_31:
  M6 B=17 0.00000 64.01548 64.01548 0.00000 0.00000 64.00117
  M6 B=18 64.00117 0.00000 128.00235 0.00000 64.00464 0.00000
  M6 B=19 0.00000 64.00464 64.00464 0.00000 32.00276 0.00000
  M6 B=20 32.00276 0.00000 64.00552 0.00000 0.00000 64.00752
  M6 B=21 0.00000 64.00752 64.00752 0.00000 0.00000 64.00437
  M6 B=22 64.00437 0.00000 128.00875 0.00000 64.01367 0.00000
  M6 B=23 0.00000 64.01367 64.01367 16.00970 0.00000 16.00078
  M6 B=24 32.01048 0.00000 64.02097 0.00000 0.00000 64.03225
  M6 B=25 0.00000 64.03225 64.03225 16.01001 0.00000 15.99560
  M6 B=26 0.00000 32.00561 32.00561 16.00100 0.00000 0.00000
  M6 B=27 0.00000 16.00100 16.00100 0.00000 0.00000 15.98915
  M6 B=28 0.00000 15.98915 15.98915 0.00000 0.00000 15.98330
  M6 B=29 0.00000 15.98330 15.98330 3.98539 0.00000 4.00251
  M6 B=30 7.98790 0.00000 15.97581 0.00000 7.98885 0.00000
  M6 B=31 0.00000 7.98885 7.98885 0.00000 0.00000 0.00000
BY_B_M2_17_31:
  M2 B=17 0.00000 64.00609 64.00609 0.00000 0.00000 64.00797
  M2 B=18 64.00797 0.00000 128.01595 0.00000 64.00030 0.00000
  M2 B=19 0.00000 64.00030 64.00030 0.00000 32.01388 0.00000
  M2 B=20 32.01388 0.00000 64.02777 0.00000 0.00000 64.01965
  M2 B=21 0.00000 64.01965 64.01965 0.00000 0.00000 64.03017
  M2 B=22 64.03017 0.00000 128.06034 0.00000 64.04544 0.00000
  M2 B=23 0.00000 64.04544 64.04544 16.02352 0.00000 15.99199
  M2 B=24 32.01550 0.00000 64.03100 0.00000 0.00000 64.03021
  M2 B=25 0.00000 64.03021 64.03021 15.99277 0.00000 16.00650
  M2 B=26 0.00000 31.99927 31.99927 16.00990 0.00000 0.00000
  M2 B=27 0.00000 16.00990 16.00990 0.00000 0.00000 16.01089
  M2 B=28 0.00000 16.01089 16.01089 0.00000 0.00000 16.00793
  M2 B=29 0.00000 16.00793 16.00793 4.00619 0.00000 4.00050
  M2 B=30 8.00669 0.00000 16.01339 0.00000 7.99525 0.00000
  M2 B=31 0.00000 7.99525 7.99525 0.00000 0.00000 0.00000
---
R9H_1M_CENSUS NOUT=1000000 (1000x1000):
  lp0f  mean= 152.144  sd_1k=  7.095  se_1M=0.2244  cap_2p35_100sig=152.26
  lp0d  mean= 199.292  sd_1k= 10.311  se_1M=0.3261  cap_2p35_100sig=199.47
  ls0f  mean= 144.245  sd_1k=  7.797  se_1M=0.2466  cap_2p35_100sig=144.38
  lp1f  mean= 128.217  sd_1k=  9.528  se_1M=0.3013  cap_2p35_100sig=128.38
  lp1d  mean=  64.012  sd_1k=  5.545  se_1M=0.1753  cap_2p35_100sig=64.11
  ls1f  mean= 128.053  sd_1k= 10.018  se_1M=0.3168  cap_2p35_100sig=128.22
  ls1d  mean= 128.265  sd_1k=  8.975  se_1M=0.2838  cap_2p35_100sig=128.42
  mpf   mean= 127.858  sd_1k= 12.235  se_1M=0.3869  cap_2p35_100sig=128.07
  mpd   mean=  63.912  sd_1k=  6.618  se_1M=0.2093  cap_2p35_100sig=64.02
  msd   mean= 255.938  sd_1k= 24.016  se_1M=0.7595  cap_2p35_100sig=256.35
  hpf   mean=  16.012  sd_1k=  2.216  se_1M=0.0701  cap_2p35_100sig=16.05
  hsf   mean=  63.935  sd_1k=  6.987  se_1M=0.2210  cap_2p35_100sig=64.05
  hsd   mean= 239.907  sd_1k= 26.345  se_1M=0.8331  cap_2p35_100sig=240.36
  pdyn  mean= 631.253  sd_1k= 47.418  se_1M=1.4995  cap_2p35_100sig=632.06
  s1p   mean= 457.365  sd_1k= 29.965  se_1M=0.9476  cap_2p35_100sig=457.88
  w15_mean_sum=1711.789 | eq14=8.0110 mid18=0.4993 lo11_pass=0.05805 hi32=0.003908 w13=0 nc=0
```
*(Compact `calib_s12_m6m2_r9g.c` SHA-256: `2d8d75a47fc2a4b98735e4a40444da5a0e1b0f7a0119b99b0afe6cb5cf26fe90`; `r9h_1m_census.c` SHA-256: `d617511ff1d955421b3e29c204d076bceccd3723ce0ef993a957b5a7c146b56a`. All 15 window caps sit `>= 2.4%` [and `> 10 sigma` over `2^35` outers] above their measured `1M`-outer means: `w15_mean_sum = 1,711.79` vs cap `1,761`, `pdyn = 631.25` vs `650`, `s1p = 457.37` vs `470`, `eq14 = 8.0110` vs `8.50`, `mid18 = 0.4993` vs `0.530`, `lo11_pass = 0.05805` vs `0.06625`, `hi32 = 0.003908` vs `0.00500`.)*

### 8.2 OS-Seeded ChaCha20-CTR `H5` `N_SB=4096/4096/2048` + `M2` `W7` (`cap=2048`)
```text
H5_KAT_BIT_EXACT_OK
H5_RUN prng=ChaCha20-RFC8439-CTR KAT=OK seed=10fe25a389f97c24c0ed51a662d0d615e48d2eee7dea6fa6aaacd42ebdeea5aa panel=10 N_SB=4096/4096/2048 NT=40 wall_s=452.39
STAT_W9 n=4096 cap=64 E_SB=7.825 max=592 E_inv=0.336040 kept=0.997267 sd=0.037839 MP99=0.992323 MP99_b3=0.991507
STAT_W8 n=4096 cap=64 E_SB=9.365 max=448 E_inv=0.306301 kept=0.995702 sd=0.047604 MP99=0.990262 MP99_b3=0.989396
STAT_W7 n=2048 cap=128 E_SB=9522.975 max=524288 E_inv=0.073504 kept=0.794988 sd=0.374235 MP99=0.762029 MP99_b3=0.758117
H5_PT kept64_W9=0.997267 kept64_W8=0.995702 kept128_W7=0.794988 product_pt=0.789407
4311f0cec10bc03a88922bf3fa5425c2baad72625d88d32799a9ef0f21f29a7e  h5_r9e_4096_4096_2048.txt
H5_PROD_DONE
---
H5_W7_RUN prng=ChaCha20-RFC8439-CTR KAT=OK neg=0x06020000 panel=20 seed=def31f590fbc868c805f266dfc0955ce446f346349e82133f71b42426086b124 N=2048 NT=16 wall_s=158.68
STAT_W7_M2 n=2048 cap=128 E_ds0=8190483.0 E_SB=8944.499 max=524288 E_inv=0.056960 kept=0.747329 sd=0.388854 se=0.008593 MP99=0.713319 MP99_b3=0.709303
H5_W7_RUN prng=ChaCha20-RFC8439-CTR KAT=OK neg=0x06020000 panel=10 seed=10fe25a389f97c24c0ed51a662d0d615e48d2eee7dea6fa6aaacd42ebdeea5aa N=2048 NT=16 wall_s=165.76
STAT_W7_M2 n=2048 cap=128 E_ds0=7890223.8 E_SB=7222.634 max=524288 E_inv=0.060351 kept=0.743630 sd=0.390243 se=0.008623 MP99=0.709520 MP99_b3=0.705494
01f8bd325f82a3bcb5dc8db0fb01da6be3c10eba93225cf6830bd4fba7c96a5e  h5_w7_m2_ind_2048.txt
e612d259fd0b65cc331d5f06a94b5f1805937f9664a6db65e8561ef9768bfc1e  h5_w7_m2_ind.log
21994676ae3a2553679d8ce92e4b1c1a90477c01986b90786f351aaa168bee8e  h5_w7_m2_pair_2048.txt
f4e09e473d51f15871b2dab1c307a692ef102b01e19cb4c6ab747d76dca5688d  h5_w7_m2_pair.log
```
*(Full `calib_h5_r9e.c` SHA-256: `b0ef59fb6170c5e0bf61ca4022f74edbc1547f3c5cb3ad67dfe2e1431ef9aac4`; `calib_h5_w7_m2_r9g.c` SHA-256: `a5a814e194c2e801bb03591880a439161e512b56f3d5d459e39879a2c428b68f`. Re-scored at `W9=64, W8=64, W7=2048`: `W9_64` `pt=0.997267, b4=0.991296`; `W8_64` `pt=0.995702, b4=0.989173`; `W7_M6_2048` `pt=0.883858, b4=0.851788`; `W7_M2_ind_2048` `pt=0.891743, b4=0.860500` -> `H5_mix_b4=0.839508`, `H5_RES=0.839`. Unbiased `F_NZ_mix(cap=2048)` `123` atoms (`b:p`, `EB=13.6038, FN=173.7513`): `1:0.08983548454,2:0.1797091245,3:0.01623230769,4:0.2086352998,5:0.005995815479,6:0.03243917848,7:0.009627047409,8:0.1604648277,9:0.004570951273,10:0.005617897398,11:0.001701622335,12:0.02993880229,13:0.001726627129,14:0.008012849256,15:0.004492622124,16:0.1059297065,18:0.0016655043,19:0.0001975654685,20:0.004864604926,21:0.001071286976,22:0.001702778559,24:0.015596085,25:0.0001491322797,26:0.002302169506,27:0.0001390275519,28:0.004944860604,29:0.000258001755,30:0.001746659772,31:0.0001202679675,32:0.04231876056,33:0.0002274996304,34:0.0003304645528,36:0.001249128225,38:0.0001962266838,40:0.004401746166,42:0.0004450573519,44:0.0006796083333,46:0.0001632062566,48:0.009041341432,50:7.507487803e-05,52:0.0003599585709,54:0.000138556498,56:0.002739192175,57:6.54088946e-05,60:0.0009980307343,62:0.0001202679675,64:0.01688730498,72:0.0008313389882,74:5.072626894e-05,76:9.81133419e-05,78:4.779880759e-05,80:0.0009362102458,84:0.0002225286759,88:0.0004254055838,90:8.285126649e-05,92:4.080156415e-05,96:0.003313293668,100:0.0002242071577,104:0.0001082810741,108:0.000104035137,112:0.0009019679064,114:3.27044473e-05,120:0.000343245294,124:3.027212824e-05,126:2.979161827e-05,128:0.004905922656,136:2.7414022e-05,140:2.681245644e-05,144:0.0003635341621,160:0.0004673102195,168:4.46874274e-05,176:0.0001278240142,180:4.156694941e-05,192:0.001110020752,208:7.194279706e-05,216:1.737844399e-05,224:0.0001837678499,232:1.617993061e-05,240:0.0001558760603,248:1.513606412e-05,256:0.001940847146,260:1.443747654e-05,280:1.340622822e-05,288:0.0001038290509,300:1.251247967e-05,304:2.452833547e-05,308:1.210489283e-05,320:0.000163828844,336:3.328845529e-05,352:3.177534368e-05,376:9.915710086e-06,384:0.0004380370888,416:2.694797569e-05,432:8.63034026e-06,448:0.0001169070452,480:6.235042411e-05,512:0.0006494260134,576:5.847560326e-05,624:5.974850949e-06,640:6.427900228e-05,672:2.226800861e-05,696:5.35676292e-06,704:5.332022588e-06,768:0.0001314376234,832:4.51171142e-06,896:4.591357306e-05,960:7.793803014e-06,1024:0.0001494518018,1056:3.530593743e-06,1064:3.527954795e-06,1120:3.328845529e-06,1152:6.472755195e-06,1280:1.757580195e-05,1344:8.359966366e-06,1408:2.647945307e-06,1472:2.550097759e-06,1504:2.478927521e-06,1536:3.647548992e-05,1568:2.377746806e-06,1728:2.157585065e-06,1792:6.284169478e-06,1920:5.838728066e-06,2048:0.0002089363525`.)*

Exact `W7` multiplicity histograms (`v:count`, `n=2,048` each, verified against raw `.txt` SHA-256s and asserted inside `experiments/verify_r41_stats_bounds.py`):
- `W7_M6` (`h5_r9e_4096_4096_2048.txt`, SHA-256 `4311f0cec10bc03a88922bf3fa5425c2baad72625d88d32799a9ef0f21f29a7e`, `202` unique values): `1:14,2:59,3:9,4:123,5:6,6:30,7:11,8:193,9:5,10:10,11:3,12:53,13:3,14:13,15:11,16:234,18:6,19:1,20:14,21:5,22:7,24:58,26:8,27:1,28:20,29:1,30:8,32:179,33:2,34:2,36:9,40:33,42:2,44:3,46:2,48:59,50:1,52:3,54:1,56:21,60:9,64:130,72:8,74:1,80:13,84:2,88:6,92:1,96:46,100:2,104:3,108:2,112:14,120:7,124:1,126:1,128:63,140:1,144:6,160:8,168:2,176:5,180:1,192:24,208:2,216:1,224:6,232:1,240:5,248:1,256:39,260:1,280:1,288:3,300:1,320:9,384:17,416:1,448:7,480:4,512:27,576:5,640:5,672:2,704:1,768:11,832:1,896:5,960:1,1024:7,1064:1,1280:5,1344:2,1472:1,1536:4,1792:3,1920:1,2048:13,2112:1,2176:2,2560:1,2816:1,3072:3,3584:3,4096:16,4128:1,4224:1,4288:1,4480:1,4864:1,5248:1,6144:3,7168:1,8192:19,8224:1,8320:1,8344:1,8384:2,8448:1,8704:1,12288:3,14208:1,14336:1,16376:1,16384:25,16672:1,16746:1,16896:2,17408:2,19072:1,24576:5,24608:1,26840:1,30720:1,32512:1,32768:25,32832:1,33024:1,33792:4,33856:1,34560:1,34816:2,37248:1,41100:1,44548:1,49152:2,55296:1,65536:23,65664:1,65728:1,65792:2,65896:1,65920:2,66048:1,66376:1,66560:2,66912:1,67072:1,67200:1,67232:1,67264:1,67360:2,67584:6,68992:1,69120:1,69632:2,82352:1,84736:1,95352:1,98304:2,98464:1,98976:1,99216:1,99360:1,131072:23,131136:2,131328:1,131584:2,131888:1,131904:1,131968:1,132608:1,133184:1,134400:1,134624:1,134656:1,135168:2,142848:1,196608:3,196864:1,197696:1,229888:1,262144:7,262656:1,263680:1,264192:1,265160:1,267336:1,268800:1,269376:1,270336:1,524288:4`
- `W7_M2_ind` (`h5_w7_m2_ind_2048.txt`, SHA-256 `01f8bd325f82a3bcb5dc8db0fb01da6be3c10eba93225cf6830bd4fba7c96a5e`, `183` unique values): `1:10,2:37,3:4,4:100,5:2,6:22,7:7,8:150,9:6,10:5,11:2,12:43,13:3,14:17,15:7,16:219,18:2,20:12,21:1,22:3,24:42,25:1,26:8,28:17,29:1,30:6,31:1,32:183,34:1,36:3,38:2,40:14,42:3,44:5,48:57,52:2,54:1,56:20,57:1,60:7,62:2,64:159,72:8,76:2,78:1,80:7,84:3,88:4,90:2,96:39,100:4,108:1,112:13,114:1,120:4,128:105,136:1,144:8,160:12,176:1,180:1,192:33,208:2,224:5,240:5,256:94,288:5,304:2,308:1,320:5,336:3,352:3,376:1,384:28,416:2,432:1,448:7,480:4,512:62,576:4,624:1,640:6,672:2,696:1,768:16,896:6,960:1,1024:34,1056:1,1120:1,1152:2,1280:1,1344:1,1408:1,1504:1,1536:11,1568:1,1728:1,1920:2,2048:26,2304:2,2432:1,2496:1,2560:1,2688:1,3072:5,3200:1,3328:1,3456:1,4096:19,4224:1,4288:1,4608:1,6144:2,7680:1,8192:18,8264:1,8448:1,8704:1,9216:2,12288:1,12544:2,14336:1,16384:24,16640:1,16768:2,16896:3,17280:1,17408:3,19712:1,21248:1,24576:1,24768:1,24832:1,28928:1,32768:45,33024:1,33280:1,33376:1,33792:1,34048:1,34816:2,49152:1,50688:1,53248:1,57344:1,60928:1,65536:20,65560:1,65792:1,66048:1,66560:1,67200:1,67456:1,67584:6,68608:1,98304:2,98496:1,126976:1,131072:19,132096:1,132320:1,132352:1,132608:1,133568:1,134656:2,135168:4,138688:1,139264:1,163840:1,195072:1,196608:3,229376:1,262144:9,262656:1,263168:1,264192:2,269312:1,270336:2,272384:1,393216:1,452864:1,524288:3`

### 8.3 Fresh OS-Seeded `M6` `ho4096` Panel (`calib_ho_r9e.c`, job `7533`, `458,752` Total Cores)
```text
8aad48e8758d1223b5e0ff2f638df26563561ef4d1f94300d4ef7cb41a18f4fd  ho_r9e_sm64.csv
bb505ab75125ca42f7ed1579b6de461a800ad9193dbb5744569a59449c57dd81  ho_r9e_cc20.csv
af556be2f3fe0710078dc5fa5fffd6e8e4233b38030acf55a8ffc138a996ced8  ho_r9e.log
```
```text
HO_R9E mode=both NC_sm=24576 NC_cc=4096 NT=40 OS_SEED=eb54ef0426b04118c307cfaaa29fa5252b3fcd2368848a13bb05de917e905c06

=== PANEL SM64 (NC=24576/cell, 16 cells = 393216 cores, NT=40, sm_tag=0xeb54ef0426b04118) ===
CELL SM64 tw=0 di=0 n=24576 nz=448 clip=43 sy=1.624635428259689e-33 vy=1.131263278515897e-75 q_pt=2^-123.50803 c16=2^-123.53060 c192=2^-123.53433 cv=0.5088
CELL SM64 tw=0 di=1 n=24576 nz=450 clip=39 sy=1.611295305458788e-33 vy=1.123186123733335e-75 q_pt=2^-123.51984 c16=2^-123.54261 c192=2^-123.54636 cv=0.5112
CELL SM64 tw=0 di=2 n=24576 nz=435 clip=46 sy=1.642955702559398e-33 vy=1.155377244994015e-75 q_pt=2^-123.49166 c16=2^-123.51437 c192=2^-123.51809 cv=0.5084
CELL SM64 tw=0 di=3 n=24576 nz=458 clip=56 sy=1.641132673950350e-33 vy=1.164407497411276e-75 q_pt=2^-123.49301 c16=2^-123.51607 c192=2^-123.51981 cv=0.5110
TW0_SM64 0c03b9a8: wmean=2^-123.50195 (1.0000x) s16=2^-123.52468 s192=2^-123.52841 s192k=2^-123.53160 cv=0.5099
CELL SM64 tw=1 di=0 n=24576 nz=465 clip=1 sy=1.290638959793715e-33 vy=7.043787262233822e-76 q_pt=2^-123.84050 c16=2^-123.86333 c192=2^-123.86730 cv=0.5054
CELL SM64 tw=1 di=1 n=24576 nz=475 clip=2 sy=1.290628496595157e-33 vy=7.063786475070812e-76 q_pt=2^-123.84051 c16=2^-123.86337 c192=2^-123.86734 cv=0.5061
CELL SM64 tw=1 di=2 n=24576 nz=458 clip=1 sy=1.291700815580728e-33 vy=7.115775111563018e-76 q_pt=2^-123.83931 c16=2^-123.86222 c192=2^-123.86620 cv=0.5075
CELL SM64 tw=1 di=3 n=24576 nz=441 clip=1 sy=1.295120757486358e-33 vy=7.154533882127454e-76 q_pt=2^-123.83550 c16=2^-123.85840 c192=2^-123.86237 cv=0.5076
TW1_SM64 0c03c9a8: wmean=2^-123.83889 (0.7917x) s16=2^-123.86177 s192=2^-123.86575 s192k=2^-123.86916 cv=0.5066
CELL SM64 tw=2 di=0 n=24576 nz=424 clip=6 sy=1.192575615156146e-33 vy=8.682021337962496e-76 q_pt=2^-123.95440 c16=2^-123.98150 c192=2^-123.98613 cv=0.6072
CELL SM64 tw=2 di=1 n=24576 nz=454 clip=7 sy=1.184545357992254e-33 vy=8.583768063102241e-76 q_pt=2^-123.96411 c16=2^-123.99130 c192=2^-123.99595 cv=0.6079
CELL SM64 tw=2 di=2 n=24576 nz=431 clip=6 sy=1.180620334441942e-33 vy=8.481843536789981e-76 q_pt=2^-123.96895 c16=2^-123.99604 c192=2^-124.00068 cv=0.6062
CELL SM64 tw=2 di=3 n=24576 nz=487 clip=6 sy=1.180733774944825e-33 vy=8.686321658721648e-76 q_pt=2^-123.96878 c16=2^-123.99617 c192=2^-124.00086 cv=0.6134
TW2_SM64 ec03b968: wmean=2^-123.96387 (0.7260x) s16=2^-123.99106 s192=2^-123.99571 s192k=2^-123.99970 cv=0.6087
CELL SM64 tw=3 di=0 n=24576 nz=460 clip=0 sy=9.679370685138759e-34 vy=5.919636648680916e-76 q_pt=2^-124.25560 c16=2^-124.28400 c192=2^-124.28901 cv=0.6177
CELL SM64 tw=3 di=1 n=24576 nz=433 clip=0 sy=9.685308376776524e-34 vy=5.915670831114647e-76 q_pt=2^-124.25472 c16=2^-124.28309 c192=2^-124.28810 cv=0.6172
CELL SM64 tw=3 di=2 n=24576 nz=440 clip=0 sy=9.754575895922108e-34 vy=6.001057241801131e-76 q_pt=2^-124.24444 c16=2^-124.27277 c192=2^-124.27777 cv=0.6172
CELL SM64 tw=3 di=3 n=24576 nz=456 clip=0 sy=9.735378370278852e-34 vy=5.943133115216083e-76 q_pt=2^-124.24728 c16=2^-124.27556 c192=2^-124.28055 cv=0.6154
TW3_SM64 ec03c968: wmean=2^-124.25055 (0.5952x) s16=2^-124.27889 s192=2^-124.28390 s192k=2^-124.28821 cv=0.6169
SUMMARY_SM64 (1463.68s): P1_mult=3.11540x eff_yield=2.48703x mix_pt=2^-123.82694 mix_16w=2^-123.85158 mix_192w=2^-123.85577 mix_192k=2^-123.85937 mix_4k=2^-123.86381 cv_mix=0.585142 pool_sy=2.031204655503097e-32 pool_vy=9.209168548914954e-76

=== PANEL CC20 (NC=4096/cell, 16 cells = 65536 cores, NT=40, sm_tag=0xeb54ef0426b04118) ===
CELL CC20 tw=0 di=0 n=4096 nz=88 clip=9 sy=2.695708582401364e-34 vy=1.087915842131588e-75 q_pt=2^-123.51430 c16=2^-123.58072 c192=2^-123.59371 cv=0.5012
CELL CC20 tw=0 di=1 n=4096 nz=90 clip=7 sy=2.654206808979192e-34 vy=1.111652366915548e-75 q_pt=2^-123.53669 c16=2^-123.60468 c192=2^-123.61797 cv=0.5145
CELL CC20 tw=0 di=2 n=4096 nz=67 clip=12 sy=2.732246804762143e-34 vy=1.157888232717133e-75 q_pt=2^-123.49420 c16=2^-123.56188 c192=2^-123.57492 cv=0.5101
CELL CC20 tw=0 di=3 n=4096 nz=78 clip=5 sy=2.708268404001785e-34 vy=1.124211728498194e-75 q_pt=2^-123.50797 c16=2^-123.57448 c192=2^-123.58753 cv=0.5071
TW0_CC20 0c03b9a8: wmean=2^-123.51007 (1.0000x) s16=2^-123.57718 s192=2^-123.59025 s192k=2^-123.60175 cv=0.5083
CELL CC20 tw=1 di=0 n=4096 nz=74 clip=0 sy=2.152320680663289e-34 vy=7.079374021171897e-76 q_pt=2^-123.83966 c16=2^-123.91100 c192=2^-123.92568 cv=0.5063
CELL CC20 tw=1 di=1 n=4096 nz=81 clip=0 sy=2.143304326735540e-34 vy=7.365565486303482e-76 q_pt=2^-123.84572 c16=2^-123.91834 c192=2^-123.93323 cv=0.5187
CELL CC20 tw=1 di=2 n=4096 nz=71 clip=0 sy=2.138458787846009e-34 vy=6.777014840240943e-76 q_pt=2^-123.84898 c16=2^-123.91975 c192=2^-123.93437 cv=0.4986
CELL CC20 tw=1 di=3 n=4096 nz=75 clip=1 sy=2.139945993529260e-34 vy=7.075880068550895e-76 q_pt=2^-123.84787 c16=2^-123.91973 c192=2^-123.93450 cv=0.5092
TW1_CC20 0c03c9a8: wmean=2^-123.84563 (0.7925x) s16=2^-123.91731 s192=2^-123.93205 s192k=2^-123.94514 cv=0.5082
CELL CC20 tw=2 di=0 n=4096 nz=85 clip=4 sy=1.970473316553750e-34 vy=9.122683764278044e-76 q_pt=2^-123.96672 c16=2^-124.05228 c192=2^-124.06952 cv=0.6278
CELL CC20 tw=2 di=1 n=4096 nz=84 clip=2 sy=1.966569006034645e-34 vy=8.740513099280268e-76 q_pt=2^-123.96958 c16=2^-124.05404 c192=2^-124.07112 cv=0.6158
CELL CC20 tw=2 di=2 n=4096 nz=75 clip=0 sy=2.041403227239446e-34 vy=9.107782282888955e-76 q_pt=2^-123.91599 c16=2^-123.99817 c192=2^-124.01476 cv=0.6055
CELL CC20 tw=2 di=3 n=4096 nz=78 clip=2 sy=2.034738638066444e-34 vy=8.929120633610926e-76 q_pt=2^-123.92034 c16=2^-124.00259 c192=2^-124.01915 cv=0.6015
TW2_CC20 ec03b968: wmean=2^-123.94281 (0.7409x) s16=2^-124.02642 s192=2^-124.04328 s192k=2^-124.05822 cv=0.6127
CELL CC20 tw=3 di=0 n=4096 nz=71 clip=0 sy=1.612996438701748e-34 vy=5.729994765208584e-76 q_pt=2^-124.25581 c16=2^-124.34527 c192=2^-124.36418 cv=0.6079
CELL CC20 tw=3 di=1 n=4096 nz=83 clip=0 sy=1.613765498021731e-34 vy=6.043329613644627e-76 q_pt=2^-124.25512 c16=2^-124.34612 c192=2^-124.36527 cv=0.6240
CELL CC20 tw=3 di=2 n=4096 nz=65 clip=0 sy=1.604008266840928e-34 vy=5.826297093549875e-76 q_pt=2^-124.26387 c16=2^-124.35434 c192=2^-124.37345 cv=0.6164
CELL CC20 tw=3 di=3 n=4096 nz=86 clip=0 sy=1.622411654237688e-34 vy=5.777134599505795e-76 q_pt=2^-124.24742 c16=2^-124.33658 c192=2^-124.35541 cv=0.6068
TW3_CC20 ec03c968: wmean=2^-124.25513 (0.5966x) s16=2^-124.34516 s192=2^-124.36416 s192k=2^-124.38111 cv=0.6137
SUMMARY_CC20 (698.71s): P1_mult=3.11540x eff_yield=2.49901x mix_pt=2^-123.82813 mix_16w=2^-123.90359 mix_192w=2^-123.91882 mix_192k=2^-123.93230 mix_4k=2^-123.94946 cv_mix=0.584251 pool_sy=3.383082643461496e-33 pool_vy=9.176360764426656e-76
```
*(Full `calib_ho_r9e.c` SHA-256: `98cb62c11534b8d767956f3a2e6ae0fe98875b3cf31276f53a0784e73563d8ce`.)*

### 8.4 Fresh OS-Seeded `M2` `ho4096` Panels (`calib_ho_m2.c`, `393,216` SM64 + `65,536` CC20 = `458,752` Cores)
```text
3b77b3ebfe6989aa349e82a9e7d087cfcc47220faf29f16aa8f8dbbb71aef80f  ho_m2_sm64.csv
8c93c2c8099ab733f0f4e77181721217d78d3dc1afbceeca3054178eaf099f22  ho_m2_sm64_393k.log
510b2fadf23af7fa279acf3bb815682f62e79d995956d00755e5216d65969e53  ho_m2_cc20.csv
aad49d982dacb67895d5f7955e4101acc2ffe1cd081cf464dc7d2393e159a187  ho_m2_cc20_65k.log
```
```text
HO_M2 mode=sm64 NC_sm=24576 NC_cc=0 NT=20 OS_SEED=8f95885b522ad697013999f9274c4c5938bdfea8159f1eb0cb169daab58c4ba9

=== PANEL M2_SM64 (NC=24576/cell, 16 cells = 393216 cores, NT=20, sm_tag=0x8f95885b522ad697) ===
CELL M2_SM64 tw=0 di=0 n=24576 nz=454 clip=39 sy=1.620601015630804e-33 vy=1.116925512518947e-75 q_pt=2^-123.51163 c16=2^-123.53412 c192=2^-123.53784 cv=0.5068
CELL M2_SM64 tw=0 di=1 n=24576 nz=456 clip=42 sy=1.611892372188239e-33 vy=1.126123615648861e-75 q_pt=2^-123.51930 c16=2^-123.54209 c192=2^-123.54585 cv=0.5116
CELL M2_SM64 tw=0 di=2 n=24576 nz=417 clip=46 sy=1.635271624169888e-33 vy=1.145621452629002e-75 q_pt=2^-123.49831 c16=2^-123.52116 c192=2^-123.52489 cv=0.5087
CELL M2_SM64 tw=0 di=3 n=24576 nz=398 clip=56 sy=1.638913063638707e-33 vy=1.144194397952420e-75 q_pt=2^-123.49498 c16=2^-123.51789 c192=2^-123.52160 cv=0.5072
M2_TW0_SM64 0c03b9a8: wmean=2^-123.50565 (1.0000x) s16=2^-123.52838 s192=2^-123.53211 s192k=2^-123.53529 cv=0.5086
CELL M2_SM64 tw=1 di=0 n=24576 nz=446 clip=1 sy=1.295555409308302e-33 vy=7.275380621940155e-76 q_pt=2^-123.83501 c16=2^-123.85806 c192=2^-123.86206 cv=0.5117
CELL M2_SM64 tw=1 di=1 n=24576 nz=444 clip=1 sy=1.292486372503839e-33 vy=7.070606922723598e-76 q_pt=2^-123.83844 c16=2^-123.86127 c192=2^-123.86524 cv=0.5056
CELL M2_SM64 tw=1 di=2 n=24576 nz=452 clip=1 sy=1.296572100423247e-33 vy=7.277869230126239e-76 q_pt=2^-123.83388 c16=2^-123.85692 c192=2^-123.86092 cv=0.5113
CELL M2_SM64 tw=1 di=3 n=24576 nz=453 clip=2 sy=1.294358030789680e-33 vy=7.113706868019602e-76 q_pt=2^-123.83634 c16=2^-123.85920 c192=2^-123.86318 cv=0.5064
M2_TW1_SM64 0c03c9a8: wmean=2^-123.83601 (0.7953x) s16=2^-123.85895 s192=2^-123.86293 s192k=2^-123.86635 cv=0.5088
CELL M2_SM64 tw=2 di=0 n=24576 nz=443 clip=5 sy=1.195333561602384e-33 vy=8.784890696307669e-76 q_pt=2^-123.95112 c16=2^-123.97823 c192=2^-123.98288 cv=0.6094
CELL M2_SM64 tw=2 di=1 n=24576 nz=472 clip=9 sy=1.179915641697900e-33 vy=8.604637331855721e-76 q_pt=2^-123.96978 c16=2^-123.99708 c192=2^-124.00175 cv=0.6110
CELL M2_SM64 tw=2 di=2 n=24576 nz=462 clip=11 sy=1.195095746851143e-33 vy=8.785114615563073e-76 q_pt=2^-123.95128 c16=2^-123.97853 c192=2^-123.98317 cv=0.6095
CELL M2_SM64 tw=2 di=3 n=24576 nz=408 clip=6 sy=1.189043156154975e-33 vy=8.638173197855938e-76 q_pt=2^-123.95874 c16=2^-123.98580 c192=2^-123.99044 cv=0.6075
M2_TW2_SM64 ec03b968: wmean=2^-123.95724 (0.7312x) s16=2^-123.98442 s192=2^-123.98907 s192k=2^-123.99306 cv=0.6094
CELL M2_SM64 tw=3 di=0 n=24576 nz=453 clip=0 sy=9.776066876308173e-34 vy=5.968111951359573e-76 q_pt=2^-124.24126 c16=2^-124.26947 c192=2^-124.27445 cv=0.6141
CELL M2_SM64 tw=3 di=1 n=24576 nz=465 clip=2 sy=9.716714591450458e-34 vy=5.908385254048370e-76 q_pt=2^-124.25003 c16=2^-124.27831 c192=2^-124.28330 cv=0.6148
CELL M2_SM64 tw=3 di=2 n=24576 nz=448 clip=0 sy=9.711378533582632e-34 vy=5.931682833281232e-76 q_pt=2^-124.25084 c16=2^-124.27917 c192=2^-124.28417 cv=0.6163
CELL M2_SM64 tw=3 di=3 n=24576 nz=448 clip=0 sy=9.718761993211858e-34 vy=5.902911161473132e-76 q_pt=2^-124.24975 c16=2^-124.27799 c192=2^-124.28298 cv=0.6144
M2_TW3_SM64 ec03c968: wmean=2^-124.24815 (0.5977x) s16=2^-124.27642 s192=2^-124.28140 s192k=2^-124.28570 cv=0.6149
SUMMARY_M2_SM64 (2269.15s): P1_mult_M2=3.12189x (M6=3.11540x, sum=6.23729x) eff_M2=2.49940x (vs M6_TW0) R2p8_vs_R2p4_est=2.004973x mix_pt=2^-123.82649 mix_16w=2^-123.85114 mix_192w=2^-123.85533 mix_192k=2^-123.85892 mix_4k=2^-123.86336 cv_mix=0.584183 pool_sy=2.033733029441442e-32 pool_vy=9.207870385049047e-76
---
HO_M2 mode=cc20 NC_sm=0 NC_cc=4096 NT=16 OS_SEED=1adf0d8a2b5dfd014f8059f34b07aeb5920a1792a9939b32d8c4b23b23d39abe

=== PANEL M2_CC20 (NC=4096/cell, 16 cells = 65536 cores, NT=16, sm_tag=0x1adf0d8a2b5dfd01) ===
CELL M2_CC20 tw=0 di=0 n=4096 nz=60 clip=3 sy=2.802004194533248e-34 vy=1.140307140867268e-75 q_pt=2^-123.45889 c16=2^-123.52346 c192=2^-123.53610 cv=0.4936
CELL M2_CC20 tw=0 di=1 n=4096 nz=73 clip=10 sy=2.696776084873279e-34 vy=1.139350177913717e-75 q_pt=2^-123.51312 c16=2^-123.58123 c192=2^-123.59439 cv=0.5127
CELL M2_CC20 tw=0 di=2 n=4096 nz=78 clip=9 sy=2.691979230231308e-34 vy=1.114585758958549e-75 q_pt=2^-123.51611 c16=2^-123.58339 c192=2^-123.59649 cv=0.5080
CELL M2_CC20 tw=0 di=3 n=4096 nz=72 clip=9 sy=2.744425071315895e-34 vy=1.221459430351182e-75 q_pt=2^-123.48774 c16=2^-123.55647 c192=2^-123.56964 cv=0.5216
M2_TW0_CC20 0c03b9a8: wmean=2^-123.49149 (1.0000x) s16=2^-123.55820 s192=2^-123.57116 s192k=2^-123.58257 cv=0.5092
CELL M2_CC20 tw=1 di=0 n=4096 nz=63 clip=1 sy=2.154841297538962e-34 vy=6.745092425187789e-76 q_pt=2^-123.83794 c16=2^-123.90808 c192=2^-123.92256 cv=0.4937
CELL M2_CC20 tw=1 di=1 n=4096 nz=70 clip=0 sy=2.153596358886000e-34 vy=7.069223732681903e-76 q_pt=2^-123.83881 c16=2^-123.91007 c192=2^-123.92473 cv=0.5057
CELL M2_CC20 tw=1 di=2 n=4096 nz=84 clip=0 sy=2.151738690148086e-34 vy=6.975807583249994e-76 q_pt=2^-123.84005 c16=2^-123.91106 c192=2^-123.92569 cv=0.5028
CELL M2_CC20 tw=1 di=3 n=4096 nz=76 clip=1 sy=2.143389388831363e-34 vy=7.377198673090743e-76 q_pt=2^-123.84553 c16=2^-123.91831 c192=2^-123.93321 cv=0.5190
M2_TW1_CC20 0c03c9a8: wmean=2^-123.84067 (0.7850x) s16=2^-123.91202 s192=2^-123.92669 s192k=2^-123.93971 cv=0.5053
CELL M2_CC20 tw=2 di=0 n=4096 nz=78 clip=1 sy=1.976330612980098e-34 vy=8.664869507662131e-76 q_pt=2^-123.96272 c16=2^-124.04621 c192=2^-124.06316 cv=0.6101
CELL M2_CC20 tw=2 di=1 n=4096 nz=76 clip=1 sy=1.991779993121112e-34 vy=9.097225977832915e-76 q_pt=2^-123.95145 c16=2^-124.03575 c192=2^-124.05278 cv=0.6203
CELL M2_CC20 tw=2 di=2 n=4096 nz=67 clip=3 sy=1.981002709837622e-34 vy=8.563364296506958e-76 q_pt=2^-123.95890 c16=2^-124.04226 c192=2^-124.05911 cv=0.6051
CELL M2_CC20 tw=2 di=3 n=4096 nz=72 clip=1 sy=1.958561229887303e-34 vy=8.456903049085698e-76 q_pt=2^-123.97553 c16=2^-124.05931 c192=2^-124.07631 cv=0.6082
M2_TW2_CC20 ec03b968: wmean=2^-123.96203 (0.7217x) s16=2^-124.04574 s192=2^-124.06269 s192k=2^-124.07771 cv=0.6109
CELL M2_CC20 tw=3 di=0 n=4096 nz=73 clip=0 sy=1.596143798635890e-34 vy=5.811669926225522e-76 q_pt=2^-124.27096 c16=2^-124.36182 c192=2^-124.38101 cv=0.6186
CELL M2_CC20 tw=3 di=1 n=4096 nz=66 clip=0 sy=1.606692973062267e-34 vy=5.773970015490446e-76 q_pt=2^-124.26146 c16=2^-124.35150 c192=2^-124.37054 cv=0.6126
CELL M2_CC20 tw=3 di=2 n=4096 nz=75 clip=0 sy=1.639196457472914e-34 vy=5.815045689361337e-76 q_pt=2^-124.23257 c16=2^-124.32097 c192=2^-124.33964 cv=0.6026
CELL M2_CC20 tw=3 di=3 n=4096 nz=73 clip=0 sy=1.639034663895541e-34 vy=5.916078179915741e-76 q_pt=2^-124.23271 c16=2^-124.32163 c192=2^-124.34037 cv=0.6078
M2_TW3_CC20 ec03c968: wmean=2^-124.24910 (0.5915x) s16=2^-124.33864 s192=2^-124.35754 s192k=2^-124.37441 cv=0.6104
SUMMARY_M2_CC20 (750.24s): P1_mult_M2=3.12189x (M6=3.11540x, sum=6.23729x) eff_M2=2.48102x (vs M6_TW0) R2p8_vs_R2p4_est=1.997582x mix_pt=2^-123.82297 mix_16w=2^-123.89810 mix_192w=2^-123.91326 mix_192k=2^-123.92669 mix_4k=2^-123.94377 cv_mix=0.585350 pool_sy=3.392749275525089e-33 pool_vy=9.243771722263884e-76
```
*(Full `calib_ho_m2.c` SHA-256: `a1e040bacb2564aa7398844970a30c831021de058dcba282bf402c8f7bae7311`. Combined `917,504` fresh OS-seeded `ho4096` cores = `14x ho4096`: SM64 `786,432` cores `R2p_8/R2p_4=2.002399x (+1.00173 b)`, `raw_pt=2^-123.82671`, `c32=2^-123.85257`, `c4k=2^-123.86358`, `cv_mix=0.584662` [cell-pooled within-TW weighted variance used in Panjer: `0.584597`, delta `0.000065`]; CC20 `131,072` cores `R2p_8/R2p_4=2.005669x`, `raw_pt=2^-123.82554`, `c32=2^-123.90516`, `c4k=2^-123.94661`, `cv_mix=0.584807`. Cross `M6 x M2` overlap: `w16_inter=0, tup_inter=0` in both panels.)*

## 9. Concept Credits, Reserves & `R9h_v2` Changelog
- **Surgical patch vs `R9h` (`edac7baf`, independent cold-read `BLOCKER: 0, SIGNED/PASS`):** (1) Replaced `s12_car_p1_dyn` `ncw14p` ternary at C L1342 with branchless 3-gate MAJ `dw14b ^ (t_dw & (dw14b ^ b14))` (`8/8` truth table PASS, `(void)cw14p;`), bumping `DC-4` `dyn` `62 -> 64 g` (`excess 18 -> 20 g`, overshoot `18 -> 20/win`); (2) added `+1` `target_compressions` per Phase-2 macro (`8,595,934 -> 8,595,935`) for C L1841 `CV1`; (3) refreshed 4 stale C comments (L9, L12, L512, L1179) and GNU `gcc 15.2.0` `-O2` SIMD description.
- **Concept Credit (`540ea7e0-afb6-458f-9f29-ce06ceb543ed`, `112.196307 b`, zero code copied):** credits the ideas of `ring64x64` (`fixed_rotate=0`), 1-to-1 invariant counter compaction (`pc0/pc1` drop) + redundant guard drop with `+1` overshoot, and `f13_pre` `u16` narrowing.
- **Changes vs `R9g_v4` (`929cc607`, `112.358286 b`):** `M/N 2560/2048 -> 4096/4096` (`f=0.68`, power-of-2 zero-move merge), `W7_CAP 512 -> 2048` (`H5=0.839`), `P2_MULT 1.05x -> 1.023x` (keeps even `CC20_32w` strictly `> 0.39`), Wave-25 Kissat-optimal `s12_car` (`44/44/64 g` strict `ncw=1`), `f13_8cos_prefix_dag_opt` (`988 g/leaf`), `Table DC-19` `8 x add21 = 1,107 g/dr` fix, `ring64x64` strict `dc=3` (`14 u32 + 1 u64`, `pc0/pc1` dropped), packed `39b ab=5` `rch` stack, `D2/D3/D4/D6/B31/E1`, and full AST re-audit (`ch32=96, maj32=128`, `mode=3 c1_recomp`, `s1p=16+25`, `lo7!=0` 32b setup + `dck_11` 32b UB, `2 rch writes`, `sub4/16=248`, `Gray=122`, `DC-23 sentinel=63`, `v10_hoist_batch=25,174`). `holdout_nonce = null` is an organizer runner property outside participant control.

## 10. Complete Per-Primitive Direct-Component Gate-Decomposition Tables (`Table DC-1..DC-25`)
Basis (`collision-gates-v3`): 2-input `AND`/`OR`/`XOR = 1` g; `NOT`/constants/fixed-wiring = `0` g; `mux1 = 3` g (`select[w] = 3*w` g); `add[32] = 154` g, `add[64] = 314` g, `unsigned_compare[32] = 125` g, `unsigned_compare[64] = 253` g; `ch32 = 96` g, `maj32 = 128` g, `bool_add32_const(tz) = 61 - 2*tz` g. Shared `CALL_RET = 192 + 314 + 192 + 192 + 192 + 3 = 1,085` g exact.

### Table DC-1: `p1_s12_hdr_bool` -- Compile-Time Specialized Branch Header (`13` Disjoint `w15` Buckets, `M6+M2`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `lp0f/lp0d/ls0f/lp1f/lp1d/ls1f/ls1d` (`B<=20`, cap `970*2^35`) | `b0_br=0, b1_br=0`; `dcb=DCONST0[B]`, `dw14b=const` | `0` |
| `mpf/mpd` (`B=22,24`, cap `198*2^35`) | `dcb` `1*mux1` (`3`g) + `dw14b=b1_br` or `0` (`0`g) | `3` |
| `msd` (`B=21,23`, cap `263*2^35`) | `dcb` `1*mux1` (`3`g) + `dw14b` `<=1*mux1` (`3`g) | `6` |
| `hpf/hsf/hsd` (`B=25..31`, cap `330*2^35`) | `dcb` `3*mux1` (`9`g) + `dw14b` `<=1*mux1` (`3`g) | `12` |
| **Total `p1_s12_hdr_bool`** | `P1_WIN * 2^35 * (3*198 + 6*263 + 12*330) = P1_WIN * 2^35 * 6,132` | **`3661815063104315336445917322081730560`** |

### Table DC-2: `p1_s12_b15_bool` -- Pair-Diff `s12_pre_b15_s0` (`30/35` g), `single` (`34/37` g) & Lazy `s12_fill_b15_s1` (`16` g)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `s0 c15p_z=1` (`lp0f+lp0d=360`) | `e0/nce/ep0/ncep(4)+2*nca8_pair(12)+p14/km10(8)+ch/mj(6)` | `30` |
| `s0 c15p_z=0` (`lp1f+lp1d+mpf+mpd+hpf=413`) | `w15p0(1)+e0/nce(2)+nce12p_pair(6)+2*nca8_pair(12)+p14/km10(8)+ch/mj(6)` | `35` |
| `single c15p_z=1` (`ls0f=148`) | `4*5(e12/e12p/a8/a8p)+8(p14/km10)+6(ch/mj)` | `34` |
| `single c15p_z=0` (`n_sng-ls0f=840`) | `w15pb(<=2)+ncw15p(1)+34` (`B=31` strictly lower) | `37` |
| `s12_fill_b15_s1` (`s1p=470` + `1` win overshoot) | `4*2(nce/nca)+4*1(p14/km10)+4*1(ch/mj)` | `16` |
| **Total `p1_s12_b15_bool`** | `P1_WIN * (2^35 * 68,887 + 16)` | **`41136897301381062581093619470350417920`** |

### Table DC-3: `p1_s12_b14_chk_bool` -- Pair-Diff `b14_chk` (`27/36/21/30` g + `25` g Lazy `s=1`, Incl. `mode=3` `c1_recomp`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `pair fix` (`n_fix_p=437`, `mode in 0,1`) | `t_dw(1)+e11/p(3)+a7/p(4)+diff_s(6)+ch/mj(8)+par0/1(5)` | `27` |
| `pair dyn` (`n_dyn_p=336`, `mode=3`) | `27 + lin14(2) + mode=3 c1_recomp(7)` | `36` |
| `single fix` (`n_fix_s=346`, `mode in 0,1`) | `t_dw(1)+e11/p(3)+a7/p(4)+ch/mj(8)+par(5)` | `21` |
| `single dyn` (`n_dyn_s=642`, `mode in 2,3`) | `21 + lin14(2) + <=mode=3 c1_recomp(7)` | `30` |
| `s=1` lazy recompute (`s1p=470` + `1` win overshoot) | `e11_1/p(3)+a7_1/p(4)+ch/mj(8)+p1/s1v/p2(3)+c1_recomp(7)` | `25` |
| **Total `p1_s12_b14_chk_bool`** | `P1_WIN * (2^35 * 62,171 + 25)` | **`37126337946552683154484366988206407680`** |

### Table DC-4: `p1_s12_car_bool` -- Wave-25 Kissat-Optimal `s12_car_p1_c0/c1/dyn` (Strict `ncw=1`: `44/44/64` g, 3-Gate MAJ `ncw14p`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `c0` const `b14=0` (bijection w/ `NEXT`) | `ncw14p(1)+sub3_y0(5)+sub3_dyn(8)+2*add4_opt(14)+ceq16_opt(16)` | `44` |
| `c1` const `b14=1` (bijection w/ `NEXT`) | `ncw14p(1)+sub3_y1(5)+sub3_dyn(8)+2*add4_opt(14)+ceq16_opt(16)` | `44` |
| `dyn` excess (`pdyn=650`, `64-44=20` g) | `tdw_y+e11/p+a7/p(5)+ncw14p_maj(3)+2*sub3_dyn(16)+2*add4(14)+c1(8)+c2(8)+ceq_comb(10)` | `64` |
| Window overshoot (`+1` `pdyn` tick/win) | `64 - 44 = 20` g per `2^35`-outer window | `20/win` |
| **Total `p1_s12_car_bool`** | `P1_WIN * (2^35 * (44*1760 + 20*650) + 20)` | **`54007592026607372877538156008072806400`** |

### Table DC-5: `p1_s12_cnt_ring_bool` -- Nested `ror64 $1` `ring64x64` Counters (`14` `u32` + `1` `u64`, Strict `dc=3`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Every call (`(t32+t64)*2^35 = 2881*2^35`) | `ror64_1`(0g) + `(x & 1ULL)`(1g) + `if dc`(3g) | `4` |
| Mid check (`1/64`: `2881*2^29`) | `ror64_1`(0g) + `(y & 1ULL)`(1g) + `if dc`(3g) | `4` |
| `u32 hi` (`14` ctrs, `1/4096`: `2231*2^23`) | `add32`(154g) + `ucmp32`(125g) + `2*if/latch`(6g) | `285` |
| `u64 hi` (`pdyn`, `1/4096`: `650*2^23`) | `add64`(314g) + `ucmp64`(253g) + `2*if/latch`(6g) | `573` |
| `+1` `pdyn`/`s1p` window overshoot | `(4+4+573) + (4+4+285)` per `2^35` outers | `874/win` |
| **Total `p1_s12_cnt_ring_bool`** | `P1_WIN * ((2881)*(4*2^35+4*2^29) + 2231*2^23*285 + 650*2^23*573 + 874)` | **`7136255210725944730297919868439101440`** |

### Table DC-6: `p1_s12_ctrl_bool` -- `s12` Dispatch, Mode-3 `lin14` Branch & `B=16` Fork Tag (SSA `0-wb`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry `abort_w15` check (`n_all=1761`) | `read abort`(1g) + `if dc`(3g) | `4` |
| Per-child `if (!par)` (`n_all-1=1760`) | `if dc`(3g) | `3` |
| `s=1` lazy guard (`s1p=470`) | `if dc`(3g) | `3` |
| `mode=3` `if (lin14) else` (`dyn=978`) | `if dc`(3g) | `3` |
| `B=16` fork tag UB (`lp0d=204`) | `is_m2 = s ^ b12 ^ 1` (1 XOR x 2) | `2` |
| **Total `p1_s12_ctrl_bool`** | `P1_WIN * 2^35 * (4*1761 + 3*1760 + 3*470 + 3*978 + 2*204) = P1_WIN * 2^35 * 17,076` | **`10197187543634913353742740409632686080`** |

### Table DC-7: `p1_eq14_lo7_bool` -- `D4` `phase1_close_eq14_hit` 7-Bit Preamble (`1,386` g/leaf Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `dw15` `M6/M2` select + `e12/e12p/a8/a8p` | `8 + 4 * 154 (616)` | `624` |
| `ch14_7/ch14p_7` (`7b`!) + `d14` 2b mux | `2 * 14 (28) + 6` | `34` |
| `14x bool_subW(7)` + `5x bool_addW(7)` | `14*29 (406) + 5*28 (140)` | `546` |
| `ch13/mj10/mj9/4xS1,S0_7` + `lo7!=0` branch | `42 + 28 + 56 + 56` | `182` |
| **Total `p1_eq14_lo7_bool`** | `P1_WIN * P1_CAP_EQ14 * 1,386` | **`7035199487676441451185478142766612480`** |

### Table DC-8: `p1_f13_8cos_bool` -- Wave-25 `f13_8cos_prefix_dag_opt` Pure Prefix-Tree DAG (`988` g/leaf Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Shared `ch0_0/ch1_0/mj0_0/mj1_0` (`d7=0, bw=0`) | `7 * 4 * 2` | `56` |
| Prefix nodes `b=0..2` (`2+2+4` nodes) + leaves `b=3..6` (`8` unrolled) | zero-borrow pruning + MSB `b=6` `eq[6]` only + `mask` pack | `932` |
| **Total `p1_f13_8cos_bool`** | `P1_WIN * P1_CAP_EQ14 * 988` | **`5014990688184938061884020494266531840`** |

### Table DC-9: `p1_f13_mid18_bool` -- `D6` `u16 lo11` Pre-Filter (`4,342` g/cos) + `18b` `F13_G2` (`6,910` g/pass)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `lo7_mask!=0` deferred `ch14/p, d5, ds1_15/14, d10, d9, c2_tgt` | `128 + 154 + 192 + 308 + 154 + 154 + 154` | `1,244/cos` |
| `lo11` setup (`e11..cmkp`, `dck_11` 32b UB, `dck11_0/1`) | `180+134+288+90+288+90+924+88` | `2,082/cos` |
| `2x f13_delta_W(11)` + `4x eq11` | `2*466 (932) + 4*21 (84)` | `1,016/cos` |
| `lo11_pass` 32b setup + `6x f13_delta_W(18)` + `8x eq18` | `2,256 + 4,374 + 280` | `6,910/pass` |
| **Total `p1_f13_mid18_bool`** | `P1_WIN * (P1_CAP_F13_MID18 * 4,342 + P1_CAP_F13_LO11_PASS * 6,910)` | **`1647606277787045678315422553106022400`** |

### Table DC-10: `p1_f13_hi32_bool` -- `phase1_close_w13_cand` Full-32b `dA5` Check (`1,944` g/cand Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `e10/e10p/a6/a6p` (`4 * add32`) | `4 * 154` | `616` |
| `ch32*2` (`192`) + `maj32*2` (`256`) + `5*add32` (`770`) + `eq32` (`63`) + mux (`47`) | `192+256+770+63+47` | `1,328` |
| **Total `p1_f13_hi32_bool`** | `P1_WIN * P1_CAP_F13_HI32 * 1,944` | **`5804442635248655004916110317322240`** |

### Table DC-11: `p1_ctrl_we_eq14` -- `s12_b32_core` & `phase1_close_eq14_hit` Guard/Mux (`233` g/leaf)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry guards + `abort_f13` + `u_eq14` `select[32]` | `8 + 96` | `104` |
| `br` mux + `u_eq14 >= 65536` (`125`g) + flags | `126 + 3` | `129` |
| **Total `p1_ctrl_we_eq14`** | `P1_WIN * P1_CAP_EQ14 * 233` | **`1182685050958593692731757869599293440`** |

### Table DC-12: `p1_ctrl_we_outer` -- `phase1_run_outer` Early-Return Guards & `CALL_RET` (`1,089` g/outer)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `CALL_RET` dispatch (`PC/lr` `select[64]` + `PC+4`) | `192 + 314 + 192 + 192 + 192 + 3` | `1,085` |
| Early-return OR-tree + flags | `4` g (`ucmp64` checks live in `p1_outer_int64_ucmp`) | `4` |
| **Total `p1_ctrl_we_outer`** | `P1_OUTERS * 1,089` | **`650312557684376940865884534205317120`** |

### Table DC-13: `p1_ctrl_we_rch` -- `rch_iter_next` / `rch_iter_init` / Caller / `tw` / Global Masked Updates
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `rch_iter_next` body (`2^32 + 66,080`/win) | `12 + select[64](192) + 3*select[32](288) + 7*select[32](672) + mux1(3)` | `1,167` |
| `rch_iter_next` `CALL_RET` (`2^32 + 66,080`/win) | `192+314+192+192+192+3` | `1,085` |
| `rch_iter_init` `CALL_RET` (`66,080`/win) | `192+314+192+192+192+3` | `1,085` |
| `w12/w11/w10` caller loops (`2^32 + 66,080`/win) | `3+1+3+3*96+8` | `303` |
| `tw` `4x-d11` loop (`65,536`/win) | `2*96 + 96 + 6` | `294` |
| Global `c_c2_global` mux (`2^49` total) | `select[64](192) + 3 + 4 + 3` | `202` |
| **Total `p1_ctrl_we_rch`** | `P1_WIN * ((2^32+66080)*(1167+1085+303) + 66080*1085 + 65536*294) + 2^49*202` | **`190724049783825327848536527668772864`** |

### Table DC-14: `p1_rch_mux32_bool` -- `rch_iter_next` `12 x bool_get_bit32` (`1,116` g/iter)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `bool_get_bit32(x, b)` (32:1 mux) | `31 * mux1(3)` = `93` g exact | `93` |
| 12 calls/iter (`x 2^32/win`) | `12 * 93` | **`1,116`** |
| **Total `p1_rch_mux32_bool`** | `P1_WIN * 2^32 * 1,116` | **`83304501190973905648109175869276160`** |

### Table DC-15: `p1_ctrl_we_w987` -- `W[9..7]` Nested `do-while` Masked Updates (`203` g/iter, `W7 cap=2048`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `do-while` + `if` hit + `alive` | `1 + 1 + mux1(3)` | `5` |
| `n_w`, `w`, `ret` masked updates | `select[32](96) + select[32](96) + 2*mux1(6)` | `198` |
| **Total `p1_ctrl_we_w987`** | `2^49 * 4,161 * 2^32 * 203` | **`2042318176179087630356673724416`** |

### Table DC-16: `p1_ctrl_we_ins` -- `insert_core_r41` Guards, `CALL_RET` & `28`-Array Mux (`<=4,096` Attempts)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry guard + `g_p1_ins_attempts` mux | `ge4096(1) + select[32](96) + alive/ret(2)` | `99` |
| `26x u32` + `1x u64` + `1x u16` core array `we`-mux | `26*96 + 192 + 48` | `2,736` |
| `CALL_RET` dispatch | `192+314+192+192+192+3` | `1,085` |
| **Total `p1_ctrl_we_ins`** | `4,096 * (99 + 2,736 + 1,085)` | **`16056320`** |

### Table DC-17: `p1_sort_cores_batcher_bool` -- One-Time Core `Batcher` Sort(`4,096`) (`138,495` CEs x `197` g)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `256x Green16` + merge tree (`2*50,303 + 22,529`) | `15,360 + 100,606 + 22,529` | `138,495 CEs` |
| `CAS_mrg_64(k=21, W=34)` (`4*W + 3*k - 2`) | `4*34 + 3*21 - 2 = 197` g exact | `197 g/CE` |
| **Total `p1_sort_cores_batcher_bool`** | `138,495 * 197` | **`27283515`** |

### Table DC-18: `p2_v10_draw_bool` -- `v10_b0 (t=4, c1=0)` Draw Eval (`35,422` g/dr, Full `ch32=96` + Exact `M4_*`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `r16` (`qhi=14` x2, `ab15_x/ef15_x` hoisted) | `28+64+436+436+154` | `1,118` |
| `r17..r39` (`M4_W17=72, W19=81, S1W24=78, W21=132, S1W27=148, W23=79, S0W15=76, W24|QHI=80, QHI=14`, `ch32=96`, `maj32=128`, `bac(tz)=61-2*tz`) | exact round-by-round sum (`r39=1,707`) | `33,934` |
| `v10_hoist_sub4 / 16` (`15*64+480+14*154+372=3,968`) | `3,968 / 16` | `248` |
| Gray-code `q` basis XOR UB (compile-time const = `0` g NOT) | conservative belt-and-suspenders allowance | `122` |
| **Total `p2_v10_draw_bool`** | `P2_DRAWS * 35,422` | **`130030307705267611817456421140290338816`** |

### Table DC-19: `p2_r40_a0_lo21_bool` -- `bool_r40_a0_lo21_folded` (`1,107` g/dr Exact: `8 x add21`, Wave-25 Fix)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `s1_38, s0_25, S1_e, S0_a` (`21`b) | `4 * (2 * 21)` XOR | `168` |
| `ch_l` (`21`b) + `mj_l` (`21`b) | `3*21 (63) + 4*21 (84)` | `147` |
| `8x bool_addW(21)` (`w40`: 3, `t1`: 3, `t2`: 1, `out`: 1) | `8 * (2 + 19*5 + 2) = 8 * 99` | `792` |
| **Total `p2_r40_a0_lo21_bool`** | `P2_DRAWS * 1,107` | **`4063676546488940383996506640006250496`** |

### Table DC-20: `p2_batcher_sort_bool` -- `batcher_sort_4096_d64` (`138,495` CEs x `193` g / `4,096`-Draw Batch)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Exact CE count (`sort_err=0` KAT) | `256*60 + 2*50,303 + 22,529` | `138,495 CEs` |
| `CAS_sort(k=21, W=33)` (`g_d_buf` shift `12u`) | `lt21(61) + 33*3(99) + 33*1(33)` | `193 g/CE` |
| **Total `p2_batcher_sort_bool`** | `P2_BATCHES * 138,495 * 193` | **`23955374639645627590702115821851770880`** |

### Table DC-21: `p2_batcher_mrg_bool` -- `batcher_merge_4096_4096` (`49,153` CEs x `197` g / `4,096`-Draw Batch)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Power-of-2 zero-move odd-even merge (`mrg_err=0`) | `4,096*12 + 1` | `49,153 CEs` |
| `CAS_mrg(k=21, W=34)` (`g_mrg_buf` shift `13u`) | `lt21(61) + 34*3(102) + 34*1(34)` | `197 g/CE` |
| **Total `p2_batcher_mrg_bool`** | `P2_BATCHES * 49,153 * 197` | **`8678163325456757926924612661661401088`** |

### Table DC-22: `p2_bi_oe_bool` -- Batch Index, Pack & Tag-1 Copy (`185` g/dr Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `bl`/`q` increment + `batch_off` XOR + pack wiring (`0`g) | `21b` XOR + loop ctr | `83` |
| Tag-1 copy into `g_mrg_buf` (`4,096` cores + `4,096` draws) | `34b` wire copy + `select[34]` (`102` g) | `102` |
| **Total `p2_bi_oe_bool`** | `P2_DRAWS * 185` | **`679114870009443514940698941645127680`** |

### Table DC-23: `p2_adj_win4_bool` -- `5`-Register Streaming Shift Window `d=4` (`508` g/dr, Incl. Sentinel Check)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 4 key+tag+valid compares/slot (`8,192` slots) | `4 * (eq21(41) + tag_ne(1) + valid(1) + hit(1) = 44)` | `1,441,792/batch` |
| 64-bit sentinel check (`8,192*63/4,096=126` g/dr) + shift/mux (`30` g/dr) | `156 g/dr * 4,096 dr/batch` | `638,976/batch` |
| **Total `p2_adj_win4_bool`** | `P2_BATCHES * 8,192 * 4 * 44 + P2_DRAWS * 156` | **`1864812724134039489675000337057972224`** |

### Table DC-24: `p2_ctrl_we_batch` -- `phase2_online_r41` / `run_batch` / `verify_match` Control & Caps
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `v10_hoist_batch` (`15*1,430+3,724=25,174` g) + `CALL_RET` + loop (`2^20`/mac) | `25,174 + 1,085 + 1,741` (`SHA256_K[r]` literals) | `28,000/batch` |
| FP dispatch (`x 8,595,838`/mac) | `CALL_RET(1,085) + ucmp32(125) + flags/mux(40)` | `1,250/FP` |
| `F5` output write (`x 16` writes/mac) | `486 g/word, 7,776 g/write, x16 writes/mac` | `7,776/write` |
| **Total `p2_ctrl_we_batch`** | `P2_BATCHES * 28,000 + P2_MAC * (8,595,838 * 1,250 + 16 * 7,776)` | **`34277624073597657365975175096434688`** |

### Table DC-25: `top_level_call_ctrl_bool` -- Top-Level Static Call Dispatch (`3,375` g Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 3 unconditional `CALL_RET` (`phase0/1/2`) | `3 * (192 + 314 + 192 + 192 + 192 + 3)` | `3,255` |
| Top-level FSM / return latch | `21 + 96 + 3` (`120` g) | `120` |
| **Total `top_level_call_ctrl_bool`** | `3,375` | **`3375`** |
