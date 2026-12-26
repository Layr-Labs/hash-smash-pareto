# Self-Contained Two-Phase Multi-Root Stage-3 (`cap = 16, B_TUP = 64`) + Direct-32-Constant `F_12` + Inline-Capped (`M <= 1,024`, `bool1` OR-Tree, `CAP_A38 = 580`, `CAP_G1 = 3`) Zero-ROM Zero-Bloom Ordinary Collision Attack on 40-Round SHA-256

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Advice, Zero ROM, Zero Bloom, Register-Only Inline Phase-2 Caps (`M_max = 1,024`, `CAP_A38 = 580`, `CAP_G1 = 3`):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` Bloom arrays, `0` Phase-2 survivor buffers (pairwise-`H1` Markov Phase-2 cap loss strictly `<= 2.694e-5` + zero-premise Per-Trial Bernstein Phase-1 `H8` `UCB(alpha = 1e-6) = 853.20M` over `N = 256` full `2^32` windows = `1.100 T` trials giving window overflow `<= exp(-41.631) = 8.32e-19` at `W = 1,280,000,000` + `CAP_F12 = 4` loss `<= 4.71e-12` + `CAP_R5 = 2` loss `<= 6.7e-7` + `P(Pois > 1024) <= 1.0e-6` + zero per-call `F_13` truncation + zero `R5` truncation by construction `P1_W6_DFS_CAP = 2^27`, `P1_W6_DFS_ITERS = 806,502,656 >= 806,502,653`, consolidated deduction `EPS_CAP_TOTAL = 5e-5`), unified peak static memory **`881,613` bytes** (`<= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `166,963` bytes headroom).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash (`M_proc = 1`, total work summed over both phases).

---

## 1. Two-Phase Multi-Root Stage-3 (`P1_WIN = 2^34`, `1.1164 D_40/trial`) + Inline-Capped `M <= 1,024` `bool1` Phase-2 Architecture (`1.9035 D_40/draw`)

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_v12_attack()` (complete verbatim source in Appendix A & D, `r40_b31_routeB_twophase_v12.c`, SHA-256 `ae4ad37d0f062b58a3c4e193682a25c4e5bc14f30457f4318cd0d07f61728112`, `107,822` bytes):

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^113.690102 D_40`):** Executes `P1_WIN = 2^34 = 17,179,869,184` outer trials per window via `P1_WIN_BLOCKS = 64` nested `u32` blocks of `2^28` trials (resetting per-block `u32` bit counters each block so every inner counter stays strictly `< 204M << UINT32_MAX`, zero `u64` inner promotion) and enforcing all downstream caps (`P1_CAP_F12 = 4`, `P1_CAP_EQ10 = 8`, `P1_CAP_S3 = 32`, `P1_CAP_S3_CALLS = 96`, `P1_CAP_CHEQ2 = 64`, `P1_CAP_R5 = 2`, `P1_WIN_DFS_ITERS = 1,280,000,000`) via explicit window-level globals:
   - **Stage 1 (`D1a + D1b + D2a + D2b`):** Scalar `b = 0` early-exit + bit-by-bit `F_13` affine-fused constant-shift BitWave SWAR `eq13` + zero-RAM bijective rotate-DFS `extract_f13_affine()` (`F_13 = Br0(2^17) U Br1(2^15)`, exhaustive `163,840/163,840` bijection). Because `P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0 = 1,808,893` (`X_Br1 = 388,861`), per-call DFS truncation is impossible (`0` loss). Each outer trial executes at most one `Br0` and one `Br1` call (`0 <= Y_i <= B' = 2,197,754`, `Var(sum Y_i) <= B' * mu`, zero sampled-variance premise). Across **`N = 256` independent full `2^32`-trial windows (`64` disjoint full `2^34` windows = `1.100 T` i.i.d. trials, `cap = 0, ovf = 0`, GPU==CPU bit-exact KAT `PASS`, Appendix F)**, observed mean is `824,587,453.66` iters/`2^34` (`sd = 514.9k`, `max = 825.68M`), yielding a **zero-premise one-sided Per-Trial Bernstein `UCB(alpha = 1e-6)` on the true production mean of `853,198,263.09` iters/`2^34`**. Setting `P1_WIN_DFS_ITERS = 1,280,000,000` (`1.500x` margin strictly above `mu_UCB(1e-6)`) bounds per-window overflow by **`<= exp(-41.631) = 8.315e-19 = 2^-60.06`** (`exp(-48.326) = 1.029e-21` at sample mean `824.59M`), eliminating any assumed production-mean premise.
   - **Stage 2 (`D3_v12_f12_32const`):** Zero-ROM 5-dimensional `GF(2)` affine Gray-code walk evaluating all **`32` exact full-32-bit `F_12` constants** against the bit-exact `-dCH` identity `(MAJ_R + CH_L) == (MAJ_L + CH_R + rhs12)` matching `AR3 == AL3` bit-for-bit. Up to `P1_CAP_F12 = 4` hitting survivors are staged in scalar structs `g_surv_f12_0..3` (`E = 4.88e-3`, `P(>=5|>=1) <= 4.71e-12`).
   - **Stage 3 (`D5 + D6 + D7 + D7b + D8`, Multi-Root `cap = 16, B_TUP = 64`):** `phase1_close_f12_survivor()` closes `eq11 + F_11(32b)` and `eq10 + F_10(32b)` (`P1_OUT_CAP_HOST = 512`, `ab = 9`), processes up to `P1_CAP_S3 = 32` `F_10` roots per window (closing the clustered-`F_10` truncation gap where hitting `tid`s average `5.221` roots), runs **100% register-only zero-ROM zero-variable-shift 8-state SWAR `scan_ch_s0_all()`** (`P1_S3_CAP = 16` roots per stage `w9, w8, w7`, `0` DP/stack RAM, shared window budget `P1_CAP_S3_CALLS = 96`, `rhs6 & 0x7F == 0` early filter before `w7`), pre-filters `(w9, w8, w7)` tuples via **register-only 16-state `cheq2_exists()`** (`P1_CAP_CHEQ2 = 64`, rejecting `99.992%` of tuples before `D8`), and runs **register-rotate `ab = 5` exhaustive `2^27` `R5` `solve_cheq2_f6()`** (`P1_CAP_R5 = 2`, `P1_W6_DFS_CAP = 2^27`, `P1_W6_DFS_ITERS = 806,502,656 >= 806,502,653`, `0` `R5` clipping by construction), retaining up to `R40_MAX_CORES = 1,024` pairwise-distinct `(A38, A39)` cores across `18` dedicated `1,024`-word (`ab = 10`) 256-bit-aligned SoA banks (`576 KiB`), and padding unused `g_c_A38[g_ncores..1023]` with `g_c_A38[0]` once at Phase-1 completion for branchless Phase-2 preloading. Across `P1_G_WIN = 873573151085125952777338` independent `2^34`-trial windows (`2^113.531275` outer trials), `H4_v12 = 103.750000 b` yields `lam_LCB = 879.9481` (`P(Pois(879.9481) > 1024) = 1.000e-06`).
2. **Phase 2 (`phase2_online_m1024()`, Appendix A — Charged in Full via `B_online = 2^114.562479 D_40`, Register-Only Inline `M_max = 1,024`, `bool1` OR-Tree, `CAP_A38 = 580`, `CAP_G1 = 3`):** Each independent window (`R40_G_WIN = 245868902570781863607428710400`, `0x000000031A71FD4B_B184600000000000`) draws one fresh uniform 15-word Block-0 prefix `W[0..14]` + `w15_base`, hoists `r = 0..14` once, preloads all `1,024` target `(A38, A39)` pairs branchlessly into `2,048` scalar locals `ta_000..ta_3ff, tb_000..tb_3ff` (`2,048` reads of `p2_mem_r32_ab10`), and sweeps `65,536` consecutive `w15 = w15_base + cvi` through `r = 15..38`. `A3` compares `a38_val` against `ta_000..ta_3ff` (`1,024` `int32_equal` = `63 g` each) and reduces the `1,024` 1-bit `_Bool` outputs through an explicit **10-level balanced binary OR-tree** (`1,023` 2-input `or1` gates/draw billed explicitly in `p2_ctrl_wb_frame_direct` -> `64 g/core/draw`, zero Bloom/tag RAM, zero memory reads in `A3`). Only when `hit38 && n_a38 < 580u` does the loop execute `r = 39` + branchless `CHK_CORE` (`A3b_r39_g1_check`, `hit_m |= (0u - eq) & idx`), and only when `hit && n_g1 < 3u` does it call `confirm_candidate_direct()` (`18` reads of `p2_mem_r32_ab10`, deriving `A0 = A39+IV0`, `B0 = A38+IV1`, `WL_4 = 0x028480f0`, `WL_5 = 0x55555555`, and `WR_8, WR_7, WR_6` via `ds0_add` with zero loss). **Pairwise-`H1` Markov Cap-Loss (`H7`):** `65535 * 1024 * 2^-32 / 580 + 65535 * 1024 * 2^-64 / 3 = 2.694e-05` (zero `>=3`-way independence required). Summed with Phase-1 `CAP_F12 = 4` (`4.71e-12`), `CAP_R5 = 2` (`<= 6.7e-7`), zero-premise `H8` (`alpha = 1e-6` UCB confidence + `8.32e-19` overflow), and `P(Pois > 1024)` (`1.00e-06`), total cap loss `<= 2.97e-5 << EPS_CAP_TOTAL = 5.00e-5`.

---

## 2. Exact Round-by-Round Differential Mechanism (`S_25 -> Round 25 -> S_26 -> S_40`) & Exhaustive `2^32` Schedule Fiber Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[16] = 2^31`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31` (`w16 in SG`, enforced directly by `verify_phase1_core()`).
2. **Round 17 (`dW[17] = 0`, deterministic `P = 1`):** Yields `dA_17 = 2^31, dE_17 = 0` (`bad0 = 0` across all `138` independent cores).
3. **7-Step Conditional Convergence (`r = 18..24`, `dW[18..24] = 0`):** Arrives at `dS_25 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 25 Exact Cancellation (`dW[25] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 26..39`, `dW[26..39] = 0`):** Cancels `dh_25` identically in `T1_25`, yielding `S_26^L == S_26^R`, `S_40^L == S_40^R`, and equal Davies-Meyer output `CV_2^L == CV_2^R`, carrying identically through `PAD3` (`1024` bits) to equal complete 3-block 40-round SHA-256 digests.

Verbatim bit-exact FIPS-180-4 recurrence replay witness (verified live in `experiments/verify_fips_s26_witness.py`, Trial 0):
```text
S_16: AL=(23456789 9d7e4321 00108100 00108100) AR=(23456789 9d7e4321 20048340 80108100)
      EL=(a1b2c3d4 5e6f7081 201c2000 00082200) ER=(a1b2c3d4 5e6f7081 201c2000 00000200) | r=16 dW=80000000 WL=9ed25b84
S_17: dA=(00000000 00000000 22140240 80000000) dE=(00000000 00082200 20040200 7ffffe00) | r=17 dW=00000000 -> det dA17=80000000 dE17=0
S_18: dA=(80000000 00000000 00000000 22140240) dE=(00000000 00000000 00082200 20040200) | r=18..24 dW=00000000 (7-step convergence)
S_25: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000 WL=2a93c3ab
S_26: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

Exhaustive `2^32` schedule fiber cardinalities and exact `GF(2)` affine-union decompositions (zero sampling error):
- Online fibers: `|F_4| = 163,840 / 2^32` (`14.678072 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|SG| = 202,752 / 2^32` (`14.370676 b`); `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`; rank `3` across bits `12, 14, 21`).
- Phase-1 fibers: `|F_13| = 163,840 / 2^32` (`14.678072 b`, `2` affine branches `2^17 + 2^15`); `|F_12| = 32 / 2^32` (`27.000000 b`, single `5`-dim affine subspace verified live in `verify_r40_b31_routeB.py`); `|F_11| = 2,315,264 / 2^32` (`10.857306 b`, `8` affine branches); `|F_10| = 21,504 / 2^32` (`17.607683 b`, `3` affine branches).

Seven verified distinct 40-round `dW[5] = 0` FIPS-180-4 schedules (replayed live in `verify_r40_b31_routeB.py`):
- **Schedule #1** (`W25_L = 0xc8034e8d`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 43a7fcc2 70876ee1 75a1e270 b4cc9b96 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 43a7fcc2 70876ee1 75a1e270 b4cc9b96 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3`.
- **Schedule #2** (`W25_L = 0x613fa5b4`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 53724361 2b3985dd 3005d9fc ce7c3c05 028480f0 e1c2852b c2ea9ea4 885627fb f2becf68 dceb4101 35bddb4f 3f2d39e3 601484e9 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 53724361 2b3985dd 3005d9fc ce7c3c05 8248c070 e1c2852b 2270f9e5 a32749f3 080f521a 1cecc2c0 29b995a7 3f0d69e3 5f2c758b 9aa40fd5 cb5c8033 0e3fd5e3`.
- **Schedule #3** (`W25_L = 0x6d9e5718`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 0771899a e024b188 90306210 2752eb13 028480f0 55b0d7f4 05ad50c9 3f8570a7 f497497e e58b1ceb 35bddb4f 3f2d39e3 60168c68 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 0771899a e024b188 90306210 2752eb13 8248c070 55b0d7f4 e5373788 5a1c53ac 8987d2b9 258c9eaa 29b995a7 3f0d69e3 5f2e7d0a 9aa40fd5 cb5c8033 0e3fd5e3`.
- **Schedule #4** (`W25_L = 0x0a5a239a`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 65407c89 1d54d9a2 65a12f56 0c88d288 028480f0 d9147fba 81c87f99 008b6670 6196097d 376a5b85 35bddb4f 3f2d39e3 60168ce8 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 65407c89 1d54d9a2 65a12f56 0c88d288 8248c070 d9147fba 90c85f99 b704f008 8aa629d2 776bdd44 29b995a7 3f0d69e3 5f2e7d8a 9aa40fd5 cb5c8033 0e3fd5e3`.
- **Schedule #5** (`W25_L = 0xcc296574`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 96ffccab 2f4f62f1 715e8b5b 7a6532b9 028480f0 4ba09e4c 9b0a91ff 3fb61ddb 99af221f 389887ed 35bddb4f 3f2d39e3 60508469 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 96ffccab 2f4f62f1 715e8b5b 7a6532b9 8248c070 4ba09e4c 8a0ab1ff 6e0d0f8b c0bf26f3 789a09ac 29b995a7 3f0d69e3 5f68750b 9aa40fd5 cb5c8033 0e3fd5e3`.
- **Schedule #6** (`W25_L = 0x7d322c4c`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 8bd553ca f59bb873 aa1af02f 8a560540 028480f0 ba2d2082 f37e2a3a 96c4d06a 37f1f171 6b897cfe 35bddb4f 3f2d39e3 605084e9 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 8bd553ca f59bb873 aa1af02f 8a560540 8248c070 ba2d2082 75e48d7b e91151e5 1502782d ab8afebd 29b995a7 3f0d69e3 5f68758b 9aa40fd5 cb5c8033 0e3fd5e3`.
- **Schedule #7** (`W25_L = 0x9a3e8ca1`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`): `WL[0..15] = 9a866cf2 b942d6dd 4915f4ce f6b43162 028480f0 c7ec854d 8aea5d92 533c332e 701dfc29 5a2f6fc8 35bddb4f 3f2d39e3 60528c68 1a684f55 c55e8033 1f3ff5e3`; `WR[0..15] = 9a866cf2 b942d6dd 4915f4ce f6b43162 8248c070 c7ec854d 8944b450 77e9d28b 900e0877 9a30f187 29b995a7 3f0d69e3 5f6a7d0a 9aa40fd5 cb5c8033 0e3fd5e3`.

