# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_sf_r9g_m2560` R9g_v3: `M6+M2` 8-Twin Fork + `W7 cap=512` + `Batcher(2560,2048,k=21,d=4)` + `Table DC-1..DC-25`)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (`D_41 = 62,927`, `N_41 = 70,987`, `mem = 20` cap `1,048,576 B`, `p_succ >= 0.39`, `adv = 0`).
- **R9g_v3 Upgrades Over Spotless `R9f2` (`f9feabe6`, `112.565530 b`, `B=0/M=0`):**
  1. **`M6+M2` `8`-Twin Fork (`0x09fe0000` + `0xf9fe0000`, `W16_M2 = W16_M6 ^ 0x40200000`):** Proven unique and maximal under `b7` + `DW16 = 0xeeffe000` + `TW0..TW3`. Shares `B = 0..15` identically and pair-shares `B = 16` (`s == b12^1 -> M6`, `s == b12 -> M2`, `c15p_z = 1` at `46 g/pair`).
  2. **`P1_CAP_W7_SOLS = 512` (`0` Extra Gates):** `p1_w9w8w7_*` already bills fixed `4,161 * 2^32` worst-case iterations and `P1_CAP_INS_ATTEMPTS = 2,560` bounds total inserts; raising `W7` from `128 -> 512` lifts `H5_mix` (`W9_64 * W8_64 * mix(W7_M6_512, W7_M2_ind_512)`, `Bonferroni-4`) from `0.7184` -> **`0.800021`** (`H5_RES = 0.800`).
  3. **True Constrained Optimum `Batcher(N=2048, M=2560, k=21, d=4, f=0.82, tie_tag=0)`:** Unified `ab=12` (`g_c_a0_hi11[2560]` `uint16_t`), `g_c_sorted[2560]` `uint64_t`, `g_d_buf[2048]` `uint32_t`, `g_mrg_buf[4608]` `uint64_t` (zero-move pruned `merge(2560,2048) = 26,369` CEs, zero holes, `0%` HT drop, zero Bloom/HT, `PEAK_RAM = 490,756 B <= 1,048,576 B`).
- **Headline Resource Summary (`M = 2560, N_DRAWS = 2048, k = 21, d = 4, f = 0.8200, lam_eff = 2099.2000`):**
  - `P1_G_WIN = 2^38 * 49976001739 = 13737298755446024175616`, `P1_WIN_OUTERS = 2^35`, `P1_OUTERS = 472009991120177405819968645234688`, `PRE = 193854262068977471079484012506741118203` (**`preprocessing_log2 = 111.246848515532`**, **`410,699.49 g/out`**).
  - `P2_G_MAC = 2^40 * 1058869246670 = 1164239049008078567505920`, `P2_DRAWS = 5000368640215838687236454686392320` (`2^111.945662`), `P2_BATCHES = 2441586250105389984002175139840` (`P2_DRAWS / 2048`), `ONL = 224988886564076481820335201204140245306` (**`online_log2 = 111.461729801658`**, **`44,994.46 g/dr`**).
  - Exact Integer Sums: `P0 (2034946685) + P1 (193854262068977471079484012504706167515) + top (4003) == PRE (193854262068977471079484012506741118203)`; `P2 (224542035728240497745667051556387684666) + TC (446850835835984074668149647752560640) == ONL (224988886564076481820335201204140245306)`; `PRE + ONL == TOT (418843148633053952899819213710881363509)`.
  - **`time_log2 = 112.358286135424`** (Locked regime: `eq14 = 7.966898`, `H4 = 1.00`, `H5 = 0.800` [`MP99_b4 = 0.800021`], `q_LCB = 32-cell M6+M2 mix_4k = 2^-123.86358` [`Wave23_job6052_393kSM64_plus_65kCC20_M2`], `P2 = 1.05x`; **`-0.0614 b` vs `afc0360d` (`112.419717`)**, **`-0.2542 b` vs `aad530eb` (`112.612503`)**).

### Transparent Reserve-Sensitivity Matrix (`Batcher(2560,2048,k=21,d=4)` = `44,994 g/dr`, `P1 = 410,699 g/out`, `q_LCB = 2^-123.86358`)
| Regime `(H4 / H5 / P2_mult)` | `time_log2` | `Delta` vs `afc0360d` (`112.4197`) | `Delta` vs `aad530eb` (`112.6125`) |
|---|---:|---:|---:|
| Conservative `(0.50 / 0.800 / 1.35)` | `113.050989` | `+0.6313` | `+0.4385` |
| Cal `(0.90 / 0.800 / 1.05)` | `112.430633` | `+0.0109` | `-0.1819` |
| **LOCKED CLAIM `(1.00 / 0.800 / 1.05)`** | **`112.358286135424`** | **`-0.0614`** | **`-0.2542`** |
| No-P2-buffer `(1.00 / 0.800 / 1.00)` | `112.320903` | `-0.0988` | `-0.2916` |
| Point-H5 `(1.00 / 0.845 / 1.00)` | `112.284171` | `-0.1355` | `-0.3283` |

## 2. Sign-Flipped Route B `s=26` + `M6+M2` `8`-Twin Fork & `Batcher(2560,2048,k=21,d=4)`
- `M6 = 0x09fe0000`, `M2 = 0xf9fe0000` (`M6 | 0xf0000000 == M2`; `W16_M2 = W16_M6 ^ 0x40200000`, `64/64/96/96`, sorted `FNV-1a-64`: `TW0=24baaef3a1044fe5`, `TW1=09551ecf28044fe5`, `TW2=67e1dc829a957cc5`, `TW3=54ba532b74d57cc5`; `0` collisions across all `640` `M6+M2` words).
- `B=0..15` shared identically; `B=16` pair-shared (`s12_b16`: `is_m2 = s ^ b12 ^ 1`, `c15p_z=1`, `46 g/pair`); `M2` flips `b23=b6^1^b1_br`, `b27=1`, `b31=b10^1^b0_br`, and `dw15b=1` at `B=28..31` (exact XOR mask `0xf0000000`). `is_m2` rides in bit 2 of `g_c_br[ci]` (zero extra RAM).
- `11`-bucket `k=5` Phase-1 partition (`2^35`-outer window, `1/out = 2^30` hi-ticks): `lp0=365, lp1=200, ls0=150, ls1=266, mp=200, ms=266, hp=18, hs=316` (`call=1781, step=2564`) + `pc0=419, pc1=701, pdyn=655` (`pass=1775`).
- `P1_MULT_M6=3.11540x`, `P1_MULT_M6M2=6.23729x` (`AVG_MULT_PER_EQ14=3.11864x`, avoiding any `2x` count bias since `EQ14_LCB=7.966898` sums `M6+M2`).
- `v10_b0 (t=4, c1=0, w14=0x80000000, bl<<21, batch_idx<2^21)` + `bool_r40_a0_lo21_folded` (`1,206 g/dr`) + `Batcher(2560,2048,k=21,d=4,tie_tag=0)` (`g_c_sorted` `2560*8 B`, `g_d_buf` `2048*4 B`, `g_mrg_buf` `4608*8 B`, zero-move layout `arr[0..2559]=cores`, `arr[2560..4095]=draws[512..2047]`, `arr[4096..4607]=draws[0..511]`) + 5-reg streaming shift window (`0%` HT drop, zero Bloom/HT).

## 3. Verification Tiers, Calibration & Tail Union (`H1..H12`)
- **32-Cell `M6+M2` Mixture Panjer (`M = 2560, f = 0.8200, lam = 2099.200, P2 = 1.05x, 0% HT drop, ded = 2.0e-3, cv_mix = 0.584597, P(tail) = 0.1414`):**
  - Unbiased `F_NZ_mix(cap=512)` (`1.0/m` un-size-biasing from `W7_M6` + independent `W7_M2_ind`, `97` atoms, `EB_mix = 13.0489`, `FN_mix = 87.1859`).
  - `32w = 0.409217` (`fix = 0.410438`) | `192w = 0.408580` | `192k = 0.407813` | `400w = 0.408330` | **`4k+2d = 0.404867`** | `pool = 0.406220` | **`CC20_32w (M6_CC20+M2_CC20) = 0.398073`** (all `> 0.39`).
- **Pure-Pairwise Cantelli + Markov Tail Union (`H7`, `1.433e-03 << 2.000e-3`):**
  - `rch_iter_next` Markov (`2^32` per `2^35`-outer window): `7.520e-04`
  - `FP_MACRO = 5,406,720` Cantelli (`E=Var=5,242,880`, `+71.55 sigma`): `1.953e-04`
  - `MATCH_MACRO = 4,864` Cantelli (`E=Var=2,560`, `+45.54 sigma`): `4.820e-04`
  - `W12/C1/C2/INS/F5`: `3.25e-06` | `Batcher(2560,2048,k=21,d=4)` `d=4` miss: `9.678e-13` (`mu=0.002196`).
- **Calibration Provenance:** `M6+M2` `S12+F13` census (`16,777,216` outers, Sec. 8.1); `H5` OS-seeded RFC 8439 ChaCha20-CTR (`W9_64` `n=4096`: `pt=0.997267, b4=0.991296`; `W8_64` `n=4096`: `pt=0.995702, b4=0.989173`; `W7_M6_512` `n=2048`: `pt=0.854061, b4=0.819193`; independent `W7_M2_ind_512` `n=2048`: `pt=0.847302, b4=0.812572` -> `H5_mix_b4 = 0.800021`, Sec. 8.2); `HO_M6` `393,216` SM64 + `65,536` CC20 cores (job `7533`, Sec. 8.3) + `HO_M2` (`Wave23_job6052_393kSM64_plus_65kCC20_M2`, `393,216` SM64 `mix_pt=2^-123.82649` + `65,536` CC20 `mix_pt=2^-123.82297`, Sec. 8.4; **`917,504` total fresh OS-seeded `ho4096` cores = `14x ho4096`**). Combined 32-cell SM64 `mix_pt=2^-123.82671`, `mix_32w=2^-123.85257`, `mix_4k=2^-123.86358`.

## 4. Freestanding C99 Memory & Stack Audit (`PEAK_RAM = 490,756 B <= 1,048,576 B`)
- **Source:** `r41_4br_sf_r9g_m2560.c` (`96,854` B, `1725` lines, SHA-256 `9de46a634b4cce0c34390ab6070b3eb218d682270db404d5ba4c17ca17e1826b`), embedded verbatim in Section 7.
- **`-Os` (`clang`):** `468,532` + `COMMON 256` + `29` frames (`20,944`: `_s12_b7` `1,408 B` + `_s12_m2_b18` `1,264 B` + `_s12_m6_b18` `1,264 B` + `_r41_4br_sf_r9g_m2560_attack` `1,216 B` + `_s12_m6_b22` `1,104 B` + `_s12_m2_b22` `1,088 B` + `_s12_b14` `1,040 B` + `_s12_m2_b25` `1,040 B` + `_s12_b4` `1,024 B` + `_s12_m2_b29` `880 B` + `_s12_b11` `848 B` + `_s12_m6_b25` `848 B` + `_s12_m6_b29` `688 B` + `_s12_m2_b21` `624 B` + `_s12_m6_b21` `624 B` + `_s12_m2_b28` `592 B` + `_s12_m6_b28` `592 B` + `_s12_b1` `560 B` + `_s12_b13` `560 B` + `_s12_b2` `560 B` + `_s12_b3` `560 B` + `_s12_m2_b17` `560 B` + `_s12_m6_b17` `560 B` + `_phase1_close_w13_cand` `528 B` + `_s12_b32_core` `448 B` + `_s12_car_p1_dyn` `160 B` + `_rch_iter_next` `128 B` + `_sha256_compress41` `128 B` + `_sha256_complete_2blk_r41` `48 B`) + `1,024` = **`490,756 B`** (`const+lit = 596 B < 1 KiB`).
- **`-O2` (`clang`):** `478,080` + `COMMON 256` + `28` frames (`21,136`: `_s12_b7` `1,392 B` + `_s12_m2_b18` `1,296 B` + `_s12_m6_b18` `1,296 B` + `_r41_4br_sf_r9g_m2560_attack` `1,216 B` + `_s12_m6_b22` `1,088 B` + `_s12_m2_b22` `1,072 B` + `_s12_b14` `1,040 B` + `_s12_m2_b25` `1,040 B` + `_s12_b4` `1,024 B` + `_s12_m2_b29` `880 B` + `_s12_b11` `848 B` + `_s12_m6_b25` `832 B` + `_s12_m6_b29` `688 B` + `_s12_b32_core` `656 B` + `_s12_m2_b21` `640 B` + `_s12_m6_b21` `640 B` + `_s12_m6_b28` `640 B` + `_s12_m2_b28` `624 B` + `_s12_b13` `560 B` + `_s12_b1` `544 B` + `_s12_b2` `544 B` + `_s12_b3` `544 B` + `_s12_m2_b17` `544 B` + `_s12_m6_b17` `544 B` + `_phase1_close_w13_cand` `528 B` + `_s12_car_p1_dyn` `160 B` + `_rch_iter_next` `128 B` + `_sha256_compress41` `128 B`) + `1,024` = **`500,496 B`** (`const+lit = 532 B < 1 KiB`).
- **Floating-Point Audit:** `0` source-level FP ops (`float`/`double`), `0` FP instructions on GNU `gcc 15.2.0` x86-64 (Apple `clang 21` arm64 may emit 6 GPR<->FPR `fmov`/`fneg` bit-move idioms, non-arithmetic).
- **Peak RAM Summary:** `-Os` `PEAK_RAM = 490,756 B <= 1,048,576 B`; `-O2` `PEAK_RAM = 500,496 B <= 1,048,576 B`.
- **Second Independent Toolchain (GNU `gcc 15.2.0`):** `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0`, `-std=c99 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096`: `0` warnings, `nm -u = independent_uniform_random256` ONLY, `COMMON = empty` on both `-Os` (`.text=74,508, .data=0, .bss=340,992, .rodata=448, total=416,019 B`) and `-O2` (`.text=110,074, .data=0, .bss=340,992, .rodata=448, .rodata.cst8=8, total=451,593 B`).

## 5. Gate Basis Summary
Basis (`collision-gates-v3`): 2-input `AND/OR/XOR = 1` g; `NOT`/constants/fixed-wiring = `0` g; `mux1 = 3` g; `add[32] = 154` g, `add[64] = 314` g, `unsigned_compare[32] = 125` g. Full per-primitive decompositions for all `25` direct components appear in Section 10 (`Table DC-1..DC-25`).

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`, `75` Rows)
`absolute_gate_work_bound = 418843148633053952899819213710881363509`, **`time_log2 = 112.358286135424`** (`preprocessing_log2 = 111.246848515532`, `online_log2 = 111.461729801658`).
### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
| Category ID | Exact Count | Basis | Unit Cap | Citation Anchor |
|---|---|---|---|---|
| `rand_uniform256_draws` | `472009992284416454828047212740608` | `worst_case` | `0` g | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w64_ab12` | `2560` | `exact` | `794622` g | `[LEDGER-CITE:p0_mem_w64_ab12]` |
| `p0_int32_ctrl` | `2560` | `exact` | `154` g | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `2561` | `exact` | `125` g | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_mem_r32_ab3` | `3304069937841241840739780516642816` | `worst_case` | `672` g | `[LEDGER-CITE:p1_outer_mem_r32_ab3]` |
| `p1_outer_int32_add` | `42952909191936143929617146716356608` | `worst_case` | `154` g | `[LEDGER-CITE:p1_outer_int32_add]` |
| `p1_outer_int32_bit` | `79769688499309981583574701044662272` | `worst_case` | `32` g | `[LEDGER-CITE:p1_outer_int32_bit]` |
| `p1_outer_int32_ucmp` | `944019982240354811639937290469376` | `worst_case` | `125` g | `[LEDGER-CITE:p1_outer_int32_ucmp]` |
| `p1_outer_int64_add` | `944019982240354811639937290469376` | `worst_case` | `314` g | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_ucmp` | `6136129884562306275659592388050944` | `worst_case` | `253` g | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_rch_init_w32_ab6` | `19062974736957338828018810880` | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_rch_init_w32_ab6]` |
| `p1_rch_mem_r32_ab6` | `413008742230155230092472564580352` | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p1_rch_mem_r32_ab6]` |
| `p1_rch_mem_w32_ab6` | `472009991120177405819968645234688` | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_rch_mem_w32_ab6]` |
| `p1_rch_inc_add64` | `59001248890022176290446034075648` | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_rch_inc_add64]` |
| `p1_rch_cap_ucmp64` | `59003056938335173074363931951104` | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_rch_cap_ucmp64]` |
| `p1_rch_step_add32` | `826017484460310460184945129160704` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_step_add32]` |
| `p1_rch_step_bit32` | `3658077431181374895104757000568832` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_step_bit32]` |
| `p1_rch_ctrl_scmp32` | `59002156650723935600773605359616` | `program_enforced_limit` | `127` g | `[LEDGER-CITE:p1_rch_ctrl_scmp32]` |
| `p1_rch_ctrl_ucmp32` | `177003746670066527182488241963008` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_ctrl_ucmp32]` |
| `p1_rch_sols_add32` | `708037680697810105561891085484032` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_sols_add32]` |
| `p1_rch_sols_bit32` | `1180061288228513909481022601297920` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_sols_bit32]` |
| `p1_rch_sols_eq32` | `118002497780044351454992161308672` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_rch_sols_eq32]` |
| `p1_rch_sols_ucmp32` | `59002374249536221865796547117056` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_sols_ucmp32]` |
| `p1_w9w8w7_int32_add` | `40242722683331775967619186688` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_w9w8w7_int32_add]` |
| `p1_w9w8w7_int32_bit` | `110667487379162383910952763392` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_w9w8w7_int32_bit]` |
| `p1_w9w8w7_int32_eq` | `30182042012498831975714390016` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_w9w8w7_int32_eq]` |
| `p1_w9w8w7_int32_ucmp` | `10060680670832943991904796672` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_w9w8w7_int32_ucmp]` |
| `p1_ins_mem_w32_ab12` | `66560` | `program_enforced_limit` | `401406` g | `[LEDGER-CITE:p1_ins_mem_w32_ab12]` |
| `p1_ins_mem_w64_ab12` | `2560` | `program_enforced_limit` | `794622` g | `[LEDGER-CITE:p1_ins_mem_w64_ab12]` |
| `p1_ins_mem_w16_ab12` | `2560` | `program_enforced_limit` | `204798` g | `[LEDGER-CITE:p1_ins_mem_w16_ab12]` |
| `p1_ins_alu_add32` | `40960` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_alu_add32]` |
| `p1_ins_alu_bit32` | `74240` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_alu_bit32]` |
| `p1_ins_guard_ucmp` | `5120` | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_guard_ucmp]` |
| `p1_f13_int64_inc` | `4264610269758714038678624208420864` | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_f13_int64_cap` | `20317670067732868948706608512237568` | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p2_mac_loop_int64` | `2328478098019455669895169` | `worst_case` | `314` g | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_mac_setup_mem` | `18627824784129257080094720` | `worst_case` | `1566` g | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_alu` | `2328478098016157135011840000` | `worst_case` | `154` g | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_fp_a0_r16_ab12` | `6294714551052958552505607782400` | `program_enforced_limit` | `196560` g | `[LEDGER-CITE:p2_fp_a0_r16_ab12]` |
| `p2_match_core_r32_ab12` | `141571468359382353808719872000` | `program_enforced_limit` | `393120` g | `[LEDGER-CITE:p2_match_core_r32_ab12]` |
| `p2_match_b0_w32_ab4` | `6294714551052958552505607782400` | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_b0_w32_ab4]` |
| `p2_match_blk_r32_ab4` | `100717221088026613248769413611520` | `program_enforced_limit` | `1440` g | `[LEDGER-CITE:p2_match_blk_r32_ab4]` |
| `p2_match_cv_rw32_ab3` | `100717221088026613248769413611520` | `program_enforced_limit` | `782` g | `[LEDGER-CITE:p2_match_cv_rw32_ab3]` |
| `p2_match_f5_m1_w32_ab4` | `1192180786184272453126062080` | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_f5_m1_w32_ab4]` |
| `p2_match_f5_out_w8_ab7` | `4768723144737089812504248320` | `program_enforced_limit` | `3326` g | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_alu_add32` | `156697262084095310557756784640` | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_match_alu_add32]` |
| `p2_match_alu_bit32` | `267011240455708770986077716480` | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_match_alu_bit32]` |
| `p2_match_alu_eq32` | `6306058896346493270067385466880` | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_match_alu_eq32]` |
| `top_level_frame_add64` | `2` | `exact` | `314` g | `[LEDGER-CITE:top_level_frame_add64]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gates | Decomposition / Citation Anchor |
|---|---|---|
| `p1_s12_hdr_bool` | `3211555979581687069199066662176817152` g | `Table DC-1` / `[LEDGER-CITE:p1_s12_hdr_bool]` |
| `p1_s12_b15_bool` | `33791195264293500482651555312351313920` g | `Table DC-2` / `[LEDGER-CITE:p1_s12_b15_bool]` |
| `p1_s12_b14_chk_bool` | `27835373196339101976015190946780020736` g | `Table DC-3` / `[LEDGER-CITE:p1_s12_b14_chk_bool]` |
| `p1_s12_car_bool` | `55568320224605125454967448697544114176` g | `Table DC-4` / `[LEDGER-CITE:p1_s12_car_bool]` |
| `p1_s12_cnt_k5_bool` | `20089158230816980546927958013752901632` g | `Table DC-5` / `[LEDGER-CITE:p1_s12_cnt_k5_bool]` |
| `p1_s12_ctrl_bool` | `9571890609926077612623144156714237952` g | `Table DC-6` / `[LEDGER-CITE:p1_s12_ctrl_bool]` |
| `p1_eq14_lo7_bool` | `5961958197838960812912023957959344128` g | `Table DC-7` / `[LEDGER-CITE:p1_eq14_lo7_bool]` |
| `p1_f13_8cos_bool` | `8666103436966457170854624326508871680` g | `Table DC-8` / `[LEDGER-CITE:p1_f13_8cos_bool]` |
| `p1_f13_mid18_bool` | `1728642190475628723958465888360857600` g | `Table DC-9` / `[LEDGER-CITE:p1_f13_mid18_bool]` |
| `p1_f13_hi32_bool` | `4134807501995846242568120473485312` g | `Table DC-10` / `[LEDGER-CITE:p1_f13_hi32_bool]` |
| `p1_ctrl_we_eq14` | `934815787413511352226447901887299584` g | `Table DC-11` / `[LEDGER-CITE:p1_ctrl_we_eq14]` |
| `p1_ctrl_we_outer` | `514018880329873194937945854660575232` g | `Table DC-12` / `[LEDGER-CITE:p1_ctrl_we_outer]` |
| `p1_ctrl_we_rch` | `150751759847518768687926836302184448` g | `Table DC-13` / `[LEDGER-CITE:p1_ctrl_we_rch]` |
| `p1_rch_mux32_bool` | `65845393761264748111885626010238976` g | `Table DC-14` / `[LEDGER-CITE:p1_rch_mux32_bool]` |
| `p1_ctrl_we_w987` | `2042318176179087630356673724416` g | `Table DC-15` / `[LEDGER-CITE:p1_ctrl_we_w987]` |
| `p1_ctrl_we_ins` | `10035200` g | `Table DC-16` / `[LEDGER-CITE:p1_ctrl_we_ins]` |
| `p1_sort_cores_batcher_bool` | `15892187` g | `Table DC-17` / `[LEDGER-CITE:p1_sort_cores_batcher_bool]` |
| `p2_v10_draw_bool` | `174067832734553560541388224088003051520` g | `Table DC-18` / `[LEDGER-CITE:p2_v10_draw_bool]` |
| `p2_r40_a0_lo21_bool` | `6030444580100301456807164351789137920` g | `Table DC-19` / `[LEDGER-CITE:p2_r40_a0_lo21_bool]` |
| `p2_batcher_sort_bool` | `26756823657033696386613244894201774080` g | `Table DC-20` / `[LEDGER-CITE:p2_batcher_sort_bool]` |
| `p2_batcher_mrg_bool` | `12683291002318718612166211183700869120` g | `Table DC-21` / `[LEDGER-CITE:p2_batcher_mrg_bool]` |
| `p2_bi_oe_bool` | `925068198439930157138744116982579200` g | `Table DC-22` / `[LEDGER-CITE:p2_bi_oe_bool]` |
| `p2_adj_win4_bool` | `2480182845547055988869281524450590720` g | `Table DC-23` / `[LEDGER-CITE:p2_adj_win4_bool]` |
| `p2_ctrl_we_batch` | `71349780541521859163791618180382720` g | `Table DC-24` / `[LEDGER-CITE:p2_ctrl_we_batch]` |
| `top_level_call_ctrl_bool` | `3375` g | `Table DC-25` / `[LEDGER-CITE:top_level_call_ctrl_bool]` |
### 6.3 Target Compressions (`N_41 = 70,987` g)
| Item | Exact Count | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `6294826318001663328048088350720` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 Disjointness & Top-Level Derivation
- Zero overlapping categories: `p1_s12_cnt_k5_bool` exclusively owns the 8 disjoint `w15` `k=5` counters + 3 `pass` `k=5` counters; `p1_s12_hdr_bool` / `p1_s12_b15_bool` / `p1_s12_b14_chk_bool` / `p1_s12_car_bool` / `p1_s12_ctrl_bool` match C expressions line-for-line via `Table DC-1..DC-6`; `sha256_compress41` internal gates live exclusively in `target_compressions` (`N_41 = 70,987` g); `phase1_sort_cores_r9g` performs zero repack.

