# Self-Contained Two-Phase `R40-SUPER-7 + 25b-CG` 64-Step `k6` Floating-`W[15]` + Multi-Root `CAP = (32, 64, 64)` + Deterministic CTR-Seeded `20 B/Core` `epoch96` (`M = 32,768 = 4 x 8,192`, `mem = 20 <= 1 MiB`) Ordinary Collision Attack on 40-Round SHA-256

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Board Metric & Resource Summary (`normalizedTimeMemoryLog2 = time_log2 + max(0, mem_log2 - 20)`):** **`time_log2 = 110.141134232982`**, **`memory_log2_bytes = 20`** (`PEAK_RAM = 1,028,248 B <= 1,048,576 B`, `20,328 B` spare, **`0 B` `.rodata`**, **`0 B` unitemized `.bss`**) => **`board_score = 110.141134232982`** (zero memory penalty above `2^20` B!).
- **Design A (`M_max = 32,768 = 4 x 8,192` at `20 B/core`, `ab = 12` ONLY, `0` `u8` Core Bank, Strictly Pairwise-`H1` `CAP_G1_MACRO = 1` at `K_MACRO = 262,144`, Lossless 96-bit `epoch96` Regeneration, Real Multi-Root `CAP = (32, 64, 64)`, `H11` Deterministic CTR Seeding):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` Bloom arrays, `0` pointer-parameter stores, `0` variable shifts (`VARSHIFT ok: 0 HARD, 0 helper-parameter shifts`). Phase 1 draws one `256`-bit key `g_p1_key` via `independent_uniform_random256()` and seeds every `256`-trial `AL13`-hoisted micro-batch via domain-separated `compress40_reg(g_p1_key, ctr)` (declared as **`H11-p1-ctr-seeding`**, billed in `target_compressions @ N_40 = 69,058 g` + `K_f = 4` `9,996 g` frame). Retaining only `(A38, A39, epoch96)` = `20 B/core` (`5 x blk8_u32_t[4096]`, `ab = 12` ONLY = `655,360 B`) packs `M_max = 32,768` cores inside `mem = 20` with `20,328 B` spare. On each capped `G1` match (`CAP_G1_MACRO = 1` per `2^34`-draw macro-window, strictly pairwise-`H1` Markov `3.052e-05`), `regenerate_core_from_epoch96()` deterministically replays `<= 2,048` micro-batches (`524,288` trials) using the `6`-bit `r5_idx` inside `epoch96` to invoke `solve_cheq2_f6` **at most `1` time** (`1.957%` of `B_MACRO_P2`, fully priced on cited lines!). Fresh-coin cap-loss budget `EPS_CAP_TOTAL = 5.00e-5` strictly covers pairwise-`H1` Markov (`CAP_A48 = 2`: `3.815e-06`, `CAP_G1_MACRO = 1`: `3.052e-05`, Odd-Even adj sep `3.814e-06`, total `3.815e-05`) + `P(Pois(31915.7) > 32,768) = 1.000e-06` + `H8` Bernstein at `mu_decl` (`0.000e+00`) = `3.915e-05 < 5.00e-5`.
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash (`M_proc = 1`, total work summed over both phases; `target_compressions` explicitly bills ALL `1,073,741,824 * P1_G_WIN + 526,464 * R40_G_MACRO` full `compress40_reg` calls at `N_40 = 69,058` g, and every `K_f > 1` call frame bills `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f` gates including `3*K_f*W_r` caller return-destination enable MUXes).

---

## 1. Two-Phase `R40-SUPER-7 + 25b-CG` Design A (`M = 32,768`, `20 B/core`, `P1_WIN = 2^38`, `0.8351 D_40/trial`, `K_MACRO = 262,144`, `1.4764 D_40/draw`)

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_v18_attack()` (complete verbatim source in Appendix A & D, `r40_b31_routeB_twophase_v18.c`, SHA-256 `bdfc6f3b87c46a9daef139315fe79cf4ecdca0d251d058ce4344c16b22328035`, `131,187` bytes):

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^108.469624 D_40`):** Draws one 256-bit key `g_p1_key` via `independent_uniform_random256()` and executes `P1_G_WIN = 1957571798739704890876` windows of `P1_WIN = 2^38 = 274,877,906,944` outer trials (`16` sub-windows x `64` blocks x `2^20` micro-batches x `256` consecutive `AL13` trials):
   - **Deterministic `compress40_reg` CTR Seeding (`H11-p1-ctr-seeding`) & `256`-Trial `AL13` Hoisting (`D0b + D1a`):** Each micro-batch computes `r0 = compress40_reg(g_p1_key, ctr)` with explicit domain tag `(P1_CTR_DOM0 = 0x52343056, P1_CTR_DOM1 = 0x31385031)` (strictly disjoint from Phase-2 standard-IV `B_0`), hoists `A15, AL14/AR14, EL15/ER15, EL14/ER14, EL13/ER13, a16s, c16L/R, a15_s0L/R, c15L/R, c14L/R, a15_a14L/R, a15_o14L/R` out of the 256-trial inner loop `AL13 = u5_base + j`, and enforces block-level counters `g_blk_b0, g_blk_bw_free, g_blk_bw_fix, g_blk_eq13, g_blk_f13` across all `2^20` micro-batches per `2^28` block.
   - **Real Multi-Root `CAP = (32, 64, 64)` Stage-2/3 Extraction (`D3b, D5, D6, D7, D8`):** `extract_f12_affine_multi()` extracts up to `P1_CAP_I12 = 32` `F_12` roots into `g_r13_r12_union[32..63]` (`0 B` extra RAM), and `phase1_close_f12_survivor()` loops over up to `P1_CAP_I11 = 64` `F_11` roots and up to `P1_CAP_I10 = 64` `F_10` roots (eliminating the `CAP = 1` burst-truncation bug completely!) into register-only SWAR `scan_ch_s0_all()` (`P1_S3_CAP = 32`) -> `cheq2_exists()` -> exhaustive `2^25` `solve_cheq2_f6()` (`P1_W6_DFS_ITERS = 207,692,544 >= 207,692,541`, `0` clipping).
   - **Compact `20 B/core` Storage (`A38 + A39 + epoch96`, `ab = 12` ONLY) & Hardened `H8` Support (`B' = 8,192`, ALL THREE Organizer 99% UCBs `< 1.0x mu_decl`):** Retains up to `M_max = 32,768 = 4 x 8,192` pairwise-distinct `(A38, A39)` `25b-CG` cores in `5 x blk8_u32_t[4096]` (`655,360 B`, `ab = 12` ONLY, `0` `u8` core bank). Each `epoch96` bijectively packs `(win_hi:7, win_lo:64, sub:4, blk:6, mb>>11:9, r5_idx:6) = 96` bits (`P1_G_WIN_HI = 106 < 128` verified by `_Static_assert`). Program-enforced `P1_TRIAL_DFS_CAP = B' = 8,192u`, `P1_SUBWIN_DFS_ITERS = 1.70B`, and declared `mu_decl = 1,050.00M` (`0.06111804` iters/trial) give trial-level Bernstein overflow `<= exp(-20358.4) = 0.000e+00` (`1.25x -> exp(-6357.1)`, `1.50x -> exp(-589.9)`), supported directly by organizer-run `verify_h8_mean_sample.py` (`N = 2,097,152` = `256 x 8,192`, Trial-0 verbatim `{"n":8192,"sum_Y":44,"sum_Y2":1936,"max_Y":44,"nonzero_count":1}`): `pooled_mean_Y = 0.00797653` (`0.1305x mu_decl`), **ALL THREE 99% UCBs `< 1.0x mu_decl`**: CLT **`0.1549x`**, 256-seed cluster **`0.1556x`** (`Student-t_255 = 0.1557x`, `73/256` zero trials), AND **distribution-free full-`B' = 8,192` Maurer-Pontil `EB99 = 0.05835329` (`0.9548x < 1.0x`)**, plus supporting `1.100 T` GPU census (`UCB_34(alpha = 1e-6) = 144.02M << 1,050.00M`, `alpha = 1e-6` NOT in `EPS_CAP_TOTAL`).
   - Across `P1_G_WIN = 1957571798739704890876` windows (`2^108.729555` outer trials), `H4_v18 = 93.767576 b` yields `lam_LCB = 31915.7121` (`P(Pois > 32,768) = 1.000e-06`). One-time end-of-Phase-1 `phase1_sort_core_chunks_asc()` sorts all `4 x 8,192` chunks ascending by `A38` (`p1_sort_*` + `top_level_dispatcher`).
2. **Phase 2 (`phase2_online_m32768()`, Appendix A — Charged in Full via `B_online = 2^109.597573 D_40`, `M = 32,768`, `K_MACRO = 262,144`, `W_P2 = 65,536`, `mem = 20`):** Each macro-window (`R40_G_MACRO = 38720059190552804982784`, `2^34` draws) executes `262,144` independent `65,536`-draw hoisted `S_15` sub-windows (`8` batches x `8,192` draws). Each batch sorts `8,192` `(key32 = A38, payload32)` 8 B tuples ascending via `32x`-unrolled fixed-wiring 100%-stock Batcher Odd-Even Mergesort (`327,679` CEs @ `477 g/CE`, exact outer+inner `338,016 < 339,000` loop iters/sub-window) and merges against each of the `4` sorted-ascending `8,192`-core chunks (`106,497` CEs/chunk => `92.00` CEs/draw) + adjacent cross-type 48-bit scan (`CAP_A48 = 2`/sub-window). Full 64-bit `G1` hits (`CAP_G1_MACRO = 1`/macro-window, strictly pairwise-`H1` Markov `3.052e-05`) call `reconstruct_and_confirm_core()` -> `regenerate_core_from_epoch96()` (replaying `<= 2,048` micro-batches with exact `6`-bit `r5_idx` -> `1` `solve_cheq2_f6` call, `30,282,507,361,942 g = 1.957%` of `B_MACRO_P2`) + `F_4` + `F_16_only` + 64-step `k6` Gray walk (`CAP_W15_COMP = 64`).

---

## 2. Exact Round-by-Round Differential Mechanism & Exhaustive `2^32` `R40-SUPER-7` Schedule Fibers

1. **Block 0 (`B_0`, standard IV) & Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[16] = 2^31`, Floating `W[15] in 0x3f397eab ^ k6`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31 + 25b-CG`. All `64/64` `k6` words preserve `dW[16..39]` and `CORE_b31` `APM` (`non_apm = 0` across `16,000 + 288` cores).
2. **Round 17 (`dW[17] = 0`, `P = 1`) -> 7-Step Convergence (`r = 18..24`) -> Round 25 Cancellation (`dW[25] = 2^31`, `P = 1`) -> 14 Quiet Final Rounds (`r = 26..39`) -> `CV_2^L == CV_2^R` -> Equal `PAD3` Digests.**

Verbatim bit-exact `R40-SUPER-7 + 25b-CG` FIPS-180-4 witness (verified live in `verify_fips_s26_witness.py`, Trial 0):
```text
S_17 (25b-CG): AL=(aa1f6ec0 b77d36cb 526bdcc1 30bf25dc) AR=(aa1f6ec0 b77d36cb 707fde81 b0bf25dc)
               EL=(29775b9e 9435dee8 3aae2364 67f1158e) ER=(29775b9e 943dfce8 1aaa2164 e7f1178e) | r=16 dW=80000000 WL=9ed25b84
S_17 dS:       dA=(00000000 00000000 22140240 80000000) dE=(00000000 00082200 20040200 7ffffe00) | r=17 dW=00000000 -> det dA17=80000000 dE17=0
S_18..S_24:    r=18..24 dW=00000000 (7-step convergence) | W14=ea045ba5 W15=3f397eab
S_25:          dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000
S_26..S_40:    dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

Exhaustive `2^32` `R40-SUPER-7` fiber cardinalities:
- Online: `|F_4| = 8,192 / 2^32` (`19.000000 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|SG| = 202,752 / 2^32` (`14.370643 b`); `|k6| = 64 = 2^6` (`0x3f397eab ^ span(K6_B0..K6_B5)`); `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`).
- Phase-1 exact marginals (for reference; `H4_v18` charges measured `CAP = (32, 64, 64)` `EB99`s, NOT unconditional counts!): `|F_13| = 9,472 / 2^32` (`18.790547 b`), `|F_12| = 65,536 / 2^32` (`16.000000 b`), `|F_11| = 2,500,480 / 2^32` (`10.746226 b`), `|F_10| = 138,496 / 2^32` (`14.920515 b`).

Seven verified distinct 40-round `R40-SUPER-7` `dW[5] = 0` FIPS-180-4 schedules (replayed live in `verify_r40_b31_routeB.py`):
- **Schedule #0** (`W25_L = 0x54face4e`): `WL[0..15] = 0d8f1496 89b6c47f 22774f05 34e011a1 a1004f89 ba122cf6 463ad6c4 4f95310f a2ae75bf 8b6c2630 6cc2c8cb 1dbb434e f69f1c2d 4ede3148 ea045ba5 3f397eab`; `WR[0..15] = 0d8f1496 89b6c47f 22774f05 34e011a1 24041109 ba122cf6 6c9ec2cb fed8efb0 7045574e cb6daa6f 78c68263 1d9b734e f894ba59 cbda6fc8 f4065ba5 2e395eab`.
- **Schedule #1** (`W25_L = 0x2e92d511`): `WL[0..15] = 70d1549a 9e505b5a 6094f38a 2a11d090 a1004f89 46aa3bd5 14801628 e4cba0df 0381dab6 d744314d 053068dd 373e1618 06ab0da7 867d101c ea045ba5 3f397eab`; `WR[0..15] = 70d1549a 9e505b5a 6094f38a 2a11d090 24041109 46aa3bd5 89ab945c 70e7771a 18f21e45 1745b58c 11342275 371e4618 08a0abd3 03794e9c f4065ba5 2e395eab`.
- **Schedule #2** (`W25_L = 0x8cb6ff64`): `WL[0..15] = 776619f8 c6d85cce bcfbe1d2 2ff45d97 a1004f89 87412f73 504c8e91 56e2a76a 8ba5e64a ee6a6da2 edd0e88e 7e7db43d d6db5d2f 1cfc3119 ea045ba5 3f397eab`; `WR[0..15] = 776619f8 c6d85cce bcfbe1d2 2ff45d97 24041109 87412f73 58e8da9e 14d5b2f7 133526fa 2e6bf1e1 f9d4a226 7e5de43d d8d0fb5b 99f86f99 f4065ba5 2e395eab`.
- **Schedule #3** (`W25_L = 0x0de7298c`): `WL[0..15] = 789df9cc 5a698e64 d993ca0e e1ddb4d7 a1004f89 d4c429ad 84aa88b6 fb6d8f6f d9e7bce8 df36a41a e402588c 527640fa 064b1da5 be842163 ea045ba5 3f397eab`; `WR[0..15] = 789df9cc 5a698e64 d993ca0e e1ddb4d7 24041109 d4c429ad e9796d49 9f3046a6 a5769859 1f382859 f0061224 525670fa 0840bbd1 3b805fe3 f4065ba5 2e395eab`.
- **Schedule #4** (`W25_L = 0xceb0096e`): `WL[0..15] = 6e8210d5 ee43654a 32742af2 1828e5a1 a1004f89 86f39476 3fda4a39 8dff72aa 60703754 386d2f68 cce2498e 932056b7 564f5d24 8675300c ea045ba5 3f397eab`; `WR[0..15] = 6e8210d5 ee43654a 32742af2 1828e5a1 24041109 86f39476 8bfb3580 583e1569 1002d3f4 786eb3a7 d8e60326 930086b7 5844fb50 03716e8c f4065ba5 2e395eab`.
- **Schedule #5** (`W25_L = 0x931f6d64`): `WL[0..15] = 49a96986 f40da0cd 6eafd385 f8136db2 a1004f89 b6d77b44 1cc371fe 4c8c5e5c 25d33c6d c131564f 67f86c9f 0ad94d1f 276b4c2f 1c7eb00d ea045ba5 3f397eab`; `WR[0..15] = 49a96986 f40da0cd 6eafd385 f8136db2 24041109 b6d77b44 a8e20e47 c625f327 4d8335ee 0132da8e 73fc2637 0ab97d1f 2960ea5b 997aee8d f4065ba5 2e395eab`.
- **Schedule #6** (`W25_L = 0x641b1661`): `WL[0..15] = cd08e3e5 8710559a 3661b458 1e4f6094 a1004f89 fe4642ed 11f7f209 9114e584 2ecb34d3 faa2226f 8c2a49d9 e5d44b69 b61f0ca4 c47db01c ea045ba5 3f397eab`; `WR[0..15] = cd08e3e5 8710559a 3661b458 1e4f6094 24041109 fe4642ed b7784472 332e778b c47b7644 3aa3a6ae 982e0371 e5b47b69 b814aad0 4179ee9c f4065ba5 2e395eab`.

---

## 3. Phase 1 (`Appendix D`): `R40-SUPER-7 + 25b-CG` `2^38`-Trial Gate Matrix (`0.8351 D_40/trial`, incl. `H11` CTR `compress40_reg`)

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `4,176` | `68,960` | `643,692` |
| `D0b_ctr_mb_setup` | `1,073,741,824` | `4` | `192` | `5,703,716,569,088` |
| `D1a_trial_b0_cg25` | `274,877,906,944` | `10` | `256` | `5,548,685,429,571,584` |
| `D1b_eq13_bw_free` | `849,920,000,000` | `3` | `96` | `5,958,789,120,000,000` |
| `D1c_eq13_bw_fix` | `176,128,000,000` | `3` | `96` | `809,308,160,000,000` |
| `D2a_ext13_fb` | `83,886,080` | `160` | `512` | `233,563,928,657,920` |
| `D2b_ext13_dfs_subwin` | `27,200,000,000` | `16` | `64` | `764,510,400,000,000` |
| `D3a_f12_fwd_swar` | `2,097,152` | `40` | `1,024` | `1,292,923,568,128` |
| `D3b_f12_bwd_dfs` | `1,024` | `9,074,464` | `36,297,856` | `15,405,249,440,768` |
| `D5_close_eq11` | `256` | `4,194,304` | `8,389,632` | `27,849,339,246,848` |
| `D6_ext10` | `512` | `4,194,304` | `8,388,608` | `55,698,445,645,312` |
| `D7_stage3_s0_swar` | `512` | `355,631,104` | `14,081,327,104` | `222,692,949,047,296` |
| `D7b_s3_bridge_cheq2` | `1` | `65,536` | `1,048,576` | `633,764,352` |
| `D8_stage3_ch6_ab5` | `128` | `830,835,840` | `1,661,542,400` | `272,857,030,084,864` |

Phase-1 Call-Frame Mux (`Table 4.2C`, Fix-B exact `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f` for `K_f > 1`, `3` for `K_f = 1`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` | `W_r` | Calls / Win | Gates / Call | Total / Win | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress40_reg` | `4` | `768` | `256` | `1,073,741,824` | `9,996` | `10,733,123,272,704` | phase1_eval_microbatch (1) + run_subwindow_m32768 (1) + reconstruct_and_confirm_core (2) |
| `phase1_eval_microbatch` | `2` | `352` | `32` | `1,073,741,824` | `1,254` | `1,346,472,247,296` | phase1_run_window (1) + regenerate_core_from_epoch96 (1) |
| `extract_f13_affine` | `1` | `512` | `64` | `83,886,080` | `3` | `251,658,240` | phase1_eval_microbatch (single static caller) |
| `extract_f12_affine_multi` | `1` | `448` | `32` | `2,097,152` | `3` | `6,291,456` | phase1_eval_microbatch (single static caller) |
| `phase1_close_f12_survivor` | `1` | `128` | `32` | `256` | `3` | `768` | phase1_eval_microbatch (single static caller) |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `16,640` | `1,446` | `24,061,440` | phase1_close_f12_survivor (eq11, eq10) |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `768` | `1,926` | `1,479,168` | phase1_close_f12_survivor (eq11, eq10) |
| `scan_ch_s0_all` | `3` | `320` | `32` | `512` | `2,217` | `1,135,104` | phase1_close_f12_survivor (w9, w8, w7) |
| `cheq2_exists` | `1` | `192` | `32` | `512` | `3` | `1,536` | phase1_close_f12_survivor (single static caller) |
| `solve_cheq2_f6` | `1` | `224` | `96` | `128` | `3` | `384` | phase1_close_f12_survivor (single static caller) |
| `verify_phase1_core` | `1` | `1280` | `96` | `128` | `3` | `384` | phase1_close_f12_survivor (single static caller) |
| `phase1_run_window` | `1` | `128` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |

---

## 4. Phase 2 (`Appendix A`): Fixed-Wiring 100%-Stock Batcher Odd-Even Mergesort (`M = 32,768 = 4 x 8,192`, `20 B/core`, `K_MACRO = 262,144`, `mem = 20`) Gate Matrix, Epoch-96 Regeneration Derivation, Exact `.bss` Audit & Direct Circuit Proofs

| Site ID | Per-Macro Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Macro |
|---|---:|---:|---:|---:|
| `A1_macro_ctrl` | `1` | `524,296` | `16,777,472` | `125,044,868` |
| `A2_s15_hoist_sw` | `262,144` | `12` | `1,536` | `10,750,001,152` |
| `A3a_draw_r15_39` | `17,179,869,184` | `2` | `128` | `709,855,014,813,696` |
| `A3b_oddeven_ce` | `1,580,554,256,384` | `0` | `0` | `753,924,380,295,168` |
| `A3c_oddeven_ctrl` | `262,144` | `339,000` | `10,848,000` | `35,831,049,879,552` |
| `A3d_adj_scan` | `137,430,564,864` | `1` | `0` | `15,529,653,829,632` |
| `A3e_a48_g1_chk` | `524,288` | `6` | `512` | `1,688,849,088,512` |
| `A4_macro_regen_k6` | `1` | `15,640,298,320` | `566,727,275,040` | `30,282,332,772,246` |

Phase-2 Call-Frame Mux (`Table 4.2C`, Fix-B exact `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f` for `K_f > 1`, `3` for `K_f = 1`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` | `W_r` | Calls / Macro | Gates / Call | Total / Macro | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress40_reg` | `4` | `768` | `256` | `526,464` | `9,996` | `5,262,534,144` | run_subwindow_m32768 (A48) + regenerate (2,048 CTR) + reconstruct_and_confirm_core (L, R) |
| `oddeven_sort_8192_draws_asc` | `1` | `0` | `0` | `2,097,152` | `3` | `6,291,456` | run_subwindow_m32768 (8 batches/sub-window) |
| `oddeven_merge_16384_asc` | `1` | `0` | `0` | `8,388,608` | `3` | `25,165,824` | run_subwindow_m32768 (32 merges/sub-window) |
| `run_subwindow_m32768` | `1` | `0` | `32` | `262,144` | `3` | `786,432` | phase2_online_m32768 (262,144 sub-windows/macro) |
| `reconstruct_and_confirm_core` | `1` | `800` | `32` | `1` | `3` | `3` | run_subwindow_m32768 (CAP_G1_MACRO=1/macro) |
| `regenerate_core_from_epoch96` | `1` | `160` | `32` | `1` | `3` | `3` | reconstruct_and_confirm_core (1/macro) |
| `phase1_eval_microbatch` | `2` | `352` | `32` | `2,048` | `1,254` | `2,568,192` | regenerate_core_from_epoch96 (2,048) + phase1_run_window |
| `extract_f13_affine` | `1` | `512` | `64` | `192` | `3` | `576` | phase1_eval_microbatch (single static caller) |
| `extract_f12_affine_multi` | `1` | `448` | `32` | `32` | `3` | `96` | phase1_eval_microbatch (single static caller) |
| `phase1_close_f12_survivor` | `1` | `128` | `32` | `32` | `3` | `96` | phase1_eval_microbatch (single static caller) |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `2,080` | `1,446` | `3,007,680` | phase1_close_f12_survivor (eq11, eq10) |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `96` | `1,926` | `184,896` | phase1_close_f12_survivor (eq11, eq10) |
| `scan_ch_s0_all` | `3` | `320` | `32` | `40` | `2,217` | `88,680` | phase1_close_f12_survivor (w9, w8, w7) |
| `cheq2_exists` | `1` | `192` | `32` | `64` | `3` | `192` | phase1_close_f12_survivor (single static caller) |
| `solve_cheq2_f6` | `1` | `224` | `96` | `1` | `3` | `3` | phase1_close_f12_survivor (single static caller) |
| `verify_phase1_core` | `1` | `1280` | `96` | `1` | `3` | `3` | phase1_close_f12_survivor (single static caller) |
| `independent_uniform_random256` | `3` | `0` | `256` | `524,288` | `2,313` | `1,212,678,144` | run_subwindow_m32768 (2) + phase1_collect_routeB_cores (1) |

### 4.3 Complete Exact `.bss` Byte-for-Byte & Pointer-Target Audit Table (`0 B` `.rodata`, `0 B` Unitemized `.bss`, `ab = 12` Core Store ONLY, Zero Pointer-Parameter Stores)
Every `LOCAL_NOINLINE` callee in `r40_b31_routeB_twophase_v18.c` takes value parameters ONLY and returns fixed-size structs/scalars by value (`0` pointer-parameter stores anywhere; `sha256_round` is `ALWAYS_INLINE` on scalar locals). Every dynamic array is a single-contiguous 32-byte-aligned static bank priced under `addressed_memory_caps`. Every single byte of `.bss` (`866,004 B` in `size -A`) is itemized below with **`0 B` unitemized**:

| Static `.bss` Symbol / Bank | Type & Alignment | Size (B) | Access Mode | `ab` / `w` | Dynamic Callers |
|---|---|---:|---|---|---|
| `g_c_A38, g_c_A39, g_ep0..2` | `blk8_u32_t[4096]` x5 (32B) | `655,360` | RMW `ab=12,w=256` (P1/sort/A3e/A4); fixed-wire copy in P2 (`0` u8 bank!) | `ab=12, w=256` | `wr_core_slot`, `rd_c_*`, `rd_ep*` |
| `g_draw_k, g_draw_p` | `u32[8192]` x2 (32B) | `65,536` | Compile-time fixed-wire Odd-Even & copy ONLY (`0` dyn RAM) | fixed wire | `run_subwindow`, `oddeven_sort` |
| `g_mrg_k, g_mrg_p` | `u32[16384]` x2 (32B) | `131,072` | Compile-time fixed-wire Odd-Even & scan ONLY (`0` dyn RAM) | fixed wire | `run_subwindow`, `oddeven_merge` |
| `g_r13_r12_union, g_s3_union` | `blk8_u32_t[16]` x2 (32B) | `1,024` | RMW `ab=4,w=256` (`[0..31]=r13,[32..63]=r12`; `[0..95]=w9/w8/w7`) | `ab=4, w=256` | `extract_f13/12`, `scan_ch_s0_all` |
| `g_r11_r10_union` | `blk8_u32_t[128]` (32B) | `4,096` | RMW `ab=7,w=256` (`[0..511]=r11`, `[512..1023]=r10`) | `ab=7, w=256` | `extract_lsbeq_fiber` |
| `g_ext_reach, g_ext_valid` | `w256_u64_t[64]` x2 (32B) | `4,096` | 1-to-1 aligned `ab=6,w=64` | `ab=6, w=64` | `extract_*`, `solve_cheq2_f6` |
| `g_ext_stk_su` | `w256_u8_t[64]` (32B) | `2,048` | 1-to-1 aligned `ab=6,w=8` | `ab=6, w=8` | `extract_*` |
| `g_f6_vnext, g_f6_stk_su` | `w256_u32/u8_t[32]` (32B) | `2,048` | 1-to-1 aligned `ab=5,w=32/8` | `ab=5, w=32/8` | `solve_cheq2_f6` |
| `g_r40_out_m0, g_r40_out_m1` | `u8[128]` x2 | `256` | Fixed-destination `wi=0..15` output write (`2,080` wb bits) | fixed dest | `reconstruct_and_confirm_core` |
| `g_surv_f12, g_p1_key, g_regen_res` | Static structs (`3` structs) | `320` | Direct scalar struct transfer (`f12_surv_t`, `state8_t`, `recon_res_t`) | scalar | P1 / CTR key / regen |
| Scalar counters (`17` globals) | `g_win_it_rem` (`u64`) + `16 x u32` | `72` | Direct scalar counters (`g_ncores`, `g_blk_*`, `g_ep_r5_cnt`, `g_win_*`, `g_macro_g1`, `g_r40_found`) | scalar | Phase 1 / Phase 2 / dispatcher |
| ELF 32-byte `.bss` alignment pad | Section inter-symbol align pad | `76` | Static ELF `.bss` 32B alignment padding | static pad | Linker/assembler `.bss` layout |
| **Exact `.bss` Total (`0 B` unitemized)** | **Matches `size -A .bss` exactly** | **`866,004`** | `865,536 + 320 + 72 + 76 = 866,004 B` | **exact** | Verified via `nm -S` & `size -A` |

[LEDGER-CITE:MEM_P1_mem_r256_ab12] p1_mem_r256_ab12 (w=256, ab=12, g_c_A38, g_c_A39, g_ep0..2[4096] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed multi-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories, 0 u8 core bank!): D8 wr_core_slot RMW = 640/win.
[LEDGER-CITE:MEM_P1_mem_r256_ab4] p1_mem_r256_ab4 (w=256, ab=4, g_r13_r12_union[16] & g_s3_union[16] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed multi-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D2a+D3a+D3b+D5+D7+D7b = 2,686,518,528/win.
[LEDGER-CITE:MEM_P1_mem_r256_ab7] p1_mem_r256_ab7 (w=256, ab=7, g_r11_r10_union[128] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed multi-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D5+D6 = 393,984/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_mem_r32_ab5 (w=32, ab=5, g_f6_vnext[32] w256_u32_t): solve_cheq2_f6 D8 = 26,584,645,632/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (w=64, ab=6, g_ext_reach/valid[64] w256_u64_t): D2+D3+D5+D6+D8 = 36,538,552,960/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab5] p1_mem_r8_ab5 (w=8, ab=5, g_f6_stk_su[32] w256_u8_t): solve_cheq2_f6 D8 = 26,584,645,632/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (w=8, ab=6, g_ext_stk_su[64] w256_u8_t): D2b+D3b+D5+D6 = 31,001,982,976/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab12] p1_mem_w256_ab12 (w=256, ab=12, g_c_A38, g_c_A39, g_ep0..2[4096] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed multi-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories, 0 u8 core bank!): D8 wr_core_slot RMW = 640/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab4] p1_mem_w256_ab4 (w=256, ab=4, g_r13_r12_union[16] & g_s3_union[16] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed multi-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D2a+D3b+D7 = 2,684,403,712/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab7] p1_mem_w256_ab7 (w=256, ab=7, g_r11_r10_union[128] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed multi-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D5+D6 = 393,216/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_mem_w32_ab5 (w=32, ab=5, g_f6_vnext[32] w256_u32_t): solve_cheq2_f6 D8 = 4,096/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (w=64, ab=6, g_ext_reach/valid[64] w256_u64_t): D2+D3+D5+D6+D8 = 5,605,776,000/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab5] p1_mem_w8_ab5 (w=8, ab=5, g_f6_stk_su[32] w256_u8_t): solve_cheq2_f6 D8 = 53,169,291,392/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (w=8, ab=6, g_ext_stk_su[64] w256_u8_t): D2b+D3b+D5+D6 = 62,003,965,952/win.
[LEDGER-CITE:MEM_P2_FIXED_WIRE] Fixed-Wiring 8 B Tuple Batcher Odd-Even Mergesort vs Stationary 20 B Cores (collision-gates-v3): Phase-2 Odd-Even sorts ONLY 8 B (64-bit) (key32=A38, payload32=(A39_lo16<<14)|(is_core<<13)|idx13) tuples inside g_draw_k/p[8192] and g_mrg_k/p[16384] at compile-time-determined fixed addresses (strictly ascending CEs: 1 x int32_ucompare [125g] + 1 x int32_select [96g] + 6 x int32_xor [192g] + 2 x int32_and [64g] = 477 g/CE in p2_int32_ucompare/select/xor/and, 0 dynamic RAM ops in A3); the stationary 20 B (5 x u32 = A38 + A39 + 96-bit epoch96) core records (g_c_A38, g_c_A39, g_ep0..2, ab=12 ONLY, 0 u8 bank!) never move in Phase 2 and are fetched ONLY on <= CAP_A48=2/subwin matches via explicitly priced addressed-read row p2_mem_r256_ab12 (plus 3 x rd_ep0..2 on CAP_G1_MACRO=1/macro lossless epoch96 regeneration in A4_macro_regen_k6), while the one-time end-of-Phase-1 full 20 B sort (phase1_sort_core_chunks_asc) explicitly bills all RMWs in p1_sort_mem_r256/w256_ab12.

### 4.4 Direct Circuit Exhibits, Narrow-Width Stock Mapping, Epoch-96 Regeneration & Exact Arithmetic Sums
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates; (2) w-bit conditional write-enable mux = 3*w gates (wb term); (3) 1-hot branch/guard decode = 3 gates/site (dc term); (4) K_f-site call-frame mux + caller return-destination enables for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a [arg mux] + 3*K_f*W_r [K_f return-destination write-enable 2:1 MUXes: each caller site k in 1..K_f latches W_r return bits via MUX2(ret_en_k, ret_bus, prev_k) = 3*W_r gates] + 3*K_f [1-hot caller-id decode/enable] gates/call (3 gates if K_f==1). Every Phase-2 Batcher Odd-Even CE operates on 8 B (64-bit) (key32, payload32) tuples using 100% stock integer caps (477 g/CE, zero custom comparator circuits).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer comparisons (100% unsigned u32/u64/u16/u8): r40_b31_routeB_twophase_v18.c contains zero signed integer types; every loop counter, cap check, Odd-Even comparison, and DFS stack depth uses strictly unsigned types, billed 100% under stock int32_ucompare (125g) and int64_ucompare (253g).
[LEDGER-CITE:NARROW_WIDTH_EXACT] Exact fixed-width stock integer caps (collision-gates-v3): narrow int8_* and int16_* rows strictly correspond 1-to-1 to explicit uint8_t (bw_b0_scalar, ADJ_PAIR_CHK _c0/_c1) and uint16_t (bw_lsb_step_u, bw_lsb_rev_step_u, Round-39 low 16-bit half a39_lo16, ADJ_PAIR_CHK _h0/_h1) operations in r40_b31_routeB_twophase_v18.c.
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct sum: 3*6,580,867,354,704 (dc) + 3*178,327,337,504,096 (wb) + 12,079,880,148,483 (frames @ 3*(K_f-1)*W_a+3*K_f*W_r+3*K_f) = 566,804,494,724,883 gates/win across P1_G_WIN=1957571798739704890876.
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-macro-window direct sum: 3*276,304,233,304 (dc) + 3*5,610,176,508,704 (wb) + 6,513,306,420 (frames @ 3*(K_f-1)*W_a+3*K_f*W_r+3*K_f) = 17,665,955,532,444 gates/macro across R40_G_MACRO=38720059190552804982784 (includes A4_macro_regen_k6 epoch96 replay dc=15,640,298,320, wb=566,727,275,040, and 256-byte fixed-destination output write 2,080 wb bits at CAP_G1_MACRO=1/macro).
[LEDGER-CITE:P2_REGEN_DERIV] Exact Phase-2 Epoch-96 Regeneration Derivation (CAP_G1_MACRO=1 x R40_G_MACRO=38720059190552804982784 capped G1 hits): each capped G1 hit invokes regenerate_core_from_epoch96() replaying <= P1_EPOCH_MBS=2,048 micro-batches (524,288 outer trials, 2,048 compress40_reg CTR calls + 128 k6 confirm calls = 2,176 target_compressions/hit) with tight zero-clipping caps RG_B0=409,600, RG_BWF=1,650,000, RG_BWX=340,000, RG_EQ13=192 (1,572,864 DFS iters), RG_F13=32, RG_EQ12=16, RG_F12=32 (==P1_CAP_I12), RG_EQ10=64 (==P1_CAP_I11), RG_S3C=40 (Cohort-B max=38/40,000), RG_CH2=64, and exact RG_R5=1 solve_cheq2_f6 call via 6-bit r5_idx packed inside epoch96 -> 30,282,507,361,942 gates/hit (1.957% of B_MACRO_P2=1,547,165,025,582,158 g); all primitives, dc=15,640,298,320, wb=566,727,275,040, frames, and target_compressions are summed into the p2_* rows and target_compressions.

---

## 5. Multi-Root `CAP = (32, 64, 64)` `H4_v18 = 93.767576 b`, `H11` Deterministic CTR Seeding, `288`-Core Unmodified 40R FIPS Panel (`H3/H5/H6/H9/H10` — Strictly Distribution-Free Order-Stat LCBs, `0` Data-Derived Empirical-Bernstein Bounds), Fixed-Bound Sensitivity & Supporting `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_v18` (`declared factorization/transfer heuristic; chain point estimate 92.97 b; charged 93.767576 b`) & `H11-p1-ctr-seeding`

`H4-phase1-core` is explicitly declared as a **declared factorization/transfer heuristic; chain point estimate `92.97 b`; charged `93.767576 b`**. Unlike earlier single-root (`CAP = 1`) designs, `r40_b31_routeB_twophase_v18.c` implements real multi-root loops `P1_CAP_I12 = 32`, `P1_CAP_I11 = 64`, `P1_CAP_I10 = 64`, and `H4_v18` charges the **measured `CAP = (32, 64, 64)` Empirical-Bernstein 99% bounds** (never unconditional `|F_12|/|F_11|/|F_10|` counts!). Explicitly disclosed transfer premises inside declared `H4`: (i) the `1B` `F_12|F_13`, `100M` `F_11|F_12`, `1B` `F_10|F_11`, and live `verify_r40_h4_f10_live.py` (`458,752` states) diagnostics sample synthetic conditioned-parent ensembles (independent bridge words + exact upstream equation); equivalence to genuine full-tree production states is part of declared `H4` (NOT an unconditional proof); (ii) Cohort-B (`N_B = 40,000`, `EB97.5 = 0.501692 b`) measures the per-`CE5`-tid Stage-3 mark; transfer across multi-root `F_10` siblings is part of declared `H4`.

| Sequential Full-32-Bit Link | Charged (b) | Measured `R40-SUPER-7 + 25b-CG` Receipt (`CAP = 32/64/64`) |
|---|---:|---|
| `1. F_13(32b)` | `18.790547` | Exact `9,472 / 2^32` (`3` affine sheets `8,192+1,024+256`). Direct `1.100 T`-trial `25b-CG` GPU census: `2,429,047` roots = `18.78804 b` vs exact `18.79055 b` (`CAP_I13 = 8` keeps `100%`). |
| `2. F_12(32b) \| F_13(32b)` (`CAP_I12=32`) | `16.173500` | Direct `1B`-state `R40-SUPER-7` `F_12|F_13` participant audit (`bad = 0`): unclipped `15,533 / 10^9` (`15.9743 b` vs exact `16.0000 b`, `3,364` tids); **`CAP_I12 = 32`**: `sum = 15,201`, `sum2 = 153,627`, retention `97.86%` (`+0.0312 b` cap loss), `n_eff = 1,504.1`, **`EB99 = 16.1735 b`** (verified live in `verify_h4_protocol_and_witnesses.py`). |
| `3. eq11 + F_11(32b) \| F_12(32b)` (`CAP_I11=64`) | `10.938500` | Direct `100M`-state `R40-SUPER-7` `F_11|F_12` participant audit (`bad = 0`): unclipped `55,983 / 10^8` (`10.8027 b` vs exact `10.7462 b`, `gt65k = 6`); **`CAP_I11 = 64`**: `sum = 54,678`, retention `97.67%` (`+0.0341 b` cap loss), `n_eff = 3,688.6`, **`EB99 = 10.9385 b`**. |
| `4. eq10 + F_10(32b) \| F_11(32b)` (`CAP_I10=64`) | `15.159100` | Direct `1B`-state `R40-SUPER-7` `F_10|F_11` participant audit (`bad = 0`): unclipped `31,422 / 10^9` (`14.9579 +- 0.0369 b`, `z = +1.01`, `4,400` tids, `gt65k = 182`); **`CAP_I10 = 64`**: `sum = 30,474`, retention `96.98%` (`+0.0442 b` cap loss; vs `CAP32` `29,036`, `0.1139 b` loss; vs `CAP1` `4,388`, `2.8401 b` loss), `n_eff = 1,778.7`, **`EB99 = 15.1591 b`**. Organizer-run live diagnostic `verify_r40_h4_f10_live.py` (`458,752` states, `0` `elapsed_ms`, `2x` byte-identical): `roots = 18` (`14.6374 b`), `tids = 3` (`17.2224 b`), `c32 = 18` (`s2 = 258`, `clip32 = 0`), `c64 = 18` (`s2 = 258`, `clip64 = 0`), `cap = 0`, `bf = 0`. |
| `5. Stage-3 Multi-Root (cap=32, B_TUP=64)` | `0.501692` | **GENUINE FULL-TREE `R40-SUPER-7 + 25b-CG` COHORT B ALONE (`N_B = 40,000` independent real `CE5` tids across `10` disjoint shards, `7.741 B` trials, `DEFF = 1.00`, `bad_alg = 0`, ZERO Cohort A pooling; `015d4084ce6224c1`, `1b41fb637d7f75d6`):** `E[min(K_32, 64)] = 31,665 / 40,000 = 0.791625` (`0.337111 b` point, `S2 = 893,903`, `n_eff = 1121.68`), **`EB97.5(Bonf) = 0.501692 b`** (`0 / 116,342` `scan_ch_s0_all` overflows, `max calls_filt = 38 <= RG_S3C = 40`). Separate Bernoulli `P(K_32 >= 1) = 3,016 / 40,000` (`3.7293 b`, `CP95 = 3.7712 b`, `CP97.5 = 3.7793 b`). |
| `6. R5 (w6)` | `0.000000` | Exact `Z_{2^32}` partition (`E = 1.0`, `<= 2^25` leaves, `<= 207,692,541` iters; `P1_W6_DFS_ITERS = 207,692,544` exhaustive, `0` clipping). |
| `7. F_6(32b)` | `32.004238` | Axis-B conditional binomial (`3,051` real `r7` states x `131,072` roots = `399,900,672` `R5` roots, `beta_R = 0.99941 +- 0.00007`), `Bonf alpha = 0.025 (z = 1.96)` UCL `32.004238 b`. |
| **Measured Link Subtotal + Reserve** | **`93.767576`** | **`93.567576 b` + `+0.200000 b` conservative reserve (`lam_LCB = 31915.7121`).** |

**`H11-p1-ctr-seeding` (Declared Heuristic for Deterministic Phase-1 CTR Seeding & `AL13` Hoisting):** Each Phase-1 micro-batch derives `(u0..u4, u5_base)` via `compress40_reg(g_p1_key, ctr)` with unique `(P1_CTR_DOM0 = 0x52343056, P1_CTR_DOM1 = 0x31385031, win_lo, win_hi, sub, blk, mb)` and evaluates `256` consecutive `AL13 = u5_base + j`. Under `H11`, these CTR outputs behave as pseudorandom uniform seeds across micro-batches and yield the same Phase-1 core rate as fresh oracle draws (`h11_ctr_kat_ok = 1` on `256/256` organizer trials in `verify_r40_b31_routeB.py`, plus live C KAT `h11_ctr_mb_ok = 1`). Fixed-bound sensitivity matches `H4` (`+0.08 b` -> `0.385181 >= 0.39`, drops below `0.39` at **`+0.0568 b`**; work to restore `0.39` in a different program: `+0.20 b -> 110.1876 b`).

#### Exact `H4` & `H11` Sensitivity Under FIXED Submitted Bounds (`P1_G_WIN`, `R40_G_MACRO` Fixed) vs Re-Budgeted Work (Different Program)
Under **FIXED submitted bounds**, primary distribution-free 1F Order-Stat `p_os = 0.402000` drops below `0.39` at **`eps* = +0.0568 b`**:

| Adverse Shift `eps` in `H4` / `H11` | `H4_eff` | Certified `p_os` (1F) Under **FIXED Submitted Bounds** | Work `time_log2` to Restore `0.39` (**Different Program**) |
|---|---:|---|---:|
| `+0.00 b` | `93.77 b` | `0.402000` (PASS (>= 0.39)) | `110.1411 b` |
| `+0.05 b` | `93.82 b` | `0.391433` (PASS (>= 0.39)) | `110.1411 b` |
| `+0.08 b` | `93.85 b` | `0.385181` (**BELOW 0.39**) | `110.1484 b` |
| `+0.10 b` | `93.87 b` | `0.381049` (**BELOW 0.39**) | `110.1548 b` |
| `+0.13 b` | `93.90 b` | `0.374908` (**BELOW 0.39**) | `110.1645 b` |
| `+0.15 b` | `93.92 b` | `0.370851` (**BELOW 0.39**) | `110.1710 b` |
| `+0.20 b` | `93.97 b` | `0.360840` (**BELOW 0.39**) | `110.1876 b` |
| `+0.50 b` | `94.27 b` | `0.304800` (**BELOW 0.39**) | `110.2954 b` |
| `+1.00 b` | `94.77 b` | `0.226678` (**BELOW 0.39**) | `110.5081 b` |
| `+2.00 b` | `95.77 b` | `0.120591` (**BELOW 0.39**) | `111.0620 b` |

#### Axis-B (`R5`-Subspace `F_6`) Disjoint Bit-Interval Audit
| Disjoint Bit Interval | `d_j` | `y_j` | `n_j` | Deficit | Per-Bit Rate |
|---|---:|---:|---:|---:|---:|
| `0->4` | `4` | `24,998,501` | `399,900,672` | `-0.0003 b` | `0.99993` |
| `4->8` | `4` | `1,606,866` | `24,998,501` | `-0.0405 b` | `0.98988` |
| `8->12` | `4` | `95,839` | `1,606,866` | `+0.0675 b` | `1.01687` |
| `12->16` | `4` | `5,200` | `95,839` | `+0.2040 b` | `1.05101` |
| `16->18` | `2` | `1,335` | `5,200` | `-0.0383 b` | `0.98084` |
| `18->20` | `2` | `343` | `1,335` | `-0.0394 b` | `0.98028` |
| `20->22` | `2` | `143` | `343` | `-0.7378 b` | `0.63110` |

### 5.2 Organizer-Executed Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Binding (`verify_binding_path_v1.py`)
Verified on genuine `R40-SUPER-7 + 25b-CG` core `U2#0` across `256 x 64 = 16,384` fresh standard-IV Block-0 messages (`back_solve_ok = core_agree = tail_agree = 16,384 / 16,384`, `self_test_binding_ok = 256 / 256`).

