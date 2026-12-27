# Self-Contained Two-Phase `R45-P9` `CHAMP #04` (`p = 9` Zero-Bit `CV_1` Pin + Fresh 256-Bit Coins Input + Pure Counted 20-Round RFC-8439 ChaCha20-256-CTR + 15-Stage Acyclic BitSlice DFS + Zero-RAM `find_rch_multi16` + `25b-CG` Floating-`W[20]` & Dynamic `2q-SG(W[21])` + Hoisted `K = 6, L = 56, lo13` Zero-RAM Phase-2 Engine) on 45-Round SHA-256 (`R45 v7`, `time_log2 = 188.744192489977`, `memory_log2_bytes = 20`)

- **Target Profile:** `sha256-r45-prefix-v1` (unmodified 45-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages, `target_config_sha256 = d0dea9371a49454daf6a5ad8b7d0361bd9164b8cbeafe4fac387720f0d556319`).
- **Attack Class & Baseline Reference:** Exploratory differential `ordinary-collision` construction (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`). Its evaluated work **`time_log2 = board_score = 188.744192489977`** (`memory_log2_bytes = 20`, `preprocessing_log2 = 187.352381351127`, `online_log2 = 188.052003137665`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`) references `baseline_improved = sha256-r45-nominal-v2` (nominal-reference-only `128 b`) per profile schema, improving on `R45 v6` (`191.756983 b`) by **`-3.0128 b`** and sitting `-67.2558 b` below `2^256` (while remaining above the `2^128` generic birthday collision security bound).
- **Probability Space (Fresh Independent Algorithmic Coins Input, 256-Bit & 224-Bit Non-Wrapping Counters, Declared `H-PRG` Expansion, ZERO Weyl/LFSR):** For the fixed selected target `sha256-r45-prefix-v1`, the claimed `success_probability = 0.39` is over the uniform choice of the 256-bit fresh independent algorithmic coins passed as input parameters `(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` to the exhibited entry point `r45_p9_cg25_v7_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` (`g_coin0..g_coin7`, `32 B` `.bss`, `3 * 256 = 768 g` write-enable mux billed in the top-level dispatcher, Table 4.4) under declared heuristics `H1..H8, H10..H12`. Every pseudorandom word in both phases is derived inside the exhibited C99 program from `(coins, counter)` through its already-billed generators with strictly non-wrapping counters:
  - Phase 1 initializes the ChaCha20 key `g_rng_key0..g_rng_key7` from `(g_coin0..g_coin7, 0, 0)` via inlined unmodified 64-round FIPS-180-4 SHA-256 in Phase 0, then expands the **256-bit monotonic CTR counter** `(g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3)` through the exhibited, fully gate-counted 20-round RFC-8439 ChaCha20-256-CTR generator `chacha20_ctr_512()` (rekeying via 64-round SHA-256 `sha256_derive_chacha_key()` every `2^128` calls; total generator calls over the full run `<= P1_G_WIN * 2^90 = 2^186.1516`, strictly below the 256-bit counter wrap period `2^(256)`, so every generator input is distinct and the 256-bit counter never wraps!). Each 512-bit ChaCha20 output supplies strictly `3` disjoint 150-bit outer inputs (`blk.w[0..4]`, `blk.w[5..9]`, `blk.w[10..14]`, zero shared bits; ZERO Weyl progression, ZERO LFSR outer expansion!).
  - Phase 2 places `(g_coin0..g_coin7)` directly in `B_0[0..7]` alongside the unique **224-bit Phase-2 Block-0 counter** `(win_lo, win_hi, st, so, sih, sil)` and domain tag `0x52343557u` in `B_0[8..15]` hashed through the already-billed 45-round `compress45(IV, B_0)` (total Phase-2 `B_0` generator calls `<= R45_G_WIN * 2^60 = 2^182.2507 << 2^224`, so every generator input is distinct and the 224-bit counter never wraps!).
  - Treating these keyed generator streams as independent uniform for the analyzed events is the declared pseudorandomness heuristic **`H-PRG`** (formalized in `H1-b0-uniform-cv1`). The organizer-run public-seed Python experiments and participant-run compiled C99 KAT are **reproducibility evidence** only, entering no bound.
- **Zero Advice, Zero External Symbols (`nm -u` EMPTY), Zero Phase-2 RAM, Zero Per-Outer / Per-`CV_1` Caps, Transfer-Free Whole-Unit `B_det` Cap Bounds, Strict Class-77/78 Disjoint Partition:** `r45_p9_cg25_v7.c` (`138,046` B, SHA-256 `af02824e7be6b3ce31553d44e1dc5d1dd1d4ae2e1e6a0c3e99e57d335674a7dd`) compiles cleanly under `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` with **EMPTY `nm -u` (`0` external symbols)**, `0` variable shifts, `0` signed integers, `0` `uint16_t` types, `0` runtime-indexed function-local automatic arrays, `0` nested bank reads (`LOOPREAD = 0`), `0` bank-selection overhead (`BANKSELECT = 0`), `0 B` `.rodata*`, `0 B` `.data`, `0 B` `.eh_frame`, and `0 B` Phase-2 RAM (`PEAK_RAM = 267,092 B <= 1,048,576 B`, `memory_log2_bytes = 20`, `781,484 B` headroom). Every cap across both phases reserves the exact deterministic uncapped-outer / uncapped-`CV_1` ceiling `B_det` (`C_rem = C - B_det`) under the Transfer-Free Whole-Unit `B_det` Dependence Lemma (Appendix G), giving a grand fresh-coin cap-loss upper-bound budget **`2.657e-07 << EPS_CAP_TOTAL = 5.000e-5`** (`2x` stress **`5.314e-07 << 5.000e-5`**).

---

## 1. Unified Three-Stage Architecture (`Phase 0` Setup + `CHAMP #04` ChaCha20-256-CTR & 15-Stage Acyclic BitSlice DFS Phase 1 + Hoisted `K = 6, L = 56, lo13` Zero-RAM Phase 2)

This submission specifies one unified freestanding C99 procedure `r45_p9_cg25_v7_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7)` (complete verbatim source in Appendix A & D, `r45_p9_cg25_v7.c`, SHA-256 `af02824e7be6b3ce31553d44e1dc5d1dd1d4ae2e1e6a0c3e99e57d335674a7dd`, `138,046` bytes) on the public `b = 31` (`DK = 2^31`) `R45-P9 CHAMP #04 (C04_br0)` differential skeleton (`p = 9`, `K = 30`, `Q = 14`, `dW[0..8] = 0`, `dW[9] = 0x8DF74862`, `W[9]^L = 0x5842002E`, unique fixed `W[14]^L = 0x3F198FFB`, `W[21]^L_ref = 0x96CF0708`, `W[20]^L_ref = 0x1108A00A` floating across the `64`-word `k6` set `R45_K6_SUP = 0x40A11494`, dynamic `2q-SG(W[21])` mask `CORE_ME4_2Q = 0x200C2000` / value `CORE_VE4_2Q = 0x20040000`, unpinned `W[19]^L in F_19_joint` [`32,768` words, base `0x00030115`] x `W[18]^L in {0x1D2A1F94, 0x1D2A1F9C}` [`2` words] = `65,536` joint leaves/outer, `dW[20] = 0xEEFFE000`, `dW[19] = 0x09FE0000`, `dW[18] = 0x7F33C580`, `dW[17] = 0x6883F008`, `dW[16] = 0xFFE03000`, `dW[15] = 0xF3FBC668`, `dW[14] = 0xBFFD7CC1`, `dW[13] = 0xED2FDCDB`):

1. **Phase 0 — Inlined 64-Round SHA-256 Key Init + Capped `W14_CONST` & `W[9]^L` Witness Setup (`preprocess_select_w9_witness_r45()`, Charged Once via `B_P0_TOT = 5,025,271,244,330` g = `2^26.084447 D_45`):** Latches `(coins0..coins7)` into `g_coin0..g_coin7`, derives epoch-0 ChaCha20 key `g_rng_key0..g_rng_key7` via inlined 64-round FIPS-180-4 SHA-256 (`0` callees inside Phase 0 -> strict Class-77 partition!), scans `P0_W14_SCAN_CAP = 65,536` words (`0x3F190000..0x3F19FFFF`) to verify unique `W14_CONST = 0x3F198FFB` (`ds0_add == -DW13` & `ds1_add == DW16 - DW9`), and runs a complete `2^32` loop-capped scan (`65,536 x 65,536`) to find `g_p0_w9_wit = 0x5842002E` (`ds0_add(w9, DW9) == -DW17`).
2. **Phase 1 — Independent 20-Round ChaCha20-256-CTR + 15-Stage Acyclic `K_f = 1` BitSlice DFS + Single `ab = 12` Union Bank + Single-Word `eq14` + Zero-RAM Complete `2^32` `find_rch_multi16` (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^187.352381 D_45`):** Executes up to `P1_G_WIN = 88008348941055677936256492327` independent `3 * 2^90`-outer windows (`2^32` sub-windows x `2^58` ChaCha20 calls = `3 * 2^58` strictly disjoint 150-bit outers per sub-window), stopping immediately (`return 1u`) on the first valid core `C_1` (`M_max = 1`):
   - **Independent Per-Outer ChaCha20-256-CTR (`chacha20_ctr_512`):** Each 512-bit output unpacks `3` disjoint 150-bit outers (`5` disjoint `u32` words each, `u0` reading `11` bits strictly disjoint from `u2`'s `19` bits; `0` shared bits, `0` Weyl/LFSR), costing `54,112.8 g/outer = 0.76620 D_45/outer` total Phase 1!
   - **Zero Per-Outer Caps + Single `ab = 12` Union Bank `g_r_union[4096]` (`128 KiB`):** The 15 acyclic `K_f = 1` stages `dfs_v7_0..14` have ZERO per-outer caps (`B_det_q = 4`, `B_det_p19 = 65,523`, `B_det_ex1 = 288,788`, `B_det_eq18 = 65,536` exact!). `extract_lsbeq_fiber` writes into disjoint regions of `g_r_union[4096]` (`r17 [0..1023]`, `r16 [1024..2047]`, `r15 [2048..2063]`, `P1_D_MAX_HOST = 4,096`, `P1_DFS_ITERS_HOST = 262,144`, `P1_SUB_CAP_EXT17 = 1,000,000,000,000,000`), `r = 14` checks single-word `W14_CONST = 0x3F198FFB` (NO `2^32` scan at `r = 14`!), `r = 13, 12` run zero-RAM complete `2^32` `find_rch_multi16` (up to `16` roots, eliminating `r = 13/12` clustering!), and `r = 12, 11, 10` are **UNCAPPED** (`0.00e+00` cap loss!).
3. **Phase 2 — Single-Core `M_max = 1` Hoisted `jo`-Outer (`256`) / `uh`-Inner (`16`) `K = 6` (`B1 = [16..21]`, `L = 56`, `lo13`) Zero-RAM Boolean Engine + `25b-CG` Floating-`W[20]` & Dynamic `2q-SG(W[21])` (`phase2_online_r45()`, Appendix A — Charged in Full via `B_online = 2^188.052003 D_45`):** Executes up to `R45_G_WIN = 6326084076974989358551568862827378634` independent windows (`2^28` so-blocks x `2^32` keyed standard-IV `B_0 -> CV_1` compressions -> `193,986,560` expected accepted `CV_1`/so-block via exact `185/4096` 3-mode carry-free `L = 56` filter x `14,680,064` `W[0]` draws/accepted `CV_1` = `764,433,123,663,534,489,600,000` draws/win), with **ZERO Phase-2 RAM** and **ZERO per-`CV_1` caps** (`B_det_1cv = 262,144` exact!). Exhibited 2-input Boolean primitives `bool_r45_k6_lo13_step` (`16,827` g / `3,584` draws = `4.6950 g/draw`), `bool_recover_m_k6` (`218` g), and `bool_ctz64` (`240` g) deliver **`5.9399 g/draw`** (`0.000084 D_45/draw`, `6.5x` faster than `R45 v6`!). Confirmation calls `compress45_reg` (`<= 6` calls/win) are charged **exclusively** via `target_compressions = 6 * R45_G_WIN` at `N_45 = 78,685` g/call, strictly disjoint from all `p2_*` rows!

---

## 2. Exact Round-by-Round Differential Mechanism (`S_30 -> Round 30 -> S_31 -> S_45`) & `CHAMP #04` Schedule Identities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 9..21`, `CHAMP #04`, `q21 = 1`, `IMG21 = 0x001FD000`, `IMG30 = 0xFFE03000`):** Drives `S_9^L == S_9^R` into `S_22 in 25b-CG CORE_b31` with Floating-`W[20]` in the `64`-word `k6` subspace around `0x1108A00A` (`R45_K6_SUP = 0x40A11494`, `3` parity checks) and `W[21]` in dynamic `2q-SG(ca_v, ce_v)` (`CORE_ME4_2Q = 0x200C2000`, `CORE_VE4_2Q = 0x20040000`). By direct substitution into the SHA-256 recurrence, `dW[22..29] = 0`, `dW[30] = 2^31`, and `dW[31..44] = 0` (`Q = 14`) hold identically!
2. **Round 22 (`dW[22] = 0`, deterministic `P = 1`), 7-Step Convergence (`r = 23..29`, `dW[23..29] = 0`), Round 30 Exact Cancellation (`dW[30] = 2^31`), & 14 Quiet Final Rounds (`r = 31..44`):** Arrives at `dS_30 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`, cancels `dh_30` identically in `T1_30`, yielding `S_31^L == S_31^R`, `S_45^L == S_45^R`, equal Davies-Meyer `CV_2^L == CV_2^R`, and equal complete 3-block 45-round digests after identical FIPS-180-4 `PAD3` (`len = 1024` bits).

Verbatim bit-exact 45-round FIPS-180-4 `CHAMP #04` witness (checked live in `experiments/verify_r45_v7_fips_s31_witness.py`, Trial 0):
```text
  ML[0..15]: 1e60c3c9 fc27c1b5 5eb01a10 43c6b819 a9acb93b 2ddf4a07 47ce0d61 bddd836d 7a7180a9 5842002e 0d119495 4d4cc4f8 c6c0fff0 41ba8275 3f198ffb 19746361
  MR[0..15]: 1e60c3c9 fc27c1b5 5eb01a10 43c6b819 a9acb93b 2ddf4a07 47ce0d61 bddd836d 7a7180a9 e6394890 21917c0d e6809248 5695e026 2eea5f50 ff170cbc 0d7029c9
  dW[0..8]=0, W[9]^L=5842002e (dW[9]=8df74862), W[14]^L=3f198ffb FIXED (dW[14]=bffd7cc1), W[20]^L=1108a00a in 64-word k6 (dW[20]=eeffe000), W[21]^L=96cf0708 in 2q-SG (dW[21]=80000000, IMG21=001fd000), dW[22..29]=0, dW[30]=80000000 (IMG30=ffe03000), dW[31..44]=0 (Q=14)
  S_22 -> r=22 (det dA=80000000, dE=0) -> S_30 (only h MSB=80000000) -> r=30 cancel -> S_31^L == S_31^R -> S_45^L == S_45^R (equal 3-block PAD3 digest)
```

Exact algebraic `CHAMP #04` fiber cardinalities (`J_7 = 182.504045 b` exact):
- Online acceptance per `W[0]` draw (`p = 9`, `0`-bit `CV_1` pin): `W[16..19]' == core` (`2^-128`); joint 64-word `k6` Floating-`W[20]` + dynamic `2q-SG(W[21]')` `sum_sg_64(c) / 2^64 = R_2q(c) * 190,464 / 2^64` (`SG_REF = 190,464`, panel mean `R_mean = 16.124778 = +4.0112 b`); `|F_30(0xFFE03000)| / 2^32 = 1/8` (`3.000000 b`) -> exact reference factor `base_pin_f = 190,464 * 0.125 / 2^192 = 2^-177.460837` multiplied per core by `prod_i = R_2q(c_i) * p_fl(c_i)` (`mean = 2^-24.216408`).
- Phase-1 exact conditional stage factors per `S_22` outer (`65,536` leaves = `F_19_joint(32,768) x Br18(2)`):
  - `E[eq18 / outer] = 65,536 / 2^32 = 2^-16.000000`
  - `E[r17 / outer]  = 2^-16 * (|F_17| / 2^32) = 2^-16 * (2,097,152 / 2^32) = 2^-27.000000`
  - `E[r16 / outer]  = 2^-27 * (|F_16| / 2^32) = 2^-27 * (2,503,232 / 2^32) = 2^-37.744640`
  - `E[r15 / outer]  = 2^-37.744640 * (|F_15| / 2^32) = 2^-37.744640 * (136,705 / 2^32) = 2^-52.683933`
  - `E[r14 / outer]  = 2^-52.683933 * (1 / 2^32) = 2^-84.683933` (unique `W14_CONST = 0x3F198FFB`)
  - `E[r13 / outer]  = 2^-84.683933 * (E13 / 2^32) = 2^-84.683933 * (0.320630 / 2^32) = 2^-118.324961`
  - Deep 4-step exact product `E13 * E12 * E11 * P10 / 2^96 = (0.320630 * 0.179350 * 6.832940 * 0.720740) / 2^96 = 2^-97.820112` -> **`J_7 = 84.683933 + 97.820112 = 182.504045 b` exact!**

---

## 3. Phase 0 (`preprocess_select_w9_witness_r45`, `0` Callees) & Phase 1 (`Appendix D`): Per-Site AST Gate Matrices, Lowerings & Exact Category Reconciliation

### 3.0 Phase 0 (One-Time Startup `preprocess_select_w9_witness_r45()`, `count = 1`, `B_P0_TOT = 5,025,271,244,330` g = `2^26.084447 D_45`)

`preprocess_select_w9_witness_r45()` inlines epoch-0 64-round FIPS-180-4 SHA-256 key derivation (`g_coin0..7 -> g_rng_key0..7`, `0` callee calls -> strictly `0` call-frame gates in `p0_ctrl_wb_frame_direct`!), scans `P0_W14_SCAN_CAP = 65,536` words (`65,537` terminating compares) to verify `W14_CONST = 0x3F198FFB`, and scans `65,536 x 65,536 = 2^32` words to find `g_p0_w9_wit = 0x5842002E`. Its single `K_f = 1` call-frame mux (`99 g`) is billed exclusively once in the top-level dispatcher (Section 4.3, Table 4.4).

| Ledger Category ID (`Phase 0`, `count = 1`) | Count | Unit Cap (g) | Gates |
|---|---:|---:|---:|
| `p0_preprocess_select_int32_add` | `8,590,262,873` | `154` | `1,322,900,482,442` |
| `p0_preprocess_select_int32_and` | `256` | `32` | `8,192` |
| `p0_preprocess_select_int32_equal` | `8,590,262,275` | `63` | `541,186,523,325` |
| `p0_preprocess_select_int32_or` | `4,294,967,424` | `32` | `137,438,957,568` |
| `p0_preprocess_select_int32_subtract` | `4,295,098,371` | `154` | `661,445,149,134` |
| `p0_preprocess_select_int32_ucompare` | `4,295,163,906` | `125` | `536,895,488,250` |
| `p0_preprocess_select_int32_xor` | `17,180,393,984` | `32` | `549,772,607,488` |
| `p0_ctrl_wb_frame_direct` | `1` | `direct` | `1,275,632,027,931` |
| **Phase-0 One-Time Total (`B_P0_TOT`)** | — | — | **`5,025,271,244,330`** |

Explicit gate-by-gate lowering of `p0_ctrl_wb_frame_direct` (`1,275,632,027,931` gates, `count = 1`; `0` callee calls, strictly disjoint from the top-level dispatcher):

| Lowered Operation (`p0_ctrl_wb_frame_direct`) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `P0_inlined_sha256_init` control decode (`dc = 1`) | `3 * 1` control-decode gates | `3` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key0` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key1` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key2` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key3` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key4` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key5` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key6` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_inlined_sha256_init` write-enable mux for `g_rng_key7` (`32` b) | `3 * 32` write-enable mux gates | `96` |
| `P0_w14_scan` & `P0_w9_scan` control decode (`dc = 12,885,426,184`) | `3 * 12,885,426,184` control-decode gates | `38,656,278,552` |
| `P0_w14_scan` & `P0_w9_scan` + `g_p0_*` scalar write-enable (`wb = 412,325,249,536`) | `3 * 412,325,249,536` write-enable mux gates | `1,236,975,748,608` |
| **Total `p0_ctrl_wb_frame_direct`** | `3 + 8*96 + 38,656,278,552 + 1,236,975,748,608 = 1,275,632,027,931` (`0` callees; entry call-frame billed exclusively in the top-level dispatcher) | **`1,275,632,027,931`** |

### 3.1 Per-Site / Per-Function Worst-Case AST Op Matrix (Phase 1, `B_WIN_P1 = 200,965,326,500,421,395,052,524,873,644,681` g/win = `54,112.8 g/outer` = `0.76620 D_45/outer`)

Every counted Phase-1 loop (`sh < 65536`, `sl < 65536`, `ca < 1048576`, `cb < 1048576`, `cc < 262144`, `b < 32`, `step < 32`, `iter < max_iters`, `hi < 65536`, `lo < 65536`) bills `iterations + 1` terminating exit tests & `+ 1` exit control decisions, and every sub-window/window cap charges its full deterministic `+B_det` / `+P1_OUT_CAP` worst-case overshoot. All four variable-addressed Phase-1 global banks (`g_r_union[4096]` `ab=12`, `g_ext_reach[64]` `ab=6`, `g_ext_valid[64]` `ab=6`, `g_ext_stk_su[64]` `ab=6`) are mapped 1-to-1 to physical 256-bit words (`w256_*_t`, `32 B` stride) and billed strictly under `addressed_memory_caps`.

| Site ID (`Phase 1`) | Per-Win Mult | `dc` | `wb` | Custom Bool (g) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `14,167,117,463,058,984,992,774` | `302,231,743,136,232,472,838,464` | `0` | `2,857,034,460,333,195,690,772,923` |
| `D0a_chacha20_ctr_512` | `1,237,940,039,285,380,274,899,124,224` | `8` | `512` | `0` | `80,690,169,700,660,371,698,199,816,044,544` |
| `D0b_rekey_sha256` | `1` | `2` | `256` | `0` | `121,846` |
| `D1_sub_chacha_body` | `1,237,940,039,285,380,274,899,124,224` | `23` | `800` | `0` | `13,703,996,234,889,159,643,133,305,159,680` |
| `D1_eval_outer` | `3,713,820,117,856,140,824,697,372,672` | `0` | `1,024` | `1,472` | `81,280,667,099,399,498,089,326,698,299,392` |
| `D2_quad` | `1,881,195,675,648,000,017,179,869,184` | `12` | `36` | `348` | `1,333,767,734,034,432,012,180,527,251,456` |
| `D2_pair19` | `21,732,534,517,760,281,419,142,135,808` | `6` | `34` | `210` | `11,887,696,381,214,873,936,270,748,286,976` |
| `D2_ex1` | `11,338,713,661,441,240,335,015,477,248` | `2` | `32` | `101` | `4,047,920,777,134,522,799,600,525,377,536` |
| `D3_eq18_leaf` | `58,411,555,507,074,976,710,656` | `10` | `1,120` | `512` | `712,095,273,186,751,041,079,607,296` |
| `D3b_bitwave` | `58,540,434,530,353,023,222,784` | `770` | `33,792` | `0` | `21,726,579,790,726,160,332,857,608,192` |
| `D3c_extract_setup` | `58,540,434,530,353,023,222,784` | `1,583` | `66,048` | `0` | `118,296,109,941,121,644,854,649,773,056` |
| `D3c_extract_iter` | `38,079,829,974,200,224,875,282,432` | `26` | `1,632` | `0` | `1,137,444,521,329,360,717,024,686,243,840` |
| `D3c_union_write` | `130,879,023,278,046,512,144` | `1` | `32` | `0` | `52,588,892,980,421,703,184,117,072` |
| `D4_r17_root_step` | `128,849,023,278,046,511,104` | `12` | `640` | `0` | `51,916,106,157,237,056,347,045,888` |
| `D5_r16_root_step` | `30,000,000,000,001,024` | `13` | `640` | `0` | `12,091,290,000,000,412,716,032` |
| `D6_r15_root_step` | `2,000,000,000,000,000,016` | `43` | `640` | `0` | `814,236,000,000,000,006,513,888` |
| `D7_find_rch_multi16` | `19,791,209,299,969` | `85,899,476,997` | `2,611,342,213,376` | `0` | `420,083,489,169,976,938,278,290,380` |
| `D7c_try_w13` | `35,184,372,088,832` | `35` | `1,024` | `0` | `314,407,548,985,802,752` |
| `D7d_try_w12` | `281,474,976,710,672` | `5` | `1,024` | `0` | `3,271,865,129,284,851,328` |
| `D7b_find_rch_exact` | `281,474,976,710,672` | `12,885,032,965` | `549,757,911,296` | `0` | `2,616,124,807,972,301,217,938,291,904` |
| `D8_find_f10_wit` | `281,474,976,710,672` | `8,590,065,669` | `549,757,911,296` | `0` | `1,823,069,470,287,045,000,844,818,624` |
| `D8b_verify_core` | `281,474,976,710,672` | `2` | `6,912` | `0` | `25,664,888,376,479,072,960` |

### 3.2 Exact Phase-1 Category-by-Category Ledger Reconciliation (`SUM(p1_*) + p1_ctrl_wb_frame_direct + p1_bool_* == B_WIN_P1 = 200,965,326,500,421,395,052,524,873,644,681` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p1_chacha20_ctr_int32_add` (`chacha20_ctr_512`) | `415,947,853,199,887,772,366,105,739,264` | `154` | `64,055,969,392,782,716,944,380,283,846,656` |
| `p1_chacha20_ctr_int32_xor` (`chacha20_ctr_512`) | `396,140,812,571,321,687,967,719,751,680` | `32` | `12,676,506,002,282,294,014,967,032,053,760` |
| `p1_chacha20_ctr_int64_add` (`chacha20_ctr_512`: `g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3, c0, c1, c2, c3`; `bitwave_lsb_exists_full`/`extract_lsbeq_fiber`: `cur, vnext, rev, g_sub_ext17_iters`; `phase1_run_subwindow`/`eq18_leaf_r45v7`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_q, g_sub_p19, g_sub_ex1, g_sub_eq18, g_sub_n_r17, g_win_n_r16, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `hi, lo, lim_hi, lim_lo`) | `4,951,760,157,141,521,099,596,496,896` | `314` | `1,554,852,689,342,437,625,273,300,025,344` |
| `p1_chacha20_ctr_int64_equal` (`chacha20_ctr_512`: `g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3, c0, c1, c2, c3`; `bitwave_lsb_exists_full`/`extract_lsbeq_fiber`: `cur, vnext, rev, g_sub_ext17_iters`; `phase1_run_subwindow`/`eq18_leaf_r45v7`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_q, g_sub_p19, g_sub_ex1, g_sub_eq18, g_sub_n_r17, g_win_n_r16, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `hi, lo, lim_hi, lim_lo`) | `3,713,820,117,856,140,824,697,372,672` | `127` | `471,655,154,967,729,884,736,566,329,344` |
| `p1_int32_add`  | `137,164,114,587,335,571,973,199,506,728` | `154` | `21,123,273,646,449,678,083,872,724,036,112` |
| `p1_int32_and`  | `146,336,718,584,380,187,675,460,750,098` | `32` | `4,682,774,994,700,166,005,614,744,003,136` |
| `p1_int32_equal`  | `283,072,478,318,709,896,580,237,376` | `63` | `17,833,566,134,078,723,484,554,954,688` |
| `p1_int32_not_equal`  | `23,613,788,610,994,703,304,973,026,400` | `63` | `1,487,668,682,492,666,308,213,300,663,200` |
| `p1_int32_or`  | `59,815,298,854,822,253,332,558,386,992` | `32` | `1,914,089,563,354,312,106,641,868,383,744` |
| `p1_int32_select`  | `339,675,812,547,812,500,132,234,240` | `96` | `32,608,878,004,590,000,012,694,487,040` |
| `p1_int32_subtract`  | `238,040,190,254,843,105,411,400,400,896` | `154` | `36,658,189,299,245,838,233,355,661,737,984` |
| `p1_int32_ucompare`  | `1,474,987,684,288,481,940,631,362,866` | `125` | `184,373,460,536,060,242,578,920,358,250` |
| `p1_int32_xor`  | `182,422,161,546,349,585,203,390,874,224` | `32` | `5,837,509,169,483,186,726,508,507,975,168` |
| `p1_int64_add` (`chacha20_ctr_512`: `g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3, c0, c1, c2, c3`; `bitwave_lsb_exists_full`/`extract_lsbeq_fiber`: `cur, vnext, rev, g_sub_ext17_iters`; `phase1_run_subwindow`/`eq18_leaf_r45v7`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_q, g_sub_p19, g_sub_ex1, g_sub_eq18, g_sub_n_r17, g_win_n_r16, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `hi, lo, lim_hi, lim_lo`) | `14,893,360,434,277,821,986,083,374,114` | `314` | `4,676,515,176,363,236,103,630,179,471,796` |
| `p1_int64_and`  | `76,863,590,538,353,519,491,515,392` | `64` | `4,919,269,794,454,625,247,456,985,088` |
| `p1_int64_equal` (`chacha20_ctr_512`: `g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3, c0, c1, c2, c3`; `bitwave_lsb_exists_full`/`extract_lsbeq_fiber`: `cur, vnext, rev, g_sub_ext17_iters`; `phase1_run_subwindow`/`eq18_leaf_r45v7`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_q, g_sub_p19, g_sub_ex1, g_sub_eq18, g_sub_n_r17, g_win_n_r16, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `hi, lo, lim_hi, lim_lo`) | `1,931,834,339,501,649,766,351,874` | `127` | `245,342,961,116,709,520,326,687,998` |
| `p1_int64_not_equal`  | `58,540,434,530,353,023,222,784` | `127` | `7,434,635,185,354,833,949,293,568` |
| `p1_int64_or`  | `69,311,874,483,937,979,495,776,256` | `64` | `4,435,959,966,972,030,687,729,680,384` |
| `p1_int64_select`  | `44,959,053,719,311,121,835,098,112` | `192` | `8,632,138,314,107,735,392,338,837,504` |
| `p1_int64_ucompare` (`chacha20_ctr_512`: `g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3, c0, c1, c2, c3`; `bitwave_lsb_exists_full`/`extract_lsbeq_fiber`: `cur, vnext, rev, g_sub_ext17_iters`; `phase1_run_subwindow`/`eq18_leaf_r45v7`/`phase1_scan_r17_roots`/`phase1_scan_r16_roots`/`phase1_scan_r15_roots`/`phase1_try_w13`: `g_sub_q, g_sub_p19, g_sub_ex1, g_sub_eq18, g_sub_n_r17, g_win_n_r16, g_win_n_r15, g_win_n_r14, g_win_n_r13`; `phase1_collect_routeB_cores`: `hi, lo, lim_hi, lim_lo`) | `22,321,351,656,809,239,197,524,430,898` | `253` | `5,647,301,969,172,737,516,973,681,017,194` |
| `p1_mem_r32_ab12`  (`g_r_union[4096]`) | `130,879,023,278,046,512,144` | `393,120` | `51,451,161,631,065,644,854,049,280` |
| `p1_mem_r64_ab6`  (`g_ext_reach[64]`, `g_ext_valid[64]`) | `40,070,204,748,232,227,664,857,088` | `12,096` | `484,689,196,634,617,025,834,111,336,448` |
| `p1_mem_r8_ab6`  (`g_ext_stk_su[64]`) | `38,079,829,974,200,224,875,282,432` | `1,512` | `57,576,702,920,990,740,011,427,037,184` |
| `p1_mem_w32_ab12`  (`g_r_union[4096]`) | `130,879,023,278,046,512,144` | `401,406` | `52,535,625,217,947,538,253,674,464` |
| `p1_mem_w64_ab6`  (`g_ext_reach[64]`, `g_ext_valid[64]`) | `3,863,668,679,003,299,532,703,744` | `12,414` | `47,963,582,981,146,960,398,984,278,016` |
| `p1_mem_w8_ab6`  (`g_ext_stk_su[64]`) | `76,218,200,382,930,802,773,787,648` | `1,662` | `126,674,649,036,430,994,210,035,070,976` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `27,378,485,047,216,408,048,783,772,743,539` |
| `p1_bool_d1_leaf` | `1` | `direct` | `5,466,773,120,200,658,916,342,608,429,056` |
| `p1_bool_quad` | `1` | `direct` | `654,656,095,125,504,005,978,594,476,032` |
| `p1_bool_pair19` | `1` | `direct` | `4,563,832,248,729,659,098,019,848,519,680` |
| `p1_bool_ex1` | `1` | `direct` | `1,145,210,079,805,565,273,836,563,202,048` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`200,965,326,500,421,395,052,524,873,644,681`** |

### 3.3 Explicit Gate-by-Gate Lowerings of `p1_ctrl_wb_frame_direct` (`Table 3.3`, Every Phase-1 `LOCAL_NOINLINE` Callee Enumerated) & Phase-1 Boolean Direct Components (`p1_bool_*`)

Explicit gate-by-gate lowering of `p1_ctrl_wb_frame_direct` (`27,378,485,047,216,408,048,783,772,743,539` g/win x `P1_G_WIN = 88,008,348,941,055,677,936,256,492,327` windows = `2,409,535,265,512,896,877,843,261,465,756,810,524,391,866,388,246,333,492,325,253` total evaluated gates; control decode `3 * 215,159,289,780,394,992,658,201,182,173` + write-enable `3 * 6,665,015,125,759,549,982,138,880,539,968` + Phase-1 call-frame mux `6,737,961,800,596,573,124,392,527,577,116`; strictly disjoint from the top-level dispatcher, `p0`, `p2`, and `target_compressions`):

| Lowered Event (`p1_ctrl_wb_frame_direct`) | `K_f` | `W_a` (b) | `W_r` (b) | Calls / Win | Gates / Call | Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| Phase-1 control-decode sum (`dc = 215,159,289,780,394,992,658,201,182,173`) | — | — | — | `1` | `3 * dc` | `645,477,869,341,184,977,974,603,546,519` |
| Phase-1 write-enable mux sum (`wb = 6,665,015,125,759,549,982,138,880,539,968`) | — | — | — | `1` | `3 * wb` | `19,995,045,377,278,649,946,416,641,619,904` |
| `chacha20_ctr_512` call-frame mux | `1` | `0` | `512` | `1,237,940,039,285,380,274,899,124,224` | `1,539` | `1,905,189,720,460,200,243,069,752,180,736` |
| `sha256_derive_chacha_key` call-frame mux | `1` | `128` | `0` | `1` | `3` | `3` |
| `phase1_eval_outer` call-frame mux | `3` | `160` | `32` | `3,713,820,117,856,140,824,697,372,672` | `1,257` | `4,668,271,888,145,169,016,644,597,448,704` |
| `dfs_v7_0, dfs_v7_1, dfs_v7_2, dfs_v7_3, dfs_v7_4, dfs_v7_5, dfs_v7_6, dfs_v7_7, dfs_v7_8, dfs_v7_9, dfs_v7_10, dfs_v7_11, dfs_v7_12, dfs_v7_13, dfs_v7_14` call-frame mux | `1` | `96` | `0` | `54,703,671,855,968,703,731,701,121,024` | `3` | `164,111,015,567,906,111,195,103,363,072` |
| `eq18_leaf_r45v7` call-frame mux | `1` | `64` | `0` | `58,411,555,507,074,976,710,656` | `3` | `175,234,666,521,224,930,131,968` |
| `bitwave_lsb_exists_full` call-frame mux | `3` | `416` | `32` | `58,540,434,530,353,023,222,784` | `2,793` | `163,503,433,643,275,993,861,235,712` |
| `extract_lsbeq_fiber` call-frame mux | `3` | `576` | `32` | `58,540,434,530,353,023,222,784` | `3,753` | `219,702,250,792,414,896,155,108,352` |
| `phase1_scan_r17_roots` call-frame mux | `1` | `32` | `32` | `58,411,555,507,074,976,710,656` | `99` | `5,782,743,995,200,422,694,354,944` |
| `phase1_scan_r16_roots` call-frame mux | `1` | `32` | `32` | `128,849,023,278,046,511,104` | `99` | `12,756,053,304,526,604,599,296` |
| `phase1_scan_r15_roots` call-frame mux | `1` | `32` | `32` | `30,000,000,000,001,024` | `99` | `2,970,000,000,000,101,376` |
| `find_rch_multi16` call-frame mux | `2` | `288` | `544` | `19,791,209,299,969` | `4,134` | `81,816,859,246,071,846` |
| `phase1_try_w13` call-frame mux | `16` | `32` | `32` | `35,184,372,088,832` | `3,024` | `106,397,541,196,627,968` |
| `phase1_try_w12` call-frame mux | `16` | `32` | `32` | `281,474,976,710,672` | `3,024` | `851,180,329,573,072,128` |
| `find_rch_exact` call-frame mux | `1` | `288` | `64` | `281,474,976,710,672` | `195` | `54,887,620,458,581,040` |
| `find_f10_wit` call-frame mux | `1` | `64` | `64` | `281,474,976,710,672` | `195` | `54,887,620,458,581,040` |
| `verify_phase1_core_r45` call-frame mux | `1` | `224` | `32` | `281,474,976,710,672` | `99` | `27,866,022,694,356,528` |
| `phase1_run_subwindow` call-frame mux | `1` | `0` | `32` | `4,294,967,296` | `99` | `425,201,762,304` |
| `phase1_run_window` call-frame mux | `1` | `0` | `32` | `1` | `99` | `99` |
| **Total `p1_ctrl_wb_frame_direct`** | — | — | — | `88,008,348,941,055,677,936,256,492,327` win | `3*dc + 3*wb + frames = 27,378,485,047,216,408,048,783,772,743,539` (total `2,409,535,265,512,896,877,843,261,465,756,810,524,391,866,388,246,333,492,325,253`) | **`27,378,485,047,216,408,048,783,772,743,539`** |

Explicit gate-by-gate lowerings of the 4 Phase-1 exhibited 2-input Boolean direct components (`p1_bool_d1_leaf`, `p1_bool_quad`, `p1_bool_pair19`, `p1_bool_ex1`):
- **`p1_bool_d1_leaf` (`5,466,773,120,200,658,916,342,608,429,056` g/win x `P1_G_WIN = 88,008,348,941,055,677,936,256,492,327` = `481,121,676,344,203,304,492,918,448,083,571,562,048,268,054,473,634,387,853,312` total evaluated gates; per-win = `3,713,820,117,856,140,824,697,372,672 * 1,472 + 58,411,555,507,074,976,710,656 * 512`):**

| Lowered Operation (`p1_bool_d1_leaf`, `bool_S0_64` & `bool_S1_64` wire-rotated 64-XOR) | Per-Call Gates | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `D1_eval_outer`: `bool_S0_64(A20, AL19, AL18, AL17, AR17)` (`5 * 64` 2-input XOR) | `320` | `3,713,820,117,856,140,824,697,372,672` | `1,188,422,437,713,965,063,903,159,255,040` |
| `D1_eval_outer`: `bool_S0_64(AL16, AR16, AL15, AR15, AL14)` (`5 * 64` 2-input XOR) | `320` | `3,713,820,117,856,140,824,697,372,672` | `1,188,422,437,713,965,063,903,159,255,040` |
| `D1_eval_outer`: `bool_S0_64(AR14, AL13, AR13, AL12, AR12)` (`5 * 64` 2-input XOR) | `320` | `3,713,820,117,856,140,824,697,372,672` | `1,188,422,437,713,965,063,903,159,255,040` |
| `D1_eval_outer`: `bool_S1_64(EL20, EL19, EL18, ER18)` (`4 * 64` 2-input XOR) | `256` | `3,713,820,117,856,140,824,697,372,672` | `950,737,950,171,172,051,122,527,404,032` |
| `D1_eval_outer`: `bool_S1_64(EL17, ER17, EL16, ER16)` (`4 * 64` 2-input XOR) | `256` | `3,713,820,117,856,140,824,697,372,672` | `950,737,950,171,172,051,122,527,404,032` |
| `D3_eq18_leaf`: `bool_S0_64(AL12, AR12)` (`2 * 64` 2-input XOR) | `128` | `58,411,555,507,074,976,710,656` | `7,476,679,104,905,597,018,963,968` |
| `D3_eq18_leaf`: `bool_S0_64(h_AL11, h_AR11)` (`2 * 64` 2-input XOR) | `128` | `58,411,555,507,074,976,710,656` | `7,476,679,104,905,597,018,963,968` |
| `D3_eq18_leaf`: `bool_S1_64(EL16, ER16)` (`2 * 64` 2-input XOR) | `128` | `58,411,555,507,074,976,710,656` | `7,476,679,104,905,597,018,963,968` |
| `D3_eq18_leaf`: `bool_S1_64(h_EL15, h_ER15)` (`2 * 64` 2-input XOR) | `128` | `58,411,555,507,074,976,710,656` | `7,476,679,104,905,597,018,963,968` |
| **Total `p1_bool_d1_leaf`** | `1,472 / outer + 512 / leaf` | `88,008,348,941,055,677,936,256,492,327 * 5,466,773,120,200,658,916,342,608,429,056 = 481,121,676,344,203,304,492,918,448,083,571,562,048,268,054,473,634,387,853,312` | **`5,466,773,120,200,658,916,342,608,429,056`** |

- **`p1_bool_quad` (`654,656,095,125,504,005,978,594,476,032` g/win x `P1_G_WIN = 88,008,348,941,055,677,936,256,492,327` = `57,615,202,056,194,295,646,991,814,812,595,410,762,259,734,839,298,793,406,464` total evaluated gates; per-win = `1,881,195,675,648,000,017,179,869,184 * 348`; `dfs_v7_2` bit-3 quad node):**

| Lowered Operation (`p1_bool_quad`: `2 * bool_pre19_3 + 4 * bool_post18_3 + 6 * bool_cond_tog`) | Gates / Visit | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `2x bool_pre19_3`: `4x SUB1_32` (`e15L, e15R, a11L, a11R`, `4 * 5 = 20 g` each) | `40` | `1,881,195,675,648,000,017,179,869,184` | `75,247,827,025,920,000,687,194,767,360` |
| `2x bool_pre19_3`: `2x SUB1_32` + `2x AND` (`e14bL, e14bR`, `12 g` each) | `24` | `1,881,195,675,648,000,017,179,869,184` | `45,148,696,215,552,000,412,316,860,416` |
| `2x bool_pre19_3`: `xaL, xaR, mR_a/x, mL_a/x, cR_a, cL_a` (`8 g` each) | `16` | `1,881,195,675,648,000,017,179,869,184` | `30,099,130,810,368,000,274,877,906,944` |
| `4x bool_post18_3`: `2x SUB1_32` (`e14L, e14R`, `10 g` each) | `40` | `1,881,195,675,648,000,017,179,869,184` | `75,247,827,025,920,000,687,194,767,360` |
| `4x bool_post18_3`: `4x FA_32` (`tL, a10L, tR, a10R`, `20 g` each) | `80` | `1,881,195,675,648,000,017,179,869,184` | `150,495,654,051,840,001,374,389,534,720` |
| `4x bool_post18_3`: `majR, majL, chR, chL` (`8 g` each) | `32` | `1,881,195,675,648,000,017,179,869,184` | `60,198,261,620,736,000,549,755,813,888` |
| `4x bool_post18_3`: `4x FA_32` + `bok` + `nc0` + `c1&sc` (`23 g` each) | `92` | `1,881,195,675,648,000,017,179,869,184` | `173,070,002,159,616,001,580,547,964,928` |
| `6x bool_cond_tog` (`2x B15[2]` + `4x W18_TOG`, upper-bounded at `4` XOR each) | `24` | `1,881,195,675,648,000,017,179,869,184` | `45,148,696,215,552,000,412,316,860,416` |
| **Total `p1_bool_quad`** | `40+24+16+40+80+32+92+24 = 348` | `88,008,348,941,055,677,936,256,492,327 * 654,656,095,125,504,005,978,594,476,032 = 57,615,202,056,194,295,646,991,814,812,595,410,762,259,734,839,298,793,406,464` | **`654,656,095,125,504,005,978,594,476,032`** |

- **`p1_bool_pair19` (`4,563,832,248,729,659,098,019,848,519,680` g/win x `P1_G_WIN = 88,008,348,941,055,677,936,256,492,327` = `401,655,341,054,642,646,635,536,244,658,035,425,567,456,269,819,480,228,495,360` total evaluated gates; per-win = `21,732,534,517,760,281,419,142,135,808 * 210`; `dfs_v7_lv` `lv != 2`):**

| Lowered Operation (`p1_bool_pair19`: `2 * bool_slice1_v3 + 2 * bool_cond_tog`) | Gates / Visit | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `2x bool_slice1_v3`: `4x SUB1_32` (`e15L, e15R, a11L, a11R`, `20 g` each) | `40` | `21,732,534,517,760,281,419,142,135,808` | `869,301,380,710,411,256,765,685,432,320` |
| `2x bool_slice1_v3`: `2x SUB1_32` + `2x AND` (`e14bL, e14bR`, `12 g` each) | `24` | `21,732,534,517,760,281,419,142,135,808` | `521,580,828,426,246,754,059,411,259,392` |
| `2x bool_slice1_v3`: `2x SUB1_32` (`e14L, e14R`, `10 g` each) | `20` | `21,732,534,517,760,281,419,142,135,808` | `434,650,690,355,205,628,382,842,716,160` |
| `2x bool_slice1_v3`: `4x FA_32` + `2x AND` (`a10L, a10R`, `22 g` each) | `44` | `21,732,534,517,760,281,419,142,135,808` | `956,231,518,781,452,382,442,253,975,552` |
| `2x bool_slice1_v3`: `majR, majL` (`8 g` each) | `16` | `21,732,534,517,760,281,419,142,135,808` | `347,720,552,284,164,502,706,274,172,928` |
| `2x bool_slice1_v3`: `chR, chL` (`6 g` each) | `12` | `21,732,534,517,760,281,419,142,135,808` | `260,790,414,213,123,377,029,705,629,696` |
| `2x bool_slice1_v3`: `4x FA_32` + `bok` + `nc0` + `c1&sc` (`23 g` each) | `46` | `21,732,534,517,760,281,419,142,135,808` | `999,696,587,816,972,945,280,538,247,168` |
| `2x bool_cond_tog` (`<= 4` XOR gates each) | `8` | `21,732,534,517,760,281,419,142,135,808` | `173,860,276,142,082,251,353,137,086,464` |
| **Total `p1_bool_pair19`** | `40+24+20+44+16+12+46+8 = 210` | `88,008,348,941,055,677,936,256,492,327 * 4,563,832,248,729,659,098,019,848,519,680 = 401,655,341,054,642,646,635,536,244,658,035,425,567,456,269,819,480,228,495,360` | **`4,563,832,248,729,659,098,019,848,519,680`** |

- **`p1_bool_ex1` (`1,145,210,079,805,565,273,836,563,202,048` g/win x `P1_G_WIN = 88,008,348,941,055,677,936,256,492,327` = `100,788,048,314,342,408,987,384,178,844,074,349,616,228,315,926,303,862,685,696` total evaluated gates; per-win = `11,338,713,661,441,240,335,015,477,248 * 101`; non-pivot bit-slice step):**

| Lowered Operation (`p1_bool_ex1`: `1 * bool_slice1_v3`) | Gates / Step | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `bool_slice1_v3`: `4x SUB1_32` (`e15L, e15R, a11L, a11R`) | `20` | `11,338,713,661,441,240,335,015,477,248` | `226,774,273,228,824,806,700,309,544,960` |
| `bool_slice1_v3`: `2x SUB1_32` + `2x AND` (`e14bL, e14bR`) | `12` | `11,338,713,661,441,240,335,015,477,248` | `136,064,563,937,294,884,020,185,726,976` |
| `bool_slice1_v3`: `2x SUB1_32` (`e14L, e14R`) | `10` | `11,338,713,661,441,240,335,015,477,248` | `113,387,136,614,412,403,350,154,772,480` |
| `bool_slice1_v3`: `4x FA_32` + `2x AND` (`a10L, a10R`) | `22` | `11,338,713,661,441,240,335,015,477,248` | `249,451,700,551,707,287,370,340,499,456` |
| `bool_slice1_v3`: `majR, majL` (`2 * 4` gates) | `8` | `11,338,713,661,441,240,335,015,477,248` | `90,709,709,291,529,922,680,123,817,984` |
| `bool_slice1_v3`: `chR, chL` (`2 * 3` gates) | `6` | `11,338,713,661,441,240,335,015,477,248` | `68,032,281,968,647,442,010,092,863,488` |
| `bool_slice1_v3`: `2x FA_32` (`s0_, c0_, s1_, c1_`) + `bok` (`1` XOR) | `11` | `11,338,713,661,441,240,335,015,477,248` | `124,725,850,275,853,643,685,170,249,728` |
| `bool_slice1_v3`: `2x FA_32` (`sc, cc2, c1, c2`) + `nc0` (`1` XOR) + `c1&sc` (`1` AND) | `12` | `11,338,713,661,441,240,335,015,477,248` | `136,064,563,937,294,884,020,185,726,976` |
| **Total `p1_bool_ex1`** | `20+12+10+22+8+6+11+12 = 101` | `88,008,348,941,055,677,936,256,492,327 * 1,145,210,079,805,565,273,836,563,202,048 = 100,788,048,314,342,408,987,384,178,844,074,349,616,228,315,926,303,862,685,696` | **`1,145,210,079,805,565,273,836,563,202,048`** |

---

## 4. Phase 2 (`Appendix A`): Per-Site AST Gate Matrix, Exact Category Reconciliation (`B_WIN_P2_TOT = 4,540,641,251,178,177,307,386,304` g/win = `5.9399 g/draw`), Zero-RAM Proof, & Direct Lowerings

### 4.1 Per-Site / Per-Function Worst-Case AST Op Matrix (Phase 2, Strictly Disjoint From `target_compressions`)

Every counted Phase-2 loop (`st < 16384`, `so < 16384`, `sih < 65536`, `sil < 65536`, `jo < 256`, `uh < 16`, `iter < 64`) bills `iterations + 1` terminating exit tests & `+ 1` exit control decisions, and every `so`-block cap charges full deterministic `+B_det_1cv = 262,144` worst-case overshoot. To preserve a 100% strictly disjoint charged-work partition, the `6` worst-case confirmation calls to `compress45_reg` per window (`2 * R45_CAP_G1`) are charged exclusively via `target_compressions = 6 * R45_G_WIN` at `N_45 = 78,685` g/call, strictly excluded from every `p2_*` integer category and `p2_ctrl_wb_frame_direct`.

| Site ID (`Phase 2`) | Per-Win Mult | `dc` | `wb` | Custom Bool (g) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `52,778,705,682,438` | `1,125,968,627,368,192` | `0` | `10,643,593,615,640,827` |
| `A2a_b0_raw` | `1,152,921,504,606,846,976` | `21` | `11,712` | `0` | `142,678,647,881,115,740,667,904` |
| `A2b_cv1_prep` | `52,210,696,192,000,000` | `203` | `60,608` | `0` | `17,364,285,550,231,552,000,000` |
| `A2c_jo_step` | `13,365,938,225,152,000,000` | `19` | `544` | `0` | `55,722,596,460,658,688,000,000` |
| `A3_uh_step` | `213,855,011,602,432,000,000` | `3` | `128` | `16,827` | `3,769,408,434,504,466,432,000,000` |
| `A3b_lo13_hit` | `95,294,657,248,744,177,664` | `8` | `512` | `647` | `545,466,618,091,811,672,948,736` |
| `A4a_confirm_w16_to_sg` | `8,123,432,424,177,664` | `13` | `3,840` | `0` | `349,843,740,779,635,277,824` |
| `A4b_confirm_out` | `3` | `1` | `8,256` | `0` | `91,188` |
| `A5_compress45_wc` (`compress45_reg`) | `6` | `0` | `0` | `0` | `Charged once as a target compression at N_45 = 78,685 g/call (472,110 g/win; strictly excluded from all p2_* rows)` |

### 4.2 Exact Phase-2 Category-by-Category Ledger Reconciliation (`SUM(p2_*) + p2_ctrl_wb_frame_direct + p2_bool_* + 6 * N_45 == B_WIN_P2_TOT = 4,540,641,251,178,177,307,386,304` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `1,619,243,691,249,386,930,275` | `154` | `249,363,528,452,405,587,262,350` |
| `p2_int32_and` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `859,055,085,778,764,824,576` | `32` | `27,489,762,744,920,474,386,432` |
| `p2_int32_equal` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `97,757,132,346,533,871,616` | `63` | `6,158,699,337,831,633,911,808` |
| `p2_int32_not_equal` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `1,250,402,693,696,978,947` | `63` | `78,775,369,702,909,673,661` |
| `p2_int32_or` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `324,835,334,443,499,520,021` | `32` | `10,394,730,702,191,984,640,672` |
| `p2_int32_select` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `4,716,107,410,811,387,904` | `96` | `452,746,311,437,893,238,784` |
| `p2_int32_subtract` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `434,294,947,448,252,006,400` | `154` | `66,881,421,907,030,808,985,600` |
| `p2_int32_ucompare` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `458,659,269,494,100,230,145` | `125` | `57,332,408,686,762,528,768,125` |
| `p2_int32_xor` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `789,279,691,281,503,617,048` | `32` | `25,256,950,121,008,115,745,536` |
| `p2_int64_add` (`phase2_online_r45`: `hi, lo, lim_hi, lim_lo`; `run_window_r45`/`run_so_block_r45`: `win_hi, win_lo, g_so_lo13`; `run_p2_cv1_k6_lo13`/`check_p2_k6_lo13_hits`: `eq64, m_al`) | `95,294,657,248,744,177,666` | `314` | `29,922,522,376,105,671,787,124` |
| `p2_int64_and` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `95,294,657,248,744,177,664` | `64` | `6,098,858,063,919,627,370,496` |
| `p2_int64_equal` (`phase2_online_r45`: `hi, lo, lim_hi, lim_lo`; `run_window_r45`/`run_so_block_r45`: `win_hi, win_lo, g_so_lo13`; `run_p2_cv1_k6_lo13`/`check_p2_k6_lo13_hits`: `eq64, m_al`) | `2` | `127` | `254` |
| `p2_int64_not_equal` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `404,444,326,099,920,355,328` | `127` | `51,364,429,414,689,885,126,656` |
| `p2_int64_or` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `46,780,783,788,032,000,000` | `64` | `2,993,970,162,434,048,000,000` |
| `p2_int64_select` (excludes `compress45_reg` internals, charged exclusively in `target_compressions`) | `6,839,601,201,152,000,000` | `192` | `1,313,203,430,621,184,000,000` |
| `p2_int64_subtract` (`phase2_online_r45`: `hi, lo, lim_hi, lim_lo`; `run_window_r45`/`run_so_block_r45`: `win_hi, win_lo, g_so_lo13`; `run_p2_cv1_k6_lo13`/`check_p2_k6_lo13_hits`: `eq64, m_al`) | `95,294,657,248,744,177,664` | `314` | `29,922,522,376,105,671,786,496` |
| `p2_int64_ucompare` (`phase2_online_r45`: `hi, lo, lim_hi, lim_lo`; `run_window_r45`/`run_so_block_r45`: `win_hi, win_lo, g_so_lo13`; `run_p2_cv1_k6_lo13`/`check_p2_k6_lo13_hits`: `eq64, m_al`) | `1,152,921,504,606,846,978` | `253` | `291,689,140,665,532,285,434` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `315,131,109,106,283,002,996,158` |
| `p2_bool_k6_lo13_step` | `1` | `direct` | `3,598,538,280,234,123,264,000,000` |
| `p2_bool_lo13_check` | `1` | `direct` | `61,655,643,239,937,482,948,608` |
| `target_compressions` (`6 * N_45`, strictly disjoint) | `6` | `78,685` | `472,110` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`4,540,641,251,178,177,307,386,304`** |

### 4.3 Explicit Gate-by-Gate Lowerings of `p2_ctrl_wb_frame_direct` (`Table 4.3`), `p2_bool_k6_lo13_step`, `p2_bool_lo13_check` & `top_level_dispatcher` (`Table 4.4`)

Explicit gate-by-gate lowering of `p2_ctrl_wb_frame_direct` (`315,131,109,106,283,002,996,158` g/win x `R45_G_WIN = 6,326,084,076,974,989,358,551,568,862,827,378,634` windows = `1,993,545,891,476,724,974,730,634,739,328,827,264,482,358,850,268,575,113,288,172` total evaluated gates; control decode `3 * 1,692,790,899,399,077,199,881` + write-enable `3 * 100,133,974,034,188,600,369,600` + Phase-2 call-frame mux `9,650,814,305,519,970,287,715`; strictly excludes `compress45_reg`, charged exclusively in `target_compressions`):

| Lowered Event (`p2_ctrl_wb_frame_direct`) | `K_f` | `W_a` (b) | `W_r` (b) | Calls / Win | Gates / Call | Gates / Win |
|---|---:|---:|---:|---:|---:|---:|
| Phase-2 control-decode sum (`dc = 1,692,790,899,399,077,199,881`) | — | — | — | `1` | `3 * dc` | `5,078,372,698,197,231,599,643` |
| Phase-2 write-enable mux sum (`wb = 100,133,974,034,188,600,369,600`) | — | — | — | `1` | `3 * wb` | `300,401,922,102,565,801,108,800` |
| `prep_p2_k6_cv1` call-frame mux | `1` | `224` | `1344` | `52,210,696,192,000,000` | `4,035` | `210,670,159,134,720,000,000` |
| `run_p2_cv1_k6_lo13` call-frame mux | `1` | `1440` | `32` | `52,210,696,192,000,000` | `99` | `5,168,858,923,008,000,000` |
| `check_p2_k6_lo13_hits` call-frame mux | `1` | `256` | `32` | `95,294,657,248,744,177,664` | `99` | `9,434,171,067,625,673,588,736` |
| `confirm_candidate_r45` call-frame mux | `1` | `800` | `32` | `8,123,432,424,177,664` | `99` | `804,219,809,993,588,736` |
| `run_so_block_r45` call-frame mux | `1` | `192` | `32` | `268,435,456` | `99` | `26,575,110,144` |
| `run_window_r45` call-frame mux | `1` | `128` | `32` | `1` | `99` | `99` |
| **Total `p2_ctrl_wb_frame_direct`** | — | — | — | `6,326,084,076,974,989,358,551,568,862,827,378,634` win | `3*dc + 3*wb + frames = 315,131,109,106,283,002,996,158` (total `1,993,545,891,476,724,974,730,634,739,328,827,264,482,358,850,268,575,113,288,172`) | **`315,131,109,106,283,002,996,158`** |

Explicit gate-by-gate lowering of `p2_bool_k6_lo13_step` (`3,598,538,280,234,123,264,000,000` g/win x `R45_G_WIN = 6,326,084,076,974,989,358,551,568,862,827,378,634` = `22,764,655,714,974,049,261,780,277,661,929,750,660,989,023,674,355,941,376,000,000` total evaluated gates; per-win = `213,855,011,602,432,000,000 * 16,827`; `261 * 64 + 123 = 16,827` exact 2-input Boolean gates per `bool_r45_k6_lo13_step` call covering `3,584` draws = `4.6950 g/draw`):

| Lowered Operation (`p2_bool_k6_lo13_step`: `bool_r45_k6_lo13_step`) | Exact 2-Input Gates / Call | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| Folded 4-bit scalar `d28_0, db1..3, eu0..3, inv_s0_top4, r_diff, r_tot, p0K, p1K` + `W64` scalar XORs (`123 g`) | `123` | `213,855,011,602,432,000,000` | `26,304,166,427,099,136,000,000` |
| `MR0..MR12` (`13` `u64` AND + `13` `u64` XOR = `26 * 64`; compile-time `M_LP ^ W64` = `0 g` wire/NOT) | `1,664` | `213,855,011,602,432,000,000` | `355,854,739,306,446,848,000,000` |
| `e28..e31` carry ripple (`4` `u64` XOR + `3` `u64` AND = `7 * 64`) | `448` | `213,855,011,602,432,000,000` | `95,807,045,197,889,536,000,000` |
| Bits `0..2` (`u,v` FA identity: `6 + 9 + 12 = 27` `u64` ops = `27 * 64`) | `1,728` | `213,855,011,602,432,000,000` | `369,541,460,049,002,496,000,000` |
| Causal inverse `vp0..vp3`, `ca1..ca3`, `ce1..ce3` + Bits `3..5` (`4+13+9+13+10+14 = 63` `u64` ops = `63 * 64`) | `4,032` | `213,855,011,602,432,000,000` | `862,263,406,781,005,824,000,000` |
| `vp4..vp5`, `m2..m5`, `te3..te5` (`26 * 64`) + `L=56` 3-mode range check (`11 * 64`) + `r6..r12, al0_uh3` (`7 * 64`) | `2,816` | `213,855,011,602,432,000,000` | `602,215,712,672,448,512,000,000` |
| Bits `6..9` (`15 + 14 + 14 + 14 = 57` `u64` ops = `57 * 64`) | `3,648` | `213,855,011,602,432,000,000` | `780,143,082,325,671,936,000,000` |
| Bits `10..12` (`15 + 15 + 7 = 37` `u64` ops = `37 * 64`; bit-12 scalars absorbed into `MR12`) | `2,368` | `213,855,011,602,432,000,000` | `506,408,667,474,558,976,000,000` |
| **Total `p2_bool_k6_lo13_step`** | `123+1664+448+1728+4032+2816+3648+2368 = 16,827` | `6,326,084,076,974,989,358,551,568,862,827,378,634 * 3,598,538,280,234,123,264,000,000 = 22,764,655,714,974,049,261,780,277,661,929,750,660,989,023,674,355,941,376,000,000` | **`3,598,538,280,234,123,264,000,000`** |

Explicit gate-by-gate lowering of `p2_bool_lo13_check` (`61,655,643,239,937,482,948,608` g/win x `R45_G_WIN = 6,326,084,076,974,989,358,551,568,862,827,378,634` = `390,038,782,955,819,154,170,301,614,655,150,133,217,022,927,931,513,579,241,472` total evaluated gates; per-win = `95,294,657,248,744,177,664 * 647`):

| Lowered Operation (`p2_bool_lo13_check`: `bool_recover_m_k6 + bool_ctz64 + bool_S0_64 + bool_S1_64 + bool_s0_61`) | Exact 2-Input Gates / Hit | Mult / Win | Gates / Win |
|---|---:|---:|---:|
| `bool_ctz64`: 64-bit OR-reduction tree (`31 + 15 + 7 + 3 + 1 = 57` 2-input OR gates) | `57` | `95,294,657,248,744,177,664` | `5,431,795,463,178,418,126,848` |
| `bool_ctz64`: 5-stage 2:1 mux network (`96 + 48 + 24 + 12 + 3 = 183` 2-input gates) | `183` | `95,294,657,248,744,177,664` | `17,438,922,276,520,184,512,512` |
| `bool_recover_m_k6`: 6-bit sub `l=(d_hi_lo6-lp)&63` (`27` g) + 6-bit add `el` (`24` g) | `51` | `95,294,657,248,744,177,664` | `4,860,027,519,685,953,060,864` |
| `bool_recover_m_k6`: 4-bit sub `d28` (`17` g) + 3-bit add `eu0..2` (`12` g) | `29` | `95,294,657,248,744,177,664` | `2,763,545,060,213,581,152,256` |
| `bool_recover_m_k6`: linear `mr0..5` + exact 6-bit causal inverse `e0..e5 -> vp0..vp5 -> m` (`138` g) | `138` | `95,294,657,248,744,177,664` | `13,150,662,700,326,696,517,632` |
| `bool_S0_64(a0)`: wire-rotated 32-bit `S0` (`64` 2-input XOR gates) | `64` | `95,294,657,248,744,177,664` | `6,098,858,063,919,627,370,496` |
| `bool_S1_64(e0v)`: wire-rotated 32-bit `S1` (`64` 2-input XOR gates) | `64` | `95,294,657,248,744,177,664` | `6,098,858,063,919,627,370,496` |
| `bool_s0_61(w1)`: wire-rotated 32-bit `s0` (`61` 2-input XOR gates) | `61` | `95,294,657,248,744,177,664` | `5,812,974,092,173,394,837,504` |
| **Total `p2_bool_lo13_check`** | `57+183+51+29+138+64+64+61 = 647` | `6,326,084,076,974,989,358,551,568,862,827,378,634 * 61,655,643,239,937,482,948,608 = 390,038,782,955,819,154,170,301,614,655,150,133,217,022,927,931,513,579,241,472` | **`61,655,643,239,937,482,948,608`** |

Explicit gate-by-gate lowering of `top_level_dispatcher` (`Table 4.4`, `4,913` gates, `count = 1`; owns the `K_f = 1` entry/exit call-frame mux for `preprocess_select_w9_witness_r45`, `phase1_collect_routeB_cores`, and `phase2_online_r45` exclusively):

| Lowered Operation (`top_level_dispatcher`) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin0` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin1` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin2` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin3` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin4` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin5` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin6` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_coin7` (`32` b) | `3 * 32` write-enable mux | `96` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_ncores`, `g_r45_found` (`2 * 32` b) | `3 * 64` write-enable mux | `192` |
| `r45_p9_cg25_v7_attack`: write-enable mux for `g_rng_ctr_0..3` (`4 * 64` b) | `3 * 256` write-enable mux | `768` |
| `r45_p9_cg25_v7_attack`: call `preprocess_select_w9_witness_r45()` call-frame mux (`K_f=1, W_a=0, W_r=32`) | `3 * 32 + 3` call-frame mux | `99` |
| `r45_p9_cg25_v7_attack`: Phase-0 failure branch decode & zero test | `63 + 96 + 3` gates | `162` |
| `r45_p9_cg25_v7_attack`: call `phase1_collect_routeB_cores()` call-frame mux (`K_f=1, W_a=0, W_r=32`) | `3 * 32 + 3` call-frame mux | `99` |
| `r45_p9_cg25_v7_attack`: Phase-1 failure branch decode & zero test | `63 + 96 + 3` gates | `162` |
| `r45_p9_cg25_v7_attack`: return `phase2_online_r45()` call-frame mux & exit (`K_f=1, W_a=0, W_r=32`) | `2 * 99` entry/exit mux | `198` |
| `phase1_collect_routeB_cores` & `phase2_online_r45` outer `while` terminating-exit boundary (`1,343 + 1,122`) | init `hi,lo` + final exit compare/return | `2,465` |
| **Total `top_level_dispatcher`** | `8*96 + 192 + 768 + 99 + 162 + 99 + 162 + 198 + 2465 = 4,913` | **`4,913`** |

### 4.4 Exact Memory Accounting (`PEAK_RAM = 267,092 B <= 1,048,576 B`, `memory_log2_bytes = 20`)

Freestanding `gcc -Os -std=c99 -ffreestanding -Werror` ELF section sizes (`size -A r45_p9_cg25_v7.o`, `nm -u` EMPTY, `0` variable shifts): `.text = 120,340 B`, `.rodata* = 0 B`, `.data = 0 B`, `.eh_frame = 0 B`, `.bss = 138,560 B`, maximum static call-chain stack (`-fstack-usage`) `= 6,552 B` (`<= STACK_BOUND = 8,192 B`), which counts the live scalar register working state in the bytes alongside all static buffers (`PEAK_RAM = 120,340 + 0 + 138,560 + 8,192 = 267,092 B <= 1,048,576 B`, `781,484 B` headroom -> **`memory_log2_bytes = 20`**, `0` memory surcharge!).

Complete `.bss` symbol map (`0 B` unitemized; ALL 4 variable-addressed arrays `g_r_union`, `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su` are billed under `addressed_memory_caps` in Table 3.2):

| `.bss` Symbol | Size |
|---|---:|
| `g_r45_out_m0` (addressed global array) | `128` B |
| `g_r45_out_m1` (addressed global array) | `128` B |
| `g_ext_reach` (addressed global array) | `2,048` B |
| `g_ext_stk_su` (addressed global array) | `2,048` B |
| `g_ext_valid` (addressed global array) | `2,048` B |
| `g_r_union` (addressed global array) | `131,072` B |
| `g_coin0..g_coin7` (`8` `u32` input coins) | `32` B |
| Scalar `.bss` state (`88` symbols: `g_c_A1`, `g_c_A2`, `g_c_A3`, `g_c_A4`, `g_c_A5`, `g_c_A6`, `g_c_A7`, `g_c_A8`, `g_c_C16`, `g_c_DW10`, `g_c_DW11`, `g_c_DW12`, `g_c_DW13`, `g_c_L20_0`, `g_c_L20_1`, `g_c_L20_2`, `g_c_L20_3`, `g_c_L20_4`, `g_c_L20_5`, `g_c_L20_6`, `g_c_L20_7`, `g_c_W16`, `g_c_W17`, `g_c_W18`, `g_c_W19`, `g_c_WL_10`, `g_c_WL_11`, `g_c_WL_12`, `g_c_WL_13`, `g_c_WL_14`, `g_c_WL_15`, `g_ncores`, `g_out_eq18`, `g_out_ex1`, `g_out_p19`, `g_out_q`, `g_p0_dw9`, `g_p0_t10`, `g_p0_w14_const`, `g_p0_w9_wit`, `g_p1_AL13`, `g_p1_AR13`, `g_p1_L20_0`, `g_p1_L20_1`, `g_p1_L20_2`, `g_p1_L20_3`, `g_p1_L20_4`, `g_p1_L20_5`, `g_p1_L20_6`, `g_p1_L20_7`, `g_p1_T1_16_L`, `g_p1_T1_16_R`, `g_p1_T1_17_L`, `g_p1_T1_17_R`, `g_p1_found_core`, `g_r45_found`, `g_rng_key0`, `g_rng_key1`, `g_rng_key2`, `g_rng_key3`, `g_rng_key4`, `g_rng_key5`, `g_rng_key6`, `g_rng_key7`, `g_so_w16`, `g_win_n_g1`, `g_rng_ctr_0`, `g_rng_ctr_1`, `g_rng_ctr_2`, `g_rng_ctr_3`, `g_so_lo13`, `g_sub_eq18`, `g_sub_ex1`, `g_sub_ext17_iters`, `g_sub_n_r17`, `g_sub_p19`, `g_sub_q`, `g_win_n_r13`, `g_win_n_r14`, `g_win_n_r15`, `g_win_n_r16`, `g_r12_ctx`, `g_r15_ctx`, `g_r16_ctx`, `g_r13_ctx`, `g_p1_o`, `g_r17_ctx`, `g_p2_cv`) | `880` B |
| ELF 32-byte section-alignment padding | `176` B |
| **Total `.bss` (`0 B` unitemized)** | **`138,560` B** |

---

## 5. Statistical Foundations (`H4`, `H3/H5/H6`, `H11`, Sensitivity Tables, & Public-Seed Experiments)

### 5.1 Phase-1 `H4` Composition, Explicit `F-CRYPTO-02` `p_win` Derivation, & Route-Own `CHAMP #04` Confirmatory Assay (`H4_charged = 186.142041 b/outer`)
- **Exact `H4` Build-Up:** Exact 10-word `CHAMP #04` `J_7 = 182.504045 b` (`|F_17| = 2,097,152`, `|F_16| = 2,503,232`, `|F_15| = 136,705`, `W14_CONST = 0x3F198FFB` unique) + 200M `F_15|F_16` (`P1_OUT_CAP_R15 = 16`, `f15_bf_kat_bad = 0`, `f_bad = 0`) EB99 excess **`+0.483300 b`** (`15.422593 b` vs `14.939293 b`) + `L7 eq11` clustering **`+2.154696 b`** (`mult11 = 4.452749`) = baseline **`H4_BASE = 185.142041 b`** (`-3.5110 b` faster than `R45 v6`'s `188.653032 b`!) + explicit conservative collective effective floor **`rho_chain_eff = 0.500000` (`+1.000000 b`)** -> **`H4_CHARGED = 186.142041 b/outer`**.
- **Explicit `F-CRYPTO-02` `p_win` Derivation Before `Bin(P1_G_WIN, p_win)` (`H11`):** Within each `P1_WIN_OUTERS = 3 * 2^90` window, each outer draws a strictly disjoint 150-bit slice from keyed `chacha20_ctr_512()` (independent outers under `H1`/`H-PRG`). With declared per-outer core density `q_outer = 2^-186.142041 = 9.239792e-57`, the per-window nonempty emission probability is `p_win = 1 - (1 - q_outer)^(3 * 2^90) >= 1 - exp(-3 * 2^90 * q_outer) = 3.431493e-29` (`mu_win = 3.431493e-29`). Across `P1_G_WIN = 88008348941055677936256492327` disjoint windows, `N ~ Bin(P1_G_WIN, p_win)` has `E[N] = P1_G_WIN * p_win >= lam_LCB = 3.020000` (`lam_base = 6.040000`), giving exact `P(N >= 1) = 1 - (1 - p_win)^P1_G_WIN >= 1 - exp(-3.020000) = 0.95119878` (`P(N = 0) <= 4.880122e-02`)!
- **Route-Own `CHAMP #04` 32-Window Production-vs-Constructed `Q` Assay (`r45_v7_c04_h4_prod_vs_q.json`, SHA-256 `f3bba18f071b6d786801f2a97bb5d92b540b72aafb18011f474fde638bebb5b6`, `verify_bad = 0`, `8,388,608` contexts/arm on reduced widths & `131,072` contexts/arm full-32b `eq17+F_17`):**

| `CHAMP #04` Link & Width | `n_arm` | `prod` | `Q` | `rho = prod/Q` | `LCB99_delta` | `LCB99_t31` |
|---|---:|---:|---:|---:|---:|---:|
| `eq17_F17_lo8` | `8,388,608` | `33,263` | `33,184` | `1.00238` | `0.98429` | `0.96740` |
| `eq17_F17_lo12` | `8,388,608` | `2,079` | `2,108` | `0.98624` | `0.91533` | `0.89250` |
| `eq17_F17_lo16` | `8,388,608` | `120` | `123` | `0.97561` | `0.68440` | `0.38340` |
| `eq17_F17_full32` | `131,072` | `6` | `7` | `0.85714` | `-0.25222` | `0.68519` |
| `eq16_F16_lo8` | `8,388,608` | `33,295` | `33,039` | `1.00775` | `0.98954` | `0.97148` |
| `eq16_F16_lo12` | `8,388,608` | `2,088` | `1,997` | `1.04557` | `0.96944` | `0.93641` |
| `eq16_F16_lo16` | `8,388,608` | `158` | `125` | `1.26400` | `0.91201` | `0.56458` |
| `eq15_F15_lo8` | `8,388,608` | `32,946` | `32,875` | `1.00216` | `0.98398` | `0.96953` |
| `eq15_F15_lo12` | `8,388,608` | `2,106` | `2,102` | `1.00190` | `0.93004` | `0.87692` |
| `eq15_F15_lo16` | `8,388,608` | `118` | `122` | `0.96721` | `0.67669` | `0.21985` |

### Table 5.1A: Phase-1 (`H4`) Fixed-Bound & Re-Pricing Sensitivity (FIXED `P1_G_WIN` & `R45_G_WIN` — FORTRESS Cushion `+2.0046 b` `p_os99_strat` / `+2.1185 b` `p_os99_288` Above `H4_BASE`!)
| `H4` Scenario | Effective `H4` | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Status | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`184.8924 b`, `0.2496 b` faster than baseline) | `184.8924 b` | `0.5188` | `0.5009` | `0.5570` | `PASS >= 0.39` | `188.3842 b` |
| Exact `H4_BASE` (unit transfer `1.0000`, `0.0000 b` shift) | `185.1420 b` | `0.5180` | `0.5001` | `0.5561` | `PASS >= 0.39` | `188.4392 b` |
| Benchmark `0.90x` floor (effective factor `0.9000`, `+0.1520 b`) | `185.2940 b` | `0.5170` | `0.4991` | `0.5550` | `PASS >= 0.39` | `188.4765 b` |
| Assumed 3-deep-link `0.90^3 = 0.7290` (`+0.4560 b`) | `185.5981 b` | `0.5129` | `0.4952` | `0.5506` | `PASS >= 0.39` | `188.5602 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.500000`, `+1.0000 b`, `H4 = 186.1420 b`, `lam_LCB = 3.0200`)** | `186.1420 b` | `0.4939` | `0.4768` | `0.5302` | `PASS >= 0.39` | `188.7442 b` |
| **Transfer stress `0.2500x` (`+2.0000 b` above baseline, `+1.00 b` beyond paid floor)** | `187.1420 b` | `0.4045` | `0.3905` | `0.4343` | `PASS >= 0.39` | `189.2100 b` |
| **Fixed-bound cushion (`+2.0046 b` `p_os99_strat` boundary; crossing `+2.0051 b`)** | `187.1471 b` | `0.4039` | `0.3899` | `0.4336` | `BELOW-0.39 (p_st)` | `189.2128 b` |
| **Fixed-bound cushion (`+2.1185 b` `p_os99_288` boundary; crossing `+2.1190 b`)** | `187.2610 b` | `0.3899` | `0.3765` | `0.4186` | `BELOW-0.39 (RE-PRICE)` | `189.2769 b` |
| Severe transfer stress `0.1250x` (`+3.0000 b`) | `188.1420 b` | `0.2752` | `0.2657` | `0.2954` | `BELOW-0.39 (RE-PRICE)` | `189.8440 b` |

### Table 5.1B: Online (`H1/H2/H3/H5/H6/H12`) Fixed-Bound & Re-Pricing Sensitivity
| Online Rate Scenario | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Min Cohort LCB | Status | Re-Priced `time_log2` |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b` shift, `1.000x`)** | `0.4939` | `0.4768` | `0.5302` | `0.4783` | `PASS >= 0.39` | `188.7442 b` |
| Online `0.1000 b` slower (`0.933x` rate) | `0.4711` | `0.4549` | `0.5063` | `0.4563` | `PASS >= 0.39` | `188.8069 b` |
| Online `0.2500 b` slower (`0.841x` rate) | `0.4378` | `0.4230` | `0.4708` | `0.4240` | `PASS >= 0.39` | `188.9040 b` |
| **Just past `p_os99_strat < 0.39` (`0.4112 b` slower, crossing `0.4107 b`)** | `0.4035` | `0.3899` | `0.4335` | `0.3908` | `BELOW-0.39 (p_st)` | `189.0122 b` |
| **Just past `p_os99_288 < 0.39` (`0.4771 b` slower, crossing `0.4766 b`)** | `0.3899` | `0.3768` | `0.4186` | `0.3776` | `BELOW-0.39 (RE-PRICE)` | `189.0575 b` |
| Online `0.5000 b` slower (`0.707x` rate) | `0.3852` | `0.3724` | `0.4135` | `0.3731` | `BELOW-0.39 (RE-PRICE)` | `189.0734 b` |
| Online `1.0000 b` slower (`0.500x` rate) | `0.2927` | `0.2831` | `0.3097` | `0.2835` | `BELOW-0.39 (RE-PRICE)` | `189.4392 b` |
| Drop all 7 public-seed experiments from bounds (`H12`, `0.0000 b` shift) | `0.4939` | `0.4768` | `0.5302` | `0.4783` | `PASS >= 0.39` | `188.7442 b` |

### 5.2 Participant-Run Archival `288`-Core (`3 x 96`, `DEN = 2^39`) `CHAMP #04` `25b-CG` Floating-`W[20]` + Dynamic `2q-SG(W[21])` Unmodified 45-Round FIPS-180-4 Panel (`H3`, `H5`, `H6`, `H11`)
Using a pre-declared deterministic consecutive index schedule (`cid = 0..287` across `3` disjoint cohorts of `96`, `COH_SEEDS = (0x202612274574C001, 0x202612274574C102, 0x202612274574C203)`, `src_seed = COH_SEEDS[cid // 96] ^ ((cid + 1) * 0x9E3779B97F4A7C15ULL)`), **`288` candidate `CHAMP #04` `25b-CG` cores were generated and `288` retained (`100%`, `0` dropped)** prior to Phase-2 45R FIPS SMC evaluation (`18,432/18,432` valid `k6` `W[20]` words, dynamic `2q-SG(W[21])`, `DEN = 2^39 = 549,755,813,888`, `bad0 = 0`, `biject_err = 0`; raw JSONL SHA-256 `c1ac741412924c3b5b6a53c5119e24078fec5187133b079298cfb5ff7166794a`, canonical 288-row panel SHA-256 **`0d56025abdc242772bf3c5adbe8c88a84e5881b15be2700716a54df66c60b756`**). **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness`:**
- **Panel Summary & 3-Cohort Stationarity:** `R_2q(c)` mean **`16.124778` (`+4.0112 b`)** (`min = 12.9438`, `max = 19.3108`); floating 45R FIPS tail hits = **`503,840`** (`fl_p_mean = 2^-28.227319`); joint `P(F_30 | 45R) = 62,715/503,840 = 0.124474` (vs exact `0.125`); same-core product `prod_i = R_2q(c_i) * p_fl(c_i)` mean **`2^-24.216408`**, min **`2^-24.543657`**; Cohort 0/1/2 means `24.2281 / 24.2222 / 24.2223 b` (`sd_b = 0.1456 / 0.1600 / 0.1476 b`), one-way ANOVA `F(2, 285) = 0.0479`, 90% TOST **`0.042400 b < 0.080 b`**.
- **Exact LTV, Jensen Inequality, & Distribution-Free `99.0%` LCBs Under Declared `H6` (`EPS_CAP_TOTAL = 5e-5`):**
  - **Pooled `B_g = 1.0` Maurer-Pontil `EB99`:** **`p_eb99_bg1 = 0.530231 >> 0.39`**.
  - **Distribution-Free `n = 288` Order-Stat `99.0%` LCB:** **`p_os99_288 = 0.493873 >> 0.39`**.
  - **Stratified `96/96/96` Order-Stat `99.0%` LCB:** **`p_os99_strat = 0.476824 >> 0.39`**.
  - **Individual `96`-Core Cohort LCBs (`alpha = 0.01`):** `[`0.488074`, `0.478327`, `0.480537`]` (minimum `0.478327 > 0.39`).
- **Archival Provenance Replay & Two-Arm Reduced-Scale Core-Selection Observation (`verify_r45_v7_h6_panel.py`, `F-CRYPTO-04` — Enters No Bound):** Checks `288/288` canonical digests (`prov_ok = 288, panel_digest_ok = 1`), replays 6 archival cores (`live_biject_err = 0`), and runs 255 two-arm trials (`510` slots/arm: Arm A `4,080` draws, `arch_col = 0`; Arm R `4,024` draws, explicit `rt_no_core = 7`, `biject_err = 0`). `E8` observes `15/4080` (`0.00368`) vs `11/4024` (`0.00273`), diff `+0.00094` (99% CI **`[-0.00229, +0.00418]`**); `tail8` observes `4080/4080` (`1.00000`) vs `4024/4024` (`1.00000`), diff `+0.00000` (99% CI **`[+0.00000, +0.00000]`**). On the fixed submitted program, `H6` tolerates up to a **`0.4107 b`** (`24.8%` relative rate reduction) adverse transfer shift before `p_os99_strat < 0.39`. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Raw verbatim `288`-core `CHAMP #04` 45-round FIPS-180-4 receipt table (canonical SHA-256 `0d56025abdc242772bf3c5adbe8c88a84e5881b15be2700716a54df66c60b756`):
```json
{"core":0,"cohort":0,"sum_sg_64":3405112,"fl_r45":1778,"fl_f30":219,"R_core":17.87798219,"prod_i":5.78203114e-08,"g1_i":0.6537240784}
{"core":1,"cohort":0,"sum_sg_64":3529664,"fl_r45":1834,"fl_f30":236,"R_core":18.53192204,"prod_i":6.18229843e-08,"g1_i":0.6782353648}
{"core":2,"cohort":0,"sum_sg_64":2666268,"fl_r45":1755,"fl_f30":225,"R_core":13.99880292,"prod_i":4.46887482e-08,"g1_i":0.5594207543}
{"core":3,"cohort":0,"sum_sg_64":2661926,"fl_r45":1709,"fl_f30":202,"R_core":13.97600596,"prod_i":4.34465513e-08,"g1_i":0.5492674012}
{"core":4,"cohort":0,"sum_sg_64":3146262,"fl_r45":1705,"fl_f30":202,"R_core":16.51893271,"prod_i":5.12314369e-08,"g1_i":0.6092426867}
{"core":5,"cohort":0,"sum_sg_64":2774488,"fl_r45":1714,"fl_f30":214,"R_core":14.56699429,"prod_i":4.54162149e-08,"g1_i":0.5652603288}
{"core":6,"cohort":0,"sum_sg_64":3415808,"fl_r45":1627,"fl_f30":201,"R_core":17.93413978,"prod_i":5.30760106e-08,"g1_i":0.6222418499}
{"core":7,"cohort":0,"sum_sg_64":3136718,"fl_r45":1757,"fl_f30":233,"R_core":16.4688235,"prod_i":5.26337733e-08,"g1_i":0.6191652576}
{"core":8,"cohort":0,"sum_sg_64":3209234,"fl_r45":1703,"fl_f30":214,"R_core":16.84955687,"prod_i":5.21955287e-08,"g1_i":0.6160917238}
{"core":9,"cohort":0,"sum_sg_64":2867428,"fl_r45":1727,"fl_f30":212,"R_core":15.05496052,"prod_i":4.72935732e-08,"g1_i":0.5799752806}
{"core":10,"cohort":0,"sum_sg_64":2665774,"fl_r45":1750,"fl_f30":232,"R_core":13.99620926,"prod_i":4.45531736e-08,"g1_i":0.5583238199}
{"core":11,"cohort":0,"sum_sg_64":3096128,"fl_r45":1763,"fl_f30":222,"R_core":16.25571237,"prod_i":5.21300915e-08,"g1_i":0.615630671}
{"core":12,"cohort":0,"sum_sg_64":3166340,"fl_r45":1737,"fl_f30":212,"R_core":16.62434896,"prod_i":5.25260369e-08,"g1_i":0.6184119598}
{"core":13,"cohort":0,"sum_sg_64":2614944,"fl_r45":1711,"fl_f30":230,"R_core":13.72933468,"prod_i":4.2729683e-08,"g1_i":0.543301791}
{"core":14,"cohort":0,"sum_sg_64":2882328,"fl_r45":1743,"fl_f30":198,"R_core":15.13319052,"prod_i":4.79797583e-08,"g1_i":0.5852284843}
{"core":15,"cohort":0,"sum_sg_64":2687176,"fl_r45":1719,"fl_f30":219,"R_core":14.10857695,"prod_i":4.4115302e-08,"g1_i":0.5547623112}
{"core":16,"cohort":0,"sum_sg_64":3370088,"fl_r45":1764,"fl_f30":203,"R_core":17.69409442,"prod_i":5.67749931e-08,"g1_i":0.6470209278}
{"core":17,"cohort":0,"sum_sg_64":3468304,"fl_r45":1746,"fl_f30":222,"R_core":18.20976142,"prod_i":5.78333919e-08,"g1_i":0.6538071466}
{"core":18,"cohort":0,"sum_sg_64":3327664,"fl_r45":1777,"fl_f30":233,"R_core":17.47135417,"prod_i":5.64734298e-08,"g1_i":0.6450631323}
{"core":19,"cohort":0,"sum_sg_64":2901120,"fl_r45":1713,"fl_f30":214,"R_core":15.23185484,"prod_i":4.74613759e-08,"g1_i":0.5812660358}
{"core":20,"cohort":0,"sum_sg_64":3295162,"fl_r45":1641,"fl_f30":198,"R_core":17.30070775,"prod_i":5.16419485e-08,"g1_i":0.6121738279}
{"core":21,"cohort":0,"sum_sg_64":3385428,"fl_r45":1770,"fl_f30":223,"R_core":17.77463458,"prod_i":5.72274133e-08,"g1_i":0.6499378743}
{"core":22,"cohort":0,"sum_sg_64":3170935,"fl_r45":1776,"fl_f30":220,"R_core":16.64847425,"prod_i":5.37833153e-08,"g1_i":0.6271109028}
{"core":23,"cohort":0,"sum_sg_64":2643188,"fl_r45":1805,"fl_f30":224,"R_core":13.87762517,"prod_i":4.55640719e-08,"g1_i":0.5664377191}
{"core":24,"cohort":0,"sum_sg_64":2556793,"fl_r45":1726,"fl_f30":215,"R_core":13.42402239,"prod_i":4.21457346e-08,"g1_i":0.5383840036}
{"core":25,"cohort":0,"sum_sg_64":3413760,"fl_r45":1712,"fl_f30":207,"R_core":17.9233871,"prod_i":5.58153965e-08,"g1_i":0.6407532973}
{"core":26,"cohort":0,"sum_sg_64":3377096,"fl_r45":1748,"fl_f30":212,"R_core":17.73088878,"prod_i":5.63770183e-08,"g1_i":0.6444349263}
{"core":27,"cohort":0,"sum_sg_64":2870440,"fl_r45":1689,"fl_f30":205,"R_core":15.07077453,"prod_i":4.63015352e-08,"g1_i":0.5722627229}
{"core":28,"cohort":0,"sum_sg_64":3388120,"fl_r45":1719,"fl_f30":216,"R_core":17.78876848,"prod_i":5.56226824e-08,"g1_i":0.6394812238}
{"core":29,"cohort":0,"sum_sg_64":3198660,"fl_r45":1774,"fl_f30":233,"R_core":16.79403982,"prod_i":5.41924722e-08,"g1_i":0.6298988152}
{"core":30,"cohort":0,"sum_sg_64":2663198,"fl_r45":1750,"fl_f30":197,"R_core":13.98268439,"prod_i":4.45101208e-08,"g1_i":0.5579749088}
{"core":31,"cohort":0,"sum_sg_64":3379344,"fl_r45":1713,"fl_f30":192,"R_core":17.74269153,"prod_i":5.52849644e-08,"g1_i":0.6372411309}
{"core":32,"cohort":0,"sum_sg_64":3318664,"fl_r45":1765,"fl_f30":200,"R_core":17.42410114,"prod_i":5.59403607e-08,"g1_i":0.6415757653}
{"core":33,"cohort":0,"sum_sg_64":3118480,"fl_r45":1732,"fl_f30":205,"R_core":16.37306788,"prod_i":5.15831808e-08,"g1_i":0.6117555667}
{"core":34,"cohort":0,"sum_sg_64":3294720,"fl_r45":1809,"fl_f30":231,"R_core":17.2983871,"prod_i":5.69212393e-08,"g1_i":0.6479664884}
{"core":35,"cohort":0,"sum_sg_64":3334798,"fl_r45":1727,"fl_f30":178,"R_core":17.50881006,"prod_i":5.50020831e-08,"g1_i":0.635354063}
{"core":36,"cohort":0,"sum_sg_64":3294184,"fl_r45":1751,"fl_f30":232,"R_core":17.29557292,"prod_i":5.50872722e-08,"g1_i":0.6359233801}
{"core":37,"cohort":0,"sum_sg_64":3180470,"fl_r45":1742,"fl_f30":217,"R_core":16.69853621,"prod_i":5.291231e-08,"g1_i":0.6211059123}
{"core":38,"cohort":0,"sum_sg_64":2598520,"fl_r45":1700,"fl_f30":224,"R_core":13.64310316,"prod_i":4.21883221e-08,"g1_i":0.5387444424}
{"core":39,"cohort":0,"sum_sg_64":3190415,"fl_r45":1821,"fl_f30":225,"R_core":16.7507508,"prod_i":5.5484847e-08,"g1_i":0.6385686333}
{"core":40,"cohort":0,"sum_sg_64":2676650,"fl_r45":1727,"fl_f30":220,"R_core":14.05331191,"prod_i":4.41469996e-08,"g1_i":0.5550210903}
{"core":41,"cohort":0,"sum_sg_64":2692556,"fl_r45":1768,"fl_f30":241,"R_core":14.13682376,"prod_i":4.54636473e-08,"g1_i":0.565638382}
{"core":42,"cohort":0,"sum_sg_64":2848064,"fl_r45":1737,"fl_f30":214,"R_core":14.95329301,"prod_i":4.72461942e-08,"g1_i":0.5796101173}
{"core":43,"cohort":0,"sum_sg_64":3158959,"fl_r45":1761,"fl_f30":225,"R_core":16.58559623,"prod_i":5.31276509e-08,"g1_i":0.6225994805}
{"core":44,"cohort":0,"sum_sg_64":2848384,"fl_r45":1711,"fl_f30":202,"R_core":14.95497312,"prod_i":4.65442263e-08,"g1_i":0.5741625007}
{"core":45,"cohort":0,"sum_sg_64":3151087,"fl_r45":1781,"fl_f30":244,"R_core":16.54426558,"prod_i":5.35971358e-08,"g1_i":0.6258353705}
{"core":46,"cohort":0,"sum_sg_64":3211452,"fl_r45":1658,"fl_f30":211,"R_core":16.86120212,"prod_i":5.0851437e-08,"g1_i":0.6065096645}
{"core":47,"cohort":0,"sum_sg_64":3635168,"fl_r45":1740,"fl_f30":227,"R_core":19.08585349,"prod_i":6.04075196e-08,"g1_i":0.6697723464}
{"core":48,"cohort":0,"sum_sg_64":2720640,"fl_r45":1779,"fl_f30":240,"R_core":14.28427419,"prod_i":4.62236563e-08,"g1_i":0.5716512947}
{"core":49,"cohort":0,"sum_sg_64":2818752,"fl_r45":1742,"fl_f30":220,"R_core":14.79939516,"prod_i":4.68945407e-08,"g1_i":0.57688988}
{"core":50,"cohort":0,"sum_sg_64":2709408,"fl_r45":1702,"fl_f30":191,"R_core":14.22530242,"prod_i":4.40403978e-08,"g1_i":0.5541501934}
{"core":51,"cohort":0,"sum_sg_64":2814696,"fl_r45":1739,"fl_f30":222,"R_core":14.7780998,"prod_i":4.67464189e-08,"g1_i":0.5757388129}
{"core":52,"cohort":0,"sum_sg_64":2709648,"fl_r45":1780,"fl_f30":235,"R_core":14.2265625,"prod_i":4.60627803e-08,"g1_i":0.5703854865}
{"core":53,"cohort":0,"sum_sg_64":2714920,"fl_r45":1738,"fl_f30":222,"R_core":14.25424227,"prod_i":4.50634126e-08,"g1_i":0.5624380181}
{"core":54,"cohort":0,"sum_sg_64":3497420,"fl_r45":1795,"fl_f30":234,"R_core":18.36263021,"prod_i":5.99555664e-08,"g1_i":0.6670235264}
{"core":55,"cohort":0,"sum_sg_64":3152434,"fl_r45":1694,"fl_f30":236,"R_core":16.55133779,"prod_i":5.10007634e-08,"g1_i":0.6075859177}
{"core":56,"cohort":0,"sum_sg_64":2724352,"fl_r45":1838,"fl_f30":224,"R_core":14.30376344,"prod_i":4.78218084e-08,"g1_i":0.5840251239}
{"core":57,"cohort":0,"sum_sg_64":2784430,"fl_r45":1807,"fl_f30":230,"R_core":14.61919313,"prod_i":4.80520284e-08,"g1_i":0.5857779212}
{"core":58,"cohort":0,"sum_sg_64":2613920,"fl_r45":1840,"fl_f30":217,"R_core":13.72395833,"prod_i":4.5933272e-08,"g1_i":0.5693637698}
{"core":59,"cohort":0,"sum_sg_64":2793784,"fl_r45":1756,"fl_f30":236,"R_core":14.66830477,"prod_i":4.68526981e-08,"g1_i":0.5765650348}
{"core":60,"cohort":0,"sum_sg_64":3267860,"fl_r45":1723,"fl_f30":204,"R_core":17.15736307,"prod_i":5.37732132e-08,"g1_i":0.627041804}
{"core":61,"cohort":0,"sum_sg_64":2856320,"fl_r45":1714,"fl_f30":217,"R_core":14.99663978,"prod_i":4.67557413e-08,"g1_i":0.5758113503}
{"core":62,"cohort":0,"sum_sg_64":2806106,"fl_r45":1720,"fl_f30":238,"R_core":14.73299941,"prod_i":4.60945721e-08,"g1_i":0.5706359278}
{"core":63,"cohort":0,"sum_sg_64":2784876,"fl_r45":1751,"fl_f30":227,"R_core":14.62153478,"prod_i":4.65703259e-08,"g1_i":0.5743663042}
{"core":64,"cohort":0,"sum_sg_64":2854456,"fl_r45":1747,"fl_f30":217,"R_core":14.98685316,"prod_i":4.76248396e-08,"g1_i":0.5825196008}
{"core":65,"cohort":0,"sum_sg_64":3143618,"fl_r45":1686,"fl_f30":196,"R_core":16.50505082,"prod_i":5.06179562e-08,"g1_i":0.6048209601}
{"core":66,"cohort":0,"sum_sg_64":3609928,"fl_r45":1762,"fl_f30":218,"R_core":18.95333501,"prod_i":6.07465632e-08,"g1_i":0.6718195336}
{"core":67,"cohort":0,"sum_sg_64":3475448,"fl_r45":1753,"fl_f30":215,"R_core":18.24726983,"prod_i":5.81848581e-08,"g1_i":0.656031689}
{"core":68,"cohort":0,"sum_sg_64":3235642,"fl_r45":1728,"fl_f30":206,"R_core":16.98820775,"prod_i":5.33975671e-08,"g1_i":0.6244632625}
{"core":69,"cohort":0,"sum_sg_64":2947168,"fl_r45":1817,"fl_f30":203,"R_core":15.47362231,"prod_i":5.11419271e-08,"g1_i":0.6086006314}
{"core":70,"cohort":0,"sum_sg_64":3192498,"fl_r45":1837,"fl_f30":240,"R_core":16.76168725,"prod_i":5.60089019e-08,"g1_i":0.6420260785}
{"core":71,"cohort":0,"sum_sg_64":2877422,"fl_r45":1800,"fl_f30":221,"R_core":15.10743238,"prod_i":4.94644669e-08,"g1_i":0.5963711319}
{"core":72,"cohort":0,"sum_sg_64":2926494,"fl_r45":1707,"fl_f30":214,"R_core":15.36507686,"prod_i":4.77087928e-08,"g1_i":0.5831619586}
{"core":73,"cohort":0,"sum_sg_64":3344616,"fl_r45":1738,"fl_f30":219,"R_core":17.56035786,"prod_i":5.55153783e-08,"g1_i":0.6387709761}
{"core":74,"cohort":0,"sum_sg_64":2571672,"fl_r45":1717,"fl_f30":223,"R_core":13.50214214,"prod_i":4.21699552e-08,"g1_i":0.5385890288}
{"core":75,"cohort":0,"sum_sg_64":3146249,"fl_r45":1764,"fl_f30":189,"R_core":16.51886446,"prod_i":5.30040359e-08,"g1_i":0.6217428289}
{"core":76,"cohort":0,"sum_sg_64":2694544,"fl_r45":1803,"fl_f30":238,"R_core":14.14726142,"prod_i":4.63978947e-08,"g1_i":0.573018034}
{"core":77,"cohort":0,"sum_sg_64":3060680,"fl_r45":1782,"fl_f30":206,"R_core":16.06959845,"prod_i":5.2088625e-08,"g1_i":0.6153382224}
{"core":78,"cohort":0,"sum_sg_64":2773914,"fl_r45":1716,"fl_f30":208,"R_core":14.56398059,"prod_i":4.54598025e-08,"g1_i":0.5656077498}
{"core":79,"cohort":0,"sum_sg_64":3143180,"fl_r45":1809,"fl_f30":236,"R_core":16.50275118,"prod_i":5.43031581e-08,"g1_i":0.6306494183}
{"core":80,"cohort":0,"sum_sg_64":3181288,"fl_r45":1674,"fl_f30":222,"R_core":16.70283098,"prod_i":5.08599243e-08,"g1_i":0.6065709149}
{"core":81,"cohort":0,"sum_sg_64":3315307,"fl_r45":1673,"fl_f30":200,"R_core":17.40647576,"prod_i":5.29708522e-08,"g1_i":0.6215125349}
{"core":82,"cohort":0,"sum_sg_64":3467136,"fl_r45":1747,"fl_f30":211,"R_core":18.20362903,"prod_i":5.78470279e-08,"g1_i":0.6538937209}
{"core":83,"cohort":0,"sum_sg_64":3346032,"fl_r45":1711,"fl_f30":229,"R_core":17.56779234,"prod_i":5.46760797e-08,"g1_i":0.6331671535}
{"core":84,"cohort":0,"sum_sg_64":2774606,"fl_r45":1795,"fl_f30":204,"R_core":14.56761383,"prod_i":4.75645117e-08,"g1_i":0.5820573973}
{"core":85,"cohort":0,"sum_sg_64":2821396,"fl_r45":1721,"fl_f30":192,"R_core":14.81327705,"prod_i":4.63726788e-08,"g1_i":0.5728205093}
{"core":86,"cohort":0,"sum_sg_64":3276100,"fl_r45":1682,"fl_f30":222,"R_core":17.20062584,"prod_i":5.26260058e-08,"g1_i":0.6191109966}
{"core":87,"cohort":0,"sum_sg_64":3637824,"fl_r45":1786,"fl_f30":210,"R_core":19.09979839,"prod_i":6.20498029e-08,"g1_i":0.6795711981}
{"core":88,"cohort":0,"sum_sg_64":3494896,"fl_r45":1774,"fl_f30":237,"R_core":18.34937836,"prod_i":5.92113742e-08,"g1_i":0.6624473344}
{"core":89,"cohort":0,"sum_sg_64":3339784,"fl_r45":1771,"fl_f30":209,"R_core":17.53498824,"prod_i":5.64877413e-08,"g1_i":0.6451562896}
{"core":90,"cohort":0,"sum_sg_64":3430582,"fl_r45":1715,"fl_f30":208,"R_core":18.01170825,"prod_i":5.61887276e-08,"g1_i":0.6432048377}
{"core":91,"cohort":0,"sum_sg_64":2888764,"fl_r45":1731,"fl_f30":207,"R_core":15.16698169,"prod_i":4.77558302e-08,"g1_i":0.5835214278}
{"core":92,"cohort":0,"sum_sg_64":3321552,"fl_r45":1791,"fl_f30":223,"R_core":17.43926411,"prod_i":5.68138094e-08,"g1_i":0.6472721432}
{"core":93,"cohort":0,"sum_sg_64":3238156,"fl_r45":1828,"fl_f30":193,"R_core":17.00140709,"prod_i":5.65315934e-08,"g1_i":0.645441583}
{"core":94,"cohort":0,"sum_sg_64":3342587,"fl_r45":1715,"fl_f30":207,"R_core":17.54970493,"prod_i":5.47474773e-08,"g1_i":0.6336472249}
{"core":95,"cohort":0,"sum_sg_64":2807056,"fl_r45":1801,"fl_f30":226,"R_core":14.73798723,"prod_i":4.82816449e-08,"g1_i":0.5875187672}
{"core":96,"cohort":1,"sum_sg_64":3375856,"fl_r45":1754,"fl_f30":222,"R_core":17.72437836,"prod_i":5.65497606e-08,"g1_i":0.6455597075}
{"core":97,"cohort":1,"sum_sg_64":2813770,"fl_r45":1739,"fl_f30":203,"R_core":14.77323799,"prod_i":4.67310399e-08,"g1_i":0.5756191222}
{"core":98,"cohort":1,"sum_sg_64":3032992,"fl_r45":1708,"fl_f30":203,"R_core":15.92422715,"prod_i":4.94739288e-08,"g1_i":0.5964411738}
{"core":99,"cohort":1,"sum_sg_64":2854514,"fl_r45":1770,"fl_f30":205,"R_core":14.98715768,"prod_i":4.82528214e-08,"g1_i":0.5873006426}
{"core":100,"cohort":1,"sum_sg_64":3142164,"fl_r45":1754,"fl_f30":221,"R_core":16.49741683,"prod_i":5.26351307e-08,"g1_i":0.619174739}
{"core":101,"cohort":1,"sum_sg_64":2880894,"fl_r45":1660,"fl_f30":195,"R_core":15.12566154,"prod_i":4.5672274e-08,"g1_i":0.5672973152}
{"core":102,"cohort":1,"sum_sg_64":3233388,"fl_r45":1692,"fl_f30":235,"R_core":16.97637349,"prod_i":5.22486952e-08,"g1_i":0.6164659136}
{"core":103,"cohort":1,"sum_sg_64":2752340,"fl_r45":1819,"fl_f30":237,"R_core":14.45070985,"prod_i":4.78136666e-08,"g1_i":0.5839630002}
{"core":104,"cohort":1,"sum_sg_64":3330092,"fl_r45":1685,"fl_f30":211,"R_core":17.48410198,"prod_i":5.35887227e-08,"g1_i":0.6257776285}
{"core":105,"cohort":1,"sum_sg_64":3192412,"fl_r45":1769,"fl_f30":220,"R_core":16.76123572,"prod_i":5.39341745e-08,"g1_i":0.6281412626}
{"core":106,"cohort":1,"sum_sg_64":3177814,"fl_r45":1790,"fl_f30":245,"R_core":16.68459131,"prod_i":5.43248797e-08,"g1_i":0.6307965418}
{"core":107,"cohort":1,"sum_sg_64":3676994,"fl_r45":1673,"fl_f30":226,"R_core":19.30545405,"prod_i":5.87497645e-08,"g1_i":0.6595772518}
{"core":108,"cohort":1,"sum_sg_64":3339664,"fl_r45":1792,"fl_f30":216,"R_core":17.5343582,"prod_i":5.71555027e-08,"g1_i":0.6494758519}
{"core":109,"cohort":1,"sum_sg_64":2623364,"fl_r45":1695,"fl_f30":197,"R_core":13.77354251,"prod_i":4.24664077e-08,"g1_i":0.541091108}
{"core":110,"cohort":1,"sum_sg_64":3382176,"fl_r45":1816,"fl_f30":203,"R_core":17.75756048,"prod_i":5.86582789e-08,"g1_i":0.6590055437}
{"core":111,"cohort":1,"sum_sg_64":2816238,"fl_r45":1735,"fl_f30":242,"R_core":14.78619582,"prod_i":4.66644446e-08,"g1_i":0.5751004387}
{"core":112,"cohort":1,"sum_sg_64":2854027,"fl_r45":1869,"fl_f30":226,"R_core":14.98460076,"prod_i":5.09430153e-08,"g1_i":0.6071700542}
{"core":113,"cohort":1,"sum_sg_64":3374128,"fl_r45":1789,"fl_f30":227,"R_core":17.71530578,"prod_i":5.76486528e-08,"g1_i":0.6526321107}
{"core":114,"cohort":1,"sum_sg_64":2679014,"fl_r45":1759,"fl_f30":214,"R_core":14.06572371,"prod_i":4.50047228e-08,"g1_i":0.5619667432}
{"core":115,"cohort":1,"sum_sg_64":2888016,"fl_r45":1759,"fl_f30":200,"R_core":15.16305444,"prod_i":4.85157448e-08,"g1_i":0.589286072}
{"core":116,"cohort":1,"sum_sg_64":2755947,"fl_r45":1779,"fl_f30":225,"R_core":14.46964781,"prod_i":4.6823522e-08,"g1_i":0.5763383782}
{"core":117,"cohort":1,"sum_sg_64":2718296,"fl_r45":1728,"fl_f30":219,"R_core":14.27196741,"prod_i":4.48598433e-08,"g1_i":0.5608011978}
{"core":118,"cohort":1,"sum_sg_64":2937648,"fl_r45":1743,"fl_f30":217,"R_core":15.42363911,"prod_i":4.89006251e-08,"g1_i":0.5921752304}
{"core":119,"cohort":1,"sum_sg_64":3156526,"fl_r45":1810,"fl_f30":242,"R_core":16.57282216,"prod_i":5.45638761e-08,"g1_i":0.6324114348}
{"core":120,"cohort":1,"sum_sg_64":2637224,"fl_r45":1709,"fl_f30":203,"R_core":13.84631216,"prod_i":4.30433783e-08,"g1_i":0.5459219449}
{"core":121,"cohort":1,"sum_sg_64":2648764,"fl_r45":1781,"fl_f30":215,"R_core":13.90690104,"prod_i":4.50530765e-08,"g1_i":0.562355057}
{"core":122,"cohort":1,"sum_sg_64":3678008,"fl_r45":1743,"fl_f30":201,"R_core":19.31077789,"prod_i":6.12247929e-08,"g1_i":0.6746855861}
{"core":123,"cohort":1,"sum_sg_64":2840140,"fl_r45":1753,"fl_f30":230,"R_core":14.91168935,"prod_i":4.75487312e-08,"g1_i":0.5819364108}
{"core":124,"cohort":1,"sum_sg_64":2676192,"fl_r45":1661,"fl_f30":204,"R_core":14.05090726,"prod_i":4.24525878e-08,"g1_i":0.5409747689}
{"core":125,"cohort":1,"sum_sg_64":3520604,"fl_r45":1738,"fl_f30":216,"R_core":18.484354,"prod_i":5.8436503e-08,"g1_i":0.6576156441}
{"core":126,"cohort":1,"sum_sg_64":3375694,"fl_r45":1766,"fl_f30":226,"R_core":17.72352781,"prod_i":5.69339138e-08,"g1_i":0.6480483162}
{"core":127,"cohort":1,"sum_sg_64":2710328,"fl_r45":1781,"fl_f30":195,"R_core":14.23013273,"prod_i":4.61002244e-08,"g1_i":0.5706804389}
{"core":128,"cohort":1,"sum_sg_64":2802412,"fl_r45":1718,"fl_f30":214,"R_core":14.71360467,"prod_i":4.59803647e-08,"g1_i":0.5697355745}
{"core":129,"cohort":1,"sum_sg_64":2468668,"fl_r45":1737,"fl_f30":206,"R_core":12.96133653,"prod_i":4.09524392e-08,"g1_i":0.5281692388}
{"core":130,"cohort":1,"sum_sg_64":3556752,"fl_r45":1725,"fl_f30":216,"R_core":18.67414315,"prod_i":5.85949182e-08,"g1_i":0.6586090303}
{"core":131,"cohort":1,"sum_sg_64":3224520,"fl_r45":1858,"fl_f30":228,"R_core":16.92981351,"prod_i":5.72173913e-08,"g1_i":0.6498735194}
{"core":132,"cohort":1,"sum_sg_64":3346340,"fl_r45":1768,"fl_f30":220,"R_core":17.56940944,"prod_i":5.65027511e-08,"g1_i":0.6452539661}
{"core":133,"cohort":1,"sum_sg_64":3391204,"fl_r45":1742,"fl_f30":213,"R_core":17.80496052,"prod_i":5.64182141e-08,"g1_i":0.6447034894}
{"core":134,"cohort":1,"sum_sg_64":3356572,"fl_r45":1754,"fl_f30":222,"R_core":17.62313088,"prod_i":5.62267297e-08,"g1_i":0.6434534452}
{"core":135,"cohort":1,"sum_sg_64":3621708,"fl_r45":1757,"fl_f30":213,"R_core":19.01518397,"prod_i":6.07718507e-08,"g1_i":0.671971713}
{"core":136,"cohort":1,"sum_sg_64":2789304,"fl_r45":1736,"fl_f30":219,"R_core":14.64478327,"prod_i":4.62447929e-08,"g1_i":0.5718173246}
{"core":137,"cohort":1,"sum_sg_64":3237757,"fl_r45":1735,"fl_f30":238,"R_core":16.99931221,"prod_i":5.36489218e-08,"g1_i":0.6261905986}
{"core":138,"cohort":1,"sum_sg_64":2674756,"fl_r45":1752,"fl_f30":217,"R_core":14.04336778,"prod_i":4.47543795e-08,"g1_i":0.5599507986}
{"core":139,"cohort":1,"sum_sg_64":3141062,"fl_r45":1792,"fl_f30":231,"R_core":16.49163096,"prod_i":5.37565987e-08,"g1_i":0.6269281329}
{"core":140,"cohort":1,"sum_sg_64":3038048,"fl_r45":1739,"fl_f30":204,"R_core":15.95077285,"prod_i":5.04558447e-08,"g1_i":0.6036441902}
{"core":141,"cohort":1,"sum_sg_64":2691800,"fl_r45":1716,"fl_f30":225,"R_core":14.1328545,"prod_i":4.41140916e-08,"g1_i":0.5547524261}
{"core":142,"cohort":1,"sum_sg_64":2799496,"fl_r45":1749,"fl_f30":221,"R_core":14.69829469,"prod_i":4.6761338e-08,"g1_i":0.5758548922}
{"core":143,"cohort":1,"sum_sg_64":2715462,"fl_r45":1765,"fl_f30":239,"R_core":14.25708795,"prod_i":4.57726132e-08,"g1_i":0.5680929229}
{"core":144,"cohort":1,"sum_sg_64":2690232,"fl_r45":1774,"fl_f30":209,"R_core":14.12462198,"prod_i":4.55785619e-08,"g1_i":0.5665529317}
{"core":145,"cohort":1,"sum_sg_64":2623778,"fl_r45":1751,"fl_f30":216,"R_core":13.77571615,"prod_i":4.38763508e-08,"g1_i":0.5528066603}
{"core":146,"cohort":1,"sum_sg_64":2678392,"fl_r45":1788,"fl_f30":216,"R_core":14.062458,"prod_i":4.57360782e-08,"g1_i":0.5678033997}
{"core":147,"cohort":1,"sum_sg_64":3633952,"fl_r45":1662,"fl_f30":193,"R_core":19.07946909,"prod_i":5.76802952e-08,"g1_i":0.6528336552}
{"core":148,"cohort":1,"sum_sg_64":3644904,"fl_r45":1659,"fl_f30":211,"R_core":19.13697077,"prod_i":5.77497021e-08,"g1_i":0.6532753297}
{"core":149,"cohort":1,"sum_sg_64":3360756,"fl_r45":1740,"fl_f30":216,"R_core":17.64509829,"prod_i":5.58474694e-08,"g1_i":0.6409645696}
{"core":150,"cohort":1,"sum_sg_64":2729162,"fl_r45":1776,"fl_f30":218,"R_core":14.32901756,"prod_i":4.6290252e-08,"g1_i":0.5721741925}
{"core":151,"cohort":1,"sum_sg_64":3405904,"fl_r45":1763,"fl_f30":210,"R_core":17.88214046,"prod_i":5.73458485e-08,"g1_i":0.6506974873}
{"core":152,"cohort":1,"sum_sg_64":2879348,"fl_r45":1666,"fl_f30":202,"R_core":15.11754452,"prod_i":4.58127564e-08,"g1_i":0.5684108154}
{"core":153,"cohort":1,"sum_sg_64":2680648,"fl_r45":1856,"fl_f30":255,"R_core":14.07430276,"prod_i":4.75154701e-08,"g1_i":0.5816812874}
{"core":154,"cohort":1,"sum_sg_64":3332136,"fl_r45":1717,"fl_f30":219,"R_core":17.49483367,"prod_i":5.46399486e-08,"g1_i":0.6329239715}
{"core":155,"cohort":1,"sum_sg_64":2638352,"fl_r45":1826,"fl_f30":220,"R_core":13.85223454,"prod_i":4.60098459e-08,"g1_i":0.5699681699}
{"core":156,"cohort":1,"sum_sg_64":3319368,"fl_r45":1685,"fl_f30":193,"R_core":17.42779738,"prod_i":5.34161492e-08,"g1_i":0.6245912332}
{"core":157,"cohort":1,"sum_sg_64":3402310,"fl_r45":1759,"fl_f30":213,"R_core":17.86327075,"prod_i":5.71553633e-08,"g1_i":0.6494749555}
{"core":158,"cohort":1,"sum_sg_64":3213988,"fl_r45":1766,"fl_f30":253,"R_core":16.87451697,"prod_i":5.42066063e-08,"g1_i":0.6299947491}
{"core":159,"cohort":1,"sum_sg_64":2670909,"fl_r45":1757,"fl_f30":219,"R_core":14.02316973,"prod_i":4.4817551e-08,"g1_i":0.5604603743}
{"core":160,"cohort":1,"sum_sg_64":3056872,"fl_r45":1750,"fl_f30":233,"R_core":16.04960517,"prod_i":5.10896081e-08,"g1_i":0.6082248578}
{"core":161,"cohort":1,"sum_sg_64":3321252,"fl_r45":1834,"fl_f30":258,"R_core":17.43768901,"prod_i":5.81725938e-08,"g1_i":0.6559543057}
{"core":162,"cohort":1,"sum_sg_64":3576942,"fl_r45":1805,"fl_f30":234,"R_core":18.78014743,"prod_i":6.1660405e-08,"g1_i":0.67727444}
{"core":163,"cohort":1,"sum_sg_64":2774848,"fl_r45":1771,"fl_f30":229,"R_core":14.56888441,"prod_i":4.69326447e-08,"g1_i":0.5771854844}
{"core":164,"cohort":1,"sum_sg_64":3393432,"fl_r45":1692,"fl_f30":191,"R_core":17.81665827,"prod_i":5.48348649e-08,"g1_i":0.6342339564}
{"core":165,"cohort":1,"sum_sg_64":3399846,"fl_r45":1765,"fl_f30":215,"R_core":17.85033392,"prod_i":5.7308788e-08,"g1_i":0.6504599677}
{"core":166,"cohort":1,"sum_sg_64":2616475,"fl_r45":1746,"fl_f30":215,"R_core":13.73737294,"prod_i":4.36292851e-08,"g1_i":0.5507755646}
{"core":167,"cohort":1,"sum_sg_64":3186044,"fl_r45":1778,"fl_f30":265,"R_core":16.72780158,"prod_i":5.41004396e-08,"g1_i":0.6292735464}
{"core":168,"cohort":1,"sum_sg_64":2816784,"fl_r45":1783,"fl_f30":224,"R_core":14.7890625,"prod_i":4.79647468e-08,"g1_i":0.5851142674}
{"core":169,"cohort":1,"sum_sg_64":3312388,"fl_r45":1725,"fl_f30":213,"R_core":17.39115003,"prod_i":5.45691979e-08,"g1_i":0.6324473137}
{"core":170,"cohort":1,"sum_sg_64":3184290,"fl_r45":1734,"fl_f30":191,"R_core":16.71859249,"prod_i":5.27325744e-08,"g1_i":0.6198547716}
{"core":171,"cohort":1,"sum_sg_64":3498292,"fl_r45":1788,"fl_f30":226,"R_core":18.3672085,"prod_i":5.97366467e-08,"g1_i":0.6656838221}
{"core":172,"cohort":1,"sum_sg_64":3169776,"fl_r45":1688,"fl_f30":210,"R_core":16.64238911,"prod_i":5.10996921e-08,"g1_i":0.608297313}
{"core":173,"cohort":1,"sum_sg_64":3632992,"fl_r45":1700,"fl_f30":231,"R_core":19.07442876,"prod_i":5.89835125e-08,"g1_i":0.6610336289}
{"core":174,"cohort":1,"sum_sg_64":2611146,"fl_r45":1671,"fl_f30":196,"R_core":13.7093939,"prod_i":4.16701318e-08,"g1_i":0.534339557}
{"core":175,"cohort":1,"sum_sg_64":2699048,"fl_r45":1750,"fl_f30":225,"R_core":14.17090894,"prod_i":4.51092831e-08,"g1_i":0.5628060018}
{"core":176,"cohort":1,"sum_sg_64":3374000,"fl_r45":1798,"fl_f30":225,"R_core":17.71463374,"prod_i":5.79364704e-08,"g1_i":0.6544610505}
{"core":177,"cohort":1,"sum_sg_64":3402224,"fl_r45":1740,"fl_f30":218,"R_core":17.86281922,"prod_i":5.65365653e-08,"g1_i":0.6454739142}
{"core":178,"cohort":1,"sum_sg_64":3394352,"fl_r45":1783,"fl_f30":212,"R_core":17.82148858,"prod_i":5.77996873e-08,"g1_i":0.6535930646}
{"core":179,"cohort":1,"sum_sg_64":2717496,"fl_r45":1717,"fl_f30":201,"R_core":14.26776714,"prod_i":4.45611589e-08,"g1_i":0.5583885048}
{"core":180,"cohort":1,"sum_sg_64":2904626,"fl_r45":1811,"fl_f30":219,"R_core":15.25026252,"prod_i":5.02372594e-08,"g1_i":0.6020519252}
{"core":181,"cohort":1,"sum_sg_64":3266164,"fl_r45":1734,"fl_f30":223,"R_core":17.1484585,"prod_i":5.40884267e-08,"g1_i":0.6291918529}
{"core":182,"cohort":1,"sum_sg_64":3579072,"fl_r45":1756,"fl_f30":203,"R_core":18.79133065,"prod_i":6.00222422e-08,"g1_i":0.6674304887}
{"core":183,"cohort":1,"sum_sg_64":3396480,"fl_r45":1734,"fl_f30":229,"R_core":17.83266129,"prod_i":5.62464896e-08,"g1_i":0.6435826445}
{"core":184,"cohort":1,"sum_sg_64":2845168,"fl_r45":1681,"fl_f30":197,"R_core":14.93808804,"prod_i":4.56765083e-08,"g1_i":0.5673309194}
{"core":185,"cohort":1,"sum_sg_64":3522192,"fl_r45":1700,"fl_f30":226,"R_core":18.49269153,"prod_i":5.71846169e-08,"g1_i":0.6496629827}
{"core":186,"cohort":1,"sum_sg_64":2809027,"fl_r45":1789,"fl_f30":214,"R_core":14.74833564,"prod_i":4.79936215e-08,"g1_i":0.5853339365}
{"core":187,"cohort":1,"sum_sg_64":3175614,"fl_r45":1737,"fl_f30":211,"R_core":16.67304057,"prod_i":5.26798821e-08,"g1_i":0.6194871976}
{"core":188,"cohort":1,"sum_sg_64":2506790,"fl_r45":1708,"fl_f30":200,"R_core":13.16148984,"prod_i":4.08905628e-08,"g1_i":0.5276334473}
{"core":189,"cohort":1,"sum_sg_64":3266307,"fl_r45":1718,"fl_f30":190,"R_core":17.1492093,"prod_i":5.35916871e-08,"g1_i":0.6257979756}
{"core":190,"cohort":1,"sum_sg_64":3204192,"fl_r45":1770,"fl_f30":227,"R_core":16.82308468,"prod_i":5.41637926e-08,"g1_i":0.6297040795}
{"core":191,"cohort":1,"sum_sg_64":3032656,"fl_r45":1757,"fl_f30":228,"R_core":15.92246304,"prod_i":5.08876247e-08,"g1_i":0.6067707545}
{"core":192,"cohort":2,"sum_sg_64":3352324,"fl_r45":1764,"fl_f30":215,"R_core":17.60082745,"prod_i":5.64757277e-08,"g1_i":0.6450780915}
{"core":193,"cohort":2,"sum_sg_64":3184772,"fl_r45":1801,"fl_f30":218,"R_core":16.72112315,"prod_i":5.4778398e-08,"g1_i":0.6338549381}
{"core":194,"cohort":2,"sum_sg_64":2878820,"fl_r45":1803,"fl_f30":221,"R_core":15.11477235,"prod_i":4.95709802e-08,"g1_i":0.5971589024}
{"core":195,"cohort":2,"sum_sg_64":2814840,"fl_r45":1745,"fl_f30":231,"R_core":14.77885585,"prod_i":4.69101059e-08,"g1_i":0.5770106574}
{"core":196,"cohort":2,"sum_sg_64":3521136,"fl_r45":1794,"fl_f30":223,"R_core":18.48714718,"prod_i":6.03284971e-08,"g1_i":0.669293367}
{"core":197,"cohort":2,"sum_sg_64":2879132,"fl_r45":1762,"fl_f30":218,"R_core":15.11641045,"prod_i":4.84489923e-08,"g1_i":0.5887829068}
{"core":198,"cohort":2,"sum_sg_64":2856958,"fl_r45":1768,"fl_f30":230,"R_core":14.9999895,"prod_i":4.82395652e-08,"g1_i":0.5872002868}
{"core":199,"cohort":2,"sum_sg_64":3489688,"fl_r45":1730,"fl_f30":209,"R_core":18.32203461,"prod_i":5.76567252e-08,"g1_i":0.6526835384}
{"core":200,"cohort":2,"sum_sg_64":3404032,"fl_r45":1707,"fl_f30":206,"R_core":17.87231183,"prod_i":5.54937947e-08,"g1_i":0.6386279453}
{"core":201,"cohort":2,"sum_sg_64":2662478,"fl_r45":1735,"fl_f30":196,"R_core":13.97890415,"prod_i":4.41166752e-08,"g1_i":0.5547735252}
{"core":202,"cohort":2,"sum_sg_64":3250512,"fl_r45":1744,"fl_f30":207,"R_core":17.06628024,"prod_i":5.41396598e-08,"g1_i":0.6295401374}
{"core":203,"cohort":2,"sum_sg_64":3194608,"fl_r45":1735,"fl_f30":206,"R_core":16.77276546,"prod_i":5.29339524e-08,"g1_i":0.6212562867}
{"core":204,"cohort":2,"sum_sg_64":3578056,"fl_r45":1767,"fl_f30":196,"R_core":18.7859963,"prod_i":6.03810903e-08,"g1_i":0.6696122281}
{"core":205,"cohort":2,"sum_sg_64":3176378,"fl_r45":1829,"fl_f30":246,"R_core":16.67705183,"prod_i":5.54834111e-08,"g1_i":0.6385591141}
{"core":206,"cohort":2,"sum_sg_64":2632940,"fl_r45":1711,"fl_f30":209,"R_core":13.82381972,"prod_i":4.30237479e-08,"g1_i":0.5457584228}
{"core":207,"cohort":2,"sum_sg_64":3054124,"fl_r45":1745,"fl_f30":223,"R_core":16.03517725,"prod_i":5.08978415e-08,"g1_i":0.606844436}
{"core":208,"cohort":2,"sum_sg_64":2679262,"fl_r45":1745,"fl_f30":223,"R_core":14.06702579,"prod_i":4.46506601e-08,"g1_i":0.5591128593}
{"core":209,"cohort":2,"sum_sg_64":3218752,"fl_r45":1794,"fl_f30":199,"R_core":16.89952957,"prod_i":5.5147677e-08,"g1_i":0.6363265254}
{"core":210,"cohort":2,"sum_sg_64":2799134,"fl_r45":1733,"fl_f30":217,"R_core":14.69639407,"prod_i":4.63275699e-08,"g1_i":0.572466927}
{"core":211,"cohort":2,"sum_sg_64":2874552,"fl_r45":1722,"fl_f30":201,"R_core":15.09236391,"prod_i":4.72738078e-08,"g1_i":0.5798229813}
{"core":212,"cohort":2,"sum_sg_64":2687664,"fl_r45":1782,"fl_f30":230,"R_core":14.11113911,"prod_i":4.57403983e-08,"g1_i":0.5678376447}
{"core":213,"cohort":2,"sum_sg_64":2699294,"fl_r45":1737,"fl_f30":213,"R_core":14.17220052,"prod_i":4.47782664e-08,"g1_i":0.5601435529}
{"core":214,"cohort":2,"sum_sg_64":3352612,"fl_r45":1713,"fl_f30":209,"R_core":17.60233955,"prod_i":5.48476376e-08,"g1_i":0.6343196351}
{"core":215,"cohort":2,"sum_sg_64":3387576,"fl_r45":1724,"fl_f30":244,"R_core":17.7859123,"prod_i":5.57755135e-08,"g1_i":0.6404904052}
{"core":216,"cohort":2,"sum_sg_64":2816600,"fl_r45":1772,"fl_f30":213,"R_core":14.78809644,"prod_i":4.76657204e-08,"g1_i":0.5828325185}
{"core":217,"cohort":2,"sum_sg_64":2879882,"fl_r45":1720,"fl_f30":197,"R_core":15.1203482,"prod_i":4.73064554e-08,"g1_i":0.580074513}
{"core":218,"cohort":2,"sum_sg_64":3630656,"fl_r45":1679,"fl_f30":198,"R_core":19.06216398,"prod_i":5.82174349e-08,"g1_i":0.6562371532}
{"core":219,"cohort":2,"sum_sg_64":3377528,"fl_r45":1764,"fl_f30":247,"R_core":17.73315692,"prod_i":5.69003329e-08,"g1_i":0.6478314722}
{"core":220,"cohort":2,"sum_sg_64":2797074,"fl_r45":1750,"fl_f30":228,"R_core":14.68557838,"prod_i":4.6747595e-08,"g1_i":0.5757479654}
{"core":221,"cohort":2,"sum_sg_64":2654672,"fl_r45":1733,"fl_f30":214,"R_core":13.93792003,"prod_i":4.39366257e-08,"g1_i":0.5533007769}
{"core":222,"cohort":2,"sum_sg_64":2465327,"fl_r45":1790,"fl_f30":225,"R_core":12.94379515,"prod_i":4.21448809e-08,"g1_i":0.5383767756}
{"core":223,"cohort":2,"sum_sg_64":3335144,"fl_r45":1691,"fl_f30":218,"R_core":17.51062668,"prod_i":5.38611306e-08,"g1_i":0.6276427334}
{"core":224,"cohort":2,"sum_sg_64":3226708,"fl_r45":1744,"fl_f30":207,"R_core":16.94130124,"prod_i":5.37431867e-08,"g1_i":0.6268363467}
{"core":225,"cohort":2,"sum_sg_64":2507932,"fl_r45":1719,"fl_f30":210,"R_core":13.16748572,"prod_i":4.11726577e-08,"g1_i":0.5300711991}
{"core":226,"cohort":2,"sum_sg_64":3134632,"fl_r45":1823,"fl_f30":218,"R_core":16.4578713,"prod_i":5.45745923e-08,"g1_i":0.632483678}
{"core":227,"cohort":2,"sum_sg_64":2949892,"fl_r45":1748,"fl_f30":197,"R_core":15.48792423,"prod_i":4.92453029e-08,"g1_i":0.5947453474}
{"core":228,"cohort":2,"sum_sg_64":2682933,"fl_r45":1766,"fl_f30":209,"R_core":14.08629977,"prod_i":4.52499178e-08,"g1_i":0.563932278}
{"core":229,"cohort":2,"sum_sg_64":3180912,"fl_r45":1763,"fl_f30":207,"R_core":16.70085685,"prod_i":5.35576157e-08,"g1_i":0.6255640543}
{"core":230,"cohort":2,"sum_sg_64":2802536,"fl_r45":1768,"fl_f30":210,"R_core":14.71425571,"prod_i":4.7320653e-08,"g1_i":0.5801838502}
{"core":231,"cohort":2,"sum_sg_64":3195888,"fl_r45":1663,"fl_f30":203,"R_core":16.77948589,"prod_i":5.07575988e-08,"g1_i":0.6058318271}
{"core":232,"cohort":2,"sum_sg_64":2634063,"fl_r45":1709,"fl_f30":195,"R_core":13.82971585,"prod_i":4.29917862e-08,"g1_i":0.5454920542}
{"core":233,"cohort":2,"sum_sg_64":3055124,"fl_r45":1704,"fl_f30":217,"R_core":16.04042759,"prod_i":4.97182347e-08,"g1_i":0.5982454643}
{"core":234,"cohort":2,"sum_sg_64":3377512,"fl_r45":1746,"fl_f30":205,"R_core":17.73307292,"prod_i":5.63194504e-08,"g1_i":0.6440592907}
{"core":235,"cohort":2,"sum_sg_64":3141072,"fl_r45":1718,"fl_f30":221,"R_core":16.49168347,"prod_i":5.15369033e-08,"g1_i":0.6114258824}
{"core":236,"cohort":2,"sum_sg_64":3352032,"fl_r45":1695,"fl_f30":231,"R_core":17.59929435,"prod_i":5.42619163e-08,"g1_i":0.6303699198}
{"core":237,"cohort":2,"sum_sg_64":3379744,"fl_r45":1702,"fl_f30":213,"R_core":17.74479167,"prod_i":5.49364548e-08,"g1_i":0.6349148629}
{"core":238,"cohort":2,"sum_sg_64":2757984,"fl_r45":1780,"fl_f30":217,"R_core":14.48034274,"prod_i":4.68844702e-08,"g1_i":0.5768117207}
{"core":239,"cohort":2,"sum_sg_64":2796502,"fl_r45":1813,"fl_f30":251,"R_core":14.68257518,"prod_i":4.84206045e-08,"g1_i":0.5885687384}
{"core":240,"cohort":2,"sum_sg_64":2699807,"fl_r45":1734,"fl_f30":248,"R_core":14.17489394,"prod_i":4.47094246e-08,"g1_i":0.5595878075}
{"core":241,"cohort":2,"sum_sg_64":3640984,"fl_r45":1714,"fl_f30":221,"R_core":19.11638945,"prod_i":5.96000819e-08,"g1_i":0.6648453699}
{"core":242,"cohort":2,"sum_sg_64":2920494,"fl_r45":1778,"fl_f30":235,"R_core":15.33357485,"prod_i":4.95912829e-08,"g1_i":0.5973088866}
{"core":243,"cohort":2,"sum_sg_64":3204288,"fl_r45":1807,"fl_f30":235,"R_core":16.82358871,"prod_i":5.52976868e-08,"g1_i":0.6373257706}
{"core":244,"cohort":2,"sum_sg_64":3394672,"fl_r45":1745,"fl_f30":234,"R_core":17.82316868,"prod_i":5.65731704e-08,"g1_i":0.6457118627}
{"core":245,"cohort":2,"sum_sg_64":3189804,"fl_r45":1795,"fl_f30":216,"R_core":16.74754284,"prod_i":5.46821673e-08,"g1_i":0.6332081107}
{"core":246,"cohort":2,"sum_sg_64":2728224,"fl_r45":1797,"fl_f30":224,"R_core":14.32409274,"prod_i":4.68215051e-08,"g1_i":0.5763227055}
{"core":247,"cohort":2,"sum_sg_64":3279581,"fl_r45":1703,"fl_f30":206,"R_core":17.21890226,"prod_i":5.33396643e-08,"g1_i":0.624064218}
{"core":248,"cohort":2,"sum_sg_64":2596912,"fl_r45":1794,"fl_f30":220,"R_core":13.63466062,"prod_i":4.44935379e-08,"g1_i":0.5578404432}
{"core":249,"cohort":2,"sum_sg_64":3295376,"fl_r45":1783,"fl_f30":230,"R_core":17.30183132,"prod_i":5.61143047e-08,"g1_i":0.6427174663}
{"core":250,"cohort":2,"sum_sg_64":2714424,"fl_r45":1783,"fl_f30":223,"R_core":14.2516381,"prod_i":4.62217408e-08,"g1_i":0.5716362452}
{"core":251,"cohort":2,"sum_sg_64":3296308,"fl_r45":1789,"fl_f30":197,"R_core":17.30672463,"prod_i":5.63190594e-08,"g1_i":0.6440567381}
{"core":252,"cohort":2,"sum_sg_64":3245260,"fl_r45":1672,"fl_f30":211,"R_core":17.03870548,"prod_i":5.18206717e-08,"g1_i":0.6134430707}
{"core":253,"cohort":2,"sum_sg_64":3003360,"fl_r45":1711,"fl_f30":219,"R_core":15.76864919,"prod_i":4.90766229e-08,"g1_i":0.5934896019}
{"core":254,"cohort":2,"sum_sg_64":2791500,"fl_r45":1754,"fl_f30":230,"R_core":14.656313,"prod_i":4.67610753e-08,"g1_i":0.5758528488}
{"core":255,"cohort":2,"sum_sg_64":3369848,"fl_r45":1823,"fl_f30":233,"R_core":17.69283434,"prod_i":5.86697515e-08,"g1_i":0.6590772908}
{"core":256,"cohort":2,"sum_sg_64":3346308,"fl_r45":1803,"fl_f30":230,"R_core":17.56924143,"prod_i":5.762075e-08,"g1_i":0.652454288}
{"core":257,"cohort":2,"sum_sg_64":2666036,"fl_r45":1749,"fl_f30":204,"R_core":13.99758485,"prod_i":4.45320909e-08,"g1_i":0.558152995}
{"core":258,"cohort":2,"sum_sg_64":2857220,"fl_r45":1739,"fl_f30":205,"R_core":15.00136509,"prod_i":4.74526567e-08,"g1_i":0.5811990644}
{"core":259,"cohort":2,"sum_sg_64":3343936,"fl_r45":1735,"fl_f30":247,"R_core":17.55678763,"prod_i":5.54082845e-08,"g1_i":0.6380607255}
{"core":260,"cohort":2,"sum_sg_64":3317044,"fl_r45":1704,"fl_f30":213,"R_core":17.4155956,"prod_i":5.39806477e-08,"g1_i":0.628458098}
{"core":261,"cohort":2,"sum_sg_64":2862808,"fl_r45":1745,"fl_f30":242,"R_core":15.03070397,"prod_i":4.77095062e-08,"g1_i":0.5831674131}
{"core":262,"cohort":2,"sum_sg_64":3152789,"fl_r45":1693,"fl_f30":226,"R_core":16.55320165,"prod_i":5.09763966e-08,"g1_i":0.6074104978}
{"core":263,"cohort":2,"sum_sg_64":2719870,"fl_r45":1783,"fl_f30":254,"R_core":14.28023143,"prod_i":4.63144764e-08,"g1_i":0.5723642393}
{"core":264,"cohort":2,"sum_sg_64":3275438,"fl_r45":1759,"fl_f30":207,"R_core":17.19715012,"prod_i":5.50240421e-08,"g1_i":0.6355008995}
{"core":265,"cohort":2,"sum_sg_64":3356302,"fl_r45":1758,"fl_f30":228,"R_core":17.62171329,"prod_i":5.63504217e-08,"g1_i":0.6442614306}
{"core":266,"cohort":2,"sum_sg_64":2638929,"fl_r45":1757,"fl_f30":220,"R_core":13.85526399,"prod_i":4.42809302e-08,"g1_i":0.556112843}
{"core":267,"cohort":2,"sum_sg_64":2984204,"fl_r45":1846,"fl_f30":254,"R_core":15.66807376,"prod_i":5.2611111e-08,"g1_i":0.6190069253}
{"core":268,"cohort":2,"sum_sg_64":3400648,"fl_r45":1663,"fl_f30":191,"R_core":17.85454469,"prod_i":5.40096295e-08,"g1_i":0.6286555476}
{"core":269,"cohort":2,"sum_sg_64":3308164,"fl_r45":1743,"fl_f30":215,"R_core":17.36897261,"prod_i":5.50683021e-08,"g1_i":0.6357966804}
{"core":270,"cohort":2,"sum_sg_64":3546004,"fl_r45":1809,"fl_f30":230,"R_core":18.61771253,"prod_i":6.12625481e-08,"g1_i":0.6749107856}
{"core":271,"cohort":2,"sum_sg_64":2758594,"fl_r45":1712,"fl_f30":202,"R_core":14.48354545,"prod_i":4.51033517e-08,"g1_i":0.5627584359}
{"core":272,"cohort":2,"sum_sg_64":3419216,"fl_r45":1747,"fl_f30":217,"R_core":17.95203293,"prod_i":5.70475123e-08,"g1_i":0.6487808731}
{"core":273,"cohort":2,"sum_sg_64":3578276,"fl_r45":1782,"fl_f30":240,"R_core":18.78715138,"prod_i":6.08974074e-08,"g1_i":0.6727262653}
{"core":274,"cohort":2,"sum_sg_64":2830568,"fl_r45":1730,"fl_f30":221,"R_core":14.86143313,"prod_i":4.67667256e-08,"g1_i":0.5758968036}
{"core":275,"cohort":2,"sum_sg_64":3305180,"fl_r45":1789,"fl_f30":218,"R_core":17.35330561,"prod_i":5.6470642e-08,"g1_i":0.6450449829}
{"core":276,"cohort":2,"sum_sg_64":3347042,"fl_r45":1723,"fl_f30":213,"R_core":17.57309518,"prod_i":5.5076167e-08,"g1_i":0.6358492142}
{"core":277,"cohort":2,"sum_sg_64":2523484,"fl_r45":1877,"fl_f30":225,"R_core":13.24913894,"prod_i":4.52357814e-08,"g1_i":0.5638191972}
{"core":278,"cohort":2,"sum_sg_64":3381197,"fl_r45":1748,"fl_f30":225,"R_core":17.7524204,"prod_i":5.64454801e-08,"g1_i":0.6448811299}
{"core":279,"cohort":2,"sum_sg_64":3381152,"fl_r45":1749,"fl_f30":201,"R_core":17.75218414,"prod_i":5.64770199e-08,"g1_i":0.6450865039}
{"core":280,"cohort":2,"sum_sg_64":2640016,"fl_r45":1838,"fl_f30":223,"R_core":13.8609711,"prod_i":4.63414197e-08,"g1_i":0.572575518}
{"core":281,"cohort":2,"sum_sg_64":3343608,"fl_r45":1820,"fl_f30":222,"R_core":17.55506552,"prod_i":5.81171103e-08,"g1_i":0.6556040063}
{"core":282,"cohort":2,"sum_sg_64":3613376,"fl_r45":1790,"fl_f30":223,"R_core":18.97143817,"prod_i":6.17708326e-08,"g1_i":0.6779274344}
{"core":283,"cohort":2,"sum_sg_64":3116980,"fl_r45":1688,"fl_f30":185,"R_core":16.36519237,"prod_i":5.02485722e-08,"g1_i":0.6021344894}
{"core":284,"cohort":2,"sum_sg_64":2997472,"fl_r45":1730,"fl_f30":200,"R_core":15.73773522,"prod_i":4.95243183e-08,"g1_i":0.5968139814}
{"core":285,"cohort":2,"sum_sg_64":3028128,"fl_r45":1712,"fl_f30":219,"R_core":15.89868952,"prod_i":4.95102658e-08,"g1_i":0.5967100481}
{"core":286,"cohort":2,"sum_sg_64":2838820,"fl_r45":1727,"fl_f30":221,"R_core":14.9047589,"prod_i":4.68217306e-08,"g1_i":0.5763244578}
{"core":287,"cohort":2,"sum_sg_64":2671376,"fl_r45":1756,"fl_f30":239,"R_core":14.02562164,"prod_i":4.47998747e-08,"g1_i":0.5603178475}
```

### 5.3 Methodology Calibration on `sha256-r31` (Contextual Methodology Evidence Only — `0` Direct Credit on `R45`)
## End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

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
- **Archived Standalone `sha256-r31` Calibration Probe (omitted from this 45-round experiment manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).

### 5.4 Verbatim Trial-0 Observations of All 7 Organizer-Run Pure-Python Experiments (`hashsmash-public-seed-v1`, 2x Byte-Identical, `<= 6.0 s`, Enters No Bound)
1. `experiments/verify_r45_v7_consistency.py` (`0.088 s`, `h11_m1_hit = 156/256`): `{"c45_ok":1,"core22_ok":1,"h11_m1_hit":0,"complete":1,"sched7_ok":7,"f19_32768_ok":1,"br18_2_ok":1,"k6_64_ok":64,"w14_const_ok":1,"w9_c17_ok":1,"min_bdet_chernoff":296.41,"h11_p1_miss":0.04880122,"all_kat_ok":1}`
2. `experiments/verify_r45_v7_fips_s31_witness.py` (`1.154 s`): `{"fips_sched_dw_ok":1,"s22_core_ok":1,"s23_r22_det_ok":1,"s30_only_h_msb":1,"s31_r30_cancel_eq":1,"s45_quiet_tail_eq":1,"r31_cal_wit_ok":1,"rch4_exact_wit_ok":1,"reduced_mask_bits":8,"p2_draws":188,"p2_prefix_hits":48,"backsolve_s9_ok":1,"mask_hit_ok":1,"complete":1}`
3. `experiments/verify_r45_v7_h3_smc_tail.py` (`2.596 s`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r45_eq":1,"smc_f30_45r":0,"smc_pool_b":30.0,"h1_col24":118,"h1_hit16":1,"h1_hit12":13,"h2_w1617_cnt":1001,"h2_f30_cnt":4085,"h2_joint_cnt":129,"h2_exp_prod":124.79,"h2_cp99_rat_lo":0.8132,"complete":1}`
4. `experiments/verify_r45_v7_h4_f15_live.py` (`2.158 s`, pooled `lo8 rho=0.99175` `lcb99=0.96619`, `lo12 rho=1.00433` `lcb99=0.96444` across `69,376` contexts/arm): `{"n_arm":4096,"prod_lo8":775,"q_lo8":750,"rho_lo8":1.03333,"lcb99_lo8":0.92801,"prod_lo12":377,"q_lo12":343,"rho_lo12":1.09913,"lcb99_lo12":0.93119,"rch_exact_ok":1,"n_bridge_fail":0,"complete":1,"f16_card_exact":2503232}`
5. `experiments/verify_r45_v7_binding_path.py` (`0.791 s`, `8,192/8,192` standard-IV binding runs): `{"messages":32,"back_solve_s9_ok":32,"w9_w10_zero_eq_ok":32,"w0_filter2_ok":32,"pin_w16_hit_ok":32,"tail45_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `experiments/verify_r45_v7_h6_panel.py` (`3.186 s`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.493873,"p_os99_strat":0.476824,"p_eb99_bg1":0.530231,"coh_min_p_os99":0.478327,"anova_F":0.04794,"tost90_b":0.0424,"f30_given_45r":0.124474,"R_mean":16.124778,"live_cores":6,"live_r45_hits":7,"live_biject_err":0,"live_p_mean_e9":4.346172,"complete":1}`
7. `experiments/verify_r45_v7_h8_h10_census.py` (`0.275 s`, `1,566` disjoint ChaCha20 outers, `q=784`, `p19=8,906`, `ex1=4,503`, `eq18=0`, `lo16=0`, Phase-2 `1,427` acc `CV_1` / `79,912` draws / `7` `lo13`): `{"n_outers":36,"sum_q":29,"sum_p19":338,"sum_ex1":175,"sum_eq18":0,"sum_lo16":0,"p2_acc":5,"p2_draws":280,"p2_lo13":0,"kat_bad":0,"dfs_equiv_ok":1,"trips_bdet":0,"complete":1,"g_pre19":40,"g_post18":61}`

---

## 6. Participant-Run Compilation, ELF Inspection & Live C99 KAT Receipts
- **Compiler & Flags:** `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r45_p9_cg25_v7.c -o r45_p9_cg25_v7.o` -> exit `0` (`0` warnings), `nm -u` EMPTY (`0` external symbols), `objdump -d` `0` variable shifts.
- **ELF `size -A`:** `.text = 120,340 B`, `.data = 0 B`, `.rodata* = 0 B`, `.eh_frame = 0 B`, `.bss = 138,560 B`, `max_chain_su = 6,552 B <= STACK_BOUND = 8,192 B` -> `PEAK_RAM = 267,092 B <= 1,048,576 B` (`memory_log2_bytes = 20`).
- **Live Compiled C99 Production KAT (`kat_r45_v7_prod.c`, directly `#include "r45_p9_cg25_v7.c"`):** `1. P0 PASS: W14_CONST=0x3f198ffb W9_WIT=0x5842002e coin_sens=1 | 2. CHACHA20 PASS: RFC-8439=OK rekey256=OK u0_u2_disjoint=11+19(overlap=0) | 3. DFS15 PASS: 32x65536=2,097,152 leaves exact_match_hits=103 dfs_bad=0 | 3B. EXT17_CENSUS: tested=65536 bw_pass=295 mean_it_per_call=3204.24 mean_it_per_eq18=14.42 max_it=50111 roots=0 | 4. P2_K6_LO13 PASS: 4x14,680,064=58,720,256 draws lo13=7198/7198 w16=0/0 bad=0 | 5. TOP_LEVEL_ATTACK PASS: r45_p9_cg25_v7_attack(coins0..7) executed cleanly! | LIVE_R45_V7_C_KAT_PASS`.

---

## 7. Exact Machine-Checkable Ledger Citation Anchors
[LEDGER-CITE:GLOBAL] P0_W14_SCAN_CAP=65536 | P0_W9_HI_CAP=65536 | P0_W9_LO_CAP=65536 | R45_MAX_CORES=1 | P1_WIN_SUBS=4294967296 | P1_SUB_CH=288230376151711744 | P1_SUB_OUTERS=864691128455135232 | P1_WIN_OUTERS=3713820117856140824697372672 | P1_SUB_CAP_Q=438000000000000000 | P1_SUB_CAP_P19=5060000000000000000 | P1_SUB_CAP_EX1=2640000000000000000 | P1_CAP_EQ18=13600000000000 | P1_SUB_CAP_EXT17=1000000000000000 | P1_CAP_R17=30000000000 | P1_CAP_R16=30000000000000000 | P1_CAP_R15=2000000000000000000 | P1_CAP_R14=2199023255552 | P1_CAP_R13=17592186044417 | P1_OUT_CAP_R17=1024 | P1_OUT_CAP_R16=1024 | P1_OUT_CAP_R15=16 | P1_D_MAX_HOST=4096 | P1_DFS_ITERS_HOST=262144 | R45_SO_BLOCKS=268435456 | R45_RAW_PER_SO=4294967296 | R45_SO_CAP_ACC=194500000 | R45_SO_CAP_LO13=355000000000 | R45_SO_CAP_W16=30000000 | R45_CAP_G1=3 | P1_G_WIN=88008348941055677936256492327 (0x000000011C5ECCCB_F010167F70792327) | R45_G_WIN=6326084076974989358551568862827378634 (0x04C25C06955E205A_131EE1C6EDF5F7CA) | N_45=78685 | D_45=70625 | TOP_DISP_G=4913 | memory_log2_bytes=20 (peak=267092 B <= 1048576 B)
[LEDGER-CITE:TARGET_COMP_A5] Target compressions (compress45_reg, Site A5_compress45_wc): at most 2 * 3 = 6 calls/window (R45_CAP_G1 = 3) across R45_G_WIN = 6326084076974989358551568862827378634 windows -> target_compressions.count = 6 * 6326084076974989358551568862827378634 = 37956504461849936151309413176964271804 target compressions billed exclusively at N_45 = 78685 gates/compression (472,110 gates/win; strictly excluded from all p2_* rows).
[LEDGER-CITE:P0_int32_add] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 8590262873 (unit_cap = 154 g, gates = 1322900482442).
[LEDGER-CITE:P0_int32_and] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 256 (unit_cap = 32 g, gates = 8192).
[LEDGER-CITE:P0_int32_equal] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 8590262275 (unit_cap = 63 g, gates = 541186523325).
[LEDGER-CITE:P0_int32_or] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 4294967424 (unit_cap = 32 g, gates = 137438957568).
[LEDGER-CITE:P0_int32_subtract] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 4295098371 (unit_cap = 154 g, gates = 661445149134).
[LEDGER-CITE:P0_int32_ucompare] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 4295163906 (unit_cap = 125 g, gates = 536895488250).
[LEDGER-CITE:P0_int32_xor] Phase-0 preprocess_select_w9_witness_r45 worst-case one-time count = 17180393984 (unit_cap = 32 g, gates = 549772607488).
[LEDGER-CITE:P0_DIRECT] Exact gate-by-gate lowering of p0_ctrl_wb_frame_direct (count = 1): control_decode (3*12885426185 = 38656278555) + write_enable_mux (3*412325249792 = 1236975749376) + 0 call-frame gates = 1275632027931 gates (preprocess_select_w9_witness_r45 K_f=1 call-frame mux 99 g is billed exclusively once in top_level_dispatcher).
[LEDGER-CITE:P1_RNG_int32_add] Phase-1 exhibited 20-round RFC-8439 ChaCha20-256-CTR chacha20_ctr_512 (1237940039285380274899124224 calls/win) per-window int32_add count = 415947853199887772366105739264 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_RNG_int32_xor] Phase-1 exhibited 20-round RFC-8439 ChaCha20-256-CTR chacha20_ctr_512 (1237940039285380274899124224 calls/win) per-window int32_xor count = 396140812571321687967719751680 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_RNG_int64_add] Phase-1 exhibited 20-round RFC-8439 ChaCha20-256-CTR chacha20_ctr_512 (1237940039285380274899124224 calls/win) per-window int64_add count = 4951760157141521099596496896 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_RNG_int64_equal] Phase-1 exhibited 20-round RFC-8439 ChaCha20-256-CTR chacha20_ctr_512 (1237940039285380274899124224 calls/win) per-window int64_equal count = 3713820117856140824697372672 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D non-RNG per-window int32_add count = 137164114587335571973199506728 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D non-RNG per-window int32_and count = 146336718584380187675460750098 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D non-RNG per-window int32_equal count = 283072478318709896580237376 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_not_equal] Phase-1 Appendix-D non-RNG per-window int32_not_equal count = 23613788610994703304973026400 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D non-RNG per-window int32_or count = 59815298854822253332558386992 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D non-RNG per-window int32_select count = 339675812547812500132234240 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D non-RNG per-window int32_subtract count = 238040190254843105411400400896 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D non-RNG per-window int32_ucompare count = 1474987684288481940631362866 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D non-RNG per-window int32_xor count = 182422161546349585203390874224 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D non-RNG per-window int64_add count = 14893360434277821986083374114 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D non-RNG per-window int64_and count = 76863590538353519491515392 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D non-RNG per-window int64_equal count = 1931834339501649766351874 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_not_equal] Phase-1 Appendix-D non-RNG per-window int64_not_equal count = 58540434530353023222784 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D non-RNG per-window int64_or count = 69311874483937979495776256 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_select] Phase-1 Appendix-D non-RNG per-window int64_select count = 44959053719311121835098112 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 192 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D non-RNG per-window int64_ucompare count = 22321351656809239197524430898 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r32_ab12] Phase-1 Appendix-D non-RNG per-window mem_r32_ab12 (`g_r_union[4096]`) count = 130879023278046512144 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 393120 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D non-RNG per-window mem_r64_ab6 (`g_ext_reach[64]`, `g_ext_valid[64]`) count = 40070204748232227664857088 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D non-RNG per-window mem_r8_ab6 (`g_ext_stk_su[64]`) count = 38079829974200224875282432 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w32_ab12] Phase-1 Appendix-D non-RNG per-window mem_w32_ab12 (`g_r_union[4096]`) count = 130879023278046512144 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 401406 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D non-RNG per-window mem_w64_ab6 (`g_ext_reach[64]`, `g_ext_valid[64]`) count = 3863668679003299532703744 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D non-RNG per-window mem_w8_ab6 (`g_ext_stk_su[64]`) count = 76218200382930802773787648 across P1_G_WIN = 88008348941055677936256492327 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_DIRECT] Exact gate-by-gate lowering of p1_ctrl_wb_frame_direct per window: control_decode (3*215159289780394992658201182173 = 645477869341184977974603546519) + write_enable_mux (3*6665015125759549982138880539968 = 19995045377278649946416641619904) + call-frame mux (6737961800596573124392527577116) = 27378485047216408048783772743539 g/win across P1_G_WIN = 88008348941055677936256492327 windows.
[LEDGER-CITE:P1_BOOL_D1_LEAF] Exact gate-by-gate lowering of p1_bool_d1_leaf per window: 3713820117856140824697372672 * (15*64 + 8*64) + 58411555507074976710656 * (4*64 + 4*64) = 5466773120200658916342608429056 g/win across P1_G_WIN = 88008348941055677936256492327 windows.
[LEDGER-CITE:P1_BOOL_QUAD] Exact gate-by-gate lowering of p1_bool_quad per window: 1881195675648000017179869184 * (2*40 + 4*61 + 6*4) = 1881195675648000017179869184 * 348 = 654656095125504005978594476032 g/win across P1_G_WIN = 88008348941055677936256492327 windows.
[LEDGER-CITE:P1_BOOL_PAIR19] Exact gate-by-gate lowering of p1_bool_pair19 per window: 21732534517760281419142135808 * (2*101 + 2*4) = 21732534517760281419142135808 * 210 = 4563832248729659098019848519680 g/win across P1_G_WIN = 88008348941055677936256492327 windows.
[LEDGER-CITE:P1_BOOL_EX1] Exact gate-by-gate lowering of p1_bool_ex1 per window: 11338713661441240335015477248 * 101 = 1145210079805565273836563202048 g/win across P1_G_WIN = 88008348941055677936256492327 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A inline-capped worst-case per-window int32_add count = 1619243691249386930275 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 154 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A inline-capped worst-case per-window int32_and count = 859055085778764824576 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 32 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A inline-capped worst-case per-window int32_equal count = 97757132346533871616 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 63 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window int32_not_equal count = 1250402693696978947 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 63 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A inline-capped worst-case per-window int32_or count = 324835334443499520021 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 32 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_select] Phase-2 Appendix-A inline-capped worst-case per-window int32_select count = 4716107410811387904 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 96 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A inline-capped worst-case per-window int32_subtract count = 434294947448252006400 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 154 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window int32_ucompare count = 458659269494100230145 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 125 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A inline-capped worst-case per-window int32_xor count = 789279691281503617048 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 32 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A inline-capped worst-case per-window int64_add count = 95294657248744177666 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 314 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_and] Phase-2 Appendix-A inline-capped worst-case per-window int64_and count = 95294657248744177664 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 64 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A inline-capped worst-case per-window int64_equal count = 2 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 127 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window int64_not_equal count = 404444326099920355328 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 127 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_or] Phase-2 Appendix-A inline-capped worst-case per-window int64_or count = 46780783788032000000 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 64 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_select] Phase-2 Appendix-A inline-capped worst-case per-window int64_select count = 6839601201152000000 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 192 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_subtract] Phase-2 Appendix-A inline-capped worst-case per-window int64_subtract count = 95294657248744177664 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 314 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window int64_ucompare count = 1152921504606846978 across R45_G_WIN = 6326084076974989358551568862827378634 windows (unit_cap = 253 g; excludes compress45_reg internals, charged exclusively in target_compressions).
[LEDGER-CITE:P2_DIRECT] Exact gate-by-gate lowering of p2_ctrl_wb_frame_direct per window: control_decode (3*1692790899399077199881 = 5078372698197231599643) + write_enable_mux (3*100133974034188600369600 = 300401922102565801108800) + call-frame mux (9650814305519970287715) = 315131109106283002996158 g/win across R45_G_WIN = 6326084076974989358551568862827378634 windows (strictly excludes compress45_reg, charged exclusively in target_compressions).
[LEDGER-CITE:P2_BOOL_K6_STEP] Exact gate-by-gate lowering of p2_bool_k6_lo13_step per window: 213855011602432000000 * 16827 = 3598538280234123264000000 g/win across R45_G_WIN = 6326084076974989358551568862827378634 windows.
[LEDGER-CITE:P2_BOOL_LO13_CHK] Exact gate-by-gate lowering of p2_bool_lo13_check per window: 95294657248744177664 * (218 + 240 + 64 + 64 + 61) = 95294657248744177664 * 647 = 61655643239937482948608 g/win across R45_G_WIN = 6326084076974989358551568862827378634 windows.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] Exact gate-by-gate lowering of top_level_dispatcher (count = 1, once per attack): 768 + 96 + 96 + 768 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 4913 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r45_p9_cg25_v7.c`, `138,046` B, SHA-256 `af02824e7be6b3ce31553d44e1dc5d1dd1d4ae2e1e6a0c3e99e57d335674a7dd`)
```c
/*
 * r45_p9_cg25_v7.c — Self-Contained Freestanding Two-Phase C99 Attack for 45-Round SHA-256
 *   (CHAMP #04 C04_br0: p=9 0-bit CV_1 pin, 256-bit fresh independent algorithmic input coins
 *    (coins0..coins7) -> g_coin0..g_coin7 [32 B .bss] keying both:
 *      - Phase-1 pure counted 20-round RFC-8439 ChaCha20-256-CTR PRNG chacha20_ctr_512()
 *        [256-bit monotonic counter g_rng_ctr_0..3 + 64R SHA-256 epoch key derivation,
 *         3 strictly disjoint 150-bit outers per 512-bit ChaCha20 block, ZERO Weyl, ZERO LFSR!],
 *      - Phase-2 keyed Block-0 B_0[0..7]=g_coin0..g_coin7 + 224-bit counter -> compress45(IV, B_0)
 *    Phase 0: capped preprocess_select_w9_witness_r45() [ChaCha20 key init + W14_CONST=0x3F198FFB + 2^32 W[9] scan]
 *    Phase 1: 15-stage acyclic K_f=1 BitSlice DFS (65,536 leaves/outer, ZERO per-outer caps, exact B_det_1outer!) +
 *      ZERO-LOOPREAD & ZERO-BANKSELECT single ab=12 union bank g_r_union[4096] +
 *      single-word eq14(W14_CONST) + zero-RAM complete 2^32 find_rch_multi16 (r=13, 12) +
 *      find_rch_exact (r=11) + find_f10_wit (r=10) + verify_phase1_core_r45.
 *    Phase 2: M_max=1 single-core ZERO Phase-2 RAM, ZERO per-CV_1 cap, 25b-CG Floating-W[20] 64-word k6
 *      (0x1108A00A) + dynamic 2q-SG(W[21]=0x96CF0708), Hoisted jo-outer/uh-inner K=6 (B1=[16..21], L=56, J=256, lo13)
 *      Boolean filter bool_r45_k6_lo13_step [16827 exact 2-input gates / 3,584 draws = 4.6950 g/draw]!).
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO .rodata, ZERO .data, ZERO .eh_frame, ZERO libc, ZERO dynamic memory, ZERO varshifts,
 * ZERO signed integers, ZERO 16-bit integer types, ZERO runtime-indexed local automatic arrays,
 * ZERO LOOPREAD nested bank reads, ZERO external symbols (nm -u EMPTY!).
 * Compiles cleanly with: gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u32 w[8];  } state8_t;
typedef struct { u32 w[16]; } blk16_t;

#ifndef P0_W14_SCAN_CAP
#define P0_W14_SCAN_CAP    65536u
#define P0_W9_HI_CAP       65536u
#define P0_W9_LO_CAP       65536u
#endif
#ifndef P1_WIN_SUB_HI
#define P1_WIN_SUB_HI      65536u
#define P1_WIN_SUB_LO      65536u
#define P1_SUB_CH_A        1048576u
#define P1_SUB_CH_B        1048576u
#define P1_SUB_CH_C        262144u
#endif
#ifndef P1_SUB_CAP_Q
#define P1_SUB_CAP_Q       438000000000000000ULL
#define P1_SUB_CAP_P19     5060000000000000000ULL
#define P1_SUB_CAP_EX1     2640000000000000000ULL
#define P1_CAP_EQ18        13600000000000ULL
#define P1_SUB_CAP_EXT17   1000000000000000ULL
#define P1_CAP_R17         30000000000ULL
#define P1_CAP_R16         30000000000000000ULL
#define P1_CAP_R15         2000000000000000000ULL
#define P1_CAP_R14         2199023255552ULL
#define P1_CAP_R13         17592186044417ULL
#endif
#ifndef P1_OUT_CAP_R17
#define P1_OUT_CAP_R17     1024u
#define P1_OUT_CAP_R16     1024u
#define P1_OUT_CAP_R15     16u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST      4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST  262144u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK      0xFFFFFFFFu
#endif

#ifndef R45_SUB_TOP
#define R45_SUB_TOP        16384u
#define R45_SUB_OUT        16384u
#define R45_SUB_IN_HI      65536u
#define R45_SUB_IN_LO      65536u
#endif
#ifndef R45_SO_CAP_ACC
#define R45_SO_CAP_ACC     194500000u
#define R45_SO_CAP_LO13    355000000000ULL
#define R45_SO_CAP_W16     30000000u
#define R45_CAP_G1         3u
#endif
#define R45_MAX_CORES      1u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI        0x000000011C5ECCCBULL
#define P1_G_WIN_LO        0xF010167F70792327ULL
#endif
#ifndef R45_G_WIN_HI
#define R45_G_WIN_HI       0x04C25C06955E205AULL
#define R45_G_WIN_LO       0x131EE1C6EDF5F7CAULL
#endif
#define P1_CS_INIT_V7      0x3000u

/* Public FIPS-180-4 SHA-256 IV and K[0..44] as compile-time hex literals (ZERO .rodata arrays!) */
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
#define SHA256_K_44        0xd192e819u

/* Public mathematical constants of R=45 v7 CHAMP #04 (C04_br0: p=9, K=30, Q=14, b=31, 25b-CG Floating-W[20] + 2q-SG(W[21])) */
#define B31_DK             0x80000000u
#define RING_CA            0x0B4D133Cu
#define RING_CE            0x8AA5001Au
#define RING_APM           0xA2140240u
#define CORE_XA            0xA2140240u
#define CORE_ME4           0x201C2000u
#define CORE_VE4           0x20140000u
#define CORE_ME4_2Q        0x200C2000u
#define CORE_VE4_2Q        0x20040000u
#define CORE_M_A20         0x22140240u
#define CORE_A1_20         0x02000040u
#define CORE_A2_20         0x20140200u
#define CORE_M_E21         0x00082200u
#define CORE_E1_21         0x00000200u
#define CORE_E2_21         0x00082000u
#define CORE_M_E20         0x20040200u
#define CORE_E1_20         0x20040200u
#define CORE_E2_20         0x00000000u
#define CORE_DE19          0x7FFFFE00u
#define CG25_MASK_U0       0x58A91495u
#define CG25_VAL_U0        0x00000000u
#define CG25_MASK_U2       0x50A11494u
#define CG25_VAL_U2        0x00000000u
#define CG25_MASK_U4       0x40000200u
#define R45_K6_SUP         0x40A11494u

#define R45_W21_REF        0x96CF0708u
#define R45_W20_L          0x1108A00Au
#define R45V7_W19_BASE     0x00030115u
#define R45V7_W18_BASE     0x1D2A1F94u
#define R45_DW20           0xEEFFE000u
#define R45_DW19           0x09FE0000u
#define R45_DW18           0x7F33C580u
#define R45_DW17           0x6883F008u
#define R45_NEG_DW17       0x977C0FF8u
#define R45_DW16           0xFFE03000u
#define R45_DW15           0xF3FBC668u
#define R45_DW14           0xBFFD7CC1u
#define R45_DW13           0xED2FDCDBu
#define R45_DW9            0x8DF74862u
#define R45_IMG21          0x001FD000u
#define R45_IMG30          0xFFE03000u
#define R45_C17            0x003FA000u
#define R45_INV63_16_LO13  0x0CB3u

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

/* ONE contiguous ab=12 (4,096-word = 128 KiB) Phase-1 root union bank: r17 [0..1023], r16 [1024..2047], r15 [2048..2063] */
static w256_u32_t g_r_union[4096] __attribute__((aligned(32)));
/* Dedicated 256-bit-aligned Phase-1 BitWave DP/DFS logical-word banks (ab=6, 2^6 = 64 words each = 6 KiB total!) */
static w256_u64_t g_ext_reach[64]  __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]  __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64] __attribute__((aligned(32)));
static u64        g_sub_ext17_iters = 0ULL;

/* Fresh 256-bit input coins + Phase-0 verified witness scalars + single retained core C_1 (M_max = 1, ZERO Phase-2 RAM!) */
static u32 g_coin0 = 0u, g_coin1 = 0u, g_coin2 = 0u, g_coin3 = 0u;
static u32 g_coin4 = 0u, g_coin5 = 0u, g_coin6 = 0u, g_coin7 = 0u;
static u32 g_p0_dw9 = 0u, g_p0_w14_const = 0u, g_p0_t10 = 0u, g_p0_w9_wit = 0u;
static u32 g_c_A1 = 0u, g_c_A2 = 0u, g_c_A3 = 0u, g_c_A4 = 0u;
static u32 g_c_A5 = 0u, g_c_A6 = 0u, g_c_A7 = 0u, g_c_A8 = 0u;
static u32 g_c_WL_10 = 0u, g_c_WL_11 = 0u, g_c_WL_12 = 0u, g_c_WL_13 = 0u, g_c_WL_14 = 0u, g_c_WL_15 = 0u;
static u32 g_c_W16 = 0u, g_c_W17 = 0u, g_c_W18 = 0u, g_c_W19 = 0u;
static u32 g_c_DW10 = 0u, g_c_DW11 = 0u, g_c_DW12 = 0u, g_c_DW13 = 0u;
static u32 g_c_L20_0 = 0u, g_c_L20_1 = 0u, g_c_L20_2 = 0u, g_c_L20_3 = 0u;
static u32 g_c_L20_4 = 0u, g_c_L20_5 = 0u, g_c_L20_6 = 0u, g_c_L20_7 = 0u;
static u32 g_p1_L20_0 = 0u, g_p1_L20_1 = 0u, g_p1_L20_2 = 0u, g_p1_L20_3 = 0u;
static u32 g_p1_L20_4 = 0u, g_p1_L20_5 = 0u, g_p1_L20_6 = 0u, g_p1_L20_7 = 0u;
static u32 g_c_C16 = 0u, g_ncores = 0u;
static u32 g_win_n_g1 = 0u;

u8  g_r45_out_m0[128];
u8  g_r45_out_m1[128];
u32 g_r45_found = 0u;

#define ALWAYS_INLINE  static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static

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

/* Constant-shift 64-bit single-bit extractor & 64-bit ctz (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

/* CIRCUIT_BOOL_CTZ64: Pure 2-input Boolean 64-bit ctz (57 OR + 183 MUX = 240 exact 2-input gates, 0 branches, 0 varshifts!) */
ALWAYS_INLINE u32 bool_ctz64(u64 x) {
    u32 lo32 = (u32)x, hi32 = (u32)(x >> 32u);
    u32 o16 = lo32 | (lo32 >> 16u), o8 = o16 | (o16 >> 8u), o4 = o8 | (o8 >> 4u), o2 = o4 | (o4 >> 2u);
    u32 nz32 = (o2 | (o2 >> 1u)) & 1u, m32 = 0u - nz32;
    u32 v32  = (lo32 & m32) | (hi32 & (~m32));
    u32 lo16 = v32 & 0xFFFFu, hi16 = v32 >> 16u;
    u32 p8 = lo16 | (lo16 >> 8u), p4 = p8 | (p8 >> 4u), p2 = p4 | (p4 >> 2u);
    u32 nz16 = (p2 | (p2 >> 1u)) & 1u, m16 = 0u - nz16;
    u32 v16  = (lo16 & m16) | (hi16 & (~m16));
    u32 lo8  = v16 & 0xFFu, hi8 = v16 >> 8u;
    u32 q4 = lo8 | (lo8 >> 4u), q2 = q4 | (q4 >> 2u);
    u32 nz8  = (q2 | (q2 >> 1u)) & 1u, m8 = 0u - nz8;
    u32 v8   = (lo8 & m8) | (hi8 & (~m8));
    u32 lo4  = v8 & 0xFu, hi4 = v8 >> 4u;
    u32 r2   = lo4 | (lo4 >> 2u);
    u32 nz4  = (r2 | (r2 >> 1u)) & 1u, m4 = 0u - nz4;
    u32 v4   = (lo4 & m4) | (hi4 & (~m4));
    u32 nz2  = (v4 | (v4 >> 1u)) & 1u;
    u32 v2_0 = (nz2 & (v4 & 1u)) | ((nz2 ^ 1u) & ((v4 >> 2u) & 1u));
    return ((nz32 ^ 1u) << 5u) | ((nz16 ^ 1u) << 4u) | ((nz8 ^ 1u) << 3u) | ((nz4 ^ 1u) << 2u) | ((nz2 ^ 1u) << 1u) | (v2_0 ^ 1u);
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* Pure-scalar 64-round FIPS-180-4 SHA-256 epoch key derivation (strictly K_f=1 inside Phase-1 chacha20_ctr_512 ONLY; Phase-0 inlines epoch-0 init!) */
static u32 g_rng_key0 = 0u, g_rng_key1 = 0u, g_rng_key2 = 0u, g_rng_key3 = 0u;
static u32 g_rng_key4 = 0u, g_rng_key5 = 0u, g_rng_key6 = 0u, g_rng_key7 = 0u;
static u64 g_rng_ctr_0 = 0ULL, g_rng_ctr_1 = 0ULL, g_rng_ctr_2 = 0ULL, g_rng_ctr_3 = 0ULL;

LOCAL_NOINLINE void sha256_derive_chacha_key(u64 ep_lo, u64 ep_hi) {
    u32 kw0=g_coin0,kw1=g_coin1,kw2=g_coin2,kw3=g_coin3,kw4=g_coin4,kw5=g_coin5,kw6=g_coin6,kw7=g_coin7;
    u32 kw8=(u32)(ep_lo),kw9=(u32)((ep_lo)>>32u),kw10=(u32)(ep_hi),kw11=(u32)((ep_hi)>>32u);
    u32 kw12=0x52343556u,kw13=0x37434841u,kw14=0x80000000u,kw15=0x000001C0u;
    u32 ka=0x6a09e667u,kb=0xbb67ae85u,kc=0x3c6ef372u,kd=0xa54ff53au,ke=0x510e527fu,kf=0x9b05688cu,kg=0x1f83d9abu,kh=0x5be0cd19u,kt1,kt2;
#define S256_R(w,k) do{kt1=kh+S1(ke)+CH(ke,kf,kg)+(k)+(w);kt2=S0(ka)+MAJ(ka,kb,kc);kh=kg;kg=kf;kf=ke;ke=kd+kt1;kd=kc;kc=kb;kb=ka;ka=kt1+kt2;}while(0)
#define S256_X(wi,wa,wb,wc,k) do{(wi)=s1(wa)+(wb)+s0(wc)+(wi);S256_R((wi),(k));}while(0)
 S256_R(kw0,0x428a2f98u); S256_R(kw1,0x71374491u); S256_R(kw2,0xb5c0fbcfu); S256_R(kw3,0xe9b5dba5u);
 S256_R(kw4,0x3956c25bu); S256_R(kw5,0x59f111f1u); S256_R(kw6,0x923f82a4u); S256_R(kw7,0xab1c5ed5u);
 S256_R(kw8,0xd807aa98u); S256_R(kw9,0x12835b01u); S256_R(kw10,0x243185beu); S256_R(kw11,0x550c7dc3u);
 S256_R(kw12,0x72be5d74u); S256_R(kw13,0x80deb1feu); S256_R(kw14,0x9bdc06a7u); S256_R(kw15,0xc19bf174u);
 S256_X(kw0,kw14,kw9,kw1,0xe49b69c1u); S256_X(kw1,kw15,kw10,kw2,0xefbe4786u); S256_X(kw2,kw0,kw11,kw3,0x0fc19dc6u); S256_X(kw3,kw1,kw12,kw4,0x240ca1ccu);
 S256_X(kw4,kw2,kw13,kw5,0x2de92c6fu); S256_X(kw5,kw3,kw14,kw6,0x4a7484aau); S256_X(kw6,kw4,kw15,kw7,0x5cb0a9dcu); S256_X(kw7,kw5,kw0,kw8,0x76f988dau);
 S256_X(kw8,kw6,kw1,kw9,0x983e5152u); S256_X(kw9,kw7,kw2,kw10,0xa831c66du); S256_X(kw10,kw8,kw3,kw11,0xb00327c8u); S256_X(kw11,kw9,kw4,kw12,0xbf597fc7u);
 S256_X(kw12,kw10,kw5,kw13,0xc6e00bf3u); S256_X(kw13,kw11,kw6,kw14,0xd5a79147u); S256_X(kw14,kw12,kw7,kw15,0x06ca6351u); S256_X(kw15,kw13,kw8,kw0,0x14292967u);
 S256_X(kw0,kw14,kw9,kw1,0x27b70a85u); S256_X(kw1,kw15,kw10,kw2,0x2e1b2138u); S256_X(kw2,kw0,kw11,kw3,0x4d2c6dfcu); S256_X(kw3,kw1,kw12,kw4,0x53380d13u);
 S256_X(kw4,kw2,kw13,kw5,0x650a7354u); S256_X(kw5,kw3,kw14,kw6,0x766a0abbu); S256_X(kw6,kw4,kw15,kw7,0x81c2c92eu); S256_X(kw7,kw5,kw0,kw8,0x92722c85u);
 S256_X(kw8,kw6,kw1,kw9,0xa2bfe8a1u); S256_X(kw9,kw7,kw2,kw10,0xa81a664bu); S256_X(kw10,kw8,kw3,kw11,0xc24b8b70u); S256_X(kw11,kw9,kw4,kw12,0xc76c51a3u);
 S256_X(kw12,kw10,kw5,kw13,0xd192e819u); S256_X(kw13,kw11,kw6,kw14,0xd6990624u); S256_X(kw14,kw12,kw7,kw15,0xf40e3585u); S256_X(kw15,kw13,kw8,kw0,0x106aa070u);
 S256_X(kw0,kw14,kw9,kw1,0x19a4c116u); S256_X(kw1,kw15,kw10,kw2,0x1e376c08u); S256_X(kw2,kw0,kw11,kw3,0x2748774cu); S256_X(kw3,kw1,kw12,kw4,0x34b0bcb5u);
 S256_X(kw4,kw2,kw13,kw5,0x391c0cb3u); S256_X(kw5,kw3,kw14,kw6,0x4ed8aa4au); S256_X(kw6,kw4,kw15,kw7,0x5b9cca4fu); S256_X(kw7,kw5,kw0,kw8,0x682e6ff3u);
 S256_X(kw8,kw6,kw1,kw9,0x748f82eeu); S256_X(kw9,kw7,kw2,kw10,0x78a5636fu); S256_X(kw10,kw8,kw3,kw11,0x84c87814u); S256_X(kw11,kw9,kw4,kw12,0x8cc70208u);
 S256_X(kw12,kw10,kw5,kw13,0x90befffau); S256_X(kw13,kw11,kw6,kw14,0xa4506cebu); S256_X(kw14,kw12,kw7,kw15,0xbef9a3f7u); S256_X(kw15,kw13,kw8,kw0,0xc67178f2u);
#undef S256_X
#undef S256_R
    g_rng_key0=ka+0x6a09e667u;g_rng_key1=kb+0xbb67ae85u;g_rng_key2=kc+0x3c6ef372u;g_rng_key3=kd+0xa54ff53au;
    g_rng_key4=ke+0x510e527fu;g_rng_key5=kf+0x9b05688cu;g_rng_key6=kg+0x1f83d9abu;g_rng_key7=kh+0x5be0cd19u;
}

/* Exhibited pure-scalar 20-round RFC-8439 ChaCha20-256-CTR (256-bit monotonic counter g_rng_ctr_0..3, 64R SHA-256 rekey every 2^128 calls, 0 arrays, 0 .rodata!) */
LOCAL_NOINLINE blk16_t chacha20_ctr_512(void) {
    u64 c0 = g_rng_ctr_0, c1 = g_rng_ctr_1, c2 = g_rng_ctr_2, c3 = g_rng_ctr_3;
    g_rng_ctr_0 = c0 + 1ULL;
    if (g_rng_ctr_0 == 0ULL) {
        g_rng_ctr_1 = c1 + 1ULL;
        if (g_rng_ctr_1 == 0ULL) {
            g_rng_ctr_2 = c2 + 1ULL;
            if (g_rng_ctr_2 == 0ULL) g_rng_ctr_3 = c3 + 1ULL;
            sha256_derive_chacha_key(g_rng_ctr_2, g_rng_ctr_3);
        }
    }
    u32 s0_ = 0x61707865u, s1_ = 0x3320646eu, s2_ = 0x79622d32u, s3_ = 0x6b206574u;
    u32 s4_ = g_rng_key0,  s5_ = g_rng_key1,  s6_ = g_rng_key2,  s7_ = g_rng_key3;
    u32 s8_ = g_rng_key4,  s9_ = g_rng_key5,  s10 = g_rng_key6,  s11 = g_rng_key7;
    u32 s12 = (u32)(c0),   s13 = (u32)(c0 >> 32u), s14 = (u32)(c1), s15 = (u32)(c1 >> 32u);
    u32 x0 = s0_, x1 = s1_, x2 = s2_, x3 = s3_, x4 = s4_, x5 = s5_, x6 = s6_, x7 = s7_;
    u32 x8 = s8_, x9 = s9_, x10 = s10, x11 = s11, x12 = s12, x13 = s13, x14 = s14, x15 = s15;
#define CC_QR(a, b, c, d) do { \
    (a)=(a)+(b); (d)=(d)^(a); (d)=(((d)<<16u)|((d)>>16u)); \
    (c)=(c)+(d); (b)=(b)^(c); (b)=(((b)<<12u)|((b)>>20u)); \
    (a)=(a)+(b); (d)=(d)^(a); (d)=(((d)<<8u)|((d)>>24u)); \
    (c)=(c)+(d); (b)=(b)^(c); (b)=(((b)<<7u)|((b)>>25u)); \
} while (0)
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
    CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
#undef CC_QR
    blk16_t out;
    out.w[0] = x0 + s0_;  out.w[1] = x1 + s1_;  out.w[2] = x2 + s2_;  out.w[3] = x3 + s3_;
    out.w[4] = x4 + s4_;  out.w[5] = x5 + s5_;  out.w[6] = x6 + s6_;  out.w[7] = x7 + s7_;
    out.w[8] = x8 + s8_;  out.w[9] = x9 + s9_;  out.w[10] = x10 + s10; out.w[11] = x11 + s11;
    out.w[12] = x12 + s12; out.w[13] = x13 + s13; out.w[14] = x14 + s14; out.w[15] = x15 + s15;
    return out;
}

LOCAL_NOINLINE state8_t compress45_reg(state8_t cv, blk16_t blk) {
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
#define R45_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44;
    R45_CSTEP(SHA256_K_16, w16, w14, w9, w1, w0);
    R45_CSTEP(SHA256_K_17, w17, w15, w10, w2, w1);
    R45_CSTEP(SHA256_K_18, w18, w16, w11, w3, w2);
    R45_CSTEP(SHA256_K_19, w19, w17, w12, w4, w3);
    R45_CSTEP(SHA256_K_20, w20, w18, w13, w5, w4);
    R45_CSTEP(SHA256_K_21, w21, w19, w14, w6, w5);
    R45_CSTEP(SHA256_K_22, w22, w20, w15, w7, w6);
    R45_CSTEP(SHA256_K_23, w23, w21, w16, w8, w7);
    R45_CSTEP(SHA256_K_24, w24, w22, w17, w9, w8);
    R45_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
    R45_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10);
    R45_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
    R45_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12);
    R45_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
    R45_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14);
    R45_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
    R45_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16);
    R45_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
    R45_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18);
    R45_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
    R45_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20);
    R45_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
    R45_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22);
    R45_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
    R45_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24);
    R45_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
    R45_CSTEP(SHA256_K_42, w42, w40, w35, w27, w26);
    R45_CSTEP(SHA256_K_43, w43, w41, w36, w28, w27);
    R45_CSTEP(SHA256_K_44, w44, w42, w37, w29, w28);
#undef R45_CSTEP
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1 (v7): CHAMP #04 (C04_br0) 15-STAGE ACYCLIC BITSLICE DFS (ZERO PER-OUTER CAPS!)
 *   + ZERO-LOOPREAD & ZERO-BANKSELECT UNION BANK + SINGLE-WORD EQ14 + COMPLETE 2^32 MULTI-16 R13/R12
 * ========================================================================================== */
typedef struct {
    u32 cEL15, cER15, cAL11, cAR11;
    u32 EL14_cL, EL14_cR, ne17L, ne17R;
    u32 bA10L, bA10R, a1312xL, a1312xR;
    u32 AL12, AR12, EL16, ER16, rhs18;
} r45v7_outer_t;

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
typedef struct {
    u32 n;
    u32 w0, w1, w2, w3, w4, w5, w6, w7;
    u32 w8, w9, w10, w11, w12, w13, w14, w15;
} root16_t;

#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO)     do { u32 _a=(A), _b=(B), _c=(C), _x=_a^_b; (S)=_x^_c; (CO)=(_a&_b)|(_x&_c); } while (0)

/* Exhibited pure 2-input Boolean primitives (every gate count verified 100% bit-exact in KAT!) */
ALWAYS_INLINE u32 bool_bit_flip1(u32 b) { return b ^ 1u; } /*  0g NOT */
ALWAYS_INLINE u32 bool_S0_64(u32 x)     { return S0(x); }  /* 64g pure wire-rot 64-XOR */
ALWAYS_INLINE u32 bool_S1_64(u32 x)     { return S1(x); }  /* 64g pure wire-rot 64-XOR */
ALWAYS_INLINE u32 bool_s0_61(u32 x)     { return s0(x); }  /* 61g pure wire-rot 61-XOR */

/* CIRCUIT_BOOL_TOG: sparse SSA conditional toggle (<= 4 XOR gates, 0 wb!) */
ALWAYS_INLINE u32 bool_cond_tog_0(u32 w, u32 br) { return ((((w ^ (br << 0u)) ^ (br << 2u)) ^ (br << 4u)) ^ (br << 21u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_1(u32 w, u32 br) { return (w ^ (br << 1u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_2(u32 w, u32 br) { return (w ^ (br << 3u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_3(u32 w, u32 br) { return (w ^ (br << 5u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_4(u32 w, u32 br) { return ((((w ^ (br << 6u)) ^ (br << 12u)) ^ (br << 16u)) ^ (br << 23u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_5(u32 w, u32 br) { return (w ^ (br << 7u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_6(u32 w, u32 br) { return (((w ^ (br << 8u)) ^ (br << 20u)) ^ (br << 29u)); } /* 3 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_7(u32 w, u32 br) { return (w ^ (br << 9u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_8(u32 w, u32 br) { return ((((w ^ (br << 10u)) ^ (br << 14u)) ^ (br << 19u)) ^ (br << 31u)); } /* 4 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_9(u32 w, u32 br) { return (w ^ (br << 11u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_10(u32 w, u32 br) { return ((w ^ (br << 13u)) ^ (br << 28u)); } /* 2 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_11(u32 w, u32 br) { return (w ^ (br << 18u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_12(u32 w, u32 br) { return (w ^ (br << 22u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_13(u32 w, u32 br) { return ((w ^ (br << 24u)) ^ (br << 26u)); } /* 2 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_14(u32 w, u32 br) { return (w ^ (br << 30u)); } /* 1 XOR gates */
ALWAYS_INLINE u32 bool_cond_tog_15(u32 w, u32 br) { return (w ^ (br << 3u)); } /* 1 XOR gates */

/* CIRCUIT_BOOL_PRE19: 40g exact shared u19 half-tree (bit 3 quad) */
ALWAYS_INLINE u32 bool_pre19_3(r45v7_outer_t o,u32 cs,u32 w19){u32 u19=(w19>>3u)&1u,be15L=(cs>>0u)&1u,be15R=(cs>>1u)&1u,ba11L=(cs>>2u)&1u,ba11R=(cs>>3u)&1u,be14L=(cs>>4u)&1u,be14R=(cs>>5u)&1u,e15L,e15R,a11L,a11R,e14bL,e14bR;SUB1_32((o.cEL15>>3u)&1u,u19,be15L,e15L,be15L);SUB1_32((o.cER15>>3u)&1u,u19,be15R,e15R,be15R);SUB1_32((o.cAL11>>3u)&1u,u19,ba11L,a11L,ba11L);SUB1_32((o.cAR11>>3u)&1u,u19,ba11R,a11R,ba11R);SUB1_32((o.EL14_cL>>3u)&1u,((o.ne17L>>3u)&1u)&e15L,be14L,e14bL,be14L);SUB1_32((o.EL14_cR>>3u)&1u,((o.ne17R>>3u)&1u)&e15R,be14R,e14bR,be14R);u32 xaL=((o.a1312xL>>3u)&1u)&a11L,xaR=((o.a1312xR>>3u)&1u)&a11R,ar12=(o.AR12>>3u)&1u,al12=(o.AL12>>3u)&1u,er16=(o.ER16>>3u)&1u,el16=(o.EL16>>3u)&1u,mR_a=ar12&a11R,mR_x=ar12^a11R,mL_a=al12&a11L,mL_x=al12^a11L,cR_a=er16&e15R,cL_a=el16&e15L;return(be15L<<0u)|(be15R<<1u)|(ba11L<<2u)|(ba11R<<3u)|(be14L<<4u)|(be14R<<5u)|(e14bL<<6u)|(e14bR<<7u)|(xaL<<8u)|(xaR<<9u)|(mR_a<<10u)|(mR_x<<11u)|(mL_a<<12u)|(mL_x<<13u)|(cR_a<<14u)|(cL_a<<15u);}

/* CIRCUIT_BOOL_POST18: 61g exact u18 half-tree (bit 3 quad) */
ALWAYS_INLINE u32 bool_post18_3(r45v7_outer_t o,u32 cs,u32 pre,u32 w18){u32 u18=(w18>>3u)&1u,e14bL=(pre>>6u)&1u,e14bR=(pre>>7u)&1u,xaL=(pre>>8u)&1u,xaR=(pre>>9u)&1u,mR_a=(pre>>10u)&1u,mR_x=(pre>>11u)&1u,mL_a=(pre>>12u)&1u,mL_x=(pre>>13u)&1u,cR_a=(pre>>14u)&1u,cL_a=(pre>>15u)&1u,bewL=(cs>>6u)&1u,bewR=(cs>>7u)&1u,caL0=(cs>>8u)&1u,caL1=(cs>>9u)&1u,caR0=(cs>>10u)&1u,caR1=(cs>>11u)&1u,c0=(cs>>12u)&1u,c1=(cs>>13u)&1u,c2=(cs>>14u)&1u,e14L,e14R,tL,a10L,tR,a10R;SUB1_32(e14bL,u18,bewL,e14L,bewL);SUB1_32(e14bR,u18,bewR,e14R,bewR);FA_32(e14L,(o.bA10L>>3u)&1u,caL0,tL,caL0);FA_32(tL,xaL,caL1,a10L,caL1);FA_32(e14R,(o.bA10R>>3u)&1u,caR0,tR,caR0);FA_32(tR,xaR,caR1,a10R,caR1);u32 majR=mR_a^(mR_x&a10R),majL=mL_a^(mL_x&a10L),chR=cR_a^((((o.ER16>>3u)&1u)^1u)&e14R),chL=cL_a^((((o.EL16>>3u)&1u)^1u)&e14L),s0_,c0_,s1_,c1_,sc,cc2;FA_32(majR,chL,majL^1u,s0_,c0_);FA_32(s0_,chR^1u,((o.rhs18>>3u)&1u)^1u,s1_,c1_);u32 bok=(c0^s1_)^1u;FA_32(c0_,c1_,c0,sc,cc2);u32 nc0=c1^sc;FA_32(c2,cc2,c1&sc,c1,c2);c0=nc0;return(pre&0x3Fu)|(bewL<<6u)|(bewR<<7u)|(caL0<<8u)|(caL1<<9u)|(caR0<<10u)|(caR1<<11u)|(c0<<12u)|(c1<<13u)|(c2<<14u)|(bok<<15u);}

/* CIRCUIT_BOOL_SLICE1_V3: 101g exact full 1-bit carry-save slice (bits 0..31 except 3) */
ALWAYS_INLINE u32 bool_slice1_v3_core(u32 u18,u32 u19,u32 cs,u32 cEL15,u32 cER15,u32 cAL11,u32 cAR11,u32 EL14L,u32 EL14R,u32 ne17L,u32 ne17R,u32 bA10L,u32 bA10R,u32 axL,u32 axR,u32 ar12,u32 al12,u32 er16,u32 el16,u32 rhs){u32 be15L=(cs>>0u)&1u,be15R=(cs>>1u)&1u,ba11L=(cs>>2u)&1u,ba11R=(cs>>3u)&1u,be14L=(cs>>4u)&1u,be14R=(cs>>5u)&1u,bewL=(cs>>6u)&1u,bewR=(cs>>7u)&1u,caL0=(cs>>8u)&1u,caL1=(cs>>9u)&1u,caR0=(cs>>10u)&1u,caR1=(cs>>11u)&1u,c0=(cs>>12u)&1u,c1=(cs>>13u)&1u,c2=(cs>>14u)&1u,e15L,e15R,a11L,a11R,e14bL,e14bR,e14L,e14R;SUB1_32(cEL15,u19,be15L,e15L,be15L);SUB1_32(cER15,u19,be15R,e15R,be15R);SUB1_32(cAL11,u19,ba11L,a11L,ba11L);SUB1_32(cAR11,u19,ba11R,a11R,ba11R);SUB1_32(EL14L,ne17L&e15L,be14L,e14bL,be14L);SUB1_32(EL14R,ne17R&e15R,be14R,e14bR,be14R);SUB1_32(e14bL,u18,bewL,e14L,bewL);SUB1_32(e14bR,u18,bewR,e14R,bewR);u32 tL,a10L,tR,a10R;FA_32(e14L,bA10L,caL0,tL,caL0);FA_32(tL,axL&a11L,caL1,a10L,caL1);FA_32(e14R,bA10R,caR0,tR,caR0);FA_32(tR,axR&a11R,caR1,a10R,caR1);u32 majR=(ar12&a11R)^((ar12^a11R)&a10R),majL=(al12&a11L)^((al12^a11L)&a10L),chR=(er16&e15R)^((er16^1u)&e14R),chL=(el16&e15L)^((el16^1u)&e14L),s0_,c0_,s1_,c1_,sc,cc2;FA_32(majR,chL,majL^1u,s0_,c0_);FA_32(s0_,chR^1u,rhs^1u,s1_,c1_);u32 bok=(c0^s1_)^1u;FA_32(c0_,c1_,c0,sc,cc2);u32 nc0=c1^sc;FA_32(c2,cc2,c1&sc,c1,c2);c0=nc0;return(be15L<<0u)|(be15R<<1u)|(ba11L<<2u)|(ba11R<<3u)|(be14L<<4u)|(be14R<<5u)|(bewL<<6u)|(bewR<<7u)|(caL0<<8u)|(caL1<<9u)|(caR0<<10u)|(caR1<<11u)|(c0<<12u)|(c1<<13u)|(c2<<14u)|(bok<<15u);}
ALWAYS_INLINE u32 bool_slice1_v3_0(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>0u)&1u,(w19>>0u)&1u,cs,(o.cEL15>>0u)&1u,(o.cER15>>0u)&1u,(o.cAL11>>0u)&1u,(o.cAR11>>0u)&1u,(o.EL14_cL>>0u)&1u,(o.EL14_cR>>0u)&1u,(o.ne17L>>0u)&1u,(o.ne17R>>0u)&1u,(o.bA10L>>0u)&1u,(o.bA10R>>0u)&1u,(o.a1312xL>>0u)&1u,(o.a1312xR>>0u)&1u,(o.AR12>>0u)&1u,(o.AL12>>0u)&1u,(o.ER16>>0u)&1u,(o.EL16>>0u)&1u,(o.rhs18>>0u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_1(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>1u)&1u,(w19>>1u)&1u,cs,(o.cEL15>>1u)&1u,(o.cER15>>1u)&1u,(o.cAL11>>1u)&1u,(o.cAR11>>1u)&1u,(o.EL14_cL>>1u)&1u,(o.EL14_cR>>1u)&1u,(o.ne17L>>1u)&1u,(o.ne17R>>1u)&1u,(o.bA10L>>1u)&1u,(o.bA10R>>1u)&1u,(o.a1312xL>>1u)&1u,(o.a1312xR>>1u)&1u,(o.AR12>>1u)&1u,(o.AL12>>1u)&1u,(o.ER16>>1u)&1u,(o.EL16>>1u)&1u,(o.rhs18>>1u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_2(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>2u)&1u,(w19>>2u)&1u,cs,(o.cEL15>>2u)&1u,(o.cER15>>2u)&1u,(o.cAL11>>2u)&1u,(o.cAR11>>2u)&1u,(o.EL14_cL>>2u)&1u,(o.EL14_cR>>2u)&1u,(o.ne17L>>2u)&1u,(o.ne17R>>2u)&1u,(o.bA10L>>2u)&1u,(o.bA10R>>2u)&1u,(o.a1312xL>>2u)&1u,(o.a1312xR>>2u)&1u,(o.AR12>>2u)&1u,(o.AL12>>2u)&1u,(o.ER16>>2u)&1u,(o.EL16>>2u)&1u,(o.rhs18>>2u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_4(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>4u)&1u,(w19>>4u)&1u,cs,(o.cEL15>>4u)&1u,(o.cER15>>4u)&1u,(o.cAL11>>4u)&1u,(o.cAR11>>4u)&1u,(o.EL14_cL>>4u)&1u,(o.EL14_cR>>4u)&1u,(o.ne17L>>4u)&1u,(o.ne17R>>4u)&1u,(o.bA10L>>4u)&1u,(o.bA10R>>4u)&1u,(o.a1312xL>>4u)&1u,(o.a1312xR>>4u)&1u,(o.AR12>>4u)&1u,(o.AL12>>4u)&1u,(o.ER16>>4u)&1u,(o.EL16>>4u)&1u,(o.rhs18>>4u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_5(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>5u)&1u,(w19>>5u)&1u,cs,(o.cEL15>>5u)&1u,(o.cER15>>5u)&1u,(o.cAL11>>5u)&1u,(o.cAR11>>5u)&1u,(o.EL14_cL>>5u)&1u,(o.EL14_cR>>5u)&1u,(o.ne17L>>5u)&1u,(o.ne17R>>5u)&1u,(o.bA10L>>5u)&1u,(o.bA10R>>5u)&1u,(o.a1312xL>>5u)&1u,(o.a1312xR>>5u)&1u,(o.AR12>>5u)&1u,(o.AL12>>5u)&1u,(o.ER16>>5u)&1u,(o.EL16>>5u)&1u,(o.rhs18>>5u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_6(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>6u)&1u,(w19>>6u)&1u,cs,(o.cEL15>>6u)&1u,(o.cER15>>6u)&1u,(o.cAL11>>6u)&1u,(o.cAR11>>6u)&1u,(o.EL14_cL>>6u)&1u,(o.EL14_cR>>6u)&1u,(o.ne17L>>6u)&1u,(o.ne17R>>6u)&1u,(o.bA10L>>6u)&1u,(o.bA10R>>6u)&1u,(o.a1312xL>>6u)&1u,(o.a1312xR>>6u)&1u,(o.AR12>>6u)&1u,(o.AL12>>6u)&1u,(o.ER16>>6u)&1u,(o.EL16>>6u)&1u,(o.rhs18>>6u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_7(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>7u)&1u,(w19>>7u)&1u,cs,(o.cEL15>>7u)&1u,(o.cER15>>7u)&1u,(o.cAL11>>7u)&1u,(o.cAR11>>7u)&1u,(o.EL14_cL>>7u)&1u,(o.EL14_cR>>7u)&1u,(o.ne17L>>7u)&1u,(o.ne17R>>7u)&1u,(o.bA10L>>7u)&1u,(o.bA10R>>7u)&1u,(o.a1312xL>>7u)&1u,(o.a1312xR>>7u)&1u,(o.AR12>>7u)&1u,(o.AL12>>7u)&1u,(o.ER16>>7u)&1u,(o.EL16>>7u)&1u,(o.rhs18>>7u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_8(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>8u)&1u,(w19>>8u)&1u,cs,(o.cEL15>>8u)&1u,(o.cER15>>8u)&1u,(o.cAL11>>8u)&1u,(o.cAR11>>8u)&1u,(o.EL14_cL>>8u)&1u,(o.EL14_cR>>8u)&1u,(o.ne17L>>8u)&1u,(o.ne17R>>8u)&1u,(o.bA10L>>8u)&1u,(o.bA10R>>8u)&1u,(o.a1312xL>>8u)&1u,(o.a1312xR>>8u)&1u,(o.AR12>>8u)&1u,(o.AL12>>8u)&1u,(o.ER16>>8u)&1u,(o.EL16>>8u)&1u,(o.rhs18>>8u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_9(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>9u)&1u,(w19>>9u)&1u,cs,(o.cEL15>>9u)&1u,(o.cER15>>9u)&1u,(o.cAL11>>9u)&1u,(o.cAR11>>9u)&1u,(o.EL14_cL>>9u)&1u,(o.EL14_cR>>9u)&1u,(o.ne17L>>9u)&1u,(o.ne17R>>9u)&1u,(o.bA10L>>9u)&1u,(o.bA10R>>9u)&1u,(o.a1312xL>>9u)&1u,(o.a1312xR>>9u)&1u,(o.AR12>>9u)&1u,(o.AL12>>9u)&1u,(o.ER16>>9u)&1u,(o.EL16>>9u)&1u,(o.rhs18>>9u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_10(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>10u)&1u,(w19>>10u)&1u,cs,(o.cEL15>>10u)&1u,(o.cER15>>10u)&1u,(o.cAL11>>10u)&1u,(o.cAR11>>10u)&1u,(o.EL14_cL>>10u)&1u,(o.EL14_cR>>10u)&1u,(o.ne17L>>10u)&1u,(o.ne17R>>10u)&1u,(o.bA10L>>10u)&1u,(o.bA10R>>10u)&1u,(o.a1312xL>>10u)&1u,(o.a1312xR>>10u)&1u,(o.AR12>>10u)&1u,(o.AL12>>10u)&1u,(o.ER16>>10u)&1u,(o.EL16>>10u)&1u,(o.rhs18>>10u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_11(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>11u)&1u,(w19>>11u)&1u,cs,(o.cEL15>>11u)&1u,(o.cER15>>11u)&1u,(o.cAL11>>11u)&1u,(o.cAR11>>11u)&1u,(o.EL14_cL>>11u)&1u,(o.EL14_cR>>11u)&1u,(o.ne17L>>11u)&1u,(o.ne17R>>11u)&1u,(o.bA10L>>11u)&1u,(o.bA10R>>11u)&1u,(o.a1312xL>>11u)&1u,(o.a1312xR>>11u)&1u,(o.AR12>>11u)&1u,(o.AL12>>11u)&1u,(o.ER16>>11u)&1u,(o.EL16>>11u)&1u,(o.rhs18>>11u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_12(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>12u)&1u,(w19>>12u)&1u,cs,(o.cEL15>>12u)&1u,(o.cER15>>12u)&1u,(o.cAL11>>12u)&1u,(o.cAR11>>12u)&1u,(o.EL14_cL>>12u)&1u,(o.EL14_cR>>12u)&1u,(o.ne17L>>12u)&1u,(o.ne17R>>12u)&1u,(o.bA10L>>12u)&1u,(o.bA10R>>12u)&1u,(o.a1312xL>>12u)&1u,(o.a1312xR>>12u)&1u,(o.AR12>>12u)&1u,(o.AL12>>12u)&1u,(o.ER16>>12u)&1u,(o.EL16>>12u)&1u,(o.rhs18>>12u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_13(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>13u)&1u,(w19>>13u)&1u,cs,(o.cEL15>>13u)&1u,(o.cER15>>13u)&1u,(o.cAL11>>13u)&1u,(o.cAR11>>13u)&1u,(o.EL14_cL>>13u)&1u,(o.EL14_cR>>13u)&1u,(o.ne17L>>13u)&1u,(o.ne17R>>13u)&1u,(o.bA10L>>13u)&1u,(o.bA10R>>13u)&1u,(o.a1312xL>>13u)&1u,(o.a1312xR>>13u)&1u,(o.AR12>>13u)&1u,(o.AL12>>13u)&1u,(o.ER16>>13u)&1u,(o.EL16>>13u)&1u,(o.rhs18>>13u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_14(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>14u)&1u,(w19>>14u)&1u,cs,(o.cEL15>>14u)&1u,(o.cER15>>14u)&1u,(o.cAL11>>14u)&1u,(o.cAR11>>14u)&1u,(o.EL14_cL>>14u)&1u,(o.EL14_cR>>14u)&1u,(o.ne17L>>14u)&1u,(o.ne17R>>14u)&1u,(o.bA10L>>14u)&1u,(o.bA10R>>14u)&1u,(o.a1312xL>>14u)&1u,(o.a1312xR>>14u)&1u,(o.AR12>>14u)&1u,(o.AL12>>14u)&1u,(o.ER16>>14u)&1u,(o.EL16>>14u)&1u,(o.rhs18>>14u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_15(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>15u)&1u,(w19>>15u)&1u,cs,(o.cEL15>>15u)&1u,(o.cER15>>15u)&1u,(o.cAL11>>15u)&1u,(o.cAR11>>15u)&1u,(o.EL14_cL>>15u)&1u,(o.EL14_cR>>15u)&1u,(o.ne17L>>15u)&1u,(o.ne17R>>15u)&1u,(o.bA10L>>15u)&1u,(o.bA10R>>15u)&1u,(o.a1312xL>>15u)&1u,(o.a1312xR>>15u)&1u,(o.AR12>>15u)&1u,(o.AL12>>15u)&1u,(o.ER16>>15u)&1u,(o.EL16>>15u)&1u,(o.rhs18>>15u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_16(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>16u)&1u,(w19>>16u)&1u,cs,(o.cEL15>>16u)&1u,(o.cER15>>16u)&1u,(o.cAL11>>16u)&1u,(o.cAR11>>16u)&1u,(o.EL14_cL>>16u)&1u,(o.EL14_cR>>16u)&1u,(o.ne17L>>16u)&1u,(o.ne17R>>16u)&1u,(o.bA10L>>16u)&1u,(o.bA10R>>16u)&1u,(o.a1312xL>>16u)&1u,(o.a1312xR>>16u)&1u,(o.AR12>>16u)&1u,(o.AL12>>16u)&1u,(o.ER16>>16u)&1u,(o.EL16>>16u)&1u,(o.rhs18>>16u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_17(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>17u)&1u,(w19>>17u)&1u,cs,(o.cEL15>>17u)&1u,(o.cER15>>17u)&1u,(o.cAL11>>17u)&1u,(o.cAR11>>17u)&1u,(o.EL14_cL>>17u)&1u,(o.EL14_cR>>17u)&1u,(o.ne17L>>17u)&1u,(o.ne17R>>17u)&1u,(o.bA10L>>17u)&1u,(o.bA10R>>17u)&1u,(o.a1312xL>>17u)&1u,(o.a1312xR>>17u)&1u,(o.AR12>>17u)&1u,(o.AL12>>17u)&1u,(o.ER16>>17u)&1u,(o.EL16>>17u)&1u,(o.rhs18>>17u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_18(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>18u)&1u,(w19>>18u)&1u,cs,(o.cEL15>>18u)&1u,(o.cER15>>18u)&1u,(o.cAL11>>18u)&1u,(o.cAR11>>18u)&1u,(o.EL14_cL>>18u)&1u,(o.EL14_cR>>18u)&1u,(o.ne17L>>18u)&1u,(o.ne17R>>18u)&1u,(o.bA10L>>18u)&1u,(o.bA10R>>18u)&1u,(o.a1312xL>>18u)&1u,(o.a1312xR>>18u)&1u,(o.AR12>>18u)&1u,(o.AL12>>18u)&1u,(o.ER16>>18u)&1u,(o.EL16>>18u)&1u,(o.rhs18>>18u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_19(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>19u)&1u,(w19>>19u)&1u,cs,(o.cEL15>>19u)&1u,(o.cER15>>19u)&1u,(o.cAL11>>19u)&1u,(o.cAR11>>19u)&1u,(o.EL14_cL>>19u)&1u,(o.EL14_cR>>19u)&1u,(o.ne17L>>19u)&1u,(o.ne17R>>19u)&1u,(o.bA10L>>19u)&1u,(o.bA10R>>19u)&1u,(o.a1312xL>>19u)&1u,(o.a1312xR>>19u)&1u,(o.AR12>>19u)&1u,(o.AL12>>19u)&1u,(o.ER16>>19u)&1u,(o.EL16>>19u)&1u,(o.rhs18>>19u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_20(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>20u)&1u,(w19>>20u)&1u,cs,(o.cEL15>>20u)&1u,(o.cER15>>20u)&1u,(o.cAL11>>20u)&1u,(o.cAR11>>20u)&1u,(o.EL14_cL>>20u)&1u,(o.EL14_cR>>20u)&1u,(o.ne17L>>20u)&1u,(o.ne17R>>20u)&1u,(o.bA10L>>20u)&1u,(o.bA10R>>20u)&1u,(o.a1312xL>>20u)&1u,(o.a1312xR>>20u)&1u,(o.AR12>>20u)&1u,(o.AL12>>20u)&1u,(o.ER16>>20u)&1u,(o.EL16>>20u)&1u,(o.rhs18>>20u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_21(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>21u)&1u,(w19>>21u)&1u,cs,(o.cEL15>>21u)&1u,(o.cER15>>21u)&1u,(o.cAL11>>21u)&1u,(o.cAR11>>21u)&1u,(o.EL14_cL>>21u)&1u,(o.EL14_cR>>21u)&1u,(o.ne17L>>21u)&1u,(o.ne17R>>21u)&1u,(o.bA10L>>21u)&1u,(o.bA10R>>21u)&1u,(o.a1312xL>>21u)&1u,(o.a1312xR>>21u)&1u,(o.AR12>>21u)&1u,(o.AL12>>21u)&1u,(o.ER16>>21u)&1u,(o.EL16>>21u)&1u,(o.rhs18>>21u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_22(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>22u)&1u,(w19>>22u)&1u,cs,(o.cEL15>>22u)&1u,(o.cER15>>22u)&1u,(o.cAL11>>22u)&1u,(o.cAR11>>22u)&1u,(o.EL14_cL>>22u)&1u,(o.EL14_cR>>22u)&1u,(o.ne17L>>22u)&1u,(o.ne17R>>22u)&1u,(o.bA10L>>22u)&1u,(o.bA10R>>22u)&1u,(o.a1312xL>>22u)&1u,(o.a1312xR>>22u)&1u,(o.AR12>>22u)&1u,(o.AL12>>22u)&1u,(o.ER16>>22u)&1u,(o.EL16>>22u)&1u,(o.rhs18>>22u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_23(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>23u)&1u,(w19>>23u)&1u,cs,(o.cEL15>>23u)&1u,(o.cER15>>23u)&1u,(o.cAL11>>23u)&1u,(o.cAR11>>23u)&1u,(o.EL14_cL>>23u)&1u,(o.EL14_cR>>23u)&1u,(o.ne17L>>23u)&1u,(o.ne17R>>23u)&1u,(o.bA10L>>23u)&1u,(o.bA10R>>23u)&1u,(o.a1312xL>>23u)&1u,(o.a1312xR>>23u)&1u,(o.AR12>>23u)&1u,(o.AL12>>23u)&1u,(o.ER16>>23u)&1u,(o.EL16>>23u)&1u,(o.rhs18>>23u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_24(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>24u)&1u,(w19>>24u)&1u,cs,(o.cEL15>>24u)&1u,(o.cER15>>24u)&1u,(o.cAL11>>24u)&1u,(o.cAR11>>24u)&1u,(o.EL14_cL>>24u)&1u,(o.EL14_cR>>24u)&1u,(o.ne17L>>24u)&1u,(o.ne17R>>24u)&1u,(o.bA10L>>24u)&1u,(o.bA10R>>24u)&1u,(o.a1312xL>>24u)&1u,(o.a1312xR>>24u)&1u,(o.AR12>>24u)&1u,(o.AL12>>24u)&1u,(o.ER16>>24u)&1u,(o.EL16>>24u)&1u,(o.rhs18>>24u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_25(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>25u)&1u,(w19>>25u)&1u,cs,(o.cEL15>>25u)&1u,(o.cER15>>25u)&1u,(o.cAL11>>25u)&1u,(o.cAR11>>25u)&1u,(o.EL14_cL>>25u)&1u,(o.EL14_cR>>25u)&1u,(o.ne17L>>25u)&1u,(o.ne17R>>25u)&1u,(o.bA10L>>25u)&1u,(o.bA10R>>25u)&1u,(o.a1312xL>>25u)&1u,(o.a1312xR>>25u)&1u,(o.AR12>>25u)&1u,(o.AL12>>25u)&1u,(o.ER16>>25u)&1u,(o.EL16>>25u)&1u,(o.rhs18>>25u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_26(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>26u)&1u,(w19>>26u)&1u,cs,(o.cEL15>>26u)&1u,(o.cER15>>26u)&1u,(o.cAL11>>26u)&1u,(o.cAR11>>26u)&1u,(o.EL14_cL>>26u)&1u,(o.EL14_cR>>26u)&1u,(o.ne17L>>26u)&1u,(o.ne17R>>26u)&1u,(o.bA10L>>26u)&1u,(o.bA10R>>26u)&1u,(o.a1312xL>>26u)&1u,(o.a1312xR>>26u)&1u,(o.AR12>>26u)&1u,(o.AL12>>26u)&1u,(o.ER16>>26u)&1u,(o.EL16>>26u)&1u,(o.rhs18>>26u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_27(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>27u)&1u,(w19>>27u)&1u,cs,(o.cEL15>>27u)&1u,(o.cER15>>27u)&1u,(o.cAL11>>27u)&1u,(o.cAR11>>27u)&1u,(o.EL14_cL>>27u)&1u,(o.EL14_cR>>27u)&1u,(o.ne17L>>27u)&1u,(o.ne17R>>27u)&1u,(o.bA10L>>27u)&1u,(o.bA10R>>27u)&1u,(o.a1312xL>>27u)&1u,(o.a1312xR>>27u)&1u,(o.AR12>>27u)&1u,(o.AL12>>27u)&1u,(o.ER16>>27u)&1u,(o.EL16>>27u)&1u,(o.rhs18>>27u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_28(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>28u)&1u,(w19>>28u)&1u,cs,(o.cEL15>>28u)&1u,(o.cER15>>28u)&1u,(o.cAL11>>28u)&1u,(o.cAR11>>28u)&1u,(o.EL14_cL>>28u)&1u,(o.EL14_cR>>28u)&1u,(o.ne17L>>28u)&1u,(o.ne17R>>28u)&1u,(o.bA10L>>28u)&1u,(o.bA10R>>28u)&1u,(o.a1312xL>>28u)&1u,(o.a1312xR>>28u)&1u,(o.AR12>>28u)&1u,(o.AL12>>28u)&1u,(o.ER16>>28u)&1u,(o.EL16>>28u)&1u,(o.rhs18>>28u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_29(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>29u)&1u,(w19>>29u)&1u,cs,(o.cEL15>>29u)&1u,(o.cER15>>29u)&1u,(o.cAL11>>29u)&1u,(o.cAR11>>29u)&1u,(o.EL14_cL>>29u)&1u,(o.EL14_cR>>29u)&1u,(o.ne17L>>29u)&1u,(o.ne17R>>29u)&1u,(o.bA10L>>29u)&1u,(o.bA10R>>29u)&1u,(o.a1312xL>>29u)&1u,(o.a1312xR>>29u)&1u,(o.AR12>>29u)&1u,(o.AL12>>29u)&1u,(o.ER16>>29u)&1u,(o.EL16>>29u)&1u,(o.rhs18>>29u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_30(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>30u)&1u,(w19>>30u)&1u,cs,(o.cEL15>>30u)&1u,(o.cER15>>30u)&1u,(o.cAL11>>30u)&1u,(o.cAR11>>30u)&1u,(o.EL14_cL>>30u)&1u,(o.EL14_cR>>30u)&1u,(o.ne17L>>30u)&1u,(o.ne17R>>30u)&1u,(o.bA10L>>30u)&1u,(o.bA10R>>30u)&1u,(o.a1312xL>>30u)&1u,(o.a1312xR>>30u)&1u,(o.AR12>>30u)&1u,(o.AL12>>30u)&1u,(o.ER16>>30u)&1u,(o.EL16>>30u)&1u,(o.rhs18>>30u)&1u);}
ALWAYS_INLINE u32 bool_slice1_v3_31(r45v7_outer_t o,u32 cs,u32 w18,u32 w19){return bool_slice1_v3_core((w18>>31u)&1u,(w19>>31u)&1u,cs,(o.cEL15>>31u)&1u,(o.cER15>>31u)&1u,(o.cAL11>>31u)&1u,(o.cAR11>>31u)&1u,(o.EL14_cL>>31u)&1u,(o.EL14_cR>>31u)&1u,(o.ne17L>>31u)&1u,(o.ne17R>>31u)&1u,(o.bA10L>>31u)&1u,(o.bA10R>>31u)&1u,(o.a1312xL>>31u)&1u,(o.a1312xR>>31u)&1u,(o.AR12>>31u)&1u,(o.AL12>>31u)&1u,(o.ER16>>31u)&1u,(o.EL16>>31u)&1u,(o.rhs18>>31u)&1u);}

#undef SUB1_32
#undef FA_32

/* Pure u32/u64 BitWave SWAR forward & backward adjoint steps (for eq17, eq16, eq15) */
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

/* Constant-shift pure-u32/u64 SWAR + exact adjoint multi-root extractor writing into single union bank g_r_union[bank_off + cnt] (K_f=3: fmode=17u, 16u, 15u; ZERO bank selection!) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 bank_off, u32 out_cap, u32 d_max, u32 max_iters) {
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
        if (fmode == 17u) {
            if (g_sub_ext17_iters >= P1_SUB_CAP_EXT17) return 0u;
            g_sub_ext17_iters = g_sub_ext17_iters + 1ULL;
        }
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 17u) {
                ok = (((ds0_add(w, R45_DW17) - R45_C17) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 16u) {
                ok = (((ds0_add(w, R45_DW16) + R45_DW15) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 15u) {
                ok = (((ds0_add(w, R45_DW15) + R45_DW14 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) { g_r_union[bank_off + cnt].v = w; cnt++; }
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

/* Exact zero-RAM complete 2^32 loop-capped multi-16 solver for pure-CH + ds0-fiber (K_f=2: r=13, 12; ZERO mult13/mult12 clustering!) */
LOCAL_NOINLINE root16_t find_rch_multi16(u32 er_a, u32 er_b, u32 el_a, u32 el_b, u32 cer_md, u32 cel,
                                         u32 rhs, u32 dW, u32 ytgt) {
    root16_t res = {0u, 0u,0u,0u,0u, 0u,0u,0u,0u, 0u,0u,0u,0u, 0u,0u,0u,0u};
    u32 ec1 = el_a & el_b, ee1 = ~el_a, ec2 = er_a & er_b, ee2 = ~er_a;
    u32 w = 0u;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 c1 = ec1 ^ (ee1 & (cel - w));
            u32 c2 = ec2 ^ (ee2 & (cer_md - w));
            if ((c2 - c1) == rhs && ((ds0_add(w, dW) - ytgt) & P1_FIBER_MASK) == 0u) {
                if (res.n == 0u) res.w0 = w;
                if (res.n == 1u) res.w1 = w;
                if (res.n == 2u) res.w2 = w;
                if (res.n == 3u) res.w3 = w;
                if (res.n == 4u) res.w4 = w;
                if (res.n == 5u) res.w5 = w;
                if (res.n == 6u) res.w6 = w;
                if (res.n == 7u) res.w7 = w;
                if (res.n == 8u) res.w8 = w;
                if (res.n == 9u) res.w9 = w;
                if (res.n == 10u) res.w10 = w;
                if (res.n == 11u) res.w11 = w;
                if (res.n == 12u) res.w12 = w;
                if (res.n == 13u) res.w13 = w;
                if (res.n == 14u) res.w14 = w;
                if (res.n == 15u) res.w15 = w;
                res.n = res.n + 1u;
                if (res.n >= 16u) return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact zero-RAM complete 2^32 loop-capped 1-root solver for pure-CH + ds0-fiber (K_f=1: r=11) */
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a, u32 er_b, u32 el_a, u32 el_b, u32 cer_md, u32 cel,
                                      u32 rhs, u32 dW, u32 ytgt) {
    root1_t res = {0u, 0u};
    u32 ec1 = el_a & el_b, ee1 = ~el_a, ec2 = er_a & er_b, ee2 = ~er_a;
    u32 w = 0u;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 c1 = ec1 ^ (ee1 & (cel - w));
            u32 c2 = ec2 ^ (ee2 & (cer_md - w));
            if ((c2 - c1) == rhs && ((ds0_add(w, dW) - ytgt) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w; return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact zero-RAM complete 2^32 loop-capped witness scan for ZERO-STATE-EQ W[10] in F_10(d10, g_p0_t10) (K_f=1) */
LOCAL_NOINLINE root1_t find_f10_wit(u32 d10, u32 tgt) {
    root1_t res = {0u, 0u};
    u32 w = 0u;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        for (u32 lo = 0u; lo < 65536u; lo++) {
            if (((ds0_add(w, d10) - tgt) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w; return res;
            }
            w++;
        }
    }
    return res;
}

/* Exact R=45 v7 CHAMP #04 Phase-1 core verifier (r=9..21 -> S_22 in 25b-CG CORE_b31, W[0..31] FIPS-180-4 exact!) */
LOCAL_NOINLINE u32 verify_phase1_core_r45(const u32 S9[8], const u32 WL[16], const u32 WR[16],
                                          u32 w16_core, u32 w17_core, u32 w18_core, u32 w19_core) {
    u32 L[8], R[8];
    L[0]=S9[0]; L[1]=S9[1]; L[2]=S9[2]; L[3]=S9[3]; L[4]=S9[4]; L[5]=S9[5]; L[6]=S9[6]; L[7]=S9[7];
    R[0]=S9[0]; R[1]=S9[1]; R[2]=S9[2]; R[3]=S9[3]; R[4]=S9[4]; R[5]=S9[5]; R[6]=S9[6]; R[7]=S9[7];
#define V45_STEP(kval, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
    } while (0)
    V45_STEP(SHA256_K_9,  WL[9],  WR[9]);  V45_STEP(SHA256_K_10, WL[10], WR[10]); V45_STEP(SHA256_K_11, WL[11], WR[11]);
    V45_STEP(SHA256_K_12, WL[12], WR[12]); V45_STEP(SHA256_K_13, WL[13], WR[13]); V45_STEP(SHA256_K_14, WL[14], WR[14]);
    V45_STEP(SHA256_K_15, WL[15], WR[15]);
    V45_STEP(SHA256_K_16, w16_core,    w16_core    + R45_DW16);
    V45_STEP(SHA256_K_17, w17_core,    w17_core    + R45_DW17);
    V45_STEP(SHA256_K_18, w18_core,    w18_core    + R45_DW18);
    V45_STEP(SHA256_K_19, w19_core,    w19_core    + R45_DW19);
    g_p1_L20_0 = L[0]; g_p1_L20_1 = L[1]; g_p1_L20_2 = L[2]; g_p1_L20_3 = L[3];
    g_p1_L20_4 = L[4]; g_p1_L20_5 = L[5]; g_p1_L20_6 = L[6]; g_p1_L20_7 = L[7];
    V45_STEP(SHA256_K_20, R45_W20_L,   R45_W20_L   + R45_DW20);
    V45_STEP(SHA256_K_21, R45_W21_REF, R45_W21_REF + B31_DK);
#undef V45_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A20) ^ CORE_A1_20) | ((R[2] & CORE_M_A20) ^ CORE_A2_20) | ((L[2] ^ R[2]) ^ CORE_M_A20);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E21) ^ CORE_E1_21) | ((R[5] & CORE_M_E21) ^ CORE_E2_21) | ((L[5] ^ R[5]) ^ CORE_M_E21);
    bad |= ((L[6] & CORE_M_E20) ^ CORE_E1_20) | ((R[6] & CORE_M_E20) ^ CORE_E2_20) | ((L[6] ^ R[6]) ^ CORE_M_E20);
    bad |= ((L[7] - R[7]) ^ CORE_DE19);
    bad |= ((L[0] - R45_W21_REF) ^ RING_CA) | ((L[4] - R45_W21_REF) ^ RING_CE);
    bad |= ((L[1] & CG25_MASK_U0) ^ CG25_VAL_U0) | ((L[5] & CG25_MASK_U2) ^ CG25_VAL_U2);
    bad |= ((R[7] & CG25_MASK_U4) ^ CG25_MASK_U4);
    if (bad != 0u) return 0u;

    u32 w22 = 0x11111111u, w23 = 0x22222222u, w24 = 0x33333333u;
    u32 w8 = w24         - s1(w22)        - w17_core - s0(WL[9]);
    u32 w7 = w23         - s1(R45_W21_REF)- w16_core - s0(w8);
    u32 w6 = w22         - s1(R45_W20_L)  - WL[15]   - s0(w7);
    u32 w5 = R45_W21_REF - s1(w19_core)   - WL[14]   - s0(w6);
    u32 w4 = R45_W20_L   - s1(w18_core)   - WL[13]   - s0(w5);
    u32 w3 = w19_core    - s1(w17_core)   - WL[12]   - s0(w4);
    u32 w2 = w18_core    - s1(w16_core)   - WL[11]   - s0(w3);
    u32 w1 = w17_core    - s1(WL[15])     - WL[10]   - s0(w2);
    u32 w0 = w16_core    - s1(WL[14])     - WL[9]    - s0(w1);
    u32 ML[32], MR[32];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
    ML[4]=w4; MR[4]=w4; ML[5]=w5; MR[5]=w5; ML[6]=w6; MR[6]=w6; ML[7]=w7; MR[7]=w7;
    ML[8]=w8; MR[8]=w8;
    ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11];
    ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14];
    ML[15]=WL[15]; MR[15]=WR[15];
    ML[16] = s1(ML[14]) + ML[9]  + s0(ML[1])  + ML[0];  MR[16] = s1(MR[14]) + MR[9]  + s0(MR[1])  + MR[0];
    ML[17] = s1(ML[15]) + ML[10] + s0(ML[2])  + ML[1];  MR[17] = s1(MR[15]) + MR[10] + s0(MR[2])  + MR[1];
    ML[18] = s1(ML[16]) + ML[11] + s0(ML[3])  + ML[2];  MR[18] = s1(MR[16]) + MR[11] + s0(MR[3])  + MR[2];
    ML[19] = s1(ML[17]) + ML[12] + s0(ML[4])  + ML[3];  MR[19] = s1(MR[17]) + MR[12] + s0(MR[4])  + MR[3];
    ML[20] = s1(ML[18]) + ML[13] + s0(ML[5])  + ML[4];  MR[20] = s1(MR[18]) + MR[13] + s0(MR[5])  + MR[4];
    ML[21] = s1(ML[19]) + ML[14] + s0(ML[6])  + ML[5];  MR[21] = s1(MR[19]) + MR[14] + s0(MR[6])  + MR[5];
    ML[22] = s1(ML[20]) + ML[15] + s0(ML[7])  + ML[6];  MR[22] = s1(MR[20]) + MR[15] + s0(MR[7])  + MR[6];
    ML[23] = s1(ML[21]) + ML[16] + s0(ML[8])  + ML[7];  MR[23] = s1(MR[21]) + MR[16] + s0(MR[8])  + MR[7];
    ML[24] = s1(ML[22]) + ML[17] + s0(ML[9])  + ML[8];  MR[24] = s1(MR[22]) + MR[17] + s0(MR[9])  + MR[8];
    ML[25] = s1(ML[23]) + ML[18] + s0(ML[10]) + ML[9];  MR[25] = s1(MR[23]) + MR[18] + s0(MR[10]) + MR[9];
    ML[26] = s1(ML[24]) + ML[19] + s0(ML[11]) + ML[10]; MR[26] = s1(MR[24]) + MR[19] + s0(MR[11]) + MR[10];
    ML[27] = s1(ML[25]) + ML[20] + s0(ML[12]) + ML[11]; MR[27] = s1(MR[25]) + MR[20] + s0(MR[12]) + MR[11];
    ML[28] = s1(ML[26]) + ML[21] + s0(ML[13]) + ML[12]; MR[28] = s1(MR[26]) + MR[21] + s0(MR[13]) + MR[12];
    ML[29] = s1(ML[27]) + ML[22] + s0(ML[14]) + ML[13]; MR[29] = s1(MR[27]) + MR[22] + s0(MR[14]) + MR[13];
    ML[30] = s1(ML[28]) + ML[23] + s0(ML[15]) + ML[14]; MR[30] = s1(MR[28]) + MR[23] + s0(MR[15]) + MR[14];
    ML[31] = s1(ML[29]) + ML[24] + s0(ML[16]) + ML[15]; MR[31] = s1(MR[29]) + MR[24] + s0(MR[16]) + MR[15];
    u32 sbad = 0u;
    sbad |= ((MR[16] - ML[16]) ^ R45_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ R45_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) ^ R45_DW18) & P1_FIBER_MASK;
    sbad |= ((MR[19] - ML[19]) ^ R45_DW19) & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) ^ R45_DW20) & P1_FIBER_MASK;
    sbad |= ((MR[21] - ML[21]) ^ B31_DK)   & P1_FIBER_MASK;
    sbad |= ((MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24]) | (MR[25] - ML[25])) & P1_FIBER_MASK;
    sbad |= ((MR[26] - ML[26]) | (MR[27] - ML[27]) | (MR[28] - ML[28]) | (MR[29] - ML[29])) & P1_FIBER_MASK;
    sbad |= ((MR[30] - ML[30]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= (MR[31] - ML[31]) & P1_FIBER_MASK;
    sbad |= (ds0_add(w17_core, R45_DW17) - R45_C17) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[9], g_p0_dw9) - R45_NEG_DW17) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[10], WR[10] - WL[10]) - g_p0_t10) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;
    return 1u;
}

/* Phase-1 active scalar context & two-level whole-outer B_det cap counters (ZERO per-outer caps!) */
typedef struct {
    u32 AL13, AR13, AL12, AR12, AL11, AR11, AL10, AR10;
    u32 EL16, ER16, EL15, ER15, EL14, ER14;
    u32 T1_17_L, T1_17_R, T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R;
    u32 T1_13_L, T1_13_R, CE13_L, CE13_R;
    u32 w18, w19;
} r17_ctx_t;

typedef struct {
    u32 w17, AL9, AR9, EL13, ER13, T1_12_L, T1_12_R, CE12_L, CE12_R, dW12, y13;
} r16_ctx_t;

typedef struct {
    u32 w16, AL8, EL12, ER12, T1_11_L, T1_11_R, CE11_L, CE11_R, dW11, y12;
} r15_ctx_t;

typedef struct {
    u32 w15, w14, AL7, A6, EL11, ER11, EL10, ER10, T1_10_L, T1_10_R, T1_9_L;
    u32 CE9_L, CE9_R, dW10, y11;
} r13_ctx_t;

typedef struct {
    u32 w13, A5, EL9, ER9, CE8_L, CE8_R;
} r12_ctx_t;

static r45v7_outer_t g_p1_o;
static u32 g_p1_AL14, g_p1_AR14, g_p1_AL13, g_p1_AR13;
static u32 g_p1_T1_17_L, g_p1_T1_17_R, g_p1_T1_16_L, g_p1_T1_16_R;
static r17_ctx_t g_r17_ctx;
static r16_ctx_t g_r16_ctx;
static r15_ctx_t g_r15_ctx;
static r13_ctx_t g_r13_ctx;
static r12_ctx_t g_r12_ctx;

/* Uncapped per-outer u32 counters (<= B_det << 2^32) + two-level (sub-window 2^60, window 2^92) u64 caps */
static u32 g_out_q = 0u, g_out_p19 = 0u, g_out_ex1 = 0u, g_out_eq18 = 0u, g_p1_found_core = 0u;
static u64 g_sub_q = 0ULL, g_sub_p19 = 0ULL, g_sub_ex1 = 0ULL, g_sub_eq18 = 0ULL, g_sub_n_r17 = 0ULL;
static u64 g_win_n_r16 = 0ULL, g_win_n_r15 = 0ULL, g_win_n_r14 = 0ULL, g_win_n_r13 = 0ULL;

LOCAL_NOINLINE u32 phase1_try_w12(u32 w12) {
    r17_ctx_t c17 = g_r17_ctx; r16_ctx_t c16 = g_r16_ctx; r15_ctx_t c15 = g_r15_ctx;
    r13_ctx_t c13 = g_r13_ctx; r12_ctx_t c12 = g_r12_ctx;
    u32 E8 = c12.CE8_L - w12;
    u32 CE7_L = c15.T1_11_L - S1(c13.EL10) - CH(c13.EL10, c12.EL9, E8) - SHA256_K_11;
    u32 CE7_R = c15.T1_11_R - S1(c13.ER10) - CH(c13.ER10, c12.ER9, E8) - SHA256_K_11;
    if ((CE7_R - CE7_L) != c15.dW11) return 0u;
    u32 rhs11 = (c13.T1_10_R - c13.T1_10_L) - (S1(c12.ER9) - S1(c12.EL9)) - c13.dW10;
    root1_t r11 = find_rch_exact(c12.ER9, E8, c12.EL9, E8, CE7_R - c15.dW11, CE7_L, rhs11, c15.dW11, c13.y11);
    if (!r11.ok) return 0u;
    u32 w11 = r11.w;
    u32 E7 = CE7_L - w11;
    root1_t r10 = find_f10_wit(c13.dW10, g_p0_t10);
    if (!r10.ok) return 0u;
    u32 w10 = r10.w;
    u32 E6 = c13.T1_10_L - S1(c12.EL9) - CH(c12.EL9, E8, E7) - SHA256_K_10 - w10;
    u32 E5 = c13.T1_9_L  - S1(E8)      - CH(E8,      E7, E6) - SHA256_K_9  - g_p0_w9_wit;
    u32 S9[8]  = {c15.AL8, c13.AL7, c13.A6, c12.A5, E8, E7, E6, E5};
    u32 WL[16] = {0u,0u,0u,0u,0u,0u,0u,0u,0u, g_p0_w9_wit, w10, w11, w12, c12.w13, c13.w14, c13.w15};
    u32 WR[16] = {0u,0u,0u,0u,0u,0u,0u,0u,0u, g_p0_w9_wit + g_p0_dw9, w10 + c13.dW10,
                   w11 + c15.dW11, w12 + c16.dW12, c12.w13 + R45_DW13, c13.w14 + R45_DW14, c13.w15 + R45_DW15};
    if (!verify_phase1_core_r45(S9, WL, WR, c15.w16, c16.w17, c17.w18, c17.w19)) return 0u;
    if (g_ncores == 0u) {
        u32 A4 = E8 - (c15.AL8 - S0(c13.AL7) - MAJ(c13.AL7, c13.A6, c12.A5));
        u32 A3 = E7 - (c13.AL7 - S0(c13.A6)  - MAJ(c13.A6,  c12.A5, A4));
        u32 A2 = E6 - (c13.A6  - S0(c12.A5)  - MAJ(c12.A5,  A4,     A3));
        u32 A1 = E5 - (c12.A5  - S0(A4)      - MAJ(A4,      A3,     A2));
        g_c_A1 = A1; g_c_A2 = A2; g_c_A3 = A3; g_c_A4 = A4;
        g_c_A5 = c12.A5; g_c_A6 = c13.A6; g_c_A7 = c13.AL7; g_c_A8 = c15.AL8;
        g_c_WL_10 = w10; g_c_WL_11 = w11; g_c_WL_12 = w12;
        g_c_WL_13 = c12.w13; g_c_WL_14 = c13.w14; g_c_WL_15 = c13.w15;
        g_c_W16 = c15.w16; g_c_W17 = c16.w17; g_c_W18 = c17.w18; g_c_W19 = c17.w19;
        g_c_DW10 = c13.dW10; g_c_DW11 = c15.dW11; g_c_DW12 = c16.dW12; g_c_DW13 = R45_DW13;
        g_c_C16  = c15.w16 - s1(c13.w14) - g_p0_w9_wit;
        g_c_L20_0 = g_p1_L20_0; g_c_L20_1 = g_p1_L20_1; g_c_L20_2 = g_p1_L20_2; g_c_L20_3 = g_p1_L20_3;
        g_c_L20_4 = g_p1_L20_4; g_c_L20_5 = g_p1_L20_5; g_c_L20_6 = g_p1_L20_6; g_c_L20_7 = g_p1_L20_7;
        g_ncores = 1u;
        return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_try_w13(u32 w13) {
    r16_ctx_t c16 = g_r16_ctx; r15_ctx_t c15 = g_r15_ctx; r13_ctx_t c13 = g_r13_ctx;
    u32 EL9 = c13.CE9_L - w13, ER9 = c13.CE9_R - (w13 + R45_DW13);
    if ((ER9 - EL9) != g_p0_dw9) return 0u;
    u32 A5 = EL9 - c13.T1_9_L;
    u32 CE8_L = c16.T1_12_L - S1(c13.EL11) - CH(c13.EL11, c13.EL10, EL9) - SHA256_K_12;
    u32 CE8_R = c16.T1_12_R - S1(c13.ER11) - CH(c13.ER11, c13.ER10, ER9) - SHA256_K_12;
    if ((CE8_R - CE8_L) != c16.dW12) return 0u;
    if (g_win_n_r13 >= P1_CAP_R13) return 0u;
    g_win_n_r13 = g_win_n_r13 + 1ULL;
    u32 rhs12 = (c15.T1_11_R - c15.T1_11_L) - (S1(c13.ER10) - S1(c13.EL10)) - c15.dW11;
    root16_t r12 = find_rch_multi16(c13.ER10, ER9, c13.EL10, EL9, CE8_R - c16.dW12, CE8_L, rhs12, c16.dW12, c15.y12);
    g_r12_ctx.w13 = w13; g_r12_ctx.A5 = A5; g_r12_ctx.EL9 = EL9; g_r12_ctx.ER9 = ER9;
    g_r12_ctx.CE8_L = CE8_L; g_r12_ctx.CE8_R = CE8_R;
    if (r12.n > 0u) { if (phase1_try_w12(r12.w0)) return 1u; }
    if (r12.n > 1u) { if (phase1_try_w12(r12.w1)) return 1u; }
    if (r12.n > 2u) { if (phase1_try_w12(r12.w2)) return 1u; }
    if (r12.n > 3u) { if (phase1_try_w12(r12.w3)) return 1u; }
    if (r12.n > 4u) { if (phase1_try_w12(r12.w4)) return 1u; }
    if (r12.n > 5u) { if (phase1_try_w12(r12.w5)) return 1u; }
    if (r12.n > 6u) { if (phase1_try_w12(r12.w6)) return 1u; }
    if (r12.n > 7u) { if (phase1_try_w12(r12.w7)) return 1u; }
    if (r12.n > 8u) { if (phase1_try_w12(r12.w8)) return 1u; }
    if (r12.n > 9u) { if (phase1_try_w12(r12.w9)) return 1u; }
    if (r12.n > 10u) { if (phase1_try_w12(r12.w10)) return 1u; }
    if (r12.n > 11u) { if (phase1_try_w12(r12.w11)) return 1u; }
    if (r12.n > 12u) { if (phase1_try_w12(r12.w12)) return 1u; }
    if (r12.n > 13u) { if (phase1_try_w12(r12.w13)) return 1u; }
    if (r12.n > 14u) { if (phase1_try_w12(r12.w14)) return 1u; }
    if (r12.n > 15u) { if (phase1_try_w12(r12.w15)) return 1u; }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_scan_r15_roots(u32 n15) {
    r17_ctx_t c17 = g_r17_ctx; r16_ctx_t c16 = g_r16_ctx; r15_ctx_t c15 = g_r15_ctx;
    u32 w14 = g_p0_w14_const;
    for (u32 i15 = 0u; i15 < n15 && g_win_n_r15 < P1_CAP_R15 && g_win_n_r14 < P1_CAP_R14 && g_win_n_r13 < P1_CAP_R13; i15++) {
        u32 w15 = g_r_union[2048u + i15].v;
        g_win_n_r15 = g_win_n_r15 + 1ULL;
        u32 EL11 = c15.CE11_L - w15, ER11 = c15.CE11_R - (w15 + R45_DW15);
        u32 AL7 = EL11 - c15.T1_11_L, AR7 = ER11 - c15.T1_11_R;
        if (AL7 != AR7) continue;
        u32 T1_10_L = c17.AL10 - S0(c16.AL9) - MAJ(c16.AL9, c15.AL8, AL7);
        u32 T1_10_R = c17.AR10 - S0(c16.AR9) - MAJ(c16.AR9, c15.AL8, AL7);
        u32 CE10_L  = c17.T1_14_L - S1(c16.EL13) - CH(c16.EL13, c15.EL12, EL11) - SHA256_K_14;
        u32 CE10_R  = c17.T1_14_R - S1(c16.ER13) - CH(c16.ER13, c15.ER12, ER11) - SHA256_K_14;
        if ((CE10_R - CE10_L - R45_DW14) != (T1_10_R - T1_10_L)) continue;
        /* Single 32-bit eq14 check on unique fixed W14_CONST=0x3F198FFB (NO 2^32 scan at r=14!) */
        u32 EL10 = CE10_L - w14, ER10 = CE10_R - (w14 + R45_DW14);
        u32 CE9_L = c17.T1_13_L - S1(c15.EL12) - CH(c15.EL12, EL11, EL10) - SHA256_K_13;
        u32 CE9_R = c17.T1_13_R - S1(c15.ER12) - CH(c15.ER12, ER11, ER10) - SHA256_K_13;
        if ((CE9_R - CE9_L - R45_DW13) != g_p0_dw9) continue;
        g_win_n_r14 = g_win_n_r14 + 1ULL;
        u32 A6 = EL10 - T1_10_L;
        u32 T1_9_L = c16.AL9 - S0(c15.AL8) - MAJ(c15.AL8, AL7, A6);
        u32 dW10 = R45_DW17 - ds1_add(w15, R45_DW15);
        u32 y11  = 0u - R45_DW19 - dW10;
        u32 rhs13 = (c16.T1_12_R - c16.T1_12_L) - (S1(ER11) - S1(EL11)) - c16.dW12;
        root16_t r13 = find_rch_multi16(ER11, ER10, EL11, EL10, CE9_R - R45_DW13, CE9_L, rhs13, R45_DW13, c16.y13);
        g_r13_ctx.w15 = w15; g_r13_ctx.w14 = w14; g_r13_ctx.AL7 = AL7; g_r13_ctx.A6 = A6;
        g_r13_ctx.EL11 = EL11; g_r13_ctx.ER11 = ER11; g_r13_ctx.EL10 = EL10; g_r13_ctx.ER10 = ER10;
        g_r13_ctx.T1_10_L = T1_10_L; g_r13_ctx.T1_10_R = T1_10_R; g_r13_ctx.T1_9_L = T1_9_L;
        g_r13_ctx.CE9_L = CE9_L; g_r13_ctx.CE9_R = CE9_R; g_r13_ctx.dW10 = dW10; g_r13_ctx.y11 = y11;
    if (r13.n > 0u) { if (phase1_try_w13(r13.w0)) return 1u; }
    if (r13.n > 1u) { if (phase1_try_w13(r13.w1)) return 1u; }
    if (r13.n > 2u) { if (phase1_try_w13(r13.w2)) return 1u; }
    if (r13.n > 3u) { if (phase1_try_w13(r13.w3)) return 1u; }
    if (r13.n > 4u) { if (phase1_try_w13(r13.w4)) return 1u; }
    if (r13.n > 5u) { if (phase1_try_w13(r13.w5)) return 1u; }
    if (r13.n > 6u) { if (phase1_try_w13(r13.w6)) return 1u; }
    if (r13.n > 7u) { if (phase1_try_w13(r13.w7)) return 1u; }
    if (r13.n > 8u) { if (phase1_try_w13(r13.w8)) return 1u; }
    if (r13.n > 9u) { if (phase1_try_w13(r13.w9)) return 1u; }
    if (r13.n > 10u) { if (phase1_try_w13(r13.w10)) return 1u; }
    if (r13.n > 11u) { if (phase1_try_w13(r13.w11)) return 1u; }
    if (r13.n > 12u) { if (phase1_try_w13(r13.w12)) return 1u; }
    if (r13.n > 13u) { if (phase1_try_w13(r13.w13)) return 1u; }
    if (r13.n > 14u) { if (phase1_try_w13(r13.w14)) return 1u; }
    if (r13.n > 15u) { if (phase1_try_w13(r13.w15)) return 1u; }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_scan_r16_roots(u32 n16) {
    r17_ctx_t c17 = g_r17_ctx; r16_ctx_t c16 = g_r16_ctx;
    for (u32 i16 = 0u; i16 < n16 && g_win_n_r16 < P1_CAP_R16 && g_win_n_r15 < P1_CAP_R15 && g_win_n_r14 < P1_CAP_R14 && g_win_n_r13 < P1_CAP_R13; i16++) {
        u32 w16 = g_r_union[1024u + i16].v;
        g_win_n_r16 = g_win_n_r16 + 1ULL;
        u32 EL12 = c16.CE12_L - w16, ER12 = c16.CE12_R - (w16 + R45_DW16);
        u32 AL8 = EL12 - c16.T1_12_L, AR8 = ER12 - c16.T1_12_R;
        if (AL8 != AR8) continue;
        u32 T1_11_L = c17.AL11 - S0(c17.AL10) - MAJ(c17.AL10, c16.AL9, AL8);
        u32 T1_11_R = c17.AR11 - S0(c17.AR10) - MAJ(c17.AR10, c16.AR9, AL8);
        u32 CE11_L  = c17.T1_15_L - S1(c17.EL14) - CH(c17.EL14, c16.EL13, EL12) - SHA256_K_15;
        u32 CE11_R  = c17.T1_15_R - S1(c17.ER14) - CH(c17.ER14, c16.ER13, ER12) - SHA256_K_15;
        u32 rhs15   = ((c17.AR10 - c17.AL10) - (S0(c16.AR9) - S0(c16.AL9))) - ((c17.T1_14_R - c17.T1_14_L) - (S1(c16.ER13) - S1(c16.EL13)) - R45_DW14);
        lsbeq_t eq15 = {c16.AR9, AL8, c16.AL9, AL8, c16.ER13, ER12, c16.EL13, EL12, CE11_R - T1_11_R - R45_DW15, CE11_L - T1_11_L, CE11_R - R45_DW15, CE11_L, rhs15};
        if (!bitwave_lsb_exists_full(eq15)) continue;
        u32 n15 = extract_lsbeq_fiber(eq15, 15u, 2048u, P1_OUT_CAP_R15, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
        if (n15 == 0u) continue;
        u32 dW11 = R45_DW18 - ds1_add(w16, R45_DW16);
        u32 y12  = 0u - R45_DW20 - dW11;
        g_r15_ctx.w16 = w16; g_r15_ctx.AL8 = AL8; g_r15_ctx.EL12 = EL12; g_r15_ctx.ER12 = ER12;
        g_r15_ctx.T1_11_L = T1_11_L; g_r15_ctx.T1_11_R = T1_11_R;
        g_r15_ctx.CE11_L = CE11_L; g_r15_ctx.CE11_R = CE11_R; g_r15_ctx.dW11 = dW11; g_r15_ctx.y12 = y12;
        if (phase1_scan_r15_roots(n15)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_scan_r17_roots(u32 n17) {
    r17_ctx_t c17 = g_r17_ctx;
    for (u32 i17 = 0u; i17 < n17 && g_sub_n_r17 < P1_CAP_R17 && g_win_n_r16 < P1_CAP_R16 && g_win_n_r15 < P1_CAP_R15 && g_win_n_r14 < P1_CAP_R14 && g_win_n_r13 < P1_CAP_R13; i17++) {
        u32 w17 = g_r_union[i17].v;
        g_sub_n_r17 = g_sub_n_r17 + 1ULL;
        u32 EL13 = c17.CE13_L - w17, ER13 = c17.CE13_R - (w17 + R45_DW17);
        u32 AL9  = EL13 - c17.T1_13_L, AR9 = ER13 - c17.T1_13_R;
        u32 T1_12_L = c17.AL12 - S0(c17.AL11) - MAJ(c17.AL11, c17.AL10, AL9);
        u32 T1_12_R = c17.AR12 - S0(c17.AR11) - MAJ(c17.AR11, c17.AR10, AR9);
        u32 CE12_L  = c17.T1_16_L - S1(c17.EL15) - CH(c17.EL15, c17.EL14, EL13) - SHA256_K_16;
        u32 CE12_R  = c17.T1_16_R - S1(c17.ER15) - CH(c17.ER15, c17.ER14, ER13) - SHA256_K_16;
        u32 rhs16   = ((c17.AR11 - c17.AL11) - (S0(c17.AR10) - S0(c17.AL10))) - ((c17.T1_15_R - c17.T1_15_L) - (S1(c17.ER14) - S1(c17.EL14)) - R45_DW15);
        lsbeq_t eq16 = {c17.AR10, AR9, c17.AL10, AL9, c17.ER14, ER13, c17.EL14, EL13, CE12_R - T1_12_R - R45_DW16, CE12_L - T1_12_L, CE12_R - R45_DW16, CE12_L, rhs16};
        if (!bitwave_lsb_exists_full(eq16)) continue;
        u32 n16 = extract_lsbeq_fiber(eq16, 16u, 1024u, P1_OUT_CAP_R16, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
        if (n16 == 0u) continue;
        u32 dW12 = R45_DW19 - ds1_add(w17, R45_DW17);
        u32 y13  = B31_DK - dW12;
        g_r16_ctx.w17 = w17; g_r16_ctx.AL9 = AL9; g_r16_ctx.AR9 = AR9;
        g_r16_ctx.EL13 = EL13; g_r16_ctx.ER13 = ER13;
        g_r16_ctx.T1_12_L = T1_12_L; g_r16_ctx.T1_12_R = T1_12_R;
        g_r16_ctx.CE12_L = CE12_L; g_r16_ctx.CE12_R = CE12_R; g_r16_ctx.dW12 = dW12; g_r16_ctx.y13 = y13;
        if (phase1_scan_r16_roots(n16)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE void eq18_leaf_r45v7(u32 cw18, u32 cw19) {
    if (g_p1_found_core != 0u) return;
    g_out_eq18 = g_out_eq18 + 1u;
    if (g_sub_ext17_iters >= P1_SUB_CAP_EXT17 || g_sub_n_r17 >= P1_CAP_R17 || g_win_n_r16 >= P1_CAP_R16 || g_win_n_r15 >= P1_CAP_R15 || g_win_n_r14 >= P1_CAP_R14 || g_win_n_r13 >= P1_CAP_R13) return;
    u32 T1_15_L = g_p1_o.cEL15 - g_p1_o.cAL11, T1_15_R = g_p1_o.cER15 - g_p1_o.cAR11;
    u32 h_EL15 = g_p1_o.cEL15 - cw19, h_ER15 = g_p1_o.cER15 - cw19;
    u32 h_AL11 = g_p1_o.cAL11 - cw19, h_AR11 = g_p1_o.cAR11 - cw19;
    u32 h_EL14_b = g_p1_o.EL14_cL - (g_p1_o.ne17L & h_EL15), h_ER14_b = g_p1_o.EL14_cR - (g_p1_o.ne17R & h_ER15);
    u32 T1_14_cL = 0u - g_p1_o.bA10L, T1_14_cR = 0u - g_p1_o.bA10R;
    u32 h_T1_14_L = T1_14_cL - (g_p1_o.a1312xL & h_AL11), h_T1_14_R = T1_14_cR - (g_p1_o.a1312xR & h_AR11);
    u32 EL14 = h_EL14_b - cw18, ER14 = h_ER14_b - cw18;
    u32 AL10 = EL14 - h_T1_14_L, AR10 = ER14 - h_T1_14_R;
    u32 T1_13_L = g_p1_AL13 - bool_S0_64(g_p1_o.AL12) - MAJ(g_p1_o.AL12, h_AL11, AL10);
    u32 T1_13_R = g_p1_AR13 - bool_S0_64(g_p1_o.AR12) - MAJ(g_p1_o.AR12, h_AR11, AR10);
    u32 CE13_L  = g_p1_T1_17_L - bool_S1_64(g_p1_o.EL16) - CH(g_p1_o.EL16, h_EL15, EL14) - SHA256_K_17;
    u32 CE13_R  = g_p1_T1_17_R - bool_S1_64(g_p1_o.ER16) - CH(g_p1_o.ER16, h_ER15, ER14) - SHA256_K_17;
    u32 rhs17   = ((g_p1_o.AR12 - g_p1_o.AL12) - (bool_S0_64(h_AR11) - bool_S0_64(h_AL11)))
                - ((g_p1_T1_16_R - g_p1_T1_16_L) - (bool_S1_64(h_ER15) - bool_S1_64(h_EL15)) - R45_DW16);
    lsbeq_t eq17 = {h_AR11, AR10, h_AL11, AL10, h_ER15, ER14, h_EL15, EL14,
                    CE13_R - T1_13_R - R45_DW17, CE13_L - T1_13_L, CE13_R - R45_DW17, CE13_L, rhs17};
    if (!bitwave_lsb_exists_full(eq17)) return;
    u32 n17 = extract_lsbeq_fiber(eq17, 17u, 0u, P1_OUT_CAP_R17, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    if (n17 == 0u) return;
    g_r17_ctx.AL13 = g_p1_AL13; g_r17_ctx.AR13 = g_p1_AR13;
    g_r17_ctx.AL12 = g_p1_o.AL12; g_r17_ctx.AR12 = g_p1_o.AR12;
    g_r17_ctx.AL11 = h_AL11; g_r17_ctx.AR11 = h_AR11; g_r17_ctx.AL10 = AL10; g_r17_ctx.AR10 = AR10;
    g_r17_ctx.EL16 = g_p1_o.EL16; g_r17_ctx.ER16 = g_p1_o.ER16;
    g_r17_ctx.EL15 = h_EL15; g_r17_ctx.ER15 = h_ER15; g_r17_ctx.EL14 = EL14; g_r17_ctx.ER14 = ER14;
    g_r17_ctx.T1_17_L = g_p1_T1_17_L; g_r17_ctx.T1_17_R = g_p1_T1_17_R;
    g_r17_ctx.T1_16_L = g_p1_T1_16_L; g_r17_ctx.T1_16_R = g_p1_T1_16_R;
    g_r17_ctx.T1_15_L = T1_15_L; g_r17_ctx.T1_15_R = T1_15_R;
    g_r17_ctx.T1_14_L = h_T1_14_L; g_r17_ctx.T1_14_R = h_T1_14_R;
    g_r17_ctx.T1_13_L = T1_13_L; g_r17_ctx.T1_13_R = T1_13_R;
    g_r17_ctx.CE13_L  = CE13_L;  g_r17_ctx.CE13_R  = CE13_R;
    g_r17_ctx.w18 = cw18; g_r17_ctx.w19 = cw19;
    if (phase1_scan_r17_roots(n17)) g_p1_found_core = 1u;
}

LOCAL_NOINLINE void dfs_v7_14(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_14(w19, br);
        u32 r0   = bool_slice1_v3_30(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_31(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                eq18_leaf_r45v7(w18, cw19);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_13(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_13(w19, br);
        u32 r0   = bool_slice1_v3_24(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_25(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                g_out_ex1 = g_out_ex1 + 1u;
                u32 rx1 = bool_slice1_v3_26(g_p1_o, rx0, w18, cw19);
                if ((rx1 >> 15u) & 1u) {
                    g_out_ex1 = g_out_ex1 + 1u;
                    u32 rx2 = bool_slice1_v3_27(g_p1_o, rx1, w18, cw19);
                    if ((rx2 >> 15u) & 1u) {
                        g_out_ex1 = g_out_ex1 + 1u;
                        u32 rx3 = bool_slice1_v3_28(g_p1_o, rx2, w18, cw19);
                        if ((rx3 >> 15u) & 1u) {
                            g_out_ex1 = g_out_ex1 + 1u;
                            u32 rx4 = bool_slice1_v3_29(g_p1_o, rx3, w18, cw19);
                            if ((rx4 >> 15u) & 1u) {
                                dfs_v7_14(rx4, w18, cw19);
                            }
                        }
                    }
                }
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_12(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_12(w19, br);
        u32 r0   = bool_slice1_v3_22(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_23(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                dfs_v7_13(rx0, w18, cw19);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_11(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_11(w19, br);
        u32 r0   = bool_slice1_v3_18(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_19(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                g_out_ex1 = g_out_ex1 + 1u;
                u32 rx1 = bool_slice1_v3_20(g_p1_o, rx0, w18, cw19);
                if ((rx1 >> 15u) & 1u) {
                    g_out_ex1 = g_out_ex1 + 1u;
                    u32 rx2 = bool_slice1_v3_21(g_p1_o, rx1, w18, cw19);
                    if ((rx2 >> 15u) & 1u) {
                        dfs_v7_12(rx2, w18, cw19);
                    }
                }
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_10(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_10(w19, br);
        u32 r0   = bool_slice1_v3_13(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_14(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                g_out_ex1 = g_out_ex1 + 1u;
                u32 rx1 = bool_slice1_v3_15(g_p1_o, rx0, w18, cw19);
                if ((rx1 >> 15u) & 1u) {
                    g_out_ex1 = g_out_ex1 + 1u;
                    u32 rx2 = bool_slice1_v3_16(g_p1_o, rx1, w18, cw19);
                    if ((rx2 >> 15u) & 1u) {
                        g_out_ex1 = g_out_ex1 + 1u;
                        u32 rx3 = bool_slice1_v3_17(g_p1_o, rx2, w18, cw19);
                        if ((rx3 >> 15u) & 1u) {
                            dfs_v7_11(rx3, w18, cw19);
                        }
                    }
                }
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_9(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_9(w19, br);
        u32 r0   = bool_slice1_v3_11(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_12(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                dfs_v7_10(rx0, w18, cw19);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_8(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_8(w19, br);
        u32 r0   = bool_slice1_v3_10(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_9(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_7(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_7(w19, br);
        u32 r0   = bool_slice1_v3_9(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_8(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_6(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_6(w19, br);
        u32 r0   = bool_slice1_v3_8(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_7(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_5(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_5(w19, br);
        u32 r0   = bool_slice1_v3_7(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_6(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_4(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_4(w19, br);
        u32 r0   = bool_slice1_v3_6(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_5(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_3(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_3(w19, br);
        u32 r0   = bool_slice1_v3_5(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_4(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_2(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_q = g_out_q + 1u;
    u32 b1 = 0u;
    do {
        u32 cw19 = bool_cond_tog_2(w19, b1);
        u32 pre  = bool_pre19_3(g_p1_o, cs, cw19);
        u32 b0 = 0u;
        do {
            u32 cw18 = bool_cond_tog_15(w18, b0);
            u32 r0   = bool_post18_3(g_p1_o, cs, pre, cw18);
            if ((r0 >> 15u) & 1u) {
                g_out_ex1 = g_out_ex1 + 1u;
                u32 rx0 = bool_slice1_v3_4(g_p1_o, r0, cw18, cw19);
                if ((rx0 >> 15u) & 1u) {
                    dfs_v7_3(rx0, cw18, cw19);
                }
            }
            b0 = bool_bit_flip1(b0);
        } while (b0);
        b1 = bool_bit_flip1(b1);
    } while (b1);
}

LOCAL_NOINLINE void dfs_v7_1(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_1(w19, br);
        u32 r0   = bool_slice1_v3_1(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            g_out_ex1 = g_out_ex1 + 1u;
            u32 rx0 = bool_slice1_v3_2(g_p1_o, r0, w18, cw19);
            if ((rx0 >> 15u) & 1u) {
                dfs_v7_2(rx0, w18, cw19);
            }
        }
        br = bool_bit_flip1(br);
    } while (br);
}

LOCAL_NOINLINE void dfs_v7_0(u32 cs, u32 w18, u32 w19) {
    if (g_p1_found_core != 0u) return;
    g_out_p19 = g_out_p19 + 1u;
    u32 br = 0u;
    do {
        u32 cw19 = bool_cond_tog_0(w19, br);
        u32 r0   = bool_slice1_v3_0(g_p1_o, cs, w18, cw19);
        if ((r0 >> 15u) & 1u) {
            dfs_v7_1(r0, w18, cw19);
        }
        br = bool_bit_flip1(br);
    } while (br);
}

/* Evaluates ONE independent 150-bit S_22 outer from 5 strictly disjoint u32 ChaCha20 words (ZERO shared bits!) */
LOCAL_NOINLINE u32 phase1_eval_outer(u32 rw0, u32 rw1, u32 rw2, u32 rw3, u32 rw4) {
    /* Unpack 11 free bits of w_u0 strictly from ~M2=0x50A93694 bits of rw0 (0 overlap with w_u2's 19 bits M2=0xAF56C96B!) */
    u32 w_u0 = (rw0 & 0x00002000u) | ((rw0 >> 1u) & 0x0000090Au) | ((rw0 >> 2u) & 0x04024020u)
             | ((rw0 << 5u) & 0x00008000u) | ((rw0 << 3u) & 0x01000000u);
    u32 w_u1 = rw1, w_u2 = rw0, w_u3 = rw2, w_u4 = rw3, w_u5 = rw4;

    u32 A20  = (w_u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0);
    u32 db   = w_u1 & ~CORE_M_A20; u32 AL19 = db | CORE_A1_20, AR19 = db | CORE_A2_20;
    u32 gb   = w_u2 & ~(CORE_M_E21 | CG25_MASK_U2);
    u32 EL20 = gb | (CORE_E1_21 | CG25_VAL_U2), ER20 = gb | (CORE_E2_21 | CG25_VAL_U2);
    u32 hb   = w_u3 & ~CORE_M_E20; u32 EL19 = hb | CORE_E1_20, ER19 = hb;
    u32 ER18 = w_u4 | CG25_MASK_U4, EL18 = ER18 + CORE_DE19;
    u32 AL18 = w_u5, AR18 = AL18 ^ B31_DK;

    const u32 A21   = RING_CA + R45_W21_REF, E21 = RING_CE + R45_W21_REF;
    const u32 KW21L = SHA256_K_21 + R45_W21_REF, KW21R = SHA256_K_21 + (R45_W21_REF + B31_DK);
    const u32 KW20L = SHA256_K_20 + R45_W20_L,   KW20R = SHA256_K_20 + (R45_W20_L + R45_DW20);
    const u32 K19R  = SHA256_K_19 + R45_DW19,    K18R  = SHA256_K_18 + R45_DW18;
    const u32 S0_MA20 = S0(CORE_M_A20), S0_DK = S0(B31_DK);
    const u32 S1_ME21 = S1(CORE_M_E21), S1_ME20 = S1(CORE_M_E20);

    u32 a21s = A21 - bool_S0_64(A20);
    u32 xL19_18 = AL19 ^ AL18, xR19_18 = AR19 ^ AR18;
    u32 T1_21_L = a21s - (((A20 ^ AL19) & xL19_18) ^ AL19);
    u32 T1_21_R = a21s - (((A20 ^ AR19) & xR19_18) ^ AR19);
    u32 AL17 = E21 - T1_21_L, AR17 = E21 - T1_21_R;
    u32 s1e20L = bool_S1_64(EL20), s1e20R = s1e20L ^ S1_ME21;
    u32 EL17 = T1_21_L - s1e20L - CH(EL20, EL19, EL18) - KW21L;
    u32 ER17 = T1_21_R - s1e20R - CH(ER20, ER19, ER18) - KW21R;
    u32 xL18_17 = AL18 ^ AL17, xR18_17 = AR18 ^ AR17;
    u32 s0a19L = bool_S0_64(AL19), s0a19R = s0a19L ^ S0_MA20;
    u32 T1_20_L = A20 - (s0a19L + ((xL19_18 & xL18_17) ^ AL18));
    u32 T1_20_R = A20 - (s0a19R + ((xR19_18 & xR18_17) ^ AR18));
    u32 AL16 = EL20 - T1_20_L, AR16 = ER20 - T1_20_R;
    u32 s1e19L = bool_S1_64(EL19), s1e19R = s1e19L ^ S1_ME20;
    u32 EL16 = T1_20_L - s1e19L - CH(EL19, EL18, EL17) - KW20L;
    u32 ER16 = T1_20_R - s1e19R - CH(ER19, ER18, ER17) - KW20R;
    u32 xL17_16 = AL17 ^ AL16, xR17_16 = AR17 ^ AR16;
    u32 s0a18L = bool_S0_64(AL18), s0a18R = s0a18L ^ S0_DK;
    u32 T1_19_L = AL19 - (s0a18L + ((xL18_17 & xL17_16) ^ AL17));
    u32 T1_19_R = AR19 - (s0a18R + ((xR18_17 & xR17_16) ^ AR17));
    u32 AL15 = EL19 - T1_19_L, AR15 = ER19 - T1_19_R;
    u32 xL16_15 = AL16 ^ AL15, xR16_15 = AR16 ^ AR15;
    u32 T1_18_L = AL18 - (bool_S0_64(AL17) + ((xL17_16 & xL16_15) ^ AL16));
    u32 T1_18_R = AR18 - (bool_S0_64(AR17) + ((xR17_16 & xR16_15) ^ AR16));
    u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
    u32 xL15_14 = AL15 ^ AL14, xR15_14 = AR15 ^ AR14;
    u32 T1_17_L = AL17 - (bool_S0_64(AL16) + ((xL16_15 & xL15_14) ^ AL15));
    u32 T1_17_R = AR17 - (bool_S0_64(AR16) + ((xR16_15 & xR15_14) ^ AR15));
    u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
    u32 xL14_13 = AL14 ^ AL13, xR14_13 = AR14 ^ AR13;
    u32 T1_16_L = AL16 - (bool_S0_64(AL15) + ((xL15_14 & xL14_13) ^ AL14));
    u32 T1_16_R = AR16 - (bool_S0_64(AR15) + ((xR15_14 & xR14_13) ^ AR14));
    u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
    u32 xL13_12 = AL13 ^ AL12, xR13_12 = AR13 ^ AR12;
    u32 T1_15_L = AL15 - (bool_S0_64(AL14) + ((xL14_13 & xL13_12) ^ AL13));
    u32 T1_15_R = AR15 - (bool_S0_64(AR14) + ((xR14_13 & xR13_12) ^ AR13));
    u32 cEL15 = T1_19_L - bool_S1_64(EL18) - CH(EL18, EL17, EL16) - SHA256_K_19;
    u32 cER15 = T1_19_R - bool_S1_64(ER18) - CH(ER18, ER17, ER16) - K19R;
    u32 T1_13_Lb = AL13 - bool_S0_64(AL12), T1_13_Rb = AR13 - bool_S0_64(AR12);
    u32 CE13_Lb  = T1_17_L - bool_S1_64(EL16) - SHA256_K_17;
    u32 CE13_Rb  = T1_17_R - bool_S1_64(ER16) - SHA256_K_17;

    g_p1_AL14 = AL14; g_p1_AR14 = AR14; g_p1_AL13 = AL13; g_p1_AR13 = AR13;
    g_p1_T1_17_L = T1_17_L; g_p1_T1_17_R = T1_17_R; g_p1_T1_16_L = T1_16_L; g_p1_T1_16_R = T1_16_R;
    g_p1_o.cEL15 = cEL15; g_p1_o.cER15 = cER15;
    g_p1_o.cAL11 = cEL15 - T1_15_L; g_p1_o.cAR11 = cER15 - T1_15_R;
    g_p1_o.EL14_cL = T1_18_L - bool_S1_64(EL17) - (EL17 & EL16) - SHA256_K_18;
    g_p1_o.EL14_cR = T1_18_R - bool_S1_64(ER17) - (ER17 & ER16) - K18R;
    g_p1_o.ne17L = ~EL17; g_p1_o.ne17R = ~ER17;
    g_p1_o.bA10L = bool_S0_64(AL13) + (AL13 & AL12) - AL14;
    g_p1_o.bA10R = bool_S0_64(AR13) + (AR13 & AR12) - AR14;
    g_p1_o.a1312xL = xL13_12; g_p1_o.a1312xR = xR13_12;
    g_p1_o.AL12 = AL12; g_p1_o.AR12 = AR12; g_p1_o.EL16 = EL16; g_p1_o.ER16 = ER16;
    g_p1_o.rhs18 = (g_p0_dw9 + R45_DW17) - (CE13_Rb - CE13_Lb) + (T1_13_Rb - T1_13_Lb);

    g_out_q = 0u; g_out_p19 = 0u; g_out_ex1 = 0u; g_out_eq18 = 0u;
    dfs_v7_0(P1_CS_INIT_V7, R45V7_W18_BASE, R45V7_W19_BASE);
    return g_p1_found_core;
}

LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
    g_sub_q = 0ULL; g_sub_p19 = 0ULL; g_sub_ex1 = 0ULL; g_sub_eq18 = 0ULL; g_sub_ext17_iters = 0ULL; g_sub_n_r17 = 0ULL;
    for (u32 ca = 0u; ca < P1_SUB_CH_A; ca++) {
    for (u32 cb = 0u; cb < P1_SUB_CH_B; cb++) {
    for (u32 cc = 0u; cc < P1_SUB_CH_C; cc++) {
        blk16_t blk = chacha20_ctr_512();
            if (phase1_eval_outer(blk.w[0], blk.w[1], blk.w[2], blk.w[3], blk.w[4])) return 1u;
            g_sub_q = g_sub_q + (u64)g_out_q; g_sub_p19 = g_sub_p19 + (u64)g_out_p19;
            g_sub_ex1 = g_sub_ex1 + (u64)g_out_ex1; g_sub_eq18 = g_sub_eq18 + (u64)g_out_eq18;
            if (g_sub_q >= P1_SUB_CAP_Q || g_sub_p19 >= P1_SUB_CAP_P19 || g_sub_ex1 >= P1_SUB_CAP_EX1 || g_sub_eq18 >= P1_CAP_EQ18 || g_sub_ext17_iters >= P1_SUB_CAP_EXT17 || g_sub_n_r17 >= P1_CAP_R17) return 0u;
            if (phase1_eval_outer(blk.w[5], blk.w[6], blk.w[7], blk.w[8], blk.w[9])) return 1u;
            g_sub_q = g_sub_q + (u64)g_out_q; g_sub_p19 = g_sub_p19 + (u64)g_out_p19;
            g_sub_ex1 = g_sub_ex1 + (u64)g_out_ex1; g_sub_eq18 = g_sub_eq18 + (u64)g_out_eq18;
            if (g_sub_q >= P1_SUB_CAP_Q || g_sub_p19 >= P1_SUB_CAP_P19 || g_sub_ex1 >= P1_SUB_CAP_EX1 || g_sub_eq18 >= P1_CAP_EQ18 || g_sub_ext17_iters >= P1_SUB_CAP_EXT17 || g_sub_n_r17 >= P1_CAP_R17) return 0u;
            if (phase1_eval_outer(blk.w[10], blk.w[11], blk.w[12], blk.w[13], blk.w[14])) return 1u;
            g_sub_q = g_sub_q + (u64)g_out_q; g_sub_p19 = g_sub_p19 + (u64)g_out_p19;
            g_sub_ex1 = g_sub_ex1 + (u64)g_out_ex1; g_sub_eq18 = g_sub_eq18 + (u64)g_out_eq18;
            if (g_sub_q >= P1_SUB_CAP_Q || g_sub_p19 >= P1_SUB_CAP_P19 || g_sub_ex1 >= P1_SUB_CAP_EX1 || g_sub_eq18 >= P1_CAP_EQ18 || g_sub_ext17_iters >= P1_SUB_CAP_EXT17 || g_sub_n_r17 >= P1_CAP_R17) return 0u;
    }
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    g_p1_found_core = 0u;
    g_win_n_r16 = 0ULL; g_win_n_r15 = 0ULL; g_win_n_r14 = 0ULL; g_win_n_r13 = 0ULL;
    for (u32 sh = 0u; sh < P1_WIN_SUB_HI; sh++) {
        for (u32 sl = 0u; sl < P1_WIN_SUB_LO; sl++) {
            if (phase1_run_subwindow()) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo = lo + 1ULL;
        if (lo == 0ULL) hi = hi + 1ULL;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: SINGLE-CORE M_max=1 HOISTED K=6 (B1=[16..21], L=56, J=256, lo13) ENGINE
 *   + 25b-CG FLOATING-W[20] (64-WORD k6) + DYNAMIC 2q-SG(W[21]) (ZERO PHASE-2 RAM, ZERO PER-CV_1 CAP!)
 * ========================================================================================== */
typedef struct {
    u64 a_l0, a_l1, a_l2, a_l3, a_l4, a_l5;
    u64 e_l0, e_l1, e_l2, e_l3, e_l4, e_l5;
    u64 ce28, bl28, m0_mk, m1_mk, m2_mk;
    u32 d_a_mid, d_e_mid, e_hi_top4, d_hi_top4, d_hi_lo6, e_hi_lo6, ms, me;
} r45v7_p2k6_t;

/* Pure-scalar 16-bit s0^{-1}(x) mod 8192 (zero arrays, zero .rodata, executed once per jo!) */
ALWAYS_INLINE u32 inv_s0_lo13_u16(u32 x) {
    u32 r = 0u;
    if ((x >> 0u) & 1u) r ^= 0x04e9u;
    if ((x >> 1u) & 1u) r ^= 0x09d2u;
    if ((x >> 2u) & 1u) r ^= 0x13a4u;
    if ((x >> 3u) & 1u) r ^= 0x03a1u;
    if ((x >> 4u) & 1u) r ^= 0x1a8eu;
    if ((x >> 5u) & 1u) r ^= 0x0c39u;
    if ((x >> 6u) & 1u) r ^= 0x1872u;
    if ((x >> 7u) & 1u) r ^= 0x10e4u;
    if ((x >> 8u) & 1u) r ^= 0x0521u;
    if ((x >> 9u) & 1u) r ^= 0x0a42u;
    if ((x >> 10u) & 1u) r ^= 0x0948u;
    if ((x >> 11u) & 1u) r ^= 0x1290u;
    if ((x >> 12u) & 1u) r ^= 0x18ecu;
    if ((x >> 13u) & 1u) r ^= 0x1531u;
    if ((x >> 14u) & 1u) r ^= 0x17aeu;
    if ((x >> 15u) & 1u) r ^= 0x1679u;
    return r;
}

/* Constant-shift 64-lane K=6 CV_1 bit-plane setup (100% literal <<1u shifts, zero local arrays, executed once per accepted CV_1!) */
LOCAL_NOINLINE r45v7_p2k6_t prep_p2_k6_cv1(u32 d_hi_seg, u32 e_hi_seg, u32 d_a_mid, u32 d_e_mid, u32 mode, u32 ms, u32 me) {
    r45v7_p2k6_t P;
    u64 a0=0ULL,a1=0ULL,a2=0ULL,a3=0ULL,a4=0ULL,a5=0ULL,e0=0ULL,e1=0ULL,e2=0ULL,e3=0ULL,e4=0ULL,e5=0ULL,ce28=0ULL,bl28=0ULL;
    u32 d_hi_lo6 = d_hi_seg & 63u, e_hi_lo6 = e_hi_seg & 63u;
    for (u32 step = 0u; step < 64u; step++) {
        u32 lp = 63u - step, l = (d_hi_lo6 - lp) & 63u, el = e_hi_lo6 + l;
        a0=(a0<<1u)|(u64)((l>>0u)&1u); a1=(a1<<1u)|(u64)((l>>1u)&1u); a2=(a2<<1u)|(u64)((l>>2u)&1u);
        a3=(a3<<1u)|(u64)((l>>3u)&1u); a4=(a4<<1u)|(u64)((l>>4u)&1u); a5=(a5<<1u)|(u64)((l>>5u)&1u);
        e0=(e0<<1u)|(u64)((el>>0u)&1u); e1=(e1<<1u)|(u64)((el>>1u)&1u); e2=(e2<<1u)|(u64)((el>>2u)&1u);
        e3=(e3<<1u)|(u64)((el>>3u)&1u); e4=(e4<<1u)|(u64)((el>>4u)&1u); e5=(e5<<1u)|(u64)((el>>5u)&1u);
        ce28=(ce28<<1u)|((el>=64u)?1ULL:0ULL); bl28=(bl28<<1u)|((lp>d_hi_lo6)?1ULL:0ULL);
    }
    P.a_l0=a0; P.a_l1=a1; P.a_l2=a2; P.a_l3=a3; P.a_l4=a4; P.a_l5=a5;
    P.e_l0=e0; P.e_l1=e1; P.e_l2=e2; P.e_l3=e3; P.e_l4=e4; P.e_l5=e5;
    P.ce28=ce28; P.bl28=bl28;
    P.m0_mk = (mode == 0u) ? ~0ULL : 0ULL;
    P.m1_mk = (mode == 1u) ? ~0ULL : 0ULL;
    P.m2_mk = (mode == 2u) ? ~0ULL : 0ULL;
    P.d_a_mid=d_a_mid; P.d_e_mid=d_e_mid;
    P.e_hi_top4=e_hi_seg>>6u; P.d_hi_top4=d_hi_seg>>6u;
    P.d_hi_lo6=d_hi_lo6; P.e_hi_lo6=e_hi_lo6; P.ms=ms; P.me=me;
    return P;
}

/* CIRCUIT_BOOL_P2_K6_LO13: Exact 2-input Boolean circuit (261*64 + 123 = 16827 exact 2-input gates / 3,584 draws = 4.6950 g/draw!) */
ALWAYS_INLINE u64 bool_r45_k6_lo13_step(r45v7_p2k6_t P, u32 p0_c, u32 p1_c, u32 K_sc, u32 R_c, u32 uh) {
#define W64(b) (((b) & 1u) ? ~0ULL : 0ULL)
    u32 dt0=(P.d_hi_top4>>0u)&1u, dt1=(P.d_hi_top4>>1u)&1u, dt2=(P.d_hi_top4>>2u)&1u, dt3=(P.d_hi_top4>>3u)&1u;
    u32 uh0=(uh>>0u)&1u, uh1=(uh>>1u)&1u, uh2=(uh>>2u)&1u, uh3=(uh>>3u)&1u;
    u32 d0_0 = dt0 ^ uh0, sb1 = (dt0 ^ 1u) & uh0;
    u32 sx1 = dt1 ^ sb1, d0_1 = sx1 ^ uh1, sb2 = sb1 ^ ((sx1 ^ 1u) & (uh1 ^ sb1));
    u32 sx2 = dt2 ^ sb2, d0_2 = sx2 ^ uh2, sb3 = sb2 ^ ((sx2 ^ 1u) & (uh2 ^ sb2));
    u32 d0_3 = (dt3 ^ sb3) ^ uh3;
    u32 d28_0 = d0_0 | (d0_1 << 1u) | (d0_2 << 2u) | (d0_3 << 3u);
    u32 db1 = d0_0 ^ 1u, db2 = db1 & (d0_1 ^ 1u), db3 = db2 & (d0_2 ^ 1u);
    u32 et0=(P.e_hi_top4>>0u)&1u, et1=(P.e_hi_top4>>1u)&1u, et2=(P.e_hi_top4>>2u)&1u, et3=(P.e_hi_top4>>3u)&1u;
    u32 eu0 = et0 ^ uh0, ec1 = et0 & uh0;
    u32 ex1 = et1 ^ uh1, eu1 = ex1 ^ ec1, ec2 = (et1 & uh1) | (ex1 & ec1);
    u32 ex2 = et2 ^ uh2, eu2 = ex2 ^ ec2, ec3 = (et2 & uh2) | (ex2 & ec2);
    u32 eu3 = (et3 ^ uh3) ^ ec3;
    u32 r_u0 = ((((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 2u) & 1u)) << 0u) | ((((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 1u) | ((((d28_0 >> 0u) & 1u) ^ ((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 2u) | ((((d28_0 >> 1u) & 1u)) << 3u) | ((((d28_0 >> 0u) & 1u) ^ ((d28_0 >> 2u) & 1u)) << 4u) | ((((d28_0 >> 0u) & 1u) ^ ((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 5u) | ((((d28_0 >> 0u) & 1u) ^ ((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 6u) | ((((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 7u) | ((((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 2u) & 1u)) << 8u) | ((((d28_0 >> 0u) & 1u) ^ ((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 9u) | ((((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 10u) | ((((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 11u) | ((((d28_0 >> 1u) & 1u) ^ ((d28_0 >> 2u) & 1u) ^ ((d28_0 >> 3u) & 1u)) << 12u);
    u32 r_diff = ((db1 ^ db2) << 0u) | ((db2 ^ db3) << 1u) | ((((db1 ^ db3) ^ 1u)) << 2u) | ((db1) << 3u) | ((((db2) ^ 1u)) << 4u) | ((((db2 ^ db3) ^ 1u)) << 5u) | ((((db1 ^ db2 ^ db3) ^ 1u)) << 6u) | ((db1 ^ db3) << 7u) | ((db1 ^ db2) << 8u) | ((((db2 ^ db3) ^ 1u)) << 9u) | ((db1 ^ db2 ^ db3) << 10u) | ((db1 ^ db2 ^ db3) << 11u) | ((db1 ^ db2 ^ db3) << 12u);
    u32 r_tot = r_u0 ^ R_c;
    u32 p0K = p0_c ^ K_sc, p1K = p1_c ^ K_sc;
    u32 r_tot0  = (r_tot ^ K_sc) & 1u;
    u32 r_tot12 = ((r_tot >> 12u) ^ (p0_c >> 12u) ^ (p1_c >> 12u) ^ (K_sc >> 12u) ^ (P.d_e_mid >> 2u)) & 1u;
    u64 MR0 = (0x5AA5A55A5AA5A55AULL ^ W64(r_tot0)) ^ (P.bl28 & W64(r_diff >> 0u));
    u64 MR1 = (0x9966669966999966ULL ^ W64(r_tot >> 1u)) ^ (P.bl28 & W64(r_diff >> 1u));
    u64 MR2 = (0xC33CC33CC33CC33CULL ^ W64(r_tot >> 2u)) ^ (P.bl28 & W64(r_diff >> 2u));
    u64 MR3 = (0x55AAAA55AA5555AAULL ^ W64(r_tot >> 3u)) ^ (P.bl28 & W64(r_diff >> 3u));
    u64 MR4 = (0xCCCC33333333CCCCULL ^ W64(r_tot >> 4u)) ^ (P.bl28 & W64(r_diff >> 4u));
    u64 MR5 = (0x55AAAA55AA5555AAULL ^ W64(r_tot >> 5u)) ^ (P.bl28 & W64(r_diff >> 5u));
    u64 MR6 = (0x6969969669699696ULL ^ W64(r_tot >> 6u)) ^ (P.bl28 & W64(r_diff >> 6u));
    u64 MR7 = (0x9966996699669966ULL ^ W64(r_tot >> 7u)) ^ (P.bl28 & W64(r_diff >> 7u));
    u64 MR8 = (0x3CC33CC3C33CC33CULL ^ W64(r_tot >> 8u)) ^ (P.bl28 & W64(r_diff >> 8u));
    u64 MR9 = (0xF00F0FF0F00F0FF0ULL ^ W64(r_tot >> 9u)) ^ (P.bl28 & W64(r_diff >> 9u));
    u64 MR10 = (0x5AA5A55A5AA5A55AULL ^ W64(r_tot >> 10u)) ^ (P.bl28 & W64(r_diff >> 10u));
    u64 MR11 = (0xCCCCCCCCCCCCCCCCULL ^ W64(r_tot >> 11u)) ^ (P.bl28 & W64(r_diff >> 11u));
    u64 MR12 = (0x0FF0F00FF00F0FF0ULL ^ W64(r_tot12)) ^ (P.bl28 & W64(r_diff >> 12u));
    u64 e28 = P.ce28 ^ W64(eu0), c29 = P.ce28 & W64(eu0);
    u64 e29 = c29    ^ W64(eu1), c30 = c29    & W64(eu1);
    u64 e30 = c30    ^ W64(eu2), c31 = c30    & W64(eu2);
    u64 e31 = c31    ^ W64(eu3);
    u32 dam = P.d_a_mid, dem = P.d_e_mid;
    u64 u0 = P.a_l0 ^ W64(p0K >> 0u), v0 = P.e_l3 ^ W64(p1K >> 0u);
    u64 c1 = (u0 & v0) ^ W64(K_sc >> 0u), e0 = (u0 ^ v0) ^ MR0;
    u64 u1 = P.a_l1 ^ W64(p0K >> 1u), v1 = P.e_l4 ^ W64(p1K >> 1u);
    u64 cc2 = (u1 & v1) ^ W64(K_sc >> 1u), cs1 = (u1 ^ v1) ^ W64(K_sc >> 1u);
    u64 c2 = cs1 & c1, e1 = (cs1 ^ c1) ^ MR1;
    u64 u2 = P.a_l2 ^ W64(p0K >> 2u), v2 = P.e_l5 ^ W64(p1K >> 2u);
    u64 cc3 = (u2 & v2) ^ W64(K_sc >> 2u), cs2 = (u2 ^ v2) ^ W64(K_sc >> 2u);
    u64 t2 = cs2 ^ cc2, c3 = (cs2 & cc2) | (t2 & c2), e2 = (t2 ^ c2) ^ MR2;
    u64 vp0 = e0 ^ e2, vp1 = e1 ^ e2, ca1 = vp0 & W64(dam >> 0u), ce1 = vp0 & W64(dem >> 0u);
    u64 u3 = (P.a_l3 ^ vp0) ^ W64((dam >> 0u) ^ (p0K >> 3u)), v3 = e28 ^ W64(p1K >> 3u);
    u64 cc4 = (u3 & v3) ^ W64(K_sc >> 3u), cs3 = (u3 ^ v3) ^ W64(K_sc >> 3u);
    u64 t3 = cs3 ^ cc3, c4 = (cs3 & cc3) | (t3 & c3), e3 = (t3 ^ c3) ^ MR3;
    u64 vp2 = vp0 ^ e3;
    u64 tv1 = vp1 ^ ca1, ca2 = (vp1 & ca1) | (tv1 & W64(dam >> 1u));
    u64 te1 = vp1 ^ ce1, ce2 = (vp1 & ce1) | (te1 & W64(dem >> 1u));
    u64 u4 = (P.a_l4 ^ tv1) ^ W64((dam >> 1u) ^ (p0K >> 4u)), v4 = e29 ^ W64(p1K >> 4u);
    u64 cc5 = (u4 & v4) ^ W64(K_sc >> 4u), cs4 = (u4 ^ v4) ^ W64(K_sc >> 4u);
    u64 t4 = cs4 ^ cc4, c5 = (cs4 & cc4) | (t4 & c4), e4 = (t4 ^ c4) ^ MR4;
    u64 vp3 = (e0 ^ e1) ^ e4;
    u64 tv2 = vp2 ^ ca2, ca3 = (vp2 & ca2) | (tv2 & W64(dam >> 2u));
    u64 te2 = vp2 ^ ce2, ce3 = (vp2 & ce2) | (te2 & W64(dem >> 2u));
    u64 u5 = (P.a_l5 ^ tv2) ^ W64((dam >> 2u) ^ (p0K >> 5u));
    u64 v5 = (e30 ^ vp0) ^ W64((dem >> 0u) ^ (p1K >> 5u));
    u64 cc6 = (u5 & v5) ^ W64(K_sc >> 5u), cs5 = (u5 ^ v5) ^ W64(K_sc >> 5u);
    u64 t5 = cs5 ^ cc5, c6 = (cs5 & cc5) | (t5 & c5), e5 = (t5 ^ c5) ^ MR5;
    u64 vp4 = (vp2 ^ e1) ^ e5, vp5 = (vp1 ^ e4) ^ e5;
    u64 tv3 = vp3 ^ ca3, m3 = tv3 ^ W64(dam >> 3u), ca4 = (vp3 & ca3) | (tv3 & W64(dam >> 3u));
    u64 tv4 = vp4 ^ ca4, m4 = tv4 ^ W64(dam >> 4u), ca5 = (vp4 & ca4) | (tv4 & W64(dam >> 4u));
    u64 m5  = (vp5 ^ ca5) ^ W64(dam >> 5u), m2 = tv2 ^ W64(dam >> 2u);
    u64 te3 = vp3 ^ ce3, ce4 = (vp3 & ce3) | (te3 & W64(dem >> 3u));
    u64 te4 = vp4 ^ ce4, ce5 = (vp4 & ce4) | (te4 & W64(dem >> 4u)), te5 = vp5 ^ ce5;
    u64 hi_or = (m5 | m4) | m3, hi_and = (m5 & m4) & m3;
    u64 eq64 = ((hi_or | P.m0_mk) | (m2 & P.m2_mk)) & ~((hi_and & ~P.m1_mk) & (m2 | ~P.m2_mk));
    u64 r6 = vp3 ^ vp5, r7 = vp1 ^ r6, r8 = vp0 ^ vp4, r9 = vp1 ^ vp5, r11 = e1 ^ e3, r12 = e0 ^ e4;
    u64 al0_uh3 = P.a_l0 ^ W64(uh3);
    u64 u6 = m3 ^ W64((p0K >> 6u) ^ uh0), v6 = (te1 ^ e31) ^ W64((dem >> 1u) ^ (p1K >> 6u));
    u64 cs6 = (u6 ^ v6) ^ W64(K_sc >> 6u), ca7 = (u6 & v6) ^ W64(K_sc >> 6u);
    u64 tt6 = cs6 ^ cc6, sb6 = tt6 ^ c6, cb7 = (cs6 & cc6) | (tt6 & c6);
    eq64 = eq64 & ~(sb6 ^ (r6 ^ MR6));
    u64 u7 = m4 ^ W64((p0K >> 7u) ^ uh1), v7 = te2 ^ W64((dem >> 2u) ^ (p1K >> 7u));
    u64 cs7 = (u7 ^ v7) ^ W64(K_sc >> 7u), ca8 = (u7 & v7) ^ W64(K_sc >> 7u);
    u64 tt7 = cs7 ^ ca7, sb7 = tt7 ^ cb7, cb8 = (cs7 & ca7) | (tt7 & cb7);
    eq64 = eq64 & ~(sb7 ^ (r7 ^ MR7));
    u64 u8 = m5 ^ W64((p0K >> 8u) ^ uh2), v8 = te3 ^ W64((dem >> 3u) ^ (p1K >> 8u));
    u64 cs8 = (u8 ^ v8) ^ W64(K_sc >> 8u), ca9 = (u8 & v8) ^ W64(K_sc >> 8u);
    u64 tt8 = cs8 ^ ca8, sb8 = tt8 ^ cb8, cb9 = (cs8 & ca8) | (tt8 & cb8);
    eq64 = eq64 & ~(sb8 ^ (r8 ^ MR8));
    u64 s0_9 = ~al0_uh3, s1_9 = te4 ^ W64((dem >> 4u) ^ (p1_c >> 9u));
    u64 x9 = s0_9 ^ s1_9, cs9 = x9 ^ W64(K_sc >> 9u), ca10 = (s0_9 & s1_9) | (x9 & W64(K_sc >> 9u));
    u64 tt9 = cs9 ^ ca9, sb9 = tt9 ^ cb9, cb10 = (cs9 & ca9) | (tt9 & cb9);
    eq64 = eq64 & ~(sb9 ^ (r9 ^ MR9));
    u64 u10 = P.a_l1 ^ W64(p0K >> 10u), v10 = (vp0 ^ te5) ^ W64((dem >> 0u) ^ (dem >> 5u) ^ (p1K >> 10u));
    u64 cs10 = (u10 ^ v10) ^ W64(K_sc >> 10u), ca11 = (u10 & v10) ^ W64(K_sc >> 10u);
    u64 tt10 = cs10 ^ ca10, sb10 = tt10 ^ cb10, cb11 = (cs10 & ca10) | (tt10 & cb10);
    eq64 = eq64 & ~(sb10 ^ (e0 ^ MR10));
    u64 u11 = P.a_l2 ^ W64(p0K >> 11u), v11 = (te1 ^ P.e_l0) ^ W64((dem >> 1u) ^ (p1K >> 11u));
    u64 cs11 = (u11 ^ v11) ^ W64(K_sc >> 11u), ca12 = (u11 & v11) ^ W64(K_sc >> 11u);
    u64 tt11 = cs11 ^ ca11, sb11 = tt11 ^ cb11, cb12 = (cs11 & ca11) | (tt11 & cb11);
    eq64 = eq64 & ~(sb11 ^ (r11 ^ MR11));
    u64 sb12 = (P.a_l3 ^ (te2 ^ P.e_l1)) ^ (ca12 ^ cb12);
    eq64 = eq64 & ~(sb12 ^ (r12 ^ MR12));
#undef W64
    return eq64;
}

/* CIRCUIT_BOOL_RECOVER_M_K6: Exact 218-gate 2-input Boolean lane recovery (returns (l<<6)|m, ZERO stock 32b ops!) */
ALWAYS_INLINE u32 bool_recover_m_k6(u32 lp, u32 d_hi_lo6, u32 e_hi_lo6, u32 d_hi_top4, u32 e_hi_top4, u32 dam, u32 dem, u32 uh, u32 p0_c, u32 p1_c, u32 K_sc, u32 R_c) {
    /* (1) 6-bit sub: l = (d_hi_lo6 - lp) & 63, borrow-out bl = (lp > d_hi_lo6) [27g] */
    u32 dl0=(d_hi_lo6>>0u)&1u, dl1=(d_hi_lo6>>1u)&1u, dl2=(d_hi_lo6>>2u)&1u, dl3=(d_hi_lo6>>3u)&1u, dl4=(d_hi_lo6>>4u)&1u, dl5=(d_hi_lo6>>5u)&1u;
    u32 p0=(lp>>0u)&1u, p1=(lp>>1u)&1u, p2=(lp>>2u)&1u, p3=(lp>>3u)&1u, p4=(lp>>4u)&1u, p5=(lp>>5u)&1u;
    u32 l0 = dl0 ^ p0, bb1 = (dl0 ^ 1u) & p0;
    u32 bx1 = dl1 ^ bb1, l1 = bx1 ^ p1, bb2 = bb1 ^ ((bx1 ^ 1u) & (p1 ^ bb1));
    u32 bx2 = dl2 ^ bb2, l2 = bx2 ^ p2, bb3 = bb2 ^ ((bx2 ^ 1u) & (p2 ^ bb2));
    u32 bx3 = dl3 ^ bb3, l3 = bx3 ^ p3, bb4 = bb3 ^ ((bx3 ^ 1u) & (p3 ^ bb3));
    u32 bx4 = dl4 ^ bb4, l4 = bx4 ^ p4, bb5 = bb4 ^ ((bx4 ^ 1u) & (p4 ^ bb4));
    u32 bx5 = dl5 ^ bb5, l5 = bx5 ^ p5, bl  = bb5 ^ ((bx5 ^ 1u) & (p5 ^ bb5));
    u32 l = l0 | (l1 << 1u) | (l2 << 2u) | (l3 << 3u) | (l4 << 4u) | (l5 << 5u);
    /* (2) 6-bit add: el = e_hi_lo6 + l -> only el3..5 & carry-out cel needed [24g] */
    u32 eh0=(e_hi_lo6>>0u)&1u, eh1=(e_hi_lo6>>1u)&1u, eh2=(e_hi_lo6>>2u)&1u, eh3=(e_hi_lo6>>3u)&1u, eh4=(e_hi_lo6>>4u)&1u, eh5=(e_hi_lo6>>5u)&1u;
    u32 ac1 = eh0 & l0;
    u32 ax1 = eh1 ^ l1, ac2 = (eh1 & l1) | (ax1 & ac1);
    u32 ax2 = eh2 ^ l2, ac3 = (eh2 & l2) | (ax2 & ac2);
    u32 ax3 = eh3 ^ l3, el3 = ax3 ^ ac3, ac4 = (eh3 & l3) | (ax3 & ac3);
    u32 ax4 = eh4 ^ l4, el4 = ax4 ^ ac4, ac5 = (eh4 & l4) | (ax4 & ac4);
    u32 ax5 = eh5 ^ l5, el5 = ax5 ^ ac5, cel = (eh5 & l5) | (ax5 & ac5);
    /* (3) 4-bit sub d28 = (d_hi_top4 - uh - bl) & 15 [17g] + 3-bit add eu0..2 = (e_hi_top4 + uh + cel) & 7 [12g] */
    u32 dt0=(d_hi_top4>>0u)&1u, dt1=(d_hi_top4>>1u)&1u, dt2=(d_hi_top4>>2u)&1u, dt3=(d_hi_top4>>3u)&1u;
    u32 uh0=(uh>>0u)&1u, uh1=(uh>>1u)&1u, uh2=(uh>>2u)&1u, uh3=(uh>>3u)&1u;
    u32 dx0 = dt0 ^ bl,  d28_0 = dx0 ^ uh0, db1 = bl  ^ ((dx0 ^ 1u) & (uh0 ^ bl));
    u32 dx1 = dt1 ^ db1, d28_1 = dx1 ^ uh1, db2 = db1 ^ ((dx1 ^ 1u) & (uh1 ^ db1));
    u32 dx2 = dt2 ^ db2, d28_2 = dx2 ^ uh2, db3 = db2 ^ ((dx2 ^ 1u) & (uh2 ^ db2));
    u32 d28_3 = (dt3 ^ db3) ^ uh3;
    u32 d28 = d28_0 | (d28_1 << 1u) | (d28_2 << 2u) | (d28_3 << 3u);
    u32 et0=(e_hi_top4>>0u)&1u, et1=(e_hi_top4>>1u)&1u, et2=(e_hi_top4>>2u)&1u;
    u32 ux0 = et0 ^ uh0, eu0 = ux0 ^ cel, uc1 = (et0 & uh0) | (ux0 & cel);
    u32 ux1 = et1 ^ uh1, eu1 = ux1 ^ uc1, uc2 = (et1 & uh1) | (ux1 & uc1);
    u32 eu2 = (et2 ^ uh2) ^ uc2;
    u32 mr0 = ((lp >> 0u) & 1u) ^ ((lp >> 2u) & 1u) ^ ((lp >> 3u) & 1u) ^ ((lp >> 4u) & 1u) ^ ((d28 >> 1u) & 1u) ^ ((d28 >> 2u) & 1u) ^ ((R_c >> 0u) & 1u);
    u32 mr1 = ((lp >> 0u) & 1u) ^ ((lp >> 1u) & 1u) ^ ((lp >> 3u) & 1u) ^ ((lp >> 4u) & 1u) ^ ((lp >> 5u) & 1u) ^ ((d28 >> 2u) & 1u) ^ ((d28 >> 3u) & 1u) ^ ((R_c >> 1u) & 1u);
    u32 mr2 = ((lp >> 1u) & 1u) ^ ((lp >> 2u) & 1u) ^ ((lp >> 3u) & 1u) ^ ((d28 >> 0u) & 1u) ^ ((d28 >> 1u) & 1u) ^ ((d28 >> 3u) & 1u) ^ ((R_c >> 2u) & 1u);
    u32 mr3 = ((lp >> 0u) & 1u) ^ ((lp >> 3u) & 1u) ^ ((lp >> 4u) & 1u) ^ ((lp >> 5u) & 1u) ^ ((d28 >> 1u) & 1u) ^ ((R_c >> 3u) & 1u);
    u32 mr4 = ((lp >> 1u) & 1u) ^ ((lp >> 4u) & 1u) ^ ((lp >> 5u) & 1u) ^ ((d28 >> 0u) & 1u) ^ ((d28 >> 2u) & 1u) ^ ((R_c >> 4u) & 1u);
    u32 mr5 = ((lp >> 0u) & 1u) ^ ((lp >> 3u) & 1u) ^ ((lp >> 4u) & 1u) ^ ((lp >> 5u) & 1u) ^ ((d28 >> 0u) & 1u) ^ ((d28 >> 2u) & 1u) ^ ((d28 >> 3u) & 1u) ^ ((R_c >> 5u) & 1u);
    u32 s0_0 = l0 ^ ((p0_c >> 0u) & 1u), s1_0 = el3 ^ ((p1_c >> 0u) & 1u), k0 = (K_sc >> 0u) & 1u;
    u32 x0 = s0_0 ^ s1_0, c1 = (s0_0 & s1_0) | (x0 & k0), e0 = (x0 ^ k0) ^ mr0;
    u32 s0_1 = l1 ^ ((p0_c >> 1u) & 1u), s1_1 = el4 ^ ((p1_c >> 1u) & 1u), k1 = (K_sc >> 1u) & 1u;
    u32 x1 = s0_1 ^ s1_1, cc2 = (s0_1 & s1_1) | (x1 & k1), cs1 = x1 ^ k1, c2 = cs1 & c1, e1 = (cs1 ^ c1) ^ mr1;
    u32 s0_2 = l2 ^ ((p0_c >> 2u) & 1u), s1_2 = el5 ^ ((p1_c >> 2u) & 1u), k2 = (K_sc >> 2u) & 1u;
    u32 x2 = s0_2 ^ s1_2, cc3 = (s0_2 & s1_2) | (x2 & k2), cs2 = x2 ^ k2, t2 = cs2 ^ cc2, c3 = (cs2 & cc2) | (t2 & c2), e2 = (t2 ^ c2) ^ mr2;
    u32 vp0 = e0 ^ e2, vp1 = e1 ^ e2, d0 = (dam >> 0u) & 1u, m0 = vp0 ^ d0, ca1 = vp0 & d0;
    u32 s0_3 = (l3 ^ m0) ^ ((p0_c >> 3u) & 1u), s1_3 = eu0 ^ ((p1_c >> 3u) & 1u), k3 = (K_sc >> 3u) & 1u;
    u32 x3 = s0_3 ^ s1_3, cc4 = (s0_3 & s1_3) | (x3 & k3), cs3 = x3 ^ k3, t3 = cs3 ^ cc3, c4 = (cs3 & cc3) | (t3 & c3), e3 = (t3 ^ c3) ^ mr3;
    u32 vp2 = vp0 ^ e3, d1 = (dam >> 1u) & 1u, tv1 = vp1 ^ ca1, m1 = tv1 ^ d1, ca2 = (vp1 & ca1) | (tv1 & d1);
    u32 s0_4 = (l4 ^ m1) ^ ((p0_c >> 4u) & 1u), s1_4 = eu1 ^ ((p1_c >> 4u) & 1u), k4 = (K_sc >> 4u) & 1u;
    u32 x4 = s0_4 ^ s1_4, cc5 = (s0_4 & s1_4) | (x4 & k4), cs4 = x4 ^ k4, t4 = cs4 ^ cc4, c5 = (cs4 & cc4) | (t4 & c4), e4 = (t4 ^ c4) ^ mr4;
    u32 vp3 = (e0 ^ e1) ^ e4, d2 = (dam >> 2u) & 1u, tv2 = vp2 ^ ca2, m2 = tv2 ^ d2, ca3 = (vp2 & ca2) | (tv2 & d2);
    u32 s0_5 = (l5 ^ m2) ^ ((p0_c >> 5u) & 1u), s1_5 = (eu2 ^ vp0) ^ (((dem >> 0u) ^ (p1_c >> 5u)) & 1u), k5 = (K_sc >> 5u) & 1u;
    u32 x5 = s0_5 ^ s1_5, cs5 = x5 ^ k5, e5 = ((cs5 ^ cc5) ^ c5) ^ mr5;
    u32 vp4 = (vp2 ^ e1) ^ e5, vp5 = (vp1 ^ e4) ^ e5;
    u32 d3 = (dam >> 3u) & 1u, tv3 = vp3 ^ ca3, m3 = tv3 ^ d3, ca4 = (vp3 & ca3) | (tv3 & d3);
    u32 d4 = (dam >> 4u) & 1u, tv4 = vp4 ^ ca4, m4 = tv4 ^ d4, ca5 = (vp4 & ca4) | (tv4 & d4);
    u32 m5 = (vp5 ^ ca5) ^ ((dam >> 5u) & 1u);
    u32 m  = m0 | (m1 << 1u) | (m2 << 2u) | (m3 << 3u) | (m4 << 4u) | (m5 << 5u);
    return (l << 6u) | m;
}

LOCAL_NOINLINE u32 confirm_candidate_r45(blk16_t b0, state8_t cv1, u32 w0) {
    u32 a = cv1.w[0], b = cv1.w[1], c = cv1.w[2], d = cv1.w[3];
    u32 e = cv1.w[4], f = cv1.w[5], g = cv1.w[6], h = cv1.w[7];
    u32 t1_0 = h + S1(e) + CH(e, f, g) + SHA256_K_0 + w0;
    u32 a0 = t1_0 + S0(a) + MAJ(a, b, c), e0 = d + t1_0;
    u32 w1 = g_c_A1 - g - S1(e0) - CH(e0, e, f) - SHA256_K_1 - S0(a0) - MAJ(a0, a, b);
    u32 t1_1 = g + S1(e0) + CH(e0, e, f) + SHA256_K_1 + w1;
    u32 a1 = t1_1 + S0(a0) + MAJ(a0, a, b), e1 = c + t1_1;
    u32 w2 = g_c_A2 - f - S1(e1) - CH(e1, e0, e) - SHA256_K_2 - S0(a1) - MAJ(a1, a0, a);
    u32 t1_2 = f + S1(e1) + CH(e1, e0, e) + SHA256_K_2 + w2;
    u32 a2 = t1_2 + S0(a1) + MAJ(a1, a0, a), e2 = b + t1_2;
    u32 w3 = g_c_A3 - e - S1(e2) - CH(e2, e1, e0) - SHA256_K_3 - S0(a2) - MAJ(a2, a1, a0);
    u32 t1_3 = e + S1(e2) + CH(e2, e1, e0) + SHA256_K_3 + w3;
    u32 a3 = t1_3 + S0(a2) + MAJ(a2, a1, a0), e3 = a + t1_3;
    u32 w4 = g_c_A4 - e0 - S1(e3) - CH(e3, e2, e1) - SHA256_K_4 - S0(a3) - MAJ(a3, a2, a1);
    u32 t1_4 = e0 + S1(e3) + CH(e3, e2, e1) + SHA256_K_4 + w4;
    u32 a4 = t1_4 + S0(a3) + MAJ(a3, a2, a1), e4 = a0 + t1_4;
    u32 w5 = g_c_A5 - e1 - S1(e4) - CH(e4, e3, e2) - SHA256_K_5 - S0(a4) - MAJ(a4, a3, a2);
    u32 t1_5 = e1 + S1(e4) + CH(e4, e3, e2) + SHA256_K_5 + w5;
    u32 a5 = t1_5 + S0(a4) + MAJ(a4, a3, a2), e5 = a1 + t1_5;
    u32 w6 = g_c_A6 - e2 - S1(e5) - CH(e5, e4, e3) - SHA256_K_6 - S0(a5) - MAJ(a5, a4, a3);
    u32 t1_6 = e2 + S1(e5) + CH(e5, e4, e3) + SHA256_K_6 + w6;
    u32 a6 = t1_6 + S0(a5) + MAJ(a5, a4, a3), e6 = a2 + t1_6;
    u32 w7 = g_c_A7 - e3 - S1(e6) - CH(e6, e5, e4) - SHA256_K_7 - S0(a6) - MAJ(a6, a5, a4);
    u32 t1_7 = e3 + S1(e6) + CH(e6, e5, e4) + SHA256_K_7 + w7;
    u32 a7 = t1_7 + S0(a6) + MAJ(a6, a5, a4), e7 = a3 + t1_7;
    u32 w8 = g_c_A8 - e4 - S1(e7) - CH(e7, e6, e5) - SHA256_K_8 - S0(a7) - MAJ(a7, a6, a5);

    blk16_t ml, mr;
    ml.w[0]=w0; mr.w[0]=w0; ml.w[1]=w1; mr.w[1]=w1; ml.w[2]=w2; mr.w[2]=w2; ml.w[3]=w3; mr.w[3]=w3;
    ml.w[4]=w4; mr.w[4]=w4; ml.w[5]=w5; mr.w[5]=w5; ml.w[6]=w6; mr.w[6]=w6; ml.w[7]=w7; mr.w[7]=w7;
    ml.w[8]=w8; mr.w[8]=w8;
    ml.w[9]  = g_p0_w9_wit; mr.w[9]  = g_p0_w9_wit + g_p0_dw9;
    ml.w[10] = g_c_WL_10;   mr.w[10] = g_c_WL_10   + g_c_DW10;
    ml.w[11] = g_c_WL_11;   mr.w[11] = g_c_WL_11   + g_c_DW11;
    ml.w[12] = g_c_WL_12;   mr.w[12] = g_c_WL_12   + g_c_DW12;
    ml.w[13] = g_c_WL_13;   mr.w[13] = g_c_WL_13   + g_c_DW13;
    ml.w[14] = g_c_WL_14;   mr.w[14] = g_c_WL_14   + R45_DW14;
    ml.w[15] = g_c_WL_15;   mr.w[15] = g_c_WL_15   + R45_DW15;

    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (w19 != g_c_W19) return 0u;

    /* 25b-CG Floating-W[20] (64 disjoint-support k6 words around 0x1108A00A) + exact dynamic 2q-SG(ca_v, ce_v) */
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    u32 dw20_k = w20 ^ R45_W20_L;
    if ((dw20_k & ~R45_K6_SUP) != 0u) return 0u;
    if ((((dw20_k >> 4u) ^ (dw20_k >> 23u)) & 1u) != 0u) return 0u;
    if ((((dw20_k >> 2u) ^ (dw20_k >> 21u)) & 1u) != 0u) return 0u;
    if ((((dw20_k >> 2u) ^ (dw20_k >> 30u)) & 1u) != 0u) return 0u;
    u32 t1_20v = g_c_L20_7 + S1(g_c_L20_4) + CH(g_c_L20_4, g_c_L20_5, g_c_L20_6) + SHA256_K_20 + w20;
    u32 a20_v  = t1_20v + S0(g_c_L20_0) + MAJ(g_c_L20_0, g_c_L20_1, g_c_L20_2);
    u32 e20_v  = g_c_L20_3 + t1_20v;
    u32 t1_21v = g_c_L20_6 + S1(e20_v) + CH(e20_v, g_c_L20_4, g_c_L20_5) + SHA256_K_21;
    u32 ca_v   = t1_21v + S0(a20_v) + MAJ(a20_v, g_c_L20_0, g_c_L20_1);
    u32 ce_v   = g_c_L20_2 + t1_21v;
    u32 w21 = s1(w19)      + ml.w[14] + s0(ml.w[6]) + ml.w[5];
    if (ds0_add(w21, B31_DK) != (0u - R45_DW20) || ds1_add(w21, B31_DK) != R45_IMG21) return 0u;
    if (((ca_v + w21) & CORE_XA) != RING_APM || ((ce_v + w21) & CORE_ME4_2Q) != CORE_VE4_2Q) return 0u;

    if (g_win_n_g1 >= R45_CAP_G1) return 0u;
    g_win_n_g1 = g_win_n_g1 + 1u;

    state8_t dL = compress45_reg(cv1, ml);
    state8_t dR = compress45_reg(cv1, mr);
    u32 diff = (dL.w[0] ^ dR.w[0]) | (dL.w[1] ^ dR.w[1]) | (dL.w[2] ^ dR.w[2]) | (dL.w[3] ^ dR.w[3])
             | (dL.w[4] ^ dR.w[4]) | (dL.w[5] ^ dR.w[5]) | (dL.w[6] ^ dR.w[6]) | (dL.w[7] ^ dR.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r45_out_m0[4u * (i)], b0.w[(i)]); \
        store_u32_be(&g_r45_out_m1[4u * (i)], b0.w[(i)]); \
        store_u32_be(&g_r45_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r45_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);  OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11); OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r45_found = 1u;
    return 1u;
}

typedef struct {
    blk16_t b0;
    state8_t cv1;
    u32 c_a0, c_e0, c_w1, c16_core, w0_0;
    u32 d_a_mid, d_e_mid, d_hi_lo6, e_hi_lo6, d_hi_top4, e_hi_top4, ms, me;
} r45v7_p2cv_t;
static r45v7_p2cv_t g_p2_cv;
static u64 g_so_lo13 = 0ULL;
static u32 g_so_w16 = 0u;

/* Exact scalar lane recovery + full-32b W[16] check on rare lo13 triggers (ZERO per-CV_1 cap -> B_det_1cv = 262,144!) */
LOCAL_NOINLINE u32 check_p2_k6_lo13_hits(u64 eq64, u32 jo, u32 uh, u32 p0_c, u32 p1_c, u32 K_sc, u32 R_c) {
    u32 c_a0 = g_p2_cv.c_a0, c_e0 = g_p2_cv.c_e0, c_w1 = g_p2_cv.c_w1, c16_core = g_p2_cv.c16_core;
    u32 w0_0 = g_p2_cv.w0_0, dam = g_p2_cv.d_a_mid, dem = g_p2_cv.d_e_mid;
    u32 d_hi_lo6 = g_p2_cv.d_hi_lo6, e_hi_lo6 = g_p2_cv.e_hi_lo6;
    u32 d_hi_top4 = g_p2_cv.d_hi_top4, e_hi_top4 = g_p2_cv.e_hi_top4;
    u32 cv0 = g_p2_cv.cv1.w[0], cv1w = g_p2_cv.cv1.w[1], cv4 = g_p2_cv.cv1.w[4], cv5 = g_p2_cv.cv1.w[5];
    u64 m_al = eq64;
    for (u32 iter = 0u; iter < 64u && m_al != 0ULL; iter++) {
        u32 lp = bool_ctz64(m_al);
        m_al = m_al & (m_al - 1ULL);
        g_so_lo13 = g_so_lo13 + 1ULL;
        u32 lm = bool_recover_m_k6(lp, d_hi_lo6, e_hi_lo6, d_hi_top4, e_hi_top4, dam, dem, uh, p0_c, p1_c, K_sc, R_c);
        u32 m  = lm & 63u, l = lm >> 6u;
        u32 w0 = w0_0 + jo + (m << 16u) + (l << 22u) + (uh << 28u);
        u32 a0 = c_a0 + w0, e0v = c_e0 + w0;
        u32 w1 = c_w1 - bool_S0_64(a0) - MAJ(a0, cv0, cv1w) - bool_S1_64(e0v) - CH(e0v, cv4, cv5);
        if ((bool_s0_61(w1) + w0) == c16_core) {
            g_so_w16 = g_so_w16 + 1u;
            if (confirm_candidate_r45(g_p2_cv.b0, g_p2_cv.cv1, w0)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 run_p2_cv1_k6_lo13(r45v7_p2k6_t P, u32 j_base, u32 E_0, u32 D_0) {
    u32 cv0 = g_p2_cv.cv1.w[0], cv1w = g_p2_cv.cv1.w[1], cv4 = g_p2_cv.cv1.w[4], cv5 = g_p2_cv.cv1.w[5];
    u32 c_w1 = g_p2_cv.c_w1;
    for (u32 jo = 0u; jo < 256u; jo++) {
        u32 a0_lo = j_base + jo, e0_lo = (E_0 + jo) & 0xFFFFu, d_lo = (D_0 - jo) & 0xFFFFu;
        u32 maj_lo = MAJ(a0_lo, cv0, cv1w) & 0x1FFFu;
        u32 ch_lo  = CH(e0_lo, cv4, cv5) & 0x1FFFu;
        u32 p0_c = (~S0(a0_lo)) & 0x1FFFu;
        u32 p1_c = (~S1(e0_lo)) & 0x1FFFu;
        u32 K_sc = (c_w1 - maj_lo - ch_lo + 2u) & 0x1FFFu;
        u32 R_c  = (inv_s0_lo13_u16(d_lo) ^ R45_INV63_16_LO13) & 0x1FFFu;
        for (u32 uh = 0u; uh < 16u; uh++) {
            u64 eq64 = bool_r45_k6_lo13_step(P, p0_c, p1_c, K_sc, R_c, uh);
            if (eq64 != 0ULL) {
                if (check_p2_k6_lo13_hits(eq64, jo, uh, p0_c, p1_c, K_sc, R_c)) return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 run_so_block_r45(u64 win_hi, u64 win_lo, u32 st, u32 so) {
    u32 a1_core = g_c_A1, c16_core = g_c_C16;
    u32 so_acc = 0u;
    g_so_lo13 = 0ULL; g_so_w16 = 0u;

#define R45_B0_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)

    for (u32 sih = 0u; sih < R45_SUB_IN_HI; sih++) {
    for (u32 sil = 0u; sil < R45_SUB_IN_LO; sil++) {
        if (so_acc >= R45_SO_CAP_ACC || g_so_lo13 >= R45_SO_CAP_LO13 || g_so_w16 >= R45_SO_CAP_W16) return 0u;
        /* Keyed Block-0: 256-bit fresh input coins g_coin0..g_coin7 in B_0[0..7] + unique 224-bit Phase-2 counter + domain tag in B_0[8..15] */
        blk16_t b0;
        u32 w0  = g_coin0,          w1  = g_coin1;
        u32 w2  = g_coin2,          w3  = g_coin3;
        u32 w4  = g_coin4,          w5  = g_coin5;
        u32 w6  = g_coin6,          w7  = g_coin7;
        u32 w8  = (u32)win_lo,      w9  = (u32)(win_lo >> 32u);
        u32 w10 = (u32)win_hi,      w11 = (u32)(win_hi >> 32u);
        u32 w12 = st,               w13 = so;
        u32 w14 = (sih << 16u) | sil, w15 = 0x52343557u;
        b0.w[0]=w0;   b0.w[1]=w1;   b0.w[2]=w2;   b0.w[3]=w3;
        b0.w[4]=w4;   b0.w[5]=w5;   b0.w[6]=w6;   b0.w[7]=w7;
        b0.w[8]=w8;   b0.w[9]=w9;   b0.w[10]=w10; b0.w[11]=w11;
        b0.w[12]=w12; b0.w[13]=w13; b0.w[14]=w14; b0.w[15]=w15;

        u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
        u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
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
        u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44;
            R45_B0_STEP(SHA256_K_16, w16, w14, w9, w1, w0);
            R45_B0_STEP(SHA256_K_17, w17, w15, w10, w2, w1);
            R45_B0_STEP(SHA256_K_18, w18, w16, w11, w3, w2);
            R45_B0_STEP(SHA256_K_19, w19, w17, w12, w4, w3);
            R45_B0_STEP(SHA256_K_20, w20, w18, w13, w5, w4);
            R45_B0_STEP(SHA256_K_21, w21, w19, w14, w6, w5);
            R45_B0_STEP(SHA256_K_22, w22, w20, w15, w7, w6);
            R45_B0_STEP(SHA256_K_23, w23, w21, w16, w8, w7);
            R45_B0_STEP(SHA256_K_24, w24, w22, w17, w9, w8);
            R45_B0_STEP(SHA256_K_25, w25, w23, w18, w10, w9);
            R45_B0_STEP(SHA256_K_26, w26, w24, w19, w11, w10);
            R45_B0_STEP(SHA256_K_27, w27, w25, w20, w12, w11);
            R45_B0_STEP(SHA256_K_28, w28, w26, w21, w13, w12);
            R45_B0_STEP(SHA256_K_29, w29, w27, w22, w14, w13);
            R45_B0_STEP(SHA256_K_30, w30, w28, w23, w15, w14);
            R45_B0_STEP(SHA256_K_31, w31, w29, w24, w16, w15);
            R45_B0_STEP(SHA256_K_32, w32, w30, w25, w17, w16);
            R45_B0_STEP(SHA256_K_33, w33, w31, w26, w18, w17);
            R45_B0_STEP(SHA256_K_34, w34, w32, w27, w19, w18);
            R45_B0_STEP(SHA256_K_35, w35, w33, w28, w20, w19);
            R45_B0_STEP(SHA256_K_36, w36, w34, w29, w21, w20);
            R45_B0_STEP(SHA256_K_37, w37, w35, w30, w22, w21);
            R45_B0_STEP(SHA256_K_38, w38, w36, w31, w23, w22);
            R45_B0_STEP(SHA256_K_39, w39, w37, w32, w24, w23);
            R45_B0_STEP(SHA256_K_40, w40, w38, w33, w25, w24);
            R45_B0_STEP(SHA256_K_41, w41, w39, w34, w26, w25);
            R45_B0_STEP(SHA256_K_42, w42, w40, w35, w27, w26);
            R45_B0_STEP(SHA256_K_43, w43, w41, w36, w28, w27);
            R45_B0_STEP(SHA256_K_44, w44, w42, w37, w29, w28);

        state8_t cv1;
        cv1.w[0] = a + SHA256_IV_0; cv1.w[1] = b + SHA256_IV_1; cv1.w[2] = c + SHA256_IV_2; cv1.w[3] = d + SHA256_IV_3;
        cv1.w[4] = e + SHA256_IV_4; cv1.w[5] = f + SHA256_IV_5; cv1.w[6] = g + SHA256_IV_6; cv1.w[7] = h + SHA256_IV_7;

        u32 c_t1_0 = cv1.w[7] + S1(cv1.w[4]) + CH(cv1.w[4], cv1.w[5], cv1.w[6]) + SHA256_K_0;
        u32 c_a0   = c_t1_0 + S0(cv1.w[0]) + MAJ(cv1.w[0], cv1.w[1], cv1.w[2]);
        u32 c_e0   = cv1.w[3] + c_t1_0;
        u32 w0_zero = 0u - c_a0;
        u32 E_z = c_e0 + w0_zero, D_z = c16_core - w0_zero;
        u32 j_cut_e = ((E_z & 0xFFFFu) != 0u) ? (65536u - (E_z & 0xFFFFu)) : 65536u;
        u32 j_cut_d = (D_z & 0xFFFFu) + 1u;
        u32 j_base = 0u;
        if (j_cut_e < 256u || j_cut_d < 256u) {
            j_base = 256u;
            if ((j_cut_e >= 256u && j_cut_e < 512u) || (j_cut_d >= 256u && j_cut_d < 512u)) j_base = 512u;
        }
        u32 w0_0 = w0_zero + j_base, E_0 = c_e0 + w0_0, D_0 = c16_core - w0_0;
        u32 e_mid0 = (E_0 >> 16u) & 63u, d_mid0 = (D_0 >> 16u) & 63u;
        u32 m_cut_e = (e_mid0 == 0u) ? 64u : (64u - e_mid0);
        u32 m_cut_d = d_mid0 + 1u;
        u32 lo_cut  = (m_cut_e < m_cut_d) ? m_cut_e : m_cut_d;
        u32 hi_cut  = (m_cut_e < m_cut_d) ? m_cut_d : m_cut_e;
        u32 mode = 3u, ms = 0u, me = 56u;
        if (lo_cut >= 56u) { mode = 0u; ms = 0u; me = 56u; }
        else if (hi_cut <= 8u) { mode = 1u; ms = 8u; me = 64u; }
        else if (lo_cut <= 4u && hi_cut >= 60u) { mode = 2u; ms = 4u; me = 60u; }
        if (mode == 3u) continue;

        so_acc = so_acc + 1u;
        u32 c_e22 = (ms >= m_cut_e) ? 1u : 0u;
        u32 b_d22 = (ms >= m_cut_d) ? 1u : 0u;
        u32 e_hi_seg = ((E_0 >> 22u) + c_e22) & 1023u;
        u32 d_hi_seg = ((D_0 >> 22u) - b_d22) & 1023u;
        u32 d_a_mid  = (d_mid0 + 1u) & 63u;
        u32 d_e_mid  = (d_mid0 + 1u + e_mid0) & 63u;

        r45v7_p2k6_t P = prep_p2_k6_cv1(d_hi_seg, e_hi_seg, d_a_mid, d_e_mid, mode, ms, me);
        g_p2_cv.b0 = b0; g_p2_cv.cv1 = cv1;
        g_p2_cv.c_a0 = c_a0; g_p2_cv.c_e0 = c_e0; g_p2_cv.c_w1 = a1_core - cv1.w[6] - SHA256_K_1;
        g_p2_cv.c16_core = c16_core; g_p2_cv.w0_0 = w0_0;
        g_p2_cv.d_a_mid = d_a_mid; g_p2_cv.d_e_mid = d_e_mid;
        g_p2_cv.d_hi_lo6 = P.d_hi_lo6; g_p2_cv.e_hi_lo6 = P.e_hi_lo6;
        g_p2_cv.d_hi_top4 = P.d_hi_top4; g_p2_cv.e_hi_top4 = P.e_hi_top4;
        g_p2_cv.ms = ms; g_p2_cv.me = me;
        if (run_p2_cv1_k6_lo13(P, j_base, E_0, D_0)) return 1u;
    }
    }
#undef R45_B0_STEP
    return 0u;
}

LOCAL_NOINLINE u32 run_window_r45(u64 win_hi, u64 win_lo) {
    g_win_n_g1 = 0u;
    for (u32 st = 0u; st < R45_SUB_TOP; st++) {
        for (u32 so = 0u; so < R45_SUB_OUT; so++) {
            if (run_so_block_r45(win_hi, win_lo, st, so)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r45(void) {
    const u64 lim_hi = R45_G_WIN_HI, lim_lo = R45_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r45(hi, lo)) return 1u;
        lo = lo + 1ULL;
        if (lo == 0ULL) hi = hi + 1ULL;
    }
    return 0u;
}

/* ==========================================================================================
 * PHASE 0: CAPPED DETERMINISTIC PARAMETER VERIFICATION, W[9] WITNESS SCAN & INLINED CHACHA20 KEY INIT
 * ========================================================================================== */
LOCAL_NOINLINE u32 preprocess_select_w9_witness_r45(void) {
    /* (0) Inline 64-round FIPS-180-4 SHA-256 epoch-0 key derivation (0 callee calls in Phase 0 -> strict Class-77 partition!) */
    u32 kw0=g_coin0,kw1=g_coin1,kw2=g_coin2,kw3=g_coin3,kw4=g_coin4,kw5=g_coin5,kw6=g_coin6,kw7=g_coin7;
    u32 kw8=(u32)(0ULL),kw9=(u32)((0ULL)>>32u),kw10=(u32)(0ULL),kw11=(u32)((0ULL)>>32u);
    u32 kw12=0x52343556u,kw13=0x37434841u,kw14=0x80000000u,kw15=0x000001C0u;
    u32 ka=0x6a09e667u,kb=0xbb67ae85u,kc=0x3c6ef372u,kd=0xa54ff53au,ke=0x510e527fu,kf=0x9b05688cu,kg=0x1f83d9abu,kh=0x5be0cd19u,kt1,kt2;
#define S256_R(w,k) do{kt1=kh+S1(ke)+CH(ke,kf,kg)+(k)+(w);kt2=S0(ka)+MAJ(ka,kb,kc);kh=kg;kg=kf;kf=ke;ke=kd+kt1;kd=kc;kc=kb;kb=ka;ka=kt1+kt2;}while(0)
#define S256_X(wi,wa,wb,wc,k) do{(wi)=s1(wa)+(wb)+s0(wc)+(wi);S256_R((wi),(k));}while(0)
 S256_R(kw0,0x428a2f98u); S256_R(kw1,0x71374491u); S256_R(kw2,0xb5c0fbcfu); S256_R(kw3,0xe9b5dba5u);
 S256_R(kw4,0x3956c25bu); S256_R(kw5,0x59f111f1u); S256_R(kw6,0x923f82a4u); S256_R(kw7,0xab1c5ed5u);
 S256_R(kw8,0xd807aa98u); S256_R(kw9,0x12835b01u); S256_R(kw10,0x243185beu); S256_R(kw11,0x550c7dc3u);
 S256_R(kw12,0x72be5d74u); S256_R(kw13,0x80deb1feu); S256_R(kw14,0x9bdc06a7u); S256_R(kw15,0xc19bf174u);
 S256_X(kw0,kw14,kw9,kw1,0xe49b69c1u); S256_X(kw1,kw15,kw10,kw2,0xefbe4786u); S256_X(kw2,kw0,kw11,kw3,0x0fc19dc6u); S256_X(kw3,kw1,kw12,kw4,0x240ca1ccu);
 S256_X(kw4,kw2,kw13,kw5,0x2de92c6fu); S256_X(kw5,kw3,kw14,kw6,0x4a7484aau); S256_X(kw6,kw4,kw15,kw7,0x5cb0a9dcu); S256_X(kw7,kw5,kw0,kw8,0x76f988dau);
 S256_X(kw8,kw6,kw1,kw9,0x983e5152u); S256_X(kw9,kw7,kw2,kw10,0xa831c66du); S256_X(kw10,kw8,kw3,kw11,0xb00327c8u); S256_X(kw11,kw9,kw4,kw12,0xbf597fc7u);
 S256_X(kw12,kw10,kw5,kw13,0xc6e00bf3u); S256_X(kw13,kw11,kw6,kw14,0xd5a79147u); S256_X(kw14,kw12,kw7,kw15,0x06ca6351u); S256_X(kw15,kw13,kw8,kw0,0x14292967u);
 S256_X(kw0,kw14,kw9,kw1,0x27b70a85u); S256_X(kw1,kw15,kw10,kw2,0x2e1b2138u); S256_X(kw2,kw0,kw11,kw3,0x4d2c6dfcu); S256_X(kw3,kw1,kw12,kw4,0x53380d13u);
 S256_X(kw4,kw2,kw13,kw5,0x650a7354u); S256_X(kw5,kw3,kw14,kw6,0x766a0abbu); S256_X(kw6,kw4,kw15,kw7,0x81c2c92eu); S256_X(kw7,kw5,kw0,kw8,0x92722c85u);
 S256_X(kw8,kw6,kw1,kw9,0xa2bfe8a1u); S256_X(kw9,kw7,kw2,kw10,0xa81a664bu); S256_X(kw10,kw8,kw3,kw11,0xc24b8b70u); S256_X(kw11,kw9,kw4,kw12,0xc76c51a3u);
 S256_X(kw12,kw10,kw5,kw13,0xd192e819u); S256_X(kw13,kw11,kw6,kw14,0xd6990624u); S256_X(kw14,kw12,kw7,kw15,0xf40e3585u); S256_X(kw15,kw13,kw8,kw0,0x106aa070u);
 S256_X(kw0,kw14,kw9,kw1,0x19a4c116u); S256_X(kw1,kw15,kw10,kw2,0x1e376c08u); S256_X(kw2,kw0,kw11,kw3,0x2748774cu); S256_X(kw3,kw1,kw12,kw4,0x34b0bcb5u);
 S256_X(kw4,kw2,kw13,kw5,0x391c0cb3u); S256_X(kw5,kw3,kw14,kw6,0x4ed8aa4au); S256_X(kw6,kw4,kw15,kw7,0x5b9cca4fu); S256_X(kw7,kw5,kw0,kw8,0x682e6ff3u);
 S256_X(kw8,kw6,kw1,kw9,0x748f82eeu); S256_X(kw9,kw7,kw2,kw10,0x78a5636fu); S256_X(kw10,kw8,kw3,kw11,0x84c87814u); S256_X(kw11,kw9,kw4,kw12,0x8cc70208u);
 S256_X(kw12,kw10,kw5,kw13,0x90befffau); S256_X(kw13,kw11,kw6,kw14,0xa4506cebu); S256_X(kw14,kw12,kw7,kw15,0xbef9a3f7u); S256_X(kw15,kw13,kw8,kw0,0xc67178f2u);
#undef S256_X
#undef S256_R
    g_rng_key0=ka+0x6a09e667u;g_rng_key1=kb+0xbb67ae85u;g_rng_key2=kc+0x3c6ef372u;g_rng_key3=kd+0xa54ff53au;
    g_rng_key4=ke+0x510e527fu;g_rng_key5=kf+0x9b05688cu;g_rng_key6=kg+0x1f83d9abu;g_rng_key7=kh+0x5be0cd19u;
    /* (1) Verify unique W14_CONST=0x3F198FFB across P0_W14_SCAN_CAP=65,536 words (0x3F190000..0x3F19FFFF) */
    u32 w14_ok = 0u, w14_found = 0u;
    u32 y14_req = 0u - R45_DW13, s14_req = R45_DW16 - R45_DW9;
    for (u32 k = 0u; k < P0_W14_SCAN_CAP; k++) {
        u32 w14_c = 0x3F190000u + k;
        if (ds0_add(w14_c, R45_DW14) == y14_req && ds1_add(w14_c, R45_DW14) == s14_req && w14_ok == 0u) {
            w14_ok = 1u; w14_found = w14_c;
        }
    }
    if (w14_ok == 0u) return 0u;
    /* (2) Complete 2^32 loop-capped scan from 0u to locate W[9]^L witness satisfying ds0_add(w9, DW9) == -DW17 */
    u32 w9_ok = 0u, w9_found = 0u;
    for (u32 hi = 0u; hi < P0_W9_HI_CAP && w9_ok == 0u; hi++) {
        for (u32 lo = 0u; lo < P0_W9_LO_CAP && w9_ok == 0u; lo++) {
            u32 w9_c = (hi << 16u) | lo;
            if (ds0_add(w9_c, R45_DW9) == R45_NEG_DW17) {
                w9_ok = 1u; w9_found = w9_c;
            }
        }
    }
    if (w9_ok == 0u) return 0u;
    g_p0_dw9 = R45_DW9;
    g_p0_w14_const = w14_found;
    g_p0_t10 = 0u - (R45_DW18 + R45_DW9);
    g_p0_w9_wit = w9_found;
    return 1u;
}

u32 r45_p9_cg25_v7_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
    g_coin0     = coins0; g_coin1 = coins1; g_coin2 = coins2; g_coin3 = coins3;
    g_coin4     = coins4; g_coin5 = coins5; g_coin6 = coins6; g_coin7 = coins7;
    g_ncores    = 0u;
    g_r45_found = 0u;
    g_rng_ctr_0 = 0ULL; g_rng_ctr_1 = 0ULL; g_rng_ctr_2 = 0ULL; g_rng_ctr_3 = 0ULL;
    if (!preprocess_select_w9_witness_r45()) return 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r45();
}
```

---

## Appendix F: Uncapped Whole-Unit `B_det` Ceilings & Participant-Run / Organizer-Run Census Receipts (`H8-phase1-window-cap-census`)

- **1. Exact Deterministic Uncapped Inner-Loop Ceilings `B_det` (Derived Strictly From Uncapped Loop Geometry — ZERO Per-Outer Caps, ZERO Per-`CV_1` Caps, `0.00e+00` Per-Outer / Per-`CV_1` Truncation!):**
  - *Uncapped 15-Stage Phase-1 DFS (`dfs_v7_0..14`, `PIV15 = [0,1,3,5,6,7,8,9,10,11,13,18,22,24,30]`, `lv=2` quad, `65,536` leaves/outer):* Exact branching recurrence yields **`B_det_q = 4`**, **`B_det_p19 = 65,523`**, **`B_det_ex1 = 288,788`**, and **`B_det_eq18 = 65,536 = 2^16`** (`<< 2^32`, so per-outer `u32` counters `g_out_q/p19/ex1/eq18` never wrap!).
  - *Downstream Whole-Outer Ceilings (`P1_D_MAX_HOST = 4,096`, `P1_DFS_ITERS_HOST = 262,144`, `P1_OUT_CAP_R17 = 1,024`, `P1_OUT_CAP_R16 = 1,024`, `P1_OUT_CAP_R15 = 16`, unique `W14_CONST`, `find_rch_multi16 <= 16`):*
    - **`B_det_ext17 = 65,536 * 262,144 = 2^34 = 17,179,869,184`** (`extract_lsbeq_fiber(17u)` DFS iters/outer)
    - **`B_det_r17 = 65,536 * 1,024 = 2^26 = 67,108,864`** (`r17` roots/outer)
    - **`B_det_r16 = 2^26 * 1,024 = 2^36 = 68,719,476,736`** (`r16` roots/outer)
    - **`B_det_r15 = 2^36 * 16 = 2^40 = 1,099,511,627,776`** (`r15` roots/outer)
    - **`B_det_r14 = B_det_r15 * 1 = 2^40 = 1,099,511,627,776`** (`r14` hits/outer on unique `W14_CONST = 0x3F198FFB`)
    - **`B_det_r13 = B_det_r14 * 16 = 2^44 = 17,592,186,044,416`** (`r13` roots/outer via `find_rch_multi16`)
  - *Uncapped Phase-2 Per-`CV_1` Sweep:* Exact `1` accepted `CV_1` (`B_det_acc = 1`) running `256` `jo` x `16` `uh` x `64` lanes = **`B_det_lo13 = B_det_w16 = 262,144`** lane evaluations exact (ZERO per-`CV_1` cap!).
- **2. Participant-Run Censuses (Receipts Embedded & Hashed):**
  - *Phase-1 `4,194,304`-Outer Uncapped `CHAMP #04` DFS Census (`r45_v7_c04_p1_h8_census.json`, SHA-256 `c478073bbf4efc40848a21aecfd23fe1c9ef7bbf460ff220de3e4034c37a5131`, `kat_262k_bad = 0`):* `quad` mean `0.500468` (var `0.5273`, max `4`; declared `H8` upper bound `<= 0.504`, `+10.0 SE`); `p19` mean `5.773102` (var `104.48`, max `471`; declared `H8` upper bound `<= 5.823`, `+10.0 SE`); `ex1` mean `3.002712` (var `36.48`, max `665`; declared `H8` upper bound `<= 3.032`, `+10.0 SE`); `eq18` mean `1.45435e-5` (exact `2^-16 = 1.52588e-5`, max `6`).
  - *Phase-1 `65,536`-`eq18` `extract_lsbeq_fiber(17u)` DFS Iteration Census (`kat_r45_v7_prod` Step 3B):* `bw_pass = 295/65,536`, `mean_it_per_call = 3,204.24`, `mean_it_per_eq18 = 14.42`, `max_it = 50,111`; declared `H8` upper bound `<= 25.0` iters/`eq18` (`mu_ext17_sub <= 3.2985e14`).
  - *Phase-2 `61,186,506,752`-Draw (`92,160` Raw / `4,168` Accepted `CV_1`) `K = 6, L = 56, lo13` Census (`r45_v7_c04_p2_k6_lo13_census.json`, SHA-256 `6b28f5c826ede210a809aa6ff49a693a17fdc8bf69405fa02ab985534c599877`, `kat_bad = 0`):* `p_acc = 4,168/92,160 = 0.045226` (exact `185/4096 = 0.045166`), `lo13` mean `1,791.7610` (exact `14,680,064/8,192 = 1,792.00`), var `1,748.63`, disp `0.9759`, max `1,946`.
- **3. Organizer-Run Pure-Python Reduced-Scale Real-Loop Census Sample (`verify_r45_v7_h8_h10_census.py` — Enters No Bound):** Executes the REAL uncapped Phase-1 ChaCha20-256-CTR + 15-stage DFS loop (`1,566` disjoint outers -> `q=784`, `p19=8,906`, `ex1=4,503`, `eq18=0`, `lo16=0`, `trips_bdet = 0/256`, `dfs_equiv_ok = 256/256`, `kat_bad = 0/256`) AND live Phase-2 `K = 6, L = 56, lo13` draws across `32,768` raw `CV_1` (`p2_acc = 1,427`, `p2_draws = 79,912`, `p2_lo13 = 7`).

---

## Appendix G: Complete Transfer-Free Whole-Unit `B_det` Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`)

### G.1 Transfer-Free Whole-Unit `B_det` Dependence Lemma (`<= 2.657e-07 << EPS_CAP_TOTAL = 5.000e-5`, ZERO Per-Outer / Per-`CV_1` Caps!)
Every Phase-1 window runs `2^32` disjoint `3 * 2^58`-outer sub-windows (`phase1_run_subwindow()`) and every Phase-2 window runs `2^28` disjoint `2^32`-raw-`B_0` `so`-blocks (`run_so_block_r45()`). There are **ZERO per-outer caps and ZERO per-`CV_1` caps** anywhere in `r45_p9_cg25_v7.c` (`0.00e+00` per-unit truncation by construction!). Every unit (one disjoint 150-bit Phase-1 outer or one keyed Phase-2 `B_0 -> CV_1` compression) is independent under `H1`/`H-PRG`. **First-hit selection qualification:** conditioning on the *first* hitting unit `u*` rather than an arbitrary fixed unit multiplies the non-hitting sibling tail on earlier units by at most `1 / (1 - m)` where `m` is the per-unit hit probability (`m <= 2^-186.14` per Phase-1 outer and `m <= 2^-177` per Phase-2 `CV_1`), an identically negligible factor `1 + O(10^-53)` absorbed trivially in our rounding and `5.000e-5` headroom; pre-increment `< cap` guards further ensure sibling suppression requires `>= 1` (or `>= 2` when `C_rem = 1`) non-hitting sibling events.
- **Lemma G.1 (Transfer-Free Whole-Unit `B_det` Compound-Poisson Chernoff MGF & Unconditional First-Moment Markov Bounds):** Let `Y_t in [0, B_det]` be the integer count emitted by uncapped independent unit `t`, `X^{(-u*)} = sum_{t != u*} Y_t` be the sum over independent non-hitting siblings, and `mu = E[X^{(-u*)}]`. Reserving the entire deterministic worst-case ceiling `B_det` for `u*` leaves `C_rem = C - B_det` strictly for the independent non-hitting siblings (ZERO intra-unit independence assumed!):
  1. *Bounded i.i.d.-Unit Compound-Poisson Chernoff MGF Bound (`0 <= Y_t <= B_det`):* By convexity of `y -> e^{s*y}` on `[0, B_det]`, `Pr[X^{(-u*)} >= C_rem] <= exp(-(C_rem / B_det) * ln(C_rem / mu) + (C_rem - mu) / B_det)`.
  2. *Unconditional First-Moment Markov's Inequality With Explicit Algebraic Sibling-Mean Derivation (`r15`, `r14`, `r13`):* For rare downstream window caps (`r15`, `r14`, `r13`), `Pr[X^{(-u*)} >= C_rem] <= E[X^{(-u*)}] / C_rem` (and for `C_rem = 1`, `Pr[N_p >= 1] <= E[X^{(-u*)}]`), where `E[N_stage per outer]` is derived explicitly in one algebraic line from our declared `H4` conditional stage factors (Section 2):
     - `E[r15 / outer] = 2^-16 * (2,097,152/2^32) * (2,503,232/2^32) * (136,705/2^32) = 2^-52.683933` -> `mu_r15_win = (3 * 2^90) * 2^-52.683933 = 5.1331e+11` -> with `P1_CAP_R15 = 2,000,000,000,000,000,000` (`B_det_r15 = 2^40`, `C_rem = 1,999,998,900,488,372,224`), Markov gives **`2.567e-07`**.
     - `E[r14 / outer] = E[r15 / outer] * 2^-32 = 2^-84.683933` (unique `W14_CONST`) -> `mu_r14_win = (3 * 2^90) * 2^-84.683933 = 119.5135` -> with `P1_CAP_R14 = 2,199,023,255,552` (`2^41`, `B_det_r14 = 2^40`, `C_rem = 2^40`), Markov gives **`1.087e-10`**.
     - `E[r13 / outer] = E[r14 / outer] * (E13 / 2^32) = 2^-84.683933 * (0.320630 / 2^32) = 2^-118.324961` -> `mu_r13_win = (3 * 2^90) * 2^-118.324961 = 8.9220e-09` -> with `P1_CAP_R13 = 17,592,186,044,417` (`2^44 + 1`, `B_det_r13 = 2^44`, `C_rem = 1`), outer-level Markov gives **`8.922e-09`**.

### G.2 Complete Table of All Static Caps in `r45_p9_cg25_v7.c` (100% Macro-to-Number Parity, Transfer-Free Whole-Unit `B_det` Dependence Lemma)
| C99 Cap Macro | Exact Limit (`type`) | Scope | Whole-Unit `B_det`, Reserved `C_rem = C - B_det`, & Sibling Proof (`Lemma G.1`) | `1x` Upper Bound | `2x` Stress |
|---|---:|---|---|---:|---:|
| Per-Outer / Per-`CV_1` Caps | **NONE (uncapped)** | per outer / `CV_1` | Removed completely (`0.00e+00` per-unit truncation by construction!) | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_Q` | `438,000,000,000,000,000` (`u64`) | per `3*2^58` sub-win | `B_det_q = 4`, `C_rem = 437,999,999,999,999,996`, `mu <= 4.3580e+17`, Chernoff MGF `exp(-1.4e+12)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_P19` | `5,060,000,000,000,000,000` (`u64`) | per `3*2^58` sub-win | `B_det_p19 = 65,523`, `C_rem = 5,059,999,999,999,934,477`, `mu <= 5.0351e+18`, Chernoff MGF `exp(-9.4e+08)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_EX1` | `2,640,000,000,000,000,000` (`u64`) | per `3*2^58` sub-win | `B_det_ex1 = 288,788`, `C_rem = 2,639,999,999,999,711,212`, `mu <= 2.6217e+18`, Chernoff MGF `exp(-2.2e+08)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ18` | `13,600,000,000,000` (`u64`) | per `3*2^58` sub-win | `B_det_eq18 = 65,536`, `C_rem = 13,599,999,934,464`, `mu = 1.3194e+13`, Chernoff MGF `exp(-9.4e+04)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_CAP_EXT17` | `1,000,000,000,000,000` (`u64`) | per `3*2^58` sub-win | `B_det_ext17 = 17,179,869,184` (`2^34`), `C_rem = 999,982,820,130,816`, `mu <= 3.2985e+14`, Chernoff MGF `exp(-25549.7)` (`2x`: `exp(-4404.0)`) | `0.00e+00` | `0.00e+00` |
| `P1_CAP_R17` | `30,000,000,000` (`u64`) | per `3*2^58` sub-win | `B_det_r17 = 67,108,864` (`2^26`), `C_rem = 29,932,891,136`, `mu = 6.4425e+09`, Chernoff MGF `exp(-335.1)` (`2x`: `exp(-121.9)`) | `0.00e+00` | `1.114e-53` |
| `P1_CAP_R16` | `30,000,000,000,000,000` (`u64`) | per `3*2^90` win | `B_det_r16 = 68,719,476,736` (`2^36`), `C_rem = 29,999,931,280,523,264`, `mu = 1.6127e+16`, Chernoff MGF `exp(-6.9e+04)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_R15` | `2,000,000,000,000,000,000` (`u64`) | per `3*2^90` win | `B_det_r15 = 1,099,511,627,776` (`2^40`), `C_rem = 1,999,998,900,488,372,224`, `mu = 5.1331e+11`, Markov's inequality `mu / C_rem` | `2.567e-07` | `5.133e-07` |
| `P1_CAP_R14` | `2,199,023,255,552` (`2^41`, `u64`) | per `3*2^90` win | `B_det_r14 = 1,099,511,627,776` (`2^40`), `C_rem = 1,099,511,627,776` (`2^40`), `mu = 119.5135`, Markov's inequality `mu / C_rem` | `1.087e-10` | `2.174e-10` |
| `P1_CAP_R13` | `17,592,186,044,417` (`2^44 + 1`, `u64`) | per `3*2^90` win | `B_det_r13 = 17,592,186,044,416` (`2^44`), `C_rem = 1`, `mu = 8.922e-09`, outer-level Markov's inequality `Pr[N_p >= 1] <= mu` | `8.922e-09` | `1.784e-08` |
| `r = 12, 11, 10` | **UNCAPPED** (`find_rch_multi16/exact/f10`) | per `r13` root | Complete `2^32` zero-RAM scans with zero downstream cap! | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_ACC` | `194,500,000` (`u32`) | per `2^32` `so`-block | `B_det_acc = 1`, `C_rem = 194,499,999`, `mu = 193,986,560`, Chernoff MGF `exp(-678.9)` | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_LO13` | `355,000,000,000` (`u64`) | per `2^32` `so`-block | `B_det_lo13 = 262,144`, `C_rem = 354,999,737,856`, `mu = 3.4762e+11`, Chernoff MGF `exp(-296.4)` | `0.00e+00` | `0.00e+00` |
| `R45_SO_CAP_W16` | `30,000,000` (`u32`) | per `2^32` `so`-block | `B_det_w16 = 262,144`, `C_rem = 29,737,856`, `mu = 663040.0`, Chernoff MGF `exp(-320.5)` (`2x`: `exp(-244.4)`) | `0.00e+00` | `6.929e-107` |
| `R45_CAP_G1` | `3` (`u32`) | per Phase-2 win | Pairwise-`H1` Markov's inequality `E[G1] / 3` | `1.933e-29` | `3.866e-29` |
| `R45_MAX_CORES` | `1` (`u32`) | per attack | Single-core `M_max = 1`: exact `P(N >= 1) >= 1 - exp(-lam_LCB)` (`0` bank-fill loss) | `0.00e+00` | `0.00e+00` |
| **Grand Upper-Bound Budget** | **All Enforced Caps** | **Full Attack** | **Conservative sum of all transfer-free whole-unit `B_det` bounds above (`EPS_CAP_TOTAL = 5.000e-5`)** | **`2.657e-07`** | **`5.314e-07`** |