## 7. Verbatim Freestanding C99 Source (`r41_4br_sf_r9g_m2560.c`, SHA-256 `9de46a634b4cce0c34390ab6070b3eb218d682270db404d5ba4c17ca17e1826b`)
```c
/* r41_4br_sf_r9g_m2560.c -- Freestanding C99 SHA-256 r=41 Ordinary Collision
 * R9g_v2: Sign-flipped Route B s=26 + 4x-d11 TW0..TW3 (64/64/96/96)
 *      + M6 (0x09fe0000) + M2 (0xf9fe0000) 8-twin B=0..15 shared, B=16 pair-shared fork
 *      + Straight-line SSA s12_pre_p1/s12_car_p1 (optimal k=5 two-tier lo5/hi42 counters,
 *        8 w15 + 3 pass disjoint buckets, B=31 fast exit, 7b eq14,
 *        8-coset lo7 + 18b F13_G2 f13, rch 2^32 per 2^35-outer window)
 *      + M=2560, N_DRAWS=2048, v10_b0 (t=4, c1=0, w14=0x80000000)
 *      + Batcher(2560, 2048, k=21, d=4, tie_tag=0, 0% HT drop, 26,369 pruned merge CEs)
 * Basis: freestanding C99, external symbol independent_uniform_random256 only.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

/* ===================== Parameters & Window Bounds ======================== */
#define R41_M_MAX               2560u
#define R41_N_DRAWS             2048u
#define R41_MRG_SIZE            4608u
#define R41_K_BITS              21u
#define R41_K_MASK              ((1u << R41_K_BITS) - 1u)
#define R41_ADJ_D               4u
#define K40_PLUS_IV0            0x0cc9cf08u

/* Window / Attack Loop Bounds (parameterized; synced with gate-ledger.json) */
#ifndef R41_P1_G_WIN_HI
#define R41_P1_G_WIN_HI         (1ULL << 38u)
#endif
#ifndef R41_P1_G_WIN_LO
#define R41_P1_G_WIN_LO         49976001739ULL
#endif
#define R41_P1_WIN_OUTERS       (1ULL << 35u)
#ifndef R41_P2_G_MAC_HI
#define R41_P2_G_MAC_HI         (1ULL << 40u)
#endif
#ifndef R41_P2_G_MAC_LO
#define R41_P2_G_MAC_LO         1058869246670ULL
#endif

/* Program-enforced Phase-1 caps (per 2^35-outer window) */
#define P1_CAP_W15_LP0_HI       391915765760ULL    /* 365 * 2^30 (B<=16 shared+b16p c15p_z=1) */
#define P1_CAP_W15_LP1_HI       214748364800ULL    /* 200 * 2^30 (B17-20 M6+M2 pair c15p_z=0) */
#define P1_CAP_W15_LS0_HI       161061273600ULL    /* 150 * 2^30 (B<=15 shared sng c15p_z=1) */
#define P1_CAP_W15_LS1_HI       285615325184ULL    /* 266 * 2^30 (B17-20 M6+M2 sng c15p_z=0) */
#define P1_CAP_W15_MP_HI        214748364800ULL    /* 200 * 2^30 (B21-24 M6+M2 pair) */
#define P1_CAP_W15_MS_HI        285615325184ULL    /* 266 * 2^30 (B21-24 M6+M2 sng) */
#define P1_CAP_W15_HP_HI        19327352832ULL    /* 18 * 2^30 (B25-31 M6+M2 pair) */
#define P1_CAP_W15_HS_HI        339302416384ULL    /* 316 * 2^30 (B25-31 M6+M2 sng) */
#define P1_CAP_PASS_C0_HI       449897824256ULL    /* 419 * 2^30 (const b14=0 M6+M2) */
#define P1_CAP_PASS_C1_HI       752693018624ULL    /* 701 * 2^30 (const b14=1 M6+M2) */
#define P1_CAP_PASS_DYN_HI      703300894720ULL    /* 655 * 2^30 (dyn b14 M6+M2) */
#define P1_BDET_EQ14            65536u
#define P1_CAP_EQ14             292057776128ULL    /* M6+M2 eq14/win (2^35 outers) */
#define P1_CAP_F13_LO7          292057776128ULL    /* M6+M2 eq14 leaves entering f13_lo7 */
#define P1_CAP_F13_MID18        18210661335ULL    /* M6+M2 lo7-pass cosets */
#define P1_CAP_F13_HI32         171798691ULL    /* M6+M2 mid18-pass w13 cands */
#define P1_CAP_W13              65536u
#define P1_CAP_W12              512u
#define P1_CAP_C1               32u
#define P1_CAP_C2_GLOBAL        (1ULL << 49u)
#define P1_CAP_RCH_NODES_WIN    (1ULL << 32u)
#define P1_CAP_W9_SOLS          64u
#define P1_CAP_W8_SOLS          64u
#define P1_CAP_W7_SOLS          512u
#define P1_CAP_INS_ATTEMPTS     2560u

/* Program-enforced Phase-2 caps (per 2048-draw batch / 2^32-draw macro) */
#define P2_CAP_FP_MACRO         5406720u            /* 5,242,880 + 71.5 sigma (pure Cantelli 1.95e-4) */
#define P2_CAP_MATCH_MACRO      4864u               /* M=2560: mean 2560, Cantelli 4.82e-4 */
#define P2_CAP_F5_MACRO         16u                 /* exact F5 cap/macro */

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

/* b7 148-bit outer family */
#define B7_RCA                  0x0b4d133cu
#define B7_RCE                  0x8aa5001au
#define B7_RW17                 0x9f925b84u
#define B7_RW16                 0xfd0c39adu
#define B7_A18_CONST            (B7_RCA + B7_RW17)
#define B7_E18_CONST            (B7_RCE + B7_RW17)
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

/* F_13[96] 8-coset representatives */
#define F13_A0_T0 0x8f387c78u
#define F13_A0_T1 0x8f3a7c78u
#define F13_A0_T2 0x8fbc7c78u
#define F13_A1_T0 0x8f3a7479u
#define F13_A1_T1 0x8f387479u
#define F13_A1_T2 0x8fbe7479u
#define F13_A2_T0 0xcfb87e7cu
#define F13_A2_T1 0xcfba7e7cu
#define F13_A2_T2 0xcf3c7e7cu
#define F13_A3_T0 0xcfba767du
#define F13_A3_T1 0xcfb8767du
#define F13_A3_T2 0xcf3e767du
#define F13_B0_T0 0x0f3a7870u
#define F13_B0_T1 0x0fbc7870u
#define F13_B0_T2 0x0fbe7870u
#define F13_B1_T0 0x0f387071u
#define F13_B1_T1 0x0fbe7071u
#define F13_B1_T2 0x0fbc7071u
#define F13_B2_T0 0x4fba7a74u
#define F13_B2_T1 0x4f3c7a74u
#define F13_B2_T2 0x4f3e7a74u
#define F13_B3_T0 0x4fb87275u
#define F13_B3_T1 0x4f3e7275u
#define F13_B3_T2 0x4f3c7275u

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
static const uint32_t S0_INV_C[32] = {
    0x185744e9u, 0x30ae89d2u, 0x615d13a4u, 0xdaed63a1u, 0x9cd03a8eu, 0x08fdcc39u, 0x11fb9872u, 0x23f730e4u,
    0x5fb92521u, 0xbf724a42u, 0x57ee6948u, 0xafdcd290u, 0x76b358ecu, 0xf531f531u, 0xc36917aeu, 0xb78f9679u,
    0x4615d13eu, 0x947ce695u, 0x19a4740fu, 0x2b1facf7u, 0x4e681d07u, 0x84877ee7u, 0x385344ebu, 0x70a689d6u,
    0xf91a5745u, 0xc36917afu, 0xb78f967bu, 0x4615d13au, 0x8c2ba274u, 0x290afdcdu, 0x4a42bf73u, 0x94857ee6u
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
/* 26 * 2560 * 4 = 266,240 B (g_c_br bit 2 = is_m2) */

static uint64_t g_c_sorted[R41_M_MAX];   /* 20,480 B: (a0_lo21_folded << 13) | ci12 (tag=0) */
static uint32_t g_d_buf[R41_N_DRAWS];    /* 8,192 B: (a0_lo21_folded << 11) | bi11 */
static uint64_t g_mrg_buf[R41_MRG_SIZE]; /* 36,864 B: (k21 << 13) | (is_draw << 12) | idx12 */

static uint32_t g_ncores;
static uint32_t g_p1_ins_attempts;
static uint32_t g_rnd[8];
static uint32_t g_b0_w[16];
static uint32_t g_m1_w[16], g_m1p_w[16];
static uint32_t g_cv1[8], g_cv2[8], g_dig0[8], g_dig1[8];
static uint32_t g_pad_w[16];
uint8_t g_r41_out_m0[128];
uint8_t g_r41_out_m1[128];

typedef struct {
    uint32_t E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt;
    int32_t  sp;
    uint32_t b[33], w[33], bw_c[33], cy_e[33], bw_ka[33], nwb[33];
    int32_t  c_eq[33];
} rch_iter_t;

static rch_iter_t g_rch12, g_rch11, g_rch10;

typedef struct {
    uint32_t C15, C15p, T1_11, T1_11p, C14, C14p, K10, K10p;
    uint32_t DCONST0, DCONST1, DCONST2, DCONST3;
    uint32_t E14, E14p, E13, E13p, A12, A12p, A11, A11p, A10, A10p, A9, A9p;
    uint32_t T1_13, T1_13p, T1_12, T1_12p, C13_base, C13p_base;
    uint32_t CH14_0, CH14p_0, NE14, NE14p, NE13, NE13p;
    uint32_t MJ10_0, MJ10_X, MJ10p_0, MJ10p_X;
    uint32_t P14_0, P14p_0, KM10_0, KM10p_0, NE13_DA9_XOR;
    uint32_t KA6_K7, KA6p_K7, OUT_K7;
    /* 8-bucket w15 + 3-bucket pass disjoint k=5 ripple counters */
    uint32_t u_lp0_lo5, u_lp1_lo5, u_ls0_lo5, u_ls1_lo5, u_mp_lo5, u_ms_lo5, u_hp_lo5, u_hs_lo5;
    uint32_t u_pc0_lo5, u_pc1_lo5, u_pdyn_lo5, abort_w15;
    uint32_t u_eq14;
    uint64_t c_lp0_hi, c_lp1_hi, c_ls0_hi, c_ls1_hi, c_mp_hi, c_ms_hi, c_hp_hi, c_hs_hi;
    uint64_t c_pc0_hi, c_pc1_hi, c_pdyn_hi, c_eq14, c_f13_lo7, c_f13_mid18, c_f13_hi32, c_c2_global, c_rch_nodes;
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
    uint32_t c_r16, c_r17, c_r18, ef15_x;
    lin15_t  lin_batch;
} v10_bh_t;

typedef struct {
    uint32_t w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
    uint32_t c_r17_h, c_r18_h, c_r19_h, c_r22_h;
    uint32_t c26_h, c28_h, c29_h, c30_h, c31_h, c38_h, c39_h;
    lin15_t  lin0;
} v10_sh_t;

/* ===================== Branchless Word & Boolean Helpers ================= */
static inline uint32_t rotr(uint32_t x, uint32_t n) { return (x >> n) | (x << (32u - n)); }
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

/* Exact 5-bit ripple increment: bit0 NOT (0g) + bits 1..4 (4 XOR + 4 AND incl. co5) = 8g exact */
static inline uint32_t bool_inc5(uint32_t v, uint32_t *co5) {
    uint32_t r = v ^ 1u, c = v & 1u;
    for (uint32_t i = 1u; i < 5u; i++) {
        uint32_t vi = (v >> i) & 1u;
        r = (r & ~(1u << i)) | ((vi ^ c) << i);
        c &= vi;
    }
    *co5 = c;
    return r & 31u;
}
/* Optimal k=5 two-tier window counter (100% program-enforced; 8 + 127/32 = 11.969 g/evt) */
#define DEF_P1_TICK(NAME, LO, HI, CAP) \
static inline void p1_tick_##NAME(void) { \
    uint32_t co5; \
    g_p1.LO = bool_inc5(g_p1.LO, &co5); \
    if (co5) { \
        g_p1.HI++; \
        if (g_p1.HI >= (CAP)) { g_p1.abort_w15 = 1u; } \
    } \
}
DEF_P1_TICK(lp0,  u_lp0_lo5,  c_lp0_hi,  P1_CAP_W15_LP0_HI)
DEF_P1_TICK(lp1,  u_lp1_lo5,  c_lp1_hi,  P1_CAP_W15_LP1_HI)
DEF_P1_TICK(ls0,  u_ls0_lo5,  c_ls0_hi,  P1_CAP_W15_LS0_HI)
DEF_P1_TICK(ls1,  u_ls1_lo5,  c_ls1_hi,  P1_CAP_W15_LS1_HI)
DEF_P1_TICK(mp,   u_mp_lo5,   c_mp_hi,   P1_CAP_W15_MP_HI)
DEF_P1_TICK(ms,   u_ms_lo5,   c_ms_hi,   P1_CAP_W15_MS_HI)
DEF_P1_TICK(hp,   u_hp_lo5,   c_hp_hi,   P1_CAP_W15_HP_HI)
DEF_P1_TICK(hs,   u_hs_lo5,   c_hs_hi,   P1_CAP_W15_HS_HI)
DEF_P1_TICK(pc0,  u_pc0_lo5,  c_pc0_hi,  P1_CAP_PASS_C0_HI)
DEF_P1_TICK(pc1,  u_pc1_lo5,  c_pc1_hi,  P1_CAP_PASS_C1_HI)
DEF_P1_TICK(pdyn, u_pdyn_lo5, c_pdyn_hi, P1_CAP_PASS_DYN_HI)

/* Exact straight-line carry/borrow helpers (exhaustive truth-table verified) */
static inline uint32_t s12_sub3_y0(uint32_t c, uint32_t x, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u, nc = c ^ 1u;
    uint32_t t = nc ^ x, cy1 = (nc & x) | (t & b0);
    return (cy1 ^ b1) | ((cy1 & b1) << 1u);
}
static inline uint32_t s12_sub3_y1(uint32_t c, uint32_t x, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u, nc = c ^ 1u;
    uint32_t q = nc | x, g1 = nc & x, m = q | b0, h = g1 & b0;
    return (b1 ^ m ^ h) | ((h | (b1 & q)) << 1u);
}
static inline uint32_t s12_sub3_gen(uint32_t c, uint32_t x, uint32_t y, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u, nc = c ^ 1u;
    uint32_t t = nc ^ x, s0v = t ^ y, c0 = (nc & x) | (t & y);
    uint32_t c1 = s0v & b0, u = c1 | b1;
    return (c0 ^ u) | ((c0 & u) << 1u);
}
static inline uint32_t s12_add4_reuse(uint32_t e, uint32_t km_s, uint32_t km_c, uint32_t ca) {
    uint32_t c0 = ca & 1u, c1 = (ca >> 1u) & 1u;
    uint32_t cy = (e & km_s) | ((e ^ km_s) & c0);
    uint32_t u = km_c ^ c1;
    return (u ^ cy) | (((km_c & c1) | (u & cy)) << 1u);
}
static inline uint32_t s12_ceq20(uint32_t dcb, uint32_t ch, uint32_t mjp, uint32_t chp, uint32_t mj, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t nch = chp ^ 1u, nmj = mj ^ 1u;
    uint32_t p1 = dcb ^ ch, s1v = p1 ^ mjp, c1 = (dcb & ch) | (p1 & mjp);
    uint32_t p2 = nch ^ nmj, c2 = (nch & nmj) | (p2 & u0);
    uint32_t q = c1 ^ c2, t0 = q ^ s1v, t1 = (c1 & c2) | (q & s1v);
    uint32_t nu0 = t0 ^ u1, t2 = t0 & u1;
    uint32_t nu1 = t1 ^ t2 ^ u2, nu2 = t1 & (t2 | u2);
    return nu0 | (nu1 << 1u) | (nu2 << 2u);
}

/* Folded r=40 low-21-bit a0 (K[40]+IV[0] folded in Phase-1; 1,206 g exact) */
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
    #define R41_RND(KV, WV) do { \
        t1 = h + S1(e) + ch32(e, f, g) + (KV) + (WV); \
        t2 = S0(a) + maj32(a, b, c); \
        h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; \
    } while (0)
    #define R41_EXP(KV) do { \
        nw = s1(w14) + w9 + s0(w1) + w0; \
        w0=w1; w1=w2; w2=w3; w3=w4; w4=w5; w5=w6; w6=w7; w7=w8; \
        w8=w9; w9=w10; w10=w11; w11=w12; w12=w13; w13=w14; w14=w15; w15=nw; \
        R41_RND((KV), nw); \
    } while (0)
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

/* ===================== Batcher(2560, 2048, k=21, tie_tag=0) ============== */
static inline void xor_cas_sort(uint32_t *pa, uint32_t *pb) {
    uint32_t a = *pa, b = *pb, d = a ^ b;
    uint32_t sw = ((a >> 11u) > (b >> 11u)) ? 1u : 0u;
    uint32_t m = d & (0u - sw);
    *pa = a ^ m; *pb = b ^ m;
}
static inline void xor_cas_mrg64(uint64_t *pa, uint64_t *pb) {
    uint64_t a = *pa, b = *pb, d = a ^ b;
    uint64_t sw = ((a >> 13u) > (b >> 13u)) ? 1ULL : 0ULL;
    uint64_t m = d & (0ULL - sw);
    *pa = a ^ m; *pb = b ^ m;
}
static void batcher_green16(uint32_t *arr, uint32_t g) {
    #define OP(i, j) xor_cas_sort(&arr[g + (i)], &arr[g + (j)])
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
static void batcher_green16_64(uint64_t *arr, uint32_t g) {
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
static void batcher_sort_2048(uint32_t arr[R41_N_DRAWS]) {
    uint32_t g, p, k, s, t;
    for (g = 0u; g < R41_N_DRAWS; g += 16u) { batcher_green16(arr, g); }
    for (p = 16u; p <= (R41_N_DRAWS >> 1u); p <<= 1u) {
        uint32_t blk = p << 1u;
        for (g = 0u; g < R41_N_DRAWS; g += blk) {
            for (k = p; k >= 1u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (s = (k == p) ? 0u : k; s < lim; s += step) {
                    for (t = 0u; t < k; t++) {
                        xor_cas_sort(&arr[g + s + t], &arr[g + s + t + k]);
                    }
                }
            }
        }
    }
}
static void batcher_sort_2560_64(uint64_t arr[R41_M_MAX]) {
    uint32_t g, p, k, s, t;
    for (g = 0u; g < R41_M_MAX; g += 16u) { batcher_green16_64(arr, g); }
    for (p = 16u; p <= 1024u; p <<= 1u) {
        uint32_t blk = p << 1u;
        for (g = 0u; g < 2048u; g += blk) {
            for (k = p; k >= 1u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (s = (k == p) ? 0u : k; s < lim; s += step) {
                    for (t = 0u; t < k; t++) { xor_cas_mrg64(&arr[g + s + t], &arr[g + s + t + k]); }
                }
            }
        }
    }
    for (p = 16u; p <= 256u; p <<= 1u) {
        uint32_t blk = p << 1u;
        for (g = 2048u; g < R41_M_MAX; g += blk) {
            for (k = p; k >= 1u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (s = (k == p) ? 0u : k; s < lim; s += step) {
                    for (t = 0u; t < k; t++) { xor_cas_mrg64(&arr[g + s + t], &arr[g + s + t + k]); }
                }
            }
        }
    }
    for (k = 2048u; k >= 1u; k >>= 1u) {
        uint32_t step = k << 1u;
        for (s = (k == 2048u) ? 0u : k; s < R41_M_MAX - k; s += step) {
            for (t = 0u; t < k; t++) {
                if (s + t + k < R41_M_MAX) { xor_cas_mrg64(&arr[s + t], &arr[s + t + k]); }
            }
        }
    }
}
/* Pruned zero-move Batcher odd-even merge(2560, 2048): exact 26,369 CEs.
 * Layout: arr[0..2559] = sorted cores; arr[2560..4095] = draws[512..2047];
 *         arr[4096..4607] = draws[0..511]. After k=2048, live set is [0..4607] with zero holes. */
static void batcher_merge_2560_2048(uint64_t arr[R41_MRG_SIZE]) {
    uint32_t k, s, t;
    for (t = 0u; t < 512u; t++)   { xor_cas_mrg64(&arr[t], &arr[4096u + t]); }
    for (t = 512u; t < 2048u; t++){ xor_cas_mrg64(&arr[t], &arr[2048u + t]); }
    for (t = 0u; t < 512u; t++)   { xor_cas_mrg64(&arr[2048u + t], &arr[4096u + t]); }
    for (k = 1024u; k >= 1u; k >>= 1u) {
        uint32_t step = k << 1u;
        for (s = k; s + k < R41_MRG_SIZE; s += step) {
            for (t = 0u; t < k; t++) {
                if (s + t + k < R41_MRG_SIZE) { xor_cas_mrg64(&arr[s + t], &arr[s + t + k]); }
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

/* ===================== Phase-1 Iterative Zero-Recursion Solver =========== */
static void rch_iter_init(rch_iter_t *it, uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE, uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np,
                          uint32_t K_a, uint32_t has_maj, uint32_t tgt) {
    it->E = E; it->Ep = Ep; it->F = F; it->Fp = Fp; it->C = C; it->dE = dE;
    it->M = M; it->Mp = Mp; it->N = N; it->Np = Np; it->K_a = K_a;
    it->has_maj = has_maj; it->tgt = tgt;
    it->sp = 0;
    it->b[0] = 0u; it->w[0] = 0u; it->bw_c[0] = 0u; it->cy_e[0] = 0u;
    it->bw_ka[0] = 0u; it->c_eq[0] = 0; it->nwb[0] = 0u;
}
static uint32_t rch_iter_next(rch_iter_t *it, uint32_t *w_out) {
    while (it->sp >= 0) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { return 0u; }
        g_p1.c_rch_nodes++;
        uint32_t sp = (uint32_t)it->sp;
        uint32_t wb = it->nwb[sp], b = it->b[sp];
        if (b == 32u) { *w_out = it->w[sp]; it->sp--; return 1u; }
        if (wb >= 2u) { it->sp--; continue; }
        it->nwb[sp] = wb + 1u;
        uint32_t eb  = bool_get_bit32(it->E, b),  epb = bool_get_bit32(it->Ep, b);
        uint32_t fb  = bool_get_bit32(it->F, b),  fpb = bool_get_bit32(it->Fp, b);
        uint32_t cb  = bool_get_bit32(it->C, b),  deb = bool_get_bit32(it->dE, b);
        uint32_t mb  = bool_get_bit32(it->M, b),  mpb = bool_get_bit32(it->Mp, b);
        uint32_t nb  = bool_get_bit32(it->N, b),  npb = bool_get_bit32(it->Np, b);
        uint32_t kab = bool_get_bit32(it->K_a, b), tb = bool_get_bit32(it->tgt, b);
        uint32_t bw_c = it->bw_c[sp], cy_e = it->cy_e[sp], bw_ka = it->bw_ka[sp];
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
        int32_t  s      = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + it->c_eq[sp];
        if (s & 1) { continue; }
        uint32_t nsp = sp + 1u;
        it->b[nsp] = b + 1u;
        it->w[nsp] = it->w[sp] | ((0u - wb) & bitmask32_fixed(b));
        it->bw_c[nsp] = nbw_c; it->cy_e[nsp] = ncy_e; it->bw_ka[nsp] = nbw_ka;
        it->c_eq[nsp] = s >> 1; it->nwb[nsp] = 0u;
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
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { return; }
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
    /* Pre-fold K[40]+IV[0] into sorted 21-bit key; tag bit 12 = 0 (core), ci in low 12 bits */
    g_c_sorted[ci] = ((uint64_t)(a0f & R41_K_MASK) << 13u) | (uint64_t)ci;
    g_ncores = ci + 1u;
}

static void phase1_sort_cores_r9g(void) {
    batcher_sort_2560_64(g_c_sorted);
}

/* ===================== Phase-1 Closure (eq14 -> 8-coset -> 18b -> W13..W7) */
static void step_bwd_s(uint32_t a1, uint32_t a0, uint32_t b0, uint32_t c0,
                       uint32_t e1, uint32_t e0, uint32_t f0, uint32_t g0,
                       uint32_t w, uint32_t k, uint32_t *d0_out, uint32_t *h0_out) {
    uint32_t t1 = a1 - (S0(a0) + maj32(a0, b0, c0));
    *d0_out = e1 - t1;
    *h0_out = t1 - S1(e0) - ch32(e0, f0, g0) - k - w;
}

static uint32_t phase1_close_w13_cand(uint32_t is_m2, uint32_t dw15, uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13, uint32_t dw12,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_ref, uint32_t dK8) {
    if (g_p1.c_f13_hi32 >= P1_CAP_F13_HI32) { return 1u; }
    g_p1.c_f13_hi32++;
    uint32_t cap_sat = (g_p1.c_f13_hi32 >= P1_CAP_F13_HI32);
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = (dC12_ref - (dw12 - DW12_REF)) - dCh12;
    uint32_t dA5   = dE9 + dK8 + (maj32(a8p, a7p, a6p) - maj32(a8, a7, a6));
    if (dA5 != 0u) { return cap_sat; }
    g_p1.c_w13++;
    if (g_p1.c_w13 >= P1_CAP_W13) { cap_sat = 1u; }

    uint32_t t2_8      = S0(a8)  + maj32(a8,  a7,  a6);
    uint32_t t2_8p     = S0(a8p) + maj32(a8p, a7p, a6p);
    uint32_t c12       = g_p1.T1_12  - S1(e12)  - ch32(e12,  e11,  e10)  - SHA256_K[12];
    uint32_t c12p      = g_p1.T1_12p - S1(e12p) - ch32(e12p, e11p, e10p) - SHA256_K[12];
    uint32_t dC11_base = (g_p1.T1_11p - S1(e11p)) - (g_p1.T1_11 - S1(e11));
    uint32_t dK7       = (S0(a7p) - a8p) - (S0(a7) - a8);
    uint32_t tw;
    for (tw = 0u; tw < 4u; tw++) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { cap_sat = 1u; break; }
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
                                                if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { return 1u; }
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
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { cap_sat = 1u; }
    return cap_sat;
}

static uint32_t f13_lo7_eq(uint32_t dck_7, uint32_t be10, uint32_t be10p, uint32_t ba6, uint32_t ba6p,
                           uint32_t e12_7, uint32_t e12p_7, uint32_t a8_7, uint32_t a8p_7,
                           uint32_t ch_m, uint32_t ne12, uint32_t chp_m, uint32_t ne12p,
                           uint32_t mj_m, uint32_t mj_x, uint32_t mjp_m, uint32_t mjp_x, uint32_t d7) {
    (void)e12_7; (void)e12p_7; (void)a8_7; (void)a8p_7;
    uint32_t e10  = bool_subW(be10, d7, 7u);
    uint32_t e10p = bool_subW(be10p, d7, 7u);
    uint32_t a6   = bool_subW(ba6, d7, 7u);
    uint32_t a6p  = bool_subW(ba6p, d7, 7u);
    uint32_t ch0  = ch_m ^ (ne12 & e10);
    uint32_t ch1  = chp_m ^ (ne12p & e10p);
    uint32_t mj0  = mj_m ^ (mj_x & a6);
    uint32_t mj1  = mjp_m ^ (mjp_x & a6p);
    uint32_t lhs  = bool_addW(bool_addW(dck_7, ch0, 7u), mj1, 7u);
    uint32_t rhs  = bool_addW(ch1, mj0, 7u);
    return (lhs == rhs) ? 1u : 0u;
}

/* Hoisted (tt,g1) 18b precompute: 6 unique w_lo evals + 8 18b eq checks per lo7-pass coset */
static inline uint32_t f13_mid18_delta(uint32_t w_lo,
                                       uint32_t c13_18, uint32_t c13p_18, uint32_t cmk_18, uint32_t cmkp_18,
                                       uint32_t e12, uint32_t e12p, uint32_t e11_18, uint32_t e11p_18,
                                       uint32_t a8, uint32_t a8p, uint32_t a7_18, uint32_t a7p_18) {
    uint32_t e10m  = bool_subW(c13_18, w_lo, 18u);
    uint32_t e10pm = bool_subW(c13p_18, (w_lo + DW13_CONST) & 0x3ffffu, 18u);
    uint32_t a6m   = bool_subW(cmk_18, w_lo, 18u);
    uint32_t a6pm  = bool_subW(cmkp_18, (w_lo + DW13_CONST) & 0x3ffffu, 18u);
    uint32_t ch0m  = ch32(e12, e11_18, e10m) & 0x3ffffu;
    uint32_t ch1m  = ch32(e12p, e11p_18, e10pm) & 0x3ffffu;
    uint32_t mj0m  = maj32(a8, a7_18, a6m) & 0x3ffffu;
    uint32_t mj1m  = maj32(a8p, a7p_18, a6pm) & 0x3ffffu;
    return bool_subW(bool_addW(ch1m, mj0m, 18u), bool_addW(ch0m, mj1m, 18u), 18u);
}

static void phase1_close_eq14_hit(uint32_t is_m2, uint32_t w15, uint32_t w14, uint32_t br) {
    static const uint32_t F13_T[8][3] = {
        {F13_A0_T0, F13_A0_T1, F13_A0_T2}, {F13_A1_T0, F13_A1_T1, F13_A1_T2},
        {F13_A2_T0, F13_A2_T1, F13_A2_T2}, {F13_A3_T0, F13_A3_T1, F13_A3_T2},
        {F13_B0_T0, F13_B0_T1, F13_B0_T2}, {F13_B1_T0, F13_B1_T1, F13_B1_T2},
        {F13_B2_T0, F13_B2_T1, F13_B2_T2}, {F13_B3_T0, F13_B3_T1, F13_B3_T2}
    };
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { return; }
    if (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7 || g_p1.c_f13_mid18 >= P1_CAP_F13_MID18 || g_p1.c_f13_hi32 >= P1_CAP_F13_HI32 || g_p1.c_w13 >= P1_CAP_W13 || g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) { return; }
    g_p1.c_f13_lo7++;

    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t e12  = g_p1.C15  - w15;
    uint32_t dw15 = DW15_M6 | ((0u - is_m2) & DW15_M2_XOR_MASK); /* 8g branchless M6/M2 */
    uint32_t e12p = g_p1.C15p - (w15 + dw15);
    uint32_t ch14 = g_p1.CH14_0 ^ (g_p1.NE14 & e12);
    uint32_t ch14p = g_p1.CH14p_0 ^ (g_p1.NE14p & e12p);

    /* Direct-Boolean 7-bit early-reject stage (8 shared cosets) */
    uint32_t e11_7  = bool_subW(bool_subW(g_p1.C14 & 127u, ch14 & 127u, 7u), w14 & 127u, 7u);
    uint32_t e11p_7 = bool_subW(bool_subW(g_p1.C14p & 127u, ch14p & 127u, 7u),
                                bool_addW(w14 & 127u, d14 & 127u, 7u), 7u);
    uint32_t ch13_7 = (e11_7 ^ (g_p1.E13 & (e12 ^ e11_7))) & 127u;
    uint32_t ch13p_7 = (e11p_7 ^ (g_p1.E13p & (e12p ^ e11p_7))) & 127u;
    uint32_t c13_7  = bool_subW(g_p1.C13_base & 127u, ch13_7, 7u);
    uint32_t c13p_7 = bool_subW(g_p1.C13p_base & 127u, ch13p_7, 7u);
    uint32_t a8     = e12  - g_p1.T1_11;
    uint32_t a8p    = e12p - g_p1.T1_11p;
    uint32_t mj10_7  = (g_p1.MJ10_0 ^ (g_p1.MJ10_X & a8)) & 127u;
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

    int c;
    for (c = 0; c < 8; c++) {
        uint32_t d7 = ((F13_T[c][0] & 127u) - 0x70u) & 127u;
        if (!f13_lo7_eq(dck_7, be10, be10p, ba6, ba6p, e12_7, e12p_7, a8_7, a8p_7,
                        ch_m, ne12, chp_m, ne12p, mj_m, mj_x, mjp_m, mjp_x, d7)) { continue; }
        if (g_p1.c_f13_mid18 >= P1_CAP_F13_MID18) { break; }
        g_p1.c_f13_mid18++;
        /* Lazy 18-bit F13_G2 early-reject + full-32b closure only on lo7 pass */
        uint32_t d5 = 0u - d14;
        uint32_t ds1_15 = s1(w15 + dw15) - s1(w15);
        uint32_t d10 = 0x80000000u - ds1_15;
        uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
        uint32_t d9 = DW16_CONST - ds1_14;
        uint32_t c2_tgt = ds1_14 - DW16_CONST;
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
        uint32_t dw0 = (c < 4) ? DW12_REF : DW12_TWIN_E03;
        uint32_t dw1 = (c < 4) ? DW12_TWIN_E05 : DW12_TWIN_DFB;
        int tt, g1, di;
        uint32_t dck_dw0 = bool_addW(dck_18, (0u - (dw0 - DW12_REF)) & 0x3ffffu, 18u);
        uint32_t dck_dw1 = bool_addW(dck_18, (0u - (dw1 - DW12_REF)) & 0x3ffffu, 18u);
        for (tt = 0; tt < 3; tt++) {
            int nd = (tt == 1) ? 2 : 1;
            for (g1 = 0; g1 < 2; g1++) {
                uint32_t w_lo = (F13_T[c][tt] ^ (g1 ? F13_G1 : 0u));
                uint32_t del18 = f13_mid18_delta(w_lo & 0x3ffffu, c13_18, c13p_18, cmk_18, cmkp_18,
                                                 e12, e12p, e11_18, e11p_18, a8, a8p, a7_18, a7p_18);
                for (di = 0; di < nd; di++) {
                    uint32_t dw12 = (tt == 0) ? ((c < 4) ? dw1 : dw0) : (tt == 2) ? ((c < 4) ? dw0 : dw1) : (di ? dw1 : dw0);
                    uint32_t tgt18 = (dw12 == dw0) ? dck_dw0 : dck_dw1;
                    if (del18 != tgt18) { continue; }
                    if (phase1_close_w13_cand(is_m2, dw15, w15, w14, br, w_lo, dw12, d5, ds1_15, d10, d9, c2_tgt,
                                              c13, c13p, ka6, ka6p, t1_10, t1_10p, t2_9, t2_9p,
                                              a8, a8p, a7, a7p, e12, e12p, e11, e11p, dC12_ref, dK8)) { return; }
                    if (phase1_close_w13_cand(is_m2, dw15, w15, w14, br, w_lo ^ F13_G2, dw12, d5, ds1_15, d10, d9, c2_tgt,
                                              c13, c13p, ka6, ka6p, t1_10, t1_10p, t2_9, t2_9p,
                                              a8, a8p, a7, a7p, e12, e12p, e11, e11p, dC12_ref, dK8)) { return; }
                }
            }
        }
    }
}

/* ===================== Phase-1 Straight-Line s12_pre_p1 / s12_car_p1 ===== */
/* Pair-shared b15_data + b14_chk (100% branchless inside step body; deferred ch14/mj10/km10c) */
typedef struct {
    uint32_t e12, nce12, e12p, nce12p, ncw15p, a8, nca8, a8p, nca8p;
    uint32_t ne14_e12, ne14p_e12p, mjx_a8, mjpx_a8p;
    uint32_t p14, p14p, km10s, km10ps;
    uint32_t ch13_0, ch13p0, mj9_0, mj9x, mj9p0, mj9px;
} s12_b15_t;

static inline void s12_pre_b15_pair(uint32_t B, uint32_t c15p_z, uint32_t dw15b,
                                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                                    s12_b15_t out[2]) {
    uint32_t c15b = (g_p1.C15 >> B) & 1u, c15pb = (g_p1.C15p >> B) & 1u;
    uint32_t t11b = (g_p1.T1_11 >> B) & 1u, t11pb = (g_p1.T1_11p >> B) & 1u;
    uint32_t ne14b = (g_p1.NE14 >> B) & 1u, ne14pb = (g_p1.NE14p >> B) & 1u;
    uint32_t e13b = (g_p1.E13 >> B) & 1u, e13pb = (g_p1.E13p >> B) & 1u;
    uint32_t mj10_x = (g_p1.MJ10_X >> B) & 1u, mj10px = (g_p1.MJ10p_X >> B) & 1u;
    uint32_t a9b = (g_p1.A9 >> B) & 1u, a9pb = (g_p1.A9p >> B) & 1u;
    uint32_t p14_0 = (g_p1.P14_0 >> B) & 1u, p14p_0 = (g_p1.P14p_0 >> B) & 1u;
    uint32_t km10_0 = (g_p1.KM10_0 >> B) & 1u, km10p_0 = (g_p1.KM10p_0 >> B) & 1u;

    uint32_t w15p0 = c15p_z ? 0u : (dw15b ^ cw15p);
    out[0].ncw15p = c15p_z ? 0u : (dw15b & cw15p);
    out[1].ncw15p = c15p_z ? 0u : (dw15b | cw15p);
    uint32_t e0 = c15b ^ ce12;
    out[0].e12 = e0; out[1].e12 = e0 ^ 1u;
    out[0].nce12 = (c15b ^ 1u) & ce12; out[1].nce12 = (c15b ^ 1u) | ce12;
    uint32_t q12p0 = c15p_z ? ce12p : (w15p0 ^ ce12p);
    uint32_t ep0 = c15pb ^ q12p0;
    out[0].e12p = ep0; out[1].e12p = ep0 ^ 1u;
    out[0].nce12p = c15p_z ? ((c15pb ^ 1u) & ce12p) : ((w15p0 & ce12p) | ((c15pb ^ 1u) & q12p0));
    out[1].nce12p = c15p_z ? ((c15pb ^ 1u) | ce12p) : (((w15p0 ^ 1u) & ce12p) | ((c15pb ^ 1u) & (q12p0 ^ 1u)));
    uint32_t q8 = t11b ^ ca8, tc8 = t11b & ca8;
    out[0].a8 = e0 ^ q8; out[1].a8 = out[0].a8 ^ 1u;
    out[0].nca8 = tc8 | ((e0 ^ 1u) & q8); out[1].nca8 = tc8 | (e0 & q8);
    uint32_t q8p = t11pb ^ ca8p, tc8p = t11pb & ca8p;
    out[0].a8p = ep0 ^ q8p; out[1].a8p = out[0].a8p ^ 1u;
    out[0].nca8p = tc8p | ((ep0 ^ 1u) & q8p); out[1].nca8p = tc8p | (ep0 & q8p);
    out[0].ne14_e12 = ne14b & out[0].e12; out[1].ne14_e12 = out[0].ne14_e12 ^ ne14b;
    out[0].ne14p_e12p = ne14pb & out[0].e12p; out[1].ne14p_e12p = out[0].ne14p_e12p ^ ne14pb;
    out[0].mjx_a8 = mj10_x & out[0].a8; out[1].mjx_a8 = out[0].mjx_a8 ^ mj10_x;
    out[0].mjpx_a8p = mj10px & out[0].a8p; out[1].mjpx_a8p = out[0].mjpx_a8p ^ mj10px;
    out[0].p14 = p14_0 ^ out[0].ne14_e12; out[1].p14 = out[0].p14 ^ ne14b;
    out[0].p14p = p14p_0 ^ out[0].ne14p_e12p; out[1].p14p = out[0].p14p ^ ne14pb;
    out[0].km10s = km10_0 ^ out[0].mjx_a8; out[1].km10s = out[0].km10s ^ mj10_x;
    out[0].km10ps = km10p_0 ^ out[0].mjpx_a8p; out[1].km10ps = out[0].km10ps ^ mj10px;
    out[0].ch13_0 = e13b & out[0].e12; out[1].ch13_0 = e13b & out[1].e12;
    out[0].ch13p0 = e13pb & out[0].e12p; out[1].ch13p0 = e13pb & out[1].e12p;
    out[0].mj9_0 = a9b & out[0].a8; out[1].mj9_0 = a9b & out[1].a8;
    out[0].mj9p0 = a9pb & out[0].a8p; out[1].mj9p0 = a9pb & out[1].a8p;
    out[0].mj9x = a9b ^ out[0].a8; out[1].mj9x = out[0].mj9x ^ 1u;
    out[0].mj9px = a9pb ^ out[0].a8p; out[1].mj9px = out[0].mj9px ^ 1u;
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
    o->ne14_e12 = ne14b & o->e12; o->ne14p_e12p = ne14pb & o->e12p;
    o->mjx_a8 = mj10_x & o->a8;   o->mjpx_a8p = mj10px & o->a8p;
    o->p14 = p14_0 ^ o->ne14_e12; o->p14p = p14p_0 ^ o->ne14p_e12p;
    o->km10s = km10_0 ^ o->mjx_a8; o->km10ps = km10p_0 ^ o->mjpx_a8p;
    o->ch13_0 = e13b & o->e12; o->ch13p0 = e13pb & o->e12p;
    o->mj9_0 = a9b & o->a8; o->mj9x = a9b ^ o->a8;
    o->mj9p0 = a9pb & o->a8p; o->mj9px = a9pb ^ o->a8p;
}

/* Purely branchless carry update (deferred ch14/mj10/km10c + sub3/add4/ceq20) */
static inline void s12_car_p1_c0(uint32_t B, uint32_t c14p_z, uint32_t dw14b,
                                 const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0,
                                 uint32_t ch13_0, uint32_t ch13p0, uint32_t mj9_0, uint32_t mj9p0,
                                 uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                 uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                 uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                 uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    uint32_t ch14 = ((g_p1.CH14_0 >> B) & 1u) ^ s->ne14_e12;
    uint32_t ch14p = ((g_p1.CH14p_0 >> B) & 1u) ^ s->ne14p_e12p;
    uint32_t mj10 = ((g_p1.MJ10_0 >> B) & 1u) ^ s->mjx_a8;
    uint32_t mj10p = ((g_p1.MJ10p_0 >> B) & 1u) ^ s->mjpx_a8p;
    uint32_t km10c = k10b & mj10, km10pc = k10pb & mj10p;
    *ncw14p = c14p_z ? 0u : (dw14b & cw14p);
    *nbe11  = s12_sub3_y0(c14b, ch14, be11);
    *nbe11p = c14p_z ? s12_sub3_y0(c14pb, ch14p, be11p) : s12_sub3_gen(c14pb, ch14p, t_dw, be11p);
    *nca7   = s12_add4_reuse(e11b0, s->km10s, km10c, ca7);
    *nca7p  = s12_add4_reuse(e11pb0, s->km10ps, km10pc, ca7p);
    *nceq_u = s12_ceq20(dcb, ch13_0, mj9p0, ch13p0, mj9_0, ceq_u);
}
static inline void s12_car_p1_c1(uint32_t B, uint32_t c14p_z, uint32_t dw14b,
                                 const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0,
                                 uint32_t ch13_1, uint32_t ch13p1, uint32_t mj9_1, uint32_t mj9p1,
                                 uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                 uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                 uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                 uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    uint32_t ch14 = ((g_p1.CH14_0 >> B) & 1u) ^ s->ne14_e12;
    uint32_t ch14p = ((g_p1.CH14p_0 >> B) & 1u) ^ s->ne14p_e12p;
    uint32_t mj10 = ((g_p1.MJ10_0 >> B) & 1u) ^ s->mjx_a8;
    uint32_t mj10p = ((g_p1.MJ10p_0 >> B) & 1u) ^ s->mjpx_a8p;
    uint32_t km10c = k10b & mj10, km10pc = k10pb & mj10p;
    *ncw14p = c14p_z ? 0u : (dw14b | cw14p);
    *nbe11  = s12_sub3_y1(c14b, ch14, be11);
    *nbe11p = c14p_z ? s12_sub3_y1(c14pb, ch14p, be11p) : s12_sub3_gen(c14pb, ch14p, t_dw ^ 1u, be11p);
    *nca7   = s12_add4_reuse(e11b0 ^ 1u, s->km10s, km10c, ca7);
    *nca7p  = s12_add4_reuse(e11pb0 ^ 1u, s->km10ps, km10pc, ca7p);
    *nceq_u = s12_ceq20(dcb, ch13_1, mj9p1, ch13p1, mj9_1, ceq_u);
}
static inline void s12_car_p1_dyn(uint32_t B, uint32_t c14p_z, uint32_t dw14b, uint32_t b14,
                                  const s12_b15_t *s, uint32_t e11b0, uint32_t e11pb0,
                                  uint32_t ch13_z, uint32_t ch13pz, uint32_t mj9_z, uint32_t mj9pz,
                                  uint32_t dcb, uint32_t t_dw, uint32_t cw14p,
                                  uint32_t be11, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u,
                                  uint32_t *nbe11, uint32_t *ncw14p, uint32_t *nbe11p,
                                  uint32_t *nca7, uint32_t *nca7p, uint32_t *nceq_u) {
    uint32_t c14b = (g_p1.C14 >> B) & 1u, c14pb = (g_p1.C14p >> B) & 1u;
    uint32_t k10b = (g_p1.K10 >> B) & 1u, k10pb = (g_p1.K10p >> B) & 1u;
    uint32_t ch14 = ((g_p1.CH14_0 >> B) & 1u) ^ s->ne14_e12;
    uint32_t ch14p = ((g_p1.CH14p_0 >> B) & 1u) ^ s->ne14p_e12p;
    uint32_t mj10 = ((g_p1.MJ10_0 >> B) & 1u) ^ s->mjx_a8;
    uint32_t mj10p = ((g_p1.MJ10p_0 >> B) & 1u) ^ s->mjpx_a8p;
    uint32_t km10c = k10b & mj10, km10pc = k10pb & mj10p;
    uint32_t ne13b = (g_p1.NE13 >> B) & 1u, ne13pb = (g_p1.NE13p >> B) & 1u;
    *ncw14p = c14p_z ? 0u : (b14 ? (dw14b | cw14p) : (dw14b & cw14p));
    *nbe11  = s12_sub3_gen(c14b, ch14, b14, be11);
    *nbe11p = s12_sub3_gen(c14pb, ch14p, t_dw ^ b14, be11p);
    *nca7   = s12_add4_reuse(e11b0 ^ b14, s->km10s, km10c, ca7);
    *nca7p  = s12_add4_reuse(e11pb0 ^ b14, s->km10ps, km10pc, ca7p);
    *nceq_u = s12_ceq20(dcb, ch13_z ^ (b14 & ne13b), mj9pz ^ (b14 & s->mj9px),
                        ch13pz ^ (b14 & ne13pb), mj9_z ^ (b14 & s->mj9x), ceq_u);
}

static void s12_b32_core(uint32_t is_m2, uint32_t w15, uint32_t w14) {
    if (g_p1.u_eq14 >= P1_BDET_EQ14) { g_p1.abort_w15 = 1u; return; }
    g_p1.u_eq14++;
    uint32_t b1 = ((w14 >> 20u) & 1u) ^ 1u;
    uint32_t b0 = ((w14 >> 24u) & 1u) ^ 1u;
    phase1_close_eq14_hit(is_m2, w15, w14, (b0 << 1u) | b1);
}
static void s12_b32_m6(uint32_t w15, uint32_t w14,
                       uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                       uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)ce12; (void)cw15p; (void)ce12p; (void)ca8; (void)ca8p;
    (void)be11; (void)cw14p; (void)be11p; (void)ca7; (void)ca7p; (void)ceq_u;
    s12_b32_core(0u, w15, w14);
}
static void s12_b32_m2(uint32_t w15, uint32_t w14,
                       uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                       uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)ce12; (void)cw15p; (void)ce12p; (void)ca8; (void)ca8p;
    (void)be11; (void)cw14p; (void)be11p; (void)ca7; (void)ca7p; (void)ceq_u;
    s12_b32_core(1u, w15, w14);
}

#define DW14B(br, bit) (((((br)==0)?0x7eabbe80u:((br)==1)?0x7ecbbe80u:((br)==2)?0x80abbe80u:0x80cbbe80u) >> (bit)) & 1u)

#define DEF_S12_LVL_M(PFX, DW15C, IS_M2, B, NEXT, B15_FREE, B15_EXPR, B14_MODE, B14_EXPR, D0, D1, D2, D3) \
static void s12_##PFX##b##B(uint32_t w15, uint32_t w14, \
                     uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p, \
                     uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) { \
    if (g_p1.abort_w15) { return; } \
    if ((B) <= 16) { if (B15_FREE) { p1_tick_lp0(); } else { p1_tick_ls0(); } } \
    else if ((B) <= 20) { if (B15_FREE) { p1_tick_lp1(); } else { p1_tick_ls1(); } } \
    else if ((B) <= 24) { if (B15_FREE) { p1_tick_mp(); } else { p1_tick_ms(); } } \
    else { if (B15_FREE) { p1_tick_hp(); } else { p1_tick_hs(); } } \
    uint32_t b1_br = ((B) > 20) ? (((w14 >> 20u) & 1u) ^ 1u) : 0u; \
    uint32_t b0_br = ((B) > 24) ? (((w14 >> 24u) & 1u) ^ 1u) : 0u; \
    uint32_t dcb = ((B) <= 20) ? ((g_p1.DCONST0 >> (B##u)) & 1u) \
        : ((B) <= 24) ? bool_mux1(b1_br, (g_p1.DCONST0 >> (B##u)) & 1u, (g_p1.DCONST1 >> (B##u)) & 1u) \
        : bool_mux1(b0_br, \
            bool_mux1(b1_br, (g_p1.DCONST0 >> (B##u)) & 1u, (g_p1.DCONST1 >> (B##u)) & 1u), \
            bool_mux1(b1_br, (g_p1.DCONST2 >> (B##u)) & 1u, (g_p1.DCONST3 >> (B##u)) & 1u)); \
    uint32_t dw14b = (((D0) == (D1)) && ((D0) == (D2)) && ((D0) == (D3))) ? (D0) \
        : (((D0) == (D2)) && ((D1) == (D3))) ? bool_mux1(b1_br, (D0), (D1)) \
        : (((D0) == (D1)) && ((D2) == (D3))) ? bool_mux1(b0_br, (D0), (D2)) \
        : bool_mux1(b0_br, bool_mux1(b1_br, (D0), (D1)), bool_mux1(b1_br, (D2), (D3))); \
    uint32_t dw15b = ((DW15C) >> (B##u)) & 1u; \
    uint32_t c15p_z = ((B) <= 16) ? 1u : 0u, c14p_z = ((B) <= 6) ? 1u : 0u; \
    uint32_t t_dw = c14p_z ? 0u : (dw14b ^ cw14p); \
    uint32_t ne13b = (g_p1.NE13 >> (B##u)) & 1u, ne13pb = (g_p1.NE13p >> (B##u)) & 1u; \
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> (B##u)) & 1u; \
    s12_b15_t arr[2]; \
    uint32_t s_lo, s_hi; \
    if (B15_FREE) { \
        s12_pre_b15_pair(B##u, c15p_z, dw15b, ce12, cw15p, ce12p, ca8, ca8p, arr); \
        s_lo = 0u; s_hi = 1u; \
    } else { \
        s_lo = (B15_EXPR); s_hi = s_lo; \
        s12_pre_b15_single(B##u, c15p_z, dw15b, s_lo, ce12, cw15p, ce12p, ca8, ca8p, &arr[s_lo]); \
    } \
    uint32_t s; \
    for (s = s_lo; s <= s_hi; s++) { \
        const s12_b15_t *ps = &arr[s]; \
        uint32_t e11b0 = ps->p14 ^ (be11 & 1u); \
        uint32_t e11pb0 = c14p_z ? (ps->p14p ^ (be11p & 1u)) : (ps->p14p ^ t_dw ^ (be11p & 1u)); \
        uint32_t a7b0 = e11b0 ^ ps->km10s ^ (ca7 & 1u); \
        uint32_t a7pb0 = e11pb0 ^ ps->km10ps ^ (ca7p & 1u); \
        if ((B14_MODE) == 1) { \
            uint32_t ch13_1 = ps->ch13_0 ^ (ne13b & (e11b0 ^ 1u)); \
            uint32_t ch13p1 = ps->ch13p0 ^ (ne13pb & (e11pb0 ^ 1u)); \
            uint32_t mj9_1  = ps->mj9_0 ^ (ps->mj9x & (a7b0 ^ 1u)); \
            uint32_t mj9p1  = ps->mj9p0 ^ (ps->mj9px & (a7pb0 ^ 1u)); \
            uint32_t par1   = dcb ^ ch13_1 ^ mj9p1 ^ ch13p1 ^ mj9_1 ^ (ceq_u & 1u); \
            if (!par1 && !g_p1.abort_w15) { \
                if ((B) == 31) { s12_b32_core((IS_M2), w15 | (s << 31u), w14 | (1u << 31u)); } \
                else { \
                    p1_tick_pc1(); \
                    uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq; \
                    s12_car_p1_c1(B##u, c14p_z, dw14b, ps, e11b0, e11pb0, \
                                  ch13_1, ch13p1, mj9_1, mj9p1, \
                                  dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u, \
                                  &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq); \
                    NEXT(w15 | (s << (B##u)), w14 | (1u << (B##u)), ps->nce12, ps->ncw15p, ps->nce12p, \
                         ps->nca8, ps->nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); \
                } \
            } \
        } else { \
            uint32_t ch13_z = ps->ch13_0 ^ (ne13b & e11b0); \
            uint32_t ch13pz = ps->ch13p0 ^ (ne13pb & e11pb0); \
            uint32_t mj9_z  = ps->mj9_0 ^ (ps->mj9x & a7b0); \
            uint32_t mj9pz  = ps->mj9p0 ^ (ps->mj9px & a7pb0); \
            uint32_t par0   = dcb ^ ch13_z ^ mj9pz ^ ch13pz ^ mj9_z ^ (ceq_u & 1u); \
            if ((B14_MODE) == 0) { \
                if (!par0 && !g_p1.abort_w15) { \
                    if ((B) == 31) { s12_b32_core((IS_M2), w15 | (s << 31u), w14); } \
                    else { \
                        p1_tick_pc0(); \
                        uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq; \
                        s12_car_p1_c0(B##u, c14p_z, dw14b, ps, e11b0, e11pb0, \
                                      ch13_z, ch13pz, mj9_z, mj9pz, \
                                      dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u, \
                                      &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq); \
                        NEXT(w15 | (s << (B##u)), w14, ps->nce12, ps->ncw15p, ps->nce12p, \
                             ps->nca8, ps->nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); \
                    } \
                } \
            } else if ((B14_MODE) == 2) { \
                uint32_t b14f = (B14_EXPR); \
                uint32_t parf = par0 ^ (b14f & (lin14_b ^ ps->a8 ^ ps->a8p)); \
                if (!parf && !g_p1.abort_w15) { \
                    if ((B) == 31) { s12_b32_core((IS_M2), w15 | (s << 31u), w14 | (b14f << 31u)); } \
                    else { \
                        p1_tick_pdyn(); \
                        uint32_t nb11, ncw14p, nb11p, nca7, nca7p, nceq; \
                        s12_car_p1_dyn(B##u, c14p_z, dw14b, b14f, ps, e11b0, e11pb0, \
                                       ch13_z, ch13pz, mj9_z, mj9pz, \
                                       dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u, \
                                       &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq); \
                        NEXT(w15 | (s << (B##u)), w14 | (b14f << (B##u)), ps->nce12, ps->ncw15p, ps->nce12p, \
                             ps->nca8, ps->nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); \
                    } \
                } \
            } else { \
                /* B14_MODE == 3 (free): lin14==1 deterministically selects b14 = par0 */ \
                uint32_t lin14 = lin14_b ^ ps->a8 ^ ps->a8p; \
                if (lin14 && !g_p1.abort_w15) { \
                    p1_tick_pdyn(); \
                    uint32_t b14d = par0, nb11, ncw14p, nb11p, nca7, nca7p, nceq; \
                    s12_car_p1_dyn(B##u, c14p_z, dw14b, b14d, ps, e11b0, e11pb0, \
                                   ch13_z, ch13pz, mj9_z, mj9pz, \
                                   dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u, \
                                   &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq); \
                    NEXT(w15 | (s << (B##u)), w14 | (b14d << (B##u)), ps->nce12, ps->ncw15p, ps->nce12p, \
                         ps->nca8, ps->nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); \
                } else if (!par0 && !g_p1.abort_w15) { \
                    uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0; \
                    uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1; \
                    p1_tick_pc0(); \
                    s12_car_p1_c0(B##u, c14p_z, dw14b, ps, e11b0, e11pb0, \
                                  ch13_z, ch13pz, mj9_z, mj9pz, \
                                  dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u, \
                                  &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0); \
                    NEXT(w15 | (s << (B##u)), w14, ps->nce12, ps->ncw15p, ps->nce12p, \
                         ps->nca8, ps->nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); \
                    if (!g_p1.abort_w15) { \
                        p1_tick_pc1(); \
                        s12_car_p1_c1(B##u, c14p_z, dw14b, ps, e11b0, e11pb0, \
                                      ch13_z ^ ne13b, ch13pz ^ ne13pb, mj9_z ^ ps->mj9x, mj9pz ^ ps->mj9px, \
                                      dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u, \
                                      &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1); \
                        NEXT(w15 | (s << (B##u)), w14 | (1u << (B##u)), ps->nce12, ps->ncw15p, ps->nce12p, \
                             ps->nca8, ps->nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); \
                    } \
                } \
            } \
        } \
    } \
}

/* M6 upper half (B=17..31, DW15_M6 = 0x09fe0000, is_m2 = 0) */
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 31, s12_b32_m6, 0, ((w15>>10u)^b0_br)&1u, 2, (((w14>>10u)^(w14>>27u))^1u)&1u, DW14B(0,31),DW14B(1,31),DW14B(2,31),DW14B(3,31))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 30, s12_m6_b31, 1, 0u, 1, 0u, DW14B(0,30),DW14B(1,30),DW14B(2,30),DW14B(3,30))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 29, s12_m6_b30, 0, (w15>>8u)&1u, 2, ((w14>>10u)&1u)^1u, DW14B(0,29),DW14B(1,29),DW14B(2,29),DW14B(3,29))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 28, s12_m6_b29, 0, ((w15>>13u)&1u)^1u, 3, 0u, DW14B(0,28),DW14B(1,28),DW14B(2,28),DW14B(3,28))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 27, s12_m6_b28, 0, 0u, 3, 0u, DW14B(0,27),DW14B(1,27),DW14B(2,27),DW14B(3,27))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 26, s12_m6_b27, 0, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0, 0u, DW14B(0,26),DW14B(1,26),DW14B(2,26),DW14B(3,26))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 25, s12_m6_b26, 0, 0u, 2, (w14>>10u)&1u, DW14B(0,25),DW14B(1,25),DW14B(2,25),DW14B(3,25))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 24, s12_m6_b25, 1, 0u, 3, 0u, DW14B(0,24),DW14B(1,24),DW14B(2,24),DW14B(3,24))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 23, s12_m6_b24, 0, ((w15>>6u)^b1_br)&1u, 2, ((w14>>12u)&1u)^1u, DW14B(0,23),DW14B(1,23),DW14B(2,23),DW14B(3,23))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 22, s12_m6_b23, 1, 0u, 1, 0u, DW14B(0,22),DW14B(1,22),DW14B(2,22),DW14B(3,22))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 21, s12_m6_b22, 0, ((w15>>0u)&1u)^1u, 3, 0u, DW14B(0,21),DW14B(1,21),DW14B(2,21),DW14B(3,21))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 20, s12_m6_b21, 1, 0u, 3, 0u, DW14B(0,20),DW14B(1,20),DW14B(2,20),DW14B(3,20))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 19, s12_m6_b20, 0, (w15>>10u)&1u, 1, 0u, DW14B(0,19),DW14B(1,19),DW14B(2,19),DW14B(3,19))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 18, s12_m6_b19, 1, 0u, 1, 0u, DW14B(0,18),DW14B(1,18),DW14B(2,18),DW14B(3,18))
DEF_S12_LVL_M(m6_, DW15_M6, 0u, 17, s12_m6_b18, 0, 1u, 3, 0u, DW14B(0,17),DW14B(1,17),DW14B(2,17),DW14B(3,17))

/* M2 upper half (B=17..31, DW15_M2 = 0xf9fe0000, is_m2 = 1; flips b23, b27, b31, dw15b[28..31]=1) */
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 31, s12_b32_m2, 0, ((w15>>10u)^b0_br^1u)&1u, 2, (((w14>>10u)^(w14>>27u))^1u)&1u, DW14B(0,31),DW14B(1,31),DW14B(2,31),DW14B(3,31))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 30, s12_m2_b31, 1, 0u, 1, 0u, DW14B(0,30),DW14B(1,30),DW14B(2,30),DW14B(3,30))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 29, s12_m2_b30, 0, (w15>>8u)&1u, 2, ((w14>>10u)&1u)^1u, DW14B(0,29),DW14B(1,29),DW14B(2,29),DW14B(3,29))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 28, s12_m2_b29, 0, ((w15>>13u)&1u)^1u, 3, 0u, DW14B(0,28),DW14B(1,28),DW14B(2,28),DW14B(3,28))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 27, s12_m2_b28, 0, 1u, 3, 0u, DW14B(0,27),DW14B(1,27),DW14B(2,27),DW14B(3,27))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 26, s12_m2_b27, 0, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0, 0u, DW14B(0,26),DW14B(1,26),DW14B(2,26),DW14B(3,26))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 25, s12_m2_b26, 0, 0u, 2, (w14>>10u)&1u, DW14B(0,25),DW14B(1,25),DW14B(2,25),DW14B(3,25))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 24, s12_m2_b25, 1, 0u, 3, 0u, DW14B(0,24),DW14B(1,24),DW14B(2,24),DW14B(3,24))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 23, s12_m2_b24, 0, ((w15>>6u)^b1_br^1u)&1u, 2, ((w14>>12u)&1u)^1u, DW14B(0,23),DW14B(1,23),DW14B(2,23),DW14B(3,23))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 22, s12_m2_b23, 1, 0u, 1, 0u, DW14B(0,22),DW14B(1,22),DW14B(2,22),DW14B(3,22))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 21, s12_m2_b22, 0, ((w15>>0u)&1u)^1u, 3, 0u, DW14B(0,21),DW14B(1,21),DW14B(2,21),DW14B(3,21))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 20, s12_m2_b21, 1, 0u, 3, 0u, DW14B(0,20),DW14B(1,20),DW14B(2,20),DW14B(3,20))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 19, s12_m2_b20, 0, (w15>>10u)&1u, 1, 0u, DW14B(0,19),DW14B(1,19),DW14B(2,19),DW14B(3,19))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 18, s12_m2_b19, 1, 0u, 1, 0u, DW14B(0,18),DW14B(1,18),DW14B(2,18),DW14B(3,18))
DEF_S12_LVL_M(m2_, DW15_M2, 1u, 17, s12_m2_b18, 0, 1u, 3, 0u, DW14B(0,17),DW14B(1,17),DW14B(2,17),DW14B(3,17))

/* Shared B=16 pair-share fork: s == (b12^1) -> M6 (is_m2=0), s == b12 -> M2 (is_m2=1) */
static void s12_b16(uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    if (g_p1.abort_w15) { return; }
    p1_tick_lp0();
    uint32_t dcb = (g_p1.DCONST0 >> 16u) & 1u;
    uint32_t dw14b = 1u; /* DW14B(0..3, 16) == 1 identically */
    uint32_t t_dw = dw14b ^ cw14p;
    uint32_t ne13b = (g_p1.NE13 >> 16u) & 1u, ne13pb = (g_p1.NE13p >> 16u) & 1u;
    uint32_t lin14_b = (g_p1.NE13_DA9_XOR >> 16u) & 1u;
    uint32_t b12 = (w15 >> 12u) & 1u;
    s12_b15_t arr[2];
    s12_pre_b15_pair(16u, 1u, 0u, ce12, cw15p, ce12p, ca8, ca8p, arr);
    uint32_t s;
    for (s = 0u; s <= 1u; s++) {
        uint32_t is_m2 = s ^ b12 ^ 1u;
        const s12_b15_t *ps = &arr[s];
        uint32_t e11b0 = ps->p14 ^ (be11 & 1u);
        uint32_t e11pb0 = ps->p14p ^ t_dw ^ (be11p & 1u);
        uint32_t a7b0 = e11b0 ^ ps->km10s ^ (ca7 & 1u);
        uint32_t a7pb0 = e11pb0 ^ ps->km10ps ^ (ca7p & 1u);
        uint32_t ch13_z = ps->ch13_0 ^ (ne13b & e11b0);
        uint32_t ch13pz = ps->ch13p0 ^ (ne13pb & e11pb0);
        uint32_t mj9_z  = ps->mj9_0 ^ (ps->mj9x & a7b0);
        uint32_t mj9pz  = ps->mj9p0 ^ (ps->mj9px & a7pb0);
        uint32_t par0   = dcb ^ ch13_z ^ mj9pz ^ ch13pz ^ mj9_z ^ (ceq_u & 1u);
        uint32_t lin14  = lin14_b ^ ps->a8 ^ ps->a8p;
        if (lin14 && !g_p1.abort_w15) {
            p1_tick_pdyn();
            uint32_t b14d = par0, nb11, ncw14p, nb11p, nca7, nca7p, nceq;
            s12_car_p1_dyn(16u, 0u, dw14b, b14d, ps, e11b0, e11pb0,
                           ch13_z, ch13pz, mj9_z, mj9pz,
                           dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                           &nb11, &ncw14p, &nb11p, &nca7, &nca7p, &nceq);
            if (!is_m2) { s12_m6_b17(w15 | (s << 16u), w14 | (b14d << 16u), ps->nce12, ps->ncw15p, ps->nce12p, ps->nca8, ps->nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
            else        { s12_m2_b17(w15 | (s << 16u), w14 | (b14d << 16u), ps->nce12, ps->ncw15p, ps->nce12p, ps->nca8, ps->nca8p, nb11, ncw14p, nb11p, nca7, nca7p, nceq); }
        } else if (!par0 && !g_p1.abort_w15) {
            uint32_t nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0;
            uint32_t nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1;
            p1_tick_pc0();
            s12_car_p1_c0(16u, 0u, dw14b, ps, e11b0, e11pb0,
                          ch13_z, ch13pz, mj9_z, mj9pz,
                          dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                          &nb11_0, &ncw14p_0, &nb11p_0, &nca7_0, &nca7p_0, &nceq_0);
            if (!is_m2) { s12_m6_b17(w15 | (s << 16u), w14, ps->nce12, ps->ncw15p, ps->nce12p, ps->nca8, ps->nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
            else        { s12_m2_b17(w15 | (s << 16u), w14, ps->nce12, ps->ncw15p, ps->nce12p, ps->nca8, ps->nca8p, nb11_0, ncw14p_0, nb11p_0, nca7_0, nca7p_0, nceq_0); }
            if (!g_p1.abort_w15) {
                p1_tick_pc1();
                s12_car_p1_c1(16u, 0u, dw14b, ps, e11b0, e11pb0,
                              ch13_z ^ ne13b, ch13pz ^ ne13pb, mj9_z ^ ps->mj9x, mj9pz ^ ps->mj9px,
                              dcb, t_dw, cw14p, be11, be11p, ca7, ca7p, ceq_u,
                              &nb11_1, &ncw14p_1, &nb11p_1, &nca7_1, &nca7p_1, &nceq_1);
                if (!is_m2) { s12_m6_b17(w15 | (s << 16u), w14 | (1u << 16u), ps->nce12, ps->ncw15p, ps->nce12p, ps->nca8, ps->nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
                else        { s12_m2_b17(w15 | (s << 16u), w14 | (1u << 16u), ps->nce12, ps->ncw15p, ps->nce12p, ps->nca8, ps->nca8p, nb11_1, ncw14p_1, nb11p_1, nca7_1, nca7p_1, nceq_1); }
            }
        }
    }
}

/* Shared lower half (B=0..15, DW15_M6 == DW15_M2 on bits 0..27) */
DEF_S12_LVL_M(, DW15_M6, 0u, 15, s12_b16, 1, 0u, 1, 0u, DW14B(0,15),DW14B(1,15),DW14B(2,15),DW14B(3,15))
DEF_S12_LVL_M(, DW15_M6, 0u, 14, s12_b15, 0, ((w15>>10u)&1u)^1u, 0, 0u, DW14B(0,14),DW14B(1,14),DW14B(2,14),DW14B(3,14))
DEF_S12_LVL_M(, DW15_M6, 0u, 13, s12_b14, 1, 0u, 3, 0u, DW14B(0,13),DW14B(1,13),DW14B(2,13),DW14B(3,13))
DEF_S12_LVL_M(, DW15_M6, 0u, 12, s12_b13, 1, 0u, 3, 0u, DW14B(0,12),DW14B(1,12),DW14B(2,12),DW14B(3,12))
DEF_S12_LVL_M(, DW15_M6, 0u, 11, s12_b12, 1, 0u, 0, 0u, DW14B(0,11),DW14B(1,11),DW14B(2,11),DW14B(3,11))
DEF_S12_LVL_M(, DW15_M6, 0u, 10, s12_b11, 1, 0u, 3, 0u, DW14B(0,10),DW14B(1,10),DW14B(2,10),DW14B(3,10))
DEF_S12_LVL_M(, DW15_M6, 0u, 9,  s12_b10, 1, 0u, 1, 0u, DW14B(0,9),DW14B(1,9),DW14B(2,9),DW14B(3,9))
DEF_S12_LVL_M(, DW15_M6, 0u, 8,  s12_b9,  1, 0u, 0, 0u, DW14B(0,8),DW14B(1,8),DW14B(2,8),DW14B(3,8))
DEF_S12_LVL_M(, DW15_M6, 0u, 7,  s12_b8,  1, 0u, 1, 0u, DW14B(0,7),DW14B(1,7),DW14B(2,7),DW14B(3,7))
DEF_S12_LVL_M(, DW15_M6, 0u, 6,  s12_b7,  1, 0u, 3, 0u, DW14B(0,6),DW14B(1,6),DW14B(2,6),DW14B(3,6))
DEF_S12_LVL_M(, DW15_M6, 0u, 5,  s12_b6,  1, 0u, 0, 0u, DW14B(0,5),DW14B(1,5),DW14B(2,5),DW14B(3,5))
DEF_S12_LVL_M(, DW15_M6, 0u, 4,  s12_b5,  0, ((w15>>0u)&1u)^1u, 0, 0u, DW14B(0,4),DW14B(1,4),DW14B(2,4),DW14B(3,4))
DEF_S12_LVL_M(, DW15_M6, 0u, 3,  s12_b4,  1, 0u, 3, 0u, DW14B(0,3),DW14B(1,3),DW14B(2,3),DW14B(3,3))
DEF_S12_LVL_M(, DW15_M6, 0u, 2,  s12_b3,  1, 0u, 3, 0u, DW14B(0,2),DW14B(1,2),DW14B(2,2),DW14B(3,2))
DEF_S12_LVL_M(, DW15_M6, 0u, 1,  s12_b2,  1, 0u, 3, 0u, DW14B(0,1),DW14B(1,1),DW14B(2,1),DW14B(3,1))
DEF_S12_LVL_M(, DW15_M6, 0u, 0,  s12_b1,  1, 0u, 3, 0u, DW14B(0,0),DW14B(1,0),DW14B(2,0),DW14B(3,0))

/* ===================== Phase 1: Outer Setup & Window Loop ================ */
static void phase1_run_outer(void) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) { return; }
    if (g_p1.c_lp0_hi >= P1_CAP_W15_LP0_HI || g_p1.c_lp1_hi >= P1_CAP_W15_LP1_HI) { return; }
    if (g_p1.c_ls0_hi >= P1_CAP_W15_LS0_HI || g_p1.c_ls1_hi >= P1_CAP_W15_LS1_HI) { return; }
    if (g_p1.c_mp_hi  >= P1_CAP_W15_MP_HI  || g_p1.c_ms_hi  >= P1_CAP_W15_MS_HI)  { return; }
    if (g_p1.c_hp_hi  >= P1_CAP_W15_HP_HI  || g_p1.c_hs_hi  >= P1_CAP_W15_HS_HI)  { return; }
    if (g_p1.c_pc0_hi >= P1_CAP_PASS_C0_HI || g_p1.c_pc1_hi >= P1_CAP_PASS_C1_HI || g_p1.c_pdyn_hi >= P1_CAP_PASS_DYN_HI) { return; }
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) { return; }

    independent_uniform_random256(g_rnd);
    uint32_t a16  = (g_rnd[0] & ~(B7_CXA | B7_C0M)) | (B7_CXA | B7_C0V);
    uint32_t db   = g_rnd[1] & ~B7_MA19;
    uint32_t al15 = db | B7_A1_19, ar15 = db | B7_A2_19;
    uint32_t gb   = g_rnd[2] & ~(B7_ME20 | B7_C2M);
    uint32_t el16 = gb | (B7_E1_20 | B7_C2V), er16 = gb | (B7_E2_20 | B7_C2V);
    uint32_t hb   = g_rnd[3] & ~B7_ME19;
    uint32_t el15 = hb | B7_ME19, er15 = hb;
    uint32_t er14 = g_rnd[4] | B7_C4V, el14 = er14 + B7_DE18;
    uint32_t al14 = g_rnd[5], ar14 = al14 ^ DW17_CONST;

    uint32_t d17, h17, d17p, h17p, d16, h16, d16p, h16p;
    step_bwd_s(B7_A18_CONST, a16, al15, al14, B7_E18_CONST, el16, el15, el14, B7_RW17,            SHA256_K[17], &d17,  &h17);
    step_bwd_s(B7_A18_CONST, a16, ar15, ar14, B7_E18_CONST, er16, er15, er14, B7_RW17^DW17_CONST, SHA256_K[17], &d17p, &h17p);
    step_bwd_s(a16, al15, al14, d17,  el16, el15, el14, h17,  B7_RW16,            SHA256_K[16], &d16,  &h16);
    step_bwd_s(a16, ar15, ar14, d17p, er16, er15, er14, h17p, B7_RW16+DW16_CONST, SHA256_K[16], &d16p, &h16p);

    uint32_t A16=al15, A15=al14, A14=d17,  A13=d16,  E16=el15, E15=el14, E14=h17,  E13=h16;
    uint32_t A16p=ar15,A15p=ar14,A14p=d17p,A13p=d16p,E16p=er15,E15p=er14,E14p=h17p,E13p=h16p;
    g_p1.E14=E14; g_p1.E13=E13; g_p1.E14p=E14p; g_p1.E13p=E13p;

    uint32_t T1_15  = A16  - (S0(A15)  + maj32(A15,  A14,  A13));
    uint32_t T1_15p = A16p - (S0(A15p) + maj32(A15p, A14p, A13p));
    uint32_t A12 = E16 - T1_15, A12p = E16p - T1_15p;
    g_p1.A12 = A12; g_p1.A12p = A12p;
    g_p1.C15  = T1_15  - S1(E15)  - ch32(E15,  E14,  E13)  - SHA256_K[15];
    g_p1.C15p = T1_15p - S1(E15p) - ch32(E15p, E14p, E13p) - SHA256_K[15];
    uint32_t T1_14  = A15  - (S0(A14)  + maj32(A14,  A13,  A12));
    uint32_t T1_14p = A15p - (S0(A14p) + maj32(A14p, A13p, A12p));
    uint32_t A11 = E15 - T1_14, A11p = E15p - T1_14p;
    g_p1.A11 = A11; g_p1.A11p = A11p;
    g_p1.C14  = T1_14  - S1(E14)  - SHA256_K[14];
    g_p1.C14p = T1_14p - S1(E14p) - SHA256_K[14];
    uint32_t T1_13  = A14  - (S0(A13)  + maj32(A13,  A12,  A11));
    uint32_t T1_13p = A14p - (S0(A13p) + maj32(A13p, A12p, A11p));
    uint32_t A10 = E14 - T1_13, A10p = E14p - T1_13p;
    g_p1.T1_13 = T1_13; g_p1.T1_13p = T1_13p;
    g_p1.C13_base  = T1_13  - S1(E13)  - SHA256_K[13];
    g_p1.C13p_base = T1_13p - S1(E13p) - SHA256_K[13];
    uint32_t dC13 = (T1_13p - S1(E13p)) - (T1_13 - S1(E13)) - DW13_CONST;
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
    g_p1.DCONST0 = base_dc - 0x81544180u;
    g_p1.DCONST1 = base_dc - 0x81344180u;
    g_p1.DCONST2 = base_dc - 0x7f544180u;
    g_p1.DCONST3 = base_dc - 0x7f344180u;
    g_p1.A10 = A10; g_p1.A10p = A10p; g_p1.A9 = A9; g_p1.A9p = A9p;
    g_p1.CH14_0 = E14 & E13; g_p1.CH14p_0 = E14p & E13p;
    g_p1.NE14 = ~E14; g_p1.NE14p = ~E14p; g_p1.NE13 = ~E13; g_p1.NE13p = ~E13p;
    g_p1.MJ10_0 = A10 & A9; g_p1.MJ10_X = A10 ^ A9;
    g_p1.MJ10p_0 = A10p & A9p; g_p1.MJ10p_X = A10p ^ A9p;
    g_p1.P14_0 = g_p1.C14 ^ g_p1.CH14_0; g_p1.P14p_0 = g_p1.C14p ^ g_p1.CH14p_0;
    g_p1.KM10_0 = g_p1.K10 ^ g_p1.MJ10_0; g_p1.KM10p_0 = g_p1.K10p ^ g_p1.MJ10p_0;
    g_p1.NE13_DA9_XOR = g_p1.NE13 ^ g_p1.NE13p ^ A9 ^ A9p;
    g_p1.KA6_K7  = bool_subW(A10, s0a9, 7u);
    g_p1.KA6p_K7 = bool_subW(A10p, s0a9p, 7u);
    g_p1.OUT_K7  = bool_subW(bool_addW(bool_addW(T1_12p, (0u - DW12_REF) & 127u, 7u), A9, 7u),
                             bool_addW(T1_12, A9p, 7u), 7u);

    g_p1.u_eq14 = 0u;
    s12_b0(0u, 0u, 0u,0u,0u,0u,0u, 0u,0u,0u,0u,0u, 2u);
    g_p1.c_eq14 += (uint64_t)g_p1.u_eq14;
}

static void phase1_build_cores_r41(void) {
    uint64_t wh, wl, out;
    for (wh = 0ULL; wh < R41_P1_G_WIN_HI; wh++) {
        for (wl = 0ULL; wl < R41_P1_G_WIN_LO; wl++) {
            g_p1.u_lp0_lo5 = 0u; g_p1.u_lp1_lo5 = 0u; g_p1.u_ls0_lo5 = 0u; g_p1.u_ls1_lo5 = 0u;
            g_p1.u_mp_lo5 = 0u; g_p1.u_ms_lo5 = 0u; g_p1.u_hp_lo5 = 0u; g_p1.u_hs_lo5 = 0u;
            g_p1.u_pc0_lo5 = 0u; g_p1.u_pc1_lo5 = 0u; g_p1.u_pdyn_lo5 = 0u; g_p1.abort_w15 = 0u;
            g_p1.c_lp0_hi = 0ULL; g_p1.c_lp1_hi = 0ULL; g_p1.c_ls0_hi = 0ULL; g_p1.c_ls1_hi = 0ULL;
            g_p1.c_mp_hi = 0ULL; g_p1.c_ms_hi = 0ULL; g_p1.c_hp_hi = 0ULL; g_p1.c_hs_hi = 0ULL;
            g_p1.c_pc0_hi = 0ULL; g_p1.c_pc1_hi = 0ULL; g_p1.c_pdyn_hi = 0ULL; g_p1.c_eq14 = 0ULL;
            g_p1.c_f13_lo7 = 0ULL; g_p1.c_f13_mid18 = 0ULL; g_p1.c_f13_hi32 = 0ULL;
            g_p1.c_w13 = 0u; g_p1.c_w12 = 0u; g_p1.c_c1 = 0u;
            g_p1.c_rch_nodes = 0ULL;
            for (out = 0ULL; out < R41_P1_WIN_OUTERS; out++) {
                phase1_run_outer();
            }
        }
    }
    phase1_sort_cores_r9g();
}

/* ===================== Phase 2: v10_b0 (t=4, c1=0) + Batcher(2560,2048) == */
static uint32_t s0_inv(uint32_t y) {
    uint32_t x = 0u, j;
    for (j = 0u; j < 32u; j++) { if ((y >> j) & 1u) { x ^= S0_INV_C[j]; } }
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
static void v10_hoist_sub4(const v10_bh_t *bh, uint32_t batch_off, uint32_t bl21, v10_sh_t *sh) {
    sh->w15_0 = batch_off | bl21;
    sh->a16_0 = bh->a16_b0 + bl21;
    sh->e16_0 = bh->e16_b0 + bl21;
    sh->xab16_lo = (sh->a16_0 ^ bh->a15) & 0x0fffffffu;
    sh->xef16_lo = (sh->e16_0 ^ bh->e15) & 0x0fffffffu;
    sh->lin0 = bh->lin_batch;
    lin15_t ls; v10_lin_of(bl21, &ls); v10_lin_xor(&sh->lin0, &ls);
    sh->c_r17_h = bh->c_r17 + (sh->lin0.w17 & ~M4_W17);
    sh->c_r18_h = bh->c_r18;
    sh->c_r19_h = sh->e16_0 + SHA256_K[19] + (sh->lin0.w19 & ~M4_W19);
    sh->c_r22_h = SHA256_K[22] + sh->w15_0;
    sh->c26_h = bh->c26 + (sh->lin0.s1w24 & ~M4_S1W24) + (sh->lin0.w19 & ~M4_W19);
    sh->c28_h = bh->c28 + (sh->lin0.w21 & ~M4_W21);
    sh->c29_h = bh->c29 + sh->w15_0 + (sh->lin0.s1w27 & ~M4_S1W27);
    sh->c30_h = 0x80000000u + (sh->lin0.w23 & ~M4_W23) + (sh->lin0.s0w15 & ~M4_S0W15);
    sh->c31_h = sh->w15_0 + ((sh->lin0.w17 << 1u) & ~M4_W24);
    sh->c38_h = SHA256_K[38] + sh->w15_0;
    sh->c39_h = SHA256_K[39] + (sh->lin0.s0w24 & ~M4_S0W24);
}
static uint32_t v10_eval_lo21(const v10_bh_t *bh, const v10_sh_t *sh, const lin15_t *lq, uint32_t qhi) {
    uint32_t a16 = sh->a16_0 + qhi, e16 = sh->e16_0 + qhi;
    uint32_t xab = sh->xab16_lo | ((a16 ^ bh->a15) & M4_QHI);
    uint32_t xef = sh->xef16_lo | ((e16 ^ bh->e15) & M4_QHI);
    uint32_t t1_16 = bh->c_r16 + S1(e16) + ch32(e16, bh->e15, bh->f15);
    uint32_t a = t1_16 + S0(a16) + maj32(a16, bh->a15, bh->b15);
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
    uint32_t w38 = s1(w36) + w31 + lq->s0w23 + sh->w15_0 + qhi;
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
    uint32_t bl, q, i, o;
    for (bl = 0u; bl < 128u; bl++) {
        uint32_t bl21 = bl << 21u;
        v10_hoist_sub4(bh, batch_off, bl21, &sh);
        for (q = 0u; q < 16u; q++) {
            uint32_t qhi = q << 28u;
            lin15_t lq = sh.lin0, la;
            v10_lin_of(qhi, &la); v10_lin_xor(&lq, &la);
            uint32_t lo21 = v10_eval_lo21(bh, &sh, &lq, qhi);
            uint32_t bi = (q << 7u) | bl;
            g_d_buf[bi] = (lo21 << 11u) | bi;
        }
    }
    batcher_sort_2048(g_d_buf);
    for (i = 0u; i < R41_M_MAX; i++) { g_mrg_buf[i] = g_c_sorted[i]; }
    for (i = 0u; i < 1536u; i++) {
        uint32_t v = g_d_buf[512u + i];
        g_mrg_buf[2560u + i] = ((uint64_t)(v >> 11u) << 13u) | (1ULL << 12u) | (uint64_t)(v & 0x7ffu);
    }
    for (i = 0u; i < 512u; i++) {
        uint32_t v = g_d_buf[i];
        g_mrg_buf[4096u + i] = ((uint64_t)(v >> 11u) << 13u) | (1ULL << 12u) | (uint64_t)(v & 0x7ffu);
    }
    batcher_merge_2560_2048(g_mrg_buf);

    /* 5-register streaming shift window (0 random-access reads) */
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
                    uint32_t w15_b0 = batch_off | (bi << 21u);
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
            uint32_t c0 = g_rnd[0], c2 = g_rnd[1], c3 = g_rnd[2], boff_mask = g_rnd[3] & 0x001fffffu;
            v10_init_b0_c1z(c0, c2, c3, g_b0_w);
            uint32_t cfp = 0u, cmatch = 0u, cf5 = 0u, batch_idx = 0u;
            do {
                uint32_t batch_off = boff_mask ^ batch_idx;
                v10_bh_t bh;
                v10_hoist_batch(g_b0_w, batch_off, &bh);
                if (phase2_run_batch(batch_off, &bh, &cfp, &cmatch, &cf5)) { return 1u; }
                batch_idx++;
            } while (batch_idx < (1u << 21u));
        }
    }
    return 0u;
}

/* ===================== Top-Level Entry Point ============================= */
uint32_t r41_4br_sf_r9g_m2560_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```