### 5.3 Homogeneous 3-Cohort `288`-Core `R40-SUPER-7 + 25b-CG` FIPS-180-4 Tail Panel (`H3, H5, H6, H9, H10` — Strictly Distribution-Free Order-Stat LCBs ONLY, `0` Data-Derived Empirical-Bernstein Bounds, Conditional on Declared `H6`)
1. **Homogeneous 3-Cohort `288`-Core Panel (`96 U0 [0.00b] + 96 U1 [4.52b] + 96 U2 [8.35b]`, canonical SHA-256 `43a6e7564883a8d2e1ee712efd1fe44a2230a13d401238a0316ba385add48e2f`, verified live by `verify_h6_panel_provenance.py`; the panel replay is a provenance check only and no holdout is claimed or inferred from it.):**
   - **Explicit `H6` Archived-Panel Frame/Mixture Disclosure:** The archived `288` rows (`96 U0 + 96 U1 + 96 U2`) do NOT carry a separate external random row-selection frame or 1/3-mixture sampling receipt; accordingly, the Order-Stat LCBs below (`os_lcb_99_1f`, `strat_os_lcb_99_1f`, `u2_os_lcb_99_1f`) are **strictly conditional on declared `H6`** (NEVER claimed as an unconditional holdout or unconditional population bound) and are corroborated by live organizer-seed 6-core unmodified FIPS-180-4 recomputation (`recomp_cores = 6`, `2/cohort`, `recomp_biject_err = 0`, `recomp_r40_hits = 12`) inside `verify_h6_panel_provenance.py`.
   - `N_R = 16,000` fresh `25b-CG` Carry-DP (`non_apm = 0, bad_v64 = 0, clip20 = 0`): `mean = 13.301153x`, `sd = 0.412914`, `EB995 = 13.272377x (+3.7304 b)`. Same-core `R_i` across `288` real Phase-1 cores: `mean = 13.284999x`, `sd = 0.42397` (`z = -0.64`).
   - **25b-FLOAT (`r40 = 147,053`, `F_25 = 18,298 = 0.124431`):** `mean_p = 2^-28.003948` (`U0 = 27.99973 b, U1 = 28.01737 b, U2 = 28.00355 b`), `ANOVA F(2, 285) = 0.9731`, predeclared `Delta_eq = +-0.10 b` Welch TOST 90% CI **`[-0.01857, +0.02620] b`** (**`tost90_max_b = 0.026205 b <= 0.10 b`** PASS!). Paired `25b-FLOAT - PINNED` = **`-0.004938 +- 0.007612 b`** (`t = -0.65`).
2. **Strictly Distribution-Free One-Factor Same-Core `99.0%` Order-Stat LCBs (`0` Data-Derived Empirical-Bernstein Bounds), Exact Jensen Concavity + Law of Total Variance (`H3`), and Cauchy-Schwarz `r = -1.00` Floor:**
   - Directly evaluates `hat_g_1(c_i) = 1 - exp(-fac * R_i * hat_p_fl_i)` on each of the `288` matched real cores (`ZERO` `H3/H9` independence premise!).
   - **Exact Per-Core Monte Carlo Conservation (Jensen Concavity & Exact Law of Total Variance):** Each core's Tower-Law estimator `hat_p_fl_i` is unbiased (`E[hat_p_fl_i | c_i] = p_fl_i`) on an independent RNG seed `rng_fl`, and `f(p) = 1 - exp(-fac * R_i * p)` is strictly concave (`f''(p) < 0`). By **Jensen's inequality alone**, **`E[hat_g_1] = E[E[f(hat_p_fl) | C]] <= E[f(p_fl)] = E[g_1(C)]`** unconditionally at ANY per-core sample size. By the exact Law of Total Variance, **`Var(hat_g_1) = Var(E[hat_g_1 | C]) + E[Var(hat_g_1 | C)]`** (no data-derived Empirical-Bernstein bound is used anywhere in `v18`!).
   - **Pooled `n = 288` Distribution-Free `99.0%` Order-Stat LCB (`alpha = 0.01`, `min hat_g_(1) = 0.000016`, conditional on `H6`):** **`os_lcb_99_1f = 0.402000 >> 0.39`**.
   - **Stratified `96/96/96` Equal-Mixture Distribution-Free `99.0%` Order-Stat LCB (`alpha/3` Bonferroni across `U0, U1, U2`, conditional on `H6`):** **`strat_os_lcb_99_1f = 0.396541 >> 0.39`**.
   - **`U2`-only (`n = 96`, highest-depth cohort alone, conditional on `H6`):** **`u2_os_lcb_99_1f = 0.392243 >> 0.39`**.
   - **Joint Correlation & Mathematical Cauchy-Schwarz `r = -1.00` Floor:** Observed `Pearson r = +0.036225` (`r_L99 = -0.101213`); even at `r = -1.00` (`E[R*p] >= 4.925437e-08`), **`cs_floor_1f = 0.471606 >> 0.39`**.
   - **Marked-Poisson Composition (`H10-marked-poisson-composition`):** With `M ~ Poisson(lam_LCB)` distinct Phase-1 cores (`P(M > 32,768) = 1.000e-06`), exact finite-sample Le Cam Poisson approximation TV error is `<= sum p_i^2 <= 5.203e-13` and 64-bit `(A38, A39)` birthday dedup collision probability is `<= M_max^2 / 2^65 = 2.910e-11` (both `<< 1e-9`), yielding `P(success) >= 1 - exp(-lam_LCB * q_LCB) - EPS_CAP_TOTAL >= 0.402000 >> 0.39`.
3. **Fresh-Coin Runtime Cap-Loss Charge (`EPS_CAP_TOTAL = 5.00e-5`, `H7` + `H8`):**
   - `p2_markov = 3.815e-06 (CAP_A48=2) + 3.052e-05 (CAP_G1_MACRO=1 @ K_MACRO=262,144) + 3.814e-06 (Odd-Even adj sep) = 3.815e-05`; `P(Pois > 32,768) = 1.000e-06`; `H8` Bernstein at `1.0x mu_decl` (`W = 1.70B, B' = 8,192`) `= 0.000e+00` => total `3.915e-05 < 5.00e-5` (`alpha = 1e-6` NOT inside `EPS_CAP_TOTAL`).
   - `H8` fixed-bound sensitivity (`W = 1.70B, B' = 8,192`): `1.25x mu_decl -> exp(-6357.1)`, `1.50x mu_decl -> exp(-589.9) = 6.441e-257`; drops below `0.39` only above **`1.606x mu_decl`**.
4. **Fixed-Bound Sensitivity Table (`H1, H2, H3/H5, H9` — `P1_G_WIN, R40_G_MACRO` Fixed vs Different Program):**
   - Drops below `0.39` at **`eps* = +0.0568 b` (`-3.86%`)** (`R_c = 1` pinned fallback requires `113.3232 b`):

| Adverse Shift `eps` in `H1, H2, H3/H5, H9` | Certified `p_os` (1F) Under **FIXED Submitted Bounds** | Work `time_log2` to Restore `0.39` (**Different Program**) |
|---|---:|---:|
| `+0.0000 b` (`-0.00%`) | `0.402000` (PASS (>= 0.39)) | `110.1411 b` |
| `+0.0500 b` (`-3.41%`) | `0.391433` (PASS (>= 0.39)) | `110.1411 b` |
| `+0.0800 b` (`-5.39%`) | `0.385181` (**BELOW 0.39**) | `110.1571 b` |
| `+0.1000 b` (`-6.70%`) | `0.381049` (**BELOW 0.39**) | `110.1709 b` |
| `+0.1200 b` (`-7.98%`) | `0.376948` (**BELOW 0.39**) | `110.1848 b` |
| `+0.1520 b` (`-10.00%`) | `0.370447` (**BELOW 0.39**) | `110.2071 b` |
| `+0.2000 b` (`-12.94%`) | `0.360841` (**BELOW 0.39**) | `110.2409 b` |
| `+0.5000 b` (`-29.29%`) | `0.304801` (**BELOW 0.39**) | `110.4592 b` |
| `+1.0000 b` (`-50.00%`) | `0.226679` (**BELOW 0.39**) | `110.8487 b` |

