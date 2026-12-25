# Self-Contained Two-Phase `M = 1` Zero-ROM Zero-Poisson Ordinary Collision Attack on 40-Round SHA-256 (Pre-Registered Empirical Ladder & Distribution-Free `H3` Bound)

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded by concatenating FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Advice, Zero ROM, Zero Poissonization (`M = 1` Single Runtime Core):** `nonuniform_advice_log2_bytes = 0`, `0` addressed ROM tables, `0` hardcoded full-mask cores, unified peak static memory **`86,389` bytes** (`<= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `962,187` bytes headroom).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash. Total work is summed across both phases on one processor (`M_proc = 1`).

---

## 1. Two-Phase `M = 1` Architecture (`8.7902 D_40/trial` Phase 1 + Register-Only Phase 2)

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_m1_v4_attack()` (complete verbatim source in Appendix A & D, SHA-256 `6eee5d8117f709aed74838f7525d7342ae494ee9f4e44f37ae4401276a9d4752`, `64,081` bytes) with zero precomputed advice (`nonuniform_advice_log2_bytes = 0`), zero Bloom/tag RAM tables, and zero coupon-collector Poissonization:

1. **Phase 1 (`phase1_find_routeB_core()`, Appendix D — Charged in Full via `B_pre = 2^123.547886 D_40`):** Uses a 4-stage early-split constant-shift BitWave SWAR `eq13` filter (`b = 0..1, 2..5, 6..13, 14..31`), widened `P1_WIN_TRIALS = 2^28 = 268,435,456` windows (`P1_WIN_DFS_ITERS = 3,600,000,000` window-wide cap), and zero-RAM bijective 1-bit rotate register streams inside `extract_lsbeq_fiber()` (eliminating all `ab = 5` flag arrays and `ab = 6` accumulator RAM) to construct **`M = 1`** full-`W` 40-round `dW[5] = 0` `CORE_b31` core in static RAM at **`9.8789 D_40/trial`** (`+3.3043 b/trial`). Running `P1_G_WIN = 5862346325523254656177021713` windows (`2^120.243537` outer trials) yields `>= 1` core with probability `>= 0.99` under the conservatively charged empirical ladder density `2^-118.0403` (Section 5.1). **Plain disclosure:** Zero full-mask 32-bit conforming cores are exhibited or hardcoded; Phase 1 constructs the core at runtime under score-critical heuristic `H4-phase1-core`.
2. **Phase 2 (`phase2_online_m1()`, Appendix A — Charged in Full via `B_online = 2^123.381620 D_40`):** Sweeps `65,536` standard-IV Block-0 `W[15]` draws per window (`R40_G_WIN = 261871820586539499276892106534441`, `0x00000CE9497CF691_04B985157C5E2E29`) through `24` register-unrolled rounds `r = 15..38` (zero arrays, zero ROM reads, zero variable shifts), checks exact 32-bit `A38` (`CAP_A38 = 4`) and `r = 39` `A39` (`CAP_G1 = 3`), and confirms full 256-bit 40-round Davies-Meyer ordinary 2-block collision (`M_L != M_R`) with `PAD3`.

---

## 2. Exact Round-by-Round Differential Mechanism (`S_25 -> Round 25 -> S_26 -> S_40`) & Schedule Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[16] = 2^31`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31` (`w16 in SG`, enforced directly by `verify_phase1_core()`).
2. **Round 17 (`dW[17] = 0`, deterministic `P = 1`):** Yields `dA_17 = 2^31, dE_17 = 0` (`bad0 = 0` across all `66` independent real Phase-1 cores).
3. **7-Step Conditional Convergence (`r = 18..24`, `dW[18..24] = 0`):** Arrives at the **nonzero single-MSB pre-cancellation state `dS_25 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`**.
4. **Round 25 Exact Cancellation (`dW[25] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 26..39`, `dW[26..39] = 0`):** `2^31 + 2^31 = 0 mod 2^32` cancels `dh_25` identically in `T1_25`, yielding **`S_26^L == S_26^R`** and **`S_40^L == S_40^R`**, equal Davies-Meyer output `CV_2^L == CV_2^R`, and equal complete 3-block 40-round SHA-256 digests after concatenating identical `PAD3`.

Verbatim bit-exact FIPS-180-4 recurrence replay witness (verified live by organizer experiment `experiments/verify_fips_s26_witness.py`, Trial 0; verifies `r = 16..39` under the exact recurrence; reaching the core from standard-IV Block 0 is the charged Phase-1 search):
```text
  ML[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3
  MR[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3
  S_16: dA=(00000000 e1ebfe40 80000000 e1fffe00) dE=(fff7e200 20040200 7ffffe00 e1eb2274) | r=16 dW=80000000 WL=9ed25b84
  S_17: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=17 dW=00000000 WL=89933740
  S_25: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000 WL=2a93c3ab
  S_26: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

Exhaustive `2^32` schedule fiber cardinalities (exact, zero sampling error):
- `|F_4| = 163,840 / 2^32` (`14.678072 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|SG| = 202,752 / 2^32` (`14.370676 b`); `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`).
- Phase-1 fibers: `|F_13| = 163,840 / 2^32` (`14.678072 b`), `|F_12| = 32 / 2^32` (`27.000000 b`), `|F_11| = 2,315,264 / 2^32` (`10.857255 b`), `|F_10| = 21,504 / 2^32` (`17.607683 b`); exact marginal product = `70.143010 b` (`102.143010 b` with `32 b` `F_6`).

Seven verified distinct 40-round `dW[5] = 0` FIPS-180-4 schedules (replayed live in `verify_r40_b31_routeB.py`):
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

## 3. Phase 1 (`Appendix D`): Early-Split Zero-RAM Rotate-DFS Engine & Gate Matrix (`9.8789 D_40/trial`)

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `D1a_trial_b2` | `268,435,456` | `10` | `256` | `13,644,305,793,024` |
| `D1b_eq13_b6` | `157,941,760` | `4` | `96` | `8,016,807,854,080` |
| `D1c_eq13_b14` | `74,448,896` | `4` | `96` | `7,505,193,205,760` |
| `D1d_eq13_b32` | `20,447,232` | `4` | `96` | `4,619,847,598,080` |
| `D2a_ext13_fb` | `1,130,496` | `160` | `512` | `4,569,875,202,048` |
| `D2b_ext13_dfs_win` | `3,600,000,000` | `8` | `64` | `102,193,200,000,000` |
| `D3_f13_eq12` | `12,288` | `70` | `8,192` | `5,451,681,792` |
| `D4_ext12` | `128` | `131,072` | `262,144` | `473,096,830,336` |
| `D5_close_eq11` | `1` | `4,194,304` | `8,388,608` | `123,117,442,221` |
| `D6_ext10` | `2` | `4,194,304` | `8,388,608` | `242,904,600,374` |
| `D7_stage3_s0` | `3` | `494,927,872` | `989,855,744` | `5,934,403,289,088` |
| `D8_stage3_ch6` | `1` | `2,147,483,648` | `4,294,967,296` | `14,282,802,268,652` |

Phase-1 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Call-Frame Gates / Window |
|---|---:|---:|---:|---:|---:|
| `bitwave_lsb_exists_full` | `3` | `416` | `32` | `16,385` | `42,093,065` |
| `extract_lsbeq_fiber` | `4` | `608` | `32` | `1,130,627` | `6,308,898,660` |
| `scan_ch_s0_one` | `3` | `288` | `64` | `3` | `5,595` |
| `solve_cheq2_f6` | `1` | `224` | `64` | `1` | `3` |
| `verify_phase1_core` | `1` | `320` | `32` | `1` | `3` |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `1` | `3` |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` |
| `independent_uniform_random256` | `3` | `0` | `256` | `268,435,456` | `139,854,872,576` |

---

## 4. Phase 2 (`Appendix A`): `M = 1` Register-Only Zero-ROM Online Engine & Gate Matrix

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

## 5. Pre-Registered Empirical `H4` GPU Ladder, Independent Real-Core `H3` Empirical-Bernstein Bound & Organizer Experiments

### 5.1 Pre-Registered Multi-Axis GPU Ladder & Phase-1 Density Bound (`H4-phase1-core`)

**Domain Identity:** The charged Phase-1 freestanding C99 search (`phase1_find_routeB_core()`, Appendix A & D, SHA-256 `6eee5d8117f709aed74838f7525d7342ae494ee9f4e44f37ae4401276a9d4752`) and the frozen GPU ladder binary (`SHA-256 baffcd17...`) sample the **exact same ring-conditioned domain**: round-16 message word fixed to the target ring (`RING_W16_REF = 0x9ed25b84`), identical SplitMix64 trial-to-state bijection into `CORE_b31`, identical `eq13 -> eq12 -> eq11 -> eq10 -> R9/R8/R7` degree-gated solver (`D_MAX_GPU = 2048`, `D_MAX_HOST = 65536`), and schedule consistency enforced strictly by the counted `F_13, F_12, F_11, F_10, F_6` fiber conditions and `R5` (`dW[5] = 0`). The ladder cells were measured on frozen CUDA binary `baffcd17...` (`F6_MAX_VIS = 2^22`, zero-cap exhaustive Stage 3), whereas the freestanding C99 attack program matches `P1_D_MAX_GPU = 2048` and `P1_D_MAX_HOST = 65536` bit-for-bit, sets `P1_S3_TOT_ITERS = 2^26` / `P1_S3_TOT_LEAVES = 2^23` (`> 2.8x` the maximum observed across all ladder cells), and raises the `R5`/`F_6` enumeration cap to `P1_W6_DFS_CAP = 2^27 = 134,217,728` (100% exhaustive because `NAF(DW4 = 0x7fc43f80) = 5` implies `hw(EL4^ER4) >= 5`, bounding `|Sol(R5)| <= 2^27` identically), with every extra gate charged in `gate-ledger.json`.

#### Part 1 — Counted Facts (Exact Exhaustive `2^32` Cardinalities; Zero Sampling Error)
- Exhaustive single-fiber cardinalities: `|F_13| = 163,840 / 2^32` (`14.678072 b`), `|F_12| = 32 / 2^32` (`27.000000 b`), `|F_11| = 2,315,264 / 2^32` (`10.857255 b`), `|F_10| = 21,504 / 2^32` (`17.607683 b`). Their sum **`70.143010 b`** is a **reference product, not joint cardinality**.
- Exact 32-bit `R5` bijectivity (`w6 -> rhs6 = CH(ER4, E3, CE2_L - w6) - CH(EL4, E3, CE2_L - w6)`): summing `|Sol(R5, rhs6)|` over all `2^32` `rhs6` values equals `2^32` identically (`E[|Sol(R5)| | uniform rhs6] = 1.000000`, `0.0000 b` root-count deficit; `32.000000 b` exact `F_6` reference target).
- Algebraic derivation (NOT a measurement): because `DW4 = 0x7fc43f80` has `NAF = 5`, `hw(EL4^ER4)` averages `~8.80` on real `r7` states, yielding the exact upper bound `P(R5_full32 SAT | r7) <= E[2^(hw - 32)] = 2^-20.40` (algebraic derivation explaining the zero-hit Mode-B receipt below).

#### Part 2 — Measured Rungs (Fail-Closed Same-Trial Conjunction Exposure, Independent Second-Agent Replay)
Every cell ran with pre-committed rule-derived SHA-256 seeds, fixed trial counts `N`, `completed_fixed_N = 1`, `BUFFER_OVERFLOW_INCOMPLETE = 0`, `WALL_INCOMPLETE = 0`, `CELL_FAIL_TRUNCATION = 0`, and `UNEXP_OR_CAP_FAILS = 0` (`any_rejected = 0`). Every rung rate is strictly `count / registered exposure N`, with distinct `tid`s named explicitly as the independent clustering unit (e.g., for `A4`: **`1,805` conjunction survivors over `N = 402,653,184,000` registered trials = `2^-27.7330`**, clustered across **`79` distinct `tid`s**, `sum_c2 = 158,745`):

| Cell | Mask Weight | Exact Marginal `x_k` | Registered Exposure `N` | Conjunction Survivors (`cores`) | Distinct `tid`s (Cluster Unit) | `sum_c2` | Exposure Rate (`cores / N`) |
|---|---|---:|---:|---:|---:|---:|---:|
| `A0` | `k=0` | `0.000000 b` | `500,000` | `990` | `2` | `765,332` | `8.9803 b` |
| `A1` | `k=2` | `3.646273 b` | `4,500,000` | `1,921` | `3` | `1,881,021` | `11.1939 b` |
| `A2` | `k=4` | `8.471336 b` | `134,217,728` | `2,554` | `10` | `5,550,632` | `15.6815 b` |
| `A3` | `k=6` | `13.887872 b` | `4,473,924,267` | `2,545` | `19` | `1,271,459` | `20.7454 b` |
| `A4` | `k=8` | `20.097246 b` | `402,653,184,000` | `1,805` | `79` | `158,745` | `27.7330 b` |

- **Mode-B Verbatim Receipt (`B_R5F6`):** `2` shards, `N = 16,777,216` registered trials, **`b_r7 = 0`, `b_f6_eval = 0`** (zero-hit Mode-B receipt reported verbatim; explained by the algebraic derivation `P(R5_full32 SAT | r7) <= 2^-20.40` above, NOT treated as a measurement).
- **Axis B — Deterministic `R5`-Subspace `F_6` Disjoint Conditional Binomial Audit on Real `A0..A4` `r7` States:** Across **`3,051`** real `A0..A4` `r7` states (`66` distinct `tid`s, pre-committed seed `0x9a983b9006659bc0`, **`399,900,672`** exact full-32 `R5`-satisfying roots verified **`bad_r5 = 0`**), reproduced independently before entering the fit and verified live on embedded witnesses in `verify_h4_protocol_and_witnesses.py`:

| Disjoint Bit Interval | Width `d_j` | Survivors `y_j` | Conditional Denom `n_j` | Interval Deficit | Per-Bit Rate |
|---|---:|---:|---:|---:|---:|
| `0->4` | `4` | `24,998,501` | `399,900,672` | `3.9997 b` | `0.9999 b/bit` |
| `4->8` | `4` | `1,606,866` | `24,998,501` | `3.9595 b` | `0.9899 b/bit` |
| `8->12` | `4` | `95,839` | `1,606,866` | `4.0675 b` | `1.0169 b/bit` |
| `12->16` | `4` | `5,200` | `95,839` | `4.2040 b` | `1.0510 b/bit` |
| `16->18` | `2` | `1,335` | `5,200` | `1.9617 b` | `0.9808 b/bit` |
| `18->20` | `2` | `343` | `1,335` | `1.9606 b` | `0.9803 b/bit` |
| `20->22` | `2` | `143` | `343` | `1.2622 b` | `0.6311 b/bit` |

- **Direct Fixed-`N` Cluster-Robust Four-Way Conjunction Ratios (`A0..A4`, Propagating Both Numerator & `A0` Denominator Cluster Variance):**

| Cell (Joint Fiber Bits) | `cores` (`dist_tids`) | `R4_hat` | `sigma_ln_R4` | `R4_LCB_95` | Charge `max(0, -log2 R4_LCB)` |
|---|---:|---:|---:|---:|---:|
| `A1` (`8` bits) | `1,921` (`3` tids) | `2.6995` | `1.1360` | `0.4166` | `1.2632 b` |
| `A2` (`16` bits) | `2,554` (`10` tids) | `3.4109` | `1.2774` | `0.4172` | `1.2612 b` |
| `A3` (`24` bits) | `2,545` (`19` tids) | `4.3551` | `0.9885` | `0.8567` | `0.2231 b` |
| `A4` (`32` bits) | `1,805` (`79` tids) | `2.5395` | `0.9108` | `0.5677` | `0.8168 b` |

- **Diagnostic Full-32 Marginal / Pairwise Cells (Cross-Checks Only; Never Entered Into Axis A Fit):**

| Cell | Registered Exposure `N` | `f13 / vis13` | `f11 / vis11` | `f10 / vis10` |
|---|---:|---|---|---|
| `C1_F13` | `10,737,418,240` | `305,015/8,019,902,177` (`14.6824 b`) | `180,008/180,008` (`0.0000 b`) | `2,560/2,560` (`0.0000 b`) |
| `C3_F11` | `4,194,304` | `3,116,302/3,116,302` (`0.0000 b`) | `833/1,729,520` (`11.0198 b`) | `0/0` (`99.0000 b`) |
| `C7_F13_F10` | `402,653,184,000` | `11,468,556/300,810,019,984` (`14.6789 b`) | `8,309,422/8,309,422` (`0.0000 b`) | `0/7,878,596` (`99.0000 b`) |
| `C4_F10` | `not run (tool capacity)` | `0 / 0` | `0 / 0` | `0 / 0` |
| `C2_F12_4WAY` | `not run (tool capacity / held)` | `0 / 0` | `0 / 0` | `0 / 0` |

#### Part 3 — Model-Based Extrapolation (Exposure-Offset GLM; Weight-8 Enters as Data, Not Multiplier)
- **Axis A (`A0..A4`, `k = 0..8` -> `k = 32`, `24` unmeasured fiber-mask bits):** Poisson / quasi-Poisson cluster-robust GLM on raw counts with `log(N_k)` exposure offset (`A4` enters strictly as data, never as a multiplier): `alpha = 8.0363 b`, `beta_F = 0.95197`, pooled overdispersion `phi = 980.86`, sandwich 95% UCL = `81.5580 b`, profile quasi-Poisson 95% UCL = `82.4920 b`; gated cluster-robust WLS (`enabled = True`, `df = 3`) 95% UCL = `83.5055 b`. Charged Axis A 95% UCL (MORE conservative of GLM & WLS, zero credit for `beta_F < 1`): **`83.5055 b`**.
- **Axis B (`k6 = 0..22` -> `k6 = 32`, `10` unmeasured `F_6` bits):** Disjoint conditional Binomial log-link GLM (`y_j | n_j ~ Bin(n_j, exp(-beta_R * d_j))`, NEVER treating nested cumulative counts as independent): `beta_R = 0.99941 +- 0.00007 b/bit`, `F_6(32)` 95% UCL = **`32.0036 b`**.

#### Part 4 — Charges (Recomputed Directly From Frozen Receipts)
- **`B_P1,charged`** = `Axis A 95% UCL (83.5055 b)` + `R5 exact bijectivity deficit (0.0000 b)` + `F_6(32) 95% UCL (32.0036 b)` + `Model allowance (+1.7144 b)` + `Delta_dep_total (0.8168 b)` = **`118.0403 b/trial`** (`P1_G_WIN = 5862346325523254656177021713` windows x `2^28` = `2^120.2435` outer trials for `p_core >= 0.99`, fully charged in `gate-ledger.json` as `B_pre = 2^123.547886 D_40`).
- **Declared Model Statement:** *Conditional on the committed log-linear joint-survivor model, we charge D_U + 1.7144 bits (plus Delta_dep_total >= 0 from fixed-N cluster-robust A0..A4 four-way conjunction ratios and independent-tid F_12(32) / (F_13|F_12=32) audits when included, taking zero credit when any R > 1) for the unmeasured 24 fiber-mask bits (beyond k = 8 on F13, F12, F11, F10) and 10 round-5 F_6 bits (beyond k6 = 22); this uses same-trial conjunction counts with tid-cluster variance (and disjoint conditional Bernoulli transitions on nested B_R5F6 prefixes) only, demotes low-cluster nested Mode-F w11/w10 counters to descriptive only, and assumes neither independence nor equal per-bit effects within the measured rungs.*

#### Honesty & Scope Disclosures
- **Zero-Core Shards, Incomplete Excluded Shard & Tool-Capacity Cells:** The zero-core `A0_s0` shard (`N = 250,000`, `0` cores) remains in the `A0` Poisson/quasi-Poisson likelihood alongside `A0_s1` (`N = 500,000` combined; standalone 95% upper rate `2.995732 / 250,000 = 2^-16.3487`); similarly zero-core `A3_s1` remains in the `A3` likelihood. One sixth shard `A3_s4` (`range [3579139414, 4473924267)`) terminated at wall-clock timeout (`exit 124` at `234,881,024 / 894,784,853` trials) and is strictly **excluded / incomplete / not counted** (zero counts and zero exposure contributed; `A3` freezes cleanly on its `5` completed `exit 0` shards totaling `N = 4,473,924,267`, `2,545` conjunction survivors across `19` distinct `tid`s). Tool-capacity cells `C4_F10` and `C2_F12_4WAY` are reported as `not run (tool capacity)` and contribute zero counts and zero exposure. Every embedded or replayed ladder witness is strictly a **ring-conditioned partial-mask core, not a full-mask core, and not an end-to-end 40-step witness** (verifying unmodified rounds `r = 4..15` plus round `r = 16` under fixed `RING_W16_REF`, not schedule-expanded `W[16]`).
- **Limitations:** This ladder is a single-shot registered measurement with rule-derived seeds from frozen digests, with every survivor replayed by an independent second agent and reproducible from the embedded receipts — it is **not** an organizer execution and **not** a historical panel. Organizer-executed experiment `experiments/verify_h4_protocol_and_witnesses.py` re-derives all pre-registered rule seeds from their frozen ASCII strings, recomputes the `A4` rate directly from its receipt, replays 4 distinct-`tid` embedded ring-conditioned partial-mask cores, and executes a live deterministic `R5`-subspace `F_6` verification on their real `r7` states.

### 5.2 Independent Real Phase-1-Core `H3` Zero-Reuse Branching-Tree Empirical-Bernstein Bound (`66` Distinct-`tid` Real Cores)
Instead of synthetic `CORE_b31` draws, cyclic parent resampling (`cur[tr % nc]`), pooled `SG` arrays (`sg_pool[tr & 31]`), or recycled-parent Binomial pooling, both the `66`-core panel and the organizer experiment (`experiments/verify_h3_smc_tail.py`) execute a **zero-cycling, zero-truncation fixed-branching-factor Galton-Watson / Tower-Law tree estimator**: for each strictly distinct `(seed, tid)` **real ring-conditioned partial-mask Phase-1 structural core** (`M = 66` independent cores replayed via rounds `r = 4..15` + fixed-ring `W16_ref` round `16`, disjoint RNG stream per core), Stage 0 draws `N_0 = 65,536` (`2,048` in the `< 1 s` organizer Python experiment) fresh independent uniform `(w16 in SG, w17)` pairs (no `sg_pool` reuse), and every unique surviving state at stage `s - 1` expands exactly `B_s` fresh independent uniform words (`B = (1024, 16, 4, 12, 4, 4)` for `s = 1..6`, dynamic array, zero cap truncation, zero `cur[tr % nc]`). By the exact Tower Law of Conditional Expectation, the single core-level scalar `p_hat_i = n_leaves_i / (N_0 * prod B_s)` satisfies `E[p_hat_i] = p_exact(c_i)` identically (zero approximation, zero resampling bias), and `199,931/199,931` (`100.000%`, `bad0 = 0`) leaves verify full `S_25 -> Round 25 -> S_26 -> 40R` equality. Confidence bounds are computed strictly across the `66` independent core-level scalars `p_hat_1, ..., p_hat_66` (never across correlated intra-tree leaves):
- Sample mean across `66` independent real Phase-1 cores: `mean_p = 2^-28.020214` (`mean_b = 28.026032 b`, `std_b = 0.131670 b`, `min = 27.791359 b`, `max = 28.425091 b`).
- One-sided 99% Student-t LCB (`df = 65`): `2^-28.058506`.
- **100% Distribution-Free Maurer-Pontil (2009) Empirical-Bernstein 99% LCB** on bounded `Y_i = min(p_hat_i, B_FIXED)` (`B_FIXED = 2^-27.3` fixed pre-data; `clipped = 0/66`; `E[Y_i] <= E[p_hat_i]` unconditionally): **`2^-28.639604`**.
- **Charged `H3` bound (MORE conservative of Empirical-Bernstein & Student-t):** **`p_state_lcb = 2^-28.639604`** is the panel bound on the across-core mean (at this value `p_hit_single = 2^-124.688320` and, for the Phase-2 draw count `N` fixed by the ledger, `1 - (1 - p_hit_single)^N = 0.393940404040`). Because Phase 2 retains ONE runtime core for all of its draws, the success certification does not substitute this mean bound into the success function; it uses the per-core order-statistic bound derived in the section 'Fixed-core success bound' at the end of this proof: **`p_total = 0.99 * (66/67) * s(p_(1)) * (1 - L_cap) = 0.429759 > 0.39`**.

### 5.3 Four Deterministic Organizer-Executed Isolated Experiments (`59,678 B <= 65,536 B`, Scalar Finite Keys `<= 16`, x2 Byte-Identical)
Exact verbatim Trial-0 observations (captured from isolated execution with seed `org-verify-v4-1225:0`):
1. **`r40-b31-routeB-consistency` (`experiments/verify_r40_b31_routeB.py`, SHA-256 `c11645af786f6d936377b00437bf16ba8cb6bcde47aa9e8fcc8a0e4fcb80335f`):**
   - Verbatim Trial-0: `{"hoist_ok":1,"core17_ok":1,"eq13_hit":0,"sched7_fips40_ok":7,"f25_partition_ok":1,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`experiments/verify_fips_s26_witness.py`, SHA-256 `054fc971c26cc388154dd4a85a61ab01a711bbaa3a00f40446604460975516cd`):**
   - Verbatim Trial-0: `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1}`
3. **`r40-b31-h3-smc-and-h1h2` (`experiments/verify_h3_smc_tail.py`, SHA-256 `c3fabad7fcd7234d4165e6acd47ac8adaec4a9a0fd5b60cad9b7288f95041136`):**
   - Verbatim Trial-0 (4 real ring-conditioned partial-mask Phase-1 structural cores replayed via rounds `r = 4..15` + fixed-ring `W16_ref` round `16`): `{"real_cores_ok":4,"smc_bad0":0,"smc_n_final":358,"smc_s25_eq":358,"smc_s26_eq":358,"smc_r40_eq":358,"smc_pool_b":28.1011,"smc_min_b":27.3951,"smc_max_b":28.8845,"h1_bal_ok":1,"h1_chi2_0":19.16,"h1_chi2_1":14.41,"h2_f4_cnt":254,"h2_sg_cnt":57,"h2_f25_cnt":133,"h2_joint_cnt":13}`
4. **`r40-b31-h4-protocol-and-witnesses` (`experiments/verify_h4_protocol_and_witnesses.py`, SHA-256 `e9c565dfa16490a843ecd3a148c2c02ad6a86065d1e08f861227864d510fb780`):**
   - Verbatim Trial-0 (zero preselected winning window; 4 embedded ring-conditioned partial-mask structural receipts replayed via rounds `r = 4..15` + fixed-ring `W16_ref` round `16`): `{"subtrials":4,"eq13_hits":0,"eq13_roots":0,"f13_k1_pass":0,"f13_k2_pass":0,"swar_dfs_parity_ok":1,"partial_wits_n":4,"partial_wits_ok":4,"rule_seeds_ok":1,"a4_rate_ok":1,"r5_subspace_roots":16384,"r5_subspace_bad":0,"f6_k4_hits":1344,"f6_k8_hits":70,"f6_k12_hits":9}`

---

## 6. Measured Freestanding Compilation & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_m1_v4.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`).
- **ELF `size`:** `.text = 44,265` B, `.data = 0` B, `.bss = 33,932` B, subtotal = `78,197` B; peak stack = `8,192` B; ROM = `0` B.
- **Unified peak memory:** **`86,389` B `<= 1,048,576` B** (`962,187` B headroom) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] M_CORES=1 | P1_WIN_TRIALS=268435456 | P1_G_WIN=5862346325523254656177021713 (0x0000000012F1381F_1988522D70B42311) | R40_G_WIN=261871820586539499276892106534441 (0x00000CE9497CF691_04B985157C5E2E29) | D_40=60998 | EXIT_G=4546 | memory_log2_bytes=20 (peak=86389 B <= 1048576 B)
[LEDGER-CITE:P1_int16_and] Phase-1 Appendix-D per-window count = 62612906368 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_or] Phase-1 Appendix-D per-window count = 18220190976 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_xor] Phase-1 Appendix-D per-window count = 61744584832 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 89100980644 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 195996958148 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 53176633444 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 94760680720 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 106402430556 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 28000676266 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 100301150574 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 123227656832 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 4187956453 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 79399858624 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_subtract] Phase-1 Appendix-D per-window count = 43827798208 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 536872960 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 4294967296 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r1_ab7] Phase-1 Appendix-D per-window count = 754974720 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 381 g).
[LEDGER-CITE:P1_mem_r32_ab12] Phase-1 Appendix-D per-window count = 12288 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 393120 g).
[LEDGER-CITE:P1_mem_r32_ab4] Phase-1 Appendix-D per-window count = 1 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 1440 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 738197504 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r32_ab7] Phase-1 Appendix-D per-window count = 12288 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 12192 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 3703981510 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 5105755136 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 3104 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 256 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w1_ab7] Phase-1 Appendix-D per-window count = 427819008 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 638 g).
[LEDGER-CITE:P1_mem_w32_ab12] Phase-1 Appendix-D per-window count = 12288 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 401406 g).
[LEDGER-CITE:P1_mem_w32_ab4] Phase-1 Appendix-D per-window count = 2048 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 1566 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 738197504 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w32_ab7] Phase-1 Appendix-D per-window count = 144703488 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 12542 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 74621382 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 8735115264 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 268435456 across P1_G_WIN = 5862346325523254656177021713 windows (unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*36339073028 = 109017219084) + write_enable_mux (3*331394646144 = 994183938432) + call_frame_mux (146205869908) = 1249407027424 g/win across P1_G_WIN = 5862346325523254656177021713 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A per-window count = 15601183 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A per-window count = 7866311 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A per-window count = 65546 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A per-window count = 24 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A per-window count = 30 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A per-window count = 84 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A per-window count = 131122 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A per-window count = 17043115 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_mem_r32_ab2] Phase-2 Appendix-A per-window count = 3 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 288 g).
[LEDGER-CITE:P2_mem_w32_ab2] Phase-2 Appendix-A per-window count = 4 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 390 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A per-window count = 2 across R40_G_WIN = 261871820586539499276892106534441 windows (unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A direct gates per window: control_decode (3*131170 = 393510) + write_enable_mux (3*2103392 = 6310176) + call_frame_mux (47215) = 6750901 g/win across R40_G_WIN = 261871820586539499276892106534441 windows; plus final exit = 4546 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_m1_v4.c`)

- **Byte-Exact Listing Parity (`a5519e97` rule):** `sha256(exhibited_c_listing) == sha256(compiled_source) == 6eee5d8117f709aed74838f7525d7342ae494ee9f4e44f37ae4401276a9d4752` (`64,081` bytes, byte-identical, compiled with `-Wall -Wextra -Werror`, zero bare function designators, zero variable shifts, `nm -u` = `independent_uniform_random256` only).

```c
/*
 * r40_b31_routeB_twophase_m1_v4.c — Self-Contained Two-Phase Freestanding C99 Attack Program (v4)
 * Yukon SHA-256 R=40 Ordinary 2-Block Collision (M=1 Single-Core, Zero-ROM, Zero Precomputed Advice)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count).
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * v4 Architecture Upgrades:
 *   - Phase 1 (Appendix D): 4-stage early-split constant-shift BitWave SWAR eq13 existence
 *     (b=0..1, 2..5, 6..13, 14..31 with program-enforced window caps CAP_B2/CAP_B6/CAP_B14/CAP_EQ13),
 *     paired with u64 SWAR forward + exact bw_lsb_rev_step_u backward adjoint inside extract_lsbeq_fiber
 *     (zero ab=12 RAM arrays, mask-independent exact degree gate |Sol(eq_t)| <= D_MAX_t matching the
 *     three-axis + four-way conjunction GPU ladder binary bit-for-bit).
 *   - Phase 2 (Appendix A): M=1 register-only online standard-IV Block-0 search (S_15 hoisted,
 *     24 unmodified rounds r=15..38, single 32-bit A_38 compare + r=39 A_39 check, CAP_A38=4, CAP_G1=3;
 *     ZERO Bloom/tag RAM reads, ZERO Poissonization, ZERO bucket-uniformity assumption).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* Oracle primitive: 256 fresh independent uniform random bits per call */
typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

/* Phase-1 window & cap parameters (synchronized 1:1 to gate-ledger.json & claim.json) */
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS  268435456u             /* 2^28 outer eq13 trials per Phase-1 window */
#endif
#ifndef P1_CAP_B2
#define P1_CAP_B2      157941760u             /* E[surv b=2] = 157,303,296; P(Bin >= cap) < 2^-500 */
#endif
#ifndef P1_CAP_B6
#define P1_CAP_B6      74448896u              /* E[surv b=6] = 74,088,192; P(Bin >= cap) < 2^-500 */
#endif
#ifndef P1_CAP_B14
#define P1_CAP_B14     20447232u              /* E[surv b=14] = 20,132,659; P(Bin >= cap) < 2^-500 */
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13    1130496u               /* E[eq13/win] = 1,106,432; P(Bin >= cap) < 2^-300 */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13     12288u                 /* E[F13/win] = 10,240; P(Bin >= cap) < 2^-200 */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12    128u                   /* E[eq12/win] = 41.0; P(Bin >= 129) < 2^-90 */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12     1u                     /* E[F12/win] = 2^-13.68; rel loss P(>=2|>=1) < 2^-14.7 */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10    2u                     /* E[eq10|F12] = 2^-10.86; P(>= 3) < 2^-30 */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3      1u                     /* E[S3|F12] = 2^-28.47; rel loss < 2^-29 */
#endif
#ifndef P1_D_MAX_GPU
#define P1_D_MAX_GPU   2048u                  /* Mask-independent exact degree gate for eq13/eq12 */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST  65536u                 /* Mask-independent exact degree gate for eq11/eq10 (matches ladder) */
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 4096u                 /* ab=12 output buffer for F_11/F_10-passing roots (E <= 35 << 4096) */
#endif
#ifndef P1_WIN_DFS_ITERS
#define P1_WIN_DFS_ITERS  3600000000u         /* Window-wide eq13 DFS cap (E=3.374B, sd=5.79M, +39 sigma!) */
#endif
#ifndef P1_DFS_ITERS_GPU
#define P1_DFS_ITERS_GPU  131072u             /* >= 64 * P1_D_MAX_GPU: mathematical exhaustion guaranteed */
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u            /* >= 64 * P1_D_MAX_HOST: mathematical exhaustion guaranteed */
#endif
#ifndef P1_OUT_CAP_R13
#define P1_OUT_CAP_R13    128u                /* ab=7 output buffer for F_13-passing roots (E=0.008/eq13) */
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12    16u                 /* ab=4 output buffer for F_12-passing roots */
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI    0x0000000012F1381FULL  /* Exact engine-synchronized 128-bit P1_G_WIN hi */
#endif
#ifndef P1_G_WIN_LO
#define P1_G_WIN_LO    0x1988522D70B42311ULL  /* Exact engine-synchronized 128-bit P1_G_WIN lo */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK  0xFFFFFFFFu            /* Full 32-bit exact schedule fiber equality in production */
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK     0xFFFFFFFFu            /* Full 32-bit exact Round-5 Ch equality (dW[5]==0) in production */
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u                /* Exact 2^18 exhaustive lo18 domain in scan_ch_s0_one */
#endif
#ifndef P1_S3_TOT_ITERS
#define P1_S3_TOT_ITERS  67108864u            /* Program-enforced call-wide DFS iteration bound (>3.3x max obs 19.9M) */
#endif
#ifndef P1_S3_TOT_LEAVES
#define P1_S3_TOT_LEAVES 8388608u             /* Program-enforced call-wide hi11 leaf bound (>2.8x max obs 3.00M) */
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP  134217728u             /* 2^27 exact exhaustive ChEq(w6) DFS bound (NAF(DW4)=5 => hw>=5 => <=2^27 roots always!) */
#endif

/* Phase-2 window & cap parameters (synchronized 1:1 to gate-ledger.json & claim.json) */
#define R40_WIN_DRAWS  65536u
#define R40_CAP_A38    4u                     /* E[A38/win]=2^-16; P(Bin>=5)<2^-86 */
#define R40_CAP_G1     3u                     /* E[G1/win]=2^-48; P(Bin>=4)<2^-196 */
#ifndef R40_G_WIN_HI
#define R40_G_WIN_HI   0x00000CE9497CF691ULL  /* Exact engine-synchronized 128-bit R40_G_WIN hi */
#endif
#ifndef R40_G_WIN_LO
#define R40_G_WIN_LO   0x04B985157C5E2E29ULL  /* Exact engine-synchronized 128-bit R40_G_WIN lo */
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
static u32 g_r13_buf[P1_OUT_CAP_R13];
static u32 g_r12_buf[P1_OUT_CAP_R12];
static u32 g_r11_buf[P1_OUT_CAP_HOST];
static u32 g_r10_buf[P1_OUT_CAP_HOST];
static u32 g_win_it_rem = 0u;
u8  g_r40_out_m0[128];
u8  g_r40_out_m1[128];
u32 g_r40_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 rl32(u32 x, u32 n) { return (x << n) | (x >> (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u64 m;
    m = 0ULL - (u64)((idx >> 5u) & 1u); x = (x & ~m) | ((x >> 32u) & m);
    m = 0ULL - (u64)((idx >> 4u) & 1u); x = (x & ~m) | ((x >> 16u) & m);
    m = 0ULL - (u64)((idx >> 3u) & 1u); x = (x & ~m) | ((x >>  8u) & m);
    m = 0ULL - (u64)((idx >> 2u) & 1u); x = (x & ~m) | ((x >>  4u) & m);
    m = 0ULL - (u64)((idx >> 1u) & 1u); x = (x & ~m) | ((x >>  2u) & m);
    m = 0ULL - (u64)( idx        & 1u); x = (x & ~m) | ((x >>  1u) & m);
    return (u32)(x & 1ULL);
}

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
 * APPENDIX D — PHASE 1 (v4): 4-STAGE EARLY-SPLIT SWAR + EXACT ADJOINT REVERSE PRUNING
 * ========================================================================================== */
typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct {
    u32 a1_mb, a1_mx, a2_mb, a2_mx;
    u32 e1_cb, e1_ce, e2_cb, e2_ce;
    u32 ca1, ca2, ce1, ce2, rhs;
    u64 cur;
} bw_stream_t;

typedef struct { u32 ok, w; } root1_t;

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

/* Exact constant-shift SWAR backward adjoint of bw_lsb_step_u (verified 0/2000 mismatches) */
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u16 A, u16 B, u16 C, u16 D, u32 br,
                                    u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        u64 m4 = 0ULL - (u64)(be2 ^ 1u); { u64 t = v & 0x5555555555555555ULL; v = (v & ~m4) | ((t | (t << 1u)) & m4); }
        u64 m3 = 0ULL - (u64)(be1 ^ 1u); { u64 t = v & 0x3333333333333333ULL; v = (v & ~m3) | ((t | (t << 2u)) & m3); }
        u64 m2 = 0ULL - (u64)(ba2 ^ 1u); { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = (v & ~m2) | ((t | (t << 4u)) & m2); }
        u64 m1 = 0ULL - (u64)(ba1 ^ 1u); { u64 t = v & 0x00FF00FF00FF00FFULL; v = (v & ~m1) | ((t | (t << 8u)) & m1); }
    } else {
        u64 m4 = 0ULL - (u64)be2; { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = (v & ~m4) | ((t | (t >> 1u)) & m4); }
        u64 m3 = 0ULL - (u64)be1; { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = (v & ~m3) | ((t | (t >> 2u)) & m3); }
        u64 m2 = 0ULL - (u64)ba2; { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = (v & ~m2) | ((t | (t >> 4u)) & m2); }
        u64 m1 = 0ULL - (u64)ba1; { u64 t = v & 0xFF00FF00FF00FF00ULL; v = (v & ~m1) | ((t | (t >> 8u)) & m1); }
    }
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (g1 ^ g2)));
    u16 br_m = (u16)(0u - br);
    u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)((~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ ((~k1) & g_sub));
    u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL);
    u16 v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
    u16 m00 = (u16)(~t2 & ~t1), m01 = (u16)(~t2 & t1), m10 = (u16)(t2 & ~t1), m11 = (u16)(t2 & t1);
    u16 c0 = (u16)((~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11)));
    u16 c2 = (u16)((~p_odd) & ((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11)));
    u16 c1 = (u16)(  p_odd  & ((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11)));
    u16 c3 = (u16)(  p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11)));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = 1ULL << 32u;
    return st;
}