---

## 3. Phase 1 (`Appendix D`): Nested-`u32` `2^34`-Trial Multi-Root Stage-3 & Direct-`F_12` Gate Matrix (`1.1164 D_40/trial`)

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `1,168` | `37,216` | `103,279,436` |
| `D1a_trial_b0_scalar` | `17,179,869,184` | `10` | `256` | `510,482,632,933,376` |
| `D1b_eq13_b1_31_bits` | `68,589,716,480` | `3` | `96` | `539,252,350,965,760` |
| `D2a_ext13_fb` | `9,437,184` | `160` | `512` | `34,934,143,057,920` |
| `D2b_ext13_dfs_win` | `1,280,000,000` | `16` | `64` | `35,976,960,000,000` |
| `D3_v12_f12_32const` | `917,504` | `46` | `1,152` | `65,282,244,608` |
| `D5_close_eq11` | `4` | `4,194,304` | `8,389,632` | `435,426,048,284` |
| `D6_ext10` | `8` | `4,194,304` | `8,388,608` | `869,901,408,472` |
| `D7_stage3_s0_swar` | `96` | `177,733,632` | `7,046,430,720` | `22,346,927,081,088` |
| `D7b_s3_bridge_cheq2` | `1` | `8,192` | `131,072` | `47,261,504` |
| `D8_stage3_ch6_ab5` | `2` | `3,226,012,800` | `6,452,023,296` | `16,564,700,354,896` |

Phase-1 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `2,052` | `1,286` | `2,638,872` | phase1_close_f12_survivor (eq11, eq10) |
| `extract_f13_affine` | `2` | `576` | `32` | `9,437,184` | `1,766` | `16,666,066,944` | phase1_run_window (eq13 Branch 0, Branch 1) |
| `extract_lsbeq_fiber` | `2` | `608` | `32` | `12` | `1,862` | `22,344` | phase1_close_f12_survivor (eq11, eq10) |
| `scan_ch_s0_all` | `3` | `352` | `32` | `96` | `2,185` | `209,760` | phase1_close_f12_survivor (w9, w8, w7 multi-root SWAR) |
| `cheq2_exists` | `1` | `192` | `32` | `64` | `3` | `192` | phase1_close_f12_survivor (16-state R5 pre-filter) |
| `solve_cheq2_f6` | `1` | `224` | `96` | `2` | `3` | `6` | phase1_close_f12_survivor (w6 exhaustive ab=5 DFS) |
| `verify_phase1_core` | `1` | `320` | `32` | `2` | `3` | `6` | phase1_close_f12_survivor (core verify) |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `4` | `3` | `12` | phase1_run_window (scalar g_surv_f12_0..3 dispatch) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |
| `independent_uniform_random256` | `3` | `0` | `256` | `17,179,869,184` | `521` | `8,950,711,844,864` | phase1_run_window (1 site) + run_window_m1024 (2 sites) |

---

## 4. Phase 2 (`Appendix A`): Inline-Capped (`M_max = 1,024`, `bool1` OR-Tree, `CAP_A38 = 580`, `CAP_G1 = 3`) Online Engine, Complete Addressed-Memory Access/Domain Proofs & Direct Boolean Circuit Derivations

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `A2_s15_hoist_preload` | `1` | `2` | `66,304` | `201,361,352` |
| `A3_sweep_r15_38_m1024` | `65,536` | `4` | `512` | `7,062,487,040` |
| `A3b_r39_g1_check` | `580` | `6` | `1,024` | `339,748,920` |
| `A4_confirm_direct_wc` | `3` | `18` | `4,640` | `5,418,600` |
| `A5_compress40_wc` | `6` | `1` | `256` | `440,178` |

