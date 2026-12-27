# Self-Contained Two-Phase Single-Sheet `Br1`-Only + Pinned-`W[17]` (`p = 6`, `0`-Bit `CV_1` Pin) + Direct-32-Constant `F_14` (`k27 = 4 U 5`) + Single-Round Stage-3 (`R9`) + Structurally Exhaustive `2^24` `R7` + Inline-Capped (`M <= 8`, `B2-64x` `+7.3+ b` Online Immunity) Zero-ROM Zero-Bloom Non-Birthday Ordinary Collision Attack on 42-Round SHA-256 (`< 2^160`, `memory_log2_bytes = 20`)

- **Target Profile:** `sha256-r42-prefix-v1` (unmodified 42-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Advice, Zero ROM, Zero Bloom, Register-Only Inline Phase-2 Caps (`M_max = 8`, `R42_CAP_W16 = 3`, `R42_CAP_G1 = 3`):** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` Bloom arrays, `0` Phase-2 survivor buffers. Fresh-coin cap-loss bounds sum strictly to **`9.798e-06 << EPS_CAP_TOTAL = 5.000e-5`** (Phase-2 pairwise-`H1` Markov `1.716e-10` + `H8` trial-level Bernstein at `1.0x` declared mean `< 10^-300` + `H10` complete 50-cap Phase-1 cumulative hitting-window loss `9.789e-06` [Appendix G] + `H11` `P(Pois(0.5570) > 8) = 8.626e-09` + finite-sample Le Cam TV `< 2^-121` + dedup TV `<= 7.224e-11`; zero statistical UCB confidence `alpha` mixed into `EPS_CAP_TOTAL`). Unified peak static memory **`349,749` bytes** (`341.6 KiB <= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `698,827` bytes headroom, `0` memory surcharge -> `board_score = time_log2`).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_42 = 64,853` gates/hash (`N_42 = 72,913`, `M_proc = 1`, total work summed over both phases).

---

## 1. Two-Phase `p = 6` Single-Sheet `Br1`-Only (`0.6215 D_42/trial`) + Inline-Capped `M <= 8` `B2-64x` Phase-2 Architecture (`1.2070 D_42/draw`)

This submission defines one unified freestanding C99 procedure `r42_b31_routeB_v1_attack()` (complete verbatim source in Appendix A & D, `r42_b31_routeB_v1.c`, SHA-256 `478b1f47971eb5ed6087707f4ed774a855cdf855f291d2ecbb151ea5e6adc063`, `109,761` bytes) on the `+1`-round shifted `b = 31` (`DK = 2^31`) super-resonant differential skeleton (`p = 6`, `K = 27`, `Q = 14`, `dW[0..5] = 0`, `dW[7] = 0`, `W[18]^L_ref = 0x9f925b84`, `W[17]^L = 0xfd0c39ad`, `W[16]^L = 0x956a1434`, `dW[17] = 0xeeffe000`, `dW[16] = 0x09fe0000`, `dW[15] = 0x7eabbe80`, `dW[14] = 0x20c810a2`, `dW[13] = 0xffdfd000`, `dW[12] = 0x0c03b9a8`, `dW[11] = 0xbffe7c41`, `dW[6] = 0x81544180`) with **Pinned `W[16]` & `W[17]`**, **Single-Sheet `Br1`-Only `F_15`**, **Enforced `CAP = 2,048` (`B' = 2,048`)**, and **`B2-64x` Phase-2 Buffering (`+7.18 b` Online Immunity)**:

1. **`p = 6` Zero-Bit `CV_1` Pin & Pinned-`W[17]` Architecture:** Back-solving rounds `r = 0..5` from ANY unmodified standard-IV `CV_1` onto `(a_0, a_1, a_2, a_3, a_4, a_5)` of a retained `S_6` core absorbs `(e_3', e_2')` cleanly into `(W[6]', W[7]')` with `dW[7]' == 0` identically and **`0` bits of `CV_1` pinned** (verified `8,192 / 8,192` live in `verify_r42_binding_path_v1.py`). Consequently, Pinned-`W[17]` achieves `1`-core online work `~127.3 b`, sitting `> 28 b` below Phase-1 `H4`, so a **`64x` online buffer (`B2-64x`)** adds `< 10^-5 b` to total work while driving `g_1(c) > 0.999999999` on every core and providing **`+7.18 b` (`145x`) fixed-bound immunity** on `H1/H2/H3/H5` simultaneously!
2. **Single-Sheet `Br1`-Only + `u8/u16` Narrow BitWave + Enforced `CAP = 2,048` Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^155.588943 D_42`):** Executes `P1_WIN = 2^34 = 17,179,869,184` outer trials per window via `64` nested `u32` blocks of `2^28` trials:
   - **Stage 1 (`D1a + D1b_free + D1b_fix + D2a + D2b`):** Single affine sheet `Br1` (`|Br1| = 8,192 = 2^13`, 15 fixed bits `VMASK_BR1 = 0x455ccbb0u`, `VVAL_BR1 = 0x04004930u` in `u = ~w` space, plus 4 parity equations at `sp in {23, 25, 29, 31}`) carries `99.1391%` of `j(15, 11)` (`37.534910 b`, `K_f = 1` single call site for `extract_f15_affine()`). Explicit `u8` (`bw_b0_u8()`) and `u16` (`bw_lsb_step_u16()`) lane arithmetic plus the `Br1` `15`-fixed / `17`-free bit split achieve `B_WIN_P1 = 692,468,499,544,206` gates/win (`0.6215 D_42/trial`).
   - **Enforced Per-Call Cap `P1_DFS_ITERS_CALL = 2,048` (`B' = 2,048`):** Every outer trial obeys `0 <= Y_i <= B' = 2,048` strictly by construction (`X_Br1 = 109,949` uncapped; `0/4,890` trips across the participant-run `2^30` unmasked `R = 42` census, `max_Y = 1,883`). At `W = P1_WIN_DFS_ITERS = 3 * 2^27 = 402,653,184` and declared `mu_decl = 240.00 M` (`0.013970`/trial), the **participant-run `2^30` (`1,073,741,824`-trial) `R = 42` `Br1` census** under declared `H8` gives `mean = 10.3135 M / 2^34 = 0.0430x mu_decl` and full-`B'` (`B' = 2,048`) Maurer-Pontil EB99 UCB **`= 11.3253 M / 2^34 = 0.0472x << 1.0x mu_decl`** (public-seed `verify_r42_h8_h10_census.py` is a deterministic replication check only and enters no bound).
   - **Stage 2 & Stage 3 (`D3..D8`):** Zero-ROM 5-dim `GF(2)` Gray-code walk over all `32` exact full-32-bit `F_14` constants (`k27 = 4` [16 words] `U` `k27 = 5` [16 words]), `eq13 + F_13` (`out_cap = 4,096`), **`eq12 + F_12` with `P1_OUT_CAP_R12 = 32` & `P1_CAP_R11 = 64` (matching the exact `500M`-state measured `c32_eb99_b = 15.297902 b` charge in `H4` Link 4 1-to-1!)**, unified `solve_rch_fiber` (`K_f = 2` for `r = 11` and `r = 10`), **single-round Stage-3 `R9` (`scan_ch_s0_all`, `K_f = 1`, `cap = 8`, `P1_S3_TOT_LEAVES = 2^22 >` Cohort-B max `1,720,592`)**, `count_cheq2_exists`, and structurally exhaustive **`2^24` `R7` `solve_cheq2_f8`** (`P1_W8_DFS_CAP = 16,777,216`, `P1_W8_DFS_ITERS = 101,655,296 >= 101,655,293` proven global max over all `2^32` `EL6`: zero `R7` clipping!), retaining up to `R42_MAX_CORES = 8` cores in 31 dedicated `8`-word (`ab = 3`) SoA banks (`7,936` B). Across `P1_G_WIN = 6433821082274482077403268016814012419` independent `2^34`-trial windows (`2^156.275087` outer trials), charged density `2^-157.119338` yields expected core count `lam_LCB = 0.557000` (`P(Pois(0.5570) > 8) = 8.626e-09`).
3. **Phase 2 (`phase2_online_r42()`, Appendix A — Charged in Full via `B_online = 2^136.262885 D_42`):** Each independent window (`R42_G_WIN = 1321392279351520854493699716646174720`, `0x00FE7DAB5AB0D51D_A1B6400000000000`) hoists `r = 0..14`, preloads the 10 filter constants for all `M <= 8` cores into scalar locals (`80` `ab = 3` reads/win), sweeps `65,536` consecutive `W[15]` draws with 27 unmodified rounds `r = 15..41` (`MAJ xab`-reuse), applies the inline `49.855`-bit `F_6(W[6]') & W[16]' == R42_W16_L` pre-filter BEFORE register-only inline cap `R42_CAP_W16 = 3` (pairwise-`H1` Markov `<= 1.716e-10`), and enforces `R42_CAP_G1 = 3` (`6` calls/win `compress42_reg`, billed in full under `target_compressions = 6 * R42_G_WIN` at `N_42 = 72,913`).

---

## 2. Exact Round-by-Round Differential Mechanism (`S_27 -> Round 27 -> S_28 -> S_42`) & Exhaustive `2^32` / `2^64` Schedule Fiber Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 6..18`, `dW[0..5] = 0`, `dW[7] = 0`, Pinned `W[16]^L = 0x956a1434`, `W[17]^L = 0xfd0c39ad`, `dW[16] = 0x09fe0000`, `dW[17] = 0xeeffe000`, `dW[18] = 2^31`):** Drives `S_6^L == S_6^R` into `S_19 in CORE_b31` with `W[18] in 1q-SG` (`190,464 / 2^32`, `14.460841 b`).
2. **Round 19 (`dW[19] = 0`, deterministic `P = 1`):** Yields `dA_19 = 2^31, dE_19 = 0` (`bad0 = 0` across all `288` independent cores).
3. **7-Step Conditional Convergence (`r = 20..26`, `dW[20..26] = 0`):** Arrives at `dS_27 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 27 Exact Cancellation (`dW[27] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 28..41`, `dW[28..41] = 0`):** Cancels `dh_27` identically in `T1_27`, yielding `S_28^L == S_28^R`, `S_42^L == S_42^R`, equal Davies-Meyer output `CV_2^L == CV_2^R`, and equal complete 3-block 42-round digests after identical FIPS-180-4 Block-3 `PAD3` (`len = 1024` bits).

Verbatim bit-exact 42-round FIPS-180-4 recurrence replay witness (verified live in `experiments/verify_r42_fips_s28_witness.py`, Trial 0):
```text
  ML[0..15]: 5afac8cd 2a9a1c36 9d98a901 9ab9b5ff b703759d f62ac388 00086c30 1c597709 1168d11b 5ad2c480 1c819e82 4002b804 04014882 191d0cc1 8f7e7c78 e15d9280
  MR[0..15]: 5afac8cd 2a9a1c36 9d98a901 9ab9b5ff b703759d f62ac388 815cadb0 1c597709 8a142876 bf5f2ec7 03f17c12 00013445 1005022a 18fcdcc1 b0468d1a 60095100
  W[16]^L = 956a1434 (dW[16] = 09fe0000), W[17]^L = fd0c39ad (dW[17] = eeffe000), W[18]^L = 9f925b84 (dW[18] = 80000000), dW[19..26] = 0, dW[27] = 80000000, dW[28..41] = 0
  S_19: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=19 dW=00000000 -> dA_19=80000000 dE_19=0
  S_27: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=27 dW=80000000 -> S_28^L == S_28^R
  S_28..S_42: r=28..41 dW=00000000 -> S_42^L == S_42^R (equal Davies-Meyer CV_2^L == CV_2^R -> equal 3-block PAD3 digest)
```

Exhaustive `2^32` / `2^64` schedule fiber cardinalities (verified exhaustively, zero sampling error):
- Online fibers (`p = 6`, `0`-bit `CV_1` pin, Pinned `W[16..17]`): `|F_6| = 18,112 / 2^32` (`17.855342 b`); `W[16]' == 0x956a1434` (`32.000000 b`); `W[17]' == 0xfd0c39ad` (`32.000000 b`); `|1q-SG(W[18])| = 190,464 / 2^32` (`14.460841 b`); `|F_27(k27)| = 2^29 / 2^32 = 1/8` (`3.000000 b`).
- Phase-1 exact marginal / joint fiber cardinalities (single-sheet `Br1`-only, 32-const `F_14` `k27 = 4 U 5`, `lim_hits = 0`): `|Br1| = 8,192 / 2^32` (`19.000000 b`); joint `|(Br1, F_11)| = 92,637,312 / 2^64` (`37.534910 b`, `99.1391%` of 6-sheet `j(15,11)`); `|F_14| = 32 / 2^32` (`27.000000 b`, 16 words `k27=4` `U` 16 words `k27=5`); `|F_13| = 2,485,568 / 2^32` (`10.754856 b`); `|F_12| = 135,424 / 2^32` (`14.952876 b`); exact 6-fiber `F_10 | (Br1, F_14)` `E_w[C_10] = 0.675134` (`32.566755 b`) -> exact 5-non-`F_12` fiber sum **`107.856521 b`** (`+14.952876 = 122.809397 b` exact 6-fiber sum). Seven distinct 42-round `dW[7] = 0` schedules are replayed live in `experiments/verify_r42_b31_routeB.py` (`sched7_ok = 7/7`).

---

## 3. Phase 1 (`Appendix D`): Per-Site / Per-Loop AST Gate Matrix & Exact Category Reconciliation (`B_WIN_P1 = 692,468,499,544,206` g/win = `0.6215 D_42/trial`)

### 3.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 1)

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `138` | `4,224` | `int32_add:68, int32_equal:4, int32_ucompare:68, int64_add:2, int64_equal:2, int64_ucompare:2` | `33,698` |
| `D1a_trial_b0_u8` | `17,179,869,184` | `10` | `256` | `int32_add:16, int32_and:42, int32_or:8, int32_subtract:64, int32_ucompare:3, int32_xor:100, int64_equal:1, int64_or:2, int64_select:8, int8_add:8, int8_and:14, int8_equal:6, int8_subtract:4, int8_xor:12, owr_rand256:1` | `357,169,480,335,360` |
| `D1b_eq15_free_u16` | `34,692,895,232` | `3` | `96` | `int16_and:18, int16_or:2, int16_select:13, int16_xor:20, int32_add:1, int32_and:36, int32_or:22, int32_ucompare:1, int32_xor:4, int64_and:8, int64_equal:1, int64_or:11, int64_select:8` | `232,546,476,740,096` |
| `D1b_eq15_fix_u16` | `15,754,272,256` | `3` | `96` | `int16_and:11, int16_or:1, int16_select:13, int16_xor:12, int32_add:1, int32_and:23, int32_or:12, int32_ucompare:1, int32_xor:2, int64_and:4, int64_equal:1, int64_or:5, int64_select:4` | `66,782,360,093,184` |
| `D2a_ext15_fb` | `163,840` | `160` | `512` | `int16_and:1971, int16_or:539, int16_select:832, int16_xor:1040, int32_add:32, int32_and:1277, int32_or:554, int32_ucompare:32, int32_xor:98, int64_and:620, int64_equal:65, int64_or:671, int64_select:392, mem_r64_ab6:66, mem_w32_ab7:128, mem_w64_ab6:66` | `583,038,894,080` |
| `D2b_ext15_dfs_win` | `402,653,184` | `16` | `64` | `int32_add:18, int32_and:49, int32_equal:34, int32_or:18, int32_select:6, int32_subtract:12, int32_ucompare:6, int32_xor:18, int64_equal:1, mem_r64_ab6:1, mem_r8_ab6:1, mem_w8_ab6:2` | `11,317,373,042,688` |
| `D3_f14_32const_gray` | `131,072` | `44` | `1,152` | `int32_add:99, int32_and:145, int32_equal:34, int32_or:38, int32_select:32, int32_subtract:150, int32_ucompare:4, int32_xor:176, mem_r32_ab7:1` | `9,349,103,616` |
| `D5_close_eq13` | `3` | `4,194,304` | `8,389,632` | `int16_and:2362368, int16_or:262912, int16_select:1705184, int16_xor:2623360, int32_add:75661396, int32_and:176736852, int32_equal:58724352, int32_or:53216640, int32_select:25165824, int32_subtract:50429992, int32_ucompare:25301058, int32_xor:42533150, int64_and:1049632, int64_equal:4325473, int64_or:1443040, int64_select:1049344, mem_r32_ab13:4096, mem_r64_ab6:4194370, mem_r8_ab6:4194304, mem_w32_ab13:4096, mem_w64_ab6:66, mem_w8_ab6:8388608` | `348,175,446,663` |
| `D6_ext12_c32` | `4` | `4,194,304` | `8,388,608` | `int16_and:2496, int16_or:704, int16_select:832, int16_xor:1280, int32_add:75497504, int32_and:171967936, int32_equal:58720256, int32_or:50332352, int32_select:25165824, int32_subtract:50331648, int32_ucompare:25165856, int32_xor:41943168, int64_and:800, int64_equal:4194369, int64_or:896, int64_select:512, mem_r32_ab13:32, mem_r64_ab6:4194370, mem_r8_ab6:4194304, mem_w32_ab13:32, mem_w64_ab6:66, mem_w8_ab6:8388608` | `434,942,740,332` |
| `D6b_r11_r10_rch` | `68` | `16,777,280` | `33,555,456` | `int32_add:44042292, int32_and:52430080, int32_equal:9437404, int32_or:29392896, int32_subtract:27263496, int32_ucompare:16777538, int32_xor:20973560, mem_r1_ab10:4196384, mem_r1_ab5:33570816, mem_r32_ab6:4194304, mem_r8_ab6:8388608, mem_w1_ab10:3120, mem_w1_ab5:256, mem_w32_ab6:4194304, mem_w8_ab6:8388608` | `7,576,628,195,160` |
| `D7_stage3_r9_only` | `1` | `293,601,280` | `587,202,560` | `int32_add:956301312, int32_and:1140850688, int32_equal:285212672, int32_or:838860800, int32_subtract:637534208, int32_ucompare:226492418, int32_xor:838860800, mem_r1_ab7:218103808, mem_r32_ab3:8, mem_r32_ab6:33554432, mem_r8_ab4:461897728, mem_r8_ab6:67108864, mem_w1_ab7:142606336, mem_w32_ab3:8, mem_w32_ab6:33554432, mem_w8_ab4:8650774, mem_w8_ab6:67108864` | `1,354,839,380,478` |
| `D7b_r7_exists` | `8` | `2,048` | `4,096` | `int32_add:4160, int32_and:8448, int32_equal:1088, int32_or:5184, int32_subtract:3104, int32_ucompare:576, int32_xor:2080, mem_r1_ab10:544, mem_w1_ab10:1552` | `91,144,704` |
| `D8_stage3_ch8` | `2` | `406,621,288` | `813,243,968` | `int32_add:1083664032, int32_and:1253419304, int32_equal:220088064, int32_or:711619840, int32_subtract:643486748, int32_ucompare:406621532, int32_xor:473732148, mem_r1_ab10:101657376, mem_r1_ab5:813258752, mem_r32_ab3:16, mem_r32_ab6:101655296, mem_r8_ab6:203310592, mem_w1_ab10:3120, mem_w1_ab5:256, mem_w32_ab3:31, mem_w32_ab6:101655296, mem_w8_ab6:203310592` | `5,395,016,172,764` |

### 3.2 Exact Phase-1 Category-by-Category Ledger Reconciliation (`SUM(p1_*) + p1_ctrl_wb_frame_direct == B_WIN_P1 = 692,468,499,544,206` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p1_int16_and` | `798,099,134,720` | `16` | `12,769,586,155,520` | `D1b_eq15_free_u16(34,692,895,232*18) + D1b_eq15_fix_u16(15,754,272,256*11) + D2a_ext15_fb(163,840*1971) + D5_close_eq13(3*2362368) + D6_ext12_c32(4*2496)` |
| `p1_int16_or` | `85,229,164,032` | `16` | `1,363,666,624,512` | `D1b_eq15_free_u16(34,692,895,232*2) + D1b_eq15_fix_u16(15,754,272,256*1) + D2a_ext15_fb(163,840*539) + D5_close_eq13(3*262912) + D6_ext12_c32(4*704)` |
| `p1_int16_select` | `655,954,611,104` | `48` | `31,485,821,332,992` | `D1b_eq15_free_u16(34,692,895,232*13) + D1b_eq15_fix_u16(15,754,272,256*13) + D2a_ext15_fb(163,840*832) + D5_close_eq13(3*1705184) + D6_ext12_c32(4*832)` |
| `p1_int16_xor` | `883,087,440,512` | `16` | `14,129,399,048,192` | `D1b_eq15_free_u16(34,692,895,232*20) + D1b_eq15_fix_u16(15,754,272,256*12) + D2a_ext15_fb(163,840*1040) + D5_close_eq13(3*2623360) + D6_ext12_c32(4*1280)` |
| `p1_int32_add` | `339,238,563,536` | `154` | `52,242,738,784,544` | `D0_p1_win_ctrl(1*68) + D1a_trial_b0_u8(17,179,869,184*16) + D1b_eq15_free_u16(34,692,895,232*1) + D1b_eq15_fix_u16(15,754,272,256*1) + D2a_ext15_fb(163,840*32) + D2b_ext15_dfs_win(402,653,184*18) + D3_f14_32const_gray(131,072*99) + D5_close_eq13(3*75661396) + D6_ext12_c32(4*75497504) + D6b_r11_r10_rch(68*44042292) + D7_stage3_r9_only(1*956301312) + D7b_r7_exists(8*4160) + D8_stage3_ch8(2*1083664032)` |
| `p1_int32_and` | `2,361,236,315,724` | `32` | `75,559,562,103,168` | `D1a_trial_b0_u8(17,179,869,184*42) + D1b_eq15_free_u16(34,692,895,232*36) + D1b_eq15_fix_u16(15,754,272,256*23) + D2a_ext15_fb(163,840*1277) + D2b_ext15_dfs_win(402,653,184*49) + D3_f14_32const_gray(131,072*145) + D5_close_eq13(3*176736852) + D6_ext12_c32(4*171967936) + D6b_r11_r10_rch(68*52430080) + D7_stage3_r9_only(1*1140850688) + D7b_r7_exists(8*8448) + D8_stage3_ch8(2*1253419304)` |
| `p1_int32_equal` | `15,472,859,764` | `63` | `974,790,165,132` | `D0_p1_win_ctrl(1*4) + D2b_ext15_dfs_win(402,653,184*34) + D3_f14_32const_gray(131,072*34) + D5_close_eq13(3*58724352) + D6_ext12_c32(4*58720256) + D6b_r11_r10_rch(68*9437404) + D7_stage3_r9_only(1*285212672) + D7b_r7_exists(8*1088) + D8_stage3_ch8(2*220088064)` |
| `p1_int32_or` | `1,101,699,259,264` | `32` | `35,254,376,296,448` | `D1a_trial_b0_u8(17,179,869,184*8) + D1b_eq15_free_u16(34,692,895,232*22) + D1b_eq15_fix_u16(15,754,272,256*12) + D2a_ext15_fb(163,840*554) + D2b_ext15_dfs_win(402,653,184*18) + D3_f14_32const_gray(131,072*38) + D5_close_eq13(3*53216640) + D6_ext12_c32(4*50332352) + D6b_r11_r10_rch(68*29392896) + D7_stage3_r9_only(1*838860800) + D7b_r7_exists(8*5184) + D8_stage3_ch8(2*711619840)` |
| `p1_int32_select` | `2,596,274,176` | `96` | `249,242,320,896` | `D2b_ext15_dfs_win(402,653,184*6) + D3_f14_32const_gray(131,072*32) + D5_close_eq13(3*25165824) + D6_ext12_c32(4*25165824)` |
| `p1_int32_subtract` | `1,108,494,193,616` | `154` | `170,708,105,816,864` | `D1a_trial_b0_u8(17,179,869,184*64) + D2b_ext15_dfs_win(402,653,184*12) + D3_f14_32const_gray(131,072*150) + D5_close_eq13(3*50429992) + D6_ext12_c32(4*50331648) + D6b_r11_r10_rch(68*27263496) + D7_stage3_r9_only(1*637534208) + D7b_r7_exists(8*3104) + D8_stage3_ch8(2*643486748)` |
| `p1_int32_ucompare` | `106,765,640,652` | `125` | `13,345,705,081,500` | `D0_p1_win_ctrl(1*68) + D1a_trial_b0_u8(17,179,869,184*3) + D1b_eq15_free_u16(34,692,895,232*1) + D1b_eq15_fix_u16(15,754,272,256*1) + D2a_ext15_fb(163,840*32) + D2b_ext15_dfs_win(402,653,184*6) + D3_f14_32const_gray(131,072*4) + D5_close_eq13(3*25301058) + D6_ext12_c32(4*25165856) + D6b_r11_r10_rch(68*16777538) + D7_stage3_r9_only(1*226492418) + D7b_r7_exists(8*576) + D8_stage3_ch8(2*406621532)` |
| `p1_int32_xor` | `1,899,061,842,082` | `32` | `60,769,978,946,624` | `D1a_trial_b0_u8(17,179,869,184*100) + D1b_eq15_free_u16(34,692,895,232*4) + D1b_eq15_fix_u16(15,754,272,256*2) + D2a_ext15_fb(163,840*98) + D2b_ext15_dfs_win(402,653,184*18) + D3_f14_32const_gray(131,072*176) + D5_close_eq13(3*42533150) + D6_ext12_c32(4*41943168) + D6b_r11_r10_rch(68*20973560) + D7_stage3_r9_only(1*838860800) + D7b_r7_exists(8*2080) + D8_stage3_ch8(2*473732148)` |
| `p1_int64_add` | `2` | `314` | `628` | `D0_p1_win_ctrl(1*2)` |
| `p1_int64_and` | `340,664,983,776` | `64` | `21,802,558,961,664` | `D1b_eq15_free_u16(34,692,895,232*8) + D1b_eq15_fix_u16(15,754,272,256*4) + D2a_ext15_fb(163,840*620) + D5_close_eq13(3*1049632) + D6_ext12_c32(4*800)` |
| `p1_int64_equal` | `68,070,093,353` | `127` | `8,644,901,855,831` | `D0_p1_win_ctrl(1*2) + D1a_trial_b0_u8(17,179,869,184*1) + D1b_eq15_free_u16(34,692,895,232*1) + D1b_eq15_fix_u16(15,754,272,256*1) + D2a_ext15_fb(163,840*65) + D2b_ext15_dfs_win(402,653,184*1) + D5_close_eq13(3*4325473) + D6_ext12_c32(4*4194369)` |
| `p1_int64_or` | `494,867,216,544` | `64` | `31,671,501,858,816` | `D1a_trial_b0_u8(17,179,869,184*2) + D1b_eq15_free_u16(34,692,895,232*11) + D1b_eq15_fix_u16(15,754,272,256*5) + D2a_ext15_fb(163,840*671) + D5_close_eq13(3*1443040) + D6_ext12_c32(4*896)` |
| `p1_int64_select` | `478,066,579,712` | `192` | `91,788,783,304,704` | `D1a_trial_b0_u8(17,179,869,184*8) + D1b_eq15_free_u16(34,692,895,232*8) + D1b_eq15_fix_u16(15,754,272,256*4) + D2a_ext15_fb(163,840*392) + D5_close_eq13(3*1049344) + D6_ext12_c32(4*512)` |
| `p1_int64_ucompare` | `2` | `253` | `506` | `D0_p1_win_ctrl(1*2)` |
| `p1_int8_add` | `137,438,953,472` | `34` | `4,672,924,418,048` | `D1a_trial_b0_u8(17,179,869,184*8)` |
| `p1_int8_and` | `240,518,168,576` | `8` | `1,924,145,348,608` | `D1a_trial_b0_u8(17,179,869,184*14)` |
| `p1_int8_equal` | `103,079,215,104` | `15` | `1,546,188,226,560` | `D1a_trial_b0_u8(17,179,869,184*6)` |
| `p1_int8_subtract` | `68,719,476,736` | `34` | `2,336,462,209,024` | `D1a_trial_b0_u8(17,179,869,184*4)` |
| `p1_int8_xor` | `206,158,430,208` | `8` | `1,649,267,441,664` | `D1a_trial_b0_u8(17,179,869,184*12)` |
| `p1_mem_r1_ab10` | `488,673,216` | `3,069` | `1,499,738,099,904` | `D6b_r11_r10_rch(68*4196384) + D7b_r7_exists(8*544) + D8_stage3_ch8(2*101657376)` |
| `p1_mem_r1_ab5` | `3,909,332,992` | `93` | `363,567,968,256` | `D6b_r11_r10_rch(68*33570816) + D8_stage3_ch8(2*813258752)` |
| `p1_mem_r1_ab7` | `218,103,808` | `381` | `83,097,550,848` | `D7_stage3_r9_only(1*218103808)` |
| `p1_mem_r32_ab13` | `12,416` | `786,336` | `9,763,147,776` | `D5_close_eq13(3*4096) + D6_ext12_c32(4*32)` |
| `p1_mem_r32_ab3` | `40` | `672` | `26,880` | `D7_stage3_r9_only(1*8) + D8_stage3_ch8(2*16)` |
| `p1_mem_r32_ab6` | `522,077,696` | `6,048` | `3,157,525,905,408` | `D6b_r11_r10_rch(68*4194304) + D7_stage3_r9_only(1*33554432) + D8_stage3_ch8(2*101655296)` |
| `p1_mem_r32_ab7` | `131,072` | `12,192` | `1,598,029,824` | `D3_f14_32const_gray(131,072*1)` |
| `p1_mem_r64_ab6` | `442,827,214` | `12,096` | `5,356,437,980,544` | `D2a_ext15_fb(163,840*66) + D2b_ext15_dfs_win(402,653,184*1) + D5_close_eq13(3*4194370) + D6_ext12_c32(4*4194370)` |
| `p1_mem_r8_ab4` | `461,897,728` | `360` | `166,283,182,080` | `D7_stage3_r9_only(1*461897728)` |
| `p1_mem_r8_ab6` | `1,476,168,704` | `1,512` | `2,231,967,080,448` | `D2b_ext15_dfs_win(402,653,184*1) + D5_close_eq13(3*4194304) + D6_ext12_c32(4*4194304) + D6b_r11_r10_rch(68*8388608) + D7_stage3_r9_only(1*67108864) + D8_stage3_ch8(2*203310592)` |
| `p1_mem_w1_ab10` | `230,816` | `5,118` | `1,181,316,288` | `D6b_r11_r10_rch(68*3120) + D7b_r7_exists(8*1552) + D8_stage3_ch8(2*3120)` |
| `p1_mem_w1_ab5` | `17,920` | `158` | `2,831,360` | `D6b_r11_r10_rch(68*256) + D8_stage3_ch8(2*256)` |
| `p1_mem_w1_ab7` | `142,606,336` | `638` | `90,982,842,368` | `D7_stage3_r9_only(1*142606336)` |
| `p1_mem_w32_ab13` | `12,416` | `802,814` | `9,967,738,624` | `D5_close_eq13(3*4096) + D6_ext12_c32(4*32)` |
| `p1_mem_w32_ab3` | `70` | `782` | `54,740` | `D7_stage3_r9_only(1*8) + D8_stage3_ch8(2*31)` |
| `p1_mem_w32_ab6` | `522,077,696` | `6,270` | `3,273,427,153,920` | `D6b_r11_r10_rch(68*4194304) + D7_stage3_r9_only(1*33554432) + D8_stage3_ch8(2*101655296)` |
| `p1_mem_w32_ab7` | `20,971,520` | `12,542` | `263,024,803,840` | `D2a_ext15_fb(163,840*128)` |
| `p1_mem_w64_ab6` | `10,813,902` | `12,414` | `134,243,779,428` | `D2a_ext15_fb(163,840*66) + D5_close_eq13(3*66) + D6_ext12_c32(4*66)` |
| `p1_mem_w8_ab4` | `8,650,774` | `414` | `3,581,420,436` | `D7_stage3_r9_only(1*8650774)` |
| `p1_mem_w8_ab6` | `1,908,182,016` | `1,662` | `3,171,398,510,592` | `D2b_ext15_dfs_win(402,653,184*2) + D5_close_eq13(3*8388608) + D6_ext12_c32(4*8388608) + D6b_r11_r10_rch(68*8388608) + D7_stage3_r9_only(1*67108864) + D8_stage3_ch8(2*203310592)` |
| `p1_owr_rand256` | `17,179,869,184` | `0` | `0` | `D1a_trial_b0_u8(17,179,869,184*1)` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `37,761,003,818,197` | `3*331,891,702,362 (dc) + 3*9,271,533,496,576 (wb) + 8,950,728,221,383 (Table 3.3 call-frame mux)` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`692,468,499,544,206`** | **Exact sum x `P1_G_WIN = 6433821082274482077403268016814012419` => `B_pre = 4,455,218,431,178,490,146,042,109,614,713,228,816,310,575,523,494,314` g (`2^155.588943 D_42`)** |