Raw verbatim `288`-core `R40-SUPER-7 + 25b-CG` exact FIPS-180-4 panel (`N_0 = 131072, B = (2048, 32, 16), denom = 137438953472`, `valid_w15=64 & non_apm=0` on `288/288` cores; canonical SHA-256 `43a6e7564883a8d2e1ee712efd1fe44a2230a13d401238a0316ba385add48e2f`):
```json
{"i":0,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":190310,"rng":"0xbe5d8be0244a7c15","R":13.37444267,"ps3":32768,"pr40":513,"pf25":54,"fs3":32258,"fr40":490,"ff25":63}
{"i":1,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":421940,"rng":"0x5c950599a394f82a","R":13.32778961,"ps3":31743,"pr40":495,"pf25":64,"fs3":35637,"fr40":556,"ff25":63}
{"i":2,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":723492,"rng":"0xfacc7f5322df743f","R":12.60329861,"ps3":32365,"pr40":506,"pf25":67,"fs3":31764,"fr40":472,"ff25":64}
{"i":3,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":741345,"rng":"0x9903f90ca229f054","R":12.89902936,"ps3":34320,"pr40":543,"pf25":56,"fs3":31614,"fr40":514,"ff25":61}
{"i":4,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":754498,"rng":"0x373b72c621746c69","R":13.54348169,"ps3":33142,"pr40":526,"pf25":72,"fs3":33044,"fr40":526,"ff25":67}
{"i":5,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":999730,"rng":"0xd572ec7fa0bee87e","R":12.52882339,"ps3":31312,"pr40":471,"pf25":54,"fs3":32743,"fr40":457,"ff25":57}
{"i":6,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":124922,"rng":"0x73aa663920096493","R":13.85811237,"ps3":30847,"pr40":507,"pf25":61,"fs3":33848,"fr40":551,"ff25":72}
{"i":7,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":152223,"rng":"0x11e1dff29f53e0a8","R":12.73269807,"ps3":35992,"pr40":577,"pf25":55,"fs3":31376,"fr40":530,"ff25":71}
{"i":8,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":215135,"rng":"0xb01959ac1e9e5cbd","R":14.15277778,"ps3":33438,"pr40":520,"pf25":65,"fs3":32595,"fr40":473,"ff25":56}
{"i":9,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":722071,"rng":"0x4e50d3659de8d8d2","R":13.92591935,"ps3":29963,"pr40":525,"pf25":69,"fs3":33104,"fr40":561,"ff25":80}
{"i":10,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":910782,"rng":"0xec884d1f1d3354e7","R":13.90415878,"ps3":33273,"pr40":476,"pf25":57,"fs3":31464,"fr40":430,"ff25":54}
{"i":11,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":1443612,"rng":"0x8abfc6d89c7dd0fc","R":13.48046875,"ps3":28847,"pr40":431,"pf25":71,"fs3":33008,"fr40":529,"ff25":62}
{"i":12,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":86550,"rng":"0x28f740921bc84d11","R":12.97176847,"ps3":32454,"pr40":513,"pf25":56,"fs3":32006,"fr40":498,"ff25":59}
{"i":13,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":140534,"rng":"0xc72eba4b9b12c926","R":12.57376499,"ps3":32475,"pr40":522,"pf25":86,"fs3":32750,"fr40":515,"ff25":48}
{"i":14,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":148281,"rng":"0x656634051a5d453b","R":13.07125947,"ps3":33380,"pr40":553,"pf25":70,"fs3":31356,"fr40":459,"ff25":58}
{"i":15,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":526973,"rng":"0x039dadbe99a7c150","R":13.45430871,"ps3":32927,"pr40":479,"pf25":60,"fs3":32254,"fr40":523,"ff25":69}
{"i":16,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":605567,"rng":"0xa1d5277818f23d65","R":13.21666864,"ps3":34207,"pr40":535,"pf25":68,"fs3":35093,"fr40":584,"ff25":60}
{"i":17,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":1082086,"rng":"0x400ca131983cb97a","R":13.59686711,"ps3":35908,"pr40":553,"pf25":68,"fs3":32835,"fr40":492,"ff25":60}
{"i":18,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":22973,"rng":"0xde441aeb1787358f","R":13.1666568,"ps3":32095,"pr40":512,"pf25":67,"fs3":32816,"fr40":506,"ff25":76}
{"i":19,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":72775,"rng":"0x7c7b94a496d1b1a4","R":14.02097143,"ps3":32584,"pr40":445,"pf25":56,"fs3":32816,"fr40":491,"ff25":69}
{"i":20,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":75956,"rng":"0x1ab30e5e161c2db9","R":13.52249053,"ps3":30846,"pr40":467,"pf25":61,"fs3":34475,"fr40":517,"ff25":78}
{"i":21,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":112426,"rng":"0xb8ea88179566a9ce","R":12.93426452,"ps3":28653,"pr40":427,"pf25":56,"fs3":33644,"fr40":477,"ff25":71}
{"i":22,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":152701,"rng":"0x572201d114b125e3","R":12.6966935,"ps3":31579,"pr40":474,"pf25":63,"fs3":36621,"fr40":618,"ff25":73}
{"i":23,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":197820,"rng":"0xf5597b8a93fba1f8","R":12.86015428,"ps3":32958,"pr40":507,"pf25":66,"fs3":33295,"fr40":487,"ff25":62}
{"i":24,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":239597,"rng":"0x9390f54413461e0d","R":14.11926886,"ps3":34098,"pr40":542,"pf25":56,"fs3":34252,"fr40":512,"ff25":64}
{"i":25,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":382919,"rng":"0x31c86efd92909a22","R":14.14993687,"ps3":35692,"pr40":570,"pf25":57,"fs3":31052,"fr40":497,"ff25":56}
{"i":26,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":412845,"rng":"0xcfffe8b711db1637","R":13.08027541,"ps3":33079,"pr40":525,"pf25":69,"fs3":33399,"fr40":519,"ff25":69}
{"i":27,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":423536,"rng":"0x6e3762709125924c","R":13.33491162,"ps3":32015,"pr40":484,"pf25":46,"fs3":33342,"fr40":507,"ff25":60}
{"i":28,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":424286,"rng":"0x0c6edc2a10700e61","R":12.62111348,"ps3":30830,"pr40":460,"pf25":60,"fs3":32898,"fr40":513,"ff25":71}
{"i":29,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":650308,"rng":"0xaaa655e38fba8a76","R":13.96468592,"ps3":34105,"pr40":549,"pf25":77,"fs3":32223,"fr40":511,"ff25":61}
{"i":30,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":15954,"rng":"0x48ddcf9d0f05068b","R":13.37978417,"ps3":32786,"pr40":537,"pf25":76,"fs3":34102,"fr40":558,"ff25":70}
{"i":31,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":107936,"rng":"0xe71549568e4f82a0","R":12.65758168,"ps3":30672,"pr40":541,"pf25":53,"fs3":32801,"fr40":516,"ff25":54}
{"i":32,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":438994,"rng":"0x854cc3100d99feb5","R":13.51379025,"ps3":34406,"pr40":551,"pf25":62,"fs3":34255,"fr40":555,"ff25":57}
{"i":33,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":598633,"rng":"0x23843cc98ce47aca","R":13.79955808,"ps3":33954,"pr40":531,"pf25":63,"fs3":32367,"fr40":534,"ff25":65}
{"i":34,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":724618,"rng":"0xc1bbb6830c2ef6df","R":13.33274148,"ps3":30499,"pr40":494,"pf25":58,"fs3":30914,"fr40":475,"ff25":69}
{"i":35,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":730768,"rng":"0x5ff3303c8b7972f4","R":13.47131471,"ps3":32076,"pr40":499,"pf25":46,"fs3":33760,"fr40":507,"ff25":62}
{"i":36,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":169488,"rng":"0xfe2aa9f60ac3ef09","R":12.59927399,"ps3":33426,"pr40":534,"pf25":66,"fs3":31365,"fr40":473,"ff25":63}
{"i":37,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":189912,"rng":"0x9c6223af8a0e6b1e","R":13.31236683,"ps3":32563,"pr40":516,"pf25":70,"fs3":35988,"fr40":566,"ff25":73}
{"i":38,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":687084,"rng":"0x3a999d690958e733","R":14.19862689,"ps3":30304,"pr40":470,"pf25":66,"fs3":33540,"fr40":527,"ff25":60}
{"i":39,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":856159,"rng":"0xd8d1172288a36348","R":12.77278646,"ps3":32595,"pr40":513,"pf25":68,"fs3":33466,"fr40":529,"ff25":61}
{"i":40,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":1088228,"rng":"0x770890dc07eddf5d","R":13.40942629,"ps3":33738,"pr40":554,"pf25":51,"fs3":32105,"fr40":487,"ff25":68}
{"i":41,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":1131253,"rng":"0x15400a9587385b72","R":13.17016848,"ps3":30155,"pr40":440,"pf25":59,"fs3":33114,"fr40":510,"ff25":59}
{"i":42,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":389867,"rng":"0xb377844f0682d787","R":13.29316604,"ps3":31643,"pr40":498,"pf25":65,"fs3":33365,"fr40":497,"ff25":57}
{"i":43,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":493255,"rng":"0x51aefe0885cd539c","R":13.04008838,"ps3":31732,"pr40":461,"pf25":59,"fs3":33171,"fr40":511,"ff25":71}
{"i":44,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":746359,"rng":"0xefe677c20517cfb1","R":12.85667219,"ps3":33307,"pr40":525,"pf25":53,"fs3":32186,"fr40":492,"ff25":57}
{"i":45,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":808228,"rng":"0x8e1df17b84624bc6","R":13.69649621,"ps3":32899,"pr40":500,"pf25":65,"fs3":35015,"fr40":542,"ff25":73}
{"i":46,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":975623,"rng":"0x2c556b3503acc7db","R":13.53701073,"ps3":32279,"pr40":466,"pf25":68,"fs3":36019,"fr40":586,"ff25":76}
{"i":47,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":996353,"rng":"0xca8ce4ee82f743f0","R":14.03925979,"ps3":33751,"pr40":501,"pf25":60,"fs3":31536,"fr40":496,"ff25":61}
{"i":48,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":352042,"rng":"0xbd920437be3047e5","R":13.9068024,"ps3":31971,"pr40":467,"pf25":58,"fs3":32406,"fr40":509,"ff25":66}
{"i":49,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":508266,"rng":"0x5bc97df13d7ac3fa","R":13.45675505,"ps3":32698,"pr40":510,"pf25":62,"fs3":33814,"fr40":527,"ff25":53}
{"i":50,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":774341,"rng":"0xfa00f7aabcc5400f","R":13.24454506,"ps3":31093,"pr40":485,"pf25":66,"fs3":30725,"fr40":502,"ff25":59}
{"i":51,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":844582,"rng":"0x983871643c0fbc24","R":13.04175545,"ps3":31206,"pr40":501,"pf25":65,"fs3":32709,"fr40":470,"ff25":54}
{"i":52,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1012895,"rng":"0x366feb1dbb5a3839","R":13.54111427,"ps3":34296,"pr40":521,"pf25":71,"fs3":33072,"fr40":509,"ff25":70}
{"i":53,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1653009,"rng":"0xd4a764d73aa4b44e","R":13.09158973,"ps3":32837,"pr40":507,"pf25":76,"fs3":34364,"fr40":545,"ff25":75}
{"i":54,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1759529,"rng":"0x72dede90b9ef3063","R":13.16792929,"ps3":32574,"pr40":535,"pf25":61,"fs3":33134,"fr40":525,"ff25":74}
{"i":55,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1891729,"rng":"0x1116584a3939ac78","R":13.07800663,"ps3":33770,"pr40":491,"pf25":67,"fs3":30956,"fr40":479,"ff25":59}
{"i":56,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":97272,"rng":"0xaf4dd203b884288d","R":13.08919271,"ps3":32532,"pr40":519,"pf25":66,"fs3":32346,"fr40":536,"ff25":67}
{"i":57,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":123663,"rng":"0x4d854bbd37cea4a2","R":13.76657197,"ps3":32009,"pr40":482,"pf25":54,"fs3":34094,"fr40":543,"ff25":75}
{"i":58,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":174720,"rng":"0xebbcc576b71920b7","R":13.0670129,"ps3":31562,"pr40":497,"pf25":78,"fs3":34506,"fr40":549,"ff25":63}
{"i":59,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":224482,"rng":"0x89f43f3036639ccc","R":13.29424617,"ps3":31796,"pr40":503,"pf25":60,"fs3":34482,"fr40":513,"ff25":72}
{"i":60,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":271407,"rng":"0x282bb8e9b5ae18e1","R":13.87038352,"ps3":32144,"pr40":488,"pf25":48,"fs3":32679,"fr40":448,"ff25":48}
{"i":61,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":535053,"rng":"0xc66332a334f894f6","R":13.74640941,"ps3":32501,"pr40":519,"pf25":64,"fs3":35431,"fr40":507,"ff25":61}
{"i":62,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":597182,"rng":"0x649aac5cb443110b","R":13.05932371,"ps3":32229,"pr40":457,"pf25":53,"fs3":34400,"fr40":576,"ff25":78}
{"i":63,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":1048769,"rng":"0x02d22616338d8d20","R":13.53073706,"ps3":31016,"pr40":461,"pf25":53,"fs3":35297,"fr40":536,"ff25":68}
{"i":64,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":49238,"rng":"0xa1099fcfb2d80935","R":13.59268466,"ps3":35547,"pr40":567,"pf25":66,"fs3":34680,"fr40":541,"ff25":67}
{"i":65,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":239985,"rng":"0x3f4119893222854a","R":13.15441525,"ps3":35228,"pr40":544,"pf25":65,"fs3":34470,"fr40":550,"ff25":76}
{"i":66,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":250801,"rng":"0xdd789342b16d015f","R":12.98133681,"ps3":33698,"pr40":550,"pf25":73,"fs3":31177,"fr40":475,"ff25":53}
{"i":67,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":453251,"rng":"0x7bb00cfc30b77d74","R":12.99366714,"ps3":32309,"pr40":519,"pf25":69,"fs3":32587,"fr40":464,"ff25":57}
{"i":68,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":696767,"rng":"0x19e786b5b001f989","R":13.61071654,"ps3":31015,"pr40":503,"pf25":56,"fs3":31623,"fr40":520,"ff25":60}
{"i":69,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":759608,"rng":"0xb81f006f2f4c759e","R":14.09061316,"ps3":32955,"pr40":517,"pf25":62,"fs3":33238,"fr40":518,"ff25":66}
{"i":70,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":1081166,"rng":"0x56567a28ae96f1b3","R":13.55235953,"ps3":31487,"pr40":496,"pf25":51,"fs3":32094,"fr40":459,"ff25":64}
{"i":71,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":1108464,"rng":"0xf48df3e22de16dc8","R":13.07413984,"ps3":32309,"pr40":541,"pf25":60,"fs3":31766,"fr40":489,"ff25":62}
{"i":72,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":136511,"rng":"0x92c56d9bad2be9dd","R":13.72153172,"ps3":34721,"pr40":574,"pf25":69,"fs3":31987,"fr40":523,"ff25":55}
{"i":73,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":228756,"rng":"0x30fce7552c7665f2","R":13.62184343,"ps3":32695,"pr40":506,"pf25":65,"fs3":31666,"fr40":483,"ff25":46}
{"i":74,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":324712,"rng":"0xcf34610eabc0e207","R":13.0959596,"ps3":32526,"pr40":466,"pf25":69,"fs3":32868,"fr40":488,"ff25":56}
{"i":75,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":721316,"rng":"0x6d6bdac82b0b5e1c","R":13.22956124,"ps3":34805,"pr40":525,"pf25":65,"fs3":35032,"fr40":540,"ff25":71}
{"i":76,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":793711,"rng":"0x0ba35481aa55da31","R":13.26448074,"ps3":35238,"pr40":543,"pf25":75,"fs3":30463,"fr40":461,"ff25":59}
{"i":77,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1042008,"rng":"0xa9dace3b29a05646","R":12.6966935,"ps3":31948,"pr40":560,"pf25":63,"fs3":32752,"fr40":506,"ff25":82}
{"i":78,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1112329,"rng":"0x481247f4a8ead25b","R":12.99164003,"ps3":33356,"pr40":498,"pf25":63,"fs3":32128,"fr40":539,"ff25":69}
{"i":79,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1216343,"rng":"0xe649c1ae28354e70","R":12.89973958,"ps3":31347,"pr40":502,"pf25":62,"fs3":31919,"fr40":513,"ff25":52}
{"i":80,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":111123,"rng":"0x84813b67a77fca85","R":13.65960385,"ps3":33146,"pr40":530,"pf25":70,"fs3":32171,"fr40":500,"ff25":63}
{"i":81,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":248913,"rng":"0x22b8b52126ca469a","R":13.04892677,"ps3":35158,"pr40":497,"pf25":71,"fs3":33299,"fr40":539,"ff25":75}
{"i":82,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":271768,"rng":"0xc0f02edaa614c2af","R":13.52189867,"ps3":34372,"pr40":570,"pf25":70,"fs3":33621,"fr40":538,"ff25":65}
{"i":83,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":336048,"rng":"0x5f27a894255f3ec4","R":12.90183081,"ps3":30801,"pr40":450,"pf25":49,"fs3":32512,"fr40":487,"ff25":72}
{"i":84,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":422433,"rng":"0xfd5f224da4a9bad9","R":13.83179451,"ps3":30818,"pr40":486,"pf25":64,"fs3":34439,"fr40":547,"ff25":57}
{"i":85,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":737203,"rng":"0x9b969c0723f436ee","R":13.4649128,"ps3":32421,"pr40":490,"pf25":67,"fs3":30803,"fr40":496,"ff25":56}
{"i":86,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":959178,"rng":"0x39ce15c0a33eb303","R":12.5649858,"ps3":34395,"pr40":527,"pf25":70,"fs3":30371,"fr40":474,"ff25":46}
{"i":87,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":1135214,"rng":"0xd8058f7a22892f18","R":13.44128788,"ps3":29911,"pr40":450,"pf25":49,"fs3":32458,"fr40":546,"ff25":67}
{"i":88,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":688261,"rng":"0x763d0933a1d3ab2d","R":13.19813368,"ps3":34312,"pr40":540,"pf25":59,"fs3":30921,"fr40":492,"ff25":55}
{"i":89,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":721060,"rng":"0x147482ed211e2742","R":13.52489741,"ps3":30076,"pr40":483,"pf25":58,"fs3":31487,"fr40":465,"ff25":43}
{"i":90,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1083700,"rng":"0xb2abfca6a068a357","R":13.11808515,"ps3":32450,"pr40":499,"pf25":58,"fs3":32956,"fr40":517,"ff25":51}
{"i":91,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1250938,"rng":"0x50e376601fb31f6c","R":12.53227588,"ps3":36244,"pr40":546,"pf25":76,"fs3":32263,"fr40":510,"ff25":68}
{"i":92,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1270458,"rng":"0xef1af0199efd9b81","R":13.44831124,"ps3":34343,"pr40":549,"pf25":84,"fs3":33277,"fr40":550,"ff25":70}
{"i":93,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1465476,"rng":"0x8d5269d31e481796","R":13.4623185,"ps3":32706,"pr40":539,"pf25":68,"fs3":33069,"fr40":539,"ff25":74}
{"i":94,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1483529,"rng":"0x2b89e38c9d9293ab","R":13.47419508,"ps3":32531,"pr40":527,"pf25":65,"fs3":33102,"fr40":512,"ff25":53}
{"i":95,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1576894,"rng":"0xc9c15d461cdd0fc0","R":13.49708018,"ps3":32166,"pr40":514,"pf25":70,"fs3":32430,"fr40":531,"ff25":60}
{"i":96,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":1525176,"rng":"0x68c45ea80241c005","R":13.55271465,"ps3":30418,"pr40":477,"pf25":65,"fs3":33551,"fr40":511,"ff25":65}
{"i":97,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":5232713,"rng":"0x06fbd861818c3c1a","R":13.00031566,"ps3":31391,"pr40":513,"pf25":64,"fs3":34376,"fr40":536,"ff25":65}
{"i":98,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":6629322,"rng":"0xa533521b00d6b82f","R":13.78030303,"ps3":32275,"pr40":492,"pf25":57,"fs3":32414,"fr40":496,"ff25":53}
{"i":99,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":6684006,"rng":"0x436acbd480213444","R":12.65394176,"ps3":32903,"pr40":502,"pf25":57,"fs3":32387,"fr40":492,"ff25":66}
{"i":100,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":7625041,"rng":"0xe1a2458dff6bb059","R":13.15759154,"ps3":35855,"pr40":552,"pf25":77,"fs3":32656,"fr40":479,"ff25":50}
{"i":101,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":10881582,"rng":"0x7fd9bf477eb62c6e","R":14.02900095,"ps3":32676,"pr40":499,"pf25":60,"fs3":34965,"fr40":551,"ff25":65}
{"i":102,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":2554878,"rng":"0x1e113900fe00a883","R":14.05863321,"ps3":35482,"pr40":503,"pf25":74,"fs3":30205,"fr40":474,"ff25":53}
{"i":103,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":10115275,"rng":"0xbc48b2ba7d4b2498","R":13.55822877,"ps3":32566,"pr40":446,"pf25":59,"fs3":33050,"fr40":549,"ff25":74}
{"i":104,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":11547439,"rng":"0x5a802c73fc95a0ad","R":13.18323864,"ps3":30876,"pr40":506,"pf25":60,"fs3":33784,"fr40":532,"ff25":60}
{"i":105,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":14652389,"rng":"0xf8b7a62d7be01cc2","R":13.51045612,"ps3":31846,"pr40":502,"pf25":48,"fs3":33792,"fr40":536,"ff25":67}
{"i":106,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":17547844,"rng":"0x96ef1fe6fb2a98d7","R":13.28602431,"ps3":33399,"pr40":551,"pf25":56,"fs3":33187,"fr40":542,"ff25":76}
{"i":107,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":17733147,"rng":"0x352699a07a7514ec","R":13.65119949,"ps3":32516,"pr40":522,"pf25":56,"fs3":30012,"fr40":437,"ff25":49}
{"i":108,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":745228,"rng":"0xd35e1359f9bf9101","R":12.68990688,"ps3":31769,"pr40":503,"pf25":60,"fs3":29051,"fr40":462,"ff25":55}
{"i":109,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":5799159,"rng":"0x71958d13790a0d16","R":13.63200363,"ps3":31730,"pr40":522,"pf25":67,"fs3":31461,"fr40":462,"ff25":54}
{"i":110,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":6408036,"rng":"0x0fcd06ccf854892b","R":13.32472183,"ps3":30864,"pr40":469,"pf25":46,"fs3":33258,"fr40":537,"ff25":64}
{"i":111,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":7244300,"rng":"0xae048086779f0540","R":12.67403527,"ps3":31812,"pr40":462,"pf25":54,"fs3":30809,"fr40":488,"ff25":63}
{"i":112,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":7931013,"rng":"0x4c3bfa3ff6e98155","R":13.14346591,"ps3":34733,"pr40":529,"pf25":63,"fs3":31042,"fr40":481,"ff25":62}
{"i":113,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":8189023,"rng":"0xea7373f97633fd6a","R":13.19829151,"ps3":31291,"pr40":508,"pf25":68,"fs3":33149,"fr40":522,"ff25":60}
{"i":114,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":5881459,"rng":"0x88aaedb2f57e797f","R":13.44061711,"ps3":30334,"pr40":495,"pf25":67,"fs3":33408,"fr40":519,"ff25":59}
{"i":115,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":7121371,"rng":"0x26e2676c74c8f594","R":13.53515625,"ps3":31212,"pr40":504,"pf25":61,"fs3":35734,"fr40":528,"ff25":68}
{"i":116,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":7993705,"rng":"0xc519e125f41371a9","R":13.64378157,"ps3":33760,"pr40":490,"pf25":48,"fs3":31596,"fr40":438,"ff25":49}
{"i":117,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":9294986,"rng":"0x63515adf735dedbe","R":13.33506944,"ps3":33011,"pr40":469,"pf25":51,"fs3":32525,"fr40":483,"ff25":61}
{"i":118,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":10258220,"rng":"0x0188d498f2a869d3","R":13.14659288,"ps3":31716,"pr40":486,"pf25":58,"fs3":32680,"fr40":514,"ff25":64}
{"i":119,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":10557132,"rng":"0x9fc04e5271f2e5e8","R":13.45731731,"ps3":33403,"pr40":517,"pf25":67,"fs3":33521,"fr40":501,"ff25":64}
{"i":120,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":2017439,"rng":"0x3df7c80bf13d61fd","R":13.43142361,"ps3":34061,"pr40":509,"pf25":66,"fs3":32218,"fr40":494,"ff25":58}
{"i":121,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":3291778,"rng":"0xdc2f41c57087de12","R":13.76542771,"ps3":32378,"pr40":496,"pf25":56,"fs3":31397,"fr40":481,"ff25":55}
{"i":122,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":9088254,"rng":"0x7a66bb7eefd25a27","R":13.01239938,"ps3":34713,"pr40":533,"pf25":62,"fs3":31818,"fr40":509,"ff25":62}
{"i":123,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":9825883,"rng":"0x189e35386f1cd63c","R":13.1465041,"ps3":32839,"pr40":509,"pf25":58,"fs3":32161,"fr40":502,"ff25":65}
{"i":124,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":13081240,"rng":"0xb6d5aef1ee675251","R":13.59134312,"ps3":31604,"pr40":485,"pf25":67,"fs3":34830,"fr40":523,"ff25":70}
{"i":125,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":13243637,"rng":"0x550d28ab6db1ce66","R":13.32962437,"ps3":30585,"pr40":460,"pf25":62,"fs3":33132,"fr40":506,"ff25":73}
{"i":126,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":158819,"rng":"0xf344a264ecfc4a7b","R":13.49597538,"ps3":31707,"pr40":525,"pf25":72,"fs3":32694,"fr40":515,"ff25":58}
{"i":127,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":3320296,"rng":"0x917c1c1e6c46c690","R":14.19226444,"ps3":34173,"pr40":531,"pf25":74,"fs3":33323,"fr40":499,"ff25":48}
{"i":128,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":5759665,"rng":"0x2fb395d7eb9142a5","R":12.64386048,"ps3":34163,"pr40":512,"pf25":65,"fs3":33963,"fr40":540,"ff25":61}
{"i":129,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":6758549,"rng":"0xcdeb0f916adbbeba","R":12.97892992,"ps3":33813,"pr40":514,"pf25":69,"fs3":32684,"fr40":517,"ff25":67}
{"i":130,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":6978382,"rng":"0x6c22894aea263acf","R":13.29314631,"ps3":32395,"pr40":527,"pf25":59,"fs3":32916,"fr40":499,"ff25":66}
{"i":131,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":7252077,"rng":"0x0a5a03046970b6e4","R":13.04296875,"ps3":33522,"pr40":488,"pf25":60,"fs3":33782,"fr40":498,"ff25":72}
{"i":132,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":187376,"rng":"0xa8917cbde8bb32f9","R":12.53403172,"ps3":33009,"pr40":541,"pf25":69,"fs3":34054,"fr40":592,"ff25":68}
{"i":133,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":3057772,"rng":"0x46c8f6776805af0e","R":13.30064315,"ps3":31733,"pr40":472,"pf25":58,"fs3":31182,"fr40":478,"ff25":57}
{"i":134,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":3536608,"rng":"0xe5007030e7502b23","R":13.16116241,"ps3":34840,"pr40":556,"pf25":66,"fs3":33257,"fr40":497,"ff25":65}
{"i":135,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":6322083,"rng":"0x8337e9ea669aa738","R":13.33190795,"ps3":33524,"pr40":529,"pf25":56,"fs3":34985,"fr40":560,"ff25":60}
{"i":136,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":9500176,"rng":"0x216f63a3e5e5234d","R":13.17832623,"ps3":31278,"pr40":491,"pf25":64,"fs3":32819,"fr40":517,"ff25":66}
{"i":137,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":10126984,"rng":"0xbfa6dd5d652f9f62","R":13.3216935,"ps3":32260,"pr40":552,"pf25":79,"fs3":32537,"fr40":479,"ff25":59}
{"i":138,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":774752,"rng":"0x5dde5716e47a1b77","R":13.34558475,"ps3":30740,"pr40":462,"pf25":48,"fs3":32653,"fr40":555,"ff25":61}
{"i":139,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":1783715,"rng":"0xfc15d0d063c4978c","R":13.45513731,"ps3":34384,"pr40":521,"pf25":67,"fs3":37472,"fr40":583,"ff25":73}
{"i":140,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":3851069,"rng":"0x9a4d4a89e30f13a1","R":13.18302162,"ps3":34029,"pr40":510,"pf25":79,"fs3":31787,"fr40":529,"ff25":61}
{"i":141,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":6870340,"rng":"0x3884c44362598fb6","R":13.00339331,"ps3":33516,"pr40":504,"pf25":69,"fs3":32206,"fr40":471,"ff25":59}
{"i":142,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":8401173,"rng":"0xd6bc3dfce1a40bcb","R":12.9273398,"ps3":34808,"pr40":554,"pf25":79,"fs3":33413,"fr40":510,"ff25":63}
{"i":143,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":9066414,"rng":"0x74f3b7b660ee87e0","R":13.0542584,"ps3":31738,"pr40":503,"pf25":70,"fs3":34973,"fr40":557,"ff25":64}
{"i":144,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":388897,"rng":"0x67f8d6ff9c278bd5","R":12.82014481,"ps3":32789,"pr40":482,"pf25":62,"fs3":31913,"fr40":487,"ff25":58}
{"i":145,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":1198719,"rng":"0x063050b91b7207ea","R":12.68018565,"ps3":32073,"pr40":530,"pf25":68,"fs3":31927,"fr40":506,"ff25":79}
{"i":146,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":1769703,"rng":"0xa467ca729abc83ff","R":12.5790917,"ps3":31969,"pr40":530,"pf25":70,"fs3":35878,"fr40":538,"ff25":62}
{"i":147,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":4137374,"rng":"0x429f442c1a070014","R":13.03310448,"ps3":32740,"pr40":536,"pf25":80,"fs3":33944,"fr40":514,"ff25":61}
{"i":148,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":5570685,"rng":"0xe0d6bde599517c29","R":13.15185547,"ps3":34561,"pr40":536,"pf25":65,"fs3":32204,"fr40":503,"ff25":58}
{"i":149,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":8959105,"rng":"0x7f0e379f189bf83e","R":14.08826547,"ps3":33069,"pr40":517,"pf25":72,"fs3":31855,"fr40":487,"ff25":66}
{"i":150,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":9258625,"rng":"0x1d45b15897e67453","R":13.48836016,"ps3":32677,"pr40":493,"pf25":70,"fs3":33533,"fr40":520,"ff25":62}
{"i":151,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":11794060,"rng":"0xbb7d2b121730f068","R":13.34392756,"ps3":31815,"pr40":496,"pf25":58,"fs3":31361,"fr40":478,"ff25":58}
{"i":152,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":705692,"rng":"0x59b4a4cb967b6c7d","R":13.52860638,"ps3":30817,"pr40":496,"pf25":54,"fs3":31672,"fr40":481,"ff25":44}
{"i":153,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":995435,"rng":"0xf7ec1e8515c5e892","R":13.68390941,"ps3":30352,"pr40":478,"pf25":51,"fs3":31247,"fr40":501,"ff25":60}
{"i":154,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":1984726,"rng":"0x9623983e951064a7","R":12.69322128,"ps3":32349,"pr40":487,"pf25":57,"fs3":31968,"fr40":496,"ff25":56}
{"i":155,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":2188629,"rng":"0x345b11f8145ae0bc","R":13.14409722,"ps3":31668,"pr40":501,"pf25":62,"fs3":34288,"fr40":570,"ff25":62}
{"i":156,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":2998417,"rng":"0xd2928bb193a55cd1","R":13.3411261,"ps3":32436,"pr40":508,"pf25":71,"fs3":32282,"fr40":529,"ff25":69}
{"i":157,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":3218052,"rng":"0x70ca056b12efd8e6","R":12.75137607,"ps3":31647,"pr40":526,"pf25":68,"fs3":33638,"fr40":488,"ff25":61}
{"i":158,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":3265234,"rng":"0x0f017f24923a54fb","R":13.25558318,"ps3":32004,"pr40":510,"pf25":62,"fs3":30102,"fr40":485,"ff25":60}
{"i":159,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":4044284,"rng":"0xad38f8de1184d110","R":13.81127683,"ps3":34974,"pr40":524,"pf25":71,"fs3":30662,"fr40":472,"ff25":62}
{"i":160,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":1843799,"rng":"0x4b70729790cf4d25","R":12.72735164,"ps3":34255,"pr40":522,"pf25":53,"fs3":33005,"fr40":497,"ff25":68}
{"i":161,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":5887138,"rng":"0xe9a7ec511019c93a","R":13.55192551,"ps3":33506,"pr40":540,"pf25":67,"fs3":30610,"fr40":485,"ff25":74}
{"i":162,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":5952710,"rng":"0x87df660a8f64454f","R":12.51486052,"ps3":34215,"pr40":553,"pf25":56,"fs3":31512,"fr40":502,"ff25":59}
{"i":163,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":8133203,"rng":"0x2616dfc40eaec164","R":14.13967803,"ps3":31181,"pr40":468,"pf25":58,"fs3":36365,"fr40":587,"ff25":69}
{"i":164,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":8474575,"rng":"0xc44e597d8df93d79","R":13.29941998,"ps3":32950,"pr40":525,"pf25":72,"fs3":32301,"fr40":505,"ff25":71}
{"i":165,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":14122855,"rng":"0x6285d3370d43b98e","R":12.74281388,"ps3":33673,"pr40":562,"pf25":66,"fs3":33596,"fr40":533,"ff25":53}
{"i":166,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":14437967,"rng":"0x00bd4cf08c8e35a3","R":13.0533065,"ps3":31934,"pr40":490,"pf25":84,"fs3":31323,"fr40":489,"ff25":62}
{"i":167,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":18221994,"rng":"0x9ef4c6aa0bd8b1b8","R":12.97015073,"ps3":30531,"pr40":492,"pf25":52,"fs3":32432,"fr40":503,"ff25":46}
{"i":168,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":1645738,"rng":"0x3d2c40638b232dcd","R":13.47136896,"ps3":33298,"pr40":515,"pf25":61,"fs3":30775,"fr40":476,"ff25":73}
{"i":169,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":2066317,"rng":"0xdb63ba1d0a6da9e2","R":13.08112374,"ps3":33138,"pr40":496,"pf25":78,"fs3":33773,"fr40":534,"ff25":66}
{"i":170,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":2340429,"rng":"0x799b33d689b825f7","R":13.48597301,"ps3":31033,"pr40":461,"pf25":53,"fs3":29041,"fr40":452,"ff25":68}
{"i":171,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6074118,"rng":"0x17d2ad900902a20c","R":13.15630919,"ps3":32641,"pr40":509,"pf25":61,"fs3":31927,"fr40":483,"ff25":53}
{"i":172,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6744856,"rng":"0xb60a2749884d1e21","R":13.41216856,"ps3":31020,"pr40":458,"pf25":61,"fs3":28672,"fr40":432,"ff25":51}
{"i":173,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6896483,"rng":"0x5441a10307979a36","R":12.63329585,"ps3":34370,"pr40":544,"pf25":73,"fs3":31428,"fr40":524,"ff25":67}
{"i":174,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":7346917,"rng":"0xf2791abc86e2164b","R":13.1489899,"ps3":32986,"pr40":525,"pf25":58,"fs3":32659,"fr40":480,"ff25":63}
{"i":175,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":7583379,"rng":"0x90b09476062c9260","R":13.26866319,"ps3":30848,"pr40":472,"pf25":64,"fs3":36727,"fr40":553,"ff25":65}
{"i":176,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":680313,"rng":"0x2ee80e2f85770e75","R":13.04707229,"ps3":32647,"pr40":517,"pf25":50,"fs3":32111,"fr40":486,"ff25":63}
{"i":177,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":5194173,"rng":"0xcd1f87e904c18a8a","R":13.33909407,"ps3":34299,"pr40":535,"pf25":68,"fs3":31337,"fr40":532,"ff25":72}
{"i":178,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":5323171,"rng":"0x6b5701a2840c069f","R":13.36598406,"ps3":36526,"pr40":602,"pf25":81,"fs3":34969,"fr40":523,"ff25":69}
{"i":179,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":6520788,"rng":"0x098e7b5c035682b4","R":12.51125513,"ps3":30538,"pr40":481,"pf25":53,"fs3":33284,"fr40":531,"ff25":72}
{"i":180,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":8417420,"rng":"0xa7c5f51582a0fec9","R":13.43817077,"ps3":34493,"pr40":580,"pf25":83,"fs3":31216,"fr40":500,"ff25":61}
{"i":181,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15132880,"rng":"0x45fd6ecf01eb7ade","R":13.15770991,"ps3":34675,"pr40":537,"pf25":70,"fs3":33400,"fr40":494,"ff25":56}
{"i":182,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15207507,"rng":"0xe434e8888135f6f3","R":13.28772096,"ps3":34508,"pr40":531,"pf25":71,"fs3":29849,"fr40":464,"ff25":57}
{"i":183,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15440621,"rng":"0x826c624200807308","R":12.6733941,"ps3":34630,"pr40":533,"pf25":62,"fs3":32990,"fr40":490,"ff25":67}
{"i":184,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":1679336,"rng":"0x20a3dbfb7fcaef1d","R":13.18678977,"ps3":35343,"pr40":557,"pf25":67,"fs3":32567,"fr40":534,"ff25":79}
{"i":185,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":4143772,"rng":"0xbedb55b4ff156b32","R":13.89153251,"ps3":31624,"pr40":505,"pf25":61,"fs3":31311,"fr40":474,"ff25":61}
{"i":186,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":6395256,"rng":"0x5d12cf6e7e5fe747","R":13.78957544,"ps3":32663,"pr40":478,"pf25":73,"fs3":33084,"fr40":515,"ff25":70}
{"i":187,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":9743679,"rng":"0xfb4a4927fdaa635c","R":13.57204861,"ps3":31770,"pr40":514,"pf25":63,"fs3":31550,"fr40":494,"ff25":64}
{"i":188,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":9867253,"rng":"0x9981c2e17cf4df71","R":13.45190183,"ps3":28469,"pr40":422,"pf25":48,"fs3":31629,"fr40":485,"ff25":70}
{"i":189,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":12301028,"rng":"0x37b93c9afc3f5b86","R":13.80693655,"ps3":30401,"pr40":500,"pf25":50,"fs3":32912,"fr40":530,"ff25":61}
{"i":190,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":14353166,"rng":"0xd5f0b6547b89d79b","R":13.0567294,"ps3":31892,"pr40":476,"pf25":61,"fs3":32783,"fr40":519,"ff25":63}
{"i":191,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":19826217,"rng":"0x7428300dfad453b0","R":13.39023043,"ps3":32453,"pr40":534,"pf25":60,"fs3":32202,"fr40":513,"ff25":58}
{"i":192,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":13201247,"rng":"0x132b316fe03903f5","R":12.70134943,"ps3":32348,"pr40":529,"pf25":59,"fs3":33257,"fr40":507,"ff25":63}
{"i":193,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":233684211,"rng":"0xb162ab295f83800a","R":13.42294034,"ps3":31356,"pr40":516,"pf25":55,"fs3":34951,"fr40":525,"ff25":70}
{"i":194,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":821215111,"rng":"0x4f9a24e2decdfc1f","R":13.72520123,"ps3":30274,"pr40":514,"pf25":65,"fs3":35150,"fr40":605,"ff25":74}
{"i":195,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":839441718,"rng":"0xedd19e9c5e187834","R":13.25694444,"ps3":30191,"pr40":460,"pf25":56,"fs3":34304,"fr40":566,"ff25":69}
{"i":196,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":951928974,"rng":"0x8c091855dd62f449","R":12.54655934,"ps3":30121,"pr40":479,"pf25":53,"fs3":33734,"fr40":491,"ff25":64}
{"i":197,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":974276219,"rng":"0x2a40920f5cad705e","R":13.3752762,"ps3":31955,"pr40":501,"pf25":69,"fs3":34504,"fr40":558,"ff25":73}
{"i":198,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":16752646,"rng":"0xc8780bc8dbf7ec73","R":13.0335977,"ps3":32820,"pr40":526,"pf25":72,"fs3":30758,"fr40":482,"ff25":65}
{"i":199,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":60092664,"rng":"0x66af85825b426888","R":13.30621646,"ps3":32085,"pr40":513,"pf25":64,"fs3":31854,"fr40":528,"ff25":78}
{"i":200,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":77744217,"rng":"0x04e6ff3bda8ce49d","R":14.07773043,"ps3":34190,"pr40":574,"pf25":58,"fs3":33066,"fr40":533,"ff25":63}
{"i":201,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":246314206,"rng":"0xa31e78f559d760b2","R":12.60194721,"ps3":34289,"pr40":523,"pf25":62,"fs3":31204,"fr40":457,"ff25":56}
{"i":202,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":274251833,"rng":"0x4155f2aed921dcc7","R":13.23909012,"ps3":34197,"pr40":520,"pf25":58,"fs3":32493,"fr40":522,"ff25":66}
{"i":203,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":338806964,"rng":"0xdf8d6c68586c58dc","R":13.58810764,"ps3":32945,"pr40":512,"pf25":56,"fs3":35066,"fr40":566,"ff25":72}
{"i":204,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":45001564,"rng":"0x7dc4e621d7b6d4f1","R":13.60953283,"ps3":33925,"pr40":547,"pf25":78,"fs3":32149,"fr40":492,"ff25":78}
{"i":205,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":62585668,"rng":"0x1bfc5fdb57015106","R":12.94430634,"ps3":35193,"pr40":571,"pf25":66,"fs3":32600,"fr40":494,"ff25":60}
{"i":206,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":129703996,"rng":"0xba33d994d64bcd1b","R":12.52783696,"ps3":32955,"pr40":459,"pf25":58,"fs3":30730,"fr40":472,"ff25":46}
{"i":207,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":188154171,"rng":"0x586b534e55964930","R":13.27631787,"ps3":31906,"pr40":518,"pf25":67,"fs3":32400,"fr40":516,"ff25":68}
{"i":208,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":271776366,"rng":"0xf6a2cd07d4e0c545","R":14.04782197,"ps3":31664,"pr40":497,"pf25":60,"fs3":30947,"fr40":474,"ff25":52}
{"i":209,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":319187013,"rng":"0x94da46c1542b415a","R":14.0775726,"ps3":29980,"pr40":477,"pf25":57,"fs3":34589,"fr40":573,"ff25":75}
{"i":210,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":95850976,"rng":"0x3311c07ad375bd6f","R":12.90277778,"ps3":33653,"pr40":540,"pf25":66,"fs3":32943,"fr40":511,"ff25":61}
{"i":211,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":149929734,"rng":"0xd1493a3452c03984","R":13.42528804,"ps3":33486,"pr40":510,"pf25":77,"fs3":30504,"fr40":487,"ff25":65}
{"i":212,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":246176219,"rng":"0x6f80b3edd20ab599","R":13.49873737,"ps3":33884,"pr40":470,"pf25":60,"fs3":31141,"fr40":523,"ff25":63}
{"i":213,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":252734947,"rng":"0x0db82da7515531ae","R":13.07611269,"ps3":31536,"pr40":472,"pf25":64,"fs3":29108,"fr40":424,"ff25":47}
{"i":214,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":278752305,"rng":"0xabefa760d09fadc3","R":13.83270202,"ps3":31913,"pr40":527,"pf25":53,"fs3":31893,"fr40":542,"ff25":88}
{"i":215,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":390390364,"rng":"0x4a27211a4fea29d8","R":12.70200047,"ps3":35231,"pr40":510,"pf25":73,"fs3":31841,"fr40":497,"ff25":74}
{"i":216,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":10781597,"rng":"0xe85e9ad3cf34a5ed","R":13.25749684,"ps3":35023,"pr40":577,"pf25":60,"fs3":32480,"fr40":484,"ff25":60}
{"i":217,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":96078953,"rng":"0x8696148d4e7f2202","R":13.08003867,"ps3":32654,"pr40":490,"pf25":53,"fs3":35605,"fr40":569,"ff25":73}
{"i":218,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":263326346,"rng":"0x24cd8e46cdc99e17","R":13.35182884,"ps3":31810,"pr40":475,"pf25":58,"fs3":31737,"fr40":467,"ff25":63}
{"i":219,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":393928281,"rng":"0xc30508004d141a2c","R":12.58532592,"ps3":32672,"pr40":510,"pf25":63,"fs3":32948,"fr40":503,"ff25":53}
{"i":220,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":487297315,"rng":"0x613c81b9cc5e9641","R":13.90336963,"ps3":32911,"pr40":499,"pf25":71,"fs3":30892,"fr40":461,"ff25":57}
{"i":221,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":538621332,"rng":"0xff73fb734ba91256","R":13.49156605,"ps3":34402,"pr40":541,"pf25":63,"fs3":30753,"fr40":471,"ff25":66}
{"i":222,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":48040985,"rng":"0x9dab752ccaf38e6b","R":13.61722696,"ps3":34370,"pr40":525,"pf25":60,"fs3":30900,"fr40":493,"ff25":59}
{"i":223,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":127467369,"rng":"0x3be2eee64a3e0a80","R":12.56186869,"ps3":32337,"pr40":492,"pf25":61,"fs3":33900,"fr40":530,"ff25":68}
{"i":224,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":155884287,"rng":"0xda1a689fc9888695","R":14.17013889,"ps3":31491,"pr40":520,"pf25":66,"fs3":34480,"fr40":500,"ff25":55}
{"i":225,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":177213489,"rng":"0x7851e25948d302aa","R":12.61245265,"ps3":33305,"pr40":517,"pf25":67,"fs3":33474,"fr40":528,"ff25":67}
{"i":226,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":291733357,"rng":"0x16895c12c81d7ebf","R":12.56904001,"ps3":31814,"pr40":476,"pf25":66,"fs3":32637,"fr40":527,"ff25":67}
{"i":227,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":314535033,"rng":"0xb4c0d5cc4767fad4","R":14.0601819,"ps3":32025,"pr40":500,"pf25":67,"fs3":32800,"fr40":503,"ff25":65}
{"i":228,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":85710954,"rng":"0x52f84f85c6b276e9","R":12.57436671,"ps3":32811,"pr40":489,"pf25":76,"fs3":32930,"fr40":503,"ff25":57}
{"i":229,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":131839289,"rng":"0xf12fc93f45fcf2fe","R":13.61537247,"ps3":30144,"pr40":465,"pf25":69,"fs3":32985,"fr40":500,"ff25":58}
{"i":230,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":236319912,"rng":"0x8f6742f8c5476f13","R":12.63782355,"ps3":34663,"pr40":514,"pf25":62,"fs3":30668,"fr40":503,"ff25":53}
{"i":231,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":238047237,"rng":"0x2d9ebcb24491eb28","R":12.87373737,"ps3":29684,"pr40":491,"pf25":56,"fs3":33075,"fr40":528,"ff25":88}
{"i":232,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":260326230,"rng":"0xcbd6366bc3dc673d","R":13.13570766,"ps3":29955,"pr40":482,"pf25":61,"fs3":30960,"fr40":474,"ff25":60}
{"i":233,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":269926657,"rng":"0x6a0db0254326e352","R":13.23678188,"ps3":35712,"pr40":568,"pf25":77,"fs3":32905,"fr40":529,"ff25":73}
{"i":234,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":97478736,"rng":"0x084529dec2715f67","R":13.43426452,"ps3":31887,"pr40":490,"pf25":66,"fs3":33057,"fr40":507,"ff25":62}
{"i":235,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":135000582,"rng":"0xa67ca39841bbdb7c","R":13.38888889,"ps3":32205,"pr40":503,"pf25":81,"fs3":33354,"fr40":515,"ff25":71}
{"i":236,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":193939648,"rng":"0x44b41d51c1065791","R":12.64577415,"ps3":30763,"pr40":463,"pf25":67,"fs3":33441,"fr40":522,"ff25":63}
{"i":237,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":255299122,"rng":"0xe2eb970b4050d3a6","R":12.79300821,"ps3":33783,"pr40":502,"pf25":57,"fs3":31989,"fr40":479,"ff25":63}
{"i":238,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":272221943,"rng":"0x812310c4bf9b4fbb","R":13.88561395,"ps3":31579,"pr40":512,"pf25":67,"fs3":32079,"fr40":494,"ff25":58}
{"i":239,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":362115338,"rng":"0x1f5a8a7e3ee5cbd0","R":13.03227588,"ps3":31961,"pr40":490,"pf25":61,"fs3":31075,"fr40":499,"ff25":50}
{"i":240,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":28264673,"rng":"0x125fa9c77a1ecfc5","R":13.15823272,"ps3":30464,"pr40":458,"pf25":48,"fs3":32082,"fr40":511,"ff25":70}
{"i":241,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":133614567,"rng":"0xb0972380f9694bda","R":13.42465179,"ps3":34230,"pr40":501,"pf25":63,"fs3":30088,"fr40":478,"ff25":67}
{"i":242,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":312068216,"rng":"0x4ece9d3a78b3c7ef","R":14.06297348,"ps3":33818,"pr40":493,"pf25":64,"fs3":35384,"fr40":591,"ff25":58}
{"i":243,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":368759840,"rng":"0xed0616f3f7fe4404","R":13.71040483,"ps3":30821,"pr40":463,"pf25":56,"fs3":35636,"fr40":535,"ff25":73}
{"i":244,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":417275078,"rng":"0x8b3d90ad7748c019","R":13.77325994,"ps3":33590,"pr40":536,"pf25":73,"fs3":34372,"fr40":507,"ff25":79}
{"i":245,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":464789877,"rng":"0x29750a66f6933c2e","R":13.82140743,"ps3":30954,"pr40":456,"pf25":66,"fs3":34221,"fr40":556,"ff25":61}
{"i":246,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":484164485,"rng":"0xc7ac842075ddb843","R":12.71437027,"ps3":33301,"pr40":514,"pf25":50,"fs3":31376,"fr40":530,"ff25":58}
{"i":247,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":842949703,"rng":"0x65e3fdd9f5283458","R":13.93951231,"ps3":32547,"pr40":565,"pf25":70,"fs3":31932,"fr40":481,"ff25":56}
{"i":248,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":127181287,"rng":"0x041b77937472b06d","R":13.68856534,"ps3":32879,"pr40":528,"pf25":64,"fs3":30476,"fr40":445,"ff25":51}
{"i":249,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":387284151,"rng":"0xa252f14cf3bd2c82","R":12.8758286,"ps3":34328,"pr40":543,"pf25":61,"fs3":32236,"fr40":545,"ff25":73}
{"i":250,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":410659518,"rng":"0x408a6b067307a897","R":13.75086806,"ps3":32847,"pr40":519,"pf25":60,"fs3":33129,"fr40":548,"ff25":83}
{"i":251,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":515837741,"rng":"0xdec1e4bff25224ac","R":13.44010417,"ps3":33955,"pr40":527,"pf25":64,"fs3":35669,"fr40":555,"ff25":81}
{"i":252,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":520986389,"rng":"0x7cf95e79719ca0c1","R":13.64072364,"ps3":34221,"pr40":520,"pf25":72,"fs3":30879,"fr40":542,"ff25":76}
{"i":253,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":574448727,"rng":"0x1b30d832f0e71cd6","R":13.53511679,"ps3":34133,"pr40":559,"pf25":64,"fs3":32772,"fr40":525,"ff25":64}
{"i":254,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":725332110,"rng":"0xb96851ec703198eb","R":13.64605035,"ps3":35062,"pr40":519,"pf25":52,"fs3":34550,"fr40":492,"ff25":68}
{"i":255,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":767945211,"rng":"0x579fcba5ef7c1500","R":13.78983191,"ps3":34767,"pr40":563,"pf25":72,"fs3":31652,"fr40":491,"ff25":48}
{"i":256,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":105117371,"rng":"0xf5d7455f6ec69115","R":13.47914694,"ps3":32857,"pr40":512,"pf25":61,"fs3":31330,"fr40":477,"ff25":61}
{"i":257,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":122562930,"rng":"0x940ebf18ee110d2a","R":12.60147372,"ps3":32526,"pr40":474,"pf25":45,"fs3":34761,"fr40":555,"ff25":72}
{"i":258,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":420573592,"rng":"0x324638d26d5b893f","R":13.38436119,"ps3":31821,"pr40":478,"pf25":65,"fs3":33097,"fr40":516,"ff25":55}
{"i":259,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":430545514,"rng":"0xd07db28beca60554","R":13.28843119,"ps3":31241,"pr40":472,"pf25":79,"fs3":32415,"fr40":526,"ff25":82}
{"i":260,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":434104522,"rng":"0x6eb52c456bf08169","R":13.33539497,"ps3":32972,"pr40":522,"pf25":63,"fs3":32344,"fr40":513,"ff25":52}
{"i":261,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":519460050,"rng":"0x0ceca5feeb3afd7e","R":13.22687816,"ps3":33026,"pr40":500,"pf25":63,"fs3":33036,"fr40":527,"ff25":52}
{"i":262,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":596251493,"rng":"0xab241fb86a857993","R":13.82333097,"ps3":34313,"pr40":533,"pf25":67,"fs3":30772,"fr40":468,"ff25":63}
{"i":263,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":662041190,"rng":"0x495b9971e9cff5a8","R":13.20777107,"ps3":34839,"pr40":528,"pf25":77,"fs3":32996,"fr40":495,"ff25":50}
{"i":264,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":29547671,"rng":"0xe793132b691a71bd","R":13.13072128,"ps3":29466,"pr40":450,"pf25":59,"fs3":34305,"fr40":499,"ff25":63}
{"i":265,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":51946810,"rng":"0x85ca8ce4e864edd2","R":13.37896544,"ps3":35816,"pr40":552,"pf25":69,"fs3":32279,"fr40":514,"ff25":69}
{"i":266,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":99415518,"rng":"0x2402069e67af69e7","R":13.26352391,"ps3":32427,"pr40":506,"pf25":63,"fs3":32426,"fr40":526,"ff25":75}
{"i":267,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":109834698,"rng":"0xc2398057e6f9e5fc","R":13.39393939,"ps3":31029,"pr40":449,"pf25":46,"fs3":32901,"fr40":499,"ff25":65}
{"i":268,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":117159266,"rng":"0x6070fa1166446211","R":12.98151436,"ps3":32841,"pr40":491,"pf25":69,"fs3":32915,"fr40":503,"ff25":70}
{"i":269,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":233586528,"rng":"0xfea873cae58ede26","R":14.14585306,"ps3":31886,"pr40":487,"pf25":65,"fs3":34107,"fr40":507,"ff25":72}
{"i":270,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":493259246,"rng":"0x9cdfed8464d95a3b","R":13.40041035,"ps3":33530,"pr40":571,"pf25":67,"fs3":31483,"fr40":488,"ff25":65}
{"i":271,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":632074368,"rng":"0x3b17673de423d650","R":12.67179609,"ps3":32304,"pr40":497,"pf25":59,"fs3":32195,"fr40":533,"ff25":83}
{"i":272,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":34909080,"rng":"0xd94ee0f7636e5265","R":13.07827296,"ps3":32569,"pr40":502,"pf25":54,"fs3":33413,"fr40":526,"ff25":60}
{"i":273,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":49779445,"rng":"0x77865ab0e2b8ce7a","R":12.97718395,"ps3":33641,"pr40":509,"pf25":50,"fs3":36017,"fr40":574,"ff25":64}
{"i":274,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":79810569,"rng":"0x15bdd46a62034a8f","R":12.56779711,"ps3":30954,"pr40":527,"pf25":56,"fs3":32315,"fr40":513,"ff25":60}
{"i":275,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":93601352,"rng":"0xb3f54e23e14dc6a4","R":14.02083333,"ps3":33392,"pr40":504,"pf25":55,"fs3":32110,"fr40":505,"ff25":56}
{"i":276,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":180843520,"rng":"0x522cc7dd609842b9","R":13.33958235,"ps3":31074,"pr40":490,"pf25":60,"fs3":31747,"fr40":464,"ff25":57}
{"i":277,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":304513767,"rng":"0xf0644196dfe2bece","R":12.69912011,"ps3":30833,"pr40":496,"pf25":57,"fs3":31226,"fr40":473,"ff25":60}
{"i":278,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":321336538,"rng":"0x8e9bbb505f2d3ae3","R":13.00402462,"ps3":31661,"pr40":522,"pf25":63,"fs3":30075,"fr40":437,"ff25":40}
{"i":279,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":459143122,"rng":"0x2cd33509de77b6f8","R":13.00568182,"ps3":32264,"pr40":497,"pf25":50,"fs3":33472,"fr40":525,"ff25":60}
{"i":280,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":19615419,"rng":"0xcb0aaec35dc2330d","R":12.98484848,"ps3":33017,"pr40":528,"pf25":60,"fs3":33615,"fr40":524,"ff25":55}
{"i":281,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":158324326,"rng":"0x6942287cdd0caf22","R":13.24696181,"ps3":31110,"pr40":488,"pf25":65,"fs3":32665,"fr40":530,"ff25":71}
{"i":282,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":220679147,"rng":"0x0779a2365c572b37","R":12.60592251,"ps3":33638,"pr40":515,"pf25":70,"fs3":31602,"fr40":468,"ff25":57}
{"i":283,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":456688274,"rng":"0xa5b11befdba1a74c","R":12.65738439,"ps3":33316,"pr40":503,"pf25":61,"fs3":33569,"fr40":509,"ff25":65}
{"i":284,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":498535367,"rng":"0x43e895a95aec2361","R":12.55780461,"ps3":33997,"pr40":521,"pf25":69,"fs3":33672,"fr40":516,"ff25":49}
{"i":285,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":526690389,"rng":"0xe2200f62da369f76","R":13.82680319,"ps3":32167,"pr40":462,"pf25":73,"fs3":36847,"fr40":584,"ff25":70}
{"i":286,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":569165074,"rng":"0x8057891c59811b8b","R":12.98005445,"ps3":32185,"pr40":527,"pf25":64,"fs3":33317,"fr40":518,"ff25":70}
{"i":287,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":579283003,"rng":"0x1e8f02d5d8cb97a0","R":13.16984296,"ps3":34676,"pr40":518,"pf25":58,"fs3":33382,"fr40":558,"ff25":82}
```