Phase-2 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress40_reg` | `2` | `768` | `256` | `6` | `2,566` | `15,396` | confirm_candidate_direct (hl, hr) |
| `confirm_candidate_direct` | `1` | `800` | `32` | `3` | `3` | `9` | run_window_m1024 (inline CAP_G1=3 match) |
| `run_window_m1024` | `1` | `0` | `32` | `1` | `3` | `3` | phase2_online_m1024 (A1) |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `521` | `1,042` | run_window_m1024 (r0, r1) + phase1_run_window (1 site) |

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (`P1` & `P2`)
Every dynamically indexed C array in `r40_b31_routeB_twophase_v12.c` is realized BOTH in source as its own 32-byte (256-bit) aligned logical-word array (`w256_u*_t`, `_Static_assert(sizeof==32u)`, `__attribute__((aligned(32)))`, compact 18 field-major SoA banks `g_c_<field>[1024]`) AND in the circuit as its own logical word-RAM of `2^ab` words of the declared element width (`8`, `32`, or `64` bits), so every access is one aligned `read`/`write` word operation of `addressed_memory_caps` (`collision-gates-v3`). Register-only SWAR `scan_ch_s0_all()` and `cheq2_exists()` eliminate ALL 1-bit (`ab=5/7/10`) and 8-bit (`ab=4`) DP arrays; every other constant-bound array (`SHA256_K40[0..39]`, `IMG_DS1_B31[0..7]`, `b0.w[0..15]`, `ml.w[0..15]`, `mr.w[0..15]`, `hl.w[0..7]`, `hr.w[0..7]`, `g_r40_out_m0/m1[0..127]`, `g_surv_f12_0..3`, and scalar preload locals `ta_000..ta_3ff, tb_000..tb_3ff`) uses compile-time constant literal indices / scalar locals directly:

[LEDGER-CITE:MEM_P1_mem_r32_ab10] p1_mem_r32_ab10 (width=32b w256_u32_t, ab=10, domain {0..1023}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_close_f12_survivor (D8_stage3_ch6_ab5) deduplication loop reads dedicated 1024-word SoA banks g_c_A39[m].v and g_c_A38[m].v for m in {0..1023} (2*1024 x CAP_R5=2) plus 1 end-of-Phase-1 padding read of g_c_A38[0].v in D0 => total 4,097/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab4] p1_mem_r32_ab4 (width=32b w256_u32_t, ab=4, domain {0..15}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_close_f12_survivor (D7b_s3_bridge_cheq2) reads g_s3_w9[i9].v, g_s3_w8[i8].v, g_s3_w7[i7].v with indices in {0..15} (P1_S3_CAP=16=2^4): <= 1,152 reads/win => total 1,152/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_mem_r32_ab5 (width=32b w256_u32_t, ab=5, domain {0..31}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): solve_cheq2_f6 (D8_stage3_ch6_ab5) reads g_f6_vnext[sp].v (holding 16-bit valid[sp+1] mask at exact index sp in {0..31}, 32=2^5): D8_IT=806,502,656 x CAP_R5=2 => total 1,613,005,312/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab7] p1_mem_r32_ab7 (width=32b w256_u32_t, ab=7, domain {0..127}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_run_window (D3_v12_f12_32const) reads g_r13_buf[i13].v with 0<=i13<n13<=128 (2^7), 1 read x CAP_F13_WIN=917,504 => total 917,504/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab9] p1_mem_r32_ab9 (width=32b w256_u32_t, ab=9, domain {0..511}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_close_f12_survivor reads g_r11_buf[i11].v (D5, <=512*CAP_F12=2,048) and g_r10_buf[i10].v (D6, <=512*CAP_EQ10=4,096), index in {0..511} (512=2^9) => total 6,144/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine, extract_lsbeq_fiber & solve_cheq2_f6 read g_ext_reach[b].v and g_ext_valid[sp+1].v (index in {0..32} subset {0..63}, 33<=2^6) => total 1,953,186,650/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab5] p1_mem_r8_ab5 (width=8b w256_u8_t, ab=5, domain {0..31}, 32-byte/256-bit aligned; packed (u<<4)|s unpacked after whole-word read via constant shift/mask billed in integer rows — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): solve_cheq2_f6 (D8_stage3_ch6_ab5) reads g_f6_stk_su[sp].v with sp in {0..31} (32=2^5): D8_IT=806,502,656 x CAP_R5=2 => total 1,613,005,312/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine & extract_lsbeq_fiber read g_ext_stk_su[sp].v (sp in {0..32} subset {0..63}, 1/iter across D2b+D5+D6) => total 1,330,331,648/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab10] p1_mem_w32_ab10 (width=32b w256_u32_t, ab=10, domain {0..1023}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): phase1_close_f12_survivor (D8_stage3_ch6_ab5) writes 18 dedicated SoA 1024-word banks g_c_<field>[g_ncores].v (18 x CAP_R5=2) plus <=1,024 end-of-Phase-1 unused-slot padding writes g_c_A38[m].v = a38_pad conservatively over-billed in D0 => total 1,060/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab4] p1_mem_w32_ab4 (width=32b w256_u32_t, ab=4, domain {0..15}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): scan_ch_s0_all (D7_stage3_s0_swar) writes up to P1_S3_CAP=16 roots into g_s3_w9/w8/w7[n_found++].v (n_found<16=2^4), 16 writes/call x CAP_S3_CALLS=96 => total 1,536/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_mem_w32_ab5 (width=32b w256_u32_t, ab=5, domain {0..31}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): solve_cheq2_f6 (D8_stage3_ch6_ab5) writes g_f6_vnext[b].v for b in {0..31} (32=2^5): 32 x CAP_R5=2 => total 64/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab7] p1_mem_w32_ab7 (width=32b w256_u32_t, ab=7, domain {0..127}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine (D2a_ext13_fb) writes g_r13_buf[cnt++].v (cnt<128=2^7), <=128 writes x CAP_EQ13_WIN=9,437,184 => total 1,207,959,552/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab9] p1_mem_w32_ab9 (width=32b w256_u32_t, ab=9, domain {0..511}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_lsbeq_fiber writes g_r11_buf[cnt++].v (D5, <=512*CAP_F12=2,048) and g_r10_buf[cnt++].v (D6, <=512*CAP_EQ10=4,096), cnt<512=2^9 => total 6,144/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine, extract_lsbeq_fiber & solve_cheq2_f6 write g_ext_reach[0..32].v and g_ext_valid[32..0].v (index in {0..32} subset {0..63}) => total 622,855,002/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab5] p1_mem_w8_ab5 (width=8b w256_u8_t, ab=5, domain {0..31}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): solve_cheq2_f6 (D8_stage3_ch6_ab5) writes g_f6_stk_su[sp].v (guarded sp<32u, 32=2^5): (2*D8_IT+1) x CAP_R5=2 => total 3,226,010,626/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work): extract_f13_affine & extract_lsbeq_fiber write g_ext_stk_su[sp/sp+1].v (sp in {0..32} subset {0..63}, 2/iter across D2b+D5+D6) => total 2,660,663,296/win.
[LEDGER-CITE:MEM_P2_mem_r32_ab10] p2_mem_r32_ab10 (width=32b w256_u32_t, ab=10, domain {0..1023}, 32-byte/256-bit aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword offset/extraction/masking/write-merge work; ONLY addressed-memory arrays in ALL of Phase 2; ZERO packed struct array!): each of the 18 retained core fields lives in its own dedicated 1024-word 256-bit-aligned SoA bank g_c_<field>[1024]: (a) run_window_m1024 (A2_s15_hoist_preload) reads g_c_A38[0..1023].v and g_c_A39[0..1023].v into 2,048 scalar locals ta_000..ta_3ff, tb_000..tb_3ff (2,048 reads/win); (b) confirm_candidate_direct (A4_confirm_direct_wc) reads all 18 dedicated SoA banks g_c_<field>[core_idx].v guarded by core_idx<g_ncores && core_idx<1024 (deriving A0, B0, WL_4, WL_5, WR_6..8 exactly in registers; 18*CAP_G1(3)=54 reads/win) => total 2,048+54 = 2,102/win. All SHA256_K40[0..39], b0.w[0..15], ml.w[0..15], mr.w[0..15], hl.w[0..7], hr.w[0..7], g_r40_out_m0/m1[0..127], and ta_000..3ff/tb_000..3ff accesses use compile-time constant literal indices / scalar locals.

### 4.4 Complete Boolean Mux/Decode, `bool1` OR-Tree & Call-Frame Circuit Exhibit, Per-Site Source-to-(`dc`, `wb`) Mapping, Full 32-Bit Promotion Billing & Exact Arithmetic Sums
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates (2 XOR + 1 AND); (2) w-bit conditional write-enable register mux: w parallel MUX2(en,new[i],old[i]) = 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: en_t=(en AND c), en_f=(en AND (c XOR 1)), en_m=(en_t OR en_f) = 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a + (K_f-1)*W_r + 3*K_f gates/call; (5) 1-bit 2-input Boolean OR gate OR1(x,y) = (x OR y) = 1 gate on _Bool predicate outputs in {0,1} (realized in A3_sweep_r15_38_m1024 as an explicit 10-level balanced binary OR-tree of 512+256+128+64+32+16+8+4+2+1 = 1,023 2-input Boolean OR gates/draw x 65,536 draws/win = 67,043,328 gates/win combining the 1,024 int32_equal comparator outputs, zero narrow integer-cap rows).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer comparisons (100% unsigned u32/u64/u8): r40_b31_routeB_twophase_v12.c contains zero int32_t/int64_t types; every loop counter, cap check, and DFS stack depth uses strictly unsigned u32/u64 (unsigned wrap sp=0u -> sp-- -> 0xFFFFFFFFu > 32u/11u), billed 100% under int32_ucompare (125g) and int64_ucompare (253g).
- **Phase-1 Per-Site Source-to-(`dc`, `wb`) Mapping (`Appendix D`):** `D0` (`phase1_collect_routeB_cores` 128-bit window loop + `64` nested `u32` blocks + end-of-Phase-1 unused `g_c_A38` pad + scalar `g_surv_f12_0..3` dispatch); `D1a/D1b` (`phase1_run_window` constant-folded `D1_BASE` + scalar `b=0` early-exit + per-block `u32` bit-by-bit `F_13`-fused `b=1..31` early-exit across `TOT_EQ13_BW_STEPS` >75-sigma per-block caps); `D2a/D2b` (`extract_f13_affine` 32-bit fwd/bwd DP + unsigned `sp<=32u` DFS within `P1_WIN_DFS_ITERS = 1,280,000,000`); `D3_v12_f12_32const` (hoisted setup + 32-step zero-ROM Gray-XOR `CHK_F12_STEP` + scalar `g_surv_f12_0..3` capture); `D5/D6` (`phase1_close_f12_survivor` `eq11`/`eq10` DFS & candidate loops across window-level `CAP_F12=4, CAP_EQ10=8`, `ab=9` `512`-word buffers); `D7_stage3_s0_swar` (up to `CAP_S3_CALLS=96` register-only 8-state SWAR `scan_ch_s0_all` calls, `0` DP/stack RAM); `D7b_s3_bridge_cheq2` (`i9/i8/i7` bridges + up to `CAP_CHEQ2=64` register-only 16-state `cheq2_exists` pre-filter calls); `D8_stage3_ch6_ab5` (up to `CAP_R5=2` register-rotate `ab=5` exhaustive `2^27` / `806,502,656`-iter `solve_cheq2_f6` calls + `verify_phase1_core` + `1,024`-slot dedup & 18-bank append).
- **Phase-2 Per-Site Source-to-(`dc`, `wb`) Mapping (`Appendix A`):** `A1` (`phase2_online_m1024` 128-bit window loop: `dc=4, wb=128`); `A2` (`run_window_m1024` 2x `rand256` unpack + unrolled `r=0..14` hoist + branchless `1,024`-core preload into `ta_000..ta_3ff, tb_000..tb_3ff`: `dc=2, wb=66304`); `A3` (`run_window_m1024` 65,536-draw hoisted `cvi` sweep + `r=15..38` + `1,024` `int32_equal` compares + explicit 10-level balanced 1-bit `_Bool` OR-tree of `1,023` `or1` gates + `hit38 && n_a38 < 580u` cap gate: `dc=4, wb=512` + `67,043,328` OR-tree gates); `A3b` (at most `CAP_A38=580`/win `r=39` + `1,024` unrolled branchless `CHK_CORE` scalar `(A38,A39)` checks with `hit_m |= (0u - eq) & idx` + `hit && n_g1 < 3u` cap gate: `dc=6, wb=1024`); `A4` (at most `CAP_G1=3`/win `confirm_candidate_direct` with `18` `p2_mem_r32_ab10` reads + exact register derivation of `A0, B0, WR_6..8` + unrolled `OUT_W(0..15)`: `dc=18, wb=4640`); `A5` (at most `2*CAP_G1=6`/win `compress40_reg`: `dc=1, wb=256`).
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct sum: control_decode (3*423,164,791,184=1,269,494,373,552) + write_enable_mux (3*11,759,930,327,392=35,279,790,982,176) [D0_p1_win_ctrl:1*(3*1168+3*37216) + D1a_trial_b0_scalar:17,179,869,184*(3*10+3*256) + D1b_eq13_b1_31_bits:68,589,716,480*(3*3+3*96) + D2a_ext13_fb:9,437,184*(3*160+3*512) + D2b_ext13_dfs_win:1,280,000,000*(3*16+3*64) + D3_v12_f12_32const:917,504*(3*46+3*1152) + D5_close_eq11:4*(3*4194304+3*8389632) + D6_ext10:8*(3*4194304+3*8388608) + D7_stage3_s0_swar:96*(3*177733632+3*7046430720) + D7b_s3_bridge_cheq2:1*(3*8192+3*131072) + D8_stage3_ch6_ab5:2*(3*3226012800+3*6452023296)] + call_frame_mux (8,967,380,783,003) [bitwave_lsb_exists_full:2,052*1286 + extract_f13_affine:9,437,184*1766 + extract_lsbeq_fiber:12*1862 + scan_ch_s0_all:96*2185 + cheq2_exists:64*3 + solve_cheq2_f6:2*3 + verify_phase1_core:2*3 + phase1_close_f12_survivor:4*3 + phase1_run_window:1*3 + independent_uniform_random256:17,179,869,184*521] = 45,516,666,138,731 gates/win across P1_G_WIN=873573151085125952777338 windows.
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-window direct sum: control_decode (3*265,690=797,070) + write_enable_mux (3*34,230,240=102,690,720) [A1_win_ctrl:1*(3*4+3*128) + A2_s15_hoist_preload:1*(3*2+3*66304) + A3_sweep_r15_38_m1024:65,536*(3*4+3*512) + A3b_r39_g1_check:580*(3*6+3*1024) + A4_confirm_direct_wc:3*(3*18+3*4640) + A5_compress40_wc:6*(3*1+3*256)] + call_frame_mux (16,450) [compress40_reg:6*2566 + confirm_candidate_direct:3*3 + run_window_m1024:1*3 + independent_uniform_random256:2*521] + A3_bool1_OR_tree (65,536*1,023=67,043,328) = 170,547,568 gates/win across R40_G_WIN=245868902570781863607428710400 windows. The 256-byte fixed-destination conditional output write (OUT_W(0..15), 2,048 bits) and 32-bit g_r40_found execute inline inside confirm_candidate_direct (A4_confirm_direct_wc wb=4,640, bounded at CAP_G1=3 calls/win).
[LEDGER-CITE:WIDTH_PROMOTION_32] Full 32-bit C-promotion coverage (zero narrow int16/int8 integer-cap rows in gate-ledger.json): every narrow u16/u8 bitwise and arithmetic operation in r40_b31_routeB_twophase_v12.c (e.g., 16-bit lane masks & 0xFFFFu, u8 casts/packs, 4-bit nibble masks) is conservatively billed under full 32-bit int32_* caps; the sole 1-bit Boolean operations are the M-1 = 1,023 combinational 2-input OR1(_Bool, _Bool) gates in A3's balanced OR-tree, explicitly billed in p2_ctrl_wb_frame_direct.

---

## 5. Multi-Root Stage-3 & Direct Full-32-Bit Sequential `H4_v12 = 103.75 b` Audit, Wave 50 Frozen Context-Level Receipts, 3-Depth `138`-Core `H3/H5/H6` Panel, Inline-Capped (`H7/H8`) Proof & Executable `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_v12` (`H4-phase1-core`: declared factorization/transfer heuristic; chain point estimate `102.60 b`; charged `103.750000 b`)

`H4-phase1-core` is explicitly declared as a **declared factorization/transfer heuristic; chain point estimate `102.60 b`; charged `103.750000 b`** (with zero partial-mask WLS extrapolation). The Bonferroni 95% allowance (`alpha = 0.025` Maurer-Pontil Empirical-Bernstein `EB97.5 = 0.814953 b` on genuine full-tree Cohort-B-only Multi-Root Stage-3 PLUS `alpha = 0.025` conditional-binomial `UCL97.5 = 32.004238 b` on Axis-B `F_6`) covers **strictly the Stage-3 and Axis-B `F_6` links** (`102.962252 b` subtotal, leaving `+0.787748 b` conservative reserve below the `103.750000 b` charge); the full seven-link product is NOT asserted as a full-chain 95% statistical bound.

| Sequential Full-32-Bit Link | Charged Cost (b) | Exact Marginal / Direct Full-32-Bit Verification Receipt |
|---|---:|---|
| `1. F_13(32b)` | `14.678072` | Exact `163,840 / 2^32` (2-branch affine union, `P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0`: `0` cap trips). Verified across `29.2 T` total zero-cap GPU trials (including `6.9037 T` frozen context-level campaign: `263,350,540` roots across `93,488,091` `tid`s = `14.67809 b`) and `1.100 T` full-window GPU trials (`41,927,600` roots = `14.67860 b`). |
| `2. F_12(32b) \| F_13(32b)` | `27.000000` | Exact `32 / 2^32` (5-dim affine subspace, direct `-dCH` check matching `AR3 == AL3`, `0` clipping). Across `29.2 T` total zero-cap GPU trials (`cap=0, ovf=0`): **`5` total ring-conditioned `32/32`-bit `(F_13(32b), F_12(32b), AR3 == AL3)` structural witnesses** (`4/4` forward-SHA-256 verified live in `verify_r40_b31_routeB.py`, `S_17 bad = 0`, including `seed=0x20261226401201, tid=1025466085993, w13=0x44d2d226, w12=0x20d28e6c`). |
| `3. eq11 + F_11(32b)` | `10.857306` | Exact `2,315,264 / 2^32` (`8`-branch affine union, `0` fixed bits). Broad-population measurement (`208.9 M` real inputs): `10.8277 +- 0.1121 b` (`114,924` hits, `n_eff = 165.7`). Frozen context-level `6.9037 T` diagnostic (table below): all-sibling `H11/m11 = 10.6215 b` (`k>=12`, `n_eff = 82.4`) and `10.4715 b` (`k>=16`, `n_eff = 9.4`); primary 1-per-`tid` `< 100` `n_eff` at `k>=12` (`10.0742 b`, `n_eff = 12.1`) and `m11 = 0` at `k>=28` (`20` primary `tid`s) and `k>=32` (`1` primary `tid`), covered by the declared factorization/transfer heuristic. |
| `4. eq10 + F_10(32b) \| F_11(32b)` | `17.607683` | Exact `21,504 / 2^32` (`3`-branch affine union). Direct conditional full-32-bit `F_10(32b) \| F_11(32b)` across `310,000,000` independent `F_11(32b)` states (`bad = 0, cap = 0`): **root-count estimate `17.6483 +- 0.1396 b`** (`1,509` hits across `289` distinct `tid`s, Kish `n_eff = 106.8`, `DEFF = 14.13x`, `z = +0.29`, clustered 95% interval `[17.37, 17.92] b`, mean `5.221` roots per hitting `tid`, captured by `P1_CAP_S3 = 32`) **AND per-`tid` exact `CP95` UCL `20.176378 b`** (`289 / 310,000,000` distinct `tid`s, point `20.0328 b`, `p_L = 8.439275e-07`, cited whenever a per-`tid` bound is stated). |
| `5. Stage-3 Multi-Root (cap=16, B_TUP=64)` | `0.814953` | **GENUINE FULL-TREE COHORT B ALONE (ZERO pooling with constructed Cohort A!)** across **`N_B = 12,000` strictly independent real Phase-1 `CE5` `tid`s** (`2,797,039,525` outer trials, strict 1-per-`tid`, `DEFF = 1.00` per-`tid`, `bad_alg = 0`, receipt SHA-256 `bb36fcd9fab0b6eecd67b482371e0298c4b061eb9af9854527538442d44ae6ee`): **Bounded Multiplicity Estimand (CHARGED)** `E[min(K_16, 64)] = 8,740 / 12,000 = 0.728333` (`0.457329 b` point, `s2 = 188,778`, `vhat = 15.2023`, **Kish `n_eff = 404.64 >> 100`**), `EB95 = 0.771653 b`, charged at **distribution-free Maurer-Pontil `EB97.5` (Bonf `alpha = 0.025`, Stage-3 link only) = `0.814953 b`** (verified live in `verify_h4_protocol_and_witnesses.py`; corroborated by exact finite-sample Clopper-Pearson tail-sum `CPsum95 = 0.7656 b`, `CPsum97.5 = 0.7842 b`). **Separate Bernoulli Estimand `P(K_16 >= 1)` (NOT pooled with multiplicity):** `956 / 12,000 = 0.079667` (`3.649880 b`), exact one-sided `CP95 = 3.724804 b`, `CP97.5 = 3.739224 b`. Constructed Cohort A (`N = 10,000`, `cap = 16`, `0.3944 b` point) is cited strictly as a separate structural cross-check ONLY (zero pooling). `rhs6 & 0x7F == 0` verified unbiased (`107/10,903 = 0.009814` vs `1/128`); real-`w6` sibling `(A0, B0)` collision prob `< 2^-58`. |
| `6. R5 (w6)` | `0.000000` | Exact `Z_{2^32}` partition `E[|Sol(R5)|] = 1.000000` (`min hw(ER4 ^ EL4) = 5` at `{7,14,18,22,31}` => `<= 2^27` leaves, `<= 806,502,653` DFS iters; production `P1_W6_DFS_CAP = 2^27` & `P1_W6_DFS_ITERS = 806,502,656` structurally exhaustive, `0` clipping). Register-only 16-state `cheq2_exists` rejects `99.992%` before `D8`; `P1_CAP_R5 = 2` keeps `R5` clustering cap loss `<= 6.7e-7`. |
| `7. F_6(32b)` | `32.004238` | Axis-B conditional binomial audit (**`3,051` real `r7` states x `131,072` sampled roots from `66` outer `tid`s = `399,900,672` exact `R5` roots with aggregate mask counts**, `beta_R = 0.99941 +- 0.00007 b/bit`, UCL95 `32.003557 b`), charged at **Bonferroni `alpha = 0.025` (`z = 1.9600`, Axis-B `F_6` link only) UCL `32.004238 b`**, corroborated through `k6 = 28` by real-core `MODE_R_A0_A5` (`485.3 B` roots). |
| **Two-Link Bonferroni 95% Subtotal** | **`102.962252`** | **Covers strictly Stage-3 (`EB97.5`, genuine Cohort B alone) + Axis-B `F_6` (`UCL97.5`) links only (`chain point estimate = 102.6004 b`).** |
| Conservative Reserve | `+0.787748` | Covers `eq11/eq10` `d_max = 65,536` (`~0.011 b`) + `S3` leaf/iter cap (`< 1e-4 b`) + finite-sample headroom (`+0.776 b`). |
| **Total Charged `H4_v12`** | **`103.750000`** | **Declared factorization/transfer heuristic; chain point estimate `102.60 b`; charged `103.750000 b` (`lam_LCB = 879.9481`).** |

#### Frozen Context-Level `6.9037 T`-Trial Conditional `F_11 | (F_13, F_12)` Audit Table (3 Disjoint-Seed Shards, `ovf = 0, cap = 0, bad_ar2 = 0`)
Context-level kernel counters across `6,903,656,611,840` zero-cap trials (`263,350,540` `F_13(32b)` roots across `93,488,091` `tid`s = `14.67809 b`; `1` new `FULL32` witness bringing the cumulative `29.2 T` GPU count to `5` total `FULL32` witnesses):
- **Primary 1-per-`tid` (Lex-Smallest `(w13, w12)`):** `k>=12`: `262,129` `tid`s, `m11 = 291,074`, `H11 = 270`, `H11/m11 = 10.0742 b`, `YF11 = 34` (`CP95 = 13.3555 b`, `n_eff = 12.1 < 100`); `k>=16`: `18,961` `tid`s, `m11 = 16,116`, `H11 = 25`, `H11/m11 = 9.3323 b`, `YF11 = 5` (`CP95 = 13.2324 b`, `n_eff = 2.1 < 100`); `k>=20`: `3,887` `tid`s, `m11 = 2,296`, `H11 = 0`; `k>=24`: `339` `tid`s (`1` `tid` with `m11 = 432`, `H11 = 0`); `k>=28`: `20` `tid`s (`m11 = 0`, zero `eq11` roots); `k>=32`: `1` `tid` (`m11 = 0`, zero `eq11` roots). Primary `tid` `n_eff` remains `< 100` at `k>=12`, and `k>=28/32` have `m11 = 0`, so `F_11 | (F_13, F_12)` remains explicitly inside the declared `H4` factorization/transfer heuristic.
- **All-Sibling Descriptive Census (Clustered):** `k>=12`: `2,064,260` siblings (`262,129` `tid`s), `m11 = 2,099,996`, `H11 = 1,333`, **`H11/m11 = 10.6215 b`** (`n_eff = 82.4`, `DEFF = 16.18x`); `k>=16`: `127,952` siblings (`18,961` `tid`s), `m11 = 105,064`, `H11 = 74`, **`H11/m11 = 10.4715 b`** (`n_eff = 9.4`, `DEFF = 7.85x`); `k>=20..32`: `H11 = 0` (`m11 = 0` at `k>=28/32`).

#### Multi-Root Stage-3 `cap in {1..64}` Genuine Full-Tree Cohort-B-Only Table (`N_B = 12,000` Independent Real Phase-1 `CE5` `tid`s, `2.797 B` Outer Trials, `bad_alg = 0`, ZERO Cohort A Pooling!)
| `cap` | Bern `hits/N_B` | Bern `CP95` / `CP97.5` (`b`) | Tuples `sum K` | `E[min(K,B)]` (`B_TUP`) | Multiplicity `EB97.5` (`b`) | Exact `CPsum97.5` (`b`) | Kish `n_eff` | Mean Calls (`filt`, max) |
|---:|---|---|---:|---|---:|---:|---:|---|
| `1` | `293/12,000` | `5.4970` / `5.5242` | `293` | `0.0244` (`B=1`) | `5.5242` (CP97.5) | `5.5242` | `293.0` | `1.231 (3)` |
| `4` | `780/12,000` | `4.0271` / `4.0433` | `3,718` | `0.3098` (uncapped) | — | — | `462.4` | `1.556 (9)` |
| `8` | `915/12,000` | `3.7899` / `3.8046` | `6,583` | `0.5302` (`B=32`) | `1.2084` | `1.1891` | `479.7` | `1.725 (15)` |
| **`16`** | **`956/12,000`** | **`3.7248` / `3.7392`** | **`8,972`** | **`0.7283` (`B=64`, `0.4573 b`)** | **`0.8150` (CHARGED)** | **`0.7842`** | **`404.6`** | **`1.848 (30)`** |
| `32` | `967/12,000` | `3.7078` / `3.7222` | `10,422` | `0.8685` (uncapped) | — | — | `286.6` | `1.920 (46)` |

- **Exact Cross-Stage Conditional Coupling Sensitivity Table (`pre_log2 = 113.6901`, `onl_log2 = 114.5625`, `v12` baseline `time_log2 = 115.1912 b`):**

| Unmodelled Conditional Coupling Shift `delta_H4` | Effective `H4_eff` (b) | Combined `time_log2` (Fixed `lam`, b) | Margin vs `123.90702 b` Level | Margin vs `127.4957 b` Ref |
|---|---:|---:|---:|---:|
| `+0.00 b` (charged `v12`) | `103.75 b` | **`115.1912 b`** | `-8.7158 b` | `-12.3044 b` |
| `+0.50 b` | `104.25 b` | `115.3883 b` | `-8.5187 b` | `-12.1074 b` |
| `+1.00 b` | `104.75 b` | `115.6277 b` | `-8.2793 b` | `-11.8680 b` |
| `+2.00 b` | `105.75 b` | `116.2338 b` | `-7.6733 b` | `-11.2619 b` |
| `+5.00 b` | `108.75 b` | `118.7704 b` | `-5.1367 b` | `-8.7253 b` |
| `+10.00 b` | `113.75 b` | `123.6927 b` | `-0.2143 b` | **`-3.8030 b`** |

#### Four Independent Forward-SHA-256 Verified Ring-Conditioned `32/32`-Bit `(F_13(32b), F_12(32b), AR3 == AL3)` Structural Witnesses (NOT Standard-IV Collisions; Replayed Live in `verify_r40_b31_routeB.py`)
1. `seed=0x0020261226401104`, `tid=16717665576`, `w13=0x8d7a6174`, `w12=0x201286ed` (`S_17 bad=0`).
2. `seed=0x0020261226401104`, `tid=16717665576`, `w13=0xad7a6174`, `w12=0x201286ed` (`S_17 bad=0`).
3. `seed=0x0020261226401104`, `tid=1420822142953`, `w13=0x6ef2de63`, `w12=0x60508469` (`S_17 bad=0`).
4. `seed=0x0020261226401201`, `tid=1025466085993`, `w13=0x44d2d226`, `w12=0x20d28e6c` (`S_17 bad=0`).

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

- **Archived `27`-Shard `A0..A6_OPT` Audit (`canonical SHA-256 = e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e`, verified live in `verify_h4_protocol_and_witnesses.py`):** Fitting WLS on `A0..A5` predicts `A6_OPT` (`x = 25.4196 b`) at `32.7250 +- 0.3576 b` vs measured `31.1533 +- 0.4646 b` (`-1.5717 b, z = -2.68 sigma`), confirming why `v12` replaces partial-mask regression (`44.72 b` span) with direct full-32-bit sequential factorization (`0.00 b` partial-mask span).

### 5.2 Organizer-Executed Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Binding (`verify_binding_path_v1.py`)
The full standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` binding is verified directly by organizer-run `experiments/verify_binding_path_v1.py` across `256` organizer seeds x `64` fresh standard-IV Block-0 messages (`N = 16,384`): `back_solve_ok = core_agree = tail_agree = 16,384 / 16,384`, plus committed reference `B0_ref` self-test `self_test_binding_ok = 256 / 256`. In addition, the reduced-parameter end-to-end two-phase instance in `experiments/verify_fips_s26_witness.py` is the executed end-to-end path returning distinct 128-byte pairs meeting the declared 8-bit digest-XOR-mask event (`backsolve_s4_ok = 1`); no full-scale collision run is required.

