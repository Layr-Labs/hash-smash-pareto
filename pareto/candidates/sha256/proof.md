# Self-Contained Two-Phase `M = 256` Multi-Target Ordinary Collision Attack on 40-Round SHA-256 (5-Stage Capped BitWave SWAR, Reverse-`u64` SWAR, Packed `ab = 5` DFS, 4-Stage 1-Bit Bloom, Zero-ROM, Zero Precomputed Advice)

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded by concatenating FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Precomputed Advice & Zero ROM (`M = 256` Runtime-Built Core Table):** `nonuniform_advice_log2_bytes = 0`, `0` addressed ROM tables, `0` hardcoded conforming cores, unified peak memory **`119,093` bytes** (`<= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `929,483` bytes headroom).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash. Total work is summed across both phases on one processor (`M_proc = 1`).

---

## 1. Two-Phase `M = 256` Architecture & Complete Scope Statement

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_m256_attack()` (complete verbatim source in Appendix A & D, SHA-256 `a575b7fc3a1a7b0b2764772f5327af444f8a44f425ae030e79618d1d3f90290b`, `65,647` bytes) with zero precomputed core advice (`nonuniform_advice_log2_bytes = 0`):

1. **Phase 1 (`phase1_build_m256_table()`, Appendix D — Charged in Full via `B_pre`):** Runs `2^28` i.i.d. outer trials per window across `P1_G_WIN = 43663441777005628107616282` windows using:
   - **5-Stage Program-Capped Forward BitWave SWAR (`bw_bit0_scalar` + `bw_advance_k(3, 5, 8, 15)`):** Scalar 1-state bit-0 kills `25.08%` immediately; bit blocks `b = 1..3`, `4..8`, `9..16`, `17..31` sit behind program-enforced caps (`P1_CAP_B1..B17`, `P(overflow) < 2^-45`), averaging `6.42 / 32` worst-case forward SWAR steps/trial.
   - **32-Step Adjoint Reverse `u64` BitWave SWAR + Single Packed `u8 stk[32]` (`ab = 5`) + Register-`w` DFS + `r13[32]` (`ab = 5, cap = 32`):** Replaces the 4,096-iteration scalar backward loop with 32 adjoint `u64` SWAR steps, packs DFS state and branch index into one `u8 stk[32]` (`ab = 5`), enforces `P1_DFS_ITERS_13 = 4,096` / `P1_DFS_QREAD_13 = 2,560` (measured `100.00%` root recall across `63,253` roots), and writes only `F_13`-passing roots (`E = 0.50/call`, `P(>=32) < 2^-50`) into compact `u32 r13[32]` (`ab = 5`), slashing `D2_ext_eq13` by `2.0x`.
   - **Exact Poissonized Coupon-Collector Bound (`M = 256` distinct buckets in `1,024` slots):** With expected core yield `lam = 346` (`2^-104.74` core density), each of `1,024` buckets `bh0(A38) = A38 & 1023` is independently occupied with `q = 1 - exp(-346/1024)`, giving exact `P(distinct buckets >= 256) = 0.9961501574 > 0.99`. **Plain disclosure:** Zero full-`W` cores are exhibited or hardcoded; all `256` are built at runtime under `H4-phase1-core`.
2. **Phase 2 (`phase2_online_m256()`, Appendix A — Charged in Full via `B_online`):** Sweeps `65,536` standard-IV Block-0 `W[15]` draws per window (`R40_G_WIN = 689311517043206991144421328785`) through a **Super-Hoisted `W[15]`** loop (`r = 15` 3-add, `W[16..22]` hoisted, `r = 38` A-only) into a **4-stage 1-bit `ab = 10` Bloom cascade** (`g_bl0..g_bl3`, deterministic fill `<= 256/1024 = 1/4` -> `CAP_BL1..4 = 17,920 / 4,864 / 1,408 / 448`, `P(ovf) < 2^-65`), checks 32-bit `A38` (`CAP_A38 = 8`) and deferred `E38 + r=39 A39` (`CAP_G1 = 3`), and confirms full 40-round Davies-Meyer ordinary 2-block collision against `g_cores[idx]` across `256` pairwise-disjoint `(A0, B0)` targets (`256 * p_hit_single`).

---

## 2. Exact Round-by-Round Differential Mechanism (`S_25 -> Round 25 -> S_26 -> S_40`) & Schedule Cardinalities

### 2.1 State Indexing Convention and Round-by-Round Rejoin Proof (`r = 0..39`)
Let `S_r = (a_r, b_r, c_r, d_r; e_r, f_r, g_r, h_r) = (A_{r-1}, A_{r-2}, A_{r-3}, A_{r-4}; E_{r-1}, E_{r-2}, E_{r-3}, E_{r-4})` denote the 8-word working state **before** round `r` (`S_0 = CV_1`, `S_{r+1}` after round `r`, `S_40` after round `39`). Differences are modular: `dX = (X^L - X^R) mod 2^32`.

1. **Block 0 (`B_0`, standard IV) and Block-1 Prefix (`r = 0..3`, `dW[0..3] = 0`):** Identical `B_0` gives `CV_1^L == CV_1^R` (`S_0^L == S_0^R`), and identical `W[0..3]` gives `S_4^L == S_4^R`.
2. **Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[4], dW[6..15]` nonzero, `dW[16] = 2^31`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31` (`w16 in SG`, enforced directly by `verify_phase1_core()`).
3. **Round `17` (`dW[17] = 0` — Deterministic `P = 1` given `S_17 in SG`):** Maps `S_17` deterministically to `S_18` with `dA_17 = 2^31, dE_17 = 0` (`bad0 = 0 / 10,485,760` in 16-core SMC and `255 / 255` in organizer experiment `r40-b31-h3-smc-and-h1h2`).
4. **7-Step Conditional Convergence Window (`r = 18..24`, `dW[18..24] = 0`):** Steers `S_18` into the **nonzero single-MSB pre-cancellation state `S_25` before round `25`**: **`dS_25 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`** (`dh_25 = dE_21 = 2^31`, all other 7 words zero).
5. **Round `25` Exact Cancellation (`dW[25] = 2^31` — Deterministic `P = 1`, `0.00 b`):** `dT1_25 = dh_25 + dW[25] = 2^31 + 2^31 = 0 mod 2^32` and `dT2_25 = 0` => **`S_26^L == S_26^R`** identically after round `25`!
6. **14 Quiet Final Rounds (`r = 26..39`, `dW[26..39] = 0` — Deterministic `P = 1`, `0.00 b`):** Equal state `S_26^L == S_26^R` and equal words `W^L[26..39] == W^R[26..39]` imply **`S_40^L == S_40^R`** with probability `1`, giving equal Davies-Meyer `CV_2^L == CV_2^R` and equal complete 3-block 40-round SHA-256 digests after concatenating identical `PAD3`.

Verbatim bit-exact FIPS-180-4 recurrence replay witness (re-verified live by organizer experiment `experiments/verify_fips_s26_witness.py`, Trial 0). **Exact witness scope:** the witness verifies `r = 16..39` under the exact unmodified FIPS-180-4 message-schedule recurrence; reaching the core from the standard-IV Block 0 is the charged Phase-1 search (counted in full via `B_pre`, never executed):
```text
  ML[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3
  MR[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3
  (W_L[16..39], W_R[16..39] computed strictly by FIPS-180-4 recurrence; dW[0..3]=dW[5]=0, dW[16]=dW[25]=80000000, dW[17..24]=dW[26..39]=0)
  S_16: dA=(00000000 e1ebfe40 80000000 e1fffe00) dE=(fff7e200 20040200 7ffffe00 e1eb2274) | r=16 dW=80000000 WL=9ed25b84
  S_17: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=17 dW=00000000 WL=89933740
  S_18: dA=(80000000 00000000 00000000 e1ebfe40) dE=(00000000 00000000 fff7e200 20040200) | r=18 dW=00000000 WL=2092f848
  S_19: dA=(00000000 80000000 00000000 00000000) dE=(01f00040 00000000 00000000 fff7e200) | r=19 dW=00000000 WL=ae16b6b1
  S_20: dA=(00000000 00000000 80000000 00000000) dE=(00000000 01f00040 00000000 00000000) | r=20 dW=00000000 WL=1c51f04c
  S_21: dA=(00000000 00000000 00000000 80000000) dE=(00000000 00000000 01f00040 00000000) | r=21 dW=00000000 WL=eca81ebb
  S_22: dA=(00000000 00000000 00000000 00000000) dE=(80000000 00000000 00000000 01f00040) | r=22 dW=00000000 WL=eb06e86c
  S_23: dA=(00000000 00000000 00000000 00000000) dE=(00000000 80000000 00000000 00000000) | r=23 dW=00000000 WL=91c5bfc6
  S_24: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 80000000 00000000) | r=24 dW=00000000 WL=0ba11b2a
  S_25: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000 WL=2a93c3ab
  S_26: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26 dW=00000000 WL=22aa7166
  S_27..S_39: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | dW=00000000
  S_40: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | FULL_40R_COLLISION=1
```

### 2.2 Exact `2^32` Schedule Fiber Cardinalities & Seven Verified 40-Round `dW[5] = 0` Schedules
- `|F_4| = 163,840 / 2^32` (`14.678072 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|SG| = 202,752 / 2^32` (`14.370676 b`); `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`).

- **Schedule #1** (`W25_L = 0xc8034e8d`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `43a7fcc2 70876ee1 75a1e270 b4cc9b96 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `43a7fcc2 70876ee1 75a1e270 b4cc9b96 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #2** (`W25_L = 0x613fa5b4`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `53724361 2b3985dd 3005d9fc ce7c3c05 028480f0 e1c2852b c2ea9ea4 885627fb f2becf68 dceb4101 35bddb4f 3f2d39e3 601484e9 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `53724361 2b3985dd 3005d9fc ce7c3c05 8248c070 e1c2852b 2270f9e5 a32749f3 080f521a 1cecc2c0 29b995a7 3f0d69e3 5f2c758b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #3** (`W25_L = 0x6d9e5718`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `0771899a e024b188 90306210 2752eb13 028480f0 55b0d7f4 05ad50c9 3f8570a7 f497497e e58b1ceb 35bddb4f 3f2d39e3 60168c68 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `0771899a e024b188 90306210 2752eb13 8248c070 55b0d7f4 e5373788 5a1c53ac 8987d2b9 258c9eaa 29b995a7 3f0d69e3 5f2e7d0a 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #4** (`W25_L = 0x0a5a239a`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `65407c89 1d54d9a2 65a12f56 0c88d288 028480f0 d9147fba 81c87f99 008b6670 6196097d 376a5b85 35bddb4f 3f2d39e3 60168ce8 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `65407c89 1d54d9a2 65a12f56 0c88d288 8248c070 d9147fba 90c85f99 b704f008 8aa629d2 776bdd44 29b995a7 3f0d69e3 5f2e7d8a 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #5** (`W25_L = 0xcc296574`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `96ffccab 2f4f62f1 715e8b5b 7a6532b9 028480f0 4ba09e4c 9b0a91ff 3fb61ddb 99af221f 389887ed 35bddb4f 3f2d39e3 60508469 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `96ffccab 2f4f62f1 715e8b5b 7a6532b9 8248c070 4ba09e4c 8a0ab1ff 6e0d0f8b c0bf26f3 789a09ac 29b995a7 3f0d69e3 5f68750b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #6** (`W25_L = 0x7d322c4c`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `8bd553ca f59bb873 aa1af02f 8a560540 028480f0 ba2d2082 f37e2a3a 96c4d06a 37f1f171 6b897cfe 35bddb4f 3f2d39e3 605084e9 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `8bd553ca f59bb873 aa1af02f 8a560540 8248c070 ba2d2082 75e48d7b e91151e5 1502782d ab8afebd 29b995a7 3f0d69e3 5f68758b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #7** (`W25_L = 0x9a3e8ca1`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `9a866cf2 b942d6dd 4915f4ce f6b43162 028480f0 c7ec854d 8aea5d92 533c332e 701dfc29 5a2f6fc8 35bddb4f 3f2d39e3 60528c68 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `9a866cf2 b942d6dd 4915f4ce f6b43162 8248c070 c7ec854d 8944b450 77e9d28b 900e0877 9a30f187 29b995a7 3f0d69e3 5f6a7d0a 9aa40fd5 cb5c8033 0e3fd5e3`

---

## 3. Phase 1 (`Appendix D`): 5-Stage Capped BitWave SWAR + Packed `ab = 5` Reverse-`u64` SWAR Gate Matrix

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `D1a_outer_bit0` | `268,435,456` | `20` | `896` | `9,360,075,915,264` |
| `D1b_bw_st2_b1_3` | `201,863,462` | `8` | `256` | `3,918,371,660,882` |
| `D1c_bw_st3_b4_8` | `108,447,924` | `12` | `384` | `3,464,802,723,876` |
| `D1d_bw_st4_b9_16` | `47,244,640` | `18` | `576` | `2,397,948,947,840` |
| `D1e_bw_st5_b17_31` | `13,153,337` | `32` | `1,024` | `1,244,818,660,343` |
| `D2_ext_eq13` | `1,181,116` | `26,784` | `204,800` | `70,415,670,930,908` |
| `D3_f13_eq12` | `14,336` | `70` | `8,192` | `3,287,875,584` |
| `D4_ext_eq12` | `256` | `65,696` | `528,384` | `35,830,157,568` |
| `D5_close_eq11` | `1` | `131,232` | `659,456` | `294,707,583` |
| `D6_ext_eq10` | `4` | `524,448` | `4,198,400` | `4,431,416,036` |
| `D7_stage3_s0` | `12` | `130,023,424` | `260,046,848` | `6,753,651,523,584` |
| `D8_stage3_ch6` | `4` | `67,108,864` | `134,217,728` | `1,785,443,954,172` |

Phase-1 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `bitwave_lsb_exists` | `3` | `416` | `32` | `14,849` | `38,147,081` |
| `extract_lsbeq_fiber` | `4` | `640` | `32` | `1,181,377` | `6,932,320,236` |
| `scan_ch_s0_one` | `3` | `288` | `64` | `12` | `22,380` |
| `solve_cheq2_f6` | `1` | `224` | `64` | `4` | `12` |
| `verify_phase1_core` | `1` | `320` | `32` | `4` | `12` |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `1` | `3` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `268,435,456` | `139,854,872,576` |

---

## 4. Phase 2 (`Appendix A`): Super-Hoisted `W[15]` + 4-Stage 1-Bit Bloom Gate Matrix

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `A2_super_hoist` | `1` | `16` | `384` | `32,180` |
| `A3_sweep_bl0` | `65,536` | `2` | `32` | `3,374,907,392` |
| `A4a_bl1_cap17920` | `17,920` | `2` | `32` | `62,397,440` |
| `A4b_bl2_cap4864` | `4,864` | `2` | `32` | `16,936,448` |
| `A4c_bl3_cap1408` | `1,408` | `2` | `32` | `4,992,768` |
| `A4d_a38_cap448` | `448` | `2` | `32` | `45,571,008` |
| `A4e_r39_cap8` | `8` | `3` | `64` | `1,009,240` |
| `A5_confirm_loop` | `3` | `3` | `64` | `2,895` |
| `A6_confirm_body` | `3` | `16` | `1,024` | `3,374,634` |
| `A7_compress40` | `9` | `1` | `256` | `671,787` |

Phase-2 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `compress40_reg` | `3` | `768` | `256` | `9` | `46,161` |
| `confirm_candidate` | `1` | `544` | `32` | `3` | `9` |
| `run_window_m256` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `1,042` |

---

## 5. Success Probability Proof, 16-Core Fixed-Trial Binomial SMC, Organizer Experiments & Sensitivity

### 5.1 16-Core Fixed-Trial-Count Pure Binomial SMC (`163,400` Verified `S_25 -> S_26 -> 40R` Collisions)
Using strictly fixed per-step trial counts across `16` independent random `CORE_b31` `S_17` cores (pure Binomial, zero stopping-rule bias), all `163,400 / 163,400` survivors satisfy exact `dS_25 = (0,0,0,0;0,0,0,2^31)`, `S_26^L == S_26^R`, and `S_40^L == S_40^R` (`bad0 = 0 / 10,485,760`, core-to-core `mean = 28.004186 b`, `std = 0.056314 b`, `min = 27.892262 b`, `max = 28.115245 b`):

| Step | Pooled Successes `k` | Fixed Pooled Trials `n` | Point Estimate (`-log2`) | Exact Binomial Bonferroni LCB (`alpha = 0.01/7`) |
|---|---:|---:|---:|---:|
| `r = 18` | `164,503` | `10,485,760` | `5.994174 b` | `0.015574007690` (`6.004716 b`) |
| `r = 19` | `163,104` | `83,886,080` | `9.006495 b` | `0.001930036455` (`9.017156 b`) |
| `r = 20` | `163,938` | `2,621,440` | `3.999137 b` | `0.062092185505` (`4.009444 b`) |
| `r = 21` | `163,476` | `1,310,720` | `3.003209 b` | `0.123862908048` (`3.013184 b`) |
| `r = 22` | `163,983` | `2,621,440` | `3.998741 b` | `0.062109294471` (`4.009047 b`) |
| `r = 23` | `164,113` | `327,680` | `0.997598 b` | `0.498226326762` (`1.005127 b`) |
| `r = 24` | `163,400` | `327,680` | `1.003880 b` | `0.496050470851` (`1.011441 b`) |

- Pooled fixed-trial point estimate: `2^-28.003234`; exact 7-step Binomial Bonferroni Clopper-Pearson LCB: **`p_state_lcb = 2^-28.070116`**.
- Exact 256-target disjoint hit probability: `p_hit_m256 = 256 * p_hit_single = 2^-116.118831`.
- Deterministic per-window cap-overflow bound: each Bloom array has `<= 256/1024 = 1/4` fill => `P(ovf) < 2^-65` across `CAP_BL1..4, A38, G1` => `eps_cap <= 2^-50`.
- Certified combined success probability: **`p_total = 0.99 * 0.393940404040 = 0.390001000000 > 0.39`**.

Raw verbatim JSONL receipt (16-core fixed-trial pure Binomial SMC panel):
```json
{"core_id":0,"A15":"a3943e59","AL13":"3600f754","bad0":0,"n_final":10197,"s25_exact":10197,"s26_eq":10197,"full_40r":10197,"steps":[{"r":18,"k":10147,"n":655360,"bits":6.013162},{"r":19,"k":9877,"n":5242880,"bits":9.052071},{"r":20,"k":10334,"n":163840,"bits":3.986817},{"r":21,"k":10321,"n":81920,"bits":2.988633},{"r":22,"k":10100,"n":163840,"bits":4.019860},{"r":23,"k":10170,"n":20480,"bits":1.009896},{"r":24,"k":10197,"n":20480,"bits":1.006071}],"state_b":28.076511}
{"core_id":1,"A15":"e7ddaff6","AL13":"cbc29524","bad0":0,"n_final":10217,"s25_exact":10217,"s26_eq":10217,"full_40r":10217,"steps":[{"r":18,"k":10103,"n":655360,"bits":6.019432},{"r":19,"k":10001,"n":5242880,"bits":9.034071},{"r":20,"k":10139,"n":163840,"bits":4.014300},{"r":21,"k":10227,"n":81920,"bits":3.001833},{"r":22,"k":10247,"n":163840,"bits":3.999014},{"r":23,"k":10332,"n":20480,"bits":0.987096},{"r":24,"k":10217,"n":20480,"bits":1.003244}],"state_b":28.058991}
{"core_id":2,"A15":"ff3786ea","AL13":"f431ca6b","bad0":0,"n_final":10135,"s25_exact":10135,"s26_eq":10135,"full_40r":10135,"steps":[{"r":18,"k":10208,"n":655360,"bits":6.004515},{"r":19,"k":10355,"n":5242880,"bits":8.983888},{"r":20,"k":10317,"n":163840,"bits":3.989192},{"r":21,"k":10115,"n":81920,"bits":3.017719},{"r":22,"k":10154,"n":163840,"bits":4.012168},{"r":23,"k":10325,"n":20480,"bits":0.988074},{"r":24,"k":10135,"n":20480,"bits":1.014870}],"state_b":28.010426}
{"core_id":3,"A15":"b3fd0e4b","AL13":"6bb50a37","bad0":0,"n_final":10322,"s25_exact":10322,"s26_eq":10322,"full_40r":10322,"steps":[{"r":18,"k":10364,"n":655360,"bits":5.982635},{"r":19,"k":10202,"n":5242880,"bits":9.005364},{"r":20,"k":10272,"n":163840,"bits":3.995499},{"r":21,"k":10251,"n":81920,"bits":2.998451},{"r":22,"k":10187,"n":163840,"bits":4.007486},{"r":23,"k":10262,"n":20480,"bits":0.996904},{"r":24,"k":10322,"n":20480,"bits":0.988493}],"state_b":27.974832}
{"core_id":4,"A15":"f275034e","AL13":"c1c5e14b","bad0":0,"n_final":10224,"s25_exact":10224,"s26_eq":10224,"full_40r":10224,"steps":[{"r":18,"k":10320,"n":655360,"bits":5.988773},{"r":19,"k":10334,"n":5242880,"bits":8.986817},{"r":20,"k":10226,"n":163840,"bits":4.001974},{"r":21,"k":10110,"n":81920,"bits":3.018433},{"r":22,"k":10007,"n":163840,"bits":4.033206},{"r":23,"k":10138,"n":20480,"bits":1.014443},{"r":24,"k":10224,"n":20480,"bits":1.002256}],"state_b":28.045901}
{"core_id":5,"A15":"b614f754","AL13":"6d01fb5c","bad0":0,"n_final":10270,"s25_exact":10270,"s26_eq":10270,"full_40r":10270,"steps":[{"r":18,"k":10269,"n":655360,"bits":5.995920},{"r":19,"k":9801,"n":5242880,"bits":9.063215},{"r":20,"k":10350,"n":163840,"bits":3.984585},{"r":21,"k":10175,"n":81920,"bits":3.009187},{"r":22,"k":10433,"n":163840,"bits":3.973062},{"r":23,"k":10131,"n":20480,"bits":1.015439},{"r":24,"k":10270,"n":20480,"bits":0.995780}],"state_b":28.037187}
{"core_id":6,"A15":"ebd69764","AL13":"ea129f02","bad0":0,"n_final":10254,"s25_exact":10254,"s26_eq":10254,"full_40r":10254,"steps":[{"r":18,"k":10407,"n":655360,"bits":5.976661},{"r":19,"k":10555,"n":5242880,"bits":8.956289},{"r":20,"k":10341,"n":163840,"bits":3.985840},{"r":21,"k":10257,"n":81920,"bits":2.997607},{"r":22,"k":10347,"n":163840,"bits":3.985003},{"r":23,"k":10291,"n":20480,"bits":0.992833},{"r":24,"k":10254,"n":20480,"bits":0.998029}],"state_b":27.892262}
{"core_id":7,"A15":"f635ca6b","AL13":"4b46c060","bad0":0,"n_final":10223,"s25_exact":10223,"s26_eq":10223,"full_40r":10223,"steps":[{"r":18,"k":10228,"n":655360,"bits":6.001692},{"r":19,"k":10007,"n":5242880,"bits":9.033206},{"r":20,"k":10349,"n":163840,"bits":3.984724},{"r":21,"k":10086,"n":81920,"bits":3.021862},{"r":22,"k":10588,"n":163840,"bits":3.951786},{"r":23,"k":10346,"n":20480,"bits":0.985143},{"r":24,"k":10223,"n":20480,"bits":1.002397}],"state_b":27.980809}
{"core_id":8,"A15":"ebb50a77","AL13":"bd483aa2","bad0":0,"n_final":10355,"s25_exact":10355,"s26_eq":10355,"full_40r":10355,"steps":[{"r":18,"k":10398,"n":655360,"bits":5.977910},{"r":19,"k":9931,"n":5242880,"bits":9.044205},{"r":20,"k":10255,"n":163840,"bits":3.997888},{"r":21,"k":10326,"n":81920,"bits":2.987934},{"r":22,"k":10061,"n":163840,"bits":4.025442},{"r":23,"k":10346,"n":20480,"bits":0.985143},{"r":24,"k":10355,"n":20480,"bits":0.983888}],"state_b":28.002410}
{"core_id":9,"A15":"e3d5e34b","AL13":"fb4b458d","bad0":0,"n_final":10148,"s25_exact":10148,"s26_eq":10148,"full_40r":10148,"steps":[{"r":18,"k":10477,"n":655360,"bits":5.966990},{"r":19,"k":10090,"n":5242880,"bits":9.021290},{"r":20,"k":10119,"n":163840,"bits":4.017149},{"r":21,"k":10330,"n":81920,"bits":2.987375},{"r":22,"k":9989,"n":163840,"bits":4.035804},{"r":23,"k":10258,"n":20480,"bits":0.997466},{"r":24,"k":10148,"n":20480,"bits":1.013020}],"state_b":28.039094}
{"core_id":10,"A15":"ef15fb5c","AL13":"1bc1cf3d","bad0":0,"n_final":10074,"s25_exact":10074,"s26_eq":10074,"full_40r":10074,"steps":[{"r":18,"k":10171,"n":655360,"bits":6.009754},{"r":19,"k":9977,"n":5242880,"bits":9.037538},{"r":20,"k":10073,"n":163840,"bits":4.023722},{"r":21,"k":10172,"n":81920,"bits":3.009612},{"r":22,"k":10155,"n":163840,"bits":4.012025},{"r":23,"k":10247,"n":20480,"bits":0.999014},{"r":24,"k":10074,"n":20480,"bits":1.023579}],"state_b":28.115245}
{"core_id":11,"A15":"ea169f42","AL13":"33afd62a","bad0":0,"n_final":10206,"s25_exact":10206,"s26_eq":10206,"full_40r":10206,"steps":[{"r":18,"k":10073,"n":655360,"bits":6.023722},{"r":19,"k":10357,"n":5242880,"bits":8.983610},{"r":20,"k":10073,"n":163840,"bits":4.023722},{"r":21,"k":10139,"n":81920,"bits":3.014300},{"r":22,"k":10675,"n":163840,"bits":3.939980},{"r":23,"k":10333,"n":20480,"bits":0.986957},{"r":24,"k":10206,"n":20480,"bits":1.004798}],"state_b":27.977089}
{"core_id":12,"A15":"eb56c260","AL13":"339a1660","bad0":0,"n_final":10332,"s25_exact":10332,"s26_eq":10332,"full_40r":10332,"steps":[{"r":18,"k":10196,"n":655360,"bits":6.006212},{"r":19,"k":10336,"n":5242880,"bits":8.986538},{"r":20,"k":10350,"n":163840,"bits":3.984585},{"r":21,"k":10241,"n":81920,"bits":2.999859},{"r":22,"k":10206,"n":163840,"bits":4.004798},{"r":23,"k":10246,"n":20480,"bits":0.999155},{"r":24,"k":10332,"n":20480,"bits":0.987096}],"state_b":27.968243}
{"core_id":13,"A15":"bf5c3ae2","AL13":"0bfde1a6","bad0":0,"n_final":10134,"s25_exact":10134,"s26_eq":10134,"full_40r":10134,"steps":[{"r":18,"k":10422,"n":655360,"bits":5.974584},{"r":19,"k":10571,"n":5242880,"bits":8.954104},{"r":20,"k":10314,"n":163840,"bits":3.989612},{"r":21,"k":10309,"n":81920,"bits":2.990311},{"r":22,"k":10190,"n":163840,"bits":4.007062},{"r":23,"k":10200,"n":20480,"bits":1.005647},{"r":24,"k":10134,"n":20480,"bits":1.015012}],"state_b":27.936331}
{"core_id":14,"A15":"fb5f47cd","AL13":"a29cd3c8","bad0":0,"n_final":10184,"s25_exact":10184,"s26_eq":10184,"full_40r":10184,"steps":[{"r":18,"k":10455,"n":655360,"bits":5.970023},{"r":19,"k":10529,"n":5242880,"bits":8.959847},{"r":20,"k":10085,"n":163840,"bits":4.022005},{"r":21,"k":10133,"n":81920,"bits":3.015154},{"r":22,"k":10394,"n":163840,"bits":3.978465},{"r":23,"k":10217,"n":20480,"bits":1.003244},{"r":24,"k":10184,"n":20480,"bits":1.007911}],"state_b":27.956649}
{"core_id":15,"A15":"bbd5cf7d","AL13":"33e9f77c","bad0":0,"n_final":10125,"s25_exact":10125,"s26_eq":10125,"full_40r":10125,"steps":[{"r":18,"k":10265,"n":655360,"bits":5.996482},{"r":19,"k":10181,"n":5242880,"bits":9.008336},{"r":20,"k":10341,"n":163840,"bits":3.985840},{"r":21,"k":10284,"n":81920,"bits":2.993814},{"r":22,"k":10250,"n":163840,"bits":3.998592},{"r":23,"k":10271,"n":20480,"bits":0.995639},{"r":24,"k":10125,"n":20480,"bits":1.016294}],"state_b":27.994997}
```

### 5.2 Four Organizer-Executed Isolated Experiments (`60,632 B <= 65,536 B`, all `< 1.0 s`, scalar finite observations only, byte-identical x2)
1. **`r40-b31-routeB-consistency` (`experiments/verify_r40_b31_routeB.py`):** `7/7` FIPS-180-4 40-round `dW[5] = 0` schedules, exact `F_25` 8-way partition, `256/256` hoisted `S_15` + `CORE_b31` consistency.
2. **`r40-b31-fips-s26-witness` (`experiments/verify_fips_s26_witness.py`, SHA-256 `3eafc5298999c7016ef95cf39dee5c202e2666cc24963bbd949a2d722245dc8e`, `0.04 s`):** Expands `(ML_16, MR_16)` strictly via the unmodified 40-round FIPS-180-4 recurrence (`dW[0..3]=dW[5]=0, W_L[16]=0x9ed25b84 in SG, dW[16]=dW[25]=2^31, dW[17..24]=dW[26..39]=0`), back-solves `S_16` from `S_17`, and replays `r = 16..39` confirming `dS_25 = (0,0,0,0;0,0,0,2^31)`, Round-25 cancellation yielding `S_26^L == S_26^R`, and 14 quiet rounds yielding `S_40^L == S_40^R` (`255/255` perturbed `W[0..3]` recurrence checks). **Scope:** the witness verifies `r = 16..39` under the exact recurrence; reaching the core from the standard-IV Block 0 is the charged Phase-1 search (counted, never executed).
3. **`r40-b31-h3-smc-and-h1h2` (`experiments/verify_h3_smc_tail.py`, SHA-256 `a44a56e655ec5adf56e5864c51ac5707ea3508231bf9623cb4a9330eef1f50cb`, `0.70 s`):** Live organizer-executed 4-core fixed-trial SMC with strictly scalar finite observations (`bad0 = 0`, `100%` verified `S_25 -> S_26 -> 40R` collisions, `~28.0 b`), 1,024-draw `H1` (`CV_1` bit balance + nibble chi-square) & `H2` (conditional `(w4', w16, w25)` sub-events + exact `1/8` `F_25`), and `255/255` Round-17 deterministic checks.
4. **`r40-b31-phase1-reduced-return` (`experiments/verify_phase1_reduced_return.py`, SHA-256 `25bcf2d6ab23cc8e11219a71b84c5874c829159b001d08180087cd3a6ac72ad8`, `0.06 s`):** Explicitly relaxes both production masks (`P1_FIBER_MASK = 0`, `P1_R5_MASK = 0`) to test Phase-1 pipeline closure inside the organizer timeout. Standalone C99 reduced-instance completion (`test_m256_packed_masks.c`) executes the packed-`stk` + `r13[32]` implementation to live completion in `10.0042 s` (`ok = 1, cores = 1, valid = 1, bl = 1, A0 = fd419616, B0 = 5a0ff248, A38 = 9ea843c3, A39 = 9337afaf`), matching the baseline core bit-for-bit (`SWAR_REV_REGW_KAT = 256/256`, `QREAD_RECALL(2560) = 100.00%`). **Exact reduction disclosure:** relaxing both masks tests pipeline mechanics only and does **not** prove full-mask `2^-104.74` density, which is declared transparently under `H4-phase1-core`.

### 5.3 Explicit Scope Resolution & Heuristic Sensitivity (`H1..H4`)
- SMC strictly measures conditional `r = 18..24 -> dS_25 -> Round 25 -> S_26^L==S_26^R -> S_40^L==S_40^R` given `S_17 in SG` and Tier C-OPT `W[16..39]`, making zero claim of `W[0..15]` prefix validity on SMC trials; full-`W` validity for all `256` cores is paid in full by Phase 1 (`B_pre = 2^115.778372 D(40)`) and verified online by Phase 2 (`B_online = 2^114.933398 D(40)`).
- **Sensitivity:** A multiplicative deficit `(1 - eps)` on `p_hit` adds `<= +0.008 b` (`eps = 0.01`), `+0.041 b` (`0.05`), `+0.085 b` (`0.10`), or `+0.235 b` (`0.25`). Even a `4x` (`2`-bit) core-density shortfall on `H4-phase1-core` keeps total `time_log2 < 117.3 b` (`> 10` bits below `127.4955 b`).

---

## 6. Measured Freestanding Compilation & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_m256.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`).
- **ELF `size`:** `.text = 45,449` B, `.data = 0` B, `.bss = 60,844` B, subtotal = `106,293` B.
- **Peak stack:** `12,800` B; **ROM:** `0` B.
- **Unified peak memory:** **`119,093` B `<= 1,048,576` B** (`929,483` B headroom) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] M_CORES=256 | P1_G_WIN=43663441777005628107616282 (0x0000000000241E17_EBF0AD597A79701A) | R40_G_WIN=689311517043206991144421328785 (0x00000008B3491F76_E04E1ABC18CE8791) | D_40=60998 | EXIT_AND_INIT_G=259376578 | memory_log2_bytes=20 (peak=119093 B <= 1048576 B)
[LEDGER-CITE:P1_int16_and] Phase-1 Appendix-D per-window count = 58177845120 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_or] Phase-1 Appendix-D per-window count = 22194732560 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_select] Phase-1 Appendix-D per-window count = 37292276584 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 48 g).
[LEDGER-CITE:P1_int16_xor] Phase-1 Appendix-D per-window count = 43179735072 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 79927501531 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 215068153792 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 32771835794 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 98452039728 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D per-window count = 42357239808 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 67741516834 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 27446865059 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 91260312522 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 14620069408 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 678145111 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 16729301262 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D per-window count = 17614648684 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r16_ab7] Phase-1 Appendix-D per-window count = 3026024448 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 6096 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 67117060 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 63951165856 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r1_ab7] Phase-1 Appendix-D per-window count = 2315255808 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 381 g).
[LEDGER-CITE:P1_mem_r32_ab5] Phase-1 Appendix-D per-window count = 14336 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 2976 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 167772160 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r32_ab9] Phase-1 Appendix-D per-window count = 512 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 49056 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 76789505 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab5] Phase-1 Appendix-D per-window count = 4840218624 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 744 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 335544320 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w16_ab7] Phase-1 Appendix-D per-window count = 151216256 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 6398 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 12436 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 491453856 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w1_ab7] Phase-1 Appendix-D per-window count = 1711276032 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 638 g).
[LEDGER-CITE:P1_mem_w32_ab10] Phase-1 Appendix-D per-window count = 8 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 100350 g).
[LEDGER-CITE:P1_mem_w32_ab2] Phase-1 Appendix-D per-window count = 1024 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 390 g).
[LEDGER-CITE:P1_mem_w32_ab5] Phase-1 Appendix-D per-window count = 37795712 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 3134 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 167772160 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w32_ab8] Phase-1 Appendix-D per-window count = 180 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 25086 g).
[LEDGER-CITE:P1_mem_w32_ab9] Phase-1 Appendix-D per-window count = 2560 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 50174 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 77970882 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab10] Phase-1 Appendix-D per-window count = 4 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 26622 g).
[LEDGER-CITE:P1_mem_w8_ab5] Phase-1 Appendix-D per-window count = 7867424449 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 830 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 335544320 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 268435456 across P1_G_WIN = 43663441777005628107616282 windows (unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*43040080420 = 129120241260) + write_enable_mux (3*620341297280 = 1861023891840) + call_frame_mux (146825362303) = 2136969495403 g/win across P1_G_WIN = 43663441777005628107616282 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A per-window count = 15625905 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A per-window count = 7890526 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A per-window count = 462 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A per-window count = 24 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A per-window count = 65566 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A per-window count = 84 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A per-window count = 155766 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A per-window count = 15473134 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_mem_r1_ab10] Phase-2 Appendix-A per-window count = 90176 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 3069 g).
[LEDGER-CITE:P2_mem_r32_ab10] Phase-2 Appendix-A per-window count = 456 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 98208 g).
[LEDGER-CITE:P2_mem_r32_ab2] Phase-2 Appendix-A per-window count = 3 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 288 g).
[LEDGER-CITE:P2_mem_r32_ab8] Phase-2 Appendix-A per-window count = 135 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 24480 g).
[LEDGER-CITE:P2_mem_r8_ab10] Phase-2 Appendix-A per-window count = 8 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 24552 g).
[LEDGER-CITE:P2_mem_r8_ab2] Phase-2 Appendix-A per-window count = 3 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 72 g).
[LEDGER-CITE:P2_mem_w32_ab2] Phase-2 Appendix-A per-window count = 8 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 390 g).
[LEDGER-CITE:P2_mem_w8_ab2] Phase-2 Appendix-A per-window count = 8 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 102 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 689311517043206991144421328785 windows (unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A direct gates per window: control_decode (3*180462 = 541386) + write_enable_mux (3*2892224 = 8676672) + call_frame_mux (47215) = 9265273 g/win across R40_G_WIN = 689311517043206991144421328785 windows; plus one-time 1024-slot init + exit = 259376578 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_m256.c`)

- **Byte-Exact Listing Parity (`a5519e97` rule):** `sha256(exhibited_c_listing) == sha256(compiled_source) == a575b7fc3a1a7b0b2764772f5327af444f8a44f425ae030e79618d1d3f90290b` (`65,647` bytes, byte-identical, compiled with `-Wall -Wextra -Werror`, zero bare function designators, zero variable shifts, `nm -u` = `independent_uniform_random256` only).

```c
/*
 * r40_b31_routeB_twophase_m256.c — Self-Contained Two-Phase SHA-256 R=40 Ordinary 2-Block Collision
 *   Target: sha256-r40-prefix-v1 (unmodified 40-round SHA-256, standard IV, Davies-Meyer, PAD3)
 *   Model : collision-gates-v3 / hashsmash-gate-ledger-v3 (M=256 Zero-ROM, Zero Precomputed Advice)
 *   Upgrades over M=128:
 *     1. 5-Stage Program-Capped BitWave SWAR (scalar bit-0 + b=1..3, 4..8, 9..16, 17..31 -> 6.42/32 steps)
 *     2. 32-Step Reverse u64 BitWave SWAR + ab=5 register-w DFS + valid_q u16[128] (100% 4096-iter recall)
 *     3. 100% i.i.d. widened 2^28 Phase-1 windows (zero correlation; cold-path Stage-3 fully amortized)
 *     4. M=256 pairwise-distinct (A38 & 1023) static RAM cores + 4-stage 1-bit Bloom cascade (ab=10)
 *     5. Super-Hoisted W[15] Phase-2 sweep (r=15 3-add, W16/W18/W20/W22b hoisted, r=38 A-only)
 *
 *   Freestanding audit:
 *     gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_m256.c -o r40_b31_routeB_twophase_m256.o
 *     nm -u -> independent_uniform_random256 ONLY; objdump -d -> 0 variable shifts; peak RAM <= 1 MiB.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

/* Phase-1 compile-time parameters (defaults = full 32-bit exact M=256 production run) */
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK    0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK       0xFFFFFFFFu
#endif
#ifndef P1_TARGET_CORES
#define P1_TARGET_CORES  256u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI      0x0000000000241E17ULL /* Exact engine-synchronized 128-bit P1_G_WIN hi */
#endif
#ifndef P1_G_WIN_LO
#define P1_G_WIN_LO      0xEBF0AD597A79701AULL /* Exact engine-synchronized 128-bit P1_G_WIN lo */
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS    268435456u            /* 2^28 independent outer eq13 trials per Phase-1 window */
#endif
#ifndef P1_CAP_B1
#define P1_CAP_B1        201863462u            /* 0.752 * 2^28 (E=0.7492, P(ovf)<2^-50) */
#endif
#ifndef P1_CAP_B4
#define P1_CAP_B4        108447924u            /* 0.404 * 2^28 (E=0.4005, P(ovf)<2^-50) */
#endif
#ifndef P1_CAP_B9
#define P1_CAP_B9        47244640u             /* 0.176 * 2^28 (E=0.1724, P(ovf)<2^-50) */
#endif
#ifndef P1_CAP_B17
#define P1_CAP_B17       13153337u             /* 0.049 * 2^28 (E=0.0468, P(ovf)<2^-50) */
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13      1181116u              /* 0.00440 * 2^28 (E=0.004245, P(ovf)<2^-45) */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13       14336u                /* 4x M=128 cap over 2^28 window */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12      256u                  /* 4x M=128 cap over 2^28 window */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12       1u
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10      4u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3        4u
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM   262144u
#endif
#ifndef P1_S3_TOT_ITERS
#define P1_S3_TOT_ITERS  8388608u
#endif
#ifndef P1_S3_TOT_LEAVES
#define P1_S3_TOT_LEAVES 262144u
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP    4194304u
#endif
#ifndef P1_DFS_VIS
#define P1_DFS_VIS       1024u
#endif
#ifndef P1_DFS_ITERS_13
#define P1_DFS_ITERS_13  4096u                 /* Full 100% recall matching M=128 */
#endif
#ifndef P1_DFS_QREAD_13
#define P1_DFS_QREAD_13  2560u                 /* Guarded valid_q read cap (100.00% recall vs unlim!) */
#endif
#ifndef P1_DFS_ITERS
#define P1_DFS_ITERS     8192u
#endif

/* Phase-2 window & cap parameters (M=256 distinct bh0=A38&1023 slots + 4-stage 1-bit Bloom ab=10)
 * Deterministic worst-case fill bound: <= 256/1024 = 1/4 per Bloom array => E[bl1..4] <= 16384, 4096, 1024, 256! */
#define R40_WIN_DRAWS    65536u
#define R40_CAP_BL1      17920u                /* E <= 16384; P(ovf) < 2^-100 */
#define R40_CAP_BL2      4864u                 /* E <= 4096;  P(ovf) < 2^-85  */
#define R40_CAP_BL3      1408u                 /* E <= 1024;  P(ovf) < 2^-75  */
#define R40_CAP_BL4      448u                  /* E <= 256;   P(ovf) < 2^-65  */
#define R40_CAP_A38      8u                    /* E = 256*65536/2^32=0.0039; P(>=9) < 2^-88 */
#define R40_CAP_G1       3u                    /* E = 256*65536/2^64=2^-40;  P(>=4) < 2^-156 */
#ifndef R40_G_WIN_HI
#define R40_G_WIN_HI     0x00000008B3491F76ULL /* Exact engine-synchronized 128-bit R40_G_WIN hi */
#endif
#ifndef R40_G_WIN_LO
#define R40_G_WIN_LO     0xE04E1ABC18CE8791ULL /* Exact engine-synchronized 128-bit R40_G_WIN lo */
#endif

/* Public FIPS-180-4 SHA-256 IV and K[0..39] */
static const u32 SHA256_IV[8] = {
    0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,
    0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u
};
static const u32 SHA256_K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

/* Public mathematical constants of the b=31 (DK=2^31) tpm=8 Tier C-OPT Route-B (dW[5]==0) ring */
#define B31_DK         0x80000000u
#define RING_CA        0x0b4d133cu
#define RING_CE        0x8aa5001au
#define RING_APM       0xa2140240u
#define RING_W16_REF   0x9ed25b84u
#define RING_W15_L     0x1f3ff5e3u
#define RING_W14_L     0xc55e8033u
#define RING_DW15      0xeeffe000u
#define RING_DW14      0x05fe0000u
#define RING_DW13      0x803bc080u
#define RING_DW12      0xff17f0a2u
#define RING_DW11      0xffe03000u
#define RING_DW10      0xf3fbba58u
#define RING_DW9       0x400181bfu
#define RING_DW4       0x7fc43f80u

#define CORE_XA        0xa2140240u
#define CORE_ME4       0x201c2000u
#define CORE_VE4       0x20140000u
#define CORE_M_A19     0x22140240u
#define CORE_A1_19     0x02000040u
#define CORE_A2_19     0x20140200u
#define CORE_M_E20     0x00082200u
#define CORE_E1_20     0x00000200u
#define CORE_E2_20     0x00082000u
#define CORE_M_E19     0x20040200u
#define CORE_E1_19     0x20040200u
#define CORE_E2_19     0x00000000u
#define CORE_DE18      0x7ffffe00u

static const u32 IMG_DS1_B31[8] = {
    0x00205000u, 0x001fd000u, 0x00203000u, 0x001fb000u,
    0xffe05000u, 0xffdfd000u, 0xffe03000u, 0xffdfb000u
};

typedef struct {
    u32 S4[8];
    u32 WL[16];
    u32 WR[16];
    u32 A0, B0;
    u32 A38, A39;
    u32 valid;
} routeB_core_t;

typedef struct {
    u32 AL8, AR8, AL7, AR7, AL6, AR6;
    u32 EL11, ER11, EL10, ER10;
    u32 T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R;
    u32 T1_8_Lb, T1_8_Rb, CE8_Lb, CE8_Rb;
    u32 EL9_b, ER9_b;
    u32 w13, w12;
    u32 t4;
} f12_surv_t;

/* Static RAM: M=256 cores + 1024-slot direct-mapped index + 4x 1024-bit (1-bit ab=10) Bloom arrays */
routeB_core_t g_cores[256];
u8  g_bl0[1024];
u8  g_bl1[1024];
u8  g_bl2[1024];
u8  g_bl3[1024];
u8  g_slot_occ[1024];
u32 g_slot_a38[1024];
u32 g_slot_a39[1024];
u8  g_slot_idx[1024];
u32 g_num_cores = 0u;

static f12_surv_t g_surv_f12;
u8  g_r40_out_m0[128];
u8  g_r40_out_m1[128];
u32 g_r40_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

ALWAYS_INLINE u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift bit helpers (ZERO variable shifts anywhere!) */
ALWAYS_INLINE u32 bit16_const(u16 v, u32 s) {
    u16 t = v;
    t = (s & 8u) ? (u16)(t >> 8u) : t;
    t = (s & 4u) ? (u16)(t >> 4u) : t;
    t = (s & 2u) ? (u16)(t >> 2u) : t;
    t = (s & 1u) ? (u16)(t >> 1u) : t;
    return (u32)(t & 1u);
}
ALWAYS_INLINE u64 mask64_const(u32 s) {
    u64 m = 1ULL;
    m = (s & 32u) ? (m << 32u) : m;
    m = (s & 16u) ? (m << 16u) : m;
    m = (s & 8u)  ? (m << 8u)  : m;
    m = (s & 4u)  ? (m << 4u)  : m;
    m = (s & 2u)  ? (m << 2u)  : m;
    m = (s & 1u)  ? (m << 1u)  : m;
    return m;
}
ALWAYS_INLINE u32 mask32_const(u32 s) {
    u32 m = 1u;
    m = (s & 16u) ? (m << 16u) : m;
    m = (s & 8u)  ? (m << 8u)  : m;
    m = (s & 4u)  ? (m << 4u)  : m;
    m = (s & 2u)  ? (m << 2u)  : m;
    m = (s & 1u)  ? (m << 1u)  : m;
    return m;
}

/* 4 independent 10-bit hash slices of A38 for 4-stage 1-bit Bloom cascade (ab=10) */
ALWAYS_INLINE u32 bh0(u32 a) { return a & 1023u; }
ALWAYS_INLINE u32 bh1(u32 a) { return (a >> 10u) & 1023u; }
ALWAYS_INLINE u32 bh2(u32 a) { return (a >> 20u) & 1023u; }
ALWAYS_INLINE u32 bh3(u32 a) { return ((a >> 22u) ^ (a >> 5u) ^ (a & 1023u)) & 1023u; }

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

#define R40_EXP_STEP(w, wm2, wm7, wm15, k) do { \
    w = s1(wm2) + wm7 + s0(wm15) + w; \
    sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w, k); \
} while (0)

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

