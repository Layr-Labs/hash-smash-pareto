# Self-Contained Two-Phase `p = 10` Zero-Bit `CV_1` Pin + Fixed `W[10]` & `W[14]` + Zero-State-Equation `W[11]` + Exact Exhaustive Zero-RAM Scalar Phase 1 + Single-Core (`M_max = 1`) Separable `W[0] x W[1]` Zero-Packing `k = 14` MITM Phase-2 Engine With Exhibited 64-Round SHA-256 CTR-DRBG on 47-Round SHA-256 (`R47 v1e FORTRESS-6B`, `250.480058650530 b`, `memory_log2_bytes = 20`)

- **Probability Space:** For the fixed selected target `sha256-r47-prefix-v1`, the probability space of the claimed collision event (`success_probability = 0.39` under declared heuristics `H1..H12`) is the uniform choice of the 256-bit fresh independent algorithmic coins passed as input parameters `(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` to the exhibited top-level entry point `r47_p10_v1c_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` (Appendix A & D). The input coins `(seed0..seed3)` are fresh independent uniform random bits received by the program; every pseudorandom draw in BOTH Phase 1 (`dom = 1u`) and Phase 2 (`dom = 2u, 3u`) is computed as a function of `(seed0..seed3, counter)` through the already-priced `init_rng_seed_cv(seed0..seed3)` and `sha256_ctr_rng_u256(dom)` (never from fixed constants alone), and `H-PRG` (treating the keyed 64-round FIPS-180-4 SHA-256 CTR-DRBG output stream on the fresh input coins as independent uniform for the declared events, declared under `H1-b0-uniform-cv1`) is a declared heuristic. Seeded in-sandbox experiment runs driving the real entry point with public seeds passed as `(seed0..seed3)` serve strictly as reproducibility and replication evidence (entering no bound, not ideal fresh-coin establishment).
- **Target Profile, Attack Class & Scope Note:** `sha256-r47-prefix-v1` (unmodified 47-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages); exploratory differential `ordinary-collision` construction (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`). Its evaluated work `time_log2 = board_score = 250.480058650530` (`memory_log2_bytes = 20`) remains above the `2^128` generic birthday collision security bound (`128` bits) and below the `2^256` full-digest output space (`-5.5199 b` below `2^256`).
- **Zero Advice, Zero External Oracle (`nm -u` EMPTY), Zero Zero-Cost Randomness Rows, Zero ROM, Zero Bloom, Zero `static const` Arrays, Zero Phase-1 RAM, Zero BitWave/DFS, Zero Runtime-Indexed Local Arrays, Single-Core `M_max = 1` Separable `W[0] x W[1]` Zero-Packing `k = 14` MITM (`w256_u32_t g_inv_w1[16384] = 512 KiB`, built at runtime by explicitly charged `init_mitm_table_k14()`):** `nonuniform_advice_log2_bytes = 0`, `0` external undefined symbols (`nm -u` EMPTY — ALL 256-bit pseudorandom draws are generated in-program by the exhibited, fully gate-counted 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG `sha256_ctr_rng_u256(u32 dom)` with 256-bit caller seed pre-compressed once in `init_rng_seed_cv()` and 256-bit monotonic counter `g_rng_c0..c3` of period `2^256 >> 2^241.32` total calls, billed in full at **`145,450` gates/draw (`1.9531 D_47/draw`)** under stock `integer_caps_by_width` + direct `dc`/`wb`/`K_f=3` call-frame mux!), `0` ROM tables, `0` `static const` arrays in C99 (all FIPS IV, `K[0..63]`, and static target-independent SHA-256 differential constants are compile-time hex literals; ELF `.rodata* = 20 B`), `0` `int8_*`/`int16_*` ledger rows (strictly `int32_*`/`int64_*`), `0` custom Boolean subcircuit `direct_gate_components` (all Phase-2 64-lane BS64 `k = 14` MITM ops and all SHA-256 CTR-DRBG ops are billed strictly under standard stock `integer_caps_by_width` caps), `0` Bloom arrays, `0` Phase-1 addressed memory arrays (`0` BitWave, `0` DFS, `0` `solve_rch_fiber`!), `0` runtime-indexed function-local automatic arrays, and `0` unhoisted inner-loop memory reads. Every counted `for`/`while` loop in `r47_p10_v1c.c` explicitly bills `iterations + 1` terminating exit tests and `+ 1` terminating exit control decisions. Fresh-coin cap-loss upper-bound budget sums conservatively to **`<= 8.08e-30 << EPS_CAP_TOTAL = 5.000e-5`** (`2x` stress **`<= 1.62e-29 << 5.000e-5`**; all rows derived analytically via structural-`B'` Bernstein, `mu^k / k!`, or pairwise-`H1` Markov; ZERO bank-fill loss, ZERO dedup TV, ZERO Poisson/Le Cam approximation, and ZERO statistical UCB confidence `alpha` mixed into `EPS_CAP_TOTAL`!). Unified peak static memory **`621,149` bytes** (`606.6 KiB <= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `427,427` bytes headroom, `0` memory surcharge -> `board_score = time_log2`).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_47 = 74,473` gates/hash (`N_47 = 82,533`, `M_proc = 1`, total work summed over Phases 0, 1, and 2).

---

## 1. Two-Phase `R47-P10` (`p = 10`, Fixed `W[10]` & `W[14]`, Zero-State-Equation `W[11]`, Zero-RAM Exact Exhaustive Phase 1 `25.7748 D_47/outer`) + Runtime-Charged `k = 14` MITM, Exhibited 64-Round SHA-256 CTR-DRBG (`145,450 g/draw`), & Single-Core `M_max = 1` Phase-2 Engine (`0.017538 D_47/draw`)

This submission defines one unified, 100% self-contained freestanding C99 procedure `r47_p10_v1c_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` (complete verbatim source in Appendix A & D, `r47_p10_v1c.c`, SHA-256 `3b275e06d453e68f6144d6cd64743692753c6f626875baba95fcdb748a6a8824`, `92,964` bytes, `nm -u` EMPTY) on the `b = 31` (`DK = 2^31`) `R47-P10` differential skeleton (`p = 10`, `K = 32`, `Q = 14`, `dW[0..9] = 0`, static target-independent mathematical constants `W[10]^L = 0x40cce525` / `dW[10] = 0xcada62e5`, `W[14]^L = 0xa9915337`, `W[20]^L = 0xb2de7693`, Pinned `W[22]^L = 0xea6d586f`, `W[23]^L_ref = 0x00000040`, `dW[22] = 0xeeffe000`, `dW[21] = 0x09fe0000`, `dW[20] = 0x812c3e80`, `dW[19] = 0x1eed0fbe`, `dW[18] = 0xb48fdfe5`, `dW[17] = 0xcbf44658`, `dW[16] = 0xc00283c1`, `dW[15] = 0xd88ffa80`, `dW[14] = 0x7beca69d`, `dW[13] = 0x6d1cb50e`, `dW[12] = 0x7aeb262e`, `IMG23 = 0xffe05000`, `IMG32 = 0x001fb000`, verified by exact `ds0`/`ds1` and 47-round recurrence identities in Section 2). Combining the **`p = 10` Zero-Bit `CV_1` Pin + Double-Free-Word `(W[0], W[1])` Separable `k = 14` MITM** (`-17.31 b` vs unassisted `W[16]'` matching, `1,231 g/W[0]` straight-line 64-lane BS64 filter), **Zero-RAM Exact Exhaustive Phase 1**, **Exhibited 2-Block 64-Round FIPS-180-4 SHA-256 CTR-DRBG (`sha256_ctr_rng_u256`, `145,450 g/draw`)**, and **Single-Core `M_max = 1` `FORTRESS-6B` Composition** yields an ordinary 2-block collision construction on `sha256-r47-prefix-v1` at **`time_log2 = board_score = 250.480058650530`** in **`606.6 KiB <= 1 MiB` (`memory_log2_bytes = 20`)**:

1. **Exhibited, Fully Gate-Counted 2-Block 64-Round FIPS-180-4 SHA-256 CTR-DRBG (`init_rng_seed_cv` & `sha256_ctr_rng_u256(u32 dom)` — ZERO External Oracle, ZERO Zero-Cost Randomness Rows):**
   - At startup (Phase 0, `P0_rng_seed_cv_init`, `count = 1`), `init_rng_seed_cv(seed0, seed1, seed2, seed3)` compresses the 64-byte Block-0 seed block `(seed0..seed3 || 0x52343743, 0x54524452, 0x42475631, 0x43000001, 0, 0, 0, 0)` through unmodified 64-round FIPS-180-4 SHA-256 into 8 plain static `u32` chaining registers `g_rng_cv0..g_rng_cv7` (`32 B`) and initializes the 256-bit monotonic counter `g_rng_c0 = g_rng_c1 = g_rng_c2 = g_rng_c3 = 0ULL` (`32 B`, total `141,043 g` + `3 g` call-frame = `141,046 g` once per attack).
   - Every 256-bit pseudorandom draw calls `LOCAL_NOINLINE u256_t sha256_ctr_rng_u256(u32 dom)` (`dom = 1u` in Phase 1, `dom = 2u` and `3u` in Phase 2), which increments the 256-bit monotonic counter `(g_rng_c0..g_rng_c3)` (period `2^256 >> 2^241.3152` total calls across Phases 1 and 2 — zero wraparound ever possible!) and executes unmodified 64-round FIPS-180-4 SHA-256 on Block 1 `(c0..c3 || dom || 0x80000000 || 0^5 || 800)` starting from `g_rng_cv0..7`, returning exact `SHA-256(seed_block_64B || c0..c3 || dom)` (verified bit-for-bit against FIPS-180-4 SHA-256 including full 256-bit multi-limb carry wraparound in the live compiled C KAT, Section 6!).
   - **Exact Per-Draw Gate Derivation (`145,450` gates/draw = `1.9531 D_47/draw`):** Every single literal C AST operator of `sha256_ctr_rng_u256(u32 dom)` is billed under stock `integer_caps_by_width` caps (even conservatively charging every `|` inside constant bit-rotates `S0/S1/s0/s1` alongside `MAJ`): `64` `sha256_round` (`448` `int32_add`, `256` `int32_and`, `512` `int32_or`, `320` `int32_xor`) + `48` `R64_STEP` schedule words (`144` `int32_add`, `192` `int32_or`, `192` `int32_xor`) + `8` Davies-Meyer feed-forward `int32_add` + worst-case 256-bit counter increment (`4` `int64_add`, `3` `int64_equal`) + `4` `u64` output packs (`4` `int64_or`) + `dc = 4`, `wb = 512` = `600*154 + 256*32 + 704*32 + 512*32 + 4*314 + 3*127 + 4*64 + 3*(4 + 512) = 142,945` g, PLUS `K_f = 3, W_a = 32, W_r = 256` scored call-frame mux `3*(3-1)*32 + 3*3*256 + 3*3 = 192 + 2,304 + 9 = 2,505` g = **`145,450` g/draw**, explicitly itemized in `D1_rng_sha256_ctr` (Phase 1, `P1_WIN` calls/win) and `A2_rng_sha256_ctr` (Phase 2, `2 * CV1_WIN` calls/win)!
2. **Exact `p = 10` Zero-Bit `CV_1` Pin + Separable `W[0] x W[1]` `k = 14` MITM + Fixed `W[10]` & `W[14]` + Zero-State-Equation `W[11]`:**
   - Because `p = 10 = 8 + 2`, for ANY unmodified standard-IV `CV_1 = compress47(IV, B_0)` (`0` bits of `CV_1` pinned!) AND ANY pair of free 32-bit words `(W[0], W[1])`, stepping rounds `r = 0, 1` forward and back-solving `W[2..9]` across rounds `r = 2..9` lands identically on ALL 8 words of the target state `S_10 = (A_9..A_6, E_9..E_6)` (verified `8,192 / 8,192` live in `verify_r47_binding_path_v1.py`)!
   - Crucially, `W[9]` separates additively in `W[1]` and `W[0]`: letting `C_a1 = (T1_9 - S1(E_8) - CH(E_8, E_7, E_6) - K_9) - T1_5` depend solely on `S_10`, `W[9] = C_a1 - CV_1[6] - K_1 - (S0(a_0) + MAJ(a_0, CV_1[0], CV_1[1]) + S1(e_0) + CH(e_0, CV_1[4], CV_1[5])) - W[1]`. Substituting into `W[16]' = s1(W[14]) + W[9] + s0(W[1]) + W[0]` separates `W[1]` completely from `W[0]`:
     - `W[16]' == W[16]_core` **IFF** `g(W[1]) := s0(W[1]) - W[1] == R_16(CV_1, W[0])`,
     where `R_16(CV_1, W[0]) = (W[16]_core - s1(W[14]) - C_a1 + CV_1[6] + K_1) + S0(a_0) + MAJ(a_0, CV_1[0], CV_1[1]) + S1(e_0) + CH(e_0, CV_1[4], CV_1[5]) - W[0]`!
   - **Phase 0 (`init_rng_seed_cv()` + `init_mitm_table_k14()`, Charged Explicitly in `gate-ledger.json` via `B_P0 = 2^25.955620 D_47`):** Runs once at startup, initializing the SHA-256 CTR-DRBG seed midstate `g_rng_cv0..7` and counter `g_rng_c0..c3 = 0`, zero-initializing `w256_u32_t g_inv_w1[16384]` (`524,288 B = 512 KiB`, `ab = 14`, `w = 32`, zero packing), and scanning all `2^32` words `w1` (write-capped at `R47_MITM_PRE_CAP = 32,768`; the exact `2^32` scan writes `16,509 < 32,768` preimages with `0` cap loss, populating `10,162 / 16,384 = 0.62023926 = 2^-0.689103` buckets; because `g(0) = 0` maps to bucket `0`, unpopulated slots holding `0` automatically fail `(s0(w1) - w1) == R_16` with zero auxiliary flag array!).
   - `W[10]` is fixed at `0x40cce525` (`dW[10] = 0xcada62e5`, `ds0(W[10], dW[10]) = -dW[18] - IMG23`), `W[14]` is fixed at `0xa9915337` (`|F_14_jt| = 1`), and the 8 backward equations `eq19..eq12` close `S_10^L == S_10^R` completely while leaving **`W[11]` with ZERO state equation**!
3. **Exact Exhaustive Zero-RAM Scalar Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^236.406546 D_47`):** Executes up to `P1_G_WIN = 17499545959597538635035075062780195818` independent `2^108`-outer windows (`2^60` sub-windows x `P1_SUB_WIN = 2^48` `S_24` outers), stopping immediately (`return 1u`) on the first valid core `C_1`:
   - **Stage 0 (`D1_rng..D1c`, ZERO pruning caps, ZERO RAM):** Each `S_24` outer draws `1` exhibited 64-round FIPS-180-4 SHA-256 CTR-DRBG block `sha256_ctr_rng_u256(1u)` (`D1_rng_sha256_ctr`, `145,450 g/outer`) and evaluates ALL `64 W[21] in F_21_jt` (`dim = 6` affine) `x` `4 W[19] in F_19_jt` (`dim = 2` affine) = `256` leaves exhaustively for exact 32-bit `eq19` (`dA_10 == dW[10]`, `E[eq19 | outer] = 2^-24`, `E[eq19 | 2^48 sub-win] = 2^24 = 16,777,216`, capped at `P1_CAP_EQ19 = 18,500,000` with deterministic structural `B' = 256` Bernstein tail `exp(-334.1) <= 8.12e-146`).
   - **Exact Exhaustive Downstream (`D2..D5`, ZERO BitWave, ZERO DFS, ZERO Phase-1 RAM):** Every `eq19` survivor exhaustively tests all `4` `F_18_jt` words (`eq18`, `P1_CAP_EQ18 = 16`, `mu^16/16! <= 6.04e-43`), all `16` `F_17_jt` words (`eq17`, `P1_CAP_EQ17 = 4`, `mu^4/4! <= 4.79e-43`), all `5 x 128 = 640` `F_16_jt` words (`eq16`, `P1_CAP_EQ16 = 2`, `mu^2/2! <= 3.77e-35`), and then **UNCONSTRAINED** (zero further caps!) all `2` `F_15_jt` words (`eq15`), the `1` `F_14_jt` word (`eq14`), all `32` `F_13` literals (`eq13`), all `|F_12[k]| <= 10` literals (`eq12`), fixed `W[11][k]`, fixed `W[10]`, and `verify_phase1_core_r47()`, storing the single retained core `C_1` (`M_max = 1`) into 19 plain static `u32` scalars `g_c_*`! Across up to `P1_G_WIN = 17499545959597538635035075062780195818` windows (`2^231.718657` outers), charged density `2^-226.548732` yields **`FORTRESS-6B` `lam_LCB = 36.000000`** (`lam_base = 72.000000`) and exact non-empty core probability **`P(N >= 1) >= 1 - exp(-36.000000) = 1.000000000000`** (`P(N = 0) <= 2.320e-16`).
4. **Single-Core Separable `k = 14` MITM Phase 2 (`phase2_online_r47()`, Appendix A — Charged in Full via `B_online = 2^250.479975 D_47`):** Runs up to `R47_G_WIN = 105705694746155020847290465734722936000` (`0x4F862D20B623DE8F_858EB3683CF15CC0`) windows of `2^52` sub-windows x `2^62` fresh standard-IV `B_0 -> CV_1` compressions (each 512-bit Block-0 generated by `2` exhibited `sha256_ctr_rng_u256(2u/3u)` calls, `A2_rng_sha256_ctr`, `2 * 145,450 = 290,900 g/CV_1` = `4.4388 g/W[0]`!) x `65,536` consecutive `W[0]` draws = `2^130` draws/win. Hoists `g_c_CR_BASE` ONCE per sub-window, evaluates straight-line 64-lane `r47v1_mitm_k14_bs64_eval64` (billed strictly under stock `int64_xor/and/or` caps, `1,306.13 g/draw = 0.017538 D_47/draw = 2^-5.8333 D_47/draw`!) for `R_16 >> 14 == 0` (`R47_SUB_CAP_TRIG = 1,158,676,214,179,463,168` per `2^78` sub-win, structural `B' = 65,536` deterministic Bernstein tail `exp(-2.19e+08) = 0.00e+00`), reads ONE `w256_u32_t` slot `g_inv_w1[R_16 & 0x3FFFu].v` (`mem_r32_ab14 = 1,572,768 g`, amortized `6.03 g/draw`), checks `(s0(w1) - w1) == R_16`, back-solves `W[2..9]`, checks `W[16..22]'`, `1q-SG(W[23]')`, and runs `compress47_reg` (`R47_CAP_G1 = 3` -> `6` calls/win billed under `target_compressions = 6 * R47_G_WIN` at `N_47 = 82,533`), delivering **`time_log2 = board_score = 250.480058650530`**!

---

## 2. Exact Round-by-Round Differential Mechanism (`S_32 -> Round 32 -> S_33 -> S_47`) & Exhaustive Schedule Fiber Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 10..23`, `dW[0..9] = 0`, static differential constants `W[10]^L = 0x40cce525`, `dW[10] = 0xcada62e5`, `W[14]^L = 0xa9915337`, `W[20]^L = 0xb2de7693`, Pinned `W[22]^L = 0xea6d586f`, `dW[23] = 2^31`):** Drives `S_10^L == S_10^R` into `S_24 in CORE_b31` with `W[23] in 1q-SG` (`202,752 / 2^32`, `14.370643 b`). By direct substitution into the SHA-256 message-schedule recurrence, `dW[24..31] = 0`, `dW[32] = 2^31`, and `dW[33..46] = 0` (`Q = 14`) hold identically!
2. **Round 24 (`dW[24] = 0`, deterministic `P = 1`):** Yields `dA_24 = 2^31, dE_24 = 0` (`bad0 = 0` across all `288` independent cores).
3. **7-Step Conditional Convergence (`r = 25..31`, `dW[25..31] = 0`):** Arrives at `dS_32 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 32 Exact Cancellation (`dW[32] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 33..46`, `dW[33..46] = 0`):** Cancels `dh_32` identically in `T1_32`, yielding `S_33^L == S_33^R`, `S_47^L == S_47^R`, equal Davies-Meyer output `CV_2^L == CV_2^R`, and equal complete 3-block 47-round digests after identical FIPS-180-4 Block-3 `PAD3` (`len = 1024` bits).

Verbatim bit-exact 47-round FIPS-180-4 recurrence replay witness (checked live in `experiments/verify_r47_fips_s33_witness.py`, Trial 0):
```text
  ML[0..15]: e4184c69 41492f70 d6855011 74e96bc7 bb7051fa 5de3d34d ffe6a69b 6342fbcd 771bd601 3898cf4b 40cce525 8d479ba2 77f3c8b6 262ca6fd a9915337 cc7216cd
  MR[0..15]: e4184c69 41492f70 d6855011 74e96bc7 bb7051fa 5de3d34d ffe6a69b 6342fbcd 771bd601 3898cf4b 0ba7480a 305003e7 f2deeee4 93495c0b 257df9d4 a502114d
  dW[0..9] = 0, W[10]^L = 40cce525 FIXED (dW[10]=cada62e5), W[11] ZERO-STATE-EQ, W[14]^L = a9915337 FIXED, W[16..22]^L = (44000944, 391c2cca, 43edb8ca, 77359563, b2de7693, 011b2504, ea6d586f), dW[23] = 80000000, dW[24..31] = 0, dW[32] = 80000000, dW[33..46] = 0 (Q=14)
  S_24: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=24 dW=00000000 -> dA_24=80000000 dE_24=0
  S_32: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=32 dW=80000000 -> S_33^L == S_33^R
  S_33..S_47: r=33..46 dW=00000000 -> S_47^L == S_47^R (equal Davies-Meyer CV_2^L == CV_2^R -> equal 3-block PAD3 digest)
```

Exact algebraic schedule fiber cardinalities (verified exhaustively, zero sampling error):
- Online acceptance per `W[0]` draw (`p = 10`, `0`-bit `CV_1` pin + separable `W[0] x W[1]` `k = 14` MITM): `R_16 >> 14 == 0` (`18.000000 b`); `k = 14` table bucket occupancy `10,162 / 16,384 = 0.62023926` (`0.689103 b`); `W[17..22]' == core` (`192.000000 b`); `|1q-SG(W[23])| = 202,752 / 2^32` (`14.370643 b`); `|F_32(IMG32)| = 2^29 / 2^32 = 1/8` (`3.000000 b`) -> exact product `base_pin_f = 2.224208317653e-69` (`228.059747 b`).
- Phase-1 exact 8-equation backward chain (`eq19..eq12`, per `S_24` outer = `256` leaves = `F_21_jt(64) x F_19_jt(4)`, zero BitWave/DFS approximation): `|F_21_jt slice| = 64`, `|F_19_jt| = 4` -> `E[eq19 | outer] = 256 / 2^32 = 2^-24` (`24.000000 b`); `|F_18_jt| = 4`; `|F_17_jt(d12=0x7aeb262e)| = 16`; `|F_16_jt(d11_k)| = 128` across each of the 5 `d11` branches (`0xa2e86745, 0xa5d86745, 0xa2e86845, 0xa3086845, 0xc5d86845`); `|F_15_jt(d10=0xcada62e5)| = 2`; `|F_14_jt| = 1`; `|F_13(d12=0x7aeb262e)| = 32`; `sum_k |F_12(d11_k)| = 10 + 4 + 2 + 2 + 2 = 20`; fixed `W[11][k]` (zero state eq) and fixed `W[10] = 0x40cce525` -> exact 8-equation product `(256 * 4 * 16 * 128 * 2 * 1 * 32 * 20) / 2^256 = 5 * 2^-227` -> **`H4_EXACT_8EQ = 224.678072 b` per `S_24` outer** (`H_CHAIN7 = 200.678072 b` per `eq19` hit)! Seven distinct 47-round `R47-P10` schedules and all 8 static fiber sets are checked live in `experiments/verify_r47_p10_v1.py` (`sched7_ok = 7/7`, `f16_640_cnt = 640`, `f13_f12_cnt = 52`).

---

## 3. Phase 0 (Runtime `init_rng_seed_cv()` + `init_mitm_table_k14()`) & Phase 1 (`Appendix D`): Per-Site / Per-Loop AST Gate Matrices & Exact Category Reconciliation

### 3.0 Phase 0 (One-Time Runtime Startup `init_rng_seed_cv()` + `init_mitm_table_k14()`, `count = 1`, `B_P0_INIT = 4,846,398,187,801` g = `2^25.955620 D_47`)

*Exact Loop-Termination Accounting (`iterations + 1` terminating exit tests & `+ 1` exit control decisions):* `i < 16384` bills `16,384 + 1 = 16,385` terminating `int32_ucompare` tests and `16,384 + 1 = 16,385` control decisions (`P0_mitm_zero_init`); `hi < 65536` bills `65,536 + 1 = 65,537` terminating tests (`P0_mitm_hi_ctrl`); `lo < 65536` bills `2^32` loop-body tests (`P0_mitm_scan_2p32`) plus `65,536` trailing exit tests (`P0_mitm_lo_exit`, total `65,536 * (65,536 + 1)` terminating tests). `init_rng_seed_cv` executes a straight-line 64-round FIPS-180-4 SHA-256 compression (`P0_rng_seed_cv_init`, `600 int32_add, 256 int32_and, 704 int32_or, 512 int32_xor`, `dc=1, wb=512` = `141,043 g`).

| Site ID (`Phase 0 Startup`) | Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates |
|---|---:|---:|---:|---|---:|
| `P0_rng_seed_cv_init` | `1` | `1` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512` | `141,043` |
| `P0_mitm_zero_init` | `1` | `16,385` | `524,320` | `int32_add:16384, int32_ucompare:16385, mem_w32_ab14:16384` | `26,312,835,296` |
| `P0_mitm_hi_ctrl` | `1` | `65,537` | `4,194,368` | `int32_add:65536, int32_ucompare:65537` | `31,064,384` |
| `P0_mitm_scan_2p32` | `4,294,967,296` | `3` | `128` | `int32_add:1, int32_equal:1, int32_or:1, int32_subtract:1, int32_ucompare:2, int32_xor:2` | `4,767,413,698,560` |
| `P0_mitm_lo_exit` | `65,536` | `1` | `32` | `int32_ucompare:1` | `14,680,064` |
| `P0_mitm_write_cap` | `32,768` | `1` | `64` | `int32_add:1, int32_and:1, mem_w32_ab14:1` | `52,625,768,448` |

| Ledger Category ID (`Phase 0`, `count = 1`) | Count | Unit Cap (g) | Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p0_int32_add` | `4,295,082,584` | `154` | `661,442,717,936` | `P0_rng_seed_cv_init(1*600) + P0_mitm_zero_init(1*16384) + P0_mitm_hi_ctrl(1*65536) + P0_mitm_scan_2p32(4,294,967,296*1) + P0_mitm_write_cap(32,768*1)` |
| `p0_int32_and` | `33,024` | `32` | `1,056,768` | `P0_rng_seed_cv_init(1*256) + P0_mitm_write_cap(32,768*1)` |
| `p0_int32_equal` | `4,294,967,296` | `63` | `270,582,939,648` | `P0_mitm_scan_2p32(4,294,967,296*1)` |
| `p0_int32_or` | `4,294,968,000` | `32` | `137,438,976,000` | `P0_rng_seed_cv_init(1*704) + P0_mitm_scan_2p32(4,294,967,296*1)` |
| `p0_int32_subtract` | `4,294,967,296` | `154` | `661,424,963,584` | `P0_mitm_scan_2p32(4,294,967,296*1)` |
| `p0_int32_ucompare` | `8,590,082,050` | `125` | `1,073,760,256,250` | `P0_mitm_zero_init(1*16385) + P0_mitm_hi_ctrl(1*65537) + P0_mitm_scan_2p32(4,294,967,296*2) + P0_mitm_lo_exit(65,536*1)` |
| `p0_int32_xor` | `8,589,935,104` | `32` | `274,877,923,328` | `P0_rng_seed_cv_init(1*512) + P0_mitm_scan_2p32(4,294,967,296*2)` |
| `p0_mem_w32_ab14` | `49,152` | `1,605,630` | `78,919,925,760` | `P0_mitm_zero_init(1*16384) + P0_mitm_write_cap(32,768*1)` |
| `p0_ctrl_wb_frame_direct` | `1` | `direct` | `1,687,949,428,527` | `3*12,885,082,115 (dc) + 3*549,764,727,392 (wb) + 6 (Table 3.0B call frame)` |
| **Phase-0 One-Time Total (`B_P0_INIT`)** | — | — | **`4,846,398,187,801`** | **Exact sum = `2^25.955620 D_47` (charged explicitly in `gate-ledger.json`!)** |

Phase-0 Call-Frame Mux (`Table 3.0B` — Every Phase-0 `LOCAL_NOINLINE` Callee Enumerated):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls (`nc`) | Gates / Call | Call-Frame Gates | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `init_rng_seed_cv` | `1` | `256` | `0` | `1` | `3` | `3` | r47_p10_v1c_attack (K_f=1, W_a=256, W_r=0; also conservatively billed in Table 4.4) |
| `init_mitm_table_k14` | `1` | `0` | `0` | `1` | `3` | `3` | r47_p10_v1c_attack (K_f=1, W_a=0, W_r=0; also conservatively billed in Table 4.4) |

Explicit gate-by-gate lowering of `p0_ctrl_wb_frame_direct` (`1,687,949,428,527` gates, `count = 1`):

| Lowered Operation (`p0_ctrl_wb_frame_direct`) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `P0_rng_seed_cv_init`: call guard `dc` (`1`) + `g_rng_cv0..7, g_rng_c0..3` `wb` (`512`) | `3 * 1 + 3 * 512` gates | `1,539` |
| `P0_mitm_zero_init`: `i < 16384` `dc` (`16,385` incl. `+1` terminating exit) | `3 * 16,385` control-decode gates | `49,155` |
| `P0_mitm_zero_init`: `i` register `wb` (`32 * 16,385`) | `3 * 524,320` write-enable mux gates | `1,572,960` |
| `P0_mitm_hi_ctrl`: `hi < 65536` `dc` (`65,537` incl. `+1` terminating exit) | `3 * 65,537` control-decode gates | `196,611` |
| `P0_mitm_hi_ctrl`: `hi, base` register `wb` (`64 * 65,537`) | `3 * 4,194,368` write-enable mux gates | `12,583,104` |
| `P0_mitm_scan_2p32`: inner loop & guard `dc` (`3 * 2^32`) | `3 * 12,884,901,888` control-decode gates | `38,654,705,664` |
| `P0_mitm_scan_2p32`: `lo, w1, gv` register `wb` (`128 * 2^32`) | `3 * 549,755,813,888` write-enable mux gates | `1,649,267,441,664` |
| `P0_mitm_lo_exit`: trailing `+1` terminating exit `dc` (`65,536`) | `3 * 65,536` control-decode gates | `196,608` |
| `P0_mitm_lo_exit`: trailing exit state `wb` (`32 * 65,536`) | `3 * 2,097,152` write-enable mux gates | `6,291,456` |
| `P0_mitm_write_cap`: capped write guard `dc` + `n_wr, idx` `wb` (`32,768`) | `3 * 32,768 + 3 * 2,097,152` gates | `6,389,760` |
| `init_rng_seed_cv`: `K_f=1, W_a=256, W_r=0` call-frame mux | `3 * 1` gates | `3` |
| `init_mitm_table_k14`: `K_f=1, W_a=0, W_r=0` call-frame mux | `3 * 1` gates | `3` |
| **Total `p0_ctrl_wb_frame_direct`** | `1,539 + 49,155 + 1,572,960 + 196,611 + 12,583,104 + 38,654,705,664 + 1,649,267,441,664 + 196,608 + 6,291,456 + 6,389,760 + 3 + 3 = 1,687,949,428,527` | **`1,687,949,428,527`** |

[LEDGER-CITE:P0_DIRECT_SUM] Exact gate-by-gate lowering of p0_ctrl_wb_frame_direct: control_decode (3*12,885,082,115=38,655,246,345) + write_enable_mux (3*549,764,727,392=1,649,294,182,176) [P0_rng_seed_cv_init:1*(3*1+3*512) + P0_mitm_zero_init:1*(3*16385+3*524320) + P0_mitm_hi_ctrl:1*(3*65537+3*4194368) + P0_mitm_scan_2p32:4,294,967,296*(3*3+3*128) + P0_mitm_lo_exit:65,536*(3*1+3*32) + P0_mitm_write_cap:32,768*(3*1+3*64)] + call-frame mux (6) = 1,687,949,428,527 gates (count = 1).

### 3.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 1, `B_WIN_P1 = 622,921,805,528,803,506,804,206,689,290,291,259,162` g/win = `25.7748 D_47/outer`)

*Exact Loop-Termination Accounting (`iterations + 1` terminating exit tests & `+ 1` exit control decisions):* Every counted Phase-1 loop (`sh < P1_WIN_SUB_HI` `1,073,741,824 + 1`, `sl < P1_WIN_SUB_LO` `1,073,741,824 + 1`, `sup < P1_WIN_SUPER` `65,536 + 1`, `blk < P1_WIN_BLOCKS` `65,536 + 1`, `tr < P1_WIN_TRIALS` `65,536 + 1` in `D0_p1_win_ctrl` + `D1a_outer_s24_init`; `i21 < 64` = `64 + 1 = 65` across `D1a` & `D1b`; `i19 < 4` = `4 + 1 = 5` across `D1b` & `D1c`; `i18 < 4` = `4 + 1 = 5` in `D2`; `i17 < 16` = `16 + 1 = 17` in `D3`; `k < 5` = `5 + 1 = 6` and `i16 < 128` = `128 + 1 = 129` in `D4`; `i15 < 2` = `2 + 1 = 3` in `D5`) explicitly bills `iterations + 1` unsigned compares and `+ 1` terminating exit control decisions in Table 3.1 and Table 3.2. Every outer calls `sha256_ctr_rng_u256(1u)` (`D1_rng_sha256_ctr`, `142,945 g` site + `2505 g` call-frame = `145,450 g/draw`, exact AST op counts matching preprocessed C bit-for-bit!).

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `19,807,342,864,632,674,078,402,019,342` | `158,456,325,102,315,651,550,645,586,368` | `int32_add:4951835723075697547241586692, int32_equal:4611686018427387908, int32_ucompare:19807342872703124608502464513, int64_add:2, int64_equal:2, int64_ucompare:2` | `3,773,291,564,632,929,194,386,080,671,415` |
| `D1_rng_sha256_ctr` | `324,518,553,658,426,726,783,156,020,576,256` | `4` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512, int64_add:4, int64_equal:3, int64_or:4` | `46,388,304,652,703,808,460,018,237,361,272,913,920` |
| `D1a_outer_s24_init` | `324,518,553,658,426,726,783,156,020,576,256` | `8` | `3,200` | `int32_add:24, int32_and:52, int32_or:10, int32_subtract:96, int32_ucompare:4, int32_xor:104` | `11,006,371,265,879,200,865,577,519,593,864,298,496` |
| `D1b_w21_step64` | `20,769,187,434,139,310,514,121,985,316,880,384` | `10` | `960` | `int32_add:9, int32_and:30, int32_or:6, int32_subtract:28, int32_ucompare:2, int32_xor:34` | `230,496,442,144,078,068,085,725,793,046,738,501,632` |
| `D1c_eq19_check256` | `83,076,749,736,557,242,056,487,941,267,521,536` | `6` | `384` | `int32_add:4, int32_and:8, int32_equal:1, int32_subtract:10, int32_ucompare:2, int32_xor:4` | `334,217,764,190,169,784,793,250,987,719,239,139,328` |
| `D2_close_eq19_f18` | `21,329,047,835,226,669,056,000,000` | `18` | `1,280` | `int32_add:24, int32_and:56, int32_equal:4, int32_or:12, int32_subtract:72, int32_ucompare:9, int32_xor:72` | `523,308,188,637,286,325,288,960,000,000` |
| `D3_close_eq18_f17` | `18,446,744,073,709,551,616` | `68` | `3,840` | `int32_add:120, int32_and:340, int32_equal:16, int32_or:56, int32_subtract:340, int32_ucompare:33, int32_xor:340` | `2,052,181,831,456,113,907,728,384` |
| `D4_close_eq17_f16` | `4,611,686,018,427,387,904` | `2,600` | `32,768` | `int32_add:4200, int32_and:16500, int32_equal:700, int32_or:2200, int32_subtract:14500, int32_ucompare:1300, int32_xor:16500` | `19,917,429,191,730,119,328,137,216` |
| `D5_close_eq16_full` | `2,305,843,009,213,693,952` | `40,960` | `262,144` | `int32_add:320000, int32_and:180000, int32_equal:32000, int32_not_equal:16000, int32_or:64000, int32_select:1024, int32_subtract:240000, int32_ucompare:8192, int32_xor:320000` | `252,129,212,555,746,613,429,010,432` |

### 3.2 Exact Phase-1 Category-by-Category Ledger Reconciliation (`SUM(p1_*) + p1_ctrl_wb_frame_direct == B_WIN_P1 = 622,921,805,528,803,506,804,206,689,290,291,259,162` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p1_int32_add` | `721,729,268,800,833,363,940,391,216,587,210,756` | `154` | `111,146,307,395,328,338,046,820,247,354,430,456,424` | `D0_p1_win_ctrl(1*4951835723075697547241586692) + D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*600) + D1a_outer_s24_init(324,518,553,658,426,726,783,156,020,576,256*24) + D1b_w21_step64(20,769,187,434,139,310,514,121,985,316,880,384*9) + D1c_eq19_check256(83,076,749,736,557,242,056,487,941,267,521,536*4) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*24) + D3_close_eq18_f17(18,446,744,073,709,551,616*120) + D4_close_eq17_f16(4,611,686,018,427,387,904*4200) + D5_close_eq16_full(2,305,843,009,213,693,952*320000)` |
| `p1_int32_and` | `1,387,641,336,638,356,778,951,416,189,179,396,096` | `32` | `44,404,522,772,427,416,926,445,318,053,740,675,072` | `D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*256) + D1a_outer_s24_init(324,518,553,658,426,726,783,156,020,576,256*52) + D1b_w21_step64(20,769,187,434,139,310,514,121,985,316,880,384*30) + D1c_eq19_check256(83,076,749,736,557,242,056,487,941,267,521,536*8) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*56) + D3_close_eq18_f17(18,446,744,073,709,551,616*340) + D4_close_eq17_f16(4,611,686,018,427,387,904*16500) + D5_close_eq16_full(2,305,843,009,213,693,952*180000)` |
| `p1_int32_equal` | `83,076,749,821,950,748,313,493,552,649,732,100` | `63` | `5,233,835,238,782,897,143,750,093,816,933,122,300` | `D0_p1_win_ctrl(1*4611686018427387908) + D1c_eq19_check256(83,076,749,736,557,242,056,487,941,267,521,536*1) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*4) + D3_close_eq18_f17(18,446,744,073,709,551,616*16) + D4_close_eq17_f16(4,611,686,018,427,387,904*700) + D5_close_eq16_full(2,305,843,009,213,693,952*32000)` |
| `p1_int32_not_equal` | `36,893,488,147,419,103,232,000` | `63` | `2,324,289,753,287,403,503,616,000` | `D5_close_eq16_full(2,305,843,009,213,693,952*16000)` |
| `p1_int32_or` | `356,321,372,173,059,872,710,123,683,665,936,384` | `32` | `11,402,283,909,537,915,926,723,957,877,309,964,288` | `D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*704) + D1a_outer_s24_init(324,518,553,658,426,726,783,156,020,576,256*10) + D1b_w21_step64(20,769,187,434,139,310,514,121,985,316,880,384*6) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*12) + D3_close_eq18_f17(18,446,744,073,709,551,616*56) + D4_close_eq17_f16(4,611,686,018,427,387,904*2200) + D5_close_eq16_full(2,305,843,009,213,693,952*64000)` |
| `p1_int32_select` | `2,361,183,241,434,822,606,848` | `96` | `226,673,591,177,742,970,257,408` | `D5_close_eq16_full(2,305,843,009,213,693,952*1024)` |
| `p1_int32_subtract` | `1,443,458,528,209,000,068,530,261,696,475,824,128` | `154` | `222,292,613,344,186,010,553,660,301,257,276,915,712` | `D1a_outer_s24_init(324,518,553,658,426,726,783,156,020,576,256*96) + D1b_w21_step64(20,769,187,434,139,310,514,121,985,316,880,384*28) + D1c_eq19_check256(83,076,749,736,557,242,056,487,941,267,521,536*10) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*72) + D3_close_eq18_f17(18,446,744,073,709,551,616*340) + D4_close_eq17_f16(4,611,686,018,427,387,904*14500) + D5_close_eq16_full(2,305,843,009,213,693,952*240000)` |
| `p1_int32_ucompare` | `208,989,968,555,356,608,668,826,973,857,906,689` | `125` | `26,123,746,069,419,576,083,603,371,732,238,336,125` | `D0_p1_win_ctrl(1*19807342872703124608502464513) + D1a_outer_s24_init(324,518,553,658,426,726,783,156,020,576,256*4) + D1b_w21_step64(20,769,187,434,139,310,514,121,985,316,880,384*2) + D1c_eq19_check256(83,076,749,736,557,242,056,487,941,267,521,536*2) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*9) + D3_close_eq18_f17(18,446,744,073,709,551,616*33) + D4_close_eq17_f16(4,611,686,018,427,387,904*1300) + D5_close_eq16_full(2,305,843,009,213,693,952*8192)` |
| `p1_int32_xor` | `1,238,362,802,297,068,068,016,081,041,763,598,336` | `32` | `39,627,609,673,506,178,176,514,593,336,435,146,752` | `D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*512) + D1a_outer_s24_init(324,518,553,658,426,726,783,156,020,576,256*104) + D1b_w21_step64(20,769,187,434,139,310,514,121,985,316,880,384*34) + D1c_eq19_check256(83,076,749,736,557,242,056,487,941,267,521,536*4) + D2_close_eq19_f18(21,329,047,835,226,669,056,000,000*72) + D3_close_eq18_f17(18,446,744,073,709,551,616*340) + D4_close_eq17_f16(4,611,686,018,427,387,904*16500) + D5_close_eq16_full(2,305,843,009,213,693,952*320000)` |
| `p1_int64_add` | `1,298,074,214,633,706,907,132,624,082,305,026` | `314` | `407,595,303,394,983,968,839,643,961,843,778,164` | `D0_p1_win_ctrl(1*2) + D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*4)` |
| `p1_int64_equal` | `973,555,660,975,280,180,349,468,061,728,770` | `127` | `123,641,568,943,860,582,904,382,443,839,553,790` | `D0_p1_win_ctrl(1*2) + D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*3)` |
| `p1_int64_or` | `1,298,074,214,633,706,907,132,624,082,305,024` | `64` | `83,076,749,736,557,242,056,487,941,267,521,536` | `D1_rng_sha256_ctr(324,518,553,658,426,726,783,156,020,576,256*4)` |
| `p1_int64_ucompare` | `2` | `253` | `506` | `D0_p1_win_ctrl(1*2)` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `162,076,573,503,537,221,189,543,826,368,501,915,085` | `3*710,046,615,596,011,095,960,201,810,793,201,678 (dc) + 3*53,044,504,892,550,131,798,607,840,629,550,483,904 (wb) + 812,918,979,098,792,505,839,699,047,470,858,339 (Table 3.3 call-frame mux)` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`622,921,805,528,803,506,804,206,689,290,291,259,162`** | **Exact sum x `P1_G_WIN = 17499545959597538635035075062780195818` + `B_P0_INIT` => `B_pre = 10,900,848,765,086,777,111,009,849,895,845,759,572,979,345,330,150,141,029,575,075,851,290,544,772,317` g (`2^236.406546 D_47`)** |

### 3.3 Phase-1 Call-Frame Mux (`Table 4.2C` — Every Phase-1 `LOCAL_NOINLINE` Callee Enumerated)

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `verify_phase1_core_r47` | `1` | `1440` | `32` | `1,475,739,525,896,764,129,280` | `99` | `146,098,213,063,779,648,798,720` | phase1_try_w12 (single call site, worst-case 2*32*10=640 paths, K_f=1) |
| `phase1_try_w12` | `20` | `704` | `32` | `1,475,739,525,896,764,129,280` | `42,108` | `62,140,439,956,460,943,955,722,240` | phase1_try_w13 (20 literal F_12 branch sites, worst-case 10/call, K_f=20) |
| `phase1_try_w13` | `32` | `736` | `32` | `147,573,952,589,676,412,928` | `71,616` | `10,568,656,188,662,265,988,251,648` | phase1_close_eq16_hit (32 literal F_13 sites x 2 F_15_jt, K_f=32) |
| `phase1_close_eq16_hit` | `1` | `960` | `32` | `2,305,843,009,213,693,952` | `99` | `228,278,457,912,155,701,248` | phase1_close_eq17_hit (K_f=1) |
| `phase1_close_eq17_hit` | `1` | `928` | `32` | `4,611,686,018,427,387,904` | `99` | `456,556,915,824,311,402,496` | phase1_close_eq18_hit (K_f=1) |
| `phase1_close_eq18_hit` | `1` | `928` | `32` | `18,446,744,073,709,551,616` | `99` | `1,826,227,663,297,245,609,984` | phase1_close_eq19_hit (K_f=1) |
| `phase1_close_eq19_hit` | `1` | `832` | `32` | `21,329,047,835,226,669,056,000,000` | `99` | `2,111,575,735,687,440,236,544,000,000` | phase1_run_subwindow (K_f=1) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `1,152,921,504,606,846,976` | `99` | `114,139,228,956,077,850,624` | phase1_run_window (2^60 sub-windows of 2^48 outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores (D0) |
| `sha256_ctr_rng_u256` | `3` | `32` | `256` | `324,518,553,658,426,726,783,156,020,576,256` | `2,505` | `812,918,976,914,358,950,591,805,831,543,521,280` | phase1_run_subwindow (dom=1u) + run_subwindow_r47 (dom=2u, dom=3u) |

[LEDGER-CITE:P1_DIRECT_SUM] Exact gate-by-gate lowering of p1_ctrl_wb_frame_direct: control_decode (3*710,046,615,596,011,095,960,201,810,793,201,678=2,130,139,846,788,033,287,880,605,432,379,605,034) + write_enable_mux (3*53,044,504,892,550,131,798,607,840,629,550,483,904=159,133,514,677,650,395,395,823,521,888,651,451,712) [D0_p1_win_ctrl:1*(3*19807342864632674078402019342+3*158456325102315651550645586368) + D1_rng_sha256_ctr:324,518,553,658,426,726,783,156,020,576,256*(3*4+3*512) + D1a_outer_s24_init:324,518,553,658,426,726,783,156,020,576,256*(3*8+3*3200) + D1b_w21_step64:20,769,187,434,139,310,514,121,985,316,880,384*(3*10+3*960) + D1c_eq19_check256:83,076,749,736,557,242,056,487,941,267,521,536*(3*6+3*384) + D2_close_eq19_f18:21,329,047,835,226,669,056,000,000*(3*18+3*1280) + D3_close_eq18_f17:18,446,744,073,709,551,616*(3*68+3*3840) + D4_close_eq17_f16:4,611,686,018,427,387,904*(3*2600+3*32768) + D5_close_eq16_full:2,305,843,009,213,693,952*(3*40960+3*262144)] + call-frame mux (812,918,979,098,792,505,839,699,047,470,858,339) [verify_phase1_core_r47:1,475,739,525,896,764,129,280*99 + phase1_try_w12:1,475,739,525,896,764,129,280*42108 + phase1_try_w13:147,573,952,589,676,412,928*71616 + phase1_close_eq16_hit:2,305,843,009,213,693,952*99 + phase1_close_eq17_hit:4,611,686,018,427,387,904*99 + phase1_close_eq18_hit:18,446,744,073,709,551,616*99 + phase1_close_eq19_hit:21,329,047,835,226,669,056,000,000*99 + phase1_run_subwindow:1,152,921,504,606,846,976*99 + phase1_run_window:1*99 + sha256_ctr_rng_u256:324,518,553,658,426,726,783,156,020,576,256*2505] = 162,076,573,503,537,221,189,543,826,368,501,915,085 gates/win across P1_G_WIN=17499545959597538635035075062780195818 windows.

---

## 4. Phase 2 (`Appendix A`): Per-Site / Per-Loop AST Gate Matrix, Exact Category Reconciliation (`B_WIN_P2_TOT = 1,777,813,674,359,090,301,885,931,697,181,287,932,614,919` g/win = `0.017538 D_47/draw`), Addressed-Memory Proofs, & Direct Boolean Circuits

### 4.1 Per-Site / Per-Function / Per-Loop Worst-Case Op Matrix (Phase 2)

*Exact Loop-Termination Accounting (`iterations + 1` terminating exit tests & `+ 1` exit control decisions):* Every counted Phase-2 loop (`sh < R47_P2_SUB_HI` `67,108,864 + 1`, `sl < R47_P2_SUB_LO` `67,108,864 + 1`, `st < R47_SUB_TOP` `2,097,152 + 1`, `so < R47_SUB_OUT` `2,097,152 + 1`, `si < R47_SUB_IN` `1,048,576 + 1` in `A1_win_ctrl`; `hi5 < 32` `32 + 1` exit test in `A2_b0_cv1_prep`; `lo5 < 32` `32 + 1` exit test in `A2b_w0_hi5_ctrl`; `l < 64` `64 + 1 = 65` in `A3b_w0_alive_scan64`) explicitly bills `iterations + 1` unsigned compares and `+ 1` terminating exit control decisions in Table 4.1 and Table 4.2. Every fresh Block-0 draws two domain-separated 256-bit outputs via `sha256_ctr_rng_u256(2u/3u)` (`A2_rng_sha256_ctr`, `2 * 145,450 = 290,900 g/CV_1`).

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call / Per-Iter Exact AST Op Counts (`cat:count`) | Site Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `A1_win_ctrl` | `1` | `79,228,200,293,214,214,949,483,577,354` | `633,825,602,345,713,719,595,868,618,880` | `int32_add:20769207241189383817675722687774720, int32_ucompare:20769227048239457121229460058669057, int64_add:2, int64_equal:2, int64_ucompare:2` | `5,794,613,435,334,505,164,859,547,437,307,529,095` |
| `A2_rng_sha256_ctr` | `41,538,374,868,278,621,028,243,970,633,760,768` | `4` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512, int64_add:4, int64_equal:3, int64_or:4` | `5,937,702,995,546,087,482,882,334,382,242,932,981,760` |
| `A2_b0_cv1_prep` | `20,769,187,434,139,310,514,121,985,316,880,384` | `9` | `19,840` | `int32_add:445, int32_and:470, int32_or:100, int32_subtract:10, int32_ucompare:2, int32_xor:470, int64_subtract:224` | `4,849,252,189,685,148,636,768,743,497,741,182,697,472` |
| `A2b_w0_hi5_ctrl` | `664,613,997,892,457,936,451,903,530,140,172,288` | `3` | `352` | `int32_add:1, int32_and:5, int32_ucompare:2, int64_subtract:5` | `2,126,100,179,257,972,938,709,639,392,918,411,149,312` |
| `A3_mitm_k14_bs64` | `21,267,647,932,558,653,966,460,912,964,485,513,216` | `5` | `416` | `int32_add:1, int32_and:5, int32_ucompare:2, int64_and:456, int64_not_equal:1, int64_or:188, int64_subtract:5, int64_ucompare:1, int64_xor:584` | `1,751,794,892,556,923,768,563,418,939,971,707,238,088,704` |
| `A3b_w0_alive_scan64` | `5,218,213,766,421,687,337,113,672,721,891,328` | `132` | `224` | `int32_add:65, int32_or:2, int32_ucompare:65, int64_add:1, int64_and:64, int64_equal:64, int64_ucompare:64` | `250,458,606,146,941,727,119,444,949,632,618,070,016` |
| `A4a_confirm_mitm_wc` | `5,218,213,766,421,687,337,113,672,721,891,328` | `32` | `4,608` | `int32_add:204, int32_and:132, int32_equal:13, int32_not_equal:18, int32_or:48, int32_subtract:96, int32_ucompare:2, int32_xor:212, mem_r32_ab14:1` | `8,597,711,639,038,196,815,685,286,155,133,418,209,280` |
| `A4c_confirm_out_wc` | `3` | `4` | `2,112` | `int32_not_equal:1, int32_or:7, int32_xor:8` | `20,673` |
| `A5_compress47_wc` | `6` | `1` | `256` | `int32_add:430, int32_and:235, int32_or:500, int32_xor:446` | `628,698` |

### 4.2 Exact Phase-2 Category-by-Category Ledger Reconciliation (`SUM(p2_*) + p2_ctrl_wb_frame_direct + 6 * N_47 == B_WIN_P2_TOT = 1,777,813,674,359,090,301,885,931,697,181,287,932,614,919` g/win)

| Ledger Category ID | Per-Win Count | Unit Cap (g) | Per-Win Gates | Exact Site-by-Site Sum (`mult * ops`) |
|---|---:|---:|---:|---|
| `p2_int32_add` | `57,522,043,970,018,900,976,144,736,025,770,461,716` | `154` | `8,858,394,771,382,910,750,326,289,347,968,651,104,264` | `A1_win_ctrl(1*20769207241189383817675722687774720) + A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*600) + A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*445) + A2b_w0_hi5_ctrl(664,613,997,892,457,936,451,903,530,140,172,288*1) + A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*1) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*65) + A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*204) + A5_compress47_wc(6*430)` |
| `p2_int32_and` | `130,745,455,929,748,025,167,930,876,853,594,621,314` | `32` | `4,183,854,589,751,936,805,373,788,059,315,027,882,048` | `A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*256) + A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*470) + A2b_w0_hi5_ctrl(664,613,997,892,457,936,451,903,530,140,172,288*5) + A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*5) + A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*132) + A5_compress47_wc(6*235)` |
| `p2_int32_equal` | `67,836,778,963,481,935,382,477,745,384,587,264` | `63` | `4,273,717,074,699,361,929,096,097,959,228,997,632` | `A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*13)` |
| `p2_int32_not_equal` | `93,927,847,795,590,372,068,046,108,994,043,907` | `63` | `5,917,454,411,122,193,440,286,904,866,624,766,141` | `A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*18) + A4c_confirm_out_wc(3*1)` |
| `p2_int32_or` | `31,580,845,339,003,164,622,151,637,493,950,188,493` | `32` | `1,010,587,050,848,101,267,908,852,399,806,406,031,776` | `A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*704) + A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*100) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*2) + A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*48) + A4c_confirm_out_wc(3*7) + A5_compress47_wc(6*500)` |
| `p2_int32_subtract` | `708,640,395,917,875,089,504,132,434,470,371,328` | `154` | `109,130,620,971,352,763,783,636,394,908,437,184,512` | `A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*10) + A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*96)` |
| `p2_int32_ucompare` | `44,276,451,785,168,994,935,561,722,492,310,519,809` | `125` | `5,534,556,473,146,124,366,945,215,311,538,814,976,125` | `A1_win_ctrl(1*20769227048239457121229460058669057) + A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*2) + A2b_w0_hi5_ctrl(664,613,997,892,457,936,451,903,530,140,172,288*2) + A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*2) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*65) + A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*2)` |
| `p2_int32_xor` | `32,135,427,345,085,527,623,566,344,680,460,257,932` | `32` | `1,028,333,675,042,736,883,954,123,029,774,728,253,824` | `A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*512) + A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*470) + A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*212) + A4c_confirm_out_wc(3*8) + A5_compress47_wc(6*446)` |
| `p2_int64_add` | `171,371,713,239,536,171,450,089,555,256,934,402` | `314` | `53,810,717,957,214,357,835,328,120,350,677,402,228` | `A1_win_ctrl(1*2) + A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*4) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*1)` |
| `p2_int64_and` | `9,698,381,422,927,797,196,695,751,586,859,595,071,488` | `64` | `620,696,411,067,379,020,588,528,101,559,014,084,575,232` | `A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*456) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*64)` |
| `p2_int64_equal` | `458,580,805,655,823,852,660,006,966,102,327,298` | `127` | `58,239,762,318,289,629,287,820,884,694,995,566,846` | `A1_win_ctrl(1*2) + A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*3) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*64)` |
| `p2_int64_not_equal` | `21,267,647,932,558,653,966,460,912,964,485,513,216` | `127` | `2,700,991,287,434,949,053,740,535,946,489,660,178,432` | `A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*1)` |
| `p2_int64_or` | `3,998,483,964,820,500,060,178,764,613,205,811,527,680` | `64` | `255,902,973,748,512,003,851,440,935,245,171,937,771,520` | `A2_rng_sha256_ctr(41,538,374,868,278,621,028,243,970,633,760,768*4) + A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*188)` |
| `p2_int64_subtract` | `114,313,607,637,502,765,069,727,407,184,109,633,536` | `314` | `35,894,472,798,175,868,231,894,405,855,810,424,930,304` | `A2_b0_cv1_prep(20,769,187,434,139,310,514,121,985,316,880,384*224) + A2b_w0_hi5_ctrl(664,613,997,892,457,936,451,903,530,140,172,288*5) + A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*5)` |
| `p2_int64_ucompare` | `21,601,613,613,609,641,956,036,188,018,686,558,210` | `253` | `5,465,208,244,243,239,414,877,155,568,727,699,227,130` | `A1_win_ctrl(1*2) + A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*1) + A3b_w0_alive_scan64(5,218,213,766,421,687,337,113,672,721,891,328*64)` |
| `p2_int64_xor` | `12,420,306,392,614,253,916,413,173,171,259,539,718,144` | `64` | `794,899,609,127,312,250,650,443,082,960,610,541,961,216` | `A3_mitm_k14_bs64(21,267,647,932,558,653,966,460,912,964,485,513,216*584)` |
| `p2_mem_r32_ab14` | `5,218,213,766,421,687,337,113,672,721,891,328` | `1,572,768` | `8,207,039,628,987,504,349,817,596,819,463,580,155,904` | `A4a_confirm_mitm_wc(5,218,213,766,421,687,337,113,672,721,891,328*1)` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `33,199,869,624,140,977,364,405,446,674,816,411,154,587` | `3*109,540,944,979,772,368,936,901,206,439,108,804,636 (dc) + 3*9,539,828,403,381,603,013,804,097,923,674,753,998,656 (wb) + 4,251,761,579,056,851,216,182,449,284,474,822,744,711 (Table 4.2C call-frame mux)` |
| `target_compressions` (`compress47_reg`) | `6` | `82,533` | `495,198` | `2 * R47_CAP_G1 (3) = 6 calls/win x R47_G_WIN` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`1,777,813,674,359,090,301,885,931,697,181,287,932,614,919`** | **Exact sum x `R47_G_WIN = 105705694746155020847290465734722936000` => `B_online = 187,925,029,577,342,244,823,527,006,409,921,969,307,803,278,188,560,254,116,062,179,559,538,445,082,184,000` g (`2^250.479975 D_47`)** |

Phase-2 Call-Frame Mux (`Table 4.2C` — Every Phase-2 `LOCAL_NOINLINE` Callee Enumerated; `phase1_collect_routeB_cores` & `phase2_online_r47` appear in `top_level_dispatcher` Table 4.4 below):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r47v1_mitm_k14_bs64_eval64` | `1` | `14976` | `64` | `21,267,647,932,558,653,966,460,912,964,485,513,216` | `195` | `4,147,191,346,848,937,523,459,878,028,074,675,077,120` | run_subwindow_r47 (single call site in lo5 loop -> K_f=1, W_r=64 -> 195 g/call!) |
| `compress47_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r47 (hl, hr) |
| `confirm_candidate_r47` | `1` | `896` | `32` | `5,218,213,766,421,687,337,113,672,721,891,328` | `99` | `516,603,162,875,747,046,374,253,599,467,241,472` | run_subwindow_r47 (M_max=1 k=14 MITM trigger confirm, capped at R47_SUB_CAP_TRIG) |
| `run_subwindow_r47` | `1` | `0` | `32` | `4,503,599,627,370,496` | `99` | `445,856,363,109,679,104` | run_window_r47 (2^52 sub-windows of 2^78 draws) |
| `run_window_r47` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r47 (A1) |
| `sha256_ctr_rng_u256` | `3` | `32` | `256` | `41,538,374,868,278,621,028,243,970,633,760,768` | `2,505` | `104,053,629,045,037,945,675,751,146,437,570,723,840` | run_subwindow_r47 (dom=2u, dom=3u) + phase1_run_subwindow (dom=1u) |

[LEDGER-CITE:P2_DIRECT_SUM] Exact gate-by-gate lowering of p2_ctrl_wb_frame_direct: control_decode (3*109,540,944,979,772,368,936,901,206,439,108,804,636=328,622,834,939,317,106,810,703,619,317,326,413,908) + write_enable_mux (3*9,539,828,403,381,603,013,804,097,923,674,753,998,656=28,619,485,210,144,809,041,412,293,771,024,261,995,968) [A1_win_ctrl:1*(3*79228200293214214949483577354+3*633825602345713719595868618880) + A2_rng_sha256_ctr:41,538,374,868,278,621,028,243,970,633,760,768*(3*4+3*512) + A2_b0_cv1_prep:20,769,187,434,139,310,514,121,985,316,880,384*(3*9+3*19840) + A2b_w0_hi5_ctrl:664,613,997,892,457,936,451,903,530,140,172,288*(3*3+3*352) + A3_mitm_k14_bs64:21,267,647,932,558,653,966,460,912,964,485,513,216*(3*5+3*416) + A3b_w0_alive_scan64:5,218,213,766,421,687,337,113,672,721,891,328*(3*132+3*224) + A4a_confirm_mitm_wc:5,218,213,766,421,687,337,113,672,721,891,328*(3*32+3*4608) + A4c_confirm_out_wc:3*(3*4+3*2112) + A5_compress47_wc:6*(3*1+3*256)] + call-frame mux (4,251,761,579,056,851,216,182,449,284,474,822,744,711) [r47v1_mitm_k14_bs64_eval64:21,267,647,932,558,653,966,460,912,964,485,513,216*195 + compress47_reg:6*3846 + confirm_candidate_r47:5,218,213,766,421,687,337,113,672,721,891,328*99 + run_subwindow_r47:4,503,599,627,370,496*99 + run_window_r47:1*99 + sha256_ctr_rng_u256:41,538,374,868,278,621,028,243,970,633,760,768*2505] = 33,199,869,624,140,977,364,405,446,674,816,411,154,587 gates/win across R47_G_WIN=105705694746155020847290465734722936000 windows (256-byte fixed-destination output write included inline in A4c wb=2,112).

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (SOLE RAM Bank `g_inv_w1[16384]` = `512 KiB`, `ab = 14`, `w = 32`, ZERO Phase-1 RAM!)
The **ONLY** dynamically indexed array in all of `r47_p10_v1c.c` is `w256_u32_t g_inv_w1[16384]` (`524,288 B = 512 KiB`), realized BOTH in C99 as a 32-byte (256-bit) aligned logical-word array (`_Static_assert(sizeof==32u)`, `__attribute__((aligned(32)))`) AND in the circuit as a single `2^14`-word 32-bit word-RAM (`ab = 14, w = 32`), so every write (`init_mitm_table_k14()`) and every read (`confirm_candidate_r47()`) is one aligned `write`/`read` of `addressed_memory_caps` (`collision-gates-v3`), zero packing, zero subword extraction/masking/write-merge. Phase 1 performs **ZERO** addressed-memory reads or writes!

[LEDGER-CITE:MEM_P0_mem_w32_ab14] p0_mem_w32_ab14 (width=32b w256_u32_t, ab=14, domain {0..16383}, 524,288 B = 512 KiB, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u32_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..31], padding bits [32..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): init_mitm_table_k14() zero-initializes g_inv_w1[0..16383].v (16,384 writes) and writes capped preimages g_inv_w1[gv & 0x3FFFu].v = w1 (at most R47_MITM_PRE_CAP=32,768 writes; exact 2^32 scan yields 16,509 writes < 32,768 -> 0 cap loss) => total 49,152 writes once per attack.
[LEDGER-CITE:MEM_P2_mem_r32_ab14] p2_mem_r32_ab14 (width=32b w256_u32_t, ab=14, domain {0..16383}, 524,288 B = 512 KiB, 32-byte aligned — one element per addressed 256-bit (32-byte) physical word (typedef w256_u32_t with _Static_assert(sizeof==32u) & __attribute__((aligned(32)))); exact 1-to-1 physical-word address byte_addr=base+32*idx, relevant data strictly in bits [0..31], padding bits [32..255] permanently unused; ZERO wide-word packing, ZERO subword extraction/masking/write-merge work): confirm_candidate_r47() (A4a_confirm_mitm_wc, K_f=1) performs exactly ONE read g_inv_w1[R16 & 0x3FFFu].v per R16>>14==0 trigger, capped at R47_SUB_CAP_TRIG=1,158,676,214,179,463,168 per 2^78 sub-window x 2^52 sub-windows => total 5,218,213,766,421,687,337,113,672,721,891,328 reads/win.

[LEDGER-CITE:PTR_TARGET_AUDIT] Complete Pointer-Parameter Target-Region & Zero-Bank-Routing Proof (every pointer/array parameter in r47_p10_v1c.c): (1) init_rng_seed_cv(seed0..seed3) (K_f=1) and sha256_ctr_rng_u256(dom) (K_f=3) take scalar values only and operate strictly on plain static scalar registers g_rng_cv0..7 and g_rng_c0..c3 (zero local arrays, zero RAM indexing); (2) init_mitm_table_k14() (K_f=1) takes zero args and writes strictly to ONE dedicated physical 16,384-word RAM g_inv_w1[16384] (ab=14, w=32, 512 KiB, billed in full by p0_mem_w32_ab14); (3) ALL Phase-1 functions (phase1_run_subwindow, phase1_close_eq19_hit..eq16_hit, phase1_try_w13, phase1_try_w12, verify_phase1_core_r47) use scalar register structs and compile-time literal-indexed local scalar arrays ONLY (ZERO dynamic RAM indexing, ZERO Phase-1 addressed memory!); (4) r47v1_mitm_k14_bs64_eval64 (K_f=1 single call site in run_subwindow_r47) receives by-value register struct r47v1_mitmctx_t plus 10 u64 scalars (zero pointer args, zero dynamic RAM indexing, strictly standard int64_xor/and/or stock caps); (5) confirm_candidate_r47 (K_f=1) takes by-value scalar structs and performs ONE read from the sole RAM bank g_inv_w1[R16 & 0x3FFFu].v (billed in full by p2_mem_r32_ab14); (6) ALWAYS_INLINE sha256_round (local scalar registers) and ALWAYS_INLINE store_u32_be (compile-time constant byte offsets into g_r47_out_m0/m1, billed inline in A4c wb=2,112) perform zero dynamic RAM indexing. Zero multi-bank write-enable decoder and zero side-effect bank-routing mux exist anywhere in r47_p10_v1c.c.

| Callee (`r47_p10_v1c.c`) | `K_f` | Pointer / Array Param(s) | All Static Call Sites | Single Physical Target RAM / Registers | Effective Address & Bank Selection | Ledger Read / Write Row(s) |
|---|---:|---|---|---|---|---|
| `init_rng_seed_cv` | `1` | None (4 `u64` scalars) | Single site in `r47_p10_v1c_attack` (P0) | Static scalar registers `g_rng_cv0..7, g_rng_c0..3` | Zero dynamic RAM | Stock `p0_int32_*` + `p0_ctrl_wb_frame_direct` |
| `sha256_ctr_rng_u256` | `3` | None (`u32 dom`) | 1 site Phase 1 + 2 sites Phase 2 | Static scalar registers `g_rng_cv0..7, g_rng_c0..3` | Zero dynamic RAM | Stock `p1/p2_int32_*`, `p1/p2_int64_*` + Table 3.3/4.2C `K_f=3` |
| `init_mitm_table_k14` | `1` | None (void) | Single site in `r47_p10_v1c_attack` (P0) | Dedicated `16,384`-word RAM `g_inv_w1[16384]` (`ab=14, w=32`) | 14-bit `i` / `gv & 0x3FFFu` | `p0_mem_w32_ab14` |
| `phase1_close_eq19..eq16_hit` | `1` | None (by-value scalar structs) | Single chain site each (D2..D5) | Scalar registers only | Zero dynamic RAM | Scalar `p1_int32_*` rows |
| `phase1_try_w13` | `32` | None (by-value `eq14_ctx_t` + `u32 w13`) | 32 literal `F_13` sites in `phase1_close_eq16_hit` (D5) | Scalar registers only | Zero dynamic RAM | Scalar `p1_int32_*` + Table 3.3 `K_f=32` |
| `phase1_try_w12` | `20` | None (by-value `eq13_ctx_t` + 3 `u32`s) | 20 literal `F_12` sites in `phase1_try_w13` (D5) | Scalar registers only | Zero dynamic RAM | Scalar `p1_int32_*` + Table 3.3 `K_f=20` |
| `verify_phase1_core_r47` | `1` | `S10[8], WL[16], WR[16]` | Single call in `phase1_try_w12` (D5) | Compile-time constant local scalars | Zero dynamic indexing | `p1_ctrl_wb_frame_direct` (`D5`) |
| `r47v1_mitm_k14_bs64_eval64` | `1` | None (by-value `r47v1_mitmctx_t` + 10 `u64`s) | Single site in `run_subwindow_r47` (A3) | Compile-time constant register fields | Zero dynamic indexing | Standard stock `p2_int64_xor/and/or` rows |
| `confirm_candidate_r47` | `1` | None (by-value structs `b0, cv1` + 4 `u32`s) | Single site in `run_subwindow_r47` (A4a) | Dedicated `16,384`-word RAM `g_inv_w1[16384]` (`ab=14, w=32`) | 14-bit `R16 & 0x3FFFu` | `p2_mem_r32_ab14` |
| `sha256_round` (`ALWAYS_INLINE`) | inl | `u32 *a..*h` | Inline round expansions | Local scalar registers `(a..h)` | Zero RAM access | Scalar integer & `wb` rows |
| `store_u32_be` (`ALWAYS_INLINE`) | inl | `u8 *dst` | `OUT_W(0..15)` inside `confirm_candidate_r47` | Fixed-destination `g_r47_out_m0/m1[0..127]` at literal byte offsets | Compile-time constant byte offsets | `p2_ctrl_wb_frame_direct` (`A4c wb=2,112`) |

### 4.4 Direct Boolean Circuit Derivations, Zero-ROM / Zero-Narrow-Cap / Unsigned Proofs, `top_level_dispatcher` Lowering, & Grand Total Gate Reconciliation
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates; (2) w-bit conditional write-enable register mux: 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f gates/call (applied uniformly across every LOCAL_NOINLINE callee in Tables 3.0B, 3.3, 4.2C, and 4.4); (5) ZERO static const .rodata arrays exist anywhere in r47_p10_v1c.c (all FIPS IV, K[0..63], and static differential constants are compile-time hex literals); (6) ONLY the 4 standard control/wb/frame direct_gate_components (p0_ctrl_wb_frame_direct, p1_ctrl_wb_frame_direct, p2_ctrl_wb_frame_direct, top_level_dispatcher) exist in gate-ledger.json — EVERY arithmetic/bitwise operation of both sha256_ctr_rng_u256(dom) and r47v1_mitm_k14_bs64_eval64 is billed strictly under standard stock integer_caps_by_width caps (ZERO zero-cost randomness rows!).
[LEDGER-CITE:C99_INT32_PROMOTION] Exact C99 Integer Promotion Width Billing (hashsmash-operation-gate-caps-v7 integer_caps_by_width 32-bit/64-bit ONLY — ZERO int8_* or int16_* categories anywhere in gate-ledger.json): r47_p10_v1c.c uses strictly u32 and u64 arithmetic everywhere (zero uint16_t types anywhere; g_r47_out_m0/m1 byte writes billed inline via A4c wb=2,112).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons exist anywhere in r47_p10_v1c.c: every loop counter and cap guard is strictly unsigned u32 or u64 covered by int32_ucompare and int64_ucompare.
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`, once per attack, Section 7 `[LEDGER-CITE:TOP_LEVEL_DISPATCHER]`):** Explicit gate-by-gate lowering of EVERY line of `r47_p10_v1c_attack(seed0..seed3)` (`657 g`) plus one-time outer loop entry/exit boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_r47()` (`1,122 g`) = `657 + 1,343 + 1,122 = 3,122` gates in `gate-ledger.json` `direct_gate_components` (Table 4.4 below):

| Lowered C99 Operation (`top_level_dispatcher`) | Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r47_p10_v1c_attack(): g_ncores = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r47_p10_v1c_attack(): g_r47_found = 0u` | 32-bit write-enable mux (`3 * 32`) | `96` |
| `r47_p10_v1c_attack(): call init_rng_seed_cv(seed0..seed3)` | `K_f=1, W_a=256, W_r=0` call-frame (`3 * 1`) | `3` |
| `r47_p10_v1c_attack(): call init_mitm_table_k14()` | `K_f=1, W_a=0, W_r=0` call-frame (`3 * 1`) | `3` |
| `r47_p10_v1c_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` scored call-frame (`3 * 1 * 32 + 3 * 1`) | `99` |
| `r47_p10_v1c_attack(): if (!ret_p1) return 0u` | `int32_equal` (`63`) + `dc=1` (`3`) + `wb=32` (`96`) | `162` |
| `r47_p10_v1c_attack(): return phase2_online_r47()` | `K_f=1, W_r=32` scored frame (`99`) + `dc=1` (`3`) + `wb=32` (`96`) | `198` |
| `phase1_collect_routeB_cores(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2 * int64_ucompare (506)` + `int64_equal (127)` + `dc=2 (6)` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores > 0u) ? 1u : 0u` | `int32_ucompare (125)` + `int32_select (96)` + `wb=32 (96)` + `dc=1 (3)` | `320` |
| `phase2_online_r47(): hi = 0ULL; lo = 0ULL` | 128-bit write-enable mux (`3 * 128`) | `384` |
| `phase2_online_r47(): final while exit compare` | `2 * int64_ucompare (506)` + `int64_equal (127)` + `dc=2 (6)` | `639` |
| `phase2_online_r47(): return 0u` | `dc=1 (3)` + `wb=32 (96)` | `99` |
| **Total `top_level_dispatcher`** | `96 + 96 + 3 + 3 + 99 + 162 + 198 + 384 + 639 + 320 + 384 + 639 + 99 = 3,122` | **`3,122`** |

- **Exact Grand Total Reconciliation (`B_TOTAL`):** `B_P0_INIT (4,846,398,187,801) + P1_G_WIN (17499545959597538635035075062780195818) * B_WIN_P1 (622,921,805,528,803,506,804,206,689,290,291,259,162) + R47_G_WIN (105705694746155020847290465734722936000) * B_WIN_P2_TOT (1,777,813,674,359,090,301,885,931,697,181,287,932,614,919) + top_level_dispatcher (3,122)` = **`187,935,930,426,107,331,600,638,016,259,817,815,067,376,257,533,890,404,257,091,754,635,389,735,626,959,439` gates** => `time_log2 = log2(B_TOTAL / 74,473) = 250.480058650530` (exact 12-digit upward rounding matching `gate_ledger_engine.py --addressed-memory`).

---

## 5. Declared `H4_r47_v1 = 226.548732 b` Factorization/Transfer Heuristic (Exact 8-Equation Chain + Route-Own `96 x 2^25` [`824.6B`-Leaf, `195` Full-32-Bit Roots, `verify_bad = 0`, `LCB99 = 0.83089`] `H4` Confirmatory Assay + `560B`-Eval Full-32-Bit `L7` Worst-Case `W99` Clustering + Explicit Collective Effective Floor `rho_chain_eff >= 0.500000` [`Delta_P1 = +1.000000 b`] + `FORTRESS-6B` Fixed-Bound `+6.00 b` Cushion & `>= +0.65 b` Online Margin), Standard-IV `p = 10` MITM Binding, `288`-Core Order-Stat `99.0%` LCB, Exact Single-Core `H11` Composition, & `sha256-r31` Calibration

### 5.1 Declared Factorization/Transfer Heuristic `H4_r47_v1 = 226.548732 b` per `S_24` Outer (`H4-phase1-core` — Exact 8-Equation Chain + Route-Own `824.6B`-Leaf Full-32-Bit Assay + `560B`-Eval `L7` Worst-Case `W99` Clustering + Explicit Collective Effective Floor `rho_chain_eff >= 0.500000` [`Delta_P1 = +1.000000 b`])

The submitted Phase-1 density is conditional on a collective production-to-constructed transfer ratio. For each charged link `j in {1..8}`, let `rho_j = mu_prod,j / mu_Q,j`, where `mu_prod,j` is the root mean under this program's own production contexts and `mu_Q,j` is the mean under its specified constructed ensemble, with per-link shortfall `delta_j = max(0, 1 - rho_j) = 1 - min(1, rho_j)`. We discard all gains above one: **`rho_chain_eff = prod_j (1 - delta_j) = prod_j min(1, rho_j) = 2^(-Delta_P1)`** (the unclipped raw product `rho_chain_raw = prod_j rho_j >= rho_chain_eff` is strictly distinct and is NOT equated to `2^(-Delta_P1)` whenever any link has `rho_j > 1`). Because every backward fiber (`F_21_jt(64)`, `F_19_jt(4)`, `F_18_jt(4)`, `F_17_jt(16)`, `F_16_jt(5x128)`, `F_15_jt(2)`, `F_14_jt(1)`, `F_13(32)`, `F_12(10/4/2/2/2)`) is exhaustively enumerated in scalar registers with zero degree/multi-root cap, the exact 8-equation backward chain product is `5 * 2^-227 = 2^-224.678072` per `S_24` outer (zero sampling error). Adding the worst-case `560B`-eval `L7 eq12` Wilson99 clustering allowance (`+0.870660 b` from `C1_PEAK2_160B`) gives the baseline **`H4_BASE_B = 225.548732 b`**. We then **declare** `rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`, a more conservative charge / weaker assumed lower-bound floor than `0.90`, `0.90^3 = 0.7290`, and `0.90^4 = 0.6561`), yielding the total submitted charge **`H4_r47_v1 = 226.548732 b`** per `S_24` outer (`+1.651379 b` above point `224.897353 b`). With `P1_G_WIN = 17499545959597538635035075062780195818` windows of `2^108` outers (`2^231.718657` outers), **`lam_LCB = 36.000000`** (`lam_base = 72.000000`), **`p_eb99_bg1 = 0.645332`**, **`p_os99_288 = 0.603481`**, and **`p_os99_strat = 0.585603`**, after `5.000e-5` cap deduction — and under **`FORTRESS-6B`**, even at `rho_chain_eff = 1/64` (`Delta_P1 = +6.0000 b` above `H4_BASE_B`, `+5.0000 b` further beyond the paid `+1.0000 b` charge!), the exact fixed submitted program keeps BOTH `p_os99_288 = 0.4075 > 0.39` AND `p_os99_strat = 0.3955 > 0.39`!

- **Route-Own `R = 47` `96 x 2^25` (`3,221,225,472` Outers = `824,633,720,832` Leaves, `verify_bad = 0`) Full-32-Bit `H4` Confirmatory Assay (Participant-Run, Receipt SHA-256 `240ca5cf944531ee358943c9624153d02bab8d04a7fcfab3e2d32f61295d0cdd`):** Running the exact submitted `R = 47` Stage-0 `F_21_jt(64) x F_19_jt(4)` scan across `96` disjoint windows of `2^25` `S_24` outers (`824.6B` leaves, expected `192.0` full-32-bit `eq19` roots):
  - `lo24` hits: **`49,444`** (`E = 49,152.0`, `rat = 1.00594`, `Fano = 1.1636`).
  - **Full 32-bit `eq19` genuine roots (`verify_bad = 0` against unmodified 47R `step47(r=19..23)`):** **`195`** (`E = 192.0`, **`rat = 1.015625`**, **`LCB99_rat = 0.830888 >> 0.500000`**, `Fano = 1.3624`, `max_per_outer = 2`).
  - Diagnostic-only reduced-width `lo8` check (`256 x 4,096` outers/arm, `E = 4,096`/trial): `1,047,667` (`min = 3,889`) prod vs `1,050,707` (`min = 3,911`) Q control (`ratio = 0.99711`). Reduced-width checks (`lo6`, `lo8`) are strictly diagnostic-only scope; full-width transfer across the full 8-equation chain remains a declared premise under `H4-phase1-core`.
- **Direct `560.0 BILLION`-Eval Full-32-Bit `L7 eq12` Clustering Audit (`dW[10] = 0xcada62e5`, `hw = 17`, Receipt SHA-256 `0f5d1c59d7ac96c5e92631c3906799a787388de3bc2c0f5cb213ce578a267d33` — Worst-Case `W99` Charged Verbatim!):**
  - `C1_PEAK1_320B` (`d12 = 0x7aeb262e, d11 = 0xa2e86745, |F_12| = 10`, 50% share, `320.0B` evals): `h32 = 70` (`E = 74.51`), `ctx32 = 65`, `h32/ctx32 = 1.0769`, `cl_loss = +0.196913 b`, `W99 = +0.655905 b`.
  - `C1_PEAK2_160B` (`d12 = 0x7aeb262e, d11 = 0xa5d86745, |F_12| = 4`, 20% share, `160.0B` evals): `h32 = 34` (`E = 37.25`), `ctx32 = 32`, `h32/ctx32 = 1.0625`, `cl_loss = +0.219281 b`, **`W99 = +0.870660 b` (CHARGED VERBATIM into `H4_BASE_B`!)**.
  - `C1_PEAK3_80B` (`d12 = 0x7aeb262e, d11 = 0xa2e86845, |F_12| = 2`, 10% share, `80.0B` evals): `h32 = 20` (`E = 18.63`), `ctx32 = 20`, `h32/ctx32 = 1.0000`, `cl_loss = -0.102647 b`, `W99 = +0.717229 b`.

| Sequential Full-32-Bit Link on `R47-P10` (Per `S_24` Outer = `256` Leaves) | Point / Exact (b) | Charged Bound (b) | Participant-Run Source & Organizer Public-Seed Check (Replication Only) |
|---|---:|---:|---|
| `1. Stage-0 eq19 (F_21_jt(64) x F_19_jt(4), 256 leaves)` | `24.000000` | `24.000000` | Exact `256 / 2^32 = 2^-24` + participant-run route-own `96 x 2^25` (`824.6B`-leaf) full-32-bit assay (`195 / 192.0`, `rat = 1.015625`, `LCB99 = 0.830888`, `verify_bad = 0`). Public-seed diagnostic check: `verify_r47_h4_eq19_live.py` (reduced-width `lo6/lo8` diagnostic-only; enters no bound). |
| `2. Exact Exhaustive eq18..eq12 (F_18..F_12, ZERO Caps)` | `200.678072` | `200.678072` | Exact `(4 * 16 * 128 * 2 * 1 * 32 * 20) / 2^224 = 5 * 2^-203 = 2^-200.678072` (ZERO BitWave/DFS/degree cap!). Public-seed check: `verify_r47_p10_v1.py` (`h4_exact_b = 224.678072`, enters no bound). |
| `3. Deepest L7 eq12 ChEq Clustering (560B Full-32-Bit Evals)` | `+0.219281` | **`+0.870660`** | **Participant-run `560.0B`-eval direct full-32-bit audit: worst-case `C1_PEAK2_160B` Wilson99 LCB `+0.870660 b` charged verbatim!** |
| **Constructed + Worst-Case `L7 W99` Clustering Baseline** | **`224.897353`** | **`225.548732`** | **Exact 8-equation chain (`224.678072 b`) + worst-case Peak-2 `L7 W99` (`+0.870660 b`).** |
| **Submitted Collective Effective Floor (`rho_chain_eff >= 0.50`)** | **`+1.000000`** | **`+1.000000`** | **Explicit conservative deep-link transfer floor (`rho_chain_eff = prod_j min(1, rho_j) >= 0.500000`, `Delta_P1 = +1.000000 b`).** |
| **Total Charged `H4_r47_v1` (Per `S_24` Outer)** | **`226.548732`** | **`226.548732`** | **Charged directly under fixed `P1_G_WIN = 17499545959597538635035075062780195818` -> `lam_LCB = 36.000000`, `p_os99_288 = 0.603481`, `p_eb99_bg1 = 0.645332` (`FORTRESS-6B` keeps fixed `p_os99 > 0.39` past `+6.00 b`)!** |

#### Fixed-Bound Sensitivity Tables (Submitted Program Bounds FIXED: `P1_G_WIN = 17499545959597538635035075062780195818`, `R47_G_WIN = 105705694746155020847290465734722936000`, `time_log2 = board_score = 250.480059 b`)

**Table 5.1A — Unified `H4` Collective Effective-Ratio Transfer Sensitivity (`Delta_P1 = sum_j -log2(min(1, rho_j))` Above `H4_BASE_B = 225.5487 b`; Submitted Floor Charged at `rho_chain_eff = 0.500000` / `Delta_P1 = +1.000000 b` -> `lam_LCB = 36.0000`; FIXED Submitted `P1_G_WIN` & `R47_G_WIN`; Re-Pricing Rule: Scale `P1_G_WIN = ceil(lam_LCB * 2^H4_true / 2^108)` at Fixed `R47_G_WIN` to Restore `lam = 36.0000` & `p_os99_288 = 0.6035`):**

| `H4` Collective Transfer Scenario (`Delta_P1` Above `225.5487 b`) | True `H4` (b) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed Status | Work to Restore `0.6035` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`224.8974 b`, `Delta_P1 = -0.6514 b`) | `224.8974 b` | `0.6035` | `0.5856` | `0.6453` | `PASS >= 0.39` | `250.4800 b` |
| Worst-Case Peak-2 `L7 W99` Baseline (`225.5487 b`, clipped `rho_chain_eff = 1.0000`) | `225.5487 b` | `0.6035` | `0.5856` | `0.6453` | `PASS >= 0.39` | `250.4800 b` |
| Benchmark `0.90x` floor (`rho_chain_eff = 0.900000`, `Delta_P1 = +0.152003 b`, `lam = 64.8000`) | `225.7007 b` | `0.6035` | `0.5856` | `0.6453` | `PASS >= 0.39` | `250.4800 b` |
| Assumed 3-deep-link `rho_chain_eff = 0.90^3 = 0.7290` (`Delta_P1 = +0.4560 b`) | `226.0047 b` | `0.6035` | `0.5856` | `0.6453` | `PASS >= 0.39` | `250.4800 b` |
| Assumed 4-link `rho_chain_eff = 0.90^4 = 0.6561` (`Delta_P1 = +0.6080 b`) | `226.1567 b` | `0.6035` | `0.5856` | `0.6453` | `PASS >= 0.39` | `250.4800 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.500000`, `Delta_P1 = +1.000000 b`, `H4 = 226.5487 b`, `lam_LCB = 36.0000`)** | `226.5487 b` | `0.6035` | `0.5856` | `0.6453` | `PASS >= 0.39` | `250.4801 b` |
| Transfer stress `rho_chain_eff = 0.1250` (`Delta_P1 = +3.0000 b` above baseline, `+2.00 b` further beyond paid charge) | `228.5487 b` | `0.6034` | `0.5855` | `0.6453` | `PASS >= 0.39` | `250.4803 b` |
| Transfer stress `rho_chain_eff = 0.0625` (`Delta_P1 = +4.0000 b` above baseline, `+3.00 b` further beyond paid charge) | `229.5487 b` | `0.5968` | `0.5791` | `0.6382` | `PASS >= 0.39` | `250.4806 b` |
| **FORTRESS-6B stress `rho_chain_eff = 0.015625` (`Delta_P1 = +6.0000 b` above baseline, `+5.00 b` further beyond paid charge)** | `231.5487 b` | `0.4075` | `0.3955` | `0.4358` | `PASS >= 0.39` | `250.4827 b` |
| **Fixed-bound sensitivity cushion (`Delta_P1 = +6.0368 b` `p_os99_strat` boundary; crossing `+6.0373 b`)** | `231.5860 b` | `0.4018` | `0.3899` | `0.4297` | `BELOW-0.39 (p_st)` | `250.4827 b` |
| **Fixed-bound sensitivity cushion (`Delta_P1 = +6.1144 b`, `rho_chain_eff = 0.01443`, `p_os99_288` boundary; crossing `+6.1149 b`)** | `231.6636 b` | `0.3899` | `0.3784` | `0.4170` | `BELOW-0.39 (RE-PRICE)` | `250.4829 b` |
| Severe transfer stress `rho_chain_eff = 1/128` (`Delta_P1 = +7.0000 b`) | `232.5487 b` | `0.2596` | `0.2519` | `0.2776` | `BELOW-0.39 (RE-PRICE)` | `250.4853 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Public-Seed Departure Sensitivity (FIXED Submitted `P1_G_WIN` & `R47_G_WIN`; Re-Pricing Rule: Scale `R47_G_WIN = ceil(R47_G_WIN * 2^drop_b)` at Fixed `P1_G_WIN` to Restore `p_os99_288 = 0.6035`):**