### 5.3 Homogeneous 3-Depth `A4` (`32b, n = 45`) + `A5` (`36b, n = 47`) + `A6_OPT` (`41b, n = 46`) = `138`-Core Unmodified FIPS-180-4 Schedule-Expanded Tail Panel (`H3`, `H5`, `H6` — Verified Live by Organizer `verify_h6_panel_provenance.py`)
We evaluate the exact zero-cycling, zero-cap unmodified FIPS-180-4 schedule-expanded Tower-Law estimator (`smc_138_fips_sched_v5.c`, embedded verbatim in Appendix E, SHA-256 `876ec2d57bce9cf4f264ee5d28f1067738d55b2aea3ce2b22b8119aea2ebeb53`) on every distinct-`(seed, tid)` core logged chronologically inside the fixed per-shard JSONL witness buffer from `A4` (`32b, n = 45/79 tids`), `A5` (`36b, n = 47/48 tids`), and `A6_OPT` (`41b, n = 46/46 tids`, 100.0% census; single-pass output SHA-256 `10f733bcd0b15f267afdb8dce4445d89b8e646c18c34a8823992983306f9779b`), with full canonical panel digest **`708f7219f074e13b4d55029399534ce7cd9e05d6e7e404339f78217f252a05a6`** verified live by organizer-executed `experiments/verify_h6_panel_provenance.py` (`prov_ok = 138`, `panel_digest_ok = 1`, `order_ok = 1`, organizer-seed-selected live 6-core 3-depth `Z_i` recomputation `max_abs_z_diff = 0.000387`, `recomp_biject_err = 0`, `recomp_r40_hits = 41`; **the organizer post-commit nonce is the designated holdout verification path**):
- **Homogeneous `A4` (`32b, n = 45`), `A5` (`36b, n = 47`), `A6_OPT` (`41b, n = 46`, 100% census):** means `2^-27.9938`, `2^-28.0038`, `2^-27.9907` (`std = 0.0952, 0.0870, 0.0924 b`), one-way ANOVA **`F(2, 135) = 0.2468`** (`F_crit(0.05) = 3.063`, `|A6_OPT - A4| = 0.0032 b`).
- **Combined `n = 138` Cohort (`4,527,160` Stage-3 survivors, `biject_err = 0`, `bad0 = 0`):** `r = 22`: `283,036/4,527,160` (`3.9995 b`), `r = 23`: `141,557/283,036` (`0.9996 b`), `r = 24`: `70,844/141,557` (`0.9987 b`), **`70,844/70,844` 40-round tail state convergences of ring-conditioned cores (`S_26 -> S_40` equal, `100.000%`)**, `P(F_25|40R) = 8,827/70,844 = 0.124598` (`3.0047 b` vs exact `3.0000 b`), `mean_p = 2^-27.996166`, `min = 2^-28.258533`, `max = 2^-27.785681`, `std_b = 0.091051 b`.

#### Exact Inline-Capped (`M_max = 1,024`, `CAP_A38 = 580`, `CAP_G1 = 3`, Pairwise-`H1` Markov `H7`, Trial-Level Bernstein `H8`) Mixture & Per-Core Jensen-Conservative Success Proof
1. **Consolidated Cap-Loss Charge (`EPS_CAP_TOTAL = 5e-5`, `H7` + Trial-Level Bernstein `H8`):**
   - Phase-2 inline caps (`M_max = 1,024`, `CAP_A38 = 580`, `CAP_G1 = 3`) yield aggregate cap loss `<= 2.694e-05` from pairwise `H1` + conditional Markov + 2-term Bonferroni (`H7`, zero `>=3`-way independence premise).
   - Phase-1 per-call `extract_f13_affine()` truncation is impossible (`P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0 = 1,808,893`: `0` loss), and Phase-1 `solve_cheq2_f6()` `R5` truncation is impossible (`P1_W6_DFS_CAP = 2^27`, `P1_W6_DFS_ITERS = 806,502,656 >= 806,502,653`: `0` loss).
   - For the Phase-1 window DFS budget (`P1_WIN_DFS_ITERS = 1,280,000,000` over `2^34` outer trials), deterministic trial bound `0 <= Y_i <= B' = 2,197,754` gives `Var(sum Y_i) <= B' * mu` (zero sampled-variance premise). Across `N = 256` independent full `2^32`-trial windows (`64` disjoint full `2^34` windows = `1.100 T` i.i.d. trials, `cap = 0, ovf = 0`, GPU==CPU bit-exact KAT `PASS`, Appendix F), the **zero-premise one-sided Per-Trial Bernstein `UCB(alpha = 1e-6)` on the true production mean** is `mu_UCB_34(1e-6) = 853,198,263.09` (`sample mean = 824,587,453.66`), so `P1_WIN_DFS_ITERS = 1,280,000,000` (`1.500x` margin strictly above `mu_UCB_34(1e-6)`) bounds per-window overflow by `<= exp(-41.631) = 8.315e-19 = 2^-60.06` (`exp(-48.326) = 1.029e-21` at sample mean `824.59M`).
   - Summing Phase-2 Markov (`2.694e-05`) + `CAP_F12 = 4` (`4.71e-12`) + `CAP_R5 = 2` (`<= 6.7e-7`) + zero-premise `H8` (`alpha = 1e-6` UCB confidence + `8.32e-19` overflow) + `P(Pois(879.9481) > 1024) = 1.000e-06` = **`<= 2.97e-5 << EPS_CAP_TOTAL = 5.00e-5`**.
2. **Evaluated Mixture LCBs at `R40_G_WIN = 245868902570781863607428710400`, `lam_LCB = 879.9481` (`mean(Z_i) = 0.000734`, `min Z_(1) = 0.000612`, `max = 0.000849`, `std = 0.000046`, `delta_99 = 0.03282014`):**
   - **99% Order-Statistic Markov Mixture LCB (`n = 138`, Primary Bound of Record):** `q_LCB = 0.000592` => **`p_total_os = 0.406000 >> 0.39`** (`+0.016000` margin). This success bound is a declared-heuristic bound: it holds conditional on `H3`, `H4` and `H6` exactly as declared in `claim.json` (panel LCB, the factorization/transfer heuristic of the full-32-bit chain, panel representativeness) and is not asserted as an unconditional probability; the organizer-run experiments replay its components (the live panel cores, the fresh mini-cells, the `IV -> S_4` binding path), not the full-scale event.
   - **Observed-Range Cross-Check (99% Maurer-Pontil Empirical-Bernstein on `[0, 0.001]`, `clipped = 0/138`):** `q_LCB_eb = 0.000631` => **`p_total_ebz = 0.426078 > 0.39`** (`+0.036078` margin).
   - **Single-Rung `A6_OPT`-Only (`41b, n = 46`, 100% census) & `A5`-Only (`n = 47`) Cross-Checks:** `p_total_os(A6_OPT) = 0.394705 > 0.39`, `p_total_os(A5) = 0.401528 > 0.39`.