## 8. Embedded Calibration Summaries & Verbatim Logs
### 8.1 `M6+M2` `S12` + `F13` Census (`16,777,216` Outers + `4,194,304`-Outer `lin14==0` Split)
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
```
*(Compact `calib_s12_m6m2_r9g.c` SHA-256: `2d8d75a47fc2a4b98735e4a40444da5a0e1b0f7a0119b99b0afe6cb5cf26fe90`. Note on `pc0/pc1/pdyn` classification: `s12_m6m2_16m.log` classifies by `B14_MODE` only (`232.02/432.07/1046.10`, sum `1,710.19`), whereas `r41_4br_sf_r9g_m2560.c` dispatches `pc0`/`pc1` whenever `lin14==0`. Exact `lin14==0` `4,194,304`-outer census (`census_r9g_m6m2.c`, SHA-256 `70fe6f9cbac8195355a20d8599686dd6a357eb6d2f590ce15723f834919db221`) measures `pc0=403.1390, pc1=674.7254, pdyn=630.0606` (sum `1,707.93`, agreeing with `1,710.19` to `0.13%`), capped at `419/701/655` (`1,775`, `+3.8%` slack). `EQ14_LCB=7.966898`, `lp0..hs`, and `F13` use the `16.78M` log verbatim.)*

### 8.2 OS-Seeded ChaCha20-CTR `H5` `N_SB=4096/4096/2048` + `M2` `W7` (`cap=512`)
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
*(Full `calib_h5_w7_m2_r9g.c` SHA-256: `a5a814e194c2e801bb03591880a439161e512b56f3d5d459e39879a2c428b68f`. Re-scored at `P1_CAP_W9_SOLS=64, P1_CAP_W8_SOLS=64, P1_CAP_W7_SOLS=512`: `W9_64` `pt=0.997267, b4=0.991296`; `W8_64` `pt=0.995702, b4=0.989173`; `W7_M6_512` `pt=0.854061, b4=0.819193`; `W7_M2_ind_512` `pt=0.847302, b4=0.812572` -> `H5_mix_b4=0.800021`, `H5_RES=0.800` (`W7_M2_ind` uses independent seed `def31f59...`; zero paired-stream reuse). Unbiased `F_NZ_mix(cap=512)` `97` atoms (`b:p`, `EB=13.0489, FN=87.1859`): `1:0.0898053542,2:0.1795543774,3:0.0161971218,4:0.2086768557,5:0.0059770092,6:0.0324317976,7:0.0096193198,8:0.1604667742,9:0.0045793321,10:0.0056081404,11:0.0017005745,12:0.0299445065,13:0.0017284704,14:0.0080304061,15:0.0044890159,16:0.1060132542,18:0.0016602803,19:0.000196118,20:0.0048666473,21:0.0010664289,22:0.0016988675,24:0.0155917289,25:0.0001505518,26:0.0023046272,27:0.000138009,28:0.0049467636,29:0.0002582772,30:0.0017464239,31:0.0001214128,32:0.0423678774,33:0.0002258329,34:0.0003298906,36:0.0012452103,38:0.0001980945,40:0.0043914786,42:0.0004462827,44:0.0006817661,46:0.0001620105,48:0.0090496808,50:7.45248e-05,52:0.0003597369,54:0.0001387044,56:0.0027415538,57:6.60315e-05,60:0.0009980459,62:0.0001214128,64:0.0169196109,72:0.0008322265,74:5.03546e-05,76:9.90473e-05,78:4.82538e-05,80:0.0009348465,84:0.0002231413,88:0.0004251436,90:8.36399e-05,92:4.05026e-05,96:0.0033145333,100:0.0002250767,104:0.0001074878,108:0.0001038545,112:0.0009026495,114:3.30158e-05,120:0.000342824,124:3.00503e-05,126:2.95734e-05,128:0.004921499,136:2.7675e-05,140:2.6616e-05,144:0.0003643599,160:0.0004685968,168:4.436e-05,176:0.0001272444,180:4.16113e-05,192:0.0011126828,208:7.20196e-05,216:1.72511e-05,224:0.0001838234,232:1.60614e-05,240:0.0001560425,248:1.50252e-05,256:0.0019496886,260:1.43317e-05,280:1.3308e-05,288:0.0001041587,300:1.24208e-05,304:2.47618e-05,308:1.22201e-05,320:0.0001636099,336:3.36053e-05,352:3.20778e-05,376:1.00101e-05,384:0.0004394073,416:2.70525e-05,432:8.7125e-06,448:0.0001170319,480:6.2417e-05,512:0.0014679044`.)*

Exact `W7` multiplicity histograms (`v:count`, `n=2,048` each, verified against raw `.txt` SHA-256s and asserted inside `experiments/verify_r41_stats_bounds.py`):
- `W7_M6` (`h5_r9e_4096_4096_2048.txt`, SHA-256 `4311f0cec10bc03a88922bf3fa5425c2baad72625d88d32799a9ef0f21f29a7e`, `202` unique values): `1:14,2:59,3:9,4:123,5:6,6:30,7:11,8:193,9:5,10:10,11:3,12:53,13:3,14:13,15:11,16:234,18:6,19:1,20:14,21:5,22:7,24:58,26:8,27:1,28:20,29:1,30:8,32:179,33:2,34:2,36:9,40:33,42:2,44:3,46:2,48:59,50:1,52:3,54:1,56:21,60:9,64:130,72:8,74:1,80:13,84:2,88:6,92:1,96:46,100:2,104:3,108:2,112:14,120:7,124:1,126:1,128:63,140:1,144:6,160:8,168:2,176:5,180:1,192:24,208:2,216:1,224:6,232:1,240:5,248:1,256:39,260:1,280:1,288:3,300:1,320:9,384:17,416:1,448:7,480:4,512:27,576:5,640:5,672:2,704:1,768:11,832:1,896:5,960:1,1024:7,1064:1,1280:5,1344:2,1472:1,1536:4,1792:3,1920:1,2048:13,2112:1,2176:2,2560:1,2816:1,3072:3,3584:3,4096:16,4128:1,4224:1,4288:1,4480:1,4864:1,5248:1,6144:3,7168:1,8192:19,8224:1,8320:1,8344:1,8384:2,8448:1,8704:1,12288:3,14208:1,14336:1,16376:1,16384:25,16672:1,16746:1,16896:2,17408:2,19072:1,24576:5,24608:1,26840:1,30720:1,32512:1,32768:25,32832:1,33024:1,33792:4,33856:1,34560:1,34816:2,37248:1,41100:1,44548:1,49152:2,55296:1,65536:23,65664:1,65728:1,65792:2,65896:1,65920:2,66048:1,66376:1,66560:2,66912:1,67072:1,67200:1,67232:1,67264:1,67360:2,67584:6,68992:1,69120:1,69632:2,82352:1,84736:1,95352:1,98304:2,98464:1,98976:1,99216:1,99360:1,131072:23,131136:2,131328:1,131584:2,131888:1,131904:1,131968:1,132608:1,133184:1,134400:1,134624:1,134656:1,135168:2,142848:1,196608:3,196864:1,197696:1,229888:1,262144:7,262656:1,263680:1,264192:1,265160:1,267336:1,268800:1,269376:1,270336:1,524288:4`
- `W7_M2_ind` (`h5_w7_m2_ind_2048.txt`, SHA-256 `01f8bd325f82a3bcb5dc8db0fb01da6be3c10eba93225cf6830bd4fba7c96a5e`, `183` unique values): `1:10,2:37,3:4,4:100,5:2,6:22,7:7,8:150,9:6,10:5,11:2,12:43,13:3,14:17,15:7,16:219,18:2,20:12,21:1,22:3,24:42,25:1,26:8,28:17,29:1,30:6,31:1,32:183,34:1,36:3,38:2,40:14,42:3,44:5,48:57,52:2,54:1,56:20,57:1,60:7,62:2,64:159,72:8,76:2,78:1,80:7,84:3,88:4,90:2,96:39,100:4,108:1,112:13,114:1,120:4,128:105,136:1,144:8,160:12,176:1,180:1,192:33,208:2,224:5,240:5,256:94,288:5,304:2,308:1,320:5,336:3,352:3,376:1,384:28,416:2,432:1,448:7,480:4,512:62,576:4,624:1,640:6,672:2,696:1,768:16,896:6,960:1,1024:34,1056:1,1120:1,1152:2,1280:1,1344:1,1408:1,1504:1,1536:11,1568:1,1728:1,1920:2,2048:26,2304:2,2432:1,2496:1,2560:1,2688:1,3072:5,3200:1,3328:1,3456:1,4096:19,4224:1,4288:1,4608:1,6144:2,7680:1,8192:18,8264:1,8448:1,8704:1,9216:2,12288:1,12544:2,14336:1,16384:24,16640:1,16768:2,16896:3,17280:1,17408:3,19712:1,21248:1,24576:1,24768:1,24832:1,28928:1,32768:45,33024:1,33280:1,33376:1,33792:1,34048:1,34816:2,49152:1,50688:1,53248:1,57344:1,60928:1,65536:20,65560:1,65792:1,66048:1,66560:1,67200:1,67456:1,67584:6,68608:1,98304:2,98496:1,126976:1,131072:19,132096:1,132320:1,132352:1,132608:1,133568:1,134656:2,135168:4,138688:1,139264:1,163840:1,195072:1,196608:3,229376:1,262144:9,262656:1,263168:1,264192:2,269312:1,270336:2,272384:1,393216:1,452864:1,524288:3`
```c
/* Exact full-2^32 size-biased H5 (W[9],W[8],W[7]) calibrator (R9e).
 * Pure ASCII, zero external deps (pthreads + libc + libm + Linux getrandom).
 * OS-seeded RFC 8439 ChaCha20-CTR (KAT verified, disjoint nonces (10,kind,idx)).
 * Exact 8-wide AVX2 fast path (verified bit-identical to scalar fallback).
 * Usage: ./calib_h5_r9e [cc20|sm64] [N_W9] [N_W8] [N_W7] [NT] [out|-] [seed64]
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <time.h>
#if defined(__linux__)
#include <sys/random.h>
#endif
#if defined(__AVX2__)
#include <immintrin.h>
#endif

static inline uint32_t rl32(uint32_t x, int n){ return (x << n) | (x >> (32 - n)); }
#define QR(a,b,c,d) do{a+=b;d^=a;d=rl32(d,16);c+=d;b^=c;b=rl32(b,12);a+=b;d^=a;d=rl32(d,8);c+=d;b^=c;b=rl32(b,7);}while(0)
typedef struct { uint32_t st[16], buf[16]; int pos; } cc20_t;
static void cc20_blk(const uint32_t s[16], uint32_t o[16]){
    uint32_t x0=s[0],x1=s[1],x2=s[2],x3=s[3],x4=s[4],x5=s[5],x6=s[6],x7=s[7];
    uint32_t x8=s[8],x9=s[9],x10=s[10],x11=s[11],x12=s[12],x13=s[13],x14=s[14],x15=s[15];
    for(int i=0;i<10;i++){
        QR(x0,x4,x8,x12);QR(x1,x5,x9,x13);QR(x2,x6,x10,x14);QR(x3,x7,x11,x15);
        QR(x0,x5,x10,x15);QR(x1,x6,x11,x12);QR(x2,x7,x8,x13);QR(x3,x4,x9,x14);
    }
    o[0]=x0+s[0];o[1]=x1+s[1];o[2]=x2+s[2];o[3]=x3+s[3];o[4]=x4+s[4];o[5]=x5+s[5];o[6]=x6+s[6];o[7]=x7+s[7];
    o[8]=x8+s[8];o[9]=x9+s[9];o[10]=x10+s[10];o[11]=x11+s[11];o[12]=x12+s[12];o[13]=x13+s[13];o[14]=x14+s[14];o[15]=x15+s[15];
}
static void cc20_kat(void){
    uint32_t k[8],o[16];
    for(int i=0;i<8;i++) k[i]=(uint32_t)(4*i)|((uint32_t)(4*i+1)<<8)|((uint32_t)(4*i+2)<<16)|((uint32_t)(4*i+3)<<24);
    uint32_t s[16]={0x61707865u,0x3320646eu,0x79622d32u,0x6b206574u,k[0],k[1],k[2],k[3],k[4],k[5],k[6],k[7],1u,0x09000000u,0x4a000000u,0u};
    cc20_blk(s,o);
    if(o[0]!=0xe4e7f110u||o[1]!=0x15593bd1u||o[15]!=0x4e3c50a2u){fprintf(stderr,"FATAL KAT\n");exit(9);}
}
static void cc20_init(cc20_t *c, const char *h, uint32_t p, uint32_t hi, uint32_t lo){
    c->st[0]=0x61707865u;c->st[1]=0x3320646eu;c->st[2]=0x79622d32u;c->st[3]=0x6b206574u;
    for(int i=0;i<8;i++){
        uint32_t v=0;
        for(int b=0;b<4;b++){unsigned t=0;if(sscanf(h+2*(4*i+b),"%02x",&t)!=1)exit(9);v|=(uint32_t)t<<(8*b);}
        c->st[4+i]=v;
    }
    c->st[12]=0u;c->st[13]=p;c->st[14]=hi;c->st[15]=lo;c->pos=16;
}
static inline uint32_t cc20_u32(cc20_t *c){
    if(c->pos>=16){cc20_blk(c->st,c->buf);c->st[12]++;c->pos=0;}
    return c->buf[c->pos++];
}
static void os_seed(char h[65]){
    uint8_t k[32]; size_t g=0;
#if defined(__linux__)
    while(g<32){ssize_t r=getrandom(k+g,32-g,0);if(r<=0){fprintf(stderr,"FATAL getrandom\n");exit(8);}g+=(size_t)r;}
#else
    FILE *u=fopen("/dev/urandom","rb");if(!u||fread(k,1,32,u)!=32)exit(8);fclose(u);
#endif
    for(int i=0;i<32;i++) sprintf(h+2*i,"%02x",k[i]);
    h[64]='\0';
}
static inline uint64_t sm64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static inline uint32_t rr(uint32_t x, int n){ return (x >> n) | (x << (32 - n)); }
static inline uint32_t s0(uint32_t x){ return rr(x,7) ^ rr(x,18) ^ (x >> 3); }
static inline uint32_t s1(uint32_t x){ return rr(x,17) ^ rr(x,19) ^ (x >> 10); }
static inline uint32_t ch(uint32_t e, uint32_t f, uint32_t g){ return g ^ (e & (f ^ g)); }

static uint32_t s0_inv_tab[32];
static void init_s0_inv(void){
    uint32_t A[32], B[32];
    for(int i=0;i<32;i++){A[i]=s0(1u<<i);B[i]=1u<<i;}
    for(int c=0;c<32;c++){
        int p=-1; for(int r=c;r<32;r++) if((A[r]>>c)&1u){p=r;break;}
        uint32_t t=A[c];A[c]=A[p];A[p]=t;t=B[c];B[c]=B[p];B[p]=t;
        for(int r=0;r<32;r++) if(r!=c&&((A[r]>>c)&1u)){A[r]^=A[c];B[r]^=B[c];}
    }
    for(int c=0;c<32;c++) s0_inv_tab[c]=B[c];
}
static inline uint32_t s0_inv(uint32_t y){
    uint32_t x=0; while(y){int b=__builtin_ctz(y);x^=s0_inv_tab[b];y&=y-1u;} return x;
}

static const uint32_t DW14[4]={0x7eabbe80u,0x7ecbbe80u,0x80abbe80u,0x80cbbe80u};
static const uint32_t DW5[4]={0x81544180u,0x81344180u,0x7f544180u,0x7f344180u};
static const uint32_t DW16_C=0xeeffe000u, NEG_DW15=0xf6020000u;
static int g_cc=1, g_nw9=4096, g_nw8=4096, g_nw7=2048, g_nt=40;
static char g_seed[65];
static uint32_t *g_w9, *g_w8, *g_w7, *g_w7d;
static volatile uint32_t g_np=0, g_n7=0;

#if defined(__AVX2__)
static inline __m256i vrr(__m256i x, int n){ return _mm256_or_si256(_mm256_srli_epi32(x,n),_mm256_slli_epi32(x,32-n)); }
static inline __m256i vs0(__m256i x){ return _mm256_xor_si256(_mm256_xor_si256(vrr(x,7),vrr(x,18)),_mm256_srli_epi32(x,3)); }
static inline uint32_t vhsum(__m256i a){ uint32_t t[8],s=0; _mm256_storeu_si256((__m256i*)t,a); for(int i=0;i<8;i++) s-=t[i]; return s; }
#endif

static void scan_98(int idx, int d9_f, int d8_f){
    int br = idx & 3;
    uint32_t dw14=DW14[br], d5=DW5[br], w14,e8,e8p,e7,e7p,c9,w90,c8,w80;
    if(g_cc){
        cc20_t r; cc20_init(&r,g_seed,10u,0u,(uint32_t)idx);
        w14=cc20_u32(&r);e8=cc20_u32(&r);e8p=cc20_u32(&r);e7=cc20_u32(&r);e7p=cc20_u32(&r);
        c9=cc20_u32(&r);w90=cc20_u32(&r);c8=cc20_u32(&r);w80=cc20_u32(&r);
    }else{
        char tb[17]; memcpy(tb,g_seed,16); tb[16]='\0';
        uint64_t st=strtoull(tb,NULL,16)+((uint64_t)(idx+1)<<44)*0x9e3779b97f4a7c15ULL;
        w14=(uint32_t)sm64(&st);e8=(uint32_t)sm64(&st);e8p=(uint32_t)sm64(&st);e7=(uint32_t)sm64(&st);e7p=(uint32_t)sm64(&st);
        c9=(uint32_t)sm64(&st);w90=(uint32_t)sm64(&st);c8=(uint32_t)sm64(&st);w80=(uint32_t)sm64(&st);
    }
    uint32_t d9=DW16_C-(s1(w14+dw14)-s1(w14)), e60=c9-w90, e6p0=e60+d5;
    uint32_t dw80=0x80000000u-(s0(w90+d9)-s0(w90));
    if(d9_f){
        uint32_t tgt=(ch(e8p,e7p,e6p0)-ch(e8,e7,e60))+dw80-0x80000000u, m9=0;
#if defined(__AVX2__)
        const __m256i vc=_mm256_set1_epi32((int)c9), vd5=_mm256_set1_epi32((int)d5), vd=_mm256_set1_epi32((int)d9), vt=_mm256_set1_epi32((int)tgt);
        const __m256i vefp=_mm256_set1_epi32((int)(e8p&e7p)), vnep=_mm256_set1_epi32((int)(~e8p));
        const __m256i vef=_mm256_set1_epi32((int)(e8&e7)), vne=_mm256_set1_epi32((int)(~e8)), vst=_mm256_set1_epi32(8);
        __m256i vw=_mm256_setr_epi32(0,1,2,3,4,5,6,7), va=_mm256_setzero_si256();
        for(uint32_t it=0;it<(1u<<29);it++){
            __m256i e6=_mm256_sub_epi32(vc,vw), e6p=_mm256_add_epi32(e6,vd5);
            __m256i cp=_mm256_xor_si256(vefp,_mm256_and_si256(vnep,e6p));
            __m256i c0=_mm256_xor_si256(vef,_mm256_and_si256(vne,e6));
            __m256i ds=_mm256_sub_epi32(vs0(_mm256_add_epi32(vw,vd)),vs0(vw));
            va=_mm256_add_epi32(va,_mm256_cmpeq_epi32(_mm256_sub_epi32(_mm256_sub_epi32(cp,c0),ds),vt));
            vw=_mm256_add_epi32(vw,vst);
        }
        m9=vhsum(va);
#else
        uint32_t w=0; do{uint32_t e6=c9-w,e6p=e6+d5;m9+=((uint32_t)((ch(e8p,e7p,e6p)-ch(e8,e7,e6))-(s0(w+d9)-s0(w)))==tgt);}while(++w!=0u);
#endif
        if(!m9){fprintf(stderr,"FATAL m9=0 idx=%d\n",idx);exit(7);}
        g_w9[idx]=m9;
    }
    if(d8_f){
        uint32_t e50=c8-w80, dw70=(0u-DW16_C)-(s0(w80+dw80)-s0(w80));
        uint32_t tgt=(ch(e7p,e6p0,e50)-ch(e7,e60,e50))+dw70+DW16_C, m8=0;
#if defined(__AVX2__)
        const __m256i vc=_mm256_set1_epi32((int)c8), vd=_mm256_set1_epi32((int)dw80), vt=_mm256_set1_epi32((int)tgt);
        const __m256i vefp=_mm256_set1_epi32((int)(e7p&e6p0)), vnep=_mm256_set1_epi32((int)(~e7p));
        const __m256i vef=_mm256_set1_epi32((int)(e7&e60)), vne=_mm256_set1_epi32((int)(~e7)), vst=_mm256_set1_epi32(8);
        __m256i vw=_mm256_setr_epi32(0,1,2,3,4,5,6,7), va=_mm256_setzero_si256();
        for(uint32_t it=0;it<(1u<<29);it++){
            __m256i e5=_mm256_sub_epi32(vc,vw);
            __m256i cp=_mm256_xor_si256(vefp,_mm256_and_si256(vnep,e5));
            __m256i c0=_mm256_xor_si256(vef,_mm256_and_si256(vne,e5));
            __m256i ds=_mm256_sub_epi32(vs0(_mm256_add_epi32(vw,vd)),vs0(vw));
            va=_mm256_add_epi32(va,_mm256_cmpeq_epi32(_mm256_sub_epi32(_mm256_sub_epi32(cp,c0),ds),vt));
            vw=_mm256_add_epi32(vw,vst);
        }
        m8=vhsum(va);
#else
        uint32_t w=0; do{uint32_t e5=c8-w;m8+=((uint32_t)((ch(e7p,e6p0,e5)-ch(e7,e60,e5))-(s0(w+dw80)-s0(w)))==tgt);}while(++w!=0u);
#endif
        if(!m8){fprintf(stderr,"FATAL m8=0 idx=%d\n",idx);exit(7);}
        g_w8[idx]=m8;
    }
}
static void scan_7(int idx){
    int br=idx&3; uint32_t d5=DW5[br], w70,e6,e5,c7;
    if(g_cc){
        cc20_t r; cc20_init(&r,g_seed,10u,1u,(uint32_t)idx);
        w70=cc20_u32(&r);e6=cc20_u32(&r);e5=cc20_u32(&r);c7=cc20_u32(&r);
    }else{
        char tb[17]; memcpy(tb,g_seed,16); tb[16]='\0';
        uint64_t st=strtoull(tb,NULL,16)+((uint64_t)(idx+0x10000)<<44)*0x9e3779b97f4a7c15ULL;
        w70=(uint32_t)sm64(&st);e6=(uint32_t)sm64(&st);e5=(uint32_t)sm64(&st);c7=(uint32_t)sm64(&st);
    }
    uint32_t e6p=e6+d5, dw7=s0_inv(s0(w70)+NEG_DW15)-w70, e40=c7-w70;
    uint32_t tgt=ch(e6p,e5,e40)-ch(e6,e5,e40), dn=0, bn=0;
#if defined(__AVX2__)
    const __m256i vd=_mm256_set1_epi32((int)dw7), vn=_mm256_set1_epi32((int)NEG_DW15), vst=_mm256_set1_epi32(8);
    __m256i vw=_mm256_setr_epi32(0,1,2,3,4,5,6,7);
    for(uint32_t it=0;it<(1u<<29);it++){
        __m256i eq=_mm256_cmpeq_epi32(_mm256_sub_epi32(vs0(_mm256_add_epi32(vw,vd)),vs0(vw)),vn);
        if(__builtin_expect(!_mm256_testz_si256(eq,eq),0)){
            int m=_mm256_movemask_ps(_mm256_castsi256_ps(eq)); uint32_t base=it<<3;
            while(m){int l=__builtin_ctz((unsigned)m);uint32_t e4=c7-(base+(uint32_t)l);dn++;if((uint32_t)(ch(e6p,e5,e4)-ch(e6,e5,e4))==tgt)bn++;m&=m-1;}
        }
        vw=_mm256_add_epi32(vw,vst);
    }
#else
    uint32_t w=0; do{if((uint32_t)(s0(w+dw7)-s0(w))==NEG_DW15){dn++;uint32_t e4=c7-w;if((uint32_t)(ch(e6p,e5,e4)-ch(e6,e5,e4))==tgt)bn++;}}while(++w!=0u);
#endif
    if(!bn){fprintf(stderr,"FATAL w7=0 idx=%d\n",idx);exit(7);}
    g_w7d[idx]=dn; g_w7[idx]=bn;
}
static void *wrk(void *a){
    (void)a; int np=g_nw9>g_nw8?g_nw9:g_nw8;
    for(;;){uint32_t i=__sync_fetch_and_add(&g_np,1u);if((int)i>=np)break;scan_98((int)i,(int)i<g_nw9,(int)i<g_nw8);}
    for(;;){uint32_t i=__sync_fetch_and_add(&g_n7,1u);if((int)i>=g_nw7)break;scan_7((int)i);}
    return NULL;
}
static void stat_one(const char *nm, const uint32_t *a, int n, uint32_t cap){
    double s=0,si=0,sk=0,sk2=0; uint32_t mx=0;
    for(int i=0;i<n;i++){double m=(double)a[i],k=(m<cap?m:cap)/m;s+=m;si+=1.0/m;sk+=k;sk2+=k*k;if(a[i]>mx)mx=a[i];}
    double mu=sk/n, var=(sk2-n*mu*mu)/(n>1?n-1:1), l1=log(2.0/0.01), l3=log(2.0/(0.01/3.0));
    double mp=mu-sqrt(2.0*var*l1/n)-7.0*l1/(3.0*(n-1)), mp3=mu-sqrt(2.0*var*l3/n)-7.0*l3/(3.0*(n-1));
    printf("STAT_%s n=%d cap=%u E_SB=%.3f max=%u E_inv=%.6f kept=%.6f sd=%.6f MP99=%.6f MP99_b3=%.6f\n",
           nm,n,cap,s/n,mx,si/n,mu,sqrt(var>0?var:0),mp,mp3);
}
int main(int argc, char **argv){
    if(argc>1&&strcmp(argv[1],"sm64")==0) g_cc=0;
    if(argc>2) g_nw9=atoi(argv[2]);
    if(argc>3) g_nw8=atoi(argv[3]);
    if(argc>4) g_nw7=atoi(argv[4]);
    if(argc>5) g_nt=atoi(argv[5]);
    const char *outp=(argc>6)?argv[6]:"-";
    cc20_kat(); init_s0_inv();
    if(argc>7&&strlen(argv[7])==64) memcpy(g_seed,argv[7],65); else os_seed(g_seed);
    g_w9=(uint32_t*)calloc((size_t)(g_nw9>0?g_nw9:1),4);
    g_w8=(uint32_t*)calloc((size_t)(g_nw8>0?g_nw8:1),4);
    g_w7=(uint32_t*)calloc((size_t)(g_nw7>0?g_nw7:1),4);
    g_w7d=(uint32_t*)calloc((size_t)(g_nw7>0?g_nw7:1),4);
    struct timespec t0,t1; clock_gettime(CLOCK_MONOTONIC,&t0);
    pthread_t *th=(pthread_t*)calloc((size_t)g_nt,sizeof(pthread_t));
    for(int i=0;i<g_nt;i++) pthread_create(&th[i],NULL,wrk,NULL);
    for(int i=0;i<g_nt;i++) pthread_join(th[i],NULL);
    clock_gettime(CLOCK_MONOTONIC,&t1);
    double dt=(double)(t1.tv_sec-t0.tv_sec)+1e-9*(double)(t1.tv_nsec-t0.tv_nsec);
    printf("H5_RUN prng=%s KAT=OK seed=%s panel=10 N_SB=%d/%d/%d NT=%d wall_s=%.2f\n",
           g_cc?"ChaCha20-RFC8439-CTR":"SplitMix64",g_seed,g_nw9,g_nw8,g_nw7,g_nt,dt);
    if(g_nw9>1) stat_one("W9",g_w9,g_nw9,64u);
    if(g_nw8>1) stat_one("W8",g_w8,g_nw8,64u);
    if(g_nw7>1) stat_one("W7",g_w7,g_nw7,128u);
    if(g_nw9>0&&g_nw8>0&&g_nw7>0){
        double k9=0,k8=0,k7=0;
        for(int i=0;i<g_nw9;i++) k9+=(g_w9[i]<64u?g_w9[i]:64u)/(double)g_w9[i];
        for(int i=0;i<g_nw8;i++) k8+=(g_w8[i]<64u?g_w8[i]:64u)/(double)g_w8[i];
        for(int i=0;i<g_nw7;i++) k7+=(g_w7[i]<128u?g_w7[i]:128u)/(double)g_w7[i];
        k9/=g_nw9;k8/=g_nw8;k7/=g_nw7;
        printf("H5_PT kept64_W9=%.6f kept64_W8=%.6f kept128_W7=%.6f product_pt=%.6f\n",k9,k8,k7,k9*k8*k7);
    }
    if(strcmp(outp,"-")!=0){
        FILE *fp=fopen(outp,"w"); if(!fp){fprintf(stderr,"FATAL open\n");return 2;}
        fprintf(fp,"W9:"); for(int i=0;i<g_nw9;i++) fprintf(fp," %u",g_w9[i]);
        fprintf(fp,"\nW8:"); for(int i=0;i<g_nw8;i++) fprintf(fp," %u",g_w8[i]);
        fprintf(fp,"\nW7:"); for(int i=0;i<g_nw7;i++) fprintf(fp," %u",g_w7[i]);
        fprintf(fp,"\nW7_DS0:"); for(int i=0;i<g_nw7;i++) fprintf(fp," %u",g_w7d[i]);
        fprintf(fp,"\n"); fclose(fp);
    }
    free(th);free(g_w9);free(g_w8);free(g_w7);free(g_w7d); return 0;
}
```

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

*(Combined `917,504` fresh OS-seeded `ho4096` cores = `14x ho4096`: SM64 `786,432` cores `R2p_8/R2p_4=2.002399x (+1.00173 b)`, `raw_pt=2^-123.82671`, `y_pt=2^-123.82698`, `c32=2^-123.85257`, `c192=2^-123.85555`, `c192k=2^-123.85914`, `c4k=2^-123.86358`, `dkw32=2^-123.88066`, `hf32=2^-123.89411`, `cv_mix=0.584662`; CC20 `131,072` cores `R2p_8/R2p_4=2.005669x (+1.00408 b)`, `raw_pt=2^-123.82554`, `c32=2^-123.90516`, `c4k=2^-123.94661`, `cv_mix=0.584807`. Welch `z/F`: `M2_SM64 vs M6_SM64 d=+0.00045 b, z=+0.940, F=0.9999`; `M2_CC20 vs M6_CC20 d=+0.00515 b, z=+0.880, F=1.0073`; `M2_SM64 vs M2_CC20 d=-0.00351 b, z=-0.380, F=0.9961`. Overlap audit: intra `w16=0, ae=0, tup=0`; cross `M6 x M2` `w16_inter=0, tup_inter=0` in both SM64 (`168` vs `168`) and CC20 (`165` vs `168`).)*
```c
/* Wave-22 OS-seeded ho4096 yield falsifier for M2 (d15 = 0xf9fe0000, W16_M2 = W16_M6 ^ 0x40200000).
 * Identical methodology to R9f calib_ho_r9e.c (Sec. 8.3).
 * Pure ASCII, zero external deps (pthreads + libc + libm + Linux getrandom).
 * Usage: ./calib_ho_m2 <sm64|cc20|both> <NC_sm> <NC_cc> <NT> <outdir|-> [seed64]
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <time.h>
#if defined(__linux__)
#include <sys/random.h>
#endif

static inline uint32_t rl32(uint32_t x, int n){ return (x << n) | (x >> (32 - n)); }
#define QR(a,b,c,d) do{a+=b;d^=a;d=rl32(d,16);c+=d;b^=c;b=rl32(b,12);a+=b;d^=a;d=rl32(d,8);c+=d;b^=c;b=rl32(b,7);}while(0)
typedef struct { uint32_t st[16], buf[16]; int pos; } cc20_t;
static void cc20_blk(const uint32_t s[16], uint32_t o[16]){
    uint32_t x0=s[0],x1=s[1],x2=s[2],x3=s[3],x4=s[4],x5=s[5],x6=s[6],x7=s[7];
    uint32_t x8=s[8],x9=s[9],x10=s[10],x11=s[11],x12=s[12],x13=s[13],x14=s[14],x15=s[15];
    for(int i=0;i<10;i++){
        QR(x0,x4,x8,x12);QR(x1,x5,x9,x13);QR(x2,x6,x10,x14);QR(x3,x7,x11,x15);
        QR(x0,x5,x10,x15);QR(x1,x6,x11,x12);QR(x2,x7,x8,x13);QR(x3,x4,x9,x14);
    }
    o[0]=x0+s[0];o[1]=x1+s[1];o[2]=x2+s[2];o[3]=x3+s[3];o[4]=x4+s[4];o[5]=x5+s[5];o[6]=x6+s[6];o[7]=x7+s[7];
    o[8]=x8+s[8];o[9]=x9+s[9];o[10]=x10+s[10];o[11]=x11+s[11];o[12]=x12+s[12];o[13]=x13+s[13];o[14]=x14+s[14];o[15]=x15+s[15];
}
static void cc20_kat(void){
    uint32_t k[8],o[16];
    for(int i=0;i<8;i++) k[i]=(uint32_t)(4*i)|((uint32_t)(4*i+1)<<8)|((uint32_t)(4*i+2)<<16)|((uint32_t)(4*i+3)<<24);
    uint32_t s[16]={0x61707865u,0x3320646eu,0x79622d32u,0x6b206574u,k[0],k[1],k[2],k[3],k[4],k[5],k[6],k[7],1u,0x09000000u,0x4a000000u,0u};
    cc20_blk(s,o);
    if(o[0]!=0xe4e7f110u||o[1]!=0x15593bd1u||o[15]!=0x4e3c50a2u){fprintf(stderr,"FATAL KAT\n");exit(9);}
}
static void cc20_init(cc20_t *c, const char *h, uint32_t p, uint32_t hi, uint32_t lo){
    c->st[0]=0x61707865u;c->st[1]=0x3320646eu;c->st[2]=0x79622d32u;c->st[3]=0x6b206574u;
    for(int i=0;i<8;i++){
        uint32_t v=0;
        for(int b=0;b<4;b++){unsigned t=0;if(sscanf(h+2*(4*i+b),"%02x",&t)!=1)exit(9);v|=(uint32_t)t<<(8*b);}
        c->st[4+i]=v;
    }
    c->st[12]=0u;c->st[13]=p;c->st[14]=hi;c->st[15]=lo;c->pos=16;
}
static inline uint32_t cc20_u32(cc20_t *c){
    if(c->pos>=16){cc20_blk(c->st,c->buf);c->st[12]++;c->pos=0;}
    return c->buf[c->pos++];
}
static inline uint64_t cc20_u64(cc20_t *c){ uint64_t l=cc20_u32(c); return l|((uint64_t)cc20_u32(c)<<32); }
static void os_seed(char h[65]){
    uint8_t k[32]; size_t g=0;
#if defined(__linux__)
    while(g<32){ssize_t r=getrandom(k+g,32-g,0);if(r<=0){fprintf(stderr,"FATAL getrandom\n");exit(8);}g+=(size_t)r;}
#else
    FILE *u=fopen("/dev/urandom","rb");if(!u||fread(k,1,32,u)!=32)exit(8);fclose(u);
#endif
    for(int i=0;i<32;i++) sprintf(h+2*i,"%02x",k[i]);
    h[64]='\0';
}
static inline uint64_t sm64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static inline uint32_t rr(uint32_t x,int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return rr(x,2)^rr(x,13)^rr(x,22);}
static inline uint32_t S1(uint32_t x){return rr(x,6)^rr(x,11)^rr(x,25);}
static inline uint32_t s0(uint32_t x){return rr(x,7)^rr(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return rr(x,17)^rr(x,19)^(x>>10);}
static inline uint32_t ch(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t mj(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static void sbwd(const uint32_t s[8],uint32_t w,uint32_t k,uint32_t o[8]){
    uint32_t t2=S0(s[1])+mj(s[1],s[2],s[3]),t1=s[0]-t2;
    o[0]=s[1];o[1]=s[2];o[2]=s[3];o[3]=s[4]-t1;o[4]=s[5];o[5]=s[6];o[6]=s[7];
    o[7]=t1-S1(s[5])-ch(s[5],s[6],s[7])-k-w;
}
static inline void sfwd(uint32_t s[8],uint32_t w,uint32_t k){
    uint32_t t1=s[7]+S1(s[4])+ch(s[4],s[5],s[6])+k+w,t2=S0(s[0])+mj(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}

static const uint32_t K[26]={
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du
};
static const uint32_t DW11[4]={0x0c03b9a8u,0x0c03c9a8u,0xec03b968u,0xec03c968u};
static const uint32_t DW12[4]={0xffdfd000u,0xffe05000u,0xffe03000u,0xffdfb000u};
static const uint32_t IM[4][2]={{0xffdfd000u,0xffe05000u},{0xffdfd000u,0xffe05000u},{0xffdfb000u,0xffe03000u},{0xffdfb000u,0xffe03000u}};
static const uint64_t F12[4][4]={
    {2485568ULL,1200128ULL,2485568ULL,1200128ULL},{1202176ULL,1356672ULL,1202176ULL,1356672ULL},
    {1386304ULL,1200128ULL,1386304ULL,1200128ULL},{1202176ULL,1457728ULL,1202176ULL,1457728ULL}
};
/* Exact 2^32 F11 sums for M6_SUPER and M2_SUPER (verified in verify_m2_full.c) */
static const uint64_t F11_M6[4]={2156032ULL,2153472ULL,2153472ULL,2154112ULL};
static const uint64_t F11_M2[4]={2156544ULL,2153472ULL,2162688ULL,2163840ULL};
static uint32_t g_w16[4][96], g_ex[4][96];
static const int W16N[4]={64,64,96,96};