### 5.4 Eight Deterministic Organizer-Executed Isolated `R = 40` Experiments (`63,960 B <= 65,536 B`, All `<= 5.5 s`, Exact Class-42 Organizer Seeds, Byte-Identical x2, `0` `elapsed_ms`, `EXP-FULL-01 = 0`)
Verbatim Trial-0 observations under live organizer public-seed derivation (`target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`):
- `verify_r40_b31_routeB.py` (`0.07 s / 0.07 s`, SHA-256 `b5a10577bc4e5858`): `{"hoist_ok":1,"core17_ok":1,"f25_linear_law_ok":1,"h11_ctr_kat_ok":1,"sched7_fips40_ok":7,"f25_partition_ok":1,"f12_aff16_ok":1,"k6_gray64_ok":1,"cg25_u2_ok":4,"b_prime_cap":8192,"b_prime_unc":137543,"r5_dfs_max_it":207692541,"bern_tr_1x":20358.437,"bern_tr_125x":6357.094,"bern_tr_15x":589.902,"all_kat_ok":1}`
- `verify_fips_s26_witness.py` (`0.68 s / 0.68 s`, SHA-256 `12dd4ce0b98a5546`): `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1,"reduced_mask_bits":8,"p2_draws":1536,"p2_prefix_hits":412,"backsolve_s4_ok":0,"mask_hit_ok":0}`
- `verify_h3_smc_tail.py` (`1.25 s / 1.24 s`, SHA-256 `1066a939a3549f42`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_n_final":7,"smc_s25_eq":7,"smc_s26_eq":7,"smc_r40_eq":7,"smc_f25_40r":1,"smc_pool_b":28.1926,"h1_w65k_col24":116,"h1_w65k_hit16":1,"h1_w65k_hit20":0,"h2_f4_cnt":206,"h2_sg_cnt":120,"h2_f25_cnt":276,"h2_joint3_cnt":2}`
- `verify_h4_protocol_and_witnesses.py` (`0.77 s / 0.77 s`, SHA-256 `ccd73fbb7dfd10bf`): `{"mini_tids":64,"eq13_hits":0,"eq13_roots":0,"f13_k4_pass":0,"eq12_hits":0,"f12_k4_pass":0,"r5_live_bad":0,"f6_live_k4":24,"swar_dfs_parity_ok":1,"f12_1b_c32_eb99_b":16.173533,"s3_eb975_ucl_b":0.501692,"s3_eb975_err":2.3292e-07,"h4_v18_tot_b":93.767052,"partial_wits_ok":4}`
- `verify_binding_path_v1.py` (`2.21 s / 2.22 s`, SHA-256 `394861bac86cf880`): `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
- `verify_h6_panel_provenance.py` (`1.58 s / 1.58 s`, SHA-256 `5630e3b1bb41f36f`): `{"prov_ok":288,"panel_digest_ok":1,"order_ok":1,"paired_diff_b":-0.004938,"anova_f":0.9731,"tost90_max_b":0.026205,"os_lcb_99_1f":0.402,"strat_os_lcb_99_1f":0.396541,"u2_os_lcb_99_1f":0.392243,"cs_floor_1f":0.471606,"recomp_cores":6,"recomp_max_g_diff":3.1e-05,"recomp_avg_g_diff":1.7e-05,"recomp_biject_err":0,"recomp_r40_hits":12}`
- `verify_h8_mean_sample.py` (`4.61 s / 4.61 s`, SHA-256 `72594bd54c65c119`): `{"n":8192,"sum_Y":44,"sum_Y2":1936,"max_Y":44,"nonzero_count":1}`
- `verify_r40_h4_f10_live.py` (`3.05 s / 3.05 s`, SHA-256 `fa4528c0fdf44caa`): `{"n_tid":1792,"n_f11":1792,"n_f10_root":0,"n_f10_tid":0,"n_f10_c32":0,"sum_f10_c32_sq":0,"n_clip32":0,"n_f10_c64":0,"sum_f10_c64_sq":0,"n_clip64":0,"n_eq10_ex":3,"n_f10_xor":0,"n_cap":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`

**Complete 256-Trial Deterministic Receipt for `verify_r40_h4_f10_live.py` (`SHA-256(stdout) = f92e23adba0ea0946ad267ed7f073925bfd9b20e378bfadc95e8a25c3f1a5e96`, `2x` byte-identical, `0` `elapsed_ms`):**
- Aggregate across all `256` trials (`N = 458,752` synthetic conditioned-`F_11` states, `n_f11 = 458,752`, `complete = 256/256`, `n_bridge_fail = 0`): `n_eq10_ex = 671`, `n_f10_root = 18` (`14.6374 b` diagnostic point), `n_f10_tid = 3` (`17.2224 b`), `n_f10_c32 = 18` (`sum_f10_c32_sq = 258`, `n_clip32 = 0`), `n_f10_c64 = 18` (`sum_f10_c64_sq = 258`, `n_clip64 = 0`), `n_f10_xor = 0`, `n_cap = 0` (`deg > 65,536`).
- All positive / cap-event trials out of `0..255` (`3` rows; all remaining `253` trials have `n_f10_root = n_f10_tid = n_f10_c32 = n_f10_c64 = n_cap = 0` with `n_tid = n_f11 = 1792, complete = 1`):
  - `trial=  2`: `{"n_tid":1792,"n_f11":1792,"n_f10_root":1,"n_f10_tid":1,"n_f10_c32":1,"sum_f10_c32_sq":1,"n_clip32":0,"n_f10_c64":1,"sum_f10_c64_sq":1,"n_clip64":0,"n_eq10_ex":3,"n_f10_xor":0,"n_cap":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`
  - `trial=  5`: `{"n_tid":1792,"n_f11":1792,"n_f10_root":16,"n_f10_tid":1,"n_f10_c32":16,"sum_f10_c32_sq":256,"n_clip32":0,"n_f10_c64":16,"sum_f10_c64_sq":256,"n_clip64":0,"n_eq10_ex":5,"n_f10_xor":0,"n_cap":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`
  - `trial=229`: `{"n_tid":1792,"n_f11":1792,"n_f10_root":1,"n_f10_tid":1,"n_f10_c32":1,"sum_f10_c32_sq":1,"n_clip32":0,"n_f10_c64":1,"sum_f10_c64_sq":1,"n_clip64":0,"n_eq10_ex":6,"n_f10_xor":0,"n_cap":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`

### 5.5 Supporting Methodology Evidence: Unmodified `sha256-r31` End-to-End Two-Phase Calibration (Zero-Advice)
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
- **Organizer-Run `< 20 s` Python Sandbox Probe (companion standalone script `r31_twophase_cal_probe.py` outside this `R = 40` manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).

---

## 6. Exact Freestanding C99 Audit, Live C KAT & Complete Unrolled Memory Accounting (`mem = 20 <= 1 MiB`)
- **Build (`gcc -Os -ffreestanding -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r40_b31_routeB_twophase_v18.c`):** PASS (`0` warnings/errors), `nm -u` = `independent_uniform_random256` ONLY, `0` variable shifts / `ctz` / `popcnt` (`VARSHIFT ok: 0 HARD, 0 helper-parameter shifts`), **`0 B` `.rodata`**, **`0 B` unitemized `.bss`** (`size -A`: `.text = 145,860 B`, `.data = 0 B`, `.bss = 866,004 B`, `.rodata = 0 B`).
- **Live C KAT (`gcc -O2`):** `LIVE_C_KAT_PASS k6_gray64=1 pack_epoch96_100k=1 oddeven8192_asc=1 chunks_asc_32768=1 merge16384_asc=1 m32768_slot29111_g1=1 a3a_xab_256_exact=1 h11_ctr_mb_ok=1 bit64_16=1`.
- **Exact Peak RAM (`mem_log2_bytes = 20`):** `145,860 (.text) + 0 (.data) + 866,004 (.bss: 865,536 arrays + 320 structs + 72 scalars + 76 align pad, 0 B unitemized) + 0 (.rodata) + 16,384 (16,384 B envelope counting the live scalar register working state in the bytes: 3,784 B max call-chain stack + 1,024 B live scalar registers = 4,808 B <= 16,384 B) = 1,028,248 B <= 1,048,576 B` (**`20,328` B headroom!**) => `memory_log2_bytes = 20`, **`board_score = time_log2 + max(0, 20 - 20) = 110.141134232982`**.

---

## 7. Ledger Anchors (Exact Citations for `gate-ledger.json` — `CITENUM ok`)
[LEDGER-CITE:GLOBAL] Target sha256-r40 (D_40=60,998, collision-gates-v3 / hashsmash-gate-ledger-v3, memory_log2_bytes=20, PEAK_RAM=1,028,248<=1,048,576 B, 0 B .rodata, 0 B unitemized .bss, zero ROM, zero Bloom, M_max=32,768=4x8,192 at 20 B/core ab=12 ONLY, N_batch=8,192, W_P2=65,536, K_MACRO=262,144, CAP_A48=2, CAP_G1_MACRO=1, CAP_W15_COMP=64, P1_WIN=2^38=16*64*2^20*256, P1_EPOCH_MBS=2,048, P1_TRIAL_DFS_CAP=8,192, P1_SUBWIN_DFS_ITERS=1,700,000,000, P1_G_WIN=1957571798739704890876, B_WIN_P1=14,002,587,669,270,127, R40_G_MACRO=38720059190552804982784, B_MACRO_P2=1,547,165,025,582,158, B_SORT_ONCE=124,843,881,898,388, B_total=87,317,392,098,837,836,946,220,525,087,751,127,512, time_log2=110.141134232982, board_score=110.141134232982).
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct: P1_G_WIN=1957571798739704890876 x 566,804,494,724,883 gates.
[LEDGER-CITE:P2_DIRECT] p2_ctrl_wb_frame_direct: R40_G_MACRO=38720059190552804982784 x 17,665,955,532,444 gates.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1, once per attack): r40_b31_routeB_twophase_v18_attack() (363g) + phase1_collect_routeB_cores one-time entry/exit + 1x independent_uniform_random256 key frame (3,656g) + phase2_online_m32768 one-time entry/exit (1,122g) + phase1_sort_core_chunks_asc call frame (3g) & dc/wb (1,025,897,424g across 32,768 pad slots + 1,310,716 CEs) = 1,025,902,568 gates.
[LEDGER-CITE:TARGET_COMPRESSIONS] target_compressions: add(multiply(1073741824, P1_G_WIN=1957571798739704890876), multiply(526464, R40_G_MACRO=38720059190552804982784)) = 2,122,311,431,031,426,822,673,373,593,600 full 40-round compress40_reg calls (Phase-1 H11 CTR seeding: 1,073,741,824/win x P1_G_WIN + Phase-2 A48 confirms 524,288/macro + epoch96 regen 2,048/macro + k6 confirms 128/macro = 526,464/macro x R40_G_MACRO) @ N_40=69,058 g = 146,562,582,804,168,273,520,177,833,626,828,800 gates.
[LEDGER-CITE:P1_int16_and] p1_int16_and: P1_G_WIN=1957571798739704890876 x 15,515,754,577,920 ops/win @ 16 g.
[LEDGER-CITE:P1_int16_or] p1_int16_or: P1_G_WIN=1957571798739704890876 x 1,924,979,527,680 ops/win @ 16 g.
[LEDGER-CITE:P1_int16_select] p1_int16_select: P1_G_WIN=1957571798739704890876 x 13,409,290,911,744 ops/win @ 48 g.
[LEDGER-CITE:P1_int16_xor] p1_int16_xor: P1_G_WIN=1957571798739704890876 x 15,435,725,451,264 ops/win @ 16 g.
[LEDGER-CITE:P1_int32_add] p1_int32_add: P1_G_WIN=1957571798739704890876 x 9,877,363,646,488 ops/win @ 154 g.
[LEDGER-CITE:P1_int32_and] p1_int32_and: P1_G_WIN=1957571798739704890876 x 50,174,450,333,824 ops/win @ 32 g.
[LEDGER-CITE:P1_int32_equal] p1_int32_equal: P1_G_WIN=1957571798739704890876 x 1,198,268,960,776 ops/win @ 63 g.
[LEDGER-CITE:P1_int32_or] p1_int32_or: P1_G_WIN=1957571798739704890876 x 30,304,049,624,064 ops/win @ 32 g.
[LEDGER-CITE:P1_int32_select] p1_int32_select: P1_G_WIN=1957571798739704890876 x 573,699,988,480 ops/win @ 96 g.
[LEDGER-CITE:P1_int32_subtract] p1_int32_subtract: P1_G_WIN=1957571798739704890876 x 16,768,333,560,320 ops/win @ 154 g.
[LEDGER-CITE:P1_int32_ucompare] p1_int32_ucompare: P1_G_WIN=1957571798739704890876 x 4,408,698,256,424 ops/win @ 125 g.
[LEDGER-CITE:P1_int32_xor] p1_int32_xor: P1_G_WIN=1957571798739704890876 x 17,346,579,768,832 ops/win @ 32 g.
[LEDGER-CITE:P1_int64_add] p1_int64_add: P1_G_WIN=1957571798739704890876 x 21,474,836,482 ops/win @ 314 g.
[LEDGER-CITE:P1_int64_and] p1_int64_and: P1_G_WIN=1957571798739704890876 x 7,581,803,356,160 ops/win @ 64 g.
[LEDGER-CITE:P1_int64_equal] p1_int64_equal: P1_G_WIN=1957571798739704890876 x 1,337,514,770,178 ops/win @ 127 g.
[LEDGER-CITE:P1_int64_or] p1_int64_or: P1_G_WIN=1957571798739704890876 x 10,863,814,232,064 ops/win @ 64 g.
[LEDGER-CITE:P1_int64_select] p1_int64_select: P1_G_WIN=1957571798739704890876 x 9,738,883,112,960 ops/win @ 192 g.
[LEDGER-CITE:P1_int64_ucompare] p1_int64_ucompare: P1_G_WIN=1957571798739704890876 x 2 ops/win @ 253 g.
[LEDGER-CITE:P1_int8_add] p1_int8_add: P1_G_WIN=1957571798739704890876 x 2,199,023,255,552 ops/win @ 34 g.
[LEDGER-CITE:P1_int8_and] p1_int8_and: P1_G_WIN=1957571798739704890876 x 3,298,534,883,328 ops/win @ 8 g.
[LEDGER-CITE:P1_int8_equal] p1_int8_equal: P1_G_WIN=1957571798739704890876 x 1,649,267,441,664 ops/win @ 15 g.
[LEDGER-CITE:P1_int8_subtract] p1_int8_subtract: P1_G_WIN=1957571798739704890876 x 1,099,511,627,776 ops/win @ 34 g.
[LEDGER-CITE:P1_int8_xor] p1_int8_xor: P1_G_WIN=1957571798739704890876 x 2,199,023,255,552 ops/win @ 8 g.
[LEDGER-CITE:P1_mem_r256_ab12] p1_mem_r256_ab12: P1_G_WIN=1957571798739704890876 x 640 ops/win @ 3144960 g.
[LEDGER-CITE:P1_mem_r256_ab4] p1_mem_r256_ab4: P1_G_WIN=1957571798739704890876 x 2,686,518,528 ops/win @ 11520 g.
[LEDGER-CITE:P1_mem_r256_ab7] p1_mem_r256_ab7: P1_G_WIN=1957571798739704890876 x 393,984 ops/win @ 97536 g.
[LEDGER-CITE:P1_mem_r32_ab5] p1_mem_r32_ab5: P1_G_WIN=1957571798739704890876 x 26,584,645,632 ops/win @ 2976 g.
[LEDGER-CITE:P1_mem_r64_ab6] p1_mem_r64_ab6: P1_G_WIN=1957571798739704890876 x 36,538,552,960 ops/win @ 12096 g.
[LEDGER-CITE:P1_mem_r8_ab5] p1_mem_r8_ab5: P1_G_WIN=1957571798739704890876 x 26,584,645,632 ops/win @ 744 g.
[LEDGER-CITE:P1_mem_r8_ab6] p1_mem_r8_ab6: P1_G_WIN=1957571798739704890876 x 31,001,982,976 ops/win @ 1512 g.
[LEDGER-CITE:P1_mem_w256_ab12] p1_mem_w256_ab12: P1_G_WIN=1957571798739704890876 x 640 ops/win @ 3153918 g.
[LEDGER-CITE:P1_mem_w256_ab4] p1_mem_w256_ab4: P1_G_WIN=1957571798739704890876 x 2,684,403,712 ops/win @ 12318 g.
[LEDGER-CITE:P1_mem_w256_ab7] p1_mem_w256_ab7: P1_G_WIN=1957571798739704890876 x 393,216 ops/win @ 98558 g.
[LEDGER-CITE:P1_mem_w32_ab5] p1_mem_w32_ab5: P1_G_WIN=1957571798739704890876 x 4,096 ops/win @ 3134 g.
[LEDGER-CITE:P1_mem_w64_ab6] p1_mem_w64_ab6: P1_G_WIN=1957571798739704890876 x 5,605,776,000 ops/win @ 12414 g.
[LEDGER-CITE:P1_mem_w8_ab5] p1_mem_w8_ab5: P1_G_WIN=1957571798739704890876 x 53,169,291,392 ops/win @ 830 g.
[LEDGER-CITE:P1_mem_w8_ab6] p1_mem_w8_ab6: P1_G_WIN=1957571798739704890876 x 62,003,965,952 ops/win @ 1662 g.
[LEDGER-CITE:P1S_int32_add] p1_sort_int32_add: count=1 x 5,242,864 ops once per attack (phase1_sort_core_chunks_asc) @ 154 g.
[LEDGER-CITE:P1S_int32_and] p1_sort_int32_and: count=1 x 55,082,840 ops once per attack (phase1_sort_core_chunks_asc) @ 32 g.
[LEDGER-CITE:P1S_int32_equal] p1_sort_int32_equal: count=1 x 106,168,000 ops once per attack (phase1_sort_core_chunks_asc) @ 63 g.
[LEDGER-CITE:P1S_int32_select] p1_sort_int32_select: count=1 x 197,918,120 ops once per attack (phase1_sort_core_chunks_asc) @ 96 g.
[LEDGER-CITE:P1S_int32_subtract] p1_sort_int32_subtract: count=1 x 1,310,716 ops once per attack (phase1_sort_core_chunks_asc) @ 154 g.
[LEDGER-CITE:P1S_int32_ucompare] p1_sort_int32_ucompare: count=1 x 3,932,148 ops once per attack (phase1_sort_core_chunks_asc) @ 125 g.
[LEDGER-CITE:P1S_mem_r256_ab12] p1_sort_mem_r256_ab12: count=1 x 26,378,160 ops once per attack (phase1_sort_core_chunks_asc) @ 3144960 g.
[LEDGER-CITE:P1S_mem_w256_ab12] p1_sort_mem_w256_ab12: count=1 x 13,271,000 ops once per attack (phase1_sort_core_chunks_asc) @ 3153918 g.
[LEDGER-CITE:P1S_owr_rand256] p1_sort_owr_rand256: count=1 x 1 ops once per attack (phase1_sort_core_chunks_asc) @ 0 g.
[LEDGER-CITE:P2_int16_add] p2_int16_add: R40_G_MACRO=38720059190552804982784 x 154,618,822,656 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 0/hit) @ 74 g.
[LEDGER-CITE:P2_int16_and] p2_int16_and: R40_G_MACRO=38720059190552804982784 x 51,570,038,592 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 30,431,040/hit) @ 16 g.
[LEDGER-CITE:P2_int16_equal] p2_int16_equal: R40_G_MACRO=38720059190552804982784 x 137,430,564,864 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 0/hit) @ 31 g.
[LEDGER-CITE:P2_int16_or] p2_int16_or: R40_G_MACRO=38720059190552804982784 x 3,833,216 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 3,833,216/hit) @ 16 g.
[LEDGER-CITE:P2_int16_select] p2_int16_select: R40_G_MACRO=38720059190552804982784 x 26,156,208 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 26,156,208/hit) @ 48 g.
[LEDGER-CITE:P2_int16_xor] p2_int16_xor: R40_G_MACRO=38720059190552804982784 x 189,008,683,904 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 30,122,880/hit) @ 16 g.
[LEDGER-CITE:P2_int32_add] p2_int32_add: R40_G_MACRO=38720059190552804982784 x 3,580,567,477,264 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 38,306,569,232/hit) @ 154 g.
[LEDGER-CITE:P2_int32_and] p2_int32_and: R40_G_MACRO=38720059190552804982784 x 4,402,746,600,481 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 73,301,077,025/hit) @ 32 g.
[LEDGER-CITE:P2_int32_equal] p2_int32_equal: R40_G_MACRO=38720059190552804982784 x 152,722,605,928 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 15,290,992,488/hit) @ 63 g.
[LEDGER-CITE:P2_int32_or] p2_int32_or: R40_G_MACRO=38720059190552804982784 x 108,147,876,704 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 22,196,101,984/hit) @ 32 g.
[LEDGER-CITE:P2_int32_select] p2_int32_select: R40_G_MACRO=38720059190552804982784 x 1,602,302,065,133 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 21,743,090,157/hit) @ 96 g.
[LEDGER-CITE:P2_int32_subtract] p2_int32_subtract: R40_G_MACRO=38720059190552804982784 x 28,598,686,896 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 28,336,542,896/hit) @ 154 g.
[LEDGER-CITE:P2_int32_ucompare] p2_int32_ucompare: R40_G_MACRO=38720059190552804982784 x 1,705,791,953,292 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 19,189,701,004/hit) @ 125 g.
[LEDGER-CITE:P2_int32_xor] p2_int32_xor: R40_G_MACRO=38720059190552804982784 x 13,134,512,238,536 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 26,046,607,304/hit) @ 32 g.
[LEDGER-CITE:P2_int64_add] p2_int64_add: R40_G_MACRO=38720059190552804982784 x 1,677,721,602 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 1,677,721,600/hit) @ 314 g.
[LEDGER-CITE:P2_int64_and] p2_int64_and: R40_G_MACRO=38720059190552804982784 x 1,692,516,352 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 1,692,516,352/hit) @ 64 g.
[LEDGER-CITE:P2_int64_equal] p2_int64_equal: R40_G_MACRO=38720059190552804982784 x 415,837,506 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 415,837,504/hit) @ 127 g.
[LEDGER-CITE:P2_int64_or] p2_int64_or: R40_G_MACRO=38720059190552804982784 x 1,772,284,656 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 1,772,284,656/hit) @ 64 g.
[LEDGER-CITE:P2_int64_select] p2_int64_select: R40_G_MACRO=38720059190552804982784 x 18,910,848 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 18,910,848/hit) @ 192 g.
[LEDGER-CITE:P2_int64_ucompare] p2_int64_ucompare: R40_G_MACRO=38720059190552804982784 x 2 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 0/hit) @ 253 g.
[LEDGER-CITE:P2_int8_add] p2_int8_add: R40_G_MACRO=38720059190552804982784 x 4,194,304 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 4,194,304/hit) @ 34 g.
[LEDGER-CITE:P2_int8_and] p2_int8_and: R40_G_MACRO=38720059190552804982784 x 137,436,856,320 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 6,291,456/hit) @ 8 g.
[LEDGER-CITE:P2_int8_equal] p2_int8_equal: R40_G_MACRO=38720059190552804982784 x 3,145,728 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 3,145,728/hit) @ 15 g.
[LEDGER-CITE:P2_int8_subtract] p2_int8_subtract: R40_G_MACRO=38720059190552804982784 x 2,097,152 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 2,097,152/hit) @ 34 g.
[LEDGER-CITE:P2_int8_xor] p2_int8_xor: R40_G_MACRO=38720059190552804982784 x 137,434,759,168 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 4,194,304/hit) @ 8 g.
[LEDGER-CITE:P2_mem_r256_ab12] p2_mem_r256_ab12: R40_G_MACRO=38720059190552804982784 x 524,296 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 8/hit) @ 3144960 g.
[LEDGER-CITE:P2_mem_r256_ab4] p2_mem_r256_ab4: R40_G_MACRO=38720059190552804982784 x 10,048 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 10,048/hit) @ 11520 g.
[LEDGER-CITE:P2_mem_r256_ab7] p2_mem_r256_ab7: R40_G_MACRO=38720059190552804982784 x 49,248 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 49,248/hit) @ 97536 g.
[LEDGER-CITE:P2_mem_r32_ab5] p2_mem_r32_ab5: R40_G_MACRO=38720059190552804982784 x 207,692,544 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 207,692,544/hit) @ 2976 g.
[LEDGER-CITE:P2_mem_r64_ab6] p2_mem_r64_ab6: R40_G_MACRO=38720059190552804982784 x 413,319,953 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 413,319,953/hit) @ 12096 g.
[LEDGER-CITE:P2_mem_r8_ab5] p2_mem_r8_ab5: R40_G_MACRO=38720059190552804982784 x 207,692,544 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 207,692,544/hit) @ 744 g.
[LEDGER-CITE:P2_mem_r8_ab6] p2_mem_r8_ab6: R40_G_MACRO=38720059190552804982784 x 413,300,384 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 413,300,384/hit) @ 1512 g.
[LEDGER-CITE:P2_mem_w256_ab12] p2_mem_w256_ab12: R40_G_MACRO=38720059190552804982784 x 5 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 5/hit) @ 3153918 g.
[LEDGER-CITE:P2_mem_w256_ab4] p2_mem_w256_ab4: R40_G_MACRO=38720059190552804982784 x 7,936 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 7,936/hit) @ 12318 g.
[LEDGER-CITE:P2_mem_w256_ab7] p2_mem_w256_ab7: R40_G_MACRO=38720059190552804982784 x 49,152 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 49,152/hit) @ 98558 g.
[LEDGER-CITE:P2_mem_w32_ab5] p2_mem_w32_ab5: R40_G_MACRO=38720059190552804982784 x 32 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 32/hit) @ 3134 g.
[LEDGER-CITE:P2_mem_w64_ab6] p2_mem_w64_ab6: R40_G_MACRO=38720059190552804982784 x 20,625 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 20,625/hit) @ 12414 g.
[LEDGER-CITE:P2_mem_w8_ab5] p2_mem_w8_ab5: R40_G_MACRO=38720059190552804982784 x 415,385,089 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 415,385,089/hit) @ 830 g.
[LEDGER-CITE:P2_mem_w8_ab6] p2_mem_w8_ab6: R40_G_MACRO=38720059190552804982784 x 826,600,768 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 826,600,768/hit) @ 1662 g.
[LEDGER-CITE:P2_owr_rand256] p2_owr_rand256: R40_G_MACRO=38720059190552804982784 x 524,288 ops/macro (incl. A4_macro_regen_k6 epoch96 replay = 0/hit) @ 0 g.

---

## Appendix A & Appendix D: Complete Freestanding C99 Source Listing (`r40_b31_routeB_twophase_v18.c`, `131,187` bytes, SHA-256 `bdfc6f3b87c46a9daef139315fe79cf4ecdca0d251d058ce4344c16b22328035`)
```c
/*
 * r40_b31_routeB_twophase_v18.c — Self-Contained Two-Phase R40-SUPER-7 + 25b-CG 64-Step k6 Floating-W[15]
 * + Multi-Root CAP=(32,64,64) Stage-2/3 + Affine-SWAR F_13/F_12 + Deterministic CTR-Seeded Phase-1 (H11)
 * + 20 B/Core (A38 + A39 + 96-bit Epoch ID) Lossless On-Hit Regeneration + 100%-Stock Fixed-Wiring Batcher
 * Odd-Even Mergesort (M_max=32,768 = 4x8,192, N_batch=8,192, W_P2=65,536, K_MACRO=262,144, CAP_A48=2,
 * CAP_G1_MACRO=1 pairwise-H1 Markov, CAP_W15_COMP=64, Zero-ROM, Zero-RODATA, Zero-Bloom, Zero-Advice,
 * Zero-Pointer-Param-Stores, Zero-Variable-Shifts, mem_log2=20 <= 1 MiB)
 *
 * Compiles cleanly with: gcc -Os -ffreestanding -fno-jump-tables -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* Oracle primitive: 256 fresh independent uniform random bits per call */
typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

/* Phase-1 window, micro-batch & multi-root cap parameters (synchronized 1:1 to gate-ledger.json & claim.json) */
#ifndef P1_WIN_SUBWINS
#define P1_WIN_SUBWINS     16u                /* 16 calibrated 2^34 sub-windows => P1_WIN = 2^38 outer trials/window */
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS      64u                /* 64 nested u32 blocks of 2^28 trials per 2^34 sub-window */
#endif
#ifndef P1_MB_TRIALS
#define P1_MB_TRIALS      256u                /* 256 consecutive AL13 trials per compress40_reg CTR micro-batch (H11) */
#endif
#ifndef P1_WIN_MB_PER_BLK
#define P1_WIN_MB_PER_BLK 1048576u            /* 2^20 micro-batches x 256 = 2^28 outer trials per block */
#endif
#ifndef P1_EPOCH_MBS
#define P1_EPOCH_MBS     2048u                /* 2,048 micro-batches (524,288 trials) + 6b r5_idx per 96-bit epoch ID */
#endif
#define P1_REGEN_B0      409600u              /* Per-regen-epoch b=0 cap (E=392k in 524,288 trials, >30 sigma) */
#define P1_REGEN_BW_FREE 1650000u             /* Per-regen-epoch vfix=0 bw_step1 cap (E=1.59M, >30 sigma) */
#define P1_REGEN_BW_FIX  340000u              /* Per-regen-epoch vfix=1 bw_step1 cap (E=317k, >30 sigma) */
#define P1_REGEN_EQ13       192u              /* Per-regen-epoch eq13 cap (E=81.25 in 524,288, >12 sigma) */
#define P1_REGEN_F13         32u              /* Per-regen-epoch f13 cap (E=1.15 + 1 hit, P<10^-25) */
#define P1_REGEN_EQ12        16u              /* Per-regen-epoch eq12 cap (E<1e-4 + 1 hit) */
#define P1_REGEN_F12         32u              /* Per-regen-epoch f12 cap (== P1_CAP_I12, 0 clipping!) */
#define P1_REGEN_EQ10        64u              /* Per-regen-epoch eq10 cap (== P1_CAP_I11, 0 clipping!) */
#define P1_REGEN_S3           4u              /* Per-regen-epoch Stage-3 CE5 cap (E<1e-7 + 1 hit) */
#define P1_REGEN_S3_CALLS    40u              /* Per-regen-epoch scan_ch_s0_all cap (max=38 in 40,000 Cohort B tids) */
#define P1_REGEN_CHEQ2       64u              /* Per-regen-epoch cheq2_exists cap (== B_TUP=64) */
#define P1_REGEN_R5           1u              /* Exact 1 solve_cheq2_f6 call per G1 hit via 6-bit r5_idx in epoch96! */
#ifndef P1_CAP_B0
#define P1_CAP_B0        202500000u           /* Per 2^28 block b=0 scalar survivors (E=200.8M, >200 sigma) */
#define P1_CAP_BW_FREE   830000000u           /* Per 2^28 block vfix=0 bw_step1 calls (E=813.7M, >200 sigma) */
#define P1_CAP_BW_FIX    172000000u           /* Per 2^28 block vfix=1 bw_step1 calls (E=162.4M, >200 sigma) */
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13          81920u           /* Per 2^28 block (E~41,600, >100 sigma) */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13            2048u           /* Per 2^28 block (E=593.0, >30 sigma; 0 clipping!) */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12           1024u           /* Macro-window F_12 fwd-SWAR survivor cap (E~37 in 2^38; >100 sigma!) */
#endif
#ifndef P1_CAP_I12
#define P1_CAP_I12              32u           /* Multi-root F_12 cap per tid (1B F_12|F_13 EB99=16.1735 b) */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12             256u           /* Macro-window F_12 root dispatch cap (E~9.3 in 2^38) */
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11              64u           /* Multi-root F_11 cap per tid (100M F_11|F_12 EB99=10.9385 b) */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10            512u           /* Macro-window eq10 DFS cap */
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10              64u           /* Multi-root F_10 cap per tid (1B F_10|F_11 EB99=15.1591 b) */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3              256u           /* Macro-window F_10-root Stage-3 entry cap */
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP               32u           /* Per-stage multi-root cap for w9, w8, w7 */
#endif
#ifndef P1_CAP_S3_CALLS
#define P1_CAP_S3_CALLS        512u           /* Macro-window shared scan_ch_s0_all call cap */
#endif
#ifndef P1_CAP_CHEQ2
#define P1_CAP_CHEQ2           512u           /* Macro-window cheq2_exists pre-filter cap */
#endif
#ifndef P1_CAP_R5
#define P1_CAP_R5              128u           /* Macro-window exhaustive R5 cap (>= B_TUP=64) */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST        65536u           /* Exact degree gate for eq11/eq10 */
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST        512u           /* Output buffer slice size for F_11/F_10-passing roots */
#endif
#ifndef P1_TRIAL_DFS_CAP
#define P1_TRIAL_DFS_CAP      8192u           /* Hard program-enforced per-trial F_13 DFS cap B'=8,192 (0/1.100T hits) */
#endif
#ifndef P1_F12_DFS_ITERS
#define P1_F12_DFS_ITERS    567146u           /* Exact structural max of F_12 16-dim affine sheet (0 clipping!) */
#endif
#ifndef P1_SUBWIN_DFS_ITERS
#define P1_SUBWIN_DFS_ITERS 1700000000ULL     /* Per-2^34 sub-window budget (1.70B: 1.5x mu_decl=1.05B -> exp(-590)!) */
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST  4194304u           /* Worst-case DFS iter cap for eq11/eq10 */
#endif
#ifndef P1_OUT_CAP_R13
#define P1_OUT_CAP_R13          32u           /* F_13 output slice [0..31] inside g_r13_r12_union (F_12 uses [32..63]) */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK   0xFFFFFFFFu           /* FULL 32-bit schedule fibers in production */
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK      0xFFFFFFFFu           /* FULL 32-bit R5 (dW[5]==0) in production */
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM      262144u           /* Exhaustive 2^18 lo18 sweep */
#define P1_S3_TOT_ITERS   41943040u           /* 40M Stage-3 DFS iters/call (>37.95M max; 0/116,342 overflows!) */
#define P1_S3_TOT_LEAVES   6400000u           /* 6.4M Stage-3 leaves/call (>6.26M max; 0/116,342 overflows!) */
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP     33554432u           /* Exact 2^25 exhaustive R5 leaf bound (NAF(0x8303c180)=7 => <=2^25 roots!) */
#define P1_W6_DFS_ITERS  207692544u           /* Exact >= 207,692,541 global max R5 DFS iters over all 2^32 EL4 (0 clipping) */
#endif

/* Phase-1 CTR-seeding domain tag (H11: strictly separated from Phase-2 standard-IV B_0 stream) */
#define P1_CTR_DOM0     0x52343056u           /* ASCII "R40V" */
#define P1_CTR_DOM1     0x31385031u           /* ASCII "18P1" */

/* Phase-2 online Block-0 parameters (M_max=32,768 = 4x8,192, 20 B/core, N_batch=8,192, W_P2=65,536, K_MACRO=65,536, mem=20) */
#define R40_WIN_DRAWS        65536u           /* 65,536 consecutive W[15] draws per hoisted S_15 sub-window (8 x 8,192) */
#define R40_BATCH_DRAWS       8192u           /* Fixed-wiring Batcher Odd-Even sort batch size (2^13) */
#define R40_BATCHES_WIN          8u           /* 8 batches of 8,192 = 65,536 draws per sub-window */
#define R40_CORE_CHUNKS          4u           /* 4 identical sorted-ascending 8,192-core chunks */
#define R40_MAX_CORES        32768u           /* 4 * 8,192 = 32,768 distinct-(A38,A39) cores at 20 B/core = 655,360 B! */
#define R40_CORE_W256         4096u           /* 32,768 / 8 = 4,096 aligned 256-bit words (exact 2^12 => ab=12 ONLY!) */
#define R40_CAP_A48              2u           /* Per-subwindow 48-bit (A38+A39_lo16) cap (pairwise-H1 Markov <= 3.815e-6) */
#define R40_K_MACRO         262144u           /* 262,144 independent 65,536-draw sub-windows per 2^34-draw macro-window */
#define R40_CAP_G1_MACRO         1u           /* Per-macro-window 64-bit G1 regen cap (pairwise-H1 Markov <= 3.052e-5!) */
#define R40_CAP_W15_COMP        64u           /* Max 1q-SG floating-W[15] 40R confirms/walk (0 clipping: max_valid_w15=64) */
#define P1_G_WIN_HI      0x000000000000006AULL
#define P1_G_WIN_LO      0x1EC41B4B3A9445FCULL
#define R40_G_MACRO_HI   0x0000000000000833ULL
#define R40_G_MACRO_LO   0x04C3EE2457000000ULL
_Static_assert(P1_G_WIN_HI < 128ULL, "96-bit epoch ID requires P1_G_WIN < 2^71");

/* Public FIPS-180-4 SHA-256 IV and K[0..39] as pure compile-time immediate literals (0 B .rodata, 0 C arrays!) */
#define SHA256_IV0 0x6a09e667u
#define SHA256_IV1 0xbb67ae85u
#define SHA256_IV2 0x3c6ef372u
#define SHA256_IV3 0xa54ff53au
#define SHA256_IV4 0x510e527fu
#define SHA256_IV5 0x9b05688cu
#define SHA256_IV6 0x1f83d9abu
#define SHA256_IV7 0x5be0cd19u

#define SHA256_K00 0x428a2f98u
#define SHA256_K01 0x71374491u
#define SHA256_K02 0xb5c0fbcfu
#define SHA256_K03 0xe9b5dba5u
#define SHA256_K04 0x3956c25bu
#define SHA256_K05 0x59f111f1u
#define SHA256_K06 0x923f82a4u
#define SHA256_K07 0xab1c5ed5u
#define SHA256_K08 0xd807aa98u
#define SHA256_K09 0x12835b01u
#define SHA256_K10 0x243185beu
#define SHA256_K11 0x550c7dc3u
#define SHA256_K12 0x72be5d74u
#define SHA256_K13 0x80deb1feu
#define SHA256_K14 0x9bdc06a7u
#define SHA256_K15 0xc19bf174u
#define SHA256_K16 0xe49b69c1u
#define SHA256_K17 0xefbe4786u
#define SHA256_K18 0x0fc19dc6u
#define SHA256_K19 0x240ca1ccu
#define SHA256_K20 0x2de92c6fu
#define SHA256_K21 0x4a7484aau
#define SHA256_K22 0x5cb0a9dcu
#define SHA256_K23 0x76f988dau
#define SHA256_K24 0x983e5152u
#define SHA256_K25 0xa831c66du
#define SHA256_K26 0xb00327c8u
#define SHA256_K27 0xbf597fc7u
#define SHA256_K28 0xc6e00bf3u
#define SHA256_K29 0xd5a79147u
#define SHA256_K30 0x06ca6351u
#define SHA256_K31 0x14292967u
#define SHA256_K32 0x27b70a85u
#define SHA256_K33 0x2e1b2138u
#define SHA256_K34 0x4d2c6dfcu
#define SHA256_K35 0x53380d13u
#define SHA256_K36 0x650a7354u
#define SHA256_K37 0x766a0abbu
#define SHA256_K38 0x81c2c92eu
#define SHA256_K39 0x92722c85u

/* Public mathematical constants of the R40-SUPER-7 b=31 (DK=2^31) Route-B (dW[5]==0) ring */
#define B31_DK         0x80000000u
#define RING_CA        0x0b4d133cu
#define RING_CE        0x8aa5001au
#define RING_APM       0xa2140240u
#define RING_W16_REF   0x9ed25b84u
#define RING_W15_L     0x3f397eabu
#define RING_W14_L     0xea045ba5u
#define RING_W4_REF    0xa1004f89u
#define RING_W5_REF    0x55555555u
#define RING_DW15      0xeeffe000u
#define RING_DW14      0x0a020000u
#define RING_DW13      0x7cfc3e80u
#define RING_DW12      0x01f59e2cu
#define RING_DW11      0xffe03000u
#define RING_DW10      0x0c03b998u
#define RING_DW9       0x4001843fu
#define RING_DW4       0x8303c180u

/* Exact R40-SUPER-7 F_13 3-sheet & F_12 1-sheet not-w affine masks */
#define F13_VMASK_BR0  0x05045e80u
#define F13_VVAL_BR0   0x01004e80u
#define F13_VMASK_BR1  0x05047e80u
#define F13_VVAL_BR1   0x01005e80u
#define F13_VMASK_BR2  0x05043e80u
#define F13_VVAL_BR2   0x01003e80u
#define F12_VMASK      0x0e0ba674u
#define F12_VVAL       0x0800a250u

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

/* Exact 256-bit (32-byte) aligned word containers */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
typedef struct { u32 v[8];  } blk8_u32_t;
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be 32 B");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be 32 B");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be 32 B");
_Static_assert(sizeof(blk8_u32_t) == 32u, "blk8_u32_t must be 32 B");

typedef struct {
    u32 AL8, AR8, AL7, AR7, AL6, AR6;
    u32 EL11, ER11, EL10, ER10;
    u32 T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R;
    u32 T1_8_Lb, T1_8_Rb, CE8_Lb, CE8_Rb;
    u32 EL9_b, ER9_b;
    u32 w13, w12, ep0, ep1, ep2;
} f12_surv_t;

typedef struct { u32 ok, A0, B0; } ver_res_t;
typedef struct { u32 ok, w, cap_hit; } root1_t;
typedef struct { u32 cnt, iters; } ext13_res_t;
typedef struct { u32 ep0, ep1, ep2; } epoch96_t;
typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;
typedef struct { u32 ok; state8_t s4; blk16_t wl, wr; u32 A0, B0; } recon_res_t;

static f12_surv_t  g_surv_f12;
static state8_t    g_p1_key;
static recon_res_t g_regen_res;

/* M = 32,768 = 4 * 8,192 compact 20 B/core aligned 256-bit banks (655,360 B = 640 KiB, ab=12 ONLY, 0 u8 bank!):
 *   g_c_A38[4096] (128 KiB), g_c_A39[4096] (128 KiB), g_ep0..g_ep2[4096] (3 * 128 = 384 KiB) */
static blk8_u32_t g_c_A38[R40_CORE_W256]  __attribute__((aligned(32)));
static blk8_u32_t g_c_A39[R40_CORE_W256]  __attribute__((aligned(32)));
static blk8_u32_t g_ep0[R40_CORE_W256]    __attribute__((aligned(32)));
static blk8_u32_t g_ep1[R40_CORE_W256]    __attribute__((aligned(32)));
static blk8_u32_t g_ep2[R40_CORE_W256]    __attribute__((aligned(32)));
static u32 g_ncores = 0u;

/* Fixed-wiring Batcher Odd-Even Sort (8,192) & Merge (16,384) 8 B/rec SoA banks (196,608 B = 192 KiB; 0 dyn RAM!) */
static u32 g_draw_k[R40_BATCH_DRAWS]         __attribute__((aligned(32))); /* 32 KiB */
static u32 g_draw_p[R40_BATCH_DRAWS]         __attribute__((aligned(32))); /* 32 KiB */
static u32 g_mrg_k[2u * R40_BATCH_DRAWS]     __attribute__((aligned(32))); /* 64 KiB */
static u32 g_mrg_p[2u * R40_BATCH_DRAWS]     __attribute__((aligned(32))); /* 64 KiB */

/* Phase-1 & Regeneration single-contiguous aligned 256-bit union banks (13,568 B total; ZERO pointer-param stores!) */
static blk8_u32_t g_r13_r12_union[16]        __attribute__((aligned(32))); /* ab=4 (512 B: [0..31]=r13, [32..63]=r12) */
static blk8_u32_t g_r11_r10_union[128]       __attribute__((aligned(32))); /* ab=7 (4 KiB: [0..511]=r11, [512..1023]=r10) */
static blk8_u32_t g_s3_union[16]             __attribute__((aligned(32))); /* ab=4 (512 B: [0..31]=w9, [32..63]=w8, [64..95]=w7) */
static w256_u64_t g_ext_reach[64]            __attribute__((aligned(32))); /* ab=6 (2 KiB) */
static w256_u64_t g_ext_valid[64]            __attribute__((aligned(32))); /* ab=6 (2 KiB) */
static w256_u8_t  g_ext_stk_su[64]           __attribute__((aligned(32))); /* ab=6 (2 KiB) */
static w256_u32_t g_f6_vnext[32]             __attribute__((aligned(32))); /* ab=5 (1 KiB) */
static w256_u8_t  g_f6_stk_su[32]            __attribute__((aligned(32))); /* ab=5 (1 KiB) */

/* Window-, block-, and epoch-level static worst-case counters */
static u64 g_win_it_rem    = 0ULL;
static u32 g_blk_b0        = 0u;
static u32 g_blk_bw_free   = 0u;
static u32 g_blk_bw_fix    = 0u;
static u32 g_blk_eq13      = 0u;
static u32 g_blk_f13       = 0u;
static u32 g_ep_r5_cnt     = 0u;
static u32 g_win_eq12      = 0u;
static u32 g_win_f12       = 0u;
static u32 g_win_eq10      = 0u;
static u32 g_win_s3        = 0u;
static u32 g_win_s3_calls  = 0u;
static u32 g_win_cheq2     = 0u;
static u32 g_win_r5        = 0u;
static u32 g_macro_g1      = 0u;
u8  g_r40_out_m0[128];
u8  g_r40_out_m1[128];
u32 g_r40_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Pure compile-time literal rotate macros (ZERO variable shifts, ZERO helper-parameter shifts => VARSHIFT ok!) */
#define RR1(x) ((((u32)(x)) >> 1u) | (((u32)(x)) << 31u))
#define RL1(x) ((((u32)(x)) << 1u) | (((u32)(x)) >> 31u))
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit / 16-bit single-bit extractors (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x, u32 idx) {
    x = ((idx >> 3u) & 1u) ? (x >> 8u) : x;
    x = ((idx >> 2u) & 1u) ? (x >> 4u) : x;
    x = ((idx >> 1u) & 1u) ? (x >> 2u) : x;
    x = ( idx        & 1u) ? (x >> 1u) : x;
    return x & 1u;
}

/* Aligned 256-bit bank lane selectors (explicit 3-level select tree; ZERO pointer params, ZERO u8 core bank!) */
ALWAYS_INLINE u32 sel8_u32(blk8_u32_t w, u32 lane) {
    u32 l0 = (lane & 1u) ? w.v[1] : w.v[0], l1 = (lane & 1u) ? w.v[3] : w.v[2];
    u32 l2 = (lane & 1u) ? w.v[5] : w.v[4], l3 = (lane & 1u) ? w.v[7] : w.v[6];
    u32 m0 = (lane & 2u) ? l1 : l0, m1 = (lane & 2u) ? l3 : l2;
    return (lane & 4u) ? m1 : m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w, u32 lane, u32 val) {
    w.v[0] = (lane == 0u) ? val : w.v[0]; w.v[1] = (lane == 1u) ? val : w.v[1];
    w.v[2] = (lane == 2u) ? val : w.v[2]; w.v[3] = (lane == 3u) ? val : w.v[3];
    w.v[4] = (lane == 4u) ? val : w.v[4]; w.v[5] = (lane == 5u) ? val : w.v[5];
    w.v[6] = (lane == 6u) ? val : w.v[6]; w.v[7] = (lane == 7u) ? val : w.v[7];
    return w;
}

/* Direct bank accessors (ab=12 w=256 for ALL 5 core banks; ZERO pointer parameters!) */
ALWAYS_INLINE u32 rd_r13(u32 idx)    { return sel8_u32(g_r13_r12_union[(idx >> 3u) & 15u], idx & 7u); }
ALWAYS_INLINE void wr_r13(u32 idx, u32 val) { u32 w = (idx >> 3u) & 15u; g_r13_r12_union[w] = upd8_u32(g_r13_r12_union[w], idx & 7u, val); }
ALWAYS_INLINE u32 rd_r12(u32 idx)    { u32 a = (32u + idx) & 127u; return sel8_u32(g_r13_r12_union[a >> 3u], a & 7u); }
ALWAYS_INLINE void wr_r12(u32 idx, u32 val) { u32 a = (32u + idx) & 127u; u32 w = a >> 3u; g_r13_r12_union[w] = upd8_u32(g_r13_r12_union[w], a & 7u, val); }
ALWAYS_INLINE u32 rd_r11_10(u32 idx) { return sel8_u32(g_r11_r10_union[(idx >> 3u) & 127u], idx & 7u); }
ALWAYS_INLINE void wr_r11_10(u32 idx, u32 val) { u32 w = (idx >> 3u) & 127u; g_r11_r10_union[w] = upd8_u32(g_r11_r10_union[w], idx & 7u, val); }
ALWAYS_INLINE u32 rd_s3(u32 idx)     { return sel8_u32(g_s3_union[(idx >> 3u) & 15u], idx & 7u); }
ALWAYS_INLINE void wr_s3(u32 idx, u32 val) { u32 w = (idx >> 3u) & 15u; g_s3_union[w] = upd8_u32(g_s3_union[w], idx & 7u, val); }

ALWAYS_INLINE u32 rd_c_A38(u32 idx)  { return sel8_u32(g_c_A38[idx >> 3u], idx & 7u); }
ALWAYS_INLINE u32 rd_c_A39(u32 idx)  { return sel8_u32(g_c_A39[idx >> 3u], idx & 7u); }
ALWAYS_INLINE u32 rd_ep0(u32 idx)    { return sel8_u32(g_ep0[idx >> 3u],   idx & 7u); }
ALWAYS_INLINE u32 rd_ep1(u32 idx)    { return sel8_u32(g_ep1[idx >> 3u],   idx & 7u); }
ALWAYS_INLINE u32 rd_ep2(u32 idx)    { return sel8_u32(g_ep2[idx >> 3u],   idx & 7u); }

ALWAYS_INLINE void wr_core_slot(u32 idx, u32 a38, u32 a39, epoch96_t ep) {
    u32 w = idx >> 3u, l = idx & 7u;
    g_c_A38[w] = upd8_u32(g_c_A38[w], l, a38);
    g_c_A39[w] = upd8_u32(g_c_A39[w], l, a39);
    g_ep0[w]   = upd8_u32(g_ep0[w],   l, ep.ep0);
    g_ep1[w]   = upd8_u32(g_ep1[w],   l, ep.ep1);
    g_ep2[w]   = upd8_u32(g_ep2[w],   l, ep.ep2);
}

/* Exact bijective 96-bit epoch packer: (win_lo:64, win_hi:7, sub:4, blk:6, mb>>11:9, r5_idx:6) = 96 bits! */
ALWAYS_INLINE epoch96_t pack_epoch96(u64 win_lo, u64 win_hi, u32 sub, u32 blk, u32 mb, u32 r5_idx) {
    epoch96_t e;
    e.ep2 = (u32)(((win_hi & 0x7FULL) << 25u) | (win_lo >> 39u));
    e.ep1 = (u32)(win_lo >> 7u);
    e.ep0 = (u32)(((u32)(win_lo & 0x7FULL) << 25u) | ((sub & 0xFu) << 21u) | ((blk & 0x3Fu) << 15u)
                | (((mb >> 11u) & 0x1FFu) << 6u) | (r5_idx & 0x3Fu));
    return e;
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

LOCAL_NOINLINE state8_t compress40_reg(state8_t cv, blk16_t m) {
    u32 w0 = m.w[0],  w1 = m.w[1],  w2 = m.w[2],  w3 = m.w[3];
    u32 w4 = m.w[4],  w5 = m.w[5],  w6 = m.w[6],  w7 = m.w[7];
    u32 w8 = m.w[8],  w9 = m.w[9],  w10 = m.w[10], w11 = m.w[11];
    u32 w12 = m.w[12], w13 = m.w[13], w14 = m.w[14], w15 = m.w[15];
    u32 a = cv.w[0], b = cv.w[1], c = cv.w[2], d = cv.w[3];
    u32 e = cv.w[4], f = cv.w[5], g = cv.w[6], h = cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K00);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K01);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K02);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K03);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K04);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K05);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K06);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K07);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K08);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K09);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K10);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K12);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K14);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K15);
    R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K16);
    R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K17);
    R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K18);
    R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K19);
    R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K20);
    R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K21);
    R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K22);
    R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K23);
    R40_EXP_STEP(w8,  w6,  w1,  w9,  SHA256_K24);
    R40_EXP_STEP(w9,  w7,  w2,  w10, SHA256_K25);
    R40_EXP_STEP(w10, w8,  w3,  w11, SHA256_K26);
    R40_EXP_STEP(w11, w9,  w4,  w12, SHA256_K27);
    R40_EXP_STEP(w12, w10, w5,  w13, SHA256_K28);
    R40_EXP_STEP(w13, w11, w6,  w14, SHA256_K29);
    R40_EXP_STEP(w14, w12, w7,  w15, SHA256_K30);
    R40_EXP_STEP(w15, w13, w8,  w0,  SHA256_K31);
    R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K32);
    R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K33);
    R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K34);
    R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K35);
    R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K36);
    R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K37);
    R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K38);
    R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K39);
    state8_t out;
    out.w[0] = cv.w[0] + a; out.w[1] = cv.w[1] + b; out.w[2] = cv.w[2] + c; out.w[3] = cv.w[3] + d;
    out.w[4] = cv.w[4] + e; out.w[5] = cv.w[5] + f; out.w[6] = cv.w[6] + g; out.w[7] = cv.w[7] + h;
    return out;
}