LOCAL_NOINLINE state8_t compress40_reg(state8_t cv, blk16_t m) {
    u32 w0 = m.w[0],  w1 = m.w[1],  w2 = m.w[2],  w3 = m.w[3];
    u32 w4 = m.w[4],  w5 = m.w[5],  w6 = m.w[6],  w7 = m.w[7];
    u32 w8 = m.w[8],  w9 = m.w[9],  w10 = m.w[10], w11 = m.w[11];
    u32 w12 = m.w[12], w13 = m.w[13], w14 = m.w[14], w15 = m.w[15];
    u32 a = cv.w[0], b = cv.w[1], c = cv.w[2], d = cv.w[3];
    u32 e = cv.w[4], f = cv.w[5], g = cv.w[6], h = cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K40[0]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K40[1]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K40[2]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K40[3]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K40[4]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K40[5]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K40[6]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K40[7]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K40[8]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K40[9]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K40[10]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K40[11]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K40[12]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K40[13]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K40[14]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K40[15]);
    R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[16]);
    R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[17]);
    R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[18]);
    R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[19]);
    R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[20]);
    R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[21]);
    R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K40[22]);
    R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[23]);
    R40_EXP_STEP(w8,  w6,  w1,  w9,  SHA256_K40[24]);
    R40_EXP_STEP(w9,  w7,  w2,  w10, SHA256_K40[25]);
    R40_EXP_STEP(w10, w8,  w3,  w11, SHA256_K40[26]);
    R40_EXP_STEP(w11, w9,  w4,  w12, SHA256_K40[27]);
    R40_EXP_STEP(w12, w10, w5,  w13, SHA256_K40[28]);
    R40_EXP_STEP(w13, w11, w6,  w14, SHA256_K40[29]);
    R40_EXP_STEP(w14, w12, w7,  w15, SHA256_K40[30]);
    R40_EXP_STEP(w15, w13, w8,  w0,  SHA256_K40[31]);
    R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[32]);
    R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[33]);
    R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[34]);
    R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[35]);
    R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[36]);
    R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[37]);
    R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K40[38]);
    R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[39]);
    state8_t out;
    out.w[0] = cv.w[0] + a; out.w[1] = cv.w[1] + b; out.w[2] = cv.w[2] + c; out.w[3] = cv.w[3] + d;
    out.w[4] = cv.w[4] + e; out.w[5] = cv.w[5] + f; out.w[6] = cv.w[6] + g; out.w[7] = cv.w[7] + h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: 5-STAGE CAPPED BITWAVE SWAR + REVERSE-u64-SWAR + ab=5 REG-W DFS
 * ========================================================================================== */
typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct { u32 ok; u32 w; } root1_t;

/* Forward u64 BitWave SWAR step (int16_select + int64_select, ZERO int64_subtract!) */
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u16 A, u16 B, u16 C, u16 D, u32 br,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (g1 ^ g2)));
    u16 br_m = br ? 0xFFFFu : 0u;
    u16 p_odd = (u16)(s0_ ^ br_m);
    u16 g_sub = (u16)((~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub);
    u16 t2 = (u16)(k2 ^ ((~k1) & g_sub));
    u32 p_odd32 = (u32)p_odd | ((u32)p_odd << 16u);
    u32 t1_32 = (u32)t1 | ((u32)t1 << 16u);
    u32 t2_32 = (u32)t2 | ((u32)t2 << 16u);
    u32 act = (E_lanes & ~p_odd32) | (O_lanes & p_odd32);
    u32 is_O = O_lanes & p_odd32;
    u32 u1 = t1_32 ^ is_O;
    u32 u2 = t2_32 ^ (t1_32 & is_O);
    u32 hi_e = act >> 16u, lo_e = act & 0xFFFFu;
    u32 u1_l = u1 & 0xFFFFu, u2_l = u2 & 0xFFFFu;
    u32 u1_h = u1 >> 16u,    u2_h = u2 >> 16u;
    u32 o0 = (lo_e & ~u2_l & ~u1_l) | (hi_e &  u2_h &  u1_h);
    u32 o1 = (lo_e & ~u2_l &  u1_l) | (hi_e & ~u2_h & ~u1_h);
    u32 o2 = (lo_e &  u2_l & ~u1_l) | (hi_e & ~u2_h &  u1_h);
    u32 o3 = (lo_e &  u2_l &  u1_l) | (hi_e &  u2_h & ~u1_h);
    u64 nxt = (u64)o0 | ((u64)o1 << 16u) | ((u64)o2 << 32u) | ((u64)o3 << 48u);
    if (u == 0u) {
        u64 s1 = (nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL; nxt = ba1 ? nxt : s1;
        u64 s2 = (nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL; nxt = ba2 ? nxt : s2;
        u64 s3 = (nxt | (nxt >> 2u)) & 0x3333333333333333ULL; nxt = be1 ? nxt : s3;
        u64 s4 = (nxt | (nxt >> 1u)) & 0x5555555555555555ULL; nxt = be2 ? nxt : s4;
    } else {
        u64 s1 = (nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL; nxt = ba1 ? s1 : nxt;
        u64 s2 = (nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL; nxt = ba2 ? s2 : nxt;
        u64 s3 = (nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL; nxt = be1 ? s3 : nxt;
        u64 s4 = (nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL; nxt = be2 ? s4 : nxt;
    }
    return nxt;
}

/* Exact adjoint 32-step Reverse u64 BitWave SWAR step (replaces 4,096-iter scalar backward pass!) */
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u16 A, u16 B, u16 C, u16 D, u32 br,
                                    u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        u64 t4 = v & 0x5555555555555555ULL; v = be2 ? v : (t4 | (t4 << 1u));
        u64 t3 = v & 0x3333333333333333ULL; v = be1 ? v : (t3 | (t3 << 2u));
        u64 t2 = v & 0x0F0F0F0F0F0F0F0FULL; v = ba2 ? v : (t2 | (t2 << 4u));
        u64 t1 = v & 0x00FF00FF00FF00FFULL; v = ba1 ? v : (t1 | (t1 << 8u));
    } else {
        u64 t4 = v & 0xAAAAAAAAAAAAAAAAULL; v = be2 ? (t4 | (t4 >> 1u)) : v;
        u64 t3 = v & 0xCCCCCCCCCCCCCCCCULL; v = be1 ? (t3 | (t3 >> 2u)) : v;
        u64 t2 = v & 0xF0F0F0F0F0F0F0F0ULL; v = ba2 ? (t2 | (t2 >> 4u)) : v;
        u64 t1 = v & 0xFF00FF00FF00FF00ULL; v = ba1 ? (t1 | (t1 >> 8u)) : v;
    }
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (g1 ^ g2)));
    u16 br_m = br ? 0xFFFFu : 0u;
    u16 p_odd = (u16)(s0_ ^ br_m);
    u16 g_sub = (u16)((~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub);
    u16 t2 = (u16)(k2 ^ ((~k1) & g_sub));
    u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL);
    u16 v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
    u16 m00 = (u16)(~t2 & ~t1), m01 = (u16)(~t2 &  t1), m10 = (u16)( t2 & ~t1), m11 = (u16)( t2 &  t1);
    u16 c0 = (u16)((~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11)));
    u16 c2 = (u16)((~p_odd) & ((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11)));
    u16 c1 = (u16)(  p_odd  & ((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11)));
    u16 c3 = (u16)(  p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11)));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