ALWAYS_INLINE bw_stream_t bw_advance_n(bw_stream_t st, u32 n_bits) {
    for (u32 i = 0u; i < n_bits; i++) {
        u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = (u16)(0u - (st.a1_mb & 1u)), a1_mx = (u16)(0u - (st.a1_mx & 1u));
        u16 a2_mb = (u16)(0u - (st.a2_mb & 1u)), a2_mx = (u16)(0u - (st.a2_mx & 1u));
        u16 e1_cb = (u16)(0u - (st.e1_cb & 1u)), e1_ce = (u16)(0u - (st.e1_ce & 1u));
        u16 e2_cb = (u16)(0u - (st.e2_cb & 1u)), e2_ce = (u16)(0u - (st.e2_ce & 1u));
        u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1)))));
        st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br, ba1, ba2, be1, be2, 0u)
               | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                               (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br, ba1, ba2, be1, be2, 1u);
        st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
        st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
        st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    }
    return st;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    st = bw_advance_n(st, 32u);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/*
 * Constant-shift u64 SWAR + exact bw_lsb_rev_step_u adjoint extractor with mask-independent
 * exact degree gate |Sol(eq)| <= d_max.
 * Uses bijective 1-bit constant-rotate register streams (ZERO flag arrays, ZERO stk_acc RAM,
 * single packed u8 stk_su[33], ZERO ab=12 RAM, ZERO variable shifts, ZERO partial lists!).
 */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 *out_w, u32 out_cap, u32 d_max, u32 max_iters, u32 use_win_budget) {
    u64 reach[33], valid[33];
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    reach[0] = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = (u16)(0u - (a1_mb_w & 1u)), a1_mx = (u16)(0u - (a1_mx_w & 1u));
        u16 a2_mb = (u16)(0u - (a2_mb_w & 1u)), a2_mx = (u16)(0u - (a2_mx_w & 1u));
        u16 e1_cb = (u16)(0u - (e1_cb_w & 1u)), e1_ce = (u16)(0u - (e1_ce_w & 1u));
        u16 e2_cb = (u16)(0u - (e2_cb_w & 1u)), e2_ce = (u16)(0u - (e2_ce_w & 1u));
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1_))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2_))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2_)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1_)))));
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        reach[b + 1u] = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
    }
    u64 vnext = reach[32];
    valid[32] = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u16 a1_mb = (u16)(0u - (a1_mb_w & 1u)), a1_mx = (u16)(0u - (a1_mx_w & 1u));
        u16 a2_mb = (u16)(0u - (a2_mb_w & 1u)), a2_mx = (u16)(0u - (a2_mx_w & 1u));
        u16 e1_cb = (u16)(0u - (e1_cb_w & 1u)), e1_ce = (u16)(0u - (e1_ce_w & 1u));
        u16 e2_cb = (u16)(0u - (e2_cb_w & 1u)), e2_ce = (u16)(0u - (e2_ce_w & 1u));
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1_))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2_))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2_)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1_)))));
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        vnext = reach[b] & rev;
        valid[b] = vnext;
    }
    if ((valid[0] & (1ULL << 32u)) == 0ULL) return 0u;

    /* Constant-shift register-rotate iterative DFS (ZERO flag arrays, ZERO stk_acc RAM!) */
    u8 stk_su[33];
    int32_t sp = 0;
    u32 acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    stk_su[0] = 2u; /* u=0 (bits 7..6), s=2 (bits 5..0) */
    u32 rem_it = max_iters;
    if (use_win_budget && g_win_it_rem < rem_it) rem_it = g_win_it_rem;
    u32 iter = 0u;
    for (iter = 0u; iter < rem_it && sp >= 0; iter++) {
        if (sp == 32) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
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
            if (ok && cnt < out_cap) out_w[cnt++] = w;
            sp--;
            acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
            a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
            e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            continue;
        }
        u32 packed = (u32)stk_su[sp];
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp >= 0) {
                acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        stk_su[sp] = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        int32_t ceq = (int32_t)(s & 3u) - 2;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        int32_t sum = (int32_t)((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                    + (int32_t)((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                    - (int32_t)((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                    - (int32_t)((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                    - (int32_t)(rhs_w & 1u) + ceq;
        if ((sum & 1) == 0) {
            u32 nceq = (u32)((sum >> 1) + 2) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(valid[sp + 1], sw)) {
                sp++;
                stk_su[sp] = (u8)((lane << 2u) | nceq);
                acc = (acc >> 1u) | (u << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
            }
        }
    }
    if (use_win_budget) {
        g_win_it_rem = (g_win_it_rem > iter) ? (g_win_it_rem - iter) : 0u;
    }
    if (high_deg || sp >= 0) return 0u;
    return cnt;
}

/* Constant-shift multi-root ChEq(w6) DFS intersected with F_6 (enforcing dW[5]==0 under P1_R5_MASK) */
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs, u32 dW6) {
    u8 be1[32], be2[32], br[32], c1b[32], c1e[32], c2b[32], c2e[32], rm[32];
    u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
    u32 ec1 = el4 & e3, ee1 = ~el4, ec2 = er4 & e3, ee2 = ~er4;
    for (u32 b = 0u; b < 32u; b++) {
        be1[b] = (u8)(ce1_w & 1u); be2[b] = (u8)(ce2_w & 1u); br[b] = (u8)(rhs_w & 1u); rm[b] = (u8)(msk_w & 1u);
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
            u8 stk_st[12], stk_u[12];
            u32 stk_acc[12];
            int32_t sp = 0;
            stk_st[0] = (u8)init_s; stk_u[0] = 0u; stk_acc[0] = 0u;
            for (; tot_it < P1_S3_TOT_ITERS && sp >= 0 && tot_leaves < P1_S3_TOT_LEAVES; tot_it++) {
                if (sp == 11) {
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
    if (!bitwave_lsb_exists_full(eq11)) return 0u;
    u32 n11 = extract_lsbeq_fiber(eq11, 11u, g_r11_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST, 0u);
    u32 n_eq10 = 0u, n_s3 = 0u;

    for (u32 i11 = 0u; i11 < n11 && n_eq10 < P1_CAP_EQ10 && n_s3 < P1_CAP_S3; i11++) {
        u32 w11 = g_r11_buf[i11];
        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
        u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
        if (AL3 != AR3) continue;
        u32 T1_6_L = sv.AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
        u32 T1_6_R = sv.AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
        u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K40[10];
        u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K40[10];
        u32 rhs10  = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((sv.T1_9_R - sv.T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
        lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
        if (!bitwave_lsb_exists_full(eq10)) continue;
        n_eq10++;
        u32 n10 = extract_lsbeq_fiber(eq10, 10u, g_r10_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST, 0u);

        for (u32 i10 = 0u; i10 < n10 && n_s3 < P1_CAP_S3; i10++) {
            u32 w10 = g_r10_buf[i10];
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
            u32 dW5_res = rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2));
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

/* Single Phase-1 window with 4-stage early-split eq13 filter (b=0..1, 2..5, 6..13, 14..31) */
LOCAL_NOINLINE u32 phase1_run_window(void) {
    u32 n_b2 = 0u, n_b6 = 0u, n_b14 = 0u;
    u32 n_eq13 = 0u, n_f13 = 0u, n_eq12 = 0u, n_f12 = 0u;
    g_win_it_rem = P1_WIN_DFS_ITERS;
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

        /* 4-stage early-split eq13 gate: b=0..1 (2b), b=2..5 (4b), b=6..13 (8b), b=14..31 (18b) */
        bw_stream_t st = bw_advance_n(bw_stream_init(eq13), 2u);
        if (st.cur && n_b2 < P1_CAP_B2) {
            n_b2++;
            st = bw_advance_n(st, 4u);
            if (st.cur && n_b6 < P1_CAP_B6) {
                n_b6++;
                st = bw_advance_n(st, 8u);
                if (st.cur && n_b14 < P1_CAP_B14) {
                    n_b14++;
                    st = bw_advance_n(st, 18u);
                    if (st.cur && n_eq13 < P1_CAP_EQ13) {
                        n_eq13++;
                        u32 n13 = extract_lsbeq_fiber(eq13, 13u, g_r13_buf, P1_OUT_CAP_R13, P1_D_MAX_GPU, P1_DFS_ITERS_GPU, 1u);
                        for (u32 i13 = 0u; i13 < n13; i13++) {
                            u32 w13 = g_r13_buf[i13];
                            if (n_f13 < P1_CAP_F13) {
                                n_f13++;
                                u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
                                u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
                                u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5), T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
                                u32 CE8_L = CE8_Lb - CH(EL11, EL10, EL9), CE8_R = CE8_Rb - CH(ER11, ER10, ER9);
                                u32 rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
                                lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
                                if (bitwave_lsb_exists_full(eq12) && n_eq12 < P1_CAP_EQ12) {
                                    n_eq12++;
                                    u32 n12 = extract_lsbeq_fiber(eq12, 12u, g_r12_buf, P1_OUT_CAP_R12, P1_D_MAX_GPU, P1_DFS_ITERS_GPU, 0u);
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
                                            g_surv_f12.w13 = w13; g_surv_f12.w12 = g_r12_buf[i12];
                                            g_surv_f12.t4 = t4;
                                            has_surv = 1u;
                                        }
                                    }
                                }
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
 * APPENDIX A — PHASE 2: M=1 ZERO-ROM REGISTER-ONLY ONLINE STANDARD-IV 2-BLOCK COLLISION ENGINE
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

u32 r40_b31_routeB_twophase_m1_v4_attack(void) {
    g_core.valid = 0u;
    g_r40_found  = 0u;
    if (!phase1_find_routeB_core()) return 0u;
    return phase2_online_m1();
}
```

## Declared premise H5: schedule-tail distribution of W[17..25]

**Statement (H5-schedule-tail-distribution, score-critical through H3).** In the online Phase-2 search the message words W[17..25] of every candidate block are produced by the SHA-256 message schedule from that block's W[0..15] and are therefore mutually correlated. The trusted splitting experiment `verify_h3_smc_tail.py` replays a real ring-conditioned partial-mask Phase-1 core and draws the words used at rounds r=17..25 independently at successive stages. H5 is the premise that this independent-word draw models the schedule-expanded production distribution of W[17..25] for the r=18..24 conditional transitions, so that the per-stage survival rates it estimates, and the charged state-tail lower bound p_state_lcb = 2^-28.639604 of H3, apply to the production blocks.

**In-package evidence.** (1) `verify_fips_s26_witness.py` verifies exhibited witness pairs end to end under the exact FIPS-180-4 message schedule: the words W[16..39] are schedule-expanded from W[0..15], and the r=17..25 differential path, the S_25 -> S_26 cancellation and the 40-round equality are realized on schedule-expanded words. (2) `verify_h3_smc_tail.py` (organizer-executed, real_cores_ok=4) measures the per-stage transition rates under the independent-word draw on real Phase-1 cores.

**Scope and extrapolation.** H5 extrapolates from the independent-word model of W[17..25] to the schedule-expanded words of the production block. The exhibited witnesses show that the schedule-expanded path realizes the transitions; the per-stage rates themselves are measured only under the independent-word draw.

**Limitations and sensitivity.** No experiment in this package measures the per-stage survival rates under schedule-expanded W[17..25]; a same-seed comparison of the two draws is the next evidence step. If the schedule-expanded rates were lower than the independent-word rates by a factor f over the r=18..24 transitions, the charged time_log2 would rise by log2(f); no credit is taken for any excess the other way.

## Fixed-core success bound (declared premise H5-fixed-core-amplification) and consolidated cap losses (H6-cap-loss-budget)

**Why the mean bound is not substituted.** Phase 2 retains one runtime core and runs all of its `N` draws against it. For the success function `s(p) = 1 - (1 - K p)^N` (with `K` the fixed fiber/target factor, `p_hit_single = K p`), `s` is concave in `p`, so `E[s(p_core)] <= s(E[p_core])`: substituting a bound on the across-core mean into `s` does not lower-bound the expected success of a randomly produced core. The certification below therefore uses a per-core bound.

**Order-statistic bound (premise H5-fixed-core-amplification).** Let `p_1, ..., p_66` be the state-tail probabilities of the 66 panel cores and `p_new` that of the runtime core, modeled as independent draws from one continuous population (the same population premise as the `H3` limitation). Then `P(p_new >= min_i p_i) = 66/67` exactly, and since `s` is increasing, `E[s(p_new)] >= (66/67) * s(p_(1))` with `p_(1) = min_i p_i`. The smallest panel estimate is `2^-28.425091` (panel range `27.791359`-`28.425091` b, standard deviation `0.131670` b). With the Phase-2 draw count `N` fixed by the ledger, `s(2^-28.425091) = 1 - (1 - 0.393940404040)^(2^(28.639604 - 28.425091)) = 1 - (1 - 0.393940404040)^1.160312 = 0.440693`, hence `E[s(p_new)] >= (66/67) * 0.440693 = 0.434116` and, with the Phase-1 success `0.99` (`H4`), `p_total >= 0.99 * 0.434116 = 0.429775`.

**Consolidated cap and truncation losses (premise H6-cap-loss-budget).** Every cap in the program discards candidates and never creates a success, so each cap can only lower the success probability; the per-cap tail bounds stated with the constants in Appendix A are summed here. Relative loss `L_cap <= 2^-14.7` (`P1_CAP_F12 = 1`: `P(>= 2 | >= 1) < 2^-14.7`) `+ 2^-29` (`P1_CAP_S3`) `+ 2^-30` (`P1_CAP_EQ10`) `+ 2^-86` (`R40_CAP_A38`) `+ 2^-90` (`P1_CAP_EQ12`) `+ 2^-196` (`R40_CAP_G1`) `+ 2^-200` (`P1_CAP_F13`) `+ 2^-300` (`P1_CAP_EQ13`) `+ 3 * 2^-500` (`P1_CAP_B2`, `P1_CAP_B6`, `P1_CAP_B14`) `< 2^-14.70`; `P1_W6_DFS_CAP = 2^27` is an exact exhaustive bound (no loss) and `P1_OUT_CAP_HOST = 4096` against an expectation of at most 35 outputs has a Poisson tail below `2^-500`. Net certified success: `p_total * (1 - L_cap) = 0.429775 * (1 - 2^-14.70) = 0.429759 > 0.39`.

**Tolerance and limitation.** The certification holds for any runtime core with `p_new >= 2^-28.611303`, i.e. down to `0.186` b (a factor `1.138`) below the smallest panel estimate; premise H5 therefore also covers the estimation error of the smallest panel estimate up to that factor. No separate per-core confidence interval is given in this package; if the runtime core's probability were a factor `g > 1.138` below the smallest panel estimate, the success budget would fall below 0.39 and the charged time_log2 would rise by `log2(g / 1.138)`.