ALWAYS_INLINE void store_out_m0_u32(u32 off, u32 v) {
    g_r40_out_m0[off]      = (u8)(v >> 24u); g_r40_out_m0[off + 1u] = (u8)(v >> 16u);
    g_r40_out_m0[off + 2u] = (u8)(v >> 8u);  g_r40_out_m0[off + 3u] = (u8)(v);
}
ALWAYS_INLINE void store_out_m1_u32(u32 off, u32 v) {
    g_r40_out_m1[off]      = (u8)(v >> 24u); g_r40_out_m1[off + 1u] = (u8)(v >> 16u);
    g_r40_out_m1[off + 2u] = (u8)(v >> 8u);  g_r40_out_m1[off + 3u] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: R40-SUPER-7 + 25b-CG SWAR + EXACT ADJOINT REVERSE PRUNING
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

ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u16 A, u16 B, u16 C, u16 D, u16 br_m,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2);
    u16 k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (u16)(g1 ^ g2)));
    u16 p_odd = (u16)(s0_ ^ br_m);
    u16 g_sub = (u16)(((u16)(~s0_)) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub);
    u16 t2 = (u16)(k2 ^ ((u16)(~k1) & g_sub));
    u32 p_odd32 = (u32)p_odd | ((u32)p_odd << 16u);
    u32 t1_32 = (u32)t1 | ((u32)t1 << 16u), t2_32 = (u32)t2 | ((u32)t2 << 16u);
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

ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u16 A, u16 B, u16 C, u16 D, u16 br_m,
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
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2);
    u16 k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (u16)(g1 ^ g2)));
    u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)(((u16)(~s0_)) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ ((u16)(~k1) & g_sub));
    u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL);
    u16 v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
    u16 m00 = (u16)(~t2 & ~t1), m01 = (u16)(~t2 & t1);
    u16 m10 = (u16)( t2 & ~t1), m11 = (u16)( t2 & t1);
    u16 c0 = (u16)((u16)(~p_odd) & (u16)((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11)));
    u16 mid = (u16)((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11));
    u16 c2 = (u16)((u16)(~p_odd) & mid);
    u16 c1 = (u16)(  p_odd  & mid);
    u16 c3 = (u16)(  p_odd  & (u16)((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11)));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

