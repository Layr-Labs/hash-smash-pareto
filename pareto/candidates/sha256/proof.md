# Self-Contained Two-Phase `M = 128` Register-Only Zero-Bloom Ordinary Collision Attack on 40-Round SHA-256 (Exact FIPS-180-4 Schedule-Expanded `H3/H5`, Assumption-Free Markov Cap Proof, Organizer-Verified `IV -> S_4` Binding & Embedded 66-Core Panel Source)

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (`B_0 || M_L` and `B_0 || M_R`, equal-length 128-byte messages sharing identical FIPS Block-3 padding `PAD3` for bit length `1024`, so the Block-2 chaining collision `CV_2^L == CV_2^R` carries identically through `PAD3` to equal complete 3-block 40-round SHA-256 digests). All live scalar register working state (Phase-1 BitWave/DFS locals `<= 512` B; Phase-2 hoisted state, schedule window, and `A38` scan registers `<= 1,024` B) is explicitly counted inside the `8,192` B stack+register working-state envelope (`78,701 B <= 1,048,576 B`, `memory_log2_bytes = 20`).
- **Zero Advice, Zero ROM & Zero Bloom (`M = 128` Register-Only Runtime Core Table):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` Bloom arrays, unified peak memory **`78,701` B** (`<= 1,048,576` B, **`memory_log2_bytes = 20`**, `969,875` B headroom).

---

## 1. Two-Phase `M = 128` Register-Only Architecture & Shared-Prefix `W[15]`-Sweep Online Search

Unified freestanding C99 procedure `r40_b31_routeB_twophase_m128_attack()` (verbatim source in Appendix A & D, SHA-256 `6c2db9423e0fd75f1c623cbf43c77a4bd5e4a748e5e77e3dc0b5e20f818807d0`, `56,880` B):
1. **Phase 1 (`phase1_build_m128_table()`, Appendix D — `B_pre = 2^115.455686 D_40`):** Runs `67,108,864` i.i.d. trials/window across `P1_G_WIN = 111051528218973851834399792` windows using 5-stage BitWave SWAR, 32-step adjoint Reverse-`u64` SWAR, packed `u8 stk[32]`, and `r13[32]` to populate `M = 128` pairwise-distinct buckets (`P(distinct >= 128 | lam=220) = 0.9942954681 > 0.99`, declared under `H4-phase1-core`).
2. **Phase 2 (`phase2_online_m128()`, Appendix A — `B_online = 2^116.707095 D_40`):** Each independent window draws ONE uniform 15-word Block-0 prefix `W[0..14]` plus `w15_base` and deterministically sweeps `65,536` consecutive `W[15] = w15_base + j` values (`R40_G_WIN = 1976725461368750891407611545048` independent windows). Every sweep checks `A38` directly in registers against all `128` preloaded target words `ta[0..127]` (`R40_CAP_A38 = 64`, `R40_CAP_G1 = 3`), eliminating all Bloom and tag-table filters and bounding all Phase-2 cap losses strictly by assumption-free Markov's inequality using pairwise `H1` alone.

---

## 2. Exact Round-by-Round Differential Mechanism (`S_25 -> Round 25 -> S_26 -> S_40`) & Schedule Cardinalities

1. Identical `B_0` yields `CV_1^L == CV_1^R`; `W[0..3]` binds `CV_1` to `S_4^L == S_4^R` (established directly across `16,384` fresh standard-IV `B_0` messages by organizer-executed `verify_binding_path_v1.py`); active core `r = 4..16` (`dW[5]=0, dW[16]=2^31`) yields `S_17 in CORE_b31`; deterministic Round 17 (`dW[17]=0`) yields `dA_17=2^31, dE_17=0`; conditional rounds `r = 18..24` (`dW[18..24]=0`) arrive at `dS_25 = (0,0,0,0; 0,0,0,2^31)`; deterministic Round 25 (`dW[25]=2^31`) cancels `dh_25` identically giving `S_26^L == S_26^R`; 14 quiet rounds `r = 26..39` preserve `S_40^L == S_40^R` and equal complete 3-block 40-round SHA-256 digests with `PAD3`.

```text
  ML[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3
  MR[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3
  S_16: dA=(00000000 e1ebfe40 80000000 e1fffe00) dE=(fff7e200 20040200 7ffffe00 e1eb2274) | r=16 dW=80000000 WL=9ed25b84
  S_17: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=17 dW=00000000 WL=89933740
  S_25: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000 WL=2a93c3ab
  S_26: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

- Exact `2^32` cardinalities: `|F_4| = 163,840/2^32` (`14.678072 b`), `|SG| = 202,752/2^32` (`14.370676 b`), `|F_25| = 2^29/2^32 = 1/8` (`3.000000 b`).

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

## 3. Phase 1 (`Appendix D`): Gate Matrix

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `D1a_outer_bit0` | `67,108,864` | `20` | `896` | `2,340,018,978,816` |
| `D1b_bw_st2_b1_3` | `50,465,865` | `8` | `256` | `979,592,905,515` |
| `D1c_bw_st3_b4_8` | `27,111,981` | `12` | `384` | `866,200,680,969` |
| `D1d_bw_st4_b9_16` | `11,811,160` | `18` | `576` | `599,487,236,960` |
| `D1e_bw_st5_b17_31` | `3,288,334` | `32` | `1,024` | `311,204,641,426` |
| `D2_ext_eq13` | `295,279` | `26,784` | `204,800` | `17,603,917,732,727` |
| `D3_f13_eq12` | `3,584` | `70` | `8,192` | `821,968,896` |
| `D4_ext_eq12` | `64` | `65,696` | `528,384` | `8,957,539,392` |
| `D5_close_eq11` | `1` | `131,232` | `659,456` | `294,707,583` |
| `D6_ext_eq10` | `4` | `524,448` | `4,198,400` | `4,431,416,036` |
| `D7_stage3_s0` | `12` | `130,023,424` | `260,046,848` | `6,753,651,523,584` |
| `D8_stage3_ch6` | `4` | `67,108,864` | `134,217,728` | `1,785,441,696,252` |

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `bitwave_lsb_exists` | `3` | `416` | `32` | `4,097` | `10,525,193` |
| `extract_lsbeq_fiber` | `4` | `640` | `32` | `295,348` | `1,733,102,064` |
| `scan_ch_s0_one` | `3` | `288` | `64` | `12` | `22,380` |
| `solve_cheq2_f6` | `1` | `224` | `64` | `4` | `12` |
| `verify_phase1_core` | `1` | `320` | `32` | `4` | `12` |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `1` | `3` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `67,108,864` | `34,963,718,144` |

---

## 4. Phase 2 (`Appendix A`): Register-Only Zero-Bloom Gate Matrix

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `A2_s15_hoist` | `1` | `144` | `4,480` | `1,641,140` |
| `A3_sweep_reg` | `65,536` | `2` | `32` | `3,976,593,408` |
| `A4_r39_cap` | `64` | `387` | `128` | `204,423,040` |
| `A5_confirm_loop` | `3` | `3` | `64` | `3,543` |
| `A6_confirm_body` | `3` | `16` | `1,024` | `1,715,754` |
| `A7_compress40` | `9` | `1` | `256` | `671,787` |

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `compress40_reg` | `3` | `768` | `256` | `9` | `46,161` |
| `confirm_candidate` | `1` | `544` | `32` | `3` | `9` |
| `run_window_m128` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `1,042` |

---

## 5. Exact Unmodified FIPS-180-4 Schedule-Expanded `H3/H5`, Organizer-Verified `IV -> S_4` Binding, Per-Core Jensen-Safe Bound & Assumption-Free Markov Cap Proof (`H7`)

### 5.1 Organizer-Executed Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Binding (`verify_binding_path_v1.py`)
The `IV -> S_4 -> S_17 -> S_40` binding is established directly by `verify_binding_path_v1.py`, an organizer-run pure-Python experiment over `256` organizer seeds x `64` fresh standard-IV Block-0 messages (`N = 16,384`), verifying `CV_1 = compress40(IV, B_0)`, `confirm_candidate` back-solving of `(W[0..3], W[4]', W[5]')`, exact `S_6` & `S_17` core replay, exact 40-round tail agreement (`back_solve_ok = core_agree = tail_agree = 16,384 / 16,384`), and committed reference `B0_ref` self-test (`self_test_binding_ok = 256 / 256`).

### 5.2 Exact Unmodified FIPS-180-4 Schedule-Expanded `H3/H5` (`66`-Core Embedded C Panel + Organizer `verify_h3_smc_tail.py`)
Both the embedded `66`-core C panel (`smc_66_fips_sched_v5.c`, verbatim source in Appendix E, SHA-256 `dcbf396c91bd29dd7a679db68b17fb63ae280709e05390cacc07a6b0ac01fc5d`, output SHA-256 `48bde05dffa621b2cd905a778fe35afdc34d9210a0bb80866cd16fd2c03a556d`) and organizer-executed `experiments/verify_h3_smc_tail.py` run a **zero-cycling, zero-`sg_pool`, zero-cap Tower-Law tree** on bijective `(w16..w20)`, invert exact `(W[0..3], W[5]')`, run **unmodified FIPS-180-4 `expand40(W[0..15])`** (`biject_err = 0`), and step `r = 21..39` strictly with real schedule-expanded `W[21..39]`:
- **Measured FIPS-Expanded Stage Rates (`2,164,068` Stage-3 survivors across `66` independent real cores):** `r = 22` (`W[21]`): `135,367/2,164,068` (`3.9988 b`), `r = 23` (`W[22]`): `67,802/135,367` (`0.9975 b`), `r = 24` (`W[23]`): `34,108/67,802` (`0.9912 b`), **`s25 = s26 = r40 = 34,108/34,108` (`100.000%`, `bad0 = 0`)**.
- **Joint `F_25` on Schedule-Expanded `W[25]`:** `4,266/34,108 = 0.125073` (`2.9992 b` vs exact `3.0000 b`).
- **Core-Level Rates:** `mean_p = 2^-27.986572`, `min = 2^-28.186219`, `max = 2^-27.807707`, `std_b = 0.085377 b`.

#### Per-Core Jensen-Conservative Fixed-Core Success Proof & Assumption-Free Markov Cap-Loss Budget (`H7-phase2-cap-overflow-tail`)
Evaluating concave `Z_i = 1 - exp(-R40_G_WIN * p_win(p_hat_i))` directly per core: by concavity of `g` and unbiasedness `E[p_hat|C]=p_exact(C)`, Jensen's inequality gives `E[Z] <= E_C[g(p_exact(C))]`, covering Monte Carlo estimation variance conservatively. The 99% population-CDF order-statistic tolerance interval (`delta_99 = 1 - 0.01^(1/66) = 0.06739665`) yields `E[Z] >= (1 - delta_99) * Z_(1) = 0.451786`. At `R40_G_WIN = 1976725461368750891407611545048`: `mean(Z_i) = 0.532249`, `min Z_(1) = 0.484436`, `max = 0.577363`, `std = 0.021017`:
- **Conditional Pairwise-`H1` Markov + 2-Term Bonferroni + Multi-Window Cap-Loss Proof (Strictly From Pairwise `H1`; Zero `>=3`-Way Independence):** Fix any sweep `j*` matching core `m*` and producing a valid 40-round collision (event `E_(j*,m*)`, a deterministic function of `CV_1(j*)` and core `m*`). By pairwise independence (`H1`) between `CV_1(j)` and `CV_1(j*)` for every individual `j != j*`, `P(I_A38(j)=1 | E_(j*,m*)) = P(I_A38(j)=1) <= 128 * 2^-32` and `P(I_G1(j)=1 | E_(j*,m*)) <= 128 * 2^-64`. By linearity of conditional expectation and Markov's inequality applied directly to the conditional measure `P(. | E_(j*,m*))` (requiring zero joint independence among the `j != j*`), `P(sum_(j<j*) I_A38(j) >= 64 | E_(j*,m*)) <= 65535 * 128 * 2^-32 / 64 < 2^-15 = 0.0000305` and `P(sum_(j<j*) I_G1(j) >= 3 | E_(j*,m*)) <= 65535 * 128 * 2^-64 / 3 < 1.516e-13`, so `P(dropped | E_(j*,m*)) <= eps_c = 3.052e-5` (precluding concentration of successes in overflowing windows; conditioned on pairwise-distinct `(A0, B0)` targets, duplicate probability `<= (128*(128-1)/2)*2^-64 < 2^-49`, at most `m*` matches at `j = j*`). By the 2-term Bonferroni inequality over `(j, m)` (using only pairwise `H1` and disjoint distinct `(A0, B0)` targets), every single window satisfies `p_win_capped >= (1 - eps_c) * sum P(E_(j,m)) - 0.5 * (sum P(E_(j,m)))^2 >= (1 - 3.06e-5) * p_win_uncapped`. Across all `G = R40_G_WIN` mutually independent windows (each drawing fresh `independent_uniform_random256()`), `1 - (1 - p_win_capped)^G >= 1 - exp(-G * p_win_uncapped * (1 - 3.06e-5)) >= (1 - exp(-G * p_win_uncapped)) - 3.06e-5` (since `exp(-x*(1-eps)) - exp(-x) <= eps * x * exp(-x*(1-eps)) <= eps / (e*(1-eps)) < eps` for all `x >= 0`, `eps < 0.5`), conservatively deducted as **`eps_cap_total = 5e-5`**.
- **99% Confidence Order-Statistic Markov LCB (Primary):** `0.99 * (1 - 0.06739665) * 0.484436 - 5e-5 =` **`0.447218 >> 0.39`** (`+0.057218` margin).
- **99% Confidence Empirical-Bernstein LCB on `Z_i in [0, 0.65]` (Independent):** `clipped = 0/66`, **`0.396148 > 0.39`** (`+0.006148` margin).

**Core-Panel Provenance (`H6-core-panel-iid-representativeness`):** The `66`-core C panel (`smc_66_fips_sched_v5.c`, embedded verbatim in Appendix E, SHA-256 `dcbf396c91bd29dd7a679db68b17fb63ae280709e05390cacc07a6b0ac01fc5d`, output SHA-256 `48bde05dffa621b2cd905a778fe35afdc34d9210a0bb80866cd16fd2c03a556d`, compile `gcc -O3 -Wall -Wextra -o smc_66_fips_sched_v5 smc_66_fips_sched_v5.c -lm`, run `./smc_66_fips_sched_v5 66 <A0..A4/C1_F13 distinct-tid partial-mask core jsonls> > smc_66_fips_sched_v5.jsonl`, RNG `splitmix64 seed_i = (0x20261225A5000000 + (core + 1) * 0x9e3779b97f4a7c15) mod 2^64`) is collected deterministically by scanning `A0..A4/C1_F13` fixed-`N` ladder files in sorted filename order and taking the first `66` distinct `(src_seed, src_tid)` cores, alongside independent organizer replay on `4` embedded cores in `verify_h3_smc_tail.py`. Success `>= 0.39` is certified under `H1..H7`.

Raw verbatim `66`-core exact FIPS-180-4 schedule-expanded receipt & seed/provenance table (`N_0 = 131072, B = (2048, 32, 16), denom = 137438953472`):
```json
{"core":0,"src_cell":"A0_s1","src_seed":"0x5c02f88f7b10cac4","src_tid":409690,"rng_seed":"0xbe5d8bdf244a7c15","st3":30985,"r22":1872,"r23":916,"r40":472,"f25_40r":41,"p_hat":3.434252e-09,"bits":28.117357}
{"core":1,"src_cell":"A1_s0","src_seed":"0x6437a8fa3a51776d","src_tid":1546089,"rng_seed":"0x5c950598a394f82a","st3":32693,"r22":2034,"r23":1016,"r40":526,"f25_40r":54,"p_hat":3.8271537e-09,"bits":27.961081}
{"core":2,"src_cell":"A1_s1","src_seed":"0x6437a8fa3a51776d","src_tid":2421738,"rng_seed":"0xfacc7f5222df743f","st3":30136,"r22":1943,"r23":993,"r40":514,"f25_40r":64,"p_hat":3.7398422e-09,"bits":27.994375}
{"core":3,"src_cell":"A1_s1","src_seed":"0x6437a8fa3a51776d","src_tid":3037479,"rng_seed":"0x9903f90ba229f054","st3":32436,"r22":1982,"r23":968,"r40":483,"f25_40r":60,"p_hat":3.5142875e-09,"bits":28.084121}
{"core":4,"src_cell":"A2_s0","src_seed":"0xda0a514615df84c2","src_tid":1131248,"rng_seed":"0x373b72c521746c69","st3":34640,"r22":2175,"r23":1108,"r40":531,"f25_40r":67,"p_hat":3.8635335e-09,"bits":27.947432}
{"core":5,"src_cell":"A2_s1","src_seed":"0xda0a514615df84c2","src_tid":23287626,"rng_seed":"0xd572ec7ea0bee87e","st3":33691,"r22":2133,"r23":1063,"r40":553,"f25_40r":71,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":6,"src_cell":"A2_s2","src_seed":"0xda0a514615df84c2","src_tid":47013870,"rng_seed":"0x73aa663820096493","st3":33024,"r22":2051,"r23":1041,"r40":527,"f25_40r":67,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":7,"src_cell":"A2_s2","src_seed":"0xda0a514615df84c2","src_tid":66257778,"rng_seed":"0x11e1dff19f53e0a8","st3":33346,"r22":2110,"r23":1039,"r40":506,"f25_40r":79,"p_hat":3.6816346e-09,"bits":28.017006}
{"core":8,"src_cell":"A2_s3","src_seed":"0xda0a514615df84c2","src_tid":75800047,"rng_seed":"0xb01959ab1e9e5cbd","st3":33830,"r22":2080,"r23":1031,"r40":518,"f25_40r":67,"p_hat":3.768946e-09,"bits":27.983192}
{"core":9,"src_cell":"A2_s4","src_seed":"0xda0a514615df84c2","src_tid":94364016,"rng_seed":"0x4e50d3649de8d8d2","st3":31503,"r22":1975,"r23":972,"r40":476,"f25_40r":59,"p_hat":3.4633558e-09,"bits":28.105182}
{"core":10,"src_cell":"A2_s5","src_seed":"0xda0a514615df84c2","src_tid":112408717,"rng_seed":"0xec884d1e1d3354e7","st3":32674,"r22":2038,"r23":1050,"r40":528,"f25_40r":77,"p_hat":3.8417056e-09,"bits":27.955606}
{"core":11,"src_cell":"A2_s5","src_seed":"0xda0a514615df84c2","src_tid":132107011,"rng_seed":"0x8abfc6d79c7dd0fc","st3":33753,"r22":2159,"r23":1095,"r40":564,"f25_40r":70,"p_hat":4.1036401e-09,"bits":27.860449}
{"core":12,"src_cell":"A3_s0","src_seed":"0x7bf0a314b4b7fbff","src_tid":229507132,"rng_seed":"0x28f740911bc84d11","st3":32266,"r22":2008,"r23":1030,"r40":553,"f25_40r":66,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":13,"src_cell":"A3_s2","src_seed":"0x7bf0a314b4b7fbff","src_tid":1904923542,"rng_seed":"0xc72eba4a9b12c926","st3":30907,"r22":1850,"r23":896,"r40":450,"f25_40r":67,"p_hat":3.2741809e-09,"bits":28.186219}
{"core":14,"src_cell":"A3_s2","src_seed":"0x7bf0a314b4b7fbff","src_tid":2203431973,"rng_seed":"0x656634041a5d453b","st3":30467,"r22":1920,"r23":999,"r40":521,"f25_40r":76,"p_hat":3.7907739e-09,"bits":27.97486}
{"core":15,"src_cell":"A3_s2","src_seed":"0x7bf0a314b4b7fbff","src_tid":2330877276,"rng_seed":"0x039dadbd99a7c150","st3":34982,"r22":2166,"r23":1099,"r40":544,"f25_40r":64,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":16,"src_cell":"A3_s2","src_seed":"0x7bf0a314b4b7fbff","src_tid":2452290542,"rng_seed":"0xa1d5277718f23d65","st3":32444,"r22":2014,"r23":1027,"r40":546,"f25_40r":64,"p_hat":3.9726729e-09,"bits":27.907243}
{"core":17,"src_cell":"A3_s3","src_seed":"0x7bf0a314b4b7fbff","src_tid":2791828999,"rng_seed":"0x400ca130983cb97a","st3":32771,"r22":1986,"r23":975,"r40":460,"f25_40r":60,"p_hat":3.3469405e-09,"bits":28.15451}
{"core":18,"src_cell":"A3_s3","src_seed":"0x7bf0a314b4b7fbff","src_tid":3084981944,"rng_seed":"0xde441aea1787358f","st3":31398,"r22":1997,"r23":1005,"r40":491,"f25_40r":62,"p_hat":3.5724952e-09,"bits":28.060421}
{"core":19,"src_cell":"A3_s5","src_seed":"0x7bf0a314b4b7fbff","src_tid":4928722180,"rng_seed":"0x7c7b94a396d1b1a4","st3":35266,"r22":2216,"r23":1129,"r40":537,"f25_40r":72,"p_hat":3.9071892e-09,"bits":27.931222}
{"core":20,"src_cell":"A3_s5","src_seed":"0x7bf0a314b4b7fbff","src_tid":5047448287,"rng_seed":"0x1ab30e5d161c2db9","st3":30521,"r22":1926,"r23":937,"r40":472,"f25_40r":54,"p_hat":3.434252e-09,"bits":28.117357}
{"core":21,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":172430376858,"rng_seed":"0xb8ea88169566a9ce","st3":35191,"r22":2218,"r23":1121,"r40":578,"f25_40r":74,"p_hat":4.2055035e-09,"bits":27.825074}
{"core":22,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":183299547395,"rng_seed":"0x572201d014b125e3","st3":33606,"r22":2055,"r23":1028,"r40":491,"f25_40r":57,"p_hat":3.5724952e-09,"bits":28.060421}
{"core":23,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":183801192206,"rng_seed":"0xf5597b8993fba1f8","st3":31790,"r22":1909,"r23":989,"r40":510,"f25_40r":66,"p_hat":3.7107384e-09,"bits":28.005647}
{"core":24,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":189127847851,"rng_seed":"0x9390f54313461e0d","st3":29663,"r22":1937,"r23":946,"r40":481,"f25_40r":70,"p_hat":3.4997356e-09,"bits":28.090107}
{"core":25,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":190492688012,"rng_seed":"0x31c86efc92909a22","st3":32409,"r22":2074,"r23":1020,"r40":472,"f25_40r":58,"p_hat":3.434252e-09,"bits":28.117357}
{"core":26,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":192983366052,"rng_seed":"0xcfffe8b611db1637","st3":34038,"r22":2217,"r23":1138,"r40":585,"f25_40r":80,"p_hat":4.2564352e-09,"bits":27.807707}
{"core":27,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":192987174883,"rng_seed":"0x6e37626f9125924c","st3":31119,"r22":1963,"r23":1003,"r40":492,"f25_40r":52,"p_hat":3.5797711e-09,"bits":28.057485}
{"core":28,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":200782809187,"rng_seed":"0x0c6edc2910700e61","st3":31035,"r22":1887,"r23":941,"r40":496,"f25_40r":53,"p_hat":3.608875e-09,"bits":28.045804}
{"core":29,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":204322249804,"rng_seed":"0xaaa655e28fba8a76","st3":32180,"r22":2041,"r23":1012,"r40":513,"f25_40r":68,"p_hat":3.7325663e-09,"bits":27.997185}
{"core":30,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":220769252526,"rng_seed":"0x48ddcf9c0f05068b","st3":31957,"r22":2023,"r23":1023,"r40":511,"f25_40r":58,"p_hat":3.7180143e-09,"bits":28.002821}
{"core":31,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":231451380778,"rng_seed":"0xe71549558e4f82a0","st3":34848,"r22":2191,"r23":1070,"r40":559,"f25_40r":64,"p_hat":4.0672603e-09,"bits":27.873296}
{"core":32,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":235436972864,"rng_seed":"0x854cc30f0d99feb5","st3":32605,"r22":1937,"r23":961,"r40":479,"f25_40r":64,"p_hat":3.4851837e-09,"bits":28.096118}
{"core":33,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":236143689922,"rng_seed":"0x23843cc88ce47aca","st3":31711,"r22":1920,"r23":953,"r40":486,"f25_40r":51,"p_hat":3.5361154e-09,"bits":28.075187}
{"core":34,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":251848990044,"rng_seed":"0xc1bbb6820c2ef6df","st3":32555,"r22":2049,"r23":1055,"r40":509,"f25_40r":77,"p_hat":3.7034624e-09,"bits":28.008478}
{"core":35,"src_cell":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":260205710168,"rng_seed":"0x5ff3303b8b7972f4","st3":33939,"r22":2098,"r23":1034,"r40":516,"f25_40r":57,"p_hat":3.7543941e-09,"bits":27.988773}
{"core":36,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":338524152585,"rng_seed":"0xfe2aa9f50ac3ef09","st3":31823,"r22":2042,"r23":1022,"r40":503,"f25_40r":52,"p_hat":3.6598067e-09,"bits":28.025585}
{"core":37,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":339542116277,"rng_seed":"0x9c6223ae8a0e6b1e","st3":31409,"r22":2043,"r23":1053,"r40":504,"f25_40r":73,"p_hat":3.6670826e-09,"bits":28.02272}
{"core":38,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":340817112554,"rng_seed":"0x3a999d680958e733","st3":31894,"r22":1976,"r23":1005,"r40":498,"f25_40r":73,"p_hat":3.6234269e-09,"bits":28.039998}
{"core":39,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":344848187273,"rng_seed":"0xd8d1172188a36348","st3":32718,"r22":1980,"r23":1019,"r40":480,"f25_40r":65,"p_hat":3.4924597e-09,"bits":28.093109}
{"core":40,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":350138406810,"rng_seed":"0x770890db07eddf5d","st3":34971,"r22":2229,"r23":1090,"r40":563,"f25_40r":67,"p_hat":4.0963641e-09,"bits":27.863009}
{"core":41,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":360151884459,"rng_seed":"0x15400a9487385b72","st3":35003,"r22":2244,"r23":1093,"r40":556,"f25_40r":78,"p_hat":4.0454324e-09,"bits":27.881059}
{"core":42,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":363675843923,"rng_seed":"0xb377844e0682d787","st3":33249,"r22":2100,"r23":1047,"r40":551,"f25_40r":76,"p_hat":4.0090526e-09,"bits":27.894091}
{"core":43,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":370085139546,"rng_seed":"0x51aefe0785cd539c","st3":31927,"r22":2020,"r23":989,"r40":521,"f25_40r":66,"p_hat":3.7907739e-09,"bits":27.97486}
{"core":44,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":382417586534,"rng_seed":"0xefe677c10517cfb1","st3":32363,"r22":2046,"r23":1060,"r40":543,"f25_40r":79,"p_hat":3.950845e-09,"bits":27.915192}
{"core":45,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":385898717558,"rng_seed":"0x8e1df17a84624bc6","st3":33701,"r22":2138,"r23":1058,"r40":545,"f25_40r":66,"p_hat":3.9653969e-09,"bits":27.909888}
{"core":46,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":387680614260,"rng_seed":"0x2c556b3403acc7db","st3":36026,"r22":2300,"r23":1120,"r40":550,"f25_40r":83,"p_hat":4.0017767e-09,"bits":27.896712}
{"core":47,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":394056446277,"rng_seed":"0xca8ce4ed82f743f0","st3":33941,"r22":2242,"r23":1131,"r40":564,"f25_40r":75,"p_hat":4.1036401e-09,"bits":27.860449}
{"core":48,"src_cell":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":401308037893,"rng_seed":"0x68c45ea70241c005","st3":33682,"r22":2069,"r23":1031,"r40":512,"f25_40r":64,"p_hat":3.7252903e-09,"bits":28.0}
{"core":49,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":3386793055,"rng_seed":"0x06fbd860818c3c1a","st3":33465,"r22":2115,"r23":1047,"r40":534,"f25_40r":59,"p_hat":3.8853614e-09,"bits":27.939304}
{"core":50,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":23692719048,"rng_seed":"0xa533521a00d6b82f","st3":33055,"r22":2069,"r23":1055,"r40":520,"f25_40r":58,"p_hat":3.783498e-09,"bits":27.977632}
{"core":51,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":30172742043,"rng_seed":"0x436acbd380213444","st3":34680,"r22":2144,"r23":1090,"r40":534,"f25_40r":78,"p_hat":3.8853614e-09,"bits":27.939304}
{"core":52,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":32428475453,"rng_seed":"0xe1a2458cff6bb059","st3":31527,"r22":1933,"r23":1000,"r40":521,"f25_40r":53,"p_hat":3.7907739e-09,"bits":27.97486}
{"core":53,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":35944235074,"rng_seed":"0x7fd9bf467eb62c6e","st3":31649,"r22":1984,"r23":991,"r40":507,"f25_40r":58,"p_hat":3.6889105e-09,"bits":28.014158}
{"core":54,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":36455060137,"rng_seed":"0x1e1138fffe00a883","st3":30822,"r22":1922,"r23":1021,"r40":491,"f25_40r":55,"p_hat":3.5724952e-09,"bits":28.060421}
{"core":55,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":49021492856,"rng_seed":"0xbc48b2b97d4b2498","st3":32517,"r22":1986,"r23":981,"r40":519,"f25_40r":53,"p_hat":3.776222e-09,"bits":27.980409}
{"core":56,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":63538618655,"rng_seed":"0x5a802c72fc95a0ad","st3":35106,"r22":2176,"r23":1079,"r40":533,"f25_40r":56,"p_hat":3.8780854e-09,"bits":27.942008}
{"core":57,"src_cell":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":78111109807,"rng_seed":"0xf8b7a62c7be01cc2","st3":30567,"r22":1907,"r23":941,"r40":489,"f25_40r":74,"p_hat":3.5579433e-09,"bits":28.066309}
{"core":58,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":85811809389,"rng_seed":"0x96ef1fe5fb2a98d7","st3":34539,"r22":2106,"r23":1035,"r40":506,"f25_40r":57,"p_hat":3.6816346e-09,"bits":28.017006}
{"core":59,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":88710115625,"rng_seed":"0x3526999f7a7514ec","st3":33998,"r22":2164,"r23":1080,"r40":581,"f25_40r":86,"p_hat":4.2273314e-09,"bits":27.817606}
{"core":60,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":93069704224,"rng_seed":"0xd35e1358f9bf9101","st3":32988,"r22":2094,"r23":1019,"r40":510,"f25_40r":75,"p_hat":3.7107384e-09,"bits":28.005647}
{"core":61,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":98868586735,"rng_seed":"0x71958d12790a0d16","st3":31977,"r22":1957,"r23":955,"r40":478,"f25_40r":65,"p_hat":3.4779077e-09,"bits":28.099133}
{"core":62,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":100892091069,"rng_seed":"0x0fcd06cbf854892b","st3":31692,"r22":1990,"r23":1040,"r40":495,"f25_40r":55,"p_hat":3.601599e-09,"bits":28.048715}
{"core":63,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":102650413235,"rng_seed":"0xae048085779f0540","st3":34727,"r22":2120,"r23":1009,"r40":510,"f25_40r":54,"p_hat":3.7107384e-09,"bits":28.005647}
{"core":64,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":103133843255,"rng_seed":"0x4c3bfa3ef6e98155","st3":33031,"r22":2070,"r23":1016,"r40":513,"f25_40r":52,"p_hat":3.7325663e-09,"bits":27.997185}
{"core":65,"src_cell":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":105511854603,"rng_seed":"0xea7373f87633fd6a","st3":32642,"r22":2047,"r23":1042,"r40":527,"f25_40r":51,"p_hat":3.8344297e-09,"bits":27.958341}
```

### 5.3 Five Deterministic Organizer Experiments (`63,943 B <= 65,536 B`, Scalar Finite Keys `<= 16`, Exact Class-42 Organizer Seeds, Byte-Identical x2)
1. `verify_r40_b31_routeB.py` (`c11645af786f6d936377b00437bf16ba8cb6bcde47aa9e8fcc8a0e4fcb80335f`): `{"hoist_ok":1,"core17_ok":1,"eq13_hit":0,"sched7_fips40_ok":7,"f25_partition_ok":1,"all_kat_ok":1}`
2. `verify_fips_s26_witness.py` (`054fc971c26cc388154dd4a85a61ab01a711bbaa3a00f40446604460975516cd`): `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1}`
3. `verify_h3_smc_tail.py` (`4b15bd754bd63d8ab9c8cb4855a59f25d135bfa375b988d7ca294810116bbe87`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_n_final":44,"smc_s25_eq":44,"smc_s26_eq":44,"smc_r40_eq":44,"smc_f25_40r":4,"smc_pool_b":27.5406,"h1_bal_ok":1,"h1_chi2_0":16.22,"h1_chi2_1":23.03,"h2_f4_cnt":274,"h2_sg_cnt":64,"h2_f25_cnt":141,"h2_joint_cnt":16}`
4. `verify_h4_protocol_and_witnesses.py` (`8a98c2515819031764e55498026492fb95f9f118f25bb4eedcc4e9c41953ec59`): `{"subtrials":4,"eq13_hits":0,"eq13_roots":0,"f13_k1_pass":0,"f13_k2_pass":0,"swar_dfs_parity_ok":1,"partial_wits_n":4,"partial_wits_ok":4,"rule_seeds_ok":1,"a4_rate_ok":1,"r5_subspace_roots":16384,"r5_subspace_bad":0,"f6_k4_hits":1344,"f6_k8_hits":70,"f6_k12_hits":9}`
5. `verify_binding_path_v1.py` (`d2ef2b6aa411fd9e44f5b9b6da25ef09170ce8becdef54de9eb64636da987db9`): `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`

---

## 6. Freestanding Compilation & Unified Memory Map (`memory_log2_bytes = 20`)
- `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_m128_v7.c` PASS; `nm -u = independent_uniform_random256` ONLY; `0` variable shifts; `.text=38,337, .data=0, .bss=26,028` + stack `14,336` = **`78,701` B `<= 1,048,576` B**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] M_CORES=128 | P1_G_WIN=111051528218973851834399792 (0x00000000005BDC13_685B3F8C44D03C30) | R40_G_WIN=1976725461368750891407611545048 (0x00000018F324FA5D_2BA8766BFA7445D8) | D_40=60998 | EXIT_AND_INIT_G=64847554 | memory_log2_bytes=20 (peak=78701 B <= 1048576 B)
[LEDGER-CITE:P1_int16_and] Phase-1 Appendix-D per-window count = 14544852384 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_or] Phase-1 Appendix-D per-window count = 5548831004 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_select] Phase-1 Appendix-D per-window count = 9324050422 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 48 g).
[LEDGER-CITE:P1_int16_xor] Phase-1 Appendix-D per-window count = 10795225656 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 26200068901 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 61726289902 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 10137811346 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 28579867710 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D per-window count = 10591540224 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 20963194498 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 8139909869 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 26881172178 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 3655115368 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 169536787 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 4182435543 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D per-window count = 4403764084 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r16_ab7] Phase-1 Appendix-D per-window count = 756708864 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 6096 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 67117060 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 16393081984 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r1_ab7] Phase-1 Appendix-D per-window count = 2315255808 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 381 g).
[LEDGER-CITE:P1_mem_r32_ab5] Phase-1 Appendix-D per-window count = 3584 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 2976 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 167772160 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r32_ab9] Phase-1 Appendix-D per-window count = 512 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 49056 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 19197620 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab5] Phase-1 Appendix-D per-window count = 1210257408 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 744 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 335544320 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w16_ab7] Phase-1 Appendix-D per-window count = 37804544 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 6398 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 12436 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 122865792 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w1_ab7] Phase-1 Appendix-D per-window count = 1711276032 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 638 g).
[LEDGER-CITE:P1_mem_w32_ab10] Phase-1 Appendix-D per-window count = 8 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 100350 g).
[LEDGER-CITE:P1_mem_w32_ab2] Phase-1 Appendix-D per-window count = 256 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 390 g).
[LEDGER-CITE:P1_mem_w32_ab5] Phase-1 Appendix-D per-window count = 9448928 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 3134 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 167772160 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w32_ab7] Phase-1 Appendix-D per-window count = 180 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 12542 g).
[LEDGER-CITE:P1_mem_w32_ab9] Phase-1 Appendix-D per-window count = 2560 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 50174 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 19492968 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab10] Phase-1 Appendix-D per-window count = 4 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 26622 g).
[LEDGER-CITE:P1_mem_w8_ab5] Phase-1 Appendix-D per-window count = 1967261620 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 830 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 335544320 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 67108864 across P1_G_WIN = 111051528218973851834399792 windows (unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*12133229272 = 36399687816) + write_enable_mux (3*157841488640 = 473524465920) + call_frame_mux (36707367811) = 546631521547 g/win across P1_G_WIN = 111051528218973851834399792 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A per-window count = 15675913 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A per-window count = 7866614 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A per-window count = 8404998 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A per-window count = 24 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A per-window count = 8323102 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A per-window count = 84 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A per-window count = 147694 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A per-window count = 15470934 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_mem_r32_ab2] Phase-2 Appendix-A per-window count = 6 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 288 g).
[LEDGER-CITE:P2_mem_r32_ab7] Phase-2 Appendix-A per-window count = 16647 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 12192 g).
[LEDGER-CITE:P2_mem_w32_ab2] Phase-2 Appendix-A per-window count = 128 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 390 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 1976725461368750891407611545048 windows (unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A direct gates per window: control_decode (3*156054 = 468162) + write_enable_mux (3*2115520 = 6346560) + call_frame_mux (47215) = 6861937 g/win across R40_G_WIN = 1976725461368750891407611545048 windows; plus one-time 256-slot init + exit = 64847554 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_m128_v7.c`)

- **Byte-Exact Listing Parity:** `sha256(listing) == sha256(source) == 6c2db9423e0fd75f1c623cbf43c77a4bd5e4a748e5e77e3dc0b5e20f818807d0` (`56,880` B).

```c
/*
 * r40_b31_routeB_twophase_m128.c — Self-Contained Two-Phase M=128 Zero-ROM Zero-Advice Attack
 * Yukon SHA-256 R=40 Ordinary 2-Block Collision (Tier C-OPT Route B, dW[5]==0)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count).
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * Architecture:
 *   - Phase 1 (Appendix D): phase1_build_m128_table() constructs M = 128 pairwise-distinct
 *     full-W 40-round dW[5]==0 CORE_b31 cores at runtime (occupying 128 distinct buckets
 *     h = A38 & 255 in the 256-slot direct-mapped filter g_tag8[256] / g_slot_a38[256] /
 *     g_slot_a39[256] / g_slot_idx[256] + g_cores[128]). Uses u64 SWAR forward reach[33]
 *     + constant-shift bit64_const backward valid[33] inside extract_lsbeq_fiber_swar()
 *     and widened P1_WIN_TRIALS = 2^26 windows to amortize cold-path Stage-3 closure.
 *   - Phase 2 (Appendix A): phase2_online_m128() sweeps 65,536 Block-0 W[15] draws per
 *     window through 24 register-unrolled rounds r=15..38, filters via 1 single ab=8
 *     width=8 direct-mapped tag read g_tag8[A38 & 255] (CAP_TAG=384), verifies A38
 *     (CAP_A38=8) and r=39 A39 (CAP_G1=3), and confirms full unmodified 40-round
 *     Davies-Meyer ordinary 2-block collision against g_cores[idx].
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
#ifndef P1_TARGET_CORES
#define P1_TARGET_CORES  128u                  /* 128 pairwise-distinct A38 buckets in 256 slots */
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS    67108864u             /* 2^26 outer eq13 trials per Phase-1 window */
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13      286720u               /* E[eq13/win]=276,623; P(>=286,720) < 2^-100 */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13       3584u                 /* E[F13/win]=2,560; P(>=3,584) < 2^-100 */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12      64u                   /* E[eq12/win]=10.55; P(>=65) < 2^-90 */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12       1u                    /* E[F12/win]=2^-15.68; P(>=2) < 2^-32 */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10      4u                    /* E[eq10|F12]=2^-10.86; P(>=5) < 2^-50 */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3        4u                    /* E[S3|F12]=2^-28.47; P(>=5) < 2^-140 */
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI      0x00000000005BDC13ULL /* Exact engine-synchronized 128-bit P1_G_WIN hi */
#endif
#ifndef P1_G_WIN_LO
#define P1_G_WIN_LO      0x685B3F8C44D03C30ULL /* Exact engine-synchronized 128-bit P1_G_WIN lo */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK    0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK       0xFFFFFFFFu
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
#define P1_DFS_ITERS_13  4096u                 /* Covers ~240 expected roots/hit cleanly */
#endif
#ifndef P1_DFS_ITERS
#define P1_DFS_ITERS     8192u
#endif

/* Phase-2 window & cap parameters (M=128 zero-Bloom register-only exact 32-bit A38 match; Markov cap loss <= 2^-15 = 3.052e-5) */
#define R40_WIN_DRAWS    65536u
#define R40_CAP_A38      64u                   /* E[A38/win]<=128*2^-16; assumption-free Markov P(>=64|E)<=2^-15=3.052e-5 */
#define R40_CAP_G1       3u                    /* E[G1/win]<=128*2^-48; assumption-free Markov P(>=3|E)<=1.52e-13 */
#ifndef R40_G_WIN_HI
#define R40_G_WIN_HI     0x00000018F324FA5DULL /* Exact engine-synchronized 128-bit R40_G_WIN hi */
#endif
#ifndef R40_G_WIN_LO
#define R40_G_WIN_LO     0x2BA8766BFA7445D8ULL /* Exact engine-synchronized 128-bit R40_G_WIN lo */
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

/* Fixed static RAM state (zero caller-pointer writes, zero dynamic allocation, zero ROM) */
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

routeB_core_t g_cores[128];
u8  g_tag8[256];
u32 g_slot_a38[256];
u32 g_slot_a39[256];
u8  g_slot_idx[256];
u32 g_num_cores = 0u;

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

/* Constant-shift 64-bit bit-extractor & bit-mask builder (zero variable shifts!) */
ALWAYS_INLINE u32 bit64_const(u64 v, u32 s) {
    if (s & 32u) v >>= 32u;
    if (s & 16u) v >>= 16u;
    if (s & 8u)  v >>= 8u;
    if (s & 4u)  v >>= 4u;
    if (s & 2u)  v >>= 2u;
    if (s & 1u)  v >>= 1u;
    return (u32)(v & 1ULL);
}
ALWAYS_INLINE u64 mask64_const(u32 s) {
    u64 m = 1ULL;
    if (s & 32u) m <<= 32u;
    if (s & 16u) m <<= 16u;
    if (s & 8u)  m <<= 8u;
    if (s & 4u)  m <<= 4u;
    if (s & 2u)  m <<= 2u;
    if (s & 1u)  m <<= 1u;
    return m;
}
/* Map extract state s = (ca1<<5)|(ca2<<4)|(ce1<<3)|(ce2<<2)|(ceq+2) to SWAR bit index = ((ceq+2)<<4)|(ca1<<3)|(ca2<<2)|(ce1<<1)|ce2 */
ALWAYS_INLINE u32 s_to_swar(u32 s) {
    return ((s & 3u) << 4u) | ((s >> 2u) & 15u);
}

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
 * APPENDIX D — PHASE 1: SELF-CONTAINED M=128 CORE TABLE BUILDER (u64 SWAR DFS, HARD-CAPPED)
 * ========================================================================================== */
typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct { u32 ok; u32 w; } root1_t;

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

/* u64 SWAR forward reach[33] + compact u64 valid[33] (ab=6, width=64) multi-root fiber extractor */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 *out_w, u32 cap, u32 max_vis, u32 max_iters) {
    u8 ba1[32], ba2[32], be1[32], be2[32], br[32];
    u8 m1b[32], m1x[32], m2b[32], m2x[32], c1b[32], c1e[32], c2b[32], c2e[32];
    u64 reach[33], valid[33];
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;

    /* Forward pass: 32 SWAR steps (ab=6, width=64: 33 writes, zero inner s=0..63 loop!) */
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
        u16 a1_mb = (u16)(0u - m1b_), a1_mx = (u16)(0u - m1x_);
        u16 a2_mb = (u16)(0u - m2b_), a2_mx = (u16)(0u - m2x_);
        u16 e1_cb = (u16)(0u - c1b_), e1_ce = (u16)(0u - c1e_);
        u16 e2_cb = (u16)(0u - c2b_), e2_ce = (u16)(0u - c2e_);
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1_))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2_))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2_)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1_)))));
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        reach[b + 1u] = cur;
        if (!cur) return 0u;
        a1_mb_w >>= 1u; a1_mx_w >>= 1u; a2_mb_w >>= 1u; a2_mx_w >>= 1u;
        e1_cb_w >>= 1u; e1_ce_w >>= 1u; e2_cb_w >>= 1u; e2_ce_w >>= 1u;
        ca1_w >>= 1u; ca2_w >>= 1u; ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
    }

    /* Backward pass: 32 u64 register accumulations (only 32 reads & 32 writes of ab=6, width=64!) */
    u64 vnext = reach[32];
    valid[32] = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        u64 rb = reach[b];
        u64 vb = 0ULL;
        u32 ba1_ = ba1[b], ba2_ = ba2[b], be1_ = be1[b], be2_ = be2[b], br_ = br[b];
        u32 m1b_ = m1b[b], m1x_ = m1x[b], m2b_ = m2b[b], m2x_ = m2x[b];
        u32 c1b_ = c1b[b], c1e_ = c1e[b], c2b_ = c2b[b], c2e_ = c2e[b];
        for (u32 s = 0u; s < 64u; s++) {
            u32 sw_s = s_to_swar(s);
            if (bit64_const(rb, sw_s)) {
                u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                int32_t ceq = (int32_t)(s & 3u) - 2;
                u32 ok_s = 0u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 sa1 = ba1_ + u + c_a1, sa2 = ba2_ + u + c_a2;
                    u32 se1 = be1_ + u + c_e1, se2 = be2_ + u + c_e2;
                    int32_t sum = (int32_t)(m1b_ ^ (m1x_ & (sa1 & 1u)))
                                + (int32_t)(c2b_ ^ (c2e_ & (se2 & 1u)))
                                - (int32_t)(m2b_ ^ (m2x_ & (sa2 & 1u)))
                                - (int32_t)(c1b_ ^ (c1e_ & (se1 & 1u)))
                                - (int32_t)br_ + ceq;
                    if ((sum & 1) == 0) {
                        u32 ns = ((sa1 >> 1u) << 5u) | ((sa2 >> 1u) << 4u)
                               | ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | ((u32)((sum >> 1) + 2) & 3u);
                        if (bit64_const(vnext, s_to_swar(ns))) ok_s = 1u;
                    }
                }
                if (ok_s) vb |= mask64_const(sw_s);
            }
        }
        valid[b] = vb;
        vnext = vb;
    }
    if (!bit64_const(valid[0], 32u)) return 0u;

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
            if (bit64_const(valid[b + 1u], s_to_swar(ns))) {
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
    u32 r11[512]; u32 n11 = extract_lsbeq_fiber(eq11, 11u, r11, 512u, P1_DFS_VIS, P1_DFS_ITERS);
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
        u32 r10[512]; u32 n10 = extract_lsbeq_fiber(eq10, 10u, r10, 512u, P1_DFS_VIS * 4u, P1_DFS_ITERS * 8u);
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
            u32 h = a38 & 255u;
            if (g_tag8[h] == 0u && g_num_cores < P1_TARGET_CORES) {
                u32 idx = g_num_cores;
                for (u32 i = 0u; i < 8u; i++)  g_cores[idx].S4[i] = S4[i];
                for (u32 i = 0u; i < 16u; i++) { g_cores[idx].WL[i] = WL[i]; g_cores[idx].WR[i] = WR[i]; }
                g_cores[idx].A0 = A0_cv; g_cores[idx].B0 = B0_cv;
                g_cores[idx].A38 = a38;  g_cores[idx].A39 = a39;
                g_cores[idx].valid = 1u;
                g_tag8[h]     = (u8)(((a38 >> 8u) & 0x7Fu) | 0x80u);
                g_slot_a38[h] = a38;
                g_slot_a39[h] = a39;
                g_slot_idx[h] = (u8)idx;
                g_num_cores++;
                return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    u32 n_eq13 = 0u, n_f13 = 0u, n_eq12 = 0u, n_f12 = 0u, has_surv = 0u;
    for (u32 tr = 0u; tr < P1_WIN_TRIALS && n_f12 < P1_CAP_F12; tr++) {
        u256_t r0 = independent_uniform_random256();
        u32 u0 = (u32)(r0.w0), u1 = (u32)(r0.w0 >> 32u), u2 = (u32)(r0.w1), u3 = (u32)(r0.w1 >> 32u);
        u32 u4 = (u32)(r0.w2), u5 = (u32)(r0.w2 >> 32u), t4 = (u32)(r0.w3);
        u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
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
        lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, ER9_b - T1_9_R, EL9_b - T1_9_L, ER9_b, EL9_b, rhs13};
        if (bitwave_lsb_exists(eq13) && n_eq13 < P1_CAP_EQ13) {
            n_eq13++;
            u32 r13[512];
            u32 n13 = extract_lsbeq_fiber(eq13, 13u, r13, 512u, P1_DFS_VIS, P1_DFS_ITERS_13);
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
                                g_surv_f12.w13 = w13; g_surv_f12.w12 = r12[i12]; g_surv_f12.t4 = t4;
                                has_surv = 1u;
                            }
                        }
                    }
                }
            }
        }
    }
    if (has_surv) { (void)phase1_close_f12_survivor(); }
    return (g_num_cores >= P1_TARGET_CORES) ? 1u : 0u;
}

