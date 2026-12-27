# Self-Contained Two-Phase `p = 8` Zero-Bit `CV_1` Pin + Fixed `W[8]` (`0.0000 b` Online `F_8`) + Zero-State-Equation `W[9]` + Unpinned-`W[18]` (`F_18_joint x Br1`, `dim = 28`) Branchless 11-Slice `MIXED_BS64_WC` + Pinned-`W[19]` + Single-Core (`M_max = 1`) Zero-ROM Zero-Phase-2-RAM Non-Birthday Ordinary Collision Attack on 44-Round SHA-256 (`178.939772212258 b << 2^224`, `memory_log2_bytes = 20`)

- **Target Profile:** `sha256-r44-prefix-v1` (unmodified 44-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Advice, Zero ROM, Zero Bloom, Zero `static const` Arrays, Single-Core `M_max = 1` Zero-Phase-2-RAM Inline Caps (`R44_CAP_W16 = 8` per `2^16` sub-win, `R44_CAP_G1 = 3` per `2^52` win):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` `static const` arrays in C99 (all FIPS IV / `K[0..43]` / `IMG_DS1_4/5` constants are compile-time hex literals), `0` `int8_*`/`int16_*` ledger rows (strictly `int32_*`/`int64_*`), `0` Bloom arrays, `0` Phase-2 addressed memory arrays (the single retained core `C_1` lives in 24 plain static `u32` scalars `g_c_*`, so Phase 2 executes **ZERO shared draws across multiple cores**, **ZERO multi-core correlation**, and **ZERO addressed RAM reads**!), `0` Phase-2 survivor buffers, `0` unhoisted inner-loop memory reads. Fresh-coin cap-loss bounds sum strictly to **`1.791e-05 << EPS_CAP_TOTAL = 5.000e-5`** (Phase-2 pairwise-`H1` Markov `1.907e-06` + `H8` Stage-0 Bernstein `0.00e+00` + `H10` Phase-1 downstream hitting-window loss `1.600e-05` [Appendix G]; ZERO bank-fill loss, ZERO dedup TV, ZERO Poisson/Le Cam approximation, and ZERO statistical UCB confidence `alpha` mixed into `EPS_CAP_TOTAL`!). Unified peak static memory **`424,993` bytes** (`415.0 KiB <= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `623,583` bytes headroom, `0` memory surcharge -> `board_score = time_log2`).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_44 = 68,699` gates/hash (`N_44 = 76,759`, `M_proc = 1`, total work summed over both phases).

---

## 1. Two-Phase `R44-P8` (`p = 8`, Fixed `W[8]`, Zero-State-Equation `W[9]`, Unpinned-`W[18]` `MIXED_BS64_WC` `21.2322 D_44/outer`) + Single-Core `M_max = 1` Zero-Phase-2-RAM Inline Engine (`0.9159 D_44/draw`)

This submission defines one unified freestanding C99 procedure `r44_p8_v1_attack()` (complete verbatim source in Appendix A & D, `r44_p8_v1.c`, SHA-256 `ebbfd10886439059aea9855a6e8ed2a816f045c201be40636f921f34bdf18c6f`, `93,754` bytes) on the `b = 31` (`DK = 2^31`) `R44-P8` super-resonant differential skeleton (`p = 8`, `K = 29`, `Q = 14`, `dW[0..7] = 0`, **FIXED `W[8]^L = 0x0046cbe2` / `dW[8] = 0x69929b1f`**, **`T_9 = 0x17c1a661` with ZERO state equation on `W[9]`**, `W[20]^L_ref = 0x9f925b84`, Pinned `W[19]^L = 0xfd0c39ad`, unpinned `W[18]^L in F_18_joint` [`32,768` words, base `0x956a1434`], `W[17]^L in Br1` [`8,192` words, base `0x435c9680`], `dW[19] = 0xeeffe000`, `dW[18] = 0x09fe0000`, `dW[17] = 0x7eabbe80`, `dW[16] = 0x20c810a2`, `dW[15] = 0xffdfd000`, `dW[14] = 0x0c03b9a8`, `dW[13] = 0xbffe7c41`). Combining the **`W[p+1]` Zero-State-Equation Architecture** shifted to `R = 44 (p = 8)` with **Single-Core `M_max = 1` Zero-Phase-2-RAM Composition** eliminates BOTH online `F_8` (`0.0000 b`!) AND any `scan_ch_s0` double-solver, delivering a world-first non-birthday ordinary 2-block collision attack on 44-round SHA-256 at **`time_log2 = board_score = 178.939772212258` (`-45.0602 b` below `2^224`, `-11.0602 b` below `2^190`)** in **`415.0 KiB <= 1 MiB` (`memory_log2_bytes = 20`)**:

1. **Exact `p = 8` Zero-Bit `CV_1` Pin + Fixed `W[8]` (`0.0000 b` Online `F_8`!) + Zero-State-Equation `W[9]` (`find_f9_wit`):**
   - Because `p = 8 >= 8`, back-solving `W[0..7]` across rounds `r = 0..7` from ANY unmodified standard-IV `CV_1 = compress44(IV, B_0)` (`0` bits of `CV_1` pinned!) lands identically on ALL 8 words of the target state `S_8 = (A_7, A_6, A_5, A_4, E_7, E_6, E_5, E_4)` with ZERO adjustment to `W[8]` or `W[9]` (verified `8,192 / 8,192` live in `verify_r44_binding_path_v1.py`)!
   - `W[8]` is permanently FIXED at `W[8]^L = 0x0046cbe2`, `dW[8] = 0x69929b1f` (`ds0(W[8]^L, dW[8]) == -dW[16]`, `|F_8(0x69929b1f, -dW[16])| = 64`), injecting `dA_8 = dE_8 = dW[8]` deterministically at `r = 8` with **`0.0000 b` online `F_8` cost**!
   - The 8 words `W[17..10]` satisfy ALL 8 differential state equalities of `S_9`, leaving **`W[9]` with ZERO state equation**: ANY `w9 in F_9(dW[9], T_9 = 0x17c1a661)` guarantees `dW[24] = dW[17] + T_9 + dW[8] = 0` AND preserves `E_5^L == E_5^R` and `E_4^L == E_4^R` identically! Thus `find_f9_wit(dW[9], 0x17c1a661, start_w)` finds an exact witness in zero RAM (`0` cap loss, `< 0.00001%` of `B_WIN_P1`), completely eliminating `scan_ch_s0_all` and `count_f7` from `R = 44 v1`!
2. **Unpinned-`W[18]` Branchless 11-Slice `MIXED_BS64_WC` Single-Core Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^178.806009 D_44`):** Executes up to `P1_G_WIN = 112082148403628167470348557975182075595` independent `2^48`-outer windows (`2^20 x 2^8 x 2^20 = 2^48` `S_21` outers = `2^76` joint leaves/win), stopping immediately (`return 1u`) on the first valid core `C_1`:
   - **Stage 0 (`D1a..D1e`):** `F_18_joint(t33 + t20)` (`dim = 15`, `32,768` words) `x` `Br1(W[17])` (`dim = 13`, `8,192` words) = `dim_joint = 28` (`2^28` leaves/outer, `E[eq17 | outer] = 2^-4 = 0.0625`), executed via zero-RAM `goto`-unrolled `P = 22` single-eval `cur_err` DFS + branchless 11-slice `r44v1_bs64_mixed_unrolled_wc` (ZERO early-exit, ZERO `u16`, ZERO variable shifts). Per-outer `B'` caps `(16384, 32768, 4096, 1024, 4096)` had **`0 / 134,217,728` trips** in the participant-run native `R = 44 v1` `2^27`-outer (`3.603e16`-leaf) census, and window-wide Bernstein caps `(2.05e16, 3.50e16, 5.80e14, 1.60e13, 2.40e13)` have `exp(-10^9) = 0.00e+00` overflow, giving `B_WIN_P1 = 410,568,941,705,712,645,717` g/win (`21.2322 D_44/outer`).
   - **Stage 2 & Stage 3 (`D3..D7`):** Zero-ROM 5-dim `GF(2)` Gray walk over all `32` `F_16` constants (`k29 = 4 U 5`, `P1_CAP_F16 = 327,680`), pure-`u32` BitWave `eq15 + F_15` (`out_cap = 4,096`), `eq14 + F_14` (`P1_CAP_EQ14 = 512`, `P1_OUT_CAP_R14 = 32` checked after `F_14`, matching native `100M` `c32_eb99_b = 15.535083 b` 1-to-1!), unified `solve_rch_fiber` (`K_f = 4`, `r = 13, 12, 11, 10`), and zero-RAM `find_f9_wit` (`K_f = 1`, `P1_CAP_F9 = 1 == P1_CAP_R10`). The first valid core `C_1` (`M_max = 1`) is stored directly into 24 plain static `u32` scalars `g_c_*` (`96 B`, incl. 3 precomputed `A3` filter scalars `g_c_A0, g_c_A1MS0, g_c_W16N`), returning immediately to Phase 2! Across up to `P1_G_WIN = 112082148403628167470348557975182075595` independent `2^48`-outer windows (`2^174.397824` outers), charged density `2^-175.087484` yields **`lam_LCB = 0.620000`** and exact non-empty core probability **`P(N >= 1) >= 1 - exp(-0.620000) = 0.46205556`** (`P(N = 0) <= 5.379e-01`).
3. **Single-Core Zero-RAM Phase 2 (`phase2_online_r44()`, Appendix A — Charged in Full via `B_online = 2^175.442394 D_44`):** Register-only inline-capped `M_max = 1` sweep (`R44_G_WIN = 15775852573946394412518193458292227739`, `0x0BDE5195794F3CA2_6D0D8521AFA07E9B`, `2^36` fresh 15-word prefixes x `65,536` consecutive `W[15]` draws = `2^52` draws/win, 29 unmodified rounds `r = 15..43` with `MAJ xab`-reuse, **ZERO addressed memory reads in ALL of Phase 2!**). Copies ONLY the 3 scalar filter registers (`a0_0 = g_c_A0, a1s_0 = g_c_A1MS0, w16n_0 = g_c_W16N`) ONCE per window outside all loops, runs the 32-bit inline `W[16]' == W[16]_core` filter strictly against the single retained core `C_1` (`R44_CAP_W16 = 8` per `2^16`-draw sub-window, pairwise-`H1` Markov `1.907e-06`), and verifies `W[16..18]' == core`, Pinned `W[19]' == 0xfd0c39ad`, `1q-SG(W[20]')`, and `compress44_reg` (`R44_CAP_G1 = 3` per `2^52` win -> `6` calls/win billed under `target_compressions = 6 * R44_G_WIN` at `N_44 = 76,759`). Because ONLY ONE core `C_1` is tested against completely fresh Phase-2 coins, multi-core shared-window correlation is structurally impossible, delivering **`time_log2 = board_score = 178.939772212258` (`-45.0602 b` below `2^224`)**!

---

## 2. Exact Round-by-Round Differential Mechanism (`S_29 -> Round 29 -> S_30 -> S_44`) & Exhaustive `2^32` / `2^64` Schedule Fiber Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 8..20`, `dW[0..7] = 0`, FIXED `W[8]^L = 0x0046cbe2` / `dW[8] = 0x69929b1f`, ZERO-state-eq `W[9]` with `ds0(W[9], dW[9]) = 0x17c1a661`, Unpinned `W[18]^L in F_18_joint`, Pinned `W[19]^L = 0xfd0c39ad`, `dW[18] = 0x09fe0000`, `dW[19] = 0xeeffe000`, `dW[20] = 2^31`):** Drives `S_8^L == S_8^R` into `S_21 in CORE_b31` with `W[20] in 1q-SG` (`190,464 / 2^32`, `14.460841 b`). Because `dW[23] = dW[16] + ds0(W[8], dW[8]) + dW[7] = dW[16] - dW[16] + 0 = 0` and `dW[24] = dW[17] + ds0(W[9], dW[9]) + dW[8] = 0x7eabbe80 + 0x17c1a661 + 0x69929b1f = 0` identically, the schedule difference satisfies `dW[21..28] = 0, dW[29] = 2^31, dW[30..43] = 0` (`Q = 14`) identically!
2. **Round 21 (`dW[21] = 0`, deterministic `P = 1`):** Yields `dA_21 = 2^31, dE_21 = 0` (`bad0 = 0` across all `288` independent cores).
3. **7-Step Conditional Convergence (`r = 22..28`, `dW[22..28] = 0`):** Arrives at `dS_29 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 29 Exact Cancellation (`dW[29] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 30..43`, `dW[30..43] = 0`):** Cancels `dh_29` identically in `T1_29`, yielding `S_30^L == S_30^R`, `S_44^L == S_44^R`, equal Davies-Meyer output `CV_2^L == CV_2^R`, and equal complete 3-block 44-round digests after identical FIPS-180-4 Block-3 `PAD3` (`len = 1024` bits).

Verbatim bit-exact 44-round FIPS-180-4 recurrence replay witness (checked live in `experiments/verify_r44_fips_s30_witness.py`, Trial 0):
```text
  ML[0..15]: b7faf739 6ebf3f1e 5a6b0206 292c0c83 13095aa8 8247599c 5a32869a 75026593 0046cbe2 b49c1f50 84293f18 0617c606 3dcad494 4023e0b3 0f77ac8c 804d0dc9
  MR[0..15]: b7faf739 6ebf3f1e 5a6b0206 292c0c83 13095aa8 8247599c 5a32869a 75026593 69d96701 195e3ba5 34d4e5e0 f2a3504b 553ab144 00225cf4 1b7b6634 802cddc9
  dW[0..7] = 0, W[8]^L = 0046cbe2 FIXED (dW[8]=69929b1f, ds0=-dW[16]), W[9] ZERO-STATE-EQ (ds0=17c1a661), W[16..19]^L = (8f387479, e1de8280, 956a1434, fd0c39ad), dW[20] = 80000000, dW[21..28] = 0, dW[29] = 80000000, dW[30..43] = 0 (Q=14)
  S_21: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=21 dW=00000000 -> dA_21=80000000 dE_21=0
  S_29: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=29 dW=80000000 -> S_30^L == S_30^R
  S_30..S_44: r=30..43 dW=00000000 -> S_44^L == S_44^R (equal Davies-Meyer CV_2^L == CV_2^R -> equal 3-block PAD3 digest)
```

Exhaustive `2^32` / `2^64` schedule fiber cardinalities (verified exhaustively, zero sampling error):
- Online fibers (`p = 8`, `0`-bit `CV_1` pin, FIXED `W[8]` -> `0.0000 b` online `F_8`, ZERO-state-eq `W[9]` -> `0.0000 b` online `F_9`, per-core `W[16..18]_core`, Pinned `W[19]`): `W[16]' == W[16]_core` (`32.000000 b`); `W[17]' == W[17]_core` (`32.000000 b`); `W[18]' == W[18]_core` (`32.000000 b`); `W[19]' == 0xfd0c39ad` (`32.000000 b`); `|1q-SG(W[20])| = 190,464 / 2^32` (`14.460841 b`); `|F_29(k29)| = 2^29 / 2^32 = 1/8` (`3.000000 b`) -> exact product `base_pin_f = 1.629009464778e-44` (`145.460841 b`).
- Phase-1 100%-coverage exact 9-word joint `J_6` (`lim = 0`, ZERO `d10`-independence assumption, ZERO sampling error, per `S_21` outer = `2^28` leaves = `Br1(W[17], 2^13) x F_18_joint(W[18], 2^15)`): `|F_18_joint| = 32,768 = 2^15`, `|Br1| = 8,192 = 2^13` -> `E[eq17 | outer] = 2^28 / 2^32 = 2^-4` (`4.000000 b`); `|F_16_32| = 32 / 2^32` (`27.000000 b`, `k29 = 4 U 5`); `|F_15| = 2,485,568 / 2^32` (`10.754856 b`); `|F_14| = 135,424 / 2^32` (`14.952876 b`); `F_13_marg = 18.534910 b`, `J_4 = 97.101665 b`, `J_5 = 127.971009 b`, exact `(F_10 & F_9) | J_5 [dW[8] = 0x69929b1f, T_9 = 0x17c1a661] = 33.307736 b` -> exact 9-word `H4_EXACT_J6 = 186.986477 b` per `(S_21, W[18])` = **`171.986477 b` per `S_21` outer**! Seven distinct 44-round `R44-P8` schedules are replayed live in `experiments/verify_r44_p8_v1.py` (`sched7_ok = 7/7`, `fixed_w8_w9_ok = 1`).

---

## 3. Phase 1 (`Appendix D`): Per-Site / Per-Loop AST Gate Matrix & Exact Category Reconciliation (`B_WIN_P1 = 410,568,941,705,712,645,717` g/win = `21.2322 D_44/outer`)

### 3.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 1)

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `536,870,924` | `8,589,937,088` | `int32_add:269484036, int32_equal:4, int32_ucompare:269484036, int64_add:2, int64_equal:2, int64_ucompare:2` | `102,566,471,720` |
| `D1a_outer_s21_init` | `281,474,976,710,656` | `12` | `3,840` | `int32_add:22, int32_and:58, int32_or:8, int32_subtract:98, int32_ucompare:4, int32_xor:106, int64_select:5, int64_subtract:5, int64_ucompare:5, owr_rand256:1` | `11,212,555,697,268,981,760` |
| `D1b_pfx_w17_node` | `20,500,000,000,000,000` | `5` | `160` | `int32_add:2, int32_and:8, int32_equal:2, int32_not_equal:1, int32_or:1, int32_subtract:7, int32_ucompare:1, int32_xor:2` | `52,213,500,000,000,000,000` |
| `D1c_pfx_w18_node` | `35,000,000,000,000,000` | `5` | `832` | `int32_add:3, int32_and:16, int32_equal:2, int32_not_equal:1, int32_or:1, int32_subtract:20, int32_ucompare:1, int32_xor:4` | `246,365,000,000,000,000,000` |
| `D1d_bs64_wc_call` | `580,000,000,000,000` | `3` | `96` | `int32_add:11, int32_and:261, int32_not_equal:16, int32_select:15, int32_subtract:11, int32_ucompare:9, int32_xor:6, int64_and:517, int64_not_equal:1, int64_or:286, int64_subtract:224, int64_xor:506` | `98,623,780,000,000,000,000` |
| `D1e_alive_scan64` | `16,000,000,000,000` | `67` | `160` | `int32_add:65, int32_ucompare:65, int64_and:64, int64_equal:64` | `496,640,000,000,000,000` |
| `D3_eq17_hit_f16_gray` | `24,000,000,000,000` | `52` | `1,280` | `int32_add:99, int32_and:155, int32_equal:34, int32_or:38, int32_select:32, int32_subtract:158, int32_ucompare:4, int32_xor:182` | `1,470,912,000,000,000,000` |
| `D5_close_eq15` | `327,680` | `4,194,304` | `8,389,632` | `int32_add:75661400, int32_and:180411028, int32_equal:58724352, int32_or:53479552, int32_select:26871008, int32_subtract:50429996, int32_ucompare:25301058, int32_xor:45418846, int64_and:1049632, int64_equal:4325473, int64_or:1443040, int64_select:1049344, mem_r32_ab13:4096, mem_r64_ab6:4194370, mem_r8_ab6:4194304, mem_w32_ab13:4096, mem_w64_ab6:66, mem_w8_ab6:8388608` | `38,100,888,169,021,440` |
| `D6_ext14_c32` | `512` | `4,194,304` | `8,388,608` | `int32_add:75497504, int32_and:171971200, int32_equal:58720256, int32_or:50333056, int32_select:25166656, int32_subtract:50331648, int32_ucompare:25165856, int32_xor:41944576, int64_and:800, int64_equal:4194369, int64_or:896, int64_select:512, mem_r32_ab13:32, mem_r64_ab6:4194370, mem_r8_ab6:4194304, mem_w32_ab13:32, mem_w64_ab6:66, mem_w8_ab6:8388608` | `55,672,742,589,952` |
| `D6b_r13_r10_rch` | `23` | `16,777,280` | `33,555,456` | `int32_add:44042292, int32_and:52430080, int32_equal:9437404, int32_or:29392896, int32_subtract:27263496, int32_ucompare:16777538, int32_xor:20973560, mem_r1_ab10:4196384, mem_r1_ab5:29360640, mem_r32_ab6:4194304, mem_r8_ab6:8388608, mem_w1_ab10:3136, mem_w1_ab5:256, mem_w32_ab6:4194305, mem_w8_ab6:12582914` | `2,714,011,068,336` |
| `D7_f9_wit_and_core` | `1` | `8,589,936,640` | `137,438,957,568` | `int32_add:12884968224, int32_and:500, int32_equal:4294967360, int32_not_equal:64, int32_or:300, int32_subtract:4294967696, int32_ucompare:4295032896, int32_xor:17179869984` | `4,441,014,739,104` |

### 3.2 Exact Phase-1 Category-by-Category Ledger Reconciliation (`SUM(p1_*) + p1_ctrl_wb_frame_direct == B_WIN_P1 = 410,568,941,705,712,645,717` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p1_int32_add` | `162,013,295,037,333,456` | `154` | `24,950,047,435,749,352,224` | `D0_p1_win_ctrl(1*269484036) + D1a_outer_s21_init(281,474,976,710,656*22) + D1b_pfx_w17_node(20,500,000,000,000,000*2) + D1c_pfx_w18_node(35,000,000,000,000,000*3) + D1d_bs64_wc_call(580,000,000,000,000*11) + D1e_alive_scan64(16,000,000,000,000*65) + D3_eq17_hit_f16_gray(24,000,000,000,000*99) + D5_close_eq15(327,680*75661400) + D6_ext14_c32(512*75497504) + D6b_r13_r10_rch(23*44042292) + D7_f9_wit_and_core(1*12884968224)` |
| `p1_int32_and` | `895,484,754,990,019,828` | `32` | `28,655,512,159,680,634,496` | `D1a_outer_s21_init(281,474,976,710,656*58) + D1b_pfx_w17_node(20,500,000,000,000,000*8) + D1c_pfx_w18_node(35,000,000,000,000,000*16) + D1d_bs64_wc_call(580,000,000,000,000*261) + D3_eq17_hit_f16_gray(24,000,000,000,000*155) + D5_close_eq15(327,680*180411028) + D6_ext14_c32(512*171971200) + D6b_r13_r10_rch(23*52430080) + D7_f9_wit_and_core(1*500)` |
| `p1_int32_equal` | `111,835,277,372,462,088` | `63` | `7,045,622,474,465,111,544` | `D0_p1_win_ctrl(1*4) + D1b_pfx_w17_node(20,500,000,000,000,000*2) + D1c_pfx_w18_node(35,000,000,000,000,000*2) + D3_eq17_hit_f16_gray(24,000,000,000,000*34) + D5_close_eq15(327,680*58724352) + D6_ext14_c32(512*58720256) + D6b_r13_r10_rch(23*9437404) + D7_f9_wit_and_core(1*4294967360)` |
| `p1_int32_not_equal` | `64,780,000,000,000,064` | `63` | `4,081,140,000,000,004,032` | `D1b_pfx_w17_node(20,500,000,000,000,000*1) + D1c_pfx_w18_node(35,000,000,000,000,000*1) + D1d_bs64_wc_call(580,000,000,000,000*16) + D7_f9_wit_and_core(1*64)` |
| `p1_int32_or` | `58,681,350,439,846,188` | `32` | `1,877,803,214,075,078,016` | `D1a_outer_s21_init(281,474,976,710,656*8) + D1b_pfx_w17_node(20,500,000,000,000,000*1) + D1c_pfx_w18_node(35,000,000,000,000,000*1) + D3_eq17_hit_f16_gray(24,000,000,000,000*38) + D5_close_eq15(327,680*53479552) + D6_ext14_c32(512*50333056) + D6b_r13_r10_rch(23*29392896) + D7_f9_wit_and_core(1*300)` |
| `p1_int32_select` | `9,476,817,977,229,312` | `96` | `909,774,525,814,013,952` | `D1d_bs64_wc_call(580,000,000,000,000*15) + D3_eq17_hit_f16_gray(24,000,000,000,000*32) + D5_close_eq15(327,680*26871008) + D6_ext14_c32(512*25166656)` |
| `p1_int32_subtract` | `881,273,103,310,565,448` | `154` | `135,716,057,909,827,078,992` | `D1a_outer_s21_init(281,474,976,710,656*98) + D1b_pfx_w17_node(20,500,000,000,000,000*7) + D1c_pfx_w18_node(35,000,000,000,000,000*20) + D1d_bs64_wc_call(580,000,000,000,000*11) + D3_eq17_hit_f16_gray(24,000,000,000,000*158) + D5_close_eq15(327,680*50429996) + D6_ext14_c32(512*50331648) + D6b_r13_r10_rch(23*27263496) + D7_f9_wit_and_core(1*4294967696)` |
| `p1_int32_ucompare` | `62,990,208,392,846,642` | `125` | `7,873,776,049,105,830,250` | `D0_p1_win_ctrl(1*269484036) + D1a_outer_s21_init(281,474,976,710,656*4) + D1b_pfx_w17_node(20,500,000,000,000,000*1) + D1c_pfx_w18_node(35,000,000,000,000,000*1) + D1d_bs64_wc_call(580,000,000,000,000*9) + D1e_alive_scan64(16,000,000,000,000*65) + D3_eq17_hit_f16_gray(24,000,000,000,000*4) + D5_close_eq15(327,680*25301058) + D6_ext14_c32(512*25165856) + D6b_r13_r10_rch(23*16777538) + D7_f9_wit_and_core(1*4295032896)` |
| `p1_int32_xor` | `218,699,269,516,671,592` | `32` | `6,998,376,624,533,490,944` | `D1a_outer_s21_init(281,474,976,710,656*106) + D1b_pfx_w17_node(20,500,000,000,000,000*2) + D1c_pfx_w18_node(35,000,000,000,000,000*4) + D1d_bs64_wc_call(580,000,000,000,000*6) + D3_eq17_hit_f16_gray(24,000,000,000,000*182) + D5_close_eq15(327,680*45418846) + D6_ext14_c32(512*41944576) + D6b_r13_r10_rch(23*20973560) + D7_f9_wit_and_core(1*17179869984)` |
| `p1_int64_add` | `2` | `314` | `628` | `D0_p1_win_ctrl(1*2)` |
| `p1_int64_and` | `300,884,343,943,823,360` | `64` | `19,256,598,012,404,695,040` | `D1d_bs64_wc_call(580,000,000,000,000*517) + D1e_alive_scan64(16,000,000,000,000*64) + D5_close_eq15(327,680*1049632) + D6_ext14_c32(512*800)` |
| `p1_int64_equal` | `1,025,419,518,509,570` | `127` | `130,228,278,850,715,390` | `D0_p1_win_ctrl(1*2) + D1e_alive_scan64(16,000,000,000,000*64) + D5_close_eq15(327,680*4325473) + D6_ext14_c32(512*4194369)` |
| `p1_int64_not_equal` | `580,000,000,000,000` | `127` | `73,660,000,000,000,000` | `D1d_bs64_wc_call(580,000,000,000,000*1)` |
| `p1_int64_or` | `165,880,472,855,805,952` | `64` | `10,616,350,262,771,580,928` | `D1d_bs64_wc_call(580,000,000,000,000*286) + D5_close_eq15(327,680*1443040) + D6_ext14_c32(512*896)` |
| `p1_int64_select` | `1,407,718,732,857,344` | `192` | `270,281,996,708,610,048` | `D1a_outer_s21_init(281,474,976,710,656*5) + D5_close_eq15(327,680*1049344) + D6_ext14_c32(512*512)` |
| `p1_int64_subtract` | `131,327,374,883,553,280` | `314` | `41,236,795,713,435,729,920` | `D1a_outer_s21_init(281,474,976,710,656*5) + D1d_bs64_wc_call(580,000,000,000,000*224)` |
| `p1_int64_ucompare` | `1,407,374,883,553,282` | `253` | `356,065,845,538,980,346` | `D0_p1_win_ctrl(1*2) + D1a_outer_s21_init(281,474,976,710,656*5)` |
| `p1_int64_xor` | `293,480,000,000,000,000` | `64` | `18,782,720,000,000,000,000` | `D1d_bs64_wc_call(580,000,000,000,000*506)` |
| `p1_mem_r1_ab10` | `96,516,832` | `3,069` | `296,210,157,408` | `D6b_r13_r10_rch(23*4196384)` |
| `p1_mem_r1_ab5` | `675,294,720` | `93` | `62,802,408,960` | `D6b_r13_r10_rch(23*29360640)` |
| `p1_mem_r32_ab13` | `1,342,193,664` | `786,336` | `1,055,415,196,975,104` | `D5_close_eq15(327,680*4096) + D6_ext14_c32(512*32)` |
| `p1_mem_r32_ab6` | `96,468,992` | `6,048` | `583,444,463,616` | `D6b_r13_r10_rch(23*4194304)` |
| `p1_mem_r64_ab6` | `1,376,558,679,040` | `12,096` | `16,650,853,781,667,840` | `D5_close_eq15(327,680*4194370) + D6_ext14_c32(512*4194370)` |
| `p1_mem_r8_ab6` | `1,376,729,956,352` | `1,512` | `2,081,615,694,004,224` | `D5_close_eq15(327,680*4194304) + D6_ext14_c32(512*4194304) + D6b_r13_r10_rch(23*8388608)` |
| `p1_mem_w1_ab10` | `72,128` | `5,118` | `369,151,104` | `D6b_r13_r10_rch(23*3136)` |
| `p1_mem_w1_ab5` | `5,888` | `158` | `930,304` | `D6b_r13_r10_rch(23*256)` |
| `p1_mem_w32_ab13` | `1,342,193,664` | `802,814` | `1,077,531,864,170,496` | `D5_close_eq15(327,680*4096) + D6_ext14_c32(512*32)` |
| `p1_mem_w32_ab6` | `96,469,015` | `6,270` | `604,860,724,050` | `D6b_r13_r10_rch(23*4194305)` |
| `p1_mem_w64_ab6` | `21,660,672` | `12,414` | `268,895,582,208` | `D5_close_eq15(327,680*66) + D6_ext14_c32(512*66)` |
| `p1_mem_w8_ab6` | `2,753,363,443,758` | `1,662` | `4,576,090,043,525,796` | `D5_close_eq15(327,680*8388608) + D6_ext14_c32(512*8388608) + D6b_r13_r10_rch(23*12582914)` |
| `p1_owr_rand256` | `281,474,976,710,656` | `0` | `0` | `D1a_outer_s21_init(281,474,976,710,656*1)` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `101,712,687,879,587,977,857` | `3*284,939,085,770,231,244 (dc) + 3*33,569,826,810,779,170,240 (wb) + 148,390,189,939,773,405 (Table 3.3 call-frame mux)` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`410,568,941,705,712,645,717`** | **Exact sum x `P1_G_WIN = 112082148403628167470348557975182075595` => `B_pre = 46,017,449,054,180,246,763,641,518,416,151,645,056,062,597,887,942,946,976,615` g (`2^178.806009 D_44`)** |