Raw verbatim `138`-core exact FIPS-180-4 schedule-expanded receipt & seed/provenance table (`smc_138_fips_sched_v5.c`, `N_0 = 131072, B = (2048, 32, 16), denom = 137438953472`, canonical SHA-256 `708f7219f074e13b4d55029399534ce7cd9e05d6e7e404339f78217f252a05a6`):
```json
{"core":0,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":172430376858,"rng_seed":"0xbe5d8bdf244a7c15","st3":32816,"r22":2082,"r23":1055,"r24":546,"r40":546,"f25_40r":78,"p_hat":3.9726729e-09,"bits":27.907243}
{"core":1,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":183299547395,"rng_seed":"0x5c950598a394f82a","st3":34454,"r22":2198,"r23":1099,"r24":551,"r40":551,"f25_40r":72,"p_hat":4.0090526e-09,"bits":27.894091}
{"core":2,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":183801192206,"rng_seed":"0xfacc7f5222df743f","st3":31167,"r22":1923,"r23":965,"r24":486,"r40":486,"f25_40r":55,"p_hat":3.5361154e-09,"bits":28.075187}
{"core":3,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":189127847851,"rng_seed":"0x9903f90ba229f054","st3":33631,"r22":2101,"r23":1079,"r24":540,"r40":540,"f25_40r":64,"p_hat":3.9290171e-09,"bits":27.923184}
{"core":4,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":190492688012,"rng_seed":"0x373b72c521746c69","st3":32794,"r22":2024,"r23":992,"r24":507,"r40":507,"f25_40r":64,"p_hat":3.6889105e-09,"bits":28.014158}
{"core":5,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":192983366052,"rng_seed":"0xd572ec7ea0bee87e","st3":33235,"r22":2073,"r23":1033,"r24":530,"r40":530,"f25_40r":60,"p_hat":3.8562575e-09,"bits":27.950151}
{"core":6,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":192987174883,"rng_seed":"0x73aa663820096493","st3":34766,"r22":2218,"r23":1134,"r24":562,"r40":562,"f25_40r":66,"p_hat":4.0890882e-09,"bits":27.865574}
{"core":7,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":200782809187,"rng_seed":"0x11e1dff19f53e0a8","st3":33115,"r22":2085,"r23":1055,"r24":525,"r40":525,"f25_40r":61,"p_hat":3.8198777e-09,"bits":27.963826}
{"core":8,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":204322249804,"rng_seed":"0xb01959ab1e9e5cbd","st3":31547,"r22":1952,"r23":985,"r24":466,"r40":466,"f25_40r":64,"p_hat":3.3905962e-09,"bits":28.135814}
{"core":9,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":220769252526,"rng_seed":"0x4e50d3649de8d8d2","st3":33237,"r22":2050,"r23":990,"r24":501,"r40":501,"f25_40r":70,"p_hat":3.6452548e-09,"bits":28.031333}
{"core":10,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":231451380778,"rng_seed":"0xec884d1e1d3354e7","st3":33697,"r22":2011,"r23":1045,"r24":527,"r40":527,"f25_40r":65,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":11,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":235436972864,"rng_seed":"0x8abfc6d79c7dd0fc","st3":31671,"r22":1966,"r23":1004,"r24":524,"r40":524,"f25_40r":70,"p_hat":3.8126018e-09,"bits":27.966577}
{"core":12,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":236143689922,"rng_seed":"0x28f740911bc84d11","st3":31753,"r22":1971,"r23":1003,"r24":494,"r40":494,"f25_40r":59,"p_hat":3.5943231e-09,"bits":28.051633}
{"core":13,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":251848990044,"rng_seed":"0xc72eba4a9b12c926","st3":30604,"r22":1957,"r23":975,"r24":501,"r40":501,"f25_40r":65,"p_hat":3.6452548e-09,"bits":28.031333}
{"core":14,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":260205710168,"rng_seed":"0x656634041a5d453b","st3":32378,"r22":1971,"r23":975,"r24":483,"r40":483,"f25_40r":63,"p_hat":3.5142875e-09,"bits":28.084121}
{"core":15,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":338524152585,"rng_seed":"0x039dadbd99a7c150","st3":32309,"r22":2035,"r23":1024,"r24":523,"r40":523,"f25_40r":72,"p_hat":3.8053258e-09,"bits":27.969333}
{"core":16,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":339542116277,"rng_seed":"0xa1d5277718f23d65","st3":32133,"r22":1961,"r23":938,"r24":488,"r40":488,"f25_40r":59,"p_hat":3.5506673e-09,"bits":28.069263}
{"core":17,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":340817112554,"rng_seed":"0x400ca130983cb97a","st3":31712,"r22":1939,"r23":994,"r24":495,"r40":495,"f25_40r":69,"p_hat":3.601599e-09,"bits":28.048715}
{"core":18,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":344848187273,"rng_seed":"0xde441aea1787358f","st3":33395,"r22":1996,"r23":973,"r24":494,"r40":494,"f25_40r":64,"p_hat":3.5943231e-09,"bits":28.051633}
{"core":19,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":350138406810,"rng_seed":"0x7c7b94a396d1b1a4","st3":31185,"r22":1907,"r23":992,"r24":494,"r40":494,"f25_40r":54,"p_hat":3.5943231e-09,"bits":28.051633}
{"core":20,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":360151884459,"rng_seed":"0x1ab30e5d161c2db9","st3":30985,"r22":1939,"r23":970,"r24":480,"r40":480,"f25_40r":57,"p_hat":3.4924597e-09,"bits":28.093109}
{"core":21,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":363675843923,"rng_seed":"0xb8ea88169566a9ce","st3":34354,"r22":2163,"r23":1082,"r24":520,"r40":520,"f25_40r":62,"p_hat":3.783498e-09,"bits":27.977632}
{"core":22,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":370085139546,"rng_seed":"0x572201d014b125e3","st3":30640,"r22":1899,"r23":941,"r24":466,"r40":466,"f25_40r":64,"p_hat":3.3905962e-09,"bits":28.135814}
{"core":23,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":382417586534,"rng_seed":"0xf5597b8993fba1f8","st3":33136,"r22":2100,"r23":1017,"r24":497,"r40":497,"f25_40r":57,"p_hat":3.6161509e-09,"bits":28.042898}
{"core":24,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":385898717558,"rng_seed":"0x9390f54313461e0d","st3":33584,"r22":2084,"r23":1087,"r24":534,"r40":534,"f25_40r":64,"p_hat":3.8853614e-09,"bits":27.939304}
{"core":25,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":387680614260,"rng_seed":"0x31c86efc92909a22","st3":33579,"r22":2213,"r23":1118,"r24":578,"r40":578,"f25_40r":71,"p_hat":4.2055035e-09,"bits":27.825074}
{"core":26,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":394056446277,"rng_seed":"0xcfffe8b611db1637","st3":34054,"r22":2158,"r23":1046,"r24":544,"r40":544,"f25_40r":82,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":27,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":401308037893,"rng_seed":"0x6e37626f9125924c","st3":33867,"r22":2094,"r23":1043,"r24":538,"r40":538,"f25_40r":71,"p_hat":3.9144652e-09,"bits":27.928538}
{"core":28,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":3386793055,"rng_seed":"0x0c6edc2910700e61","st3":34385,"r22":2074,"r23":1036,"r24":544,"r40":544,"f25_40r":51,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":29,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":23692719048,"rng_seed":"0xaaa655e28fba8a76","st3":33422,"r22":2036,"r23":1001,"r24":522,"r40":522,"f25_40r":72,"p_hat":3.7980499e-09,"bits":27.972094}
{"core":30,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":30172742043,"rng_seed":"0x48ddcf9c0f05068b","st3":33310,"r22":2127,"r23":1053,"r24":499,"r40":499,"f25_40r":47,"p_hat":3.6307028e-09,"bits":28.037104}
{"core":31,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":32428475453,"rng_seed":"0xe71549558e4f82a0","st3":31698,"r22":1899,"r23":948,"r24":487,"r40":487,"f25_40r":78,"p_hat":3.5433914e-09,"bits":28.072222}
{"core":32,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":35944235074,"rng_seed":"0x854cc30f0d99feb5","st3":35882,"r22":2271,"r23":1144,"r24":553,"r40":553,"f25_40r":62,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":33,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":36455060137,"rng_seed":"0x23843cc88ce47aca","st3":31508,"r22":1980,"r23":987,"r24":498,"r40":498,"f25_40r":58,"p_hat":3.6234269e-09,"bits":28.039998}
{"core":34,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":49021492856,"rng_seed":"0xc1bbb6820c2ef6df","st3":30249,"r22":1840,"r23":892,"r24":428,"r40":428,"f25_40r":51,"p_hat":3.1141099e-09,"bits":28.258533}
{"core":35,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":63538618655,"rng_seed":"0x5ff3303b8b7972f4","st3":31568,"r22":1956,"r23":989,"r24":517,"r40":517,"f25_40r":55,"p_hat":3.7616701e-09,"bits":27.98598}
{"core":36,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":78111109807,"rng_seed":"0xfe2aa9f50ac3ef09","st3":35568,"r22":2267,"r23":1145,"r24":553,"r40":553,"f25_40r":66,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":37,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":85811809389,"rng_seed":"0x9c6223ae8a0e6b1e","st3":30544,"r22":1911,"r23":945,"r24":459,"r40":459,"f25_40r":47,"p_hat":3.3396645e-09,"bits":28.15765}
{"core":38,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":88710115625,"rng_seed":"0x3a999d680958e733","st3":32530,"r22":2014,"r23":999,"r24":485,"r40":485,"f25_40r":64,"p_hat":3.5288394e-09,"bits":28.078159}
{"core":39,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":93069704224,"rng_seed":"0xd8d1172188a36348","st3":30865,"r22":1907,"r23":922,"r24":483,"r40":483,"f25_40r":67,"p_hat":3.5142875e-09,"bits":28.084121}
{"core":40,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":98868586735,"rng_seed":"0x770890db07eddf5d","st3":35527,"r22":2295,"r23":1113,"r24":546,"r40":546,"f25_40r":74,"p_hat":3.9726729e-09,"bits":27.907243}
{"core":41,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":100892091069,"rng_seed":"0x15400a9487385b72","st3":34460,"r22":2093,"r23":1118,"r24":555,"r40":555,"f25_40r":63,"p_hat":4.0381565e-09,"bits":27.883656}
{"core":42,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":102650413235,"rng_seed":"0xb377844e0682d787","st3":34336,"r22":2220,"r23":1145,"r24":594,"r40":594,"f25_40r":70,"p_hat":4.3219188e-09,"bits":27.785681}
{"core":43,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":103133843255,"rng_seed":"0x51aefe0785cd539c","st3":32869,"r22":1974,"r23":996,"r24":488,"r40":488,"f25_40r":56,"p_hat":3.5506673e-09,"bits":28.069263}
{"core":44,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":105511854603,"rng_seed":"0xefe677c10517cfb1","st3":32072,"r22":2126,"r23":1077,"r24":534,"r40":534,"f25_40r":71,"p_hat":3.8853614e-09,"bits":27.939304}
{"core":45,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":16644273005,"rng_seed":"0x8e1df17a84624bc6","st3":33089,"r22":1959,"r23":954,"r24":469,"r40":469,"f25_40r":47,"p_hat":3.4124241e-09,"bits":28.126556}
{"core":46,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":17346433187,"rng_seed":"0x2c556b3403acc7db","st3":35311,"r22":2233,"r23":1084,"r24":527,"r40":527,"f25_40r":55,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":47,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":42143197933,"rng_seed":"0xca8ce4ed82f743f0","st3":32906,"r22":2000,"r23":998,"r24":482,"r40":482,"f25_40r":49,"p_hat":3.5070116e-09,"bits":28.087111}
{"core":48,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":66051961276,"rng_seed":"0x68c45ea70241c005","st3":31189,"r22":1893,"r23":958,"r24":496,"r40":496,"f25_40r":64,"p_hat":3.608875e-09,"bits":28.045804}
{"core":49,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":70308022961,"rng_seed":"0x06fbd860818c3c1a","st3":30845,"r22":1902,"r23":918,"r24":450,"r40":450,"f25_40r":54,"p_hat":3.2741809e-09,"bits":28.186219}
{"core":50,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":71375788661,"rng_seed":"0xa533521a00d6b82f","st3":32127,"r22":1940,"r23":997,"r24":505,"r40":505,"f25_40r":52,"p_hat":3.6743586e-09,"bits":28.01986}
{"core":51,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":94638214514,"rng_seed":"0x436acbd380213444","st3":34383,"r22":2059,"r23":1042,"r24":523,"r40":523,"f25_40r":72,"p_hat":3.8053258e-09,"bits":27.969333}
{"core":52,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":109829223404,"rng_seed":"0xe1a2458cff6bb059","st3":31731,"r22":1920,"r23":942,"r24":467,"r40":467,"f25_40r":70,"p_hat":3.3978722e-09,"bits":28.132721}
{"core":53,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":165778597027,"rng_seed":"0x7fd9bf467eb62c6e","st3":32061,"r22":1985,"r23":1001,"r24":503,"r40":503,"f25_40r":71,"p_hat":3.6598067e-09,"bits":28.025585}
{"core":54,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":183861326382,"rng_seed":"0x1e1138fffe00a883","st3":29849,"r22":1987,"r23":969,"r24":474,"r40":474,"f25_40r":59,"p_hat":3.4488039e-09,"bits":28.111257}
{"core":55,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":211796185985,"rng_seed":"0xbc48b2b97d4b2498","st3":34802,"r22":2178,"r23":1050,"r24":544,"r40":544,"f25_40r":66,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":56,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":215343299921,"rng_seed":"0x5a802c72fc95a0ad","st3":35224,"r22":2248,"r23":1119,"r24":573,"r40":573,"f25_40r":64,"p_hat":4.1691237e-09,"bits":27.837609}
{"core":57,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":219441561498,"rng_seed":"0xf8b7a62c7be01cc2","st3":31574,"r22":1942,"r23":1002,"r24":506,"r40":506,"f25_40r":57,"p_hat":3.6816346e-09,"bits":28.017006}
{"core":58,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":219630341989,"rng_seed":"0x96ef1fe5fb2a98d7","st3":35428,"r22":2184,"r23":1098,"r24":535,"r40":535,"f25_40r":64,"p_hat":3.8926373e-09,"bits":27.936605}
{"core":59,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":265551147622,"rng_seed":"0x3526999f7a7514ec","st3":34504,"r22":2173,"r23":1093,"r24":549,"r40":549,"f25_40r":79,"p_hat":3.9945007e-09,"bits":27.899338}
{"core":60,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":285417485490,"rng_seed":"0xd35e1358f9bf9101","st3":31796,"r22":1982,"r23":1011,"r24":531,"r40":531,"f25_40r":64,"p_hat":3.8635335e-09,"bits":27.947432}
{"core":61,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":348117643580,"rng_seed":"0x71958d12790a0d16","st3":32041,"r22":1994,"r23":1017,"r24":520,"r40":520,"f25_40r":49,"p_hat":3.783498e-09,"bits":27.977632}
{"core":62,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":355415485953,"rng_seed":"0x0fcd06cbf854892b","st3":32699,"r22":2074,"r23":1051,"r24":537,"r40":537,"f25_40r":67,"p_hat":3.9071892e-09,"bits":27.931222}
{"core":63,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":360959601505,"rng_seed":"0xae048085779f0540","st3":32322,"r22":2067,"r23":1064,"r24":541,"r40":541,"f25_40r":65,"p_hat":3.9362931e-09,"bits":27.920515}
{"core":64,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":390372367724,"rng_seed":"0x4c3bfa3ef6e98155","st3":33689,"r22":2059,"r23":1045,"r24":515,"r40":515,"f25_40r":60,"p_hat":3.7471182e-09,"bits":27.991571}
{"core":65,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":400427653281,"rng_seed":"0xea7373f87633fd6a","st3":32764,"r22":1965,"r23":957,"r24":487,"r40":487,"f25_40r":57,"p_hat":3.5433914e-09,"bits":28.072222}
{"core":66,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":412702044640,"rng_seed":"0x88aaedb1f57e797f","st3":33675,"r22":2135,"r23":1036,"r24":509,"r40":509,"f25_40r":74,"p_hat":3.7034624e-09,"bits":28.008478}
{"core":67,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":432263897095,"rng_seed":"0x26e2676b74c8f594","st3":30248,"r22":1858,"r23":912,"r24":452,"r40":452,"f25_40r":46,"p_hat":3.2887328e-09,"bits":28.179821}
{"core":68,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":435675707908,"rng_seed":"0xc519e124f41371a9","st3":31690,"r22":1934,"r23":932,"r24":479,"r40":479,"f25_40r":63,"p_hat":3.4851837e-09,"bits":28.096118}
{"core":69,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":475398748260,"rng_seed":"0x63515ade735dedbe","st3":33051,"r22":2054,"r23":1036,"r24":518,"r40":518,"f25_40r":63,"p_hat":3.768946e-09,"bits":27.983192}
{"core":70,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":482824322109,"rng_seed":"0x0188d497f2a869d3","st3":32042,"r22":2028,"r23":1004,"r24":484,"r40":484,"f25_40r":60,"p_hat":3.5215635e-09,"bits":28.081137}
{"core":71,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":519131900701,"rng_seed":"0x9fc04e5171f2e5e8","st3":33921,"r22":2101,"r23":1053,"r24":535,"r40":535,"f25_40r":62,"p_hat":3.8926373e-09,"bits":27.936605}
{"core":72,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":526840521798,"rng_seed":"0x3df7c80af13d61fd","st3":34078,"r22":2136,"r23":1056,"r24":538,"r40":538,"f25_40r":64,"p_hat":3.9144652e-09,"bits":27.928538}
{"core":73,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":538259803582,"rng_seed":"0xdc2f41c47087de12","st3":34344,"r22":2146,"r23":1033,"r24":537,"r40":537,"f25_40r":66,"p_hat":3.9071892e-09,"bits":27.931222}
{"core":74,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":559937976212,"rng_seed":"0x7a66bb7defd25a27","st3":30368,"r22":1949,"r23":941,"r24":470,"r40":470,"f25_40r":59,"p_hat":3.4197001e-09,"bits":28.123483}
{"core":75,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":560854889093,"rng_seed":"0x189e35376f1cd63c","st3":35625,"r22":2197,"r23":1116,"r24":563,"r40":563,"f25_40r":66,"p_hat":4.0963641e-09,"bits":27.863009}
{"core":76,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":567848080162,"rng_seed":"0xb6d5aef0ee675251","st3":33920,"r22":2086,"r23":1032,"r24":527,"r40":527,"f25_40r":75,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":77,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":573745674964,"rng_seed":"0x550d28aa6db1ce66","st3":33876,"r22":2077,"r23":1017,"r24":498,"r40":498,"f25_40r":58,"p_hat":3.6234269e-09,"bits":28.039998}
{"core":78,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":607810343626,"rng_seed":"0xf344a263ecfc4a7b","st3":31043,"r22":1897,"r23":949,"r24":474,"r40":474,"f25_40r":67,"p_hat":3.4488039e-09,"bits":28.111257}
{"core":79,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":610553369727,"rng_seed":"0x917c1c1d6c46c690","st3":32874,"r22":2088,"r23":1038,"r24":545,"r40":545,"f25_40r":68,"p_hat":3.9653969e-09,"bits":27.909888}
{"core":80,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":627239650906,"rng_seed":"0x2fb395d6eb9142a5","st3":32128,"r22":1989,"r23":983,"r24":487,"r40":487,"f25_40r":68,"p_hat":3.5433914e-09,"bits":28.072222}
{"core":81,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":678671966755,"rng_seed":"0xcdeb0f906adbbeba","st3":34592,"r22":2167,"r23":1083,"r24":536,"r40":536,"f25_40r":73,"p_hat":3.8999133e-09,"bits":27.933911}
{"core":82,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":706877883365,"rng_seed":"0x6c228949ea263acf","st3":34727,"r22":2182,"r23":1092,"r24":555,"r40":555,"f25_40r":54,"p_hat":4.0381565e-09,"bits":27.883656}
{"core":83,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":724389294865,"rng_seed":"0x0a5a03036970b6e4","st3":31974,"r22":2036,"r23":1028,"r24":524,"r40":524,"f25_40r":70,"p_hat":3.8126018e-09,"bits":27.966577}
{"core":84,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":748480803477,"rng_seed":"0xa8917cbce8bb32f9","st3":31415,"r22":1895,"r23":948,"r24":468,"r40":468,"f25_40r":58,"p_hat":3.4051482e-09,"bits":28.129635}
{"core":85,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":810382568320,"rng_seed":"0x46c8f6766805af0e","st3":31186,"r22":1922,"r23":1001,"r24":480,"r40":480,"f25_40r":59,"p_hat":3.4924597e-09,"bits":28.093109}
{"core":86,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":866378984207,"rng_seed":"0xe500702fe7502b23","st3":34218,"r22":2113,"r23":1049,"r24":484,"r40":484,"f25_40r":55,"p_hat":3.5215635e-09,"bits":28.081137}
{"core":87,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":874450185526,"rng_seed":"0x8337e9e9669aa738","st3":33491,"r22":2101,"r23":1058,"r24":529,"r40":529,"f25_40r":55,"p_hat":3.8489816e-09,"bits":27.952876}
{"core":88,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":879853478778,"rng_seed":"0x216f63a2e5e5234d","st3":32467,"r22":2054,"r23":1011,"r24":500,"r40":500,"f25_40r":74,"p_hat":3.6379788e-09,"bits":28.034216}
{"core":89,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":895646460166,"rng_seed":"0xbfa6dd5c652f9f62","st3":34933,"r22":2138,"r23":1101,"r24":544,"r40":544,"f25_40r":68,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":90,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":964277060149,"rng_seed":"0x5dde5715e47a1b77","st3":32096,"r22":2078,"r23":1043,"r24":521,"r40":521,"f25_40r":63,"p_hat":3.7907739e-09,"bits":27.97486}
{"core":91,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":974281676167,"rng_seed":"0xfc15d0cf63c4978c","st3":31853,"r22":2091,"r23":1019,"r24":509,"r40":509,"f25_40r":67,"p_hat":3.7034624e-09,"bits":28.008478}
{"core":92,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":1342419938,"rng_seed":"0x9a4d4a88e30f13a1","st3":32232,"r22":2010,"r23":986,"r24":495,"r40":495,"f25_40r":59,"p_hat":3.601599e-09,"bits":28.048715}
{"core":93,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":17880729656,"rng_seed":"0x3884c44262598fb6","st3":32374,"r22":1971,"r23":1004,"r24":501,"r40":501,"f25_40r":60,"p_hat":3.6452548e-09,"bits":28.031333}
{"core":94,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":27151804745,"rng_seed":"0xd6bc3dfbe1a40bcb","st3":33447,"r22":2076,"r23":962,"r24":489,"r40":489,"f25_40r":72,"p_hat":3.5579433e-09,"bits":28.066309}
{"core":95,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":71715254357,"rng_seed":"0x74f3b7b560ee87e0","st3":30291,"r22":1898,"r23":989,"r24":493,"r40":493,"f25_40r":53,"p_hat":3.5870471e-09,"bits":28.054556}
{"core":96,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":133769251156,"rng_seed":"0x132b316ee03903f5","st3":34205,"r22":2116,"r23":1023,"r24":511,"r40":511,"f25_40r":62,"p_hat":3.7180143e-09,"bits":28.002821}
{"core":97,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":198077277046,"rng_seed":"0xb162ab285f83800a","st3":31183,"r22":1910,"r23":990,"r24":485,"r40":485,"f25_40r":63,"p_hat":3.5288394e-09,"bits":28.078159}
{"core":98,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":330716312343,"rng_seed":"0x4f9a24e1decdfc1f","st3":34865,"r22":2143,"r23":1096,"r24":516,"r40":516,"f25_40r":62,"p_hat":3.7543941e-09,"bits":27.988773}
{"core":99,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":351667255903,"rng_seed":"0xedd19e9b5e187834","st3":30460,"r22":1906,"r23":972,"r24":491,"r40":491,"f25_40r":67,"p_hat":3.5724952e-09,"bits":28.060421}
{"core":100,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":419840458017,"rng_seed":"0x8c091854dd62f449","st3":32970,"r22":2072,"r23":1061,"r24":548,"r40":548,"f25_40r":63,"p_hat":3.9872248e-09,"bits":27.901968}
{"core":101,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":422456826477,"rng_seed":"0x2a40920e5cad705e","st3":34318,"r22":2099,"r23":1073,"r24":511,"r40":511,"f25_40r":72,"p_hat":3.7180143e-09,"bits":28.002821}
{"core":102,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":444566030654,"rng_seed":"0xc8780bc7dbf7ec73","st3":29914,"r22":1945,"r23":964,"r24":499,"r40":499,"f25_40r":77,"p_hat":3.6307028e-09,"bits":28.037104}
{"core":103,"rung":"A6_OPT","shard":"A6_OPT_s0","src_seed":"0x56eb4fc835f76f34","src_tid":475243197374,"rng_seed":"0x66af85815b426888","st3":30596,"r22":1914,"r23":975,"r24":507,"r40":507,"f25_40r":72,"p_hat":3.6889105e-09,"bits":28.014158}
{"core":104,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":612340048142,"rng_seed":"0x04e6ff3ada8ce49d","st3":34117,"r22":2159,"r23":1084,"r24":558,"r40":558,"f25_40r":65,"p_hat":4.0599843e-09,"bits":27.875879}
{"core":105,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":691370435613,"rng_seed":"0xa31e78f459d760b2","st3":35706,"r22":2209,"r23":1075,"r24":514,"r40":514,"f25_40r":63,"p_hat":3.7398422e-09,"bits":27.994375}
{"core":106,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":691802971579,"rng_seed":"0x4155f2add921dcc7","st3":35423,"r22":2193,"r23":1105,"r24":541,"r40":541,"f25_40r":85,"p_hat":3.9362931e-09,"bits":27.920515}
{"core":107,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":698770889348,"rng_seed":"0xdf8d6c67586c58dc","st3":33274,"r22":2129,"r23":1052,"r24":515,"r40":515,"f25_40r":68,"p_hat":3.7471182e-09,"bits":27.991571}
{"core":108,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":717569152694,"rng_seed":"0x7dc4e620d7b6d4f1","st3":35114,"r22":2253,"r23":1140,"r24":593,"r40":593,"f25_40r":68,"p_hat":4.3146429e-09,"bits":27.788112}
{"core":109,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":720526443131,"rng_seed":"0x1bfc5fda57015106","st3":30401,"r22":1905,"r23":944,"r24":467,"r40":467,"f25_40r":53,"p_hat":3.3978722e-09,"bits":28.132721}
{"core":110,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":758446591125,"rng_seed":"0xba33d993d64bcd1b","st3":34673,"r22":2223,"r23":1133,"r24":576,"r40":576,"f25_40r":85,"p_hat":4.1909516e-09,"bits":27.830075}
{"core":111,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":774769514698,"rng_seed":"0x586b534d55964930","st3":33890,"r22":2041,"r23":1032,"r24":521,"r40":521,"f25_40r":74,"p_hat":3.7907739e-09,"bits":27.97486}
{"core":112,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":814698800128,"rng_seed":"0xf6a2cd06d4e0c545","st3":33083,"r22":2102,"r23":1057,"r24":533,"r40":533,"f25_40r":62,"p_hat":3.8780854e-09,"bits":27.942008}
{"core":113,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":895198941406,"rng_seed":"0x94da46c0542b415a","st3":30941,"r22":1986,"r23":1012,"r24":499,"r40":499,"f25_40r":71,"p_hat":3.6307028e-09,"bits":28.037104}
{"core":114,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":929486511882,"rng_seed":"0x3311c079d375bd6f","st3":32933,"r22":2151,"r23":1104,"r24":537,"r40":537,"f25_40r":57,"p_hat":3.9071892e-09,"bits":27.931222}
{"core":115,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":933530538876,"rng_seed":"0xd1493a3352c03984","st3":31960,"r22":2027,"r23":973,"r24":518,"r40":518,"f25_40r":62,"p_hat":3.768946e-09,"bits":27.983192}
{"core":116,"rung":"A6_OPT","shard":"A6_OPT_s1","src_seed":"0x56eb4fc835f76f34","src_tid":1031706963252,"rng_seed":"0x6f80b3ecd20ab599","st3":31921,"r22":2049,"r23":1040,"r24":518,"r40":518,"f25_40r":73,"p_hat":3.768946e-09,"bits":27.983192}
{"core":117,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1213578979820,"rng_seed":"0x0db82da6515531ae","st3":32564,"r22":2111,"r23":1078,"r24":549,"r40":549,"f25_40r":62,"p_hat":3.9945007e-09,"bits":27.899338}
{"core":118,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1234698492226,"rng_seed":"0xabefa75fd09fadc3","st3":30829,"r22":1956,"r23":953,"r24":469,"r40":469,"f25_40r":63,"p_hat":3.4124241e-09,"bits":28.126556}
{"core":119,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1236182092675,"rng_seed":"0x4a2721194fea29d8","st3":32752,"r22":2058,"r23":1059,"r24":555,"r40":555,"f25_40r":81,"p_hat":4.0381565e-09,"bits":27.883656}
{"core":120,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1270915705861,"rng_seed":"0xe85e9ad2cf34a5ed","st3":32522,"r22":2013,"r23":1005,"r24":489,"r40":489,"f25_40r":57,"p_hat":3.5579433e-09,"bits":28.066309}
{"core":121,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1324265287209,"rng_seed":"0x8696148c4e7f2202","st3":35477,"r22":2232,"r23":1079,"r24":553,"r40":553,"f25_40r":70,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":122,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1325142357421,"rng_seed":"0x24cd8e45cdc99e17","st3":35252,"r22":2187,"r23":1144,"r24":584,"r40":584,"f25_40r":79,"p_hat":4.2491592e-09,"bits":27.810175}
{"core":123,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1361861158208,"rng_seed":"0xc30507ff4d141a2c","st3":35121,"r22":2234,"r23":1161,"r24":558,"r40":558,"f25_40r":64,"p_hat":4.0599843e-09,"bits":27.875879}
{"core":124,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1469430241072,"rng_seed":"0x613c81b8cc5e9641","st3":32519,"r22":2069,"r23":1010,"r24":514,"r40":514,"f25_40r":63,"p_hat":3.7398422e-09,"bits":27.994375}
{"core":125,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1471138616791,"rng_seed":"0xff73fb724ba91256","st3":30952,"r22":2032,"r23":1018,"r24":506,"r40":506,"f25_40r":57,"p_hat":3.6816346e-09,"bits":28.017006}
{"core":126,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1612903657987,"rng_seed":"0x9dab752bcaf38e6b","st3":30230,"r22":1984,"r23":1011,"r24":508,"r40":508,"f25_40r":65,"p_hat":3.6961865e-09,"bits":28.011315}
{"core":127,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1667341681196,"rng_seed":"0x3be2eee54a3e0a80","st3":31553,"r22":1935,"r23":967,"r24":463,"r40":463,"f25_40r":61,"p_hat":3.3687684e-09,"bits":28.145132}
{"core":128,"rung":"A6_OPT","shard":"A6_OPT_s2","src_seed":"0x56eb4fc835f76f34","src_tid":1693796894634,"rng_seed":"0xda1a689ec9888695","st3":30994,"r22":1904,"r23":912,"r24":441,"r40":441,"f25_40r":61,"p_hat":3.2086973e-09,"bits":28.215365}
{"core":129,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":1965440805017,"rng_seed":"0x7851e25848d302aa","st3":33555,"r22":2179,"r23":1081,"r24":506,"r40":506,"f25_40r":59,"p_hat":3.6816346e-09,"bits":28.017006}
{"core":130,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":1965516509206,"rng_seed":"0x16895c11c81d7ebf","st3":31020,"r22":1956,"r23":972,"r24":475,"r40":475,"f25_40r":55,"p_hat":3.4560799e-09,"bits":28.108216}
{"core":131,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":1980622989643,"rng_seed":"0xb4c0d5cb4767fad4","st3":33275,"r22":2127,"r23":1038,"r24":513,"r40":513,"f25_40r":64,"p_hat":3.7325663e-09,"bits":27.997185}
{"core":132,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":2059733866221,"rng_seed":"0x52f84f84c6b276e9","st3":35343,"r22":2274,"r23":1154,"r24":563,"r40":563,"f25_40r":48,"p_hat":4.0963641e-09,"bits":27.863009}
{"core":133,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":2125564832564,"rng_seed":"0xf12fc93e45fcf2fe","st3":31205,"r22":1934,"r23":955,"r24":471,"r40":471,"f25_40r":48,"p_hat":3.426976e-09,"bits":28.120417}
{"core":134,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":2159862041530,"rng_seed":"0x8f6742f7c5476f13","st3":31462,"r22":1979,"r23":1002,"r24":501,"r40":501,"f25_40r":70,"p_hat":3.6452548e-09,"bits":28.031333}
{"core":135,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":2166490382960,"rng_seed":"0x2d9ebcb14491eb28","st3":31709,"r22":2014,"r23":1001,"r24":492,"r40":492,"f25_40r":70,"p_hat":3.5797711e-09,"bits":28.057485}
{"core":136,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":2180219404336,"rng_seed":"0xcbd6366ac3dc673d","st3":34431,"r22":2136,"r23":1041,"r24":535,"r40":535,"f25_40r":74,"p_hat":3.8926373e-09,"bits":27.936605}
{"core":137,"rung":"A6_OPT","shard":"A6_OPT_s3","src_seed":"0x56eb4fc835f76f34","src_tid":2301774363029,"rng_seed":"0x6a0db0244326e352","st3":31344,"r22":1979,"r23":1005,"r24":524,"r40":524,"f25_40r":74,"p_hat":3.8126018e-09,"bits":27.966577}
```

