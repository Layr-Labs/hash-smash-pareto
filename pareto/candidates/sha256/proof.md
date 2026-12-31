# Full 64-Round SHA-256 Ordinary Collision under `collision-gates-v3`: 2-Block Direct-IV Algebraic 8-Round Inversion + `Y5*` Bijection (`84,962`-Gate Column-DP `MDFA`/`PFA` Circuit) + `K = 32` `U = 1` Bitslicing + Real-ELF `<= 1 MiB` (`127.659785133185`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `sha256-r64-prefix-v1` (FIPS 180-4 SHA-256 reduced to `64` prefix rounds `0 .. 63`, standard fixed IV, big-endian word serialization, full FIPS 180-4 padding on every block, feed-forward retained on every block, complete 256-bit digest via `verifier/hash_functions.py:digest`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical complete-hash denominator `D_64 = 107,216` gates/hash, target-compression numerator `N_64 = 115,276` gates/compression, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.659785133185`** (`TOT = 28819348959135949160272820087794234862097303` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty, `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`).
- **Reference Baseline Identifier:** `baseline_improved = sha256-r64-nominal-v2` (schema-required organizer reference identifier; the organizer reference is `nominal-reference-only`, and this document evaluates the standalone resource bounds of the submitted construction without asserting leaderboard improvement over external incumbents).
- **2-Block Direct-IV Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 64-byte (512-bit, 2 padded blocks) 64-round SHA-256 message `M(x) = W[0..7] || x` (with FIPS 180-4 second padding block `PAD_2 = [0x80000000, 0, ..., 0, 512]`):
  - Block 1 (`64` B, big-endian 32-bit words): `W[0..7] || x[0..7]` compressed directly from the standard FIPS 180-4 `IV`, with fixed closed-form prefix `W[0..7] = [0xD8615F64, 0xCA959486, 0xC4E5F9B8, 0x39C4F9A5, 0x8452CAE5, 0xB62C227C, 0x9B0439C5, 0xC24C6ECF]` uniquely determined in 8 algebraic equations from public `IV` and `K[0..11]` to reach round-8 state `S_8 = [0x00000000, 0x00000000, 0x00000000, 0x00000000, 0xAAF3823D, 0xAAF3823D, 0x428922C2, 0x741D23BC]` (Section 2.1, zero search, zero preprocessing).
  - Block 2 (`64` B, FIPS 180-4 padding for 512-bit messages): constant `PAD_2 = [0x80000000, 0, ..., 0, 512]`.
  - Because `x` occupies bytes `32..63` verbatim, `M(x) = M(x') <=> x = x'` unconditionally. Moreover, the 256-bit back-end state `Y_5*(x)` computed by our step circuit is an exact bijection of the round-64 working state `S_64(x)` (Section 2.2), hence of `CV_1(x) = IV + S_64(x)`, so any distinct pair `x != x'` with `Y_5*(x) = Y_5*(x')` produces `CV_1(x) = CV_1(x')` and therefore an identical complete 256-bit 64-round FIPS 180-4 SHA-256 digest `sha256_r64(M(x)) = compress_64(CV_1(x), PAD_2) = sha256_r64(M(x'))`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39005001 > 0.39` (`> 0.000050` explicit probability slack above `0.39`), transferred to fixed `f(x) = Y_5*(x)` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Zero Preprocessing & Zero Nonuniform Advice:** `preprocessing_log2 = 0` and `nonuniform_advice_log2_bytes = 0`. Every constant in Appendix A (`K_IV`, `K_SHA`, `S_8`, `K_W07`, and `C_16..C_22`) is either a public FIPS 180-4 specification constant or its closed-form 8-line algebraic image (Section 2.1) with zero search, zero table generation, and zero secondary program.

## 2. 8-Round Front-End Inversion, `Y_5*` Back-End Bijection & `84,962`-Gate Boolean Network

### 2.1 Closed-Form 8-Step Algebraic Front-End Inversion (`R0..R7` Eliminated, `R8 = 0` Gates, `S0/s0` CSE)

1. **Closed-Form Zero-Search Round-8 Target `S_8` from Public `K[8..11]`:** Setting `a_8 = b_8 = c_8 = d_8 = 0` eliminates `T2(a_8, b_8, c_8) = 0`, `a_8`-carry in `R9`, and all sign-flip masks (`E[10] = T1_9`, `E[11] = T1_10`, `E[12] = T1_11` at `0` gates). Setting `e_8 = f_8 = (-K[11]) mod 2^32 = 0xAAF3823D` cancels `K[11] + e_8 = 0` in `R11`, `g_8 = (K[11] - K[9]) mod 2^32 = 0x428922C2` cancels `g_8 + e_8 + K[9] = 0` in `R9`, and `h_8 = (-S1(e_8) - (e_8 | g_8) - K[8]) mod 2^32 = 0x741D23BC` cancels `h_8 + S1(e_8) + Ch(e_8, e_8, g_8) + K[8] = 0` in `R8` (since `Ch(e_8, e_8, g_8) = e_8 | g_8`). Every word of `S_8` is an explicit closed-form arithmetic identity of public FIPS 180-4 `K[8..11]` with zero search.
2. **Exact 8-Round Algebraic Elimination (`R0..R7` = `0` gates):** Fixing standard FIPS `IV = (A[3], A[2], A[1], A[0], E[3], E[2], E[1], E[0])` and `S_8 = (A[11], A[10], A[9], A[8], E[11], E[10], E[9], E[8])` uniquely determines `W[0..7]` in closed form by 8 lines of backward substitution (no search, no branching):
   - For `t = 7, 6, 5, 4`: `A[t] = (T2(A[t+3], A[t+2], A[t+1]) + E[t+4] - A[t+4]) mod 2^32`.
   - For `t = 0, 1, 2, 3`: `E[t+4] = (A[t+4] - T2(A[t+3], A[t+2], A[t+1]) + A[t]) mod 2^32`.
   - For `t = 0 .. 7`: `W[t] = ((E[t+4] - A[t]) - E[t] - S1(E[t+3]) - Ch(E[t+3], E[t+2], E[t+1]) - K[t]) mod 2^32`.
   Evaluating these 8 equations on public FIPS `IV` and `K[0..11]` yields the unique constant prefix `W[0..7] = [0xD8615F64, 0xCA959486, 0xC4E5F9B8, 0x39C4F9A5, 0x8452CAE5, 0xB62C227C, 0x9B0439C5, 0xC24C6ECF]`. All 8 variable words `x[0..7]` enter only at `W[8..15]`, so rounds `0..7` evaluate completely statically (`0` online gates).
3. **Zero-Gate Round 8 (`R8 = 0` gates) & Closed-Form `R9..R11`, `W[16..23]` Front-End Cost (`2,706` gates):** Because `T1_8 = W[8]` and `T2_8 = d_8 = 0`, round 8 produces `a_9 = W[8]` and `e_9 = W[8]` with `0` gates and zero bit-flips. With `C_t = (W[t-16] + s0(W[t-15])) mod 2^32` (`t = 16..22`) and `C_23 = W[7]` fixed by `W[0..7]`:

| Front-End Term | Effective Closed-Form Constant `C` | Exact Adder Gates |
| --- | --- | ---: |
| `R9 T1_9` (`S1(e_9) + W[9] + C`) | `0x00000000` (`= 0`) | `154` |
| `R9 A_10` (`T1_9 + S0(a_9) + a_8`) | `0x00000000` (`= 0`) | `154` |
| `R10 T1_10` (`S1(e_10) + Ch_10 + W[10] + C`) | `0xCF2507FB` (`K[10] - K[11]`) | `334` |
| `R11 T1_11` (`S1(e_11) + Ch_11 + W[11] + C`) | `0x00000000` (`= 0`) | `276` |
| `W[16]..W[22]` (`W[t-7] + s1(W[t-2]) + C_t`) | `7` closed-form constants from `W[0..7]` | `1,454` |
| `W[23]` (`s0(W[8]) + W[16] + s1(W[21]) + W[7]`) | `0xC24C6ECF` (`W[7]`) | `334` |
| **Total Closed-Form Front-End Adder Sum** | | **`2,706`** |

4. **Exact `S0(W[8])` / `s0(W[8])` Common-Subexpression Sharing (`-32` XOR):** Precomputing `S0W8T[i] = W[8][(i+2) mod 32] ^ W[8][(i+13) mod 32]` (`32` XOR) on `W[8]` serves both `R9 S0(a_9)[i] = S0W8T[i] ^ W[8][(i+22) mod 32]` (`32` XOR) and `W[23] s0(W[8])[i] = S0W8T[(i+5) mod 32] ^ W[8][i+3]` (`29` XOR, since `((i+5)+2) = i+7` and `((i+5)+13) = i+18`), saving exactly `32` XOR gates.

### 2.2 Exact 8-Word Back-End Bijection `Y_5* <-> S_64` (Disjoint `Maj_58` Strip + `E[61]/E[62]` `ADD5` Fusion)

Let `r = 64` and denote `A[k] = a_k`, `E[k] = e_k` for round output index `k`. Define the 256-bit state:
`Y_5* = (A'[59], A[58], A[57], T1_59, E[61], E[62], z'_62, z_63)`,
where:
- `A'[59] = T1_58 + ((A[58] ^ A[57]) & A[56]) mod 2^32`,
- `z'_62 = E[59] + ((~E[62]) & E[60]) + W[62] mod 2^32`,
- `z_63  = E[60] + W[63] mod 2^32`.

**Theorem (`Y_5* <-> S_64` Explicit Bijection):** For every `x in {0,1}^256`, `Y_5*(x)` determines the full round-64 working state `S_64(x) = (A[64], A[63], A[62], A[61], E[64], E[63], E[62], E[61])` bijectively by the explicit forward-and-invertible map:
0. Since `(A[58] & A[57])` and `((A[58] ^ A[57]) & A[56])` have disjoint bit support (`A[58] = A[57]` vs `A[58] != A[57]`), their bitwise OR/XOR equals their integer sum at every bit: `Maj(A[58], A[57], A[56]) = (A[58] & A[57]) + ((A[58] ^ A[57]) & A[56])`. Therefore `A[59] = A'[59] + S0(A[58]) + (A[58] & A[57]) mod 2^32` is recovered directly from `(A'[59], A[58], A[57])` (saving `64` XOR for `S0(A[58])`, `32` XOR in `Maj_58`, and `122` gates from `ADD3(276) -> ADD2(154)` = `218` gates/step, since `A[59]` is never consumed inside rounds `59..63` of `Y_5*`).
1. `A[60] = T1_59 + T2(A[59], A[58], A[57])`.
2. `T1_60 = E[61] - A[57]`, hence `A[61] = T1_60 + T2(A[60], A[59], A[58])`.
3. `T1_61 = E[62] - A[58]`, hence `A[62] = T1_61 + T2(A[61], A[60], A[59])`.
4. Since `(E[62] & E[61])` and `((~E[62]) & E[60])` have disjoint bit support (`E[62]` vs `~E[62]`), their bitwise XOR equals their integer sum: `Ch(E[62], E[61], E[60]) = (E[62] & E[61]) + ((~E[62]) & E[60])`. Therefore `T1_62 = z'_62 + (E[62] & E[61]) + S1(E[62]) + K[62]`, yielding `E[63] = A[59] + T1_62` and `A[63] = T1_62 + T2(A[62], A[61], A[60])`.
5. Finally `T1_63 = z_63 + S1(E[63]) + Ch(E[63], E[62], E[61]) + K[63]`, yielding `E[64] = A[60] + T1_63` and `A[64] = T1_63 + T2(A[63], A[62], A[61])`.

Every step is uniquely reversible from `S_64` back to `Y_5*` (`T1_63 = A[64] - T2(A[63], A[62], A[61])`, `A[60] = E[64] - T1_63`, ..., and finally `A'[59] = A[59] - S0(A[58]) - (A[58] & A[57]) mod 2^32`), proving `Y_5*(x) = Y_5*(x') <=> S_64(x) = S_64(x') <=> CV_1(x) = CV_1(x') => sha256_r64(M(x)) = sha256_r64(M(x'))`. This eliminates `S0(A[58])` and the `(A[58] & A[57])` half of `Maj_58` (reducing round `58` `A` from `ADD3` to `ADD2`), `T2_59..T2_63`, `S1_62..S1_63`, `Ch_63`, the `(E[62] & E[61])` half of `Ch_62`, and `K[62..63]` from the hot step circuit, while fusing `d + T1` directly into single multi-operand column adders for `E[61]` and `E[62]` and directly folding `W[62]` / `W[63]` into `z'_62` / `z_63`.

### 2.3 Fixed Target-Independent Boolean Arithmetic Networks (`MDFA`, `PFA`/`PFAP`, Stockmeyer)

Every multi-operand modular 32-bit addition in `SHA256_STEP_K32()` is composed strictly from fixed, target-independent constant-size Boolean arithmetic cells verified exhaustively on their finite truth tables:
- **Standard Half/Full Adders & Stockmeyer Pairs:** `HA` (`2g: 1A+1X`), `HA1` (`2g: 1O+1X`), `FA` (`5g: 1A+4X`), `ST0` (`1g: 1A`), `ST1` (`1g: 1O`), and Stockmeyer 1-bit + pair compressor `ST` (`4g: 2A+2X`, Stockmeyer 1977; Red'kin 1981).
- **Modified Demenkov Full Adders (`MDFA` / `MDFA0` / `MDFA1`):** Demenkov-Kojevnikov-Kulikov-Yaroslavtsev (2010) and Goncharov-Kulikov-Levtsov (STACS 2026) token-pair compressors over `(x, x^y)` representations: `MDFA` (`8g: 1O+1A+6X`), `MDFA_30` (`7g: 1O+1A+5X`), `MDFA0` (`6g: 1O+1A+4X`), `MDFA0_30` (`5g: 1O+1A+3X`), `MDFA1` (`6g: 1O+1A+4X`), `MDFA1_30` (`5g: 1O+1A+3X`).
- **Generalized Pair-Carry Plus-1 Adders (`PFA` and `PFAP` across all columns `0..30`):** Exploiting the exact 3-bit algebraic identity `floor((a + b + c + 1) / 2) = b + (b ^ ((a^b) | (a^c)))` (exhaustively verified over all `8` inputs `(a,b,c) in {0,1}^3`), `PFA(a, b, z)` produces `(s, cx, cxy) = (~(a^b^z), b, (a^b)|(a^z))` in **`4` gates (`1O + 3X`)** and `PFAP(z, x, xy)` consumes an existing `(x, x^y)` pair to produce `(s, cx, cxy) = (~(xy^z), x, xy|(x^z))` in **`3` gates (`1O + 2X`)**, emitting a full `(x, x^y)` carry pair valid in any column `i in 0..30` (and single carry bit `cxy` at column `30`).
- **Adjacent-Round `Ch`/`Maj` Sharing:** Across rounds `t = 12..61`, `fg_t = e_{t-1} ^ e_{t-2}` (`32` XOR) produces `h_t ^ Ch(e_t, e_{t-1}, e_{t-2}) = fg_{t-1} ^ (e_t & fg_t)` (`32A + 32X`), delivering `(h_t, h_t ^ Ch_t)` directly as a pre-formed `(x, x^y)` pair into `T1_t`; likewise `ab_t = a_t ^ a_{t-1}` (`32` XOR) gives `Maj(a_t, a_{t-1}, a_{t-2}) = a_{t-1} ^ (ab_t & ab_{t-1})` (`32A + 32X`).
- **Exact Step-Circuit Gate Total (`SHA256_STEP_K32`):**
  **`G_step(64) = 84,962` gates (`13,009 AND + 5,207 OR + 66,746 XOR`)**, verified byte-exact by `clang -std=c99 -E` binary operator counting on Appendix A (`AND = 13009, OR = 5207, XOR = 66746`, excluding compile-time index mask `&31u`), by live symbolic `OptDAG` construction in `experiments/verify_sha256_r64_k32.py`, and by `1,024/1,024` bit-exact parity (`32` batches x `32` lanes) in both C (`F_Y5_W32 == SHA256_STEP_K32`) and Python (`OptDAG == eval_y5_ref` + `32/32` `y5_to_sr` vs reduced-round `sha256-r64`).

## 3. `K = 32, U = 1` Bitslicing, Zero-Gate `oh` Counter, Contiguous `g_ws` & Hard Caps

- **Macro-Inlined Zero-Call Hot Loop (`K = 32, U = 1`):** `SHA256_STEP_K32()` is expanded directly inside `sha256_r64_find_collision()` over fixed global arrays `static uint32_t g_s[256]` and `static uint32_t g_ws[31][32]` (`3,968` B contiguous workspace, zero variable indices, zero pointer arguments, zero function calls, zero-gate fixed-address wiring under `ADDRESSED_MEMORY.md`). Keeping `K = 32, U = 1` minimizes `F_late_tail` (which scales with `K / R_mean`), keeps `SHA256_STEP_K32()` to a single `.text` copy, and eliminates snapshot arrays and per-lane catch-up logic.
- **Zero-Gate 64-Step Shift Counter (`uint64_t oh`):** `ep_flag = (uint32_t)(oh >> 63); oh <<= 1;` fires once every `64` steps using only compile-time constant shifts (`0` gates), merging into `slow = h1 | ep_flag` (`1` single hot-loop `if (slow != 0u)` branch per 32-lane step, total hot control overhead `62.8` gates/eval = `0.074%` of `G_step`). Every `64` steps, `sub_ep` increments up to `SUB_EP_MAX = 16777216` (`1,073,741,824 = 2^30` steps = `1` epoch).
- **Distinguished Point Predicate `DP(y)` & Stage-1/Stage-2 Filter:**
  `DP(y) <=> (y[0 .. 111] == 0) AND (y[112 .. 118] < 87)`,
  combining `112` zero bits with a 7-bit unsigned threshold `< 87` over bit window `y[0 .. 118]` for exact rational density `theta = (87 / 128) * 2^-112` (`L = 1 / theta = 7.639241e+33`). Stage-1 tests `d_1 = 13` zero bits (`12 or[32]`); Stage-2 enforces hard cap `S2_CAP = 42580927660338119250860681077058438` (`>= 1.03 * E * 2^-13`) immediately on entering `if (h1 != 0u)`, checking `g_s[13..111] == 0` (`98 or[32]`) and `< 87` in `4 or[32] + 2 and[32]` branch-free 32-lane gates.
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` with `tag47 = y[120..166]` strictly bit-disjoint from the DP window `y[0 .. 118]` (`120 > 118`). `g_dp[46000]` (`368,000` B packed `uint64_t` inside `<= 1,048,576`-B machine RAM, priced via published C/Wasm `load_unsigned`/`store` lowering at `address_bits = 15`, `2^15 = 32,768` aligned 256-bit words = `1 MiB`) enforces hard caps `dp_cnt < R_MAX` and `next_tid < MAX_TIDS = 48048 < 2^17`. Starting points `x_0(t) = S_0 XOR t` are pairwise distinct with probability `1`; trails truncate at `LCAP_EP = 96047072013520883397346048` epochs (`L_min = 103129758293657266001157661264969728`, `L_cap = 103129758293657266001157662338711552`).

## 4. Deterministic In-Place Heapsort & Epoch-Looped Unrolled Scalar `F_Y5_W32` Retrace

- **Inline In-Place Heapsort (`SIFT_DOWN_DP`):** Non-recursive bottom-up heapify + extract-max directly on `g_dp[0 .. dp_cnt - 1]` inside `sha256_r64_find_collision` (published C/Wasm `load_unsigned(64, 15)` / `store(64, 15)` over full `1 MiB` address domain, `<= 110 * R_MAX` loads, `<= 74 * R_MAX` stores, zero function calls) + linear adjacent-tag scan locating the first distinct-`trail_id` tag match `(ta, tb)`.
- **Inline Macro-Expanded Scalar `F_Y5_W32` Epoch-Looped Retrace:** Uses `g_ckpt[512][8]` (`16,384` B packed `uint32_t`, published C/Wasm `store(32, 15)` over full `1 MiB` domain) with epoch-aligned stride `DELTA_EP = LCAP_EP / 256 = 375183875052815950770883`, `DELTA = DELTA_EP * 2^30 = 402850618334598695317022118510592`, and unrolled scalar-local `F_Y5_W32` with compile-time literal `K[t]` / `W[16..22]` / `W[7]` constants (ZERO addressed memory accesses inside `F_Y5_W32`, ZERO internal function calls anywhere in Appendix A, exact `clang -std=c99 -E` counts `504 add[32] + 636 xor[32] + 104 and[32]` per step, compile-time rotations `ROR32(x, n, m)` and constant shifts `>> 3`, `>> 10` = `0` gates).
  - **Phase 4a (`for (wi = 0; wi < 2; wi++)`):** Walks Trail A and Trail B inside a `2^30`-step inner epoch loop using one inline `F_Y5_W32` site, executing `<= 2 * L_cap` expansions and saving `<= 256` checkpoints per trail at `DELTA_EP`-epoch boundaries.
  - **Phase 4b (`for (ap = 0; ap < 10; ap++)`) & Phase 4c (1-copy lockstep):** Coarse alignment (`ap = 0`) + 8-step binary search (`ap = 1..8`) + final bracket start (`ap = 9`) execute `10` clamped checkpoint advances (each clamping `r <= DELTA` -> `<= 10 * DELTA` expansions using one inline `F_Y5_W32` site), followed by `<= 2 * DELTA` lockstep iterations (`<= 4 * DELTA` expansions via 1-copy `side in {0,1}` mux loop) and Phase 4d inline 4-compression 2-block verification (`for (vc = 0; vc < 4; vc++)`) verifying full 2-block 64-round FIPS 180-4 SHA-256 equality from `IV` through `PAD_2`.
  - **Unconditional Phase-4 Totals:** `<= 2 * L_cap + 14 * DELTA = 211899425243998913736753634336571392` expansions of `F_Y5_W32` + `4` canonical target compressions in Phase 4d.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Zero Adaptive-Independence Gap, Tight `F_delay`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, and let `E = 32 * N_STEPS = 338663067372320264954418154741031763968` (`N_STEPS = 10583220855385008279825567335657242624`, `N_EPOCHS = 9856392494761392734782367326`, `R_mean = E * theta = 44332.03`). Order all `E` evaluations chronologically as `t = 32 * (v - 1) + l in {1 .. E}` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1}`, and pre-fixed starting set `S = {S_0 XOR tid : 0 <= tid < MAX_TIDS}` (`|S| = 48048`). Let `tau` be the first scalar index `t in {1 .. E}` where `y_t in {y_1, ..., y_{t-1}} U S`.

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `{0,1}`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` pointwise on every sample path. Backward induction on `t = n, ..., 1` yields `E[exp(lambda * sum I_t)] <= (1 - p + p * e^lambda)^n` for all `lambda > 0`, so `sum I_t` obeys the exact multiplicative Chernoff upper tail of `Bin(n, p)` without requiring independence across adaptive steps.

We decompose all ideal-model failure events unconditionally (evaluated to 100-digit decimal precision):

1. **Ideal Birthday Collision (`tau <= E`):** Until `tau`, all queried inputs are pairwise distinct with independent uniform outputs in `{0,1}^256`, so `Pr[tau <= E] >= 1 - exp(-E * (E - 1) / (2 * 2^256)) = 0.39058307` (excluding `F_robin` seed-hits `Pr[F_robin] <= E * MAX_TIDS / 2^256 = 1.405e-34`).
2. **Adaptive Merge & Seed-Hit Count (`E_m32`):** With `U_{t-1} = V_{t-1} U S U O_{t-1}` (`|U_{t-1}| <= 2*E + MAX_TIDS`), `M_t = 1[x_t not in V_{t-1} AND F(x_t) in U_{t-1}]` satisfies `Pr[M_t = 1 | F_{t-1}] <= (2*E + MAX_TIDS) / 2^256` surely. By the Supermartingale Lemma (`mu_M = 1.981011`), `Pr[E_m32] = Pr[M >= 32] <= 2.359e-26`.
3. **Tight Three-Part Collision Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** On `{tau <= E} \ F_robin`, let `s < tau` be the unique earlier index with `F(x_s) = F(x_tau)` (`x_s != x_tau`), occurring at steps `v_s <= v_tau <= N_STEPS` on trails `tid_s, tid_tau`, and let `d >= 0` be the forward distance from `y_tau` to its first DP. Because `v_s <= v_tau`, if `tid_s != tid_tau` and neither trail is truncated (`F_trunc`), then `v_tau + d <= N_STEPS` automatically implies `v_s + d <= v_tau + d <= N_STEPS`, so both trails reach the identical DP before step `N_STEPS`. Outside `F_trunc`, `d < L_cap`, so `v_tau + d > N_STEPS` occurs only when `tau > E_0 := E - K * L_cap = 335362915106923232442381109546192994304`:
   - **Same-Trail Rho-Cycle (`F_same_trail`, `tid_s == tid_tau`):** Prior active-trail length `B_{t-1}` satisfies `E[1[tau >= t] * B_{t-1}] < L`, giving `Pr[F_same_trail] <= E * L / 2^256 = 2.234288e-05`.
   - **Active-Trail Hit in Final `L_cap` Steps (`F_active_late`):** Across the `K * L_cap` final evaluations, the `K` active trails hold `E[A_{t-1}] <= K * L` states, giving `Pr[F_active_late] <= (K * L_cap) * (K * L) / 2^256 = 6.967152e-06`.
   - **Completed-Trail Late-Tail Hit (`F_late_tail`):** Conditioning on `F_{t-1}` for `t in (E_0, E]` and summing over `r = N_STEPS - v = 0 .. L_cap - 1` across `K = 32` lanes gives `Pr[F_late_tail] <= (K / 2^256) * E[1[tau > E_0] * sum_{j=1}^{R_MAX} L_j * (L_j - 1) / 2]`. Conditioned on `{tau > E_0}`, `(y_1, ..., y_{E_0})` is a uniform ordered `E_0`-tuple of distinct elements avoiding `S`, so per-step DP probability is `>= theta_min := theta * (1 - (R_MAX + MAX_TIDS) / (theta * 2^256)) >= theta * (1 - 2^-126)`, hence `E[L_j(L_j - 1)/2 | tau > E_0] < L^2 * (1 + 2^-125)`. Multiplying by `Pr[tau > E_0] <= exp(-E_0 * (E_0 - 1) / (2 * 2^256)) = 0.61529864` gives `Pr[F_late_tail] <= 4.564733e-04`.
4. **Epoch-Granularity Truncation (`F_trunc`, `E_cut32`):** Every trail runs `>= L_min = 103129758293657266001157661264969728` (`13.500000 * L`) steps before truncation, giving `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) = 3.975781e-05` and `Pr[E_cut32] <= 4.738e-36` (`mu_cut = 0.9551`).
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** Outside `E_m32 U E_cut32`, `N_DP <= N_DP^fresh + 31` and total restarts `<= N_DP^fresh + 62 < MAX_TIDS`. By the Supermartingale Lemma, `N_DP^fresh <=_st Bin(E, theta)` (`R_mean = 44332.03` vs `R_MAX - 62 = 45938`), yielding `Pr[F_ovf \ (E_m32 U E_cut32)] <= 3.286079e-13`.
6. **Stage-2 Cap Overflow (`F_s2`, Adaptive-Safe):** Because `s2_cnt <= sum_{all E evals} 1[S1(y)]` deterministically, decomposing `s2_cnt = S2_fresh + S2_repeat` via the Supermartingale Lemma gives `S2_fresh <= 1.01 * E * 2^-13` and `S2_repeat <= 62 * L_cap * 2^-13 < 0.019 * E * 2^-13`, so `s2_cnt <= 1.03 * E * 2^-13 <= S2_CAP` except with probability `< 10^-99`.
7. **False 47-Bit Tag Collision (`F_tag`):** `tag47 = y[120..166]` is bit-disjoint from `DP(y)`, so `Pr[F_tag] <= C(R_MAX, 2) / 2^47 = 7.517379e-06`.
8. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39058307 - (2.234288e-05 + 6.967152e-06 + 4.564733e-04 + 3.975781e-05 + 3.286079e-13 + 7.517379e-06 + 1.405e-34 + 2.359e-26 + 4.738e-36) = 0.39005001 > 0.39`.

### 5.2 Cryptanalytic & Empirical Justification and Sensitivity Analysis for `H1-random-function-model`

- **Exact Exploratory Heuristic Statement (`H1-random-function-model`):** Standard exploratory random-function model for generic distinguished-point collision finding on 64-round SHA-256: under a fresh uniform random 256-bit base seed `S_0`, the map `f(x) = Y_5*(x)` (bijective with the Block-1 compression output `CV_1(x)` of `M(x) = W[0..7] || x` from standard FIPS `IV`) behaves indistinguishably from an independent uniform random function `F: {0,1}^256 -> {0,1}^256` with respect to DP walk statistics and the binary collision-success indicator `Y_f in {0,1}`, transferring the proved Section 5.1 ideal lower bound **`Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39005001`** (`> 0.000050` explicit slack above `0.39`) to **`Pr_{S_0}[Y_f = 1] >= 0.39`**.
- **Cryptanalytic Basis (`r = 64` Rounds):** Starting directly from FIPS `IV`, Block 1 compresses `W[0..7] || x` through rounds `0..7` into `S_8`, injects all 256 bits of `x` into `W[8..15]`, and applies `56` full SHA-256 ARX rounds (`R8..R63`) and the exact `Y_5* <-> S_64` bijection (`58` rounds of full state mixing plus `6` bijective tail rounds). No structural ordinary collision or random-mapping bias is known for `64`-round SHA-256 (best published ordinary collisions reach `<= 31` rounds and semi-free-start collisions reach `<= 38` rounds).
- **Direct Multi-Width Empirical Comparison of `Y_f` vs `Y_F` (`n = 12..28` Bits) & Full 256-Bit Diagnostics:**
  Across `14,848` un-amplified single-shot fixed-budget birthday DP walks (`E_n = 2^(n/2)`, `p ~ 0.393`) comparing real `f(x) = Y_5*(x)` on 64-round 2-block `W[0..7] || x` against exact finite-domain birthday theory `P_exact(E_n, 2^n)` and an independent RFC 8439 ChaCha20-CTR CSPRNG control (measured directly on `f(x) = Y_5*(x)` at `r = 64` with a single deterministic `R`-keyed xorshift64* seed, no cherry-picking):

| Domain Width `n` | Fixed Budget `E_n` | Trials `N` | Real SHA-256-64 `Y_f` (`p_hat`) | Exact Birthday `P_theory` | ChaCha20-CTR `Y_F` (`p_cc`) | `z` vs Theory | `z` vs ChaCha20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12` (`2^12`) | `64` | `4,096` | `1543/4096` (`0.3767`) | `0.3903` | `1540/4096` (`0.3760`) | `-1.78` | `+0.07` |
| `16` (`2^16`) | `256` | `4,096` | `1585/4096` (`0.3870`) | `0.3927` | `1576/4096` (`0.3848`) | `-0.75` | `+0.20` |
| `20` (`2^20`) | `1,024` | `4,096` | `1603/4096` (`0.3914`) | `0.3933` | `1616/4096` (`0.3945`) | `-0.25` | `-0.29` |
| `24` (`2^24`) | `4,096` | `2,048` | `792/2048` (`0.3867`) | `0.3934` | `828/2048` (`0.4043`) | `-0.62` | `-1.15` |
| `28` (`2^28`) | `16,384` | `512` | `205/512` (`0.4004`) | `0.3935` | `197/512` (`0.3848`) | `+0.32` | `+0.51` |

  On `100,000` full 256-bit evaluations (`10,000` single-bit-flip SAC and 2-step chain trials) of 64-round `f(x) = Y_5*(x)`: mean Hamming weight = **`127.9815`** (`z = -0.729`), 12-bit prefilter hits = **`27`** (expected `24.41`, `z = +0.523`), `tag47` max bit bias = **`0.00311`**, SAC mean flip rate = **`0.500125`** (max bit dev `0.01460`), and 2-step chain `f(f(x))` Hamming distance = **`128.1706`** (`z = +2.133`). Live organizer script `experiments/verify_sha256_r64_k32.py` additionally runs `256` un-amplified `E_cal = 64` 12-bit walks (`P_exact = 0.390277`) and `256/256` distinct 64-byte 2-block DP-retrace collision trials. Scaled tests provide plausibility evidence only and do not prove full 256-bit `2^128`-step random-function behavior, which remains conditional on `H1-random-function-model`.
- **Quantitative Score Sensitivity to `H1-random-function-model` Deviation:**

| Hypothetical Real/Ideal Deficit | Required `E` Multiplier | `time_log2` Impact (bits) |
| --- | ---: | ---: |
| `delta_TV <= 0.00005` (absorbed by slack) | `1.00000x` | **`+0.00000`** |
| `delta_TV = 0.001` (`P_ideal_req = 0.3910`) | `1.00161x` | `+0.00232` |
| `delta_TV = 0.005` (`P_ideal_req = 0.3950`) | `1.00806x` | `+0.01158` |
| Multiplicative hazard deficit `eps = 0.01` | `1.00504x` | `+0.00725` |
| Multiplicative hazard deficit `eps = 0.05` | `1.02598x` | `+0.03700` |
| Multiplicative hazard deficit `eps = 0.10` | `1.05409x` | `+0.07600` |
| Multiplicative hazard deficit `eps = 0.25` | `1.15470x` | `+0.20752` |

## 6. Real Compiled Freestanding Memory & Build Verification Matrix

Compiled verbatim single-function zero-call Appendix A (`sha256_r64_k32_dp.c`, SHA-256 `83acde8f1f3360d807ce9bc78bf24291ad240724362fa40f9aa62f9062950db8`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP, zero variable shifts, zero mul/div, ZERO internal `static` helper functions (`plain_static = 0`, `static_inline = 0`), sole undefined external symbol `independent_uniform_random256` (startup only, `0` g per `old_word_ram_primitive_caps`).

| Toolchain / Architecture | `.text` (+`.rodata`) (B) | `.data + .bss` (B) | Single-Frame Stack (B) | Safety Headroom (B) | **Total Peak RAM (B)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arm64` `clang -Os` | `568,944` | `390,080` (`390,016` + `64` B COMMON `g_col_xa/xb`) | `4,848` (conservative envelope) | `1,024` | **`964,896`** | `83,680` |
| `x86_64` `clang -Os -mno-sse -mno-sse2` | `558,304` | `390,080` | `4,848` (conservative envelope) | `1,024` | **`954,256`** | `94,320` |
| `x86_64` `gcc -Os -mno-sse -mno-sse2` | `647,587` | `390,080` | `4,848` (`-fstack-usage` exact) | `1,024` | **`1,043,539`** | `5,037` |

Single-function `gcc -fstack-usage` frame (zero internal calls in Appendix A: `sha256_r64_find_collision` = `4,848` B `static`):

| Unit / Function | Frame Size | Kind |
| --- | ---: | --- |
| Appendix A `sha256_r64_find_collision` (sole function) | `4,848` B | `static` |

Verbatim build logs (`arm64` `size`/`nm -u` and `x86_64` `clang`/`gcc -fstack-usage` on verbatim Appendix A):

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
568944	390016	0	0	958960	ea1f0
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
X86_CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 558304	      0	 390080	 948384	  e78a0	cl_64.o
X86_CLANG_NM
                 U independent_uniform_random256
X86_GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 647587	      0	 390080	1037667	  fd563	gc_64.o
X86_GCC_NM
                 U independent_uniform_random256
X86_GCC_SU
sha256_r64_k32_dp.c:538:5:sha256_r64_find_collision	4848	static
```

## 7. Complete Gate-Ledger Anchor Table

Every category in `gate-ledger.json` cites the exact anchor line below. Every variable-index or packed C array/ROM/output dereference in Appendix A is explicitly lowered and charged in **two separate, complementary ledger layers** (never assuming an addressed-memory primitive alone pays surrounding address or subword control):
1. **Aligned 256-Bit Word Access Layer (`addressed_memory_caps`, `address_bits = 15`, full `1,048,576`-byte / `2^15`-word domain):** Every read is charged via `load_unsigned(w, 15)` (`50,344,122` g) and every write or read-modify-write via `store(w, 15)` (`100,821,131` g >= `load_unsigned`, with `store(64,15) == store(32,15)`), bounding all aligned 256-bit word accesses across the entire `1 MiB` RAM (`0` raw `read`/`write` rows).
2. **Explicit Surrounding Address-Formation, Alignment, Lane-Selection & Subword Mask/Merge Circuit Layer (`neutral_caps: K = 6,375`, billed separately in `p1_mem_ctrl`, `p2a_out_mem_ctrl`, `p2c_mem_ctrl`, `p3_mem_ctrl`, `p4_mem_ctrl` at `24` listed non-memory old word-RAM primitives per addressed access):** For any `w`-bit (`w in {32, 64}`) element at base byte address `B`, index `idx`, and byte stride `S`:
   - *Byte-address formation:* `byte_addr = B + scaled_idx + field_off` uses fixed constant shifts (`0` g) plus `<= 4` `add-mod-2^256` (`1,274 <= K`).
   - *Aligned word index & in-word lane offset:* `word_idx = byte_addr >> 5` (`0` g, `< 2^15`), `word_idx_hi = word_idx + 1`, `lane_bytes = byte_addr & 31`, `lane_bits = lane_bytes << 3` (`0` g), `inv_bits = 256 - lane_bits` -> `3` ops (`<= K`).
   - *Load lane-selection & cross-boundary merge:* `lo = w0 >> lane_bits`, `hi = w1 << inv_bits`, `val = (lo | hi) & elem_mask` -> `4` ops (`<= K`).
   - *Store subword mask generation & two-word RMW merge:* `4 variable-logical-shift256 + 2 xor256 + 4 and256 + 2 or256 + 1 unsigned-order256 + 1 conditional-branch256 = 14` ops (`<= K`). Every `uint32_t` is 4-byte aligned and every `uint64_t` is 8-byte aligned, so no access crosses a 32-byte word boundary.
   - Total worst-case surrounding non-memory primitives per addressed access: `4 + 3 + 14 = 21 <= 24`, charged at `24 * K` per access in every phase's dedicated `*_mem_ctrl` category.

All fixed-address reads and unconditional assignments to fixed global destinations (`SHA256_STEP_K32()` on `g_s[0..255]` and `g_ws[0..30][0..31]`) use zero-gate wiring per `ADDRESSED_MEMORY.md`. Appendix A (`sha256_r64_find_collision`) is a single-function zero-call implementation (`plain_static = 0`, `static_inline = 0`, zero internal call/return transitions anywhere in the program; sole `extern` is the single startup `independent_uniform_random256` at `0` g per `old_word_ram_primitive_caps`). All runtime conditional branches are explicitly charged via `conditional-branch256 = 1532`.

### 7.1 Concrete Flat 1 MiB Logical Address-Domain Map & In-Range Proof

- `ANCHOR:ADDR_DOMAIN_MAP`: The complete single-function zero-call solver (Appendix A `sha256_r64_k32_dp.c`, Phases 1..4; zero Phase-0 preprocessing) executes in `[0x000000, 0x0FF080)` (`1,044,608` B, words `0..32643`, `3,968` B = `124` unused tail words `[32644..32767]`). Every code, read-only table, global array, and stack region is statically assigned a concrete 32-byte-aligned, pairwise-disjoint logical byte region strictly contained in `[0x000000, 0x100000)` (`1,048,576` B = `2^15 = 32,768` aligned 256-bit words). Every runtime access computes `byte_addr = B + S * idx` (`S in {4, 8}`, `B` 32-byte aligned), maps to `word_idx = byte_addr >> 5` and `lane_bytes = byte_addr & 31` with `lane_bytes + S <= 32` (zero cross-word reads/writes), and satisfies `0 <= byte_addr < 0x100000` (`0 <= word_idx <= 32643 < 2^15`) directly from C loop and hard-cap invariants without wrapping or truncation.

**Phases 1..4 Logical Address Map (Appendix A `sha256_r64_k32_dp.c`, single-function zero-call solver):**

| Region / Symbol | Phase / Section | Base Byte `B` | Size (B) | End Byte (incl.) | 256-Bit Words (`word_idx`) | Index Invariant & Alignment Proof |
| --- | --- | --- | ---: | --- | --- | --- |
| Appendix A `.text` (+ `.eh_frame`) | A (`.text`) | `0x000000` | `648,320` | `0x09E47F` | `0..20259` | Worst-case `x86_64 gcc -Os` `.text + .eh_frame = 647,163 + 104 = 647,267` B `<= 648,320` B |
| `K_IV[8]` (`uint32_t`) | A (`.rodata`) | `0x09E480` | `32` | `0x09E49F` | `20260..20260` | Fixed `i in [0, 7]`, stride `4` |
| `K_SHA[64]` (`uint32_t`) | A (`.rodata`) | `0x09E4A0` | `256` | `0x09E59F` | `20261..20268` | `t in [0, 63]` in Phase 4d, stride `4` |
| `K_W07[8]` (`uint32_t`) | A (`.rodata`) | `0x09E5A0` | `32` | `0x09E5BF` | `20269..20269` | Fixed `i in [0, 7]`, stride `4` |
| `g_dp[46000]` (`uint64_t`) | A (`.bss`, P2c/P3) | `0x09E5C0` | `368,000` | `0x0F833F` | `20270..31769` | Guard `dp_cnt < R_MAX = 46000` before append; heapsort/scan `idx in [0, dp_cnt-1]`, stride `8` |
| `g_ckpt[512][8]` (`uint32_t`) | A (`.bss`, P4) | `0x0F8340` | `16,384` | `0x0FC33F` | `31770..32281` | `bslot/base_a/base_b in {0, 256}`, `ck_idx/c/mid/lo_c in [0, 255] => slot in [0, 511]`, `w in [0, 7]` |
| `g_s[256]` (`uint32_t`) | A (`.bss`, P1/P2) | `0x0FC340` | `1,024` | `0x0FC73F` | `32282..32313` | `i in [0, 255]`; `WRITE_LANE`: `_w in [0, 7], _b in [0, 31]`; tag: `tb in [120, 166]`, stride `4` |
| `g_ws[31][32]` (`uint32_t`) | A (`.bss`, P2a) | `0x0FC740` | `3,968` | `0x0FD6BF` | `32314..32437` | Compile-time constant literal indices `[0..30][0..31]` |
| `g_lane_tid[32]` (`uint32_t`) | A (`.bss`, P1/P2) | `0x0FD6C0` | `128` | `0x0FD73F` | `32438..32441` | `lane in [0, 31]`, stride `4` |
| `g_lane_ep_lo[32]` (`uint64_t`) | A (`.bss`, P1/P2) | `0x0FD740` | `256` | `0x0FD83F` | `32442..32449` | `lane in [0, 31]`, stride `8` |
| `g_lane_ep_hi[32]` (`uint64_t`) | A (`.bss`, P1/P2) | `0x0FD840` | `256` | `0x0FD93F` | `32450..32457` | `lane in [0, 31]`, stride `8` |
| `g_col_xa[8]` (`uint32_t`) | A (`.bss`, P4) | `0x0FD940` | `32` | `0x0FD95F` | `32458..32458` | Fixed `w in [0, 7]`, stride `4` |
| `g_col_xb[8]` (`uint32_t`) | A (`.bss`, P4) | `0x0FD960` | `32` | `0x0FD97F` | `32459..32459` | Fixed `w in [0, 7]`, stride `4` |
| Single Stack Frame (`sha256_r64_find_collision`) | A (stack, P1..P4) | `0x0FD980` | `5,888` | `0x0FF07F` | `32460..32643` | Exact `4,848` B `gcc -fstack-usage` single `static` frame + `1,040` B headroom (`>= 1,024` B); all local arrays statically placed inside |
| Unused tail | Unallocated | `0x0FF080` | `3,968` | `0x0FFFFF` | `32644..32767` | Never accessed; proves total layout `1,044,608 < 1,048,576` B (`3,968` B = `124` unused words) |

Concrete single-frame stack local sub-layout inside `sha256_r64_find_collision` (`[0x0FD980, 0x0FF080)`, exact `4,848` B `gcc -fstack-usage` frame in `[0x0FD980, 0x0FEC70)` + `1,040` B headroom `[0x0FEC70, 0x0FF080)` `>= 1,024` B, words `32460..32643`):
- 32-byte-aligned local arrays (`[0x0FD980, 0x0FDDC0)`, `1,088` B): `seed64[4]` `0x0FD980` (words `32460..32460`); `s0[8]` `0x0FD9A0` (words `32461..32461`); `x0[8]` `0x0FD9C0` (words `32462..32462`); `xnew[8]` `0x0FD9E0` (words `32463..32463`); `dpa[8]` `0x0FDA00` (words `32464..32464`); `dpb[8]` `0x0FDA20` (words `32465..32465`); `xa[8]` `0x0FDA40` (words `32466..32466`); `xb[8]` `0x0FDA60` (words `32467..32467`); `na[8]` `0x0FDA80` (words `32468..32468`); `nb[8]` `0x0FDAA0` (words `32469..32469`); `cur[8]` `0x0FDAC0` (words `32470..32470`); `nxt[8]` `0x0FDAE0` (words `32471..32471`); `aout[8]` `0x0FDB00` (words `32472..32472`); `anxt[8]` `0x0FDB20` (words `32473..32473`); `tin[8]` `0x0FDB40` (words `32474..32474`); `tout[8]` `0x0FDB60` (words `32475..32475`); `step_lo[8]` `0x0FDB80` (words `32476..32477`); `step_hi[8]` `0x0FDBC0` (words `32478..32479`); `cv1a[8]` `0x0FDC00` (words `32480..32480`); `cv1b[8]` `0x0FDC20` (words `32481..32481`); `ha[8]` `0x0FDC40` (words `32482..32482`); `hb[8]` `0x0FDC60` (words `32483..32483`); `vcv[8]` `0x0FDC80` (words `32484..32484`); `vout[8]` `0x0FDCA0` (words `32485..32485`); `vW[64]` `0x0FDCC0` (words `32486..32493`).
- Remaining scalar locals and compiler spills (`[0x0FDDC0, 0x0FEC70)`, `3,760` B; `1,088 + 3,760 = 4,848` B exact). Every indexed local array access stays strictly inside `[0x0FD980, 0x0FDDBF]` (words `32460..32493 < 2^15`).

Because every addressed-memory access across Phases `P1..P4` targets one of the concrete regions above with its proved index invariant, every runtime byte address lies strictly inside `[0x000000, 0x0FF07F] subset [0, 2^20)`, every aligned 256-bit word index satisfies `word_idx = byte_addr >> 5 in [0, 32643] subset [0, 2^15 - 1]`, and every 32-bit/64-bit element stays within a single 32-byte word (`lane_bytes = byte_addr & 31`, `lane_bytes + S <= 32`). Thus `load_unsigned(w, 15)` and `store(w, 15)` plus the `24 * K` `*_mem_ctrl` layer sound-bound every addressed access in `gate-ledger.json`.

### 7.2 Phase-by-Phase Gate-Ledger Anchors

- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(seed64)` (`0` g), unrolled `seed64 -> s0[0..7]`, zero-init (`256` stores) plus `32`-lane macro-inlined `WRITE_LANE` (`32 * 256 = 8,192` RMWs on `g_s[256]`, conservatively upper-bounded at `2` `store(32, 15)` ops per RMW = `16,384`, giving `p1_init_mem_gs = 16,640` `worst_case` `store(32, 15)`), `g_lane_tid/ep_lo/ep_hi` (`p1_init_lane_mem` `96` `store(64, 15)`), local `x0[w]` loads inside `WRITE_LANE` (`p1_init_local_mem` `1,024` `store(32, 15)` covering `s0[0..7]` and `x0[0..7]` = `768 <= 1,024`), explicit surrounding memory-control circuit for all `17,760` accesses (`p1_mem_ctrl` `426,240` `K`), plus `p1_init_add32`, `p1_init_cmp32`, `p1_init_start_xor32` (`128 xor[32]` covering `32` `START_STATE_W32` XORs + `32` `WRITE_LANE` `~_lb`), `p1_init_wl_and32` (`16,384 and[32]`), `p1_init_wl_or32` (`8,192 or[32]`), `p1_init_bit_sel` (note: `4x seed64[i] & 0xFFFFFFFFULL` are `caps-v7` `wrap[64]=0` g), and `p1_init_ctrl` (loop/conditional branches only; zero internal function calls).
- `ANCHOR:P2A_STEP`: Hot inner-loop straight-line macro-inlined `SHA256_STEP_K32()` expanded directly inside `sha256_r64_find_collision` on fixed globals `g_s[256]` and `g_ws[31][32]` (`13,009 AND + 5,207 OR + 66,746 XOR = 84,962` 32-lane gates/step across at most `N_STEPS = 10583220855385008279825567335657242624` worst-case steps, since `goto walk_done` may terminate earlier when `S2_CAP`, `R_MAX`, or `MAX_TIDS` hard caps trigger; ZERO function call/return instructions, zero pointer args, compile-time literal indices only).
- `ANCHOR:P2A_S1`: Hot-loop `K = 32, U = 1` Stage-1 `d_1 = 13` zero-bit OR reduction (`12 or[32]`) + `slow = h1 | ep_flag` (`1 or[32]`) = `13 or[32]` (`p2a_s1_or32`), `1` `not_equal[32]` (`p2a_slow_neq32`), and `1` `conditional-branch256` (`p2a_slow_branch`) per step across at most `N_STEPS = 10583220855385008279825567335657242624` worst-case steps (same early `walk_done` exit bound); `oh >> 63` and `oh <<= 1` are compile-time constant shifts (`0` g).
- `ANCHOR:P2A_SUBEP`: 64-step sub-epoch refill (`N_SUB_EP = 165362825865390754372274489619644416` executions): resets `oh = 1ULL` (`0` g), increments `sub_ep` (`p2a_sub_add32` `add[32]`), evaluates `h1 != 0u`, `ep_flag != 0u`, `sub_ep == SUB_EP_MAX` (`p2a_sub_eq32` `3 equal[32]`), and branches (`p2a_sub_branch` `3 conditional-branch256`).
- `ANCHOR:P2A_OUTER`: Outer `2^30`-step epoch boundary (`N_EPOCHS = 9856392494761392734782367326` executions): `g_lane_ep_lo/hi` loaded once per lane (`64` actual reads, conservatively billed at `p2a_out_mem_r64` `160` `load_unsigned(64, 15)` + `p2a_out_mem_w64` `64` `store(64, 15)` over full `1 MiB` domain), explicit surrounding memory-control circuit for all `224` accesses/epoch (`p2a_out_mem_ctrl` `5,376` `K`/epoch), `100 add[64]`, `168 ucmp[64]`, `66 and[64]`, and `104 conditional-branch256`.
- `ANCHOR:P2B_STAGE2`: Stage-2 full DP filter hard-capped at `S2_CAP = 42580927660338119250860681077058438`: entering `if (h1 != 0u)` immediately increments `s2_lo/s2_hi` and tests `if (U128_GE(s2, S2_CAP)) goto walk_done;`, unconditionally bounding Stage-2 body executions by `<= S2_CAP` and outer checks by `<= S2_CAP + 1`: `p2b_s2_or32` (`105 or[32]`, covering `102` exact), `p2b_s2_and32` (`8 and[32]`, covering `4` exact), `p2b_s2_neq32` (`3 not_equal[32]` covering `h1 != 0u`, `dp_mask != 0u`, AND the subsequent `ep_flag != 0u` test on `h1`-only slow events), `p2b_s2_cap_add64` (`2`), `p2b_s2_cap_cmp64` (`4`), `p2b_s2_cap_bit64` (`2`), and `p2b_s2_body_branch` (`6 conditional-branch256` covering `if (h1 != 0u)`, `if (U128_GE(s2, S2_CAP))` incl. `||`/`&&` short-circuit, `if (dp_mask != 0u)`, AND the subsequent `if (ep_flag != 0u)` branch on `h1`-only slow events).
- `ANCHOR:P2C_APPEND`: Packed `uint64_t` DP record append (`g_dp[46000]`, `p2c_dp_write` `store(64, 15)`), `tag47` loads `g_s[120..166]` + macro-inlined `WRITE_LANE` RMW on `g_s[256]` (`p2c_gs_rw` `store(32, 15)`), `g_lane_tid/ep_lo/ep_hi` (`p2c_tid_ep_rw` `store(64, 15)`), local `s0[0..7]`/`xnew[0..7]` (`p2c_local_mem` `32*(MAX_TIDS+1)` `store(32, 15)`), explicit surrounding memory-control circuit for all `28538852` accesses (`p2c_mem_ctrl` `24 * K`/access = `684932448`), plus `p2c_add32`, `p2c_cmp32`, `p2c_start_xor32` (`4*(MAX_TIDS+1) xor[32]`), `p2c_wl_and32` (`1,024*(MAX_TIDS+1) and[32]`), `p2c_wl_or32` (`256*(MAX_TIDS+1) or[32]`, `WRITE_LANE` only), `p2c_tag_or64` (`64*R_MAX or[64]`, `tag=(tag<<1)|bit` + `g_dp=(tag<<17)|tid`), `p2c_bit_sel`, and `p2c_ctrl_branch` (loop/conditional branches only; zero internal function calls), all hard-capped at `MAX_TIDS = 48048` (billed at `MAX_TIDS + 1`).
- `ANCHOR:P3_HEAPSORT`: Non-recursive inline in-place heapsort (`SIFT_DOWN_DP` directly on `g_dp[0 .. dp_cnt - 1]`) + linear adjacent-tag scan over full `1 MiB` domain (`p3_heap_read` `<= 110 * R_MAX` `load_unsigned(64, 15)`, `p3_heap_write` `<= 74 * R_MAX` `store(64, 15)`, explicit surrounding memory-control circuit for all `184 * R_MAX` accesses in `p3_mem_ctrl` at `24 * K`/access, plus `p3_heap_add32`, `p3_heap_bit64`, `p3_heap_cmp64`, and `p3_heap_branch`; zero internal function calls).
- `ANCHOR:P4_RETRACE`: Single-function zero-call inline macro-expanded scalar `F_Y5_W32` checkpointed retrace (`<= 2 * L_cap` in Phase 4a `for (wi = 0..1)` + `<= 10 * DELTA` in Phase 4b `for (ap = 0..9)` clamped checkpoint advances + `<= 4 * DELTA` in Phase 4c 1-copy lockstep = `211899425243998913736753634336571392` inline macro expansions of `F_Y5_W32` with compile-time literal `K[t]`/`W[0..7]` constants, ZERO internal function calls, ZERO variable array indexing inside `F_Y5_W32`; arithmetic billed via exact `clang -E` counts `p4_w32_add32` `504/step`, `p4_w32_xor32` `636/step` + `32 * DELTA` covering all `8 * 2 * DELTA` Phase-4c lockstep `EQ256` XORs + `13 * 8 = 104` non-lockstep Phase-4a/4b/4c/4d `EQ256` XORs + `2` `START_STATE_W32` XORs, `p4_w32_and32` `104/step`, `p4_lock_sel32` `8/side x 4 * DELTA`; Phase 4a `2^30`-step inner epoch loop and Phase 4c lockstep bitwise/equality/control explicitly partitioned by primitive via `p4_walk_isdp_or32` (`IS_DP_W32` OR reductions, `4 or[32]/step x 2 * L_cap`), `p4_walk_isdp_and32` (`IS_DP_W32` AND masks + Phase-4b `mv & 1u`, `3 and[32]/step x 2 * L_cap`), `p4_eq256_or32` (Phase-4c lockstep `EQ256(na, nb)` `7` OR reductions/iter x `2 * DELTA` + all `13 * 7 = 91` non-lockstep `EQ256` ORs + `80` Phase-4b `c |= bit`, billed `7 * (2 * DELTA) + 256` `or[32]`), `p4_lockstep_eq32` (`IS_DP_W32 == 0u` `2 * L_cap` + Phase-4c `side == 0u` & `EQ256 == 0u` `3 * 2 * DELTA` `equal[32]`), `p4_walk_add32` (`1/step` 4a + `2/expansion = 4/pair` 4c), `p4_walk_cmp32` (`4/step` 4a + `5/expansion = 10/pair` 4c `unsigned_compare[32]`), `p4_walk_branch` (`4/step = 8 * L_cap >= 3/step` 4a covering `for` and `IS_DP_W32` `&&` short-circuit + `6/expansion = 12/pair >= 7/pair` 4c covering outer `while`, `side < 2`, `side == 0u`, and `EQ256`); outer `2 * LCAP_EP` epochs (`8` branches/epoch covering `while`, `U128_GE` short-circuit, `hit_dp`, `dep`, `ck_idx`) + Pass-2 128-bit control (`4` branches/step covering `U128_GE` short-circuit) + `wi`/`ap` dispatch billed via `p4_ep_add64`, `p4_ep_sub64` (`U128_SUB` `(1 + 10) * 3 = 33 <= 64 subtract[64]`), `p4_ep_ucmp64`, `p4_ep_bit64`, `p4_ep_or64` (`base_hi`/`phi`/`lim_hi` `or[64]`), `p4_ep_branch`) + `g_ckpt[512][8]` (`p4_ckpt_mem` `4,608` `store(32, 15)`), local `step_lo/step_hi[8]` (`p4_local_mem64` `1,024` `store(64, 15)`), output globals `g_col_xa/xb` + ALL Phase 4d variable-index C array dereferences incl. `vW[t]` schedule and `vW[t]`/`K_SHA[t]` round reads (`p4_out_mem` `4,096` `store(32, 15)` covering `<= 1,952 <= 4,096` accesses for all `R <= 64`), explicit surrounding memory-control circuit for all `9,728` (`4,608 + 1,024 + 4,096`) Phase-4 memory accesses (`p4_mem_ctrl` `233,472` `K`), `p4_out_sel` (`32 select[32]`), and inline Phase 4d 4-compression 2-block verification (`target_compressions = 4` covering EXCLUSIVELY the 4 compressions' SHA-256 arithmetic and bitwise operations (`s0_32/s1_32/S0_32/S1_32/CH_32/MAJ_32` and `vW[t]`/`t1`/`t2`/`e`/`a`/`vcv+a` additions), disjoint from: `p4_verify_eq256` `2,048 unsigned_compare[32]` (all loop tests incl. final exits and all 13 non-lockstep `EQ256 == 0u` checks `<= 820 <= 2,048`), `p4_verify_add32` `2,048 add[32]` (data-dependent NON-COMPRESSION index additions ONLY `<= 1,040 <= 2,048`; constant-trip loop counters and constant index offsets are `0` g fixed wiring, zero overlap with `H = 4`), `p4_verify_ctrl` `2,048 conditional-branch256`, `p4_out_mem` `4,096`, and `p4_mem_ctrl` `233,472`; zero double-counting and zero internal function calls).

## 8. Reproducible Verification Experiment

- `experiments/verify_sha256_r64_k32.py` (`experiment:sha256-r64-k32-mask12`): Self-contained `python-message-pairs-v1` script verifying closed-form `IV -> W[0..7] -> S_8` derivation from public FIPS `IV, K[0..11]`, live symbolic `OptDAG` exact `84,962`-gate (`13,009 AND + 5,207 OR + 66,746 XOR`) count, `1,024/1,024` `K = 32` bitsliced parity vs literal `Y_5*(x)`, `32/32` strict injectivity and explicit `Y_5* <-> S_64` bijection vs complete 2-block 64-byte SHA-256-64, `128/128` `< 87` comparator parity, inline heapsort load/store bounds, `256` un-amplified `E_cal = 64` 12-bit birthday calibration trials, `256/256` distinct 64-byte 12-bit masked (`0xff0f`) 2-block SHA-256-64 DP-retrace collisions, and 256-bit local avalanche/bit-balance diagnostics.

## Appendix A: Verbatim Freestanding ISO C99 Solver (`sha256_r64_k32_dp.c`)

```c
/* Clean-room freestanding ISO C99 SHA-256 r=64 K=32 U=1 bitsliced Y5* DP collision solver.
 * 2-block ordinary collision M(x) = W07 || x (64-byte message, PAD2 = [0x80000000, 0..0, 512]).
 * Closed-form algebraic W07 = inv_w07(IV, S8) from public FIPS 180-4 IV & K[0..11] (zero search).
 * Single-function zero-call design (plain_static = 0, static_inline = 0).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define SHA_ROUNDS   64u
#define R_MAX        46000u
#define MAX_TIDS     48048u
#define DP_D0        112u
#define DP_CMP_BITS  7u
#define DP_T         87u
#define DP_D1        13u
#define SUB_EP_MAX   16777216u
#define N_EPOCHS_LO  0xC8D56508EB3C265EULL
#define N_EPOCHS_HI  0x000000001FD9044BULL
#define S2_CAP_LO    0xD10440C4C271EB86ULL
#define S2_CAP_HI    0x00083366DDC12796ULL
#define LCAP_EP_LO   0x34F72C234F72C300ULL
#define LCAP_EP_HI   0x00000000004F72C2ULL
#define DELTA_EP_LO  0xC234F72C234F72C3ULL
#define DELTA_EP_HI  0x0000000000004F72ULL
#define DELTA_LO     0x08D3DCB0C0000000ULL
#define DELTA_HI     0x000013DCB08D3DCBULL

static const uint32_t K_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t K_SHA[64] = { 0x428A2F98u, 0x71374491u, 0xB5C0FBCFu, 0xE9B5DBA5u, 0x3956C25Bu, 0x59F111F1u, 0x923F82A4u, 0xAB1C5ED5u, 0xD807AA98u, 0x12835B01u, 0x243185BEu, 0x550C7DC3u, 0x72BE5D74u, 0x80DEB1FEu, 0x9BDC06A7u, 0xC19BF174u, 0xE49B69C1u, 0xEFBE4786u, 0x0FC19DC6u, 0x240CA1CCu, 0x2DE92C6Fu, 0x4A7484AAu, 0x5CB0A9DCu, 0x76F988DAu, 0x983E5152u, 0xA831C66Du, 0xB00327C8u, 0xBF597FC7u, 0xC6E00BF3u, 0xD5A79147u, 0x06CA6351u, 0x14292967u, 0x27B70A85u, 0x2E1B2138u, 0x4D2C6DFCu, 0x53380D13u, 0x650A7354u, 0x766A0ABBu, 0x81C2C92Eu, 0x92722C85u, 0xA2BFE8A1u, 0xA81A664Bu, 0xC24B8B70u, 0xC76C51A3u, 0xD192E819u, 0xD6990624u, 0xF40E3585u, 0x106AA070u, 0x19A4C116u, 0x1E376C08u, 0x2748774Cu, 0x34B0BCB5u, 0x391C0CB3u, 0x4ED8AA4Au, 0x5B9CCA4Fu, 0x682E6FF3u, 0x748F82EEu, 0x78A5636Fu, 0x84C87814u, 0x8CC70208u, 0x90BEFFFAu, 0xA4506CEBu, 0xBEF9A3F7u, 0xC67178F2u };
static const uint32_t K_W07[8] = { 0xD8615F64u, 0xCA959486u, 0xC4E5F9B8u, 0x39C4F9A5u, 0x8452CAE5u, 0xB62C227Cu, 0x9B0439C5u, 0xC24C6ECFu };

static uint64_t g_dp[R_MAX];
static uint32_t g_ckpt[512][8];
uint32_t g_col_xa[8];
uint32_t g_col_xb[8];
static uint32_t g_s[256];
static uint32_t g_ws[31][32];
#define W0 (g_ws[0])
#define W1 (g_ws[1])
#define W2 (g_ws[2])
#define W3 (g_ws[3])
#define W4 (g_ws[4])
#define W5 (g_ws[5])
#define W6 (g_ws[6])
#define W7 (g_ws[7])
#define W8 (g_ws[8])
#define W9 (g_ws[9])
#define W10 (g_ws[10])
#define W11 (g_ws[11])
#define W12 (g_ws[12])
#define W13 (g_ws[13])
#define W14 (g_ws[14])
#define W15 (g_ws[15])
#define A0 (g_ws[16])
#define A1 (g_ws[17])
#define A2 (g_ws[18])
#define A3 (g_ws[19])
#define E0 (g_ws[20])
#define E1 (g_ws[21])
#define E2 (g_ws[22])
#define E3 (g_ws[23])
#define FG0 (g_ws[24])
#define FG1 (g_ws[25])
#define AB0 (g_ws[26])
#define AB1 (g_ws[27])
#define T1A (g_ws[28])
#define T1M5 (g_ws[29])
#define S0W8T (g_ws[30])
static uint32_t g_lane_tid[32];
static uint64_t g_lane_ep_lo[32];
static uint64_t g_lane_ep_hi[32];

#define IX(i,r) (((i)+(r))&31u)
#define HA(a,b,s,c) do { uint32_t _x=(a),_y=(b); (s)=_x^_y; (c)=_x&_y; } while(0)
#define HA1(a,b,s,c) do { uint32_t _x=(a),_y=(b); (s)=~(_x^_y); (c)=_x|_y; } while(0)
#define FA(a,b,ci,s,co) do { uint32_t _x=(a),_y=(b),_z=(ci),_p=_x^_y,_q=_x^_z,_r=_p&_q; (s)=_p^_z; (co)=_r^_x; } while(0)
#define PFA(a,b,z,s,cx,cxy) do { uint32_t _x=(a),_y=(b),_z=(z),_p=_x^_y,_q=_x^_z; (s)=~(_p^_z); (cx)=_y; (cxy)=_p|_q; } while(0)
#define PFA30(a,b,z,s,cxy) do { uint32_t _x=(a),_y=(b),_z=(z),_p=_x^_y,_q=_x^_z; (s)=~(_p^_z); (cxy)=_p|_q; } while(0)
#define PFAP(z,x,xy,s,cx,cxy) do { uint32_t _z=(z),_x=(x),_xy=(xy),_q=_x^_z; (s)=~(_xy^_z); (cx)=_x; (cxy)=_xy|_q; } while(0)
#define PFAP30(z,x,xy,s,cxy) do { uint32_t _z=(z),_x=(x),_xy=(xy),_q=_x^_z; (s)=~(_xy^_z); (cxy)=_xy|_q; } while(0)
#define ST0(x,xy,s,co) do { uint32_t _x=(x),_xy=(xy); (s)=_xy; (co)=_x&(~_xy); } while(0)
#define ST1(x,xy,s,co) do { uint32_t _x=(x),_xy=(xy); (s)=~_xy; (co)=_x|_xy; } while(0)
#define ST(z,x,xy,s,co) do { uint32_t _z=(z),_x=(x),_xy=(xy),_g2=_x&(~_xy),_g3=_z&_xy; (s)=_z^_xy; (co)=_g2^_g3; } while(0)
#define MDFA(z,x1,xy1,x2,xy2,s,cx,cxy) do { \
  uint32_t _z=(z),_x1=(x1),_xy1=(xy1),_x2=(x2),_xy2=(xy2); \
  uint32_t _g1=_x1^_z,_g2=_xy1|_g1,_g3=_xy1^_z,_g5=_x2^_g3,_g7=_g5&(~_xy2); \
  (s)=_g3^_xy2; (cx)=_g2^_g3; (cxy)=_g2^_g7; } while(0)
#define MDFA_30(z,x1,xy1,x2,xy2,s,cxy) do { \
  uint32_t _z=(z),_x1=(x1),_xy1=(xy1),_x2=(x2),_xy2=(xy2); \
  uint32_t _g1=_x1^_z,_g2=_xy1|_g1,_g3=_xy1^_z,_g5=_x2^_g3,_g7=_g5&(~_xy2); \
  (s)=_g3^_xy2; (cxy)=_g2^_g7; } while(0)
#define MDFA0(x1,xy1,x2,xy2,s,cx,cxy) do { \
  uint32_t _x1=(x1),_xy1=(xy1),_x2=(x2),_xy2=(xy2); \
  uint32_t _g2=_xy1|_x1,_g5=_x2^_xy1,_g7=_g5&(~_xy2); \
  (s)=_xy1^_xy2; (cx)=_g2^_xy1; (cxy)=_g2^_g7; } while(0)
#define MDFA0_30(x1,xy1,x2,xy2,s,cxy) do { \
  uint32_t _x1=(x1),_xy1=(xy1),_x2=(x2),_xy2=(xy2); \
  uint32_t _g2=_xy1|_x1,_g5=_x2^_xy1,_g7=_g5&(~_xy2); \
  (s)=_xy1^_xy2; (cxy)=_g2^_g7; } while(0)
#define MDFA1(x1,xy1,x2,xy2,s,cx,cxy) do { \
  uint32_t _x1=(x1),_xy1=(xy1),_x2=(x2),_xy2=(xy2); \
  uint32_t _g2=_xy1|(~_x1),_g3=~_xy1,_g5=_x2^_g3,_g7=_g5&(~_xy2); \
  (s)=_g3^_xy2; (cx)=_g2^_g3; (cxy)=_g2^_g7; } while(0)
#define MDFA1_30(x1,xy1,x2,xy2,s,cxy) do { \
  uint32_t _x1=(x1),_xy1=(xy1),_x2=(x2),_xy2=(xy2); \
  uint32_t _g2=_xy1|(~_x1),_g3=~_xy1,_g5=_x2^_g3,_g7=_g5&(~_xy2); \
  (s)=_g3^_xy2; (cxy)=_g2^_g7; } while(0)
#define S0B(X,i) ((X)[IX(i,2u)]^(X)[IX(i,13u)]^(X)[IX(i,22u)])
#define S1B(X,i) ((X)[IX(i,6u)]^(X)[IX(i,11u)]^(X)[IX(i,25u)])
#define s0B_L(X,i) ((X)[IX(i,7u)]^(X)[IX(i,18u)]^(X)[(i)+3u])
#define s0B_H(X,i) ((X)[IX(i,7u)]^(X)[IX(i,18u)])
#define s1B_L(X,i) ((X)[IX(i,17u)]^(X)[IX(i,19u)]^(X)[(i)+10u])
#define s1B_H(X,i) ((X)[IX(i,17u)]^(X)[IX(i,19u)])

#define ADD2_154(D,A,B) do { uint32_t _c; \
  HA((A)[0],(B)[0],(D)[0],_c); \
  FA((A)[1],(B)[1],_c,(D)[1],_c); FA((A)[2],(B)[2],_c,(D)[2],_c); FA((A)[3],(B)[3],_c,(D)[3],_c); \
  FA((A)[4],(B)[4],_c,(D)[4],_c); FA((A)[5],(B)[5],_c,(D)[5],_c); FA((A)[6],(B)[6],_c,(D)[6],_c); \
  FA((A)[7],(B)[7],_c,(D)[7],_c); FA((A)[8],(B)[8],_c,(D)[8],_c); FA((A)[9],(B)[9],_c,(D)[9],_c); \
  FA((A)[10],(B)[10],_c,(D)[10],_c); FA((A)[11],(B)[11],_c,(D)[11],_c); FA((A)[12],(B)[12],_c,(D)[12],_c); \
  FA((A)[13],(B)[13],_c,(D)[13],_c); FA((A)[14],(B)[14],_c,(D)[14],_c); FA((A)[15],(B)[15],_c,(D)[15],_c); \
  FA((A)[16],(B)[16],_c,(D)[16],_c); FA((A)[17],(B)[17],_c,(D)[17],_c); FA((A)[18],(B)[18],_c,(D)[18],_c); \
  FA((A)[19],(B)[19],_c,(D)[19],_c); FA((A)[20],(B)[20],_c,(D)[20],_c); FA((A)[21],(B)[21],_c,(D)[21],_c); \
  FA((A)[22],(B)[22],_c,(D)[22],_c); FA((A)[23],(B)[23],_c,(D)[23],_c); FA((A)[24],(B)[24],_c,(D)[24],_c); \
  FA((A)[25],(B)[25],_c,(D)[25],_c); FA((A)[26],(B)[26],_c,(D)[26],_c); FA((A)[27],(B)[27],_c,(D)[27],_c); \
  FA((A)[28],(B)[28],_c,(D)[28],_c); FA((A)[29],(B)[29],_c,(D)[29],_c); FA((A)[30],(B)[30],_c,(D)[30],_c); \
  (D)[31]=(A)[31]^(B)[31]^_c; } while(0)

#define A3_IN(i,T1,A,B,ABC,ABP,u,v,w) do { \
  uint32_t _ab=(A)[i]^(B)[i]; (ABC)[i]=_ab; \
  (u)=(T1)[i]; (v)=S0B(A,i); (w)=(B)[i]^(_ab&(ABP)[i]); } while(0)
#define A3_MID(i,D,T1,A,B,ABC,ABP) do { \
  uint32_t _u,_v,_w,_p; A3_IN(i,T1,A,B,ABC,ABP,_u,_v,_w); _p=_u^_v; \
  MDFA(_w,_u,_p,_cx,_cxy,(D)[i],_cx,_cxy); } while(0)
#define ADD3_MAJ(D,T1,A,B,ABC,ABP) do { uint32_t _c0,_c1,_cx,_cxy,_u,_v,_w,_t,_p1,_p2; \
  A3_IN(0,T1,A,B,ABC,ABP,_u,_v,_w); FA(_u,_v,_w,(D)[0],_c0); \
  A3_IN(1,T1,A,B,ABC,ABP,_u,_v,_w); FA(_u,_v,_w,_t,_c1); HA(_t,_c0,(D)[1],_c0); \
  A3_IN(2,T1,A,B,ABC,ABP,_u,_v,_w); _p1=_u^_v; _p2=_c0^_c1; MDFA(_w,_u,_p1,_c0,_p2,(D)[2],_cx,_cxy); \
  A3_MID(3,D,T1,A,B,ABC,ABP); A3_MID(4,D,T1,A,B,ABC,ABP); A3_MID(5,D,T1,A,B,ABC,ABP); A3_MID(6,D,T1,A,B,ABC,ABP); \
  A3_MID(7,D,T1,A,B,ABC,ABP); A3_MID(8,D,T1,A,B,ABC,ABP); A3_MID(9,D,T1,A,B,ABC,ABP); A3_MID(10,D,T1,A,B,ABC,ABP); \
  A3_MID(11,D,T1,A,B,ABC,ABP); A3_MID(12,D,T1,A,B,ABC,ABP); A3_MID(13,D,T1,A,B,ABC,ABP); A3_MID(14,D,T1,A,B,ABC,ABP); \
  A3_MID(15,D,T1,A,B,ABC,ABP); A3_MID(16,D,T1,A,B,ABC,ABP); A3_MID(17,D,T1,A,B,ABC,ABP); A3_MID(18,D,T1,A,B,ABC,ABP); \
  A3_MID(19,D,T1,A,B,ABC,ABP); A3_MID(20,D,T1,A,B,ABC,ABP); A3_MID(21,D,T1,A,B,ABC,ABP); A3_MID(22,D,T1,A,B,ABC,ABP); \
  A3_MID(23,D,T1,A,B,ABC,ABP); A3_MID(24,D,T1,A,B,ABC,ABP); A3_MID(25,D,T1,A,B,ABC,ABP); A3_MID(26,D,T1,A,B,ABC,ABP); \
  A3_MID(27,D,T1,A,B,ABC,ABP); A3_MID(28,D,T1,A,B,ABC,ABP); A3_MID(29,D,T1,A,B,ABC,ABP); \
  A3_IN(30,T1,A,B,ABC,ABP,_u,_v,_w); _p1=_u^_v; MDFA_30(_w,_u,_p1,_cx,_cxy,(D)[30],_c0); \
  A3_IN(31,T1,A,B,ABC,ABP,_u,_v,_w); (D)[31]=_u^_v^_w^_c0; } while(0)

#define W4_MID(i,D,a,b,c,d) do { uint32_t _a=(a),_b=(b),_c=(c),_d=(d),_p=_a^_b,_s1; \
  MDFA(_c,_a,_p,_cx,_cxy,_s1,_cx,_cxy); FA(_s1,_d,_cs,(D)[i],_cs); } while(0)
#define W_SCHED_429(D,_W16,_W15,_W7,_W2) do { uint32_t _cs,_c1,_cx,_cxy; \
  { uint32_t _a=(_W16)[0],_b=s0B_L(_W15,0),_c=(_W7)[0],_d=s1B_L(_W2,0),_s1; FA(_a,_b,_c,_s1,_cs); HA(_s1,_d,(D)[0],_c1); } \
  { uint32_t _a=(_W16)[1],_b=s0B_L(_W15,1),_c=(_W7)[1],_d=s1B_L(_W2,1),_p1=_a^_b,_p2=_c^_d,_s1; MDFA(_cs,_a,_p1,_c,_p2,_s1,_cx,_cxy); HA(_s1,_c1,(D)[1],_cs); } \
  W4_MID(2,D,(_W16)[2],s0B_L(_W15,2),(_W7)[2],s1B_L(_W2,2)); W4_MID(3,D,(_W16)[3],s0B_L(_W15,3),(_W7)[3],s1B_L(_W2,3)); \
  W4_MID(4,D,(_W16)[4],s0B_L(_W15,4),(_W7)[4],s1B_L(_W2,4)); W4_MID(5,D,(_W16)[5],s0B_L(_W15,5),(_W7)[5],s1B_L(_W2,5)); \
  W4_MID(6,D,(_W16)[6],s0B_L(_W15,6),(_W7)[6],s1B_L(_W2,6)); W4_MID(7,D,(_W16)[7],s0B_L(_W15,7),(_W7)[7],s1B_L(_W2,7)); \
  W4_MID(8,D,(_W16)[8],s0B_L(_W15,8),(_W7)[8],s1B_L(_W2,8)); W4_MID(9,D,(_W16)[9],s0B_L(_W15,9),(_W7)[9],s1B_L(_W2,9)); \
  W4_MID(10,D,(_W16)[10],s0B_L(_W15,10),(_W7)[10],s1B_L(_W2,10)); W4_MID(11,D,(_W16)[11],s0B_L(_W15,11),(_W7)[11],s1B_L(_W2,11)); \
  W4_MID(12,D,(_W16)[12],s0B_L(_W15,12),(_W7)[12],s1B_L(_W2,12)); W4_MID(13,D,(_W16)[13],s0B_L(_W15,13),(_W7)[13],s1B_L(_W2,13)); \
  W4_MID(14,D,(_W16)[14],s0B_L(_W15,14),(_W7)[14],s1B_L(_W2,14)); W4_MID(15,D,(_W16)[15],s0B_L(_W15,15),(_W7)[15],s1B_L(_W2,15)); \
  W4_MID(16,D,(_W16)[16],s0B_L(_W15,16),(_W7)[16],s1B_L(_W2,16)); W4_MID(17,D,(_W16)[17],s0B_L(_W15,17),(_W7)[17],s1B_L(_W2,17)); \
  W4_MID(18,D,(_W16)[18],s0B_L(_W15,18),(_W7)[18],s1B_L(_W2,18)); W4_MID(19,D,(_W16)[19],s0B_L(_W15,19),(_W7)[19],s1B_L(_W2,19)); \
  W4_MID(20,D,(_W16)[20],s0B_L(_W15,20),(_W7)[20],s1B_L(_W2,20)); W4_MID(21,D,(_W16)[21],s0B_L(_W15,21),(_W7)[21],s1B_L(_W2,21)); \
  W4_MID(22,D,(_W16)[22],s0B_L(_W15,22),(_W7)[22],s1B_H(_W2,22)); W4_MID(23,D,(_W16)[23],s0B_L(_W15,23),(_W7)[23],s1B_H(_W2,23)); \
  W4_MID(24,D,(_W16)[24],s0B_L(_W15,24),(_W7)[24],s1B_H(_W2,24)); W4_MID(25,D,(_W16)[25],s0B_L(_W15,25),(_W7)[25],s1B_H(_W2,25)); \
  W4_MID(26,D,(_W16)[26],s0B_L(_W15,26),(_W7)[26],s1B_H(_W2,26)); W4_MID(27,D,(_W16)[27],s0B_L(_W15,27),(_W7)[27],s1B_H(_W2,27)); \
  W4_MID(28,D,(_W16)[28],s0B_L(_W15,28),(_W7)[28],s1B_H(_W2,28)); W4_MID(29,D,(_W16)[29],s0B_H(_W15,29),(_W7)[29],s1B_H(_W2,29)); \
  { uint32_t _a=(_W16)[30],_b=s0B_H(_W15,30),_c=(_W7)[30],_d=s1B_H(_W2,30),_p=_a^_b,_s1; MDFA_30(_c,_a,_p,_cx,_cxy,_s1,_c1); FA(_s1,_d,_cs,(D)[30],_cs); } \
  (D)[31]=(_W16)[31]^s0B_H(_W15,31)^(_W7)[31]^s1B_H(_W2,31)^_cs^_c1; } while(0)

#define T1_IN(i,E,F,G,H,FGC,FGP,W,u,v,hx,hxy) do { \
  uint32_t _fg=(F)[i]^(G)[i]; (FGC)[i]=_fg; \
  (u)=S1B(E,i); (v)=(W)[i]; (hx)=(H)[i]; (hxy)=(FGP)[i]^((E)[i]&_fg); } while(0)
#define T1_00(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); ST0(_hx,_hxy,_s1,_c0); FA(_u,_v,_s1,(D)[i],_c1); } while(0)
#define T1_01(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); ST1(_hx,_hxy,_s1,_c0); FA(_u,_v,_s1,(D)[i],_c1); } while(0)
#define T1_10(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_p,_s1; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); _p=_u^_v; MDFA(_c0,_hx,_hxy,_u,_p,_s1,_cx0,_cxy0); HA(_s1,_c1,(D)[i],_c0); } while(0)
#define T1_11(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_p,_s1; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); _p=_u^_v; MDFA(_c0,_hx,_hxy,_u,_p,_s1,_cx0,_cxy0); HA1(_s1,_c1,(D)[i],_c0); } while(0)
#define T1_A0(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); MDFA(_c0,_hx,_hxy,_cx0,_cxy0,_s1,_cx0,_cxy0); FA(_s1,_u,_v,(D)[i],_c0); } while(0)
#define T1_A1(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); MDFA(_c0,_hx,_hxy,_cx0,_cxy0,_s1,_cx0,_cxy0); PFA(_s1,_u,_v,(D)[i],_cx1,_cxy1); } while(0)
#define T1_B0(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1,_s2; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); ST0(_hx,_hxy,_s1,_c0); MDFA(_s1,_cx0,_cxy0,_cx1,_cxy1,_s2,_cx0,_cxy0); FA(_s2,_u,_v,(D)[i],_c1); } while(0)
#define T1_B1(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1,_s2; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); ST1(_hx,_hxy,_s1,_c0); MDFA(_s1,_cx0,_cxy0,_cx1,_cxy1,_s2,_cx0,_cxy0); FA(_s2,_u,_v,(D)[i],_c1); } while(0)
#define T1_C0(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1,_s2; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); MDFA(_c0,_hx,_hxy,_cx0,_cxy0,_s1,_cx0,_cxy0); FA(_s1,_u,_v,_s2,_c0); HA(_s2,_c1,(D)[i],_c1); } while(0)
#define T1_C1(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1,_s2; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); MDFA(_c0,_hx,_hxy,_cx0,_cxy0,_s1,_cx0,_cxy0); FA(_s1,_u,_v,_s2,_c0); HA1(_s2,_c1,(D)[i],_c1); } while(0)
#define T1_E0(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_p1,_p2,_s1,_oc0=_c0; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); _p1=_u^_v; _p2=_oc0^_c1; MDFA0_30(_hx,_hxy,_cx0,_cxy0,_s1,_c0); MDFA_30(_s1,_u,_p1,_oc0,_p2,(D)[i],_c1); } while(0)
#define T1_E1(i,D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy,_s1,_s2; T1_IN(i,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); MDFA_30(_c0,_hx,_hxy,_cx0,_cxy0,_s1,_c0); PFA30(_s1,_u,_v,_s2,_cx0); HA(_s2,_c1,(D)[i],_c1); } while(0)
#define T1_31_20(D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy; T1_IN(31,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); (void)_hx; (D)[31]=_u^_v^_hxy^_c0^_c1; } while(0)
#define T1_31_21(D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy; T1_IN(31,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); (void)_hx; (D)[31]=~(_u^_v^_hxy^_c0^_c1); } while(0)
#define T1_31_30(D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy; T1_IN(31,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); (void)_hx; (D)[31]=_u^_v^_hxy^_c0^_c1^_cx0; } while(0)
#define T1_31_31(D,E,F,G,H,FC,FP,W) do { uint32_t _u,_v,_hx,_hxy; T1_IN(31,E,F,G,H,FC,FP,W,_u,_v,_hx,_hxy); (void)_hx; (D)[31]=~(_u^_v^_hxy^_c0^_c1^_cx0); } while(0)

#define T1_RUN(D,E,F,G,H,FC,FP,W,p0,p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13,p14,p15,p16,p17,p18,p19,p20,p21,p22,p23,p24,p25,p26,p27,p28,p29,p30,m31) do { uint32_t _c0=0u,_c1=0u,_cx0=0u,_cxy0=0u,_cx1=0u,_cxy1=0u; (void)_cx1;(void)_cxy1; T1_##p0(0,D,E,F,G,H,FC,FP,W); T1_##p1(1,D,E,F,G,H,FC,FP,W); T1_##p2(2,D,E,F,G,H,FC,FP,W); T1_##p3(3,D,E,F,G,H,FC,FP,W); T1_##p4(4,D,E,F,G,H,FC,FP,W); T1_##p5(5,D,E,F,G,H,FC,FP,W); T1_##p6(6,D,E,F,G,H,FC,FP,W); T1_##p7(7,D,E,F,G,H,FC,FP,W); T1_##p8(8,D,E,F,G,H,FC,FP,W); T1_##p9(9,D,E,F,G,H,FC,FP,W); T1_##p10(10,D,E,F,G,H,FC,FP,W); T1_##p11(11,D,E,F,G,H,FC,FP,W); T1_##p12(12,D,E,F,G,H,FC,FP,W); T1_##p13(13,D,E,F,G,H,FC,FP,W); T1_##p14(14,D,E,F,G,H,FC,FP,W); T1_##p15(15,D,E,F,G,H,FC,FP,W); T1_##p16(16,D,E,F,G,H,FC,FP,W); T1_##p17(17,D,E,F,G,H,FC,FP,W); T1_##p18(18,D,E,F,G,H,FC,FP,W); T1_##p19(19,D,E,F,G,H,FC,FP,W); T1_##p20(20,D,E,F,G,H,FC,FP,W); T1_##p21(21,D,E,F,G,H,FC,FP,W); T1_##p22(22,D,E,F,G,H,FC,FP,W); T1_##p23(23,D,E,F,G,H,FC,FP,W); T1_##p24(24,D,E,F,G,H,FC,FP,W); T1_##p25(25,D,E,F,G,H,FC,FP,W); T1_##p26(26,D,E,F,G,H,FC,FP,W); T1_##p27(27,D,E,F,G,H,FC,FP,W); T1_##p28(28,D,E,F,G,H,FC,FP,W); T1_##p29(29,D,E,F,G,H,FC,FP,W); T1_##p30(30,D,E,F,G,H,FC,FP,W); T1_31_##m31(D,E,F,G,H,FC,FP,W); } while(0)

#define SHA256_STEP_K32() do { \
  uint32_t *X0=g_s+0,*X1=g_s+32,*X2=g_s+64,*X3=g_s+96,*X4=g_s+128,*X5=g_s+160,*X6=g_s+192,*X7=g_s+224; \
  S0W8T[0]=X0[2]^X0[13]; S0W8T[1]=X0[3]^X0[14]; S0W8T[2]=X0[4]^X0[15]; S0W8T[3]=X0[5]^X0[16]; S0W8T[4]=X0[6]^X0[17]; S0W8T[5]=X0[7]^X0[18]; S0W8T[6]=X0[8]^X0[19]; S0W8T[7]=X0[9]^X0[20]; S0W8T[8]=X0[10]^X0[21]; S0W8T[9]=X0[11]^X0[22]; S0W8T[10]=X0[12]^X0[23]; S0W8T[11]=X0[13]^X0[24]; S0W8T[12]=X0[14]^X0[25]; S0W8T[13]=X0[15]^X0[26]; S0W8T[14]=X0[16]^X0[27]; S0W8T[15]=X0[17]^X0[28]; S0W8T[16]=X0[18]^X0[29]; S0W8T[17]=X0[19]^X0[30]; S0W8T[18]=X0[20]^X0[31]; S0W8T[19]=X0[21]^X0[0]; S0W8T[20]=X0[22]^X0[1]; S0W8T[21]=X0[23]^X0[2]; S0W8T[22]=X0[24]^X0[3]; S0W8T[23]=X0[25]^X0[4]; S0W8T[24]=X0[26]^X0[5]; S0W8T[25]=X0[27]^X0[6]; S0W8T[26]=X0[28]^X0[7]; S0W8T[27]=X0[29]^X0[8]; S0W8T[28]=X0[30]^X0[9]; S0W8T[29]=X0[31]^X0[10]; S0W8T[30]=X0[0]^X0[11]; S0W8T[31]=X0[1]^X0[12]; \
  { uint32_t _v1=S1B(X0,0u); uint32_t _v2,_v3; HA(X1[0],_v1,_v2,_v3); E2[0]=_v2; uint32_t _v4=S1B(X0,1u); uint32_t _v5,_v6; FA(_v3,X1[1],_v4,_v5,_v6); E2[1]=_v5; uint32_t _v7=S1B(X0,2u); uint32_t _v8,_v9; FA(_v6,X1[2],_v7,_v8,_v9); E2[2]=_v8; uint32_t _v10=S1B(X0,3u); uint32_t _v11,_v12; FA(_v9,X1[3],_v10,_v11,_v12); E2[3]=_v11; uint32_t _v13=S1B(X0,4u); uint32_t _v14,_v15; FA(_v12,X1[4],_v13,_v14,_v15); E2[4]=_v14; uint32_t _v16=S1B(X0,5u); uint32_t _v17,_v18; FA(_v15,X1[5],_v16,_v17,_v18); E2[5]=_v17; uint32_t _v19=S1B(X0,6u); uint32_t _v20,_v21; FA(_v18,X1[6],_v19,_v20,_v21); E2[6]=_v20; uint32_t _v22=S1B(X0,7u); uint32_t _v23,_v24; FA(_v21,X1[7],_v22,_v23,_v24); E2[7]=_v23; uint32_t _v25=S1B(X0,8u); uint32_t _v26,_v27; FA(_v24,X1[8],_v25,_v26,_v27); E2[8]=_v26; uint32_t _v28=S1B(X0,9u); uint32_t _v29,_v30; FA(_v27,X1[9],_v28,_v29,_v30); E2[9]=_v29; uint32_t _v31=S1B(X0,10u); uint32_t _v32,_v33; FA(_v30,X1[10],_v31,_v32,_v33); E2[10]=_v32; uint32_t _v34=S1B(X0,11u); uint32_t _v35,_v36; FA(_v33,X1[11],_v34,_v35,_v36); E2[11]=_v35; uint32_t _v37=S1B(X0,12u); uint32_t _v38,_v39; FA(_v36,X1[12],_v37,_v38,_v39); E2[12]=_v38; uint32_t _v40=S1B(X0,13u); uint32_t _v41,_v42; FA(_v39,X1[13],_v40,_v41,_v42); E2[13]=_v41; uint32_t _v43=S1B(X0,14u); uint32_t _v44,_v45; FA(_v42,X1[14],_v43,_v44,_v45); E2[14]=_v44; uint32_t _v46=S1B(X0,15u); uint32_t _v47,_v48; FA(_v45,X1[15],_v46,_v47,_v48); E2[15]=_v47; uint32_t _v49=S1B(X0,16u); uint32_t _v50,_v51; FA(_v48,X1[16],_v49,_v50,_v51); E2[16]=_v50; uint32_t _v52=S1B(X0,17u); uint32_t _v53,_v54; FA(_v51,X1[17],_v52,_v53,_v54); E2[17]=_v53; uint32_t _v55=S1B(X0,18u); uint32_t _v56,_v57; FA(_v54,X1[18],_v55,_v56,_v57); E2[18]=_v56; uint32_t _v58=S1B(X0,19u); uint32_t _v59,_v60; FA(_v57,X1[19],_v58,_v59,_v60); E2[19]=_v59; uint32_t _v61=S1B(X0,20u); uint32_t _v62,_v63; FA(_v60,X1[20],_v61,_v62,_v63); E2[20]=_v62; uint32_t _v64=S1B(X0,21u); uint32_t _v65,_v66; FA(_v63,X1[21],_v64,_v65,_v66); E2[21]=_v65; uint32_t _v67=S1B(X0,22u); uint32_t _v68,_v69; FA(_v66,X1[22],_v67,_v68,_v69); E2[22]=_v68; uint32_t _v70=S1B(X0,23u); uint32_t _v71,_v72; FA(_v69,X1[23],_v70,_v71,_v72); E2[23]=_v71; uint32_t _v73=S1B(X0,24u); uint32_t _v74,_v75; FA(_v72,X1[24],_v73,_v74,_v75); E2[24]=_v74; uint32_t _v76=S1B(X0,25u); uint32_t _v77,_v78; FA(_v75,X1[25],_v76,_v77,_v78); E2[25]=_v77; uint32_t _v79=S1B(X0,26u); uint32_t _v80,_v81; FA(_v78,X1[26],_v79,_v80,_v81); E2[26]=_v80; uint32_t _v82=S1B(X0,27u); uint32_t _v83,_v84; FA(_v81,X1[27],_v82,_v83,_v84); E2[27]=_v83; uint32_t _v85=S1B(X0,28u); uint32_t _v86,_v87; FA(_v84,X1[28],_v85,_v86,_v87); E2[28]=_v86; uint32_t _v88=S1B(X0,29u); uint32_t _v89,_v90; FA(_v87,X1[29],_v88,_v89,_v90); E2[29]=_v89; uint32_t _v91=S1B(X0,30u); uint32_t _v92,_v93; FA(_v90,X1[30],_v91,_v92,_v93); E2[30]=_v92; E2[31]=(S1B(X0,31u))^(X1[31])^(_v93); } \
  { uint32_t _v1=(S0W8T[0]^X0[22]); uint32_t _v2,_v3; HA(_v1,E2[0],_v2,_v3); A2[0]=_v2; uint32_t _v4=(S0W8T[1]^X0[23]); uint32_t _v5,_v6; FA(_v3,_v4,E2[1],_v5,_v6); A2[1]=_v5; uint32_t _v7=(S0W8T[2]^X0[24]); uint32_t _v8,_v9; FA(_v6,_v7,E2[2],_v8,_v9); A2[2]=_v8; uint32_t _v10=(S0W8T[3]^X0[25]); uint32_t _v11,_v12; FA(_v9,_v10,E2[3],_v11,_v12); A2[3]=_v11; uint32_t _v13=(S0W8T[4]^X0[26]); uint32_t _v14,_v15; FA(_v12,_v13,E2[4],_v14,_v15); A2[4]=_v14; uint32_t _v16=(S0W8T[5]^X0[27]); uint32_t _v17,_v18; FA(_v15,_v16,E2[5],_v17,_v18); A2[5]=_v17; uint32_t _v19=(S0W8T[6]^X0[28]); uint32_t _v20,_v21; FA(_v18,_v19,E2[6],_v20,_v21); A2[6]=_v20; uint32_t _v22=(S0W8T[7]^X0[29]); uint32_t _v23,_v24; FA(_v21,_v22,E2[7],_v23,_v24); A2[7]=_v23; uint32_t _v25=(S0W8T[8]^X0[30]); uint32_t _v26,_v27; FA(_v24,_v25,E2[8],_v26,_v27); A2[8]=_v26; uint32_t _v28=(S0W8T[9]^X0[31]); uint32_t _v29,_v30; FA(_v27,_v28,E2[9],_v29,_v30); A2[9]=_v29; uint32_t _v31=(S0W8T[10]^X0[0]); uint32_t _v32,_v33; FA(_v30,_v31,E2[10],_v32,_v33); A2[10]=_v32; uint32_t _v34=(S0W8T[11]^X0[1]); uint32_t _v35,_v36; FA(_v33,_v34,E2[11],_v35,_v36); A2[11]=_v35; uint32_t _v37=(S0W8T[12]^X0[2]); uint32_t _v38,_v39; FA(_v36,_v37,E2[12],_v38,_v39); A2[12]=_v38; uint32_t _v40=(S0W8T[13]^X0[3]); uint32_t _v41,_v42; FA(_v39,_v40,E2[13],_v41,_v42); A2[13]=_v41; uint32_t _v43=(S0W8T[14]^X0[4]); uint32_t _v44,_v45; FA(_v42,_v43,E2[14],_v44,_v45); A2[14]=_v44; uint32_t _v46=(S0W8T[15]^X0[5]); uint32_t _v47,_v48; FA(_v45,_v46,E2[15],_v47,_v48); A2[15]=_v47; uint32_t _v49=(S0W8T[16]^X0[6]); uint32_t _v50,_v51; FA(_v48,_v49,E2[16],_v50,_v51); A2[16]=_v50; uint32_t _v52=(S0W8T[17]^X0[7]); uint32_t _v53,_v54; FA(_v51,_v52,E2[17],_v53,_v54); A2[17]=_v53; uint32_t _v55=(S0W8T[18]^X0[8]); uint32_t _v56,_v57; FA(_v54,_v55,E2[18],_v56,_v57); A2[18]=_v56; uint32_t _v58=(S0W8T[19]^X0[9]); uint32_t _v59,_v60; FA(_v57,_v58,E2[19],_v59,_v60); A2[19]=_v59; uint32_t _v61=(S0W8T[20]^X0[10]); uint32_t _v62,_v63; FA(_v60,_v61,E2[20],_v62,_v63); A2[20]=_v62; uint32_t _v64=(S0W8T[21]^X0[11]); uint32_t _v65,_v66; FA(_v63,_v64,E2[21],_v65,_v66); A2[21]=_v65; uint32_t _v67=(S0W8T[22]^X0[12]); uint32_t _v68,_v69; FA(_v66,_v67,E2[22],_v68,_v69); A2[22]=_v68; uint32_t _v70=(S0W8T[23]^X0[13]); uint32_t _v71,_v72; FA(_v69,_v70,E2[23],_v71,_v72); A2[23]=_v71; uint32_t _v73=(S0W8T[24]^X0[14]); uint32_t _v74,_v75; FA(_v72,_v73,E2[24],_v74,_v75); A2[24]=_v74; uint32_t _v76=(S0W8T[25]^X0[15]); uint32_t _v77,_v78; FA(_v75,_v76,E2[25],_v77,_v78); A2[25]=_v77; uint32_t _v79=(S0W8T[26]^X0[16]); uint32_t _v80,_v81; FA(_v78,_v79,E2[26],_v80,_v81); A2[26]=_v80; uint32_t _v82=(S0W8T[27]^X0[17]); uint32_t _v83,_v84; FA(_v81,_v82,E2[27],_v83,_v84); A2[27]=_v83; uint32_t _v85=(S0W8T[28]^X0[18]); uint32_t _v86,_v87; FA(_v84,_v85,E2[28],_v86,_v87); A2[28]=_v86; uint32_t _v88=(S0W8T[29]^X0[19]); uint32_t _v89,_v90; FA(_v87,_v88,E2[29],_v89,_v90); A2[29]=_v89; uint32_t _v91=(S0W8T[30]^X0[20]); uint32_t _v92,_v93; FA(_v90,_v91,E2[30],_v92,_v93); A2[30]=_v92; A2[31]=(E2[31])^((S0W8T[31]^X0[21]))^(_v93); } \
  { uint32_t _v1=S1B(E2,0u); uint32_t _v2=((~E2[0])|X0[0]); uint32_t _v3,_v5,_v4; PFA(X2[0],_v2,_v1,_v3,_v5,_v4); E3[0]=_v3; uint32_t _v6=S1B(E2,1u); uint32_t _v7=(E2[1]&X0[1]); uint32_t _v8,_v10,_v9; PFAP(X2[1],_v5,_v4,_v8,_v10,_v9); uint32_t _v11,_v12; FA(_v8,_v7,_v6,_v11,_v12); E3[1]=_v11; uint32_t _v13=S1B(E2,2u); uint32_t _v14=((~E2[2])|X0[2]); uint32_t _v15=(_v12)^(X2[2]); uint32_t _v16,_v17; HA(_v14,_v13,_v16,_v17); uint32_t _v18,_v20,_v19; MDFA(_v16,_v12,_v15,_v10,_v9,_v18,_v20,_v19); E3[2]=_v18; uint32_t _v21=S1B(E2,3u); uint32_t _v22=((~E2[3])|X0[3]); uint32_t _v23=(_v17)^(X2[3]); uint32_t _v24,_v25; HA1(_v22,_v21,_v24,_v25); uint32_t _v26,_v28,_v27; MDFA(_v24,_v17,_v23,_v20,_v19,_v26,_v28,_v27); E3[3]=_v26; uint32_t _v29=S1B(E2,4u); uint32_t _v30=((~E2[4])|X0[4]); uint32_t _v31=(_v25)^(X2[4]); uint32_t _v32,_v33; HA1(_v30,_v29,_v32,_v33); uint32_t _v34,_v36,_v35; MDFA(_v32,_v25,_v31,_v28,_v27,_v34,_v36,_v35); E3[4]=_v34; uint32_t _v37=S1B(E2,5u); uint32_t _v38=((~E2[5])|X0[5]); uint32_t _v39=(_v33)^(X2[5]); uint32_t _v40,_v41; HA1(_v38,_v37,_v40,_v41); uint32_t _v42,_v44,_v43; MDFA(_v40,_v33,_v39,_v36,_v35,_v42,_v44,_v43); E3[5]=_v42; uint32_t _v45=S1B(E2,6u); uint32_t _v46=(E2[6]&X0[6]); uint32_t _v47=(_v41)^(X2[6]); uint32_t _v48,_v49; HA1(_v46,_v45,_v48,_v49); uint32_t _v50,_v52,_v51; MDFA(_v48,_v41,_v47,_v44,_v43,_v50,_v52,_v51); E3[6]=_v50; uint32_t _v53=S1B(E2,7u); uint32_t _v54=(E2[7]&X0[7]); uint32_t _v55=(_v49)^(X2[7]); uint32_t _v56,_v57; HA1(_v54,_v53,_v56,_v57); uint32_t _v58,_v60,_v59; MDFA(_v56,_v49,_v55,_v52,_v51,_v58,_v60,_v59); E3[7]=_v58; uint32_t _v61=S1B(E2,8u); uint32_t _v62=(E2[8]&X0[8]); uint32_t _v63=(_v57)^(X2[8]); uint32_t _v64,_v65; HA1(_v62,_v61,_v64,_v65); uint32_t _v66,_v68,_v67; MDFA(_v64,_v57,_v63,_v60,_v59,_v66,_v68,_v67); E3[8]=_v66; uint32_t _v69=S1B(E2,9u); uint32_t _v70=((~E2[9])|X0[9]); uint32_t _v71=(_v65)^(X2[9]); uint32_t _v72,_v73; HA1(_v70,_v69,_v72,_v73); uint32_t _v74,_v76,_v75; MDFA(_v72,_v65,_v71,_v68,_v67,_v74,_v76,_v75); E3[9]=_v74; uint32_t _v77=S1B(E2,10u); uint32_t _v78=(E2[10]&X0[10]); uint32_t _v79=(_v73)^(X2[10]); uint32_t _v80,_v81; HA1(_v78,_v77,_v80,_v81); uint32_t _v82,_v84,_v83; MDFA(_v80,_v73,_v79,_v76,_v75,_v82,_v84,_v83); E3[10]=_v82; uint32_t _v85=S1B(E2,11u); uint32_t _v86=(E2[11]&X0[11]); uint32_t _v87=(_v81)^(X2[11]); uint32_t _v88,_v89; HA(_v86,_v85,_v88,_v89); uint32_t _v90,_v92,_v91; MDFA(_v88,_v81,_v87,_v84,_v83,_v90,_v92,_v91); E3[11]=_v90; uint32_t _v93=S1B(E2,12u); uint32_t _v94=(E2[12]&X0[12]); uint32_t _v95=(_v89)^(X2[12]); uint32_t _v96,_v97; HA(_v94,_v93,_v96,_v97); uint32_t _v98,_v100,_v99; MDFA(_v96,_v89,_v95,_v92,_v91,_v98,_v100,_v99); E3[12]=_v98; uint32_t _v101=S1B(E2,13u); uint32_t _v102=(E2[13]&X0[13]); uint32_t _v103=(_v97)^(X2[13]); uint32_t _v104,_v105; HA(_v102,_v101,_v104,_v105); uint32_t _v106,_v108,_v107; MDFA(_v104,_v97,_v103,_v100,_v99,_v106,_v108,_v107); E3[13]=_v106; uint32_t _v109=S1B(E2,14u); uint32_t _v110=(E2[14]&X0[14]); uint32_t _v111=(_v105)^(X2[14]); uint32_t _v112,_v113; HA(_v110,_v109,_v112,_v113); uint32_t _v114,_v116,_v115; MDFA(_v112,_v105,_v111,_v108,_v107,_v114,_v116,_v115); E3[14]=_v114; uint32_t _v117=S1B(E2,15u); uint32_t _v118=((~E2[15])|X0[15]); uint32_t _v119=(_v113)^(X2[15]); uint32_t _v120,_v121; HA(_v118,_v117,_v120,_v121); uint32_t _v122,_v124,_v123; MDFA(_v120,_v113,_v119,_v116,_v115,_v122,_v124,_v123); E3[15]=_v122; uint32_t _v125=S1B(E2,16u); uint32_t _v126=((~E2[16])|X0[16]); uint32_t _v127=(_v121)^(X2[16]); uint32_t _v128,_v129; HA1(_v126,_v125,_v128,_v129); uint32_t _v130,_v132,_v131; MDFA(_v128,_v121,_v127,_v124,_v123,_v130,_v132,_v131); E3[16]=_v130; uint32_t _v133=S1B(E2,17u); uint32_t _v134=((~E2[17])|X0[17]); uint32_t _v135=(_v129)^(X2[17]); uint32_t _v136,_v137; HA(_v134,_v133,_v136,_v137); uint32_t _v138,_v140,_v139; MDFA(_v136,_v129,_v135,_v132,_v131,_v138,_v140,_v139); E3[17]=_v138; uint32_t _v141=S1B(E2,18u); uint32_t _v142=(E2[18]&X0[18]); uint32_t _v143=(_v137)^(X2[18]); uint32_t _v144,_v145; HA1(_v142,_v141,_v144,_v145); uint32_t _v146,_v148,_v147; MDFA(_v144,_v137,_v143,_v140,_v139,_v146,_v148,_v147); E3[18]=_v146; uint32_t _v149=S1B(E2,19u); uint32_t _v150=(E2[19]&X0[19]); uint32_t _v151=(_v145)^(X2[19]); uint32_t _v152,_v153; HA(_v150,_v149,_v152,_v153); uint32_t _v154,_v156,_v155; MDFA(_v152,_v145,_v151,_v148,_v147,_v154,_v156,_v155); E3[19]=_v154; uint32_t _v157=S1B(E2,20u); uint32_t _v158=((~E2[20])|X0[20]); uint32_t _v159=(_v153)^(X2[20]); uint32_t _v160,_v161; HA(_v158,_v157,_v160,_v161); uint32_t _v162,_v164,_v163; MDFA(_v160,_v153,_v159,_v156,_v155,_v162,_v164,_v163); E3[20]=_v162; uint32_t _v165=S1B(E2,21u); uint32_t _v166=((~E2[21])|X0[21]); uint32_t _v167=(_v161)^(X2[21]); uint32_t _v168,_v169; HA1(_v166,_v165,_v168,_v169); uint32_t _v170,_v172,_v171; MDFA(_v168,_v161,_v167,_v164,_v163,_v170,_v172,_v171); E3[21]=_v170; uint32_t _v173=S1B(E2,22u); uint32_t _v174=((~E2[22])|X0[22]); uint32_t _v175=(_v169)^(X2[22]); uint32_t _v176,_v177; HA(_v174,_v173,_v176,_v177); uint32_t _v178,_v180,_v179; MDFA(_v176,_v169,_v175,_v172,_v171,_v178,_v180,_v179); E3[22]=_v178; uint32_t _v181=S1B(E2,23u); uint32_t _v182=((~E2[23])|X0[23]); uint32_t _v183=(_v177)^(X2[23]); uint32_t _v184,_v185; HA(_v182,_v181,_v184,_v185); uint32_t _v186,_v188,_v187; MDFA(_v184,_v177,_v183,_v180,_v179,_v186,_v188,_v187); E3[23]=_v186; uint32_t _v189=S1B(E2,24u); uint32_t _v190=(E2[24]&X0[24]); uint32_t _v191=(_v185)^(X2[24]); uint32_t _v192,_v193; HA1(_v190,_v189,_v192,_v193); uint32_t _v194,_v196,_v195; MDFA(_v192,_v185,_v191,_v188,_v187,_v194,_v196,_v195); E3[24]=_v194; uint32_t _v197=S1B(E2,25u); uint32_t _v198=((~E2[25])|X0[25]); uint32_t _v199=(_v193)^(X2[25]); uint32_t _v200,_v201; HA1(_v198,_v197,_v200,_v201); uint32_t _v202,_v204,_v203; MDFA(_v200,_v193,_v199,_v196,_v195,_v202,_v204,_v203); E3[25]=_v202; uint32_t _v205=S1B(E2,26u); uint32_t _v206=(E2[26]&X0[26]); uint32_t _v207=(_v201)^(X2[26]); uint32_t _v208,_v209; HA1(_v206,_v205,_v208,_v209); uint32_t _v210,_v212,_v211; MDFA(_v208,_v201,_v207,_v204,_v203,_v210,_v212,_v211); E3[26]=_v210; uint32_t _v213=S1B(E2,27u); uint32_t _v214=((~E2[27])|X0[27]); uint32_t _v215=(_v209)^(X2[27]); uint32_t _v216,_v217; HA1(_v214,_v213,_v216,_v217); uint32_t _v218,_v220,_v219; MDFA(_v216,_v209,_v215,_v212,_v211,_v218,_v220,_v219); E3[27]=_v218; uint32_t _v221=S1B(E2,28u); uint32_t _v222=(E2[28]&X0[28]); uint32_t _v223=(_v217)^(X2[28]); uint32_t _v224,_v225; HA(_v222,_v221,_v224,_v225); uint32_t _v226,_v228,_v227; MDFA(_v224,_v217,_v223,_v220,_v219,_v226,_v228,_v227); E3[28]=_v226; uint32_t _v229=S1B(E2,29u); uint32_t _v230=((~E2[29])|X0[29]); uint32_t _v231=(_v225)^(X2[29]); uint32_t _v232,_v233; HA(_v230,_v229,_v232,_v233); uint32_t _v234,_v236,_v235; MDFA(_v232,_v225,_v231,_v228,_v227,_v234,_v236,_v235); E3[29]=_v234; uint32_t _v237=S1B(E2,30u); uint32_t _v238=(E2[30]&X0[30]); uint32_t _v239=(_v233)^(X2[30]); uint32_t _v240,_v241; HA1(_v238,_v237,_v240,_v241); uint32_t _v242,_v243; MDFA_30(_v240,_v233,_v239,_v236,_v235,_v242,_v243); E3[30]=_v242; E3[31]=~((S1B(E2,31u))^(((~E2[31])|X0[31]))^(X2[31])^(_v241)^(_v243)); } \
  AB0[0]=A2[0]^X0[0]; AB0[1]=A2[1]^X0[1]; AB0[2]=A2[2]^X0[2]; AB0[3]=A2[3]^X0[3]; AB0[4]=A2[4]^X0[4]; AB0[5]=A2[5]^X0[5]; AB0[6]=A2[6]^X0[6]; AB0[7]=A2[7]^X0[7]; AB0[8]=A2[8]^X0[8]; AB0[9]=A2[9]^X0[9]; AB0[10]=A2[10]^X0[10]; AB0[11]=A2[11]^X0[11]; AB0[12]=A2[12]^X0[12]; AB0[13]=A2[13]^X0[13]; AB0[14]=A2[14]^X0[14]; AB0[15]=A2[15]^X0[15]; AB0[16]=A2[16]^X0[16]; AB0[17]=A2[17]^X0[17]; AB0[18]=A2[18]^X0[18]; AB0[19]=A2[19]^X0[19]; AB0[20]=A2[20]^X0[20]; AB0[21]=A2[21]^X0[21]; AB0[22]=A2[22]^X0[22]; AB0[23]=A2[23]^X0[23]; AB0[24]=A2[24]^X0[24]; AB0[25]=A2[25]^X0[25]; AB0[26]=A2[26]^X0[26]; AB0[27]=A2[27]^X0[27]; AB0[28]=A2[28]^X0[28]; AB0[29]=A2[29]^X0[29]; AB0[30]=A2[30]^X0[30]; AB0[31]=A2[31]^X0[31]; \
  { uint32_t _v1=S0B(A2,0u); uint32_t _v2=(A2[0]&X0[0]); uint32_t _v3,_v4; FA(_v2,_v1,E3[0],_v3,_v4); A3[0]=_v3; uint32_t _v5=S0B(A2,1u); uint32_t _v6=(A2[1]&X0[1]); uint32_t _v7,_v8; HA(_v4,_v6,_v7,_v8); uint32_t _v9,_v10; FA(_v7,_v5,E3[1],_v9,_v10); A3[1]=_v9; uint32_t _v11=S0B(A2,2u); uint32_t _v12=(A2[2]&X0[2]); uint32_t _v13=(_v10)^(_v8); uint32_t _v14=(_v12)^(_v11); uint32_t _v15,_v17,_v16; MDFA(E3[2],_v12,_v14,_v10,_v13,_v15,_v17,_v16); A3[2]=_v15; uint32_t _v18=S0B(A2,3u); uint32_t _v19=(A2[3]&X0[3]); uint32_t _v20=(_v19)^(_v18); uint32_t _v21,_v23,_v22; MDFA(E3[3],_v19,_v20,_v17,_v16,_v21,_v23,_v22); A3[3]=_v21; uint32_t _v24=S0B(A2,4u); uint32_t _v25=(A2[4]&X0[4]); uint32_t _v26=(_v25)^(_v24); uint32_t _v27,_v29,_v28; MDFA(E3[4],_v25,_v26,_v23,_v22,_v27,_v29,_v28); A3[4]=_v27; uint32_t _v30=S0B(A2,5u); uint32_t _v31=(A2[5]&X0[5]); uint32_t _v32=(_v31)^(_v30); uint32_t _v33,_v35,_v34; MDFA(E3[5],_v31,_v32,_v29,_v28,_v33,_v35,_v34); A3[5]=_v33; uint32_t _v36=S0B(A2,6u); uint32_t _v37=(A2[6]&X0[6]); uint32_t _v38=(_v37)^(_v36); uint32_t _v39,_v41,_v40; MDFA(E3[6],_v37,_v38,_v35,_v34,_v39,_v41,_v40); A3[6]=_v39; uint32_t _v42=S0B(A2,7u); uint32_t _v43=(A2[7]&X0[7]); uint32_t _v44=(_v43)^(_v42); uint32_t _v45,_v47,_v46; MDFA(E3[7],_v43,_v44,_v41,_v40,_v45,_v47,_v46); A3[7]=_v45; uint32_t _v48=S0B(A2,8u); uint32_t _v49=(A2[8]&X0[8]); uint32_t _v50=(_v49)^(_v48); uint32_t _v51,_v53,_v52; MDFA(E3[8],_v49,_v50,_v47,_v46,_v51,_v53,_v52); A3[8]=_v51; uint32_t _v54=S0B(A2,9u); uint32_t _v55=(A2[9]&X0[9]); uint32_t _v56=(_v55)^(_v54); uint32_t _v57,_v59,_v58; MDFA(E3[9],_v55,_v56,_v53,_v52,_v57,_v59,_v58); A3[9]=_v57; uint32_t _v60=S0B(A2,10u); uint32_t _v61=(A2[10]&X0[10]); uint32_t _v62=(_v61)^(_v60); uint32_t _v63,_v65,_v64; MDFA(E3[10],_v61,_v62,_v59,_v58,_v63,_v65,_v64); A3[10]=_v63; uint32_t _v66=S0B(A2,11u); uint32_t _v67=(A2[11]&X0[11]); uint32_t _v68=(_v67)^(_v66); uint32_t _v69,_v71,_v70; MDFA(E3[11],_v67,_v68,_v65,_v64,_v69,_v71,_v70); A3[11]=_v69; uint32_t _v72=S0B(A2,12u); uint32_t _v73=(A2[12]&X0[12]); uint32_t _v74=(_v73)^(_v72); uint32_t _v75,_v77,_v76; MDFA(E3[12],_v73,_v74,_v71,_v70,_v75,_v77,_v76); A3[12]=_v75; uint32_t _v78=S0B(A2,13u); uint32_t _v79=(A2[13]&X0[13]); uint32_t _v80=(_v79)^(_v78); uint32_t _v81,_v83,_v82; MDFA(E3[13],_v79,_v80,_v77,_v76,_v81,_v83,_v82); A3[13]=_v81; uint32_t _v84=S0B(A2,14u); uint32_t _v85=(A2[14]&X0[14]); uint32_t _v86=(_v85)^(_v84); uint32_t _v87,_v89,_v88; MDFA(E3[14],_v85,_v86,_v83,_v82,_v87,_v89,_v88); A3[14]=_v87; uint32_t _v90=S0B(A2,15u); uint32_t _v91=(A2[15]&X0[15]); uint32_t _v92=(_v91)^(_v90); uint32_t _v93,_v95,_v94; MDFA(E3[15],_v91,_v92,_v89,_v88,_v93,_v95,_v94); A3[15]=_v93; uint32_t _v96=S0B(A2,16u); uint32_t _v97=(A2[16]&X0[16]); uint32_t _v98=(_v97)^(_v96); uint32_t _v99,_v101,_v100; MDFA(E3[16],_v97,_v98,_v95,_v94,_v99,_v101,_v100); A3[16]=_v99; uint32_t _v102=S0B(A2,17u); uint32_t _v103=(A2[17]&X0[17]); uint32_t _v104=(_v103)^(_v102); uint32_t _v105,_v107,_v106; MDFA(E3[17],_v103,_v104,_v101,_v100,_v105,_v107,_v106); A3[17]=_v105; uint32_t _v108=S0B(A2,18u); uint32_t _v109=(A2[18]&X0[18]); uint32_t _v110=(_v109)^(_v108); uint32_t _v111,_v113,_v112; MDFA(E3[18],_v109,_v110,_v107,_v106,_v111,_v113,_v112); A3[18]=_v111; uint32_t _v114=S0B(A2,19u); uint32_t _v115=(A2[19]&X0[19]); uint32_t _v116=(_v115)^(_v114); uint32_t _v117,_v119,_v118; MDFA(E3[19],_v115,_v116,_v113,_v112,_v117,_v119,_v118); A3[19]=_v117; uint32_t _v120=S0B(A2,20u); uint32_t _v121=(A2[20]&X0[20]); uint32_t _v122=(_v121)^(_v120); uint32_t _v123,_v125,_v124; MDFA(E3[20],_v121,_v122,_v119,_v118,_v123,_v125,_v124); A3[20]=_v123; uint32_t _v126=S0B(A2,21u); uint32_t _v127=(A2[21]&X0[21]); uint32_t _v128=(_v127)^(_v126); uint32_t _v129,_v131,_v130; MDFA(E3[21],_v127,_v128,_v125,_v124,_v129,_v131,_v130); A3[21]=_v129; uint32_t _v132=S0B(A2,22u); uint32_t _v133=(A2[22]&X0[22]); uint32_t _v134=(_v133)^(_v132); uint32_t _v135,_v137,_v136; MDFA(E3[22],_v133,_v134,_v131,_v130,_v135,_v137,_v136); A3[22]=_v135; uint32_t _v138=S0B(A2,23u); uint32_t _v139=(A2[23]&X0[23]); uint32_t _v140=(_v139)^(_v138); uint32_t _v141,_v143,_v142; MDFA(E3[23],_v139,_v140,_v137,_v136,_v141,_v143,_v142); A3[23]=_v141; uint32_t _v144=S0B(A2,24u); uint32_t _v145=(A2[24]&X0[24]); uint32_t _v146=(_v145)^(_v144); uint32_t _v147,_v149,_v148; MDFA(E3[24],_v145,_v146,_v143,_v142,_v147,_v149,_v148); A3[24]=_v147; uint32_t _v150=S0B(A2,25u); uint32_t _v151=(A2[25]&X0[25]); uint32_t _v152=(_v151)^(_v150); uint32_t _v153,_v155,_v154; MDFA(E3[25],_v151,_v152,_v149,_v148,_v153,_v155,_v154); A3[25]=_v153; uint32_t _v156=S0B(A2,26u); uint32_t _v157=(A2[26]&X0[26]); uint32_t _v158=(_v157)^(_v156); uint32_t _v159,_v161,_v160; MDFA(E3[26],_v157,_v158,_v155,_v154,_v159,_v161,_v160); A3[26]=_v159; uint32_t _v162=S0B(A2,27u); uint32_t _v163=(A2[27]&X0[27]); uint32_t _v164=(_v163)^(_v162); uint32_t _v165,_v167,_v166; MDFA(E3[27],_v163,_v164,_v161,_v160,_v165,_v167,_v166); A3[27]=_v165; uint32_t _v168=S0B(A2,28u); uint32_t _v169=(A2[28]&X0[28]); uint32_t _v170=(_v169)^(_v168); uint32_t _v171,_v173,_v172; MDFA(E3[28],_v169,_v170,_v167,_v166,_v171,_v173,_v172); A3[28]=_v171; uint32_t _v174=S0B(A2,29u); uint32_t _v175=(A2[29]&X0[29]); uint32_t _v176=(_v175)^(_v174); uint32_t _v177,_v179,_v178; MDFA(E3[29],_v175,_v176,_v173,_v172,_v177,_v179,_v178); A3[29]=_v177; uint32_t _v180=S0B(A2,30u); uint32_t _v181=(A2[30]&X0[30]); uint32_t _v182=(_v181)^(_v180); uint32_t _v183,_v184; MDFA_30(E3[30],_v181,_v182,_v179,_v178,_v183,_v184); A3[30]=_v183; A3[31]=(E3[31])^(S0B(A2,31u))^((A2[31]&X0[31]))^(_v184); } \
  FG1[0]=E2[0]^X0[0]; FG1[1]=E2[1]^X0[1]; FG1[2]=E2[2]^X0[2]; FG1[3]=E2[3]^X0[3]; FG1[4]=E2[4]^X0[4]; FG1[5]=E2[5]^X0[5]; FG1[6]=E2[6]^X0[6]; FG1[7]=E2[7]^X0[7]; FG1[8]=E2[8]^X0[8]; FG1[9]=E2[9]^X0[9]; FG1[10]=E2[10]^X0[10]; FG1[11]=E2[11]^X0[11]; FG1[12]=E2[12]^X0[12]; FG1[13]=E2[13]^X0[13]; FG1[14]=E2[14]^X0[14]; FG1[15]=E2[15]^X0[15]; FG1[16]=E2[16]^X0[16]; FG1[17]=E2[17]^X0[17]; FG1[18]=E2[18]^X0[18]; FG1[19]=E2[19]^X0[19]; FG1[20]=E2[20]^X0[20]; FG1[21]=E2[21]^X0[21]; FG1[22]=E2[22]^X0[22]; FG1[23]=E2[23]^X0[23]; FG1[24]=E2[24]^X0[24]; FG1[25]=E2[25]^X0[25]; FG1[26]=E2[26]^X0[26]; FG1[27]=E2[27]^X0[27]; FG1[28]=E2[28]^X0[28]; FG1[29]=E2[29]^X0[29]; FG1[30]=E2[30]^X0[30]; FG1[31]=E2[31]^X0[31]; \
  { uint32_t _v1=S1B(E3,0u); uint32_t _v2=(X0[0]^(E3[0]&FG1[0])); uint32_t _v3,_v4; FA(X3[0],_v2,_v1,_v3,_v4); E0[0]=_v3; uint32_t _v5=S1B(E3,1u); uint32_t _v6=(X0[1]^(E3[1]&FG1[1])); uint32_t _v7,_v8; HA(_v4,X3[1],_v7,_v8); uint32_t _v9,_v10; FA(_v7,_v6,_v5,_v9,_v10); E0[1]=_v9; uint32_t _v11=S1B(E3,2u); uint32_t _v12=(X0[2]^(E3[2]&FG1[2])); uint32_t _v13=(_v10)^(_v8); uint32_t _v14=(X3[2])^(_v12); uint32_t _v15,_v17,_v16; MDFA(_v11,X3[2],_v14,_v10,_v13,_v15,_v17,_v16); E0[2]=_v15; uint32_t _v18=S1B(E3,3u); uint32_t _v19=(X0[3]^(E3[3]&FG1[3])); uint32_t _v20=(X3[3])^(_v19); uint32_t _v21,_v23,_v22; MDFA(_v18,X3[3],_v20,_v17,_v16,_v21,_v23,_v22); E0[3]=_v21; uint32_t _v24=S1B(E3,4u); uint32_t _v25=(X0[4]^(E3[4]&FG1[4])); uint32_t _v26=(X3[4])^(_v25); uint32_t _v27,_v29,_v28; MDFA(_v24,X3[4],_v26,_v23,_v22,_v27,_v29,_v28); E0[4]=_v27; uint32_t _v30=S1B(E3,5u); uint32_t _v31=(X0[5]^(E3[5]&FG1[5])); uint32_t _v32=(X3[5])^(_v31); uint32_t _v33,_v35,_v34; MDFA(_v30,X3[5],_v32,_v29,_v28,_v33,_v35,_v34); E0[5]=_v33; uint32_t _v36=S1B(E3,6u); uint32_t _v37=(X0[6]^(E3[6]&FG1[6])); uint32_t _v38=(X3[6])^(_v37); uint32_t _v39,_v41,_v40; MDFA(_v36,X3[6],_v38,_v35,_v34,_v39,_v41,_v40); E0[6]=_v39; uint32_t _v42=S1B(E3,7u); uint32_t _v43=(X0[7]^(E3[7]&FG1[7])); uint32_t _v44=(X3[7])^(_v43); uint32_t _v45,_v47,_v46; MDFA(_v42,X3[7],_v44,_v41,_v40,_v45,_v47,_v46); E0[7]=_v45; uint32_t _v48=S1B(E3,8u); uint32_t _v49=(X0[8]^(E3[8]&FG1[8])); uint32_t _v50=(X3[8])^(_v49); uint32_t _v51,_v53,_v52; MDFA(_v48,X3[8],_v50,_v47,_v46,_v51,_v53,_v52); E0[8]=_v51; uint32_t _v54=S1B(E3,9u); uint32_t _v55=(X0[9]^(E3[9]&FG1[9])); uint32_t _v56=(X3[9])^(_v55); uint32_t _v57,_v59,_v58; MDFA(_v54,X3[9],_v56,_v53,_v52,_v57,_v59,_v58); E0[9]=_v57; uint32_t _v60=S1B(E3,10u); uint32_t _v61=(X0[10]^(E3[10]&FG1[10])); uint32_t _v62=(X3[10])^(_v61); uint32_t _v63,_v65,_v64; MDFA(_v60,X3[10],_v62,_v59,_v58,_v63,_v65,_v64); E0[10]=_v63; uint32_t _v66=S1B(E3,11u); uint32_t _v67=(X0[11]^(E3[11]&FG1[11])); uint32_t _v68=(X3[11])^(_v67); uint32_t _v69,_v71,_v70; MDFA(_v66,X3[11],_v68,_v65,_v64,_v69,_v71,_v70); E0[11]=_v69; uint32_t _v72=S1B(E3,12u); uint32_t _v73=(X0[12]^(E3[12]&FG1[12])); uint32_t _v74=(X3[12])^(_v73); uint32_t _v75,_v77,_v76; MDFA(_v72,X3[12],_v74,_v71,_v70,_v75,_v77,_v76); E0[12]=_v75; uint32_t _v78=S1B(E3,13u); uint32_t _v79=(X0[13]^(E3[13]&FG1[13])); uint32_t _v80=(X3[13])^(_v79); uint32_t _v81,_v83,_v82; MDFA(_v78,X3[13],_v80,_v77,_v76,_v81,_v83,_v82); E0[13]=_v81; uint32_t _v84=S1B(E3,14u); uint32_t _v85=(X0[14]^(E3[14]&FG1[14])); uint32_t _v86=(X3[14])^(_v85); uint32_t _v87,_v89,_v88; MDFA(_v84,X3[14],_v86,_v83,_v82,_v87,_v89,_v88); E0[14]=_v87; uint32_t _v90=S1B(E3,15u); uint32_t _v91=(X0[15]^(E3[15]&FG1[15])); uint32_t _v92=(X3[15])^(_v91); uint32_t _v93,_v95,_v94; MDFA(_v90,X3[15],_v92,_v89,_v88,_v93,_v95,_v94); E0[15]=_v93; uint32_t _v96=S1B(E3,16u); uint32_t _v97=(X0[16]^(E3[16]&FG1[16])); uint32_t _v98=(X3[16])^(_v97); uint32_t _v99,_v101,_v100; MDFA(_v96,X3[16],_v98,_v95,_v94,_v99,_v101,_v100); E0[16]=_v99; uint32_t _v102=S1B(E3,17u); uint32_t _v103=(X0[17]^(E3[17]&FG1[17])); uint32_t _v104=(X3[17])^(_v103); uint32_t _v105,_v107,_v106; MDFA(_v102,X3[17],_v104,_v101,_v100,_v105,_v107,_v106); E0[17]=_v105; uint32_t _v108=S1B(E3,18u); uint32_t _v109=(X0[18]^(E3[18]&FG1[18])); uint32_t _v110=(X3[18])^(_v109); uint32_t _v111,_v113,_v112; MDFA(_v108,X3[18],_v110,_v107,_v106,_v111,_v113,_v112); E0[18]=_v111; uint32_t _v114=S1B(E3,19u); uint32_t _v115=(X0[19]^(E3[19]&FG1[19])); uint32_t _v116=(X3[19])^(_v115); uint32_t _v117,_v119,_v118; MDFA(_v114,X3[19],_v116,_v113,_v112,_v117,_v119,_v118); E0[19]=_v117; uint32_t _v120=S1B(E3,20u); uint32_t _v121=(X0[20]^(E3[20]&FG1[20])); uint32_t _v122=(X3[20])^(_v121); uint32_t _v123,_v125,_v124; MDFA(_v120,X3[20],_v122,_v119,_v118,_v123,_v125,_v124); E0[20]=_v123; uint32_t _v126=S1B(E3,21u); uint32_t _v127=(X0[21]^(E3[21]&FG1[21])); uint32_t _v128=(X3[21])^(_v127); uint32_t _v129,_v131,_v130; MDFA(_v126,X3[21],_v128,_v125,_v124,_v129,_v131,_v130); E0[21]=_v129; uint32_t _v132=S1B(E3,22u); uint32_t _v133=(X0[22]^(E3[22]&FG1[22])); uint32_t _v134=(X3[22])^(_v133); uint32_t _v135,_v137,_v136; MDFA(_v132,X3[22],_v134,_v131,_v130,_v135,_v137,_v136); E0[22]=_v135; uint32_t _v138=S1B(E3,23u); uint32_t _v139=(X0[23]^(E3[23]&FG1[23])); uint32_t _v140=(X3[23])^(_v139); uint32_t _v141,_v143,_v142; MDFA(_v138,X3[23],_v140,_v137,_v136,_v141,_v143,_v142); E0[23]=_v141; uint32_t _v144=S1B(E3,24u); uint32_t _v145=(X0[24]^(E3[24]&FG1[24])); uint32_t _v146=(X3[24])^(_v145); uint32_t _v147,_v149,_v148; MDFA(_v144,X3[24],_v146,_v143,_v142,_v147,_v149,_v148); E0[24]=_v147; uint32_t _v150=S1B(E3,25u); uint32_t _v151=(X0[25]^(E3[25]&FG1[25])); uint32_t _v152=(X3[25])^(_v151); uint32_t _v153,_v155,_v154; MDFA(_v150,X3[25],_v152,_v149,_v148,_v153,_v155,_v154); E0[25]=_v153; uint32_t _v156=S1B(E3,26u); uint32_t _v157=(X0[26]^(E3[26]&FG1[26])); uint32_t _v158=(X3[26])^(_v157); uint32_t _v159,_v161,_v160; MDFA(_v156,X3[26],_v158,_v155,_v154,_v159,_v161,_v160); E0[26]=_v159; uint32_t _v162=S1B(E3,27u); uint32_t _v163=(X0[27]^(E3[27]&FG1[27])); uint32_t _v164=(X3[27])^(_v163); uint32_t _v165,_v167,_v166; MDFA(_v162,X3[27],_v164,_v161,_v160,_v165,_v167,_v166); E0[27]=_v165; uint32_t _v168=S1B(E3,28u); uint32_t _v169=(X0[28]^(E3[28]&FG1[28])); uint32_t _v170=(X3[28])^(_v169); uint32_t _v171,_v173,_v172; MDFA(_v168,X3[28],_v170,_v167,_v166,_v171,_v173,_v172); E0[28]=_v171; uint32_t _v174=S1B(E3,29u); uint32_t _v175=(X0[29]^(E3[29]&FG1[29])); uint32_t _v176=(X3[29])^(_v175); uint32_t _v177,_v179,_v178; MDFA(_v174,X3[29],_v176,_v173,_v172,_v177,_v179,_v178); E0[29]=_v177; uint32_t _v180=S1B(E3,30u); uint32_t _v181=(X0[30]^(E3[30]&FG1[30])); uint32_t _v182=(X3[30])^(_v181); uint32_t _v183,_v184; MDFA_30(_v180,X3[30],_v182,_v179,_v178,_v183,_v184); E0[30]=_v183; E0[31]=(S1B(E3,31u))^((X0[31]^(E3[31]&FG1[31])))^(X3[31])^(_v184); } \
  ADD3_MAJ(A0,E0,A3,A2,AB1,AB0); \
  T1_RUN(T1A,E0,E3,E2,X0,FG0,FG1,X4,00,10,A1,B0,C1,C1,C1,C0,C1,C0,C1,C1,C1,C0,C1,C0,C0,C1,C1,C1,C1,C1,C0,C1,C0,C1,C0,C0,C1,C1,E1,30); \
  ADD2_154(E1,X0,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,X5,00,11,A1,B1,C1,C1,C1,C1,C1,C0,C0,C0,C1,C1,C0,C1,C0,C1,C1,C1,C1,C0,C1,C1,C0,C0,C0,C0,C0,C0,E0,21); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,X6,01,11,A1,B0,C0,C1,C0,C1,C0,C1,C1,C0,C0,C0,C0,C0,C0,C0,C1,C1,C1,C0,C1,C1,C1,C1,C0,C1,C1,C0,E0,21); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,X7,00,10,A1,B0,C1,C1,C1,C0,C1,C0,C0,C0,C1,C1,C1,C1,C1,C1,C0,C1,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,E1,31); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  { uint32_t _v1=s1B_L(X6,0u); uint32_t _v2,_v3; HA(_v1,X1[0],_v2,_v3); W0[0]=_v2; uint32_t _v4=s1B_L(X6,1u); uint32_t _v5,_v6; FA(_v3,_v4,X1[1],_v5,_v6); W0[1]=_v5; uint32_t _v7=s1B_L(X6,2u); uint32_t _v8,_v9; FA(_v6,_v7,X1[2],_v8,_v9); W0[2]=_v8; uint32_t _v10=s1B_L(X6,3u); uint32_t _v11,_v12; FA(_v9,_v10,X1[3],_v11,_v12); W0[3]=_v11; uint32_t _v13=s1B_L(X6,4u); uint32_t _v14,_v15; FA(_v12,_v13,X1[4],_v14,_v15); W0[4]=_v14; uint32_t _v16=s1B_L(X6,5u); uint32_t _v17,_v18; FA(_v15,_v16,X1[5],_v17,_v18); W0[5]=_v17; uint32_t _v19=s1B_L(X6,6u); uint32_t _v20,_v21; FA(_v18,_v19,X1[6],_v20,_v21); W0[6]=_v20; uint32_t _v22=s1B_L(X6,7u); uint32_t _v23,_v25,_v24; PFA(_v21,_v22,X1[7],_v23,_v25,_v24); W0[7]=_v23; uint32_t _v26=s1B_L(X6,8u); uint32_t _v27,_v28; ST0(_v25,_v24,_v27,_v28); uint32_t _v29,_v30; FA(_v27,_v26,X1[8],_v29,_v30); W0[8]=_v29; uint32_t _v31=s1B_L(X6,9u); uint32_t _v32,_v33; HA1(_v30,_v28,_v32,_v33); uint32_t _v34,_v35; FA(_v32,_v31,X1[9],_v34,_v35); W0[9]=_v34; uint32_t _v36=s1B_L(X6,10u); uint32_t _v37,_v38; HA(_v35,_v33,_v37,_v38); uint32_t _v39,_v40; FA(_v37,_v36,X1[10],_v39,_v40); W0[10]=_v39; uint32_t _v41=s1B_L(X6,11u); uint32_t _v42,_v43; HA1(_v40,_v38,_v42,_v43); uint32_t _v44,_v45; FA(_v42,_v41,X1[11],_v44,_v45); W0[11]=_v44; uint32_t _v46=s1B_L(X6,12u); uint32_t _v47,_v48; HA(_v45,_v43,_v47,_v48); uint32_t _v49,_v50; FA(_v47,_v46,X1[12],_v49,_v50); W0[12]=_v49; uint32_t _v51=s1B_L(X6,13u); uint32_t _v52,_v53; HA(_v50,_v48,_v52,_v53); uint32_t _v54,_v55; FA(_v52,_v51,X1[13],_v54,_v55); W0[13]=_v54; uint32_t _v56=s1B_L(X6,14u); uint32_t _v57,_v58; HA(_v55,_v53,_v57,_v58); uint32_t _v59,_v60; FA(_v57,_v56,X1[14],_v59,_v60); W0[14]=_v59; uint32_t _v61=s1B_L(X6,15u); uint32_t _v62,_v63; HA1(_v60,_v58,_v62,_v63); uint32_t _v64,_v65; FA(_v62,_v61,X1[15],_v64,_v65); W0[15]=_v64; uint32_t _v66=s1B_L(X6,16u); uint32_t _v67,_v68; HA1(_v65,_v63,_v67,_v68); uint32_t _v69,_v70; FA(_v67,_v66,X1[16],_v69,_v70); W0[16]=_v69; uint32_t _v71=s1B_L(X6,17u); uint32_t _v72,_v73; HA1(_v70,_v68,_v72,_v73); uint32_t _v74,_v75; FA(_v72,_v71,X1[17],_v74,_v75); W0[17]=_v74; uint32_t _v76=s1B_L(X6,18u); uint32_t _v77,_v78; HA1(_v75,_v73,_v77,_v78); uint32_t _v79,_v80; FA(_v77,_v76,X1[18],_v79,_v80); W0[18]=_v79; uint32_t _v81=s1B_L(X6,19u); uint32_t _v82,_v83; HA(_v80,_v78,_v82,_v83); uint32_t _v84,_v85; FA(_v82,_v81,X1[19],_v84,_v85); W0[19]=_v84; uint32_t _v86=s1B_L(X6,20u); uint32_t _v87,_v88; HA(_v85,_v83,_v87,_v88); uint32_t _v89,_v90; FA(_v87,_v86,X1[20],_v89,_v90); W0[20]=_v89; uint32_t _v91=s1B_L(X6,21u); uint32_t _v92,_v93; HA(_v90,_v88,_v92,_v93); uint32_t _v94,_v95; FA(_v92,_v91,X1[21],_v94,_v95); W0[21]=_v94; uint32_t _v96=s1B_H(X6,22u); uint32_t _v97,_v98; HA1(_v95,_v93,_v97,_v98); uint32_t _v99,_v100; FA(_v97,_v96,X1[22],_v99,_v100); W0[22]=_v99; uint32_t _v101=s1B_H(X6,23u); uint32_t _v102,_v103; HA(_v100,_v98,_v102,_v103); uint32_t _v104,_v105; FA(_v102,_v101,X1[23],_v104,_v105); W0[23]=_v104; uint32_t _v106=s1B_H(X6,24u); uint32_t _v107,_v108; HA(_v105,_v103,_v107,_v108); uint32_t _v109,_v110; FA(_v107,_v106,X1[24],_v109,_v110); W0[24]=_v109; uint32_t _v111=s1B_H(X6,25u); uint32_t _v112,_v113; HA1(_v110,_v108,_v112,_v113); uint32_t _v114,_v115; FA(_v112,_v111,X1[25],_v114,_v115); W0[25]=_v114; uint32_t _v116=s1B_H(X6,26u); uint32_t _v117,_v118; HA(_v115,_v113,_v117,_v118); uint32_t _v119,_v120; FA(_v117,_v116,X1[26],_v119,_v120); W0[26]=_v119; uint32_t _v121=s1B_H(X6,27u); uint32_t _v122,_v123; HA1(_v120,_v118,_v122,_v123); uint32_t _v124,_v125; FA(_v122,_v121,X1[27],_v124,_v125); W0[27]=_v124; uint32_t _v126=s1B_H(X6,28u); uint32_t _v127,_v128; HA(_v125,_v123,_v127,_v128); uint32_t _v129,_v130; FA(_v127,_v126,X1[28],_v129,_v130); W0[28]=_v129; uint32_t _v131=s1B_H(X6,29u); uint32_t _v132,_v133; HA(_v130,_v128,_v132,_v133); uint32_t _v134,_v135; FA(_v132,_v131,X1[29],_v134,_v135); W0[29]=_v134; uint32_t _v136=s1B_H(X6,30u); uint32_t _v137,_v138; HA(_v135,_v133,_v137,_v138); uint32_t _v139,_v140; PFA30(_v137,_v136,X1[30],_v139,_v140); W0[30]=_v139; W0[31]=(X1[31])^(s1B_H(X6,31u))^(_v138)^(_v140); } \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W0,01,10,A0,A0,A0,A0,A1,B1,C1,C0,C0,C1,C0,C1,C1,C0,C1,C1,C0,C1,C1,C0,C0,C1,C0,C0,C1,C0,C0,C1,E1,31); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  { uint32_t _v1=s1B_L(X7,0u); uint32_t _v2,_v3; HA1(_v1,X2[0],_v2,_v3); W1[0]=_v2; uint32_t _v4=s1B_L(X7,1u); uint32_t _v5,_v7,_v6; PFA(_v3,_v4,X2[1],_v5,_v7,_v6); W1[1]=_v5; uint32_t _v8=s1B_L(X7,2u); uint32_t _v9,_v10; ST0(_v7,_v6,_v9,_v10); uint32_t _v11,_v12; FA(_v9,_v8,X2[2],_v11,_v12); W1[2]=_v11; uint32_t _v13=s1B_L(X7,3u); uint32_t _v14,_v15; HA(_v12,_v10,_v14,_v15); uint32_t _v16,_v17; FA(_v14,_v13,X2[3],_v16,_v17); W1[3]=_v16; uint32_t _v18=s1B_L(X7,4u); uint32_t _v19,_v20; HA(_v17,_v15,_v19,_v20); uint32_t _v21,_v22; FA(_v19,_v18,X2[4],_v21,_v22); W1[4]=_v21; uint32_t _v23=s1B_L(X7,5u); uint32_t _v24,_v25; HA(_v22,_v20,_v24,_v25); uint32_t _v26,_v27; FA(_v24,_v23,X2[5],_v26,_v27); W1[5]=_v26; uint32_t _v28=s1B_L(X7,6u); uint32_t _v29,_v30; HA(_v27,_v25,_v29,_v30); uint32_t _v31,_v32; FA(_v29,_v28,X2[6],_v31,_v32); W1[6]=_v31; uint32_t _v33=s1B_L(X7,7u); uint32_t _v34,_v35; HA1(_v32,_v30,_v34,_v35); uint32_t _v36,_v37; FA(_v34,_v33,X2[7],_v36,_v37); W1[7]=_v36; uint32_t _v38=s1B_L(X7,8u); uint32_t _v39,_v40; HA(_v37,_v35,_v39,_v40); uint32_t _v41,_v42; FA(_v39,_v38,X2[8],_v41,_v42); W1[8]=_v41; uint32_t _v43=s1B_L(X7,9u); uint32_t _v44,_v45; HA1(_v42,_v40,_v44,_v45); uint32_t _v46,_v47; FA(_v44,_v43,X2[9],_v46,_v47); W1[9]=_v46; uint32_t _v48=s1B_L(X7,10u); uint32_t _v49,_v50; HA(_v47,_v45,_v49,_v50); uint32_t _v51,_v52; FA(_v49,_v48,X2[10],_v51,_v52); W1[10]=_v51; uint32_t _v53=s1B_L(X7,11u); uint32_t _v54,_v55; HA1(_v52,_v50,_v54,_v55); uint32_t _v56,_v57; FA(_v54,_v53,X2[11],_v56,_v57); W1[11]=_v56; uint32_t _v58=s1B_L(X7,12u); uint32_t _v59,_v60; HA1(_v57,_v55,_v59,_v60); uint32_t _v61,_v62; FA(_v59,_v58,X2[12],_v61,_v62); W1[12]=_v61; uint32_t _v63=s1B_L(X7,13u); uint32_t _v64,_v65; HA(_v62,_v60,_v64,_v65); uint32_t _v66,_v67; FA(_v64,_v63,X2[13],_v66,_v67); W1[13]=_v66; uint32_t _v68=s1B_L(X7,14u); uint32_t _v69,_v70; HA1(_v67,_v65,_v69,_v70); uint32_t _v71,_v72; FA(_v69,_v68,X2[14],_v71,_v72); W1[14]=_v71; uint32_t _v73=s1B_L(X7,15u); uint32_t _v74,_v75; HA1(_v72,_v70,_v74,_v75); uint32_t _v76,_v77; FA(_v74,_v73,X2[15],_v76,_v77); W1[15]=_v76; uint32_t _v78=s1B_L(X7,16u); uint32_t _v79,_v80; HA(_v77,_v75,_v79,_v80); uint32_t _v81,_v82; FA(_v79,_v78,X2[16],_v81,_v82); W1[16]=_v81; uint32_t _v83=s1B_L(X7,17u); uint32_t _v84,_v85; HA(_v82,_v80,_v84,_v85); uint32_t _v86,_v87; FA(_v84,_v83,X2[17],_v86,_v87); W1[17]=_v86; uint32_t _v88=s1B_L(X7,18u); uint32_t _v89,_v90; HA(_v87,_v85,_v89,_v90); uint32_t _v91,_v92; FA(_v89,_v88,X2[18],_v91,_v92); W1[18]=_v91; uint32_t _v93=s1B_L(X7,19u); uint32_t _v94,_v95; HA(_v92,_v90,_v94,_v95); uint32_t _v96,_v97; FA(_v94,_v93,X2[19],_v96,_v97); W1[19]=_v96; uint32_t _v98=s1B_L(X7,20u); uint32_t _v99,_v100; HA1(_v97,_v95,_v99,_v100); uint32_t _v101,_v102; FA(_v99,_v98,X2[20],_v101,_v102); W1[20]=_v101; uint32_t _v103=s1B_L(X7,21u); uint32_t _v104,_v105; HA(_v102,_v100,_v104,_v105); uint32_t _v106,_v107; FA(_v104,_v103,X2[21],_v106,_v107); W1[21]=_v106; uint32_t _v108=s1B_H(X7,22u); uint32_t _v109,_v110; HA(_v107,_v105,_v109,_v110); uint32_t _v111,_v112; FA(_v109,_v108,X2[22],_v111,_v112); W1[22]=_v111; uint32_t _v113=s1B_H(X7,23u); uint32_t _v114,_v115; HA(_v112,_v110,_v114,_v115); uint32_t _v116,_v117; FA(_v114,_v113,X2[23],_v116,_v117); W1[23]=_v116; uint32_t _v118=s1B_H(X7,24u); uint32_t _v119,_v120; HA(_v117,_v115,_v119,_v120); uint32_t _v121,_v122; FA(_v119,_v118,X2[24],_v121,_v122); W1[24]=_v121; uint32_t _v123=s1B_H(X7,25u); uint32_t _v124,_v125; HA1(_v122,_v120,_v124,_v125); uint32_t _v126,_v127; FA(_v124,_v123,X2[25],_v126,_v127); W1[25]=_v126; uint32_t _v128=s1B_H(X7,26u); uint32_t _v129,_v130; HA(_v127,_v125,_v129,_v130); uint32_t _v131,_v132; FA(_v129,_v128,X2[26],_v131,_v132); W1[26]=_v131; uint32_t _v133=s1B_H(X7,27u); uint32_t _v134,_v135; HA(_v132,_v130,_v134,_v135); uint32_t _v136,_v137; FA(_v134,_v133,X2[27],_v136,_v137); W1[27]=_v136; uint32_t _v138=s1B_H(X7,28u); uint32_t _v139,_v140; HA(_v137,_v135,_v139,_v140); uint32_t _v141,_v142; FA(_v139,_v138,X2[28],_v141,_v142); W1[28]=_v141; uint32_t _v143=s1B_H(X7,29u); uint32_t _v144,_v145; HA1(_v142,_v140,_v144,_v145); uint32_t _v146,_v147; FA(_v144,_v143,X2[29],_v146,_v147); W1[29]=_v146; uint32_t _v148=s1B_H(X7,30u); uint32_t _v149,_v150; HA(_v147,_v145,_v149,_v150); uint32_t _v151,_v152; PFA30(_v149,_v148,X2[30],_v151,_v152); W1[30]=_v151; W1[31]=~((X2[31])^(s1B_H(X7,31u))^(_v150)^(_v152)); } \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W1,00,11,A1,B0,C0,C0,C0,C1,C1,C1,C1,C0,C0,C0,C1,C0,C0,C1,C1,C1,C1,C1,C0,C1,C1,C1,C1,C1,C0,C1,E1,31); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  { uint32_t _v1=s1B_L(W0,0u); uint32_t _v2,_v3; HA(_v1,X3[0],_v2,_v3); W2[0]=_v2; uint32_t _v4=s1B_L(W0,1u); uint32_t _v5,_v7,_v6; PFA(_v3,_v4,X3[1],_v5,_v7,_v6); W2[1]=_v5; uint32_t _v8=s1B_L(W0,2u); uint32_t _v9,_v10; ST1(_v7,_v6,_v9,_v10); uint32_t _v11,_v12; FA(_v9,_v8,X3[2],_v11,_v12); W2[2]=_v11; uint32_t _v13=s1B_L(W0,3u); uint32_t _v14,_v15; HA1(_v12,_v10,_v14,_v15); uint32_t _v16,_v17; FA(_v14,_v13,X3[3],_v16,_v17); W2[3]=_v16; uint32_t _v18=s1B_L(W0,4u); uint32_t _v19,_v20; HA(_v17,_v15,_v19,_v20); uint32_t _v21,_v22; FA(_v19,_v18,X3[4],_v21,_v22); W2[4]=_v21; uint32_t _v23=s1B_L(W0,5u); uint32_t _v24,_v25; HA1(_v22,_v20,_v24,_v25); uint32_t _v26,_v27; FA(_v24,_v23,X3[5],_v26,_v27); W2[5]=_v26; uint32_t _v28=s1B_L(W0,6u); uint32_t _v29,_v30; HA1(_v27,_v25,_v29,_v30); uint32_t _v31,_v32; FA(_v29,_v28,X3[6],_v31,_v32); W2[6]=_v31; uint32_t _v33=s1B_L(W0,7u); uint32_t _v34,_v35; HA(_v32,_v30,_v34,_v35); uint32_t _v36,_v37; FA(_v34,_v33,X3[7],_v36,_v37); W2[7]=_v36; uint32_t _v38=s1B_L(W0,8u); uint32_t _v39,_v40; HA(_v37,_v35,_v39,_v40); uint32_t _v41,_v42; FA(_v39,_v38,X3[8],_v41,_v42); W2[8]=_v41; uint32_t _v43=s1B_L(W0,9u); uint32_t _v44,_v45; HA1(_v42,_v40,_v44,_v45); uint32_t _v46,_v47; FA(_v44,_v43,X3[9],_v46,_v47); W2[9]=_v46; uint32_t _v48=s1B_L(W0,10u); uint32_t _v49,_v50; HA(_v47,_v45,_v49,_v50); uint32_t _v51,_v52; FA(_v49,_v48,X3[10],_v51,_v52); W2[10]=_v51; uint32_t _v53=s1B_L(W0,11u); uint32_t _v54,_v55; HA(_v52,_v50,_v54,_v55); uint32_t _v56,_v57; FA(_v54,_v53,X3[11],_v56,_v57); W2[11]=_v56; uint32_t _v58=s1B_L(W0,12u); uint32_t _v59,_v60; HA1(_v57,_v55,_v59,_v60); uint32_t _v61,_v62; FA(_v59,_v58,X3[12],_v61,_v62); W2[12]=_v61; uint32_t _v63=s1B_L(W0,13u); uint32_t _v64,_v65; HA(_v62,_v60,_v64,_v65); uint32_t _v66,_v67; FA(_v64,_v63,X3[13],_v66,_v67); W2[13]=_v66; uint32_t _v68=s1B_L(W0,14u); uint32_t _v69,_v70; HA1(_v67,_v65,_v69,_v70); uint32_t _v71,_v72; FA(_v69,_v68,X3[14],_v71,_v72); W2[14]=_v71; uint32_t _v73=s1B_L(W0,15u); uint32_t _v74,_v75; HA(_v72,_v70,_v74,_v75); uint32_t _v76,_v77; FA(_v74,_v73,X3[15],_v76,_v77); W2[15]=_v76; uint32_t _v78=s1B_L(W0,16u); uint32_t _v79,_v80; HA(_v77,_v75,_v79,_v80); uint32_t _v81,_v82; FA(_v79,_v78,X3[16],_v81,_v82); W2[16]=_v81; uint32_t _v83=s1B_L(W0,17u); uint32_t _v84,_v85; HA(_v82,_v80,_v84,_v85); uint32_t _v86,_v87; FA(_v84,_v83,X3[17],_v86,_v87); W2[17]=_v86; uint32_t _v88=s1B_L(W0,18u); uint32_t _v89,_v90; HA(_v87,_v85,_v89,_v90); uint32_t _v91,_v92; FA(_v89,_v88,X3[18],_v91,_v92); W2[18]=_v91; uint32_t _v93=s1B_L(W0,19u); uint32_t _v94,_v95; HA1(_v92,_v90,_v94,_v95); uint32_t _v96,_v97; FA(_v94,_v93,X3[19],_v96,_v97); W2[19]=_v96; uint32_t _v98=s1B_L(W0,20u); uint32_t _v99,_v100; HA(_v97,_v95,_v99,_v100); uint32_t _v101,_v102; FA(_v99,_v98,X3[20],_v101,_v102); W2[20]=_v101; uint32_t _v103=s1B_L(W0,21u); uint32_t _v104,_v105; HA(_v102,_v100,_v104,_v105); uint32_t _v106,_v107; FA(_v104,_v103,X3[21],_v106,_v107); W2[21]=_v106; uint32_t _v108=s1B_H(W0,22u); uint32_t _v109,_v110; HA(_v107,_v105,_v109,_v110); uint32_t _v111,_v112; FA(_v109,_v108,X3[22],_v111,_v112); W2[22]=_v111; uint32_t _v113=s1B_H(W0,23u); uint32_t _v114,_v115; HA(_v112,_v110,_v114,_v115); uint32_t _v116,_v117; FA(_v114,_v113,X3[23],_v116,_v117); W2[23]=_v116; uint32_t _v118=s1B_H(W0,24u); uint32_t _v119,_v120; HA(_v117,_v115,_v119,_v120); uint32_t _v121,_v122; FA(_v119,_v118,X3[24],_v121,_v122); W2[24]=_v121; uint32_t _v123=s1B_H(W0,25u); uint32_t _v124,_v125; HA(_v122,_v120,_v124,_v125); uint32_t _v126,_v127; FA(_v124,_v123,X3[25],_v126,_v127); W2[25]=_v126; uint32_t _v128=s1B_H(W0,26u); uint32_t _v129,_v130; HA(_v127,_v125,_v129,_v130); uint32_t _v131,_v132; FA(_v129,_v128,X3[26],_v131,_v132); W2[26]=_v131; uint32_t _v133=s1B_H(W0,27u); uint32_t _v134,_v135; HA1(_v132,_v130,_v134,_v135); uint32_t _v136,_v137; FA(_v134,_v133,X3[27],_v136,_v137); W2[27]=_v136; uint32_t _v138=s1B_H(W0,28u); uint32_t _v139,_v140; HA1(_v137,_v135,_v139,_v140); uint32_t _v141,_v142; FA(_v139,_v138,X3[28],_v141,_v142); W2[28]=_v141; uint32_t _v143=s1B_H(W0,29u); uint32_t _v144,_v145; HA1(_v142,_v140,_v144,_v145); uint32_t _v146,_v147; FA(_v144,_v143,X3[29],_v146,_v147); W2[29]=_v146; uint32_t _v148=s1B_H(W0,30u); uint32_t _v149=(_v147)^(_v145); uint32_t _v150=(_v148)^(X3[30]); uint32_t _v151,_v152; MDFA0_30(_v148,_v150,_v147,_v149,_v151,_v152); W2[30]=_v151; W2[31]=(X3[31])^(s1B_H(W0,31u))^(_v152); } \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W2,00,11,A1,B0,C0,C0,C1,C1,C1,C0,C1,C1,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,C1,C1,C1,C1,C1,C1,C0,C0,E0,20); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  { uint32_t _v1=s1B_L(W1,0u); uint32_t _v2,_v3; HA(_v1,X4[0],_v2,_v3); W3[0]=_v2; uint32_t _v4=s1B_L(W1,1u); uint32_t _v5,_v7,_v6; PFA(_v3,_v4,X4[1],_v5,_v7,_v6); W3[1]=_v5; uint32_t _v8=s1B_L(W1,2u); uint32_t _v9,_v10; ST0(_v7,_v6,_v9,_v10); uint32_t _v11,_v12; FA(_v9,_v8,X4[2],_v11,_v12); W3[2]=_v11; uint32_t _v13=s1B_L(W1,3u); uint32_t _v14,_v15; HA(_v12,_v10,_v14,_v15); uint32_t _v16,_v17; FA(_v14,_v13,X4[3],_v16,_v17); W3[3]=_v16; uint32_t _v18=s1B_L(W1,4u); uint32_t _v19,_v20; HA(_v17,_v15,_v19,_v20); uint32_t _v21,_v22; FA(_v19,_v18,X4[4],_v21,_v22); W3[4]=_v21; uint32_t _v23=s1B_L(W1,5u); uint32_t _v24,_v25; HA(_v22,_v20,_v24,_v25); uint32_t _v26,_v27; FA(_v24,_v23,X4[5],_v26,_v27); W3[5]=_v26; uint32_t _v28=s1B_L(W1,6u); uint32_t _v29,_v30; HA(_v27,_v25,_v29,_v30); uint32_t _v31,_v32; FA(_v29,_v28,X4[6],_v31,_v32); W3[6]=_v31; uint32_t _v33=s1B_L(W1,7u); uint32_t _v34,_v35; HA1(_v32,_v30,_v34,_v35); uint32_t _v36,_v37; FA(_v34,_v33,X4[7],_v36,_v37); W3[7]=_v36; uint32_t _v38=s1B_L(W1,8u); uint32_t _v39,_v40; HA1(_v37,_v35,_v39,_v40); uint32_t _v41,_v42; FA(_v39,_v38,X4[8],_v41,_v42); W3[8]=_v41; uint32_t _v43=s1B_L(W1,9u); uint32_t _v44,_v45; HA1(_v42,_v40,_v44,_v45); uint32_t _v46,_v47; FA(_v44,_v43,X4[9],_v46,_v47); W3[9]=_v46; uint32_t _v48=s1B_L(W1,10u); uint32_t _v49,_v50; HA1(_v47,_v45,_v49,_v50); uint32_t _v51,_v52; FA(_v49,_v48,X4[10],_v51,_v52); W3[10]=_v51; uint32_t _v53=s1B_L(W1,11u); uint32_t _v54,_v55; HA(_v52,_v50,_v54,_v55); uint32_t _v56,_v57; FA(_v54,_v53,X4[11],_v56,_v57); W3[11]=_v56; uint32_t _v58=s1B_L(W1,12u); uint32_t _v59,_v60; HA1(_v57,_v55,_v59,_v60); uint32_t _v61,_v62; FA(_v59,_v58,X4[12],_v61,_v62); W3[12]=_v61; uint32_t _v63=s1B_L(W1,13u); uint32_t _v64,_v65; HA(_v62,_v60,_v64,_v65); uint32_t _v66,_v67; FA(_v64,_v63,X4[13],_v66,_v67); W3[13]=_v66; uint32_t _v68=s1B_L(W1,14u); uint32_t _v69,_v70; HA(_v67,_v65,_v69,_v70); uint32_t _v71,_v72; FA(_v69,_v68,X4[14],_v71,_v72); W3[14]=_v71; uint32_t _v73=s1B_L(W1,15u); uint32_t _v74,_v75; HA1(_v72,_v70,_v74,_v75); uint32_t _v76,_v77; FA(_v74,_v73,X4[15],_v76,_v77); W3[15]=_v76; uint32_t _v78=s1B_L(W1,16u); uint32_t _v79,_v80; HA(_v77,_v75,_v79,_v80); uint32_t _v81,_v82; FA(_v79,_v78,X4[16],_v81,_v82); W3[16]=_v81; uint32_t _v83=s1B_L(W1,17u); uint32_t _v84,_v85; HA(_v82,_v80,_v84,_v85); uint32_t _v86,_v87; FA(_v84,_v83,X4[17],_v86,_v87); W3[17]=_v86; uint32_t _v88=s1B_L(W1,18u); uint32_t _v89,_v90; HA(_v87,_v85,_v89,_v90); uint32_t _v91,_v92; FA(_v89,_v88,X4[18],_v91,_v92); W3[18]=_v91; uint32_t _v93=s1B_L(W1,19u); uint32_t _v94,_v95; HA(_v92,_v90,_v94,_v95); uint32_t _v96,_v97; FA(_v94,_v93,X4[19],_v96,_v97); W3[19]=_v96; uint32_t _v98=s1B_L(W1,20u); uint32_t _v99,_v100; HA(_v97,_v95,_v99,_v100); uint32_t _v101,_v102; FA(_v99,_v98,X4[20],_v101,_v102); W3[20]=_v101; uint32_t _v103=s1B_L(W1,21u); uint32_t _v104,_v105; HA(_v102,_v100,_v104,_v105); uint32_t _v106,_v107; FA(_v104,_v103,X4[21],_v106,_v107); W3[21]=_v106; uint32_t _v108=s1B_H(W1,22u); uint32_t _v109,_v110; HA(_v107,_v105,_v109,_v110); uint32_t _v111,_v112; FA(_v109,_v108,X4[22],_v111,_v112); W3[22]=_v111; uint32_t _v113=s1B_H(W1,23u); uint32_t _v114,_v115; HA(_v112,_v110,_v114,_v115); uint32_t _v116,_v117; FA(_v114,_v113,X4[23],_v116,_v117); W3[23]=_v116; uint32_t _v118=s1B_H(W1,24u); uint32_t _v119,_v120; HA1(_v117,_v115,_v119,_v120); uint32_t _v121,_v122; FA(_v119,_v118,X4[24],_v121,_v122); W3[24]=_v121; uint32_t _v123=s1B_H(W1,25u); uint32_t _v124,_v125; HA1(_v122,_v120,_v124,_v125); uint32_t _v126,_v127; FA(_v124,_v123,X4[25],_v126,_v127); W3[25]=_v126; uint32_t _v128=s1B_H(W1,26u); uint32_t _v129,_v130; HA(_v127,_v125,_v129,_v130); uint32_t _v131,_v132; FA(_v129,_v128,X4[26],_v131,_v132); W3[26]=_v131; uint32_t _v133=s1B_H(W1,27u); uint32_t _v134,_v135; HA(_v132,_v130,_v134,_v135); uint32_t _v136,_v137; FA(_v134,_v133,X4[27],_v136,_v137); W3[27]=_v136; uint32_t _v138=s1B_H(W1,28u); uint32_t _v139,_v140; HA(_v137,_v135,_v139,_v140); uint32_t _v141,_v142; FA(_v139,_v138,X4[28],_v141,_v142); W3[28]=_v141; uint32_t _v143=s1B_H(W1,29u); uint32_t _v144,_v145; HA1(_v142,_v140,_v144,_v145); uint32_t _v146,_v147; FA(_v144,_v143,X4[29],_v146,_v147); W3[29]=_v146; uint32_t _v148=s1B_H(W1,30u); uint32_t _v149=(_v147)^(_v145); uint32_t _v150=(_v148)^(X4[30]); uint32_t _v151,_v152; MDFA0_30(_v148,_v150,_v147,_v149,_v151,_v152); W3[30]=_v151; W3[31]=~((X4[31])^(s1B_H(W1,31u))^(_v152)); } \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W3,00,10,A1,B1,C0,C0,C1,C1,C1,C0,C0,C0,C0,C1,C0,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,C0,C1,C0,C0,C1,E0,20); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  { uint32_t _v1=s1B_L(W2,0u); uint32_t _v2,_v3; HA1(_v1,X5[0],_v2,_v3); W4[0]=_v2; uint32_t _v4=s1B_L(W2,1u); uint32_t _v5,_v6; FA(_v3,_v4,X5[1],_v5,_v6); W4[1]=_v5; uint32_t _v7=s1B_L(W2,2u); uint32_t _v8,_v10,_v9; PFA(_v6,_v7,X5[2],_v8,_v10,_v9); W4[2]=_v8; uint32_t _v11=s1B_L(W2,3u); uint32_t _v12,_v13; ST0(_v10,_v9,_v12,_v13); uint32_t _v14,_v15; FA(_v12,_v11,X5[3],_v14,_v15); W4[3]=_v14; uint32_t _v16=s1B_L(W2,4u); uint32_t _v17,_v18; HA(_v15,_v13,_v17,_v18); uint32_t _v19,_v20; FA(_v17,_v16,X5[4],_v19,_v20); W4[4]=_v19; uint32_t _v21=s1B_L(W2,5u); uint32_t _v22,_v23; HA1(_v20,_v18,_v22,_v23); uint32_t _v24,_v25; FA(_v22,_v21,X5[5],_v24,_v25); W4[5]=_v24; uint32_t _v26=s1B_L(W2,6u); uint32_t _v27,_v28; HA1(_v25,_v23,_v27,_v28); uint32_t _v29,_v30; FA(_v27,_v26,X5[6],_v29,_v30); W4[6]=_v29; uint32_t _v31=s1B_L(W2,7u); uint32_t _v32,_v33; HA(_v30,_v28,_v32,_v33); uint32_t _v34,_v35; FA(_v32,_v31,X5[7],_v34,_v35); W4[7]=_v34; uint32_t _v36=s1B_L(W2,8u); uint32_t _v37,_v38; HA(_v35,_v33,_v37,_v38); uint32_t _v39,_v40; FA(_v37,_v36,X5[8],_v39,_v40); W4[8]=_v39; uint32_t _v41=s1B_L(W2,9u); uint32_t _v42,_v43; HA(_v40,_v38,_v42,_v43); uint32_t _v44,_v45; FA(_v42,_v41,X5[9],_v44,_v45); W4[9]=_v44; uint32_t _v46=s1B_L(W2,10u); uint32_t _v47,_v48; HA1(_v45,_v43,_v47,_v48); uint32_t _v49,_v50; FA(_v47,_v46,X5[10],_v49,_v50); W4[10]=_v49; uint32_t _v51=s1B_L(W2,11u); uint32_t _v52,_v53; HA1(_v50,_v48,_v52,_v53); uint32_t _v54,_v55; FA(_v52,_v51,X5[11],_v54,_v55); W4[11]=_v54; uint32_t _v56=s1B_L(W2,12u); uint32_t _v57,_v58; HA1(_v55,_v53,_v57,_v58); uint32_t _v59,_v60; FA(_v57,_v56,X5[12],_v59,_v60); W4[12]=_v59; uint32_t _v61=s1B_L(W2,13u); uint32_t _v62,_v63; HA1(_v60,_v58,_v62,_v63); uint32_t _v64,_v65; FA(_v62,_v61,X5[13],_v64,_v65); W4[13]=_v64; uint32_t _v66=s1B_L(W2,14u); uint32_t _v67,_v68; HA(_v65,_v63,_v67,_v68); uint32_t _v69,_v70; FA(_v67,_v66,X5[14],_v69,_v70); W4[14]=_v69; uint32_t _v71=s1B_L(W2,15u); uint32_t _v72,_v73; HA1(_v70,_v68,_v72,_v73); uint32_t _v74,_v75; FA(_v72,_v71,X5[15],_v74,_v75); W4[15]=_v74; uint32_t _v76=s1B_L(W2,16u); uint32_t _v77,_v78; HA1(_v75,_v73,_v77,_v78); uint32_t _v79,_v80; FA(_v77,_v76,X5[16],_v79,_v80); W4[16]=_v79; uint32_t _v81=s1B_L(W2,17u); uint32_t _v82,_v83; HA(_v80,_v78,_v82,_v83); uint32_t _v84,_v85; FA(_v82,_v81,X5[17],_v84,_v85); W4[17]=_v84; uint32_t _v86=s1B_L(W2,18u); uint32_t _v87,_v88; HA(_v85,_v83,_v87,_v88); uint32_t _v89,_v90; FA(_v87,_v86,X5[18],_v89,_v90); W4[18]=_v89; uint32_t _v91=s1B_L(W2,19u); uint32_t _v92,_v93; HA1(_v90,_v88,_v92,_v93); uint32_t _v94,_v95; FA(_v92,_v91,X5[19],_v94,_v95); W4[19]=_v94; uint32_t _v96=s1B_L(W2,20u); uint32_t _v97,_v98; HA(_v95,_v93,_v97,_v98); uint32_t _v99,_v100; FA(_v97,_v96,X5[20],_v99,_v100); W4[20]=_v99; uint32_t _v101=s1B_L(W2,21u); uint32_t _v102,_v103; HA(_v100,_v98,_v102,_v103); uint32_t _v104,_v105; FA(_v102,_v101,X5[21],_v104,_v105); W4[21]=_v104; uint32_t _v106=s1B_H(W2,22u); uint32_t _v107,_v108; HA(_v105,_v103,_v107,_v108); uint32_t _v109,_v110; FA(_v107,_v106,X5[22],_v109,_v110); W4[22]=_v109; uint32_t _v111=s1B_H(W2,23u); uint32_t _v112,_v113; HA1(_v110,_v108,_v112,_v113); uint32_t _v114,_v115; FA(_v112,_v111,X5[23],_v114,_v115); W4[23]=_v114; uint32_t _v116=s1B_H(W2,24u); uint32_t _v117,_v118; HA1(_v115,_v113,_v117,_v118); uint32_t _v119,_v120; FA(_v117,_v116,X5[24],_v119,_v120); W4[24]=_v119; uint32_t _v121=s1B_H(W2,25u); uint32_t _v122,_v123; HA1(_v120,_v118,_v122,_v123); uint32_t _v124,_v125; FA(_v122,_v121,X5[25],_v124,_v125); W4[25]=_v124; uint32_t _v126=s1B_H(W2,26u); uint32_t _v127,_v128; HA(_v125,_v123,_v127,_v128); uint32_t _v129,_v130; FA(_v127,_v126,X5[26],_v129,_v130); W4[26]=_v129; uint32_t _v131=s1B_H(W2,27u); uint32_t _v132,_v133; HA1(_v130,_v128,_v132,_v133); uint32_t _v134,_v135; FA(_v132,_v131,X5[27],_v134,_v135); W4[27]=_v134; uint32_t _v136=s1B_H(W2,28u); uint32_t _v137,_v138; HA(_v135,_v133,_v137,_v138); uint32_t _v139,_v140; FA(_v137,_v136,X5[28],_v139,_v140); W4[28]=_v139; uint32_t _v141=s1B_H(W2,29u); uint32_t _v142,_v143; HA1(_v140,_v138,_v142,_v143); uint32_t _v144,_v145; FA(_v142,_v141,X5[29],_v144,_v145); W4[29]=_v144; uint32_t _v146=s1B_H(W2,30u); uint32_t _v147,_v148; HA(_v145,_v143,_v147,_v148); uint32_t _v149,_v150; PFA30(_v147,_v146,X5[30],_v149,_v150); W4[30]=_v149; W4[31]=(X5[31])^(s1B_H(W2,31u))^(_v148)^(_v150); } \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W4,01,11,A1,B1,C0,C1,C1,C0,C0,C0,C1,C1,C0,C1,C0,C0,C1,C0,C0,C1,C0,C1,C1,C1,C1,C0,C1,C1,C0,C1,E0,20); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  { uint32_t _v1=s1B_L(W3,0u); uint32_t _v2,_v3; HA(_v1,X6[0],_v2,_v3); W5[0]=_v2; uint32_t _v4=s1B_L(W3,1u); uint32_t _v5,_v7,_v6; PFA(_v3,_v4,X6[1],_v5,_v7,_v6); W5[1]=_v5; uint32_t _v8=s1B_L(W3,2u); uint32_t _v9,_v10; ST1(_v7,_v6,_v9,_v10); uint32_t _v11,_v12; FA(_v9,_v8,X6[2],_v11,_v12); W5[2]=_v11; uint32_t _v13=s1B_L(W3,3u); uint32_t _v14,_v15; HA(_v12,_v10,_v14,_v15); uint32_t _v16,_v17; FA(_v14,_v13,X6[3],_v16,_v17); W5[3]=_v16; uint32_t _v18=s1B_L(W3,4u); uint32_t _v19,_v20; HA(_v17,_v15,_v19,_v20); uint32_t _v21,_v22; FA(_v19,_v18,X6[4],_v21,_v22); W5[4]=_v21; uint32_t _v23=s1B_L(W3,5u); uint32_t _v24,_v25; HA(_v22,_v20,_v24,_v25); uint32_t _v26,_v27; FA(_v24,_v23,X6[5],_v26,_v27); W5[5]=_v26; uint32_t _v28=s1B_L(W3,6u); uint32_t _v29,_v30; HA(_v27,_v25,_v29,_v30); uint32_t _v31,_v32; FA(_v29,_v28,X6[6],_v31,_v32); W5[6]=_v31; uint32_t _v33=s1B_L(W3,7u); uint32_t _v34,_v35; HA(_v32,_v30,_v34,_v35); uint32_t _v36,_v37; FA(_v34,_v33,X6[7],_v36,_v37); W5[7]=_v36; uint32_t _v38=s1B_L(W3,8u); uint32_t _v39,_v40; HA(_v37,_v35,_v39,_v40); uint32_t _v41,_v42; FA(_v39,_v38,X6[8],_v41,_v42); W5[8]=_v41; uint32_t _v43=s1B_L(W3,9u); uint32_t _v44,_v45; HA(_v42,_v40,_v44,_v45); uint32_t _v46,_v47; FA(_v44,_v43,X6[9],_v46,_v47); W5[9]=_v46; uint32_t _v48=s1B_L(W3,10u); uint32_t _v49,_v50; HA1(_v47,_v45,_v49,_v50); uint32_t _v51,_v52; FA(_v49,_v48,X6[10],_v51,_v52); W5[10]=_v51; uint32_t _v53=s1B_L(W3,11u); uint32_t _v54,_v55; HA1(_v52,_v50,_v54,_v55); uint32_t _v56,_v57; FA(_v54,_v53,X6[11],_v56,_v57); W5[11]=_v56; uint32_t _v58=s1B_L(W3,12u); uint32_t _v59,_v60; HA(_v57,_v55,_v59,_v60); uint32_t _v61,_v62; FA(_v59,_v58,X6[12],_v61,_v62); W5[12]=_v61; uint32_t _v63=s1B_L(W3,13u); uint32_t _v64,_v65; HA(_v62,_v60,_v64,_v65); uint32_t _v66,_v67; FA(_v64,_v63,X6[13],_v66,_v67); W5[13]=_v66; uint32_t _v68=s1B_L(W3,14u); uint32_t _v69,_v70; HA(_v67,_v65,_v69,_v70); uint32_t _v71,_v72; FA(_v69,_v68,X6[14],_v71,_v72); W5[14]=_v71; uint32_t _v73=s1B_L(W3,15u); uint32_t _v74,_v75; HA(_v72,_v70,_v74,_v75); uint32_t _v76,_v77; FA(_v74,_v73,X6[15],_v76,_v77); W5[15]=_v76; uint32_t _v78=s1B_L(W3,16u); uint32_t _v79,_v80; HA(_v77,_v75,_v79,_v80); uint32_t _v81,_v82; FA(_v79,_v78,X6[16],_v81,_v82); W5[16]=_v81; uint32_t _v83=s1B_L(W3,17u); uint32_t _v84,_v85; HA(_v82,_v80,_v84,_v85); uint32_t _v86,_v87; FA(_v84,_v83,X6[17],_v86,_v87); W5[17]=_v86; uint32_t _v88=s1B_L(W3,18u); uint32_t _v89,_v90; HA1(_v87,_v85,_v89,_v90); uint32_t _v91,_v92; FA(_v89,_v88,X6[18],_v91,_v92); W5[18]=_v91; uint32_t _v93=s1B_L(W3,19u); uint32_t _v94,_v95; HA(_v92,_v90,_v94,_v95); uint32_t _v96,_v97; FA(_v94,_v93,X6[19],_v96,_v97); W5[19]=_v96; uint32_t _v98=s1B_L(W3,20u); uint32_t _v99,_v100; HA1(_v97,_v95,_v99,_v100); uint32_t _v101,_v102; FA(_v99,_v98,X6[20],_v101,_v102); W5[20]=_v101; uint32_t _v103=s1B_L(W3,21u); uint32_t _v104,_v105; HA(_v102,_v100,_v104,_v105); uint32_t _v106,_v107; FA(_v104,_v103,X6[21],_v106,_v107); W5[21]=_v106; uint32_t _v108=s1B_H(W3,22u); uint32_t _v109,_v110; HA1(_v107,_v105,_v109,_v110); uint32_t _v111,_v112; FA(_v109,_v108,X6[22],_v111,_v112); W5[22]=_v111; uint32_t _v113=s1B_H(W3,23u); uint32_t _v114,_v115; HA(_v112,_v110,_v114,_v115); uint32_t _v116,_v117; FA(_v114,_v113,X6[23],_v116,_v117); W5[23]=_v116; uint32_t _v118=s1B_H(W3,24u); uint32_t _v119,_v120; HA(_v117,_v115,_v119,_v120); uint32_t _v121,_v122; FA(_v119,_v118,X6[24],_v121,_v122); W5[24]=_v121; uint32_t _v123=s1B_H(W3,25u); uint32_t _v124,_v125; HA(_v122,_v120,_v124,_v125); uint32_t _v126,_v127; FA(_v124,_v123,X6[25],_v126,_v127); W5[25]=_v126; uint32_t _v128=s1B_H(W3,26u); uint32_t _v129,_v130; HA1(_v127,_v125,_v129,_v130); uint32_t _v131,_v132; FA(_v129,_v128,X6[26],_v131,_v132); W5[26]=_v131; uint32_t _v133=s1B_H(W3,27u); uint32_t _v134,_v135; HA1(_v132,_v130,_v134,_v135); uint32_t _v136,_v137; FA(_v134,_v133,X6[27],_v136,_v137); W5[27]=_v136; uint32_t _v138=s1B_H(W3,28u); uint32_t _v139,_v140; HA(_v137,_v135,_v139,_v140); uint32_t _v141,_v142; FA(_v139,_v138,X6[28],_v141,_v142); W5[28]=_v141; uint32_t _v143=s1B_H(W3,29u); uint32_t _v144,_v145; HA(_v142,_v140,_v144,_v145); uint32_t _v146,_v147; FA(_v144,_v143,X6[29],_v146,_v147); W5[29]=_v146; uint32_t _v148=s1B_H(W3,30u); uint32_t _v149,_v150; HA(_v147,_v145,_v149,_v150); uint32_t _v151,_v152; PFA30(_v149,_v148,X6[30],_v151,_v152); W5[30]=_v151; W5[31]=(X6[31])^(s1B_H(W3,31u))^(_v150)^(_v152); } \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W5,00,11,A0,A1,B0,C1,C0,C1,C0,C0,C1,C0,C0,C0,C0,C1,C0,C0,C1,C0,C1,C1,C1,C0,C0,C1,C0,C1,C0,C0,E1,30); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  { uint32_t _v1=s1B_L(W4,0u); uint32_t _v2,_v3; HA(_v1,X7[0],_v2,_v3); W6[0]=_v2; uint32_t _v4=s1B_L(W4,1u); uint32_t _v5,_v6; FA(_v3,_v4,X7[1],_v5,_v6); W6[1]=_v5; uint32_t _v7=s1B_L(W4,2u); uint32_t _v8,_v10,_v9; PFA(_v6,_v7,X7[2],_v8,_v10,_v9); W6[2]=_v8; uint32_t _v11=s1B_L(W4,3u); uint32_t _v12,_v13; ST1(_v10,_v9,_v12,_v13); uint32_t _v14,_v15; FA(_v12,_v11,X7[3],_v14,_v15); W6[3]=_v14; uint32_t _v16=s1B_L(W4,4u); uint32_t _v17,_v18; HA1(_v15,_v13,_v17,_v18); uint32_t _v19,_v20; FA(_v17,_v16,X7[4],_v19,_v20); W6[4]=_v19; uint32_t _v21=s1B_L(W4,5u); uint32_t _v22,_v23; HA(_v20,_v18,_v22,_v23); uint32_t _v24,_v25; FA(_v22,_v21,X7[5],_v24,_v25); W6[5]=_v24; uint32_t _v26=s1B_L(W4,6u); uint32_t _v27,_v28; HA1(_v25,_v23,_v27,_v28); uint32_t _v29,_v30; FA(_v27,_v26,X7[6],_v29,_v30); W6[6]=_v29; uint32_t _v31=s1B_L(W4,7u); uint32_t _v32,_v33; HA(_v30,_v28,_v32,_v33); uint32_t _v34,_v35; FA(_v32,_v31,X7[7],_v34,_v35); W6[7]=_v34; uint32_t _v36=s1B_L(W4,8u); uint32_t _v37,_v38; HA1(_v35,_v33,_v37,_v38); uint32_t _v39,_v40; FA(_v37,_v36,X7[8],_v39,_v40); W6[8]=_v39; uint32_t _v41=s1B_L(W4,9u); uint32_t _v42,_v43; HA1(_v40,_v38,_v42,_v43); uint32_t _v44,_v45; FA(_v42,_v41,X7[9],_v44,_v45); W6[9]=_v44; uint32_t _v46=s1B_L(W4,10u); uint32_t _v47,_v48; HA1(_v45,_v43,_v47,_v48); uint32_t _v49,_v50; FA(_v47,_v46,X7[10],_v49,_v50); W6[10]=_v49; uint32_t _v51=s1B_L(W4,11u); uint32_t _v52,_v53; HA1(_v50,_v48,_v52,_v53); uint32_t _v54,_v55; FA(_v52,_v51,X7[11],_v54,_v55); W6[11]=_v54; uint32_t _v56=s1B_L(W4,12u); uint32_t _v57,_v58; HA1(_v55,_v53,_v57,_v58); uint32_t _v59,_v60; FA(_v57,_v56,X7[12],_v59,_v60); W6[12]=_v59; uint32_t _v61=s1B_L(W4,13u); uint32_t _v62,_v63; HA(_v60,_v58,_v62,_v63); uint32_t _v64,_v65; FA(_v62,_v61,X7[13],_v64,_v65); W6[13]=_v64; uint32_t _v66=s1B_L(W4,14u); uint32_t _v67,_v68; HA(_v65,_v63,_v67,_v68); uint32_t _v69,_v70; FA(_v67,_v66,X7[14],_v69,_v70); W6[14]=_v69; uint32_t _v71=s1B_L(W4,15u); uint32_t _v72,_v73; HA(_v70,_v68,_v72,_v73); uint32_t _v74,_v75; FA(_v72,_v71,X7[15],_v74,_v75); W6[15]=_v74; uint32_t _v76=s1B_L(W4,16u); uint32_t _v77,_v78; HA1(_v75,_v73,_v77,_v78); uint32_t _v79,_v80; FA(_v77,_v76,X7[16],_v79,_v80); W6[16]=_v79; uint32_t _v81=s1B_L(W4,17u); uint32_t _v82,_v83; HA1(_v80,_v78,_v82,_v83); uint32_t _v84,_v85; FA(_v82,_v81,X7[17],_v84,_v85); W6[17]=_v84; uint32_t _v86=s1B_L(W4,18u); uint32_t _v87,_v88; HA(_v85,_v83,_v87,_v88); uint32_t _v89,_v90; FA(_v87,_v86,X7[18],_v89,_v90); W6[18]=_v89; uint32_t _v91=s1B_L(W4,19u); uint32_t _v92,_v93; HA(_v90,_v88,_v92,_v93); uint32_t _v94,_v95; FA(_v92,_v91,X7[19],_v94,_v95); W6[19]=_v94; uint32_t _v96=s1B_L(W4,20u); uint32_t _v97,_v98; HA(_v95,_v93,_v97,_v98); uint32_t _v99,_v100; FA(_v97,_v96,X7[20],_v99,_v100); W6[20]=_v99; uint32_t _v101=s1B_L(W4,21u); uint32_t _v102,_v103; HA(_v100,_v98,_v102,_v103); uint32_t _v104,_v105; FA(_v102,_v101,X7[21],_v104,_v105); W6[21]=_v104; uint32_t _v106=s1B_H(W4,22u); uint32_t _v107,_v108; HA(_v105,_v103,_v107,_v108); uint32_t _v109,_v110; FA(_v107,_v106,X7[22],_v109,_v110); W6[22]=_v109; uint32_t _v111=s1B_H(W4,23u); uint32_t _v112,_v113; HA1(_v110,_v108,_v112,_v113); uint32_t _v114,_v115; FA(_v112,_v111,X7[23],_v114,_v115); W6[23]=_v114; uint32_t _v116=s1B_H(W4,24u); uint32_t _v117,_v118; HA1(_v115,_v113,_v117,_v118); uint32_t _v119,_v120; FA(_v117,_v116,X7[24],_v119,_v120); W6[24]=_v119; uint32_t _v121=s1B_H(W4,25u); uint32_t _v122,_v123; HA1(_v120,_v118,_v122,_v123); uint32_t _v124,_v125; FA(_v122,_v121,X7[25],_v124,_v125); W6[25]=_v124; uint32_t _v126=s1B_H(W4,26u); uint32_t _v127,_v128; HA1(_v125,_v123,_v127,_v128); uint32_t _v129,_v130; FA(_v127,_v126,X7[26],_v129,_v130); W6[26]=_v129; uint32_t _v131=s1B_H(W4,27u); uint32_t _v132,_v133; HA(_v130,_v128,_v132,_v133); uint32_t _v134,_v135; FA(_v132,_v131,X7[27],_v134,_v135); W6[27]=_v134; uint32_t _v136=s1B_H(W4,28u); uint32_t _v137,_v138; HA1(_v135,_v133,_v137,_v138); uint32_t _v139,_v140; FA(_v137,_v136,X7[28],_v139,_v140); W6[28]=_v139; uint32_t _v141=s1B_H(W4,29u); uint32_t _v142,_v143; HA1(_v140,_v138,_v142,_v143); uint32_t _v144,_v145; FA(_v142,_v141,X7[29],_v144,_v145); W6[29]=_v144; uint32_t _v146=s1B_H(W4,30u); uint32_t _v147=(_v145)^(_v143); uint32_t _v148=(_v146)^(X7[30]); uint32_t _v149,_v150; MDFA0_30(_v146,_v148,_v145,_v147,_v149,_v150); W6[30]=_v149; W6[31]=(X7[31])^(s1B_H(W4,31u))^(_v150); } \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W6,00,10,A1,B1,C1,C0,C1,C1,C1,C0,C0,C1,C0,C1,C0,C1,C0,C0,C0,C0,C1,C1,C0,C1,C0,C0,C1,C1,C1,C0,E1,30); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  { uint32_t _v1=(S0W8T[5]^X0[3]); uint32_t _v2=s1B_L(W5,0u); uint32_t _v3,_v5,_v4; PFA(_v2,W0[0],_v1,_v3,_v5,_v4); W7[0]=_v3; uint32_t _v6=(S0W8T[6]^X0[4]); uint32_t _v7=s1B_L(W5,1u); uint32_t _v8,_v10,_v9; PFAP(_v7,_v5,_v4,_v8,_v10,_v9); uint32_t _v11,_v12; FA(_v8,W0[1],_v6,_v11,_v12); W7[1]=_v11; uint32_t _v13=(S0W8T[7]^X0[5]); uint32_t _v14=s1B_L(W5,2u); uint32_t _v15=(_v12)^(_v14); uint32_t _v16,_v17; HA1(W0[2],_v13,_v16,_v17); uint32_t _v18,_v20,_v19; MDFA(_v16,_v12,_v15,_v10,_v9,_v18,_v20,_v19); W7[2]=_v18; uint32_t _v21=(S0W8T[8]^X0[6]); uint32_t _v22=s1B_L(W5,3u); uint32_t _v23=(_v17)^(_v22); uint32_t _v24,_v25; HA1(W0[3],_v21,_v24,_v25); uint32_t _v26,_v28,_v27; MDFA(_v24,_v17,_v23,_v20,_v19,_v26,_v28,_v27); W7[3]=_v26; uint32_t _v29=(S0W8T[9]^X0[7]); uint32_t _v30=s1B_L(W5,4u); uint32_t _v31=(_v25)^(_v30); uint32_t _v32,_v33; HA(W0[4],_v29,_v32,_v33); uint32_t _v34,_v36,_v35; MDFA(_v32,_v25,_v31,_v28,_v27,_v34,_v36,_v35); W7[4]=_v34; uint32_t _v37=(S0W8T[10]^X0[8]); uint32_t _v38=s1B_L(W5,5u); uint32_t _v39=(_v33)^(_v38); uint32_t _v40,_v41; HA(W0[5],_v37,_v40,_v41); uint32_t _v42,_v44,_v43; MDFA(_v40,_v33,_v39,_v36,_v35,_v42,_v44,_v43); W7[5]=_v42; uint32_t _v45=(S0W8T[11]^X0[9]); uint32_t _v46=s1B_L(W5,6u); uint32_t _v47=(_v41)^(_v46); uint32_t _v48,_v49; HA1(W0[6],_v45,_v48,_v49); uint32_t _v50,_v52,_v51; MDFA(_v48,_v41,_v47,_v44,_v43,_v50,_v52,_v51); W7[6]=_v50; uint32_t _v53=(S0W8T[12]^X0[10]); uint32_t _v54=s1B_L(W5,7u); uint32_t _v55=(_v49)^(_v54); uint32_t _v56,_v57; HA1(W0[7],_v53,_v56,_v57); uint32_t _v58,_v60,_v59; MDFA(_v56,_v49,_v55,_v52,_v51,_v58,_v60,_v59); W7[7]=_v58; uint32_t _v61=(S0W8T[13]^X0[11]); uint32_t _v62=s1B_L(W5,8u); uint32_t _v63=(_v57)^(_v62); uint32_t _v64,_v65; HA(W0[8],_v61,_v64,_v65); uint32_t _v66,_v68,_v67; MDFA(_v64,_v57,_v63,_v60,_v59,_v66,_v68,_v67); W7[8]=_v66; uint32_t _v69=(S0W8T[14]^X0[12]); uint32_t _v70=s1B_L(W5,9u); uint32_t _v71=(_v65)^(_v70); uint32_t _v72,_v73; HA1(W0[9],_v69,_v72,_v73); uint32_t _v74,_v76,_v75; MDFA(_v72,_v65,_v71,_v68,_v67,_v74,_v76,_v75); W7[9]=_v74; uint32_t _v77=(S0W8T[15]^X0[13]); uint32_t _v78=s1B_L(W5,10u); uint32_t _v79=(_v73)^(_v78); uint32_t _v80,_v81; HA1(W0[10],_v77,_v80,_v81); uint32_t _v82,_v84,_v83; MDFA(_v80,_v73,_v79,_v76,_v75,_v82,_v84,_v83); W7[10]=_v82; uint32_t _v85=(S0W8T[16]^X0[14]); uint32_t _v86=s1B_L(W5,11u); uint32_t _v87=(_v81)^(_v86); uint32_t _v88,_v89; HA1(W0[11],_v85,_v88,_v89); uint32_t _v90,_v92,_v91; MDFA(_v88,_v81,_v87,_v84,_v83,_v90,_v92,_v91); W7[11]=_v90; uint32_t _v93=(S0W8T[17]^X0[15]); uint32_t _v94=s1B_L(W5,12u); uint32_t _v95=(_v89)^(_v94); uint32_t _v96,_v97; HA(W0[12],_v93,_v96,_v97); uint32_t _v98,_v100,_v99; MDFA(_v96,_v89,_v95,_v92,_v91,_v98,_v100,_v99); W7[12]=_v98; uint32_t _v101=(S0W8T[18]^X0[16]); uint32_t _v102=s1B_L(W5,13u); uint32_t _v103=(_v97)^(_v102); uint32_t _v104,_v105; HA1(W0[13],_v101,_v104,_v105); uint32_t _v106,_v108,_v107; MDFA(_v104,_v97,_v103,_v100,_v99,_v106,_v108,_v107); W7[13]=_v106; uint32_t _v109=(S0W8T[19]^X0[17]); uint32_t _v110=s1B_L(W5,14u); uint32_t _v111=(_v105)^(_v110); uint32_t _v112,_v113; HA1(W0[14],_v109,_v112,_v113); uint32_t _v114,_v116,_v115; MDFA(_v112,_v105,_v111,_v108,_v107,_v114,_v116,_v115); W7[14]=_v114; uint32_t _v117=(S0W8T[20]^X0[18]); uint32_t _v118=s1B_L(W5,15u); uint32_t _v119=(_v113)^(_v118); uint32_t _v120,_v121; HA(W0[15],_v117,_v120,_v121); uint32_t _v122,_v124,_v123; MDFA(_v120,_v113,_v119,_v116,_v115,_v122,_v124,_v123); W7[15]=_v122; uint32_t _v125=(S0W8T[21]^X0[19]); uint32_t _v126=s1B_L(W5,16u); uint32_t _v127=(_v121)^(_v126); uint32_t _v128,_v129; HA(W0[16],_v125,_v128,_v129); uint32_t _v130,_v132,_v131; MDFA(_v128,_v121,_v127,_v124,_v123,_v130,_v132,_v131); W7[16]=_v130; uint32_t _v133=(S0W8T[22]^X0[20]); uint32_t _v134=s1B_L(W5,17u); uint32_t _v135=(_v129)^(_v134); uint32_t _v136,_v137; HA(W0[17],_v133,_v136,_v137); uint32_t _v138,_v140,_v139; MDFA(_v136,_v129,_v135,_v132,_v131,_v138,_v140,_v139); W7[17]=_v138; uint32_t _v141=(S0W8T[23]^X0[21]); uint32_t _v142=s1B_L(W5,18u); uint32_t _v143=(_v137)^(_v142); uint32_t _v144,_v145; HA1(W0[18],_v141,_v144,_v145); uint32_t _v146,_v148,_v147; MDFA(_v144,_v137,_v143,_v140,_v139,_v146,_v148,_v147); W7[18]=_v146; uint32_t _v149=(S0W8T[24]^X0[22]); uint32_t _v150=s1B_L(W5,19u); uint32_t _v151=(_v145)^(_v150); uint32_t _v152,_v153; HA1(W0[19],_v149,_v152,_v153); uint32_t _v154,_v156,_v155; MDFA(_v152,_v145,_v151,_v148,_v147,_v154,_v156,_v155); W7[19]=_v154; uint32_t _v157=(S0W8T[25]^X0[23]); uint32_t _v158=s1B_L(W5,20u); uint32_t _v159=(_v153)^(_v158); uint32_t _v160,_v161; HA(W0[20],_v157,_v160,_v161); uint32_t _v162,_v164,_v163; MDFA(_v160,_v153,_v159,_v156,_v155,_v162,_v164,_v163); W7[20]=_v162; uint32_t _v165=(S0W8T[26]^X0[24]); uint32_t _v166=s1B_L(W5,21u); uint32_t _v167=(_v161)^(_v166); uint32_t _v168,_v169; HA(W0[21],_v165,_v168,_v169); uint32_t _v170,_v172,_v171; MDFA(_v168,_v161,_v167,_v164,_v163,_v170,_v172,_v171); W7[21]=_v170; uint32_t _v173=(S0W8T[27]^X0[25]); uint32_t _v174=s1B_H(W5,22u); uint32_t _v175=(_v169)^(_v174); uint32_t _v176,_v177; HA1(W0[22],_v173,_v176,_v177); uint32_t _v178,_v180,_v179; MDFA(_v176,_v169,_v175,_v172,_v171,_v178,_v180,_v179); W7[22]=_v178; uint32_t _v181=(S0W8T[28]^X0[26]); uint32_t _v182=s1B_H(W5,23u); uint32_t _v183=(_v177)^(_v182); uint32_t _v184,_v185; HA(W0[23],_v181,_v184,_v185); uint32_t _v186,_v188,_v187; MDFA(_v184,_v177,_v183,_v180,_v179,_v186,_v188,_v187); W7[23]=_v186; uint32_t _v189=(S0W8T[29]^X0[27]); uint32_t _v190=s1B_H(W5,24u); uint32_t _v191=(_v185)^(_v190); uint32_t _v192,_v193; HA(W0[24],_v189,_v192,_v193); uint32_t _v194,_v196,_v195; MDFA(_v192,_v185,_v191,_v188,_v187,_v194,_v196,_v195); W7[24]=_v194; uint32_t _v197=(S0W8T[30]^X0[28]); uint32_t _v198=s1B_H(W5,25u); uint32_t _v199=(_v193)^(_v198); uint32_t _v200,_v201; HA1(W0[25],_v197,_v200,_v201); uint32_t _v202,_v204,_v203; MDFA(_v200,_v193,_v199,_v196,_v195,_v202,_v204,_v203); W7[25]=_v202; uint32_t _v205=(S0W8T[31]^X0[29]); uint32_t _v206=s1B_H(W5,26u); uint32_t _v207=(_v201)^(_v206); uint32_t _v208,_v209; HA(W0[26],_v205,_v208,_v209); uint32_t _v210,_v212,_v211; MDFA(_v208,_v201,_v207,_v204,_v203,_v210,_v212,_v211); W7[26]=_v210; uint32_t _v213=(S0W8T[0]^X0[30]); uint32_t _v214=s1B_H(W5,27u); uint32_t _v215=(_v209)^(_v214); uint32_t _v216,_v217; HA(W0[27],_v213,_v216,_v217); uint32_t _v218,_v220,_v219; MDFA(_v216,_v209,_v215,_v212,_v211,_v218,_v220,_v219); W7[27]=_v218; uint32_t _v221=(S0W8T[1]^X0[31]); uint32_t _v222=s1B_H(W5,28u); uint32_t _v223=(_v217)^(_v222); uint32_t _v224,_v225; HA(W0[28],_v221,_v224,_v225); uint32_t _v226,_v228,_v227; MDFA(_v224,_v217,_v223,_v220,_v219,_v226,_v228,_v227); W7[28]=_v226; uint32_t _v229=s1B_H(W5,29u); uint32_t _v230=(_v225)^(_v229); uint32_t _v231,_v232; HA(W0[29],S0W8T[2],_v231,_v232); uint32_t _v233,_v235,_v234; MDFA(_v231,_v225,_v230,_v228,_v227,_v233,_v235,_v234); W7[29]=_v233; uint32_t _v236=s1B_H(W5,30u); uint32_t _v237=(_v232)^(_v236); uint32_t _v238,_v239; HA1(W0[30],S0W8T[3],_v238,_v239); uint32_t _v240,_v241; MDFA_30(_v238,_v232,_v237,_v235,_v234,_v240,_v241); W7[30]=_v240; W7[31]=~((S0W8T[4])^(W0[31])^(s1B_H(W5,31u))^(_v239)^(_v241)); } \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W7,00,11,A0,A1,B1,C0,C1,C1,C0,C0,C0,C1,C0,C0,C0,C1,C1,C0,C0,C1,C1,C1,C1,C1,C0,C1,C1,C0,C1,C1,E1,30); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W8,X0,X1,W1,W6); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W8,00,11,A0,A0,A1,B0,C1,C0,C1,C0,C0,C0,C1,C0,C1,C0,C0,C1,C1,C1,C1,C1,C0,C0,C0,C0,C0,C1,C1,C0,E0,21); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W9,X1,X2,W2,W7); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W9,01,10,A1,B1,C0,C1,C1,C0,C0,C1,C1,C0,C0,C0,C1,C1,C1,C0,C0,C0,C1,C1,C0,C0,C0,C0,C0,C1,C0,C1,E0,21); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W10,X2,X3,W3,W8); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W10,00,10,A0,A1,B0,C0,C1,C1,C1,C1,C1,C0,C0,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,C0,C0,C0,C0,C0,C1,C1,E0,21); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W11,X3,X4,W4,W9); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W11,01,11,A1,B0,C0,C0,C1,C1,C1,C1,C1,C1,C1,C1,C1,C0,C1,C0,C0,C1,C1,C0,C1,C0,C1,C1,C1,C1,C1,C1,E0,21); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W12,X4,X5,W5,W10); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W12,01,11,A0,A0,A1,B1,C1,C1,C1,C1,C0,C1,C0,C0,C0,C0,C0,C0,C0,C0,C0,C1,C1,C1,C0,C1,C1,C0,C0,C0,E1,31); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W13,X5,X6,W6,W11); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W13,01,11,A1,B0,C0,C0,C1,C0,C1,C0,C0,C0,C1,C0,C0,C1,C1,C1,C1,C0,C0,C1,C0,C1,C1,C0,C1,C0,C1,C0,E1,31); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W14,X6,X7,W7,W12); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W14,01,10,A0,A0,A1,B0,C1,C0,C1,C1,C0,C0,C0,C1,C1,C0,C0,C1,C0,C1,C0,C0,C1,C1,C0,C1,C1,C0,C0,C0,E0,20); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W15,X7,W0,W8,W13); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W15,01,11,A1,B0,C0,C1,C1,C0,C1,C0,C0,C1,C0,C1,C0,C0,C1,C0,C0,C1,C0,C1,C0,C0,C0,C0,C1,C0,C1,C0,E0,20); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W0,W0,W1,W9,W14); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W0,01,10,A1,B0,C0,C0,C0,C1,C0,C1,C0,C1,C0,C0,C0,C0,C1,C1,C1,C0,C1,C1,C0,C1,C1,C1,C1,C0,C0,C1,E0,20); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W1,W1,W2,W10,W15); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W1,00,10,A0,A1,B1,C1,C0,C0,C1,C0,C0,C0,C0,C1,C0,C0,C1,C1,C0,C1,C1,C0,C0,C0,C0,C1,C1,C1,C0,C1,E0,20); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W2,W2,W3,W11,W0); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W2,00,10,A1,B1,C1,C1,C1,C1,C1,C0,C1,C1,C0,C1,C1,C0,C0,C0,C1,C1,C0,C1,C0,C0,C1,C0,C1,C1,C0,C0,E1,30); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W3,W3,W4,W12,W1); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W3,01,11,A0,A0,A1,B0,C0,C0,C1,C0,C1,C1,C0,C0,C0,C0,C0,C0,C0,C1,C1,C1,C0,C0,C1,C1,C0,C0,C1,C0,E1,30); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W4,W4,W5,W13,W2); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W4,00,10,A1,B0,C1,C0,C1,C0,C1,C1,C0,C0,C1,C1,C1,C0,C0,C1,C0,C1,C0,C0,C0,C0,C1,C0,C1,C0,C0,C1,E1,30); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W5,W5,W6,W14,W3); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W5,01,11,A0,A1,B1,C1,C0,C1,C0,C1,C0,C1,C0,C0,C0,C0,C0,C1,C0,C1,C0,C1,C1,C0,C0,C1,C1,C0,C1,C1,E1,30); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W6,W6,W7,W15,W4); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W6,00,11,A1,B1,C0,C1,C0,C0,C1,C0,C0,C1,C0,C0,C1,C1,C0,C1,C0,C0,C0,C0,C1,C1,C1,C0,C0,C0,C0,C0,E0,21); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W7,W7,W8,W0,W5); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W7,01,10,A1,B0,C0,C0,C0,C1,C0,C0,C1,C1,C0,C1,C0,C0,C0,C1,C0,C0,C1,C1,C1,C0,C0,C1,C0,C0,C1,C0,E0,21); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W8,W8,W9,W1,W6); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W8,01,10,A0,A0,A0,A1,B0,C1,C0,C0,C0,C1,C0,C1,C1,C1,C1,C1,C1,C1,C1,C1,C0,C1,C0,C1,C0,C0,C0,C1,E0,21); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W9,W9,W10,W2,W7); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W9,01,11,A0,A1,B0,C0,C1,C0,C0,C1,C1,C0,C0,C1,C1,C0,C0,C1,C0,C1,C1,C0,C0,C0,C0,C0,C0,C1,C0,C1,E0,21); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W10,W10,W11,W3,W8); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W10,00,10,A0,A0,A1,B1,C1,C0,C1,C1,C0,C1,C0,C0,C0,C1,C1,C1,C0,C1,C0,C0,C1,C0,C0,C1,C0,C0,C0,C0,E1,31); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W11,W11,W12,W4,W9); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W11,01,11,A0,A0,A0,A1,B0,C1,C1,C0,C0,C0,C1,C0,C1,C0,C0,C0,C1,C1,C0,C1,C1,C0,C1,C1,C1,C0,C0,C0,E1,31); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W12,W12,W13,W5,W10); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W12,01,10,A0,A1,B1,C0,C0,C0,C0,C0,C0,C1,C0,C1,C1,C1,C0,C1,C0,C0,C1,C0,C0,C1,C1,C0,C0,C0,C1,C0,E1,31); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W13,W13,W14,W6,W11); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W13,00,10,A1,B0,C0,C1,C0,C0,C0,C1,C1,C0,C0,C0,C0,C0,C1,C0,C0,C1,C1,C0,C0,C1,C0,C1,C1,C0,C1,C0,E1,31); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W14,W14,W15,W7,W12); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W14,01,10,A1,B0,C0,C0,C0,C1,C1,C0,C1,C0,C1,C1,C0,C0,C0,C1,C1,C1,C0,C0,C0,C0,C0,C0,C1,C0,C1,C1,E1,31); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W15,W15,W0,W8,W13); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W15,00,10,A0,A0,A1,B1,C1,C0,C0,C0,C0,C0,C0,C1,C0,C1,C0,C1,C0,C1,C0,C1,C1,C0,C0,C0,C0,C0,C1,C0,E0,20); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W0,W0,W1,W9,W14); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W0,00,11,A1,B0,C1,C0,C0,C0,C1,C0,C0,C0,C0,C0,C1,C1,C0,C0,C1,C0,C0,C1,C0,C1,C1,C0,C0,C1,C1,C0,E0,20); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W1,W1,W2,W10,W15); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W1,00,10,A0,A1,B0,C0,C0,C0,C0,C0,C1,C1,C0,C1,C1,C0,C1,C1,C1,C0,C1,C1,C0,C0,C0,C1,C1,C1,C1,C0,E0,20); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W2,W2,W3,W11,W0); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W2,00,10,A1,B1,C0,C0,C1,C0,C1,C1,C1,C0,C1,C1,C1,C0,C0,C0,C0,C1,C0,C0,C1,C0,C1,C1,C1,C0,C0,C1,E0,20); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W3,W3,W4,W12,W1); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W3,01,10,A1,B0,C1,C1,C0,C1,C0,C0,C1,C1,C1,C1,C0,C1,C0,C0,C0,C0,C1,C1,C0,C1,C0,C0,C1,C0,C1,C1,E0,20); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W4,W4,W5,W13,W2); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W4,01,11,A0,A0,A1,B1,C0,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,C0,C1,C1,C1,C0,C0,C0,C1,C0,C0,C1,C1,C1,E0,20); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W5,W5,W6,W14,W3); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W5,00,11,A0,A1,B0,C0,C1,C0,C0,C1,C0,C1,C0,C1,C0,C1,C0,C0,C0,C1,C1,C0,C1,C1,C0,C1,C1,C1,C0,C0,E1,30); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W6,W6,W7,W15,W4); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W6,01,11,A1,B1,C0,C0,C1,C0,C0,C1,C0,C1,C0,C0,C1,C1,C0,C0,C1,C1,C1,C0,C0,C1,C1,C1,C0,C1,C1,C0,E1,30); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  W_SCHED_429(W7,W7,W8,W0,W5); \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W7,01,11,A0,A0,A1,B1,C1,C1,C1,C1,C1,C1,C0,C1,C1,C0,C0,C1,C1,C1,C0,C1,C0,C0,C0,C0,C0,C1,C0,C1,E1,30); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  W_SCHED_429(W8,W8,W9,W1,W6); \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W8,00,11,A1,B1,C0,C1,C1,C1,C0,C1,C0,C0,C0,C0,C0,C1,C1,C1,C1,C1,C0,C0,C0,C1,C0,C0,C1,C0,C1,C1,E1,30); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  W_SCHED_429(W9,W9,W10,W2,W7); \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W9,01,11,A1,B1,C0,C1,C1,C0,C1,C1,C0,C0,C0,C1,C1,C0,C1,C0,C1,C0,C0,C1,C0,C1,C0,C0,C0,C1,C1,C1,E1,30); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  W_SCHED_429(W10,W10,W11,W3,W8); \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W10,00,10,A1,B0,C1,C0,C0,C0,C0,C0,C0,C1,C1,C1,C1,C0,C0,C0,C0,C1,C0,C0,C1,C1,C0,C0,C1,C0,C0,C0,E0,21); \
  ADD2_154(E3,A3,T1A); \
  AB0[0]=(A2[0]^A1[0])&A0[0]; AB0[1]=(A2[1]^A1[1])&A0[1]; AB0[2]=(A2[2]^A1[2])&A0[2]; AB0[3]=(A2[3]^A1[3])&A0[3]; AB0[4]=(A2[4]^A1[4])&A0[4]; AB0[5]=(A2[5]^A1[5])&A0[5]; AB0[6]=(A2[6]^A1[6])&A0[6]; AB0[7]=(A2[7]^A1[7])&A0[7]; AB0[8]=(A2[8]^A1[8])&A0[8]; AB0[9]=(A2[9]^A1[9])&A0[9]; AB0[10]=(A2[10]^A1[10])&A0[10]; AB0[11]=(A2[11]^A1[11])&A0[11]; AB0[12]=(A2[12]^A1[12])&A0[12]; AB0[13]=(A2[13]^A1[13])&A0[13]; AB0[14]=(A2[14]^A1[14])&A0[14]; AB0[15]=(A2[15]^A1[15])&A0[15]; AB0[16]=(A2[16]^A1[16])&A0[16]; AB0[17]=(A2[17]^A1[17])&A0[17]; AB0[18]=(A2[18]^A1[18])&A0[18]; AB0[19]=(A2[19]^A1[19])&A0[19]; AB0[20]=(A2[20]^A1[20])&A0[20]; AB0[21]=(A2[21]^A1[21])&A0[21]; AB0[22]=(A2[22]^A1[22])&A0[22]; AB0[23]=(A2[23]^A1[23])&A0[23]; AB0[24]=(A2[24]^A1[24])&A0[24]; AB0[25]=(A2[25]^A1[25])&A0[25]; AB0[26]=(A2[26]^A1[26])&A0[26]; AB0[27]=(A2[27]^A1[27])&A0[27]; AB0[28]=(A2[28]^A1[28])&A0[28]; AB0[29]=(A2[29]^A1[29])&A0[29]; AB0[30]=(A2[30]^A1[30])&A0[30]; AB0[31]=(A2[31]^A1[31])&A0[31]; \
  ADD2_154(A3,T1A,AB0); \
  W_SCHED_429(W11,W11,W12,W4,W9); \
  T1_RUN(T1M5,E3,E2,E1,E0,FG1,FG0,W11,00,10,A0,A1,B0,C0,C0,C0,C0,C1,C0,C0,C0,C0,C0,C0,C1,C1,C1,C0,C0,C0,C1,C1,C0,C0,C1,C1,C0,C0,E0,21); \
  ADD2_154(E0,A0,T1M5); \
  W_SCHED_429(W12,W12,W13,W5,W10); \
  { uint32_t _fg0=E3[0]^E2[0]; FG0[0]=_fg0; uint32_t _hc0=FG1[0]^(E0[0]&_fg0); uint32_t _vS0=S1B(E0,0u); uint32_t _v1=(A1[0])^(_vS0); uint32_t _v2,_v3,_v4; MDFA(W12[0],E1[0],_hc0,A1[0],_v1,_v2,_v3,_v4); E1[0]=_v2; uint32_t _fg1=E3[1]^E2[1]; FG0[1]=_fg1; uint32_t _hc1=FG1[1]^(E0[1]&_fg1); uint32_t _vS1=S1B(E0,1u); uint32_t _v5,_v6,_v7; PFA(A1[1],_vS1,W12[1],_v5,_v6,_v7); uint32_t _v8,_v9,_v10; MDFA(_v5,E1[1],_hc1,_v3,_v4,_v8,_v9,_v10); E1[1]=_v8; uint32_t _fg2=E3[2]^E2[2]; FG0[2]=_fg2; uint32_t _hc2=FG1[2]^(E0[2]&_fg2); uint32_t _vS2=S1B(E0,2u); uint32_t _v11=(A1[2])^(_vS2); uint32_t _v12,_v13,_v14; MDFA(W12[2],E1[2],_hc2,_v6,_v7,_v12,_v13,_v14); uint32_t _v15,_v16,_v17; MDFA(_v12,_v9,_v10,A1[2],_v11,_v15,_v16,_v17); E1[2]=_v15; uint32_t _fg3=E3[3]^E2[3]; FG0[3]=_fg3; uint32_t _hc3=FG1[3]^(E0[3]&_fg3); uint32_t _vS3=S1B(E0,3u); uint32_t _v18,_v19,_v20; PFAP(A1[3],E1[3],_hc3,_v18,_v19,_v20); uint32_t _v21,_v22; FA(_vS3,W12[3],_v18,_v21,_v22); uint32_t _v23,_v24,_v25; MDFA(_v21,_v13,_v14,_v16,_v17,_v23,_v24,_v25); E1[3]=_v23; uint32_t _fg4=E3[4]^E2[4]; FG0[4]=_fg4; uint32_t _hc4=FG1[4]^(E0[4]&_fg4); uint32_t _vS4=S1B(E0,4u); uint32_t _v26=(A1[4])^(_vS4); uint32_t _v27,_v28; HA1(W12[4],_v22,_v27,_v28); uint32_t _v29,_v30,_v31; MDFA(_v27,E1[4],_hc4,_v19,_v20,_v29,_v30,_v31); uint32_t _v32,_v33,_v34; MDFA(_v29,_v24,_v25,A1[4],_v26,_v32,_v33,_v34); E1[4]=_v32; uint32_t _fg5=E3[5]^E2[5]; FG0[5]=_fg5; uint32_t _hc5=FG1[5]^(E0[5]&_fg5); uint32_t _vS5=S1B(E0,5u); uint32_t _v35=(A1[5])^(_vS5); uint32_t _v36,_v37; HA1(W12[5],_v28,_v36,_v37); uint32_t _v38,_v39,_v40; MDFA(_v36,E1[5],_hc5,_v30,_v31,_v38,_v39,_v40); uint32_t _v41,_v42,_v43; MDFA(_v38,_v33,_v34,A1[5],_v35,_v41,_v42,_v43); E1[5]=_v41; uint32_t _fg6=E3[6]^E2[6]; FG0[6]=_fg6; uint32_t _hc6=FG1[6]^(E0[6]&_fg6); uint32_t _vS6=S1B(E0,6u); uint32_t _v44=(A1[6])^(_vS6); uint32_t _v45,_v46; HA1(W12[6],_v37,_v45,_v46); uint32_t _v47,_v48,_v49; MDFA(_v45,E1[6],_hc6,_v39,_v40,_v47,_v48,_v49); uint32_t _v50,_v51,_v52; MDFA(_v47,_v42,_v43,A1[6],_v44,_v50,_v51,_v52); E1[6]=_v50; uint32_t _fg7=E3[7]^E2[7]; FG0[7]=_fg7; uint32_t _hc7=FG1[7]^(E0[7]&_fg7); uint32_t _vS7=S1B(E0,7u); uint32_t _v53=(A1[7])^(_vS7); uint32_t _v54,_v55; HA1(W12[7],_v46,_v54,_v55); uint32_t _v56,_v57,_v58; MDFA(_v54,E1[7],_hc7,_v48,_v49,_v56,_v57,_v58); uint32_t _v59,_v60,_v61; MDFA(_v56,_v51,_v52,A1[7],_v53,_v59,_v60,_v61); E1[7]=_v59; uint32_t _fg8=E3[8]^E2[8]; FG0[8]=_fg8; uint32_t _hc8=FG1[8]^(E0[8]&_fg8); uint32_t _vS8=S1B(E0,8u); uint32_t _v62=(A1[8])^(_vS8); uint32_t _v63,_v64; HA1(W12[8],_v55,_v63,_v64); uint32_t _v65,_v66,_v67; MDFA(_v63,E1[8],_hc8,_v57,_v58,_v65,_v66,_v67); uint32_t _v68,_v69,_v70; MDFA(_v65,_v60,_v61,A1[8],_v62,_v68,_v69,_v70); E1[8]=_v68; uint32_t _fg9=E3[9]^E2[9]; FG0[9]=_fg9; uint32_t _hc9=FG1[9]^(E0[9]&_fg9); uint32_t _vS9=S1B(E0,9u); uint32_t _v71=(A1[9])^(_vS9); uint32_t _v72,_v73; HA1(W12[9],_v64,_v72,_v73); uint32_t _v74,_v75,_v76; MDFA(_v72,E1[9],_hc9,_v66,_v67,_v74,_v75,_v76); uint32_t _v77,_v78,_v79; MDFA(_v74,_v69,_v70,A1[9],_v71,_v77,_v78,_v79); E1[9]=_v77; uint32_t _fg10=E3[10]^E2[10]; FG0[10]=_fg10; uint32_t _hc10=FG1[10]^(E0[10]&_fg10); uint32_t _vS10=S1B(E0,10u); uint32_t _v80=(A1[10])^(_vS10); uint32_t _v81,_v82; HA1(W12[10],_v73,_v81,_v82); uint32_t _v83,_v84,_v85; MDFA(_v81,E1[10],_hc10,_v75,_v76,_v83,_v84,_v85); uint32_t _v86,_v87,_v88; MDFA(_v83,_v78,_v79,A1[10],_v80,_v86,_v87,_v88); E1[10]=_v86; uint32_t _fg11=E3[11]^E2[11]; FG0[11]=_fg11; uint32_t _hc11=FG1[11]^(E0[11]&_fg11); uint32_t _vS11=S1B(E0,11u); uint32_t _v89=(A1[11])^(_vS11); uint32_t _v90,_v91; HA1(W12[11],_v82,_v90,_v91); uint32_t _v92,_v93,_v94; MDFA(_v90,E1[11],_hc11,_v84,_v85,_v92,_v93,_v94); uint32_t _v95,_v96,_v97; MDFA(_v92,_v87,_v88,A1[11],_v89,_v95,_v96,_v97); E1[11]=_v95; uint32_t _fg12=E3[12]^E2[12]; FG0[12]=_fg12; uint32_t _hc12=FG1[12]^(E0[12]&_fg12); uint32_t _vS12=S1B(E0,12u); uint32_t _v98=(A1[12])^(_vS12); uint32_t _v99,_v100; HA1(W12[12],_v91,_v99,_v100); uint32_t _v101,_v102,_v103; MDFA(_v99,E1[12],_hc12,_v93,_v94,_v101,_v102,_v103); uint32_t _v104,_v105,_v106; MDFA(_v101,_v96,_v97,A1[12],_v98,_v104,_v105,_v106); E1[12]=_v104; uint32_t _fg13=E3[13]^E2[13]; FG0[13]=_fg13; uint32_t _hc13=FG1[13]^(E0[13]&_fg13); uint32_t _vS13=S1B(E0,13u); uint32_t _v107=(A1[13])^(_vS13); uint32_t _v108,_v109; HA1(W12[13],_v100,_v108,_v109); uint32_t _v110,_v111,_v112; MDFA(_v108,E1[13],_hc13,_v102,_v103,_v110,_v111,_v112); uint32_t _v113,_v114,_v115; MDFA(_v110,_v105,_v106,A1[13],_v107,_v113,_v114,_v115); E1[13]=_v113; uint32_t _fg14=E3[14]^E2[14]; FG0[14]=_fg14; uint32_t _hc14=FG1[14]^(E0[14]&_fg14); uint32_t _vS14=S1B(E0,14u); uint32_t _v116=(A1[14])^(_vS14); uint32_t _v117,_v118; HA1(W12[14],_v109,_v117,_v118); uint32_t _v119,_v120,_v121; MDFA(_v117,E1[14],_hc14,_v111,_v112,_v119,_v120,_v121); uint32_t _v122,_v123,_v124; MDFA(_v119,_v114,_v115,A1[14],_v116,_v122,_v123,_v124); E1[14]=_v122; uint32_t _fg15=E3[15]^E2[15]; FG0[15]=_fg15; uint32_t _hc15=FG1[15]^(E0[15]&_fg15); uint32_t _vS15=S1B(E0,15u); uint32_t _v125=(A1[15])^(_vS15); uint32_t _v126,_v127; HA1(W12[15],_v118,_v126,_v127); uint32_t _v128,_v129,_v130; MDFA(_v126,E1[15],_hc15,_v120,_v121,_v128,_v129,_v130); uint32_t _v131,_v132,_v133; MDFA(_v128,_v123,_v124,A1[15],_v125,_v131,_v132,_v133); E1[15]=_v131; uint32_t _fg16=E3[16]^E2[16]; FG0[16]=_fg16; uint32_t _hc16=FG1[16]^(E0[16]&_fg16); uint32_t _vS16=S1B(E0,16u); uint32_t _v134=(A1[16])^(_vS16); uint32_t _v135,_v136; HA(W12[16],_v127,_v135,_v136); uint32_t _v137,_v138,_v139; MDFA(_v135,E1[16],_hc16,_v129,_v130,_v137,_v138,_v139); uint32_t _v140,_v141,_v142; MDFA(_v137,_v132,_v133,A1[16],_v134,_v140,_v141,_v142); E1[16]=_v140; uint32_t _fg17=E3[17]^E2[17]; FG0[17]=_fg17; uint32_t _hc17=FG1[17]^(E0[17]&_fg17); uint32_t _vS17=S1B(E0,17u); uint32_t _v143=(A1[17])^(_vS17); uint32_t _v144,_v145; HA1(W12[17],_v136,_v144,_v145); uint32_t _v146,_v147,_v148; MDFA(_v144,E1[17],_hc17,_v138,_v139,_v146,_v147,_v148); uint32_t _v149,_v150,_v151; MDFA(_v146,_v141,_v142,A1[17],_v143,_v149,_v150,_v151); E1[17]=_v149; uint32_t _fg18=E3[18]^E2[18]; FG0[18]=_fg18; uint32_t _hc18=FG1[18]^(E0[18]&_fg18); uint32_t _vS18=S1B(E0,18u); uint32_t _v152=(A1[18])^(_vS18); uint32_t _v153,_v154; HA1(W12[18],_v145,_v153,_v154); uint32_t _v155,_v156,_v157; MDFA(_v153,E1[18],_hc18,_v147,_v148,_v155,_v156,_v157); uint32_t _v158,_v159,_v160; MDFA(_v155,_v150,_v151,A1[18],_v152,_v158,_v159,_v160); E1[18]=_v158; uint32_t _fg19=E3[19]^E2[19]; FG0[19]=_fg19; uint32_t _hc19=FG1[19]^(E0[19]&_fg19); uint32_t _vS19=S1B(E0,19u); uint32_t _v161=(A1[19])^(_vS19); uint32_t _v162,_v163; HA1(W12[19],_v154,_v162,_v163); uint32_t _v164,_v165,_v166; MDFA(_v162,E1[19],_hc19,_v156,_v157,_v164,_v165,_v166); uint32_t _v167,_v168,_v169; MDFA(_v164,_v159,_v160,A1[19],_v161,_v167,_v168,_v169); E1[19]=_v167; uint32_t _fg20=E3[20]^E2[20]; FG0[20]=_fg20; uint32_t _hc20=FG1[20]^(E0[20]&_fg20); uint32_t _vS20=S1B(E0,20u); uint32_t _v170=(A1[20])^(_vS20); uint32_t _v171,_v172; HA1(W12[20],_v163,_v171,_v172); uint32_t _v173,_v174,_v175; MDFA(_v171,E1[20],_hc20,_v165,_v166,_v173,_v174,_v175); uint32_t _v176,_v177,_v178; MDFA(_v173,_v168,_v169,A1[20],_v170,_v176,_v177,_v178); E1[20]=_v176; uint32_t _fg21=E3[21]^E2[21]; FG0[21]=_fg21; uint32_t _hc21=FG1[21]^(E0[21]&_fg21); uint32_t _vS21=S1B(E0,21u); uint32_t _v179=(A1[21])^(_vS21); uint32_t _v180,_v181; HA1(W12[21],_v172,_v180,_v181); uint32_t _v182,_v183,_v184; MDFA(_v180,E1[21],_hc21,_v174,_v175,_v182,_v183,_v184); uint32_t _v185,_v186,_v187; MDFA(_v182,_v177,_v178,A1[21],_v179,_v185,_v186,_v187); E1[21]=_v185; uint32_t _fg22=E3[22]^E2[22]; FG0[22]=_fg22; uint32_t _hc22=FG1[22]^(E0[22]&_fg22); uint32_t _vS22=S1B(E0,22u); uint32_t _v188=(A1[22])^(_vS22); uint32_t _v189,_v190; HA(W12[22],_v181,_v189,_v190); uint32_t _v191,_v192,_v193; MDFA(_v189,E1[22],_hc22,_v183,_v184,_v191,_v192,_v193); uint32_t _v194,_v195,_v196; MDFA(_v191,_v186,_v187,A1[22],_v188,_v194,_v195,_v196); E1[22]=_v194; uint32_t _fg23=E3[23]^E2[23]; FG0[23]=_fg23; uint32_t _hc23=FG1[23]^(E0[23]&_fg23); uint32_t _vS23=S1B(E0,23u); uint32_t _v197=(A1[23])^(_vS23); uint32_t _v198,_v199; HA1(W12[23],_v190,_v198,_v199); uint32_t _v200,_v201,_v202; MDFA(_v198,E1[23],_hc23,_v192,_v193,_v200,_v201,_v202); uint32_t _v203,_v204,_v205; MDFA(_v200,_v195,_v196,A1[23],_v197,_v203,_v204,_v205); E1[23]=_v203; uint32_t _fg24=E3[24]^E2[24]; FG0[24]=_fg24; uint32_t _hc24=FG1[24]^(E0[24]&_fg24); uint32_t _vS24=S1B(E0,24u); uint32_t _v206=(A1[24])^(_vS24); uint32_t _v207,_v208; HA(W12[24],_v199,_v207,_v208); uint32_t _v209,_v210,_v211; MDFA(_v207,E1[24],_hc24,_v201,_v202,_v209,_v210,_v211); uint32_t _v212,_v213,_v214; MDFA(_v209,_v204,_v205,A1[24],_v206,_v212,_v213,_v214); E1[24]=_v212; uint32_t _fg25=E3[25]^E2[25]; FG0[25]=_fg25; uint32_t _hc25=FG1[25]^(E0[25]&_fg25); uint32_t _vS25=S1B(E0,25u); uint32_t _v215=(A1[25])^(_vS25); uint32_t _v216,_v217; HA(W12[25],_v208,_v216,_v217); uint32_t _v218,_v219,_v220; MDFA(_v216,E1[25],_hc25,_v210,_v211,_v218,_v219,_v220); uint32_t _v221,_v222,_v223; MDFA(_v218,_v213,_v214,A1[25],_v215,_v221,_v222,_v223); E1[25]=_v221; uint32_t _fg26=E3[26]^E2[26]; FG0[26]=_fg26; uint32_t _hc26=FG1[26]^(E0[26]&_fg26); uint32_t _vS26=S1B(E0,26u); uint32_t _v224=(A1[26])^(_vS26); uint32_t _v225,_v226; HA(W12[26],_v217,_v225,_v226); uint32_t _v227,_v228,_v229; MDFA(_v225,E1[26],_hc26,_v219,_v220,_v227,_v228,_v229); uint32_t _v230,_v231,_v232; MDFA(_v227,_v222,_v223,A1[26],_v224,_v230,_v231,_v232); E1[26]=_v230; uint32_t _fg27=E3[27]^E2[27]; FG0[27]=_fg27; uint32_t _hc27=FG1[27]^(E0[27]&_fg27); uint32_t _vS27=S1B(E0,27u); uint32_t _v233=(A1[27])^(_vS27); uint32_t _v234,_v235; HA(W12[27],_v226,_v234,_v235); uint32_t _v236,_v237,_v238; MDFA(_v234,E1[27],_hc27,_v228,_v229,_v236,_v237,_v238); uint32_t _v239,_v240,_v241; MDFA(_v236,_v231,_v232,A1[27],_v233,_v239,_v240,_v241); E1[27]=_v239; uint32_t _fg28=E3[28]^E2[28]; FG0[28]=_fg28; uint32_t _hc28=FG1[28]^(E0[28]&_fg28); uint32_t _vS28=S1B(E0,28u); uint32_t _v242=(A1[28])^(_vS28); uint32_t _v243,_v244; HA1(W12[28],_v235,_v243,_v244); uint32_t _v245,_v246,_v247; MDFA(_v243,E1[28],_hc28,_v237,_v238,_v245,_v246,_v247); uint32_t _v248,_v249,_v250; MDFA(_v245,_v240,_v241,A1[28],_v242,_v248,_v249,_v250); E1[28]=_v248; uint32_t _fg29=E3[29]^E2[29]; FG0[29]=_fg29; uint32_t _hc29=FG1[29]^(E0[29]&_fg29); uint32_t _vS29=S1B(E0,29u); uint32_t _v251=(A1[29])^(_vS29); uint32_t _v252,_v253; HA(W12[29],_v244,_v252,_v253); uint32_t _v254,_v255,_v256; MDFA(_v252,E1[29],_hc29,_v246,_v247,_v254,_v255,_v256); uint32_t _v257,_v258,_v259; MDFA(_v254,_v249,_v250,A1[29],_v251,_v257,_v258,_v259); E1[29]=_v257; uint32_t _fg30=E3[30]^E2[30]; FG0[30]=_fg30; uint32_t _hc30=FG1[30]^(E0[30]&_fg30); uint32_t _vS30=S1B(E0,30u); uint32_t _v260=(A1[30])^(_vS30); uint32_t _v261,_v262; HA(W12[30],_v253,_v261,_v262); uint32_t _v263,_v264; MDFA_30(_v261,E1[30],_hc30,_v255,_v256,_v263,_v264); uint32_t _v265,_v266; MDFA_30(_v263,_v258,_v259,A1[30],_v260,_v265,_v266); E1[30]=_v265; uint32_t _fg31=E3[31]^E2[31]; FG0[31]=_fg31; uint32_t _hc31=FG1[31]^(E0[31]&_fg31); uint32_t _vS31=S1B(E0,31u); E1[31]=~(A1[31]^_vS31^W12[31]^_hc31^_v262^_v264^_v266); } \
  W_SCHED_429(W13,W13,W14,W6,W11); \
  { uint32_t _fg0=E0[0]^E3[0]; FG1[0]=_fg0; uint32_t _hc0=FG0[0]^(E1[0]&_fg0); uint32_t _vS0=S1B(E1,0u); uint32_t _v1,_v2,_v3; PFAP(A2[0],E2[0],_hc0,_v1,_v2,_v3); uint32_t _v4,_v5; FA(_vS0,W13[0],_v1,_v4,_v5); E2[0]=_v4; uint32_t _fg1=E0[1]^E3[1]; FG1[1]=_fg1; uint32_t _hc1=FG0[1]^(E1[1]&_fg1); uint32_t _vS1=S1B(E1,1u); uint32_t _v6,_v7; HA1(A2[1],_vS1,_v6,_v7); uint32_t _v8,_v9; FA(W13[1],_v5,_v6,_v8,_v9); uint32_t _v10,_v11,_v12; MDFA(_v8,E2[1],_hc1,_v2,_v3,_v10,_v11,_v12); E2[1]=_v10; uint32_t _fg2=E0[2]^E3[2]; FG1[2]=_fg2; uint32_t _hc2=FG0[2]^(E1[2]&_fg2); uint32_t _vS2=S1B(E1,2u); uint32_t _v13=(A2[2])^(_vS2); uint32_t _v14=(W13[2])^(_v7); uint32_t _v15,_v16,_v17; MDFA(_v9,E2[2],_hc2,_v11,_v12,_v15,_v16,_v17); uint32_t _v18,_v19,_v20; MDFA(_v15,A2[2],_v13,W13[2],_v14,_v18,_v19,_v20); E2[2]=_v18; uint32_t _fg3=E0[3]^E3[3]; FG1[3]=_fg3; uint32_t _hc3=FG0[3]^(E1[3]&_fg3); uint32_t _vS3=S1B(E1,3u); uint32_t _v21,_v22,_v23; PFAP(A2[3],E2[3],_hc3,_v21,_v22,_v23); uint32_t _v24,_v25; FA(_vS3,W13[3],_v21,_v24,_v25); uint32_t _v26,_v27,_v28; MDFA(_v24,_v16,_v17,_v19,_v20,_v26,_v27,_v28); E2[3]=_v26; uint32_t _fg4=E0[4]^E3[4]; FG1[4]=_fg4; uint32_t _hc4=FG0[4]^(E1[4]&_fg4); uint32_t _vS4=S1B(E1,4u); uint32_t _v29=(A2[4])^(_vS4); uint32_t _v30,_v31; HA(W13[4],_v25,_v30,_v31); uint32_t _v32,_v33,_v34; MDFA(_v30,E2[4],_hc4,_v22,_v23,_v32,_v33,_v34); uint32_t _v35,_v36,_v37; MDFA(_v32,_v27,_v28,A2[4],_v29,_v35,_v36,_v37); E2[4]=_v35; uint32_t _fg5=E0[5]^E3[5]; FG1[5]=_fg5; uint32_t _hc5=FG0[5]^(E1[5]&_fg5); uint32_t _vS5=S1B(E1,5u); uint32_t _v38=(A2[5])^(_vS5); uint32_t _v39,_v40; HA1(W13[5],_v31,_v39,_v40); uint32_t _v41,_v42,_v43; MDFA(_v39,E2[5],_hc5,_v33,_v34,_v41,_v42,_v43); uint32_t _v44,_v45,_v46; MDFA(_v41,_v36,_v37,A2[5],_v38,_v44,_v45,_v46); E2[5]=_v44; uint32_t _fg6=E0[6]^E3[6]; FG1[6]=_fg6; uint32_t _hc6=FG0[6]^(E1[6]&_fg6); uint32_t _vS6=S1B(E1,6u); uint32_t _v47=(A2[6])^(_vS6); uint32_t _v48,_v49; HA1(W13[6],_v40,_v48,_v49); uint32_t _v50,_v51,_v52; MDFA(_v48,E2[6],_hc6,_v42,_v43,_v50,_v51,_v52); uint32_t _v53,_v54,_v55; MDFA(_v50,_v45,_v46,A2[6],_v47,_v53,_v54,_v55); E2[6]=_v53; uint32_t _fg7=E0[7]^E3[7]; FG1[7]=_fg7; uint32_t _hc7=FG0[7]^(E1[7]&_fg7); uint32_t _vS7=S1B(E1,7u); uint32_t _v56=(A2[7])^(_vS7); uint32_t _v57,_v58; HA1(W13[7],_v49,_v57,_v58); uint32_t _v59,_v60,_v61; MDFA(_v57,E2[7],_hc7,_v51,_v52,_v59,_v60,_v61); uint32_t _v62,_v63,_v64; MDFA(_v59,_v54,_v55,A2[7],_v56,_v62,_v63,_v64); E2[7]=_v62; uint32_t _fg8=E0[8]^E3[8]; FG1[8]=_fg8; uint32_t _hc8=FG0[8]^(E1[8]&_fg8); uint32_t _vS8=S1B(E1,8u); uint32_t _v65=(A2[8])^(_vS8); uint32_t _v66,_v67; HA(W13[8],_v58,_v66,_v67); uint32_t _v68,_v69,_v70; MDFA(_v66,E2[8],_hc8,_v60,_v61,_v68,_v69,_v70); uint32_t _v71,_v72,_v73; MDFA(_v68,_v63,_v64,A2[8],_v65,_v71,_v72,_v73); E2[8]=_v71; uint32_t _fg9=E0[9]^E3[9]; FG1[9]=_fg9; uint32_t _hc9=FG0[9]^(E1[9]&_fg9); uint32_t _vS9=S1B(E1,9u); uint32_t _v74=(A2[9])^(_vS9); uint32_t _v75,_v76; HA(W13[9],_v67,_v75,_v76); uint32_t _v77,_v78,_v79; MDFA(_v75,E2[9],_hc9,_v69,_v70,_v77,_v78,_v79); uint32_t _v80,_v81,_v82; MDFA(_v77,_v72,_v73,A2[9],_v74,_v80,_v81,_v82); E2[9]=_v80; uint32_t _fg10=E0[10]^E3[10]; FG1[10]=_fg10; uint32_t _hc10=FG0[10]^(E1[10]&_fg10); uint32_t _vS10=S1B(E1,10u); uint32_t _v83=(A2[10])^(_vS10); uint32_t _v84,_v85; HA1(W13[10],_v76,_v84,_v85); uint32_t _v86,_v87,_v88; MDFA(_v84,E2[10],_hc10,_v78,_v79,_v86,_v87,_v88); uint32_t _v89,_v90,_v91; MDFA(_v86,_v81,_v82,A2[10],_v83,_v89,_v90,_v91); E2[10]=_v89; uint32_t _fg11=E0[11]^E3[11]; FG1[11]=_fg11; uint32_t _hc11=FG0[11]^(E1[11]&_fg11); uint32_t _vS11=S1B(E1,11u); uint32_t _v92=(A2[11])^(_vS11); uint32_t _v93,_v94; HA1(W13[11],_v85,_v93,_v94); uint32_t _v95,_v96,_v97; MDFA(_v93,E2[11],_hc11,_v87,_v88,_v95,_v96,_v97); uint32_t _v98,_v99,_v100; MDFA(_v95,_v90,_v91,A2[11],_v92,_v98,_v99,_v100); E2[11]=_v98; uint32_t _fg12=E0[12]^E3[12]; FG1[12]=_fg12; uint32_t _hc12=FG0[12]^(E1[12]&_fg12); uint32_t _vS12=S1B(E1,12u); uint32_t _v101=(A2[12])^(_vS12); uint32_t _v102,_v103; HA(W13[12],_v94,_v102,_v103); uint32_t _v104,_v105,_v106; MDFA(_v102,E2[12],_hc12,_v96,_v97,_v104,_v105,_v106); uint32_t _v107,_v108,_v109; MDFA(_v104,_v99,_v100,A2[12],_v101,_v107,_v108,_v109); E2[12]=_v107; uint32_t _fg13=E0[13]^E3[13]; FG1[13]=_fg13; uint32_t _hc13=FG0[13]^(E1[13]&_fg13); uint32_t _vS13=S1B(E1,13u); uint32_t _v110=(A2[13])^(_vS13); uint32_t _v111,_v112; HA1(W13[13],_v103,_v111,_v112); uint32_t _v113,_v114,_v115; MDFA(_v111,E2[13],_hc13,_v105,_v106,_v113,_v114,_v115); uint32_t _v116,_v117,_v118; MDFA(_v113,_v108,_v109,A2[13],_v110,_v116,_v117,_v118); E2[13]=_v116; uint32_t _fg14=E0[14]^E3[14]; FG1[14]=_fg14; uint32_t _hc14=FG0[14]^(E1[14]&_fg14); uint32_t _vS14=S1B(E1,14u); uint32_t _v119=(A2[14])^(_vS14); uint32_t _v120,_v121; HA1(W13[14],_v112,_v120,_v121); uint32_t _v122,_v123,_v124; MDFA(_v120,E2[14],_hc14,_v114,_v115,_v122,_v123,_v124); uint32_t _v125,_v126,_v127; MDFA(_v122,_v117,_v118,A2[14],_v119,_v125,_v126,_v127); E2[14]=_v125; uint32_t _fg15=E0[15]^E3[15]; FG1[15]=_fg15; uint32_t _hc15=FG0[15]^(E1[15]&_fg15); uint32_t _vS15=S1B(E1,15u); uint32_t _v128=(A2[15])^(_vS15); uint32_t _v129,_v130; HA(W13[15],_v121,_v129,_v130); uint32_t _v131,_v132,_v133; MDFA(_v129,E2[15],_hc15,_v123,_v124,_v131,_v132,_v133); uint32_t _v134,_v135,_v136; MDFA(_v131,_v126,_v127,A2[15],_v128,_v134,_v135,_v136); E2[15]=_v134; uint32_t _fg16=E0[16]^E3[16]; FG1[16]=_fg16; uint32_t _hc16=FG0[16]^(E1[16]&_fg16); uint32_t _vS16=S1B(E1,16u); uint32_t _v137=(A2[16])^(_vS16); uint32_t _v138,_v139; HA(W13[16],_v130,_v138,_v139); uint32_t _v140,_v141,_v142; MDFA(_v138,E2[16],_hc16,_v132,_v133,_v140,_v141,_v142); uint32_t _v143,_v144,_v145; MDFA(_v140,_v135,_v136,A2[16],_v137,_v143,_v144,_v145); E2[16]=_v143; uint32_t _fg17=E0[17]^E3[17]; FG1[17]=_fg17; uint32_t _hc17=FG0[17]^(E1[17]&_fg17); uint32_t _vS17=S1B(E1,17u); uint32_t _v146=(A2[17])^(_vS17); uint32_t _v147,_v148; HA(W13[17],_v139,_v147,_v148); uint32_t _v149,_v150,_v151; MDFA(_v147,E2[17],_hc17,_v141,_v142,_v149,_v150,_v151); uint32_t _v152,_v153,_v154; MDFA(_v149,_v144,_v145,A2[17],_v146,_v152,_v153,_v154); E2[17]=_v152; uint32_t _fg18=E0[18]^E3[18]; FG1[18]=_fg18; uint32_t _hc18=FG0[18]^(E1[18]&_fg18); uint32_t _vS18=S1B(E1,18u); uint32_t _v155=(A2[18])^(_vS18); uint32_t _v156,_v157; HA(W13[18],_v148,_v156,_v157); uint32_t _v158,_v159,_v160; MDFA(_v156,E2[18],_hc18,_v150,_v151,_v158,_v159,_v160); uint32_t _v161,_v162,_v163; MDFA(_v158,_v153,_v154,A2[18],_v155,_v161,_v162,_v163); E2[18]=_v161; uint32_t _fg19=E0[19]^E3[19]; FG1[19]=_fg19; uint32_t _hc19=FG0[19]^(E1[19]&_fg19); uint32_t _vS19=S1B(E1,19u); uint32_t _v164=(A2[19])^(_vS19); uint32_t _v165,_v166; HA(W13[19],_v157,_v165,_v166); uint32_t _v167,_v168,_v169; MDFA(_v165,E2[19],_hc19,_v159,_v160,_v167,_v168,_v169); uint32_t _v170,_v171,_v172; MDFA(_v167,_v162,_v163,A2[19],_v164,_v170,_v171,_v172); E2[19]=_v170; uint32_t _fg20=E0[20]^E3[20]; FG1[20]=_fg20; uint32_t _hc20=FG0[20]^(E1[20]&_fg20); uint32_t _vS20=S1B(E1,20u); uint32_t _v173=(A2[20])^(_vS20); uint32_t _v174,_v175; HA1(W13[20],_v166,_v174,_v175); uint32_t _v176,_v177,_v178; MDFA(_v174,E2[20],_hc20,_v168,_v169,_v176,_v177,_v178); uint32_t _v179,_v180,_v181; MDFA(_v176,_v171,_v172,A2[20],_v173,_v179,_v180,_v181); E2[20]=_v179; uint32_t _fg21=E0[21]^E3[21]; FG1[21]=_fg21; uint32_t _hc21=FG0[21]^(E1[21]&_fg21); uint32_t _vS21=S1B(E1,21u); uint32_t _v182=(A2[21])^(_vS21); uint32_t _v183,_v184; HA(W13[21],_v175,_v183,_v184); uint32_t _v185,_v186,_v187; MDFA(_v183,E2[21],_hc21,_v177,_v178,_v185,_v186,_v187); uint32_t _v188,_v189,_v190; MDFA(_v185,_v180,_v181,A2[21],_v182,_v188,_v189,_v190); E2[21]=_v188; uint32_t _fg22=E0[22]^E3[22]; FG1[22]=_fg22; uint32_t _hc22=FG0[22]^(E1[22]&_fg22); uint32_t _vS22=S1B(E1,22u); uint32_t _v191=(A2[22])^(_vS22); uint32_t _v192,_v193; HA1(W13[22],_v184,_v192,_v193); uint32_t _v194,_v195,_v196; MDFA(_v192,E2[22],_hc22,_v186,_v187,_v194,_v195,_v196); uint32_t _v197,_v198,_v199; MDFA(_v194,_v189,_v190,A2[22],_v191,_v197,_v198,_v199); E2[22]=_v197; uint32_t _fg23=E0[23]^E3[23]; FG1[23]=_fg23; uint32_t _hc23=FG0[23]^(E1[23]&_fg23); uint32_t _vS23=S1B(E1,23u); uint32_t _v200=(A2[23])^(_vS23); uint32_t _v201,_v202; HA(W13[23],_v193,_v201,_v202); uint32_t _v203,_v204,_v205; MDFA(_v201,E2[23],_hc23,_v195,_v196,_v203,_v204,_v205); uint32_t _v206,_v207,_v208; MDFA(_v203,_v198,_v199,A2[23],_v200,_v206,_v207,_v208); E2[23]=_v206; uint32_t _fg24=E0[24]^E3[24]; FG1[24]=_fg24; uint32_t _hc24=FG0[24]^(E1[24]&_fg24); uint32_t _vS24=S1B(E1,24u); uint32_t _v209=(A2[24])^(_vS24); uint32_t _v210,_v211; HA(W13[24],_v202,_v210,_v211); uint32_t _v212,_v213,_v214; MDFA(_v210,E2[24],_hc24,_v204,_v205,_v212,_v213,_v214); uint32_t _v215,_v216,_v217; MDFA(_v212,_v207,_v208,A2[24],_v209,_v215,_v216,_v217); E2[24]=_v215; uint32_t _fg25=E0[25]^E3[25]; FG1[25]=_fg25; uint32_t _hc25=FG0[25]^(E1[25]&_fg25); uint32_t _vS25=S1B(E1,25u); uint32_t _v218=(A2[25])^(_vS25); uint32_t _v219,_v220; HA(W13[25],_v211,_v219,_v220); uint32_t _v221,_v222,_v223; MDFA(_v219,E2[25],_hc25,_v213,_v214,_v221,_v222,_v223); uint32_t _v224,_v225,_v226; MDFA(_v221,_v216,_v217,A2[25],_v218,_v224,_v225,_v226); E2[25]=_v224; uint32_t _fg26=E0[26]^E3[26]; FG1[26]=_fg26; uint32_t _hc26=FG0[26]^(E1[26]&_fg26); uint32_t _vS26=S1B(E1,26u); uint32_t _v227=(A2[26])^(_vS26); uint32_t _v228,_v229; HA1(W13[26],_v220,_v228,_v229); uint32_t _v230,_v231,_v232; MDFA(_v228,E2[26],_hc26,_v222,_v223,_v230,_v231,_v232); uint32_t _v233,_v234,_v235; MDFA(_v230,_v225,_v226,A2[26],_v227,_v233,_v234,_v235); E2[26]=_v233; uint32_t _fg27=E0[27]^E3[27]; FG1[27]=_fg27; uint32_t _hc27=FG0[27]^(E1[27]&_fg27); uint32_t _vS27=S1B(E1,27u); uint32_t _v236=(A2[27])^(_vS27); uint32_t _v237,_v238; HA(W13[27],_v229,_v237,_v238); uint32_t _v239,_v240,_v241; MDFA(_v237,E2[27],_hc27,_v231,_v232,_v239,_v240,_v241); uint32_t _v242,_v243,_v244; MDFA(_v239,_v234,_v235,A2[27],_v236,_v242,_v243,_v244); E2[27]=_v242; uint32_t _fg28=E0[28]^E3[28]; FG1[28]=_fg28; uint32_t _hc28=FG0[28]^(E1[28]&_fg28); uint32_t _vS28=S1B(E1,28u); uint32_t _v245=(A2[28])^(_vS28); uint32_t _v246,_v247; HA(W13[28],_v238,_v246,_v247); uint32_t _v248,_v249,_v250; MDFA(_v246,E2[28],_hc28,_v240,_v241,_v248,_v249,_v250); uint32_t _v251,_v252,_v253; MDFA(_v248,_v243,_v244,A2[28],_v245,_v251,_v252,_v253); E2[28]=_v251; uint32_t _fg29=E0[29]^E3[29]; FG1[29]=_fg29; uint32_t _hc29=FG0[29]^(E1[29]&_fg29); uint32_t _vS29=S1B(E1,29u); uint32_t _v254=(A2[29])^(_vS29); uint32_t _v255,_v256; HA1(W13[29],_v247,_v255,_v256); uint32_t _v257,_v258,_v259; MDFA(_v255,E2[29],_hc29,_v249,_v250,_v257,_v258,_v259); uint32_t _v260,_v261,_v262; MDFA(_v257,_v252,_v253,A2[29],_v254,_v260,_v261,_v262); E2[29]=_v260; uint32_t _fg30=E0[30]^E3[30]; FG1[30]=_fg30; uint32_t _hc30=FG0[30]^(E1[30]&_fg30); uint32_t _vS30=S1B(E1,30u); uint32_t _v263=(A2[30])^(_vS30); uint32_t _v264,_v265; HA(W13[30],_v256,_v264,_v265); uint32_t _v266,_v267; MDFA_30(_v264,E2[30],_hc30,_v258,_v259,_v266,_v267); uint32_t _v268,_v269; MDFA_30(_v266,_v261,_v262,A2[30],_v263,_v268,_v269); E2[30]=_v268; uint32_t _fg31=E0[31]^E3[31]; FG1[31]=_fg31; uint32_t _hc31=FG0[31]^(E1[31]&_fg31); uint32_t _vS31=S1B(E1,31u); E2[31]=~(A2[31]^_vS31^W13[31]^_hc31^_v265^_v267^_v269); } \
  { uint32_t _ch0=((~E2[0])&E0[0]); uint32_t _s00=s0B_L(W15,0u); uint32_t _s10=s1B_L(W12,0u); uint32_t _v1=(E3[0])^(_ch0); uint32_t _v2=(W14[0])^(_s00); uint32_t _v3,_v4; HA(W7[0],_s10,_v3,_v4); uint32_t _v5,_v6,_v7; MDFA(_v3,E3[0],_v1,W14[0],_v2,_v5,_v6,_v7); T1A[0]=_v5; uint32_t _ch1=((~E2[1])&E0[1]); uint32_t _s01=s0B_L(W15,1u); uint32_t _s11=s1B_L(W12,1u); uint32_t _v8=(E3[1])^(_ch1); uint32_t _v9=(W14[1])^(_s01); uint32_t _v10=(W7[1])^(_s11); uint32_t _v11,_v12,_v13; MDFA(_v4,_v6,_v7,E3[1],_v8,_v11,_v12,_v13); uint32_t _v14,_v15,_v16; MDFA(_v11,W14[1],_v9,W7[1],_v10,_v14,_v15,_v16); T1A[1]=_v14; uint32_t _ch2=((~E2[2])&E0[2]); uint32_t _s02=s0B_L(W15,2u); uint32_t _s12=s1B_L(W12,2u); uint32_t _v17=(E3[2])^(_ch2); uint32_t _v18=(W14[2])^(_s02); uint32_t _v19,_v20; HA(W7[2],_s12,_v19,_v20); uint32_t _v21,_v22,_v23; MDFA(_v19,_v12,_v13,_v15,_v16,_v21,_v22,_v23); uint32_t _v24,_v25,_v26; MDFA(_v21,E3[2],_v17,W14[2],_v18,_v24,_v25,_v26); T1A[2]=_v24; uint32_t _ch3=((~E2[3])&E0[3]); uint32_t _s03=s0B_L(W15,3u); uint32_t _s13=s1B_L(W12,3u); uint32_t _v27=(E3[3])^(_ch3); uint32_t _v28=(W14[3])^(_s03); uint32_t _v29,_v30; FA(W7[3],_s13,_v20,_v29,_v30); uint32_t _v31,_v32,_v33; MDFA(_v29,_v22,_v23,_v25,_v26,_v31,_v32,_v33); uint32_t _v34,_v35,_v36; MDFA(_v31,E3[3],_v27,W14[3],_v28,_v34,_v35,_v36); T1A[3]=_v34; uint32_t _ch4=((~E2[4])&E0[4]); uint32_t _s04=s0B_L(W15,4u); uint32_t _s14=s1B_L(W12,4u); uint32_t _v37=(E3[4])^(_ch4); uint32_t _v38=(W14[4])^(_s04); uint32_t _v39,_v40; FA(W7[4],_s14,_v30,_v39,_v40); uint32_t _v41,_v42,_v43; MDFA(_v39,_v32,_v33,_v35,_v36,_v41,_v42,_v43); uint32_t _v44,_v45,_v46; MDFA(_v41,E3[4],_v37,W14[4],_v38,_v44,_v45,_v46); T1A[4]=_v44; uint32_t _ch5=((~E2[5])&E0[5]); uint32_t _s05=s0B_L(W15,5u); uint32_t _s15=s1B_L(W12,5u); uint32_t _v47=(E3[5])^(_ch5); uint32_t _v48=(W14[5])^(_s05); uint32_t _v49,_v50; FA(W7[5],_s15,_v40,_v49,_v50); uint32_t _v51,_v52,_v53; MDFA(_v49,_v42,_v43,_v45,_v46,_v51,_v52,_v53); uint32_t _v54,_v55,_v56; MDFA(_v51,E3[5],_v47,W14[5],_v48,_v54,_v55,_v56); T1A[5]=_v54; uint32_t _ch6=((~E2[6])&E0[6]); uint32_t _s06=s0B_L(W15,6u); uint32_t _s16=s1B_L(W12,6u); uint32_t _v57=(E3[6])^(_ch6); uint32_t _v58=(W14[6])^(_s06); uint32_t _v59,_v60; FA(W7[6],_s16,_v50,_v59,_v60); uint32_t _v61,_v62,_v63; MDFA(_v59,_v52,_v53,_v55,_v56,_v61,_v62,_v63); uint32_t _v64,_v65,_v66; MDFA(_v61,E3[6],_v57,W14[6],_v58,_v64,_v65,_v66); T1A[6]=_v64; uint32_t _ch7=((~E2[7])&E0[7]); uint32_t _s07=s0B_L(W15,7u); uint32_t _s17=s1B_L(W12,7u); uint32_t _v67=(E3[7])^(_ch7); uint32_t _v68=(W14[7])^(_s07); uint32_t _v69,_v70; FA(W7[7],_s17,_v60,_v69,_v70); uint32_t _v71,_v72,_v73; MDFA(_v69,_v62,_v63,_v65,_v66,_v71,_v72,_v73); uint32_t _v74,_v75,_v76; MDFA(_v71,E3[7],_v67,W14[7],_v68,_v74,_v75,_v76); T1A[7]=_v74; uint32_t _ch8=((~E2[8])&E0[8]); uint32_t _s08=s0B_L(W15,8u); uint32_t _s18=s1B_L(W12,8u); uint32_t _v77=(E3[8])^(_ch8); uint32_t _v78=(W14[8])^(_s08); uint32_t _v79,_v80; FA(W7[8],_s18,_v70,_v79,_v80); uint32_t _v81,_v82,_v83; MDFA(_v79,_v72,_v73,_v75,_v76,_v81,_v82,_v83); uint32_t _v84,_v85,_v86; MDFA(_v81,E3[8],_v77,W14[8],_v78,_v84,_v85,_v86); T1A[8]=_v84; uint32_t _ch9=((~E2[9])&E0[9]); uint32_t _s09=s0B_L(W15,9u); uint32_t _s19=s1B_L(W12,9u); uint32_t _v87=(E3[9])^(_ch9); uint32_t _v88=(W14[9])^(_s09); uint32_t _v89,_v90; FA(W7[9],_s19,_v80,_v89,_v90); uint32_t _v91,_v92,_v93; MDFA(_v89,_v82,_v83,_v85,_v86,_v91,_v92,_v93); uint32_t _v94,_v95,_v96; MDFA(_v91,E3[9],_v87,W14[9],_v88,_v94,_v95,_v96); T1A[9]=_v94; uint32_t _ch10=((~E2[10])&E0[10]); uint32_t _s010=s0B_L(W15,10u); uint32_t _s110=s1B_L(W12,10u); uint32_t _v97=(E3[10])^(_ch10); uint32_t _v98=(W14[10])^(_s010); uint32_t _v99,_v100; FA(W7[10],_s110,_v90,_v99,_v100); uint32_t _v101,_v102,_v103; MDFA(_v99,_v92,_v93,_v95,_v96,_v101,_v102,_v103); uint32_t _v104,_v105,_v106; MDFA(_v101,E3[10],_v97,W14[10],_v98,_v104,_v105,_v106); T1A[10]=_v104; uint32_t _ch11=((~E2[11])&E0[11]); uint32_t _s011=s0B_L(W15,11u); uint32_t _s111=s1B_L(W12,11u); uint32_t _v107=(E3[11])^(_ch11); uint32_t _v108=(W14[11])^(_s011); uint32_t _v109,_v110; FA(W7[11],_s111,_v100,_v109,_v110); uint32_t _v111,_v112,_v113; MDFA(_v109,_v102,_v103,_v105,_v106,_v111,_v112,_v113); uint32_t _v114,_v115,_v116; MDFA(_v111,E3[11],_v107,W14[11],_v108,_v114,_v115,_v116); T1A[11]=_v114; uint32_t _ch12=((~E2[12])&E0[12]); uint32_t _s012=s0B_L(W15,12u); uint32_t _s112=s1B_L(W12,12u); uint32_t _v117=(E3[12])^(_ch12); uint32_t _v118=(W14[12])^(_s012); uint32_t _v119,_v120; FA(W7[12],_s112,_v110,_v119,_v120); uint32_t _v121,_v122,_v123; MDFA(_v119,_v112,_v113,_v115,_v116,_v121,_v122,_v123); uint32_t _v124,_v125,_v126; MDFA(_v121,E3[12],_v117,W14[12],_v118,_v124,_v125,_v126); T1A[12]=_v124; uint32_t _ch13=((~E2[13])&E0[13]); uint32_t _s013=s0B_L(W15,13u); uint32_t _s113=s1B_L(W12,13u); uint32_t _v127=(E3[13])^(_ch13); uint32_t _v128=(W14[13])^(_s013); uint32_t _v129,_v130; FA(W7[13],_s113,_v120,_v129,_v130); uint32_t _v131,_v132,_v133; MDFA(_v129,_v122,_v123,_v125,_v126,_v131,_v132,_v133); uint32_t _v134,_v135,_v136; MDFA(_v131,E3[13],_v127,W14[13],_v128,_v134,_v135,_v136); T1A[13]=_v134; uint32_t _ch14=((~E2[14])&E0[14]); uint32_t _s014=s0B_L(W15,14u); uint32_t _s114=s1B_L(W12,14u); uint32_t _v137=(E3[14])^(_ch14); uint32_t _v138=(W14[14])^(_s014); uint32_t _v139,_v140; FA(W7[14],_s114,_v130,_v139,_v140); uint32_t _v141,_v142,_v143; MDFA(_v139,_v132,_v133,_v135,_v136,_v141,_v142,_v143); uint32_t _v144,_v145,_v146; MDFA(_v141,E3[14],_v137,W14[14],_v138,_v144,_v145,_v146); T1A[14]=_v144; uint32_t _ch15=((~E2[15])&E0[15]); uint32_t _s015=s0B_L(W15,15u); uint32_t _s115=s1B_L(W12,15u); uint32_t _v147=(E3[15])^(_ch15); uint32_t _v148=(W14[15])^(_s015); uint32_t _v149,_v150; FA(W7[15],_s115,_v140,_v149,_v150); uint32_t _v151,_v152,_v153; MDFA(_v149,_v142,_v143,_v145,_v146,_v151,_v152,_v153); uint32_t _v154,_v155,_v156; MDFA(_v151,E3[15],_v147,W14[15],_v148,_v154,_v155,_v156); T1A[15]=_v154; uint32_t _ch16=((~E2[16])&E0[16]); uint32_t _s016=s0B_L(W15,16u); uint32_t _s116=s1B_L(W12,16u); uint32_t _v157=(E3[16])^(_ch16); uint32_t _v158=(W14[16])^(_s016); uint32_t _v159,_v160; FA(W7[16],_s116,_v150,_v159,_v160); uint32_t _v161,_v162,_v163; MDFA(_v159,_v152,_v153,_v155,_v156,_v161,_v162,_v163); uint32_t _v164,_v165,_v166; MDFA(_v161,E3[16],_v157,W14[16],_v158,_v164,_v165,_v166); T1A[16]=_v164; uint32_t _ch17=((~E2[17])&E0[17]); uint32_t _s017=s0B_L(W15,17u); uint32_t _s117=s1B_L(W12,17u); uint32_t _v167=(E3[17])^(_ch17); uint32_t _v168=(W14[17])^(_s017); uint32_t _v169,_v170; FA(W7[17],_s117,_v160,_v169,_v170); uint32_t _v171,_v172,_v173; MDFA(_v169,_v162,_v163,_v165,_v166,_v171,_v172,_v173); uint32_t _v174,_v175,_v176; MDFA(_v171,E3[17],_v167,W14[17],_v168,_v174,_v175,_v176); T1A[17]=_v174; uint32_t _ch18=((~E2[18])&E0[18]); uint32_t _s018=s0B_L(W15,18u); uint32_t _s118=s1B_L(W12,18u); uint32_t _v177=(E3[18])^(_ch18); uint32_t _v178=(W14[18])^(_s018); uint32_t _v179,_v180; FA(W7[18],_s118,_v170,_v179,_v180); uint32_t _v181,_v182,_v183; MDFA(_v179,_v172,_v173,_v175,_v176,_v181,_v182,_v183); uint32_t _v184,_v185,_v186; MDFA(_v181,E3[18],_v177,W14[18],_v178,_v184,_v185,_v186); T1A[18]=_v184; uint32_t _ch19=((~E2[19])&E0[19]); uint32_t _s019=s0B_L(W15,19u); uint32_t _s119=s1B_L(W12,19u); uint32_t _v187=(E3[19])^(_ch19); uint32_t _v188=(W14[19])^(_s019); uint32_t _v189,_v190; FA(W7[19],_s119,_v180,_v189,_v190); uint32_t _v191,_v192,_v193; MDFA(_v189,_v182,_v183,_v185,_v186,_v191,_v192,_v193); uint32_t _v194,_v195,_v196; MDFA(_v191,E3[19],_v187,W14[19],_v188,_v194,_v195,_v196); T1A[19]=_v194; uint32_t _ch20=((~E2[20])&E0[20]); uint32_t _s020=s0B_L(W15,20u); uint32_t _s120=s1B_L(W12,20u); uint32_t _v197=(E3[20])^(_ch20); uint32_t _v198=(W14[20])^(_s020); uint32_t _v199,_v200; FA(W7[20],_s120,_v190,_v199,_v200); uint32_t _v201,_v202,_v203; MDFA(_v199,_v192,_v193,_v195,_v196,_v201,_v202,_v203); uint32_t _v204,_v205,_v206; MDFA(_v201,E3[20],_v197,W14[20],_v198,_v204,_v205,_v206); T1A[20]=_v204; uint32_t _ch21=((~E2[21])&E0[21]); uint32_t _s021=s0B_L(W15,21u); uint32_t _s121=s1B_L(W12,21u); uint32_t _v207=(E3[21])^(_ch21); uint32_t _v208=(W14[21])^(_s021); uint32_t _v209,_v210; FA(W7[21],_s121,_v200,_v209,_v210); uint32_t _v211,_v212,_v213; MDFA(_v209,_v202,_v203,_v205,_v206,_v211,_v212,_v213); uint32_t _v214,_v215,_v216; MDFA(_v211,E3[21],_v207,W14[21],_v208,_v214,_v215,_v216); T1A[21]=_v214; uint32_t _ch22=((~E2[22])&E0[22]); uint32_t _s022=s0B_L(W15,22u); uint32_t _s122=s1B_H(W12,22u); uint32_t _v217=(E3[22])^(_ch22); uint32_t _v218=(W14[22])^(_s022); uint32_t _v219,_v220; FA(W7[22],_s122,_v210,_v219,_v220); uint32_t _v221,_v222,_v223; MDFA(_v219,_v212,_v213,_v215,_v216,_v221,_v222,_v223); uint32_t _v224,_v225,_v226; MDFA(_v221,E3[22],_v217,W14[22],_v218,_v224,_v225,_v226); T1A[22]=_v224; uint32_t _ch23=((~E2[23])&E0[23]); uint32_t _s023=s0B_L(W15,23u); uint32_t _s123=s1B_H(W12,23u); uint32_t _v227=(E3[23])^(_ch23); uint32_t _v228=(W14[23])^(_s023); uint32_t _v229,_v230; FA(W7[23],_s123,_v220,_v229,_v230); uint32_t _v231,_v232,_v233; MDFA(_v229,_v222,_v223,_v225,_v226,_v231,_v232,_v233); uint32_t _v234,_v235,_v236; MDFA(_v231,E3[23],_v227,W14[23],_v228,_v234,_v235,_v236); T1A[23]=_v234; uint32_t _ch24=((~E2[24])&E0[24]); uint32_t _s024=s0B_L(W15,24u); uint32_t _s124=s1B_H(W12,24u); uint32_t _v237=(E3[24])^(_ch24); uint32_t _v238=(W14[24])^(_s024); uint32_t _v239,_v240; FA(W7[24],_s124,_v230,_v239,_v240); uint32_t _v241,_v242,_v243; MDFA(_v239,_v232,_v233,_v235,_v236,_v241,_v242,_v243); uint32_t _v244,_v245,_v246; MDFA(_v241,E3[24],_v237,W14[24],_v238,_v244,_v245,_v246); T1A[24]=_v244; uint32_t _ch25=((~E2[25])&E0[25]); uint32_t _s025=s0B_L(W15,25u); uint32_t _s125=s1B_H(W12,25u); uint32_t _v247=(E3[25])^(_ch25); uint32_t _v248=(W14[25])^(_s025); uint32_t _v249,_v250; FA(W7[25],_s125,_v240,_v249,_v250); uint32_t _v251,_v252,_v253; MDFA(_v249,_v242,_v243,_v245,_v246,_v251,_v252,_v253); uint32_t _v254,_v255,_v256; MDFA(_v251,E3[25],_v247,W14[25],_v248,_v254,_v255,_v256); T1A[25]=_v254; uint32_t _ch26=((~E2[26])&E0[26]); uint32_t _s026=s0B_L(W15,26u); uint32_t _s126=s1B_H(W12,26u); uint32_t _v257=(E3[26])^(_ch26); uint32_t _v258=(W14[26])^(_s026); uint32_t _v259,_v260; FA(W7[26],_s126,_v250,_v259,_v260); uint32_t _v261,_v262,_v263; MDFA(_v259,_v252,_v253,_v255,_v256,_v261,_v262,_v263); uint32_t _v264,_v265,_v266; MDFA(_v261,E3[26],_v257,W14[26],_v258,_v264,_v265,_v266); T1A[26]=_v264; uint32_t _ch27=((~E2[27])&E0[27]); uint32_t _s027=s0B_L(W15,27u); uint32_t _s127=s1B_H(W12,27u); uint32_t _v267=(E3[27])^(_ch27); uint32_t _v268=(W14[27])^(_s027); uint32_t _v269,_v270; FA(W7[27],_s127,_v260,_v269,_v270); uint32_t _v271,_v272,_v273; MDFA(_v269,_v262,_v263,_v265,_v266,_v271,_v272,_v273); uint32_t _v274,_v275,_v276; MDFA(_v271,E3[27],_v267,W14[27],_v268,_v274,_v275,_v276); T1A[27]=_v274; uint32_t _ch28=((~E2[28])&E0[28]); uint32_t _s028=s0B_L(W15,28u); uint32_t _s128=s1B_H(W12,28u); uint32_t _v277=(E3[28])^(_ch28); uint32_t _v278=(W14[28])^(_s028); uint32_t _v279,_v280; FA(W7[28],_s128,_v270,_v279,_v280); uint32_t _v281,_v282,_v283; MDFA(_v279,_v272,_v273,_v275,_v276,_v281,_v282,_v283); uint32_t _v284,_v285,_v286; MDFA(_v281,E3[28],_v277,W14[28],_v278,_v284,_v285,_v286); T1A[28]=_v284; uint32_t _ch29=((~E2[29])&E0[29]); uint32_t _s029=s0B_H(W15,29u); uint32_t _s129=s1B_H(W12,29u); uint32_t _v287=(E3[29])^(_ch29); uint32_t _v288=(W14[29])^(_s029); uint32_t _v289,_v290; FA(W7[29],_s129,_v280,_v289,_v290); uint32_t _v291,_v292,_v293; MDFA(_v289,_v282,_v283,_v285,_v286,_v291,_v292,_v293); uint32_t _v294,_v295,_v296; MDFA(_v291,E3[29],_v287,W14[29],_v288,_v294,_v295,_v296); T1A[29]=_v294; uint32_t _ch30=((~E2[30])&E0[30]); uint32_t _s030=s0B_H(W15,30u); uint32_t _s130=s1B_H(W12,30u); uint32_t _v297=(E3[30])^(_ch30); uint32_t _v298=(W14[30])^(_s030); uint32_t _v299,_v300; FA(W7[30],_s130,_v290,_v299,_v300); uint32_t _v301,_v302; MDFA_30(_v299,_v292,_v293,_v295,_v296,_v301,_v302); uint32_t _v303,_v304; MDFA_30(_v301,E3[30],_v297,W14[30],_v298,_v303,_v304); T1A[30]=_v303; uint32_t _ch31=((~E2[31])&E0[31]); uint32_t _s031=s0B_H(W15,31u); uint32_t _s131=s1B_H(W12,31u); T1A[31]=E3[31]^_ch31^W14[31]^_s031^W7[31]^_s131^_v300^_v302^_v304; } \
  { uint32_t _s00=s0B_L(W0,0u); uint32_t _s10=s1B_L(W13,0u); uint32_t _v1=(E0[0])^(W15[0]); uint32_t _v2=(_s00)^(W8[0]); uint32_t _v3,_v4,_v5; MDFA(_s10,E0[0],_v1,_s00,_v2,_v3,_v4,_v5); FG0[0]=_v3; uint32_t _s01=s0B_L(W0,1u); uint32_t _s11=s1B_L(W13,1u); uint32_t _v6=(E0[1])^(W15[1]); uint32_t _v7,_v8; FA(_s01,W8[1],_s11,_v7,_v8); uint32_t _v9,_v10,_v11; MDFA(_v7,_v4,_v5,E0[1],_v6,_v9,_v10,_v11); FG0[1]=_v9; uint32_t _s02=s0B_L(W0,2u); uint32_t _s12=s1B_L(W13,2u); uint32_t _v12=(E0[2])^(W15[2]); uint32_t _v13,_v14; HA(_s02,W8[2],_v13,_v14); uint32_t _v15,_v16; FA(_s12,_v8,_v13,_v15,_v16); uint32_t _v17,_v18,_v19; MDFA(_v15,_v10,_v11,E0[2],_v12,_v17,_v18,_v19); FG0[2]=_v17; uint32_t _s03=s0B_L(W0,3u); uint32_t _s13=s1B_L(W13,3u); uint32_t _v20=(E0[3])^(W15[3]); uint32_t _v21=(_s03)^(W8[3]); uint32_t _v22=(_s13)^(_v14); uint32_t _v23,_v24,_v25; MDFA(_v16,_v18,_v19,E0[3],_v20,_v23,_v24,_v25); uint32_t _v26,_v27,_v28; MDFA(_v23,_s03,_v21,_s13,_v22,_v26,_v27,_v28); FG0[3]=_v26; uint32_t _s04=s0B_L(W0,4u); uint32_t _s14=s1B_L(W13,4u); uint32_t _v29=(E0[4])^(W15[4]); uint32_t _v30=(_s04)^(W8[4]); uint32_t _v31,_v32,_v33; MDFA(_s14,_v24,_v25,_v27,_v28,_v31,_v32,_v33); uint32_t _v34,_v35,_v36; MDFA(_v31,E0[4],_v29,_s04,_v30,_v34,_v35,_v36); FG0[4]=_v34; uint32_t _s05=s0B_L(W0,5u); uint32_t _s15=s1B_L(W13,5u); uint32_t _v37=(E0[5])^(W15[5]); uint32_t _v38=(_s05)^(W8[5]); uint32_t _v39,_v40,_v41; MDFA(_s15,_v32,_v33,_v35,_v36,_v39,_v40,_v41); uint32_t _v42,_v43,_v44; MDFA(_v39,E0[5],_v37,_s05,_v38,_v42,_v43,_v44); FG0[5]=_v42; uint32_t _s06=s0B_L(W0,6u); uint32_t _s16=s1B_L(W13,6u); uint32_t _v45=(E0[6])^(W15[6]); uint32_t _v46=(_s06)^(W8[6]); uint32_t _v47,_v48,_v49; MDFA(_s16,_v40,_v41,_v43,_v44,_v47,_v48,_v49); uint32_t _v50,_v51,_v52; MDFA(_v47,E0[6],_v45,_s06,_v46,_v50,_v51,_v52); FG0[6]=_v50; uint32_t _s07=s0B_L(W0,7u); uint32_t _s17=s1B_L(W13,7u); uint32_t _v53=(E0[7])^(W15[7]); uint32_t _v54=(_s07)^(W8[7]); uint32_t _v55,_v56,_v57; MDFA(_s17,_v48,_v49,_v51,_v52,_v55,_v56,_v57); uint32_t _v58,_v59,_v60; MDFA(_v55,E0[7],_v53,_s07,_v54,_v58,_v59,_v60); FG0[7]=_v58; uint32_t _s08=s0B_L(W0,8u); uint32_t _s18=s1B_L(W13,8u); uint32_t _v61=(E0[8])^(W15[8]); uint32_t _v62=(_s08)^(W8[8]); uint32_t _v63,_v64,_v65; MDFA(_s18,_v56,_v57,_v59,_v60,_v63,_v64,_v65); uint32_t _v66,_v67,_v68; MDFA(_v63,E0[8],_v61,_s08,_v62,_v66,_v67,_v68); FG0[8]=_v66; uint32_t _s09=s0B_L(W0,9u); uint32_t _s19=s1B_L(W13,9u); uint32_t _v69=(E0[9])^(W15[9]); uint32_t _v70=(_s09)^(W8[9]); uint32_t _v71,_v72,_v73; MDFA(_s19,_v64,_v65,_v67,_v68,_v71,_v72,_v73); uint32_t _v74,_v75,_v76; MDFA(_v71,E0[9],_v69,_s09,_v70,_v74,_v75,_v76); FG0[9]=_v74; uint32_t _s010=s0B_L(W0,10u); uint32_t _s110=s1B_L(W13,10u); uint32_t _v77=(E0[10])^(W15[10]); uint32_t _v78=(_s010)^(W8[10]); uint32_t _v79,_v80,_v81; MDFA(_s110,_v72,_v73,_v75,_v76,_v79,_v80,_v81); uint32_t _v82,_v83,_v84; MDFA(_v79,E0[10],_v77,_s010,_v78,_v82,_v83,_v84); FG0[10]=_v82; uint32_t _s011=s0B_L(W0,11u); uint32_t _s111=s1B_L(W13,11u); uint32_t _v85=(E0[11])^(W15[11]); uint32_t _v86=(_s011)^(W8[11]); uint32_t _v87,_v88,_v89; MDFA(_s111,_v80,_v81,_v83,_v84,_v87,_v88,_v89); uint32_t _v90,_v91,_v92; MDFA(_v87,E0[11],_v85,_s011,_v86,_v90,_v91,_v92); FG0[11]=_v90; uint32_t _s012=s0B_L(W0,12u); uint32_t _s112=s1B_L(W13,12u); uint32_t _v93=(E0[12])^(W15[12]); uint32_t _v94=(_s012)^(W8[12]); uint32_t _v95,_v96,_v97; MDFA(_s112,_v88,_v89,_v91,_v92,_v95,_v96,_v97); uint32_t _v98,_v99,_v100; MDFA(_v95,E0[12],_v93,_s012,_v94,_v98,_v99,_v100); FG0[12]=_v98; uint32_t _s013=s0B_L(W0,13u); uint32_t _s113=s1B_L(W13,13u); uint32_t _v101=(E0[13])^(W15[13]); uint32_t _v102=(_s013)^(W8[13]); uint32_t _v103,_v104,_v105; MDFA(_s113,_v96,_v97,_v99,_v100,_v103,_v104,_v105); uint32_t _v106,_v107,_v108; MDFA(_v103,E0[13],_v101,_s013,_v102,_v106,_v107,_v108); FG0[13]=_v106; uint32_t _s014=s0B_L(W0,14u); uint32_t _s114=s1B_L(W13,14u); uint32_t _v109=(E0[14])^(W15[14]); uint32_t _v110=(_s014)^(W8[14]); uint32_t _v111,_v112,_v113; MDFA(_s114,_v104,_v105,_v107,_v108,_v111,_v112,_v113); uint32_t _v114,_v115,_v116; MDFA(_v111,E0[14],_v109,_s014,_v110,_v114,_v115,_v116); FG0[14]=_v114; uint32_t _s015=s0B_L(W0,15u); uint32_t _s115=s1B_L(W13,15u); uint32_t _v117=(E0[15])^(W15[15]); uint32_t _v118=(_s015)^(W8[15]); uint32_t _v119,_v120,_v121; MDFA(_s115,_v112,_v113,_v115,_v116,_v119,_v120,_v121); uint32_t _v122,_v123,_v124; MDFA(_v119,E0[15],_v117,_s015,_v118,_v122,_v123,_v124); FG0[15]=_v122; uint32_t _s016=s0B_L(W0,16u); uint32_t _s116=s1B_L(W13,16u); uint32_t _v125=(E0[16])^(W15[16]); uint32_t _v126=(_s016)^(W8[16]); uint32_t _v127,_v128,_v129; MDFA(_s116,_v120,_v121,_v123,_v124,_v127,_v128,_v129); uint32_t _v130,_v131,_v132; MDFA(_v127,E0[16],_v125,_s016,_v126,_v130,_v131,_v132); FG0[16]=_v130; uint32_t _s017=s0B_L(W0,17u); uint32_t _s117=s1B_L(W13,17u); uint32_t _v133=(E0[17])^(W15[17]); uint32_t _v134=(_s017)^(W8[17]); uint32_t _v135,_v136,_v137; MDFA(_s117,_v128,_v129,_v131,_v132,_v135,_v136,_v137); uint32_t _v138,_v139,_v140; MDFA(_v135,E0[17],_v133,_s017,_v134,_v138,_v139,_v140); FG0[17]=_v138; uint32_t _s018=s0B_L(W0,18u); uint32_t _s118=s1B_L(W13,18u); uint32_t _v141=(E0[18])^(W15[18]); uint32_t _v142=(_s018)^(W8[18]); uint32_t _v143,_v144,_v145; MDFA(_s118,_v136,_v137,_v139,_v140,_v143,_v144,_v145); uint32_t _v146,_v147,_v148; MDFA(_v143,E0[18],_v141,_s018,_v142,_v146,_v147,_v148); FG0[18]=_v146; uint32_t _s019=s0B_L(W0,19u); uint32_t _s119=s1B_L(W13,19u); uint32_t _v149=(E0[19])^(W15[19]); uint32_t _v150=(_s019)^(W8[19]); uint32_t _v151,_v152,_v153; MDFA(_s119,_v144,_v145,_v147,_v148,_v151,_v152,_v153); uint32_t _v154,_v155,_v156; MDFA(_v151,E0[19],_v149,_s019,_v150,_v154,_v155,_v156); FG0[19]=_v154; uint32_t _s020=s0B_L(W0,20u); uint32_t _s120=s1B_L(W13,20u); uint32_t _v157=(E0[20])^(W15[20]); uint32_t _v158=(_s020)^(W8[20]); uint32_t _v159,_v160,_v161; MDFA(_s120,_v152,_v153,_v155,_v156,_v159,_v160,_v161); uint32_t _v162,_v163,_v164; MDFA(_v159,E0[20],_v157,_s020,_v158,_v162,_v163,_v164); FG0[20]=_v162; uint32_t _s021=s0B_L(W0,21u); uint32_t _s121=s1B_L(W13,21u); uint32_t _v165=(E0[21])^(W15[21]); uint32_t _v166=(_s021)^(W8[21]); uint32_t _v167,_v168,_v169; MDFA(_s121,_v160,_v161,_v163,_v164,_v167,_v168,_v169); uint32_t _v170,_v171,_v172; MDFA(_v167,E0[21],_v165,_s021,_v166,_v170,_v171,_v172); FG0[21]=_v170; uint32_t _s022=s0B_L(W0,22u); uint32_t _s122=s1B_H(W13,22u); uint32_t _v173=(E0[22])^(W15[22]); uint32_t _v174=(_s022)^(W8[22]); uint32_t _v175,_v176,_v177; MDFA(_s122,_v168,_v169,_v171,_v172,_v175,_v176,_v177); uint32_t _v178,_v179,_v180; MDFA(_v175,E0[22],_v173,_s022,_v174,_v178,_v179,_v180); FG0[22]=_v178; uint32_t _s023=s0B_L(W0,23u); uint32_t _s123=s1B_H(W13,23u); uint32_t _v181=(E0[23])^(W15[23]); uint32_t _v182=(_s023)^(W8[23]); uint32_t _v183,_v184,_v185; MDFA(_s123,_v176,_v177,_v179,_v180,_v183,_v184,_v185); uint32_t _v186,_v187,_v188; MDFA(_v183,E0[23],_v181,_s023,_v182,_v186,_v187,_v188); FG0[23]=_v186; uint32_t _s024=s0B_L(W0,24u); uint32_t _s124=s1B_H(W13,24u); uint32_t _v189=(E0[24])^(W15[24]); uint32_t _v190=(_s024)^(W8[24]); uint32_t _v191,_v192,_v193; MDFA(_s124,_v184,_v185,_v187,_v188,_v191,_v192,_v193); uint32_t _v194,_v195,_v196; MDFA(_v191,E0[24],_v189,_s024,_v190,_v194,_v195,_v196); FG0[24]=_v194; uint32_t _s025=s0B_L(W0,25u); uint32_t _s125=s1B_H(W13,25u); uint32_t _v197=(E0[25])^(W15[25]); uint32_t _v198=(_s025)^(W8[25]); uint32_t _v199,_v200,_v201; MDFA(_s125,_v192,_v193,_v195,_v196,_v199,_v200,_v201); uint32_t _v202,_v203,_v204; MDFA(_v199,E0[25],_v197,_s025,_v198,_v202,_v203,_v204); FG0[25]=_v202; uint32_t _s026=s0B_L(W0,26u); uint32_t _s126=s1B_H(W13,26u); uint32_t _v205=(E0[26])^(W15[26]); uint32_t _v206=(_s026)^(W8[26]); uint32_t _v207,_v208,_v209; MDFA(_s126,_v200,_v201,_v203,_v204,_v207,_v208,_v209); uint32_t _v210,_v211,_v212; MDFA(_v207,E0[26],_v205,_s026,_v206,_v210,_v211,_v212); FG0[26]=_v210; uint32_t _s027=s0B_L(W0,27u); uint32_t _s127=s1B_H(W13,27u); uint32_t _v213=(E0[27])^(W15[27]); uint32_t _v214=(_s027)^(W8[27]); uint32_t _v215,_v216,_v217; MDFA(_s127,_v208,_v209,_v211,_v212,_v215,_v216,_v217); uint32_t _v218,_v219,_v220; MDFA(_v215,E0[27],_v213,_s027,_v214,_v218,_v219,_v220); FG0[27]=_v218; uint32_t _s028=s0B_L(W0,28u); uint32_t _s128=s1B_H(W13,28u); uint32_t _v221=(E0[28])^(W15[28]); uint32_t _v222=(_s028)^(W8[28]); uint32_t _v223,_v224,_v225; MDFA(_s128,_v216,_v217,_v219,_v220,_v223,_v224,_v225); uint32_t _v226,_v227,_v228; MDFA(_v223,E0[28],_v221,_s028,_v222,_v226,_v227,_v228); FG0[28]=_v226; uint32_t _s029=s0B_H(W0,29u); uint32_t _s129=s1B_H(W13,29u); uint32_t _v229=(E0[29])^(W15[29]); uint32_t _v230=(_s029)^(W8[29]); uint32_t _v231,_v232,_v233; MDFA(_s129,_v224,_v225,_v227,_v228,_v231,_v232,_v233); uint32_t _v234,_v235,_v236; MDFA(_v231,E0[29],_v229,_s029,_v230,_v234,_v235,_v236); FG0[29]=_v234; uint32_t _s030=s0B_H(W0,30u); uint32_t _s130=s1B_H(W13,30u); uint32_t _v237=(E0[30])^(W15[30]); uint32_t _v238=(_s030)^(W8[30]); uint32_t _v239,_v240; MDFA_30(_s130,_v232,_v233,_v235,_v236,_v239,_v240); uint32_t _v241,_v242; MDFA_30(_v239,E0[30],_v237,_s030,_v238,_v241,_v242); FG0[30]=_v241; uint32_t _s031=s0B_H(W0,31u); uint32_t _s131=s1B_H(W13,31u); FG0[31]=E0[31]^W15[31]^_s031^W8[31]^_s131^_v240^_v242; } \
  g_s[0]=A3[0]; g_s[1]=A3[1]; g_s[2]=A3[2]; g_s[3]=A3[3]; g_s[4]=A3[4]; g_s[5]=A3[5]; g_s[6]=A3[6]; g_s[7]=A3[7]; g_s[8]=A3[8]; g_s[9]=A3[9]; g_s[10]=A3[10]; g_s[11]=A3[11]; g_s[12]=A3[12]; g_s[13]=A3[13]; g_s[14]=A3[14]; g_s[15]=A3[15]; g_s[16]=A3[16]; g_s[17]=A3[17]; g_s[18]=A3[18]; g_s[19]=A3[19]; g_s[20]=A3[20]; g_s[21]=A3[21]; g_s[22]=A3[22]; g_s[23]=A3[23]; g_s[24]=A3[24]; g_s[25]=A3[25]; g_s[26]=A3[26]; g_s[27]=A3[27]; g_s[28]=A3[28]; g_s[29]=A3[29]; g_s[30]=A3[30]; g_s[31]=A3[31]; \
  g_s[32]=A2[0]; g_s[33]=A2[1]; g_s[34]=A2[2]; g_s[35]=A2[3]; g_s[36]=A2[4]; g_s[37]=A2[5]; g_s[38]=A2[6]; g_s[39]=A2[7]; g_s[40]=A2[8]; g_s[41]=A2[9]; g_s[42]=A2[10]; g_s[43]=A2[11]; g_s[44]=A2[12]; g_s[45]=A2[13]; g_s[46]=A2[14]; g_s[47]=A2[15]; g_s[48]=A2[16]; g_s[49]=A2[17]; g_s[50]=A2[18]; g_s[51]=A2[19]; g_s[52]=A2[20]; g_s[53]=A2[21]; g_s[54]=A2[22]; g_s[55]=A2[23]; g_s[56]=A2[24]; g_s[57]=A2[25]; g_s[58]=A2[26]; g_s[59]=A2[27]; g_s[60]=A2[28]; g_s[61]=A2[29]; g_s[62]=A2[30]; g_s[63]=A2[31]; \
  g_s[64]=A1[0]; g_s[65]=A1[1]; g_s[66]=A1[2]; g_s[67]=A1[3]; g_s[68]=A1[4]; g_s[69]=A1[5]; g_s[70]=A1[6]; g_s[71]=A1[7]; g_s[72]=A1[8]; g_s[73]=A1[9]; g_s[74]=A1[10]; g_s[75]=A1[11]; g_s[76]=A1[12]; g_s[77]=A1[13]; g_s[78]=A1[14]; g_s[79]=A1[15]; g_s[80]=A1[16]; g_s[81]=A1[17]; g_s[82]=A1[18]; g_s[83]=A1[19]; g_s[84]=A1[20]; g_s[85]=A1[21]; g_s[86]=A1[22]; g_s[87]=A1[23]; g_s[88]=A1[24]; g_s[89]=A1[25]; g_s[90]=A1[26]; g_s[91]=A1[27]; g_s[92]=A1[28]; g_s[93]=A1[29]; g_s[94]=A1[30]; g_s[95]=A1[31]; \
  g_s[96]=T1M5[0]; g_s[97]=T1M5[1]; g_s[98]=T1M5[2]; g_s[99]=T1M5[3]; g_s[100]=T1M5[4]; g_s[101]=T1M5[5]; g_s[102]=T1M5[6]; g_s[103]=T1M5[7]; g_s[104]=T1M5[8]; g_s[105]=T1M5[9]; g_s[106]=T1M5[10]; g_s[107]=T1M5[11]; g_s[108]=T1M5[12]; g_s[109]=T1M5[13]; g_s[110]=T1M5[14]; g_s[111]=T1M5[15]; g_s[112]=T1M5[16]; g_s[113]=T1M5[17]; g_s[114]=T1M5[18]; g_s[115]=T1M5[19]; g_s[116]=T1M5[20]; g_s[117]=T1M5[21]; g_s[118]=T1M5[22]; g_s[119]=T1M5[23]; g_s[120]=T1M5[24]; g_s[121]=T1M5[25]; g_s[122]=T1M5[26]; g_s[123]=T1M5[27]; g_s[124]=T1M5[28]; g_s[125]=T1M5[29]; g_s[126]=T1M5[30]; g_s[127]=T1M5[31]; \
  g_s[128]=E1[0]; g_s[129]=E1[1]; g_s[130]=E1[2]; g_s[131]=E1[3]; g_s[132]=E1[4]; g_s[133]=E1[5]; g_s[134]=E1[6]; g_s[135]=E1[7]; g_s[136]=E1[8]; g_s[137]=E1[9]; g_s[138]=E1[10]; g_s[139]=E1[11]; g_s[140]=E1[12]; g_s[141]=E1[13]; g_s[142]=E1[14]; g_s[143]=E1[15]; g_s[144]=E1[16]; g_s[145]=E1[17]; g_s[146]=E1[18]; g_s[147]=E1[19]; g_s[148]=E1[20]; g_s[149]=E1[21]; g_s[150]=E1[22]; g_s[151]=E1[23]; g_s[152]=E1[24]; g_s[153]=E1[25]; g_s[154]=E1[26]; g_s[155]=E1[27]; g_s[156]=E1[28]; g_s[157]=E1[29]; g_s[158]=E1[30]; g_s[159]=E1[31]; \
  g_s[160]=E2[0]; g_s[161]=E2[1]; g_s[162]=E2[2]; g_s[163]=E2[3]; g_s[164]=E2[4]; g_s[165]=E2[5]; g_s[166]=E2[6]; g_s[167]=E2[7]; g_s[168]=E2[8]; g_s[169]=E2[9]; g_s[170]=E2[10]; g_s[171]=E2[11]; g_s[172]=E2[12]; g_s[173]=E2[13]; g_s[174]=E2[14]; g_s[175]=E2[15]; g_s[176]=E2[16]; g_s[177]=E2[17]; g_s[178]=E2[18]; g_s[179]=E2[19]; g_s[180]=E2[20]; g_s[181]=E2[21]; g_s[182]=E2[22]; g_s[183]=E2[23]; g_s[184]=E2[24]; g_s[185]=E2[25]; g_s[186]=E2[26]; g_s[187]=E2[27]; g_s[188]=E2[28]; g_s[189]=E2[29]; g_s[190]=E2[30]; g_s[191]=E2[31]; \
  g_s[192]=T1A[0]; g_s[193]=T1A[1]; g_s[194]=T1A[2]; g_s[195]=T1A[3]; g_s[196]=T1A[4]; g_s[197]=T1A[5]; g_s[198]=T1A[6]; g_s[199]=T1A[7]; g_s[200]=T1A[8]; g_s[201]=T1A[9]; g_s[202]=T1A[10]; g_s[203]=T1A[11]; g_s[204]=T1A[12]; g_s[205]=T1A[13]; g_s[206]=T1A[14]; g_s[207]=T1A[15]; g_s[208]=T1A[16]; g_s[209]=T1A[17]; g_s[210]=T1A[18]; g_s[211]=T1A[19]; g_s[212]=T1A[20]; g_s[213]=T1A[21]; g_s[214]=T1A[22]; g_s[215]=T1A[23]; g_s[216]=T1A[24]; g_s[217]=T1A[25]; g_s[218]=T1A[26]; g_s[219]=T1A[27]; g_s[220]=T1A[28]; g_s[221]=T1A[29]; g_s[222]=T1A[30]; g_s[223]=T1A[31]; \
  g_s[224]=FG0[0]; g_s[225]=FG0[1]; g_s[226]=FG0[2]; g_s[227]=FG0[3]; g_s[228]=FG0[4]; g_s[229]=FG0[5]; g_s[230]=FG0[6]; g_s[231]=FG0[7]; g_s[232]=FG0[8]; g_s[233]=FG0[9]; g_s[234]=FG0[10]; g_s[235]=FG0[11]; g_s[236]=FG0[12]; g_s[237]=FG0[13]; g_s[238]=FG0[14]; g_s[239]=FG0[15]; g_s[240]=FG0[16]; g_s[241]=FG0[17]; g_s[242]=FG0[18]; g_s[243]=FG0[19]; g_s[244]=FG0[20]; g_s[245]=FG0[21]; g_s[246]=FG0[22]; g_s[247]=FG0[23]; g_s[248]=FG0[24]; g_s[249]=FG0[25]; g_s[250]=FG0[26]; g_s[251]=FG0[27]; g_s[252]=FG0[28]; g_s[253]=FG0[29]; g_s[254]=FG0[30]; g_s[255]=FG0[31]; \
} while(0)

#define ROR32(x,n,m) (((x)>>(n))|((x)<<(m)))
#define S0_32(x) (ROR32((x),2u,30u)^ROR32((x),13u,19u)^ROR32((x),22u,10u))
#define S1_32(x) (ROR32((x),6u,26u)^ROR32((x),11u,21u)^ROR32((x),25u,7u))
#define s0_32(x) (ROR32((x),7u,25u)^ROR32((x),18u,14u)^((x)>>3))
#define s1_32(x) (ROR32((x),17u,15u)^ROR32((x),19u,13u)^((x)>>10))
#define CH_32(e,f,g) ((g)^((e)&((f)^(g))))
#define MAJ_32(a,b,c) ((b)^(((a)^(b))&((b)^(c))))
#define RD_W32(a,b,c,d,e,f,g,h,w,k) do { \
  uint32_t _t1=(h)+S1_32(e)+CH_32(e,f,g)+(k)+(w); \
  uint32_t _t2=S0_32(a)+MAJ_32(a,b,c); \
  (h)=(g);(g)=(f);(f)=(e);(e)=(d)+_t1;(d)=(c);(c)=(b);(b)=(a);(a)=_t1+_t2; } while(0)
#define F_Y5_W32(in,out) do { \
  uint32_t w0=0u,w1=0u,w2=0u,w3=0u,w4=0u,w5=0u,w6=0u,w7=0u; \
  uint32_t w8=(in)[0],w9=(in)[1],w10=(in)[2],w11=(in)[3],w12=(in)[4],w13=(in)[5],w14=(in)[6],w15=(in)[7]; \
  uint32_t a=w8,b=0x00000000u,c=0x00000000u,d=0x00000000u,e=w8,f=0xAAF3823Du,g=0xAAF3823Du,h=0x428922C2u; \
  RD_W32(a,b,c,d,e,f,g,h,w9,0x12835B01u); \
  RD_W32(a,b,c,d,e,f,g,h,w10,0x243185BEu); \
  RD_W32(a,b,c,d,e,f,g,h,w11,0x550C7DC3u); \
  RD_W32(a,b,c,d,e,f,g,h,w12,0x72BE5D74u); \
  RD_W32(a,b,c,d,e,f,g,h,w13,0x80DEB1FEu); \
  RD_W32(a,b,c,d,e,f,g,h,w14,0x9BDC06A7u); \
  RD_W32(a,b,c,d,e,f,g,h,w15,0xC19BF174u); \
  w0=0x4A478A80u+w9+s1_32(w14); RD_W32(a,b,c,d,e,f,g,h,w0,0xE49B69C1u); \
  w1=0xE210DA83u+w10+s1_32(w15); RD_W32(a,b,c,d,e,f,g,h,w1,0xEFBE4786u); \
  w2=0x3808526Eu+w11+s1_32(w0); RD_W32(a,b,c,d,e,f,g,h,w2,0x0FC19DC6u); \
  w3=0xA3009782u+w12+s1_32(w1); RD_W32(a,b,c,d,e,f,g,h,w3,0x240CA1CCu); \
  w4=0x6B89BC65u+w13+s1_32(w2); RD_W32(a,b,c,d,e,f,g,h,w4,0x2DE92C6Fu); \
  w5=0x4C540C06u+w14+s1_32(w3); RD_W32(a,b,c,d,e,f,g,h,w5,0x4A7484AAu); \
  w6=0x37831F5Cu+w15+s1_32(w4); RD_W32(a,b,c,d,e,f,g,h,w6,0x5CB0A9DCu); \
  w7=0xC24C6ECFu+s0_32(w8)+w0+s1_32(w5); RD_W32(a,b,c,d,e,f,g,h,w7,0x76F988DAu); \
  w8=w8+s0_32(w9)+w1+s1_32(w6); RD_W32(a,b,c,d,e,f,g,h,w8,0x983E5152u); \
  w9=w9+s0_32(w10)+w2+s1_32(w7); RD_W32(a,b,c,d,e,f,g,h,w9,0xA831C66Du); \
  w10=w10+s0_32(w11)+w3+s1_32(w8); RD_W32(a,b,c,d,e,f,g,h,w10,0xB00327C8u); \
  w11=w11+s0_32(w12)+w4+s1_32(w9); RD_W32(a,b,c,d,e,f,g,h,w11,0xBF597FC7u); \
  w12=w12+s0_32(w13)+w5+s1_32(w10); RD_W32(a,b,c,d,e,f,g,h,w12,0xC6E00BF3u); \
  w13=w13+s0_32(w14)+w6+s1_32(w11); RD_W32(a,b,c,d,e,f,g,h,w13,0xD5A79147u); \
  w14=w14+s0_32(w15)+w7+s1_32(w12); RD_W32(a,b,c,d,e,f,g,h,w14,0x06CA6351u); \
  w15=w15+s0_32(w0)+w8+s1_32(w13); RD_W32(a,b,c,d,e,f,g,h,w15,0x14292967u); \
  w0=w0+s0_32(w1)+w9+s1_32(w14); RD_W32(a,b,c,d,e,f,g,h,w0,0x27B70A85u); \
  w1=w1+s0_32(w2)+w10+s1_32(w15); RD_W32(a,b,c,d,e,f,g,h,w1,0x2E1B2138u); \
  w2=w2+s0_32(w3)+w11+s1_32(w0); RD_W32(a,b,c,d,e,f,g,h,w2,0x4D2C6DFCu); \
  w3=w3+s0_32(w4)+w12+s1_32(w1); RD_W32(a,b,c,d,e,f,g,h,w3,0x53380D13u); \
  w4=w4+s0_32(w5)+w13+s1_32(w2); RD_W32(a,b,c,d,e,f,g,h,w4,0x650A7354u); \
  w5=w5+s0_32(w6)+w14+s1_32(w3); RD_W32(a,b,c,d,e,f,g,h,w5,0x766A0ABBu); \
  w6=w6+s0_32(w7)+w15+s1_32(w4); RD_W32(a,b,c,d,e,f,g,h,w6,0x81C2C92Eu); \
  w7=w7+s0_32(w8)+w0+s1_32(w5); RD_W32(a,b,c,d,e,f,g,h,w7,0x92722C85u); \
  w8=w8+s0_32(w9)+w1+s1_32(w6); RD_W32(a,b,c,d,e,f,g,h,w8,0xA2BFE8A1u); \
  w9=w9+s0_32(w10)+w2+s1_32(w7); RD_W32(a,b,c,d,e,f,g,h,w9,0xA81A664Bu); \
  w10=w10+s0_32(w11)+w3+s1_32(w8); RD_W32(a,b,c,d,e,f,g,h,w10,0xC24B8B70u); \
  w11=w11+s0_32(w12)+w4+s1_32(w9); RD_W32(a,b,c,d,e,f,g,h,w11,0xC76C51A3u); \
  w12=w12+s0_32(w13)+w5+s1_32(w10); RD_W32(a,b,c,d,e,f,g,h,w12,0xD192E819u); \
  w13=w13+s0_32(w14)+w6+s1_32(w11); RD_W32(a,b,c,d,e,f,g,h,w13,0xD6990624u); \
  w14=w14+s0_32(w15)+w7+s1_32(w12); RD_W32(a,b,c,d,e,f,g,h,w14,0xF40E3585u); \
  w15=w15+s0_32(w0)+w8+s1_32(w13); RD_W32(a,b,c,d,e,f,g,h,w15,0x106AA070u); \
  w0=w0+s0_32(w1)+w9+s1_32(w14); RD_W32(a,b,c,d,e,f,g,h,w0,0x19A4C116u); \
  w1=w1+s0_32(w2)+w10+s1_32(w15); RD_W32(a,b,c,d,e,f,g,h,w1,0x1E376C08u); \
  w2=w2+s0_32(w3)+w11+s1_32(w0); RD_W32(a,b,c,d,e,f,g,h,w2,0x2748774Cu); \
  w3=w3+s0_32(w4)+w12+s1_32(w1); RD_W32(a,b,c,d,e,f,g,h,w3,0x34B0BCB5u); \
  w4=w4+s0_32(w5)+w13+s1_32(w2); RD_W32(a,b,c,d,e,f,g,h,w4,0x391C0CB3u); \
  w5=w5+s0_32(w6)+w14+s1_32(w3); RD_W32(a,b,c,d,e,f,g,h,w5,0x4ED8AA4Au); \
  w6=w6+s0_32(w7)+w15+s1_32(w4); RD_W32(a,b,c,d,e,f,g,h,w6,0x5B9CCA4Fu); \
  w7=w7+s0_32(w8)+w0+s1_32(w5); RD_W32(a,b,c,d,e,f,g,h,w7,0x682E6FF3u); \
  w8=w8+s0_32(w9)+w1+s1_32(w6); RD_W32(a,b,c,d,e,f,g,h,w8,0x748F82EEu); \
  w9=w9+s0_32(w10)+w2+s1_32(w7); RD_W32(a,b,c,d,e,f,g,h,w9,0x78A5636Fu); \
  w10=w10+s0_32(w11)+w3+s1_32(w8); \
  uint32_t _t1_m6=h+S1_32(e)+CH_32(e,f,g)+0x84C87814u+w10; \
  uint32_t _am5p=_t1_m6+(((a)^(b))&(c)); \
  h=g;g=f;f=e;e=d+_t1_m6;d=c;c=b;b=a;a=_am5p; \
  w11=w11+s0_32(w12)+w4+s1_32(w9); \
  uint32_t _t1_m5=h+S1_32(e)+CH_32(e,f,g)+0x8CC70208u+w11; \
  uint32_t _e_m4=d+_t1_m5, _e_m5=e, _e_m6=f, _e_m7=g; \
  w12=w12+s0_32(w13)+w5+s1_32(w10); \
  uint32_t _e_m3=c+_e_m7+S1_32(_e_m4)+CH_32(_e_m4,_e_m5,_e_m6)+0x90BEFFFAu+w12; \
  w13=w13+s0_32(w14)+w6+s1_32(w11); \
  uint32_t _e_m2=b+_e_m6+S1_32(_e_m3)+CH_32(_e_m3,_e_m4,_e_m5)+0xA4506CEBu+w13; \
  uint32_t _w_m2=w14+s0_32(w15)+w7+s1_32(w12); \
  uint32_t _z2=_e_m5+((~_e_m2)&_e_m4)+_w_m2; \
  uint32_t _w_m1=w15+s0_32(w0)+w8+s1_32(w13); \
  uint32_t _z1=_e_m4+_w_m1; \
  (out)[0]=a;(out)[1]=b;(out)[2]=c;(out)[3]=_t1_m5;(out)[4]=_e_m3;(out)[5]=_e_m2;(out)[6]=_z2;(out)[7]=_z1; \
} while(0)

#define IS_DP_W32(y) (((y)[0]|(y)[1]|(y)[2]|((y)[3]&0xFFFFu))==0u && (((y)[3]>>16)&0x7Fu)<DP_T)
#define U128_INC(lo,hi) do { uint64_t _n=(lo)+1ULL; (hi)+=(uint64_t)(_n==0ULL); (lo)=_n; } while(0)
#define U128_GE(alo,ahi,blo,bhi) (((ahi)>(bhi)) || (((ahi)==(bhi)) && ((alo)>=(blo))))
#define U128_SUB(alo,ahi,blo,bhi,rlo,rhi) do { uint64_t _b=(uint64_t)((alo)<(blo)); (rlo)=(alo)-(blo); (rhi)=(ahi)-(bhi)-_b; } while(0)
#define EQ256(a,b) ((((a)[0]^(b)[0])|((a)[1]^(b)[1])|((a)[2]^(b)[2])|((a)[3]^(b)[3])|((a)[4]^(b)[4])|((a)[5]^(b)[5])|((a)[6]^(b)[6])|((a)[7]^(b)[7]))==0u)
#define START_STATE_W32(s0,tid,dst) do { \
  (dst)[0]=(s0)[0]^(tid); (dst)[1]=(s0)[1]; (dst)[2]=(s0)[2]; (dst)[3]=(s0)[3]; \
  (dst)[4]=(s0)[4]; (dst)[5]=(s0)[5]; (dst)[6]=(s0)[6]; (dst)[7]=(s0)[7]; } while(0)

#define WRITE_LANE(lbit_v, x_arr) do { \
  uint32_t _lb = (lbit_v), _nb = ~_lb; \
  for (uint32_t _w = 0u; _w < 8u; _w++) { \
    uint32_t _val = (x_arr)[_w]; \
    uint32_t _base = _w << 5; \
    for (uint32_t _b = 0u; _b < 32u; _b++) { \
      uint32_t _set = (_val & 1u) ? _lb : 0u; \
      g_s[_base + _b] = (g_s[_base + _b] & _nb) | _set; \
      _val >>= 1; \
    } \
  } \
} while (0)

#define SIFT_DOWN_DP(root_init, end_lim) do { \
  uint32_t _rt = (root_init), _en = (end_lim); \
  for (;;) { \
    uint32_t _ch = (_rt << 1) + 1u; \
    if (_ch >= _en) break; \
    uint32_t _sw = _rt; \
    uint64_t _vr = g_dp[_rt]; \
    uint64_t _vs = _vr; \
    uint64_t _vl = g_dp[_ch]; \
    if (_vs < _vl) { _sw = _ch; _vs = _vl; } \
    uint32_t _rc = _ch + 1u; \
    if (_rc < _en) { \
      uint64_t _vr2 = g_dp[_rc]; \
      if (_vs < _vr2) { _sw = _rc; _vs = _vr2; } \
    } \
    if (_sw == _rt) break; \
    g_dp[_rt] = _vs; \
    g_dp[_sw] = _vr; \
    _rt = _sw; \
  } \
} while (0)

int sha256_r64_find_collision(void) {
  uint64_t seed64[4];
  independent_uniform_random256(seed64);
  uint32_t s0[8] = {
    (uint32_t)(seed64[0] & 0xFFFFFFFFULL), (uint32_t)(seed64[0] >> 32),
    (uint32_t)(seed64[1] & 0xFFFFFFFFULL), (uint32_t)(seed64[1] >> 32),
    (uint32_t)(seed64[2] & 0xFFFFFFFFULL), (uint32_t)(seed64[2] >> 32),
    (uint32_t)(seed64[3] & 0xFFFFFFFFULL), (uint32_t)(seed64[3] >> 32)
  };
  for (uint32_t i = 0u; i < 256u; i++) g_s[i] = 0u;
  uint32_t next_tid = 0u;
  uint32_t lane_bit = 1u;
  for (uint32_t lane = 0u; lane < 32u; lane++) {
    uint32_t x0[8];
    g_lane_tid[lane] = next_tid;
    g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
    START_STATE_W32(s0, next_tid, x0);
    WRITE_LANE(lane_bit, x0);
    next_tid++;
    lane_bit <<= 1;
  }
  uint32_t dp_cnt = 0u;
  uint64_t oh = 1ULL;
  uint32_t sub_ep = 0u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  for (;;) {
    SHA256_STEP_K32();
    uint32_t h1 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    uint32_t ep_flag = (uint32_t)(oh >> 63);
    oh <<= 1;
    uint32_t slow = h1 | ep_flag;
    if (slow != 0u) {
      if (h1 != 0u) {
        U128_INC(s2_lo, s2_hi);
        if (U128_GE(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
        uint32_t acc2 = g_s[13]|g_s[14]|g_s[15]|g_s[16]|g_s[17]|g_s[18]|g_s[19]|g_s[20]|g_s[21]|g_s[22];
          acc2 |= g_s[23]|g_s[24]|g_s[25]|g_s[26]|g_s[27]|g_s[28]|g_s[29]|g_s[30]|g_s[31]|g_s[32];
          acc2 |= g_s[33]|g_s[34]|g_s[35]|g_s[36]|g_s[37]|g_s[38]|g_s[39]|g_s[40]|g_s[41]|g_s[42];
          acc2 |= g_s[43]|g_s[44]|g_s[45]|g_s[46]|g_s[47]|g_s[48]|g_s[49]|g_s[50]|g_s[51]|g_s[52];
          acc2 |= g_s[53]|g_s[54]|g_s[55]|g_s[56]|g_s[57]|g_s[58]|g_s[59]|g_s[60]|g_s[61]|g_s[62];
          acc2 |= g_s[63]|g_s[64]|g_s[65]|g_s[66]|g_s[67]|g_s[68]|g_s[69]|g_s[70]|g_s[71]|g_s[72];
          acc2 |= g_s[73]|g_s[74]|g_s[75]|g_s[76]|g_s[77]|g_s[78]|g_s[79]|g_s[80]|g_s[81]|g_s[82];
          acc2 |= g_s[83]|g_s[84]|g_s[85]|g_s[86]|g_s[87]|g_s[88]|g_s[89]|g_s[90]|g_s[91]|g_s[92];
          acc2 |= g_s[93]|g_s[94]|g_s[95]|g_s[96]|g_s[97]|g_s[98]|g_s[99]|g_s[100]|g_s[101]|g_s[102];
          acc2 |= g_s[103]|g_s[104]|g_s[105]|g_s[106]|g_s[107]|g_s[108]|g_s[109]|g_s[110]|g_s[111];
        uint32_t lt = ~g_s[112u];
          lt = (~g_s[113u]) | lt;
          lt = (~g_s[114u]) | lt;
          lt = (~g_s[115u]) & lt;
          lt = (~g_s[116u]) | lt;
          lt = (~g_s[117u]) & lt;
          lt = (~g_s[118u]) | lt;
        uint32_t dp_mask = (~acc2) & lt & h1;
        if (dp_mask != 0u) {
          uint32_t lbit = 1u;
          for (uint32_t lane = 0u; lane < 32u; lane++) {
            if (dp_mask & lbit) {
              if (dp_cnt >= R_MAX || next_tid >= MAX_TIDS) goto walk_done;
              uint64_t tag = 0ULL;
              for (uint32_t tb = 166u; tb >= 120u; tb--) {
                tag = (tag << 1) | (uint64_t)((g_s[tb] & lbit) != 0u);
              }
              g_dp[dp_cnt++] = (tag << 17) | (uint64_t)(g_lane_tid[lane] & 0x1FFFFu);
              g_lane_tid[lane] = next_tid;
              g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
              uint32_t xnew[8];
              START_STATE_W32(s0, next_tid, xnew);
              WRITE_LANE(lbit, xnew);
              next_tid++;
            }
            lbit <<= 1;
          }
        }
      }
      if (ep_flag != 0u) {
        oh = 1ULL;
        sub_ep = sub_ep + 1u;
        if (sub_ep == SUB_EP_MAX) {
          sub_ep = 0u;
          U128_INC(ep_lo, ep_hi);
          if (U128_GE(ep_lo, ep_hi, N_EPOCHS_LO, N_EPOCHS_HI)) break;
          uint32_t lbit = 1u;
          for (uint32_t lane = 0u; lane < 32u; lane++) {
            uint64_t le_lo = g_lane_ep_lo[lane];
            uint64_t le_hi = g_lane_ep_hi[lane];
            U128_INC(le_lo, le_hi);
            g_lane_ep_lo[lane] = le_lo;
            g_lane_ep_hi[lane] = le_hi;
            if (U128_GE(le_lo, le_hi, LCAP_EP_LO, LCAP_EP_HI)) {
              if (next_tid >= MAX_TIDS) goto walk_done;
              g_lane_tid[lane] = next_tid;
              g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
              uint32_t xnew[8];
              START_STATE_W32(s0, next_tid, xnew);
              WRITE_LANE(lbit, xnew);
              next_tid++;
            }
            lbit <<= 1;
          }
        }
      }
    }
  }
walk_done:
  if (dp_cnt >= 2u) {
    uint32_t start = (dp_cnt - 2u) >> 1;
    for (;;) {
      SIFT_DOWN_DP(start, dp_cnt);
      if (start == 0u) break;
      start--;
    }
    uint32_t hend = dp_cnt - 1u;
    while (hend > 0u) {
      uint64_t htmp = g_dp[hend];
      g_dp[hend] = g_dp[0];
      g_dp[0] = htmp;
      SIFT_DOWN_DP(0u, hend);
      hend--;
    }
  }
  uint32_t found_pair = 0u, ta = 0u, tb = 0u;
  for (uint32_t i = 0u; i + 1u < dp_cnt; i++) {
    uint64_t r0 = g_dp[i], r1 = g_dp[i + 1u];
    if ((r0 >> 17) == (r1 >> 17)) {
      uint32_t ca = (uint32_t)(r0 & 0x1FFFFu);
      uint32_t cb = (uint32_t)(r1 & 0x1FFFFu);
      if (ca != cb) { ta = ca; tb = cb; found_pair = 1u; break; }
    }
  }
  if (!found_pair) return 0;

  /* Phase 4a: Record epoch-aligned checkpoints for both candidate trails (single inline F_Y5_W32). */
  uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
  uint32_t dpa[8], dpb[8];
  for (uint32_t wi = 0u; wi < 2u; wi++) {
    uint32_t wtid = (wi == 0u) ? ta : tb;
    uint32_t bslot = (wi == 0u) ? 0u : 256u;
    uint32_t cur[8], nxt[8];
    START_STATE_W32(s0, wtid, cur);
    g_ckpt[bslot][0]=cur[0]; g_ckpt[bslot][1]=cur[1]; g_ckpt[bslot][2]=cur[2]; g_ckpt[bslot][3]=cur[3];
    g_ckpt[bslot][4]=cur[4]; g_ckpt[bslot][5]=cur[5]; g_ckpt[bslot][6]=cur[6]; g_ckpt[bslot][7]=cur[7];
    uint32_t ck_idx = 1u;
    uint64_t wep_lo = 0ULL, wep_hi = 0ULL;
    uint64_t dep_lo = 0ULL, dep_hi = 0ULL;
    uint32_t hit_dp = 0u;
    while (!U128_GE(wep_lo, wep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
      for (uint32_t st = 1u; st <= 1073741824u; st++) {
        F_Y5_W32(cur, nxt);
        cur[0]=nxt[0]; cur[1]=nxt[1]; cur[2]=nxt[2]; cur[3]=nxt[3];
        cur[4]=nxt[4]; cur[5]=nxt[5]; cur[6]=nxt[6]; cur[7]=nxt[7];
        if (IS_DP_W32(cur)) {
          uint64_t base_lo = wep_lo << 30;
          uint64_t base_hi = (wep_hi << 30) | (wep_lo >> 34);
          uint64_t slo = base_lo + (uint64_t)st;
          uint64_t shi = base_hi + (uint64_t)(slo < base_lo);
          if (wi == 0u) {
            la_lo = slo; la_hi = shi;
            dpa[0]=cur[0]; dpa[1]=cur[1]; dpa[2]=cur[2]; dpa[3]=cur[3];
            dpa[4]=cur[4]; dpa[5]=cur[5]; dpa[6]=cur[6]; dpa[7]=cur[7];
          } else {
            lb_lo = slo; lb_hi = shi;
            dpb[0]=cur[0]; dpb[1]=cur[1]; dpb[2]=cur[2]; dpb[3]=cur[3];
            dpb[4]=cur[4]; dpb[5]=cur[5]; dpb[6]=cur[6]; dpb[7]=cur[7];
          }
          hit_dp = 1u;
          break;
        }
      }
      if (hit_dp) break;
      U128_INC(wep_lo, wep_hi);
      U128_INC(dep_lo, dep_hi);
      if (U128_GE(dep_lo, dep_hi, DELTA_EP_LO, DELTA_EP_HI)) {
        dep_lo = 0ULL; dep_hi = 0ULL;
        if (ck_idx < 256u) {
          uint32_t slot = bslot + ck_idx;
          g_ckpt[slot][0]=cur[0]; g_ckpt[slot][1]=cur[1]; g_ckpt[slot][2]=cur[2]; g_ckpt[slot][3]=cur[3];
          g_ckpt[slot][4]=cur[4]; g_ckpt[slot][5]=cur[5]; g_ckpt[slot][6]=cur[6]; g_ckpt[slot][7]=cur[7];
          ck_idx++;
        }
      }
    }
    if (!hit_dp) return 0;
  }
  if (!EQ256(dpa, dpb)) return 0;

  /* Phase 4b: Checkpoint alignment + 8-step binary search + final bracket (10 clamped advances, single inline F_Y5_W32). */
  uint32_t base_a = 0u, base_b = 256u;
  if (!U128_GE(la_lo, la_hi, lb_lo, lb_hi)) {
    uint64_t t1 = la_lo, t2 = la_hi; la_lo = lb_lo; la_hi = lb_hi; lb_lo = t1; lb_hi = t2;
    base_a = 256u; base_b = 0u;
  }
  uint64_t dlo, dhi;
  U128_SUB(la_lo, la_hi, lb_lo, lb_hi, dlo, dhi);
  uint32_t lo_c = 0u, hi_c = 255u;
  uint64_t hi_lo = lb_lo, hi_hi = lb_hi;
  uint32_t xa[8], xb[8], na[8], nb[8];
  for (uint32_t ap = 0u; ap < 10u; ap++) {
    uint32_t mid = 0u;
    uint64_t tlo = dlo, thi = dhi;
    if (ap >= 1u) {
      mid = (ap <= 8u) ? ((lo_c + hi_c) >> 1) : lo_c;
      uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
      uint32_t mv = mid;
      for (uint32_t b = 0u; b < 8u; b++) {
        if (mv & 1u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
        uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
      }
      if (ap <= 8u && U128_GE(mlo, mhi, hi_lo, hi_hi)) { hi_c = mid; continue; }
      tlo = dlo + mlo;
      thi = dhi + mhi + (uint64_t)(tlo < dlo);
    }
    uint32_t c = 0u;
    uint64_t clo = 0ULL, chi = 0ULL;
    uint64_t plo = DELTA_LO, phi = DELTA_HI;
    uint64_t step_lo[8], step_hi[8];
    for (uint32_t b = 0u; b < 8u; b++) {
      step_lo[b] = plo; step_hi[b] = phi;
      uint64_t carry = (plo >> 63);
      phi = (phi << 1) | carry; plo <<= 1;
    }
    uint32_t bit = 128u;
    for (uint32_t bi = 8u; bi > 0u; bi--) {
      uint32_t b = bi - 1u;
      uint64_t nlo = clo + step_lo[b];
      uint64_t nhi = chi + step_hi[b] + (uint64_t)(nlo < clo);
      if (U128_GE(tlo, thi, nlo, nhi)) { clo = nlo; chi = nhi; c |= bit; }
      bit >>= 1;
    }
    uint32_t slot = base_a + c;
    uint32_t aout[8], anxt[8];
    aout[0]=g_ckpt[slot][0]; aout[1]=g_ckpt[slot][1]; aout[2]=g_ckpt[slot][2]; aout[3]=g_ckpt[slot][3];
    aout[4]=g_ckpt[slot][4]; aout[5]=g_ckpt[slot][5]; aout[6]=g_ckpt[slot][6]; aout[7]=g_ckpt[slot][7];
    uint64_t rlo, rhi;
    U128_SUB(tlo, thi, clo, chi, rlo, rhi);
    if (U128_GE(rlo, rhi, DELTA_LO, DELTA_HI)) { rlo = DELTA_LO; rhi = DELTA_HI; }
    uint64_t ilo = 0ULL, ihi = 0ULL;
    while (!U128_GE(ilo, ihi, rlo, rhi)) {
      F_Y5_W32(aout, anxt);
      aout[0]=anxt[0]; aout[1]=anxt[1]; aout[2]=anxt[2]; aout[3]=anxt[3];
      aout[4]=anxt[4]; aout[5]=anxt[5]; aout[6]=anxt[6]; aout[7]=anxt[7];
      U128_INC(ilo, ihi);
    }
    if (ap == 0u) {
      xa[0]=aout[0]; xa[1]=aout[1]; xa[2]=aout[2]; xa[3]=aout[3];
      xa[4]=aout[4]; xa[5]=aout[5]; xa[6]=aout[6]; xa[7]=aout[7];
      xb[0]=g_ckpt[base_b][0]; xb[1]=g_ckpt[base_b][1]; xb[2]=g_ckpt[base_b][2]; xb[3]=g_ckpt[base_b][3];
      xb[4]=g_ckpt[base_b][4]; xb[5]=g_ckpt[base_b][5]; xb[6]=g_ckpt[base_b][6]; xb[7]=g_ckpt[base_b][7];
      if (EQ256(xa, xb)) return 0;
    } else if (ap <= 8u) {
      uint32_t mslot = base_b + mid;
      nb[0]=g_ckpt[mslot][0]; nb[1]=g_ckpt[mslot][1]; nb[2]=g_ckpt[mslot][2]; nb[3]=g_ckpt[mslot][3];
      nb[4]=g_ckpt[mslot][4]; nb[5]=g_ckpt[mslot][5]; nb[6]=g_ckpt[mslot][6]; nb[7]=g_ckpt[mslot][7];
      if (EQ256(aout, nb)) { hi_c = mid; } else { lo_c = mid; }
    } else {
      xa[0]=aout[0]; xa[1]=aout[1]; xa[2]=aout[2]; xa[3]=aout[3];
      xa[4]=aout[4]; xa[5]=aout[5]; xa[6]=aout[6]; xa[7]=aout[7];
      uint32_t lslot = base_b + lo_c;
      xb[0]=g_ckpt[lslot][0]; xb[1]=g_ckpt[lslot][1]; xb[2]=g_ckpt[lslot][2]; xb[3]=g_ckpt[lslot][3];
      xb[4]=g_ckpt[lslot][4]; xb[5]=g_ckpt[lslot][5]; xb[6]=g_ckpt[lslot][6]; xb[7]=g_ckpt[lslot][7];
    }
  }

  /* Phase 4c: 1-copy lockstep scan (<= 2 * DELTA pairs = 4 * DELTA F_Y5_W32 evaluations). */
  uint64_t lim_lo = DELTA_LO << 1, lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63);
  uint64_t llo = 0ULL, lhi = 0ULL;
  uint32_t found_col = 0u;
  while (!U128_GE(llo, lhi, lim_lo, lim_hi)) {
    for (uint32_t side = 0u; side < 2u; side++) {
      uint32_t tin[8], tout[8];
      tin[0]=side?xb[0]:xa[0]; tin[1]=side?xb[1]:xa[1]; tin[2]=side?xb[2]:xa[2]; tin[3]=side?xb[3]:xa[3];
      tin[4]=side?xb[4]:xa[4]; tin[5]=side?xb[5]:xa[5]; tin[6]=side?xb[6]:xa[6]; tin[7]=side?xb[7]:xa[7];
      F_Y5_W32(tin, tout);
      if (side == 0u) {
        na[0]=tout[0]; na[1]=tout[1]; na[2]=tout[2]; na[3]=tout[3];
        na[4]=tout[4]; na[5]=tout[5]; na[6]=tout[6]; na[7]=tout[7];
      } else {
        nb[0]=tout[0]; nb[1]=tout[1]; nb[2]=tout[2]; nb[3]=tout[3];
        nb[4]=tout[4]; nb[5]=tout[5]; nb[6]=tout[6]; nb[7]=tout[7];
      }
    }
    if (EQ256(na, nb)) {
      if (EQ256(xa, xb)) return 0;
      g_col_xa[0]=xa[0]; g_col_xa[1]=xa[1]; g_col_xa[2]=xa[2]; g_col_xa[3]=xa[3];
      g_col_xa[4]=xa[4]; g_col_xa[5]=xa[5]; g_col_xa[6]=xa[6]; g_col_xa[7]=xa[7];
      g_col_xb[0]=xb[0]; g_col_xb[1]=xb[1]; g_col_xb[2]=xb[2]; g_col_xb[3]=xb[3];
      g_col_xb[4]=xb[4]; g_col_xb[5]=xb[5]; g_col_xb[6]=xb[6]; g_col_xb[7]=xb[7];
      found_col = 1u;
      break;
    }
    xa[0]=na[0]; xa[1]=na[1]; xa[2]=na[2]; xa[3]=na[3];
    xa[4]=na[4]; xa[5]=na[5]; xa[6]=na[6]; xa[7]=na[7];
    xb[0]=nb[0]; xb[1]=nb[1]; xb[2]=nb[2]; xb[3]=nb[3];
    xb[4]=nb[4]; xb[5]=nb[5]; xb[6]=nb[6]; xb[7]=nb[7];
    U128_INC(llo, lhi);
  }
  if (!found_col) return 0;

  /* Phase 4d: Complete 2-block SHA-256-64 ordinary-collision verification (4 inline compressions). */
  if (EQ256(g_col_xa, g_col_xb)) return 0;
  uint32_t cv1a[8], cv1b[8], ha[8], hb[8];
  for (uint32_t vc = 0u; vc < 4u; vc++) {
    uint32_t vcv[8], vW[64];
    for (uint32_t i = 0u; i < 16u; i++) vW[i] = 0u;
    if (vc == 0u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = K_IV[i];
      for (uint32_t i = 0u; i < 8u; i++) { vW[i] = K_W07[i]; vW[8u + i] = g_col_xa[i]; }
    } else if (vc == 1u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = cv1a[i];
      vW[0] = 0x80000000u; vW[15] = 512u;
    } else if (vc == 2u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = K_IV[i];
      for (uint32_t i = 0u; i < 8u; i++) { vW[i] = K_W07[i]; vW[8u + i] = g_col_xb[i]; }
    } else {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = cv1b[i];
      vW[0] = 0x80000000u; vW[15] = 512u;
    }
    for (uint32_t t = 16u; t < SHA_ROUNDS; t++) {
      vW[t] = vW[t - 16u] + s0_32(vW[t - 15u]) + vW[t - 7u] + s1_32(vW[t - 2u]);
    }
    uint32_t a=vcv[0],b=vcv[1],c=vcv[2],d=vcv[3],e=vcv[4],f=vcv[5],g=vcv[6],h=vcv[7];
    for (uint32_t t = 0u; t < SHA_ROUNDS; t++) {
      uint32_t t1 = h + S1_32(e) + CH_32(e, f, g) + K_SHA[t] + vW[t];
      uint32_t t2 = S0_32(a) + MAJ_32(a, b, c);
      h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    }
    uint32_t vout[8] = { vcv[0]+a, vcv[1]+b, vcv[2]+c, vcv[3]+d, vcv[4]+e, vcv[5]+f, vcv[6]+g, vcv[7]+h };
    if (vc == 0u)      { for (uint32_t i = 0u; i < 8u; i++) cv1a[i] = vout[i]; }
    else if (vc == 1u) { for (uint32_t i = 0u; i < 8u; i++) ha[i]   = vout[i]; }
    else if (vc == 2u) { for (uint32_t i = 0u; i < 8u; i++) cv1b[i] = vout[i]; }
    else               { for (uint32_t i = 0u; i < 8u; i++) hb[i]   = vout[i]; }
  }
  return EQ256(ha, hb);
}
```