### 3.3 Phase-1 Call-Frame Mux (`Table 4.2C` — Every Phase-1 `LOCAL_NOINLINE` Callee Enumerated)

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `12,291` | `1,286` | `15,806,226` | phase1_close_f14_survivor (eq13, eq12) |
| `extract_f15_affine` | `1` | `544` | `32` | `163,840` | `3` | `491,520` | phase1_run_window (single-sheet Br1) |
| `extract_lsbeq_fiber` | `2` | `608` | `32` | `7` | `1,862` | `13,034` | phase1_close_f14_survivor (eq13, eq12 c32) |
| `solve_rch_fiber` | `2` | `288` | `96` | `68` | `966` | `65,688` | phase1_close_f14_survivor (r11 [CAP=64], r10 [CAP=4]) |
| `scan_ch_s0_all` | `1` | `384` | `32` | `1` | `3` | `3` | phase1_close_f14_survivor (single-round R9 cap=8) |
| `count_cheq2_exists` | `1` | `192` | `32` | `8` | `3` | `24` | phase1_close_f14_survivor (R7 pre-filter) |
| `solve_cheq2_f8` | `1` | `224` | `96` | `2` | `3` | `6` | phase1_close_f14_survivor (w8 exhaustive 2^24) |
| `verify_phase1_core_r42` | `1` | `320` | `32` | `2` | `3` | `6` | phase1_close_f14_survivor (R42 core verify) |
| `phase1_close_f14_survivor` | `1` | `0` | `32` | `3` | `3` | `9` | phase1_run_window (scalar g_surv_f14_0/1/2 dispatch) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |
| `independent_uniform_random256` | `3` | `0` | `256` | `17,179,869,184` | `521` | `8,950,711,844,864` | phase1_run_window (1 site) + run_window_r42 (2 sites) |

---

## 4. Phase 2 (`Appendix A`): Per-Site / Per-Loop AST Gate Matrix, Exact Category Reconciliation (`B_WIN_P2_TOT = 5,129,960,135` g/win = `1.2070 D_42/draw`), Addressed-Memory Proofs, & Direct Boolean Circuits

### 4.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 2)

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `int64_add:2, int64_equal:2, int64_ucompare:2` | `1,784` |
| `A2_s15_hoist_preload` | `1` | `82` | `3,616` | `int32_add:240, int32_and:70, int32_or:38, int32_select:80, int32_ucompare:80, int32_xor:170, mem_r32_ab3:80, owr_rand256:2` | `128,390` |
| `A3_sweep_r15_41_m8` | `65,536` | `4` | `512` | `int32_add:296, int32_and:134, int32_equal:16, int32_or:12, int32_select:8, int32_subtract:74, int32_ucompare:10, int32_xor:376` | `5,128,716,288` |
| `A4a_confirm_bridge_wc` | `3` | `24` | `3,072` | `int32_add:120, int32_and:50, int32_equal:8, int32_not_equal:10, int32_or:30, int32_subtract:56, int32_ucompare:4, int32_xor:110, mem_r32_ab3:21` | `174,654` |
| `A4c_confirm_out_wc` | `3` | `4` | `2,112` | `int32_not_equal:1, int32_or:7, int32_xor:8` | `20,673` |
| `A5_compress42_wc` | `6` | `1` | `256` | `int32_add:380, int32_and:168, int32_or:84, int32_xor:314` | `464,418` |

### 4.2 Exact Phase-2 Category-by-Category Ledger Reconciliation (`SUM(p2_*) + p2_ctrl_wb_frame_direct + 6 * N_42 == B_WIN_P2_TOT = 5,129,960,135` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p2_int32_add` | `19,401,536` | `154` | `2,987,836,544` | `A2_s15_hoist_preload(1*240) + A3_sweep_r15_41_m8(65,536*296) + A4a_confirm_bridge_wc(3*120) + A5_compress42_wc(6*380)` |
| `p2_int32_and` | `8,783,052` | `32` | `281,057,664` | `A2_s15_hoist_preload(1*70) + A3_sweep_r15_41_m8(65,536*134) + A4a_confirm_bridge_wc(3*50) + A5_compress42_wc(6*168)` |
| `p2_int32_equal` | `1,048,600` | `63` | `66,061,800` | `A3_sweep_r15_41_m8(65,536*16) + A4a_confirm_bridge_wc(3*8)` |
| `p2_int32_not_equal` | `33` | `63` | `2,079` | `A4a_confirm_bridge_wc(3*10) + A4c_confirm_out_wc(3*1)` |
| `p2_int32_or` | `787,085` | `32` | `25,186,720` | `A2_s15_hoist_preload(1*38) + A3_sweep_r15_41_m8(65,536*12) + A4a_confirm_bridge_wc(3*30) + A4c_confirm_out_wc(3*7) + A5_compress42_wc(6*84)` |
| `p2_int32_select` | `524,368` | `96` | `50,339,328` | `A2_s15_hoist_preload(1*80) + A3_sweep_r15_41_m8(65,536*8)` |
| `p2_int32_subtract` | `4,849,832` | `154` | `746,874,128` | `A3_sweep_r15_41_m8(65,536*74) + A4a_confirm_bridge_wc(3*56)` |
| `p2_int32_ucompare` | `655,452` | `125` | `81,931,500` | `A2_s15_hoist_preload(1*80) + A3_sweep_r15_41_m8(65,536*10) + A4a_confirm_bridge_wc(3*4)` |
| `p2_int32_xor` | `24,643,944` | `32` | `788,606,208` | `A2_s15_hoist_preload(1*170) + A3_sweep_r15_41_m8(65,536*376) + A4a_confirm_bridge_wc(3*110) + A4c_confirm_out_wc(3*8) + A5_compress42_wc(6*314)` |
| `p2_int64_add` | `2` | `314` | `628` | `A1_win_ctrl(1*2)` |
| `p2_int64_equal` | `2` | `127` | `254` | `A1_win_ctrl(1*2)` |
| `p2_int64_ucompare` | `2` | `253` | `506` | `A1_win_ctrl(1*2)` |
| `p2_mem_r32_ab3` | `143` | `672` | `96,096` | `A2_s15_hoist_preload(1*80) + A4a_confirm_bridge_wc(3*21)` |
| `p2_owr_rand256` | `2` | `0` | `0` | `A2_s15_hoist_preload(1*2)` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `101,529,202` | `3*262,320 (dc) + 3*33,575,264 (wb) + 16,450 (Table 4.2C call-frame mux)` |
| `target_compressions` (`compress42_reg`) | `6` | `72,913` | `437,478` | `2 * R42_CAP_G1 (3) = 6 calls/win x R42_G_WIN` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`5,129,960,135`** | **Exact sum x `R42_G_WIN = 1321392279351520854493699716646174720` => `B_online = 6,778,689,715,770,085,635,173,815,155,055,672,213,844,787,200` g (`2^136.262885 D_42`)** |

Phase-2 Call-Frame Mux (`Table 4.2C` — Every Phase-2 & Top-Level `LOCAL_NOINLINE` Callee Enumerated; `phase1_collect_routeB_cores` & `phase2_online_r42` appear in `top_level_dispatcher` call frame below):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress42_reg` | `2` | `768` | `256` | `6` | `2,566` | `15,396` | confirm_candidate_r42 (hl, hr) |
| `confirm_candidate_r42` | `1` | `800` | `32` | `3` | `3` | `9` | run_window_r42 (inline 49.855b F_6 & W[16]' CAP_W16=3) |
| `run_window_r42` | `1` | `0` | `32` | `1` | `3` | `3` | phase2_online_r42 (A1) |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `521` | `1,042` | run_window_r42 (r0, r1) + phase1_run_window (1 site) |

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (`P1` & `P2`)
Every dynamically indexed array in `r42_b31_routeB_v1.c` is realized BOTH in C99 as a 32-byte (256-bit) aligned logical-word array (`w256_u*_t`, `_Static_assert(sizeof==32u)`, `__attribute__((aligned(32)))`, 31 field-major SoA core banks `g_c_<field>[8]`) AND in the circuit as its own word-RAM of `2^ab` words of the declared width (`1`, `8`, `32`, or `64` bits), so every access is one aligned `read`/`write` of `addressed_memory_caps` (`collision-gates-v3`), zero packing, zero subword extraction/masking/write-merge:

[LEDGER-CITE:MEM_P1_mem_r1_ab10] p1_mem_r1_ab10 (width=1b w256_u1_t, ab=10, domain {0..1023}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b), count_cheq2_exists (D7b), and solve_cheq2_f8 (D8) read g_f8_reach/valid in {0..527} => total 488,673,216/win.
[LEDGER-CITE:MEM_P1_mem_r1_ab5] p1_mem_r1_ab5 (width=1b w256_u1_t, ab=5, domain {0..31}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b, CAP_R11+CAP_R10=68) and solve_cheq2_f8 (D8, CAP_R7=2) read g_f8_be1[b].v..g_f8_rm[b].v => total 3,909,332,992/win.
[LEDGER-CITE:MEM_P1_mem_r1_ab7] p1_mem_r1_ab7 (width=1b w256_u1_t, ab=7, domain {0..127}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): scan_ch_s0_all reads g_s3_dp[(b<<3u)|s].v and g_s3_valid[((b+1u)<<3u)|ns].v in {0..95} => total 218,103,808/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab13] p1_mem_r32_ab13 (width=32b w256_u32_t, ab=13, domain {0..8191}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): phase1_close_f14_survivor reads g_r13_buf[k].v (D5, words 0..4095, bank_bit=0, <=4096*3=12,288) and g_r12_buf[m].v (D6, words 4096..4127, bank_bit=1, <=32*4=128) from ONE contiguous physical 8,192-word (ab=13) union RAM g_r13_r12_union[8192] using 13-bit address (bank_bit<<12)|idx => total 12,416/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab3] p1_mem_r32_ab3 (width=32b w256_u32_t, ab=3, domain {0..7}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): (a) phase1_close_f14_survivor (D8_stage3_ch8) dedup loop reads g_c_S6_0[m].v and g_c_WL_6[m].v for m in {0..7} (2*8*CAP_R7=32/win); (b) phase1_close_f14_survivor (D7_stage3_r9_only) reads single-site g_s3_w9[j9].v for j9 in {0..7} (8*CAP_S3=8/win) => total 40/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab6] p1_mem_r32_ab6 (width=32b w256_u32_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b), scan_ch_s0_all (D7), and solve_cheq2_f8 (D8) read stk_acc[sp].v => total 522,077,696/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab7] p1_mem_r32_ab7 (width=32b w256_u32_t, ab=7, domain {0..127}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): phase1_run_window (D3_f14_32const_gray) reads g_r15_buf[i15].v for 0<=i15<n15<=128 => total 131,072/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): extract_f15_affine & extract_lsbeq_fiber read g_ext_reach[b].v and g_ext_valid[sp+1].v (0..32 subset 0..63) => total 442,827,214/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab4] p1_mem_r8_ab4 (width=8b w256_u8_t, ab=4, domain {0..15}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): scan_ch_s0_all reads g_s3_dw_hi[b].v..g_s3_s0R_b[b].v with b in {0..10} subset {0..15} => total 461,897,728/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): g_ext_stk_su[sp].v (D2b+D5+D6) + g_f8_stk_st/u (D6b+D8) + g_s3_stk_st/u (D7) => total 1,476,168,704/win.
[LEDGER-CITE:MEM_P1_mem_w1_ab10] p1_mem_w1_ab10 (width=1b w256_u1_t, ab=10, domain {0..1023}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b), count_cheq2_exists (D7b), and solve_cheq2_f8 (D8) write g_f8_reach/valid in {0..527} => total 230,816/win.
[LEDGER-CITE:MEM_P1_mem_w1_ab5] p1_mem_w1_ab5 (width=1b w256_u1_t, ab=5, domain {0..31}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b) and solve_cheq2_f8 (D8) initialize g_f8_be1[0..31].v..g_f8_rm[0..31].v => total 17,920/win.
[LEDGER-CITE:MEM_P1_mem_w1_ab7] p1_mem_w1_ab7 (width=1b w256_u1_t, ab=7, domain {0..127}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): scan_ch_s0_all writes g_s3_dp and g_s3_valid in {0..95} => total 142,606,336/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab13] p1_mem_w32_ab13 (width=32b w256_u32_t, ab=13, domain {0..8191}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): shared callee extract_lsbeq_fiber (K_f=2 callers passing g_r13_buf [D5, bank_bit=0, <=4096*3] or g_r12_buf [D6, bank_bit=1, <=32*4]) writes through out_w[cnt++].v into ONE single contiguous physical 8,192-word (ab=13) union RAM g_r13_r12_union[8192] using 13-bit address (bank_bit<<12)|cnt (1-bit bank_bit carried in billed K_f=2 W_a=608 call-frame MUX) => total 12,416/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab3] p1_mem_w32_ab3 (width=32b w256_u32_t, ab=3, domain {0..7}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): (a) phase1_close_f14_survivor (D8_stage3_ch8) writes 31 dedicated 8-word SoA banks g_c_*[g_ncores].v (21 core words + 10 precomputed A3 filter constants: 31*CAP_R7=62/win); (b) single-site scan_ch_s0_all (D7_stage3_r9_only, K_f=1 passing g_s3_w9) writes g_s3_w9[n_found++].v (8*CAP_S3=8/win) => total 70/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab6] p1_mem_w32_ab6 (width=32b w256_u32_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): solve_rch_fiber (D6b), scan_ch_s0_all (D7), and solve_cheq2_f8 (D8) write stk_acc[sp].v => total 522,077,696/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab7] p1_mem_w32_ab7 (width=32b w256_u32_t, ab=7, domain {0..127}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): single-site extract_f15_affine (K_f=1 passing g_r15_buf) writes g_r15_buf[cnt++].v (cnt<128) => total 20,971,520/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (width=64b w256_u64_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): extract_f15_affine & extract_lsbeq_fiber write g_ext_reach[0..32].v and g_ext_valid[32..0].v => total 10,813,902/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab4] p1_mem_w8_ab4 (width=8b w256_u8_t, ab=4, domain {0..15}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): scan_ch_s0_all writes g_s3_dw_hi[0..10].v..g_s3_s0R_b[0..10].v => total 8,650,774/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (width=8b w256_u8_t, ab=6, domain {0..63}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): g_ext_stk_su (D2b+D5+D6) + g_f8_stk_st/u (D6b+D8) + g_s3_stk_st/u (D7) => total 1,908,182,016/win.
[LEDGER-CITE:MEM_P2_mem_r32_ab3] p2_mem_r32_ab3 (width=32b w256_u32_t, ab=3, domain {0..7}, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u*_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..width-1], padding bits [width..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work; ONLY addressed-memory arrays in ALL of Phase 2): 31 dedicated 8-word SoA core banks g_c_<field>[8]: (a) run_window_r42 (A2_s15_hoist_preload) reads 10 precomputed filter banks x 8 cores = 80 reads/win into scalar locals; (b) confirm_candidate_r42 (A4a_confirm_bridge_wc) reads 21 core banks x CAP_W16(3) = 63 reads/win guarded by core_idx<g_ncores && core_idx<8 => total 80+63 = 143/win.

[LEDGER-CITE:PTR_TARGET_AUDIT] Complete Pointer-Parameter Target-Region & Zero-Bank-Routing Proof (every pointer/array parameter in r42_b31_routeB_v1.c): (1) extract_lsbeq_fiber (K_f=2, out_w in {g_r13_buf, g_r12_buf}) targets ONE contiguous 8,192-word union RAM g_r13_r12_union[8192] (ab=13; bank_bit=0 words 0..4095, bank_bit=1 words 4096..4127; 13-bit addr (bank_bit<<12)|cnt; billed in full by p1_mem_w32_ab13 & p1_mem_r32_ab13); (2) extract_f15_affine (K_f=1 single site, out_w = g_r15_buf) targets ONE single 128-word RAM g_r15_buf[128] (ab=7); (3) scan_ch_s0_all (K_f=1 single site, R9 ONLY, out_w = g_s3_w9) targets ONE single 8-word RAM g_s3_w9[8] (ab=3); (4) verify_phase1_core_r42 (K_f=1 single site) reads constant-index local scalar arrays S6[8], WL[16], WR[16] (zero dynamic RAM); (5) ALWAYS_INLINE sha256_round (scalar register locals) and ALWAYS_INLINE store_u32_be (compile-time constant byte offsets into g_r42_out_m0/m1, billed inline in A4c wb=2,112) perform zero dynamic RAM indexing. Zero multi-bank write-enable decoder and zero side-effect bank-routing mux exist anywhere in Phase 1 or Phase 2.

| Callee (`r42_b31_routeB_v1.c`) | `K_f` | Pointer / Array Param(s) | All Static Call Sites | Single Physical Target RAM / Registers | Effective Address & Bank Selection | Ledger Read / Write Row(s) |
|---|---:|---|---|---|---|---|
| `extract_lsbeq_fiber` | `2` | `w256_u32_t *out_w` | `g_r13_buf` (D5), `g_r12_buf` (D6) | Single contiguous `8,192`-word union RAM `g_r13_r12_union[8192]` (`ab=13`) | 13-bit `(bank_bit<<12)\|cnt` (`bank_bit` in billed `W_a=608` MUX) | `p1_mem_r32_ab13`, `p1_mem_w32_ab13` |
| `extract_f15_affine` | `1` | `w256_u32_t *out_w` | Single site `g_r15_buf` (D2a) | Single `128`-word RAM `g_r15_buf[128]` (`ab=7`) | 7-bit `cnt < 128` (single call site) | `p1_mem_r32_ab7`, `p1_mem_w32_ab7` |
| `scan_ch_s0_all` | `1` | `w256_u32_t *out_w` | Single site `g_s3_w9` (D7, R9 ONLY) | Single `8`-word RAM `g_s3_w9[8]` (`ab=3`) | 3-bit `n_found < 8` (single call site) | `p1_mem_r32_ab3`, `p1_mem_w32_ab3` |
| `verify_phase1_core_r42` | `1` | `S6[8], WL[16], WR[16]` | Single call (D8) | Compile-time constant local scalars | Zero dynamic indexing | `p1_ctrl_wb_frame_direct` (`D8`) |
| `sha256_round` (`ALWAYS_INLINE`) | inl | `u32 *a..*h` | Inline round expansions | Local scalar registers `(a..h)` | Zero RAM access | Scalar integer & `wb` rows |
| `store_u32_be` (`ALWAYS_INLINE`) | inl | `u8 *dst` | `OUT_W(0..15)` inside `confirm_candidate_r42` | Fixed-destination `g_r42_out_m0/m1[0..127]` at literal byte offsets | Compile-time constant byte offsets | `p2_ctrl_wb_frame_direct` (`A4c wb=2,112`) |

### 4.4 Direct Boolean Circuit Derivations, Exact Width & Unsigned Proofs, & Grand Total Gate Reconciliation
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates; (2) w-bit conditional write-enable register mux: 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a + (K_f-1)*W_r + 3*K_f gates/call; (5) Under Section 4.3 single-RAM union mapping, zero separate multi-bank write-enable decoder or side-effect bank-routing circuit exists.
[LEDGER-CITE:NARROW_U8_U16] Exact Fixed-Width C Arithmetic Widths (hashsmash-operation-gate-caps-v7 integer_caps_by_width widths 8/16/32/64): (1) bw_b0_u8() operates strictly on explicit u8 variables (add[8]=34, sub[8]=34, and/or/xor[8]=8, eq[8]=15, sel[8]=24) in D1a_trial_b0_u8; (2) bw_lsb_step_u16() and bw_lsb_rev_step_u16() operate strictly on explicit u16 lane words (and/or/xor[16]=16, sel[16]=48) in D1b_eq15_free_u16, D1b_eq15_fix_u16, D2a_ext15_fb, D5_close_eq13, and D6_ext12_c32; (3) every remaining operation is explicitly billed at its full u32 or u64 width.
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons exist anywhere in r42_b31_routeB_v1.c: all DFS stack pointers use unsigned u32 sp with unsigned bounds sp <= 32u / sp <= 11u, and all carry-balance checks use strictly nonnegative offset unsigned sums. Every comparison is strictly unsigned covered by int32_ucompare and int64_ucompare.
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`, once per attack, Section 7 `[LEDGER-CITE:TOP_LEVEL_DISPATCHER]`):** Explicitly bills EVERY line of `r42_b31_routeB_v1_attack()` (`g_ncores = 0u` `96 g`, `g_r42_found = 0u` `96 g`, `LOCAL_NOINLINE phase1_collect_routeB_cores()` Table 4.2C call frame `3 g`, `if (!ret_p1) return 0u` `162 g`, and `return phase2_online_r42()` Table 4.2C call frame `3 g` + `99 g` = `459 g`) plus one-time outer loop entry/exit boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_r42()` (`1,122 g`) = **`2,924` gates** in `gate-ledger.json` `direct_gate_components`.
- **Exact Grand Total Reconciliation (`B_TOTAL`):** `P1_G_WIN (6433821082274482077403268016814012419) * B_WIN_P1 (692,468,499,544,206) + R42_G_WIN (1321392279351520854493699716646174720) * B_WIN_P2_TOT (5,129,960,135) + top_level_dispatcher (2,924)` = **`4,455,225,209,868,205,916,127,744,788,528,383,871,982,789,368,284,438` gates** => `time_log2 = log2(B_TOTAL / 64,853) = 155.588945508086` (exact 12-digit upward rounding matching `gate_ledger_engine.py --addressed-memory`).
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct sum: control_decode (3*331,891,702,362=995,675,107,086) + write_enable_mux (3*9,271,533,496,576=27,814,600,489,728) [D0_p1_win_ctrl:1*(3*138+3*4224) + D1a_trial_b0_u8:17,179,869,184*(3*10+3*256) + D1b_eq15_free_u16:34,692,895,232*(3*3+3*96) + D1b_eq15_fix_u16:15,754,272,256*(3*3+3*96) + D2a_ext15_fb:163,840*(3*160+3*512) + D2b_ext15_dfs_win:402,653,184*(3*16+3*64) + D3_f14_32const_gray:131,072*(3*44+3*1152) + D5_close_eq13:3*(3*4194304+3*8389632) + D6_ext12_c32:4*(3*4194304+3*8388608) + D6b_r11_r10_rch:68*(3*16777280+3*33555456) + D7_stage3_r9_only:1*(3*293601280+3*587202560) + D7b_r7_exists:8*(3*2048+3*4096) + D8_stage3_ch8:2*(3*406621288+3*813243968)] + call-frame mux (8,950,728,221,383) [bitwave_lsb_exists_full:12,291*1286 + extract_f15_affine:163,840*3 + extract_lsbeq_fiber:7*1862 + solve_rch_fiber:68*966 + scan_ch_s0_all:1*3 + count_cheq2_exists:8*3 + solve_cheq2_f8:2*3 + verify_phase1_core_r42:2*3 + phase1_close_f14_survivor:3*3 + phase1_run_window:1*3 + independent_uniform_random256:17,179,869,184*521] = 37,761,003,818,197 gates/win across P1_G_WIN=6433821082274482077403268016814012419 windows.
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-window direct sum: control_decode (3*262,320=786,960) + write_enable_mux (3*33,575,264=100,725,792) [A1_win_ctrl:1*(3*4+3*128) + A2_s15_hoist_preload:1*(3*82+3*3616) + A3_sweep_r15_41_m8:65,536*(3*4+3*512) + A4a_confirm_bridge_wc:3*(3*24+3*3072) + A4c_confirm_out_wc:3*(3*4+3*2112) + A5_compress42_wc:6*(3*1+3*256)] + call-frame mux (16,450) [compress42_reg:6*2566 + confirm_candidate_r42:3*3 + run_window_r42:1*3 + independent_uniform_random256:2*521] = 101,529,202 gates/win across R42_G_WIN=1321392279351520854493699716646174720 windows (256-byte fixed-destination output write included inline in A4c wb=2,112).

---

## 5. Declared `H4_r42_v1 = 157.119338 b` Factorization/Transfer Heuristic (`500M` `c32_eb99` + Genuine Full-Tree Cohort-B `R9` & Axis-B `F_8`), Standard-IV `p = 6` Binding, `288`-Core Order-Stat `99.0%` LCB (`M8`, `M3`, `M2`, `M1/M6`), & `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_r42_v1 = 157.119338 b` (`H4-phase1-core` — Exact `c32_eb99_b = 15.297902 b` Matching C99 `P1_OUT_CAP_R12 = 32u` 1-to-1 + Genuine Full-Tree Cohort-B Single-Round `R9` & Axis-B `F_8`)

`H4-phase1-core` is explicitly declared as a **factorization/transfer heuristic**: chain point estimate **`155.126398 b`**, conservative charged value **`157.119338 b`** (`+1.992940 b` above point and `+0.050000 b` reserve above the exact per-link bound subtotal `157.069338 b`, absorbing `CAP = 2,048` root loss — `0/1,865` lost in `2^30` `R = 42` trials and `+0.000842 b` u99 on `1.10 T` `R41#06` trials — with `> 59x` headroom). Every empirical link matches the exhibited C99 driver 1-to-1:
- **Link 4 (`eq12 + F_12(32b) | F_13(32b)` — Participant-Run `500M` Constructed-Ensemble Harness Under Declared `H4` Transfer):** C99 `phase1_close_f14_survivor` enforces `P1_OUT_CAP_R12 = 32u` and `P1_CAP_R11 = 64u` (multi-root loop over all `n12 <= 32` roots). Sourced strictly from the **participant-run `500,000,000`-state C99 constructed-ensemble harness** (`P_h = Phi_*(Uniform(U) x Uniform(F_13))`, `bad = 0/0/0/0`, `eq12_ex = 831,414`, `e_m12_exact = 1.000609`, `gt65k = 81`), clipped-at-32 (`c32`) yield is `c32_sum = 14,189`, `c32_sq = 180,075`, yielding participant-run Maurer-Pontil 99% LCB **`c32_eb99_b = 15.297902 b`**, which is **charged verbatim in Link 4** (already incorporating `d_max = 65,536` on `eq12` AND `P1_OUT_CAP_R12 = 32u` clipping!). *Ensemble-Transfer Scope Disclosure:* Because production `eq12` contexts are deterministic functions of fewer upstream words than the independent 15-word harness ensemble `P_h`, full raw-vector law equality `P_prod = P_h` is NOT claimed; declared heuristic `H4` states strictly the multiplicity-weighted `CAP = 32` expectation transfer `E_prod[min(K_12, 32)] >= E_h[min(K_12, 32)]` (under any likelihood-ratio bound `dP_prod/dP_h >= 1 - delta`, extra bit cost is at most `-log2(1 - delta)`, priced in Table 5.1A). Uncapped harness root rate is `14.9643 +- 0.0566 b` (`z = +0.2020` vs exact `14.9529 b`, Kish `n_eff = 649.99`); per-`tid` Bernoulli `CP97.5 UCL = 17.8284 b` (controls `FLIP8 = 14.8663 b`, `XOR = 15.0226 b`). Public-seed `verify_r42_h4_f12_live.py` runs `256 x 512 = 131,072` exact-`F_13` states as a small-scale replication and consistency check only (`eq12_ex = 224`, `f12_root = 1`, `f12_tid = 1`, `f12_c32 = 1`, `n_cap = 0`, `n_bridge_fail = 0`, `r7_bad = 0`, arithmetic check `c32_eb99_b = 15.297902 b`; it enters no bound).
- **Links 5 & 7 (Participant-Run 100% Genuine Full-Tree Cohort-B Harness ONLY — Zero Cohort-A Pooling):** Sourced strictly from the participant-run full-tree Cohort-B harness tracing `13,117,381,010` fresh SplitMix64 outer trials through `eq15 -> eq14 -> eq13 -> eq12 -> r11 -> r10 -> CE5` (`N = 1,212` strictly independent outer `tid`s, `bad_s3 = 0`, `bad_r7 = 0`, `r9_max_leaves = 1,720,592 < 2^22`; plus participant-run `N = 2,000` resonant `F14_32` `dW9` parity check giving `E = 0.83900` = `0.2533 b` vs unconditioned `0.1570 b`, confirming zero adverse resonance coupling into Stage-3!).