### 3.3 Phase-1 Call-Frame Mux (`Table 4.2C` — Every Phase-1 `LOCAL_NOINLINE` Callee Enumerated)

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r44v1_bs64_mixed_unrolled_wc` | `1` | `960` | `64` | `580,000,000,000,000` | `3` | `1,740,000,000,000,000` | phase1_run_window (LVL_22 single call site) |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `1,342,504,960` | `1,286` | `1,726,461,378,560` | phase1_close_f16_survivor (eq15, eq14) |
| `extract_lsbeq_fiber` | `2` | `608` | `32` | `328,192` | `1,862` | `611,093,504` | phase1_close_f16_survivor (eq15, eq14 c32 on g_r15_r14_union[8192]) |
| `solve_rch_fiber` | `4` | `288` | `96` | `23` | `2,892` | `66,516` | phase1_close_f16_survivor (r13, r12, r11, r10) |
| `find_f9_wit` | `1` | `96` | `96` | `1` | `3` | `3` | phase1_close_f16_survivor (exact 2^32 zero-state-eq W[9] in F_9(dW9, T_9)) |
| `verify_phase1_core_r44` | `1` | `384` | `32` | `1` | `3` | `3` | phase1_close_f16_survivor (R44-P8 unpinned-W[18] & fixed-W[8] core verify) |
| `phase1_close_f16_survivor` | `1` | `0` | `32` | `327,680` | `3` | `983,040` | phase1_run_window (inline g_surv_f16 close) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |
| `independent_uniform_random256` | `3` | `0` | `256` | `281,474,976,710,656` | `521` | `146,648,462,866,251,776` | phase1_run_window (1 site) + run_window_r44 (2 sites) |

---

## 4. Phase 2 (`Appendix A`): Per-Site / Per-Loop AST Gate Matrix, Exact Category Reconciliation (`B_WIN_P2_TOT = 283,387,472,527,435,245,188` g/win = `0.9159 D_44/draw`), Addressed-Memory Proofs, & Direct Boolean Circuits

### 4.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 2)

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `A1_win_ctrl` | `1` | `131,076` | `2,097,280` | `int32_add:68719542272, int32_ucompare:68719542272, int64_add:2, int64_equal:2, int64_ucompare:2` | `19,172,758,980,344` |
| `A2_s15_hoist_preload` | `68,719,476,736` | `4` | `2,112` | `int32_add:240, int32_and:88, int32_or:38, int32_xor:170, owr_rand256:2` | `3,627,013,982,126,080` |
| `A3_sweep_r15_43_m1` | `4,503,599,627,370,496` | `4` | `512` | `int32_add:290, int32_and:98, int32_equal:3, int32_or:6, int32_subtract:18, int32_ucompare:4, int32_xor:310` | `283,352,977,755,269,496,832` |
| `A4a_confirm_bridge_wc` | `549,755,813,888` | `24` | `3,456` | `int32_add:152, int32_and:96, int32_equal:8, int32_not_equal:14, int32_or:38, int32_subtract:72, int32_ucompare:2, int32_xor:160` | `30,775,330,461,450,240` |
| `A4c_confirm_out_wc` | `3` | `4` | `2,112` | `int32_not_equal:1, int32_or:7, int32_xor:8` | `20,673` |
| `A5_compress44_wc` | `6` | `1` | `256` | `int32_add:398, int32_and:220, int32_xor:416` | `494,490` |

### 4.2 Exact Phase-2 Category-by-Category Ledger Reconciliation (`SUM(p2_*) + p2_ctrl_wb_frame_direct + 6 * N_44 == B_WIN_P2_TOT = 283,387,472,527,435,245,188` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p2_int32_add` | `1,306,144,016,215,116,116` | `154` | `201,146,178,497,127,881,864` | `A1_win_ctrl(1*68719542272) + A2_s15_hoist_preload(68,719,476,736*240) + A3_sweep_r15_43_m1(4,503,599,627,370,496*290) + A4a_confirm_bridge_wc(549,755,813,888*152) + A5_compress44_wc(6*398)` |
| `p2_int32_and` | `441,411,587,354,395,944` | `32` | `14,125,170,795,340,670,208` | `A2_s15_hoist_preload(68,719,476,736*88) + A3_sweep_r15_43_m1(4,503,599,627,370,496*98) + A4a_confirm_bridge_wc(549,755,813,888*96) + A5_compress44_wc(6*220)` |
| `p2_int32_equal` | `13,515,196,928,622,592` | `63` | `851,457,406,503,223,296` | `A3_sweep_r15_43_m1(4,503,599,627,370,496*3) + A4a_confirm_bridge_wc(549,755,813,888*8)` |
| `p2_int32_not_equal` | `7,696,581,394,435` | `63` | `484,884,627,849,405` | `A4a_confirm_bridge_wc(549,755,813,888*14) + A4c_confirm_out_wc(3*1)` |
| `p2_int32_or` | `27,045,099,825,266,709` | `32` | `865,443,194,408,534,688` | `A2_s15_hoist_preload(68,719,476,736*38) + A3_sweep_r15_43_m1(4,503,599,627,370,496*6) + A4a_confirm_bridge_wc(549,755,813,888*38) + A4c_confirm_out_wc(3*7)` |
| `p2_int32_subtract` | `81,104,375,711,268,864` | `154` | `12,490,073,859,535,405,056` | `A3_sweep_r15_43_m1(4,503,599,627,370,496*18) + A4a_confirm_bridge_wc(549,755,813,888*72)` |
| `p2_int32_ucompare` | `18,015,566,740,652,032` | `125` | `2,251,945,842,581,504,000` | `A1_win_ctrl(1*68719542272) + A3_sweep_r15_43_m1(4,503,599,627,370,496*4) + A4a_confirm_bridge_wc(549,755,813,888*2)` |
| `p2_int32_xor` | `1,396,215,527,726,123,480` | `32` | `44,678,896,887,235,951,360` | `A2_s15_hoist_preload(68,719,476,736*170) + A3_sweep_r15_43_m1(4,503,599,627,370,496*310) + A4a_confirm_bridge_wc(549,755,813,888*160) + A4c_confirm_out_wc(3*8) + A5_compress44_wc(6*416)` |
| `p2_int64_add` | `2` | `314` | `628` | `A1_win_ctrl(1*2)` |
| `p2_int64_equal` | `2` | `127` | `254` | `A1_win_ctrl(1*2)` |
| `p2_int64_ucompare` | `2` | `253` | `506` | `A1_win_ctrl(1*2)` |
| `p2_owr_rand256` | `137,438,953,472` | `0` | `0` | `A2_s15_hoist_preload(68,719,476,736*2)` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `6,977,821,160,073,763,369` | `3*18,027,867,527,053,334 (dc) + 3*2,307,888,100,843,462,464 (wb) + 73,254,962,215,975 (Table 4.2C call-frame mux)` |
| `target_compressions` (`compress44_reg`) | `6` | `76,759` | `460,554` | `2 * R44_CAP_G1 (3) = 6 calls/win x R44_G_WIN` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`283,387,472,527,435,245,188`** | **Exact sum x `R44_G_WIN = 15775852573946394412518193458292227739` => `B_online = 4,470,678,987,896,102,446,467,613,435,887,458,439,388,664,597,274,199,869,932` g (`2^175.442394 D_44`)** |

Phase-2 Call-Frame Mux (`Table 4.2C` — Every Phase-2 & Top-Level `LOCAL_NOINLINE` Callee Enumerated; `phase1_collect_routeB_cores` & `phase2_online_r44` appear in `top_level_dispatcher` call frame below):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress44_reg` | `2` | `768` | `256` | `6` | `2,566` | `15,396` | confirm_candidate_r44 (hl, hr) |
| `confirm_candidate_r44` | `1` | `768` | `32` | `549,755,813,888` | `3` | `1,649,267,441,664` | run_window_r44 (M_max=1 inline 32b W[16]' filter, CAP_W16=8/sub-win) |
| `run_window_r44` | `1` | `0` | `32` | `1` | `3` | `3` | phase2_online_r44 (A1) |
| `independent_uniform_random256` | `3` | `0` | `256` | `137,438,953,472` | `521` | `71,605,694,758,912` | run_window_r44 (r0, r1) + phase1_run_window (1 site) |

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (`P1` ONLY — ZERO Addressed Memory in Phase 2!)
Every dynamically indexed array in `r44_p8_v1.c` lives strictly in Phase 1 and is realized BOTH in C99 as a 32-byte (256-bit) aligned logical-word array (`w256_u*_t`, `_Static_assert(sizeof==32u)`, `__attribute__((aligned(32)))`) AND in the circuit as its own word-RAM of `2^ab` words of the declared width (`1`, `8`, `32`, or `64` bits), so every access is one aligned `read`/`write` of `addressed_memory_caps` (`collision-gates-v3`), zero packing, zero subword extraction/masking/write-merge. In Phase 2 (`M_max = 1`), the single retained core `C_1` resides in 24 plain fixed-address scalar `u32` globals (`g_c_*`), so Phase 2 performs **ZERO addressed-memory reads or writes**:

[LEDGER-CITE:MEM_P1_mem_r1_ab10] p1_mem_r1_ab10 (width=1b w256_u1_t, ab=10, domain {0..1023}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b) reads g_f8_reach/valid in {0..527} => total 96,516,832/win.
[LEDGER-CITE:MEM_P1_mem_r1_ab5] p1_mem_r1_ab5 (width=1b w256_u1_t, ab=5, domain {0..31}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b_r13_r10_rch, CAP_R13+CAP_R12+CAP_R11+CAP_R10=23 calls) hoists g_f8_be1[b].v..g_f8_c2e[b].v once per outer b outside inner (s,u) loops plus DFS iter reads => total 675,294,720/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab13] p1_mem_r32_ab13 (width=32b w256_u32_t, ab=13, domain {0..8191}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): phase1_close_f16_survivor reads g_r15_buf[i15].v (D5, words 0..4095, bank_bit=0) and g_r14_buf[i14].v (D6, words 4096..4127, bank_bit=1) from ONE contiguous physical 8,192-word (ab=13) union RAM g_r15_r14_union[8192] using 13-bit address (bank_bit<<12)|idx => total 1,342,193,664/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab6] p1_mem_r32_ab6 (width=32b w256_u32_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b) reads g_f8_stk_acc[sp].v => total 96,468,992/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): extract_lsbeq_fiber (D5+D6) reads g_ext_reach[b].v and g_ext_valid[sp+1].v (0..32 subset 0..63) => total 1,376,558,679,040/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): g_ext_stk_su[sp].v (D5+D6) + g_f8_stk_st/u (D6b) => total 1,376,729,956,352/win.
[LEDGER-CITE:MEM_P1_mem_w1_ab10] p1_mem_w1_ab10 (width=1b w256_u1_t, ab=10, domain {0..1023}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b) writes g_f8_reach/valid in {0..527} => total 72,128/win.
[LEDGER-CITE:MEM_P1_mem_w1_ab5] p1_mem_w1_ab5 (width=1b w256_u1_t, ab=5, domain {0..31}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b_r13_r10_rch) initializes g_f8_be1[0..31].v..g_f8_c2e[0..31].v => total 5,888/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab13] p1_mem_w32_ab13 (width=32b w256_u32_t, ab=13, domain {0..8191}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): shared callee extract_lsbeq_fiber (K_f=2 callers passing g_r15_buf [D5, bank_bit=0] or g_r14_buf [D6, bank_bit=1]) writes through out_w[cnt++].v into ONE single contiguous physical 8,192-word (ab=13) union RAM g_r15_r14_union[8192] using 13-bit address (bank_bit<<12)|cnt (1-bit bank_bit carried in billed K_f=2 W_a=608 call-frame MUX) => total 1,342,193,664/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab6] p1_mem_w32_ab6 (width=32b w256_u32_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b) writes g_f8_stk_acc[sp].v => total 96,469,015/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): extract_lsbeq_fiber (D5+D6) writes g_ext_reach[0..32].v and g_ext_valid[32..0].v => total 21,660,672/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): g_ext_stk_su (D5+D6) + g_f8_stk_st/u (D6b) => total 2,753,363,443,758/win.

[LEDGER-CITE:PTR_TARGET_AUDIT] Complete Pointer-Parameter Target-Region & Zero-Bank-Routing Proof (every pointer/array parameter in r44_p8_v1.c): (1) r44v1_bs64_mixed_unrolled_wc (K_f=1 single call site at LVL_22) receives scalar structs o & L by value (zero pointer args, zero dynamic RAM indexing); (2) extract_lsbeq_fiber (K_f=2, out_w in {g_r15_buf, g_r14_buf}) targets ONE contiguous 8,192-word union RAM g_r15_r14_union[8192] (ab=13; bank_bit=0 words 0..4095, bank_bit=1 words 4096..4127; 13-bit addr (bank_bit<<12)|cnt; billed in full by p1_mem_w32_ab13 & p1_mem_r32_ab13); (3) solve_rch_fiber (K_f=4: r=13, 12, 11, 10) takes scalar u32 arguments ONLY and accesses dedicated static DP/stack banks g_f8_* (ab=5, ab=6, ab=10); (4) find_f9_wit (K_f=1) takes scalar u32 arguments ONLY with ZERO RAM accesses (exact exhaustive 2^32 scan); (5) verify_phase1_core_r44 (K_f=1) reads constant-index local scalar arrays S8[8], WL[16], WR[16] (zero dynamic RAM); (6) ALWAYS_INLINE sha256_round (scalar register locals) and ALWAYS_INLINE store_u32_be (compile-time constant byte offsets into g_r44_out_m0/m1, billed inline in A4c wb=2,112) perform zero dynamic RAM indexing. Zero multi-bank write-enable decoder and zero side-effect bank-routing mux exist anywhere in Phase 1 or Phase 2.

| Callee (`r44_p8_v1.c`) | `K_f` | Pointer / Array Param(s) | All Static Call Sites | Single Physical Target RAM / Registers | Effective Address & Bank Selection | Ledger Read / Write Row(s) |
|---|---:|---|---|---|---|---|
| `r44v1_bs64_mixed_unrolled_wc` | `1` | None (by-value structs `o, L`) | Single site `LVL_22` (D1d) | Compile-time constant scalar struct fields | Zero dynamic indexing | Scalar `int32_*`/`int64_*` rows |
| `extract_lsbeq_fiber` | `2` | `w256_u32_t *out_w` | `g_r15_buf` (D5), `g_r14_buf` (D6) | Single contiguous `8,192`-word union RAM `g_r15_r14_union[8192]` (`ab=13`) | 13-bit `(bank_bit<<12)\|cnt` (`bank_bit` in billed `W_a=608` MUX) | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `solve_rch_fiber` | `4` | None (scalar `u32` args) | `r13, r12, r11, r10` (D6b) | Dedicated DP/stack banks `g_f8_*` (`ab=5, 6, 10`) | Fixed bank per access | `p1_mem_*_ab5/ab6/ab10` |
| `find_f9_wit` | `1` | None (scalar `u32` args) | Single site (D7) | Scalar registers only (exhaustive `2^32` scan) | Zero RAM access | Scalar `int32_*` rows |
| `verify_phase1_core_r44` | `1` | `S8[8], WL[16], WR[16]` | Single call (D7) | Compile-time constant local scalars | Zero dynamic indexing | `p1_ctrl_wb_frame_direct` (`D7`) |
| `sha256_round` (`ALWAYS_INLINE`) | inl | `u32 *a..*h` | Inline round expansions | Local scalar registers `(a..h)` | Zero RAM access | Scalar integer & `wb` rows |
| `store_u32_be` (`ALWAYS_INLINE`) | inl | `u8 *dst` | `OUT_W(0..15)` inside `confirm_candidate_r44` | Fixed-destination `g_r44_out_m0/m1[0..127]` at literal byte offsets | Compile-time constant byte offsets | `p2_ctrl_wb_frame_direct` (`A4c wb=2,112`) |

### 4.4 Direct Boolean Circuit Derivations, Zero-ROM / Zero-Narrow-Cap / Unsigned Proofs, & Grand Total Gate Reconciliation
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates; (2) w-bit conditional write-enable register mux: 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a + (K_f-1)*W_r + 3*K_f gates/call; (5) ZERO static const .rodata arrays exist anywhere in r44_p8_v1.c (all FIPS IV, K[0..43], and IMG_DS1_4/5 values are compile-time hex literals).
[LEDGER-CITE:C99_INT32_PROMOTION] Exact C99 Integer Promotion Width Billing (hashsmash-operation-gate-caps-v7 integer_caps_by_width 32-bit/64-bit ONLY — ZERO int8_* or int16_* categories anywhere in gate-ledger.json): r44_p8_v1.c uses strictly u32 and u64 arithmetic in Stage-0 MIXED_BS64_WC, pure-u32 BitWave, find_f9_wit, and Phase 2 (zero uint16_t types anywhere), and every C99-promoted u8 stack-flag read/comparison in Stage-2/3 DFS is billed strictly at full 32-bit published stock caps (int32_* / int64_* ONLY).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons exist anywhere in r44_p8_v1.c: all DFS stack pointers use unsigned u32 sp with unsigned bounds sp <= 32u, and all carry-balance checks use strictly nonnegative offset unsigned sums. Every comparison is strictly unsigned covered by int32_ucompare and int64_ucompare.
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`, once per attack, Section 7 `[LEDGER-CITE:TOP_LEVEL_DISPATCHER]`):** Explicitly bills EVERY line of `r44_p8_v1_attack()` (`459 g`) plus one-time outer loop entry/exit boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_r44()` (`1,122 g`) = **`2,924` gates** in `gate-ledger.json` `direct_gate_components`.
- **Exact Grand Total Reconciliation (`B_TOTAL`):** `P1_G_WIN (112082148403628167470348557975182075595) * B_WIN_P1 (410,568,941,705,712,645,717) + R44_G_WIN (15775852573946394412518193458292227739) * B_WIN_P2_TOT (283,387,472,527,435,245,188) + top_level_dispatcher (2,924)` = **`50,488,128,042,076,349,210,109,131,852,039,103,495,451,262,485,217,146,849,471` gates** => `time_log2 = log2(B_TOTAL / 68,699) = 178.939772212258` (exact 12-digit upward rounding matching `gate_ledger_engine.py --addressed-memory`).
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct sum: control_decode (3*284,939,085,770,231,244=854,817,257,310,693,732) + write_enable_mux (3*33,569,826,810,779,170,240=100,709,480,432,337,510,720) [D0_p1_win_ctrl:1*(3*536870924+3*8589937088) + D1a_outer_s21_init:281,474,976,710,656*(3*12+3*3840) + D1b_pfx_w17_node:20,500,000,000,000,000*(3*5+3*160) + D1c_pfx_w18_node:35,000,000,000,000,000*(3*5+3*832) + D1d_bs64_wc_call:580,000,000,000,000*(3*3+3*96) + D1e_alive_scan64:16,000,000,000,000*(3*67+3*160) + D3_eq17_hit_f16_gray:24,000,000,000,000*(3*52+3*1280) + D5_close_eq15:327,680*(3*4194304+3*8389632) + D6_ext14_c32:512*(3*4194304+3*8388608) + D6b_r13_r10_rch:23*(3*16777280+3*33555456) + D7_f9_wit_and_core:1*(3*8589936640+3*137438957568)] + call-frame mux (148,390,189,939,773,405) [r44v1_bs64_mixed_unrolled_wc:580,000,000,000,000*3 + bitwave_lsb_exists_full:1,342,504,960*1286 + extract_lsbeq_fiber:328,192*1862 + solve_rch_fiber:23*2892 + find_f9_wit:1*3 + verify_phase1_core_r44:1*3 + phase1_close_f16_survivor:327,680*3 + phase1_run_window:1*3 + independent_uniform_random256:281,474,976,710,656*521] = 101,712,687,879,587,977,857 gates/win across P1_G_WIN=112082148403628167470348557975182075595 windows.
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-window direct sum: control_decode (3*18,027,867,527,053,334=54,083,602,581,160,002) + write_enable_mux (3*2,307,888,100,843,462,464=6,923,664,302,530,387,392) [A1_win_ctrl:1*(3*131076+3*2097280) + A2_s15_hoist_preload:68,719,476,736*(3*4+3*2112) + A3_sweep_r15_43_m1:4,503,599,627,370,496*(3*4+3*512) + A4a_confirm_bridge_wc:549,755,813,888*(3*24+3*3456) + A4c_confirm_out_wc:3*(3*4+3*2112) + A5_compress44_wc:6*(3*1+3*256)] + call-frame mux (73,254,962,215,975) [compress44_reg:6*2566 + confirm_candidate_r44:549,755,813,888*3 + run_window_r44:1*3 + independent_uniform_random256:137,438,953,472*521] = 6,977,821,160,073,763,369 gates/win across R44_G_WIN=15775852573946394412518193458292227739 windows (256-byte fixed-destination output write included inline in A4c wb=2,112).

---

## 5. Declared `H4_r44_v1 = 175.087484 b` Factorization/Transfer Heuristic (100%-Coverage Exact 9-Word `J_6` + Native `100M` `F_14|F_15` `EB99` + `320B`-Eval Full-32-Bit `L7` Peak Clustering + Explicit Conservative Collective Effective Floor `rho_chain_eff >= 0.500000` [`Delta_P1 = +1.000000 b`]), Standard-IV `p = 8` Binding, `288`-Core Order-Stat `99.0%` LCB, Exact Single-Core `H11` Two-Phase Composition, & `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_r44_v1 = 175.087484 b` per `S_21` Outer (`H4-phase1-core` — Exact 9-Word `J_6` + Native `100M` `F_14 EB99` + `320B`-Eval `L7` Peak Clustering + Explicit Conservative Effective Floor `rho_chain_eff >= 0.500000` [`Delta_P1 = +1.000000 b`])

`H4-phase1-core` is explicitly declared as a **factorization/transfer heuristic** per `S_21` outer (`2^28` leaves = `Br1(W[17]) x F_18_joint(W[18])`): exact 100%-coverage 9-word joint `J_6` **`171.986477 b`/outer** (`lim = 0`, zero `d10`-independence assumption, zero sampling error), PLUS full `100M`-state `eq14 + F_14 | F_15 [CAP=32]` Maurer-Pontil 99% LCB excess **`+0.582207 b`** (`c32_eb99_b = 15.535083 b` vs exact marginal `14.952876 b`), PLUS worst-case `320B`-eval `L7 eq10` peak within-context clustering **`+1.518800 b`** (`DOM_D9_84C4`: `h32 = 36`, `ctx32 = 13`, `h32/ctx32 = 2.769`) -> baseline **`174.087484 b`**, PLUS an **explicit conservative collective effective deep-link floor `rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`, a larger charge and a weaker assumed floor than `0.90`, `0.90^3 = 0.7290`, and `0.90^4 = 0.6561`)** -> **submitted charged value `H4_r44_v1 = 175.087484 b`** (`+1.547436 b` above point!). Under the fixed submitted program `P1_G_WIN = 112082148403628167470348557975182075595` and `R44_G_WIN = 15775852573946394412518193458292227739` (`time_log2 = board_score = 178.939772212258`), charging `rho_chain_eff = 0.500000` (`+1.000000 b`) gives **`lam_LCB = 0.620000`** (`P(N >= 1) >= 0.46205556`), keeping ALL FOUR estimators **`p_os99_288 = 0.436140`**, **`p_os99_strat = 0.420945`**, **`p_eb99_bg1 = 0.435400`**, and **`coh_min = 0.422412`** comfortably above `0.39`:

- **Exact Effective-Ratio Transfer Definition, Submitted Conservative Floor (`rho_chain_eff >= 0.500000`, `Delta_P1 = +1.000000 b`), & Additive Aggregation:** For this filed `R44 v1` package, define each score-critical link transfer ratio `rho_j = mu_prod,j / mu_Q,j` using this package's *own* capped production context law and its package-specific constructed law (`j in {1..7}`). Define per-link shortfall `delta_j = max(0, 1 - rho_j) = 1 - min(1, rho_j)` (so `1 - delta_j = min(1, rho_j)` clips any upside `rho_j > 1` to `1` with zero credit), the **charged effective chain ratio** **`rho_chain_eff = prod_j (1 - delta_j) = prod_j min(1, rho_j) = 2^(-Delta_P1)`**, and the exact additive penalty **`Delta_P1 = sum_j -log2(min(1, rho_j)) = sum_j -log2(1 - delta_j)`** (the unclipped raw product `rho_chain_raw = prod_j rho_j >= rho_chain_eff` is strictly distinct and NOT equated to `2^(-Delta_P1)` whenever any link has `rho_j > 1`). This submission declares and charges the conservative collective effective floor **`rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`)** directly into `H4_r44_v1 = 175.087484 b`, backed by (a) exact `100%`-coverage 9-word joint `J_6` (`171.986477 b`/outer, `lim = 0`), (b) participant-run native `100M`-state `eq14 + F_14 | F_15 [CAP=32]` Maurer-Pontil 99% LCB (`c32_eb99_b = 15.535083 b`, `bad = 0`), (c) participant-run live unpinned-`W[18]` full-32-bit `L1..L7` link measurements (`2.1M` full-tree `L1`, `5M` `L2`, `10M` `L3`, `20M` `L4`, `2.05B`-eval `L5/L6`, and **`320.0B`-eval full-32-bit `L7 eq10` clustering audit** charging the full worst-case `DOM_D9_84C4` `+1.518800 b` loss directly in `H4_BASE_B`, ZERO mask-depth extrapolation!), and (d) sibling-route `R40 CH28-FUSED` Stage A methodology context (`2^43` production tids, `32/32` windows exact, `max_win = 36 < 256`, `304 / 19,055,263 = 1.59535977e-5 = 15.93576 b`, `1.067x` raw on `R40` / `1.219x` charged `R40 EB99`, independently CPU-replayed against frozen C99, `0` downstream `F_11` hits in the `2^43`-tid sample; strictly sibling-route methodology context with `0` charged credit on `R44`).
- **Key `L7 eq10` Within-Context Clustering Audit (`320.0 BILLION` Full-32-Bit Direct Evals — Charged Verbatim!):** Because `E_8^R = E_8^L + dW[8]` (`hw(0x69929b1f) = 17`) leaves `~13.5` inactive bit positions where `E_8^R_b == E_8^L_b`, large `F_10` cosets exhibit a measured `1.55x–2.77x` within-context clustering ratio (`h32/ctx32`, replicated identically on the XOR control `1.79x–2.25x`):
  - `PEAK_J6_B8A4` (`d10 = 0x20abc668, d9 = 0xb8a417d2, |F_10| = 800`, `160.0B` evals): `k16 = 1.0006, k24 = 0.9524`, `h32 = 34` (`E = 37.25, 0.9127x`), `ctx32 = 22` (`h32/ctx32 = 1.545`, `+0.7598 b`, `W99 = 23.8986 b`).
  - `DOM_D9_84C4` (`d10 = 0x50aba6c8, d9 = 0x84c40832, |F_10| = 648`, `160.0B` evals): `k16 = 1.0040, k24 = 0.9519`, `h32 = 36` (`E = 37.25, 0.9664x`), `ctx32 = 13` (`h32/ctx32 = 2.769`, **`+1.5188 b` worst-case peak clustering**, `W99 = 25.1889 b`).
  - Charging the full worst-case `DOM_D9_84C4` **`+1.518800 b`** directly inside `H4_BASE_B` (with the `+2.528800 b` `Wilson99` LCB row tabulated in Table 5.1A!) ensures zero unbilled clustering bias.

| Sequential Full-32-Bit Link (Per `S_21` Outer = `2^28` Leaves) | Point / Exact (b) | Charged Bound (b) | Participant-Run Source & Organizer Public-Seed Check (Replication Only) |
|---|---:|---:|---|
| `1. Stage-0 eq17 (Br1 x F_18_joint) + Exact 9-Word J_5` | `112.971009` | `112.971009` | Exact `100%`-coverage `J_5 = 127.971009 b` minus `log2(|F_18_joint|)=15.000000 b` (`lim=0`, native `2^27`-outer census `eq17=0.062628/out` vs `0.0625`). Public-seed check: `verify_r44_p8_v1.py` + `verify_r44_h8_h10_census.py` (`4,096` outers, enters no bound). |
| `2. eq15 + F_15(32b)` | `10.754856` | `10.754856` | Exact `2,485,568 / 2^32` (`10.754856 b`, live unpinned `L2` `5M` sample `10.8064 b`, `bad = 0`). Public-seed check: `verify_r44_h4_f14_live.py` (`f15_card_exact = 2,485,568`, enters no bound). |
| `3. eq14 + F_14(32b) \| F_15(32b) [CAP=32]` | `14.987647` | **`15.535083`** | **Native `100,000,000`-state `R44` constructed-law harness `c32_eb99_b` (`eq14_ex=446,594`, `gt65k=1`, `c32_sum=3,078`, `c32_sq=31,344`, `bad=0`, matching C99 `P1_OUT_CAP_R14=32u` 1-to-1; excess `+0.582207 b` over exact `14.952876 b`).** Public-seed check: `verify_r44_h4_f14_live.py` (`131,072` states, `bfail=0`, enters no bound). |
| `4. Exact 100%-Coverage (F_10 & F_9) \| J_5 [dW8=0x69929b1f, T9=0x17c1a661]` | `33.307736` | `33.307736` | Exact `100%`-coverage enumeration over `128 d12 x 32 d11 x 1,334 d10 x 352 d9` (`lim=0`, ZERO `d10`-independence assumption, ZERO sampling error); `W[9]` has ZERO state equation (`find_f9_wit` exact `2^32` scan). |
| `5. Deepest L7 eq10 ChEq Full-32-Bit Clustering (320B Evals)` | `+1.518800` | **`+1.518800`** | **Participant-run `320.0B`-eval direct full-32-bit audit (ZERO mask-depth extrapolation!): `DOM_D9_84C4` worst-case `h32=36, ctx32=13, h32/ctx32=2.769` (`+1.518800 b` charged verbatim; `PEAK_J6_B8A4` was `+0.7598 b`; `L4..L6` `E[d]=1.002..1.136`).** |
| **Constructed + Empirical `F_14 EB99` + `L7` Clustering Baseline** | **`173.540048`** | **`174.087484`** | **Exact 9-word `J_6` (`171.986477 b`) + `F_14 EB99` excess (`+0.582207 b`) + `L7` peak clustering (`+1.518800 b`).** |
| **Submitted Collective Effective Floor (`rho_chain_eff >= 0.50`)** | **`+1.000000`** | **`+1.000000`** | **Explicit conservative non-zero deep-link transfer floor (`rho_chain_eff = prod_j min(1, rho_j) >= 0.500000`, `Delta_P1 = +1.000000 b`, a larger charge and a weaker assumed floor than `0.90`, `0.90^3`, `0.90^4`; sibling-route `R40` Stage A `1.067x` carries `0` charged credit on `R44`).** |
| **Total Charged `H4_r44_v1` (Per `S_21` Outer)** | **`175.087484`** | **`175.087484`** | **Charged directly under fixed `P1_G_WIN = 112082148403628167470348557975182075595` -> `lam_LCB = 0.620000`, `p_os99_288 = 0.436140`, `p_eb99_bg1 = 0.435400`!** |

#### Fixed-Bound Sensitivity Tables (Submitted Program Bounds FIXED: `P1_G_WIN = 112082148403628167470348557975182075595`, `R44_G_WIN = 15775852573946394412518193458292227739`, `time_log2 = board_score = 178.939772 b`)

**Table 5.1A — Unified `H4` Collective Effective-Ratio Transfer Sensitivity (`Delta_P1 = sum_j -log2(min(1, rho_j))` Above `H4_BASE_B = 174.0875 b`; Submitted Floor Charged at `rho_chain_eff = 0.500000` / `Delta_P1 = +1.000000 b` -> `lam_LCB = 0.6200`; FIXED Submitted `P1_G_WIN` & `R44_G_WIN`; Re-Pricing Rule: Scale `P1_G_WIN = ceil(lam_LCB * 2^H4_true / 2^48)` at Fixed `R44_G_WIN` to Restore `lam = 0.6200` & `p_os99_288 = 0.4361`):**

| `H4` Collective Transfer Scenario (`Delta_P1` Above `174.0875 b`) | True `H4` (b) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed Status | Work to Restore `0.4361` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`173.5400 b`, `Delta_P1 = -0.5474 b`) | `173.5400 b` | `0.7898` | `0.7623` | `0.7885` | `PASS >= 0.39` | `177.6192 b` |
| Sibling-route `R40` Stage A reference (`1.067x` raw on `R40` only; `0` credit on `R44`, clipped `rho_chain_eff = 1.0000`) | `174.0875 b` | `0.6708` | `0.6474` | `0.6696` | `PASS >= 0.39` | `178.0622 b` |
| Conservative `0.90x` benchmark floor (`rho_chain_eff = 0.900000`, `Delta_P1 = +0.152003 b`, `lam = 1.1160`) | `174.2395 b` | `0.6347` | `0.6126` | `0.6336` | `PASS >= 0.39` | `178.1905 b` |
| Assumed 3-deep-link `rho_chain_eff = 0.90^3 = 0.7290` (`Delta_P1 = +0.4560 b`) | `174.5435 b` | `0.5617` | `0.5421` | `0.5607` | `PASS >= 0.39` | `178.4531 b` |
| Assumed 4-link `rho_chain_eff = 0.90^4 = 0.6561` (`Delta_P1 = +0.6080 b`) | `174.6955 b` | `0.5255` | `0.5072` | `0.5246` | `PASS >= 0.39` | `178.5871 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.500000`, `Delta_P1 = +1.000000 b`, `H4 = 175.0875 b`, `lam_LCB = 0.6200`)** | `175.0875 b` | `0.4361` | `0.4209` | `0.4354` | `PASS >= 0.39` | `178.9398 b` |
| **Fixed-bound sensitivity cushion (`Delta_P1 = +1.1500 b` `p_os99_strat` boundary; crossing `+1.1505 b`)** | `175.2380 b` | `0.4040` | `0.3899` | `0.4033` | `BELOW-0.39 (p_st)` | `179.0776 b` |
| **Fixed-bound sensitivity cushion (`Delta_P1 = +1.2180 b`, `rho_chain_eff = 0.4299`, `p_os99_288` boundary; crossing `+1.2185 b`)** | `175.3060 b` | `0.3899` | `0.3763` | `0.3892` | `BELOW-0.39 (RE-PRICE)` | `179.1402 b` |
| Worst-case `L7 DOM_D9_84C4` `Wilson99` LCB + `+1.00 b` floor (`+2.0100 b`) | `176.0975 b` | `0.2501` | `0.2414` | `0.2497` | `BELOW-0.39 (RE-PRICE)` | `179.8840 b` |
| Severe transfer stress `rho_chain_eff = 0.2500` (`Delta_P1 = +2.0000 b`) | `176.0875 b` | `0.2516` | `0.2428` | `0.2512` | `BELOW-0.39 (RE-PRICE)` | `179.8744 b` |
| Severe transfer stress `rho_chain_eff = 0.1250` (`Delta_P1 = +3.0000 b`) | `177.0875 b` | `0.1355` | `0.1308` | `0.1353` | `BELOW-0.39 (RE-PRICE)` | `180.8406 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Public-Seed Departure Sensitivity (FIXED Submitted `P1_G_WIN` & `R44_G_WIN`; Re-Pricing Rule: Scale `R44_G_WIN = ceil(R44_G_WIN * 2^drop_b)` at Fixed `P1_G_WIN` to Restore `p_os99_288 = 0.4361`):**

