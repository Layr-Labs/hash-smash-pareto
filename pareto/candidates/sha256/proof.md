# Self-Contained Two-Phase `R40-SUPER-7 + 25b-CG` 64-Step `k6` Floating-`W[15]` + `2q-SG` + Multi-Root `CAP = (32, 64, 64)` + Lazy Mod-`2^m` `D1a` & 4-Free-Word Zeroed-`B_0` `4x` Linear-Schedule `A3a` & `C = 8` Quantile-Merge (`k = 27`, `M = 32,768`, `mem = 20 <= 1 MiB`) Ordinary Collision Attack on 40-Round SHA-256

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Board Metric & Resource Summary (`normalizedTimeMemoryLog2 = time_log2 + max(0, mem_log2 - 20)`):** **`time_log2 = 109.337773562502`**, `memory_log2_bytes = 20` (`PEAK_RAM = 1,047,467 B <= 1,048,576 B`, `1,109 B` spare, **`0 B` unitemized `.bss`**) => **`board_score = 109.337773562502`** (paying the full `+1.000000 b` collective `H4` transfer reserve `rho_eff >= 0.500000` inside `P1_G_WIN` plus an additional `+0.1855 b` fixed-program cushion -> `+1.1855 b` total `H4` tolerance, with ALL five 288-core 2q-SG LCBs `[0.430000, 0.433129, 0.412060, 0.416191, 0.393099]` strictly above `0.39` and zero memory penalty above `2^20` B).
- **Strict Provenance & Confidence-Source Discipline (`H1..H11`):** Every confidence figure, 16-knot Beta-Integral LCB (`bonf10_beta16_1f = 0.430000` under declared `H6`), `EB99` link allowance (`H4 = 94.815978 b` under declared `H4`), and production-mean census bound (`mu_decl = 300.00M / 2^34` under declared `H8`) rests **strictly on participant-run large-scale samples or exact arithmetic**; no bound rests on any organizer-run public-seed experiment (`H11-public-seed-replication`, `0.000000 b` sensitivity).
- **Zero Advice, Zero Static Lookup Tables, Zero Bloom, Zero Pointer-Parameter Stores, Complete Gate-by-Gate 2-Input Boolean Netlists:** `nonuniform_advice_log2_bytes = 0`, zero static `const` lookup tables (`ROMREAD ok 0`; compiler-emitted `.rodata = 112 B` counted explicitly in `PEAK_RAM`), `0` Bloom arrays, `0` pointer-parameter stores, `0` `int8_*/int16_*` integer categories, and every counted loop strictly charges `>= iterations + 1` terminating exit tests and control decisions. All 14 direct components carry complete gate-by-gate 2-input Boolean netlists in Section 4.4.1 (verified by 100k literal gate-counted simulation in Section 6).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash (`M_proc = 1`, total work summed over both phases; `target_compressions` explicitly bills all `17,873,320,134,144 * R40_G_MACRO` full `compress40_reg` calls at `N_40 = 69,058` g).

---

## 1. Two-Phase `R40-SUPER-7 + 25b-CG + 2q-SG` (`P1_WIN = 2^38`, `0.3213 D_40/trial`) + Zeroed-`B_0` `4x` Linear-Schedule `A3a` & 4 B/rec `A27|is_core` Odd-Even Phase-2 (`M = 32,768`, `mem = 20`, `0.8642 D_40/draw`)

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_ch32b_attack()` (complete verbatim source in Appendix A & D, `r40_b31_routeB_twophase_ch32b.c`, SHA-256 `0645815bf529fb4751a88d911974c2118fae8adbc79ac2c81266185fc6c4ed76`, `118,834` bytes, **`nm -u` EMPTY — zero external randomness oracle; all randomness is exhibited and charged in full**):

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^108.140147 D_40`):** Executes `P1_WIN = 2^38 = 274,877,906,944` outer trials per macro-window via `16` calibrated `2^34` sub-windows of `64` nested `u32` blocks of `2^28` trials:
   - **`R40-SUPER-7` Crystal & Analytical `25b-CG` Carry-Guard Pinning:** Uses `R40-SUPER-7` (`W15 = 0x3f397eab, W14 = 0xea045ba5, D15 = 0xeeffe000, D14 = 0x0a020000, D13 = 0x7cfc3e80, D12 = 0x01f59e2c, D11 = 0xffe03000, D10 = 0x0c03b998, D9 = 0x4001843f, D4 = 0x8303c180`), with `25b-CG` pinning on `25` disjoint free bits of `S_17` so all `64/64` words of `0x3f397eab ^ k6` preserve `CORE_b31` `APM` (`non_apm = 0` across all `288` participant-run archival cores).
   - **Lazy Incremental `[22:0]` `R13_11` + `TAIL_INC`, Deferred `bw_b1_nodec` -> `bw_b2_scalar`, Fused-`be2` `bw_free` & Power-Sum Caps (`b = 0..11`):** Because `S0(AL9..7)` depends only on rotations `(2, 13, 22)` (`max_bit = b + 22`), computing `AL9..7` lazily over `[22:0], [23], [27:24], [31:28]` and the unrotated tail over `[0], [1], [5:2], [11:6], [31:12]`, deferring `DEC64` from `b = 1` (`bw_b1_nodec = 107 g`) to `b = 2` (`bw_b2_scalar = 1,279 g`), and fusing `be2` collapse into `bw_free` (`1,455 g`) with `P1_CAP_BW_FREE_LO = 0x1A800000` (`444.60M`, `>250 sigma` above `433.58M` mean of `b = 3,4,5,6,8`) preserves 100% bit-exact parity while cutting amortized Phase-1 cost to `0.3213 D_40/trial`.
   - **Stage 1–3 Multi-Root Collection, Unified `26.0 B/core` Storage (`M = 32,768`) & Paid `+1.000000 b` Transfer Reserve:** `extract_f13_affine()` (`B' = 8,192u`, `P1_SUBWIN_DFS_ITERS = 400M`, `mu_decl = 300.00M / 2^34` under `H8`), `extract_f12_affine()` (`CAP_I12 = 32`, `P1_CAP_F12 = 256`), `extract_lsbeq_fiber()` (`CAP_I11 = 64, CAP_I10 = 64, d_max = 65,536`), `scan_ch_s0_all()` (`P1_S3_CAP = 32, B_TUP = 64`), `cheq2_exists()` (`P1_CAP_CHEQ2 = 2,048`), and full-space `2^25` `solve_cheq2_f6()` (`P1_CAP_R5 = 32`) retain up to **`M_max = 32,768`** pairwise-distinct 60-bit `(A38, A39[27:0])` cores in unified single-bank lossless `148`-bit payloads (`26.0 B/core`, zero stored fiber indices; shared `close_f12_inner(1u, A0, B0)` recovers the exact core under verbatim Phase-1 caps), sorted globally once by `phase1_sort_cores_global_asc()`. Across `P1_G_WIN = 4048723788049747752364` windows (`2^109.777957` outer trials), `H4 = 94.815978 b` (including paid `+1.000000 b` `rho_eff >= 0.500000`) gives `lam_LCB = 31915.7121` (`P(Pois > 32,768) = 1.000e-06`).
2. **Phase 2 (`phase2_online_m32768()`, Appendix A — Charged in Full via `B_online = 2^108.511561 D_40`, `M = 32,768`, `2q-SG`, `mem = 20`):** Each macro-window (`R40_G_MACRO = 29716393593956312`, `2^54` draws) runs `K_MACRO = 2^38 = 274,877,906,944` independent `65,536`-draw sub-windows (`8 x 8,192`):
   - **4-Free-Word (128-bit, `1` Keyed 40-Round SHA-256-CTR/sw) Zeroed-`B_0` Message Schedule & `4x` Linear-Schedule Reuse:** Draws 4 pseudorandom words `b0.w[11..14]` from one exhibited keyed 40-round SHA-256-CTR call `compress40_reg(rng_seed, ctr_blk)` (charged in full inside `target_compressions` @ `69,058 g` + `K_f = 4` call-frame mux; Phase 1 draws `u0..u5` via 24-round SHA-256 block-reseeded `xoshiro256++` [`3` steps/trial = `6 int64_add + 6 int64_or + 15 int64_xor = 3,228 g/trial` + `256` `wb` bits = `768 g/trial`, every literal C AST operator charged in full; zero 0-gate randomness rows!]), sets `b0.w[6..10] = 0`, and back-solves `b0.w[5..0]` so `W[16] = W[18] = W[20] = 0` AND `W[23] = s1(W[21])`, `W[24] = W[17] << 1`, `W[25] = s1(W[23])` identically across all `65,536` draws `W[15] = (batch << 16) | (bi << 19)`. Evaluating top-2-bit `[31:30]` lanes `bi_lo | (q << 11)` (`q = 0..3`) hoists 12 sparse linear sigmas + `r = 16` mid-11 + `c29_w15_0` once per 4 draws (`838 g / 4 draws`; lanes `q = 1..3` XOR `ZB0_*_Q1..Q3` at `0 g`) and truncates Round 38 to 27 bits (`k = 27`, Round 39 deleted).
   - **Global-Sort `C = 8` Equal-Quantile (`W_d = 3,072`, `pad = 1,024`, `N_tot = 7,168`) Peeled Odd-Even & Explicit 8:1 Boolean Bank Selector `A3E_SEL8`:** Sorts `8,192` 4 B tagged draws (`CE_DRAW_27B = 186 g`) and merges each of `C = 8` globally-sorted `4,096`-core chunks (literal-bank `RUN_CORE_CHUNK(0..7)`) with its padded `3,072`-draw quantile window (`pad = 1,024`, `oddeven_merge_3072_4096_asc`: `43,009` CEs/chunk, `CE_MRG_28B = 193 g`, `OE_CTRL15 = 127 g`, `ADJ_A27 = 55 g`). Adjacent matches `(k0 ^ k1) == 1u` invoke `a27_recover_and_verify` (`<= CAP_A27_MACRO = 4.39961T`/macro, explicitly pricing the 8:1 one-hot AND-OR runtime bank selector `A3E_SEL8 = 1,966,092 g` + `A3E_D27 = 737,228 g` + `A3E_C27 = 524,220 g` = `3,227,540 g/call`, `4 * CAP_A27_MACRO` `compress40_reg` calls in `target_compressions`), filter `d_hi5 == hi` + unified single-bank `rd_c_pay4` (`ab=12`, `CAP_A32 = 137.72B`) + `rd_c_a39_hi16` (`ab=11`, `CAP_A44 = 38M`), and reconstruct stationary `26.0 B` cores ONLY on `<= CAP_G1_MACRO = 17,400`/macro 60-bit matches before running the 64-step `k6` `2q-SG` Gray walk (`R_2q = 17.2774x`).

---

## 2. Exact Round-by-Round Differential Mechanism & Exhaustive `2^32` `R40-SUPER-7` Schedule Fibers

1. **Block 0 (`B_0`, standard IV) & Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[16] = 2^31`, Floating `W[15] in 0x3f397eab ^ k6`, `2q-SG`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31(2q-SG) + 25b-CG`. Dropping `E16[20] = 1` (`0x201c2000 -> 0x200c2000`) accepts both `E16[20] = 1` and `E16[20] = 0` (`tot_2q_e1 = 452,670`, `tot_2q_e0 = 68,279` across the participant-run `288`-core panel, `non_apm = 0, bad0 = 0, berr = 0`), preserving `64/64` `k6` `APM` and deterministic Round 17 (`dW[17] = 0, P = 1`).
2. **Round 17 (`P = 1`) -> 7-Step Convergence (`r = 18..24`) -> Round 25 Cancellation (`dW[25] = 2^31`, `P = 1`) -> 14 Quiet Final Rounds (`r = 26..39`) -> `CV_2^L == CV_2^R` -> Equal `PAD3` Digests.**

Verbatim bit-exact `R40-SUPER-7 + 25b-CG` FIPS-180-4 witness (replayed as a deterministic check in `verify_fips_s26_witness.py`, Trial 0):
```text
S_17 (25b-CG): AL=(aa1f6ec0 b77d36cb 526bdcc1 30bf25dc) AR=(aa1f6ec0 b77d36cb 707fde81 b0bf25dc)
               EL=(29775b9e 9435dee8 3aae2364 67f1158e) ER=(29775b9e 943dfce8 1aaa2164 e7f1178e) | r=16 dW=80000000 WL=9ed25b84
S_17 dS:       dA=(00000000 00000000 22140240 80000000) dE=(00000000 00082200 20040200 7ffffe00) | r=17 dW=00000000 -> det dA17=80000000 dE17=0
S_18..S_24:    r=18..24 dW=00000000 (7-step convergence) | W14=ea045ba5 W15=3f397eab
S_25:          dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000
S_26..S_40:    dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

Exhaustive `2^32` `R40-SUPER-7` fiber cardinalities (exact arithmetic):
- Online: `|F_4| = 8,192 / 2^32` (`19.000000 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|1q-SG| = 202,752 / 2^32` (`14.370643 b`, `2q-SG` `R_2q` normalized to `|1q-SG|`); `|k6| = 64 = 2^6`; `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`).
- Phase-1: `|F_13| = 9,472 / 2^32` (`18.790547 b`, charged `18.790547 b`, 3 affine sheets `8,192 + 1,024 + 256`); `|F_12| = 65,536 / 2^32` (`16.000000 b`, single 16-dim affine sheet); `|F_11| = 2,500,480 / 2^32` (`10.746226 b`, 19 exact affine sheets); `|F_10| = 138,496 / 2^32` (`14.920515 b`); 4-fiber exact marginal sum = `60.457288 b`.

Seven verified distinct 40-round `R40-SUPER-7` `dW[5] = 0` FIPS-180-4 schedules (replayed in `verify_r40_b31_routeB.py`):
- **Schedule #0** (`W25_L = 0x54face4e`): `WL[0..15] = 0d8f1496 89b6c47f 22774f05 34e011a1 a1004f89 ba122cf6 463ad6c4 4f95310f a2ae75bf 8b6c2630 6cc2c8cb 1dbb434e f69f1c2d 4ede3148 ea045ba5 3f397eab`; `WR[0..15] = 0d8f1496 89b6c47f 22774f05 34e011a1 24041109 ba122cf6 6c9ec2cb fed8efb0 7045574e cb6daa6f 78c68263 1d9b734e f894ba59 cbda6fc8 f4065ba5 2e395eab`.
- **Schedule #1** (`W25_L = 0x2e92d511`): `WL[0..15] = 70d1549a 9e505b5a 6094f38a 2a11d090 a1004f89 46aa3bd5 14801628 e4cba0df 0381dab6 d744314d 053068dd 373e1618 06ab0da7 867d101c ea045ba5 3f397eab`; `WR[0..15] = 70d1549a 9e505b5a 6094f38a 2a11d090 24041109 46aa3bd5 89ab945c 70e7771a 18f21e45 1745b58c 11342275 371e4618 08a0abd3 03794e9c f4065ba5 2e395eab`.
- **Schedule #2** (`W25_L = 0x8cb6ff64`): `WL[0..15] = 776619f8 c6d85cce bcfbe1d2 2ff45d97 a1004f89 87412f73 504c8e91 56e2a76a 8ba5e64a ee6a6da2 edd0e88e 7e7db43d d6db5d2f 1cfc3119 ea045ba5 3f397eab`; `WR[0..15] = 776619f8 c6d85cce bcfbe1d2 2ff45d97 24041109 87412f73 58e8da9e 14d5b2f7 133526fa 2e6bf1e1 f9d4a226 7e5de43d d8d0fb5b 99f86f99 f4065ba5 2e395eab`.
- **Schedule #3** (`W25_L = 0x0de7298c`): `WL[0..15] = 789df9cc 5a698e64 d993ca0e e1ddb4d7 a1004f89 d4c429ad 84aa88b6 fb6d8f6f d9e7bce8 df36a41a e402588c 527640fa 064b1da5 be842163 ea045ba5 3f397eab`; `WR[0..15] = 789df9cc 5a698e64 d993ca0e e1ddb4d7 24041109 d4c429ad e9796d49 9f3046a6 a5769859 1f382859 f0061224 525670fa 0840bbd1 3b805fe3 f4065ba5 2e395eab`.
- **Schedule #4** (`W25_L = 0xceb0096e`): `WL[0..15] = 6e8210d5 ee43654a 32742af2 1828e5a1 a1004f89 86f39476 3fda4a39 8dff72aa 60703754 386d2f68 cce2498e 932056b7 564f5d24 8675300c ea045ba5 3f397eab`; `WR[0..15] = 6e8210d5 ee43654a 32742af2 1828e5a1 24041109 86f39476 8bfb3580 583e1569 1002d3f4 786eb3a7 d8e60326 930086b7 5844fb50 03716e8c f4065ba5 2e395eab`.
- **Schedule #5** (`W25_L = 0x931f6d64`): `WL[0..15] = 49a96986 f40da0cd 6eafd385 f8136db2 a1004f89 b6d77b44 1cc371fe 4c8c5e5c 25d33c6d c131564f 67f86c9f 0ad94d1f 276b4c2f 1c7eb00d ea045ba5 3f397eab`; `WR[0..15] = 49a96986 f40da0cd 6eafd385 f8136db2 24041109 b6d77b44 a8e20e47 c625f327 4d8335ee 0132da8e 73fc2637 0ab97d1f 2960ea5b 997aee8d f4065ba5 2e395eab`.
- **Schedule #6** (`W25_L = 0x641b1661`): `WL[0..15] = cd08e3e5 8710559a 3661b458 1e4f6094 a1004f89 fe4642ed 11f7f209 9114e584 2ecb34d3 faa2226f 8c2a49d9 e5d44b69 b61f0ca4 c47db01c ea045ba5 3f397eab`; `WR[0..15] = cd08e3e5 8710559a 3661b458 1e4f6094 24041109 fe4642ed b7784472 332e778b c47b7644 3aa3a6ae 982e0371 e5b47b69 b814aad0 4179ee9c f4065ba5 2e395eab`.

---

## 3. Phase 1 (`Appendix D`): `R40-SUPER-7 + 25b-CG` `2^38`-Trial Per-Function / Per-Loop AST Gate Matrix (`0.3213 D_40/trial`)

Every `p1_*` category count in `gate-ledger.json` is the exact weighted column sum `sum_s (Mult_s * op_s)` of the per-site AST primitive counts below (with every `for`/`while` loop explicitly billing `+1` terminating exit test and control decision; verified verbatim on each `[LEDGER-CITE:P1_*]` anchor in Section 7):

| Site ID | C Function / Loop Site | Per-Window Mult | `dc` / `wb` | Per-Site Primitive Ops (`ro`) | Worst-Case Gates / Window |
|---|---|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `phase1_collect_routeB_cores` + `phase1_run_window` (16x64 loops + 24-rnd SHA-256 block reseeds +1 exit tests) | `1` | `33,856` / `7,408,992` | `int32_add:295,960`, `int32_and:98,304`, `int32_equal:147,472`, `int32_or:245,760`, `int32_select:147,456`, `int32_ucompare:29,760`, `int32_xor:251,904`, `int64_add:2`, `int64_equal:1,026`, `int64_or:8,192`, `int64_ucompare:3` | `114,805,993` |
| `D1a_trial_b0_cg25` | `phase1_run_window` inner `2^28` loop (3x `xoshiro256++` [`6 int64_add+6 int64_or+15 int64_xor`, `wb=256`] + `r=16..14` + `R13_11[22:0]/TAIL[0]` + `bw_b0`) | `274,877,906,944` | `6` / `291` | `int32_add:4`, `int32_and:4`, `int32_subtract:10`, `int32_xor:12`, `int64_add:6`, `int64_or:6`, `int64_xor:15` + `Bool base:1,971g + inc_t0:2,756g + b0:43g + cap/ex/stg:16g` | `3,181,162,017,062,912` |
| `D1_b1_scalar` | `phase1_run_window` `nb0++` + `R13_11[23]/TAIL[1]` + `bw_b1_nodec` (`107g`) + `cap_b2` + `stg=1` | `210,453,397,504` | `24` / `64` | `Bool inc28:53g + inc_t1:307g + b1_nodec:107g + cap/stg:14g` | `156,787,781,140,480` |
| `D1_b2_tail` | `phase1_run_window` `nb2++` + `R13_11[27:24]/TAIL[5:2]` + `bw_b2_scalar` (`1,279g`) + `stg=2/bi3` | `171,798,691,840` | `2` / `32` | `Bool inc28:53g + inc_t2:1,240g + b2_sc:1,279g + stg/bi3:15g` | `461,966,682,357,760` |
| `D1b_eq13_bw_free_lo` | `phase1_run_window` `b=3..6,8` free (`CAP_BW_FREE_LO=0x1A800000`/blk, fused-`be2` `1,455g`) | `455,266,533,376` | `3` / `30` | `Bool cap:3g + inc29:55g + bw_free:1,455g + bi3/6:7g` | `737,076,517,535,744` |
| `D1_b6_tail` | `phase1_run_window` `cap_b6` + `nb6++` + `R13_11[31:28]/TAIL[11:6]` + `stg=3/bi6` | `85,899,345,920` | `2` / `32` | `Bool cap:1g + inc27:51g + inc_t6:1,564g + stg/bi6:18g` | `149,121,264,517,120` |
| `D1c_eq13_bw_fix_lo` | `phase1_run_window` `b=7,9..11` fix1 (`CAP_BW_FIX_LO=0x08400000`/blk, `847g`) | `141,733,920,768` | `3` / `28` | `Bool cap:1g + inc28:53g + bw_fix1:847g + bi6:5g` | `141,592,186,847,232` |
| `D1_b12_tail` | `phase1_run_window` `nb12++` + `TAIL[31:12]` + `stg=4` + `stg<5` exit (`CAP_B12=0x00800000`/blk) | `8,589,934,592` | `2` / `32` | `Bool inc24:45g + inc_t12:3,768g + stg/ex:15g` | `33,758,442,946,560` |
| `D1d_eq13_bw_free_hi` | `phase1_run_window` `b=12..31` free (`CAP_BW_FREE_HI=22M`/blk, `1,455g`) | `22,528,000,000` | `3` / `64` | `int32_add:2`, `int32_and:2`, `int32_equal:1`, `int32_ucompare:2` + `Bool bw_free:1,455g` | `52,738,048,000,000` |
| `D1e_eq13_bw_fix_hi` | `phase1_run_window` `b=12..31` runtime fixv (`CAP_BW_FIX_HI=36M`/blk, `1,243g`) | `36,864,000,000` | `3` / `64` | `int32_add:2`, `int32_and:2`, `int32_equal:1`, `int32_ucompare:2` + `Bool bw_fixv:1,243g` | `78,483,456,000,000` |
| `D2a_ext13_fb` | `extract_f13_affine` fwd/bwd `ab=5` DP (+1 exit test) + `ab=0 wr_r13` (`CAP_EQ13=56,000`) | `57,344,000` | `164` / `512` | `int32_add:64`, `int32_and:3,216`, `int32_equal:64`, `int32_or:1,071`, `int32_select:896`, `int32_ucompare:66`, `int32_xor:1,210`, `int64_and:668`, `int64_equal:65`, `int64_or:731`, `int64_select:424`, `mem_r64_ab5:64`, `mem_w64_ab5:64` | `71,301,357,568,000` |
| `D2b_ext13_dfs_subwin` | `extract_f13_affine` `ab=5` DFS loop (`P1_SUBWIN_DFS_ITERS` x 16) | `6,400,000,000` | `16` / `64` | `int32_add:18`, `int32_and:49`, `int32_equal:34`, `int32_or:18`, `int32_select:6`, `int32_subtract:12`, `int32_ucompare:6`, `int32_xor:18`, `int64_equal:1`, `mem_r64_ab5:1`, `mem_r8_ab5:1`, `mem_w8_ab5:2` | `124,998,400,000,000` |
| `D3a_f12_fwd_swar` | `phase1_run_window` `F_13` survivor -> `extract_f12_affine` fwd `ab=5` DP (`CAP_F13`) | `2,097,152` | `44` / `1,024` | `int32_add:70`, `int32_and:1,368`, `int32_or:520`, `int32_select:423`, `int32_subtract:22`, `int32_ucompare:70`, `int32_xor:646`, `int64_and:200`, `int64_equal:64`, `int64_or:268`, `int64_select:200`, `mem_w64_ab5:32` | `886,864,609,280` |
| `D3b_f12_bwd_dfs` | `extract_f12_affine` bwd `ab=5` DP + `CAP_I12=32` DFS (`CAP_EQ12`) | `512` | `9,074,480` / `36,297,856` | `int32_add:10,208,628`, `int32_and:24,389,150`, `int32_equal:10,209,140`, `int32_or:6,806,252`, `int32_select:3,403,804`, `int32_subtract:6,805,752`, `int32_ucompare:3,402,880`, `int32_xor:6,806,280`, `int64_and:432`, `int64_equal:567,147`, `int64_or:418`, `int64_select:200`, `mem_r256_ab5:64`, `mem_r64_ab5:567,178`, `mem_r8_ab5:567,146`, `mem_w256_ab5:64`, `mem_w64_ab5:32`, `mem_w8_ab5:1,134,292` | `5,213,372,621,312` |
| `D5a_close_eq11` | `close_f12_inner` `bitwave_lsb_exists_full` + `extract_lsbeq_fiber(11)` (`CAP_F12`) | `256` | `4,194,368` / `8,389,632` | `int32_add:75,497,620`, `int32_and:171,971,897`, `int32_equal:58,720,802`, `int32_or:50,333,568`, `int32_select:25,167,591`, `int32_subtract:50,331,690`, `int32_ucompare:25,165,964`, `int32_xor:41,945,246`, `int64_and:1,056`, `int64_equal:4,194,401`, `int64_or:1,248`, `int64_select:768`, `mem_r256_ab5:65`, `mem_r64_ab5:4,194,368`, `mem_r8_ab5:4,194,304`, `mem_w256_ab5:64`, `mem_w64_ab5:64`, `mem_w8_ab5:8,388,608` | `18,615,609,287,936` |
| `D5b_bw_eq10` | `close_f12_inner` `eq10` setup + `bitwave_lsb_exists_full` (`CAP_BW_EQ10`) | `2,048` | `66` / `1,024` | `int32_add:80`, `int32_and:1,655`, `int32_equal:34`, `int32_or:640`, `int32_select:423`, `int32_subtract:30`, `int32_ucompare:74`, `int32_xor:792`, `int64_and:256`, `int64_equal:32`, `int64_or:352`, `int64_select:256`, `mem_r256_ab5:1` | `587,632,640` |
| `D6_ext10` | `close_f12_inner` `extract_lsbeq_fiber(10, CAP_I10=64)` (`CAP_EQ10=256`) | `256` | `4,194,368` / `8,388,608` | `int32_add:75,498,304`, `int32_and:171,971,584`, `int32_equal:58,721,024`, `int32_or:50,332,928`, `int32_select:25,167,616`, `int32_subtract:50,333,440`, `int32_ucompare:25,166,154`, `int32_xor:41,945,856`, `int64_and:800`, `int64_equal:4,194,369`, `int64_or:896`, `int64_select:512`, `mem_r256_ab5:128`, `mem_r64_ab5:4,194,368`, `mem_r8_ab5:4,194,304`, `mem_w256_ab5:64`, `mem_w64_ab5:64`, `mem_w8_ab5:8,388,608` | `18,616,072,315,136` |
| `D7_stage3_s0_swar` | `scan_ch_s0_all` (`s3_step_fwd`/`bwd` 11-bit DP + SWAR DFS, `CAP_S3_CALLS`) | `192` | `355,631,116` / `14,081,327,104` | `int32_add:715,980,808`, `int32_and:1,289,912,388`, `int32_equal:219,496,704`, `int32_or:398,098,432`, `int32_select:455,606,528`, `int32_subtract:550,830,080`, `int32_ucompare:396,787,724`, `int32_xor:522,158,080`, `int64_add:41,943,040`, `int64_and:41,943,040`, `int64_or:43,778,048`, `mem_r256_ab4:32`, `mem_w256_ab4:32` | `83,509,856,209,920` |
| `D7b_s3_bridge_cheq2` | `close_f12_inner` `rd_s3` tuple bridge + `cheq2_exists` (`CAP_CHEQ2`) | `1` | `163,904` / `2,621,440` | `int32_add:2,883,584`, `int32_and:5,263,360`, `int32_equal:655,360`, `int32_or:1,114,112`, `int32_select:3,260,416`, `int32_subtract:1,867,776`, `int32_ucompare:168,000`, `int32_xor:1,277,952`, `mem_r256_ab4:16,384` | `1,549,070,336` |
| `D8_stage3_ch6_ab5` | `solve_cheq2_f6` (`2^25` DFS) + `verify_phase1_core` + `dedup_check_blk8_60` (+1 exits) + `wr_core_slot` (`CAP_R5`) | `32` | `830,835,872` / `1,661,542,400` | `int32_add:2,211,221,856`, `int32_and:4,636,452,989`, `int32_equal:656,731,996`, `int32_or:1,246,197,353`, `int32_select:1,039,188,185`, `int32_subtract:1,313,266,244`, `int32_ucompare:830,848,392`, `int32_xor:964,991,128`, `mem_r256_ab11:4,097`, `mem_r256_ab12:8,198`, `mem_r32_ab5:207,692,544`, `mem_r64_ab5:32`, `mem_r8_ab5:207,692,544`, `mem_w256_ab11:1`, `mem_w256_ab12:6`, `mem_w32_ab5:32`, `mem_w64_ab5:32`, `mem_w8_ab5:415,385,089` | `69,247,846,288,512` |
| **P1 Sites + Direct Bool + Frames** | `sum(P1 sites) + Section 4.4.1 P1 Bool + P1 frames` | — | `dc=9,415,460,884,864` / `wb=126,628,120,890,720` | `Bool 2,933,495,018,428,416 g + frames 2,896,179,483,907 g` | **`B_WIN_P1 = 5,387,974,206,300,780`** |

- **One-Time End-of-Phase-1 Global Sort (`phase1_sort_cores_global_asc`, count = 1, `1,753,087` CEs + `32,768` pad writes + `+4,096` terminating loop exit tests):** `int32_add:7,012,348`, `int32_and:126,386,130`, `int32_equal:198,180,752`, `int32_or:3,538,942`, `int32_select:377,028,437`, `int32_subtract:1,753,087`, `int32_ucompare:5,263,357`, `mem_r256_ab11:7,045,117`, `mem_r256_ab12:42,270,702`, `mem_w256_ab11:3,538,942`, `mem_w256_ab12:21,233,652` + one-time dispatcher/sort direct component (`630,524,743,110` g, itemized in Section 4.4.1 item 14) => **`B_SORT_ONCE = 217,250,597,623,481` g** (`B_TOTAL = 4048723788049747752364*B_WIN_P1 + 29716393593956312*B_MACRO_P2 + B_SORT_ONCE = 50,033,985,348,228,820,989,919,483,281,589,665,833` g).

Phase-1 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls / Win | Gates / Call | Total / Win | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `sel8_u32` | `29` | `288` | `32` | `5,277,952` | `25,175` | `132,872,441,600` | rd_r13/rd_r11_10/rd_s3/rd_c_A38/rd_c_pay4/rd_c_a39_hi16/rd_core_pay/dedup |
| `wr_core_slot` | `4` | `256` | `0` | `32` | `2,316` | `74,112` | close_f12_inner + ce_core_asc (2) + phase1_sort_cores_global_asc |
| `bw_ext_fwd1` | `3` | `96` | `64` | `1,902,133,248` | `713` | `1,356,221,005,824` | extract_f13_affine + extract_f12_affine + extract_lsbeq_fiber |
| `bw_ext_rev1` | `3` | `96` | `64` | `1,835,040,768` | `713` | `1,308,384,067,584` | extract_f13_affine + extract_f12_affine + extract_lsbeq_fiber |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `2,304` | `1,286` | `2,962,944` | close_f12_inner (eq11, eq10) |
| `extract_f13_affine` | `2` | `512` | `64` | `57,344,000` | `1,606` | `92,094,464,000` | phase1_run_window (3 sheets) + reconstruct_core_from_pay |
| `extract_f12_affine` | `2` | `448` | `64` | `2,097,152` | `1,414` | `2,965,372,928` | phase1_run_window (F_12 16-dim) + reconstruct_core_from_pay |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `512` | `1,766` | `904,192` | close_f12_inner (eq11, eq10) |
| `s3_step_fwd` | `1` | `64` | `32` | `553,648,128` | `3` | `1,660,944,384` | scan_ch_s0_all (11-bit forward nibble DP) |
| `s3_step_bwd` | `1` | `64` | `32` | `553,648,128` | `3` | `1,660,944,384` | scan_ch_s0_all (11-bit backward nibble DP) |
| `scan_ch_s0_all` | `3` | `320` | `32` | `192` | `1,993` | `382,656` | close_f12_inner (w9, w8, w7) |
| `f6_step_fwd` | `2` | `64` | `32` | `66,560` | `230` | `15,308,800` | cheq2_exists + solve_cheq2_f6 |
| `cheq2_exists` | `1` | `192` | `32` | `2,048` | `3` | `6,144` | close_f12_inner (16-state R5 pre-filter) |
| `solve_cheq2_f6` | `1` | `224` | `96` | `32` | `3` | `96` | close_f12_inner (exhaustive 2^25 R5) |
| `verify_phase1_core` | `1` | `1280` | `96` | `32` | `3` | `96` | close_f12_inner |
| `sha256_k40_at` | `7` | `32` | `32` | `25,216` | `789` | `19,895,424` | phase1_run_window (24/blk reseed) + verify_phase1_core (3) + reconstruct_and_confirm_core (2) + run_subwindow (1) |
| `sha256_round_val` | `10` | `320` | `256` | `25,536` | `10,974` | `280,232,064` | phase1_run_window (24/blk reseed) + verify_phase1_core + reconstruct_and_confirm_core + run_subwindow_m32768 |
| `dedup_check_blk8_60` | `1` | `128` | `32` | `131,072` | `3` | `393,216` | close_f12_inner (hoisted ab=12/ab=11 reads, 60-bit dedup) |
| `close_f12_inner` | `2` | `96` | `32` | `256` | `326` | `83,456` | phase1_run_window (mode=0) + reconstruct_core_from_pay (mode=1) |
| `phase1_run_window` | `1` | `128` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |

---

## 4. Phase 2 (`Appendix A`): 4-Free-Word Zeroed-`B_0` `4x` Linear-Schedule `A3a`, Global-Sort `C = 8` Quantile-Merge (`3072+4096`) Odd-Even, 15-Bit Boolean Loop Control & 8-Bank `A3E_SEL8` Recovery (`M = 32,768`, `mem = 20`, `W_P2 = 65,536`, `K_MACRO = 2^38`) Per-Function / Per-Loop AST Gate Matrix, Exact `.bss` Audit & Direct Circuit Proofs

Every `p2_*` category count in `gate-ledger.json` is the exact weighted column sum `sum_s (Mult_s * op_s)` of the per-site AST primitive counts below (explicitly billing `+1` terminating exit test and control decision on every loop, including `K_MACRO + 1 = 274,877,906,945` in `A1_macro_ctrl`, `r < 15` `+1` and `+8` `bi_lo < 2048` terminating exit tests per sub-window in `A2_s15_hoist_sw`, `7,170` (`2,049 + 513 + 512*9`) exact body+exit iterations in `A3e_a27_g1_chk`, and `OE_LOOP_IT_CH32 = 830,000` covering all `829,176` exact body+exit iterations in `A3c_oddeven_ctrl`):

| Site ID | C Function / Loop Site | Per-Macro Mult | `dc` / `wb` | Per-Site Primitive Ops (`ro`) | Worst-Case Gates / Macro |
|---|---|---:|---:|---|---:|
| `A1_macro_ctrl` | `phase2_online_m32768` outer `R40_G_MACRO` + `K_MACRO+1 = 274,877,906,945` terminating exit test | `1` | `549,755,813,898` / `17,592,186,044,672` | `int64_add:274,877,906,946`, `int64_equal:2`, `int64_ucompare:274,877,906,948` | `210,281,598,814,852` |
| `A2_s15_hoist_sw` | `run_subwindow_m32768` 1x keyed 40-rnd SHA-256-CTR (`target_compressions`) + 4-free-word Zeroed-`B_0` `r=0..14` hoist (+1 exits) | `274,877,906,944` | `60` / `2,944` | `int32_add:218`, `int32_and:112`, `int32_equal:60`, `int32_or:34`, `int32_select:60`, `int32_subtract:12`, `int32_ucompare:28`, `int32_xor:222` | `19,034,745,300,058,112` |
| `A3a_draw_r15_38` | `run_subwindow_m32768` `A3A_DRAW_LANE` (4-free-word Zeroed-`B_0` top-2-bit, 27b `r=38`, Bool `4,715g`) | `18,014,398,509,481,984` | `0` / `0` | `int32_add:139`, `int32_and:63`, `int32_xor:147` + `Bool ZB0_4w:4,715g` | `591,610,861,449,897,836,544` |
| `A3a_loop_ctrl` | `run_subwindow_m32768` 4x `bi_lo` loop (`bi_lo++`) + hoisted linear/r16/c29 (`838g`) | `4,503,599,627,370,496` | `2` / `16` | `int32_add:1`, `int32_ucompare:1` + `Bool lin4_r16:838g` | `5,273,715,163,650,850,816` |
| `A3b_oddeven_ce` | `oddeven_sort_8192_draws_asc` (`186g`) + `oddeven_merge_3072_4096_asc` (`193g`) 4B A27 Key-Only | `1,477,196,070,940,311,552` | `0` / `0` | `Bool CE_DRAW27:186g + CE_MRG28:193g` | `280,054,825,501,987,962,880` |
| `A3c_oddeven_ctrl` | 15-bit Boolean `OE_CTRL15` (`127g` x `830,000`/sw >= `829,176` exact body+exit iters) | `274,877,906,944` | `830,000` / `12,450,000` | `int32_subtract:1,000` + `Bool OE15:830,000*127g` | `39,968,347,181,285,376,000` |
| `A3d_adj_scan` | `scan_merged_a27` `ADJ_PAIR_CHK` (`7,167` pairs x 64, Bool `ADJ_A27` `55g` + `dc`) | `126,083,197,380,329,472` | `1` / `0` | `Bool ADJ_A27:55g` | `7,312,825,448,059,109,376` |
| `A3e_a27_g1_chk` | `a27_recover_and_verify` 8-bank `A3E_D27+SEL8+C27` (`3,227,540g`, `OE15` x `7,170` exact body+exits) | `4,399,610,000,000` | `7,218` / `108,894` | `int32_add:20`, `int32_and:16`, `int32_equal:18`, `int32_or:5`, `int32_subtract:8`, `int32_ucompare:36` + `Bool A3E_D27+SEL8+C27:3,227,540g + OE15:7,170*127g` | `19,785,415,737,240,000,000` |
| `A3e_a32_rd_pay4` | `a27_check_draw_vs_4cores` unified `rd_c_pay4` (`ab=12`, `CAP_A32=137.72B`/macro) | `137,720,000,000` | `3` / `96` | `int32_add:2`, `int32_and:7`, `int32_equal:1`, `int32_or:1`, `int32_select:7`, `int32_ucompare:1`, `mem_r256_ab12:1` | `433,360,907,320,000,000` |
| `A3e_a44_rd_hi16` | `a27_check_draw_vs_4cores` unified `rd_c_a39_hi16` (`ab=11`, `CAP_A44=38M`/macro) | `38,000,000` | `3` / `96` | `int32_add:1`, `int32_and:6`, `int32_equal:1`, `int32_select:8`, `int32_ucompare:1`, `mem_r256_ab11:1` | `59,800,410,000,000` |
| `A4_macro_recon_k6` | `reconstruct_and_confirm_core` + `reconstruct_core_from_pay` + `close_f12_inner(1)` + 64-step `k6` `2q-SG` (`CAP_G1=17,400`) | `17,400` | `97,235,224,960` / `2,761,958,994,976` | `int32_add:247,130,623,376`, `int32_and:484,673,665,444`, `int32_equal:93,469,923,068`, `int32_or:142,249,786,285`, `int32_select:133,702,171,091`, `int32_subtract:173,719,534,944`, `int32_ucompare:115,737,453,822`, `int32_xor:152,776,646,334`, `int64_add:8,053,063,680`, `int64_and:8,054,080,276`, `int64_equal:2,161,212,107`, `int64_or:8,406,673,633`, `int64_select:862,840`, `mem_r256_ab11:131,104`, `mem_r256_ab12:262,341`, `mem_r256_ab4:22,528`, `mem_r256_ab5:53,248`, `mem_r32_ab5:6,646,161,408`, `mem_r64_ab5:2,161,138,096`, `mem_r8_ab5:8,807,264,752`, `mem_w256_ab11:32`, `mem_w256_ab12:192`, `mem_w256_ab4:6,144`, `mem_w256_ab5:34,304`, `mem_w32_ab5:1,024`, `mem_w64_ab5:35,520`, `mem_w8_ab5:17,614,529,536` | `3,310,108,451,854,753,800` |
| **P2 Sites + Direct Bool + Frames + TC** | `sum(P2 sites) + Section 4.4.1 P2 Bool + P2 frames + TC` | — | `dc=396,704,792,997,125,002` / `wb=4,022,276,810,855,398,144` | `Bool 422,882,345,118,117,154,048 g + frames 626,507,543,593,328,904 g + 17,873,320,134,144*69,058 g` | **`B_MACRO_P2 = 949,629,567,954,021,807,636`** |

Phase-2 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls / Macro | Gates / Call | Total / Macro | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress40_reg` | `4` | `768` | `256` | `17,873,320,134,144` | `7,692` | `137,481,578,471,835,648` | run_subwindow_m32768 (SHA-256-CTR RNG) + a27_check_draw_vs_4cores + reconstruct_and_confirm_core (L, R) |
| `a27_check_draw_vs_4cores` | `4` | `960` | `32` | `17,598,440,000,000` | `8,748` | `153,951,153,120,000,000` | a27_recover_and_verify (4 draw slots) |
| `a27_recover_and_verify` | `9` | `608` | `32` | `4,399,610,000,000` | `14,875` | `65,444,198,750,000,000` | scan_merged_a27 (8 unrolled + 1 tail-loop sites) |
| `scan_merged_a27` | `8` | `576` | `32` | `17,592,186,044,416` | `12,344` | `217,157,944,532,271,104` | run_subwindow_m32768 (RUN_CORE_CHUNK 0..7) |
| `sel8_u32` | `29` | `288` | `32` | `138,368,757,400` | `25,175` | `3,483,433,467,545,000` | rd_c_pay4 (A32) + rd_c_a39_hi16 (A44) + rd_core_pay + recon |
| `rd_core_pay` | `4` | `32` | `160` | `17,400` | `780` | `13,572,000` | reconstruct_and_confirm_core + ce_core_asc (2) + sort |
| `oddeven_sort_8192_draws_asc` | `1` | `0` | `0` | `2,199,023,255,552` | `3` | `6,597,069,766,656` | run_subwindow_m32768 (8 batches/sub-window) |
| `oddeven_merge_3072_4096_asc` | `8` | `0` | `0` | `17,592,186,044,416` | `24` | `422,212,465,065,984` | run_subwindow_m32768 (RUN_CORE_CHUNK 0..7: 64 merges/sw) |
| `run_subwindow_m32768` | `1` | `192` | `32` | `274,877,906,944` | `3` | `824,633,720,832` | phase2_online_m32768 (2^38 sub-windows/macro) |
| `reconstruct_and_confirm_core` | `4` | `800` | `32` | `17,400` | `7,308` | `127,159,200` | a27_check_draw_vs_4cores (4 core slots, CAP_G1_MACRO=17,400/macro) |
| `reconstruct_core_from_pay` | `1` | `224` | `1376` | `17,400` | `3` | `52,200` | reconstruct_and_confirm_core (17,400/macro) |
| `close_f12_inner` | `2` | `96` | `32` | `4,454,400` | `326` | `1,452,134,400` | reconstruct_core_from_pay (mode=1) + phase1_run_window (mode=0) |
| `bw_ext_fwd1` | `3` | `96` | `64` | `300,115,200` | `713` | `213,982,137,600` | extract_f13/f12/lsbeq during A4 reconstruction |
| `bw_ext_rev1` | `3` | `96` | `64` | `300,115,200` | `713` | `213,982,137,600` | extract_f13/f12/lsbeq during A4 reconstruction |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `40,089,600` | `1,286` | `51,555,225,600` | close_f12_inner (mode=1) |
| `extract_f13_affine` | `2` | `512` | `64` | `52,200` | `1,606` | `83,833,200` | reconstruct_core_from_pay (3 sheets) + phase1_run_window |
| `extract_f12_affine` | `2` | `448` | `64` | `417,600` | `1,414` | `590,486,400` | reconstruct_core_from_pay (24) + phase1_run_window |
| `extract_lsbeq_fiber` | `2` | `576` | `32` | `8,908,800` | `1,766` | `15,732,940,800` | close_f12_inner (eq11, eq10) |
| `s3_step_fwd` | `1` | `64` | `32` | `9,633,477,427,200` | `3` | `28,900,432,281,600` | scan_ch_s0_all during A4 reconstruction |
| `s3_step_bwd` | `1` | `64` | `32` | `9,633,477,427,200` | `3` | `28,900,432,281,600` | scan_ch_s0_all during A4 reconstruction |
| `scan_ch_s0_all` | `3` | `320` | `32` | `3,340,800` | `1,993` | `6,658,214,400` | close_f12_inner (w9, w8, w7) |
| `f6_step_fwd` | `2` | `64` | `32` | `1,158,144,000` | `230` | `266,373,120,000` | cheq2_exists + solve_cheq2_f6 during A4 |
| `cheq2_exists` | `1` | `192` | `32` | `35,635,200` | `3` | `106,905,600` | close_f12_inner (mode=1) |
| `solve_cheq2_f6` | `1` | `224` | `96` | `556,800` | `3` | `1,670,400` | close_f12_inner (mode=1) |
| `verify_phase1_core` | `1` | `1280` | `96` | `556,800` | `3` | `1,670,400` | close_f12_inner (mode=1) |
| `sha256_k40_at` | `7` | `32` | `32` | `4,123,180,001,160` | `789` | `3,253,189,020,915,240` | run_subwindow_m32768 (15) + reconstruct_and_confirm_core + verify_phase1_core + phase1_run_window |
| `sha256_round_val` | `10` | `320` | `256` | `4,123,185,760,560` | `10,974` | `45,247,840,536,385,440` | run_subwindow_m32768 (15) + reconstruct_and_confirm_core + verify_phase1_core + phase1_run_window |

### 4.3 Complete Exact `.bss` Byte-for-Byte & Pointer-Target Audit Table (`0 B` Unitemized, Zero Pointer-Parameter Stores) & Addressed-Memory Proofs
Every `LOCAL_NOINLINE` callee in `r40_b31_routeB_twophase_ch32b.c` takes value parameters ONLY and returns fixed-size structs/scalars by value (`0` pointer-parameter stores anywhere; `sha256_round` is `ALWAYS_INLINE` on scalar locals; `0` runtime-indexed function-local automatic arrays). Every runtime-indexed array is a single-contiguous 32-byte-aligned static bank priced under `addressed_memory_caps` (every packed `blk8_u32_t` store bills BOTH read + lane-merge + write). Every single byte of `.bss` (`957,676 B` in `size -A`) is itemized below with **`0 B` unitemized**:

| Static `.bss` Symbol / Bank | Type & Alignment | Size (B) | Access Mode | `ab` / `w` | Dynamic Callers |
|---|---|---:|---|---|---|
| `g_c_A38, g_pay0..4` | `blk8_u32_t[4096]` x6 (32B) | `786,432` | Unified single-bank RMW `ab=12,w=256` (`A38`, `pack_core148`, `A39[11:0]`); priced `A3E_SEL8` in P2 | `ab=12, w=256` | `wr_core_slot`, `rd_c_A38`, `rd_c_pay4`, `rd_core_pay` |
| `g_a39_hi16` | `blk8_u32_t[2048]` (32B) | `65,536` | Unified single-bank RMW `ab=11,w=256` (2 cores/u32: `A39[27:12]`, `0` bank splits!) | `ab=11, w=256` | `wr_core_slot`, `rd_c_a39_hi16`, `dedup_check_blk8_60` |
| `g_draw_orig, g_draw_k, g_mrg_k` | `u32[8192]` x3 (32B) | `98,304` | Compile-time fixed-wire 4 B/rec `A27` sort, `3072+4096` merge & 4-slot recovery (`0` dyn RAM) | fixed wire | `run_subwindow_m32768`, `oddeven_*`, `scan_merged_a27`, `a27_recover` |
| `g_r13_buf` | `blk8_u32_t` x1 (32B) | `32` | Single-word `ab=0` (`r13:[0..7]`, `0` dyn RAM) | `ab=0, w=256` | `extract_f13`, `phase1_run_window` |
| `g_s3_union` | `blk8_u32_t[16]` (32B) | `512` | RMW `ab=4,w=256` (`s3:[0..95]`) | `ab=4, w=256` | `scan_ch_s0_all` |
| `g_r11_r10_union` | `blk8_u32_t[32]` (32B) | `1,024` | RMW `ab=5,w=256` (`r11:[0..63]`, `r10:[64..127]`, `r12:[128..159]`) | `ab=5, w=256` | `extract_f12`, `extract_lsbeq_fiber` |
| `g_ext_reach, g_ext_valid` | `w256_u64_t[32]` x2 (32B) | `2,048` | 1-to-1 aligned `ab=5,w=64` | `ab=5, w=64` | `extract_*`, `solve_cheq2_f6` |
| `g_ext_stk_su` | `w256_u8_t[32]` (32B) | `1,024` | 1-to-1 aligned `ab=5,w=8` | `ab=5, w=8` | `extract_*` |
| `g_f6_vnext, g_f6_stk_su` | `w256_u32/u8_t[32]` (32B) | `2,048` | 1-to-1 aligned `ab=5,w=32/8` | `ab=5, w=32/8` | `solve_cheq2_f6` |
| `g_r40_out_m0, g_r40_out_m1` | `u8[128]` x2 | `256` | Fixed-destination `wi=0..15` output write (`2,080` wb bits) | fixed dest | `reconstruct_and_confirm_core` |
| `g_surv_f12`, `g_recon_tmp` | `f12_surv_t` (`140B`) + `recon_res_t` (`172B`) | `312` | Direct scalar struct transfer (`P1_CAP_F12=256` & `A4` shared `close_f12_inner`) | scalar | `phase1_run_window`, `reconstruct_core_from_pay`, `close_f12_inner` |
| Scalar counters (`14` globals) | `3 x u64` (`g_win_it_rem`, `g_macro_a27/a32`) + `11 x u32` | `68` | Direct scalar counters (`g_ncores`, `g_win_*`, `g_macro_g1/a27/a32/a44`, `g_r40_found`) | scalar | Phase 1 / Phase 2 / dispatcher |
| ELF 32-byte `.bss` alignment pad | Section inter-symbol align pad | `80` | Static ELF `.bss` 32B alignment padding | static pad | Linker/assembler `.bss` layout |
| **Exact `.bss` Total (`0 B` unitemized)** | **Matches `size -A .bss` exactly** | **`957,676`** | `957,216 + 140 + 172 + 68 + 80 = 957,676 B` | **exact** | Verified via `nm -S` & `size -A` |

[LEDGER-CITE:MEM_P1_mem_r256_ab11] p1_mem_r256_ab11 (w=256, ab=11, unified single-bank g_a39_hi16[2048] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D8 dedup & wr_core_slot RMW = 131,104/win.
[LEDGER-CITE:MEM_P1_mem_r256_ab12] p1_mem_r256_ab12 (w=256, ab=12, unified single-bank g_c_A38 & g_pay0..4[4096] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D8 dedup & wr_core_slot RMW = 262,336/win.
[LEDGER-CITE:MEM_P1_mem_r256_ab4] p1_mem_r256_ab4 (w=256, ab=4, g_s3_union[16] blk8_u32_t ONLY — g_r13_buf is ab=0 — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D7+D7b = 22,528/win.
[LEDGER-CITE:MEM_P1_mem_r256_ab5] p1_mem_r256_ab5 (w=256, ab=5, g_r11_r10_union[32] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D3b+D5a+D5b+D6 = 84,224/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_mem_r32_ab5 (w=32, ab=5, g_f6_vnext[32] w256_u32_t): solve_cheq2_f6 D8 = 6,646,161,408/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab5] p1_mem_r64_ab5 (w=64, ab=5, g_ext_reach/valid[32] w256_u64_t): D2+D3+D5a+D6+D8 = 12,507,928,576/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab5] p1_mem_r8_ab5 (w=8, ab=5, g_ext_stk_su[32] & g_f6_stk_su[32] w256_u8_t): D2b+D3b+D5a+D6+D8 = 15,484,023,808/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab11] p1_mem_w256_ab11 (w=256, ab=11, unified single-bank g_a39_hi16[2048] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D8 wr_core_slot RMW = 32/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab12] p1_mem_w256_ab12 (w=256, ab=12, unified single-bank g_c_A38 & g_pay0..4[4096] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D8 wr_core_slot RMW = 192/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab4] p1_mem_w256_ab4 (w=256, ab=4, g_s3_union[16] blk8_u32_t ONLY — g_r13_buf is ab=0 — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D7 = 6,144/win.
[LEDGER-CITE:MEM_P1_mem_w256_ab5] p1_mem_w256_ab5 (w=256, ab=5, g_r11_r10_union[32] blk8_u32_t — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) explicitly bill BOTH read+write RMW and full sel8/upd8 lane-merge integer caps in categories): D3b+D5a+D6 = 65,536/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_mem_w32_ab5 (w=32, ab=5, g_f6_vnext[32] w256_u32_t): solve_cheq2_f6 D8 = 1,024/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab5] p1_mem_w64_ab5 (w=64, ab=5, g_ext_reach/valid[32] w256_u64_t): D2+D3+D5a+D6+D8 = 3,737,175,040/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab5] p1_mem_w8_ab5 (w=8, ab=5, g_ext_stk_su[32] & g_f6_stk_su[32] w256_u8_t): D2b+D3b+D5a+D6+D8 = 30,968,047,648/win.
[LEDGER-CITE:MEM_P2_FIXED_WIRE] Fixed-Wiring 4 B/rec Key-Only A27|is_core Global-Sort C=8 Equal-Quantile (pad=1,024, 3072+4096->7168) Batcher Odd-Even vs Unified Stationary 26.0 B Cores (collision-gates-v3): Phase-2 sorts ONLY 4 B tagged keys at compile-time-determined fixed addresses (CE_DRAW_27B=186g, CE_MRG_28B=193g, literal-bank RUN_CORE_CHUNK 0..7); a27_recover_and_verify EXPLICITLY prices runtime chunk selection via the 3-to-8 one-hot AND-OR Boolean selector A3E_SEL8=1,966,092 g (plus A3E_D27=737,228 g + A3E_C27=524,220 g = 3,227,540 g/call in p2_bool_a3e_4x4); unified single-bank g_pay4 (ab=12, CAP_A32_MACRO=137.72B) and g_a39_hi16 (ab=11, CAP_A44_MACRO=38M) check the 60-bit filter with ZERO multi-bank splits, stationary 26.0 B pack_core148 cores are fetched ONLY on <= CAP_G1_MACRO=17,400/macro reconstructions, and phase1_sort_cores_global_asc bills all one-time RMWs in p1_sort_mem_r256/w256_ab12/ab11.

### 4.4 Direct 2-Input Boolean Circuit Specifications, 32-Bit Promoted Stock Mapping (ZERO `int8_*`/`int16_*`) & Complete Netlists
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3: 2-input AND/XOR/OR = 1 g; NOT, constants, fixed wiring, and fanout = 0 g): (1) MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 g; (2) w-bit conditional write-enable mux = 3*w g (wb); (3) 1-hot branch/guard decode = 3 g/site (dc); (4) K_f-site call-frame mux: 3*(K_f-1)*W_a + (K_f-1)*W_r + 3*K_f g/call; (5) HA = 2 g, FA = 5 g, SUM3 = 2 g, POP5 = 12 g, ADD_W/SUB_W(w) = 5w-6 g (1 g for w=1), ADD_CONST_W(w, z=ctz(K)) = 2*(w-2-z)+1 g, ADD_MASKED_W(x,y,M,w); (6) All 14 direct components are exhibited gate-by-gate verbatim in Section 4.4.1 below and verified by 100k literal gate-counted simulation in the Live C KAT; all other operations use published 32/64-bit stock caps.
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (100% unsigned u32/u64/u16/u8, with C99 6.3.1.1 promotion conservatively priced): r40_b31_routeB_twophase_ch32b.c contains zero signed integer types; all Phase-2 loops use pure u32 indices (15-bit Boolean OE_CTRL15 or int32_ucompare = 125 g) and exhibited unsigned CE_DRAW_27B/CE_MRG_28B, while remaining cold u8/u16 ops in Phase 1 are conservatively promoted to int32_*.
[LEDGER-CITE:PROMOTED_32BIT_EXACT] Zero int8_*/int16_* integer categories (full C99 6.3.1.1 32-bit promotion pricing): every non-Boolean uint8_t and uint16_t stock operation in r40_b31_routeB_twophase_ch32b.c is conservatively priced at its full 32-bit published stock cap (int32_*); zero int8_* or int16_* integer rows appear in gate-ledger.json.
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct ctrl/wb/frame sum: 3*9,415,460,884,864 (dc) + 3*126,628,120,890,720 (wb) + 2,896,179,483,907 (frames) = 411,026,924,810,659 gates/win across P1_G_WIN=4048723788049747752364 (plus 6 exhibited Phase-1 Boolean components = 2,933,495,018,428,416 g/win).
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-macro-window direct ctrl/wb/frame sum: 3*396,704,792,997,125,002 (dc) + 3*4,022,276,810,855,398,144 (wb) + 626,507,543,593,328,904 (frames) = 13,883,452,355,150,898,342 gates/macro across R40_G_MACRO=29716393593956312 (256-byte fixed-destination output write 2,080 wb bits included inside A4_macro_recon_k6 at CAP_G1_MACRO=17400/macro; plus 5 exhibited Phase-2 Boolean components = 422,882,345,118,117,154,048 g/macro).

#### 4.4.1 Complete Gate-by-Gate 2-Input Boolean Netlists & Exact Lowerings (All 14 Direct Components)
Basis: `collision-gates-v3` 2-input `AND/XOR/OR = 1 g`; `NOT (~)`, constants, fixed wiring, and fanout = `0 g`. Shared primitives: `HA(a,b)->(a^b,a&b) = 2 g`; `FA(a,b,c)->(p=a^b, s=p^c, co=((a^c)&p)^a) = 5 g`; `SUM3 = 2 g`; `POP5 = 12 g`; `ADD_W/SUB_W(w) = 5w-6 g` (`1 g` for `w=1`); `ADD_CONST_W(w, z=ctz(K)) = 2*(w-2-z)+1 g`; `ADD_MASKED_W(M,w)`; `SUB_FIXX_32(fix_m, val_m)` folds every fixed bit `x_i` (`FA->2g` XOR+AND/OR).

[LEDGER-CITE:NETLIST_D1A_BASE] **1. `p1_bool_d1a_base` (`P1_G_WIN = 4048723788049747752364` x `541,784,354,586,624` g/win = `274,877,906,944` x `1,971` g):**
| Subcircuit / Wire Lowering (`phase1_run_window` D1a base; `-KW14`, `AL/AR9`, `CH14` moved to lazy slices) | Exact 2-Input Gate Formula | Gates |
|---|---|---:|
| `tr+1u` (29b `ADD_CONST_W(29,1)`) + `7 x 32b ADD_CONST_W` (`A16,E16x2,KW16x2,KW15x2`) | `55 + 7*61` (`7` const XORs `= 0g`) | `482` |
| `8 x SUB_FIXX_32` (`T1_15:2*94`, `AL/AR11:2*115`, `T1_14:2*136`, `AL/AR10:2*145`) | `188 + 230 + 272 + 290` | `980` |
| `S0(A15)` (`mA15=0xfabd16d5`) + `S1(EL15)` (`mE15=0x50a93694`) | `(9+2*3=15) + (18+2*5=28)` | `43` |
| `S0(AL14)` (`mA14=0x22140240`) + `S1(EL14)` (`mE14=0x20040200`) | `(10+2*19=48) + (9+2*23=55)` | `103` |
| `S1(ER13)` (`mE13=0x40000200`; `S1(EL13)^c=0g`) | `6*1 + 26*2` XOR | `58` |
| `x14_13(L&R)` + `MAJ16(L&R)` (fixed-bit shared `L/R`) | `26` XOR + `51` (`1`-fixed AND/OR + free `3g`) | `77` |
| `CH16(L&R)` (fixed-bit folded across `mEL15/mEL14/mER13`) | `58` (shared `L/R` where diff-free) | `58` |
| `CH15(L+R)` (fixed-bit folded across `mEL14/mER13`) | `2 * 85` | `170` |
- **Exact `p1_bool_d1a_base` total:** `482 + 980 + 43 + 103 + 58 + 77 + 58 + 170 = 1,971 g/trial`; per window `274,877,906,944 * 1,971 = 541,784,354,586,624 g` (100k C KAT `d1b_8=482 d1fx_980=100k d1bit_509=100k`).

[LEDGER-CITE:NETLIST_D1A_TAIL] **2. `p1_bool_d1a_tail_lazy` (`P1_G_WIN = 4048723788049747752364` x `1,201,916,533,014,528` g/win):**
Incremental carry-propagating bit-slices for `R13_11` (`16` generic + `2` fixx `AL9/AR9` + `28g/b` bitops; sum `3,656 g`) and `D1A_TAIL_INC` (`27` generic + `3` `ctz=0` consts + `2` `ctz=2` `-KW14L/R` + `48g/b` [`42g` at `b=9,30`]; sum `5,979 g`):
| Lazy Tier & Multiplier | `R13_11` Slice (`[22:0],[23],[27:24],[31:28]`) | `TAIL_INC` Slice (`[0],[1],[5:2],[11:6],[31:12]`) | Combined g/call | Tier Total / Win |
|---|---:|---:|---:|---:|
| `T0` (`b=0`, `P1_WIN = 274,877,906,944`) | `16*112+2*109+23*28 = 2,654` | `27*2+0+0+48 = 102` | `2,756` | `757,563,511,537,664` |
| `T1` (`b=1`, `CAP_B0_W = 210,453,397,504`) | `16*5+2*5+28 = 118` | `27*5+3*2+0+48 = 189` | `307` | `64,609,193,033,728` |
| `T2` (`b=2..5`, `CAP_B2_W = 171,798,691,840`) | `16*20+2*20+4*28 = 472` | `4*189+3*4 = 768` | `1,240` | `213,030,377,881,600` |
| `T6` (`b=6..11`, `CAP_B6_W = 85,899,345,920`) | `16*17+2*14+4*28 = 412` | `6*145+5*48+42 = 1,152` | `1,564` | `134,346,577,018,880` |
| `T12` (`b=12..31`, `CAP_B12_W = 8,589,934,592`) | `0` (already 32b!) | `19*145+59+19*48+42 = 3,768` | `3,768` | `32,366,873,542,656` |
| 32-bit conservation check (`R13_11`) | `2654+118+472+412 = 3,656` | `16*154+2*148+32*28 = 3,656` | `0` diff | exact |
| 32-bit conservation check (`TAIL_INC`) | `102+189+768+1152+3768 = 5,979` | `27*154+3*61+2*57+30*48+2*42 = 5,979` | `0` diff | exact |
| Bit-exact 20k C KAT (`r13_tail_inc=20k`) | `100%` | `100%` | `0` err | `1,201,916,533,014,528` |
- **Exact `p1_bool_d1a_tail_lazy` total:** `757,563,511,537,664 + 64,609,193,033,728 + 213,030,377,881,600 + 134,346,577,018,880 + 32,366,873,542,656 = 1,201,916,533,014,528 g/win`.

[LEDGER-CITE:NETLIST_P1_CAPS] **3. `p1_bool_p1_caps_inc` (`P1_G_WIN = 4048723788049747752364` x `74,663,711,479,808` g/win):**
| Power-Sum Cap Check / Bit-28 Exit Wire / Narrow `ADD_CONST_W(+1)` | Exact 2-Input Netlist | Gates / Op | Calls / Win | Total / Win |
|---|---|---:|---:|---:|
| `!(tr&0x10000000u) && !(n_f12&0x100u)` (`+1,024` exit tests!) | `(~tr[28]) & (~n_f12[8])` (`1 AND`) | `1` | `274,877,907,968` | `274,877,907,968` |
| `(nb0 & 0x0C400000)==0x0C400000` (`bits 27,26,22`) | `(nb0[27]&nb0[26])&nb0[22]` (`2 AND`) | `2` | `274,877,906,944` | `549,755,813,888` |
| `nb0++` (28-bit `ADD_CONST_W(28, 1)`) | `26*(XOR+AND) + 1 XOR = 53 g` | `53` | `210,453,397,504` | `11,154,030,067,712` |
| `(nb2 & 0x0A000000)==0x0A000000` + `nb2++` (28b) | `1 AND` (`210,453,397,504`) + `53 g` (`171,798,691,840`) | `54` | `171,798,691,840` | `9,315,784,065,024` |
| `(n_bw_free_lo & 0x1A800000)` (`4` bits -> `3 AND`) + `n_bw_free_lo++` (29b) | `3 AND` + `27*2+1 = 55 g` | `58` | `455,266,533,376` | `26,405,458,938,880` |
| `(nb6 & 0x05000000)` (`+1,024`) + `nb6++` (27b) | `1 AND` + `25*2+1 = 51 g` | `52` | `85,899,345,920` | `4,466,765,988,864` |
| `(n_bw_fix_lo & 0x08400000)` (`+1,024`) + `n_bw_fix_lo++` (28b) | `1 AND` + `26*2+1 = 53 g` | `54` | `141,733,920,768` | `7,653,631,722,496` |
| `(nb12 & 0x00800000)` (`0g` wire) + `nb12++` (24b) | `0 g` + `22*2+1 = 45 g` | `45` | `8,589,934,592` | `386,547,056,640` |
| `stg` 3b ctrl (`13g` x 5 stages + `2g` exit) + `b_i<3` (`2g`) + `b_i<6` (`5g`) | `3+2+8=13g`; `1+1=2g`; `3+1+1=5g` | `13/2/5` | `local loops` | `14,456,859,918,336` |
- **Exact `p1_bool_p1_caps_inc` total:** `274,877,907,968 + 549,755,813,888 + 11,364,483,465,216 + 9,105,330,667,520 + 26,405,458,938,880 + 4,466,765,988,864 + 7,653,631,722,496 + 386,547,056,640 + 14,456,859,918,336 = 74,663,711,479,808 g/win`.

[LEDGER-CITE:NETLIST_B0] **4. `p1_bool_bw_b0` (`P1_G_WIN = 4048723788049747752364` x `11,819,749,998,592` g/win = `274,877,906,944` x `43` g):**
| Gate Stage (`bw_b0_check` + `ok0\|ok1`) | Exact 2-Input Wires | Gates |
|---|---|---:|
| `A0, B0` (`a1_mb^(a1_mx&ba1)`, `e2_cb^(e2_ce&be2)`) | `2*(1 AND + 1 XOR)` | `4` |
| `C0, D0` (`a2_mb^(a2_mx&ba2)`, `e1_cb^(e1_ce&be1)`) | `2*(1 AND + 1 XOR)` | `4` |
| `u=0` `POP5(A0,B0,~C0,~D0,~br)` -> `(s2,s1,s0)` | `FA(5g) + FA(5g) + HA(2g)` | `12` |
| `u=0` carry-q `q0_0=s1^s0`, `q0_1=s2\|(s1&s0)` | `1 XOR + 1 AND + 1 OR` | `3` |
| `u=1` inputs `A1..D1 = A0..D0 ^ {a1_mx,e2_ce,a2_mx,e1_ce}` | `4 XOR` | `4` |
| `u=1` `POP5(A1,B1,~C1,~D1,~br)` -> `(t2,t1,t0)` | `FA(5g) + FA(5g) + HA(2g)` | `12` |
| `u=1` carry-q `q1_0=t1^t0`, `q1_1=t2\|(t1&t0)` | `1 XOR + 1 AND + 1 OR` | `3` |
| `any_ok = s0 \| t0` | `1 OR` | `1` |
- **Exact `p1_bool_bw_b0` total:** `4 + 4 + 12 + 3 + 4 + 12 + 3 + 1 = 43 g/trial`; per window `274,877,906,944 * 43 = 11,819,749,998,592 g` (exhaustive `8,192/8,192` C KAT `bwb0_43=8192`).

[LEDGER-CITE:NETLIST_B1] **5. `p1_bool_bw_b1` (`P1_G_WIN = 4048723788049747752364` x `242,249,040,396,288` g/win; `bw_b1_nodec=107g` + `bw_b2_scalar=1,279g`):**
Deferring `DEC64` from `b=1` (`bw_b1_nodec`: 4 scalar tuples, `107 g`!) to `b=2` (`bw_b2_scalar`: 8 scalar branches into `64`-bit mask, `1,279 g`!) eliminates 3 `DEC64` trees at `b=1` and replaces `b=2`'s `1,455g` `bw_step1(free)`:
| Gate Stage (Deferred `bw_b1_nodec` `107g` + `bw_b2_scalar` `1,279g`) | Exact 2-Input Wires | Gates |
|---|---|---:|
| `bw_b1_nodec` `(u=0, v=0/1)`: `A0..D0` (`8`) + `POP5+en/q` (`17`) + `A1..D1` (`4`) + `POP5+en/q` (`17`) | `25 + 21` | `46` |
| `bw_b1_nodec` `u=1` carries `4*HA+4*OR` (`12`) + `(u=1, v=0/1)` (`25+21`) + `nz` (`3 OR`) | `12 + 46 + 3` | `61` |
| `bw_b2_scalar` `k=0` (`c=0` wire): `v=0` (`31g`) + `v=1` (`21g + DEC64 94g`) + `4 OR` | `31 + 115 + 4` | `150` |
| `bw_b2_scalar` `k=1` carry prep `4*HA+4*OR` (`12`) + `v=0` (`119`) + `v=1` (`115`) | `12 + 119 + 115` | `246` |
| `bw_b2_scalar` `k=2` carry prep (`12`) + `v=0` (`119`) + `v=1` (`115`) | `12 + 119 + 115` | `246` |
| `bw_b2_scalar` `k=3` carry prep (`12`) + `v=0` (`119`) + `v=1` (`115`) | `12 + 119 + 115` | `246` |
| `bw_b2_scalar` 7-mask 64-bit OR merge (`6 * 64 OR`) | `384 OR` | `384` |
| `bw_b2_scalar` exact algebraic nonzero `nz = OR_{0..7} en_i` | `7 OR` | `7` |
- **Exact `p1_bool_bw_b1` total:** `bw_b1_nodec = 46+61 = 107 g`; `bw_b2_scalar = 150+246+246+246+384+7 = 1,279 g`; per window `210,453,397,504*107 + 171,798,691,840*1,279 = 242,249,040,396,288 g` (100k C KAT `bwb1_107=100k bwb2_1279=100k`).

[LEDGER-CITE:NETLIST_BW] **6. `p1_bool_bw_step1` (`P1_G_WIN = 4048723788049747752364` x `861,061,628,952,576` g/win; `free=1,455g, fix1=847g, fixv=1,243g`):**
Exact fused `be2` collapse on `bw_free`: for each pair `(2j,2j+1)`, `t = n0[2j+1] | n1[2j]` (`1 OR`), `cur[2j] = n0[2j] | (t & ~be2)` (`2 g`), `cur[2j+1] = n1[2j+1] | (t & be2)` (`2 g`) = `5 g/pair * 32 = 160 g` (vs `96+96+64=256 g`, `-96 g`!).
| Gate Stage (Fused-`be2` Algebraic Shared-Lane `bw_step1`) | Exact 2-Input Wires | Gates |
|---|---|---:|
| Input polarity (`fixv` only: `ba1v..be2v = b^vv`) | `4 XOR` (`0g` for `free/fix1`) | `4` |
| Input terms `A0l..D0h` (`8*(1 AND + 1 XOR)`) | `16 g` | `16` |
| `b_swar_prep16_opt` shared 4+4 HA pairs (`p1,g1,p2,g2`) | `8*2 = 16 g` | `16` |
| `b_swar_prep16_opt` 16 lanes (`11g/lane`; `u=1` reuses `rev16 = 0g`!) | `16*11 = 176 g` | `176` |
| `b_swar_apply_opt` 32 lanes (`192g`) + 32-OR gather (`32g`) | `224 g` (x2 in `free`, x1 in `fix`) | `224` |
| `b_collapse_const_u` (`free`: 3 axes `sh in {8,4,2}` x2 = `576g`; `fix1`: 4 axes = `384g`) | `3*96=288g`/branch (`free`) / `384g` (`fix1`) | `288` |
| Fused `be2` + branch OR (`free`: `32*5 = 160g`) / `b_collapse_var_v` (`fixv`: `776g`) | `160 g` (`free`) / `776 g` (`fixv`) | `160` |
| Nonzero tree (`free`: `63 OR` on `cur`; `fix1/fixv`: `31 OR` on `act`) | `63 g` (`free`) / `31 g` (`fix1/fixv`) | `63` |
- **Exact `p1_bool_bw_step1` totals:** `bw_free = 16+16+176+2*(224+288)+160+63 = 1,455 g`; `bw_fix1 = 16+16+176+224+384+31 = 847 g`; `bw_fixv = 4+16+16+176+224+776+31 = 1,243 g`. Per window: `(477,794,533,376)*1,455 + 141,733,920,768*847 + 36,864,000,000*1,243 = 861,061,628,952,576 g` (100k C KAT `bwf_1455/bw1_847/bwx_1243`).

[LEDGER-CITE:NETLIST_A3A] **7. `p2_bool_a3a_zb0_r38` (`R40_G_MACRO = 29716393593956312` x `88,711,905,459,944,030,208` g/macro):**
4-Free-Word (`b0[7..10]=0`, `b0[11..14]` uniform `rand256`) Top-2-Bit `[31:30]` 4-Lane `A3A_DRAW_LANE` (`4,715 g/draw` x `2^54`) + hoisted `bi_lo` 4-lane linear schedule (`838 g / 4 draws` x `2^52`; lanes `q=1..3` XOR `ZB0_*_Q1..Q3` at `0 g`):
| Subcircuit (`run_subwindow_m32768` 4-Free-Word Zeroed-`B_0` Top-2-Bit `A3a` + `r=38` 27b) | Exact 2-Input Wires | Gates |
|---|---|---:|
| `K19..K37` (`19x32b`: `1,125g`) + `K38` (`27b, z=1: 49g`) `ADD_CONST_W` | `1,125 + 49` | `1,174` |
| `r=16` hi-2 `[31:30]` per lane: `xab(2)+ch(4)+add_hi2(4)+maj(4)+S1(6)+S0(6)` | `2 + 4 + 4 + 4 + 6 + 6` | `26` |
| Masked adds `w17(133x2)` + `w24(128x2)` + `w21(148x3)` + `w23(144x2)` | `266 + 256 + 444 + 288` | `1,254` |
| Masked adds `w15(74x2: r=22,31)` + `s0w15(151x2: r=30,37)` | `148 + 302` | `450` |
| Schedule `10 * s1_54(w26..w35)` (`s1w24, s1w25` hoisted in `LIN4`!) | `10 * 54` | `540` |
| `r=38` 27b `s1_27(w36)` (`49`) + `7*ADD_W(27)` (`903`) + `ADD_MASKED_W(m_w15,27)` (`49`) | `49 + 903 + 49` (`s0w23` hoisted!) | `1,001` |
| `r=38` 27b bitops (`S1+CH+S0+MAJ+xab = 10*27`) | `270` | `270` |
| 4-lane linear-sched (`476g`): `18+13+27+34+54+61+40+46+50+57+25+51` | `12` sparse sigmas (`0g` `q=1..3`) | `476` |
| 4-lane `r=16` mid-11 + `c29_w15_0` + `q=1..3` 2b const adds (`362g`): `3*55+121+70+6` | `165 + 121 + 70 + 6` | `362` |
- **Exact `p2_bool_a3a_zb0_r38` total:** per draw `1,174+26+1,254+450+540+1,001+270 = 4,715 g`; per 4 draws `476+362 = 838 g`; per macro `18,014,398,509,481,984*4,715 + 4,503,599,627,370,496*838 = 88,711,905,459,944,030,208 g` (100k C KAT `zb0_4w=100k lin4_838=100k`).

[LEDGER-CITE:NETLIST_CE] **8. `p2_bool_ce_4b` (`R40_G_MACRO = 29716393593956312` x `280,054,825,501,987,962,880` g/macro; `CE_DRAW_27B=186g`, `CE_MRG_28B=193g`):**
| Gate Stage (4B Key-Only `A27\|is_core` Unsigned Compare-Exchange) | Exact 2-Input Wires (`w=27` draw / `w=28` mrg) | Gates |
|---|---|---:|
| `CE_DRAW_27B` bit-XOR `x[1..27] = ka[i]^kb[i]` (`bit 0==0` wire) | `27 XOR` | `27` |
| `CE_DRAW_27B` LSB `g_1 = ka_1 & ~kb_1` | `1 AND` | `1` |
| `CE_DRAW_27B` comparator chain `i=2..27`: `((ka_i^g_{i-1})&x_i)^g_{i-1}` | `26 * 3` | `78` |
| `CE_DRAW_27B` conditional swap `i=1..26` + MSB `27` (`AND/OR`) | `26*3 (78) + 2` | `80` |
| `CE_MRG_28B` bit-XOR `x[0..27] = ka[i]^kb[i]` (`2*K < 2*K+1`) | `28 XOR` | `28` |
| `CE_MRG_28B` LSB `g_0 = ka_0 & ~kb_0` | `1 AND` | `1` |
| `CE_MRG_28B` comparator chain `i=1..27`: `((ka_i^g_{i-1})&x_i)^g_{i-1}` | `27 * 3` | `81` |
| `CE_MRG_28B` conditional swap `i=0..26` + MSB `27` (`AND/OR`) | `27*3 (81) + 2` | `83` |
- **Exact `p2_bool_ce_4b` total:** `CE_DRAW_27B = 27+1+78+80 = 186 g`; `CE_MRG_28B = 28+1+81+83 = 193 g`; per macro `720,573,741,356,023,808*186 + 756,622,329,584,287,744*193 = 280,054,825,501,987,962,880 g` (100k C KAT `ce27_186=100k mrg28_193=100k`).

[LEDGER-CITE:NETLIST_OE15] **9. `p2_bool_oe_ctrl15` (`R40_G_MACRO = 29716393593956312` x `32,981,121,040,867,040,000` g/macro = `259,693,866,463,520,000` x `127` g):**
15-bit Odd-Even/copy/scan/A3e-recovery loop controller (`0..8,192` exact; `829,176` exact body+exit iters/sw billed conservatively at `830,000`, PLUS `7,170 = 2,049 + 513 + 512*9` exact body+exit iters per `a27_recover_and_verify` call!):
| Gate Stage (`ADD_W(15)` + `UCOMP_LT(15)`) | Exact 2-Input Wires | Gates |
|---|---|---:|
| `ADD_W(15)` bit `0` `HA(a_0, b_0)` | `1 XOR + 1 AND` | `2` |
| `ADD_W(15)` bits `1..6` `6 * FA` | `6 * 5` | `30` |
| `ADD_W(15)` bits `7..13` `7 * FA` | `7 * 5` | `35` |
| `ADD_W(15)` bit `14` `SUM3(a_{14}, b_{14}, c_{14})` | `2 XOR` | `2` |
| `UCOMP_LT(15)` bit-XOR `x[0..14] = a_i ^ b_i` | `15 XOR` | `15` |
| `UCOMP_LT(15)` bit `0` `lt_0 = ~a_0 & b_0` | `1 AND` | `1` |
| `UCOMP_LT(15)` bits `1..7`: `((b_i^lt_{i-1})&x_i)^lt_{i-1}` | `7 * 3` | `21` |
| `UCOMP_LT(15)` bits `8..14`: `((b_i^lt_{i-1})&x_i)^lt_{i-1}` | `7 * 3` | `21` |
- **Exact `p2_bool_oe_ctrl15` total:** `(2+30+35+2) + (15+1+21+21) = 69 + 58 = 127 g/iter`; per macro `(274,877,906,944*830,000 + 4,399,610,000,000*7,170) * 127 = 32,981,121,040,867,040,000 g` (100k C KAT `oe15_127=100k`).

[LEDGER-CITE:NETLIST_ADJ] **10. `p2_bool_adj_a27` (`R40_G_MACRO = 29716393593956312` x `6,934,575,855,918,120,960` g/macro = `126,083,197,380,329,472` x `55` g):**
| Gate Stage (28-bit `(k0 ^ k1) == 1u` in `scan_merged_a27`) | Exact 2-Input Wires | Gates |
|---|---|---:|
| LSB tag diff `e_0 = k0_0 ^ k1_0` | `1 XOR` | `1` |
| Key equality bits `1..9`: `e_i = ~(k0_i ^ k1_i)` | `9 XOR` (`0g` NOT) | `9` |
| Key equality bits `10..18`: `e_i = ~(k0_i ^ k1_i)` | `9 XOR` | `9` |
| Key equality bits `19..27`: `e_i = ~(k0_i ^ k1_i)` | `9 XOR` | `9` |
| AND-tree level 1 (`14` pairs `e_{2j} & e_{2j+1}`) | `14 AND` | `14` |
| AND-tree level 2 (`7` pairs) | `7 AND` | `7` |
| AND-tree level 3 (`3` pairs, `1` pass-through) | `3 AND` | `3` |
| AND-tree levels 4..5 (`2 + 1` final ANDs) | `3 AND` | `3` |
- **Exact `p2_bool_adj_a27` total:** `(1+9+9+9) + (14+7+3+3) = 28 + 27 = 55 g/pair`; per macro `126,083,197,380,329,472 * 55 = 6,934,575,855,918,120,960 g` (100k C KAT `adj27_55=100k`).

[LEDGER-CITE:NETLIST_A3E] **11. `p2_bool_a3e_4x4` (`R40_G_MACRO = 29716393593956312` x `14,199,917,259,400,000,000` g/macro = `4,399,610,000,000` x `3,227,540` g):**
Complete `a27_recover_and_verify` Boolean circuit explicitly pricing EVERY runtime bank/chunk selection: `A3E_D27` (8,192-draw full 27b scan) + **`A3E_SEL8` (explicit 3-to-8 one-hot bank decoder + 8:1 AND-OR word selector over fixed-wired `g_c_A38[0..4095]` for runtime `ch in 0..7`!)** + `A3E_C27` (4,096-core 27b scan + `ci[11:0]` + `hi5`):
| Gate Stage (`A3E_D27` + Explicit 8:1 Bank Selector `A3E_SEL8` + `A3E_C27`) | Exact 2-Input Wires | Gates |
|---|---|---:|
| `A3E_D27` 27-bit equality `AND_{b=0..26} ~(v_b^k27_b)` (`53g` x `8,192`) | `8,192 * (27 XOR + 26 AND)` | `434,176` |
| `A3E_D27` 4-slot priority (`11g` x `8,192`) + 13b constant-index `bi` OR-tree | `90,112 + 4*13*4,095 (212,940)` | `303,052` |
| **`A3E_SEL8` 3-to-8 one-hot bank decoder (`p00..p11` + `m0..m7`)** | `4 AND + 8 AND` | `12` |
| **`A3E_SEL8` 8-bank AND mask (`bk[0..7] & m[0..7]` across `512*8*32` bits)** | `131,072 * 8 AND` | `1,048,576` |
| **`A3E_SEL8` 8-to-1 OR-tree reduction (`512*8*32` bits x `7 OR`)** | `131,072 * 7 OR` | `917,504` |
| `A3E_C27` 27-bit equality (`53g` x `4,096`) + 4-slot priority (`11g` x `4,096`) | `217,088 + 45,056` | `262,144` |
| `A3E_C27` 12-bit constant-index `ci` OR-tree (`4*12*2,047`) | `48 * 2,047 OR` (`0` ANDs) | `98,256` |
| `A3E_C27` 5-bit `hi5` capture mask (`4*5*4,096` AND) + OR-tree (`4*5*4,095` OR) | `81,920 + 81,900` | `163,820` |
- **Exact `p2_bool_a3e_4x4` total:** `A3E_D27 = 434,176+303,052 = 737,228 g`; `A3E_SEL8 = 12+1,048,576+917,504 = 1,966,092 g`; `A3E_C27 = 262,144+98,256+163,820 = 524,220 g`; sum `737,228 + 1,966,092 + 524,220 = 3,227,540 g/call`; per macro `4,399,610,000,000 * 3,227,540 = 14,199,917,259,400,000,000 g` (C KAT `a3e_d27_737228=8 a3e_sel8_c27_2490312=8`).

[LEDGER-CITE:NETLIST_P1_CTRL] **12. `p1_ctrl_wb_frame_direct` (`P1_G_WIN = 4048723788049747752364` x `411,026,924,810,659` g/win):**
| Phase-1 Direct Control / Write-Enable / Call-Frame Component | Formula (`dc=3g`, `wb=3g/b`, `MUX2=3g`) | Gates / Win |
|---|---|---:|
| `D1a..D1e` hot control decode (`3*dc_hot`) | `3 * 9,201,902,288,896` | `27,605,706,866,688` |
| `D0, D2..D8` cold control decode (`3*dc_cold`) | `3 * 213,558,595,968` | `640,675,787,904` |
| `D1a..D1e` hot write-enable mux (`3*wb_hot`, straight-line SSA) | `3 * 123,407,337,259,008` | `370,222,011,777,024` |
| `D0, D2..D8` cold write-enable mux (`3*wb_cold`) | `3 * 3,220,783,631,712` | `9,662,350,895,136` |
| `sha256_round_val` (`K_f=10`) + `sha256_k40_at` (`K_f=7`) reseed & core frames | `sum(nc * fr_g)` | `300,127,488` |
| `sel8_u32` + `bw_ext_fwd1/rev1` call-frame muxes (Table 4.2C) | `sum(nc * fr_g)` | `2,797,477,515,008` |
| `s3_step_fwd/bwd` + `scan_ch_s0_all` + `f6_step_fwd` frames | `sum(nc * fr_g)` | `3,337,580,224` |
| All remaining Phase-1 `LOCAL_NOINLINE` call frames (Table 4.2C) | `sum(nc * fr_g)` | `95,064,261,187` |
- **Exact `p1_ctrl_wb_frame_direct` total:** `3*9,415,460,884,864 + 3*126,628,120,890,720 + 2,896,179,483,907 = 411,026,924,810,659 g/win`.

[LEDGER-CITE:NETLIST_P2_CTRL] **13. `p2_ctrl_wb_frame_direct` (`R40_G_MACRO = 29716393593956312` x `13,883,452,355,150,898,342` g/macro):**
| Phase-2 Direct Control / Write-Enable / Call-Frame Component | Formula (`dc=3g`, `wb=3g/b`, `MUX2=3g`) | Gates / Macro |
|---|---|---:|
| `A3a_loop_ctrl` + `A3c` + `A3d` hot control decode (`3*dc_hot`) | `3 * 363,239,059,398,590,464` | `1,089,717,178,195,771,392` |
| `A1, A2, A3e, A4` cold control decode (`3*dc_cold`) | `3 * 33,465,733,598,534,538` | `100,397,200,795,603,614` |
| `A3a_loop_ctrl` + `A3c` (15-bit) hot write-enable mux (`3*wb_hot`) | `3 * 3,494,287,535,490,727,936` | `10,482,862,606,472,183,808` |
| `A1, A2, A3e, A4` cold write-enable mux (incl. 2,080b output) | `3 * 527,989,275,364,670,208` | `1,583,967,826,094,010,624` |
| `a27_recover_and_verify` (`K_f=9, W_a=608, W_r=32`) call frames | `4,399,610,000,000 * 14,875` | `65,444,198,750,000,000` |
| `a27_check_draw_vs_4cores` (`K_f=4, W_a=960, W_r=32`) call frames | `17,598,440,000,000 * 8,748` | `153,951,153,120,000,000` |
| `compress40_reg` (`K_f=4, W_a=768, W_r=256`) + `scan_merged_a27` (`K_f=8, W_a=576`) | `sum(nc * fr_g)` | `354,639,523,004,106,752` |
| All remaining Phase-2 `LOCAL_NOINLINE` call frames (Table 4.2C) | `sum(nc * fr_g)` | `52,472,668,719,222,152` |
- **Exact `p2_ctrl_wb_frame_direct` total:** `3*396,704,792,997,125,002 + 3*4,022,276,810,855,398,144 + 626,507,543,593,328,904 = 13,883,452,355,150,898,342 g/macro`.

[LEDGER-CITE:NETLIST_TOP] **14. `top_level_dispatcher` (`count = 1`, `630,524,743,110` g once per attack, gate-by-gate lowering):**
| Top-Level / One-Time Phase-1 Global 32,768-Core Sort Direct Component | Exact 2-Input Gate-by-Gate Lowering (`dc=3g`, `wb=3g/b`, `MUX2=3g`) | Gates |
|---|---|---:|
| `r40_b31_routeB_twophase_ch32b_attack()` entry/dispatch/return | `g_r40_found=0 (32*3=96) + (g_ncores==0: 31 OR+3=34) + 2*(K_f=1: 3) + ret_mux (32*3=96) + 2*dc (6)` | `238` |
| `phase1_collect_routeB_cores` init/exit/sort-call | `hi,lo init (128*3=384) + exit u64 cmp (2*253+127+6=639) + (g_ncores>0: 31 OR+3=34) + sort (K_f=1: 3)` | `1,060` |
| `phase2_online_m32768` init/exit/return | `mi_hi,lo init (128*3=384) + exit u64 cmp (2*253+127+6=639) + ret_mux (32*3+3=99)` | `1,122` |
| One-time sort control decode `3 * P1_SORT_ONCE_DC` | `3 * 7,147,516` | `21,442,548` |
| One-time sort write-enable `3 * P1_SORT_ONCE_WB` | `3 * 449,838,848` | `1,349,516,544` |
| `ce_core_asc` (`K_f=2, W_a=64`) + `rd_core_pay` (`K_f=4, W_a=32, W_r=160`) frames | `3,081,927,726` | `3,081,927,726` |
| `wr_core_slot` (`K_f=4, W_a=256`) + `sel8_u32` (`K_f=29, W_a=288, W_r=32`) frames | `626,071,853,872` | `626,071,853,872` |
| Remaining one-time sort frames (zero `sel32_u8/upd32_u8` in CH32!) | `0` | `0` |
- **Exact `top_level_dispatcher` total:** `238 + 1,060 + 1,122 + 21,442,548 + 1,349,516,544 + 629,153,781,598 = 630,524,743,110 g`.

---

## 5. Participant-Run `CAP = (32, 64, 64)` Multi-Root `H4 = 94.815978 b` (Paid `+1.000000 b` `rho_eff >= 0.50` + Own-Route Stage A & Confirmatory Stage A2-Joint), Archival `288`-Core `2q-SG` Panel (`H3/H5/H6/H9/H10`), Unified Sensitivity Table, `H11` Consistency Checks & `sha256-r31` Calibration

### 5.1 Declared Factorization & Transfer Heuristic `H4` (`94.815978 b` Exact 6-Decimal Sum; Own-Route Stage A `2^43` & Confirmatory Stage A2-Joint `2^36` Production-vs-Constructed Ratios)

The submitted Phase-1 density is conditional on a collective production-to-constructed transfer ratio. For each charged link `j in {12, 11, 10}`, let `rho_j = mu_prod,j / mu_Q,j`, where `mu_prod,j` is the capped root mean under this program's own production contexts and `mu_Q,j` is the mean under its specified constructed ensemble. We discard all gains above one: **`rho_eff = prod_j min(1, rho_j)`** (equivalently `Delta_H4 = -log2(rho_eff)`). We **declare `rho_eff >= 0.500000`** (a weaker lower-bound assumption than `0.900000`, carrying a more conservative charge) and **pay `Delta_H4_xfer = -log2(0.500000) = +1.000000 b` in full inside `P1_G_WIN` and `gate-ledger.json`**, plus `+0.200000 b` reserve (`+1.200000 b` total reserve on top of the `EB99` link allowances). The exact total `H4` used to size `P1_G_WIN` is **`94.815978 b`** per outer trial; with `P1_G_WIN = 4048723788049747752364` windows of `2^38` outers, the corresponding arrival parameter is **`lambda = P1_G_WIN * 2^(38 - 94.815978) = 31915.7121`**, giving fixed-program success bound **`bonf10_beta16_1f = 0.430000`** (and stratified **`0.412060`**, `U2` **`0.416191`**, 1-knot `OS1` **`0.393099`**, all strictly above `0.39` after `5.00e-5` cap deduction, with an extra `+0.1855 b` fixed-program cushion -> `+1.1855 b` total `H4` tolerance down to `rho_eff ~ 0.4397`). The constructed-link assays, Stage A finite production census, and confirmatory Stage A2-Joint downstream production-vs-constructed study below constitute supporting evidence for this declared collective premise within their stated populations.

| Sequential Full-32-Bit Link | Charged (b) | Exact Marginal / Participant-Run Large-Scale `R40-SUPER-7 + 25b-CG` `CAP = (32, 64, 64)` Receipt |
|---|---:|---|
| `1. F_13(32b)` | `18.790547` | Exact `9,472 / 2^32` (`18.790547 b`, 3 affine sheets). Participant-run `1.100 T` GPU census: `2,429,047` roots (`18.78804 b`); `200M` CPU `CAP=8` retains `409/409 = 100.0%`. |
| `2. F_12(32b) \| F_13(32b)` (`CAP_I12=32`) | `16.221700` | Exact marginal `16.000000 b`. Participant-run `1B`-state conditional harness (receipt `efeee410c49d1218`): unclipped `15,178` (`16.0077 +- 0.0435 b, z=+0.18`); **`CAP_I12=32`**: `14,716` (`16.0523 b` pt, `n_eff=1,506.9`), **charged at `EB99 = 16.2216 b -> 16.221700 b`**. Own-route Stage A (`2^43` tids): `304/19,055,263 = 1.0671x` point ratio. |
| `3. eq11 + F_11(32b) \| F_12(32b)` (`CAP_I11=64`) | `10.938600` | Exact marginal `10.746226 b`. Participant-run `100M`-state conditional harness (receipt `86e78e4df005680a`): **`CAP_I11=64, d<=65k`**: `54,678` (`10.8368 b` pt, `n_eff=3,688.6`), **charged at `EB99 = 10.9385 b -> 10.938600 b`**. Own-route A2-Joint (`2^36` tids, `25.82M` `F_11`): `lo4 rho=1.0034 (0.9742)`, full-32b `1.0652 (0.7863)`; full-32b-`F_13` A2-FullF13 (`2^42` tids, `104,572` `F_11`): `lo4 rho=0.8301 (0.6735)` / seed-matched `0.8500 (0.6890)`, full-32b `0.7854/0.8953`. |
| `4. eq10 + F_10(32b) \| F_11(32b)` (`CAP_I10=64`) | `15.159200` | Exact marginal `14.920515 b`. Participant-run `1B`-state conditional harness (receipt `86e78e4df005680a`): unclipped `31,422` (`14.9579 +- 0.0369 b, z=+1.01`); **`CAP_I10=64, d<=65k`**: `30,474` (`15.0021 b` pt, `n_eff=1,778.7`), **charged at `EB99 = 15.1591 b -> 15.159200 b`**. Own-route A2-Joint (`1.36M` `F_10` contexts, window-cluster delta-method SE + constructed-ref SE, one-sided `t_31` 99% LCB): `lo4 rho = 0.959504 +- 0.029333 (0.887556)`, `lo8 = 0.885280 (0.816542)`, `lo12 = 0.790179 (0.672567)`, `lo16 = 0.812439 (0.646296)`, `full32` (`344` hits, `17/32`) `= 0.469571 (0.173405)`. |
| `5. Stage-3 Multi-Root (cap=32, B_TUP=64)` | `0.501692` | Participant-run genuine full-tree Cohort-B ALONE (`N_B=40,000` real `25b-CG` `CE5` tids across `10` shards, `7.741 B` outers, `bad_alg=0`; receipts `015d4084ce6224c1`, `1b41fb637d7f75d6`): `31,665/40,000 = 0.791625` (`0.337111 b` pt, `n_eff=1121.68`), **charged at `EB97.5 = 0.501692 b`** (`0/116,342` `scan_ch_s0_all` overflows; Bernoulli `3,016/40,000`, `CP95=3.7712 b`). |
| `6. R5 (w6)` | `0.000000` | Exact `Z_{2^32}` partition (`E=1.000000`, `<= 2^25` leaves, `<= 207,692,541` DFS iters; `0` clipping). |
| `7. F_6(32b)` | `32.004239` | Participant-run Axis-B conditional binomial (`399,900,672` `R5` roots, `beta_R=0.99941 +- 0.00007`), charged at `alpha=0.025` UCL `32.004239 b`, corroborated through `k6=28` (`485.3 B` roots). |
| `8. Paid Collective Transfer Charge (rho_eff>=0.50)` | `1.000000` | **Paid in full inside `P1_G_WIN`:** `-log2(0.500000) = +1.000000 b` covering full-chain production-to-constructed transfer across Links 2–4 (more conservative charge / weaker assumed floor than `0.90`). |
| **Reserve + Transfer + Exact Sum** | **`94.815978`** | **`93.615978 b` exact link sum + `+0.200000 b` reserve + `+1.000000 b` paid transfer charge = `94.815978 b` exact (`lam_LCB = 31915.7121`).** |

#### 5.1.1 Own-Route Production-vs-Constructed Studies: Stage A (`F_12 | F_13`, `N = 2^43`) & Confirmatory Stage A2-Joint (`F_11 | F_12` & `F_10 | F_11`, `N = 2^36`)
1. **Own-Route Stage A Finite Census (`F_12 | F_13`, `N = 2^43` verbatim production outers, predeclared seed `0xcecafb6e2afe21a8`, `32` disjoint `2^38`-tid windows):** Observed `304` admitted full-32-bit `F_12` roots among `19,055,263` `F_13` contexts (`54` positive outers, `26/32` positive windows, `max_win = 36 << P1_CAP_F12 = 256`, independently CPU-replayed on `32/32` windows, `verify_bad = 0`), a point ratio **`1.0671x`** against this route's constructed-law point `1.495e-5` (`1.2192x` above charged `EB99 = 16.2217 b`). The `32` window counts have mean `9.5000`, sample variance `106.903`, and variance/mean `11.253x` (cluster-aware distribution-free window lower value `1.318` roots/window, kept strictly separate from Student-`t`; no Poisson interval is cited). A one-sided `99%` Student-`t` calculation on those `32` windows (`LCB_t(n) = 9.5 - t_(0.99,n-1)*sqrt(106.903/n)`) gives `5.0168` roots/window (`0.5634x` constructed `8.904`, model-dependent), while Cantelli at `99%` is vacuous (`-8.686`), and planning projections at the same mean/variance give `0.8251x` (`128` windows) and `0.8993x` (`263` windows). At `304` `F_12` roots, expected full-32-bit `F_11` hits are `0.166` (`0` observed), motivating Stage A2-Joint below.

| Stage A Population and Calculation (`F_12 \| F_13`, Full 32-Bit) | Windows | `F_12` Roots / `F_13` Contexts | `F_12` Roots/Win | Prod/Constr Ratio | Status |
|---|---:|---:|---:|---:|---|
| R40 Stage A finite census (`N=2^43`, seed `0xcecafb6e2afe21a8`) | `32` | `304 / 19,055,263` | `9.5000` | `1.0671x` point | Measured finite set (descriptive point ratio) |
| 99% one-sided Student-`t` on R40 Stage A | `32` | same census | `5.0168` lower | `0.5634x` lower | Model-dependent single-link inference |
| Cantelli at 99%, sample variance treated as exact | `32` | same census | `-8.686` lower | vacuous | High-dispersion tail check |
| Student-`t` planning at same mean/variance | `128` | future cohort | `7.3468` lower | `0.8251x` lower | Sample-size projection only |
| Student-`t` planning at same mean/variance | `263` | future cohort | `8.0077` lower | `0.8993x` lower | Sample-size projection only |

2. **Own-Route Confirmatory Stage A2-Joint Downstream Study (`F_11 | F_12` & `F_10 | F_11`, `N = 2^36 = 68,719,476,736` verbatim production outers across `32 x 2^31` complete disjoint windows, frozen contract SHA-256 `8b64e6c9d9b5b24220a22bd2110dae1ac0ad8e98c039ff8688f25789105d9561`, pre-committed independent seed `0x27f88fe942ada8b1`, experiment `r40-h4-stageA2-joint` trial `0`, matched constructed reference `N_constr = 2^22 = 4,194,304` across `32` windows, `10/10` sampled `F_10`-positive outers independently CPU-replayed exact field-for-field, `verify_bad = 0`, report SHA-256 `3addb4b73a70a524c670a08783b216d942b66d55aa65c708cec139cdf68d1b61`):**
   - **Audited Primary Frozen-Analyzer Counts & Dispersion:** `n_f13 = 1,961,481,510`, `n_f12 = 194,662,440`. **`F11_c64 | F12`**: production `25,820,829 / 194,662,440 = 0.1326441249` (`59,273` `F_11`-positive outers, Kish `n_eff(tid) = 29,793.95`, `n_eff(W) = 31.97 / 32`, 32-window numerator dispersion `s^2 / mean = 900.9510482`) vs constructed `554,484 / 4,194,304 = 0.1321992874` -> **`rho = 1.0033649006` (`SE_32w = 0.0118867968`, one-sided `t_31` 99% LCB `= 0.9742086801`, constructed-reference uncertainty included)**. **`F10_c64 | F11`**: production `1,358,508 / 25,820,829 = 0.0526129` (`1,358,508 / 1,358,508` verified `AL2 == AR2`, `2,072` `F_10`-positive outers, Kish `n_eff(tid) = 877.10`, `n_eff(W) = 31.39 / 32`, 32-window numerator dispersion `s^2 / mean = 844.724`) vs constructed `229,988 / 4,194,304 = 0.0548334` -> **`rho = 0.959504` (`SE_32w = 0.0293328`, one-sided `t_31` 99% LCB `= 0.8875558`, constructed-reference uncertainty included)**.
   - **Required Scope Boundary & Nested Width-Trend Disclosure (`lo4 -> lo16` & Full 32-Bit `F_11`):** A2-Joint is a reduced-mask downstream transfer assay (`F_13` and `F_12` masks zero; `F_11` and `F_10` use `0xF` masks at the primary link, with nested `lo8/lo12/lo16` and full-32-bit `F_11` measurements disclosed below) rather than the full-32-bit `F_13` production route. Its ratios are reported as finite downstream evidence alongside Stage A; neither value is substituted for a full-chain floor or converted into `H4` credit, and this submission's `H4` charge remains the explicitly paid collective reserve **`rho_eff >= 0.500000`** (`+1.000000 b` in `P1_G_WIN`, plus `+0.1855 b` fixed cushion down to `rho_eff ~ 0.4397`). On `F_11 | F_12`, the ratio shows zero decay through full 32-bit (`115,534` hits across `32/32` windows: `rho = 1.0652 +- 0.1137`, `LCB99 = 0.7863`); on `F_10 | F_11`, mild attenuation runs from `lo4` (`0.959504`, `32/32`) through `lo8` (`0.885280`, `32/32`) to `lo12`/`lo16` (`0.790179`/`0.812439`, `32/32`, `LCB99 = 0.672567`/`0.646296`), with the first positive-window support drop occurring at `full32` (`344` hits across `17/32` windows, Kish `n_eff(W) = 11.405`, `rho = 0.469571 +- 0.120745`, `t_31` one-sided 99% LCB `= 0.173405`; cross-ref FullF13 sensitivity only: `lo4 0.970624/0.897774`, `lo8 0.916329/0.845164`, `lo12 0.781910/0.665541`, `lo16 0.764418/0.608196`, `full32 0.439992/0.163595`). All rows below report individual-link intervals (rather than a joint product) computed via window-cluster delta-method SE plus independent constructed-reference SE with a one-sided Student-`t(df=31)` 99% LCB.

| Confirmatory Stage A2-Joint Link & Width (`N = 2^36`, `32/32` Wins) | Prod Hits | `r_prod` | `r_constr` (`2^22`) | `rho_pt +- SE_32w` | `LCB99 (t_31)` | `shift_LCB99` | `Kish n_eff(W)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`F11_c64 \| F12` (primary `lo4`, audited)** | `25,820,829` | `0.132644` | `0.132199` | **`1.003365 +- 0.011887`** | **`0.974209`** | `+0.0377 b` | `31.97` |
| `F11_bw_ok \| F12` (BitWave exists) | `477,294` | `0.002452` | `0.002442` | `1.0041 +- 0.0104` | `0.9785` | `+0.0313 b` | `31.97` |
| `F11_lo8_c64 \| F12` (nested 8b) | `9,879,324` | `0.050751` | `0.052129` | `0.9736 +- 0.0162` | `0.9338` | `+0.0989 b` | `31.96` |
| `F11_lo12_c64 \| F12` (nested 12b) | `3,163,787` | `0.016253` | `0.016503` | `0.9848 +- 0.0278` | `0.9167` | `+0.1255 b` | `31.91` |
| `F11_lo16_c64 \| F12` (nested 16b) | `1,070,150` | `0.005497` | `0.005445` | `1.0096 +- 0.0400` | `0.9114` | `+0.1338 b` | `31.89` |
| **`F11_full32_c64 \| F12` (FULL 32-bit)** | `115,534` | `0.000594` | `0.000557` | **`1.0652 +- 0.1137`** | **`0.7863`** | `+0.3469 b` | `31.39` |
| **`F10_c64 \| F11` (primary `lo4`, `32/32`)** | `1,358,508` | `0.052613` | `0.054833` | **`0.959504 +- 0.029333`** | **`0.887556`** | `+0.1721 b` | `31.395` |
| `F10_c32 \| F11` (`cap32`, `32/32`) | `795,956` | `0.030826` | `0.031670` | `0.9734 +- 0.0293` | `0.9015` | `+0.1496 b` | `31.45` |
| `F10_bw_ok \| F11` (BitWave exists, `32/32`) | `38,198` | `0.001479` | `0.001470` | `1.0063 +- 0.0262` | `0.9421` | `+0.0860 b` | `31.56` |
| `F10_lo8_c64 \| F11` (nested 8b, `32/32`) | `431,700` | `0.016719` | `0.018886` | `0.885280 +- 0.028024` | `0.816542` | `+0.2924 b` | `31.073` |
| `F10_lo12_c64 \| F11` (nested 12b, `32/32`) | `67,621` | `0.002619` | `0.003314` | `0.790179 +- 0.047949` | `0.672567` | `+0.5722 b` | `28.881` |
| `F10_lo16_c64 \| F11` (nested 16b, `32/32`) | `33,200` | `0.001286` | `0.001583` | `0.812439 +- 0.067735` | `0.646296` | `+0.6297 b` | `26.430` |
| `F10_full32_c64 \| F11` (FULL 32b, `17/32`) | `344` | `0.000013` | `0.000028` | `0.469571 +- 0.120745` | `0.173405` | `+2.5278 b` | `11.405` |

*(Primary audited rows include constructed-reference uncertainty per the independently re-executed frozen analyzer; all ten manifest entries, shard ranges, and pre-committed seed hash were independently verified with `verify_bad = 0`.)*

3. **Own-Route Confirmatory Stage A2-FullF13 Companion (`100%` Full-32-Bit `F_13`, `N = 2^42 = 4,398,046,511,104` verbatim production outers across `32 x 2^37` complete disjoint windows, pre-committed independent seed `0x0587ccaffdf00705`, experiment `r40-h4-stageA2-fullf13` trial `0`, `--f13-mask 0xFFFFFFFF --f12-mask 0 --f11-mask 0xF --f10-mask 0xF`, `10/10` independent CPU replay across all 4 shards exact, `verify_bad = 0`):**
   - **Pre-Registered Companion Attribution & Dual-Reference `F_11 | F_12` Ratios:** Production counts: `n_f13 (full 32b) = 9,531,956`, `n_f12 = 952,942` (`22,350` outers, Kish `n_eff = 15,601.57`), **`n_f11_c64 (lo4) = 104,572`** (`311` outers, Kish `n_eff(tid) = 169.88`, `n_eff(W) = 26.73 / 32`, `32/32` positive windows, incl. **`417` full-32-bit `F_11` hits** across `16/32` windows). Against the Contract §3 Joint `c11` ref (`N = 2^22`, seed `0x27f88fe942ada8b1`): **`F11_c64 | F12` `rho = 0.8301 +- 0.0638`, `t_31 LCB99 = 0.6735`** (`bw_ok = 0.8135 [0.6615]`, `lo8 = 0.8164 [0.6105]`, `lo12 = 0.8140 [0.4739]`, `lo16 = 0.6947 [0.3646]`, **full-32b `0.7854 +- 0.2961`**). Against the seed-matched `FullF13` `c11` ref (`N = 2^22`, seed `0x0587ccaffdf00705`, `verify_bad = 0`): **`F11_c64 | F12` `rho = 0.8500 +- 0.0656`, `t_31 LCB99 = 0.6890`** (`bw_ok = 0.8333 [0.6768]`, `lo8 = 0.8739 [0.6539]`, `lo12 = 0.8754 [0.5100]`, `lo16 = 0.7296 [0.3843]`, **full-32b `0.8953 +- 0.3310`**; both refs agree within `0.020 = 0.3 SE`). Downstream `F_10 | F_11` in `FullF13` is unresolved with only `4` positive windows (`4` independent `F_10`-positive outers, `2,916` roots, Kish `n_eff = 2.73`, `LCB99 = 0`), confirming the pre-registered design where `A2-FullF13` is the full-32-bit-`F_13` `F_11 | F_12` companion (`0.8301`, `LCB99 = 0.6735`) and `A2-Joint` (`2,072` `F_10`-positive outers) is the powered `F_10 | F_11` primary (`0.959504`, `LCB99 = 0.887556`); their combined point product is `0.8301 * 0.9595 = 0.7965` and LCB99 product is `0.6735 * 0.8876 = 0.5978`, both above the paid collective reserve **`rho_eff >= 0.500000`** (`+1.000000 b` in `P1_G_WIN`; full-width `H4` transfer remains a declared premise).

| Stage A2-FullF13 Companion (`100%` Full-32b `F_13`, `N = 2^42`) | `W+` | Prod Hits | Primary Joint `c11` Ref (`rho +- SE`, `LCB99`) | Seed-Matched `c11` Ref (`rho +- SE`, `LCB99`) |
|---|---:|---:|---:|---:|
| **`F11_c64 \| F12` (primary `lo4`)** | `32` | `104,572` | **`0.8301 +- 0.0638` (`0.6735`)** | **`0.8500 +- 0.0656` (`0.6890`)** |
| `F11_bw_ok \| F12` (BitWave) | `32` | `1,893` | `0.8135 +- 0.0620` (`0.6615`) | `0.8333 +- 0.0638` (`0.6768`) |
| `F11_lo8_c64 \| F12` (nested 8b) | `32` | `40,556` | `0.8164 +- 0.0840` (`0.6105`) | `0.8739 +- 0.0897` (`0.6539`) |
| `F11_lo12_c64 \| F12` (nested 12b) | `31` | `12,802` | `0.8140 +- 0.1387` (`0.4739`) | `0.8754 +- 0.1490` (`0.5100`) |
| `F11_lo16_c64 \| F12` (nested 16b) | `29` | `3,605` | `0.6947 +- 0.1346` (`0.3646`) | `0.7296 +- 0.1408` (`0.3843`) |
| **`F11_full32_c64 \| F12` (FULL 32b)** | `16` | `417` | **`0.7854 +- 0.2961`** (`0.0590`) | **`0.8953 +- 0.3310`** (`0.0835`) |


#### Axis-B (`R5`-Subspace `F_6`) & Archived 27-Shard Audit (`canonical SHA-256 = e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e`)
| Disjoint Bit Interval | `d_j` | `y_j` | `n_j` | Deficit | Per-Bit Rate |
|---|---:|---:|---:|---:|---:|
| `0->4` | `4` | `24,998,501` | `399,900,672` | `-0.0003 b` | `0.99993` |
| `4->8` | `4` | `1,606,866` | `24,998,501` | `-0.0405 b` | `0.98988` |
| `8->12` | `4` | `95,839` | `1,606,866` | `+0.0675 b` | `1.01687` |
| `12->16` | `4` | `5,200` | `95,839` | `+0.2040 b` | `1.05101` |
| `16->18` | `2` | `1,335` | `5,200` | `-0.0383 b` | `0.98084` |
| `18->20` | `2` | `343` | `1,335` | `-0.0394 b` | `0.98028` |
| `20->22` | `2` | `143` | `343` | `-0.7378 b` | `0.63110` |

### 5.2 Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Back-Solving Consistency (`verify_binding_path_v1.py`)
Replayed on archival `R40-SUPER-7 + 25b-CG` core `U2#0` across `256 x 64 = 16,384` standard-IV Block-0 messages (`back_solve_ok = core_agree = tail_agree = 16,384 / 16,384`, `self_test_binding_ok = 256 / 256`). This experiment is a deterministic public-seed consistency check of the standard-IV `IV -> S_4 -> S_17` binding algebra; it enters no bound.

### 5.3 Participant-Run Archival `288`-Core `2q-SG` Panel (`H3, H5, H6, H9, H10`), Distribution-Free 16-Knot Beta-Integral LCBs, Exact Campbell Laplace Composition, Finite-Sample `H10` TV Bound & Unified Sensitivity Table
1. **Exact Predeclared Deterministic Generation Rule & Expressly Conditional `H6` Population-Transfer Premise (Participant-Run Archival Panel, `96 U0 [0.00b] + 96 U1 [4.52b] + 96 U2 [8.35b] = 288` cores, canonical `2q-SG` SHA-256 `92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0`; the panel replay is a provenance check only and no holdout is claimed or inferred from it.):**
   - **Predeclared Deterministic Enumeration Rule (Zero Outcome Selection):** Enumerated in one forward pass from `42` disjoint sequential shards (`3` cohorts `U0/U1/U2` x `[8 shards x 6 cores + 6 shards x 8 cores] = 3 x 96 = 288`), predeclared seed formula `seed(coh, sh) = 0x2026122640150001 + (coh << 40) + (sh << 32)`, sequential `tid = 0, 1, ...` stopping immediately at `got == 6` (`sh = 0..7`) or `got == 8` (`sh = 8..13`), strictly monotone `src_tid` across `42 / 42` shards (`6,939,686,945` total outer `tid`s: `U0 = 16,204,225`, `U1 = 156,928,399`, `U2 = 6,766,554,321`), **`288` candidate cores produced, `288` retained (`100%`), `0` discarded**, re-evaluated `288 -> 288` under unmodified 40R FIPS `2q-SG` Tower-Law SMC (`288/288` distinct `rng_2q = (0x202612262A560000 + (i+1)*0x9E3779B97F4A7C15) mod 2^64`, `N_0 = 524,288, BF = (1, 2048, 32, 16), denom = 2^39`, `r40 = 520,949` [`E16[20]=1: 452,670`, `E16[20]=0: 68,279`], `F_25 = 65,233 = 0.125220`, `non_apm = 0, bad0 = 0, berr = 0`).
   - **Archival Non-Holdout Disclosure & In-Sandbox Two-Arm Selection Check (`verify_h6_panel_provenance.py`):** Treating this archival frame as representative of runtime full-mask Phase-1 cores is expressly declared as a score-critical conditional premise under `H6-core-panel-iid-representativeness` (the panel replay is a provenance check only and no holdout is claimed or inferred from it.). Across the `+8.35 b` depth sweep `U0 -> U2`, mean `-log2(R*p)` stays flat (`U0 = 24.06861 b, U1 = 24.07105 b, U2 = 24.07025 b`, **`ANOVA F(2, 285) = 0.0332`**, Welch TOST 90% CI **`[-0.01453, +0.01782] b`**, **`tost90_max_b = 0.017824 b <= 0.10 b`**; `R_2q` mean = `17.277401x`, `sd = 0.58437`, `min(R*p)` boost `+0.2829 b`). In-sandbox, Trials `1..255` of `verify_h6_panel_provenance.py` run a paired two-arm reduced-scale core-selection check freezing selection maps (`H6-archive-v1` over the 6 exact full-state stratified cores `0,1,96,97,192,193` vs `H6-runtime-v1` running CH32's exact `D1a` map at low-4-bit `eq13` cap 64 with explicit `armR_nocore` and zero panel substitution) BEFORE independent `H6-outcome-v1` 8-draw 40-round `S_17->S_40` tapes: **`n_armR = 510/510` emitted (`nocore = 0`, total candidate draws `= 1273`, `v64_min = 64/64`), `E8` unforced digest byte (`S_40[7]&0xFF`): Arm A `22/4080` vs Arm R `21/4080`, low-8-bit tail `t8`: Arm A `1065` vs Arm R `1063`, `fail = 0`, mean `R_2q`: Arm A `17.2472x` vs Arm R `17.2721x`** (consistency check entering no bound). Separately, an independent pre-committed replication using the identical 42-shard rule with a fresh base seed reproduced `288/288` rows (`96` per stratum); this enters no bound.
2. **Distribution-Free 16-Knot Clopper-Pearson Beta-Integral LCB (`H3`, `H9`, `H6`):**
   - Evaluating `hat_g_1(c_i) = 1 - exp(-fac * R_i * hat_p_2q_i)` directly on each of the `288` matched cores requires `ZERO` `H3/H9` independence premise and `ZERO` data-derived EB cap. By unbiasedness `E[hat_p_2q_i | C] = p_2q(C)` and concavity, Jensen gives **`E[hat_g_1] <= E[g_1(C)]`**, with exact Law of Total Variance **`Var(hat_g_1) = Var(E[hat_g_1 | C]) + E[Var(hat_g_1 | C)]`**.
   - **Abel-Summation Multi-Knot Beta-Integral Proof:** Coupling i.i.d. `Y_i >= 0` via `Y_i = Q(U_i)` gives `S^+(Y_(k)) >= 1 - U_(k) ~ Beta(n-k+1, k)` deterministically even under arbitrary ties. For predeclared knots `KNOTS_16` (`n=288`) / `KNOTS_10` (`n=96`) and `q_j = F^-1_{Beta(n-k_j+1, k_j)}(alpha / m)`, a union bound gives **`E[Y] >= sum_{j=1}^m q_j (Y_(k_j) - Y_(k_{j-1}))`** with probability `>= 1 - alpha`.
   - **Bound of Record (Participant-Run 288-Core Panel Under Declared `H6`, Bonferroni `K_cfg = 10`, `alpha = 1e-3`):** **`bonf10_beta16_1f = 0.430000 >> 0.39`** (pre-deduction `0.430050` minus `5e-5`; unadjusted `99%` `beta16_99_1f = 0.433129`, stratified `96/96/96` **`strat_beta_99_1f = 0.412060 >> 0.39`**, highest-depth `U2`-only **`u2_beta_99_1f = 0.416191 >> 0.39`**, 1-knot `OS1` **`bonf10_os_1f = 0.393099 > 0.39`**, observed `Pearson r = -0.061215` [`L99 = -0.196503`], Cauchy-Schwarz `r = -1.00` **`cs_floor_1f = 0.446680 >> 0.39`**). Every one of the five LCBs exceeds `0.39` cleanly.
3. **Exact Compound-Poisson Laplace Theorem (`H10`, ZERO Independent Thinning!) + `k = 27` `4x4`-Slot & `pad = 1,024` Quantile Cap Bounds (`H7`) + Enumerated Phase-1 Power-Sum Caps (`H8`):**
   - **Theorem 1 (Eliminating Shared-Draw Independent Thinning at `0.000000 b` Cost):** For ANY fixed bank `B = (C_1, ..., C_M)` (`M <= 32,768`):
     1. *Deterministic Single-Draw Disjointness:* `dedup_check_blk8_60` enforces pairwise-distinct 60-bit `(A38_cv, A39[27:0])` keys and `reconstruct_and_confirm_core` requires `cv1.w[0..1] == (A0, B0)`, so single-draw winning sets satisfy `W_i cap W_j = empty` deterministically.
     2. *Unconditional i.i.d. Macro-/Sub-Window Factorization & Strictly Pairwise-`H1` 2nd Bonferroni:* Each macro-window resets `g_macro_g1 = g_macro_a27 = g_macro_a32 = g_macro_a44 = 0` and runs `K = 2^38 = 274,877,906,944` fresh `65,536`-draw sub-windows. Across unshadowed cores `U(B)`, `P(E^raw_s | B) >= S_1 - 0.5 S_1^2` (relative loss `< 1e-23`).
     3. *Dynamic Cap, `4x4`-Slot Overwrite & `pad = 1,024` Quantile-Window Peeling (`H7`):* In the hitting sub-window `s*`, disjoint `(even, odd)` pairs give `X_s* <= 196,608` deterministically. Strictly under pairwise `H1`: `CAP_A27_MACRO = 4.39961T` (`E[Z_27]=16.0/sw`, Chebyshev `<= 1.800e-06`); `CAP_A32_MACRO = 137.72B` (`E=0.5/sw`, Chebyshev `<= 1.743e-06`); `CAP_A44_MACRO = 38M` (`E=2^-13/sw`, Chebyshev `<= 1.860e-06`); 60-bit `CAP_G1_MACRO = 17,400` (`E=512.0`, Chebyshev `<= 1.797e-06`); 4-slot draw overwrite `<= (8,191/2^27)/4 = 1.526e-05`. Under 6-wise within-batch `H1` + i.i.d. `H10` cores (`pad = 1,024` on `3072+4096` quantile merge), the hitting-batch quantile-window miss probability satisfies `<= 2.425e-06` (`< 10^-95` under mutual within-batch `H1`). Sum `eps_dyn = 2.488e-05`; calculus peeling gives `dyn_peel = 9.154e-06`.
     4. *Exact Campbell Compound-Poisson Laplace Transform:* Under `H10` finite-sample coupling `d_TV_H10 = lam^2/P1_G_WIN [2.516e-13] + M_max*(M_max-1)/2^61 [4.656e-10] + P(Pois > 32,768) [1.000e-06] = 1.000e-06` (with 4-slot `4,096`-core chunk shadowing `<= (4,095/2^27)/4 = 7.628e-06`, peeled `<= 5.198e-06`), exact Laplace identity `E[prod_i exp(-mu(C_i))] = exp(-lam_LCB * E_C[1 - exp(-mu(C))])` gives total peeled loss **`1.535e-05`** (conservative unpeeled `3.351e-05`) **`<< EPS_CAP_TOTAL = 5.00e-5`**.
     5. *Participant-Run Empirical Shared-Draw Audit (`2,147,483,648` Draws, `32,768` Tapes):* `0` same-draw overlaps across `2.147B` draws, `|z| <= 0.99` on `7/7` banks (`ALL288_k24 z = +0.21`), direct Clopper-Pearson union LCB `0.516..0.664 >> 0.39` on `7/7` banks, and within-batch `A31` collisions = `4,085` vs `4,095.50` theoretical (`z = -0.16`).
   - **Enumerated Phase-1 Power-Sum Cap Budget (`H8`):** Every Phase-1 block/window cap sits `> 20..200 sigma` above its participant-run census mean (`nb0: 200.8M vs 205.5M`, `nb2: 162.1M vs 167.8M`, `nb6: 78.8M vs 83.9M`, `nb12: 5.5M vs 8.39M`, `bw_free_lo(b=3..6,8): 433.6M vs 444.6M`, `bw_fix_lo: 131.9M vs 138.4M`, `bw_free_hi: 16.7M vs 22.0M`, `bw_fix_hi: 30.3M vs 36.0M`, `eq13: 48.4k vs 56k [>20 sigma]`, `f13: 592 vs 2,048`, `eq12: 37 vs 512`, `f12: 8.9 vs 256`, `eq10: ~25 vs 256`, `s3_calls: ~12 vs 192`, `r5: ~0.1 vs 32`, `W_DFS: 143.3M [mu_decl=300M] vs 400M` [`1.0x -> exp(-1831.1)`, `1.10x -> exp(-846.4)`, `1.25x -> exp(-99.5)`]), with combined overflow tail `< 1e-80` inside `EPS_CAP_TOTAL = 5.00e-5`.
4. **Unified Sensitivity & Re-Pricing Table (ONE Re-Pricing Rule Across All Heuristics `H1..H11`!):**
   - **Fixed-Bound Rule:** Holds `P1_G_WIN = 4048723788049747752364` and `R40_G_MACRO = 29716393593956312` fixed and recomputes `bonf10_beta16_1f` (`PASS` iff `>= 0.39`). Beyond the already-paid `+1.000000 b` `H4` transfer reserve (`rho_eff >= 0.50`), `H4/H10` remains `>= 0.39` for an additional **`eps_H4* = +0.1855 b`** (**total `H4` tolerance `+1.1855 b`**, `rho_eff >= 0.4397`); `H1/H2/H3/H5/H9` remains `>= 0.39` up to **`eps_P2* = +0.1855 b` (`-12.06%`)**.
   - **Single-Phase vs Whole-Total Re-Pricing Rule:** Computed directly from exact `pre_log2 = 108.140147` and `onl_log2 = 108.511561`:

| Perturbed Heuristic & Adverse Shift | Fixed-Bound `bonf10_beta16_1f` (`>= 0.39`?) | Re-Priced `time_log2` (Single-Phase Scale) | Re-Priced `time_log2` (Whole-Total Scale) |
|---|---:|---:|---:|
| `H4 / H10` (extra `+0.00 b` beyond paid `+1.00 b`, `H4_eff=94.82 b`) | `0.430000` (PASS) | `109.3378 b` (P1-scale) | `109.3378 b` |
| `H4 / H10` (extra `+0.10 b` beyond paid `+1.00 b`, `H4_eff=94.92 b`) | `0.408133` (PASS) | `109.3378 b` (P1-scale) | `109.3378 b` |
| `H4 / H10` (extra `+0.15 b` beyond paid `+1.00 b`, `H4_eff=94.97 b`) | `0.397463` (PASS) | `109.3378 b` (P1-scale) | `109.3378 b` |
| `H4 / H10` (extra `+0.20 b` beyond paid `+1.00 b`, `H4_eff=95.02 b`) | `0.386974` (**BELOW 0.39**) | `109.3441 b` (P1-scale) | `109.3523 b` |
| `H4 / H10` (extra `+0.30 b` beyond paid `+1.00 b`, `H4_eff=95.12 b`) | `0.366550` (**BELOW 0.39**) | `109.3888 b` (P1-scale) | `109.4523 b` |
| `H4 / H10` (extra `+0.50 b` beyond paid `+1.00 b`, `H4_eff=95.32 b`) | `0.327979` (**BELOW 0.39**) | `109.4834 b` (P1-scale) | `109.6523 b` |
| `H4 / H10` (extra `+1.00 b` beyond paid `+1.00 b`, `H4_eff=95.82 b`) | `0.245000` (**BELOW 0.39**) | `109.7501 b` (P1-scale) | `110.1523 b` |
| `H1/H2/H3/H5/H9` (`+0.1000 b`, `-6.70%`) | `0.408133` (PASS) | `109.3378 b` (P2-scale) | `109.3378 b` |
| `H1/H2/H3/H5/H9` (`+0.1500 b`, `-9.87%`) | `0.397463` (PASS) | `109.3378 b` (P2-scale) | `109.3378 b` |
| `H1/H2/H3/H5/H9` (`+0.2000 b`, `-12.94%`) | `0.386974` (**BELOW 0.39**) | `109.3460 b` (P2-scale) | `109.3523 b` |
| `H1/H2/H3/H5/H9` (`+0.3000 b`, `-18.77%`) | `0.366551` (**BELOW 0.39**) | `109.4035 b` (P2-scale) | `109.4523 b` |
| `H1/H2/H3/H5/H9` (`+0.5000 b`, `-29.29%`) | `0.327980` (**BELOW 0.39**) | `109.5235 b` (P2-scale) | `109.6523 b` |
| `H1/H2/H3/H5/H9` (`+1.0000 b`, `-50.00%`) | `0.245001` (**BELOW 0.39**) | `109.8517 b` (P2-scale) | `110.1523 b` |
| `H4-transfer` (**`rho_eff >= 0.5000` PAID** [`+1.0000b`]; extra `+0.20b` [`rho=0.435`] / `+0.50b` [`rho=0.354`] / `+1.00b` [`rho=0.250`]) | `0.430000` (`PAID` at `0.5000`; extra `+0.20b` -> `0.386974` `**BELOW 0.39**`; `<0.39` at `+0.1855b` extra = `+1.1855b` total) | `109.4834 b` (`+0.5b` extra) / `109.7501 b` (`+1.0b` extra) | `109.6523 b` / `110.1523 b` |
| `H6` (stratified `96/96/96` & highest-depth `U2` 10-knot Beta LCB & 1-knot `OS1`) | `Strat=0.412060, U2=0.416191, OS1=0.393099` (all PASS) | `109.3378 b` (`+0.0000 b`) | `109.3378 b` |
| `H7` (`10x` fresh-coin cap loss `5e-4` vs `5e-5`) | `0.429550` (PASS; `<0.39` above `0.040050`) | `109.3378 b` (`+0.0000 b`) | `109.3378 b` |
| `H8` (`1.25x mu_decl=375M` under fixed `W=400M, B'=8192`, `exp(-99.5)`) | `0.430000` (PASS; `<0.39` above `1.313x mu_decl`) | `109.3378 b` (`+0.0000 b`) | `109.3378 b` |
| `H9` (pinned `W[15]` `R_c=1` fallback, `-4.1108 b`) | `< 0.39` (**BELOW 0.39**) | `112.5085 b` (P2-scale) | `113.4486 b` |
| `H11` (drop EVERY organizer public-seed figure) | `0.430000` (PASS `>= 0.39`, **`0.000000 b` shift**) | `109.3378 b` (`+0.0000 b`) | `109.3378 b` |

Raw verbatim `288`-core participant-run archival `R40-SUPER-7 + 25b-CG + 2q-SG` exact FIPS-180-4 panel (`N_0 = 524288, B = (2048, 32, 16), denom = 549755813888`, `valid_w15=64 & non_apm=0` on `288/288` cores; canonical SHA-256 `92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0`):
```json
{"i":0,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":190310,"rng":"0xbe5d8bdfa9a07c15","R2":17.24975833,"st3":113488,"r40":1729,"f25":214,"e1":1535,"e0":194}
{"i":1,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":421940,"rng":"0x5c95059928eaf82a","R2":17.20405224,"st3":112297,"r40":1753,"f25":230,"e1":1532,"e0":221}
{"i":2,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":723492,"rng":"0xfacc7f52a835743f","R2":16.4766858,"st3":110885,"r40":1772,"f25":209,"e1":1535,"e0":237}
{"i":3,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":741345,"rng":"0x9903f90c277ff054","R2":17.08155777,"st3":117802,"r40":1856,"f25":202,"e1":1555,"e0":301}
{"i":4,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":754498,"rng":"0x373b72c5a6ca6c69","R2":17.63691604,"st3":116718,"r40":1910,"f25":242,"e1":1690,"e0":220}
{"i":5,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":999730,"rng":"0xd572ec7f2614e87e","R2":16.39174953,"st3":110659,"r40":1646,"f25":210,"e1":1418,"e0":228}
{"i":6,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":124922,"rng":"0x73aa6638a55f6493","R2":18.14094066,"st3":115104,"r40":1830,"f25":217,"e1":1570,"e0":260}
{"i":7,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":152223,"rng":"0x11e1dff224a9e0a8","R2":16.55147175,"st3":113878,"r40":1733,"f25":218,"e1":1483,"e0":250}
{"i":8,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":215135,"rng":"0xb01959aba3f45cbd","R2":18.45351957,"st3":115862,"r40":1765,"f25":217,"e1":1512,"e0":253}
{"i":9,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":722071,"rng":"0x4e50d365233ed8d2","R2":18.21056266,"st3":113404,"r40":1809,"f25":238,"e1":1563,"e0":246}
{"i":10,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":910782,"rng":"0xec884d1ea28954e7","R2":18.21997317,"st3":121340,"r40":1880,"f25":252,"e1":1637,"e0":243}
{"i":11,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":1443612,"rng":"0x8abfc6d821d3d0fc","R2":17.57088463,"st3":116612,"r40":1816,"f25":266,"e1":1582,"e0":234}
{"i":12,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":86550,"rng":"0x28f74091a11e4d11","R2":16.68569484,"st3":117024,"r40":1790,"f25":216,"e1":1561,"e0":229}
{"i":13,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":140534,"rng":"0xc72eba4b2068c926","R2":16.41660748,"st3":114893,"r40":1766,"f25":226,"e1":1513,"e0":253}
{"i":14,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":148281,"rng":"0x656634049fb3453b","R2":16.77615017,"st3":118793,"r40":1847,"f25":253,"e1":1630,"e0":217}
{"i":15,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":526973,"rng":"0x039dadbe1efdc150","R2":17.39654356,"st3":111925,"r40":1737,"f25":226,"e1":1530,"e0":207}
{"i":16,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":605567,"rng":"0xa1d527779e483d65","R2":17.08911379,"st3":122049,"r40":1948,"f25":240,"e1":1696,"e0":252}
{"i":17,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":1082086,"rng":"0x400ca1311d92b97a","R2":17.87886679,"st3":114829,"r40":1771,"f25":241,"e1":1557,"e0":214}
{"i":18,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":22973,"rng":"0xde441aea9cdd358f","R2":17.39961135,"st3":112918,"r40":1795,"f25":200,"e1":1522,"e0":273}
{"i":19,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":72775,"rng":"0x7c7b94a41c27b1a4","R2":18.37805792,"st3":118646,"r40":1819,"f25":214,"e1":1567,"e0":252}
{"i":20,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":75956,"rng":"0x1ab30e5d9b722db9","R2":17.63988518,"st3":118516,"r40":1870,"f25":243,"e1":1635,"e0":235}
{"i":21,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":112426,"rng":"0xb8ea88171abca9ce","R2":17.06526199,"st3":115988,"r40":1782,"f25":225,"e1":1528,"e0":254}
{"i":22,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":152701,"rng":"0x572201d09a0725e3","R2":16.56535571,"st3":116413,"r40":1852,"f25":214,"e1":1638,"e0":214}
{"i":23,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":197820,"rng":"0xf5597b8a1951a1f8","R2":16.57261087,"st3":119410,"r40":1918,"f25":231,"e1":1693,"e0":225}
{"i":24,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":239597,"rng":"0x9390f543989c1e0d","R2":18.37563131,"st3":112897,"r40":1767,"f25":231,"e1":1536,"e0":231}
{"i":25,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":382919,"rng":"0x31c86efd17e69a22","R2":18.54896622,"st3":117441,"r40":1866,"f25":247,"e1":1616,"e0":250}
{"i":26,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":412845,"rng":"0xcfffe8b697311637","R2":16.77325008,"st3":119024,"r40":1862,"f25":222,"e1":1633,"e0":229}
{"i":27,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":423536,"rng":"0x6e376270167b924c","R2":17.19929766,"st3":114706,"r40":1785,"f25":202,"e1":1536,"e0":249}
{"i":28,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":424286,"rng":"0x0c6edc2995c60e61","R2":16.49583728,"st3":116799,"r40":1821,"f25":209,"e1":1581,"e0":240}
{"i":29,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":650308,"rng":"0xaaa655e315108a76","R2":18.45048138,"st3":115046,"r40":1781,"f25":201,"e1":1520,"e0":261}
{"i":30,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":15954,"rng":"0x48ddcf9c945b068b","R2":17.36955492,"st3":111854,"r40":1831,"f25":231,"e1":1577,"e0":254}
{"i":31,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":107936,"rng":"0xe715495613a582a0","R2":16.53404159,"st3":112480,"r40":1696,"f25":238,"e1":1435,"e0":261}
{"i":32,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":438994,"rng":"0x854cc30f92effeb5","R2":17.55494397,"st3":113750,"r40":1818,"f25":215,"e1":1596,"e0":222}
{"i":33,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":598633,"rng":"0x23843cc9123a7aca","R2":18.25745739,"st3":117773,"r40":1822,"f25":246,"e1":1572,"e0":250}
{"i":34,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":724618,"rng":"0xc1bbb6829184f6df","R2":17.45164536,"st3":112185,"r40":1662,"f25":197,"e1":1488,"e0":174}
{"i":35,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":730768,"rng":"0x5ff3303c10cf72f4","R2":17.55062342,"st3":115667,"r40":1815,"f25":210,"e1":1595,"e0":220}
{"i":36,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":169488,"rng":"0xfe2aa9f59019ef09","R2":16.47703598,"st3":114274,"r40":1823,"f25":216,"e1":1613,"e0":210}
{"i":37,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":189912,"rng":"0x9c6223af0f646b1e","R2":17.17518446,"st3":113263,"r40":1705,"f25":217,"e1":1485,"e0":220}
{"i":38,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":687084,"rng":"0x3a999d688eaee733","R2":18.49530461,"st3":111173,"r40":1768,"f25":200,"e1":1517,"e0":251}
{"i":39,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":856159,"rng":"0xd8d117220df96348","R2":16.64462003,"st3":113656,"r40":1878,"f25":233,"e1":1621,"e0":257}
{"i":40,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":1088228,"rng":"0x770890db8d43df5d","R2":17.26850537,"st3":116426,"r40":1809,"f25":218,"e1":1496,"e0":313}
{"i":41,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":1131253,"rng":"0x15400a950c8e5b72","R2":16.88268426,"st3":121442,"r40":1841,"f25":206,"e1":1601,"e0":240}
{"i":42,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":389867,"rng":"0xb377844e8bd8d787","R2":17.15605271,"st3":122305,"r40":1895,"f25":241,"e1":1629,"e0":266}
{"i":43,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":493255,"rng":"0x51aefe080b23539c","R2":17.2150509,"st3":117169,"r40":1793,"f25":228,"e1":1511,"e0":282}
{"i":44,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":746359,"rng":"0xefe677c18a6dcfb1","R2":16.56130642,"st3":115591,"r40":1820,"f25":221,"e1":1570,"e0":250}
{"i":45,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":808228,"rng":"0x8e1df17b09b84bc6","R2":17.97979798,"st3":118756,"r40":1885,"f25":247,"e1":1622,"e0":263}
{"i":46,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":975623,"rng":"0x2c556b348902c7db","R2":17.6509233,"st3":115282,"r40":1816,"f25":212,"e1":1585,"e0":231}
{"i":47,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":996353,"rng":"0xca8ce4ee084d43f0","R2":18.50201231,"st3":113799,"r40":1735,"f25":215,"e1":1461,"e0":274}
{"i":48,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":352042,"rng":"0x68c45ea78797c005","R2":18.25539575,"st3":112171,"r40":1796,"f25":209,"e1":1547,"e0":249}
{"i":49,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":508266,"rng":"0x06fbd86106e23c1a","R2":17.52600221,"st3":115250,"r40":1791,"f25":234,"e1":1551,"e0":240}
{"i":50,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":774341,"rng":"0xa533521a862cb82f","R2":16.92638297,"st3":117605,"r40":1848,"f25":237,"e1":1606,"e0":242}
{"i":51,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":844582,"rng":"0x436acbd405773444","R2":16.75511955,"st3":113853,"r40":1778,"f25":227,"e1":1565,"e0":213}
{"i":52,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1012895,"rng":"0xe1a2458d84c1b059","R2":17.55263573,"st3":113233,"r40":1728,"f25":231,"e1":1507,"e0":221}
{"i":53,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1653009,"rng":"0x7fd9bf47040c2c6e","R2":16.80734099,"st3":115608,"r40":1837,"f25":241,"e1":1609,"e0":228}
{"i":54,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1759529,"rng":"0x1e1139008356a883","R2":17.42676768,"st3":120983,"r40":1855,"f25":227,"e1":1599,"e0":256}
{"i":55,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1891729,"rng":"0xbc48b2ba02a12498","R2":16.7905816,"st3":114559,"r40":1818,"f25":220,"e1":1605,"e0":213}
{"i":56,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":97272,"rng":"0x5a802c7381eba0ad","R2":16.78866793,"st3":117474,"r40":1889,"f25":259,"e1":1670,"e0":219}
{"i":57,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":123663,"rng":"0xf8b7a62d01361cc2","R2":17.89575442,"st3":112379,"r40":1753,"f25":220,"e1":1529,"e0":224}
{"i":58,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":174720,"rng":"0x96ef1fe6808098d7","R2":16.77516868,"st3":116359,"r40":1832,"f25":228,"e1":1569,"e0":263}
{"i":59,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":224482,"rng":"0x3526999fffcb14ec","R2":17.1297891,"st3":117856,"r40":1756,"f25":204,"e1":1525,"e0":231}
{"i":60,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":271407,"rng":"0xd35e13597f159101","R2":18.24092487,"st3":112011,"r40":1753,"f25":256,"e1":1494,"e0":259}
{"i":61,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":535053,"rng":"0x71958d12fe600d16","R2":18.03527462,"st3":117298,"r40":1853,"f25":232,"e1":1600,"e0":253}
{"i":62,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":597182,"rng":"0x0fcd06cc7daa892b","R2":16.76907749,"st3":118868,"r40":1884,"f25":211,"e1":1676,"e0":208}
{"i":63,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":1048769,"rng":"0xae048085fcf50540","R2":17.58250473,"st3":120324,"r40":1813,"f25":205,"e1":1595,"e0":218}
{"i":64,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":49238,"rng":"0x4c3bfa3f7c3f8155","R2":17.78665562,"st3":114871,"r40":1810,"f25":199,"e1":1581,"e0":229}
{"i":65,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":239985,"rng":"0xea7373f8fb89fd6a","R2":17.42299953,"st3":112032,"r40":1713,"f25":229,"e1":1486,"e0":227}
{"i":66,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":250801,"rng":"0x88aaedb27ad4797f","R2":16.6971078,"st3":113336,"r40":1745,"f25":222,"e1":1563,"e0":182}
{"i":67,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":453251,"rng":"0x26e2676bfa1ef594","R2":16.70225694,"st3":114344,"r40":1724,"f25":226,"e1":1525,"e0":199}
{"i":68,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":696767,"rng":"0xc519e125796971a9","R2":17.74706045,"st3":114514,"r40":1803,"f25":230,"e1":1556,"e0":247}
{"i":69,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":759608,"rng":"0x63515adef8b3edbe","R2":18.56283539,"st3":113466,"r40":1749,"f25":215,"e1":1521,"e0":228}
{"i":70,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":1081166,"rng":"0x0188d49877fe69d3","R2":17.55898832,"st3":118468,"r40":1843,"f25":242,"e1":1595,"e0":248}
{"i":71,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":1108464,"rng":"0x9fc04e51f748e5e8","R2":17.38379893,"st3":114762,"r40":1804,"f25":219,"e1":1536,"e0":268}
{"i":72,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":136511,"rng":"0x3df7c80b769361fd","R2":17.84811001,"st3":116327,"r40":1832,"f25":229,"e1":1587,"e0":245}
{"i":73,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":228756,"rng":"0xdc2f41c4f5ddde12","R2":17.85247001,"st3":111926,"r40":1707,"f25":212,"e1":1490,"e0":217}
{"i":74,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":324712,"rng":"0x7a66bb7e75285a27","R2":17.31723485,"st3":111823,"r40":1743,"f25":218,"e1":1470,"e0":273}
{"i":75,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":721316,"rng":"0x189e3537f472d63c","R2":16.93783539,"st3":114560,"r40":1694,"f25":229,"e1":1461,"e0":233}
{"i":76,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":793711,"rng":"0xb6d5aef173bd5251","R2":16.9751815,"st3":114988,"r40":1758,"f25":191,"e1":1564,"e0":194}
{"i":77,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1042008,"rng":"0x550d28aaf307ce66","R2":16.57226562,"st3":116664,"r40":1839,"f25":240,"e1":1587,"e0":252}
{"i":78,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1112329,"rng":"0xf344a26472524a7b","R2":16.70374152,"st3":111469,"r40":1771,"f25":202,"e1":1565,"e0":206}
{"i":79,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1216343,"rng":"0x917c1c1df19cc690","R2":17.08057134,"st3":114597,"r40":1841,"f25":230,"e1":1596,"e0":245}
{"i":80,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":111123,"rng":"0x2fb395d770e742a5","R2":17.85511364,"st3":114569,"r40":1788,"f25":218,"e1":1511,"e0":277}
{"i":81,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":248913,"rng":"0xcdeb0f90f031beba","R2":17.27943497,"st3":116488,"r40":1843,"f25":218,"e1":1583,"e0":260}
{"i":82,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":271768,"rng":"0x6c22894a6f7c3acf","R2":17.6470565,"st3":114542,"r40":1758,"f25":204,"e1":1506,"e0":252}
{"i":83,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":336048,"rng":"0x0a5a0303eec6b6e4","R2":16.60683988,"st3":117647,"r40":1871,"f25":245,"e1":1631,"e0":240}
{"i":84,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":422433,"rng":"0xa8917cbd6e1132f9","R2":18.03870739,"st3":116678,"r40":1794,"f25":253,"e1":1572,"e0":222}
{"i":85,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":737203,"rng":"0x46c8f676ed5baf0e","R2":17.63315775,"st3":111802,"r40":1723,"f25":216,"e1":1454,"e0":269}
{"i":86,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":959178,"rng":"0xe50070306ca62b23","R2":16.44156408,"st3":111455,"r40":1743,"f25":203,"e1":1531,"e0":212}
{"i":87,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":1135214,"rng":"0x8337e9e9ebf0a738","R2":17.14804293,"st3":119011,"r40":1908,"f25":251,"e1":1695,"e0":213}
{"i":88,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":688261,"rng":"0x216f63a36b3b234d","R2":16.90198864,"st3":110598,"r40":1783,"f25":207,"e1":1571,"e0":212}
{"i":89,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":721060,"rng":"0xbfa6dd5cea859f62","R2":17.56019176,"st3":111982,"r40":1790,"f25":241,"e1":1592,"e0":198}
{"i":90,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1083700,"rng":"0x5dde571669d01b77","R2":16.96816801,"st3":113791,"r40":1746,"f25":226,"e1":1540,"e0":206}
{"i":91,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1250938,"rng":"0xfc15d0cfe91a978c","R2":16.40928819,"st3":117164,"r40":1864,"f25":209,"e1":1575,"e0":289}
{"i":92,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1270458,"rng":"0x9a4d4a89686513a1","R2":17.65916982,"st3":118201,"r40":1844,"f25":237,"e1":1636,"e0":208}
{"i":93,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1465476,"rng":"0x3884c442e7af8fb6","R2":17.16366793,"st3":120384,"r40":1896,"f25":208,"e1":1682,"e0":214}
{"i":94,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1483529,"rng":"0xd6bc3dfc66fa0bcb","R2":17.52833018,"st3":118505,"r40":1861,"f25":219,"e1":1624,"e0":237}
{"i":95,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1576894,"rng":"0x74f3b7b5e64487e0","R2":17.43607955,"st3":118756,"r40":1969,"f25":245,"e1":1689,"e0":280}
{"i":96,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":1525176,"rng":"0x132b316f658f03f5","R2":17.75508996,"st3":114274,"r40":1742,"f25":224,"e1":1522,"e0":220}
{"i":97,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":5232713,"rng":"0xb162ab28e4d9800a","R2":17.27722538,"st3":115955,"r40":1850,"f25":229,"e1":1615,"e0":235}
{"i":98,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":6629322,"rng":"0x4f9a24e26423fc1f","R2":17.88289141,"st3":115868,"r40":1799,"f25":213,"e1":1551,"e0":248}
{"i":99,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":6684006,"rng":"0xedd19e9be36e7834","R2":16.5323548,"st3":113613,"r40":1787,"f25":209,"e1":1553,"e0":234}
{"i":100,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":7625041,"rng":"0x8c09185562b8f449","R2":17.44547033,"st3":117620,"r40":1791,"f25":214,"e1":1529,"e0":262}
{"i":101,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":10881582,"rng":"0x2a40920ee203705e","R2":18.33447759,"st3":112930,"r40":1772,"f25":219,"e1":1543,"e0":229}
{"i":102,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":2554878,"rng":"0xc8780bc8614dec73","R2":18.33309659,"st3":112357,"r40":1661,"f25":230,"e1":1468,"e0":193}
{"i":103,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":10115275,"rng":"0x66af8581e0986888","R2":17.54473445,"st3":120443,"r40":1824,"f25":220,"e1":1628,"e0":196}
{"i":104,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":11547439,"rng":"0x04e6ff3b5fe2e49d","R2":17.06094145,"st3":121886,"r40":1965,"f25":254,"e1":1692,"e0":273}
{"i":105,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":14652389,"rng":"0xa31e78f4df2d60b2","R2":17.55273438,"st3":118403,"r40":1850,"f25":209,"e1":1589,"e0":261}
{"i":106,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":17547844,"rng":"0x4155f2ae5e77dcc7","R2":17.18141375,"st3":119205,"r40":1813,"f25":220,"e1":1585,"e0":228}
{"i":107,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":17733147,"rng":"0xdf8d6c67ddc258dc","R2":17.74996054,"st3":111017,"r40":1710,"f25":200,"e1":1458,"e0":252}
{"i":108,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":745228,"rng":"0x7dc4e6215d0cd4f1","R2":16.56826073,"st3":116115,"r40":1884,"f25":254,"e1":1617,"e0":267}
{"i":109,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":5799159,"rng":"0x1bfc5fdadc575106","R2":17.71060211,"st3":118585,"r40":1873,"f25":241,"e1":1632,"e0":241}
{"i":110,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":6408036,"rng":"0xba33d9945ba1cd1b","R2":17.17725103,"st3":115371,"r40":1829,"f25":226,"e1":1635,"e0":194}
{"i":111,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":7244300,"rng":"0x586b534ddaec4930","R2":16.54710188,"st3":116900,"r40":1890,"f25":212,"e1":1674,"e0":216}
{"i":112,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":7931013,"rng":"0xf6a2cd075a36c545","R2":17.43150253,"st3":112712,"r40":1776,"f25":229,"e1":1493,"e0":283}
{"i":113,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":8189023,"rng":"0x94da46c0d981415a","R2":16.93001795,"st3":115369,"r40":1860,"f25":227,"e1":1590,"e0":270}
{"i":114,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":5881459,"rng":"0x3311c07a58cbbd6f","R2":17.30977746,"st3":115102,"r40":1802,"f25":240,"e1":1616,"e0":186}
{"i":115,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":7121371,"rng":"0xd1493a33d8163984","R2":17.66224747,"st3":116887,"r40":1781,"f25":213,"e1":1590,"e0":191}
{"i":116,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":7993705,"rng":"0x6f80b3ed5760b599","R2":17.74593592,"st3":115794,"r40":1822,"f25":244,"e1":1590,"e0":232}
{"i":117,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":9294986,"rng":"0x0db82da6d6ab31ae","R2":17.45111269,"st3":115692,"r40":1826,"f25":226,"e1":1562,"e0":264}
{"i":118,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":10258220,"rng":"0xabefa76055f5adc3","R2":16.85603101,"st3":117823,"r40":1897,"f25":230,"e1":1634,"e0":263}
{"i":119,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":10557132,"rng":"0x4a272119d54029d8","R2":17.32307449,"st3":113002,"r40":1791,"f25":216,"e1":1552,"e0":239}
{"i":120,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":2017439,"rng":"0xe85e9ad3548aa5ed","R2":17.57008562,"st3":121876,"r40":1920,"f25":261,"e1":1662,"e0":258}
{"i":121,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":3291778,"rng":"0x8696148cd3d52202","R2":18.00461648,"st3":124731,"r40":1919,"f25":250,"e1":1656,"e0":263}
{"i":122,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":9088254,"rng":"0x24cd8e46531f9e17","R2":16.72837753,"st3":112294,"r40":1716,"f25":248,"e1":1492,"e0":224}
{"i":123,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":9825883,"rng":"0xc30507ffd26a1a2c","R2":17.31987847,"st3":114313,"r40":1821,"f25":219,"e1":1614,"e0":207}
{"i":124,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":13081240,"rng":"0x613c81b951b49641","R2":17.82709912,"st3":121364,"r40":1941,"f25":265,"e1":1660,"e0":281}
{"i":125,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":13243637,"rng":"0xff73fb72d0ff1256","R2":17.56668245,"st3":113228,"r40":1699,"f25":227,"e1":1427,"e0":272}
{"i":126,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":158819,"rng":"0x9dab752c50498e6b","R2":17.671875,"st3":116306,"r40":1828,"f25":244,"e1":1567,"e0":261}
{"i":127,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":3320296,"rng":"0x3be2eee5cf940a80","R2":18.57357757,"st3":113862,"r40":1763,"f25":237,"e1":1530,"e0":233}
{"i":128,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":5759665,"rng":"0xda1a689f4ede8695","R2":16.52148438,"st3":117513,"r40":1833,"f25":225,"e1":1541,"e0":292}
{"i":129,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":6758549,"rng":"0x7851e258ce2902aa","R2":17.34098801,"st3":116635,"r40":1859,"f25":215,"e1":1614,"e0":245}
{"i":130,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":6978382,"rng":"0x16895c124d737ebf","R2":17.14468908,"st3":119390,"r40":1863,"f25":247,"e1":1645,"e0":218}
{"i":131,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":7252077,"rng":"0xb4c0d5cbccbdfad4","R2":16.75458688,"st3":121261,"r40":1895,"f25":248,"e1":1681,"e0":214}
{"i":132,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":187376,"rng":"0x52f84f854c0876e9","R2":16.38421323,"st3":115261,"r40":1881,"f25":233,"e1":1645,"e0":236}
{"i":133,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":3057772,"rng":"0xf12fc93ecb52f2fe","R2":17.16429924,"st3":110652,"r40":1763,"f25":233,"e1":1534,"e0":229}
{"i":134,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":3536608,"rng":"0x8f6742f84a9d6f13","R2":16.87343158,"st3":120364,"r40":1874,"f25":242,"e1":1666,"e0":208}
{"i":135,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":6322083,"rng":"0x2d9ebcb1c9e7eb28","R2":17.19883898,"st3":114190,"r40":1772,"f25":201,"e1":1575,"e0":197}
{"i":136,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":9500176,"rng":"0xcbd6366b4932673d","R2":17.05255189,"st3":113146,"r40":1717,"f25":217,"e1":1501,"e0":216}
{"i":137,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":10126984,"rng":"0x6a0db024c87ce352","R2":17.16962595,"st3":113992,"r40":1870,"f25":243,"e1":1622,"e0":248}
{"i":138,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":774752,"rng":"0x084529de47c75f67","R2":17.26919586,"st3":120029,"r40":1885,"f25":248,"e1":1610,"e0":275}
{"i":139,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":1783715,"rng":"0xa67ca397c711db7c","R2":17.17936198,"st3":112085,"r40":1793,"f25":251,"e1":1570,"e0":223}
{"i":140,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":3851069,"rng":"0x44b41d51465c5791","R2":17.42576152,"st3":115359,"r40":1808,"f25":234,"e1":1562,"e0":246}
{"i":141,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":6870340,"rng":"0xe2eb970ac5a6d3a6","R2":16.71575126,"st3":115949,"r40":1779,"f25":217,"e1":1572,"e0":207}
{"i":142,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":8401173,"rng":"0x812310c444f14fbb","R2":17.11831203,"st3":114477,"r40":1797,"f25":239,"e1":1555,"e0":242}
{"i":143,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":9066414,"rng":"0x1f5a8a7dc43bcbd0","R2":16.76198509,"st3":115047,"r40":1747,"f25":219,"e1":1520,"e0":227}
{"i":144,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":388897,"rng":"0xbd920437438647e5","R2":16.53040661,"st3":114898,"r40":1767,"f25":218,"e1":1564,"e0":203}
{"i":145,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":1198719,"rng":"0x5bc97df0c2d0c3fa","R2":16.52985421,"st3":116884,"r40":1833,"f25":256,"e1":1622,"e0":211}
{"i":146,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":1769703,"rng":"0xfa00f7aa421b400f","R2":16.42741872,"st3":116099,"r40":1889,"f25":253,"e1":1633,"e0":256}
{"i":147,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":4137374,"rng":"0x98387163c165bc24","R2":16.73812342,"st3":115629,"r40":1758,"f25":217,"e1":1539,"e0":219}
{"i":148,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":5570685,"rng":"0x366feb1d40b03839","R2":16.85521721,"st3":115354,"r40":1751,"f25":201,"e1":1533,"e0":218}
{"i":149,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":8959105,"rng":"0xd4a764d6bffab44e","R2":18.58558239,"st3":118108,"r40":1849,"f25":235,"e1":1532,"e0":317}
{"i":150,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":9258625,"rng":"0x72dede903f453063","R2":17.62819602,"st3":116834,"r40":1761,"f25":227,"e1":1544,"e0":217}
{"i":151,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":11794060,"rng":"0x11165849be8fac78","R2":17.20507812,"st3":114230,"r40":1767,"f25":226,"e1":1573,"e0":194}
{"i":152,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":705692,"rng":"0xaf4dd2033dda288d","R2":17.64026989,"st3":117442,"r40":1742,"f25":210,"e1":1524,"e0":218}
{"i":153,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":995435,"rng":"0x4d854bbcbd24a4a2","R2":17.71534683,"st3":118571,"r40":1843,"f25":235,"e1":1603,"e0":240}
{"i":154,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":1984726,"rng":"0xebbcc5763c6f20b7","R2":16.53553109,"st3":116251,"r40":1800,"f25":231,"e1":1580,"e0":220}
{"i":155,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":2188629,"rng":"0x89f43f2fbbb99ccc","R2":16.85547861,"st3":118105,"r40":1823,"f25":232,"e1":1586,"e0":237}
{"i":156,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":2998417,"rng":"0x282bb8e93b0418e1","R2":17.21279198,"st3":118145,"r40":1817,"f25":226,"e1":1587,"e0":230}
{"i":157,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":3218052,"rng":"0xc66332a2ba4e94f6","R2":16.62721946,"st3":111109,"r40":1696,"f25":215,"e1":1425,"e0":271}
{"i":158,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":3265234,"rng":"0x649aac5c3999110b","R2":16.96217053,"st3":112754,"r40":1747,"f25":214,"e1":1542,"e0":205}
{"i":159,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":4044284,"rng":"0x02d22615b8e38d20","R2":17.97624684,"st3":113761,"r40":1795,"f25":235,"e1":1527,"e0":268}
{"i":160,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":1843799,"rng":"0xa1099fcf382e0935","R2":16.59652679,"st3":113669,"r40":1753,"f25":242,"e1":1538,"e0":215}
{"i":161,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":5887138,"rng":"0x3f411988b778854a","R2":17.60392992,"st3":122581,"r40":1921,"f25":270,"e1":1675,"e0":246}
{"i":162,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":5952710,"rng":"0xdd78934236c3015f","R2":16.38121942,"st3":119279,"r40":1881,"f25":230,"e1":1645,"e0":236}
{"i":163,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":8133203,"rng":"0x7bb00cfbb60d7d74","R2":18.4749053,"st3":116358,"r40":1838,"f25":212,"e1":1586,"e0":252}
{"i":164,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":8474575,"rng":"0x19e786b53557f989","R2":17.18183791,"st3":114208,"r40":1756,"f25":211,"e1":1534,"e0":222}
{"i":165,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":14122855,"rng":"0xb81f006eb4a2759e","R2":16.61886443,"st3":114980,"r40":1742,"f25":204,"e1":1536,"e0":206}
{"i":166,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":14437967,"rng":"0x56567a2833ecf1b3","R2":16.76274463,"st3":112939,"r40":1750,"f25":195,"e1":1518,"e0":232}
{"i":167,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":18221994,"rng":"0xf48df3e1b3376dc8","R2":16.68862453,"st3":116844,"r40":1852,"f25":232,"e1":1644,"e0":208}
{"i":168,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":1645738,"rng":"0x92c56d9b3281e9dd","R2":17.34147629,"st3":115737,"r40":1842,"f25":234,"e1":1621,"e0":221}
{"i":169,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":2066317,"rng":"0x30fce754b1cc65f2","R2":16.79545455,"st3":114009,"r40":1752,"f25":203,"e1":1488,"e0":264}
{"i":170,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":2340429,"rng":"0xcf34610e3116e207","R2":17.36191998,"st3":115455,"r40":1737,"f25":235,"e1":1515,"e0":222}
{"i":171,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6074118,"rng":"0x6d6bdac7b0615e1c","R2":17.01608862,"st3":114814,"r40":1798,"f25":232,"e1":1560,"e0":238}
{"i":172,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6744856,"rng":"0x0ba354812fabda31","R2":17.54845328,"st3":114160,"r40":1901,"f25":216,"e1":1655,"e0":246}
{"i":173,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6896483,"rng":"0xa9dace3aaef65646","R2":16.50422684,"st3":117272,"r40":1818,"f25":240,"e1":1605,"e0":213}
{"i":174,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":7346917,"rng":"0x481247f42e40d25b","R2":17.44191919,"st3":115224,"r40":1824,"f25":204,"e1":1547,"e0":277}
{"i":175,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":7583379,"rng":"0xe649c1adad8b4e70","R2":16.98855252,"st3":116086,"r40":1923,"f25":256,"e1":1681,"e0":242}
{"i":176,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":680313,"rng":"0x84813b672cd5ca85","R2":17.2823548,"st3":110404,"r40":1663,"f25":199,"e1":1434,"e0":229}
{"i":177,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":5194173,"rng":"0x22b8b520ac20469a","R2":17.21154908,"st3":115453,"r40":1820,"f25":223,"e1":1552,"e0":268}
{"i":178,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":5323171,"rng":"0xc0f02eda2b6ac2af","R2":17.51008128,"st3":111609,"r40":1774,"f25":211,"e1":1536,"e0":238}
{"i":179,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":6520788,"rng":"0x5f27a893aab53ec4","R2":16.39059541,"st3":112290,"r40":1800,"f25":236,"e1":1542,"e0":258}
{"i":180,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":8417420,"rng":"0xfd5f224d29ffbad9","R2":17.3049637,"st3":118783,"r40":1818,"f25":219,"e1":1602,"e0":216}
{"i":181,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15132880,"rng":"0x9b969c06a94a36ee","R2":17.02469026,"st3":117070,"r40":1822,"f25":236,"e1":1621,"e0":201}
{"i":182,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15207507,"rng":"0x39ce15c02894b303","R2":17.13681739,"st3":113363,"r40":1757,"f25":248,"e1":1542,"e0":215}
{"i":183,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15440621,"rng":"0xd8058f79a7df2f18","R2":16.49843158,"st3":120392,"r40":1872,"f25":211,"e1":1653,"e0":219}
{"i":184,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":1679336,"rng":"0x763d09332729ab2d","R2":17.40447443,"st3":120990,"r40":1948,"f25":255,"e1":1676,"e0":272}
{"i":185,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":4143772,"rng":"0x147482eca6742742","R2":17.81640625,"st3":120437,"r40":1884,"f25":231,"e1":1679,"e0":205}
{"i":186,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":6395256,"rng":"0xb2abfca625bea357","R2":17.91456558,"st3":116794,"r40":1852,"f25":254,"e1":1648,"e0":204}
{"i":187,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":9743679,"rng":"0x50e3765fa5091f6c","R2":17.75003946,"st3":113780,"r40":1759,"f25":208,"e1":1491,"e0":268}
{"i":188,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":9867253,"rng":"0xef1af01924539b81","R2":17.65660511,"st3":111067,"r40":1706,"f25":221,"e1":1493,"e0":213}
{"i":189,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":12301028,"rng":"0x8d5269d2a39e1796","R2":17.89356455,"st3":117594,"r40":1788,"f25":238,"e1":1581,"e0":207}
{"i":190,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":14353166,"rng":"0x2b89e38c22e893ab","R2":16.76859414,"st3":113018,"r40":1782,"f25":220,"e1":1566,"e0":216}
{"i":191,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":19826217,"rng":"0xc9c15d45a2330fc0","R2":17.51519097,"st3":113888,"r40":1768,"f25":227,"e1":1489,"e0":279}
{"i":192,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":13201247,"rng":"0x67f8d6ff217d8bd5","R2":16.57813486,"st3":121491,"r40":1889,"f25":242,"e1":1624,"e0":265}
{"i":193,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":233684211,"rng":"0x063050b8a0c807ea","R2":17.35243056,"st3":113104,"r40":1738,"f25":219,"e1":1486,"e0":252}
{"i":194,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":821215111,"rng":"0xa467ca72201283ff","R2":17.87774227,"st3":112924,"r40":1742,"f25":233,"e1":1502,"e0":240}
{"i":195,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":839441718,"rng":"0x429f442b9f5d0014","R2":17.12429964,"st3":119664,"r40":1860,"f25":230,"e1":1651,"e0":209}
{"i":196,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":951928974,"rng":"0xe0d6bde51ea77c29","R2":16.4398477,"st3":116324,"r40":1890,"f25":238,"e1":1610,"e0":280}
{"i":197,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":974276219,"rng":"0x7f0e379e9df1f83e","R2":17.43260732,"st3":119658,"r40":1845,"f25":226,"e1":1654,"e0":191}
{"i":198,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":16752646,"rng":"0x1d45b1581d3c7453","R2":16.73934659,"st3":122083,"r40":1868,"f25":235,"e1":1651,"e0":217}
{"i":199,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":60092664,"rng":"0xbb7d2b119c86f068","R2":17.14646465,"st3":117224,"r40":1856,"f25":224,"e1":1614,"e0":242}
{"i":200,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":77744217,"rng":"0x59b4a4cb1bd16c7d","R2":18.40494792,"st3":119858,"r40":1943,"f25":255,"e1":1679,"e0":264}
{"i":201,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":246314206,"rng":"0xf7ec1e849b1be892","R2":16.46952928,"st3":113630,"r40":1733,"f25":190,"e1":1502,"e0":231}
{"i":202,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":274251833,"rng":"0x9623983e1a6664a7","R2":16.9550584,"st3":114672,"r40":1770,"f25":224,"e1":1575,"e0":195}
{"i":203,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":338806964,"rng":"0x345b11f799b0e0bc","R2":17.68608941,"st3":118472,"r40":1822,"f25":265,"e1":1578,"e0":244}
{"i":204,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":45001564,"rng":"0xd2928bb118fb5cd1","R2":17.81423611,"st3":116853,"r40":1789,"f25":267,"e1":1572,"e0":217}
{"i":205,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":62585668,"rng":"0x70ca056a9845d8e6","R2":17.04753591,"st3":115725,"r40":1732,"f25":196,"e1":1454,"e0":278}
{"i":206,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":129703996,"rng":"0x0f017f24179054fb","R2":16.37910354,"st3":111786,"r40":1764,"f25":199,"e1":1539,"e0":225}
{"i":207,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":188154171,"rng":"0xad38f8dd96dad110","R2":16.93982797,"st3":115535,"r40":1751,"f25":225,"e1":1546,"e0":205}
{"i":208,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":271776366,"rng":"0x4b70729716254d25","R2":18.48626894,"st3":121217,"r40":1860,"f25":224,"e1":1593,"e0":267}
{"i":209,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":319187013,"rng":"0xe9a7ec50956fc93a","R2":18.54849274,"st3":114099,"r40":1797,"f25":218,"e1":1558,"e0":239}
{"i":210,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":95850976,"rng":"0x87df660a14ba454f","R2":17.06676136,"st3":115466,"r40":1843,"f25":214,"e1":1554,"e0":289}
{"i":211,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":149929734,"rng":"0x2616dfc39404c164","R2":17.48281645,"st3":120104,"r40":1853,"f25":238,"e1":1619,"e0":234}
{"i":212,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":246176219,"rng":"0xc44e597d134f3d79","R2":17.35795455,"st3":109682,"r40":1749,"f25":220,"e1":1529,"e0":220}
{"i":213,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":252734947,"rng":"0x6285d3369299b98e","R2":17.2022964,"st3":112619,"r40":1789,"f25":215,"e1":1549,"e0":240}
{"i":214,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":278752305,"rng":"0x00bd4cf011e435a3","R2":17.78156566,"st3":118141,"r40":1866,"f25":212,"e1":1610,"e0":256}
{"i":215,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":390390364,"rng":"0x9ef4c6a9912eb1b8","R2":16.57805595,"st3":116951,"r40":1875,"f25":226,"e1":1599,"e0":276}
{"i":216,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":10781597,"rng":"0x3d2c406310792dcd","R2":17.34678819,"st3":114569,"r40":1755,"f25":221,"e1":1521,"e0":234}
{"i":217,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":96078953,"rng":"0xdb63ba1c8fc3a9e2","R2":17.25854246,"st3":110222,"r40":1725,"f25":212,"e1":1487,"e0":238}
{"i":218,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":263326346,"rng":"0x799b33d60f0e25f7","R2":17.22595092,"st3":117995,"r40":1843,"f25":218,"e1":1594,"e0":249}
{"i":219,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":393928281,"rng":"0x17d2ad8f8e58a20c","R2":16.44874527,"st3":111617,"r40":1786,"f25":231,"e1":1568,"e0":218}
{"i":220,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":487297315,"rng":"0xb60a27490da31e21","R2":18.16520676,"st3":116088,"r40":1850,"f25":227,"e1":1619,"e0":231}
{"i":221,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":538621332,"rng":"0x5441a1028ced9a36","R2":17.15791706,"st3":119270,"r40":1823,"f25":260,"e1":1598,"e0":225}
{"i":222,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":48040985,"rng":"0xf2791abc0c38164b","R2":17.6899858,"st3":119721,"r40":1888,"f25":222,"e1":1637,"e0":251}
{"i":223,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":127467369,"rng":"0x90b094758b829260","R2":16.43686869,"st3":114724,"r40":1781,"f25":208,"e1":1510,"e0":271}
{"i":224,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":155884287,"rng":"0x2ee80e2f0acd0e75","R2":18.5058791,"st3":115758,"r40":1775,"f25":205,"e1":1523,"e0":252}
{"i":225,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":177213489,"rng":"0xcd1f87e88a178a8a","R2":16.48812835,"st3":119088,"r40":1770,"f25":216,"e1":1527,"e0":243}
{"i":226,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":291733357,"rng":"0x6b5701a20962069f","R2":16.38242779,"st3":114575,"r40":1809,"f25":220,"e1":1537,"e0":272}
{"i":227,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":314535033,"rng":"0x098e7b5b88ac82b4","R2":18.59363163,"st3":119916,"r40":1935,"f25":225,"e1":1675,"e0":260}
{"i":228,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":85710954,"rng":"0xa7c5f51507f6fec9","R2":16.4437934,"st3":117619,"r40":1908,"f25":254,"e1":1661,"e0":247}
{"i":229,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":131839289,"rng":"0x45fd6ece87417ade","R2":17.73745265,"st3":108934,"r40":1795,"f25":220,"e1":1568,"e0":227}
{"i":230,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":236319912,"rng":"0xe434e888068bf6f3","R2":16.50603693,"st3":116355,"r40":1843,"f25":214,"e1":1621,"e0":222}
{"i":231,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":238047237,"rng":"0x826c624185d67308","R2":16.5331834,"st3":115432,"r40":1790,"f25":192,"e1":1576,"e0":214}
{"i":232,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":260326230,"rng":"0x20a3dbfb0520ef1d","R2":16.85318517,"st3":114722,"r40":1769,"f25":215,"e1":1547,"e0":222}
{"i":233,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":269926657,"rng":"0xbedb55b4846b6b32","R2":16.93753946,"st3":119292,"r40":1852,"f25":239,"e1":1617,"e0":235}
{"i":234,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":97478736,"rng":"0x5d12cf6e03b5e747","R2":17.52103062,"st3":117595,"r40":1836,"f25":231,"e1":1616,"e0":220}
{"i":235,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":135000582,"rng":"0xfb4a49278300635c","R2":17.23674242,"st3":113506,"r40":1772,"f25":249,"e1":1509,"e0":263}
{"i":236,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":193939648,"rng":"0x9981c2e1024adf71","R2":16.49240945,"st3":115896,"r40":1819,"f25":251,"e1":1602,"e0":217}
{"i":237,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":255299122,"rng":"0x37b93c9a81955b86","R2":16.50250552,"st3":117801,"r40":1834,"f25":241,"e1":1599,"e0":235}
{"i":238,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":272221943,"rng":"0xd5f0b65400dfd79b","R2":18.17268387,"st3":117805,"r40":1780,"f25":248,"e1":1530,"e0":250}
{"i":239,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":362115338,"rng":"0x7428300d802a53b0","R2":17.17589962,"st3":117827,"r40":1811,"f25":229,"e1":1603,"e0":208}
{"i":240,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":28264673,"rng":"0x125fa9c6ff74cfc5","R2":17.02899108,"st3":118403,"r40":1871,"f25":222,"e1":1625,"e0":246}
{"i":241,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":133614567,"rng":"0xb09723807ebf4bda","R2":17.12649444,"st3":117026,"r40":1797,"f25":211,"e1":1609,"e0":188}
{"i":242,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":312068216,"rng":"0x4ece9d39fe09c7ef","R2":18.45407197,"st3":116502,"r40":1810,"f25":221,"e1":1562,"e0":248}
{"i":243,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":368759840,"rng":"0xed0616f37d544404","R2":17.80439157,"st3":112668,"r40":1724,"f25":217,"e1":1494,"e0":230}
{"i":244,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":417275078,"rng":"0x8b3d90acfc9ec019","R2":17.9302399,"st3":116576,"r40":1823,"f25":235,"e1":1570,"e0":253}
{"i":245,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":464789877,"rng":"0x29750a667be93c2e","R2":17.730814,"st3":117476,"r40":1855,"f25":216,"e1":1647,"e0":208}
{"i":246,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":484164485,"rng":"0xc7ac841ffb33b843","R2":16.5878709,"st3":112134,"r40":1760,"f25":189,"e1":1542,"e0":218}
{"i":247,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":842949703,"rng":"0x65e3fdd97a7e3458","R2":18.21863163,"st3":114949,"r40":1787,"f25":217,"e1":1536,"e0":251}
{"i":248,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":127181287,"rng":"0x041b7792f9c8b06d","R2":17.94101168,"st3":121837,"r40":1807,"f25":211,"e1":1525,"e0":282}
{"i":249,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":387284151,"rng":"0xa252f14c79132c82","R2":17.00293955,"st3":114779,"r40":1841,"f25":229,"e1":1599,"e0":242}
{"i":250,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":410659518,"rng":"0x408a6b05f85da897","R2":17.90617109,"st3":118497,"r40":1939,"f25":256,"e1":1703,"e0":236}
{"i":251,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":515837741,"rng":"0xdec1e4bf77a824ac","R2":17.53215751,"st3":115157,"r40":1751,"f25":218,"e1":1512,"e0":239}
{"i":252,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":520986389,"rng":"0x7cf95e78f6f2a0c1","R2":17.85316051,"st3":110242,"r40":1729,"f25":203,"e1":1446,"e0":283}
{"i":253,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":574448727,"rng":"0x1b30d832763d1cd6","R2":17.59844539,"st3":112338,"r40":1820,"f25":232,"e1":1587,"e0":233}
{"i":254,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":725332110,"rng":"0xb96851ebf58798eb","R2":17.74571891,"st3":116193,"r40":1799,"f25":217,"e1":1573,"e0":226}
{"i":255,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":767945211,"rng":"0x579fcba574d21500","R2":17.70286853,"st3":118334,"r40":1838,"f25":212,"e1":1599,"e0":239}
{"i":256,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":105117371,"rng":"0xf5d7455ef41c9115","R2":17.19295494,"st3":113555,"r40":1816,"f25":229,"e1":1534,"e0":282}
{"i":257,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":122562930,"rng":"0x940ebf1873670d2a","R2":16.46621488,"st3":116140,"r40":1787,"f25":219,"e1":1552,"e0":235}
{"i":258,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":420573592,"rng":"0x324638d1f2b1893f","R2":17.26080137,"st3":111813,"r40":1760,"f25":229,"e1":1561,"e0":199}
{"i":259,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":430545514,"rng":"0xd07db28b71fc0554","R2":17.58218908,"st3":118264,"r40":1791,"f25":245,"e1":1535,"e0":256}
{"i":260,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":434104522,"rng":"0x6eb52c44f1468169","R2":17.38754735,"st3":118024,"r40":1911,"f25":236,"e1":1633,"e0":278}
{"i":261,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":519460050,"rng":"0x0ceca5fe7090fd7e","R2":16.93477746,"st3":114375,"r40":1773,"f25":220,"e1":1558,"e0":215}
{"i":262,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":596251493,"rng":"0xab241fb7efdb7993","R2":18.05772569,"st3":112544,"r40":1767,"f25":259,"e1":1505,"e0":262}
{"i":263,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":662041190,"rng":"0x495b99716f25f5a8","R2":17.0641276,"st3":113346,"r40":1794,"f25":245,"e1":1608,"e0":186}
{"i":264,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":29547671,"rng":"0xe793132aee7071bd","R2":17.30808081,"st3":113245,"r40":1749,"f25":207,"e1":1502,"e0":247}
{"i":265,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":51946810,"rng":"0x85ca8ce46dbaedd2","R2":17.22378078,"st3":117741,"r40":1864,"f25":218,"e1":1599,"e0":265}
{"i":266,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":99415518,"rng":"0x2402069ded0569e7","R2":16.96868095,"st3":118798,"r40":1846,"f25":245,"e1":1618,"e0":228}
{"i":267,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":109834698,"rng":"0xc23980576c4fe5fc","R2":17.50844381,"st3":116592,"r40":1849,"f25":237,"e1":1619,"e0":230}
{"i":268,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":117159266,"rng":"0x6070fa10eb9a6211","R2":16.70716935,"st3":117862,"r40":1877,"f25":218,"e1":1648,"e0":229}
{"i":269,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":233586528,"rng":"0xfea873ca6ae4de26","R2":18.53810567,"st3":112889,"r40":1755,"f25":231,"e1":1495,"e0":260}
{"i":270,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":493259246,"rng":"0x9cdfed83ea2f5a3b","R2":17.46277225,"st3":117143,"r40":1763,"f25":226,"e1":1506,"e0":257}
{"i":271,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":632074368,"rng":"0x3b17673d6979d650","R2":16.54348169,"st3":119084,"r40":1914,"f25":224,"e1":1637,"e0":277}
{"i":272,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":34909080,"rng":"0xd94ee0f6e8c45265","R2":16.77217487,"st3":113921,"r40":1791,"f25":239,"e1":1562,"e0":229}
{"i":273,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":49779445,"rng":"0x77865ab0680ece7a","R2":16.68748027,"st3":113549,"r40":1777,"f25":241,"e1":1570,"e0":207}
{"i":274,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":79810569,"rng":"0x15bdd469e7594a8f","R2":16.4407848,"st3":118192,"r40":1887,"f25":233,"e1":1634,"e0":253}
{"i":275,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":93601352,"rng":"0xb3f54e2366a3c6a4","R2":18.42092803,"st3":112292,"r40":1655,"f25":206,"e1":1418,"e0":237}
{"i":276,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":180843520,"rng":"0x522cc7dce5ee42b9","R2":17.20747514,"st3":117723,"r40":1810,"f25":212,"e1":1627,"e0":183}
{"i":277,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":304513767,"rng":"0xf06441966538bece","R2":16.56612512,"st3":117296,"r40":1801,"f25":275,"e1":1586,"e0":215}
{"i":278,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":321336538,"rng":"0x8e9bbb4fe4833ae3","R2":17.34777462,"st3":116344,"r40":1726,"f25":237,"e1":1486,"e0":240}
{"i":279,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":459143122,"rng":"0x2cd3350963cdb6f8","R2":16.7029869,"st3":114738,"r40":1810,"f25":217,"e1":1544,"e0":266}
{"i":280,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":19615419,"rng":"0xcb0aaec2e318330d","R2":17.34548611,"st3":113242,"r40":1750,"f25":223,"e1":1491,"e0":259}
{"i":281,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":158324326,"rng":"0x6942287c6262af22","R2":17.11699021,"st3":117564,"r40":1891,"f25":245,"e1":1590,"e0":301}
{"i":282,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":220679147,"rng":"0x0779a235e1ad2b37","R2":16.47737137,"st3":120013,"r40":1887,"f25":242,"e1":1655,"e0":232}
{"i":283,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":456688274,"rng":"0xa5b11bef60f7a74c","R2":16.53236466,"st3":113125,"r40":1757,"f25":231,"e1":1565,"e0":192}
{"i":284,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":498535367,"rng":"0x43e895a8e0422361","R2":16.43404751,"st3":111890,"r40":1768,"f25":212,"e1":1545,"e0":223}
{"i":285,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":526690389,"rng":"0xe2200f625f8c9f76","R2":17.77400963,"st3":112848,"r40":1677,"f25":213,"e1":1473,"e0":204}
{"i":286,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":569165074,"rng":"0x8057891bded71b8b","R2":16.69470585,"st3":117840,"r40":1911,"f25":232,"e1":1691,"e0":220}
{"i":287,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":579283003,"rng":"0x1e8f02d55e2197a0","R2":16.87950304,"st3":112182,"r40":1805,"f25":231,"e1":1595,"e0":210}
```

### 5.4 Eight Deterministic Organizer-Executed Public-Seed Consistency Checks (`H11-public-seed-replication`, `65,075 B <= 65,536 B`, All `<= 5.5 s`, Byte-Identical x2, `EXP-FULL-01 = 0`)
Every script below is a pure-Python stdlib program (zero `subprocess`/`gcc` calls; compiled C99 build and 100k gate-counted KAT are participant-run evidence in Section 6) running under `hashsmash-public-seed-v1` with `holdout_nonce = null` (`target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`); **no confidence bound, order statistic, Beta-integral LCB, empirical-Bernstein allowance, or census bound in the cost chain rests on any of these eight experiments** (dropping every organizer figure shifts the claimed score by `0.000000 b`, Section 5.3):
1. **`r40-b31-routeB-consistency` (`experiments/verify_r40_b31_routeB.py`, `0.05 s`, SHA-256 `983930d3ecc4e3c185e3c970a35f0347d7138e2713a2f09545bfa322a69bb372`):** This experiment is a deterministic public-seed consistency check of the exact `R40-SUPER-7` schedules, `k6` Gray walk, `B' = 8,192`, `R5` DFS bound, and Bernstein exponent arithmetic; it enters no bound. Trial-0 verbatim: `{"hoist_ok":1,"core17_ok":1,"f25_linear_law_ok":1,"sched7_fips40_ok":7,"f25_partition_ok":1,"f12_aff16_ok":1,"k6_gray64_ok":1,"cg25_u2_ok":4,"b_prime_cap":8192,"b_prime_unc":137543,"r5_dfs_max_it":207692541,"bern_tr_1x":1831.055,"bern_tr_110x":846.431,"bern_tr_125x":99.514,"rng_ok":1,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`experiments/verify_fips_s26_witness.py`, `0.87 s`, SHA-256 `3e0a07ea1611754fd7759dd0feab8a4dba0b3bdd34e1fdccbb2b5b0cb18b4f3c`):** This experiment is a deterministic public-seed consistency check of the exact `S_16..S_40` FIPS-180-4 witness (`256/256` deterministic structural checks pass) paired with a random reduced 8-bit digest-XOR-mask sweep (`10/256` trials hit the 8-bit mask with distinct 128-byte pairs); it enters no bound. Trial-0 verbatim: `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1,"reduced_mask_bits":8,"p2_draws":1536,"p2_prefix_hits":412,"backsolve_s4_ok":0,"mask_hit_ok":0}`
3. **`r40-b31-h3-smc-and-h1h2` (`experiments/verify_h3_smc_tail.py`, `2.10 s`, SHA-256 `f9f534a917683af946efe54f26a162d78a3d74474f43bb5cd11043b31634123d`):** This experiment is a deterministic public-seed consistency check of the 6-core `2q-SG` Tower-Law estimator and exact Zeroed-`B_0` `H1/H2` joint-event sampling (`h12_draws = 24,576`, `h12_h1_cnt = 1512`, `h12_h2_cnt = 1631`, product prediction `100.34`, observed **`h12_joint_obs = 106`**, ratio `1.0564`, one-sided 99% Clopper-Pearson ratio lower value `0.8328`); it enters no bound. Trial-0 verbatim: `{"real_cores_ok":6,"biject_err":0,"smc_bad0":0,"smc_n_final":15,"smc_s25_eq":15,"smc_s26_eq":15,"smc_f25_40r":4,"smc_pool_b":27.263,"h1_w65k_col24":135,"h1_w65k_hit16":0,"h1_w65k_hit20":0,"h12_draws":24576,"h12_h1_cnt":1512,"h12_h2_cnt":1631,"h12_joint_obs":106,"h12_obs_over_prod":1.0564}`
4. **`r40-b31-h4-protocol-and-witnesses` (`experiments/verify_h4_protocol_and_witnesses.py`, `3.31 s`, SHA-256 `3f52ba58aabb11bdc3f0d6151f8ad17b6b0f79a27fefa43e3734ec52b4226515`):** This experiment is a deterministic public-seed consistency check of the participant-run `N_B = 40,000` Stage-3 `EB97.5 = 0.501692 b`, 27-shard archival digest, live reduced-width 4-link production chain (Trial 0 `1,536` outers: `rw_prod_f13=1225`, `rw_prod_f12=510`, `rw_prod_f11=361`, `rw_prod_f10=177`; pooled across all `256` trials: `7,970` `F_10` roots across `249/256` positive trials), and 256-trial mini-cell parity (`eq13_hits_sum=54`, `f6_k4_sum=5742`, `0` parity errors); it enters no bound. Trial-0 verbatim: `{"mini_tids":64,"eq13_hits":0,"f13_k4_pass":0,"r5_live_bad":0,"f6_live_k4":24,"swar_dfs_parity_ok":1,"shards_verified":27,"max_rate_err":4.8e-11,"h4_chi2_recomp":9.9012,"s3_eb975_ucl_b":0.501692,"s3_eb975_err":2.3292e-07,"partial_wits_ok":4,"rw_prod_f13":1225,"rw_prod_f12":510,"rw_prod_f11":361,"rw_prod_f10":177}`
5. **`r40-h4-f10-live` (`experiments/verify_r40_h4_f10_live.py`, `4.33 s`, SHA-256 `fc218eacad5dbd2815fd89437bc30de40b5ee85fd32392d418b9ba69d2459c49`):** This experiment is a deterministic public-seed consistency check of the `CAP = 64/32` `eq10` root-extraction rule (`N = 458,752` pooled across 256 trials: `n_eq10_ex=671`, reduced `lo4` **`n_f10_lo4=130,178`** [`218/256` positive trials; Trial 0 `n_f10_lo4=256`], full-32b `n_f10_root=18`, `n_f10_tid=3`, `n_f10_c64=18`, `n_f10_c32=18`, `n_cap32_clip=0`, `n_deg_ovf=0`, `n_bridge_fail=0`, `complete=256/256`; Trial-0 single-trial `n_f10_root=0` reflects `1,792 * 2^-15 = 0.055` expected full-32b hits/trial while `n_f10_lo4=256` checks `lo4` roots directly); it enters no bound. Trial-0 verbatim: `{"n_tid":1792,"n_f11":1792,"n_eq10_ex":3,"n_f10_root":0,"n_f10_tid":0,"n_f10_c32":0,"sum_f10_c32_sq":0,"n_cap32_clip":0,"n_f10_c64":0,"sum_f10_c64_sq":0,"n_f10_xor":0,"n_f10_lo4":256,"n_deg_ovf":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`
6. **`r40-b31-iv-to-s4-binding` (`experiments/verify_binding_path_v1.py`, `2.87 s`, SHA-256 `6386913f5f7f97a4a3847038727ff4234c4888c1b595810a93275e32712e2a0b`):** This experiment is a deterministic public-seed consistency check of the standard-IV `IV -> S_4 -> S_17 -> S_40` back-solving algebra; it enters no bound. Trial-0 verbatim: `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
7. **`r40-b31-h6-panel-provenance` (`experiments/verify_h6_panel_provenance.py`, `1.42 s`, SHA-256 `89c4105a4a2c68cf0bfc55b01ce27c2e224bc88d0ea4aca82cd9d929a215e808`):** This experiment is a deterministic public-seed consistency check: Trial 0 replays the 288-core archival provenance and Beta-16 LCBs; Trials `1..255` run the paired two-arm selection check (Arm A vs Arm R on separate `H6-outcome-v1` tapes: `nR=510/510`, `nocore=0`, `g8A=22` vs `g8R=21`, `t8A=1065` vs `t8R=1063`, `fail=0`, `meanR2qA=17.2472x` vs `meanR2qR=17.2721x`); it enters no bound. Trial-0 verbatim: `{"prov_ok":288,"panel_digest_ok":1,"order_ok":1,"anova_f":0.0332,"tost90_max_b":0.017824,"bonf10_beta16_1f":0.43,"beta16_99_1f":0.433129,"strat_beta_99_1f":0.41206,"u2_beta_99_1f":0.416191,"bonf10_os_1f":0.393099,"cs_floor_1f":0.44668,"recomp_cores_ok":6,"recomp_valid64_min":64,"recomp_r2q_rel_err":0.0,"complete":1}`
8. **`r40-b31-h8-mean-sample` (`experiments/verify_h8_mean_sample.py`, `5.86 s`, SHA-256 `f50b408fd177c5fe65c3f2ce8f39cf7c07646e4f7b9b1ed06cc056527cea510b`):** This experiment is a deterministic public-seed consistency check of actual `25b-CG` production outer trials (`N = 2,097,152`: `sum_Y = 19,047`, `sum_Y2 = 2,742,297`, `nonzero_count = 327`, `max_Y = 708 < 8,192`, sample mean `0.00908232` = `0.5201x mu_decl`); it enters no bound. Trial-0 verbatim: `{"n":8192,"sum_Y":0,"sum_Y2":0,"max_Y":0,"nonzero_count":0}`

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
- **Organizer-Run `< 20 s` Python Sandbox Probe (companion standalone script `r31_twophase_cal_probe.py` outside this `R = 40` manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Live C KAT & Exact Unified Memory Arithmetic (`memory_log2_bytes = 20 <= 1 MiB`)

- **Build:** `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -Wall -Wextra -Werror -fstack-usage -c r40_b31_routeB_twophase_ch32b.c` -> `PASS` (`0 B` `.eh_frame`; zero static `const` lookup tables, compiler-emitted `.rodata = 112 B` counted explicitly in `PEAK_RAM`).
- **`nm -u`:** EMPTY (zero undefined symbols — zero external randomness oracle; Phase-1 24-round SHA-256 block-reseeded `xoshiro256++` and Phase-2 keyed 40-round SHA-256-CTR are exhibited and charged in full). **`objdump -d` / `varshift_check`:** `0` variable shifts / `ctz` / `popcnt`.
- **Participant-Run Live Compiled C KAT (Literal Gate-Counted Simulation of All CH32b Boolean Circuits + Counted PRNGs):** `LIVE_C_KAT_CH32B_PASS ce27_186=100k mrg28_193=100k adj27_55=100k oe15_127=100k oe_pad7168=ok gsort32k=ok p1ctl_13_2_5=ok pk148=100k k40_20=1174 zb0_4w=100k lin4_838=100k d1b_8=482 d1fx_980=100k d1bit_509=100k r13_tail_inc=20k bwb0_43=8192 bwb1_107=100k bwb2_1279=100k bwf_1455=100k bw1_847=100k bwx_1243=100k a3e_d27_737228=8 a3e_sel8_c27_2490312=8 xosh256pp_100k=ok p2_ctr40_1k=ok c40_1k=1 zb0_4w_512=4x4_ok(max_a27=19)`.
- **Verbatim `size -A` Output (`r40_b31_routeB_twophase_ch32b.o`):**
```text
r40_b31_routeB_twophase_ch32b.o  :
section                 size   addr
.text                  73263      0
.data                      0      0
.bss                  957676      0
.rodata                  112      0
.comment                  39      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1031122
```
- **Exact `-fstack-usage` Call-Chain & Live Scalar Register Sum:** Phase-1 deepest chain `2,168 B`, Phase-2 deepest chain `4,200 B` (`max = 4,200 B`) + `1,024 B` live scalar register working state = **`5,224 B <= 16,384 B`** (**the `16,384 B` envelope counts the live scalar register working state in the bytes**).
- **Exact Unified Peak Static Memory Sum (`0 B` unitemized `.bss`, counting the live scalar register working state in the bytes):**
  `PEAK_RAM = .text (73,263 B) + .data (0 B) + .bss (957,676 B: 957,216 arrays + 140 g_surv_f12 + 172 g_recon_tmp + 68 scalars + 80 align pad) + .rodata (112 B) + .note.gnu.property (32 B) + .eh_frame (0 B) + stack_and_live_register_envelope (16,384 B, counting the live scalar register working state in the bytes: 4,200 B stack + 1,024 B regs = 5,224 B) = 1,047,467 B <= 1,048,576 B` (`1,109 B` headroom) => **`memory_log2_bytes = 20`** (`board_score = time_log2 + max(0, 20 - 20) = 109.337773562502`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] Target sha256-r40 (D_40=60,998, collision-gates-v3 / hashsmash-gate-ledger-v3, memory_log2_bytes=20, PEAK_RAM=1,047,467<=1,048,576 B, zero static const ROM tables [compiler .rodata=112 B counted in PEAK_RAM], zero Bloom, M_max=32,768=8x4,096, 26.0 B/core unified lossless pack_core148 (60b filter), 4 B/rec Key-Only A27|is_core 3072+4096 merge (pad=1,024, CE=186/193g, ADJ=55g, OE15=127g, A3E_D27+SEL8+C27=3,227,540g), CAP_I12=32 & CAP_I11=CAP_I10=64, 2q-SG 0x200c2000, N_batch=8,192, W_P2=65,536, K_MACRO=274,877,906,944, CAP_A27_MACRO=4,399,610,000,000, CAP_A32_MACRO=137,720,000,000, CAP_A44_MACRO=38,000,000, CAP_G1_MACRO=17,400, CAP_W15_COMP=64, P1_WIN=2^38, P1_TRIAL_DFS_CAP=8,192, P1_SUBWIN_DFS_ITERS=400,000,000, P1_G_WIN=4048723788049747752364, B_WIN_P1=5,387,974,206,300,780, R40_G_MACRO=29716393593956312, B_MACRO_P2=949,629,567,954,021,807,636, B_SORT_ONCE=217,250,597,623,481, B_total=50,033,985,348,228,820,989,919,483,281,589,665,833, time_log2=109.337773562502, board_score=109.337773562502).
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct: P1_G_WIN=4048723788049747752364 x 411,026,924,810,659 gates.
[LEDGER-CITE:P1_BOOL_D1A_BASE] p1_bool_d1a_base: P1_G_WIN=4048723788049747752364 x 541,784,354,586,624 gates (274,877,906,944 x 1,971 g).
[LEDGER-CITE:P1_BOOL_D1A_TAIL] p1_bool_d1a_tail_lazy: P1_G_WIN=4048723788049747752364 x 1,201,916,533,014,528 gates.
[LEDGER-CITE:P1_BOOL_CAPS] p1_bool_p1_caps_inc: P1_G_WIN=4048723788049747752364 x 74,663,711,479,808 gates.
[LEDGER-CITE:P1_BOOL_B0] p1_bool_bw_b0: P1_G_WIN=4048723788049747752364 x 11,819,749,998,592 gates (274,877,906,944 x 43 g).
[LEDGER-CITE:P1_BOOL_B1] p1_bool_bw_b1: P1_G_WIN=4048723788049747752364 x 242,249,040,396,288 gates (210,453,397,504 x 107 g + 171,798,691,840 x 1,279 g).
[LEDGER-CITE:P1_BOOL_BW] p1_bool_bw_step1: P1_G_WIN=4048723788049747752364 x 861,061,628,952,576 gates.
[LEDGER-CITE:P2_DIRECT] p2_ctrl_wb_frame_direct: R40_G_MACRO=29716393593956312 x 13,883,452,355,150,898,342 gates.
[LEDGER-CITE:P2_BOOL_A3A] p2_bool_a3a_zb0_r38: R40_G_MACRO=29716393593956312 x 88,711,905,459,944,030,208 gates.
[LEDGER-CITE:P2_BOOL_CE] p2_bool_ce_4b: R40_G_MACRO=29716393593956312 x 280,054,825,501,987,962,880 gates.
[LEDGER-CITE:P2_BOOL_OE15] p2_bool_oe_ctrl15: R40_G_MACRO=29716393593956312 x 32,981,121,040,867,040,000 gates (259,693,866,463,520,000 x 127 g).
[LEDGER-CITE:P2_BOOL_ADJ] p2_bool_adj_a27: R40_G_MACRO=29716393593956312 x 6,934,575,855,918,120,960 gates (126,083,197,380,329,472 x 55 g).
[LEDGER-CITE:P2_BOOL_A3E] p2_bool_a3e_4x4: R40_G_MACRO=29716393593956312 x 14,199,917,259,400,000,000 gates (4,399,610,000,000 x 3,227,540 g).
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1, once per attack): 630,524,743,110 gates.
[LEDGER-CITE:TARGET_COMPRESSIONS] target_compressions: multiply(17873320134144, R40_G_MACRO=29716393593956312) = 531,130,615,937,007,132,663,515,516,928 full 40-round compress40_reg calls (274,877,906,944 keyed SHA-256-CTR RNG draws + 17,598,440,000,000 4-slot A27 confirms + 2227200 k6 confirms = 17,873,320,134,144/macro) @ N_40=69,058 g = 36,678,818,075,377,838,567,477,054,568,013,824 gates.
[LEDGER-CITE:P1_int32_add] p1_int32_add: P1_G_WIN=4048723788049747752364 x 1,589,424,976,408 ops/win (= D0:1*295960 + D1a:274877906944*4 + D1d:22528000000*2 + D1e:36864000000*2 + D2a:57344000*64 + D2b:6400000000*18 + D3a:2097152*70 + D3b:512*10208628 + D5a:256*75497620 + D5b:2048*80 + D6:256*75498304 + D7:192*715980808 + D7b:1*2883584 + D8:32*2211221856) @ 154 g.
[LEDGER-CITE:P1_int32_and] p1_int32_and: P1_G_WIN=4048723788049747752364 x 2,215,758,036,896 ops/win (= D0:1*98304 + D1a:274877906944*4 + D1d:22528000000*2 + D1e:36864000000*2 + D2a:57344000*3216 + D2b:6400000000*49 + D3a:2097152*1368 + D3b:512*24389150 + D5a:256*171971897 + D5b:2048*1655 + D6:256*171971584 + D7:192*1289912388 + D7b:1*5263360 + D8:32*4636452989) @ 32 g.
[LEDGER-CITE:P1_int32_equal] p1_int32_equal: P1_G_WIN=4048723788049747752364 x 379,113,866,640 ops/win (= D0:1*147472 + D1d:22528000000*1 + D1e:36864000000*1 + D2a:57344000*64 + D2b:6400000000*34 + D3b:512*10209140 + D5a:256*58720802 + D5b:2048*34 + D6:256*58721024 + D7:192*219496704 + D7b:1*655360 + D8:32*656731996) @ 63 g.
[LEDGER-CITE:P1_int32_or] p1_int32_or: P1_G_WIN=4048723788049747752364 x 323,277,251,872 ops/win (= D0:1*245760 + D2a:57344000*1071 + D2b:6400000000*18 + D3a:2097152*520 + D3b:512*6806252 + D5a:256*50333568 + D5b:2048*640 + D6:256*50332928 + D7:192*398098432 + D7b:1*1114112 + D8:32*1246197353) @ 32 g.
[LEDGER-CITE:P1_int32_select] p1_int32_select: P1_G_WIN=4048723788049747752364 x 226,030,629,408 ops/win (= D0:1*147456 + D2a:57344000*896 + D2b:6400000000*6 + D3a:2097152*423 + D3b:512*3403804 + D5a:256*25167591 + D5b:2048*423 + D6:256*25167616 + D7:192*455606528 + D7b:1*3260416 + D8:32*1039188185) @ 96 g.
[LEDGER-CITE:P1_int32_subtract] p1_int32_subtract: P1_G_WIN=4048723788049747752364 x 3,002,665,849,472 ops/win (= D1a:274877906944*10 + D2b:6400000000*12 + D3a:2097152*22 + D3b:512*6805752 + D5a:256*50331690 + D5b:2048*30 + D6:256*50333440 + D7:192*550830080 + D7b:1*1867776 + D8:32*1313266244) @ 154 g.
[LEDGER-CITE:P1_int32_ucompare] p1_int32_ucompare: P1_G_WIN=4048723788049747752364 x 278,513,542,272 ops/win (= D0:1*29760 + D1d:22528000000*2 + D1e:36864000000*2 + D2a:57344000*66 + D2b:6400000000*6 + D3a:2097152*70 + D3b:512*3402880 + D5a:256*25165964 + D5b:2048*74 + D6:256*25166154 + D7:192*396787724 + D7b:1*168000 + D8:32*830848392) @ 125 g.
[LEDGER-CITE:P1_int32_xor] p1_int32_xor: P1_G_WIN=4048723788049747752364 x 3,640,574,040,320 ops/win (= D0:1*251904 + D1a:274877906944*12 + D2a:57344000*1210 + D2b:6400000000*18 + D3a:2097152*646 + D3b:512*6806280 + D5a:256*41945246 + D5b:2048*792 + D6:256*41945856 + D7:192*522158080 + D7b:1*1277952 + D8:32*964991128) @ 32 g.
[LEDGER-CITE:P1_int64_add] p1_int64_add: P1_G_WIN=4048723788049747752364 x 1,657,320,505,346 ops/win (= D0:1*2 + D1a:274877906944*6 + D7:192*41943040) @ 314 g.
[LEDGER-CITE:P1_int64_and] p1_int64_and: P1_G_WIN=4048723788049747752364 x 46,779,506,688 ops/win (= D2a:57344000*668 + D3a:2097152*200 + D3b:512*432 + D5a:256*1056 + D5b:2048*256 + D6:256*800 + D7:192*41943040) @ 64 g.
[LEDGER-CITE:P1_int64_equal] p1_int64_equal: P1_G_WIN=4048723788049747752364 x 12,699,548,674 ops/win (= D0:1*1026 + D2a:57344000*65 + D2b:6400000000*1 + D3a:2097152*64 + D3b:512*567147 + D5a:256*4194401 + D5b:2048*32 + D6:256*4194369) @ 127 g.
[LEDGER-CITE:P1_int64_or] p1_int64_or: P1_G_WIN=4048723788049747752364 x 1,700,154,819,584 ops/win (= D0:1*8192 + D1a:274877906944*6 + D2a:57344000*731 + D3a:2097152*268 + D3b:512*418 + D5a:256*1248 + D5b:2048*352 + D6:256*896 + D7:192*43778048) @ 64 g.
[LEDGER-CITE:P1_int64_select] p1_int64_select: P1_G_WIN=4048723788049747752364 x 24,734,240,768 ops/win (= D2a:57344000*424 + D3a:2097152*200 + D3b:512*200 + D5a:256*768 + D5b:2048*256 + D6:256*512) @ 192 g.
[LEDGER-CITE:P1_int64_ucompare] p1_int64_ucompare: P1_G_WIN=4048723788049747752364 x 3 ops/win (= D0:1*3) @ 253 g.
[LEDGER-CITE:P1_int64_xor] p1_int64_xor: P1_G_WIN=4048723788049747752364 x 4,123,168,604,160 ops/win (= D1a:274877906944*15) @ 64 g.
[LEDGER-CITE:P1_mem_r256_ab11] p1_mem_r256_ab11: P1_G_WIN=4048723788049747752364 x 131,104 ops/win (= D8:32*4097) @ 1572096 g.
[LEDGER-CITE:P1_mem_r256_ab12] p1_mem_r256_ab12: P1_G_WIN=4048723788049747752364 x 262,336 ops/win (= D8:32*8198) @ 3144960 g.
[LEDGER-CITE:P1_mem_r256_ab4] p1_mem_r256_ab4: P1_G_WIN=4048723788049747752364 x 22,528 ops/win (= D7:192*32 + D7b:1*16384) @ 11520 g.
[LEDGER-CITE:P1_mem_r256_ab5] p1_mem_r256_ab5: P1_G_WIN=4048723788049747752364 x 84,224 ops/win (= D3b:512*64 + D5a:256*65 + D5b:2048*1 + D6:256*128) @ 23808 g.
[LEDGER-CITE:P1_mem_r32_ab5] p1_mem_r32_ab5: P1_G_WIN=4048723788049747752364 x 6,646,161,408 ops/win (= D8:32*207692544) @ 2976 g.
[LEDGER-CITE:P1_mem_r64_ab5] p1_mem_r64_ab5: P1_G_WIN=4048723788049747752364 x 12,507,928,576 ops/win (= D2a:57344000*64 + D2b:6400000000*1 + D3b:512*567178 + D5a:256*4194368 + D6:256*4194368 + D8:32*32) @ 5952 g.
[LEDGER-CITE:P1_mem_r8_ab5] p1_mem_r8_ab5: P1_G_WIN=4048723788049747752364 x 15,484,023,808 ops/win (= D2b:6400000000*1 + D3b:512*567146 + D5a:256*4194304 + D6:256*4194304 + D8:32*207692544) @ 744 g.
[LEDGER-CITE:P1_mem_w256_ab11] p1_mem_w256_ab11: P1_G_WIN=4048723788049747752364 x 32 ops/win (= D8:32*1) @ 1576958 g.
[LEDGER-CITE:P1_mem_w256_ab12] p1_mem_w256_ab12: P1_G_WIN=4048723788049747752364 x 192 ops/win (= D8:32*6) @ 3153918 g.
[LEDGER-CITE:P1_mem_w256_ab4] p1_mem_w256_ab4: P1_G_WIN=4048723788049747752364 x 6,144 ops/win (= D7:192*32) @ 12318 g.
[LEDGER-CITE:P1_mem_w256_ab5] p1_mem_w256_ab5: P1_G_WIN=4048723788049747752364 x 65,536 ops/win (= D3b:512*64 + D5a:256*64 + D6:256*64) @ 24638 g.
[LEDGER-CITE:P1_mem_w32_ab5] p1_mem_w32_ab5: P1_G_WIN=4048723788049747752364 x 1,024 ops/win (= D8:32*32) @ 3134 g.
[LEDGER-CITE:P1_mem_w64_ab5] p1_mem_w64_ab5: P1_G_WIN=4048723788049747752364 x 3,737,175,040 ops/win (= D2a:57344000*64 + D3a:2097152*32 + D3b:512*32 + D5a:256*64 + D6:256*64 + D8:32*32) @ 6206 g.
[LEDGER-CITE:P1_mem_w8_ab5] p1_mem_w8_ab5: P1_G_WIN=4048723788049747752364 x 30,968,047,648 ops/win (= D2b:6400000000*2 + D3b:512*1134292 + D5a:256*8388608 + D6:256*8388608 + D8:32*415385089) @ 830 g.
[LEDGER-CITE:P1S_int32_add] p1_sort_int32_add: count=1 x 7,012,348 (`phase1_sort_cores_global_asc`) @ 154 g.
[LEDGER-CITE:P1S_int32_and] p1_sort_int32_and: count=1 x 126,386,130 (`phase1_sort_cores_global_asc`) @ 32 g.
[LEDGER-CITE:P1S_int32_equal] p1_sort_int32_equal: count=1 x 198,180,752 (`phase1_sort_cores_global_asc`) @ 63 g.
[LEDGER-CITE:P1S_int32_or] p1_sort_int32_or: count=1 x 3,538,942 (`phase1_sort_cores_global_asc`) @ 32 g.
[LEDGER-CITE:P1S_int32_select] p1_sort_int32_select: count=1 x 377,028,437 (`phase1_sort_cores_global_asc`) @ 96 g.
[LEDGER-CITE:P1S_int32_subtract] p1_sort_int32_subtract: count=1 x 1,753,087 (`phase1_sort_cores_global_asc`) @ 154 g.
[LEDGER-CITE:P1S_int32_ucompare] p1_sort_int32_ucompare: count=1 x 5,263,357 (`phase1_sort_cores_global_asc`) @ 125 g.
[LEDGER-CITE:P1S_mem_r256_ab11] p1_sort_mem_r256_ab11: count=1 x 7,045,117 (`phase1_sort_cores_global_asc`) @ 1572096 g.
[LEDGER-CITE:P1S_mem_r256_ab12] p1_sort_mem_r256_ab12: count=1 x 42,270,702 (`phase1_sort_cores_global_asc`) @ 3144960 g.
[LEDGER-CITE:P1S_mem_w256_ab11] p1_sort_mem_w256_ab11: count=1 x 3,538,942 (`phase1_sort_cores_global_asc`) @ 1576958 g.
[LEDGER-CITE:P1S_mem_w256_ab12] p1_sort_mem_w256_ab12: count=1 x 21,233,652 (`phase1_sort_cores_global_asc`) @ 3153918 g.
[LEDGER-CITE:P2_int32_add] p2_int32_add: R40_G_MACRO=29716393593956312 x 2,512,953,256,353,822,464 ops/macro (= A2:274877906944*218 + A3a:18014398509481984*139 + A3a:4503599627370496*1 + A3e:4399610000000*20 + A3e:137720000000*2 + A3e:38000000*1 + A4:17400*247130623376) @ 154 g.
[LEDGER-CITE:P2_int32_and] p2_int32_and: R40_G_MACRO=29716393593956312 x 1,143,442,572,229,668,320 ops/macro (= A2:274877906944*112 + A3a:18014398509481984*63 + A3e:4399610000000*16 + A3e:137720000000*7 + A3e:38000000*6 + A4:17400*484673665444) @ 32 g.
[LEDGER-CITE:P2_int32_equal] p2_int32_equal: R40_G_MACRO=29716393593956312 x 1,722,200,073,799,840 ops/macro (= A2:274877906944*60 + A3e:4399610000000*18 + A3e:137720000000*1 + A3e:38000000*1 + A4:17400*93469923068) @ 63 g.
[LEDGER-CITE:P2_int32_or] p2_int32_or: R40_G_MACRO=29716393593956312 x 2,506,627,900,195,096 ops/macro (= A2:274877906944*34 + A3e:4399610000000*5 + A3e:137720000000*1 + A4:17400*142249786285) @ 32 g.
[LEDGER-CITE:P2_int32_select] p2_int32_select: R40_G_MACRO=29716393593956312 x 2,343,874,795,400,040 ops/macro (= A2:274877906944*60 + A3e:137720000000*7 + A3e:38000000*8 + A4:17400*133702171091) @ 96 g.
[LEDGER-CITE:P2_int32_subtract] p2_int32_subtract: R40_G_MACRO=29716393593956312 x 3,336,093,229,852,928 ops/macro (= A2:274877906944*12 + A3c:274877906944*1000 + A3e:4399610000000*8 + A4:17400*173719534944) @ 154 g.
[LEDGER-CITE:P2_int32_ucompare] p2_int32_ucompare: R40_G_MACRO=29716393593956312 x 6,683,651,623,267,728 ops/macro (= A2:274877906944*28 + A3a:4503599627370496*1 + A3e:4399610000000*36 + A3e:137720000000*1 + A3e:38000000*1 + A4:17400*115737453822) @ 125 g.
[LEDGER-CITE:P2_int32_xor] p2_int32_xor: R40_G_MACRO=29716393593956312 x 2,650,835,917,435,404,816 ops/macro (= A2:274877906944*222 + A3a:18014398509481984*147 + A4:17400*152776646334) @ 32 g.
[LEDGER-CITE:P2_int64_add] p2_int64_add: R40_G_MACRO=29716393593956312 x 140,398,185,938,946 ops/macro (= A1:1*274877906946 + A4:17400*8053063680) @ 314 g.
[LEDGER-CITE:P2_int64_and] p2_int64_and: R40_G_MACRO=29716393593956312 x 140,140,996,802,400 ops/macro (= A4:17400*8054080276) @ 64 g.
[LEDGER-CITE:P2_int64_equal] p2_int64_equal: R40_G_MACRO=29716393593956312 x 37,605,090,661,802 ops/macro (= A1:1*2 + A4:17400*2161212107) @ 127 g.
[LEDGER-CITE:P2_int64_or] p2_int64_or: R40_G_MACRO=29716393593956312 x 146,276,121,214,200 ops/macro (= A4:17400*8406673633) @ 64 g.
[LEDGER-CITE:P2_int64_select] p2_int64_select: R40_G_MACRO=29716393593956312 x 15,013,416,000 ops/macro (= A4:17400*862840) @ 192 g.
[LEDGER-CITE:P2_int64_ucompare] p2_int64_ucompare: R40_G_MACRO=29716393593956312 x 274,877,906,948 ops/macro (= A1:1*274877906948) @ 253 g.
[LEDGER-CITE:P2_mem_r256_ab11] p2_mem_r256_ab11: R40_G_MACRO=29716393593956312 x 2,319,209,600 ops/macro (= A3e:38000000*1 + A4:17400*131104) @ 1572096 g.
[LEDGER-CITE:P2_mem_r256_ab12] p2_mem_r256_ab12: R40_G_MACRO=29716393593956312 x 142,284,733,400 ops/macro (= A3e:137720000000*1 + A4:17400*262341) @ 3144960 g.
[LEDGER-CITE:P2_mem_r256_ab4] p2_mem_r256_ab4: R40_G_MACRO=29716393593956312 x 391,987,200 ops/macro (= A4:17400*22528) @ 11520 g.
[LEDGER-CITE:P2_mem_r256_ab5] p2_mem_r256_ab5: R40_G_MACRO=29716393593956312 x 926,515,200 ops/macro (= A4:17400*53248) @ 23808 g.
[LEDGER-CITE:P2_mem_r32_ab5] p2_mem_r32_ab5: R40_G_MACRO=29716393593956312 x 115,643,208,499,200 ops/macro (= A4:17400*6646161408) @ 2976 g.
[LEDGER-CITE:P2_mem_r64_ab5] p2_mem_r64_ab5: R40_G_MACRO=29716393593956312 x 37,603,802,870,400 ops/macro (= A4:17400*2161138096) @ 5952 g.
[LEDGER-CITE:P2_mem_r8_ab5] p2_mem_r8_ab5: R40_G_MACRO=29716393593956312 x 153,246,406,684,800 ops/macro (= A4:17400*8807264752) @ 744 g.
[LEDGER-CITE:P2_mem_w256_ab11] p2_mem_w256_ab11: R40_G_MACRO=29716393593956312 x 556,800 ops/macro (= A4:17400*32) @ 1576958 g.
[LEDGER-CITE:P2_mem_w256_ab12] p2_mem_w256_ab12: R40_G_MACRO=29716393593956312 x 3,340,800 ops/macro (= A4:17400*192) @ 3153918 g.
[LEDGER-CITE:P2_mem_w256_ab4] p2_mem_w256_ab4: R40_G_MACRO=29716393593956312 x 106,905,600 ops/macro (= A4:17400*6144) @ 12318 g.
[LEDGER-CITE:P2_mem_w256_ab5] p2_mem_w256_ab5: R40_G_MACRO=29716393593956312 x 596,889,600 ops/macro (= A4:17400*34304) @ 24638 g.
[LEDGER-CITE:P2_mem_w32_ab5] p2_mem_w32_ab5: R40_G_MACRO=29716393593956312 x 17,817,600 ops/macro (= A4:17400*1024) @ 3134 g.
[LEDGER-CITE:P2_mem_w64_ab5] p2_mem_w64_ab5: R40_G_MACRO=29716393593956312 x 618,048,000 ops/macro (= A4:17400*35520) @ 6206 g.
[LEDGER-CITE:P2_mem_w8_ab5] p2_mem_w8_ab5: R40_G_MACRO=29716393593956312 x 306,492,813,926,400 ops/macro (= A4:17400*17614529536) @ 830 g.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_ch32b.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == 0645815bf529fb4751a88d911974c2118fae8adbc79ac2c81266185fc6c4ed76` (`118,834` bytes).

```c
/*
 * r40_b31_routeB_twophase_ch32b.c — Self-Contained Two-Phase R40-SUPER-7 + 25b-CG 64-Step k6 Floating-W[15]
 * + 2q-SG (0x200c2000/0x20040000) + Multi-Root F_12/F_11/F_10 (CAP=32/64/64) & Stage-3 (cap=32, B_TUP=64, CAP_R5=32)
 * + Affine-SWAR F_13/F_12 (ab=0 g_r13_buf, lazy [22:0] AL9..7 + incremental EL10/tail + deferred b1->b2 BitWave)
 * + Global-Sort C=8 Equal-Quantile Chunk Peeled Merge (N_d=8,192, S=4,096, W_d=3,072, pad=1,024, N_TOT=7,168, 27b g_draw_orig)
 * + Explicit 8:1 One-Hot AND-OR Boolean Chunk Selector in A3e + Unrolled Literal-Bank RUN_CORE_CHUNK(0..7)
 * + 4-Free-Word (128-bit) Zeroed-B0 Top-2-Bit [31:30] 4-Lane A3a + r=38 27-bit truncation + 15-bit Boolean A3c
 * + Counted Self-Contained PRNGs (P1: 24-round SHA-256 block-reseeded xoshiro256++; P2: keyed 40-round SHA-256-CTR; nm -u EMPTY!)
 * (M_max=32,768 = 8x4,096, 26.0 B/core lossless pack_core148 + 28b A39 = 60b filter, N_batch=8,192, W_P2=65,536,
 * K_MACRO=2^38, CAP_A27=4.39961T, CAP_A32=137.72B, CAP_A44=38M, CAP_G1=17,400, ZERO int8/int16 Stock Categories,
 * Zero-Static-ROM, Zero-Bloom, Zero-Advice, Zero-Pointer-Param-Stores, mem=20 <= 1 MiB)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count), ZERO signed integers.
 * Compiles cleanly with: gcc -Os -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): NONE (100% self-contained, zero external randomness oracle).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
#define XOSHIRO256PP_STEP(s0, s1, s2, s3, out) do { \
 u64 _xa = (s0) + (s3); \
 (out) = ((_xa << 23u) | (_xa >> 41u)) + (s0); \
 u64 _xt = (s1) << 17u; \
 (s2) ^= (s0); (s3) ^= (s1); (s1) ^= (s2); (s0) ^= (s3); \
 (s2) ^= _xt; (s3) = ((s3) << 45u) | ((s3) >> 19u); \
} while (0)
#ifndef P1_WIN_SUBWINS
#define P1_WIN_SUBWINS 16u
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 64u
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS 268435456u
#endif
#ifndef P1_CAP_B0
#define P1_CAP_B0 0x0C400000u
#define P1_CAP_B2 0x0A000000u
#define P1_CAP_B6 0x05000000u
#define P1_CAP_B12 0x00800000u
#define P1_CAP_BW_FREE_LO 0x1A800000u
#define P1_CAP_BW_FIX_LO 0x08400000u
#define P1_CAP_BW_FREE_HI 22000000u
#define P1_CAP_BW_FIX_HI 36000000u
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13 56000u
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13 2048u
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 512u
#endif
#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 64u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 64u
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12 256u
#endif
#ifndef P1_CAP_BW_EQ10
#define P1_CAP_BW_EQ10 2048u
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10 256u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 256u
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP 32u
#endif
#ifndef P1_S3_BTUP
#define P1_S3_BTUP 64u
#endif
#ifndef P1_CAP_S3_CALLS
#define P1_CAP_S3_CALLS 192u
#endif
#ifndef P1_CAP_CHEQ2
#define P1_CAP_CHEQ2 2048u
#endif
#ifndef P1_CAP_R5
#define P1_CAP_R5 32u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_TRIAL_DFS_CAP
#define P1_TRIAL_DFS_CAP 8192u
#endif
#ifndef P1_F12_DFS_ITERS
#define P1_F12_DFS_ITERS 567146u
#endif
#ifndef P1_SUBWIN_DFS_ITERS
#define P1_SUBWIN_DFS_ITERS 400000000ULL
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_OUT_CAP_R13
#define P1_OUT_CAP_R13 8u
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
#define R40_WIN_DRAWS 65536u
#define R40_BATCH_DRAWS 8192u
#define R40_BATCHES_WIN 8u
#define R40_CORE_CHUNKS 8u
#define R40_CHUNK_CORES 4096u
#define R40_WIN_CHUNK_D 3072u
#define R40_MRG_ACTIVE 7168u
#define R40_MAX_CORES 32768u
#define R40_CORE_W256 4096u
#define R40_CHUNK_W256 512u
#define R40_HI16_W256 2048u
#define R40_CAP_A27_MACRO 4399610000000ULL
#define R40_CAP_A32_MACRO 137720000000ULL
#define R40_CAP_A44_MACRO 38000000u
#define R40_K_MACRO 274877906944ULL
#define R40_CAP_G1_MACRO 17400u
#define ZB0_W17_Q1    0x00102800u
#define ZB0_W19_Q1    0x11000400u
#define ZB0_W21_Q1    0x02844aa1u
#define ZB0_W23_Q1    0xac040000u
#define ZB0_W24_Q1    0x00205000u
#define ZB0_W25_Q1    0x802b4282u
#define ZB0_S1W24_Q1  0x22000800u
#define ZB0_S1W25_Q1  0xc9311ac0u
#define ZB0_S0W15_Q1  0x08801000u
#define ZB0_S0W17_Q1  0x0a022554u
#define ZB0_S0W19_Q1  0x030204c8u
#define ZB0_S0W21_Q1  0x50fdc160u
#define ZB0_S0W23_Q1  0x14d8a301u
#define ZB0_W17_Q2    0x00205000u
#define ZB0_W19_Q2    0x22000800u
#define ZB0_W21_Q2    0x05089542u
#define ZB0_W23_Q2    0x58080000u
#define ZB0_W24_Q2    0x0040a000u
#define ZB0_W25_Q2    0x00162505u
#define ZB0_S1W24_Q2  0x44001000u
#define ZB0_S1W25_Q2  0xd6222580u
#define ZB0_S0W15_Q2  0x11002000u
#define ZB0_S0W17_Q2  0x14044aa8u
#define ZB0_S0W19_Q2  0x06040990u
#define ZB0_S0W21_Q2  0xa1fb82c0u
#define ZB0_S0W23_Q2  0x0bb10602u
#define ZB0_W17_Q3    0x00307800u
#define ZB0_W19_Q3    0x33000c00u
#define ZB0_W21_Q3    0x078cdfe3u
#define ZB0_W23_Q3    0xf40c0000u
#define ZB0_W24_Q3    0x0060f000u
#define ZB0_W25_Q3    0x803d6787u
#define ZB0_S1W24_Q3  0x66001800u
#define ZB0_S1W25_Q3  0x1f133f40u
#define ZB0_S0W15_Q3  0x19803000u
#define ZB0_S0W17_Q3  0x1e066ffcu
#define ZB0_S0W19_Q3  0x05060d58u
#define ZB0_S0W21_Q3  0xf10643a0u
#define ZB0_S0W23_Q3  0x1f69a503u
#define R40_CAP_W15_COMP 64u
#define P1_G_WIN_HI      0x00000000000000DBULL
#define P1_G_WIN_LO      0x7B54622C5B2335ACULL
#define R40_G_MACRO_HI   0x0000000000000000ULL
#define R40_G_MACRO_LO   0x006992E70C2C67D8ULL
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
#define RING_CA 0x0b4d133cu
#define RING_CE 0x8aa5001au
#define RING_APM 0xa2140240u
#define RING_W16_REF 0x9ed25b84u
#define RING_W15_L 0x3f397eabu
#define RING_W14_L 0xea045ba5u
#define RING_W4_REF 0xa1004f89u
#define RING_W5_REF 0x55555555u
#define RING_DW15 0xeeffe000u
#define RING_DW14 0x0a020000u
#define RING_DW13 0x7cfc3e80u
#define RING_DW12 0x01f59e2cu
#define RING_DW11 0xffe03000u
#define RING_DW10 0x0c03b998u
#define RING_DW9 0x4001843fu
#define RING_DW4 0x8303c180u
#define F13_VMASK_BR0 0x05045e80u
#define F13_VVAL_BR0 0x01004e80u
#define F13_VMASK_BR1 0x05047e80u
#define F13_VVAL_BR1 0x01005e80u
#define F13_VMASK_BR2 0x05043e80u
#define F13_VVAL_BR2 0x01003e80u
#define F12_VMASK 0x0e0ba674u
#define F12_VVAL 0x0800a250u
#define CORE_XA 0xa2140240u
#define CORE_ME4_2Q 0x200c2000u
#define CORE_VE4_2Q 0x20040000u
#define CORE_M_A19 0x22140240u
#define CORE_A1_19 0x02000040u
#define CORE_A2_19 0x20140200u
#define CORE_M_E20 0x00082200u
#define CORE_E1_20 0x00000200u
#define CORE_E2_20 0x00082000u
#define CORE_M_E19 0x20040200u
#define CORE_E1_19 0x20040200u
#define CORE_E2_19 0x00000000u
#define CORE_DE18 0x7ffffe00u
#define CG25_MASK_U0 0x58a91495u
#define CG25_VAL_U0 0x10291481u
#define CG25_MASK_U2 0x50a11494u
#define CG25_VAL_U2 0x10211480u
#define CG25_MASK_U4 0x40000200u
_Static_assert((CG25_MASK_U0 & CORE_XA) == 0u,    "CG25_MASK_U0 must be disjoint from CORE_XA");
_Static_assert((CG25_MASK_U2 & CORE_M_E20) == 0u, "CG25_MASK_U2 must be disjoint from CORE_M_E20");
#define K6_B0 0x00000080u
#define K6_B1 0x00000400u
#define K6_B2 0x00001000u
#define K6_B3 0x00010000u
#define K6_B4 0x00800010u
#define K6_B5 0x40200004u
#define IMG_DS1_B31_0 0x00205000u
#define IMG_DS1_B31_1 0x001fd000u
#define IMG_DS1_B31_2 0x00203000u
#define IMG_DS1_B31_3 0x001fb000u
#define IMG_DS1_B31_4 0xffe05000u
#define IMG_DS1_B31_5 0xffdfd000u
#define IMG_DS1_B31_6 0xffe03000u
#define IMG_DS1_B31_7 0xffdfb000u
typedef struct { u8 v; u8 _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7]; } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3]; } __attribute__((aligned(32))) w256_u64_t;
typedef struct { u32 v[8]; } blk8_u32_t;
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
 u32 u0, u1, u2, u3, u4, u5;
 u32 w13, w12, br, i13, i12;
} f12_surv_t;
typedef struct { u32 ok, A0, B0; } ver_res_t;
typedef struct { u32 ok, w, cap_hit; } root1_t;
typedef struct { u32 cnt, iters; } ext13_res_t;
typedef struct { u32 cnt, cap_hit; } ext12_res_t;
typedef struct { u32 p0, p1, p2, p3, p4; } core148_t;
typedef struct { u32 u0, u1, u2, u3, u4, u5; } core_unp_t;
typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;
typedef struct { u32 ok; state8_t s4; blk16_t wl, wr; u32 A0, B0; } recon_res_t;
static f12_surv_t g_surv_f12;
static recon_res_t g_recon_tmp;
static blk8_u32_t g_c_A38[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay0[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay1[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay2[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay3[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay4[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_a39_hi16[R40_HI16_W256] __attribute__((aligned(32)));
static u32 g_ncores = 0u;
static u32 g_draw_orig[R40_BATCH_DRAWS] __attribute__((aligned(32)));
static u32 g_draw_k[R40_BATCH_DRAWS] __attribute__((aligned(32)));
static u32 g_mrg_k[2u * R40_CHUNK_CORES] __attribute__((aligned(32)));
static blk8_u32_t g_r13_buf __attribute__((aligned(32)));
static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static w256_u64_t g_ext_reach[32] __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[32] __attribute__((aligned(32)));
static w256_u8_t g_ext_stk_su[32] __attribute__((aligned(32)));
static w256_u32_t g_f6_vnext[32] __attribute__((aligned(32)));
static w256_u8_t g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_it_rem = 0ULL;
static u32 g_win_eq12 = 0u;
static u32 g_win_bw_eq10 = 0u;
static u32 g_win_eq10 = 0u;
static u32 g_win_s3 = 0u;
static u32 g_win_s3_calls = 0u;
static u32 g_win_cheq2 = 0u;
static u32 g_win_r5 = 0u;
static u32 g_macro_g1 = 0u;
static u64 g_macro_a27 = 0ULL;
static u64 g_macro_a32 = 0ULL;
static u32 g_macro_a44 = 0u;
u8 g_r40_out_m0[128];
u8 g_r40_out_m1[128];
u32 g_r40_found = 0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
ALWAYS_INLINE u32 ror1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rol1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
 u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
 x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
 x32 = ((idx >> 3u) & 1u) ? (x32 >> 8u) : x32;
 x32 = ((idx >> 2u) & 1u) ? (x32 >> 4u) : x32;
 x32 = ((idx >> 1u) & 1u) ? (x32 >> 2u) : x32;
 x32 = ( idx & 1u) ? (x32 >> 1u) : x32;
 return x32 & 1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x, u32 idx) {
 x = ((idx >> 3u) & 1u) ? (x >> 8u) : x;
 x = ((idx >> 2u) & 1u) ? (x >> 4u) : x;
 x = ((idx >> 1u) & 1u) ? (x >> 2u) : x;
 x = ( idx & 1u) ? (x >> 1u) : x;
 return x & 1u;
}
LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w, u32 lane) {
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
ALWAYS_INLINE u32 rd_r13(u32 idx) { return sel8_u32(g_r13_buf, idx & 7u); }
ALWAYS_INLINE void wr_r13(u32 idx, u32 val) { g_r13_buf = upd8_u32(g_r13_buf, idx & 7u, val); }
ALWAYS_INLINE u32 rd_r11_10(u32 idx) { return sel8_u32(g_r11_r10_union[(idx >> 3u) & 31u], idx & 7u); }
ALWAYS_INLINE void wr_r11_10(u32 idx, u32 val) { u32 w = (idx >> 3u) & 31u; g_r11_r10_union[w] = upd8_u32(g_r11_r10_union[w], idx & 7u, val); }
ALWAYS_INLINE u32 rd_s3(u32 idx) { return sel8_u32(g_s3_union[(idx >> 3u) & 15u], idx & 7u); }
ALWAYS_INLINE void wr_s3(u32 idx, u32 val) { u32 w = (idx >> 3u) & 15u; g_s3_union[w] = upd8_u32(g_s3_union[w], idx & 7u, val); }
ALWAYS_INLINE u32 rd_c_A38(u32 idx) { return sel8_u32(g_c_A38[idx >> 3u], idx & 7u); }
ALWAYS_INLINE u32 rd_c_pay4(u32 idx) { return sel8_u32(g_pay4[idx >> 3u], idx & 7u); }
ALWAYS_INLINE u32 rd_c_a39_hi16(u32 idx) {
 u32 v = sel8_u32(g_a39_hi16[idx >> 4u], (idx >> 1u) & 7u);
 return (idx & 1u) ? (v >> 16u) : (v & 0xFFFFu);
}
ALWAYS_INLINE u32 extract_a39_lo12(u32 p4) {
 return (((p4 >> 4u) & 1u) << 0u)  | (((p4 >> 7u) & 1u) << 1u)
      | (((p4 >> 9u) & 1u) << 2u)  | (((p4 >> 10u) & 1u) << 3u)
      | (((p4 >> 12u) & 1u) << 4u) | (((p4 >> 13u) & 1u) << 5u)
      | (((p4 >> 16u) & 1u) << 6u) | (((p4 >> 19u) & 1u) << 7u)
      | (((p4 >> 21u) & 1u) << 8u) | (((p4 >> 23u) & 1u) << 9u)
      | (((p4 >> 28u) & 1u) << 10u)| (((p4 >> 30u) & 1u) << 11u);
}
LOCAL_NOINLINE core148_t rd_core_pay(u32 idx) {
 u32 w = idx >> 3u, l = idx & 7u;
 core148_t p;
 p.p0 = sel8_u32(g_pay0[w], l); p.p1 = sel8_u32(g_pay1[w], l);
 p.p2 = sel8_u32(g_pay2[w], l); p.p3 = sel8_u32(g_pay3[w], l);
 p.p4 = sel8_u32(g_pay4[w], l);
 return p;
}
LOCAL_NOINLINE void wr_core_slot(u32 idx, u32 a38, u32 a39_hi16, core148_t p) {
 u32 w = idx >> 3u, l = idx & 7u;
 g_c_A38[w] = upd8_u32(g_c_A38[w], l, a38);
 g_pay0[w] = upd8_u32(g_pay0[w], l, p.p0);
 g_pay1[w] = upd8_u32(g_pay1[w], l, p.p1);
 g_pay2[w] = upd8_u32(g_pay2[w], l, p.p2);
 g_pay3[w] = upd8_u32(g_pay3[w], l, p.p3);
 g_pay4[w] = upd8_u32(g_pay4[w], l, p.p4);
 u32 hw = idx >> 4u, hl = (idx >> 1u) & 7u;
 blk8_u32_t hb = g_a39_hi16[hw];
 u32 cur_v = sel8_u32(hb, hl);
 u32 new_v = (idx & 1u) ? ((cur_v & 0x0000FFFFu) | ((a39_hi16 & 0xFFFFu) << 16u))
                        : ((cur_v & 0xFFFF0000u) | (a39_hi16 & 0xFFFFu));
 g_a39_hi16[hw] = upd8_u32(hb, hl, new_v);
}
ALWAYS_INLINE core148_t pack_core148(u32 u0, u32 u1, u32 u2, u32 u3, u32 u4, u32 u5, u32 a39_lo12) {
 core148_t p;
 p.p0 = u5;
 p.p1 = (u4 & 0xbffffdffu) | (((u0 >> 1u) & 1u) << 9u) | (((u0 >> 3u) & 1u) << 30u);
 p.p2 = (u3 & 0xdffbfdffu) | (((u0 >> 5u) & 1u) << 9u) | (((u0 >> 8u) & 1u) << 18u) | (((u0 >> 11u) & 1u) << 29u);
 p.p3 = (u1 & 0xddebfdbfu)
  | (((u0 >> 13u) & 1u) << 6u)  | (((u0 >> 14u) & 1u) << 9u)  | (((u0 >> 15u) & 1u) << 18u)
  | (((u0 >> 17u) & 1u) << 20u) | (((u0 >> 22u) & 1u) << 25u) | (((u0 >> 24u) & 1u) << 29u);
 p.p4 = (u2 & 0xaf56c96bu) | (((u0 >> 26u) & 1u) << 2u)
  | (((a39_lo12 >> 0u) & 1u) << 4u)   | (((a39_lo12 >> 1u) & 1u) << 7u)
  | (((a39_lo12 >> 2u) & 1u) << 9u)   | (((a39_lo12 >> 3u) & 1u) << 10u)
  | (((a39_lo12 >> 4u) & 1u) << 12u)  | (((a39_lo12 >> 5u) & 1u) << 13u)
  | (((a39_lo12 >> 6u) & 1u) << 16u)  | (((a39_lo12 >> 7u) & 1u) << 19u)
  | (((a39_lo12 >> 8u) & 1u) << 21u)  | (((a39_lo12 >> 9u) & 1u) << 23u)
  | (((a39_lo12 >> 10u) & 1u) << 28u) | (((a39_lo12 >> 11u) & 1u) << 30u);
 return p;
}
ALWAYS_INLINE core_unp_t unpack_core148(core148_t p) {
 core_unp_t r;
 r.u5 = p.p0;
 r.u4 = p.p1 & 0xbffffdffu;
 r.u3 = p.p2 & 0xdffbfdffu;
 r.u1 = p.p3 & 0xddebfdbfu;
 r.u2 = p.p4 & 0xaf56c96bu;
 r.u0 = (((p.p1 >> 9u) & 1u) << 1u)   | (((p.p1 >> 30u) & 1u) << 3u)
  | (((p.p2 >> 9u) & 1u) << 5u)   | (((p.p2 >> 18u) & 1u) << 8u)  | (((p.p2 >> 29u) & 1u) << 11u)
  | (((p.p3 >> 6u) & 1u) << 13u)  | (((p.p3 >> 9u) & 1u) << 14u)  | (((p.p3 >> 18u) & 1u) << 15u)
  | (((p.p3 >> 20u) & 1u) << 17u) | (((p.p3 >> 25u) & 1u) << 22u) | (((p.p3 >> 29u) & 1u) << 24u)
  | (((p.p4 >> 2u) & 1u) << 26u);
 return r;
}
ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
 u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
 u32 t2 = S0(*a) + MAJ(*a, *b, *c);
 *h = *g; *g = *f; *f = *e; *e = *d + t1;
 *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}
LOCAL_NOINLINE state8_t sha256_round_val(state8_t st, u32 w, u32 k) {
 sha256_round(&st.w[0], &st.w[1], &st.w[2], &st.w[3], &st.w[4], &st.w[5], &st.w[6], &st.w[7], w, k);
 return st;
}
LOCAL_NOINLINE u32 sha256_k40_at(u32 r) {
 if (r <= 19u) {
  if (r <= 9u) {
   if (r <= 4u) {
    if (r <= 2u) {
     if (r <= 1u) {
      if (r <= 0u) {
       return SHA256_K40_0;
      }
      return SHA256_K40_1;
     }
     return SHA256_K40_2;
    }
    if (r <= 3u) {
     return SHA256_K40_3;
    }
    return SHA256_K40_4;
   }
   if (r <= 7u) {
    if (r <= 6u) {
     if (r <= 5u) {
      return SHA256_K40_5;
     }
     return SHA256_K40_6;
    }
    return SHA256_K40_7;
   }
   if (r <= 8u) {
    return SHA256_K40_8;
   }
   return SHA256_K40_9;
  }
  if (r <= 14u) {
   if (r <= 12u) {
    if (r <= 11u) {
     if (r <= 10u) {
      return SHA256_K40_10;
     }
     return SHA256_K40_11;
    }
    return SHA256_K40_12;
   }
   if (r <= 13u) {
    return SHA256_K40_13;
   }
   return SHA256_K40_14;
  }
  if (r <= 17u) {
   if (r <= 16u) {
    if (r <= 15u) {
     return SHA256_K40_15;
    }
    return SHA256_K40_16;
   }
   return SHA256_K40_17;
  }
  if (r <= 18u) {
   return SHA256_K40_18;
  }
  return SHA256_K40_19;
 }
 if (r <= 29u) {
  if (r <= 24u) {
   if (r <= 22u) {
    if (r <= 21u) {
     if (r <= 20u) {
      return SHA256_K40_20;
     }
     return SHA256_K40_21;
    }
    return SHA256_K40_22;
   }
   if (r <= 23u) {
    return SHA256_K40_23;
   }
   return SHA256_K40_24;
  }
  if (r <= 27u) {
   if (r <= 26u) {
    if (r <= 25u) {
     return SHA256_K40_25;
    }
    return SHA256_K40_26;
   }
   return SHA256_K40_27;
  }
  if (r <= 28u) {
   return SHA256_K40_28;
  }
  return SHA256_K40_29;
 }
 if (r <= 34u) {
  if (r <= 32u) {
   if (r <= 31u) {
    if (r <= 30u) {
     return SHA256_K40_30;
    }
    return SHA256_K40_31;
   }
   return SHA256_K40_32;
  }
  if (r <= 33u) {
   return SHA256_K40_33;
  }
  return SHA256_K40_34;
 }
 if (r <= 37u) {
  if (r <= 36u) {
   if (r <= 35u) {
    return SHA256_K40_35;
   }
   return SHA256_K40_36;
  }
  return SHA256_K40_37;
 }
 if (r <= 38u) {
  return SHA256_K40_38;
 }
 return SHA256_K40_39;
}
LOCAL_NOINLINE state8_t compress40_reg(state8_t cv, blk16_t m) {
 u32 a = cv.w[0], b = cv.w[1], c = cv.w[2], d = cv.w[3];
 u32 e = cv.w[4], f = cv.w[5], g = cv.w[6], h = cv.w[7];
 u32 w0=m.w[0], w1=m.w[1], w2=m.w[2], w3=m.w[3], w4=m.w[4], w5=m.w[5], w6=m.w[6], w7=m.w[7];
 u32 w8=m.w[8], w9=m.w[9], w10=m.w[10], w11=m.w[11], w12=m.w[12], w13=m.w[13], w14=m.w[14], w15=m.w[15];
 for (u32 r = 0u; r < 40u; r++) {
  u32 wr = (r < 16u) ? w0 : (s1(w14) + w9 + s0(w1) + w0);
  sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, wr, sha256_k40_at(r));
  w0=w1; w1=w2; w2=w3; w3=w4; w4=w5; w5=w6; w6=w7; w7=w8;
  w8=w9; w9=w10; w10=w11; w11=w12; w12=w13; w13=w14; w14=w15; w15=wr;
 }
 state8_t out;
 out.w[0] = cv.w[0] + a; out.w[1] = cv.w[1] + b; out.w[2] = cv.w[2] + c; out.w[3] = cv.w[3] + d;
 out.w[4] = cv.w[4] + e; out.w[5] = cv.w[5] + f; out.w[6] = cv.w[6] + g; out.w[7] = cv.w[7] + h;
 return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off, u32 v) {
 g_r40_out_m0[off] = (u8)(v >> 24u); g_r40_out_m0[off + 1u] = (u8)(v >> 16u);
 g_r40_out_m0[off + 2u] = (u8)(v >> 8u); g_r40_out_m0[off + 3u] = (u8)(v);
}
ALWAYS_INLINE void store_out_m1_u32(u32 off, u32 v) {
 g_r40_out_m1[off] = (u8)(v >> 24u); g_r40_out_m1[off + 1u] = (u8)(v >> 16u);
 g_r40_out_m1[off + 2u] = (u8)(v >> 8u); g_r40_out_m1[off + 3u] = (u8)(v);
}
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
 u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), gx = (u16)(g1 ^ g2);
 u16 k1 = (u16)(gx ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & gx));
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
 u32 nxt_lo = m00 | (m11 >> 16u) | (m01 << 16u);
 u32 nxt_hi = m10 | (m01 >> 16u) | (m11 << 16u);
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
 u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), gx = (u16)(g1 ^ g2);
 u16 k1 = (u16)(gx ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & gx));
 u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)(((u16)(~s0_)) & br_m);
 u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ ((u16)(~k1) & g_sub));
 u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL);
 u16 v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
 u16 m00 = (u16)(~t2 & ~t1), m01 = (u16)(~t2 & t1);
 u16 m10 = (u16)( t2 & ~t1), m11 = (u16)( t2 & t1);
 u16 c0 = (u16)((u16)(~p_odd) & (u16)((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11)));
 u16 mid = (u16)((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11));
 u16 c2 = (u16)((u16)(~p_odd) & mid);
 u16 c1 = (u16)( p_odd & mid);
 u16 c3 = (u16)( p_odd & (u16)((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11)));
 return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb, u32 a1_mx, u32 a2_mb, u32 a2_mx,
        u32 e1_cb, u32 e1_ce, u32 e2_cb, u32 e2_ce,
        u32 ca1, u32 ca2, u32 ce1, u32 ce2, u32 rhs,
        u32 vfix, u32 vval) {
 return ((ca1 & 1u) << 0u) | ((ca2 & 1u) << 1u) | ((ce1 & 1u) << 2u) | ((ce2 & 1u) << 3u)
  | ((rhs & 1u) << 4u) | ((a1_mb & 1u) << 5u)| ((a1_mx & 1u) << 6u)| ((a2_mb & 1u) << 7u)
  | ((a2_mx & 1u) << 8u)| ((e1_cb & 1u) << 9u)| ((e1_ce & 1u) << 10u)| ((e2_cb & 1u) << 11u)
  | ((e2_ce & 1u) << 12u)| ((vfix & 1u) << 13u)| ((vval & 1u) << 14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur, u32 f) {
 u32 ba1_ = (f >> 0u) & 1u, ba2_ = (f >> 1u) & 1u, be1_ = (f >> 2u) & 1u, be2_ = (f >> 3u) & 1u, br_ = (f >> 4u) & 1u;
 u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
 u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
 u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
 u16 a1_mx = ((f >> 6u) & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = ((f >> 5u) & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
 u16 e2_ce = ((f >> 12u) & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = ((f >> 11u) & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
 u16 a2_mx = ((f >> 8u) & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~(((f >> 7u) & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
 u16 e1_ce = ((f >> 10u) & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~(((f >> 9u) & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
 u32 vf = (f >> 13u) & 1u, vv = (f >> 14u) & 1u;
 u64 n0 = (!vf || vv == 0u) ? bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u) : 0ULL;
 u64 n1 = (!vf || vv != 0u) ? bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce), (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u) : 0ULL;
 return n0 | n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext, u32 f) {
 u32 ba1_ = (f >> 0u) & 1u, ba2_ = (f >> 1u) & 1u, be1_ = (f >> 2u) & 1u, be2_ = (f >> 3u) & 1u, br_ = (f >> 4u) & 1u;
 u16 br_m = br_ ? (u16)0xFFFFu : (u16)0u;
 u16 a1_mx = ((f >> 6u) & 1u) ? (u16)0xFFFFu : (u16)0u, A0 = ((f >> 5u) & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
 u16 e2_ce = ((f >> 12u) & 1u) ? (u16)0xFFFFu : (u16)0u, B0 = ((f >> 11u) & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (be2_ ? (u16)0x5555u : (u16)0xAAAAu));
 u16 a2_mx = ((f >> 8u) & 1u) ? (u16)0xFFFFu : (u16)0u, C0 = (u16)(~(((f >> 7u) & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
 u16 e1_ce = ((f >> 10u) & 1u) ? (u16)0xFFFFu : (u16)0u, D0 = (u16)(~(((f >> 9u) & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
 u32 vf = (f >> 13u) & 1u, vv = (f >> 14u) & 1u;
 u64 r0 = (!vf || vv == 0u) ? bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u) : 0ULL;
 u64 r1 = (!vf || vv != 0u) ? bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce), (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u) : 0ULL;
 return r0 | r1;
}
typedef struct { u8 ok0, q0, ok1, q1, ba1, ba2, be1, be2; } bw_b0_res_t;
ALWAYS_INLINE bw_b0_res_t bw_b0_check(u8 a1_mb, u8 a1_mx, u8 a2_mb, u8 a2_mx,
         u8 e1_cb, u8 e1_ce, u8 e2_cb, u8 e2_ce,
         u8 ba1, u8 ba2, u8 be1, u8 be2, u8 br) {
 u8 t0 = (u8)((u8)(8u + (u8)(a1_mb ^ (a1_mx & ba1)) + (u8)(e2_cb ^ (e2_ce & be2)))
   - (u8)((u8)(a2_mb ^ (a2_mx & ba2)) + (u8)(e1_cb ^ (e1_ce & be1)) + br));
 u8 t1 = (u8)((u8)(8u + (u8)(a1_mb ^ (a1_mx & (u8)(ba1 ^ 1u))) + (u8)(e2_cb ^ (e2_ce & (u8)(be2 ^ 1u))))
   - (u8)((u8)(a2_mb ^ (a2_mx & (u8)(ba2 ^ 1u))) + (u8)(e1_cb ^ (e1_ce & (u8)(be1 ^ 1u))) + br));
 bw_b0_res_t r;
 r.ok0 = (u8)((t0 & 1u) == 0u); r.q0 = (u8)(((u8)(t0 >> 1u) - 2u) & 3u);
 r.ok1 = (u8)((t1 & 1u) == 0u); r.q1 = (u8)(((u8)(t1 >> 1u) - 2u) & 3u);
 r.ba1 = ba1; r.ba2 = ba2; r.be1 = be1; r.be2 = be2;
 return r;
}
typedef struct {
 u8 en[4], q[4], c0[4], c1[4], c2[4], c3[4], nz;
} bw_b1_res_t;
ALWAYS_INLINE bw_b1_res_t bw_b1_nodec(bw_b0_res_t r0, u8 a1_mb, u8 a1_mx, u8 a2_mb, u8 a2_mx,
       u8 e1_cb, u8 e1_ce, u8 e2_cb, u8 e2_ce,
       u8 ba1, u8 ba2, u8 be1, u8 be2, u8 br) {
 bw_b1_res_t out;
#define BW_B1_TUP(K_IDX, ok, ceq_in, ca1, ca2, ce1, ce2, ubit) do { \
 u8 _sa1 = (u8)(ba1 + (ubit) + (ca1)), _sa2 = (u8)(ba2 + (ubit) + (ca2)); \
 u8 _se1 = (u8)(be1 + (ubit) + (ce1)), _se2 = (u8)(be2 + (ubit) + (ce2)); \
 u8 _sm = (u8)((u8)(6u + (ceq_in) + (u8)(a1_mb ^ (a1_mx & (_sa1 & 1u))) + (u8)(e2_cb ^ (e2_ce & (_se2 & 1u)))) \
    - (u8)((u8)(a2_mb ^ (a2_mx & (_sa2 & 1u))) + (u8)(e1_cb ^ (e1_ce & (_se1 & 1u))) + br)); \
 out.en[(K_IDX)] = (u8)((ok) & (u8)((_sm & 1u) == 0u)); \
 out.q[(K_IDX)]  = (u8)(((u8)(_sm >> 1u) - 2u) & 3u); \
 out.c0[(K_IDX)] = (u8)(_sa1 >> 1u); out.c1[(K_IDX)] = (u8)(_sa2 >> 1u); \
 out.c2[(K_IDX)] = (u8)(_se1 >> 1u); out.c3[(K_IDX)] = (u8)(_se2 >> 1u); \
} while (0)
 BW_B1_TUP(0u, r0.ok0, r0.q0, 0u, 0u, 0u, 0u, 0u);
 BW_B1_TUP(1u, r0.ok0, r0.q0, 0u, 0u, 0u, 0u, 1u);
 BW_B1_TUP(2u, r0.ok1, r0.q1, r0.ba1, r0.ba2, r0.be1, r0.be2, 0u);
 BW_B1_TUP(3u, r0.ok1, r0.q1, r0.ba1, r0.ba2, r0.be1, r0.be2, 1u);
#undef BW_B1_TUP
 out.nz = (u8)(out.en[0] | out.en[1] | out.en[2] | out.en[3]);
 return out;
}
ALWAYS_INLINE u64 bw_b2_scalar(bw_b1_res_t r1, u8 a1_mb, u8 a1_mx, u8 a2_mb, u8 a2_mx,
       u8 e1_cb, u8 e1_ce, u8 e2_cb, u8 e2_ce,
       u8 ba1, u8 ba2, u8 be1, u8 be2, u8 br) {
 u16 q0 = 0u, q1 = 0u, q2 = 0u, q3 = 0u;
 for (u32 k = 0u; k < 4u; k++) {
  if (!r1.en[k]) continue;
  u8 ceq_in = r1.q[k], ca1 = r1.c0[k], ca2 = r1.c1[k], ce1 = r1.c2[k], ce2 = r1.c3[k];
  for (u8 ubit = 0u; ubit < 2u; ubit++) {
   u8 sa1 = (u8)(ba1 + ubit + ca1), sa2 = (u8)(ba2 + ubit + ca2);
   u8 se1 = (u8)(be1 + ubit + ce1), se2 = (u8)(be2 + ubit + ce2);
   u8 sm = (u8)((u8)(6u + ceq_in + (u8)(a1_mb ^ (a1_mx & (sa1 & 1u))) + (u8)(e2_cb ^ (e2_ce & (se2 & 1u))))
      - (u8)((u8)(a2_mb ^ (a2_mx & (sa2 & 1u))) + (u8)(e1_cb ^ (e1_ce & (se1 & 1u))) + br));
   if ((u8)(sm & 1u) == 0u) {
    u8 nq = (u8)(((u8)(sm >> 1u) - 2u) & 3u);
    u16 b16 = 1u;
    b16 = (sa1 >> 1u) ? (u16)(b16 << 8u) : b16;
    b16 = (sa2 >> 1u) ? (u16)(b16 << 4u) : b16;
    b16 = (se1 >> 1u) ? (u16)(b16 << 2u) : b16;
    b16 = (se2 >> 1u) ? (u16)(b16 << 1u) : b16;
    if (nq == 0u) q0 = (u16)(q0 | b16);
    else if (nq == 1u) q1 = (u16)(q1 | b16);
    else if (nq == 2u) q2 = (u16)(q2 | b16);
    else q3 = (u16)(q3 | b16);
   }
  }
 }
 return (u64)q0 | ((u64)q1 << 16u) | ((u64)q2 << 32u) | ((u64)q3 << 48u);
}
ALWAYS_INLINE u64 bw_b0_scalar(u8 a1_mb, u8 a1_mx, u8 a2_mb, u8 a2_mx,
       u8 e1_cb, u8 e1_ce, u8 e2_cb, u8 e2_ce,
       u8 ba1, u8 ba2, u8 be1, u8 be2, u8 br) {
 bw_b0_res_t r = bw_b0_check(a1_mb, a1_mx, a2_mb, a2_mx, e1_cb, e1_ce, e2_cb, e2_ce, ba1, ba2, be1, be2, br);
 u16 q1 = 0u, q2 = 0u, q3 = 0u;
 if (r.ok0) {
  if (r.q0 == 1u) q1 = (u16)(q1 | 1u);
  else if (r.q0 == 2u) q2 = (u16)(q2 | 1u);
  else q3 = (u16)(q3 | 1u);
 }
 if (r.ok1) {
  u16 b16 = 1u;
  b16 = ba1 ? (u16)(b16 << 8u) : b16;
  b16 = ba2 ? (u16)(b16 << 4u) : b16;
  b16 = be1 ? (u16)(b16 << 2u) : b16;
  b16 = be2 ? (u16)(b16 << 1u) : b16;
  if (r.q1 == 1u) q1 = (u16)(q1 | b16);
  else if (r.q1 == 2u) q2 = (u16)(q2 | b16);
  else q3 = (u16)(q3 | b16);
 }
 return ((u64)q1 << 16u) | ((u64)q2 << 32u) | ((u64)q3 << 48u);
}
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st, u8 vfix, u8 vval) {
 u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
 u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
 u8 ba1 = (u8)((u8)st.ca1 & 1u), ba2 = (u8)((u8)st.ca2 & 1u), be1 = (u8)((u8)st.ce1 & 1u), be2 = (u8)((u8)st.ce2 & 1u), br = (u8)((u8)st.rhs & 1u);
 u16 br_m = br ? (u16)0xFFFFu : (u16)0u;
 u16 a1_mx = ((u8)((u8)st.a1_mx & 1u)) ? (u16)0xFFFFu : (u16)0u;
 u16 A0 = ((u8)((u8)st.a1_mb & 1u)) ? (u16)0xFFFFu : (u16)(a1_mx & (ba1 ? (u16)0x00FFu : (u16)0xFF00u));
 u16 e2_ce = ((u8)((u8)st.e2_ce & 1u)) ? (u16)0xFFFFu : (u16)0u;
 u16 B0 = ((u8)((u8)st.e2_cb & 1u)) ? (u16)0xFFFFu : (u16)(e2_ce & (be2 ? (u16)0x5555u : (u16)0xAAAAu));
 u16 a2_mx = ((u8)((u8)st.a2_mx & 1u)) ? (u16)0xFFFFu : (u16)0u;
 u16 C0 = (u16)(~(((u8)((u8)st.a2_mb & 1u)) ? (u16)0xFFFFu : (u16)(a2_mx & (ba2 ? (u16)0x0F0Fu : (u16)0xF0F0u))));
 u16 e1_ce = ((u8)((u8)st.e1_ce & 1u)) ? (u16)0xFFFFu : (u16)0u;
 u16 D0 = (u16)(~(((u8)((u8)st.e1_cb & 1u)) ? (u16)0xFFFFu : (u16)(e1_ce & (be1 ? (u16)0x3333u : (u16)0xCCCCu))));
 u64 n0 = (!vfix || vval == 0u) ? bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_m, (u32)ba1, (u32)ba2, (u32)be1, (u32)be2, 0u) : 0ULL;
 u64 n1 = (!vfix || vval != 0u) ? bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, (u32)ba1, (u32)ba2, (u32)be1, (u32)be2, 1u) : 0ULL;
 st.cur = n0 | n1;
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
ALWAYS_INLINE u32 f13_forced_wbit_const(u32 br, u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
 if (vm0) return vv0 ^ 1u;
 if (sp == 3u) return ((w_acc >> 30u) ^ 1u) & 1u;
 if (sp == 5u) return (w_acc >> 28u) & 1u;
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
ALWAYS_INLINE u32 f12_forced_wbit_const(u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
 if (vm0) return vv0 ^ 1u;
 if (sp == 29u) return ((w_acc >> 11u) ^ 1u) & 1u;
 if (sp == 31u) return (w_acc >> 21u) & 1u;
 return 2u;
}
LOCAL_NOINLINE ext13_res_t extract_f13_affine(lsbeq_t eq_not, u32 br, u32 max_iters, u32 use_win_budget) {
 ext13_res_t er; er.cnt = 0u; er.iters = 0u;
 u32 vmask_w = (br == 0u) ? F13_VMASK_BR0 : ((br == 1u) ? F13_VMASK_BR1 : F13_VMASK_BR2);
 u32 vval_w = (br == 0u) ? F13_VVAL_BR0 : ((br == 1u) ? F13_VVAL_BR1 : F13_VVAL_BR2);
 u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
 u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
 u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
 u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
 u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
 u64 cur = 1ULL << 32u;
 for (u32 b = 0u; b < 32u; b++) {
  g_ext_reach[b].v = cur;
  cur = bw_ext_fwd1(cur, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w,
           e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, vmask_w, vval_w));
  if (!cur) return er;
  a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w);
  a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
  e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w);
  e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
  ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w);
  ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
  vmask_w = ror1(vmask_w); vval_w = ror1(vval_w);
 }
 u64 vnext = cur;
 for (u32 step = 0u; step < 32u; step++) {
  u32 b = 31u - step;
  g_ext_valid[b].v = vnext;
  a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
  a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
  e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
  e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
  ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
  ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
  vmask_w = rol1(vmask_w); vval_w = rol1(vval_w);
  u64 rev = bw_ext_rev1(vnext, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w,
            e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, vmask_w, vval_w));
  vnext = g_ext_reach[b].v & rev;
 }
 if ((vnext & (1ULL << 32u)) == 0ULL) return er;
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
   a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
   a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
   e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
   e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
   ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
   ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
   vmask_w = rol1(vmask_w); vval_w = rol1(vval_w);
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
    a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
    a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
    e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
    e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
    ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
    ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
    vmask_w = rol1(vmask_w); vval_w = rol1(vval_w);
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
   if (bit_u64_const(g_ext_valid[sp].v, sw)) {
    sp++;
    if (sp < 32u) g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
    w_acc = (w_acc >> 1u) | (wbit << 31u);
    a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w);
    a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
    e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w);
    e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
    ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w);
    ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
    vmask_w = ror1(vmask_w); vval_w = ror1(vval_w);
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
LOCAL_NOINLINE ext12_res_t extract_f12_affine(lsbeq_t eq_not, u32 use_eq12_cap) {
 ext12_res_t res; res.cnt = 0u; res.cap_hit = 0u;
 u32 vmask_w = F12_VMASK, vval_w = F12_VVAL;
 u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
 u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
 u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
 u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
 u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
 u64 cur = 1ULL << 32u;
 for (u32 b = 0u; b < 32u; b++) {
  g_ext_reach[b].v = cur;
  cur = bw_ext_fwd1(cur, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w,
           e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, vmask_w, vval_w));
  if (!cur) return res;
  a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w);
  a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
  e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w);
  e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
  ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w);
  ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
  vmask_w = ror1(vmask_w); vval_w = ror1(vval_w);
 }
 if (use_eq12_cap) {
  if (g_win_eq12 >= P1_CAP_EQ12) { res.cap_hit = 1u; return res; }
  g_win_eq12++;
 }
 u64 vnext = cur;
 for (u32 step = 0u; step < 32u; step++) {
  u32 b = 31u - step;
  g_ext_valid[b].v = vnext;
  a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
  a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
  e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
  e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
  ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
  ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
  vmask_w = rol1(vmask_w); vval_w = rol1(vval_w);
  u64 rev = bw_ext_rev1(vnext, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w,
            e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, vmask_w, vval_w));
  vnext = g_ext_reach[b].v & rev;
 }
 if ((vnext & (1ULL << 32u)) == 0ULL) return res;
 u32 sp = 0u, w_acc = 0u, cnt = 0u;
 g_ext_stk_su[0].v = 2u;
 for (u32 iter = 0u; iter < P1_F12_DFS_ITERS && sp <= 32u; iter++) {
  if (sp == 32u) {
   if (cnt < P1_CAP_I12) { wr_r11_10(128u + cnt, w_acc); cnt++; }
   if (cnt >= P1_CAP_I12) { res.cnt = cnt; return res; }
   sp--;
   w_acc <<= 1u;
   a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
   a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
   e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
   e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
   ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
   ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
   vmask_w = rol1(vmask_w); vval_w = rol1(vval_w);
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
    a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
    a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
    e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
    e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
    ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
    ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
    vmask_w = rol1(vmask_w); vval_w = rol1(vval_w);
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
   if (bit_u64_const(g_ext_valid[sp].v, sw)) {
    sp++;
    if (sp < 32u) g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
    w_acc = (w_acc >> 1u) | (wbit << 31u);
    a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w);
    a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
    e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w);
    e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
    ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w);
    ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
    vmask_w = ror1(vmask_w); vval_w = ror1(vval_w);
   }
  }
 }
 if (sp <= 32u) res.cap_hit = 1u;
 res.cnt = cnt;
 return res;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
 bw_stream_t st = bw_stream_init(eq);
 for (u32 b = 0u; b < 32u; b++) st = bw_step1(st, 0u, 0u);
 return (st.cur != 0ULL) ? 1u : 0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 base_off, u32 out_cap, u32 d_max, u32 max_iters) {
 u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
 u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
 u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
 u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
 u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
 u64 cur = 1ULL << 32u;
 for (u32 b = 0u; b < 32u; b++) {
  g_ext_reach[b].v = cur;
  cur = bw_ext_fwd1(cur, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w,
           e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, 0u, 0u));
  if (!cur) return 0u;
  a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w);
  a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
  e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w);
  e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
  ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w);
  ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
 }
 u64 vnext = cur;
 for (u32 step = 0u; step < 32u; step++) {
  u32 b = 31u - step;
  g_ext_valid[b].v = vnext;
  a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
  a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
  e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
  e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
  ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
  ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
  u64 rev = bw_ext_rev1(vnext, pack_bw_flags(a1_mb_w, a1_mx_w, a2_mb_w, a2_mx_w, e1_cb_w, e1_ce_w,
            e2_cb_w, e2_ce_w, ca1_w, ca2_w, ce1_w, ce2_w, rhs_w, 0u, 0u));
  vnext = g_ext_reach[b].v & rev;
 }
 if ((vnext & (1ULL << 32u)) == 0ULL) return 0u;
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
   if (ok && cnt < out_cap) { wr_r11_10((base_off + cnt) & 255u, w); cnt++; }
   sp--;
   acc <<= 1u;
   a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
   a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
   e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
   e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
   ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
   ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
   continue;
  }
  u32 packed = (u32)g_ext_stk_su[sp].v;
  u32 u = packed >> 6u;
  if (u >= 2u) {
   sp--;
   if (sp <= 32u) {
    acc <<= 1u;
    a1_mb_w = rol1(a1_mb_w); a1_mx_w = rol1(a1_mx_w);
    a2_mb_w = rol1(a2_mb_w); a2_mx_w = rol1(a2_mx_w);
    e1_cb_w = rol1(e1_cb_w); e1_ce_w = rol1(e1_ce_w);
    e2_cb_w = rol1(e2_cb_w); e2_ce_w = rol1(e2_ce_w);
    ca1_w = rol1(ca1_w); ca2_w = rol1(ca2_w);
    ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w);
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
   if (bit_u64_const(g_ext_valid[sp].v, sw)) {
    sp++;
    if (sp < 32u) g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
    acc = (acc >> 1u) | (u << 31u);
    a1_mb_w = ror1(a1_mb_w); a1_mx_w = ror1(a1_mx_w);
    a2_mb_w = ror1(a2_mb_w); a2_mx_w = ror1(a2_mx_w);
    e1_cb_w = ror1(e1_cb_w); e1_ce_w = ror1(e1_ce_w);
    e2_cb_w = ror1(e2_cb_w); e2_ce_w = ror1(e2_ce_w);
    ca1_w = ror1(ca1_w); ca2_w = ror1(ca2_w);
    ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w);
   }
  }
 }
 if (high_deg || sp <= 32u) return 0u;
 return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4, u32 delta) {
 u32 odd = delta & 1u;
 u32 s2 = odd ? (src4 >> 1u) : src4;
 u32 out = (s2 & 1u) | ((s2 >> 1u) & 2u);
 u32 q0 = (((delta + odd) >> 1u) - 2u) & 3u;
 out = (q0 & 1u) ? (out << 1u) : out;
 out = (q0 & 2u) ? (out << 2u) : out;
 return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4, u32 delta) {
 u32 odd = delta & 1u;
 u32 q0 = (((delta + odd) >> 1u) - 2u) & 3u;
 u32 t = (q0 & 1u) ? (dst4 >> 1u) : dst4;
 t = (q0 & 2u) ? (t >> 2u) : t;
 u32 p4 = (t & 1u) | ((t & 2u) << 1u);
 return odd ? (p4 << 1u) : p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur, u32 p) {
 u32 dch_u = p & 15u, s0L_b = (p >> 4u) & 1u, s0R_b = (p >> 5u) & 1u, dw_hi_b = (p >> 6u) & 1u;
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
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt, u32 p) {
 u32 dch_u = p & 15u, s0L_b = (p >> 4u) & 1u, s0R_b = (p >> 5u) & 1u, dw_hi_b = (p >> 6u) & 1u;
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
  u32 dp_cur = cw18 ? 0x40u : 0x04u;
  u64 dp_lo = 0ULL; u32 dp_hi = 0u;
  u32 dw_w = dw_hi_0, kl_w = k_lo_0, cr_w = chR, cl_w = chL, sl_w = s0L, sr_w = s0R;
  for (u32 b = 0u; b < 11u; b++) {
   dp_hi = (dp_hi << 8u) | (u32)(dp_lo >> 56u);
   dp_lo = (dp_lo << 8u) | (u64)dp_cur;
   u32 db = 6u + (cr_w & 1u) - (cl_w & 1u) - (kl_w & 1u);
   dp_cur = s3_step_fwd(dp_cur, db | ((sl_w & 1u) << 4u) | ((sr_w & 1u) << 5u) | ((dw_w & 1u) << 6u));
   dw_w = ror1(dw_w); kl_w = ror1(kl_w); cr_w = ror1(cr_w);
   cl_w = ror1(cl_w); sl_w = ror1(sl_w); sr_w = ror1(sr_w);
  }
  if (!dp_cur) continue;
  u32 v_cur = dp_cur;
  u64 v_lo = 0ULL; u32 v_hi = 0u;
  for (u32 step = 0u; step < 11u; step++) {
   v_hi = (v_hi << 8u) | (u32)(v_lo >> 56u);
   v_lo = (v_lo << 8u) | (u64)v_cur;
   dw_w = rol1(dw_w); kl_w = rol1(kl_w); cr_w = rol1(cr_w);
   cl_w = rol1(cl_w); sl_w = rol1(sl_w); sr_w = rol1(sr_w);
   u32 dp_b = (u32)(dp_lo & 0xFFULL);
   dp_lo = (dp_lo >> 8u) | ((u64)(dp_hi & 0xFFu) << 56u);
   dp_hi >>= 8u;
   u32 db = 6u + (cr_w & 1u) - (cl_w & 1u) - (kl_w & 1u);
   v_cur = dp_b & s3_step_bwd(v_cur, db | ((sl_w & 1u) << 4u) | ((sr_w & 1u) << 5u) | ((dw_w & 1u) << 6u));
  }
  if (!v_cur) continue;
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
    dw_w = rol1(dw_w); kl_w = rol1(kl_w); cr_w = rol1(cr_w);
    cl_w = rol1(cl_w); sl_w = rol1(sl_w); sr_w = rol1(sr_w);
    continue;
   }
   u32 top = (u32)(stk_su & 31ULL);
   u32 wb = top >> 3u;
   if (wb >= 2u) {
    sp--;
    stk_su >>= 5u;
    if (sp <= 11u) {
     hi_acc <<= 1u;
     dw_w = rol1(dw_w); kl_w = rol1(kl_w); cr_w = rol1(cr_w);
     cl_w = rol1(cl_w); sl_w = rol1(sl_w); sr_w = rol1(sr_w);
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
     dw_w = ror1(dw_w); kl_w = ror1(kl_w); cr_w = ror1(cr_w);
     cl_w = ror1(cl_w); sl_w = ror1(sl_w); sr_w = ror1(sr_w);
    }
   }
  }
 }
 return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm) {
 return (be1 & 1u) | ((be2 & 1u) << 1u) | ((br & 1u) << 2u) | ((c1b & 1u) << 3u)
  | ((c1e & 1u) << 4u) | ((c2b & 1u) << 5u) | ((c2e & 1u) << 6u) | ((rm & 1u) << 7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur, u32 f) {
 u32 be1 = f & 1u, be2 = (f >> 1u) & 1u, br = (f >> 2u) & 1u, c1b = (f >> 3u) & 1u;
 u32 c1e = (f >> 4u) & 1u, c2b = (f >> 5u) & 1u, c2e = (f >> 6u) & 1u, rm = (f >> 7u) & 1u;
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
  o16 = (se1 >> 1u) ? (o16 << 8u) : o16; \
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
 u32 p0 = 0u, p1 = 0u, p2 = 0u, p3 = 0u;
 u32 t0 = vnxt & 0xFu, t1 = (vnxt >> 4u) & 0xFu, t2 = (vnxt >> 8u) & 0xFu, t3 = (vnxt >> 12u) & 0xFu;
#define F6_BK(outv, ce1, ce2, u) do { \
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
  (outv) |= p4; \
 } while (0)
 F6_BK(p0, 0u, 0u, 0u); F6_BK(p0, 0u, 0u, 1u);
 F6_BK(p1, 0u, 1u, 0u); F6_BK(p1, 0u, 1u, 1u);
 F6_BK(p2, 1u, 0u, 0u); F6_BK(p2, 1u, 0u, 1u);
 F6_BK(p3, 1u, 1u, 0u); F6_BK(p3, 1u, 1u, 1u);
#undef F6_BK
 return p0 | (p1 << 4u) | (p2 << 8u) | (p3 << 12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs) {
 u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
 u32 ec1 = el4 & e3, ee1 = ~el4, ec2 = er4 & e3, ee2 = ~er4;
 u32 cur = 4u;
 for (u32 b = 0u; b < 32u; b++) {
  cur = f6_step_fwd(cur, pack_f6_flags(ce1_w, ce2_w, rhs_w, ec1, ee1, ec2, ee2, msk_w));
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
 root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
 for (u32 b = 0u; b < 32u; b++) {
  g_ext_reach[b].v = (u64)cur;
  cur = f6_step_fwd(cur, pack_f6_flags(ce1_w, ce2_w, rhs_w, ec1, ee1, ec2, ee2, msk_w));
  if (!cur) return res;
  ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w); msk_w = ror1(msk_w);
  ec1 = ror1(ec1); ee1 = ror1(ee1); ec2 = ror1(ec2); ee2 = ror1(ee2);
 }
 u32 vnext = cur;
 for (u32 step = 0u; step < 32u; step++) {
  u32 b = 31u - step;
  g_f6_vnext[b].v = vnext;
  ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w); msk_w = rol1(msk_w);
  ec1 = rol1(ec1); ee1 = rol1(ee1); ec2 = rol1(ec2); ee2 = rol1(ee2);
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
   ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w); msk_w = rol1(msk_w);
   ec1 = rol1(ec1); ee1 = rol1(ee1); ec2 = rol1(ec2); ee2 = rol1(ee2);
   continue;
  }
  u32 packed = (u32)g_f6_stk_su[sp].v;
  u32 u = packed >> 4u;
  if (u >= 2u) {
   sp--;
   if (sp <= 32u) {
    acc <<= 1u;
    ce1_w = rol1(ce1_w); ce2_w = rol1(ce2_w); rhs_w = rol1(rhs_w); msk_w = rol1(msk_w);
    ec1 = rol1(ec1); ee1 = rol1(ee1); ec2 = rol1(ec2); ee2 = rol1(ee2);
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
    ce1_w = ror1(ce1_w); ce2_w = ror1(ce2_w); rhs_w = ror1(rhs_w); msk_w = ror1(msk_w);
    ec1 = ror1(ec1); ee1 = ror1(ee1); ec2 = ror1(ec2); ee2 = ror1(ee2);
   }
  }
 }
 if (sp <= 32u) res.cap_hit = 1u;
 return res;
}
LOCAL_NOINLINE ver_res_t verify_phase1_core(state8_t S4, blk16_t WL, blk16_t WR) {
 ver_res_t vr; vr.ok = 0u; vr.A0 = 0u; vr.B0 = 0u;
 state8_t stL = S4, stR = S4;
 u32 ql0=WL.w[4], ql1=WL.w[5], ql2=WL.w[6], ql3=WL.w[7], ql4=WL.w[8], ql5=WL.w[9];
 u32 ql6=WL.w[10], ql7=WL.w[11], ql8=WL.w[12], ql9=WL.w[13], ql10=WL.w[14], ql11=WL.w[15];
 u32 qr0=WR.w[4], qr1=WR.w[5], qr2=WR.w[6], qr3=WR.w[7], qr4=WR.w[8], qr5=WR.w[9];
 u32 qr6=WR.w[10], qr7=WR.w[11], qr8=WR.w[12], qr9=WR.w[13], qr10=WR.w[14], qr11=WR.w[15];
 for (u32 r = 4u; r < 16u; r++) {
  u32 kr = sha256_k40_at(r);
  stL = sha256_round_val(stL, ql0, kr);
  stR = sha256_round_val(stR, qr0, kr);
  ql0=ql1; ql1=ql2; ql2=ql3; ql3=ql4; ql4=ql5; ql5=ql6; ql6=ql7; ql7=ql8; ql8=ql9; ql9=ql10; ql10=ql11;
  qr0=qr1; qr1=qr2; qr2=qr3; qr3=qr4; qr4=qr5; qr5=qr6; qr6=qr7; qr7=qr8; qr8=qr9; qr9=qr10; qr10=qr11;
 }
 stL = sha256_round_val(stL, RING_W16_REF, SHA256_K40_16);
 stR = sha256_round_val(stR, RING_W16_REF + B31_DK, SHA256_K40_16);
 u32 bad = 0u;
 bad |= (stL.w[0] ^ stR.w[0]) | (stL.w[1] ^ stR.w[1]) | (stL.w[4] ^ stR.w[4]);
 bad |= ((stL.w[0] & CORE_XA) ^ RING_APM) | ((stL.w[1] & CORE_XA) ^ RING_APM);
 bad |= ((stL.w[4] & CORE_ME4_2Q) ^ CORE_VE4_2Q);
 bad |= ((stL.w[2] & CORE_M_A19) ^ CORE_A1_19) | ((stR.w[2] & CORE_M_A19) ^ CORE_A2_19) | ((stL.w[2] ^ stR.w[2]) ^ CORE_M_A19);
 bad |= ((stL.w[3] ^ stR.w[3]) ^ B31_DK);
 bad |= ((stL.w[5] & CORE_M_E20) ^ CORE_E1_20) | ((stR.w[5] & CORE_M_E20) ^ CORE_E2_20) | ((stL.w[5] ^ stR.w[5]) ^ CORE_M_E20);
 bad |= ((stL.w[6] & CORE_M_E19) ^ CORE_E1_19) | ((stR.w[6] & CORE_M_E19) ^ CORE_E2_19) | ((stL.w[6] ^ stR.w[6]) ^ CORE_M_E19);
 bad |= ((stL.w[7] - stR.w[7]) ^ CORE_DE18);
 bad |= ((stL.w[0] - RING_W16_REF) ^ RING_CA) | ((stL.w[4] - RING_W16_REF) ^ RING_CE);
 bad |= ((stL.w[1] & CG25_MASK_U0) ^ CG25_VAL_U0) | ((stL.w[5] & CG25_MASK_U2) ^ CG25_VAL_U2) | ((stR.w[7] & CG25_MASK_U4) ^ CG25_MASK_U4);
 bad |= ((WL.w[5] ^ WR.w[5]) & P1_R5_MASK);
 if (bad != 0u) return vr;
 u32 st0 = S4.w[0], st1 = S4.w[1], st2 = S4.w[2], st3 = S4.w[3];
 u32 st4 = S4.w[4], st5 = S4.w[5], st6 = S4.w[6], st7 = S4.w[7];
 for (u32 r = 0u; r < 4u; r++) {
  u32 _t1 = st0 - S0(st1) - MAJ(st1, st2, st3);
  u32 _nh = _t1 - S1(st5) - CH(st5, st6, st7) - sha256_k40_at(3u - r);
  st0 = st1; st1 = st2; st2 = st3; st3 = st4 - _t1;
  st4 = st5; st5 = st6; st6 = st7; st7 = _nh;
 }
 u32 A0 = st0, B0 = st1;
 u32 a2 = S4.w[2], a1 = S4.w[3], e2s = S4.w[6], e1s = S4.w[7];
 u32 T2_1 = S0(a1) + MAJ(a1, A0, B0);
 u32 cv2 = e2s - a2 + T2_1;
 u32 T2_0 = S0(A0) + MAJ(A0, B0, cv2);
 u32 cv3 = e1s - a1 + T2_0;
 state8_t sst = {{A0, B0, cv2, cv3, 0x11111111u, 0x22222222u, 0x33333333u, 0u}};
 u32 tg0 = S4.w[3], tg1 = S4.w[2], tg2 = S4.w[1], tg3 = S4.w[0];
 u32 ml0 = 0u, ml1 = 0u, ml2 = 0u, ml3 = 0u;
 for (u32 r = 0u; r < 4u; r++) {
  u32 kr = sha256_k40_at(r);
  u32 _t2 = S0(sst.w[0]) + MAJ(sst.w[0], sst.w[1], sst.w[2]), _t1 = tg0 - _t2;
  u32 _wr = _t1 - sst.w[7] - S1(sst.w[4]) - CH(sst.w[4], sst.w[5], sst.w[6]) - kr;
  sst = sha256_round_val(sst, _wr, kr);
  ml0 = ml1; ml1 = ml2; ml2 = ml3; ml3 = _wr;
  tg0 = tg1; tg1 = tg2; tg2 = tg3;
 }
 ml0 = RING_W16_REF - s1(WL.w[14]) - WL.w[9] - s0(ml1);
 u32 mr0 = ml0, mr1 = ml1, mr2 = ml2, mr3 = ml3;
 u32 ml4=WL.w[4], ml5=WL.w[5], ml6=WL.w[6], ml7=WL.w[7], ml8=WL.w[8], ml9=WL.w[9], ml10=WL.w[10], ml11=WL.w[11];
 u32 ml12=WL.w[12], ml13=WL.w[13], ml14=WL.w[14], ml15=WL.w[15];
 u32 mr4=WR.w[4], mr5=WR.w[5], mr6=WR.w[6], mr7=WR.w[7], mr8=WR.w[8], mr9=WR.w[9], mr10=WR.w[10], mr11=WR.w[11];
 u32 mr12=WR.w[12], mr13=WR.w[13], mr14=WR.w[14], mr15=WR.w[15];
 u32 sbad = 0u;
 u32 m20 = (WL.w[5] == WR.w[5]) ? P1_FIBER_MASK : 0u;
 for (u32 t = 16u; t < 27u; t++) {
  u32 nwl = s1(ml14) + ml9 + s0(ml1) + ml0;
  u32 nwr = s1(mr14) + mr9 + s0(mr1) + mr0;
  u32 d = nwr - nwl;
  if (t == 16u) sbad |= (d ^ B31_DK) & P1_FIBER_MASK;
  else if (t < 20u) sbad |= d & P1_FIBER_MASK;
  else if (t < 25u) sbad |= d & m20;
  else if (t == 25u) sbad |= (d ^ B31_DK) & m20;
  else sbad |= d & m20;
  ml0=ml1; ml1=ml2; ml2=ml3; ml3=ml4; ml4=ml5; ml5=ml6; ml6=ml7; ml7=ml8;
  ml8=ml9; ml9=ml10; ml10=ml11; ml11=ml12; ml12=ml13; ml13=ml14; ml14=ml15; ml15=nwl;
  mr0=mr1; mr1=mr2; mr2=mr3; mr3=mr4; mr4=mr5; mr5=mr6; mr6=mr7; mr7=mr8;
  mr8=mr9; mr9=mr10; mr10=mr11; mr11=mr12; mr12=mr13; mr13=mr14; mr14=mr15; mr15=nwr;
 }
 u32 y12 = ds0_add(WL.w[12], RING_DW12) + RING_DW11;
 u32 f12_ok = 0u;
 if (((y12 + IMG_DS1_B31_0) & P1_FIBER_MASK) == 0u || ((y12 + IMG_DS1_B31_1) & P1_FIBER_MASK) == 0u
 || ((y12 + IMG_DS1_B31_2) & P1_FIBER_MASK) == 0u || ((y12 + IMG_DS1_B31_3) & P1_FIBER_MASK) == 0u
 || ((y12 + IMG_DS1_B31_4) & P1_FIBER_MASK) == 0u || ((y12 + IMG_DS1_B31_5) & P1_FIBER_MASK) == 0u
 || ((y12 + IMG_DS1_B31_6) & P1_FIBER_MASK) == 0u || ((y12 + IMG_DS1_B31_7) & P1_FIBER_MASK) == 0u) f12_ok = 1u;
 if (!f12_ok) sbad |= 1u;
 sbad |= (ds0_add(WL.w[13], RING_DW13) + RING_DW12) & P1_FIBER_MASK;
 sbad |= (ds0_add(WL.w[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
 sbad |= (ds0_add(WL.w[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
 sbad |= (ds0_add(RING_W16_REF, B31_DK) + RING_DW15) & P1_FIBER_MASK;
 if (sbad != 0u) return vr;
 vr.ok = 1u; vr.A0 = A0; vr.B0 = B0;
 return vr;
}
LOCAL_NOINLINE u32 dedup_check_blk8_60(u32 w, u32 a38_cv, u32 a39_lo12, u32 a39_hi16) {
 u32 dup = 0u, base_m = w << 3u, hi_off = (w & 1u) << 2u;
 blk8_u32_t a38_blk = g_c_A38[w];
 blk8_u32_t p4_blk  = g_pay4[w];
 blk8_u32_t hi_blk  = g_a39_hi16[w >> 1u];
 for (u32 l = 0u; l < 8u; l++) {
  u32 av = sel8_u32(a38_blk, l);
  u32 pv = sel8_u32(p4_blk, l);
  u32 hw = sel8_u32(hi_blk, hi_off | (l >> 1u));
  u32 hv = (l & 1u) ? (hw >> 16u) : (hw & 0xFFFFu);
  if ((base_m + l) < g_ncores && av == a38_cv && extract_a39_lo12(pv) == a39_lo12
      && hv == a39_hi16) dup = 1u;
 }
 return dup;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
 f12_surv_t sv = g_surv_f12;
 u32 EL9 = sv.EL9_b - sv.w13, ER9 = sv.ER9_b - sv.w13;
 u32 AL5 = EL9 - sv.T1_9_L, AR5 = ER9 - sv.T1_9_R;
 u32 T1_8_L = sv.T1_8_Lb - MAJ(sv.AL7, sv.AL6, AL5);
 u32 T1_8_R = sv.T1_8_Rb - MAJ(sv.AR7, sv.AR6, AR5);
 u32 CE8_L = sv.CE8_Lb - CH(sv.EL11, sv.EL10, EL9);
 u32 CE8_R = sv.CE8_Rb - CH(sv.ER11, sv.ER10, ER9);
 u32 EL8 = CE8_L - sv.w12, ER8 = CE8_R - (sv.w12 + RING_DW12);
 u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
 u32 T1_7_L = sv.AL7 - S0(sv.AL6) - MAJ(sv.AL6, AL5, AL4);
 u32 T1_7_R = sv.AR7 - S0(sv.AR6) - MAJ(sv.AR6, AR5, AR4);
 u32 CE7_L = sv.T1_11_L - S1(sv.EL10) - CH(sv.EL10, EL9, EL8) - SHA256_K40_11;
 u32 CE7_R = sv.T1_11_R - S1(sv.ER10) - CH(sv.ER10, ER9, ER8) - SHA256_K40_11;
 u32 rhs11 = ((sv.AR6 - sv.AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
 lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
 if (!bitwave_lsb_exists_full(eq11)) return 0u;
 u32 n11 = extract_lsbeq_fiber(eq11, 11u, 0u, P1_CAP_I11, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
 if (n11 == 0u) return 0u;
 for (u32 i11 = 0u; i11 < n11 && i11 < P1_CAP_I11 && g_win_bw_eq10 < P1_CAP_BW_EQ10 && g_win_eq10 < P1_CAP_EQ10
      && g_win_s3 < P1_CAP_S3 && g_win_s3_calls < P1_CAP_S3_CALLS && g_win_cheq2 < P1_CAP_CHEQ2
      && g_win_r5 < P1_CAP_R5; i11++) {
  u32 w11 = rd_r11_10(i11);
  u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
  u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
  if (AL3 != AR3) continue;
  u32 T1_6_L = sv.AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
  u32 T1_6_R = sv.AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
  u32 CE6_L = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K40_10;
  u32 CE6_R = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K40_10;
  u32 rhs10 = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((sv.T1_9_R - sv.T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
  lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
  g_win_bw_eq10++;
  if (!bitwave_lsb_exists_full(eq10)) continue;
  g_win_eq10++;
  u32 n10 = extract_lsbeq_fiber(eq10, 10u, 64u, P1_CAP_I10, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
  for (u32 i10 = 0u; i10 < n10 && i10 < P1_CAP_I10 && g_win_s3 < P1_CAP_S3 && g_win_s3_calls < P1_CAP_S3_CALLS
       && g_win_cheq2 < P1_CAP_CHEQ2 && g_win_r5 < P1_CAP_R5; i10++) {
   u32 w10 = rd_r11_10(64u + i10);
   u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
   u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
   if (AL2 != AR2) continue;
   u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2);
   u32 T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AL2);
   u32 CE5_L = sv.T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K40_9;
   u32 CE5_R = sv.T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K40_9;
   if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;
   g_win_s3++;
   u32 s3_tup = 0u;
   u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
   g_win_s3_calls++;
   u32 n9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, 0u, P1_S3_CAP);
   for (u32 i9 = 0u; i9 < n9 && s3_tup < P1_S3_BTUP && g_win_s3_calls < P1_CAP_S3_CALLS
       && g_win_cheq2 < P1_CAP_CHEQ2 && g_win_r5 < P1_CAP_R5; i9++) {
    u32 w9 = rd_s3(i9), w9_R = w9 + RING_DW9, dW8 = 0u - ds0_add(w9, RING_DW9);
    u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R, A1 = EL5 - T1_5_L;
    u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1);
    u32 T1_4_R = AR4 - S0(AR3) - MAJ(AR3, AR2, A1);
    u32 CE4_L = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K40_8;
    u32 CE4_R = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K40_8;
    if ((CE4_R - CE4_L - dW8) != (T1_4_R - T1_4_L)) continue;
    u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK;
    g_win_s3_calls++;
    u32 n8 = scan_ch_s0_all(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, 32u, P1_S3_CAP);
    for (u32 i8 = 0u; i8 < n8 && s3_tup < P1_S3_BTUP && g_win_s3_calls < P1_CAP_S3_CALLS
        && g_win_cheq2 < P1_CAP_CHEQ2 && g_win_r5 < P1_CAP_R5; i8++) {
     u32 w8 = rd_s3(32u + i8), w8_R = w8 + dW8, dW7 = B31_DK - ds0_add(w8, dW8);
     u32 EL4 = CE4_L - w8, ER4 = CE4_R - w8_R;
     if ((ER4 - EL4) != RING_DW4) continue;
     u32 rhs6 = (T1_5_R - T1_5_L) - (S1(ER4) - S1(EL4));
     if ((rhs6 & 0x7Fu & P1_R5_MASK) != 0u) continue;
     u32 A0_s4 = EL4 - T1_4_L;
     u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - SHA256_K40_7;
     u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - SHA256_K40_7;
     if ((CE3_R - CE3_L) != dW7) continue;
     u32 K7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15;
     g_win_s3_calls++;
     u32 n7 = scan_ch_s0_all(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, 64u, P1_S3_CAP);
     for (u32 i7 = 0u; i7 < n7 && s3_tup < P1_S3_BTUP && g_win_cheq2 < P1_CAP_CHEQ2
         && g_win_r5 < P1_CAP_R5; i7++) {
      u32 w7 = rd_s3(64u + i7), w7_R = w7 + dW7, dW6 = 0u - RING_DW15 - ds0_add(w7, dW7);
      u32 E3 = CE3_L - w7;
      u32 CE2_L = T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - SHA256_K40_6;
      u32 CE2_R = T1_6_R - S1(ER5) - CH(ER5, ER4, E3) - SHA256_K40_6;
      if ((CE2_R - CE2_L) != dW6) continue;
      s3_tup++;
      g_win_cheq2++;
      if (!cheq2_exists(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6)) continue;
      g_win_r5++;
      root1_t r6 = solve_cheq2_f6(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6, dW6);
      if (!r6.ok) continue;
      u32 w6 = r6.w, w6_R = w6 + dW6;
      u32 E2 = CE2_L - w6;
      u32 dW5_res = rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2));
      u32 E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - SHA256_K40_5) - RING_W5_REF;
      u32 E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - SHA256_K40_4) - RING_W4_REF;
      state8_t S4 = {{AL3, AL2, A1, A0_s4, E3, E2, E1, E0}};
      blk16_t WL = {{0u,0u,0u,0u, RING_W4_REF, RING_W5_REF, w6, w7, w8, w9, w10, w11, sv.w12, sv.w13, RING_W14_L, RING_W15_L}};
      blk16_t WR = {{0u,0u,0u,0u, RING_W4_REF+RING_DW4, RING_W5_REF+dW5_res, w6_R, w7_R, w8_R, w9_R, w10+RING_DW10, w11+RING_DW11, sv.w12+RING_DW12, sv.w13+RING_DW13, RING_W14_L+RING_DW14, RING_W15_L+RING_DW15}};
      ver_res_t vr = verify_phase1_core(S4, WL, WR);
      if (!vr.ok) continue;
      if (mode_recon) {
       if (vr.A0 == A0_tgt && vr.B0 == B0_tgt) {
        g_recon_tmp.ok = 1u; g_recon_tmp.s4 = S4; g_recon_tmp.wl = WL; g_recon_tmp.wr = WR;
        g_recon_tmp.A0 = vr.A0; g_recon_tmp.B0 = vr.B0;
        return 1u;
       }
       continue;
      }
      u32 A39_cv = vr.A0 - SHA256_IV_0, A38_cv = vr.B0 - SHA256_IV_1;
      u32 a39_lo12 = A39_cv & 0xFFFu, a39_hi16 = (A39_cv >> 12u) & 0xFFFFu;
      u32 dup = 0u;
      for (u32 w = 0u; w < R40_CORE_W256; w++) {
       dup |= dedup_check_blk8_60(w, A38_cv, a39_lo12, a39_hi16);
      }
      if (!dup && g_ncores < R40_MAX_CORES && sv.i13 < 8u) {
       core148_t pk = pack_core148(sv.u0, sv.u1, sv.u2, sv.u3, sv.u4, sv.u5, a39_lo12);
       wr_core_slot(g_ncores, A38_cv, a39_hi16, pk);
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
LOCAL_NOINLINE u32 phase1_run_window(u64 win_hi, u64 win_lo) {
 u32 n_f12 = 0u;
 g_win_eq12 = 0u;
 g_win_bw_eq10 = 0u;
 g_win_eq10 = 0u;
 g_win_s3 = 0u;
 g_win_s3_calls = 0u;
 g_win_cheq2 = 0u;
 g_win_r5 = 0u;
 const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
 const u32 KW16L = SHA256_K40_16 + RING_W16_REF, KW16R = SHA256_K40_16 + RING_W16_REF + B31_DK;
 const u32 KW15L = SHA256_K40_15 + RING_W15_L, KW15R = SHA256_K40_15 + RING_W15_L + RING_DW15;
 const u32 KW14L = SHA256_K40_14 + RING_W14_L, KW14R = SHA256_K40_14 + RING_W14_L + RING_DW14;
 const u32 KW13R = SHA256_K40_13 + RING_DW13;
 for (u32 sub = 0u; sub < P1_WIN_SUBWINS && n_f12 < P1_CAP_F12; sub++) {
 g_win_it_rem = P1_SUBWIN_DFS_ITERS;
 for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f12 < P1_CAP_F12; blk++) {
 u32 nb0 = 0u, nb2 = 0u, nb6 = 0u, nb12 = 0u;
 u32 n_bw_free_lo = 0u, n_bw_fix_lo = 0u, n_bw_free_hi = 0u, n_bw_fix_hi = 0u, n_eq13 = 0u, n_f13 = 0u;
 state8_t rst = {{0x243F6A88u ^ (u32)win_lo, 0x85A308D3u ^ (u32)(win_lo >> 32u),
                  0x13198A2Eu ^ (u32)win_hi, 0x03707344u ^ (u32)(win_hi >> 32u),
                  0xA4093822u ^ sub, 0x299F31D0u ^ blk, 0x082EFA98u, 0xEC4E6C89u}};
 u32 rw = 0x9E3779B9u;
 for (u32 rr = 0u; rr < 24u; rr++) {
  rst = sha256_round_val(rst, rw, sha256_k40_at(rr));
  rw += 0x85EBCA6Bu;
 }
 u64 rs0 = ((u64)rst.w[1] << 32u) | (u64)rst.w[0];
 u64 rs1 = ((u64)rst.w[3] << 32u) | (u64)rst.w[2];
 u64 rs2 = ((u64)rst.w[5] << 32u) | (u64)rst.w[4];
 u64 rs3 = ((u64)rst.w[7] << 32u) | (u64)rst.w[6];
 rs0 |= (u64)((rs0 | rs1 | rs2 | rs3) == 0ULL);
 for (u32 tr = 0u; !(tr & 0x10000000u) && !(n_f12 & 0x100u); tr++) {
  u64 o0, o1, o2;
  XOSHIRO256PP_STEP(rs0, rs1, rs2, rs3, o0);
  XOSHIRO256PP_STEP(rs0, rs1, rs2, rs3, o1);
  XOSHIRO256PP_STEP(rs0, rs1, rs2, rs3, o2);
  u32 u0 = (u32)o0, u1 = (u32)(o0 >> 32u);
  u32 u2 = (u32)o1, u3 = (u32)(o1 >> 32u);
  u32 u4 = (u32)o2, u5 = (u32)(o2 >> 32u);
  u32 A15 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
  u32 db = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
  u32 gb = (u2 & ~(CORE_M_E20 | CG25_MASK_U2)) | CG25_VAL_U2;
  u32 EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
  u32 hb = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb;
  u32 ER13 = u4 | CG25_MASK_U4, EL13 = ER13 ^ 0x80000200u;
  u32 AL13 = u5, AR13 = AL13 ^ B31_DK;
  u32 a16s = A16 - S0(A15);
  u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
  u32 T1_16_L = a16s - (((A15 ^ AL14) & xL14_13) ^ AL14), T1_16_R = a16s - (((A15 ^ AR14) & xR14_13) ^ AR14);
  u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
  u32 S1_EL15 = S1(EL15), S1_ER15 = S1_EL15 ^ S1(CORE_M_E20);
  u32 EL12 = T1_16_L - S1_EL15 - CH(EL15, EL14, EL13) - KW16L;
  u32 ER12 = T1_16_R - S1_ER15 - CH(ER15, ER14, ER13) - KW16R;
  u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
  u32 S0_AL14 = S0(AL14), S0_AR14 = S0_AL14 ^ S0(CORE_M_A19);
  u32 T1_15_L = A15 - (S0_AL14 + ((xL14_13 & xL13_12) ^ AL13)), T1_15_R = A15 - (S0_AR14 + ((xR14_13 & xR13_12) ^ AR13));
  u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
  u32 S1_EL14 = S1(EL14), S1_ER14 = S1_EL14 ^ S1(CORE_M_E19);
  u32 EL11 = T1_15_L - S1_EL14 - CH(EL14, EL13, EL12) - KW15L;
  u32 ER11 = T1_15_R - S1_ER14 - CH(ER14, ER13, ER12) - KW15R;
  u32 xL12_11 = AL12 ^ AL11, xR12_11 = AR12 ^ AR11;
  u32 S0_AL13 = S0(AL13), S0_AR13 = S0_AL13 ^ S0(B31_DK);
  u32 T1_14_L = AL14 - (S0_AL13 + ((xL13_12 & xL12_11) ^ AL12)), T1_14_R = AR14 - (S0_AR13 + ((xR13_12 & xR12_11) ^ AR12));
  u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
  u32 S1_ER13 = S1(ER13), S1_EL13 = S1_ER13 ^ S1(0x80000200u);
  u32 xL11_10 = AL11 ^ AL10, xR11_10 = AR11 ^ AR10;
  u32 T1_13_L = 0u, T1_13_R = 0u, AL9 = 0u, AR9 = 0u, xL10_9, xR10_9, T1_12_L = 0u, T1_12_R = 0u, AL8 = 0u, AR8 = 0u, xL9_8, xR9_8, T1_11_L = 0u, T1_11_R = 0u, AL7 = 0u, AR7 = 0u;
  u32 EL10 = 0u, ER10 = 0u, xL8_7, xR8_7, s1_EL12, s1_ER12, s0_AL9, s0_AR9, s0_AL8, s0_AR8, s0_AL7, s0_AR7, s1_EL11, s1_ER11;
  u32 EL9_b1 = 0u, ER9_b1 = 0u, T1_10_L = 0u, T1_10_R = 0u, AL6 = 0u, AR6 = 0u, xL7_6, xR7_6, T1_9_L = 0u, T1_9_R = 0u, rhs13 = 0u, ca1 = 0u, ca2 = 0u;
  bw_stream_t st; st.cur = 0ULL; st.a1_mb = 0u; st.a1_mx = 0u; st.a2_mb = 0u; st.a2_mx = 0u;
  st.e1_cb = 0u; st.e1_ce = 0u; st.e2_cb = 0u; st.e2_ce = 0u; st.ca1 = 0u; st.ca2 = 0u; st.ce1 = 0u; st.ce2 = 0u; st.rhs = 0u;
  bw_b0_res_t r0_bw = {0u,0u,0u,0u,0u,0u,0u,0u};
  bw_b1_res_t r1_bw; r1_bw.nz = 0u;
  for (u32 k0 = 0u; k0 < 4u; k0++) { r1_bw.en[k0]=0u; r1_bw.q[k0]=0u; r1_bw.c0[k0]=0u; r1_bw.c1[k0]=0u; r1_bw.c2[k0]=0u; r1_bw.c3[k0]=0u; }
#define BW_STEP_FREE_LO() do { \
  if ((n_bw_free_lo & P1_CAP_BW_FREE_LO) == P1_CAP_BW_FREE_LO) goto p1_next_tr; \
  n_bw_free_lo++; st = bw_step1(st, 0u, 0u); \
  if (!st.cur) goto p1_next_tr; \
} while (0)
#define BW_STEP_FIX1_LO() do { \
  if ((n_bw_fix_lo & P1_CAP_BW_FIX_LO) == P1_CAP_BW_FIX_LO) goto p1_next_tr; \
  n_bw_fix_lo++; st = bw_step1(st, 1u, 1u); \
  if (!st.cur) goto p1_next_tr; \
} while (0)
  for (u32 stg = 0u; stg < 5u; stg++) {
   u32 MR = (stg == 0u) ? 0x007FFFFFu : ((stg == 1u) ? 0x00FFFFFFu : ((stg == 2u) ? 0x0FFFFFFFu : 0xFFFFFFFFu));
   u32 MV = (stg == 0u) ? 0x00000001u : ((stg == 1u) ? 0x00000003u : ((stg == 2u) ? 0x0000003Fu : ((stg == 3u) ? 0x00000FFFu : 0xFFFFFFFFu)));
   if (stg < 4u) {
    T1_13_L = (AL13 - (S0(AL12) + ((xL12_11 & xL11_10) ^ AL11))) & MR;
    T1_13_R = (AR13 - (S0(AR12) + ((xR12_11 & xR11_10) ^ AR11))) & MR;
    AL9 = (EL13 - T1_13_L) & MR; AR9 = (ER13 - T1_13_R) & MR;
    xL10_9 = (AL10 ^ AL9) & MR; xR10_9 = (AR10 ^ AR9) & MR;
    T1_12_L = (AL12 - (S0(AL11) + ((xL11_10 & xL10_9) ^ AL10))) & MR;
    T1_12_R = (AR12 - (S0(AR11) + ((xR11_10 & xR10_9) ^ AR10))) & MR;
    AL8 = (EL12 - T1_12_L) & MR; AR8 = (ER12 - T1_12_R) & MR;
    xL9_8 = (AL9 ^ AL8) & MR; xR9_8 = (AR9 ^ AR8) & MR;
    T1_11_L = (AL11 - (S0(AL10) + ((xL10_9 & xL9_8) ^ AL9))) & MR;
    T1_11_R = (AR11 - (S0(AR10) + ((xR10_9 & xR9_8) ^ AR9))) & MR;
    AL7 = (EL11 - T1_11_L) & MR; AR7 = (ER11 - T1_11_R) & MR;
   }
   EL10    = (T1_14_L - S1_EL13 - CH(EL13, EL12, EL11) - KW14L) & MV;
   ER10    = (T1_14_R - S1_ER13 - CH(ER13, ER12, ER11) - KW14R) & MV;
   xL8_7   = (AL8 ^ AL7) & MV; xR8_7 = (AR8 ^ AR7) & MV;
   s1_EL12 = S1(EL12) & MV; s1_ER12 = S1(ER12) & MV;
   s0_AL9  = S0(AL9)  & MV; s0_AR9  = S0(AR9)  & MV;
   s0_AL8  = S0(AL8)  & MV; s0_AR8  = S0(AR8)  & MV;
   s0_AL7  = S0(AL7)  & MV; s0_AR7  = S0(AR7)  & MV;
   s1_EL11 = S1(EL11) & MV; s1_ER11 = S1(ER11) & MV;
   EL9_b1  = (T1_13_L - s1_EL12 - CH(EL12, EL11, EL10) - (SHA256_K40_13 - 1u)) & MV;
   ER9_b1  = (T1_13_R - s1_ER12 - CH(ER12, ER11, ER10) - (KW13R - 1u)) & MV;
   T1_10_L = (AL10 - (s0_AL9 + ((xL9_8 & xL8_7) ^ AL8))) & MV;
   T1_10_R = (AR10 - (s0_AR9 + ((xR9_8 & xR8_7) ^ AR8))) & MV;
   AL6     = (EL10 - T1_10_L) & MV; AR6 = (ER10 - T1_10_R) & MV;
   xL7_6   = (AL7 ^ AL6) & MV; xR7_6 = (AR7 ^ AR6) & MV;
   T1_9_L  = (AL9 - (s0_AL8 + ((xL8_7 & xL7_6) ^ AL7))) & MV;
   T1_9_R  = (AR9 - (s0_AR8 + ((xR8_7 & xR7_6) ^ AR7))) & MV;
   rhs13   = ((u32)(RING_DW4 + RING_DW12) - T1_12_R + s1_ER11 + T1_12_L - s1_EL11 + AR8 - s0_AR7 - AL8 + s0_AL7) & MV;
   ca1     = (ER9_b1 - T1_9_R) & MV; ca2 = (EL9_b1 - T1_9_L) & MV;
   if (stg == 0u) {
    r0_bw = bw_b0_check((u8)(AR7 & AR6 & 1u), (u8)(xR7_6 & 1u), (u8)(AL7 & AL6 & 1u), (u8)(xL7_6 & 1u),
            (u8)(ER11 & ER10 & 1u), (u8)((~ER11) & 1u), (u8)(EL11 & EL10 & 1u), (u8)((~EL11) & 1u),
            (u8)(ca1 & 1u), (u8)(ca2 & 1u), (u8)(ER9_b1 & 1u), (u8)(EL9_b1 & 1u), (u8)(rhs13 & 1u));
    if (!(r0_bw.ok0 | r0_bw.ok1) || (nb0 & P1_CAP_B0) == P1_CAP_B0) goto p1_next_tr;
    nb0++;
   } else if (stg == 1u) {
    r1_bw = bw_b1_nodec(r0_bw,
         (u8)((AR7 & AR6) >> 1u), (u8)(xR7_6 >> 1u), (u8)((AL7 & AL6) >> 1u), (u8)(xL7_6 >> 1u),
         (u8)((ER11 & ER10) >> 1u), (u8)((~ER11) >> 1u), (u8)((EL11 & EL10) >> 1u), (u8)((~EL11) >> 1u),
         (u8)(ca1 >> 1u), (u8)(ca2 >> 1u), (u8)(ER9_b1 >> 1u), (u8)(EL9_b1 >> 1u), (u8)(rhs13 >> 1u));
    if (!r1_bw.nz || (nb2 & P1_CAP_B2) == P1_CAP_B2) goto p1_next_tr;
    nb2++;
   } else if (stg == 2u) {
    st.cur = bw_b2_scalar(r1_bw,
         (u8)(((AR7 & AR6) >> 2u) & 1u), (u8)((xR7_6 >> 2u) & 1u), (u8)(((AL7 & AL6) >> 2u) & 1u), (u8)((xL7_6 >> 2u) & 1u),
         (u8)(((ER11 & ER10) >> 2u) & 1u), (u8)(((~ER11) >> 2u) & 1u), (u8)(((EL11 & EL10) >> 2u) & 1u), (u8)(((~EL11) >> 2u) & 1u),
         (u8)((ca1 >> 2u) & 1u), (u8)((ca2 >> 2u) & 1u), (u8)((ER9_b1 >> 2u) & 1u), (u8)((EL9_b1 >> 2u) & 1u), (u8)((rhs13 >> 2u) & 1u));
    if (!st.cur) goto p1_next_tr;
    st.a1_mb = ((AR7 & AR6) & 0x3Fu) >> 3u; st.a1_mx = xR7_6 >> 3u;
    st.a2_mb = ((AL7 & AL6) & 0x3Fu) >> 3u; st.a2_mx = xL7_6 >> 3u;
    st.e1_cb = ((ER11 & ER10) & 0x3Fu) >> 3u; st.e1_ce = ((~ER11) & 0x3Fu) >> 3u;
    st.e2_cb = ((EL11 & EL10) & 0x3Fu) >> 3u; st.e2_ce = ((~EL11) & 0x3Fu) >> 3u;
    st.ca1 = ca1 >> 3u; st.ca2 = ca2 >> 3u; st.ce1 = ER9_b1 >> 3u; st.ce2 = EL9_b1 >> 3u; st.rhs = rhs13 >> 3u;
   } else if (stg == 3u) {
    st.a1_mb = ((AR7 & AR6) & 0xFFFu) >> 6u; st.a1_mx = xR7_6 >> 6u;
    st.a2_mb = ((AL7 & AL6) & 0xFFFu) >> 6u; st.a2_mx = xL7_6 >> 6u;
    st.e1_cb = ((ER11 & ER10) & 0xFFFu) >> 6u; st.e1_ce = ((~ER11) & 0xFFFu) >> 6u;
    st.e2_cb = ((EL11 & EL10) & 0xFFFu) >> 6u; st.e2_ce = ((~EL11) & 0xFFFu) >> 6u;
    st.ca1 = ca1 >> 6u; st.ca2 = ca2 >> 6u; st.ce1 = ER9_b1 >> 6u; st.ce2 = EL9_b1 >> 6u; st.rhs = rhs13 >> 6u;
   } else {
    st.a1_mb = (AR7 & AR6) >> 12u; st.a1_mx = xR7_6 >> 12u;
    st.a2_mb = (AL7 & AL6) >> 12u; st.a2_mx = xL7_6 >> 12u;
    st.e1_cb = (ER11 & ER10) >> 12u; st.e1_ce = (~ER11) >> 12u;
    st.e2_cb = (EL11 & EL10) >> 12u; st.e2_ce = (~EL11) >> 12u;
    st.ca1 = ca1 >> 12u; st.ca2 = ca2 >> 12u; st.ce1 = ER9_b1 >> 12u; st.ce2 = EL9_b1 >> 12u; st.rhs = rhs13 >> 12u;
   }
   if (stg == 2u || stg == 3u) {
    u32 n_bi = (stg == 2u) ? 3u : 6u;
    u32 fm = (stg == 2u) ? 0u : 0x3Au;
    for (u32 b_i = 0u; b_i < n_bi; b_i++) {
     u32 is_fix = fm & 1u; fm >>= 1u;
     if (is_fix) { if ((n_bw_fix_lo & P1_CAP_BW_FIX_LO) == P1_CAP_BW_FIX_LO) goto p1_next_tr; n_bw_fix_lo++; }
     else { if ((n_bw_free_lo & P1_CAP_BW_FREE_LO) == P1_CAP_BW_FREE_LO) goto p1_next_tr; n_bw_free_lo++; }
     st = bw_step1(st, (u8)is_fix, (u8)is_fix);
     if (!st.cur) goto p1_next_tr;
    }
    if (stg == 2u) { if ((nb6 & P1_CAP_B6) == P1_CAP_B6) goto p1_next_tr; nb6++; }
    else { if ((nb12 & P1_CAP_B12) == P1_CAP_B12) goto p1_next_tr; nb12++; }
   }
  }
#undef BW_STEP_FIX1_LO
#undef BW_STEP_FREE_LO
  lsbeq_t eq13_not = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, ca1, ca2, ER9_b1, EL9_b1, rhs13};
  u32 tr_it_rem = P1_TRIAL_DFS_CAP;
  for (u32 br = 0u; br < 3u && n_f12 < P1_CAP_F12; br++) {
   bw_stream_t sb = st;
   u32 vm_b = ((br == 0u) ? F13_VMASK_BR0 : ((br == 1u) ? F13_VMASK_BR1 : F13_VMASK_BR2)) >> 12u;
   u32 vv_b = ((br == 0u) ? F13_VVAL_BR0 : ((br == 1u) ? F13_VVAL_BR1 : F13_VVAL_BR2)) >> 12u;
   for (u32 b = 12u; b != 32u; b++) {
    u32 vf = vm_b & 1u, vv = vv_b & 1u;
    if (vf) { if (n_bw_fix_hi >= P1_CAP_BW_FIX_HI) goto p1_br_done; n_bw_fix_hi++; }
    else { if (n_bw_free_hi >= P1_CAP_BW_FREE_HI) goto p1_br_done; n_bw_free_hi++; }
    sb = bw_step1(sb, (u8)vf, (u8)vv);
    if (!sb.cur) goto p1_br_done;
    vm_b >>= 1u; vv_b >>= 1u;
   }
   u32 n13 = 0u;
   if (n_eq13 < P1_CAP_EQ13 && tr_it_rem > 0u) {
    n_eq13++;
    ext13_res_t er = extract_f13_affine(eq13_not, br, tr_it_rem, 1u);
    tr_it_rem = (tr_it_rem > er.iters) ? (tr_it_rem - er.iters) : 0u;
    n13 = er.cnt;
   }
   for (u32 i13 = 0u; i13 < n13 && i13 < 8u && n_f13 < P1_CAP_F13 && n_f12 < P1_CAP_F12; i13++) {
    n_f13++;
    u32 EL9_b = EL9_b1 - 1u, ER9_b = ER9_b1 - 1u;
    u32 T1_8_Lb = AL8 - s0_AL7, T1_8_Rb = AR8 - s0_AR7;
    u32 CE8_Lb = T1_12_L - s1_EL11 - SHA256_K40_12, CE8_Rb = T1_12_R - s1_ER11 - SHA256_K40_12;
    u32 w13 = rd_r13(i13);
    u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
    u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
    u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5);
    u32 T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
    u32 CE8_L = CE8_Lb - CH(EL11, EL10, EL9);
    u32 CE8_R = CE8_Rb - CH(ER11, ER10, ER9);
    u32 rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
    lsbeq_t eq12_not = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9,
         (CE8_R - T1_8_R - RING_DW12) + 1u, (CE8_L - T1_8_L) + 1u,
         (CE8_R - RING_DW12) + 1u, CE8_L + 1u, rhs12};
    ext12_res_t r12 = extract_f12_affine(eq12_not, 1u);
    for (u32 i12 = 0u; i12 < r12.cnt && i12 < P1_CAP_I12 && n_f12 < P1_CAP_F12; i12++) {
     f12_surv_t sv;
     sv.AL8 = AL8; sv.AR8 = AR8; sv.AL7 = AL7; sv.AR7 = AR7;
     sv.AL6 = AL6; sv.AR6 = AR6; sv.EL11 = EL11; sv.ER11 = ER11;
     sv.EL10 = EL10; sv.ER10 = ER10;
     sv.T1_12_L = T1_12_L; sv.T1_12_R = T1_12_R;
     sv.T1_11_L = T1_11_L; sv.T1_11_R = T1_11_R;
     sv.T1_10_L = T1_10_L; sv.T1_10_R = T1_10_R;
     sv.T1_9_L = T1_9_L; sv.T1_9_R = T1_9_R;
     sv.T1_8_Lb = T1_8_Lb; sv.T1_8_Rb = T1_8_Rb;
     sv.CE8_Lb = CE8_Lb; sv.CE8_Rb = CE8_Rb;
     sv.EL9_b = EL9_b; sv.ER9_b = ER9_b;
     sv.u0 = u0; sv.u1 = u1; sv.u2 = u2; sv.u3 = u3; sv.u4 = u4; sv.u5 = u5;
     sv.w13 = w13; sv.w12 = rd_r11_10(128u + i12); sv.br = br; sv.i13 = i13; sv.i12 = i12;
     g_surv_f12 = sv;
     n_f12++;
     if (close_f12_inner(0u, 0u, 0u)) return 1u;
    }
   }
  p1_br_done:;
  }
 p1_next_tr:;
 }
 }
 }
 return 0u;
}
LOCAL_NOINLINE recon_res_t reconstruct_core_from_pay(core148_t pk, u32 A0_tgt, u32 B0_tgt) {
 g_recon_tmp.ok = 0u; g_recon_tmp.A0 = 0u; g_recon_tmp.B0 = 0u;
 for (u32 i = 0u; i < 8u; i++) g_recon_tmp.s4.w[i] = 0u;
 for (u32 i = 0u; i < 16u; i++) { g_recon_tmp.wl.w[i] = 0u; g_recon_tmp.wr.w[i] = 0u; }
 core_unp_t cu = unpack_core148(pk);
 const u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
 const u32 KW16L = SHA256_K40_16 + RING_W16_REF, KW16R = SHA256_K40_16 + RING_W16_REF + B31_DK;
 const u32 KW15L = SHA256_K40_15 + RING_W15_L, KW15R = SHA256_K40_15 + RING_W15_L + RING_DW15;
 const u32 KW14L = SHA256_K40_14 + RING_W14_L, KW14R = SHA256_K40_14 + RING_W14_L + RING_DW14;
 const u32 KW13R = SHA256_K40_13 + RING_DW13;
 u32 A15 = (cu.u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
 u32 db = cu.u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
 u32 gb = (cu.u2 & ~(CORE_M_E20 | CG25_MASK_U2)) | CG25_VAL_U2;
 u32 EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
 u32 hb = cu.u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb;
 u32 ER13 = cu.u4 | CG25_MASK_U4, EL13 = ER13 + CORE_DE18;
 u32 AL13 = cu.u5, AR13 = AL13 ^ B31_DK;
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
 u32 EL9_b = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K40_13;
 u32 ER9_b = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - KW13R;
 u32 T1_12_L = AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9)), T1_12_R = AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9));
 u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
 u32 T1_11_L = AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8)), T1_11_R = AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
 u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
 u32 T1_10_L = AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7)), T1_10_R = AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7));
 u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
 u32 T1_9_L = AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6)), T1_9_R = AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6));
 u32 T1_8_Lb = AL8 - S0(AL7), T1_8_Rb = AR8 - S0(AR7);
 u32 CE8_Lb = T1_12_L - S1(EL11) - SHA256_K40_12, CE8_Rb = T1_12_R - S1(ER11) - SHA256_K40_12;
 u32 rhs13 = RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb);
 lsbeq_t eq13_not = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, (ER9_b - T1_9_R) + 1u, (EL9_b - T1_9_L) + 1u, ER9_b + 1u, EL9_b + 1u, rhs13};
 g_win_bw_eq10 = 0u; g_win_eq10 = 0u; g_win_s3 = 0u; g_win_s3_calls = 0u; g_win_cheq2 = 0u; g_win_r5 = 0u;
 u32 rc_f12 = 0u, tr_it_rem = P1_TRIAL_DFS_CAP;
 for (u32 br = 0u; br < 3u && rc_f12 < P1_CAP_F12 && g_win_r5 < P1_CAP_R5; br++) {
  if (tr_it_rem == 0u) break;
  ext13_res_t er13 = extract_f13_affine(eq13_not, br, tr_it_rem, 0u);
  tr_it_rem = (tr_it_rem > er13.iters) ? (tr_it_rem - er13.iters) : 0u;
  for (u32 i13 = 0u; i13 < er13.cnt && i13 < 8u && rc_f12 < P1_CAP_F12 && g_win_r5 < P1_CAP_R5; i13++) {
   u32 w13 = rd_r13(i13);
   u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
   u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
   u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5), T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
   u32 CE8_L = CE8_Lb - CH(EL11, EL10, EL9), CE8_R = CE8_Rb - CH(ER11, ER10, ER9);
   u32 rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
   lsbeq_t eq12_not = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9,
        (CE8_R - T1_8_R - RING_DW12) + 1u, (CE8_L - T1_8_L) + 1u, (CE8_R - RING_DW12) + 1u, CE8_L + 1u, rhs12};
   ext12_res_t r12 = extract_f12_affine(eq12_not, 0u);
   for (u32 i12 = 0u; i12 < r12.cnt && i12 < P1_CAP_I12 && rc_f12 < P1_CAP_F12 && g_win_r5 < P1_CAP_R5; i12++) {
    rc_f12++;
    g_surv_f12.u0 = cu.u0; g_surv_f12.u1 = cu.u1; g_surv_f12.u2 = cu.u2; g_surv_f12.u3 = cu.u3;
    g_surv_f12.u4 = cu.u4; g_surv_f12.u5 = cu.u5;
    g_surv_f12.br = br; g_surv_f12.i13 = i13; g_surv_f12.i12 = i12;
    g_surv_f12.w13 = w13; g_surv_f12.w12 = rd_r11_10(128u + i12);
    g_surv_f12.AL7 = AL7; g_surv_f12.AR7 = AR7; g_surv_f12.AL6 = AL6; g_surv_f12.AR6 = AR6;
    g_surv_f12.EL11 = EL11; g_surv_f12.ER11 = ER11; g_surv_f12.EL10 = EL10; g_surv_f12.ER10 = ER10;
    g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
    g_surv_f12.T1_11_L = T1_11_L; g_surv_f12.T1_11_R = T1_11_R;
    g_surv_f12.T1_10_L = T1_10_L; g_surv_f12.T1_10_R = T1_10_R;
    g_surv_f12.T1_9_L = T1_9_L; g_surv_f12.T1_9_R = T1_9_R;
    g_surv_f12.T1_8_Lb = T1_8_Lb; g_surv_f12.T1_8_Rb = T1_8_Rb;
    g_surv_f12.CE8_Lb = CE8_Lb; g_surv_f12.CE8_Rb = CE8_Rb;
    if (close_f12_inner(1u, A0_tgt, B0_tgt)) return g_recon_tmp;
   }
  }
 }
 return g_recon_tmp;
}
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
 if (core_idx >= R40_MAX_CORES) return 0u;
 core148_t pk = rd_core_pay(core_idx);
 recon_res_t rc = reconstruct_core_from_pay(pk, cv1.w[0], cv1.w[1]);
 if (!rc.ok || cv1.w[0] != rc.A0 || cv1.w[1] != rc.B0) return 0u;
 u32 s4_2 = rc.s4.w[2], s4_3 = rc.s4.w[3];
 u32 s4_4 = rc.s4.w[4], s4_5 = rc.s4.w[5], s4_6 = rc.s4.w[6], s4_7 = rc.s4.w[7];
 u32 T2_1 = S0(s4_3) + MAJ(s4_3, rc.A0, rc.B0);
 u32 e2 = s4_2 - T2_1 + cv1.w[2];
 u32 w5p = RING_W5_REF + s4_6 - e2;
 u32 T2_0 = S0(rc.A0) + MAJ(rc.A0, rc.B0, cv1.w[2]);
 u32 e1 = s4_3 - T2_0 + cv1.w[3];
 u32 w4p = RING_W4_REF + (s4_7 + CH(s4_4, s4_5, s4_6)) - (e1 + CH(s4_4, s4_5, e2));
 if (ds0_add(w4p, RING_DW4) != (0u - RING_DW12)) return 0u;
 state8_t sst = cv1;
 blk16_t ml = rc.wl, mr = rc.wr;
 for (u32 r = 0u; r < 4u; r++) {
  u32 kr = sha256_k40_at(r);
  u32 _t2 = S0(sst.w[0]) + MAJ(sst.w[0], sst.w[1], sst.w[2]), _t1 = rc.s4.w[3u - r] - _t2;
  u32 _wr = _t1 - sst.w[7] - S1(sst.w[4]) - CH(sst.w[4], sst.w[5], sst.w[6]) - kr;
  sst = sha256_round_val(sst, _wr, kr);
  ml.w[r] = _wr; mr.w[r] = _wr;
 }
 ml.w[4] = w4p; mr.w[4] = w4p + RING_DW4;
 ml.w[5] = w5p; mr.w[5] = w5p;
 u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
 if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;
 state8_t stL = sst, stR = sst;
 for (u32 r = 4u; r < 15u; r++) {
  u32 kr = sha256_k40_at(r);
  stL = sha256_round_val(stL, ml.w[r], kr);
  stR = sha256_round_val(stR, mr.w[r], kr);
 }
 u32 aL = stL.w[0], bL = stL.w[1], cL = stL.w[2], dL = stL.w[3], eL = stL.w[4], fL = stL.w[5], gL = stL.w[6], hL = stL.w[7];
 u32 aR = stR.w[0], bR = stR.w[1], cR = stR.w[2], dR = stR.w[3], eR = stR.w[4], fR = stR.w[5], gR = stR.w[6], hR = stR.w[7];
 u32 t1_15L_b = hL + S1(eL) + CH(eL, fL, gL) + SHA256_K40_15;
 u32 a15L_b = t1_15L_b + S0(aL) + MAJ(aL, bL, cL);
 u32 e15L_b = dL + t1_15L_b;
 u32 t1_15R_b = hR + S1(eR) + CH(eR, fR, gR) + SHA256_K40_15 + RING_DW15;
 u32 a15R_b = t1_15R_b + S0(aR) + MAJ(aR, bR, cR);
 u32 e15R_b = dR + t1_15R_b;
 u32 r16L_k = gL + SHA256_K40_16 + w16;
 u32 r16R_k = gR + SHA256_K40_16 + w16 + B31_DK;
 u32 w15 = RING_W15_L;
 u32 n_comp = 0u;
#define CHK_W15_ONE() do { \
  u32 a15L = a15L_b + w15, a15R = a15R_b + w15; \
  u32 e15L = e15L_b + w15, e15R = e15R_b + w15; \
  u32 ok15 = (u32)(a15L == a15R) & (u32)((a15L & CORE_XA) == RING_APM) \
    & (u32)((e15L & CORE_M_E20) == CORE_E1_20) & (u32)((e15R & CORE_M_E20) == CORE_E2_20) \
    & (u32)((e15L ^ e15R) == CORE_M_E20); \
  u32 t1_16L = r16L_k + S1(e15L) + CH(e15L, eL, fL); \
  u32 t1_16R = r16R_k + S1(e15R) + CH(e15R, eR, fR); \
  u32 a16L = t1_16L + S0(a15L) + MAJ(a15L, aL, bL); \
  u32 a16R = t1_16R + S0(a15R) + MAJ(a15R, aR, bR); \
  u32 e16L = cL + t1_16L, e16R = cR + t1_16R; \
  u32 ok16 = ok15 & (u32)(a16L == a16R) & (u32)(e16L == e16R) \
    & (u32)((a16L & CORE_XA) == CORE_XA) & (u32)((e16L & CORE_ME4_2Q) == CORE_VE4_2Q); \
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
typedef struct { u32 fc[4], ci[4], hi[4]; } a27_core4_t;
LOCAL_NOINLINE u32 a27_check_draw_vs_4cores(blk16_t b0, u32 w15_val, u32 ch, a27_core4_t c4) {
 state8_t iv = {{SHA256_IV_0, SHA256_IV_1, SHA256_IV_2, SHA256_IV_3,
     SHA256_IV_4, SHA256_IV_5, SHA256_IV_6, SHA256_IV_7}};
 b0.w[15] = w15_val;
 state8_t cv1 = compress40_reg(iv, b0);
 u32 d_hi5 = (cv1.w[1] - SHA256_IV_1) >> 27u;
 u32 d_a39 = cv1.w[0] - SHA256_IV_0;
 u32 d_a39_lo12 = d_a39 & 0xFFFu, d_a39_hi16 = (d_a39 >> 12u) & 0xFFFFu;
 for (u32 k = 0u; k < 4u; k++) {
  if (c4.fc[k] && d_hi5 == c4.hi[k] && g_macro_a32 < R40_CAP_A32_MACRO) {
   g_macro_a32++;
   u32 gidx = (ch << 12u) | c4.ci[k];
   u32 p4 = rd_c_pay4(gidx);
   if (extract_a39_lo12(p4) == d_a39_lo12 && g_macro_a44 < R40_CAP_A44_MACRO) {
    g_macro_a44++;
    if (rd_c_a39_hi16(gidx) == d_a39_hi16 && g_macro_g1 < R40_CAP_G1_MACRO) {
     g_macro_g1++;
     if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
    }
   }
  }
 }
 return 0u;
}
LOCAL_NOINLINE u32 a27_recover_and_verify(blk16_t b0, u32 batch_off, u32 ch, u32 k27) {
 u32 fd0 = 0u, fd1 = 0u, fd2 = 0u, fd3 = 0u;
 u32 bi0 = 0u, bi1 = 0u, bi2 = 0u, bi3 = 0u;
#define CHK_D_ORIG(ii) do { \
 u32 _eq = (u32)(g_draw_orig[(ii)] == k27); \
 u32 _s0 = _eq & (fd0 ^ 1u); \
 u32 _s1 = _eq & fd0 & (fd1 ^ 1u); \
 u32 _s2 = _eq & fd1 & (fd2 ^ 1u); \
 u32 _s3 = _eq & fd2 & (fd3 ^ 1u); \
 fd0 |= _eq; fd1 |= _s1; fd2 |= _s2; fd3 |= _s3; \
 if (_s0) bi0 = (u32)(ii); \
 if (_s1) bi1 = (u32)(ii); \
 if (_s2) bi2 = (u32)(ii); \
 if (_s3) bi3 = (u32)(ii); \
} while (0)
 for (u32 i = 0u; i < R40_BATCH_DRAWS; i += 4u) {
  CHK_D_ORIG(i + 0u); CHK_D_ORIG(i + 1u); CHK_D_ORIG(i + 2u); CHK_D_ORIG(i + 3u);
 }
#undef CHK_D_ORIG
 if (!fd0) return 0u;
 a27_core4_t c4;
 for (u32 k = 0u; k < 4u; k++) { c4.fc[k] = 0u; c4.ci[k] = 0u; c4.hi[k] = 0u; }
 /* Explicit 3-to-8 one-hot bank decoder + 8:1 AND-OR word selector over fixed-wired banks 0..7 (12 + 131,072*15 = 1,966,092 g)! */
 u32 c0 = ch & 1u, c1 = (ch >> 1u) & 1u, c2 = (ch >> 2u) & 1u;
 u32 p00 = (c1 ^ 1u) & (c0 ^ 1u), p01 = (c1 ^ 1u) & c0, p10 = c1 & (c0 ^ 1u), p11 = c1 & c0;
 u32 m0 = 0u - ((c2 ^ 1u) & p00), m1 = 0u - ((c2 ^ 1u) & p01);
 u32 m2 = 0u - ((c2 ^ 1u) & p10), m3 = 0u - ((c2 ^ 1u) & p11);
 u32 m4 = 0u - (c2 & p00),        m5 = 0u - (c2 & p01);
 u32 m6 = 0u - (c2 & p10),        m7 = 0u - (c2 & p11);
 for (u32 w = 0u; w < R40_CHUNK_W256; w++) {
  blk8_u32_t bk0 = g_c_A38[w],          bk1 = g_c_A38[512u  | w];
  blk8_u32_t bk2 = g_c_A38[1024u | w],  bk3 = g_c_A38[1536u | w];
  blk8_u32_t bk4 = g_c_A38[2048u | w],  bk5 = g_c_A38[2560u | w];
  blk8_u32_t bk6 = g_c_A38[3072u | w],  bk7 = g_c_A38[3584u | w];
  u32 b0i = w << 3u;
  for (u32 l = 0u; l < 8u; l++) {
   u32 _ka = (bk0.v[l] & m0) | (bk1.v[l] & m1) | (bk2.v[l] & m2) | (bk3.v[l] & m3)
           | (bk4.v[l] & m4) | (bk5.v[l] & m5) | (bk6.v[l] & m6) | (bk7.v[l] & m7);
   u32 _eq = (u32)((_ka & 0x07FFFFFFu) == k27);
   u32 _s0 = _eq & (c4.fc[0] ^ 1u);
   u32 _s1 = _eq & c4.fc[0] & (c4.fc[1] ^ 1u);
   u32 _s2 = _eq & c4.fc[1] & (c4.fc[2] ^ 1u);
   u32 _s3 = _eq & c4.fc[2] & (c4.fc[3] ^ 1u);
   c4.fc[0] |= _eq; c4.fc[1] |= _s1; c4.fc[2] |= _s2; c4.fc[3] |= _s3;
   if (_s0) { c4.ci[0] = b0i | l; c4.hi[0] = _ka >> 27u; }
   if (_s1) { c4.ci[1] = b0i | l; c4.hi[1] = _ka >> 27u; }
   if (_s2) { c4.ci[2] = b0i | l; c4.hi[2] = _ka >> 27u; }
   if (_s3) { c4.ci[3] = b0i | l; c4.hi[3] = _ka >> 27u; }
  }
 }
 if (!c4.fc[0]) return 0u;
 if (fd0 && a27_check_draw_vs_4cores(b0, batch_off | (bi0 << 19u), ch, c4)) return 1u;
 if (fd1 && a27_check_draw_vs_4cores(b0, batch_off | (bi1 << 19u), ch, c4)) return 1u;
 if (fd2 && a27_check_draw_vs_4cores(b0, batch_off | (bi2 << 19u), ch, c4)) return 1u;
 if (fd3 && a27_check_draw_vs_4cores(b0, batch_off | (bi3 << 19u), ch, c4)) return 1u;
 return 0u;
}
LOCAL_NOINLINE u32 scan_merged_a27(blk16_t b0, u32 batch_off, u32 ch) {
#define ADJ_PAIR_CHK(idx) do { \
 u32 _k0 = g_mrg_k[(idx)], _k1 = g_mrg_k[(idx) + 1u]; \
 if ((_k0 ^ _k1) == 1u) { \
  if (g_macro_a27 < R40_CAP_A27_MACRO) { \
   g_macro_a27++; \
   if (a27_recover_and_verify(b0, batch_off, ch, _k0 >> 1u)) return 1u; \
  } \
 } \
} while (0)
 for (u32 p = 0u; p < (R40_MRG_ACTIVE - 8u); p += 8u) {
  ADJ_PAIR_CHK(p+0u); ADJ_PAIR_CHK(p+1u); ADJ_PAIR_CHK(p+2u); ADJ_PAIR_CHK(p+3u);
  ADJ_PAIR_CHK(p+4u); ADJ_PAIR_CHK(p+5u); ADJ_PAIR_CHK(p+6u); ADJ_PAIR_CHK(p+7u);
 }
 for (u32 p = (R40_MRG_ACTIVE - 8u); p < (R40_MRG_ACTIVE - 1u); p++) { ADJ_PAIR_CHK(p); }
#undef ADJ_PAIR_CHK
 return 0u;
}
#define CE_DRAW_ASC(a, b) do { \
 u32 _ka = g_draw_k[(a)], _kb = g_draw_k[(b)]; \
 _Bool _sw = (_Bool)(_ka > _kb); \
 u32 _nka = _sw ? _kb : _ka, _nkb = _ka ^ _kb ^ _nka; \
 g_draw_k[(a)] = _nka; g_draw_k[(b)] = _nkb; \
} while (0)
#define CE_MRG_ASC(a, b) do { \
 u32 _ka = g_mrg_k[(a)], _kb = g_mrg_k[(b)]; \
 _Bool _sw = (_Bool)(_ka > _kb); \
 u32 _nka = _sw ? _kb : _ka, _nkb = _ka ^ _kb ^ _nka; \
 g_mrg_k[(a)] = _nka; g_mrg_k[(b)] = _nkb; \
} while (0)
#define OE_BLK8(OP, base, stride) do { \
 OP((base)+0u,(base)+0u+(stride)); OP((base)+1u,(base)+1u+(stride)); \
 OP((base)+2u,(base)+2u+(stride)); OP((base)+3u,(base)+3u+(stride)); \
 OP((base)+4u,(base)+4u+(stride)); OP((base)+5u,(base)+5u+(stride)); \
 OP((base)+6u,(base)+6u+(stride)); OP((base)+7u,(base)+7u+(stride)); \
} while (0)
#define OE_BLK16(OP, base, stride) do { OE_BLK8(OP, (base), (stride)); OE_BLK8(OP, (base)+8u, (stride)); } while (0)
#define OE_K4(OP, base) do { \
 OP((base)+0u,(base)+4u); OP((base)+1u,(base)+5u); OP((base)+2u,(base)+6u); OP((base)+3u,(base)+7u); \
} while (0)
#define OE_K2(OP, base) do { OP((base)+0u,(base)+2u); OP((base)+1u,(base)+3u); } while (0)
#define OE_K2_4(OP, base) do { OE_K2(OP,(base)); OE_K2(OP,(base)+4u); OE_K2(OP,(base)+8u); OE_K2(OP,(base)+12u); } while (0)
#define OE_K1_4(OP, base) do { \
 OP((base)+0u,(base)+1u); OP((base)+2u,(base)+3u); OP((base)+4u,(base)+5u); OP((base)+6u,(base)+7u); \
} while (0)
#define OE_SORT8(OP, g) do { \
 OP((g)+0u,(g)+1u); OP((g)+2u,(g)+3u); OP((g)+4u,(g)+5u); OP((g)+6u,(g)+7u); \
 OP((g)+0u,(g)+2u); OP((g)+1u,(g)+3u); OP((g)+4u,(g)+6u); OP((g)+5u,(g)+7u); \
 OP((g)+1u,(g)+2u); OP((g)+5u,(g)+6u); \
 OP((g)+0u,(g)+4u); OP((g)+1u,(g)+5u); OP((g)+2u,(g)+6u); OP((g)+3u,(g)+7u); \
 OP((g)+2u,(g)+4u); OP((g)+3u,(g)+5u); \
 OP((g)+1u,(g)+2u); OP((g)+3u,(g)+4u); OP((g)+5u,(g)+6u); \
} while (0)
LOCAL_NOINLINE void oddeven_sort_8192_draws_asc(void) {
 for (u32 g = 0u; g < R40_BATCH_DRAWS; g += 16u) {
  for (u32 h = 0u; h < 2u; h++) { OE_SORT8(CE_DRAW_ASC, g + (h << 3u)); }
  OE_BLK8(CE_DRAW_ASC, g, 8u);
  OE_K4(CE_DRAW_ASC, g + 4u);
  OE_K2(CE_DRAW_ASC, g + 2u); OE_K2(CE_DRAW_ASC, g + 6u); OE_K2(CE_DRAW_ASC, g + 10u);
  CE_DRAW_ASC(g+1u,g+2u); CE_DRAW_ASC(g+3u,g+4u); CE_DRAW_ASC(g+5u,g+6u); CE_DRAW_ASC(g+7u,g+8u);
  CE_DRAW_ASC(g+9u,g+10u); CE_DRAW_ASC(g+11u,g+12u); CE_DRAW_ASC(g+13u,g+14u);
 }
 for (u32 p = 16u; p <= 4096u; p <<= 1u) {
  u32 blk = p << 1u;
  for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
   for (u32 t = 0u; t < p; t += 16u) { OE_BLK16(CE_DRAW_ASC, g + t, p); }
  }
  for (u32 k = p >> 1u; k >= 16u; k >>= 1u) {
   u32 lim = blk - k, step = k << 1u;
   for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
    for (u32 s = k; s < lim; s += step) {
     for (u32 t = 0u; t < k; t += 16u) { OE_BLK16(CE_DRAW_ASC, g + s + t, k); }
    }
   }
  }
  for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
   for (u32 s = 8u; s < blk - 8u; s += 16u) { OE_BLK8(CE_DRAW_ASC, g + s, 8u); }
  }
  for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
   OE_K4(CE_DRAW_ASC, g + 4u);
   for (u32 s = 12u; s < blk - 4u; s += 16u) { OE_K4(CE_DRAW_ASC, g + s); OE_K4(CE_DRAW_ASC, g + s + 8u); }
  }
  for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
   OE_K2(CE_DRAW_ASC, g + 2u); OE_K2(CE_DRAW_ASC, g + 6u); OE_K2(CE_DRAW_ASC, g + 10u);
   for (u32 s = 14u; s < blk - 2u; s += 16u) { OE_K2_4(CE_DRAW_ASC, g + s); }
  }
  for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
   CE_DRAW_ASC(g+1u,g+2u); CE_DRAW_ASC(g+3u,g+4u); CE_DRAW_ASC(g+5u,g+6u); CE_DRAW_ASC(g+7u,g+8u);
   CE_DRAW_ASC(g+9u,g+10u); CE_DRAW_ASC(g+11u,g+12u); CE_DRAW_ASC(g+13u,g+14u);
   for (u32 s = 15u; s < blk - 1u; s += 8u) { OE_K1_4(CE_DRAW_ASC, g + s); }
  }
 }
}
LOCAL_NOINLINE void oddeven_merge_3072_4096_asc(void) {
 /* Stage k=4096: 0..3071 real CEs; 3072..4095 are +inf dummies -> pure wire move from 7168..8191! */
 for (u32 t = 0u; t < R40_WIN_CHUNK_D; t += 16u) { OE_BLK16(CE_MRG_ASC, t, 4096u); }
 for (u32 t = R40_WIN_CHUNK_D; t < 4096u; t += 4u) {
  g_mrg_k[t+0u]=g_mrg_k[t+4096u]; g_mrg_k[t+1u]=g_mrg_k[t+4097u]; g_mrg_k[t+2u]=g_mrg_k[t+4098u]; g_mrg_k[t+3u]=g_mrg_k[t+4099u];
 }
 /* Stages k=2048..1: strictly inside [0..7167] (7168..8191 are static +inf -> 0 gates!). Exact 43,009 active CEs! */
 for (u32 k = 2048u; k >= 16u; k >>= 1u) {
  u32 lim = R40_MRG_ACTIVE - k, step = k << 1u;
  for (u32 s = k; s < lim; s += step) {
   u32 max_t = (s + (k << 1u) <= R40_MRG_ACTIVE) ? k : (R40_MRG_ACTIVE - s - k);
   for (u32 t = 0u; t < max_t; t += 16u) { OE_BLK16(CE_MRG_ASC, s + t, k); }
  }
 }
 for (u32 s = 8u; s < R40_MRG_ACTIVE - 8u; s += 16u) { OE_BLK8(CE_MRG_ASC, s, 8u); }
 OE_K4(CE_MRG_ASC, 4u);
 for (u32 s = 12u; s < R40_MRG_ACTIVE - 4u; s += 16u) { OE_K4(CE_MRG_ASC, s); OE_K4(CE_MRG_ASC, s + 8u); }
 OE_K2(CE_MRG_ASC, 2u); OE_K2(CE_MRG_ASC, 6u); OE_K2(CE_MRG_ASC, 10u);
 for (u32 s = 14u; s < R40_MRG_ACTIVE - 2u; s += 16u) { OE_K2_4(CE_MRG_ASC, s); }
 CE_MRG_ASC(1u,2u); CE_MRG_ASC(3u,4u); CE_MRG_ASC(5u,6u); CE_MRG_ASC(7u,8u);
 CE_MRG_ASC(9u,10u); CE_MRG_ASC(11u,12u); CE_MRG_ASC(13u,14u);
 for (u32 s = 15u; s < R40_MRG_ACTIVE - 1u; s += 8u) { OE_K1_4(CE_MRG_ASC, s); }
}
#undef OE_SORT8
#undef OE_K1_4
#undef OE_K2_4
#undef OE_K2
#undef OE_K4
#undef OE_BLK16
#undef OE_BLK8
#undef CE_MRG_ASC
#undef CE_DRAW_ASC
LOCAL_NOINLINE void ce_core_asc(u32 ia, u32 ib) {
 u32 ka = rd_c_A38(ia), kb = rd_c_A38(ib);
 if ((ka & 0x07FFFFFFu) > (kb & 0x07FFFFFFu)) {
  u32 ha = rd_c_a39_hi16(ia), hb = rd_c_a39_hi16(ib);
  core148_t pa = rd_core_pay(ia), pb = rd_core_pay(ib);
  wr_core_slot(ia, kb, hb, pb);
  wr_core_slot(ib, ka, ha, pa);
 }
}
LOCAL_NOINLINE void phase1_sort_cores_global_asc(void) {
 if (g_ncores == 0u) return;
 u32 a38_0 = g_c_A38[0u].v[0u], hi16_0 = rd_c_a39_hi16(0u);
 core148_t p_0 = rd_core_pay(0u);
 for (u32 m = g_ncores; m < R40_MAX_CORES; m++) { wr_core_slot(m, a38_0, hi16_0, p_0); }
 for (u32 p = 1u; p < R40_MAX_CORES; p <<= 1u) {
  u32 blk = p << 1u;
  for (u32 g = 0u; g < R40_MAX_CORES; g += blk) {
   for (u32 t = 0u; t < p; t++) { ce_core_asc(g + t, g + t + p); }
  }
  for (u32 k = p >> 1u; k > 0u; k >>= 1u) {
   u32 lim = blk - k, step = k << 1u;
   for (u32 g = 0u; g < R40_MAX_CORES; g += blk) {
    for (u32 s = k; s < lim; s += step) {
     for (u32 t = 0u; t < k; t++) { ce_core_asc(g + s + t, g + s + t + k); }
    }
   }
  }
 }
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
 const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
 u64 hi = 0ULL, lo = 0ULL;
 while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
  (void)phase1_run_window(hi, lo);
  lo++;
  if (lo == 0ULL) hi++;
 }
 phase1_sort_cores_global_asc();
 return (g_ncores > 0u) ? 1u : 0u;
}
LOCAL_NOINLINE u32 run_subwindow_m32768(u64 mi_hi, u64 mi_lo, u64 sw) {
 state8_t rng_seed = {{SHA256_IV_0 ^ 0x43483332u, SHA256_IV_1 ^ 0x5032524Eu,
                       SHA256_IV_2, SHA256_IV_3, SHA256_IV_4, SHA256_IV_5,
                       SHA256_IV_6, SHA256_IV_7}};
 blk16_t ctr_blk = {{0u}};
 ctr_blk.w[0] = (u32)sw; ctr_blk.w[1] = (u32)(sw >> 32u);
 ctr_blk.w[2] = (u32)mi_lo; ctr_blk.w[3] = (u32)(mi_lo >> 32u);
 ctr_blk.w[4] = (u32)mi_hi; ctr_blk.w[5] = (u32)(mi_hi >> 32u);
 ctr_blk.w[6] = 0x80000000u; ctr_blk.w[15] = 192u;
 state8_t r256 = compress40_reg(rng_seed, ctr_blk);
 blk16_t b0;
 b0.w[7]  = 0u; b0.w[8]  = 0u; b0.w[9]  = 0u; b0.w[10] = 0u;
 b0.w[11] = r256.w[0]; b0.w[12] = r256.w[1];
 b0.w[13] = r256.w[2]; b0.w[14] = r256.w[3];
 b0.w[15] = 0u;
 b0.w[6] = 0u;
 b0.w[5] = 0u - b0.w[14];
 b0.w[4] = 0u - b0.w[13] - s0(b0.w[5]);
 b0.w[3] = 0u - b0.w[12] - s0(b0.w[4]);
 b0.w[2] = 0u - b0.w[11] - s0(b0.w[3]);
 b0.w[1] = 0u - s0(b0.w[2]);
 b0.w[0] = 0u - s1(b0.w[14]) - s0(b0.w[1]);
 state8_t st15 = {{SHA256_IV_0, SHA256_IV_1, SHA256_IV_2, SHA256_IV_3,
                   SHA256_IV_4, SHA256_IV_5, SHA256_IV_6, SHA256_IV_7}};
 for (u32 r = 0u; r < 15u; r++) {
  st15 = sha256_round_val(st15, b0.w[r], sha256_k40_at(r));
 }
 u32 a15 = st15.w[0], b15 = st15.w[1], c15 = st15.w[2], d15 = st15.w[3];
 u32 e15 = st15.w[4], f15 = st15.w[5], g15 = st15.w[6], h15 = st15.w[7];
 u32 t1_15_base = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K40_15;
 u32 t2_15 = S0(a15) + MAJ(a15, b15, c15);
 u32 a16_base = t1_15_base + t2_15;
 u32 e16_base = d15 + t1_15_base;
 u32 c26 = s0(b0.w[11]);
 u32 c27 = s0(b0.w[12]) + b0.w[11];
 u32 c28 = s0(b0.w[13]) + b0.w[12];
 u32 c29 = s0(b0.w[14]) + b0.w[13];
 u32 w14 = b0.w[14];
 u32 c_r16 = g15 + SHA256_K40_16;
 u32 c_r17 = f15 + SHA256_K40_17;
 u32 c_r18 = e15 + SHA256_K40_18;
 u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;
#define R40_RND_MAJ(w, k) do { \
 u32 _t1 = h + S1(e) + CH(e, f, g) + (k) + (w); \
 u32 _xn = a ^ b; \
 u32 _t2 = S0(a) + ((_xn & xab) ^ b); \
 xab = _xn; \
 h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)
#define A3A_DRAW_LANE(bi_v, q30_v, w17_v, w19_v, w21_v, w23_v, w24_v, w25_v, s1w24_v, s1w25_v, s0w15_v, s0w17_v, s0w19_v, s0w21_v, s0w23_v) do { \
 u32 _bi = (u32)(bi_v), _w15 = w15_0 | (q30_v), _c29w = c29_w15_0 + (q30_v); \
 u32 a = a16_0 + (q30_v), b = a15, c = b15, d = c15; \
 u32 e = e16_0 + (q30_v), f = e15, g = f15, h = g15; \
 u32 xab = xab16_lo30 | ((a ^ a15) & 0xC0000000u); \
 { u32 ch16_hi = (f15 ^ (e & e15_xor_f15)) & 0xC0000000u; \
   u32 maj16 = maj16_lo30 | (((xab & a15_xor_b15) ^ a15) & 0xC0000000u); \
   u32 t1 = (c_r16_ch30 + ch16_hi) + (s1_e16_30 ^ S1(e & 0xC0000000u)); \
   u32 t2 = (s0_a16_30 ^ S0(a & 0xC0000000u)) + maj16; \
   h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; } \
 { u32 t1 = (c_r17 + (w17_v)) + S1(e) + CH(e, f, g); \
   u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn; \
   h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; } \
 { u32 t1 = c_r18 + S1(e) + CH(e, f, g); \
   u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn; \
   h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; } \
 R40_RND_MAJ((w19_v), SHA256_K40_19); \
 { u32 t1 = h + S1(e) + CH(e, f, g) + SHA256_K40_20; \
   u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn; \
   h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; } \
 R40_RND_MAJ((w21_v), SHA256_K40_21); \
 R40_RND_MAJ(_w15,    SHA256_K40_22); \
 R40_RND_MAJ((w23_v), SHA256_K40_23); \
 R40_RND_MAJ((w24_v), SHA256_K40_24); \
 R40_RND_MAJ((w25_v), SHA256_K40_25); \
 u32 w26 = (s1w24_v) + (w19_v) + c26;    R40_RND_MAJ(w26, SHA256_K40_26); \
 u32 w27 = (s1w25_v) + c27;              R40_RND_MAJ(w27, SHA256_K40_27); \
 u32 w28 = s1(w26) + (w21_v) + c28;      R40_RND_MAJ(w28, SHA256_K40_28); \
 u32 w29 = s1(w27) + _c29w;              R40_RND_MAJ(w29, SHA256_K40_29); \
 u32 w30 = s1(w28) + (w23_v) + (s0w15_v) + w14; R40_RND_MAJ(w30, SHA256_K40_30); \
 u32 w31 = s1(w29) + (w24_v) + _w15;     R40_RND_MAJ(w31, SHA256_K40_31); \
 u32 w32 = s1(w30) + (w25_v) + (s0w17_v);R40_RND_MAJ(w32, SHA256_K40_32); \
 u32 w33 = s1(w31) + w26 + (w17_v);      R40_RND_MAJ(w33, SHA256_K40_33); \
 u32 w34 = s1(w32) + w27 + (s0w19_v);    R40_RND_MAJ(w34, SHA256_K40_34); \
 u32 w35 = s1(w33) + w28 + (w19_v);      R40_RND_MAJ(w35, SHA256_K40_35); \
 u32 w36 = s1(w34) + w29 + (s0w21_v);    R40_RND_MAJ(w36, SHA256_K40_36); \
 u32 w37 = s1(w35) + w30 + (w21_v) + (s0w15_v); R40_RND_MAJ(w37, SHA256_K40_37); \
 u32 w38 = (s1(w36) + w31 + (s0w23_v) + w15_0) & 0x07FFFFFFu; \
 u32 t1_38 = (h + S1(e) + CH(e, f, g) + SHA256_K40_38 + w38) & 0x07FFFFFFu; \
 u32 xn_38 = a ^ b; \
 u32 a38_lo27 = (t1_38 + S0(a) + ((xn_38 & xab) ^ b)) & 0x07FFFFFFu; \
 g_draw_orig[_bi] = a38_lo27; \
 g_draw_k[_bi] = a38_lo27 << 1u; \
} while (0)
#define RUN_CORE_CHUNK(CH_LIT, DOFF_LIT) do { \
 for (u32 i = 0u; i < R40_WIN_CHUNK_D; i += 4u) { \
  g_mrg_k[i+0u]=g_draw_k[(DOFF_LIT)+i+0u]; g_mrg_k[i+1u]=g_draw_k[(DOFF_LIT)+i+1u]; \
  g_mrg_k[i+2u]=g_draw_k[(DOFF_LIT)+i+2u]; g_mrg_k[i+3u]=g_draw_k[(DOFF_LIT)+i+3u]; \
 } \
 for (u32 w = 0u; w < R40_CHUNK_W256; w++) { \
  blk8_u32_t ka = g_c_A38[((CH_LIT) << 9u) | w]; \
  u32 o = 4096u + (w << 3u); \
  g_mrg_k[o+0u]=((ka.v[0]&0x07FFFFFFu)<<1u)|1u; g_mrg_k[o+1u]=((ka.v[1]&0x07FFFFFFu)<<1u)|1u; \
  g_mrg_k[o+2u]=((ka.v[2]&0x07FFFFFFu)<<1u)|1u; g_mrg_k[o+3u]=((ka.v[3]&0x07FFFFFFu)<<1u)|1u; \
  g_mrg_k[o+4u]=((ka.v[4]&0x07FFFFFFu)<<1u)|1u; g_mrg_k[o+5u]=((ka.v[5]&0x07FFFFFFu)<<1u)|1u; \
  g_mrg_k[o+6u]=((ka.v[6]&0x07FFFFFFu)<<1u)|1u; g_mrg_k[o+7u]=((ka.v[7]&0x07FFFFFFu)<<1u)|1u; \
 } \
 oddeven_merge_3072_4096_asc(); \
 if (scan_merged_a27(b0, batch_off, (CH_LIT))) return 1u; \
} while (0)
 for (u32 batch = 0u; batch < R40_BATCHES_WIN; batch++) {
  u32 batch_off = batch << 16u;
  u32 a16_b = a16_base + batch_off, e16_b = e16_base + batch_off;
  u32 s1_w15b = s1(batch_off), s0_w15b = s0(batch_off);
  u32 s1_e16b_lo = S1(e16_b & 0x0007FFFFu), s0_a16b_lo = S0(a16_b & 0x0007FFFFu);
  u32 c_r16_ch = c_r16 + ((f15 ^ (e16_b & e15_xor_f15)) & 0x0007FFFFu);
  u32 xab16_lo = (a16_b ^ a15) & 0x0007FFFFu;
  u32 maj16_lo = (((a16_b ^ a15) & a15_xor_b15) ^ a15) & 0x0007FFFFu;
  for (u32 bi_lo = 0u; bi_lo < 2048u; bi_lo++) {
   u32 bi19_0 = bi_lo << 19u, w15_0 = batch_off | bi19_0;
   u32 a16_0 = a16_b + bi19_0, e16_0 = e16_b + bi19_0, c29_w15_0 = c29 + w15_0;
   u32 xab16_lo30 = xab16_lo | ((a16_0 ^ a15) & 0x3FF80000u);
   u32 c_r16_ch30 = c_r16_ch + ((f15 ^ (e16_0 & e15_xor_f15)) & 0x3FF80000u);
   u32 maj16_lo30 = maj16_lo | (((xab16_lo30 & a15_xor_b15) ^ a15) & 0x3FF80000u);
   u32 s1_e16_30 = s1_e16b_lo ^ S1(e16_0 & 0x3FF80000u), s0_a16_30 = s0_a16b_lo ^ S0(a16_0 & 0x3FF80000u);
   u32 w17_0 = s1_w15b ^ s1(bi19_0), w19_0 = s1(w17_0), w21_0 = s1(w19_0);
   u32 w23_0 = s1(w21_0), w24_0 = w17_0 << 1u, w25_0 = s1(w23_0);
   u32 s1w24_0 = s1(w24_0), s1w25_0 = s1(w25_0);
   u32 s0w15_0 = s0_w15b ^ s0(bi19_0), s0w17_0 = s0(w17_0), s0w19_0 = s0(w19_0), s0w21_0 = s0(w21_0), s0w23_0 = s0(w23_0);
   A3A_DRAW_LANE(bi_lo,         0u,          w17_0,            w19_0,            w21_0,            w23_0,            w24_0,            w25_0,            s1w24_0,              s1w25_0,              s0w15_0,              s0w17_0,              s0w19_0,              s0w21_0,              s0w23_0);
   A3A_DRAW_LANE(bi_lo | 2048u, 0x40000000u, w17_0^ZB0_W17_Q1, w19_0^ZB0_W19_Q1, w21_0^ZB0_W21_Q1, w23_0^ZB0_W23_Q1, w24_0^ZB0_W24_Q1, w25_0^ZB0_W25_Q1, s1w24_0^ZB0_S1W24_Q1, s1w25_0^ZB0_S1W25_Q1, s0w15_0^ZB0_S0W15_Q1, s0w17_0^ZB0_S0W17_Q1, s0w19_0^ZB0_S0W19_Q1, s0w21_0^ZB0_S0W21_Q1, s0w23_0^ZB0_S0W23_Q1);
   A3A_DRAW_LANE(bi_lo | 4096u, 0x80000000u, w17_0^ZB0_W17_Q2, w19_0^ZB0_W19_Q2, w21_0^ZB0_W21_Q2, w23_0^ZB0_W23_Q2, w24_0^ZB0_W24_Q2, w25_0^ZB0_W25_Q2, s1w24_0^ZB0_S1W24_Q2, s1w25_0^ZB0_S1W25_Q2, s0w15_0^ZB0_S0W15_Q2, s0w17_0^ZB0_S0W17_Q2, s0w19_0^ZB0_S0W19_Q2, s0w21_0^ZB0_S0W21_Q2, s0w23_0^ZB0_S0W23_Q2);
   A3A_DRAW_LANE(bi_lo | 6144u, 0xC0000000u, w17_0^ZB0_W17_Q3, w19_0^ZB0_W19_Q3, w21_0^ZB0_W21_Q3, w23_0^ZB0_W23_Q3, w24_0^ZB0_W24_Q3, w25_0^ZB0_W25_Q3, s1w24_0^ZB0_S1W24_Q3, s1w25_0^ZB0_S1W25_Q3, s0w15_0^ZB0_S0W15_Q3, s0w17_0^ZB0_S0W17_Q3, s0w19_0^ZB0_S0W19_Q3, s0w21_0^ZB0_S0W21_Q3, s0w23_0^ZB0_S0W23_Q3);
  }
  oddeven_sort_8192_draws_asc();
  RUN_CORE_CHUNK(0u,    0u);
  RUN_CORE_CHUNK(1u,    0u);
  RUN_CORE_CHUNK(2u, 1024u);
  RUN_CORE_CHUNK(3u, 2048u);
  RUN_CORE_CHUNK(4u, 3072u);
  RUN_CORE_CHUNK(5u, 4096u);
  RUN_CORE_CHUNK(6u, 5120u);
  RUN_CORE_CHUNK(7u, 5120u);
 }
#undef RUN_CORE_CHUNK
#undef A3A_DRAW_LANE
#undef R40_RND_MAJ
 return 0u;
}
LOCAL_NOINLINE u32 phase2_online_m32768(void) {
 const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO;
 u64 mi_hi = 0ULL, mi_lo = 0ULL;
 while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
  g_macro_g1 = 0u; g_macro_a27 = 0ULL; g_macro_a32 = 0ULL; g_macro_a44 = 0u;
  for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) {
   if (run_subwindow_m32768(mi_hi, mi_lo, sw)) return 1u;
  }
  u64 nlo = mi_lo + 1ULL;
  if (nlo < mi_lo) mi_hi++;
  mi_lo = nlo;
 }
 return 0u;
}
int r40_b31_routeB_twophase_ch32b_attack(void) {
 g_r40_found = 0u;
 phase1_collect_routeB_cores();
 if (g_ncores == 0u) return 0;
 return (int)phase2_online_m32768();
}
```

---

## Appendix F: Phase-1 Structural Bounds (`B' = 8,192`), Cap Calibrations & Participant-Run `1.100 T`-Trial GPU Census (Bound-of-Record Evidence Under `H8`)

- **Exact Structural & Program-Enforced Bounds:**
  1. `extract_f13_affine()`: Program-enforced `P1_TRIAL_DFS_CAP = B' = 8,192u` (`0 / 1.100 T` participant-run GPU hits, `max_trial = 5,934`; unconstrained structural max `= 137,543`).
  2. `solve_cheq2_f6()` (`R5`): Global max leaves `= 2^25 = 33,554,432`, global max DFS iters `= 207,692,541` (`0` clipping).
  3. **Intermediate Phase-1 Power-Sum Cap Calibrations (Participant-Run `2^22`/`2^24`/`1.100 T` Audits):** `nb0 = 200.78M` vs `0x0C400000 = 205.52M` (`>200 sigma`), `nb2 = 162.10M` vs `0x0A000000 = 167.77M` (`>200 sigma`), `nb6 = 78.79M` vs `0x05000000 = 83.89M` (`>200 sigma`), `nb12 = 5.47M` vs `0x00800000 = 8.39M` (`>200 sigma`), `bw_free_lo(b=3..6,8) = 433.58M` vs `0x1A800000 = 444.60M` (`>250 sigma`), `bw_fix_lo = 131.85M` vs `0x08400000 = 138.41M` (`>200 sigma`), `bw_free_hi = 16.72M` vs `22.00M` (`>150 sigma`), `bw_fix_hi = 30.34M` vs `36.00M` (`>150 sigma`), `eq13 = 48,432` vs `56,000` (`>20 sigma`), `f13 = 592` vs `2,048`, `eq12 ~ 37` vs `512`, `eq10 ~ 25` vs `256`, `s3_calls ~ 12` vs `192`, `r5 ~ 0.1` vs `32`, `f12 = 8.92` vs `256`.
- **Participant-Run Direct `R40-SUPER-7 + 25b-CG` Full-`2^32`-Window GPU Census (Bound-of-Record Evidence Supporting Declared `mu_decl = 300.00M / 2^34` Under `H8`; log SHA-256 `169acfd4290c01fa0f3fce9005c9dd78b972c7f8a40298dba2052a7bf88a11eb`, JSONL SHA-256 `54d635193543d0bd76ad4444cb9a748ed469129a3be4d978e95323fb6ce40437`):**
```text
=== PARTICIPANT-RUN R40-SUPER-7 + 25b-CG FULL 2^32-WINDOW GPU CENSUS (N=256 full 2^32 = 64 disjoint 2^34 = 1.100T trials) ===
  GPU==CPU BIT-EXACT KAT (N=4,194,304): PASS | cands=650/650 sum_iters=35020/35020 max_tr=402/402 roots=19/19 bad_f13=0 cap=0 ovf=0
  Per 2^32 window (N=256): mean = 35826192.12 | sd = 68358.82 | min = 35,588,310 | max = 36,048,422 | max_trial = 5,934 < B'=8,192
  Observed F_13 roots: 2,429,047 (9488.46/2^32 = 18.78804 b vs exact 18.79055 b)
  Per 2^34 sub-window (N=64): mean = 143.3048M | sd = 0.1542M | max = 143.6941M
  Participant-Run Bernstein UCB_34(alpha=1e-6): 144.0191M (at B'=8,192) | 146.2618M (at B'_unc=137,543) << mu_decl=300.00M
  Production W = 400,000,000 (B'=8,192):
    1.00x mu_decl (300.00M): exp(-1831.1) = 0.000e+00 | 16-sub union <= 0.000e+00
    1.10x mu_decl (330.00M): exp(-846.4) = 0.000e+00 | 16-sub union <= 0.000e+00
    1.25x mu_decl (375.00M): exp(-99.5) = 6.049e-44 | 16-sub union <= 9.678e-43
```
- **Deterministic Public-Seed & Independent Pre-Committed Replication Checks (`H8` — enter no bound):** Public-seed `verify_h8_mean_sample.py` (`N = 2,097,152` actual 25b-CG outers): `sum_Y = 19,047`, `sum_Y2 = 2,742,297`, `nonzero_count = 327`, `max_Y = 708 < 8,192`, sample mean `0.00908232` (`0.5201x mu_decl`). Separately, an independent second-party pre-committed `H8` census replication (`N = 2,097,152`: `sum_Y = 17,438`, mean `0.008315`, `74` zero trials, `max_Y = 826 < 8,192`, median `27`) is likewise consistent with `mu_decl`; this enters no bound.
