# 59-Round SHA-256 Ordinary Collision under `collision-gates-v3`: 3-Block Algebraic 8-Round Inversion + `Y5*` Bijection (`76,152`-Gate Column-DP `MDFA`/`PFA` Circuit) + `K = 32` `U = 1` Bitslicing + Real-ELF `<= 1 MiB` (`127.637576290826`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `sha256-r59-prefix-v1` (FIPS 180-4 SHA-256 reduced to `59` prefix rounds `0 .. 58`, standard fixed IV, big-endian word serialization, full FIPS 180-4 padding on every block, feed-forward retained on every block, complete 256-bit digest via `verifier/hash_functions.py:digest`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical complete-hash denominator `D_59 = 97,579` gates/hash, target-compression numerator `N_59 = 105,639` gates/compression, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.637576290826`** (`TOT = 25828274922237385198200191335032554805344665` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = sha256-r59-nominal-v2` (schema-required organizer reference identifier; the organizer reference is `nominal-reference-only`, and this document evaluates the standalone resource bounds of the submitted construction without asserting leaderboard improvement over external incumbents).
- **3-Block Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 128-byte (1,024-bit, 3 padded blocks) 59-round SHA-256 message `M(x) = M_1 || W[0..7] || x` (with FIPS 180-4 third padding block `PAD_3 = [0x80000000, 0, ..., 0, 1024]`):
  - Block 1 (`64` B, big-endian 32-bit words): `M_1 = [0x00341052, 0, ..., 0]` (`ctr = 3412050`), producing constant chaining value `CV_1 = compress_59(IV, M_1) = [0xB6B7F7E3, 0xBC5A9B92, 0xC97C7D64, 0xE8665614, 0x0F7C38C8, 0x44B72AF0, 0x435FF086, 0xBE4169E0]`.
  - Block 2 (`64` B, big-endian 32-bit words): `W[0..7] || x[0..7]` with fixed constant prefix `W[0..7] = [0x24AE7B6D, 0xAAD2856B, 0x4E59D9E7, 0x1FC33C87, 0xFEFC6281, 0x60ABF051, 0x665C6367, 0x1F5F28F9]`, uniquely determined by exact 8-step algebraic inversion from `CV_1` to the round-8 state `S_8 = [0x80000000, 0x80000000, 0x00000000, 0x20040200, 0x5BCE7A43, 0x5BCE7A43, 0xD1AE2ABC, 0x09CC76DE]`.
  - Block 3 (`64` B, FIPS 180-4 padding for 1,024-bit messages): constant `PAD_3 = [0x80000000, 0, ..., 0, 1024]`.
  - Because `x` occupies bytes `96..127` verbatim, `M(x) = M(x') <=> x = x'` unconditionally. Moreover, the 256-bit back-end state `Y_5*(x)` computed by our step circuit is an exact bijection of the round-59 working state `S_59(x)` (Section 2.2), hence of `CV_2(x) = CV_1 + S_59(x)`, so any distinct pair `x != x'` with `Y_5*(x) = Y_5*(x')` produces `CV_2(x) = CV_2(x')` and therefore an identical complete 256-bit 59-round FIPS 180-4 SHA-256 digest `sha256_r59(M(x)) = compress_59(CV_2(x), PAD_3) = sha256_r59(M(x'))`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39005001 > 0.39` (`> 0.000050` explicit probability slack above `0.39`), transferred to fixed `f(x) = Y_5*(x)` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Zero Nonuniform Advice & Complete Phase-0 Preprocessing:** `nonuniform_advice_log2_bytes = 0`; the deterministic Appendix B preprocessor `preproc_m1_s8.c` (`PRE_ROUNDS = 59`) scans `ctr = 0 .. 4,194,303` (`PRE_N = 2^22`) x `512` algebraically optimal `S_8` tuples from zero external input to derive `(M1_CTR = 3412050, S_8, CV_1, W[0..7])` deterministically, followed immediately by the deterministic zero-input Phase-0 handoff and constant-folding specialization pass (Section 2.1 bullet 5) mapping the 26 output words `g_pre_out_*` into Appendix A (`M1_CTR_LO`, `K_W07[0..7]`, constant-folded `R8..R11`/`W[16..23]` gates in `SHA256_STEP_K32`, and scalar literals in `F_Y5_W32`); both Appendix B and the specialization pass are fully charged unconditionally in `gate-ledger.json` as Phase 0 (`preprocessing_log2 = 46.337105866750`, outward-rounded `ceil_12(log2(G_P0 / D_59))`).

## 2. 8-Round Front-End Inversion, `Y_5*` Back-End Bijection & `76,152`-Gate Boolean Network

### 2.1 8-Step Algebraic Front-End Inversion (`R0..R7` Eliminated, `R8 = 0` Gates, `S0/s0` CSE)

1. **Exact 8-Round Elimination (`R0..R7` = `0` gates):** Fixing `CV_1` and target round-8 working state `S_8 = (a_8, b_8, c_8, d_8, e_8, f_8, g_8, h_8)` uniquely determines the 8 prefix message words `W[0..7]` in closed form by backward substitution (`A[t] = T2(A[t+3], A[t+2], A[t+1]) + E[t+4] - A[t+4]` for `t = 7..4`, `E[t+4] = A[t+4] - T2(...) + A[t]` for `t = 0..3`, and `W[t] = (E[t+4] - A[t]) - E[t] - S1(E[t+3]) - Ch(E[t+3], E[t+2], E[t+1]) - K[t]`). All 8 words `x[0..7]` enter only at `W[8..15]`, so rounds `0..7` evaluate completely offline (`0` online gates).
2. **Zero-Gate Round 8 (`R8 = 0` gates):** Choosing `a_8 = b_8 = 0x80000000`, `c_8 = 0x00000000`, `d_8 = 0x20040200`, `e_8 = f_8 = M = 0x5BCE7A43`, `g_8 = 0xD1AE2ABC`, `h_8 = 0x09CC76DE` cancels `T1_8 + T2_8` and `d_8 + T1_8` up to MSB sign bits, yielding `a_9 = W[8]` and `e_9 = W[8] XOR 0x80000000` (`0` gates, at most free bit-31 complement).
3. **Optimal Round 9..11 Constant Collapse & `W[16..23]` Front-End Cost (`2,615` gates):** With `M = 0x5BCE7A43`, `g_8 + M + K[9] = 0x40000000` (`153`-gate 2-input+const adder in `R9`), `a_8 = b_8 = 0x80000000` (`E[10] = T1_9 XOR c_8`, `E[11] = T1_10 XOR b_8`, `E[12] = T1_11 XOR a_8` at `0` gates, `A[10] = T1_9 + S0(a_9) + a_8` at `154` gates), and `M_1 = [0x00341052, 0..0]` chosen deterministically by Appendix B to minimize trailing zero runs of `W[7]` and `W[t-16] + s0(W[t-15])` across `W[16..23]`:

| Front-End Term | Effective Constant `C` | Exact Adder Gates |
| --- | --- | ---: |
| `R9 T1_9` (`S1(e_9) + W[9] + C`) | `0x40000000` | `153` |
| `R9 A_10` (`T1_9 + S0(a_9) + a_8`) | `0x80000000` | `154` |
| `R10 T1_10` (`S1(e_10) + Ch_10 + W[10] + C`) | `0x80000001` | `276` |
| `R11 T1_11` (`S1(e_11) + Ch_11 + W[11] + C`) | `0xB0DAF806` | `332` |
| `W[16]..W[22]` (`W[t-7] + s1(W[t-2]) + C_t`) | `7` mined constants from `W[0..7]` | `1,370` |
| `W[23]` (`s0(W[8]) + W[16] + s1(W[21]) + W[7]`) | `0x1F5F28F9` | `330` |
| **Total Mined Front-End Adder Sum** | | **`2,615`** |

4. **Exact `S0(W[8])` / `s0(W[8])` Common-Subexpression Sharing (`-32` XOR):** Precomputing `S0W8T[i] = W[8][(i+2) mod 32] ^ W[8][(i+13) mod 32]` (`32` XOR) on unflipped `W[8]` serves both `R9 S0(a_9)[i] = S0W8T[i] ^ W[8][(i+22) mod 32]` (`32` XOR, with free MSB sign adjustment when `a9_flip != 0`) and `W[23] s0(W[8])[i] = S0W8T[(i+5) mod 32] ^ W[8][i+3]` (`29` XOR, since `((i+5)+2) = i+7` and `((i+5)+13) = i+18`), saving exactly `32` XOR gates.

5. **Deterministic Zero-Input Phase-0 Specialization Pipeline (`Appendix B -> Appendix A`):** Appendix B (`preproc_m1_s8.c`, `PRE_ROUNDS = 59`) consumes **zero external, secret, or random input**: using solely public FIPS 180-4 `(P_IV[0..7], P_K[0..58])` and fixed target-independent search tables `P_M[0..7]`, `P_DG[0..3]`, `preproc_mine_m1_s8()` deterministically writes the unique optimal 26-word tuple `(g_pre_out_ctr = 0x00341052, g_pre_out_s8[0..7], g_pre_out_cv1[0..7], g_pre_out_w07[0..7])` (front-end cost `2,615` gates). The deterministic Phase-0 specialization pass immediately reads those 26 words from Phase-0 memory (`words 139..142`) and emits Appendix A (`sha256_r59_k32_dp.c`) by closed-form constant folding: setting `M1_CTR_LO = g_pre_out_ctr` and `K_W07[0..7] = g_pre_out_w07[0..7]`; computing `t1_8_c = h8 + S1(e8) + Ch(e8, f8, g8) + K[8]`, `t2_8_c = S0(a8) + Maj(a8, b8, c8)`, `a9_flip = (t1_8_c + t2_8_c) & 0x80000000`, `e9_flip = (d8 + t1_8_c) & 0x80000000`, `dg9 = g8 + e8 + K[9]`, `k10_m = K[10] + e8`, `k11_m = K[11] + e8`, `C_t = w07[t-16] + s0(w07[t-15]) mod 2^32` (`t = 16..22`), and `C_23 = w07[7]` from `(a8..h8) = g_pre_out_s8[0..7]`, `w07[0..7] = g_pre_out_w07[0..7]`, and public `K[8..11]`; folding each bit of `(dg9, a8, k10_m, k11_m, C_16..C_23)` and sign/polarity masks `(a9_flip, e9_flip, a8, b8, c8, e8)` deterministically into the fixed target-independent `HA`/`HA1`/`ST0`/`ST1`/`MDFA0`/`MDFA1`/`PFA`/`PFAP` cells and zero-gate `~x` polarities of `SHA256_STEP_K32()`, while substituting `(a9_flip, e9_flip, a8, b8, c8, e8, f8, g8, C_16..C_22, C_23)` directly as 32-bit hex literals in `F_Y5_W32()` (`experiments/verify_sha256_r59_k32.py` executes this exact specialization pipeline live into `OptDAG`). The entire deterministic handoff and constant-folding emission pass (`<= 10^6` compute ops and `<= 4,096` 32-bit word accesses within the Phase-0 `<= 16,384`-B footprint) is explicitly charged unconditionally in `gate-ledger.json` via `p0_pre_specialize` (`100,000,000` `K` primitives, `> 100x` headroom), `p0_pre_spec_mem` (`4,096` `store(32, 15)`), and `p0_pre_spec_mem_ctrl` (`98,304` = `24 * 4,096` `K`).

### 2.2 Exact 8-Word Back-End Bijection `Y_5* <-> S_59` (Disjoint `Maj_53` Strip + `E[56]/E[57]` `ADD5` Fusion)

Let `r = 59` and denote `A[k] = a_k`, `E[k] = e_k` for round output index `k`. Define the 256-bit state:
`Y_5* = (A'[54], A[53], A[52], T1_54, E[56], E[57], z'_57, z_58)`,
where:
- `A'[54] = T1_53 + ((A[53] ^ A[52]) & A[51]) mod 2^32`,
- `z'_57 = E[54] + ((~E[57]) & E[55]) + W[57] mod 2^32`,
- `z_58  = E[55] + W[58] mod 2^32`.

**Theorem (`Y_5* <-> S_59` Explicit Bijection):** For every `x in {0,1}^256`, `Y_5*(x)` determines the full round-59 working state `S_59(x) = (A[59], A[58], A[57], A[56], E[59], E[58], E[57], E[56])` bijectively by the explicit forward-and-invertible map:
0. Since `(A[53] & A[52])` and `((A[53] ^ A[52]) & A[51])` have disjoint bit support (`A[53] = A[52]` vs `A[53] != A[52]`), their bitwise OR/XOR equals their integer sum at every bit: `Maj(A[53], A[52], A[51]) = (A[53] & A[52]) + ((A[53] ^ A[52]) & A[51])`. Therefore `A[54] = A'[54] + S0(A[53]) + (A[53] & A[52]) mod 2^32` is recovered directly from `(A'[54], A[53], A[52])` (saving `64` XOR for `S0(A[53])`, `32` XOR in `Maj_53`, and `122` gates from `ADD3(276) -> ADD2(154)` = `218` gates/step, since `A[54]` is never consumed inside rounds `54..58` of `Y_5*`).
1. `A[55] = T1_54 + T2(A[54], A[53], A[52])`.
2. `T1_55 = E[56] - A[52]`, hence `A[56] = T1_55 + T2(A[55], A[54], A[53])`.
3. `T1_56 = E[57] - A[53]`, hence `A[57] = T1_56 + T2(A[56], A[55], A[54])`.
4. Since `(E[57] & E[56])` and `((~E[57]) & E[55])` have disjoint bit support (`E[57]` vs `~E[57]`), their bitwise XOR equals their integer sum: `Ch(E[57], E[56], E[55]) = (E[57] & E[56]) + ((~E[57]) & E[55])`. Therefore `T1_57 = z'_57 + (E[57] & E[56]) + S1(E[57]) + K[57]`, yielding `E[58] = A[54] + T1_57` and `A[58] = T1_57 + T2(A[57], A[56], A[55])`.
5. Finally `T1_58 = z_58 + S1(E[58]) + Ch(E[58], E[57], E[56]) + K[58]`, yielding `E[59] = A[55] + T1_58` and `A[59] = T1_58 + T2(A[58], A[57], A[56])`.

Every step is uniquely reversible from `S_59` back to `Y_5*` (`T1_58 = A[59] - T2(A[58], A[57], A[56])`, `A[55] = E[59] - T1_58`, ..., and finally `A'[54] = A[54] - S0(A[53]) - (A[53] & A[52]) mod 2^32`), proving `Y_5*(x) = Y_5*(x') <=> S_59(x) = S_59(x') <=> CV_2(x) = CV_2(x') => sha256_r59(M(x)) = sha256_r59(M(x'))`. This eliminates `S0(A[53])` and the `(A[53] & A[52])` half of `Maj_53` (reducing round `53` `A` from `ADD3` to `ADD2`), `T2_54..T2_58`, `S1_57..S1_58`, `Ch_58`, the `(E[57] & E[56])` half of `Ch_57`, and `K[57..58]` from the hot step circuit, while fusing `d + T1` directly into single multi-operand column adders for `E[56]` and `E[57]` and directly folding `W[57]` / `W[58]` into `z'_57` / `z_58`.

### 2.3 Fixed Target-Independent Boolean Arithmetic Networks (`MDFA`, `PFA`/`PFAP`, Stockmeyer)

Every multi-operand modular 32-bit addition in `SHA256_STEP_K32()` is composed strictly from fixed, target-independent constant-size Boolean arithmetic cells verified exhaustively on their finite truth tables:
- **Standard Half/Full Adders & Stockmeyer Pairs:** `HA` (`2g: 1A+1X`), `HA1` (`2g: 1O+1X`), `FA` (`5g: 1A+4X`), `ST0` (`1g: 1A`), `ST1` (`1g: 1O`), and Stockmeyer 1-bit + pair compressor `ST` (`4g: 2A+2X`, Stockmeyer 1977; Red'kin 1981).
- **Modified Demenkov Full Adders (`MDFA` / `MDFA0` / `MDFA1`):** Demenkov-Kojevnikov-Kulikov-Yaroslavtsev (2010) and Goncharov-Kulikov-Levtsov (STACS 2026) token-pair compressors over `(x, x^y)` representations: `MDFA` (`8g: 1O+1A+6X`), `MDFA_30` (`7g: 1O+1A+5X`), `MDFA0` (`6g: 1O+1A+4X`), `MDFA0_30` (`5g: 1O+1A+3X`), `MDFA1` (`6g: 1O+1A+4X`), `MDFA1_30` (`5g: 1O+1A+3X`).
- **Generalized Pair-Carry Plus-1 Adders (`PFA` and `PFAP` across all columns `0..30`):** Exploiting the exact 3-bit algebraic identity `floor((a + b + c + 1) / 2) = b + (b ^ ((a^b) | (a^c)))` (exhaustively verified over all `8` inputs `(a,b,c) in {0,1}^3`), `PFA(a, b, z)` produces `(s, cx, cxy) = (~(a^b^z), b, (a^b)|(a^z))` in **`4` gates (`1O + 3X`)** and `PFAP(z, x, xy)` consumes an existing `(x, x^y)` pair to produce `(s, cx, cxy) = (~(xy^z), x, xy|(x^z))` in **`3` gates (`1O + 2X`)**, emitting a full `(x, x^y)` carry pair valid in any column `i in 0..30` (and single carry bit `cxy` at column `30`).
- **Adjacent-Round `Ch`/`Maj` Sharing:** Across rounds `t = 12..56`, `fg_t = e_{t-1} ^ e_{t-2}` (`32` XOR) produces `h_t ^ Ch(e_t, e_{t-1}, e_{t-2}) = fg_{t-1} ^ (e_t & fg_t)` (`32A + 32X`), delivering `(h_t, h_t ^ Ch_t)` directly as a pre-formed `(x, x^y)` pair into `T1_t`; likewise `ab_t = a_t ^ a_{t-1}` (`32` XOR) gives `Maj(a_t, a_{t-1}, a_{t-2}) = a_{t-1} ^ (ab_t & ab_{t-1})` (`32A + 32X`).
- **Exact Step-Circuit Gate Total (`SHA256_STEP_K32`):**
  **`G_step(59) = 76,152` gates (`11,658 AND + 4,676 OR + 59,818 XOR`)**, verified byte-exact by `clang -std=c99 -E` binary operator counting on Appendix A (`AND = 11658, OR = 4676, XOR = 59818`, excluding compile-time index mask `&31u`), by live symbolic `OptDAG` construction in `experiments/verify_sha256_r59_k32.py`, and by `1,024/1,024` bit-exact parity (`32` batches x `32` lanes) in both C (`F_Y5_W32 == SHA256_STEP_K32`) and Python (`OptDAG == eval_y5_ref` + `32/32` `y5_to_sr` vs reduced-round `sha256-r59`).

## 3. `K = 32, U = 1` Bitslicing, Zero-Gate `oh` Counter, Contiguous `g_ws` & Hard Caps

- **Macro-Inlined Zero-Call Hot Loop (`K = 32, U = 1`):** `SHA256_STEP_K32()` is expanded directly inside `sha256_r59_find_collision()` over fixed global arrays `static uint32_t g_s[256]` and `static uint32_t g_ws[31][32]` (`3,968` B contiguous workspace, zero variable indices, zero pointer arguments, zero function calls, zero-gate fixed-address wiring under `ADDRESSED_MEMORY.md`). Keeping `K = 32, U = 1` minimizes `F_late_tail` (which scales with `K / R_mean`), keeps `SHA256_STEP_K32()` to a single `.text` copy, and eliminates snapshot arrays and per-lane catch-up logic.
- **Zero-Gate 64-Step Shift Counter (`uint64_t oh`):** `ep_flag = (uint32_t)(oh >> 63); oh <<= 1;` fires once every `64` steps using only compile-time constant shifts (`0` gates), merging into `slow = h1 | ep_flag` (`1` single hot-loop `if (slow != 0u)` branch per 32-lane step, total hot control overhead `62.8` gates/eval = `0.083%` of `G_step`). Every `64` steps, `sub_ep` increments up to `SUB_EP_MAX = 16777216` (`1,073,741,824 = 2^30` steps = `1` epoch).
- **Distinguished Point Predicate `DP(y)` & Stage-1/Stage-2 Filter:**
  `DP(y) <=> (y[0 .. 111] == 0) AND (y[112 .. 118] < 100)`,
  exact rational density `theta = (100 / 128) * 2^-112` (`L = 1 / theta = 6.646140e+33`). Stage-1 tests `d_1 = 13` zero bits (`12 or[32]`); Stage-2 enforces hard cap `S2_CAP = 42576625672156256920035566776483840` (`>= 1.03 * E * 2^-13`) immediately on entering `if (h1 != 0u)`, checking `g_s[13..111] == 0` (`98 or[32]`) and `< 100` in `<= 6` branch-free 32-lane gates.
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` with `tag47 = y[120..166]` strictly bit-disjoint from the `119`-bit DP predicate (`120 > 118`). `g_dp[53000]` (`424,000` B packed `uint64_t` inside `<= 1,048,576`-B machine RAM, priced via published C/Wasm `load_unsigned`/`store` lowering at `address_bits = 15`, `2^15 = 32,768` aligned 256-bit words = `1 MiB`) enforces hard caps `dp_cnt < R_MAX` and `next_tid < MAX_TIDS = 55048 < 2^17`. Starting points `x_0(t) = S_0 XOR t` are pairwise distinct with probability `1`; trails truncate at `LCAP_EP = 83560952651763174053249280` epochs (`L_min = 89722889715481827323965353960144896`, `L_cap = 89722889715481827323965355033886720`).

## 4. Deterministic In-Place Heapsort & Epoch-Looped Unrolled Scalar `F_Y5_W32` Retrace

- **Inline In-Place Heapsort (`SIFT_DOWN_DP`):** Non-recursive bottom-up heapify + extract-max directly on `g_dp[0 .. dp_cnt - 1]` inside `sha256_r59_find_collision` (published C/Wasm `load_unsigned(64, 15)` / `store(64, 15)` over full `1 MiB` address domain, `<= 110 * R_MAX` loads, `<= 74 * R_MAX` stores, zero function calls) + linear adjacent-tag scan locating the first distinct-`trail_id` tag match `(ta, tb)`.
- **Inline Macro-Expanded Scalar `F_Y5_W32` Epoch-Looped Retrace:** Uses `g_ckpt[512][8]` (`16,384` B packed `uint32_t`, published C/Wasm `store(32, 15)` over full `1 MiB` domain) with epoch-aligned stride `DELTA_EP = LCAP_EP / 256 = 326409971295949898645505`, `DELTA = DELTA_EP * 2^30 = 350480037951100887984239668101120`, and unrolled scalar-local `F_Y5_W32` with compile-time literal `K[t]` / `W[16..22]` / `W[7]` constants (ZERO addressed memory accesses inside `F_Y5_W32`, ZERO internal function calls anywhere in Appendix A, exact `clang -std=c99 -E` counts `454 add[32] + 572 xor[32] + 94 and[32]` per step, compile-time rotations `ROR32(x, n, m)` and constant shifts `>> 3`, `>> 10` = `0` gates).
  - **Phase 4a (`for (wi = 0; wi < 2; wi++)`):** Walks Trail A and Trail B inside a `2^30`-step inner epoch loop using one inline `F_Y5_W32` site, executing `<= 2 * L_cap` expansions and saving `<= 256` checkpoints per trail at `DELTA_EP`-epoch boundaries.
  - **Phase 4b (`for (ap = 0; ap < 10; ap++)`) & Phase 4c (1-copy lockstep):** Coarse alignment (`ap = 0`) + 8-step binary search (`ap = 1..8`) + final bracket start (`ap = 9`) execute `10` clamped checkpoint advances (each clamping `r <= DELTA` -> `<= 10 * DELTA` expansions using one inline `F_Y5_W32` site), followed by `<= 2 * DELTA` lockstep iterations (`<= 4 * DELTA` expansions via 1-copy `side in {0,1}` mux loop) and Phase 4d inline 5-compression 3-block verification (`for (vc = 0; vc < 5; vc++)`) verifying full 3-block 59-round FIPS 180-4 SHA-256 equality from `IV` through `PAD_3`.
  - **Unconditional Phase-4 Totals:** `<= 2 * L_cap + 14 * DELTA = 184352499962279067079710065421189120` expansions of `F_Y5_W32` + `5` canonical target compressions in Phase 4d.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Zero Adaptive-Independence Gap, Tight `F_delay`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, and let `E = 32 * N_STEPS = 338628851947868016202845983527141376000` (`N_STEPS = 10582151623370875506338936985223168000`, `N_EPOCHS = 9855396694849129306468122625`, `R_mean = E * theta = 50951.21`). Order all `E` evaluations chronologically as `t = 32 * (v - 1) + l in {1 .. E}` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1}`, and pre-fixed starting set `S = {S_0 XOR tid : 0 <= tid < MAX_TIDS}` (`|S| = 55048`). Let `tau` be the first scalar index `t in {1 .. E}` where `y_t in {y_1, ..., y_{t-1}} U S`.

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `{0,1}`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` pointwise on every sample path. Backward induction on `t = n, ..., 1` yields `E[exp(lambda * sum I_t)] <= (1 - p + p * e^lambda)^n` for all `lambda > 0`, so `sum I_t` obeys the exact multiplicative Chernoff upper tail of `Bin(n, p)` without requiring independence across adaptive steps.

We decompose all ideal-model failure events unconditionally (evaluated to 100-digit decimal precision):

1. **Ideal Birthday Collision (`tau <= E`):** Until `tau`, all queried inputs are pairwise distinct with independent uniform outputs in `{0,1}^256`, so `Pr[tau <= E] >= 1 - exp(-E * (E - 1) / (2 * 2^256)) = 0.39052208` (excluding `F_robin` seed-hits `Pr[F_robin] <= E * MAX_TIDS / 2^256 = 1.610e-34`).
2. **Adaptive Merge & Seed-Hit Count (`E_m32`):** With `U_{t-1} = V_{t-1} U S U O_{t-1}` (`|U_{t-1}| <= 2*E + MAX_TIDS`), `M_t = 1[x_t not in V_{t-1} AND F(x_t) in U_{t-1}]` satisfies `Pr[M_t = 1 | F_{t-1}] <= (2*E + MAX_TIDS) / 2^256` surely. By the Supermartingale Lemma (`mu_M = 1.980610`), `Pr[E_m32] = Pr[M >= 32] <= 2.344e-26`.
3. **Tight Three-Part Collision Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** On `{tau <= E} \ F_robin`, let `s < tau` be the unique earlier index with `F(x_s) = F(x_tau)` (`x_s != x_tau`), occurring at steps `v_s <= v_tau <= N_STEPS` on trails `tid_s, tid_tau`, and let `d >= 0` be the forward distance from `y_tau` to its first DP. Because `v_s <= v_tau`, if `tid_s != tid_tau` and neither trail is truncated (`F_trunc`), then `v_tau + d <= N_STEPS` automatically implies `v_s + d <= v_tau + d <= N_STEPS`, so both trails reach the identical DP before step `N_STEPS`. Outside `F_trunc`, `d < L_cap`, so `v_tau + d > N_STEPS` occurs only when `tau > E_0 := E - K * L_cap = 335757719476972597728479092166057000960`:
   - **Same-Trail Rho-Cycle (`F_same_trail`, `tid_s == tid_tau`):** Prior active-trail length `B_{t-1}` satisfies `E[1[tau >= t] * B_{t-1}] < L`, giving `Pr[F_same_trail] <= E * L / 2^256 = 1.943634e-5`.
   - **Active-Trail Hit in Final `L_cap` Steps (`F_active_late`):** Across the `K * L_cap` final evaluations, the `K` active trails hold `E[A_{t-1}] <= K * L` states, giving `Pr[F_active_late] <= (K * L_cap) * (K * L) / 2^256 = 5.273438e-6`.
   - **Completed-Trail Late-Tail Hit (`F_late_tail`):** Conditioning on `F_{t-1}` for `t in (E_0, E]` and summing over `r = N_STEPS - v = 0 .. L_cap - 1` across `K = 32` lanes gives `Pr[F_late_tail] <= (K / 2^256) * E[1[tau > E_0] * sum_{j=1}^{R_MAX} L_j * (L_j - 1) / 2]`. Conditioned on `{tau > E_0}`, `(y_1, ..., y_{E_0})` is a uniform ordered `E_0`-tuple of distinct elements avoiding `S`, so per-step DP probability is `>= theta_min := theta * (1 - (R_MAX + MAX_TIDS) / (theta * 2^256)) >= theta * (1 - 2^-126)`, hence `E[L_j(L_j - 1)/2 | tau > E_0] < L^2 * (1 + 2^-125)`. Multiplying by `Pr[tau > E_0] <= exp(-E_0 * (E_0 - 1) / (2 * 2^256)) = 0.61459507` gives `Pr[F_late_tail] <= 3.976262e-4`.
4. **Epoch-Granularity Truncation (`F_trunc`, `E_cut32`):** Every trail runs `>= L_min = 89722889715481827323965353960144896` (`13.5000 * L`) steps before truncation, giving `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) = 3.975781e-5` and `Pr[E_cut32] <= 1.903e-71` (`mu_cut = 0.0727`).
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** Outside `E_m32 U E_cut32`, `N_DP <= N_DP^fresh + 31` and total restarts `<= N_DP^fresh + 62 < MAX_TIDS`. By the Supermartingale Lemma, `N_DP^fresh <=_st Bin(E, theta)` (`R_mean = 50951.21` vs `R_MAX - 62 = 52938`), yielding `Pr[F_ovf \ (E_m32 U E_cut32)] <= 2.462817e-17`.
6. **Stage-2 Cap Overflow (`F_s2`, Adaptive-Safe):** Because `s2_cnt <= sum_{all E evals} 1[S1(y)]` deterministically, decomposing `s2_cnt = S2_fresh + S2_repeat` via the Supermartingale Lemma gives `S2_fresh <= 1.01 * E * 2^-13` and `S2_repeat <= 62 * L_cap * 2^-13 = 0.01643 * E * 2^-13 < 0.019 * E * 2^-13`, so `s2_cnt <= 1.03 * E * 2^-13 <= S2_CAP` except with probability `< 10^-99`.
7. **False 47-Bit Tag Collision (`F_tag`):** `tag47 = y[120..166]` is bit-disjoint from `DP(y)`, so `Pr[F_tag] <= C(R_MAX, 2) / 2^47 = 9.979384e-6`.
8. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39052208 - (1.943634e-5 + 5.273438e-6 + 3.976262e-4 + 3.975781e-5 + 2.462817e-17 + 9.979384e-6 + 1.610e-34 + 2.344e-26 + 1.903e-71) = 0.39005001 > 0.39`.

### 5.2 Cryptanalytic & Empirical Justification and Sensitivity Analysis for `H1-random-function-model`

- **Exact Exploratory Heuristic Statement (`H1-random-function-model`):** Standard exploratory random-function model for generic distinguished-point collision finding on 59-round SHA-256: under a fresh uniform random 256-bit base seed `S_0`, the map `f(x) = Y_5*(x)` (bijective with the Block-2 compression output `CV_2(x)` of `M(x) = M_1 || W[0..7] || x`) behaves indistinguishably from an independent uniform random function `F: {0,1}^256 -> {0,1}^256` with respect to DP walk statistics and the binary collision-success indicator `Y_f in {0,1}`, transferring the proved Section 5.1 ideal lower bound **`Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39005001`** (`> 0.000050` explicit slack above `0.39`) to **`Pr_{S_0}[Y_f = 1] >= 0.39`**.
- **Cryptanalytic Basis (`r = 59` Rounds):** Block 1 compresses `M_1 = [0x00341052, 0..0]` through all `59` FIPS 180-4 rounds into `CV_1`. Block 2 injects all 256 bits of `x` into `W[8..15]` followed by `51` full SHA-256 ARX rounds (`R8..R58`) and the exact `Y_5* <-> S_59` bijection (`53` rounds of full state mixing plus `6` bijective tail rounds). No structural ordinary collision or random-mapping bias is known for `59`-round SHA-256 (best published ordinary collisions reach `<= 31` rounds and semi-free-start collisions reach `<= 38` rounds).
- **Direct Multi-Width Empirical Comparison of `Y_f` vs `Y_F` (`n = 12..28` Bits) & Full 256-Bit Diagnostics:**
  Across `14,848` un-amplified single-shot fixed-budget birthday DP walks (`E_n = 2^(n/2)`, `p ~ 0.393`) comparing real `f(x) = Y_5*(x)` on 59-round `M_1 || W[0..7] || x` against exact finite-domain birthday theory `P_exact(E_n, 2^n)` and an independent RFC 8439 ChaCha20-CTR CSPRNG control:

| Domain Width `n` | Fixed Budget `E_n` | Trials `N` | Real SHA-256-59 `Y_f` (`p_hat`) | Exact Birthday `P_theory` | ChaCha20-CTR `Y_F` (`p_cc`) | `z` vs Theory | `z` vs ChaCha20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12` (`2^12`) | `64` | `4,096` | `1549/4096` (`0.3782`) | `0.3903` | `1594/4096` (`0.3892`) | `-1.59` | `-1.02` |
| `16` (`2^16`) | `256` | `4,096` | `1611/4096` (`0.3933`) | `0.3927` | `1549/4096` (`0.3782`) | `+0.08` | `+1.41` |
| `20` (`2^20`) | `1,024` | `4,096` | `1595/4096` (`0.3894`) | `0.3933` | `1620/4096` (`0.3955`) | `-0.51` | `-0.57` |
| `24` (`2^24`) | `4,096` | `2,048` | `820/2048` (`0.4004`) | `0.3934` | `774/2048` (`0.3779`) | `+0.65` | `+1.47` |
| `28` (`2^28`) | `16,384` | `512` | `192/512` (`0.3750`) | `0.3935` | `189/512` (`0.3691`) | `-0.85` | `+0.19` |

  On `100,000` full 256-bit evaluations (`10,000` single-bit-flip SAC and 2-step chain trials) of 59-round `f(x) = Y_5*(x)`: mean Hamming weight = **`128.0287`** (`z = +1.134`), 12-bit prefilter hits = **`27`** (expected `24.41`, `z = +0.523`), `tag47` max bit bias = **`0.00515`**, SAC mean flip rate = **`0.500069`** (max bit dev `0.01290`), and 2-step chain `f(f(x))` Hamming distance = **`127.9760`** (`z = -0.300`). Live organizer script `experiments/verify_sha256_r59_k32.py` additionally runs `256` un-amplified `E_cal = 64` 12-bit walks (`P_exact = 0.390277`) and `256/256` distinct 128-byte 3-block DP-retrace collision trials. Scaled tests provide plausibility evidence only and do not prove full 256-bit `2^128`-step random-function behavior, which remains conditional on `H1-random-function-model`.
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

Compiled verbatim single-function zero-call Appendix A (`sha256_r59_k32_dp.c`, SHA-256 `624ea77db5e7d218e92fabc69e0b2c20c094f7ad1107dbf825fb4137d16d157b`) and Appendix B (`preproc_m1_s8.c`, SHA-256 `0628d6a60b859676a071875f3aa0eb48a5bfdb6f9b4e9f4746d6688f8377df4c`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP, zero variable shifts, zero mul/div, ZERO internal `static` helper functions (`plain_static = 0`, `static_inline = 0`), sole undefined external symbol `independent_uniform_random256` on Appendix A (startup only, `0` g per `old_word_ram_primitive_caps`) and empty `nm -u` on Appendix B.

| Toolchain / Architecture | `.text` (+`.rodata`) (B) | `.data + .bss` (B) | Single-Frame Stack (B) | Safety Headroom (B) | **Total Peak RAM (B)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arm64` `clang -Os` | `511,920` | `446,080` (`446,016` + `64` B COMMON `g_col_xa/xb`) | `4,864` (conservative envelope) | `1,024` | **`963,888`** | `84,688` |
| `x86_64` `clang -Os -mno-sse -mno-sse2` | `503,088` | `446,080` | `4,864` (conservative envelope) | `1,024` | **`955,056`** | `93,520` |
| `x86_64` `gcc -Os -mno-sse -mno-sse2` | `582,853` | `446,080` | `4,864` (`-fstack-usage` exact) | `1,024` | **`1,034,821`** | `13,755` |