ALWAYS_INLINE u64 bw_b0_scalar(u8 a1_mb, u8 a1_mx, u8 a2_mb, u8 a2_mx,
                               u8 e1_cb, u8 e1_ce, u8 e2_cb, u8 e2_ce,
                               u8 ba1, u8 ba2, u8 be1, u8 be2, u8 br) {
    u8 t0 = (u8)((u8)(8u + (u8)(a1_mb ^ (a1_mx & ba1)) + (u8)(e2_cb ^ (e2_ce & be2)))
               - (u8)((u8)(a2_mb ^ (a2_mx & ba2)) + (u8)(e1_cb ^ (e1_ce & be1)) + br));
    u8 t1 = (u8)((u8)(8u + (u8)(a1_mb ^ (a1_mx & (u8)(ba1 ^ 1u))) + (u8)(e2_cb ^ (e2_ce & (u8)(be2 ^ 1u))))
               - (u8)((u8)(a2_mb ^ (a2_mx & (u8)(ba2 ^ 1u))) + (u8)(e1_cb ^ (e1_ce & (u8)(be1 ^ 1u))) + br));
    u64 cur = 0ULL;
    if ((u8)(t0 & 1u) == 0u) {
        u8 nceq = (u8)(((u8)(t0 >> 1u) - 2u) & 3u);
        cur |= (nceq == 1u) ? (1ULL << 16u) : ((nceq == 2u) ? (1ULL << 32u) : (1ULL << 48u));
    }
    if ((u8)(t1 & 1u) == 0u) {
        u8 nceq = (u8)(((u8)(t1 >> 1u) - 2u) & 3u);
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

ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st, u32 vfix, u32 vval) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u16 br_m = br ? (u16)0xFFFFu : (u16)0u;
    u16 a1_mx = (st.a1_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 A0 = (st.a1_mb & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1 ? (u16)0x00FFu : (u16)0xFF00u));
    u16 e2_ce = (st.e2_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 B0 = (st.e2_cb & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2 ? (u16)0x5555u : (u16)0xAAAAu));
    u16 a2_mx = (st.a2_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 C0 = (u16)(~((st.a2_mb & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2 ? (u16)0x0F0Fu : (u16)0xF0F0u))));
    u16 e1_ce = (st.e1_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 D0 = (u16)(~((st.e1_cb & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1 ? (u16)0x3333u : (u16)0xCCCCu))));
    if (vfix) {
        if (vval == 0u) {
            st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u);
        } else {
            st.cur = bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                   (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1, ba2, be1, be2, 1u);
        }
    } else {
        st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
               | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                               (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1, ba2, be1, be2, 1u);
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

/* Exact R40-SUPER-7 F_13 3-sheet zero-variable-shift affine bit oracle (9,472 = 8,192 + 1,024 + 256 roots!) */
ALWAYS_INLINE u32 f13_forced_wbit_const(u32 br, u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
    if (vm0) return vv0 ^ 1u;
    if (sp == 3u)  return ((w_acc >> 30u) ^ 1u) & 1u;
    if (sp == 5u)  return (w_acc >> 28u) & 1u;
    if (sp == 20u) return ((w_acc >> 13u) ^ 1u) & 1u;
    if (sp == 21u) return ((w_acc >> 17u) ^ 1u) & 1u;
    if (sp == 22u) return ((w_acc >> 11u) ^ 1u) & 1u;
    if (sp == 23u) return (w_acc >> 17u) & 1u;
    if (sp == 28u) return (w_acc >> 4u) & 1u;
    if (sp == 29u) return (w_acc >> 4u) & 1u;
    if (br == 0u) {
        if (sp == 27u) return ((w_acc >> 21u) ^ 1u) & 1u;
        if (sp == 31u) return ((w_acc >> 2u) ^ (w_acc >> 17u)) & 1u;
        return 2u;
    } else if (br == 1u) {
        if (sp == 17u) return ((w_acc >> 15u) ^ 1u) & 1u;
        if (sp == 27u) return ((w_acc >> 21u) ^ 1u) & 1u;
        if (sp == 30u) return (w_acc >> 4u) & 1u;
        if (sp == 31u) return ((w_acc >> 2u) ^ (w_acc >> 17u)) & 1u;
        return 2u;
    } else {
        if (sp == 14u) return ((w_acc >> 19u) ^ 1u) & 1u;
        if (sp == 16u) return ((w_acc >> 17u) ^ 1u) & 1u;
        if (sp == 17u) return ((w_acc >> 15u) ^ 1u) & 1u;
        if (sp == 25u) return (w_acc >> 8u) & 1u;
        if (sp == 27u) return (w_acc >> 6u) & 1u;
        if (sp == 30u) return (w_acc >> 4u) & 1u;
        if (sp == 31u) return 1u;
        return 2u;
    }
}

/* Exact R40-SUPER-7 F_12 single 16-dim affine bit oracle (65,536 roots; ZERO pointer params!) */
ALWAYS_INLINE u32 f12_forced_wbit_const(u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
    if (vm0) return vv0 ^ 1u;
    if (sp == 29u) return ((w_acc >> 11u) ^ 1u) & 1u;
    if (sp == 31u) return (w_acc >> 21u) & 1u;
    return 2u;
}

/* Exact F_13 affine-fused SWAR + adjoint + register-rotate DFS extractor (writes ONLY to g_r13_r12_union[0..31]!) */
LOCAL_NOINLINE ext13_res_t extract_f13_affine(lsbeq_t eq_not, u32 br, u32 max_iters, u32 use_win_budget) {
    ext13_res_t er; er.cnt = 0u; er.iters = 0u;
    u32 vmask_w = (br == 0u) ? F13_VMASK_BR0 : ((br == 1u) ? F13_VMASK_BR1 : F13_VMASK_BR2);
    u32 vval_w  = (br == 0u) ? F13_VVAL_BR0  : ((br == 1u) ? F13_VVAL_BR1  : F13_VVAL_BR2);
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
        u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                cur = bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return er;
        a1_mb_w = RR1(a1_mb_w); a1_mx_w = RR1(a1_mx_w);
        a2_mb_w = RR1(a2_mb_w); a2_mx_w = RR1(a2_mx_w);
        e1_cb_w = RR1(e1_cb_w); e1_ce_w = RR1(e1_ce_w);
        e2_cb_w = RR1(e2_cb_w); e2_ce_w = RR1(e2_ce_w);
        ca1_w = RR1(ca1_w); ca2_w = RR1(ca2_w);
        ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w);
        vmask_w = RR1(vmask_w); vval_w = RR1(vval_w);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
        a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
        e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
        e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
        ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
        ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
        vmask_w = RL1(vmask_w); vval_w = RL1(vval_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
        u64 rev;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                rev = bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                        (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return er;

    u32 sp = 0u, w_acc = 0u, cnt = 0u;
    g_ext_stk_su[0].v = 2u;
    u32 rem_it = max_iters;
    if (use_win_budget && g_win_it_rem < (u64)rem_it) rem_it = (u32)g_win_it_rem;
    u32 iter = 0u;
    for (iter = 0u; iter < rem_it && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (cnt < P1_OUT_CAP_R13) { wr_r13(cnt, w_acc); cnt++; }
            sp--;
            w_acc <<= 1u;
            a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
            a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
            e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
            e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
            ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
            ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
            vmask_w = RL1(vmask_w); vval_w = RL1(vval_w);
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
                a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
                a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
                e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
                e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
                ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
                ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
                vmask_w = RL1(vmask_w); vval_w = RL1(vval_w);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((ui + 1u) << 6u) | s);
        u32 wbit = (fw < 2u) ? fw : ui;
        u32 u = wbit ^ 1u;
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
                a1_mb_w = RR1(a1_mb_w); a1_mx_w = RR1(a1_mx_w);
                a2_mb_w = RR1(a2_mb_w); a2_mx_w = RR1(a2_mx_w);
                e1_cb_w = RR1(e1_cb_w); e1_ce_w = RR1(e1_ce_w);
                e2_cb_w = RR1(e2_cb_w); e2_ce_w = RR1(e2_ce_w);
                ca1_w = RR1(ca1_w); ca2_w = RR1(ca2_w);
                ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w);
                vmask_w = RR1(vmask_w); vval_w = RR1(vval_w);
            }
        }
    }
    if (use_win_budget) {
        g_win_it_rem = (g_win_it_rem > (u64)iter) ? (g_win_it_rem - (u64)iter) : 0ULL;
    }
    er.iters = iter;
    if (sp <= 32u) return er;
    er.cnt = cnt;
    return er;
}

/* Exact F_12 single 16-dim affine SWAR + adjoint + multi-root DFS extractor (CAP_I12=32 -> g_r13_r12_union[32..63]!) */
LOCAL_NOINLINE u32 extract_f12_affine_multi(lsbeq_t eq_not, u32 use_eq12_cap) {
    u32 vmask_w = F12_VMASK, vval_w = F12_VVAL;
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
        u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                cur = bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = RR1(a1_mb_w); a1_mx_w = RR1(a1_mx_w);
        a2_mb_w = RR1(a2_mb_w); a2_mx_w = RR1(a2_mx_w);
        e1_cb_w = RR1(e1_cb_w); e1_ce_w = RR1(e1_ce_w);
        e2_cb_w = RR1(e2_cb_w); e2_ce_w = RR1(e2_ce_w);
        ca1_w = RR1(ca1_w); ca2_w = RR1(ca2_w);
        ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w);
        vmask_w = RR1(vmask_w); vval_w = RR1(vval_w);
    }
    u32 eq12_cap = use_eq12_cap ? P1_CAP_EQ12 : P1_REGEN_EQ12;
    if (g_win_eq12 >= eq12_cap) return 0u;
    g_win_eq12++;
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
        a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
        e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
        e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
        ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
        ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
        vmask_w = RL1(vmask_w); vval_w = RL1(vval_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
        u64 rev;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                rev = bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                        (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, w_acc = 0u, cnt = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < P1_F12_DFS_ITERS && sp <= 32u && cnt < P1_CAP_I12; iter++) {
        if (sp == 32u) {
            wr_r12(cnt, w_acc); cnt++;
            sp--;
            w_acc <<= 1u;
            a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
            a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
            e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
            e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
            ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
            ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
            vmask_w = RL1(vmask_w); vval_w = RL1(vval_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 ui = packed >> 6u;
        u32 fw = f12_forced_wbit_const(sp, w_acc, vmask_w & 1u, vval_w & 1u);
        u32 lim_u = (fw < 2u) ? 1u : 2u;
        if (ui >= lim_u) {
            sp--;
            if (sp <= 32u) {
                w_acc <<= 1u;
                a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
                a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
                e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
                e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
                ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
                ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
                vmask_w = RL1(vmask_w); vval_w = RL1(vval_w);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((ui + 1u) << 6u) | s);
        u32 wbit = (fw < 2u) ? fw : ui;
        u32 u = wbit ^ 1u;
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
                a1_mb_w = RR1(a1_mb_w); a1_mx_w = RR1(a1_mx_w);
                a2_mb_w = RR1(a2_mb_w); a2_mx_w = RR1(a2_mx_w);
                e1_cb_w = RR1(e1_cb_w); e1_ce_w = RR1(e1_ce_w);
                e2_cb_w = RR1(e2_cb_w); e2_ce_w = RR1(e2_ce_w);
                ca1_w = RR1(ca1_w); ca2_w = RR1(ca2_w);
                ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w);
                vmask_w = RR1(vmask_w); vval_w = RR1(vval_w);
            }
        }
    }
    return cnt;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1(st, 0u, 0u);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Single-contiguous union RAM extractor for eq11 (base_off=0) & eq10 (base_off=512); ZERO pointer params! */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 base_off, u32 out_cap, u32 d_max, u32 max_iters) {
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
        u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = RR1(a1_mb_w); a1_mx_w = RR1(a1_mx_w);
        a2_mb_w = RR1(a2_mb_w); a2_mx_w = RR1(a2_mx_w);
        e1_cb_w = RR1(e1_cb_w); e1_ce_w = RR1(e1_ce_w);
        e2_cb_w = RR1(e2_cb_w); e2_ce_w = RR1(e2_ce_w);
        ca1_w = RR1(ca1_w); ca2_w = RR1(ca2_w);
        ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
        a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
        e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
        e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
        ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
        ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        vnext = g_ext_reach[b].v & rev;
        g_ext_valid[b].v = vnext;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 11u) {
                ok = (((ds0_add(w, RING_DW11) + RING_DW10) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 10u) {
                ok = (((ds0_add(w, RING_DW10) + RING_DW9 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) { wr_r11_10((base_off + cnt) & 1023u, w); cnt++; }
            sp--;
            acc <<= 1u;
            a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
            a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
            e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
            e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
            ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
            ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = RL1(a1_mb_w); a1_mx_w = RL1(a1_mx_w);
                a2_mb_w = RL1(a2_mb_w); a2_mx_w = RL1(a2_mx_w);
                e1_cb_w = RL1(e1_cb_w); e1_ce_w = RL1(e1_ce_w);
                e2_cb_w = RL1(e2_cb_w); e2_ce_w = RL1(e2_ce_w);
                ca1_w = RL1(ca1_w); ca2_w = RL1(ca2_w);
                ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w);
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
                a1_mb_w = RR1(a1_mb_w); a1_mx_w = RR1(a1_mx_w);
                a2_mb_w = RR1(a2_mb_w); a2_mx_w = RR1(a2_mx_w);
                e1_cb_w = RR1(e1_cb_w); e1_ce_w = RR1(e1_ce_w);
                e2_cb_w = RR1(e2_cb_w); e2_ce_w = RR1(e2_ce_w);
                ca1_w = RR1(ca1_w); ca2_w = RR1(ca2_w);
                ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Register-only zero-ROM constant-shift 4-bit nibble forward/backward transitions */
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
    u32 o00 = s3_nib_fwd(lo4, d_00), o01 = s3_nib_fwd(lo4, d_01);
    u32 o10 = s3_nib_fwd(hi4, d_10), o11 = s3_nib_fwd(hi4, d_11);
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

/* Deterministic (start_lo=0) single-contiguous union RAM Stage-3 Ch/s0 solver (g_s3_union[16], ab=4 w=256) */
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt,
                                  u32 base_off, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u32 dw_hi_0 = dW >> 18u, k_lo_0 = K_tgt;
    u32 n_found = 0u, tot_it = 0u, tot_leaves = 0u;

    for (u32 lo = 0u; lo < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES; lo++) {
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
                        if (n_found < out_cap) { wr_s3((base_off + n_found) & 127u, w); n_found++; }
                    }
                }
                sp--;
                stk_su >>= 5u;
                hi_acc <<= 1u;
                dw_w = RL1(dw_w); kl_w = RL1(kl_w); cr_w = RL1(cr_w);
                cl_w = RL1(cl_w); sl_w = RL1(sl_w); sr_w = RL1(sr_w);
                continue;
            }
            u32 top = (u32)(stk_su & 31ULL);
            u32 wb  = top >> 3u;
            if (wb >= 2u) {
                sp--;
                stk_su >>= 5u;
                if (sp <= 11u) {
                    hi_acc <<= 1u;
                    dw_w = RL1(dw_w); kl_w = RL1(kl_w); cr_w = RL1(cr_w);
                    cl_w = RL1(cl_w); sl_w = RL1(sl_w); sr_w = RL1(sr_w);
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
                    dw_w = RR1(dw_w); kl_w = RR1(kl_w); cr_w = RR1(cr_w);
                    cl_w = RR1(cl_w); sl_w = RR1(sl_w); sr_w = RR1(sr_w);
                }
            }
        }
    }
    return n_found;
}

/* Register-only 16-state R5 transition helpers */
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
ALWAYS_INLINE u32 f6_bk_nib(u32 t0, u32 t1, u32 t2, u32 t3, u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm, u32 ce1, u32 ce2, u32 u) {
    u32 se1 = be1 + u + ce1, se2 = be2 + u + ce2;
    u32 nce1 = se1 >> 1u, nce2 = se2 >> 1u;
    u32 dst = nce1 ? (nce2 ? t3 : t2) : (nce2 ? t1 : t0);
    if (rm) {
        u32 del = 6u + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br;
        return s3_nib_bwd(dst, del);
    }
    return ((dst & 4u) != 0u) ? 0xFu : 0u;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt, u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm) {
    u32 t0 = vnxt & 0xFu, t1 = (vnxt >> 4u) & 0xFu, t2 = (vnxt >> 8u) & 0xFu, t3 = (vnxt >> 12u) & 0xFu;
    u32 q0 = f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 0u,0u,0u)
           | f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 0u,0u,1u);
    u32 q1 = f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 0u,1u,0u)
           | f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 0u,1u,1u);
    u32 q2 = f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 1u,0u,0u)
           | f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 1u,0u,1u);
    u32 q3 = f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 1u,1u,0u)
           | f6_bk_nib(t0,t1,t2,t3, be1,be2,br,c1b,c1e,c2b,c2e,rm, 1u,1u,1u);
    return q0 | (q1 << 4u) | (q2 << 8u) | (q3 << 12u);
}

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
        ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w); msk_w = RR1(msk_w);
        ec1 = RR1(ec1); ee1 = RR1(ee1); ec2 = RR1(ec2); ee2 = RR1(ee2);
    }
    u32 vnext = (u32)g_ext_reach[32].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        g_f6_vnext[b].v = vnext;
        ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w); msk_w = RL1(msk_w);
        ec1 = RL1(ec1); ee1 = RL1(ee1); ec2 = RL1(ec2); ee2 = RL1(ee2);
        vnext = (u32)g_ext_reach[b].v & f6_step_bwd(vnext, ce1_w & 1u, ce2_w & 1u, rhs_w & 1u,
                                                    ec1 & 1u, ee1 & 1u, ec2 & 1u, ee2 & 1u, msk_w & 1u);
    }
    if ((vnext & 4u) == 0u) return res;

    u32 sp = 0u, acc = 0u, vis = 0u;
    g_f6_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < P1_W6_DFS_ITERS && sp <= 32u && vis < P1_W6_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w6 = 0u - acc;
            if (((ds0_add(w6, dW6) + RING_DW14) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w6; return res;
            }
            sp--; acc <<= 1u;
            ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w); msk_w = RL1(msk_w);
            ec1 = RL1(ec1); ee1 = RL1(ee1); ec2 = RL1(ec2); ee2 = RL1(ee2);
            continue;
        }
        u32 packed = (u32)g_f6_stk_su[sp].v;
        u32 u = packed >> 4u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                ce1_w = RL1(ce1_w); ce2_w = RL1(ce2_w); rhs_w = RL1(rhs_w); msk_w = RL1(msk_w);
                ec1 = RL1(ec1); ee1 = RL1(ee1); ec2 = RL1(ec2); ee2 = RL1(ee2);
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
                ce1_w = RR1(ce1_w); ce2_w = RR1(ce2_w); rhs_w = RR1(rhs_w); msk_w = RR1(msk_w);
                ec1 = RR1(ec1); ee1 = RR1(ee1); ec2 = RR1(ec2); ee2 = RR1(ee2);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Value-returning core verifier (ZERO output pointer params, ZERO .rodata arrays, pure scalar registers!) */
LOCAL_NOINLINE ver_res_t verify_phase1_core(state8_t S4, blk16_t WL, blk16_t WR) {
    ver_res_t vr; vr.ok = 0u; vr.A0 = 0u; vr.B0 = 0u;
    u32 La = S4.w[0], Lb = S4.w[1], Lc = S4.w[2], Ld = S4.w[3], Le = S4.w[4], Lf = S4.w[5], Lg = S4.w[6], Lh = S4.w[7];
    u32 Ra = S4.w[0], Rb = S4.w[1], Rc = S4.w[2], Rd = S4.w[3], Re = S4.w[4], Rf = S4.w[5], Rg = S4.w[6], Rh = S4.w[7];
#define VER_PAIR_RND(wl_w, wr_w, kc) do { \
    sha256_round(&La,&Lb,&Lc,&Ld,&Le,&Lf,&Lg,&Lh, (wl_w), (kc)); \
    sha256_round(&Ra,&Rb,&Rc,&Rd,&Re,&Rf,&Rg,&Rh, (wr_w), (kc)); \
} while (0)
    VER_PAIR_RND(WL.w[4],  WR.w[4],  SHA256_K04);
    VER_PAIR_RND(WL.w[5],  WR.w[5],  SHA256_K05);
    VER_PAIR_RND(WL.w[6],  WR.w[6],  SHA256_K06);
    VER_PAIR_RND(WL.w[7],  WR.w[7],  SHA256_K07);
    VER_PAIR_RND(WL.w[8],  WR.w[8],  SHA256_K08);
    VER_PAIR_RND(WL.w[9],  WR.w[9],  SHA256_K09);
    VER_PAIR_RND(WL.w[10], WR.w[10], SHA256_K10);
    VER_PAIR_RND(WL.w[11], WR.w[11], SHA256_K11);
    VER_PAIR_RND(WL.w[12], WR.w[12], SHA256_K12);
    VER_PAIR_RND(WL.w[13], WR.w[13], SHA256_K13);
    VER_PAIR_RND(WL.w[14], WR.w[14], SHA256_K14);
    VER_PAIR_RND(WL.w[15], WR.w[15], SHA256_K15);
    VER_PAIR_RND(RING_W16_REF, RING_W16_REF + B31_DK, SHA256_K16);
#undef VER_PAIR_RND

    u32 bad = 0u;
    bad |= (La ^ Ra) | (Lb ^ Rb) | (Le ^ Re);
    bad |= ((La & CORE_XA) ^ RING_APM) | ((Lb & CORE_XA) ^ RING_APM);
    bad |= ((Le & CORE_ME4) ^ CORE_VE4);
    bad |= ((Lc & CORE_M_A19) ^ CORE_A1_19) | ((Rc & CORE_M_A19) ^ CORE_A2_19) | ((Lc ^ Rc) ^ CORE_M_A19);
    bad |= ((Ld ^ Rd) ^ B31_DK);
    bad |= ((Lf & CORE_M_E20) ^ CORE_E1_20) | ((Rf & CORE_M_E20) ^ CORE_E2_20) | ((Lf ^ Rf) ^ CORE_M_E20);
    bad |= ((Lg & CORE_M_E19) ^ CORE_E1_19) | ((Rg & CORE_M_E19) ^ CORE_E2_19) | ((Lg ^ Rg) ^ CORE_M_E19);
    bad |= ((Lh - Rh) ^ CORE_DE18);
    bad |= ((La - RING_W16_REF) ^ RING_CA) | ((Le - RING_W16_REF) ^ RING_CE);
    bad |= ((Lb & CG25_MASK_U0) ^ CG25_VAL_U0) | ((Lf & CG25_MASK_U2) ^ CG25_VAL_U2) | ((Rh & CG25_MASK_U4) ^ CG25_MASK_U4);
    bad |= ((WL.w[5] ^ WR.w[5]) & P1_R5_MASK);
    if (bad != 0u) return vr;

    u32 sa = S4.w[0], sb = S4.w[1], sc = S4.w[2], sd = S4.w[3];
    u32 se = S4.w[4], sf = S4.w[5], sg = S4.w[6], sh = S4.w[7];
#define VER_BWD_STEP(kc) do { u32 _t1 = sa - S0(sb) - MAJ(sb, sc, sd); u32 _na = sb, _nb = sc, _nc = sd, _nd = se - _t1, _ne = sf, _nf = sg, _ng = sh, _nh = _t1 - S1(sf) - CH(sf, sg, sh) - (kc); sa=_na; sb=_nb; sc=_nc; sd=_nd; se=_ne; sf=_nf; sg=_ng; sh=_nh; } while (0)
    VER_BWD_STEP(SHA256_K03); VER_BWD_STEP(SHA256_K02); VER_BWD_STEP(SHA256_K01); VER_BWD_STEP(SHA256_K00);