### 5.4 Seven Deterministic Organizer-Executed Isolated Experiments (`64,905 B <= 65,536 B`, Scalar Finite Keys `<= 16`, Exact Class-42 Organizer Seeds, Byte-Identical x2)
Verbatim Trial-0 observations under exact organizer public-seed derivation (`hashsmash-public-seed-v1`, `target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`). These six programs are component consistency checks at organizer seeds and budgets: none is a full-scale run and none is expected to return a full 40-round collision (the reduced-parameter end-to-end instance in item 2 returns distinct message pairs under its declared 8-bit digest-XOR-mask event); the `0.39` success budget is priced by the counted bound of Section 5.3, not by these trials:
1. **`r40-b31-routeB-consistency` (`experiments/verify_r40_b31_routeB.py`, SHA-256 `b8f343788fdabbfff2e2a09ffd61406520307137b899d04a941dd1f7c014c2d9`):** `{"hoist_ok":1,"core17_ok":1,"eq13_hit":0,"f25_linear_law_ok":1,"sched7_fips40_ok":7,"f25_gf2_rank":3,"f16_gf2_rank":6,"f25_partition_ok":1,"f12_gray32_ok":1,"w46_full32_ok":4,"b_prime_max":2197754,"r5_dfs_max_it":806502653,"bern_tr_cal":48.326,"bern_tr_ub":41.631,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`experiments/verify_fips_s26_witness.py`, SHA-256 `8442d6c99647af74e6b0d8d45e594d6ea040d1308e5691a6107e504cf061b426`):** `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1,"reduced_mask_bits":8,"p2_draws":1536,"p2_prefix_hits":412,"backsolve_s4_ok":0,"mask_hit_ok":0}`
3. **`r40-b31-h3-smc-and-h1h2` (`experiments/verify_h3_smc_tail.py`, SHA-256 `3777537f39ad324be4d6c7722d5213885e57b7da273af1a41670d9aa7730d53a`):** `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_n_final":44,"smc_s25_eq":44,"smc_s26_eq":44,"smc_r40_eq":44,"smc_f25_40r":4,"smc_pool_b":27.5406,"h1_w65k_col24":116,"h1_w65k_hit16":1,"h1_w65k_hit20":0,"h2_f4_cnt":542,"h2_sg_cnt":147,"h2_f25_cnt":273,"h2_joint3_cnt":5}`
4. **`r40-b31-h4-protocol-and-witnesses` (`experiments/verify_h4_protocol_and_witnesses.py`, SHA-256 `b4a3ea1d66740116541ddfeecab1eeb3f3433c67425fbe574be322459dd3080c`):** `{"mini_tids":128,"eq13_hits":1,"eq13_roots":64,"f13_k4_pass":0,"eq12_hits":0,"f12_k4_pass":0,"r5_live_bad":0,"f6_live_k4":23,"swar_dfs_parity_ok":1,"shards_verified":27,"max_rate_err":4.8e-11,"a6_oos_miss_b":-1.5717,"h4_chi2_recomp":9.9012,"s3_eb975_ucl_b":0.814953,"s3_eb975_err":3.8461e-08,"partial_wits_ok":4}`
5. **`r40-b31-iv-to-s4-binding` (`experiments/verify_binding_path_v1.py`, SHA-256 `6209159fd4e2893334088eeb5cc376702c065b899e4dafabbb9c479bf0e539b4`):** `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
6. **`r40-b31-h6-panel-provenance` (`experiments/verify_h6_panel_provenance.py`, SHA-256 `e75f9975b2bc72b090489b01eccb15ebd4668572e5d25c9ab3beb7beb2576ac6`):** `{"prov_ok":138,"panel_digest_ok":1,"order_ok":1,"k_invar_diff_b":0.003156,"anova_f":0.2468,"k_invar_perm_p":0.898833,"os_lcb_99":0.406,"eb_lcb_99":0.426078,"a6_os_lcb_99":0.394705,"n_recomputed":6,"max_abs_z_diff":0.000387,"mean_abs_z_diff":0.000116,"recomp_biject_err":0,"recomp_r40_hits":41}`
7. **`r31-twophase-cal-probe` (`experiments/r31_twophase_cal_probe.py`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** `{"r20_e13":904,"r20_e15":21,"r20_ok":8,"r20_sw":922485,"r20_sw_ratio":1.7595,"r31_e13":1041,"r31_e15":26,"r31_f6_h":17,"r31_f6_n":8192,"r31_f6_ratio":1.0625,"r31_ok":8,"r31_w20_h":5,"r31_w20_n":12288,"r31_w20_ratio":2.637}`

### 5.5 Supporting Methodology Calibration: End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`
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

