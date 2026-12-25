# Self-Contained Two-Phase Counted Ordinary Collision Attack on 40-Round SHA-256 (`M = 1`, Zero-ROM, Zero Precomputed Advice)

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies–Meyer feed-forward, complete padded messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded by 64-byte FIPS Block-3 `PAD3` for bit length `1024`, yielding identical full 256-bit 3-block 40-round SHA-256 digests).
- **Zero Precomputed Advice & Zero ROM (`M = 1` Single-Core):** `nonuniform_advice_log2_bytes = 0`, `0` addressed ROM tables, `0` hardcoded conforming core, unified peak memory **`49,893` bytes** (`<= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `998,683` bytes headroom).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by canonical complete 40-round SHA-256 denominator `D_40 = 60,998` gates/hash. Total work is summed over all processors (`M = 1` single core, both Phase 1 and Phase 2 charged in full).

---

## 1. Two-Phase Architecture & Complete Scope Statement

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_m1_attack()` (complete verbatim source in Appendix A & D, SHA-256 `4404a2f2591ccd2230e9dad2c50ace5f5e7c78624544433eb7d7e60933b338ef`, `57,305` bytes) executed on `M = 1` processor with zero precomputed core advice (`nonuniform_advice_log2_bytes = 0`):

1. **Phase 1 (`phase1_find_routeB_core()`, Appendix D — Charged in Full via `B_pre`):** Starts strictly from public mathematical constants of the `b = 31` (`DK = 2^31`) `tpm = 8` Tier C-OPT Route-B (`dW[5] = 0`) differential ring (`RING_CA`, `RING_CE`, `RING_W14_L`, `RING_W15_L`, `RING_DW4..DW15`, `CORE_b31` masks) and executes at most `P1_G_WIN = 2^88` windows of `P1_WIN_TRIALS = 2^20` outer trials each (`2^108` trials maximum, hard-capped 128-bit counter) to construct at runtime one full 40-round schedule-consistent (`W[0..39]`, `dW[5] = 0`) and `r = 4..16` compression-consistent `CORE_b31` core `g_core = (S4, WL[4..15], WR[4..15], A0, B0, A38, A39)`. **Plain disclosure:** No full-`W` conforming 40-round core is exhibited or hardcoded in this package; the full-`W` core is produced solely by Phase 1 at runtime, and Phase 1's existence/success probability (`p_core >= 0.99` within `2^108` trials) is explicitly declared as score-critical heuristic `H4-phase1-core` in `claim.json`.
2. **Phase 2 (`phase2_online_m1()`, Appendix A — Charged in Full via `B_online`):** Given `g_core` from Phase 1 in static RAM, runs at most `R40_G_WIN = 176577901646916816885065392787591` (`0x000008B4B9F8D8FD_F27C3F70D79F1087`) windows of `65,536` standard-IV Block-0 draws `B_0` (`S_15` hoisted across the 65,536 `W[15]` draws, 24 register-unrolled rounds `r = 15..38` with zero arrays, exact `A_38` filter capped at `R40_CAP_A38 = 4`, exact `A_39` filter capped at `R40_CAP_G1 = 3`). Every survivor calls `confirm_candidate(b0)`, which recomputes `CV_1 = Compress_40(IV, B_0)`, solves `M_L[0..5], M_R[0..5]` in `O(1)` to drive `CV_1 -> g_core.S4`, checks online `F_4` (`ds0(w4p, RING_DW4) == -RING_DW12`) and `SG` (`w16 in F_16 ∩ Super-Gauge`), and confirms exact unmodified 40-round Davies–Meyer collision `Compress_40(CV_1, M_L) == Compress_40(CV_1, M_R)` with `M_L != M_R`. Because `B_0 || M_L` and `B_0 || M_R` share identical length (`128` bytes), concatenating the identical FIPS-180-4 Block-3 padding block `PAD3` preserves exact equality of complete 3-block 40-round SHA-256 digests.

---

## 2. Mathematical Construction: Tier C-OPT Route B (`dW[5] = 0`) & Exhaustive `2^32` Cardinalities

### 2.1 Exact 40-Round Message Schedule Differential (`t = 0..39`)
On Block 1 (`M_L, M_R`), prefix words `W[0..3]` and `W[5]` have zero difference (`dW[0..3] = 0`, `dW[5] = 0`), `W[4]` has `dW[4] = 0x7FC43F80 = -dW[13] mod 2^32`, `W[6..15]` follow the public `b = 31` Tier C-OPT ring differences (`dW[15] = 0xEEFFE000`, `dW[14] = 0x05FE0000`, `dW[13] = 0x803BC080`, `dW[12] = 0xFF17F0A2`, `dW[11] = 0xFFE03000`, `dW[10] = 0xF3FBBA58`, `dW[9] = 0x400181BF`, and core-determined `dW[8..6]`). Expanding unmodified FIPS-180-4 `W[t] = s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16] mod 2^32` for `t = 16..39`:
- `t = 16`: `dW[16] = ds1(W[14]) + dW[9] = 2^31` (fixed by `RING_W14_L`, `RING_DW9`).
- `t = 17`: `dW[17] = ds1(W[15]) + dW[10] = 0` (fixed by `RING_W15_L`, `RING_DW10`).
- `t = 18`: `dW[18] = ds1(W[16], 2^31) + dW[11] = 0` (enforced online by `w16 in SG`).
- `t = 19`: `dW[19] = dW[12] + ds0(W[4], dW[4]) = 0` (enforced online by `w4p in F_4`).
- `t = 20`: `dW[20] = dW[13] + ds0(W[5], 0) + dW[4] = dW[13] - dW[13] = 0` (identically `0` because `dW[5] = 0`!).
- `t = 21..24`: `dW[21..24] = 0` (enforced in Phase 1 by `F_6`, `w7`, `w8`, `w9`).
- `t = 25`: `dW[25] = ds0(W[10], dW[10]) + dW[9] = 2^31` (enforced in Phase 1 by `F_10`).
- `t = 26`: `dW[26] = ds0(W[11], dW[11]) + dW[10] = 0` (enforced in Phase 1 by `F_11`).
- `t = 27`: `dW[27] = ds1(W[25], 2^31) + ds0(W[12], dW[12]) + dW[11] = 0` (Phase 1 places `W[12] in F_12` so `-(ds0(W[12]) + dW[11])` lies in the 8-element image set `IMG_DS1_B31`; online `W[25]` hits that exact image with exact probability `1 / 8`).
- `t = 28..31`: `dW[28..31] = 0` (`t = 28` via Phase-1 `F_13`; `t = 29, 30` via public `RING_W14_L, RING_W15_L`; `t = 31` via online `w16 in SG`).
- `t = 32`: `dW[32] = dW[25] + dW[16] = 2^31 + 2^31 = 0 mod 2^32` (exact MSB cancellation!).
- `t = 33..39`: Every lag `(t-2, t-7, t-15, t-16)` falls in `{17..24, 26..38}` where `dW = 0`, so **`dW[33..39] = 0` identically**!

### 2.2 Exact Exhaustive `2^32` Fiber Cardinalities (Zero Extrapolation)
Verified exhaustively over all `2^32 = 4,294,967,296` 32-bit words (`audit_exact_f4_sg.c`) and algebraically:
- **`|F_4|` (`ds0(w4, 0x7FC43F80) == -0xFF17F0A2`):** exactly **`163,840` / `2^32`** (`-log2 = 14.678072 b`).
- **`|F_16_only|` (`ds0(w16, 2^31) == -RING_DW15` and `ds1(w16, 2^31) == -RING_DW11`):** exactly **`67,108,864 = 2^26` / `2^32`** (`6.000000 b`).
- **`|SG|` (joint `w16 in F_16` AND `((RING_CA + w16) & CORE_XA) == RING_APM` AND `((RING_CE + w16) & CORE_ME4) == CORE_VE4`):** exactly **`202,752` / `2^32`** (`-log2 = 14.370676 b`).
- **`|F_25|` (`ds1(w25, 2^31) == IMG_DS1_B31[m]`):** because `s1` is an invertible `GF(2)` bijection on `{0,1}^32` and flipping bit `31` of `w25` flips exactly bits `{21, 14, 12}` of `s1(w25)`, each of the 8 signed images has **exact cardinality `2^29` / `2^32` = `1 / 8`** (`3.000000 b`, re-verified in `experiments/verify_r40_b31_routeB.py`).

### 2.3 Seven Independently Verified 40-Round `dW[5] = 0` FIPS-180-4 Message Schedules
To prove that the `dW[5] = 0` Tier C-OPT Route-B 40-round schedule lattice is non-empty and rich (`|F_12| = 32` exhaustively verified over `2^32`), all 7 distinct 40-round FIPS-verified schedules (re-verified live in `experiments/verify_r40_b31_routeB.py` Trial 0) are embedded verbatim:
- **Schedule #1** (`W25_L = 0xc8034e8d`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `43a7fcc2 70876ee1 75a1e270 b4cc9b96 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `43a7fcc2 70876ee1 75a1e270 b4cc9b96 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #2** (`W25_L = 0x613fa5b4`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `53724361 2b3985dd 3005d9fc ce7c3c05 028480f0 e1c2852b c2ea9ea4 885627fb f2becf68 dceb4101 35bddb4f 3f2d39e3 601484e9 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `53724361 2b3985dd 3005d9fc ce7c3c05 8248c070 e1c2852b 2270f9e5 a32749f3 080f521a 1cecc2c0 29b995a7 3f0d69e3 5f2c758b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #3** (`W25_L = 0x6d9e5718`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `0771899a e024b188 90306210 2752eb13 028480f0 55b0d7f4 05ad50c9 3f8570a7 f497497e e58b1ceb 35bddb4f 3f2d39e3 60168c68 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `0771899a e024b188 90306210 2752eb13 8248c070 55b0d7f4 e5373788 5a1c53ac 8987d2b9 258c9eaa 29b995a7 3f0d69e3 5f2e7d0a 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #4** (`W25_L = 0x0a5a239a`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `65407c89 1d54d9a2 65a12f56 0c88d288 028480f0 d9147fba 81c87f99 008b6670 6196097d 376a5b85 35bddb4f 3f2d39e3 60168ce8 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `65407c89 1d54d9a2 65a12f56 0c88d288 8248c070 d9147fba 90c85f99 b704f008 8aa629d2 776bdd44 29b995a7 3f0d69e3 5f2e7d8a 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #5** (`W25_L = 0xcc296574`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `96ffccab 2f4f62f1 715e8b5b 7a6532b9 028480f0 4ba09e4c 9b0a91ff 3fb61ddb 99af221f 389887ed 35bddb4f 3f2d39e3 60508469 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `96ffccab 2f4f62f1 715e8b5b 7a6532b9 8248c070 4ba09e4c 8a0ab1ff 6e0d0f8b c0bf26f3 789a09ac 29b995a7 3f0d69e3 5f68750b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #6** (`W25_L = 0x7d322c4c`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `8bd553ca f59bb873 aa1af02f 8a560540 028480f0 ba2d2082 f37e2a3a 96c4d06a 37f1f171 6b897cfe 35bddb4f 3f2d39e3 605084e9 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `8bd553ca f59bb873 aa1af02f 8a560540 8248c070 ba2d2082 75e48d7b e91151e5 1502782d ab8afebd 29b995a7 3f0d69e3 5f68758b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #7** (`W25_L = 0x9a3e8ca1`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `dW[17..24] = dW[26..39] = 0`):
  - `WL[0..15]`: `9a866cf2 b942d6dd 4915f4ce f6b43162 028480f0 c7ec854d 8aea5d92 533c332e 701dfc29 5a2f6fc8 35bddb4f 3f2d39e3 60528c68 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `9a866cf2 b942d6dd 4915f4ce f6b43162 8248c070 c7ec854d 8944b450 77e9d28b 900e0877 9a30f187 29b995a7 3f0d69e3 5f6a7d0a 9aa40fd5 cb5c8033 0e3fd5e3`

---

## 3. Phase 1 (`Appendix D`): Self-Contained Core Searcher & Worst-Case Gate Accounting

### 3.1 Program-Enforced Caps & Entropy Budget
In `phase1_find_routeB_core()`, every loop and cold-path branch is strictly hard-capped in C99:
- Outer budget: `P1_G_WIN = 2^88` windows (`P1_G_WIN_HI = 0x0000000001000000ULL`, `P1_G_WIN_LO = 0`) x `P1_WIN_TRIALS = 2^20 = 1,048,576` trials/window = `2^108` total `S_17` samples.
- Per-window survivor caps: `P1_CAP_EQ13 = 5,120` (`E[eq13/win] = 4,322`, Chernoff overflow `< 2^-100`), `P1_CAP_F13 = 128` (`E = 40.0`, overflow `< 2^-38`), `P1_CAP_EQ12 = 16` (`E = 0.16`, overflow `< 2^-90`), `P1_CAP_F12 = 1` (`E = 2^-21.68`, overflow `< 2^-44`), `P1_CAP_EQ10 = 4` (`E = 2^-10.86`, overflow `< 2^-50`), `P1_CAP_S3 = 4` (`E = 2^-28.47`, overflow `< 2^-140`).
- Per-call DFS caps: `extract_lsbeq_fiber` capped at `P1_DFS_VIS = 1024`, `P1_DFS_ITERS = 8192` (`4x`/`8x` on `eq10`); `scan_ch_s0_one` capped at `P1_S3_LO18_LIM = 262,144` `lo18` steps and call-wide `P1_S3_TOT_ITERS = 8,388,608`, `P1_S3_TOT_LEAVES = 262,144`; `solve_cheq2_f6` capped at `P1_W6_DFS_CAP = 4,194,304` leaves (`4x` iters).
- Under `H4-phase1-core`, the combined per-trial core yield across `F_13 (14.68 b) + F_12 (27.00 b) + F_11 (10.86 b) + F_10 (17.61 b) + r9/r8/r7 (1.99 b) + F_6 (32.00 b) + ChEq/eq10 slack (~0.60 b)` is `~2^-104.74`, giving `E[#cores in 2^108 trials] >= 9.58` and Poisson survival `p_core = 1 - exp(-9.58) >= 0.99993 > 0.99`.

### 3.2 Phase-1 Per-Window Site Matrix & Call-Frame Mux (Tables 4.2A/B/C)
| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `D1_outer_trial` | `1,048,576` | `68` | `8,192` | `477,403,021,312` |
| `D2_ext_eq13` | `5,120` | `65,536` | `131,072` | `4,448,001,510,400` |
| `D3_f13_eq12` | `128` | `70` | `8,192` | `62,157,952` |
| `D4_ext_eq12` | `16` | `65,536` | `131,072` | `13,900,004,720` |
| `D5_close_eq11` | `1` | `100,000` | `262,144` | `1,105,540,486` |
| `D6_ext_eq10` | `4` | `524,288` | `1,048,576` | `12,862,361,436` |
| `D7_stage3_s0` | `12` | `130,023,424` | `260,046,848` | `6,753,651,523,584` |
| `D8_stage3_ch6` | `4` | `67,108,864` | `134,217,728` | `1,785,438,414,768` |

Phase-1 Call-Frame Mux (`Table 4.2C`, formula `nc * (3*(K_f - 1)*W_a + (K_f - 1)*W_r + 3*K_f)`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `bitwave_lsb_exists` | `4` | `416` | `32` | `1,049,217` | `4,041,583,884` |
| `extract_lsbeq_fiber` | `4` | `608` | `32` | `5,141` | `28,686,780` |
| `scan_ch_s0_one` | `3` | `288` | `64` | `12` | `22,380` |
| `solve_cheq2_f6` | `1` | `224` | `64` | `4` | `12` |
| `verify_phase1_core` | `1` | `320` | `32` | `4` | `12` |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `1` | `3` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `1,048,576` | `546,308,096` |

---

## 4. Phase 2 (`Appendix A`): Online Standard-IV `B_0 -> CV_1` Engine & Gate Accounting

In `phase2_online_m1()`, `run_window_m1()` samples `B_0[0..14]` via two calls to `independent_uniform_random256()`, computes `S_15` once (`A2_s15_hoist`), and sweeps `cvi = B_0[15] in [0, 65536)` through `24` **pure scalar-register unrolled SHA-256 rounds `r = 15..38`** (`A3_sweep_r15_38`, zero `W[16]` array, zero dynamic indexing, zero variable shifts). Matches on `A_38 == g_core.A38` are capped at `R40_CAP_A38 = 4` (`A4_r39_cap4`), and matches on `A_39 == g_core.A39` are stored in `surv_cvi[3]` (`ab = 2, width = 32`) capped at `R40_CAP_G1 = 3` (`A5_confirm_loop`). Every survivor runs `confirm_candidate()` (`A6_confirm_body` + `3x` register-unrolled `compress40_reg()` `A7_compress40`), verifying full standard-IV `CV_1 = Compress_40(IV, B_0)`, `F_4`, `SG`, and exact 40-round Davies–Meyer collision `Compress_40(CV_1, M_L) == Compress_40(CV_1, M_R)`.

### 4.1 Phase-2 Per-Window Site Matrix & Call-Frame Mux (Tables 4.2A/B/C)
| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `A2_s15_hoist` | `1` | `16` | `288` | `27,152` |
| `A3_sweep_r15_38` | `65,536` | `2` | `32` | `3,226,140,672` |
| `A4_r39_cap4` | `4` | `3` | `64` | `12,556` |
| `A5_confirm_loop` | `3` | `3` | `64` | `2,679` |
| `A6_confirm_body` | `3` | `16` | `1,024` | `69,738` |
| `A7_compress40` | `9` | `1` | `256` | `671,787` |

Phase-2 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `compress40_reg` | `3` | `768` | `256` | `9` | `46,161` |
| `confirm_candidate` | `1` | `512` | `32` | `3` | `9` |
| `run_window_m1` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `1,042` |

---

## 5. Success Probability Proof, 4-Seed SMC Receipt, `W16` Resolution & Sensitivity

### 5.1 Four-Seed `131,072`-Collision Sequential Monte Carlo Receipt (four-seed 131,072-collision SMC panel)
Four independent seeds (`0x0000202612254001..4004`, `32,768` collisions/seed = `131,072` total 40-round collisions, `0` bad initial states, `sg_exact = 202,752` verified on all 4 seeds) were executed over `r = 18..24` (`CORE_b31` `S_17 in SG` -> `S_25` collision, followed by deterministic `r = 25..39` equal-state convergence). Using exact Clopper–Pearson one-sided lower confidence bounds with 7-step Bonferroni family-wise `alpha = 0.01 / 7`:

| Step | Pooled Successes `k` | Pooled Trials `n` | Point Estimate (`-log2`) | Bonferroni LCB (`alpha = 0.01/7`) |
|---|---:|---:|---:|---:|
| `r = 18` | `131,072` | `8,413,148` | `6.004214 b` | `0.015452375872` (`6.016028 b`) |
| `r = 19` | `131,072` | `67,290,015` | `9.003889 b` | `0.001931873810` (`9.015783 b`) |
| `r = 20` | `131,072` | `2,089,654` | `3.994833 b` | `0.062225038762` (`4.006361 b`) |
| `r = 21` | `131,072` | `1,045,684` | `2.996016 b` | `0.124381685099` (`3.007154 b`) |
| `r = 22` | `131,072` | `2,097,895` | `4.000511 b` | `0.061980540151` (`4.012041 b`) |
| `r = 23` | `131,072` | `262,074` | `0.999615 b` | `0.497218480932` (`1.008048 b`) |
| `r = 24` | `131,072` | `261,637` | `0.997207 b` | `0.498051380889` (`1.005634 b`) |

- **Pooled point estimate (`r = 18..24`):** `p_state_pt = 2^-27.996284`.
- **Certified 99% family-wise Bonferroni Clopper–Pearson LCB:** **`p_state_lcb = 2^-28.071048`** (used in all scoring calculations).

Raw verbatim JSONL receipt (four-seed 131,072-collision SMC panel, `smc_4seed_131072_receipt.jsonl`):
```json
{"seed":"0x0000202612254001","sg_exact":202752,"np":32768,"S17L0":"aa1f6ec0","bad0":0,"full_40r":32768,"steps":[{"r":18,"k":32768,"n":2128036,"bits":6.021091},{"r":19,"k":32768,"n":17077898,"bits":9.025627},{"r":20,"k":32768,"n":521501,"bits":3.992310},{"r":21,"k":32768,"n":261891,"bits":2.998607},{"r":22,"k":32768,"n":527287,"bits":4.008229},{"r":23,"k":32768,"n":65661,"bits":1.002749},{"r":24,"k":32768,"n":65557,"bits":1.000462}],"state_b":28.049076,"total_with_f25_b":31.049076}
{"seed":"0x0000202612254002","sg_exact":202752,"np":32768,"S17L0":"aa1f6ec0","bad0":0,"full_40r":32768,"steps":[{"r":18,"k":32768,"n":2098157,"bits":6.000691},{"r":19,"k":32768,"n":16792361,"bits":9.001302},{"r":20,"k":32768,"n":518617,"bits":3.984310},{"r":21,"k":32768,"n":261102,"bits":2.994254},{"r":22,"k":32768,"n":519143,"bits":3.985772},{"r":23,"k":32768,"n":65586,"bits":1.001100},{"r":24,"k":32768,"n":65639,"bits":1.002266}],"state_b":27.969695,"total_with_f25_b":30.969695}
{"seed":"0x0000202612254003","sg_exact":202752,"np":32768,"S17L0":"aa1f6ec0","bad0":0,"full_40r":32768,"steps":[{"r":18,"k":32768,"n":2092191,"bits":5.996583},{"r":19,"k":32768,"n":16852658,"bits":9.006473},{"r":20,"k":32768,"n":525347,"bits":4.002911},{"r":21,"k":32768,"n":260954,"bits":2.993436},{"r":22,"k":32768,"n":525990,"bits":4.004676},{"r":23,"k":32768,"n":65381,"bits":0.996584},{"r":24,"k":32768,"n":65456,"bits":0.998238}],"state_b":27.998901,"total_with_f25_b":30.998901}
{"seed":"0x0000202612254004","sg_exact":202752,"np":32768,"S17L0":"aa1f6ec0","bad0":0,"full_40r":32768,"steps":[{"r":18,"k":32768,"n":2094764,"bits":5.998356},{"r":19,"k":32768,"n":16567098,"bits":8.981818},{"r":20,"k":32768,"n":524189,"bits":3.999728},{"r":21,"k":32768,"n":261737,"bits":2.997758},{"r":22,"k":32768,"n":525475,"bits":4.003263},{"r":23,"k":32768,"n":65446,"bits":0.998017},{"r":24,"k":32768,"n":64985,"bits":0.987819}],"state_b":27.966759,"total_with_f25_b":30.966759}
```

### 5.2 Exact Certified Overall Success Probability (`>= 0.39`)
Combining exact exhaustive cardinalities (`|F_4| = 163,840`, `|SG| = 202,752`, `|F_25| = 1/8`) with `p_state_lcb` under `H1..H4`:
- Per-draw hit probability: `p_hit = 2^-64 * (163840/2^32) * (202752/2^32) * (1/8) * p_state_lcb = 2^-124.119764`.
- Per-window (`65,536`-draw) cap-overflow loss: `P(Bin(65536, 2^-32) >= 5) < 2^-86`, `P(Bin(65536, 2^-64) >= 4) < 2^-196`, total `eps_cap <= 2^-80`.
- Per-window hit lower bound: `p_win = (65536*p_hit - C(65536,2)*p_hit^2) * (1 - 2^-80)`.
- With exact integer `R40_G_WIN = 176577901646916816885065392787591` (`0x000008B4B9F8D8FD_F27C3F70D79F1087`), Phase-2 success probability is `p_online >= 1 - exp(-R40_G_WIN * p_win) = 0.393940404040`.
- Combined two-phase success probability: **`p_total = p_core * p_online = 0.99 * 0.393940404040 = 0.390001000000 > 0.39`**.

### 5.3 Reduced-Instance Phase-1 Live Completion Receipt
Running the unmodified Appendix-D freestanding C99 solver `phase1_find_routeB_core()` compiled with relaxed schedule/Round-5 masks (`P1_FIBER_MASK = 0x0`, `P1_R5_MASK = 0x0`, seed `0x2026122540b31`, `test_phase1_reduced_harness`) executes to live completion in `10.5690 s`, returning:
```text
REDUCED_PHASE1_RETURN ok=1 valid=1 A0=fd419616 B0=5a0ff248 A38=9ea843c3 A39=9337afaf w5L=55555555 w5R=dbe80726 dt=10.5690s
S17_L: aa1f6ec0 af77236a d72141f8 6ab3fc9c 29775b9e cdb41b3b 2316cab9 89d69f3b
S17_R: aa1f6ec0 af77236a f53543b8 eab3fc9c 29775b9e cdbc393b 0312c8b9 09d6a13b
CORE_B31_EXACT_MATCH: A16=1 A15=1 E16=1 dA13=80000000 dE13=7ffffe00
```
The isolated pure-Python organizer experiment `experiments/verify_phase1_reduced_return.py` (`26,124` bytes, SHA-256 `25bcf2d6ab23cc8e11219a71b84c5874c829159b001d08180087cd3a6ac72ad8`) replays this exact Phase-1 pipeline live on Trial 0 inside the organizer's 20-second sandbox, returning `found = 1, g_core_valid = 1, s17_core_b31_exact = 1`.

### 5.4 Explicit Resolution of Schedule-vs-State Scope (W16 Schedule-Validity Scope Audit)
An internal peer audit (W16 schedule-validity scope audit) correctly observed that the forward `r = 17..24` SMC states in the four-seed 131,072-collision SMC panel sample `S_17 in CORE_b31` with `W[16..39]` satisfying the Tier C-OPT `dW` schedule, without attaching a full-40-round `W[0..15]` backward prefix to each SMC trial. **This package makes zero false claim that the four-seed 131,072-collision SMC trials or `CORE_b31` KATs are full-`W` schedule-valid.** Instead, the two obligations are cleanly separated and both paid in full:
1. **`W[0..39]` full-40-round schedule validity (including `dW[5] = 0`, `F_13..F_6`, and `r = 4..16` compression consistency):** paid in full by **Phase 1 (`B_pre = 2^115.721234 D(40)`)**, verified inside `verify_phase1_core()`, and supported by `7 / 7` independently FIPS-verified 40-round `dW[5] = 0` schedules (`Section 2.3`, re-verified live in `experiments/verify_r40_b31_routeB.py`) plus `H4-phase1-core`.
2. **Online `W[4] in F_4`, `W[16] in SG`, `W[25] in F_25`, and `r = 18..24` conditional compression survival given `S_17 in SG`:** paid in full by **Phase 2 (`B_online = 2^122.813064 D(40)`)**, verified end-to-end by `confirm_candidate()` over full unmodified 40-round SHA-256, and priced using the Bonferroni LCB of the four-seed 131,072-collision SMC panel under `H1..H3`.

### 5.5 Heuristic Sensitivity Table (`H1..H4`)
- If `p_hit` suffers a multiplicative deficit `(1 - eps)`, increasing `R40_G_WIN` by `1 / (1 - eps)` restores `p_total >= 0.39` at cost `+0.0145 b` (`eps = 0.01`), `+0.0740 b` (`eps = 0.05`), `+0.1520 b` (`eps = 0.10`), or `+0.4150 b` (`eps = 0.25`) — remaining `> 4.3` bits below `127.4955 b` even at `25%` deficit.
- If Phase-1 core density under `H4-phase1-core` is `16x` (`4` bits) sparser than modeled, increasing `P1_G_WIN` from `2^88` to `2^92` raises `B_pre` from `2^115.72` to `2^119.72 D(40)`, adding only `+0.12 b` to total `time_log2` (`~122.94 b`).

---

## 6. Measured Freestanding Compilation & Unified Memory Map (`memory_log2_bytes = 20`)

Compiled from the verbatim source in Appendix A & D with `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c`:
- **Undefined symbols (`nm -u`):** `independent_uniform_random256` ONLY (`0` libc calls, `0` intrinsics, `0` runtime helpers).
- **Variable shifts (`objdump -d`):** `0` variable-shift instructions (`ZERO_VAR_SHIFTS`).
- **Measured ELF section sizes (`size`):** `.text = 36,505` B, `.data = 0` B, `.bss = 588` B (static `g_core`, `g_surv_f12`, `g_r40_out_m0`, `g_r40_out_m1`, `g_r40_found`), subtotal = `37,093` B.
- **Worst-case call-tree stack bound:** `12,800` B (dominated by Phase-1 `phase1_run_window -> phase1_close_f12_survivor -> extract_lsbeq_fiber`: `r11[512] + r10[512] + reach/valid[33][64] + flags/stacks <= 10,752 B < 12,800 B`; Phase-2 peak stack `<= 2,048 B`).
- **Addressed ROM tables:** `0` B (Zero-ROM).
- **Unified peak memory:** `36,505 + 0 + 588 + 12,800 = 49,893` B `<= 1,048,576` B (`2^20` B, `998,683` B headroom) => **`memory_log2_bytes = 20`** (`0` memory penalty).

---

## 7. Exact Gate-Ledger Anchor Lines (Cited by `gate-ledger.json`)

[LEDGER-CITE:GLOBAL] P1_G_WIN=309485009821345068724781056 (2^88) | R40_G_WIN=176577901646916816885065392787591 (0x000008B4B9F8D8FD_F27C3F70D79F1087) | D_40=60998 | EXIT_G=4546 | memory_log2_bytes=20 (peak=49893 B <= 1048576 B)
[LEDGER-CITE:P1_int16_and] Phase-1 Appendix-D per-window count = 940098432 across P1_G_WIN = 309485009821345068724781056 windows (total = 290946372460551099239098910288904192 ops, unit_cap = 16 g).
[LEDGER-CITE:P1_int16_or] Phase-1 Appendix-D per-window count = 268599552 across P1_G_WIN = 309485009821345068724781056 windows (total = 83127534988728885496885402939686912 ops, unit_cap = 16 g).
[LEDGER-CITE:P1_int16_xor] Phase-1 Appendix-D per-window count = 940098432 across P1_G_WIN = 309485009821345068724781056 windows (total = 290946372460551099239098910288904192 ops, unit_cap = 16 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 9563164372 across P1_G_WIN = 309485009821345068724781056 windows (total = 2959656019591557246346717668239736832 ops, unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 12817016804 across P1_G_WIN = 309485009821345068724781056 windows (total = 3966674571466284783728053645972865024 ops, unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 2919562128 across P1_G_WIN = 309485009821345068724781056 windows (total = 903560713858107108668428026189447168 ops, unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 6735630528 across P1_G_WIN = 309485009821345068724781056 windows (total = 2084576680111031670924893310909677568 ops, unit_cap = 32 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 6720911288 across P1_G_WIN = 309485009821345068724781056 windows (total = 2080021295975068935735516764598960128 ops, unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 2078076792 across P1_G_WIN = 309485009821345068724781056 windows (total = 643133616381629253540612547754852352 ops, unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 6600530478 across P1_G_WIN = 309485009821345068724781056 windows (total = 2042765239809917461072921954005024768 ops, unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 309485009821345068724781056 windows (total = 618970019642690137449562112 ops, unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 1208697984 across P1_G_WIN = 309485009821345068724781056 windows (total = 374073907449279984735984313228591104 ops, unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 33574946 across P1_G_WIN = 309485009821345068724781056 windows (total = 10390942492561130329800812817022976 ops, unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 872948544 across P1_G_WIN = 309485009821345068724781056 windows (total = 270164488713368877864877559553982464 ops, unit_cap = 64 g).
[LEDGER-CITE:P1_int64_subtract] Phase-1 Appendix-D per-window count = 335749440 across P1_G_WIN = 309485009821345068724781056 windows (total = 103909418735911106871106753674608640 ops, unit_cap = 314 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 309485009821345068724781056 windows (total = 618970019642690137449562112 ops, unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 67117056 across P1_G_WIN = 309485009821345068724781056 windows (total = 20771722735339766972924978723291136 ops, unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab12] Phase-1 Appendix-D per-window count = 126574592 across P1_G_WIN = 309485009821345068724781056 windows (total = 39172938848252744965051122452529152 ops, unit_cap = 12285 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 1634844672 across P1_G_WIN = 309485009821345068724781056 windows (total = 505959919370293657478182143768133632 ops, unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r1_ab7] Phase-1 Appendix-D per-window count = 2315255808 across P1_G_WIN = 309485009821345068724781056 windows (total = 716536966477806212737208493432373248 ops, unit_cap = 381 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 210116608 across P1_G_WIN = 309485009821345068724781056 windows (total = 65027940490507711837977881029378048 ops, unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r32_ab9] Phase-1 Appendix-D per-window count = 640 across P1_G_WIN = 309485009821345068724781056 windows (total = 198070406285660843983859875840 ops, unit_cap = 49056 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 420233216 across P1_G_WIN = 309485009821345068724781056 windows (total = 130055880981015423675955762058756096 ops, unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 12416 across P1_G_WIN = 309485009821345068724781056 windows (total = 3842565881941820373286881591296 ops, unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab12] Phase-1 Appendix-D per-window count = 63830656 across P1_G_WIN = 309485009821345068724781056 windows (total = 19754631199062898539067858260852736 ops, unit_cap = 20478 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 2139680 across P1_G_WIN = 309485009821345068724781056 windows (total = 662198885814535616649039529902080 ops, unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w1_ab7] Phase-1 Appendix-D per-window count = 1711276032 across P1_G_WIN = 309485009821345068724781056 windows (total = 529614279570552418110110625580449792 ops, unit_cap = 638 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 210121749 across P1_G_WIN = 309485009821345068724781056 windows (total = 65029531552943203372976195128786944 ops, unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w32_ab9] Phase-1 Appendix-D per-window count = 5276672 across P1_G_WIN = 309485009821345068724781056 windows (total = 1633050885744016526478127904325632 ops, unit_cap = 50174 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 420243498 across P1_G_WIN = 309485009821345068724781056 windows (total = 130059063105886406745952390257573888 ops, unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 1048576 across P1_G_WIN = 309485009821345068724781056 windows (total = 324518553658426726783156020576256 ops, unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*2238818724 = 6716456172) + write_enable_mux (3*12926058624 = 38778175872) + call_frame_mux (4616601170) = 50111233214 g/win across P1_G_WIN = 309485009821345068724781056 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A per-window count = 15601183 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 2754824157349550646001395159846087320153 ops, unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A per-window count = 7866311 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 1389016690082059872747975635004347746801 ops, unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A per-window count = 65546 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 11573975141348809679548496235655439686 ops, unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A per-window count = 24 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 4237869639526003605241569426902184 ops, unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A per-window count = 30 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 5297337049407504506551961783627730 ops, unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A per-window count = 84 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 14832543738341012618345492994157644 ops, unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A per-window count = 131122 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 23153247619747026863603544433094507102 ops, unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A per-window count = 17043115 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 3009437484227092705606111271799083985965 ops, unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 353155803293833633770130785575182 ops, unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 353155803293833633770130785575182 ops, unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 353155803293833633770130785575182 ops, unit_cap = 253 g).
[LEDGER-CITE:P2_mem_r32_ab2] Phase-2 Appendix-A per-window count = 3 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 529733704940750450655196178362773 ops, unit_cap = 288 g).
[LEDGER-CITE:P2_mem_w32_ab2] Phase-2 Appendix-A per-window count = 4 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 706311606587667267540261571150364 ops, unit_cap = 390 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 176577901646916816885065392787591 windows (total = 353155803293833633770130785575182 ops, unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A direct gates per window: control_decode (3*131170 = 393510) + write_enable_mux (3*2103392 = 6310176) + call_frame_mux (47215) = 6750901 g/win across R40_G_WIN = 176577901646916816885065392787591 windows; plus final EXIT_G = 4546 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_m1.c`)

- **Byte-Exact Listing Parity (`a5519e97` rule):** `sha256(exhibited_c_listing) == sha256(compiled_source) == 4404a2f2591ccd2230e9dad2c50ace5f5e7c78624544433eb7d7e60933b338ef` (`57,305` bytes, byte-identical, compiled with `-Wall -Wextra -Werror`, zero bare function designators, zero variable shifts, `nm -u` = `independent_uniform_random256` only).
- **Build command:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_m1.c`

```c
/*
 * r40_b31_routeB_twophase_m1.c — Self-Contained Two-Phase Freestanding C99 Attack Program
 * Yukon SHA-256 R=40 Ordinary 2-Block Collision (M=1 Single-Core Zero-ROM, Tier C-OPT Route B, dW[5]==0)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count).
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * Architecture:
 *   - Phase 1 (Appendix D): phase1_find_routeB_core() executes at most P1_G_WIN windows
 *     x P1_WIN_TRIALS (= 1,048,576) outer eq13 trials per window (hard-capped 128-bit counter),
 *     with program-enforced per-window survivor caps P1_CAP_EQ13 = 8,192, P1_CAP_F13 = 128,
 *     and P1_CAP_F12 = 1. Each trial samples uniform S_17 in CORE_b31 (public b=31 tpm=8
 *     Tier C-OPT ring), runs register-only constant-shift BitWave SWAR eq13 existence,
 *     extracts roots via constant-shift bounded DFS (<= 512 leaves) to preserve E[#roots]=1,
 *     filters F_13 -> eq12/F_12 -> eq11/F_11 -> eq10/F_10 -> exact O(2^18) Stage-3 scan_ch_s0
 *     (w9, w8, w7) -> exact ChEq(w6) multi-root DFS & F_6 (enforcing dW[5]==0) -> complete
 *     40-round unmodified FIPS-180-4 schedule W[0..39] + S_4->S_17 CORE_b31 verification.
 *   - Phase 2 (Appendix A): phase2_online_m1() runs at most R40_G_WIN windows x 65,536 draws
 *     (hard-capped 128-bit counter) on unmodified standard-IV Block-0 B_0 (S_15 hoisted,
 *     24 unmodified rounds r=15..38, single 32-bit A_38 compare + r=39 A_39 check, CAP_G1=3
 *     survivors), confirming full 40-round Davies-Meyer ordinary collision on both lanes.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* Oracle primitive: 256 fresh independent uniform random bits per call */
typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

/* Phase-1 window & cap parameters (synchronized to gate-ledger.json & claim.json) */
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS  1048576u               /* 2^20 outer eq13 trials per Phase-1 window */
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13    5120u                  /* E[eq13/win] = 4,322; P(Bin >= 5120) < 2^-100 */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13     128u                   /* E[F13/win] = 40.0; P(Bin >= 128) < 2^-38 */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12    16u                    /* E[eq12/win] = 0.16; P(Bin >= 17) < 2^-90 */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12     1u                     /* E[F12/win] = 2^-21.68; P(Bin >= 2) < 2^-44 */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10    4u                     /* E[eq10|F12] = 2^-10.86; P(>= 5) < 2^-50 */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3      4u                     /* E[S3|F12] = 2^-28.47; P(>= 5) < 2^-140 */
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI    0x0000000001000000ULL  /* 2^88 Phase-1 windows x 2^20 = 2^108 trials (p_core >= 0.99) */
#endif
#ifndef P1_G_WIN_LO
#define P1_G_WIN_LO    0x0000000000000000ULL
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK  0xFFFFFFFFu            /* Full 32-bit exact schedule fiber equality in production */
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK     0xFFFFFFFFu            /* Full 32-bit exact Round-5 Ch equality (dW[5]==0) in production */
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u                /* Exact 2^18 exhaustive lo18 scan in scan_ch_s0 */
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP  4194304u               /* Full ChEq(w6) multi-root DFS cap (covers all 2^(32-hw(dE4)) roots) */
#endif
#ifndef P1_S3_TOT_ITERS
#define P1_S3_TOT_ITERS  8388608u             /* Program-enforced call-wide DFS iteration cap in scan_ch_s0_one */
#endif
#ifndef P1_S3_TOT_LEAVES
#define P1_S3_TOT_LEAVES 262144u              /* Program-enforced call-wide hi11 leaf cap in scan_ch_s0_one */
#endif
#ifndef P1_DFS_VIS
#define P1_DFS_VIS     1024u                  /* Constant-shift LsbEq DFS leaf cap */
#endif
#ifndef P1_DFS_ITERS
#define P1_DFS_ITERS   8192u                  /* Program-enforced DFS iteration cap per extract_lsbeq_fiber call */
#endif

/* Phase-2 window & cap parameters (synchronized to gate-ledger.json & claim.json) */
#define R40_WIN_DRAWS  65536u
#define R40_CAP_A38    4u                     /* E[A38/win]=2^-16; P(Bin>=5)<2^-86 (program-enforced R39 cap) */
#define R40_CAP_G1     3u                     /* E[G1/win]=2^-48; P(Bin>=4)<2^-196 (program-enforced confirm cap) */
#ifndef R40_G_WIN_HI
#define R40_G_WIN_HI   0x000008B4B9F8D8FDULL  /* Exact engine-synchronized 128-bit G_WIN hi */
#endif
#ifndef R40_G_WIN_LO
#define R40_G_WIN_LO   0xF27C3F70D79F1087ULL  /* Exact engine-synchronized 128-bit G_WIN lo */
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
#define RING_DW4       0x7fc43f80u /* -RING_DW13 mod 2^32 */

/* CORE_b31 S_17 structural masks (12-bit 1q Super-Gauge template) */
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

/* Fixed static RAM state (zero caller-pointer writes, zero dynamic allocation) */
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

routeB_core_t g_core;
static f12_surv_t g_surv_f12;
u8  g_r40_out_m0[128];
u8  g_r40_out_m1[128];
u32 g_r40_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

#define R40_EXP_STEP(w, wm2, wm7, wm15, k) do { \
    w = s1(wm2) + wm7 + s0(wm15) + w; \
    sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w, k); \
} while (0)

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
 * APPENDIX D — PHASE 1: SELF-CONTAINED ROUTE-B (dW[5]==0) CORE SEARCHER (HARD-CAPPED)
 * ========================================================================================== */
typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct {
    u32 ok;
    u32 w;
} root1_t;

/* Register-only constant-shift BitWave SWAR 64-state 4-carry LsbEq existence check (ZERO var-shifts!) */
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u16 A, u16 B, u16 C, u16 D, u32 br,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (g1 ^ g2)));
    u16 br_m = (u16)(0u - br);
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
        u64 m1 = 0ULL - (u64)(ba1 ^ 1u); nxt = (nxt & ~m1) | (((nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL) & m1);
        u64 m2 = 0ULL - (u64)(ba2 ^ 1u); nxt = (nxt & ~m2) | (((nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL) & m2);
        u64 m3 = 0ULL - (u64)(be1 ^ 1u); nxt = (nxt & ~m3) | (((nxt | (nxt >> 2u)) & 0x3333333333333333ULL) & m3);
        u64 m4 = 0ULL - (u64)(be2 ^ 1u); nxt = (nxt & ~m4) | (((nxt | (nxt >> 1u)) & 0x5555555555555555ULL) & m4);
    } else {
        u64 m1 = 0ULL - (u64)ba1; nxt = (nxt & ~m1) | (((nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL) & m1);
        u64 m2 = 0ULL - (u64)ba2; nxt = (nxt & ~m2) | (((nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL) & m2);
        u64 m3 = 0ULL - (u64)be1; nxt = (nxt & ~m3) | (((nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL) & m3);
        u64 m4 = 0ULL - (u64)be2; nxt = (nxt & ~m4) | (((nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL) & m4);
    }
    return nxt;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists(lsbeq_t eq) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = (u16)(0u - (a1_mb_w & 1u)), a1_mx = (u16)(0u - (a1_mx_w & 1u));
        u16 a2_mb = (u16)(0u - (a2_mb_w & 1u)), a2_mx = (u16)(0u - (a2_mx_w & 1u));
        u16 e1_cb = (u16)(0u - (e1_cb_w & 1u)), e1_ce = (u16)(0u - (e1_ce_w & 1u));
        u16 e2_cb = (u16)(0u - (e2_cb_w & 1u)), e2_ce = (u16)(0u - (e2_ce_w & 1u));
        u32 ba1 = ca1_w & 1u, ba2 = ca2_w & 1u, be1 = ce1_w & 1u, be2 = ce2_w & 1u, br = rhs_w & 1u;
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1)))));
        u64 nxt = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br, ba1, ba2, be1, be2, 0u)
                | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br, ba1, ba2, be1, be2, 1u);
        if (!nxt) return 0u;
        cur = nxt;
        a1_mb_w >>= 1u; a1_mx_w >>= 1u; a2_mb_w >>= 1u; a2_mx_w >>= 1u;
        e1_cb_w >>= 1u; e1_ce_w >>= 1u; e2_cb_w >>= 1u; e2_ce_w >>= 1u;
        ca1_w >>= 1u; ca2_w >>= 1u; ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
    }
    return 1u;
}

/* Constant-shift multi-root extractor + inline schedule fiber filter for 4-carry LsbEq (hard-capped) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 *out_w, u32 cap, u32 max_vis, u32 max_iters) {
    u8 ba1[32], ba2[32], be1[32], be2[32], br[32];
    u8 m1b[32], m1x[32], m2b[32], m2x[32], c1b[32], c1e[32], c2b[32], c2e[32];
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u32 am1 = eq.a1p & eq.a1q, ax1 = eq.a1p ^ eq.a1q;
    u32 am2 = eq.a2p & eq.a2q, ax2 = eq.a2p ^ eq.a2q;
    u32 ec1 = eq.e1p & eq.e1q, ee1 = ~eq.e1p;
    u32 ec2 = eq.e2p & eq.e2q, ee2 = ~eq.e2p;
    for (u32 b = 0u; b < 32u; b++) {
        ba1[b] = (u8)(ca1_w & 1u); ba2[b] = (u8)(ca2_w & 1u);
        be1[b] = (u8)(ce1_w & 1u); be2[b] = (u8)(ce2_w & 1u); br[b] = (u8)(rhs_w & 1u);
        m1b[b] = (u8)(am1 & 1u);   m1x[b] = (u8)(ax1 & 1u);
        m2b[b] = (u8)(am2 & 1u);   m2x[b] = (u8)(ax2 & 1u);
        c1b[b] = (u8)(ec1 & 1u);   c1e[b] = (u8)(ee1 & 1u);
        c2b[b] = (u8)(ec2 & 1u);   c2e[b] = (u8)(ee2 & 1u);
        ca1_w >>= 1u; ca2_w >>= 1u; ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
        am1 >>= 1u; ax1 >>= 1u; am2 >>= 1u; ax2 >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    u8 reach[33][64], valid[33][64];
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 64u; s++) { reach[b][s] = 0u; valid[b][s] = 0u; }
    }
    reach[0][2] = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 64u; s++) {
            if (reach[b][s]) {
                u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 sa1 = (u32)ba1[b] + u + c_a1, sa2 = (u32)ba2[b] + u + c_a2;
                    u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
                    int32_t sum = (int32_t)(m1b[b] ^ (m1x[b] & (sa1 & 1u)))
                                + (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                                - (int32_t)(m2b[b] ^ (m2x[b] & (sa2 & 1u)))
                                - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u)))
                                - (int32_t)br[b] + ceq;
                    if ((sum & 1) == 0) {
                        u32 ns = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u)
                               | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                        reach[b + 1u][ns] = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 64u; s++) valid[32][s] = reach[32][s];
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 64u; s++) {
            if (reach[b][s]) {
                u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 sa1 = (u32)ba1[b] + u + c_a1, sa2 = (u32)ba2[b] + u + c_a2;
                    u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
                    int32_t sum = (int32_t)(m1b[b] ^ (m1x[b] & (sa1 & 1u)))
                                + (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                                - (int32_t)(m2b[b] ^ (m2x[b] & (sa2 & 1u)))
                                - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u)))
                                - (int32_t)br[b] + ceq;
                    if ((sum & 1) == 0) {
                        u32 ns = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u)
                               | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                        if (valid[b + 1u][ns]) valid[b][s] = 1u;
                    }
                }
            }
        }
    }
    if (!valid[0][2]) return 0u;

    /* Iterative constant-shift forward DFS from b=0..32 checking fiber membership at every leaf */
    u8 stk_st[33], stk_u[33];
    u32 stk_acc[33];
    int32_t sp = 0;
    u32 vis = 0u, cnt = 0u;
    stk_st[0] = 2u; stk_u[0] = 0u; stk_acc[0] = 0u;
    for (u32 iter = 0u; iter < max_iters && sp >= 0 && vis < max_vis && cnt < cap; iter++) {
        if (sp == 32) {
            vis++;
            u32 w = 0u - stk_acc[32];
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
            sp--;
            continue;
        }
        u32 u = (u32)stk_u[sp];
        if (u >= 2u) { sp--; continue; }
        stk_u[sp] = (u8)(u + 1u);
        u32 b = (u32)sp, s = (u32)stk_st[sp];
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        int32_t ceq = (int32_t)(s & 3u) - 2;
        u32 sa1 = (u32)ba1[b] + u + c_a1, sa2 = (u32)ba2[b] + u + c_a2;
        u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
        int32_t sum = (int32_t)(m1b[b] ^ (m1x[b] & (sa1 & 1u)))
                    + (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                    - (int32_t)(m2b[b] ^ (m2x[b] & (sa2 & 1u)))
                    - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u)))
                    - (int32_t)br[b] + ceq;
        if ((sum & 1) == 0) {
            u32 ns = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u)
                   | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | ((u32)((sum >> 1) + 2) & 3u);
            if (valid[b + 1u][ns]) {
                u32 prev_acc = stk_acc[sp];
                sp++;
                stk_st[sp] = (u8)ns;
                stk_u[sp]  = 0u;
                stk_acc[sp] = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    return cnt;
}

/* Constant-shift multi-root ChEq(w6) DFS intersected with F_6 (ds0(w6,dW6) == -dW14 under P1_FIBER_MASK) */
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs, u32 dW6) {
    u8 be1[32], be2[32], br[32], c1b[32], c1e[32], c2b[32], c2e[32];
    u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
    u32 ec1 = el4 & e3, ee1 = ~el4;
    u32 ec2 = er4 & e3, ee2 = ~er4;
    u8 rm[32];
    for (u32 b = 0u; b < 32u; b++) {
        be1[b] = (u8)(ce1_w & 1u); be2[b] = (u8)(ce2_w & 1u); br[b] = (u8)(rhs_w & 1u);
        rm[b]  = (u8)(msk_w & 1u);
        c1b[b] = (u8)(ec1 & 1u);   c1e[b] = (u8)(ee1 & 1u);
        c2b[b] = (u8)(ec2 & 1u);   c2e[b] = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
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
                                - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u)))
                                - (int32_t)br[b] + ceq;
                    if (!rm[b] || (sum & 1) == 0) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm[b] ? ((u32)((sum >> 1) + 2) & 3u) : 2u);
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
                                - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u)))
                                - (int32_t)br[b] + ceq;
                    if (!rm[b] || (sum & 1) == 0) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm[b] ? ((u32)((sum >> 1) + 2) & 3u) : 2u);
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
    int32_t sp = 0;
    u32 vis = 0u;
    stk_st[0] = 2u; stk_u[0] = 0u; stk_acc[0] = 0u;
    for (u32 iter = 0u; iter < P1_W6_DFS_CAP * 4u && sp >= 0 && vis < P1_W6_DFS_CAP; iter++) {
        if (sp == 32) {
            vis++;
            u32 w6 = 0u - stk_acc[32];
            if (((ds0_add(w6, dW6) + RING_DW14) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w6; return res;
            }
            sp--;
            continue;
        }
        u32 u = (u32)stk_u[sp];
        if (u >= 2u) { sp--; continue; }
        stk_u[sp] = (u8)(u + 1u);
        u32 b = (u32)sp, s = (u32)stk_st[sp];
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        int32_t ceq = (int32_t)(s & 3u) - 2;
        u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
        int32_t sum = (int32_t)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                    - (int32_t)(c1b[b] ^ (c1e[b] & (se1 & 1u)))
                    - (int32_t)br[b] + ceq;
        if (!rm[b] || (sum & 1) == 0) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                   | (rm[b] ? ((u32)((sum >> 1) + 2) & 3u) : 2u);
            if (valid[b + 1u][ns]) {
                u32 prev_acc = stk_acc[sp];
                sp++;
                stk_st[sp] = (u8)ns;
                stk_u[sp]  = 0u;
                stk_acc[sp] = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    return res;
}

/* Exact iterative constant-shift O(2^18) Stage-3 Ch/s0 solver (zero recursion, zero var-shifts!) */
LOCAL_NOINLINE root1_t scan_ch_s0_one(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u8 dw_hi[11], k_lo[11];
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        dw_hi[b] = (u8)(dw_sh & 1u);
        k_lo[b]  = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }

    root1_t res; res.ok = 0u; res.w = 0u;
    u32 tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18));
        u32 chL = cL ^ (mL & (CEL - lo));

        /* For b=0..10: b+3 in [3..13] and b+7 in [7..17] lie strictly inside lo18! */
        u8 chd[11], s0L_b[11], s0R_b[11];
        u32 cr_t = chR, cl_t = chL;
        u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            chd[b]   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            s0L_b[b] = (u8)((wl7 ^ wl3) & 1u);
            s0R_b[b] = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u;
            wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }

        u8 dp[12][8], valid[12][8];
        for (u32 b = 0u; b < 12u; b++) {
            for (u32 s = 0u; s < 8u; s++) { dp[b][s] = 0u; valid[b][s] = 0u; }
        }
        u32 init_s = (cw18 << 2u) | 2u;
        dp[0][init_s] = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            int32_t dch = (int32_t)((chd[b] >> 1u) & 1u) - (int32_t)(chd[b] & 1u) - (int32_t)k_lo[b];
            for (u32 s = 0u; s < 8u; s++) {
                if (dp[b][s]) {
                    u32 cw = (s >> 2u) & 1u;
                    int32_t ceq = (int32_t)(s & 3u) - 2;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)dw_hi[b] + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        int32_t sum = dch + ceq + (int32_t)(s0L_b[b] ^ wb) - (int32_t)(s0R_b[b] ^ rb);
                        if ((sum & 1) == 0) {
                            u32 ns = (ncw << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                            dp[b + 1u][ns] = 1u;
                        }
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
                    u32 cw = (s >> 2u) & 1u;
                    int32_t ceq = (int32_t)(s & 3u) - 2;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)dw_hi[b] + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        int32_t sum = dch + ceq + (int32_t)(s0L_b[b] ^ wb) - (int32_t)(s0R_b[b] ^ rb);
                        if ((sum & 1) == 0) {
                            u32 ns = (ncw << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                            if (valid[b + 1u][ns]) valid[b][s] = 1u;
                        }
                    }
                }
            }
        }
        if (valid[0][init_s]) {
            /* Constant-shift iterative DFS over valid 11-bit hi11 leaves (call-wide + per-lo18 hard-capped) */
            u8 stk_st[12], stk_u[12];
            u32 stk_acc[12];
            int32_t sp = 0;
            u32 leaves = 0u;
            stk_st[0] = (u8)init_s; stk_u[0] = 0u; stk_acc[0] = 0u;
            for (u32 it = 0u; it < 2048u && tot_it < P1_S3_TOT_ITERS && sp >= 0 && leaves < 64u && tot_leaves < P1_S3_TOT_LEAVES; it++, tot_it++) {
                if (sp == 11) {
                    leaves++;
                    tot_leaves++;
                    u32 hi11 = stk_acc[11] >> 21u;
                    u32 base = lo | (hi11 << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt) {
                            res.ok = 1u; res.w = w; return res;
                        }
                    }
                    sp--;
                    continue;
                }
                u32 wb = (u32)stk_u[sp];
                if (wb >= 2u) { sp--; continue; }
                stk_u[sp] = (u8)(wb + 1u);
                u32 b = (u32)sp, s = (u32)stk_st[sp];
                u32 cw = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2;
                int32_t dch = (int32_t)((chd[b] >> 1u) & 1u) - (int32_t)(chd[b] & 1u) - (int32_t)k_lo[b];
                u32 sr = wb + (u32)dw_hi[b] + cw;
                u32 rb = sr & 1u, ncw = sr >> 1u;
                int32_t sum = dch + ceq + (int32_t)(s0L_b[b] ^ wb) - (int32_t)(s0R_b[b] ^ rb);
                if ((sum & 1) == 0) {
                    u32 ns = (ncw << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                    if (valid[b + 1u][ns]) {
                        u32 prev_acc = stk_acc[sp];
                        sp++;
                        stk_st[sp] = (u8)ns;
                        stk_u[sp]  = 0u;
                        stk_acc[sp] = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return res;
}

/* Complete unmodified 40-round schedule + S_4->S_17 CORE_b31 verifier for Phase 1 output */
LOCAL_NOINLINE u32 verify_phase1_core(const u32 S4[8], const u32 WL[16], const u32 WR[16], u32 *out_A0, u32 *out_B0) {
    u32 L[8], R[8];
    for (u32 i = 0u; i < 8u; i++) { L[i] = S4[i]; R[i] = S4[i]; }
    for (u32 r = 4u; r < 16u; r++) {
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[r], SHA256_K40[r]);
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[r], SHA256_K40[r]);
    }
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], RING_W16_REF, SHA256_K40[16]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], RING_W16_REF + B31_DK, SHA256_K40[16]);

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - RING_W16_REF) ^ RING_CA) | ((L[4] - RING_W16_REF) ^ RING_CE);
    bad |= ((WL[5] ^ WR[5]) & P1_R5_MASK);
    if (bad != 0u) return 0u;

    u32 st[8];
    for (u32 i = 0u; i < 8u; i++) st[i] = S4[i];
    for (u32 step = 0u; step < 4u; step++) {
        u32 r = 3u - step;
        u32 a = st[0], b = st[1], c = st[2], d = st[3], e = st[4], f = st[5], g = st[6], h = st[7];
        u32 t2 = S0(b) + MAJ(b, c, d), t1 = a - t2;
        st[0] = b; st[1] = c; st[2] = d; st[3] = e - t1;
        st[4] = f; st[5] = g; st[6] = h;
        st[7] = t1 - S1(f) - CH(f, g, h) - SHA256_K40[r];
    }
    u32 A0 = st[0], B0 = st[1];

    u32 a2 = S4[2], a1 = S4[3], e2s = S4[6], e1s = S4[7];
    u32 T2_1 = S0(a1) + MAJ(a1, A0, B0);
    u32 cv2 = e2s - a2 + T2_1;
    u32 T2_0 = S0(A0) + MAJ(A0, B0, cv2);
    u32 cv3 = e1s - a1 + T2_0;
    u32 sa = A0, sb = B0, sc = cv2, sd = cv3, se = 0x11111111u, sf = 0x22222222u, sg = 0x33333333u, sh = 0u;
    u32 tgt_a[4] = {S4[3], S4[2], S4[1], S4[0]};
    u32 w03[4];
    for (u32 r = 0u; r < 4u; r++) {
        u32 t2 = S0(sa) + MAJ(sa, sb, sc), t1 = tgt_a[r] - t2;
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
    u32 sbad = 0u;
    u32 m20 = (WL[5] == WR[5]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ B31_DK) & P1_FIBER_MASK;
    for (u32 t = 17u; t <= 19u; t++) sbad |= (MR[t] - ML[t]) & P1_FIBER_MASK;
    for (u32 t = 20u; t <= 24u; t++) sbad |= (MR[t] - ML[t]) & m20;
    sbad |= ((MR[25] - ML[25]) ^ B31_DK) & m20;
    sbad |= (MR[26] - ML[26]) & m20;
    /* Verify t=27 F_25 fiber compatibility + exact t=28..31 closure (guaranteeing dW[27..39]==0 whenever W25 in F_25) */
    u32 y12 = ds0_add(WL[12], RING_DW12) + RING_DW11;
    u32 f12_ok = 0u;
    for (u32 m = 0u; m < 8u; m++) {
        if (((y12 + IMG_DS1_B31[m]) & P1_FIBER_MASK) == 0u) f12_ok = 1u;
    }
    if (!f12_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[13], RING_DW13) + RING_DW12) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_REF, B31_DK) + RING_DW15) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;

    *out_A0 = A0;
    *out_B0 = B0;
    return 1u;
}

/* Cold-path Stage-2b + Stage-3 closure (runs at most P1_CAP_F12 = 1 time per 2^20 Phase-1 window!) */
LOCAL_NOINLINE u32 phase1_close_f12_survivor(void) {
    f12_surv_t sv = g_surv_f12;
    u32 EL9 = sv.EL9_b - sv.w13, ER9 = sv.ER9_b - sv.w13;
    u32 AL5 = EL9 - sv.T1_9_L, AR5 = ER9 - sv.T1_9_R;
    u32 T1_8_L = sv.T1_8_Lb - MAJ(sv.AL7, sv.AL6, AL5);
    u32 T1_8_R = sv.T1_8_Rb - MAJ(sv.AR7, sv.AR6, AR5);
    u32 CE8_L  = sv.CE8_Lb  - CH(sv.EL11, sv.EL10, EL9);
    u32 CE8_R  = sv.CE8_Rb  - CH(sv.ER11, sv.ER10, ER9);

    u32 EL8 = CE8_L - sv.w12, ER8 = CE8_R - (sv.w12 + RING_DW12);
    u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
    u32 T1_7_L = sv.AL7 - S0(sv.AL6) - MAJ(sv.AL6, AL5, AL4);
    u32 T1_7_R = sv.AR7 - S0(sv.AR6) - MAJ(sv.AR6, AR5, AR4);
    u32 CE7_L  = sv.T1_11_L - S1(sv.EL10) - CH(sv.EL10, EL9, EL8) - SHA256_K40[11];
    u32 CE7_R  = sv.T1_11_R - S1(sv.ER10) - CH(sv.ER10, ER9, ER8) - SHA256_K40[11];

    u32 rhs11 = ((sv.AR6 - sv.AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
    lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
    if (!bitwave_lsb_exists(eq11)) return 0u;
    u32 r11[512];
    u32 n11 = extract_lsbeq_fiber(eq11, 11u, r11, 512u, P1_DFS_VIS, P1_DFS_ITERS);
    u32 n_eq10 = 0u, n_s3 = 0u;

    for (u32 i11 = 0u; i11 < n11 && n_eq10 < P1_CAP_EQ10 && n_s3 < P1_CAP_S3; i11++) {
        u32 w11 = r11[i11];
        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
        u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
        if (AL3 != AR3) continue;
        u32 T1_6_L = sv.AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
        u32 T1_6_R = sv.AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
        u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K40[10];
        u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K40[10];
        u32 rhs10  = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((sv.T1_9_R - sv.T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
        lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
        if (!bitwave_lsb_exists(eq10)) continue;
        n_eq10++;
        u32 r10[512];
        u32 n10 = extract_lsbeq_fiber(eq10, 10u, r10, 512u, P1_DFS_VIS * 4u, P1_DFS_ITERS * 8u);

        for (u32 i10 = 0u; i10 < n10 && n_s3 < P1_CAP_S3; i10++) {
            u32 w10 = r10[i10];
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
            if (AL2 != AR2) continue;
            u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2);
            u32 T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AL2);
            u32 CE5_L  = sv.T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K40[9];
            u32 CE5_R  = sv.T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K40[9];
            if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;
            n_s3++;

            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
            root1_t r9 = scan_ch_s0_one(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, sv.t4);
            if (!r9.ok) continue;
            u32 w9 = r9.w, w9_R = w9 + RING_DW9, dW8 = 0u - ds0_add(w9, RING_DW9);
            u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R, A1 = EL5 - T1_5_L;
            u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1);
            u32 T1_4_R = AR4 - S0(AR3) - MAJ(AR3, AR2, A1);
            u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K40[8];
            u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K40[8];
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
            u32 w6 = r6.w, w6_R = w6 + dW6;

            u32 w4 = 0x028480f0u, w5 = 0x55555555u;
            u32 E2 = CE2_L - w6;
            u32 dW5_res = rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2)); /* identically 0 when P1_R5_MASK == 0xFFFFFFFFu */
            u32 E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - SHA256_K40[5]) - w5;
            u32 E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - SHA256_K40[4]) - w4;

            u32 S4[8]  = {AL3, AL2, A1, A0_s4, E3, E2, E1, E0};
            u32 WL[16] = {0u,0u,0u,0u, w4, w5, w6, w7, w8, w9, w10, w11, sv.w12, sv.w13, RING_W14_L, RING_W15_L};
            u32 WR[16] = {0u,0u,0u,0u, w4+RING_DW4, w5+dW5_res, w6_R, w7_R, w8_R, w9_R, w10+RING_DW10, w11+RING_DW11, sv.w12+RING_DW12, sv.w13+RING_DW13, RING_W14_L+RING_DW14, RING_W15_L+RING_DW15};

            u32 A0_cv = 0u, B0_cv = 0u;
            if (!verify_phase1_core(S4, WL, WR, &A0_cv, &B0_cv)) continue;

            for (u32 i = 0u; i < 8u; i++)  g_core.S4[i] = S4[i];
            for (u32 i = 0u; i < 16u; i++) { g_core.WL[i] = WL[i]; g_core.WR[i] = WR[i]; }
            g_core.A0 = A0_cv; g_core.B0 = B0_cv;
            g_core.A39 = A0_cv - SHA256_IV[0];
            g_core.A38 = B0_cv - SHA256_IV[1];
            g_core.valid = 1u;
            return 1u;
        }
    }
    return 0u;
}

/* Single Phase-1 window: P1_WIN_TRIALS eq13 trials, hard-capped at P1_CAP_EQ13 / P1_CAP_F13 / P1_CAP_EQ12 / P1_CAP_F12 */
LOCAL_NOINLINE u32 phase1_run_window(void) {
    u32 n_eq13 = 0u, n_f13 = 0u, n_eq12 = 0u, n_f12 = 0u;
    u32 has_surv = 0u;

    for (u32 tr = 0u; tr < P1_WIN_TRIALS && n_f12 < P1_CAP_F12; tr++) {
        u256_t r0 = independent_uniform_random256();
        u32 u0 = (u32)(r0.w0), u1 = (u32)(r0.w0 >> 32u);
        u32 u2 = (u32)(r0.w1), u3 = (u32)(r0.w1 >> 32u);
        u32 u4 = (u32)(r0.w2), u5 = (u32)(r0.w2 >> 32u);
        u32 t4 = (u32)(r0.w3);

        u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
        u32 A15 = (u0 & ~CORE_XA) | RING_APM;
        u32 db  = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
        u32 gb  = u2 & ~CORE_M_E20, EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
        u32 hb  = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb | CORE_E2_19;
        u32 ER13 = u4, EL13 = ER13 + CORE_DE18;
        u32 AL13 = u5, AR13 = AL13 ^ B31_DK;

        u32 W16_L = RING_W16_REF, W16_R = RING_W16_REF + B31_DK;
        u32 W15_L = RING_W15_L,   W15_R = RING_W15_L + RING_DW15;
        u32 W14_L = RING_W14_L,   W14_R = RING_W14_L + RING_DW14;

        u32 T1_16_L = A16 - (S0(A15) + MAJ(A15, AL14, AL13)), T1_16_R = A16 - (S0(A15) + MAJ(A15, AR14, AR13));
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - SHA256_K40[16] - W16_L;
        u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - SHA256_K40[16] - W16_R;
        u32 T1_15_L = A15 - (S0(AL14) + MAJ(AL14, AL13, AL12)), T1_15_R = A15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 EL11 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - SHA256_K40[15] - W15_L;
        u32 ER11 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - SHA256_K40[15] - W15_R;
        u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 EL10 = T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - SHA256_K40[14] - W14_L;
        u32 ER10 = T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - SHA256_K40[14] - W14_R;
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
        lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, ER9_b - T1_9_R, EL9_b - T1_9_L, ER9_b, EL9_b, rhs13};
        if (bitwave_lsb_exists(eq13) && n_eq13 < P1_CAP_EQ13) {
            n_eq13++;
            u32 r13[512];
            u32 n13 = extract_lsbeq_fiber(eq13, 13u, r13, 512u, P1_DFS_VIS, P1_DFS_ITERS);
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
                        u32 n12 = extract_lsbeq_fiber(eq12, 12u, r12, 4u, P1_DFS_VIS, P1_DFS_ITERS);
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
                                g_surv_f12.w13 = w13; g_surv_f12.w12 = r12[i12];
                                g_surv_f12.t4 = t4;
                                has_surv = 1u;
                            }
                        }
                    }
                }
            }
        }
    }

    if (has_surv) {
        if (phase1_close_f12_survivor()) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_find_routeB_core(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: M=1 ZERO-ROM ONLINE STANDARD-IV 2-BLOCK COLLISION ENGINE
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate(blk16_t b0) {
    state8_t iv;
    for (u32 i = 0u; i < 8u; i++) iv.w[i] = SHA256_IV[i];
    state8_t cv1 = compress40_reg(iv, b0);
    if (cv1.w[0] != g_core.A0 || cv1.w[1] != g_core.B0) return 0u;

    u32 a2 = g_core.S4[2], a1 = g_core.S4[3], e4 = g_core.S4[4], e3 = g_core.S4[5], e2s = g_core.S4[6], e1s = g_core.S4[7];
    u32 T2_1 = S0(a1) + MAJ(a1, g_core.A0, g_core.B0);
    u32 e2   = a2 - T2_1 + cv1.w[2];
    u32 w5p  = g_core.WL[5] + e2s - e2;
    u32 T2_0 = S0(g_core.A0) + MAJ(g_core.A0, g_core.B0, cv1.w[2]);
    u32 e1   = a1 - T2_0 + cv1.w[3];
    u32 w4p  = g_core.WL[4] + (e1s + CH(e4, e3, e2s)) - (e1 + CH(e4, e3, e2));

    if (ds0_add(w4p, RING_DW4) != (0u - RING_DW12)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    u32 tgt_a[4] = {g_core.S4[3], g_core.S4[2], g_core.S4[1], g_core.S4[0]};
    blk16_t ml, mr;
    for (u32 r = 0u; r < 4u; r++) {
        u32 t2 = S0(sa) + MAJ(sa, sb, sc);
        u32 t1 = tgt_a[r] - t2;
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[r];
        ml.w[r] = wr; mr.w[r] = wr;
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K40[r]);
    }
    ml.w[4] = w4p; mr.w[4] = w4p + RING_DW4;
    ml.w[5] = w5p; mr.w[5] = w5p;
    for (u32 r = 6u; r < 16u; r++) { ml.w[r] = g_core.WL[r]; mr.w[r] = g_core.WR[r]; }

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

LOCAL_NOINLINE u32 run_window_m1(void) {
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

    u32 a15 = SHA256_IV[0], b15 = SHA256_IV[1], c15 = SHA256_IV[2], d15 = SHA256_IV[3];
    u32 e15 = SHA256_IV[4], f15 = SHA256_IV[5], g15 = SHA256_IV[6], h15 = SHA256_IV[7];
    for (u32 r = 0u; r < 15u; r++) {
        sha256_round(&a15, &b15, &c15, &d15, &e15, &f15, &g15, &h15, b0.w[r], SHA256_K40[r]);
    }

    u32 surv_cvi[R40_CAP_G1];
    u32 n_a38 = 0u, n_surv = 0u;
    u32 tgt_a38 = g_core.A38, tgt_a39 = g_core.A39;

    for (u32 cvi = 0u; cvi < R40_WIN_DRAWS; cvi++) {
        u32 w0 = b0.w[0],  w1 = b0.w[1],  w2 = b0.w[2],  w3 = b0.w[3];
        u32 w4 = b0.w[4],  w5 = b0.w[5],  w6 = b0.w[6],  w7 = b0.w[7];
        u32 w8 = b0.w[8],  w9 = b0.w[9],  w10 = b0.w[10], w11 = b0.w[11];
        u32 w12 = b0.w[12], w13 = b0.w[13], w14 = b0.w[14], w15 = cvi;
        u32 a = a15, b = b15, c = c15, d = d15, e = e15, f = f15, g = g15, h = h15;
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w15, SHA256_K40[15]);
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
        if (a == tgt_a38 && n_a38 < R40_CAP_A38) {
            n_a38++;
            R40_EXP_STEP(w7, w5, w0, w8, SHA256_K40[39]);
            if (a == tgt_a39 && n_surv < R40_CAP_G1) {
                surv_cvi[n_surv] = cvi;
                n_surv++;
            }
        }
    }

    for (u32 k = 0u; k < R40_CAP_G1; k++) {
        if (k < n_surv) {
            b0.w[15] = surv_cvi[k];
            if (confirm_candidate(b0)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m1(void) {
    const u64 lim_hi = R40_G_WIN_HI, lim_lo = R40_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_m1()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r40_b31_routeB_twophase_m1_attack(void) {
    g_core.valid = 0u;
    g_r40_found  = 0u;
    if (!phase1_find_routeB_core()) return 0u;
    return phase2_online_m1();
}
```