#undef VER_BWD_STEP
    u32 A0 = sa, B0 = sb;

    u32 a2 = S4.w[2], a1 = S4.w[3], e2s = S4.w[6], e1s = S4.w[7];
    u32 T2_1 = S0(a1) + MAJ(a1, A0, B0);
    u32 cv2 = e2s - a2 + T2_1;
    u32 T2_0 = S0(A0) + MAJ(A0, B0, cv2);
    u32 cv3 = e1s - a1 + T2_0;
    sa = A0; sb = B0; sc = cv2; sd = cv3; se = 0x11111111u; sf = 0x22222222u; sg = 0x33333333u; sh = 0u;
    u32 w03_0, w03_1, w03_2, w03_3;
#define VER_FWD_W(outv, tgt, kc) do { u32 _t2 = S0(sa) + MAJ(sa, sb, sc), _t1 = (tgt) - _t2; (outv) = _t1 - sh - S1(se) - CH(se, sf, sg) - (kc); sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh, (outv), (kc)); } while (0)
    VER_FWD_W(w03_0, S4.w[3], SHA256_K00); VER_FWD_W(w03_1, S4.w[2], SHA256_K01);
    VER_FWD_W(w03_2, S4.w[1], SHA256_K02); VER_FWD_W(w03_3, S4.w[0], SHA256_K03);
#undef VER_FWD_W
    w03_0 = RING_W16_REF - s1(WL.w[14]) - WL.w[9] - s0(w03_1);

    /* Scalar-register 16-word rolling message expansion W[16..26] (0 stack arrays!) */
    u32 l0=w03_0, l1=w03_1, l2=w03_2, l3=w03_3, l4=WL.w[4], l5=WL.w[5], l6=WL.w[6], l7=WL.w[7];
    u32 l8=WL.w[8], l9=WL.w[9], l10=WL.w[10], l11=WL.w[11], l12=WL.w[12], l13=WL.w[13], l14=WL.w[14], l15=WL.w[15];
    u32 r0=w03_0, r1=w03_1, r2=w03_2, r3=w03_3, r4=WR.w[4], r5=WR.w[5], r6=WR.w[6], r7=WR.w[7];
    u32 r8=WR.w[8], r9=WR.w[9], r10=WR.w[10], r11=WR.w[11], r12=WR.w[12], r13=WR.w[13], r14=WR.w[14], r15=WR.w[15];
#define VER_W_NEXT(lw, l2_, l7_, l15_, rw, r2_, r7_, r15_) do { \
    lw = s1(l2_) + l7_ + s0(l15_) + lw; \
    rw = s1(r2_) + r7_ + s0(r15_) + rw; \
} while (0)
    u32 sbad = 0u;
    u32 m20 = (WL.w[5] == WR.w[5]) ? P1_FIBER_MASK : 0u;
    VER_W_NEXT(l0,  l14, l9,  l1,  r0,  r14, r9,  r1);  sbad |= ((r0  - l0)  ^ B31_DK) & P1_FIBER_MASK; /* t=16 */
    VER_W_NEXT(l1,  l15, l10, l2,  r1,  r15, r10, r2);  sbad |= (r1  - l1)  & P1_FIBER_MASK;            /* t=17 */
    VER_W_NEXT(l2,  l0,  l11, l3,  r2,  r0,  r11, r3);  sbad |= (r2  - l2)  & P1_FIBER_MASK;            /* t=18 */
    VER_W_NEXT(l3,  l1,  l12, l4,  r3,  r1,  r12, r4);  sbad |= (r3  - l3)  & P1_FIBER_MASK;            /* t=19 */
    VER_W_NEXT(l4,  l2,  l13, l5,  r4,  r2,  r13, r5);  sbad |= (r4  - l4)  & m20;                      /* t=20 */
    VER_W_NEXT(l5,  l3,  l14, l6,  r5,  r3,  r14, r6);  sbad |= (r5  - l5)  & m20;                      /* t=21 */
    VER_W_NEXT(l6,  l4,  l15, l7,  r6,  r4,  r15, r7);  sbad |= (r6  - l6)  & m20;                      /* t=22 */
    VER_W_NEXT(l7,  l5,  l0,  l8,  r7,  r5,  r0,  r8);  sbad |= (r7  - l7)  & m20;                      /* t=23 */
    VER_W_NEXT(l8,  l6,  l1,  l9,  r8,  r6,  r1,  r9);  sbad |= (r8  - l8)  & m20;                      /* t=24 */
    VER_W_NEXT(l9,  l7,  l2,  l10, r9,  r7,  r2,  r10); sbad |= ((r9  - l9)  ^ B31_DK) & m20;           /* t=25 */
    VER_W_NEXT(l10, l8,  l3,  l11, r10, r8,  r3,  r11); sbad |= (r10 - l10) & m20;                      /* t=26 */
#undef VER_W_NEXT
    u32 y12 = ds0_add(WL.w[12], RING_DW12) + RING_DW11;
    u32 f12_ok = (u32)(((y12 + 0x00205000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0x001fd000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0x00203000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0x001fb000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0xffe05000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0xffdfd000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0xffe03000u) & P1_FIBER_MASK) == 0u)
               | (u32)(((y12 + 0xffdfb000u) & P1_FIBER_MASK) == 0u);
    if (!f12_ok) sbad |= 1u;
    sbad |= (ds0_add(WL.w[13], RING_DW13) + RING_DW12) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL.w[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL.w[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_REF, B31_DK) + RING_DW15) & P1_FIBER_MASK;
    if (sbad != 0u) return vr;

    vr.ok = 1u; vr.A0 = A0; vr.B0 = B0;
    return vr;
}

/* Multi-root CAP_I11=64, CAP_I10=64 Stage-2/3 closer; shared by Phase-1 collection (regen=0) & Phase-2 epoch96 regen (regen=1)! */
LOCAL_NOINLINE u32 phase1_close_f12_survivor(u32 regen_mode, u32 tgt_a38, u32 tgt_a39, u32 tgt_r5_idx) {
    u32 cap_eq10     = regen_mode ? P1_REGEN_EQ10     : P1_CAP_EQ10;
    u32 cap_s3       = regen_mode ? P1_REGEN_S3       : P1_CAP_S3;
    u32 cap_s3_calls = regen_mode ? P1_REGEN_S3_CALLS : P1_CAP_S3_CALLS;
    u32 cap_cheq2    = regen_mode ? P1_REGEN_CHEQ2    : P1_CAP_CHEQ2;
    u32 cap_r5       = regen_mode ? P1_REGEN_R5       : P1_CAP_R5;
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
    u32 CE7_L  = sv.T1_11_L - S1(sv.EL10) - CH(sv.EL10, EL9, EL8) - SHA256_K11;
    u32 CE7_R  = sv.T1_11_R - S1(sv.ER10) - CH(sv.ER10, ER9, ER8) - SHA256_K11;

    u32 rhs11 = ((sv.AR6 - sv.AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
    lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
    if (!bitwave_lsb_exists_full(eq11)) return 0u;
    u32 n11 = extract_lsbeq_fiber(eq11, 11u, 0u, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    if (n11 == 0u) return 0u;

    /* Multi-root F_11 loop (CAP_I11=64; eliminates CAP=1 burst truncation!) */
    u32 lim11 = (n11 < P1_CAP_I11) ? n11 : P1_CAP_I11;
    for (u32 i11 = 0u; i11 < lim11 && g_win_eq10 < cap_eq10 && g_win_s3 < cap_s3 && g_win_r5 < cap_r5; i11++) {
        u32 w11 = rd_r11_10(i11);
        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
        u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
        if (AL3 != AR3) continue;
        u32 T1_6_L = sv.AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
        u32 T1_6_R = sv.AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
        u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K10;
        u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K10;
        u32 rhs10  = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((sv.T1_9_R - sv.T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
        lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
        if (!bitwave_lsb_exists_full(eq10)) continue;
        if (g_win_eq10 >= cap_eq10) return 0u;
        g_win_eq10++;
        u32 n10 = extract_lsbeq_fiber(eq10, 10u, P1_OUT_CAP_HOST, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
        if (n10 == 0u) continue;

        /* Multi-root F_10 loop (CAP_I10=64; eliminates CAP=1 burst truncation!) */
        u32 lim10 = (n10 < P1_CAP_I10) ? n10 : P1_CAP_I10;
        for (u32 i10 = 0u; i10 < lim10 && g_win_s3 < cap_s3 && g_win_s3_calls < cap_s3_calls && g_win_r5 < cap_r5; i10++) {
            u32 w10 = rd_r11_10(P1_OUT_CAP_HOST + i10);
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
            if (AL2 != AR2) continue;
            u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2);
            u32 T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AL2);
            u32 CE5_L  = sv.T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K09;
            u32 CE5_R  = sv.T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K09;
            if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;
            if (g_win_s3 >= cap_s3 || g_win_s3_calls >= cap_s3_calls) return 0u;
            g_win_s3++;

            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
            g_win_s3_calls++;
            u32 n9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, 0u, P1_S3_CAP);

            for (u32 i9 = 0u; i9 < n9 && g_win_s3_calls < cap_s3_calls && g_win_cheq2 < cap_cheq2 && g_win_r5 < cap_r5; i9++) {
                u32 w9 = rd_s3(i9), w9_R = w9 + RING_DW9, dW8 = 0u - ds0_add(w9, RING_DW9);
                u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R, A1 = EL5 - T1_5_L;
                u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1);
                u32 T1_4_R = AR4 - S0(AR3) - MAJ(AR3, AR2, A1);
                u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K08;
                u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K08;
                if ((CE4_R - CE4_L - dW8) != (T1_4_R - T1_4_L)) continue;

                u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK;
                g_win_s3_calls++;
                u32 n8 = scan_ch_s0_all(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, 32u, P1_S3_CAP);

                for (u32 i8 = 0u; i8 < n8 && g_win_s3_calls < cap_s3_calls && g_win_cheq2 < cap_cheq2 && g_win_r5 < cap_r5; i8++) {
                    u32 w8 = rd_s3(32u + i8), w8_R = w8 + dW8, dW7 = B31_DK - ds0_add(w8, dW8);
                    u32 EL4 = CE4_L - w8, ER4 = CE4_R - w8_R;
                    if ((ER4 - EL4) != RING_DW4) continue;
                    u32 rhs6 = (T1_5_R - T1_5_L) - (S1(ER4) - S1(EL4));
                    if ((rhs6 & 0x7Fu & P1_R5_MASK) != 0u) continue;
                    u32 A0_s4 = EL4 - T1_4_L;
                    u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - SHA256_K07;
                    u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - SHA256_K07;
                    if ((CE3_R - CE3_L) != dW7) continue;

                    u32 K7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15;
                    g_win_s3_calls++;
                    u32 n7 = scan_ch_s0_all(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, 64u, P1_S3_CAP);

                    for (u32 i7 = 0u; i7 < n7 && g_win_cheq2 < cap_cheq2 && g_win_r5 < cap_r5; i7++) {
                        u32 w7 = rd_s3(64u + i7), w7_R = w7 + dW7, dW6 = 0u - RING_DW15 - ds0_add(w7, dW7);
                        u32 E3 = CE3_L - w7;
                        u32 CE2_L = T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - SHA256_K06;
                        u32 CE2_R = T1_6_R - S1(ER5) - CH(ER5, ER4, E3) - SHA256_K06;
                        if ((CE2_R - CE2_L) != dW6) continue;
                        g_win_cheq2++;
                        if (!cheq2_exists(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6)) continue;

                        u32 cur_r5 = g_ep_r5_cnt;
                        if (cur_r5 >= 64u) continue;
                        g_ep_r5_cnt = cur_r5 + 1u;
                        if (regen_mode && cur_r5 != tgt_r5_idx) continue;

                        g_win_r5++;
                        root1_t r6 = solve_cheq2_f6(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6, dW6);
                        if (!r6.ok) { if (regen_mode) return 0u; continue; }
                        u32 w6 = r6.w, w6_R = w6 + dW6;

                        u32 w4 = RING_W4_REF, w5 = RING_W5_REF;
                        u32 E2 = CE2_L - w6;
                        u32 dW5_res = rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2));
                        u32 E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - SHA256_K05) - w5;
                        u32 E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - SHA256_K04) - w4;

                        state8_t S4 = {{AL3, AL2, A1, A0_s4, E3, E2, E1, E0}};
                        blk16_t WL = {{0u,0u,0u,0u, w4, w5, w6, w7, w8, w9, w10, w11, sv.w12, sv.w13, RING_W14_L, RING_W15_L}};
                        blk16_t WR = {{0u,0u,0u,0u, w4+RING_DW4, w5+dW5_res, w6_R, w7_R, w8_R, w9_R, w10+RING_DW10, w11+RING_DW11, sv.w12+RING_DW12, sv.w13+RING_DW13, RING_W14_L+RING_DW14, RING_W15_L+RING_DW15}};

                        ver_res_t vr = verify_phase1_core(S4, WL, WR);
                        if (!vr.ok) { if (regen_mode) return 0u; continue; }

                        u32 A39_cv = vr.A0 - SHA256_IV0, A38_cv = vr.B0 - SHA256_IV1;
                        if (regen_mode) {
                            if (A38_cv == tgt_a38 && A39_cv == tgt_a39) {
                                g_regen_res.ok = 1u; g_regen_res.s4 = S4; g_regen_res.wl = WL; g_regen_res.wr = WR;
                                g_regen_res.A0 = vr.A0; g_regen_res.B0 = vr.B0;
                                return 1u;
                            }
                            return 0u;
                        }
                        u32 dup = 0u;
                        for (u32 w = 0u; w < R40_CORE_W256; w++) {
                            for (u32 l = 0u; l < 8u; l++) {
                                u32 m = (w << 3u) | l;
                                if (m < g_ncores && g_c_A39[w].v[l] == A39_cv && g_c_A38[w].v[l] == A38_cv) dup = 1u;
                            }
                        }
                        if (!dup && g_ncores < R40_MAX_CORES) {
                            epoch96_t ep = { (sv.ep0 & ~0x3Fu) | (cur_r5 & 0x3Fu), sv.ep1, sv.ep2 };
                            wr_core_slot(g_ncores, A38_cv, A39_cv, ep);
                            g_ncores++;
                        }
                    }
                }
            }
        }
    }
    return 0u;
}

/* Single 256-trial AL13-hoisted CTR-seeded micro-batch (shared identically by Phase-1 & Phase-2 epoch96 regeneration!) */
LOCAL_NOINLINE u32 phase1_eval_microbatch(u64 win_lo, u64 win_hi, u32 sub, u32 blk, u32 mb,
                                          u32 regen_mode, u32 tgt_a38, u32 tgt_a39, u32 tgt_r5_idx) {
    u32 cap_b0      = regen_mode ? P1_REGEN_B0      : P1_CAP_B0;
    u32 cap_bw_free = regen_mode ? P1_REGEN_BW_FREE : P1_CAP_BW_FREE;
    u32 cap_bw_fix  = regen_mode ? P1_REGEN_BW_FIX  : P1_CAP_BW_FIX;
    u32 cap_eq13    = regen_mode ? P1_REGEN_EQ13    : P1_CAP_EQ13;
    u32 cap_f13     = regen_mode ? P1_REGEN_F13     : P1_CAP_F13;
    u32 cap_f12     = regen_mode ? P1_REGEN_F12     : P1_CAP_F12;

    const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
    const u32 KW16L = SHA256_K16 + RING_W16_REF, KW16R = SHA256_K16 + RING_W16_REF + B31_DK;
    const u32 KW15L = SHA256_K15 + RING_W15_L,   KW15R = SHA256_K15 + RING_W15_L + RING_DW15;
    const u32 KW14L = SHA256_K14 + RING_W14_L,   KW14R = SHA256_K14 + RING_W14_L + RING_DW14;
    const u32 KW13R = SHA256_K13 + RING_DW13;

    /* Domain-separated CTR block (H11) -> 1 stock compress40_reg call per 256 consecutive AL13 trials! */
    blk16_t ctr = {{
        P1_CTR_DOM0, P1_CTR_DOM1,
        (u32)win_lo, (u32)(win_lo >> 32u), (u32)win_hi,
        ((sub & 0xFu) << 26u) | ((blk & 0x3Fu) << 20u) | (mb & 0xFFFFFu),
        0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u
    }};
    state8_t r0 = compress40_reg(g_p1_key, ctr);
    u32 u0 = r0.w[0], u1 = r0.w[1], u2 = r0.w[2], u3 = r0.w[3], u4 = r0.w[4], u5_base = r0.w[5];

    /* Hoisted across all 256 consecutive AL13 = u5_base + j trials! */
    u32 A15  = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
    u32 db   = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
    u32 gb   = (u2 & ~(CORE_M_E20 | CG25_MASK_U2)) | CG25_VAL_U2;
    u32 EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
    u32 hb   = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb;
    u32 ER13 = u4 | CG25_MASK_U4, EL13 = ER13 + CORE_DE18;

    u32 a16s    = A16 - S0(A15);
    u32 c16L    = S1(EL15) + CH(EL15, EL14, EL13) + KW16L;
    u32 c16R    = S1(ER15) + CH(ER15, ER14, ER13) + KW16R;
    u32 a15_s0L = A15 - S0(AL14), a15_s0R = A15 - S0(AR14);
    u32 c15L    = S1(EL14) + KW15L, c15R = S1(ER14) + KW15R;
    u32 c14L    = S1(EL13) + KW14L, c14R = S1(ER13) + KW14R;
    u32 a15_a14L = A15 & AL14, a15_o14L = A15 | AL14;
    u32 a15_a14R = A15 & AR14, a15_o14R = A15 | AR14;
    epoch96_t ep = pack_epoch96(win_lo, win_hi, sub, blk, mb, 0u);

    for (u32 j = 0u; j < P1_MB_TRIALS && g_win_f12 < cap_f12; j++) {
        u32 AL13 = u5_base + j, AR13 = AL13 ^ B31_DK;

        u32 T1_16_L = a16s - (a15_a14L | (a15_o14L & AL13));
        u32 T1_16_R = a16s - (a15_a14R | (a15_o14R & AR13));
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - c16L, ER12 = T1_16_R - c16R;
        u32 T1_15_L = a15_s0L - MAJ(AL14, AL13, AL12), T1_15_R = a15_s0R - MAJ(AR14, AR13, AR12);
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 EL11 = T1_15_L - CH(EL14, EL13, EL12) - c15L;
        u32 ER11 = T1_15_R - CH(ER14, ER13, ER12) - c15R;
        u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 EL10 = T1_14_L - CH(EL13, EL12, EL11) - c14L;
        u32 ER10 = T1_14_R - CH(ER13, ER12, ER11) - c14R;
        u32 T1_13_L = AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10)), T1_13_R = AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10));
        u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
        u32 EL9_b = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K13;
        u32 ER9_b = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - KW13R;
        u32 T1_12_L = AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9)), T1_12_R = AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9));
        u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
        u32 T1_11_L = AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8)), T1_11_R = AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
        u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
        u32 T1_10_L = AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7)), T1_10_R = AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7));
        u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
        u32 T1_9_L = AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6)), T1_9_R = AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6));
        u32 T1_8_Lb = AL8 - S0(AL7), T1_8_Rb = AR8 - S0(AR7);
        u32 CE8_Lb = T1_12_L - S1(EL11) - SHA256_K12, CE8_Rb = T1_12_R - S1(ER11) - SHA256_K12;

        u32 rhs13 = RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb);
        lsbeq_t eq13_not = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, (ER9_b - T1_9_R) + 1u, (EL9_b - T1_9_L) + 1u, ER9_b + 1u, EL9_b + 1u, rhs13};
        bw_stream_t st = bw_stream_init(eq13_not);

        st.cur = bw_b0_scalar((u8)(st.a1_mb&1u), (u8)(st.a1_mx&1u), (u8)(st.a2_mb&1u), (u8)(st.a2_mx&1u),
                              (u8)(st.e1_cb&1u), (u8)(st.e1_ce&1u), (u8)(st.e2_cb&1u), (u8)(st.e2_ce&1u),
                              (u8)(st.ca1&1u), (u8)(st.ca2&1u), (u8)(st.ce1&1u), (u8)(st.ce2&1u), (u8)(st.rhs&1u));
        if (!st.cur || g_blk_b0 >= cap_b0) continue;
        g_blk_b0++;
        st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
        st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
        st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;

        u32 vm_sh = F13_VMASK_BR0 >> 1u, vv_sh = F13_VVAL_BR0 >> 1u;
        for (u32 b = 1u; b <= 11u; b++) {
            u32 vf = vm_sh & 1u;
            if (vf) { if (g_blk_bw_fix >= cap_bw_fix) goto mb_next_j; g_blk_bw_fix++; }
            else    { if (g_blk_bw_free >= cap_bw_free) goto mb_next_j; g_blk_bw_free++; }
            st = bw_step1(st, vf, vv_sh & 1u);
            if (!st.cur) goto mb_next_j;
            vm_sh >>= 1u; vv_sh >>= 1u;
        }

        u32 tr_it_rem = P1_TRIAL_DFS_CAP;
        for (u32 br = 0u; br < 3u && g_win_f12 < cap_f12; br++) {
            bw_stream_t sb = st;
            u32 vm_b = ((br == 0u) ? F13_VMASK_BR0 : ((br == 1u) ? F13_VMASK_BR1 : F13_VMASK_BR2)) >> 12u;
            u32 vv_b = ((br == 0u) ? F13_VVAL_BR0  : ((br == 1u) ? F13_VVAL_BR1  : F13_VVAL_BR2))  >> 12u;
            for (u32 b = 12u; b <= 31u; b++) {
                u32 vf = vm_b & 1u;
                if (vf) { if (g_blk_bw_fix >= cap_bw_fix) goto mb_br_done; g_blk_bw_fix++; }
                else    { if (g_blk_bw_free >= cap_bw_free) goto mb_br_done; g_blk_bw_free++; }
                sb = bw_step1(sb, vf, vv_b & 1u);
                if (!sb.cur) goto mb_br_done;
                vm_b >>= 1u; vv_b >>= 1u;
            }
            u32 n13 = 0u;
            if (g_blk_eq13 < cap_eq13 && tr_it_rem > 0u) {
                g_blk_eq13++;
                ext13_res_t er = extract_f13_affine(eq13_not, br, tr_it_rem, regen_mode ? 0u : 1u);
                tr_it_rem = (tr_it_rem > er.iters) ? (tr_it_rem - er.iters) : 0u;
                n13 = er.cnt;
            }

            for (u32 i13 = 0u; i13 < n13 && i13 < 8u && g_blk_f13 < cap_f13 && g_win_f12 < cap_f12; i13++) {
                g_blk_f13++;
                u32 w13 = rd_r13(i13);
                u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
                u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
                u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5);
                u32 T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
                u32 CE8_L  = CE8_Lb  - CH(EL11, EL10, EL9);
                u32 CE8_R  = CE8_Rb  - CH(ER11, ER10, ER9);
                u32 rhs12  = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
                lsbeq_t eq12_not = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9,
                                    (CE8_R - T1_8_R - RING_DW12) + 1u, (CE8_L - T1_8_L) + 1u,
                                    (CE8_R - RING_DW12) + 1u, CE8_L + 1u, rhs12};
                u32 n12 = extract_f12_affine_multi(eq12_not, regen_mode ? 0u : 1u);
                for (u32 i12 = 0u; i12 < n12 && g_win_f12 < cap_f12; i12++) {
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
                    sv.w13 = w13; sv.w12 = rd_r12(i12);
                    sv.ep0 = ep.ep0; sv.ep1 = ep.ep1; sv.ep2 = ep.ep2;
                    g_surv_f12 = sv;
                    g_win_f12++;
                    if (phase1_close_f12_survivor(regen_mode, tgt_a38, tgt_a39, tgt_r5_idx)) return 1u;
                }
            }
        mb_br_done:;
        }
    mb_next_j:;
    }
    return 0u;
}

/* Single Phase-1 macro-window (16 x 64 x 2^20 micro-batches x 256 trials = 2^38 outer trials!) */
LOCAL_NOINLINE u32 phase1_run_window(u64 win_lo, u64 win_hi) {
    g_win_eq12     = 0u;
    g_win_f12      = 0u;
    g_win_eq10     = 0u;
    g_win_s3       = 0u;
    g_win_s3_calls = 0u;
    g_win_cheq2    = 0u;
    g_win_r5       = 0u;
    for (u32 sub = 0u; sub < P1_WIN_SUBWINS && g_win_f12 < P1_CAP_F12; sub++) {
        g_win_it_rem = P1_SUBWIN_DFS_ITERS;
        for (u32 blk = 0u; blk < P1_WIN_BLOCKS && g_win_f12 < P1_CAP_F12; blk++) {
            g_blk_b0 = 0u; g_blk_bw_free = 0u; g_blk_bw_fix = 0u; g_blk_eq13 = 0u; g_blk_f13 = 0u;
            for (u32 mb = 0u; mb < P1_WIN_MB_PER_BLK && g_win_f12 < P1_CAP_F12; mb++) {
                if ((mb & 2047u) == 0u) g_ep_r5_cnt = 0u;
                (void)phase1_eval_microbatch(win_lo, win_hi, sub, blk, mb, 0u, 0u, 0u, 0u);
            }
        }
    }
    return 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: LOSS-FREE 96-BIT EPOCH REGENERATION (2,048 MICRO-BATCHES + 6b r5_idx,
 * EXACT 1 solve_cheq2_f6 CALL/HIT, CAP_G1_MACRO=1 PAIRWISE-H1 MARKOV!) + BATCHER ODD-EVEN (M=32,768)
 * ========================================================================================== */

/* Deterministic core regeneration from 96-bit epoch ID (runs <= CAP_G1_MACRO=1 time per 2^34-draw macro!) */
LOCAL_NOINLINE u32 regenerate_core_from_epoch96(epoch96_t ep, u32 tgt_a38, u32 tgt_a39) {
    g_regen_res.ok = 0u;
    g_blk_b0       = 0u;
    g_blk_bw_free  = 0u;
    g_blk_bw_fix   = 0u;
    g_blk_eq13     = 0u;
    g_blk_f13      = 0u;
    g_ep_r5_cnt    = 0u;
    g_win_eq12     = 0u;
    g_win_f12      = 0u;
    g_win_eq10     = 0u;
    g_win_s3       = 0u;
    g_win_s3_calls = 0u;
    g_win_cheq2    = 0u;
    g_win_r5       = 0u;

    u64 win_hi     = (u64)(ep.ep2 >> 25u);
    u64 win_lo     = ((u64)(ep.ep2 & 0x01FFFFFFu) << 39u) | ((u64)ep.ep1 << 7u) | (u64)(ep.ep0 >> 25u);
    u32 sub        = (ep.ep0 >> 21u) & 0xFu;
    u32 blk        = (ep.ep0 >> 15u) & 0x3Fu;
    u32 mb_base    = ((ep.ep0 >> 6u) & 0x1FFu) << 11u;
    u32 tgt_r5_idx = ep.ep0 & 0x3Fu;

    for (u32 dmb = 0u; dmb < P1_EPOCH_MBS && g_win_r5 < P1_REGEN_R5 && g_win_f12 < P1_REGEN_F12; dmb++) {
        if (phase1_eval_microbatch(win_lo, win_hi, sub, blk, mb_base + dmb, 1u, tgt_a38, tgt_a39, tgt_r5_idx)) {
            return 1u;
        }
    }
    return 0u;
}

/* Regenerate core from g_ep0..2[core_idx], verify full 64-bit G1, F_4, F_16_only, & run 64-step k6 Gray walk! */
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= R40_MAX_CORES) return 0u;
    u32 tgt_a38 = cv1.w[1] - SHA256_IV1;
    u32 tgt_a39 = cv1.w[0] - SHA256_IV0;
    epoch96_t ep = { rd_ep0(core_idx), rd_ep1(core_idx), rd_ep2(core_idx) };
    if (!regenerate_core_from_epoch96(ep, tgt_a38, tgt_a39)) return 0u;
    recon_res_t rc = g_regen_res;
    if (!rc.ok || cv1.w[0] != rc.A0 || cv1.w[1] != rc.B0) return 0u;

    u32 s4_0 = rc.s4.w[0], s4_1 = rc.s4.w[1], s4_2 = rc.s4.w[2], s4_3 = rc.s4.w[3];
    u32 s4_4 = rc.s4.w[4], s4_5 = rc.s4.w[5], s4_6 = rc.s4.w[6], s4_7 = rc.s4.w[7];
    u32 T2_1 = S0(s4_3) + MAJ(s4_3, rc.A0, rc.B0);
    u32 e2   = s4_2 - T2_1 + cv1.w[2];
    u32 w5p  = RING_W5_REF + s4_6 - e2;
    u32 T2_0 = S0(rc.A0) + MAJ(rc.A0, rc.B0, cv1.w[2]);
    u32 e1   = s4_3 - T2_0 + cv1.w[3];
    u32 w4p  = RING_W4_REF + (s4_7 + CH(s4_4, s4_5, s4_6)) - (e1 + CH(s4_4, s4_5, e2));

    if (ds0_add(w4p, RING_DW4) != (0u - RING_DW12)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml = rc.wl, mr = rc.wr;
#define R40_BACK_STEP(rk, tgt, kc) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kc); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, (kc)); \
    } while (0)
    R40_BACK_STEP(0, s4_3, SHA256_K00); R40_BACK_STEP(1, s4_2, SHA256_K01);
    R40_BACK_STEP(2, s4_1, SHA256_K02); R40_BACK_STEP(3, s4_0, SHA256_K03);
#undef R40_BACK_STEP
    ml.w[4] = w4p; mr.w[4] = w4p + RING_DW4;
    ml.w[5] = w5p; mr.w[5] = w5p;

    u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;

    u32 aL = sa, bL = sb, cL = sc, dL = sd, eL = se, fL = sf, gL = sg, hL = sh;
    u32 aR = sa, bR = sb, cR = sc, dR = sd, eR = se, fR = sf, gR = sg, hR = sh;
#define CONF_PAIR_RND(rk, kc) do { \
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, ml.w[(rk)], (kc)); \
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, mr.w[(rk)], (kc)); \
} while (0)
    CONF_PAIR_RND(4,  SHA256_K04); CONF_PAIR_RND(5,  SHA256_K05); CONF_PAIR_RND(6,  SHA256_K06);
    CONF_PAIR_RND(7,  SHA256_K07); CONF_PAIR_RND(8,  SHA256_K08); CONF_PAIR_RND(9,  SHA256_K09);
    CONF_PAIR_RND(10, SHA256_K10); CONF_PAIR_RND(11, SHA256_K11); CONF_PAIR_RND(12, SHA256_K12);
    CONF_PAIR_RND(13, SHA256_K13); CONF_PAIR_RND(14, SHA256_K14);
#undef CONF_PAIR_RND

    u32 t1_15L_b = hL + S1(eL) + CH(eL, fL, gL) + SHA256_K15;
    u32 a15L_b   = t1_15L_b + S0(aL) + MAJ(aL, bL, cL);
    u32 e15L_b   = dL + t1_15L_b;
    u32 t1_15R_b = hR + S1(eR) + CH(eR, fR, gR) + SHA256_K15 + RING_DW15;
    u32 a15R_b   = t1_15R_b + S0(aR) + MAJ(aR, bR, cR);
    u32 e15R_b   = dR + t1_15R_b;
    u32 r16L_k   = gL + SHA256_K16 + w16;
    u32 r16R_k   = gR + SHA256_K16 + w16 + B31_DK;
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
                for (u32 wi = 0u; wi < 16u; wi++) { \
                    store_out_m0_u32(4u * wi, b0.w[wi]); store_out_m1_u32(4u * wi, b0.w[wi]); \
                    store_out_m0_u32(64u + 4u * wi, ml.w[wi]); store_out_m1_u32(64u + 4u * wi, mr.w[wi]); \
                } \
                g_r40_found = 1u; \
                return 1u; \
            } \
        } \
    } while (0)

    for (u32 hi = 0u; hi < 4u; hi++) {
        if (hi > 0u) w15 ^= ((hi & 1u) ? K6_B4 : K6_B5);
        for (u32 lo = 0u; lo < 16u; lo++) {
            CHK_W15_ONE();
            u32 s = lo + 1u;
            u32 d = (s & 1u) ? K6_B0 : ((s & 2u) ? K6_B1 : ((s & 4u) ? K6_B2 : ((s & 8u) ? K6_B3 : 0u)));
            w15 ^= d;
        }
    }