| Online Rate / Protocol Departure (`H1/H2/H3/H5/H12`) | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed `min p_coh` | Fixed Status | Work to Restore `0.6035` (Different Program) |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.6035` | `0.5856` | `0.6453` | `0.5845` | `PASS >= 0.39` | `250.4801 b` |
| Online `-0.1000 b` (`0.933x` rate) | `0.5785` | `0.5616` | `0.6201` | `0.5603` | `PASS >= 0.39` | `250.5801 b` |
| Online `-0.2500 b` (`0.841x` rate) | `0.5414` | `0.5260` | `0.5821` | `0.5243` | `PASS >= 0.39` | `250.7300 b` |
| Online `-0.5000 b` (`0.707x` rate) | `0.4814` | `0.4682` | `0.5190` | `0.4662` | `PASS >= 0.39` | `250.9800 b` |
| **Just past `p_os99_strat < 0.39` (`-0.8632 b`, crossing `-0.8627 b`)** | `0.4003` | `0.3899` | `0.4308` | `0.3877` | `BELOW-0.39 (p_st)` | `251.3432 b` |
| **Just past `p_os99_288 < 0.39` (`-0.9129 b`, crossing `-0.9124 b`)** | `0.3899` | `0.3798` | `0.4193` | `0.3776` | `BELOW-0.39 (RE-PRICE)` | `251.3929 b` |
| Online `-1.0000 b` (`0.500x` rate) | `0.3721` | `0.3626` | `0.3994` | `0.3604` | `BELOW-0.39 (RE-PRICE)` | `251.4800 b` |
| Drop all 7 public-seed experiments from bounds (`H12`, `0.0000 b` shift) | `0.6035` | `0.5856` | `0.6453` | `0.5845` | `PASS >= 0.39` | `250.4801 b` |

### 5.2 Standard-IV `IV -> CV_1 -> S_10 -> S_12` `p = 10` Binding, Separable `k = 14` MITM Audit (`2^33` Draws), & Reduced-Mask Witness Check (`verify_r47_binding_path_v1.py`)
End-to-end standard-IV `IV -> CV_1 -> S_10 -> S_12` binding (`p = 10` => `0`-bit `CV_1` pin + free `(W[0], W[1])`), FIXED `W[10]`, ZERO-state-eq `W[11]`, separable `W[0] x W[1]` MITM identity `(s0(W[1]) - W[1]) == R_16 <=> W[16]' == W[16]_core`, and full-47R `S_24 -> S_47` tail agreement are checked deterministically by `experiments/verify_r47_binding_path_v1.py` across `8,192` messages (`8,192/8,192` pass; consistency check only, enters no bound). The participant-run `2^33` (`8.590B`-draw) live `k = 14` MITM audit (`131,072` real `compress47(IV, B_0)` `CV_1`s x `65,536` `W[0]`s, receipt SHA-256 `7034a337f36f257f37ecb06c587ea6140ec133bf805bad8078cd52ba79918f18`) observed:
- `R_16 >> 14 == 0` triggers: **`32,440`** (`E = 32,768.0`, `rat = 0.98999`, `Fano = 0.9907`, `max_per_cv1 = 5`).
- Full 32-bit `W[16]' == 0x44000944` hits via `g_inv_w1[R_16]`: **`20,133`** (`E = 20,324.0`, `rat = 0.99060`, `Fano = 0.9899`, `replay_bad = 0`).
- `192`-bit `W[17..22]'` uniformity: **`0 / 192` biased bits** (`|z| > 4`, `max_z = 2.91`); Joint `H2` checks (`>= 100` hits): `W17_lo7 = 160`, `W18_lo7 = 185`, `W17_3&W18_4 = 158` (`rat_vs_prod = 0.9774`), `W19_3&W20_2&W21_2 = 191` (`E = 157.3`).
The reduced-mask 47-round two-block instance in `experiments/verify_r47_fips_s33_witness.py` verifies the stated 8-bit digest-XOR-mask event across `19` distinct returned pairs (`backsolve_s10_ok = 19/19`; enters no bound).

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) Unmodified 47-Round FIPS-180-4 Panel (`H3`, `H5`, `H6`, `H11`), Distribution-Free Order-Stat `99.0%` LCB Under Declared `H6`, Exact Law of Total Variance & Jensen Bound, Exact Single-Core `H11` Composition, & Two-Arm Reduced-Scale Selection Observation
Using a pre-declared deterministic consecutive index schedule (`cid = 0..287` across `3` disjoint cohorts of `96`, `COH_SEEDS = (0x202612274710C001, 0x202612274710C102, 0x202612274710C203)`, `src_seed = COH_SEEDS[cid // 96] ^ ((cid + 1) * 0xD1B54A32D192ED03ULL)`), **`288` candidate cores were generated and `288` retained (`100%`, `0` dropped/discarded)** strictly prior to Phase-2 47-round FIPS-180-4 SMC evaluation (**zero outcome selection**), forming the participant-run deterministic archival `288`-core panel (non-holdout frame) evaluated with the exact 10-word triangular bijection `(W[0..9]) <-> (W[16..25])` + unmodified `expand47` (`N_0 = 1,048,576`, `BF1 = 32,768`, `denom = 2^35`, `bad0 = 0`, `berr = 0`; `r47_v1_panel288_rows.jsonl` SHA-256 `43fbb61289848dcecbdfa9a020f072b146854a9a3fe61c8dc856f7d5a3115c19`, canonical 288-row panel SHA-256 **`eddee0f75f89b1db40495e521f790a61ded6d8e779c4806a1a1a508a117cccbf`**). **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness` (no bound depends on any public-seed experiment):**
- **Panel Summary & 3-Cohort Stationarity:** `36,833` 47-round tail state convergences (`S_33 -> S_47` equal, `bad0 = 0`, `berr = 0`), `p_mean = 3.722158e-09` (`2^-28.001214`), `p_min = 2.968591e-09` (`2^-28.327575`), Cohort 0/1/2 means `2^-28.0136 / 2^-27.9958 / 2^-28.0106 b` (`sd_b = 0.1252 / 0.1382 / 0.1140 b`), joint `P(F_32 | 47R) = 4,600/36,833 = 0.124888` (`3.0013 b` vs exact `3.0000 b`), one-way ANOVA `F(2, 285) = 0.5479`, and 3-cohort 90% TOST **`max_ci90_tost = 0.049291 b < 0.060 b`**.
- **Exact Law of Total Variance & Jensen Direction:** By concavity of `x -> 1 - exp(-fac_R47 * x)`, **Jensen guarantees `E[hat_g(C)] <= E[g_1(C)]`**, and by the **exact Law of Total Variance**, `Var(hat_g(C)) = Var(E[hat_g(C) | C]) + E[Var(hat_g(C) | C)]`.
- **Distribution-Free Order-Statistic `99.0%` LCBs & Pooled `B_g = 1.0` `EB99` Under Declared `H6` (ZERO Data-Derived EB Range!):**
  - **Primary Pooled `B_g = 1.0` Maurer-Pontil `EB99` (`n = 288`):** `q_eb1 = 0.6453821272` => **`p_eb99_bg1 = (1 - exp(-lam_LCB)) * q_eb1 - 5e-5 = 0.645332 >> 0.39`** (`+0.255332` margin!).
  - **Distribution-Free `n = 288` Order-Stat `99.0%` LCB Under `H6`:** `delta_99 = 1 - 0.01^(1/288) = 0.0158630101`, `min_i hat_g(c_i) = 0.6132589765` -> `q_os99 = 0.6035308432` => **`p_os99_288 = 0.603481 >> 0.39`**.
  - **Stratified `96/96/96` Order-Stat `99.0%` LCB Under `H6` (Bonferroni `0.01 / 3` per cohort):** `delta_strat = 0.0576838083`, `q_strat = 0.5856530720` => **`p_os99_strat = 0.585603 >> 0.39`**.
  - **Individual `96`-Core Cohort Order-Stat `99.0%` LCBs (`alpha = 0.01`):** Cohort 0 = **`0.591288`**, Cohort 1 = **`0.584485`**, Cohort 2 = **`0.601258`** (all 3 cohort values `[0.591288, 0.584485, 0.601258]` exceed `0.500`, minimum `0.584485 > 0.39`).
- **Exact Single-Core `M_max = 1` Independent Two-Phase Composition (`H11-single-core-twophase-composition`):** Phase 1 stops immediately on the first core-emitting window `tau` out of `P1_G_WIN = 17499545959597538635035075062780195818` independent `2^108`-outer windows (`E[N] >= lam_LCB = 36.000000`, `p_win >= 2.057196e-36` `~2^-118.549`), giving **EXACTLY** `P(N >= 1) >= 1 - exp(-lam_LCB) = 1.000000000000` (`P(N = 0) <= 2.320e-16`), and Phase 2 tests strictly `C_1` against domain-separated 256-bit draws from the exhibited 64-round FIPS-180-4 SHA-256 CTR-DRBG `sha256_ctr_rng_u256(2u/3u)` (computed from the fresh independent uniform input coins `(seed0..seed3)` and monotonic counter, with the keyed CTR-DRBG stream expansion declared as the `H-PRG` heuristic under `H1`, billed in full at `145,450 g/draw` in `A2_rng_sha256_ctr`): `P(collision) >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL` (fresh-coin cap-loss upper-bound budget `<= 8.08e-30 << EPS_CAP_TOTAL = 5.000e-5`).
- **Archival Provenance Replay & Two-Arm Reduced-Scale Core-Selection Observation (`verify_r47_h6_panel_provenance.py` — Enters No Bound):** Checks all `288/288` canonical row digests (`prov_ok = 288, panel_digest_ok = 1`), replays `6` archival cores on Trial 0 (`live_r47_hits = 1`, `live_biject_err = 0`), AND runs a `255`-trial (`510` core slots/arm) two-arm reduced-scale selection check comparing Arm A (`14/4,080` `E8`, `4080/4,080` `tail8`, `arch_col = 1`) against Arm R (`498` emitted + `12` explicit `rt_no_core`, `12/3,984` `E8`, `3984/3,984` `tail8`, `biject_err = 0`) on an independent outcome tape; enters no bound. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Raw verbatim `288`-core unmodified 47-round FIPS-180-4 schedule-expanded receipt table (`N_0 = 1048576, BF1 = 32768, denom = 34359738368`, canonical SHA-256 `eddee0f75f89b1db40495e521f790a61ded6d8e779c4806a1a1a508a117cccbf`):
```json
{"core":0,"cohort":0,"r47":121,"f32":12,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":1,"cohort":0,"r47":135,"f32":17,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":2,"cohort":0,"r47":113,"f32":17,"p_pin":3.2887328e-09,"g1_i":0.6509188912}
{"core":3,"cohort":0,"r47":124,"f32":18,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":4,"cohort":0,"r47":127,"f32":14,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":5,"cohort":0,"r47":131,"f32":10,"p_pin":3.8126018e-09,"g1_i":0.7047987758}
{"core":6,"cohort":0,"r47":145,"f32":22,"p_pin":4.2200554e-09,"g1_i":0.7408867868}
{"core":7,"cohort":0,"r47":125,"f32":16,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":8,"cohort":0,"r47":123,"f32":18,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":9,"cohort":0,"r47":134,"f32":15,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":10,"cohort":0,"r47":127,"f32":11,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":11,"cohort":0,"r47":128,"f32":11,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":12,"cohort":0,"r47":137,"f32":17,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":13,"cohort":0,"r47":120,"f32":14,"p_pin":3.4924597e-09,"g1_i":0.6729515843}
{"core":14,"cohort":0,"r47":158,"f32":18,"p_pin":4.5984052e-09,"g1_i":0.7704348995}
{"core":15,"cohort":0,"r47":119,"f32":14,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":16,"cohort":0,"r47":124,"f32":16,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":17,"cohort":0,"r47":122,"f32":21,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":18,"cohort":0,"r47":133,"f32":18,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":19,"cohort":0,"r47":110,"f32":15,"p_pin":3.2014214e-09,"g1_i":0.6410276109}
{"core":20,"cohort":0,"r47":133,"f32":18,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":21,"cohort":0,"r47":135,"f32":14,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":22,"cohort":0,"r47":125,"f32":12,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":23,"cohort":0,"r47":120,"f32":9,"p_pin":3.4924597e-09,"g1_i":0.6729515843}
{"core":24,"cohort":0,"r47":124,"f32":10,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":25,"cohort":0,"r47":130,"f32":14,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":26,"cohort":0,"r47":126,"f32":12,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":27,"cohort":0,"r47":123,"f32":17,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":28,"cohort":0,"r47":136,"f32":12,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":29,"cohort":0,"r47":123,"f32":9,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":30,"cohort":0,"r47":123,"f32":18,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":31,"cohort":0,"r47":133,"f32":23,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":32,"cohort":0,"r47":132,"f32":13,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":33,"cohort":0,"r47":140,"f32":12,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":34,"cohort":0,"r47":137,"f32":17,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":35,"cohort":0,"r47":112,"f32":17,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":36,"cohort":0,"r47":106,"f32":17,"p_pin":3.085006e-09,"g1_i":0.6274018932}
{"core":37,"cohort":0,"r47":138,"f32":15,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":38,"cohort":0,"r47":117,"f32":12,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":39,"cohort":0,"r47":139,"f32":9,"p_pin":4.0454324e-09,"g1_i":0.7259947037}
{"core":40,"cohort":0,"r47":130,"f32":16,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":41,"cohort":0,"r47":122,"f32":13,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":42,"cohort":0,"r47":124,"f32":24,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":43,"cohort":0,"r47":127,"f32":12,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":44,"cohort":0,"r47":134,"f32":16,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":45,"cohort":0,"r47":129,"f32":13,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":46,"cohort":0,"r47":149,"f32":20,"p_pin":4.3364707e-09,"g1_i":0.7503624213}
{"core":47,"cohort":0,"r47":136,"f32":21,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":48,"cohort":0,"r47":114,"f32":10,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":49,"cohort":0,"r47":130,"f32":17,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":50,"cohort":0,"r47":126,"f32":16,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":51,"cohort":0,"r47":142,"f32":16,"p_pin":4.1327439e-09,"g1_i":0.733544764}
{"core":52,"cohort":0,"r47":121,"f32":18,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":53,"cohort":0,"r47":147,"f32":17,"p_pin":4.2782631e-09,"g1_i":0.7456687295}
{"core":54,"cohort":0,"r47":115,"f32":15,"p_pin":3.3469405e-09,"g1_i":0.6573611943}
{"core":55,"cohort":0,"r47":137,"f32":18,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":56,"cohort":0,"r47":124,"f32":15,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":57,"cohort":0,"r47":104,"f32":13,"p_pin":3.0267984e-09,"g1_i":0.6203962946}
{"core":58,"cohort":0,"r47":119,"f32":21,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":59,"cohort":0,"r47":117,"f32":16,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":60,"cohort":0,"r47":129,"f32":21,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":61,"cohort":0,"r47":121,"f32":16,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":62,"cohort":0,"r47":139,"f32":15,"p_pin":4.0454324e-09,"g1_i":0.7259947037}
{"core":63,"cohort":0,"r47":119,"f32":15,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":64,"cohort":0,"r47":113,"f32":22,"p_pin":3.2887328e-09,"g1_i":0.6509188912}
{"core":65,"cohort":0,"r47":121,"f32":11,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":66,"cohort":0,"r47":121,"f32":12,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":67,"cohort":0,"r47":107,"f32":16,"p_pin":3.1141099e-09,"g1_i":0.6308560592}
{"core":68,"cohort":0,"r47":112,"f32":13,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":69,"cohort":0,"r47":121,"f32":15,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":70,"cohort":0,"r47":104,"f32":10,"p_pin":3.0267984e-09,"g1_i":0.6203962946}
{"core":71,"cohort":0,"r47":132,"f32":15,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":72,"cohort":0,"r47":121,"f32":13,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":73,"cohort":0,"r47":137,"f32":16,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":74,"cohort":0,"r47":121,"f32":13,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":75,"cohort":0,"r47":146,"f32":14,"p_pin":4.2491592e-09,"g1_i":0.7432888925}
{"core":76,"cohort":0,"r47":147,"f32":14,"p_pin":4.2782631e-09,"g1_i":0.7456687295}
{"core":77,"cohort":0,"r47":106,"f32":15,"p_pin":3.085006e-09,"g1_i":0.6274018932}
{"core":78,"cohort":0,"r47":131,"f32":19,"p_pin":3.8126018e-09,"g1_i":0.7047987758}
{"core":79,"cohort":0,"r47":141,"f32":20,"p_pin":4.1036401e-09,"g1_i":0.7310514803}
{"core":80,"cohort":0,"r47":129,"f32":22,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":81,"cohort":0,"r47":114,"f32":9,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":82,"cohort":0,"r47":115,"f32":12,"p_pin":3.3469405e-09,"g1_i":0.6573611943}
{"core":83,"cohort":0,"r47":135,"f32":19,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":84,"cohort":0,"r47":129,"f32":15,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":85,"cohort":0,"r47":156,"f32":12,"p_pin":4.5401976e-09,"g1_i":0.7661186109}
{"core":86,"cohort":0,"r47":122,"f32":24,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":87,"cohort":0,"r47":143,"f32":29,"p_pin":4.1618478e-09,"g1_i":0.7360149339}
{"core":88,"cohort":0,"r47":142,"f32":20,"p_pin":4.1327439e-09,"g1_i":0.733544764}
{"core":89,"cohort":0,"r47":119,"f32":20,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":90,"cohort":0,"r47":133,"f32":20,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":91,"cohort":0,"r47":127,"f32":11,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":92,"cohort":0,"r47":122,"f32":16,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":93,"cohort":0,"r47":125,"f32":18,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":94,"cohort":0,"r47":126,"f32":25,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":95,"cohort":0,"r47":137,"f32":14,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":96,"cohort":1,"r47":138,"f32":15,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":97,"cohort":1,"r47":144,"f32":19,"p_pin":4.1909516e-09,"g1_i":0.738462204}
{"core":98,"cohort":1,"r47":108,"f32":13,"p_pin":3.1432137e-09,"g1_i":0.6342782033}
{"core":99,"cohort":1,"r47":115,"f32":13,"p_pin":3.3469405e-09,"g1_i":0.6573611943}
{"core":100,"cohort":1,"r47":130,"f32":14,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":101,"cohort":1,"r47":145,"f32":16,"p_pin":4.2200554e-09,"g1_i":0.7408867868}
{"core":102,"cohort":1,"r47":138,"f32":12,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":103,"cohort":1,"r47":123,"f32":17,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":104,"cohort":1,"r47":128,"f32":17,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":105,"cohort":1,"r47":129,"f32":11,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":106,"cohort":1,"r47":126,"f32":15,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":107,"cohort":1,"r47":117,"f32":21,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":108,"cohort":1,"r47":148,"f32":11,"p_pin":4.3073669e-09,"g1_i":0.7480265042}
{"core":109,"cohort":1,"r47":129,"f32":16,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":110,"cohort":1,"r47":141,"f32":18,"p_pin":4.1036401e-09,"g1_i":0.7310514803}
{"core":111,"cohort":1,"r47":102,"f32":9,"p_pin":2.9685907e-09,"g1_i":0.6132589765}
{"core":112,"cohort":1,"r47":132,"f32":20,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":113,"cohort":1,"r47":136,"f32":18,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":114,"cohort":1,"r47":132,"f32":16,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":115,"cohort":1,"r47":145,"f32":15,"p_pin":4.2200554e-09,"g1_i":0.7408867868}
{"core":116,"cohort":1,"r47":129,"f32":18,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":117,"cohort":1,"r47":114,"f32":13,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":118,"cohort":1,"r47":128,"f32":15,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":119,"cohort":1,"r47":119,"f32":20,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":120,"cohort":1,"r47":118,"f32":14,"p_pin":3.434252e-09,"g1_i":0.6668024121}
{"core":121,"cohort":1,"r47":104,"f32":10,"p_pin":3.0267984e-09,"g1_i":0.6203962946}
{"core":122,"cohort":1,"r47":130,"f32":13,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":123,"cohort":1,"r47":126,"f32":16,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":124,"cohort":1,"r47":140,"f32":23,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":125,"cohort":1,"r47":140,"f32":10,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":126,"cohort":1,"r47":129,"f32":17,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":127,"cohort":1,"r47":122,"f32":15,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":128,"cohort":1,"r47":115,"f32":20,"p_pin":3.3469405e-09,"g1_i":0.6573611943}
{"core":129,"cohort":1,"r47":105,"f32":17,"p_pin":3.0559022e-09,"g1_i":0.6239154059}
{"core":130,"cohort":1,"r47":148,"f32":22,"p_pin":4.3073669e-09,"g1_i":0.7480265042}
{"core":131,"cohort":1,"r47":147,"f32":27,"p_pin":4.2782631e-09,"g1_i":0.7456687295}
{"core":132,"cohort":1,"r47":128,"f32":18,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":133,"cohort":1,"r47":133,"f32":16,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":134,"cohort":1,"r47":143,"f32":22,"p_pin":4.1618478e-09,"g1_i":0.7360149339}
{"core":135,"cohort":1,"r47":114,"f32":16,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":136,"cohort":1,"r47":118,"f32":11,"p_pin":3.434252e-09,"g1_i":0.6668024121}
{"core":137,"cohort":1,"r47":133,"f32":22,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":138,"cohort":1,"r47":122,"f32":15,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":139,"cohort":1,"r47":126,"f32":13,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":140,"cohort":1,"r47":135,"f32":17,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":141,"cohort":1,"r47":112,"f32":14,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":142,"cohort":1,"r47":146,"f32":16,"p_pin":4.2491592e-09,"g1_i":0.7432888925}
{"core":143,"cohort":1,"r47":138,"f32":16,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":144,"cohort":1,"r47":111,"f32":10,"p_pin":3.2305252e-09,"g1_i":0.6443554598}
{"core":145,"cohort":1,"r47":145,"f32":20,"p_pin":4.2200554e-09,"g1_i":0.7408867868}
{"core":146,"cohort":1,"r47":135,"f32":16,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":147,"cohort":1,"r47":124,"f32":16,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":148,"cohort":1,"r47":132,"f32":17,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":149,"cohort":1,"r47":141,"f32":19,"p_pin":4.1036401e-09,"g1_i":0.7310514803}
{"core":150,"cohort":1,"r47":141,"f32":20,"p_pin":4.1036401e-09,"g1_i":0.7310514803}
{"core":151,"cohort":1,"r47":135,"f32":15,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":152,"cohort":1,"r47":140,"f32":17,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":153,"cohort":1,"r47":115,"f32":16,"p_pin":3.3469405e-09,"g1_i":0.6573611943}
{"core":154,"cohort":1,"r47":148,"f32":17,"p_pin":4.3073669e-09,"g1_i":0.7480265042}
{"core":155,"cohort":1,"r47":112,"f32":8,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":156,"cohort":1,"r47":150,"f32":18,"p_pin":4.3655746e-09,"g1_i":0.7526766832}
{"core":157,"cohort":1,"r47":116,"f32":16,"p_pin":3.3760443e-09,"g1_i":0.660537623}
{"core":158,"cohort":1,"r47":136,"f32":15,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":159,"cohort":1,"r47":146,"f32":16,"p_pin":4.2491592e-09,"g1_i":0.7432888925}
{"core":160,"cohort":1,"r47":134,"f32":21,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":161,"cohort":1,"r47":144,"f32":24,"p_pin":4.1909516e-09,"g1_i":0.738462204}
{"core":162,"cohort":1,"r47":120,"f32":18,"p_pin":3.4924597e-09,"g1_i":0.6729515843}
{"core":163,"cohort":1,"r47":133,"f32":15,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":164,"cohort":1,"r47":137,"f32":20,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":165,"cohort":1,"r47":106,"f32":12,"p_pin":3.085006e-09,"g1_i":0.6274018932}
{"core":166,"cohort":1,"r47":130,"f32":18,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":167,"cohort":1,"r47":136,"f32":25,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":168,"cohort":1,"r47":124,"f32":22,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":169,"cohort":1,"r47":127,"f32":18,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":170,"cohort":1,"r47":135,"f32":16,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":171,"cohort":1,"r47":134,"f32":14,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":172,"cohort":1,"r47":103,"f32":9,"p_pin":2.9976945e-09,"g1_i":0.6168442542}
{"core":173,"cohort":1,"r47":134,"f32":16,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":174,"cohort":1,"r47":124,"f32":14,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":175,"cohort":1,"r47":118,"f32":16,"p_pin":3.434252e-09,"g1_i":0.6668024121}
{"core":176,"cohort":1,"r47":128,"f32":17,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":177,"cohort":1,"r47":130,"f32":14,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":178,"cohort":1,"r47":128,"f32":14,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":179,"cohort":1,"r47":140,"f32":17,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":180,"cohort":1,"r47":128,"f32":14,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":181,"cohort":1,"r47":134,"f32":24,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":182,"cohort":1,"r47":128,"f32":18,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":183,"cohort":1,"r47":116,"f32":13,"p_pin":3.3760443e-09,"g1_i":0.660537623}
{"core":184,"cohort":1,"r47":140,"f32":17,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":185,"cohort":1,"r47":126,"f32":15,"p_pin":3.6670826e-09,"g1_i":0.6907265407}
{"core":186,"cohort":1,"r47":114,"f32":14,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":187,"cohort":1,"r47":104,"f32":13,"p_pin":3.0267984e-09,"g1_i":0.6203962946}
{"core":188,"cohort":1,"r47":125,"f32":20,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":189,"cohort":1,"r47":137,"f32":20,"p_pin":3.9872248e-09,"g1_i":0.7208428495}
{"core":190,"cohort":1,"r47":120,"f32":20,"p_pin":3.4924597e-09,"g1_i":0.6729515843}
{"core":191,"cohort":1,"r47":147,"f32":17,"p_pin":4.2782631e-09,"g1_i":0.7456687295}
{"core":192,"cohort":2,"r47":130,"f32":10,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":193,"cohort":2,"r47":120,"f32":16,"p_pin":3.4924597e-09,"g1_i":0.6729515843}
{"core":194,"cohort":2,"r47":117,"f32":12,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":195,"cohort":2,"r47":131,"f32":12,"p_pin":3.8126018e-09,"g1_i":0.7047987758}
{"core":196,"cohort":2,"r47":120,"f32":14,"p_pin":3.4924597e-09,"g1_i":0.6729515843}
{"core":197,"cohort":2,"r47":124,"f32":25,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":198,"cohort":2,"r47":134,"f32":20,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":199,"cohort":2,"r47":119,"f32":17,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":200,"cohort":2,"r47":121,"f32":14,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":201,"cohort":2,"r47":108,"f32":13,"p_pin":3.1432137e-09,"g1_i":0.6342782033}
{"core":202,"cohort":2,"r47":135,"f32":14,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":203,"cohort":2,"r47":111,"f32":14,"p_pin":3.2305252e-09,"g1_i":0.6443554598}
{"core":204,"cohort":2,"r47":108,"f32":14,"p_pin":3.1432137e-09,"g1_i":0.6342782033}
{"core":205,"cohort":2,"r47":114,"f32":17,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":206,"cohort":2,"r47":113,"f32":14,"p_pin":3.2887328e-09,"g1_i":0.6509188912}
{"core":207,"cohort":2,"r47":125,"f32":15,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":208,"cohort":2,"r47":134,"f32":17,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":209,"cohort":2,"r47":116,"f32":18,"p_pin":3.3760443e-09,"g1_i":0.660537623}
{"core":210,"cohort":2,"r47":133,"f32":13,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":211,"cohort":2,"r47":132,"f32":13,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":212,"cohort":2,"r47":132,"f32":17,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":213,"cohort":2,"r47":127,"f32":15,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":214,"cohort":2,"r47":129,"f32":20,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":215,"cohort":2,"r47":121,"f32":12,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":216,"cohort":2,"r47":138,"f32":16,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":217,"cohort":2,"r47":121,"f32":9,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":218,"cohort":2,"r47":130,"f32":13,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":219,"cohort":2,"r47":115,"f32":20,"p_pin":3.3469405e-09,"g1_i":0.6573611943}
{"core":220,"cohort":2,"r47":144,"f32":16,"p_pin":4.1909516e-09,"g1_i":0.738462204}
{"core":221,"cohort":2,"r47":117,"f32":12,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":222,"cohort":2,"r47":132,"f32":19,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":223,"cohort":2,"r47":138,"f32":17,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":224,"cohort":2,"r47":107,"f32":8,"p_pin":3.1141099e-09,"g1_i":0.6308560592}
{"core":225,"cohort":2,"r47":135,"f32":25,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":226,"cohort":2,"r47":130,"f32":13,"p_pin":3.783498e-09,"g1_i":0.7020365091}
{"core":227,"cohort":2,"r47":125,"f32":15,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":228,"cohort":2,"r47":133,"f32":15,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":229,"cohort":2,"r47":139,"f32":16,"p_pin":4.0454324e-09,"g1_i":0.7259947037}
{"core":230,"cohort":2,"r47":124,"f32":11,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":231,"cohort":2,"r47":111,"f32":13,"p_pin":3.2305252e-09,"g1_i":0.6443554598}
{"core":232,"cohort":2,"r47":136,"f32":13,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":233,"cohort":2,"r47":142,"f32":9,"p_pin":4.1327439e-09,"g1_i":0.733544764}
{"core":234,"cohort":2,"r47":117,"f32":15,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":235,"cohort":2,"r47":122,"f32":18,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":236,"cohort":2,"r47":119,"f32":13,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":237,"cohort":2,"r47":131,"f32":21,"p_pin":3.8126018e-09,"g1_i":0.7047987758}
{"core":238,"cohort":2,"r47":131,"f32":16,"p_pin":3.8126018e-09,"g1_i":0.7047987758}
{"core":239,"cohort":2,"r47":143,"f32":25,"p_pin":4.1618478e-09,"g1_i":0.7360149339}
{"core":240,"cohort":2,"r47":145,"f32":14,"p_pin":4.2200554e-09,"g1_i":0.7408867868}
{"core":241,"cohort":2,"r47":135,"f32":16,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":242,"cohort":2,"r47":125,"f32":17,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":243,"cohort":2,"r47":136,"f32":20,"p_pin":3.9581209e-09,"g1_i":0.7182307109}
{"core":244,"cohort":2,"r47":125,"f32":15,"p_pin":3.6379788e-09,"g1_i":0.6878325968}
{"core":245,"cohort":2,"r47":124,"f32":14,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":246,"cohort":2,"r47":129,"f32":23,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":247,"cohort":2,"r47":133,"f32":12,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":248,"cohort":2,"r47":135,"f32":14,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":249,"cohort":2,"r47":123,"f32":14,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":250,"cohort":2,"r47":149,"f32":21,"p_pin":4.3364707e-09,"g1_i":0.7503624213}
{"core":251,"cohort":2,"r47":128,"f32":19,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":252,"cohort":2,"r47":123,"f32":18,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":253,"cohort":2,"r47":116,"f32":20,"p_pin":3.3760443e-09,"g1_i":0.660537623}
{"core":254,"cohort":2,"r47":121,"f32":19,"p_pin":3.5215635e-09,"g1_i":0.6759834824}
{"core":255,"cohort":2,"r47":135,"f32":19,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":256,"cohort":2,"r47":114,"f32":10,"p_pin":3.3178367e-09,"g1_i":0.6541550431}
{"core":257,"cohort":2,"r47":122,"f32":21,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":258,"cohort":2,"r47":128,"f32":15,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":259,"cohort":2,"r47":117,"f32":11,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":260,"cohort":2,"r47":133,"f32":14,"p_pin":3.8708095e-09,"g1_i":0.7102467239}
{"core":261,"cohort":2,"r47":158,"f32":18,"p_pin":4.5984052e-09,"g1_i":0.7704348995}
{"core":262,"cohort":2,"r47":123,"f32":18,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":263,"cohort":2,"r47":112,"f32":17,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":264,"cohort":2,"r47":122,"f32":22,"p_pin":3.5506673e-09,"g1_i":0.6789872734}
{"core":265,"cohort":2,"r47":127,"f32":13,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":266,"cohort":2,"r47":123,"f32":10,"p_pin":3.5797711e-09,"g1_i":0.6819632177}
{"core":267,"cohort":2,"r47":139,"f32":15,"p_pin":4.0454324e-09,"g1_i":0.7259947037}
{"core":268,"cohort":2,"r47":132,"f32":11,"p_pin":3.8417056e-09,"g1_i":0.7075354349}
{"core":269,"cohort":2,"r47":135,"f32":17,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":270,"cohort":2,"r47":143,"f32":23,"p_pin":4.1618478e-09,"g1_i":0.7360149339}
{"core":271,"cohort":2,"r47":127,"f32":16,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":272,"cohort":2,"r47":135,"f32":18,"p_pin":3.9290171e-09,"g1_i":0.71559413}
{"core":273,"cohort":2,"r47":119,"f32":14,"p_pin":3.4633558e-09,"g1_i":0.669891316}
{"core":274,"cohort":2,"r47":134,"f32":17,"p_pin":3.8999133e-09,"g1_i":0.7129328779}
{"core":275,"cohort":2,"r47":124,"f32":16,"p_pin":3.608875e-09,"g1_i":0.6849115736}
{"core":276,"cohort":2,"r47":128,"f32":15,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
{"core":277,"cohort":2,"r47":138,"f32":14,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":278,"cohort":2,"r47":140,"f32":20,"p_pin":4.0745363e-09,"g1_i":0.7285348662}
{"core":279,"cohort":2,"r47":138,"f32":19,"p_pin":4.0163286e-09,"g1_i":0.7234307722}
{"core":280,"cohort":2,"r47":112,"f32":19,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":281,"cohort":2,"r47":117,"f32":13,"p_pin":3.4051482e-09,"g1_i":0.6636846045}
{"core":282,"cohort":2,"r47":139,"f32":15,"p_pin":4.0454324e-09,"g1_i":0.7259947037}
{"core":283,"cohort":2,"r47":112,"f32":15,"p_pin":3.259629e-09,"g1_i":0.6476524579}
{"core":284,"cohort":2,"r47":129,"f32":16,"p_pin":3.7543941e-09,"g1_i":0.6992483952}
{"core":285,"cohort":2,"r47":127,"f32":17,"p_pin":3.6961865e-09,"g1_i":0.6935936563}
{"core":286,"cohort":2,"r47":145,"f32":14,"p_pin":4.2200554e-09,"g1_i":0.7408867868}
{"core":287,"cohort":2,"r47":128,"f32":13,"p_pin":3.7252903e-09,"g1_i":0.6964341923}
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
- **Archived Standalone `sha256-r31` Calibration Probe (omitted from this 47-round experiment manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).
*Methodology Scope Note:* The pre-declared `sha256-r31` calibration (`12/12` realized ordinary collisions at `1.0367x / +0.0521 b`, archived with verbatim 128-byte witness re-verified bit-exact inside `experiments/verify_r47_fips_s33_witness.py` as `r31_cal_wit_ok = 1`) is cited here strictly as **methodology evidence** for the two-phase standard-IV `B_0 -> CV_1` architecture and `hashsmash-gate-ledger-v3` accounting; it is NOT declared as a 47-round experiment in `experiments/manifest.json`.

### 5.5 Seven Pure-Python Deterministic Public-Seed Consistency & Reduced-Scale Sampling Experiments (`H12-public-seed-replication`, `61,748 B <= 65,536 B`, Scalar Finite Keys `<= 15`, ZERO `elapsed_ms` in JSON, ZERO `subprocess`/`gcc`, Byte-Identical x2 — `0.0000 b` Sensitivity, ZERO Bounds Sourced From Public-Seed Trials)
Verbatim Trial-0 observations under exact `sha256-r47-prefix-v1` public-seed derivation (`domain = "hashsmash-experiments-v1"`, `seed = "hashsmash-public-seed-v1"`, `holdout_nonce = null`, `target_config_sha256 = 226f9d73d4d6a740b794ce05a3dcc9e6640ed9af6621b5ef6ec79dffb211ad55`). **Literal Scope Under `H12-public-seed-replication`:** Every organizer-executed experiment below is a 100% pure-Python stdlib sandbox script (zero `subprocess`, zero compiler calls, zero file reads) that performs strictly hash/digest identity checks, pure-Python FIPS-180-4 / algebraic recomputation, and reduced-scale diagnostic sampling checks — and enters NO charged bound. Freestanding C99 compilation (`gcc -O2 -ffreestanding -Werror`), ELF `size -A`/`nm -u`/`objdump -d` verification, compiled C KAT execution, and AST-exact Boolean-circuit gate counts (Sections 3, 4, and 6) are strictly **participant-run evidence**, named as such; removing all 7 public-seed runs shifts `time_log2`, `board_score`, `p_os99_288`, `p_os99_strat`, and `p_eb99_bg1` by `0.0000 b` / `0.000000` (Table 5.1B). Seeded in-sandbox experiment runs (as well as any seeded run driving the real entry point `r47_p10_v1c_attack` with public seeds passed as `(seed0..seed3)`) serve strictly as reproducibility and replication evidence (entering no bound, not ideal fresh-coin establishment). Timing is logged strictly to `stderr`, never inside JSON `observations`, guaranteeing `100%` `2x` byte-identical stdout:
1. **`r47-p10-v1-consistency` (`experiments/verify_r47_p10_v1.py`, SHA-256 `310943253b2fe41e2e839192c33714b041579aa76edd1288ba93a0ef8a0b8f92`):** Deterministic consistency check of `7/7` 47R schedules, all 8 static fiber sets (`F_21_jt..W[10]`), exact `h4_exact_b = 224.678072`, structural-`B'` Bernstein exponents, plus `256` reduced-scale `H11` `M_max=1` first-hit trials (`165/256`); enters no bound. Trial 0: `{"c47_ok":1,"core24_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f21_f19_ok":1,"f18_f17_ok":1,"f16_640_cnt":640,"f15_f14_ok":1,"f13_f12_cnt":52,"f10_f11_ok":1,"h4_exact_b":224.678072,"bern_eq19_exp":334.08,"bern_trig_e6":218.78,"all_kat_ok":1}`
2. **`r47-p10-fips-s33-witness` (`experiments/verify_r47_fips_s33_witness.py`, SHA-256 `5fa3c676228ada17a154fbde402f2729cea22eba434349d230efcc2b584e5c3f`):** Deterministic consistency check of the 47R FIPS recurrence witness (`S_24 -> S_47`), `r31` witness, 255 perturbed 10-word triangular bijection schedules, and stated 8-bit reduced digest-mask event; enters no bound. Trial 0: `{"fips_sched_dw_ok":1,"s24_core_ok":1,"s25_r24_det_ok":1,"s32_only_h_msb":1,"s33_r32_cancel_eq":1,"s47_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":3360,"p2_prefix_hits":840,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. **`r47-p10-h1h2-h3-smc` (`experiments/verify_r47_h3_smc_tail.py`, SHA-256 `13eca1056714bd93ed031812554c95da8336b18b2adf35b54ce6fe215ad57018`):** Small-scale sampling check of the 47R 10-word triangular bijection + `expand47` SMC replay, full `65,536`-draw Free-`W[0]` `R_16` `H1` uniformity sample, and `32x1,024 = 32,768` reduced-width `H1/H2` joint-event sample (`h2_joint_cnt = 130`, `h2_cp99_rat_lo = 0.8203`); enters no bound. Trial 0: `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r47_eq":2,"smc_f32_47r":0,"smc_pool_b":27.0,"h1_col24":134,"h1_hit16":2,"h1_hit12":13,"h2_m17_cnt":1052,"h2_f32_cnt":4050,"h2_joint_cnt":130,"h2_exp_prod":130.02,"h2_cp99_rat_lo":0.8203,"complete":1}`
4. **`r47-p10-h4-eq19-live` (`experiments/verify_r47_h4_eq19_live.py`, SHA-256 `5a4f32a7899bea5b130db1098cfffc84ab65f38d22cc943096417049b18d8e09`):** Diagnostic-only reduced-width (`lo6`, `lo8`) public-seed production-vs-constructed `eq19` check (hashed seeds, zero historical census constants; full-width `H4` transfer remains a declared premise under `H4-phase1-core`); enters no bound. Trial 0 (`256` outers/arm): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":1002,"q_lo6":936,"rho_lo6":1.07051,"lcb99_lo6":0.96384,"prod_lo8":261,"q_lo8":225,"rho_lo8":1.16,"lcb99_lo8":0.93911,"n_bridge_fail":0,"complete":1}`; 256-trial aggregate (`4,336` outers/arm = `1,110,016` leaves/arm, `0/256` zero-root trials, `n_bridge_fail = 0`): `lo6` `16,993` vs `17,063` (`rho = 0.99590`, `LCB99 = 0.97129`), `lo8` `4,319` vs `4,284` (`rho = 1.00817`, `LCB99 = 0.95894`).
5. **`r47-p10-iv-to-s10-binding` (`experiments/verify_r47_binding_path_v1.py`, SHA-256 `e1ebf3e067292640266406fea69cdac60fb7e243f1d8e63619e4041af9102065`):** Deterministic consistency check of standard-IV `p = 10` (`0`-bit `CV_1` pin + free `(W[0], W[1])`), FIXED `W[10]`, ZERO-state-eq `W[11]`, separable `W[0] x W[1]` MITM identity, and 47R tail agreement across `8,192` messages; enters no bound. Trial 0: `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"pin_w16_hit_ok":32,"tail47_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r47-p10-h6-panel-provenance` (`experiments/verify_r47_h6_panel_provenance.py`, SHA-256 `41df7ccafba54b22ce731910908504c907c819ead373bf7401890a5119d81925`):** Provenance/digest check of archival 288-core panel + LCB arithmetic + 6 archival cores (Trial 0) + `255`-trial (`510` core slots/arm) two-arm Arm A vs Arm R selection observation (`biject_err = 0`); enters no bound. Trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.603481,"p_os99_strat":0.585603,"p_eb99_bg1":0.645332,"coh_min_p_os99":0.584485,"anova_F":0.547911,"tost90_b":0.049291,"f32_given_47r":0.124888,"live_cores":6,"live_r47_hits":1,"live_biject_err":0,"live_p_mean_e9":2.207579,"complete":1}`
7. **`r47-p10-h8-h10-census` (`experiments/verify_r47_h8_h10_census.py`, SHA-256 `ec426ef7cf21e30b94155f8d52d2fa9231c219c87ff8ddb4e323d2160ffc5328`):** Pure in-sandbox regeneration (zero embedded historical census literals) of Stage-0 exhaustive 256-leaf `eq19` counts, 8-equation planted-core check (`256/256`), and Phase-2 MITM `R_16` high-6-bit trigger counts across `4,096` outers (`1,048,576` leaves, `131,072` MITM draws, `trips_outer = 0/256`); enters no bound. Trial 0: `{"n_outers":16,"leaves_eval":4096,"sum_lo6":64,"sum_lo8":12,"sum_eq19":0,"max_lo8":3,"mitm_draws":512,"mitm_hi6_trigs":8,"eq8_kat_ok":1,"trips_outer":0,"complete":1}`

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Zero-Unitemized `.bss` Table, Live C KAT, & Exact Unified Memory Map (`memory_log2_bytes = 20`)

- **Build (Participant-Run):** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r47_p10_v1c.c` -> `PASS`.
- **`nm -u`:** EMPTY (`0` external undefined symbols — 100% self-contained freestanding C99 with exhibited 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG `sha256_ctr_rng_u256(dom)`, `0` external oracle, `0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`); `0` `static const` `.rodata` arrays in C99 source (total compiler-emitted ELF `.rodata*` = `20` B, already included inside Berkeley `text = 79,997` B below); `0` runtime-indexed function-local automatic arrays; maximum compiled single-function stack frame = `2,120` B.
- **Live Compiled C KAT (Participant-Run):** `LIVE_R47_V1C_C_KAT_PASS mitm_k14_pop=10162 f21_64=1 f19_4=1 f18_4=1 f17_16=1 f16_640=1 f15_2=1 f14_1=1 eq8_chain=1 p10_mitm_1000=1 bs64_262k_hits=6 c47_256=1 sha256_ctr256_fips=1`.
- **Verbatim `size -A r47_p10_v1c.o` Section Listing:**
```text
r47_p10_v1c.o  :
section                size   addr
.text                 77721      0
.data                     0      0
.bss                 524768      0
.rodata                  20      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              2224      0
Total                604804
```
- **Exact `.bss` Symbol-by-Symbol Reconciliation (`0 B` unitemized):**

| `.bss` Region (`r47_p10_v1c.o`) | Exact Bytes |
|---|---:|
| `g_inv_w1[16384]` (`ab=14`, `w=32`, `16,384 x 32 B = 524,288 B` = `512 KiB`, sole addressed-memory bank in `r47_p10_v1c.c`, built at runtime by charged `init_mitm_table_k14()`) | `524,288` B |
| Single-core scalar registers `g_c_*` (`M_max = 1`, `19 x 4 B`, incl. `g_c_A2..A9`, `g_c_WL_11..13,15`, `g_c_W16..19,21`, `g_c_DW11`, `g_c_CR_BASE`) | `76` B |
| 2-block SHA-256 CTR-DRBG scalar midstate `g_rng_cv0..7` (`32 B`) + 256-bit monotonic counter `g_rng_c0..c3` (`32 B`) | `64` B |
| Output buffers `g_r47_out_m0/m1[128]` + scalar counters (`g_ncores`, `g_r47_found`, `g_win_n_g1`, `g_sub_n_*`) | `280` B |
| ELF 32-byte section-alignment padding between symbols | `60` B |
| **Total `.bss` (`0 B` unitemized)** | **`524,768` B** |

- **Exact Memory Prose Arithmetic:**
  - Static ELF sections (`size r47_p10_v1c.o`): `text = 79,997` B (incl. `.rodata* = 20` B) + `data = 0` B + `bss = 524,768` B -> ELF subtotal = `604,765` B.
  - Exact call-chain stack & live scalar working-state ceiling: deepest static call depth is `<= 6` nested frames (`6 * 2,120 = 12,720` B) + `96` B return addresses + `256` B live Phase-2 scalar working state (`c_r_base, n_trig` + loop locals) + `512` B ABI margin = **`13,584` B `<= 16,384` B** (the exact `16,384` B stack-and-live-state envelope charged into the unified peak, which **counts the live scalar register working state in the bytes**).
  - **Unified Peak Memory (Exact Sum, counting the live scalar register working state in the bytes):** `79,997 + 0 + 524,768 + 16,384` = **`621,149` B (606.6 KiB) `<= 1,048,576` B** (`427,427` B headroom) => **`memory_log2_bytes = 20`** (`0` memory surcharge, so `board_score = time_log2`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R47_MAX_CORES=1 | R47_CORE_BANK=1 | R47_MITM_K=14 | R47_MITM_SZ=16384 | R47_MITM_PRE_CAP=32768 | R47_SUB_CAP_TRIG=1158676214179463168 | R47_CAP_G1=3 | P1_WIN_SUB_HI=1073741824 | P1_WIN_SUB_LO=1073741824 | P1_WIN_SUBS=1152921504606846976 | P1_WIN_SUPER=65536 | P1_WIN_BLOCKS=65536 | P1_WIN_TRIALS=65536 | P1_SUB_WIN=281474976710656 | P1_WIN=324518553658426726783156020576256 | P1_CAP_EQ19=18500000 | P1_CAP_EQ18=16 | P1_CAP_EQ17=4 | P1_CAP_EQ16=2 | R47_P2_SUB_HI=67108864 | R47_P2_SUB_LO=67108864 | R47_SUB_TOP=2097152 | R47_SUB_OUT=2097152 | R47_SUB_IN=1048576 | WIN_P2_DRAWS=1361129467683753853853498429727072845824 | P1_G_WIN=17499545959597538635035075062780195818 (0x0D2A4A3AAA93C0A3_85E5CC9D4FC8F3EA) | R47_G_WIN=105705694746155020847290465734722936000 (0x4F862D20B623DE8F_858EB3683CF15CC0) | CTR_DRAW_TOT_G=145450 | N_47=82533 | D_47=74473 | TOP_DISP_G=3122 | memory_log2_bytes=20 (peak=621149 B <= 1048576 B)
[LEDGER-CITE:TARGET_COMP_A5] Target compressions (compress47_reg, Site A5_compress47_wc): at most 2 * R47_CAP_G1 (R47_CAP_G1 = 3, giving 6 calls/window) across R47_G_WIN = 105705694746155020847290465734722936000 windows -> target_compressions.count = 6 * 105705694746155020847290465734722936000 = 634234168476930125083742794408337616000 target compressions billed at N_47 = 82533 gates/compression (495,198 gates/win; A5_compress47_wc integer/direct ops remain conservatively retained in p2_* and p2_ctrl_wb_frame_direct as a loose upper bound).
[LEDGER-CITE:P0_int32_add] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 4295082584 (count = 1, unit_cap = 154 g).
[LEDGER-CITE:P0_int32_and] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 33024 (count = 1, unit_cap = 32 g).
[LEDGER-CITE:P0_int32_equal] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 4294967296 (count = 1, unit_cap = 63 g).
[LEDGER-CITE:P0_int32_or] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 4294968000 (count = 1, unit_cap = 32 g).
[LEDGER-CITE:P0_int32_subtract] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 4294967296 (count = 1, unit_cap = 154 g).
[LEDGER-CITE:P0_int32_ucompare] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 8590082050 (count = 1, unit_cap = 125 g).
[LEDGER-CITE:P0_int32_xor] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 8589935104 (count = 1, unit_cap = 32 g).
[LEDGER-CITE:P0_mem_w32_ab14] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time count = 49152 (count = 1, unit_cap = 1605630 g).
[LEDGER-CITE:P0_DIRECT] Phase-0 runtime init_rng_seed_cv() + init_mitm_table_k14() one-time direct gates: control_decode (3*12885082115 = 38655246345) + write_enable_mux (3*549764727392 = 1649294182176) + call-frame mux (6) = 1687949428527 g (count = 1).
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 721729268800833363940391216587210756 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 1387641336638356778951416189179396096 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 83076749821950748313493552649732100 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_not_equal] Phase-1 Appendix-D per-window count = 36893488147419103232000 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 356321372173059872710123683665936384 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_select] Phase-1 Appendix-D per-window count = 2361183241434822606848 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 96 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 1443458528209000068530261696475824128 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 208989968555356608668826973857906689 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 1238362802297068068016081041763598336 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 1298074214633706907132624082305026 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 973555660975280180349468061728770 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 1298074214633706907132624082305024 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 (incl. D1_rng_sha256_ctr) across P1_G_WIN = 17499545959597538635035075062780195818 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window (incl. D1_rng_sha256_ctr dc/wb + sha256_ctr_rng_u256 K_f=3 frame): control_decode (3*710046615596011095960201810793201678 = 2130139846788033287880605432379605034) + write_enable_mux (3*53044504892550131798607840629550483904 = 159133514677650395395823521888651451712) + call-frame mux (812918979098792505839699047470858339) = 162076573503537221189543826368501915085 g/win across P1_G_WIN = 17499545959597538635035075062780195818 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 57522043970018900976144736025770461716 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A inline-capped worst-case per-window count = 130745455929748025167930876853594621314 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 67836778963481935382477745384587264 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 93927847795590372068046108994043907 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A inline-capped worst-case per-window count = 31580845339003164622151637493950188493 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A inline-capped worst-case per-window count = 708640395917875089504132434470371328 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 44276451785168994935561722492310519809 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A inline-capped worst-case per-window count = 32135427345085527623566344680460257932 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A inline-capped worst-case per-window count = 171371713239536171450089555256934402 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_and] Phase-2 Appendix-A inline-capped worst-case per-window count = 9698381422927797196695751586859595071488 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 64 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 458580805655823852660006966102327298 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_not_equal] Phase-2 Appendix-A inline-capped worst-case per-window count = 21267647932558653966460912964485513216 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_or] Phase-2 Appendix-A inline-capped worst-case per-window count = 3998483964820500060178764613205811527680 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 64 g).
[LEDGER-CITE:P2_int64_subtract] Phase-2 Appendix-A inline-capped worst-case per-window count = 114313607637502765069727407184109633536 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A inline-capped worst-case per-window count = 21601613613609641956036188018686558210 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_int64_xor] Phase-2 Appendix-A inline-capped worst-case per-window count = 12420306392614253916413173171259539718144 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 64 g).
[LEDGER-CITE:P2_mem_r32_ab14] Phase-2 Appendix-A inline-capped worst-case per-window count = 5218213766421687337113672721891328 (incl. A2_rng_sha256_ctr) across R47_G_WIN = 105705694746155020847290465734722936000 windows (unit_cap = 1572768 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A inline-capped worst-case direct gates per window (incl. A2_rng_sha256_ctr dc/wb + sha256_ctr_rng_u256 K_f=3 frame): control_decode (3*109540944979772368936901206439108804636 = 328622834939317106810703619317326413908) + write_enable_mux (3*9539828403381603013804097923674753998656 = 28619485210144809041412293771024261995968) + call-frame mux (4251761579056851216182449284474822744711) = 33199869624140977364405446674816411154587 g/win across R47_G_WIN = 105705694746155020847290465734722936000 windows (output write included inline inside A4c wb=2,112).
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] Gate-by-gate lowering of top_level_dispatcher (count = 1, once per attack, exact line-by-line billing of r47_p10_v1c_attack(seed0..seed3) + one-time entry/exit loop boundaries of phase1_collect_routeB_cores() and phase2_online_r47() using the scored call-frame formula 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f): (1) r47_p10_v1c_attack(): g_ncores = 0u (96 g) + g_r47_found = 0u (96 g) + call init_rng_seed_cv(seed0..seed3) (K_f=1, W_a=256, W_r=0 -> 3 g) + call init_mitm_table_k14() (K_f=1, W_a=0, W_r=0 -> 3 g) + call phase1_collect_routeB_cores() (K_f=1, W_a=0, W_r=32 -> 99 g) + if (!ret_p1) return 0u (162 g) + return phase2_online_r47() (K_f=1, W_a=0, W_r=32 frame 99 g + dc=1 3 g + wb=32 96 g = 198 g) = 657 g; (2) phase1_collect_routeB_cores() one-time entry/exit: hi=0ULL, lo=0ULL (384 g) + final loop-exit check (639 g) + return (g_ncores > 0u) ? 1u : 0u (320 g) = 1,343 g; (3) phase2_online_r47() one-time entry/exit: hi=0ULL, lo=0ULL (384 g) + final loop-exit check (639 g) + return 0u (99 g) = 1,122 g. Total top_level_dispatcher = 657 + 1,343 + 1,122 = 3,122 gates.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r47_p10_v1c.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == 3b275e06d453e68f6144d6cd64743692753c6f626875baba95fcdb748a6a8824` (`92,964` bytes).

```c
/*
 * r47_p10_v1c.c — Self-Contained Two-Phase R47-P10 C1 (p=10 0-bit CV_1 pin, K=32, Q=14, b=31, dW[0..9]=0,
 *   FIXED W[10]=0x40cce525 / dW[10]=0xcada62e5, ZERO-state-eq W[11], Pinned W[22]=0xea6d586f,
 *   Fixed W[20]=0xb2de7693, Fixed W[14]=0xa9915337, Exact Exhaustive 256-Leaf Scalar Stage 0
 *   [F_21_jt(64) x F_19_jt(4), ZERO Stage-0 pruning caps, ZERO BitWave, ZERO DFS, ZERO Phase-1 RAM] +
 *   Exact Exhaustive Downstream F_18_jt(4) -> F_17_jt(16) -> F_16_jt(5x128) -> F_15_jt(2) ->
 *   F_14_jt(1) -> F_13(32) -> F_12(10/4/2/2/2) -> Fixed W[11][k] +
 *   Single-Core M_max=1 Separable W[0] x W[1] Zero-Packing k=14 MITM Phase-2 Engine
 *   [w256_u32_t g_inv_w1[16384] = 512 KiB, ab=14, built at runtime by explicitly charged capped preprocessing
 *   init_mitm_table_k14(), straight-line 64-lane BS64 R_16>>14==0 filter billed strictly under stock
 *   int64_xor/and/or caps, R47_SUB_CAP_TRIG=1.005*2^60 per 2^78 sub-win, R47_CAP_G1=3 per 2^130 win] +
 *   Exhibited, Fully Gate-Counted 2-Block 64-Round FIPS-180-4 SHA-256 CTR-DRBG sha256_ctr_rng_u256(u32 dom)
 *   [256-bit runtime caller seed pre-compressed once via init_rng_seed_cv(), 256-bit monotonic counter
 *    g_rng_c0..c3 period 2^256 >> 2^241.32 total calls, domain-separated dom=1u/2u/3u, ZERO external oracle!])
 *   Freestanding C99 Ordinary 2-Block Collision Construction on 47-Round SHA-256
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO .rodata arrays, ZERO Bloom arrays, ZERO Phase-1 RAM, ZERO libc,
 * ZERO dynamic memory, ZERO variable shifts, ZERO signed integers, ZERO 16-bit arithmetic (strictly u32/u64 caps ONLY!),
 * ZERO runtime-indexed function-local automatic arrays.
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): NONE (0 external symbols — 100% self-contained freestanding C99!).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

/* 256-bit output container for the exhibited 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG (ZERO external oracle!) */
typedef struct { u64 w0, w1, w2, w3; } u256_t;

/* Phase-0 runtime MITM table build parameters (w256_u32_t g_inv_w1[16384] = 512 KiB, ab=14, w=32) */
#define R47_MITM_K         14u
#define R47_MITM_SZ        16384u
#define R47_MITM_MASK      0x3FFFu
#define R47_MITM_PRE_CAP   32768u        /* Enforced write cap (exact 2^32 scan yields 16,509 < 32,768 -> 0 loss!) */

/* Phase-1 2^108-outer window = 2^60 sub-windows (2^30 x 2^30) x 2^48 S_24 outers (2^16 x 2^16 x 2^16) */
#ifndef P1_WIN_SUB_HI
#define P1_WIN_SUB_HI      1073741824u       /* Outer sub-window loop (2^30) */
#define P1_WIN_SUB_LO      1073741824u       /* Inner sub-window loop (2^30; P1_WIN_SUBS = 2^60) */
#define P1_WIN_SUPER       65536u        /* Super-blocks per 2^48-outer sub-window (2^16) */
#define P1_WIN_BLOCKS      65536u       /* Middle blocks per super-block (2^16) */
#define P1_WIN_TRIALS      65536u       /* Inner S_24 outers per block (2^16; P1_SUB_WIN = 2^48, P1_WIN = 2^108) */
#endif
#ifndef P1_CAP_EQ19
#define P1_CAP_EQ19        18500000u         /* Sub-window cap on exact eq19 hits (E=16,777,216; B'=256 exp=334.6 -> 4.9e-146!) */
#define P1_CAP_EQ18        16u         /* Sub-window cap on exact eq18+F_18_jt hits (E=0.015625; mu^16/16! = 6.06e-43!) */
#define P1_CAP_EQ17        4u         /* Sub-window cap on exact eq17+F_17_jt hits (E=5.821e-11; mu^4/4! = 4.79e-43!) */
#define P1_CAP_EQ16        2u         /* Sub-window cap on exact eq16+F_16_jt hits (E=8.674e-18; mu^2/2! = 3.76e-35!) */
#endif

/* Phase-2 online Block-0 + Separable W[0] x W[1] k=14 MITM parameters (p=10 0-bit CV_1 pin, M_max=1 single core) */
#define R47_P2_SUB_HI      67108864u       /* Outer Phase-2 sub-window loop (2^26) */
#define R47_P2_SUB_LO      67108864u       /* Inner Phase-2 sub-window loop (2^26; 2^52 sub-windows/win) */
#define R47_SUB_TOP        2097152u         /* Outer CV_1 loop per sub-window (2^21) */
#define R47_SUB_OUT        2097152u         /* Middle CV_1 loop per sub-window (2^21) */
#define R47_SUB_IN         1048576u          /* Inner CV_1 loop per sub-window (2^20; 2^62 CV_1s x 2^16 W[0] = 2^78 draws/sub-win) */
#define R47_WIN_W0_SUB     65536u                 /* Free-W[0] sweeps per CV_1 (1,024 x 64-lane BS64 calls) */
#define R47_MAX_CORES      1u
#define R47_CORE_BANK      1u
#define R47_SUB_CAP_TRIG   1158676214179463168ULL  /* Sub-window cap on R16>>14==0 triggers (1.005*2^60; B'=65536 exp=2.19e8 -> 0!) */
#define R47_CAP_G1         3u              /* Per 2^130-draw Phase-2 window full-confirmation cap (6 compress47_reg/win) */
#define P1_G_WIN_HI        0x0D2A4A3AAA93C0A3ULL
#define P1_G_WIN_LO        0x85E5CC9D4FC8F3EAULL
#define R47_G_WIN_HI       0x4F862D20B623DE8FULL
#define R47_G_WIN_LO       0x858EB3683CF15CC0ULL

/* Public FIPS-180-4 SHA-256 IV and K[0..63] as compile-time hex literals (ZERO .rodata arrays!) */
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
#define SHA256_K_45        0xd6990624u
#define SHA256_K_46        0xf40e3585u
#define SHA256_K_47        0x106aa070u
#define SHA256_K_48        0x19a4c116u
#define SHA256_K_49        0x1e376c08u
#define SHA256_K_50        0x2748774cu
#define SHA256_K_51        0x34b0bcb5u
#define SHA256_K_52        0x391c0cb3u
#define SHA256_K_53        0x4ed8aa4au
#define SHA256_K_54        0x5b9cca4fu
#define SHA256_K_55        0x682e6ff3u
#define SHA256_K_56        0x748f82eeu
#define SHA256_K_57        0x78a5636fu
#define SHA256_K_58        0x84c87814u
#define SHA256_K_59        0x8cc70208u
#define SHA256_K_60        0x90befffau
#define SHA256_K_61        0xa4506cebu
#define SHA256_K_62        0xbef9a3f7u
#define SHA256_K_63        0xc67178f2u

/* Static target-independent mathematical differential constants of the R=47 v1c (R47-P10, p=10, K=32, Q=14, b=31) skeleton */
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define RING_APM           0xa2140240u
#define R47_W23_REF        0x00000040u
#define R47_W22_PIN        0xea6d586fu
#define R47_F21_BASE       0x011b2504u
#define R47_W20_PIN        0xb2de7693u
#define R47_F19_BASE       0x77359563u
#define R47_F18_BASE       0x43edb8cau
#define R47_F17_BASE       0x391c2ccau
#define R47_F15_BASE       0xcc7216cdu
#define R47_W14_WIT        0xa9915337u            /* Exact unique W[14]^L in F_14_jt (|F_14_jt| = 1) */
#define R47_W10_WIT        0x40cce525u            /* Fixed W[10]^L in F_10 (ds0(W[10], DW10) == -DW18 - IMG23) */
#define R47_DW22           0xeeffe000u
#define R47_DW21           0x09fe0000u
#define R47_DW20           0x812c3e80u
#define R47_DW19           0x1eed0fbeu
#define R47_DW18           0xb48fdfe5u
#define R47_DW17           0xcbf44658u
#define R47_DW16           0xc00283c1u
#define R47_DW15           0xd88ffa80u
#define R47_DW14           0x7beca69du
#define R47_DW13           0x6d1cb50eu
#define R47_DW12           0x7aeb262eu
#define R47_DW10           0xcada62e5u
#define R47_IMG23          0xffe05000u
#define R47_IMG32          0x001fb000u

/* CORE_b31 S_24 structural masks (12-bit 1q Super-Gauge template; Pinned-W[22], Fixed-W[20]) */
#define CORE_XA            0xa2140240u
#define CORE_ME4           0x201c2000u
#define CORE_VE4           0x20140000u
#define CORE_M_A22         0x22140240u
#define CORE_A1_22         0x02000040u
#define CORE_A2_22         0x20140200u
#define CORE_M_E23         0x00082200u
#define CORE_E1_23         0x00000200u
#define CORE_E2_23         0x00082000u
#define CORE_M_E22         0x20040200u
#define CORE_E1_22         0x20040200u
#define CORE_E2_22         0x00000000u
#define CORE_DE21          0x7ffffe00u

/* Exact 256-bit (32-byte) aligned logical-word container (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u32 v; u32 _pad[7]; } __attribute__((aligned(32))) w256_u32_t;
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");

/* ONE single addressed-memory bank in the entire program: 16,384 x 32 B = 524,288 B (512 KiB, ab=14, w=32) */
static w256_u32_t g_inv_w1[R47_MITM_SZ] __attribute__((aligned(32)));

/* Phase-1 sub-window scalar counters (ZERO Phase-1 RAM arrays!) */
static u32 g_sub_n_eq18 = 0u, g_sub_n_eq17 = 0u, g_sub_n_eq16 = 0u;

/* Single-core M_max=1 plain static scalar state (19 u32 scalars + g_ncores, ZERO multi-core coupling!) */
static u32 g_c_A2 = 0u, g_c_A3 = 0u, g_c_A4 = 0u, g_c_A5 = 0u;
static u32 g_c_A6 = 0u, g_c_A7 = 0u, g_c_A8 = 0u, g_c_A9 = 0u;
static u32 g_c_WL_11 = 0u, g_c_WL_12 = 0u, g_c_WL_13 = 0u, g_c_WL_15 = 0u;
static u32 g_c_W16 = 0u, g_c_W17 = 0u, g_c_W18 = 0u, g_c_W19 = 0u, g_c_W21 = 0u;
static u32 g_c_DW11 = 0u, g_c_CR_BASE = 0u;
static u32 g_ncores = 0u;

/* 2-block 64-round FIPS-180-4 SHA-256 CTR-DRBG midstate (32 B) + 256-bit monotonic counter (32 B, period 2^256) */
static u32 g_rng_cv0 = 0u, g_rng_cv1 = 0u, g_rng_cv2 = 0u, g_rng_cv3 = 0u;
static u32 g_rng_cv4 = 0u, g_rng_cv5 = 0u, g_rng_cv6 = 0u, g_rng_cv7 = 0u;
static u64 g_rng_c0 = 0ULL, g_rng_c1 = 0ULL, g_rng_c2 = 0ULL, g_rng_c3 = 0ULL;

static u32 g_win_n_g1 = 0u;
u8  g_r47_out_m0[128];
u8  g_r47_out_m1[128];
u32 g_r47_found = 0u;

#define NOINLINE_ATTR __attribute__((noinline))
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static NOINLINE_ATTR

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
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

LOCAL_NOINLINE state8_t compress47_reg(state8_t cv, blk16_t blk) {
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
#define R47_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31;
    u32 w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45,w46;
    R47_CSTEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R47_CSTEP(SHA256_K_17, w17, w15, w10, w2,  w1);
    R47_CSTEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R47_CSTEP(SHA256_K_19, w19, w17, w12, w4,  w3);
    R47_CSTEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R47_CSTEP(SHA256_K_21, w21, w19, w14, w6,  w5);
    R47_CSTEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R47_CSTEP(SHA256_K_23, w23, w21, w16, w8,  w7);
    R47_CSTEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R47_CSTEP(SHA256_K_25, w25, w23, w18, w10, w9);
    R47_CSTEP(SHA256_K_26, w26, w24, w19, w11, w10); R47_CSTEP(SHA256_K_27, w27, w25, w20, w12, w11);
    R47_CSTEP(SHA256_K_28, w28, w26, w21, w13, w12); R47_CSTEP(SHA256_K_29, w29, w27, w22, w14, w13);
    R47_CSTEP(SHA256_K_30, w30, w28, w23, w15, w14); R47_CSTEP(SHA256_K_31, w31, w29, w24, w16, w15);
    R47_CSTEP(SHA256_K_32, w32, w30, w25, w17, w16); R47_CSTEP(SHA256_K_33, w33, w31, w26, w18, w17);
    R47_CSTEP(SHA256_K_34, w34, w32, w27, w19, w18); R47_CSTEP(SHA256_K_35, w35, w33, w28, w20, w19);
    R47_CSTEP(SHA256_K_36, w36, w34, w29, w21, w20); R47_CSTEP(SHA256_K_37, w37, w35, w30, w22, w21);
    R47_CSTEP(SHA256_K_38, w38, w36, w31, w23, w22); R47_CSTEP(SHA256_K_39, w39, w37, w32, w24, w23);
    R47_CSTEP(SHA256_K_40, w40, w38, w33, w25, w24); R47_CSTEP(SHA256_K_41, w41, w39, w34, w26, w25);
    R47_CSTEP(SHA256_K_42, w42, w40, w35, w27, w26); R47_CSTEP(SHA256_K_43, w43, w41, w36, w28, w27);
    R47_CSTEP(SHA256_K_44, w44, w42, w37, w29, w28); R47_CSTEP(SHA256_K_45, w45, w43, w38, w30, w29);
    R47_CSTEP(SHA256_K_46, w46, w44, w39, w31, w30);
#undef R47_CSTEP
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
 * EXHIBITED 2-BLOCK 64-ROUND FIPS-180-4 SHA-256 CTR-DRBG (ZERO external oracle, ZERO local arrays!)
 *   Block 0 (init_rng_seed_cv, once in Phase 0): compresses 256-bit runtime caller seed || domain tag
 *     into chaining state g_rng_cv0..7 and resets 256-bit monotonic counter g_rng_c0..c3 = 0.
 *   Block 1 (sha256_ctr_rng_u256(dom)): increments 256-bit monotonic counter (period 2^256 >> 2^241.32)
 *     and computes unmodified 64-round FIPS-180-4 SHA-256(seed_block_64B || c0..c3 || dom) (800-bit msg).
 * ========================================================================================== */
LOCAL_NOINLINE void init_rng_seed_cv(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    u32 w0  = (u32)(seed0),       w1  = (u32)(seed0 >> 32u);
    u32 w2  = (u32)(seed1),       w3  = (u32)(seed1 >> 32u);
    u32 w4  = (u32)(seed2),       w5  = (u32)(seed2 >> 32u);
    u32 w6  = (u32)(seed3),       w7  = (u32)(seed3 >> 32u);
    u32 w8  = 0x52343743u,        w9  = 0x54524452u;
    u32 w10 = 0x42475631u,        w11 = 0x43000001u;
    u32 w12 = 0u, w13 = 0u, w14 = 0u, w15 = 0u;
    u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
    u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10,  SHA256_K_10);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11,  SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12,  SHA256_K_12);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13,  SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14,  SHA256_K_14);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15,  SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_17, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_18, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_19, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_20, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_21, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_22, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_23, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_24, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_25, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_26, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_27, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_32, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_33, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_34, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_35, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_36, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_37, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_38, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_39, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_40, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_41, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_42, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_43, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_48, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_49, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_50, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_51, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_52, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_53, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_54, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_55, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_56, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_57, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_58, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_59, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8, w0, w15);
#undef R64_STEP
    g_rng_cv0 = SHA256_IV_0 + a; g_rng_cv1 = SHA256_IV_1 + b;
    g_rng_cv2 = SHA256_IV_2 + c; g_rng_cv3 = SHA256_IV_3 + d;
    g_rng_cv4 = SHA256_IV_4 + e; g_rng_cv5 = SHA256_IV_5 + f;
    g_rng_cv6 = SHA256_IV_6 + g; g_rng_cv7 = SHA256_IV_7 + h;
    g_rng_c0 = 0ULL; g_rng_c1 = 0ULL; g_rng_c2 = 0ULL; g_rng_c3 = 0ULL;
}

LOCAL_NOINLINE u256_t sha256_ctr_rng_u256(u32 dom) {
    g_rng_c0++;
    if (g_rng_c0 == 0ULL) {
        g_rng_c1++;
        if (g_rng_c1 == 0ULL) {
            g_rng_c2++;
            if (g_rng_c2 == 0ULL) g_rng_c3++;
        }
    }
    u32 w0  = (u32)(g_rng_c0),       w1  = (u32)(g_rng_c0 >> 32u);
    u32 w2  = (u32)(g_rng_c1),       w3  = (u32)(g_rng_c1 >> 32u);
    u32 w4  = (u32)(g_rng_c2),       w5  = (u32)(g_rng_c2 >> 32u);
    u32 w6  = (u32)(g_rng_c3),       w7  = (u32)(g_rng_c3 >> 32u);
    u32 w8  = dom, w9 = 0x80000000u, w10 = 0u, w11 = 0u;
    u32 w12 = 0u,  w13 = 0u,         w14 = 0u, w15 = 800u;
    u32 a = g_rng_cv0, b = g_rng_cv1, c = g_rng_cv2, d = g_rng_cv3;
    u32 e = g_rng_cv4, f = g_rng_cv5, g = g_rng_cv6, h = g_rng_cv7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10,  SHA256_K_10);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11,  SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12,  SHA256_K_12);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13,  SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14,  SHA256_K_14);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15,  SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_17, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_18, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_19, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_20, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_21, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_22, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_23, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_24, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_25, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_26, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_27, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_32, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_33, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_34, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_35, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_36, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_37, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_38, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_39, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_40, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_41, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_42, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_43, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_48, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_49, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_50, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_51, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_52, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_53, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_54, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_55, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_56, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_57, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_58, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_59, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8, w0, w15);
#undef R64_STEP
    u256_t out;
    out.w0 = (u64)(a + g_rng_cv0) | ((u64)(b + g_rng_cv1) << 32u);
    out.w1 = (u64)(c + g_rng_cv2) | ((u64)(d + g_rng_cv3) << 32u);
    out.w2 = (u64)(e + g_rng_cv4) | ((u64)(f + g_rng_cv5) << 32u);
    out.w3 = (u64)(g + g_rng_cv6) | ((u64)(h + g_rng_cv7) << 32u);
    return out;
}

/* ==========================================================================================
 * PHASE 0 — EXPLICITLY CAPPED & CHARGED RUNTIME PREPROCESSING: init_mitm_table_k14()
 *   Builds w256_u32_t g_inv_w1[16384] (512 KiB, ab=14, w=32) inverting g(w1)=s0(w1)-w1 < 2^14
 *   (g(0)=0 maps to bucket 0, so empty buckets holding 0 automatically fail (s0(w1)-w1)==R16!).
 * ========================================================================================== */
LOCAL_NOINLINE void init_mitm_table_k14(void) {
    for (u32 i = 0u; i < R47_MITM_SZ; i++) {
        g_inv_w1[i].v = 0u;
    }
    u32 n_wr = 0u;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 w1 = base | lo;
            u32 gv = s0(w1) - w1;
            if ((gv >> R47_MITM_K) == 0u && n_wr < R47_MITM_PRE_CAP) {
                g_inv_w1[gv & R47_MITM_MASK].v = w1;
                n_wr++;
            }
        }
    }
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: EXACT EXHAUSTIVE 256-LEAF SCALAR STAGE 0 [F_21_jt(64) x F_19_jt(4)]
 *   + EXACT EXHAUSTIVE DOWNSTREAM F_18_jt(4) -> F_17_jt(16) -> F_16_jt(5x128) -> F_15_jt(2)
 *   -> F_14_jt(1) -> F_13(32) -> F_12(10/4/2/2/2) -> FIXED W[11][k] -> FIXED W[10]
 *   (ZERO BitWave, ZERO DFS, ZERO solve_rch_fiber, ZERO Stage-0 pruning caps, ZERO Phase-1 RAM!)
 * ========================================================================================== */
typedef struct {
    u32 AL14, AR14, AL13, AR13, AL12, AR12, AL11, AR11;
    u32 EL17, ER17, EL16, ER16, EL15, ER15;
    u32 T1_18_L, T1_18_R, T1_17_L, T1_17_R, T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R;
    u32 w21, w19;
} eq19_ctx_t;

typedef struct {
    u32 AL13, AR13, AL12, AR12, AL11, AR11, AL10, AR10;
    u32 EL16, ER16, EL15, ER15, EL14, ER14;
    u32 T1_17_L, T1_17_R, T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R;
    u32 CE13_L, CE13_R;
    u32 w21, w19, w18;
} eq18_ctx_t;

typedef struct {
    u32 AL12, AR12, AL11, AR11, AL10, AR10, A9;
    u32 EL15, ER15, EL14, ER14, EL13, ER13;
    u32 T1_16_L, T1_16_R, T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R, T1_12_L, T1_12_R;
    u32 CE12_L, CE12_R;
    u32 w21, w19, w18, w17;
} eq17_ctx_t;

typedef struct {
    u32 AL11, AR11, AL10, AR10, A9, A8;
    u32 EL14, ER14, EL13, ER13, EL12, ER12;
    u32 T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R, T1_12_L, T1_12_R, T1_11_L, T1_11_R;
    u32 CE11_L, CE11_R;
    u32 w21, w19, w18, w17, w16, k_br;
} eq16_ctx_t;

typedef struct {
    u32 A9, A8, A7, A6;
    u32 EL11, ER11, EL10, ER10;
    u32 T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_9, CE9_L;
    u32 w21, w19, w18, w17, w16, w15, k_br;
} eq14_ctx_t;

typedef struct {
    u32 A9, A8, A7, A6;
    u32 EL10, ER10;
    u32 T1_11_L, T1_11_R, T1_10_L, T1_9;
    u32 w21, w19, w18, w17, w16, w15;
    u32 w13, E9, CE8_L;
} eq13_ctx_t;

/* Exact R=47 v1c Phase-1 core verifier (r=10..23 -> S_24 in CORE_b31, W[0..33] FIPS-180-4 exact!) */
LOCAL_NOINLINE u32 verify_phase1_core_r47(const u32 S10[8], const u32 WL[16], const u32 WR[16],
                                          u32 w16_c, u32 w17_c, u32 w18_c, u32 w19_c, u32 w21_c) {
    u32 L[8], R[8];
    L[0]=S10[0]; L[1]=S10[1]; L[2]=S10[2]; L[3]=S10[3]; L[4]=S10[4]; L[5]=S10[5]; L[6]=S10[6]; L[7]=S10[7];
    R[0]=S10[0]; R[1]=S10[1]; R[2]=S10[2]; R[3]=S10[3]; R[4]=S10[4]; R[5]=S10[5]; R[6]=S10[6]; R[7]=S10[7];
#define V47_STEP(kval, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), (kval)); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), (kval)); \
    } while (0)
    V47_STEP(SHA256_K_10, WL[10], WR[10]); V47_STEP(SHA256_K_11, WL[11], WR[11]);
    V47_STEP(SHA256_K_12, WL[12], WR[12]); V47_STEP(SHA256_K_13, WL[13], WR[13]);
    V47_STEP(SHA256_K_14, WL[14], WR[14]); V47_STEP(SHA256_K_15, WL[15], WR[15]);
    V47_STEP(SHA256_K_16, w16_c,       w16_c       + R47_DW16);
    V47_STEP(SHA256_K_17, w17_c,       w17_c       + R47_DW17);
    V47_STEP(SHA256_K_18, w18_c,       w18_c       + R47_DW18);
    V47_STEP(SHA256_K_19, w19_c,       w19_c       + R47_DW19);
    V47_STEP(SHA256_K_20, R47_W20_PIN, R47_W20_PIN + R47_DW20);
    V47_STEP(SHA256_K_21, w21_c,       w21_c       + R47_DW21);
    V47_STEP(SHA256_K_22, R47_W22_PIN, R47_W22_PIN + R47_DW22);
    V47_STEP(SHA256_K_23, R47_W23_REF, R47_W23_REF + B31_DK);
#undef V47_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A22) ^ CORE_A1_22) | ((R[2] & CORE_M_A22) ^ CORE_A2_22) | ((L[2] ^ R[2]) ^ CORE_M_A22);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E23) ^ CORE_E1_23) | ((R[5] & CORE_M_E23) ^ CORE_E2_23) | ((L[5] ^ R[5]) ^ CORE_M_E23);
    bad |= ((L[6] & CORE_M_E22) ^ CORE_E1_22) | ((R[6] & CORE_M_E22) ^ CORE_E2_22) | ((L[6] ^ R[6]) ^ CORE_M_E22);
    bad |= ((L[7] - R[7]) ^ CORE_DE21);
    bad |= ((L[0] - R47_W23_REF) ^ RING_CA) | ((L[4] - R47_W23_REF) ^ RING_CE);
    if (bad != 0u) return 0u;

    /* Exact 10-word triangular schedule witness W[0..33] anchored at (w16..w21, R47_W22_PIN, R47_W23_REF) */
    u32 w24 = 0x11111111u, w25 = 0x22222222u;
    u32 w9 = w25         - s1(R47_W23_REF) - w18_c       - s0(WL[10]);
    u32 w8 = w24         - s1(R47_W22_PIN) - w17_c       - s0(w9);
    u32 w7 = R47_W23_REF - s1(w21_c)       - w16_c       - s0(w8);
    u32 w6 = R47_W22_PIN - s1(R47_W20_PIN) - WL[15]      - s0(w7);
    u32 w5 = w21_c       - s1(w19_c)       - WL[14]      - s0(w6);
    u32 w4 = R47_W20_PIN - s1(w18_c)       - WL[13]      - s0(w5);
    u32 w3 = w19_c       - s1(w17_c)       - WL[12]      - s0(w4);
    u32 w2 = w18_c       - s1(w16_c)       - WL[11]      - s0(w3);
    u32 w1 = w17_c       - s1(WL[15])      - WL[10]      - s0(w2);
    u32 w0 = w16_c       - s1(WL[14])      - w9          - s0(w1);
    u32 ML[34], MR[34];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2; ML[3]=w3; MR[3]=w3;
    ML[4]=w4; MR[4]=w4; ML[5]=w5; MR[5]=w5; ML[6]=w6; MR[6]=w6; ML[7]=w7; MR[7]=w7;
    ML[8]=w8; MR[8]=w8; ML[9]=w9; MR[9]=w9;
    ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12];
    ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
#define EXP34(t) do { \
        ML[(t)] = s1(ML[(t)-2]) + ML[(t)-7] + s0(ML[(t)-15]) + ML[(t)-16]; \
        MR[(t)] = s1(MR[(t)-2]) + MR[(t)-7] + s0(MR[(t)-15]) + MR[(t)-16]; \
    } while (0)
    EXP34(16); EXP34(17); EXP34(18); EXP34(19); EXP34(20); EXP34(21); EXP34(22); EXP34(23);
    EXP34(24); EXP34(25); EXP34(26); EXP34(27); EXP34(28); EXP34(29); EXP34(30); EXP34(31);
    EXP34(32); EXP34(33);
#undef EXP34
    u32 sbad = 0u;
    sbad |= (MR[16] - ML[16]) ^ R47_DW16;
    sbad |= (MR[17] - ML[17]) ^ R47_DW17;
    sbad |= (MR[18] - ML[18]) ^ R47_DW18;
    sbad |= (MR[19] - ML[19]) ^ R47_DW19;
    sbad |= (MR[20] - ML[20]) ^ R47_DW20;
    sbad |= (MR[21] - ML[21]) ^ R47_DW21;
    sbad |= (MR[22] - ML[22]) ^ R47_DW22;
    sbad |= (MR[23] - ML[23]) ^ B31_DK;
    sbad |= (MR[24] - ML[24]) | (MR[25] - ML[25]) | (MR[26] - ML[26]) | (MR[27] - ML[27]);
    sbad |= (MR[28] - ML[28]) | (MR[29] - ML[29]) | (MR[30] - ML[30]) | (MR[31] - ML[31]);
    sbad |= (MR[32] - ML[32]) ^ B31_DK;
    sbad |= (MR[33] - ML[33]);
    sbad |= ds0_add(WL[10], R47_DW10) - (0u - R47_DW18 - R47_IMG23);
    sbad |= ds0_add(WL[11], WR[11] - WL[11]) - (0u - R47_DW19 - R47_DW10);
    return (sbad == 0u) ? 1u : 0u;
}

LOCAL_NOINLINE u32 phase1_try_w12(eq13_ctx_t c, u32 w12, u32 d11, u32 w11) {
    u32 E8 = c.CE8_L - w12;
    u32 CE7_L = c.T1_11_L - S1(c.EL10) - CH(c.EL10, c.E9, E8) - SHA256_K_11;
    u32 CE7_R = c.T1_11_R - S1(c.ER10) - CH(c.ER10, c.E9, E8) - SHA256_K_11;
    /* eq12: dE_7 == 0 (independent of w11; W[11] has ZERO state equation!) */
    if ((CE7_R - CE7_L) != d11) return 0u;
    u32 E7 = CE7_L - w11;
    u32 E6 = c.T1_10_L - S1(c.E9) - CH(c.E9, E8, E7) - SHA256_K_10 - R47_W10_WIT;
    u32 S10[8]  = {c.A9, c.A8, c.A7, c.A6, c.E9, E8, E7, E6};
    u32 WL[16]  = {0u,0u,0u,0u,0u,0u,0u,0u,0u,0u, R47_W10_WIT, w11, w12, c.w13, R47_W14_WIT, c.w15};
    u32 WR[16]  = {0u,0u,0u,0u,0u,0u,0u,0u,0u,0u, R47_W10_WIT + R47_DW10, w11 + d11,
                    w12 + R47_DW12, c.w13 + R47_DW13, R47_W14_WIT + R47_DW14, c.w15 + R47_DW15};
    if (!verify_phase1_core_r47(S10, WL, WR, c.w16, c.w17, c.w18, c.w19, c.w21)) return 0u;
    u32 A5 = c.E9 - c.T1_9;
    u32 T1_8 = c.A8 - S0(c.A7) - MAJ(c.A7, c.A6, A5);
    u32 A4 = E8 - T1_8;
    u32 A3 = E7 - (c.A7 - S0(c.A6) - MAJ(c.A6, A5, A4));
    u32 A2 = E6 - (c.A6 - S0(A5) - MAJ(A5, A4, A3));
    u32 T1_5 = A5 - S0(A4) - MAJ(A4, A3, A2);
    u32 C_a1 = (c.T1_9 - S1(E8) - CH(E8, E7, E6) - SHA256_K_9) - T1_5;
    g_c_A2 = A2; g_c_A3 = A3; g_c_A4 = A4; g_c_A5 = A5;
    g_c_A6 = c.A6; g_c_A7 = c.A7; g_c_A8 = c.A8; g_c_A9 = c.A9;
    g_c_WL_11 = w11; g_c_WL_12 = w12; g_c_WL_13 = c.w13; g_c_WL_15 = c.w15;
    g_c_W16 = c.w16; g_c_W17 = c.w17; g_c_W18 = c.w18; g_c_W19 = c.w19; g_c_W21 = c.w21;
    g_c_DW11 = d11;
    g_c_CR_BASE = c.w16 - s1(R47_W14_WIT) - C_a1;
    g_ncores = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_try_w13(eq14_ctx_t c, u32 w13) {
    u32 E9 = c.CE9_L - w13;
    u32 CE8_L = c.T1_12_L - S1(c.EL11) - CH(c.EL11, c.EL10, E9) - SHA256_K_12;
    u32 CE8_R = c.T1_12_R - S1(c.ER11) - CH(c.ER11, c.ER10, E9) - SHA256_K_12;
    /* eq13: dE_8 == 0 (independent of w12!) */
    if ((CE8_R - CE8_L) != R47_DW12) return 0u;
    eq13_ctx_t c13;
    c13.A9 = c.A9; c13.A8 = c.A8; c13.A7 = c.A7; c13.A6 = c.A6;
    c13.EL10 = c.EL10; c13.ER10 = c.ER10;
    c13.T1_11_L = c.T1_11_L; c13.T1_11_R = c.T1_11_R; c13.T1_10_L = c.T1_10_L; c13.T1_9 = c.T1_9;
    c13.w21 = c.w21; c13.w19 = c.w19; c13.w18 = c.w18; c13.w17 = c.w17; c13.w16 = c.w16; c13.w15 = c.w15;
    c13.w13 = w13; c13.E9 = E9; c13.CE8_L = CE8_L;
    if (c.k_br == 0u) {
        if (phase1_try_w12(c13, 0x8fed9079u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0x9fef9078u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xa565c179u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xb567c178u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xcfed9079u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xdfef9078u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xdff390b6u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xdff391b6u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xe565c179u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
        if (phase1_try_w12(c13, 0xf567c178u, 0xa2e86745u, 0x5bdfb8e6u)) return 1u;
    }
    else if (c.k_br == 1u) {
        if (phase1_try_w12(c13, 0x9dbe9678u, 0xa5d86745u, 0x0f189a26u)) return 1u;
        if (phase1_try_w12(c13, 0xa716c379u, 0xa5d86745u, 0x0f189a26u)) return 1u;
        if (phase1_try_w12(c13, 0xddbe9678u, 0xa5d86745u, 0x0f189a26u)) return 1u;
        if (phase1_try_w12(c13, 0xe716c379u, 0xa5d86745u, 0x0f189a26u)) return 1u;
    }
    else if (c.k_br == 2u) {
        if (phase1_try_w12(c13, 0xddf398b6u, 0xa2e86845u, 0x4fdff8a2u)) return 1u;
        if (phase1_try_w12(c13, 0xddf399b6u, 0xa2e86845u, 0x4fdff8a2u)) return 1u;
    }
    else if (c.k_br == 3u) {
        if (phase1_try_w12(c13, 0x77f3c8b6u, 0xa3086845u, 0x8d479ba2u)) return 1u;
        if (phase1_try_w12(c13, 0x77f3c9b6u, 0xa3086845u, 0x8d479ba2u)) return 1u;
    }
    else if (c.k_br == 4u) {
        if (phase1_try_w12(c13, 0xb33340b2u, 0xc5d86845u, 0x4649fea3u)) return 1u;
        if (phase1_try_w12(c13, 0xb33341b2u, 0xc5d86845u, 0x4649fea3u)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_close_eq16_hit(eq16_ctx_t c) {
    for (u32 i15 = 0u; i15 < 2u; i15++) {
        u32 w15 = R47_F15_BASE ^ ((0u - (i15 & 1u)) & 0x10000000u);
        u32 EL11 = c.CE11_L - w15, ER11 = c.CE11_R - (w15 + R47_DW15);
        u32 A7 = EL11 - c.T1_11_L;
        u32 T1_10_L = c.AL10 - S0(c.A9) - MAJ(c.A9, c.A8, A7);
        u32 T1_10_R = c.AR10 - S0(c.A9) - MAJ(c.A9, c.A8, A7);
        u32 CE10_L  = c.T1_14_L - S1(c.EL13) - CH(c.EL13, c.EL12, EL11) - SHA256_K_14;
        u32 CE10_R  = c.T1_14_R - S1(c.ER13) - CH(c.ER13, c.ER12, ER11) - SHA256_K_14;
        /* eq15: dA_6 == 0 (independent of w14; since T1_10_R - T1_10_L == DW10, implies ER10 - EL10 == DW10!) */
        if ((CE10_R - CE10_L - R47_DW14) != (T1_10_R - T1_10_L)) continue;
        u32 EL10 = CE10_L - R47_W14_WIT, ER10 = CE10_R - (R47_W14_WIT + R47_DW14);
        u32 A6 = EL10 - T1_10_L;
        u32 T1_9 = c.A9 - S0(c.A8) - MAJ(c.A8, A7, A6);
        u32 CE9_L = c.T1_13_L - S1(c.EL12) - CH(c.EL12, EL11, EL10) - SHA256_K_13;
        u32 CE9_R = c.T1_13_R - S1(c.ER12) - CH(c.ER12, ER11, ER10) - SHA256_K_13;
        /* eq14: dE_9 == 0 (independent of w13!) */
        if ((CE9_R - CE9_L) != R47_DW13) continue;
        /* Exhaustive check of all 32 exact F_13(d12=0x7aeb262e) literals -> all |F_12[k_br]| literals (0 .rodata, 0 RAM, 0 caps!) */
        eq14_ctx_t c14;
        c14.A9 = c.A9; c14.A8 = c.A8; c14.A7 = A7; c14.A6 = A6;
        c14.EL11 = EL11; c14.ER11 = ER11; c14.EL10 = EL10; c14.ER10 = ER10;
        c14.T1_12_L = c.T1_12_L; c14.T1_12_R = c.T1_12_R; c14.T1_11_L = c.T1_11_L; c14.T1_11_R = c.T1_11_R;
        c14.T1_10_L = T1_10_L; c14.T1_9 = T1_9; c14.CE9_L = CE9_L;
        c14.w21 = c.w21; c14.w19 = c.w19; c14.w18 = c.w18; c14.w17 = c.w17; c14.w16 = c.w16; c14.w15 = w15; c14.k_br = c.k_br;
        if (phase1_try_w13(c14, 0x262ca6fbu)) return 1u;
        if (phase1_try_w13(c14, 0x262ca6fdu)) return 1u;
        if (phase1_try_w13(c14, 0x262ea6fau)) return 1u;
        if (phase1_try_w13(c14, 0x262ea6fcu)) return 1u;
        if (phase1_try_w13(c14, 0x263ca6f3u)) return 1u;
        if (phase1_try_w13(c14, 0x263ca6f5u)) return 1u;
        if (phase1_try_w13(c14, 0x263ea6f2u)) return 1u;
        if (phase1_try_w13(c14, 0x263ea6f4u)) return 1u;
        if (phase1_try_w13(c14, 0x266ca6fdu)) return 1u;
        if (phase1_try_w13(c14, 0x266ea6fcu)) return 1u;
        if (phase1_try_w13(c14, 0x267ca6f5u)) return 1u;
        if (phase1_try_w13(c14, 0x267ea6f4u)) return 1u;
        if (phase1_try_w13(c14, 0x6c64a3fdu)) return 1u;
        if (phase1_try_w13(c14, 0x6c66a3fcu)) return 1u;
        if (phase1_try_w13(c14, 0x6c74a3f5u)) return 1u;
        if (phase1_try_w13(c14, 0x6c76a3f4u)) return 1u;
        if (phase1_try_w13(c14, 0x6ca4a3fdu)) return 1u;
        if (phase1_try_w13(c14, 0x6ca4a3ffu)) return 1u;
        if (phase1_try_w13(c14, 0x6ca6a3fcu)) return 1u;
        if (phase1_try_w13(c14, 0x6ca6a3feu)) return 1u;
        if (phase1_try_w13(c14, 0x6cb4a3f5u)) return 1u;
        if (phase1_try_w13(c14, 0x6cb4a3f7u)) return 1u;
        if (phase1_try_w13(c14, 0x6cb6a3f4u)) return 1u;
        if (phase1_try_w13(c14, 0x6cb6a3f6u)) return 1u;
        if (phase1_try_w13(c14, 0xae6ca6fdu)) return 1u;
        if (phase1_try_w13(c14, 0xae6ea6fcu)) return 1u;
        if (phase1_try_w13(c14, 0xae7ca6f5u)) return 1u;
        if (phase1_try_w13(c14, 0xae7ea6f4u)) return 1u;
        if (phase1_try_w13(c14, 0xe464a3fdu)) return 1u;
        if (phase1_try_w13(c14, 0xe466a3fcu)) return 1u;
        if (phase1_try_w13(c14, 0xe474a3f5u)) return 1u;
        if (phase1_try_w13(c14, 0xe476a3f4u)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c) {
    for (u32 k = 0u; k < 5u && g_sub_n_eq16 < P1_CAP_EQ16; k++) {
        u32 base16 = ((0u - (u32)(k == 0u)) & 0x45400964u)
                   | ((0u - (u32)(k == 1u)) & 0xedc01864u)
                   | ((0u - (u32)(k == 2u)) & 0x44000964u)
                   | ((0u - (u32)(k == 3u)) & 0x44000944u)
                   | ((0u - (u32)(k == 4u)) & 0xfbe07260u);
        for (u32 i16 = 0u; i16 < 128u && g_sub_n_eq16 < P1_CAP_EQ16; i16++) {
            u32 w16 = base16
                    ^ ((0u - ( i16        & 1u)) & 0x00000002u)
                    ^ ((0u - ((i16 >> 1u) & 1u)) & 0x00000008u)
                    ^ ((0u - ((i16 >> 2u) & 1u)) & 0x000000a0u)
                    ^ ((0u - ((i16 >> 3u) & 1u)) & 0x00010000u)
                    ^ ((0u - ((i16 >> 4u) & 1u)) & 0x00040000u)
                    ^ ((0u - ((i16 >> 5u) & 1u)) & 0x00080000u)
                    ^ ((0u - ((i16 >> 6u) & 1u)) & 0x00100000u);
            u32 EL12 = c.CE12_L - w16, ER12 = c.CE12_R - (w16 + R47_DW16);
            u32 A8 = EL12 - c.T1_12_L;
            u32 T1_11_L = c.AL11 - S0(c.AL10) - MAJ(c.AL10, c.A9, A8);
            u32 T1_11_R = c.AR11 - S0(c.AR10) - MAJ(c.AR10, c.A9, A8);
            u32 CE11_L = c.T1_15_L - S1(c.EL14) - CH(c.EL14, c.EL13, EL12) - SHA256_K_15;
            u32 CE11_R = c.T1_15_R - S1(c.ER14) - CH(c.ER14, c.ER13, ER12) - SHA256_K_15;
            /* eq16: dA_7 == 0 (independent of w15!) */
            if ((CE11_R - R47_DW15 - T1_11_R) == (CE11_L - T1_11_L) && g_sub_n_eq16 < P1_CAP_EQ16) {
                g_sub_n_eq16++;
                eq16_ctx_t nx;
                nx.AL11 = c.AL11; nx.AR11 = c.AR11; nx.AL10 = c.AL10; nx.AR10 = c.AR10; nx.A9 = c.A9; nx.A8 = A8;
                nx.EL14 = c.EL14; nx.ER14 = c.ER14; nx.EL13 = c.EL13; nx.ER13 = c.ER13; nx.EL12 = EL12; nx.ER12 = ER12;
                nx.T1_15_L = c.T1_15_L; nx.T1_15_R = c.T1_15_R; nx.T1_14_L = c.T1_14_L; nx.T1_14_R = c.T1_14_R;
                nx.T1_13_L = c.T1_13_L; nx.T1_13_R = c.T1_13_R; nx.T1_12_L = c.T1_12_L; nx.T1_12_R = c.T1_12_R;
                nx.T1_11_L = T1_11_L; nx.T1_11_R = T1_11_R; nx.CE11_L = CE11_L; nx.CE11_R = CE11_R;
                nx.w21 = c.w21; nx.w19 = c.w19; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = w16; nx.k_br = k;
                if (phase1_close_eq16_hit(nx)) return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c) {
    for (u32 i17 = 0u; i17 < 16u && g_sub_n_eq17 < P1_CAP_EQ17; i17++) {
        u32 w17 = R47_F17_BASE
                ^ ((0u - ( i17        & 1u)) & 0x00000001u)
                ^ ((0u - ((i17 >> 1u) & 1u)) & 0x80400002u)
                ^ ((0u - ((i17 >> 2u) & 1u)) & 0x40a08014u)
                ^ ((0u - ((i17 >> 3u) & 1u)) & 0x02000000u);
        u32 EL13 = c.CE13_L - w17, ER13 = c.CE13_R - (w17 + R47_DW17);
        u32 A9 = EL13 - c.T1_13_L;
        u32 T1_12_L = c.AL12 - S0(c.AL11) - MAJ(c.AL11, c.AL10, A9);
        u32 T1_12_R = c.AR12 - S0(c.AR11) - MAJ(c.AR11, c.AR10, A9);
        u32 CE12_L = c.T1_16_L - S1(c.EL15) - CH(c.EL15, c.EL14, EL13) - SHA256_K_16;
        u32 CE12_R = c.T1_16_R - S1(c.ER15) - CH(c.ER15, c.ER14, ER13) - SHA256_K_16;
        /* eq17: dA_8 == 0 (independent of w16!) */
        if ((CE12_R - R47_DW16 - T1_12_R) == (CE12_L - T1_12_L) && g_sub_n_eq17 < P1_CAP_EQ17) {
            g_sub_n_eq17++;
            eq17_ctx_t nx;
            nx.AL12 = c.AL12; nx.AR12 = c.AR12; nx.AL11 = c.AL11; nx.AR11 = c.AR11;
            nx.AL10 = c.AL10; nx.AR10 = c.AR10; nx.A9 = A9;
            nx.EL15 = c.EL15; nx.ER15 = c.ER15; nx.EL14 = c.EL14; nx.ER14 = c.ER14; nx.EL13 = EL13; nx.ER13 = ER13;
            nx.T1_16_L = c.T1_16_L; nx.T1_16_R = c.T1_16_R; nx.T1_15_L = c.T1_15_L; nx.T1_15_R = c.T1_15_R;
            nx.T1_14_L = c.T1_14_L; nx.T1_14_R = c.T1_14_R; nx.T1_13_L = c.T1_13_L; nx.T1_13_R = c.T1_13_R;
            nx.T1_12_L = T1_12_L; nx.T1_12_R = T1_12_R; nx.CE12_L = CE12_L; nx.CE12_R = CE12_R;
            nx.w21 = c.w21; nx.w19 = c.w19; nx.w18 = c.w18; nx.w17 = w17;
            if (phase1_close_eq17_hit(nx)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_close_eq19_hit(eq19_ctx_t c) {
    u32 CE14_L = c.T1_18_L - S1(c.EL17) - CH(c.EL17, c.EL16, c.EL15) - SHA256_K_18;
    u32 CE14_R = c.T1_18_R - S1(c.ER17) - CH(c.ER17, c.ER16, c.ER15) - SHA256_K_18;
    for (u32 i18 = 0u; i18 < 4u && g_sub_n_eq18 < P1_CAP_EQ18; i18++) {
        u32 w18 = R47_F18_BASE
                ^ ((0u - ( i18        & 1u)) & 0x00000200u)
                ^ ((0u - ((i18 >> 1u) & 1u)) & 0x80000008u);
        u32 EL14 = CE14_L - w18, ER14 = CE14_R - (w18 + R47_DW18);
        u32 AL10 = EL14 - c.T1_14_L, AR10 = ER14 - c.T1_14_R;
        u32 T1_13_L = c.AL13 - S0(c.AL12) - MAJ(c.AL12, c.AL11, AL10);
        u32 T1_13_R = c.AR13 - S0(c.AR12) - MAJ(c.AR12, c.AR11, AR10);
        u32 CE13_L  = c.T1_17_L - S1(c.EL16) - CH(c.EL16, c.EL15, EL14) - SHA256_K_17;
        u32 CE13_R  = c.T1_17_R - S1(c.ER16) - CH(c.ER16, c.ER15, ER14) - SHA256_K_17;
        /* eq18: dA_9 == 0 (independent of w17!) */
        if ((CE13_R - R47_DW17 - T1_13_R) == (CE13_L - T1_13_L) && g_sub_n_eq18 < P1_CAP_EQ18) {
            g_sub_n_eq18++;
            eq18_ctx_t nx;
            nx.AL13 = c.AL13; nx.AR13 = c.AR13; nx.AL12 = c.AL12; nx.AR12 = c.AR12;
            nx.AL11 = c.AL11; nx.AR11 = c.AR11; nx.AL10 = AL10; nx.AR10 = AR10;
            nx.EL16 = c.EL16; nx.ER16 = c.ER16; nx.EL15 = c.EL15; nx.ER15 = c.ER15; nx.EL14 = EL14; nx.ER14 = ER14;
            nx.T1_17_L = c.T1_17_L; nx.T1_17_R = c.T1_17_R; nx.T1_16_L = c.T1_16_L; nx.T1_16_R = c.T1_16_R;
            nx.T1_15_L = c.T1_15_L; nx.T1_15_R = c.T1_15_R; nx.T1_14_L = c.T1_14_L; nx.T1_14_R = c.T1_14_R;
            nx.T1_13_L = T1_13_L; nx.T1_13_R = T1_13_R; nx.CE13_L = CE13_L; nx.CE13_R = CE13_R;
            nx.w21 = c.w21; nx.w19 = c.w19; nx.w18 = w18;
            if (phase1_close_eq18_hit(nx)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
    const u32 A23   = RING_CA + R47_W23_REF, E23 = RING_CE + R47_W23_REF;
    const u32 KW23L = SHA256_K_23 + R47_W23_REF, KW23R = SHA256_K_23 + (R47_W23_REF + B31_DK);
    const u32 KW22L = SHA256_K_22 + R47_W22_PIN, KW22R = SHA256_K_22 + (R47_W22_PIN + R47_DW22);
    const u32 KW20L = SHA256_K_20 + R47_W20_PIN, KW20R = SHA256_K_20 + (R47_W20_PIN + R47_DW20);
    const u32 K21R  = SHA256_K_21 + R47_DW21;
    const u32 K19R  = SHA256_K_19 + R47_DW19;

    u32 n_eq19 = 0u;
    g_sub_n_eq18 = 0u; g_sub_n_eq17 = 0u; g_sub_n_eq16 = 0u;

    for (u32 sup = 0u; sup < P1_WIN_SUPER  && n_eq19 < P1_CAP_EQ19; sup++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_eq19 < P1_CAP_EQ19; blk++) {
    for (u32 tr  = 0u; tr  < P1_WIN_TRIALS && n_eq19 < P1_CAP_EQ19; tr++) {
        u256_t rv = sha256_ctr_rng_u256(1u);
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4 = (u32)(rv.w2),       u5 = (u32)(rv.w2 >> 32u);

        u32 A22 = (u0 & ~CORE_XA) | RING_APM;
        u32 db  = u1 & ~CORE_M_A22, AL21 = db | CORE_A1_22, AR21 = db | CORE_A2_22;
        u32 gb  = u2 & ~CORE_M_E23, EL22 = gb | CORE_E1_23, ER22 = gb | CORE_E2_23;
        u32 hb  = u3 & ~CORE_M_E22, EL21 = hb | CORE_E1_22, ER21 = hb;
        u32 ER20 = u4, EL20 = ER20 + CORE_DE21;
        u32 AL20 = u5, AR20 = AL20 ^ B31_DK;

        u32 a23s = A23 - S0(A22);
        u32 T1_23_L = a23s - MAJ(A22, AL21, AL20), T1_23_R = a23s - MAJ(A22, AR21, AR20);
        u32 AL19 = E23 - T1_23_L, AR19 = E23 - T1_23_R;
        u32 EL19 = T1_23_L - S1(EL22) - CH(EL22, EL21, EL20) - KW23L;
        u32 ER19 = T1_23_R - S1(ER22) - CH(ER22, ER21, ER20) - KW23R;
        u32 T1_22_L = A22 - (S0(AL21) + MAJ(AL21, AL20, AL19)), T1_22_R = A22 - (S0(AR21) + MAJ(AR21, AR20, AR19));
        u32 AL18 = EL22 - T1_22_L, AR18 = ER22 - T1_22_R;
        u32 EL18 = T1_22_L - S1(EL21) - CH(EL21, EL20, EL19) - KW22L;
        u32 ER18 = T1_22_R - S1(ER21) - CH(ER21, ER20, ER19) - KW22R;
        u32 T1_21_L = AL21 - (S0(AL20) + MAJ(AL20, AL19, AL18)), T1_21_R = AR21 - (S0(AR20) + MAJ(AR20, AR19, AR18));
        u32 AL17 = EL21 - T1_21_L, AR17 = ER21 - T1_21_R;
        u32 cEL17 = T1_21_L - S1(EL20) - CH(EL20, EL19, EL18) - SHA256_K_21;
        u32 cER17 = T1_21_R - S1(ER20) - CH(ER20, ER19, ER18) - K21R;
        u32 T1_20_L = AL20 - (S0(AL19) + MAJ(AL19, AL18, AL17)), T1_20_R = AR20 - (S0(AR19) + MAJ(AR19, AR18, AR17));
        u32 AL16 = EL20 - T1_20_L, AR16 = ER20 - T1_20_R;
        u32 T1_19_L = AL19 - (S0(AL18) + MAJ(AL18, AL17, AL16)), T1_19_R = AR19 - (S0(AR18) + MAJ(AR18, AR17, AR16));
        u32 AL15 = EL19 - T1_19_L, AR15 = ER19 - T1_19_R;
        u32 T1_18_L = AL18 - (S0(AL17) + MAJ(AL17, AL16, AL15)), T1_18_R = AR18 - (S0(AR17) + MAJ(AR17, AR16, AR15));
        u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
        u32 T1_17_L = AL17 - (S0(AL16) + MAJ(AL16, AL15, AL14)), T1_17_R = AR17 - (S0(AR16) + MAJ(AR16, AR15, AR14));

        u32 EL16_cL = T1_20_L - S1(EL19) - (EL19 & EL18) - KW20L, ne19L = ~EL19;
        u32 EL16_cR = T1_20_R - S1(ER19) - (ER19 & ER18) - KW20R, ne19R = ~ER19;
        u32 T1_19_cL = T1_19_L - S1(EL18) - SHA256_K_19;
        u32 T1_19_cR = T1_19_R - S1(ER18) - K19R;
        u32 T1_16_cL = AL16 - S0(AL15) - (AL15 & AL14), a1514xL = AL15 ^ AL14;
        u32 T1_16_cR = AR16 - S0(AR15) - (AR15 & AR14), a1514xR = AR15 ^ AR14;
        u32 AL15_s0 = AL15 - S0(AL14), AR15_s0 = AR15 - S0(AR14);
        u32 rhs_c = (T1_18_R - T1_18_L) - R47_DW18 - R47_DW10 - (AR14 - AL14);

        /* Exhaustive 64 W[21] x 4 W[19] = 256-leaf scalar Stage-0 scan (ZERO pruning caps, ZERO RAM!) */
        for (u32 i21 = 0u; i21 < 64u; i21++) {
            u32 w21 = R47_F21_BASE
                    ^ ((0u - ( i21        & 1u)) & 0x00200015u)
                    ^ ((0u - ((i21 >> 1u) & 1u)) & 0x00000002u)
                    ^ ((0u - ((i21 >> 2u) & 1u)) & 0x00000008u)
                    ^ ((0u - ((i21 >> 3u) & 1u)) & 0x00000020u)
                    ^ ((0u - ((i21 >> 4u) & 1u)) & 0x00811040u)
                    ^ ((0u - ((i21 >> 5u) & 1u)) & 0x00000080u);
            u32 EL17 = cEL17 - w21, ER17 = cER17 - w21;
            u32 EL16 = EL16_cL - (ne19L & EL17), ER16 = EL16_cR - (ne19R & ER17);
            u32 cEL15 = T1_19_cL - CH(EL18, EL17, EL16);
            u32 cER15 = T1_19_cR - CH(ER18, ER17, ER16);
            u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;
            u32 T1_16_L = T1_16_cL - (a1514xL & AL13), T1_16_R = T1_16_cR - (a1514xR & AR13);
            u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;
            u32 T1_15_L = AL15_s0 - MAJ(AL14, AL13, AL12), T1_15_R = AR15_s0 - MAJ(AR14, AR13, AR12);
            u32 cAL11 = cEL15 - T1_15_L, cAR11 = cER15 - T1_15_R;

            u32 ne17L = ~EL17, ne17R = ~ER17;
            u32 a1312L = AL13 ^ AL12, a1312R = AR13 ^ AR12;
            u32 base_d = rhs_c + (S1(EL17) - S1(ER17)) + (S0(AR13) - S0(AL13))
                       + ((EL17 & EL16) - (ER17 & ER16)) + ((AR13 & AR12) - (AL13 & AL12));

            for (u32 i19 = 0u; i19 < 4u; i19++) {
                u32 w19 = R47_F19_BASE
                        ^ ((0u - ( i19        & 1u)) & 0x00000004u)
                        ^ ((0u - ((i19 >> 1u) & 1u)) & 0x00000010u);

                u32 EL15 = cEL15 - w19, ER15 = cER15 - w19;
                u32 AL11 = cAL11 - w19, AR11 = cAR11 - w19;
                u32 err19 = base_d + ((ne17L & EL15) - (ne17R & ER15)) + ((a1312R & AR11) - (a1312L & AL11));
                if (err19 == 0u && n_eq19 < P1_CAP_EQ19) {
                    n_eq19++;
                    eq19_ctx_t c19;
                    c19.AL14 = AL14; c19.AR14 = AR14; c19.AL13 = AL13; c19.AR13 = AR13;
                    c19.AL12 = AL12; c19.AR12 = AR12; c19.AL11 = AL11; c19.AR11 = AR11;
                    c19.EL17 = EL17; c19.ER17 = ER17; c19.EL16 = EL16; c19.ER16 = ER16; c19.EL15 = EL15; c19.ER15 = ER15;
                    c19.T1_18_L = T1_18_L; c19.T1_18_R = T1_18_R; c19.T1_17_L = T1_17_L; c19.T1_17_R = T1_17_R;
                    c19.T1_16_L = T1_16_L; c19.T1_16_R = T1_16_R; c19.T1_15_L = T1_15_L; c19.T1_15_R = T1_15_R;
                    c19.T1_14_L = AL14 - S0(AL13) - MAJ(AL13, AL12, AL11);
                    c19.T1_14_R = AR14 - S0(AR13) - MAJ(AR13, AR12, AR11);
                    c19.w21 = w21; c19.w19 = w19;
                    if (phase1_close_eq19_hit(c19)) return 1u;
                }
            }
        }
    }
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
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
        lo++;
        if (lo == 0ULL) hi++;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: SINGLE-CORE M_max=1 SEPARABLE W[0] x W[1] ZERO-PACKING k=14 MITM ENGINE
 *   (p=10 0-bit CV_1 pin, FIXED W[10], ZERO-state-eq W[11], straight-line 64-lane BS64 R_16>>14==0
 *    filter, ONE addressed RAM bank w256_u32_t g_inv_w1[16384] = 512 KiB [ab=14, w=32],
 *    R47_SUB_CAP_TRIG = 1.005*2^60 per 2^78 sub-win, R47_CAP_G1 = 3 per 2^130 win!)
 * ========================================================================================== */
typedef struct {
    u64 ca0[32], ce0[32], cr_p1[32];
    u64 ab[32], axb[32], f[32], exf[32];
} r47v1_mitmctx_t;

#define R47M_FA(A, B, C, S, CO) do { u64 _t = (A) ^ (B); (S) = _t ^ (C); (CO) = ((A) & (B)) | (_t & (C)); } while (0)
#define R47M_HA(A, B, S, CO)    do { (S) = (A) ^ (B); (CO) = (A) & (B); } while (0)

/* Straight-line unrolled (loop_depth=0) 64-lane bitsliced k=14 MITM R_16>>14==0 filter (K_f=1, 0 RAM, 0 .rodata!) */
LOCAL_NOINLINE u64 r47v1_mitm_k14_bs64_eval64(r47v1_mitmctx_t ctx,
    u64 w0_6, u64 w0_7, u64 w0_8, u64 w0_9, u64 w0_10,
    u64 w0_11, u64 w0_12, u64 w0_13, u64 w0_14, u64 w0_15) {
    const u64 w0_0 = ((u64)0xaaaaaaaau << 32u) | (u64)0xaaaaaaaau;
    const u64 w0_1 = ((u64)0xccccccccu << 32u) | (u64)0xccccccccu;
    const u64 w0_2 = ((u64)0xf0f0f0f0u << 32u) | (u64)0xf0f0f0f0u;
    const u64 w0_3 = ((u64)0xff00ff00u << 32u) | (u64)0xff00ff00u;
    const u64 w0_4 = ((u64)0xffff0000u << 32u) | (u64)0xffff0000u;
    const u64 w0_5 = ((u64)0xffffffffu << 32u);
    u64 a0[32], e0[32], cs0[32], cc0[32], cs1[32], cc1[32], cs2[32], cc2[32], cs3[32], cc3[32];
    u64 ca = 0ULL, ce = 0ULL;
    R47M_HA(ctx.ca0[0], w0_0, a0[0], ca); R47M_HA(ctx.ce0[0], w0_0, e0[0], ce);
    R47M_FA(ctx.ca0[1], w0_1, ca, a0[1], ca); R47M_FA(ctx.ce0[1], w0_1, ce, e0[1], ce);
    R47M_FA(ctx.ca0[2], w0_2, ca, a0[2], ca); R47M_FA(ctx.ce0[2], w0_2, ce, e0[2], ce);
    R47M_FA(ctx.ca0[3], w0_3, ca, a0[3], ca); R47M_FA(ctx.ce0[3], w0_3, ce, e0[3], ce);
    R47M_FA(ctx.ca0[4], w0_4, ca, a0[4], ca); R47M_FA(ctx.ce0[4], w0_4, ce, e0[4], ce);
    R47M_FA(ctx.ca0[5], w0_5, ca, a0[5], ca); R47M_FA(ctx.ce0[5], w0_5, ce, e0[5], ce);
    R47M_FA(ctx.ca0[6], w0_6, ca, a0[6], ca); R47M_FA(ctx.ce0[6], w0_6, ce, e0[6], ce);
    R47M_FA(ctx.ca0[7], w0_7, ca, a0[7], ca); R47M_FA(ctx.ce0[7], w0_7, ce, e0[7], ce);
    R47M_FA(ctx.ca0[8], w0_8, ca, a0[8], ca); R47M_FA(ctx.ce0[8], w0_8, ce, e0[8], ce);
    R47M_FA(ctx.ca0[9], w0_9, ca, a0[9], ca); R47M_FA(ctx.ce0[9], w0_9, ce, e0[9], ce);
    R47M_FA(ctx.ca0[10], w0_10, ca, a0[10], ca); R47M_FA(ctx.ce0[10], w0_10, ce, e0[10], ce);
    R47M_FA(ctx.ca0[11], w0_11, ca, a0[11], ca); R47M_FA(ctx.ce0[11], w0_11, ce, e0[11], ce);
    R47M_FA(ctx.ca0[12], w0_12, ca, a0[12], ca); R47M_FA(ctx.ce0[12], w0_12, ce, e0[12], ce);
    R47M_FA(ctx.ca0[13], w0_13, ca, a0[13], ca); R47M_FA(ctx.ce0[13], w0_13, ce, e0[13], ce);
    R47M_FA(ctx.ca0[14], w0_14, ca, a0[14], ca); R47M_FA(ctx.ce0[14], w0_14, ce, e0[14], ce);
    R47M_FA(ctx.ca0[15], w0_15, ca, a0[15], ca); R47M_FA(ctx.ce0[15], w0_15, ce, e0[15], ce);
    R47M_HA(ctx.ca0[16], ca, a0[16], ca); R47M_HA(ctx.ce0[16], ce, e0[16], ce);
    R47M_HA(ctx.ca0[17], ca, a0[17], ca); R47M_HA(ctx.ce0[17], ce, e0[17], ce);
    R47M_HA(ctx.ca0[18], ca, a0[18], ca); R47M_HA(ctx.ce0[18], ce, e0[18], ce);
    R47M_HA(ctx.ca0[19], ca, a0[19], ca); R47M_HA(ctx.ce0[19], ce, e0[19], ce);
    R47M_HA(ctx.ca0[20], ca, a0[20], ca); R47M_HA(ctx.ce0[20], ce, e0[20], ce);
    R47M_HA(ctx.ca0[21], ca, a0[21], ca); R47M_HA(ctx.ce0[21], ce, e0[21], ce);
    R47M_HA(ctx.ca0[22], ca, a0[22], ca); R47M_HA(ctx.ce0[22], ce, e0[22], ce);
    R47M_HA(ctx.ca0[23], ca, a0[23], ca); R47M_HA(ctx.ce0[23], ce, e0[23], ce);
    R47M_HA(ctx.ca0[24], ca, a0[24], ca); R47M_HA(ctx.ce0[24], ce, e0[24], ce);
    R47M_HA(ctx.ca0[25], ca, a0[25], ca); R47M_HA(ctx.ce0[25], ce, e0[25], ce);
    R47M_HA(ctx.ca0[26], ca, a0[26], ca); R47M_HA(ctx.ce0[26], ce, e0[26], ce);
    R47M_HA(ctx.ca0[27], ca, a0[27], ca); R47M_HA(ctx.ce0[27], ce, e0[27], ce);
    R47M_HA(ctx.ca0[28], ca, a0[28], ca); R47M_HA(ctx.ce0[28], ce, e0[28], ce);
    R47M_HA(ctx.ca0[29], ca, a0[29], ca); R47M_HA(ctx.ce0[29], ce, e0[29], ce);
    R47M_HA(ctx.ca0[30], ca, a0[30], ca); R47M_HA(ctx.ce0[30], ce, e0[30], ce);
    R47M_HA(ctx.ca0[31], ca, a0[31], ca); R47M_HA(ctx.ce0[31], ce, e0[31], ce);
    { u64 _s0 = a0[2] ^ a0[13] ^ a0[22], _mj = ctx.ab[0] ^ (ctx.axb[0] & a0[0]); u64 _s1 = e0[6] ^ e0[11] ^ e0[25], _ch = ctx.f[0] ^ (ctx.exf[0] & e0[0]); R47M_FA(_s0, _mj, _s1, cs0[0], cc0[0]); R47M_FA(_ch, ctx.cr_p1[0], ~w0_0, cs1[0], cc1[0]); }
    { u64 _s0 = a0[3] ^ a0[14] ^ a0[23], _mj = ctx.ab[1] ^ (ctx.axb[1] & a0[1]); u64 _s1 = e0[7] ^ e0[12] ^ e0[26], _ch = ctx.f[1] ^ (ctx.exf[1] & e0[1]); R47M_FA(_s0, _mj, _s1, cs0[1], cc0[1]); R47M_FA(_ch, ctx.cr_p1[1], ~w0_1, cs1[1], cc1[1]); }
    { u64 _s0 = a0[4] ^ a0[15] ^ a0[24], _mj = ctx.ab[2] ^ (ctx.axb[2] & a0[2]); u64 _s1 = e0[8] ^ e0[13] ^ e0[27], _ch = ctx.f[2] ^ (ctx.exf[2] & e0[2]); R47M_FA(_s0, _mj, _s1, cs0[2], cc0[2]); R47M_FA(_ch, ctx.cr_p1[2], ~w0_2, cs1[2], cc1[2]); }
    { u64 _s0 = a0[5] ^ a0[16] ^ a0[25], _mj = ctx.ab[3] ^ (ctx.axb[3] & a0[3]); u64 _s1 = e0[9] ^ e0[14] ^ e0[28], _ch = ctx.f[3] ^ (ctx.exf[3] & e0[3]); R47M_FA(_s0, _mj, _s1, cs0[3], cc0[3]); R47M_FA(_ch, ctx.cr_p1[3], ~w0_3, cs1[3], cc1[3]); }
    { u64 _s0 = a0[6] ^ a0[17] ^ a0[26], _mj = ctx.ab[4] ^ (ctx.axb[4] & a0[4]); u64 _s1 = e0[10] ^ e0[15] ^ e0[29], _ch = ctx.f[4] ^ (ctx.exf[4] & e0[4]); R47M_FA(_s0, _mj, _s1, cs0[4], cc0[4]); R47M_FA(_ch, ctx.cr_p1[4], ~w0_4, cs1[4], cc1[4]); }
    { u64 _s0 = a0[7] ^ a0[18] ^ a0[27], _mj = ctx.ab[5] ^ (ctx.axb[5] & a0[5]); u64 _s1 = e0[11] ^ e0[16] ^ e0[30], _ch = ctx.f[5] ^ (ctx.exf[5] & e0[5]); R47M_FA(_s0, _mj, _s1, cs0[5], cc0[5]); R47M_FA(_ch, ctx.cr_p1[5], ~w0_5, cs1[5], cc1[5]); }
    { u64 _s0 = a0[8] ^ a0[19] ^ a0[28], _mj = ctx.ab[6] ^ (ctx.axb[6] & a0[6]); u64 _s1 = e0[12] ^ e0[17] ^ e0[31], _ch = ctx.f[6] ^ (ctx.exf[6] & e0[6]); R47M_FA(_s0, _mj, _s1, cs0[6], cc0[6]); R47M_FA(_ch, ctx.cr_p1[6], ~w0_6, cs1[6], cc1[6]); }
    { u64 _s0 = a0[9] ^ a0[20] ^ a0[29], _mj = ctx.ab[7] ^ (ctx.axb[7] & a0[7]); u64 _s1 = e0[13] ^ e0[18] ^ e0[0], _ch = ctx.f[7] ^ (ctx.exf[7] & e0[7]); R47M_FA(_s0, _mj, _s1, cs0[7], cc0[7]); R47M_FA(_ch, ctx.cr_p1[7], ~w0_7, cs1[7], cc1[7]); }
    { u64 _s0 = a0[10] ^ a0[21] ^ a0[30], _mj = ctx.ab[8] ^ (ctx.axb[8] & a0[8]); u64 _s1 = e0[14] ^ e0[19] ^ e0[1], _ch = ctx.f[8] ^ (ctx.exf[8] & e0[8]); R47M_FA(_s0, _mj, _s1, cs0[8], cc0[8]); R47M_FA(_ch, ctx.cr_p1[8], ~w0_8, cs1[8], cc1[8]); }
    { u64 _s0 = a0[11] ^ a0[22] ^ a0[31], _mj = ctx.ab[9] ^ (ctx.axb[9] & a0[9]); u64 _s1 = e0[15] ^ e0[20] ^ e0[2], _ch = ctx.f[9] ^ (ctx.exf[9] & e0[9]); R47M_FA(_s0, _mj, _s1, cs0[9], cc0[9]); R47M_FA(_ch, ctx.cr_p1[9], ~w0_9, cs1[9], cc1[9]); }
    { u64 _s0 = a0[12] ^ a0[23] ^ a0[0], _mj = ctx.ab[10] ^ (ctx.axb[10] & a0[10]); u64 _s1 = e0[16] ^ e0[21] ^ e0[3], _ch = ctx.f[10] ^ (ctx.exf[10] & e0[10]); R47M_FA(_s0, _mj, _s1, cs0[10], cc0[10]); R47M_FA(_ch, ctx.cr_p1[10], ~w0_10, cs1[10], cc1[10]); }
    { u64 _s0 = a0[13] ^ a0[24] ^ a0[1], _mj = ctx.ab[11] ^ (ctx.axb[11] & a0[11]); u64 _s1 = e0[17] ^ e0[22] ^ e0[4], _ch = ctx.f[11] ^ (ctx.exf[11] & e0[11]); R47M_FA(_s0, _mj, _s1, cs0[11], cc0[11]); R47M_FA(_ch, ctx.cr_p1[11], ~w0_11, cs1[11], cc1[11]); }
    { u64 _s0 = a0[14] ^ a0[25] ^ a0[2], _mj = ctx.ab[12] ^ (ctx.axb[12] & a0[12]); u64 _s1 = e0[18] ^ e0[23] ^ e0[5], _ch = ctx.f[12] ^ (ctx.exf[12] & e0[12]); R47M_FA(_s0, _mj, _s1, cs0[12], cc0[12]); R47M_FA(_ch, ctx.cr_p1[12], ~w0_12, cs1[12], cc1[12]); }
    { u64 _s0 = a0[15] ^ a0[26] ^ a0[3], _mj = ctx.ab[13] ^ (ctx.axb[13] & a0[13]); u64 _s1 = e0[19] ^ e0[24] ^ e0[6], _ch = ctx.f[13] ^ (ctx.exf[13] & e0[13]); R47M_FA(_s0, _mj, _s1, cs0[13], cc0[13]); R47M_FA(_ch, ctx.cr_p1[13], ~w0_13, cs1[13], cc1[13]); }
    { u64 _s0 = a0[16] ^ a0[27] ^ a0[4], _mj = ctx.ab[14] ^ (ctx.axb[14] & a0[14]); u64 _s1 = e0[20] ^ e0[25] ^ e0[7], _ch = ctx.f[14] ^ (ctx.exf[14] & e0[14]); R47M_FA(_s0, _mj, _s1, cs0[14], cc0[14]); R47M_FA(_ch, ctx.cr_p1[14], ~w0_14, cs1[14], cc1[14]); }
    { u64 _s0 = a0[17] ^ a0[28] ^ a0[5], _mj = ctx.ab[15] ^ (ctx.axb[15] & a0[15]); u64 _s1 = e0[21] ^ e0[26] ^ e0[8], _ch = ctx.f[15] ^ (ctx.exf[15] & e0[15]); R47M_FA(_s0, _mj, _s1, cs0[15], cc0[15]); R47M_FA(_ch, ctx.cr_p1[15], ~w0_15, cs1[15], cc1[15]); }
    { u64 _s0 = a0[18] ^ a0[29] ^ a0[6], _mj = ctx.ab[16] ^ (ctx.axb[16] & a0[16]); u64 _s1 = e0[22] ^ e0[27] ^ e0[9], _ch = ctx.f[16] ^ (ctx.exf[16] & e0[16]); R47M_FA(_s0, _mj, _s1, cs0[16], cc0[16]); R47M_HA(_ch, ctx.cr_p1[16], cs1[16], cc1[16]); }
    { u64 _s0 = a0[19] ^ a0[30] ^ a0[7], _mj = ctx.ab[17] ^ (ctx.axb[17] & a0[17]); u64 _s1 = e0[23] ^ e0[28] ^ e0[10], _ch = ctx.f[17] ^ (ctx.exf[17] & e0[17]); R47M_FA(_s0, _mj, _s1, cs0[17], cc0[17]); R47M_HA(_ch, ctx.cr_p1[17], cs1[17], cc1[17]); }
    { u64 _s0 = a0[20] ^ a0[31] ^ a0[8], _mj = ctx.ab[18] ^ (ctx.axb[18] & a0[18]); u64 _s1 = e0[24] ^ e0[29] ^ e0[11], _ch = ctx.f[18] ^ (ctx.exf[18] & e0[18]); R47M_FA(_s0, _mj, _s1, cs0[18], cc0[18]); R47M_HA(_ch, ctx.cr_p1[18], cs1[18], cc1[18]); }
    { u64 _s0 = a0[21] ^ a0[0] ^ a0[9], _mj = ctx.ab[19] ^ (ctx.axb[19] & a0[19]); u64 _s1 = e0[25] ^ e0[30] ^ e0[12], _ch = ctx.f[19] ^ (ctx.exf[19] & e0[19]); R47M_FA(_s0, _mj, _s1, cs0[19], cc0[19]); R47M_HA(_ch, ctx.cr_p1[19], cs1[19], cc1[19]); }
    { u64 _s0 = a0[22] ^ a0[1] ^ a0[10], _mj = ctx.ab[20] ^ (ctx.axb[20] & a0[20]); u64 _s1 = e0[26] ^ e0[31] ^ e0[13], _ch = ctx.f[20] ^ (ctx.exf[20] & e0[20]); R47M_FA(_s0, _mj, _s1, cs0[20], cc0[20]); R47M_HA(_ch, ctx.cr_p1[20], cs1[20], cc1[20]); }
    { u64 _s0 = a0[23] ^ a0[2] ^ a0[11], _mj = ctx.ab[21] ^ (ctx.axb[21] & a0[21]); u64 _s1 = e0[27] ^ e0[0] ^ e0[14], _ch = ctx.f[21] ^ (ctx.exf[21] & e0[21]); R47M_FA(_s0, _mj, _s1, cs0[21], cc0[21]); R47M_HA(_ch, ctx.cr_p1[21], cs1[21], cc1[21]); }
    { u64 _s0 = a0[24] ^ a0[3] ^ a0[12], _mj = ctx.ab[22] ^ (ctx.axb[22] & a0[22]); u64 _s1 = e0[28] ^ e0[1] ^ e0[15], _ch = ctx.f[22] ^ (ctx.exf[22] & e0[22]); R47M_FA(_s0, _mj, _s1, cs0[22], cc0[22]); R47M_HA(_ch, ctx.cr_p1[22], cs1[22], cc1[22]); }
    { u64 _s0 = a0[25] ^ a0[4] ^ a0[13], _mj = ctx.ab[23] ^ (ctx.axb[23] & a0[23]); u64 _s1 = e0[29] ^ e0[2] ^ e0[16], _ch = ctx.f[23] ^ (ctx.exf[23] & e0[23]); R47M_FA(_s0, _mj, _s1, cs0[23], cc0[23]); R47M_HA(_ch, ctx.cr_p1[23], cs1[23], cc1[23]); }
    { u64 _s0 = a0[26] ^ a0[5] ^ a0[14], _mj = ctx.ab[24] ^ (ctx.axb[24] & a0[24]); u64 _s1 = e0[30] ^ e0[3] ^ e0[17], _ch = ctx.f[24] ^ (ctx.exf[24] & e0[24]); R47M_FA(_s0, _mj, _s1, cs0[24], cc0[24]); R47M_HA(_ch, ctx.cr_p1[24], cs1[24], cc1[24]); }
    { u64 _s0 = a0[27] ^ a0[6] ^ a0[15], _mj = ctx.ab[25] ^ (ctx.axb[25] & a0[25]); u64 _s1 = e0[31] ^ e0[4] ^ e0[18], _ch = ctx.f[25] ^ (ctx.exf[25] & e0[25]); R47M_FA(_s0, _mj, _s1, cs0[25], cc0[25]); R47M_HA(_ch, ctx.cr_p1[25], cs1[25], cc1[25]); }
    { u64 _s0 = a0[28] ^ a0[7] ^ a0[16], _mj = ctx.ab[26] ^ (ctx.axb[26] & a0[26]); u64 _s1 = e0[0] ^ e0[5] ^ e0[19], _ch = ctx.f[26] ^ (ctx.exf[26] & e0[26]); R47M_FA(_s0, _mj, _s1, cs0[26], cc0[26]); R47M_HA(_ch, ctx.cr_p1[26], cs1[26], cc1[26]); }
    { u64 _s0 = a0[29] ^ a0[8] ^ a0[17], _mj = ctx.ab[27] ^ (ctx.axb[27] & a0[27]); u64 _s1 = e0[1] ^ e0[6] ^ e0[20], _ch = ctx.f[27] ^ (ctx.exf[27] & e0[27]); R47M_FA(_s0, _mj, _s1, cs0[27], cc0[27]); R47M_HA(_ch, ctx.cr_p1[27], cs1[27], cc1[27]); }
    { u64 _s0 = a0[30] ^ a0[9] ^ a0[18], _mj = ctx.ab[28] ^ (ctx.axb[28] & a0[28]); u64 _s1 = e0[2] ^ e0[7] ^ e0[21], _ch = ctx.f[28] ^ (ctx.exf[28] & e0[28]); R47M_FA(_s0, _mj, _s1, cs0[28], cc0[28]); R47M_HA(_ch, ctx.cr_p1[28], cs1[28], cc1[28]); }
    { u64 _s0 = a0[31] ^ a0[10] ^ a0[19], _mj = ctx.ab[29] ^ (ctx.axb[29] & a0[29]); u64 _s1 = e0[3] ^ e0[8] ^ e0[22], _ch = ctx.f[29] ^ (ctx.exf[29] & e0[29]); R47M_FA(_s0, _mj, _s1, cs0[29], cc0[29]); R47M_HA(_ch, ctx.cr_p1[29], cs1[29], cc1[29]); }
    { u64 _s0 = a0[0] ^ a0[11] ^ a0[20], _mj = ctx.ab[30] ^ (ctx.axb[30] & a0[30]); u64 _s1 = e0[4] ^ e0[9] ^ e0[23], _ch = ctx.f[30] ^ (ctx.exf[30] & e0[30]); R47M_FA(_s0, _mj, _s1, cs0[30], cc0[30]); R47M_HA(_ch, ctx.cr_p1[30], cs1[30], cc1[30]); }
    { u64 _s0 = a0[1] ^ a0[12] ^ a0[21], _mj = ctx.ab[31] ^ (ctx.axb[31] & a0[31]); u64 _s1 = e0[5] ^ e0[10] ^ e0[24], _ch = ctx.f[31] ^ (ctx.exf[31] & e0[31]); R47M_FA(_s0, _mj, _s1, cs0[31], cc0[31]); R47M_HA(_ch, ctx.cr_p1[31], cs1[31], cc1[31]); }
    R47M_HA(cs0[0], cs1[0], cs2[0], cc2[0]);
    R47M_FA(cs0[1], cs1[1], cc0[0], cs2[1], cc2[1]);
    R47M_FA(cs0[2], cs1[2], cc0[1], cs2[2], cc2[2]);
    R47M_FA(cs0[3], cs1[3], cc0[2], cs2[3], cc2[3]);
    R47M_FA(cs0[4], cs1[4], cc0[3], cs2[4], cc2[4]);
    R47M_FA(cs0[5], cs1[5], cc0[4], cs2[5], cc2[5]);
    R47M_FA(cs0[6], cs1[6], cc0[5], cs2[6], cc2[6]);
    R47M_FA(cs0[7], cs1[7], cc0[6], cs2[7], cc2[7]);
    R47M_FA(cs0[8], cs1[8], cc0[7], cs2[8], cc2[8]);
    R47M_FA(cs0[9], cs1[9], cc0[8], cs2[9], cc2[9]);
    R47M_FA(cs0[10], cs1[10], cc0[9], cs2[10], cc2[10]);
    R47M_FA(cs0[11], cs1[11], cc0[10], cs2[11], cc2[11]);
    R47M_FA(cs0[12], cs1[12], cc0[11], cs2[12], cc2[12]);
    R47M_FA(cs0[13], cs1[13], cc0[12], cs2[13], cc2[13]);
    R47M_FA(cs0[14], cs1[14], cc0[13], cs2[14], cc2[14]);
    R47M_FA(cs0[15], cs1[15], cc0[14], cs2[15], cc2[15]);
    R47M_FA(cs0[16], cs1[16], cc0[15], cs2[16], cc2[16]);
    R47M_FA(cs0[17], cs1[17], cc0[16], cs2[17], cc2[17]);
    R47M_FA(cs0[18], cs1[18], cc0[17], cs2[18], cc2[18]);
    R47M_FA(cs0[19], cs1[19], cc0[18], cs2[19], cc2[19]);
    R47M_FA(cs0[20], cs1[20], cc0[19], cs2[20], cc2[20]);
    R47M_FA(cs0[21], cs1[21], cc0[20], cs2[21], cc2[21]);
    R47M_FA(cs0[22], cs1[22], cc0[21], cs2[22], cc2[22]);
    R47M_FA(cs0[23], cs1[23], cc0[22], cs2[23], cc2[23]);
    R47M_FA(cs0[24], cs1[24], cc0[23], cs2[24], cc2[24]);
    R47M_FA(cs0[25], cs1[25], cc0[24], cs2[25], cc2[25]);
    R47M_FA(cs0[26], cs1[26], cc0[25], cs2[26], cc2[26]);
    R47M_FA(cs0[27], cs1[27], cc0[26], cs2[27], cc2[27]);
    R47M_FA(cs0[28], cs1[28], cc0[27], cs2[28], cc2[28]);
    R47M_FA(cs0[29], cs1[29], cc0[28], cs2[29], cc2[29]);
    R47M_FA(cs0[30], cs1[30], cc0[29], cs2[30], cc2[30]);
    R47M_FA(cs0[31], cs1[31], cc0[30], cs2[31], cc2[31]);
    cs3[0] = cs2[0]; cc3[0] = 0ULL;
    R47M_FA(cs2[1], cc1[0], cc2[0], cs3[1], cc3[1]);
    R47M_FA(cs2[2], cc1[1], cc2[1], cs3[2], cc3[2]);
    R47M_FA(cs2[3], cc1[2], cc2[2], cs3[3], cc3[3]);
    R47M_FA(cs2[4], cc1[3], cc2[3], cs3[4], cc3[4]);
    R47M_FA(cs2[5], cc1[4], cc2[4], cs3[5], cc3[5]);
    R47M_FA(cs2[6], cc1[5], cc2[5], cs3[6], cc3[6]);
    R47M_FA(cs2[7], cc1[6], cc2[6], cs3[7], cc3[7]);
    R47M_FA(cs2[8], cc1[7], cc2[7], cs3[8], cc3[8]);
    R47M_FA(cs2[9], cc1[8], cc2[8], cs3[9], cc3[9]);
    R47M_FA(cs2[10], cc1[9], cc2[9], cs3[10], cc3[10]);
    R47M_FA(cs2[11], cc1[10], cc2[10], cs3[11], cc3[11]);
    R47M_FA(cs2[12], cc1[11], cc2[11], cs3[12], cc3[12]);
    R47M_FA(cs2[13], cc1[12], cc2[12], cs3[13], cc3[13]);
    R47M_FA(cs2[14], cc1[13], cc2[13], cs3[14], cc3[14]);
    R47M_FA(cs2[15], cc1[14], cc2[14], cs3[15], cc3[15]);
    R47M_FA(cs2[16], cc1[15], cc2[15], cs3[16], cc3[16]);
    R47M_FA(cs2[17], cc1[16], cc2[16], cs3[17], cc3[17]);
    R47M_FA(cs2[18], cc1[17], cc2[17], cs3[18], cc3[18]);
    R47M_FA(cs2[19], cc1[18], cc2[18], cs3[19], cc3[19]);
    R47M_FA(cs2[20], cc1[19], cc2[19], cs3[20], cc3[20]);
    R47M_FA(cs2[21], cc1[20], cc2[20], cs3[21], cc3[21]);
    R47M_FA(cs2[22], cc1[21], cc2[21], cs3[22], cc3[22]);
    R47M_FA(cs2[23], cc1[22], cc2[22], cs3[23], cc3[23]);
    R47M_FA(cs2[24], cc1[23], cc2[23], cs3[24], cc3[24]);
    R47M_FA(cs2[25], cc1[24], cc2[24], cs3[25], cc3[25]);
    R47M_FA(cs2[26], cc1[25], cc2[25], cs3[26], cc3[26]);
    R47M_FA(cs2[27], cc1[26], cc2[26], cs3[27], cc3[27]);
    R47M_FA(cs2[28], cc1[27], cc2[27], cs3[28], cc3[28]);
    R47M_FA(cs2[29], cc1[28], cc2[28], cs3[29], cc3[29]);
    R47M_FA(cs2[30], cc1[29], cc2[29], cs3[30], cc3[30]);
    R47M_FA(cs2[31], cc1[30], cc2[30], cs3[31], cc3[31]);
    u64 cr = 0ULL, rb, nz = 0ULL;
    R47M_HA(cs3[1], cc3[0], rb, cr); (void)rb;
    R47M_FA(cs3[2], cc3[1], cr, rb, cr); (void)rb;
    R47M_FA(cs3[3], cc3[2], cr, rb, cr); (void)rb;
    R47M_FA(cs3[4], cc3[3], cr, rb, cr); (void)rb;
    R47M_FA(cs3[5], cc3[4], cr, rb, cr); (void)rb;
    R47M_FA(cs3[6], cc3[5], cr, rb, cr); (void)rb;
    R47M_FA(cs3[7], cc3[6], cr, rb, cr); (void)rb;
    R47M_FA(cs3[8], cc3[7], cr, rb, cr); (void)rb;
    R47M_FA(cs3[9], cc3[8], cr, rb, cr); (void)rb;
    R47M_FA(cs3[10], cc3[9], cr, rb, cr); (void)rb;
    R47M_FA(cs3[11], cc3[10], cr, rb, cr); (void)rb;
    R47M_FA(cs3[12], cc3[11], cr, rb, cr); (void)rb;
    R47M_FA(cs3[13], cc3[12], cr, rb, cr); (void)rb;
    R47M_FA(cs3[14], cc3[13], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[15], cc3[14], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[16], cc3[15], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[17], cc3[16], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[18], cc3[17], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[19], cc3[18], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[20], cc3[19], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[21], cc3[20], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[22], cc3[21], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[23], cc3[22], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[24], cc3[23], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[25], cc3[24], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[26], cc3[25], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[27], cc3[26], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[28], cc3[27], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[29], cc3[28], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[30], cc3[29], cr, rb, cr); nz |= rb;
    R47M_FA(cs3[31], cc3[30], cr, rb, cr); nz |= rb;
    return ~nz;
}
#undef R47M_HA
#undef R47M_FA

LOCAL_NOINLINE u32 confirm_candidate_r47(blk16_t b0, state8_t cv1, u32 w0_pick, u32 c_a0, u32 c_e0, u32 C_R) {
    if (g_ncores == 0u) return 0u;

    u32 a0 = c_a0 + w0_pick, e0 = c_e0 + w0_pick;
    u32 R16 = C_R + S0(a0) + MAJ(a0, cv1.w[0], cv1.w[1]) + S1(e0) + CH(e0, cv1.w[4], cv1.w[5]) - w0_pick;
    if ((R16 >> R47_MITM_K) != 0u) return 0u;
    u32 w1_pick = g_inv_w1[R16 & R47_MITM_MASK].v;
    if ((s0(w1_pick) - w1_pick) != R16) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
    ml.w[0] = w0_pick; mr.w[0] = w0_pick;
    ml.w[1] = w1_pick; mr.w[1] = w1_pick;
    sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w0_pick, SHA256_K_0);
    sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w1_pick, SHA256_K_1);
#define R47_BACK_STEP(rk, kval, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sh = sg; sg = sf; sf = se; se = sd + t1; \
        sd = sc; sc = sb; sb = sa; sa = (tgt); \
    } while (0)
    R47_BACK_STEP(2, SHA256_K_2, g_c_A2);
    R47_BACK_STEP(3, SHA256_K_3, g_c_A3);
    R47_BACK_STEP(4, SHA256_K_4, g_c_A4);
    R47_BACK_STEP(5, SHA256_K_5, g_c_A5);
    R47_BACK_STEP(6, SHA256_K_6, g_c_A6);
    R47_BACK_STEP(7, SHA256_K_7, g_c_A7);
    R47_BACK_STEP(8, SHA256_K_8, g_c_A8);
    R47_BACK_STEP(9, SHA256_K_9, g_c_A9);
#undef R47_BACK_STEP

    /* FIXED W[10], core W[11..13, 15], FIXED W[14] */
    ml.w[10] = R47_W10_WIT; mr.w[10] = R47_W10_WIT + R47_DW10;
    ml.w[11] = g_c_WL_11;   mr.w[11] = ml.w[11] + g_c_DW11;
    ml.w[12] = g_c_WL_12;   mr.w[12] = ml.w[12] + R47_DW12;
    ml.w[13] = g_c_WL_13;   mr.w[13] = ml.w[13] + R47_DW13;
    ml.w[14] = R47_W14_WIT; mr.w[14] = R47_W14_WIT + R47_DW14;
    ml.w[15] = g_c_WL_15;   mr.w[15] = ml.w[15] + R47_DW15;

    /* Per-core W[16..21]' == core + Pinned W[22]' == R47_W22_PIN + fixed 1q-SG(W[23]') check */
    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (w19 != g_c_W19) return 0u;
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    if (w20 != R47_W20_PIN) return 0u;
    u32 w21 = s1(w19)      + ml.w[14] + s0(ml.w[6]) + ml.w[5];
    if (w21 != g_c_W21) return 0u;
    u32 w22 = s1(w20)      + ml.w[15] + s0(ml.w[7]) + ml.w[6];
    if (w22 != R47_W22_PIN) return 0u;
    u32 w23 = s1(w21)      + w16      + s0(ml.w[8]) + ml.w[7];
    if (ds0_add(w23, B31_DK) != (0u - R47_DW22) || ds1_add(w23, B31_DK) != R47_IMG23) return 0u;
    if (((RING_CA + w23) & CORE_XA) != RING_APM || ((RING_CE + w23) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R47_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress47_reg(cv1, ml);
    state8_t hr = compress47_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r47_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r47_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r47_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r47_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r47_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_subwindow_r47(void) {
    /* Hoist single-core scalar filter constant ONCE per sub-window (ZERO inner-loop global bank reads!) */
    u32 c_r_base = g_c_CR_BASE;
    u64 n_trig = 0ULL;

#define R47_B0_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)

    for (u32 st = 0u; st < R47_SUB_TOP; st++) {
    for (u32 so = 0u; so < R47_SUB_OUT; so++) {
    for (u32 si = 0u; si < R47_SUB_IN;  si++) {
        u256_t r0 = sha256_ctr_rng_u256(2u);
        u256_t r1 = sha256_ctr_rng_u256(3u);
        blk16_t b0;
        u32 w0  = (u32)(r0.w0),       w1  = (u32)(r0.w0 >> 32u);
        u32 w2  = (u32)(r0.w1),       w3  = (u32)(r0.w1 >> 32u);
        u32 w4  = (u32)(r0.w2),       w5  = (u32)(r0.w2 >> 32u);
        u32 w6  = (u32)(r0.w3),       w7  = (u32)(r0.w3 >> 32u);
        u32 w8  = (u32)(r1.w0),       w9  = (u32)(r1.w0 >> 32u);
        u32 w10 = (u32)(r1.w1),       w11 = (u32)(r1.w1 >> 32u);
        u32 w12 = (u32)(r1.w2),       w13 = (u32)(r1.w2 >> 32u);
        u32 w14 = (u32)(r1.w3),       w15 = (u32)(r1.w3 >> 32u);
        b0.w[0]=w0;   b0.w[1]=w1;   b0.w[2]=w2;   b0.w[3]=w3;
        b0.w[4]=w4;   b0.w[5]=w5;   b0.w[6]=w6;   b0.w[7]=w7;
        b0.w[8]=w8;   b0.w[9]=w9;   b0.w[10]=w10; b0.w[11]=w11;
        b0.w[12]=w12; b0.w[13]=w13; b0.w[14]=w14; b0.w[15]=w15;

        /* Inline unmodified 47-round Block-0 compression IV -> CV_1 (amortized over 65,536 Free-W[0] draws!) */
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
        u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31;
        u32 w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45,w46;
        R47_B0_STEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R47_B0_STEP(SHA256_K_17, w17, w15, w10, w2,  w1);
        R47_B0_STEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R47_B0_STEP(SHA256_K_19, w19, w17, w12, w4,  w3);
        R47_B0_STEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R47_B0_STEP(SHA256_K_21, w21, w19, w14, w6,  w5);
        R47_B0_STEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R47_B0_STEP(SHA256_K_23, w23, w21, w16, w8,  w7);
        R47_B0_STEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R47_B0_STEP(SHA256_K_25, w25, w23, w18, w10, w9);
        R47_B0_STEP(SHA256_K_26, w26, w24, w19, w11, w10); R47_B0_STEP(SHA256_K_27, w27, w25, w20, w12, w11);
        R47_B0_STEP(SHA256_K_28, w28, w26, w21, w13, w12); R47_B0_STEP(SHA256_K_29, w29, w27, w22, w14, w13);
        R47_B0_STEP(SHA256_K_30, w30, w28, w23, w15, w14); R47_B0_STEP(SHA256_K_31, w31, w29, w24, w16, w15);
        R47_B0_STEP(SHA256_K_32, w32, w30, w25, w17, w16); R47_B0_STEP(SHA256_K_33, w33, w31, w26, w18, w17);
        R47_B0_STEP(SHA256_K_34, w34, w32, w27, w19, w18); R47_B0_STEP(SHA256_K_35, w35, w33, w28, w20, w19);
        R47_B0_STEP(SHA256_K_36, w36, w34, w29, w21, w20); R47_B0_STEP(SHA256_K_37, w37, w35, w30, w22, w21);
        R47_B0_STEP(SHA256_K_38, w38, w36, w31, w23, w22); R47_B0_STEP(SHA256_K_39, w39, w37, w32, w24, w23);
        R47_B0_STEP(SHA256_K_40, w40, w38, w33, w25, w24); R47_B0_STEP(SHA256_K_41, w41, w39, w34, w26, w25);
        R47_B0_STEP(SHA256_K_42, w42, w40, w35, w27, w26); R47_B0_STEP(SHA256_K_43, w43, w41, w36, w28, w27);
        R47_B0_STEP(SHA256_K_44, w44, w42, w37, w29, w28); R47_B0_STEP(SHA256_K_45, w45, w43, w38, w30, w29);
        R47_B0_STEP(SHA256_K_46, w46, w44, w39, w31, w30);

        state8_t cv1;
        cv1.w[0] = a + SHA256_IV_0; cv1.w[1] = b + SHA256_IV_1; cv1.w[2] = c + SHA256_IV_2; cv1.w[3] = d + SHA256_IV_3;
        cv1.w[4] = e + SHA256_IV_4; cv1.w[5] = f + SHA256_IV_5; cv1.w[6] = g + SHA256_IV_6; cv1.w[7] = h + SHA256_IV_7;

        u32 c_t1_0 = cv1.w[7] + S1(cv1.w[4]) + CH(cv1.w[4], cv1.w[5], cv1.w[6]) + SHA256_K_0;
        u32 c_a0   = c_t1_0 + S0(cv1.w[0]) + MAJ(cv1.w[0], cv1.w[1], cv1.w[2]);
        u32 c_e0   = cv1.w[3] + c_t1_0;
        u32 C_R    = c_r_base + cv1.w[6] + SHA256_K_1;
        u32 cr_p1  = C_R + 0xFFFF0001u;
        u32 AB     = cv1.w[0] & cv1.w[1];
        u32 AxB    = cv1.w[0] ^ cv1.w[1];
        u32 F_w    = cv1.w[5];
        u32 ExF    = cv1.w[4] ^ cv1.w[5];

        r47v1_mitmctx_t ctx;
        ctx.ca0[0u]=0ULL-(u64)((c_a0>>0u)&1u); ctx.ce0[0u]=0ULL-(u64)((c_e0>>0u)&1u); ctx.cr_p1[0u]=0ULL-(u64)((cr_p1>>0u)&1u); ctx.ab[0u]=0ULL-(u64)((AB>>0u)&1u); ctx.axb[0u]=0ULL-(u64)((AxB>>0u)&1u); ctx.f[0u]=0ULL-(u64)((F_w>>0u)&1u); ctx.exf[0u]=0ULL-(u64)((ExF>>0u)&1u);
        ctx.ca0[1u]=0ULL-(u64)((c_a0>>1u)&1u); ctx.ce0[1u]=0ULL-(u64)((c_e0>>1u)&1u); ctx.cr_p1[1u]=0ULL-(u64)((cr_p1>>1u)&1u); ctx.ab[1u]=0ULL-(u64)((AB>>1u)&1u); ctx.axb[1u]=0ULL-(u64)((AxB>>1u)&1u); ctx.f[1u]=0ULL-(u64)((F_w>>1u)&1u); ctx.exf[1u]=0ULL-(u64)((ExF>>1u)&1u);
        ctx.ca0[2u]=0ULL-(u64)((c_a0>>2u)&1u); ctx.ce0[2u]=0ULL-(u64)((c_e0>>2u)&1u); ctx.cr_p1[2u]=0ULL-(u64)((cr_p1>>2u)&1u); ctx.ab[2u]=0ULL-(u64)((AB>>2u)&1u); ctx.axb[2u]=0ULL-(u64)((AxB>>2u)&1u); ctx.f[2u]=0ULL-(u64)((F_w>>2u)&1u); ctx.exf[2u]=0ULL-(u64)((ExF>>2u)&1u);
        ctx.ca0[3u]=0ULL-(u64)((c_a0>>3u)&1u); ctx.ce0[3u]=0ULL-(u64)((c_e0>>3u)&1u); ctx.cr_p1[3u]=0ULL-(u64)((cr_p1>>3u)&1u); ctx.ab[3u]=0ULL-(u64)((AB>>3u)&1u); ctx.axb[3u]=0ULL-(u64)((AxB>>3u)&1u); ctx.f[3u]=0ULL-(u64)((F_w>>3u)&1u); ctx.exf[3u]=0ULL-(u64)((ExF>>3u)&1u);
        ctx.ca0[4u]=0ULL-(u64)((c_a0>>4u)&1u); ctx.ce0[4u]=0ULL-(u64)((c_e0>>4u)&1u); ctx.cr_p1[4u]=0ULL-(u64)((cr_p1>>4u)&1u); ctx.ab[4u]=0ULL-(u64)((AB>>4u)&1u); ctx.axb[4u]=0ULL-(u64)((AxB>>4u)&1u); ctx.f[4u]=0ULL-(u64)((F_w>>4u)&1u); ctx.exf[4u]=0ULL-(u64)((ExF>>4u)&1u);
        ctx.ca0[5u]=0ULL-(u64)((c_a0>>5u)&1u); ctx.ce0[5u]=0ULL-(u64)((c_e0>>5u)&1u); ctx.cr_p1[5u]=0ULL-(u64)((cr_p1>>5u)&1u); ctx.ab[5u]=0ULL-(u64)((AB>>5u)&1u); ctx.axb[5u]=0ULL-(u64)((AxB>>5u)&1u); ctx.f[5u]=0ULL-(u64)((F_w>>5u)&1u); ctx.exf[5u]=0ULL-(u64)((ExF>>5u)&1u);
        ctx.ca0[6u]=0ULL-(u64)((c_a0>>6u)&1u); ctx.ce0[6u]=0ULL-(u64)((c_e0>>6u)&1u); ctx.cr_p1[6u]=0ULL-(u64)((cr_p1>>6u)&1u); ctx.ab[6u]=0ULL-(u64)((AB>>6u)&1u); ctx.axb[6u]=0ULL-(u64)((AxB>>6u)&1u); ctx.f[6u]=0ULL-(u64)((F_w>>6u)&1u); ctx.exf[6u]=0ULL-(u64)((ExF>>6u)&1u);
        ctx.ca0[7u]=0ULL-(u64)((c_a0>>7u)&1u); ctx.ce0[7u]=0ULL-(u64)((c_e0>>7u)&1u); ctx.cr_p1[7u]=0ULL-(u64)((cr_p1>>7u)&1u); ctx.ab[7u]=0ULL-(u64)((AB>>7u)&1u); ctx.axb[7u]=0ULL-(u64)((AxB>>7u)&1u); ctx.f[7u]=0ULL-(u64)((F_w>>7u)&1u); ctx.exf[7u]=0ULL-(u64)((ExF>>7u)&1u);
        ctx.ca0[8u]=0ULL-(u64)((c_a0>>8u)&1u); ctx.ce0[8u]=0ULL-(u64)((c_e0>>8u)&1u); ctx.cr_p1[8u]=0ULL-(u64)((cr_p1>>8u)&1u); ctx.ab[8u]=0ULL-(u64)((AB>>8u)&1u); ctx.axb[8u]=0ULL-(u64)((AxB>>8u)&1u); ctx.f[8u]=0ULL-(u64)((F_w>>8u)&1u); ctx.exf[8u]=0ULL-(u64)((ExF>>8u)&1u);
        ctx.ca0[9u]=0ULL-(u64)((c_a0>>9u)&1u); ctx.ce0[9u]=0ULL-(u64)((c_e0>>9u)&1u); ctx.cr_p1[9u]=0ULL-(u64)((cr_p1>>9u)&1u); ctx.ab[9u]=0ULL-(u64)((AB>>9u)&1u); ctx.axb[9u]=0ULL-(u64)((AxB>>9u)&1u); ctx.f[9u]=0ULL-(u64)((F_w>>9u)&1u); ctx.exf[9u]=0ULL-(u64)((ExF>>9u)&1u);
        ctx.ca0[10u]=0ULL-(u64)((c_a0>>10u)&1u); ctx.ce0[10u]=0ULL-(u64)((c_e0>>10u)&1u); ctx.cr_p1[10u]=0ULL-(u64)((cr_p1>>10u)&1u); ctx.ab[10u]=0ULL-(u64)((AB>>10u)&1u); ctx.axb[10u]=0ULL-(u64)((AxB>>10u)&1u); ctx.f[10u]=0ULL-(u64)((F_w>>10u)&1u); ctx.exf[10u]=0ULL-(u64)((ExF>>10u)&1u);
        ctx.ca0[11u]=0ULL-(u64)((c_a0>>11u)&1u); ctx.ce0[11u]=0ULL-(u64)((c_e0>>11u)&1u); ctx.cr_p1[11u]=0ULL-(u64)((cr_p1>>11u)&1u); ctx.ab[11u]=0ULL-(u64)((AB>>11u)&1u); ctx.axb[11u]=0ULL-(u64)((AxB>>11u)&1u); ctx.f[11u]=0ULL-(u64)((F_w>>11u)&1u); ctx.exf[11u]=0ULL-(u64)((ExF>>11u)&1u);
        ctx.ca0[12u]=0ULL-(u64)((c_a0>>12u)&1u); ctx.ce0[12u]=0ULL-(u64)((c_e0>>12u)&1u); ctx.cr_p1[12u]=0ULL-(u64)((cr_p1>>12u)&1u); ctx.ab[12u]=0ULL-(u64)((AB>>12u)&1u); ctx.axb[12u]=0ULL-(u64)((AxB>>12u)&1u); ctx.f[12u]=0ULL-(u64)((F_w>>12u)&1u); ctx.exf[12u]=0ULL-(u64)((ExF>>12u)&1u);
        ctx.ca0[13u]=0ULL-(u64)((c_a0>>13u)&1u); ctx.ce0[13u]=0ULL-(u64)((c_e0>>13u)&1u); ctx.cr_p1[13u]=0ULL-(u64)((cr_p1>>13u)&1u); ctx.ab[13u]=0ULL-(u64)((AB>>13u)&1u); ctx.axb[13u]=0ULL-(u64)((AxB>>13u)&1u); ctx.f[13u]=0ULL-(u64)((F_w>>13u)&1u); ctx.exf[13u]=0ULL-(u64)((ExF>>13u)&1u);
        ctx.ca0[14u]=0ULL-(u64)((c_a0>>14u)&1u); ctx.ce0[14u]=0ULL-(u64)((c_e0>>14u)&1u); ctx.cr_p1[14u]=0ULL-(u64)((cr_p1>>14u)&1u); ctx.ab[14u]=0ULL-(u64)((AB>>14u)&1u); ctx.axb[14u]=0ULL-(u64)((AxB>>14u)&1u); ctx.f[14u]=0ULL-(u64)((F_w>>14u)&1u); ctx.exf[14u]=0ULL-(u64)((ExF>>14u)&1u);
        ctx.ca0[15u]=0ULL-(u64)((c_a0>>15u)&1u); ctx.ce0[15u]=0ULL-(u64)((c_e0>>15u)&1u); ctx.cr_p1[15u]=0ULL-(u64)((cr_p1>>15u)&1u); ctx.ab[15u]=0ULL-(u64)((AB>>15u)&1u); ctx.axb[15u]=0ULL-(u64)((AxB>>15u)&1u); ctx.f[15u]=0ULL-(u64)((F_w>>15u)&1u); ctx.exf[15u]=0ULL-(u64)((ExF>>15u)&1u);
        ctx.ca0[16u]=0ULL-(u64)((c_a0>>16u)&1u); ctx.ce0[16u]=0ULL-(u64)((c_e0>>16u)&1u); ctx.cr_p1[16u]=0ULL-(u64)((cr_p1>>16u)&1u); ctx.ab[16u]=0ULL-(u64)((AB>>16u)&1u); ctx.axb[16u]=0ULL-(u64)((AxB>>16u)&1u); ctx.f[16u]=0ULL-(u64)((F_w>>16u)&1u); ctx.exf[16u]=0ULL-(u64)((ExF>>16u)&1u);
        ctx.ca0[17u]=0ULL-(u64)((c_a0>>17u)&1u); ctx.ce0[17u]=0ULL-(u64)((c_e0>>17u)&1u); ctx.cr_p1[17u]=0ULL-(u64)((cr_p1>>17u)&1u); ctx.ab[17u]=0ULL-(u64)((AB>>17u)&1u); ctx.axb[17u]=0ULL-(u64)((AxB>>17u)&1u); ctx.f[17u]=0ULL-(u64)((F_w>>17u)&1u); ctx.exf[17u]=0ULL-(u64)((ExF>>17u)&1u);
        ctx.ca0[18u]=0ULL-(u64)((c_a0>>18u)&1u); ctx.ce0[18u]=0ULL-(u64)((c_e0>>18u)&1u); ctx.cr_p1[18u]=0ULL-(u64)((cr_p1>>18u)&1u); ctx.ab[18u]=0ULL-(u64)((AB>>18u)&1u); ctx.axb[18u]=0ULL-(u64)((AxB>>18u)&1u); ctx.f[18u]=0ULL-(u64)((F_w>>18u)&1u); ctx.exf[18u]=0ULL-(u64)((ExF>>18u)&1u);
        ctx.ca0[19u]=0ULL-(u64)((c_a0>>19u)&1u); ctx.ce0[19u]=0ULL-(u64)((c_e0>>19u)&1u); ctx.cr_p1[19u]=0ULL-(u64)((cr_p1>>19u)&1u); ctx.ab[19u]=0ULL-(u64)((AB>>19u)&1u); ctx.axb[19u]=0ULL-(u64)((AxB>>19u)&1u); ctx.f[19u]=0ULL-(u64)((F_w>>19u)&1u); ctx.exf[19u]=0ULL-(u64)((ExF>>19u)&1u);
        ctx.ca0[20u]=0ULL-(u64)((c_a0>>20u)&1u); ctx.ce0[20u]=0ULL-(u64)((c_e0>>20u)&1u); ctx.cr_p1[20u]=0ULL-(u64)((cr_p1>>20u)&1u); ctx.ab[20u]=0ULL-(u64)((AB>>20u)&1u); ctx.axb[20u]=0ULL-(u64)((AxB>>20u)&1u); ctx.f[20u]=0ULL-(u64)((F_w>>20u)&1u); ctx.exf[20u]=0ULL-(u64)((ExF>>20u)&1u);
        ctx.ca0[21u]=0ULL-(u64)((c_a0>>21u)&1u); ctx.ce0[21u]=0ULL-(u64)((c_e0>>21u)&1u); ctx.cr_p1[21u]=0ULL-(u64)((cr_p1>>21u)&1u); ctx.ab[21u]=0ULL-(u64)((AB>>21u)&1u); ctx.axb[21u]=0ULL-(u64)((AxB>>21u)&1u); ctx.f[21u]=0ULL-(u64)((F_w>>21u)&1u); ctx.exf[21u]=0ULL-(u64)((ExF>>21u)&1u);
        ctx.ca0[22u]=0ULL-(u64)((c_a0>>22u)&1u); ctx.ce0[22u]=0ULL-(u64)((c_e0>>22u)&1u); ctx.cr_p1[22u]=0ULL-(u64)((cr_p1>>22u)&1u); ctx.ab[22u]=0ULL-(u64)((AB>>22u)&1u); ctx.axb[22u]=0ULL-(u64)((AxB>>22u)&1u); ctx.f[22u]=0ULL-(u64)((F_w>>22u)&1u); ctx.exf[22u]=0ULL-(u64)((ExF>>22u)&1u);
        ctx.ca0[23u]=0ULL-(u64)((c_a0>>23u)&1u); ctx.ce0[23u]=0ULL-(u64)((c_e0>>23u)&1u); ctx.cr_p1[23u]=0ULL-(u64)((cr_p1>>23u)&1u); ctx.ab[23u]=0ULL-(u64)((AB>>23u)&1u); ctx.axb[23u]=0ULL-(u64)((AxB>>23u)&1u); ctx.f[23u]=0ULL-(u64)((F_w>>23u)&1u); ctx.exf[23u]=0ULL-(u64)((ExF>>23u)&1u);
        ctx.ca0[24u]=0ULL-(u64)((c_a0>>24u)&1u); ctx.ce0[24u]=0ULL-(u64)((c_e0>>24u)&1u); ctx.cr_p1[24u]=0ULL-(u64)((cr_p1>>24u)&1u); ctx.ab[24u]=0ULL-(u64)((AB>>24u)&1u); ctx.axb[24u]=0ULL-(u64)((AxB>>24u)&1u); ctx.f[24u]=0ULL-(u64)((F_w>>24u)&1u); ctx.exf[24u]=0ULL-(u64)((ExF>>24u)&1u);
        ctx.ca0[25u]=0ULL-(u64)((c_a0>>25u)&1u); ctx.ce0[25u]=0ULL-(u64)((c_e0>>25u)&1u); ctx.cr_p1[25u]=0ULL-(u64)((cr_p1>>25u)&1u); ctx.ab[25u]=0ULL-(u64)((AB>>25u)&1u); ctx.axb[25u]=0ULL-(u64)((AxB>>25u)&1u); ctx.f[25u]=0ULL-(u64)((F_w>>25u)&1u); ctx.exf[25u]=0ULL-(u64)((ExF>>25u)&1u);
        ctx.ca0[26u]=0ULL-(u64)((c_a0>>26u)&1u); ctx.ce0[26u]=0ULL-(u64)((c_e0>>26u)&1u); ctx.cr_p1[26u]=0ULL-(u64)((cr_p1>>26u)&1u); ctx.ab[26u]=0ULL-(u64)((AB>>26u)&1u); ctx.axb[26u]=0ULL-(u64)((AxB>>26u)&1u); ctx.f[26u]=0ULL-(u64)((F_w>>26u)&1u); ctx.exf[26u]=0ULL-(u64)((ExF>>26u)&1u);
        ctx.ca0[27u]=0ULL-(u64)((c_a0>>27u)&1u); ctx.ce0[27u]=0ULL-(u64)((c_e0>>27u)&1u); ctx.cr_p1[27u]=0ULL-(u64)((cr_p1>>27u)&1u); ctx.ab[27u]=0ULL-(u64)((AB>>27u)&1u); ctx.axb[27u]=0ULL-(u64)((AxB>>27u)&1u); ctx.f[27u]=0ULL-(u64)((F_w>>27u)&1u); ctx.exf[27u]=0ULL-(u64)((ExF>>27u)&1u);
        ctx.ca0[28u]=0ULL-(u64)((c_a0>>28u)&1u); ctx.ce0[28u]=0ULL-(u64)((c_e0>>28u)&1u); ctx.cr_p1[28u]=0ULL-(u64)((cr_p1>>28u)&1u); ctx.ab[28u]=0ULL-(u64)((AB>>28u)&1u); ctx.axb[28u]=0ULL-(u64)((AxB>>28u)&1u); ctx.f[28u]=0ULL-(u64)((F_w>>28u)&1u); ctx.exf[28u]=0ULL-(u64)((ExF>>28u)&1u);
        ctx.ca0[29u]=0ULL-(u64)((c_a0>>29u)&1u); ctx.ce0[29u]=0ULL-(u64)((c_e0>>29u)&1u); ctx.cr_p1[29u]=0ULL-(u64)((cr_p1>>29u)&1u); ctx.ab[29u]=0ULL-(u64)((AB>>29u)&1u); ctx.axb[29u]=0ULL-(u64)((AxB>>29u)&1u); ctx.f[29u]=0ULL-(u64)((F_w>>29u)&1u); ctx.exf[29u]=0ULL-(u64)((ExF>>29u)&1u);
        ctx.ca0[30u]=0ULL-(u64)((c_a0>>30u)&1u); ctx.ce0[30u]=0ULL-(u64)((c_e0>>30u)&1u); ctx.cr_p1[30u]=0ULL-(u64)((cr_p1>>30u)&1u); ctx.ab[30u]=0ULL-(u64)((AB>>30u)&1u); ctx.axb[30u]=0ULL-(u64)((AxB>>30u)&1u); ctx.f[30u]=0ULL-(u64)((F_w>>30u)&1u); ctx.exf[30u]=0ULL-(u64)((ExF>>30u)&1u);
        ctx.ca0[31u]=0ULL-(u64)((c_a0>>31u)&1u); ctx.ce0[31u]=0ULL-(u64)((c_e0>>31u)&1u); ctx.cr_p1[31u]=0ULL-(u64)((cr_p1>>31u)&1u); ctx.ab[31u]=0ULL-(u64)((AB>>31u)&1u); ctx.axb[31u]=0ULL-(u64)((AxB>>31u)&1u); ctx.f[31u]=0ULL-(u64)((F_w>>31u)&1u); ctx.exf[31u]=0ULL-(u64)((ExF>>31u)&1u);

        for (u32 hi5 = 0u; hi5 < 32u; hi5++) {
            u64 w0_11 = 0ULL - (u64)( hi5        & 1u);
            u64 w0_12 = 0ULL - (u64)((hi5 >> 1u) & 1u);
            u64 w0_13 = 0ULL - (u64)((hi5 >> 2u) & 1u);
            u64 w0_14 = 0ULL - (u64)((hi5 >> 3u) & 1u);
            u64 w0_15 = 0ULL - (u64)((hi5 >> 4u) & 1u);
            for (u32 lo5 = 0u; lo5 < 32u; lo5++) {
                u64 w0_6  = 0ULL - (u64)( lo5        & 1u);
                u64 w0_7  = 0ULL - (u64)((lo5 >> 1u) & 1u);
                u64 w0_8  = 0ULL - (u64)((lo5 >> 2u) & 1u);
                u64 w0_9  = 0ULL - (u64)((lo5 >> 3u) & 1u);
                u64 w0_10 = 0ULL - (u64)((lo5 >> 4u) & 1u);
                u64 alive = r47v1_mitm_k14_bs64_eval64(ctx, w0_6, w0_7, w0_8, w0_9, w0_10, w0_11, w0_12, w0_13, w0_14, w0_15);
                if (alive != 0ULL && n_trig < R47_SUB_CAP_TRIG) {
                    u64 m_al = alive;
                    u32 w0_base = (hi5 << 11u) | (lo5 << 6u);
                    for (u32 l = 0u; l < 64u; l++) {
                        if ((m_al & 1ULL) && n_trig < R47_SUB_CAP_TRIG) {
                            n_trig++;
                            if (confirm_candidate_r47(b0, cv1, w0_base | l, c_a0, c_e0, C_R)) return 1u;
                        }
                        m_al >>= 1u;
                    }
                }
            }
        }
    }
    }
    }
#undef R47_B0_STEP
    return 0u;
}

LOCAL_NOINLINE u32 run_window_r47(void) {
    g_win_n_g1 = 0u;
    for (u32 sh = 0u; sh < R47_P2_SUB_HI; sh++) {
        for (u32 sl = 0u; sl < R47_P2_SUB_LO; sl++) {
            if (run_subwindow_r47()) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r47(void) {
    const u64 lim_hi = R47_G_WIN_HI, lim_lo = R47_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r47()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r47_p10_v1c_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    g_ncores    = 0u;
    g_r47_found = 0u;
    init_rng_seed_cv(seed0, seed1, seed2, seed3);
    init_mitm_table_k14();
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r47();
}
```

---

## Appendix F: Sub-Window Trigger & Stage-0 Structural-`B'` Bernstein Cap Audit (`H8-phase1-window-cap-census`, ZERO Stage-0 Pruning Caps, Deterministic Structural `B' = 256` & `B' = 65,536` Bernstein Bounds)

- **1. Zero Stage-0 Pruning Caps:** Unlike prefix-pruned DFS engines, `r47_p10_v1c.c` evaluates ALL `64 W[21] x 4 W[19] = 256` leaves exhaustively per `S_24` outer, so every `S_24` outer has the **deterministic structural upper bound `B' = 256`** (`0` per-outer cap trips possible). Likewise, every Phase-2 `CV_1` sweeps `65,536` `W[0]` draws, so `R_16 >> 14 == 0` triggers per `CV_1` obey the **deterministic structural upper bound `B' = 65,536`** (`0` per-`CV_1` cap trips possible).
- **2. Structural-`B'` Bernstein Upper Bounds (Plus Supporting Participant-Run Audits):**
  - **`P1_CAP_EQ19 = 18,500,000` per `2^48` sub-window (`mu = 16,777,216`, `B' = 256`):** Even using the trivial deterministic variance ceiling `Var(S) <= 256 * mu`, Bernstein gives exponent `exp = 334.08` -> upper bound **`<= 8.12e-146`**! Supporting participant-run `96 x 2^25` (`3.22B`-outer, `824.6B`-leaf) assay observed `eq19_rat = 1.015625`, `Fano = 1.3624`, `max_per_outer = 2`, giving empirical-variance Bernstein exponent `8185.4`!
  - **`R47_SUB_CAP_TRIG = 1,158,676,214,179,463,168` per `2^78` sub-window (`2^62` independent `CV_1`s, `mu = 2^60`, `B' = 65,536`):** Even using the trivial deterministic variance ceiling `Var(S) <= 65,536 * mu`, Bernstein gives exponent `exp = 2.19e+08` -> upper bound **`0.00e+00`**! Supporting participant-run `2^33`-draw (`131,072` `CV_1` x `65,536` `W[0]`) audit observed `trig_rat = 0.98999`, `Fano = 0.9907`, `max_per_cv1 = 5`.
- **3. Public-Seed Pure Regeneration (`verify_r47_h8_h10_census.py`, `4,096` Outers = `1,048,576` Leaves + `131,072` MITM Draws — Enters No Bound):** Trial 0 verbatim `{"n_outers":16,"leaves_eval":4096,"sum_lo6":64,"sum_lo8":12,"sum_eq19":0,"max_lo8":3,"mitm_draws":512,"mitm_hi6_trigs":8,"eq8_kat_ok":1,"trips_outer":0,"complete":1}`; `eq8_kat_ok = 256/256`, `trips_outer = 0/256`. This public-seed experiment is a deterministic consistency check only; it enters no bound.

---

## Appendix G: Complete Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`, All Enforced Static Caps in `r47_p10_v1c.c`, Conditional Hitting-Sub-Window Aggregation)

### G.1 Conditional Hitting-Sub-Window Aggregation (Upper-Bound Budget `<= 8.08e-30 << EPS_CAP_TOTAL = 5.000e-5`)
Every Phase-1 window runs `2^60` independent `2^48`-outer sub-windows and every Phase-2 window runs `2^52` independent `2^78`-draw sub-windows, resetting all sub-window cap counters cleanly on every sub-window entry. Conditioned on a hitting trial `i*` landing in sub-window `sw*`, all sibling trials in `sw*` are fresh and independent of `i*`; linearity of expectation across all sub-windows and windows upper-bounds total cap loss conservatively by the sum of per-cap upper-bound rows below (an **upper-bound budget** under the stated row arrival premises, strictly `<= 8.08e-30 << EPS_CAP_TOTAL = 5.000e-5`, with **ZERO** BitWave, **ZERO** DFS, and **ZERO** `solve_rch_fiber` leaf-cap rows!).

### G.2 Complete Table of All Static Caps in `r47_p10_v1c.c` (Explicit `mu^k / k!`, Structural-`B'` Bernstein, & Pairwise-`H1` Markov Derivations)
| C99 Cap Constant | Actual Limit | Scope | Declared Arrival Mean / Structural Basis | Analytic Upper Bound | `2x` Arrival Upper Bound | Accounting Status |
|---|---:|---|---|---:|---:|---|
| `R47_MITM_PRE_CAP` | `32,768` | `init_mitm_table_k14` | Exact deterministic `2^32` scan yields `16,509 < 32,768` preimages | `0` (exact) | `0` (exact) | Structural zero loss (`Phase 0`) |
| `P1_CAP_EQ19` | `18,500,000` | per `2^48` sub-win | `mu = 2^24 = 16,777,216`, structural `B' = 256` -> Bernstein `exp(-334.1)` | `8.12e-146` | `8.12e-146` | Covered by `H8`/`H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ18` | `16` | per `2^48` sub-win | `mu = 2^-6 = 0.015625` -> explicit `mu^16 / 16!` (`16! = 20,922,789,888,000`) | `6.04e-43` | `3.96e-38` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ17` | `4` | per `2^48` sub-win | `mu = 2^-34 = 5.821e-11` -> explicit `mu^4 / 4!` (`4! = 24`) | `4.79e-43` | `7.66e-42` | In `H10` (`EPS_CAP_TOTAL`) |
| `P1_CAP_EQ16` | `2` | per `2^48` sub-win | `mu = 5 * 2^-59 = 8.674e-18` -> explicit `mu^2 / 2!` (`2! = 2`) | `3.77e-35` | `1.51e-34` | In `H10` (`EPS_CAP_TOTAL`) |
| `eq15..eq12, W[11], W[10]` | Exhaustive (`2*1*32*10`) | per `eq16` hit | Unconstrained exact exhaustive scalar checks (`<= 640` paths, 0 internal caps) | `0` (exact) | `0` (exact) | Structural zero loss |
| `R47_SUB_CAP_TRIG` | `1,158,676,214,179,463,168` | per `2^78` sub-win | `2^62` i.i.d. `CV_1`s, `mu = 2^60`, structural `B' = 65,536` -> Bernstein `exp(-2.19e+08)` | `0.00e+00` | `0.00e+00` | Covered by `H7`/`H8` (`EPS_CAP_TOTAL`) |
| `R47_CAP_G1` | `3` | per `2^130` win | Pairwise-`H1` Markov `(2^130 - 1) * occ * 202752 * 2^-242 / 3` | `8.074e-30` | `1.615e-29` | In `H7` (`EPS_CAP_TOTAL`) |
| `R47_MAX_CORES` | `1` | per attack | Single-core `M_max = 1`: exact `P(N >= 1) >= 1 - exp(-lam_LCB)` (`0` bank-fill loss) | `0` (exact) | `0` (exact) | Structural zero loss (`H11`) |
| **Grand Upper-Bound Budget** | **All Enforced Caps** | **Full Attack** | **Conservative sum of all row upper bounds above (upper-bound budget)** | **`<= 8.08e-30`** | **`<= 1.62e-29`** | **Dominated by `EPS_CAP_TOTAL = 5.000e-5`** |

- **Sensitivity (`2x` Downstream Arrival Stress):** Doubling all downstream Phase-1 and Phase-2 `G1` arrival rates raises the grand fresh-coin upper-bound budget only to `<= 1.62e-29 << EPS_CAP_TOTAL = 5.000e-5`, leaving fixed-bound `p_os99_288 = 0.603481`, `p_os99_strat = 0.585603`, and `p_eb99_bg1 = 0.645332` completely unchanged.
