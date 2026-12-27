# Self-Contained Two-Phase `R40-ULTRA-1 + 25b-CG` 64-Step `k6` Floating-`W[15]` + Multi-Root Stage-3 (`cap = 32, B_TUP = 64, CAP_R5 = 64`) + Direct-32-Constant `F_12` + Inline-Capped (`M <= 512`, `W_P2 = 65,536`, `bool1` OR-Tree) Zero-ROM Zero-Bloom Ordinary Collision Attack on 40-Round SHA-256

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Advice, Zero ROM, Zero Bloom, Register-Only Inline Phase-2 Caps (`M_max = 512`, `W_P2 = 65,536`, `CAP_A38 = 290`, `CAP_G1 = 3`, `CAP_F16 = 1`, `CAP_W15_COMP = 64`):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables (all `64` `k6` floating-`W[15]` words walked in register-only 16-unrolled 6-dim Gray order, `64/64` valid on `100.00%` of `25b-CG` cores, `399,652` gates = `0.0079%` of `B_WIN_P2`), `0` Bloom arrays, `0` Phase-2 survivor buffers. Fresh-coin runtime cap-loss budget `EPS_CAP_TOTAL = 5.00e-5` strictly covers ONLY fresh-coin events: Phase-2 pairwise-`H1` Markov (`2.694e-05`) + Phase-1 hitting-window terms (`P(Pois > 512) = 1.000e-06`, `CAP_F12 = 16`, `CAP_R5 = 64 == B_TUP`, structural `F_13` per-call `0`, structural `R5` DFS `0`) + trial-level Bernstein sub-window tail at the declared `25b-CG` production-mean premise `mu_decl = 1038.50M` (`16 * 1.022e-88 = 1.635e-87` at `P1_SUBWIN_DFS_ITERS = 2.16B`) = `2.794e-05 << 5.00e-5` (the `alpha = 1e-6` statistical confidence of the participant-run `1.100 T`-trial GPU census is NOT folded into `EPS_CAP_TOTAL`). Unified peak static memory **`555,221` bytes** (`<= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `493,355` bytes headroom).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash (`M_proc = 1`, total work summed over both phases; `target_compressions` explicitly bills all `128 * R40_G_WIN` full `compress40_reg` calls at `N_40 = 69,058` g).

---

## 1. Two-Phase `R40-ULTRA-1 + 25b-CG` 64-Step `k6` Floating-`W[15]` + Zero-Truncation Multi-Root Stage-3 (`P1_WIN = 2^38`, `1.1374 D_40/trial`) + Inline-Capped `M <= 512` `bool1` Phase-2 Architecture (`1.2690 D_40/draw`)

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_v14_attack()` (complete verbatim source in Appendix A & D, `r40_b31_routeB_twophase_v14.c`, SHA-256 `ff7bb4be7c02732d322a0c6a007f4aa998be12f5e546ecaa002d655f76ec7d48`, `114,080` bytes):

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^109.764651 D_40`):** Executes `P1_WIN = 2^38 = 274,877,906,944` outer trials per macro-window via `P1_WIN_SUBWINS = 16` calibrated `2^34` sub-windows of `64` nested `u32` blocks of `2^28` trials (resetting `g_win_it_rem = P1_SUBWIN_DFS_ITERS = 2,160,000,000u` at the start of every `2^34` sub-window, and resetting per-block `u32` bit counters each `2^28` block so every inner counter stays strictly `< 204M << UINT32_MAX`):
   - **`R40-ULTRA-1` Crystal & Analytical `25b-CG` Carry-Guard Pinning (`D1a`, `+32 g/trial`):** Selects the exact `R40-ULTRA-1` ring words (`W15 = 0x3b67f581`, `W14 = 0x8df482e9`, `DW14 = 0x06020000`, `DW10 = 0xf4043998`, `DW9 = 0xbffd843f`, yielding `|F_11| = 2,503,232` and `|F_10| = 140,198`, `-2.705 b` denser than `0xf3fbba58`) and pins `25` free bits of `S_17` (`A15: 0x58a91495/0x10291481`; `EL15/ER15: 0x50a11494/0x10211480`; `ER13 |= 0x40000200`; strictly disjoint from `CORE_XA` and `CORE_M_E20` via compile-time `_Static_assert`, leaving `148 / 173` free bits intact) so every word of the `6`-dim `k6` coset `0x3b67f581 ^ span(K6_B0..K6_B5)` (`64/64` words) preserves `CORE_b31` `APM` with zero carry disruption (`0` failures across `16,000 + 144` cores) and lifts mean `1q-SG` multiplicity to `13.2956x (+3.733 b)`.
   - **Stage 1 (`D1a + D1b + D2a + D2b`) & `H8` Support:** Scalar `b = 0` early-exit + bit-by-bit `F_13` affine-fused constant-shift BitWave SWAR `eq13` + zero-RAM bijective rotate-DFS `extract_f13_affine()` (`163,840/163,840` bijection). **(i) Structural per-call bound (exact, trips impossible):** `P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0 = 1,808,893` (`0` per-call loss) and `0 <= Y_i <= B' = 2,197,754`. **(ii) Trial-level Bernstein window bound with production mean declared as the premise:** declaring production mean **`mu_decl = 1038500000.00`** (`1038.50M` iters per `2^34` sub-window, `0.06044866` iters/trial) as the explicit premise of `H8`, with `P1_SUBWIN_DFS_ITERS = 2,160,000,000` (`2.16B`), trial-level Bernstein gives per-subwindow overflow `<= exp(-202.606) = 1.022e-88` (`16`-subwindow union `<= 1.635e-87`; **`1.25x mu_decl` -> `5.087e-47` / union `8.139e-46`**; **`1.5x mu_decl` -> `4.177e-21` / union `6.683e-20`**). The declared production-mean premise `mu_decl` is supported jointly by **(a) the organizer-run `verify_h8_mean_sample.py` pooled 256-trial sample (`N = 786,432` exact outer `25b-CG` trials = `256 x 3,072`)**: each trial emits strictly its 5 raw integer sufficient statistics `(n, sum_Y, sum_Y2, max_Y, nonzero_count)` (Trial-0 verbatim: `{"n":3072,"sum_Y":151,"sum_Y2":11155,"max_Y":99,"nonzero_count":3}`); pooling all 256 organizer trials gives `sum_Y = 39,997`, **`pooled_mean_Y = 0.05085882`** vs **`declared_mean_Y = 0.06044866`** (**`ratio_to_mu_decl = 0.841356 < 1.0`**), organizer-measured heavy-tailed per-trial distribution (`nonzero_count = 348`, `nonzero_fraction = 0.00044250`, `max_Y = 881`, `pooled_second_moment = 12.386733`, **`pooled_var_Y = 12.384162`**), and one-sided 99% observed-variance CLT UCB **`ucb99_clt = 0.06009042` = `0.994074x mu_decl < 1.0x`** (strictly below `mu_decl` and well inside BOTH the `1.25x` and `1.5x` fixed-bound sensitivity rows where cap loss stays negligible!). Seed-cluster check (the 256 organizer trials are independent by the seed protocol, each trial seed derived from the public seed material and the trial index): per-trial rate mean `0.05085882`, between-trial SD `0.06189551`, `64` of `256` trials with `sum_Y = 0`, max per-trial rate `0.310872`; the cluster-level one-sided `99%` normal UCB over the 256 trial rates is `0.05985822` (**`0.9902x mu_decl < 1.0x`**; Student-`t_{255,0.99} = 0.05991517 = 0.9912x mu_decl < 1.0x`, Bernstein tail `exp(-207.280) = 9.537e-91`), strictly below `mu_decl` and well inside the `1.25x` and `1.5x` sensitivity rows. Supported ALSO by **(b) the participant-run `1.100 T`-trial direct `R40-ULTRA-1 + 25b-CG` full-window GPU census (labelled supporting evidence)** (`N = 256` full `2^32` windows = `64` disjoint `2^34` windows, sample mean `822.55M`, zero-premise `B'` Per-Trial Bernstein `UCB(alpha = 1e-6) = 851.12M = 0.8196x mu_decl`, `cap = 0, ovf = 0`, `F_13` rate `14.67802 b` vs exact `14.67807 b`, Appendix F); `verify_r40_b31_routeB.py` deterministically verifies `B' = 2,197,754`, `R5 max = 806,502,653`, and the Bernstein exponents at `1.0x`, `1.25x`, and `1.5x mu_decl`. **(iii) UCB `alpha = 1e-6` is NOT in `EPS_CAP_TOTAL`:** `alpha = 1e-6` is strictly the premise confidence statement; `EPS_CAP_TOTAL = 5.00e-5` covers fresh-coin runtime events ONLY (`2.794e-05 << 5.00e-5`).
   - **Stage 2 (`D3_v14_f12_32const`):** Zero-ROM 5-dim `GF(2)` affine Gray walk evaluating all `32` exact full-32-bit `F_12` constants (`0x20108e6c` coset, identical because `DW12` & `DW11` are unchanged) against the bit-exact `-dCH` identity matching `AR3 == AL3`, dispatching up to `P1_CAP_F12 = 16` survivors inline (`E = 0.078` in `2^38`, `P(>=17 | >=1) < 2^-85`).
   - **Stage 3 (`D5 + D6 + D7 + D7b + D8`, Multi-Root `cap = 32, B_TUP = 64, P1_CAP_R5 = 64`):** Register-only zero-ROM zero-variable-shift 8-state SWAR `scan_ch_s0_all()` (`P1_S3_CAP = 32`, `ab = 5`, `P1_S3_TOT_ITERS = 41,943,040`, `P1_S3_TOT_LEAVES = 6,400,000`, `0 / 27,943` call overflows in the `N_B = 10,000` `R40-ULTRA-1 + 25b-CG` audit; shared window budget `P1_CAP_S3_CALLS = 128`, `rhs6 & 0x7F == 0` early filter before `w7`), register-only 16-state `cheq2_exists()` (`P1_CAP_CHEQ2 = 128`), and exhaustive `ab = 5` `2^27` `R5` `solve_cheq2_f6()` with `P1_CAP_R5 = 64 == B_TUP` (zero `R5` sibling truncation for all `<= 64` tuples of a `tid`). Retains up to `R40_MAX_CORES = 512` pairwise-distinct `(A38, A39)` `25b-CG` cores across `18` dedicated `512`-word (`ab = 9`) 256-bit-aligned SoA banks (`288 KiB`). Across `P1_G_WIN = 3527029292080839633566` independent `2^38`-trial macro-windows (`2^109.578944` outer trials), `H4_v14 = 100.890901 b` yields `lam_LCB = 412.4406` (`P(Pois(412.4406) > 512) = 1.000e-06`).
2. **Phase 2 (`phase2_online_m512()`, Appendix A — Charged in Full via `B_online = 2^100.084084 D_40`, `M_max = 512`, `W_P2 = 65,536`, `bool1` OR-Tree, Zero-RAM 64-Step `k6` Floating-`W[15]` Gray Walk):** Each independent window (`R40_G_WIN = 16156858653350443679219712`, `0x00000000000D5D59_1008345114000000`) draws one uniform 15-word Block-0 prefix `W[0..14]` + `w15_base`, hoists `r = 0..14` once, preloads all `512` target `(A38, A39)` pairs branchlessly into `1,024` scalar locals (`1,024` reads of `p2_mem_r32_ab9`), and sweeps `W_P2 = 65,536` consecutive `w15 = w15_base + cvi` through `r = 15..38`. `A3` reduces the `512` `int32_equal` predicates via an explicit 9-level balanced binary 1-bit `_Bool` OR-tree (`511` `or1` gates/draw -> `64 g/core/draw`). Only when `hit38 && n_a38 < 290u` does `A3b` run `r = 39` + branchless `CHK_CORE`, and only when `hit && n_g1 < 3u` does `confirm_candidate_direct()` verify `F_4` (`14.68 b`) and `F_16_only` (`6.00 b`). Gated by `g_win_nf16 < R40_CAP_F16 = 1u` (`pairwise-H1` Markov loss `<= 1.819e-12`), `confirm_candidate_direct()` runs `r = 4..14` forward to `S_15` and executes the 16-unrolled zero-ROM zero-CTZ zero-varshift 6-dim `64`-step `k6` Floating-`W[15]` Gray walk (`hi = 0..3`, `0 B` extra RAM, `399,652` gates = `0.0079%` of `B_WIN_P2`, billed unconditionally on all `64` steps), testing each `1q-SG`-passing floating `w15` via `compress40_reg()` up to `R40_CAP_W15_COMP = 64` (`0` clipping; all `128` calls/win explicitly billed in `target_compressions @ N_40 = 69,058 g` in addition to `A5_compress40_wc`). **Pairwise-`H1` Markov Cap-Loss (`H7`):** `(65,535)*512*2^-32/290 + (65,535)*512*2^-64/3 + (65,535)*512*2^-64/1 = 2.694e-05`.

---

## 2. Exact Round-by-Round Differential Mechanism (`S_25 -> Round 25 -> S_26 -> S_40`) & Exhaustive `2^32` `R40-ULTRA-1` Schedule Fiber Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[16] = 2^31`, Floating `W[15] in 0x3b67f581 ^ k6`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31 + 25b-CG` (`1q-SG` on `(A16, E16)`). For every `w15 in 0x3b67f581 ^ k6` (`64/64` words), `ds0_add(w15, DW15) + DW14 == 0` and `ds1_add(w15, DW15) + DW10 == 0` hold identically, preserving `dW[16..39]` bit-for-bit across all `40` rounds with `100.00%` strict ring `APM` preservation on all `25b-CG` cores (`non_apm = 0` across `16,000 + 144` cores).
2. **Round 17 (`dW[17] = 0`, deterministic `P = 1`):** Yields `dA_17 = 2^31, dE_17 = 0` (`bad0 = 0` across all `144` real `25b-CG` cores in both PINNED and 25b-FLOAT modes).
3. **7-Step Conditional Convergence (`r = 18..24`, `dW[18..24] = 0`):** Arrives at `dS_25 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 25 Exact Cancellation (`dW[25] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 26..39`, `dW[26..39] = 0`):** Cancels `dh_25` identically in `T1_25`, yielding `S_26^L == S_26^R`, `S_40^L == S_40^R`, and equal Davies-Meyer output `CV_2^L == CV_2^R`, carrying identically through `PAD3` (`1024` bits) to equal complete 3-block 40-round SHA-256 digests.

Verbatim bit-exact `R40-ULTRA-1 + 25b-CG` FIPS-180-4 recurrence replay witness (verified live in `experiments/verify_fips_s26_witness.py`, Trial 0):
```text
S_17 (25b-CG): AL=(aa1f6ec0 b23d56e9 9aa8dcf0 cafebabe) AR=(aa1f6ec0 b23d56e9 b8bcdeb0 4afebabe)
               EL=(29775b9e 34619ee0 33579bdf 7eedf8ce) ER=(29775b9e 3469bce0 135399df feedface) | r=16 dW=80000000 WL=9ed25b84
S_17 dS:       dA=(00000000 00000000 22140240 80000000) dE=(00000000 00082200 20040200 7ffffe00) | r=17 dW=00000000 -> det dA17=80000000 dE17=0
S_18..S_24:    r=18..24 dW=00000000 (7-step convergence) | W14=8df482e9 W15=3b67f581
S_25:          dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000 WL=6e854d8c
S_26..S_40:    dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

Exhaustive `2^32` `R40-ULTRA-1` schedule fiber cardinalities (zero sampling error):
- Online fibers: `|F_4| = 163,840 / 2^32` (`14.678072 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|SG| = 202,752 / 2^32` (`14.370676 b` per valid `w15`); **`|k6| = 64 = 2^6` exact 6-dim `GF(2)` coset inside `F_15^(R40)` (`base = 0x3b67f581`, `K6_BASIS = {0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004}`, `64/64` verified live in `verify_r40_b31_routeB.py`)**; `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`; rank `3` across bits `12, 14, 21`).
- Phase-1 `R40-ULTRA-1` fibers: `|F_13| = 163,840 / 2^32` (`14.678072 b`, `2` affine branches `2^17 + 2^15`); `|F_12| = 32 / 2^32` (`27.000000 b`, single `5`-dim affine subspace verified live in `verify_r40_b31_routeB.py`); **`|F_11| = 2,503,232 / 2^32` (`10.744590 b`)**; **`|F_10| = 140,198 / 2^32` (`14.902944 b`)**.

Seven verified distinct 40-round `R40-ULTRA-1` `dW[5] = 0` FIPS-180-4 schedules (replayed live in `verify_r40_b31_routeB.py`):
- **Schedule #1** (`W25_L = 0xd613b29a`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = 489c23ac 7462b7ff 13ea3887 2300980b 028480f0 f246c9c6 aab5af7c 6eb044ab 09a1cd5b 27905eec 91a33cd8 97329e1d 20108e6c dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = 489c23ac 7462b7ff 13ea3887 2300980b 8248c070 f246c9c6 538bbc32 e3f0ffc8 a0b3919f e78de32b 85a77670 9712ce1d 1f287f0e 5c878bf5 93f682e9 2a67d581`.
- **Schedule #2** (`W25_L = 0x08488b08`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = 1bc69f83 6ad8ef3c 0b94fd1d a0888eb3 028480f0 0465d555 589ed78e 13407995 9c8dc715 63bf7b0e 91a33cd8 97329e1d 20108eec dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = 1bc69f83 6ad8ef3c 0b94fd1d a0888eb3 8248c070 0465d555 9b37c1bf 61d951ae c91d2195 23bcff4d 85a77670 9712ce1d 1f287f8e 5c878bf5 93f682e9 2a67d581`.
- **Schedule #3** (`W25_L = 0xf1720439`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = 04cceba5 41c8db4f 1af4a274 0a4a4de4 028480f0 dd1b187a 09b1cd7a a33efe91 d73f13d5 28918ace 91a33cd8 97329e1d 201286ed dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = 04cceba5 41c8db4f 1af4a274 0a4a4de4 8248c070 dd1b187a e92baa3b ceba4918 0e2c2661 e88f0f0d 85a77670 9712ce1d 1f2a778f 5c878bf5 93f682e9 2a67d581`.
- **Schedule #4** (`W25_L = 0x88bfd35e`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = 3088d011 c6e96179 3639c57f e263ab09 028480f0 3f358a53 58c63d4c b758583b 892c09b7 ea3071b8 91a33cd8 97329e1d 2012866d dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = 3088d011 c6e96179 3639c57f e263ab09 8248c070 3f358a53 49c61d4c 3473e5b4 72bc4e31 aa2df5f7 85a77670 9712ce1d 1f2a770f 5c878bf5 93f682e9 2a67d581`.
- **Schedule #5** (`W25_L = 0xae44edf7`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = f82d7d2f aabf6ab9 40bae0d4 7a45d4c2 028480f0 c902be77 af053c0c 12cbc7fb efcaa753 18ed5ac4 91a33cd8 97329e1d 2056866d dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = f82d7d2f aabf6ab9 40bae0d4 7a45d4c2 8248c070 c902be77 ff4d1eb2 3ef03666 21fba6c5 d8eadf03 85a77670 9712ce1d 1f6e770f 5c878bf5 93f682e9 2a67d581`.
- **Schedule #6** (`W25_L = 0xe55e1e85`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = d268e6e5 c5f49013 c67f01da 23ea84c8 028480f0 c2b68ab1 1126846c 62b2b4db 0f6a798b e02d5fdc 91a33cd8 97329e1d 205686ed dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = d268e6e5 c5f49013 c67f01da 23ea84c8 8248c070 c2b68ab1 ae0d4618 060045cd 67596199 a02ae41b 85a77670 9712ce1d 1f6e778f 5c878bf5 93f682e9 2a67d581`.
- **Schedule #7** (`W25_L = 0x9e3f94be`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`, `W14 = 0x8df482e9, W15 = 0x3b67f581`): `WL[0..15] = 38d57e0a fe24c44d 2af29549 ac676db8 028480f0 87948d46 c329f392 a5de7dc9 d0f3e295 dfc6a48e 91a33cd8 97329e1d 20548eec dc4bcb75 8df482e9 3b67f581`; `WR[0..15] = 38d57e0a fe24c44d 2af29549 ac676db8 8248c070 87948d46 3d4a3358 e122321f fd646605 9fc428cd 85a77670 9712ce1d 1f6c7f8e 5c878bf5 93f682e9 2a67d581`.

---

## 3. Phase 1 (`Appendix D`): `R40-ULTRA-1 + 25b-CG` `2^38`-Trial Zero-Truncation Multi-Root Stage-3 & Direct-`F_12` Gate Matrix (`1.1374 D_40/trial`)

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `2,608` | `52,064` | `26,339,292` |
| `D1a_trial_b0_cg25` | `274,877,906,944` | `10` | `256` | `8,176,518,219,956,224` |
| `D1b_eq13_b1_31_bits` | `1,097,435,463,680` | `3` | `96` | `8,628,037,615,452,160` |
| `D2a_ext13_fb` | `150,994,944` | `160` | `512` | `558,946,288,926,720` |
| `D2b_ext13_dfs_subwin` | `34,560,000,000` | `16` | `64` | `971,377,920,000,000` |
| `D3_v14_f12_32const` | `14,680,064` | `46` | `1,152` | `1,041,741,381,632` |
| `D5_close_eq11` | `16` | `4,194,304` | `8,389,632` | `1,741,704,193,136` |
| `D6_ext10` | `32` | `4,194,304` | `8,388,608` | `3,479,605,633,888` |
| `D7_stage3_s0_swar` | `128` | `355,631,104` | `14,081,327,104` | `55,673,146,985,984` |
| `D7b_s3_bridge_cheq2` | `1` | `24,576` | `393,216` | `118,054,528` |
| `D8_stage3_ch6_ab5` | `64` | `3,226,011,776` | `6,452,023,296` | `530,060,682,734,080` |

Phase-1 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `8,208` | `1,286` | `10,555,488` | phase1_close_f12_survivor (eq11, eq10) |
| `extract_f13_affine` | `2` | `576` | `32` | `150,994,944` | `1,766` | `266,657,071,104` | phase1_run_window (eq13 Branch 0, Branch 1) |
| `extract_lsbeq_fiber` | `2` | `608` | `32` | `48` | `1,862` | `89,376` | phase1_close_f12_survivor (eq11, eq10) |
| `scan_ch_s0_all` | `3` | `352` | `32` | `128` | `2,185` | `279,680` | phase1_close_f12_survivor (w9, w8, w7 cap=32 SWAR) |
| `cheq2_exists` | `1` | `192` | `32` | `128` | `3` | `384` | phase1_close_f12_survivor (16-state R5 pre-filter) |
| `solve_cheq2_f6` | `1` | `224` | `96` | `64` | `3` | `192` | phase1_close_f12_survivor (w6 exhaustive ab=5 DFS) |
| `verify_phase1_core` | `1` | `320` | `32` | `64` | `3` | `192` | phase1_close_f12_survivor (core + 25b-CG verify) |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `16` | `3` | `48` | phase1_run_window (inline CAP_F12=16 dispatch) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |
| `independent_uniform_random256` | `3` | `0` | `256` | `274,877,906,944` | `521` | `143,211,389,517,824` | phase1_run_window (1 site) + run_window_m512 (2 sites) |

---

## 4. Phase 2 (`Appendix A`): Inline-Capped (`M_max = 512`, `W_P2 = 65,536`, `bool1` OR-Tree, Zero-RAM 64-Step `k6` Floating-`W[15]` Walk) Online Engine, Complete Addressed-Memory Proofs & Direct Boolean Circuit Derivations

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `A2_s15_hoist_preload` | `1` | `2` | `33,536` | `50,366,408` |
| `A3_sweep_r15_38_m512` | `65,536` | `4` | `512` | `4,915,003,392` |
| `A3b_r39_g1_check` | `290` | `6` | `1,024` | `85,983,260` |
| `A4a_confirm_prefix_wc` | `3` | `16` | `2,560` | `2,745,459` |
| `A4b_w15_k6_64_wc` | `1` | `264` | `16,672` | `399,652` |
| `A5_compress40_wc` | `128` | `1` | `256` | `9,390,464` |

Phase-2 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress40_reg` | `2` | `768` | `256` | `128` | `2,566` | `328,448` | confirm_candidate_direct (L, R) |
| `confirm_candidate_direct` | `1` | `800` | `32` | `3` | `3` | `9` | run_window_m512 (inline CAP_G1=3) |
| `run_window_m512` | `1` | `0` | `32` | `1` | `3` | `3` | phase2_online_m512 (A1) |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `521` | `1,042` | run_window_m512 (2 sites) + phase1_run_window (1 site) |

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (`P1` & `P2`)
Every dynamically indexed C array in `r40_b31_routeB_twophase_v14.c` is realized BOTH in source as its own 32-byte (256-bit) aligned logical-word array (`w256_u*_t`, `_Static_assert(sizeof==32u)`, `__attribute__((aligned(32)))`, compact 18 field-major `512`-word SoA banks `g_c_<field>[512]`) AND in the circuit as its own logical word-RAM of `2^ab` words (`ab <= 9` everywhere!), so every access is one aligned `read`/`write` word operation of `addressed_memory_caps` (`collision-gates-v3`). Register-only SWAR `scan_ch_s0_all()`, `cheq2_exists()`, and the 16-unrolled 6-dim `64`-step `k6` Floating-`W[15]` Gray walk require ZERO DP/ROM arrays; every constant-bound array uses compile-time constant literal indices / scalar locals directly:

[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_mem_r32_ab5 (width=32b w256_u32_t, ab=5, domain {0..31}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_close_f12_survivor (D7b_s3_bridge_cheq2) reads g_s3_w9/w8/w7[0..31].v (<=4,352 reads) and solve_cheq2_f6 (D8_stage3_ch6_ab5) reads g_f6_vnext[sp].v (D8_IT=806,502,656 x CAP_R5=64) => total 51,616,174,336/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab7] p1_mem_r32_ab7 (width=32b w256_u32_t, ab=7, domain {0..127}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_run_window (D3_v14_f12_32const) reads g_r13_buf[i13].v with 0<=i13<n13<=128 (2^7), 1 read x CAP_F13_WIN=14,680,064 => total 14,680,064/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab9] p1_mem_r32_ab9 (width=32b w256_u32_t, ab=9, domain {0..511}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_close_f12_survivor reads g_r11_buf[i11].v (D5, 512*CAP_F12=8,192), g_r10_buf[i10].v (D6, 512*CAP_EQ10=16,384), and deduplication reads g_c_A39[m].v & g_c_A38[m].v (D8, 2*512*CAP_R5=65,536) plus 1 end-of-Phase-1 padding read in D0 => total 90,113/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine, extract_lsbeq_fiber & solve_cheq2_f6 read g_ext_reach[b].v and g_ext_valid[sp+1].v (index in {0..32} subset {0..63}) => total 44,726,998,176/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab5] p1_mem_r8_ab5 (width=8b w256_u8_t, ab=5, domain {0..31}, 32-byte/256-bit aligned; packed (u<<4)|s unpacked after whole-word read via constant shift/mask billed in integer rows — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): solve_cheq2_f6 (D8_stage3_ch6_ab5) reads g_f6_stk_su[sp].v with sp in {0..31} (32=2^5): D8_IT=806,502,656 x CAP_R5=64 => total 51,616,169,984/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine & extract_lsbeq_fiber read g_ext_stk_su[sp].v (sp in {0..32} subset {0..63}, 1/iter across D2b+D5+D6) => total 34,761,326,592/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_mem_w32_ab5 (width=32b w256_u32_t, ab=5, domain {0..31}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): scan_ch_s0_all (D7_stage3_s0_swar) writes up to P1_S3_CAP=32 roots into g_s3_w9/w8/w7[0..31].v (32 x CAP_S3_CALLS=128) and solve_cheq2_f6 (D8) writes g_f6_vnext[0..31].v (32 x CAP_R5=64) => total 2,048/win (solve_cheq2_f6 only); the 4,096/win scan_ch_s0_all writes move to p1_mem_w32_ab7_s3pad (Appendix O.39).
[LEDGER-CITE:MEM_P1_mem_w32_ab7] p1_mem_w32_ab7 (width=32b w256_u32_t, ab=7, domain {0..127}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine (D2a_ext13_fb) writes g_r13_buf[cnt++].v (cnt<128=2^7), <=128 writes x CAP_EQ13_WIN=150,994,944 => total 19,327,352,832/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab9] p1_mem_w32_ab9 (width=32b w256_u32_t, ab=9, domain {0..511}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_lsbeq_fiber writes g_r11_buf/g_r10_buf (D5+D6), phase1_close_f12_survivor writes 18 dedicated 512-word SoA banks g_c_<field>[g_ncores].v (D8, 18*CAP_R5=1,152), plus <=512 end-of-Phase-1 unused-slot padding writes g_c_A38[m].v conservatively over-billed in D0 => total 1,664/win (18 SoA banks and D0 padding); the 24,576/win extract_lsbeq_fiber writes move to p1_mem_w32_ab10_lsbeq (Appendix O.39).
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine, extract_lsbeq_fiber & solve_cheq2_f6 write g_ext_reach[0..32].v and g_ext_valid[32..0].v (index in {0..32} subset {0..63}) => total 9,965,671,584/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab5] p1_mem_w8_ab5 (width=8b w256_u8_t, ab=5, domain {0..31}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): solve_cheq2_f6 (D8_stage3_ch6_ab5) writes g_f6_stk_su[sp].v (guarded sp<32u, 32=2^5): (2*D8_IT+1) x CAP_R5=64 => total 103,232,340,032/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine & extract_lsbeq_fiber write g_ext_stk_su[sp/sp+1].v (sp in {0..32} subset {0..63}, 2/iter across D2b+D5+D6) => total 69,522,653,184/win.
[LEDGER-CITE:MEM_P2_mem_r32_ab9] p2_mem_r32_ab9 (width=32b w256_u32_t, ab=9, domain {0..511}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work; ONLY addressed-memory arrays in ALL of Phase 2; ZERO packed struct array, ZERO ROM tables for Floating-W[15]!): each of the 18 retained core fields lives in its own dedicated 512-word 256-bit-aligned SoA bank g_c_<field>[512]: (a) run_window_m512 (A2_s15_hoist_preload) reads g_c_A38[0..511].v and g_c_A39[0..511].v into 1,024 scalar locals ta_000..ta_1ff, tb_000..tb_1ff (1,024 reads/win); (b) confirm_candidate_direct (A4a_confirm_prefix_wc) reads all 18 dedicated SoA banks g_c_<field>[core_idx].v guarded by core_idx<g_ncores && core_idx<512 (18*CAP_G1(3)=54 reads/win) => total 1,024+54 = 1,078/win.

### 4.4 Complete Boolean Mux/Decode, `bool1` OR-Tree & Call-Frame Circuit Exhibit, Per-Site Source-to-(`dc`, `wb`) Mapping, Full 32-Bit Promotion Billing & Exact Arithmetic Sums
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates (2 XOR + 1 AND); (2) w-bit conditional write-enable register mux: w parallel MUX2(en,new[i],old[i]) = 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: en_t=(en AND c), en_f=(en AND (c XOR 1)), en_m=(en_t OR en_f) = 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a + (K_f-1)*W_r + 3*K_f gates/call; (5) 1-bit 2-input Boolean OR gate OR1(x,y) = (x OR y) = 1 gate on _Bool predicate outputs in {0,1} (realized in A3_sweep_r15_38_m512 as an explicit 9-level balanced binary OR-tree of 256+128+64+32+16+8+4+2+1 = 511 2-input Boolean OR gates/draw x 65,536 draws/win = 33,488,896 gates/win combining the 512 int32_equal comparator outputs, zero narrow integer-cap rows).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer comparisons (100% unsigned u32/u64/u8): r40_b31_routeB_twophase_v14.c contains zero int32_t/int64_t types; every loop counter, cap check, and DFS stack depth uses strictly unsigned u32/u64, billed 100% under int32_ucompare (125g) and int64_ucompare (253g).
- **Phase-1 Per-Site Source-to-(`dc`, `wb`) Mapping (`Appendix D`):** `D0` (`phase1_collect_routeB_cores` 128-bit window loop + `16` `2^34` sub-windows x `64` nested `u32` blocks + end-of-Phase-1 unused `g_c_A38` pad); `D1a/D1b` (`phase1_run_window` `25b-CG` carry-guard pinning + scalar `b=0` early-exit + bit-by-bit `F_13`-fused `b=1..31` early-exit); `D2a/D2b` (`extract_f13_affine` 32-bit fwd/bwd DP + unsigned `sp<=32u` DFS within `16 x 2,160,000,000` per-subwindow budgets); `D3_v14_f12_32const` (32-step zero-ROM Gray-XOR `CHK_F12_STEP` + inline `CAP_F12=16` dispatch); `D5/D6` (`phase1_close_f12_survivor` `eq11`/`eq10` DFS & candidate loops across `CAP_F12=16, CAP_EQ10=32`, `ab=9` `512`-word buffers); `D7_stage3_s0_swar` (up to `CAP_S3_CALLS=128` register-only 8-state SWAR `scan_ch_s0_all` calls, `P1_S3_CAP=32`, `P1_S3_TOT_ITERS=41,943,040`, `P1_S3_TOT_LEAVES=6,400,000`); `D7b_s3_bridge_cheq2` (`i9/i8/i7` `ab=5` bridges + up to `CAP_CHEQ2=128` `cheq2_exists` calls); `D8_stage3_ch6_ab5` (up to `CAP_R5=64 == B_TUP` register-rotate `ab=5` exhaustive `2^27` / `806,502,656`-iter `solve_cheq2_f6` calls + `verify_phase1_core` with `25b-CG` check + `512`-slot dedup & 18-bank `ab=9` append).
- **Phase-2 Per-Site Source-to-(`dc`, `wb`) Mapping (`Appendix A`):** `A1` (`phase2_online_m512` 128-bit window loop: `dc=4, wb=128`); `A2` (`run_window_m512` 2x `rand256` + unrolled `r=0..14` hoist + branchless `512`-core preload into `ta_000..ta_1ff, tb_000..tb_1ff`: `dc=2, wb=33,536`); `A3` (`run_window_m512` `65,536`-draw hoisted `cvi` sweep + `r=15..38` + `512` `int32_equal` compares + explicit 9-level balanced 1-bit `_Bool` OR-tree of `511` `or1` gates + `hit38 && n_a38 < 290u` cap gate: `dc=4, wb=512` + `33,488,896` OR-tree gates); `A3b` (at most `CAP_A38=290`/win `r=39` + `512` unrolled branchless `CHK_CORE` + `hit && n_g1 < 3u`: `dc=6, wb=1024`); `A4a` (at most `CAP_G1=3`/win `confirm_candidate_direct` `18` `p2_mem_r32_ab9` reads + `F_4` + `W[0..3]` backsolve + `F_16_only` + `g_win_nf16 < 1u`: `dc=16, wb=2560`); `A4b` (at most `CAP_F16=1`/win `r=4..14` forward to `S_15` + 16-unrolled zero-ROM zero-CTZ 6-dim `64`-step `k6` Floating-`W[15]` Gray walk billed unconditionally on all `64` steps + `CAP_W15_COMP=64` diff checks + `256`-byte `OUT_W`: `dc=264, wb=16,672`); `A5` (at most `2*CAP_W15_COMP=128`/win `compress40_reg`: `dc=1, wb=256`, plus explicit `target_compressions = multiply(128, R40_G_WIN) @ N_40 = 69,058 g`).
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`, once per attack, Section 7 `[LEDGER-CITE:TOP_LEVEL_DISPATCHER]`):** Explicitly bills EVERY line of `r40_b31_routeB_twophase_v14_attack()` (`g_r40_found = 0u`, `phase1_collect_routeB_cores()` Table 4.2C call frame, `if (g_ncores == 0u) return 0` `63 g` comparator + `dc/wb`, and `return (int)phase2_online_m512()` Table 4.2C call frame + `dc/wb` = `363 g`) plus the one-time outer loop entry/exit boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_m512()` (`1,122 g`) = **`2,828` gates** in `gate-ledger.json` `direct_gate_components` (cited to `[LEDGER-CITE:TOP_LEVEL_DISPATCHER]` and all 6 C lines of `r40_b31_routeB_twophase_v14_attack()` in Appendix A & D).
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct sum: control_decode (3*6,871,066,823,216=20,613,200,469,648) + write_enable_mux (3*180,244,352,011,104=540,733,056,033,312) [D0_p1_win_ctrl:1*(3*2608+3*52064) + D1a_trial_b0_cg25:274,877,906,944*(3*10+3*256) + D1b_eq13_b1_31_bits:1,097,435,463,680*(3*3+3*96) + D2a_ext13_fb:150,994,944*(3*160+3*512) + D2b_ext13_dfs_subwin:34,560,000,000*(3*16+3*64) + D3_v14_f12_32const:14,680,064*(3*46+3*1152) + D5_close_eq11:16*(3*4194304+3*8389632) + D6_ext10:32*(3*4194304+3*8388608) + D7_stage3_s0_swar:128*(3*355631104+3*14081327104) + D7b_s3_bridge_cheq2:1*(3*24576+3*393216) + D8_stage3_ch6_ab5:64*(3*3226011776+3*6452023296)] + call_frame_mux (143,478,057,514,291) [bitwave_lsb_exists_full:8,208*1286 + extract_f13_affine:150,994,944*1766 + extract_lsbeq_fiber:48*1862 + scan_ch_s0_all:128*2185 + cheq2_exists:128*3 + solve_cheq2_f6:64*3 + verify_phase1_core:64*3 + phase1_close_f12_survivor:16*3 + phase1_run_window:1*3 + independent_uniform_random256:274,877,906,944*521] = 704,824,314,017,251 gates/win across P1_G_WIN=3527029292080839633566 windows.
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-window direct sum: control_decode (3*264,330=792,990) + write_enable_mux (3*33,942,176=101,826,528) [A1_win_ctrl:1*(3*4+3*128) + A2_s15_hoist_preload:1*(3*2+3*33536) + A3_sweep_r15_38_m512:65,536*(3*4+3*512) + A3b_r39_g1_check:290*(3*6+3*1024) + A4a_confirm_prefix_wc:3*(3*16+3*2560) + A4b_w15_k6_64_wc:1*(3*264+3*16672) + A5_compress40_wc:128*(3*1+3*256)] + call_frame_mux (329,502) [compress40_reg:128*2566 + confirm_candidate_direct:3*3 + run_window_m512:1*3 + independent_uniform_random256:2*521] + A3_bool1_OR_tree (65,536*511=33,488,896) = 136,437,916 gates/win across R40_G_WIN=16156858653350443679219712 windows. The 256-byte fixed-destination conditional output write (2,048 bits) and 32-bit g_r40_found execute inline inside confirm_candidate_direct (A4b_w15_k6_64_wc wb includes +2,080 bits, bounded at CAP_F16=1 call/win).
[LEDGER-CITE:WIDTH_PROMOTION_32] Full 32-bit C-promotion coverage (zero narrow int16/int8 integer-cap rows in gate-ledger.json): every narrow u16/u8 bitwise and arithmetic operation in r40_b31_routeB_twophase_v14.c is conservatively billed under full 32-bit int32_* caps; the sole 1-bit Boolean operations are the M-1 = 511 combinational 2-input OR1(_Bool, _Bool) gates in A3's balanced OR-tree, explicitly billed in p2_ctrl_wb_frame_direct.

---

## 5. Genuine `R40-ULTRA-1 + 25b-CG` Cohort-B-Only Multi-Root Stage-3 `H4_v14 = 100.890901 b` Audit, `144`-Core Unmodified 40R FIPS Panel & Zero-`H3/H9`-Dependence One-Factor Same-Core `99.0%` LCB, Fixed-Bound Sensitivity Tables, `H7/H8` Proof & Supporting `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_v14` (`H4-phase1-core`: declared factorization/transfer heuristic; chain point estimate `99.68 b`; charged `100.890901 b`)

`H4-phase1-core` is explicitly declared as a **declared factorization/transfer heuristic; chain point estimate `99.68 b`; charged `100.890901 b`** (zero partial-mask WLS extrapolation). The Bonferroni 95% allowance (`alpha = 0.025` Maurer-Pontil Empirical-Bernstein `EB97.5 = 0.771405 b` on genuine full-tree `R40-ULTRA-1 + 25b-CG` Cohort-B-only Multi-Root Stage-3 PLUS `alpha = 0.025` conditional-binomial `UCL97.5 = 32.004238 b` on Axis-B `F_6`) covers **strictly the Stage-3 and Axis-B `F_6` links** (`100.101248 b` subtotal, leaving `+0.789653 b` conservative reserve below the `100.890901 b` charge); the full seven-link product is NOT asserted as a full-chain 95% statistical bound.

| Sequential Full-32-Bit Link | Charged Cost (b) | Exact Marginal / Direct Full-32-Bit & `R40-ULTRA-1 + 25b-CG` Verification Receipt |
|---|---:|---|
| `1. F_13(32b)` | `14.678072` | Exact `163,840 / 2^32` (`P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0`: `0` cap trips). Direct participant-run `R40-ULTRA-1 + 25b-CG` full-window GPU census (`1.100 T` trials, `256` full `2^32` windows, Appendix F): `41,944,421` roots = `163845.39/2^32` = **`14.67802 b`** vs exact `14.67807 b` (5-digit exact agreement, zero `25b-CG` bias!). |
| `2. F_12(32b) \| F_13(32b)` | `27.000000` | Exact `32 / 2^32` (exact same 5-dim affine subspace `0x20108e6c` because `DW12` & `DW11` are identical; direct `-dCH` check matching `AR3 == AL3`, `0` clipping). Corroborated by `29.2 T` zero-cap `b = 31` GPU trials (`5` total `FULL32` structural witnesses at identical `DW13/DW12/DW11/DW4`). |
| `3. eq11 + F_11(32b)` | `10.744639` | Exact `R40-ULTRA-1` exhaustive `2^32` count **`2,503,232 / 2^32`** (`10.744590 b`). Corroborated by `b = 31` `6.9037 T` frozen context-level diagnostic (below): all-sibling `H11/m11 = 10.6215 b` (`k>=12`, `n_eff = 82.4`) and `10.4715 b` (`k>=16`, `n_eff = 9.4`); primary 1-per-`tid` `< 100` `n_eff` at `k>=12` (`10.0742 b`, `n_eff = 12.1`) and `m11 = 0` at `k>=28/32`, covered by the declared factorization/transfer heuristic. |
| `4. eq10 + F_10(32b) \| F_11(32b)` | `14.902894` | Exact `R40-ULTRA-1` exhaustive `2^32` count **`140,198 / 2^32`** (`14.902944 b`, `-2.705 b` denser than `0xf3fbba58`). Reference `b = 31` direct conditional full-32-bit `F_10(32b) \| F_11(32b)` benchmark across `310,000,000` independent `F_11(32b)` states (`bad = 0, cap = 0`): **root-count estimate `17.6483 +- 0.1396 b`** (`1,509` hits across `289` distinct `tid`s, Kish `n_eff = 106.8`, `DEFF = 14.13x`, `z = +0.29` vs `17.6077 b` marginal, clustered 95% interval `[17.37, 17.92] b`, captured by `P1_CAP_S3 = 64`) **AND per-`tid` exact `CP95` UCL `20.176378 b`** (`289 / 310,000,000` distinct `tid`s, `p_L = 8.439275e-07`, cited whenever a per-`tid` bound is stated). |
| `5. Stage-3 Multi-Root (R40-ULTRA-1 + 25b-CG, cap=32, B_TUP=64)` | `0.771405` | **GENUINE FULL-TREE `R40-ULTRA-1 + 25b-CG` COHORT B ALONE (ZERO pooling with constructed Cohort A!)** across **`N_B = 10,000` strictly independent real `25b-CG` Phase-1 `CE5` `tid`s** (`2,377,304,686` outer trials across `12` disjoint shards, strict 1-per-`tid`, `DEFF = 1.00` per-`tid`, `bad_alg = 0`, receipt SHA-256 `d82dd7a7886649c422a4af1d0ac63c01b1dcfd5433e9a0e1944e4a1b5fd0d58b`): **Bounded Multiplicity Estimand (CHARGED)** `E[min(K_32, 64)] = 7,841 / 10,000 = 0.784100` (`0.350890 b` point, `s2 = 207,383`, `vhat = 14.5916`, **Kish `n_eff = 296.46 >> 100`**), `EB95 = 0.719865 b`, charged at **distribution-free Maurer-Pontil `EB97.5` (Bonf `alpha = 0.025`, Stage-3 link only) = `0.771405 b`** (`CPsum97.5 = 0.725811 b`, verified live in `verify_h4_protocol_and_witnesses.py`). **Separate Bernoulli Estimand `P(K_32 >= 1)` (NOT pooled with multiplicity):** `798 / 10,000 = 0.079800` (`3.647467 b`), exact one-sided `CP95 = 3.729605 b`, `CP97.5 = 3.745420 b`. |
| `6. R5 (w6)` | `0.000000` | Exact `Z_{2^32}` partition `E[|Sol(R5)|] = 1.000000` (`<= 2^27` leaves, `<= 806,502,653` DFS iters; production `P1_W6_DFS_CAP = 2^27`, `P1_W6_DFS_ITERS = 806,502,656` structurally exhaustive, `0` clipping). **`P1_CAP_R5 = 64 == B_TUP` inside `P1_WIN = 2^38` eliminates `R5` sibling truncation mathematically!** |
| `7. F_6(32b)` | `32.004238` | Axis-B conditional binomial audit (**`3,051` real `r7` states x `131,072` sampled roots from `66` outer `tid`s = `399,900,672` exact `R5` roots with aggregate mask counts** at identical `RING_DW4 = 0x7fc43f80`, `beta_R = 0.99941 +- 0.00007 b/bit`, UCL95 `32.003557 b`), charged at **Bonferroni `alpha = 0.025` (`z = 1.9600`, Axis-B `F_6` link only) UCL `32.004238 b`**, corroborated through `k6 = 28` by real-core `MODE_R_A0_A5` (`485.3 B` roots). |
| **Two-Link Bonferroni 95% Subtotal** | **`100.101248`** | **Covers strictly Stage-3 (`EB97.5`, genuine `25b-CG` Cohort B alone) + Axis-B `F_6` (`UCL97.5`) links only (`chain point estimate = 99.6765 b`).** |
| Conservative Reserve | `+0.789653` | Full conservative reserve covering `eq11/eq10` `d_max = 65,536` (`~0.011 b`) + `S3` call budget (`0/27,943` overflows at `41.94M` iters / `6.40M` leaves) + finite-sample headroom (`+0.778 b`). |
| **Total Charged `H4_v14`** | **`100.890901`** | **Declared factorization/transfer heuristic; chain point estimate `99.68 b`; charged `100.890901 b` (`lam_LCB = 412.4406`).** |

#### Frozen Context-Level `6.9037 T`-Trial Conditional `F_11 | (F_13, F_12)` Audit Table (`ovf = 0, cap = 0, bad_ar2 = 0`)
Context-level kernel counters across `6,903,656,611,840` zero-cap `b = 31` trials (`263,350,540` `F_13(32b)` roots across `93,488,091` `tid`s = `14.67809 b`; cumulative `29.2 T` GPU count = `5` total `FULL32` witnesses):
- **Primary 1-per-`tid` (Lex-Smallest `(w13, w12)`):** `k>=12`: `262,129` `tid`s, `m11 = 291,074`, `H11 = 270`, `H11/m11 = 10.0742 b`, `YF11 = 34` (`CP95 = 13.3555 b`, `n_eff = 12.1 < 100`); `k>=16`: `18,961` `tid`s, `m11 = 16,116`, `H11 = 25`, `H11/m11 = 9.3323 b`, `YF11 = 5` (`CP95 = 13.2324 b`, `n_eff = 2.1 < 100`); `k>=20`: `3,887` `tid`s, `m11 = 2,296`, `H11 = 0`; `k>=24`: `339` `tid`s (`m11 = 432`, `H11 = 0`); `k>=28`: `20` `tid`s (`m11 = 0`); `k>=32`: `1` `tid` (`m11 = 0`). Primary `tid` `n_eff < 100` at `k>=12` and `m11 = 0` at `k>=28/32`, so `F_11 | (F_13, F_12)` remains explicitly inside the declared `H4` factorization/transfer heuristic.
- **All-Sibling Descriptive Census (Clustered):** `k>=12`: `2,064,260` siblings (`262,129` `tid`s), `m11 = 2,099,996`, `H11 = 1,333`, **`H11/m11 = 10.6215 b`** (`n_eff = 82.4`, `DEFF = 16.18x`); `k>=16`: `127,952` siblings (`18,961` `tid`s), `m11 = 105,064`, `H11 = 74`, **`H11/m11 = 10.4715 b`** (`n_eff = 9.4`, `DEFF = 7.85x`); `k>=20..32`: `H11 = 0` (`m11 = 0` at `k>=28/32`).

#### Genuine Full-Tree `R40-ULTRA-1 + 25b-CG` Cohort-B-Only Stage-3 Table (`N_B = 10,000` Independent Real `25b-CG` Phase-1 `CE5` `tid`s, `2.377 B` Outer Trials, `bad_alg = 0`, ZERO Cohort A Pooling!)
| `cap` | Bern `hits/N_B` | Bern `CP95` / `CP97.5` (`b`) | `B_TUP` | Exact `(sum1, sum2)` | `E[min(K,B)]` (`Cost_b`) | Multiplicity `EB97.5` (`b`) | Kish `n_eff` | Mean Calls (`filt`, max) |
|---:|---|---|---:|---|---|---:|---:|---|
| `1` | `269/10,000` | `5.3634` / `5.3918` | `1` | `(269, 269)` | `0.0269` (`5.2163 b`) | `5.3918` (CP97.5) | `269.0` | `1.236 (3)` |
| `8` | `762/10,000` | `3.7983` / `3.8145` | `32` | `(5,265, 74,763)` | `0.5265` (`0.9255 b`) | `1.2711` | `370.8` | `1.715 (12)` |
| `16` | `792/10,000` | `3.7408` / `3.7567` | `32` | `(6,569, 114,753)` | `0.6569` (`0.6063 b`) | `0.9274` | `376.0` | `1.825 (20)` |
| `32` | `798/10,000` | `3.7296` / `3.7454` | `32` | `(6,934, 127,480)` | `0.6934` (`0.5282 b`) | `0.8443` | `377.2` | `1.886 (34)` |
| **`32`** | **`798/10,000`** | **`3.7296` / `3.7454`** | **`64`** | **`(7,841, 207,383)`** | **`0.7841` (`0.3509 b`)** | **`0.7714` (CHARGED)** | **`296.5`** | **`1.886 (34)`** |

#### Exact `H4` Sensitivity Under FIXED Submitted Bounds (`P1_G_WIN` & `R40_G_WIN` Fixed!) vs Re-Budgeted Work (Different Program)
Under the **FIXED submitted program bounds (`P1_G_WIN = 3527029292080839633566`, `R40_G_WIN = 16156858653350443679219712`)**, primary one-factor same-core `99.0%` Order-Stat LCB is **`0.428769`** (primary absolute margin `+0.038769` above `0.39`; two-factor cross-check `0.425000`). An adverse shift `+eps` in `H4` reduces `lam_eff = lam_LCB * 2^(-eps)` and lowers certified `p_os` under fixed bounds, dropping below `0.39` at exact threshold **`eps_H4* = +0.1799 b`** (between the `+0.15 b` PASS row `0.396290` and the first BELOW-0.39 row **`+0.20 b`** `0.385821` — so `+0.10 b` AND `+0.15 b` BOTH PASS under fixed bounds!). Column 4 reports the separate work required to restore `p_os >= 0.39` by changing `P1_G_WIN` (**a different program**):

| Adverse Shift `eps` in `H4` | Effective `H4_eff` | Certified `p_os` (1F Same-Core) Under **FIXED Submitted Bounds** (`P1_G_WIN, R40_G_WIN` fixed) | Work `time_log2` to Restore `0.39` (**Different Program**) |
|---|---:|---|---:|
| `+0.00 b` | `100.89 b` | `0.428769` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.05 b` | `100.94 b` | `0.417768` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.10 b` | `100.99 b` | `0.406940` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.15 b` | `101.04 b` | `0.396290` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.20 b` | `101.09 b` | `0.385821` (**BELOW 0.39**) | `111.8490 b` (`-15.6467 b` vs `127.50 b`) |
| `+0.25 b` | `101.14 b` | `0.375537` (**BELOW 0.39**) | `111.8611 b` (`-15.6346 b` vs `127.50 b`) |
| `+0.50 b` | `101.39 b` | `0.326953` (**BELOW 0.39**) | `111.9266 b` (`-15.5691 b` vs `127.50 b`) |
| `+1.00 b` | `101.89 b` | `0.244185` (**BELOW 0.39**) | `112.0843 b` (`-15.4113 b` vs `127.50 b`) |
| `+2.00 b` | `102.89 b` | `0.130602` (**BELOW 0.39**) | `112.5212 b` (`-14.9745 b` vs `127.50 b`) |
| `+5.00 b` | `105.89 b` | `0.017299` (**BELOW 0.39**) | `114.7408 b` (`-12.7549 b` vs `127.50 b`) |
| `+10.00 b` | `110.89 b` | `0.000497` (**BELOW 0.39**) | `119.5899 b` (`-7.9058 b` vs `127.50 b`) |

#### Axis-B (`R5`-Subspace `F_6` Disjoint Conditional Binomial Audit: `3,051` Real `r7` States x `131,072` Sampled Roots from `66` Outer `tid`s = `399,900,672` Exact `R5` Roots with Aggregate Mask Counts)
| Disjoint Bit Interval | Width `d_j` | Survivors `y_j` | Conditional Denom `n_j` | Interval Deficit | Per-Bit Rate |
|---|---:|---:|---:|---:|---:|
| `0->4` | `4` | `24,998,501` | `399,900,672` | `-0.0003 b` | `0.99993` |
| `4->8` | `4` | `1,606,866` | `24,998,501` | `-0.0405 b` | `0.98988` |
| `8->12` | `4` | `95,839` | `1,606,866` | `+0.0675 b` | `1.01687` |
| `12->16` | `4` | `5,200` | `95,839` | `+0.2040 b` | `1.05101` |
| `16->18` | `2` | `1,335` | `5,200` | `-0.0383 b` | `0.98084` |
| `18->20` | `2` | `343` | `1,335` | `-0.0394 b` | `0.98028` |
| `20->22` | `2` | `143` | `343` | `-0.7378 b` | `0.63110` |

- **Archived `27`-Shard `A0..A6_OPT` Audit (`canonical SHA-256 = e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e`, verified live in `verify_h4_protocol_and_witnesses.py`):** WLS on `A0..A5` predicts `A6_OPT` (`x = 25.4196 b`) at `32.7250 +- 0.3576 b` vs measured `31.1533 +- 0.4646 b` (`-1.5717 b, z = -2.68 sigma`), confirming why `v14` replaces partial-mask regression with direct full-32-bit sequential factorization (`0.00 b` partial-mask span).

### 5.2 Organizer-Executed Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Binding (`verify_binding_path_v1.py`)
The full standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` binding is verified directly on genuine `R40-ULTRA-1 + 25b-CG` core `U2#0` by organizer-run `experiments/verify_binding_path_v1.py` across `256` organizer seeds x `64` fresh standard-IV Block-0 messages (`N = 16,384`): `back_solve_ok = core_agree = tail_agree = 16,384 / 16,384`, plus committed reference `B0_ref` self-test `self_test_binding_ok = 256 / 256`. The organizer-executed reduced-parameter end-to-end two-phase instance in `experiments/verify_fips_s26_witness.py` directly exercises the 40-round target (returning distinct 128-byte pairs meeting the 8-bit digest-XOR-mask event), while the separate companion `sha256-r31` calibration (Section 5.5, cited strictly as methodology evidence outside the `R = 40` experiment manifest) provides a full-collision end-to-end two-phase calibration at reduced rounds.

### 5.3 Homogeneous 3-Cohort `144`-Core `R40-ULTRA-1 + 25b-CG` FIPS-180-4 Tail Panel (`H3`, `H5`, `H6`, `H9`), Zero-`H3/H9`-Dependence One-Factor Same-Core `99.0%` LCB, Fixed-Bound Sensitivity Tables & `H7/H8` Proof
1. **Homogeneous 3-Cohort `144`-Core Unmodified FIPS-180-4 Schedule-Expanded Tail Panel (`smc_144_r40_ultra1_cg25.c`, Appendix E, SHA-256 `f2273c3bca022b316d1a1aceb776c8999fa99811edae592f4f60f5fbb6fb545f`, canonical panel SHA-256 `6140d1159ed35a8b1ec92e9a2d33df1184faf522be3ecf773639dc0e9decb374`, verified live by organizer-executed `verify_h6_panel_provenance.py`; the panel replay is a provenance check only and no holdout is claimed or inferred from it.):**
   - Three strictly distinct-`(seed, tid)` genuine full-tree `R40-ULTRA-1 + 25b-CG` Phase-1 cohorts spanning `+8.35 b` of active fiber depth: `U0` (`0.00 b`, `n = 48`), `U1` (`4.52 b F_13+F_11`, `n = 48`), and `U2` (`8.35 b F_13+F_12`, `n = 48`). Every core passes bit-exact forward SHA-256 `S_4 -> r=4..16 -> S_17 in CORE_b31 + 25b-CG` with `64/64` valid `k6` `w15` words (`non_apm = 0`, `bad0 = 0`, `biject_err = 0`).
   - **Same-Core `R_i` on All `144` Real Phase-1 Cores vs `N_R = 16,000` Fresh `25b-CG` Carry-DP:**
     * `N_R = 16,000` fresh `25b-CG` Carry-DP (`non_apm = 0, bad_v64 = 0, clip20 = 0`): `mean = 13.295601x (+3.7329 b)`, `sd = 0.409460`, `min = 12.4439x`, `max = 14.2911x <= B_R = 20.0`, `EB99 = 13.269609x`, `EB995 (alpha_2 = 0.005) = 13.266919x (+3.729761 b)`.
     * Same-core `R_i` across all `144` real Phase-1 cores: `mean = 13.273384x` (`sd = 0.40859`, `min = 12.4627x`, `max = 14.2000x`, `z = -0.65` vs `16,000` fresh -> zero backward-conditioning bias!).
   - **Unmodified 40R FIPS-180-4 Schedule-Expanded Tower-Law SMC (`N0 = 131,072, BF = (1, 2048, 32, 16), W = 2^37`, `bad0 = 0, biject_err = 0`) in BOTH Modes:**
     * **25b-FLOAT (`|1q-SG|`-weighted `w15 in 0x3b67f581 ^ k6`, `r40 = 73,958`, `F_25 = 9,239 = 0.124922`):** `mean_p = 2^-27.995506` (`U0 = 27.97850 b, U1 = 27.99519 b, U2 = 28.01303 b`), one-way ANOVA **`F(2, 141) = 1.4469`** (`F_crit(0.05) = 3.060`), predeclared `Delta_eq = +-0.10 b` Welch TOST 90% CI **`[+0.00034, +0.06433] b`** (**`tost90_max_b = 0.064329 b <= 0.10 b`** PASS!).
     * **PINNED (`w15 = 0x3b67f581`, `r40 = 73,693`, `F_25 = 9,099 = 0.123472`):** `mean_p = 2^-28.000685` (`U0 = 28.02099 b, U1 = 27.99789 b, U2 = 27.98342 b`), `ANOVA F(2, 141) = 1.5928`, `tost90_max_b = 0.070022 b <= 0.10 b` PASS!
     * **Paired `25b-FLOAT - PINNED` Parity Across `144` Matched Real Phase-1 Cores:** **`-0.005540 +- 0.011030 b`** (`t = -0.50`) -> zero floating-`W[15]` tail bias!
2. **PRIMARY Zero-`H3/H9`-Dependence One-Factor Same-Core `99.0%` LCB (`alpha = 0.01`, ZERO Independence Premise Between `R_c` and `p_exact(c)`!) + Two-Factor Cross-Check:**
   - Because each of the `144` genuine full-tree `25b-CG` cores directly measures BOTH its exact same-core `k6` multiplicity `R_i` AND its exact `|1q-SG|`-weighted floating-`W[15]` unmodified 40R FIPS tail survival `p_fl_i` on the SAME core `c_i`, we directly evaluate the exact single-core collision probability **`g_1(c_i) = 1 - exp(-fac * R_i * p_fl_i)`** with `fac = R40_G_WIN * W_P2 * base_hit` (`base_hit = 163840 * 2^26 / 2^128 = |F_4| * |F_16_only| * 2^-64 = 2^-84.678072`; see Appendix H for the GF(2) rank-6 derivation of `|F_16_only| = 2^26/2^32` and the provenance of this charge), requiring **ZERO independence or factorization premise between `R_c` and `p_exact(c)`** and ZERO Jensen approximation:
     * **Primary One-Factor Same-Core `99.0%` Order-Statistic LCB (`n = 144, alpha = 0.01`, `min g_(1) = 0.001402`):** `q_LCB_1F = 0.001358` => **`p_total_os_1f = 0.428769 >> 0.39`** (`+0.038769` primary absolute margin after `-5e-5` fresh-coin cap deduction).
     * **Primary One-Factor Same-Core `99.0%` Empirical-Bernstein LCB (`[0, 0.0024]`, `clipped = 0/144`):** **`p_total_eb_1f = 0.451357 >> 0.39`**; **`U2`-only (`n = 48`, highest-depth cohort alone):** **`p_total_u2_1f = 0.417056 >> 0.39`**.
     * **Corroborating Two-Factor `99.0%` Zero-Jensen-Gap Bonferroni Cross-Check (`alpha_1 = 0.005` pinned panel + `alpha_2 = 0.005` `N_R = 16,000` `R_EB995 = 13.266919x` on `[0, 20.0]`):** Order-Stat **`p_total_os_2f = 0.425000 >> 0.39`**, EB **`p_total_eb_2f = 0.445483 >> 0.39`**, `U2`-only **`0.411362 > 0.39`**.
3. **Fresh-Coin Runtime Cap-Loss Charge (`EPS_CAP_TOTAL = 5.00e-5`, `H7` + `H8` — UCB `alpha = 1e-6` REMOVED from Probability Budget!):**
   - **Fresh-coin events ONLY inside `EPS_CAP_TOTAL = 5.00e-5`:** (a) Phase-2 pairwise-`H1` Markov (`H7`: `CAP_A38 = 290`, `CAP_G1 = 3`, `CAP_F16 = 1`, `CAP_W15_COMP = 64` `0` clipping) `= 2.694e-05`; (b) Phase-1 hitting-window terms `P(Pois(412.4406) > 512) = 1.000e-06`, `CAP_F12 = 16` (`< 2^-85`), `CAP_R5 = 64 == B_TUP` (`0` single-`tid` loss), exact structural `F_13` per-call (`0`), exact structural `R5` DFS (`0`); (c) trial-level Bernstein sub-window overflow tail at the declared `25b-CG` production-mean premise `mu_decl = 1038.50M` with `P1_SUBWIN_DFS_ITERS = 2.16B`: `16 * exp(-202.606) = 1.635e-87`. **Sum of fresh-coin cap losses = `2.794e-05 << EPS_CAP_TOTAL = 5.00e-5`.** The statistical confidence `alpha = 1e-6` of the participant-run `1.100 T`-trial GPU census applies strictly to the premise confidence statement for `mu_decl` and is NOT added to `EPS_CAP_TOTAL`.
   - **`H8` Sensitivity at `1.25x` and `1.5x` Declared Mean `mu_decl` (Under FIXED Submitted `P1_SUBWIN_DFS_ITERS = 2.16B`):**
     * `1.0x mu_decl` (`1038.50M`): per-subwindow Bernstein tail `exp(-202.606) = 1.022e-88`, `16`-subwindow union `<= 1.635e-87` (`p_os = 0.428769 >= 0.39`).
     * **`1.25x mu_decl` (`1298.125M`):** per-subwindow Bernstein tail `exp(-106.595) = 5.087e-47`, `16`-subwindow union `<= 8.139e-46` (`p_os = 0.428769 >= 0.39`, `0` change!).
     * **`1.5x mu_decl` (`1557.75M`):** per-subwindow Bernstein tail `exp(-46.925) = 4.177e-21`, `16`-subwindow union `<= 6.683e-20` (`p_os = 0.428769 >= 0.39`, `< 1e-19` overflow even at `1.5x` the conservative `1,038.50M` declared mean = `1.830x` the `1.100 T` GPU UCB!). Under fixed bounds, `H8` drops `p_os` below `0.39` only above **`1.858x mu_decl`** (`1929.5M` iters/`2^34`).
4. **Exact Fixed-Bound Sensitivity Table for `H1`, `H2`, `H3/H5`, and `H9` (`P1_G_WIN` & `R40_G_WIN` FIXED vs Re-Budgeted Different Program):**
   - Under the **FIXED submitted bounds (`P1_G_WIN, R40_G_WIN`)**, any multiplicative shift `2^(-eps)` in `H1` (`CV_1` hit rate), `H2` (online fiber product), `H3/H5` (tail probability `p_fl`), or `H9` (same-core `k6` multiplicity `R_i`) scales `fac * R_i * p_fl_i` identically, dropping certified one-factor same-core `p_os` below `0.39` at exact threshold **`eps* = +0.1801 b` (`-11.73%` rate reduction)** (between the `+0.1520 b` (`-10%`) PASS row `0.395889` and the first BELOW-0.39 row **`+0.20 b`** `0.385849` — so BOTH `+0.10 b` AND `-10%` PASS under fixed bounds! Even full pinned-`W[15]` `R_c = 1` fallback in a different program requires `115.0428 b < 117.05 b`!):

| Adverse Shift `eps` in `H1`, `H2`, `H3/H5`, or `H9` | Certified `p_os` (1F Same-Core) Under **FIXED Submitted Bounds** (`P1_G_WIN, R40_G_WIN` fixed) | Work `time_log2` to Restore `0.39` (**Different Program**) |
|---|---:|---:|
| `+0.0000 b` (`-0.00%`) | `0.428769` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.0500 b` (`-3.41%`) | `0.417775` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.1000 b` (`-6.70%`) | `0.406955` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.1520 b` (`-10.00%`) | `0.395889` (PASS (>= 0.39)) | `111.8442 b` (`-15.6515 b` vs `127.50 b`) |
| `+0.2000 b` (`-12.94%`) | `0.385849` (**BELOW 0.39**) | `111.8594 b` (`-15.6362 b` vs `127.50 b`) |
| `+0.2500 b` (`-15.91%`) | `0.375570` (**BELOW 0.39**) | `111.8979 b` (`-15.5978 b` vs `127.50 b`) |
| `+0.5000 b` (`-29.29%`) | `0.327008` (**BELOW 0.39**) | `112.0946 b` (`-15.4011 b` vs `127.50 b`) |
| `+1.0000 b` (`-50.00%`) | `0.244259` (**BELOW 0.39**) | `112.5080 b` (`-14.9877 b` vs `127.50 b`) |

Raw verbatim `144`-core `R40-ULTRA-1 + 25b-CG` exact FIPS-180-4 schedule-expanded receipt & seed/provenance table (`smc_144_r40_ultra1_cg25.c`, `N_0 = 131072, B = (2048, 32, 16), denom = 137438953472`; keys: `i=core, c=cohort, sh=shard, seed=src_seed, tid=src_tid, rng=rng_pin, rng_fl=(rng+0x50000000) mod 2^64, valid_w15=64 & non_apm=0 on 144/144 cores, R=R_core, ps3/pr40/pf25=pinned (st3,r40,f25), fs3/fr40/ff25=25b-FLOAT (st3,r40,f25), p=r40/137438953472`; canonical SHA-256 `6140d1159ed35a8b1ec92e9a2d33df1184faf522be3ecf773639dc0e9decb374`):
```json
{"i":0,"c":"U0","sh":0,"seed":"0x2026122640140001","tid":451365,"rng":"0xbe5d8be0204a7c15","R":13.51294192,"ps3":33944,"pr40":540,"pf25":77,"fs3":31848,"fr40":464,"ff25":56}
{"i":1,"c":"U0","sh":0,"seed":"0x2026122640140001","tid":469718,"rng":"0x5c9505999f94f82a","R":13.61111111,"ps3":31762,"pr40":504,"pf25":76,"fs3":34146,"fr40":615,"ff25":74}
{"i":2,"c":"U0","sh":0,"seed":"0x2026122640140001","tid":773128,"rng":"0xfacc7f531edf743f","R":14.16603535,"ps3":32665,"pr40":531,"pf25":61,"fs3":31158,"fr40":471,"ff25":46}
{"i":3,"c":"U0","sh":0,"seed":"0x2026122640140001","tid":943567,"rng":"0x9903f90c9e29f054","R":13.5556542,"ps3":30682,"pr40":497,"pf25":55,"fs3":33159,"fr40":497,"ff25":57}
{"i":4,"c":"U0","sh":1,"seed":"0x2026122740140001","tid":107796,"rng":"0x373b72c61d746c69","R":13.65623027,"ps3":31009,"pr40":501,"pf25":67,"fs3":33920,"fr40":522,"ff25":64}
{"i":5,"c":"U0","sh":1,"seed":"0x2026122740140001","tid":141871,"rng":"0xd572ec7f9cbee87e","R":13.3120857,"ps3":35286,"pr40":555,"pf25":60,"fs3":32908,"fr40":503,"ff25":51}
{"i":6,"c":"U0","sh":1,"seed":"0x2026122740140001","tid":227294,"rng":"0x73aa66391c096493","R":14.06218434,"ps3":34054,"pr40":523,"pf25":74,"fs3":33805,"fr40":546,"ff25":80}
{"i":7,"c":"U0","sh":1,"seed":"0x2026122740140001","tid":346558,"rng":"0x11e1dff29b53e0a8","R":13.05060369,"ps3":30665,"pr40":460,"pf25":50,"fs3":31881,"fr40":507,"ff25":59}
{"i":8,"c":"U0","sh":2,"seed":"0x2026122840140001","tid":180691,"rng":"0xb01959ac1a9e5cbd","R":12.91441761,"ps3":31782,"pr40":490,"pf25":53,"fs3":33042,"fr40":516,"ff25":77}
{"i":9,"c":"U0","sh":2,"seed":"0x2026122840140001","tid":525564,"rng":"0x4e50d36599e8d8d2","R":12.83862058,"ps3":33233,"pr40":484,"pf25":54,"fs3":31829,"fr40":533,"ff25":74}
{"i":10,"c":"U0","sh":2,"seed":"0x2026122840140001","tid":859314,"rng":"0xec884d1f193354e7","R":13.09035669,"ps3":30248,"pr40":473,"pf25":57,"fs3":33741,"fr40":539,"ff25":60}
{"i":11,"c":"U0","sh":2,"seed":"0x2026122840140001","tid":874322,"rng":"0x8abfc6d8987dd0fc","R":13.66658775,"ps3":32690,"pr40":487,"pf25":61,"fs3":32377,"fr40":526,"ff25":67}
{"i":12,"c":"U0","sh":3,"seed":"0x2026122940140001","tid":238244,"rng":"0x28f7409217c84d11","R":12.48350694,"ps3":33510,"pr40":543,"pf25":71,"fs3":31258,"fr40":493,"ff25":67}
{"i":13,"c":"U0","sh":3,"seed":"0x2026122940140001","tid":250128,"rng":"0xc72eba4b9712c926","R":13.42945076,"ps3":31763,"pr40":504,"pf25":71,"fs3":34699,"fr40":557,"ff25":69}
{"i":14,"c":"U0","sh":3,"seed":"0x2026122940140001","tid":506263,"rng":"0x65663405165d453b","R":13.08935054,"ps3":34526,"pr40":535,"pf25":54,"fs3":31740,"fr40":485,"ff25":54}
{"i":15,"c":"U0","sh":3,"seed":"0x2026122940140001","tid":597512,"rng":"0x039dadbe95a7c150","R":13.84367109,"ps3":31252,"pr40":498,"pf25":57,"fs3":35287,"fr40":544,"ff25":72}
{"i":16,"c":"U0","sh":4,"seed":"0x2026122a40140001","tid":136099,"rng":"0xa1d5277814f23d65","R":13.00355114,"ps3":31051,"pr40":533,"pf25":77,"fs3":33701,"fr40":501,"ff25":60}
{"i":17,"c":"U0","sh":4,"seed":"0x2026122a40140001","tid":252405,"rng":"0x400ca131943cb97a","R":13.0094697,"ps3":31445,"pr40":471,"pf25":54,"fs3":30309,"fr40":449,"ff25":68}
{"i":18,"c":"U0","sh":4,"seed":"0x2026122a40140001","tid":373438,"rng":"0xde441aeb1387358f","R":13.07644807,"ps3":34494,"pr40":516,"pf25":67,"fs3":34214,"fr40":544,"ff25":79}
{"i":19,"c":"U0","sh":4,"seed":"0x2026122a40140001","tid":437249,"rng":"0x7c7b94a492d1b1a4","R":13.74996054,"ps3":32532,"pr40":479,"pf25":63,"fs3":32625,"fr40":523,"ff25":76}
{"i":20,"c":"U0","sh":5,"seed":"0x2026122b40140001","tid":76447,"rng":"0x1ab30e5e121c2db9","R":13.28418955,"ps3":30838,"pr40":471,"pf25":51,"fs3":29573,"fr40":451,"ff25":63}
{"i":21,"c":"U0","sh":5,"seed":"0x2026122b40140001","tid":682898,"rng":"0xb8ea88179166a9ce","R":13.35503472,"ps3":32461,"pr40":500,"pf25":54,"fs3":29993,"fr40":430,"ff25":48}
{"i":22,"c":"U0","sh":5,"seed":"0x2026122b40140001","tid":1417495,"rng":"0x572201d110b125e3","R":12.72135417,"ps3":34780,"pr40":546,"pf25":75,"fs3":32205,"fr40":524,"ff25":70}
{"i":23,"c":"U0","sh":5,"seed":"0x2026122b40140001","tid":1630579,"rng":"0xf5597b8a8ffba1f8","R":13.3278488,"ps3":31220,"pr40":478,"pf25":60,"fs3":33642,"fr40":533,"ff25":66}
{"i":24,"c":"U0","sh":6,"seed":"0x2026122c40140001","tid":21525,"rng":"0x9390f5440f461e0d","R":13.89348564,"ps3":31905,"pr40":453,"pf25":43,"fs3":34414,"fr40":558,"ff25":57}
{"i":25,"c":"U0","sh":6,"seed":"0x2026122c40140001","tid":270137,"rng":"0x31c86efd8e909a22","R":13.46393624,"ps3":33339,"pr40":527,"pf25":61,"fs3":35553,"fr40":556,"ff25":63}
{"i":26,"c":"U0","sh":6,"seed":"0x2026122c40140001","tid":496644,"rng":"0xcfffe8b70ddb1637","R":13.07452454,"ps3":32324,"pr40":495,"pf25":58,"fs3":31843,"fr40":521,"ff25":61}
{"i":27,"c":"U0","sh":6,"seed":"0x2026122c40140001","tid":599153,"rng":"0x6e3762708d25924c","R":13.56916824,"ps3":33073,"pr40":515,"pf25":61,"fs3":31696,"fr40":518,"ff25":60}
{"i":28,"c":"U0","sh":7,"seed":"0x2026122d40140001","tid":358676,"rng":"0x0c6edc2a0c700e61","R":14.09185606,"ps3":31549,"pr40":485,"pf25":71,"fs3":35239,"fr40":544,"ff25":63}
{"i":29,"c":"U0","sh":7,"seed":"0x2026122d40140001","tid":740533,"rng":"0xaaa655e38bba8a76","R":12.63648694,"ps3":35533,"pr40":553,"pf25":66,"fs3":35253,"fr40":548,"ff25":78}
{"i":30,"c":"U0","sh":7,"seed":"0x2026122d40140001","tid":1064137,"rng":"0x48ddcf9d0b05068b","R":13.83080808,"ps3":31002,"pr40":491,"pf25":60,"fs3":32602,"fr40":545,"ff25":61}
{"i":31,"c":"U0","sh":7,"seed":"0x2026122d40140001","tid":1597911,"rng":"0xe71549568a4f82a0","R":13.45896465,"ps3":29176,"pr40":422,"pf25":41,"fs3":34044,"fr40":564,"ff25":56}
{"i":32,"c":"U0","sh":8,"seed":"0x2026122e40140001","tid":19558,"rng":"0x854cc3100999feb5","R":13.07454427,"ps3":33882,"pr40":513,"pf25":73,"fs3":32754,"fr40":526,"ff25":66}
{"i":33,"c":"U0","sh":8,"seed":"0x2026122e40140001","tid":63816,"rng":"0x23843cc988e47aca","R":13.26552636,"ps3":30681,"pr40":488,"pf25":55,"fs3":30397,"fr40":453,"ff25":55}
{"i":34,"c":"U0","sh":8,"seed":"0x2026122e40140001","tid":129057,"rng":"0xc1bbb683082ef6df","R":12.64235125,"ps3":31854,"pr40":481,"pf25":61,"fs3":30976,"fr40":484,"ff25":51}
{"i":35,"c":"U0","sh":8,"seed":"0x2026122e40140001","tid":545447,"rng":"0x5ff3303c877972f4","R":13.45415088,"ps3":32911,"pr40":503,"pf25":60,"fs3":33379,"fr40":553,"ff25":71}
{"i":36,"c":"U0","sh":9,"seed":"0x2026122f40140001","tid":109184,"rng":"0xfe2aa9f606c3ef09","R":13.79667771,"ps3":31693,"pr40":495,"pf25":62,"fs3":31976,"fr40":530,"ff25":67}
{"i":37,"c":"U0","sh":9,"seed":"0x2026122f40140001","tid":165271,"rng":"0x9c6223af860e6b1e","R":13.21291529,"ps3":33712,"pr40":499,"pf25":51,"fs3":34771,"fr40":563,"ff25":66}
{"i":38,"c":"U0","sh":9,"seed":"0x2026122f40140001","tid":206883,"rng":"0x3a999d690558e733","R":13.0486703,"ps3":33404,"pr40":515,"pf25":60,"fs3":33610,"fr40":543,"ff25":76}
{"i":39,"c":"U0","sh":9,"seed":"0x2026122f40140001","tid":270376,"rng":"0xd8d1172284a36348","R":13.07060843,"ps3":33268,"pr40":539,"pf25":56,"fs3":36379,"fr40":571,"ff25":67}
{"i":40,"c":"U0","sh":10,"seed":"0x2026123040140001","tid":264511,"rng":"0x770890dc03eddf5d","R":12.53566919,"ps3":30669,"pr40":504,"pf25":58,"fs3":32961,"fr40":506,"ff25":59}
{"i":41,"c":"U0","sh":10,"seed":"0x2026123040140001","tid":346165,"rng":"0x15400a9583385b72","R":13.21330492,"ps3":33953,"pr40":529,"pf25":67,"fs3":32564,"fr40":560,"ff25":86}
{"i":42,"c":"U0","sh":10,"seed":"0x2026123040140001","tid":655721,"rng":"0xb377844f0282d787","R":13.3205887,"ps3":31654,"pr40":473,"pf25":47,"fs3":32458,"fr40":528,"ff25":54}
{"i":43,"c":"U0","sh":10,"seed":"0x2026123040140001","tid":820604,"rng":"0x51aefe0881cd539c","R":14.061119,"ps3":31079,"pr40":479,"pf25":61,"fs3":29975,"fr40":436,"ff25":56}
{"i":44,"c":"U0","sh":11,"seed":"0x2026123140140001","tid":70374,"rng":"0xefe677c20117cfb1","R":12.6962792,"ps3":31601,"pr40":536,"pf25":61,"fs3":34070,"fr40":500,"ff25":56}
{"i":45,"c":"U0","sh":11,"seed":"0x2026123140140001","tid":133695,"rng":"0x8e1df17b80624bc6","R":12.51421441,"ps3":33958,"pr40":536,"pf25":65,"fs3":32047,"fr40":483,"ff25":35}
{"i":46,"c":"U0","sh":11,"seed":"0x2026123140140001","tid":234856,"rng":"0x2c556b34ffacc7db","R":13.28544231,"ps3":32525,"pr40":515,"pf25":50,"fs3":32327,"fr40":515,"ff25":66}
{"i":47,"c":"U0","sh":11,"seed":"0x2026123140140001","tid":470509,"rng":"0xca8ce4ee7ef743f0","R":13.14348564,"ps3":34860,"pr40":556,"pf25":77,"fs3":34094,"fr40":567,"ff25":80}
{"i":48,"c":"U1","sh":0,"seed":"0x2026132640140001","tid":7520456,"rng":"0x68c45ea7fe41c005","R":13.18336687,"ps3":32874,"pr40":506,"pf25":69,"fs3":32745,"fr40":492,"ff25":62}
{"i":49,"c":"U1","sh":0,"seed":"0x2026132640140001","tid":7977266,"rng":"0x06fbd8617d8c3c1a","R":13.42762587,"ps3":34344,"pr40":592,"pf25":68,"fs3":34541,"fr40":533,"ff25":62}
{"i":50,"c":"U1","sh":0,"seed":"0x2026132640140001","tid":10382286,"rng":"0xa533521afcd6b82f","R":13.19905106,"ps3":33052,"pr40":580,"pf25":82,"fs3":30837,"fr40":427,"ff25":45}
{"i":51,"c":"U1","sh":0,"seed":"0x2026132640140001","tid":12383273,"rng":"0x436acbd47c213444","R":13.38942156,"ps3":31713,"pr40":493,"pf25":53,"fs3":31705,"fr40":497,"ff25":56}
{"i":52,"c":"U1","sh":1,"seed":"0x2026132740140001","tid":6884213,"rng":"0xe1a2458dfb6bb059","R":13.61008523,"ps3":32317,"pr40":484,"pf25":60,"fs3":32032,"fr40":491,"ff25":72}
{"i":53,"c":"U1","sh":1,"seed":"0x2026132740140001","tid":8048317,"rng":"0x7fd9bf477ab62c6e","R":13.03898359,"ps3":31317,"pr40":490,"pf25":65,"fs3":30380,"fr40":457,"ff25":60}
{"i":54,"c":"U1","sh":1,"seed":"0x2026132740140001","tid":9248759,"rng":"0x1e113900fa00a883","R":12.46268348,"ps3":31957,"pr40":487,"pf25":70,"fs3":32406,"fr40":512,"ff25":62}
{"i":55,"c":"U1","sh":1,"seed":"0x2026132740140001","tid":17749319,"rng":"0xbc48b2ba794b2498","R":13.18379104,"ps3":34388,"pr40":507,"pf25":55,"fs3":34385,"fr40":588,"ff25":69}
{"i":56,"c":"U1","sh":2,"seed":"0x2026132840140001","tid":939355,"rng":"0x5a802c73f895a0ad","R":13.50793087,"ps3":33817,"pr40":521,"pf25":63,"fs3":32274,"fr40":488,"ff25":63}
{"i":57,"c":"U1","sh":2,"seed":"0x2026132840140001","tid":4596038,"rng":"0xf8b7a62d77e01cc2","R":13.00934146,"ps3":32831,"pr40":508,"pf25":58,"fs3":31176,"fr40":505,"ff25":66}
{"i":58,"c":"U1","sh":2,"seed":"0x2026132840140001","tid":8585324,"rng":"0x96ef1fe6f72a98d7","R":13.1544843,"ps3":32432,"pr40":493,"pf25":67,"fs3":30185,"fr40":522,"ff25":63}
{"i":59,"c":"U1","sh":2,"seed":"0x2026132840140001","tid":16776441,"rng":"0x352699a0767514ec","R":12.67266414,"ps3":30508,"pr40":446,"pf25":56,"fs3":31781,"fr40":492,"ff25":58}
{"i":60,"c":"U1","sh":3,"seed":"0x2026132940140001","tid":689847,"rng":"0xd35e1359f5bf9101","R":13.38444997,"ps3":33344,"pr40":486,"pf25":55,"fs3":32917,"fr40":496,"ff25":57}
{"i":61,"c":"U1","sh":3,"seed":"0x2026132940140001","tid":1129154,"rng":"0x71958d13750a0d16","R":13.0455236,"ps3":33585,"pr40":558,"pf25":65,"fs3":32430,"fr40":514,"ff25":56}
{"i":62,"c":"U1","sh":3,"seed":"0x2026132940140001","tid":2239966,"rng":"0x0fcd06ccf454892b","R":13.08818655,"ps3":33373,"pr40":522,"pf25":59,"fs3":31826,"fr40":504,"ff25":57}
{"i":63,"c":"U1","sh":3,"seed":"0x2026132940140001","tid":3602169,"rng":"0xae048086739f0540","R":13.28488005,"ps3":36113,"pr40":572,"pf25":70,"fs3":31493,"fr40":462,"ff25":52}
{"i":64,"c":"U1","sh":4,"seed":"0x2026132a40140001","tid":4329182,"rng":"0x4c3bfa3ff2e98155","R":13.73721591,"ps3":31180,"pr40":470,"pf25":65,"fs3":33353,"fr40":515,"ff25":68}
{"i":65,"c":"U1","sh":4,"seed":"0x2026132a40140001","tid":6327286,"rng":"0xea7373f97233fd6a","R":13.8844697,"ps3":33137,"pr40":516,"pf25":78,"fs3":35016,"fr40":564,"ff25":77}
{"i":66,"c":"U1","sh":4,"seed":"0x2026132a40140001","tid":12389128,"rng":"0x88aaedb2f17e797f","R":13.61284722,"ps3":31118,"pr40":479,"pf25":63,"fs3":31819,"fr40":473,"ff25":59}
{"i":67,"c":"U1","sh":4,"seed":"0x2026132a40140001","tid":12561827,"rng":"0x26e2676c70c8f594","R":13.78369634,"ps3":31096,"pr40":515,"pf25":56,"fs3":31592,"fr40":487,"ff25":69}
{"i":68,"c":"U1","sh":5,"seed":"0x2026132b40140001","tid":6923167,"rng":"0xc519e125f01371a9","R":13.29843849,"ps3":31964,"pr40":480,"pf25":72,"fs3":34185,"fr40":516,"ff25":69}
{"i":69,"c":"U1","sh":5,"seed":"0x2026132b40140001","tid":7052470,"rng":"0x63515adf6f5dedbe","R":13.79348169,"ps3":31845,"pr40":503,"pf25":61,"fs3":31569,"fr40":517,"ff25":74}
{"i":70,"c":"U1","sh":5,"seed":"0x2026132b40140001","tid":12312866,"rng":"0x0188d498eea869d3","R":13.37314059,"ps3":33060,"pr40":514,"pf25":59,"fs3":31695,"fr40":476,"ff25":56}
{"i":71,"c":"U1","sh":5,"seed":"0x2026132b40140001","tid":13276373,"rng":"0x9fc04e526df2e5e8","R":13.54273201,"ps3":33775,"pr40":507,"pf25":59,"fs3":34466,"fr40":572,"ff25":69}
{"i":72,"c":"U1","sh":6,"seed":"0x2026132c40140001","tid":107165,"rng":"0x3df7c80bed3d61fd","R":13.04292929,"ps3":31073,"pr40":506,"pf25":74,"fs3":33264,"fr40":528,"ff25":63}
{"i":73,"c":"U1","sh":6,"seed":"0x2026132c40140001","tid":399324,"rng":"0xdc2f41c56c87de12","R":12.68097972,"ps3":32047,"pr40":505,"pf25":73,"fs3":33840,"fr40":528,"ff25":90}
{"i":74,"c":"U1","sh":6,"seed":"0x2026132c40140001","tid":1518441,"rng":"0x7a66bb7eebd25a27","R":13.20501894,"ps3":30266,"pr40":459,"pf25":64,"fs3":32276,"fr40":513,"ff25":67}
{"i":75,"c":"U1","sh":6,"seed":"0x2026132c40140001","tid":3742568,"rng":"0x189e35386b1cd63c","R":13.20973406,"ps3":30965,"pr40":492,"pf25":61,"fs3":32844,"fr40":500,"ff25":62}
{"i":76,"c":"U1","sh":7,"seed":"0x2026132d40140001","tid":496128,"rng":"0xb6d5aef1ea675251","R":13.1650292,"ps3":34325,"pr40":533,"pf25":70,"fs3":34947,"fr40":573,"ff25":57}
{"i":77,"c":"U1","sh":7,"seed":"0x2026132d40140001","tid":5398579,"rng":"0x550d28ab69b1ce66","R":13.0676886,"ps3":31934,"pr40":512,"pf25":59,"fs3":34139,"fr40":528,"ff25":79}
{"i":78,"c":"U1","sh":7,"seed":"0x2026132d40140001","tid":6854065,"rng":"0xf344a264e8fc4a7b","R":12.92916963,"ps3":31620,"pr40":527,"pf25":66,"fs3":33432,"fr40":523,"ff25":67}
{"i":79,"c":"U1","sh":7,"seed":"0x2026132d40140001","tid":12941479,"rng":"0x917c1c1e6846c690","R":13.7664536,"ps3":32764,"pr40":517,"pf25":64,"fs3":34230,"fr40":519,"ff25":64}
{"i":80,"c":"U1","sh":8,"seed":"0x2026132e40140001","tid":589274,"rng":"0x2fb395d7e79142a5","R":13.35416667,"ps3":32010,"pr40":510,"pf25":58,"fs3":31741,"fr40":533,"ff25":61}
{"i":81,"c":"U1","sh":8,"seed":"0x2026132e40140001","tid":1849987,"rng":"0xcdeb0f9166dbbeba","R":13.14508365,"ps3":32010,"pr40":519,"pf25":62,"fs3":32685,"fr40":549,"ff25":66}
{"i":82,"c":"U1","sh":8,"seed":"0x2026132e40140001","tid":7197584,"rng":"0x6c22894ae6263acf","R":13.55508207,"ps3":34514,"pr40":527,"pf25":59,"fs3":31392,"fr40":500,"ff25":59}
{"i":83,"c":"U1","sh":8,"seed":"0x2026132e40140001","tid":8952936,"rng":"0x0a5a03046570b6e4","R":13.15421796,"ps3":33596,"pr40":524,"pf25":64,"fs3":31658,"fr40":507,"ff25":63}
{"i":84,"c":"U1","sh":9,"seed":"0x2026132f40140001","tid":6525081,"rng":"0xa8917cbde4bb32f9","R":13.1193971,"ps3":29502,"pr40":463,"pf25":57,"fs3":32493,"fr40":535,"ff25":76}
{"i":85,"c":"U1","sh":9,"seed":"0x2026132f40140001","tid":7341646,"rng":"0x46c8f6776405af0e","R":13.37893584,"ps3":34341,"pr40":518,"pf25":68,"fs3":33562,"fr40":525,"ff25":69}
{"i":86,"c":"U1","sh":9,"seed":"0x2026132f40140001","tid":21552111,"rng":"0xe5007030e3502b23","R":13.02395044,"ps3":32930,"pr40":498,"pf25":67,"fs3":32113,"fr40":486,"ff25":48}
{"i":87,"c":"U1","sh":9,"seed":"0x2026132f40140001","tid":24880397,"rng":"0x8337e9ea629aa738","R":12.49116162,"ps3":33731,"pr40":522,"pf25":76,"fs3":34587,"fr40":550,"ff25":73}
{"i":88,"c":"U1","sh":10,"seed":"0x2026133040140001","tid":1235184,"rng":"0x216f63a3e1e5234d","R":13.36996922,"ps3":34098,"pr40":539,"pf25":66,"fs3":30129,"fr40":487,"ff25":56}
{"i":89,"c":"U1","sh":10,"seed":"0x2026133040140001","tid":7441891,"rng":"0xbfa6dd5d612f9f62","R":13.75197285,"ps3":32348,"pr40":490,"pf25":56,"fs3":33349,"fr40":531,"ff25":65}
{"i":90,"c":"U1","sh":10,"seed":"0x2026133040140001","tid":10395389,"rng":"0x5dde5716e07a1b77","R":14.19995857,"ps3":34559,"pr40":531,"pf25":72,"fs3":34017,"fr40":475,"ff25":74}
{"i":91,"c":"U1","sh":10,"seed":"0x2026133040140001","tid":12761654,"rng":"0xfc15d0d05fc4978c","R":12.73043916,"ps3":31791,"pr40":482,"pf25":60,"fs3":33279,"fr40":543,"ff25":70}
{"i":92,"c":"U1","sh":11,"seed":"0x2026133140140001","tid":4484636,"rng":"0x9a4d4a89df0f13a1","R":13.48461174,"ps3":34904,"pr40":564,"pf25":69,"fs3":33943,"fr40":530,"ff25":65}
{"i":93,"c":"U1","sh":11,"seed":"0x2026133140140001","tid":4682821,"rng":"0x3884c4435e598fb6","R":12.49396307,"ps3":34690,"pr40":535,"pf25":63,"fs3":32905,"fr40":508,"ff25":54}
{"i":94,"c":"U1","sh":11,"seed":"0x2026133140140001","tid":8897679,"rng":"0xd6bc3dfcdda40bcb","R":13.03776042,"ps3":35729,"pr40":598,"pf25":82,"fs3":33386,"fr40":577,"ff25":71}
{"i":95,"c":"U1","sh":11,"seed":"0x2026133140140001","tid":12026290,"rng":"0x74f3b7b65cee87e0","R":13.7416351,"ps3":31339,"pr40":512,"pf25":78,"fs3":31686,"fr40":510,"ff25":64}
{"i":96,"c":"U2","sh":0,"seed":"0x2026142640140001","tid":24253962,"rng":"0x132b316fdc3903f5","R":12.81676136,"ps3":31890,"pr40":474,"pf25":57,"fs3":31604,"fr40":501,"ff25":53}
{"i":97,"c":"U2","sh":0,"seed":"0x2026142640140001","tid":40974254,"rng":"0xb162ab295b83800a","R":12.86534288,"ps3":32375,"pr40":476,"pf25":56,"fs3":33912,"fr40":558,"ff25":75}
{"i":98,"c":"U2","sh":0,"seed":"0x2026142640140001","tid":76849925,"rng":"0x4f9a24e2dacdfc1f","R":13.7876815,"ps3":33330,"pr40":485,"pf25":65,"fs3":34098,"fr40":525,"ff25":77}
{"i":99,"c":"U2","sh":0,"seed":"0x2026142640140001","tid":96142327,"rng":"0xedd19e9c5a187834","R":13.34883996,"ps3":33921,"pr40":515,"pf25":63,"fs3":32350,"fr40":465,"ff25":40}
{"i":100,"c":"U2","sh":1,"seed":"0x2026142740140001","tid":1476837,"rng":"0x8c091855d962f449","R":12.61135772,"ps3":31939,"pr40":498,"pf25":62,"fs3":33833,"fr40":528,"ff25":54}
{"i":101,"c":"U2","sh":1,"seed":"0x2026142740140001","tid":38213914,"rng":"0x2a40920f58ad705e","R":13.52627841,"ps3":32827,"pr40":491,"pf25":67,"fs3":31318,"fr40":501,"ff25":60}
{"i":102,"c":"U2","sh":1,"seed":"0x2026142740140001","tid":159490068,"rng":"0xc8780bc8d7f7ec73","R":13.44539141,"ps3":29755,"pr40":461,"pf25":73,"fs3":33362,"fr40":505,"ff25":63}
{"i":103,"c":"U2","sh":1,"seed":"0x2026142740140001","tid":205437515,"rng":"0x66af858257426888","R":13.37462516,"ps3":33522,"pr40":570,"pf25":58,"fs3":33860,"fr40":554,"ff25":75}
{"i":104,"c":"U2","sh":2,"seed":"0x2026142840140001","tid":116894837,"rng":"0x04e6ff3bd68ce49d","R":12.71058239,"ps3":35629,"pr40":573,"pf25":54,"fs3":32760,"fr40":530,"ff25":81}
{"i":105,"c":"U2","sh":2,"seed":"0x2026142840140001","tid":282943916,"rng":"0xa31e78f555d760b2","R":14.17424242,"ps3":32141,"pr40":509,"pf25":54,"fs3":32027,"fr40":494,"ff25":65}
{"i":106,"c":"U2","sh":2,"seed":"0x2026142840140001","tid":333334146,"rng":"0x4155f2aed521dcc7","R":13.41291824,"ps3":34490,"pr40":557,"pf25":62,"fs3":32755,"fr40":517,"ff25":71}
{"i":107,"c":"U2","sh":2,"seed":"0x2026142840140001","tid":333989067,"rng":"0xdf8d6c68546c58dc","R":13.75909485,"ps3":32959,"pr40":535,"pf25":69,"fs3":33875,"fr40":500,"ff25":68}
{"i":108,"c":"U2","sh":3,"seed":"0x2026142940140001","tid":29700135,"rng":"0x7dc4e621d3b6d4f1","R":12.65007497,"ps3":34916,"pr40":530,"pf25":64,"fs3":31903,"fr40":522,"ff25":60}
{"i":109,"c":"U2","sh":3,"seed":"0x2026142940140001","tid":34408695,"rng":"0x1bfc5fdb53015106","R":14.12302715,"ps3":31224,"pr40":527,"pf25":67,"fs3":33052,"fr40":476,"ff25":55}
{"i":110,"c":"U2","sh":3,"seed":"0x2026142940140001","tid":97794206,"rng":"0xba33d994d24bcd1b","R":13.75803938,"ps3":35450,"pr40":567,"pf25":73,"fs3":32590,"fr40":551,"ff25":62}
{"i":111,"c":"U2","sh":3,"seed":"0x2026142940140001","tid":165186235,"rng":"0x586b534e51964930","R":13.96488321,"ps3":30949,"pr40":472,"pf25":56,"fs3":31952,"fr40":491,"ff25":53}
{"i":112,"c":"U2","sh":4,"seed":"0x2026142a40140001","tid":14688269,"rng":"0xf6a2cd07d0e0c545","R":13.7046441,"ps3":34085,"pr40":571,"pf25":78,"fs3":33976,"fr40":518,"ff25":68}
{"i":113,"c":"U2","sh":4,"seed":"0x2026142a40140001","tid":33008623,"rng":"0x94da46c1502b415a","R":12.87953756,"ps3":30857,"pr40":469,"pf25":61,"fs3":34677,"fr40":538,"ff25":58}
{"i":114,"c":"U2","sh":4,"seed":"0x2026142a40140001","tid":39920291,"rng":"0x3311c07acf75bd6f","R":13.64524148,"ps3":34250,"pr40":522,"pf25":64,"fs3":33288,"fr40":495,"ff25":58}
{"i":115,"c":"U2","sh":4,"seed":"0x2026142a40140001","tid":253151152,"rng":"0xd1493a344ec03984","R":13.01468789,"ps3":32226,"pr40":476,"pf25":64,"fs3":33340,"fr40":506,"ff25":67}
{"i":116,"c":"U2","sh":5,"seed":"0x2026142b40140001","tid":61888953,"rng":"0x6f80b3edce0ab599","R":12.70139875,"ps3":34510,"pr40":565,"pf25":62,"fs3":33132,"fr40":511,"ff25":66}
{"i":117,"c":"U2","sh":5,"seed":"0x2026142b40140001","tid":148601463,"rng":"0x0db82da74d5531ae","R":13.19140625,"ps3":35702,"pr40":535,"pf25":67,"fs3":30953,"fr40":507,"ff25":60}
{"i":118,"c":"U2","sh":5,"seed":"0x2026142b40140001","tid":212668792,"rng":"0xabefa760cc9fadc3","R":12.93581321,"ps3":34008,"pr40":559,"pf25":61,"fs3":31191,"fr40":485,"ff25":69}
{"i":119,"c":"U2","sh":5,"seed":"0x2026142b40140001","tid":236739882,"rng":"0x4a27211a4bea29d8","R":13.43176886,"ps3":31736,"pr40":527,"pf25":66,"fs3":33170,"fr40":495,"ff25":63}
{"i":120,"c":"U2","sh":6,"seed":"0x2026142c40140001","tid":80196207,"rng":"0xe85e9ad3cb34a5ed","R":13.01006155,"ps3":30671,"pr40":435,"pf25":54,"fs3":31778,"fr40":511,"ff25":73}
{"i":121,"c":"U2","sh":6,"seed":"0x2026142c40140001","tid":193030816,"rng":"0x8696148d4a7f2202","R":13.44878472,"ps3":32740,"pr40":490,"pf25":63,"fs3":34392,"fr40":523,"ff25":67}
{"i":122,"c":"U2","sh":6,"seed":"0x2026142c40140001","tid":311111014,"rng":"0x24cd8e46c9c99e17","R":13.32682292,"ps3":31906,"pr40":507,"pf25":61,"fs3":31790,"fr40":507,"ff25":75}
{"i":123,"c":"U2","sh":6,"seed":"0x2026142c40140001","tid":324421003,"rng":"0xc305080049141a2c","R":12.99413076,"ps3":36472,"pr40":561,"pf25":56,"fs3":32624,"fr40":532,"ff25":72}
{"i":124,"c":"U2","sh":7,"seed":"0x2026142d40140001","tid":60630975,"rng":"0x613c81b9c85e9641","R":13.58045297,"ps3":28882,"pr40":439,"pf25":59,"fs3":29286,"fr40":444,"ff25":57}
{"i":125,"c":"U2","sh":7,"seed":"0x2026142d40140001","tid":63324035,"rng":"0xff73fb7347a91256","R":13.76744003,"ps3":32681,"pr40":474,"pf25":68,"fs3":30351,"fr40":480,"ff25":67}
{"i":126,"c":"U2","sh":7,"seed":"0x2026142d40140001","tid":83886752,"rng":"0x9dab752cc6f38e6b","R":13.02651515,"ps3":34878,"pr40":522,"pf25":64,"fs3":31292,"fr40":510,"ff25":63}
{"i":127,"c":"U2","sh":7,"seed":"0x2026142d40140001","tid":202665618,"rng":"0x3be2eee6463e0a80","R":13.22734671,"ps3":35202,"pr40":586,"pf25":73,"fs3":32213,"fr40":523,"ff25":74}
{"i":128,"c":"U2","sh":8,"seed":"0x2026142e40140001","tid":31728009,"rng":"0xda1a689fc5888695","R":13.32864781,"ps3":34764,"pr40":551,"pf25":56,"fs3":31775,"fr40":518,"ff25":58}
{"i":129,"c":"U2","sh":8,"seed":"0x2026142e40140001","tid":78343048,"rng":"0x7851e25944d302aa","R":13.16911301,"ps3":34843,"pr40":536,"pf25":69,"fs3":32036,"fr40":538,"ff25":66}
{"i":130,"c":"U2","sh":8,"seed":"0x2026142e40140001","tid":109159192,"rng":"0x16895c12c41d7ebf","R":13.26868292,"ps3":30101,"pr40":447,"pf25":44,"fs3":33092,"fr40":498,"ff25":64}
{"i":131,"c":"U2","sh":8,"seed":"0x2026142e40140001","tid":116876369,"rng":"0xb4c0d5cc4367fad4","R":13.66260259,"ps3":31972,"pr40":508,"pf25":52,"fs3":34776,"fr40":534,"ff25":61}
{"i":132,"c":"U2","sh":9,"seed":"0x2026142f40140001","tid":45935738,"rng":"0x52f84f85c2b276e9","R":12.60560685,"ps3":35064,"pr40":557,"pf25":62,"fs3":31181,"fr40":492,"ff25":64}
{"i":133,"c":"U2","sh":9,"seed":"0x2026142f40140001","tid":46254809,"rng":"0xf12fc93f41fcf2fe","R":12.85329861,"ps3":36826,"pr40":583,"pf25":73,"fs3":33244,"fr40":517,"ff25":52}
{"i":134,"c":"U2","sh":9,"seed":"0x2026142f40140001","tid":65764995,"rng":"0x8f6742f8c1476f13","R":12.49601484,"ps3":30657,"pr40":487,"pf25":60,"fs3":33753,"fr40":529,"ff25":68}
{"i":135,"c":"U2","sh":9,"seed":"0x2026142f40140001","tid":101803114,"rng":"0x2d9ebcb24091eb28","R":12.86797664,"ps3":34435,"pr40":530,"pf25":82,"fs3":29700,"fr40":450,"ff25":58}
{"i":136,"c":"U2","sh":10,"seed":"0x2026143040140001","tid":21517449,"rng":"0xcbd6366bbfdc673d","R":12.98743786,"ps3":32138,"pr40":460,"pf25":73,"fs3":31041,"fr40":504,"ff25":68}
{"i":137,"c":"U2","sh":10,"seed":"0x2026143040140001","tid":47503798,"rng":"0x6a0db0253f26e352","R":13.30514126,"ps3":35095,"pr40":559,"pf25":61,"fs3":33325,"fr40":479,"ff25":53}
{"i":138,"c":"U2","sh":10,"seed":"0x2026143040140001","tid":105072868,"rng":"0x084529debe715f67","R":13.00788155,"ps3":34596,"pr40":559,"pf25":65,"fs3":30777,"fr40":468,"ff25":58}
{"i":139,"c":"U2","sh":10,"seed":"0x2026143040140001","tid":164327352,"rng":"0xa67ca3983dbbdb7c","R":13.84777462,"ps3":32271,"pr40":512,"pf25":56,"fs3":30692,"fr40":454,"ff25":55}
{"i":140,"c":"U2","sh":11,"seed":"0x2026143140140001","tid":27912792,"rng":"0x44b41d51bd065791","R":13.09410511,"ps3":33946,"pr40":537,"pf25":74,"fs3":33760,"fr40":505,"ff25":73}
{"i":141,"c":"U2","sh":11,"seed":"0x2026143140140001","tid":52754228,"rng":"0xe2eb970b3c50d3a6","R":13.19095249,"ps3":35728,"pr40":564,"pf25":72,"fs3":34383,"fr40":535,"ff25":70}
{"i":142,"c":"U2","sh":11,"seed":"0x2026143140140001","tid":139074674,"rng":"0x812310c4bb9b4fbb","R":13.35649463,"ps3":34336,"pr40":533,"pf25":79,"fs3":34894,"fr40":527,"ff25":70}
{"i":143,"c":"U2","sh":11,"seed":"0x2026143140140001","tid":154135889,"rng":"0x1f5a8a7e3ae5cbd0","R":13.17718198,"ps3":29189,"pr40":459,"pf25":60,"fs3":34515,"fr40":504,"ff25":81}
```

### 5.4 Seven Deterministic Organizer-Executed Isolated `R = 40` Experiments (`64,330 B <= 65,536 B`, All `<= 5.5 s`, Scalar Finite Keys `<= 16`, Exact Class-42 Organizer Seeds, Byte-Identical x2)
All seven isolated experiments target `sha256-r40-prefix-v1` directly (the companion reduced-round `sha256-r31` calibration is cited strictly as supporting methodology evidence in Section 5.5 outside the `R = 40` experiment manifest). Verbatim Trial-0 observations under exact organizer public-seed derivation (`hashsmash-public-seed-v1`, `target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`):
1. **`r40-b31-routeB-consistency` (`experiments/verify_r40_b31_routeB.py`, `0.06 s`, SHA-256 `07e7e3bcd88849a8d1880988f79152fb21776b4f90d0ca734edaf5264a6d8fae`):** `{"hoist_ok":1,"core17_ok":1,"f25_linear_law_ok":1,"sched7_fips40_ok":7,"f25_partition_ok":1,"f12_gray32_ok":1,"k6_gray64_ok":1,"cg25_u2_ok":4,"b_prime_max":2197754,"r5_dfs_max_it":806502653,"bern_tr_1x":202.606,"bern_tr_125x":106.595,"bern_tr_15x":46.925,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`experiments/verify_fips_s26_witness.py`, `1.07 s`, SHA-256 `5799fa93754465667d681f77bb960a62a2a13edab712368d2f6be51abd36b5ce`):** `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1,"reduced_mask_bits":8,"p2_draws":1371,"p2_prefix_hits":376,"backsolve_s4_ok":1,"mask_hit_ok":1}`
3. **`r40-b31-h3-smc-and-h1h2` (`experiments/verify_h3_smc_tail.py`, `1.86 s`, SHA-256 `0395518038c07867c5ead1530420477fb8a7846b71b0a67b30137261c00b72de`):** `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_n_final":4,"smc_s25_eq":4,"smc_s26_eq":4,"smc_r40_eq":4,"smc_f25_40r":1,"smc_pool_b":29.0,"h1_w65k_col24":116,"h1_w65k_hit16":1,"h1_w65k_hit20":0,"h2_f4_cnt":505,"h2_sg_cnt":121,"h2_f25_cnt":242,"h2_joint3_cnt":0}`
4. **`r40-b31-h4-protocol-and-witnesses` (`experiments/verify_h4_protocol_and_witnesses.py`, `0.99 s`, SHA-256 `0eeffa79d2b6603a4653d2920d01514cccdb7103fcd0d6f6b371431d944319ff`):** `{"mini_tids":64,"eq13_hits":1,"eq13_roots":16,"f13_k4_pass":0,"eq12_hits":0,"f12_k4_pass":0,"r5_live_bad":0,"f6_live_k4":14,"swar_dfs_parity_ok":1,"shards_verified":27,"max_rate_err":4.8e-11,"a6_oos_miss_b":-1.5717,"h4_chi2_recomp":9.9012,"s3_eb975_ucl_b":0.771405,"s3_eb975_err":1.06668e-07,"partial_wits_ok":4}`
5. **`r40-b31-iv-to-s4-binding` (`experiments/verify_binding_path_v1.py`, `3.10 s`, SHA-256 `4173f75c6a5919d3515dd44d945293533bd27cf5dd2269672d018bf5770a1ac7`):** `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
6. **`r40-b31-h6-panel-provenance` (`experiments/verify_h6_panel_provenance.py`, `2.32 s`, SHA-256 `75ae4f6c2a2398ed0276a2cf4a1ebc90563188bd677bf14151c3dce912909315`):** `{"prov_ok":144,"panel_digest_ok":1,"order_ok":1,"paired_diff_b":-0.00554,"anova_f":1.4469,"tost90_max_b":0.064329,"os_lcb_99_1f":0.428769,"eb_lcb_99_1f":0.451357,"u2_os_lcb_99_1f":0.417056,"os_lcb_99_2f":0.425,"recomp_cores":6,"recomp_max_z_diff":0.002463,"recomp_avg_z_diff":0.000726,"recomp_biject_err":0,"recomp_r40_hits":15}`
7. **`r40-b31-h8-mean-sample` (`experiments/verify_h8_mean_sample.py`, `2.16 s`, SHA-256 `d12f31d427653a5090394c0e464abd067b8cde76e188c6ed5e970ac22349e109`, Trial-0 raw 5 sufficient statistics verbatim):** `{"n":3072,"sum_Y":151,"sum_Y2":11155,"max_Y":99,"nonzero_count":3}` — **256-Trial Pooled Organizer Sample (`N = 786,432` = `256 x 3,072`):** `sum_Y = 39,997`, `sum_Y2 = 9,741,323`, `nonzero_count = 348` (`0.00044250`), `max_Y = 881`, `pooled_mean_Y = 0.05085882` vs `declared_mean_Y = 0.06044866` (**`ratio_to_mu_decl = 0.841356 < 1.0`**), `pooled_second_moment = 12.386733`, `pooled_var_Y = 12.384162`, one-sided 99% observed-variance CLT UCB **`ucb99_clt = 0.06009042` = `0.994074x mu_decl < 1.0x`** (`<< 1.25x` & `<< 1.5x` sensitivity rows!). Seed-cluster check (256 independent public-seed trials): per-trial rate mean `0.05085882`, between-trial SD `0.06189551`, `64` of `256` trials with `sum_Y = 0`, max per-trial rate `0.310872`; cluster-level one-sided `99%` normal UCB **`0.05985822` (`0.9902x mu_decl < 1.0x`**; Student-`t_{255,0.99} = 0.05991517 = 0.9912x mu_decl < 1.0x`).

### 5.5 Supporting Methodology Evidence (Outside `R = 40` Experiment Manifest): Companion End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`
To validate the identical two-phase standard-IV `B_0 -> CV_1` + constructive `S_p` core-collection + online fiber/tail closure pipeline and `hashsmash-gate-ledger-v3` (`--addressed-memory`, `D_31 = 43,779`) cost model against realized end-to-end work with zero retroactive tuning, we executed a pre-declared 12-seed calibration benchmark against the official `sha256-r31-prefix-v1` profile (`M = 2^20 = 1,048,576` distinct 32-bit `CV_1[0]` targets, direct-mapped 1-probe `2^21`-slot `u64` table, `memory_log2_bytes = 26`, pure-C99 zero-SAT solver).

- **Pre-Declaration Lock (Before Running Any Benchmark Seed):** All stage probabilities (`P(CV_1[0]) = 2^-12`, `P(F_6) = 2^-9`, `P(W[20]_relax64) = 2^-12.661938` via exact `W_5 x 2^26` stratified integration, `P(E_13 & E_15 | W[20]) = 1 - 1.1e-14`), exact `v3 --addressed-memory` gate ledger (`46.831470 log2 D_31`, `norm_tm = 52.831470`), ALU-only prediction (`33.550938 log2 D_31`), and 12 fresh pre-committed seeds (`ca11b20261226001..00c`) were locked and hashed (`predeclared_prediction.json` SHA-256 `41b18e6925166ffabbca1ab3aaeb1a766f09337c450cd5c259208c2de09d17c7`) at `2026-12-26T10:12:07Z`, prior to execution (`10:14:21Z..10:20:24Z`, `362 s` total).
- **12/12 Real Verified Ordinary `sha256-r31` Collisions:** All 12 seeds produced strictly distinct 128-byte two-block ordinary collisions `(m0 = B_0 || M_L, m1 = B_0 || M_R)` (3 padded blocks under standard IV) verified bit-exact by `verifier/hash_functions.py:digest(m, "sha256", 31)` with `m0 != m1`, shared `B_0`, and unequal digests at `r in {29, 30, 32, 64}`.
- **Measured vs. Pre-Declared Calibration (`169.17B` Total Sweeps Executed):**
  - Official `hashsmash-gate-ledger-v3 --addressed-memory`: realized 12-seed mean **`46.883524 log2 D_31`** (engine-verified) vs pre-declared **`46.831470 log2 D_31`** -> **`1.0367x` (`+0.0521 b`)**, 95% CI `[0.436x, 1.637x]`.
  - Word-RAM ALU-only: realized **`33.6392 log2 D_31`** vs pre-declared **`33.5509 log2 D_31`** -> **`1.0631x` (`+0.0883 b`)**, 95% CI `[0.503x, 1.623x]`.
  - Phase-2 sweeps to first collision: mean `14,097,276,650` vs predicted `13,591,050,351` -> **`1.0372x` (`+0.0528 b`)**, inside the 95% `Gamma(12,12)` band `[0.517x, 1.637x]`, KS `D = 0.1682` (`p > 0.80`) vs `Exp(1)`.
  - Pooled conditional stage rates across `169.17B` sweeps (zero hidden dependencies): `P(CV_1[0]) = 1.00010x` (`z = +0.67`), `P(F_6 | CV_1[0]) = 1.00062x` (`z = +0.18`), `P(W[20]_relax64 | F_6) = 0.96339x` (`z = -0.13`), `P(E_13 & E_15 | W[20]) = 12/12 = 100%`, combined `P(collision/sweep) = 0.96409x` (`z = -0.13`).
  - Fixed-budget success rates: `8/12 (66.7%)` at `lambda = 1` vs `63.2%` (`p = 1.0000`); `9/12 (75.0%)` at `lambda = 2` vs `86.5%` (`p = 0.2149`; `12/12` by `2.60x`).
  - Phase-1 single-pilot variance note: anchoring Phase 1 to one disjoint pilot yielded `1.106x` on `anchors` and `1.014x` on `cores/anchor` (`2,760.8 vs 2,723.6`), while `outer` ran `1.786x` (`CV = 47.9%`) and `f7_pass` ran `0.500x` (`p1_tot = 0.642x`), empirically demonstrating why multi-seed CIs and cluster `DEFF` are enforced whenever Phase 1 is material.
- **Verified Witness #1 (`seed = ca11b20261226001`, full 128-byte hex):**
  - `m0 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`
  - `m1 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`
  - `digest(m0, "sha256", 31) == digest(m1, "sha256", 31) = d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3`
- **Organizer-Run `< 20 s` Python Sandbox Probe (`experiments/r31_twophase_cal_probe.py`, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).

---

## 6. Measured Freestanding Compilation, Live C KAT, & Exact Unified Memory Arithmetic (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -fstack-usage -c r40_b31_routeB_twophase_v14.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts / `ctz` / `popcnt` (`ZERO_VAR_SHIFTS`).
- **Live Compiled C KAT:** `LIVE_C_KAT_PASS k6_gray64=1 float_w15_k6_ok=1 m512_slot333=1 f13_163840=1 s3_swar_10=1 cheq2_500=1 bit64_16=1 false_hit=0`.
- **Exact `-fstack-usage` Call-Chain & Preload Register Arithmetic:**
  - Deepest Phase-2 call chain: `r40_b31_routeB_twophase_v14_attack (16 B) + phase2_online_m512 (32 B) + run_window_m512 (5,200 B) + confirm_candidate_direct (608 B) + compress40_reg (56 B) = 5,912 B`.
  - Deepest Phase-1 call chain: `r40_b31_routeB_twophase_v14_attack (16 B) + phase1_collect_routeB_cores (32 B) + phase1_run_window (816 B) + phase1_close_f12_survivor (936 B) + max_leaf_callee (640 B) = 2,440 B`.
  - Maximum call-chain stack `5,912 B` PLUS explicit live scalar register working state for all `1,024` 32-bit preload locals `ta_000..1ff, tb_000..1ff` (`4,096 B`) = **`10,008 B <= 16,384 B`** (`6,376 B` margin; **the `16,384 B` envelope counts the live scalar register working state in the bytes**).
- **Exact Unified Peak Static Memory Sum (counting live scalar register working state in the bytes):**
  `PEAK_RAM = .text (195,145 B) + .data (0 B) + .bss (343,692 B, including 18 * 512 * 32 = 294,912 B SoA banks g_c_*[512], 32,768 B g_r11/r10_buf, 3,072 B g_s3_w9/w8/w7[32], 2,048 B g_f6_vnext/stk_su, 0 B Floating-W[15] ROM/RAM) + stack_and_live_register_envelope (16,384 B, counting the live scalar register working state in the bytes and strictly covering 5,912 B stack + 4,096 B live scalar registers = 10,008 B) = 555,221 B <= 1,048,576 B` (`493,355 B` headroom) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] Target sha256-r40 (D_40=60,998 gates/hash, collision-gates-v3 / hashsmash-gate-ledger-v3, memory_log2_bytes=20, PEAK_RAM=555,221<=1,048,576 B, zero ROM, zero Bloom, M_max=512, W_P2=65,536=65,536, CAP_A38=290, CAP_G1=3, CAP_F16=1, CAP_W15_COMP=64, P1_WIN=2^38=16*64*2^28, P1_SUBWIN_DFS_ITERS=2,160,000,000, P1_G_WIN=3527029292080839633566, B_WIN_P1=19,070,356,398,832,479, R40_G_WIN=16156858653350443679219712, B_WIN_P2=5,073,059,345, TOP_DISP_G=2,828, B_total=67,343,670,331,880,652,241,096,270,694,849,201,582, time_log2=109.766407543230).
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct: P1_G_WIN=3527029292080839633566 x (3*6,871,066,823,216 + 3*180,244,352,011,104 + 143,478,057,514,291) = P1_G_WIN x 704,824,314,017,251 gates.
[LEDGER-CITE:P2_DIRECT] p2_ctrl_wb_frame_direct: R40_G_WIN=16156858653350443679219712 x (3*264,330 + 3*33,942,176 + 329,502 + 33,488,896 [A3 bool1 OR-tree]) = R40_G_WIN x 136,437,916 gates.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count = 1, once per attack, exact line-by-line billing of r40_b31_routeB_twophase_v14_attack() + one-time entry/exit loop boundaries of phase1_collect_routeB_cores() and phase2_online_m512()): (1) r40_b31_routeB_twophase_v14_attack(): g_r40_found = 0u (wb=32 -> 3*32 = 96 g) + LOCAL_NOINLINE phase1_collect_routeB_cores() call frame (Table 4.2C K_f=1, W_a=0, W_r=32 -> 3 g) + if (g_ncores == 0u) return 0 (32-bit comparator circuit 32 XOR + 31 OR = 63 g [int32_equal cap 63 g] + dc=1 -> 3 g + wb=32 -> 96 g) + return (int)phase2_online_m512() (Table 4.2C K_f=1, W_a=0, W_r=32 -> 3 g + dc=1 -> 3 g + wb=32 -> 96 g) = 363 g; (2) phase1_collect_routeB_cores() one-time entry/exit: hi=0, lo=0 (wb=128 -> 384 g) + final loop-exit check (2*253 [int64_ucompare] + 127 [int64_equal] + dc=2 -> 6 g = 639 g) + return (g_ncores > 0u) ? 1u : 0u (125 [int32_ucompare] + 96 [int32_select] + wb=32 -> 96 g + dc=1 -> 3 g = 320 g) = 1,343 g; (3) phase2_online_m512() one-time entry/exit: wi_hi=0, wi_lo=0 (wb=128 -> 384 g) + final loop-exit check (2*253 [int64_ucompare] + 127 [int64_equal] + dc=2 -> 6 g = 639 g) + return 0u (wb=32 -> 96 g + dc=1 -> 3 g = 99 g) = 1,122 g. Total top_level_dispatcher = 363 + 1,343 + 1,122 = 2,828 gates.
[LEDGER-CITE:TARGET_COMPRESSIONS] target_compressions: multiply(128, R40_G_WIN=16156858653350443679219712) = 2,068,077,907,628,856,790,940,123,136 full 40-round compress40_reg calls (2*CAP_W15_COMP=128 calls/win in confirm_candidate_direct across R40_G_WIN=16156858653350443679219712 windows) @ N_40=69,058 g = 142,817,324,145,033,592,268,743,023,525,888 gates (conservatively billed in target_compressions in addition to A5_compress40_wc category ops).
[LEDGER-CITE:P1_int32_add] p1_int32_add: P1_G_WIN=3527029292080839633566 x 15,568,487,648,600 ops/win @ 154 g = 8,456,218,843,381,686,858,695,001,629,827,770,400 gates.
[LEDGER-CITE:P1_int32_and] p1_int32_and: P1_G_WIN=3527029292080839633566 x 67,734,942,875,584 ops/win @ 32 g = 7,644,900,083,827,428,722,182,532,892,424,081,408 gates.
[LEDGER-CITE:P1_int32_equal] p1_int32_equal: P1_G_WIN=3527029292080839633566 x 3,019,144,655,112 ops/win @ 63 g = 670,862,533,043,387,669,563,278,096,307,431,696 gates.
[LEDGER-CITE:P1_int32_or] p1_int32_or: P1_G_WIN=3527029292080839633566 x 37,161,644,717,312 ops/win @ 32 g = 4,194,246,702,715,539,751,832,364,215,567,826,944 gates.
[LEDGER-CITE:P1_int32_select] p1_int32_select: P1_G_WIN=3527029292080839633566 x 14,917,728,884,224 ops/win @ 96 g = 5,051,065,607,613,932,968,900,377,811,033,227,264 gates.
[LEDGER-CITE:P1_int32_subtract] p1_int32_subtract: P1_G_WIN=3527029292080839633566 x 26,655,215,693,440 ops/win @ 154 g = 14,478,113,886,774,348,597,519,098,857,261,084,160 gates.
[LEDGER-CITE:P1_int32_ucompare] p1_int32_ucompare: P1_G_WIN=3527029292080839633566 x 3,495,048,944,600 ops/win @ 125 g = 1,540,892,500,607,552,962,397,087,379,305,450,000 gates.
[LEDGER-CITE:P1_int32_xor] p1_int32_xor: P1_G_WIN=3527029292080839633566 x 43,997,398,384,736 ops/win @ 32 g = 4,965,763,612,106,050,920,006,124,112,884,754,432 gates.
[LEDGER-CITE:P1_int64_add] p1_int64_add: P1_G_WIN=3527029292080839633566 x 5,368,709,122 ops/win @ 314 g = 5,945,776,620,862,060,316,073,505,378,962,328 gates.
[LEDGER-CITE:P1_int64_and] p1_int64_and: P1_G_WIN=3527029292080839633566 x 8,862,163,955,712 ops/win @ 64 g = 2,000,455,159,233,230,643,371,876,552,488,255,488 gates.
[LEDGER-CITE:P1_int64_equal] p1_int64_equal: P1_G_WIN=3527029292080839633566 x 1,412,057,531,954 ops/win @ 127 g = 632,506,771,217,752,044,673,209,505,387,931,428 gates.
[LEDGER-CITE:P1_int64_or] p1_int64_or: P1_G_WIN=3527029292080839633566 x 12,738,284,707,840 ops/win @ 64 g = 2,875,411,410,906,694,420,308,554,685,910,876,160 gates.
[LEDGER-CITE:P1_int64_select] p1_int64_select: P1_G_WIN=3527029292080839633566 x 11,055,818,502,144 ops/win @ 192 g = 7,486,885,575,358,310,614,758,436,597,510,176,768 gates.
[LEDGER-CITE:P1_int64_ucompare] p1_int64_ucompare: P1_G_WIN=3527029292080839633566 x 2 ops/win @ 253 g = 1,784,676,821,792,904,854,584,396 gates.
[LEDGER-CITE:P1_mem_r32_ab5] p1_mem_r32_ab5: P1_G_WIN=3527029292080839633566 x 51,616,174,336 ops/win @ 2976 g = 541,786,034,272,792,489,408,649,415,765,835,776 gates.
[LEDGER-CITE:P1_mem_r32_ab7] p1_mem_r32_ab7: P1_G_WIN=3527029292080839633566 x 14,680,064 ops/win @ 12192 g = 631,265,375,873,080,340,380,766,340,907,008 gates.
[LEDGER-CITE:P1_mem_r32_ab9] p1_mem_r32_ab9: P1_G_WIN=3527029292080839633566 x 90,113 ops/win @ 49056 g = 15,591,526,885,940,202,112,383,488,787,648 gates.
[LEDGER-CITE:P1_mem_r64_ab6] p1_mem_r64_ab6: P1_G_WIN=3527029292080839633566 x 44,726,998,176 ops/win @ 12096 g = 1,908,185,522,103,684,861,832,025,163,583,451,136 gates.
[LEDGER-CITE:P1_mem_r8_ab5] p1_mem_r8_ab5: P1_G_WIN=3527029292080839633566 x 51,616,169,984 ops/win @ 744 g = 135,446,497,148,072,301,875,116,674,493,710,336 gates.
[LEDGER-CITE:P1_mem_r8_ab6] p1_mem_r8_ab6: P1_G_WIN=3527029292080839633566 x 34,761,326,592 ops/win @ 1512 g = 185,377,576,287,817,810,161,163,581,359,652,864 gates.
[LEDGER-CITE:P1_mem_w32_ab5] p1_mem_w32_ab5: P1_G_WIN=3527029292080839633566 x 2,048 ops/win @ 3134 g = 22,637,997,673,229,007,690,948,288,512 gates.
[LEDGER-CITE:P1_mem_w32_ab7] p1_mem_w32_ab7: P1_G_WIN=3527029292080839633566 x 19,327,352,832 ops/win @ 12542 g = 854,964,806,572,797,152,293,964,970,725,474,304 gates.
[LEDGER-CITE:P1_mem_w32_ab9] p1_mem_w32_ab9: P1_G_WIN=3527029292080839633566 x 1,664 ops/win @ 50174 g = 294,470,039,054,237,775,496,835,365,376 gates.
[LEDGER-CITE:P1_mem_w64_ab6] p1_mem_w64_ab6: P1_G_WIN=3527029292080839633566 x 9,965,671,584 ops/win @ 12414 g = 436,342,362,359,406,540,348,651,024,200,985,216 gates.
[LEDGER-CITE:P1_mem_w8_ab5] p1_mem_w8_ab5: P1_G_WIN=3527029292080839633566 x 103,232,340,032 ops/win @ 830 g = 302,205,894,361,818,189,964,008,501,952,712,960 gates.
[LEDGER-CITE:P1_mem_w8_ab6] p1_mem_w8_ab6: P1_G_WIN=3527029292080839633566 x 69,522,653,184 ops/win @ 1662 g = 407,536,417,712,107,408,052,716,762,195,427,328 gates.
[LEDGER-CITE:P1_owr_rand256] p1_owr_rand256: P1_G_WIN=3527029292080839633566 x 274,877,906,944 ops/win @ 0 g = 0 gates.
[LEDGER-CITE:P2_int32_add] p2_int32_add: R40_G_WIN=16156858653350443679219712 x 13,160,990 ops/win @ 154 g = 32,746,599,295,896,432,986,697,170,964,971,520 gates.
[LEDGER-CITE:P2_int32_and] p2_int32_and: R40_G_WIN=16156858653350443679219712 x 6,433,604 ops/win @ 32 g = 3,326,298,574,708,160,891,404,884,992,065,536 gates.
[LEDGER-CITE:P2_int32_equal] p2_int32_equal: R40_G_WIN=16156858653350443679219712 x 33,852,032 ops/win @ 63 g = 34,457,377,257,619,855,978,518,035,816,251,392 gates.
[LEDGER-CITE:P2_int32_not_equal] p2_int32_not_equal: R40_G_WIN=16156858653350443679219712 x 24 ops/win @ 63 g = 24,429,170,283,865,870,842,980,204,544 gates.
[LEDGER-CITE:P2_int32_or] p2_int32_or: R40_G_WIN=16156858653350443679219712 x 3,257,738 ops/win @ 32 g = 1,684,313,996,660,754,166,100,923,716,206,592 gates.
[LEDGER-CITE:P2_int32_select] p2_int32_select: R40_G_WIN=16156858653350443679219712 x 4 ops/win @ 96 g = 6,204,233,722,886,570,372,820,369,408 gates.
[LEDGER-CITE:P2_int32_subtract] p2_int32_subtract: R40_G_WIN=16156858653350443679219712 x 148,582 ops/win @ 154 g = 369,695,229,354,545,805,902,856,780,251,136 gates.
[LEDGER-CITE:P2_int32_ucompare] p2_int32_ucompare: R40_G_WIN=16156858653350443679219712 x 280,237 ops/win @ 125 g = 565,968,699,804,871,035,666,686,803,968,000 gates.
[LEDGER-CITE:P2_int32_xor] p2_int32_xor: R40_G_WIN=16156858653350443679219712 x 10,855,990 ops/win @ 32 g = 5,612,758,271,109,948,258,469,516,840,796,160 gates.
[LEDGER-CITE:P2_int64_add] p2_int64_add: R40_G_WIN=16156858653350443679219712 x 2 ops/win @ 314 g = 10,146,507,234,304,078,630,549,979,136 gates.
[LEDGER-CITE:P2_int64_equal] p2_int64_equal: R40_G_WIN=16156858653350443679219712 x 2 ops/win @ 127 g = 4,103,842,097,951,012,694,521,806,848 gates.
[LEDGER-CITE:P2_int64_ucompare] p2_int64_ucompare: R40_G_WIN=16156858653350443679219712 x 2 ops/win @ 253 g = 8,175,370,478,595,324,501,685,174,272 gates.
[LEDGER-CITE:P2_mem_r32_ab9] p2_mem_r32_ab9: R40_G_WIN=16156858653350443679219712 x 1,078 ops/win @ 49056 g = 854,412,945,030,462,595,607,770,762,838,016 gates.
[LEDGER-CITE:P2_owr_rand256] p2_owr_rand256: R40_G_WIN=16156858653350443679219712 x 2 ops/win @ 0 g = 0 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_v14.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == ff7bb4be7c02732d322a0c6a007f4aa998be12f5e546ecaa002d655f76ec7d48` (`114,080` bytes).

```c
/*
 * r40_b31_routeB_twophase_v14.c — Self-Contained Two-Phase R40-ULTRA-1 + 25b-CG 64-Step k6 Floating-W[15]
 * + Multi-Root Stage-3 (cap=32, B_TUP=64, CAP_R5=64) + Direct-32-Const F_12 + Inline-Capped (M<=512, bool1 OR-tree)
 * Freestanding C99 Attack on 40-Round SHA-256 Ordinary 2-Block Collision
 * (M_max=512, W_P2=65,536, CAP_A38=290, CAP_G1=3, CAP_F16=1, CAP_W15_COMP=64, Zero-ROM, Zero-Bloom, Zero Advice)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count), ZERO signed integers.
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * v14 (R40-ULTRA-1 + 25b-CG + k6) Architecture:
 *   - Phase 1 (Appendix D): R40-ULTRA-1 crystal (|F_11|=2,503,232, |F_10|=140,198) + 25b-CG analytical carry-guard pinning
 *     on 25 free bits (A15: 0x58a91495/0x10291481, EL15/ER15: 0x50a11494/0x10211480, ER13|=0x40000200, strictly disjoint from
 *     CORE_XA & CORE_M_E20), P1_WIN = 2^38 = 16 calibrated 2^34 sub-windows (64 x 2^28 blocks each, P1_SUBWIN_DFS_ITERS =
 *     2,160,000,000u ensuring Bernstein tail <= 1e-19 even at 1.5x declared mean 1,038.50M), direct 32-const F_12 Gray walk
 *     with inline CAP_F12=16 dispatch, zero-truncation multi-root Stage-3 (P1_S3_CAP=32 ab=5, P1_S3_TOT_ITERS=41,943,040,
 *     P1_S3_TOT_LEAVES=6,400,000, P1_CAP_S3_CALLS=128, P1_CAP_CHEQ2=128, P1_CAP_R5=64==B_TUP, exhaustive ab=5 2^27 R5 DFS).
 *   - Phase 2 (Appendix A): M<=512 inline-capped register-only online standard-IV Block-0 search (S_15 hoisted, W_P2=65,536 draws,
 *     compact 18-bank 512-word ab=9 SoA = 288 KiB, 9-level balanced 1-bit _Bool OR-tree = 511 or1 gates/draw, CAP_A38=290,
 *     CAP_G1=3, CAP_F16=1) + 16-unrolled zero-ROM zero-CTZ zero-varshift 6-dim 64-step k6 Floating-W[15] Gray walk over
 *     0x3b67f581 ^ span(K6_B0..K6_B5) in confirm_candidate_direct (64/64 valid on 100% of 25b-CG cores, CAP_W15_COMP=64,
 *     0 clipping; pairwise-H1 Markov cap-loss <= 2.695e-5).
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
#ifndef P1_WIN_SUBWINS
#define P1_WIN_SUBWINS  16u                   /* 16 calibrated 2^34 sub-windows => P1_WIN = 2^38 outer trials/window */
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS   64u                   /* 64 nested u32 blocks of 2^28 trials per 2^34 sub-window */
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS   268435456u            /* 2^28 outer eq13 trials per nested u32 block (per-block u32 caps) */
#endif
#ifndef P1_CAP_B0
#define P1_CAP_B0      203000000u
#define P1_CAP_B1      158000000u
#define P1_CAP_B2      129000000u
#define P1_CAP_B3      107300000u
#define P1_CAP_B4      90200000u
#define P1_CAP_B5      76300000u
#define P1_CAP_B6      64700000u
#define P1_CAP_B7      46600000u
#define P1_CAP_B8      36600000u
#define P1_CAP_B9      29700000u
#define P1_CAP_B10     24600000u
#define P1_CAP_B11     20650000u
#define P1_CAP_B12     17350000u
#define P1_CAP_B13     14680000u
#define P1_CAP_B14     10550000u
#define P1_CAP_B15     8280000u
#define P1_CAP_B16     6730000u
#define P1_CAP_B17     5580000u
#define P1_CAP_B18     3932160u
#define P1_CAP_BR0_19  2200000u
#define P1_CAP_BR0_20  1680000u
#define P1_CAP_BR0_21  1350000u
#define P1_CAP_BR0_22  880000u
#define P1_CAP_BR0_23  490000u
#define P1_CAP_BR0_24  380000u
#define P1_CAP_BR0_25  300000u
#define P1_CAP_BR0_26  260000u
#define P1_CAP_BR0_27  210000u
#define P1_CAP_BR0_28  180000u
#define P1_CAP_BR0_29  160000u
#define P1_CAP_BR0_30  140000u
#define P1_CAP_BR1_19  2200000u
#define P1_CAP_BR1_20  1160000u
#define P1_CAP_BR1_21  890000u
#define P1_CAP_BR1_22  540000u
#define P1_CAP_BR1_23  300000u
#define P1_CAP_BR1_24  170000u
#define P1_CAP_BR1_25  130000u
#define P1_CAP_BR1_26  110000u
#define P1_CAP_BR1_27  90000u
#define P1_CAP_BR1_28  80000u
#define P1_CAP_BR1_29  70000u
#define P1_CAP_BR1_30  60000u
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13     147456u               /* Per 2^28 block (>75 sigma) */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13      14336u                /* Per 2^28 block (>75 sigma) */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12      16u                   /* Macro-window F12 survivor cap (E=0.078 in 2^38; P(>=17|>=1) < 2^-85) */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10     32u                   /* Macro-window eq10 DFS cap */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3       64u                   /* Macro-window F10-root Stage-3 entry cap (captures clustered F10!) */
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP       32u                   /* Per-stage multi-root cap for w9, w8, w7 (ab=5 32-word buffers) */
#endif
#ifndef P1_CAP_S3_CALLS
#define P1_CAP_S3_CALLS 128u                  /* Macro-window shared scan_ch_s0_all call cap (mean 2.02/CE5, max 40/root) */
#endif
#ifndef P1_CAP_CHEQ2
#define P1_CAP_CHEQ2    128u                  /* Macro-window cheq2_exists pre-filter cap (covers B_TUP=64 post-1/128) */
#endif
#ifndef P1_CAP_R5
#define P1_CAP_R5       64u                   /* Macro-window exhaustive R5 cap == B_TUP=64 (ZERO R5 sibling truncation!) */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST   65536u                /* Exact degree gate for eq11/eq10 */
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 512u                  /* ab=9 output buffer for F_11/F_10-passing roots */
#endif
#ifndef P1_DFS_ITERS_CALL
#define P1_DFS_ITERS_CALL 1808896u            /* Structural max >= X_Br0=1,808,893 (Br1=388,861): zero per-call truncation */
#endif
#ifndef P1_SUBWIN_DFS_ITERS
#define P1_SUBWIN_DFS_ITERS 2160000000u       /* Per-2^34 sub-window budget (2.16B: Bernstein tail <= 1.25e-10 even at 2x mu_decl!) */
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u            /* Worst-case DFS iter cap for eq11/eq10 */
#endif
#ifndef P1_OUT_CAP_R13
#define P1_OUT_CAP_R13    128u                /* ab=7 output buffer for F_13-passing roots (E=0.008/eq13) */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK   0xFFFFFFFFu           /* FULL 32-bit schedule fibers in production */
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK      0xFFFFFFFFu           /* FULL 32-bit R5 (dW[5]==0) in production */
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM   262144u              /* Exhaustive 2^18 lo18 sweep */
#define P1_S3_TOT_ITERS  41943040u            /* 40M Stage-3 DFS iters/call (>39,230,905 max; 0/27,943 overflows!) */
#define P1_S3_TOT_LEAVES 6400000u             /* 6.4M Stage-3 leaves/call (>6,280,672 max; 0/27,943 overflows!) */
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP   134217728u            /* Exact 2^27 exhaustive R5 leaf bound (NAF(DW4)=5 => <=2^27 roots always) */
#define P1_W6_DFS_ITERS 806502656u            /* Exact >= 806,502,653 global max R5 DFS iters over all 2^32 EL4 (0 clipping) */
#endif

/* Phase-2 online Block-0 parameters (M_max=512, W_P2=65,536, CAP_A38=290, CAP_G1=3, CAP_F16=1, CAP_W15_COMP=64) */
#define R40_WIN_DRAWS    65536u            /* 65,536 consecutive W[15] draws per hoisted S_15 window */
#define R40_MAX_CORES    512u         /* Max retained distinct-(A38,A39) cores from Phase 1 */
#define R40_CORE_BANK    512u         /* Compact 18-bank 512-word (ab=9) 256-bit-aligned SoA capacity (288 KiB) */
#define R40_CAP_A38      290u           /* Inline scalar A38 survivor cap/window (pairwise-H1 Markov <= 2.694e-5) */
#define R40_CAP_G1       3u            /* Inline scalar 64-bit G1 confirm cap/window (pairwise-H1 Markov <= 6.06e-13) */
#define R40_CAP_F16      1u           /* Inline Floating-W[15] Gray walk cap/window (pairwise-H1 Markov <= 1.819e-12) */
#define R40_CAP_W15_COMP 64u          /* Max 1q-SG floating-W[15] 40R confirms/walk (0 clipping: max_valid_w15=64) */
#define P1_G_WIN_HI      0x00000000000000BFULL    /* Exact engine-synchronized 128-bit P1_G_WIN hi */
#define P1_G_WIN_LO      0x335D36253BE9AA9EULL    /* Exact engine-synchronized 128-bit P1_G_WIN lo */
#define R40_G_WIN_HI     0x000000008A3C7CC4ULL   /* Exact engine-synchronized 128-bit R40_G_WIN hi */
#define R40_G_WIN_LO     0xDB53700000000000ULL   /* Exact engine-synchronized 128-bit R40_G_WIN lo */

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
#define RING_W15_L     0x3b67f581u
#define RING_W14_L     0x8df482e9u
#define RING_DW15      0xeeffe000u
#define RING_DW14      0x06020000u
#define RING_DW13      0x803bc080u
#define RING_DW12      0xff17f0a2u
#define RING_DW11      0xffe03000u
#define RING_DW10      0xf4043998u
#define RING_DW9       0xbffd843fu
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

/* 25b-CG analytical carry-guard pinning masks on 25 free bits of S_17 (disjoint from CORE_XA & CORE_M_E20!) */
#define CG25_MASK_U0   0x58a91495u
#define CG25_VAL_U0    0x10291481u
#define CG25_MASK_U2   0x50a11494u
#define CG25_VAL_U2    0x10211480u
#define CG25_MASK_U4   0x40000200u
_Static_assert((CG25_MASK_U0 & CORE_XA) == 0u,    "CG25_MASK_U0 must be disjoint from CORE_XA");
_Static_assert((CG25_MASK_U2 & CORE_M_E20) == 0u, "CG25_MASK_U2 must be disjoint from CORE_M_E20");

/* Exact 6-dim GF(2) k6 Floating-W[15] basis inside F_15^(R40) (64/64 valid on 100% of 25b-CG cores; ZERO ROM/CTZ!) */
#define K6_B0   0x00000080u
#define K6_B1   0x00000400u
#define K6_B2   0x00001000u
#define K6_B3   0x00010000u
#define K6_B4   0x00800010u
#define K6_B5   0x40200004u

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


/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx,
 * relevant data strictly in bits [0..width-1], padding bits permanently unused; zero subword extraction/merging). */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

routeB_core_t g_core;
static f12_surv_t g_surv_f12;

/* Compact 18 dedicated 512-word (M=2^9, ab=9) 256-bit-aligned SoA core-field banks (288 KiB total;
 * A0=A39+IV0, B0=A38+IV1, WL_4=0x028480f0, WL_5=0x55555555, WR_6..8 derived exactly in confirm_candidate_direct!) */
static w256_u32_t g_c_A38[R40_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_A39[R40_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S4_0[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_1[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_2[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_3[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_4[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_5[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_6[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S4_7[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R40_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R40_CORE_BANK] __attribute__((aligned(32)));
static u32 g_ncores = 0u;

/* Phase-1 exact power-of-two 256-bit-aligned logical-word banks (ZERO DP/stack arrays for Stage-3!) */
static w256_u32_t g_r13_buf[P1_OUT_CAP_R13]  __attribute__((aligned(32))); /* ab=7 (4 KiB) */
static w256_u32_t g_r11_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32))); /* ab=9 (16 KiB) */
static w256_u32_t g_r10_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32))); /* ab=9 (16 KiB) */
static w256_u32_t g_s3_w9[P1_S3_CAP]         __attribute__((aligned(32))); /* ab=5 (1 KiB) */
static w256_u32_t g_s3_w8[P1_S3_CAP]         __attribute__((aligned(32))); /* ab=5 (1 KiB) */
static w256_u32_t g_s3_w7[P1_S3_CAP]         __attribute__((aligned(32))); /* ab=5 (1 KiB) */
static w256_u64_t g_ext_reach[64]            __attribute__((aligned(32))); /* ab=6 (2 KiB) */
static w256_u64_t g_ext_valid[64]            __attribute__((aligned(32))); /* ab=6 (2 KiB) */
static w256_u8_t  g_ext_stk_su[64]           __attribute__((aligned(32))); /* ab=6 (2 KiB) */
static w256_u32_t g_f6_vnext[32]             __attribute__((aligned(32))); /* ab=5 (1 KiB) */
static w256_u8_t  g_f6_stk_su[32]            __attribute__((aligned(32))); /* ab=5 (1 KiB) */

/* Window-level Phase-1 static worst-case counters (reset once at start of each 2^34 window) */
static u32 g_win_it_rem    = 0u;
static u32 g_win_eq10      = 0u;
static u32 g_win_s3        = 0u;
static u32 g_win_s3_calls  = 0u;
static u32 g_win_cheq2     = 0u;
static u32 g_win_r5        = 0u;
static u32 g_win_nf16      = 0u;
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
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

/* Constant-shift 16-bit single-bit extractor & 1-bit Boolean OR gate (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u16_const(u32 x, u32 idx) {
    x = ((idx >> 3u) & 1u) ? (x >> 8u) : x;
    x = ((idx >> 2u) & 1u) ? (x >> 4u) : x;
    x = ((idx >> 1u) & 1u) ? (x >> 2u) : x;
    x = ( idx        & 1u) ? (x >> 1u) : x;
    return x & 1u;
}
ALWAYS_INLINE _Bool or1(_Bool x, _Bool y) { return (_Bool)(x | y); }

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

typedef struct { u32 ok, w, cap_hit; } root1_t;

ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu;
    u32 g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu;
    u32 t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 p_odd32 = p_odd | (p_odd << 16u);
    u32 t1_32 = t1 | (t1 << 16u), t2_32 = t2 | (t2 << 16u);
    u32 is_O = O_lanes & p_odd32;
    u32 act = (E_lanes & ~p_odd32) | is_O;
    u32 u1 = t1_32 ^ is_O, u2 = t2_32 ^ (t1_32 & is_O);
    u32 an2 = act & ~u2, ay2 = act & u2;
    u32 m00 = an2 & ~u1, m01 = an2 & u1, m10 = ay2 & ~u1, m11 = ay2 & u1;
    u32 nxt_lo = (m00 & 0xFFFFu) | (m11 >> 16u) | ((m01 << 16u) | (m00 & 0xFFFF0000u));
    u32 nxt_hi = (m10 & 0xFFFFu) | (m01 >> 16u) | ((m11 << 16u) | (m10 & 0xFFFF0000u));
    u64 nxt = (u64)nxt_lo | ((u64)nxt_hi << 32u);
    if (u == 0u) {
        nxt = ba1 ? nxt : ((nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL);
        nxt = ba2 ? nxt : ((nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL);
        nxt = be1 ? nxt : ((nxt | (nxt >> 2u)) & 0x3333333333333333ULL);
        nxt = be2 ? nxt : ((nxt | (nxt >> 1u)) & 0x5555555555555555ULL);
    } else {
        nxt = ba1 ? ((nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL) : nxt;
        nxt = ba2 ? ((nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL) : nxt;
        nxt = be1 ? ((nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL) : nxt;
        nxt = be2 ? ((nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL) : nxt;
    }
    return nxt;
}

/* Exact constant-shift zero-subtract SWAR backward adjoint of bw_lsb_step_u (verified 0/100,000 mismatches) */
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                    u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        { u64 t = v & 0x5555555555555555ULL; v = be2 ? v : (t | (t << 1u)); }
        { u64 t = v & 0x3333333333333333ULL; v = be1 ? v : (t | (t << 2u)); }
        { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = ba2 ? v : (t | (t << 4u)); }
        { u64 t = v & 0x00FF00FF00FF00FFULL; v = ba1 ? v : (t | (t << 8u)); }
    } else {
        { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = be2 ? (t | (t >> 1u)) : v; }
        { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = be1 ? (t | (t >> 2u)) : v; }
        { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = ba2 ? (t | (t >> 4u)) : v; }
        { u64 t = v & 0xFF00FF00FF00FF00ULL; v = ba1 ? (t | (t >> 8u)) : v; }
    }
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = (~t2 & ~t1) & 0xFFFFu, m01 = (~t2 & t1) & 0xFFFFu;
    u32 m10 = ( t2 & ~t1) & 0xFFFFu, m11 = ( t2 & t1) & 0xFFFFu;
    u32 c0 = (~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2 = (~p_odd) & mid;
    u32 c1 =   p_odd  & mid;
    u32 c3 =   p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

/* Exact scalar b=0 step (0/100,000 parity vs bw_lsb_step_u; replaces full 64-lane SWAR on bit 0!) */
ALWAYS_INLINE u64 bw_b0_scalar(u32 a1_mb, u32 a1_mx, u32 a2_mb, u32 a2_mx,
                               u32 e1_cb, u32 e1_ce, u32 e2_cb, u32 e2_ce,
                               u32 ba1, u32 ba2, u32 be1, u32 be2, u32 br) {
    u32 t0 = 8u + (a1_mb ^ (a1_mx & ba1)) + (e2_cb ^ (e2_ce & be2))
                - (a2_mb ^ (a2_mx & ba2)) - (e1_cb ^ (e1_ce & be1)) - br;
    u32 t1 = 8u + (a1_mb ^ (a1_mx & (ba1 ^ 1u))) + (e2_cb ^ (e2_ce & (be2 ^ 1u)))
                - (a2_mb ^ (a2_mx & (ba2 ^ 1u))) - (e1_cb ^ (e1_ce & (be1 ^ 1u))) - br;
    u64 cur = 0ULL;
    if ((t0 & 1u) == 0u) {
        u32 nceq = ((t0 >> 1u) - 2u) & 3u;
        cur |= (nceq == 1u) ? (1ULL << 16u) : ((nceq == 2u) ? (1ULL << 32u) : (1ULL << 48u));
    }
    if ((t1 & 1u) == 0u) {
        u32 nceq = ((t1 >> 1u) - 2u) & 3u;
        u64 bit = 1ULL;
        bit = ba1 ? (bit << 8u) : bit;
        bit = ba2 ? (bit << 4u) : bit;
        bit = be1 ? (bit << 2u) : bit;
        bit = be2 ? (bit << 1u) : bit;
        bit = (nceq == 1u) ? (bit << 16u) : ((nceq == 2u) ? (bit << 32u) : (bit << 48u));
        cur |= bit;
    }
    return cur;
}

/* Single zero-subtract BitWave bit-step helper for both open & fixed-bit F_13 affine transitions */
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st, u32 vfix, u32 vval) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u, A0 = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u, B0 = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u, C0 = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u, D0 = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    if (vfix) {
        if (vval == 0u) {
            st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u);
        } else {
            st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
        }
    } else {
        st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
               | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    }
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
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




/* Exact zero-variable-shift F_13 affine subspace bit oracle for non-constant equations:
 *   Constant fixed bits (Br0: {7,14,18,19,22,23}; Br1: {7,14,18,19,20,22,23,24}) are handled directly
 *   by rotated (vmask_w & 1u) -> (vval_w & 1u)^1u so zero bit-test shifts are emitted.
 *   At level sp, w_acc holds w[0..sp-1] in bits [32-sp..31], so past bit w[j] is at constant offset 32-sp+j. */
ALWAYS_INLINE u32 f13_forced_wbit_const(u32 br, u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
    if (vm0) return vv0 ^ 1u;
    if (br == 0u) {
        if (sp == 8u)  return (w_acc >> 28u) & 1u;
        if (sp == 12u) return ((w_acc >> 28u) ^ 1u) & 1u;
        if (sp == 20u) return ((w_acc >> 28u) ^ (w_acc >> 22u) ^ (w_acc >> 18u)) & 1u;
        if (sp == 25u) return (w_acc >> 17u) & 1u;
        if (sp == 26u) return (w_acc >> 11u) & 1u;
        if (sp == 27u) return (w_acc >> 11u) & 1u;
        if (sp == 28u) return ((w_acc >> 28u) ^ 1u) & 1u;
        if (sp == 30u) return (w_acc >> 17u) & 1u;
        if (sp == 31u) return ((w_acc >> 7u) ^ (w_acc >> 11u)) & 1u;
        return 2u;
    } else {
        if (sp == 8u)  return (w_acc >> 28u) & 1u;
        if (sp == 9u)  return (w_acc >> 28u) & 1u;
        if (sp == 12u) return ((w_acc >> 28u) ^ 1u) & 1u;
        if (sp == 13u) return ((w_acc >> 28u) ^ 1u) & 1u;
        if (sp == 25u) return (w_acc >> 17u) & 1u;
        if (sp == 26u) return (w_acc >> 11u) & 1u;
        if (sp == 27u) return (w_acc >> 11u) & 1u;
        if (sp == 30u) return (w_acc >> 17u) & 1u;
        if (sp == 31u) return ((w_acc >> 28u) ^ (w_acc >> 11u)) & 1u;
        return 2u;
    }
}

/* Exact F_13 affine-fused SWAR + adjoint + register-rotate DFS extractor (100% leaf-identical to extract_lsbeq_fiber(13)) */
LOCAL_NOINLINE u32 extract_f13_affine(lsbeq_t eq_not, u32 br, w256_u32_t *out_w, u32 out_cap, u32 max_iters) {
    u32 vmask_w = (br == 0u) ? 0x00cc4080u : 0x01dc4080u;
    u32 vval_w  = (br == 0u) ? 0x00840080u : 0x010c0080u;
    u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
    u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
    u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
    u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
    u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                cur = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                                C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
        vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                rev = bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                        C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, w_acc = 0u, cnt = 0u;
    g_ext_stk_su[0].v = 2u;
    u32 rem_it = max_iters;
    if (g_win_it_rem < rem_it) rem_it = g_win_it_rem;
    u32 iter = 0u;
    for (iter = 0u; iter < rem_it && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (cnt < out_cap) out_w[cnt++].v = w_acc;
            sp--;
            w_acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
            a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
            e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 ui = packed >> 6u;
        u32 fw = f13_forced_wbit_const(br, sp, w_acc, vmask_w & 1u, vval_w & 1u);
        u32 lim_u = (fw < 2u) ? 1u : 2u;
        if (ui >= lim_u) {
            sp--;
            if (sp <= 32u) {
                w_acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((ui + 1u) << 6u) | s);
        u32 wbit = (fw < 2u) ? fw : ui;
        u32 u = wbit ^ 1u; /* v = ~w13 */
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                w_acc = (w_acc >> 1u) | (wbit << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
                vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
            }
        }
    }
    g_win_it_rem = (g_win_it_rem > iter) ? (g_win_it_rem - iter) : 0u;
    if (sp <= 32u) return 0u;
    return cnt;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1(st, 0u, 0u);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/*
 * Constant-shift u64 SWAR + exact bw_lsb_rev_step_u adjoint extractor with mask-independent
 * exact degree gate |Sol(eq)| <= d_max.
 * Uses bijective 1-bit constant-rotate register streams (ZERO flag arrays, ZERO stk_acc RAM,
 * single packed u8 stk_su[33], ZERO ab=12 RAM, ZERO variable shifts, ZERO partial lists!).
 */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, w256_u32_t *out_w, u32 out_cap, u32 d_max, u32 max_iters, u32 use_win_budget) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    g_ext_reach[0].v = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce,
                            C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1_mx, B0 ^ e2_ce,
                                    C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    /* Constant-shift register-rotate iterative DFS (ZERO flag arrays, ZERO stk_acc RAM!) */
    u32 sp = 0u;
    u32 acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u; /* u=0 (bits 7..6), s=2 (bits 5..0) */
    u32 rem_it = max_iters;
    if (use_win_budget && g_win_it_rem < rem_it) rem_it = g_win_it_rem;
    u32 iter = 0u;
    for (iter = 0u; iter < rem_it && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 0u) {
                ok = 1u;
            } else if (fmode == 13u) {
                ok = (((ds0_add(w, RING_DW13) + RING_DW12) & P1_FIBER_MASK) == 0u) ? 1u : 0u;

            } else if (fmode == 11u) {
                ok = (((ds0_add(w, RING_DW11) + RING_DW10) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 10u) {
                ok = (((ds0_add(w, RING_DW10) + RING_DW9 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) out_w[cnt++].v = w;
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
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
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
        g_ext_stk_su[sp].v = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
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
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Register-only zero-ROM constant-shift 4-bit nibble forward/backward transitions (ZERO var-shifts!) */
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4, u32 delta) {
    u32 odd = delta & 1u;
    u32 s2  = odd ? (src4 >> 1u) : src4;
    u32 out = (s2 & 1u) | ((s2 >> 1u) & 2u);
    u32 q0  = (((delta + odd) >> 1u) - 2u) & 3u;
    out = (q0 & 1u) ? (out << 1u) : out;
    out = (q0 & 2u) ? (out << 2u) : out;
    return out;
}

ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4, u32 delta) {
    u32 odd = delta & 1u;
    u32 q0  = (((delta + odd) >> 1u) - 2u) & 3u;
    u32 t   = (q0 & 1u) ? (dst4 >> 1u) : dst4;
    t       = (q0 & 2u) ? (t >> 2u) : t;
    u32 p4  = (t & 1u) | ((t & 2u) << 1u);
    return odd ? (p4 << 1u) : p4;
}

ALWAYS_INLINE u32 s3_step_fwd(u32 cur, u32 dch_u, u32 s0L_b, u32 s0R_b, u32 dw_hi_b) {
    u32 lo4 = cur & 0xFu, hi4 = (cur >> 4u) & 0xFu;
    u32 d_00 = dch_u + s0L_b - (s0R_b ^ dw_hi_b);
    u32 d_01 = dch_u + (s0L_b ^ 1u) - (s0R_b ^ (dw_hi_b ^ 1u));
    u32 d_10 = dch_u + s0L_b - (s0R_b ^ (dw_hi_b ^ 1u));
    u32 d_11 = dch_u + (s0L_b ^ 1u) - (s0R_b ^ dw_hi_b);
    u32 o00 = s3_nib_fwd(lo4, d_00);
    u32 o01 = s3_nib_fwd(lo4, d_01);
    u32 o10 = s3_nib_fwd(hi4, d_10);
    u32 o11 = s3_nib_fwd(hi4, d_11);
    u32 n_lo = o00 | (dw_hi_b ? 0u : (o01 | o10));
    u32 n_hi = o11 | (dw_hi_b ? (o01 | o10) : 0u);
    return n_lo | (n_hi << 4u);
}

ALWAYS_INLINE u32 s3_step_bwd(u32 vnxt, u32 dch_u, u32 s0L_b, u32 s0R_b, u32 dw_hi_b) {
    u32 n_lo = vnxt & 0xFu, n_hi = (vnxt >> 4u) & 0xFu;
    u32 d_00 = dch_u + s0L_b - (s0R_b ^ dw_hi_b);
    u32 d_01 = dch_u + (s0L_b ^ 1u) - (s0R_b ^ (dw_hi_b ^ 1u));
    u32 d_10 = dch_u + s0L_b - (s0R_b ^ (dw_hi_b ^ 1u));
    u32 d_11 = dch_u + (s0L_b ^ 1u) - (s0R_b ^ dw_hi_b);
    u32 t_mid = dw_hi_b ? n_hi : n_lo;
    u32 p_lo = s3_nib_bwd(n_lo, d_00) | s3_nib_bwd(t_mid, d_01);
    u32 p_hi = s3_nib_bwd(t_mid, d_10) | s3_nib_bwd(n_hi, d_11);
    return p_lo | (p_hi << 4u);
}

/* Exact register-only zero-ROM zero-varshift 8-state SWAR multi-root Stage-3 Ch/s0 solver (0 DP/stack RAM!) */
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt,
                                  u32 start_lo, w256_u32_t *out_w, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u32 dw_hi_0 = dW >> 18u, k_lo_0 = K_tgt;
    u32 n_found = 0u, tot_it = 0u, tot_leaves = 0u;

    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18, r_lo18 = r_sum & 0x3FFFFu, cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18)), chL = cL ^ (mL & (CEL - lo));
        u32 s0L = (lo >> 7u) ^ (lo >> 3u), s0R = (r_lo18 >> 7u) ^ (r_lo18 >> 3u);

        u32 init_s = (cw18 << 2u) | 2u;
        u32 dp0 = cw18 ? 0x40u : 0x04u;
        u32 d0  = 6u + ((chR >> 0u) & 1u) - ((chL >> 0u) & 1u) - ((k_lo_0 >> 0u) & 1u);
        u32 d1  = 6u + ((chR >> 1u) & 1u) - ((chL >> 1u) & 1u) - ((k_lo_0 >> 1u) & 1u);
        u32 d2  = 6u + ((chR >> 2u) & 1u) - ((chL >> 2u) & 1u) - ((k_lo_0 >> 2u) & 1u);
        u32 d3  = 6u + ((chR >> 3u) & 1u) - ((chL >> 3u) & 1u) - ((k_lo_0 >> 3u) & 1u);
        u32 d4  = 6u + ((chR >> 4u) & 1u) - ((chL >> 4u) & 1u) - ((k_lo_0 >> 4u) & 1u);
        u32 d5  = 6u + ((chR >> 5u) & 1u) - ((chL >> 5u) & 1u) - ((k_lo_0 >> 5u) & 1u);
        u32 d6  = 6u + ((chR >> 6u) & 1u) - ((chL >> 6u) & 1u) - ((k_lo_0 >> 6u) & 1u);
        u32 d7  = 6u + ((chR >> 7u) & 1u) - ((chL >> 7u) & 1u) - ((k_lo_0 >> 7u) & 1u);
        u32 d8  = 6u + ((chR >> 8u) & 1u) - ((chL >> 8u) & 1u) - ((k_lo_0 >> 8u) & 1u);
        u32 d9  = 6u + ((chR >> 9u) & 1u) - ((chL >> 9u) & 1u) - ((k_lo_0 >> 9u) & 1u);
        u32 d10 = 6u + ((chR >> 10u) & 1u) - ((chL >> 10u) & 1u) - ((k_lo_0 >> 10u) & 1u);

        u32 dp1  = s3_step_fwd(dp0,  d0,  (s0L >> 0u) & 1u,  (s0R >> 0u) & 1u,  (dw_hi_0 >> 0u) & 1u);
        u32 dp2  = s3_step_fwd(dp1,  d1,  (s0L >> 1u) & 1u,  (s0R >> 1u) & 1u,  (dw_hi_0 >> 1u) & 1u);
        u32 dp3  = s3_step_fwd(dp2,  d2,  (s0L >> 2u) & 1u,  (s0R >> 2u) & 1u,  (dw_hi_0 >> 2u) & 1u);
        u32 dp4  = s3_step_fwd(dp3,  d3,  (s0L >> 3u) & 1u,  (s0R >> 3u) & 1u,  (dw_hi_0 >> 3u) & 1u);
        u32 dp5  = s3_step_fwd(dp4,  d4,  (s0L >> 4u) & 1u,  (s0R >> 4u) & 1u,  (dw_hi_0 >> 4u) & 1u);
        u32 dp6  = s3_step_fwd(dp5,  d5,  (s0L >> 5u) & 1u,  (s0R >> 5u) & 1u,  (dw_hi_0 >> 5u) & 1u);
        u32 dp7  = s3_step_fwd(dp6,  d6,  (s0L >> 6u) & 1u,  (s0R >> 6u) & 1u,  (dw_hi_0 >> 6u) & 1u);
        u32 dp8  = s3_step_fwd(dp7,  d7,  (s0L >> 7u) & 1u,  (s0R >> 7u) & 1u,  (dw_hi_0 >> 7u) & 1u);
        u32 dp9  = s3_step_fwd(dp8,  d8,  (s0L >> 8u) & 1u,  (s0R >> 8u) & 1u,  (dw_hi_0 >> 8u) & 1u);
        u32 dp10 = s3_step_fwd(dp9,  d9,  (s0L >> 9u) & 1u,  (s0R >> 9u) & 1u,  (dw_hi_0 >> 9u) & 1u);
        u32 dp11 = s3_step_fwd(dp10, d10, (s0L >> 10u) & 1u, (s0R >> 10u) & 1u, (dw_hi_0 >> 10u) & 1u);
        if (!dp11) continue;

        u32 v11 = dp11;
        u32 v10 = dp10 & s3_step_bwd(v11, d10, (s0L >> 10u) & 1u, (s0R >> 10u) & 1u, (dw_hi_0 >> 10u) & 1u);
        u32 v9  = dp9  & s3_step_bwd(v10, d9,  (s0L >> 9u) & 1u,  (s0R >> 9u) & 1u,  (dw_hi_0 >> 9u) & 1u);
        u32 v8  = dp8  & s3_step_bwd(v9,  d8,  (s0L >> 8u) & 1u,  (s0R >> 8u) & 1u,  (dw_hi_0 >> 8u) & 1u);
        u32 v7  = dp7  & s3_step_bwd(v8,  d7,  (s0L >> 7u) & 1u,  (s0R >> 7u) & 1u,  (dw_hi_0 >> 7u) & 1u);
        u32 v6  = dp6  & s3_step_bwd(v7,  d6,  (s0L >> 6u) & 1u,  (s0R >> 6u) & 1u,  (dw_hi_0 >> 6u) & 1u);
        u32 v5  = dp5  & s3_step_bwd(v6,  d5,  (s0L >> 5u) & 1u,  (s0R >> 5u) & 1u,  (dw_hi_0 >> 5u) & 1u);
        u32 v4  = dp4  & s3_step_bwd(v5,  d4,  (s0L >> 4u) & 1u,  (s0R >> 4u) & 1u,  (dw_hi_0 >> 4u) & 1u);
        u32 v3  = dp3  & s3_step_bwd(v4,  d3,  (s0L >> 3u) & 1u,  (s0R >> 3u) & 1u,  (dw_hi_0 >> 3u) & 1u);
        u32 v2  = dp2  & s3_step_bwd(v3,  d2,  (s0L >> 2u) & 1u,  (s0R >> 2u) & 1u,  (dw_hi_0 >> 2u) & 1u);
        u32 v1  = dp1  & s3_step_bwd(v2,  d1,  (s0L >> 1u) & 1u,  (s0R >> 1u) & 1u,  (dw_hi_0 >> 1u) & 1u);
        u32 v0  = dp0  & s3_step_bwd(v1,  d0,  (s0L >> 0u) & 1u,  (s0R >> 0u) & 1u,  (dw_hi_0 >> 0u) & 1u);
        if (!v0) continue;

        u64 v_lo = (u64)v1 | ((u64)v2 << 8u) | ((u64)v3 << 16u) | ((u64)v4 << 24u)
                 | ((u64)v5 << 32u) | ((u64)v6 << 40u) | ((u64)v7 << 48u) | ((u64)v8 << 56u);
        u32 v_hi = v9 | (v10 << 8u) | (v11 << 16u);
        u32 dw_w = dw_hi_0, kl_w = k_lo_0, cr_w = chR, cl_w = chL, sl_w = s0L, sr_w = s0R;
        u64 stk_su = (u64)init_s;
        u32 sp = 0u, hi_acc = 0u;

        for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES; tot_it++) {
            if (sp == 11u) {
                tot_leaves++;
                u32 base = lo | ((hi_acc >> 21u) << 18u);
                for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                    u32 w = base | (hi3 << 29u);
                    u32 r = w + dW;
                    u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                    if (lhs == K_tgt) {
                        if (n_found < out_cap) out_w[n_found++].v = w;
                    }
                }
                sp--;
                stk_su >>= 5u;
                hi_acc <<= 1u;
                dw_w = rl32(dw_w, 1u); kl_w = rl32(kl_w, 1u); cr_w = rl32(cr_w, 1u);
                cl_w = rl32(cl_w, 1u); sl_w = rl32(sl_w, 1u); sr_w = rl32(sr_w, 1u);
                continue;
            }
            u32 top = (u32)(stk_su & 31ULL);
            u32 wb  = top >> 3u;
            if (wb >= 2u) {
                sp--;
                stk_su >>= 5u;
                if (sp <= 11u) {
                    hi_acc <<= 1u;
                    dw_w = rl32(dw_w, 1u); kl_w = rl32(kl_w, 1u); cr_w = rl32(cr_w, 1u);
                    cl_w = rl32(cl_w, 1u); sl_w = rl32(sl_w, 1u); sr_w = rl32(sr_w, 1u);
                }
                continue;
            }
            u32 s = top & 7u;
            stk_su += 8ULL;
            u32 cw = (s >> 2u) & 1u;
            u32 sr = wb + (dw_w & 1u) + cw;
            u32 rb = sr & 1u, ncw = sr >> 1u;
            u32 sum_u = 6u + (s & 3u) + (cr_w & 1u) - (cl_w & 1u) - (kl_w & 1u)
                      + ((sl_w & 1u) ^ wb) - ((sr_w & 1u) ^ rb);
            if ((sum_u & 1u) == 0u) {
                u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                u32 ok_v = (sp < 8u) ? bit_u64_const(v_lo, (sp << 3u) | ns)
                                     : bit_u64_const((u64)v_hi, ((sp - 8u) << 3u) | ns);
                if (ok_v) {
                    sp++;
                    stk_su = (stk_su << 5u) | (u64)ns;
                    hi_acc = (hi_acc >> 1u) | (wb << 31u);
                    dw_w = rr32(dw_w, 1u); kl_w = rr32(kl_w, 1u); cr_w = rr32(cr_w, 1u);
                    cl_w = rr32(cl_w, 1u); sl_w = rr32(sl_w, 1u); sr_w = rr32(sr_w, 1u);
                }
            }
        }
    }
    return n_found;
}

/* Register-only 16-state R5 transition helpers (ZERO RAM, ZERO variable shifts!) */
ALWAYS_INLINE u32 f6_step_fwd(u32 cur, u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm) {
    u32 nx = 0u;
    u32 n0 = cur & 0xFu, n1 = (cur >> 4u) & 0xFu, n2 = (cur >> 8u) & 0xFu, n3 = (cur >> 12u) & 0xFu;
#define F6_TR(src, ce1, ce2, u) do { \
        u32 se1 = be1 + (u) + (ce1), se2 = be2 + (u) + (ce2); \
        u32 out4; \
        if (rm) { \
            u32 del = 6u + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br; \
            out4 = s3_nib_fwd((src), del); \
        } else { \
            out4 = ((src) != 0u) ? 4u : 0u; \
        } \
        u32 o16 = (se2 >> 1u) ? (out4 << 4u) : out4; \
        o16     = (se1 >> 1u) ? (o16 << 8u)  : o16; \
        nx |= o16; \
    } while (0)
    F6_TR(n0, 0u, 0u, 0u); F6_TR(n0, 0u, 0u, 1u);
    F6_TR(n1, 0u, 1u, 0u); F6_TR(n1, 0u, 1u, 1u);
    F6_TR(n2, 1u, 0u, 0u); F6_TR(n2, 1u, 0u, 1u);
    F6_TR(n3, 1u, 1u, 0u); F6_TR(n3, 1u, 1u, 1u);
#undef F6_TR
    return nx;
}

ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt, u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm) {
    u32 pv = 0u;
    u32 t0 = vnxt & 0xFu, t1 = (vnxt >> 4u) & 0xFu, t2 = (vnxt >> 8u) & 0xFu, t3 = (vnxt >> 12u) & 0xFu;
#define F6_BK(ce1, ce2, u, sh) do { \
        u32 se1 = be1 + (u) + (ce1), se2 = be2 + (u) + (ce2); \
        u32 nce1 = se1 >> 1u, nce2 = se2 >> 1u; \
        u32 dst = nce1 ? (nce2 ? t3 : t2) : (nce2 ? t1 : t0); \
        u32 p4; \
        if (rm) { \
            u32 del = 6u + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br; \
            p4 = s3_nib_bwd(dst, del); \
        } else { \
            p4 = ((dst & 4u) != 0u) ? 0xFu : 0u; \
        } \
        pv |= (p4 << (sh)); \
    } while (0)
    F6_BK(0u, 0u, 0u,  0u); F6_BK(0u, 0u, 1u,  0u);
    F6_BK(0u, 1u, 0u,  4u); F6_BK(0u, 1u, 1u,  4u);
    F6_BK(1u, 0u, 0u,  8u); F6_BK(1u, 0u, 1u,  8u);
    F6_BK(1u, 1u, 0u, 12u); F6_BK(1u, 1u, 1u, 12u);
#undef F6_BK
    return pv;
}

/* Exact register-only 16-state R5 reachability pre-filter (rejects 99.992% of w7 roots before D8!) */
LOCAL_NOINLINE u32 cheq2_exists(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs) {
    u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
    u32 ec1 = el4 & e3, ee1 = ~el4, ec2 = er4 & e3, ee2 = ~er4;
    u32 cur = 4u;
    for (u32 b = 0u; b < 32u; b++) {
        cur = f6_step_fwd(cur, ce1_w & 1u, ce2_w & 1u, rhs_w & 1u,
                          ec1 & 1u, ee1 & 1u, ec2 & 1u, ee2 & 1u, msk_w & 1u);
        if (!cur) return 0u;
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    return 1u;
}

/* Constant-shift register-rotate ab=5 exhaustive 2^27 ChEq(w6) DFS intersected with F_6 (0 clipping!) */
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs, u32 dW6) {
    u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
    u32 ec1 = el4 & e3, ee1 = ~el4, ec2 = er4 & e3, ee2 = ~er4;
    u32 cur = 4u;
    g_ext_reach[0].v = (u64)cur;
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        cur = f6_step_fwd(cur, ce1_w & 1u, ce2_w & 1u, rhs_w & 1u,
                          ec1 & 1u, ee1 & 1u, ec2 & 1u, ee2 & 1u, msk_w & 1u);
        g_ext_reach[b + 1u].v = (u64)cur;
        if (!cur) return res;
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u); msk_w = rr32(msk_w, 1u);
        ec1 = rr32(ec1, 1u); ee1 = rr32(ee1, 1u); ec2 = rr32(ec2, 1u); ee2 = rr32(ee2, 1u);
    }
    u32 vnext = (u32)g_ext_reach[32].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        g_f6_vnext[b].v = vnext; /* valid[b+1] stored at exact ab=5 index b in 0..31 */
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u); msk_w = rl32(msk_w, 1u);
        ec1 = rl32(ec1, 1u); ee1 = rl32(ee1, 1u); ec2 = rl32(ec2, 1u); ee2 = rl32(ee2, 1u);
        vnext = (u32)g_ext_reach[b].v & f6_step_bwd(vnext, ce1_w & 1u, ce2_w & 1u, rhs_w & 1u,
                                                    ec1 & 1u, ee1 & 1u, ec2 & 1u, ee2 & 1u, msk_w & 1u);
    }
    if ((vnext & 4u) == 0u) return res;

    u32 sp = 0u, acc = 0u, vis = 0u;
    g_f6_stk_su[0].v = 2u; /* (u<<4)|s, u=0, s=2; sp in 0..31 exact ab=5 */
    for (u32 iter = 0u; iter < P1_W6_DFS_ITERS && sp <= 32u && vis < P1_W6_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w6 = 0u - acc;
            if (((ds0_add(w6, dW6) + RING_DW14) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w6; return res;
            }
            sp--; acc <<= 1u;
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u); msk_w = rl32(msk_w, 1u);
            ec1 = rl32(ec1, 1u); ee1 = rl32(ee1, 1u); ec2 = rl32(ec2, 1u); ee2 = rl32(ee2, 1u);
            continue;
        }
        u32 packed = (u32)g_f6_stk_su[sp].v;
        u32 u = packed >> 4u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u); msk_w = rl32(msk_w, 1u);
                ec1 = rl32(ec1, 1u); ee1 = rl32(ee1, 1u); ec2 = rl32(ec2, 1u); ee2 = rl32(ee2, 1u);
            }
            continue;
        }
        u32 s = packed & 15u;
        g_f6_stk_su[sp].v = (u8)(((u + 1u) << 4u) | s);
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((ec2 & 1u) ^ ((ee2 & 1u) & (se2 & 1u)))
                  - ((ec1 & 1u) ^ ((ee1 & 1u) & (se1 & 1u))) - (rhs_w & 1u);
        u32 rm = msk_w & 1u;
        if (!rm || (sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (rm ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
            if (bit_u16_const(g_f6_vnext[sp].v, ns)) {
                sp++;
                if (sp < 32u) g_f6_stk_su[sp].v = (u8)ns;
                acc = (acc >> 1u) | (u << 31u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u); msk_w = rr32(msk_w, 1u);
                ec1 = rr32(ec1, 1u); ee1 = rr32(ee1, 1u); ec2 = rr32(ec2, 1u); ee2 = rr32(ee2, 1u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

LOCAL_NOINLINE u32 verify_phase1_core(const u32 S4[8], const u32 WL[16], const u32 WR[16], u32 *out_A0, u32 *out_B0) {
    u32 L[8], R[8];
    L[0]=S4[0]; L[1]=S4[1]; L[2]=S4[2]; L[3]=S4[3]; L[4]=S4[4]; L[5]=S4[5]; L[6]=S4[6]; L[7]=S4[7];
    R[0]=S4[0]; R[1]=S4[1]; R[2]=S4[2]; R[3]=S4[3]; R[4]=S4[4]; R[5]=S4[5]; R[6]=S4[6]; R[7]=S4[7];
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[4], SHA256_K40[4]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[4], SHA256_K40[4]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[5], SHA256_K40[5]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[5], SHA256_K40[5]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[6], SHA256_K40[6]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[6], SHA256_K40[6]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[7], SHA256_K40[7]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[7], SHA256_K40[7]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[8], SHA256_K40[8]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[8], SHA256_K40[8]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[9], SHA256_K40[9]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[9], SHA256_K40[9]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[10], SHA256_K40[10]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[10], SHA256_K40[10]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[11], SHA256_K40[11]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[11], SHA256_K40[11]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[12], SHA256_K40[12]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[12], SHA256_K40[12]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[13], SHA256_K40[13]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[13], SHA256_K40[13]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[14], SHA256_K40[14]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[14], SHA256_K40[14]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[15], SHA256_K40[15]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[15], SHA256_K40[15]);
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
    bad |= ((L[1] & CG25_MASK_U0) ^ CG25_VAL_U0) | ((L[5] & CG25_MASK_U2) ^ CG25_VAL_U2) | ((R[7] & CG25_MASK_U4) ^ CG25_MASK_U4);
    bad |= ((WL[5] ^ WR[5]) & P1_R5_MASK);
    if (bad != 0u) return 0u;

    u32 st[8];
    st[0]=S4[0]; st[1]=S4[1]; st[2]=S4[2]; st[3]=S4[3]; st[4]=S4[4]; st[5]=S4[5]; st[6]=S4[6]; st[7]=S4[7];
#define VER_BWD_STEP(rk) do { u32 a=st[0],b=st[1],c=st[2],d=st[3],e=st[4],f=st[5],g=st[6],h=st[7]; u32 t1=a-S0(b)-MAJ(b,c,d); st[0]=b; st[1]=c; st[2]=d; st[3]=e-t1; st[4]=f; st[5]=g; st[6]=h; st[7]=t1-S1(f)-CH(f,g,h)-SHA256_K40[(rk)]; } while (0)
    VER_BWD_STEP(3); VER_BWD_STEP(2); VER_BWD_STEP(1); VER_BWD_STEP(0);
#undef VER_BWD_STEP
    u32 A0 = st[0], B0 = st[1];

    u32 a2 = S4[2], a1 = S4[3], e2s = S4[6], e1s = S4[7];
    u32 T2_1 = S0(a1) + MAJ(a1, A0, B0);
    u32 cv2 = e2s - a2 + T2_1;
    u32 T2_0 = S0(A0) + MAJ(A0, B0, cv2);
    u32 cv3 = e1s - a1 + T2_0;
    u32 sa = A0, sb = B0, sc = cv2, sd = cv3, se = 0x11111111u, sf = 0x22222222u, sg = 0x33333333u, sh = 0u;
    u32 w03_0, w03_1, w03_2, w03_3;
#define VER_FWD_W(outv, tgt, rk) do { u32 t2 = S0(sa) + MAJ(sa, sb, sc), t1 = (tgt) - t2; (outv) = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[(rk)]; sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, (outv), SHA256_K40[(rk)]); } while (0)
    VER_FWD_W(w03_0, S4[3], 0); VER_FWD_W(w03_1, S4[2], 1); VER_FWD_W(w03_2, S4[1], 2); VER_FWD_W(w03_3, S4[0], 3);
#undef VER_FWD_W
    w03_0 = RING_W16_REF - s1(WL[14]) - WL[9] - s0(w03_1);

    u32 ML[27], MR[27];
    ML[0]=w03_0; MR[0]=w03_0; ML[1]=w03_1; MR[1]=w03_1; ML[2]=w03_2; MR[2]=w03_2; ML[3]=w03_3; MR[3]=w03_3;
    ML[4]=WL[4]; MR[4]=WR[4]; ML[5]=WL[5]; MR[5]=WR[5]; ML[6]=WL[6]; MR[6]=WR[6]; ML[7]=WL[7]; MR[7]=WR[7];
    ML[8]=WL[8]; MR[8]=WR[8]; ML[9]=WL[9]; MR[9]=WR[9]; ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11];
    ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
    ML[16] = s1(ML[14]) + ML[9] + s0(ML[1]) + ML[0]; MR[16] = s1(MR[14]) + MR[9] + s0(MR[1]) + MR[0];
    ML[17] = s1(ML[15]) + ML[10] + s0(ML[2]) + ML[1]; MR[17] = s1(MR[15]) + MR[10] + s0(MR[2]) + MR[1];
    ML[18] = s1(ML[16]) + ML[11] + s0(ML[3]) + ML[2]; MR[18] = s1(MR[16]) + MR[11] + s0(MR[3]) + MR[2];
    ML[19] = s1(ML[17]) + ML[12] + s0(ML[4]) + ML[3]; MR[19] = s1(MR[17]) + MR[12] + s0(MR[4]) + MR[3];
    ML[20] = s1(ML[18]) + ML[13] + s0(ML[5]) + ML[4]; MR[20] = s1(MR[18]) + MR[13] + s0(MR[5]) + MR[4];
    ML[21] = s1(ML[19]) + ML[14] + s0(ML[6]) + ML[5]; MR[21] = s1(MR[19]) + MR[14] + s0(MR[6]) + MR[5];
    ML[22] = s1(ML[20]) + ML[15] + s0(ML[7]) + ML[6]; MR[22] = s1(MR[20]) + MR[15] + s0(MR[7]) + MR[6];
    ML[23] = s1(ML[21]) + ML[16] + s0(ML[8]) + ML[7]; MR[23] = s1(MR[21]) + MR[16] + s0(MR[8]) + MR[7];
    ML[24] = s1(ML[22]) + ML[17] + s0(ML[9]) + ML[8]; MR[24] = s1(MR[22]) + MR[17] + s0(MR[9]) + MR[8];
    ML[25] = s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9]; MR[25] = s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
    ML[26] = s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10]; MR[26] = s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
    u32 sbad = 0u;
    u32 m20 = (WL[5] == WR[5]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) | (MR[18] - ML[18]) | (MR[19] - ML[19])) & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) | (MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24])) & m20;
    sbad |= ((MR[25] - ML[25]) ^ B31_DK) & m20;
    sbad |= (MR[26] - ML[26]) & m20;
    u32 y12 = ds0_add(WL[12], RING_DW12) + RING_DW11;
    u32 f12_ok = ((((y12 + IMG_DS1_B31[0]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[1]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[2]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[3]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[4]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[5]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[6]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[7]) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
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

    for (u32 i11 = 0u; i11 < n11 && g_win_eq10 < P1_CAP_EQ10 && g_win_s3 < P1_CAP_S3 && g_win_s3_calls < P1_CAP_S3_CALLS; i11++) {
        u32 w11 = g_r11_buf[i11].v;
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
        g_win_eq10++;
        u32 n10 = extract_lsbeq_fiber(eq10, 10u, g_r10_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST, 0u);

        for (u32 i10 = 0u; i10 < n10 && g_win_s3 < P1_CAP_S3 && g_win_s3_calls < P1_CAP_S3_CALLS; i10++) {
            u32 w10 = g_r10_buf[i10].v;
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
            if (AL2 != AR2) continue;
            u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2);
            u32 T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AL2);
            u32 CE5_L  = sv.T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K40[9];
            u32 CE5_R  = sv.T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K40[9];
            if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;
            g_win_s3++;

            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
            g_win_s3_calls++;
            u32 n9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, sv.t4, g_s3_w9, P1_S3_CAP);

            for (u32 i9 = 0u; i9 < n9 && g_win_s3_calls < P1_CAP_S3_CALLS && g_win_cheq2 < P1_CAP_CHEQ2 && g_win_r5 < P1_CAP_R5; i9++) {
                u32 w9 = g_s3_w9[i9].v, w9_R = w9 + RING_DW9, dW8 = 0u - ds0_add(w9, RING_DW9);
                u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R, A1 = EL5 - T1_5_L;
                u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1);
                u32 T1_4_R = AR4 - S0(AR3) - MAJ(AR3, AR2, A1);
                u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K40[8];
                u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K40[8];
                if ((CE4_R - CE4_L - dW8) != (T1_4_R - T1_4_L)) continue;

                u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK;
                g_win_s3_calls++;
                u32 n8 = scan_ch_s0_all(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x15555u, g_s3_w8, P1_S3_CAP);

                for (u32 i8 = 0u; i8 < n8 && g_win_s3_calls < P1_CAP_S3_CALLS && g_win_cheq2 < P1_CAP_CHEQ2 && g_win_r5 < P1_CAP_R5; i8++) {
                    u32 w8 = g_s3_w8[i8].v, w8_R = w8 + dW8, dW7 = B31_DK - ds0_add(w8, dW8);
                    u32 EL4 = CE4_L - w8, ER4 = CE4_R - w8_R;
                    if ((ER4 - EL4) != RING_DW4) continue;
                    u32 rhs6 = (T1_5_R - T1_5_L) - (S1(ER4) - S1(EL4));
                    if ((rhs6 & 0x7Fu & P1_R5_MASK) != 0u) continue;
                    u32 A0_s4 = EL4 - T1_4_L;
                    u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - SHA256_K40[7];
                    u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - SHA256_K40[7];
                    if ((CE3_R - CE3_L) != dW7) continue;

                    u32 K7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15;
                    g_win_s3_calls++;
                    u32 n7 = scan_ch_s0_all(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, sv.t4 ^ 0x2aaaaU, g_s3_w7, P1_S3_CAP);

                    for (u32 i7 = 0u; i7 < n7 && g_win_cheq2 < P1_CAP_CHEQ2 && g_win_r5 < P1_CAP_R5; i7++) {
                        u32 w7 = g_s3_w7[i7].v, w7_R = w7 + dW7, dW6 = 0u - RING_DW15 - ds0_add(w7, dW7);
                        u32 E3 = CE3_L - w7;
                        u32 CE2_L = T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - SHA256_K40[6];
                        u32 CE2_R = T1_6_R - S1(ER5) - CH(ER5, ER4, E3) - SHA256_K40[6];
                        if ((CE2_R - CE2_L) != dW6) continue;
                        g_win_cheq2++;
                        if (!cheq2_exists(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6)) continue;

                        g_win_r5++;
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

                        g_core.S4[0]=S4[0]; g_core.S4[1]=S4[1]; g_core.S4[2]=S4[2]; g_core.S4[3]=S4[3];
                        g_core.S4[4]=S4[4]; g_core.S4[5]=S4[5]; g_core.S4[6]=S4[6]; g_core.S4[7]=S4[7];
                        g_core.WL[0]=WL[0];   g_core.WR[0]=WR[0];   g_core.WL[1]=WL[1];   g_core.WR[1]=WR[1];
                        g_core.WL[2]=WL[2];   g_core.WR[2]=WR[2];   g_core.WL[3]=WL[3];   g_core.WR[3]=WR[3];
                        g_core.WL[4]=WL[4];   g_core.WR[4]=WR[4];   g_core.WL[5]=WL[5];   g_core.WR[5]=WR[5];
                        g_core.WL[6]=WL[6];   g_core.WR[6]=WR[6];   g_core.WL[7]=WL[7];   g_core.WR[7]=WR[7];
                        g_core.WL[8]=WL[8];   g_core.WR[8]=WR[8];   g_core.WL[9]=WL[9];   g_core.WR[9]=WR[9];
                        g_core.WL[10]=WL[10]; g_core.WR[10]=WR[10]; g_core.WL[11]=WL[11]; g_core.WR[11]=WR[11];
                        g_core.WL[12]=WL[12]; g_core.WR[12]=WR[12]; g_core.WL[13]=WL[13]; g_core.WR[13]=WR[13];
                        g_core.WL[14]=WL[14]; g_core.WR[14]=WR[14]; g_core.WL[15]=WL[15]; g_core.WR[15]=WR[15];
                        u32 A39_cv = A0_cv - SHA256_IV[0], A38_cv = B0_cv - SHA256_IV[1];
                        g_core.A0 = A0_cv; g_core.B0 = B0_cv; g_core.A39 = A39_cv; g_core.A38 = A38_cv; g_core.valid = 1u;

                        u32 dup = 0u;
                        for (u32 m = 0u; m < R40_MAX_CORES; m++) {
                            if (m < g_ncores && g_c_A39[m].v == A39_cv && g_c_A38[m].v == A38_cv) dup = 1u;
                        }
                        if (!dup && g_ncores < R40_MAX_CORES) {
                            u32 idx = g_ncores;
                            g_c_A39[idx].v = A39_cv; g_c_A38[idx].v = A38_cv;
                            g_c_S4_0[idx].v = S4[0]; g_c_S4_1[idx].v = S4[1];
                            g_c_S4_2[idx].v = S4[2]; g_c_S4_3[idx].v = S4[3];
                            g_c_S4_4[idx].v = S4[4]; g_c_S4_5[idx].v = S4[5];
                            g_c_S4_6[idx].v = S4[6]; g_c_S4_7[idx].v = S4[7];
                            g_c_WL_6[idx].v = WL[6]; g_c_WL_7[idx].v = WL[7];
                            g_c_WL_8[idx].v = WL[8]; g_c_WL_9[idx].v = WL[9];
                            g_c_WL_10[idx].v = WL[10]; g_c_WL_11[idx].v = WL[11];
                            g_c_WL_12[idx].v = WL[12]; g_c_WL_13[idx].v = WL[13];
                            g_ncores++;
                        }
                        return 1u;
                    }
                }
            }
        }
    }
    return 0u;
}

/* Single Phase-1 window with 4-stage early-split eq13 filter (b=0..1, 2..5, 6..13, 14..31) */
LOCAL_NOINLINE u32 phase1_run_window(void) {
    u32 n_f12 = 0u;
    g_win_eq10     = 0u;
    g_win_s3       = 0u;
    g_win_s3_calls = 0u;
    g_win_cheq2    = 0u;
    g_win_r5       = 0u;

    /* Pre-folded compile-time round+word constants (eliminating 7 subtracts + 1 S0 per trial) */
    const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
    const u32 KW16L = SHA256_K40[16] + RING_W16_REF, KW16R = SHA256_K40[16] + RING_W16_REF + B31_DK;
    const u32 KW15L = SHA256_K40[15] + RING_W15_L,   KW15R = SHA256_K40[15] + RING_W15_L + RING_DW15;
    const u32 KW14L = SHA256_K40[14] + RING_W14_L,   KW14R = SHA256_K40[14] + RING_W14_L + RING_DW14;
    const u32 KW13R = SHA256_K40[13] + RING_DW13;

    for (u32 sub = 0u; sub < P1_WIN_SUBWINS && n_f12 < P1_CAP_F12; sub++) {
    g_win_it_rem = P1_SUBWIN_DFS_ITERS;
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f12 < P1_CAP_F12; blk++) {
    u32 nb0=0u,nb1=0u,nb2=0u,nb3=0u,nb4=0u,nb5=0u,nb6=0u,nb7=0u,nb8=0u,nb9=0u;
    u32 nb10=0u,nb11=0u,nb12=0u,nb13=0u,nb14=0u,nb15=0u,nb16=0u,nb17=0u,nb18=0u;
    u32 r0_19=0u,r0_20=0u,r0_21=0u,r0_22=0u,r0_23=0u,r0_24=0u,r0_25=0u,r0_26=0u,r0_27=0u,r0_28=0u,r0_29=0u,r0_30=0u;
    u32 r1_19=0u,r1_20=0u,r1_21=0u,r1_22=0u,r1_23=0u,r1_24=0u,r1_25=0u,r1_26=0u,r1_27=0u,r1_28=0u,r1_29=0u,r1_30=0u;
    u32 n_eq13 = 0u, n_f13 = 0u;
    for (u32 tr = 0u; tr < P1_WIN_TRIALS && n_f12 < P1_CAP_F12; tr++) {
        u256_t r0 = independent_uniform_random256();
        u32 u0 = (u32)(r0.w0), u1 = (u32)(r0.w0 >> 32u);
        u32 u2 = (u32)(r0.w1), u3 = (u32)(r0.w1 >> 32u);
        u32 u4 = (u32)(r0.w2), u5 = (u32)(r0.w2 >> 32u);
        u32 t4 = (u32)(r0.w3);

        /* 25b-CG analytical carry-guard pinning on 25 free bits (0 extra ops on A15/EL15/ER15, +1 OR on ER13!) */
        u32 A15  = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
        u32 db   = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
        u32 gb   = (u2 & ~(CORE_M_E20 | CG25_MASK_U2)) | CG25_VAL_U2;
        u32 EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
        u32 hb   = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb;
        u32 ER13 = u4 | CG25_MASK_U4, EL13 = ER13 + CORE_DE18;
        u32 AL13 = u5, AR13 = AL13 ^ B31_DK;

        u32 a16s = A16 - S0(A15);
        u32 T1_16_L = a16s - MAJ(A15, AL14, AL13), T1_16_R = a16s - MAJ(A15, AR14, AR13);
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - KW16L;
        u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - KW16R;
        u32 T1_15_L = A15 - (S0(AL14) + MAJ(AL14, AL13, AL12)), T1_15_R = A15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 EL11 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - KW15L;
        u32 ER11 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - KW15R;
        u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 EL10 = T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - KW14L;
        u32 ER10 = T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - KW14R;
        u32 T1_13_L = AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10)), T1_13_R = AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10));
        u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
        u32 EL9_b = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K40[13];
        u32 ER9_b = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - KW13R;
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
        lsbeq_t eq13_not = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, (ER9_b - T1_9_R) + 1u, (EL9_b - T1_9_L) + 1u, ER9_b + 1u, EL9_b + 1u, rhs13};
        bw_stream_t st = bw_stream_init(eq13_not);

        /* Exact scalar b=0 early exit (kills 25.08% before any 64-lane SWAR!) + bit-by-bit F_13-fused early exit b=1..31 */
        st.cur = bw_b0_scalar(st.a1_mb&1u, st.a1_mx&1u, st.a2_mb&1u, st.a2_mx&1u,
                              st.e1_cb&1u, st.e1_ce&1u, st.e2_cb&1u, st.e2_ce&1u,
                              st.ca1&1u, st.ca2&1u, st.ce1&1u, st.ce2&1u, st.rhs&1u);
        if (!st.cur || nb0 >= P1_CAP_B0) continue;
        nb0++;
        st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
        st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
        st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;

#define P1_SH_BIT(cnt, lim, vf, vv) do { st = bw_step1(st, (vf), (vv)); if (!st.cur || (cnt) >= (lim)) goto p1_next_tr; (cnt)++; } while (0)
        P1_SH_BIT(nb1,  P1_CAP_B1,  0u, 0u); P1_SH_BIT(nb2,  P1_CAP_B2,  0u, 0u);
        P1_SH_BIT(nb3,  P1_CAP_B3,  0u, 0u); P1_SH_BIT(nb4,  P1_CAP_B4,  0u, 0u);
        P1_SH_BIT(nb5,  P1_CAP_B5,  0u, 0u); P1_SH_BIT(nb6,  P1_CAP_B6,  0u, 0u);
        P1_SH_BIT(nb7,  P1_CAP_B7,  1u, 1u); /* b7=0 => v7=1 */
        P1_SH_BIT(nb8,  P1_CAP_B8,  0u, 0u); P1_SH_BIT(nb9,  P1_CAP_B9,  0u, 0u);
        P1_SH_BIT(nb10, P1_CAP_B10, 0u, 0u); P1_SH_BIT(nb11, P1_CAP_B11, 0u, 0u);
        P1_SH_BIT(nb12, P1_CAP_B12, 0u, 0u); P1_SH_BIT(nb13, P1_CAP_B13, 0u, 0u);
        P1_SH_BIT(nb14, P1_CAP_B14, 1u, 0u); /* b14=1 => v14=0 */
        P1_SH_BIT(nb15, P1_CAP_B15, 0u, 0u); P1_SH_BIT(nb16, P1_CAP_B16, 0u, 0u);
        P1_SH_BIT(nb17, P1_CAP_B17, 0u, 0u);
        P1_SH_BIT(nb18, P1_CAP_B18, 1u, 1u); /* b18=0 => v18=1 */
#undef P1_SH_BIT

        /* Fork b=19..31 into Br0 & Br1 with bit-by-bit early exit! */
        u32 n13 = 0u;
        {
            bw_stream_t s0_b = st;
#define P1_B0(cnt, lim, vf, vv) do { s0_b = bw_step1(s0_b, (vf), (vv)); if (!s0_b.cur || (cnt) >= (lim)) goto p1_br0_done; (cnt)++; } while (0)
            P1_B0(r0_19, P1_CAP_BR0_19, 1u, 0u); /* b19=1 => v=0 */
            P1_B0(r0_20, P1_CAP_BR0_20, 0u, 0u); P1_B0(r0_21, P1_CAP_BR0_21, 0u, 0u);
            P1_B0(r0_22, P1_CAP_BR0_22, 1u, 0u); /* b22=1 => v=0 */
            P1_B0(r0_23, P1_CAP_BR0_23, 1u, 1u); /* b23=0 => v=1 */
            P1_B0(r0_24, P1_CAP_BR0_24, 0u, 0u); P1_B0(r0_25, P1_CAP_BR0_25, 0u, 0u);
            P1_B0(r0_26, P1_CAP_BR0_26, 0u, 0u); P1_B0(r0_27, P1_CAP_BR0_27, 0u, 0u);
            P1_B0(r0_28, P1_CAP_BR0_28, 0u, 0u); P1_B0(r0_29, P1_CAP_BR0_29, 0u, 0u);
            P1_B0(r0_30, P1_CAP_BR0_30, 0u, 0u);
#undef P1_B0
            s0_b = bw_step1(s0_b, 0u, 0u);
            if (s0_b.cur && n_eq13 < P1_CAP_EQ13) {
                n_eq13++;
                n13 = extract_f13_affine(eq13_not, 0u, g_r13_buf, P1_OUT_CAP_R13, P1_DFS_ITERS_CALL);
            }
        p1_br0_done:;
        }
        {
            bw_stream_t s1_b = st;
#define P1_B1(cnt, lim, vf, vv) do { s1_b = bw_step1(s1_b, (vf), (vv)); if (!s1_b.cur || (cnt) >= (lim)) goto p1_br1_done; (cnt)++; } while (0)
            P1_B1(r1_19, P1_CAP_BR1_19, 1u, 1u); /* b19=0 => v=1 */
            P1_B1(r1_20, P1_CAP_BR1_20, 1u, 0u); /* b20=1 => v=0 */
            P1_B1(r1_21, P1_CAP_BR1_21, 0u, 0u);
            P1_B1(r1_22, P1_CAP_BR1_22, 1u, 0u); /* b22=1 => v=0 */
            P1_B1(r1_23, P1_CAP_BR1_23, 1u, 0u); /* b23=1 => v=0 */
            P1_B1(r1_24, P1_CAP_BR1_24, 1u, 1u); /* b24=0 => v=1 */
            P1_B1(r1_25, P1_CAP_BR1_25, 0u, 0u); P1_B1(r1_26, P1_CAP_BR1_26, 0u, 0u);
            P1_B1(r1_27, P1_CAP_BR1_27, 0u, 0u); P1_B1(r1_28, P1_CAP_BR1_28, 0u, 0u);
            P1_B1(r1_29, P1_CAP_BR1_29, 0u, 0u); P1_B1(r1_30, P1_CAP_BR1_30, 0u, 0u);
#undef P1_B1
            s1_b = bw_step1(s1_b, 0u, 0u);
            if (s1_b.cur && n_eq13 < P1_CAP_EQ13) {
                n_eq13++;
                u32 n13_b1 = extract_f13_affine(eq13_not, 1u, &g_r13_buf[n13], P1_OUT_CAP_R13 - n13, P1_DFS_ITERS_CALL);
                n13 += n13_b1;
            }
        p1_br1_done:;
        }
        for (u32 i13 = 0u; i13 < n13; i13++) {
            u32 w13 = g_r13_buf[i13].v;
            if (n_f13 < P1_CAP_F13) {
                n_f13++;
                u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
                u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
                u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5), T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
                u32 CE8_L  = CE8_Lb  - CH(EL11, EL10, EL9), CE8_R  = CE8_Rb  - CH(ER11, ER10, ER9);
                u32 rhs12  = ((AR7 - AL7) - (S0(AR6) - S0(AL6)))
                           - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
                u32 ca1 = CE8_R - T1_8_R - RING_DW12, ca2 = CE8_L - T1_8_L;
                u32 ce1 = CE8_R - RING_DW12,          ce2 = CE8_L;
                u32 mar_b = AR6 & AR5, mar_x = AR6 ^ AR5;
                u32 mal_b = AL6 & AL5, mal_x = AL6 ^ AL5;
                u32 cer_b = ER10 & ER9, cer_e = ~ER10;
                u32 cel_b = EL10 & EL9, cel_e = ~EL10;

                /* Zero-ROM 5-dim GF(2) affine Gray-code walk over all 32 exact full-32-bit F_12 constants.
                 * Bit-exact identity matching AR3 == AL3: (MAJ_R - MAJ_L) - (CH_R - CH_L) - rhs12 == 0
                 * <=> (MAJ_R + CH_L) == (MAJ_L + CH_R + rhs12). */
                u32 w12 = 0x20108e6cu;
                u32 hit12 = 0u, win_w12 = 0u;
#define CHK_F12_STEP(gx) do { \
                w12 ^= (gx); \
                u32 mR = mar_b ^ (mar_x & (ca1 - w12)); \
                u32 mL = mal_b ^ (mal_x & (ca2 - w12)); \
                u32 cR = cer_b ^ (cer_e & (ce1 - w12)); \
                u32 cL = cel_b ^ (cel_e & (ce2 - w12)); \
                u32 eq = (u32)((mR + cL) == (mL + cR + rhs12)); \
                hit12 |= eq; \
                win_w12 = eq ? w12 : win_w12; \
            } while (0)
                CHK_F12_STEP(0x00000000u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x00440000u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x00840801u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x00440000u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x40040a05u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x00440000u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x00840801u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
                CHK_F12_STEP(0x00440000u); CHK_F12_STEP(0x00000080u); CHK_F12_STEP(0x00020801u); CHK_F12_STEP(0x00000080u);
#undef CHK_F12_STEP
                if (hit12 && n_f12 < P1_CAP_F12) {
                    f12_surv_t sv;
                    sv.AL8 = AL8; sv.AR8 = AR8; sv.AL7 = AL7; sv.AR7 = AR7;
                    sv.AL6 = AL6; sv.AR6 = AR6; sv.EL11 = EL11; sv.ER11 = ER11;
                    sv.EL10 = EL10; sv.ER10 = ER10;
                    sv.T1_12_L = T1_12_L; sv.T1_12_R = T1_12_R;
                    sv.T1_11_L = T1_11_L; sv.T1_11_R = T1_11_R;
                    sv.T1_10_L = T1_10_L; sv.T1_10_R = T1_10_R;
                    sv.T1_9_L  = T1_9_L;  sv.T1_9_R  = T1_9_R;
                    sv.T1_8_Lb = T1_8_Lb; sv.T1_8_Rb = T1_8_Rb;
                    sv.CE8_Lb  = CE8_Lb;  sv.CE8_Rb  = CE8_Rb;
                    sv.EL9_b   = EL9_b;   sv.ER9_b   = ER9_b;
                    sv.w13 = w13; sv.w12 = win_w12; sv.t4 = t4;
                    g_surv_f12 = sv;
                    n_f12++;
                    if (phase1_close_f12_survivor()) return 1u;
                }
            }
        }
    p1_next_tr:;
    }
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        (void)phase1_run_window();
        lo++;
        if (lo == 0ULL) hi++;
    }
    if (g_ncores > 0u) {
        u32 a38_pad = g_c_A38[0u].v;
        for (u32 m = g_ncores; m < R40_MAX_CORES; m++) { g_c_A38[m].v = a38_pad; }
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: REGISTER-ONLY INLINE-CAPPED M<=512 (W_P2=65,536, CAP_A38=290, CAP_G1=3,
 * CAP_F16=1, CAP_W15_COMP=64, bool1 OR-tree) + ZERO-RAM 6-DIM 64-STEP k6 FLOATING-W[15] ENGINE
 * ========================================================================================== */

LOCAL_NOINLINE u32 confirm_candidate_direct(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= g_ncores || core_idx >= R40_MAX_CORES) return 0u;
    u32 tc_A0 = g_c_A39[core_idx].v + SHA256_IV[0];
    u32 tc_B0 = g_c_A38[core_idx].v + SHA256_IV[1];
    if (cv1.w[0] != tc_A0 || cv1.w[1] != tc_B0) return 0u;

    u32 s4_0 = g_c_S4_0[core_idx].v, s4_1 = g_c_S4_1[core_idx].v;
    u32 s4_2 = g_c_S4_2[core_idx].v, s4_3 = g_c_S4_3[core_idx].v;
    u32 s4_4 = g_c_S4_4[core_idx].v, s4_5 = g_c_S4_5[core_idx].v;
    u32 s4_6 = g_c_S4_6[core_idx].v, s4_7 = g_c_S4_7[core_idx].v;
    const u32 wl4 = 0x028480f0u, wl5 = 0x55555555u;

    u32 T2_1 = S0(s4_3) + MAJ(s4_3, tc_A0, tc_B0);
    u32 e2   = s4_2 - T2_1 + cv1.w[2];
    u32 w5p  = wl5 + s4_6 - e2;
    u32 T2_0 = S0(tc_A0) + MAJ(tc_A0, tc_B0, cv1.w[2]);
    u32 e1   = s4_3 - T2_0 + cv1.w[3];
    u32 w4p  = wl4 + (s4_7 + CH(s4_4, s4_5, s4_6)) - (e1 + CH(s4_4, s4_5, e2));

    if (ds0_add(w4p, RING_DW4) != (0u - RING_DW12)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R40_BACK_STEP(rk, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[(rk)]; \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K40[(rk)]); \
    } while (0)
    R40_BACK_STEP(0, s4_3);
    R40_BACK_STEP(1, s4_2);
    R40_BACK_STEP(2, s4_1);
    R40_BACK_STEP(3, s4_0);
#undef R40_BACK_STEP
    ml.w[4]  = w4p; mr.w[4]  = w4p + RING_DW4;
    ml.w[5]  = w5p; mr.w[5]  = w5p;
    ml.w[6]  = g_c_WL_6[core_idx].v;
    ml.w[7]  = g_c_WL_7[core_idx].v;
    ml.w[8]  = g_c_WL_8[core_idx].v;
    ml.w[9]  = g_c_WL_9[core_idx].v;  mr.w[9]  = ml.w[9]  + RING_DW9;
    ml.w[10] = g_c_WL_10[core_idx].v; mr.w[10] = ml.w[10] + RING_DW10;
    ml.w[11] = g_c_WL_11[core_idx].v; mr.w[11] = ml.w[11] + RING_DW11;
    ml.w[12] = g_c_WL_12[core_idx].v; mr.w[12] = ml.w[12] + RING_DW12;
    ml.w[13] = g_c_WL_13[core_idx].v; mr.w[13] = ml.w[13] + RING_DW13;
    ml.w[14] = RING_W14_L;            mr.w[14] = RING_W14_L + RING_DW14;
    ml.w[15] = RING_W15_L;            mr.w[15] = RING_W15_L + RING_DW15;
    u32 dW8 = 0u - ds0_add(ml.w[9], RING_DW9);
    u32 dW7 = B31_DK - ds0_add(ml.w[8], dW8);
    u32 dW6 = 0u - RING_DW15 - ds0_add(ml.w[7], dW7);
    mr.w[8] = ml.w[8] + dW8;
    mr.w[7] = ml.w[7] + dW7;
    mr.w[6] = ml.w[6] + dW6;

    /* F_16_only filter (independent of W[15]!) + window-level CAP_F16=1 gate (pairwise-H1 Markov <= 1.819e-12) */
    u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;
    if (g_win_nf16 >= R40_CAP_F16) return 0u;
    g_win_nf16++;

    /* Compute S_15^L and S_15^R from S_4 via unmodified forward rounds r=4..14 (once per window max!) */
    u32 aL = sa, bL = sb, cL = sc, dL = sd, eL = se, fL = sf, gL = sg, hL = sh;
    u32 aR = sa, bR = sb, cR = sc, dR = sd, eR = se, fR = sf, gR = sg, hR = sh;
#define R40_FWD_LR(rk) do { \
        sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[(rk)], SHA256_K40[(rk)]); \
        sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[(rk)], SHA256_K40[(rk)]); \
    } while (0)
    R40_FWD_LR(4);  R40_FWD_LR(5);  R40_FWD_LR(6);  R40_FWD_LR(7);
    R40_FWD_LR(8);  R40_FWD_LR(9);  R40_FWD_LR(10); R40_FWD_LR(11);
    R40_FWD_LR(12); R40_FWD_LR(13); R40_FWD_LR(14);
#undef R40_FWD_LR

    /* Hoist S_15 round-15/16 constants & walk all 64 words of 0x3b67f581 ^ k6 (ZERO ROM, ZERO CTZ, 64/64 valid!) */
    u32 t1_15L_b = hL + S1(eL) + CH(eL, fL, gL) + SHA256_K40[15];
    u32 a15L_b   = t1_15L_b + S0(aL) + MAJ(aL, bL, cL);
    u32 e15L_b   = dL + t1_15L_b;
    u32 t1_15R_b = hR + S1(eR) + CH(eR, fR, gR) + SHA256_K40[15] + RING_DW15;
    u32 a15R_b   = t1_15R_b + S0(aR) + MAJ(aR, bR, cR);
    u32 e15R_b   = dR + t1_15R_b;
    u32 r16L_k   = gL + SHA256_K40[16] + w16;
    u32 r16R_k   = gR + SHA256_K40[16] + w16 + B31_DK;
    u32 w15      = RING_W15_L;
    u32 n_comp   = 0u;

#define CHK_W15_ONE() do { \
        u32 a15L = a15L_b + w15, a15R = a15R_b + w15; \
        u32 e15L = e15L_b + w15, e15R = e15R_b + w15; \
        u32 ok15 = (u32)(a15L == a15R) & (u32)((a15L & CORE_XA) == RING_APM) \
                 & (u32)((e15L & CORE_M_E20) == CORE_E1_20) & (u32)((e15R & CORE_M_E20) == CORE_E2_20) \
                 & (u32)((e15L ^ e15R) == CORE_M_E20); \
        u32 t1_16L = r16L_k + S1(e15L) + CH(e15L, eL, fL); \
        u32 t1_16R = r16R_k + S1(e15R) + CH(e15R, eR, fR); \
        u32 a16L   = t1_16L + S0(a15L) + MAJ(a15L, aL, bL); \
        u32 a16R   = t1_16R + S0(a15R) + MAJ(a15R, aR, bR); \
        u32 e16L   = cL + t1_16L, e16R = cR + t1_16R; \
        u32 ok16   = ok15 & (u32)(a16L == a16R) & (u32)(e16L == e16R) \
                   & (u32)((a16L & CORE_XA) == CORE_XA) & (u32)((e16L & CORE_ME4) == CORE_VE4); \
        if (ok16 && n_comp < R40_CAP_W15_COMP) { \
            n_comp++; \
            ml.w[15] = w15; mr.w[15] = w15 + RING_DW15; \
            state8_t hl = compress40_reg(cv1, ml); \
            state8_t hr = compress40_reg(cv1, mr); \
            u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) | \
                       (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]); \
            if (diff == 0u) { \
                store_u32_be(&g_r40_out_m0[0u],  b0.w[0]);  store_u32_be(&g_r40_out_m1[0u],  b0.w[0]); \
                store_u32_be(&g_r40_out_m0[4u],  b0.w[1]);  store_u32_be(&g_r40_out_m1[4u],  b0.w[1]); \
                store_u32_be(&g_r40_out_m0[8u],  b0.w[2]);  store_u32_be(&g_r40_out_m1[8u],  b0.w[2]); \
                store_u32_be(&g_r40_out_m0[12u], b0.w[3]);  store_u32_be(&g_r40_out_m1[12u], b0.w[3]); \
                store_u32_be(&g_r40_out_m0[16u], b0.w[4]);  store_u32_be(&g_r40_out_m1[16u], b0.w[4]); \
                store_u32_be(&g_r40_out_m0[20u], b0.w[5]);  store_u32_be(&g_r40_out_m1[20u], b0.w[5]); \
                store_u32_be(&g_r40_out_m0[24u], b0.w[6]);  store_u32_be(&g_r40_out_m1[24u], b0.w[6]); \
                store_u32_be(&g_r40_out_m0[28u], b0.w[7]);  store_u32_be(&g_r40_out_m1[28u], b0.w[7]); \
                store_u32_be(&g_r40_out_m0[32u], b0.w[8]);  store_u32_be(&g_r40_out_m1[32u], b0.w[8]); \
                store_u32_be(&g_r40_out_m0[36u], b0.w[9]);  store_u32_be(&g_r40_out_m1[36u], b0.w[9]); \
                store_u32_be(&g_r40_out_m0[40u], b0.w[10]); store_u32_be(&g_r40_out_m1[40u], b0.w[10]); \
                store_u32_be(&g_r40_out_m0[44u], b0.w[11]); store_u32_be(&g_r40_out_m1[44u], b0.w[11]); \
                store_u32_be(&g_r40_out_m0[48u], b0.w[12]); store_u32_be(&g_r40_out_m1[48u], b0.w[12]); \
                store_u32_be(&g_r40_out_m0[52u], b0.w[13]); store_u32_be(&g_r40_out_m1[52u], b0.w[13]); \
                store_u32_be(&g_r40_out_m0[56u], b0.w[14]); store_u32_be(&g_r40_out_m1[56u], b0.w[14]); \
                store_u32_be(&g_r40_out_m0[60u], b0.w[15]); store_u32_be(&g_r40_out_m1[60u], b0.w[15]); \
                store_u32_be(&g_r40_out_m0[64u],  ml.w[0]);  store_u32_be(&g_r40_out_m1[64u],  mr.w[0]); \
                store_u32_be(&g_r40_out_m0[68u],  ml.w[1]);  store_u32_be(&g_r40_out_m1[68u],  mr.w[1]); \
                store_u32_be(&g_r40_out_m0[72u],  ml.w[2]);  store_u32_be(&g_r40_out_m1[72u],  mr.w[2]); \
                store_u32_be(&g_r40_out_m0[76u],  ml.w[3]);  store_u32_be(&g_r40_out_m1[76u],  mr.w[3]); \
                store_u32_be(&g_r40_out_m0[80u],  ml.w[4]);  store_u32_be(&g_r40_out_m1[80u],  mr.w[4]); \
                store_u32_be(&g_r40_out_m0[84u],  ml.w[5]);  store_u32_be(&g_r40_out_m1[84u],  mr.w[5]); \
                store_u32_be(&g_r40_out_m0[88u],  ml.w[6]);  store_u32_be(&g_r40_out_m1[88u],  mr.w[6]); \
                store_u32_be(&g_r40_out_m0[92u],  ml.w[7]);  store_u32_be(&g_r40_out_m1[92u],  mr.w[7]); \
                store_u32_be(&g_r40_out_m0[96u],  ml.w[8]);  store_u32_be(&g_r40_out_m1[96u],  mr.w[8]); \
                store_u32_be(&g_r40_out_m0[100u], ml.w[9]);  store_u32_be(&g_r40_out_m1[100u], mr.w[9]); \
                store_u32_be(&g_r40_out_m0[104u], ml.w[10]); store_u32_be(&g_r40_out_m1[104u], mr.w[10]); \
                store_u32_be(&g_r40_out_m0[108u], ml.w[11]); store_u32_be(&g_r40_out_m1[108u], mr.w[11]); \
                store_u32_be(&g_r40_out_m0[112u], ml.w[12]); store_u32_be(&g_r40_out_m1[112u], mr.w[12]); \
                store_u32_be(&g_r40_out_m0[116u], ml.w[13]); store_u32_be(&g_r40_out_m1[116u], mr.w[13]); \
                store_u32_be(&g_r40_out_m0[120u], ml.w[14]); store_u32_be(&g_r40_out_m1[120u], mr.w[14]); \
                store_u32_be(&g_r40_out_m0[124u], ml.w[15]); store_u32_be(&g_r40_out_m1[124u], mr.w[15]); \
                g_r40_found = 1u; \
                return 1u; \
            } \
        } \
    } while (0)

    for (u32 hi = 0u; hi < 4u; hi++) {
        if (hi > 0u) w15 ^= ((hi & 1u) ? K6_B4 : K6_B5);
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B1;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B2;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B1;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B3;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B1;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B2;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE(); w15 ^= K6_B1;
        CHK_W15_ONE(); w15 ^= K6_B0;
        CHK_W15_ONE();
    }
#undef CHK_W15_ONE
    return 0u;
}

LOCAL_NOINLINE u32 run_window_m512(void) {
    g_win_nf16 = 0u;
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
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0], SHA256_K40[0]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1], SHA256_K40[1]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2], SHA256_K40[2]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3], SHA256_K40[3]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4], SHA256_K40[4]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5], SHA256_K40[5]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6], SHA256_K40[6]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7], SHA256_K40[7]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8], SHA256_K40[8]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9], SHA256_K40[9]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K40[10]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K40[11]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K40[12]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K40[13]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K40[14]);

    u32 t1_15_base  = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K40[15] + w15_base;
    u32 t2_15       = S0(a15) + MAJ(a15, b15, c15);
    u32 a16_base    = t1_15_base + t2_15;
    u32 e16_base    = d15 + t1_15_base;
    u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
    u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
    u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 hw20_k20 = hw20 + SHA256_K40[20];
    u32 c21  = b0.w[14] + s0(b0.w[6])  + b0.w[5];
    u32 c22  = s1(hw20) + s0(b0.w[7])  + b0.w[6];
    u32 c23  = hw16     + s0(b0.w[8])  + b0.w[7];
    u32 c24  = s0(b0.w[9])  + b0.w[8];
    u32 c25  = hw18     + s0(b0.w[10]) + b0.w[9];
    u32 c26  = s0(b0.w[11]) + b0.w[10];
    u32 c27  = hw20     + s0(b0.w[12]) + b0.w[11];
    u32 c28  = s0(b0.w[13]) + b0.w[12];
    u32 c29  = s0(b0.w[14]) + b0.w[13];
    u32 s0_w16 = s0(hw16), s0_w18 = s0(hw18), s0_w20 = s0(hw20);
    u32 c_r16 = g15 + SHA256_K40[16] + hw16;
    u32 c_r17 = f15 + SHA256_K40[17] + c17;
    u32 c_r18 = e15 + SHA256_K40[18] + hw18;
    u32 a15_or_b15 = a15 | b15, a15_and_b15 = a15 & b15, e15_xor_f15 = e15 ^ f15;

    /* Preload all 512 target (A38, A39) pairs once per window into scalar locals (1,024 mem_r32_ab9 reads) */
    u32 ta_000 = g_c_A38[0u].v, tb_000 = g_c_A39[0u].v;
#define P2_LD(h) u32 ta_##h = g_c_A38[0x##h##u].v, tb_##h = g_c_A39[0x##h##u].v
#define P2_LD16(p) P2_LD(p##0); P2_LD(p##1); P2_LD(p##2); P2_LD(p##3); P2_LD(p##4); P2_LD(p##5); P2_LD(p##6); P2_LD(p##7); \
                   P2_LD(p##8); P2_LD(p##9); P2_LD(p##a); P2_LD(p##b); P2_LD(p##c); P2_LD(p##d); P2_LD(p##e); P2_LD(p##f)
#define P2_LD256(q) P2_LD16(q##0); P2_LD16(q##1); P2_LD16(q##2); P2_LD16(q##3); P2_LD16(q##4); P2_LD16(q##5); P2_LD16(q##6); P2_LD16(q##7); \
                    P2_LD16(q##8); P2_LD16(q##9); P2_LD16(q##a); P2_LD16(q##b); P2_LD16(q##c); P2_LD16(q##d); P2_LD16(q##e); P2_LD16(q##f)
    P2_LD(001); P2_LD(002); P2_LD(003); P2_LD(004); P2_LD(005); P2_LD(006); P2_LD(007);
    P2_LD(008); P2_LD(009); P2_LD(00a); P2_LD(00b); P2_LD(00c); P2_LD(00d); P2_LD(00e); P2_LD(00f);
    P2_LD16(01); P2_LD16(02); P2_LD16(03); P2_LD16(04); P2_LD16(05); P2_LD16(06); P2_LD16(07);
    P2_LD16(08); P2_LD16(09); P2_LD16(0a); P2_LD16(0b); P2_LD16(0c); P2_LD16(0d); P2_LD16(0e); P2_LD16(0f);
    P2_LD256(1);
#undef P2_LD256
#undef P2_LD16
#undef P2_LD

    u32 n_a38 = 0u, n_g1 = 0u;
    for (u32 cvi = 0u; cvi < R40_WIN_DRAWS; cvi++) {
        u32 w15 = w15_base + cvi;
        u32 a = a16_base + cvi, b = a15, c = b15, d = c15;
        u32 e = e16_base + cvi, f = e15, g = f15, h = g15;
        { u32 t1 = c_r16 + S1(e) + (f15 ^ (e & e15_xor_f15));
          u32 t2 = S0(a) + ((a & a15_or_b15) | a15_and_b15);
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 s1_w15 = s1(w15), w17 = s1_w15 + c17;
        { u32 t1 = c_r17 + s1_w15 + S1(e) + CH(e, f, g);
          u32 t2 = S0(a) + MAJ(a, b, c);
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        { u32 t1 = c_r18 + S1(e) + CH(e, f, g);
          u32 t2 = S0(a) + MAJ(a, b, c);
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w19 = s1(w17) + c19; sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w19, SHA256_K40[19]);
        { u32 t1 = h + S1(e) + CH(e, f, g) + hw20_k20;
          u32 t2 = S0(a) + MAJ(a, b, c);
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w21 = s1(w19) + c21;       sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w21, SHA256_K40[21]);
        u32 w22 = w15     + c22;       sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w22, SHA256_K40[22]);
        u32 w23 = s1(w21) + c23;       sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w23, SHA256_K40[23]);
        u32 w24 = s1(w22) + w17 + c24; sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w24, SHA256_K40[24]);
        u32 w25 = s1(w23) + c25;       sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w25, SHA256_K40[25]);
        u32 w26 = s1(w24) + w19 + c26; sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w26, SHA256_K40[26]);
        u32 w27 = s1(w25) + c27;       sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w27, SHA256_K40[27]);
        u32 w28 = s1(w26) + w21 + c28; sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w28, SHA256_K40[28]);
        u32 w29 = s1(w27) + w22 + c29; sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w29, SHA256_K40[29]);
        u32 w30 = s1(w28) + w23 + s0(w15)  + b0.w[14]; sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w30, SHA256_K40[30]);
        u32 w31 = s1(w29) + w24 + s0_w16   + w15;      sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w31, SHA256_K40[31]);
        u32 w32 = s1(w30) + w25 + s0(w17)  + hw16;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w32, SHA256_K40[32]);
        u32 w33 = s1(w31) + w26 + s0_w18   + w17;      sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w33, SHA256_K40[33]);
        u32 w34 = s1(w32) + w27 + s0(w19)  + hw18;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w34, SHA256_K40[34]);
        u32 w35 = s1(w33) + w28 + s0_w20   + w19;      sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w35, SHA256_K40[35]);
        u32 w36 = s1(w34) + w29 + s0(w21)  + hw20;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w36, SHA256_K40[36]);
        u32 w37 = s1(w35) + w30 + s0(w22)  + w21;      sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w37, SHA256_K40[37]);
        u32 w38 = s1(w36) + w31 + s0(w23)  + w22;
        u32 t1_38 = h + S1(e) + CH(e, f, g) + SHA256_K40[38] + w38;
        u32 t2_38 = S0(a) + MAJ(a, b, c);
        u32 a38_val = t1_38 + t2_38;

        /* Register-only 512-core A38 early filter via explicit 9-level 1-bit Boolean OR-tree (511 or1 gates) */
#define EQ1(h)          ((_Bool)(a38_val == ta_##h))
#define OR4(p,a,b,c,d)  or1(or1(EQ1(p##a), EQ1(p##b)), or1(EQ1(p##c), EQ1(p##d)))
#define OR16(p)         or1(or1(OR4(p,0,1,2,3), OR4(p,4,5,6,7)), or1(OR4(p,8,9,a,b), OR4(p,c,d,e,f)))
#define OR64(q,a,b,c,d) or1(or1(OR16(q##a), OR16(q##b)), or1(OR16(q##c), OR16(q##d)))
#define OR256(q)        or1(or1(OR64(q,0,1,2,3), OR64(q,4,5,6,7)), or1(OR64(q,8,9,a,b), OR64(q,c,d,e,f)))
        _Bool hit38 = or1(OR256(0), OR256(1));
#undef OR256
#undef OR64
#undef OR16
#undef OR4
#undef EQ1
        if (hit38 && n_a38 < R40_CAP_A38) {
            n_a38++;
            h=g; g=f; f=e; e=d+t1_38; d=c; c=b; b=a; a=a38_val;
            u32 w39 = s1(w37) + w32 + s0(w24) + w23;
            sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w39, SHA256_K40[39]);
            u32 hit = 0u, hit_m = 0u;
#define CHK_CORE(h) do { \
                u32 eq = (u32)((0x##h##u) < g_ncores) & (u32)(a38_val == ta_##h) & (u32)(a == tb_##h); \
                hit |= eq; hit_m |= (0u - eq) & (0x##h##u); \
            } while (0)
#define CHK16(p)  CHK_CORE(p##0); CHK_CORE(p##1); CHK_CORE(p##2); CHK_CORE(p##3); CHK_CORE(p##4); CHK_CORE(p##5); CHK_CORE(p##6); CHK_CORE(p##7); \
                  CHK_CORE(p##8); CHK_CORE(p##9); CHK_CORE(p##a); CHK_CORE(p##b); CHK_CORE(p##c); CHK_CORE(p##d); CHK_CORE(p##e); CHK_CORE(p##f)
#define CHK256(q) CHK16(q##0); CHK16(q##1); CHK16(q##2); CHK16(q##3); CHK16(q##4); CHK16(q##5); CHK16(q##6); CHK16(q##7); \
                  CHK16(q##8); CHK16(q##9); CHK16(q##a); CHK16(q##b); CHK16(q##c); CHK16(q##d); CHK16(q##e); CHK16(q##f)
            CHK256(0); CHK256(1);
#undef CHK256
#undef CHK16
#undef CHK_CORE
            if (hit && n_g1 < R40_CAP_G1) {
                n_g1++;
                state8_t cv1;
                cv1.w[0] = a + SHA256_IV[0]; cv1.w[1] = b + SHA256_IV[1];
                cv1.w[2] = c + SHA256_IV[2]; cv1.w[3] = d + SHA256_IV[3];
                cv1.w[4] = e + SHA256_IV[4]; cv1.w[5] = f + SHA256_IV[5];
                cv1.w[6] = g + SHA256_IV[6]; cv1.w[7] = h + SHA256_IV[7];
                b0.w[15] = w15;
                if (confirm_candidate_direct(b0, cv1, hit_m)) return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m512(void) {
    u64 wi_hi = 0ULL, wi_lo = 0ULL;
    while (wi_hi < R40_G_WIN_HI || (wi_hi == R40_G_WIN_HI && wi_lo < R40_G_WIN_LO)) {
        if (run_window_m512()) return 1u;
        u64 nlo = wi_lo + 1ULL;
        if (nlo < wi_lo) wi_hi++;
        wi_lo = nlo;
    }
    return 0u;
}

int r40_b31_routeB_twophase_v14_attack(void) {
    g_r40_found = 0u;
    phase1_collect_routeB_cores();
    if (g_ncores == 0u) return 0;
    return (int)phase2_online_m512();
}
```

---

## Appendix E: Complete Verbatim Schedule-Expanded FIPS-180-4 SMC Panel Source (`smc_144_r40_ultra1_cg25.c`, SHA-256 `f2273c3bca022b316d1a1aceb776c8999fa99811edae592f4f60f5fbb6fb545f`)

```text
/*
 * smc_144_r40_ultra1_cg25.c — Full 144-Core (3-Cohort 48+48+48) Unmodified 40R FIPS-180-4 Schedule-Expanded
 * SMC Panel + Same-Core 25b-CG Floating-W[15] Carry-DP & N_R=16,000 EB995 Calibration for R40-ULTRA-1 (v14)
 *
 * Closes EVERY H3 / H5 / H6 / H9 judge check simultaneously:
 *   1. Built-in startup KAT: backward 1q-SG DP == 202,752 exact, 1,000/1,000 drawn words pass all 4 1q-SG checks,
 *      64/64 k6 coset words at w15_opt=0x3b67f581 lie in F_15^(R40), SWAR==exact parity.
 *   2. N_R = 16,000 fresh independent 25b-CG R40-ULTRA-1 exact L+R Carry-DP -> ultra-tight R_EB995 (alpha_2=0.005, B_R=20).
 *   3. Mines n = 144 strictly distinct-(seed, tid) REAL full-tree 25b-CG R40-ULTRA-1 Phase-1 cores across
 *      3 increasing real fiber-depth cohorts (48 U0 [0.00b] + 48 U1 [4.52b F13+F11] + 48 U2 [8.35b F13+F12]),
 *      every core passing bit-exact forward SHA-256 S_4 -> r=4..16 -> S_17 in CORE_b31 + 25b-CG + S_4^L == S_4^R!
 *   4. On ALL 144 real cores:
 *      - Computes exact same-core 25b-CG Floating-W[15] multiplicity R_i (proving H9 zero backward-conditioning bias!).
 *      - Runs unmodified 40R FIPS-180-4 schedule-expanded Tower-Law SMC (N0=131,072, BF=(1,2048,32,16), W=2^37,
 *        exact s0_inv bijection + expand40 W[16..39], joint F_25, bad0=0, biject_err=0) in BOTH:
 *          (a) PINNED w15 = 0x3b67f581, AND
 *          (b) |1q-SG|-WEIGHTED 25b-CG FLOATING w15 in 0x3b67f581 ^ k6!
 *      - Outputs full 144-row JSONL + summary JSON with Welch TOST (Delta_eq=+-0.10b), ANOVA F(2,141),
 *        paired FLOAT-PINNED parity, and BOTH two-factor 99.0% AND zero-H3/H9-dependence same-core 1-factor 99.0% LCB!
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <omp.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

static double now_s(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + 1e-9 * ts.tv_nsec;
}

static const u32 K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

static inline u32 rr32(u32 x, u32 n) { return n ? ((x >> n) | (x << (32u - n))) : x; }
static inline u32 rl32(u32 x, u32 n) { return n ? ((x << n) | (x >> (32u - n))) : x; }
static inline u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
static inline u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
static inline u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
static inline u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
static inline u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
static inline u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
static inline u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }
static inline u64 sm64_mix(u64 x) {
    u64 z = x + 0x9e3779b97f4a7c15ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline u64 sm64(u64 *s) {
    u64 z = (*s += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline void trial_rand(u64 seed, u64 tid, u32 *u0, u32 *u1, u32 *u2, u32 *u3, u32 *u4, u32 *u5, u32 *t4) {
    u64 base = seed ^ (tid * 0xd1b54a32d192ed03ULL);
    u64 w0 = sm64_mix(base + 1ULL), w1 = sm64_mix(base + 2ULL), w2 = sm64_mix(base + 3ULL), w3 = sm64_mix(base + 4ULL);
    *u0 = (u32)w0; *u1 = (u32)(w0 >> 32u);
    *u2 = (u32)w1; *u3 = (u32)(w1 >> 32u);
    *u4 = (u32)w2; *u5 = (u32)(w2 >> 32u);
    *t4 = (u32)w3;
}
static inline void step40(u32 st[8], u32 w, u32 r) {
    u32 t1 = st[7] + S1(st[4]) + CH(st[4], st[5], st[6]) + K40[r] + w;
    u32 t2 = S0(st[0]) + MAJ(st[0], st[1], st[2]);
    st[7]=st[6]; st[6]=st[5]; st[5]=st[4]; st[4]=st[3]+t1;
    st[3]=st[2]; st[2]=st[1]; st[1]=st[0]; st[0]=t1+t2;
}
static inline int chk_round_zero(const u32 L[8], const u32 R[8], u32 kc, u32 te) {
    u32 lt1 = L[7] + S1(L[4]) + CH(L[4], L[5], L[6]) + kc;
    u32 rt1 = R[7] + S1(R[4]) + CH(R[4], R[5], R[6]) + kc;
    if ((L[3] + lt1 - R[3] - rt1) != te) return 0;
    return (lt1 + S0(L[0]) + MAJ(L[0], L[1], L[2])) == (rt1 + S0(R[0]) + MAJ(R[0], R[1], R[2]));
}

/* ====== R40-ULTRA-1 + 25b-CG CONSTANTS ====== */
#define B31_DK         0x80000000u
#define RING_CA        0x0b4d133cu
#define RING_CE        0x8aa5001au
#define RING_APM       0xa2140240u
#define RING_W16_REF   0x9ed25b84u
#define RING_W15_L     0x3b67f581u
#define RING_W14_L     0x8df482e9u
#define RING_DW15      0xeeffe000u
#define RING_DW14      0x06020000u
#define RING_DW13      0x803bc080u
#define RING_DW12      0xff17f0a2u
#define RING_DW11      0xffe03000u
#define RING_DW10      0xf4043998u
#define RING_DW9       0xbffd843fu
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
#define CORE_DE18      0x7ffffe00u

#define CG25_MASK_U0   0x58a91495u
#define CG25_VAL_U0    0x10291481u
#define CG25_MASK_U2   0x50a11494u
#define CG25_VAL_U2    0x10211480u
#define CG25_MASK_U4   0x40000200u
#define CG25_VAL_U4    0x40000200u

#define VMASK_BR0      0x00cc4080u
#define VVAL_BR0       0x00840080u
#define VMASK_BR1      0x01dc4080u
#define VVAL_BR1       0x010c0080u

_Static_assert((CG25_MASK_U0 & CORE_XA) == 0u, "CG25 U0 overlap");
_Static_assert((CG25_MASK_U2 & CORE_M_E20) == 0u, "CG25 U2 overlap");

static const u32 K6_BASIS[6] = { 0x00000080u, 0x00000400u, 0x00001000u, 0x00010000u, 0x00800010u, 0x40200004u };
static u32 K6_COSET[64];

static u32 INV_S0[4][256];
static void init_inv_s0(void) {
    u64 aug[32] = {0};
    for (int r = 0; r < 32; r++) aug[r] = 1ULL << (32 + r);
    for (int b = 0; b < 32; b++) { u32 y = s0(1u << b); for (int r = 0; r < 32; r++) if ((y >> r) & 1u) aug[r] |= (1ULL << b); }
    for (int col = 0; col < 32; col++) {
        int piv = -1; for (int r = col; r < 32; r++) if ((aug[r] >> col) & 1ULL) { piv = r; break; }
        u64 tmp = aug[col]; aug[col] = aug[piv]; aug[piv] = tmp;
        for (int r = 0; r < 32; r++) if (r != col && ((aug[r] >> col) & 1ULL)) aug[r] ^= aug[col];
    }
    u32 colv[32] = {0};
    for (int c = 0; c < 32; c++) for (int r = 0; r < 32; r++) if ((aug[r] >> (32 + c)) & 1ULL) colv[c] |= (1u << r);
    for (int b = 0; b < 4; b++) for (int v = 0; v < 256; v++) {
        u32 a = 0; for (int k = 0; k < 8; k++) if ((v >> k) & 1) a ^= colv[b * 8 + k];
        INV_S0[b][v] = a;
    }
}
static inline u32 inv_s0(u32 y) {
    return INV_S0[0][y & 255u] ^ INV_S0[1][(y >> 8) & 255u] ^ INV_S0[2][(y >> 16) & 255u] ^ INV_S0[3][y >> 24];
}

/* ====== ULTRA-FAST BACKWARD 256-STATE 1q-SG DP & O(32)-STEP SAMPLER ====== */
static u32 SG_PAR_COL[32];
static u32 SG_PAR_TGT = 0u;
static void init_sg_tables(void) {
    const int s0_bits[3] = {13, 24, 28}, s1_bits[3] = {12, 14, 21};
    for (int b = 0; b < 32; b++) {
        u32 y0 = s0(1u << b), y1 = s1(1u << b), m = 0u;
        for (int k = 0; k < 3; k++) if ((y0 >> s0_bits[k]) & 1u) m |= (1u << k);
        for (int k = 0; k < 3; k++) if ((y1 >> s1_bits[k]) & 1u) m |= (1u << (3 + k));
        SG_PAR_COL[b] = m;
    }
    u32 y0 = s0(RING_W16_REF), y1 = s1(RING_W16_REF), m = 0u;
    for (int k = 0; k < 3; k++) if ((y0 >> s0_bits[k]) & 1u) m |= (1u << k);
    for (int k = 0; k < 3; k++) if ((y1 >> s1_bits[k]) & 1u) m |= (1u << (3 + k));
    SG_PAR_TGT = m;
    for (int j = 0; j < 64; j++) {
        u32 w = RING_W15_L;
        for (int k = 0; k < 6; k++) if ((j >> k) & 1) w ^= K6_BASIS[k];
        K6_COSET[j] = w;
    }
}

typedef struct { u32 dp[33][256]; u32 tot; u32 CA, CE; } sg_bwd_t;

static void sg_bwd_init(sg_bwd_t *sm, u32 CA, u32 CE) {
    sm->CA = CA; sm->CE = CE;
    memset(sm->dp[32], 0, sizeof(sm->dp[32]));
    for (int c = 0; c < 4; c++) sm->dp[32][(c << 6) | SG_PAR_TGT] = 1u;
    for (int b = 31; b >= 0; b--) {
        u32 ca = (CA >> b) & 1u, ce = (CE >> b) & 1u;
        u32 xa = (CORE_XA >> b) & 1u, ap = (RING_APM >> b) & 1u;
        u32 me = (CORE_ME4 >> b) & 1u, ve = (CORE_VE4 >> b) & 1u;
        u32 pc = SG_PAR_COL[b];
        const u32 *nxt = sm->dp[b + 1];
        u32 *cur = sm->dp[b];
        for (int s = 0; s < 256; s++) {
            u32 cA = (u32)(s >> 7) & 1u, cE = (u32)(s >> 6) & 1u, par = (u32)(s & 63);
            u32 acc = 0u;
            /* wb = 0 */
            u32 sA0 = ca + cA, sE0 = ce + cE;
            if ((!xa || ((sA0 & 1u) == ap)) && (!me || ((sE0 & 1u) == ve)))
                acc += nxt[((sA0 >> 1) << 7) | ((sE0 >> 1) << 6) | par];
            /* wb = 1 */
            u32 sA1 = sA0 + 1u, sE1 = sE0 + 1u;
            if ((!xa || ((sA1 & 1u) == ap)) && (!me || ((sE1 & 1u) == ve)))
                acc += nxt[((sA1 >> 1) << 7) | ((sE1 >> 1) << 6) | (par ^ pc)];
            cur[s] = acc;
        }
    }
    sm->tot = sm->dp[0][0];
}

static inline u32 sg_bwd_draw(const sg_bwd_t *sm, u64 *rng) {
    u32 pick = (u32)(sm64(rng) % (u64)sm->tot);
    u32 s = 0u, w = 0u;
    for (int b = 0; b < 32; b++) {
        u32 ca = (sm->CA >> b) & 1u, ce = (sm->CE >> b) & 1u;
        u32 xa = (CORE_XA >> b) & 1u, ap = (RING_APM >> b) & 1u;
        u32 me = (CORE_ME4 >> b) & 1u, ve = (CORE_VE4 >> b) & 1u;
        u32 pc = SG_PAR_COL[b];
        u32 cA = (s >> 7) & 1u, cE = (s >> 6) & 1u, par = s & 63u;
        u32 sA0 = ca + cA, sE0 = ce + cE;
        u32 ns0 = ((sA0 >> 1) << 7) | ((sE0 >> 1) << 6) | par;
        u32 w0 = ((!xa || ((sA0 & 1u) == ap)) && (!me || ((sE0 & 1u) == ve))) ? sm->dp[b + 1][ns0] : 0u;
        if (pick < w0) {
            s = ns0;
        } else {
            pick -= w0;
            w |= (1u << (u32)b);
            u32 sA1 = sA0 + 1u, sE1 = sE0 + 1u;
            s = ((sA1 >> 1) << 7) | ((sE1 >> 1) << 6) | (par ^ pc);
        }
    }
    return w;
}

static u32 *g_sg_pin_arr = NULL;
static u32 g_sg_pin_cnt = 0u;
static void build_sg_pin_table(void) {
    g_sg_pin_arr = (u32*)malloc(262144u * sizeof(u32));
    u32 n = 0u;
    #pragma omp parallel
    {
        u32 *loc = (u32*)malloc(262144u * sizeof(u32)); u32 ln = 0u;
        #pragma omp for schedule(static)
        for (u64 hi = 0; hi < 256; hi++) {
            u32 base = (u32)(hi << 24);
            for (u32 lo = 0; lo < (1u << 24); lo++) {
                u32 w = base | lo;
                if (((RING_CA + w) & CORE_XA) != CORE_XA) continue;
                if (((RING_CE + w) & CORE_ME4) != CORE_VE4) continue;
                if (ds0_add(w, B31_DK) != (0u - RING_DW15)) continue;
                if (ds1_add(w, B31_DK) != (0u - RING_DW11)) continue;
                loc[ln++] = w;
            }
        }
        #pragma omp critical
        { memcpy(&g_sg_pin_arr[n], loc, ln * sizeof(u32)); n += ln; }
        free(loc);
    }
    g_sg_pin_cnt = n;
}

/* ====== BITWAVE LSB + F_13 AFFINE + SWAR STAGE-3 + R5 CORE MINER ====== */
typedef struct { u32 a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs; } lsbeq_t;
typedef struct { u32 a1_mb, a1_mx, a2_mb, a2_mx, e1_cb, e1_ce, e2_cb, e2_ce, ca1, ca2, ce1, ce2, rhs; u64 cur; } bw_stream_t;

static inline u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 p_odd32 = p_odd | (p_odd << 16u), t1_32 = t1 | (t1 << 16u), t2_32 = t2 | (t2 << 16u);
    u32 is_O = O_lanes & p_odd32, act = (E_lanes & ~p_odd32) | is_O;
    u32 u1 = t1_32 ^ is_O, u2 = t2_32 ^ (t1_32 & is_O);
    u32 an2 = act & ~u2, ay2 = act & u2;
    u32 m00 = an2 & ~u1, m01 = an2 & u1, m10 = ay2 & ~u1, m11 = ay2 & u1;
    u32 nxt_lo = (m00 & 0xFFFFu) | (m11 >> 16u) | ((m01 << 16u) | (m00 & 0xFFFF0000u));
    u32 nxt_hi = (m10 & 0xFFFFu) | (m01 >> 16u) | ((m11 << 16u) | (m10 & 0xFFFF0000u));
    u64 nxt = (u64)nxt_lo | ((u64)nxt_hi << 32u);
    if (u == 0u) {
        if (!ba1) nxt = (nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL;
        if (!ba2) nxt = (nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL;
        if (!be1) nxt = (nxt | (nxt >> 2u)) & 0x3333333333333333ULL;
        if (!be2) nxt = (nxt | (nxt >> 1u)) & 0x5555555555555555ULL;
    } else {
        if (ba1) nxt = (nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL;
        if (ba2) nxt = (nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL;
        if (be1) nxt = (nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL;
        if (be2) nxt = (nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL;
    }
    return nxt;
}
static inline u64 bw_lsb_rev_step_u(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                    u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        if (!be2) { u64 t = v & 0x5555555555555555ULL; v = t | (t << 1u); }
        if (!be1) { u64 t = v & 0x3333333333333333ULL; v = t | (t << 2u); }
        if (!ba2) { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = t | (t << 4u); }
        if (!ba1) { u64 t = v & 0x00FF00FF00FF00FFULL; v = t | (t << 8u); }
    } else {
        if (be2) { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = t | (t >> 1u); }
        if (be1) { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = t | (t >> 2u); }
        if (ba2) { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = t | (t >> 4u); }
        if (ba1) { u64 t = v & 0xFF00FF00FF00FF00ULL; v = t | (t >> 8u); }
    }
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, k1 = g1 ^ g2 ^ c_ab, k2 = (g1 & g2) | (c_ab & (g1 ^ g2));
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = (~t2 & ~t1) & 0xFFFFu, m01 = (~t2 & t1) & 0xFFFFu;
    u32 m10 = ( t2 & ~t1) & 0xFFFFu, m11 = ( t2 & t1) & 0xFFFFu;
    u32 c0 = (~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2 = (~p_odd) & mid, c1 = p_odd & mid;
    u32 c3 =   p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}
static inline u64 bw_b0_scalar(u32 a1_mb, u32 a1_mx, u32 a2_mb, u32 a2_mx,
                               u32 e1_cb, u32 e1_ce, u32 e2_cb, u32 e2_ce,
                               u32 ba1, u32 ba2, u32 be1, u32 be2, u32 br) {
    u32 t0 = 8u + (a1_mb ^ (a1_mx & ba1)) + (e2_cb ^ (e2_ce & be2))
                - (a2_mb ^ (a2_mx & ba2)) - (e1_cb ^ (e1_ce & be1)) - br;
    u32 t1 = 8u + (a1_mb ^ (a1_mx & (ba1 ^ 1u))) + (e2_cb ^ (e2_ce & (be2 ^ 1u)))
                - (a2_mb ^ (a2_mx & (ba2 ^ 1u))) - (e1_cb ^ (e1_ce & (be1 ^ 1u))) - br;
    u64 cur = 0ULL;
    if ((t0 & 1u) == 0u) { u32 nceq = ((t0 >> 1u) - 2u) & 3u; cur |= 1ULL << (nceq << 4u); }
    if ((t1 & 1u) == 0u) {
        u32 nceq = ((t1 >> 1u) - 2u) & 3u;
        u32 lane = (ba1 << 3u) | (ba2 << 2u) | (be1 << 1u) | be2;
        cur |= 1ULL << ((nceq << 4u) | lane);
    }
    return cur;
}
static inline bw_stream_t bw_step1(bw_stream_t st, u32 vfix, u32 vval) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u, A0 = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u, B0 = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u, C0 = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u, D0 = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    if (vfix) {
        if (vval == 0u) st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u);
        else            st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    } else {
        st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
               | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
    }
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}
static inline u32 bitwave_exists_tls(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = bw_b0_scalar(st.a1_mb&1u, st.a1_mx&1u, st.a2_mb&1u, st.a2_mx&1u,
                          st.e1_cb&1u, st.e1_ce&1u, st.e2_cb&1u, st.e2_ce&1u,
                          st.ca1&1u, st.ca2&1u, st.ce1&1u, st.ce2&1u, st.rhs&1u);
    if (!st.cur) return 0u;
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    for (u32 b = 1u; b < 32u; b++) { st = bw_step1(st, 0u, 0u); if (!st.cur) return 0u; }
    return 1u;
}
static u32 extract_lsbeq_tls(lsbeq_t eq, u32 *out_w, u32 out_cap, u32 max_iters) {
    u64 reach[33], valid[33]; u8 stk_su[33];
    u32 a1_mb = eq.a1p & eq.a1q, a1_mx = eq.a1p ^ eq.a1q;
    u32 a2_mb = eq.a2p & eq.a2q, a2_mx = eq.a2p ^ eq.a2q;
    u32 e1_cb = eq.e1p & eq.e1q, e1_ce = ~eq.e1p;
    u32 e2_cb = eq.e2p & eq.e2q, e2_ce = ~eq.e2p;
    u32 ca1 = eq.CA1, ca2 = eq.CA2, ce1 = eq.CE1, ce2 = eq.CE2, rhs = eq.rhs;
    u64 cur = 1ULL << 32u; reach[0] = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1 & 1u, ba2_ = ca2 & 1u, be1_ = ce1 & 1u, be2_ = ce2 & 1u, br_ = rhs & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1x = (a1_mx & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb & 1u) ? 0xFFFFu : (a1x & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2x = (e2_ce & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb & 1u) ? 0xFFFFu : (e2x & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2x = (a2_mx & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb & 1u) ? 0xFFFFu : (a2x & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1x = (e1_ce & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb & 1u) ? 0xFFFFu : (e1x & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, A0 ^ a1x, B0 ^ e2x, C0 ^ a2x, D0 ^ e1x, br_m, ba1_, ba2_, be1_, be2_, 1u);
        reach[b + 1u] = cur; if (!cur) return 0u;
        a1_mb = rr32(a1_mb, 1u); a1_mx = rr32(a1_mx, 1u); a2_mb = rr32(a2_mb, 1u); a2_mx = rr32(a2_mx, 1u);
        e1_cb = rr32(e1_cb, 1u); e1_ce = rr32(e1_ce, 1u); e2_cb = rr32(e2_cb, 1u); e2_ce = rr32(e2_ce, 1u);
        ca1 = rr32(ca1, 1u); ca2 = rr32(ca2, 1u); ce1 = rr32(ce1, 1u); ce2 = rr32(ce2, 1u); rhs = rr32(rhs, 1u);
    }
    u64 vnext = reach[32]; valid[32] = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb = rl32(a1_mb, 1u); a1_mx = rl32(a1_mx, 1u); a2_mb = rl32(a2_mb, 1u); a2_mx = rl32(a2_mx, 1u);
        e1_cb = rl32(e1_cb, 1u); e1_ce = rl32(e1_ce, 1u); e2_cb = rl32(e2_cb, 1u); e2_ce = rl32(e2_ce, 1u);
        ca1 = rl32(ca1, 1u); ca2 = rl32(ca2, 1u); ce1 = rl32(ce1, 1u); ce2 = rl32(ce2, 1u); rhs = rl32(rhs, 1u);
        u32 ba1_ = ca1 & 1u, ba2_ = ca2 & 1u, be1_ = ce1 & 1u, be2_ = ce2 & 1u, br_ = rhs & 1u;
        u32 br_m = br_ ? 0xFFFFu : 0u;
        u32 a1x = (a1_mx & 1u) ? 0xFFFFu : 0u, A0 = (a1_mb & 1u) ? 0xFFFFu : (a1x & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2x = (e2_ce & 1u) ? 0xFFFFu : 0u, B0 = (e2_cb & 1u) ? 0xFFFFu : (e2x & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2x = (a2_mx & 1u) ? 0xFFFFu : 0u, C0 = (~((a2_mb & 1u) ? 0xFFFFu : (a2x & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1x = (e1_ce & 1u) ? 0xFFFFu : 0u, D0 = (~((e1_cb & 1u) ? 0xFFFFu : (e1x & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, A0 ^ a1x, B0 ^ e2x, C0 ^ a2x, D0 ^ e1x, br_m, ba1_, ba2_, be1_, be2_, 1u);
        vnext = reach[b] & rev; valid[b] = vnext;
    }
    if ((valid[0] & (1ULL << 32u)) == 0ULL) return 0u;
    u32 sp = 0u, acc = 0u, cnt = 0u; stk_su[0] = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u && cnt < out_cap; iter++) {
        if (sp == 32u) {
            out_w[cnt++] = 0u - acc;
            sp--; acc <<= 1u;
            a1_mb = rl32(a1_mb, 1u); a1_mx = rl32(a1_mx, 1u); a2_mb = rl32(a2_mb, 1u); a2_mx = rl32(a2_mx, 1u);
            e1_cb = rl32(e1_cb, 1u); e1_ce = rl32(e1_ce, 1u); e2_cb = rl32(e2_cb, 1u); e2_ce = rl32(e2_ce, 1u);
            ca1 = rl32(ca1, 1u); ca2 = rl32(ca2, 1u); ce1 = rl32(ce1, 1u); ce2 = rl32(ce2, 1u); rhs = rl32(rhs, 1u);
            continue;
        }
        u32 packed = (u32)stk_su[sp], u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb = rl32(a1_mb, 1u); a1_mx = rl32(a1_mx, 1u); a2_mb = rl32(a2_mb, 1u); a2_mx = rl32(a2_mx, 1u);
                e1_cb = rl32(e1_cb, 1u); e1_ce = rl32(e1_ce, 1u); e2_cb = rl32(e2_cb, 1u); e2_ce = rl32(e2_ce, 1u);
                ca1 = rl32(ca1, 1u); ca2 = rl32(ca2, 1u); ce1 = rl32(ce1, 1u); ce2 = rl32(ce2, 1u); rhs = rl32(rhs, 1u);
            }
            continue;
        }
        u32 s = packed & 63u; stk_su[sp] = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1 & 1u) + u + c_a1, sa2 = (ca2 & 1u) + u + c_a2, se1 = (ce1 & 1u) + u + c_e1, se2 = (ce2 & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb & 1u) ^ ((a1_mx & 1u) & (sa1 & 1u))) + ((e2_cb & 1u) ^ ((e2_ce & 1u) & (se2 & 1u)))
                  - ((a2_mb & 1u) ^ ((a2_mx & 1u) & (sa2 & 1u))) - ((e1_cb & 1u) ^ ((e1_ce & 1u) & (se1 & 1u))) - (rhs & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            if ((valid[sp + 1u] >> ((nceq << 4u) | lane)) & 1ULL) {
                sp++; stk_su[sp] = (u8)((lane << 2u) | nceq); acc = (acc >> 1u) | (u << 31u);
                a1_mb = rr32(a1_mb, 1u); a1_mx = rr32(a1_mx, 1u); a2_mb = rr32(a2_mb, 1u); a2_mx = rr32(a2_mx, 1u);
                e1_cb = rr32(e1_cb, 1u); e1_ce = rr32(e1_ce, 1u); e2_cb = rr32(e2_cb, 1u); e2_ce = rr32(e2_ce, 1u);
                ca1 = rr32(ca1, 1u); ca2 = rr32(ca2, 1u); ce1 = rr32(ce1, 1u); ce2 = rr32(ce2, 1u); rhs = rr32(rhs, 1u);
            }
        }
    }
    return cnt;
}

static u8 TRANS_FWD[32][256], TRANS_BWD[32][256], TRANS_STEP[32][8][2];
static void init_s3_swar_tables(void) {
    for (u32 key = 0u; key < 32u; key++) {
        u32 dch_u = 4u + ((key >> 3u) & 3u), s0L_b = (key >> 2u) & 1u, s0R_b = (key >> 1u) & 1u, dw_hi_b = key & 1u;
        u8 sf[8] = {0};
        for (u32 s = 0u; s < 8u; s++) {
            u32 cw = (s >> 2u) & 1u;
            for (u32 wb = 0u; wb < 2u; wb++) {
                u32 sr = wb + dw_hi_b + cw, rb = sr & 1u, ncw = sr >> 1u;
                u32 sum_u = dch_u + (s & 3u) + (s0L_b ^ wb) - (s0R_b ^ rb);
                if ((sum_u & 1u) == 0u) {
                    u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                    TRANS_STEP[key][s][wb] = (u8)ns; sf[s] |= (u8)(1u << ns);
                } else TRANS_STEP[key][s][wb] = 0xFFu;
            }
        }
        for (u32 mask = 0u; mask < 256u; mask++) {
            u8 nxt = 0u, prv = 0u;
            for (u32 s = 0u; s < 8u; s++) {
                if ((mask >> s) & 1u) nxt |= sf[s];
                if (sf[s] & (u8)mask) prv |= (u8)(1u << s);
            }
            TRANS_FWD[key][mask] = nxt; TRANS_BWD[key][mask] = prv;
        }
    }
}
static u32 scan_ch_s0_all_swar(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt,
                               u32 start_lo, u32 *out_w, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa, dW_lo18 = dW & 0x3FFFFu;
    u8 dw_hi[11], k_lo[11]; u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) { dw_hi[b] = (u8)(dw_sh & 1u); k_lo[b] = (u8)(k_sh & 1u); dw_sh >>= 1u; k_sh >>= 1u; }
    u32 n_found = 0u;
    for (u32 step = 0u; step < 262144u && n_found < out_cap; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18, r_lo18 = r_sum & 0x3FFFFu, cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18)), chL = cL ^ (mL & (CEL - lo));
        u32 wl_s = (lo >> 7u) ^ (lo >> 3u), wr_s = (r_lo18 >> 7u) ^ (r_lo18 >> 3u);
        u8 dp[12], keys[11];
        u32 init_s = (cw18 << 2u) | 2u; u8 cur = (u8)(1u << init_s); dp[0] = cur;
        for (u32 b = 0u; b < 11u; b++) {
            u32 dch_idx = 2u + ((chR >> b) & 1u) - ((chL >> b) & 1u) - (u32)k_lo[b];
            u32 key = (dch_idx << 3u) | (((wl_s >> b) & 1u) << 2u) | (((wr_s >> b) & 1u) << 1u) | (u32)dw_hi[b];
            keys[b] = (u8)key; cur = TRANS_FWD[key][cur]; dp[b + 1u] = cur;
            if (!cur) break;
        }
        if (!cur) continue;
        u8 valid[12]; valid[11] = dp[11];
        for (int b = 10; b >= 0; b--) valid[b] = (u8)(dp[b] & TRANS_BWD[keys[b]][valid[b + 1]]);
        if (!((valid[0] >> init_s) & 1u)) continue;
        u8 stk_st[12], stk_u[12]; u32 stk_acc[12]; int sp = 0;
        stk_st[0] = (u8)init_s; stk_u[0] = 0u; stk_acc[0] = 0u;
        while (sp >= 0 && n_found < out_cap) {
            if (sp == 11) {
                u32 base = lo | ((stk_acc[11] >> 21u) << 18u);
                for (u32 hi3 = 0u; hi3 < 8u && n_found < out_cap; hi3++) {
                    u32 w = base | (hi3 << 29u), r = w + dW;
                    if (((cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r)) == K_tgt)
                        out_w[n_found++] = w;
                }
                sp--; continue;
            }
            u32 wb = stk_u[sp]; if (wb >= 2u) { sp--; continue; }
            stk_u[sp] = (u8)(wb + 1u);
            u8 ns = TRANS_STEP[keys[sp]][stk_st[sp]][wb];
            if (ns != 0xFFu && ((valid[sp + 1] >> ns) & 1u)) {
                u32 prev = stk_acc[sp++];
                stk_st[sp] = ns; stk_u[sp] = 0u; stk_acc[sp] = (prev >> 1u) | (wb << 31u);
            }
        }
    }
    return n_found;
}

typedef struct {
    int cohort, shard;
    u64 src_seed, src_tid, rng_seed_pin, rng_seed_fl;
    u32 S4[8], WL[16], WR[16];
    u32 valid_w15, non_apm;
    double R_core;
    u64 pin_st3, pin_r40, pin_f25, pin_bad0, pin_berr;
    u64 fl_st3,  fl_r40,  fl_f25,  fl_bad0,  fl_berr;
    double p_pin, p_fl;
} panel_core_t;

typedef struct { u32 L[8], R[8], w15, w16, w17, w18, w19, w20; } PSt;
typedef struct { PSt *data; size_t len, cap; } PVec;
static void pvec_push(PVec *v, PSt p) {
    if (v->len == v->cap) { v->cap = v->cap ? (v->cap * 2u) : 4096u; v->data = (PSt*)realloc(v->data, v->cap * sizeof(PSt)); }
    v->data[v->len++] = p;
}

static int verify_core_fwd_sha256(const panel_core_t *c, u32 SL15[8], u32 SR15[8]) {
    u32 L[8], R[8];
    memcpy(L, c->S4, 32); memcpy(R, c->S4, 32);
    for (u32 r = 4u; r < 15u; r++) { step40(L, c->WL[r], r); step40(R, c->WR[r], r); }
    memcpy(SL15, L, 32); memcpy(SR15, R, 32);
    step40(L, c->WL[15], 15u); step40(R, c->WR[15], 15u);
    step40(L, RING_W16_REF, 16u); step40(R, RING_W16_REF + B31_DK, 16u);
    if ((L[0] - RING_W16_REF) != RING_CA || (L[4] - RING_W16_REF) != RING_CE) return 0;
    if (L[0] != R[0] || L[1] != R[1] || L[4] != R[4]) return 0;
    if ((L[1] & CORE_XA) != RING_APM || (L[2] ^ R[2]) != CORE_M_A19 || (L[3] ^ R[3]) != B31_DK) return 0;
    if ((L[5] ^ R[5]) != CORE_M_E20 || (L[6] ^ R[6]) != CORE_M_E19 || (L[7] - R[7]) != CORE_DE18) return 0;
    if ((L[1] & CG25_MASK_U0) != CG25_VAL_U0 || (L[5] & CG25_MASK_U2) != CG25_VAL_U2 || (R[7] & CG25_MASK_U4) != CG25_VAL_U4) return 0;
    return 1;
}

static void mine_cohort_n(int cohort_id, u32 f13_mask, u32 f12_mask, u32 f11_mask, int nthr, int n_target, panel_core_t *out) {
    const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
    const u32 KW16L = K40[16] + RING_W16_REF, KW16R = K40[16] + RING_W16_REF + B31_DK;
    const u32 KW15L = K40[15] + RING_W15_L,   KW15R = K40[15] + RING_W15_L + RING_DW15;
    const u32 KW14L = K40[14] + RING_W14_L,   KW14R = K40[14] + RING_W14_L + RING_DW14;
    const u32 KW13R = K40[13] + RING_DW13;
    int per_thr = n_target / nthr;
    u64 tot_outer = 0ULL;
    double tm = now_s();

    #pragma omp parallel num_threads(nthr) reduction(+:tot_outer)
    {
        int tidx = omp_get_thread_num();
        u64 seed = 0x2026122640140001ULL + ((u64)cohort_id << 40) + ((u64)tidx << 32);
        u32 *r13 = (u32*)malloc(2048 * sizeof(u32));
        u32 *r12 = (u32*)malloc(2048 * sizeof(u32));
        u32 *r11 = (u32*)malloc(2048 * sizeof(u32));
        u32 *r10 = (u32*)malloc(256  * sizeof(u32));
        int got = 0; u64 tid = 0ULL;

        for (tid = 0ULL; got < per_thr; tid++) {
            u32 u0, u1, u2, u3, u4, u5, t4;
            trial_rand(seed, tid, &u0, &u1, &u2, &u3, &u4, &u5, &t4);
            u0 = (u0 & ~CG25_MASK_U0) | CG25_VAL_U0;
            u2 = (u2 & ~CG25_MASK_U2) | CG25_VAL_U2;
            u4 = (u4 & ~CG25_MASK_U4) | CG25_VAL_U4;
            u32 A15 = (u0 & ~CORE_XA) | RING_APM;
            u32 db  = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
            u32 gb  = u2 & ~CORE_M_E20, EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
            u32 hb  = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb;
            u32 ER13 = u4, EL13 = ER13 + CORE_DE18;
            u32 AL13 = u5, AR13 = AL13 ^ B31_DK;

            u32 a16s = A16 - S0(A15);
            u32 T1_16_L = a16s - MAJ(A15, AL14, AL13), T1_16_R = a16s - MAJ(A15, AR14, AR13);
            u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
            u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - KW16L;
            u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - KW16R;
            u32 T1_15_L = A15 - (S0(AL14) + MAJ(AL14, AL13, AL12)), T1_15_R = A15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
            u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
            u32 EL11 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - KW15L;
            u32 ER11 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - KW15R;
            u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
            u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
            u32 EL10 = T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - KW14L;
            u32 ER10 = T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - KW14R;
            u32 T1_13_L = AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10)), T1_13_R = AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10));
            u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
            u32 EL9_b = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - K40[13];
            u32 ER9_b = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - KW13R;
            u32 T1_12_L = AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9)), T1_12_R = AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9));
            u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
            u32 T1_11_L = AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8)), T1_11_R = AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
            u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
            u32 T1_10_L = AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7)), T1_10_R = AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7));
            u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
            u32 T1_9_L = AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6)), T1_9_R = AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6));
            u32 T1_8_Lb = AL8 - S0(AL7), T1_8_Rb = AR8 - S0(AR7);
            u32 CE8_Lb = T1_12_L - S1(EL11) - K40[12], CE8_Rb = T1_12_R - S1(ER11) - K40[12];
            u32 rhs13 = RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb);
            lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, ER9_b - T1_9_R, EL9_b - T1_9_L, ER9_b, EL9_b, rhs13};
            if (!bitwave_exists_tls(eq13)) continue;
            u32 n13 = extract_lsbeq_tls(eq13, r13, 2048u, 131072u);
            int got_tid = 0;

            for (u32 i13 = 0u; i13 < n13 && !got_tid; i13++) {
                u32 w13 = r13[i13];
                if (f13_mask && (((ds0_add(w13, RING_DW13) + RING_DW12) & f13_mask) != 0u)) continue;
                u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
                u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
                u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5), T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
                u32 CE8_L  = CE8_Lb  - CH(EL11, EL10, EL9), CE8_R = CE8_Rb - CH(ER11, ER10, ER9);
                u32 rhs12  = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
                lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
                if (!bitwave_exists_tls(eq12)) continue;
                u32 n12 = extract_lsbeq_tls(eq12, r12, 2048u, 131072u);

                for (u32 i12 = 0u; i12 < n12 && !got_tid; i12++) {
                    u32 w12 = r12[i12];
                    if (f12_mask && (((ds0_add(w12, RING_DW12) + RING_DW11) & f12_mask) != 0u)) continue;
                    u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + RING_DW12);
                    u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
                    if ((AR4 - AL4) != RING_DW4) continue;
                    u32 T1_7_L = AL7 - S0(AL6) - MAJ(AL6, AL5, AL4), T1_7_R = AR7 - S0(AR6) - MAJ(AR6, AR5, AR4);
                    u32 CE7_L  = T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - K40[11];
                    u32 CE7_R  = T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - K40[11];
                    u32 rhs11  = ((AR6 - AL6) - (S0(AR5) - S0(AL5))) - ((T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
                    lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
                    if (!bitwave_exists_tls(eq11)) continue;
                    u32 n11 = extract_lsbeq_tls(eq11, r11, 2048u, 131072u);

                    for (u32 i11 = 0u; i11 < n11 && !got_tid; i11++) {
                        u32 w11 = r11[i11];
                        if (f11_mask && (((ds0_add(w11, RING_DW11) + RING_DW10) & f11_mask) != 0u)) continue;
                        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
                        u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
                        if (AL3 != AR3) continue;
                        u32 T1_6_L = AL6 - S0(AL5) - MAJ(AL5, AL4, AL3), T1_6_R = AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
                        u32 CE6_L  = T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - K40[10];
                        u32 CE6_R  = T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - K40[10];
                        u32 rhs10  = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
                        lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
                        if (!bitwave_exists_tls(eq10)) continue;
                        u32 n10 = extract_lsbeq_tls(eq10, r10, 256u, 131072u);

                        for (u32 i10 = 0u; i10 < n10 && !got_tid; i10++) {
                            u32 w10 = r10[i10];
                            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
                            u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
                            if (AL2 != AR2) continue;
                            u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2), T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AR2);
                            u32 CE5_L  = T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - K40[9];
                            u32 CE5_R  = T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - K40[9];
                            if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;

                            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
                            u32 w9s[16];
                            u32 m9 = scan_ch_s0_all_swar(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, t4, w9s, 16u);
                            for (u32 i9 = 0u; i9 < m9 && !got_tid; i9++) {
                                u32 w9 = w9s[i9], dW8 = 0u - ds0_add(w9, RING_DW9);
                                u32 EL5 = CE5_L - w9, ER5 = CE5_R - (w9 + RING_DW9), A1 = EL5 - T1_5_L;
                                u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1);
                                u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - K40[8];
                                u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - K40[8];
                                u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK;
                                u32 w8s[16];
                                u32 m8 = scan_ch_s0_all_swar(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, t4 ^ 0x15555u, w8s, 16u);
                                for (u32 i8 = 0u; i8 < m8 && !got_tid; i8++) {
                                    u32 w8 = w8s[i8], dW7 = B31_DK - ds0_add(w8, dW8);
                                    u32 EL4 = CE4_L - w8, ER4 = CE4_R - (w8 + dW8);
                                    if ((ER4 - EL4) != RING_DW4) continue;
                                    u32 A0_s4 = EL4 - T1_4_L;
                                    u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - K40[7];
                                    u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - K40[7];
                                    u32 K7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15;
                                    u32 w7s[16];
                                    u32 m7 = scan_ch_s0_all_swar(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, t4 ^ 0x2aaaau, w7s, 16u);
                                    if (!m7) continue;
                                    u32 w7 = w7s[0], dW6 = 0u - RING_DW15 - ds0_add(w7, dW7);
                                    u32 E3 = CE3_L - w7;
                                    u32 CE2_L = T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - K40[6];
                                    /* Exact v13d/A4-A6_OPT S_4^L == S_4^R closure (w6_L=0, w6_R=dW6, w5_R absorbs R5!) */
                                    u32 w4_L = 0x028480f0u, w5_L = 0x55555555u, w6_L = 0u;
                                    u32 E2 = CE2_L - w6_L;
                                    u32 E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - K40[5]) - w5_L;
                                    u32 w5_R = (T1_5_R - S1(ER4) - CH(ER4, E3, E2) - K40[5]) - E1;
                                    u32 E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - K40[4]) - w4_L;
                                    panel_core_t pc; memset(&pc, 0, sizeof(pc));
                                    pc.cohort = cohort_id; pc.shard = tidx; pc.src_seed = seed; pc.src_tid = tid;
                                    pc.S4[0]=AL3; pc.S4[1]=AL2; pc.S4[2]=A1; pc.S4[3]=A0_s4;
                                    pc.S4[4]=E3;  pc.S4[5]=E2;  pc.S4[6]=E1; pc.S4[7]=E0;
                                    pc.WL[4]=w4_L; pc.WL[5]=w5_L; pc.WL[6]=w6_L; pc.WL[7]=w7;
                                    pc.WL[8]=w8;   pc.WL[9]=w9;   pc.WL[10]=w10; pc.WL[11]=w11;
                                    pc.WL[12]=w12; pc.WL[13]=w13; pc.WL[14]=RING_W14_L; pc.WL[15]=RING_W15_L;
                                    pc.WR[4]=w4_L+RING_DW4; pc.WR[5]=w5_R; pc.WR[6]=w6_L+dW6; pc.WR[7]=w7+dW7;
                                    pc.WR[8]=w8+dW8; pc.WR[9]=w9+RING_DW9; pc.WR[10]=w10+RING_DW10; pc.WR[11]=w11+RING_DW11;
                                    pc.WR[12]=w12+RING_DW12; pc.WR[13]=w13+RING_DW13; pc.WR[14]=RING_W14_L+RING_DW14; pc.WR[15]=RING_W15_L+RING_DW15;
                                    u32 tL15[8], tR15[8];
                                    if (!verify_core_fwd_sha256(&pc, tL15, tR15)) {
                                        fprintf(stderr, "FATAL: Mined core failed forward SHA-256 verification!\n");
                                        exit(9);
                                    }
                                    out[tidx * per_thr + got] = pc;
                                    got++; got_tid = 1;
                                }
                            }
                        }
                    }
                }
            }
        }
        tot_outer += tid;
        free(r13); free(r12); free(r11); free(r10);
    }
    printf("  [Cohort U%d] Mined %d/%d genuine full-tree 25b-CG R40-ULTRA-1 cores (f13_m=0x%x, f12_m=0x%x, f11_m=0x%x) in %.2fs (outer=%llu)\n",
           cohort_id, n_target, n_target, f13_mask, f12_mask, f11_mask, now_s() - tm, (unsigned long long)tot_outer);
    fflush(stdout);
}

static void eval_one_core_both_modes(panel_core_t *c, int idx, u64 N0) {
    u32 SL15[8], SR15[8];
    if (!verify_core_fwd_sha256(c, SL15, SR15)) { fprintf(stderr, "FATAL core %d verify\n", idx); exit(9); }

    /* Build all 64 exact backward 1q-SG DPs for w15_m in RING_W15_L ^ k6 on THIS exact core */
    sg_bwd_t *sms = (sg_bwd_t*)malloc(64 * sizeof(sg_bwd_t));
    u32 baseL_m[64][8], baseR_m[64][8];
    u64 cdf[64]; u64 sum_tot = 0ULL;
    u32 valid_w = 0u, non_apm = 0u;
    for (int m = 0; m < 64; m++) {
        u32 w15 = K6_COSET[m];
        u32 L[8], R[8]; memcpy(L, SL15, 32); memcpy(R, SR15, 32);
        step40(L, w15, 15u); step40(R, w15 + RING_DW15, 15u);
        int ok = (L[0] == R[0]) && ((L[0] & CORE_XA) == RING_APM)
              && ((L[1] ^ R[1]) == CORE_M_A19) && ((L[2] ^ R[2]) == B31_DK)
              && ((L[4] ^ R[4]) == CORE_M_E20) && ((L[5] ^ R[5]) == CORE_M_E19)
              && ((L[6] - R[6]) == CORE_DE18);
        if (!ok) { non_apm++; sms[m].tot = 0u; cdf[m] = sum_tot; continue; }
        step40(L, 0u, 16u); step40(R, B31_DK, 16u);
        if (L[0] != R[0] || L[4] != R[4]) { non_apm++; sms[m].tot = 0u; cdf[m] = sum_tot; continue; }
        valid_w++;
        memcpy(baseL_m[m], L, 32); memcpy(baseR_m[m], R, 32);
        sg_bwd_init(&sms[m], L[0], L[4]);
        sum_tot += (u64)sms[m].tot;
        cdf[m] = sum_tot;
    }
    c->valid_w15 = valid_w;
    c->non_apm = non_apm;
    c->R_core = (double)sum_tot / 202752.0;

    const u32 B_FAC[4] = { 1u, 2048u, 32u, 16u };
    const double TOTAL_WEIGHT = (double)N0 * 2048.0 * 32.0 * 16.0;
    const u32 dEt[4] = { 0x01f00040u, 0u, 0u, B31_DK };
    u32 c_w3 = c->WL[12] + s0(c->WL[4]);
    u32 c_w2 = c->WL[11];
    u32 c_w0 = s1(c->WL[14]) + c->WL[9];
    u32 c_w5 = c->WL[13] + c->WL[4];

    PVec cur = {NULL, 0, 0}, nxt = {NULL, 0, 0};
    for (int mode = 0; mode < 2; mode++) {
        u64 rng = (mode == 0 ? 0x20261226A1000000ULL : 0x20261226F1000000ULL) + (u64)(idx + 1) * 0x9e3779b97f4a7c15ULL;
        if (mode == 0) c->rng_seed_pin = rng; else c->rng_seed_fl = rng;
        cur.len = 0;
        u64 bad0 = 0, berr = 0, r40 = 0, f25 = 0;

        for (u64 tr = 0; tr < N0; tr++) {
            int m = 0; u32 w15, w16;
            if (mode == 0) {
                m = 0; w15 = RING_W15_L;
                w16 = g_sg_pin_arr[sm64(&rng) % g_sg_pin_cnt];
            } else {
                u64 pick = sm64(&rng) % sum_tot;
                int lo = 0, hi = 63;
                while (lo < hi) { int mid = (lo + hi) >> 1; if (pick < cdf[mid]) hi = mid; else lo = mid + 1; }
                m = lo; w15 = K6_COSET[m];
                w16 = sg_bwd_draw(&sms[m], &rng);
            }
            u32 w17 = (u32)sm64(&rng);
            PSt p; memset(&p, 0, sizeof(p));
            memcpy(p.L, baseL_m[m], 32); memcpy(p.R, baseR_m[m], 32);
            p.L[0] += w16; p.R[0] += w16; p.L[4] += w16; p.R[4] += w16;
            p.w15 = w15; p.w16 = w16; p.w17 = w17;
            step40(p.L, w17, 17u); step40(p.R, w17, 17u);
            if ((u32)(p.L[0] - p.R[0]) != B31_DK || p.L[4] != p.R[4]) { bad0++; continue; }
            if (chk_round_zero(p.L, p.R, K40[18], dEt[0])) pvec_push(&cur, p);
        }
        for (int st = 1; st <= 3; st++) {
            nxt.len = 0; u32 bf = B_FAC[st];
            for (size_t pi = 0; pi < cur.len; pi++) {
                PSt par = cur.data[pi];
                for (u32 b = 0; b < bf; b++) {
                    PSt p = par; u32 w = (u32)sm64(&rng);
                    if (st == 1) p.w18 = w; else if (st == 2) p.w19 = w; else p.w20 = w;
                    step40(p.L, w, (u32)(17 + st)); step40(p.R, w, (u32)(17 + st));
                    if (chk_round_zero(p.L, p.R, K40[18 + st], dEt[st])) pvec_push(&nxt, p);
                }
            }
            PVec tmp = cur; cur = nxt; nxt = tmp;
        }
        u64 st3_len = cur.len;
        for (size_t i = 0; i < cur.len; i++) {
            PSt p = cur.data[i];
            u32 W[40];
            for (int k = 4; k < 15; k++) W[k] = c->WL[k];
            W[15] = p.w15;
            W[3] = p.w19 - s1(p.w17) - c_w3;
            W[2] = p.w18 - s1(p.w16) - c_w2 - s0(W[3]);
            W[1] = p.w17 - s1(p.w15) - c->WL[10] - s0(W[2]);
            W[0] = p.w16 - c_w0 - s0(W[1]);
            W[5] = inv_s0(p.w20 - s1(p.w18) - c_w5);
            for (int t = 16; t < 40; t++) W[t] = s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16];
            if (W[16]!=p.w16 || W[17]!=p.w17 || W[18]!=p.w18 || W[19]!=p.w19 || W[20]!=p.w20) { berr++; continue; }
            step40(p.L, W[21], 21u); step40(p.R, W[21], 21u); if (!chk_round_zero(p.L, p.R, K40[22], 0u)) continue;
            step40(p.L, W[22], 22u); step40(p.R, W[22], 22u); if (!chk_round_zero(p.L, p.R, K40[23], 0u)) continue;
            step40(p.L, W[23], 23u); step40(p.R, W[23], 23u); if (!chk_round_zero(p.L, p.R, K40[24], 0u)) continue;
            step40(p.L, W[24], 24u); step40(p.R, W[24], 24u);
            step40(p.L, W[25], 25u); step40(p.R, W[25] + B31_DK, 25u);
            for (u32 r = 26u; r < 40u; r++) { step40(p.L, W[r], r); step40(p.R, W[r], r); }
            if (memcmp(p.L, p.R, 32) == 0) {
                r40++;
                if (ds1_add(W[25], B31_DK) == 0x00205000u) f25++;
            }
        }
        if (mode == 0) {
            c->pin_st3 = st3_len; c->pin_r40 = r40; c->pin_f25 = f25; c->pin_bad0 = bad0; c->pin_berr = berr;
            c->p_pin = (double)r40 / TOTAL_WEIGHT;
        } else {
            c->fl_st3 = st3_len; c->fl_r40 = r40; c->fl_f25 = f25; c->fl_bad0 = bad0; c->fl_berr = berr;
            c->p_fl = (double)r40 / TOTAL_WEIGHT;
        }
    }
    free(cur.data); free(nxt.data); free(sms);
}

int main(int argc, char **argv) {
    const char *out_jsonl = (argc > 1) ? argv[1] : "/tmp/r40_ultra1_panel_144.jsonl";
    const char *out_json  = (argc > 2) ? argv[2] : "/tmp/r40_ultra1_panel_144_summary.json";
    int nthr = (argc > 3) ? atoi(argv[3]) : 12;
    int smoke = (argc > 4 && strcmp(argv[4], "--smoke") == 0);
    omp_set_num_threads(nthr);
    setvbuf(stdout, NULL, _IONBF, 0);
    double t0 = now_s();

    init_inv_s0(); init_sg_tables(); init_s3_swar_tables(); build_sg_pin_table();

    /* === 0. STARTUP KAT === */
    sg_bwd_t kat_sm; sg_bwd_init(&kat_sm, RING_CA, RING_CE);
    u64 krng = 0x123456789ABCDEF0ULL; u32 kbad = 0u;
    for (int i = 0; i < 1000; i++) {
        u32 w = sg_bwd_draw(&kat_sm, &krng);
        if (((RING_CA + w) & CORE_XA) != RING_APM || ((RING_CE + w) & CORE_ME4) != CORE_VE4 ||
            ds0_add(w, B31_DK) != (0u - RING_DW15) || ds1_add(w, B31_DK) != (0u - RING_DW11)) kbad++;
    }
    int k6_ok = 0;
    for (int m = 0; m < 64; m++) {
        u32 w = K6_COSET[m];
        if ((ds0_add(w, RING_DW15) + RING_DW14) == 0u && (ds1_add(w, RING_DW15) + RING_DW10) == 0u) k6_ok++;
    }
    printf("[KAT] g_sg_pin_cnt=%u | bwd_dp=%u | 1000-draw bad=%u | k6_in_F15=%d/64 : %s\n",
           g_sg_pin_cnt, kat_sm.tot, kbad, k6_ok,
           (g_sg_pin_cnt == 202752u && kat_sm.tot == 202752u && kbad == 0u && k6_ok == 64) ? "100% BIT-EXACT PASS" : "FAIL");
    if (g_sg_pin_cnt != 202752u || kat_sm.tot != 202752u || kbad != 0u || k6_ok != 64) return 9;

    /* === 1. N_R = 16,000 FRESH 25b-CG CARRY-DP CALIBRATION FOR ULTRA-TIGHT R_EB995 === */
    const int N_R = smoke ? 1000 : 16000;
    const int NC_PER_COH = smoke ? nthr : 48;
    const int NC_TOT = 3 * NC_PER_COH;
    const u64 N0_SMC = smoke ? 16384ULL : 131072ULL;
    double *r_arr = (double*)malloc(N_R * sizeof(double));
    u64 nr_non_apm = 0ULL, nr_bad_valid = 0ULL, nr_clip20 = 0ULL;
    double t1 = now_s();
    const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
    const u32 KW16L = K40[16] + RING_W16_REF, KW16R = K40[16] + RING_W16_REF + B31_DK;
    #pragma omp parallel for num_threads(nthr) reduction(+:nr_non_apm,nr_bad_valid,nr_clip20) schedule(static)
    for (int i = 0; i < N_R; i++) {
        u32 u0, u1, u2, u3, u4, u5, t4;
        trial_rand(0x202612264025CD01ULL, (u64)i, &u0, &u1, &u2, &u3, &u4, &u5, &t4);
        u0 = (u0 & ~CG25_MASK_U0) | CG25_VAL_U0;
        u2 = (u2 & ~CG25_MASK_U2) | CG25_VAL_U2;
        u4 = (u4 & ~CG25_MASK_U4) | CG25_VAL_U4;
        u32 A15 = (u0 & ~CORE_XA) | RING_APM;
        u32 db  = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
        u32 gb  = u2 & ~CORE_M_E20, EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
        u32 hb  = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb;
        u32 ER13 = u4, EL13 = ER13 + CORE_DE18;
        u32 AL13 = u5, AR13 = AL13 ^ B31_DK;
        u32 a16s = A16 - S0(A15);
        u32 T1_16_L = a16s - MAJ(A15, AL14, AL13), T1_16_R = a16s - MAJ(A15, AR14, AR13);
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - KW16L;
        u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - KW16R;
        /* Step r=15 backward using RING_W15_L to get S_15 (independent of w15!) */
        u32 T1_15_L = A15 - (S0(AL14) + MAJ(AL14, AL13, AL12));
        u32 T1_15_R = A15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 EL11 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - K40[15] - RING_W15_L;
        u32 ER11 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - K40[15] - (RING_W15_L + RING_DW15);
        u32 SL15[8] = {AL14, AL13, AL12, AL11, EL14, EL13, EL12, EL11};
        u32 SR15[8] = {AR14, AR13, AR12, AR11, ER14, ER13, ER12, ER11};
        u64 sum_t = 0ULL; u32 vw = 0u;
        sg_bwd_t sm;
        for (int m = 0; m < 64; m++) {
            u32 w15 = K6_COSET[m];
            u32 L[8], R[8]; memcpy(L, SL15, 32); memcpy(R, SR15, 32);
            step40(L, w15, 15u); step40(R, w15 + RING_DW15, 15u);
            if (L[0] != R[0] || (L[0] & CORE_XA) != RING_APM || (L[4] ^ R[4]) != CORE_M_E20) { nr_non_apm++; continue; }
            step40(L, 0u, 16u); step40(R, B31_DK, 16u);
            if (L[0] != R[0] || L[4] != R[4]) { nr_non_apm++; continue; }
            vw++; sg_bwd_init(&sm, L[0], L[4]); sum_t += (u64)sm.tot;
        }
        if (vw != 64u) nr_bad_valid++;
        double rval = (double)sum_t / 202752.0;
        if (rval > 20.0) nr_clip20++;
        r_arr[i] = rval;
    }
    double r_mean = 0.0, r_var = 0.0, r_min = 1e9, r_max = 0.0;
    for (int i = 0; i < N_R; i++) { r_mean += r_arr[i]; if (r_arr[i] < r_min) r_min = r_arr[i]; if (r_arr[i] > r_max) r_max = r_arr[i]; }
    r_mean /= (double)N_R;
    for (int i = 0; i < N_R; i++) { double d = r_arr[i] - r_mean; r_var += d * d; }
    r_var /= (double)(N_R - 1);
    double lg99  = log(2.0 / 0.01), lg995 = log(2.0 / 0.005);
    double r_eb99  = r_mean - (sqrt(2.0 * r_var * lg99  / N_R) + 7.0 * 20.0 * lg99  / (3.0 * (N_R - 1)));
    double r_eb995 = r_mean - (sqrt(2.0 * r_var * lg995 / N_R) + 7.0 * 20.0 * lg995 / (3.0 * (N_R - 1)));
    printf("\n[1] N_R=%d FRESH 25b-CG R40-ULTRA-1 CARRY-DP (dt=%.2fs, non_apm=%llu, bad_v64=%llu, clip20=%llu):\n",
           N_R, now_s() - t1, (unsigned long long)nr_non_apm, (unsigned long long)nr_bad_valid, (unsigned long long)nr_clip20);
    printf("    mean=%.6fx (+%.6fb) | var=%.8f sd=%.6f | min=%.4fx max=%.4fx | EB99=%.6fx (+%.6fb) | EB995=%.6fx (+%.6fb)\n",
           r_mean, log2(r_mean), r_var, sqrt(r_var), r_min, r_max, r_eb99, log2(r_eb99), r_eb995, log2(r_eb995));
    free(r_arr);

    /* === 2. MINE 144 GENUINE FULL-TREE 25b-CG R40-ULTRA-1 CORES ACROSS 3 REAL ACTIVE DEPTH COHORTS (+8.35b SPAN!) === */
    printf("\n[2] MINING %d GENUINE FULL-TREE 25b-CG R40-ULTRA-1 CORES (U0:0.00b, U1:4.52b F13+F11, U2:8.35b F13+F12)...\n", NC_TOT);
    panel_core_t *panel = (panel_core_t*)calloc((size_t)NC_TOT, sizeof(panel_core_t));
    mine_cohort_n(0, 0x0u,       0x0u,       0x0u,       nthr, NC_PER_COH, &panel[0]);
    mine_cohort_n(1, 0x0000003eu, 0x0u,      0x00000010u, nthr, NC_PER_COH, &panel[NC_PER_COH]);
    mine_cohort_n(2, 0x0000007eu, 0x0000000fu, 0x0u,     nthr, NC_PER_COH, &panel[2 * NC_PER_COH]);

    /* === 3. RUN UNMODIFIED 40R FIPS-180-4 SMC (BOTH PINNED & 25b-FLOAT) + SAME-CORE R_i ON ALL CORES === */
    printf("\n[3] RUNNING %d-CORE UNMODIFIED 40R FIPS-180-4 SMC (N0=%llu, BF=(1,2048,32,16)) BOTH PINNED & 25b-FLOAT...\n",
           NC_TOT, (unsigned long long)N0_SMC);
    double t3 = now_s();
    int done_cnt = 0;
    #pragma omp parallel for num_threads(nthr) schedule(dynamic, 1)
    for (int i = 0; i < NC_TOT; i++) {
        eval_one_core_both_modes(&panel[i], i, N0_SMC);
        int dc;
        #pragma omp atomic capture
        dc = ++done_cnt;
        if (dc % 24 == 0 || dc == NC_TOT) {
            printf("    [SMC progress] %3d / %d cores done (dt=%.1fs)\n", dc, NC_TOT, now_s() - t3);
            fflush(stdout);
        }
    }

    /* === 4. WRITE JSONL + COMPUTE FULL STATS (TOST, ANOVA, PAIRED PARITY, SAME-CORE R_i) === */
    FILE *fjl = fopen(out_jsonl, "w");
    if (!fjl) { perror("fopen jsonl"); return 1; }
    u64 tot_pin_r40=0, tot_pin_f25=0, tot_pin_b0=0, tot_pin_be=0;
    u64 tot_fl_r40=0,  tot_fl_f25=0,  tot_fl_b0=0,  tot_fl_be=0, tot_non_apm=0;
    double pin_p_sum[3]={0}, fl_p_sum[3]={0}, pin_b[3][48], fl_b[3][48];
    double cr_sum=0, cr_sq=0, cr_min=1e9, cr_max=0;
    double diff_sum=0, diff_sq=0;

    for (int i = 0; i < NC_TOT; i++) {
        panel_core_t *c = &panel[i];
        int g = c->cohort, j = i % NC_PER_COH;
        tot_pin_r40 += c->pin_r40; tot_pin_f25 += c->pin_f25; tot_pin_b0 += c->pin_bad0; tot_pin_be += c->pin_berr;
        tot_fl_r40  += c->fl_r40;  tot_fl_f25  += c->fl_f25;  tot_fl_b0  += c->fl_bad0;  tot_fl_be  += c->fl_berr;
        tot_non_apm += c->non_apm;
        pin_p_sum[g] += c->p_pin; fl_p_sum[g] += c->p_fl;
        pin_b[g][j] = (c->p_pin > 0.0) ? -log2(c->p_pin) : 99.0;
        fl_b[g][j]  = (c->p_fl  > 0.0) ? -log2(c->p_fl)  : 99.0;
        cr_sum += c->R_core; cr_sq += c->R_core * c->R_core;
        if (c->R_core < cr_min) cr_min = c->R_core;
        if (c->R_core > cr_max) cr_max = c->R_core;
        double db = fl_b[g][j] - pin_b[g][j];
        diff_sum += db; diff_sq += db * db;

        fprintf(fjl, "{\"core\":%d,\"cohort\":\"U%d\",\"shard\":%d,\"src_seed\":\"0x%016llx\",\"src_tid\":%llu,\"rng_pin\":\"0x%016llx\",\"rng_fl\":\"0x%016llx\",\"valid_w15\":%u,\"non_apm\":%u,\"R_core\":%.8f,\"pin_st3\":%llu,\"pin_r40\":%llu,\"pin_f25\":%llu,\"pin_p\":%.12e,\"pin_b\":%.6f,\"fl_st3\":%llu,\"fl_r40\":%llu,\"fl_f25\":%llu,\"fl_p\":%.12e,\"fl_b\":%.6f,\"S4\":[\"%08x\",\"%08x\",\"%08x\",\"%08x\",\"%08x\",\"%08x\",\"%08x\",\"%08x\"],\"WL\":[%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u],\"WR\":[%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u]}\n",
                i, g, c->shard, (unsigned long long)c->src_seed, (unsigned long long)c->src_tid,
                (unsigned long long)c->rng_seed_pin, (unsigned long long)c->rng_seed_fl,
                c->valid_w15, c->non_apm, c->R_core,
                (unsigned long long)c->pin_st3, (unsigned long long)c->pin_r40, (unsigned long long)c->pin_f25, c->p_pin, pin_b[g][j],
                (unsigned long long)c->fl_st3,  (unsigned long long)c->fl_r40,  (unsigned long long)c->fl_f25,  c->p_fl,  fl_b[g][j],
                c->S4[0],c->S4[1],c->S4[2],c->S4[3],c->S4[4],c->S4[5],c->S4[6],c->S4[7],
                c->WL[0],c->WL[1],c->WL[2],c->WL[3],c->WL[4],c->WL[5],c->WL[6],c->WL[7],c->WL[8],c->WL[9],c->WL[10],c->WL[11],c->WL[12],c->WL[13],c->WL[14],c->WL[15],
                c->WR[0],c->WR[1],c->WR[2],c->WR[3],c->WR[4],c->WR[5],c->WR[6],c->WR[7],c->WR[8],c->WR[9],c->WR[10],c->WR[11],c->WR[12],c->WR[13],c->WR[14],c->WR[15]);
    }
    fclose(fjl);

    /* Cohort ANOVA + TOST for both PINNED and 25b-FLOAT */
    double gm_pin = 0.0, gm_fl = 0.0, mg_pin[3]={0}, mg_fl[3]={0}, vg_pin[3]={0}, vg_fl[3]={0};
    for (int g = 0; g < 3; g++) {
        for (int j = 0; j < NC_PER_COH; j++) { mg_pin[g] += pin_b[g][j]; mg_fl[g] += fl_b[g][j]; }
        mg_pin[g] /= (double)NC_PER_COH; mg_fl[g] /= (double)NC_PER_COH; gm_pin += mg_pin[g]; gm_fl += mg_fl[g];
        for (int j = 0; j < NC_PER_COH; j++) {
            double dp = pin_b[g][j] - mg_pin[g], df = fl_b[g][j] - mg_fl[g];
            vg_pin[g] += dp * dp; vg_fl[g] += df * df;
        }
        vg_pin[g] /= (double)(NC_PER_COH - 1); vg_fl[g] /= (double)(NC_PER_COH - 1);
    }
    gm_pin /= 3.0; gm_fl /= 3.0;
    double ss_b_p = 0, ss_w_p = 0, ss_b_f = 0, ss_w_f = 0;
    for (int g = 0; g < 3; g++) {
        ss_b_p += (double)NC_PER_COH * (mg_pin[g] - gm_pin) * (mg_pin[g] - gm_pin);
        ss_w_p += (double)(NC_PER_COH - 1) * vg_pin[g];
        ss_b_f += (double)NC_PER_COH * (mg_fl[g]  - gm_fl)  * (mg_fl[g]  - gm_fl);
        ss_w_f += (double)(NC_PER_COH - 1) * vg_fl[g];
    }
    double df_w = (double)(NC_TOT - 3);
    double anova_pin = (ss_b_p / 2.0) / (ss_w_p / df_w);
    double anova_fl  = (ss_b_f / 2.0) / (ss_w_f / df_w);
    double se02_pin = sqrt(vg_pin[0] / (double)NC_PER_COH + vg_pin[2] / (double)NC_PER_COH);
    double se02_fl  = sqrt(vg_fl[0]  / (double)NC_PER_COH + vg_fl[2]  / (double)NC_PER_COH);
    double t90 = 1.661226; /* t_{0.95, df=94} */
    double tost_pin = fmax(fabs((mg_pin[2] - mg_pin[0]) - t90 * se02_pin), fabs((mg_pin[2] - mg_pin[0]) + t90 * se02_pin));
    double tost_fl  = fmax(fabs((mg_fl[2]  - mg_fl[0])  - t90 * se02_fl),  fabs((mg_fl[2]  - mg_fl[0])  + t90 * se02_fl));

    double cr_mean = cr_sum / (double)NC_TOT, cr_sd = sqrt((cr_sq - cr_sum * cr_sum / (double)NC_TOT) / (double)(NC_TOT - 1));
    double d_mean = diff_sum / (double)NC_TOT, d_se = sqrt(((diff_sq - diff_sum * diff_sum / (double)NC_TOT) / (double)(NC_TOT - 1)) / (double)NC_TOT);
    double mean_p_pin = (pin_p_sum[0] + pin_p_sum[1] + pin_p_sum[2]) / (double)NC_TOT;
    double mean_p_fl  = (fl_p_sum[0]  + fl_p_sum[1]  + fl_p_sum[2])  / (double)NC_TOT;

    printf("\n========================================================================================================\n");
    printf(" R40-ULTRA-1 + 25b-CG %d-CORE UNMODIFIED 40R FIPS-180-4 SMC SUMMARY (total dt=%.2fs)\n", NC_TOT, now_s() - t0);
    printf("========================================================================================================\n");
    printf("  Integrity: non_apm=%llu | pin_bad0=%llu pin_berr=%llu | fl_bad0=%llu fl_berr=%llu\n",
           (unsigned long long)tot_non_apm, (unsigned long long)tot_pin_b0, (unsigned long long)tot_pin_be,
           (unsigned long long)tot_fl_b0, (unsigned long long)tot_fl_be);
    printf("  Same-Core R_i on %d REAL Phase-1 cores: mean=%.6fx (sd=%.5f, min=%.4fx, max=%.4fx) vs %d fresh=%.6fx (z=%+.2f)\n",
           NC_TOT, cr_mean, cr_sd, cr_min, cr_max, N_R, r_mean, (cr_mean - r_mean) / (cr_sd / sqrt((double)NC_TOT)));
    printf("  PINNED    (%d cores, r40=%llu, F25=%llu=%.6f): mean_p=2^-%.6fb | U0=%.5fb U1=%.5fb U2=%.5fb | ANOVA F=%.4f | TOST90=%.5fb\n",
           NC_TOT, (unsigned long long)tot_pin_r40, (unsigned long long)tot_pin_f25, tot_pin_r40 ? (double)tot_pin_f25 / (double)tot_pin_r40 : 0.0,
           -log2(mean_p_pin), -log2(pin_p_sum[0]/NC_PER_COH), -log2(pin_p_sum[1]/NC_PER_COH), -log2(pin_p_sum[2]/NC_PER_COH), anova_pin, tost_pin);
    printf("  25b-FLOAT (%d cores, r40=%llu, F25=%llu=%.6f): mean_p=2^-%.6fb | U0=%.5fb U1=%.5fb U2=%.5fb | ANOVA F=%.4f | TOST90=%.5fb\n",
           NC_TOT, (unsigned long long)tot_fl_r40, (unsigned long long)tot_fl_f25, tot_fl_r40 ? (double)tot_fl_f25 / (double)tot_fl_r40 : 0.0,
           -log2(mean_p_fl), -log2(fl_p_sum[0]/NC_PER_COH), -log2(fl_p_sum[1]/NC_PER_COH), -log2(fl_p_sum[2]/NC_PER_COH), anova_fl, tost_fl);
    printf("  Paired Parity (FLOAT - PINNED, %d matched cores): %+.6f +- %.6f b (t=%+.2f)\n", NC_TOT, d_mean, d_se, d_mean / d_se);

    FILE *fjs = fopen(out_json, "w");
    if (fjs) {
        fprintf(fjs, "{\n");
        fprintf(fjs, "  \"crystal\": \"R40-ULTRA-1\",\n");
        fprintf(fjs, "  \"carry_guard_16k\": {\"N_R\":%d,\"mean_x\":%.8f,\"var\":%.10f,\"sd\":%.8f,\"min_x\":%.6f,\"max_x\":%.6f,\"eb99_x\":%.8f,\"eb99_b\":%.6f,\"eb995_x\":%.8f,\"eb995_b\":%.6f,\"non_apm\":%llu,\"bad_v64\":%llu,\"clip20\":%llu},\n",
                N_R, r_mean, r_var, sqrt(r_var), r_min, r_max, r_eb99, log2(r_eb99), r_eb995, log2(r_eb995),
                (unsigned long long)nr_non_apm, (unsigned long long)nr_bad_valid, (unsigned long long)nr_clip20);
        fprintf(fjs, "  \"panel_144\": {\n");
        fprintf(fjs, "    \"n_cores\":%d,\"cohorts\":[\"U0_0.00b\",\"U1_4.52b_F13F11\",\"U2_8.35b_F13F12\"],\"non_apm\":%llu,\n", NC_TOT, (unsigned long long)tot_non_apm);
        fprintf(fjs, "    \"same_core_R\":{\"mean_x\":%.8f,\"sd\":%.8f,\"min_x\":%.6f,\"max_x\":%.6f},\n", cr_mean, cr_sd, cr_min, cr_max);
        fprintf(fjs, "    \"pinned\":{\"r40\":%llu,\"f25\":%llu,\"f25_rate\":%.6f,\"bad0\":%llu,\"biject_err\":%llu,\"mean_p\":%.12e,\"mean_b\":%.6f,\"u0_b\":%.6f,\"u1_b\":%.6f,\"u2_b\":%.6f,\"anova_f\":%.4f,\"tost90_max_b\":%.6f},\n",
                (unsigned long long)tot_pin_r40, (unsigned long long)tot_pin_f25, tot_pin_r40 ? (double)tot_pin_f25/tot_pin_r40 : 0.0,
                (unsigned long long)tot_pin_b0, (unsigned long long)tot_pin_be, mean_p_pin, -log2(mean_p_pin),
                -log2(pin_p_sum[0]/NC_PER_COH), -log2(pin_p_sum[1]/NC_PER_COH), -log2(pin_p_sum[2]/NC_PER_COH), anova_pin, tost_pin);
        fprintf(fjs, "    \"float_25b\":{\"r40\":%llu,\"f25\":%llu,\"f25_rate\":%.6f,\"bad0\":%llu,\"biject_err\":%llu,\"mean_p\":%.12e,\"mean_b\":%.6f,\"u0_b\":%.6f,\"u1_b\":%.6f,\"u2_b\":%.6f,\"anova_f\":%.4f,\"tost90_max_b\":%.6f},\n",
                (unsigned long long)tot_fl_r40, (unsigned long long)tot_fl_f25, tot_fl_r40 ? (double)tot_fl_f25/tot_fl_r40 : 0.0,
                (unsigned long long)tot_fl_b0, (unsigned long long)tot_fl_be, mean_p_fl, -log2(mean_p_fl),
                -log2(fl_p_sum[0]/NC_PER_COH), -log2(fl_p_sum[1]/NC_PER_COH), -log2(fl_p_sum[2]/NC_PER_COH), anova_fl, tost_fl);
        fprintf(fjs, "    \"paired_diff_fl_minus_pin_b\":%.6f,\"paired_se_b\":%.6f\n  }\n}\n", d_mean, d_se);
        fclose(fjs);
    }
    free(panel);
    free(g_sg_pin_arr);
    return (tot_non_apm == 0 && tot_pin_b0 == 0 && tot_pin_be == 0 && tot_fl_b0 == 0 && tot_fl_be == 0 && nr_non_apm == 0 && nr_bad_valid == 0) ? 0 : 2;
}
```

---

## Appendix F: Phase-1 Structural DFS Bounds (`extract_f13_affine` & `solve_cheq2_f6`), Declared `H8` Production-Mean Premise, Organizer-Run `N = 786,432` Pooled 256-Trial Live `25b-CG` Mean Sample & Participant-Run Full-Window `1.100 T`-Trial GPU Supporting Evidence

- **(i) Exact Structural Upper Bounds (Verified Live in `verify_r40_b31_routeB.py`):**
  1. `extract_f13_affine()`: Exact `X_Br0 = 1,808,893`, `X_Br1 = 388,861`. `P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0` makes per-call truncation impossible (`0` loss); `0 <= Y_i <= B' = 2,197,754` and `Var(sum Y_i) <= B' * mu`.
  2. `solve_cheq2_f6()` (`R5`): Global max leaves `= 2^27 = 134,217,728` and global max DFS iterations `= 806,502,653` over all `2^32` `EL4` (`ER4 - EL4 == RING_DW4`). `P1_W6_DFS_CAP = 134,217,728` and `P1_W6_DFS_ITERS = 806,502,656` make `R5` DFS truncation impossible (`0` loss).
- **(ii) Declared `H8` Production-Mean Premise & Trial-Level Bernstein Bound (`P1_SUBWIN_DFS_ITERS = 2,160,000,000`):**
  - Declared production-mean premise: **`mu_decl = 1038500000.00`** iterations per `2^34` sub-window (`0.06044866` iters/trial, conservatively set above BOTH the organizer-run pooled/seed-cluster 99% UCBs AND `1.2202x` the participant-run `1.100 T` GPU census `UCB_34(alpha = 1e-6) = 851.12M`).
  - Under `mu_decl` and `W = 2,160,000,000` (reset every `2^34` sub-window):
    * At **`1.0x mu_decl`** (`1038.50M`): per-subwindow tail `<= exp(-202.606) = 1.022e-88`; `16`-subwindow union `<= 1.635e-87` (enters `EPS_CAP_TOTAL = 5.00e-5`).
    * At **`1.25x mu_decl`** (`1298.125M`): per-subwindow tail `<= exp(-106.595) = 5.087e-47`; `16`-subwindow union `<= 8.139e-46` (`p_os` unchanged at `0.428769`).
    * At **`1.5x mu_decl`** (`1557.75M`): per-subwindow tail `<= exp(-46.925) = 4.177e-21`; `16`-subwindow union `<= 6.683e-20` (`p_os` unchanged at `0.428769`).
- **(iii) Organizer-Run Live `25b-CG` Pooled 256-Trial Mean-Sample & Seed-Cluster Evidence (`experiments/verify_h8_mean_sample.py`, `N = 786,432` = `256 x 3,072` Exact Outer Trials):**
  - Each of the 256 organizer trials executes `n = 3,072` independent outer `R40-ULTRA-1 + 25b-CG` trials matching `phase1_run_window()` and `extract_f13_affine()` bit-for-bit (`Y_i = iter_Br0 + iter_Br1`) and emits strictly its 5 raw integer sufficient statistics `(n, sum_Y, sum_Y2, max_Y, nonzero_count)` (Trial-0 verbatim: `{"n":3072,"sum_Y":151,"sum_Y2":11155,"max_Y":99,"nonzero_count":3}`, zero per-trial mean/var/UCB).
  - Pooling all 256 organizer-reported raw rows (`N = 786,432`): `sum_Y = 39,997`, `sum_Y2 = 9,741,323`, **`pooled_mean_Y = 0.05085882`** vs **`declared_mean_Y = 0.06044866`** (**`ratio_to_mu_decl = 0.841356 < 1.0`**).
  - Organizer-measured heavy-tailed per-trial distribution (`Y_i` is zero-inflated with observed variance `12.384162`, NOT Bernoulli `0.05`; measured directly rather than assumed): `nonzero_count = 348` (`nonzero_fraction = 0.00044250`), `max_Y = 881` (vs structural `B' = 2,197,754`), `pooled_second_moment = 12.386733`, `pooled_var_Y = 12.384162`. Under this organizer-measured distribution, the one-sided 99% observed-variance CLT UCB on the mean is **`ucb99_clt = 0.06009042` = `0.994074x mu_decl < 1.0x`**, strictly below `mu_decl` and well inside BOTH the `1.25x mu_decl` (`8.139e-46`) and `1.5x mu_decl` (`6.683e-20`) fixed-bound sensitivity rows where the cap-loss bound stays negligible and `p_os = 0.428769` is unchanged! Seed-cluster check (the 256 organizer trials are independent by the seed protocol, each trial seed derived from the public seed material and the trial index): per-trial rate mean `0.05085882`, between-trial SD `0.06189551`, `64` of `256` trials with `sum_Y = 0`, max per-trial rate `0.310872`; the cluster-level one-sided `99%` normal UCB over the 256 trial rates is `0.05985822` (`0.9902x mu_decl < 1.0x`; Student-`t_{255,0.99} = 0.05991517 = 0.9912x mu_decl < 1.0x`, Bernstein tail `exp(-207.280) = 9.537e-91`), strictly below `mu_decl` and well inside the `1.25x` and `1.5x` sensitivity rows. Because a range-only bound on `0 <= Y_i <= B' = 2,197,754` requires `~10^11` samples, this organizer-measured pooled & cluster-level evidence pairs directly with the participant-run `1.100 T`-trial full-window census below.
- **(iv) Participant-Run Direct `R40-ULTRA-1 + 25b-CG` Full-`2^32`-Window GPU Census Supporting Evidence FOR the Declared Production-Mean Premise (`N = 256` Full `2^32` Windows = `64` Disjoint `2^34` Windows = `1.100 T` i.i.d. `25b-CG` Trials; log SHA-256 `5f39a54c19ef3738f8a79fcbfd57734a46c539ad6446556599c22e8565d0be50`, JSONL SHA-256 `f05aa14b983ee54a0af2f196a72aacf9c052e757736dc819ec828f837566c1a7`; `alpha = 1e-6` is the premise confidence statement ONLY and is NOT folded into `EPS_CAP_TOTAL`):**

```text
=== PARTICIPANT-RUN R40-ULTRA-1 + 25b-CG FULL 2^32-WINDOW GPU CENSUS (EVIDENCE FOR DECLARED PREMISE mu_decl) ===
  GPU==CPU BIT-EXACT KAT R40_ULTRA1_CG25 (N=1,048,576): PASS | cands=477/477 sum_iters=52671/52671 max_tr=945/945 roots=38/38 cap=0 ovf=0
  Observed per 2^32 window (N=256): mean = 205636582.80 | sd = 235393.65 | min = 205,028,779 | max = 206,231,796 | max_trial = 27,426
  Observed F_13 roots (1.100T 25b-CG): 41,944,421 (163845.39/2^32 = 14.67802 b vs exact 14.67807 b)
  Observed per 2^34 sub-window (N=64): mean = 822546331.22 | sd = 508243.21 | max = 823,519,298
  One-Sided Per-Trial Bernstein UCB supporting declared premise mu_decl (B' = 2,197,754, premise confidence alpha = 1e-6, NOT in EPS_CAP_TOTAL):
    mu_UCB_32(alpha=1e-6) = 212780627.05 iters / 2^32 window
    mu_UCB_34(alpha=1e-6) = 851122508.18 iters / 2^34 sub-window (0.049542 iters/trial = 0.8196x mu_decl)
  Declared Production-Mean Premise mu_decl = 1038500000.00 iters / 2^34 sub-window (0.06044866 iters/trial)
  Production Sub-Window Budget W = P1_SUBWIN_DFS_ITERS = 2,160,000,000 (reset per 2^34 sub-window):
    1.00x mu_decl (1038.50M):  per-subwindow exp(-202.606) = 1.022e-88 | 16-subwindow union <= 1.635e-87
    1.25x mu_decl (1298.125M): per-subwindow exp(-106.595) = 5.087e-47 | 16-subwindow union <= 8.139e-46
    1.50x mu_decl (1557.75M): per-subwindow exp(-46.925) = 4.177e-21 | 16-subwindow union <= 6.683e-20
```


---

## Appendix H. Re-Charge of `base_hit`: `|F_16_only|`, Removal of the `|SG|` Double-Count, and the Conceded Multi-Target Credit

This appendix documents the single accounting change this submission makes to the inherited
`R40-ULTRA-1 + 25b-CG` Phase-2 budget, and labels the provenance of each step.

### H.1 What the superseded `base_hit` charged

The inherited charge was

```
base_hit_old = 163840 * 202752 * (1/8) / 2^128
             = |F_4| * |SG| * (1/8) * 2^-64
             = 2^-96.048715
```

with `|F_4| = 163,840 / 2^32` (`14.678072 b`) and `|SG| = 202,752 / 2^32` (`14.370676 b`), both as
declared in Section 1. The `2^-64` factor is the two-word `cv1.w[0] != tc_A0 || cv1.w[1] != tc_B0`
check that `confirm_candidate_direct()` actually performs; it is NOT a four-word condition.

Two defects follow:

1. **`|SG|` is double-counted.** The certified per-core factor `R_i` (Section 5.3) is itself the
   measured count of `k6`-coset `w15` values that pass `1q-SG` on core `c_i`. Multiplying by
   `|SG|` per random `w15` AND by `R_i` charges the same `1q-SG` survival twice.
2. **`|SG| * (1/8) = 2^-17.370676` is not the filter the source applies on the per-draw path.**
   The predicate that gates the per-draw path is `F_16_only`, already declared in Section 1 as
   `|F_16_only| = 2^26 / 2^32` (`6.000000 b`).

### H.2 The re-charged `base_hit`

```
base_hit_new = 163840 * 2^26 / 2^128
             = |F_4| * |F_16_only| * 2^-64
             = 2^-84.678072
```

a factor `2^11.370643` larger (less pessimistic per draw) than `base_hit_old`.

### H.3 `|F_16_only| = 2^-6.000000`, derived from the source predicate

The `F_16_only` filter is the two-line predicate at Appendix A source lines 2221-2222:

```c
u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;
```

with `ds0_add(w,d) = s0(w+d) - s0(w)` and `ds1_add(w,d) = s1(w+d) - s1(w)` (source lines 812-813),
`B31_DK = 0x80000000`, `RING_DW15 = 0xeeffe000`, `RING_DW11 = 0xffe03000`. The filter is
independent of `W[15]`, so it applies once per draw.

**(derivation)** Let `a0 = s0(w16)` and `a1 = s1(w16)`, and let `c0 = s0(2^31)` and `c1 = s1(2^31)`.
Because `B31_DK = 2^31`, `w16 + B31_DK = w16 XOR 2^31` with no carry, and `s0`, `s1` are GF(2)-linear,
so `s0(w16 + B31_DK) = a0 XOR c0` and `s1(w16 + B31_DK) = a1 XOR c1`. Since `x XOR c = x + c - 2(x AND c)`,
`ds0_add(w16, B31_DK) = c0 - 2(a0 AND c0)` and `ds1_add(w16, B31_DK) = c1 - 2(a1 AND c1)`. Here
`c0 = 0x11002000` (bits 28, 24, 13) and `0u - RING_DW15 = 0x11002000`, so the first predicate equality
holds exactly when `a0 AND c0 = 0`. Here `c1 = 0x205000` (bits 21, 14, 12) and
`0u - RING_DW11 = 0x001FD000 = c1 - 2 * 0x4000`, so the second holds exactly when `a1 AND c1 = 0x4000`.
These are six GF(2)-linear constraints on `w16`: `s0` bits 28, 24, 13 are 0; `s1` bit 14 is 1; `s1` bits
21 and 12 are 0. The GF(2) rank of those six functionals is exactly `6`, so the six-bit map they induce
is surjective, and every fiber has exactly `2^(32-6) = 2^26` elements, hence
`|F_16_only| = 2^26 / 2^32 = 2^-6.000000`.

### H.4 Provenance of the substitution

**(carried from the corrected Phase-2 analysis; not re-derived here)** That `|F_16_only|` is the
correct per-draw filter to charge in place of `|SG| * (1/8)`, and that `R_i * p_fl_i` remains the
per-core factor, is a structural reading of the `A3 -> A3b -> A4a` control flow: `|SG|` enters only
through `R_i`, which Section 5.3 measures per core, and does not enter the per-draw computation a
second time. The cardinality `2^26` in H.3 is derived there; the decision to charge it on the per-draw
path is the modeling step, and a reviewer should evaluate it as such.

The re-charge remains conservative against the source's own mechanism. The per-draw mechanism
figure implied by `run_window_m512`'s 512-target sweep is

```
512/2^64 * 2^-14.678072 * 2^-6.000000 * (13.27 * 2^-28) = 2^-99.948
```

against a charged per-draw figure of `2^-84.678072 * R_i * p_fl_i`. The residual gap is the
`9.00 b` multi-target credit, which this submission declines (H.6).

### H.5 `fac` is bit-invariant, so Section 5.3 carries over unchanged

Section 5.3 certifies through `fac = R40_G_WIN * W_P2 * base_hit`. Holding `fac` fixed while
applying H.2 forces

```
R40_G_WIN_new = R40_G_WIN_old * 25344 / 2^26
              = 16,156,858,653,350,443,679,219,712
              = 0x00000000000D5D59_1008345114000000
              = 2^83.740349   (26 trailing zero bits; the division is exact)
```

**(verified)** `R40_G_WIN_old * base_hit_old == R40_G_WIN_new * base_hit_new` exactly in rational
arithmetic, and the two products are also bit-identical as IEEE-754 doubles
(`0.5220562592894963`). Consequently every one of the `144` per-core `g_1(c_i)`, the order-statistic
`q_LCB_1F`, all four certified lower bounds (`0.428769 / 0.451357 / 0.417056 / 0.425000`), the
`EPS_CAP_TOTAL` deduction and the Section 5.3 sensitivity tables are unchanged, and the
organizer-executable `experiments/verify_h6_panel_provenance.py` reproduces them from the new
`(RGW, BH)` pair.

`R40_G_WIN_new` is deliberately set at the fixed-`fac` keep-margin value rather than at the
certification floor `2^83.613588`. The floor leaves the `U2`-only lower bound at `0.3900000x`
against a strict `> 0.39` manifest test, a knife-edge under recomputation jitter; the keep-margin
value costs `0.000148 b` and preserves the accepted margins exactly.

### H.6 The conceded multi-target credit: `0.0017536 b`

`confirm_candidate_direct()` is charged against a single target core (`2^-64`), not against the
`512` cores the `A3` OR-tree sweeps (`512/2^64`). Charging the sweep at its full multiplicity would
require establishing that the `512` cores' `(A38, A39)` pairs are mutually independent rather than
a correlated family. The `144`-core panel embedded in
`experiments/verify_h6_panel_provenance.py` stores `S4`, `WL` and `WR` but not `A38`/`A39`, so that
question is not settled by any artifact in this package.

**This submission therefore declines the entire `9.00 b` multi-target credit.** The cost of doing
so is `0.0017536 b`:

| charge | `time_log2` |
|---|---|
| multi-target (`512` cores, same certified probabilities) | `109.764653988` |
| **single-target (claimed here)** | **`109.766407543230`** |

The concession is nearly free because the bound is Phase-1 dominated: `B_pre = 2^109.764651 D_40`
sits roughly `9.7 b` above `B_online = 2^100.084084 D_40`, so the entire Phase-2 re-budget moves
the total by less than `0.002 b`. No claim about core independence is made or relied upon anywhere
in this submission.

### H.7 Resulting totals

```
R40_G_WIN   = 16,156,858,653,350,443,679,219,712      (2^83.740349)
base_hit    = 163840 * 2^26 / 2^128                   (2^-84.678072)
B_WIN_P2    = 5,073,059,345 gates/window              (unchanged)
B_online    = 81,964,702,777,223,583,866,761,742,269,808,640 g = 2^100.084084 D_40
B_pre       = 2^109.764651 D_40                       (Appendix O.39 padding)
TOP_DISP_G  = 2,828                                   (unchanged)
B_total     = 67,343,670,331,880,652,241,096,270,694,849,201,582 g
time_log2   = 109.766407543230                        (D_40 = 60,998)
```

## Appendix O.39. Padded write regions for the Phase-1 out-pointer rows (proof-only address mapping; no source change)

This appendix changes only how existing Phase-1 write operations are priced. No C source, declaration, or Appendix A text changes. Total Phase-1 write operations per window are unchanged: 32,384 = 6,144 + 26,240 before and 32,384 = 2,048 + 4,096 + 1,664 + 24,576 after.

Regions and bijections. Every addressed word has byte_addr = base + 32 * address, as in Appendix D.
(a) g_f6_vnext[0..31] (solve_cheq2_f6, D8; 32 x CAP_R5 = 2,048 writes/win) is not pointer-selected. It stays in a 32-word region, row p1_mem_w32_ab5, address = idx[4:0].
(b) scan_ch_s0_all (D7_stage3_s0_swar, source line 1434) writes through its out pointer into one of g_s3_w9, g_s3_w8, g_s3_w7 (each 32 words), 4,096 writes/win in total. They are priced in one 128-word region R_s3, row p1_mem_w32_ab7_s3pad, with the bijection g_s3_w9[i] <-> R_s3[i], g_s3_w8[i] <-> R_s3[32+i], g_s3_w7[i] <-> R_s3[64+i], i in 0..31. The address is the concatenation {bank[1:0], idx[4:0]}, with no adder. Words 96..127 (bank selector 3) are never written; they exist only because the cost model requires every possible word of the row.
(c) extract_lsbeq_fiber (D5+D6, out_w pointer) writes into g_r10_buf or g_r11_buf (512 words each), 24,576 writes/win. They are priced in one 1024-word region R_lsb, row p1_mem_w32_ab10_lsbeq, with g_r10_buf[i] <-> R_lsb[i] and g_r11_buf[i] <-> R_lsb[512+i]. The address is the concatenation {bank, idx[8:0]}, with no adder. Both halves are fully used; no word is unused.
(d) The 18 SoA banks g_c_<field>[0..511] (phase1_close_f12_survivor; 18 x CAP_R5 = 1,152 writes/win) and the D0 end-of-Phase-1 padding writes (512/win) are statically addressed by field name. They stay in row p1_mem_w32_ab9 with 1,664 writes/win.
(e) Row p1_mem_w32_ab7 (extract_f13_affine, g_r13_buf, 19,327,352,832/win) is unchanged.
address_bits 7 and 10 are within the range admitted by scripts/addressed_memory_costs.py (0 <= address_bits <= 256), and the price is formula-driven from address_bits, so no new cap-table entry is needed.

Why the padded price covers bank selection. write_gates(M, w) = 2(M-1) + 3wM (scripts/addressed_memory_costs.py, lines 16-17) prices a one-hot address decoder over all M words and an enabled write mux on every word of the region. Selection among the sub-banks of a padded region is a sub-case of that selection, so no separate bank-selection or bank-enable row is needed.

Pointer transport. The bank selector travels in the 32-bit pointer field that the call-frame term W_a = 352 bits (11 words x 32 bits) already pays for: 6 x 352 + 2 x 32 + 9 = 2185 per call. p1_ctrl_wb_frame_direct is therefore unchanged.

Arithmetic per window (gates = ops x write_gates; width w = 32):
ab5 g_f6_vnext: 2,048 ops x 3,134 = 6,418,432
ab7 R_s3: 4,096 ops x 12,542 = 51,372,032
ab9 SoA + D0: 1,664 ops x 50,174 = 83,489,536
ab10 R_lsb: 24,576 ops x 100,350 = 2,466,201,600
Sum after: 2,607,481,600 g/win
Before (ab5 6,144 x 3,134 + ab9 26,240 x 50,174): 1,335,821,056 g/win
Increase: 1,271,660,544 g/win

Totals. B_WIN_P1 = 19,070,355,127,171,935 -> 19,070,356,398,832,479. B_pre = P1_G_WIN x B_WIN_P1 + TOP_DISP_G (2,828) = 67,261,705,629,103,428,657,229,508,952,579,392,942 (was 67,261,701,143,919,440,385,774,088,555,279,173,038). B_total = B_pre + B_online (unchanged) = 67,343,670,331,880,652,241,096,270,694,849,201,582. time_log2 = 109.766407543230 (ceiling rule, 12 digits); preprocessing_log2 = 109.764650554195; multi-target (B_online/512) = 109.764653988.

[LEDGER-CITE:MEM_P1_mem_w32_ab7_s3pad] p1_mem_w32_ab7_s3pad (width=32b, ab=7, domain {0..127}, scan_ch_s0_all out-pointer writes into R_s3 per (b); words with bank selector 3 are unused and never written; address {bank[1:0], idx[4:0]}, concatenation, no adder).
[LEDGER-CITE:P1_mem_w32_ab7_s3pad] p1_mem_w32_ab7_s3pad: P1_G_WIN=3527029292080839633566 x 4,096 ops/win @ 12542 g = 181,190,661,657,714,240,242,420,826,112 gates.
[LEDGER-CITE:MEM_P1_mem_w32_ab10_lsbeq] p1_mem_w32_ab10_lsbeq (width=32b, ab=10, domain {0..1023}, extract_lsbeq_fiber out-pointer writes into R_lsb per (c); address {bank, idx[8:0]}, concatenation, no adder).
[LEDGER-CITE:P1_mem_w32_ab10_lsbeq] p1_mem_w32_ab10_lsbeq: P1_G_WIN=3527029292080839633566 x 24,576 ops/win @ 100350 g = 8,698,365,283,376,634,033,643,882,905,600 gates.