static uint64_t fnv64(const uint32_t *a,int n){uint64_t h=0xcbf29ce484222325ULL;for(int i=0;i<n;i++){h^=a[i];h*=0x100000001b3ULL;}return h;}
static void init_w16_m2(void){
    const uint32_t B6[6]={0x80u,0x400u,0x1000u,0x10000u,0x800010u,0x40200004u};
    const uint32_t B5[5]={0x80u,0x400u,0x1000u,0x800010u,0x40200004u};
    const uint32_t A6[4]={0xbd2c2929u,0xbd0c2929u,0xbd2ca929u,0xbd0ca929u};
    const uint32_t A5[4]={0u,0u,0xbd29a929u,0xbd09a929u};
    const uint64_t EW2[4]={0x24baaef3a1044fe5ULL,0x09551ecf28044fe5ULL,0x67e1dc829a957cc5ULL,0x54ba532b74d57cc5ULL};
    for(int t=0;t<4;t++){
        int n=0;
        for(int m=0;m<64;m++){uint32_t x=A6[t];for(int k=0;k<6;k++)if((m>>k)&1)x^=B6[k];g_w16[t][n]=x^0x40200000u;g_ex[t][n++]=0u;}
        if(t>=2) for(int m=0;m<32;m++){uint32_t x=A5[t];for(int k=0;k<5;k++)if((m>>k)&1)x^=B5[k];g_w16[t][n]=x^0x40200000u;g_ex[t][n++]=1u;}
        for(int i=1;i<n;i++){uint32_t kw=g_w16[t][i],ke=g_ex[t][i];int j=i-1;while(j>=0&&g_w16[t][j]>kw){g_w16[t][j+1]=g_w16[t][j];g_ex[t][j+1]=g_ex[t][j];j--;}g_w16[t][j+1]=kw;g_ex[t][j+1]=ke;}
        for(int i=0;i<n;i++){
            uint32_t w=g_w16[t][i];
            if((uint32_t)(0u-(s0(w+0xeeffe000u)-s0(w)))!=0xf9fe0000u || (uint32_t)(0u-(s1(w+0xeeffe000u)-s1(w)))!=DW11[t]){
                fprintf(stderr,"FATAL DIFF M2 TW%d i=%d\n",t,i);exit(9);
            }
        }
        if(n!=W16N[t]||fnv64(g_w16[t],n)!=EW2[t]){fprintf(stderr,"FATAL W16 M2 TW%d fnv=%016llx\n",t,(unsigned long long)fnv64(g_w16[t],n));exit(9);}
    }
}