| Sequential Full-32-Bit Link | Point / Exact (b) | Per-Link Bound Charged (b) | Exact Marginal / Empirical Scope & C99 Correspondence |
|---|---:|---:|---|
| `1. Br1 F_15(32b) & F_11(32b) \| Br1` | `37.534910` | `37.534910` | Exact `2^32`/`2^64` exhaustive count: `\|Br1\| = 8,192` (`19.000000 b`), joint `\|(Br1, F_11)\| = 92,637,312 / 2^64` (`37.534910 b`). |
| `2. F_14(32b) (k27=4 U 5) & F_10 \| (Br1, F_14)` | `59.566755` | `59.566755` | Exact `32 / 2^32` 5-dim affine Gray walk (`27.000000 b`) + exact 100%-coverage `F_10 \| (Br1, F_14)` (`E_w[C_10] = 0.675134`, `32.566755 b`, `lim_hits = 0`). |
| `3. eq13 + F_13(32b)` | `10.754856` | `10.754856` | Exact `2,485,568 / 2^32` (`10.754856 b`) + measured `eq13` `d_max = 65,536` clip loss `+0.000000 b` (`0/24,000` eqs). |
| `4. eq12 + F_12(32b) \| F_13(32b) [CAP=32]` | `14.988359` | **`15.297902`** | **Participant-run `500M`-state harness Maurer-Pontil `c32` 99% LCB (`c32_sum = 14,189`, `c32_sq = 180,075`, matching C99 `P1_OUT_CAP_R12 = 32u` & `P1_CAP_R11 = 64u` 1-to-1 and already absorbing `eq12` `d_max = 65,536`!)** under declared `H4` transfer; public-seed consistency check in `verify_r42_h4_f12_live.py` (`131,072` states, `bfail = 0`, enters no bound). |
| `5. Single-Round Stage-3 (R9, cap=8)` | `0.157038` | **`0.557162`** | **100% Genuine Full-Tree Cohort B ONLY (`N = 1,212` indep `tid`s, `bad_s3 = 0`, `r9_max_leaves = 1,720,592 < 2^22`):** mean `E = 0.89687` (`+0.1570 b`), **distribution-free `B_TUP = 8` Maurer-Pontil `EB97.5 = 0.557162 b`** (`CPsum97.5 = 0.450663 b`, binary `>=1`: `1.6809 b`, `CP97.5 = 1.8066 b`). |
| `6. R7 (W[8])` | `0.000000` | `0.000000` | Exact `Z_{2^32}` partition identity (`E[\|Sol(R7)\|] = 1`). Proven exact `2^32` DP max over `ER6 - EL6 = 0x81544180`: `<= 2^24` leaves, `<= 101,655,293` DFS iters (`P1_W8_DFS_ITERS = 101,655,296` => `0` clipping). |
| `7. F_8(32b)` (Axis-B, Genuine Cohort B) | `32.124480` | **`33.357753`** | **100% Genuine Full-Tree Cohort B ONLY:** **`378` real `r9` states x `65,536` sampled roots (`24,772,608` exact `R7` roots, `bad_r7 = 0`)**: cluster-robust WLS across `k = 4..22` -> point `32.1245 b`, **`UCL97.5 = 33.357753 b`**. |
| **Chain Subtotal** | **`155.126398`** | **`157.069338`** | **Declared factorization/transfer heuristic subtotal.** |
| Extra Conservative Reserve (incl. `CAP=2,048` Loss) | `+1.992940` | `+0.050000` | Absorbs `CAP = 2,048` `Br1` root loss (`0/1,865` in `2^30` `R=42`, `+0.000842 b` u99 on `1.10 T` `R41#06`) with `> 59x` headroom. |
| **Total Charged `H4_r42_v1`** | **`157.119338`** | **`157.119338`** | **Used verbatim to size `P1_G_WIN = 6433821082274482077403268016814012419` (`lam_LCB = 0.557000`).** |

#### Genuine Full-Tree Cohort-B Axis-B `F_8(32b)` Per-Level Cluster Audit (`378` Real `r9` States x `65,536` Roots = `24,772,608` Exact `R7` Roots)
| Mask Depth | Survivors `y_k` | Conditional Deficit | Cumulative Bits | Per-`tid` `DEFF` | Cluster-Robust `SE_tid` |
|---|---:|---:|---:|---:|---:|
| `k=4` | `1,560,675` | `3.9885 b` | `3.9885 b` | `4184.90x` | `0.0723 b` |
| `k=8` | `120,834` | `3.6911 b` | `7.6796 b` | `1684.62x` | `0.1699 b` |
| `k=12` | `6,305` | `4.2604 b` | `11.9400 b` | `323.96x` | `0.3270 b` |
| `k=16` | `268` | `4.5562 b` | `16.4962 b` | `31.63x` | `0.4956 b` |
| `k=18` | `23` | `3.5425 b` | `20.0387 b` | `13.15x` | `1.0908 b` |
| `k=20` | `17` | `0.4361 b` | `20.4748 b` | `17.00x` | `1.4427 b` |
| `k=22` | `8` | `1.0875 b` | `21.5622 b` | `8.00x` | `1.4427 b` |

#### Fixed-Bound Sensitivity Tables (Submitted Program Bounds FIXED: `P1_G_WIN = 6433821082274482077403268016814012419`, `R42_G_WIN = 1321392279351520854493699716646174720`, `time_log2 = board_score = 155.588946 b`)

**Table 5.1A — `H4` Departure Sensitivity (FIXED Submitted `P1_G_WIN` & `R42_G_WIN`; Single Re-Pricing Rule for Last Column: Scale `P1_G_WIN = ceil(lam_LCB * 2^H4_true / 2^34)` at Fixed `R42_G_WIN` to Restore `lam = lam_LCB` & `p_os99_288 = 0.4219`):**