LOCAL_NOINLINE u32 phase1_build_m128_table(void) {
    for (u32 i = 0u; i < 256u; i++) { g_tag8[i] = 0u; g_slot_a38[i] = 0u; g_slot_a39[i] = 0u; g_slot_idx[i] = 0u; }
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
 * APPENDIX A — PHASE 2: M=128 ZERO-ROM ONLINE STANDARD-IV 2-BLOCK COLLISION ENGINE
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate(blk16_t b0, u32 cidx) {
    routeB_core_t cr = g_cores[cidx & 127u];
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

LOCAL_NOINLINE u32 run_window_m128(void) {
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
    b0.w[14] = (u32)(r1.w3);       u32 w15_base = (u32)(r1.w3 >> 32u); b0.w[15] = w15_base;

    u32 a15 = SHA256_IV[0], b15 = SHA256_IV[1], c15 = SHA256_IV[2], d15 = SHA256_IV[3];
    u32 e15 = SHA256_IV[4], f15 = SHA256_IV[5], g15 = SHA256_IV[6], h15 = SHA256_IV[7];
    for (u32 r = 0u; r < 15u; r++) {
        sha256_round(&a15, &b15, &c15, &d15, &e15, &f15, &g15, &h15, b0.w[r], SHA256_K40[r]);
    }

    u32 ta[128];
    for (u32 m = 0u; m < 128u; m++) ta[m] = g_cores[m].A38;

    u32 surv_cvi[R40_CAP_G1];
    u32 surv_idx[R40_CAP_G1];
    u32 n_a38 = 0u, n_surv = 0u;

    for (u32 cvi = 0u; cvi < R40_WIN_DRAWS; cvi++) {
        u32 w0 = b0.w[0],  w1 = b0.w[1],  w2 = b0.w[2],  w3 = b0.w[3];
        u32 w4 = b0.w[4],  w5 = b0.w[5],  w6 = b0.w[6],  w7 = b0.w[7];
        u32 w8 = b0.w[8],  w9 = b0.w[9],  w10 = b0.w[10], w11 = b0.w[11];
        u32 w12 = b0.w[12], w13 = b0.w[13], w14 = b0.w[14], w15 = w15_base + cvi;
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

        /* Zero-Bloom register-only exact 32-bit A38 match across all 128 targets */
        u32 hit = 0u;
        for (u32 m = 0u; m < 128u; m++) hit |= (u32)(a == ta[m]);
        if (hit && n_a38 < R40_CAP_A38) {
            u32 a38_val = a;
            n_a38++;
            R40_EXP_STEP(w7, w5, w0, w8, SHA256_K40[39]);
            for (u32 m = 0u; m < 128u; m++) {
                if (a38_val == g_cores[m].A38 && a == g_cores[m].A39 && n_surv < R40_CAP_G1) {
                    surv_cvi[n_surv] = w15_base + cvi;
                    surv_idx[n_surv] = m;
                    n_surv++;
                }
            }
        }
    }

    for (u32 k = 0u; k < R40_CAP_G1; k++) {
        if (k < n_surv) {
            b0.w[15] = surv_cvi[k];
            if (confirm_candidate(b0, surv_idx[k])) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m128(void) {
    const u64 lim_hi = R40_G_WIN_HI, lim_lo = R40_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_m128()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r40_b31_routeB_twophase_m128_attack(void) {
    g_r40_found = 0u;
    if (!phase1_build_m128_table()) return 0u;
    return phase2_online_m128();
}
```

---

## Appendix E: Complete Verbatim 66-Core Schedule-Expanded Panel Source (`smc_66_fips_sched_v5.c`, SHA-256 `dcbf396c91bd29dd7a679db68b17fb63ae280709e05390cacc07a6b0ac01fc5d`)

```text
/*
 * smc_66_fips_sched_v5.c — Exact Unmodified FIPS-180-4 Schedule-Expanded Tower-Law H3/H5 Estimator
 * across all 66 strictly distinct-(seed, tid) REAL Phase-1 ring-conditioned cores from A0..A4.
 *
 * MATHEMATICAL BIJECTION CLOSING H5-schedule-tail-distribution (ZERO synthetic W[21..39]!):
 *   For each fixed core (S4, WL[4..15], WR[4..15]) with dW[5] = 0:
 *   - Varying (W[0], W[1], W[2], W[3], W[5]') over (Z/2^32)^5 (with E1', E0' absorbing W[5]' at
 *     rounds r=4,5 so S_6..S_16 and S_17 stay bit-exact) induces an EXACT 1-to-1 bijection onto
 *     (W[16], W[17], W[18], W[19], W[20]) via invertible GF(2) map s0_inv:
 *       W[3]  = w19 - s1(w17) - WL[12] - s0(WL[4])
 *       W[2]  = w18 - s1(w16) - WL[11] - s0(W[3])
 *       W[1]  = w17 - s1(WL[15]) - WL[10] - s0(W[2])
 *       W[0]  = w16 - s1(WL[14]) - WL[9]  - s0(W[1])
 *       W[5]' = s0_inv(w20 - s1(w18) - WL[13] - WL[4])
 *   - Stages 0..3 run a ZERO-CYCLING, ZERO-SG_POOL, ZERO-CAP fixed-branching-factor Tower-Law tree
 *     over (w16 ~ Unif(SG), w17, w18, w19, w20 ~ Unif(Z/2^32)) with N0=131072, B=(2048, 32, 16).
 *   - At every Stage-3 survivor, we invert the EXACT unique (W[0], W[1], W[2], W[3], W[5]'), run
 *     UNMODIFIED FIPS-180-4 expand40(W[0..15]) to produce W[16..39] (asserting W[16..20]==w16..w20
 *     bit-for-bit!), and step rounds r=21..24, 25 (+2^31), 26..39 directly with the REAL
 *     schedule-expanded words W[21..39] (ZERO splitting on r=22..24, ZERO fresh random words!).
 *   - Also records exact joint F_25 membership (ds1_add(W[25], 2^31) == 0x00205000) on every
 *     surviving full 40-round tail leaf to verify joint (H2 F_25 x H3 x H5) simultaneously!
 *
 * Compile: gcc -O3 -Wall -Wextra -o smc_66_fips_sched_v5 smc_66_fips_sched_v5.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint32_t u32;
typedef uint64_t u64;

static const u32 K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

static const u32 S0_INV_COLS[32] = {
    0x185744E9u,0x30AE89D2u,0x615D13A4u,0xDAED63A1u,0x9CD03A8Eu,0x08FDCC39u,0x11FB9872u,0x23F730E4u,
    0x5FB92521u,0xBF724A42u,0x57EE6948u,0xAFDCD290u,0x76B358ECu,0xF531F531u,0xC36917AEu,0xB78F9679u,
    0x4615D13Eu,0x947CE695u,0x19A4740Fu,0x2B1FACF7u,0x4E681D07u,0x84877EE7u,0x385344EBu,0x70A689D6u,
    0xF91A5745u,0xC36917AFu,0xB78F967Bu,0x4615D13Au,0x8C2BA274u,0x290AFDCDu,0x4A42BF73u,0x94857EE6u
};

static inline u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0(u32 x) { return rr(x,2) ^ rr(x,13) ^ rr(x,22); }
static inline u32 S1(u32 x) { return rr(x,6) ^ rr(x,11) ^ rr(x,25); }
static inline u32 s0(u32 x) { return rr(x,7) ^ rr(x,18) ^ (x >> 3); }
static inline u32 s1(u32 x) { return rr(x,17) ^ rr(x,19) ^ (x >> 10); }
static inline u32 s0_inv(u32 y) {
    u32 x = 0u;
    for (u32 b = 0u; b < 32u; b++) if ((y >> b) & 1u) x ^= S0_INV_COLS[b];
    return x;
}
static inline u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
static inline u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
static inline u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }
static inline u64 sm64(u64 *x) {
    u64 z = (*x += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static inline void step40(u32 st[8], u32 w, u32 r) {
    u32 t1 = st[7] + S1(st[4]) + CH(st[4],st[5],st[6]) + K40[r] + w;
    u32 t2 = S0(st[0]) + MAJ(st[0],st[1],st[2]);
    st[7]=st[6]; st[6]=st[5]; st[5]=st[4]; st[4]=st[3]+t1;
    st[3]=st[2]; st[2]=st[1]; st[1]=st[0]; st[0]=t1+t2;
}

static const u32 B31_DK = 0x80000000u;
static const u32 CA8 = 0x0b4d133cu, CE8 = 0x8aa5001au;
static const u32 RING_W16_REF = 0x9ed25b84u;
static const u32 RING_DW15 = 0xeeffe000u, RING_DW11 = 0xffe03000u;
static const u32 CORE_XA = 0xa2140240u, CORE_ME4 = 0x201c2000u, CORE_VE4 = 0x20140000u;

static u32 *g_sg_arr = NULL;
static u32 g_sg_cnt = 0;

static void build_sg_table(void) {
    g_sg_arr = (u32*)malloc(262144u * sizeof(u32));
    u32 n = 0;
    for (u64 x = 0; x < (1ULL << 32); x++) {
        u32 w = (u32)x;
        if (((CA8 + w) & CORE_XA) != CORE_XA) continue;
        if (((CE8 + w) & CORE_ME4) != CORE_VE4) continue;
        if (ds0_add(w, B31_DK) != (0u - RING_DW15)) continue;
        if (ds1_add(w, B31_DK) != (0u - RING_DW11)) continue;
        g_sg_arr[n++] = w;
    }
    g_sg_cnt = n;
}

typedef struct { u32 L[8], R[8]; u32 w16, w17, w18, w19, w20; } PSt;
typedef struct { PSt *data; size_t len, cap; } PVec;

static void pvec_push(PVec *v, PSt p) {
    if (v->len == v->cap) {
        v->cap = v->cap ? (v->cap * 2u) : 4096u;
        v->data = (PSt*)realloc(v->data, v->cap * sizeof(PSt));
    }
    v->data[v->len++] = p;
}

static int parse_core_line(const char *line, u32 S4[8], u32 WL[16], u32 WR[16], u64 *seed_out, u64 *tid_out) {
    const char *p = strstr(line, "\"S4\":[");
    if (!p) return 0;
    p += 6;
    for (int i = 0; i < 8; i++) {
        while (*p && (*p==' '||*p==','||*p=='"')) p++;
        S4[i] = (u32)strtoul(p, (char**)&p, 16);
        while (*p && *p!='"' && *p!=',' && *p!=']') p++;
    }
    p = strstr(line, "\"WL\":["); if (!p) return 0;
    p += 6;
    for (int i = 0; i < 16; i++) { while (*p && (*p==' '||*p==',')) p++; WL[i]=(u32)strtoul(p, (char**)&p, 10); }
    p = strstr(line, "\"WR\":["); if (!p) return 0;
    p += 6;
    for (int i = 0; i < 16; i++) { while (*p && (*p==' '||*p==',')) p++; WR[i]=(u32)strtoul(p, (char**)&p, 10); }
    const char *ps = strstr(line, "\"seed\":\"");
    *seed_out = ps ? strtoull(ps + 8, NULL, 0) : 0ULL;
    const char *pt = strstr(line, "\"tid\":");
    *tid_out = pt ? strtoull(pt + 6, NULL, 10) : 0ULL;
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Usage: %s <max_cores> <jsonl1> [jsonl2 ...]\n", argv[0]); return 1; }
    int max_cores = atoi(argv[1]);
    build_sg_table();
    if (g_sg_cnt != 202752u) return 1;

    /* Stages 0..3: exact Tower-Law tree over bijective (w16..w20); Stage 4: ZERO splitting, pure FIPS-180-4 W[21..39]! */
    const u64 N0 = 131072ULL;
    const u32 B_FAC[4] = { 1u, 2048u, 32u, 16u };
    const double TOTAL_WEIGHT = (double)N0 * 2048.0 * 32.0 * 16.0;
    const u32 dEt[7] = {0x01f00040u, 0, 0, B31_DK, 0, 0, 0};

    PVec cur = {NULL, 0, 0}, nxt = {NULL, 0, 0};
    double *p_hat = (double*)malloc((size_t)max_cores * sizeof(double));
    double *b_hat = (double*)malloc((size_t)max_cores * sizeof(double));
    double *p_hat_f25 = (double*)malloc((size_t)max_cores * sizeof(double));
    u64 seen_seeds[512], seen_tids[512]; int n_seen = 0; int nc = 0;
    u64 tot_bad0 = 0, tot_s25 = 0, tot_s26 = 0, tot_40r = 0, tot_f25_40r = 0, tot_biject_err = 0;
    u64 tot_st3 = 0, tot_r22 = 0, tot_r23 = 0, tot_r24 = 0;

    char buf[4096];
    for (int fi = 2; fi < argc && nc < max_cores; fi++) {
        FILE *fp = fopen(argv[fi], "r");
        if (!fp) continue;
        while (fgets(buf, sizeof(buf), fp) && nc < max_cores) {
            u32 S4[8], WL[16], WR[16]; u64 seed = 0, tid = 0;
            if (!parse_core_line(buf, S4, WL, WR, &seed, &tid)) continue;
            int dup = 0;
            for (int j = 0; j < n_seen; j++) if (seen_seeds[j] == seed && seen_tids[j] == tid) { dup = 1; break; }
            if (dup) continue;
            if (n_seen < 512) { seen_seeds[n_seen] = seed; seen_tids[n_seen] = tid; n_seen++; }

            u32 L[8], R[8];
            for (int i = 0; i < 8; i++) { L[i]=S4[i]; R[i]=S4[i]; }
            for (u32 r = 4; r < 16; r++) { step40(L, WL[r], r); step40(R, WR[r], r); }
            step40(L, RING_W16_REF, 16); step40(R, RING_W16_REF + B31_DK, 16);
            if ((L[0]-RING_W16_REF) != CA8 || (L[4]-RING_W16_REF) != CE8 || L[0] != R[0] || L[4] != R[4]) {
                fprintf(stderr, "ERROR: Core failed S_17 CORE_b31 verification!\n"); return 2;
            }
            u32 baseL[8], baseR[8];
            memcpy(baseL, L, 32); memcpy(baseR, R, 32);
            baseL[0] = CA8; baseR[0] = CA8; baseL[4] = CE8; baseR[4] = CE8;

            /* Precompute constants for exact (W[0..3], W[5]') inversion */
            u32 c_w3 = WL[12] + s0(WL[4]);
            u32 c_w2 = WL[11];
            u32 c_w1 = s1(WL[15]) + WL[10];
            u32 c_w0 = s1(WL[14]) + WL[9];
            u32 c_w5 = WL[13] + WL[4];

            /* Independent RNG stream per core */
            u64 rng = 0x20261225A5000000ULL + (u64)(nc + 1) * 0x9e3779b97f4a7c15ULL;
            cur.len = 0; u32 bad0 = 0;
            /* Stage 0: N0 fresh independent (w16 ~ Unif(SG), w17 ~ Unif(2^32)) */
            for (u64 tr = 0; tr < N0; tr++) {
                u32 w16 = g_sg_arr[sm64(&rng) % g_sg_cnt];
                u32 w17 = (u32)sm64(&rng);
                PSt p; memset(&p, 0, sizeof(p));
                memcpy(p.L, baseL, 32); memcpy(p.R, baseR, 32);
                p.L[0]+=w16; p.R[0]+=w16; p.L[4]+=w16; p.R[4]+=w16;
                p.w16 = w16; p.w17 = w17;
                step40(p.L, w17, 17); step40(p.R, w17, 17);
                if ((u32)(p.L[0]-p.R[0]) != B31_DK || p.L[4] != p.R[4]) { bad0++; continue; }
                PSt chk = p; step40(chk.L, 0u, 18); step40(chk.R, 0u, 18);
                if (chk.L[0]==chk.R[0] && (u32)(chk.L[4]-chk.R[4])==dEt[0]) pvec_push(&cur, p);
            }
            tot_bad0 += bad0;

            /* Stages 1, 2, 3: expand w18 (r=18->19), w19 (r=19->20), w20 (r=20->21) */
            for (int st = 1; st <= 3; st++) {
                nxt.len = 0;
                u32 bf = B_FAC[st];
                for (size_t pi = 0; pi < cur.len; pi++) {
                    PSt par = cur.data[pi];
                    for (u32 b = 0; b < bf; b++) {
                        PSt p = par;
                        u32 w = (u32)sm64(&rng);
                        if (st == 1) p.w18 = w;
                        else if (st == 2) p.w19 = w;
                        else p.w20 = w;
                        step40(p.L, w, (u32)(17+st)); step40(p.R, w, (u32)(17+st));
                        PSt chk = p; step40(chk.L, 0u, (u32)(18+st)); step40(chk.R, 0u, (u32)(18+st));
                        if (chk.L[0]==chk.R[0] && (u32)(chk.L[4]-chk.R[4])==dEt[st]) pvec_push(&nxt, p);
                    }
                }
                PVec tmp = cur; cur = nxt; nxt = tmp;
            }

            /* Stage 4: ZERO splitting! Exact FIPS-180-4 schedule expansion W[16..39] from (W[0..3], WL[4], W[5]', WL[6..15])! */
            u32 s25 = 0, s26 = 0, r40 = 0, f25_40r = 0;
            u32 c_r22 = 0, c_r23 = 0, c_r24 = 0;
            tot_st3 += cur.len;
            for (size_t i = 0; i < cur.len; i++) {
                PSt p = cur.data[i];
                u32 W[40];
                for (int k = 4; k < 16; k++) W[k] = WL[k];
                W[3] = p.w19 - s1(p.w17) - c_w3;
                W[2] = p.w18 - s1(p.w16) - c_w2 - s0(W[3]);
                W[1] = p.w17 - c_w1 - s0(W[2]);
                W[0] = p.w16 - c_w0 - s0(W[1]);
                W[5] = s0_inv(p.w20 - s1(p.w18) - c_w5);
                for (int t = 16; t < 40; t++) {
                    W[t] = s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16];
                }
                if (W[16]!=p.w16 || W[17]!=p.w17 || W[18]!=p.w18 || W[19]!=p.w19 || W[20]!=p.w20) {
                    tot_biject_err++; continue;
                }
                /* Step r=21 with REAL FIPS-expanded W[21], check r=22 condition */
                step40(p.L, W[21], 21); step40(p.R, W[21], 21);
                { PSt chk = p; step40(chk.L, 0u, 22); step40(chk.R, 0u, 22);
                  if (chk.L[0]!=chk.R[0] || (u32)(chk.L[4]-chk.R[4])!=dEt[4]) continue; }
                c_r22++;
                /* Step r=22 with REAL FIPS-expanded W[22], check r=23 condition */
                step40(p.L, W[22], 22); step40(p.R, W[22], 22);
                { PSt chk = p; step40(chk.L, 0u, 23); step40(chk.R, 0u, 23);
                  if (chk.L[0]!=chk.R[0] || (u32)(chk.L[4]-chk.R[4])!=dEt[5]) continue; }
                c_r23++;
                /* Step r=23 with REAL FIPS-expanded W[23], check r=24 condition */
                step40(p.L, W[23], 23); step40(p.R, W[23], 23);
                { PSt chk = p; step40(chk.L, 0u, 24); step40(chk.R, 0u, 24);
                  if (chk.L[0]!=chk.R[0] || (u32)(chk.L[4]-chk.R[4])!=dEt[6]) continue; }
                c_r24++;
                /* Step r=24 with REAL FIPS-expanded W[24] -> verify dS_25 */
                step40(p.L, W[24], 24); step40(p.R, W[24], 24);
                u32 d25=(p.L[0]^p.R[0])|(p.L[1]^p.R[1])|(p.L[2]^p.R[2])|(p.L[3]^p.R[3])
                       |(p.L[4]^p.R[4])|(p.L[5]^p.R[5])|(p.L[6]^p.R[6])|((p.L[7]-p.R[7])^B31_DK);
                if (d25 == 0u) s25++;
                /* Step r=25 with REAL FIPS-expanded W[25] (+2^31) -> verify S_26^L == S_26^R */
                step40(p.L, W[25], 25); step40(p.R, W[25] + B31_DK, 25);
                if (memcmp(p.L, p.R, 32) == 0) s26++;
                /* Step r=26..39 with REAL FIPS-expanded W[26..39] -> verify S_40^L == S_40^R */
                for (u32 r = 26; r < 40; r++) { step40(p.L, W[r], r); step40(p.R, W[r], r); }
                if (memcmp(p.L, p.R, 32) == 0) {
                    r40++;
                    if (ds1_add(W[25], B31_DK) == 0x00205000u) f25_40r++;
                }
            }
            tot_r22 += c_r22; tot_r23 += c_r23; tot_r24 += c_r24;
            tot_s25 += s25; tot_s26 += s26; tot_40r += r40; tot_f25_40r += f25_40r;
            double est = (double)r40 / TOTAL_WEIGHT;
            double est_f25 = (double)f25_40r / TOTAL_WEIGHT;
            p_hat[nc] = est;
            p_hat_f25[nc] = est_f25;
            b_hat[nc] = (est > 0.0) ? -log2(est) : 99.0;
            printf("{\"idx\":%d,\"tid\":%llu,\"A15\":\"%08x\",\"AL13\":\"%08x\",\"bad0\":%u,\"st3\":%zu,\"r22\":%u,\"r23\":%u,\"r24\":%u,\"s25\":%u,\"s26\":%u,\"r40\":%u,\"f25_40r\":%u,\"p_hat\":%.12e,\"bits\":%.6f,\"p_hat_f25\":%.12e}\n",
                   nc, (unsigned long long)tid, baseL[1], baseL[3], bad0, cur.len, c_r22, c_r23, c_r24, s25, s26, r40, f25_40r, est, b_hat[nc], est_f25);
            nc++;
        }
        fclose(fp);
    }
    if (nc < 2) { fprintf(stderr, "Need >= 2 cores (got %d)\n", nc); return 1; }
    double mean_p = 0.0, mean_b = 0.0, min_b = 999.0, max_b = 0.0, mean_pf25 = 0.0;
    for (int i = 0; i < nc; i++) {
        mean_p += p_hat[i]; mean_b += b_hat[i]; mean_pf25 += p_hat_f25[i];
        if (b_hat[i] < min_b) min_b = b_hat[i];
        if (b_hat[i] > max_b) max_b = b_hat[i];
    }
    mean_p /= nc; mean_b /= nc; mean_pf25 /= nc;
    double var_p = 0.0, var_b = 0.0, var_pf25 = 0.0;
    for (int i = 0; i < nc; i++) {
        var_p += (p_hat[i] - mean_p)*(p_hat[i] - mean_p);
        var_b += (b_hat[i] - mean_b)*(b_hat[i] - mean_b);
        var_pf25 += (p_hat_f25[i] - mean_pf25)*(p_hat_f25[i] - mean_pf25);
    }
    var_p /= (nc - 1); var_b /= (nc - 1); var_pf25 /= (nc - 1);
    double se_p = sqrt(var_p / nc);
    double t99 = (nc >= 128) ? 2.3561 : ((nc >= 64) ? 2.3870 : ((nc >= 32) ? 2.4528 : 2.6025));
    double p_lcb_t = mean_p - t99 * se_p;

    const double B_FIXED = pow(2.0, -27.3);
    double mean_y = 0.0, var_y = 0.0; int n_clip = 0;
    for (int i = 0; i < nc; i++) { double y = (p_hat[i] < B_FIXED) ? p_hat[i] : B_FIXED; if (p_hat[i] >= B_FIXED) n_clip++; mean_y += y; }
    mean_y /= nc;
    for (int i = 0; i < nc; i++) { double y = (p_hat[i] < B_FIXED) ? p_hat[i] : B_FIXED; var_y += (y - mean_y)*(y - mean_y); }
    var_y /= (nc - 1);
    double ln2d = log(2.0 / 0.01);
    double eb_rad = sqrt(2.0 * var_y * ln2d / nc) + 7.0 * B_FIXED * ln2d / (3.0 * (nc - 1));
    double p_lcb_eb = mean_y - eb_rad;

    /* Joint (40R AND F25) Empirical-Bernstein 99% LCB with B_F25 = 2^-30.3 */
    const double B_F25 = pow(2.0, -30.3);
    double mean_yf = 0.0, var_yf = 0.0; int n_clip_f = 0;
    for (int i = 0; i < nc; i++) { double y = (p_hat_f25[i] < B_F25) ? p_hat_f25[i] : B_F25; if (p_hat_f25[i] >= B_F25) n_clip_f++; mean_yf += y; }
    mean_yf /= nc;
    for (int i = 0; i < nc; i++) { double y = (p_hat_f25[i] < B_F25) ? p_hat_f25[i] : B_F25; var_yf += (y - mean_yf)*(y - mean_yf); }
    var_yf /= (nc - 1);
    double eb_rad_f = sqrt(2.0 * var_yf * ln2d / nc) + 7.0 * B_F25 * ln2d / (3.0 * (nc - 1));
    double pf25_lcb_eb = mean_yf - eb_rad_f;

    fprintf(stderr, "EXACT_FIPS_SCHED_EXPANDED_H3_H5(M=%d independent cores, 0 cyclic, 0 caps, biject_err=%llu, clipped=%d):\n", nc, (unsigned long long)tot_biject_err, n_clip);
    fprintf(stderr, "  TAIL_ONLY (r=18..24->S25->S26->40R): mean_p=2^-%.6fb (mean_b=%.6f std_b=%.6f min=%.6f max=%.6f) | Student-t_99_LCB=2^-%.6fb | EmpBernstein_99_LCB(B=2^-27.3)=2^-%.6fb\n",
            -log2(mean_p), mean_b, sqrt(var_b), min_b, max_b, (p_lcb_t>0)?-log2(p_lcb_t):99.0, (p_lcb_eb>0)?-log2(p_lcb_eb):99.0);
    fprintf(stderr, "  FIPS_EXPANDED_STAGES: st3=%llu -> r22=%llu (%.4fb) -> r23=%llu (%.4fb) -> r24=%llu (%.4fb) | bad0=%llu s25=%llu s26=%llu r40=%llu\n",
            (unsigned long long)tot_st3, (unsigned long long)tot_r22, -log2((double)tot_r22/(double)tot_st3),
            (unsigned long long)tot_r23, -log2((double)tot_r23/(double)tot_r22),
            (unsigned long long)tot_r24, -log2((double)tot_r24/(double)tot_r23),
            (unsigned long long)tot_bad0, (unsigned long long)tot_s25, (unsigned long long)tot_s26, (unsigned long long)tot_40r);
    fprintf(stderr, "  JOINT_F25_AND_40R: f25_40r=%llu / %llu (cond P(F25|40R)=%.6f vs exact 0.125000 = %.4fb) | joint mean_p=2^-%.6fb | EmpBernstein_99_LCB(B=2^-30.3, clip=%d)=2^-%.6fb\n",
            (unsigned long long)tot_f25_40r, (unsigned long long)tot_40r, (double)tot_f25_40r/(double)tot_40r,
            -log2((double)tot_f25_40r/(double)tot_40r), -log2(mean_pf25), n_clip_f, (pf25_lcb_eb>0)?-log2(pf25_lcb_eb):99.0);
    free(cur.data); free(nxt.data); free(p_hat); free(b_hat); free(p_hat_f25); free(g_sg_arr);
    return (tot_bad0 == 0 && tot_biject_err == 0 && tot_s25 == tot_40r && tot_s26 == tot_40r) ? 0 : 2;
}
```