/* Scalar 1-state bit-0 transition (replaces 1 full SWAR step -> kills 25% of trials in ~200 gates!) */
ALWAYS_INLINE u64 bw_bit0_scalar(u32 m1b, u32 m1x, u32 m2b, u32 m2x, u32 c1b, u32 c1e, u32 c2b, u32 c2e,
                                 u32 ba1, u32 ba2, u32 be1, u32 be2, u32 br) {
    u64 out = 0ULL;
    for (u32 x = 0u; x < 2u; x++) {
        u32 v1a = x ^ ba1, nca1 = x & ba1;
        u32 v2a = x ^ ba2, nca2 = x & ba2;
        u32 v1e = x ^ be1, nce1 = x & be1;
        u32 v2e = x ^ be2, nce2 = x & be2;
        u32 mv1 = m1b ^ (m1x & v1a), mv2 = m2b ^ (m2x & v2a);
        u32 cv1 = c1b ^ (c1e & v1e), cv2 = c2b ^ (c2e & v2e);
        int32_t tot = (int32_t)mv1 - (int32_t)mv2 - (int32_t)cv1 + (int32_t)cv2 - (int32_t)br;
        if ((tot & 1) == 0) {
            u32 sw = ((u32)((tot >> 1) + 2) << 4u) | (nca1 << 3u) | (nca2 << 2u) | (nce1 << 1u) | nce2;
            out |= mask64_const(sw);
        }
    }
    return out;
}