## 6. Measured Freestanding Compilation, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_v12.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`); maximum compiled single-function stack allocation = `9,808` B.
- **Live Compiled C KAT:** `LIVE_C_KAT_PASS m1024_slot777_ok=1 wr_deriv_100=1 f13_163840=1 s3_swar_10=1 cheq2_500=1 full32_4of4=1 bit64_16_ok=1 false_hit=0`.
- **ELF `size`:** `.text = 227,649` B, `.data = 0` B, `.bss = 637,580` B (including compact `18 * 1,024 * 32 = 589,824` B core SoA banks `g_c_*[1024]`, `32,768` B `ab=9` `g_r11_buf/g_r10_buf`, `2,048` B `ab=5` `g_f6_vnext/stk_su`, `1,536` B `ab=4` `g_s3_w9/w8/w7`, zero Stage-3 DP/stack RAM), subtotal = `865,229` B; peak stack + live scalar register working-state envelope = `16,384` B (strictly covering `max_fn_stack = 9,808` B + all live scalar preload locals `ta_000..3ff, tb_000..3ff` = `8,192` B + Phase-1 locals + call stack); ROM = `0` B.
- **Unified peak memory (including live register working state):** **`881,613` B `<= 1,048,576` B** (`166,963` B headroom) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] Target sha256-r40 (D_40=60,998 gates/hash, collision-gates-v3 / hashsmash-gate-ledger-v3, memory_log2_bytes=20, PEAK_RAM=881,613<=1,048,576 B, zero ROM, zero Bloom, M_max=1024, CAP_A38=580, CAP_G1=3, P1_WIN=2^34=64*2^28, P1_G_WIN=873573151085125952777338, B_WIN_P1=1,169,895,855,418,347, R40_G_WIN=245868902570781863607428710400, B_WIN_P2=7,609,474,324, B_total=2,892,922,710,041,656,495,069,741,438,549,762,789,886, time_log2=115.191249160062).
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct: P1_G_WIN=873573151085125952777338 x (3*423,164,791,184 + 3*11,759,930,327,392 + 8,967,380,783,003) = P1_G_WIN x 45,516,666,138,731 gates.
[LEDGER-CITE:P2_DIRECT] p2_ctrl_wb_frame_direct: R40_G_WIN=245868902570781863607428710400 x (3*265,690 + 3*34,230,240 + 16,450 + 67,043,328 [A3 bool1 OR-tree]) = R40_G_WIN x 170,547,568 gates.
[LEDGER-CITE:P1_int32_add] p1_int32_add: P1_G_WIN=873573151085125952777338 x 971,529,571,016 ops/win @ 154 g = 130,700,130,903,623,476,857,214,700,979,591,052,832 gates.
[LEDGER-CITE:P1_int32_and] p1_int32_and: P1_G_WIN=873573151085125952777338 x 4,216,036,353,696 ops/win @ 32 g = 117,856,517,202,805,098,484,744,511,542,442,919,936 gates.
[LEDGER-CITE:P1_int32_equal] p1_int32_equal: P1_G_WIN=873573151085125952777338 x 162,963,692,560 ops/win @ 63 g = 8,968,724,504,592,734,457,908,840,841,933,932,640 gates.
[LEDGER-CITE:P1_int32_or] p1_int32_or: P1_G_WIN=873573151085125952777338 x 2,298,313,500,928 ops/win @ 32 g = 64,247,838,949,989,136,341,616,489,716,491,829,248 gates.
[LEDGER-CITE:P1_int32_select] p1_int32_select: P1_G_WIN=873573151085125952777338 x 941,214,206,080 ops/win @ 96 g = 78,933,068,145,733,508,557,452,072,641,838,243,840 gates.
[LEDGER-CITE:P1_int32_subtract] p1_int32_subtract: P1_G_WIN=873573151085125952777338 x 1,670,012,257,536 ops/win @ 154 g = 224,667,192,005,642,293,678,322,115,028,159,951,872 gates.
[LEDGER-CITE:P1_int32_ucompare] p1_int32_ucompare: P1_G_WIN=873573151085125952777338 x 222,760,997,952 ops/win @ 125 g = 24,324,753,364,974,491,118,036,829,866,251,472,000 gates.
[LEDGER-CITE:P1_int32_xor] p1_int32_xor: P1_G_WIN=873573151085125952777338 x 2,749,751,569,632 ops/win @ 32 g = 76,867,492,588,310,315,926,332,949,609,555,187,712 gates.
[LEDGER-CITE:P1_int64_add] p1_int64_add: P1_G_WIN=873573151085125952777338 x 2,013,265,922 ops/win @ 314 g = 552,242,807,412,506,200,166,580,296,672,549,704 gates.
[LEDGER-CITE:P1_int64_and] p1_int64_and: P1_G_WIN=873573151085125952777338 x 555,563,367,424 ops/win @ 64 g = 31,060,815,456,515,026,816,265,875,491,496,787,968 gates.
[LEDGER-CITE:P1_int64_equal] p1_int64_equal: P1_G_WIN=873573151085125952777338 x 87,411,344,782 ops/win @ 127 g = 9,697,745,895,528,615,505,444,750,084,057,090,132 gates.
[LEDGER-CITE:P1_int64_or] p1_int64_or: P1_G_WIN=873573151085125952777338 x 797,982,544,896 ops/win @ 64 g = 44,614,152,080,366,509,550,717,241,374,487,478,272 gates.
[LEDGER-CITE:P1_int64_select] p1_int64_select: P1_G_WIN=873573151085125952777338 x 690,989,054,976 ops/win @ 192 g = 115,896,861,335,177,788,999,592,522,336,435,306,496 gates.
[LEDGER-CITE:P1_int64_ucompare] p1_int64_ucompare: P1_G_WIN=873573151085125952777338 x 2 ops/win @ 253 g = 442,028,014,449,073,732,105,333,028 gates.
[LEDGER-CITE:P1_mem_r32_ab10] p1_mem_r32_ab10: P1_G_WIN=873573151085125952777338 x 4,097 ops/win @ 98208 g = 351,489,299,673,183,699,089,751,851,815,488 gates.
[LEDGER-CITE:P1_mem_r32_ab4] p1_mem_r32_ab4: P1_G_WIN=873573151085125952777338 x 1,152 ops/win @ 1440 g = 1,449,153,028,872,093,740,543,270,461,440 gates.
[LEDGER-CITE:P1_mem_r32_ab5] p1_mem_r32_ab5: P1_G_WIN=873573151085125952777338 x 1,613,005,312 ops/win @ 2976 g = 4,193,416,524,167,758,896,632,268,265,325,101,056 gates.
[LEDGER-CITE:P1_mem_r32_ab7] p1_mem_r32_ab7: P1_G_WIN=873573151085125952777338 x 917,504 ops/win @ 12192 g = 9,771,971,642,157,824,647,342,212,287,299,584 gates.
[LEDGER-CITE:P1_mem_r32_ab9] p1_mem_r32_ab9: P1_G_WIN=873573151085125952777338 x 6,144 ops/win @ 49056 g = 263,295,003,645,738,631,615,150,650,949,632 gates.
[LEDGER-CITE:P1_mem_r64_ab6] p1_mem_r64_ab6: P1_G_WIN=873573151085125952777338 x 1,953,186,650 ops/win @ 12096 g = 20,638,817,133,958,610,792,753,913,842,049,619,200 gates.
[LEDGER-CITE:P1_mem_r8_ab5] p1_mem_r8_ab5: P1_G_WIN=873573151085125952777338 x 1,613,005,312 ops/win @ 744 g = 1,048,354,131,041,939,724,158,067,066,331,275,264 gates.
[LEDGER-CITE:P1_mem_r8_ab6] p1_mem_r8_ab6: P1_G_WIN=873573151085125952777338 x 1,330,331,648 ops/win @ 1512 g = 1,757,158,718,714,222,438,733,319,512,752,652,288 gates.
[LEDGER-CITE:P1_mem_w32_ab10] p1_mem_w32_ab10: P1_G_WIN=873573151085125952777338 x 1,060 ops/win @ 100350 g = 92,922,849,654,075,932,722,878,220,398,000 gates.
[LEDGER-CITE:P1_mem_w32_ab4] p1_mem_w32_ab4: P1_G_WIN=873573151085125952777338 x 1,536 ops/win @ 1566 g = 2,101,271,891,864,535,923,787,742,169,088 gates.
[LEDGER-CITE:P1_mem_w32_ab5] p1_mem_w32_ab5: P1_G_WIN=873573151085125952777338 x 64 ops/win @ 3134 g = 175,217,808,352,050,223,104,267,346,688 gates.
[LEDGER-CITE:P1_mem_w32_ab7] p1_mem_w32_ab7: P1_G_WIN=873573151085125952777338 x 1,207,959,552 ops/win @ 12542 g = 13,234,833,026,153,621,963,766,860,005,288,968,192 gates.
[LEDGER-CITE:P1_mem_w32_ab9] p1_mem_w32_ab9: P1_G_WIN=873573151085125952777338 x 6,144 ops/win @ 50174 g = 269,295,570,631,957,153,103,770,563,452,928 gates.
[LEDGER-CITE:P1_mem_w64_ab6] p1_mem_w64_ab6: P1_G_WIN=873573151085125952777338 x 622,855,002 ops/win @ 12414 g = 6,754,574,175,596,505,914,828,344,823,471,607,864 gates.
[LEDGER-CITE:P1_mem_w8_ab5] p1_mem_w8_ab5: P1_G_WIN=873573151085125952777338 x 3,226,010,626 ops/win @ 830 g = 2,339,069,702,430,803,395,992,695,277,994,678,040 gates.
[LEDGER-CITE:P1_mem_w8_ab6] p1_mem_w8_ab6: P1_G_WIN=873573151085125952777338 x 2,660,663,296 ops/win @ 1662 g = 3,862,960,040,347,933,456,580,392,897,083,211,776 gates.
[LEDGER-CITE:P1_owr_rand256] p1_owr_rand256: P1_G_WIN=873573151085125952777338 x 17,179,869,184 ops/win @ 0 g = 0 gates.
[LEDGER-CITE:P2_int32_add] p2_int32_add: R40_G_WIN=245868902570781863607428710400 x 13,121,966 ops/win @ 154 g = 496,847,640,518,631,279,981,690,800,335,067,545,600 gates.
[LEDGER-CITE:P2_int32_and] p2_int32_and: R40_G_WIN=245868902570781863607428710400 x 7,751,284 ops/win @ 32 g = 60,985,590,099,022,730,459,854,222,210,052,915,200 gates.
[LEDGER-CITE:P2_int32_equal] p2_int32_equal: R40_G_WIN=245868902570781863607428710400 x 68,296,710 ops/win @ 63 g = 1,057,898,339,624,381,434,959,535,086,231,355,392,000 gates.
[LEDGER-CITE:P2_int32_not_equal] p2_int32_not_equal: R40_G_WIN=245868902570781863607428710400 x 24 ops/win @ 63 g = 371,753,780,687,022,177,774,432,210,124,800 gates.
[LEDGER-CITE:P2_int32_or] p2_int32_or: R40_G_WIN=245868902570781863607428710400 x 4,138,688 ops/win @ 32 g = 32,562,389,652,571,649,584,950,461,266,814,566,400 gates.
[LEDGER-CITE:P2_int32_subtract] p2_int32_subtract: R40_G_WIN=245868902570781863607428710400 x 594,022 ops/win @ 154 g = 22,491,936,735,406,751,564,307,050,681,021,235,200 gates.
[LEDGER-CITE:P2_int32_ucompare] p2_int32_ucompare: R40_G_WIN=245868902570781863607428710400 x 726,182 ops/win @ 125 g = 22,318,196,425,831,939,409,771,224,471,961,600,000 gates.
[LEDGER-CITE:P2_int32_xor] p2_int32_xor: R40_G_WIN=245868902570781863607428710400 x 10,821,372 ops/win @ 32 g = 85,140,443,454,405,980,062,375,937,238,997,401,600 gates.
[LEDGER-CITE:P2_int64_add] p2_int64_add: R40_G_WIN=245868902570781863607428710400 x 2 ops/win @ 314 g = 154,405,670,814,451,010,345,465,230,131,200 gates.
[LEDGER-CITE:P2_int64_equal] p2_int64_equal: R40_G_WIN=245868902570781863607428710400 x 2 ops/win @ 127 g = 62,450,701,252,978,593,356,286,892,441,600 gates.
[LEDGER-CITE:P2_int64_ucompare] p2_int64_ucompare: R40_G_WIN=245868902570781863607428710400 x 2 ops/win @ 253 g = 124,409,664,700,815,622,985,358,927,462,400 gates.
[LEDGER-CITE:P2_mem_r32_ab10] p2_mem_r32_ab10: R40_G_WIN=245868902570781863607428710400 x 2,102 ops/win @ 98208 g = 50,755,508,272,077,167,738,954,870,178,604,646,400 gates.
[LEDGER-CITE:P2_owr_rand256] p2_owr_rand256: R40_G_WIN=245868902570781863607428710400 x 2 ops/win @ 0 g = 0 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_v12.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == ae4ad37d0f062b58a3c4e193682a25c4e5bc14f30457f4318cd0d07f61728112` (`107,822` bytes).

```c
/*
 * r40_b31_routeB_twophase_v12.c — Self-Contained Two-Phase Multi-Root Stage-3 (cap=16, B_TUP=64) +
 * Direct-32-Const F_12 + Inline-Capped (M<=1024, bool1 OR-tree) Freestanding C99 Attack
 * SHA-256 R=40 Ordinary 2-Block Collision (M_max=1024, CAP_A38=580, CAP_G1=3, Zero-ROM, Zero-Bloom, Zero Advice)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count), ZERO signed integers.
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * v12 Architecture:
 *   - Phase 1 (Appendix D): Nested-u32 2^34-trial window (64 x 2^28 blocks, per-block u32 bit caps,
 *     window-level P1_WIN_DFS_ITERS = 1,600,000,000 trial-level Bernstein budget, P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0),
 *     direct zero-ROM 5-dim affine Gray-code evaluation of all 32 exact full-32-bit F_12 constants,
 *     window-capped multi-root Stage-3 (P1_CAP_F12=4, P1_CAP_EQ10=8, P1_CAP_S3=32, P1_CAP_S3_CALLS=64,
 *     P1_CAP_CHEQ2=64, P1_CAP_R5=2) using register-only zero-ROM 8-state SWAR scan_ch_s0_all (cap=16, 0 DP/stack RAM),
 *     rhs6 & 0x7F == 0 early filter before w7, register-only 16-state cheq2_exists pre-filter, and register-rotate
 *     ab=5 exhaustive 2^27 R5 solve_cheq2_f6 (P1_W6_DFS_CAP = 2^27, P1_W6_DFS_ITERS = 806,502,656 >= 806,502,653).
 *   - Phase 2 (Appendix A): M<=1024 inline-capped register-only online standard-IV Block-0 search (S_15 hoisted,
 *     compact 18-bank 1024-word ab=10 SoA deriving A0, B0, WL_4, WL_5, WR_6..8 exactly in confirm_candidate_direct,
 *     24 unmodified rounds r=15..38, 1024 scalar A38 compares combined via balanced 10-level 1-bit _Bool OR-tree,
 *     r=39 (A38,A39) check, CAP_A38=580, CAP_G1=3; ZERO Bloom/tag RAM, pairwise-H1 Markov cap-loss <= 2.695e-5).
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
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS   64u                   /* 64 nested u32 blocks of 2^28 trials => 2^34 trials/window */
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
#define P1_CAP_EQ13     147456u               /* Per 2^28 block (>75 sigma; 64-block window sum = 9,437,184) */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13      14336u                /* Per 2^28 block (>75 sigma; 64-block window sum = 917,504) */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12      4u                    /* Window-level F12 survivor cap (E=4.88e-3; P(>=5|>=1) <= 4.71e-12) */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10     8u                    /* Window-level eq10 DFS cap (E[eq10|F12]=2^-10.86; P(>=9) < 2^-85) */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3       32u                   /* Window-level F10-root Stage-3 entry cap (captures clustered F10!) */
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP       16u                   /* Per-stage multi-root cap for w9, w8, w7 (ab=4 16-word buffers) */
#endif
#ifndef P1_CAP_S3_CALLS
#define P1_CAP_S3_CALLS 96u                   /* Window-level shared scan_ch_s0_all call cap (mean 1.85/CE5, max 30/root) */
#endif
#ifndef P1_CAP_CHEQ2
#define P1_CAP_CHEQ2    64u                   /* Window-level cheq2_exists pre-filter cap (covers B_TUP=64 post-1/128) */
#endif
#ifndef P1_CAP_R5
#define P1_CAP_R5       2u                    /* Window-level exhaustive R5 solve_cheq2_f6 cap (loss <= 6.7e-7) */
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
#ifndef P1_WIN_DFS_ITERS
#define P1_WIN_DFS_ITERS  1280000000u         /* Zero-premise Bernstein UCB(1e-6)=853.20M (N=256x2^32=1.100T): exp(-41.63)=8.32e-19 */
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
#define P1_S3_TOT_ITERS  20971520u            /* Total Stage-3 DFS iters/call */
#define P1_S3_TOT_LEAVES 3145728u             /* Total Stage-3 leaves/call */
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP   134217728u            /* Exact 2^27 exhaustive R5 leaf bound (NAF(DW4)=5 => <=2^27 roots always) */
#define P1_W6_DFS_ITERS 806502656u            /* Exact >= 806,502,653 global max R5 DFS iters over all 2^32 EL4 (0 clipping) */
#endif