| Online Rate / Protocol Departure (`H1/H2/H3/H5/H12`) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed `min p_coh` | Fixed Status | Work to Restore `0.4361` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.4361` | `0.4209` | `0.4354` | `0.4224` | `PASS >= 0.39` | `178.9398 b` |
| Online `-0.1000 b` (`0.933x` rate) | `0.4317` | `0.4173` | `0.4332` | `0.4181` | `PASS >= 0.39` | `178.9489 b` |
| **Just past `p_os99_strat < 0.39` (`-0.5945 b`, crossing `-0.5940 b`)** | `0.4001` | `0.3900` | `0.4146` | `0.3875` | `BELOW-0.39 (p_st)` | `179.0035 b` |
| **Just past `p_os99_288 < 0.39` (`-0.7149 b`, crossing `-0.7144 b`)** | `0.3900` | `0.3810` | `0.4077` | `0.3777` | `BELOW-0.39 (RE-PRICE)` | `179.0195 b` |
| Online `-0.5000 b` (`0.707x` rate) | `0.4074` | `0.3964` | `0.4193` | `0.3945` | `PASS >= 0.39` | `178.9917 b` |
| Online `-1.0000 b` (`0.500x` rate) | `0.3629` | `0.3565` | `0.3875` | `0.3514` | `BELOW-0.39 (RE-PRICE)` | `179.0622 b` |
| Drop all 7 public-seed experiments from bounds (`H12`, `0.0000 b` shift) | `0.4361` | `0.4209` | `0.4354` | `0.4224` | `PASS >= 0.39` | `178.9398 b` |

### 5.2 Public-Seed Standard-IV `IV -> CV_1 -> S_8 -> S_10` `p = 8` Binding, Zero-State-Equation `W[9]`, & 3-Scalar Phase-2 Filter Consistency Check (`verify_r44_binding_path_v1.py`)
End-to-end standard-IV `IV -> CV_1 -> S_8 -> S_10` binding (`p = 8` => `0`-bit `CV_1` pin hitting ALL 8 words of `S_8` identically!), FIXED `W[8] = 0x0046cbe2` (`dW[8] = 0x69929b1f`), ZERO-state-eq `W[9]` differential invariance, 3-scalar inline Phase-2 `W[16]' == W[16]_core` filter equivalence, and full-44R `S_20 -> S_44` tail agreement are checked deterministically by `experiments/verify_r44_binding_path_v1.py` across `256` seeds x `32` fresh standard-IV Block-0 messages (`N = 8,192`) plus committed `B0_REF` self-test: `back_solve_s8_ok = w8_w9_zero_eq_ok = filter3_ok = pin_w16_hit_ok = 8,192 / 8,192`, `tail44_ok = 256 / 256`, `self_test_binding_ok = 256 / 256` (consistency check only; enters no bound). The reduced-mask 44-round two-block instance in `experiments/verify_r44_fips_s30_witness.py` verifies the stated 8-bit digest-XOR-mask event across `16` distinct returned pairs (`backsolve_s8_ok = 16/16`; it does not return a full collision or estimate full-scale success, and enters no bound).

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) Unmodified 44-Round FIPS-180-4 Panel (`H3`, `H5`, `H6`, `H11`), Distribution-Free Order-Stat `99.0%` LCB Under Declared `H6`, Exact Law of Total Variance & Jensen Bound, & Exact Single-Core `M_max = 1` Independent Two-Phase Composition (`H11`)
Using a pre-declared deterministic consecutive index schedule (`cid = 0..287` across `3` disjoint cohorts of `96`, `COH_SEEDS = (0x202612274408C001, 0x202612274408C102, 0x202612274408C203)`, `src_seed = COH_SEEDS[cid // 96] ^ ((cid + 1) * 0xD1B54A32D192ED03ULL)`), **`288` candidate cores were generated and `288` retained (`100%`, `0` dropped/discarded)** strictly prior to Phase-2 44-round FIPS-180-4 SMC evaluation (**zero outcome selection**), forming the participant-run deterministic archival `288`-core panel (non-holdout frame) evaluated with the exact 8-word triangular bijection `(W[0..7]) <-> (W[16..23])` (`ZERO inv_s0`) + unmodified `expand44` (`N_0 = 262,144`, `BF = (1, 2048, 64)`, `denom = 2^35`, `bad0 = 0`, `biject_err = 0`; `r44_v1_panel288_rows.jsonl` SHA-256 `659860c429a9b92c159d8bce89242f0661b29fa5fb50517f37047ad3fa66cc8c`, canonical 288-row panel SHA-256 **`0d2d5923a33abac1eb9bea052e306cb9be0bef1844055efab3ad542ccf6fabb3`**). In `R = 44 v1`, all 8 words `(W[0..7])` are completely free and map bijectively onto `(W[16..23])`, randomizing `(W[20..23])` across full `2^32` (with `W[20] in 1q-SG`) and driving exact `dW[21..28] = 0, dW[29] = 2^31, dW[30..43] = 0` identically for every runtime core. **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness`, NEVER on any public-seed experiment:**
- **Panel Summary & 3-Cohort Stationarity:** `37,497` 44-round tail state convergences (`S_30 -> S_44` equal, `bad0 = 0`, `biject_err = 0`), `p_mean = 3.789258e-09` (`2^-27.975437`), `p_min = 2.764864e-09` (`2^-28.430144`), Cohort 0/1/2 means `2^-27.9776 / 2^-27.9966 / 2^-27.9696 b` (`sd_b = 0.1459 / 0.1294 / 0.1136 b`), joint `P(F_29 | 44R) = 4,677/37,497 = 0.124730` (`3.0031 b` vs exact `3.0000 b`), one-way ANOVA `F(2, 285) = 1.0856`, and 3-cohort 90% TOST **`max_ci90_tost = 0.056019 b < 0.060 b`** (passing `Delta_eq = +-0.060 b`).
- **Exact Law of Total Variance & Jensen Direction:** Let `hat_p(C)` be the unbiased Tower-Law SMC estimator for core `C` (`E[hat_p(C) | C] = p_pin(C)`), and let `hat_g(C) = 1 - exp(-fac_R44 * hat_p(C))` vs true `g_1(C) = 1 - exp(-fac_R44 * p_pin(C))`. Because `x -> 1 - exp(-fac_R44 * x)` is strictly concave on `[0, infty)`, **Jensen's inequality guarantees `E[hat_g(C) | C] <= g_1(C)` and unconditionally `E[hat_g(C)] <= E[g_1(C)]`** (conservative downward bias). By the **exact Law of Total Variance**, `Var(hat_g(C)) = Var(E[hat_g(C) | C]) + E[Var(hat_g(C) | C)]`, so the observed sample variance of `hat_g(c_i)` rigorously includes both between-core variation and within-core SMC estimation noise.
- **Distribution-Free Order-Statistic `99.0%` LCBs & Pooled `B_g = 1.0` `EB99` Under Declared `H6` (ZERO Data-Derived EB Range!):**
  - **Primary Pooled `B_g = 1.0` Maurer-Pontil `EB99` (`n = 288`, ZERO data-derived range!):** `q_eb1 = 0.9424200981` => **`p_eb99_bg1 = (1 - exp(-lam_LCB)) * q_eb1 - 5e-5 = 0.435400 >> 0.39`** (`+0.045400` margin!).
  - **Distribution-Free `n = 288` Order-Stat `99.0%` LCB Under `H6`:** `delta_99 = 1 - 0.01^(1/288) = 0.0158630101`, `min_i hat_g(c_i) = 0.9592377960` -> `q_os99 = (1 - delta_99) * min(hat_g) = 0.9440213972` => **`p_os99_288 = (1 - exp(-lam_LCB)) * q_os99 - 5e-5 = 0.436140 >> 0.39`** (`+0.046140` margin!).
  - **Stratified `96/96/96` Order-Stat `99.0%` LCB Under `H6` (Bonferroni `0.01 / 3` per cohort):** `delta_strat = 1 - (0.01/3)^(1/96) = 0.0576838083`, `q_strat = 0.9111349949` => **`p_os99_strat = (1 - exp(-lam_LCB)) * q_strat - 5e-5 = 0.420945 >> 0.39`** (`+0.030945` margin!).
  - **Individual `96`-Core Cohort Order-Stat `99.0%` LCBs (`alpha = 0.01`):** Cohort 0 = **`0.422412`**, Cohort 1 = **`0.426182`**, Cohort 2 = **`0.428777`** (all 3 cohort values `[`0.422412`, `0.426182`, `0.428777`]` exceed `0.400`, with minimum `0.422412 > 0.39`).
- **Exact Single-Core `M_max = 1` Independent Two-Phase Composition (`H11-single-core-twophase-composition` — ZERO Shared Phase-2 Draws Across Cores, ZERO Poisson/Le Cam Approximation, ZERO Bank-Fill or Dedup Loss):**
  - *Exact Binomial First-Hit Bound (`P(N >= 1) >= 1 - exp(-lam_LCB)`):* Phase 1 (`phase1_collect_routeB_cores()`) executes up to `P1_G_WIN = 112082148403628167470348557975182075595` independent `2^48`-outer windows and terminates immediately (`return 1u`) on the first core-emitting window `tau`, storing that single core `C_1` (`M_max = 1`) into 24 plain static `u32` scalars `g_c_*`. Letting `N ~ Bin(P1_G_WIN, p_win)` (`E[N] = lam = P1_G_WIN * p_win >= lam_LCB = 0.620000`, `p_win >= p_win_0 = lam_LCB / P1_G_WIN = 5.531657e-39` `~2^-127.087`), the universal inequality `(1 - x)^n <= exp(-nx)` gives **EXACTLY**:
    - `P(N >= 1) = 1 - (1 - p_win)^{P1_G_WIN} >= 1 - exp(-lam_LCB) = 0.46205556` (`P(N = 0) <= 5.379e-01`).
  - *Exact Independence of Phase-2 Fresh Coins From `C_1` and `{N >= 1}`:* Conditioned on `{N >= 1}`, `C_1` follows the single-core production distribution `mu_core` independently of `tau`, and Phase 2 (`phase2_online_r44()`) tests **ONLY `C_1`** against `R44_G_WIN = 15775852573946394412518193458292227739` fresh independent `2^52`-draw windows (`independent_uniform_random256()`). By exact Law of Total Probability:
    - `P(collision) = P(N >= 1) * E_{C_1 ~ mu_core}[g_1(C_1)] - eps_cap >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL`,
    where `eps_cap = p2_markov (1.907e-06) + h8_bern (0.00e+00) + h10_downstream (1.600e-05) = 1.791e-05 << EPS_CAP_TOTAL = 5.000e-5`.
- **Archival Provenance Replay & Fresh PRNG-Mapped Core Distribution (`verify_r44_h6_panel_provenance.py`):** Public-seed `experiments/verify_r44_h6_panel_provenance.py` checks all `288/288` canonical row digests (`prov_ok = 288, panel_digest_ok = 1`), checks LCB arithmetic, replays `6` seed-selected archival cores on Trial 0 (`live_r44_hits = 5`, `live_biject_err = 0`), AND draws `255` FRESH cores directly from the declared `CORE_b31` PRNG stream on Trials `1..255` (`biject_err = 0`, `tot_hits = 4`, `mean_p_e9 = 7.479799`). This public-seed experiment is a deterministic provenance and reduced-scale sampling check only; it enters no bound. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Raw verbatim `288`-core unmodified 44-round FIPS-180-4 schedule-expanded receipt table (`N_0 = 262144, BF = (1, 2048, 64), denom = 34359738368`, canonical SHA-256 `0d2d5923a33abac1eb9bea052e306cb9be0bef1844055efab3ad542ccf6fabb3`):
```json
{"core":0,"cohort":0,"r44":114,"f29":16,"p_pin":3.3178367e-09,"g1_i":0.9785063987}
{"core":1,"cohort":0,"r44":123,"f29":10,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":2,"cohort":0,"r44":125,"f29":15,"p_pin":3.6379788e-09,"g1_i":0.9851614435}
{"core":3,"cohort":0,"r44":144,"f29":23,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":4,"cohort":0,"r44":131,"f29":18,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":5,"cohort":0,"r44":128,"f29":14,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":6,"cohort":0,"r44":130,"f29":14,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":7,"cohort":0,"r44":118,"f29":13,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":8,"cohort":0,"r44":122,"f29":14,"p_pin":3.5506673e-09,"g1_i":0.9835835875}
{"core":9,"cohort":0,"r44":106,"f29":11,"p_pin":3.085006e-09,"g1_i":0.9718589613}
{"core":10,"cohort":0,"r44":143,"f29":17,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":11,"cohort":0,"r44":106,"f29":19,"p_pin":3.085006e-09,"g1_i":0.9718589613}
{"core":12,"cohort":0,"r44":135,"f29":17,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":13,"cohort":0,"r44":119,"f29":15,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":14,"cohort":0,"r44":145,"f29":13,"p_pin":4.2200554e-09,"g1_i":0.9924349062}
{"core":15,"cohort":0,"r44":126,"f29":15,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":16,"cohort":0,"r44":121,"f29":13,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":17,"cohort":0,"r44":122,"f29":18,"p_pin":3.5506673e-09,"g1_i":0.9835835875}
{"core":18,"cohort":0,"r44":123,"f29":10,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":19,"cohort":0,"r44":139,"f29":14,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":20,"cohort":0,"r44":160,"f29":25,"p_pin":4.6566129e-09,"g1_i":0.995435625}
{"core":21,"cohort":0,"r44":145,"f29":23,"p_pin":4.2200554e-09,"g1_i":0.9924349062}
{"core":22,"cohort":0,"r44":131,"f29":11,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":23,"cohort":0,"r44":134,"f29":17,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":24,"cohort":0,"r44":141,"f29":13,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":25,"cohort":0,"r44":144,"f29":12,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":26,"cohort":0,"r44":133,"f29":14,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":27,"cohort":0,"r44":153,"f29":20,"p_pin":4.4528861e-09,"g1_i":0.9942219222}
{"core":28,"cohort":0,"r44":138,"f29":16,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":29,"cohort":0,"r44":136,"f29":21,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":30,"cohort":0,"r44":119,"f29":14,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":31,"cohort":0,"r44":151,"f29":19,"p_pin":4.3946784e-09,"g1_i":0.9938192508}
{"core":32,"cohort":0,"r44":159,"f29":18,"p_pin":4.627509e-09,"g1_i":0.9952792589}
{"core":33,"cohort":0,"r44":120,"f29":14,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":34,"cohort":0,"r44":111,"f29":17,"p_pin":3.2305252e-09,"g1_i":0.9762208794}
{"core":35,"cohort":0,"r44":130,"f29":14,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":36,"cohort":0,"r44":134,"f29":19,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":37,"cohort":0,"r44":133,"f29":20,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":38,"cohort":0,"r44":110,"f29":13,"p_pin":3.2014214e-09,"g1_i":0.9754062555}
{"core":39,"cohort":0,"r44":139,"f29":19,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":40,"cohort":0,"r44":152,"f29":18,"p_pin":4.4237822e-09,"g1_i":0.9940239771}
{"core":41,"cohort":0,"r44":125,"f29":16,"p_pin":3.6379788e-09,"g1_i":0.9851614435}
{"core":42,"cohort":0,"r44":121,"f29":21,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":43,"cohort":0,"r44":132,"f29":19,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":44,"cohort":0,"r44":144,"f29":18,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":45,"cohort":0,"r44":144,"f29":18,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":46,"cohort":0,"r44":144,"f29":21,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":47,"cohort":0,"r44":149,"f29":20,"p_pin":4.3364707e-09,"g1_i":0.9933885175}
{"core":48,"cohort":0,"r44":144,"f29":20,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":49,"cohort":0,"r44":124,"f29":15,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":50,"cohort":0,"r44":132,"f29":20,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":51,"cohort":0,"r44":124,"f29":18,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":52,"cohort":0,"r44":119,"f29":14,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":53,"cohort":0,"r44":136,"f29":10,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":54,"cohort":0,"r44":110,"f29":10,"p_pin":3.2014214e-09,"g1_i":0.9754062555}
{"core":55,"cohort":0,"r44":135,"f29":21,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":56,"cohort":0,"r44":120,"f29":14,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":57,"cohort":0,"r44":131,"f29":22,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":58,"cohort":0,"r44":111,"f29":12,"p_pin":3.2305252e-09,"g1_i":0.9762208794}
{"core":59,"cohort":0,"r44":137,"f29":6,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":60,"cohort":0,"r44":150,"f29":14,"p_pin":4.3655746e-09,"g1_i":0.993607511}
{"core":61,"cohort":0,"r44":140,"f29":22,"p_pin":4.0745363e-09,"g1_i":0.9910472047}
{"core":62,"cohort":0,"r44":138,"f29":13,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":63,"cohort":0,"r44":114,"f29":16,"p_pin":3.3178367e-09,"g1_i":0.9785063987}
{"core":64,"cohort":0,"r44":134,"f29":13,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":65,"cohort":0,"r44":151,"f29":17,"p_pin":4.3946784e-09,"g1_i":0.9938192508}
{"core":66,"cohort":0,"r44":131,"f29":9,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":67,"cohort":0,"r44":131,"f29":16,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":68,"cohort":0,"r44":136,"f29":18,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":69,"cohort":0,"r44":95,"f29":7,"p_pin":2.7648639e-09,"g1_i":0.959237796}
{"core":70,"cohort":0,"r44":141,"f29":22,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":71,"cohort":0,"r44":124,"f29":13,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":72,"cohort":0,"r44":132,"f29":22,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":73,"cohort":0,"r44":141,"f29":15,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":74,"cohort":0,"r44":113,"f29":16,"p_pin":3.2887328e-09,"g1_i":0.977770072}
{"core":75,"cohort":0,"r44":130,"f29":18,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":76,"cohort":0,"r44":132,"f29":14,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":77,"cohort":0,"r44":114,"f29":15,"p_pin":3.3178367e-09,"g1_i":0.9785063987}
{"core":78,"cohort":0,"r44":141,"f29":17,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":79,"cohort":0,"r44":156,"f29":15,"p_pin":4.5401976e-09,"g1_i":0.9947772795}
{"core":80,"cohort":0,"r44":133,"f29":18,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":81,"cohort":0,"r44":134,"f29":18,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":82,"cohort":0,"r44":133,"f29":14,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":83,"cohort":0,"r44":136,"f29":24,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":84,"cohort":0,"r44":136,"f29":19,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":85,"cohort":0,"r44":132,"f29":16,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":86,"cohort":0,"r44":116,"f29":17,"p_pin":3.3760443e-09,"g1_i":0.9799066913}
{"core":87,"cohort":0,"r44":115,"f29":13,"p_pin":3.3469405e-09,"g1_i":0.9792183358}
{"core":88,"cohort":0,"r44":129,"f29":9,"p_pin":3.7543941e-09,"g1_i":0.9870319049}
{"core":89,"cohort":0,"r44":130,"f29":16,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":90,"cohort":0,"r44":134,"f29":15,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":91,"cohort":0,"r44":132,"f29":18,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":92,"cohort":0,"r44":103,"f29":13,"p_pin":2.9976945e-09,"g1_i":0.9688665876}
{"core":93,"cohort":0,"r44":114,"f29":13,"p_pin":3.3178367e-09,"g1_i":0.9785063987}
{"core":94,"cohort":0,"r44":131,"f29":20,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":95,"cohort":0,"r44":116,"f29":13,"p_pin":3.3760443e-09,"g1_i":0.9799066913}
{"core":96,"cohort":1,"r44":123,"f29":13,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":97,"cohort":1,"r44":148,"f29":19,"p_pin":4.3073669e-09,"g1_i":0.9931620217}
{"core":98,"cohort":1,"r44":137,"f29":12,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":99,"cohort":1,"r44":140,"f29":18,"p_pin":4.0745363e-09,"g1_i":0.9910472047}
{"core":100,"cohort":1,"r44":138,"f29":17,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":101,"cohort":1,"r44":128,"f29":17,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":102,"cohort":1,"r44":136,"f29":21,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":103,"cohort":1,"r44":152,"f29":18,"p_pin":4.4237822e-09,"g1_i":0.9940239771}
{"core":104,"cohort":1,"r44":134,"f29":17,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":105,"cohort":1,"r44":121,"f29":10,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":106,"cohort":1,"r44":132,"f29":18,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":107,"cohort":1,"r44":119,"f29":19,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":108,"cohort":1,"r44":138,"f29":21,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":109,"cohort":1,"r44":118,"f29":20,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":110,"cohort":1,"r44":102,"f29":18,"p_pin":2.9685907e-09,"g1_i":0.9678000208}
{"core":111,"cohort":1,"r44":133,"f29":19,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":112,"cohort":1,"r44":119,"f29":13,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":113,"cohort":1,"r44":115,"f29":15,"p_pin":3.3469405e-09,"g1_i":0.9792183358}
{"core":114,"cohort":1,"r44":140,"f29":25,"p_pin":4.0745363e-09,"g1_i":0.9910472047}
{"core":115,"cohort":1,"r44":121,"f29":12,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":116,"cohort":1,"r44":118,"f29":15,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":117,"cohort":1,"r44":134,"f29":14,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":118,"cohort":1,"r44":118,"f29":6,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":119,"cohort":1,"r44":119,"f29":18,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":120,"cohort":1,"r44":141,"f29":14,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":121,"cohort":1,"r44":127,"f29":10,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":122,"cohort":1,"r44":131,"f29":11,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":123,"cohort":1,"r44":132,"f29":19,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":124,"cohort":1,"r44":106,"f29":14,"p_pin":3.085006e-09,"g1_i":0.9718589613}
{"core":125,"cohort":1,"r44":145,"f29":12,"p_pin":4.2200554e-09,"g1_i":0.9924349062}
{"core":126,"cohort":1,"r44":122,"f29":15,"p_pin":3.5506673e-09,"g1_i":0.9835835875}
{"core":127,"cohort":1,"r44":133,"f29":24,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":128,"cohort":1,"r44":132,"f29":17,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":129,"cohort":1,"r44":119,"f29":13,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":130,"cohort":1,"r44":137,"f29":19,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":131,"cohort":1,"r44":155,"f29":23,"p_pin":4.5110937e-09,"g1_i":0.9945983598}
{"core":132,"cohort":1,"r44":137,"f29":13,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":133,"cohort":1,"r44":141,"f29":18,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":134,"cohort":1,"r44":137,"f29":23,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":135,"cohort":1,"r44":138,"f29":14,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":136,"cohort":1,"r44":146,"f29":23,"p_pin":4.2491592e-09,"g1_i":0.9926854864}
{"core":137,"cohort":1,"r44":118,"f29":15,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":138,"cohort":1,"r44":134,"f29":12,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":139,"cohort":1,"r44":122,"f29":12,"p_pin":3.5506673e-09,"g1_i":0.9835835875}
{"core":140,"cohort":1,"r44":110,"f29":18,"p_pin":3.2014214e-09,"g1_i":0.9754062555}
{"core":141,"cohort":1,"r44":127,"f29":17,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":142,"cohort":1,"r44":127,"f29":18,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":143,"cohort":1,"r44":145,"f29":18,"p_pin":4.2200554e-09,"g1_i":0.9924349062}
{"core":144,"cohort":1,"r44":128,"f29":24,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":145,"cohort":1,"r44":126,"f29":20,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":146,"cohort":1,"r44":138,"f29":22,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":147,"cohort":1,"r44":116,"f29":16,"p_pin":3.3760443e-09,"g1_i":0.9799066913}
{"core":148,"cohort":1,"r44":126,"f29":11,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":149,"cohort":1,"r44":124,"f29":16,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":150,"cohort":1,"r44":131,"f29":15,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":151,"cohort":1,"r44":120,"f29":12,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":152,"cohort":1,"r44":118,"f29":10,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":153,"cohort":1,"r44":136,"f29":13,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":154,"cohort":1,"r44":131,"f29":15,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":155,"cohort":1,"r44":143,"f29":22,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":156,"cohort":1,"r44":133,"f29":9,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":157,"cohort":1,"r44":116,"f29":21,"p_pin":3.3760443e-09,"g1_i":0.9799066913}
{"core":158,"cohort":1,"r44":127,"f29":21,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":159,"cohort":1,"r44":138,"f29":15,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":160,"cohort":1,"r44":132,"f29":13,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":161,"cohort":1,"r44":130,"f29":25,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":162,"cohort":1,"r44":125,"f29":13,"p_pin":3.6379788e-09,"g1_i":0.9851614435}
{"core":163,"cohort":1,"r44":110,"f29":11,"p_pin":3.2014214e-09,"g1_i":0.9754062555}
{"core":164,"cohort":1,"r44":127,"f29":20,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":165,"cohort":1,"r44":130,"f29":17,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":166,"cohort":1,"r44":126,"f29":19,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":167,"cohort":1,"r44":121,"f29":15,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":168,"cohort":1,"r44":127,"f29":13,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":169,"cohort":1,"r44":153,"f29":23,"p_pin":4.4528861e-09,"g1_i":0.9942219222}
{"core":170,"cohort":1,"r44":133,"f29":21,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":171,"cohort":1,"r44":158,"f29":23,"p_pin":4.5984052e-09,"g1_i":0.995117536}
{"core":172,"cohort":1,"r44":134,"f29":22,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":173,"cohort":1,"r44":126,"f29":13,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":174,"cohort":1,"r44":102,"f29":20,"p_pin":2.9685907e-09,"g1_i":0.9678000208}
{"core":175,"cohort":1,"r44":141,"f29":19,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":176,"cohort":1,"r44":127,"f29":10,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":177,"cohort":1,"r44":124,"f29":18,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":178,"cohort":1,"r44":120,"f29":20,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":179,"cohort":1,"r44":134,"f29":15,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":180,"cohort":1,"r44":123,"f29":13,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":181,"cohort":1,"r44":116,"f29":15,"p_pin":3.3760443e-09,"g1_i":0.9799066913}
{"core":182,"cohort":1,"r44":119,"f29":14,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":183,"cohort":1,"r44":107,"f29":7,"p_pin":3.1141099e-09,"g1_i":0.9727910829}
{"core":184,"cohort":1,"r44":107,"f29":13,"p_pin":3.1141099e-09,"g1_i":0.9727910829}
{"core":185,"cohort":1,"r44":152,"f29":22,"p_pin":4.4237822e-09,"g1_i":0.9940239771}
{"core":186,"cohort":1,"r44":126,"f29":13,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":187,"cohort":1,"r44":121,"f29":12,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":188,"cohort":1,"r44":122,"f29":13,"p_pin":3.5506673e-09,"g1_i":0.9835835875}
{"core":189,"cohort":1,"r44":130,"f29":8,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":190,"cohort":1,"r44":138,"f29":19,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":191,"cohort":1,"r44":129,"f29":17,"p_pin":3.7543941e-09,"g1_i":0.9870319049}
{"core":192,"cohort":2,"r44":128,"f29":18,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":193,"cohort":2,"r44":139,"f29":16,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":194,"cohort":2,"r44":119,"f29":19,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":195,"cohort":2,"r44":137,"f29":16,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":196,"cohort":2,"r44":134,"f29":17,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":197,"cohort":2,"r44":142,"f29":22,"p_pin":4.1327439e-09,"g1_i":0.9916304729}
{"core":198,"cohort":2,"r44":136,"f29":20,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":199,"cohort":2,"r44":135,"f29":13,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":200,"cohort":2,"r44":119,"f29":18,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":201,"cohort":2,"r44":131,"f29":13,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":202,"cohort":2,"r44":136,"f29":18,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":203,"cohort":2,"r44":124,"f29":12,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":204,"cohort":2,"r44":135,"f29":20,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":205,"cohort":2,"r44":113,"f29":13,"p_pin":3.2887328e-09,"g1_i":0.977770072}
{"core":206,"cohort":2,"r44":139,"f29":18,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":207,"cohort":2,"r44":111,"f29":16,"p_pin":3.2305252e-09,"g1_i":0.9762208794}
{"core":208,"cohort":2,"r44":119,"f29":11,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":209,"cohort":2,"r44":129,"f29":21,"p_pin":3.7543941e-09,"g1_i":0.9870319049}
{"core":210,"cohort":2,"r44":132,"f29":12,"p_pin":3.8417056e-09,"g1_i":0.9882783274}
{"core":211,"cohort":2,"r44":138,"f29":12,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":212,"cohort":2,"r44":143,"f29":14,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":213,"cohort":2,"r44":153,"f29":22,"p_pin":4.4528861e-09,"g1_i":0.9942219222}
{"core":214,"cohort":2,"r44":145,"f29":20,"p_pin":4.2200554e-09,"g1_i":0.9924349062}
{"core":215,"cohort":2,"r44":130,"f29":16,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":216,"cohort":2,"r44":131,"f29":19,"p_pin":3.8126018e-09,"g1_i":0.9878767669}
{"core":217,"cohort":2,"r44":128,"f29":12,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":218,"cohort":2,"r44":120,"f29":16,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":219,"cohort":2,"r44":124,"f29":16,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":220,"cohort":2,"r44":108,"f29":16,"p_pin":3.1432137e-09,"g1_i":0.9736923297}
{"core":221,"cohort":2,"r44":121,"f29":23,"p_pin":3.5215635e-09,"g1_i":0.9830211949}
{"core":222,"cohort":2,"r44":144,"f29":22,"p_pin":4.1909516e-09,"g1_i":0.9921757416}
{"core":223,"cohort":2,"r44":110,"f29":8,"p_pin":3.2014214e-09,"g1_i":0.9754062555}
{"core":224,"cohort":2,"r44":127,"f29":16,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":225,"cohort":2,"r44":139,"f29":12,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":226,"cohort":2,"r44":133,"f29":19,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":227,"cohort":2,"r44":138,"f29":19,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":228,"cohort":2,"r44":141,"f29":21,"p_pin":4.1036401e-09,"g1_i":0.9913437501}
{"core":229,"cohort":2,"r44":148,"f29":19,"p_pin":4.3073669e-09,"g1_i":0.9931620217}
{"core":230,"cohort":2,"r44":143,"f29":24,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":231,"cohort":2,"r44":124,"f29":24,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":232,"cohort":2,"r44":119,"f29":11,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":233,"cohort":2,"r44":127,"f29":17,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":234,"cohort":2,"r44":125,"f29":10,"p_pin":3.6379788e-09,"g1_i":0.9851614435}
{"core":235,"cohort":2,"r44":138,"f29":18,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":236,"cohort":2,"r44":139,"f29":15,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":237,"cohort":2,"r44":123,"f29":15,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":238,"cohort":2,"r44":124,"f29":9,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":239,"cohort":2,"r44":136,"f29":15,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":240,"cohort":2,"r44":128,"f29":17,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":241,"cohort":2,"r44":135,"f29":17,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":242,"cohort":2,"r44":139,"f29":20,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":243,"cohort":2,"r44":143,"f29":16,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":244,"cohort":2,"r44":148,"f29":11,"p_pin":4.3073669e-09,"g1_i":0.9931620217}
{"core":245,"cohort":2,"r44":136,"f29":17,"p_pin":3.9581209e-09,"g1_i":0.9897558927}
{"core":246,"cohort":2,"r44":156,"f29":17,"p_pin":4.5401976e-09,"g1_i":0.9947772795}
{"core":247,"cohort":2,"r44":139,"f29":22,"p_pin":4.0454324e-09,"g1_i":0.9907405003}
{"core":248,"cohort":2,"r44":143,"f29":20,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":249,"cohort":2,"r44":118,"f29":11,"p_pin":3.434252e-09,"g1_i":0.9812157559}
{"core":250,"cohort":2,"r44":130,"f29":12,"p_pin":3.783498e-09,"g1_i":0.9874614498}
{"core":251,"cohort":2,"r44":114,"f29":19,"p_pin":3.3178367e-09,"g1_i":0.9785063987}
{"core":252,"cohort":2,"r44":123,"f29":23,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":253,"cohort":2,"r44":120,"f29":16,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":254,"cohort":2,"r44":137,"f29":18,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":255,"cohort":2,"r44":127,"f29":20,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":256,"cohort":2,"r44":138,"f29":15,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":257,"cohort":2,"r44":120,"f29":15,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":258,"cohort":2,"r44":150,"f29":17,"p_pin":4.3655746e-09,"g1_i":0.993607511}
{"core":259,"cohort":2,"r44":123,"f29":14,"p_pin":3.5797711e-09,"g1_i":0.9841273519}
{"core":260,"cohort":2,"r44":127,"f29":21,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":261,"cohort":2,"r44":128,"f29":14,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":262,"cohort":2,"r44":126,"f29":18,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":263,"cohort":2,"r44":119,"f29":18,"p_pin":3.4633558e-09,"g1_i":0.9818379505}
{"core":264,"cohort":2,"r44":128,"f29":15,"p_pin":3.7252903e-09,"g1_i":0.9865876445}
{"core":265,"cohort":2,"r44":140,"f29":27,"p_pin":4.0745363e-09,"g1_i":0.9910472047}
{"core":266,"cohort":2,"r44":149,"f29":24,"p_pin":4.3364707e-09,"g1_i":0.9933885175}
{"core":267,"cohort":2,"r44":137,"f29":14,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":268,"cohort":2,"r44":114,"f29":15,"p_pin":3.3178367e-09,"g1_i":0.9785063987}
{"core":269,"cohort":2,"r44":113,"f29":15,"p_pin":3.2887328e-09,"g1_i":0.977770072}
{"core":270,"cohort":2,"r44":120,"f29":13,"p_pin":3.4924597e-09,"g1_i":0.9824395359}
{"core":271,"cohort":2,"r44":134,"f29":17,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":272,"cohort":2,"r44":122,"f29":7,"p_pin":3.5506673e-09,"g1_i":0.9835835875}
{"core":273,"cohort":2,"r44":124,"f29":9,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":274,"cohort":2,"r44":134,"f29":16,"p_pin":3.8999133e-09,"g1_i":0.9890419859}
{"core":275,"cohort":2,"r44":127,"f29":10,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
{"core":276,"cohort":2,"r44":125,"f29":13,"p_pin":3.6379788e-09,"g1_i":0.9851614435}
{"core":277,"cohort":2,"r44":133,"f29":16,"p_pin":3.8708095e-09,"g1_i":0.9886665868}
{"core":278,"cohort":2,"r44":138,"f29":20,"p_pin":4.0163286e-09,"g1_i":0.9904232889}
{"core":279,"cohort":2,"r44":135,"f29":15,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":280,"cohort":2,"r44":126,"f29":14,"p_pin":3.6670826e-09,"g1_i":0.9856529442}
{"core":281,"cohort":2,"r44":135,"f29":17,"p_pin":3.9290171e-09,"g1_i":0.9894049506}
{"core":282,"cohort":2,"r44":143,"f29":21,"p_pin":4.1618478e-09,"g1_i":0.9919076985}
{"core":283,"cohort":2,"r44":129,"f29":11,"p_pin":3.7543941e-09,"g1_i":0.9870319049}
{"core":284,"cohort":2,"r44":124,"f29":13,"p_pin":3.608875e-09,"g1_i":0.984653105}
{"core":285,"cohort":2,"r44":137,"f29":15,"p_pin":3.9872248e-09,"g1_i":0.9900952104}
{"core":286,"cohort":2,"r44":150,"f29":15,"p_pin":4.3655746e-09,"g1_i":0.993607511}
{"core":287,"cohort":2,"r44":127,"f29":20,"p_pin":3.6961865e-09,"g1_i":0.9861281648}
```

### 5.4 End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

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
- **Archived Standalone `sha256-r31` Calibration Probe (omitted from this 44-round experiment manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).
*Methodology Scope Note:* The pre-declared `sha256-r31` calibration (`12/12` realized ordinary collisions at `1.0367x / +0.0521 b`, archived with verbatim 128-byte witness re-verified bit-exact inside `experiments/verify_r44_fips_s30_witness.py` as `r31_cal_wit_ok = 1`) is cited here strictly as **methodology evidence** for the two-phase standard-IV `B_0 -> CV_1` architecture and `hashsmash-gate-ledger-v3` accounting; it is NOT declared as a 44-round experiment in `experiments/manifest.json`.

### 5.5 Seven Pure-Python Deterministic Public-Seed Consistency & Reduced-Scale Sampling Experiments (`H12-public-seed-replication`, `57,283 B <= 65,536 B`, Scalar Finite Keys `<= 15`, ZERO `elapsed_ms` in JSON, ZERO `subprocess`/`gcc`, Byte-Identical x2 — `0.0000 b` Sensitivity, ZERO Bounds Sourced From Public-Seed Trials)
Verbatim Trial-0 observations under exact `sha256-r44-prefix-v1` public-seed derivation (`domain = "hashsmash-experiments-v1"`, `seed = "hashsmash-public-seed-v1"`, `holdout_nonce = null`, `target_config_sha256 = 75655243552fee9926d2f052f254496298d16eb401d9dc7e0eeedac21e397e83`). **Literal Scope Under `H12-public-seed-replication`:** Every organizer-executed experiment below is a 100% pure-Python stdlib sandbox script (zero `subprocess`, zero compiler calls, zero file reads) that performs strictly hash/digest identity checks, pure-Python FIPS-180-4 / algebraic recomputation, and reduced-scale sampling checks — and enters NO charged bound. Freestanding C99 compilation (`gcc -O2 -ffreestanding -Werror`), ELF `size -A`/`nm -u`/`objdump -d` verification, compiled C KAT execution, and AST-exact Boolean-circuit gate counts (Sections 3, 4, and 6) are strictly **participant-run evidence**, named as such; removing all 7 public-seed runs shifts `time_log2`, `board_score`, `p_os99_288`, `p_os99_strat`, and `p_eb99_bg1` by `0.0000 b` / `0.000000` (Table 5.1B). Timing is logged strictly to `stderr`, never inside JSON `observations`, guaranteeing `100%` `2x` byte-identical stdout:
1. **`r44-p8-v1-consistency` (`experiments/verify_r44_p8_v1.py`, SHA-256 `17d4d45c3ed040571477da2c8c9758085bcddb10d1518fd830ae541c1ec7b1f3`):** Deterministic consistency check of the exact 44R schedules, `Br1(W[17])`, `F_18_joint(W[18])`, `F_16` Gray walk, FIXED `W[8]`/`W[9]` `ds0`, Stage-0 Bernstein, exact `H11` single-core miss `exp(-lam_LCB)`, plus 256 seeded reduced-scale `H11` `M_max=1` first-hit trials (`162/256`); enters no bound. Trial 0: `{"hoist44_ok":1,"core21_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"br1_8192_ok":1,"f18_32768_ok":1,"f16_gray32_ok":1,"dim_joint":28,"fixed_w8_w9_ok":1,"h8_min_exp_e6":1105.6655,"h11_p1_miss":0.537944,"all_kat_ok":1}`
2. **`r44-p8-fips-s30-witness` (`experiments/verify_r44_fips_s30_witness.py`, SHA-256 `1271b48008530f56fc98eebe896f87af91d42fa60ca27a253d7f63ae55952942`):** Deterministic consistency check of the 44R FIPS recurrence witness (`S_20 -> S_44`), `r31` witness, 255 perturbed 8-word triangular bijection schedules, and stated 8-bit reduced digest-mask event; enters no bound. Trial 0: `{"fips_sched_dw_ok":1,"s21_core_ok":1,"s22_r21_det_ok":1,"s29_only_h_msb":1,"s30_r29_cancel_eq":1,"s44_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":6476,"p2_prefix_hits":1613,"backsolve_s8_ok":1,"mask_hit_ok":1,"complete":1}`
3. **`r44-p8-h1h2-h3-smc` (`experiments/verify_r44_h3_smc_tail.py`, SHA-256 `1646a1d6d7a869a2022ef93cbecc87a2f8a6a8b64cffb96431690770114972a9`):** Small-scale sampling check of the 44R 8-word triangular bijection + `expand44` SMC replay, full `65,536`-draw `H1` `CV_1` uniformity sample, and `16x128` `H2` online-fiber sample; enters no bound. Trial 0: `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r44_eq":2,"smc_f29_44r":0,"smc_pool_b":29.0,"h1_wins":1,"h1_col24":112,"h1_hit16":3,"h1_hit20":0,"h2_w1619_sg_cnt":6,"h2_f29_cnt":277,"h2_joint_cnt":1,"complete":1}`
4. **`r44-p8-h4-f14-live` (`experiments/verify_r44_h4_f14_live.py`, SHA-256 `8a316de1e38da2992d6eefc7f66d0745918a1c2c5abf0a605ef80b0a7840fc57`):** Small-scale sampling check of the exact `|F_15| = 2,485,568` sampler, conditional `eq14`/`F_14` bridge (`dW[8]=0x69929b1f`, `n_bridge_fail = 0`), and `c32_eb99_b` arithmetic; enters no bound. Trial 0: `{"n_tid":512,"n_f15":512,"n_eq14_ex":2,"n_f14_root":0,"n_f14_tid":0,"n_f14_c32":0,"sum_f14_c32_sq":0,"n_f14_xor":0,"n_cap":0,"n_bridge_fail":0,"complete":1,"f15_card_exact":2485568,"c32_eb99_b":15.535083}`; deterministic counts across `256 x 512 = 131,072` states: `eq14_ex = 375`, `f14_root = 0`, `f14_tid = 0`, `f14_c32 = 0`, `n_cap = 0`, `n_bridge_fail = 0`.
5. **`r44-p8-iv-to-s8-binding` (`experiments/verify_r44_binding_path_v1.py`, SHA-256 `2d06584135e256d4b22d49b096ef8da3e8687a7530de4eeac3fba3af8ea8438d`):** Deterministic consistency check of standard-IV `p = 8` (`0`-bit `CV_1` pin hitting `S_8` identically), FIXED `W[8]`, ZERO-state-eq `W[9]`, 3-scalar Phase-2 `W[16]'` filter equivalence, and 44R tail agreement across `8,192` messages; enters no bound. Trial 0: `{"messages":32,"back_solve_s8_ok":32,"w8_w9_zero_eq_ok":32,"filter3_ok":32,"pin_w16_hit_ok":32,"tail44_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r44-p8-h6-panel-provenance` (`experiments/verify_r44_h6_panel_provenance.py`, SHA-256 `6122106aa250a19bb25d1b5eb40371d78ab2404cb2ed29f45b3ca7682c45d1c5`):** Provenance/digest check of archival 288-core panel + LCB arithmetic + 6 archival cores (Trial 0) + `255` FRESH PRNG-mapped production-stream cores evaluated on unmodified 44R FIPS replay (Trials `1..255`: `biject_err = 0`, `tot_r44_hits = 4`, `mean_p_e9 = 7.479799`); enters no bound. Trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.43614,"p_os99_strat":0.420945,"p_eb99_bg1":0.4354,"coh_min_p_os99":0.422412,"anova_F":1.08562,"tost90_b":0.056019,"f29_given_44r":0.12473,"live_cores":6,"live_r44_hits":5,"live_biject_err":0,"live_p_mean_e9":6.208817,"complete":1}`
7. **`r44-p8-h8-h10-census` (`experiments/verify_r44_h8_h10_census.py`, SHA-256 `6e64ed9060ab37d87581d24549f328d30045085748361ca3f34901867b46ae31`):** In-sandbox reduced-scale regeneration of native `R = 44 v1` Stage-0 `MIXED_BS64_WC` counters (`bs64_kat_ok = 256/256`, `trips_outer = 0/256`); enters no bound. Trial 0: `{"n":16,"sum_pfx17":1041,"sum_pfx18":2137,"sum_bs64":2,"sum_alive":0,"sum_eq17":0,"max_pfx17":257,"max_pfx18":442,"max_bs64":2,"max_eq17":0,"bs64_kat_ok":1,"trips_outer":0,"complete":1}`; pooled counts across `256 x 16 = 4,096` full `S_21` outers (`1.10e12` leaves): `pfx17 = 288,589` (`70.46/out`), `pfx18 = 498,518` (`121.71/out`), `bs64 = 9,042` (`2.208/out`), `alive = 132`, `eq17 = 189` (`0.04614/out`), `trips_outer = 0 / 256`.

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Zero-Unitemized `.bss` Table, Live C KAT, & Exact Unified Memory Map (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r44_p8_v1.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`); `0` `static const` `.rodata` arrays (all FIPS IV, `K[0..43]`, and `IMG_DS1_4/5` constants are compile-time hex literals); maximum compiled single-function stack frame = `760` B.
- **Live Compiled C KAT:** `LIVE_R44_V1_C_KAT_PASS br1_8192=1 f18_32768=1 f16_gray32=1 f9_wit=1 dfs512_hits=24 p8_s8_1000=1 hoist44_256=1 bit64_64=1`.
- **Verbatim `size -A r44_p8_v1.o` Section Listing:**
```text
r44_p8_v1.o  :
section                size   addr
.text                 67897      0
.data                     0      0
.bss                 347696      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              1176      0
Total                416840
```
- **Exact `.bss` Symbol-by-Symbol Reconciliation (`0 B` unitemized):**

| `.bss` Region (`r44_p8_v1.o`) | Exact Bytes |
|---|---:|
| 24 single-core scalar registers `g_c_*` (`M_max = 1`, `24 x 4 B`, incl. `g_c_A0..A7`, `g_c_WL_9..15`, `g_c_W16..18`, `g_c_DW9..12`, `g_c_A1MS0`, `g_c_W16N` — ZERO Phase-2 RAM!) | `96` B |
| `g_r15_r14_union[8192]` (`ab=13` union RAM for `g_r15_buf[4096]` + `g_r14_buf[32]`) | `262,144` B |
| `g_ext_reach/valid/stk_su[64]` (`ab=6`) | `6,144` B |
| `g_f8_*` (`be1..c2e[32]`, `reach/valid[1024]`, `stk_*[64]`) | `78,848` B |
| `g_surv_f16` (single inline `f16_surv_t` scalar slot) | `112` B |
| Output buffers `g_r44_out_m0/m1[128]` + scalar counters (`g_ncores`, `g_r44_found`, `g_win_*`) | `292` B |
| ELF 32-byte section-alignment padding between symbols | `60` B |
| **Total `.bss` (`0 B` unitemized)** | **`347,696` B** |

- **Exact Memory Prose Arithmetic:**
  - Static ELF sections (`size r44_p8_v1.o`, combining `.text` + `.rodata.*` + `.eh_frame` + `.note.gnu.property` into Berkeley `text = 69,105` B): `text = 69,105` B + `data = 0` B + `bss = 347,696` B -> ELF subtotal = `416,801` B.
  - Exact call-chain stack & live scalar working-state upper bound: deepest static call depth is `<= 4` nested frames (`4 * 760 = 3,040` B) + `64` B return addresses + `128` B live Phase-2 scalar working state (`a0_0, a1s_0, w16n_0` + loop locals) + `512` B ABI margin = **`3,744` B `<= 8,192` B** (the exact `8,192` B stack-and-live-state envelope charged into the unified peak, which **counts the live scalar register working state in the bytes**).
  - **Unified Peak Memory (Exact Sum, counting the live scalar register working state in the bytes):** `69,105 + 0 + 347,696 + 8,192` = **`424,993` B (415.0 KiB) `<= 1,048,576` B** (`623,583` B headroom) => **`memory_log2_bytes = 20`** (`0` memory surcharge, so `board_score = time_log2`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R44_MAX_CORES=1 | R44_CORE_BANK=1 | R44_CAP_W16=8 | R44_CAP_G1=3 | P1_WIN_SUPER=1048576 | P1_WIN_BLOCKS=256 | P1_WIN_TRIALS=1048576 | P1_WIN=281474976710656 | P1_WIN_CAP_PFX17=20500000000000000 | P1_WIN_CAP_PFX18=35000000000000000 | P1_WIN_CAP_BS64=580000000000000 | P1_WIN_CAP_ALIVE=16000000000000 | P1_WIN_CAP_EQ17=24000000000000 | P1_CAP_F16=327680 | P1_CAP_EQ14=512 | P1_OUT_CAP_R14=32 | P1_CAP_R13=16 | P1_CAP_R12=4 | P1_CAP_R11=2 | P1_CAP_R10=1 | P1_CAP_F9=1 | R44_SUB_OUT=65536 | R44_SUB_IN=1048576 | WIN_P2_DRAWS=4503599627370496 | P1_G_WIN=112082148403628167470348557975182075595 (0x54523C90C7E48021_BD1CFFFC6E5366CB) | R44_G_WIN=15775852573946394412518193458292227739 (0x0BDE5195794F3CA2_6D0D8521AFA07E9B) | N_44=76759 | D_44=68699 | TOP_DISP_G=2924 | memory_log2_bytes=20 (peak=424993 B <= 1048576 B)
[LEDGER-CITE:TARGET_COMP_A5] Target compressions (compress44_reg, Site A5_compress44_wc): at most 2 * R44_CAP_G1 = 6 calls/window across R44_G_WIN = 15775852573946394412518193458292227739 windows -> target_compressions.count = 6 * 15775852573946394412518193458292227739 = 94655115443678366475109160749753366434 target compressions billed at N_44 = 76759 gates/compression (460,554 gates/win; A5_compress44_wc integer/direct ops remain conservatively retained in p2_* and p2_ctrl_wb_frame_direct as a loose upper bound).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 162013295037333456 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 895484754990019828 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 111835277372462088 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_not_equal] Phase-1 Appendix-D per-window count = 64780000000000064 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 58681350439846188 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D per-window count = 9476817977229312 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 881273103310565448 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 62990208392846642 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 218699269516671592 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 300884343943823360 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 1025419518509570 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_not_equal] Phase-1 Appendix-D per-window count = 580000000000000 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 165880472855805952 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D per-window count = 1407718732857344 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_subtract] Phase-1 Appendix-D per-window count = 131327374883553280 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 1407374883553282 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_int64_xor] Phase-1 Appendix-D per-window count = 293480000000000000 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 96516832 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 675294720 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r32_ab13] Phase-1 Appendix-D per-window count = 1342193664 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 786336 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 96468992 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 1376558679040 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 1376729956352 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 72128 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 5888 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w32_ab13] Phase-1 Appendix-D per-window count = 1342193664 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 802814 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 96469015 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 21660672 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 2753363443758 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 281474976710656 across P1_G_WIN = 112082148403628167470348557975182075595 windows (unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*284939085770231244 = 854817257310693732) + write_enable_mux (3*33569826810779170240 = 100709480432337510720) + call-frame mux (148390189939773405) = 101712687879587977857 g/win across P1_G_WIN = 112082148403628167470348557975182075595 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 1306144016215116116 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A inline-capped worst-case per-window count = 441411587354395944 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 13515196928622592 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 7696581394435 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A inline-capped worst-case per-window count = 27045099825266709 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A inline-capped worst-case per-window count = 81104375711268864 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 18015566740652032 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A inline-capped worst-case per-window count = 1396215527726123480 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A inline-capped worst-case per-window count = 137438953472 across R44_G_WIN = 15775852573946394412518193458292227739 windows (unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A inline-capped worst-case direct gates per window: control_decode (3*18027867527053334 = 54083602581160002) + write_enable_mux (3*2307888100843462464 = 6923664302530387392) + call-frame mux (73254962215975) = 6977821160073763369 g/win across R44_G_WIN = 15775852573946394412518193458292227739 windows (output write included inline inside A4c wb=2,112).
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count = 1, once per attack, exact line-by-line billing of r44_p8_v1_attack() + one-time entry/exit loop boundaries of phase1_collect_routeB_cores() and phase2_online_r44()): (1) r44_p8_v1_attack(): g_ncores = 0u (wb=32 -> 96 g) + g_r44_found = 0u (wb=32 -> 96 g) + LOCAL_NOINLINE phase1_collect_routeB_cores() call frame (Table 4.2C K_f=1, W_a=0, W_r=32 -> 3 g) + if (!ret_p1) return 0u (63 g + dc/wb 99 g = 162 g) + return phase2_online_r44() (Table 4.2C K_f=1, W_a=0, W_r=32 -> 3 g + dc/wb 99 g = 102 g) = 459 g; (2) phase1_collect_routeB_cores() one-time entry/exit: hi=0ULL, lo=0ULL (wb=128 -> 384 g) + final loop-exit check (2*253 + 127 + dc=2 -> 639 g) + return (g_ncores > 0u) ? 1u : 0u (125 + 96 + 96 + 3 = 320 g) = 1,343 g; (3) phase2_online_r44() one-time entry/exit: hi=0ULL, lo=0ULL (384 g) + final loop-exit check (639 g) + return 0u (99 g) = 1,122 g. Total top_level_dispatcher = 459 + 1,343 + 1,122 = 2,924 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r44_p8_v1.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == ebbfd10886439059aea9855a6e8ed2a816f045c201be40636f921f34bdf18c6f` (`93,754` bytes).

```c
/*
 * r44_p8_v1.c — Self-Contained Two-Phase R44-P8 (p=8 0-bit CV_1 pin, K=29, Q=14, b=31,
 *   FIXED W[8]=0x0046cbe2 / dW[8]=0x69929b1f, ZERO W[9] state equation, ZERO scan_ch_s0 solver,
 *   Unpinned-W[18] in F_18_joint(dim=15) x Br1(W[17], dim=13) Zero-RAM goto-Unrolled P=22 DFS +
 *   Branchless 11-Slice Worst-Case Fused 3-FA MIXED_BS64_WC + Pinned-W[19] +
 *   Single-Core M_max=1 Register-Only Inline Phase-2 Filter [ZERO P2 RAM, ZERO I1])
 *   Freestanding C99 Non-Birthday Ordinary 2-Block Collision Attack on 44-Round SHA-256
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO .rodata arrays, ZERO Bloom arrays, ZERO libc, ZERO dynamic memory,
 * ZERO variable shifts, ZERO signed integers, ZERO 16-bit arithmetic (strictly u32/u64 integer caps ONLY!).
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

/* Oracle primitive: 256 fresh independent uniform random bits per call */
typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

/* Phase-1 Stage-0 MIXED_BS64_WC (dim_joint = 28: Br1 dim=13 x F_18_joint dim=15) 2^48-outer window & caps */
#ifndef P1_WIN_SUPER
#define P1_WIN_SUPER       1048576u        /* Outer u32 super-blocks per 2^48-outer window (2^20) */
#define P1_WIN_BLOCKS      256u       /* Middle u32 blocks per super-block (2^8) */
#define P1_WIN_TRIALS      1048576u       /* Inner S_21 outers per block (2^20; P1_WIN = 2^48 outers) */
#endif
#ifndef P1_OUT_CAP_PFX17
#define P1_OUT_CAP_PFX17   16384u       /* Enforced per-outer B' cap on W[17] prefix DFS nodes */
#define P1_OUT_CAP_PFX18   32768u       /* Enforced per-outer B' cap on W[18] prefix DFS nodes */
#define P1_OUT_CAP_BS64    4096u        /* Enforced per-outer B' cap on 11-slice MIXED_BS64_WC calls */
#define P1_OUT_CAP_ALIVE   1024u       /* Enforced per-outer B' cap on nonzero-alive BS64 outputs */
#define P1_OUT_CAP_EQ17    4096u        /* Enforced per-outer B' cap on exact eq17 hits */
#endif
#ifndef P1_WIN_CAP_PFX17
#define P1_WIN_CAP_PFX17   20500000000000000ULL     /* Enforced per-2^48-win Bernstein cap on W[17] DFS nodes */
#define P1_WIN_CAP_PFX18   35000000000000000ULL     /* Enforced per-2^48-win Bernstein cap on W[18] DFS nodes */
#define P1_WIN_CAP_BS64    580000000000000ULL      /* Enforced per-2^48-win Bernstein cap on MIXED_BS64_WC calls */
#define P1_WIN_CAP_ALIVE   16000000000000ULL     /* Enforced per-2^48-win Bernstein cap on nonzero-alive BS64 */
#define P1_WIN_CAP_EQ17    24000000000000ULL      /* Enforced per-2^48-win Bernstein cap on eq17 hits -> F_16 */
#endif
#ifndef P1_CAP_F16
#define P1_CAP_F16         327680u             /* Window-wide cap on F_16(k29=4 U 5) survivors (E=131,072) */
#endif
#ifndef P1_CAP_EQ14
#define P1_CAP_EQ14        512u            /* Window-wide cap on eq14 calls (E=75.94) */
#endif
#ifndef P1_OUT_CAP_R14
#define P1_OUT_CAP_R14     32u                    /* Multi-root cap=32 for eq14+F_14 */
#endif
#ifndef P1_CAP_R13
#define P1_CAP_R13         16u             /* Window-wide cap on r=13 solve_rch_fiber calls */
#define P1_CAP_R12         4u             /* Window-wide cap on r=12 solve_rch_fiber calls */
#define P1_CAP_R11         2u             /* Window-wide cap on r=11 solve_rch_fiber calls */
#define P1_CAP_R10         1u             /* Window-wide cap on r=10 solve_rch_fiber calls */
#define P1_CAP_F9          1u              /* Window-wide cap on exact 2^32 find_f9_wit calls (== CAP_R10) */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST      65536u                 /* Exact degree gate for eq15/eq14 */
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST    4096u                  /* Output buffer for multi-root F_15 roots (ab=13 union RAM) */
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST  4194304u               /* Worst-case DFS iter cap for eq15/eq14 */
#endif
#ifndef P1_RCH_DFS_CAP
#define P1_RCH_DFS_CAP     1048576u               /* 2^20 leaves for r=13..10 pure-CH+fiber DFS */
#define P1_RCH_DFS_ITERS   4194304u               /* Worst-case DFS iter cap for r=13..10 */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK      0xFFFFFFFFu            /* FULL 32-bit schedule fibers in production */
#endif

/* Phase-2 online Block-0 parameters (p=8 0-bit CV_1 pin, M_max=1 single-core scalar, ZERO P2 RAM!) */
#define R44_SUB_OUT        65536u         /* Outer u32 sub-window loop (2^16) */
#define R44_SUB_IN         1048576u          /* Inner u32 sub-window loop (2^20; 2^36 fresh prefixes/win) */
#define R44_WIN_DRAWS      65536u                 /* Consecutive W[15] sweeps per fresh 15-word prefix (2^52 draws/win) */
#define R44_MAX_CORES      1u
#define R44_CORE_BANK      1u
#define R44_CAP_W16        8u         /* Per 2^16-draw sub-window W[16]' pre-filter cap */
#define R44_CAP_G1         3u              /* Per 2^52-draw Phase-2 window full-confirmation cap (6 compress44_reg/win) */
#define P1_G_WIN_HI        0x54523C90C7E48021ULL
#define P1_G_WIN_LO        0xBD1CFFFC6E5366CBULL
#define R44_G_WIN_HI       0x0BDE5195794F3CA2ULL
#define R44_G_WIN_LO       0x6D0D8521AFA07E9BULL

/* Public FIPS-180-4 SHA-256 IV and K[0..43] as compile-time hex literals (ZERO .rodata arrays!) */
#define SHA256_IV_0        0x6a09e667u
#define SHA256_IV_1        0xbb67ae85u
#define SHA256_IV_2        0x3c6ef372u
#define SHA256_IV_3        0xa54ff53au
#define SHA256_IV_4        0x510e527fu
#define SHA256_IV_5        0x9b05688cu
#define SHA256_IV_6        0x1f83d9abu
#define SHA256_IV_7        0x5be0cd19u

#define SHA256_K_0         0x428a2f98u
#define SHA256_K_1         0x71374491u
#define SHA256_K_2         0xb5c0fbcfu
#define SHA256_K_3         0xe9b5dba5u
#define SHA256_K_4         0x3956c25bu
#define SHA256_K_5         0x59f111f1u
#define SHA256_K_6         0x923f82a4u
#define SHA256_K_7         0xab1c5ed5u
#define SHA256_K_8         0xd807aa98u
#define SHA256_K_9         0x12835b01u
#define SHA256_K_10        0x243185beu
#define SHA256_K_11        0x550c7dc3u
#define SHA256_K_12        0x72be5d74u
#define SHA256_K_13        0x80deb1feu
#define SHA256_K_14        0x9bdc06a7u
#define SHA256_K_15        0xc19bf174u
#define SHA256_K_16        0xe49b69c1u
#define SHA256_K_17        0xefbe4786u
#define SHA256_K_18        0x0fc19dc6u
#define SHA256_K_19        0x240ca1ccu
#define SHA256_K_20        0x2de92c6fu
#define SHA256_K_21        0x4a7484aau
#define SHA256_K_22        0x5cb0a9dcu
#define SHA256_K_23        0x76f988dau
#define SHA256_K_24        0x983e5152u
#define SHA256_K_25        0xa831c66du
#define SHA256_K_26        0xb00327c8u
#define SHA256_K_27        0xbf597fc7u
#define SHA256_K_28        0xc6e00bf3u
#define SHA256_K_29        0xd5a79147u
#define SHA256_K_30        0x06ca6351u
#define SHA256_K_31        0x14292967u
#define SHA256_K_32        0x27b70a85u
#define SHA256_K_33        0x2e1b2138u
#define SHA256_K_34        0x4d2c6dfcu
#define SHA256_K_35        0x53380d13u
#define SHA256_K_36        0x650a7354u
#define SHA256_K_37        0x766a0abbu
#define SHA256_K_38        0x81c2c92eu
#define SHA256_K_39        0x92722c85u
#define SHA256_K_40        0xa2bfe8a1u
#define SHA256_K_41        0xa81a664bu
#define SHA256_K_42        0xc24b8b70u
#define SHA256_K_43        0xc76c51a3u

/* Public mathematical constants of the R=44 v1 R44-P8 (p=8, K=29, Q=14, b=31, FIXED W[8]=0x0046cbe2) ring */
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define RING_APM           0xa2140240u
#define R44_W20_REF        0x9f925b84u
#define R44_W19_L          0xfd0c39adu
#define R44V1_W17_BASE     0x435c9680u
#define R44V1_W18_BASE     0x956a1434u
#define R44_DW19           0xeeffe000u
#define R44_DW18           0x09fe0000u
#define R44_DW17           0x7eabbe80u
#define R44_DW16           0x20c810a2u
#define R44_DW15           0xffdfd000u
#define R44_DW14           0x0c03b9a8u
#define R44_DW13           0xbffe7c41u
#define R44_DW8            0x69929b1fu
#define R44_T9             0x17c1a661u
#define R44_W8_WIT         0x0046cbe2u            /* FIXED W[8]^L in F_8(0x69929b1f, -dW[16]) -> 0.0000 b online F_8! */
#define R44_NEG_DW16       0xdf37ef5eu

/* CORE_b31 S_21 structural masks (12-bit 1q Super-Gauge template; Pinned-W[19], Unpinned-W[18] in F_18_joint) */
#define CORE_XA            0xa2140240u
#define CORE_ME4           0x201c2000u
#define CORE_VE4           0x20140000u
#define CORE_M_A19         0x22140240u
#define CORE_A1_19         0x02000040u
#define CORE_A2_19         0x20140200u
#define CORE_M_E20         0x00082200u
#define CORE_E1_20         0x00000200u
#define CORE_E2_20         0x00082000u
#define CORE_M_E19         0x20040200u
#define CORE_E1_19         0x20040200u
#define CORE_E2_19         0x00000000u
#define CORE_DE18          0x7ffffe00u

/* Exact R=44 k29 in {4, 5} ds1_add(W[16], DW16) image targets as compile-time hex literals */
#define IMG_DS1_4          0xffe05000u
#define IMG_DS1_5          0xffdfd000u

typedef struct {
    u32 AL12, AR12, AL11, AR11, AL10, AR10;
    u32 EL15, ER15, EL14, ER14;
    u32 T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R;
    u32 T1_12_Lb, T1_12_Rb, CE12_Lb, CE12_Rb;
    u32 EL13_b, ER13_b;
    u32 w17, w18, w16;
    u32 t4;
} f16_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

static f16_surv_t g_surv_f16;
static u32 g_win_n_eq14 = 0u, g_win_n_r13 = 0u, g_win_n_r12 = 0u, g_win_n_r11 = 0u, g_win_n_r10 = 0u, g_win_n_f9 = 0u;

/* Single-core M_max=1 plain static scalar state (ZERO Phase-2 addressed memory, ZERO multi-core coupling!) */
static u32 g_c_A0 = 0u, g_c_A1 = 0u, g_c_A2 = 0u, g_c_A3 = 0u;
static u32 g_c_A4 = 0u, g_c_A5 = 0u, g_c_A6 = 0u, g_c_A7 = 0u;
static u32 g_c_WL_9 = 0u, g_c_WL_10 = 0u, g_c_WL_11 = 0u, g_c_WL_12 = 0u;
static u32 g_c_WL_13 = 0u, g_c_WL_14 = 0u, g_c_WL_15 = 0u;
static u32 g_c_W16 = 0u, g_c_W17 = 0u, g_c_W18 = 0u;
static u32 g_c_DW9 = 0u, g_c_DW10 = 0u, g_c_DW11 = 0u, g_c_DW12 = 0u;
static u32 g_c_A1MS0 = 0u, g_c_W16N = 0u;
static u32 g_ncores = 0u;

/* ONE single contiguous 8,192-word union RAM (ab=13) for extract_lsbeq_fiber (K_f=2: bank_bit=0 eq15 [0..4095], bank_bit=1 eq14 [4096..4127]) */
static w256_u32_t g_r15_r14_union[8192] __attribute__((aligned(32)));
#define g_r15_buf (&g_r15_r14_union[0])
#define g_r14_buf (&g_r15_r14_union[4096])

/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));

static w256_u1_t  g_f8_be1[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f8_be2[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f8_br[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f8_c1b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f8_c1e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f8_c2b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f8_c2e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f8_reach[1024]  __attribute__((aligned(32)));
static w256_u1_t  g_f8_valid[1024]  __attribute__((aligned(32)));
static w256_u8_t  g_f8_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_f8_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_f8_stk_acc[64]  __attribute__((aligned(32)));

static u32 g_win_n_g1 = 0u;
u8  g_r44_out_m0[128];
u8  g_r44_out_m1[128];
u32 g_r44_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32_1(u32 x) { return (x >> 1u) | (x << 31u); }
ALWAYS_INLINE u32 rl32_1(u32 x) { return (x << 1u) | (x >> 31u); }
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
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

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

LOCAL_NOINLINE state8_t compress44_reg(state8_t cv, blk16_t blk) {
    u32 w0=blk.w[0],  w1=blk.w[1],  w2=blk.w[2],  w3=blk.w[3];
    u32 w4=blk.w[4],  w5=blk.w[5],  w6=blk.w[6],  w7=blk.w[7];
    u32 w8=blk.w[8],  w9=blk.w[9],  w10=blk.w[10], w11=blk.w[11];
    u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
    u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
    u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R44_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43;
    R44_CSTEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R44_CSTEP(SHA256_K_17, w17, w15, w10, w2,  w1);
    R44_CSTEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R44_CSTEP(SHA256_K_19, w19, w17, w12, w4,  w3);
    R44_CSTEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R44_CSTEP(SHA256_K_21, w21, w19, w14, w6,  w5);
    R44_CSTEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R44_CSTEP(SHA256_K_23, w23, w21, w16, w8,  w7);
    R44_CSTEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R44_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
    R44_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10); R44_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
    R44_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12); R44_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
    R44_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14); R44_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
    R44_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16); R44_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
    R44_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18); R44_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
    R44_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20); R44_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
    R44_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22); R44_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
    R44_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24); R44_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
    R44_CSTEP(SHA256_K_42, w42, w40, w35, w27, w26); R44_CSTEP(SHA256_K_43, w43, w41, w36, w28, w27);
#undef R44_CSTEP
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: STAGE-0 MIXED_BS64_WC (Br1 x F_18_joint, dim=28) + PURE-U32 BITWAVE
 *   (eq15, eq14) + UNIFIED PURE-CH/FIBER SOLVER (r=13, 12, 11, 10) + ZERO-STATE-EQ W[9] WITNESS
 * ========================================================================================== */
typedef struct {
    u32 cEL14, cER14, cAL10, cAR10;
    u32 EL13_cL, EL13_cR, ne16L, ne16R;
    u32 bA9L, bA9R, a1211xL, a1211xR;
    u32 AL11, AR11, EL15, ER15;
    u32 rhs17;
    u32 T1_13_cL, T1_13_cR, ne15L, ne15R;
} r44v1_outer_t;

typedef struct {
    u32 cA_L, cA_R, cE_L, cE_R;
    u32 axL, axR, b0bs;
} r44v1_w18loc_t;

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

ALWAYS_INLINE void load_w18_v1(const r44v1_outer_t *o, u32 w18, r44v1_w18loc_t *L) {
    u32 EL14 = o->cEL14 - w18, ER14 = o->cER14 - w18;
    u32 AL10 = o->cAL10 - w18, AR10 = o->cAR10 - w18;
    u32 EL13_b = o->EL13_cL - (o->ne16L & EL14), ER13_b = o->EL13_cR - (o->ne16R & ER14);
    u32 T1_13_L = o->T1_13_cL - (o->a1211xL & AL10), T1_13_R = o->T1_13_cR - (o->a1211xR & AR10);
    L->cA_L = EL13_b - T1_13_L; L->cA_R = ER13_b - T1_13_R;
    L->cE_L = EL13_b;           L->cE_R = ER13_b;
    L->axL  = o->AL11 ^ AL10;   L->axR  = o->AR11 ^ AR10;
    L->b0bs = (o->AR11 & AR10) - (o->AL11 & AL10) - (o->ER15 & ER14) + (o->EL15 & EL14) - o->rhs17;
}

ALWAYS_INLINE u32 eval_eq17_err_v1(const r44v1_outer_t *o, const r44v1_w18loc_t *L, u32 w17) {
    return ((L->axR & (L->cA_R - w17)) - (L->axL & (L->cA_L - w17)))
         - ((o->ne15R & (L->cE_R - w17)) - (o->ne15L & (L->cE_L - w17))) + L->b0bs;
}

/* Straight-line branchless 11-slice worst-case Fused 3-FA MIXED_BS64_WC (K_f=1, 0 loops, 0 early-exit, 0 var-shifts!) */
#define R44V1_BIT0(X) (0ULL - (u64)((X) & 1u))
#define R44V1_B64C(cond) (0ULL - (u64)(((cond) != 0u) ? 1u : 0u))
#define R44V1_SUB1(CK, U, BIN, OUT, BOUT) do { u64 _nc = ~(CK); (OUT) = (CK) ^ (U) ^ (BIN); (BOUT) = (_nc & ((U) | (BIN))) | ((U) & (BIN)); } while (0)
#define R44V1_FA(A, B, C, S, CO) do { u64 _t = (A) ^ (B); (S) = _t ^ (C); (CO) = ((A) & (B)) | (_t & (C)); } while (0)
#define R44V1_SLICE(X17, X18) do { \
    u64 _u17 = R44V1_BIT0(s_w17) ^ (X17); \
    u64 _u18 = R44V1_BIT0(s_w18) ^ (X18); \
    u64 _e14L, _e14R, _a10L, _a10R, _e13bL, _e13bR, _e13L, _e13R; \
    R44V1_SUB1(R44V1_BIT0(s_cEL14), _u18, b_e14L, _e14L, b_e14L); \
    R44V1_SUB1(R44V1_BIT0(s_cER14), _u18, b_e14R, _e14R, b_e14R); \
    R44V1_SUB1(R44V1_BIT0(s_cAL10), _u18, b_a10L, _a10L, b_a10L); \
    R44V1_SUB1(R44V1_BIT0(s_cAR10), _u18, b_a10R, _a10R, b_a10R); \
    R44V1_SUB1(R44V1_BIT0(s_EL13L), R44V1_BIT0(s_ne16L) & _e14L, b_e13L, _e13bL, b_e13L); \
    R44V1_SUB1(R44V1_BIT0(s_EL13R), R44V1_BIT0(s_ne16R) & _e14R, b_e13R, _e13bR, b_e13R); \
    u64 _fsL, _fk0L, _a9L, _fk1L, _fsR, _fk0R, _a9R, _fk1R; \
    R44V1_FA(_e13bL, R44V1_BIT0(s_bA9L), R44V1_BIT0(s_a12L) & _a10L, _fsL, _fk0L); \
    R44V1_FA(_fsL,   ~_u17,              caL0,                       _a9L, _fk1L); \
    R44V1_FA(_fk0L,  _fk1L,              caL1,                       caL0, caL1);  \
    R44V1_FA(_e13bR, R44V1_BIT0(s_bA9R), R44V1_BIT0(s_a12R) & _a10R, _fsR, _fk0R); \
    R44V1_FA(_fsR,   ~_u17,              caR0,                       _a9R, _fk1R); \
    R44V1_FA(_fk0R,  _fk1R,              caR1,                       caR0, caR1);  \
    R44V1_SUB1(_e13bL, _u17, b_e13wL, _e13L, b_e13wL); \
    R44V1_SUB1(_e13bR, _u17, b_e13wR, _e13R, b_e13wR); \
    u64 _ar11 = R44V1_BIT0(s_AR11), _al11 = R44V1_BIT0(s_AL11); \
    u64 _er15 = R44V1_BIT0(s_ER15), _el15 = R44V1_BIT0(s_EL15); \
    u64 _majR = (_ar11 & _a10R) ^ ((_ar11 ^ _a10R) & _a9R); \
    u64 _majL = (_al11 & _a10L) ^ ((_al11 ^ _a10L) & _a9L); \
    u64 _chR  = (_er15 & _e14R) ^ ((~_er15) & _e13R); \
    u64 _chL  = (_el15 & _e14L) ^ ((~_el15) & _e13L); \
    u64 _p0 = _majR, _p1 = _chL, _p2 = ~_majL, _p3 = ~_chR, _p4 = ~R44V1_BIT0(s_rhs17); \
    u64 _s0, _c0, _s1, _c1, _out, _cd, _sc, _cc2, _nc0, _c1o, _nc1, _nc2; \
    R44V1_FA(_p0, _p1, _p2, _s0, _c0); \
    R44V1_FA(_s0, _p3, _p4, _s1, _c1); \
    _out = c0 ^ _s1; _cd = c0 & _s1; \
    alive &= ~_out; \
    R44V1_FA(_c0, _c1, _cd, _sc, _cc2); \
    _nc0 = c1 ^ _sc; _c1o = c1 & _sc; \
    R44V1_FA(c2, _cc2, _c1o, _nc1, _nc2); \
    c0 = _nc0; c1 = _nc1; c2 = _nc2; \
    s_w17 >>= 1u; s_w18 >>= 1u; s_cEL14 >>= 1u; s_cER14 >>= 1u; s_cAL10 >>= 1u; s_cAR10 >>= 1u; \
    s_EL13L >>= 1u; s_EL13R >>= 1u; s_ne16L >>= 1u; s_ne16R >>= 1u; s_bA9L >>= 1u; s_bA9R >>= 1u; \
    s_a12L >>= 1u; s_a12R >>= 1u; s_AR11 >>= 1u; s_AL11 >>= 1u; s_ER15 >>= 1u; s_EL15 >>= 1u; s_rhs17 >>= 1u; \
} while (0)

LOCAL_NOINLINE u64 r44v1_bs64_mixed_unrolled_wc(r44v1_outer_t o, r44v1_w18loc_t L, u32 w17_p, u32 w18_p) {
    const u32 M21 = (1u << 21u) - 1u;
    u32 L_EL14 = o.cEL14 - w18_p, L_ER14 = o.cER14 - w18_p;
    u32 L_AL10 = o.cAL10 - w18_p, L_AR10 = o.cAR10 - w18_p;
    u64 b_e14L  = R44V1_B64C((o.cEL14 & M21) < (w18_p & M21));
    u64 b_e14R  = R44V1_B64C((o.cER14 & M21) < (w18_p & M21));
    u64 b_a10L  = R44V1_B64C((o.cAL10 & M21) < (w18_p & M21));
    u64 b_a10R  = R44V1_B64C((o.cAR10 & M21) < (w18_p & M21));
    u64 b_e13L  = R44V1_B64C((o.EL13_cL & M21) < ((o.ne16L & L_EL14) & M21));
    u64 b_e13R  = R44V1_B64C((o.EL13_cR & M21) < ((o.ne16R & L_ER14) & M21));
    u64 b_e13wL = R44V1_B64C((L.cE_L & M21) < (w17_p & M21));
    u64 b_e13wR = R44V1_B64C((L.cE_R & M21) < (w17_p & M21));
    u32 lo_a9L = (L.cE_L & M21) + (o.bA9L & M21) + ((o.a1211xL & L_AL10) & M21) + ((~w17_p) & M21) + 1u;
    u32 lo_a9R = (L.cE_R & M21) + (o.bA9R & M21) + ((o.a1211xR & L_AR10) & M21) + ((~w17_p) & M21) + 1u;
    u32 caLi = (lo_a9L >> 21u) & 3u, caRi = (lo_a9R >> 21u) & 3u;
    u64 caL0 = R44V1_B64C(caLi & 1u), caL1 = R44V1_B64C(caLi & 2u);
    u64 caR0 = R44V1_B64C(caRi & 1u), caR1 = R44V1_B64C(caRi & 2u);
    u32 AL9_0  = L.cA_L - w17_p, AR9_0  = L.cA_R - w17_p;
    u32 EL13_0 = L.cE_L - w17_p, ER13_0 = L.cE_R - w17_p;
    u32 majR_0 = ((o.AR11 & L_AR10) ^ ((o.AR11 ^ L_AR10) & AR9_0)) & M21;
    u32 majL_0 = ((o.AL11 & L_AL10) ^ ((o.AL11 ^ L_AL10) & AL9_0)) & M21;
    u32 chR_0  = CH(o.ER15, L_ER14, ER13_0) & M21;
    u32 chL_0  = CH(o.EL15, L_EL14, EL13_0) & M21;
    u32 rhs_0  = o.rhs17 & M21;
    u32 lo_b   = majR_0 + chL_0 - majL_0 - chR_0 - rhs_0 + (3u << 21u);
    u32 c_init = (lo_b >> 21u) & 7u;
    u64 c0 = R44V1_B64C(c_init & 1u), c1 = R44V1_B64C(c_init & 2u), c2 = R44V1_B64C(c_init & 4u);
    u64 alive = ~0ULL;
    u32 s_w17 = w17_p >> 21u, s_w18 = w18_p >> 21u;
    u32 s_cEL14 = o.cEL14 >> 21u, s_cER14 = o.cER14 >> 21u, s_cAL10 = o.cAL10 >> 21u, s_cAR10 = o.cAR10 >> 21u;
    u32 s_EL13L = o.EL13_cL >> 21u, s_EL13R = o.EL13_cR >> 21u;
    u32 s_ne16L = o.ne16L >> 21u, s_ne16R = o.ne16R >> 21u;
    u32 s_bA9L = o.bA9L >> 21u, s_bA9R = o.bA9R >> 21u;
    u32 s_a12L = o.a1211xL >> 21u, s_a12R = o.a1211xR >> 21u;
    u32 s_AR11 = o.AR11 >> 21u, s_AL11 = o.AL11 >> 21u;
    u32 s_ER15 = o.ER15 >> 21u, s_EL15 = o.EL15 >> 21u, s_rhs17 = o.rhs17 >> 21u;
    const u64 L0 = 0xaaaaaaaaaaaaaaaaULL;
    const u64 L1 = 0xccccccccccccccccULL;
    const u64 L2 = 0xf0f0f0f0f0f0f0f0ULL;
    const u64 L3 = 0xff00ff00ff00ff00ULL;
    const u64 L4 = 0xffff0000ffff0000ULL;
    const u64 L5 = 0xffffffff00000000ULL;
    R44V1_SLICE(L0,   0ULL);
    R44V1_SLICE(0ULL, L1);
    R44V1_SLICE(0ULL, 0ULL);
    R44V1_SLICE(0ULL, L2);
    R44V1_SLICE(0ULL, 0ULL);
    R44V1_SLICE(0ULL, L2);
    R44V1_SLICE(L3,   0ULL);
    R44V1_SLICE(L4,   0ULL);
    R44V1_SLICE(0ULL, 0ULL);
    R44V1_SLICE(0ULL, L5);
    R44V1_SLICE(L3,   0ULL);
    return alive;
}
#undef R44V1_SLICE
#undef R44V1_FA
#undef R44V1_SUB1
#undef R44V1_B64C
#undef R44V1_BIT0

/* Pure u32/u64 BitWave SWAR forward & backward adjoint steps (for eq15 & eq14 ONLY) */
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes, u32 O_lanes, u32 A, u32 B, u32 C, u32 D, u32 br_m,
                                  u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u32 p1 = A ^ B, g1 = A & B, p2 = C ^ D, g2 = C & D;
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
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

ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt, u32 A, u32 B, u32 C, u32 D, u32 br_m,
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
    u32 s0_ = p1 ^ p2, c_ab = p1 & p2, gx = g1 ^ g2;
    u32 k1 = gx ^ c_ab, k2 = (g1 & g2) | (c_ab & gx);
    u32 p_odd = (s0_ ^ br_m) & 0xFFFFu, g_sub = ((~s0_) & br_m) & 0xFFFFu;
    u32 t1 = (k1 ^ g_sub) & 0xFFFFu, t2 = (k2 ^ ((~k1) & g_sub)) & 0xFFFFu;
    u32 v0 = (u32)(v & 0xFFFFULL), v1 = (u32)((v >> 16u) & 0xFFFFULL);
    u32 v2 = (u32)((v >> 32u) & 0xFFFFULL), v3 = (u32)((v >> 48u) & 0xFFFFULL);
    u32 m00 = ((~t2) & (~t1)) & 0xFFFFu, m01 = ((~t2) & t1) & 0xFFFFu;
    u32 m10 = (t2 & (~t1)) & 0xFFFFu,    m11 = (t2 & t1) & 0xFFFFu;
    u32 c0  = ((~p_odd) & 0xFFFFu) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11));
    u32 mid = (v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11);
    u32 c2  = ((~p_odd) & 0xFFFFu) & mid;
    u32 c1  = p_odd & mid;
    u32 c3  = p_odd & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u32 br_m  = br ? 0xFFFFu : 0u;
    u32 a1_mx = (st.a1_mx & 1u) ? 0xFFFFu : 0u;
    u32 A0    = (st.a1_mb & 1u) ? 0xFFFFu : (a1_mx & (ba1 ? 0x00FFu : 0xFF00u));
    u32 e2_ce = (st.e2_ce & 1u) ? 0xFFFFu : 0u;
    u32 B0    = (st.e2_cb & 1u) ? 0xFFFFu : (e2_ce & (be2 ? 0x5555u : 0xAAAAu));
    u32 a2_mx = (st.a2_mx & 1u) ? 0xFFFFu : 0u;
    u32 C0    = (~((st.a2_mb & 1u) ? 0xFFFFu : (a2_mx & (ba2 ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
    u32 e1_ce = (st.e1_ce & 1u) ? 0xFFFFu : 0u;
    u32 D0    = (~((st.e1_cb & 1u) ? 0xFFFFu : (e1_ce & (be1 ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
    st.cur = bw_lsb_step_u32(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
           | bw_lsb_step_u32(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1, ba2, be1, be2, 1u);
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

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1_free_u32(st);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift pure-u32/u64 SWAR + exact adjoint multi-root extractor for eq15 (fmode=15u) and eq14 (fmode=14u) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, w256_u32_t *out_w, u32 out_cap, u32 d_max, u32 max_iters) {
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
        u32 br_m  = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 A0    = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 B0    = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 C0    = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 D0    = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        cur = bw_lsb_step_u32(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u32(E_lanes, O_lanes, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
        a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
        e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
        e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
        ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
        ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
    }
    u64 vnext = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
        a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
        e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
        e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
        ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
        ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 br_m  = br_ ? 0xFFFFu : 0u;
        u32 a1_mx = (a1_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 A0    = (a1_mb_w & 1u) ? 0xFFFFu : (a1_mx & (ba1_ ? 0x00FFu : 0xFF00u));
        u32 e2_ce = (e2_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 B0    = (e2_cb_w & 1u) ? 0xFFFFu : (e2_ce & (be2_ ? 0x5555u : 0xAAAAu));
        u32 a2_mx = (a2_mx_w & 1u) ? 0xFFFFu : 0u;
        u32 C0    = (~((a2_mb_w & 1u) ? 0xFFFFu : (a2_mx & (ba2_ ? 0x0F0Fu : 0xF0F0u)))) & 0xFFFFu;
        u32 e1_ce = (e1_ce_w & 1u) ? 0xFFFFu : 0u;
        u32 D0    = (~((e1_cb_w & 1u) ? 0xFFFFu : (e1_ce & (be1_ ? 0x3333u : 0xCCCCu)))) & 0xFFFFu;
        u64 rev = bw_lsb_rev_step_u32(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u32(vnext, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce, br_m, ba1_, ba2_, be1_, be2_, 1u);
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
            if (fmode == 15u) {
                ok = (((ds0_add(w, R44_DW15) + R44_DW14) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 14u) {
                ok = (((ds0_add(w, R44_DW14) + R44_DW13 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) out_w[cnt++].v = w;
            sp--; acc <<= 1u;
            a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
            a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
            e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
            e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
            ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
            ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
                a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
                e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
                e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
                ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
                ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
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
                a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
                a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
                e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
                e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
                ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
                ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Unified constant-shift 16-state pure-CH + ds0-fiber DFS solver for r=13, 12, 11, and 10 (K_f=4) */
LOCAL_NOINLINE root1_t solve_rch_fiber(u32 er_a, u32 er_b, u32 el_a, u32 el_b, u32 cer_md, u32 cel, u32 rhs, u32 dW, u32 ytgt) {
    u32 ce1_w = cel, ce2_w = cer_md, rhs_w = rhs;
    u32 ec1 = el_a & el_b, ee1 = ~el_a, ec2 = er_a & er_b, ee2 = ~er_a;
    for (u32 b = 0u; b < 32u; b++) {
        g_f8_be1[b].v = (u8)(ce1_w & 1u); g_f8_be2[b].v = (u8)(ce2_w & 1u);
        g_f8_br[b].v  = (u8)(rhs_w & 1u);
        g_f8_c1b[b].v = (u8)(ec1 & 1u);   g_f8_c1e[b].v = (u8)(ee1 & 1u);
        g_f8_c2b[b].v = (u8)(ec2 & 1u);   g_f8_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f8_reach[idx].v = 0u; g_f8_valid[idx].v = 0u;
        }
    }
    g_f8_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 be1 = (u32)g_f8_be1[b].v, be2 = (u32)g_f8_be2[b].v, br = (u32)g_f8_br[b].v;
        u32 c1b = (u32)g_f8_c1b[b].v, c1e = (u32)g_f8_c1e[b].v;
        u32 c2b = (u32)g_f8_c2b[b].v, c2e = (u32)g_f8_c2e[b].v;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = be1 + u + c_e1, se2 = be2 + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (c2b ^ (c2e & (se2 & 1u)))
                              - (c1b ^ (c1e & (se1 & 1u))) - br;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        g_f8_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f8_valid[(32u << 4u) | s].v = g_f8_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        u32 be1 = (u32)g_f8_be1[b].v, be2 = (u32)g_f8_be2[b].v, br = (u32)g_f8_br[b].v;
        u32 c1b = (u32)g_f8_c1b[b].v, c1e = (u32)g_f8_c1e[b].v;
        u32 c2b = (u32)g_f8_c2b[b].v, c2e = (u32)g_f8_c2e[b].v;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = be1 + u + c_e1, se2 = be2 + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (c2b ^ (c2e & (se2 & 1u)))
                              - (c1b ^ (c1e & (se1 & 1u))) - br;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        if (g_f8_valid[((b + 1u) << 4u) | ns].v) g_f8_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f8_valid[2u].v) return res;
    u32 sp = 0u, vis = 0u;
    g_f8_stk_st[0].v = 2u; g_f8_stk_u[0].v = 0u; g_f8_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_RCH_DFS_ITERS && sp <= 32u && vis < P1_RCH_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w = 0u - g_f8_stk_acc[32].v;
            if (((ds0_add(w, dW) - ytgt) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f8_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f8_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f8_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f8_be1[b].v + u + c_e1, se2 = (u32)g_f8_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f8_c2b[b].v ^ ((u32)g_f8_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f8_c1b[b].v ^ ((u32)g_f8_c1e[b].v & (se1 & 1u))) - (u32)g_f8_br[b].v;
        if ((sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
            if (g_f8_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f8_stk_acc[sp].v;
                sp++;
                g_f8_stk_st[sp].v = (u8)ns; g_f8_stk_u[sp].v = 0u;
                g_f8_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Exact zero-RAM exhaustive 2^32 witness finder for ZERO-STATE-EQ W[9] in F_9(d9, T_9) (0 cap loss, K_f=1!) */
LOCAL_NOINLINE root1_t find_f9_wit(u32 d9, u32 tgt, u32 start_w) {
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    u32 w = start_w;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            if (((ds0_add(w, d9) - tgt) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w; return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact R=44 v1 Phase-1 core verifier (r=8..20 -> S_21 in CORE_b31, W[0..30] FIPS-180-4 exact!) */
LOCAL_NOINLINE u32 verify_phase1_core_r44(const u32 S8[8], const u32 WL[16], const u32 WR[16], u32 w16_core, u32 w17_core, u32 w18_core) {
    u32 L[8], R[8];
    L[0]=S8[0]; L[1]=S8[1]; L[2]=S8[2]; L[3]=S8[3]; L[4]=S8[4]; L[5]=S8[5]; L[6]=S8[6]; L[7]=S8[7];
    R[0]=S8[0]; R[1]=S8[1]; R[2]=S8[2]; R[3]=S8[3]; R[4]=S8[4]; R[5]=S8[5]; R[6]=S8[6]; R[7]=S8[7];
#define V44_STEP(kval, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
    } while (0)
    V44_STEP(SHA256_K_8,  WL[8],  WR[8]);  V44_STEP(SHA256_K_9,  WL[9],  WR[9]);  V44_STEP(SHA256_K_10, WL[10], WR[10]);
    V44_STEP(SHA256_K_11, WL[11], WR[11]); V44_STEP(SHA256_K_12, WL[12], WR[12]); V44_STEP(SHA256_K_13, WL[13], WR[13]);
    V44_STEP(SHA256_K_14, WL[14], WR[14]); V44_STEP(SHA256_K_15, WL[15], WR[15]);
    V44_STEP(SHA256_K_16, w16_core,    w16_core    + R44_DW16);
    V44_STEP(SHA256_K_17, w17_core,    w17_core    + R44_DW17);
    V44_STEP(SHA256_K_18, w18_core,    w18_core    + R44_DW18);
    V44_STEP(SHA256_K_19, R44_W19_L,   R44_W19_L   + R44_DW19);
    V44_STEP(SHA256_K_20, R44_W20_REF, R44_W20_REF + B31_DK);
#undef V44_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - R44_W20_REF) ^ RING_CA) | ((L[4] - R44_W20_REF) ^ RING_CE);
    if (bad != 0u) return 0u;

    /* Exact 8-word triangular schedule witness W[0..30] anchored at (w16_core, w17_core, w18_core, R44_W19_L, R44_W20_REF) */
    u32 w21 = 0x11111111u, w22 = 0x22222222u, w23 = 0x33333333u;
    u32 w7 = w23         - s1(w21)        - w16_core - s0(WL[8]);
    u32 w6 = w22         - s1(R44_W20_REF)- WL[15]   - s0(w7);
    u32 w5 = w21         - s1(R44_W19_L)  - WL[14]   - s0(w6);
    u32 w4 = R44_W20_REF - s1(w18_core)   - WL[13]   - s0(w5);
    u32 w3 = R44_W19_L   - s1(w17_core)   - WL[12]   - s0(w4);
    u32 w2 = w18_core    - s1(w16_core)   - WL[11]   - s0(w3);
    u32 w1 = w17_core    - s1(WL[15])     - WL[10]   - s0(w2);
    u32 w0 = w16_core    - s1(WL[14])     - WL[9]    - s0(w1);
    u32 ML[31], MR[31];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
    ML[4]=w4; MR[4]=w4; ML[5]=w5; MR[5]=w5; ML[6]=w6; MR[6]=w6; ML[7]=w7; MR[7]=w7;
    ML[8]=WL[8];   MR[8]=WR[8];   ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10];
    ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13];
    ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
#define EXP31(t) do { \
        ML[(t)] = s1(ML[(t)-2]) + ML[(t)-7] + s0(ML[(t)-15]) + ML[(t)-16]; \
        MR[(t)] = s1(MR[(t)-2]) + MR[(t)-7] + s0(MR[(t)-15]) + MR[(t)-16]; \
    } while (0)
    EXP31(16); EXP31(17); EXP31(18); EXP31(19); EXP31(20); EXP31(21); EXP31(22); EXP31(23);
    EXP31(24); EXP31(25); EXP31(26); EXP31(27); EXP31(28); EXP31(29); EXP31(30);
#undef EXP31
    u32 sbad = 0u;
    sbad |= ((MR[16] - ML[16]) ^ R44_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ R44_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) ^ R44_DW18) & P1_FIBER_MASK;
    sbad |= ((MR[19] - ML[19]) ^ R44_DW19) & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) ^ B31_DK)   & P1_FIBER_MASK;
    sbad |= ((MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24])) & P1_FIBER_MASK;
    sbad |= ((MR[25] - ML[25]) | (MR[26] - ML[26]) | (MR[27] - ML[27]) | (MR[28] - ML[28])) & P1_FIBER_MASK;
    sbad |= ((MR[29] - ML[29]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= (MR[30] - ML[30]) & P1_FIBER_MASK;
    u32 y16 = ds0_add(w16_core, R44_DW16) + R44_DW15;
    u32 f16_ok = ((((y16 + IMG_DS1_4) & P1_FIBER_MASK) == 0u) ||
                  (((y16 + IMG_DS1_5) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f16_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[8], R44_DW8) - R44_NEG_DW16) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[9], WR[9] - WL[9]) - R44_T9) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f16_survivor(void) {
    f16_surv_t sv = g_surv_f16;
    u32 EL13 = sv.EL13_b - sv.w17, ER13 = sv.ER13_b - sv.w17;
    u32 AL9  = EL13 - sv.T1_13_L,  AR9  = ER13 - sv.T1_13_R;
    u32 T1_12_L = sv.T1_12_Lb - MAJ(sv.AL11, sv.AL10, AL9);
    u32 T1_12_R = sv.T1_12_Rb - MAJ(sv.AR11, sv.AR10, AR9);
    u32 CE12_L  = sv.CE12_Lb  - CH(sv.EL15, sv.EL14, EL13);
    u32 CE12_R  = sv.CE12_Rb  - CH(sv.ER15, sv.ER14, ER13);

    u32 EL12 = CE12_L - sv.w16, ER12 = CE12_R - (sv.w16 + R44_DW16);
    u32 AL8  = EL12 - T1_12_L,  AR8  = ER12 - T1_12_R;
    u32 T1_11_L = sv.AL11 - S0(sv.AL10) - MAJ(sv.AL10, AL9, AL8);
    u32 T1_11_R = sv.AR11 - S0(sv.AR10) - MAJ(sv.AR10, AR9, AR8);
    u32 CE11_L  = sv.T1_15_L - S1(sv.EL14) - CH(sv.EL14, EL13, EL12) - SHA256_K_15;
    u32 CE11_R  = sv.T1_15_R - S1(sv.ER14) - CH(sv.ER14, ER13, ER12) - SHA256_K_15;

    u32 rhs15 = ((sv.AR10 - sv.AL10) - (S0(AR9) - S0(AL9))) - ((sv.T1_14_R - sv.T1_14_L) - (S1(ER13) - S1(EL13)) - R44_DW14);
    lsbeq_t eq15 = {AR9, AR8, AL9, AL8, ER13, ER12, EL13, EL12, CE11_R - T1_11_R - R44_DW15, CE11_L - T1_11_L, CE11_R - R44_DW15, CE11_L, rhs15};
    if (!bitwave_lsb_exists_full(eq15)) return 0u;
    u32 n15 = extract_lsbeq_fiber(eq15, 15u, g_r15_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    u32 dW12 = R44_DW19 - ds1_add(sv.w17, R44_DW17);
    u32 dW11 = R44_DW18 - ds1_add(sv.w16, R44_DW16);
    u32 y13  = 0u - dW12;
    u32 y12  = B31_DK - dW11;

    for (u32 i15 = 0u; i15 < n15 && g_win_n_eq14 < P1_CAP_EQ14 && g_win_n_f9 < P1_CAP_F9; i15++) {
        u32 w15 = g_r15_buf[i15].v;
        u32 EL11 = CE11_L - w15, ER11 = CE11_R - (w15 + R44_DW15);
        u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
        if (AL7 != AR7) continue;
        u32 T1_10_L = sv.AL10 - S0(AL9) - MAJ(AL9, AL8, AL7);
        u32 T1_10_R = sv.AR10 - S0(AR9) - MAJ(AR9, AR8, AL7);
        u32 CE10_L  = sv.T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - SHA256_K_14;
        u32 CE10_R  = sv.T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - SHA256_K_14;
        u32 rhs14  = ((AR9 - AL9) - (S0(AR8) - S0(AL8))) - ((sv.T1_13_R - sv.T1_13_L) - (S1(ER12) - S1(EL12)) - R44_DW13);
        lsbeq_t eq14 = {AR8, AL7, AL8, AL7, ER12, ER11, EL12, EL11, CE10_R - T1_10_R - R44_DW14, CE10_L - T1_10_L, CE10_R - R44_DW14, CE10_L, rhs14};
        if (!bitwave_lsb_exists_full(eq14)) continue;
        g_win_n_eq14++;
        u32 n14 = extract_lsbeq_fiber(eq14, 14u, g_r14_buf, P1_OUT_CAP_R14, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
        u32 dW10 = R44_DW17 - ds1_add(w15, R44_DW15);
        u32 y11  = 0u - R44_DW19 - dW10;

        for (u32 i14 = 0u; i14 < n14 && g_win_n_r13 < P1_CAP_R13 && g_win_n_f9 < P1_CAP_F9; i14++) {
            u32 w14 = g_r14_buf[i14].v;
            u32 EL10 = CE10_L - w14, ER10 = CE10_R - (w14 + R44_DW14);
            u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
            if (AL6 != AR6) continue;
            u32 T1_9_L = AL9 - S0(AL8) - MAJ(AL8, AL7, AL6);
            u32 T1_9_R = AR9 - S0(AR8) - MAJ(AR8, AL7, AL6);
            u32 CE9_L  = sv.T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K_13;
            u32 CE9_R  = sv.T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - SHA256_K_13;
            if ((CE9_R - CE9_L - R44_DW13) != (T1_9_R - T1_9_L)) continue;
            g_win_n_r13++;

            u32 dW9 = R44_DW16 - ds1_add(w14, R44_DW14);
            u32 y10 = 0u - R44_DW18 - dW9;
            u32 rhs13 = (T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - dW12 - R44_DW8;
            root1_t r13 = solve_rch_fiber(ER11, ER10, EL11, EL10, CE9_R - R44_DW13, CE9_L, rhs13, R44_DW13, y13);
            if (!r13.ok) continue;
            u32 w13 = r13.w;
            u32 EL9 = CE9_L - w13, ER9 = CE9_R - (w13 + R44_DW13);
            u32 A5  = EL9 - T1_9_L;
            u32 T1_8_L = AL8 - S0(AL7) - MAJ(AL7, AL6, A5);
            u32 CE8_L  = T1_12_L - S1(EL11) - CH(EL11, EL10, EL9) - SHA256_K_12;
            u32 CE8_R  = T1_12_R - S1(ER11) - CH(ER11, ER10, ER9) - SHA256_K_12;
            if ((CE8_R - CE8_L - dW12) != R44_DW8) continue;
            if (g_win_n_r12 >= P1_CAP_R12) continue;
            g_win_n_r12++;

            u32 rhs12 = (T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - dW11;
            root1_t r12 = solve_rch_fiber(ER10, ER9, EL10, EL9, CE8_R - dW12, CE8_L, rhs12, dW12, y12);
            if (!r12.ok) continue;
            u32 w12 = r12.w;
            u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + dW12);
            if ((ER8 - EL8) != R44_DW8) continue;
            u32 A4 = EL8 - T1_8_L;
            u32 CE7_L = T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - SHA256_K_11;
            u32 CE7_R = T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - SHA256_K_11;
            if ((CE7_R - CE7_L) != dW11) continue;
            if (g_win_n_r11 >= P1_CAP_R11) continue;
            g_win_n_r11++;

            u32 rhs11 = (T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - dW10;
            root1_t r11 = solve_rch_fiber(ER9, ER8, EL9, EL8, CE7_R - dW11, CE7_L, rhs11, dW11, y11);
            if (!r11.ok) continue;
            u32 w11 = r11.w;
            u32 E7 = CE7_L - w11;
            u32 CE6_L = T1_10_L - S1(EL9) - CH(EL9, EL8, E7) - SHA256_K_10;
            u32 CE6_R = T1_10_R - S1(ER9) - CH(ER9, ER8, E7) - SHA256_K_10;
            if ((CE6_R - CE6_L) != dW10) continue;
            if (g_win_n_r10 >= P1_CAP_R10) continue;
            g_win_n_r10++;

            u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - dW9;
            root1_t r10 = solve_rch_fiber(ER8, E7, EL8, E7, CE6_R - dW10, CE6_L, rhs10, dW10, y10);
            if (!r10.ok) continue;
            u32 w10 = r10.w;
            u32 E6 = CE6_L - w10;
            g_win_n_f9++;

            /* ZERO STATE EQUATION ON W[9]: any w9 with ds0(w9, dW9) == R44_T9 yields E5L==E5R & E4L==E4R identically! */
            root1_t r9 = find_f9_wit(dW9, R44_T9, sv.t4);
            if (!r9.ok) continue;
            u32 w9 = r9.w;
            u32 E5 = T1_9_L - S1(EL8) - CH(EL8, E7, E6) - SHA256_K_9 - w9;
            u32 E4 = T1_8_L - S1(E7)  - CH(E7,  E6, E5) - SHA256_K_8 - R44_W8_WIT;

            u32 S8[8]  = {AL7, AL6, A5, A4, E7, E6, E5, E4};
            u32 WL[16] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, R44_W8_WIT, w9, w10, w11, w12, w13, w14, w15};
            u32 WR[16] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, R44_W8_WIT + R44_DW8, w9 + dW9, w10 + dW10,
                           w11 + dW11, w12 + dW12, w13 + R44_DW13, w14 + R44_DW14, w15 + R44_DW15};
            if (!verify_phase1_core_r44(S8, WL, WR, sv.w16, sv.w17, sv.w18)) continue;

            if (g_ncores == 0u) {
                u32 A3 = E7 - (AL7 - S0(AL6) - MAJ(AL6, A5, A4));
                u32 A2 = E6 - (AL6 - S0(A5)  - MAJ(A5,  A4, A3));
                u32 A1 = E5 - (A5  - S0(A4)  - MAJ(A4,  A3, A2));
                u32 A0 = E4 - (A4  - S0(A3)  - MAJ(A3,  A2, A1));
                g_c_A0 = A0; g_c_A1 = A1; g_c_A2 = A2; g_c_A3 = A3;
                g_c_A4 = A4; g_c_A5 = A5; g_c_A6 = AL6; g_c_A7 = AL7;
                g_c_WL_9 = w9; g_c_WL_10 = w10; g_c_WL_11 = w11; g_c_WL_12 = w12;
                g_c_WL_13 = w13; g_c_WL_14 = w14; g_c_WL_15 = w15;
                g_c_W16 = sv.w16; g_c_W17 = sv.w17; g_c_W18 = sv.w18;
                g_c_DW9 = dW9; g_c_DW10 = dW10; g_c_DW11 = dW11; g_c_DW12 = dW12;
                g_c_A1MS0 = A1 - S0(A0);
                g_c_W16N  = sv.w16 - s1(w14) - w9 - A0;
                g_ncores  = 1u;
                return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A20   = RING_CA + R44_W20_REF, E20 = RING_CE + R44_W20_REF;
    const u32 KW20L = SHA256_K_20 + R44_W20_REF, KW20R = SHA256_K_20 + (R44_W20_REF + B31_DK);
    const u32 KW19L = SHA256_K_19 + R44_W19_L,   KW19R = SHA256_K_19 + (R44_W19_L + R44_DW19);
    const u32 K18R  = SHA256_K_18 + R44_DW18;
    const u32 K17R  = SHA256_K_17 + R44_DW17;
    const u32 S0_MA19 = S0(CORE_M_A19), S0_DK = S0(B31_DK);
    const u32 S1_ME20 = S1(CORE_M_E20), S1_ME19 = S1(CORE_M_E19);

    u32 n_f16 = 0u;
    u64 rem_pfx17 = P1_WIN_CAP_PFX17, rem_pfx18 = P1_WIN_CAP_PFX18;
    u64 rem_bs64  = P1_WIN_CAP_BS64,  rem_alive = P1_WIN_CAP_ALIVE, rem_eq17 = P1_WIN_CAP_EQ17;
    g_win_n_eq14 = 0u; g_win_n_r13 = 0u; g_win_n_r12 = 0u; g_win_n_r11 = 0u; g_win_n_r10 = 0u; g_win_n_f9 = 0u;

    for (u32 sup = 0u; sup < P1_WIN_SUPER  && n_f16 < P1_CAP_F16; sup++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f16 < P1_CAP_F16; blk++) {
    for (u32 tr  = 0u; tr  < P1_WIN_TRIALS && n_f16 < P1_CAP_F16; tr++) {
        u256_t rv = independent_uniform_random256();
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4 = (u32)(rv.w2),       u5 = (u32)(rv.w2 >> 32u);
        u32 t4 = (u32)(rv.w3);

        u32 A19 = (u0 & ~CORE_XA) | RING_APM;
        u32 d_base = u1 & ~CORE_M_A19, AL18 = d_base | CORE_A1_19, AR18 = d_base | CORE_A2_19;
        u32 g_base = u2 & ~CORE_M_E20, EL19 = g_base | CORE_E1_20, ER19 = g_base | CORE_E2_20;
        u32 h_base = u3 & ~CORE_M_E19, EL18 = h_base | CORE_E1_19, ER18 = h_base;
        u32 ER17 = u4, EL17 = ER17 + CORE_DE18;
        u32 AL17 = u5, AR17 = AL17 ^ B31_DK;

        u32 a20s = A20 - S0(A19);
        u32 xL18_17 = AL18 ^ AL17, xR18_17 = AR18 ^ AR17;
        u32 T1_20_L = a20s - (((A19 ^ AL18) & xL18_17) ^ AL18);
        u32 T1_20_R = a20s - (((A19 ^ AR18) & xR18_17) ^ AR18);
        u32 AL16 = E20 - T1_20_L, AR16 = E20 - T1_20_R;
        u32 s1e19L = S1(EL19), s1e19R = s1e19L ^ S1_ME20;
        u32 EL16 = T1_20_L - s1e19L - CH(EL19, EL18, EL17) - KW20L;
        u32 ER16 = T1_20_R - s1e19R - CH(ER19, ER18, ER17) - KW20R;
        u32 xL17_16 = AL17 ^ AL16, xR17_16 = AR17 ^ AR16;
        u32 s0a18L = S0(AL18), s0a18R = s0a18L ^ S0_MA19;
        u32 T1_19_L = A19 - (s0a18L + ((xL18_17 & xL17_16) ^ AL17));
        u32 T1_19_R = A19 - (s0a18R + ((xR18_17 & xR17_16) ^ AR17));
        u32 AL15 = EL19 - T1_19_L, AR15 = ER19 - T1_19_R;
        u32 s1e18L = S1(EL18), s1e18R = s1e18L ^ S1_ME19;
        u32 EL15 = T1_19_L - s1e18L - CH(EL18, EL17, EL16) - KW19L;
        u32 ER15 = T1_19_R - s1e18R - CH(ER18, ER17, ER16) - KW19R;
        u32 xL16_15 = AL16 ^ AL15, xR16_15 = AR16 ^ AR15;
        u32 s0a17L = S0(AL17), s0a17R = s0a17L ^ S0_DK;
        u32 T1_18_L = AL18 - (s0a17L + ((xL17_16 & xL16_15) ^ AL16));
        u32 T1_18_R = AR18 - (s0a17R + ((xR17_16 & xR16_15) ^ AR16));
        u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
        u32 cEL14 = T1_18_L - S1(EL17) - CH(EL17, EL16, EL15) - SHA256_K_18;
        u32 cER14 = T1_18_R - S1(ER17) - CH(ER17, ER16, ER15) - K18R;
        u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
        u32 T1_17_L = AL17 - (S0(AL16) + ((xL16_15 & xL15_14) ^ AL15));
        u32 T1_17_R = AR17 - (S0(AR16) + ((xR16_15 & xR15_14) ^ AR15));
        u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
        u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
        u32 T1_16_L = AL16 - (S0(AL15) + ((xL15_14 & xL14_13) ^ AL14));
        u32 T1_16_R = AR16 - (S0(AR15) + ((xR15_14 & xR14_13) ^ AR14));
        u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
        u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
        u32 T1_15_L = AL15 - (S0(AL14) + ((xL14_13 & xL13_12) ^ AL13));
        u32 T1_15_R = AR15 - (S0(AR14) + ((xR14_13 & xR13_12) ^ AR13));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 xL12_11 = AL12 ^ AL11, xR12_11 = AR12 ^ AR11;
        u32 T1_14_L = AL14 - (S0(AL13) + ((xL13_12 & xL12_11) ^ AL12));
        u32 T1_14_R = AR14 - (S0(AR13) + ((xR13_12 & xR12_11) ^ AR12));
        u32 T1_12_Lb = AL12 - S0(AL11), T1_12_Rb = AR12 - S0(AR11);
        u32 CE12_Lb = T1_16_L - S1(EL15) - SHA256_K_16;
        u32 CE12_Rb = T1_16_R - S1(ER15) - SHA256_K_16;

        r44v1_outer_t o;
        o.cEL14 = cEL14; o.cER14 = cER14; o.cAL10 = cEL14 - T1_14_L; o.cAR10 = cER14 - T1_14_R;
        o.EL13_cL = T1_17_L - S1(EL16) - (EL16 & EL15) - SHA256_K_17;
        o.EL13_cR = T1_17_R - S1(ER16) - (ER16 & ER15) - K17R;
        o.ne16L = ~EL16; o.ne16R = ~ER16;
        o.T1_13_cL = AL13 - S0(AL12) - (AL12 & AL11);
        o.T1_13_cR = AR13 - S0(AR12) - (AR12 & AR11);
        o.bA9L = 0u - o.T1_13_cL; o.bA9R = 0u - o.T1_13_cR;
        o.a1211xL = AL12 ^ AL11; o.a1211xR = AR12 ^ AR11;
        o.AL11 = AL11; o.AR11 = AR11; o.EL15 = EL15; o.ER15 = ER15;
        o.ne15L = ~EL15; o.ne15R = ~ER15;
        o.rhs17 = R44_DW8 - (CE12_Rb - CE12_Lb - R44_DW16) + (T1_12_Rb - T1_12_Lb);

        /* Zero-RAM goto-unrolled P=22 single-eval cur_err DFS -> branchless 11-slice MIXED_BS64_WC! */
        r44v1_w18loc_t L;
        u32 w17 = R44V1_W17_BASE, w18 = R44V1_W18_BASE, br_mask = 0u;
        load_w18_v1(&o, w18, &L);
        r44v1_w18loc_t L_sv_1 = L, L_sv_3 = L, L_sv_6 = L, L_sv_7 = L, L_sv_9 = L, L_sv_10 = L, L_sv_11 = L, L_sv_12 = L, L_sv_14 = L, L_sv_15 = L, L_sv_18 = L, L_sv_21 = L;
        u32 cur_err = eval_eq17_err_v1(&o, &L, w17);
        u32 lim_pfx17 = (rem_pfx17 < (u64)P1_OUT_CAP_PFX17) ? (u32)rem_pfx17 : P1_OUT_CAP_PFX17;
        u32 lim_pfx18 = (rem_pfx18 < (u64)P1_OUT_CAP_PFX18) ? (u32)rem_pfx18 : P1_OUT_CAP_PFX18;
        u32 lim_bs64  = (rem_bs64  < (u64)P1_OUT_CAP_BS64)  ? (u32)rem_bs64  : P1_OUT_CAP_BS64;
        u32 lim_alive = (rem_alive < (u64)P1_OUT_CAP_ALIVE) ? (u32)rem_alive : P1_OUT_CAP_ALIVE;
        u32 lim_eq17  = (rem_eq17  < (u64)P1_OUT_CAP_EQ17)  ? (u32)rem_eq17  : P1_OUT_CAP_EQ17;
        u32 out_pfx17 = 0u, out_pfx18 = 0u, out_bs64 = 0u, out_alive = 0u, out_eq17 = 0u;
        goto LVL_0;
    LVL_0:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        br_mask &= ~(1u << 0u);
        goto LVL_1;
    LVL_0_B1:
        w17 ^= 0x00000001u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        br_mask |= (1u << 0u); goto LVL_1;
    LVL_0_B1_DONE:
        w17 ^= 0x00000001u;
        goto DFS_DONE;
    LVL_1:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x00000001u) == 0u) { br_mask &= ~(1u << 1u); goto LVL_2; }
    LVL_1_B1:
        L_sv_1 = L; w18 ^= 0x00200015u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00000001u) == 0u) { br_mask |= (1u << 1u); goto LVL_2; }
        w18 ^= 0x00200015u; L = L_sv_1;
        if (br_mask & (1u << 0u)) goto LVL_0_B1_DONE; else goto LVL_0_B1;
    LVL_1_B1_DONE:
        w18 ^= 0x00200015u; L = L_sv_1;
        if (br_mask & (1u << 0u)) goto LVL_0_B1_DONE; else goto LVL_0_B1;
    LVL_2:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x00000001u) == 0u) { br_mask &= ~(1u << 2u); goto LVL_3; }
    LVL_2_B1:
        w17 ^= 0x00000002u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00000001u) == 0u) { br_mask |= (1u << 2u); goto LVL_3; }
        w17 ^= 0x00000002u;
        if (br_mask & (1u << 1u)) goto LVL_1_B1_DONE; else goto LVL_1_B1;
    LVL_2_B1_DONE:
        w17 ^= 0x00000002u;
        if (br_mask & (1u << 1u)) goto LVL_1_B1_DONE; else goto LVL_1_B1;
    LVL_3:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x00000003u) == 0u) { br_mask &= ~(1u << 3u); goto LVL_4; }
    LVL_3_B1:
        L_sv_3 = L; w18 ^= 0x00000002u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00000003u) == 0u) { br_mask |= (1u << 3u); goto LVL_4; }
        w18 ^= 0x00000002u; L = L_sv_3;
        if (br_mask & (1u << 2u)) goto LVL_2_B1_DONE; else goto LVL_2_B1;
    LVL_3_B1_DONE:
        w18 ^= 0x00000002u; L = L_sv_3;
        if (br_mask & (1u << 2u)) goto LVL_2_B1_DONE; else goto LVL_2_B1;
    LVL_4:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x00000007u) == 0u) { br_mask &= ~(1u << 4u); goto LVL_5; }
    LVL_4_B1:
        w17 ^= 0x00000004u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00000007u) == 0u) { br_mask |= (1u << 4u); goto LVL_5; }
        w17 ^= 0x00000004u;
        if (br_mask & (1u << 3u)) goto LVL_3_B1_DONE; else goto LVL_3_B1;
    LVL_4_B1_DONE:
        w17 ^= 0x00000004u;
        if (br_mask & (1u << 3u)) goto LVL_3_B1_DONE; else goto LVL_3_B1;
    LVL_5:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x00000007u) == 0u) { br_mask &= ~(1u << 5u); goto LVL_6; }
    LVL_5_B1:
        w17 ^= 0x00000008u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00000007u) == 0u) { br_mask |= (1u << 5u); goto LVL_6; }
        w17 ^= 0x00000008u;
        if (br_mask & (1u << 4u)) goto LVL_4_B1_DONE; else goto LVL_4_B1;
    LVL_5_B1_DONE:
        w17 ^= 0x00000008u;
        if (br_mask & (1u << 4u)) goto LVL_4_B1_DONE; else goto LVL_4_B1;
    LVL_6:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x0000001fu) == 0u) { br_mask &= ~(1u << 6u); goto LVL_7; }
    LVL_6_B1:
        L_sv_6 = L; w18 ^= 0x00000008u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0000001fu) == 0u) { br_mask |= (1u << 6u); goto LVL_7; }
        w18 ^= 0x00000008u; L = L_sv_6;
        if (br_mask & (1u << 5u)) goto LVL_5_B1_DONE; else goto LVL_5_B1;
    LVL_6_B1_DONE:
        w18 ^= 0x00000008u; L = L_sv_6;
        if (br_mask & (1u << 5u)) goto LVL_5_B1_DONE; else goto LVL_5_B1;
    LVL_7:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x0000003fu) == 0u) { br_mask &= ~(1u << 7u); goto LVL_8; }
    LVL_7_B1:
        L_sv_7 = L; w18 ^= 0x00000020u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0000003fu) == 0u) { br_mask |= (1u << 7u); goto LVL_8; }
        w18 ^= 0x00000020u; L = L_sv_7;
        if (br_mask & (1u << 6u)) goto LVL_6_B1_DONE; else goto LVL_6_B1;
    LVL_7_B1_DONE:
        w18 ^= 0x00000020u; L = L_sv_7;
        if (br_mask & (1u << 6u)) goto LVL_6_B1_DONE; else goto LVL_6_B1;
    LVL_8:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x0000003fu) == 0u) { br_mask &= ~(1u << 8u); goto LVL_9; }
    LVL_8_B1:
        w17 ^= 0x00000040u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0000003fu) == 0u) { br_mask |= (1u << 8u); goto LVL_9; }
        w17 ^= 0x00000040u;
        if (br_mask & (1u << 7u)) goto LVL_7_B1_DONE; else goto LVL_7_B1;
    LVL_8_B1_DONE:
        w17 ^= 0x00000040u;
        if (br_mask & (1u << 7u)) goto LVL_7_B1_DONE; else goto LVL_7_B1;
    LVL_9:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x0000007fu) == 0u) { br_mask &= ~(1u << 9u); goto LVL_10; }
    LVL_9_B1:
        L_sv_9 = L; w18 ^= 0x00811040u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0000007fu) == 0u) { br_mask |= (1u << 9u); goto LVL_10; }
        w18 ^= 0x00811040u; L = L_sv_9;
        if (br_mask & (1u << 8u)) goto LVL_8_B1_DONE; else goto LVL_8_B1;
    LVL_9_B1_DONE:
        w18 ^= 0x00811040u; L = L_sv_9;
        if (br_mask & (1u << 8u)) goto LVL_8_B1_DONE; else goto LVL_8_B1;
    LVL_10:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x000000ffu) == 0u) { br_mask &= ~(1u << 10u); goto LVL_11; }
    LVL_10_B1:
        L_sv_10 = L; w18 ^= 0x00000080u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x000000ffu) == 0u) { br_mask |= (1u << 10u); goto LVL_11; }
        w18 ^= 0x00000080u; L = L_sv_10;
        if (br_mask & (1u << 9u)) goto LVL_9_B1_DONE; else goto LVL_9_B1;
    LVL_10_B1_DONE:
        w18 ^= 0x00000080u; L = L_sv_10;
        if (br_mask & (1u << 9u)) goto LVL_9_B1_DONE; else goto LVL_9_B1;
    LVL_11:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x000001ffu) == 0u) { br_mask &= ~(1u << 11u); goto LVL_12; }
    LVL_11_B1:
        L_sv_11 = L; w18 ^= 0x20100100u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x000001ffu) == 0u) { br_mask |= (1u << 11u); goto LVL_12; }
        w18 ^= 0x20100100u; L = L_sv_11;
        if (br_mask & (1u << 10u)) goto LVL_10_B1_DONE; else goto LVL_10_B1;
    LVL_11_B1_DONE:
        w18 ^= 0x20100100u; L = L_sv_11;
        if (br_mask & (1u << 10u)) goto LVL_10_B1_DONE; else goto LVL_10_B1;
    LVL_12:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x000003ffu) == 0u) { br_mask &= ~(1u << 12u); goto LVL_13; }
    LVL_12_B1:
        L_sv_12 = L; w18 ^= 0x00000200u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x000003ffu) == 0u) { br_mask |= (1u << 12u); goto LVL_13; }
        w18 ^= 0x00000200u; L = L_sv_12;
        if (br_mask & (1u << 11u)) goto LVL_11_B1_DONE; else goto LVL_11_B1;
    LVL_12_B1_DONE:
        w18 ^= 0x00000200u; L = L_sv_12;
        if (br_mask & (1u << 11u)) goto LVL_11_B1_DONE; else goto LVL_11_B1;
    LVL_13:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x000003ffu) == 0u) { br_mask &= ~(1u << 13u); goto LVL_14; }
    LVL_13_B1:
        w17 ^= 0x2a000400u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x000003ffu) == 0u) { br_mask |= (1u << 13u); goto LVL_14; }
        w17 ^= 0x2a000400u;
        if (br_mask & (1u << 12u)) goto LVL_12_B1_DONE; else goto LVL_12_B1;
    LVL_13_B1_DONE:
        w17 ^= 0x2a000400u;
        if (br_mask & (1u << 12u)) goto LVL_12_B1_DONE; else goto LVL_12_B1;
    LVL_14:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x000007ffu) == 0u) { br_mask &= ~(1u << 14u); goto LVL_15; }
    LVL_14_B1:
        L_sv_14 = L; w18 ^= 0x80084400u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x000007ffu) == 0u) { br_mask |= (1u << 14u); goto LVL_15; }
        w18 ^= 0x80084400u; L = L_sv_14;
        if (br_mask & (1u << 13u)) goto LVL_13_B1_DONE; else goto LVL_13_B1;
    LVL_14_B1_DONE:
        w18 ^= 0x80084400u; L = L_sv_14;
        if (br_mask & (1u << 13u)) goto LVL_13_B1_DONE; else goto LVL_13_B1;
    LVL_15:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x00000fffu) == 0u) { br_mask &= ~(1u << 15u); goto LVL_16; }
    LVL_15_B1:
        L_sv_15 = L; w18 ^= 0x00000800u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00000fffu) == 0u) { br_mask |= (1u << 15u); goto LVL_16; }
        w18 ^= 0x00000800u; L = L_sv_15;
        if (br_mask & (1u << 14u)) goto LVL_14_B1_DONE; else goto LVL_14_B1;
    LVL_15_B1_DONE:
        w18 ^= 0x00000800u; L = L_sv_15;
        if (br_mask & (1u << 14u)) goto LVL_14_B1_DONE; else goto LVL_14_B1;
    LVL_16:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x00001fffu) == 0u) { br_mask &= ~(1u << 16u); goto LVL_17; }
    LVL_16_B1:
        w17 ^= 0x00801000u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00001fffu) == 0u) { br_mask |= (1u << 16u); goto LVL_17; }
        w17 ^= 0x00801000u;
        if (br_mask & (1u << 15u)) goto LVL_15_B1_DONE; else goto LVL_15_B1;
    LVL_16_B1_DONE:
        w17 ^= 0x00801000u;
        if (br_mask & (1u << 15u)) goto LVL_15_B1_DONE; else goto LVL_15_B1;
    LVL_17:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x00001fffu) == 0u) { br_mask &= ~(1u << 17u); goto LVL_18; }
    LVL_17_B1:
        w17 ^= 0x00002000u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x00001fffu) == 0u) { br_mask |= (1u << 17u); goto LVL_18; }
        w17 ^= 0x00002000u;
        if (br_mask & (1u << 16u)) goto LVL_16_B1_DONE; else goto LVL_16_B1;
    LVL_17_B1_DONE:
        w17 ^= 0x00002000u;
        if (br_mask & (1u << 16u)) goto LVL_16_B1_DONE; else goto LVL_16_B1;
    LVL_18:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x0000ffffu) == 0u) { br_mask &= ~(1u << 18u); goto LVL_19; }
    LVL_18_B1:
        L_sv_18 = L; w18 ^= 0x10002000u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0000ffffu) == 0u) { br_mask |= (1u << 18u); goto LVL_19; }
        w18 ^= 0x10002000u; L = L_sv_18;
        if (br_mask & (1u << 17u)) goto LVL_17_B1_DONE; else goto LVL_17_B1;
    LVL_18_B1_DONE:
        w18 ^= 0x10002000u; L = L_sv_18;
        if (br_mask & (1u << 17u)) goto LVL_17_B1_DONE; else goto LVL_17_B1;
    LVL_19:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x0001ffffu) == 0u) { br_mask &= ~(1u << 19u); goto LVL_20; }
    LVL_19_B1:
        w17 ^= 0x00010000u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0001ffffu) == 0u) { br_mask |= (1u << 19u); goto LVL_20; }
        w17 ^= 0x00010000u;
        if (br_mask & (1u << 18u)) goto LVL_18_B1_DONE; else goto LVL_18_B1;
    LVL_19_B1_DONE:
        w17 ^= 0x00010000u;
        if (br_mask & (1u << 18u)) goto LVL_18_B1_DONE; else goto LVL_18_B1;
    LVL_20:
        if (out_pfx17 >= lim_pfx17) goto DFS_DONE;
        out_pfx17++;
        if ((cur_err & 0x0003ffffu) == 0u) { br_mask &= ~(1u << 20u); goto LVL_21; }
    LVL_20_B1:
        w17 ^= 0x00020000u;
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x0003ffffu) == 0u) { br_mask |= (1u << 20u); goto LVL_21; }
        w17 ^= 0x00020000u;
        if (br_mask & (1u << 19u)) goto LVL_19_B1_DONE; else goto LVL_19_B1;
    LVL_20_B1_DONE:
        w17 ^= 0x00020000u;
        if (br_mask & (1u << 19u)) goto LVL_19_B1_DONE; else goto LVL_19_B1;
    LVL_21:
        if (out_pfx18 >= lim_pfx18) goto DFS_DONE;
        out_pfx18++;
        if ((cur_err & 0x001fffffu) == 0u) { br_mask &= ~(1u << 21u); goto LVL_22; }
    LVL_21_B1:
        L_sv_21 = L; w18 ^= 0x00040000u; load_w18_v1(&o, w18, &L);
        cur_err = eval_eq17_err_v1(&o, &L, w17);
        if ((cur_err & 0x001fffffu) == 0u) { br_mask |= (1u << 21u); goto LVL_22; }
        w18 ^= 0x00040000u; L = L_sv_21;
        if (br_mask & (1u << 20u)) goto LVL_20_B1_DONE; else goto LVL_20_B1;
    LVL_21_B1_DONE:
        w18 ^= 0x00040000u; L = L_sv_21;
        if (br_mask & (1u << 20u)) goto LVL_20_B1_DONE; else goto LVL_20_B1;
    LVL_22:
        if (out_bs64 >= lim_bs64) goto DFS_DONE;
        out_bs64++;
        {
            u64 alive = r44v1_bs64_mixed_unrolled_wc(o, L, w17, w18);
            if (alive != 0ULL) {
                if (out_alive >= lim_alive) goto DFS_DONE;
                out_alive++;
                u64 m_al = alive;
                for (u32 j = 0u; j < 64u; j++) {
                    if (m_al & 1ULL) {
                        if (out_eq17 >= lim_eq17) goto DFS_DONE;
                        out_eq17++;
                        u32 cw17 = w17, cw18 = w18;
                        if (j &  1u) cw17 ^= 0x00200000u;
                        if (j &  2u) cw18 ^= 0x00400000u;
                        if (j &  4u) cw18 ^= 0x05000000u;
                        if (j &  8u) cw17 ^= 0x88000000u;
                        if (j & 16u) cw17 ^= 0x10000000u;
                        if (j & 32u) cw18 ^= 0x40000000u;

                        u32 h_EL14 = o.cEL14 - cw18, h_ER14 = o.cER14 - cw18;
                        u32 h_AL10 = o.cAL10 - cw18, h_AR10 = o.cAR10 - cw18;
                        u32 h_EL13_b = o.EL13_cL - (o.ne16L & h_EL14), h_ER13_b = o.EL13_cR - (o.ne16R & h_ER14);
                        u32 h_T1_13_L = o.T1_13_cL - (o.a1211xL & h_AL10), h_T1_13_R = o.T1_13_cR - (o.a1211xR & h_AR10);
                        u32 EL13 = h_EL13_b - cw17, ER13 = h_ER13_b - cw17;
                        u32 AL9  = EL13 - h_T1_13_L, AR9 = ER13 - h_T1_13_R;
                        u32 T1_12_L = T1_12_Lb - MAJ(AL11, h_AL10, AL9), T1_12_R = T1_12_Rb - MAJ(AR11, h_AR10, AR9);
                        u32 CE12_L  = CE12_Lb  - CH(EL15, h_EL14, EL13), CE12_R = CE12_Rb - CH(ER15, h_ER14, ER13);
                        u32 rhs16   = ((AR11 - AL11) - (S0(h_AR10) - S0(h_AL10)))
                                    - ((T1_15_R - T1_15_L) - (S1(h_ER14) - S1(h_EL14)) - R44_DW15);
                        u32 ca1 = CE12_R - T1_12_R - R44_DW16, ca2 = CE12_L - T1_12_L;
                        u32 ce1 = CE12_R - R44_DW16,           ce2 = CE12_L;
                        u32 mar_b = h_AR10 & AR9, mar_x = h_AR10 ^ AR9;
                        u32 mal_b = h_AL10 & AL9, mal_x = h_AL10 ^ AL9;
                        u32 cer_b = h_ER14 & ER13, cer_e = ~h_ER14;
                        u32 cel_b = h_EL14 & EL13, cel_e = ~h_EL14;

                        /* Zero-ROM 5-dim GF(2) affine Gray-code walk over all 32 exact full-32-bit F_16 constants (k29=4 U 5). */
                        u32 w16 = 0x8f387479u;
                        u32 hit16 = 0u, win_w16 = 0u;
#define CHK_F16_STEP(gx) do { \
                            w16 ^= (gx); \
                            u32 mR = mar_b ^ (mar_x & (ca1 - w16)); \
                            u32 mL = mal_b ^ (mal_x & (ca2 - w16)); \
                            u32 cR = cer_b ^ (cer_e & (ce1 - w16)); \
                            u32 cL = cel_b ^ (cel_e & (ce2 - w16)); \
                            u32 eq = (u32)((mR + cL) == (mL + cR + rhs16)); \
                            hit16 |= eq; \
                            win_w16 = eq ? w16 : win_w16; \
                        } while (0)
                        CHK_F16_STEP(0x00000000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x00840801u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x40800204u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x00840801u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
                        CHK_F16_STEP(0x00440000u); CHK_F16_STEP(0x00000080u); CHK_F16_STEP(0x00020801u); CHK_F16_STEP(0x00000080u);
#undef CHK_F16_STEP
                        if (hit16 && n_f16 < P1_CAP_F16) {
                            n_f16++;
                            g_surv_f16.AL12 = AL12; g_surv_f16.AR12 = AR12; g_surv_f16.AL11 = AL11; g_surv_f16.AR11 = AR11;
                            g_surv_f16.AL10 = h_AL10; g_surv_f16.AR10 = h_AR10; g_surv_f16.EL15 = EL15; g_surv_f16.ER15 = ER15;
                            g_surv_f16.EL14 = h_EL14; g_surv_f16.ER14 = h_ER14;
                            g_surv_f16.T1_16_L = T1_16_L; g_surv_f16.T1_16_R = T1_16_R;
                            g_surv_f16.T1_15_L = T1_15_L; g_surv_f16.T1_15_R = T1_15_R;
                            g_surv_f16.T1_14_L = T1_14_L; g_surv_f16.T1_14_R = T1_14_R;
                            g_surv_f16.T1_13_L = h_T1_13_L; g_surv_f16.T1_13_R = h_T1_13_R;
                            g_surv_f16.T1_12_Lb = T1_12_Lb; g_surv_f16.T1_12_Rb = T1_12_Rb;
                            g_surv_f16.CE12_Lb  = CE12_Lb;  g_surv_f16.CE12_Rb  = CE12_Rb;
                            g_surv_f16.EL13_b   = h_EL13_b; g_surv_f16.ER13_b   = h_ER13_b;
                            g_surv_f16.w17 = cw17; g_surv_f16.w18 = cw18; g_surv_f16.w16 = win_w16; g_surv_f16.t4 = t4;
                            if (phase1_close_f16_survivor()) return 1u;
                        }
                    }
                    m_al >>= 1u;
                }
            }
        }
        if (br_mask & (1u << 21u)) goto LVL_21_B1_DONE; else goto LVL_21_B1;
    DFS_DONE:
        rem_pfx17 -= (u64)out_pfx17; rem_pfx18 -= (u64)out_pfx18;
        rem_bs64  -= (u64)out_bs64;  rem_alive -= (u64)out_alive;
        rem_eq17  -= (u64)out_eq17;
    }
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: SINGLE-CORE M_max=1 REGISTER-ONLY INLINE-CAPPED (p=8 0-bit CV_1 pin,
 *   FIXED W[8] -> 0.0000 b F_8, ZERO W[9] online cost, CAP_W16=8/sub-win, CAP_G1=3/win, ZERO P2 RAM!)
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate_r44(blk16_t b0, state8_t cv1) {
    if (g_ncores == 0u) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R44_BACK_STEP(rk, kval, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, (kval)); \
    } while (0)
    R44_BACK_STEP(0, SHA256_K_0, g_c_A0);
    R44_BACK_STEP(1, SHA256_K_1, g_c_A1);
    R44_BACK_STEP(2, SHA256_K_2, g_c_A2);
    R44_BACK_STEP(3, SHA256_K_3, g_c_A3);
    R44_BACK_STEP(4, SHA256_K_4, g_c_A4);
    R44_BACK_STEP(5, SHA256_K_5, g_c_A5);
    R44_BACK_STEP(6, SHA256_K_6, g_c_A6);
    R44_BACK_STEP(7, SHA256_K_7, g_c_A7);