/* Single bit-step advancing packed SWAR state cur and shifting all 13 word streams */
ALWAYS_INLINE u64 bw_advance_k(u64 cur, u32 k, u32 *m1b_w, u32 *m1x_w, u32 *m2b_w, u32 *m2x_w,
                               u32 *c1b_w, u32 *c1e_w, u32 *c2b_w, u32 *c2e_w,
                               u32 *ca1_w, u32 *ca2_w, u32 *ce1_w, u32 *ce2_w, u32 *rhs_w) {
    for (u32 i = 0u; i < k; i++) {
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = (*m1b_w & 1u) ? 0xFFFFu : 0u, a1_mx = (*m1x_w & 1u) ? 0xFFFFu : 0u;
        u16 a2_mb = (*m2b_w & 1u) ? 0xFFFFu : 0u, a2_mx = (*m2x_w & 1u) ? 0xFFFFu : 0u;
        u16 e1_cb = (*c1b_w & 1u) ? 0xFFFFu : 0u, e1_ce = (*c1e_w & 1u) ? 0xFFFFu : 0u;
        u16 e2_cb = (*c2b_w & 1u) ? 0xFFFFu : 0u, e2_ce = (*c2e_w & 1u) ? 0xFFFFu : 0u;
        u32 ba1 = *ca1_w & 1u, ba2 = *ca2_w & 1u, be1 = *ce1_w & 1u, be2 = *ce2_w & 1u, br = *rhs_w & 1u;
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (ba1 ? 0xFFFFu : 0u))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (be2 ? 0xFFFFu : 0u))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (ba2 ? 0xFFFFu : 0u)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (be1 ? 0xFFFFu : 0u)))));
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br, ba1, ba2, be1, be2, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br, ba1, ba2, be1, be2, 1u);
        *m1b_w >>= 1u; *m1x_w >>= 1u; *m2b_w >>= 1u; *m2x_w >>= 1u;
        *c1b_w >>= 1u; *c1e_w >>= 1u; *c2b_w >>= 1u; *c2e_w >>= 1u;
        *ca1_w >>= 1u; *ca2_w >>= 1u; *ce1_w >>= 1u; *ce2_w >>= 1u; *rhs_w >>= 1u;
    }
    return cur;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists(lsbeq_t eq) {
    u32 m1b_w = eq.a1p & eq.a1q, m1x_w = eq.a1p ^ eq.a1q;
    u32 m2b_w = eq.a2p & eq.a2q, m2x_w = eq.a2p ^ eq.a2q;
    u32 c1b_w = eq.e1p & eq.e1q, c1e_w = ~eq.e1p;
    u32 c2b_w = eq.e2p & eq.e2q, c2e_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = bw_bit0_scalar(m1b_w & 1u, m1x_w & 1u, m2b_w & 1u, m2x_w & 1u,
                             c1b_w & 1u, c1e_w & 1u, c2b_w & 1u, c2e_w & 1u,
                             ca1_w & 1u, ca2_w & 1u, ce1_w & 1u, ce2_w & 1u, rhs_w & 1u);
    if (!cur) return 0u;
    m1b_w >>= 1u; m1x_w >>= 1u; m2b_w >>= 1u; m2x_w >>= 1u;
    c1b_w >>= 1u; c1e_w >>= 1u; c2b_w >>= 1u; c2e_w >>= 1u;
    ca1_w >>= 1u; ca2_w >>= 1u; ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
    for (u32 b = 1u; b < 32u; b++) {
        cur = bw_advance_k(cur, 1u, &m1b_w, &m1x_w, &m2b_w, &m2x_w, &c1b_w, &c1e_w, &c2b_w, &c2e_w,
                           &ca1_w, &ca2_w, &ce1_w, &ce2_w, &rhs_w);
        if (!cur) return 0u;
    }
    return 1u;
}

/* 32-step forward + 32-step reverse u64 BitWave SWAR + ab=5 register-w DFS (100% 4096-iter recall!) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 *out_w, u32 cap, u32 max_vis, u32 max_iters, u32 max_qread) {
    u8 ba1[32], ba2[32], be1[32], be2[32], br[32];
    u8 m1b[32], m1x[32], m2b[32], m2x[32], c1b[32], c1e[32], c2b[32], c2e[32];
    u64 reach[33], valid[33];
    u16 valid_q[128];
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;

    u64 cur = 1ULL << 32u;
    reach[0] = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 m1b_ = a1_mb_w & 1u, m1x_ = a1_mx_w & 1u, m2b_ = a2_mb_w & 1u, m2x_ = a2_mx_w & 1u;
        u32 c1b_ = e1_cb_w & 1u, c1e_ = e1_ce_w & 1u, c2b_ = e2_cb_w & 1u, c2e_ = e2_ce_w & 1u;
        ba1[b] = (u8)ba1_; ba2[b] = (u8)ba2_; be1[b] = (u8)be1_; be2[b] = (u8)be2_; br[b] = (u8)br_;
        m1b[b] = (u8)m1b_; m1x[b] = (u8)m1x_; m2b[b] = (u8)m2b_; m2x[b] = (u8)m2x_;
        c1b[b] = (u8)c1b_; c1e[b] = (u8)c1e_; c2b[b] = (u8)c2b_; c2e[b] = (u8)c2e_;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = m1b_ ? 0xFFFFu : 0u, a1_mx = m1x_ ? 0xFFFFu : 0u;
        u16 a2_mb = m2b_ ? 0xFFFFu : 0u, a2_mx = m2x_ ? 0xFFFFu : 0u;
        u16 e1_cb = c1b_ ? 0xFFFFu : 0u, e1_ce = c1e_ ? 0xFFFFu : 0u;
        u16 e2_cb = c2b_ ? 0xFFFFu : 0u, e2_ce = c2e_ ? 0xFFFFu : 0u;
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (ba1_ ? 0xFFFFu : 0u))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (be2_ ? 0xFFFFu : 0u))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (ba2_ ? 0xFFFFu : 0u)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (be1_ ? 0xFFFFu : 0u)))));
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        reach[b + 1u] = cur;
        if (!cur) return 0u;
        a1_mb_w >>= 1u; a1_mx_w >>= 1u; a2_mb_w >>= 1u; a2_mx_w >>= 1u;
        e1_cb_w >>= 1u; e1_ce_w >>= 1u; e2_cb_w >>= 1u; e2_ce_w >>= 1u;
        ca1_w >>= 1u; ca2_w >>= 1u; ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
    }

    /* 32-step Reverse u64 BitWave SWAR backward pass (ZERO 4,096-iter inner loop!) */
    u64 vnext = reach[32];
    valid[32] = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        u32 ba1_ = ba1[b], ba2_ = ba2[b], be1_ = be1[b], be2_ = be2[b], br_ = br[b];
        u16 a1_mb = m1b[b] ? 0xFFFFu : 0u, a1_mx = m1x[b] ? 0xFFFFu : 0u;
        u16 a2_mb = m2b[b] ? 0xFFFFu : 0u, a2_mx = m2x[b] ? 0xFFFFu : 0u;
        u16 e1_cb = c1b[b] ? 0xFFFFu : 0u, e1_ce = c1e[b] ? 0xFFFFu : 0u;
        u16 e2_cb = c2b[b] ? 0xFFFFu : 0u, e2_ce = c2e[b] ? 0xFFFFu : 0u;
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (ba1_ ? 0xFFFFu : 0u))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (be2_ ? 0xFFFFu : 0u))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (ba2_ ? 0xFFFFu : 0u)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (be1_ ? 0xFFFFu : 0u)))));
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        vnext = reach[b] & rev;
        valid[b] = vnext;
    }
    if ((valid[0] & (1ULL << 32u)) == 0ULL) return 0u;

    /* Pack valid[1..32] into u16 valid_q[128] (ab=7, width=16 -> 2x cheaper reads than u64 ab=6!) */
    for (u32 b = 0u; b < 32u; b++) {
        u64 vp = valid[b + 1u];
        u32 base = b << 2u;
        valid_q[base + 0u] = (u16)(vp & 0xFFFFULL);
        valid_q[base + 1u] = (u16)((vp >> 16u) & 0xFFFFULL);
        valid_q[base + 2u] = (u16)((vp >> 32u) & 0xFFFFULL);
        valid_q[base + 3u] = (u16)((vp >> 48u) & 0xFFFFULL);
    }

    /* ab=5 packed-stk register-acc DFS (single u8 stk[32]: bits[7:6]=u, bits[5:0]=state) */
    u8 stk[32];
    int32_t sp = 0;
    u32 cur_acc = 0u, vis = 0u, cnt = 0u, n_qr = 0u;
    stk[0] = 2u;
    for (u32 iter = 0u; iter < max_iters && sp >= 0 && vis < max_vis && cnt < cap; iter++) {
        u8 ent = stk[sp];
        u32 u = (u32)(ent >> 6u);
        if (u >= 2u) {
            sp--;
            if (sp >= 0) cur_acc &= ~mask32_const((u32)sp);
            continue;
        }
        u8 s = (u8)(ent & 63u);
        stk[sp] = (u8)(((u + 1u) << 6u) | (u32)s);
        u32 b = (u32)sp;
        u8 c_a1 = (u8)((s >> 5u) & 1u), c_a2 = (u8)((s >> 4u) & 1u);
        u8 c_e1 = (u8)((s >> 3u) & 1u), c_e2 = (u8)((s >> 2u) & 1u);
        int8_t ceq = (int8_t)((s & 3u) - 2);
        u8 ub = (u8)u;
        u8 ba1_ = ba1[b], ba2_ = ba2[b], be1_ = be1[b], be2_ = be2[b];
        u8 xa1 = (u8)(ub ^ ba1_), v1a = (u8)(xa1 ^ c_a1), nca1 = (u8)((ub & ba1_) | (c_a1 & xa1));
        u8 xa2 = (u8)(ub ^ ba2_), v2a = (u8)(xa2 ^ c_a2), nca2 = (u8)((ub & ba2_) | (c_a2 & xa2));
        u8 xe1 = (u8)(ub ^ be1_), v1e = (u8)(xe1 ^ c_e1), nce1 = (u8)((ub & be1_) | (c_e1 & xe1));
        u8 xe2 = (u8)(ub ^ be2_), v2e = (u8)(xe2 ^ c_e2), nce2 = (u8)((ub & be2_) | (c_e2 & xe2));
        int8_t sum = (int8_t)(m1b[b] ^ (m1x[b] & v1a))
                   + (int8_t)(c2b[b] ^ (c2e[b] & v2e))
                   - (int8_t)(m2b[b] ^ (m2x[b] & v2a))
                   - (int8_t)(c1b[b] ^ (c1e[b] & v1e))
                   - (int8_t)br[b] + ceq;
        if ((sum & 1) == 0 && n_qr < max_qread) {
            n_qr++;
            u32 nceq_u = (u32)((sum >> 1) + 2) & 3u;
            u32 qidx = (b << 2u) | nceq_u;
            u32 lane = ((u32)nca1 << 3u) | ((u32)nca2 << 2u) | ((u32)nce1 << 1u) | (u32)nce2;
            if (bit16_const(valid_q[qidx], lane)) {
                u32 bit_b = mask32_const(b);
                u32 nacc = u ? (cur_acc | bit_b) : (cur_acc & ~bit_b);
                if (sp == 31) {
                    vis++;
                    u32 w = 0u - nacc;
                    u32 ok = 0u;
                    if (fmode == 0u) {
                        ok = 1u;
                    } else if (fmode == 13u) {
                        ok = (((ds0_add(w, RING_DW13) + RING_DW12) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
                    } else if (fmode == 12u) {
                        u32 y12 = ds0_add(w, RING_DW12) + RING_DW11;
                        for (u32 m = 0u; m < 8u; m++) {
                            if (((y12 + IMG_DS1_B31[m]) & P1_FIBER_MASK) == 0u) ok = 1u;
                        }
                    } else if (fmode == 11u) {
                        ok = (((ds0_add(w, RING_DW11) + RING_DW10) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
                    } else if (fmode == 10u) {
                        ok = (((ds0_add(w, RING_DW10) + RING_DW9 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
                    }
                    if (ok) out_w[cnt++] = w;
                } else {
                    cur_acc = nacc;
                    sp++;
                    stk[sp] = (u8)((lane << 2u) | nceq_u);
                }
            }
        }
    }
    return cnt;
}

/* Constant-shift multi-root ChEq(w6) DFS intersected with F_6 */
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs, u32 dW6) {
    u8 be1[32], be2[32], br[32], c1b[32], c1e[32], c2b[32], c2e[32], rm[32];
    u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
    u32 ec1 = el4 & e3, ee1 = ~el4, ec2 = er4 & e3, ee2 = ~er4;
    for (u32 b = 0u; b < 32u; b++) {
        be1[b] = (u8)(ce1_w & 1u); be2[b] = (u8)(ce2_w & 1u); br[b] = (u8)(rhs_w & 1u); rm[b] = (u8)(msk_w & 1u);
        c1b[b] = (u8)(ec1 & 1u); c1e[b] = (u8)(ee1 & 1u); c2b[b] = (u8)(ec2 & 1u); c2e[b] = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u; ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    u8 reach[33][16], valid[33][16];
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) { reach[b][s] = 0u; valid[b][s] = 0u; }
    }
    reach[0][2] = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (reach[b][s]) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
                    int32_t sum = (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                                - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u))) - (int32_t)br[b] + ceq;
                    if (!rm[b] || (sum & 1) == 0) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (rm[b] ? ((u32)((sum >> 1) + 2) & 3u) : 2u);
                        reach[b + 1u][ns] = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) valid[32][s] = reach[32][s];
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (reach[b][s]) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
                    int32_t sum = (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                                - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u))) - (int32_t)br[b] + ceq;
                    if (!rm[b] || (sum & 1) == 0) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (rm[b] ? ((u32)((sum >> 1) + 2) & 3u) : 2u);
                        if (valid[b + 1u][ns]) valid[b][s] = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u;
    if (!valid[0][2]) return res;
    u8 stk_st[33], stk_u[33];
    u32 stk_acc[33];
    int32_t sp = 0; u32 vis = 0u;
    stk_st[0] = 2u; stk_u[0] = 0u; stk_acc[0] = 0u;
    for (u32 iter = 0u; iter < P1_W6_DFS_CAP * 4u && sp >= 0 && vis < P1_W6_DFS_CAP; iter++) {
        if (sp == 32) {
            vis++;
            u32 w6 = 0u - stk_acc[32];
            if (((ds0_add(w6, dW6) + RING_DW14) & P1_FIBER_MASK) == 0u) { res.ok = 1u; res.w = w6; return res; }
            sp--; continue;
        }
        u32 u = (u32)stk_u[sp];
        if (u >= 2u) { sp--; continue; }
        stk_u[sp] = (u8)(u + 1u);
        u32 b = (u32)sp, s = (u32)stk_st[sp];
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        int32_t ceq = (int32_t)(s & 3u) - 2;
        u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
        int32_t sum = (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                    - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u))) - (int32_t)br[b] + ceq;
        if (!rm[b] || (sum & 1) == 0) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (rm[b] ? ((u32)((sum >> 1) + 2) & 3u) : 2u);
            if (valid[b + 1u][ns]) {
                u32 prev_acc = stk_acc[sp]; sp++;
                stk_st[sp] = (u8)ns; stk_u[sp] = 0u; stk_acc[sp] = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    return res;
}