Single-function `gcc -fstack-usage` frame (zero internal calls in Appendix A: `sha256_r59_find_collision` = `4,864` B `static`; Appendix B `preproc_m1_s8.c` executes standalone before Phase 1 starts with `preproc_mine_m1_s8` = `504` B `static` and `4,038` B `.text+.bss`, `<= 16,384` B total Phase-0 footprint):

| Unit / Function | Frame Size | Kind |
| --- | ---: | --- |
| Appendix A `sha256_r59_find_collision` (sole function) | `4,864` B | `static` |
| Appendix B `preproc_mine_m1_s8` (Phase 0 standalone) | `504` B | `static` |

Verbatim build logs (`arm64` `size`/`nm -u` and `x86_64` `clang`/`gcc -fstack-usage` on verbatim Appendix A & B):

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
511920	446016	0	0	957936	e9df0
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
X86_CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 503088	      0	 446080	 949168	  e7bb0	a_cl.o
X86_CLANG_NM
                 U independent_uniform_random256
X86_GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 582853	      0	 446080	1028933	  fb345	a_gc.o
X86_GCC_NM
                 U independent_uniform_random256
X86_GCC_SU
sha256_r59_k32_dp.c:517:5:sha256_r59_find_collision	4864	static
PRE_CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
   3697	      0	    112	   3809	    ee1	b_cl.o
PRE_CLANG_NM
PRE_GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
   3934	      0	    104	   4038	    fc6	b_gc.o
PRE_GCC_SU
preproc_m1_s8.c:69:6:preproc_mine_m1_s8	504	static
```

## 7. Complete Gate-Ledger Anchor Table

Every category in `gate-ledger.json` cites the exact anchor line below. Every variable-index or packed C array/ROM/output dereference in BOTH Appendix A and Appendix B is explicitly lowered and charged in **two separate, complementary ledger layers** (never assuming an addressed-memory primitive alone pays surrounding address or subword control):
1. **Aligned 256-Bit Word Access Layer (`addressed_memory_caps`, `address_bits = 15`, full `1,048,576`-byte / `2^15`-word domain):** Every read is charged via `load_unsigned(w, 15)` (`50,344,122` g) and every write or read-modify-write via `store(w, 15)` (`100,821,131` g >= `load_unsigned`, with `store(64,15) == store(32,15)`), bounding all aligned 256-bit word accesses across the entire `1 MiB` RAM (`0` raw `read`/`write` rows).
2. **Explicit Surrounding Address-Formation, Alignment, Lane-Selection & Subword Mask/Merge Circuit Layer (`neutral_caps: K = 6,375`, billed separately in `p0_pre_mem_ctrl`, `p0_pre_spec_mem_ctrl`, `p1_mem_ctrl`, `p2a_out_mem_ctrl`, `p2c_mem_ctrl`, `p3_mem_ctrl`, `p4_mem_ctrl` at `24` listed non-memory old word-RAM primitives per addressed access):** For any `w`-bit (`w in {32, 64}`) element at base byte address `B`, index `idx`, and byte stride `S`:
   - *Byte-address formation:* `byte_addr = B + scaled_idx + field_off` uses fixed constant shifts (`0` g) plus `<= 4` `add-mod-2^256` (`1,274 <= K`).
   - *Aligned word index & in-word lane offset:* `word_idx = byte_addr >> 5` (`0` g, `< 2^15`), `word_idx_hi = word_idx + 1`, `lane_bytes = byte_addr & 31`, `lane_bits = lane_bytes << 3` (`0` g), `inv_bits = 256 - lane_bits` -> `3` ops (`<= K`).
   - *Load lane-selection & cross-boundary merge:* `lo = w0 >> lane_bits`, `hi = w1 << inv_bits`, `val = (lo | hi) & elem_mask` -> `4` ops (`<= K`).
   - *Store subword mask generation & two-word RMW merge:* `4 variable-logical-shift256 + 2 xor256 + 4 and256 + 2 or256 + 1 unsigned-order256 + 1 conditional-branch256 = 14` ops (`<= K`). Every `uint32_t` is 4-byte aligned and every `uint64_t` is 8-byte aligned, so no access crosses a 32-byte word boundary.
   - Total worst-case surrounding non-memory primitives per addressed access: `4 + 3 + 14 = 21 <= 24`, charged at `24 * K` per access in every phase's dedicated `*_mem_ctrl` category.

All fixed-address reads and unconditional assignments to fixed global destinations (`SHA256_STEP_K32()` on `g_s[0..255]` and `g_ws[0..30][0..31]`) use zero-gate wiring per `ADDRESSED_MEMORY.md`. Both Appendix A (`sha256_r59_find_collision`) and Appendix B (`preproc_mine_m1_s8`) are single-function zero-call implementations (`plain_static = 0`, `static_inline = 0`, zero internal call/return transitions anywhere in the program; sole `extern` is the single startup `independent_uniform_random256` at `0` g per `old_word_ram_primitive_caps`). All runtime conditional branches are explicitly charged via `conditional-branch256 = 1532`.

### 7.1 Concrete Flat 1 MiB Logical Address-Domain Map & In-Range Proof

- `ANCHOR:ADDR_DOMAIN_MAP`: Phase 0 (Appendix B `preproc_m1_s8.c` in `[0x000000, 0x0015E0)`, `5,600` B, words `0..174`, followed immediately by the deterministic Phase-0 specialization pass reading `g_pre_out_*` words `139..142` and using fixed specialization scratch `[0x0015E0, 0x004000)`, total Phase-0 footprint `16,384` B, words `0..511 < 2^15`) executes standalone to completion before Phases 1..4 (Appendix A `sha256_r59_k32_dp.c`) execute in `[0x000000, 0x0FD2C0)` (`1,036,992` B, words `0..32405`, `11,584` B = `362` unused tail words `[32406..32767]`). Within each phase every code, read-only table, global array, and stack region is statically assigned a concrete 32-byte-aligned, pairwise-disjoint logical byte region strictly contained in `[0x000000, 0x100000)` (`1,048,576` B = `2^15 = 32,768` aligned 256-bit words). Every runtime access computes `byte_addr = B + S * idx` (`S in {4, 8}`, `B` 32-byte aligned), maps to `word_idx = byte_addr >> 5` and `lane_bytes = byte_addr & 31` with `lane_bytes + S <= 32` (zero cross-word reads/writes), and satisfies `0 <= byte_addr < 0x100000` (`0 <= word_idx <= 32405 < 2^15`) directly from C loop and hard-cap invariants without wrapping or truncation.

**Phase 0 Logical Address Map (Appendix B `preproc_m1_s8.c`, standalone before Phase 1):**

| Region / Symbol | Phase / Section | Base Byte `B` | Size (B) | End Byte (incl.) | 256-Bit Words (`word_idx`) | Index Invariant & Alignment Proof |
| --- | --- | --- | ---: | --- | --- | --- |
| Appendix B `.text` | B (`.text`, P0) | `0x000000` | `4,096` | `0x000FFF` | `0..127` | Worst-case `x86_64 gcc -Os = 3,934` B `<= 4,096` B |
| `P_IV[8]` (`uint32_t`) | B (`.rodata`, P0) | `0x001000` | `32` | `0x00101F` | `128..128` | Fixed `i in [0, 7]`, stride `4` |
| `P_K[64]` (`uint32_t`) | B (`.rodata`, P0) | `0x001020` | `256` | `0x00111F` | `129..136` | `t in [0, 58]`, stride `4` |
| `P_M[8]` (`uint32_t`) | B (`.rodata`, P0) | `0x001120` | `32` | `0x00113F` | `137..137` | `im in [0, 7]`, stride `4` |
| `P_DG[4]` (`uint32_t`, +16 B pad) | B (`.rodata`, P0) | `0x001140` | `32` | `0x00115F` | `138..138` | `ig in [0, 3]`, stride `4` |
| `g_pre_out_ctr`, `g_pre_out_cost` (+24 B pad) | B (`.bss`, P0) | `0x001160` | `32` | `0x00117F` | `139..139` | Fixed offsets (`ctr`, `cost`) |
| `g_pre_out_s8[8]` (`uint32_t`) | B (`.bss`, P0) | `0x001180` | `32` | `0x00119F` | `140..140` | Fixed `i in [0, 7]`, stride `4` |
| `g_pre_out_cv1[8]` (`uint32_t`) | B (`.bss`, P0) | `0x0011A0` | `32` | `0x0011BF` | `141..141` | Fixed `i in [0, 7]`, stride `4` |
| `g_pre_out_w07[8]` (`uint32_t`) | B (`.bss`, P0) | `0x0011C0` | `32` | `0x0011DF` | `142..142` | Fixed `i in [0, 7]`, stride `4` |
| Appendix B Stack (`preproc_mine_m1_s8`) | B (stack, P0) | `0x0011E0` | `1,024` | `0x0015DF` | `143..174` | Exact `504` B `gcc -fstack-usage` frame (`W[64]` = `256` B + scalars + headroom) |
| Phase-0 Specialization Scratch | P0 (spec) | `0x0015E0` | `10,784` | `0x003FFF` | `175..511` | Deterministic `g_pre_out_* -> Appendix A` constant-folding buffer (`<= 4,096` `store(32, 15)` accesses, `word_idx <= 511 < 2^15`) |
| Unused Phase-0 tail | Unallocated | `0x004000` | `1,032,192` | `0x0FFFFF` | `512..32767` | Never accessed; total Phase-0 footprint `16,384` B `< 1,048,576` B |

**Phases 1..4 Logical Address Map (Appendix A `sha256_r59_k32_dp.c`, single-function zero-call solver):**

| Region / Symbol | Phase / Section | Base Byte `B` | Size (B) | End Byte (incl.) | 256-Bit Words (`word_idx`) | Index Invariant & Alignment Proof |
| --- | --- | --- | ---: | --- | --- | --- |
| Appendix A `.text` (+ `.eh_frame`) | A (`.text`) | `0x000000` | `584,704` | `0x08EBFF` | `0..18271` | Worst-case `x86_64 gcc -Os` `.text + .eh_frame = 582,429 + 104 = 582,533` B `<= 584,704` B |
| `K_IV[8]` (`uint32_t`) | A (`.rodata`) | `0x08EC00` | `32` | `0x08EC1F` | `18272..18272` | Fixed `i in [0, 7]`, stride `4` |
| `K_SHA[64]` (`uint32_t`) | A (`.rodata`) | `0x08EC20` | `256` | `0x08ED1F` | `18273..18280` | `t in [0, 58]` in Phase 4d, stride `4` |
| `K_W07[8]` (`uint32_t`) | A (`.rodata`) | `0x08ED20` | `32` | `0x08ED3F` | `18281..18281` | Fixed `i in [0, 7]`, stride `4` |
| `g_dp[53000]` (`uint64_t`) | A (`.bss`, P2c/P3) | `0x08ED40` | `424,000` | `0x0F657F` | `18282..31531` | Guard `dp_cnt < R_MAX = 53000` before append; heapsort/scan `idx in [0, dp_cnt-1]`, stride `8` |
| `g_ckpt[512][8]` (`uint32_t`) | A (`.bss`, P4) | `0x0F6580` | `16,384` | `0x0FA57F` | `31532..32043` | `bslot/base_a/base_b in {0, 256}`, `ck_idx/c/mid/lo_c in [0, 255] => slot in [0, 511]`, `w in [0, 7]` |
| `g_s[256]` (`uint32_t`) | A (`.bss`, P1/P2) | `0x0FA580` | `1,024` | `0x0FA97F` | `32044..32075` | `i in [0, 255]`; `WRITE_LANE`: `_w in [0, 7], _b in [0, 31]`; tag: `tb in [120, 166]`, stride `4` |
| `g_ws[31][32]` (`uint32_t`) | A (`.bss`, P2a) | `0x0FA980` | `3,968` | `0x0FB8FF` | `32076..32199` | Compile-time constant literal indices `[0..30][0..31]` |
| `g_lane_tid[32]` (`uint32_t`) | A (`.bss`, P1/P2) | `0x0FB900` | `128` | `0x0FB97F` | `32200..32203` | `lane in [0, 31]`, stride `4` |
| `g_lane_ep_lo[32]` (`uint64_t`) | A (`.bss`, P1/P2) | `0x0FB980` | `256` | `0x0FBA7F` | `32204..32211` | `lane in [0, 31]`, stride `8` |
| `g_lane_ep_hi[32]` (`uint64_t`) | A (`.bss`, P1/P2) | `0x0FBA80` | `256` | `0x0FBB7F` | `32212..32219` | `lane in [0, 31]`, stride `8` |
| `g_col_xa[8]` (`uint32_t`) | A (`.bss`, P4) | `0x0FBB80` | `32` | `0x0FBB9F` | `32220..32220` | Fixed `w in [0, 7]`, stride `4` |
| `g_col_xb[8]` (`uint32_t`) | A (`.bss`, P4) | `0x0FBBA0` | `32` | `0x0FBBBF` | `32221..32221` | Fixed `w in [0, 7]`, stride `4` |
| Single Stack Frame (`sha256_r59_find_collision`) | A (stack, P1..P4) | `0x0FBBC0` | `5,888` | `0x0FD2BF` | `32222..32405` | Exact `4,864` B `gcc -fstack-usage` single `static` frame + `1,024` B headroom (`>= 1,024` B); all local arrays statically placed inside |
| Unused Phase-1..4 tail | Unallocated | `0x0FD2C0` | `11,584` | `0x0FFFFF` | `32406..32767` | Never accessed; proves total layout `1,036,992 < 1,048,576` B (`11,584` B = `362` unused words) |

Concrete single-frame stack local sub-layout inside `sha256_r59_find_collision` (`[0x0FBBC0, 0x0FD2C0)`, exact `4,864` B `gcc -fstack-usage` frame in `[0x0FBBC0, 0x0FCEC0)` + `1,024` B headroom `[0x0FCEC0, 0x0FD2C0)` `>= 1,024` B, words `32222..32405`):
- 32-byte-aligned local arrays (`[0x0FBBC0, 0x0FC020)`, `1,120` B): `seed64[4]` `0x0FBBC0` (words `32222..32222`); `s0[8]` `0x0FBBE0` (words `32223..32223`); `x0[8]` `0x0FBC00` (words `32224..32224`); `xnew[8]` `0x0FBC20` (words `32225..32225`); `dpa[8]` `0x0FBC40` (words `32226..32226`); `dpb[8]` `0x0FBC60` (words `32227..32227`); `xa[8]` `0x0FBC80` (words `32228..32228`); `xb[8]` `0x0FBCA0` (words `32229..32229`); `na[8]` `0x0FBCC0` (words `32230..32230`); `nb[8]` `0x0FBCE0` (words `32231..32231`); `cur[8]` `0x0FBD00` (words `32232..32232`); `nxt[8]` `0x0FBD20` (words `32233..32233`); `aout[8]` `0x0FBD40` (words `32234..32234`); `anxt[8]` `0x0FBD60` (words `32235..32235`); `tin[8]` `0x0FBD80` (words `32236..32236`); `tout[8]` `0x0FBDA0` (words `32237..32237`); `step_lo[8]` `0x0FBDC0` (words `32238..32239`); `step_hi[8]` `0x0FBE00` (words `32240..32241`); `cv1[8]` `0x0FBE40` (words `32242..32242`); `cv2a[8]` `0x0FBE60` (words `32243..32243`); `cv2b[8]` `0x0FBE80` (words `32244..32244`); `ha[8]` `0x0FBEA0` (words `32245..32245`); `hb[8]` `0x0FBEC0` (words `32246..32246`); `vcv[8]` `0x0FBEE0` (words `32247..32247`); `vout[8]` `0x0FBF00` (words `32248..32248`); `vW[64]` `0x0FBF20` (words `32249..32256`).
- Remaining scalar locals and compiler spills (`[0x0FC020, 0x0FCEC0)`, `3,744` B; `1,120 + 3,744 = 4,864` B exact). Every indexed local array access stays strictly inside `[0x0FBBC0, 0x0FC01F]` (words `32222..32256 < 2^15`).

Because every addressed-memory access across Phases `P0..P4` targets one of the concrete regions above with its proved index invariant, every runtime byte address lies strictly inside `[0x000000, 0x0FD2BF] subset [0, 2^20)`, every aligned 256-bit word index satisfies `word_idx = byte_addr >> 5 in [0, 32405] subset [0, 2^15 - 1]`, and every 32-bit/64-bit element stays within a single 32-byte word (`lane_bytes = byte_addr & 31`, `lane_bytes + S <= 32`). Thus `load_unsigned(w, 15)` and `store(w, 15)` plus the `24 * K` `*_mem_ctrl` layer sound-bound every addressed access in `gate-ledger.json`.

### 7.2 Phase-by-Phase Gate-Ledger Anchors

- `ANCHOR:P0_PREPROC`: Appendix B deterministic preprocessor (`preproc_m1_s8.c`, `PRE_ROUNDS = 59`) exhaustive `ctr = 0 .. 4,194,303` (`PRE_N = 2^22`, `M_1 = [ctr, 0..0]`) x `512` algebraically optimal `S_8` tuples using branchless macro-inlined `P_CTZ32`/`P_ADD2C`/`P_ADD3C` (zero internal function calls), fully charged unconditionally in Phase 0 (`preprocessing_log2 = 46.337105866750`): `p0_pre_ctr64_add`, `p0_pre_ctr64_cmp`, `p0_pre_add32` (`72,000/ctr`), `p0_pre_xor32` (`36,000/ctr`), `p0_pre_and32` (`48,000/ctr`), `p0_pre_cmp32` (`36,000/ctr`), `p0_pre_sel32` (`16,384/ctr`), `p0_pre_branch` (`34,000/ctr`), all 32-bit C array/ROM/global dereferences mapped in Sec 7.1 (`W[64]`, `P_K[64]`, `P_M[8]`, `P_DG[4]`, `P_IV[8]`, `g_pre_out_*`, all inside words `< 2^15`: `16` init `W[0..15]` + `13*(R-16) <= 624` macro-expanded `P_s0`/`P_s1` schedule + `8` `P_IV` + `2*R <= 128` compression + `9` post-comp `P_IV`/`P_K[0]` + `8` `P_M` + `96` `P_DG`/`P_K[8..9]` + `3,584` `P_K[1..7]` + `13,312` (`512 * 26`) worst-case conditional `g_pre_out_*` writes `<= 17,785/ctr`, billed unconditionally with zero amortization at `20,480/ctr` via `p0_pre_mem_w` `store(32, 15)` over full `1 MiB` domain), AND surrounding address/alignment/lane-selection/mask-merge circuit in `p0_pre_mem_ctrl` (`24 * 20,480 = 491,520 * K` per `ctr`).
- `ANCHOR:P0_SPEC`: Deterministic zero-input Phase-0 handoff and constant-folding specialization pass (Section 2.1 bullet 5) reading the 26 output words `g_pre_out_{ctr, s8[0..7], cv1[0..7], w07[0..7]}` (Sec 7.1 words `139..142`) written by Appendix B (`preproc_m1_s8.c`, zero external/secret input, solely public FIPS 180-4 `IV, K[0..58]`), deriving `M1_CTR_LO`, `K_W07[0..7]`, `(a9_flip, e9_flip, dg9, k10_m, k11_m, C_16..C_23)`, and deterministically folding constant bits into the fixed-template `R8..R11`/`W[16..23]` gates of `SHA256_STEP_K32()` and 32-bit hex literals of `F_Y5_W32()` to emit the fixed `<= 1 MiB` Appendix A binary (`sha256_r59_k32_dp.c`): unconditionally charged via `p0_pre_specialize` (`100,000,000` `neutral_caps: K` primitives = `637,500,000,000` gates covering `<= 10^6` specialization/emission ops with `> 100x` headroom), `p0_pre_spec_mem` (`4,096` `store(32, 15)` accesses over words `<= 511 < 2^15` in Sec 7.1), and `p0_pre_spec_mem_ctrl` (`98,304` = `24 * 4,096` `K` primitives for exact 24x surrounding address/alignment/lane-selection/mask-merge control). Total Phase-0 cost (Appendix B + specialization) gives `preprocessing_log2 = 46.337105866750` (`0.000000000000` bits impact on `time_log2 = 127.637576290826`).
- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(seed64)` (`0` g), unrolled `seed64 -> s0[0..7]`, zero-init (`256` stores) plus `32`-lane macro-inlined `WRITE_LANE` (`32 * 256 = 8,192` RMWs on `g_s[256]`, conservatively upper-bounded at `2` `store(32, 15)` ops per RMW = `16,384`, giving `p1_init_mem_gs = 16,640` `worst_case` `store(32, 15)`), `g_lane_tid/ep_lo/ep_hi` (`p1_init_lane_mem` `96` `store(64, 15)`), local `x0[w]` loads inside `WRITE_LANE` (`p1_init_local_mem` `512` `load_unsigned(32, 15)`), explicit surrounding memory-control circuit for all `17,248` accesses (`p1_mem_ctrl` `413,952` `K`), plus `p1_init_add32`, `p1_init_cmp32`, `p1_init_bit_sel`, and `p1_init_ctrl` (loop/conditional branches only; zero internal function calls).
- `ANCHOR:P2A_STEP`: Hot inner-loop straight-line macro-inlined `SHA256_STEP_K32()` expanded directly inside `sha256_r59_find_collision` on fixed globals `g_s[256]` and `g_ws[31][32]` (`11,658 AND + 4,676 OR + 59,818 XOR = 76,152` 32-lane gates/step across at most `N_STEPS = 10582151623370875506338936985223168000` worst-case steps, since `goto walk_done` may terminate earlier when `S2_CAP`, `R_MAX`, or `MAX_TIDS` hard caps trigger; ZERO function call/return instructions, zero pointer args, compile-time literal indices only).
- `ANCHOR:P2A_S1`: Hot-loop `K = 32, U = 1` Stage-1 `d_1 = 13` zero-bit OR reduction (`12 or[32]`) + `slow = h1 | ep_flag` (`1 or[32]`) = `13 or[32]` (`p2a_s1_or32`), `1` `not_equal[32]` (`p2a_slow_neq32`), and `1` `conditional-branch256` (`p2a_slow_branch`) per step across at most `N_STEPS = 10582151623370875506338936985223168000` worst-case steps (same early `walk_done` exit bound); `oh >> 63` and `oh <<= 1` are compile-time constant shifts (`0` g).
- `ANCHOR:P2A_SUBEP`: 64-step sub-epoch refill (`N_SUB_EP = 165346119115169929786545890394112000` executions): resets `oh = 1ULL` (`0` g), increments `sub_ep` (`p2a_sub_add32` `add[32]`), evaluates `h1 != 0u`, `ep_flag != 0u`, `sub_ep == SUB_EP_MAX` (`p2a_sub_eq32` `3 equal[32]`), and branches (`p2a_sub_branch` `3 conditional-branch256`).
- `ANCHOR:P2A_OUTER`: Outer `2^30`-step epoch boundary (`N_EPOCHS = 9855396694849129306468122625` executions): `g_lane_ep_lo/hi` loaded once per lane (`64` actual reads, conservatively billed at `p2a_out_mem_r64` `160` `load_unsigned(64, 15)` + `p2a_out_mem_w64` `64` `store(64, 15)` over full `1 MiB` domain), explicit surrounding memory-control circuit for all `224` accesses/epoch (`p2a_out_mem_ctrl` `5,376` `K`/epoch), `100 add[64]`, `168 ucmp[64]`, `66 and[64]`, and `104 conditional-branch256`.
- `ANCHOR:P2B_STAGE2`: Stage-2 full DP filter hard-capped at `S2_CAP = 42576625672156256920035566776483840`: entering `if (h1 != 0u)` immediately increments `s2_lo/s2_hi` and tests `if (U128_GE(s2, S2_CAP)) goto walk_done;`, unconditionally bounding Stage-2 body executions by `<= S2_CAP` and outer checks by `<= S2_CAP + 1`: `p2b_s2_or32` (`105 or[32]`), `p2b_s2_and32` (`8 and[32]`), `p2b_s2_neq32` (`3 not_equal[32]` covering `h1 != 0u`, `dp_mask != 0u`, AND the subsequent `ep_flag != 0u` test on `h1`-only slow events), `p2b_s2_cap_add64` (`2`), `p2b_s2_cap_cmp64` (`4`), `p2b_s2_cap_bit64` (`2`), and `p2b_s2_body_branch` (`6 conditional-branch256` covering `if (h1 != 0u)`, `if (U128_GE(s2, S2_CAP))` incl. `||`/`&&` short-circuit, `if (dp_mask != 0u)`, AND the subsequent `if (ep_flag != 0u)` branch on `h1`-only slow events).
- `ANCHOR:P2C_APPEND`: Packed `uint64_t` DP record append (`g_dp[53000]`, `p2c_dp_write` `store(64, 15)`), `tag47` loads `g_s[120..166]` + macro-inlined `WRITE_LANE` RMW on `g_s[256]` (`p2c_gs_rw` `store(32, 15)`), `g_lane_tid/ep_lo/ep_hi` (`p2c_tid_ep_rw` `store(64, 15)`), local `xnew[w]` (`p2c_local_mem` `load_unsigned(32, 15)`), explicit surrounding memory-control circuit for all accesses (`p2c_mem_ctrl` `24 * K`/access), plus `p2c_add32`, `p2c_cmp32`, `p2c_bit_sel`, and `p2c_ctrl_branch` (loop/conditional branches only; zero internal function calls), all hard-capped at `MAX_TIDS = 55048` (billed at `MAX_TIDS + 1`).
- `ANCHOR:P3_HEAPSORT`: Non-recursive inline in-place heapsort (`SIFT_DOWN_DP` directly on `g_dp[0 .. dp_cnt - 1]`) + linear adjacent-tag scan over full `1 MiB` domain (`p3_heap_read` `<= 110 * R_MAX` `load_unsigned(64, 15)`, `p3_heap_write` `<= 74 * R_MAX` `store(64, 15)`, explicit surrounding memory-control circuit for all `184 * R_MAX` accesses in `p3_mem_ctrl` at `24 * K`/access, plus `p3_heap_add32`, `p3_heap_bit64`, `p3_heap_cmp64`, and `p3_heap_branch`; zero internal function calls).
- `ANCHOR:P4_RETRACE`: Single-function zero-call inline macro-expanded scalar `F_Y5_W32` checkpointed retrace (`<= 2 * L_cap` in Phase 4a `for (wi = 0..1)` + `<= 10 * DELTA` in Phase 4b `for (ap = 0..9)` clamped checkpoint advances + `<= 4 * DELTA` in Phase 4c 1-copy lockstep = `184352499962279067079710065421189120` inline macro expansions of `F_Y5_W32` with compile-time literal `K[t]`/`W[0..7]` constants, ZERO internal function calls, ZERO variable array indexing inside `F_Y5_W32`; arithmetic billed via exact `clang -E` counts `p4_w32_add32` `454/step`, `p4_w32_xor32` `572/step` + `32 * DELTA` covering all `8 * 2 * DELTA` Phase-4c lockstep `EQ256` XORs + `13 * 8 = 104` non-lockstep Phase-4a/4b/4c/4d `EQ256` XORs + `2` `START_STATE_W32` XORs, `p4_w32_and32` `94/step`, `p4_lock_sel32` `8/side x 4 * DELTA`; Phase 4a `2^30`-step inner epoch loop and Phase 4c lockstep bitwise/equality/control explicitly partitioned by primitive via `p4_walk_isdp_or32` (`IS_DP_W32` OR reductions, `4 or[32]/step x 2 * L_cap`), `p4_walk_isdp_and32` (`IS_DP_W32` AND masks + Phase-4b `mv & 1u`, `3 and[32]/step x 2 * L_cap`), `p4_eq256_or32` (Phase-4c lockstep `EQ256(na, nb)` `7` OR reductions/iter x `2 * DELTA` + all `13 * 7 = 91` non-lockstep `EQ256` ORs + `80` Phase-4b `c |= bit`, billed `7 * (2 * DELTA) + 256` `or[32]`), `p4_lockstep_eq32` (`IS_DP_W32 == 0u` `2 * L_cap` + Phase-4c `side == 0u` & `EQ256 == 0u` `3 * 2 * DELTA` `equal[32]`), `p4_walk_add32` (`1/step` 4a + `2/expansion = 4/pair` 4c), `p4_walk_cmp32` (`4/step` 4a + `5/expansion = 10/pair` 4c `unsigned_compare[32]`), `p4_walk_branch` (`4/step = 8 * L_cap >= 3/step` 4a covering `for` and `IS_DP_W32` `&&` short-circuit + `6/expansion = 12/pair >= 7/pair` 4c covering outer `while`, `side < 2`, `side == 0u`, and `EQ256`); outer `2 * LCAP_EP` epochs (`8` branches/epoch covering `while`, `U128_GE` short-circuit, `hit_dp`, `dep`, `ck_idx`) + Pass-2 128-bit control (`4` branches/step covering `U128_GE` short-circuit) + `wi`/`ap` dispatch billed via `p4_ep_add64`, `p4_ep_ucmp64`, `p4_ep_bit64`, `p4_ep_branch`) + `g_ckpt[512][8]` (`p4_ckpt_mem` `4,608` `store(32, 15)`), local `step_lo/step_hi[8]` (`p4_local_mem64` `1,024` `store(64, 15)`), output globals `g_col_xa/xb` + all Phase 4d variable-index dispatch/init/copy array transfers (`p4_out_mem` `1,024` `store(32, 15)` covering `352 <= 1,024` accesses), explicit surrounding memory-control circuit for all `6,656` (`4,608 + 1,024 + 1,024`) Phase-4 memory accesses (`p4_mem_ctrl` `159,744` `K`), `p4_out_sel` (`32 select[32]`), and inline Phase 4d 5-compression 3-block verification (`target_compressions = 5`, `p4_verify_eq256` `512 unsigned_compare[32]` covering `vc<5`, `i<16`, `i<8`, `vc==0..3`, `wi<2`, `ap<10`, `b<8`, `bi>0`, and all 13 non-lockstep `EQ256 == 0u` checks `<= 400 <= 512`, with non-lockstep `EQ256` XORs/ORs in `p4_w32_xor32` and `p4_eq256_or32`, `p4_verify_add32` `1,024 add[32]` covering all Phase-4a/4b/4d scalar loop increments/index adds `<= 450 <= 1,024`, `p4_verify_ctrl` `512`; zero internal function calls).

## 8. Non-Circular Preprocessing & Reproducible Verification Experiment

- `experiments/verify_sha256_r59_k32.py` (`experiment:sha256-r59-k32-mask12`): Self-contained `python-message-pairs-v1` script verifying `M_1 = [0x00341052, 0..0] -> CV_1 -> W[0..7] -> S_8`, live symbolic `OptDAG` exact `76,152`-gate (`11,658 AND + 4,676 OR + 59,818 XOR`) count, `1,024/1,024` `K = 32` bitsliced parity vs literal `Y_5*(x)`, `32/32` strict injectivity and explicit `Y_5* <-> S_59` bijection vs complete 3-block SHA-256-59, `128/128` `< 100` comparator parity, inline heapsort load/store bounds, `256` un-amplified `E_cal = 64` 12-bit birthday calibration trials, `256/256` distinct 128-byte 12-bit masked (`0xff0f`) 3-block SHA-256-59 DP-retrace collisions, and 256-bit local avalanche/bit-balance diagnostics.

## Appendix A: Verbatim Freestanding ISO C99 Solver (`sha256_r59_k32_dp.c`)