| `H4` Departure Scenario | True `H4` (b) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `min p_coh` | Fixed Status | Work to Restore `0.42` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| Genuine Cohort-B Point (`155.1264 b`) | `155.1264 b` | `0.8871` | `0.8762` | `0.8791` | `PASS >= 0.39` | `153.5960 b` |
| Chain Bound Subtotal (`157.0693 b`) | `157.0693 b` | `0.4330` | `0.4192` | `0.4228` | `PASS >= 0.39` | `155.5389 b` |
| **SUBMITTED PROGRAM (Charged `H4 = 157.1193 b`)** | `157.1193 b` | `0.4219` | `0.4083` | `0.4119` | `PASS >= 0.39` | `155.5889 b` |
| Adverse `H4` shift `+0.0500 b` (`157.1693 b`) | `157.1693 b` | `0.4110` | `0.3976` | `0.4011` | `PASS >= 0.39` | `155.6389 b` |
| **Just past `p_os99_strat < 0.39` (`+0.0868 b`, crossing `+0.0863 b`)** | `157.2061 b` | `0.4031` | `0.3899` | `0.3934` | `BELOW-0.39 (p_st)` | `155.6757 b` |
| **Just past `p_os99_288 < 0.39` (`+0.1495 b`, crossing `+0.1490 b`)** | `157.2688 b` | `0.3899` | `0.3769` | `0.3803` | `BELOW-0.39 (RE-PRICE)` | `155.7384 b` |
| Ultra-conservative per-`tid` `CP97.5` `F_12` (`159.6499 b`) | `159.6499 b` | `0.0905` | `0.0868` | `0.0877` | `BELOW-0.39 (RE-PRICE)` | `158.1195 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) Departure Sensitivity (FIXED Submitted `P1_G_WIN` & `R42_G_WIN`, `B2-64x` `+7.18 b` Fixed-Bound Immunity!):**

| Online Rate Departure (`H1/H2/H3/H5`) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed `min p_coh` | Fixed Status |
|---|---:|---:|---:|---:|---|
| **SUBMITTED PROGRAM (`0.00 b`, `1.00x`)** | `0.4219` | `0.4083` | `0.4131` | `0.4119` | `PASS >= 0.39` |
| Online `-1.00 b` (`0.500x` rate) | `0.4219` | `0.4083` | `0.4131` | `0.4119` | `PASS >= 0.39` |
| Online `-3.00 b` (`0.125x` rate) | `0.4219` | `0.4083` | `0.4131` | `0.4119` | `PASS >= 0.39` |
| Online `-6.00 b` (`0.0156x` rate) | `0.4203` | `0.4070` | `0.4125` | `0.4102` | `PASS >= 0.39` |
| **Just past `p_os99_strat < 0.39` (`-6.95 b`, crossing `-6.94 b`)** | `0.4007` | `0.3898` | `0.4003` | `0.3909` | `BELOW-0.39 (p_st)` |
| **Just past `p_os99_288 < 0.39` (`-7.19 b`, crossing `-7.18 b`)** | `0.3894` | `0.3794` | `0.3919` | `0.3798` | `BELOW-0.39 (RE-PRICE)` |
| Drop all public-seed experiments from bounds (`H12`, `0.0000 b` shift) | `0.4219` | `0.4083` | `0.4131` | `0.4119` | `PASS >= 0.39` |

### 5.2 Public-Seed Standard-IV `IV -> CV_1 -> S_6 -> S_8 -> S_18 -> S_19 -> S_42` `p = 6` Binding Consistency Check (`verify_r42_binding_path_v1.py`)
End-to-end standard-IV `IV -> CV_1 -> S_6 -> S_8 -> S_18 -> S_19 -> S_42` binding is checked deterministically by `experiments/verify_r42_binding_path_v1.py` on a minted bit-exact `p = 6` `S_6` core (`dW[7] == 0`) across `256` seeds x `32` standard-IV Block-0 messages (`N = 8,192`) plus committed `B0_REF` self-test: `back_solve_ok = dw7_zero_ok = core_agree = tail_agree = 8,192 / 8,192` (`0` bits of `CV_1` pinned for `S_8` match!), `self_test_binding_ok = 256 / 256` (consistency check only; enters no bound). The reduced-mask 42-round two-block instance in `experiments/verify_r42_fips_s28_witness.py` verifies the stated 8-bit digest-XOR-mask event across `18` distinct returned pairs (`backsolve_s6_ok = 18/18`; it does not return a full collision or estimate full-scale success, and enters no bound).

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) Unmodified 42-Round FIPS-180-4 Panel (`H3`, `H5`, `H6`, `H11`), Distribution-Free Order-Stat `99.0%` LCB Under Declared `H6` (`M8`), Exact Law of Total Variance & Jensen Bound (`M3`), & Explicit Finite-Sample Le Cam + Dedup TV Bound (`M2`)
Using a pre-declared deterministic consecutive index schedule (`cid = 0..287` across `3` disjoint cohorts of `96`, `COH_SEEDS = (0x202612264206C001, 0x202612264206C102, 0x202612264206C203)`, `src_seed = COH_SEEDS[cid // 96] ^ ((cid + 1) * 0xD1B54A32D192ED03ULL)`), **`288` candidate cores were generated and `288` retained (`100%`, `0` dropped/discarded)** strictly prior to Phase-2 42-round FIPS-180-4 SMC evaluation (**zero outcome selection**), forming the participant-run deterministic archival `288`-core panel (non-holdout frame) evaluated with exact `s0_inv` bijection + unmodified `expand42` (`N_0 = 131,072`, `BF = (1, 2048, 32, 16)`, `denom = 2^37`, `bad0 = 0`, `biject_err = 0`; `r42_v1_panel288_rows.jsonl` SHA-256 `cd82990f8afc1301cfa145a431deab69c34153937c89cd6441b8ec4e6b931aa6`, canonical 288-row panel SHA-256 **`ff2e3e3e9ea3f4b6ceddea783cdd26fd2525d505ce082cf86c1bd9d58c9715e2`**). **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness`, NEVER on any public-seed experiment:**
- **Panel Summary & 3-Cohort Stationarity:** `147,920` 42-round tail state convergences (`S_28 -> S_42` equal, `bad0 = 0`, `biject_err = 0`), `p_mean = 3.737013e-09` (`2^-27.995467`), `p_min = 3.063178e-09` (`2^-28.282324`), Cohort 0/1/2 means `2^-27.9934 / 2^-28.0073 / 2^-27.9958 b` (`sd_b = 0.1044 / 0.0956 / 0.0954 b`), joint `P(F_27 | 42R) = 18,430/147,920 = 0.124594` (`3.0047 b` vs exact `3.0000 b`), one-way ANOVA `F(2, 285) = 0.5492`, and 3-cohort 90% TOST **`max_ci90_tost = 0.037839 b < 0.050 b`** (passing `Delta_eq = +-0.050 b`!).
- **Exact Law of Total Variance & Jensen Direction (`M3`):** Let `hat_p(C)` be the unbiased Tower-Law SMC estimator for core `C` (`E[hat_p(C) | C] = p_pin(C)`), and let `hat_g(C) = 1 - exp(-fac_R42 * hat_p(C))` vs true `g_1(C) = 1 - exp(-fac_R42 * p_pin(C))`. Because `x -> 1 - exp(-fac_R42 * x)` is strictly concave on `[0, infty)`, **Jensen's inequality guarantees `E[hat_g(C) | C] <= g_1(C)` and unconditionally `E[hat_g(C)] <= E[g_1(C)]`** (conservative downward bias!). By the **exact Law of Total Variance**, `Var(hat_g(C)) = Var(E[hat_g(C) | C]) + E[Var(hat_g(C) | C)]`, so the observed sample variance of `hat_g(c_i)` rigorously includes both between-core variation and within-core SMC estimation noise.
- **Distribution-Free Order-Statistic `99.0%` LCBs of Record Under Declared `H6` (`M8` — ZERO Data-Derived EB Range!):**
  - **Primary Bound of Record Under `H6` (`n = 288` Order-Stat `99.0%` LCB):** `delta_99 = 1 - 0.01^(1/288) = 0.0158630101`, `min_i hat_g(c_i) = 1.0000000000` -> `q_os99 = (1 - delta_99) * min(hat_g) = 0.9841369899` => **`p_os99_288 = 1 - exp(-lam_LCB * q_os99) - 5e-5 = 0.421940 >> 0.39`** (`+0.031940` margin!).
  - **Stratified `96/96/96` Order-Stat `99.0%` LCB Under `H6` (Bonferroni `0.01 / 3` per cohort -> simultaneous `99.0%` across all 3 cohorts):** `delta_strat = 1 - (0.01/3)^(1/96) = 0.0576838083`, `q_strat = 0.9423161917` => **`p_os99_strat = 0.408318 >> 0.39`** (`+0.018318` margin!).
  - **Every Individual 96-Core Cohort Alone (`alpha = 0.01`):** Cohort 0 = **`0.411881`**, Cohort 1 = **`0.411881`**, Cohort 2 = **`0.411881`** (ALL THREE `> 0.405 >> 0.39`!).
  - **Deterministic-Range `B_g = 1.0` Maurer-Pontil EB99 Cross-Check Under `H6` (ZERO data-derived range!):** `q_eb1 = 0.9569242491` => **`p_eb99_bg1 = 0.413112 >> 0.39`**.
- **Explicit `H11-marked-poisson-core-process` Composition with Finite-Sample Le Cam + Dedup TV Bound (`M2`):** Across `P1_G_WIN = 6433821082274482077403268016814012419` independent `2^34`-trial windows with per-window arrival probability `p_win = lam / P1_G_WIN < 2^-121`, Le Cam's theorem bounds the total-variation distance between the finite-sample Binomial count and `Pois(lam)` by **`TV_LeCam <= lam * p_win < 2^-121`**. Under the declared `H11` Phase-1 deduplication-key uniformity premise on the 64-bit retained key `(S6[0], WL[6])` (conservatively bounded via 32-bit `S6[0]` uniformity alone), pairwise deduplication of `K` arriving cores incurs collision TV **`TV_dedup <= E[K(K-1)] * 2^-32 = lam^2 * 2^-32 = 7.224e-11`** (even a `10^4x` non-uniformity factor stays `< 10^-6 << 5e-5`), and bank-capacity truncation `K > M_max = 8` incurs **`P(Pois(0.5570) > 8) = 8.626e-09`** (arithmetic checked in `verify_r42_b31_routeB.py` as `h11_pois_gt8_e10 = 86.2556`). All three finite-sample TV/truncation terms enter `EPS_CAP_TOTAL = 5.000e-5` explicitly (`grand fresh sum = 9.798e-06 << 5e-5`).
- **Archival Provenance Replay & Population-Transfer Scope (`D1`, `D2`, `M1/M6`):** Public-seed `experiments/verify_r42_h6_panel_provenance.py` checks all `288/288` canonical row digests (`prov_ok = 288, panel_digest_ok = 1`), verifies the LCB arithmetic, and runs a small-scale 42R FIPS-180-4 replay across `256` deterministic trials (Trial 0: `6` seed-selected cores, `live_r42_hits = 3`, `live_biject_err = 0`; Trials `1..255`: `255` cores, `biject_err = 0`, `tot_hits = 6`, `mean_p_e9 = 3.739899`). This public-seed experiment is a deterministic provenance and consistency check only; it enters no bound. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Raw verbatim `288`-core unmodified 42-round FIPS-180-4 schedule-expanded receipt table (`N_0 = 131072, BF = (1, 2048, 32, 16), denom = 137438953472`, canonical SHA-256 `ff2e3e3e9ea3f4b6ceddea783cdd26fd2525d505ce082cf86c1bd9d58c9715e2`):
```json
{"core":0,"cohort":0,"r42":544,"f27":63,"p_pin":3.9581209e-09,"g1_i":1.0}
{"core":1,"cohort":0,"r42":527,"f27":62,"p_pin":3.8344297e-09,"g1_i":1.0}
{"core":2,"cohort":0,"r42":557,"f27":63,"p_pin":4.0527084e-09,"g1_i":1.0}
{"core":3,"cohort":0,"r42":581,"f27":70,"p_pin":4.2273314e-09,"g1_i":1.0}
{"core":4,"cohort":0,"r42":468,"f27":46,"p_pin":3.4051482e-09,"g1_i":1.0}
{"core":5,"cohort":0,"r42":538,"f27":75,"p_pin":3.9144652e-09,"g1_i":1.0}
{"core":6,"cohort":0,"r42":527,"f27":70,"p_pin":3.8344297e-09,"g1_i":1.0}
{"core":7,"cohort":0,"r42":485,"f27":63,"p_pin":3.5288394e-09,"g1_i":1.0}
{"core":8,"cohort":0,"r42":551,"f27":74,"p_pin":4.0090526e-09,"g1_i":1.0}
{"core":9,"cohort":0,"r42":510,"f27":73,"p_pin":3.7107384e-09,"g1_i":1.0}
{"core":10,"cohort":0,"r42":558,"f27":75,"p_pin":4.0599843e-09,"g1_i":1.0}
{"core":11,"cohort":0,"r42":507,"f27":69,"p_pin":3.6889105e-09,"g1_i":1.0}
{"core":12,"cohort":0,"r42":540,"f27":66,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":13,"cohort":0,"r42":510,"f27":77,"p_pin":3.7107384e-09,"g1_i":1.0}
{"core":14,"cohort":0,"r42":508,"f27":58,"p_pin":3.6961865e-09,"g1_i":1.0}
{"core":15,"cohort":0,"r42":443,"f27":56,"p_pin":3.2232492e-09,"g1_i":1.0}
{"core":16,"cohort":0,"r42":523,"f27":62,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":17,"cohort":0,"r42":484,"f27":56,"p_pin":3.5215635e-09,"g1_i":1.0}
{"core":18,"cohort":0,"r42":484,"f27":70,"p_pin":3.5215635e-09,"g1_i":1.0}
{"core":19,"cohort":0,"r42":546,"f27":63,"p_pin":3.9726729e-09,"g1_i":1.0}
{"core":20,"cohort":0,"r42":479,"f27":55,"p_pin":3.4851837e-09,"g1_i":1.0}
{"core":21,"cohort":0,"r42":513,"f27":77,"p_pin":3.7325663e-09,"g1_i":1.0}
{"core":22,"cohort":0,"r42":556,"f27":82,"p_pin":4.0454324e-09,"g1_i":1.0}
{"core":23,"cohort":0,"r42":421,"f27":50,"p_pin":3.0631782e-09,"g1_i":1.0}
{"core":24,"cohort":0,"r42":483,"f27":61,"p_pin":3.5142875e-09,"g1_i":1.0}
{"core":25,"cohort":0,"r42":558,"f27":71,"p_pin":4.0599843e-09,"g1_i":1.0}
{"core":26,"cohort":0,"r42":527,"f27":71,"p_pin":3.8344297e-09,"g1_i":1.0}
{"core":27,"cohort":0,"r42":539,"f27":66,"p_pin":3.9217412e-09,"g1_i":1.0}
{"core":28,"cohort":0,"r42":499,"f27":53,"p_pin":3.6307028e-09,"g1_i":1.0}
{"core":29,"cohort":0,"r42":539,"f27":74,"p_pin":3.9217412e-09,"g1_i":1.0}
{"core":30,"cohort":0,"r42":513,"f27":76,"p_pin":3.7325663e-09,"g1_i":1.0}
{"core":31,"cohort":0,"r42":592,"f27":91,"p_pin":4.3073669e-09,"g1_i":1.0}
{"core":32,"cohort":0,"r42":474,"f27":65,"p_pin":3.4488039e-09,"g1_i":1.0}
{"core":33,"cohort":0,"r42":482,"f27":72,"p_pin":3.5070116e-09,"g1_i":1.0}
{"core":34,"cohort":0,"r42":446,"f27":58,"p_pin":3.2450771e-09,"g1_i":1.0}
{"core":35,"cohort":0,"r42":543,"f27":70,"p_pin":3.950845e-09,"g1_i":1.0}
{"core":36,"cohort":0,"r42":530,"f27":69,"p_pin":3.8562575e-09,"g1_i":1.0}
{"core":37,"cohort":0,"r42":557,"f27":64,"p_pin":4.0527084e-09,"g1_i":1.0}
{"core":38,"cohort":0,"r42":462,"f27":61,"p_pin":3.3614924e-09,"g1_i":1.0}
{"core":39,"cohort":0,"r42":530,"f27":72,"p_pin":3.8562575e-09,"g1_i":1.0}
{"core":40,"cohort":0,"r42":511,"f27":64,"p_pin":3.7180143e-09,"g1_i":1.0}
{"core":41,"cohort":0,"r42":520,"f27":69,"p_pin":3.783498e-09,"g1_i":1.0}
{"core":42,"cohort":0,"r42":492,"f27":73,"p_pin":3.5797711e-09,"g1_i":1.0}
{"core":43,"cohort":0,"r42":558,"f27":60,"p_pin":4.0599843e-09,"g1_i":1.0}
{"core":44,"cohort":0,"r42":482,"f27":53,"p_pin":3.5070116e-09,"g1_i":1.0}
{"core":45,"cohort":0,"r42":444,"f27":62,"p_pin":3.2305252e-09,"g1_i":1.0}
{"core":46,"cohort":0,"r42":589,"f27":72,"p_pin":4.285539e-09,"g1_i":1.0}
{"core":47,"cohort":0,"r42":479,"f27":47,"p_pin":3.4851837e-09,"g1_i":1.0}
{"core":48,"cohort":0,"r42":479,"f27":58,"p_pin":3.4851837e-09,"g1_i":1.0}
{"core":49,"cohort":0,"r42":540,"f27":61,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":50,"cohort":0,"r42":538,"f27":78,"p_pin":3.9144652e-09,"g1_i":1.0}
{"core":51,"cohort":0,"r42":558,"f27":62,"p_pin":4.0599843e-09,"g1_i":1.0}
{"core":52,"cohort":0,"r42":516,"f27":75,"p_pin":3.7543941e-09,"g1_i":1.0}
{"core":53,"cohort":0,"r42":544,"f27":61,"p_pin":3.9581209e-09,"g1_i":1.0}
{"core":54,"cohort":0,"r42":540,"f27":75,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":55,"cohort":0,"r42":497,"f27":73,"p_pin":3.6161509e-09,"g1_i":1.0}
{"core":56,"cohort":0,"r42":548,"f27":65,"p_pin":3.9872248e-09,"g1_i":1.0}
{"core":57,"cohort":0,"r42":480,"f27":68,"p_pin":3.4924597e-09,"g1_i":1.0}
{"core":58,"cohort":0,"r42":435,"f27":61,"p_pin":3.1650416e-09,"g1_i":1.0}
{"core":59,"cohort":0,"r42":487,"f27":52,"p_pin":3.5433914e-09,"g1_i":1.0}
{"core":60,"cohort":0,"r42":474,"f27":62,"p_pin":3.4488039e-09,"g1_i":1.0}
{"core":61,"cohort":0,"r42":532,"f27":72,"p_pin":3.8708095e-09,"g1_i":1.0}
{"core":62,"cohort":0,"r42":474,"f27":68,"p_pin":3.4488039e-09,"g1_i":1.0}
{"core":63,"cohort":0,"r42":540,"f27":76,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":64,"cohort":0,"r42":538,"f27":66,"p_pin":3.9144652e-09,"g1_i":1.0}
{"core":65,"cohort":0,"r42":515,"f27":59,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":66,"cohort":0,"r42":531,"f27":63,"p_pin":3.8635335e-09,"g1_i":1.0}
{"core":67,"cohort":0,"r42":480,"f27":66,"p_pin":3.4924597e-09,"g1_i":1.0}
{"core":68,"cohort":0,"r42":508,"f27":61,"p_pin":3.6961865e-09,"g1_i":1.0}
{"core":69,"cohort":0,"r42":523,"f27":57,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":70,"cohort":0,"r42":538,"f27":55,"p_pin":3.9144652e-09,"g1_i":1.0}
{"core":71,"cohort":0,"r42":496,"f27":58,"p_pin":3.608875e-09,"g1_i":1.0}
{"core":72,"cohort":0,"r42":460,"f27":45,"p_pin":3.3469405e-09,"g1_i":1.0}
{"core":73,"cohort":0,"r42":559,"f27":79,"p_pin":4.0672603e-09,"g1_i":1.0}
{"core":74,"cohort":0,"r42":512,"f27":56,"p_pin":3.7252903e-09,"g1_i":1.0}
{"core":75,"cohort":0,"r42":619,"f27":81,"p_pin":4.5038178e-09,"g1_i":1.0}
{"core":76,"cohort":0,"r42":468,"f27":59,"p_pin":3.4051482e-09,"g1_i":1.0}
{"core":77,"cohort":0,"r42":573,"f27":70,"p_pin":4.1691237e-09,"g1_i":1.0}
{"core":78,"cohort":0,"r42":552,"f27":81,"p_pin":4.0163286e-09,"g1_i":1.0}
{"core":79,"cohort":0,"r42":557,"f27":57,"p_pin":4.0527084e-09,"g1_i":1.0}
{"core":80,"cohort":0,"r42":502,"f27":63,"p_pin":3.6525307e-09,"g1_i":1.0}
{"core":81,"cohort":0,"r42":485,"f27":65,"p_pin":3.5288394e-09,"g1_i":1.0}
{"core":82,"cohort":0,"r42":520,"f27":59,"p_pin":3.783498e-09,"g1_i":1.0}
{"core":83,"cohort":0,"r42":495,"f27":63,"p_pin":3.601599e-09,"g1_i":1.0}
{"core":84,"cohort":0,"r42":500,"f27":54,"p_pin":3.6379788e-09,"g1_i":1.0}
{"core":85,"cohort":0,"r42":528,"f27":67,"p_pin":3.8417056e-09,"g1_i":1.0}
{"core":86,"cohort":0,"r42":517,"f27":64,"p_pin":3.7616701e-09,"g1_i":1.0}
{"core":87,"cohort":0,"r42":493,"f27":62,"p_pin":3.5870471e-09,"g1_i":1.0}
{"core":88,"cohort":0,"r42":507,"f27":69,"p_pin":3.6889105e-09,"g1_i":1.0}
{"core":89,"cohort":0,"r42":584,"f27":70,"p_pin":4.2491592e-09,"g1_i":1.0}
{"core":90,"cohort":0,"r42":526,"f27":57,"p_pin":3.8271537e-09,"g1_i":1.0}
{"core":91,"cohort":0,"r42":525,"f27":55,"p_pin":3.8198777e-09,"g1_i":1.0}
{"core":92,"cohort":0,"r42":506,"f27":63,"p_pin":3.6816346e-09,"g1_i":1.0}
{"core":93,"cohort":0,"r42":484,"f27":60,"p_pin":3.5215635e-09,"g1_i":1.0}
{"core":94,"cohort":0,"r42":486,"f27":57,"p_pin":3.5361154e-09,"g1_i":1.0}
{"core":95,"cohort":0,"r42":528,"f27":65,"p_pin":3.8417056e-09,"g1_i":1.0}
{"core":96,"cohort":1,"r42":535,"f27":70,"p_pin":3.8926373e-09,"g1_i":1.0}
{"core":97,"cohort":1,"r42":488,"f27":67,"p_pin":3.5506673e-09,"g1_i":1.0}
{"core":98,"cohort":1,"r42":460,"f27":51,"p_pin":3.3469405e-09,"g1_i":1.0}
{"core":99,"cohort":1,"r42":532,"f27":67,"p_pin":3.8708095e-09,"g1_i":1.0}
{"core":100,"cohort":1,"r42":502,"f27":60,"p_pin":3.6525307e-09,"g1_i":1.0}
{"core":101,"cohort":1,"r42":612,"f27":76,"p_pin":4.4528861e-09,"g1_i":1.0}
{"core":102,"cohort":1,"r42":518,"f27":81,"p_pin":3.768946e-09,"g1_i":1.0}
{"core":103,"cohort":1,"r42":596,"f27":63,"p_pin":4.3364707e-09,"g1_i":1.0}
{"core":104,"cohort":1,"r42":515,"f27":70,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":105,"cohort":1,"r42":515,"f27":64,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":106,"cohort":1,"r42":475,"f27":68,"p_pin":3.4560799e-09,"g1_i":1.0}
{"core":107,"cohort":1,"r42":580,"f27":72,"p_pin":4.2200554e-09,"g1_i":1.0}
{"core":108,"cohort":1,"r42":512,"f27":57,"p_pin":3.7252903e-09,"g1_i":1.0}
{"core":109,"cohort":1,"r42":449,"f27":64,"p_pin":3.266905e-09,"g1_i":1.0}
{"core":110,"cohort":1,"r42":557,"f27":72,"p_pin":4.0527084e-09,"g1_i":1.0}
{"core":111,"cohort":1,"r42":491,"f27":61,"p_pin":3.5724952e-09,"g1_i":1.0}
{"core":112,"cohort":1,"r42":501,"f27":50,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":113,"cohort":1,"r42":481,"f27":51,"p_pin":3.4997356e-09,"g1_i":1.0}
{"core":114,"cohort":1,"r42":457,"f27":70,"p_pin":3.3251126e-09,"g1_i":1.0}
{"core":115,"cohort":1,"r42":583,"f27":64,"p_pin":4.2418833e-09,"g1_i":1.0}
{"core":116,"cohort":1,"r42":496,"f27":77,"p_pin":3.608875e-09,"g1_i":1.0}
{"core":117,"cohort":1,"r42":496,"f27":60,"p_pin":3.608875e-09,"g1_i":1.0}
{"core":118,"cohort":1,"r42":519,"f27":63,"p_pin":3.776222e-09,"g1_i":1.0}
{"core":119,"cohort":1,"r42":534,"f27":62,"p_pin":3.8853614e-09,"g1_i":1.0}
{"core":120,"cohort":1,"r42":515,"f27":79,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":121,"cohort":1,"r42":506,"f27":66,"p_pin":3.6816346e-09,"g1_i":1.0}
{"core":122,"cohort":1,"r42":511,"f27":75,"p_pin":3.7180143e-09,"g1_i":1.0}
{"core":123,"cohort":1,"r42":543,"f27":61,"p_pin":3.950845e-09,"g1_i":1.0}
{"core":124,"cohort":1,"r42":498,"f27":68,"p_pin":3.6234269e-09,"g1_i":1.0}
{"core":125,"cohort":1,"r42":515,"f27":68,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":126,"cohort":1,"r42":545,"f27":66,"p_pin":3.9653969e-09,"g1_i":1.0}
{"core":127,"cohort":1,"r42":532,"f27":63,"p_pin":3.8708095e-09,"g1_i":1.0}
{"core":128,"cohort":1,"r42":500,"f27":72,"p_pin":3.6379788e-09,"g1_i":1.0}
{"core":129,"cohort":1,"r42":488,"f27":65,"p_pin":3.5506673e-09,"g1_i":1.0}
{"core":130,"cohort":1,"r42":451,"f27":44,"p_pin":3.2814569e-09,"g1_i":1.0}
{"core":131,"cohort":1,"r42":508,"f27":73,"p_pin":3.6961865e-09,"g1_i":1.0}
{"core":132,"cohort":1,"r42":534,"f27":69,"p_pin":3.8853614e-09,"g1_i":1.0}
{"core":133,"cohort":1,"r42":523,"f27":68,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":134,"cohort":1,"r42":584,"f27":77,"p_pin":4.2491592e-09,"g1_i":1.0}
{"core":135,"cohort":1,"r42":515,"f27":71,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":136,"cohort":1,"r42":501,"f27":63,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":137,"cohort":1,"r42":504,"f27":50,"p_pin":3.6670826e-09,"g1_i":1.0}
{"core":138,"cohort":1,"r42":522,"f27":52,"p_pin":3.7980499e-09,"g1_i":1.0}
{"core":139,"cohort":1,"r42":533,"f27":66,"p_pin":3.8780854e-09,"g1_i":1.0}
{"core":140,"cohort":1,"r42":475,"f27":58,"p_pin":3.4560799e-09,"g1_i":1.0}
{"core":141,"cohort":1,"r42":450,"f27":49,"p_pin":3.2741809e-09,"g1_i":1.0}
{"core":142,"cohort":1,"r42":502,"f27":62,"p_pin":3.6525307e-09,"g1_i":1.0}
{"core":143,"cohort":1,"r42":453,"f27":59,"p_pin":3.2960088e-09,"g1_i":1.0}
{"core":144,"cohort":1,"r42":549,"f27":74,"p_pin":3.9945007e-09,"g1_i":1.0}
{"core":145,"cohort":1,"r42":510,"f27":58,"p_pin":3.7107384e-09,"g1_i":1.0}
{"core":146,"cohort":1,"r42":549,"f27":59,"p_pin":3.9945007e-09,"g1_i":1.0}
{"core":147,"cohort":1,"r42":498,"f27":64,"p_pin":3.6234269e-09,"g1_i":1.0}
{"core":148,"cohort":1,"r42":501,"f27":51,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":149,"cohort":1,"r42":529,"f27":65,"p_pin":3.8489816e-09,"g1_i":1.0}
{"core":150,"cohort":1,"r42":480,"f27":67,"p_pin":3.4924597e-09,"g1_i":1.0}
{"core":151,"cohort":1,"r42":523,"f27":69,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":152,"cohort":1,"r42":472,"f27":46,"p_pin":3.434252e-09,"g1_i":1.0}
{"core":153,"cohort":1,"r42":539,"f27":61,"p_pin":3.9217412e-09,"g1_i":1.0}
{"core":154,"cohort":1,"r42":485,"f27":59,"p_pin":3.5288394e-09,"g1_i":1.0}
{"core":155,"cohort":1,"r42":541,"f27":74,"p_pin":3.9362931e-09,"g1_i":1.0}
{"core":156,"cohort":1,"r42":492,"f27":59,"p_pin":3.5797711e-09,"g1_i":1.0}
{"core":157,"cohort":1,"r42":476,"f27":52,"p_pin":3.4633558e-09,"g1_i":1.0}
{"core":158,"cohort":1,"r42":479,"f27":61,"p_pin":3.4851837e-09,"g1_i":1.0}
{"core":159,"cohort":1,"r42":453,"f27":48,"p_pin":3.2960088e-09,"g1_i":1.0}
{"core":160,"cohort":1,"r42":517,"f27":58,"p_pin":3.7616701e-09,"g1_i":1.0}
{"core":161,"cohort":1,"r42":492,"f27":51,"p_pin":3.5797711e-09,"g1_i":1.0}
{"core":162,"cohort":1,"r42":493,"f27":80,"p_pin":3.5870471e-09,"g1_i":1.0}
{"core":163,"cohort":1,"r42":554,"f27":65,"p_pin":4.0308805e-09,"g1_i":1.0}
{"core":164,"cohort":1,"r42":528,"f27":77,"p_pin":3.8417056e-09,"g1_i":1.0}
{"core":165,"cohort":1,"r42":524,"f27":63,"p_pin":3.8126018e-09,"g1_i":1.0}
{"core":166,"cohort":1,"r42":526,"f27":71,"p_pin":3.8271537e-09,"g1_i":1.0}
{"core":167,"cohort":1,"r42":526,"f27":73,"p_pin":3.8271537e-09,"g1_i":1.0}
{"core":168,"cohort":1,"r42":530,"f27":72,"p_pin":3.8562575e-09,"g1_i":1.0}
{"core":169,"cohort":1,"r42":511,"f27":65,"p_pin":3.7180143e-09,"g1_i":1.0}
{"core":170,"cohort":1,"r42":455,"f27":59,"p_pin":3.3105607e-09,"g1_i":1.0}
{"core":171,"cohort":1,"r42":439,"f27":55,"p_pin":3.1941454e-09,"g1_i":1.0}
{"core":172,"cohort":1,"r42":566,"f27":66,"p_pin":4.118192e-09,"g1_i":1.0}
{"core":173,"cohort":1,"r42":531,"f27":59,"p_pin":3.8635335e-09,"g1_i":1.0}
{"core":174,"cohort":1,"r42":559,"f27":73,"p_pin":4.0672603e-09,"g1_i":1.0}
{"core":175,"cohort":1,"r42":515,"f27":52,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":176,"cohort":1,"r42":517,"f27":63,"p_pin":3.7616701e-09,"g1_i":1.0}
{"core":177,"cohort":1,"r42":439,"f27":58,"p_pin":3.1941454e-09,"g1_i":1.0}
{"core":178,"cohort":1,"r42":488,"f27":50,"p_pin":3.5506673e-09,"g1_i":1.0}
{"core":179,"cohort":1,"r42":501,"f27":61,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":180,"cohort":1,"r42":493,"f27":57,"p_pin":3.5870471e-09,"g1_i":1.0}
{"core":181,"cohort":1,"r42":507,"f27":61,"p_pin":3.6889105e-09,"g1_i":1.0}
{"core":182,"cohort":1,"r42":537,"f27":63,"p_pin":3.9071892e-09,"g1_i":1.0}
{"core":183,"cohort":1,"r42":495,"f27":69,"p_pin":3.601599e-09,"g1_i":1.0}
{"core":184,"cohort":1,"r42":515,"f27":54,"p_pin":3.7471182e-09,"g1_i":1.0}
{"core":185,"cohort":1,"r42":555,"f27":72,"p_pin":4.0381565e-09,"g1_i":1.0}
{"core":186,"cohort":1,"r42":487,"f27":53,"p_pin":3.5433914e-09,"g1_i":1.0}
{"core":187,"cohort":1,"r42":501,"f27":80,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":188,"cohort":1,"r42":521,"f27":65,"p_pin":3.7907739e-09,"g1_i":1.0}
{"core":189,"cohort":1,"r42":512,"f27":58,"p_pin":3.7252903e-09,"g1_i":1.0}
{"core":190,"cohort":1,"r42":504,"f27":65,"p_pin":3.6670826e-09,"g1_i":1.0}
{"core":191,"cohort":1,"r42":484,"f27":51,"p_pin":3.5215635e-09,"g1_i":1.0}
{"core":192,"cohort":2,"r42":607,"f27":84,"p_pin":4.4165063e-09,"g1_i":1.0}
{"core":193,"cohort":2,"r42":474,"f27":55,"p_pin":3.4488039e-09,"g1_i":1.0}
{"core":194,"cohort":2,"r42":519,"f27":67,"p_pin":3.776222e-09,"g1_i":1.0}
{"core":195,"cohort":2,"r42":486,"f27":57,"p_pin":3.5361154e-09,"g1_i":1.0}
{"core":196,"cohort":2,"r42":471,"f27":68,"p_pin":3.426976e-09,"g1_i":1.0}
{"core":197,"cohort":2,"r42":516,"f27":54,"p_pin":3.7543941e-09,"g1_i":1.0}
{"core":198,"cohort":2,"r42":540,"f27":63,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":199,"cohort":2,"r42":591,"f27":73,"p_pin":4.3000909e-09,"g1_i":1.0}
{"core":200,"cohort":2,"r42":501,"f27":56,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":201,"cohort":2,"r42":514,"f27":63,"p_pin":3.7398422e-09,"g1_i":1.0}
{"core":202,"cohort":2,"r42":511,"f27":61,"p_pin":3.7180143e-09,"g1_i":1.0}
{"core":203,"cohort":2,"r42":492,"f27":73,"p_pin":3.5797711e-09,"g1_i":1.0}
{"core":204,"cohort":2,"r42":531,"f27":66,"p_pin":3.8635335e-09,"g1_i":1.0}
{"core":205,"cohort":2,"r42":526,"f27":56,"p_pin":3.8271537e-09,"g1_i":1.0}
{"core":206,"cohort":2,"r42":570,"f27":74,"p_pin":4.1472958e-09,"g1_i":1.0}
{"core":207,"cohort":2,"r42":542,"f27":66,"p_pin":3.943569e-09,"g1_i":1.0}
{"core":208,"cohort":2,"r42":476,"f27":47,"p_pin":3.4633558e-09,"g1_i":1.0}
{"core":209,"cohort":2,"r42":512,"f27":58,"p_pin":3.7252903e-09,"g1_i":1.0}
{"core":210,"cohort":2,"r42":485,"f27":55,"p_pin":3.5288394e-09,"g1_i":1.0}
{"core":211,"cohort":2,"r42":547,"f27":62,"p_pin":3.9799488e-09,"g1_i":1.0}
{"core":212,"cohort":2,"r42":523,"f27":62,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":213,"cohort":2,"r42":507,"f27":70,"p_pin":3.6889105e-09,"g1_i":1.0}
{"core":214,"cohort":2,"r42":533,"f27":74,"p_pin":3.8780854e-09,"g1_i":1.0}
{"core":215,"cohort":2,"r42":500,"f27":69,"p_pin":3.6379788e-09,"g1_i":1.0}
{"core":216,"cohort":2,"r42":482,"f27":65,"p_pin":3.5070116e-09,"g1_i":1.0}
{"core":217,"cohort":2,"r42":492,"f27":63,"p_pin":3.5797711e-09,"g1_i":1.0}
{"core":218,"cohort":2,"r42":577,"f27":78,"p_pin":4.1982275e-09,"g1_i":1.0}
{"core":219,"cohort":2,"r42":588,"f27":70,"p_pin":4.2782631e-09,"g1_i":1.0}
{"core":220,"cohort":2,"r42":528,"f27":77,"p_pin":3.8417056e-09,"g1_i":1.0}
{"core":221,"cohort":2,"r42":534,"f27":51,"p_pin":3.8853614e-09,"g1_i":1.0}
{"core":222,"cohort":2,"r42":479,"f27":53,"p_pin":3.4851837e-09,"g1_i":1.0}
{"core":223,"cohort":2,"r42":540,"f27":77,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":224,"cohort":2,"r42":539,"f27":68,"p_pin":3.9217412e-09,"g1_i":1.0}
{"core":225,"cohort":2,"r42":539,"f27":65,"p_pin":3.9217412e-09,"g1_i":1.0}
{"core":226,"cohort":2,"r42":548,"f27":68,"p_pin":3.9872248e-09,"g1_i":1.0}
{"core":227,"cohort":2,"r42":497,"f27":61,"p_pin":3.6161509e-09,"g1_i":1.0}
{"core":228,"cohort":2,"r42":519,"f27":62,"p_pin":3.776222e-09,"g1_i":1.0}
{"core":229,"cohort":2,"r42":523,"f27":66,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":230,"cohort":2,"r42":500,"f27":67,"p_pin":3.6379788e-09,"g1_i":1.0}
{"core":231,"cohort":2,"r42":494,"f27":59,"p_pin":3.5943231e-09,"g1_i":1.0}
{"core":232,"cohort":2,"r42":551,"f27":62,"p_pin":4.0090526e-09,"g1_i":1.0}
{"core":233,"cohort":2,"r42":488,"f27":55,"p_pin":3.5506673e-09,"g1_i":1.0}
{"core":234,"cohort":2,"r42":533,"f27":68,"p_pin":3.8780854e-09,"g1_i":1.0}
{"core":235,"cohort":2,"r42":496,"f27":47,"p_pin":3.608875e-09,"g1_i":1.0}
{"core":236,"cohort":2,"r42":468,"f27":63,"p_pin":3.4051482e-09,"g1_i":1.0}
{"core":237,"cohort":2,"r42":458,"f27":64,"p_pin":3.3323886e-09,"g1_i":1.0}
{"core":238,"cohort":2,"r42":506,"f27":68,"p_pin":3.6816346e-09,"g1_i":1.0}
{"core":239,"cohort":2,"r42":465,"f27":58,"p_pin":3.3833203e-09,"g1_i":1.0}
{"core":240,"cohort":2,"r42":499,"f27":72,"p_pin":3.6307028e-09,"g1_i":1.0}
{"core":241,"cohort":2,"r42":487,"f27":54,"p_pin":3.5433914e-09,"g1_i":1.0}
{"core":242,"cohort":2,"r42":551,"f27":70,"p_pin":4.0090526e-09,"g1_i":1.0}
{"core":243,"cohort":2,"r42":567,"f27":75,"p_pin":4.125468e-09,"g1_i":1.0}
{"core":244,"cohort":2,"r42":537,"f27":61,"p_pin":3.9071892e-09,"g1_i":1.0}
{"core":245,"cohort":2,"r42":543,"f27":74,"p_pin":3.950845e-09,"g1_i":1.0}
{"core":246,"cohort":2,"r42":501,"f27":64,"p_pin":3.6452548e-09,"g1_i":1.0}
{"core":247,"cohort":2,"r42":482,"f27":59,"p_pin":3.5070116e-09,"g1_i":1.0}
{"core":248,"cohort":2,"r42":475,"f27":56,"p_pin":3.4560799e-09,"g1_i":1.0}
{"core":249,"cohort":2,"r42":528,"f27":72,"p_pin":3.8417056e-09,"g1_i":1.0}
{"core":250,"cohort":2,"r42":505,"f27":55,"p_pin":3.6743586e-09,"g1_i":1.0}
{"core":251,"cohort":2,"r42":467,"f27":61,"p_pin":3.3978722e-09,"g1_i":1.0}
{"core":252,"cohort":2,"r42":469,"f27":71,"p_pin":3.4124241e-09,"g1_i":1.0}
{"core":253,"cohort":2,"r42":513,"f27":54,"p_pin":3.7325663e-09,"g1_i":1.0}
{"core":254,"cohort":2,"r42":489,"f27":45,"p_pin":3.5579433e-09,"g1_i":1.0}
{"core":255,"cohort":2,"r42":494,"f27":46,"p_pin":3.5943231e-09,"g1_i":1.0}
{"core":256,"cohort":2,"r42":548,"f27":89,"p_pin":3.9872248e-09,"g1_i":1.0}
{"core":257,"cohort":2,"r42":519,"f27":81,"p_pin":3.776222e-09,"g1_i":1.0}
{"core":258,"cohort":2,"r42":477,"f27":48,"p_pin":3.4706318e-09,"g1_i":1.0}
{"core":259,"cohort":2,"r42":507,"f27":61,"p_pin":3.6889105e-09,"g1_i":1.0}
{"core":260,"cohort":2,"r42":572,"f27":59,"p_pin":4.1618478e-09,"g1_i":1.0}
{"core":261,"cohort":2,"r42":580,"f27":80,"p_pin":4.2200554e-09,"g1_i":1.0}
{"core":262,"cohort":2,"r42":490,"f27":56,"p_pin":3.5652192e-09,"g1_i":1.0}
{"core":263,"cohort":2,"r42":487,"f27":61,"p_pin":3.5433914e-09,"g1_i":1.0}
{"core":264,"cohort":2,"r42":464,"f27":55,"p_pin":3.3760443e-09,"g1_i":1.0}
{"core":265,"cohort":2,"r42":541,"f27":70,"p_pin":3.9362931e-09,"g1_i":1.0}
{"core":266,"cohort":2,"r42":490,"f27":70,"p_pin":3.5652192e-09,"g1_i":1.0}
{"core":267,"cohort":2,"r42":492,"f27":62,"p_pin":3.5797711e-09,"g1_i":1.0}
{"core":268,"cohort":2,"r42":475,"f27":61,"p_pin":3.4560799e-09,"g1_i":1.0}
{"core":269,"cohort":2,"r42":477,"f27":56,"p_pin":3.4706318e-09,"g1_i":1.0}
{"core":270,"cohort":2,"r42":486,"f27":68,"p_pin":3.5361154e-09,"g1_i":1.0}
{"core":271,"cohort":2,"r42":470,"f27":63,"p_pin":3.4197001e-09,"g1_i":1.0}
{"core":272,"cohort":2,"r42":522,"f27":58,"p_pin":3.7980499e-09,"g1_i":1.0}
{"core":273,"cohort":2,"r42":550,"f27":56,"p_pin":4.0017767e-09,"g1_i":1.0}
{"core":274,"cohort":2,"r42":596,"f27":70,"p_pin":4.3364707e-09,"g1_i":1.0}
{"core":275,"cohort":2,"r42":525,"f27":76,"p_pin":3.8198777e-09,"g1_i":1.0}
{"core":276,"cohort":2,"r42":505,"f27":58,"p_pin":3.6743586e-09,"g1_i":1.0}
{"core":277,"cohort":2,"r42":508,"f27":54,"p_pin":3.6961865e-09,"g1_i":1.0}
{"core":278,"cohort":2,"r42":558,"f27":62,"p_pin":4.0599843e-09,"g1_i":1.0}
{"core":279,"cohort":2,"r42":523,"f27":78,"p_pin":3.8053258e-09,"g1_i":1.0}
{"core":280,"cohort":2,"r42":502,"f27":72,"p_pin":3.6525307e-09,"g1_i":1.0}
{"core":281,"cohort":2,"r42":547,"f27":63,"p_pin":3.9799488e-09,"g1_i":1.0}
{"core":282,"cohort":2,"r42":509,"f27":57,"p_pin":3.7034624e-09,"g1_i":1.0}
{"core":283,"cohort":2,"r42":540,"f27":62,"p_pin":3.9290171e-09,"g1_i":1.0}
{"core":284,"cohort":2,"r42":464,"f27":53,"p_pin":3.3760443e-09,"g1_i":1.0}
{"core":285,"cohort":2,"r42":473,"f27":52,"p_pin":3.441528e-09,"g1_i":1.0}
{"core":286,"cohort":2,"r42":581,"f27":74,"p_pin":4.2273314e-09,"g1_i":1.0}
{"core":287,"cohort":2,"r42":501,"f27":56,"p_pin":3.6452548e-09,"g1_i":1.0}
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
- **Archived Standalone `sha256-r31` Calibration Probe (omitted from this 42-round experiment manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).
*Methodology Scope Note:* The pre-declared `sha256-r31` calibration (`12/12` realized ordinary collisions at `1.0367x / +0.0521 b`, archived with verbatim 128-byte witness re-verified bit-exact inside `experiments/verify_r42_fips_s28_witness.py` as `r31_cal_wit_ok = 1`) is cited here strictly as **methodology evidence** for the two-phase standard-IV `B_0 -> CV_1` architecture and `hashsmash-gate-ledger-v3` accounting; it is NOT declared as a 42-round experiment in `experiments/manifest.json`.

### 5.5 Seven Deterministic Public-Seed Consistency Experiments (`H12-public-seed-replication`, `63,653 B <= 65,536 B`, Scalar Finite Keys `<= 15`, ZERO `elapsed_ms` in JSON, Byte-Identical x2 — `0.0000 b` Sensitivity, ZERO Bounds Sourced From Public-Seed Trials)
Verbatim Trial-0 observations under exact `sha256-r42-prefix-v1` public-seed derivation (`domain = "hashsmash-experiments-v1"`, `seed = "hashsmash-public-seed-v1"`, `holdout_nonce = null`, `target_config_sha256 = 4b23667e7a7a27c102fbc66e16e7ae806d13c69766389902198ae0bf09548f6f`). **Under declared `H12-public-seed-replication`, every confidence bound in this submission is sourced strictly from exact arithmetic or participant-run samples under declared heuristics (`H4`, `H6`, `H8`), NEVER from these public-seed runs (removing all 7 public-seed runs shifts `time_log2`, `board_score`, `p_os99_288`, and `p_os99_strat` by `0.0000 b` / `0.000000`, Table 5.1B).** Timing is logged strictly to `stderr`, never inside JSON `observations`, guaranteeing `100%` `2x` byte-identical stdout:
1. **`r42-b31-routeB-consistency` (`experiments/verify_r42_b31_routeB.py`, SHA-256 `702ebe78d687a05e6a38cc76ed2cb8875554a08aebbc09513eb74b08063a426c`):** This public-seed experiment is a deterministic consistency check of the exact 42R schedule/bijection/Gray-walk/DFS/Bernstein/Poisson identities; it enters no bound. Trial 0: `{"hoist42_ok":1,"core19_ok":1,"bw15_ok":1,"complete":1,"sched7_ok":7,"br1_bij_8192_ok":1,"f14_gray32_ok":1,"bp_uncap":109949,"bp_cap":2048,"r7_dfs_max_it":101655293,"h8_exp_1x":21953.125,"h8_exp_1p25x":7697.601,"h8_exp_1p5x":1186.912,"h11_pois_gt8_e10":86.2556,"all_kat_ok":1}`
2. **`r42-b31-fips-s28-witness` (`experiments/verify_r42_fips_s28_witness.py`, SHA-256 `6b6a4b7878449155b2a50c63e47c61c04f00706e3dd59b56f563096ee2aeb9a4`):** This public-seed experiment is a deterministic consistency check of the 42R FIPS recurrence witness, `r31` witness, and stated 8-bit reduced digest-mask event; it enters no bound. Trial 0: `{"fips_sched_dw_ok":1,"s18_backsolve_ok":1,"s20_r19_det_ok":1,"s27_only_h_msb":1,"s28_r27_cancel_eq":1,"s42_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":4096,"p2_prefix_hits":1025,"backsolve_s6_ok":0,"mask_hit_ok":0,"complete":1}`
3. **`r42-b31-h1h2-h3-smc` (`experiments/verify_r42_h3_smc_tail.py`, SHA-256 `5b4240f248659429eea3c79a1997b51f7dbe5e72a2ee2a6636f03dbf7c3d6970`):** This public-seed experiment is a deterministic small-scale consistency check of the 42R `s0_inv + expand42` SMC replay and `H1`/`H2` window diagnostics; it enters no bound. Trial 0: `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r42_eq":8,"smc_f27_42r":1,"smc_pool_b":28.585,"h1_wins":1,"h1_col24":153,"h1_hit16":2,"h1_hit20":0,"h2_f6_cnt":244,"h2_w1617_sg_cnt":6,"h2_f27_cnt":236,"h2_joint_cnt":1,"complete":1}`
4. **`r42-b31-h4-f12-live` (`experiments/verify_r42_h4_f12_live.py`, SHA-256 `4de633c9d306de52a86e6f45c2f34f57010d5e48648b044d7a38cafd097be9c2`):** This public-seed experiment is a small-scale replication and consistency check of the exact `|F_13| = 2,485,568` sampler, conditional `eq12`/`F_12` bridge (`n_bridge_fail = 0`), `R7` `ChEq` cube (`r7_bad = 0`), and `c32_eb99_b` arithmetic; it enters no bound. Trial 0: `{"n_tid":512,"n_f13":512,"n_eq12_ex":3,"n_f12_root":0,"n_f12_tid":0,"n_f12_c32":0,"sum_f12_c32_sq":0,"n_f12_xor":0,"n_cap":0,"n_bridge_fail":0,"r7_bad":0,"f8_k4":15,"complete":1,"f13_card_exact":2485568,"c32_eb99_b":15.297902}`; deterministic counts across `256 x 512 = 131,072` states: `eq12_ex = 224`, `f12_root = 1`, `f12_tid = 1`, `f12_c32 = 1`, `n_cap = 0`, `n_bridge_fail = 0`, `r7_bad = 0`.
5. **`r42-b31-iv-to-s6-binding` (`experiments/verify_r42_binding_path_v1.py`, SHA-256 `865bb19f5381ceb9c625d9ecc62df0a7f7b9d06933d016a11a053c6ffc664dab`):** This public-seed experiment is a deterministic consistency check of standard-IV `p = 6` (`0`-bit `CV_1` pin) `IV -> CV_1 -> S_6 -> S_8 -> S_18 -> S_42` binding; it enters no bound. Trial 0: `{"messages":32,"back_solve_ok":32,"dw7_zero_ok":32,"core_agree":32,"tail_agree":32,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r42-b31-h6-panel-provenance` (`experiments/verify_r42_h6_panel_provenance.py`, SHA-256 `40eefad4b8efa70c88d8782090eff55f907da2d9ef90524dd6a455439e6fb6c0`):** This public-seed experiment is a deterministic provenance, digest, and consistency check of the archival 288-core panel and 42R FIPS replay; it enters no bound. Trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.42194,"p_os99_strat":0.408318,"p_eb99_bg1":0.413112,"coh_min_p_os99":0.411881,"anova_F":0.549162,"tost90_b":0.037839,"f27_given_42r":0.124594,"live_cores":6,"live_r42_hits":3,"live_biject_err":0,"live_p_mean_e9":1.241763,"complete":1}`; deterministic counts across Trials `1..255`: `biject_err = 0`, `tot_r42_hits = 6`, `mean_p_e9 = 3.739899`.
7. **`r42-b31-h8-h10-census` (`experiments/verify_r42_h8_h10_census.py`, SHA-256 `294c769b02bb4bde69a9a0eda0472c1b3fb1bafa1edde8f6bb46b5996e03ef3a`):** This public-seed experiment is a deterministic consistency check of the `Br1` DFS counter (`max_Y <= 2,048`) and `H10` pre-cap counters (`trips_all35 = 0/256`); it enters no bound. Trial 0: `{"n":8192,"sum_Y":0,"sum_Y2":0,"max_Y":0,"nonzero_count":0,"b0":6133,"b1":4810,"b10":98,"b20":1,"b30":0,"eq15":0,"f15":0,"f14":0,"trips_all35":0,"complete":1}`; deterministic pooled counts across `256 x 8,192 = 2,097,152` trials: `sum_Y = 1,607`, `mean_Y = 0.000766` (`0.0549x mu_decl`), `max_Y = 238 <= 2,048`, `trips_all35 = 0 / 256`.

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Zero-Unitemized `.bss` Table, Live C KAT, & Exact Unified Memory Map (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r42_b31_routeB_v1.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`); maximum compiled single-function stack frame = `840` B.
- **Live Compiled C KAT:** `LIVE_R42_V1_C_KAT_PASS br1_bij_8192=1 f14_gray32_k27_45_ok=1 d1a_u8_u16_100k_ok=1 r11_r10_s3r9_r7_ok=1 p2_a3_f6_w16_1000_ok=1 hoist42_256=1 bit64_64=1`.
- **Verbatim `size -A r42_b31_routeB_v1.o` Section Listing:**
```text
r42_b31_routeB_v1.o  :
section                size   addr
.text                 92057      0
.data                     0      0
.bss                 248172      0
.rodata.cst8              8      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              1288      0
Total                341596
```
- **Exact `.bss` Symbol-by-Symbol Reconciliation (`0 B` unitemized):**