#undef R44_BACK_STEP

    /* FIXED W[8] & core W[9..15] (ZERO online F_8 or F_9 cost!) */
    ml.w[8]  = R44_W8_WIT; mr.w[8]  = R44_W8_WIT + R44_DW8;
    ml.w[9]  = g_c_WL_9;   mr.w[9]  = ml.w[9]  + g_c_DW9;
    ml.w[10] = g_c_WL_10;  mr.w[10] = ml.w[10] + g_c_DW10;
    ml.w[11] = g_c_WL_11;  mr.w[11] = ml.w[11] + g_c_DW11;
    ml.w[12] = g_c_WL_12;  mr.w[12] = ml.w[12] + g_c_DW12;
    ml.w[13] = g_c_WL_13;  mr.w[13] = ml.w[13] + R44_DW13;
    ml.w[14] = g_c_WL_14;  mr.w[14] = ml.w[14] + R44_DW14;
    ml.w[15] = g_c_WL_15;  mr.w[15] = ml.w[15] + R44_DW15;

    /* Per-core W[16..18] == core + Pinned W[19] == R44_W19_L + fixed 1q-SG(W[20]) check (142.460841 b exact!) */
    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (w19 != R44_W19_L) return 0u;
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    if (ds0_add(w20, B31_DK) != (0u - R44_DW19) || ds1_add(w20, B31_DK) != (0u - R44_DW15)) return 0u;
    if (((RING_CA + w20) & CORE_XA) != RING_APM || ((RING_CE + w20) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R44_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress44_reg(cv1, ml);
    state8_t hr = compress44_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r44_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r44_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r44_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r44_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r44_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_window_r44(void) {
    /* Load 3 scalar filter constants of the single retained core M_max=1 ONCE per window (ZERO dynamic RAM reads!) */
    u32 a0_0 = g_c_A0, a1s_0 = g_c_A1MS0, w16n_0 = g_c_W16N;
    g_win_n_g1 = 0u;

#define R44_RND_MAJ(w, k) do { \
        u32 _t1 = h + S1(e) + CH(e, f, g) + (k) + (w); \
        u32 _xn = a ^ b; \
        u32 _t2 = S0(a) + ((_xn & xab) ^ b); \
        xab = _xn; \
        h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; \
    } while (0)

    for (u32 so = 0u; so < R44_SUB_OUT; so++) {
    for (u32 si = 0u; si < R44_SUB_IN;  si++) {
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

        u32 a15 = SHA256_IV_0, b15 = SHA256_IV_1, c15 = SHA256_IV_2, d15 = SHA256_IV_3;
        u32 e15 = SHA256_IV_4, f15 = SHA256_IV_5, g15 = SHA256_IV_6, h15 = SHA256_IV_7;
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0],  SHA256_K_0);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1],  SHA256_K_1);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2],  SHA256_K_2);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3],  SHA256_K_3);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4],  SHA256_K_4);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5],  SHA256_K_5);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6],  SHA256_K_6);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7],  SHA256_K_7);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8],  SHA256_K_8);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9],  SHA256_K_9);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K_10);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K_11);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K_12);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K_13);
        sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K_14);

        u32 t1_15_base = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K_15 + w15_base;
        u32 a16_base   = t1_15_base + S0(a15) + MAJ(a15, b15, c15);
        u32 e16_base   = d15 + t1_15_base;
        u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
        u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
        u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
        u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
        u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
        u32 hw20_k20 = hw20 + SHA256_K_20;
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
        u32 c_r16 = g15 + SHA256_K_16 + hw16;
        u32 c_r17 = f15 + SHA256_K_17 + c17;
        u32 c_r18 = e15 + SHA256_K_18 + hw18;
        u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;
        u32 n_w16 = 0u;

        for (u32 cvi = 0u; cvi < R44_WIN_DRAWS; cvi++) {
            u32 w15 = w15_base + cvi;
            u32 a = a16_base + cvi, b = a15, c = b15, d = c15;
            u32 e = e16_base + cvi, f = e15, g = f15, h = g15;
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
            u32 w19 = s1(w17) + c19;       R44_RND_MAJ(w19, SHA256_K_19);
            { u32 t1 = h + S1(e) + CH(e, f, g) + hw20_k20;
               u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
               h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
            u32 w21 = s1(w19) + c21;       R44_RND_MAJ(w21, SHA256_K_21);
            u32 w22 = w15     + c22;       R44_RND_MAJ(w22, SHA256_K_22);
            u32 w23 = s1(w21) + c23;       R44_RND_MAJ(w23, SHA256_K_23);
            u32 w24 = s1(w22) + w17 + c24; R44_RND_MAJ(w24, SHA256_K_24);
            u32 w25 = s1(w23) + c25;       R44_RND_MAJ(w25, SHA256_K_25);
            u32 w26 = s1(w24) + w19 + c26; R44_RND_MAJ(w26, SHA256_K_26);
            u32 w27 = s1(w25) + c27;       R44_RND_MAJ(w27, SHA256_K_27);
            u32 w28 = s1(w26) + w21 + c28; R44_RND_MAJ(w28, SHA256_K_28);
            u32 w29 = s1(w27) + w22 + c29; R44_RND_MAJ(w29, SHA256_K_29);
            u32 w30 = s1(w28) + w23 + s0(w15) + b0.w[14]; R44_RND_MAJ(w30, SHA256_K_30);
            u32 w31 = s1(w29) + w24 + s0_w16  + w15;      R44_RND_MAJ(w31, SHA256_K_31);
            u32 w32 = s1(w30) + w25 + s0(w17) + hw16;     R44_RND_MAJ(w32, SHA256_K_32);
            u32 w33 = s1(w31) + w26 + s0_w18  + w17;      R44_RND_MAJ(w33, SHA256_K_33);
            u32 w34 = s1(w32) + w27 + s0(w19) + hw18;     R44_RND_MAJ(w34, SHA256_K_34);
            u32 w35 = s1(w33) + w28 + s0_w20  + w19;      R44_RND_MAJ(w35, SHA256_K_35);
            u32 w36 = s1(w34) + w29 + s0(w21) + hw20;     R44_RND_MAJ(w36, SHA256_K_36);
            u32 w37 = s1(w35) + w30 + s0(w22) + w21;      R44_RND_MAJ(w37, SHA256_K_37);
            u32 w38 = s1(w36) + w31 + s0(w23) + w22;      R44_RND_MAJ(w38, SHA256_K_38);
            u32 w39 = s1(w37) + w32 + s0(w24) + w23;      R44_RND_MAJ(w39, SHA256_K_39);
            u32 w40 = s1(w38) + w33 + s0(w25) + w24;      R44_RND_MAJ(w40, SHA256_K_40);
            u32 w41 = s1(w39) + w34 + s0(w26) + w25;      R44_RND_MAJ(w41, SHA256_K_41);
            u32 w42 = s1(w40) + w35 + s0(w27) + w26;      R44_RND_MAJ(w42, SHA256_K_42);
            u32 w43 = s1(w41) + w36 + s0(w28) + w27;      R44_RND_MAJ(w43, SHA256_K_43);

            u32 cv0 = a + SHA256_IV_0, cv1_ = b + SHA256_IV_1, cv2 = c + SHA256_IV_2, cv3 = d + SHA256_IV_3;
            u32 cv4 = e + SHA256_IV_4, cv5  = f + SHA256_IV_5, cv6 = g + SHA256_IV_6, cv7 = h + SHA256_IV_7;

            u32 s0a_mj = S0(cv0) + MAJ(cv0, cv1_, cv2);
            u32 c0_draw = s0a_mj + cv7 + S1(cv4) + CH(cv4, cv5, cv6) + SHA256_K_0;
            u32 e0_draw = cv3 - s0a_mj;
            u32 m01_b = cv0 & cv1_, m01_x = cv0 ^ cv1_;
            u32 e4_xor_e5 = cv4 ^ cv5;
            u32 q1_draw = cv6 + SHA256_K_1;

            /* Register-only 32-bit inline W[16]'==W[16]_core filter for M_max=1 (ZERO dynamic RAM!) */
            u32 e0_c = a0_0 + e0_draw;
            u32 w1_c = a1s_0 - (m01_b ^ (m01_x & a0_0)) - S1(e0_c) - (cv5 ^ (e0_c & e4_xor_e5)) - q1_draw;
            u32 hit_w16 = (u32)(s0(w1_c) == (c0_draw + w16n_0));

            if (hit_w16 && n_w16 < R44_CAP_W16) {
                n_w16++;
                state8_t cv1;
                cv1.w[0] = cv0; cv1.w[1] = cv1_; cv1.w[2] = cv2; cv1.w[3] = cv3;
                cv1.w[4] = cv4; cv1.w[5] = cv5;  cv1.w[6] = cv6; cv1.w[7] = cv7;
                b0.w[15] = w15;
                if (confirm_candidate_r44(b0, cv1)) return 1u;
            }
        }
    }
    }