```c
/* Clean-room freestanding ISO C99 SHA-256 r=59 K=32 U=1 bitsliced Y5* DP collision solver.
 * 3-block ordinary collision M(x) = M1 || W07 || x || PAD3, M1=[0x00341052, 0, ..., 0].
 * Single-function zero-call design (plain_static = 0, static_inline = 0).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define SHA_ROUNDS   59u
#define M1_CTR_LO    0x00341052u
#define R_MAX        53000u
#define MAX_TIDS     55048u
#define DP_D0        112u
#define DP_CMP_BITS  7u
#define DP_T         100u
#define DP_D1        13u
#define SUB_EP_MAX   16777216u
#define N_EPOCHS_LO  0x5CF3BF8000000001ULL
#define N_EPOCHS_HI  0x000000001FD8316DULL
#define S2_CAP_LO    0xB6147AE147F00000ULL
#define S2_CAP_HI    0x000833309147EF67ULL
#define LCAP_EP_LO   0x51EB852000000100ULL
#define LCAP_EP_HI   0x0000000000451EB8ULL
#define DELTA_EP_LO  0xB851EB8520000001ULL
#define DELTA_EP_HI  0x000000000000451EULL
#define DELTA_LO     0x4800000040000000ULL
#define DELTA_HI     0x00001147AE147AE1ULL

static const uint32_t K_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t K_SHA[64] = { 0x428A2F98u, 0x71374491u, 0xB5C0FBCFu, 0xE9B5DBA5u, 0x3956C25Bu, 0x59F111F1u, 0x923F82A4u, 0xAB1C5ED5u, 0xD807AA98u, 0x12835B01u, 0x243185BEu, 0x550C7DC3u, 0x72BE5D74u, 0x80DEB1FEu, 0x9BDC06A7u, 0xC19BF174u, 0xE49B69C1u, 0xEFBE4786u, 0x0FC19DC6u, 0x240CA1CCu, 0x2DE92C6Fu, 0x4A7484AAu, 0x5CB0A9DCu, 0x76F988DAu, 0x983E5152u, 0xA831C66Du, 0xB00327C8u, 0xBF597FC7u, 0xC6E00BF3u, 0xD5A79147u, 0x06CA6351u, 0x14292967u, 0x27B70A85u, 0x2E1B2138u, 0x4D2C6DFCu, 0x53380D13u, 0x650A7354u, 0x766A0ABBu, 0x81C2C92Eu, 0x92722C85u, 0xA2BFE8A1u, 0xA81A664Bu, 0xC24B8B70u, 0xC76C51A3u, 0xD192E819u, 0xD6990624u, 0xF40E3585u, 0x106AA070u, 0x19A4C116u, 0x1E376C08u, 0x2748774Cu, 0x34B0BCB5u, 0x391C0CB3u, 0x4ED8AA4Au, 0x5B9CCA4Fu, 0x682E6FF3u, 0x748F82EEu, 0x78A5636Fu, 0x84C87814u, 0x8CC70208u, 0x90BEFFFAu, 0xA4506CEBu, 0xBEF9A3F7u, 0xC67178F2u };
static const uint32_t K_W07[8] = { 0x24AE7B6Du, 0xAAD2856Bu, 0x4E59D9E7u, 0x1FC33C87u, 0xFEFC6281u, 0x60ABF051u, 0x665C6367u, 0x1F5F28F9u };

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
  { uint32_t _v1=S1B(X0,0u); uint32_t _v2,_v3; HA(X1[0],_v1,_v2,_v3); E2[0]=_v2; uint32_t _v4=S1B(X0,1u); uint32_t _v5,_v6; FA(_v3,X1[1],_v4,_v5,_v6); E2[1]=_v5; uint32_t _v7=S1B(X0,2u); uint32_t _v8,_v9; FA(_v6,X1[2],_v7,_v8,_v9); E2[2]=_v8; uint32_t _v10=S1B(X0,3u); uint32_t _v11,_v12; FA(_v9,X1[3],_v10,_v11,_v12); E2[3]=_v11; uint32_t _v13=S1B(X0,4u); uint32_t _v14,_v15; FA(_v12,X1[4],_v13,_v14,_v15); E2[4]=_v14; uint32_t _v16=S1B(X0,5u); uint32_t _v17,_v18; FA(_v15,X1[5],_v16,_v17,_v18); E2[5]=_v17; uint32_t _v19=(~S1B(X0,6u)); uint32_t _v20,_v21; FA(_v18,X1[6],_v19,_v20,_v21); E2[6]=_v20; uint32_t _v22=S1B(X0,7u); uint32_t _v23,_v24; FA(_v21,X1[7],_v22,_v23,_v24); E2[7]=_v23; uint32_t _v25=S1B(X0,8u); uint32_t _v26,_v27; FA(_v24,X1[8],_v25,_v26,_v27); E2[8]=_v26; uint32_t _v28=S1B(X0,9u); uint32_t _v29,_v30; FA(_v27,X1[9],_v28,_v29,_v30); E2[9]=_v29; uint32_t _v31=S1B(X0,10u); uint32_t _v32,_v33; FA(_v30,X1[10],_v31,_v32,_v33); E2[10]=_v32; uint32_t _v34=S1B(X0,11u); uint32_t _v35,_v36; FA(_v33,X1[11],_v34,_v35,_v36); E2[11]=_v35; uint32_t _v37=S1B(X0,12u); uint32_t _v38,_v39; FA(_v36,X1[12],_v37,_v38,_v39); E2[12]=_v38; uint32_t _v40=S1B(X0,13u); uint32_t _v41,_v42; FA(_v39,X1[13],_v40,_v41,_v42); E2[13]=_v41; uint32_t _v43=S1B(X0,14u); uint32_t _v44,_v45; FA(_v42,X1[14],_v43,_v44,_v45); E2[14]=_v44; uint32_t _v46=S1B(X0,15u); uint32_t _v47,_v48; FA(_v45,X1[15],_v46,_v47,_v48); E2[15]=_v47; uint32_t _v49=S1B(X0,16u); uint32_t _v50,_v51; FA(_v48,X1[16],_v49,_v50,_v51); E2[16]=_v50; uint32_t _v52=S1B(X0,17u); uint32_t _v53,_v54; FA(_v51,X1[17],_v52,_v53,_v54); E2[17]=_v53; uint32_t _v55=S1B(X0,18u); uint32_t _v56,_v57; FA(_v54,X1[18],_v55,_v56,_v57); E2[18]=_v56; uint32_t _v58=S1B(X0,19u); uint32_t _v59,_v60; FA(_v57,X1[19],_v58,_v59,_v60); E2[19]=_v59; uint32_t _v61=(~S1B(X0,20u)); uint32_t _v62,_v63; FA(_v60,X1[20],_v61,_v62,_v63); E2[20]=_v62; uint32_t _v64=S1B(X0,21u); uint32_t _v65,_v66; FA(_v63,X1[21],_v64,_v65,_v66); E2[21]=_v65; uint32_t _v67=S1B(X0,22u); uint32_t _v68,_v69; FA(_v66,X1[22],_v67,_v68,_v69); E2[22]=_v68; uint32_t _v70=S1B(X0,23u); uint32_t _v71,_v72; FA(_v69,X1[23],_v70,_v71,_v72); E2[23]=_v71; uint32_t _v73=S1B(X0,24u); uint32_t _v74,_v75; FA(_v72,X1[24],_v73,_v74,_v75); E2[24]=_v74; uint32_t _v76=(~S1B(X0,25u)); uint32_t _v77,_v78; FA(_v75,X1[25],_v76,_v77,_v78); E2[25]=_v77; uint32_t _v79=S1B(X0,26u); uint32_t _v80,_v81; FA(_v78,X1[26],_v79,_v80,_v81); E2[26]=_v80; uint32_t _v82=S1B(X0,27u); uint32_t _v83,_v84; FA(_v81,X1[27],_v82,_v83,_v84); E2[27]=_v83; uint32_t _v85=S1B(X0,28u); uint32_t _v86,_v87; FA(_v84,X1[28],_v85,_v86,_v87); E2[28]=_v86; uint32_t _v88=S1B(X0,29u); uint32_t _v89,_v90; FA(_v87,X1[29],_v88,_v89,_v90); E2[29]=_v89; uint32_t _v91=S1B(X0,30u); uint32_t _v92,_v93; PFA30(_v90,X1[30],_v91,_v92,_v93); E2[30]=_v92; E2[31]=(S1B(X0,31u))^(X1[31])^(_v93); } \
  { uint32_t _v1=(S0W8T[0]^X0[22]); uint32_t _v2,_v3; HA(_v1,E2[0],_v2,_v3); A2[0]=_v2; uint32_t _v4=(S0W8T[1]^X0[23]); uint32_t _v5,_v6; FA(_v3,_v4,E2[1],_v5,_v6); A2[1]=_v5; uint32_t _v7=(S0W8T[2]^X0[24]); uint32_t _v8,_v9; FA(_v6,_v7,E2[2],_v8,_v9); A2[2]=_v8; uint32_t _v10=(S0W8T[3]^X0[25]); uint32_t _v11,_v12; FA(_v9,_v10,E2[3],_v11,_v12); A2[3]=_v11; uint32_t _v13=(S0W8T[4]^X0[26]); uint32_t _v14,_v15; FA(_v12,_v13,E2[4],_v14,_v15); A2[4]=_v14; uint32_t _v16=(S0W8T[5]^X0[27]); uint32_t _v17,_v18; FA(_v15,_v16,E2[5],_v17,_v18); A2[5]=_v17; uint32_t _v19=(S0W8T[6]^X0[28]); uint32_t _v20,_v21; FA(_v18,_v19,E2[6],_v20,_v21); A2[6]=_v20; uint32_t _v22=(S0W8T[7]^X0[29]); uint32_t _v23,_v24; FA(_v21,_v22,E2[7],_v23,_v24); A2[7]=_v23; uint32_t _v25=(S0W8T[8]^X0[30]); uint32_t _v26,_v27; FA(_v24,_v25,E2[8],_v26,_v27); A2[8]=_v26; uint32_t _v28=(S0W8T[9]^X0[31]); uint32_t _v29,_v30; FA(_v27,_v28,E2[9],_v29,_v30); A2[9]=_v29; uint32_t _v31=(S0W8T[10]^X0[0]); uint32_t _v32,_v33; FA(_v30,_v31,E2[10],_v32,_v33); A2[10]=_v32; uint32_t _v34=(S0W8T[11]^X0[1]); uint32_t _v35,_v36; FA(_v33,_v34,E2[11],_v35,_v36); A2[11]=_v35; uint32_t _v37=(S0W8T[12]^X0[2]); uint32_t _v38,_v39; FA(_v36,_v37,E2[12],_v38,_v39); A2[12]=_v38; uint32_t _v40=(S0W8T[13]^X0[3]); uint32_t _v41,_v42; FA(_v39,_v40,E2[13],_v41,_v42); A2[13]=_v41; uint32_t _v43=(S0W8T[14]^X0[4]); uint32_t _v44,_v45; FA(_v42,_v43,E2[14],_v44,_v45); A2[14]=_v44; uint32_t _v46=(S0W8T[15]^X0[5]); uint32_t _v47,_v48; FA(_v45,_v46,E2[15],_v47,_v48); A2[15]=_v47; uint32_t _v49=(S0W8T[16]^X0[6]); uint32_t _v50,_v51; FA(_v48,_v49,E2[16],_v50,_v51); A2[16]=_v50; uint32_t _v52=(S0W8T[17]^X0[7]); uint32_t _v53,_v54; FA(_v51,_v52,E2[17],_v53,_v54); A2[17]=_v53; uint32_t _v55=(S0W8T[18]^X0[8]); uint32_t _v56,_v57; FA(_v54,_v55,E2[18],_v56,_v57); A2[18]=_v56; uint32_t _v58=(S0W8T[19]^X0[9]); uint32_t _v59,_v60; FA(_v57,_v58,E2[19],_v59,_v60); A2[19]=_v59; uint32_t _v61=(S0W8T[20]^X0[10]); uint32_t _v62,_v63; FA(_v60,_v61,E2[20],_v62,_v63); A2[20]=_v62; uint32_t _v64=(S0W8T[21]^X0[11]); uint32_t _v65,_v66; FA(_v63,_v64,E2[21],_v65,_v66); A2[21]=_v65; uint32_t _v67=(S0W8T[22]^X0[12]); uint32_t _v68,_v69; FA(_v66,_v67,E2[22],_v68,_v69); A2[22]=_v68; uint32_t _v70=(S0W8T[23]^X0[13]); uint32_t _v71,_v72; FA(_v69,_v70,E2[23],_v71,_v72); A2[23]=_v71; uint32_t _v73=(S0W8T[24]^X0[14]); uint32_t _v74,_v75; FA(_v72,_v73,E2[24],_v74,_v75); A2[24]=_v74; uint32_t _v76=(S0W8T[25]^X0[15]); uint32_t _v77,_v78; FA(_v75,_v76,E2[25],_v77,_v78); A2[25]=_v77; uint32_t _v79=(S0W8T[26]^X0[16]); uint32_t _v80,_v81; FA(_v78,_v79,E2[26],_v80,_v81); A2[26]=_v80; uint32_t _v82=(S0W8T[27]^X0[17]); uint32_t _v83,_v84; FA(_v81,_v82,E2[27],_v83,_v84); A2[27]=_v83; uint32_t _v85=(S0W8T[28]^X0[18]); uint32_t _v86,_v87; FA(_v84,_v85,E2[28],_v86,_v87); A2[28]=_v86; uint32_t _v88=(S0W8T[29]^X0[19]); uint32_t _v89,_v90; FA(_v87,_v88,E2[29],_v89,_v90); A2[29]=_v89; uint32_t _v91=(S0W8T[30]^X0[20]); uint32_t _v92,_v93; FA(_v90,_v91,E2[30],_v92,_v93); A2[30]=_v92; A2[31]=~((E2[31])^((S0W8T[31]^X0[21]))^(_v93)); } \
  { uint32_t _v1=S1B(E2,0u); uint32_t _v2=((~E2[0])|X0[0]); uint32_t _v3,_v5,_v4; PFA(X2[0],_v2,_v1,_v3,_v5,_v4); E3[0]=_v3; uint32_t _v6=S1B(E2,1u); uint32_t _v7=((~E2[1])|X0[1]); uint32_t _v8=(X2[1])^(_v7); uint32_t _v9,_v11,_v10; MDFA(_v6,X2[1],_v8,_v5,_v4,_v9,_v11,_v10); E3[1]=_v9; uint32_t _v12=S1B(E2,2u); uint32_t _v13=(E2[2]&X0[2]); uint32_t _v14=(X2[2])^(_v13); uint32_t _v15,_v17,_v16; MDFA(_v12,X2[2],_v14,_v11,_v10,_v15,_v17,_v16); E3[2]=_v15; uint32_t _v18=S1B(E2,3u); uint32_t _v19=(E2[3]&X0[3]); uint32_t _v20=(X2[3])^(_v19); uint32_t _v21,_v23,_v22; MDFA(_v18,X2[3],_v20,_v17,_v16,_v21,_v23,_v22); E3[3]=_v21; uint32_t _v24=S1B(E2,4u); uint32_t _v25=(E2[4]&X0[4]); uint32_t _v26=(X2[4])^(_v25); uint32_t _v27,_v29,_v28; MDFA(_v24,X2[4],_v26,_v23,_v22,_v27,_v29,_v28); E3[4]=_v27; uint32_t _v30=S1B(E2,5u); uint32_t _v31=(E2[5]&X0[5]); uint32_t _v32=(X2[5])^(_v31); uint32_t _v33,_v35,_v34; MDFA(_v30,X2[5],_v32,_v29,_v28,_v33,_v35,_v34); E3[5]=_v33; uint32_t _v36=S1B(E2,6u); uint32_t _v37=((~E2[6])|X0[6]); uint32_t _v38=(X2[6])^(_v37); uint32_t _v39,_v41,_v40; MDFA(_v36,X2[6],_v38,_v35,_v34,_v39,_v41,_v40); E3[6]=_v39; uint32_t _v42=S1B(E2,7u); uint32_t _v43=(E2[7]&X0[7]); uint32_t _v44=(X2[7])^(_v43); uint32_t _v45,_v47,_v46; MDFA(_v42,X2[7],_v44,_v41,_v40,_v45,_v47,_v46); E3[7]=_v45; uint32_t _v48=S1B(E2,8u); uint32_t _v49=(E2[8]&X0[8]); uint32_t _v50=(X2[8])^(_v49); uint32_t _v51,_v53,_v52; MDFA(_v48,X2[8],_v50,_v47,_v46,_v51,_v53,_v52); E3[8]=_v51; uint32_t _v54=S1B(E2,9u); uint32_t _v55=((~E2[9])|X0[9]); uint32_t _v56=(X2[9])^(_v55); uint32_t _v57,_v59,_v58; MDFA(_v54,X2[9],_v56,_v53,_v52,_v57,_v59,_v58); E3[9]=_v57; uint32_t _v60=S1B(E2,10u); uint32_t _v61=(E2[10]&X0[10]); uint32_t _v62=(X2[10])^(_v61); uint32_t _v63,_v65,_v64; MDFA(_v60,X2[10],_v62,_v59,_v58,_v63,_v65,_v64); E3[10]=_v63; uint32_t _v66=S1B(E2,11u); uint32_t _v67=((~E2[11])|X0[11]); uint32_t _v68=(X2[11])^(_v67); uint32_t _v69,_v71,_v70; MDFA(_v66,X2[11],_v68,_v65,_v64,_v69,_v71,_v70); E3[11]=_v69; uint32_t _v72=S1B(E2,12u); uint32_t _v73=((~E2[12])|X0[12]); uint32_t _v74=(X2[12])^(_v73); uint32_t _v75,_v77,_v76; MDFA(_v72,X2[12],_v74,_v71,_v70,_v75,_v77,_v76); E3[12]=_v75; uint32_t _v78=S1B(E2,13u); uint32_t _v79=((~E2[13])|X0[13]); uint32_t _v80=(X2[13])^(_v79); uint32_t _v81,_v83,_v82; MDFA(_v78,X2[13],_v80,_v77,_v76,_v81,_v83,_v82); E3[13]=_v81; uint32_t _v84=S1B(E2,14u); uint32_t _v85=((~E2[14])|X0[14]); uint32_t _v86=(X2[14])^(_v85); uint32_t _v87,_v89,_v88; MDFA(_v84,X2[14],_v86,_v83,_v82,_v87,_v89,_v88); E3[14]=_v87; uint32_t _v90=S1B(E2,15u); uint32_t _v91=(E2[15]&X0[15]); uint32_t _v92=(X2[15])^(_v91); uint32_t _v93,_v95,_v94; MDFA(_v90,X2[15],_v92,_v89,_v88,_v93,_v95,_v94); E3[15]=_v93; uint32_t _v96=S1B(E2,16u); uint32_t _v97=(E2[16]&X0[16]); uint32_t _v98=(X2[16])^(_v97); uint32_t _v99,_v101,_v100; MDFA(_v96,X2[16],_v98,_v95,_v94,_v99,_v101,_v100); E3[16]=_v99; uint32_t _v102=S1B(E2,17u); uint32_t _v103=((~E2[17])|X0[17]); uint32_t _v104=(X2[17])^(_v103); uint32_t _v105,_v107,_v106; MDFA(_v102,X2[17],_v104,_v101,_v100,_v105,_v107,_v106); E3[17]=_v105; uint32_t _v108=S1B(E2,18u); uint32_t _v109=((~E2[18])|X0[18]); uint32_t _v110=(X2[18])^(_v109); uint32_t _v111,_v113,_v112; MDFA(_v108,X2[18],_v110,_v107,_v106,_v111,_v113,_v112); E3[18]=_v111; uint32_t _v114=S1B(E2,19u); uint32_t _v115=((~E2[19])|X0[19]); uint32_t _v116=(X2[19])^(_v115); uint32_t _v117,_v119,_v118; MDFA(_v114,X2[19],_v116,_v113,_v112,_v117,_v119,_v118); E3[19]=_v117; uint32_t _v120=S1B(E2,20u); uint32_t _v121=(E2[20]&X0[20]); uint32_t _v122=(X2[20])^(_v121); uint32_t _v123,_v125,_v124; MDFA(_v120,X2[20],_v122,_v119,_v118,_v123,_v125,_v124); E3[20]=_v123; uint32_t _v126=S1B(E2,21u); uint32_t _v127=(E2[21]&X0[21]); uint32_t _v128=(X2[21])^(_v127); uint32_t _v129,_v131,_v130; MDFA(_v126,X2[21],_v128,_v125,_v124,_v129,_v131,_v130); E3[21]=_v129; uint32_t _v132=S1B(E2,22u); uint32_t _v133=((~E2[22])|X0[22]); uint32_t _v134=(X2[22])^(_v133); uint32_t _v135,_v137,_v136; MDFA(_v132,X2[22],_v134,_v131,_v130,_v135,_v137,_v136); E3[22]=_v135; uint32_t _v138=S1B(E2,23u); uint32_t _v139=((~E2[23])|X0[23]); uint32_t _v140=(X2[23])^(_v139); uint32_t _v141,_v143,_v142; MDFA(_v138,X2[23],_v140,_v137,_v136,_v141,_v143,_v142); E3[23]=_v141; uint32_t _v144=S1B(E2,24u); uint32_t _v145=((~E2[24])|X0[24]); uint32_t _v146=(X2[24])^(_v145); uint32_t _v147,_v149,_v148; MDFA(_v144,X2[24],_v146,_v143,_v142,_v147,_v149,_v148); E3[24]=_v147; uint32_t _v150=S1B(E2,25u); uint32_t _v151=((~E2[25])|X0[25]); uint32_t _v152=(X2[25])^(_v151); uint32_t _v153,_v155,_v154; MDFA(_v150,X2[25],_v152,_v149,_v148,_v153,_v155,_v154); E3[25]=_v153; uint32_t _v156=S1B(E2,26u); uint32_t _v157=(E2[26]&X0[26]); uint32_t _v158=(X2[26])^(_v157); uint32_t _v159,_v161,_v160; MDFA(_v156,X2[26],_v158,_v155,_v154,_v159,_v161,_v160); E3[26]=_v159; uint32_t _v162=S1B(E2,27u); uint32_t _v163=((~E2[27])|X0[27]); uint32_t _v164=(X2[27])^(_v163); uint32_t _v165,_v167,_v166; MDFA(_v162,X2[27],_v164,_v161,_v160,_v165,_v167,_v166); E3[27]=_v165; uint32_t _v168=S1B(E2,28u); uint32_t _v169=((~E2[28])|X0[28]); uint32_t _v170=(X2[28])^(_v169); uint32_t _v171,_v173,_v172; MDFA(_v168,X2[28],_v170,_v167,_v166,_v171,_v173,_v172); E3[28]=_v171; uint32_t _v174=S1B(E2,29u); uint32_t _v175=(E2[29]&X0[29]); uint32_t _v176=(X2[29])^(_v175); uint32_t _v177,_v179,_v178; MDFA(_v174,X2[29],_v176,_v173,_v172,_v177,_v179,_v178); E3[29]=_v177; uint32_t _v180=S1B(E2,30u); uint32_t _v181=((~E2[30])|X0[30]); uint32_t _v182=(X2[30])^(_v181); uint32_t _v183,_v184; MDFA_30(_v180,X2[30],_v182,_v179,_v178,_v183,_v184); E3[30]=_v183; E3[31]=~((S1B(E2,31u))^((E2[31]&(~X0[31])))^(X2[31])^(_v184)); } \
  AB0[0]=A2[0]^X0[0]; AB0[1]=A2[1]^X0[1]; AB0[2]=A2[2]^X0[2]; AB0[3]=A2[3]^X0[3]; AB0[4]=A2[4]^X0[4]; AB0[5]=A2[5]^X0[5]; AB0[6]=A2[6]^X0[6]; AB0[7]=A2[7]^X0[7]; AB0[8]=A2[8]^X0[8]; AB0[9]=A2[9]^X0[9]; AB0[10]=A2[10]^X0[10]; AB0[11]=A2[11]^X0[11]; AB0[12]=A2[12]^X0[12]; AB0[13]=A2[13]^X0[13]; AB0[14]=A2[14]^X0[14]; AB0[15]=A2[15]^X0[15]; AB0[16]=A2[16]^X0[16]; AB0[17]=A2[17]^X0[17]; AB0[18]=A2[18]^X0[18]; AB0[19]=A2[19]^X0[19]; AB0[20]=A2[20]^X0[20]; AB0[21]=A2[21]^X0[21]; AB0[22]=A2[22]^X0[22]; AB0[23]=A2[23]^X0[23]; AB0[24]=A2[24]^X0[24]; AB0[25]=A2[25]^X0[25]; AB0[26]=A2[26]^X0[26]; AB0[27]=A2[27]^X0[27]; AB0[28]=A2[28]^X0[28]; AB0[29]=A2[29]^X0[29]; AB0[30]=A2[30]^X0[30]; AB0[31]=A2[31]^X0[31]; \
  { uint32_t _v1=S0B(A2,0u); uint32_t _v2=(A2[0]&X0[0]); uint32_t _v3,_v4; FA(_v2,_v1,E3[0],_v3,_v4); A3[0]=_v3; uint32_t _v5=S0B(A2,1u); uint32_t _v6=(A2[1]&X0[1]); uint32_t _v7,_v8; HA(_v4,_v6,_v7,_v8); uint32_t _v9,_v10; FA(_v7,_v5,E3[1],_v9,_v10); A3[1]=_v9; uint32_t _v11=S0B(A2,2u); uint32_t _v12=(A2[2]&X0[2]); uint32_t _v13=(_v10)^(_v8); uint32_t _v14=(_v12)^(_v11); uint32_t _v15,_v17,_v16; MDFA(E3[2],_v12,_v14,_v10,_v13,_v15,_v17,_v16); A3[2]=_v15; uint32_t _v18=S0B(A2,3u); uint32_t _v19=(A2[3]&X0[3]); uint32_t _v20=(_v19)^(_v18); uint32_t _v21,_v23,_v22; MDFA(E3[3],_v19,_v20,_v17,_v16,_v21,_v23,_v22); A3[3]=_v21; uint32_t _v24=S0B(A2,4u); uint32_t _v25=(A2[4]&X0[4]); uint32_t _v26=(_v25)^(_v24); uint32_t _v27,_v29,_v28; MDFA(E3[4],_v25,_v26,_v23,_v22,_v27,_v29,_v28); A3[4]=_v27; uint32_t _v30=S0B(A2,5u); uint32_t _v31=(A2[5]&X0[5]); uint32_t _v32=(_v31)^(_v30); uint32_t _v33,_v35,_v34; MDFA(E3[5],_v31,_v32,_v29,_v28,_v33,_v35,_v34); A3[5]=_v33; uint32_t _v36=S0B(A2,6u); uint32_t _v37=(A2[6]&X0[6]); uint32_t _v38=(_v37)^(_v36); uint32_t _v39,_v41,_v40; MDFA(E3[6],_v37,_v38,_v35,_v34,_v39,_v41,_v40); A3[6]=_v39; uint32_t _v42=S0B(A2,7u); uint32_t _v43=(A2[7]&X0[7]); uint32_t _v44=(_v43)^(_v42); uint32_t _v45,_v47,_v46; MDFA(E3[7],_v43,_v44,_v41,_v40,_v45,_v47,_v46); A3[7]=_v45; uint32_t _v48=S0B(A2,8u); uint32_t _v49=(A2[8]&X0[8]); uint32_t _v50=(_v49)^(_v48); uint32_t _v51,_v53,_v52; MDFA(E3[8],_v49,_v50,_v47,_v46,_v51,_v53,_v52); A3[8]=_v51; uint32_t _v54=S0B(A2,9u); uint32_t _v55=(A2[9]&X0[9]); uint32_t _v56=(_v55)^(_v54); uint32_t _v57,_v59,_v58; MDFA(E3[9],_v55,_v56,_v53,_v52,_v57,_v59,_v58); A3[9]=_v57; uint32_t _v60=S0B(A2,10u); uint32_t _v61=(A2[10]&X0[10]); uint32_t _v62=(_v61)^(_v60); uint32_t _v63,_v65,_v64; MDFA(E3[10],_v61,_v62,_v59,_v58,_v63,_v65,_v64); A3[10]=_v63; uint32_t _v66=S0B(A2,11u); uint32_t _v67=(A2[11]&X0[11]); uint32_t _v68=(_v67)^(_v66); uint32_t _v69,_v71,_v70; MDFA(E3[11],_v67,_v68,_v65,_v64,_v69,_v71,_v70); A3[11]=_v69; uint32_t _v72=S0B(A2,12u); uint32_t _v73=(A2[12]&X0[12]); uint32_t _v74=(_v73)^(_v72); uint32_t _v75,_v77,_v76; MDFA(E3[12],_v73,_v74,_v71,_v70,_v75,_v77,_v76); A3[12]=_v75; uint32_t _v78=S0B(A2,13u); uint32_t _v79=(A2[13]&X0[13]); uint32_t _v80=(_v79)^(_v78); uint32_t _v81,_v83,_v82; MDFA(E3[13],_v79,_v80,_v77,_v76,_v81,_v83,_v82); A3[13]=_v81; uint32_t _v84=S0B(A2,14u); uint32_t _v85=(A2[14]&X0[14]); uint32_t _v86=(_v85)^(_v84); uint32_t _v87,_v89,_v88; MDFA(E3[14],_v85,_v86,_v83,_v82,_v87,_v89,_v88); A3[14]=_v87; uint32_t _v90=S0B(A2,15u); uint32_t _v91=(A2[15]&X0[15]); uint32_t _v92=(_v91)^(_v90); uint32_t _v93,_v95,_v94; MDFA(E3[15],_v91,_v92,_v89,_v88,_v93,_v95,_v94); A3[15]=_v93; uint32_t _v96=S0B(A2,16u); uint32_t _v97=(A2[16]&X0[16]); uint32_t _v98=(_v97)^(_v96); uint32_t _v99,_v101,_v100; MDFA(E3[16],_v97,_v98,_v95,_v94,_v99,_v101,_v100); A3[16]=_v99; uint32_t _v102=S0B(A2,17u); uint32_t _v103=(A2[17]&X0[17]); uint32_t _v104=(_v103)^(_v102); uint32_t _v105,_v107,_v106; MDFA(E3[17],_v103,_v104,_v101,_v100,_v105,_v107,_v106); A3[17]=_v105; uint32_t _v108=S0B(A2,18u); uint32_t _v109=(A2[18]&X0[18]); uint32_t _v110=(_v109)^(_v108); uint32_t _v111,_v113,_v112; MDFA(E3[18],_v109,_v110,_v107,_v106,_v111,_v113,_v112); A3[18]=_v111; uint32_t _v114=S0B(A2,19u); uint32_t _v115=(A2[19]&X0[19]); uint32_t _v116=(_v115)^(_v114); uint32_t _v117,_v119,_v118; MDFA(E3[19],_v115,_v116,_v113,_v112,_v117,_v119,_v118); A3[19]=_v117; uint32_t _v120=S0B(A2,20u); uint32_t _v121=(A2[20]&X0[20]); uint32_t _v122=(_v121)^(_v120); uint32_t _v123,_v125,_v124; MDFA(E3[20],_v121,_v122,_v119,_v118,_v123,_v125,_v124); A3[20]=_v123; uint32_t _v126=S0B(A2,21u); uint32_t _v127=(A2[21]&X0[21]); uint32_t _v128=(_v127)^(_v126); uint32_t _v129,_v131,_v130; MDFA(E3[21],_v127,_v128,_v125,_v124,_v129,_v131,_v130); A3[21]=_v129; uint32_t _v132=S0B(A2,22u); uint32_t _v133=(A2[22]&X0[22]); uint32_t _v134=(_v133)^(_v132); uint32_t _v135,_v137,_v136; MDFA(E3[22],_v133,_v134,_v131,_v130,_v135,_v137,_v136); A3[22]=_v135; uint32_t _v138=S0B(A2,23u); uint32_t _v139=(A2[23]&X0[23]); uint32_t _v140=(_v139)^(_v138); uint32_t _v141,_v143,_v142; MDFA(E3[23],_v139,_v140,_v137,_v136,_v141,_v143,_v142); A3[23]=_v141; uint32_t _v144=S0B(A2,24u); uint32_t _v145=(A2[24]&X0[24]); uint32_t _v146=(_v145)^(_v144); uint32_t _v147,_v149,_v148; MDFA(E3[24],_v145,_v146,_v143,_v142,_v147,_v149,_v148); A3[24]=_v147; uint32_t _v150=S0B(A2,25u); uint32_t _v151=(A2[25]&X0[25]); uint32_t _v152=(_v151)^(_v150); uint32_t _v153,_v155,_v154; MDFA(E3[25],_v151,_v152,_v149,_v148,_v153,_v155,_v154); A3[25]=_v153; uint32_t _v156=S0B(A2,26u); uint32_t _v157=(A2[26]&X0[26]); uint32_t _v158=(_v157)^(_v156); uint32_t _v159,_v161,_v160; MDFA(E3[26],_v157,_v158,_v155,_v154,_v159,_v161,_v160); A3[26]=_v159; uint32_t _v162=S0B(A2,27u); uint32_t _v163=(A2[27]&X0[27]); uint32_t _v164=(_v163)^(_v162); uint32_t _v165,_v167,_v166; MDFA(E3[27],_v163,_v164,_v161,_v160,_v165,_v167,_v166); A3[27]=_v165; uint32_t _v168=S0B(A2,28u); uint32_t _v169=(A2[28]&X0[28]); uint32_t _v170=(_v169)^(_v168); uint32_t _v171,_v173,_v172; MDFA(E3[28],_v169,_v170,_v167,_v166,_v171,_v173,_v172); A3[28]=_v171; uint32_t _v174=S0B(A2,29u); uint32_t _v175=(A2[29]&X0[29]); uint32_t _v176=(_v175)^(_v174); uint32_t _v177,_v179,_v178; MDFA(E3[29],_v175,_v176,_v173,_v172,_v177,_v179,_v178); A3[29]=_v177; uint32_t _v180=S0B(A2,30u); uint32_t _v181=(A2[30]&X0[30]); uint32_t _v182=(_v181)^(_v180); uint32_t _v183,_v184; MDFA_30(E3[30],_v181,_v182,_v179,_v178,_v183,_v184); A3[30]=_v183; A3[31]=(E3[31])^(S0B(A2,31u))^((A2[31]|X0[31]))^(_v184); } \
  E3[31]=~E3[31]; \
  FG1[0]=E2[0]^X0[0]; FG1[1]=E2[1]^X0[1]; FG1[2]=E2[2]^X0[2]; FG1[3]=E2[3]^X0[3]; FG1[4]=E2[4]^X0[4]; FG1[5]=E2[5]^X0[5]; FG1[6]=E2[6]^X0[6]; FG1[7]=E2[7]^X0[7]; FG1[8]=E2[8]^X0[8]; FG1[9]=E2[9]^X0[9]; FG1[10]=E2[10]^X0[10]; FG1[11]=E2[11]^X0[11]; FG1[12]=E2[12]^X0[12]; FG1[13]=E2[13]^X0[13]; FG1[14]=E2[14]^X0[14]; FG1[15]=E2[15]^X0[15]; FG1[16]=E2[16]^X0[16]; FG1[17]=E2[17]^X0[17]; FG1[18]=E2[18]^X0[18]; FG1[19]=E2[19]^X0[19]; FG1[20]=E2[20]^X0[20]; FG1[21]=E2[21]^X0[21]; FG1[22]=E2[22]^X0[22]; FG1[23]=E2[23]^X0[23]; FG1[24]=E2[24]^X0[24]; FG1[25]=E2[25]^X0[25]; FG1[26]=E2[26]^X0[26]; FG1[27]=E2[27]^X0[27]; FG1[28]=E2[28]^X0[28]; FG1[29]=E2[29]^X0[29]; FG1[30]=E2[30]^X0[30]; FG1[31]=E2[31]^(~X0[31]); \
  { uint32_t _v1=S1B(E3,0u); uint32_t _v2=(X0[0]^(E3[0]&FG1[0])); uint32_t _v3,_v4; FA(X3[0],_v2,_v1,_v3,_v4); E0[0]=_v3; uint32_t _v5=S1B(E3,1u); uint32_t _v6=(X0[1]^(E3[1]&FG1[1])); uint32_t _v7,_v8; HA1(_v4,X3[1],_v7,_v8); uint32_t _v9,_v10; FA(_v7,_v6,_v5,_v9,_v10); E0[1]=_v9; uint32_t _v11=S1B(E3,2u); uint32_t _v12=(X0[2]^(E3[2]&FG1[2])); uint32_t _v13,_v15,_v14; PFA(_v10,_v8,X3[2],_v13,_v15,_v14); uint32_t _v16,_v17; FA(_v13,_v12,_v11,_v16,_v17); E0[2]=_v16; uint32_t _v18=S1B(E3,3u); uint32_t _v19=(X0[3]^(E3[3]&FG1[3])); uint32_t _v20=(_v17)^(X3[3]); uint32_t _v21,_v22; HA(_v19,_v18,_v21,_v22); uint32_t _v23,_v25,_v24; MDFA(_v21,_v17,_v20,_v15,_v14,_v23,_v25,_v24); E0[3]=_v23; uint32_t _v26=S1B(E3,4u); uint32_t _v27=(X0[4]^(E3[4]&FG1[4])); uint32_t _v28=(_v22)^(X3[4]); uint32_t _v29,_v30; HA(_v27,_v26,_v29,_v30); uint32_t _v31,_v33,_v32; MDFA(_v29,_v22,_v28,_v25,_v24,_v31,_v33,_v32); E0[4]=_v31; uint32_t _v34=S1B(E3,5u); uint32_t _v35=(X0[5]^(E3[5]&FG1[5])); uint32_t _v36=(_v30)^(X3[5]); uint32_t _v37,_v38; HA(_v35,_v34,_v37,_v38); uint32_t _v39,_v41,_v40; MDFA(_v37,_v30,_v36,_v33,_v32,_v39,_v41,_v40); E0[5]=_v39; uint32_t _v42=S1B(E3,6u); uint32_t _v43=(X0[6]^(E3[6]&FG1[6])); uint32_t _v44=(_v38)^(X3[6]); uint32_t _v45,_v46; HA(_v43,_v42,_v45,_v46); uint32_t _v47,_v49,_v48; MDFA(_v45,_v38,_v44,_v41,_v40,_v47,_v49,_v48); E0[6]=_v47; uint32_t _v50=S1B(E3,7u); uint32_t _v51=(X0[7]^(E3[7]&FG1[7])); uint32_t _v52=(_v46)^(X3[7]); uint32_t _v53,_v54; HA(_v51,_v50,_v53,_v54); uint32_t _v55,_v57,_v56; MDFA(_v53,_v46,_v52,_v49,_v48,_v55,_v57,_v56); E0[7]=_v55; uint32_t _v58=S1B(E3,8u); uint32_t _v59=(X0[8]^(E3[8]&FG1[8])); uint32_t _v60=(_v54)^(X3[8]); uint32_t _v61,_v62; HA(_v59,_v58,_v61,_v62); uint32_t _v63,_v65,_v64; MDFA(_v61,_v54,_v60,_v57,_v56,_v63,_v65,_v64); E0[8]=_v63; uint32_t _v66=S1B(E3,9u); uint32_t _v67=(X0[9]^(E3[9]&FG1[9])); uint32_t _v68=(_v62)^(X3[9]); uint32_t _v69,_v70; HA(_v67,_v66,_v69,_v70); uint32_t _v71,_v73,_v72; MDFA(_v69,_v62,_v68,_v65,_v64,_v71,_v73,_v72); E0[9]=_v71; uint32_t _v74=S1B(E3,10u); uint32_t _v75=(X0[10]^(E3[10]&FG1[10])); uint32_t _v76=(_v70)^(X3[10]); uint32_t _v77,_v78; HA(_v75,_v74,_v77,_v78); uint32_t _v79,_v81,_v80; MDFA(_v77,_v70,_v76,_v73,_v72,_v79,_v81,_v80); E0[10]=_v79; uint32_t _v82=S1B(E3,11u); uint32_t _v83=(X0[11]^(E3[11]&FG1[11])); uint32_t _v84=(_v78)^(X3[11]); uint32_t _v85,_v86; HA1(_v83,_v82,_v85,_v86); uint32_t _v87,_v89,_v88; MDFA(_v85,_v78,_v84,_v81,_v80,_v87,_v89,_v88); E0[11]=_v87; uint32_t _v90=S1B(E3,12u); uint32_t _v91=(X0[12]^(E3[12]&FG1[12])); uint32_t _v92=(_v86)^(X3[12]); uint32_t _v93,_v94; HA1(_v91,_v90,_v93,_v94); uint32_t _v95,_v97,_v96; MDFA(_v93,_v86,_v92,_v89,_v88,_v95,_v97,_v96); E0[12]=_v95; uint32_t _v98=S1B(E3,13u); uint32_t _v99=(X0[13]^(E3[13]&FG1[13])); uint32_t _v100=(_v94)^(X3[13]); uint32_t _v101,_v102; HA1(_v99,_v98,_v101,_v102); uint32_t _v103,_v105,_v104; MDFA(_v101,_v94,_v100,_v97,_v96,_v103,_v105,_v104); E0[13]=_v103; uint32_t _v106=S1B(E3,14u); uint32_t _v107=(X0[14]^(E3[14]&FG1[14])); uint32_t _v108=(_v102)^(X3[14]); uint32_t _v109,_v110; HA1(_v107,_v106,_v109,_v110); uint32_t _v111,_v113,_v112; MDFA(_v109,_v102,_v108,_v105,_v104,_v111,_v113,_v112); E0[14]=_v111; uint32_t _v114=S1B(E3,15u); uint32_t _v115=(X0[15]^(E3[15]&FG1[15])); uint32_t _v116=(_v110)^(X3[15]); uint32_t _v117,_v118; HA1(_v115,_v114,_v117,_v118); uint32_t _v119,_v121,_v120; MDFA(_v117,_v110,_v116,_v113,_v112,_v119,_v121,_v120); E0[15]=_v119; uint32_t _v122=S1B(E3,16u); uint32_t _v123=(X0[16]^(E3[16]&FG1[16])); uint32_t _v124=(_v118)^(X3[16]); uint32_t _v125,_v126; HA(_v123,_v122,_v125,_v126); uint32_t _v127,_v129,_v128; MDFA(_v125,_v118,_v124,_v121,_v120,_v127,_v129,_v128); E0[16]=_v127; uint32_t _v130=S1B(E3,17u); uint32_t _v131=(X0[17]^(E3[17]&FG1[17])); uint32_t _v132=(_v126)^(X3[17]); uint32_t _v133,_v134; HA1(_v131,_v130,_v133,_v134); uint32_t _v135,_v137,_v136; MDFA(_v133,_v126,_v132,_v129,_v128,_v135,_v137,_v136); E0[17]=_v135; uint32_t _v138=S1B(E3,18u); uint32_t _v139=(X0[18]^(E3[18]&FG1[18])); uint32_t _v140=(_v134)^(X3[18]); uint32_t _v141,_v142; HA(_v139,_v138,_v141,_v142); uint32_t _v143,_v145,_v144; MDFA(_v141,_v134,_v140,_v137,_v136,_v143,_v145,_v144); E0[18]=_v143; uint32_t _v146=S1B(E3,19u); uint32_t _v147=(X0[19]^(E3[19]&FG1[19])); uint32_t _v148=(_v142)^(X3[19]); uint32_t _v149,_v150; HA1(_v147,_v146,_v149,_v150); uint32_t _v151,_v153,_v152; MDFA(_v149,_v142,_v148,_v145,_v144,_v151,_v153,_v152); E0[19]=_v151; uint32_t _v154=S1B(E3,20u); uint32_t _v155=(X0[20]^(E3[20]&FG1[20])); uint32_t _v156=(_v150)^(X3[20]); uint32_t _v157,_v158; HA1(_v155,_v154,_v157,_v158); uint32_t _v159,_v161,_v160; MDFA(_v157,_v150,_v156,_v153,_v152,_v159,_v161,_v160); E0[20]=_v159; uint32_t _v162=S1B(E3,21u); uint32_t _v163=(X0[21]^(E3[21]&FG1[21])); uint32_t _v164=(_v158)^(X3[21]); uint32_t _v165,_v166; HA(_v163,_v162,_v165,_v166); uint32_t _v167,_v169,_v168; MDFA(_v165,_v158,_v164,_v161,_v160,_v167,_v169,_v168); E0[21]=_v167; uint32_t _v170=S1B(E3,22u); uint32_t _v171=(X0[22]^(E3[22]&FG1[22])); uint32_t _v172=(_v166)^(X3[22]); uint32_t _v173,_v174; HA1(_v171,_v170,_v173,_v174); uint32_t _v175,_v177,_v176; MDFA(_v173,_v166,_v172,_v169,_v168,_v175,_v177,_v176); E0[22]=_v175; uint32_t _v178=S1B(E3,23u); uint32_t _v179=(X0[23]^(E3[23]&FG1[23])); uint32_t _v180=(_v174)^(X3[23]); uint32_t _v181,_v182; HA1(_v179,_v178,_v181,_v182); uint32_t _v183,_v185,_v184; MDFA(_v181,_v174,_v180,_v177,_v176,_v183,_v185,_v184); E0[23]=_v183; uint32_t _v186=S1B(E3,24u); uint32_t _v187=(X0[24]^(E3[24]&FG1[24])); uint32_t _v188=(_v182)^(X3[24]); uint32_t _v189,_v190; HA(_v187,_v186,_v189,_v190); uint32_t _v191,_v193,_v192; MDFA(_v189,_v182,_v188,_v185,_v184,_v191,_v193,_v192); E0[24]=_v191; uint32_t _v194=S1B(E3,25u); uint32_t _v195=(X0[25]^(E3[25]&FG1[25])); uint32_t _v196=(_v190)^(X3[25]); uint32_t _v197,_v198; HA(_v195,_v194,_v197,_v198); uint32_t _v199,_v201,_v200; MDFA(_v197,_v190,_v196,_v193,_v192,_v199,_v201,_v200); E0[25]=_v199; uint32_t _v202=S1B(E3,26u); uint32_t _v203=(X0[26]^(E3[26]&FG1[26])); uint32_t _v204=(_v198)^(X3[26]); uint32_t _v205,_v206; HA(_v203,_v202,_v205,_v206); uint32_t _v207,_v209,_v208; MDFA(_v205,_v198,_v204,_v201,_v200,_v207,_v209,_v208); E0[26]=_v207; uint32_t _v210=S1B(E3,27u); uint32_t _v211=(X0[27]^(E3[27]&FG1[27])); uint32_t _v212=(_v206)^(X3[27]); uint32_t _v213,_v214; HA(_v211,_v210,_v213,_v214); uint32_t _v215,_v217,_v216; MDFA(_v213,_v206,_v212,_v209,_v208,_v215,_v217,_v216); E0[27]=_v215; uint32_t _v218=S1B(E3,28u); uint32_t _v219=(X0[28]^(E3[28]&FG1[28])); uint32_t _v220=(_v214)^(X3[28]); uint32_t _v221,_v222; HA1(_v219,_v218,_v221,_v222); uint32_t _v223,_v225,_v224; MDFA(_v221,_v214,_v220,_v217,_v216,_v223,_v225,_v224); E0[28]=_v223; uint32_t _v226=S1B(E3,29u); uint32_t _v227=(X0[29]^(E3[29]&FG1[29])); uint32_t _v228=(_v222)^(X3[29]); uint32_t _v229,_v230; HA1(_v227,_v226,_v229,_v230); uint32_t _v231,_v233,_v232; MDFA(_v229,_v222,_v228,_v225,_v224,_v231,_v233,_v232); E0[29]=_v231; uint32_t _v234=S1B(E3,30u); uint32_t _v235=(X0[30]^(E3[30]&FG1[30])); uint32_t _v236=(_v230)^(X3[30]); uint32_t _v237,_v238; HA(_v235,_v234,_v237,_v238); uint32_t _v239,_v240; MDFA_30(_v237,_v230,_v236,_v233,_v232,_v239,_v240); E0[30]=_v239; E0[31]=~((S1B(E3,31u))^(((~X0[31])^(E3[31]&FG1[31])))^(X3[31])^(_v238)^(_v240)); } \
  ADD3_MAJ(A0,E0,A3,A2,AB1,AB0); \
  E0[31]=~E0[31]; \
  X0[31]=~X0[31]; \
  T1_RUN(T1A,E0,E3,E2,X0,FG0,FG1,X4,00,10,A1,B0,C1,C1,C1,C0,C1,C0,C1,C1,C1,C0,C1,C0,C0,C1,C1,C1,C1,C1,C0,C1,C0,C1,C0,C0,C1,C1,E1,30); \
  X0[31]=~X0[31]; \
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
  { uint32_t _v1=s1B_L(X6,0u); uint32_t _v2,_v3; HA(_v1,X1[0],_v2,_v3); W0[0]=_v2; uint32_t _v4=s1B_L(X6,1u); uint32_t _v5,_v6; FA(_v3,_v4,X1[1],_v5,_v6); W0[1]=_v5; uint32_t _v7=s1B_L(X6,2u); uint32_t _v8,_v9; FA(_v6,_v7,X1[2],_v8,_v9); W0[2]=_v8; uint32_t _v10=s1B_L(X6,3u); uint32_t _v11,_v12; FA(_v9,_v10,X1[3],_v11,_v12); W0[3]=_v11; uint32_t _v13=s1B_L(X6,4u); uint32_t _v14,_v15; FA(_v12,_v13,X1[4],_v14,_v15); W0[4]=_v14; uint32_t _v16=s1B_L(X6,5u); uint32_t _v17,_v18; FA(_v15,_v16,X1[5],_v17,_v18); W0[5]=_v17; uint32_t _v19=s1B_L(X6,6u); uint32_t _v20,_v21; FA(_v18,_v19,X1[6],_v20,_v21); W0[6]=_v20; uint32_t _v22=s1B_L(X6,7u); uint32_t _v23,_v25,_v24; PFA(_v21,_v22,X1[7],_v23,_v25,_v24); W0[7]=_v23; uint32_t _v26=s1B_L(X6,8u); uint32_t _v27,_v28; ST0(_v25,_v24,_v27,_v28); uint32_t _v29,_v30; FA(_v27,_v26,X1[8],_v29,_v30); W0[8]=_v29; uint32_t _v31=s1B_L(X6,9u); uint32_t _v32,_v33; HA1(_v30,_v28,_v32,_v33); uint32_t _v34,_v35; FA(_v32,_v31,X1[9],_v34,_v35); W0[9]=_v34; uint32_t _v36=s1B_L(X6,10u); uint32_t _v37,_v38; HA(_v35,_v33,_v37,_v38); uint32_t _v39,_v40; FA(_v37,_v36,X1[10],_v39,_v40); W0[10]=_v39; uint32_t _v41=s1B_L(X6,11u); uint32_t _v42,_v43; HA1(_v40,_v38,_v42,_v43); uint32_t _v44,_v45; FA(_v42,_v41,X1[11],_v44,_v45); W0[11]=_v44; uint32_t _v46=s1B_L(X6,12u); uint32_t _v47,_v48; HA1(_v45,_v43,_v47,_v48); uint32_t _v49,_v50; FA(_v47,_v46,X1[12],_v49,_v50); W0[12]=_v49; uint32_t _v51=s1B_L(X6,13u); uint32_t _v52,_v53; HA(_v50,_v48,_v52,_v53); uint32_t _v54,_v55; FA(_v52,_v51,X1[13],_v54,_v55); W0[13]=_v54; uint32_t _v56=s1B_L(X6,14u); uint32_t _v57,_v58; HA(_v55,_v53,_v57,_v58); uint32_t _v59,_v60; FA(_v57,_v56,X1[14],_v59,_v60); W0[14]=_v59; uint32_t _v61=s1B_L(X6,15u); uint32_t _v62,_v63; HA1(_v60,_v58,_v62,_v63); uint32_t _v64,_v65; FA(_v62,_v61,X1[15],_v64,_v65); W0[15]=_v64; uint32_t _v66=s1B_L(X6,16u); uint32_t _v67,_v68; HA1(_v65,_v63,_v67,_v68); uint32_t _v69,_v70; FA(_v67,_v66,X1[16],_v69,_v70); W0[16]=_v69; uint32_t _v71=s1B_L(X6,17u); uint32_t _v72,_v73; HA1(_v70,_v68,_v72,_v73); uint32_t _v74,_v75; FA(_v72,_v71,X1[17],_v74,_v75); W0[17]=_v74; uint32_t _v76=s1B_L(X6,18u); uint32_t _v77,_v78; HA(_v75,_v73,_v77,_v78); uint32_t _v79,_v80; FA(_v77,_v76,X1[18],_v79,_v80); W0[18]=_v79; uint32_t _v81=s1B_L(X6,19u); uint32_t _v82,_v83; HA(_v80,_v78,_v82,_v83); uint32_t _v84,_v85; FA(_v82,_v81,X1[19],_v84,_v85); W0[19]=_v84; uint32_t _v86=s1B_L(X6,20u); uint32_t _v87,_v88; HA(_v85,_v83,_v87,_v88); uint32_t _v89,_v90; FA(_v87,_v86,X1[20],_v89,_v90); W0[20]=_v89; uint32_t _v91=s1B_L(X6,21u); uint32_t _v92,_v93; HA(_v90,_v88,_v92,_v93); uint32_t _v94,_v95; FA(_v92,_v91,X1[21],_v94,_v95); W0[21]=_v94; uint32_t _v96=s1B_H(X6,22u); uint32_t _v97,_v98; HA(_v95,_v93,_v97,_v98); uint32_t _v99,_v100; FA(_v97,_v96,X1[22],_v99,_v100); W0[22]=_v99; uint32_t _v101=s1B_H(X6,23u); uint32_t _v102,_v103; HA(_v100,_v98,_v102,_v103); uint32_t _v104,_v105; FA(_v102,_v101,X1[23],_v104,_v105); W0[23]=_v104; uint32_t _v106=s1B_H(X6,24u); uint32_t _v107,_v108; HA(_v105,_v103,_v107,_v108); uint32_t _v109,_v110; FA(_v107,_v106,X1[24],_v109,_v110); W0[24]=_v109; uint32_t _v111=s1B_H(X6,25u); uint32_t _v112,_v113; HA(_v110,_v108,_v112,_v113); uint32_t _v114,_v115; FA(_v112,_v111,X1[25],_v114,_v115); W0[25]=_v114; uint32_t _v116=s1B_H(X6,26u); uint32_t _v117,_v118; HA(_v115,_v113,_v117,_v118); uint32_t _v119,_v120; FA(_v117,_v116,X1[26],_v119,_v120); W0[26]=_v119; uint32_t _v121=s1B_H(X6,27u); uint32_t _v122,_v123; HA1(_v120,_v118,_v122,_v123); uint32_t _v124,_v125; FA(_v122,_v121,X1[27],_v124,_v125); W0[27]=_v124; uint32_t _v126=s1B_H(X6,28u); uint32_t _v127,_v128; HA(_v125,_v123,_v127,_v128); uint32_t _v129,_v130; FA(_v127,_v126,X1[28],_v129,_v130); W0[28]=_v129; uint32_t _v131=s1B_H(X6,29u); uint32_t _v132,_v133; HA(_v130,_v128,_v132,_v133); uint32_t _v134,_v135; FA(_v132,_v131,X1[29],_v134,_v135); W0[29]=_v134; uint32_t _v136=s1B_H(X6,30u); uint32_t _v137=(_v135)^(_v133); uint32_t _v138=(_v136)^(X1[30]); uint32_t _v139,_v140; MDFA0_30(_v136,_v138,_v135,_v137,_v139,_v140); W0[30]=_v139; W0[31]=~((X1[31])^(s1B_H(X6,31u))^(_v140)); } \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W0,01,10,A0,A0,A0,A0,A1,B1,C1,C0,C0,C1,C0,C1,C1,C0,C1,C1,C0,C1,C1,C0,C0,C1,C0,C0,C1,C0,C0,C1,E1,31); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  { uint32_t _v1=s1B_L(X7,0u); uint32_t _v2,_v3; HA(_v1,X2[0],_v2,_v3); W1[0]=_v2; uint32_t _v4=s1B_L(X7,1u); uint32_t _v5,_v6; FA(_v3,_v4,X2[1],_v5,_v6); W1[1]=_v5; uint32_t _v7=s1B_L(X7,2u); uint32_t _v8,_v10,_v9; PFA(_v6,_v7,X2[2],_v8,_v10,_v9); W1[2]=_v8; uint32_t _v11=s1B_L(X7,3u); uint32_t _v12,_v13; ST0(_v10,_v9,_v12,_v13); uint32_t _v14,_v15; FA(_v12,_v11,X2[3],_v14,_v15); W1[3]=_v14; uint32_t _v16=s1B_L(X7,4u); uint32_t _v17,_v18; HA(_v15,_v13,_v17,_v18); uint32_t _v19,_v20; FA(_v17,_v16,X2[4],_v19,_v20); W1[4]=_v19; uint32_t _v21=s1B_L(X7,5u); uint32_t _v22,_v23; HA(_v20,_v18,_v22,_v23); uint32_t _v24,_v25; FA(_v22,_v21,X2[5],_v24,_v25); W1[5]=_v24; uint32_t _v26=s1B_L(X7,6u); uint32_t _v27,_v28; HA(_v25,_v23,_v27,_v28); uint32_t _v29,_v30; FA(_v27,_v26,X2[6],_v29,_v30); W1[6]=_v29; uint32_t _v31=s1B_L(X7,7u); uint32_t _v32,_v33; HA1(_v30,_v28,_v32,_v33); uint32_t _v34,_v35; FA(_v32,_v31,X2[7],_v34,_v35); W1[7]=_v34; uint32_t _v36=s1B_L(X7,8u); uint32_t _v37,_v38; HA(_v35,_v33,_v37,_v38); uint32_t _v39,_v40; FA(_v37,_v36,X2[8],_v39,_v40); W1[8]=_v39; uint32_t _v41=s1B_L(X7,9u); uint32_t _v42,_v43; HA(_v40,_v38,_v42,_v43); uint32_t _v44,_v45; FA(_v42,_v41,X2[9],_v44,_v45); W1[9]=_v44; uint32_t _v46=s1B_L(X7,10u); uint32_t _v47,_v48; HA(_v45,_v43,_v47,_v48); uint32_t _v49,_v50; FA(_v47,_v46,X2[10],_v49,_v50); W1[10]=_v49; uint32_t _v51=s1B_L(X7,11u); uint32_t _v52,_v53; HA(_v50,_v48,_v52,_v53); uint32_t _v54,_v55; FA(_v52,_v51,X2[11],_v54,_v55); W1[11]=_v54; uint32_t _v56=s1B_L(X7,12u); uint32_t _v57,_v58; HA(_v55,_v53,_v57,_v58); uint32_t _v59,_v60; FA(_v57,_v56,X2[12],_v59,_v60); W1[12]=_v59; uint32_t _v61=s1B_L(X7,13u); uint32_t _v62,_v63; HA1(_v60,_v58,_v62,_v63); uint32_t _v64,_v65; FA(_v62,_v61,X2[13],_v64,_v65); W1[13]=_v64; uint32_t _v66=s1B_L(X7,14u); uint32_t _v67,_v68; HA1(_v65,_v63,_v67,_v68); uint32_t _v69,_v70; FA(_v67,_v66,X2[14],_v69,_v70); W1[14]=_v69; uint32_t _v71=s1B_L(X7,15u); uint32_t _v72,_v73; HA1(_v70,_v68,_v72,_v73); uint32_t _v74,_v75; FA(_v72,_v71,X2[15],_v74,_v75); W1[15]=_v74; uint32_t _v76=s1B_L(X7,16u); uint32_t _v77,_v78; HA(_v75,_v73,_v77,_v78); uint32_t _v79,_v80; FA(_v77,_v76,X2[16],_v79,_v80); W1[16]=_v79; uint32_t _v81=s1B_L(X7,17u); uint32_t _v82,_v83; HA(_v80,_v78,_v82,_v83); uint32_t _v84,_v85; FA(_v82,_v81,X2[17],_v84,_v85); W1[17]=_v84; uint32_t _v86=s1B_L(X7,18u); uint32_t _v87,_v88; HA(_v85,_v83,_v87,_v88); uint32_t _v89,_v90; FA(_v87,_v86,X2[18],_v89,_v90); W1[18]=_v89; uint32_t _v91=s1B_L(X7,19u); uint32_t _v92,_v93; HA(_v90,_v88,_v92,_v93); uint32_t _v94,_v95; FA(_v92,_v91,X2[19],_v94,_v95); W1[19]=_v94; uint32_t _v96=s1B_L(X7,20u); uint32_t _v97,_v98; HA(_v95,_v93,_v97,_v98); uint32_t _v99,_v100; FA(_v97,_v96,X2[20],_v99,_v100); W1[20]=_v99; uint32_t _v101=s1B_L(X7,21u); uint32_t _v102,_v103; HA(_v100,_v98,_v102,_v103); uint32_t _v104,_v105; FA(_v102,_v101,X2[21],_v104,_v105); W1[21]=_v104; uint32_t _v106=s1B_H(X7,22u); uint32_t _v107,_v108; HA(_v105,_v103,_v107,_v108); uint32_t _v109,_v110; FA(_v107,_v106,X2[22],_v109,_v110); W1[22]=_v109; uint32_t _v111=s1B_H(X7,23u); uint32_t _v112,_v113; HA(_v110,_v108,_v112,_v113); uint32_t _v114,_v115; FA(_v112,_v111,X2[23],_v114,_v115); W1[23]=_v114; uint32_t _v116=s1B_H(X7,24u); uint32_t _v117,_v118; HA(_v115,_v113,_v117,_v118); uint32_t _v119,_v120; FA(_v117,_v116,X2[24],_v119,_v120); W1[24]=_v119; uint32_t _v121=s1B_H(X7,25u); uint32_t _v122,_v123; HA(_v120,_v118,_v122,_v123); uint32_t _v124,_v125; FA(_v122,_v121,X2[25],_v124,_v125); W1[25]=_v124; uint32_t _v126=s1B_H(X7,26u); uint32_t _v127,_v128; HA1(_v125,_v123,_v127,_v128); uint32_t _v129,_v130; FA(_v127,_v126,X2[26],_v129,_v130); W1[26]=_v129; uint32_t _v131=s1B_H(X7,27u); uint32_t _v132,_v133; HA1(_v130,_v128,_v132,_v133); uint32_t _v134,_v135; FA(_v132,_v131,X2[27],_v134,_v135); W1[27]=_v134; uint32_t _v136=s1B_H(X7,28u); uint32_t _v137,_v138; HA1(_v135,_v133,_v137,_v138); uint32_t _v139,_v140; FA(_v137,_v136,X2[28],_v139,_v140); W1[28]=_v139; uint32_t _v141=s1B_H(X7,29u); uint32_t _v142,_v143; HA(_v140,_v138,_v142,_v143); uint32_t _v144,_v145; FA(_v142,_v141,X2[29],_v144,_v145); W1[29]=_v144; uint32_t _v146=s1B_H(X7,30u); uint32_t _v147,_v148; HA(_v145,_v143,_v147,_v148); uint32_t _v149,_v150; PFA30(_v147,_v146,X2[30],_v149,_v150); W1[30]=_v149; W1[31]=(X2[31])^(s1B_H(X7,31u))^(_v148)^(_v150); } \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W1,00,11,A1,B0,C0,C0,C0,C1,C1,C1,C1,C0,C0,C0,C1,C0,C0,C1,C1,C1,C1,C1,C0,C1,C1,C1,C1,C1,C0,C1,E1,31); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  { uint32_t _v1=s1B_L(W0,0u); uint32_t _v2,_v3; HA(_v1,X3[0],_v2,_v3); W2[0]=_v2; uint32_t _v4=s1B_L(W0,1u); uint32_t _v5,_v6; FA(_v3,_v4,X3[1],_v5,_v6); W2[1]=_v5; uint32_t _v7=s1B_L(W0,2u); uint32_t _v8,_v9; FA(_v6,_v7,X3[2],_v8,_v9); W2[2]=_v8; uint32_t _v10=s1B_L(W0,3u); uint32_t _v11,_v12; FA(_v9,_v10,X3[3],_v11,_v12); W2[3]=_v11; uint32_t _v13=s1B_L(W0,4u); uint32_t _v14,_v15; FA(_v12,_v13,X3[4],_v14,_v15); W2[4]=_v14; uint32_t _v16=s1B_L(W0,5u); uint32_t _v17,_v18; FA(_v15,_v16,X3[5],_v17,_v18); W2[5]=_v17; uint32_t _v19=s1B_L(W0,6u); uint32_t _v20,_v21; FA(_v18,_v19,X3[6],_v20,_v21); W2[6]=_v20; uint32_t _v22=s1B_L(W0,7u); uint32_t _v23,_v24; FA(_v21,_v22,X3[7],_v23,_v24); W2[7]=_v23; uint32_t _v25=s1B_L(W0,8u); uint32_t _v26,_v27; FA(_v24,_v25,X3[8],_v26,_v27); W2[8]=_v26; uint32_t _v28=s1B_L(W0,9u); uint32_t _v29,_v30; FA(_v27,_v28,X3[9],_v29,_v30); W2[9]=_v29; uint32_t _v31=s1B_L(W0,10u); uint32_t _v32,_v33; FA(_v30,_v31,X3[10],_v32,_v33); W2[10]=_v32; uint32_t _v34=s1B_L(W0,11u); uint32_t _v35,_v36; FA(_v33,_v34,X3[11],_v35,_v36); W2[11]=_v35; uint32_t _v37=s1B_L(W0,12u); uint32_t _v38,_v39; FA(_v36,_v37,X3[12],_v38,_v39); W2[12]=_v38; uint32_t _v40=s1B_L(W0,13u); uint32_t _v41,_v42; FA(_v39,_v40,X3[13],_v41,_v42); W2[13]=_v41; uint32_t _v43=s1B_L(W0,14u); uint32_t _v44,_v45; FA(_v42,_v43,X3[14],_v44,_v45); W2[14]=_v44; uint32_t _v46=s1B_L(W0,15u); uint32_t _v47,_v48; FA(_v45,_v46,X3[15],_v47,_v48); W2[15]=_v47; uint32_t _v49=s1B_L(W0,16u); uint32_t _v50,_v51; FA(_v48,_v49,X3[16],_v50,_v51); W2[16]=_v50; uint32_t _v52=s1B_L(W0,17u); uint32_t _v53,_v54; FA(_v51,_v52,X3[17],_v53,_v54); W2[17]=_v53; uint32_t _v55=s1B_L(W0,18u); uint32_t _v56,_v57; FA(_v54,_v55,X3[18],_v56,_v57); W2[18]=_v56; uint32_t _v58=s1B_L(W0,19u); uint32_t _v59,_v60; FA(_v57,_v58,X3[19],_v59,_v60); W2[19]=_v59; uint32_t _v61=s1B_L(W0,20u); uint32_t _v62,_v63; FA(_v60,_v61,X3[20],_v62,_v63); W2[20]=_v62; uint32_t _v64=s1B_L(W0,21u); uint32_t _v65,_v66; FA(_v63,_v64,X3[21],_v65,_v66); W2[21]=_v65; uint32_t _v67=s1B_H(W0,22u); uint32_t _v68,_v70,_v69; PFA(_v66,_v67,X3[22],_v68,_v70,_v69); W2[22]=_v68; uint32_t _v71=s1B_H(W0,23u); uint32_t _v72,_v73; ST0(_v70,_v69,_v72,_v73); uint32_t _v74,_v75; FA(_v72,_v71,X3[23],_v74,_v75); W2[23]=_v74; uint32_t _v76=s1B_H(W0,24u); uint32_t _v77,_v78; HA1(_v75,_v73,_v77,_v78); uint32_t _v79,_v80; FA(_v77,_v76,X3[24],_v79,_v80); W2[24]=_v79; uint32_t _v81=s1B_H(W0,25u); uint32_t _v82,_v83; HA(_v80,_v78,_v82,_v83); uint32_t _v84,_v85; FA(_v82,_v81,X3[25],_v84,_v85); W2[25]=_v84; uint32_t _v86=s1B_H(W0,26u); uint32_t _v87,_v88; HA(_v85,_v83,_v87,_v88); uint32_t _v89,_v90; FA(_v87,_v86,X3[26],_v89,_v90); W2[26]=_v89; uint32_t _v91=s1B_H(W0,27u); uint32_t _v92,_v93; HA(_v90,_v88,_v92,_v93); uint32_t _v94,_v95; FA(_v92,_v91,X3[27],_v94,_v95); W2[27]=_v94; uint32_t _v96=s1B_H(W0,28u); uint32_t _v97,_v98; HA1(_v95,_v93,_v97,_v98); uint32_t _v99,_v100; FA(_v97,_v96,X3[28],_v99,_v100); W2[28]=_v99; uint32_t _v101=s1B_H(W0,29u); uint32_t _v102,_v103; HA(_v100,_v98,_v102,_v103); uint32_t _v104,_v105; FA(_v102,_v101,X3[29],_v104,_v105); W2[29]=_v104; uint32_t _v106=s1B_H(W0,30u); uint32_t _v107=(_v105)^(_v103); uint32_t _v108=(_v106)^(X3[30]); uint32_t _v109,_v110; MDFA0_30(_v106,_v108,_v105,_v107,_v109,_v110); W2[30]=_v109; W2[31]=(X3[31])^(s1B_H(W0,31u))^(_v110); } \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W2,00,11,A1,B0,C0,C0,C1,C1,C1,C0,C1,C1,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,C1,C1,C1,C1,C1,C1,C0,C0,E0,20); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  { uint32_t _v1=s1B_L(W1,0u); uint32_t _v2,_v3; HA1(_v1,X4[0],_v2,_v3); W3[0]=_v2; uint32_t _v4=s1B_L(W1,1u); uint32_t _v5,_v6; FA(_v3,_v4,X4[1],_v5,_v6); W3[1]=_v5; uint32_t _v7=s1B_L(W1,2u); uint32_t _v8,_v9; FA(_v6,_v7,X4[2],_v8,_v9); W3[2]=_v8; uint32_t _v10=s1B_L(W1,3u); uint32_t _v11,_v12; FA(_v9,_v10,X4[3],_v11,_v12); W3[3]=_v11; uint32_t _v13=s1B_L(W1,4u); uint32_t _v14,_v16,_v15; PFA(_v12,_v13,X4[4],_v14,_v16,_v15); W3[4]=_v14; uint32_t _v17=s1B_L(W1,5u); uint32_t _v18,_v19; ST1(_v16,_v15,_v18,_v19); uint32_t _v20,_v21; FA(_v18,_v17,X4[5],_v20,_v21); W3[5]=_v20; uint32_t _v22=s1B_L(W1,6u); uint32_t _v23,_v24; HA(_v21,_v19,_v23,_v24); uint32_t _v25,_v26; FA(_v23,_v22,X4[6],_v25,_v26); W3[6]=_v25; uint32_t _v27=s1B_L(W1,7u); uint32_t _v28,_v29; HA1(_v26,_v24,_v28,_v29); uint32_t _v30,_v31; FA(_v28,_v27,X4[7],_v30,_v31); W3[7]=_v30; uint32_t _v32=s1B_L(W1,8u); uint32_t _v33,_v34; HA1(_v31,_v29,_v33,_v34); uint32_t _v35,_v36; FA(_v33,_v32,X4[8],_v35,_v36); W3[8]=_v35; uint32_t _v37=s1B_L(W1,9u); uint32_t _v38,_v39; HA1(_v36,_v34,_v38,_v39); uint32_t _v40,_v41; FA(_v38,_v37,X4[9],_v40,_v41); W3[9]=_v40; uint32_t _v42=s1B_L(W1,10u); uint32_t _v43,_v44; HA1(_v41,_v39,_v43,_v44); uint32_t _v45,_v46; FA(_v43,_v42,X4[10],_v45,_v46); W3[10]=_v45; uint32_t _v47=s1B_L(W1,11u); uint32_t _v48,_v49; HA(_v46,_v44,_v48,_v49); uint32_t _v50,_v51; FA(_v48,_v47,X4[11],_v50,_v51); W3[11]=_v50; uint32_t _v52=s1B_L(W1,12u); uint32_t _v53,_v54; HA(_v51,_v49,_v53,_v54); uint32_t _v55,_v56; FA(_v53,_v52,X4[12],_v55,_v56); W3[12]=_v55; uint32_t _v57=s1B_L(W1,13u); uint32_t _v58,_v59; HA(_v56,_v54,_v58,_v59); uint32_t _v60,_v61; FA(_v58,_v57,X4[13],_v60,_v61); W3[13]=_v60; uint32_t _v62=s1B_L(W1,14u); uint32_t _v63,_v64; HA1(_v61,_v59,_v63,_v64); uint32_t _v65,_v66; FA(_v63,_v62,X4[14],_v65,_v66); W3[14]=_v65; uint32_t _v67=s1B_L(W1,15u); uint32_t _v68,_v69; HA(_v66,_v64,_v68,_v69); uint32_t _v70,_v71; FA(_v68,_v67,X4[15],_v70,_v71); W3[15]=_v70; uint32_t _v72=s1B_L(W1,16u); uint32_t _v73,_v74; HA1(_v71,_v69,_v73,_v74); uint32_t _v75,_v76; FA(_v73,_v72,X4[16],_v75,_v76); W3[16]=_v75; uint32_t _v77=s1B_L(W1,17u); uint32_t _v78,_v79; HA(_v76,_v74,_v78,_v79); uint32_t _v80,_v81; FA(_v78,_v77,X4[17],_v80,_v81); W3[17]=_v80; uint32_t _v82=s1B_L(W1,18u); uint32_t _v83,_v84; HA1(_v81,_v79,_v83,_v84); uint32_t _v85,_v86; FA(_v83,_v82,X4[18],_v85,_v86); W3[18]=_v85; uint32_t _v87=s1B_L(W1,19u); uint32_t _v88,_v89; HA(_v86,_v84,_v88,_v89); uint32_t _v90,_v91; FA(_v88,_v87,X4[19],_v90,_v91); W3[19]=_v90; uint32_t _v92=s1B_L(W1,20u); uint32_t _v93,_v94; HA(_v91,_v89,_v93,_v94); uint32_t _v95,_v96; FA(_v93,_v92,X4[20],_v95,_v96); W3[20]=_v95; uint32_t _v97=s1B_L(W1,21u); uint32_t _v98,_v99; HA(_v96,_v94,_v98,_v99); uint32_t _v100,_v101; FA(_v98,_v97,X4[21],_v100,_v101); W3[21]=_v100; uint32_t _v102=s1B_H(W1,22u); uint32_t _v103,_v104; HA1(_v101,_v99,_v103,_v104); uint32_t _v105,_v106; FA(_v103,_v102,X4[22],_v105,_v106); W3[22]=_v105; uint32_t _v107=s1B_H(W1,23u); uint32_t _v108,_v109; HA(_v106,_v104,_v108,_v109); uint32_t _v110,_v111; FA(_v108,_v107,X4[23],_v110,_v111); W3[23]=_v110; uint32_t _v112=s1B_H(W1,24u); uint32_t _v113,_v114; HA(_v111,_v109,_v113,_v114); uint32_t _v115,_v116; FA(_v113,_v112,X4[24],_v115,_v116); W3[24]=_v115; uint32_t _v117=s1B_H(W1,25u); uint32_t _v118,_v119; HA(_v116,_v114,_v118,_v119); uint32_t _v120,_v121; FA(_v118,_v117,X4[25],_v120,_v121); W3[25]=_v120; uint32_t _v122=s1B_H(W1,26u); uint32_t _v123,_v124; HA1(_v121,_v119,_v123,_v124); uint32_t _v125,_v126; FA(_v123,_v122,X4[26],_v125,_v126); W3[26]=_v125; uint32_t _v127=s1B_H(W1,27u); uint32_t _v128,_v129; HA(_v126,_v124,_v128,_v129); uint32_t _v130,_v131; FA(_v128,_v127,X4[27],_v130,_v131); W3[27]=_v130; uint32_t _v132=s1B_H(W1,28u); uint32_t _v133,_v134; HA(_v131,_v129,_v133,_v134); uint32_t _v135,_v136; FA(_v133,_v132,X4[28],_v135,_v136); W3[28]=_v135; uint32_t _v137=s1B_H(W1,29u); uint32_t _v138,_v139; HA1(_v136,_v134,_v138,_v139); uint32_t _v140,_v141; FA(_v138,_v137,X4[29],_v140,_v141); W3[29]=_v140; uint32_t _v142=s1B_H(W1,30u); uint32_t _v143=(_v141)^(_v139); uint32_t _v144=(_v142)^(X4[30]); uint32_t _v145,_v146; MDFA0_30(_v142,_v144,_v141,_v143,_v145,_v146); W3[30]=_v145; W3[31]=(X4[31])^(s1B_H(W1,31u))^(_v146); } \
  T1_RUN(T1A,E3,E2,E1,E0,FG1,FG0,W3,00,10,A1,B1,C0,C0,C1,C1,C1,C0,C0,C0,C0,C1,C0,C1,C0,C0,C1,C1,C0,C0,C0,C0,C0,C0,C1,C0,C0,C1,E0,20); \
  ADD2_154(E0,A0,T1A); \
  ADD3_MAJ(A0,T1A,A3,A2,AB1,AB0); \
  { uint32_t _v1=s1B_L(W2,0u); uint32_t _v2,_v3; HA1(_v1,X5[0],_v2,_v3); W4[0]=_v2; uint32_t _v4=s1B_L(W2,1u); uint32_t _v5,_v6; FA(_v3,_v4,X5[1],_v5,_v6); W4[1]=_v5; uint32_t _v7=s1B_L(W2,2u); uint32_t _v8,_v9; FA(_v6,_v7,X5[2],_v8,_v9); W4[2]=_v8; uint32_t _v10=s1B_L(W2,3u); uint32_t _v11,_v12; FA(_v9,_v10,X5[3],_v11,_v12); W4[3]=_v11; uint32_t _v13=s1B_L(W2,4u); uint32_t _v14,_v15; FA(_v12,_v13,X5[4],_v14,_v15); W4[4]=_v14; uint32_t _v16=s1B_L(W2,5u); uint32_t _v17,_v18; FA(_v15,_v16,X5[5],_v17,_v18); W4[5]=_v17; uint32_t _v19=s1B_L(W2,6u); uint32_t _v20,_v22,_v21; PFA(_v18,_v19,X5[6],_v20,_v22,_v21); W4[6]=_v20; uint32_t _v23=s1B_L(W2,7u); uint32_t _v24,_v25; ST0(_v22,_v21,_v24,_v25); uint32_t _v26,_v27; FA(_v24,_v23,X5[7],_v26,_v27); W4[7]=_v26; uint32_t _v28=s1B_L(W2,8u); uint32_t _v29,_v30; HA(_v27,_v25,_v29,_v30); uint32_t _v31,_v32; FA(_v29,_v28,X5[8],_v31,_v32); W4[8]=_v31; uint32_t _v33=s1B_L(W2,9u); uint32_t _v34,_v35; HA(_v32,_v30,_v34,_v35); uint32_t _v36,_v37; FA(_v34,_v33,X5[9],_v36,_v37); W4[9]=_v36; uint32_t _v38=s1B_L(W2,10u); uint32_t _v39,_v40; HA1(_v37,_v35,_v39,_v40); uint32_t _v41,_v42; FA(_v39,_v38,X5[10],_v41,_v42); W4[10]=_v41; uint32_t _v43=s1B_L(W2,11u); uint32_t _v44,_v45; HA(_v42,_v40,_v44,_v45); uint32_t _v46,_v47; FA(_v44,_v43,X5[11],_v46,_v47); W4[11]=_v46; uint32_t _v48=s1B_L(W2,12u); uint32_t _v49,_v50; HA1(_v47,_v45,_v49,_v50); uint32_t _v51,_v52; FA(_v49,_v48,X5[12],_v51,_v52); W4[12]=_v51; uint32_t _v53=s1B_L(W2,13u); uint32_t _v54,_v55; HA(_v52,_v50,_v54,_v55); uint32_t _v56,_v57; FA(_v54,_v53,X5[13],_v56,_v57); W4[13]=_v56; uint32_t _v58=s1B_L(W2,14u); uint32_t _v59,_v60; HA1(_v57,_v55,_v59,_v60); uint32_t _v61,_v62; FA(_v59,_v58,X5[14],_v61,_v62); W4[14]=_v61; uint32_t _v63=s1B_L(W2,15u); uint32_t _v64,_v65; HA1(_v62,_v60,_v64,_v65); uint32_t _v66,_v67; FA(_v64,_v63,X5[15],_v66,_v67); W4[15]=_v66; uint32_t _v68=s1B_L(W2,16u); uint32_t _v69,_v70; HA(_v67,_v65,_v69,_v70); uint32_t _v71,_v72; FA(_v69,_v68,X5[16],_v71,_v72); W4[16]=_v71; uint32_t _v73=s1B_L(W2,17u); uint32_t _v74,_v75; HA(_v72,_v70,_v74,_v75); uint32_t _v76,_v77; FA(_v74,_v73,X5[17],_v76,_v77); W4[17]=_v76; uint32_t _v78=s1B_L(W2,18u); uint32_t _v79,_v80; HA1(_v77,_v75,_v79,_v80); uint32_t _v81,_v82; FA(_v79,_v78,X5[18],_v81,_v82); W4[18]=_v81; uint32_t _v83=s1B_L(W2,19u); uint32_t _v84,_v85; HA1(_v82,_v80,_v84,_v85); uint32_t _v86,_v87; FA(_v84,_v83,X5[19],_v86,_v87); W4[19]=_v86; uint32_t _v88=s1B_L(W2,20u); uint32_t _v89,_v90; HA1(_v87,_v85,_v89,_v90); uint32_t _v91,_v92; FA(_v89,_v88,X5[20],_v91,_v92); W4[20]=_v91; uint32_t _v93=s1B_L(W2,21u); uint32_t _v94,_v95; HA1(_v92,_v90,_v94,_v95); uint32_t _v96,_v97; FA(_v94,_v93,X5[21],_v96,_v97); W4[21]=_v96; uint32_t _v98=s1B_H(W2,22u); uint32_t _v99,_v100; HA(_v97,_v95,_v99,_v100); uint32_t _v101,_v102; FA(_v99,_v98,X5[22],_v101,_v102); W4[22]=_v101; uint32_t _v103=s1B_H(W2,23u); uint32_t _v104,_v105; HA1(_v102,_v100,_v104,_v105); uint32_t _v106,_v107; FA(_v104,_v103,X5[23],_v106,_v107); W4[23]=_v106; uint32_t _v108=s1B_H(W2,24u); uint32_t _v109,_v110; HA1(_v107,_v105,_v109,_v110); uint32_t _v111,_v112; FA(_v109,_v108,X5[24],_v111,_v112); W4[24]=_v111; uint32_t _v113=s1B_H(W2,25u); uint32_t _v114,_v115; HA(_v112,_v110,_v114,_v115); uint32_t _v116,_v117; FA(_v114,_v113,X5[25],_v116,_v117); W4[25]=_v116; uint32_t _v118=s1B_H(W2,26u); uint32_t _v119,_v120; HA(_v117,_v115,_v119,_v120); uint32_t _v121,_v122; FA(_v119,_v118,X5[26],_v121,_v122); W4[26]=_v121; uint32_t _v123=s1B_H(W2,27u); uint32_t _v124,_v125; HA(_v122,_v120,_v124,_v125); uint32_t _v126,_v127; FA(_v124,_v123,X5[27],_v126,_v127); W4[27]=_v126; uint32_t _v128=s1B_H(W2,28u); uint32_t _v129,_v130; HA1(_v127,_v125,_v129,_v130); uint32_t _v131,_v132; FA(_v129,_v128,X5[28],_v131,_v132); W4[28]=_v131; uint32_t _v133=s1B_H(W2,29u); uint32_t _v134,_v135; HA(_v132,_v130,_v134,_v135); uint32_t _v136,_v137; FA(_v134,_v133,X5[29],_v136,_v137); W4[29]=_v136; uint32_t _v138=s1B_H(W2,30u); uint32_t _v139,_v140; HA(_v137,_v135,_v139,_v140); uint32_t _v141,_v142; PFA30(_v139,_v138,X5[30],_v141,_v142); W4[30]=_v141; W4[31]=(X5[31])^(s1B_H(W2,31u))^(_v140)^(_v142); } \
  T1_RUN(T1A,E0,E3,E2,E1,FG0,FG1,W4,01,11,A1,B1,C0,C1,C1,C0,C0,C0,C1,C1,C0,C1,C0,C0,C1,C0,C0,C1,C0,C1,C1,C1,C1,C0,C1,C1,C0,C1,E0,20); \
  ADD2_154(E1,A1,T1A); \
  ADD3_MAJ(A1,T1A,A0,A3,AB0,AB1); \
  { uint32_t _v1=s1B_L(W3,0u); uint32_t _v2,_v3; HA(_v1,X6[0],_v2,_v3); W5[0]=_v2; uint32_t _v4=s1B_L(W3,1u); uint32_t _v5,_v7,_v6; PFA(_v3,_v4,X6[1],_v5,_v7,_v6); W5[1]=_v5; uint32_t _v8=s1B_L(W3,2u); uint32_t _v9,_v10; ST1(_v7,_v6,_v9,_v10); uint32_t _v11,_v12; FA(_v9,_v8,X6[2],_v11,_v12); W5[2]=_v11; uint32_t _v13=s1B_L(W3,3u); uint32_t _v14,_v15; HA1(_v12,_v10,_v14,_v15); uint32_t _v16,_v17; FA(_v14,_v13,X6[3],_v16,_v17); W5[3]=_v16; uint32_t _v18=s1B_L(W3,4u); uint32_t _v19,_v20; HA(_v17,_v15,_v19,_v20); uint32_t _v21,_v22; FA(_v19,_v18,X6[4],_v21,_v22); W5[4]=_v21; uint32_t _v23=s1B_L(W3,5u); uint32_t _v24,_v25; HA(_v22,_v20,_v24,_v25); uint32_t _v26,_v27; FA(_v24,_v23,X6[5],_v26,_v27); W5[5]=_v26; uint32_t _v28=s1B_L(W3,6u); uint32_t _v29,_v30; HA(_v27,_v25,_v29,_v30); uint32_t _v31,_v32; FA(_v29,_v28,X6[6],_v31,_v32); W5[6]=_v31; uint32_t _v33=s1B_L(W3,7u); uint32_t _v34,_v35; HA1(_v32,_v30,_v34,_v35); uint32_t _v36,_v37; FA(_v34,_v33,X6[7],_v36,_v37); W5[7]=_v36; uint32_t _v38=s1B_L(W3,8u); uint32_t _v39,_v40; HA1(_v37,_v35,_v39,_v40); uint32_t _v41,_v42; FA(_v39,_v38,X6[8],_v41,_v42); W5[8]=_v41; uint32_t _v43=s1B_L(W3,9u); uint32_t _v44,_v45; HA(_v42,_v40,_v44,_v45); uint32_t _v46,_v47; FA(_v44,_v43,X6[9],_v46,_v47); W5[9]=_v46; uint32_t _v48=s1B_L(W3,10u); uint32_t _v49,_v50; HA1(_v47,_v45,_v49,_v50); uint32_t _v51,_v52; FA(_v49,_v48,X6[10],_v51,_v52); W5[10]=_v51; uint32_t _v53=s1B_L(W3,11u); uint32_t _v54,_v55; HA1(_v52,_v50,_v54,_v55); uint32_t _v56,_v57; FA(_v54,_v53,X6[11],_v56,_v57); W5[11]=_v56; uint32_t _v58=s1B_L(W3,12u); uint32_t _v59,_v60; HA1(_v57,_v55,_v59,_v60); uint32_t _v61,_v62; FA(_v59,_v58,X6[12],_v61,_v62); W5[12]=_v61; uint32_t _v63=s1B_L(W3,13u); uint32_t _v64,_v65; HA(_v62,_v60,_v64,_v65); uint32_t _v66,_v67; FA(_v64,_v63,X6[13],_v66,_v67); W5[13]=_v66; uint32_t _v68=s1B_L(W3,14u); uint32_t _v69,_v70; HA1(_v67,_v65,_v69,_v70); uint32_t _v71,_v72; FA(_v69,_v68,X6[14],_v71,_v72); W5[14]=_v71; uint32_t _v73=s1B_L(W3,15u); uint32_t _v74,_v75; HA1(_v72,_v70,_v74,_v75); uint32_t _v76,_v77; FA(_v74,_v73,X6[15],_v76,_v77); W5[15]=_v76; uint32_t _v78=s1B_L(W3,16u); uint32_t _v79,_v80; HA(_v77,_v75,_v79,_v80); uint32_t _v81,_v82; FA(_v79,_v78,X6[16],_v81,_v82); W5[16]=_v81; uint32_t _v83=s1B_L(W3,17u); uint32_t _v84,_v85; HA1(_v82,_v80,_v84,_v85); uint32_t _v86,_v87; FA(_v84,_v83,X6[17],_v86,_v87); W5[17]=_v86; uint32_t _v88=s1B_L(W3,18u); uint32_t _v89,_v90; HA(_v87,_v85,_v89,_v90); uint32_t _v91,_v92; FA(_v89,_v88,X6[18],_v91,_v92); W5[18]=_v91; uint32_t _v93=s1B_L(W3,19u); uint32_t _v94,_v95; HA1(_v92,_v90,_v94,_v95); uint32_t _v96,_v97; FA(_v94,_v93,X6[19],_v96,_v97); W5[19]=_v96; uint32_t _v98=s1B_L(W3,20u); uint32_t _v99,_v100; HA(_v97,_v95,_v99,_v100); uint32_t _v101,_v102; FA(_v99,_v98,X6[20],_v101,_v102); W5[20]=_v101; uint32_t _v103=s1B_L(W3,21u); uint32_t _v104,_v105; HA(_v102,_v100,_v104,_v105); uint32_t _v106,_v107; FA(_v104,_v103,X6[21],_v106,_v107); W5[21]=_v106; uint32_t _v108=s1B_H(W3,22u); uint32_t _v109,_v110; HA(_v107,_v105,_v109,_v110); uint32_t _v111,_v112; FA(_v109,_v108,X6[22],_v111,_v112); W5[22]=_v111; uint32_t _v113=s1B_H(W3,23u); uint32_t _v114,_v115; HA1(_v112,_v110,_v114,_v115); uint32_t _v116,_v117; FA(_v114,_v113,X6[23],_v116,_v117); W5[23]=_v116; uint32_t _v118=s1B_H(W3,24u); uint32_t _v119,_v120; HA1(_v117,_v115,_v119,_v120); uint32_t _v121,_v122; FA(_v119,_v118,X6[24],_v121,_v122); W5[24]=_v121; uint32_t _v123=s1B_H(W3,25u); uint32_t _v124,_v125; HA1(_v122,_v120,_v124,_v125); uint32_t _v126,_v127; FA(_v124,_v123,X6[25],_v126,_v127); W5[25]=_v126; uint32_t _v128=s1B_H(W3,26u); uint32_t _v129,_v130; HA(_v127,_v125,_v129,_v130); uint32_t _v131,_v132; FA(_v129,_v128,X6[26],_v131,_v132); W5[26]=_v131; uint32_t _v133=s1B_H(W3,27u); uint32_t _v134,_v135; HA1(_v132,_v130,_v134,_v135); uint32_t _v136,_v137; FA(_v134,_v133,X6[27],_v136,_v137); W5[27]=_v136; uint32_t _v138=s1B_H(W3,28u); uint32_t _v139,_v140; HA1(_v137,_v135,_v139,_v140); uint32_t _v141,_v142; FA(_v139,_v138,X6[28],_v141,_v142); W5[28]=_v141; uint32_t _v143=s1B_H(W3,29u); uint32_t _v144,_v145; HA1(_v142,_v140,_v144,_v145); uint32_t _v146,_v147; FA(_v144,_v143,X6[29],_v146,_v147); W5[29]=_v146; uint32_t _v148=s1B_H(W3,30u); uint32_t _v149=(_v147)^(_v145); uint32_t _v150=(_v148)^(X6[30]); uint32_t _v151,_v152; MDFA0_30(_v148,_v150,_v147,_v149,_v151,_v152); W5[30]=_v151; W5[31]=(X6[31])^(s1B_H(W3,31u))^(_v152); } \
  T1_RUN(T1A,E1,E0,E3,E2,FG1,FG0,W5,00,11,A0,A1,B0,C1,C0,C1,C0,C0,C1,C0,C0,C0,C0,C1,C0,C0,C1,C0,C1,C1,C1,C0,C0,C1,C0,C1,C0,C0,E1,30); \
  ADD2_154(E2,A2,T1A); \
  ADD3_MAJ(A2,T1A,A1,A0,AB1,AB0); \
  { uint32_t _v1=s1B_L(W4,0u); uint32_t _v2,_v3; HA(_v1,X7[0],_v2,_v3); W6[0]=_v2; uint32_t _v4=s1B_L(W4,1u); uint32_t _v5,_v6; FA(_v3,_v4,X7[1],_v5,_v6); W6[1]=_v5; uint32_t _v7=s1B_L(W4,2u); uint32_t _v8,_v9; FA(_v6,_v7,X7[2],_v8,_v9); W6[2]=_v8; uint32_t _v10=s1B_L(W4,3u); uint32_t _v11,_v12; FA(_v9,_v10,X7[3],_v11,_v12); W6[3]=_v11; uint32_t _v13=s1B_L(W4,4u); uint32_t _v14,_v15; FA(_v12,_v13,X7[4],_v14,_v15); W6[4]=_v14; uint32_t _v16=s1B_L(W4,5u); uint32_t _v17,_v18; FA(_v15,_v16,X7[5],_v17,_v18); W6[5]=_v17; uint32_t _v19=s1B_L(W4,6u); uint32_t _v20,_v21; FA(_v18,_v19,X7[6],_v20,_v21); W6[6]=_v20; uint32_t _v22=s1B_L(W4,7u); uint32_t _v23,_v24; FA(_v21,_v22,X7[7],_v23,_v24); W6[7]=_v23; uint32_t _v25=s1B_L(W4,8u); uint32_t _v26,_v27; FA(_v24,_v25,X7[8],_v26,_v27); W6[8]=_v26; uint32_t _v28=s1B_L(W4,9u); uint32_t _v29,_v30; FA(_v27,_v28,X7[9],_v29,_v30); W6[9]=_v29; uint32_t _v31=s1B_L(W4,10u); uint32_t _v32,_v33; FA(_v30,_v31,X7[10],_v32,_v33); W6[10]=_v32; uint32_t _v34=s1B_L(W4,11u); uint32_t _v35,_v36; FA(_v33,_v34,X7[11],_v35,_v36); W6[11]=_v35; uint32_t _v37=s1B_L(W4,12u); uint32_t _v38,_v39; FA(_v36,_v37,X7[12],_v38,_v39); W6[12]=_v38; uint32_t _v40=s1B_L(W4,13u); uint32_t _v41,_v42; FA(_v39,_v40,X7[13],_v41,_v42); W6[13]=_v41; uint32_t _v43=s1B_L(W4,14u); uint32_t _v44,_v45; FA(_v42,_v43,X7[14],_v44,_v45); W6[14]=_v44; uint32_t _v46=s1B_L(W4,15u); uint32_t _v47,_v49,_v48; PFA(_v45,_v46,X7[15],_v47,_v49,_v48); W6[15]=_v47; uint32_t _v50=s1B_L(W4,16u); uint32_t _v51,_v52; ST1(_v49,_v48,_v51,_v52); uint32_t _v53,_v54; FA(_v51,_v50,X7[16],_v53,_v54); W6[16]=_v53; uint32_t _v55=s1B_L(W4,17u); uint32_t _v56,_v57; HA1(_v54,_v52,_v56,_v57); uint32_t _v58,_v59; FA(_v56,_v55,X7[17],_v58,_v59); W6[17]=_v58; uint32_t _v60=s1B_L(W4,18u); uint32_t _v61,_v62; HA1(_v59,_v57,_v61,_v62); uint32_t _v63,_v64; FA(_v61,_v60,X7[18],_v63,_v64); W6[18]=_v63; uint32_t _v65=s1B_L(W4,19u); uint32_t _v66,_v67; HA(_v64,_v62,_v66,_v67); uint32_t _v68,_v69; FA(_v66,_v65,X7[19],_v68,_v69); W6[19]=_v68; uint32_t _v70=s1B_L(W4,20u); uint32_t _v71,_v72; HA(_v69,_v67,_v71,_v72); uint32_t _v73,_v74; FA(_v71,_v70,X7[20],_v73,_v74); W6[20]=_v73; uint32_t _v75=s1B_L(W4,21u); uint32_t _v76,_v77; HA(_v74,_v72,_v76,_v77); uint32_t _v78,_v79; FA(_v76,_v75,X7[21],_v78,_v79); W6[21]=_v78; uint32_t _v80=s1B_H(W4,22u); uint32_t _v81,_v82; HA1(_v79,_v77,_v81,_v82); uint32_t _v83,_v84; FA(_v81,_v80,X7[22],_v83,_v84); W6[22]=_v83; uint32_t _v85=s1B_H(W4,23u); uint32_t _v86,_v87; HA(_v84,_v82,_v86,_v87); uint32_t _v88,_v89; FA(_v86,_v85,X7[23],_v88,_v89); W6[23]=_v88; uint32_t _v90=s1B_H(W4,24u); uint32_t _v91,_v92; HA(_v89,_v87,_v91,_v92); uint32_t _v93,_v94; FA(_v91,_v90,X7[24],_v93,_v94); W6[24]=_v93; uint32_t _v95=s1B_H(W4,25u); uint32_t _v96,_v97; HA1(_v94,_v92,_v96,_v97); uint32_t _v98,_v99; FA(_v96,_v95,X7[25],_v98,_v99); W6[25]=_v98; uint32_t _v100=s1B_H(W4,26u); uint32_t _v101,_v102; HA(_v99,_v97,_v101,_v102); uint32_t _v103,_v104; FA(_v101,_v100,X7[26],_v103,_v104); W6[26]=_v103; uint32_t _v105=s1B_H(W4,27u); uint32_t _v106,_v107; HA(_v104,_v102,_v106,_v107); uint32_t _v108,_v109; FA(_v106,_v105,X7[27],_v108,_v109); W6[27]=_v108; uint32_t _v110=s1B_H(W4,28u); uint32_t _v111,_v112; HA(_v109,_v107,_v111,_v112); uint32_t _v113,_v114; FA(_v111,_v110,X7[28],_v113,_v114); W6[28]=_v113; uint32_t _v115=s1B_H(W4,29u); uint32_t _v116,_v117; HA1(_v114,_v112,_v116,_v117); uint32_t _v118,_v119; FA(_v116,_v115,X7[29],_v118,_v119); W6[29]=_v118; uint32_t _v120=s1B_H(W4,30u); uint32_t _v121=(_v119)^(_v117); uint32_t _v122=(_v120)^(X7[30]); uint32_t _v123,_v124; MDFA0_30(_v120,_v122,_v119,_v121,_v123,_v124); W6[30]=_v123; W6[31]=~((X7[31])^(s1B_H(W4,31u))^(_v124)); } \
  T1_RUN(T1A,E2,E1,E0,E3,FG0,FG1,W6,00,10,A1,B1,C1,C0,C1,C1,C1,C0,C0,C1,C0,C1,C0,C1,C0,C0,C0,C0,C1,C1,C0,C1,C0,C0,C1,C1,C1,C0,E1,30); \
  ADD2_154(E3,A3,T1A); \
  ADD3_MAJ(A3,T1A,A2,A1,AB0,AB1); \
  { uint32_t _v1=(S0W8T[5]^X0[3]); uint32_t _v2=s1B_L(W5,0u); uint32_t _v3,_v5,_v4; PFA(_v2,W0[0],_v1,_v3,_v5,_v4); W7[0]=_v3; uint32_t _v6=(S0W8T[6]^X0[4]); uint32_t _v7=s1B_L(W5,1u); uint32_t _v8=(_v7)^(W0[1]); uint32_t _v9,_v11,_v10; MDFA(_v6,_v7,_v8,_v5,_v4,_v9,_v11,_v10); W7[1]=_v9; uint32_t _v12=(S0W8T[7]^X0[5]); uint32_t _v13=s1B_L(W5,2u); uint32_t _v14=(_v13)^(W0[2]); uint32_t _v15,_v17,_v16; MDFA(_v12,_v13,_v14,_v11,_v10,_v15,_v17,_v16); W7[2]=_v15; uint32_t _v18=(S0W8T[8]^X0[6]); uint32_t _v19=s1B_L(W5,3u); uint32_t _v20,_v22,_v21; PFAP(_v19,_v17,_v16,_v20,_v22,_v21); uint32_t _v23,_v24; FA(_v20,W0[3],_v18,_v23,_v24); W7[3]=_v23; uint32_t _v25=(S0W8T[9]^X0[7]); uint32_t _v26=s1B_L(W5,4u); uint32_t _v27=(_v24)^(_v26); uint32_t _v28,_v29; HA1(W0[4],_v25,_v28,_v29); uint32_t _v30,_v32,_v31; MDFA(_v28,_v24,_v27,_v22,_v21,_v30,_v32,_v31); W7[4]=_v30; uint32_t _v33=(S0W8T[10]^X0[8]); uint32_t _v34=s1B_L(W5,5u); uint32_t _v35=(_v29)^(_v34); uint32_t _v36,_v37; HA1(W0[5],_v33,_v36,_v37); uint32_t _v38,_v40,_v39; MDFA(_v36,_v29,_v35,_v32,_v31,_v38,_v40,_v39); W7[5]=_v38; uint32_t _v41=(S0W8T[11]^X0[9]); uint32_t _v42=s1B_L(W5,6u); uint32_t _v43=(_v37)^(_v42); uint32_t _v44,_v45; HA1(W0[6],_v41,_v44,_v45); uint32_t _v46,_v48,_v47; MDFA(_v44,_v37,_v43,_v40,_v39,_v46,_v48,_v47); W7[6]=_v46; uint32_t _v49=(S0W8T[12]^X0[10]); uint32_t _v50=s1B_L(W5,7u); uint32_t _v51=(_v45)^(_v50); uint32_t _v52,_v53; HA1(W0[7],_v49,_v52,_v53); uint32_t _v54,_v56,_v55; MDFA(_v52,_v45,_v51,_v48,_v47,_v54,_v56,_v55); W7[7]=_v54; uint32_t _v57=(S0W8T[13]^X0[11]); uint32_t _v58=s1B_L(W5,8u); uint32_t _v59=(_v53)^(_v58); uint32_t _v60,_v61; HA(W0[8],_v57,_v60,_v61); uint32_t _v62,_v64,_v63; MDFA(_v60,_v53,_v59,_v56,_v55,_v62,_v64,_v63); W7[8]=_v62; uint32_t _v65=(S0W8T[14]^X0[12]); uint32_t _v66=s1B_L(W5,9u); uint32_t _v67=(_v61)^(_v66); uint32_t _v68,_v69; HA(W0[9],_v65,_v68,_v69); uint32_t _v70,_v72,_v71; MDFA(_v68,_v61,_v67,_v64,_v63,_v70,_v72,_v71); W7[9]=_v70; uint32_t _v73=(S0W8T[15]^X0[13]); uint32_t _v74=s1B_L(W5,10u); uint32_t _v75=(_v69)^(_v74); uint32_t _v76,_v77; HA(W0[10],_v73,_v76,_v77); uint32_t _v78,_v80,_v79; MDFA(_v76,_v69,_v75,_v72,_v71,_v78,_v80,_v79); W7[10]=_v78; uint32_t _v81=(S0W8T[16]^X0[14]); uint32_t _v82=s1B_L(W5,11u); uint32_t _v83=(_v77)^(_v82); uint32_t _v84,_v85; HA1(W0[11],_v81,_v84,_v85); uint32_t _v86,_v88,_v87; MDFA(_v84,_v77,_v83,_v80,_v79,_v86,_v88,_v87); W7[11]=_v86; uint32_t _v89=(S0W8T[17]^X0[15]); uint32_t _v90=s1B_L(W5,12u); uint32_t _v91=(_v85)^(_v90); uint32_t _v92,_v93; HA(W0[12],_v89,_v92,_v93); uint32_t _v94,_v96,_v95; MDFA(_v92,_v85,_v91,_v88,_v87,_v94,_v96,_v95); W7[12]=_v94; uint32_t _v97=(S0W8T[18]^X0[16]); uint32_t _v98=s1B_L(W5,13u); uint32_t _v99=(_v93)^(_v98); uint32_t _v100,_v101; HA1(W0[13],_v97,_v100,_v101); uint32_t _v102,_v104,_v103; MDFA(_v100,_v93,_v99,_v96,_v95,_v102,_v104,_v103); W7[13]=_v102; uint32_t _v105=(S0W8T[19]^X0[17]); uint32_t _v106=s1B_L(W5,14u); uint32_t _v107=(_v101)^(_v106); uint32_t _v108,_v109; HA(W0[14],_v105,_v108,_v109); uint32_t _v110,_v112,_v111; MDFA(_v108,_v101,_v107,_v104,_v103,_v110,_v112,_v111); W7[14]=_v110; uint32_t _v113=(S0W8T[20]^X0[18]); uint32_t _v114=s1B_L(W5,15u); uint32_t _v115=(_v109)^(_v114); uint32_t _v116,_v117; HA(W0[15],_v113,_v116,_v117); uint32_t _v118,_v120,_v119; MDFA(_v116,_v109,_v115,_v112,_v111,_v118,_v120,_v119); W7[15]=_v118; uint32_t _v121=(S0W8T[21]^X0[19]); uint32_t _v122=s1B_L(W5,16u); uint32_t _v123=(_v117)^(_v122); uint32_t _v124,_v125; HA1(W0[16],_v121,_v124,_v125); uint32_t _v126,_v128,_v127; MDFA(_v124,_v117,_v123,_v120,_v119,_v126,_v128,_v127); W7[16]=_v126; uint32_t _v129=(S0W8T[22]^X0[20]); uint32_t _v130=s1B_L(W5,17u); uint32_t _v131=(_v125)^(_v130); uint32_t _v132,_v133; HA1(W0[17],_v129,_v132,_v133); uint32_t _v134,_v136,_v135; MDFA(_v132,_v125,_v131,_v128,_v127,_v134,_v136,_v135); W7[17]=_v134; uint32_t _v137=(S0W8T[23]^X0[21]); uint32_t _v138=s1B_L(W5,18u); uint32_t _v139=(_v133)^(_v138); uint32_t _v140,_v141; HA1(W0[18],_v137,_v140,_v141); uint32_t _v142,_v144,_v143; MDFA(_v140,_v133,_v139,_v136,_v135,_v142,_v144,_v143); W7[18]=_v142; uint32_t _v145=(S0W8T[24]^X0[22]); uint32_t _v146=s1B_L(W5,19u); uint32_t _v147=(_v141)^(_v146); uint32_t _v148,_v149; HA1(W0[19],_v145,_v148,_v149); uint32_t _v150,_v152,_v151; MDFA(_v148,_v141,_v147,_v144,_v143,_v150,_v152,_v151); W7[19]=_v150; uint32_t _v153=(S0W8T[25]^X0[23]); uint32_t _v154=s1B_L(W5,20u); uint32_t _v155=(_v149)^(_v154); uint32_t _v156,_v157; HA1(W0[20],_v153,_v156,_v157); uint32_t _v158,_v160,_v159; MDFA(_v156,_v149,_v155,_v152,_v151,_v158,_v160,_v159); W7[20]=_v158; uint32_t _v161=(S0W8T[26]^X0[24]); uint32_t _v162=s1B_L(W5,21u); uint32_t _v163=(_v157)^(_v162); uint32_t _v164,_v165; HA(W0[21],_v161,_v164,_v165); uint32_t _v166,_v168,_v167; MDFA(_v164,_v157,_v163,_v160,_v159,_v166,_v168,_v167); W7[21]=_v166; uint32_t _v169=(S0W8T[27]^X0[25]); uint32_t _v170=s1B_H(W5,22u); uint32_t _v171=(_v165)^(_v170); uint32_t _v172,_v173; HA1(W0[22],_v169,_v172,_v173); uint32_t _v174,_v176,_v175; MDFA(_v172,_v165,_v171,_v168,_v167,_v174,_v176,_v175); W7[22]=_v174; uint32_t _v177=(S0W8T[28]^X0[26]); uint32_t _v178=s1B_H(W5,23u); uint32_t _v179=(_v173)^(_v178); uint32_t _v180,_v181; HA(W0[23],_v177,_v180,_v181); uint32_t _v182,_v184,_v183; MDFA(_v180,_v173,_v179,_v176,_v175,_v182,_v184,_v183); W7[23]=_v182; uint32_t _v185=(S0W8T[29]^X0[27]); uint32_t _v186=s1B_H(W5,24u); uint32_t _v187=(_v181)^(_v186); uint32_t _v188,_v189; HA1(W0[24],_v185,_v188,_v189); uint32_t _v190,_v192,_v191; MDFA(_v188,_v181,_v187,_v184,_v183,_v190,_v192,_v191); W7[24]=_v190; uint32_t _v193=(S0W8T[30]^X0[28]); uint32_t _v194=s1B_H(W5,25u); uint32_t _v195=(_v189)^(_v194); uint32_t _v196,_v197; HA1(W0[25],_v193,_v196,_v197); uint32_t _v198,_v200,_v199; MDFA(_v196,_v189,_v195,_v192,_v191,_v198,_v200,_v199); W7[25]=_v198; uint32_t _v201=(S0W8T[31]^X0[29]); uint32_t _v202=s1B_H(W5,26u); uint32_t _v203=(_v197)^(_v202); uint32_t _v204,_v205; HA1(W0[26],_v201,_v204,_v205); uint32_t _v206,_v208,_v207; MDFA(_v204,_v197,_v203,_v200,_v199,_v206,_v208,_v207); W7[26]=_v206; uint32_t _v209=(S0W8T[0]^X0[30]); uint32_t _v210=s1B_H(W5,27u); uint32_t _v211=(_v205)^(_v210); uint32_t _v212,_v213; HA1(W0[27],_v209,_v212,_v213); uint32_t _v214,_v216,_v215; MDFA(_v212,_v205,_v211,_v208,_v207,_v214,_v216,_v215); W7[27]=_v214; uint32_t _v217=(S0W8T[1]^X0[31]); uint32_t _v218=s1B_H(W5,28u); uint32_t _v219=(_v213)^(_v218); uint32_t _v220,_v221; HA1(W0[28],_v217,_v220,_v221); uint32_t _v222,_v224,_v223; MDFA(_v220,_v213,_v219,_v216,_v215,_v222,_v224,_v223); W7[28]=_v222; uint32_t _v225=s1B_H(W5,29u); uint32_t _v226=(_v221)^(_v225); uint32_t _v227,_v228; HA(W0[29],S0W8T[2],_v227,_v228); uint32_t _v229,_v231,_v230; MDFA(_v227,_v221,_v226,_v224,_v223,_v229,_v231,_v230); W7[29]=_v229; uint32_t _v232=s1B_H(W5,30u); uint32_t _v233=(_v228)^(_v232); uint32_t _v234,_v235; HA(W0[30],S0W8T[3],_v234,_v235); uint32_t _v236,_v237; MDFA_30(_v234,_v228,_v233,_v231,_v230,_v236,_v237); W7[30]=_v236; W7[31]=(S0W8T[4])^(W0[31])^(s1B_H(W5,31u))^(_v235)^(_v237); } \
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
  AB0[0]=(A1[0]^A0[0])&A3[0]; AB0[1]=(A1[1]^A0[1])&A3[1]; AB0[2]=(A1[2]^A0[2])&A3[2]; AB0[3]=(A1[3]^A0[3])&A3[3]; AB0[4]=(A1[4]^A0[4])&A3[4]; AB0[5]=(A1[5]^A0[5])&A3[5]; AB0[6]=(A1[6]^A0[6])&A3[6]; AB0[7]=(A1[7]^A0[7])&A3[7]; AB0[8]=(A1[8]^A0[8])&A3[8]; AB0[9]=(A1[9]^A0[9])&A3[9]; AB0[10]=(A1[10]^A0[10])&A3[10]; AB0[11]=(A1[11]^A0[11])&A3[11]; AB0[12]=(A1[12]^A0[12])&A3[12]; AB0[13]=(A1[13]^A0[13])&A3[13]; AB0[14]=(A1[14]^A0[14])&A3[14]; AB0[15]=(A1[15]^A0[15])&A3[15]; AB0[16]=(A1[16]^A0[16])&A3[16]; AB0[17]=(A1[17]^A0[17])&A3[17]; AB0[18]=(A1[18]^A0[18])&A3[18]; AB0[19]=(A1[19]^A0[19])&A3[19]; AB0[20]=(A1[20]^A0[20])&A3[20]; AB0[21]=(A1[21]^A0[21])&A3[21]; AB0[22]=(A1[22]^A0[22])&A3[22]; AB0[23]=(A1[23]^A0[23])&A3[23]; AB0[24]=(A1[24]^A0[24])&A3[24]; AB0[25]=(A1[25]^A0[25])&A3[25]; AB0[26]=(A1[26]^A0[26])&A3[26]; AB0[27]=(A1[27]^A0[27])&A3[27]; AB0[28]=(A1[28]^A0[28])&A3[28]; AB0[29]=(A1[29]^A0[29])&A3[29]; AB0[30]=(A1[30]^A0[30])&A3[30]; AB0[31]=(A1[31]^A0[31])&A3[31]; \
  ADD2_154(A2,T1A,AB0); \
  W_SCHED_429(W6,W6,W7,W15,W4); \
  T1_RUN(T1M5,E2,E1,E0,E3,FG0,FG1,W6,01,11,A1,B1,C0,C0,C1,C0,C0,C1,C0,C1,C0,C0,C1,C1,C0,C0,C1,C1,C1,C0,C0,C1,C1,C1,C0,C1,C1,C0,E1,30); \
  ADD2_154(E3,A3,T1M5); \
  W_SCHED_429(W7,W7,W8,W0,W5); \
  { uint32_t _fg0=E2[0]^E1[0]; FG1[0]=_fg0; uint32_t _hc0=FG0[0]^(E3[0]&_fg0); uint32_t _v1=S1B(E3,0u); uint32_t _v2,_v4,_v3; PFAP(W7[0],E0[0],_hc0,_v2,_v4,_v3); uint32_t _v5,_v6; FA(_v2,_v1,A0[0],_v5,_v6); E0[0]=_v5; uint32_t _fg1=E2[1]^E1[1]; FG1[1]=_fg1; uint32_t _hc1=FG0[1]^(E3[1]&_fg1); uint32_t _v7=S1B(E3,1u); uint32_t _v8,_v9; HA1(_v6,W7[1],_v8,_v9); uint32_t _v10,_v11; FA(_v8,_v7,A0[1],_v10,_v11); uint32_t _v12,_v14,_v13; MDFA(_v10,_v4,_v3,E0[1],_hc1,_v12,_v14,_v13); E0[1]=_v12; uint32_t _fg2=E2[2]^E1[2]; FG1[2]=_fg2; uint32_t _hc2=FG0[2]^(E3[2]&_fg2); uint32_t _v15=S1B(E3,2u); uint32_t _v16=(_v11)^(_v9); uint32_t _v17=(W7[2])^(_v15); uint32_t _v18,_v20,_v19; MDFA(A0[2],W7[2],_v17,_v11,_v16,_v18,_v20,_v19); uint32_t _v21,_v23,_v22; MDFA(_v18,_v14,_v13,E0[2],_hc2,_v21,_v23,_v22); E0[2]=_v21; uint32_t _fg3=E2[3]^E1[3]; FG1[3]=_fg3; uint32_t _hc3=FG0[3]^(E3[3]&_fg3); uint32_t _v24=S1B(E3,3u); uint32_t _v25=(W7[3])^(_v24); uint32_t _v26,_v28,_v27; MDFA(A0[3],W7[3],_v25,_v23,_v22,_v26,_v28,_v27); uint32_t _v29,_v31,_v30; MDFA(_v26,_v20,_v19,E0[3],_hc3,_v29,_v31,_v30); E0[3]=_v29; uint32_t _fg4=E2[4]^E1[4]; FG1[4]=_fg4; uint32_t _hc4=FG0[4]^(E3[4]&_fg4); uint32_t _v32=S1B(E3,4u); uint32_t _v33,_v35,_v34; PFAP(W7[4],_v31,_v30,_v33,_v35,_v34); uint32_t _v36,_v37; FA(_v33,_v32,A0[4],_v36,_v37); uint32_t _v38,_v40,_v39; MDFA(_v36,_v28,_v27,E0[4],_hc4,_v38,_v40,_v39); E0[4]=_v38; uint32_t _fg5=E2[5]^E1[5]; FG1[5]=_fg5; uint32_t _hc5=FG0[5]^(E3[5]&_fg5); uint32_t _v41=S1B(E3,5u); uint32_t _v42=(_v37)^(W7[5]); uint32_t _v43,_v44; HA1(_v41,A0[5],_v43,_v44); uint32_t _v45,_v47,_v46; MDFA(_v43,_v37,_v42,_v40,_v39,_v45,_v47,_v46); uint32_t _v48,_v50,_v49; MDFA(_v45,_v35,_v34,E0[5],_hc5,_v48,_v50,_v49); E0[5]=_v48; uint32_t _fg6=E2[6]^E1[6]; FG1[6]=_fg6; uint32_t _hc6=FG0[6]^(E3[6]&_fg6); uint32_t _v51=S1B(E3,6u); uint32_t _v52=(_v44)^(W7[6]); uint32_t _v53,_v54; HA1(_v51,A0[6],_v53,_v54); uint32_t _v55,_v57,_v56; MDFA(_v53,_v44,_v52,_v50,_v49,_v55,_v57,_v56); uint32_t _v58,_v60,_v59; MDFA(_v55,_v47,_v46,E0[6],_hc6,_v58,_v60,_v59); E0[6]=_v58; uint32_t _fg7=E2[7]^E1[7]; FG1[7]=_fg7; uint32_t _hc7=FG0[7]^(E3[7]&_fg7); uint32_t _v61=S1B(E3,7u); uint32_t _v62=(_v54)^(W7[7]); uint32_t _v63,_v64; HA1(_v61,A0[7],_v63,_v64); uint32_t _v65,_v67,_v66; MDFA(_v63,_v54,_v62,_v60,_v59,_v65,_v67,_v66); uint32_t _v68,_v70,_v69; MDFA(_v65,_v57,_v56,E0[7],_hc7,_v68,_v70,_v69); E0[7]=_v68; uint32_t _fg8=E2[8]^E1[8]; FG1[8]=_fg8; uint32_t _hc8=FG0[8]^(E3[8]&_fg8); uint32_t _v71=S1B(E3,8u); uint32_t _v72=(_v64)^(W7[8]); uint32_t _v73,_v74; HA1(_v71,A0[8],_v73,_v74); uint32_t _v75,_v77,_v76; MDFA(_v73,_v64,_v72,_v70,_v69,_v75,_v77,_v76); uint32_t _v78,_v80,_v79; MDFA(_v75,_v67,_v66,E0[8],_hc8,_v78,_v80,_v79); E0[8]=_v78; uint32_t _fg9=E2[9]^E1[9]; FG1[9]=_fg9; uint32_t _hc9=FG0[9]^(E3[9]&_fg9); uint32_t _v81=S1B(E3,9u); uint32_t _v82=(_v74)^(W7[9]); uint32_t _v83,_v84; HA1(_v81,A0[9],_v83,_v84); uint32_t _v85,_v87,_v86; MDFA(_v83,_v74,_v82,_v80,_v79,_v85,_v87,_v86); uint32_t _v88,_v90,_v89; MDFA(_v85,_v77,_v76,E0[9],_hc9,_v88,_v90,_v89); E0[9]=_v88; uint32_t _fg10=E2[10]^E1[10]; FG1[10]=_fg10; uint32_t _hc10=FG0[10]^(E3[10]&_fg10); uint32_t _v91=S1B(E3,10u); uint32_t _v92=(_v84)^(W7[10]); uint32_t _v93,_v94; HA1(_v91,A0[10],_v93,_v94); uint32_t _v95,_v97,_v96; MDFA(_v93,_v84,_v92,_v90,_v89,_v95,_v97,_v96); uint32_t _v98,_v100,_v99; MDFA(_v95,_v87,_v86,E0[10],_hc10,_v98,_v100,_v99); E0[10]=_v98; uint32_t _fg11=E2[11]^E1[11]; FG1[11]=_fg11; uint32_t _hc11=FG0[11]^(E3[11]&_fg11); uint32_t _v101=S1B(E3,11u); uint32_t _v102=(_v94)^(W7[11]); uint32_t _v103,_v104; HA1(_v101,A0[11],_v103,_v104); uint32_t _v105,_v107,_v106; MDFA(_v103,_v94,_v102,_v100,_v99,_v105,_v107,_v106); uint32_t _v108,_v110,_v109; MDFA(_v105,_v97,_v96,E0[11],_hc11,_v108,_v110,_v109); E0[11]=_v108; uint32_t _fg12=E2[12]^E1[12]; FG1[12]=_fg12; uint32_t _hc12=FG0[12]^(E3[12]&_fg12); uint32_t _v111=S1B(E3,12u); uint32_t _v112=(_v104)^(W7[12]); uint32_t _v113,_v114; HA(_v111,A0[12],_v113,_v114); uint32_t _v115,_v117,_v116; MDFA(_v113,_v104,_v112,_v110,_v109,_v115,_v117,_v116); uint32_t _v118,_v120,_v119; MDFA(_v115,_v107,_v106,E0[12],_hc12,_v118,_v120,_v119); E0[12]=_v118; uint32_t _fg13=E2[13]^E1[13]; FG1[13]=_fg13; uint32_t _hc13=FG0[13]^(E3[13]&_fg13); uint32_t _v121=S1B(E3,13u); uint32_t _v122=(_v114)^(W7[13]); uint32_t _v123,_v124; HA1(_v121,A0[13],_v123,_v124); uint32_t _v125,_v127,_v126; MDFA(_v123,_v114,_v122,_v120,_v119,_v125,_v127,_v126); uint32_t _v128,_v130,_v129; MDFA(_v125,_v117,_v116,E0[13],_hc13,_v128,_v130,_v129); E0[13]=_v128; uint32_t _fg14=E2[14]^E1[14]; FG1[14]=_fg14; uint32_t _hc14=FG0[14]^(E3[14]&_fg14); uint32_t _v131=S1B(E3,14u); uint32_t _v132=(_v124)^(W7[14]); uint32_t _v133,_v134; HA1(_v131,A0[14],_v133,_v134); uint32_t _v135,_v137,_v136; MDFA(_v133,_v124,_v132,_v130,_v129,_v135,_v137,_v136); uint32_t _v138,_v140,_v139; MDFA(_v135,_v127,_v126,E0[14],_hc14,_v138,_v140,_v139); E0[14]=_v138; uint32_t _fg15=E2[15]^E1[15]; FG1[15]=_fg15; uint32_t _hc15=FG0[15]^(E3[15]&_fg15); uint32_t _v141=S1B(E3,15u); uint32_t _v142=(_v134)^(W7[15]); uint32_t _v143,_v144; HA(_v141,A0[15],_v143,_v144); uint32_t _v145,_v147,_v146; MDFA(_v143,_v134,_v142,_v140,_v139,_v145,_v147,_v146); uint32_t _v148,_v150,_v149; MDFA(_v145,_v137,_v136,E0[15],_hc15,_v148,_v150,_v149); E0[15]=_v148; uint32_t _fg16=E2[16]^E1[16]; FG1[16]=_fg16; uint32_t _hc16=FG0[16]^(E3[16]&_fg16); uint32_t _v151=S1B(E3,16u); uint32_t _v152=(_v144)^(W7[16]); uint32_t _v153,_v154; HA(_v151,A0[16],_v153,_v154); uint32_t _v155,_v157,_v156; MDFA(_v153,_v144,_v152,_v150,_v149,_v155,_v157,_v156); uint32_t _v158,_v160,_v159; MDFA(_v155,_v147,_v146,E0[16],_hc16,_v158,_v160,_v159); E0[16]=_v158; uint32_t _fg17=E2[17]^E1[17]; FG1[17]=_fg17; uint32_t _hc17=FG0[17]^(E3[17]&_fg17); uint32_t _v161=S1B(E3,17u); uint32_t _v162=(_v154)^(W7[17]); uint32_t _v163,_v164; HA1(_v161,A0[17],_v163,_v164); uint32_t _v165,_v167,_v166; MDFA(_v163,_v154,_v162,_v160,_v159,_v165,_v167,_v166); uint32_t _v168,_v170,_v169; MDFA(_v165,_v157,_v156,E0[17],_hc17,_v168,_v170,_v169); E0[17]=_v168; uint32_t _fg18=E2[18]^E1[18]; FG1[18]=_fg18; uint32_t _hc18=FG0[18]^(E3[18]&_fg18); uint32_t _v171=S1B(E3,18u); uint32_t _v172=(_v164)^(W7[18]); uint32_t _v173,_v174; HA1(_v171,A0[18],_v173,_v174); uint32_t _v175,_v177,_v176; MDFA(_v173,_v164,_v172,_v170,_v169,_v175,_v177,_v176); uint32_t _v178,_v180,_v179; MDFA(_v175,_v167,_v166,E0[18],_hc18,_v178,_v180,_v179); E0[18]=_v178; uint32_t _fg19=E2[19]^E1[19]; FG1[19]=_fg19; uint32_t _hc19=FG0[19]^(E3[19]&_fg19); uint32_t _v181=S1B(E3,19u); uint32_t _v182=(_v174)^(W7[19]); uint32_t _v183,_v184; HA1(_v181,A0[19],_v183,_v184); uint32_t _v185,_v187,_v186; MDFA(_v183,_v174,_v182,_v180,_v179,_v185,_v187,_v186); uint32_t _v188,_v190,_v189; MDFA(_v185,_v177,_v176,E0[19],_hc19,_v188,_v190,_v189); E0[19]=_v188; uint32_t _fg20=E2[20]^E1[20]; FG1[20]=_fg20; uint32_t _hc20=FG0[20]^(E3[20]&_fg20); uint32_t _v191=S1B(E3,20u); uint32_t _v192=(_v184)^(W7[20]); uint32_t _v193,_v194; HA(_v191,A0[20],_v193,_v194); uint32_t _v195,_v197,_v196; MDFA(_v193,_v184,_v192,_v190,_v189,_v195,_v197,_v196); uint32_t _v198,_v200,_v199; MDFA(_v195,_v187,_v186,E0[20],_hc20,_v198,_v200,_v199); E0[20]=_v198; uint32_t _fg21=E2[21]^E1[21]; FG1[21]=_fg21; uint32_t _hc21=FG0[21]^(E3[21]&_fg21); uint32_t _v201=S1B(E3,21u); uint32_t _v202=(_v194)^(W7[21]); uint32_t _v203,_v204; HA1(_v201,A0[21],_v203,_v204); uint32_t _v205,_v207,_v206; MDFA(_v203,_v194,_v202,_v200,_v199,_v205,_v207,_v206); uint32_t _v208,_v210,_v209; MDFA(_v205,_v197,_v196,E0[21],_hc21,_v208,_v210,_v209); E0[21]=_v208; uint32_t _fg22=E2[22]^E1[22]; FG1[22]=_fg22; uint32_t _hc22=FG0[22]^(E3[22]&_fg22); uint32_t _v211=S1B(E3,22u); uint32_t _v212=(_v204)^(W7[22]); uint32_t _v213,_v214; HA(_v211,A0[22],_v213,_v214); uint32_t _v215,_v217,_v216; MDFA(_v213,_v204,_v212,_v210,_v209,_v215,_v217,_v216); uint32_t _v218,_v220,_v219; MDFA(_v215,_v207,_v206,E0[22],_hc22,_v218,_v220,_v219); E0[22]=_v218; uint32_t _fg23=E2[23]^E1[23]; FG1[23]=_fg23; uint32_t _hc23=FG0[23]^(E3[23]&_fg23); uint32_t _v221=S1B(E3,23u); uint32_t _v222=(_v214)^(W7[23]); uint32_t _v223,_v224; HA(_v221,A0[23],_v223,_v224); uint32_t _v225,_v227,_v226; MDFA(_v223,_v214,_v222,_v220,_v219,_v225,_v227,_v226); uint32_t _v228,_v230,_v229; MDFA(_v225,_v217,_v216,E0[23],_hc23,_v228,_v230,_v229); E0[23]=_v228; uint32_t _fg24=E2[24]^E1[24]; FG1[24]=_fg24; uint32_t _hc24=FG0[24]^(E3[24]&_fg24); uint32_t _v231=S1B(E3,24u); uint32_t _v232=(_v224)^(W7[24]); uint32_t _v233,_v234; HA(_v231,A0[24],_v233,_v234); uint32_t _v235,_v237,_v236; MDFA(_v233,_v224,_v232,_v230,_v229,_v235,_v237,_v236); uint32_t _v238,_v240,_v239; MDFA(_v235,_v227,_v226,E0[24],_hc24,_v238,_v240,_v239); E0[24]=_v238; uint32_t _fg25=E2[25]^E1[25]; FG1[25]=_fg25; uint32_t _hc25=FG0[25]^(E3[25]&_fg25); uint32_t _v241=S1B(E3,25u); uint32_t _v242=(_v234)^(W7[25]); uint32_t _v243,_v244; HA(_v241,A0[25],_v243,_v244); uint32_t _v245,_v247,_v246; MDFA(_v243,_v234,_v242,_v240,_v239,_v245,_v247,_v246); uint32_t _v248,_v250,_v249; MDFA(_v245,_v237,_v236,E0[25],_hc25,_v248,_v250,_v249); E0[25]=_v248; uint32_t _fg26=E2[26]^E1[26]; FG1[26]=_fg26; uint32_t _hc26=FG0[26]^(E3[26]&_fg26); uint32_t _v251=S1B(E3,26u); uint32_t _v252=(_v244)^(W7[26]); uint32_t _v253,_v254; HA(_v251,A0[26],_v253,_v254); uint32_t _v255,_v257,_v256; MDFA(_v253,_v244,_v252,_v250,_v249,_v255,_v257,_v256); uint32_t _v258,_v260,_v259; MDFA(_v255,_v247,_v246,E0[26],_hc26,_v258,_v260,_v259); E0[26]=_v258; uint32_t _fg27=E2[27]^E1[27]; FG1[27]=_fg27; uint32_t _hc27=FG0[27]^(E3[27]&_fg27); uint32_t _v261=S1B(E3,27u); uint32_t _v262=(_v254)^(W7[27]); uint32_t _v263,_v264; HA1(_v261,A0[27],_v263,_v264); uint32_t _v265,_v267,_v266; MDFA(_v263,_v254,_v262,_v260,_v259,_v265,_v267,_v266); uint32_t _v268,_v270,_v269; MDFA(_v265,_v257,_v256,E0[27],_hc27,_v268,_v270,_v269); E0[27]=_v268; uint32_t _fg28=E2[28]^E1[28]; FG1[28]=_fg28; uint32_t _hc28=FG0[28]^(E3[28]&_fg28); uint32_t _v271=S1B(E3,28u); uint32_t _v272=(_v264)^(W7[28]); uint32_t _v273,_v274; HA(_v271,A0[28],_v273,_v274); uint32_t _v275,_v277,_v276; MDFA(_v273,_v264,_v272,_v270,_v269,_v275,_v277,_v276); uint32_t _v278,_v280,_v279; MDFA(_v275,_v267,_v266,E0[28],_hc28,_v278,_v280,_v279); E0[28]=_v278; uint32_t _fg29=E2[29]^E1[29]; FG1[29]=_fg29; uint32_t _hc29=FG0[29]^(E3[29]&_fg29); uint32_t _v281=S1B(E3,29u); uint32_t _v282=(_v274)^(W7[29]); uint32_t _v283,_v284; HA1(_v281,A0[29],_v283,_v284); uint32_t _v285,_v287,_v286; MDFA(_v283,_v274,_v282,_v280,_v279,_v285,_v287,_v286); uint32_t _v288,_v290,_v289; MDFA(_v285,_v277,_v276,E0[29],_hc29,_v288,_v290,_v289); E0[29]=_v288; uint32_t _fg30=E2[30]^E1[30]; FG1[30]=_fg30; uint32_t _hc30=FG0[30]^(E3[30]&_fg30); uint32_t _v291=S1B(E3,30u); uint32_t _v292=(_v284)^(W7[30]); uint32_t _v293,_v294; HA1(_v291,A0[30],_v293,_v294); uint32_t _v295,_v296; MDFA_30(_v293,_v284,_v292,_v290,_v289,_v295,_v296); uint32_t _v297,_v298; MDFA_30(_v295,_v287,_v286,E0[30],_hc30,_v297,_v298); E0[30]=_v297; uint32_t _fg31=E2[31]^E1[31]; FG1[31]=_fg31; uint32_t _hc31=FG0[31]^(E3[31]&_fg31); E0[31]=(A0[31])^(S1B(E3,31u))^(W7[31])^(_hc31)^(_v294)^(_v296)^(_v298); } \
  W_SCHED_429(W8,W8,W9,W1,W6); \
  { uint32_t _fg0=E3[0]^E2[0]; FG0[0]=_fg0; uint32_t _hc0=FG1[0]^(E0[0]&_fg0); uint32_t _v1=S1B(E0,0u); uint32_t _v2=(W8[0])^(_v1); uint32_t _v3,_v5,_v4; MDFA(A1[0],W8[0],_v2,E1[0],_hc0,_v3,_v5,_v4); E1[0]=_v3; uint32_t _fg1=E3[1]^E2[1]; FG0[1]=_fg1; uint32_t _hc1=FG1[1]^(E0[1]&_fg1); uint32_t _v6=S1B(E0,1u); uint32_t _v7,_v9,_v8; PFA(W8[1],_v6,A1[1],_v7,_v9,_v8); uint32_t _v10,_v12,_v11; MDFA(_v7,_v5,_v4,E1[1],_hc1,_v10,_v12,_v11); E1[1]=_v10; uint32_t _fg2=E3[2]^E2[2]; FG0[2]=_fg2; uint32_t _hc2=FG1[2]^(E0[2]&_fg2); uint32_t _v13=S1B(E0,2u); uint32_t _v14,_v16,_v15; PFAP(W8[2],_v12,_v11,_v14,_v16,_v15); uint32_t _v17,_v18; FA(_v14,_v13,A1[2],_v17,_v18); uint32_t _v19,_v21,_v20; MDFA(_v17,_v9,_v8,E1[2],_hc2,_v19,_v21,_v20); E1[2]=_v19; uint32_t _fg3=E3[3]^E2[3]; FG0[3]=_fg3; uint32_t _hc3=FG1[3]^(E0[3]&_fg3); uint32_t _v22=S1B(E0,3u); uint32_t _v23=(_v18)^(W8[3]); uint32_t _v24,_v25; HA1(_v22,A1[3],_v24,_v25); uint32_t _v26,_v28,_v27; MDFA(_v24,_v18,_v23,_v21,_v20,_v26,_v28,_v27); uint32_t _v29,_v31,_v30; MDFA(_v26,_v16,_v15,E1[3],_hc3,_v29,_v31,_v30); E1[3]=_v29; uint32_t _fg4=E3[4]^E2[4]; FG0[4]=_fg4; uint32_t _hc4=FG1[4]^(E0[4]&_fg4); uint32_t _v32=S1B(E0,4u); uint32_t _v33=(_v25)^(W8[4]); uint32_t _v34,_v35; HA(_v32,A1[4],_v34,_v35); uint32_t _v36,_v38,_v37; MDFA(_v34,_v25,_v33,_v31,_v30,_v36,_v38,_v37); uint32_t _v39,_v41,_v40; MDFA(_v36,_v28,_v27,E1[4],_hc4,_v39,_v41,_v40); E1[4]=_v39; uint32_t _fg5=E3[5]^E2[5]; FG0[5]=_fg5; uint32_t _hc5=FG1[5]^(E0[5]&_fg5); uint32_t _v42=S1B(E0,5u); uint32_t _v43=(_v35)^(W8[5]); uint32_t _v44,_v45; HA1(_v42,A1[5],_v44,_v45); uint32_t _v46,_v48,_v47; MDFA(_v44,_v35,_v43,_v41,_v40,_v46,_v48,_v47); uint32_t _v49,_v51,_v50; MDFA(_v46,_v38,_v37,E1[5],_hc5,_v49,_v51,_v50); E1[5]=_v49; uint32_t _fg6=E3[6]^E2[6]; FG0[6]=_fg6; uint32_t _hc6=FG1[6]^(E0[6]&_fg6); uint32_t _v52=S1B(E0,6u); uint32_t _v53=(_v45)^(W8[6]); uint32_t _v54,_v55; HA1(_v52,A1[6],_v54,_v55); uint32_t _v56,_v58,_v57; MDFA(_v54,_v45,_v53,_v51,_v50,_v56,_v58,_v57); uint32_t _v59,_v61,_v60; MDFA(_v56,_v48,_v47,E1[6],_hc6,_v59,_v61,_v60); E1[6]=_v59; uint32_t _fg7=E3[7]^E2[7]; FG0[7]=_fg7; uint32_t _hc7=FG1[7]^(E0[7]&_fg7); uint32_t _v62=S1B(E0,7u); uint32_t _v63=(_v55)^(W8[7]); uint32_t _v64,_v65; HA1(_v62,A1[7],_v64,_v65); uint32_t _v66,_v68,_v67; MDFA(_v64,_v55,_v63,_v61,_v60,_v66,_v68,_v67); uint32_t _v69,_v71,_v70; MDFA(_v66,_v58,_v57,E1[7],_hc7,_v69,_v71,_v70); E1[7]=_v69; uint32_t _fg8=E3[8]^E2[8]; FG0[8]=_fg8; uint32_t _hc8=FG1[8]^(E0[8]&_fg8); uint32_t _v72=S1B(E0,8u); uint32_t _v73=(_v65)^(W8[8]); uint32_t _v74,_v75; HA(_v72,A1[8],_v74,_v75); uint32_t _v76,_v78,_v77; MDFA(_v74,_v65,_v73,_v71,_v70,_v76,_v78,_v77); uint32_t _v79,_v81,_v80; MDFA(_v76,_v68,_v67,E1[8],_hc8,_v79,_v81,_v80); E1[8]=_v79; uint32_t _fg9=E3[9]^E2[9]; FG0[9]=_fg9; uint32_t _hc9=FG1[9]^(E0[9]&_fg9); uint32_t _v82=S1B(E0,9u); uint32_t _v83=(_v75)^(W8[9]); uint32_t _v84,_v85; HA1(_v82,A1[9],_v84,_v85); uint32_t _v86,_v88,_v87; MDFA(_v84,_v75,_v83,_v81,_v80,_v86,_v88,_v87); uint32_t _v89,_v91,_v90; MDFA(_v86,_v78,_v77,E1[9],_hc9,_v89,_v91,_v90); E1[9]=_v89; uint32_t _fg10=E3[10]^E2[10]; FG0[10]=_fg10; uint32_t _hc10=FG1[10]^(E0[10]&_fg10); uint32_t _v92=S1B(E0,10u); uint32_t _v93=(_v85)^(W8[10]); uint32_t _v94,_v95; HA(_v92,A1[10],_v94,_v95); uint32_t _v96,_v98,_v97; MDFA(_v94,_v85,_v93,_v91,_v90,_v96,_v98,_v97); uint32_t _v99,_v101,_v100; MDFA(_v96,_v88,_v87,E1[10],_hc10,_v99,_v101,_v100); E1[10]=_v99; uint32_t _fg11=E3[11]^E2[11]; FG0[11]=_fg11; uint32_t _hc11=FG1[11]^(E0[11]&_fg11); uint32_t _v102=S1B(E0,11u); uint32_t _v103=(_v95)^(W8[11]); uint32_t _v104,_v105; HA(_v102,A1[11],_v104,_v105); uint32_t _v106,_v108,_v107; MDFA(_v104,_v95,_v103,_v101,_v100,_v106,_v108,_v107); uint32_t _v109,_v111,_v110; MDFA(_v106,_v98,_v97,E1[11],_hc11,_v109,_v111,_v110); E1[11]=_v109; uint32_t _fg12=E3[12]^E2[12]; FG0[12]=_fg12; uint32_t _hc12=FG1[12]^(E0[12]&_fg12); uint32_t _v112=S1B(E0,12u); uint32_t _v113=(_v105)^(W8[12]); uint32_t _v114,_v115; HA(_v112,A1[12],_v114,_v115); uint32_t _v116,_v118,_v117; MDFA(_v114,_v105,_v113,_v111,_v110,_v116,_v118,_v117); uint32_t _v119,_v121,_v120; MDFA(_v116,_v108,_v107,E1[12],_hc12,_v119,_v121,_v120); E1[12]=_v119; uint32_t _fg13=E3[13]^E2[13]; FG0[13]=_fg13; uint32_t _hc13=FG1[13]^(E0[13]&_fg13); uint32_t _v122=S1B(E0,13u); uint32_t _v123=(_v115)^(W8[13]); uint32_t _v124,_v125; HA(_v122,A1[13],_v124,_v125); uint32_t _v126,_v128,_v127; MDFA(_v124,_v115,_v123,_v121,_v120,_v126,_v128,_v127); uint32_t _v129,_v131,_v130; MDFA(_v126,_v118,_v117,E1[13],_hc13,_v129,_v131,_v130); E1[13]=_v129; uint32_t _fg14=E3[14]^E2[14]; FG0[14]=_fg14; uint32_t _hc14=FG1[14]^(E0[14]&_fg14); uint32_t _v132=S1B(E0,14u); uint32_t _v133=(_v125)^(W8[14]); uint32_t _v134,_v135; HA(_v132,A1[14],_v134,_v135); uint32_t _v136,_v138,_v137; MDFA(_v134,_v125,_v133,_v131,_v130,_v136,_v138,_v137); uint32_t _v139,_v141,_v140; MDFA(_v136,_v128,_v127,E1[14],_hc14,_v139,_v141,_v140); E1[14]=_v139; uint32_t _fg15=E3[15]^E2[15]; FG0[15]=_fg15; uint32_t _hc15=FG1[15]^(E0[15]&_fg15); uint32_t _v142=S1B(E0,15u); uint32_t _v143=(_v135)^(W8[15]); uint32_t _v144,_v145; HA1(_v142,A1[15],_v144,_v145); uint32_t _v146,_v148,_v147; MDFA(_v144,_v135,_v143,_v141,_v140,_v146,_v148,_v147); uint32_t _v149,_v151,_v150; MDFA(_v146,_v138,_v137,E1[15],_hc15,_v149,_v151,_v150); E1[15]=_v149; uint32_t _fg16=E3[16]^E2[16]; FG0[16]=_fg16; uint32_t _hc16=FG1[16]^(E0[16]&_fg16); uint32_t _v152=S1B(E0,16u); uint32_t _v153=(_v145)^(W8[16]); uint32_t _v154,_v155; HA1(_v152,A1[16],_v154,_v155); uint32_t _v156,_v158,_v157; MDFA(_v154,_v145,_v153,_v151,_v150,_v156,_v158,_v157); uint32_t _v159,_v161,_v160; MDFA(_v156,_v148,_v147,E1[16],_hc16,_v159,_v161,_v160); E1[16]=_v159; uint32_t _fg17=E3[17]^E2[17]; FG0[17]=_fg17; uint32_t _hc17=FG1[17]^(E0[17]&_fg17); uint32_t _v162=S1B(E0,17u); uint32_t _v163=(_v155)^(W8[17]); uint32_t _v164,_v165; HA1(_v162,A1[17],_v164,_v165); uint32_t _v166,_v168,_v167; MDFA(_v164,_v155,_v163,_v161,_v160,_v166,_v168,_v167); uint32_t _v169,_v171,_v170; MDFA(_v166,_v158,_v157,E1[17],_hc17,_v169,_v171,_v170); E1[17]=_v169; uint32_t _fg18=E3[18]^E2[18]; FG0[18]=_fg18; uint32_t _hc18=FG1[18]^(E0[18]&_fg18); uint32_t _v172=S1B(E0,18u); uint32_t _v173=(_v165)^(W8[18]); uint32_t _v174,_v175; HA1(_v172,A1[18],_v174,_v175); uint32_t _v176,_v178,_v177; MDFA(_v174,_v165,_v173,_v171,_v170,_v176,_v178,_v177); uint32_t _v179,_v181,_v180; MDFA(_v176,_v168,_v167,E1[18],_hc18,_v179,_v181,_v180); E1[18]=_v179; uint32_t _fg19=E3[19]^E2[19]; FG0[19]=_fg19; uint32_t _hc19=FG1[19]^(E0[19]&_fg19); uint32_t _v182=S1B(E0,19u); uint32_t _v183=(_v175)^(W8[19]); uint32_t _v184,_v185; HA1(_v182,A1[19],_v184,_v185); uint32_t _v186,_v188,_v187; MDFA(_v184,_v175,_v183,_v181,_v180,_v186,_v188,_v187); uint32_t _v189,_v191,_v190; MDFA(_v186,_v178,_v177,E1[19],_hc19,_v189,_v191,_v190); E1[19]=_v189; uint32_t _fg20=E3[20]^E2[20]; FG0[20]=_fg20; uint32_t _hc20=FG1[20]^(E0[20]&_fg20); uint32_t _v192=S1B(E0,20u); uint32_t _v193=(_v185)^(W8[20]); uint32_t _v194,_v195; HA(_v192,A1[20],_v194,_v195); uint32_t _v196,_v198,_v197; MDFA(_v194,_v185,_v193,_v191,_v190,_v196,_v198,_v197); uint32_t _v199,_v201,_v200; MDFA(_v196,_v188,_v187,E1[20],_hc20,_v199,_v201,_v200); E1[20]=_v199; uint32_t _fg21=E3[21]^E2[21]; FG0[21]=_fg21; uint32_t _hc21=FG1[21]^(E0[21]&_fg21); uint32_t _v202=S1B(E0,21u); uint32_t _v203=(_v195)^(W8[21]); uint32_t _v204,_v205; HA(_v202,A1[21],_v204,_v205); uint32_t _v206,_v208,_v207; MDFA(_v204,_v195,_v203,_v201,_v200,_v206,_v208,_v207); uint32_t _v209,_v211,_v210; MDFA(_v206,_v198,_v197,E1[21],_hc21,_v209,_v211,_v210); E1[21]=_v209; uint32_t _fg22=E3[22]^E2[22]; FG0[22]=_fg22; uint32_t _hc22=FG1[22]^(E0[22]&_fg22); uint32_t _v212=S1B(E0,22u); uint32_t _v213=(_v205)^(W8[22]); uint32_t _v214,_v215; HA(_v212,A1[22],_v214,_v215); uint32_t _v216,_v218,_v217; MDFA(_v214,_v205,_v213,_v211,_v210,_v216,_v218,_v217); uint32_t _v219,_v221,_v220; MDFA(_v216,_v208,_v207,E1[22],_hc22,_v219,_v221,_v220); E1[22]=_v219; uint32_t _fg23=E3[23]^E2[23]; FG0[23]=_fg23; uint32_t _hc23=FG1[23]^(E0[23]&_fg23); uint32_t _v222=S1B(E0,23u); uint32_t _v223=(_v215)^(W8[23]); uint32_t _v224,_v225; HA1(_v222,A1[23],_v224,_v225); uint32_t _v226,_v228,_v227; MDFA(_v224,_v215,_v223,_v221,_v220,_v226,_v228,_v227); uint32_t _v229,_v231,_v230; MDFA(_v226,_v218,_v217,E1[23],_hc23,_v229,_v231,_v230); E1[23]=_v229; uint32_t _fg24=E3[24]^E2[24]; FG0[24]=_fg24; uint32_t _hc24=FG1[24]^(E0[24]&_fg24); uint32_t _v232=S1B(E0,24u); uint32_t _v233=(_v225)^(W8[24]); uint32_t _v234,_v235; HA(_v232,A1[24],_v234,_v235); uint32_t _v236,_v238,_v237; MDFA(_v234,_v225,_v233,_v231,_v230,_v236,_v238,_v237); uint32_t _v239,_v241,_v240; MDFA(_v236,_v228,_v227,E1[24],_hc24,_v239,_v241,_v240); E1[24]=_v239; uint32_t _fg25=E3[25]^E2[25]; FG0[25]=_fg25; uint32_t _hc25=FG1[25]^(E0[25]&_fg25); uint32_t _v242=S1B(E0,25u); uint32_t _v243=(_v235)^(W8[25]); uint32_t _v244,_v245; HA(_v242,A1[25],_v244,_v245); uint32_t _v246,_v248,_v247; MDFA(_v244,_v235,_v243,_v241,_v240,_v246,_v248,_v247); uint32_t _v249,_v251,_v250; MDFA(_v246,_v238,_v237,E1[25],_hc25,_v249,_v251,_v250); E1[25]=_v249; uint32_t _fg26=E3[26]^E2[26]; FG0[26]=_fg26; uint32_t _hc26=FG1[26]^(E0[26]&_fg26); uint32_t _v252=S1B(E0,26u); uint32_t _v253=(_v245)^(W8[26]); uint32_t _v254,_v255; HA1(_v252,A1[26],_v254,_v255); uint32_t _v256,_v258,_v257; MDFA(_v254,_v245,_v253,_v251,_v250,_v256,_v258,_v257); uint32_t _v259,_v261,_v260; MDFA(_v256,_v248,_v247,E1[26],_hc26,_v259,_v261,_v260); E1[26]=_v259; uint32_t _fg27=E3[27]^E2[27]; FG0[27]=_fg27; uint32_t _hc27=FG1[27]^(E0[27]&_fg27); uint32_t _v262=S1B(E0,27u); uint32_t _v263=(_v255)^(W8[27]); uint32_t _v264,_v265; HA(_v262,A1[27],_v264,_v265); uint32_t _v266,_v268,_v267; MDFA(_v264,_v255,_v263,_v261,_v260,_v266,_v268,_v267); uint32_t _v269,_v271,_v270; MDFA(_v266,_v258,_v257,E1[27],_hc27,_v269,_v271,_v270); E1[27]=_v269; uint32_t _fg28=E3[28]^E2[28]; FG0[28]=_fg28; uint32_t _hc28=FG1[28]^(E0[28]&_fg28); uint32_t _v272=S1B(E0,28u); uint32_t _v273=(_v265)^(W8[28]); uint32_t _v274,_v275; HA1(_v272,A1[28],_v274,_v275); uint32_t _v276,_v278,_v277; MDFA(_v274,_v265,_v273,_v271,_v270,_v276,_v278,_v277); uint32_t _v279,_v281,_v280; MDFA(_v276,_v268,_v267,E1[28],_hc28,_v279,_v281,_v280); E1[28]=_v279; uint32_t _fg29=E3[29]^E2[29]; FG0[29]=_fg29; uint32_t _hc29=FG1[29]^(E0[29]&_fg29); uint32_t _v282=S1B(E0,29u); uint32_t _v283=(_v275)^(W8[29]); uint32_t _v284,_v285; HA1(_v282,A1[29],_v284,_v285); uint32_t _v286,_v288,_v287; MDFA(_v284,_v275,_v283,_v281,_v280,_v286,_v288,_v287); uint32_t _v289,_v291,_v290; MDFA(_v286,_v278,_v277,E1[29],_hc29,_v289,_v291,_v290); E1[29]=_v289; uint32_t _fg30=E3[30]^E2[30]; FG0[30]=_fg30; uint32_t _hc30=FG1[30]^(E0[30]&_fg30); uint32_t _v292=S1B(E0,30u); uint32_t _v293=(_v285)^(W8[30]); uint32_t _v294,_v295; HA1(_v292,A1[30],_v294,_v295); uint32_t _v296,_v297; MDFA_30(_v294,_v285,_v293,_v291,_v290,_v296,_v297); uint32_t _v298,_v299; MDFA_30(_v296,_v288,_v287,E1[30],_hc30,_v298,_v299); E1[30]=_v298; uint32_t _fg31=E3[31]^E2[31]; FG0[31]=_fg31; uint32_t _hc31=FG1[31]^(E0[31]&_fg31); E1[31]=(A1[31])^(S1B(E0,31u))^(W8[31])^(_hc31)^(_v295)^(_v297)^(_v299); } \
  { uint32_t _v1=((~E1[0])&E3[0]); uint32_t _v2=s0B_L(W10,0u); uint32_t _v3=s1B_L(W7,0u); uint32_t _v4=(_v3)^(W2[0]); uint32_t _v5=(_v2)^(W9[0]); uint32_t _v6,_v7; HA(_v1,E2[0],_v6,_v7); uint32_t _v8,_v10,_v9; MDFA(_v6,_v2,_v5,_v3,_v4,_v8,_v10,_v9); T1A[0]=_v8; uint32_t _v11=((~E1[1])&E3[1]); uint32_t _v12=s0B_L(W10,1u); uint32_t _v13=s1B_L(W7,1u); uint32_t _v14=(_v7)^(_v13); uint32_t _v15=(W2[1])^(_v12); uint32_t _v16=(W9[1])^(_v11); uint32_t _v17,_v19,_v18; MDFA(E2[1],W9[1],_v16,W2[1],_v15,_v17,_v19,_v18); uint32_t _v20,_v22,_v21; MDFA(_v17,_v7,_v14,_v10,_v9,_v20,_v22,_v21); T1A[1]=_v20; uint32_t _v23=((~E1[2])&E3[2]); uint32_t _v24=s0B_L(W10,2u); uint32_t _v25=s1B_L(W7,2u); uint32_t _v26=(_v25)^(W2[2]); uint32_t _v27=(_v24)^(W9[2]); uint32_t _v28,_v29; HA(_v23,E2[2],_v28,_v29); uint32_t _v30,_v32,_v31; MDFA(_v28,_v24,_v27,_v25,_v26,_v30,_v32,_v31); uint32_t _v33,_v35,_v34; MDFA(_v30,_v22,_v21,_v19,_v18,_v33,_v35,_v34); T1A[2]=_v33; uint32_t _v36=((~E1[3])&E3[3]); uint32_t _v37=s0B_L(W10,3u); uint32_t _v38=s1B_L(W7,3u); uint32_t _v39=(_v29)^(_v38); uint32_t _v40=(W2[3])^(_v37); uint32_t _v41,_v42; FA(W9[3],_v36,E2[3],_v41,_v42); uint32_t _v43,_v45,_v44; MDFA(_v41,W2[3],_v40,_v29,_v39,_v43,_v45,_v44); uint32_t _v46,_v48,_v47; MDFA(_v43,_v35,_v34,_v32,_v31,_v46,_v48,_v47); T1A[3]=_v46; uint32_t _v49=((~E1[4])&E3[4]); uint32_t _v50=s0B_L(W10,4u); uint32_t _v51=s1B_L(W7,4u); uint32_t _v52=(_v42)^(_v51); uint32_t _v53=(W2[4])^(_v50); uint32_t _v54,_v55; FA(W9[4],_v49,E2[4],_v54,_v55); uint32_t _v56,_v58,_v57; MDFA(_v54,W2[4],_v53,_v42,_v52,_v56,_v58,_v57); uint32_t _v59,_v61,_v60; MDFA(_v56,_v48,_v47,_v45,_v44,_v59,_v61,_v60); T1A[4]=_v59; uint32_t _v62=((~E1[5])&E3[5]); uint32_t _v63=s0B_L(W10,5u); uint32_t _v64=s1B_L(W7,5u); uint32_t _v65=(_v55)^(_v64); uint32_t _v66=(W2[5])^(_v63); uint32_t _v67,_v68; FA(W9[5],_v62,E2[5],_v67,_v68); uint32_t _v69,_v71,_v70; MDFA(_v67,W2[5],_v66,_v55,_v65,_v69,_v71,_v70); uint32_t _v72,_v74,_v73; MDFA(_v69,_v61,_v60,_v58,_v57,_v72,_v74,_v73); T1A[5]=_v72; uint32_t _v75=((~E1[6])&E3[6]); uint32_t _v76=s0B_L(W10,6u); uint32_t _v77=s1B_L(W7,6u); uint32_t _v78=(_v68)^(_v77); uint32_t _v79=(W2[6])^(_v76); uint32_t _v80,_v81; FA(W9[6],_v75,E2[6],_v80,_v81); uint32_t _v82,_v84,_v83; MDFA(_v80,W2[6],_v79,_v68,_v78,_v82,_v84,_v83); uint32_t _v85,_v87,_v86; MDFA(_v82,_v74,_v73,_v71,_v70,_v85,_v87,_v86); T1A[6]=_v85; uint32_t _v88=((~E1[7])&E3[7]); uint32_t _v89=s0B_L(W10,7u); uint32_t _v90=s1B_L(W7,7u); uint32_t _v91=(_v81)^(_v90); uint32_t _v92=(W2[7])^(_v89); uint32_t _v93,_v94; FA(W9[7],_v88,E2[7],_v93,_v94); uint32_t _v95,_v97,_v96; MDFA(_v93,W2[7],_v92,_v81,_v91,_v95,_v97,_v96); uint32_t _v98,_v100,_v99; MDFA(_v95,_v87,_v86,_v84,_v83,_v98,_v100,_v99); T1A[7]=_v98; uint32_t _v101=((~E1[8])&E3[8]); uint32_t _v102=s0B_L(W10,8u); uint32_t _v103=s1B_L(W7,8u); uint32_t _v104=(_v94)^(_v103); uint32_t _v105=(W2[8])^(_v102); uint32_t _v106,_v107; FA(W9[8],_v101,E2[8],_v106,_v107); uint32_t _v108,_v110,_v109; MDFA(_v106,W2[8],_v105,_v94,_v104,_v108,_v110,_v109); uint32_t _v111,_v113,_v112; MDFA(_v108,_v100,_v99,_v97,_v96,_v111,_v113,_v112); T1A[8]=_v111; uint32_t _v114=((~E1[9])&E3[9]); uint32_t _v115=s0B_L(W10,9u); uint32_t _v116=s1B_L(W7,9u); uint32_t _v117=(_v107)^(_v116); uint32_t _v118=(W2[9])^(_v115); uint32_t _v119,_v120; FA(W9[9],_v114,E2[9],_v119,_v120); uint32_t _v121,_v123,_v122; MDFA(_v119,W2[9],_v118,_v107,_v117,_v121,_v123,_v122); uint32_t _v124,_v126,_v125; MDFA(_v121,_v113,_v112,_v110,_v109,_v124,_v126,_v125); T1A[9]=_v124; uint32_t _v127=((~E1[10])&E3[10]); uint32_t _v128=s0B_L(W10,10u); uint32_t _v129=s1B_L(W7,10u); uint32_t _v130=(_v120)^(_v129); uint32_t _v131=(W2[10])^(_v128); uint32_t _v132,_v133; FA(W9[10],_v127,E2[10],_v132,_v133); uint32_t _v134,_v136,_v135; MDFA(_v132,W2[10],_v131,_v120,_v130,_v134,_v136,_v135); uint32_t _v137,_v139,_v138; MDFA(_v134,_v126,_v125,_v123,_v122,_v137,_v139,_v138); T1A[10]=_v137; uint32_t _v140=((~E1[11])&E3[11]); uint32_t _v141=s0B_L(W10,11u); uint32_t _v142=s1B_L(W7,11u); uint32_t _v143=(_v133)^(_v142); uint32_t _v144=(W2[11])^(_v141); uint32_t _v145,_v146; FA(W9[11],_v140,E2[11],_v145,_v146); uint32_t _v147,_v149,_v148; MDFA(_v145,W2[11],_v144,_v133,_v143,_v147,_v149,_v148); uint32_t _v150,_v152,_v151; MDFA(_v147,_v139,_v138,_v136,_v135,_v150,_v152,_v151); T1A[11]=_v150; uint32_t _v153=((~E1[12])&E3[12]); uint32_t _v154=s0B_L(W10,12u); uint32_t _v155=s1B_L(W7,12u); uint32_t _v156=(_v146)^(_v155); uint32_t _v157=(W2[12])^(_v154); uint32_t _v158,_v159; FA(W9[12],_v153,E2[12],_v158,_v159); uint32_t _v160,_v162,_v161; MDFA(_v158,W2[12],_v157,_v146,_v156,_v160,_v162,_v161); uint32_t _v163,_v165,_v164; MDFA(_v160,_v152,_v151,_v149,_v148,_v163,_v165,_v164); T1A[12]=_v163; uint32_t _v166=((~E1[13])&E3[13]); uint32_t _v167=s0B_L(W10,13u); uint32_t _v168=s1B_L(W7,13u); uint32_t _v169=(_v159)^(_v168); uint32_t _v170=(W2[13])^(_v167); uint32_t _v171,_v172; FA(W9[13],_v166,E2[13],_v171,_v172); uint32_t _v173,_v175,_v174; MDFA(_v171,W2[13],_v170,_v159,_v169,_v173,_v175,_v174); uint32_t _v176,_v178,_v177; MDFA(_v173,_v165,_v164,_v162,_v161,_v176,_v178,_v177); T1A[13]=_v176; uint32_t _v179=((~E1[14])&E3[14]); uint32_t _v180=s0B_L(W10,14u); uint32_t _v181=s1B_L(W7,14u); uint32_t _v182=(_v172)^(_v181); uint32_t _v183=(W2[14])^(_v180); uint32_t _v184,_v185; FA(W9[14],_v179,E2[14],_v184,_v185); uint32_t _v186,_v188,_v187; MDFA(_v184,W2[14],_v183,_v172,_v182,_v186,_v188,_v187); uint32_t _v189,_v191,_v190; MDFA(_v186,_v178,_v177,_v175,_v174,_v189,_v191,_v190); T1A[14]=_v189; uint32_t _v192=((~E1[15])&E3[15]); uint32_t _v193=s0B_L(W10,15u); uint32_t _v194=s1B_L(W7,15u); uint32_t _v195=(_v185)^(_v194); uint32_t _v196=(W2[15])^(_v193); uint32_t _v197,_v198; FA(W9[15],_v192,E2[15],_v197,_v198); uint32_t _v199,_v201,_v200; MDFA(_v197,W2[15],_v196,_v185,_v195,_v199,_v201,_v200); uint32_t _v202,_v204,_v203; MDFA(_v199,_v191,_v190,_v188,_v187,_v202,_v204,_v203); T1A[15]=_v202; uint32_t _v205=((~E1[16])&E3[16]); uint32_t _v206=s0B_L(W10,16u); uint32_t _v207=s1B_L(W7,16u); uint32_t _v208=(_v198)^(_v207); uint32_t _v209=(W2[16])^(_v206); uint32_t _v210,_v211; FA(W9[16],_v205,E2[16],_v210,_v211); uint32_t _v212,_v214,_v213; MDFA(_v210,W2[16],_v209,_v198,_v208,_v212,_v214,_v213); uint32_t _v215,_v217,_v216; MDFA(_v212,_v204,_v203,_v201,_v200,_v215,_v217,_v216); T1A[16]=_v215; uint32_t _v218=((~E1[17])&E3[17]); uint32_t _v219=s0B_L(W10,17u); uint32_t _v220=s1B_L(W7,17u); uint32_t _v221=(_v211)^(_v220); uint32_t _v222=(W2[17])^(_v219); uint32_t _v223,_v224; FA(W9[17],_v218,E2[17],_v223,_v224); uint32_t _v225,_v227,_v226; MDFA(_v223,W2[17],_v222,_v211,_v221,_v225,_v227,_v226); uint32_t _v228,_v230,_v229; MDFA(_v225,_v217,_v216,_v214,_v213,_v228,_v230,_v229); T1A[17]=_v228; uint32_t _v231=((~E1[18])&E3[18]); uint32_t _v232=s0B_L(W10,18u); uint32_t _v233=s1B_L(W7,18u); uint32_t _v234=(_v224)^(_v233); uint32_t _v235=(W2[18])^(_v232); uint32_t _v236,_v237; FA(W9[18],_v231,E2[18],_v236,_v237); uint32_t _v238,_v240,_v239; MDFA(_v236,W2[18],_v235,_v224,_v234,_v238,_v240,_v239); uint32_t _v241,_v243,_v242; MDFA(_v238,_v230,_v229,_v227,_v226,_v241,_v243,_v242); T1A[18]=_v241; uint32_t _v244=((~E1[19])&E3[19]); uint32_t _v245=s0B_L(W10,19u); uint32_t _v246=s1B_L(W7,19u); uint32_t _v247=(_v237)^(_v246); uint32_t _v248=(W2[19])^(_v245); uint32_t _v249,_v250; FA(W9[19],_v244,E2[19],_v249,_v250); uint32_t _v251,_v253,_v252; MDFA(_v249,W2[19],_v248,_v237,_v247,_v251,_v253,_v252); uint32_t _v254,_v256,_v255; MDFA(_v251,_v243,_v242,_v240,_v239,_v254,_v256,_v255); T1A[19]=_v254; uint32_t _v257=((~E1[20])&E3[20]); uint32_t _v258=s0B_L(W10,20u); uint32_t _v259=s1B_L(W7,20u); uint32_t _v260=(_v250)^(_v259); uint32_t _v261=(W2[20])^(_v258); uint32_t _v262,_v263; FA(W9[20],_v257,E2[20],_v262,_v263); uint32_t _v264,_v266,_v265; MDFA(_v262,W2[20],_v261,_v250,_v260,_v264,_v266,_v265); uint32_t _v267,_v269,_v268; MDFA(_v264,_v256,_v255,_v253,_v252,_v267,_v269,_v268); T1A[20]=_v267; uint32_t _v270=((~E1[21])&E3[21]); uint32_t _v271=s0B_L(W10,21u); uint32_t _v272=s1B_L(W7,21u); uint32_t _v273=(_v263)^(_v272); uint32_t _v274=(W2[21])^(_v271); uint32_t _v275,_v276; FA(W9[21],_v270,E2[21],_v275,_v276); uint32_t _v277,_v279,_v278; MDFA(_v275,W2[21],_v274,_v263,_v273,_v277,_v279,_v278); uint32_t _v280,_v282,_v281; MDFA(_v277,_v269,_v268,_v266,_v265,_v280,_v282,_v281); T1A[21]=_v280; uint32_t _v283=((~E1[22])&E3[22]); uint32_t _v284=s0B_L(W10,22u); uint32_t _v285=s1B_H(W7,22u); uint32_t _v286=(_v276)^(_v285); uint32_t _v287=(W2[22])^(_v284); uint32_t _v288,_v289; FA(W9[22],_v283,E2[22],_v288,_v289); uint32_t _v290,_v292,_v291; MDFA(_v288,W2[22],_v287,_v276,_v286,_v290,_v292,_v291); uint32_t _v293,_v295,_v294; MDFA(_v290,_v282,_v281,_v279,_v278,_v293,_v295,_v294); T1A[22]=_v293; uint32_t _v296=((~E1[23])&E3[23]); uint32_t _v297=s0B_L(W10,23u); uint32_t _v298=s1B_H(W7,23u); uint32_t _v299=(_v289)^(_v298); uint32_t _v300=(W2[23])^(_v297); uint32_t _v301,_v302; FA(W9[23],_v296,E2[23],_v301,_v302); uint32_t _v303,_v305,_v304; MDFA(_v301,W2[23],_v300,_v289,_v299,_v303,_v305,_v304); uint32_t _v306,_v308,_v307; MDFA(_v303,_v295,_v294,_v292,_v291,_v306,_v308,_v307); T1A[23]=_v306; uint32_t _v309=((~E1[24])&E3[24]); uint32_t _v310=s0B_L(W10,24u); uint32_t _v311=s1B_H(W7,24u); uint32_t _v312=(_v302)^(_v311); uint32_t _v313=(W2[24])^(_v310); uint32_t _v314,_v315; FA(W9[24],_v309,E2[24],_v314,_v315); uint32_t _v316,_v318,_v317; MDFA(_v314,W2[24],_v313,_v302,_v312,_v316,_v318,_v317); uint32_t _v319,_v321,_v320; MDFA(_v316,_v308,_v307,_v305,_v304,_v319,_v321,_v320); T1A[24]=_v319; uint32_t _v322=((~E1[25])&E3[25]); uint32_t _v323=s0B_L(W10,25u); uint32_t _v324=s1B_H(W7,25u); uint32_t _v325=(_v315)^(_v324); uint32_t _v326=(W2[25])^(_v323); uint32_t _v327,_v328; FA(W9[25],_v322,E2[25],_v327,_v328); uint32_t _v329,_v331,_v330; MDFA(_v327,W2[25],_v326,_v315,_v325,_v329,_v331,_v330); uint32_t _v332,_v334,_v333; MDFA(_v329,_v321,_v320,_v318,_v317,_v332,_v334,_v333); T1A[25]=_v332; uint32_t _v335=((~E1[26])&E3[26]); uint32_t _v336=s0B_L(W10,26u); uint32_t _v337=s1B_H(W7,26u); uint32_t _v338=(_v328)^(_v337); uint32_t _v339=(W2[26])^(_v336); uint32_t _v340,_v341; FA(W9[26],_v335,E2[26],_v340,_v341); uint32_t _v342,_v344,_v343; MDFA(_v340,W2[26],_v339,_v328,_v338,_v342,_v344,_v343); uint32_t _v345,_v347,_v346; MDFA(_v342,_v334,_v333,_v331,_v330,_v345,_v347,_v346); T1A[26]=_v345; uint32_t _v348=((~E1[27])&E3[27]); uint32_t _v349=s0B_L(W10,27u); uint32_t _v350=s1B_H(W7,27u); uint32_t _v351=(_v341)^(_v350); uint32_t _v352=(W2[27])^(_v349); uint32_t _v353,_v354; FA(W9[27],_v348,E2[27],_v353,_v354); uint32_t _v355,_v357,_v356; MDFA(_v353,W2[27],_v352,_v341,_v351,_v355,_v357,_v356); uint32_t _v358,_v360,_v359; MDFA(_v355,_v347,_v346,_v344,_v343,_v358,_v360,_v359); T1A[27]=_v358; uint32_t _v361=((~E1[28])&E3[28]); uint32_t _v362=s0B_L(W10,28u); uint32_t _v363=s1B_H(W7,28u); uint32_t _v364=(_v354)^(_v363); uint32_t _v365=(W2[28])^(_v362); uint32_t _v366,_v367; FA(W9[28],_v361,E2[28],_v366,_v367); uint32_t _v368,_v370,_v369; MDFA(_v366,W2[28],_v365,_v354,_v364,_v368,_v370,_v369); uint32_t _v371,_v373,_v372; MDFA(_v368,_v360,_v359,_v357,_v356,_v371,_v373,_v372); T1A[28]=_v371; uint32_t _v374=((~E1[29])&E3[29]); uint32_t _v375=s0B_H(W10,29u); uint32_t _v376=s1B_H(W7,29u); uint32_t _v377=(_v367)^(_v376); uint32_t _v378=(W2[29])^(_v375); uint32_t _v379,_v380; FA(W9[29],_v374,E2[29],_v379,_v380); uint32_t _v381,_v383,_v382; MDFA(_v379,W2[29],_v378,_v367,_v377,_v381,_v383,_v382); uint32_t _v384,_v386,_v385; MDFA(_v381,_v373,_v372,_v370,_v369,_v384,_v386,_v385); T1A[29]=_v384; uint32_t _v387=((~E1[30])&E3[30]); uint32_t _v388=s0B_H(W10,30u); uint32_t _v389=s1B_H(W7,30u); uint32_t _v390=(_v380)^(_v389); uint32_t _v391=(W2[30])^(_v388); uint32_t _v392,_v393; FA(W9[30],_v387,E2[30],_v392,_v393); uint32_t _v394,_v395; MDFA_30(_v392,W2[30],_v391,_v380,_v390,_v394,_v395); uint32_t _v396,_v397; MDFA_30(_v394,_v386,_v385,_v383,_v382,_v396,_v397); T1A[30]=_v396; T1A[31]=(E2[31])^(((~E1[31])&E3[31]))^(W9[31])^(s0B_H(W10,31u))^(W2[31])^(s1B_H(W7,31u))^(_v393)^(_v395)^(_v397); } \
  { uint32_t _v1=s0B_L(W11,0u); uint32_t _v2=s1B_L(W8,0u); uint32_t _v3=(_v2)^(W3[0]); uint32_t _v4=(_v1)^(W10[0]); uint32_t _v5,_v7,_v6; MDFA(E3[0],_v1,_v4,_v2,_v3,_v5,_v7,_v6); FG0[0]=_v5; uint32_t _v8=s0B_L(W11,1u); uint32_t _v9=s1B_L(W8,1u); uint32_t _v10=(_v9)^(W3[1]); uint32_t _v11,_v12; FA(_v8,W10[1],E3[1],_v11,_v12); uint32_t _v13,_v15,_v14; MDFA(_v11,_v9,_v10,_v7,_v6,_v13,_v15,_v14); FG0[1]=_v13; uint32_t _v16=s0B_L(W11,2u); uint32_t _v17=s1B_L(W8,2u); uint32_t _v18=(_v12)^(_v17); uint32_t _v19,_v20; HA(W3[2],_v16,_v19,_v20); uint32_t _v21,_v22; FA(_v19,W10[2],E3[2],_v21,_v22); uint32_t _v23,_v25,_v24; MDFA(_v21,_v12,_v18,_v15,_v14,_v23,_v25,_v24); FG0[2]=_v23; uint32_t _v26=s0B_L(W11,3u); uint32_t _v27=s1B_L(W8,3u); uint32_t _v28=(_v22)^(_v20); uint32_t _v29=(_v27)^(W3[3]); uint32_t _v30=(_v26)^(W10[3]); uint32_t _v31,_v33,_v32; MDFA(E3[3],_v26,_v30,_v27,_v29,_v31,_v33,_v32); uint32_t _v34,_v36,_v35; MDFA(_v31,_v22,_v28,_v25,_v24,_v34,_v36,_v35); FG0[3]=_v34; uint32_t _v37=s0B_L(W11,4u); uint32_t _v38=s1B_L(W8,4u); uint32_t _v39=(_v38)^(W3[4]); uint32_t _v40=(_v37)^(W10[4]); uint32_t _v41,_v43,_v42; MDFA(E3[4],_v37,_v40,_v38,_v39,_v41,_v43,_v42); uint32_t _v44,_v46,_v45; MDFA(_v41,_v36,_v35,_v33,_v32,_v44,_v46,_v45); FG0[4]=_v44; uint32_t _v47=s0B_L(W11,5u); uint32_t _v48=s1B_L(W8,5u); uint32_t _v49=(_v48)^(W3[5]); uint32_t _v50=(_v47)^(W10[5]); uint32_t _v51,_v53,_v52; MDFA(E3[5],_v47,_v50,_v48,_v49,_v51,_v53,_v52); uint32_t _v54,_v56,_v55; MDFA(_v51,_v46,_v45,_v43,_v42,_v54,_v56,_v55); FG0[5]=_v54; uint32_t _v57=s0B_L(W11,6u); uint32_t _v58=s1B_L(W8,6u); uint32_t _v59=(_v58)^(W3[6]); uint32_t _v60=(_v57)^(W10[6]); uint32_t _v61,_v63,_v62; MDFA(E3[6],_v57,_v60,_v58,_v59,_v61,_v63,_v62); uint32_t _v64,_v66,_v65; MDFA(_v61,_v56,_v55,_v53,_v52,_v64,_v66,_v65); FG0[6]=_v64; uint32_t _v67=s0B_L(W11,7u); uint32_t _v68=s1B_L(W8,7u); uint32_t _v69=(_v68)^(W3[7]); uint32_t _v70=(_v67)^(W10[7]); uint32_t _v71,_v73,_v72; MDFA(E3[7],_v67,_v70,_v68,_v69,_v71,_v73,_v72); uint32_t _v74,_v76,_v75; MDFA(_v71,_v66,_v65,_v63,_v62,_v74,_v76,_v75); FG0[7]=_v74; uint32_t _v77=s0B_L(W11,8u); uint32_t _v78=s1B_L(W8,8u); uint32_t _v79=(_v78)^(W3[8]); uint32_t _v80=(_v77)^(W10[8]); uint32_t _v81,_v83,_v82; MDFA(E3[8],_v77,_v80,_v78,_v79,_v81,_v83,_v82); uint32_t _v84,_v86,_v85; MDFA(_v81,_v76,_v75,_v73,_v72,_v84,_v86,_v85); FG0[8]=_v84; uint32_t _v87=s0B_L(W11,9u); uint32_t _v88=s1B_L(W8,9u); uint32_t _v89=(_v88)^(W3[9]); uint32_t _v90=(_v87)^(W10[9]); uint32_t _v91,_v93,_v92; MDFA(E3[9],_v87,_v90,_v88,_v89,_v91,_v93,_v92); uint32_t _v94,_v96,_v95; MDFA(_v91,_v86,_v85,_v83,_v82,_v94,_v96,_v95); FG0[9]=_v94; uint32_t _v97=s0B_L(W11,10u); uint32_t _v98=s1B_L(W8,10u); uint32_t _v99=(_v98)^(W3[10]); uint32_t _v100=(_v97)^(W10[10]); uint32_t _v101,_v103,_v102; MDFA(E3[10],_v97,_v100,_v98,_v99,_v101,_v103,_v102); uint32_t _v104,_v106,_v105; MDFA(_v101,_v96,_v95,_v93,_v92,_v104,_v106,_v105); FG0[10]=_v104; uint32_t _v107=s0B_L(W11,11u); uint32_t _v108=s1B_L(W8,11u); uint32_t _v109=(_v108)^(W3[11]); uint32_t _v110=(_v107)^(W10[11]); uint32_t _v111,_v113,_v112; MDFA(E3[11],_v107,_v110,_v108,_v109,_v111,_v113,_v112); uint32_t _v114,_v116,_v115; MDFA(_v111,_v106,_v105,_v103,_v102,_v114,_v116,_v115); FG0[11]=_v114; uint32_t _v117=s0B_L(W11,12u); uint32_t _v118=s1B_L(W8,12u); uint32_t _v119=(_v118)^(W3[12]); uint32_t _v120=(_v117)^(W10[12]); uint32_t _v121,_v123,_v122; MDFA(E3[12],_v117,_v120,_v118,_v119,_v121,_v123,_v122); uint32_t _v124,_v126,_v125; MDFA(_v121,_v116,_v115,_v113,_v112,_v124,_v126,_v125); FG0[12]=_v124; uint32_t _v127=s0B_L(W11,13u); uint32_t _v128=s1B_L(W8,13u); uint32_t _v129=(_v128)^(W3[13]); uint32_t _v130=(_v127)^(W10[13]); uint32_t _v131,_v133,_v132; MDFA(E3[13],_v127,_v130,_v128,_v129,_v131,_v133,_v132); uint32_t _v134,_v136,_v135; MDFA(_v131,_v126,_v125,_v123,_v122,_v134,_v136,_v135); FG0[13]=_v134; uint32_t _v137=s0B_L(W11,14u); uint32_t _v138=s1B_L(W8,14u); uint32_t _v139=(_v138)^(W3[14]); uint32_t _v140=(_v137)^(W10[14]); uint32_t _v141,_v143,_v142; MDFA(E3[14],_v137,_v140,_v138,_v139,_v141,_v143,_v142); uint32_t _v144,_v146,_v145; MDFA(_v141,_v136,_v135,_v133,_v132,_v144,_v146,_v145); FG0[14]=_v144; uint32_t _v147=s0B_L(W11,15u); uint32_t _v148=s1B_L(W8,15u); uint32_t _v149=(_v148)^(W3[15]); uint32_t _v150=(_v147)^(W10[15]); uint32_t _v151,_v153,_v152; MDFA(E3[15],_v147,_v150,_v148,_v149,_v151,_v153,_v152); uint32_t _v154,_v156,_v155; MDFA(_v151,_v146,_v145,_v143,_v142,_v154,_v156,_v155); FG0[15]=_v154; uint32_t _v157=s0B_L(W11,16u); uint32_t _v158=s1B_L(W8,16u); uint32_t _v159=(_v158)^(W3[16]); uint32_t _v160=(_v157)^(W10[16]); uint32_t _v161,_v163,_v162; MDFA(E3[16],_v157,_v160,_v158,_v159,_v161,_v163,_v162); uint32_t _v164,_v166,_v165; MDFA(_v161,_v156,_v155,_v153,_v152,_v164,_v166,_v165); FG0[16]=_v164; uint32_t _v167=s0B_L(W11,17u); uint32_t _v168=s1B_L(W8,17u); uint32_t _v169=(_v168)^(W3[17]); uint32_t _v170=(_v167)^(W10[17]); uint32_t _v171,_v173,_v172; MDFA(E3[17],_v167,_v170,_v168,_v169,_v171,_v173,_v172); uint32_t _v174,_v176,_v175; MDFA(_v171,_v166,_v165,_v163,_v162,_v174,_v176,_v175); FG0[17]=_v174; uint32_t _v177=s0B_L(W11,18u); uint32_t _v178=s1B_L(W8,18u); uint32_t _v179=(_v178)^(W3[18]); uint32_t _v180=(_v177)^(W10[18]); uint32_t _v181,_v183,_v182; MDFA(E3[18],_v177,_v180,_v178,_v179,_v181,_v183,_v182); uint32_t _v184,_v186,_v185; MDFA(_v181,_v176,_v175,_v173,_v172,_v184,_v186,_v185); FG0[18]=_v184; uint32_t _v187=s0B_L(W11,19u); uint32_t _v188=s1B_L(W8,19u); uint32_t _v189=(_v188)^(W3[19]); uint32_t _v190=(_v187)^(W10[19]); uint32_t _v191,_v193,_v192; MDFA(E3[19],_v187,_v190,_v188,_v189,_v191,_v193,_v192); uint32_t _v194,_v196,_v195; MDFA(_v191,_v186,_v185,_v183,_v182,_v194,_v196,_v195); FG0[19]=_v194; uint32_t _v197=s0B_L(W11,20u); uint32_t _v198=s1B_L(W8,20u); uint32_t _v199=(_v198)^(W3[20]); uint32_t _v200=(_v197)^(W10[20]); uint32_t _v201,_v203,_v202; MDFA(E3[20],_v197,_v200,_v198,_v199,_v201,_v203,_v202); uint32_t _v204,_v206,_v205; MDFA(_v201,_v196,_v195,_v193,_v192,_v204,_v206,_v205); FG0[20]=_v204; uint32_t _v207=s0B_L(W11,21u); uint32_t _v208=s1B_L(W8,21u); uint32_t _v209=(_v208)^(W3[21]); uint32_t _v210=(_v207)^(W10[21]); uint32_t _v211,_v213,_v212; MDFA(E3[21],_v207,_v210,_v208,_v209,_v211,_v213,_v212); uint32_t _v214,_v216,_v215; MDFA(_v211,_v206,_v205,_v203,_v202,_v214,_v216,_v215); FG0[21]=_v214; uint32_t _v217=s0B_L(W11,22u); uint32_t _v218=s1B_H(W8,22u); uint32_t _v219=(_v218)^(W3[22]); uint32_t _v220=(_v217)^(W10[22]); uint32_t _v221,_v223,_v222; MDFA(E3[22],_v217,_v220,_v218,_v219,_v221,_v223,_v222); uint32_t _v224,_v226,_v225; MDFA(_v221,_v216,_v215,_v213,_v212,_v224,_v226,_v225); FG0[22]=_v224; uint32_t _v227=s0B_L(W11,23u); uint32_t _v228=s1B_H(W8,23u); uint32_t _v229=(_v228)^(W3[23]); uint32_t _v230=(_v227)^(W10[23]); uint32_t _v231,_v233,_v232; MDFA(E3[23],_v227,_v230,_v228,_v229,_v231,_v233,_v232); uint32_t _v234,_v236,_v235; MDFA(_v231,_v226,_v225,_v223,_v222,_v234,_v236,_v235); FG0[23]=_v234; uint32_t _v237=s0B_L(W11,24u); uint32_t _v238=s1B_H(W8,24u); uint32_t _v239=(_v238)^(W3[24]); uint32_t _v240=(_v237)^(W10[24]); uint32_t _v241,_v243,_v242; MDFA(E3[24],_v237,_v240,_v238,_v239,_v241,_v243,_v242); uint32_t _v244,_v246,_v245; MDFA(_v241,_v236,_v235,_v233,_v232,_v244,_v246,_v245); FG0[24]=_v244; uint32_t _v247=s0B_L(W11,25u); uint32_t _v248=s1B_H(W8,25u); uint32_t _v249=(_v248)^(W3[25]); uint32_t _v250=(_v247)^(W10[25]); uint32_t _v251,_v253,_v252; MDFA(E3[25],_v247,_v250,_v248,_v249,_v251,_v253,_v252); uint32_t _v254,_v256,_v255; MDFA(_v251,_v246,_v245,_v243,_v242,_v254,_v256,_v255); FG0[25]=_v254; uint32_t _v257=s0B_L(W11,26u); uint32_t _v258=s1B_H(W8,26u); uint32_t _v259=(_v258)^(W3[26]); uint32_t _v260=(_v257)^(W10[26]); uint32_t _v261,_v263,_v262; MDFA(E3[26],_v257,_v260,_v258,_v259,_v261,_v263,_v262); uint32_t _v264,_v266,_v265; MDFA(_v261,_v256,_v255,_v253,_v252,_v264,_v266,_v265); FG0[26]=_v264; uint32_t _v267=s0B_L(W11,27u); uint32_t _v268=s1B_H(W8,27u); uint32_t _v269=(_v268)^(W3[27]); uint32_t _v270=(_v267)^(W10[27]); uint32_t _v271,_v273,_v272; MDFA(E3[27],_v267,_v270,_v268,_v269,_v271,_v273,_v272); uint32_t _v274,_v276,_v275; MDFA(_v271,_v266,_v265,_v263,_v262,_v274,_v276,_v275); FG0[27]=_v274; uint32_t _v277=s0B_L(W11,28u); uint32_t _v278=s1B_H(W8,28u); uint32_t _v279=(_v278)^(W3[28]); uint32_t _v280=(_v277)^(W10[28]); uint32_t _v281,_v283,_v282; MDFA(E3[28],_v277,_v280,_v278,_v279,_v281,_v283,_v282); uint32_t _v284,_v286,_v285; MDFA(_v281,_v276,_v275,_v273,_v272,_v284,_v286,_v285); FG0[28]=_v284; uint32_t _v287=s0B_H(W11,29u); uint32_t _v288=s1B_H(W8,29u); uint32_t _v289=(_v288)^(W3[29]); uint32_t _v290=(_v287)^(W10[29]); uint32_t _v291,_v293,_v292; MDFA(E3[29],_v287,_v290,_v288,_v289,_v291,_v293,_v292); uint32_t _v294,_v296,_v295; MDFA(_v291,_v286,_v285,_v283,_v282,_v294,_v296,_v295); FG0[29]=_v294; uint32_t _v297=s0B_H(W11,30u); uint32_t _v298=s1B_H(W8,30u); uint32_t _v299=(_v298)^(W3[30]); uint32_t _v300=(_v297)^(W10[30]); uint32_t _v301,_v302; MDFA_30(E3[30],_v297,_v300,_v298,_v299,_v301,_v302); uint32_t _v303,_v304; MDFA_30(_v301,_v296,_v295,_v293,_v292,_v303,_v304); FG0[30]=_v303; FG0[31]=(E3[31])^(W10[31])^(s0B_H(W11,31u))^(W3[31])^(s1B_H(W8,31u))^(_v302)^(_v304); } \
  g_s[0]=A2[0]; g_s[1]=A2[1]; g_s[2]=A2[2]; g_s[3]=A2[3]; g_s[4]=A2[4]; g_s[5]=A2[5]; g_s[6]=A2[6]; g_s[7]=A2[7]; g_s[8]=A2[8]; g_s[9]=A2[9]; g_s[10]=A2[10]; g_s[11]=A2[11]; g_s[12]=A2[12]; g_s[13]=A2[13]; g_s[14]=A2[14]; g_s[15]=A2[15]; g_s[16]=A2[16]; g_s[17]=A2[17]; g_s[18]=A2[18]; g_s[19]=A2[19]; g_s[20]=A2[20]; g_s[21]=A2[21]; g_s[22]=A2[22]; g_s[23]=A2[23]; g_s[24]=A2[24]; g_s[25]=A2[25]; g_s[26]=A2[26]; g_s[27]=A2[27]; g_s[28]=A2[28]; g_s[29]=A2[29]; g_s[30]=A2[30]; g_s[31]=A2[31]; \
  g_s[32]=A1[0]; g_s[33]=A1[1]; g_s[34]=A1[2]; g_s[35]=A1[3]; g_s[36]=A1[4]; g_s[37]=A1[5]; g_s[38]=A1[6]; g_s[39]=A1[7]; g_s[40]=A1[8]; g_s[41]=A1[9]; g_s[42]=A1[10]; g_s[43]=A1[11]; g_s[44]=A1[12]; g_s[45]=A1[13]; g_s[46]=A1[14]; g_s[47]=A1[15]; g_s[48]=A1[16]; g_s[49]=A1[17]; g_s[50]=A1[18]; g_s[51]=A1[19]; g_s[52]=A1[20]; g_s[53]=A1[21]; g_s[54]=A1[22]; g_s[55]=A1[23]; g_s[56]=A1[24]; g_s[57]=A1[25]; g_s[58]=A1[26]; g_s[59]=A1[27]; g_s[60]=A1[28]; g_s[61]=A1[29]; g_s[62]=A1[30]; g_s[63]=A1[31]; \
  g_s[64]=A0[0]; g_s[65]=A0[1]; g_s[66]=A0[2]; g_s[67]=A0[3]; g_s[68]=A0[4]; g_s[69]=A0[5]; g_s[70]=A0[6]; g_s[71]=A0[7]; g_s[72]=A0[8]; g_s[73]=A0[9]; g_s[74]=A0[10]; g_s[75]=A0[11]; g_s[76]=A0[12]; g_s[77]=A0[13]; g_s[78]=A0[14]; g_s[79]=A0[15]; g_s[80]=A0[16]; g_s[81]=A0[17]; g_s[82]=A0[18]; g_s[83]=A0[19]; g_s[84]=A0[20]; g_s[85]=A0[21]; g_s[86]=A0[22]; g_s[87]=A0[23]; g_s[88]=A0[24]; g_s[89]=A0[25]; g_s[90]=A0[26]; g_s[91]=A0[27]; g_s[92]=A0[28]; g_s[93]=A0[29]; g_s[94]=A0[30]; g_s[95]=A0[31]; \
  g_s[96]=T1M5[0]; g_s[97]=T1M5[1]; g_s[98]=T1M5[2]; g_s[99]=T1M5[3]; g_s[100]=T1M5[4]; g_s[101]=T1M5[5]; g_s[102]=T1M5[6]; g_s[103]=T1M5[7]; g_s[104]=T1M5[8]; g_s[105]=T1M5[9]; g_s[106]=T1M5[10]; g_s[107]=T1M5[11]; g_s[108]=T1M5[12]; g_s[109]=T1M5[13]; g_s[110]=T1M5[14]; g_s[111]=T1M5[15]; g_s[112]=T1M5[16]; g_s[113]=T1M5[17]; g_s[114]=T1M5[18]; g_s[115]=T1M5[19]; g_s[116]=T1M5[20]; g_s[117]=T1M5[21]; g_s[118]=T1M5[22]; g_s[119]=T1M5[23]; g_s[120]=T1M5[24]; g_s[121]=T1M5[25]; g_s[122]=T1M5[26]; g_s[123]=T1M5[27]; g_s[124]=T1M5[28]; g_s[125]=T1M5[29]; g_s[126]=T1M5[30]; g_s[127]=T1M5[31]; \
  g_s[128]=E0[0]; g_s[129]=E0[1]; g_s[130]=E0[2]; g_s[131]=E0[3]; g_s[132]=E0[4]; g_s[133]=E0[5]; g_s[134]=E0[6]; g_s[135]=E0[7]; g_s[136]=E0[8]; g_s[137]=E0[9]; g_s[138]=E0[10]; g_s[139]=E0[11]; g_s[140]=E0[12]; g_s[141]=E0[13]; g_s[142]=E0[14]; g_s[143]=E0[15]; g_s[144]=E0[16]; g_s[145]=E0[17]; g_s[146]=E0[18]; g_s[147]=E0[19]; g_s[148]=E0[20]; g_s[149]=E0[21]; g_s[150]=E0[22]; g_s[151]=E0[23]; g_s[152]=E0[24]; g_s[153]=E0[25]; g_s[154]=E0[26]; g_s[155]=E0[27]; g_s[156]=E0[28]; g_s[157]=E0[29]; g_s[158]=E0[30]; g_s[159]=E0[31]; \
  g_s[160]=E1[0]; g_s[161]=E1[1]; g_s[162]=E1[2]; g_s[163]=E1[3]; g_s[164]=E1[4]; g_s[165]=E1[5]; g_s[166]=E1[6]; g_s[167]=E1[7]; g_s[168]=E1[8]; g_s[169]=E1[9]; g_s[170]=E1[10]; g_s[171]=E1[11]; g_s[172]=E1[12]; g_s[173]=E1[13]; g_s[174]=E1[14]; g_s[175]=E1[15]; g_s[176]=E1[16]; g_s[177]=E1[17]; g_s[178]=E1[18]; g_s[179]=E1[19]; g_s[180]=E1[20]; g_s[181]=E1[21]; g_s[182]=E1[22]; g_s[183]=E1[23]; g_s[184]=E1[24]; g_s[185]=E1[25]; g_s[186]=E1[26]; g_s[187]=E1[27]; g_s[188]=E1[28]; g_s[189]=E1[29]; g_s[190]=E1[30]; g_s[191]=E1[31]; \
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
  uint32_t a=w8,b=0x80000000u,c=0x80000000u,d=0x00000000u,e=w8^0x80000000u,f=0x5BCE7A43u,g=0x5BCE7A43u,h=0xD1AE2ABCu; \
  RD_W32(a,b,c,d,e,f,g,h,w9,0x12835B01u); \
  RD_W32(a,b,c,d,e,f,g,h,w10,0x243185BEu); \
  RD_W32(a,b,c,d,e,f,g,h,w11,0x550C7DC3u); \
  RD_W32(a,b,c,d,e,f,g,h,w12,0x72BE5D74u); \
  RD_W32(a,b,c,d,e,f,g,h,w13,0x80DEB1FEu); \
  RD_W32(a,b,c,d,e,f,g,h,w14,0x9BDC06A7u); \
  RD_W32(a,b,c,d,e,f,g,h,w15,0xC19BF174u); \
  w0=0x88039A80u+w9+s1_32(w14); RD_W32(a,b,c,d,e,f,g,h,w0,0xE49B69C1u); \
  w1=0x5C00E084u+w10+s1_32(w15); RD_W32(a,b,c,d,e,f,g,h,w1,0xEFBE4786u); \
  w2=0x11400000u+w11+s1_32(w0); RD_W32(a,b,c,d,e,f,g,h,w2,0x0FC19DC6u); \
  w3=0x244547B1u+w12+s1_32(w1); RD_W32(a,b,c,d,e,f,g,h,w3,0x240CA1CCu); \
  w4=0x51BCD441u+w13+s1_32(w2); RD_W32(a,b,c,d,e,f,g,h,w4,0x2DE92C6Fu); \
  w5=0x3B8ADD8Eu+w14+s1_32(w3); RD_W32(a,b,c,d,e,f,g,h,w5,0x4A7484AAu); \
  w6=0xA2478000u+w15+s1_32(w4); RD_W32(a,b,c,d,e,f,g,h,w6,0x5CB0A9DCu); \
  w7=0x1F5F28F9u+s0_32(w8)+w0+s1_32(w5); RD_W32(a,b,c,d,e,f,g,h,w7,0x76F988DAu); \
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
  w5=w5+s0_32(w6)+w14+s1_32(w3); \
  uint32_t _t1_m6=h+S1_32(e)+CH_32(e,f,g)+0x4ED8AA4Au+w5; \
  uint32_t _am5p=_t1_m6+(((a)^(b))&(c)); \
  h=g;g=f;f=e;e=d+_t1_m6;d=c;c=b;b=a;a=_am5p; \
  w6=w6+s0_32(w7)+w15+s1_32(w4); \
  uint32_t _t1_m5=h+S1_32(e)+CH_32(e,f,g)+0x5B9CCA4Fu+w6; \
  uint32_t _e_m4=d+_t1_m5, _e_m5=e, _e_m6=f, _e_m7=g; \
  w7=w7+s0_32(w8)+w0+s1_32(w5); \
  uint32_t _e_m3=c+_e_m7+S1_32(_e_m4)+CH_32(_e_m4,_e_m5,_e_m6)+0x682E6FF3u+w7; \
  w8=w8+s0_32(w9)+w1+s1_32(w6); \
  uint32_t _e_m2=b+_e_m6+S1_32(_e_m3)+CH_32(_e_m3,_e_m4,_e_m5)+0x748F82EEu+w8; \
  uint32_t _w_m2=w9+s0_32(w10)+w2+s1_32(w7); \
  uint32_t _z2=_e_m5+((~_e_m2)&_e_m4)+_w_m2; \
  uint32_t _w_m1=w10+s0_32(w11)+w3+s1_32(w8); \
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

int sha256_r59_find_collision(void) {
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
        uint32_t lt = ~g_s[114u];
          lt = (~g_s[115u]) & lt;
          lt = (~g_s[116u]) & lt;
          lt = (~g_s[117u]) | lt;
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

  /* Phase 4d: Complete 3-block SHA-256-59 ordinary-collision verification (5 inline compressions). */
  if (EQ256(g_col_xa, g_col_xb)) return 0;
  uint32_t cv1[8], cv2a[8], cv2b[8], ha[8], hb[8];
  for (uint32_t vc = 0u; vc < 5u; vc++) {
    uint32_t vcv[8], vW[64];
    for (uint32_t i = 0u; i < 16u; i++) vW[i] = 0u;
    if (vc == 0u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = K_IV[i];
      vW[0] = M1_CTR_LO;
    } else if (vc == 1u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = cv1[i];
      for (uint32_t i = 0u; i < 8u; i++) { vW[i] = K_W07[i]; vW[8u + i] = g_col_xa[i]; }
    } else if (vc == 2u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = cv2a[i];
      vW[0] = 0x80000000u; vW[15] = 1024u;
    } else if (vc == 3u) {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = cv1[i];
      for (uint32_t i = 0u; i < 8u; i++) { vW[i] = K_W07[i]; vW[8u + i] = g_col_xb[i]; }
    } else {
      for (uint32_t i = 0u; i < 8u; i++) vcv[i] = cv2b[i];
      vW[0] = 0x80000000u; vW[15] = 1024u;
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
    if (vc == 0u)      { for (uint32_t i = 0u; i < 8u; i++) cv1[i]  = vout[i]; }
    else if (vc == 1u) { for (uint32_t i = 0u; i < 8u; i++) cv2a[i] = vout[i]; }
    else if (vc == 2u) { for (uint32_t i = 0u; i < 8u; i++) ha[i]   = vout[i]; }
    else if (vc == 3u) { for (uint32_t i = 0u; i < 8u; i++) cv2b[i] = vout[i]; }
    else               { for (uint32_t i = 0u; i < 8u; i++) hb[i]   = vout[i]; }
  }
  return EQ256(ha, hb);
}
```