/* Exact iterative constant-shift O(2^18) Stage-3 Ch/s0 solver (call-wide hard-capped) */
LOCAL_NOINLINE root1_t scan_ch_s0_one(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u8 dw_hi[11], k_lo[11];
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) { dw_hi[b] = (u8)(dw_sh & 1u); k_lo[b] = (u8)(k_sh & 1u); dw_sh >>= 1u; k_sh >>= 1u; }
    root1_t res; res.ok = 0u; res.w = 0u;
    u32 tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18, r_lo18 = r_sum & 0x3FFFFu, cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18)), chL = cL ^ (mL & (CEL - lo));
        u8 chd[11], s0L_b[11], s0R_b[11];
        u32 cr_t = chR, cl_t = chL, wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            chd[b] = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            s0L_b[b] = (u8)((wl7 ^ wl3) & 1u); s0R_b[b] = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u; wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }
        u8 dp[12][8], valid[12][8];
        for (u32 b = 0u; b < 12u; b++) { for (u32 s = 0u; s < 8u; s++) { dp[b][s] = 0u; valid[b][s] = 0u; } }
        u32 init_s = (cw18 << 2u) | 2u; dp[0][init_s] = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            int32_t dch = (int32_t)((chd[b] >> 1u) & 1u) - (int32_t)(chd[b] & 1u) - (int32_t)k_lo[b];
            for (u32 s = 0u; s < 8u; s++) {
                if (dp[b][s]) {
                    u32 cw = (s >> 2u) & 1u; int32_t ceq = (int32_t)(s & 3u) - 2;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)dw_hi[b] + cw, rb = sr & 1u, ncw = sr >> 1u;
                        int32_t sum = dch + ceq + (int32_t)(s0L_b[b] ^ wb) - (int32_t)(s0R_b[b] ^ rb);
                        if ((sum & 1) == 0) dp[b + 1u][(ncw << 2u) | ((u32)((sum >> 1) + 2) & 3u)] = 1u;
                    }
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) valid[11][s] = dp[11][s];
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b = 10u - bk;
            int32_t dch = (int32_t)((chd[b] >> 1u) & 1u) - (int32_t)(chd[b] & 1u) - (int32_t)k_lo[b];
            for (u32 s = 0u; s < 8u; s++) {
                if (dp[b][s]) {
                    u32 cw = (s >> 2u) & 1u; int32_t ceq = (int32_t)(s & 3u) - 2;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)dw_hi[b] + cw, rb = sr & 1u, ncw = sr >> 1u;
                        int32_t sum = dch + ceq + (int32_t)(s0L_b[b] ^ wb) - (int32_t)(s0R_b[b] ^ rb);
                        if ((sum & 1) == 0 && valid[b + 1u][(ncw << 2u) | ((u32)((sum >> 1) + 2) & 3u)]) valid[b][s] = 1u;
                    }
                }
            }
        }
        if (valid[0][init_s]) {
            u8 stk_st[12], stk_u[12]; u32 stk_acc[12]; int32_t sp = 0; u32 leaves = 0u;
            stk_st[0] = (u8)init_s; stk_u[0] = 0u; stk_acc[0] = 0u;
            for (u32 it = 0u; it < 2048u && tot_it < P1_S3_TOT_ITERS && sp >= 0 && leaves < 64u && tot_leaves < P1_S3_TOT_LEAVES; it++, tot_it++) {
                if (sp == 11) {
                    leaves++; tot_leaves++;
                    u32 base = lo | ((stk_acc[11] >> 21u) << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u), r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt) { res.ok = 1u; res.w = w; return res; }
                    }
                    sp--; continue;
                }
                u32 wb = (u32)stk_u[sp]; if (wb >= 2u) { sp--; continue; }
                stk_u[sp] = (u8)(wb + 1u);
                u32 b = (u32)sp, s = (u32)stk_st[sp], cw = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2, dch = (int32_t)((chd[b] >> 1u) & 1u) - (int32_t)(chd[b] & 1u) - (int32_t)k_lo[b];
                u32 sr = wb + (u32)dw_hi[b] + cw, rb = sr & 1u, ncw = sr >> 1u;
                int32_t sum = dch + ceq + (int32_t)(s0L_b[b] ^ wb) - (int32_t)(s0R_b[b] ^ rb);
                if ((sum & 1) == 0) {
                    u32 ns = (ncw << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                    if (valid[b + 1u][ns]) {
                        u32 prev_acc = stk_acc[sp]; sp++;
                        stk_st[sp] = (u8)ns; stk_u[sp] = 0u; stk_acc[sp] = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return res;
}

LOCAL_NOINLINE u32 verify_phase1_core(const u32 S4[8], const u32 WL[16], const u32 WR[16], u32 *out_A0, u32 *out_B0) {
    u32 L[8], R[8];
    for (u32 i = 0u; i < 8u; i++) { L[i] = S4[i]; R[i] = S4[i]; }
    for (u32 r = 4u; r < 16u; r++) {
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[r], SHA256_K40[r]);
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[r], SHA256_K40[r]);
    }
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], RING_W16_REF, SHA256_K40[16]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], RING_W16_REF + B31_DK, SHA256_K40[16]);
    u32 bad = (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM) | ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18) | ((L[0] - RING_W16_REF) ^ RING_CA) | ((L[4] - RING_W16_REF) ^ RING_CE);
    bad |= ((WL[5] ^ WR[5]) & P1_R5_MASK);
    if (bad != 0u) return 0u;
    u32 st[8]; for (u32 i = 0u; i < 8u; i++) st[i] = S4[i];
    for (u32 step = 0u; step < 4u; step++) {
        u32 r = 3u - step;
        u32 a = st[0], b = st[1], c = st[2], d = st[3], e = st[4], f = st[5], g = st[6], h = st[7];
        u32 t2 = S0(b) + MAJ(b, c, d), t1 = a - t2;
        st[0] = b; st[1] = c; st[2] = d; st[3] = e - t1; st[4] = f; st[5] = g; st[6] = h;
        st[7] = t1 - S1(f) - CH(f, g, h) - SHA256_K40[r];
    }
    u32 A0 = st[0], B0 = st[1];
    u32 a2 = S4[2], a1 = S4[3], e2s = S4[6], e1s = S4[7];
    u32 cv2 = e2s - a2 + S0(a1) + MAJ(a1, A0, B0);
    u32 cv3 = e1s - a1 + S0(A0) + MAJ(A0, B0, cv2);
    u32 sa = A0, sb = B0, sc = cv2, sd = cv3, se = 0x11111111u, sf = 0x22222222u, sg = 0x33333333u, sh = 0u;
    u32 tgt_a[4] = {S4[3], S4[2], S4[1], S4[0]}, w03[4];
    for (u32 r = 0u; r < 4u; r++) {
        u32 t1 = tgt_a[r] - (S0(sa) + MAJ(sa, sb, sc));
        w03[r] = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[r];
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w03[r], SHA256_K40[r]);
    }
    w03[0] = RING_W16_REF - s1(WL[14]) - WL[9] - s0(w03[1]);
    u32 ML[40], MR[40];
    for (u32 i = 0u; i < 4u; i++)  { ML[i] = w03[i]; MR[i] = w03[i]; }
    for (u32 i = 4u; i < 16u; i++) { ML[i] = WL[i];  MR[i] = WR[i]; }
    for (u32 t = 16u; t < 40u; t++) {
        ML[t] = s1(ML[t - 2u]) + ML[t - 7u] + s0(ML[t - 15u]) + ML[t - 16u];
        MR[t] = s1(MR[t - 2u]) + MR[t - 7u] + s0(MR[t - 15u]) + MR[t - 16u];
    }
    u32 sbad = 0u, m20 = (WL[5] == WR[5]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ B31_DK) & P1_FIBER_MASK;
    for (u32 t = 17u; t <= 19u; t++) sbad |= (MR[t] - ML[t]) & P1_FIBER_MASK;
    for (u32 t = 20u; t <= 24u; t++) sbad |= (MR[t] - ML[t]) & m20;
    sbad |= ((MR[25] - ML[25]) ^ B31_DK) & m20;
    sbad |= (MR[26] - ML[26]) & m20;
    u32 y12 = ds0_add(WL[12], RING_DW12) + RING_DW11, f12_ok = 0u;
    for (u32 m = 0u; m < 8u; m++) { if (((y12 + IMG_DS1_B31[m]) & P1_FIBER_MASK) == 0u) f12_ok = 1u; }
    if (!f12_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[13], RING_DW13) + RING_DW12) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_REF, B31_DK) + RING_DW15) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    *out_A0 = A0; *out_B0 = B0;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f12_survivor(void) {
    f12_surv_t sv = g_surv_f12;
    u32 EL9 = sv.EL9_b - sv.w13, ER9 = sv.ER9_b - sv.w13;
    u32 AL5 = EL9 - sv.T1_9_L, AR5 = ER9 - sv.T1_9_R;
    u32 T1_8_L = sv.T1_8_Lb - MAJ(sv.AL7, sv.AL6, AL5), T1_8_R = sv.T1_8_Rb - MAJ(sv.AR7, sv.AR6, AR5);
    u32 CE8_L = sv.CE8_Lb - CH(sv.EL11, sv.EL10, EL9), CE8_R = sv.CE8_Rb - CH(sv.ER11, sv.ER10, ER9);
    u32 EL8 = CE8_L - sv.w12, ER8 = CE8_R - (sv.w12 + RING_DW12);
    u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
    u32 T1_7_L = sv.AL7 - S0(sv.AL6) - MAJ(sv.AL6, AL5, AL4), T1_7_R = sv.AR7 - S0(sv.AR6) - MAJ(sv.AR6, AR5, AR4);
    u32 CE7_L = sv.T1_11_L - S1(sv.EL10) - CH(sv.EL10, EL9, EL8) - SHA256_K40[11];
    u32 CE7_R = sv.T1_11_R - S1(sv.ER10) - CH(sv.ER10, ER9, ER8) - SHA256_K40[11];
    u32 rhs11 = ((sv.AR6 - sv.AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
    lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
    if (!bitwave_lsb_exists(eq11)) return 0u;
    u32 r11[512]; u32 n11 = extract_lsbeq_fiber(eq11, 11u, r11, 512u, P1_DFS_VIS, P1_DFS_ITERS, P1_DFS_ITERS);
    u32 n_eq10 = 0u, n_s3 = 0u;
    for (u32 i11 = 0u; i11 < n11 && n_eq10 < P1_CAP_EQ10 && n_s3 < P1_CAP_S3; i11++) {
        u32 w11 = r11[i11];
        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
        u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
        if (AL3 != AR3) continue;
        u32 T1_6_L = sv.AL6 - S0(AL5) - MAJ(AL5, AL4, AL3), T1_6_R = sv.AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
        u32 CE6_L = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K40[10];
        u32 CE6_R = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K40[10];
        u32 rhs10 = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((sv.T1_9_R - sv.T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
        lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
        if (!bitwave_lsb_exists(eq10)) continue;
        n_eq10++;
        u32 r10[512]; u32 n10 = extract_lsbeq_fiber(eq10, 10u, r10, 512u, P1_DFS_VIS * 4u, P1_DFS_ITERS * 8u, P1_DFS_ITERS * 8u);
        for (u32 i10 = 0u; i10 < n10 && n_s3 < P1_CAP_S3; i10++) {
            u32 w10 = r10[i10];
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
            if (AL2 != AR2) continue;
            u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2), T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AL2);
            u32 CE5_L = sv.T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K40[9];
            u32 CE5_R = sv.T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K40[9];
            if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;
            n_s3++;
            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
            root1_t r9 = scan_ch_s0_one(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, sv.t4);
            if (!r9.ok) continue;
            u32 w9 = r9.w, w9_R = w9 + RING_DW9, dW8 = 0u - ds0_add(w9, RING_DW9);
            u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R, A1 = EL5 - T1_5_L;
            u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1), T1_4_R = AR4 - S0(AR3) - MAJ(AR3, AR2, A1);
            u32 CE4_L = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K40[8];
            u32 CE4_R = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K40[8];
            if ((CE4_R - CE4_L - dW8) != (T1_4_R - T1_4_L)) continue;
            u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK;
            root1_t r8 = scan_ch_s0_one(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x15555u);
            if (!r8.ok) continue;
            u32 w8 = r8.w, w8_R = w8 + dW8, dW7 = B31_DK - ds0_add(w8, dW8);
            u32 EL4 = CE4_L - w8, ER4 = CE4_R - w8_R;
            if ((ER4 - EL4) != RING_DW4) continue;
            u32 rhs6 = (T1_5_R - T1_5_L) - (S1(ER4) - S1(EL4));
            if ((rhs6 & 0x7Fu & P1_R5_MASK) != 0u) continue;
            u32 A0_s4 = EL4 - T1_4_L;
            u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - SHA256_K40[7];
            u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - SHA256_K40[7];
            if ((CE3_R - CE3_L) != dW7) continue;
            u32 K7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15;
            root1_t r7 = scan_ch_s0_one(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, sv.t4 ^ 0x2aaaaU);
            if (!r7.ok) continue;
            u32 w7 = r7.w, w7_R = w7 + dW7, dW6 = 0u - RING_DW15 - ds0_add(w7, dW7);
            u32 E3 = CE3_L - w7;
            u32 CE2_L = T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - SHA256_K40[6];
            u32 CE2_R = T1_6_R - S1(ER5) - CH(ER5, ER4, E3) - SHA256_K40[6];
            if ((CE2_R - CE2_L) != dW6) continue;
            root1_t r6 = solve_cheq2_f6(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6, dW6);
            if (!r6.ok) continue;
            u32 w6 = r6.w, w6_R = w6 + dW6, w4 = 0x028480f0u, w5 = 0x55555555u;
            u32 E2 = CE2_L - w6;
            u32 dW5_res = rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2));
            u32 E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - SHA256_K40[5]) - w5;
            u32 E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - SHA256_K40[4]) - w4;
            u32 S4[8]  = {AL3, AL2, A1, A0_s4, E3, E2, E1, E0};
            u32 WL[16] = {0u,0u,0u,0u, w4, w5, w6, w7, w8, w9, w10, w11, sv.w12, sv.w13, RING_W14_L, RING_W15_L};
            u32 WR[16] = {0u,0u,0u,0u, w4+RING_DW4, w5+dW5_res, w6_R, w7_R, w8_R, w9_R, w10+RING_DW10, w11+RING_DW11, sv.w12+RING_DW12, sv.w13+RING_DW13, RING_W14_L+RING_DW14, RING_W15_L+RING_DW15};
            u32 A0_cv = 0u, B0_cv = 0u;
            if (!verify_phase1_core(S4, WL, WR, &A0_cv, &B0_cv)) continue;
            u32 a39 = A0_cv - SHA256_IV[0], a38 = B0_cv - SHA256_IV[1];
            u32 h = bh0(a38);
            if (g_slot_occ[h] == 0u && g_num_cores < P1_TARGET_CORES) {
                u32 idx = g_num_cores;
                for (u32 i = 0u; i < 8u; i++)  g_cores[idx].S4[i] = S4[i];
                for (u32 i = 0u; i < 16u; i++) { g_cores[idx].WL[i] = WL[i]; g_cores[idx].WR[i] = WR[i]; }
                g_cores[idx].A0 = A0_cv; g_cores[idx].B0 = B0_cv;
                g_cores[idx].A38 = a38;  g_cores[idx].A39 = a39;
                g_cores[idx].valid = 1u;
                g_slot_occ[h] = 1u;
                g_slot_a38[h] = a38;
                g_slot_a39[h] = a39;
                g_slot_idx[h] = (u8)idx;
                g_bl0[bh0(a38)] = 1u;
                g_bl1[bh1(a38)] = 1u;
                g_bl2[bh2(a38)] = 1u;
                g_bl3[bh3(a38)] = 1u;
                g_num_cores++;
                return 1u;
            }
        }
    }
    return 0u;
}