#undef CHK_W15_ONE
    return 0u;
}

/* ==========================================================================================
 * FIXED-WIRING 8x-UNROLLED BATCHER ODD-EVEN SORT (8,192) & MERGE (16,384) WITH 100% STOCK PRIMITIVES
 * ========================================================================================== */
#define CE_DRAW_ASC(a, b) do { \
    u32 _ka = g_draw_k[(a)], _kb = g_draw_k[(b)], _pa = g_draw_p[(a)], _pb = g_draw_p[(b)]; \
    _Bool _sw = (_Bool)(_ka > _kb); \
    u32 _m  = _sw ? 0xFFFFFFFFu : 0u; \
    u32 _dk = (_ka ^ _kb) & _m; \
    u32 _dp = (_pa ^ _pb) & _m; \
    g_draw_k[(a)] = _ka ^ _dk; g_draw_k[(b)] = _kb ^ _dk; \
    g_draw_p[(a)] = _pa ^ _dp; g_draw_p[(b)] = _pb ^ _dp; \
} while (0)

#define CE_MRG_ASC(a, b) do { \
    u32 _ka = g_mrg_k[(a)], _kb = g_mrg_k[(b)], _pa = g_mrg_p[(a)], _pb = g_mrg_p[(b)]; \
    _Bool _sw = (_Bool)(_ka > _kb); \
    u32 _m  = _sw ? 0xFFFFFFFFu : 0u; \
    u32 _dk = (_ka ^ _kb) & _m; \
    u32 _dp = (_pa ^ _pb) & _m; \
    g_mrg_k[(a)] = _ka ^ _dk; g_mrg_k[(b)] = _kb ^ _dk; \
    g_mrg_p[(a)] = _pa ^ _dp; g_mrg_p[(b)] = _pb ^ _dp; \
} while (0)

#define OE_BLK8(OP, base, stride) do { \
    OP((base)+0u,(base)+0u+(stride)); OP((base)+1u,(base)+1u+(stride)); \
    OP((base)+2u,(base)+2u+(stride)); OP((base)+3u,(base)+3u+(stride)); \
    OP((base)+4u,(base)+4u+(stride)); OP((base)+5u,(base)+5u+(stride)); \
    OP((base)+6u,(base)+6u+(stride)); OP((base)+7u,(base)+7u+(stride)); \
} while (0)

#define OE_BLK32(OP, base, stride) do { \
    OE_BLK8(OP, (base)+0u,  (stride)); OE_BLK8(OP, (base)+8u,  (stride)); \
    OE_BLK8(OP, (base)+16u, (stride)); OE_BLK8(OP, (base)+24u, (stride)); \
} while (0)

#define OE_K4(OP, base) do { \
    OP((base)+0u,(base)+4u); OP((base)+1u,(base)+5u); OP((base)+2u,(base)+6u); OP((base)+3u,(base)+7u); \
} while (0)

#define OE_K2(OP, base) do { \
    OP((base)+0u,(base)+2u); OP((base)+1u,(base)+3u); \
} while (0)

#define OE_K1_8(OP, base) do { \
    OP((base)+0u,(base)+1u);   OP((base)+2u,(base)+3u);   OP((base)+4u,(base)+5u);   OP((base)+6u,(base)+7u); \
    OP((base)+8u,(base)+9u);   OP((base)+10u,(base)+11u); OP((base)+12u,(base)+13u); OP((base)+14u,(base)+15u); \
} while (0)

LOCAL_NOINLINE void oddeven_sort_8192_draws_asc(void) {
    for (u32 g = 0u; g < R40_BATCH_DRAWS; g += 8u) {
        CE_DRAW_ASC(g+0u,g+1u); CE_DRAW_ASC(g+2u,g+3u); CE_DRAW_ASC(g+4u,g+5u); CE_DRAW_ASC(g+6u,g+7u);
        CE_DRAW_ASC(g+0u,g+2u); CE_DRAW_ASC(g+1u,g+3u); CE_DRAW_ASC(g+4u,g+6u); CE_DRAW_ASC(g+5u,g+7u);
        CE_DRAW_ASC(g+1u,g+2u); CE_DRAW_ASC(g+5u,g+6u);
        CE_DRAW_ASC(g+0u,g+4u); CE_DRAW_ASC(g+1u,g+5u); CE_DRAW_ASC(g+2u,g+6u); CE_DRAW_ASC(g+3u,g+7u);
        CE_DRAW_ASC(g+2u,g+4u); CE_DRAW_ASC(g+3u,g+5u);
        CE_DRAW_ASC(g+1u,g+2u); CE_DRAW_ASC(g+3u,g+4u); CE_DRAW_ASC(g+5u,g+6u);
    }
    for (u32 g = 0u; g < R40_BATCH_DRAWS; g += 16u) {
        OE_BLK8(CE_DRAW_ASC, g, 8u);
        OE_K4(CE_DRAW_ASC, g + 4u);
        OE_K2(CE_DRAW_ASC, g + 2u); OE_K2(CE_DRAW_ASC, g + 6u); OE_K2(CE_DRAW_ASC, g + 10u);
        CE_DRAW_ASC(g+1u,g+2u);   CE_DRAW_ASC(g+3u,g+4u);   CE_DRAW_ASC(g+5u,g+6u);  CE_DRAW_ASC(g+7u,g+8u);
        CE_DRAW_ASC(g+9u,g+10u);  CE_DRAW_ASC(g+11u,g+12u); CE_DRAW_ASC(g+13u,g+14u);
    }
    for (u32 g = 0u; g < R40_BATCH_DRAWS; g += 32u) {
        OE_BLK8(CE_DRAW_ASC, g, 16u); OE_BLK8(CE_DRAW_ASC, g + 8u, 16u);
        OE_BLK8(CE_DRAW_ASC, g + 8u, 8u);
        OE_K4(CE_DRAW_ASC, g + 4u); OE_K4(CE_DRAW_ASC, g + 12u); OE_K4(CE_DRAW_ASC, g + 20u);
        OE_K2(CE_DRAW_ASC, g + 2u);  OE_K2(CE_DRAW_ASC, g + 6u);  OE_K2(CE_DRAW_ASC, g + 10u); OE_K2(CE_DRAW_ASC, g + 14u);
        OE_K2(CE_DRAW_ASC, g + 18u); OE_K2(CE_DRAW_ASC, g + 22u); OE_K2(CE_DRAW_ASC, g + 26u);
        CE_DRAW_ASC(g+1u,g+2u);   CE_DRAW_ASC(g+3u,g+4u);   CE_DRAW_ASC(g+5u,g+6u);   CE_DRAW_ASC(g+7u,g+8u);
        CE_DRAW_ASC(g+9u,g+10u);  CE_DRAW_ASC(g+11u,g+12u); CE_DRAW_ASC(g+13u,g+14u);
        OE_K1_8(CE_DRAW_ASC, g + 15u);
    }
    for (u32 p = 32u; p <= 4096u; p <<= 1u) {
        u32 blk = 2u * p;
        for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
            for (u32 t = 0u; t < p; t += 32u) { OE_BLK32(CE_DRAW_ASC, g + t, p); }
        }
        for (u32 k = p >> 1u; k >= 32u; k >>= 1u) {
            u32 lim = blk - k, step = 2u * k;
            for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
                for (u32 s = k; s < lim; s += step) {
                    for (u32 t = 0u; t < k; t += 32u) { OE_BLK32(CE_DRAW_ASC, g + s + t, k); }
                }
            }
        }
        for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
            for (u32 s = 16u; s < blk - 16u; s += 32u) {
                OE_BLK8(CE_DRAW_ASC, g + s, 16u); OE_BLK8(CE_DRAW_ASC, g + s + 8u, 16u);
            }
        }
        for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
            OE_BLK8(CE_DRAW_ASC, g + 8u, 8u);
            for (u32 s = 24u; s < blk - 8u; s += 32u) {
                OE_BLK8(CE_DRAW_ASC, g + s, 8u); OE_BLK8(CE_DRAW_ASC, g + s + 16u, 8u);
            }
        }
        for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
            OE_K4(CE_DRAW_ASC, g + 4u); OE_K4(CE_DRAW_ASC, g + 12u); OE_K4(CE_DRAW_ASC, g + 20u);
            for (u32 s = 28u; s < blk - 4u; s += 32u) {
                OE_K4(CE_DRAW_ASC, g + s);       OE_K4(CE_DRAW_ASC, g + s + 8u);
                OE_K4(CE_DRAW_ASC, g + s + 16u); OE_K4(CE_DRAW_ASC, g + s + 24u);
            }
        }
        for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
            OE_K2(CE_DRAW_ASC, g + 2u);  OE_K2(CE_DRAW_ASC, g + 6u);  OE_K2(CE_DRAW_ASC, g + 10u); OE_K2(CE_DRAW_ASC, g + 14u);
            OE_K2(CE_DRAW_ASC, g + 18u); OE_K2(CE_DRAW_ASC, g + 22u); OE_K2(CE_DRAW_ASC, g + 26u);
            for (u32 s = 30u; s < blk - 2u; s += 32u) {
                OE_K2(CE_DRAW_ASC, g + s);       OE_K2(CE_DRAW_ASC, g + s + 4u);
                OE_K2(CE_DRAW_ASC, g + s + 8u);  OE_K2(CE_DRAW_ASC, g + s + 12u);
                OE_K2(CE_DRAW_ASC, g + s + 16u); OE_K2(CE_DRAW_ASC, g + s + 20u);
                OE_K2(CE_DRAW_ASC, g + s + 24u); OE_K2(CE_DRAW_ASC, g + s + 28u);
            }
        }
        for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
            CE_DRAW_ASC(g+1u,g+2u);   CE_DRAW_ASC(g+3u,g+4u);   CE_DRAW_ASC(g+5u,g+6u);  CE_DRAW_ASC(g+7u,g+8u);
            CE_DRAW_ASC(g+9u,g+10u);  CE_DRAW_ASC(g+11u,g+12u); CE_DRAW_ASC(g+13u,g+14u);
            OE_K1_8(CE_DRAW_ASC, g + 15u);
            for (u32 s = 31u; s < blk - 1u; s += 32u) {
                OE_K1_8(CE_DRAW_ASC, g + s); OE_K1_8(CE_DRAW_ASC, g + s + 16u);
            }
        }
    }
}

LOCAL_NOINLINE void oddeven_merge_16384_asc(void) {
    for (u32 t = 0u; t < 8192u; t += 32u) { OE_BLK32(CE_MRG_ASC, t, 8192u); }
    for (u32 k = 4096u; k >= 32u; k >>= 1u) {
        u32 lim = 16384u - k, step = 2u * k;
        for (u32 s = k; s < lim; s += step) {
            for (u32 t = 0u; t < k; t += 32u) { OE_BLK32(CE_MRG_ASC, s + t, k); }
        }
    }
    for (u32 s = 16u; s < 16368u; s += 32u) {
        OE_BLK8(CE_MRG_ASC, s, 16u); OE_BLK8(CE_MRG_ASC, s + 8u, 16u);
    }
    OE_BLK8(CE_MRG_ASC, 8u, 8u);
    for (u32 s = 24u; s < 16376u; s += 32u) {
        OE_BLK8(CE_MRG_ASC, s, 8u); OE_BLK8(CE_MRG_ASC, s + 16u, 8u);
    }
    OE_K4(CE_MRG_ASC, 4u); OE_K4(CE_MRG_ASC, 12u); OE_K4(CE_MRG_ASC, 20u);
    for (u32 s = 28u; s < 16380u; s += 32u) {
        OE_K4(CE_MRG_ASC, s); OE_K4(CE_MRG_ASC, s + 8u); OE_K4(CE_MRG_ASC, s + 16u); OE_K4(CE_MRG_ASC, s + 24u);
    }
    OE_K2(CE_MRG_ASC, 2u);  OE_K2(CE_MRG_ASC, 6u);  OE_K2(CE_MRG_ASC, 10u); OE_K2(CE_MRG_ASC, 14u);
    OE_K2(CE_MRG_ASC, 18u); OE_K2(CE_MRG_ASC, 22u); OE_K2(CE_MRG_ASC, 26u);
    for (u32 s = 30u; s < 16382u; s += 32u) {
        OE_K2(CE_MRG_ASC, s);       OE_K2(CE_MRG_ASC, s + 4u);
        OE_K2(CE_MRG_ASC, s + 8u);  OE_K2(CE_MRG_ASC, s + 12u);
        OE_K2(CE_MRG_ASC, s + 16u); OE_K2(CE_MRG_ASC, s + 20u);
        OE_K2(CE_MRG_ASC, s + 24u); OE_K2(CE_MRG_ASC, s + 28u);
    }
    CE_MRG_ASC(1u,2u);  CE_MRG_ASC(3u,4u);   CE_MRG_ASC(5u,6u);   CE_MRG_ASC(7u,8u);
    CE_MRG_ASC(9u,10u); CE_MRG_ASC(11u,12u); CE_MRG_ASC(13u,14u);
    OE_K1_8(CE_MRG_ASC, 15u);
    for (u32 s = 31u; s < 16383u; s += 32u) {
        OE_K1_8(CE_MRG_ASC, s); OE_K1_8(CE_MRG_ASC, s + 16u);
    }
}
#undef OE_K1_8
#undef OE_K2
#undef OE_K4
#undef OE_BLK32
#undef OE_BLK8
#undef CE_MRG_ASC
#undef CE_DRAW_ASC

/* One-time end-of-Phase-1 in-place Odd-Even Mergesort of each 8,192-core chunk ASCENDING by A38 (4 chunks = 32,768!) */
LOCAL_NOINLINE void phase1_sort_core_chunks_asc(void) {
    if (g_ncores == 0u) return;
    u32 a38_0 = g_c_A38[0u].v[0u], a39_0 = g_c_A39[0u].v[0u];
    epoch96_t e_0 = { g_ep0[0u].v[0u], g_ep1[0u].v[0u], g_ep2[0u].v[0u] };
    for (u32 m = g_ncores; m < R40_MAX_CORES; m++) { wr_core_slot(m, a38_0, a39_0, e_0); }

#define CE_CORE_ASC(ia, ib) do { \
    u32 _ka = rd_c_A38((ia)), _kb = rd_c_A38((ib)); \
    if (_ka > _kb) { \
        u32 _a39a = rd_c_A39((ia)), _a39b = rd_c_A39((ib)); \
        epoch96_t _ea = { rd_ep0((ia)), rd_ep1((ia)), rd_ep2((ia)) }; \
        epoch96_t _eb = { rd_ep0((ib)), rd_ep1((ib)), rd_ep2((ib)) }; \
        wr_core_slot((ia), _kb, _a39b, _eb); \
        wr_core_slot((ib), _ka, _a39a, _ea); \
    } \
} while (0)
    for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
        u32 base = ch * R40_BATCH_DRAWS;
        for (u32 p = 1u; p < R40_BATCH_DRAWS; p <<= 1u) {
            u32 blk = 2u * p;
            for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
                for (u32 t = 0u; t < p; t++) { CE_CORE_ASC(base + g + t, base + g + t + p); }
            }
            for (u32 k = p >> 1u; k > 0u; k >>= 1u) {
                u32 lim = blk - k, step = 2u * k;
                for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
                    for (u32 s = k; s < lim; s += step) {
                        for (u32 t = 0u; t < k; t++) { CE_CORE_ASC(base + g + s + t, base + g + s + t + k); }
                    }
                }
            }
        }
    }
#undef CE_CORE_ASC
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    u256_t k0 = independent_uniform_random256();
    g_p1_key.w[0] = (u32)(k0.w0);       g_p1_key.w[1] = (u32)(k0.w0 >> 32u);
    g_p1_key.w[2] = (u32)(k0.w1);       g_p1_key.w[3] = (u32)(k0.w1 >> 32u);
    g_p1_key.w[4] = (u32)(k0.w2);       g_p1_key.w[5] = (u32)(k0.w2 >> 32u);
    g_p1_key.w[6] = (u32)(k0.w3);       g_p1_key.w[7] = (u32)(k0.w3 >> 32u);

    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        (void)phase1_run_window(lo, hi);
        lo++;
        if (lo == 0ULL) hi++;
    }
    phase1_sort_core_chunks_asc();
    return (g_ncores > 0u) ? 1u : 0u;
}

/* Single 65,536-draw hoisted S_15 sub-window (8 batches x 8,192 draws merged against 4 sorted-asc 8,192-core chunks!) */
LOCAL_NOINLINE u32 run_subwindow_m32768(void) {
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

    u32 a15 = SHA256_IV0, b15 = SHA256_IV1, c15 = SHA256_IV2, d15 = SHA256_IV3;
    u32 e15 = SHA256_IV4, f15 = SHA256_IV5, g15 = SHA256_IV6, h15 = SHA256_IV7;
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0],  SHA256_K00);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1],  SHA256_K01);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2],  SHA256_K02);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3],  SHA256_K03);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4],  SHA256_K04);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5],  SHA256_K05);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6],  SHA256_K06);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7],  SHA256_K07);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8],  SHA256_K08);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9],  SHA256_K09);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K10);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K11);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K12);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K13);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K14);

    u32 t1_15_base  = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K15 + w15_base;
    u32 t2_15       = S0(a15) + MAJ(a15, b15, c15);
    u32 a16_base    = t1_15_base + t2_15;
    u32 e16_base    = d15 + t1_15_base;
    u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
    u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
    u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 hw20_k20 = hw20 + SHA256_K20;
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
    u32 c_r16 = g15 + SHA256_K16 + hw16;
    u32 c_r17 = f15 + SHA256_K17 + c17;
    u32 c_r18 = e15 + SHA256_K18 + hw18;
    u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;

    state8_t iv = {{ SHA256_IV0, SHA256_IV1, SHA256_IV2, SHA256_IV3, SHA256_IV4, SHA256_IV5, SHA256_IV6, SHA256_IV7 }};

#define R40_RND_MAJ(w, k) do { \
    u32 _t1 = h + S1(e) + CH(e, f, g) + (k) + (w); \
    u32 _xn = a ^ b; \
    u32 _t2 = S0(a) + ((_xn & xab) ^ b); \
    xab = _xn; \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)

    u32 n_a48 = 0u;
    for (u32 batch = 0u; batch < R40_BATCHES_WIN; batch++) {
        u32 batch_off = batch << 13u;
        u32 w15_b = w15_base + batch_off, a16_b = a16_base + batch_off, e16_b = e16_base + batch_off;
        for (u32 bi = 0u; bi < R40_BATCH_DRAWS; bi++) {
            u32 w15 = w15_b + bi;
            u32 a = a16_b + bi, b = a15, c = b15, d = c15;
            u32 e = e16_b + bi, f = e15, g = f15, h = g15;
            u32 xab = a ^ a15;
            { u32 t1 = c_r16 + S1(e) + (f15 ^ (e & e15_xor_f15));
              u32 t2 = S0(a) + ((xab & a15_xor_b15) ^ a15);
              h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 s1_w15 = s1(w15), w17 = s1_w15 + c17;
            { u32 t1 = c_r17 + s1_w15 + S1(e) + CH(e, f, g);
              u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
              h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            { u32 t1 = c_r18 + S1(e) + CH(e, f, g);
              u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
              h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 w19 = s1(w17) + c19;       R40_RND_MAJ(w19, SHA256_K19);
            { u32 t1 = h + S1(e) + CH(e, f, g) + hw20_k20;
              u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
              h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 w21 = s1(w19) + c21;       R40_RND_MAJ(w21, SHA256_K21);
            u32 w22 = w15     + c22;       R40_RND_MAJ(w22, SHA256_K22);
            u32 w23 = s1(w21) + c23;       R40_RND_MAJ(w23, SHA256_K23);
            u32 w24 = s1(w22) + w17 + c24; R40_RND_MAJ(w24, SHA256_K24);
            u32 w25 = s1(w23) + c25;       R40_RND_MAJ(w25, SHA256_K25);
            u32 w26 = s1(w24) + w19 + c26; R40_RND_MAJ(w26, SHA256_K26);
            u32 w27 = s1(w25) + c27;       R40_RND_MAJ(w27, SHA256_K27);
            u32 w28 = s1(w26) + w21 + c28; R40_RND_MAJ(w28, SHA256_K28);
            u32 w29 = s1(w27) + w22 + c29; R40_RND_MAJ(w29, SHA256_K29);
            u32 w30 = s1(w28) + w23 + s0(w15) + b0.w[14]; R40_RND_MAJ(w30, SHA256_K30);
            u32 w31 = s1(w29) + w24 + s0_w16  + w15;      R40_RND_MAJ(w31, SHA256_K31);
            u32 w32 = s1(w30) + w25 + s0(w17) + hw16;     R40_RND_MAJ(w32, SHA256_K32);
            u32 w33 = s1(w31) + w26 + s0_w18  + w17;      R40_RND_MAJ(w33, SHA256_K33);
            u32 w34 = s1(w32) + w27 + s0(w19) + hw18;     R40_RND_MAJ(w34, SHA256_K34);
            u32 w35 = s1(w33) + w28 + s0_w20  + w19;      R40_RND_MAJ(w35, SHA256_K35);
            u32 w36 = s1(w34) + w29 + s0(w21) + hw20;     R40_RND_MAJ(w36, SHA256_K36);
            u32 w37 = s1(w35) + w30 + s0(w22) + w21;      R40_RND_MAJ(w37, SHA256_K37);
            u32 w38 = s1(w36) + w31 + s0(w23) + w22;
            u32 t1_38 = h + S1(e) + CH(e, f, g) + SHA256_K38 + w38;
            u32 xn_38 = a ^ b;
            u32 a38_val = t1_38 + S0(a) + ((xn_38 & xab) ^ b);
            u32 e39_val = d + t1_38;

            u16 s1_w37_16 = (u16)s1(w37);
            u16 s0_w24_16 = (u16)s0(w24);
            u16 w39_16    = (u16)((u16)(s1_w37_16 + (u16)w32) + (u16)(s0_w24_16 + (u16)w23));
            u16 S1_e39_16 = (u16)S1(e39_val);
            u16 ch_39_16  = (u16)(((u16)e39_val & (u16)e) ^ ((u16)(~(u16)e39_val) & (u16)f));
            u16 t1_39_16  = (u16)((u16)((u16)g + S1_e39_16) + (u16)((u16)(ch_39_16 + (u16)SHA256_K39) + w39_16));
            u16 S0_a38_16 = (u16)S0(a38_val);
            u16 mj_39_16  = (u16)((((u16)a38_val ^ (u16)a) & (u16)xn_38) ^ (u16)a);
            u16 a39_lo16  = (u16)(t1_39_16 + (u16)(S0_a38_16 + mj_39_16));

            g_draw_k[bi] = a38_val;
            g_draw_p[bi] = ((u32)a39_lo16 << 14u) | bi;
        }

        oddeven_sort_8192_draws_asc();

        for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
            u32 ch_wbase = ch * 1024u;
#define CPY_DRAW8(o) do { \
    g_mrg_k[(o)+0u]=g_draw_k[(o)+0u]; g_mrg_p[(o)+0u]=g_draw_p[(o)+0u]; \
    g_mrg_k[(o)+1u]=g_draw_k[(o)+1u]; g_mrg_p[(o)+1u]=g_draw_p[(o)+1u]; \
    g_mrg_k[(o)+2u]=g_draw_k[(o)+2u]; g_mrg_p[(o)+2u]=g_draw_p[(o)+2u]; \
    g_mrg_k[(o)+3u]=g_draw_k[(o)+3u]; g_mrg_p[(o)+3u]=g_draw_p[(o)+3u]; \
    g_mrg_k[(o)+4u]=g_draw_k[(o)+4u]; g_mrg_p[(o)+4u]=g_draw_p[(o)+4u]; \
    g_mrg_k[(o)+5u]=g_draw_k[(o)+5u]; g_mrg_p[(o)+5u]=g_draw_p[(o)+5u]; \
    g_mrg_k[(o)+6u]=g_draw_k[(o)+6u]; g_mrg_p[(o)+6u]=g_draw_p[(o)+6u]; \
    g_mrg_k[(o)+7u]=g_draw_k[(o)+7u]; g_mrg_p[(o)+7u]=g_draw_p[(o)+7u]; \
} while (0)
            for (u32 i = 0u; i < R40_BATCH_DRAWS; i += 32u) {
                CPY_DRAW8(i + 0u); CPY_DRAW8(i + 8u); CPY_DRAW8(i + 16u); CPY_DRAW8(i + 24u);
            }
#undef CPY_DRAW8
#define CPY_CORE8(ww) do { \
    blk8_u32_t ka8 = g_c_A38[ch_wbase + (ww)]; \
    blk8_u32_t kb8 = g_c_A39[ch_wbase + (ww)]; \
    u32 base_i = ((ww) << 3u); \
    g_mrg_k[8192u+base_i+0u]=ka8.v[0]; g_mrg_p[8192u+base_i+0u]=((kb8.v[0]&0xFFFFu)<<14u)|0x2000u|(base_i+0u); \
    g_mrg_k[8192u+base_i+1u]=ka8.v[1]; g_mrg_p[8192u+base_i+1u]=((kb8.v[1]&0xFFFFu)<<14u)|0x2000u|(base_i+1u); \
    g_mrg_k[8192u+base_i+2u]=ka8.v[2]; g_mrg_p[8192u+base_i+2u]=((kb8.v[2]&0xFFFFu)<<14u)|0x2000u|(base_i+2u); \
    g_mrg_k[8192u+base_i+3u]=ka8.v[3]; g_mrg_p[8192u+base_i+3u]=((kb8.v[3]&0xFFFFu)<<14u)|0x2000u|(base_i+3u); \
    g_mrg_k[8192u+base_i+4u]=ka8.v[4]; g_mrg_p[8192u+base_i+4u]=((kb8.v[4]&0xFFFFu)<<14u)|0x2000u|(base_i+4u); \
    g_mrg_k[8192u+base_i+5u]=ka8.v[5]; g_mrg_p[8192u+base_i+5u]=((kb8.v[5]&0xFFFFu)<<14u)|0x2000u|(base_i+5u); \
    g_mrg_k[8192u+base_i+6u]=ka8.v[6]; g_mrg_p[8192u+base_i+6u]=((kb8.v[6]&0xFFFFu)<<14u)|0x2000u|(base_i+6u); \
    g_mrg_k[8192u+base_i+7u]=ka8.v[7]; g_mrg_p[8192u+base_i+7u]=((kb8.v[7]&0xFFFFu)<<14u)|0x2000u|(base_i+7u); \
} while (0)
            for (u32 w = 0u; w < 1024u; w += 4u) {
                CPY_CORE8(w + 0u); CPY_CORE8(w + 1u); CPY_CORE8(w + 2u); CPY_CORE8(w + 3u);
            }
#undef CPY_CORE8
            oddeven_merge_16384_asc();

#define ADJ_PAIR_CHK(idx) do { \
    u32 _k0 = g_mrg_k[(idx)], _k1 = g_mrg_k[(idx) + 1u]; \
    u32 _p0 = g_mrg_p[(idx)], _p1 = g_mrg_p[(idx) + 1u]; \
    u16 _h0 = (u16)(_p0 >> 14u), _h1 = (u16)(_p1 >> 14u); \
    u8  _c0 = (u8)((_p0 >> 13u) & 1u), _c1 = (u8)((_p1 >> 13u) & 1u); \
    if (_k0 == _k1 && _h0 == _h1 && ((u8)(_c0 ^ _c1) & 1u)) { \
        if (n_a48 < R40_CAP_A48) { \
            n_a48++; \
            u32 p_core = (_p0 & 0x2000u) ? _p0 : _p1; \
            u32 p_draw = (_p0 & 0x2000u) ? _p1 : _p0; \
            u32 core_idx = (ch << 13u) | (p_core & 0x1FFFu); \
            u32 draw_cvi = batch_off | (p_draw & 0x1FFFu); \
            u32 tgt_a39  = rd_c_A39(core_idx); \
            b0.w[15] = w15_base + draw_cvi; \
            state8_t cv1 = compress40_reg(iv, b0); \
            if (cv1.w[0] == (tgt_a39 + SHA256_IV0) && cv1.w[1] == (_k0 + SHA256_IV1)) { \
                if (g_macro_g1 < R40_CAP_G1_MACRO) { \
                    g_macro_g1++; \
                    if (reconstruct_and_confirm_core(b0, cv1, core_idx)) return 1u; \
                } \
            } \
        } \
    } \
} while (0)
#define ADJ_PAIR8(o) do { \
    ADJ_PAIR_CHK((o)+0u); ADJ_PAIR_CHK((o)+1u); ADJ_PAIR_CHK((o)+2u); ADJ_PAIR_CHK((o)+3u); \
    ADJ_PAIR_CHK((o)+4u); ADJ_PAIR_CHK((o)+5u); ADJ_PAIR_CHK((o)+6u); ADJ_PAIR_CHK((o)+7u); \
} while (0)
            for (u32 p = 0u; p < 16352u; p += 32u) {
                ADJ_PAIR8(p + 0u); ADJ_PAIR8(p + 8u); ADJ_PAIR8(p + 16u); ADJ_PAIR8(p + 24u);
            }
            ADJ_PAIR8(16352u); ADJ_PAIR8(16360u); ADJ_PAIR8(16368u);
            ADJ_PAIR_CHK(16376u); ADJ_PAIR_CHK(16377u); ADJ_PAIR_CHK(16378u); ADJ_PAIR_CHK(16379u);
            ADJ_PAIR_CHK(16380u); ADJ_PAIR_CHK(16381u); ADJ_PAIR_CHK(16382u);
#undef ADJ_PAIR8
#undef ADJ_PAIR_CHK
        }
    }
#undef R40_RND_MAJ
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m32768(void) {
    u64 mi_hi = 0ULL, mi_lo = 0ULL;
    while (mi_hi < R40_G_MACRO_HI || (mi_hi == R40_G_MACRO_HI && mi_lo < R40_G_MACRO_LO)) {
        g_macro_g1 = 0u;
        for (u32 sw = 0u; sw < R40_K_MACRO; sw++) {
            if (run_subwindow_m32768()) return 1u;
        }
        u64 nlo = mi_lo + 1ULL;
        if (nlo < mi_lo) mi_hi++;
        mi_lo = nlo;
    }
    return 0u;
}

int r40_b31_routeB_twophase_v18_attack(void) {
    g_r40_found = 0u;
    phase1_collect_routeB_cores();
    if (g_ncores == 0u) return 0;
    return (int)phase2_online_m32768();
}
```

---

## Appendix F: Supporting Participant-Run `1.100 T`-Trial `R40-SUPER-7 + 25b-CG` Full-Window GPU Census (`H8` Supporting Evidence, NOT Folded Into `EPS_CAP_TOTAL`)
- **Scope & Labeling:** Participant-run full-window GPU census (`run_h8_256w.log`, SHA-256 `169acfd4290c01fa0f3fce9005c9dd78b972c7f8a40298dba2052a7bf88a11eb`; `h8_r40_super7_cg25_256w.jsonl`, SHA-256 `54d635193543d0bd76ad4444cb9a748ed469129a3be4d978e95323fb6ce40437`) executing `N = 256` independent full `2^32` windows (`64` disjoint `2^34` sub-windows = `1,099,511,627,776` exact `25b-CG` trials, `cap_hits = 0`, `ovf = 0`, `global max_trial_iters = 5,934 < P1_TRIAL_DFS_CAP = 8,192`):
  - Per-`2^32` window (`n = 256`): `mean = 35,826,192.1`, `sd = 68,358.8`, `min = 35,588,310`, `max = 36,048,422`.
  - Disjoint `2^34` sub-windows (`n = 64`): `mean = 143,304,768.5` (`143.30M`), `sd = 154,219.0`, `max = 143,694,088` (`143.69M`), zero-premise Bernstein `UCB_34(alpha = 1e-6, B'=8,192) = 144.02M` (`146.26M` uncapped `B'=137,543`) `<< mu_decl = 1,050.00M << W = 1,700.00M`.
  - Direct `F_13(32b)` root yield: `2,429,047 / 1,099,511,627,776 = 2^-18.78804` vs exact `2^-18.79055` (`0` `25b-CG` bias!).