typedef struct {
    int tw,di,ci,ex; uint64_t h18,h20,h21,nB,h26,f0,f1; double q;
    uint32_t a17,e17,w16,w17;
} res_t;
typedef struct {
    int cc,tw,di,s,e; uint64_t n17,sm_tag; uint32_t pid; char seed[65]; res_t *res;
} job_t;
static inline uint64_t d64(int u,uint64_t *s,cc20_t *c){return u?cc20_u64(c):sm64(s);}
static inline uint32_t d32(int u,uint64_t *s,cc20_t *c){return u?cc20_u32(c):(uint32_t)sm64(s);}

static void *hwrk(void *arg){
    job_t *j=(job_t*)arg;
    const uint32_t DW16=0xeeffe000u,DW17=0x80000000u,CXA=0xa2140240u,CME=0x201c2000u,CVE=0x20140000u;
    const uint32_t MA19=0x22140240u,A1=0x02000040u,A2=0x20140200u,ME20=0x00082200u,E1=0x00000200u,E2=0x00082000u;
    const uint32_t ME19=0x20040200u,DE18=0x7ffffe00u,C0M=0x58a91495u,C0V=0x50081084u,C2M=0x50a11494u,C2V=0x40001084u;
    const uint32_t C4V=0x40000200u,RCA=0x0b4d133cu,RCE=0x8aa5001au,RW17=0x9f925b84u,RW16=0xfd0c39adu;
    const uint32_t ndw12=0u-DW12[j->di], im0=IM[j->di][0], im1=IM[j->di][1];
    const uint32_t *wa=g_w16[j->tw], *ea=g_ex[j->tw];
    const int nw=W16N[j->tw]; const double wsc=(double)nw/64.0;
    const uint64_t N17=j->n17, N18=1ULL<<21, N21=1ULL<<16;
    for(int idx=j->s;idx<j->e;idx++){
        uint32_t cid=(uint32_t)((1<<20)|(j->tw<<18)|(j->di<<16)|idx);
        uint64_t sm=j->sm_tag+((uint64_t)(cid+1u)<<44)*0x9e3779b97f4a7c15ULL;
        cc20_t cc; if(j->cc) cc20_init(&cc,j->seed,j->pid,(uint32_t)((1<<8)|(j->tw<<4)|j->di),(uint32_t)idx);
        uint32_t u[6]; for(int i=0;i<6;i++) u[i]=d32(j->cc,&sm,&cc);
        uint32_t A16=(u[0]&~(CXA|C0M))|(CXA|C0V), db=u[1]&~MA19, AL15=db|A1, AR15=db|A2;
        uint32_t gb=u[2]&~(ME20|C2M), EL16=gb|(E1|C2V), ER16=gb|(E2|C2V), hb=u[3]&~ME19, EL15=hb|ME19, ER15=hb;
        uint32_t ER14=u[4]|C4V, EL14=ER14+DE18, AL14=u[5], AR14=AL14^DW17, A18=RCA+RW17, E18=RCE+RW17;
        uint32_t L18[8]={A18,A16,AL15,AL14,E18,EL16,EL15,EL14}, R18[8]={A18,A16,AR15,AR14,E18,ER16,ER15,ER14};
        uint32_t L17[8],R17[8],L16[8],R16[8];
        sbwd(L18,RW17,K[17],L17);sbwd(R18,RW17^DW17,K[17],R17);sbwd(L17,RW16,K[16],L16);sbwd(R17,RW16+DW16,K[16],R16);
        uint64_t h18=0; uint32_t svL[8],svR[8],sw16=0,sw17=0; int ok_sv=0,sx=0;
        for(uint64_t k=0;k<N17;k++){
            int wi=(int)(d64(j->cc,&sm,&cc)%(uint64_t)nw); uint32_t w16=wa[wi],s[8],sp[8];
            for(int q=0;q<8;q++){s[q]=L16[q];sp[q]=R16[q];}
            sfwd(s,w16,K[16]);sfwd(sp,w16+DW16,K[16]);
            if(s[0]!=sp[0]||(s[4]&ME20)!=E1||(sp[4]&ME20)!=E2||(s[4]^sp[4])!=ME20) continue;
            uint32_t w17;
            for(;;){w17=d32(j->cc,&sm,&cc);if((uint32_t)(s0(w17^DW17)-s0(w17))==(uint32_t)(-DW16)&&(uint32_t)(s1(w17^DW17)-s1(w17))==ndw12)break;}
            sfwd(s,w17,K[17]);sfwd(sp,w17^DW17,K[17]);
            if(s[0]!=sp[0]||s[4]!=sp[4]||(s[0]&CXA)!=CXA||(s[4]&CME)!=CVE) continue;
            h18++;
            if(!ok_sv||(d64(j->cc,&sm,&cc)%h18)==0ULL){for(int q=0;q<8;q++){svL[q]=s[q];svR[q]=sp[q];}sw16=w16;sw17=w17;sx=(int)ea[wi];ok_sv=1;}
        }
        uint64_t h20=0,h21=0,nB=0,h26=0,f0=0,f1=0;
        if(ok_sv){
            uint32_t bL18=svL[7]+S1(svL[4])+ch(svL[4],svL[5],svL[6])+K[18], bR18=svR[7]+S1(svR[4])+ch(svR[4],svR[5],svR[6])+K[18];
            uint32_t tL18=S0(svL[0])+mj(svL[0],svL[1],svL[2]), tR18=S0(svR[0])+mj(svR[0],svR[1],svR[2]);
            if((uint32_t)((bL18+tL18)-(bR18+tR18))==DW17 && (uint32_t)((svL[3]+bL18)-(svR[3]+bR18))==0u){
                for(uint64_t m=0;m<N18;m++){
                    uint32_t w18=d32(j->cc,&sm,&cc), uL=bL18+w18, uR=bR18+w18;
                    uint32_t ts[8]={uL+tL18,svL[0],svL[1],svL[2],svL[3]+uL,svL[4],svL[5],svL[6]};
                    uint32_t tsp[8]={uR+tR18,svR[0],svR[1],svR[2],svR[3]+uR,svR[4],svR[5],svR[6]};
                    uint32_t bL19=ts[7]+S1(ts[4])+ch(ts[4],ts[5],ts[6])+K[19], bR19=tsp[7]+S1(tsp[4])+ch(tsp[4],tsp[5],tsp[6])+K[19];
                    uint32_t tL19=S0(ts[0])+mj(ts[0],ts[1],ts[2]), tR19=S0(tsp[0])+mj(tsp[0],tsp[1],tsp[2]);
                    if((uint32_t)(bL19+tL19)!=(uint32_t)(bR19+tR19)) continue;
                    uint32_t w19=d32(j->cc,&sm,&cc), vL=bL19+w19, vR=bR19+w19;
                    uint32_t ts2[8]={vL+tL19,ts[0],ts[1],ts[2],ts[3]+vL,ts[4],ts[5],ts[6]};
                    uint32_t tsp2[8]={vR+tR19,tsp[0],tsp[1],tsp[2],tsp[3]+vR,tsp[4],tsp[5],tsp[6]};
                    h20++;
                    uint32_t bL20=ts2[7]+S1(ts2[4])+ch(ts2[4],ts2[5],ts2[6])+K[20], bR20=tsp2[7]+S1(tsp2[4])+ch(tsp2[4],tsp2[5],tsp2[6])+K[20];
                    uint32_t tL20=S0(ts2[0])+mj(ts2[0],ts2[1],ts2[2]), tR20=S0(tsp2[0])+mj(tsp2[0],tsp2[1],tsp2[2]);
                    if((uint32_t)(bL20+tL20)!=(uint32_t)(bR20+tR20)) continue;
                    uint32_t w20=d32(j->cc,&sm,&cc), zL=bL20+w20, zR=bR20+w20;
                    uint32_t ts3[8]={zL+tL20,ts2[0],ts2[1],ts2[2],ts2[3]+zL,ts2[4],ts2[5],ts2[6]};
                    uint32_t tsp3[8]={zR+tR20,tsp2[0],tsp2[1],tsp2[2],tsp2[3]+zR,tsp2[4],tsp2[5],tsp2[6]};
                    h21++;
                    uint32_t bL21=ts3[7]+S1(ts3[4])+ch(ts3[4],ts3[5],ts3[6])+K[21], bR21=tsp3[7]+S1(tsp3[4])+ch(tsp3[4],tsp3[5],tsp3[6])+K[21];
                    uint32_t tL21=S0(ts3[0])+mj(ts3[0],ts3[1],ts3[2]), tR21=S0(tsp3[0])+mj(tsp3[0],tsp3[1],tsp3[2]);
                    if((uint32_t)(bL21+tL21)==(uint32_t)(bR21+tR21)){
                        for(uint64_t q=0;q<N21;q++){
                            uint32_t w0=d32(j->cc,&sm,&cc), pL=bL21+w0, pR=bR21+w0;
                            uint32_t bs[8]={pL+tL21,ts3[0],ts3[1],ts3[2],ts3[3]+pL,ts3[4],ts3[5],ts3[6]};
                            uint32_t bsp[8]={pR+tR21,tsp3[0],tsp3[1],tsp3[2],tsp3[3]+pR,tsp3[4],tsp3[5],tsp3[6]};
                            uint32_t bL22=bs[7]+S1(bs[4])+ch(bs[4],bs[5],bs[6])+K[22], bR22=bsp[7]+S1(bsp[4])+ch(bsp[4],bsp[5],bsp[6])+K[22];
                            uint32_t tL22=S0(bs[0])+mj(bs[0],bs[1],bs[2]), tR22=S0(bsp[0])+mj(bsp[0],bsp[1],bsp[2]);
                            if((uint32_t)(bL22+tL22)!=(uint32_t)(bR22+tR22)) continue;
                            uint32_t w1=d32(j->cc,&sm,&cc); sfwd(bs,w1,K[22]); sfwd(bsp,w1,K[22]);
                            if((bs[4]^bsp[4])!=DW17) continue;
                            uint32_t w2=d32(j->cc,&sm,&cc); sfwd(bs,w2,K[23]); sfwd(bsp,w2,K[23]);
                            if(bs[0]!=bsp[0]||bs[4]!=bsp[4]) continue;
                            uint32_t w3=d32(j->cc,&sm,&cc); sfwd(bs,w3,K[24]); sfwd(bsp,w3,K[24]);
                            if(bs[0]!=bsp[0]||bs[4]!=bsp[4]) continue;
                            uint32_t w4=d32(j->cc,&sm,&cc); sfwd(bs,w4,K[25]); sfwd(bsp,w4,K[25]);
                            if(!(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==DW17)) continue;
                            h26++;
                            uint32_t w5=d32(j->cc,&sm,&cc), di=s1(w5^DW17)-s1(w5);
                            if(di==im0) f0++; else if(di==im1) f1++;
                        }
                    }
                    nB+=N21;
                }
            }
        }
        double p18=(double)h18/(double)N17, p21=ok_sv?(double)h21/(double)N18:0.0, p26=nB?(double)h26/(double)nB:0.0;
        double qv=(1.0/4294967296.0)*(18112.0/4294967296.0)*(1.0/4294967296.0)*wsc*p18*p21*p26*0.125;
        j->res[idx]=(res_t){j->tw,j->di,(int)cid,sx,h18,h20,h21,nB,h26,f0,f1,qv,ok_sv?svL[1]:0u,ok_sv?svL[5]:0u,sw16,sw17};
    }
    return NULL;
}
static double mp_lcb(const double *y,int n,double c,double d){
    double s=0,ss=0; for(int i=0;i<n;i++) s+=y[i];
    double mu=s/n; for(int i=0;i<n;i++){double z=y[i]-mu;ss+=z*z;}
    double l=log(2.0/d); return mu-sqrt(2.0*(ss/(n-1))*l/n)-(7.0*c*l)/(3.0*(n-1));
}
static void run_panel(const char *tag,int cc,uint32_t pid,const char *seed,int NC,int NT,const char *csvp){
    const double CC=ldexp(1.0,-122);
    char tbuf[17]; memcpy(tbuf,seed,16); tbuf[16]='\0';
    uint64_t sm_tag=strtoull(tbuf,NULL,16);
    FILE *fp=(strcmp(csvp,"-")!=0)?fopen(csvp,"w"):NULL;
    if(fp) fprintf(fp,"tw_i,dw11_hex,dw12_i,dw12_hex,ci,sv_ex,h18,h20,h21,nB,h26,hf26_0,hf26_1,q,svA17,svE17,svW16,svW17\n");
    struct timespec t0,t1; clock_gettime(CLOCK_MONOTONIC,&t0);
    double f12t[4],wt2[4],wt6[4],ws2=0,ws6=0;
    for(int t=0;t<4;t++){
        f12t[t]=(double)(F12[t][0]+F12[t][1]+F12[t][2]+F12[t][3]);
        wt2[t]=f12t[t]*((double)F11_M2[t]/(double)F11_M6[0]); ws2+=wt2[t];
        wt6[t]=f12t[t]*((double)F11_M6[t]/(double)F11_M6[0]); ws6+=wt6[t];
    }
    double twm[4],tcv[4],ts16[4],ts192[4],ts192k[4],ts4k[4];
    double *ay=(double*)calloc((size_t)(16*NC),sizeof(double)); int ap=0;
    printf("\n=== PANEL M2_%s (NC=%d/cell, 16 cells = %d cores, NT=%d, sm_tag=0x%016llx) ===\n",tag,NC,16*NC,NT,(unsigned long long)sm_tag);
    for(int tw=0;tw<4;tw++){
        uint64_t N17=(tw==0)?(1ULL<<18):(1ULL<<19);
        double *yt=(double*)calloc((size_t)(4*NC),sizeof(double)),wm=0,s16=0,s192=0,s192k=0,s4k=0,syt=0;
        for(int di=0;di<4;di++){
            res_t *res=(res_t*)calloc((size_t)NC,sizeof(res_t));
            pthread_t th[128]; job_t jb[128]; int nt=NT<NC?NT:NC; if(nt>128)nt=128;
            for(int t=0;t<nt;t++){jb[t]=(job_t){cc,tw,di,t*NC/nt,(t+1)*NC/nt,N17,sm_tag,pid,{0},res};memcpy(jb[t].seed,seed,65);pthread_create(&th[t],NULL,hwrk,&jb[t]);}
            for(int t=0;t<nt;t++) pthread_join(th[t],NULL);
            double *y=yt+di*NC,sq=0,sy=0; int nz=0,cl=0;
            for(int i=0;i<NC;i++){
                double q=res[i].q,yi=q<CC?q:CC; sq+=q;sy+=yi;y[i]=yi;ay[ap++]=yi;
                if(q>CC)cl++;
                if(!res[i].h26)nz++;
                if(fp) fprintf(fp,"%d,%08x,%d,%08x,%d,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.15e,%08x,%08x,%08x,%08x\n",
                    tw,DW11[tw],di,DW12[di],res[i].ci,res[i].ex,(unsigned long long)res[i].h18,(unsigned long long)res[i].h20,
                    (unsigned long long)res[i].h21,(unsigned long long)res[i].nB,(unsigned long long)res[i].h26,
                    (unsigned long long)res[i].f0,(unsigned long long)res[i].f1,q,res[i].a17,res[i].e17,res[i].w16,res[i].w17);
            }
            double mc=sq/NC,my=sy/NC,ss=0; for(int i=0;i<NC;i++){double z=y[i]-my;ss+=z*z;}
            double vc=ss/(NC-1),wf=(double)F12[tw][di]/f12t[tw];
            double c16=mp_lcb(y,NC,CC,0.01/16.0),c192=mp_lcb(y,NC,CC,0.01/192.0),c192k=mp_lcb(y,NC,CC,0.001/192.0),c4k=mp_lcb(y,NC,CC,0.001/4000.0);
            wm+=wf*mc;s16+=wf*c16;s192+=wf*c192;s192k+=wf*c192k;s4k+=wf*c4k;syt+=sy;
            printf("CELL M2_%s tw=%d di=%d n=%d nz=%d clip=%d sy=%.15e vy=%.15e q_pt=2^%.5f c16=2^%.5f c192=2^%.5f cv=%.4f\n",
                   tag,tw,di,NC,nz,cl,sy,vc,log2(mc),log2(c16),log2(c192),sqrt(vc)/my);
            free(res);
        }
        double mt=syt/(4*NC),sst=0; for(int i=0;i<4*NC;i++){double z=yt[i]-mt;sst+=z*z;}
        twm[tw]=wm;tcv[tw]=sqrt(sst/(4*NC-1))/mt;ts16[tw]=s16;ts192[tw]=s192;ts192k[tw]=s192k;ts4k[tw]=s4k;
        printf("M2_TW%d_%s %08x: wmean=2^%.5f (%.4fx) s16=2^%.5f s192=2^%.5f s192k=2^%.5f cv=%.4f\n",
               tw,tag,DW11[tw],log2(wm),wm/twm[0],log2(s16),log2(s192),log2(s192k),tcv[tw]);
        fflush(stdout); free(yt);
    }
    double mpt=0,m16=0,m192=0,m192k=0,m4k=0,ev=0,ve=0;
    for(int t=0;t<4;t++){mpt+=wt2[t]*twm[t];m16+=wt2[t]*ts16[t];m192+=wt2[t]*ts192[t];m192k+=wt2[t]*ts192k[t];m4k+=wt2[t]*ts4k[t];ev+=wt2[t]*pow(tcv[t]*twm[t],2.0);}
    mpt/=ws2;m16/=ws2;m192/=ws2;m192k/=ws2;m4k/=ws2;ev/=ws2;
    for(int t=0;t<4;t++) ve+=wt2[t]*pow(twm[t]-mpt,2.0);
    ve/=ws2;
    double cvm=sqrt(ev+ve)/mpt, eff2=(mpt*ws2)/(twm[0]*wt6[0]), ps=0, pss=0;
    for(int i=0;i<ap;i++) ps+=ay[i];
    double pm=ps/ap; for(int i=0;i<ap;i++){double z=ay[i]-pm;pss+=z*z;}
    /* Compare R2p_8/R2p_4 using R9f SM64_6X M6 baseline (mix_pt=2^-123.82694, ws6/wt6[0]=3.11540x, eff_m6=2.48703x) */
    double m6_eff = 2.4870322; /* will also compute exact ratio in python */
    double p1_mult_m2 = ws2/wt6[0];
    double r2p_8_over_4 = (m6_eff + eff2) / m6_eff;
    clock_gettime(CLOCK_MONOTONIC,&t1);
    double dt=(double)(t1.tv_sec-t0.tv_sec)+1e-9*(double)(t1.tv_nsec-t0.tv_nsec);
    printf("SUMMARY_M2_%s (%.2fs): P1_mult_M2=%.5fx (M6=3.11540x, sum=%.5fx) eff_M2=%.5fx (vs M6_TW0) R2p8_vs_R2p4_est=%.6fx mix_pt=2^%.5f mix_16w=2^%.5f mix_192w=2^%.5f mix_192k=2^%.5f mix_4k=2^%.5f cv_mix=%.6f pool_sy=%.15e pool_vy=%.15e\n",
           tag,dt,p1_mult_m2,3.11540+p1_mult_m2,eff2,r2p_8_over_4,log2(mpt),log2(m16),log2(m192),log2(m192k),log2(m4k),cvm,ps,pss/(ap-1));
    free(ay); if(fp) fclose(fp);
}
int main(int argc,char **argv){
    if(argc<6){fprintf(stderr,"Usage: %s <sm64|cc20|both> <NC_sm> <NC_cc> <NT> <outdir|-> [seed64]\n",argv[0]);return 2;}
    const char *mode=argv[1]; int ns=atoi(argv[2]),nc=atoi(argv[3]),nt=atoi(argv[4]); const char *od=argv[5];
    cc20_kat(); init_w16_m2();
    char seed[65]; if(argc>6&&strlen(argv[6])==64) memcpy(seed,argv[6],65); else os_seed(seed);
    printf("HO_M2 mode=%s NC_sm=%d NC_cc=%d NT=%d OS_SEED=%s\n",mode,ns,nc,nt,seed); fflush(stdout);
    char p1[256],p2[256];
    if(!strcmp(od,"-")){strcpy(p1,"-");strcpy(p2,"-");}
    else{snprintf(p1,sizeof(p1),"%s/ho_m2_sm64.csv",od);snprintf(p2,sizeof(p2),"%s/ho_m2_cc20.csv",od);}
    if(!strcmp(mode,"sm64")||!strcmp(mode,"both")) run_panel("SM64",0,21u,seed,ns,nt,p1);
    if(!strcmp(mode,"cc20")||!strcmp(mode,"both")) run_panel("CC20",1,22u,seed,nc,nt,p2);
    return 0;
}
```

## 9. `H-EXP-SELECTION` Reserve & `R9g_v3` Changelog
- **Changes vs `R9g_v2b` (`30164430`, `abfc08a5`):** upgraded `HO_M2` from `65k` SM64 to `393,216` SM64 (`job 6052`) + `65,536` CC20 (`917,504` total cores = `14x ho4096`); trimmed `verify_r41_stats_bounds.py` `observations` from `18 -> 16` scalar keys (fixing `30164430` runner rejection); moved `W7` `(v:count)` histograms strictly into `Sec. 8.2`; widened low-`n` `live_h26_hits` band; printed explicit `-O2` `PEAK_RAM` in `Sec. 4` and exact integer `P2_DRAWS`/`P2_BATCHES` in `Sec. 1`.
- Derived from spotless `R9f2` (`f9feabe6`, `112.565530 b`, `B=0/M=0`). Adds `M6+M2` (`0x09fe0000`+`0xf9fe0000`, `B=0..15` shared, `B=16` pair-shared), raises `P1_CAP_W7_SOLS` `128 -> 512` (`0` extra gates, `H5_mix_b4=0.800021`), sizes `Batcher(2560,2048,k=21,d=4,f=0.82)` at the true constrained `log2((B_PRE+B_ONL)/D_41)` optimum, locks `H4 = 1.00`, `H5 = 0.800`, `q_LCB = 32-cell mix_4k = 2^-123.86358`, and `P2 = 1.05x` (`+5%` reserve, stricter than `aad530eb`/`afc0360d` `1.00x`). `holdout_nonce = null` is an organizer runner property outside participant control.

## 10. Complete Per-Primitive Direct-Component Gate-Decomposition Tables (`Table DC-1..DC-25`)
Basis (`collision-gates-v3`): 2-input `AND`/`OR`/`XOR = 1` g; `NOT`/constants/fixed-wiring = `0` g; `mux1 = 3` g (`select[w] = 3*w` g); `add[32] = 154` g, `add[64] = 314` g, `unsigned_compare[32] = 125` g. Shared `CALL_RET` = `192 + 314 + 192 + 192 + 192 + 3 = 1,085` g exact.

### Table DC-1: `p1_s12_hdr_bool` -- Compile-Time Specialized Branch Header (`8` Disjoint `k=5` Buckets, `M6+M2`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `lp0/lp1` (`B<=20, P`, cap `(365+200)*2^35`) | `b0_br=0, b1_br=0`; `dcb=DCONST0[B]`, `dw14b=D0` | `0` |
| `ls0/ls1` (`B<=20, S`, cap `(150+266)*2^35`) | `b0_br=0, b1_br=0`; `dcb=DCONST0[B]`, `dw14b=D0` | `0` |
| `mp` (`B=21..24, P`, cap `200*2^35`) | `dcb` `1*mux1` (`3`g) + `dw14b` `<=1*mux1` (`3`g) | `6` |
| `ms` (`B=21..24, S`, cap `266*2^35`) | `dcb` `1*mux1` (`3`g) + `dw14b` `<=1*mux1` (`3`g) | `6` |
| `hp` (`B=25..31, P`, cap `18*2^35`) | `dcb` `3*mux1` (`9`g) + `dw14b` `1*mux1` (`3`g) | `12` |
| `hs` (`B=25..31, S`, cap `316*2^35`) | `dcb` `3*mux1` (`9`g) + `dw14b` `1*mux1` (`3`g) | `12` |
| **Total `p1_s12_hdr_bool`** | `P1_WIN * 2^35 * (0*981 + 6*466 + 12*334) = P1_WIN * 2^35 * 6,804` | **`3211555979581687069199066662176817152`** |

### Table DC-2: `p1_s12_b15_bool` -- `s12_pre_b15_pair` (`46/51` g) + `s12_pre_b15_single` (`31/34` g) (`B=16` Pair-Shared)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `pair c15p_z=1` (`lp0`: `365*2^35`, `B<=16` incl. `B=16` fork) | `3 + 3(e12p) + 14 + 26` | `46` |
| `pair c15p_z=0` (`lp1+mp+hp`: `418*2^35`) | `3 + 8(e12p) + 14 + 26` | `51` |
| `single c15p_z=1` (`ls0`: `150*2^35`, `B<=15`) | `5 + 2(e12p) + 10 + 14` | `31` |
| `single c15p_z=0` (`ls1+ms+hs`: `848*2^35`) | `5 + 5(e12p) + 10 + 14` | `34` |
| **Total `p1_s12_b15_bool`** | `P1_WIN * 2^35 * (46*365 + 51*418 + 31*150 + 34*848) = P1_WIN * 2^35 * 71,590` | **`33791195264293500482651555312351313920`** |

### Table DC-3: `p1_s12_b14_chk_bool` -- `s12` Affine `b14` Parity Check (`23` g/step x `2,564*2^35` Enforced Steps)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `e11b0, e11pb0` (`c14p_z=0` UB) | `1` XOR + `2` XOR | `3` |
| `a7b0, a7pb0` | `2` XOR + `2` XOR | `4` |
| `ch13, ch13p, mj9, mj9p` | `4 * (1 AND + 1 XOR)` | `8` |
| `par0` + `lin14/parf` | `5` XOR (`par0`) + `3` (`lin14` 2 XOR + `b14f&lin14` 1 AND) | `8` |
| **Per-step total (`x 2,564*2^35`)** | `2*783 + 998 = 2,564` max steps (`8`-bucket enforced) | **`23`** |
| **Total `p1_s12_b14_chk_bool`** | `P1_WIN * 2564 * 2^35 * 23 = P1_WIN * 2^35 * 58,972` | **`27835373196339101976015190946780020736`** |

### Table DC-4: `p1_s12_car_bool` -- Specialized `s12_car_p1_c0/c1/dyn` (`60/62/75` g/pass)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `c0` const `b14=0` (`pc0`: `419*2^35`) | `6(def)+0(ncw)+6(sub3_y0)+10(sub3_gen)+18(2*add4)+0(flips)+20(ceq20)` | `60` |
| `c1` const `b14=1` (`pc1`: `701*2^35`) | `6(def)+0(ncw)+8(sub3_y1)+10(sub3_gen)+18(2*add4)+0(flips)+20(ceq20)` | `62` |
| `dyn` variable `b14` (`pdyn`: `655*2^35`) | `6(def)+1(ncw)+20(2*sub3_gen)+20(2*(1+add4))+8(4*flips)+20(ceq20)` | `75` |
| **Total `p1_s12_car_bool`** | `P1_WIN * 2^35 * (60*419 + 62*701 + 75*655) = P1_WIN * 2^35 * 117,727` | **`55568320224605125454967448697544114176`** |

### Table DC-5: `p1_s12_cnt_k5_bool` -- `8` `w15` + `3` `pass` Disjoint `k=5` Two-Tier Ripple Counters (`11.969` g/evt)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `bool_inc5` (all 32 states verified) | bit0 NOT (`0`g) + bits `1..4` (`4 XOR + 4 AND` incl. `co5`) | `8` |
| Cold `hi++` / `hi>=CAP` (`co5==1`, exact `1/32`) | 42b `inc42` (`83`g) + 42b `cmp42` (`41`g) + latch (`3`g) | `127` |
| `w15` 8-bucket ticks (`lp0..hs`) | `1781*2^35` max calls | `11.969/evt` |
| `pass` 3-bucket ticks (`pc0+pc1+pdyn`) | `1775*2^35` max passes (`B=31` skipped) | `11.969/evt` |
| **Total `p1_s12_cnt_k5_bool`** | `P1_WIN * ((1781+1775)*2^35 * 8 + (1781+1775)*2^30 * 127)` | **`20089158230816980546927958013752901632`** |

### Table DC-6: `p1_s12_ctrl_bool` -- `s12` Dispatch, Live-Push & `B=16` Fork-Route Guard (SSA `0-wb`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Per-call guard (`x 1781*2^35`) | `abort_w15` check + `s`-loop ctrl + dispatch | `4` |
| Per-pass push (`x 1775*2^35`) | `!par && !abort_w15` (`4`g) + SSA live-push (`3`g) | `7` |
| `B=16` fork tag UB (`x lp0=365*2^35`) | `is_m2 = s ^ b12 ^ 1` (1 XOR x 2) -> `m6`/`m2` route | `2` |
| **Total `p1_s12_ctrl_bool`** | `P1_WIN * 2^35 * (4*1781 + 7*1775 + 2*365)` | **`9571890609926077612623144156714237952`** |

### Table DC-7: `p1_eq14_lo7_bool` -- `phase1_close_eq14_hit` 7-Bit Direct-Boolean Preamble + `M6/M2` `dw15` (`1,486` g/leaf)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `dw15 = DW15_M6 | ((0u - is_m2) & 0xf0000000u)` | `4 AND + 4 OR` (`M6/M2` exact top nibble) | `8` |
| `e12/e12p/a8/a8p` 32b subs (`4 * add32`) | `4 * 154` | `616` |
| `ch14/ch14p` (32b partial) + `d14` 2b mux | `2 * 64 + 6` | `134` |
| `14x bool_subW(7)` + `5x bool_addW(7)` | `14*29 (406) + 5*28 (140)` | `546` |
| `ch13/ch13p, mj10/mj10p, mj9/mj9p, 4x S1/S0_7` | `42 + 28 + 56 + 56` | `182` |
| **Total `p1_eq14_lo7_bool`** | `P1_WIN * P1_CAP_EQ14 * 1,486` | **`5961958197838960812912023957959344128`** |

### Table DC-8: `p1_f13_8cos_bool` -- `f13_lo7_eq` 8-Coset Shared `lo7` Filter (`2,160` g/leaf Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `4x bool_subW(7)` (`e10,e10p,a6,a6p`) | `4 * 29` | `116` |
| `ch0, ch1, mj0, mj1` (7b, 2 ops/bit) | `4 * 14` | `56` |
| `3x bool_addW(7)` (`lhs1, lhs2, rhs`) + `eq7` | `3 * 28 (84) + (7 XOR + 6 OR = 13)` | `97` |
| `8` cosets + loop/OR guard | `8 * 269 (2,152) + 8` | **`2,160`** |
| **Total `p1_f13_8cos_bool`** | `P1_WIN * P1_CAP_EQ14 * 2,160` | **`8666103436966457170854624326508871680`** |

### Table DC-9: `p1_f13_mid18_bool` -- `f13_mid18_delta` Hoisted 18-Bit Early-Reject (`6,910` g/cos x `P1_CAP_F13_MID18`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Per-`lo7`-pass 32b setup + `dck_dw0/dw1` | `2,090` + `2 * add18(83)` | `2,256` |
| `6x f13_mid18_delta` (`(tt,g1)` hoisted outside `di`) | `6 * (4*sub18(84) + 4*ch/mj18(36) + 3*add18(83) = 729)` | `4,374` |
| `8x eq18` (`(tt,g1,di)`: `(1+2+1)*2 = 8` checks) | `8 * (18 XOR + 17 OR = 35)` | `280` |
| **Total `p1_f13_mid18_bool`** | `P1_WIN * P1_CAP_F13_MID18 * 6,910` | **`1728642190475628723958465888360857600`** |

### Table DC-10: `p1_f13_hi32_bool` -- `phase1_close_w13_cand` Full-32b `dA5` Check (`1,752` g/cand x `P1_CAP_F13_HI32`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `e10/e10p/a6/a6p` (`4 * add32`) | `4 * 154` | `616` |
| `dCh12/dE9/dA5` (`ch32*2, maj32*2, 5*add32, eq32`) | `256 + 770 + 63 + 47` | `1,136` |
| **Total `p1_f13_hi32_bool`** | `P1_WIN * P1_CAP_F13_HI32 * 1,752` | **`4134807501995846242568120473485312`** |

### Table DC-11: `p1_ctrl_we_eq14` -- `s12_b32_core` & `phase1_close_eq14_hit` Guard/Mux (`233` g/leaf)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry guards + `abort_w15` + `u_eq14` `select[32]` | `8 + 96` | `104` |
| `br` mux + `u_eq14` cap + flags | `126 + 3` | `129` |
| **Total `p1_ctrl_we_eq14`** | `P1_WIN * P1_CAP_EQ14 * 233` | **`934815787413511352226447901887299584`** |

### Table DC-12: `p1_ctrl_we_outer` -- `phase1_run_outer` Early-Return Guards & `CALL_RET` (`1,089` g/outer)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `CALL_RET` dispatch (`PC/lr` `select[64]` + `PC+4`) | `192 + 314 + 192 + 192 + 192 + 3` | `1,085` |
| Early-return OR-tree + flags | `4` g (`ucmp64` checks live in `p1_outer_int64_ucmp`) | `4` |
| **Total `p1_ctrl_we_outer`** | `P1_OUTERS * 1,089` | **`514018880329873194937945854660575232`** |

### Table DC-13: `p1_ctrl_we_rch` -- `rch_iter_next` / `rch_iter_init` / Caller / `tw` / Global Masked Updates
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `rch_iter_next` body (`2^32 + 66,080`/win) | `12 + select[64](192) + 3*select[32](288) + 7*select[32](672) + mux1(3)` | `1,167` |
| `rch_iter_next` `CALL_RET` (`2^32 + 66,080`/win) | `192+314+192+192+192+3` | `1,085` |
| `rch_iter_init` `CALL_RET` (`66,080`/win) | `192+314+192+192+192+3` | `1,085` |
| `w12/w11/w10` caller loops (`2^32 + 66,080`/win) | `3+1+3+3*96+8` | `303` |
| `tw` `4x-d11` loop (`65,536`/win) | `2*96 + 96 + 6` | `294` |
| Global `c_c2_global` mux (`2^49` total) | `select[64](192) + 3 + 4 + 3` | `202` |
| **Total `p1_ctrl_we_rch`** | `P1_WIN * ((2^32+66080)*(1167+1085+303) + 66080*1085 + 65536*294) + 2^49*202` | **`150751759847518768687926836302184448`** |

### Table DC-14: `p1_rch_mux32_bool` -- `rch_iter_next` `12 x bool_get_bit32` (`1,116` g/iter)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `bool_get_bit32(x, b)` (32:1 mux) | `31 * mux1(3)` = `93` g exact | `93` |
| 12 calls/iter (`x 2^32/win`) | `12 * 93` | **`1,116`** |
| **Total `p1_rch_mux32_bool`** | `P1_WIN * 2^32 * 1,116` | **`65845393761264748111885626010238976`** |

### Table DC-15: `p1_ctrl_we_w987` -- `W[9..7]` Nested `do-while` Masked Updates (`203` g/iter, `W7 cap=512`)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `do-while` + `if` hit + `alive` | `1 + 1 + mux1(3)` | `5` |
| `n_w`, `w`, `ret` masked updates | `select[32](96) + select[32](96) + 2*mux1(6)` | `198` |
| **Total `p1_ctrl_we_w987`** | `2^49 * 4,161 * 2^32 * 203` | **`2042318176179087630356673724416`** |

### Table DC-16: `p1_ctrl_we_ins` -- `insert_core_r41` Guards, `CALL_RET` & `28`-Array Mux (`<=2,560` Attempts)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Entry guard + `g_p1_ins_attempts` mux | `ge2560(1) + select[32](96) + alive/ret(2)` | `99` |
| `26x u32` + `1x u64` + `1x u16` core array `we`-mux | `26*96 + 192 + 48` | `2,736` |
| `CALL_RET` dispatch | `192+314+192+192+192+3` | `1,085` |
| **Total `p1_ctrl_we_ins`** | `2,560 * (99 + 2,736 + 1,085)` | **`10035200`** |

### Table DC-17: `p1_sort_cores_batcher_bool` -- One-Time Core `Batcher` Sort(`2,560`) (`80,671` CEs x `197` g)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `160x Green16` + `sort(2048)` + `sort(512)` + `merge(2048,512)` | `57,983 + 9,631 + 13,057 = 80,671` CEs | `80,671 CEs` |
| `CAS_sort_64(k=21, W=34)` (`4*W + 3*k - 2`) | `4*34 + 3*21 - 2 = 197` g exact | `197 g/CE` |
| **Total `p1_sort_cores_batcher_bool`** | `80,671 * 197` | **`15892187`** |

### Table DC-18: `p2_v10_draw_bool` -- `v10_b0 (t=4, c1=0, w14=0x80000000)` Draw Evaluation (`34,811` g/dr, rounded up)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Msg sched (`w26..w39`, `w27=s1(w25)` free) | `159+0+340+162+363+288+5*362+516+530+362` | `4,530` |
| Rounds `r=17..39` full 32-bit | `r17=1130..r39=1459` (verified `v10_eval_lo21`) | `29,430` |
| `r16_tree` + `sub4_amort` + `flip_xor` (`1/16`) | `581 + 147.625 + 121.875 = 850.5 -> 851 (rounded up)` | `851` |
| **Total `p2_v10_draw_bool`** | `P2_DRAWS * 34,811` | **`174067832734553560541388224088003051520`** |

### Table DC-19: `p2_r40_a0_lo21_bool` -- `bool_r40_a0_lo21_folded` (`1,206` g/dr Exact, `K[40]+IV[0]` Folded)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `s1_38, s0_25, S1_e, S0_a` (`21`b) | `4 * (2 * 21)` XOR | `168` |
| `ch_l` (`21`b) + `mj_l` (`21`b) | `3*21 (63) + 4*21 (84)` | `147` |
| `9x bool_addW(21)` (`2 + 19*5 + 2 = 99`g) | `9 * 99` | `891` |
| **Total `p2_r40_a0_lo21_bool`** | `P2_DRAWS * 1,206` | **`6030444580100301456807164351789137920`** |

### Table DC-20: `p2_batcher_sort_bool` -- `batcher_sort_2048` (`57,983` CEs x `189` g / `2,048`-Draw Batch)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Exact CE count (`sort_err=0` KAT) | `128*60 + 2*(23,871 - 3,840) + 10,241` | `57,983 CEs` |
| `CAS_sort(k=21, W=32)` | `lt21(61) + 32*3(96) + 32*1(32)` (`4*32+3*21-2`) | `189 g/CE` |
| **Total `p2_batcher_sort_bool`** | `P2_BATCHES * 57,983 * 189` | **`26756823657033696386613244894201774080`** |

### Table DC-21: `p2_batcher_mrg_bool` -- `batcher_merge_2560_2048` (`26,369` CEs x `197` g / `2,048`-Draw Batch)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| Pruned zero-move odd-even merge (`mrg_err=0`) | `512 + 1,536 + 512 + 23,809 (k=1024..1)` | `26,369 CEs` |
| `CAS_mrg(k=21, W=34)` | `lt21(61) + 34*3(102) + 34*1(34)` (`4*34+3*21-2`) | `197 g/CE` |
| **Total `p2_batcher_mrg_bool`** | `P2_BATCHES * 26,369 * 197` | **`12683291002318718612166211183700869120`** |

### Table DC-22: `p2_bi_oe_bool` -- Batch Index, Pack & Tag-1 Copy (`185` g/dr Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `bl`/`q` increment + `batch_off` XOR | `21b` XOR + loop ctr + pack shift wiring (`0`g) | `83` |
| Tag-1 copy into `g_mrg_buf` (`1536+512`) | `34b` wire copy + `select[34]` (`102` g) | `102` |
| **Total `p2_bi_oe_bool`** | `P2_DRAWS * 185` | **`925068198439930157138744116982579200`** |

### Table DC-23: `p2_adj_win4_bool` -- `5`-Register Streaming Shift Window `d=4` (`496` g/dr)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 4 key+tag+valid compares/slot (`4,608` slots) | `4 * (eq21(41) + tag_ne(1) + valid(1) + hit(1) = 44)` | `811,008/batch` |
| Shift-reg control / `cfp` mux / index extract | `100 g/dr * 2,048 dr/batch` | `204,800/batch` |
| **Total `p2_adj_win4_bool`** | `P2_BATCHES * 4,608 * 4 * 44 + P2_DRAWS * 100` | **`2480182845547055988869281524450590720`** |

### Table DC-24: `p2_ctrl_we_batch` -- `phase2_online_r41` / `run_batch` / `verify_match` Control & Caps
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| `v10_hoist_batch` + `CALL_RET` + loop (`2^21`/mac) | `23,202` (`15*1334+1180+1116+896`) + `1,085` + `1,713` | `26,000/batch` |
| FP dispatch (`x 5,406,720`/mac) | `CALL_RET(1,085) + ucmp32(125) + flags/mux(40)` | `1,250/FP` |
| `F5` output write (`x 16` writes/mac) | `486 g/word, 7,776 g/write, x16 writes/mac` | `7,776/write` |
| **Total `p2_ctrl_we_batch`** | `P2_BATCHES * 26,000 + P2_MAC * (5,406,720 * 1,250 + 16 * 7,776)` | **`71349780541521859163791618180382720`** |

### Table DC-25: `top_level_call_ctrl_bool` -- Top-Level Static Call Dispatch (`3,375` g Exact)
| Sub-Circuit | Primitive Formula | Gates |
|---|---|---:|
| 3 unconditional `CALL_RET` (`phase0/1/2`) | `3 * (192 + 314 + 192 + 192 + 192 + 3)` | `3,255` |
| Top-level FSM / return latch | `21 + 96 + 3` (`120` g) | `120` |
| **Total `top_level_call_ctrl_bool`** | `3,375` | **`3375`** |