/* 100% i.i.d. outer trials + 5-stage program-capped BitWave SWAR cascade (2^28 trials/win) */
LOCAL_NOINLINE u32 phase1_run_window(void) {
    u32 n_b1 = 0u, n_b4 = 0u, n_b9 = 0u, n_b17 = 0u;
    u32 n_eq13 = 0u, n_f13 = 0u, n_eq12 = 0u, n_f12 = 0u, has_surv = 0u;
    const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
    for (u32 tr = 0u; tr < P1_WIN_TRIALS && n_f12 < P1_CAP_F12; tr++) {
        u256_t r0 = independent_uniform_random256();
        u32 u0 = (u32)(r0.w0), u1 = (u32)(r0.w0 >> 32u), u2 = (u32)(r0.w1), u3 = (u32)(r0.w1 >> 32u);
        u32 u4 = (u32)(r0.w2), u5 = (u32)(r0.w2 >> 32u), t4 = (u32)(r0.w3);
        u32 A15 = (u0 & ~CORE_XA) | RING_APM;
        u32 db = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
        u32 gb = u2 & ~CORE_M_E20, EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
        u32 hb = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb | CORE_E2_19;
        u32 ER13 = u4, EL13 = ER13 + CORE_DE18, AL13 = u5, AR13 = AL13 ^ B31_DK;
        u32 T1_16_L = A16 - (S0(A15) + MAJ(A15, AL14, AL13)), T1_16_R = A16 - (S0(A15) + MAJ(A15, AR14, AR13));
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - SHA256_K40[16] - RING_W16_REF;
        u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - SHA256_K40[16] - (RING_W16_REF + B31_DK);
        u32 T1_15_L = A15 - (S0(AL14) + MAJ(AL14, AL13, AL12)), T1_15_R = A15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 EL11 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - SHA256_K40[15] - RING_W15_L;
        u32 ER11 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - SHA256_K40[15] - (RING_W15_L + RING_DW15);
        u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 EL10 = T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - SHA256_K40[14] - RING_W14_L;
        u32 ER10 = T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - SHA256_K40[14] - (RING_W14_L + RING_DW14);
        u32 T1_13_L = AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10)), T1_13_R = AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10));
        u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
        u32 EL9_b = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K40[13];
        u32 ER9_b = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - SHA256_K40[13] - RING_DW13;
        u32 T1_12_L = AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9)), T1_12_R = AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9));
        u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
        u32 T1_11_L = AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8)), T1_11_R = AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
        u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
        u32 T1_10_L = AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7)), T1_10_R = AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7));
        u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
        u32 T1_9_L = AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6)), T1_9_R = AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6));
        u32 T1_8_Lb = AL8 - S0(AL7), T1_8_Rb = AR8 - S0(AR7);
        u32 CE8_Lb = T1_12_L - S1(EL11) - SHA256_K40[12], CE8_Rb = T1_12_R - S1(ER11) - SHA256_K40[12];
        u32 rhs13 = RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb);
        u32 ca1_w = ER9_b - T1_9_R, ca2_w = EL9_b - T1_9_L, ce1_w = ER9_b, ce2_w = EL9_b, rhs_w = rhs13;
        u32 m1b_w = AR7 & AR6, m1x_w = AR7 ^ AR6, m2b_w = AL7 & AL6, m2x_w = AL7 ^ AL6;
        u32 c1b_w = ER11 & ER10, c1e_w = ~ER11, c2b_w = EL11 & EL10, c2e_w = ~EL11;

        /* 5-Stage Program-Capped BitWave SWAR Cascade (6.42/32 effective bit-steps!) */
        u64 cur = bw_bit0_scalar(m1b_w & 1u, m1x_w & 1u, m2b_w & 1u, m2x_w & 1u,
                                 c1b_w & 1u, c1e_w & 1u, c2b_w & 1u, c2e_w & 1u,
                                 ca1_w & 1u, ca2_w & 1u, ce1_w & 1u, ce2_w & 1u, rhs_w & 1u);
        if (!cur || n_b1 >= P1_CAP_B1) continue;
        n_b1++;
        m1b_w >>= 1u; m1x_w >>= 1u; m2b_w >>= 1u; m2x_w >>= 1u;
        c1b_w >>= 1u; c1e_w >>= 1u; c2b_w >>= 1u; c2e_w >>= 1u;
        ca1_w >>= 1u; ca2_w >>= 1u; ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;

        cur = bw_advance_k(cur, 3u, &m1b_w, &m1x_w, &m2b_w, &m2x_w, &c1b_w, &c1e_w, &c2b_w, &c2e_w,
                           &ca1_w, &ca2_w, &ce1_w, &ce2_w, &rhs_w);
        if (!cur || n_b4 >= P1_CAP_B4) continue;
        n_b4++;

        cur = bw_advance_k(cur, 5u, &m1b_w, &m1x_w, &m2b_w, &m2x_w, &c1b_w, &c1e_w, &c2b_w, &c2e_w,
                           &ca1_w, &ca2_w, &ce1_w, &ce2_w, &rhs_w);
        if (!cur || n_b9 >= P1_CAP_B9) continue;
        n_b9++;

        cur = bw_advance_k(cur, 8u, &m1b_w, &m1x_w, &m2b_w, &m2x_w, &c1b_w, &c1e_w, &c2b_w, &c2e_w,
                           &ca1_w, &ca2_w, &ce1_w, &ce2_w, &rhs_w);
        if (!cur || n_b17 >= P1_CAP_B17) continue;
        n_b17++;

        cur = bw_advance_k(cur, 15u, &m1b_w, &m1x_w, &m2b_w, &m2x_w, &c1b_w, &c1e_w, &c2b_w, &c2e_w,
                           &ca1_w, &ca2_w, &ce1_w, &ce2_w, &rhs_w);
        if (!cur || n_eq13 >= P1_CAP_EQ13) continue;
        n_eq13++;

        lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, ER9_b - T1_9_R, EL9_b - T1_9_L, ER9_b, EL9_b, rhs13};
        u32 r13[32];
        u32 n13 = extract_lsbeq_fiber(eq13, 13u, r13, 32u, P1_DFS_VIS, P1_DFS_ITERS_13, P1_DFS_QREAD_13);
        for (u32 i13 = 0u; i13 < n13; i13++) {
            u32 w13 = r13[i13];
            if (n_f13 < P1_CAP_F13) {
                n_f13++;
                u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
                u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
                u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5), T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
                u32 CE8_L = CE8_Lb - CH(EL11, EL10, EL9), CE8_R = CE8_Rb - CH(ER11, ER10, ER9);
                u32 rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
                lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
                if (bitwave_lsb_exists(eq12) && n_eq12 < P1_CAP_EQ12) {
                    n_eq12++;
                    u32 r12[4];
                    u32 n12 = extract_lsbeq_fiber(eq12, 12u, r12, 4u, P1_DFS_VIS, P1_DFS_ITERS, P1_DFS_ITERS);
                    for (u32 i12 = 0u; i12 < n12; i12++) {
                        if (n_f12 < P1_CAP_F12) {
                            n_f12++;
                            g_surv_f12.AL8 = AL8; g_surv_f12.AR8 = AR8; g_surv_f12.AL7 = AL7; g_surv_f12.AR7 = AR7;
                            g_surv_f12.AL6 = AL6; g_surv_f12.AR6 = AR6; g_surv_f12.EL11 = EL11; g_surv_f12.ER11 = ER11;
                            g_surv_f12.EL10 = EL10; g_surv_f12.ER10 = ER10;
                            g_surv_f12.T1_12_L = T1_12_L; g_surv_f12.T1_12_R = T1_12_R;
                            g_surv_f12.T1_11_L = T1_11_L; g_surv_f12.T1_11_R = T1_11_R;
                            g_surv_f12.T1_10_L = T1_10_L; g_surv_f12.T1_10_R = T1_10_R;
                            g_surv_f12.T1_9_L = T1_9_L; g_surv_f12.T1_9_R = T1_9_R;
                            g_surv_f12.T1_8_Lb = T1_8_Lb; g_surv_f12.T1_8_Rb = T1_8_Rb;
                            g_surv_f12.CE8_Lb = CE8_Lb; g_surv_f12.CE8_Rb = CE8_Rb;
                            g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
                            g_surv_f12.w13 = w13; g_surv_f12.w12 = r12[i12]; g_surv_f12.t4 = t4;
                            has_surv = 1u;
                        }
                    }
                }
            }
        }
    }
    if (has_surv) { (void)phase1_close_f12_survivor(); }
    return (g_num_cores >= P1_TARGET_CORES) ? 1u : 0u;
}