## Appendix B: Verbatim Deterministic Preprocessor (`preproc_m1_s8.c`)

```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for SHA-256 r=59.
 * Exhaustively scans ctr = 0 .. 4194303 (PRE_N = 4194304 = 2^22) x 512 optimal S_8 tuples
 * with M1 = [ctr, 0, ..., 0] to produce exact (M1_CTR, S8[0..7], CV1[0..7], W07[0..7]).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 16 KiB RAM. */
#include <stdint.h>

#define PRE_ROUNDS 59u
#define PRE_N      4194304ULL

static const uint32_t P_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t P_K[64] = {
  0x428A2F98u, 0x71374491u, 0xB5C0FBCFu, 0xE9B5DBA5u, 0x3956C25Bu, 0x59F111F1u, 0x923F82A4u, 0xAB1C5ED5u,
  0xD807AA98u, 0x12835B01u, 0x243185BEu, 0x550C7DC3u, 0x72BE5D74u, 0x80DEB1FEu, 0x9BDC06A7u, 0xC19BF174u,
  0xE49B69C1u, 0xEFBE4786u, 0x0FC19DC6u, 0x240CA1CCu, 0x2DE92C6Fu, 0x4A7484AAu, 0x5CB0A9DCu, 0x76F988DAu,
  0x983E5152u, 0xA831C66Du, 0xB00327C8u, 0xBF597FC7u, 0xC6E00BF3u, 0xD5A79147u, 0x06CA6351u, 0x14292967u,
  0x27B70A85u, 0x2E1B2138u, 0x4D2C6DFCu, 0x53380D13u, 0x650A7354u, 0x766A0ABBu, 0x81C2C92Eu, 0x92722C85u,
  0xA2BFE8A1u, 0xA81A664Bu, 0xC24B8B70u, 0xC76C51A3u, 0xD192E819u, 0xD6990624u, 0xF40E3585u, 0x106AA070u,
  0x19A4C116u, 0x1E376C08u, 0x2748774Cu, 0x34B0BCB5u, 0x391C0CB3u, 0x4ED8AA4Au, 0x5B9CCA4Fu, 0x682E6FF3u,
  0x748F82EEu, 0x78A5636Fu, 0x84C87814u, 0x8CC70208u, 0x90BEFFFAu, 0xA4506CEBu, 0xBEF9A3F7u, 0xC67178F2u
};
static const uint32_t P_M[8] = {
  0xDBCE7A42u, 0xDBCE7A43u, 0x5BCE7A42u, 0x5BCE7A43u,
  0xAAF3823Eu, 0xAAF3823Fu, 0x2AF3823Eu, 0x2AF3823Fu
};
static const uint32_t P_DG[4] = { 0x40000000u, 0xC0000000u, 0x40000001u, 0xC0000001u };

#define P_ROR(x,n,m) (((x)>>(n))|((x)<<(m)))
#define P_S0(x) (P_ROR((x),2u,30u)^P_ROR((x),13u,19u)^P_ROR((x),22u,10u))
#define P_S1(x) (P_ROR((x),6u,26u)^P_ROR((x),11u,21u)^P_ROR((x),25u,7u))
#define P_s0(x) (P_ROR((x),7u,25u)^P_ROR((x),18u,14u)^((x)>>3))
#define P_s1(x) (P_ROR((x),17u,15u)^P_ROR((x),19u,13u)^((x)>>10))
#define P_CH(e,f,g) (((e)&(f))^((~(e))&(g)))
#define P_MAJ(a,b,c) (((a)&(b))^(((a)^(b))&(c)))
#define P_T2(a,b,c) (P_S0(a)+P_MAJ(a,b,c))

#define P_CTZ32(x,out) do { \
  uint32_t _v = (x), _n = 0u; \
  if ((_v & 0x0000FFFFu) == 0u) { _n += 16u; _v >>= 16; } \
  if ((_v & 0x000000FFu) == 0u) { _n += 8u;  _v >>= 8;  } \
  if ((_v & 0x0000000Fu) == 0u) { _n += 4u;  _v >>= 4;  } \
  if ((_v & 0x00000003u) == 0u) { _n += 2u;  _v >>= 2;  } \
  if ((_v & 0x00000001u) == 0u) { _n += 1u; } \
  (out) = _n; \
} while(0)

#define P_ADD2C(C,out) do { \
  uint32_t _m = (C) & 0x7FFFFFFEu; \
  if (_m == 0u) { (out) = 154u; } \
  else if (_m == 0x40000000u) { (out) = 153u; } \
  else { uint32_t _tz; P_CTZ32(_m, _tz); (out) = 212u - (_tz << 1); } \
} while(0)

#define P_ADD3C(C,out) do { \
  uint32_t _cv = (C); \
  if ((_cv & 3u) == 3u) { (out) = 334u; } \
  else { \
    uint32_t _m = _cv & 0x7FFFFFFCu; \
    if (_m == 0u) { (out) = 276u; } \
    else if (_m == 0x40000000u) { (out) = 277u; } \
    else { uint32_t _tz; P_CTZ32(_m, _tz); (out) = 336u - (_tz << 1); } \
  } \
} while(0)

uint32_t g_pre_out_ctr, g_pre_out_cost, g_pre_out_s8[8], g_pre_out_cv1[8], g_pre_out_w07[8];

void preproc_mine_m1_s8(void) {
  uint32_t best = 999999u;
  for (uint64_t ctr = 0ULL; ctr < PRE_N; ctr++) {
    uint32_t W[64];
    W[0] = (uint32_t)ctr;
    for (uint32_t i = 1u; i < 16u; i++) W[i] = 0u;
    for (uint32_t t = 16u; t < PRE_ROUNDS; t++) {
      W[t] = W[t - 16u] + P_s0(W[t - 15u]) + W[t - 7u] + P_s1(W[t - 2u]);
    }
    uint32_t a=P_IV[0], b=P_IV[1], c=P_IV[2], d=P_IV[3], e=P_IV[4], f=P_IV[5], g=P_IV[6], h=P_IV[7];
    for (uint32_t t = 0u; t < PRE_ROUNDS; t++) {
      uint32_t t1 = h + P_S1(e) + P_CH(e, f, g) + P_K[t] + W[t];
      uint32_t t2 = P_T2(a, b, c);
      h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    }
    uint32_t cv0=P_IV[0]+a, cv1=P_IV[1]+b, cv2=P_IV[2]+c, cv3=P_IV[3]+d;
    uint32_t cv4=P_IV[4]+e, cv5=P_IV[5]+f, cv6=P_IV[6]+g, cv7=P_IV[7]+h;
    uint32_t cv3_mt2 = cv3 - P_T2(cv0, cv1, cv2);
    uint32_t w0_cv = cv3 + cv7 + P_S1(cv4) + P_CH(cv4, cv5, cv6) + P_K[0];
    for (uint32_t im = 0u; im < 8u; im++) {
      uint32_t M = P_M[im];
      uint32_t s1m = P_S1(M);
      for (uint32_t ig = 0u; ig < 4u; ig++) {
        uint32_t g8 = P_DG[ig] - P_K[9] - M;
        uint32_t h8_0 = 0u - s1m - P_CH(M, M, g8) - P_K[8];
        uint32_t s1g = P_S1(g8);
        for (uint32_t iab = 0u; iab < 2u; iab++) {
          uint32_t ab = iab ? 0x80000000u : 0u;
          uint32_t t2_8 = P_S0(ab) + ab;
          uint32_t h8b = h8_0 - t2_8;
          for (uint32_t mk = 0u; mk < 8u; mk++) {
            uint32_t d8 = t2_8 ^ ((mk & 1u) ? 0x80000000u : 0u);
            uint32_t c8 = (mk & 2u) ? 0x80000000u : 0u;
            uint32_t h8 = h8b ^ ((mk & 4u) ? 0x80000000u : 0u);
            uint32_t a7 = P_T2(ab, c8, d8) + M - ab;
            uint32_t a6 = P_T2(c8, d8, a7) + M - ab;
            uint32_t a5 = P_T2(d8, a7, a6) + g8 - c8;
            uint32_t a4 = P_T2(a7, a6, a5) + h8 - d8;
            uint32_t e4 = a4 + cv3_mt2;
            uint32_t e5 = a5 - P_T2(a4, cv0, cv1) + cv2;
            uint32_t e6 = a6 - P_T2(a5, a4, cv0) + cv1;
            uint32_t e7 = a7 - P_T2(a6, a5, a4) + cv0;
            uint32_t w7 = (M - a7) - e7 - s1m - P_CH(M, g8, h8) - P_K[7];
            uint32_t w6 = (M - a6) - e6 - s1g - P_CH(g8, h8, e7) - P_K[6];
            uint32_t w5 = (g8 - a5) - e5 - P_S1(h8) - P_CH(h8, e7, e6) - P_K[5];
            uint32_t w4 = (h8 - a4) - e4 - P_S1(e7) - P_CH(e7, e6, e5) - P_K[4];
            uint32_t w3 = (e7 - cv0) - cv4 - P_S1(e6) - P_CH(e6, e5, e4) - P_K[3];
            uint32_t w2 = (e6 - cv1) - cv5 - P_S1(e5) - P_CH(e5, e4, cv4) - P_K[2];
            uint32_t w1 = (e5 - cv2) - cv6 - P_S1(e4) - P_CH(e4, cv4, cv5) - P_K[1];
            uint32_t w0 = e4 - w0_cv;
            uint32_t c7, c6, c5, c4, c3, c2, c1, c0;
            P_ADD3C(w7, c7);
            P_ADD2C(w6 + P_s0(w7), c6); P_ADD2C(w5 + P_s0(w6), c5);
            P_ADD2C(w4 + P_s0(w5), c4); P_ADD2C(w3 + P_s0(w4), c3);
            P_ADD2C(w2 + P_s0(w3), c2); P_ADD2C(w1 + P_s0(w2), c1);
            P_ADD2C(w0 + P_s0(w1), c0);
            uint32_t tot = 915u + c7 + c6 + c5 + c4 + c3 + c2 + c1 + c0;
            if (tot < best) {
              best = tot; g_pre_out_ctr = (uint32_t)ctr; g_pre_out_cost = best;
              g_pre_out_s8[0]=ab; g_pre_out_s8[1]=ab; g_pre_out_s8[2]=c8; g_pre_out_s8[3]=d8;
              g_pre_out_s8[4]=M;  g_pre_out_s8[5]=M;  g_pre_out_s8[6]=g8; g_pre_out_s8[7]=h8;
              g_pre_out_cv1[0]=cv0; g_pre_out_cv1[1]=cv1; g_pre_out_cv1[2]=cv2; g_pre_out_cv1[3]=cv3;
              g_pre_out_cv1[4]=cv4; g_pre_out_cv1[5]=cv5; g_pre_out_cv1[6]=cv6; g_pre_out_cv1[7]=cv7;
              g_pre_out_w07[0]=w0; g_pre_out_w07[1]=w1; g_pre_out_w07[2]=w2; g_pre_out_w07[3]=w3;
              g_pre_out_w07[4]=w4; g_pre_out_w07[5]=w5; g_pre_out_w07[6]=w6; g_pre_out_w07[7]=w7;
            }
          }
        }
      }
    }
  }
}
```