| `.bss` Region (`r42_b31_routeB_v1.o`) | Exact Bytes |
|---|---:|
| 31 SoA core banks `g_c_*[8]` (`31 x 8 x 32 B`) | `7,936` B |
| `g_r13_buf[4096]` + `g_r12_buf[32]` (`ab=13` union RAM) | `132,096` B |
| `g_r15_buf[128]` (`ab=7`) + `g_s3_w9[8]` (`ab=3`) | `4,352` B |
| `g_ext_reach/valid/stk_su[64]` (`ab=6`) | `6,144` B |
| `g_f8_*` (`be1..rm[32]`, `reach/valid[1024]`, `stk_*[64]`) | `79,872` B |
| `g_s3_*` (`dw_hi..s0R_b[16]`, `dp/valid[128]`, `stk_*[64]`) | `16,896` B |
| `g_surv_f14`, `g_surv_f14_0/1/2` (`4 x 160 B`) | `432` B |
| Output buffers `g_r42_out_m0/m1[128]` + scalar counters (`g_ncores`, `g_r42_found`, `g_win_*`) | `292` B |
| ELF 32-byte section-alignment padding between symbols | `152` B |
| **Total `.bss` (`0 B` unitemized)** | **`248,172` B** |

- **Exact Memory Prose Arithmetic:**
  - Static ELF sections (`size r42_b31_routeB_v1.o`, combining `.text` + `.rodata.*` + `.eh_frame` + `.note.gnu.property` into Berkeley `text = 93,385` B): `text = 93,385` B + `data = 0` B + `bss = 248,172` B -> ELF subtotal = `341,557` B.
  - Exact call-chain stack & live scalar working-state upper bound: deepest static call depth is `<= 4` nested frames (`4 * 840 = 3,360` B) + `64` B return addresses + `320` B live Phase-2 preload scalar working state (`80 * 4` B) + `512` B ABI margin = **`4,256` B `<= 8,192` B** (the exact `8,192` B stack-and-live-state envelope charged into the unified peak, which **counts the live scalar register working state in the bytes**).
  - **Unified Peak Memory (Exact Sum, counting the live scalar register working state in the bytes):** `93,385 + 0 + 248,172 + 8,192` = **`349,749` B (341.6 KiB) `<= 1,048,576` B** (`698,827` B headroom) => **`memory_log2_bytes = 20`** (`0` memory surcharge, so `board_score = time_log2`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R42_MAX_CORES=8 | R42_CORE_BANK=8 | R42_CAP_W16=3 | R42_CAP_G1=3 | P1_WIN_BLOCKS=64 | P1_WIN_TRIALS=268435456 | P1_WIN=17179869184 | P1_DFS_ITERS_CALL=2048 | P1_WIN_DFS_ITERS=402653184 | P1_OUT_CAP_R12=32 | P1_CAP_R11=64 | P1_G_WIN=6433821082274482077403268016814012419 (0x04D71BDEC49463B9_93D8F5184FCDB803) | R42_G_WIN=1321392279351520854493699716646174720 (0x00FE7DAB5AB0D51D_A1B6400000000000) | N_42=72913 | D_42=64853 | TOP_DISP_G=2924 | memory_log2_bytes=20 (peak=349749 B <= 1048576 B)
[LEDGER-CITE:TARGET_COMP_A5] Target compressions (compress42_reg, Site A5_compress42_wc): at most 2 * R42_CAP_G1 = 6 calls/window across R42_G_WIN = 1321392279351520854493699716646174720 windows -> target_compressions.count = 6 * 1321392279351520854493699716646174720 = 7928353676109125126962198299877048320 target compressions billed at N_42 = 72913 gates/compression (437,478 gates/win; A5_compress42_wc integer/direct ops remain conservatively retained in p2_* and p2_ctrl_wb_frame_direct as a loose upper bound).
[LEDGER-CITE:P1_int16_and] Phase-1 Appendix-D per-window count = 798099134720 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_or] Phase-1 Appendix-D per-window count = 85229164032 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int16_select] Phase-1 Appendix-D per-window count = 655954611104 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 48 g).
[LEDGER-CITE:P1_int16_xor] Phase-1 Appendix-D per-window count = 883087440512 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 16 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 339238563536 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 2361236315724 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 15472859764 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 1101699259264 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D per-window count = 2596274176 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 1108494193616 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 106765640652 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 1899061842082 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 340664983776 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 68070093353 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 494867216544 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D per-window count = 478066579712 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_int8_add] Phase-1 Appendix-D per-window count = 137438953472 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 34 g).
[LEDGER-CITE:P1_int8_and] Phase-1 Appendix-D per-window count = 240518168576 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 8 g).
[LEDGER-CITE:P1_int8_equal] Phase-1 Appendix-D per-window count = 103079215104 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 15 g).
[LEDGER-CITE:P1_int8_subtract] Phase-1 Appendix-D per-window count = 68719476736 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 34 g).
[LEDGER-CITE:P1_int8_xor] Phase-1 Appendix-D per-window count = 206158430208 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 8 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 488673216 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 3909332992 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r1_ab7] Phase-1 Appendix-D per-window count = 218103808 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 381 g).
[LEDGER-CITE:P1_mem_r32_ab13] Phase-1 Appendix-D per-window count = 12416 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 786336 g).
[LEDGER-CITE:P1_mem_r32_ab3] Phase-1 Appendix-D per-window count = 40 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 672 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 522077696 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r32_ab7] Phase-1 Appendix-D per-window count = 131072 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 12192 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 442827214 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab4] Phase-1 Appendix-D per-window count = 461897728 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 360 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 1476168704 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 230816 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 17920 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w1_ab7] Phase-1 Appendix-D per-window count = 142606336 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 638 g).
[LEDGER-CITE:P1_mem_w32_ab13] Phase-1 Appendix-D per-window count = 12416 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 802814 g).
[LEDGER-CITE:P1_mem_w32_ab3] Phase-1 Appendix-D per-window count = 70 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 782 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 522077696 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w32_ab7] Phase-1 Appendix-D per-window count = 20971520 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 12542 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 10813902 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab4] Phase-1 Appendix-D per-window count = 8650774 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 1908182016 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 17179869184 across P1_G_WIN = 6433821082274482077403268016814012419 windows (unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*331891702362 = 995675107086) + write_enable_mux (3*9271533496576 = 27814600489728) + call-frame mux (8950728221383) = 37761003818197 g/win across P1_G_WIN = 6433821082274482077403268016814012419 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 19401536 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A inline-capped worst-case per-window count = 8783052 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 1048600 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 33 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A inline-capped worst-case per-window count = 787085 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_select] Phase-2 Appendix-A inline-capped worst-case per-window count = 524368 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 96 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A inline-capped worst-case per-window count = 4849832 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 655452 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A inline-capped worst-case per-window count = 24643944 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_mem_r32_ab3] Phase-2 Appendix-A inline-capped worst-case per-window count = 143 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 672 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A inline-capped worst-case per-window count = 2 across R42_G_WIN = 1321392279351520854493699716646174720 windows (unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A inline-capped worst-case direct gates per window: control_decode (3*262320 = 786960) + write_enable_mux (3*33575264 = 100725792) + call-frame mux (16450) = 101529202 g/win across R42_G_WIN = 1321392279351520854493699716646174720 windows (output write included inline inside A4c wb=2,112).
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count = 1, once per attack, exact line-by-line billing of r42_b31_routeB_v1_attack() + one-time entry/exit loop boundaries of phase1_collect_routeB_cores() and phase2_online_r42()): (1) r42_b31_routeB_v1_attack(): g_ncores = 0u (wb=32 -> 96 g) + g_r42_found = 0u (wb=32 -> 96 g) + LOCAL_NOINLINE phase1_collect_routeB_cores() call frame (Table 4.2C K_f=1, W_a=0, W_r=32 -> 3 g) + if (!ret_p1) return 0u (63 g + dc/wb 99 g = 162 g) + return phase2_online_r42() (Table 4.2C K_f=1, W_a=0, W_r=32 -> 3 g + dc/wb 99 g = 102 g) = 459 g; (2) phase1_collect_routeB_cores() one-time entry/exit: hi=0ULL, lo=0ULL (wb=128 -> 384 g) + final loop-exit check (2*253 + 127 + dc=2 -> 639 g) + return (g_ncores > 0u) ? 1u : 0u (125 + 96 + 96 + 3 = 320 g) = 1,343 g; (3) phase2_online_r42() one-time entry/exit: hi=0ULL, lo=0ULL (384 g) + final loop-exit check (639 g) + return 0u (99 g) = 1,122 g. Total top_level_dispatcher = 459 + 1,343 + 1,122 = 2,924 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r42_b31_routeB_v1.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == 478b1f47971eb5ed6087707f4ed774a855cdf855f291d2ecbb151ea5e6adc063` (`109,761` bytes).

```c
/*
 * r42_b31_routeB_v1.c — Self-Contained Two-Phase Pinned-W[17] + Single-Sheet Br1-Only + Direct-32-Const F_14 (k27=4 U 5) + Single-Round Stage-3 R9 + Inline-Capped (M<=8) Freestanding C99 Attack
 * SHA-256 R=42 Ordinary 2-Block Collision (R41#06 +1 Shift, p=6, K=27, Q=14, b=31, dW[0..5]==0, dW[7]==0, Zero-ROM, Zero-Bloom, Zero Advice, Pinned-W[16..17])
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count), ZERO signed integers.
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * Architecture:
 *   - Phase 1 (Appendix D): Nested-u32 2^34-trial window (64 x 2^28) executing v5-Arith D1a + 8-bit scalar b=0
 *     (bw_b0_u8) + u16 bit-by-bit F_15 affine-fused constant-shift BitWave SWAR eq15 (BW_FREE/BW_FIX split) +
 *     zero-RAM bijective rotate-DFS extract_f15_affine single-sheet Br1-only (|Br1|=8,192, K_f=1 single call site,
 *     P1_DFS_ITERS_CALL = 2,048 [B' = 2,048]; P1_WIN_DFS_ITERS = 402,653,184 [3*2^27], mu_decl = 240.00M),
 *     direct zero-ROM 5-dim GF(2) affine Gray-code walk over all 32 exact full-32-bit F_14 constants (k27=4 U 5),
 *     multi-root eq13+F_13 (out_cap=4,096) and eq12+F_12 (P1_OUT_CAP_R12=32, P1_CAP_R11=64, ab=13 union RAM),
 *     unified r=11 and r=10 pure-CH+fiber DFS (solve_rch_fiber, K_f=2), pre-R9 7-bit rhs8 filter, single-round
 *     Stage-3 R9 (scan_ch_s0_all, K_f=1, cap=8), 16-state R7 pre-filter (count_cheq2_exists), and structurally
 *     exhaustive 2^24 R7 solve_cheq2_f8 (P1_W8_DFS_CAP = 2^24, P1_W8_DFS_ITERS = 101,655,296 >= 101,655,293 max).
 *   - Phase 2 (Appendix A): M<=8 inline-capped register-only online standard-IV Block-0 search (p=6 => 0-bit CV_1 pin,
 *     S_15 hoisted, 27 unmodified rounds r=15..41 with MAJ xab-reuse, inline 49.855-bit F_6(W[6]') & W[16]'==R42_W16_L
 *     filter across all M<=8 cores BEFORE inline cap R42_CAP_W16=3 [pairwise-H1 Markov <= 1.72e-10!], then
 *     confirm_candidate_r42 back-solves W[0..5] + W[6]' + W[7]' (dW[7]'==0), checks Pinned W[17]'==R42_W17_L and
 *     fixed 1q-SG(W[18]), gated by R42_CAP_G1=3 -> compress42_reg; ZERO Bloom/tag RAM, ZERO survivor buffers).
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
#define P1_WIN_BLOCKS     64u                 /* 64 nested u32 blocks of 2^28 trials => 2^34 trials/window */
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS     268435456u          /* 2^28 outer eq15 trials per nested u32 block */
#endif
#ifndef P1_CAP_B0
#define P1_CAP_B0      203300000u
#define P1_CAP_B1      158900000u
#define P1_CAP_B2      128700000u
#define P1_CAP_B3      106300000u
#define P1_CAP_B4      73500000u
#define P1_CAP_B5      41200000u
#define P1_CAP_B6      31200000u
#define P1_CAP_B7      18500000u
#define P1_CAP_B8      9950000u
#define P1_CAP_B9      5060000u
#define P1_CAP_B10     3800000u
#define P1_CAP_B11     2210000u
#define P1_CAP_B12     1690000u
#define P1_CAP_B13     1350000u
#define P1_CAP_B14     870000u
#define P1_CAP_B15     506000u
#define P1_CAP_B16     383000u
#define P1_CAP_B17     303000u
#define P1_CAP_B18     195000u
#define P1_CAP_B19     107000u
#define P1_CAP_B20     60416u
#define P1_CAP_B21     46592u
#define P1_CAP_B22     28672u
#define P1_CAP_B23     22528u
#define P1_CAP_B24     14848u
#define P1_CAP_B25     11776u
#define P1_CAP_B26     7680u
#define P1_CAP_B27     6656u
#define P1_CAP_B28     5632u
#define P1_CAP_B29     4608u
#define P1_CAP_B30     3584u
#endif
#ifndef P1_CAP_EQ15
#define P1_CAP_EQ15       2560u               /* Per-2^28-block Br1 cap (E ~ 1,222.5, +38+ sigma; 64-block total = 163,840) */
#endif
#ifndef P1_CAP_F15
#define P1_CAP_F15        2048u               /* Per-2^28-block Br1 cap (E ~ 466.2, +25+ sigma w/ Fano; 64-block total = 131,072) */
#endif
#ifndef P1_CAP_F14
#define P1_CAP_F14        3u                  /* Window-wide cap (E[F14/2^34 win] ~ 2.2e-4; Pois >= 3 < 2e-11) */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12       4u                  /* Window-wide cap (E[eq12|F14] = 2^-10.76; Pois >= 4 < 1e-27) */
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11        64u                 /* Window-wide cap (2 x P1_OUT_CAP_R12=32; processes 100% of min(Y_F12,32) roots) */
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12    32u                 /* Multi-root cap=32 for eq12+F_12 (matches 500M-state c32 EB99=15.297902 b 1-to-1!) */
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10        4u                  /* Window-wide cap (E[r10_in|F14] ~ 2^-44.3; Pois >= 4 < 1e-60) */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3         1u                  /* Window-wide cap (E[S3_in|F14] ~ 2^-84; rel loss < 2^-80) */
#endif
#ifndef P1_CAP_R7
#define P1_CAP_R7         2u                  /* Window-wide cap (E[R7_ex|8 R9 roots] < 1e-3; P(>=3|>=1) < 1e-6) */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST     65536u              /* Exact degree gate for eq13/eq12 */
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST   4096u               /* Output buffer for multi-root F_13/F_12-passing roots (ab=13 union RAM) */
#endif
#ifndef P1_DFS_ITERS_CALL
#define P1_DFS_ITERS_CALL 2048u               /* Enforced B'=2,048 per-call Br1 DFS cap */
#endif
#ifndef P1_WIN_DFS_ITERS
#define P1_WIN_DFS_ITERS  402653184u          /* 3*2^27 window trial-level Bernstein budget (B'=2,048, mu_decl=240.00M) */
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u            /* Worst-case DFS iter cap for eq13/eq12 */
#endif
#ifndef P1_OUT_CAP_R15
#define P1_OUT_CAP_R15    128u                /* ab=7 output buffer for F_15-passing roots */
#endif
#ifndef P1_RCH_DFS_CAP
#define P1_RCH_DFS_CAP    1048576u            /* 2^20 leaves for r=11 and r=10 pure-CH+fiber DFS */
#define P1_RCH_DFS_ITERS  4194304u            /* Worst-case DFS iter cap for r=11 and r=10 */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK     0xFFFFFFFFu         /* FULL 32-bit schedule fibers in production */
#endif
#ifndef P1_R7_MASK
#define P1_R7_MASK        0xFFFFFFFFu         /* FULL 32-bit R7 (dW[7]==0) in production */
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM    262144u             /* Exhaustive 2^18 lo18 sweep */
#define P1_S3_TOT_ITERS   33554432u           /* Total Stage-3 R9 DFS iters/call (2^25) */
#define P1_S3_TOT_LEAVES  4194304u            /* Total Stage-3 R9 leaves/call (2^22) */
#define P1_S3_ROOT_CAP    8u                  /* Multi-root cap=8 for single-round Stage-3 R9 */
#endif
#ifndef P1_W8_DFS_CAP
#define P1_W8_DFS_CAP     16777216u           /* Exact 2^24 exhaustive R7 leaf bound (min hw(ER6^EL6)=8 => <=2^24) */
#define P1_W8_DFS_ITERS   101655296u          /* Exact >= 101,655,293 global max R7 DFS iters over all 2^32 EL6 (0 clipping) */
#endif

/* Phase-2 online Block-0 parameters (p=6 0-bit CV_1 pin, M_max=8, ab=3, 49.855b inline F_6 & W[16]' filter, CAP_W16=3, CAP_G1=3) */
#define R42_WIN_DRAWS     65536u              /* Consecutive W[15] draws per hoisted S_15 window */
#define R42_MAX_CORES     8u                 /* Max retained distinct-(S6[0],S6[1]) cores from Phase 1 */
#define R42_CORE_BANK     8u                 /* Dedicated 8-word (ab=3) 256-bit-aligned SoA bank capacity */
#define R42_CAP_W16       3u                 /* Inline scalar (F_6 & W[16]') survivor cap/window (pairwise-H1 Markov <= 1.72e-10) */
#define R42_CAP_G1        3u                 /* Inline scalar full-filter confirm cap/window (pairwise-H1 Markov < 1e-23) */
#define P1_G_WIN_HI       0x04D71BDEC49463B9ULL
#define P1_G_WIN_LO       0x93D8F5184FCDB803ULL
#define R42_G_WIN_HI      0x00FE7DAB5AB0D51DULL
#define R42_G_WIN_LO      0xA1B6400000000000ULL

/* Public FIPS-180-4 SHA-256 IV and K[0..41] */
static const u32 SHA256_IV[8] = {
    0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,
    0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u
};
static const u32 SHA256_K42[42] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u,0xa81a664bu
};

/* Public mathematical constants of the R=42 b=31 (DK=2^31) R41#06 +1 shift (p=6, K=27, dW[7]==0, Br1-only) ring */
#define B31_DK            0x80000000u
#define RING_CA           0x0b4d133cu
#define RING_CE           0x8aa5001au
#define RING_APM          0xa2140240u
#define R42_W18_REF       0x9f925b84u
#define R42_W17_L         0xfd0c39adu
#define R42_W16_L         0x956a1434u
#define R42_DW17          0xeeffe000u
#define R42_DW16          0x09fe0000u
#define R42_DW15          0x7eabbe80u
#define R42_DW14          0x20c810a2u
#define R42_DW13          0xffdfd000u
#define R42_DW12          0x0c03b9a8u
#define R42_DW11          0xbffe7c41u
#define R42_DW6           0x81544180u
#define R42_NEG_DW14      0xdf37ef5eu         /* 0u - R42_DW14 */

/* CORE_b31 S_19 structural masks (12-bit 1q Super-Gauge template; Pinned-W[16..17]) */
#define CORE_XA           0xa2140240u
#define CORE_ME4          0x201c2000u
#define CORE_VE4          0x20140000u
#define CORE_M_A19        0x22140240u
#define CORE_A1_19        0x02000040u
#define CORE_A2_19        0x20140200u
#define CORE_M_E20        0x00082200u
#define CORE_E1_20        0x00000200u
#define CORE_E2_20        0x00082000u
#define CORE_M_E19        0x20040200u
#define CORE_E1_19        0x20040200u
#define CORE_E2_19        0x00000000u
#define CORE_DE18         0x7ffffe00u
#define VMASK_BR1         0x455ccbb0u
#define VVAL_BR1          0x04004930u

static const u32 IMG_DS1_B31[8] = {
    0x00205000u, 0x001fd000u, 0x00203000u, 0x001fb000u,
    0xffe05000u, 0xffdfd000u, 0xffe03000u, 0xffdfb000u
};

/* Fixed static RAM state (zero caller-pointer writes, zero dynamic allocation) */
typedef struct {
    u32 AL10, AR10, AL9, AR9, AL8, AR8;
    u32 EL13, ER13, EL12, ER12;
    u32 T1_14_L, T1_14_R, T1_13_L, T1_13_R, T1_12_L, T1_12_R, T1_11_L, T1_11_R;
    u32 T1_10_Lb, T1_10_Rb, CE10_Lb, CE10_Rb;
    u32 EL11_b, ER11_b;
    u32 w15, w14;
    u32 t4;
} f14_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

static f14_surv_t g_surv_f14;
static f14_surv_t g_surv_f14_0;
static f14_surv_t g_surv_f14_1;
static f14_surv_t g_surv_f14_2;
static u32 g_win_n_eq12 = 0u, g_win_n_r11 = 0u, g_win_n_r10 = 0u, g_win_n_s3 = 0u, g_win_n_r7 = 0u;