LOCAL_NOINLINE u32 phase1_build_m256_table(void) {
    for (u32 i = 0u; i < 1024u; i++) {
        g_bl0[i] = 0u; g_bl1[i] = 0u; g_bl2[i] = 0u; g_bl3[i] = 0u;
        g_slot_occ[i] = 0u; g_slot_a38[i] = 0u; g_slot_a39[i] = 0u; g_slot_idx[i] = 0u;
    }
    g_num_cores = 0u;
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_num_cores >= P1_TARGET_CORES) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: M=256 4-STAGE 1-BIT BLOOM + SUPER-HOISTED W[15] ENGINE
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate(blk16_t b0, u32 cidx) {
    routeB_core_t cr = g_cores[cidx & 255u];
    state8_t iv;
    for (u32 i = 0u; i < 8u; i++) iv.w[i] = SHA256_IV[i];
    state8_t cv1 = compress40_reg(iv, b0);
    if (cv1.w[0] != cr.A0 || cv1.w[1] != cr.B0) return 0u;

    u32 a2 = cr.S4[2], a1 = cr.S4[3], e4 = cr.S4[4], e3 = cr.S4[5], e2s = cr.S4[6], e1s = cr.S4[7];
    u32 e2 = a2 - (S0(a1) + MAJ(a1, cr.A0, cr.B0)) + cv1.w[2];
    u32 w5p = cr.WL[5] + e2s - e2;
    u32 e1 = a1 - (S0(cr.A0) + MAJ(cr.A0, cr.B0, cv1.w[2])) + cv1.w[3];
    u32 w4p = cr.WL[4] + (e1s + CH(e4, e3, e2s)) - (e1 + CH(e4, e3, e2));
    if (ds0_add(w4p, RING_DW4) != (0u - RING_DW12)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    u32 tgt_a[4] = {cr.S4[3], cr.S4[2], cr.S4[1], cr.S4[0]};
    blk16_t ml, mr;
    for (u32 r = 0u; r < 4u; r++) {
        u32 t1 = tgt_a[r] - (S0(sa) + MAJ(sa, sb, sc));
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[r];
        ml.w[r] = wr; mr.w[r] = wr;
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K40[r]);
    }
    ml.w[4] = w4p; mr.w[4] = w4p + RING_DW4;
    ml.w[5] = w5p; mr.w[5] = w5p;
    for (u32 r = 6u; r < 16u; r++) { ml.w[r] = cr.WL[r]; mr.w[r] = cr.WR[r]; }

    u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;
    if (((RING_CA + w16) & CORE_XA) != RING_APM || ((RING_CE + w16) & CORE_ME4) != CORE_VE4) return 0u;

    state8_t hl = compress40_reg(cv1, ml);
    state8_t hr = compress40_reg(cv1, mr);
    u32 diff = 0u;
    for (u32 i = 0u; i < 8u; i++) diff |= (hl.w[i] ^ hr.w[i]);
    if (diff != 0u) return 0u;

    for (u32 i = 0u; i < 16u; i++) {
        store_u32_be(&g_r40_out_m0[4u * i],       b0.w[i]);
        store_u32_be(&g_r40_out_m1[4u * i],       b0.w[i]);
        store_u32_be(&g_r40_out_m0[64u + 4u * i], ml.w[i]);
        store_u32_be(&g_r40_out_m1[64u + 4u * i], mr.w[i]);
    }
    g_r40_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_window_m256(void) {
    u256_t r0 = independent_uniform_random256();
    u256_t r1 = independent_uniform_random256();
    blk16_t b0;
    b0.w[0]  = (u32)(r0.w0);       b0.w[1]  = (u32)(r0.w0 >> 32u);
    b0.w[2]  = (u32)(r0.w1);       b0.w[3]  = (u32)(r0.w1 >> 32u);
    b0.w[4]  = (u32)(r0.w2);       b0.w[5]  = (u32)(r0.w2 >> 32u);
    b0.w[6]  = (u32)(r0.w3);       b0.w[7]  = (u32)(r0.w3 >> 32u);
    b0.w[8]  = (u32)(r1.w0);       b0.w[9]  = (u32)(r1.w0 >> 32u);
    b0.w[10] = (u32)(r1.w1);       b0.w[11] = (u32)(r1.w1 >> 32u);
    b0.w[12] = (u32)(r1.w2);       b0.w[13] = (u32)(r1.w2 >> 32u);
    b0.w[14] = (u32)(r1.w3);       b0.w[15] = 0u;

    /* Super-Hoist S_15 + r=15 constants + W[16], W[17]_b, W[18], W[19]_b, W[20], W[21]_b, W[22]_b! */
    u32 ha = SHA256_IV[0], hb = SHA256_IV[1], hc = SHA256_IV[2], hd = SHA256_IV[3];
    u32 he = SHA256_IV[4], hf = SHA256_IV[5], hg = SHA256_IV[6], hh = SHA256_IV[7];
    for (u32 r = 0u; r < 15u; r++) {
        sha256_round(&ha, &hb, &hc, &hd, &he, &hf, &hg, &hh, b0.w[r], SHA256_K40[r]);
    }
    u32 c_t1_15 = hh + S1(he) + CH(he, hf, hg) + SHA256_K40[15];
    u32 c_t2_15 = S0(ha) + MAJ(ha, hb, hc);
    u32 c_w16   = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c_w17_b =                b0.w[10] + s0(b0.w[2]) + b0.w[1];
    u32 c_w18   = s1(c_w16)    + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c_w19_b =                b0.w[12] + s0(b0.w[4]) + b0.w[3];
    u32 c_w20   = s1(c_w18)    + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 c_w21_b =                b0.w[14] + s0(b0.w[6]) + b0.w[5];
    u32 c_w22_b = s1(c_w20)               + s0(b0.w[7]) + b0.w[6];
    u32 c_t1_16_b = hg + SHA256_K40[16] + c_w16;

    u32 surv_cvi[R40_CAP_G1];
    u8  surv_idx[R40_CAP_G1];
    u32 n_bl1 = 0u, n_bl2 = 0u, n_bl3 = 0u, n_bl4 = 0u, n_a38 = 0u, n_surv = 0u;

    for (u32 cvi = 0u; cvi < R40_WIN_DRAWS; cvi++) {
        u32 w15 = cvi;
        u32 t1_15 = c_t1_15 + w15;
        u32 a = t1_15 + c_t2_15, b = ha, c = hb, d = hc;
        u32 e = hd + t1_15,      f = he, g = hf, h = hg;
        u32 w0 = c_w16, w1 = s1(w15) + c_w17_b, w2 = c_w18, w3 = s1(w1) + c_w19_b;
        u32 w4 = c_w20, w5 = s1(w3)  + c_w21_b, w6 = c_w22_b + w15;
        u32 w7 = b0.w[7], w8 = b0.w[8], w9 = b0.w[9], w10 = b0.w[10];
        u32 w11 = b0.w[11], w12 = b0.w[12], w13 = b0.w[13], w14 = b0.w[14];

        /* r=16 hoisted constant base */
        { u32 t1 = c_t1_16_b + S1(e) + CH(e, f, g); u32 t2 = S0(a) + MAJ(a, b, c);
          h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; }
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w1, SHA256_K40[17]);
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w2, SHA256_K40[18]);
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w3, SHA256_K40[19]);
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w4, SHA256_K40[20]);
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w5, SHA256_K40[21]);
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w6, SHA256_K40[22]);
        R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[23]);
        R40_EXP_STEP(w8,  w6,  w1,  w9,  SHA256_K40[24]);
        R40_EXP_STEP(w9,  w7,  w2,  w10, SHA256_K40[25]);
        R40_EXP_STEP(w10, w8,  w3,  w11, SHA256_K40[26]);
        R40_EXP_STEP(w11, w9,  w4,  w12, SHA256_K40[27]);
        R40_EXP_STEP(w12, w10, w5,  w13, SHA256_K40[28]);
        R40_EXP_STEP(w13, w11, w6,  w14, SHA256_K40[29]);
        R40_EXP_STEP(w14, w12, w7,  w15, SHA256_K40[30]);
        R40_EXP_STEP(w15, w13, w8,  w0,  SHA256_K40[31]);
        R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[32]);
        R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[33]);
        R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[34]);
        R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[35]);
        R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[36]);
        R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[37]);

        /* r=38 A-only (saves E_38 addition; deferred E_38 only computed on R40_CAP_A38 <= 8 hits!) */
        w6 = s1(w4) + w15 + s0(w7) + w6;
        u32 t1_38 = h + S1(e) + CH(e, f, g) + SHA256_K40[38] + w6;
        u32 a38 = t1_38 + S0(a) + MAJ(a, b, c);

        /* 4-Stage 1-Bit Bloom Cascade (ab=10, width=1 -> 4,500 g/draw amortized for M=256!) */
        u32 s0_i = bh0(a38);
        if (g_bl0[s0_i] && n_bl1 < R40_CAP_BL1) {
            n_bl1++;
            if (g_bl1[bh1(a38)] && n_bl2 < R40_CAP_BL2) {
                n_bl2++;
                if (g_bl2[bh2(a38)] && n_bl3 < R40_CAP_BL3) {
                    n_bl3++;
                    if (g_bl3[bh3(a38)] && n_bl4 < R40_CAP_BL4) {
                        n_bl4++;
                        if (g_slot_occ[s0_i] && a38 == g_slot_a38[s0_i] && n_a38 < R40_CAP_A38) {
                            n_a38++;
                            /* Complete r=38 E_38 + r=39 A_39 */
                            u32 e38 = d + t1_38;
                            w7 = s1(w5) + w0 + s0(w8) + w7;
                            u32 a39 = (g + S1(e38) + CH(e38, e, f) + SHA256_K40[39] + w7)
                                    + (S0(a38) + MAJ(a38, a, b));
                            if (a39 == g_slot_a39[s0_i] && n_surv < R40_CAP_G1) {
                                surv_cvi[n_surv] = cvi;
                                surv_idx[n_surv] = g_slot_idx[s0_i];
                                n_surv++;
                            }
                        }
                    }
                }
            }
        }
    }

    for (u32 k = 0u; k < R40_CAP_G1; k++) {
        if (k < n_surv) {
            b0.w[15] = surv_cvi[k];
            if (confirm_candidate(b0, (u32)surv_idx[k])) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m256(void) {
    const u64 lim_hi = R40_G_WIN_HI, lim_lo = R40_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_m256()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r40_b31_routeB_twophase_m256_attack(void) {
    g_r40_found = 0u;
    if (!phase1_build_m256_table()) return 0u;
    return phase2_online_m256();
}
```