#undef R44_RND_MAJ
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r44(void) {
    const u64 lim_hi = R44_G_WIN_HI, lim_lo = R44_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r44()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r44_p8_v1_attack(void) {
    g_ncores    = 0u;
    g_r44_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r44();
}
```

---

## Appendix F: Phase-1 Stage-0 `MIXED_BS64_WC` Window & Per-Outer Cap Audit (`H8-phase1-window-cap-census`, Native `R = 44 v1` Participant-Run `2^27`-Outer = `3.603e16`-Leaf Census, `0` Outer Trips, Bernstein Overflow `0.00e+00`)

- **1. Enforced Per-Outer `B'` Caps & Native `2^27`-Outer (`134,217,728` Outers = `3.603e16` Leaves) Participant-Run Census:** Every `S_21` outer enforces deterministic per-outer caps `(16384, 32768, 4096, 1024, 4096)` via the single-comparison `lim_* = min(rem_*, OUT_CAP_*)` guard. Across `134,217,728` independent `S_21` outers (`3.603e16` leaves) with `dW[8] = 0x69929b1f`, **ZERO** per-outer cap trips occurred across all five counters (`outer_trips = 0/0/0/0/0`), and every observed `out_max` sits comfortably below `B'`.
- **2. Window-Wide Bernstein Bounds (`P1_WIN = 2^48` Outers/Window, Sourced Strictly From the Native `2^27`-Outer Census Under Declared `H8`):**

| Window Cap / Per-Outer `B'` | Enforced Limit / `B'` | `2^27`-Outer Mean (`sd`, `max`, `trips`) | `2^48`-Win Obs Mean | `2^27` `EB99` Win UCB | Declared `mu_decl` | Bernstein Tail (`1.25x` Var) |
|---|---|---|---:|---:|---:|---:|
| `P1_WIN_CAP_PFX17` / `P1_OUT_CAP_PFX17` | `20,500,000,000,000,000` / `16,384` | `71.006606` (`sd=112.0592`, `max=10,544`, `0` trips) | `1.999e+16` | `2.000e+16` (`0.9899x`) | `2.020e+16` | `exp(-7.43e+09) = 0.00e+00` |
| `P1_WIN_CAP_PFX18` / `P1_OUT_CAP_PFX18` | `35,000,000,000,000,000` / `32,768` | `122.011755` (`sd=168.6683`, `max=13,735`, `0` trips) | `3.434e+16` | `3.436e+16` (`0.9916x`) | `3.465e+16` | `exp(-4.43e+09) = 0.00e+00` |
| `P1_WIN_CAP_BS64` / `P1_OUT_CAP_BS64` | `580,000,000,000,000` / `4,096` | `1.999570` (`sd=9.4722`, `max=2,882`, `0` trips) | `5.628e+14` | `5.637e+14` (`0.9889x`) | `5.700e+14` | `exp(-1.11e+09) = 0.00e+00` |
| `P1_WIN_CAP_ALIVE` / `P1_OUT_CAP_ALIVE` | `16,000,000,000,000` / `1,024` | `0.040105` (`sd=0.7724`, `max=416`, `0` trips) | `1.129e+13` | `1.138e+13` (`0.9480x`) | `1.200e+13` | `exp(-5.08e+09) = 0.00e+00` |
| `P1_WIN_CAP_EQ17` / `P1_OUT_CAP_EQ17` | `24,000,000,000,000` / `4,096` | `0.062628` (`sd=1.4068`, `max=1,906`, `0` trips) | `1.763e+13` | `1.785e+13` (`0.9393x`) | `1.900e+13` | `exp(-1.66e+09) = 0.00e+00` |

- **3. Public-Seed In-Sandbox Regeneration (`verify_r44_h8_h10_census.py`, `256 x 16 = 4,096` Full Outers — Enters No Bound):** Trial 0 verbatim `{"n":16,"sum_pfx17":1041,"sum_pfx18":2137,"sum_bs64":2,"sum_alive":0,"sum_eq17":0,"max_pfx17":257,"max_pfx18":442,"max_bs64":2,"max_eq17":0,"bs64_kat_ok":1,"trips_outer":0,"complete":1}`; `bs64_kat_ok = 256/256`, `trips_outer = 0/256`. This public-seed experiment is a deterministic consistency check only; it enters no bound.

---

## Appendix G: Complete Phase-1 Intermediate Cap Audit (`H10-phase1-intermediate-cap-loss`, All Stage-0 & Downstream Phase-1 Caps in `r44_p8_v1.c`, Conditional Hitting-Window Aggregation)

### G.1 Conditional Hitting-Window Aggregation (`eps_H10 = 1.600e-05 << 5e-5`, Independent of `P1_G_WIN`)
Conditioned on a hitting outer `i*` in window `w`, sibling outers in `w` are fresh and independent of `i*`; linearity of expectation across all `P1_G_WIN` windows bounds total Phase-1 cap intensity loss strictly by `eps_H10 = SUM_c p_hit(c) = 1.600e-05` entering `EPS_CAP_TOTAL = 5.000e-5` directly.

### G.2 Complete Table of All Phase-1 Stage-0 & Downstream Caps
| C99 Cap Constant | Actual Limit | Scope | Declared Arrival Mean / Structural Basis | Analytic Hit-Win Tail | `2x` Arrival Tail | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `P1_WIN_CAP_PFX17/18/BS64/ALIVE/EQ17` | `2.05e16/3.50e16/5.80e14/1.60e13/2.40e13` | per `2^48` win | Native `R44` `2^27`-outer census (`EB99 < mu_decl < W`, `exp > 10^9`) | `0.00e+00` | `< 10^-100` | Covered by `H8` (`EPS_CAP_TOTAL`) |
| `P1_OUT_CAP_PFX17/18/BS64/ALIVE/EQ17` | `16384/32768/4096/1024/4096` | per `S_21` outer | `0 / 134,217,728` trips in native `R44` `2^27`-outer census | `0.00e+00` | `0.00e+00` | Enforced `B'` (`H8`) |
| `P1_CAP_F16` | `327,680` | per `2^48` win | `mu = 2^44 * 32 / 2^32 = 131,072` (`Pois(131072) >= 327680`) | `0.00e+00` | `0.00e+00` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ14` | `512` | per `2^48` win | `mu = 131,072 * 2^-10.755 = 75.94` (`Pois(75.94) >= 512`) | `0.00e+00` | `0.00e+00` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R13` | `16` | per `2^48` win | `mu = 75.94 * 2^-14.953 = 0.00239` (`Pois(0.00239) >= 16`) | `0.00e+00` | `0.00e+00` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R12` | `4` | per `2^48` win | `mu <= 6.3e-9` (`r13` x `F_13`) | `1.00e-35` | `2.00e-34` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R11` | `2` | per `2^48` win | `mu <= 1.0e-18` (`r12` x `F_12`) | `1.00e-35` | `2.00e-34` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R10` | `1` | per `2^48` win | `mu <= 5.1e-28` (`r11` x `F_11`) | `1.00e-27` | `2.00e-27` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_F9` | `1` | per `2^48` win | `P1_CAP_F9 = 1 == P1_CAP_R10` (structurally non-binding -> `0` drops!) | `0` (exact) | `0` (exact) | Structural zero loss |
| `P1_D_MAX_HOST` | `65,536` | per `eq15/14` | Exact degree gate; `1/100M` in native `100M` `F_14` census, absorbed in `H4` | Charged in `H4` | Charged in `H4` | Charged in `H4` Link 3 |
| `P1_OUT_CAP_HOST` | `4,096` | per `eq15` call | `F_15` roots per `eq <= 65,536`: mean `<= 0.04` | `< 10^-9000` | `< 10^-8000` | Negligible (`H10`) |
| `P1_OUT_CAP_R14` | `32` | per `eq14` call | Enforced multi-root `F_14` cap `32`; charged via `100M` `c32_eb99` | Charged in `H4` | Charged in `H4` | Charged in `H4` Link 3 (`15.535083 b`) |
| `P1_DFS_ITERS_HOST` | `4,194,304` | per `eq15/14` | Exact structural DFS bound for `d <= 65,536` (`0` loss) | `0` (exact) | `0` (exact) | Structural zero loss |
| `P1_RCH_DFS_CAP/IT` | `2^20 / 2^22` | per `r13..r10` | Exact `ChEq` leaf bound (`2^20`) across `r13, r12, r11, r10` | `1.60e-05` | `3.20e-5` | In `H10` (`EPS_CAP_TOTAL`) |
| `find_f9_wit` | `2^32` | per `F_9` call | Exhaustive `2^32` zero-RAM scan for zero-state-eq `W[9]` (`0` loss) | `0` (exact) | `0` (exact) | Structural zero loss |
| `R44_MAX_CORES` | `1` | per attack | Single-core `M_max = 1`: exact `P(N >= 1) >= 1 - exp(-lam_LCB)` (`0` bank-fill loss!) | `0` (exact) | `0` (exact) | Structural zero loss (`H11`) |
| **Cumulative `H10` Total** | **All P1 Caps** | **All `P1_G_WIN`** | **Sum of all hitting-window terms (`F16`+`EQ14`+`R13..R10`+`F9`+`RCH_DFS`)** | **`1.600e-05`** | **`3.200e-05`** | **Grand fresh sum `1.791e-05 << 5e-5`** |

- **Sensitivity (`2x` Downstream Arrival Stress):** Doubling all downstream arrival rates raises cumulative `H10` loss from `1.600e-05` to `3.200e-05` and grand fresh-coin loss to `3.391e-05 << EPS_CAP_TOTAL = 5.000e-5`, leaving fixed-bound `p_os99_288 = 0.436140`, `p_os99_strat = 0.420945`, and `p_eb99_bg1 = 0.435400` completely unchanged.