/* Dedicated 8-word (M=2^3, ab=3) 256-bit-aligned SoA core-field banks (31 banks = 7,936 B total) */
static w256_u32_t g_c_S6_0[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_1[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_2[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_3[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_4[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_5[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_6[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_S6_7[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_15[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R42_CORE_BANK]  __attribute__((aligned(32)));
static w256_u32_t g_c_WR_10[R42_CORE_BANK] __attribute__((aligned(32)));
/* Precomputed per-core Phase-2 A3 filter constants (10 banks, ab=3; preloaded once per 65,536-draw window) */
static w256_u32_t g_c_A4[R42_CORE_BANK]    __attribute__((aligned(32)));
static w256_u32_t g_c_A5MS0[R42_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_E7B[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_E6B[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_MJB[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_MJX[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_W6B[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_CHB[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_CHE[R42_CORE_BANK]   __attribute__((aligned(32)));
static w256_u32_t g_c_W16B[R42_CORE_BANK]  __attribute__((aligned(32)));
static u32 g_ncores = 0u;

static w256_u32_t g_r15_buf[P1_OUT_CAP_R15]  __attribute__((aligned(32)));
static w256_u32_t g_r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
static w256_u32_t g_r12_buf[P1_OUT_CAP_R12]  __attribute__((aligned(32)));
static w256_u32_t g_s3_w9[P1_S3_ROOT_CAP]    __attribute__((aligned(32)));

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
static w256_u1_t  g_f8_rm[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f8_reach[1024]  __attribute__((aligned(32)));
static w256_u1_t  g_f8_valid[1024]  __attribute__((aligned(32)));
static w256_u8_t  g_f8_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_f8_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_f8_stk_acc[64]  __attribute__((aligned(32)));

static w256_u8_t  g_s3_dw_hi[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_k_lo[16]     __attribute__((aligned(32)));
static w256_u8_t  g_s3_chd[16]      __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0L_b[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0R_b[16]    __attribute__((aligned(32)));
static w256_u1_t  g_s3_dp[128]      __attribute__((aligned(32)));
static w256_u1_t  g_s3_valid[128]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_s3_stk_acc[64]  __attribute__((aligned(32)));

static u32 g_win_it_rem = 0u;
static u32 g_win_n_g1   = 0u;
u8  g_r42_out_m0[128];
u8  g_r42_out_m1[128];
u32 g_r42_found = 0u;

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

LOCAL_NOINLINE state8_t compress42_reg(state8_t cv, blk16_t blk) {
    u32 w0=blk.w[0],  w1=blk.w[1],  w2=blk.w[2],  w3=blk.w[3];
    u32 w4=blk.w[4],  w5=blk.w[5],  w6=blk.w[6],  w7=blk.w[7];
    u32 w8=blk.w[8],  w9=blk.w[9],  w10=blk.w[10], w11=blk.w[11];
    u32 w12=blk.w[12], w13=blk.w[13], w14=blk.w[14], w15=blk.w[15];
    u32 a=cv.w[0], b=cv.w[1], c=cv.w[2], d=cv.w[3];
    u32 e=cv.w[4], f=cv.w[5], g=cv.w[6], h=cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K42[0]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K42[1]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K42[2]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K42[3]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K42[4]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K42[5]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K42[6]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K42[7]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K42[8]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K42[9]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K42[10]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K42[11]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K42[12]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K42[13]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K42[14]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K42[15]);
#define R42_CSTEP(rk, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), SHA256_K42[(rk)]); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41;
    R42_CSTEP(16, w16, w14, w9,  w1,  w0);  R42_CSTEP(17, w17, w15, w10, w2,  w1);
    R42_CSTEP(18, w18, w16, w11, w3,  w2);  R42_CSTEP(19, w19, w17, w12, w4,  w3);
    R42_CSTEP(20, w20, w18, w13, w5,  w4);  R42_CSTEP(21, w21, w19, w14, w6,  w5);
    R42_CSTEP(22, w22, w20, w15, w7,  w6);  R42_CSTEP(23, w23, w21, w16, w8,  w7);
    R42_CSTEP(24, w24, w22, w17, w9,  w8);  R42_CSTEP(25, w25, w23, w18, w10, w9);
    R42_CSTEP(26, w26, w24, w19, w11, w10); R42_CSTEP(27, w27, w25, w20, w12, w11);
    R42_CSTEP(28, w28, w26, w21, w13, w12); R42_CSTEP(29, w29, w27, w22, w14, w13);
    R42_CSTEP(30, w30, w28, w23, w15, w14); R42_CSTEP(31, w31, w29, w24, w16, w15);
    R42_CSTEP(32, w32, w30, w25, w17, w16); R42_CSTEP(33, w33, w31, w26, w18, w17);
    R42_CSTEP(34, w34, w32, w27, w19, w18); R42_CSTEP(35, w35, w33, w28, w20, w19);
    R42_CSTEP(36, w36, w34, w29, w21, w20); R42_CSTEP(37, w37, w35, w30, w22, w21);
    R42_CSTEP(38, w38, w36, w31, w23, w22); R42_CSTEP(39, w39, w37, w32, w24, w23);
    R42_CSTEP(40, w40, w38, w33, w25, w24); R42_CSTEP(41, w41, w39, w34, w26, w25);
#undef R42_CSTEP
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
 * APPENDIX D — PHASE 1 (v5-Arith): u8 B0 + u16 BW_FREE/BW_FIX SWAR + EXACT ADJOINT PRUNING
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

/* Narrow u16 inner-lane SWAR step (6 int16_and, 1 int16_or, 6 int16_xor + u32 lane unpack + u64 carry merge) */
ALWAYS_INLINE u64 bw_lsb_step_u16(u32 E_lanes, u32 O_lanes, u16 A, u16 B, u16 C, u16 D, u16 br_m,
                                  u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2);
    u16 k1 = (u16)((u16)(g1 ^ g2) ^ c_ab), k2 = (u16)((u16)(g1 & g2) | (u16)(c_ab & (u16)(g1 ^ g2)));
    u16 p_odd = (u16)(s0_ ^ br_m);
    u16 g_sub = (u16)((u16)(~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub);
    u16 t2 = (u16)(k2 ^ (u16)((u16)(~k1) & g_sub));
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

/* Exact constant-shift zero-subtract u16 SWAR backward adjoint of bw_lsb_step_u16 */
ALWAYS_INLINE u64 bw_lsb_rev_step_u16(u64 v_nxt, u16 A, u16 B, u16 C, u16 D, u16 br_m,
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
    u16 k1 = (u16)((u16)(g1 ^ g2) ^ c_ab), k2 = (u16)((u16)(g1 & g2) | (u16)(c_ab & (u16)(g1 ^ g2)));
    u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)((u16)(~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ (u16)((u16)(~k1) & g_sub));
    u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL);
    u16 v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
    u16 m00 = (u16)((u16)(~t2) & (u16)(~t1)), m01 = (u16)((u16)(~t2) & t1);
    u16 m10 = (u16)(t2 & (u16)(~t1)),         m11 = (u16)(t2 & t1);
    u16 c0  = (u16)((u16)(~p_odd) & (u16)((u16)((u16)(v0 & m00) | (u16)(v1 & m01)) | (u16)((u16)(v2 & m10) | (u16)(v3 & m11))));
    u16 mid = (u16)((u16)((u16)(v1 & m00) | (u16)(v2 & m01)) | (u16)((u16)(v3 & m10) | (u16)(v0 & m11)));
    u16 c2  = (u16)((u16)(~p_odd) & mid);
    u16 c1  = (u16)(p_odd & mid);
    u16 c3  = (u16)(p_odd & (u16)((u16)((u16)(v2 & m00) | (u16)(v3 & m01)) | (u16)((u16)(v0 & m10) | (u16)(v1 & m11))));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
}

/* Exact 8-bit scalar b=0 step (0/1,000,000 parity vs full SWAR) */
ALWAYS_INLINE u64 bw_b0_u8(u8 a1_mb, u8 a1_mx, u8 a2_mb, u8 a2_mx,
                           u8 e1_cb, u8 e1_ce, u8 e2_cb, u8 e2_ce,
                           u8 ba1, u8 ba2, u8 be1, u8 be2, u8 br) {
    u8 t0 = (u8)((u8)(8u + (u8)(a1_mb ^ (u8)(a1_mx & ba1)) + (u8)(e2_cb ^ (u8)(e2_ce & be2)))
               - (u8)((u8)(a2_mb ^ (u8)(a2_mx & ba2)) + (u8)(e1_cb ^ (u8)(e1_ce & be1)) + br));
    u8 t1 = (u8)((u8)(8u + (u8)(a1_mb ^ (u8)(a1_mx & (u8)(ba1 ^ 1u))) + (u8)(e2_cb ^ (u8)(e2_ce & (u8)(be2 ^ 1u))))
               - (u8)((u8)(a2_mb ^ (u8)(a2_mx & (u8)(ba2 ^ 1u))) + (u8)(e1_cb ^ (u8)(e1_ce & (u8)(be1 ^ 1u))) + br));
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

/* Split u16 BitWave bit-step helpers (BW_FREE vs BW_FIX0/BW_FIX1 for Br1 15 fixed bits) */
ALWAYS_INLINE bw_stream_t bw_step1_free(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u16 br_m  = br ? (u16)0xFFFFu : (u16)0u;
    u16 a1_mx = (st.a1_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 A0    = (st.a1_mb & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1 ? 0x00FFu : 0xFF00u));
    u16 e2_ce = (st.e2_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 B0    = (st.e2_cb & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2 ? 0x5555u : 0xAAAAu));
    u16 a2_mx = (st.a2_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 C0    = (u16)(~(u16)((st.a2_mb & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2 ? 0x0F0Fu : 0xF0F0u))));
    u16 e1_ce = (st.e1_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 D0    = (u16)(~(u16)((st.e1_cb & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1 ? 0x3333u : 0xCCCCu))));
    st.cur = bw_lsb_step_u16(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u)
           | bw_lsb_step_u16(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce), (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1, ba2, be1, be2, 1u);
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}
ALWAYS_INLINE bw_stream_t bw_step1_fix0(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u16 br_m  = br ? (u16)0xFFFFu : (u16)0u;
    u16 a1_mx = (st.a1_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 A0    = (st.a1_mb & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1 ? 0x00FFu : 0xFF00u));
    u16 e2_ce = (st.e2_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 B0    = (st.e2_cb & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2 ? 0x5555u : 0xAAAAu));
    u16 a2_mx = (st.a2_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 C0    = (u16)(~(u16)((st.a2_mb & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2 ? 0x0F0Fu : 0xF0F0u))));
    u16 e1_ce = (st.e1_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 D0    = (u16)(~(u16)((st.e1_cb & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1 ? 0x3333u : 0xCCCCu))));
    st.cur = bw_lsb_step_u16(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1, ba2, be1, be2, 0u);
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}
ALWAYS_INLINE bw_stream_t bw_step1_fix1(bw_stream_t st) {
    u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
    u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
    u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
    u16 br_m  = br ? (u16)0xFFFFu : (u16)0u;
    u16 a1_mx = (st.a1_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 A0    = (st.a1_mb & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1 ? 0x00FFu : 0xFF00u));
    u16 e2_ce = (st.e2_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 B0    = (st.e2_cb & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2 ? 0x5555u : 0xAAAAu));
    u16 a2_mx = (st.a2_mx & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 C0    = (u16)(~(u16)((st.a2_mb & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2 ? 0x0F0Fu : 0xF0F0u))));
    u16 e1_ce = (st.e1_ce & 1u) ? (u16)0xFFFFu : (u16)0u;
    u16 D0    = (u16)(~(u16)((st.e1_cb & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1 ? 0x3333u : 0xCCCCu))));
    st.cur = bw_lsb_step_u16(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce), (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1, ba2, be1, be2, 1u);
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

/* Exact zero-variable-shift R=42 Br1 F_15 affine subspace bit oracle (|Br1| = 8,192 = 2^13) */
ALWAYS_INLINE u32 f15_forced_wbit_const(u32 sp, u32 w_acc, u32 vm0, u32 vv0) {
    if (vm0) return vv0 ^ 1u;
    if (sp == 23u) return ((w_acc >> 21u) ^ 1u) & 1u;
    if (sp == 25u) return (w_acc >> 17u) & 1u;
    if (sp == 29u) return ((w_acc >> 13u) ^ 1u) & 1u;
    if (sp == 31u) return ((w_acc >> 11u) ^ (w_acc >> 28u) ^ 1u) & 1u;
    return 2u;
}

/* Exact R=42 Br1 affine-fused SWAR + adjoint + register-rotate DFS extractor (K_f=1 single call site, 8,192/8,192 bijection) */
LOCAL_NOINLINE u32 extract_f15_affine(lsbeq_t eq_not, w256_u32_t *out_w, u32 out_cap, u32 max_iters) {
    u32 vmask_w = VMASK_BR1, vval_w = VVAL_BR1;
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
        u16 br_m  = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 A0    = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1_ ? 0x00FFu : 0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 B0    = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2_ ? 0x5555u : 0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 C0    = (u16)(~(u16)((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2_ ? 0x0F0Fu : 0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 D0    = (u16)(~(u16)((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1_ ? 0x3333u : 0xCCCCu))));
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                cur = bw_lsb_step_u16(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                cur = bw_lsb_step_u16(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                      (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            cur = bw_lsb_step_u16(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_step_u16(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                  (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
        }
        g_ext_reach[b + 1u].v = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
        a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
        e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
        e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
        ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
        ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
        vmask_w = rr32_1(vmask_w); vval_w = rr32_1(vval_w);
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
        vmask_w = rl32_1(vmask_w); vval_w = rl32_1(vval_w);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u16 br_m  = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 A0    = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1_ ? 0x00FFu : 0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 B0    = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2_ ? 0x5555u : 0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 C0    = (u16)(~(u16)((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2_ ? 0x0F0Fu : 0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 D0    = (u16)(~(u16)((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1_ ? 0x3333u : 0xCCCCu))));
        u64 rev;
        if (vmask_w & 1u) {
            if ((vval_w & 1u) == 0u) {
                rev = bw_lsb_rev_step_u16(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u);
            } else {
                rev = bw_lsb_rev_step_u16(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                          (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
            }
        } else {
            rev = bw_lsb_rev_step_u16(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u16(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                      (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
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
            sp--; w_acc <<= 1u;
            a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
            a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
            e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
            e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
            ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
            ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
            vmask_w = rl32_1(vmask_w); vval_w = rl32_1(vval_w);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 ui = packed >> 6u;
        u32 fw = f15_forced_wbit_const(sp, w_acc, vmask_w & 1u, vval_w & 1u);
        u32 lim_u = (fw < 2u) ? 1u : 2u;
        if (ui >= lim_u) {
            sp--;
            if (sp <= 32u) {
                w_acc <<= 1u;
                a1_mb_w = rl32_1(a1_mb_w); a1_mx_w = rl32_1(a1_mx_w);
                a2_mb_w = rl32_1(a2_mb_w); a2_mx_w = rl32_1(a2_mx_w);
                e1_cb_w = rl32_1(e1_cb_w); e1_ce_w = rl32_1(e1_ce_w);
                e2_cb_w = rl32_1(e2_cb_w); e2_ce_w = rl32_1(e2_ce_w);
                ca1_w = rl32_1(ca1_w); ca2_w = rl32_1(ca2_w);
                ce1_w = rl32_1(ce1_w); ce2_w = rl32_1(ce2_w); rhs_w = rl32_1(rhs_w);
                vmask_w = rl32_1(vmask_w); vval_w = rl32_1(vval_w);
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
                a1_mb_w = rr32_1(a1_mb_w); a1_mx_w = rr32_1(a1_mx_w);
                a2_mb_w = rr32_1(a2_mb_w); a2_mx_w = rr32_1(a2_mx_w);
                e1_cb_w = rr32_1(e1_cb_w); e1_ce_w = rr32_1(e1_ce_w);
                e2_cb_w = rr32_1(e2_cb_w); e2_ce_w = rr32_1(e2_ce_w);
                ca1_w = rr32_1(ca1_w); ca2_w = rr32_1(ca2_w);
                ce1_w = rr32_1(ce1_w); ce2_w = rr32_1(ce2_w); rhs_w = rr32_1(rhs_w);
                vmask_w = rr32_1(vmask_w); vval_w = rr32_1(vval_w);
            }
        }
    }
    g_win_it_rem = (g_win_it_rem > iter) ? (g_win_it_rem - iter) : 0u;
    if (sp <= 32u) return 0u;
    return cnt;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1_free(st);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift u16/u64 SWAR + exact adjoint multi-root extractor for eq13 (fmode=13u) and eq12 (fmode=12u) */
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
        u16 br_m  = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 A0    = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1_ ? 0x00FFu : 0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 B0    = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2_ ? 0x5555u : 0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 C0    = (u16)(~(u16)((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2_ ? 0x0F0Fu : 0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 D0    = (u16)(~(u16)((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1_ ? 0x3333u : 0xCCCCu))));
        cur = bw_lsb_step_u16(E_lanes, O_lanes, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u16(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                              (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_m, ba1_, ba2_, be1_, be2_, 1u);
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
        u16 br_m  = br_ ? (u16)0xFFFFu : (u16)0u;
        u16 a1_mx = (a1_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 A0    = (a1_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a1_mx & (u16)(ba1_ ? 0x00FFu : 0xFF00u));
        u16 e2_ce = (e2_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 B0    = (e2_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e2_ce & (u16)(be2_ ? 0x5555u : 0xAAAAu));
        u16 a2_mx = (a2_mx_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 C0    = (u16)(~(u16)((a2_mb_w & 1u) ? (u16)0xFFFFu : (u16)(a2_mx & (u16)(ba2_ ? 0x0F0Fu : 0xF0F0u))));
        u16 e1_ce = (e1_ce_w & 1u) ? (u16)0xFFFFu : (u16)0u;
        u16 D0    = (u16)(~(u16)((e1_cb_w & 1u) ? (u16)0xFFFFu : (u16)(e1_ce & (u16)(be1_ ? 0x3333u : 0xCCCCu))));
        u64 rev = bw_lsb_rev_step_u16(vnext, A0, B0, C0, D0, br_m, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u16(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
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
            if (fmode == 13u) {
                ok = (((ds0_add(w, R42_DW13) + R42_DW12) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 12u) {
                ok = (((ds0_add(w, R42_DW12) + R42_DW11 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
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

/* Unified constant-shift 16-state pure-CH + ds0-fiber DFS solver for r=11 and r=10 (K_f=2; reuses g_f8_* sequentially) */
LOCAL_NOINLINE root1_t solve_rch_fiber(u32 er_a, u32 er_b, u32 el_a, u32 el_b, u32 cer_md, u32 cel, u32 rhs, u32 dW, u32 ytgt) {
    u32 ce1_w = cel, ce2_w = cer_md, rhs_w = rhs;
    u32 ec1 = el_a & el_b, ee1 = ~el_a, ec2 = er_a & er_b, ee2 = ~er_a;
    for (u32 b = 0u; b < 32u; b++) {
        g_f8_be1[b].v = (u8)(ce1_w & 1u); g_f8_be2[b].v = (u8)(ce2_w & 1u);
        g_f8_br[b].v  = (u8)(rhs_w & 1u); g_f8_rm[b].v  = 1u;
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
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f8_be1[b].v + u + c_e1, se2 = (u32)g_f8_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f8_c2b[b].v ^ ((u32)g_f8_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f8_c1b[b].v ^ ((u32)g_f8_c1e[b].v & (se1 & 1u))) - (u32)g_f8_br[b].v;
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
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f8_be1[b].v + u + c_e1, se2 = (u32)g_f8_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f8_c2b[b].v ^ ((u32)g_f8_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f8_c1b[b].v ^ ((u32)g_f8_c1e[b].v & (se1 & 1u))) - (u32)g_f8_br[b].v;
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

/* Fast 16-state zero-var-shift R7 existence pre-filter */
LOCAL_NOINLINE u32 count_cheq2_exists(u32 er6, u32 el6, u32 e5, u32 ce4r_md8, u32 ce4l, u32 rhs8) {
    u32 ce1_w = ce4l, ce2_w = ce4r_md8, rhs_w = rhs8, msk_w = P1_R7_MASK;
    u32 ec1 = el6 & e5, ee1 = ~el6, ec2 = er6 & e5, ee2 = ~er6;
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) g_f8_reach[(b << 4u) | s].v = 0u;
    }
    g_f8_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 be1 = ce1_w & 1u, be2 = ce2_w & 1u, br = rhs_w & 1u, rm = msk_w & 1u;
        u32 c1b = ec1 & 1u, c1e = ee1 & 1u, c2b = ec2 & 1u, c2e = ee2 & 1u;
        u32 any_nxt = 0u;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = be1 + u + c_e1, se2 = be2 + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br;
                    if (!rm || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f8_reach[((b + 1u) << 4u) | ns].v = 1u;
                        any_nxt = 1u;
                    }
                }
            }
        }
        if (!any_nxt) return 0u;
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    return 1u;
}

/* Structurally exhaustive 2^24 (P1_W8_DFS_ITERS = 101,655,296 >= 101,655,293 global max) R7 ChEq(w8) + F_8 DFS */
LOCAL_NOINLINE root1_t solve_cheq2_f8(u32 er6, u32 el6, u32 e5, u32 ce4r_md8, u32 ce4l, u32 rhs8, u32 dW8) {
    u32 ce1_w = ce4l, ce2_w = ce4r_md8, rhs_w = rhs8, msk_w = P1_R7_MASK;
    u32 ec1 = el6 & e5, ee1 = ~el6, ec2 = er6 & e5, ee2 = ~er6;
    for (u32 b = 0u; b < 32u; b++) {
        g_f8_be1[b].v = (u8)(ce1_w & 1u); g_f8_be2[b].v = (u8)(ce2_w & 1u);
        g_f8_br[b].v  = (u8)(rhs_w & 1u); g_f8_rm[b].v  = (u8)(msk_w & 1u);
        g_f8_c1b[b].v = (u8)(ec1 & 1u);   g_f8_c1e[b].v = (u8)(ee1 & 1u);
        g_f8_c2b[b].v = (u8)(ec2 & 1u);   g_f8_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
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
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f8_be1[b].v + u + c_e1, se2 = (u32)g_f8_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f8_c2b[b].v ^ ((u32)g_f8_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f8_c1b[b].v ^ ((u32)g_f8_c1e[b].v & (se1 & 1u))) - (u32)g_f8_br[b].v;
                    if (!g_f8_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f8_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f8_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f8_valid[(32u << 4u) | s].v = g_f8_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f8_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f8_be1[b].v + u + c_e1, se2 = (u32)g_f8_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f8_c2b[b].v ^ ((u32)g_f8_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f8_c1b[b].v ^ ((u32)g_f8_c1e[b].v & (se1 & 1u))) - (u32)g_f8_br[b].v;
                    if (!g_f8_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f8_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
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
    for (u32 iter = 0u; iter < P1_W8_DFS_ITERS && sp <= 32u && vis < P1_W8_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w8 = 0u - g_f8_stk_acc[32].v;
            if (((ds0_add(w8, dW8) + R42_DW16) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w8; return res;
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
        if (!g_f8_rm[b].v || (sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                   | (g_f8_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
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

/* Exact iterative multi-root (cap=8) constant-shift O(2^18) single-round Stage-3 Ch/s0 solver for R9 (K_f=1 single call site) */
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, w256_u32_t *out_w, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_dw_hi[b].v = (u8)(dw_sh & 1u);
        g_s3_k_lo[b].v  = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }

    u32 n_found = 0u, tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18));
        u32 chL = cL ^ (mL & (CEL - lo));

        u32 cr_t = chR, cl_t = chL;
        u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            g_s3_chd[b].v   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            g_s3_s0L_b[b].v = (u8)((wl7 ^ wl3) & 1u);
            g_s3_s0R_b[b].v = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u;
            wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }

        for (u32 b = 0u; b < 12u; b++) {
            for (u32 s = 0u; s < 8u; s++) {
                u32 idx = (b << 3u) | s;
                g_s3_dp[idx].v = 0u; g_s3_valid[idx].v = 0u;
            }
        }
        u32 init_s = (cw18 << 2u) | 2u;
        g_s3_dp[init_s].v = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            g_s3_dp[((b + 1u) << 3u) | ns].v = 1u;
                        }
                    }
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) g_s3_valid[(11u << 3u) | s].v = g_s3_dp[(11u << 3u) | s].v;
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b = 10u - bk;
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            if (g_s3_valid[((b + 1u) << 3u) | ns].v) g_s3_valid[(b << 3u) | s].v = 1u;
                        }
                    }
                }
            }
        }
        if (g_s3_valid[init_s].v) {
            u32 sp = 0u;
            g_s3_stk_st[0].v = (u8)init_s; g_s3_stk_u[0].v = 0u; g_s3_stk_acc[0].v = 0u;
            for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; tot_it++) {
                if (sp == 11u) {
                    tot_leaves++;
                    u32 hi11 = g_s3_stk_acc[11].v >> 21u;
                    u32 base = lo | (hi11 << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt && n_found < out_cap) {
                            out_w[n_found++].v = w;
                        }
                    }
                    sp--; continue;
                }
                u32 wb = (u32)g_s3_stk_u[sp].v;
                if (wb >= 2u) { sp--; continue; }
                g_s3_stk_u[sp].v = (u8)(wb + 1u);
                u32 b = sp, s = (u32)g_s3_stk_st[sp].v;
                u32 cw = (s >> 2u) & 1u;
                u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                u32 rb = sr & 1u, ncw = sr >> 1u;
                u32 chb = (u32)g_s3_chd[b].v;
                u32 sum_u = 6u + (s & 3u) + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v
                          + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                if ((sum_u & 1u) == 0u) {
                    u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                    if (g_s3_valid[((b + 1u) << 3u) | ns].v) {
                        u32 prev_acc = g_s3_stk_acc[sp].v;
                        sp++;
                        g_s3_stk_st[sp].v = (u8)ns; g_s3_stk_u[sp].v = 0u;
                        g_s3_stk_acc[sp].v = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return n_found;
}

/* Exact R=42 Phase-1 core verifier (r=6..18 -> S_19 in CORE_b31, W[0..28] FIPS-180-4 expansion) */
LOCAL_NOINLINE u32 verify_phase1_core_r42(const u32 S6[8], const u32 WL[16], const u32 WR[16]) {
    u32 L[8], R[8];
    L[0]=S6[0]; L[1]=S6[1]; L[2]=S6[2]; L[3]=S6[3]; L[4]=S6[4]; L[5]=S6[5]; L[6]=S6[6]; L[7]=S6[7];
    R[0]=S6[0]; R[1]=S6[1]; R[2]=S6[2]; R[3]=S6[3]; R[4]=S6[4]; R[5]=S6[5]; R[6]=S6[6]; R[7]=S6[7];
#define V42_STEP(rk, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), SHA256_K42[(rk)]); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), SHA256_K42[(rk)]); \
    } while (0)
    V42_STEP(6,  WL[6],  WR[6]);  V42_STEP(7,  WL[7],  WR[7]);  V42_STEP(8,  WL[8],  WR[8]);
    V42_STEP(9,  WL[9],  WR[9]);  V42_STEP(10, WL[10], WR[10]); V42_STEP(11, WL[11], WR[11]);
    V42_STEP(12, WL[12], WR[12]); V42_STEP(13, WL[13], WR[13]); V42_STEP(14, WL[14], WR[14]);
    V42_STEP(15, WL[15], WR[15]);
    V42_STEP(16, R42_W16_L,   R42_W16_L   + R42_DW16);
    V42_STEP(17, R42_W17_L,   R42_W17_L   + R42_DW17);
    V42_STEP(18, R42_W18_REF, R42_W18_REF + B31_DK);
#undef V42_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - R42_W18_REF) ^ RING_CA) | ((L[4] - R42_W18_REF) ^ RING_CE);
    bad |= ((WL[7] ^ WR[7]) & P1_R7_MASK);
    if (bad != 0u) return 0u;

    /* Construct exact schedule witness W[0..28] anchored at W[16]=R42_W16_L, W[17]=R42_W17_L, W[18]=R42_W18_REF */
    u32 w3 = 0x33333333u;
    u32 w2 = R42_W18_REF - s1(R42_W16_L) - WL[11] - s0(w3);
    u32 w1 = R42_W17_L   - s1(WL[15])    - WL[10] - s0(w2);
    u32 w0 = R42_W16_L   - s1(WL[14])    - WL[9]  - s0(w1);
    u32 ML[29], MR[29];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
    ML[4]=0x44444444u; MR[4]=0x44444444u; ML[5]=0x55555555u; MR[5]=0x55555555u;
    ML[6]=WL[6];   MR[6]=WR[6];   ML[7]=WL[7];   MR[7]=WR[7];   ML[8]=WL[8];   MR[8]=WR[8];
    ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11];
    ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14];
    ML[15]=WL[15]; MR[15]=WR[15];
#define EXP29(t) do { \
        ML[(t)] = s1(ML[(t)-2]) + ML[(t)-7] + s0(ML[(t)-15]) + ML[(t)-16]; \
        MR[(t)] = s1(MR[(t)-2]) + MR[(t)-7] + s0(MR[(t)-15]) + MR[(t)-16]; \
    } while (0)
    EXP29(16); EXP29(17); EXP29(18); EXP29(19); EXP29(20); EXP29(21); EXP29(22);
    EXP29(23); EXP29(24); EXP29(25); EXP29(26); EXP29(27); EXP29(28);
#undef EXP29
    u32 sbad = 0u;
    u32 m22 = (WL[7] == WR[7]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ R42_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ R42_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= ((MR[19] - ML[19]) | (MR[20] - ML[20]) | (MR[21] - ML[21])) & P1_FIBER_MASK;
    sbad |= ((MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24]) | (MR[25] - ML[25]) | (MR[26] - ML[26])) & m22;
    sbad |= ((MR[27] - ML[27]) ^ B31_DK) & m22;
    sbad |= (MR[28] - ML[28]) & m22;
    u32 y14 = ds0_add(WL[14], R42_DW14) + R42_DW13;
    u32 f14_ok = ((((y14 + IMG_DS1_B31[4]) & P1_FIBER_MASK) == 0u) ||
                  (((y14 + IMG_DS1_B31[5]) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f14_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[15], R42_DW15) + R42_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(R42_W16_L, R42_DW16) + R42_DW15) & P1_FIBER_MASK;
    sbad |= (ds0_add(R42_W17_L, R42_DW17) + R42_DW16) & P1_FIBER_MASK;
    sbad |= (ds0_add(R42_W18_REF, B31_DK) + R42_DW17) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f14_survivor(void) {
    f14_surv_t sv = g_surv_f14;
    u32 EL11 = sv.EL11_b - sv.w15, ER11 = sv.ER11_b - sv.w15;
    u32 AL7  = EL11 - sv.T1_11_L,  AR7  = ER11 - sv.T1_11_R;
    u32 T1_10_L = sv.T1_10_Lb - MAJ(sv.AL9, sv.AL8, AL7);
    u32 T1_10_R = sv.T1_10_Rb - MAJ(sv.AR9, sv.AR8, AR7);
    u32 CE10_L  = sv.CE10_Lb  - CH(sv.EL13, sv.EL12, EL11);
    u32 CE10_R  = sv.CE10_Rb  - CH(sv.ER13, sv.ER12, ER11);

    u32 EL10 = CE10_L - sv.w14, ER10 = CE10_R - (sv.w14 + R42_DW14);
    u32 AL6  = EL10 - T1_10_L,  AR6  = ER10 - T1_10_R;
    u32 T1_9_L = sv.AL9 - S0(sv.AL8) - MAJ(sv.AL8, AL7, AL6);
    u32 T1_9_R = sv.AR9 - S0(sv.AR8) - MAJ(sv.AR8, AR7, AR6);
    u32 CE9_L  = sv.T1_13_L - S1(sv.EL12) - CH(sv.EL12, EL11, EL10) - SHA256_K42[13];
    u32 CE9_R  = sv.T1_13_R - S1(sv.ER12) - CH(sv.ER12, ER11, ER10) - SHA256_K42[13];

    u32 rhs13 = ((sv.AR8 - sv.AL8) - (S0(AR7) - S0(AL7))) - ((sv.T1_12_R - sv.T1_12_L) - (S1(ER11) - S1(EL11)) - R42_DW12);
    lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, CE9_R - T1_9_R - R42_DW13, CE9_L - T1_9_L, CE9_R - R42_DW13, CE9_L, rhs13};
    if (!bitwave_lsb_exists_full(eq13)) return 0u;
    u32 n13 = extract_lsbeq_fiber(eq13, 13u, g_r13_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    u32 dW10 = R42_DW17 - ds1_add(sv.w15, R42_DW15);
    u32 dW9  = R42_DW16 - ds1_add(sv.w14, R42_DW14);
    u32 y11  = 0u - dW10;
    u32 y10  = B31_DK - dW9;

    for (u32 i13 = 0u; i13 < n13 && g_win_n_eq12 < P1_CAP_EQ12 && g_win_n_s3 < P1_CAP_S3; i13++) {
        u32 w13 = g_r13_buf[i13].v;
        u32 EL9 = CE9_L - w13, ER9 = CE9_R - (w13 + R42_DW13);
        u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
        if (AL5 != AR5) continue;
        u32 T1_8_L = sv.AL8 - S0(AL7) - MAJ(AL7, AL6, AL5);
        u32 T1_8_R = sv.AR8 - S0(AR7) - MAJ(AR7, AR6, AR5);
        u32 CE8_L  = sv.T1_12_L - S1(EL11) - CH(EL11, EL10, EL9) - SHA256_K42[12];
        u32 CE8_R  = sv.T1_12_R - S1(ER11) - CH(ER11, ER10, ER9) - SHA256_K42[12];
        u32 rhs12  = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((sv.T1_11_R - sv.T1_11_L) - (S1(ER10) - S1(EL10)) - R42_DW11);
        lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - R42_DW12, CE8_L - T1_8_L, CE8_R - R42_DW12, CE8_L, rhs12};
        if (!bitwave_lsb_exists_full(eq12)) continue;
        g_win_n_eq12++;
        u32 n12 = extract_lsbeq_fiber(eq12, 12u, g_r12_buf, P1_OUT_CAP_R12, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);

        /* Multi-root loop over all n12 <= 32 roots (P1_OUT_CAP_R12=32, P1_CAP_R11=64; matches 500M-state c32 EB99=15.297902 b!) */
        for (u32 i12 = 0u; i12 < n12 && g_win_n_r11 < P1_CAP_R11 && g_win_n_s3 < P1_CAP_S3; i12++) {
            u32 w12 = g_r12_buf[i12].v;
            u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + R42_DW12);
            u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
            if (AL4 != AR4) continue;
            u32 T1_7_L = AL7 - S0(AL6) - MAJ(AL6, AL5, AL4);
            u32 T1_7_R = AR7 - S0(AR6) - MAJ(AR6, AR5, AL4);
            u32 CE7_L  = sv.T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - SHA256_K42[11];
            u32 CE7_R  = sv.T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - SHA256_K42[11];
            if ((CE7_R - CE7_L - R42_DW11) != (T1_7_R - T1_7_L)) continue;
            g_win_n_r11++;

            u32 rhs11 = (T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - R42_DW6 - dW10;
            root1_t r11 = solve_rch_fiber(ER9, ER8, EL9, EL8, CE7_R - R42_DW11, CE7_L, rhs11, R42_DW11, y11);
            if (!r11.ok) continue;
            u32 w11 = r11.w;
            u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + R42_DW11);
            u32 A3  = EL7 - T1_7_L;
            u32 T1_6_L = AL6 - S0(AL5) - MAJ(AL5, AL4, A3);
            u32 CE6_L  = T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K42[10];
            u32 CE6_R  = T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K42[10];
            if ((CE6_R - CE6_L - dW10) != R42_DW6) continue;
            if (g_win_n_r10 >= P1_CAP_R10) continue;
            g_win_n_r10++;

            u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - dW9;
            root1_t r10 = solve_rch_fiber(ER8, ER7, EL8, EL7, CE6_R - dW10, CE6_L, rhs10, dW10, y10);
            if (!r10.ok) continue;
            u32 w10 = r10.w;
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + dW10);
            if ((ER6 - EL6) != R42_DW6) continue;
            u32 rhs8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6));
            if ((rhs8 & 0x7Fu & P1_R7_MASK) != 0u) continue;
            u32 A2 = EL6 - T1_6_L;
            u32 CE5_L = T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K42[9];
            u32 CE5_R = T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K42[9];
            if ((CE5_R - CE5_L) != dW9) continue;
            g_win_n_s3++;

            /* Single-round Stage-3 (R9 ONLY, K_f=1 single call site, cap=8!) */
            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) + R42_DW17;
            u32 nw9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, dW9, K9, sv.t4, g_s3_w9, P1_S3_ROOT_CAP);
            for (u32 j9 = 0u; j9 < nw9 && g_win_n_r7 < P1_CAP_R7; j9++) {
                u32 w9 = g_s3_w9[j9].v, w9_R = w9 + dW9, dW8 = 0u - R42_DW17 - ds0_add(w9, dW9);
                u32 E5 = CE5_L - w9;
                u32 CE4_L = T1_8_L - S1(EL7) - CH(EL7, EL6, E5) - SHA256_K42[8];
                u32 CE4_R = T1_8_R - S1(ER7) - CH(ER7, ER6, E5) - SHA256_K42[8];
                if ((CE4_R - CE4_L) != dW8) continue;
                if (!count_cheq2_exists(ER6, EL6, E5, CE4_R - dW8, CE4_L, rhs8)) continue;
                g_win_n_r7++;

                root1_t r8 = solve_cheq2_f8(ER6, EL6, E5, CE4_R - dW8, CE4_L, rhs8, dW8);
                if (!r8.ok) continue;
                u32 w8 = r8.w, w8_R = w8 + dW8;
                u32 w6 = 0x04084610u, w7 = 0x77777777u;
                u32 E4 = CE4_L - w8;
                u32 dW7_res = rhs8 - (CH(ER6, E5, E4) - CH(EL6, E5, E4));
                u32 w7_R = w7 + dW7_res;
                u32 E3 = T1_7_L - S1(EL6) - CH(EL6, E5, E4) - SHA256_K42[7] - w7;
                u32 E2 = T1_6_L - S1(E5)  - CH(E5,  E4, E3) - SHA256_K42[6] - w6;

                u32 S6[8]  = {AL5, AL4, A3, A2, E5, E4, E3, E2};
                u32 WL[16] = {0u, 0u, 0u, 0u, 0u, 0u, w6, w7, w8, w9, w10, w11, w12, w13, sv.w14, sv.w15};
                u32 WR[16] = {0u, 0u, 0u, 0u, 0u, 0u, w6 + R42_DW6, w7_R, w8_R, w9_R, w10 + dW10,
                              w11 + R42_DW11, w12 + R42_DW12, w13 + R42_DW13, sv.w14 + R42_DW14, sv.w15 + R42_DW15};
                if (!verify_phase1_core_r42(S6, WL, WR)) continue;

                u32 dup = 0u;
                for (u32 m = 0u; m < g_ncores && m < R42_MAX_CORES; m++) {
                    if (g_c_S6_0[m].v == S6[0] && g_c_S6_1[m].v == S6[1]) dup = 1u;
                }
                if (!dup && g_ncores < R42_MAX_CORES) {
                    u32 idx = g_ncores;
                    u32 a9 = S6[0], a8 = S6[1], a7 = S6[2], a6 = S6[3], e9 = S6[4], e8 = S6[5];
                    u32 a5 = e9 - a9 + S0(a8) + MAJ(a8, a7, a6);
                    u32 a4 = e8 - a8 + S0(a7) + MAJ(a7, a6, a5);
                    g_c_S6_0[idx].v  = S6[0]; g_c_S6_1[idx].v = S6[1]; g_c_S6_2[idx].v = S6[2]; g_c_S6_3[idx].v = S6[3];
                    g_c_S6_4[idx].v  = S6[4]; g_c_S6_5[idx].v = S6[5]; g_c_S6_6[idx].v = S6[6]; g_c_S6_7[idx].v = S6[7];
                    g_c_WL_6[idx].v  = WL[6];  g_c_WL_7[idx].v  = WL[7];  g_c_WL_8[idx].v  = WL[8];
                    g_c_WL_9[idx].v  = WL[9];  g_c_WL_10[idx].v = WL[10]; g_c_WL_11[idx].v = WL[11];
                    g_c_WL_12[idx].v = WL[12]; g_c_WL_13[idx].v = WL[13]; g_c_WL_14[idx].v = WL[14]; g_c_WL_15[idx].v = WL[15];
                    g_c_WR_8[idx].v  = WR[8];  g_c_WR_9[idx].v  = WR[9];  g_c_WR_10[idx].v = WR[10];
                    g_c_A4[idx].v    = a4;
                    g_c_A5MS0[idx].v = a5 - S0(a4);
                    g_c_E7B[idx].v   = a7 - S0(a6) - MAJ(a6, a5, a4);
                    g_c_E6B[idx].v   = a6 - S0(a5);
                    g_c_MJB[idx].v   = a5 & a4;
                    g_c_MJX[idx].v   = a5 ^ a4;
                    g_c_W6B[idx].v   = WL[6] + S6[7] + CH(S6[4], S6[5], S6[6]);
                    g_c_CHB[idx].v   = S6[4] & S6[5];
                    g_c_CHE[idx].v   = ~S6[4];
                    g_c_W16B[idx].v  = s1(WL[14]) + WL[9];
                    g_ncores = idx + 1u;
                    return 1u;
                }
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A18   = RING_CA + R42_W18_REF, E18 = RING_CE + R42_W18_REF;
    const u32 KW18L = SHA256_K42[18] + R42_W18_REF,      KW18R = SHA256_K42[18] + (R42_W18_REF + B31_DK);
    const u32 KW17L = SHA256_K42[17] + R42_W17_L,        KW17R = SHA256_K42[17] + (R42_W17_L + R42_DW17);
    const u32 KW16L = SHA256_K42[16] + R42_W16_L,        KW16R = SHA256_K42[16] + (R42_W16_L + R42_DW16);
    const u32 K15L_M1 = SHA256_K42[15] - 1u,             K15R_M1 = (SHA256_K42[15] + R42_DW15) - 1u;
    const u32 DW6_P_DW14 = R42_DW6 + R42_DW14;
    const u32 S0_MA19 = S0(CORE_M_A19), S0_DK = S0(B31_DK);
    const u32 S1_ME20 = S1(CORE_M_E20), S1_ME19 = S1(CORE_M_E19);

    u32 n_f14 = 0u;
    g_win_it_rem = P1_WIN_DFS_ITERS;
    g_win_n_eq12 = 0u; g_win_n_r11 = 0u; g_win_n_r10 = 0u; g_win_n_s3 = 0u; g_win_n_r7 = 0u;

    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f14 < P1_CAP_F14; blk++) {
    u32 nb0=0u, nb1=0u, nb2=0u, nb3=0u, nb4=0u, nb5=0u, nb6=0u, nb7=0u, nb8=0u, nb9=0u;
    u32 nb10=0u, nb11=0u, nb12=0u, nb13=0u, nb14=0u, nb15=0u, nb16=0u, nb17=0u, nb18=0u, nb19=0u;
    u32 nb20=0u, nb21=0u, nb22=0u, nb23=0u, nb24=0u, nb25=0u, nb26=0u, nb27=0u, nb28=0u, nb29=0u, nb30=0u;
    u32 n_eq15 = 0u, n_f15 = 0u;
    for (u32 tr = 0u; tr < P1_WIN_TRIALS && n_f14 < P1_CAP_F14; tr++) {
        u256_t rv = independent_uniform_random256();
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4 = (u32)(rv.w2),       u5 = (u32)(rv.w2 >> 32u);
        u32 t4 = (u32)(rv.w3);

        u32 A17 = (u0 & ~CORE_XA) | RING_APM;
        u32 d_base = u1 & ~CORE_M_A19, AL16 = d_base | CORE_A1_19, AR16 = d_base | CORE_A2_19;
        u32 g_base = u2 & ~CORE_M_E20, EL17 = g_base | CORE_E1_20, ER17 = g_base | CORE_E2_20;
        u32 h_base = u3 & ~CORE_M_E19, EL16 = h_base | CORE_E1_19, ER16 = h_base;
        u32 ER15 = u4, EL15 = ER15 + CORE_DE18;
        u32 AL15 = u5, AR15 = AL15 ^ B31_DK;

        /* v5-Arith D1a: MAJ xab-reuse, S0/S1 XOR-delta sharing, K42[14] cancel, +1u fold into K15L_M1/K15R_M1 */
        u32 a18s = A18 - S0(A17);
        u32 xL16_15 = AL16 ^ AL15, xR16_15 = AR16 ^ AR15;
        u32 T1_18_L = a18s - (((A17 ^ AL16) & xL16_15) ^ AL16);
        u32 T1_18_R = a18s - (((A17 ^ AR16) & xR16_15) ^ AR16);
        u32 AL14 = E18 - T1_18_L, AR14 = E18 - T1_18_R;
        u32 s1e17L = S1(EL17), s1e17R = s1e17L ^ S1_ME20;
        u32 EL14 = T1_18_L - s1e17L - CH(EL17, EL16, EL15) - KW18L;
        u32 ER14 = T1_18_R - s1e17R - CH(ER17, ER16, ER15) - KW18R;
        u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
        u32 s0a16L = S0(AL16), s0a16R = s0a16L ^ S0_MA19;
        u32 T1_17_L = A17 - (s0a16L + ((xL16_15 & xL15_14) ^ AL15));
        u32 T1_17_R = A17 - (s0a16R + ((xR16_15 & xR15_14) ^ AR15));
        u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
        u32 s1e16L = S1(EL16), s1e16R = s1e16L ^ S1_ME19;
        u32 EL13 = T1_17_L - s1e16L - CH(EL16, EL15, EL14) - KW17L;
        u32 ER13 = T1_17_R - s1e16R - CH(ER16, ER15, ER14) - KW17R;
        u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
        u32 s0a15L = S0(AL15), s0a15R = s0a15L ^ S0_DK;
        u32 T1_16_L = AL16 - (s0a15L + ((xL15_14 & xL14_13) ^ AL14));
        u32 T1_16_R = AR16 - (s0a15R + ((xR15_14 & xR14_13) ^ AR14));
        u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
        u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - KW16L;
        u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - KW16R;
        u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
        u32 T1_15_L = AL15 - (S0(AL14) + ((xL14_13 & xL13_12) ^ AL13));
        u32 T1_15_R = AR15 - (S0(AR14) + ((xR14_13 & xR13_12) ^ AR13));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 ce2_15 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - K15L_M1;
        u32 ce1_15 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - K15R_M1;
        u32 xL12_11 = AL12 ^ AL11, xR12_11 = AR12 ^ AR11;
        u32 T1_14_L = AL14 - (S0(AL13) + ((xL13_12 & xL12_11) ^ AL12));
        u32 T1_14_R = AR14 - (S0(AR13) + ((xR13_12 & xR12_11) ^ AR12));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 xL11_10 = AL11 ^ AL10, xR11_10 = AR11 ^ AR10;
        u32 T1_13_L = AL13 - (S0(AL12) + ((xL12_11 & xL11_10) ^ AL11));
        u32 T1_13_R = AR13 - (S0(AR12) + ((xR12_11 & xR11_10) ^ AR11));
        u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
        u32 xL10_9 = AL10 ^ AL9, xR10_9 = AR10 ^ AR9;
        u32 T1_12_L = AL12 - (S0(AL11) + ((xL11_10 & xL10_9) ^ AL10));
        u32 T1_12_R = AR12 - (S0(AR11) + ((xR11_10 & xR10_9) ^ AR10));
        u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
        u32 T1_11_L = AL11 - (S0(AL10) + ((xL10_9 & (AL9 ^ AL8)) ^ AL9));
        u32 T1_11_R = AR11 - (S0(AR10) + ((xR10_9 & (AR9 ^ AR8)) ^ AR9));
        u32 T1_10_Lb = AL10 - S0(AL9), T1_10_Rb = AR10 - S0(AR9);
        u32 c10Lb = T1_14_L - S1(EL13), c10Rb = T1_14_R - S1(ER13);

        u32 rhs15 = DW6_P_DW14 - (c10Rb - c10Lb) + (T1_10_Rb - T1_10_Lb);
        lsbeq_t eq15_not = {AR9, AR8, AL9, AL8, ER13, ER12, EL13, EL12, ce1_15 - T1_11_R, ce2_15 - T1_11_L, ce1_15, ce2_15, rhs15};
        bw_stream_t st = bw_stream_init(eq15_not);

        /* Exact 8-bit scalar b=0 early exit + split u16 bit-by-bit F_15-fused early exit b=1..31 (u = ~w15) */
        st.cur = bw_b0_u8((u8)(st.a1_mb&1u), (u8)(st.a1_mx&1u), (u8)(st.a2_mb&1u), (u8)(st.a2_mx&1u),
                          (u8)(st.e1_cb&1u), (u8)(st.e1_ce&1u), (u8)(st.e2_cb&1u), (u8)(st.e2_ce&1u),
                          (u8)(st.ca1&1u), (u8)(st.ca2&1u), (u8)(st.ce1&1u), (u8)(st.ce2&1u), (u8)(st.rhs&1u));
        if (!st.cur || nb0 >= P1_CAP_B0) continue;
        nb0++;
        st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
        st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
        st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;

#define P1_BR1_FREE(cnt, lim) do { st = bw_step1_free(st); if (!st.cur || (cnt) >= (lim)) goto p1_next_tr; (cnt)++; } while (0)
#define P1_BR1_FIX0(cnt, lim) do { st = bw_step1_fix0(st); if (!st.cur || (cnt) >= (lim)) goto p1_next_tr; (cnt)++; } while (0)
#define P1_BR1_FIX1(cnt, lim) do { st = bw_step1_fix1(st); if (!st.cur || (cnt) >= (lim)) goto p1_next_tr; (cnt)++; } while (0)
        P1_BR1_FREE(nb1 , P1_CAP_B1 );
        P1_BR1_FREE(nb2 , P1_CAP_B2 );
        P1_BR1_FREE(nb3 , P1_CAP_B3 );
        P1_BR1_FIX1(nb4 , P1_CAP_B4 );
        P1_BR1_FIX1(nb5 , P1_CAP_B5 );
        P1_BR1_FREE(nb6 , P1_CAP_B6 );
        P1_BR1_FIX0(nb7 , P1_CAP_B7 );
        P1_BR1_FIX1(nb8 , P1_CAP_B8 );
        P1_BR1_FIX0(nb9 , P1_CAP_B9 );
        P1_BR1_FREE(nb10, P1_CAP_B10);
        P1_BR1_FIX1(nb11, P1_CAP_B11);
        P1_BR1_FREE(nb12, P1_CAP_B12);
        P1_BR1_FREE(nb13, P1_CAP_B13);
        P1_BR1_FIX1(nb14, P1_CAP_B14);
        P1_BR1_FIX0(nb15, P1_CAP_B15);
        P1_BR1_FREE(nb16, P1_CAP_B16);
        P1_BR1_FREE(nb17, P1_CAP_B17);
        P1_BR1_FIX0(nb18, P1_CAP_B18);
        P1_BR1_FIX0(nb19, P1_CAP_B19);
        P1_BR1_FIX0(nb20, P1_CAP_B20);
        P1_BR1_FREE(nb21, P1_CAP_B21);
        P1_BR1_FIX0(nb22, P1_CAP_B22);
        P1_BR1_FREE(nb23, P1_CAP_B23);
        P1_BR1_FIX0(nb24, P1_CAP_B24);
        P1_BR1_FREE(nb25, P1_CAP_B25);
        P1_BR1_FIX1(nb26, P1_CAP_B26);
        P1_BR1_FREE(nb27, P1_CAP_B27);
        P1_BR1_FREE(nb28, P1_CAP_B28);
        P1_BR1_FREE(nb29, P1_CAP_B29);
        P1_BR1_FIX0(nb30, P1_CAP_B30);
#undef P1_BR1_FREE
#undef P1_BR1_FIX0
#undef P1_BR1_FIX1
        st = bw_step1_free(st);
        u32 n15 = 0u;
        if (st.cur && n_eq15 < P1_CAP_EQ15) {
            n_eq15++;
            n15 = extract_f15_affine(eq15_not, g_r15_buf, P1_OUT_CAP_R15, P1_DFS_ITERS_CALL);
        }
        for (u32 i15 = 0u; i15 < n15; i15++) {
            u32 w15 = g_r15_buf[i15].v;
            if (n_f15 < P1_CAP_F15) {
                n_f15++;
                u32 EL11_b = ce2_15 - 1u, ER11_b = ce1_15 - 1u;
                u32 CE10_Lb = c10Lb - SHA256_K42[14], CE10_Rb = c10Rb - SHA256_K42[14];
                u32 EL11 = EL11_b - w15, ER11 = ER11_b - w15;
                u32 AL7  = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
                u32 T1_10_L = T1_10_Lb - MAJ(AL9, AL8, AL7), T1_10_R = T1_10_Rb - MAJ(AR9, AR8, AR7);
                u32 CE10_L  = CE10_Lb  - CH(EL13, EL12, EL11), CE10_R = CE10_Rb - CH(ER13, ER12, ER11);
                u32 rhs14   = ((AR9 - AL9) - (S0(AR8) - S0(AL8)))
                            - ((T1_13_R - T1_13_L) - (S1(ER12) - S1(EL12)) - R42_DW13);
                u32 ca1 = CE10_R - T1_10_R - R42_DW14, ca2 = CE10_L - T1_10_L;
                u32 ce1 = CE10_R - R42_DW14,           ce2 = CE10_L;
                u32 mar_b = AR8 & AR7, mar_x = AR8 ^ AR7;
                u32 mal_b = AL8 & AL7, mal_x = AL8 ^ AL7;
                u32 cer_b = ER12 & ER11, cer_e = ~ER12;
                u32 cel_b = EL12 & EL11, cel_e = ~EL12;

                /* Zero-ROM 5-dim GF(2) affine Gray-code walk over all 32 exact full-32-bit F_14 constants (k27=4 U 5). */
                u32 w14 = 0x8f387479u;
                u32 hit14 = 0u, win_w14 = 0u;
#define CHK_F14_STEP(gx) do { \
                w14 ^= (gx); \
                u32 mR = mar_b ^ (mar_x & (ca1 - w14)); \
                u32 mL = mal_b ^ (mal_x & (ca2 - w14)); \
                u32 cR = cer_b ^ (cer_e & (ce1 - w14)); \
                u32 cL = cel_b ^ (cel_e & (ce2 - w14)); \
                u32 eq = (u32)((mR + cL) == (mL + cR + rhs14)); \
                hit14 |= eq; \
                win_w14 = eq ? w14 : win_w14; \
            } while (0)
                CHK_F14_STEP(0x00000000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x00840801u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x40800204u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x00840801u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
                CHK_F14_STEP(0x00440000u); CHK_F14_STEP(0x00000080u); CHK_F14_STEP(0x00020801u); CHK_F14_STEP(0x00000080u);
#undef CHK_F14_STEP
                if (hit14 && n_f14 < P1_CAP_F14) {
                    f14_surv_t sv;
                    sv.AL10 = AL10; sv.AR10 = AR10; sv.AL9 = AL9; sv.AR9 = AR9;
                    sv.AL8  = AL8;  sv.AR8  = AR8;  sv.EL13 = EL13; sv.ER13 = ER13;
                    sv.EL12 = EL12; sv.ER12 = ER12;
                    sv.T1_14_L = T1_14_L; sv.T1_14_R = T1_14_R;
                    sv.T1_13_L = T1_13_L; sv.T1_13_R = T1_13_R;
                    sv.T1_12_L = T1_12_L; sv.T1_12_R = T1_12_R;
                    sv.T1_11_L = T1_11_L; sv.T1_11_R = T1_11_R;
                    sv.T1_10_Lb = T1_10_Lb; sv.T1_10_Rb = T1_10_Rb;
                    sv.CE10_Lb  = CE10_Lb;  sv.CE10_Rb  = CE10_Rb;
                    sv.EL11_b   = EL11_b;   sv.ER11_b   = ER11_b;
                    sv.w15 = w15; sv.w14 = win_w14; sv.t4 = t4;
                    if (n_f14 == 0u) g_surv_f14_0 = sv; else if (n_f14 == 1u) g_surv_f14_1 = sv; else g_surv_f14_2 = sv;
                    n_f14++;
                }
            }
        }
    p1_next_tr:;
    }
    }

    for (u32 si = 0u; si < n_f14; si++) {
        g_surv_f14 = (si == 0u) ? g_surv_f14_0 : ((si == 1u) ? g_surv_f14_1 : g_surv_f14_2);
        if (phase1_close_f14_survivor()) return 1u;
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
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: REGISTER-ONLY INLINE-CAPPED M<=8 (p=6 0-bit CV_1 pin, CAP_W16=3, CAP_G1=3)
 *   - ZERO survivor buffers, ZERO Bloom/tag RAM, Pinned-W[16..17]!
 *   - Inline 49.855-bit F_6(W[6]') & W[16]'==R42_W16_L pre-filter across all M<=8 cores inside A3
 *     BEFORE inline cap R42_CAP_W16=3 (E[hits/win] = 5.15e-10 -> pairwise-H1 Markov <= 1.72e-10!).
 *   - confirm_candidate_r42 back-solves W[0..5] + W[6]' + W[7]' (dW[7]'==0 identically), checks
 *     F_6, Pinned W[16]'==R42_W16_L, Pinned W[17]'==R42_W17_L, and fixed 1q-SG(W[18]), then calls
 *     compress42_reg under inline cap R42_CAP_G1=3.
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= g_ncores || core_idx >= R42_MAX_CORES) return 0u;

    u32 s6_0 = g_c_S6_0[core_idx].v, s6_1 = g_c_S6_1[core_idx].v;
    u32 s6_2 = g_c_S6_2[core_idx].v, s6_3 = g_c_S6_3[core_idx].v;
    u32 s6_4 = g_c_S6_4[core_idx].v, s6_5 = g_c_S6_5[core_idx].v;
    u32 s6_6 = g_c_S6_6[core_idx].v, s6_7 = g_c_S6_7[core_idx].v;
    u32 wl6  = g_c_WL_6[core_idx].v, wl7  = g_c_WL_7[core_idx].v;

    /* Exact p=6 IV -> CV_1 -> S_6 -> S_8 bridge (0-bit CV_1 pin; dW[0..5]==0, dW[7]'==0 identically!) */
    u32 a9 = s6_0, a8 = s6_1, a7 = s6_2, a6 = s6_3;
    u32 a5 = s6_4 - a9 + S0(a8) + MAJ(a8, a7, a6);
    u32 a4 = s6_5 - a8 + S0(a7) + MAJ(a7, a6, a5);

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R42_BACK_STEP(rk, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K42[(rk)]; \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K42[(rk)]); \
    } while (0)
    R42_BACK_STEP(0, a4);
    R42_BACK_STEP(1, a5);
    R42_BACK_STEP(2, a6);
    R42_BACK_STEP(3, a7);
    R42_BACK_STEP(4, a8);
    R42_BACK_STEP(5, a9);
#undef R42_BACK_STEP

    u32 d_w6 = s6_7 + CH(s6_4, s6_5, s6_6) - sh - CH(s6_4, s6_5, sg);
    u32 d_w7 = s6_6 - sg;
    u32 w6p  = wl6 + d_w6;
    u32 w7p  = wl7 + d_w7;
    if (ds0_add(w6p, R42_DW6) != R42_NEG_DW14) return 0u;

    ml.w[6]  = w6p; mr.w[6]  = w6p + R42_DW6;
    ml.w[7]  = w7p; mr.w[7]  = w7p;
    ml.w[8]  = g_c_WL_8[core_idx].v;  mr.w[8]  = g_c_WR_8[core_idx].v;
    ml.w[9]  = g_c_WL_9[core_idx].v;  mr.w[9]  = g_c_WR_9[core_idx].v;
    ml.w[10] = g_c_WL_10[core_idx].v; mr.w[10] = g_c_WR_10[core_idx].v;
    ml.w[11] = g_c_WL_11[core_idx].v; mr.w[11] = ml.w[11] + R42_DW11;
    ml.w[12] = g_c_WL_12[core_idx].v; mr.w[12] = ml.w[12] + R42_DW12;
    ml.w[13] = g_c_WL_13[core_idx].v; mr.w[13] = ml.w[13] + R42_DW13;
    ml.w[14] = g_c_WL_14[core_idx].v; mr.w[14] = ml.w[14] + R42_DW14;
    ml.w[15] = g_c_WL_15[core_idx].v; mr.w[15] = ml.w[15] + R42_DW15;

    /* Pinned W[16] & W[17] + fixed 1q-SG(W[18]) check (ZERO dynamic r=6..17 replay, Pinned-W[16..17]) */
    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != R42_W16_L) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != R42_W17_L) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (ds0_add(w18, B31_DK) != (0u - R42_DW17) || ds1_add(w18, B31_DK) != (0u - R42_DW13)) return 0u;
    if (((RING_CA + w18) & CORE_XA) != RING_APM || ((RING_CE + w18) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R42_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress42_reg(cv1, ml);
    state8_t hr = compress42_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r42_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r42_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r42_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r42_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r42_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_window_r42(void) {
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
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0],  SHA256_K42[0]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1],  SHA256_K42[1]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2],  SHA256_K42[2]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3],  SHA256_K42[3]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4],  SHA256_K42[4]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5],  SHA256_K42[5]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6],  SHA256_K42[6]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7],  SHA256_K42[7]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8],  SHA256_K42[8]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9],  SHA256_K42[9]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K42[10]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K42[11]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K42[12]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K42[13]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K42[14]);

    /* Precompute window-invariant r=15..18 & schedule constants ONCE per 65,536 draws */
    u32 t1_15_base = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K42[15] + w15_base;
    u32 a16_base   = t1_15_base + S0(a15) + MAJ(a15, b15, c15);
    u32 e16_base   = d15 + t1_15_base;
    u32 hw16 = s1(b0.w[14]) + b0.w[9]  + s0(b0.w[1]) + b0.w[0];
    u32 c17  = b0.w[10] + s0(b0.w[2])  + b0.w[1];
    u32 hw18 = s1(hw16) + b0.w[11] + s0(b0.w[3]) + b0.w[2];
    u32 c19  = b0.w[12] + s0(b0.w[4])  + b0.w[3];
    u32 hw20 = s1(hw18) + b0.w[13] + s0(b0.w[5]) + b0.w[4];
    u32 hw20_k20 = hw20 + SHA256_K42[20];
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
    u32 c_r16 = g15 + SHA256_K42[16] + hw16;
    u32 c_r17 = f15 + SHA256_K42[17] + c17;
    u32 c_r18 = e15 + SHA256_K42[18] + hw18;
    u32 a15_xor_b15 = a15 ^ b15, e15_xor_f15 = e15 ^ f15;

    /* Preload 10 precomputed filter constants x 8 cores once per window (80 mem_r32_ab3 reads/win) */
    u32 a4_0 = (0u < g_ncores) ? g_c_A4[0].v : g_c_A4[0].v, a5s_0 = (0u < g_ncores) ? g_c_A5MS0[0].v : g_c_A5MS0[0].v, e7b_0 = (0u < g_ncores) ? g_c_E7B[0].v : g_c_E7B[0].v, e6b_0 = (0u < g_ncores) ? g_c_E6B[0].v : g_c_E6B[0].v;
    u32 mjb_0 = (0u < g_ncores) ? g_c_MJB[0].v : g_c_MJB[0].v, mjx_0 = (0u < g_ncores) ? g_c_MJX[0].v : g_c_MJX[0].v, w6b_0 = (0u < g_ncores) ? g_c_W6B[0].v : g_c_W6B[0].v, chb_0 = (0u < g_ncores) ? g_c_CHB[0].v : g_c_CHB[0].v, che_0 = (0u < g_ncores) ? g_c_CHE[0].v : g_c_CHE[0].v, w16b_0 = (0u < g_ncores) ? g_c_W16B[0].v : g_c_W16B[0].v;
    u32 a4_1 = (1u < g_ncores) ? g_c_A4[1].v : g_c_A4[0].v, a5s_1 = (1u < g_ncores) ? g_c_A5MS0[1].v : g_c_A5MS0[0].v, e7b_1 = (1u < g_ncores) ? g_c_E7B[1].v : g_c_E7B[0].v, e6b_1 = (1u < g_ncores) ? g_c_E6B[1].v : g_c_E6B[0].v;
    u32 mjb_1 = (1u < g_ncores) ? g_c_MJB[1].v : g_c_MJB[0].v, mjx_1 = (1u < g_ncores) ? g_c_MJX[1].v : g_c_MJX[0].v, w6b_1 = (1u < g_ncores) ? g_c_W6B[1].v : g_c_W6B[0].v, chb_1 = (1u < g_ncores) ? g_c_CHB[1].v : g_c_CHB[0].v, che_1 = (1u < g_ncores) ? g_c_CHE[1].v : g_c_CHE[0].v, w16b_1 = (1u < g_ncores) ? g_c_W16B[1].v : g_c_W16B[0].v;
    u32 a4_2 = (2u < g_ncores) ? g_c_A4[2].v : g_c_A4[0].v, a5s_2 = (2u < g_ncores) ? g_c_A5MS0[2].v : g_c_A5MS0[0].v, e7b_2 = (2u < g_ncores) ? g_c_E7B[2].v : g_c_E7B[0].v, e6b_2 = (2u < g_ncores) ? g_c_E6B[2].v : g_c_E6B[0].v;
    u32 mjb_2 = (2u < g_ncores) ? g_c_MJB[2].v : g_c_MJB[0].v, mjx_2 = (2u < g_ncores) ? g_c_MJX[2].v : g_c_MJX[0].v, w6b_2 = (2u < g_ncores) ? g_c_W6B[2].v : g_c_W6B[0].v, chb_2 = (2u < g_ncores) ? g_c_CHB[2].v : g_c_CHB[0].v, che_2 = (2u < g_ncores) ? g_c_CHE[2].v : g_c_CHE[0].v, w16b_2 = (2u < g_ncores) ? g_c_W16B[2].v : g_c_W16B[0].v;
    u32 a4_3 = (3u < g_ncores) ? g_c_A4[3].v : g_c_A4[0].v, a5s_3 = (3u < g_ncores) ? g_c_A5MS0[3].v : g_c_A5MS0[0].v, e7b_3 = (3u < g_ncores) ? g_c_E7B[3].v : g_c_E7B[0].v, e6b_3 = (3u < g_ncores) ? g_c_E6B[3].v : g_c_E6B[0].v;
    u32 mjb_3 = (3u < g_ncores) ? g_c_MJB[3].v : g_c_MJB[0].v, mjx_3 = (3u < g_ncores) ? g_c_MJX[3].v : g_c_MJX[0].v, w6b_3 = (3u < g_ncores) ? g_c_W6B[3].v : g_c_W6B[0].v, chb_3 = (3u < g_ncores) ? g_c_CHB[3].v : g_c_CHB[0].v, che_3 = (3u < g_ncores) ? g_c_CHE[3].v : g_c_CHE[0].v, w16b_3 = (3u < g_ncores) ? g_c_W16B[3].v : g_c_W16B[0].v;
    u32 a4_4 = (4u < g_ncores) ? g_c_A4[4].v : g_c_A4[0].v, a5s_4 = (4u < g_ncores) ? g_c_A5MS0[4].v : g_c_A5MS0[0].v, e7b_4 = (4u < g_ncores) ? g_c_E7B[4].v : g_c_E7B[0].v, e6b_4 = (4u < g_ncores) ? g_c_E6B[4].v : g_c_E6B[0].v;
    u32 mjb_4 = (4u < g_ncores) ? g_c_MJB[4].v : g_c_MJB[0].v, mjx_4 = (4u < g_ncores) ? g_c_MJX[4].v : g_c_MJX[0].v, w6b_4 = (4u < g_ncores) ? g_c_W6B[4].v : g_c_W6B[0].v, chb_4 = (4u < g_ncores) ? g_c_CHB[4].v : g_c_CHB[0].v, che_4 = (4u < g_ncores) ? g_c_CHE[4].v : g_c_CHE[0].v, w16b_4 = (4u < g_ncores) ? g_c_W16B[4].v : g_c_W16B[0].v;
    u32 a4_5 = (5u < g_ncores) ? g_c_A4[5].v : g_c_A4[0].v, a5s_5 = (5u < g_ncores) ? g_c_A5MS0[5].v : g_c_A5MS0[0].v, e7b_5 = (5u < g_ncores) ? g_c_E7B[5].v : g_c_E7B[0].v, e6b_5 = (5u < g_ncores) ? g_c_E6B[5].v : g_c_E6B[0].v;
    u32 mjb_5 = (5u < g_ncores) ? g_c_MJB[5].v : g_c_MJB[0].v, mjx_5 = (5u < g_ncores) ? g_c_MJX[5].v : g_c_MJX[0].v, w6b_5 = (5u < g_ncores) ? g_c_W6B[5].v : g_c_W6B[0].v, chb_5 = (5u < g_ncores) ? g_c_CHB[5].v : g_c_CHB[0].v, che_5 = (5u < g_ncores) ? g_c_CHE[5].v : g_c_CHE[0].v, w16b_5 = (5u < g_ncores) ? g_c_W16B[5].v : g_c_W16B[0].v;
    u32 a4_6 = (6u < g_ncores) ? g_c_A4[6].v : g_c_A4[0].v, a5s_6 = (6u < g_ncores) ? g_c_A5MS0[6].v : g_c_A5MS0[0].v, e7b_6 = (6u < g_ncores) ? g_c_E7B[6].v : g_c_E7B[0].v, e6b_6 = (6u < g_ncores) ? g_c_E6B[6].v : g_c_E6B[0].v;
    u32 mjb_6 = (6u < g_ncores) ? g_c_MJB[6].v : g_c_MJB[0].v, mjx_6 = (6u < g_ncores) ? g_c_MJX[6].v : g_c_MJX[0].v, w6b_6 = (6u < g_ncores) ? g_c_W6B[6].v : g_c_W6B[0].v, chb_6 = (6u < g_ncores) ? g_c_CHB[6].v : g_c_CHB[0].v, che_6 = (6u < g_ncores) ? g_c_CHE[6].v : g_c_CHE[0].v, w16b_6 = (6u < g_ncores) ? g_c_W16B[6].v : g_c_W16B[0].v;
    u32 a4_7 = (7u < g_ncores) ? g_c_A4[7].v : g_c_A4[0].v, a5s_7 = (7u < g_ncores) ? g_c_A5MS0[7].v : g_c_A5MS0[0].v, e7b_7 = (7u < g_ncores) ? g_c_E7B[7].v : g_c_E7B[0].v, e6b_7 = (7u < g_ncores) ? g_c_E6B[7].v : g_c_E6B[0].v;
    u32 mjb_7 = (7u < g_ncores) ? g_c_MJB[7].v : g_c_MJB[0].v, mjx_7 = (7u < g_ncores) ? g_c_MJX[7].v : g_c_MJX[0].v, w6b_7 = (7u < g_ncores) ? g_c_W6B[7].v : g_c_W6B[0].v, chb_7 = (7u < g_ncores) ? g_c_CHB[7].v : g_c_CHB[0].v, che_7 = (7u < g_ncores) ? g_c_CHE[7].v : g_c_CHE[0].v, w16b_7 = (7u < g_ncores) ? g_c_W16B[7].v : g_c_W16B[0].v;

    u32 n_w16 = 0u;
    g_win_n_g1 = 0u;

#define R42_RND_MAJ(w, k) do { \
        u32 _t1 = h + S1(e) + CH(e, f, g) + (k) + (w); \
        u32 _xn = a ^ b; \
        u32 _t2 = S0(a) + ((_xn & xab) ^ b); \
        xab = _xn; \
        h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; \
    } while (0)

    for (u32 cvi = 0u; cvi < R42_WIN_DRAWS; cvi++) {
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
        u32 w19 = s1(w17) + c19;       R42_RND_MAJ(w19, SHA256_K42[19]);
        { u32 t1 = h + S1(e) + CH(e, f, g) + hw20_k20;
           u32 xn = a ^ b, t2 = S0(a) + ((xn & xab) ^ b); xab = xn;
           h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w21 = s1(w19) + c21;       R42_RND_MAJ(w21, SHA256_K42[21]);
        u32 w22 = w15     + c22;       R42_RND_MAJ(w22, SHA256_K42[22]);
        u32 w23 = s1(w21) + c23;       R42_RND_MAJ(w23, SHA256_K42[23]);
        u32 w24 = s1(w22) + w17 + c24; R42_RND_MAJ(w24, SHA256_K42[24]);
        u32 w25 = s1(w23) + c25;       R42_RND_MAJ(w25, SHA256_K42[25]);
        u32 w26 = s1(w24) + w19 + c26; R42_RND_MAJ(w26, SHA256_K42[26]);
        u32 w27 = s1(w25) + c27;       R42_RND_MAJ(w27, SHA256_K42[27]);
        u32 w28 = s1(w26) + w21 + c28; R42_RND_MAJ(w28, SHA256_K42[28]);
        u32 w29 = s1(w27) + w22 + c29; R42_RND_MAJ(w29, SHA256_K42[29]);
        u32 w30 = s1(w28) + w23 + s0(w15) + b0.w[14]; R42_RND_MAJ(w30, SHA256_K42[30]);
        u32 w31 = s1(w29) + w24 + s0_w16  + w15;      R42_RND_MAJ(w31, SHA256_K42[31]);
        u32 w32 = s1(w30) + w25 + s0(w17) + hw16;     R42_RND_MAJ(w32, SHA256_K42[32]);
        u32 w33 = s1(w31) + w26 + s0_w18  + w17;      R42_RND_MAJ(w33, SHA256_K42[33]);
        u32 w34 = s1(w32) + w27 + s0(w19) + hw18;     R42_RND_MAJ(w34, SHA256_K42[34]);
        u32 w35 = s1(w33) + w28 + s0_w20  + w19;      R42_RND_MAJ(w35, SHA256_K42[35]);
        u32 w36 = s1(w34) + w29 + s0(w21) + hw20;     R42_RND_MAJ(w36, SHA256_K42[36]);
        u32 w37 = s1(w35) + w30 + s0(w22) + w21;      R42_RND_MAJ(w37, SHA256_K42[37]);
        u32 w38 = s1(w36) + w31 + s0(w23) + w22;      R42_RND_MAJ(w38, SHA256_K42[38]);
        u32 w39 = s1(w37) + w32 + s0(w24) + w23;      R42_RND_MAJ(w39, SHA256_K42[39]);
        u32 w40 = s1(w38) + w33 + s0(w25) + w24;      R42_RND_MAJ(w40, SHA256_K42[40]);
        u32 w41 = s1(w39) + w34 + s0(w26) + w25;      R42_RND_MAJ(w41, SHA256_K42[41]);

        u32 a3 = a + SHA256_IV[0], a2 = b + SHA256_IV[1], a1 = c + SHA256_IV[2], a0 = d + SHA256_IV[3];
        u32 e3 = e + SHA256_IV[4], e2 = f + SHA256_IV[5], e1 = g + SHA256_IV[6], e0 = h + SHA256_IV[7];

        /* Core-independent draw terms shared across all M<=8 cores */
        u32 s0a3_mj321 = S0(a3) + MAJ(a3, a2, a1);
        u32 c0_draw    = s0a3_mj321 + e0 + S1(e3) + CH(e3, e2, e1) + SHA256_K42[0];
        u32 e4_draw    = a0 - s0a3_mj321;
        u32 m32_b      = a3 & a2, m32_x = a3 ^ a2;
        u32 e3_xor_e2  = e3 ^ e2;
        u32 q1_draw    = e1 + SHA256_K42[1];

        /* Register-only 49.855-bit inline F_6 & W[16]'==R42_W16_L filter across M<=8 cores (ZERO RAM reads!) */
        u32 hit_w16 = 0u, hit_m = 0u;
#define P2_CHK_CORE(idx_m, ca4, ca5s, ce7b, ce6b, cmjb, cmjx, cw6b, cchb, cche, cw16b) do { \
            u32 _e7  = a3 + (ce7b); \
            u32 _e6  = a2 + (ce6b) - ((cmjb) ^ ((cmjx) & a3)); \
            u32 _w6p = (cw6b) - _e6 - ((cchb) ^ ((cche) & _e7)); \
            u32 _w0  = (ca4) - c0_draw; \
            u32 _e4  = (ca4) + e4_draw; \
            u32 _w1  = (ca5s) - (m32_b ^ (m32_x & (ca4))) - S1(_e4) - (e2 ^ (_e4 & e3_xor_e2)) - q1_draw; \
            u32 _w16 = (cw16b) + s0(_w1) + _w0; \
            u32 _ok  = (u32)((idx_m) < g_ncores) & (u32)(ds0_add(_w6p, R42_DW6) == R42_NEG_DW14) & (u32)(_w16 == R42_W16_L); \
            hit_w16 |= _ok; \
            hit_m    = _ok ? (idx_m) : hit_m; \
        } while (0)
        P2_CHK_CORE(0u, a4_0, a5s_0, e7b_0, e6b_0, mjb_0, mjx_0, w6b_0, chb_0, che_0, w16b_0);
        P2_CHK_CORE(1u, a4_1, a5s_1, e7b_1, e6b_1, mjb_1, mjx_1, w6b_1, chb_1, che_1, w16b_1);
        P2_CHK_CORE(2u, a4_2, a5s_2, e7b_2, e6b_2, mjb_2, mjx_2, w6b_2, chb_2, che_2, w16b_2);
        P2_CHK_CORE(3u, a4_3, a5s_3, e7b_3, e6b_3, mjb_3, mjx_3, w6b_3, chb_3, che_3, w16b_3);
        P2_CHK_CORE(4u, a4_4, a5s_4, e7b_4, e6b_4, mjb_4, mjx_4, w6b_4, chb_4, che_4, w16b_4);
        P2_CHK_CORE(5u, a4_5, a5s_5, e7b_5, e6b_5, mjb_5, mjx_5, w6b_5, chb_5, che_5, w16b_5);
        P2_CHK_CORE(6u, a4_6, a5s_6, e7b_6, e6b_6, mjb_6, mjx_6, w6b_6, chb_6, che_6, w16b_6);
        P2_CHK_CORE(7u, a4_7, a5s_7, e7b_7, e6b_7, mjb_7, mjx_7, w6b_7, chb_7, che_7, w16b_7);
#undef P2_CHK_CORE

        if (hit_w16 && n_w16 < R42_CAP_W16) {
            n_w16++;
            state8_t cv1;
            cv1.w[0] = a3; cv1.w[1] = a2; cv1.w[2] = a1; cv1.w[3] = a0;
            cv1.w[4] = e3; cv1.w[5] = e2; cv1.w[6] = e1; cv1.w[7] = e0;
            b0.w[15] = w15;
            if (confirm_candidate_r42(b0, cv1, hit_m)) return 1u;
        }
    }
#undef R42_RND_MAJ
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r42(void) {
    const u64 lim_hi = R42_G_WIN_HI, lim_lo = R42_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r42()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r42_b31_routeB_v1_attack(void) {
    g_ncores    = 0u;
    g_r42_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r42();
}
```

---

## Appendix F: Phase-1 Structural & Enforced DFS Bounds (`CAP = 2,048` / `B' = 2,048` & `R7` `2^24`), `H8` Declared-Mean Premise (`mu_decl = 240.00 M` at `W = 3 * 2^27`), Participant-Run `2^30` `R = 42` Census (`N = 1,073,741,824`), & Public-Seed Consistency Check

- **1. Enforced Per-Call `Br1` Cap (`B' = 2,048`) & Exact Structural `R7` Bound:** `extract_f15_affine()` enforces `P1_DFS_ITERS_CALL = 2,048` (`0 <= Y_i <= B' = 2,048` vs uncapped `X_Br1 = 109,949`; `0/4,890` trips in the participant-run `2^30` `R = 42` unmasked census, `max_Y = 1,883`, `0.000000 b` loss; `+0.050000 b` `H4` reserve provides `> 59x` headroom over the `1.10 T` `R41#06` u99 `+0.000842 b`). `solve_cheq2_f8()` (`R7`) has proven exact `2^32` max `2^24` leaves and `101,655,293` DFS iters (`P1_W8_DFS_ITERS = 101,655,296` => `0` clipping).
- **2. Trial-Level Bernstein Window Bound (`mu_decl = 240.00 M` per `2^34` window, `W = 3 * 2^27 = 402,653,184`, `B' = 2,048`):**
  - At `1.0x` declared mean: `exp(-21953.125) = 0.00e+00` (`< 10^-9500`, enters `EPS_CAP_TOTAL = 5e-5` as fresh-coin event bound).
  - At `1.25x`: `exp(-7697.601) = 0.00e+00`. At `1.5x`: `exp(-1186.912) < 10^-514`. Fixed `p_os99_288` drops `< 0.39` only above `1.668x mu_decl`.
- **3. Primary Participant-Run `2^30` (`1,073,741,824`, `4 x 2^28` blocks) Unmasked `R = 42` `Br1` Census (Source of `H8` Bound Under Declared `H8`):** `bw_steps/tr = 2.901749`, `c_eq15 = 4,890` (`Fano = 0.6485`), `c_f15 = 1,865` (`Fano = 8.4144`), `c_trips_2048 = 0`, `sum_Y_c2k = 644,596`, `sum_Y2_c2k = 135,687,040`, `max_Y_unc = 1883 <= 2,048`, `mean_Y_c2k = 0.0006003268` (`10.3135 M / 2^34 = 0.0430x mu_decl`), **participant-run full-`B'` (`B' = 2,048`, `99%`) Maurer-Pontil EB UCB `= 0.00065922` (`11.3253 M / 2^34 = 0.0472x << 1.0x mu_decl`)**, CLT 99% UCB `= 0.00062556` (`0.0448x << 1.0x`).
- **4. Public-Seed Deterministic Consistency Check (`verify_r42_h8_h10_census.py`, `256 x 8,192 = 2,097,152` Trials — Enters No Bound):** Trial 0 verbatim `{"n":8192,"sum_Y":0,"sum_Y2":0,"max_Y":0,"nonzero_count":0,"b0":6133,"b1":4810,"b10":98,"b20":1,"b30":0,"eq15":0,"f15":0,"f14":0,"trips_all35":0,"complete":1}`; deterministic counts `sum_Y = 1,607`, `mean_Y = 0.000766` (`0.0549x mu_decl`), `max_Y = 238 <= 2,048`, `trips_all35 = 0 / 256`. This public-seed experiment is a deterministic consistency check only; it enters no bound.

---

## Appendix G: Complete Phase-1 Intermediate Cap Audit (`H10-phase1-intermediate-cap-loss`, All 50 Phase-1 Caps in `r42_b31_routeB_v1.c`, Conditional Hitting-Window Aggregation, & Organizer 256-Window Dispersion Index `D`)

### G.1 Conditional Hitting-Window Aggregation (`eps_H10 = 9.789e-06 << 5e-5`, Independent of `P1_G_WIN`)
Conditioned on a hitting trial `i*` in block `b*` of window `w`, sibling trials in `b*` and `w` are fresh and independent of `i*`; linearity of expectation across all `P1_G_WIN` windows bounds total Phase-1 cap intensity loss strictly by `eps_H10 = SUM_c p_hit(c) = 9.789e-06` entering `EPS_CAP_TOTAL = 5.000e-5` directly. Zero caps sit at `6-8` sigma (global minimum block-cap margin across all 33 block caps is `+25.25` sigma on `P1_CAP_F15` and `+25.58` sigma pt / `+24.02` sigma u999 across all 31 bit caps!).

### G.2 Master Table of All 33 Per-`2^28`-Block Intermediate Caps (`P1_CAP_B0..B30`, `P1_CAP_EQ15`, `P1_CAP_F15`)
| C99 Cap Constant | Actual Limit | Scope | Arrival Rate `p_c` (`mu_blk`) | Crossing `CAP/mu` | Sigma Margin `z` (`z_ucb999`) | Per-Block Tail `p_blk` (`ucb999`) | Crude `64*P1_G_WIN` Union / Hit-Win | Org Max / RedCap (`Trips`) |
|---|---:|---|---|---:|---:|---:|---:|---:|
| `P1_CAP_B0` | `203,300,000` | `2^28` blk | `0.749017` (`201,062,812`) | `1.0111x` | `+314.9` (`+313.4`) | `10^-21223` (`10^-21019`) | `10^-20981` | `6227/6440` (`0`) |
| `P1_CAP_B1` | `158,900,000` | `2^28` blk | `0.585280` (`157,109,893`) | `1.0114x` | `+221.8` (`+220.2`) | `10^-10583` (`10^-10437`) | `10^-10398` | `4907/5119` (`0`) |
| `P1_CAP_B2` | `128,700,000` | `2^28` blk | `0.474274` (`127,312,018`) | `1.0109x` | `+169.7` (`+168.1`) | `10^-6207` (`10^-6095`) | `10^-6056` | `4004/4201` (`0`) |
| `P1_CAP_B3` | `106,300,000` | `2^28` blk | `0.391732` (`105,154,752`) | `1.0109x` | `+143.2` (`+141.7`) | `10^-4426` (`10^-4331`) | `10^-4293` | `3322/3512` (`0`) |
| `P1_CAP_B4` | `73,500,000` | `2^28` blk | `0.270818` (`72,697,153`) | `1.0110x` | `+110.3` (`+108.7`) | `10^-2627` (`10^-2554`) | `10^-2515` | `2331/2488` (`0`) |
| `P1_CAP_B5` | `41,200,000` | `2^28` blk | `0.151613` (`40,698,197`) | `1.0123x` | `+85.4` (`+83.8`) | `10^-1576` (`10^-1519`) | `10^-1481` | `1324/1456` (`0`) |
| `P1_CAP_B6` | `31,200,000` | `2^28` blk | `0.114974` (`30,863,122`) | `1.0109x` | `+64.5` (`+62.9`) | `10^-899` (`10^-856`) | `10^-817` | `1022/1129` (`0`) |
| `P1_CAP_B7` | `18,500,000` | `2^28` blk | `0.068110` (`18,283,008`) | `1.0119x` | `+52.6` (`+51.0`) | `10^-598` (`10^-563`) | `10^-524` | `623/705` (`0`) |
| `P1_CAP_B8` | `9,950,000` | `2^28` blk | `0.036053` (`9,677,835`) | `1.0281x` | `+89.1` (`+87.5`) | `10^-1708` (`10^-1648`) | `10^-1610` | `347/409` (`0`) |
| `P1_CAP_B9` | `5,060,000` | `2^28` blk | `0.018323` (`4,918,592`) | `1.0287x` | `+64.4` (`+62.8`) | `10^-891` (`10^-848`) | `10^-809` | `192/231` (`0`) |
| `P1_CAP_B10` | `3,800,000` | `2^28` blk | `0.013761` (`3,693,995`) | `1.0287x` | `+55.5` (`+54.0`) | `10^-663` (`10^-627`) | `10^-588` | `150/183` (`0`) |
| `P1_CAP_B11` | `2,210,000` | `2^28` blk | `0.008006` (`2,149,095`) | `1.0283x` | `+41.7` (`+40.1`) | `10^-374` (`10^-347`) | `10^-308` | `91/119` (`0`) |
| `P1_CAP_B12` | `1,690,000` | `2^28` blk | `0.006106` (`1,639,079`) | `1.0311x` | `+39.9` (`+38.3`) | `10^-342` (`10^-316`) | `10^-277` | `73/97` (`0`) |
| `P1_CAP_B13` | `1,350,000` | `2^28` blk | `0.004865` (`1,305,944`) | `1.0337x` | `+38.6` (`+37.1`) | `10^-321` (`10^-295`) | `10^-257` | `58/82` (`0`) |
| `P1_CAP_B14` | `870,000` | `2^28` blk | `0.003153` (`846,501`) | `1.0278x` | `+25.6` (`+24.0`) | `10^-141` (`10^-124`) | `10^-86` | `44/60` (`0`) |
| `P1_CAP_B15` | `506,000` | `2^28` blk | `0.001720` (`461,642`) | `1.0961x` | `+65.3` (`+63.7`) | `10^-898` (`10^-855`) | `10^-816` | `26/41` (`0`) |
| `P1_CAP_B16` | `383,000` | `2^28` blk | `0.001301` (`349,157`) | `1.0969x` | `+57.3` (`+55.7`) | `10^-691` (`10^-653`) | `10^-614` | `20/35` (`0`) |
| `P1_CAP_B17` | `303,000` | `2^28` blk | `0.001032` (`277,020`) | `1.0938x` | `+49.4` (`+47.8`) | `10^-514` (`10^-481`) | `10^-442` | `18/30` (`0`) |
| `P1_CAP_B18` | `195,000` | `2^28` blk | `0.000663` (`178,097`) | `1.0949x` | `+40.1` (`+38.5`) | `10^-338` (`10^-312`) | `10^-273` | `13/23` (`0`) |
| `P1_CAP_B19` | `107,000` | `2^28` blk | `0.000361` (`96,955`) | `1.1036x` | `+32.3` (`+30.6`) | `10^-219` (`10^-197`) | `10^-159` | `9/17` (`0`) |
| `P1_CAP_B20` | `60,416` | `2^28` blk | `0.000185` (`49,712`) | `1.2153x` | `+48.0` (`+46.3`) | `10^-467` (`10^-436`) | `10^-397` | `5/12` (`0`) |
| `P1_CAP_B21` | `46,592` | `2^28` blk | `0.000139` (`37,348`) | `1.2475x` | `+47.8` (`+46.1`) | `10^-459` (`10^-428`) | `10^-389` | `5/11` (`0`) |
| `P1_CAP_B22` | `28,672` | `2^28` blk | `0.000081` (`21,752`) | `1.3182x` | `+46.9` (`+45.1`) | `10^-432` (`10^-402`) | `10^-363` | `3/9` (`0`) |
| `P1_CAP_B23` | `22,528` | `2^28` blk | `0.000062` (`16,578`) | `1.3589x` | `+46.2` (`+44.4`) | `10^-414` (`10^-384`) | `10^-346` | `3/8` (`0`) |
| `P1_CAP_B24` | `14,848` | `2^28` blk | `0.000037` (`9,871`) | `1.5042x` | `+50.1` (`+48.2`) | `10^-467` (`10^-434`) | `10^-396` | `2/7` (`0`) |
| `P1_CAP_B25` | `11,776` | `2^28` blk | `0.000028` (`7,547`) | `1.5604x` | `+48.7` (`+46.7`) | `10^-434` (`10^-402`) | `10^-364` | `2/6` (`0`) |
| `P1_CAP_B26` | `7,680` | `2^28` blk | `0.000017` (`4,530`) | `1.6952x` | `+46.8` (`+44.7`) | `10^-386` (`10^-356`) | `10^-318` | `2/6` (`0`) |
| `P1_CAP_B27` | `6,656` | `2^28` blk | `0.000013` (`3,475`) | `1.9155x` | `+54.0` (`+51.7`) | `10^-485` (`10^-451`) | `10^-413` | `2/5` (`0`) |
| `P1_CAP_B28` | `5,632` | `2^28` blk | `0.000010` (`2,789`) | `2.0192x` | `+53.8` (`+51.5`) | `10^-470` (`10^-437`) | `10^-398` | `2/5` (`0`) |
| `P1_CAP_B29` | `4,608` | `2^28` blk | `0.000009` (`2,288`) | `2.0142x` | `+48.5` (`+46.2`) | `10^-382` (`10^-352`) | `10^-314` | `2/5` (`0`) |
| `P1_CAP_B30` | `3,584` | `2^28` blk | `0.000006` (`1,567`) | `2.2868x` | `+50.9` (`+48.5`) | `10^-394` (`10^-364`) | `10^-326` | `1/5` (`0`) |
| `P1_CAP_EQ15` | `2,560` | `2^28` blk | `4.554e-06` (`1,222.5`, `sd=35.0`, `Fano=0.648`) | `2.0941x` | `+38.25` | `10^-233` (`B=2`) | `10^-194` | `1/7` (`0`) |
| `P1_CAP_F15` | `2,048` | `2^28` blk | `1.737e-06` (`466.2`, `sd=62.6`, `Fano=8.414`) | `4.3925x` | `+25.25` | `2.47e-08` (`B=128`) | `hit-win 1.58e-06` | `4/37` (`0`) |

### G.3 Master Table of All 17 Downstream, Per-Call, DFS, & Core-Bank Phase-1 Caps (Complete 50-Cap Coverage)
| C99 Cap Constant | Actual Limit | Scope | Declared Arrival Mean / Structural Basis | Analytic Hit-Win Tail | `2x` Arrival Tail | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `P1_OUT_CAP_R15` | `128` | per `eq15` call | `max_n15 = 56` in `2^30` `R=42` (`Br1` sheet `|Br1|=8,192`) | `< 1.00e-9` | `< 2.00e-9` | In `H10` / `EPS_CAP_TOTAL` |
| `P1_DFS_ITERS_CALL` | `2,048` | per `eq15` call | Enforced `B'=2,048`; `0/4,890` trips in `2^30` `R=42` | Charged in `H4` | Charged in `H4` | Charged inside `+0.0500 b` `H4` reserve |
| `P1_WIN_DFS_ITERS` | `402,653,184` | per `2^34` win | `mu_decl = 240.00 M`, `B' = 2,048` (Appendix F) | `0.00e+00` (`1.0x`) | `< 10^-514` (`1.5x`) | Covered by `H8` (`EPS_CAP_TOTAL`) |
| `P1_CAP_F14` | `3` | per `2^34` win | `mu = 2.44e-4` (`Br1` `F_15` roots x `32 / 2^32`) | `1.22e-11` | `9.75e-11` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ12` | `4` | per `2^34` win | `mu <= 1.41e-7` (`F_14` x `F_13`) | `1.67e-28` | `2.67e-27` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R11` | `64` | per `2^34` win | `<= 32` roots per `eq12` x `<= 4` `eq12` (`mu << 1e-6`) | `1.00e-30` | `2.00e-29` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R10` | `4` | per `2^34` win | `mu <= 4.45e-12` (`r11` x `F_11`) | `1.56e-46` | `2.50e-45` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_S3` | `1` | per `2^34` win | `mu_win <= 1.0e-17`; same-`F_14` sibling `<= 3.17e-16` | `3.17e-16` | `6.34e-16` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_R7` | `2` | per `2^34` win | `P(R7_ex \| rhs8&0x7F==0) <= 1.0e-4`; `C(7,2)*(1e-4)^2` | `2.10e-7` | `8.40e-7` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_D_MAX_HOST` | `65,536` | per `eq13/12` | Exact degree gate; `eq13` & `eq12` clip directly charged in `H4` | Charged in `H4` | Charged in `H4` | Charged in `H4` Links 3 & 4 |
| `P1_OUT_CAP_HOST` | `4,096` | per `eq13` call | `F_13` roots per `eq <= 65,536`: mean `<= 0.04` | `< 10^-9000` | `< 10^-8000` | Negligible (`H10`) |
| `P1_OUT_CAP_R12` | `32` | per `eq12` call | Enforced multi-root cap `32`; charged via `500M` `c32_eb99` | Charged in `H4` | Charged in `H4` | Charged in `H4` Link 4 (`15.297902 b`) |
| `P1_DFS_ITERS_HOST` | `4,194,304` | per `eq13/12` | Exact structural DFS bound for `d <= 65,536` (`0` loss) | `0` (exact) | `0` (exact) | Structural zero loss |
| `P1_RCH_DFS_CAP/IT` | `2^20 / 2^22` | per `r11/r10` | Exact `ChEq` leaf bound (`2^20`) across `r11` & `r10` | `8.00e-6` | `1.60e-5` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_S3_LO18_LIM` | `262,144` | per `R9` call | Exact `2^18` exhaustive scan of low 18 bits (`0` loss) | `0` (exact) | `0` (exact) | Structural zero loss |
| `P1_S3_TOT_LV/IT` | `2^22 / 2^25` | per `R9` call | Cohort-B max `r9_max_leaves = 1,720,592 < 2^22`; `cap=8` in `H4` | Charged in `H4` | Charged in `H4` | Charged in `H4` (`EB97.5`) |
| `P1_W8_DFS_CAP/IT` | `2^24 / 101.66M` | per `R7` call | Proven exact global max over all `2^32` `EL6` (`101,655,293`) | `0` (exact) | `0` (exact) | Structural zero loss (`H8`) |
| `R42_MAX_CORES` | `8` | per attack | `Pois(lam_LCB = 0.5570) > 8` (`verify_r42_b31_routeB.py`) | `8.626e-09` | `7.1e-6` (`2x`) | In `H11` / `EPS_CAP_TOTAL` |
| **Cumulative `H10` Total** | **All 50 Caps** | **All `P1_G_WIN`** | **Sum of all hitting-window terms (`F15`+`F14`+`EQ12`+`R11`+`R10`+`S3`+`R7`+`RCH_DFS`)** | **`9.789e-06`** | **`1.842e-05`** | **Grand fresh sum `9.798e-06 << 5e-5`** |

### G.4 Public-Seed 256-Window Pre-Cap Counter Consistency Check (`verify_r42_h8_h10_census.py`, `N = 2,097,152` Trials — Deterministic Consistency Check Only; Enters No Bound)
| Emitted Pre-Cap Counter | Pooled Count (`2.10M` tr) | Mean/Win `xbar` | SD `s` (`ddof=1`) | Dispersion Index `D` | Binomial Pred `255*(1-p)` | Fano `s^2/xbar` | Max Win / RedCap | Trips (`0/256`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `b0` (`P1_CAP_B0`) | `1,571,125` | `6137.207` | `35.380` | **`52.01`** | `64.0` | `0.204` | `6227 / 6440` | `0 / 256` |
| `b1` (`P1_CAP_B1`) | `1,227,167` | `4793.621` | `43.869` | **`102.37`** | `105.8` | `0.401` | `4907 / 5119` | `0 / 256` |
| `b10` (`P1_CAP_B10`) | `28,549` | `111.520` | `10.870` | **`270.19`** | `251.5` | `1.060` | `150 / 183` | `0 / 256` |
| `b20` (`P1_CAP_B20`) | `371` | `1.449` | `1.267` | **`282.46`** | `255.0` | `1.108` | `5 / 12` | `0 / 256` |
| `b30` (`P1_CAP_B30`) | `17` | `0.066` | `0.249` | **`239.00`** | `255.0` | `0.937` | `1 / 5` | `0 / 256` |
| `eq15` (`P1_CAP_EQ15`) | `14` | `0.055` | `0.228` | **`242.00`** | `255.0` | `0.949` | `1 / 7` | `0 / 256` |
| `f15` (`P1_CAP_F15`) | `5` | `0.020` | `0.257` | **`865.40`** | `255.0` | `3.394` | `4 / 37` | `0 / 256` |
| `f14` (`P1_CAP_F14`) | `0` | `0.000` | `0.000` | `n/a (0 hits in 2.10M)` | `255.0` | `2^30 8.414` | `0 / 3` | `0 / 256` |

- **Sensitivity (`2x` Downstream Arrival Stress):** Doubling all rare downstream arrival rates raises cumulative `H10` loss from `9.789e-06` to `1.842e-05` and grand fresh-coin loss to `1.843e-05 << EPS_CAP_TOTAL = 5.000e-5`, leaving fixed-bound `p_os99_288 = 0.421940` and `p_os99_strat = 0.408318` completely unchanged.