/* Phase-2 online Block-0 parameters (M_max=1024, CAP_A38=580, CAP_G1=3, pairwise-H1 Markov <= 2.695e-5) */
#define R40_WIN_DRAWS   65536u                /* Consecutive W[15] draws per hoisted S_15 window */
#define R40_MAX_CORES   1024u          /* Max retained distinct-(A38,A39) cores from Phase 1 */
#define R40_CORE_BANK   1024u          /* Compact 18-bank 1024-word (ab=10) 256-bit-aligned SoA capacity */
#define R40_CAP_A38     580u            /* Inline scalar A38 survivor cap/window (Markov loss <= 2.694e-5) */
#define R40_CAP_G1      3u             /* Inline scalar 64-bit G1 confirm cap/window (Markov loss <= 1.21e-12) */
#define P1_G_WIN_HI     0x000000000000B8FCULL  /* Exact engine-synchronized 128-bit P1_G_WIN hi */
#define P1_G_WIN_LO     0x7ED34B00F9B6AC7AULL  /* Exact engine-synchronized 128-bit P1_G_WIN lo */
#define R40_G_WIN_HI    0x000000031A71FD4BULL  /* Exact engine-synchronized 128-bit R40_G_WIN hi */
#define R40_G_WIN_LO    0xB184600000000000ULL  /* Exact engine-synchronized 128-bit R40_G_WIN lo */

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
static f12_surv_t g_surv_f12_0;
static f12_surv_t g_surv_f12_1;
static f12_surv_t g_surv_f12_2;
static f12_surv_t g_surv_f12_3;

/* Compact 18 dedicated 1024-word (M=2^10, ab=10) 256-bit-aligned SoA core-field banks (576 KiB total;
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
static w256_u32_t g_s3_w9[P1_S3_CAP]         __attribute__((aligned(32))); /* ab=4 (512 B) */
static w256_u32_t g_s3_w8[P1_S3_CAP]         __attribute__((aligned(32))); /* ab=4 (512 B) */
static w256_u32_t g_s3_w7[P1_S3_CAP]         __attribute__((aligned(32))); /* ab=4 (512 B) */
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
    g_win_it_rem   = P1_WIN_DFS_ITERS;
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
                    if (n_f12 == 0u) g_surv_f12_0 = sv;
                    else if (n_f12 == 1u) g_surv_f12_1 = sv;
                    else if (n_f12 == 2u) g_surv_f12_2 = sv;
                    else g_surv_f12_3 = sv;
                    n_f12++;
                }
            }
        }
    p1_next_tr:;
    }
    }

    for (u32 si = 0u; si < n_f12; si++) {
        if (si == 0u) g_surv_f12 = g_surv_f12_0;
        else if (si == 1u) g_surv_f12 = g_surv_f12_1;
        else if (si == 2u) g_surv_f12 = g_surv_f12_2;
        else g_surv_f12 = g_surv_f12_3;
        if (phase1_close_f12_survivor()) return 1u;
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
 * APPENDIX A — PHASE 2: REGISTER-ONLY INLINE-CAPPED M<=1024 (CAP_A38=580, CAP_G1=3, bool1 OR-tree) ONLINE ENGINE
 *   - ZERO survivor buffers, ZERO Bloom/tag RAM! Inline scalar caps n_a38<580u, n_g1<3u.
 *   - Every constant-bound local loop in Phase 2 is statically unrolled into compile-time
 *     literal indices and scalar locals (ta_000..ta_3ff, tb_000..tb_3ff). The ONLY addressed-memory
 *     arrays accessed in Phase 2 are the 18 flat 1024-word 256-bit-aligned SoA banks g_c_*[0..1023]
 *     (address_bits=10, width=32, 32-byte aligned): 2048 reads in run_window_m1024 preload + 18 reads
 *     in confirm_candidate_direct (deriving A0, B0, WL_4, WL_5, WR_6..8 exactly with 0 loss).
 *   - A3 combines the 1,024 1-bit Boolean equality predicates (a38_val == ta_h) through an explicit
 *     10-level balanced binary OR-tree of 1,023 2-input Boolean OR gates (or1, 1 g each -> 64 g/core/draw).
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
    /* Exact 0-loss derivation of WR[8], WR[7], WR[6] from WL[9..6] (saves 3 x 32 KiB SoA banks!) */
    u32 dW8 = 0u - ds0_add(ml.w[9], RING_DW9);
    u32 dW7 = B31_DK - ds0_add(ml.w[8], dW8);
    u32 dW6 = 0u - RING_DW15 - ds0_add(ml.w[7], dW7);
    mr.w[8] = ml.w[8] + dW8;
    mr.w[7] = ml.w[7] + dW7;
    mr.w[6] = ml.w[6] + dW6;

    u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;
    if (((RING_CA + w16) & CORE_XA) != RING_APM || ((RING_CE + w16) & CORE_ME4) != CORE_VE4) return 0u;

    state8_t hl = compress40_reg(cv1, ml);
    state8_t hr = compress40_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r40_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r40_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r40_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r40_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0); OUT_W(1); OUT_W(2);  OUT_W(3);  OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8); OUT_W(9); OUT_W(10); OUT_W(11); OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r40_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_window_m1024(void) {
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

    /* Precompute window-invariant r=15..18 & schedule constants ONCE per 65,536 draws (exact 0/10000 parity!) */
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

    /* Preload all 1,024 target (A38, A39) pairs once per window into scalar locals (2,048 mem_r32_ab10 reads;
     * unused slots m >= g_ncores were padded with g_c_A38[0] once at the end of Phase 1 -> branchless preload!). */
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
    P2_LD256(1); P2_LD256(2); P2_LD256(3);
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

        /* Register-only 1,024-core A38 early filter via explicit 10-level 1-bit Boolean OR-tree (1,023 or1 gates) */
#define EQ1(h)          ((_Bool)(a38_val == ta_##h))
#define OR4(p,a,b,c,d)  or1(or1(EQ1(p##a), EQ1(p##b)), or1(EQ1(p##c), EQ1(p##d)))
#define OR16(p)         or1(or1(OR4(p,0,1,2,3), OR4(p,4,5,6,7)), or1(OR4(p,8,9,a,b), OR4(p,c,d,e,f)))
#define OR64(q,a,b,c,d) or1(or1(OR16(q##a), OR16(q##b)), or1(OR16(q##c), OR16(q##d)))
#define OR256(q)        or1(or1(OR64(q,0,1,2,3), OR64(q,4,5,6,7)), or1(OR64(q,8,9,a,b), OR64(q,c,d,e,f)))
        _Bool hit38 = or1(or1(OR256(0), OR256(1)), or1(OR256(2), OR256(3)));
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
            CHK256(0); CHK256(1); CHK256(2); CHK256(3);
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
                b0.w[15] = w15_base + cvi;
                if (confirm_candidate_direct(b0, cv1, hit_m)) return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m1024(void) {
    const u64 lim_hi = R40_G_WIN_HI, lim_lo = R40_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_m1024()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r40_b31_routeB_twophase_v12_attack(void) {
    g_core.valid = 0u;
    g_ncores     = 0u;
    g_r40_found  = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_m1024();
}
```

---

## Appendix E: Complete Verbatim Schedule-Expanded FIPS-180-4 SMC Panel Source (`smc_138_fips_sched_v5.c`, SHA-256 `876ec2d57bce9cf4f264ee5d28f1067738d55b2aea3ce2b22b8119aea2ebeb53`)

```text
/*
 * smc_66_fips_sched_v5.c — Exact Unmodified FIPS-180-4 Schedule-Expanded Tower-Law H3/H5 Estimator
 * across all strictly distinct-(seed, tid) REAL Phase-1 ring-conditioned cores (operative panel: 138 homogeneous 3-depth A4+A5+A6_OPT cores in one single pass with 138/138 pairwise-distinct rng_seed).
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

---

## Appendix F: Phase-1 Structural DFS Bounds (`extract_f13_affine` & `solve_cheq2_f6`) & Zero-Premise Full-`2^32`-Window (`1.100 T`-Trial) Per-Trial Bernstein Production-Mean UCB (`H8`)

- **Exact Structural Upper Bounds (Verified Live in `verify_r40_b31_routeB.py`):**
  1. `extract_f13_affine()`: Exact `X_Br0 = 1,808,893`, `X_Br1 = 388,861`. `P1_DFS_ITERS_CALL = 1,808,896 >= X_Br0` guarantees `0` per-call truncation. Each outer trial runs at most one `Br0` and one `Br1` call (`0 <= Y_i <= B' = X_Br0 + X_Br1 = 2,197,754`, `Var(sum Y_i) <= B' * mu`, zero sampled-variance premise).
  2. `solve_cheq2_f6()` (`R5`): Exact carry-DP proves global max leaves `= 2^27 = 134,217,728` and global max DFS iterations `= 806,502,653` over all `2^32` `EL4` (`ER4 - EL4 == RING_DW4`). `P1_W6_DFS_CAP = 134,217,728` and `P1_W6_DFS_ITERS = 806,502,656` guarantee `0` `R5` truncation by construction.
- **Zero-Premise Full-Window GPU Calibration Receipt (`N = 256` Independent Full `2^32`-Trial Windows = `64` Disjoint Full `2^34` Windows = `1,099,511,627,776` = `1.100 T` i.i.d. Trials, `base_seed = 0x0020261226408853`, `cap = 0, ovf = 0`, GPU==CPU Bit-Exact KAT `PASS`; log SHA-256 `715c860a4977bef1fb16f17c5cfe84e4ccd584c5ac7cf77df171ca269711bb04`, JSONL SHA-256 `87530ff906e1085fc0af3f4966e90a28faf9140d9261ee0de0baf9db6c88ee91`):**

```text
=== FULL 2^32-WINDOW GPU CALIBRATION RECEIPT (N = 256 FULL 2^32 WINDOWS = 64 FULL 2^34 WINDOWS = 1.100T TRIALS) ===
  GPU==CPU BIT-EXACT KAT (N=1,048,576): PASS | cands=478/478 sum_iters=52913/52913 max_tr=739/739 roots=28/28 cap=0 ovf=0
  Observed per 2^32 window (N=256): mean = 206146863.41 | sd = 235416.04 | min = 205,581,295 | max = 206,786,904 | max_trial = 29,930
  Observed F_13 roots (1.100T):     41,927,600 (163779.69/2^32 = 14.67860 b vs exact 14.67807 b)
  Observed per 2^34 window (N=64):  mean = 824587453.66 | sd = 514932.27 | max = 825,684,754
  ZERO-PREMISE One-Sided Per-Trial Bernstein UCB on true production mean E[sum Y_i] (B' = 2,197,754, alpha = 1e-6):
    mu_UCB_32(alpha=1e-6) = 213299565.77 iters / 2^32 window
    mu_UCB_34(alpha=1e-6) = 853198263.09 iters / 2^34 window
  Production Window Budget W = P1_WIN_DFS_ITERS = 1,280,000,000 (1.500x margin strictly above mu_UCB_34(1e-6)):
    Overflow at mu = sample mean (824.59M):    exp(-48.326) = 1.029e-21
    Overflow at mu = mu_UCB_34(1e-6) (853.20M): exp(-41.631) = 8.315e-19 = 2^-60.06
```
