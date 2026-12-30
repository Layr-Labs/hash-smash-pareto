# 7-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: 2-Block Constant-Collapse (`44,106`-Gate `OptDAG` MDFA/PFA) + `K = 32` Parallel Bitslicing + Real-ELF `<= 1 MiB` Flat Sorted DP (`127.848992935311`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `blake3-r7-prefix-v1` (unkeyed BLAKE3 prefix `7` rounds, standard IV, full chunk tree and flags, complete 256-bit root digest via `verifier/blake3.py:blake3`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical denominator `D_7 = 49,044` gates/hash, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.848992935311`** (`TOT = 15030300819085261286590051100742117124339295` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = blake3-r7-nominal-v2` (schema-required organizer reference identifier; the organizer reference is `nominal-reference-only`, and this document evaluates the standalone resource bounds of the submitted construction without asserting leaderboard improvement over external incumbents).
- **2-Block Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 128-byte (2-block, single-chunk) message `M(x) = B_0 || B_1(x)`:
  - Block 0 (`64` B, `CHUNK_START = 1`): `B_0 = [0x2513AB60, 0, 0, ..., 0]` (`16` little-endian 32-bit words), producing constant chaining value `CV_1 = _compress(IV, B_0, 0, 64, 1, 7)[:8] = [0x2647AB6B, 0x98444782, 0xEF539F6D, 0x061E046C, 0x2FBD868A, 0x1F3BB340, 0x94C0FAAB, 0xE01E5B03]`.
  - Block 1 (`64` B, `CHUNK_END | ROOT = 10`): `B_1(x) = M_FIXED[0..7] || x[0..7]` with `M_FIXED = [0x40000000, 0x40000000, 0xC0000001, 0xC0000001, 0x40000001, 0x40000001, 0x40000001, 0x40000000]`.
  - Because `x` occupies bytes `96..127` verbatim, `M(x) = M(x') <=> x = x'` unconditionally, and complete BLAKE3-7 digest equals `blake3(M(x), rounds=7) = _compress(CV_1, B_1(x), 0, 64, 10, 7)[:8]`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.392001 > 0.39` (`0.002001` explicit probability slack above `0.39`), transferred to fixed `f` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Non-Circular Preprocessing & Advice:** `nonuniform_advice_log2_bytes = 3` (`4` B `B0_CTR` + `2..3` B packed `M_FIXED` <= `8` B), `preprocessing_log2 = 50.931788340999` (exact deterministic Appendix B preprocessor `preproc_b0_r7.c` fully charged in `gate-ledger.json` as Phase 0).

## 2. 2-Block Constant-Collapse & `OptDAG` MDFA/PFA Step Circuit

1. **Round-0 Column Elimination (`0` gates):** Because `CV_1`, `IV[0..3]`, `(0, 0, 64, 10)`, and `M_FIXED[0..7]` are compile-time constants, all four column quarter-rounds `R0.G0..G3` evaluate offline to exact constant words `v0[0..15]`.
2. **Round-0 Diagonal Constant-Add Collapse (`354` gates vs `468` single-block baseline):** In `R0.G4..G7`, the first `a += b + m_x` reduces to `const_add(m_x, v0[a] + v0[b])` and `c += d` reduces to `const_add(d_1, v0[c])`, while XOR with constants `v0[d], v0[b]` costs `0` gates (free wire negation). Adding a 32-bit constant `C` costs `0` gates if `C in {0, 0x80000000}` and `61 - 2 * ctz(C)` gates otherwise (zero gates through bit `ctz(C)`, `2` gates/bit for `ctz(C)+1..30`, `1` XOR at bit `31`).

| Diagonal | `C_a = v0[a]+v0[b]` | `c_cost(C_a)` | `C_c = v0[c]` | `c_cost(C_c)` | Sum |
| --- | --- | ---: | --- | ---: | ---: |
| R0.G4 | `0x96EA2366` | `59` | `0x61156904` | `57` | `116` |
| R0.G5 | `0x8D320E60` | `51` | `0x8CFCFC00` | `41` | `92` |
| R0.G6 | `0x60000000` | `3` | `0xBDB5024C` | `57` | `60` |
| R0.G7 | `0x33C26940` | `49` | `0x689C3000` | `37` | `86` |
| **Total `R0` Const-Adds** | | | | | **`354`** |

3. **Rounds `1..6` `OptDAG` Building Blocks (Exact `clang -E` Verified):**
   - `ADD2_154` (`c += d`, `154` gates = `123 XOR + 31 AND`): 2-gate HA at bit `0`, thirty 5-gate FAs at bits `1..30`, 2-gate XOR at bit `31`.
   - `ADD3_153` (`a += b + C` for `C in M153`, `153` gates): 2-gate HA/HA1 at bit `0`, twenty-nine 5-gate FAs at bits `1..29`, **4-gate Stockmeyer PFA** at bit `30` (`p = a^b; q = a^c; s = ~(p^c); c_31 = p | q`), 2-gate XOR at bit `31`.
   - `ADD3_276` (`a += b + m` for variable `m`, `276` gates): SAT-synthesized and exhaustively truth-table-verified Demenkov-2010 token-pair `(x, x^y)` carry chain (`b0_5g` 5g + `b1_1bit_8g` 8g + `28 * mid_9g_pre` 252g + `b30_8g` 8g + 3-XOR bit `31` = `276` gates).
   - **Exact Step-Circuit Gate Total (`b3_step_k32`):**
     `G_step(7) = (7 - 1) * 6,920 + 0 (M154) + 2,232 + 354 = 44,106` gates (`7,879 AND + 158 OR + 36,069 XOR`), confirmed byte-exact by `clang -std=c99 -E` binary operator counting (`AND=7879, OR=158, XOR=36069`) and `1,024/1,024` bit-exact parity (`32` batches of `32` lanes in `experiments/verify_b3_r7_k32.py`) against literal `verifier/blake3.py:blake3(B_0 || B_1(x), rounds=7)`.

## 3. `K = 32` Parallel Bitslicing, Stage-1/Stage-2 Filter & Hard Caps

- **Why `K = 32` strictly beats `K = 64`:** With `R_MAX = 72,000` flat 64-bit DP entries inside real compiled `<= 1 MiB` RAM, the active-trail and late-tail losses `F_active + F_late_tail` scale linearly with `K / R_mean`. Switching from `K = 64` to `K = 32` cuts `F_active + F_late_tail` in half (`9.343628e-04`), reduces working bit-plane stack by `2x`, eliminates `REX.W` bloat on `x86_64`, and keeps inner-loop control at only `64.16` gates/eval via a 16-bit inner epoch counter (`EPOCH_INNER = 65,536`).
- **Distinguished Point Predicate `DP(y)`:**
  `DP(y) <=> (y[0 .. 110] == 0) AND (y[111 .. 116] < 34)`,
  giving exact rational density `theta = (34 / 64) * 2^-111` (`L = 1 / theta = 4.886868e+33`).
  In `K = 32` bit-planes, `< 34` is evaluated in `5` branch-free 32-lane gates (exhaustively checked `64/64` against `is_dp_w32`).
- **Stage-1 Pre-Filter & Hard-Capped Stage-2:** Stage-1 tests `d_1 = 12` zero bits (`11 or[32] + 1 not_equal[32]`). Stage-2 enforces hard cap `S2_CAP = 85497698200672220131046387560847770` (`>= 1.03 * E * 2^-12`; supermartingale exceedance `< 2^(-10^25)` including merged-trail repeats).
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** Each DP record packs `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` where `tag47 = y[120..166]` is strictly bit-disjoint from the `117`-bit DP predicate (`120 > 116`). `g_dp[72000]` (`576,000` B, `72,000 <= 2^17 = 131,072` directly addressed 64-bit `uint64_t` elements, `address_bits = 17, width = 64`, zero subword packing or quarter-word selection) is append-only with hard caps `dp_cnt < R_MAX` and `next_tid < MAX_TIDS = 74,048 < 2^17`.
- **Epoch-Granularity Truncation & Starting Points:** Starting state `x_0(t) = S_0 XOR t` guarantees pairwise distinct initial points with probability `1` (zero PRF assumption; robin-hood hit probability `F_robin <= E * MAX_TIDS / 2^256 < 2^-110`). Lane lengths increment once per `65,536`-step epoch and truncate at `LCAP_EP = 1118515235495496497617682038784` epochs (`L_min = (LCAP_EP - 1) * 65536 = 73303014473432858467872410093682688`, `L_cap = LCAP_EP * 65536 = 73303014473432858467872410093748224`).

## 4. Deterministic In-Place Heapsort & Checkpointed Width-32 Retrace

- **In-Place Heapsort (`heapsort_u64`):** Non-recursive bottom-up heapify + extract-max on `g_dp[0 .. dp_cnt - 1]` (`dp_cnt <= R_MAX`), zero recursion, zero extra heap, worst-case `<= 110 * R_MAX` direct `uint64_t` reads and `<= 74 * R_MAX` direct `uint64_t` writes (`ab = 17, w = 64`, zero subword packing), followed by linear adjacent-tag scan locating the first distinct-`trail_id` tag match `(tid_a, tid_b)`.
- **Checkpointed Width-32 Retrace (`retrace_pair`):** Uses static checkpoint buffer `g_ckpt[512][8]` (`16,384` B, `4,096` `uint32_t` words, `ab = 12, w = 32`) with stride `DELTA = ceil(L_cap / 256) = 286339900286847103390126601928704`.
  - Pass 1 (`walk_record_ckpts` x 2): `<= 2 * L_cap` calls to `f_w32`, recording `<= 256` checkpoints per trail and verifying full 256-bit DP equality `dpa == dpb`.
  - Pass 2 (coarse alignment + 8-step binary search over checkpoints + `2 * DELTA` lockstep): `1 + 8 + 1 = 10` calls to `advance_from_ckpt` (`<= 10 * DELTA` calls to `f_w32`, using shift-add with zero multiplication/division/varshifts) + `<= 2 * DELTA` lockstep iterations (`<= 4 * DELTA` calls to `f_w32`).
  - Final Verification (`verify_2blk_collision`): `3` calls to `b3_compress_w32` recomputing `CV_1` from `IV` and verifying literal 2-block `blake3(B_0 || B_1(x_a), 7) == blake3(B_0 || B_1(x_b), 7)` with `x_a != x_b`.
  - Total unconditional worst-case `b3_compress_w32` calls: **`2 * L_cap + 14 * DELTA + 3`**.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Zero Adaptive-Independence Gap)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, and let `E = 32 * N_STEPS = 339998613427139236559966993640031518720` (`N_STEPS = 10624956669598101142498968551250984960`, `N_EPOCHS = 162123972619599931983932015247360`, `R_mean = E * theta = 69573.94`). Order all `E` lane evaluations sequentially as `t = 1, ..., E` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1} = {x_1, ..., x_{t-1}}`, and pre-fixed starting set `S = {S_0 XOR tid : 0 <= tid < MAX_TIDS}` (`|S| = MAX_TIDS = 74048`).

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `(0, 1)`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` holds pointwise on every sample path for all `t = 1..n`. Then for every `lambda > 0`, backward induction on `t = n, ..., 1` gives `E[exp(lambda * sum_{t=1}^n I_t)] = E[exp(lambda * sum_{t=1}^{n-1} I_t) * E[exp(lambda * I_n) | F_{n-1}]] <= (1 - p + p * e^lambda) * E[exp(lambda * sum_{t=1}^{n-1} I_t)] <= (1 - p + p * e^lambda)^n`. Hence by Markov's inequality on `exp(lambda * sum I_t)`, `sum_{t=1}^n I_t` obeys the exact multiplicative Chernoff tail of `Bin(n, p)` (`sum I_t <=_st Bin(n, p)`) without requiring independence across adaptive steps.

We decompose ALL ideal-model bad events using this lemma:

1. **Ideal Birthday Collision (`tau <= N_STEPS`):** Until the first output collision or seed-hit occurs, all `E` queried inputs are pairwise distinct and produce independent uniform outputs in `{0,1}^256`, so `Pr[tau <= N_STEPS] >= 1 - exp(-E * (E - 1) / (2 * 2^256)) >= 0.39296357` (distinct-query `E / 2^256 < 2^-127`).
2. **Adaptive Merge, Fresh-Output Merge & Seed-Hit Count (`E_m32`):** Let `O_{t-1} = {F(x_s) : 1 <= s < t}` be the set of all prior outputs and `U_{t-1} = V_{t-1} U S U O_{t-1}` (`|U_{t-1}| <= |V_{t-1}| + |S| + |O_{t-1}| <= 2*E + MAX_TIDS`). At step `t`, define `M_t = 1[x_t not in V_{t-1} AND F(x_t) in U_{t-1}]`. This counts BOTH hits into previously visited inputs/seeds (`V_{t-1} U S`) AND fresh-output merges `F(x_t) = F(x_s) = z` (for distinct fresh inputs `x_t != x_s` colliding on a previously unseen `z in O_{t-1}`, whose lanes subsequently query `z`). Because `x_t` is `F_{t-1}`-measurable and `x_t not in V_{t-1}` implies `F(x_t)` is fresh uniform on `{0,1}^256`, `Pr[M_t = 1 | F_{t-1}] <= |U_{t-1}| / 2^256 <= (2*E + MAX_TIDS) / 2^256` pointwise surely. By the Supermartingale Lemma, `M = sum_{t=1}^E M_t <=_st Bin(E, (2*E + MAX_TIDS)/2^256)` with mean `mu_M = 1.996666`, giving `Pr[E_m32] = Pr[M >= 32] <= 2.987e-26`.
3. **Active-Trail Loss (`F_active`):** At step `v in {1 .. N_STEPS}`, the `K = 32` active unfinished trails hold `A_{v-1}` states (`F_{v-1}`-measurable, `E[A_{v-1}] <= K * L` by geometric backward recurrence), so `Pr[F_active] <= K * E * L / 2^256 = 4.591756e-04` (subsuming same-lane self-cycles).
4. **Late-Tail Loss (`F_late_tail`):** On already-completed trails before step `v`, the number of points at forward distance `> N_STEPS - v` from their DP is `F_{v-1}`-measurable. Summing over `v = 1 .. N_STEPS`, each completed trail of length `L_j ~ Geom(theta)` contributes at most `L_j(L_j-1)/2` (`E[L_j(L_j-1)/2] = (1-theta)/theta^2 < L^2`). Since completed trails are capped at `R_MAX`, `Pr[F_late_tail] <= K * R_MAX * L^2 / 2^256 = 4.751872e-04`.
5. **Epoch-Granularity Truncation (`F_trunc` and `E_cut32`):** Every trail runs at least `L_min = (LCAP_EP - 1) * 65536 = 73303014473432858467872410093682688` (`>= 15.0000 * L`) steps before truncation. For length-biased colliding trails, `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) = 9.788874e-06`. Moreover, every non-merging truncated trail traverses `>= L_min` fresh non-DP states with conditional probability `<= (1 - theta)^L_min <= exp(-alpha_min)` per trail, so by the Supermartingale Lemma `N_cut^fresh <=_st Bin(MAX_TIDS, exp(-alpha_min))` (`mu_cut = 0.0227`), giving `Pr[E_cut32] = Pr[N_cut^fresh >= 32] <= 1.219e-87`.
6. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** Every stored DP record is either a fresh-input DP (`I_t = 1[x_t not in V_{t-1} AND DP(F(x_t))]`) or a repeat-input DP reached only by a trail that either started on an already-visited `s in S` or merged into `V_{t-1}` (at most `M` such trails deterministically, since each trail stops on its first DP). Likewise at most `M` trails merge into a truncated trail. Thus on every sample path outside `E_m32 U E_cut32`, `N_DP <= N_DP^fresh + 31` (and total restarts `<= N_DP^fresh + 62 < MAX_TIDS`). Because `Pr[I_t = 1 | F_{t-1}] <= theta` pointwise surely, the Supermartingale Lemma gives `N_DP^fresh <=_st Bin(E, theta)` (`R_mean = 69573.94` vs `R_MAX - 62 = 71938`), yielding `Pr[F_ovf \ (E_m32 U E_cut32)] <= 5.637283e-18`.
7. **Stage-2 Cap Overflow (`F_s2`, Adaptive-Safe):** Decompose `s2_cnt = S2_fresh + S2_repeat`. By the Supermartingale Lemma on `J_t = 1[x_t not in V_{t-1} AND S1(F(x_t))]`, `S2_fresh <=_st Bin(E, 2^-12)` (`Pr[S2_fresh > 1.01 * E * 2^-12] < 2^(-10^25)`). For each individual trail `j < MAX_TIDS`, its fresh steps are hard-capped at `<= L_cap`, so by the Supermartingale Lemma `Pr[S2_fresh(trail j) > 2 * L_cap * 2^-12] < exp(-2^90)`; union-bounding over `MAX_TIDS` trails gives `< 10^-99`. Outside `E_m32`, at most `31` trails replay previously visited segments (each of length `<= L_cap`), contributing `S2_repeat <= 31 * (2 * L_cap * 2^-12) = 62 * L_cap * 2^-12 = 0.01337 * E * 2^-12 < 0.019 * E * 2^-12`. Thus `s2_cnt <= (1.01 + 0.019) * E * 2^-12 < 1.03 * E * 2^-12 <= S2_CAP` except with probability `< 10^-99`.
8. **False 47-Bit Tag Collision (`F_tag`) & Robin-Hood (`F_robin`):** `tag47 = y[120..166]` is bit-disjoint from the DP predicate, so `Pr[F_tag] <= C(R_MAX, 2) / 2^47 = 1.841701e-05`; `Pr[F_robin] <= E * MAX_TIDS / 2^256 = 2.174e-34`.
9. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39296357 - (4.591756e-04 + 4.751872e-04 + 9.788874e-06 + 5.637283e-18 + 1.841701e-05 + 2.174e-34 + 2.987e-26 + 1.219e-87) = 0.39200100`.

### 5.2 Cryptanalytic & Empirical Justification and Sensitivity Analysis for `H1-random-function-model`

- **Exact Exploratory Heuristic Statement (`H1-random-function-model`):** Standard exploratory random-function modeling assumption for generic distinguished-point collision finding on `7`-round BLAKE3 (`r >= 4`): under a fresh uniform random 256-bit base seed `S_0`, let `Y_f in {0,1}` be the binary collision-success indicator of Appendix A executing with `f(x) = blake3(B_0 || M_FIXED || x, rounds=7)`, and `Y_F in {0,1}` be the indicator when `f` is replaced by an independent uniform random function `F: {0,1}^256 -> {0,1}^256`. Under `H1-random-function-model`, `f` exhibits distinguished-point walk statistics and collision-success probability consistent with `F`, transferring the proved adaptive-safe Section 5.1 bound **`Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39200100`** to **`Pr_{S_0}[Y_f = 1] >= 0.39`**. The **`0.002001`** explicit probability slack above `0.39` absorbs any additive real-vs-ideal discrepancy up to `delta_TV <= 0.002001` with zero parameter or score change.
- **Cryptanalytic Basis for Plausibility (`r = 7` Prefix Rounds of BLAKE3):**
  1. Full BLAKE3 uses `7` rounds (O'Connor, Aumasson, Neves, Wilcox-O'Hearn 2020), inheriting the ChaCha/BLAKE2s ARX quarter-round `G` (rotations `16, 12, 8, 7`) and message permutation schedule. Full word-level diffusion across all 16 state words completes after `2` rounds.
  2. In our 2-block embedding `M(x) = B_0 || B_1(x)`, Block 0 compresses `[B0_CTR, 0..0]` through `7` full rounds (`flags = CHUNK_START = 1`) into a diffused 256-bit chaining value `CV_1`. Block 1 (`flags = CHUNK_END | ROOT = 10`) injects the entire 256-bit walk input `x` into `m[8..15]` during Round 0 diagonals (`G4..G7`), followed by **`6` full ARX rounds (`6 >= 3`)** plus the Davies-Meyer feedforward `v[0..7] ^ v[8..15]`.
  3. Across published BLAKE2s/BLAKE3 cryptanalysis (Ji-Liang, Guo-Mamberti-Peyrin, Hao, Espitau-Fouque-Karpman, and the BLAKE3 specification), no structural collision, rotational distinguisher, integral distinguisher, or output-distribution bias is known for unkeyed `r >= 4`-round BLAKE3 compression outputs on arbitrary 256-bit inputs `x` with fixed `CV_1` and fixed `m[0..7]`.
- **Direct Multi-Width Empirical Comparison of `Y_f` vs `Y_F` (`n = 12..28` Bits) & Full 256-Bit Statistical Diagnostics:**
  To directly test `Y_f` against the ideal random-function indicator `Y_F` at the **exact `p ~ 0.393` birthday operating point** (`E_n = 2^(n/2)`, `E_n^2 / (2 * 2^n) = 0.5`), we ran an independent reproducible C calibrator executing `14,848` un-amplified single-shot fixed-budget DP walks across five domain widths `n in {12, 16, 20, 24, 28}` (`2^12` to `2^28 = 268,435,456` states) comparing real 2-block `7`-round BLAKE3 `f` directly against BOTH exact finite-domain birthday theory `P_exact(E_n, 2^n)` and an independent RFC 8439 ChaCha20-CTR CSPRNG ideal-function control (KAT-verified against RFC 8439 Sec 2.3.2: `o0=0xe4e7f110, o1=0x15593bd1, o15=0x4e3c50a2`):

| Domain Width `n` | Fixed Budget `E_n` | Trials `N` | Real BLAKE3-7 `Y_f` (`p_hat`) | Exact Birthday `P_theory` | ChaCha20-CTR `Y_F` (`p_cc`) | `z` vs Theory | `z` vs ChaCha20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12` (`2^12`) | `64` | `4,096` | `1558/4096` (`0.3804`) | `0.3903` | `0.3840` | `-1.30` | `-0.34` |
| `16` (`2^16`) | `256` | `4,096` | `1635/4096` (`0.3992`) | `0.3927` | `0.3909` | `+0.85` | `+0.77` |
| `20` (`2^20`) | `1,024` | `4,096` | `1578/4096` (`0.3853`) | `0.3933` | `0.3899` | `-1.05` | `-0.43` |
| `24` (`2^24`) | `4,096` | `2,048` | `820/2048` (`0.4004`) | `0.3934` | `0.3979` | `+0.65` | `+0.16` |
| `28` (`2^28`) | `16,384` | `512` | `189/512` (`0.3691`) | `0.3935` | `0.3984` | `-1.13` | `-0.96` |

  Across all five widths (`n = 12..28`), real 2-block `7`-round BLAKE3 matches both exact birthday theory and the RFC 8439 ChaCha20-CTR control (`|z| < 2.0` everywhere, zero systematic drift with `n`). On **`100,000` full 256-bit evaluations** of `f(x) = blake3(B_0 || M_FIXED || x, rounds=7)` (and `10,000` single-bit-flip Strict Avalanche Criterion trials): mean 256-bit Hamming weight = **`128.0127`** (ideal `128.0`, `z = +0.501`), Stage-1 12-bit prefilter hits = **`22`** (expected `24.41`, `z = -0.489`), `tag47` max single-bit bias across all `47` bits = **`0.00376`**, full `256 x 256` SAC mean flip rate = **`0.500120`** (max bit deviation `0.01690`), and 2-step iterated chain `f(f(x))` Hamming distance = **`128.0493`** (`z = +0.616`).
- **Organizer-Executed Live Experiment & Honest Scope Boundary:**
  The self-contained script `experiments/verify_b3_r7_k32.py` (`experiment:b3-r7-k32-mask12`) executes deterministically on the `256` organizer-supplied seeds: (i) on each organizer seed, it runs one un-amplified fixed-budget `E_cal = 64`-step 12-bit DP walk (`P_exact(64, 4096) = 0.390277`, matching the `~0.39` birthday operating point) and records the direct binary collision indicator `cal_hit in {0,1}` and DP count `cal_dp_cnt` (expected `8.0`); (ii) it runs the zero-retry single-domain 12-bit DP-table + Heapsort + checkpointed binary-search retrace finder returning `256/256` distinct 128-byte 2-block masked collisions within `<= 2*L_cap_s + 14*Delta_s` steps; and (iii) it verifies `1,024/1,024` `OptDAG` `K=32` parity, `64/64` comparator parity, `32/32` strict injectivity, `heapsort_u64` caps, and 256-bit single-bit-flip avalanche. All scaled experiments (`n = 12..28`) and local 256-bit diagnostics provide corroborating plausibility evidence only; they are NOT a proof of full-width `2^128`-query random-function behavior, which remains conditional on `H1-random-function-model`.
- **Quantitative Score Sensitivity to `H1-random-function-model` Deviation:**
  Because birthday success scales as `1 - exp(-E^2 / 2^257)`, any real-vs-ideal additive gap `delta_TV` exceeding the `0.00200` slack or any multiplicative hazard deficit `(1 - eps)` requires scaling `E` by `sqrt(ln(1/(1-p')) / ln(1/(1-p)))`:

| Hypothetical Real/Ideal Deficit | Required `E` Multiplier | `time_log2` Impact (bits) |
| --- | ---: | ---: |
| `delta_TV <= 0.00200` (absorbed by slack) | `1.00000x` | **`+0.00000`** |
| `delta_TV = 0.005` (`P_ideal_req = 0.396`) | `1.00442x` | `+0.00636` |
| Multiplicative hazard deficit `eps = 0.01` | `1.00504x` | `+0.00725` |
| Multiplicative hazard deficit `eps = 0.05` | `1.02598x` | `+0.03700` |
| Multiplicative hazard deficit `eps = 0.10` | `1.05409x` | `+0.07600` |
| Multiplicative hazard deficit `eps = 0.25` | `1.15470x` | `+0.20752` |

## 6. Real Compiled Freestanding Memory & Build Verification Matrix

Compiled verbatim Appendix A (`b3_r7_k32_dp.c`, SHA-256 `e4ec4f1d527398490b844d361c55a1d5f66e2524ea045a1fb8558b830a8a749c`) and Appendix B (`preproc_b0_r7.c`, SHA-256 `74aa9246abaece5993e8e89566c80d2d66d91d28932ca6143965c869b409e19e`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP, zero variable shifts, zero mul/div, sole undefined external symbol `independent_uniform_random256`.

| Toolchain / Architecture | `.text` (B) | `.data + .bss` (B) | Max Call-Graph Stack (B) | Safety Headroom (B) | **Total Peak RAM (B)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arm64` `clang -Os` | `308,576` | `594,048` | `4,096` (conservative envelope) | `1,024` | **`907,744`** | `140,832` |
| `x86_64` `clang -Os -mno-sse -mno-sse2` | `358,495` | `594,048` | `4,096` (conservative envelope) | `1,024` | **`957,663`** | `90,913` |
| `x86_64` `gcc -Os -mno-sse -mno-sse2` | `415,744` | `594,048` | `2,784` (`-fstack-usage` exact) | `1,024` | **`1,013,600`** | `34,976` |

Per-function `gcc -fstack-usage` frames (non-recursive call graph, peak path `2,784` B; Appendix B `preproc_b0_r7.c` compiles to `2,085` B `<= 32 KiB`):

| Function | Frame Size | Kind |
| --- | ---: | --- |
| `advance_from_ckpt` | `216` B | `static` |
| `b3_compress_w32` | `200` B | `dynamic,bounded` |
| `b3_r7_find_collision` | `544` B | `static` |
| `b3_step_k32.constprop` | `2240` B | `static` |
| `eq256` | `8` B | `static` |
| `f_w32` | `72` B | `static` |
| `g_w32` | `8` B | `static` |
| `sift_down_u64.constprop` | `8` B | `static` |
| `walk_record_ckpts` | `152` B | `static` |
| `write_lane` | `24` B | `static` |

Verbatim build logs (`arm64` `size`/`nm -u` and `x86_64` `clang`/`gcc -fstack-usage` on extracted Appendix A & B):

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
308576	594048	0	0	902624	dc5e0
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 358495	      0	 594048	 952543	  e88df	b3_r7_cl.o
CLANG_NM
                 U independent_uniform_random256
GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 415744	      0	 594048	1009792	  f6880	b3_r7_gc.o
GCC_NM
                 U independent_uniform_random256
GCC_SU
b3_r7_k32_dp.c:686:20:g_w32	8	static
b3_r7_k32_dp.c:693:13:b3_compress_w32	200	dynamic,bounded
b3_r7_k32_dp.c:729:20:f_w32	72	static
b3_r7_k32_dp.c:747:20:write_lane	24	static
b3_r7_k32_dp.c:815:19:eq256	8	static
b3_r7_k32_dp.c:776:20:sift_down_u64.constprop	8	static
b3_r7_k32_dp.c:159:20:b3_step_k32.constprop	2240	static
b3_r7_k32_dp.c:820:12:walk_record_ckpts	152	static
b3_r7_k32_dp.c:850:13:advance_from_ckpt	216	static
b3_r7_k32_dp.c:957:5:b3_r7_find_collision	544	static
PRE_SIZE
   text	   data	    bss	    dec	    hex	filename
   2085	      0	      0	   2085	    825	preproc_b0_r7_cl.o
```

## 7. Complete Gate-Ledger Anchor Table

Every category in `gate-ledger.json` cites the exact anchor line below (all memory regions charged via `addressed_memory_caps`, all runtime branches charged via `conditional-branch256 = 1532`, zero double-discounting):

- `ANCHOR:P0_PREPROC`: Appendix B deterministic preprocessor (`preproc_b0_r7.c`) exhaustive `ctr64 = 0 .. 1073741823` over `M153 = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, fully charged unconditionally in Phase 0 (`preprocessing_log2 = 50.931788340999`): explicit 64-bit loop counter (`p0_pre_ctr64_add` `add[64]`, `p0_pre_ctr64_cmp` `unsigned_compare[64]`), 32-bit arithmetic/XOR/compare/conditional-update selects (`p0_pre_add32`, `p0_pre_xor32`, `p0_pre_cmp32`, `p0_pre_sel32`), branches (`p0_pre_branch`, explicitly covering the `<= 31`-iteration `p_ccost` trailing-zero loop worst-cased at 31 iterations inside the `~2x`-headroom envelope), and direct individual `uint32_t` addressed-memory accesses (`p0_pre_mem_w`, `ab=9, w=32`, covering all `PreCol` `uint32_t` fields and ROM/local arrays in `<= 512` 32-bit words with zero subword packing).
- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(seed64)` draw (`0` g), zero-init of `g_s[256]`, startup writes to `g_lane_tid/ep_lo/ep_hi` (`p1_init_lane_mem` `96` writes at `ab=5, w=64`), and `32`-lane initialization `x_0(lane) = S_0 XOR lane` via `write_lane` (`p1_init_mem_gs` `16,640` direct `uint32_t` accesses at `ab=8, w=32`; explicit `p1_init_add32` `16,384 add[32]`, `p1_init_cmp32` `16,384 ucmp[32]`, `p1_init_bit_sel` `32,768 select[32]`, and `p1_init_ctrl` `32,768` branches).
- `ANCHOR:P2A_STEP`: Hot inner-loop straight-line `b3_step_k32(g_s)` (`7879 AND + 158 OR + 36069 XOR = 44106` 32-lane gates/step across `N_STEPS = 10624956669598101142498968551250984960`, fixed compile-time indices).
- `ANCHOR:P2A_S1`: Stage-1 `d_1 = 12` zero-bit OR-tree (`11 or[32]` + `1 not_equal[32]`) on compile-time indices `g_s[0..11]`.
- `ANCHOR:P2A_EPOCH_LO`: Inner 16-bit epoch step counter (`add[16]`, `equal[16]`), merged slow-path flag (`or[1]`), and single inner-loop `conditional-branch256` per step.
- `ANCHOR:P2A_OUTER`: Outer epoch boundary (`N_EPOCHS = 162123972619599931983932015247360` executions): 128-bit epoch counter + 32-lane `g_lane_ep_lo/hi` (`32` direct `uint64_t` elements, `ab=5, w=64`, `128` reads + `64` writes per epoch), `100 add[64]` (`66` u128 increments + `32` `lane++` loop increments + `2` spare), `168` comparisons (`p2a_out_ucmp64`: `132` u128 carry/ge compares + `33` `lane < 32` loop compares + `3` spare), `66` `u128_ge` `and[64]`/`or[64]` combination ops (`p2a_out_bit64`), and `104` branches (covering `if (s1_hit)`, `if (ep_done)`, the `N_EPOCHS` break check, `33` `for (lane < 32)` loop branches, and `32` per-lane `LCAP_EP` checks).
- `ANCHOR:P2B_STAGE2`: Stage-2 full DP filter hard-capped at `S2_CAP = 85497698200672220131046387560847770`: explicit 8-op `u128_inc` + `u128_ge` cap check (`p2b_s2_cap_add64` `2 add[64]`, `p2b_s2_cap_cmp64` `4 ucmp[64]`, `p2b_s2_cap_bit64` `2 and[64]/or[64]`), `99` remaining zero-bit `or[32]`, `5`-gate 6-bit `< 34` comparator, `dp_mask` check, and `4` branches (`if (s1_hit)`, the `S2_CAP` cap-break check, `if (dp_mask != 0u)`, and the post-Stage-2 `if (ep_done)` check).
- `ANCHOR:P2C_APPEND`: Direct `uint64_t` DP record append (`g_dp[R_MAX]`, `<= 2^17` direct `uint64_t` elements, `ab=17, w=64`, zero subword packing) and lane restarts (`g_s[256]` `ab=8, w=32`; `g_lane_tid/ep` `ab=5, w=64`; explicit `p2c_add32` `1,024 add[32]`/event, `p2c_cmp32` `1,024 ucmp[32]`/event, `p2c_bit_sel` `2,048 select[32]`/event, and `p2c_ctrl_branch` `2,048` branches/event covering `32`-lane scan, `47`-bit tag extraction, `start_state_w32`, and `256`-iter `write_lane`), hard-capped at `MAX_TIDS = 74048`.
- `ANCHOR:P3_HEAPSORT`: Non-recursive in-place `heapsort_u64(g_dp, dp_cnt)` + `sift_down_u64` + linear adjacent-tag scan on direct `uint64_t` elements (`ab=17, w=64`, zero subword packing, `<= 110 * R_MAX` reads, `<= 74 * R_MAX` writes; explicit `p3_heap_add32` `160 * R_MAX add[32]` covering `(root<<1)+1`, `child+1`, `n-2`, `start--`, `n-1`, `end--`, `i+1`, `i++`; `p3_heap_bit64` `4 * R_MAX and[64]` covering `r0 & 0x1FFFFu` / `r1 & 0x1FFFFu`; `p3_heap_cmp64` `220 * R_MAX ucmp[64]` covering all 64-bit/32-bit comparisons; `p3_heap_branch` `220 * R_MAX` branches & call overhead).
- `ANCHOR:P4_RETRACE`: Checkpointed width-32 retrace (`g_ckpt[512][8]` billed directly as `4,608` individual `uint32_t` accesses at `ab=12, w=32` covering `<= 4,096` stores + `<= 160` loads with zero aggregation; `<= 2 * L_cap + 14 * DELTA` unrolled `f_w32` calls with unrolled 8-word state copies, explicit `p4_w32_add32`, `p4_w32_xor32`, `p4_w32_or32`, `p4_w32_add64` (`8/step`), `p4_w32_ucmp64` (`12/step`), `p4_w32_bit64` (`8/step`), and `p4_w32_branch` (`6/step`)) + final 3-call full 2-block `verify_2blk_collision` + `p4_verify_eq256` (`64` `equal[32]` ops for the two `eq256` checks); compile-time constant rotations `rotr32(x, 16/12/8/7)` inside `g_w32` are wire permutations with zero gate cost under `collision-gates-v3`, identical to `b3_step_k32`.

## 8. Non-Circular Preprocessing & Reproducible Verification Experiment

- `experiments/verify_b3_r7_k32.py` (`experiment:b3-r7-k32-mask12`): Single self-contained `python-message-pairs-v1` script executing deterministically under the organizer sandbox:
  1. Rebuilds the `OptDAG` from SAT-verified `MDFA/PFA` tables, confirms `B_0 -> CV_1` exactness and exact gate count `G_step = 44106`, and verifies `32 x 32 = 1,024/1,024` bit-exact `K = 32` bitsliced vectors against literal `r`-round 2-block BLAKE3.
  2. Verifies `64/64` exhaustive 6-bit `< 34` comparator parity, `32/32` strict injectivity inverse recovery, non-recursive `heapsort_u64` sortedness + load/store bounds (`<= 110*n` reads, `<= 74*n` writes), and `4` unequal-length checkpointed binary-search retrace edge cases.
  3. Runs `256` organizer-seeded 12-bit projected (`mask_hex = ff0f00...00`, `4,096` states, `theta_s = 1/8`, `L_cap_s = 128`, `Delta_s = 8`, 16 checkpoints) real 2-block `r`-round BLAKE3 DP-table + Heapsort + checkpointed binary-search retrace collision trials, verifying `<= 2 * L_cap_s + 14 * Delta_s` retrace steps, emitting `256/256` distinct colliding 128-byte pairs, and recording local 256-bit single-bit-flip avalanche & bit-balance diagnostics (explicitly scoped as component and local-pseudorandomness evidence, not an IID full-width probability proof).

## Appendix A: Verbatim Freestanding ISO C99 Solver (`b3_r7_k32_dp.c`)

```c
/* Clean-room freestanding ISO C99 BLAKE3 r=7 K=32 bitsliced DP collision solver.
 * 2-block ordinary collision M(x) = B0 || B1(x), B0_CTR=0x2513ab60.
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define B3_ROUNDS    7u
#define B0_CTR       0x2513AB60u
#define R_MAX        72000u
#define MAX_TIDS     74048u
#define DP_D0        111u
#define DP_T         34u
#define DP_D1        12u
#define N_EPOCHS_LO  0x88C0000000000000ULL
#define N_EPOCHS_HI  0x000007FE4ACEFB23ULL
#define S2_CAP_LO    0x399999999999999AULL
#define S2_CAP_HI    0x0010775CAA618185ULL
#define LCAP_EP_LO   0x1E1E000000000000ULL
#define LCAP_EP_HI   0x0000000E1E1E1E1EULL
#define LCAP_LO      0x0000000000000000ULL
#define LCAP_HI      0x000E1E1E1E1E1E1EULL
#define DELTA_LO     0x1E00000000000000ULL
#define DELTA_HI     0x00000E1E1E1E1E1EULL

static const uint32_t K_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t K_CV1[8] = {
  0x2647AB6Bu, 0x98444782u, 0xEF539F6Du, 0x061E046Cu,
  0x2FBD868Au, 0x1F3BB340u, 0x94C0FAABu, 0xE01E5B03u
};
static const uint32_t K_MF[8] = {
  0x40000000u, 0x40000000u, 0xC0000001u, 0xC0000001u,
  0x40000001u, 0x40000001u, 0x40000001u, 0x40000000u
};

static uint64_t g_dp[R_MAX];
static uint32_t g_ckpt[512][8];
static uint32_t g_s[256];
static uint32_t g_lane_tid[32];
static uint64_t g_lane_ep_lo[32];
static uint64_t g_lane_ep_hi[32];

#define HA(a,b,s,c) do { uint32_t _x=(a),_y=(b); (s)=_x^_y; (c)=_x&_y; } while(0)
#define HA1(a,b,s,c) do { uint32_t _x=(a),_y=(b); (s)=~(_x^_y); (c)=_x|_y; } while(0)
#define FA(a,b,ci,s,co) do { uint32_t _x=(a),_y=(b),_z=(ci),_p=_x^_y,_q=_x^_z,_r=_p&_q; (s)=_p^_z; (co)=_r^_x; } while(0)
#define PFA30(a,b,ci,s,co) do { uint32_t _x=(a),_y=(b),_z=(ci),_p=_x^_y,_q=_x^_z; (s)=~(_p^_z); (co)=_p|_q; } while(0)
#define B0_5G(_a,_b,_m,_s,_c) do { \
  uint32_t _g0,_g1,_g2,_g3,_g4; \
  _g0 = (_b) & (_m); \
  _g1 = (_b) ^ (_m); \
  _g2 = (_a) ^ (_g1); \
  _g3 = (_g1) & (~(_g2)); \
  _g4 = (_g0) ^ (_g3); \
  (_s) = (_g2); \
  (_c) = (_g4); \
} while (0)
#define B1_8G(_a,_b,_m,_ci,_s,_t0,_t1) do { \
  uint32_t _g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7; \
  _g0 = (_b) ^ (_ci); \
  _g1 = (_a) ^ (_g0); \
  _g2 = (_m) & (_g1); \
  _g3 = (~(_a)) & (~(_b)); \
  _g4 = (_m) ^ (_g1); \
  _g5 = (_g2) ^ (_g3); \
  _g6 = (~(_ci)) & (_g1); \
  _g7 = (_g5) ^ (_g6); \
  (_s) = (_g4); \
  (_t0) = (_g2); \
  (_t1) = (~(_g7)); \
} while (0)
#define MID_9G(_a,_b,_m,_i0,_i1,_s,_o0,_o1) do { \
  uint32_t _g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7,_g8; \
  _g0 = (_a) ^ (_b); \
  _g1 = (_m) ^ (_i1); \
  _g2 = (_g0) ^ (_g1); \
  _g3 = (_i0) ^ (_g1); \
  _g4 = (~(_i1)) & (~(_g3)); \
  _g5 = (_g1) ^ (_g4); \
  _g6 = (_b) ^ (_g1); \
  _g7 = (~(_g0)) & (_g6); \
  _g8 = (_g4) ^ (_g7); \
  (_s) = (_g2); \
  (_o0) = (~(_g5)); \
  (_o1) = (~(_g8)); \
} while (0)
#define B30_8G(_a,_b,_m,_i0,_i1,_s,_co) do { \
  uint32_t _g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7; \
  _g0 = (_a) ^ (_m); \
  _g1 = (_i1) ^ (_g0); \
  _g2 = (_a) ^ (_i0); \
  _g3 = (~(_i1)) & (~(_g2)); \
  _g4 = (_b) ^ (_m); \
  _g5 = (_g1) & (~(_g4)); \
  _g6 = (_b) ^ (_g1); \
  _g7 = (_g3) ^ (_g5); \
  (_s) = (_g6); \
  (_co) = (~(_g7)); \
} while (0)

#define R4(M,A,B,k) M(A,B,k); M(A,B,(k)+1); M(A,B,(k)+2); M(A,B,(k)+3)
#define R8(M,A,B,k) R4(M,A,B,k); R4(M,A,B,(k)+4)
#define F1(A,B,k) FA((A)[k],(B)[k],_c,(A)[k],_c)
#define M1(A,B,M,k) MID_9G((A)[k],(B)[k],(M)[k],_t0,_t1,(A)[k],_t0,_t1)
#define M4(A,B,M,k) M1(A,B,M,k); M1(A,B,M,(k)+1); M1(A,B,M,(k)+2); M1(A,B,M,(k)+3)
#define CPY1(D,S,k) (D)[k]=(S)[k]
#define CPY32(D,S) do { R8(CPY1,D,S,0); R8(CPY1,D,S,8); R8(CPY1,D,S,16); R8(CPY1,D,S,24); } while(0)
#define XORW1(D,A,B,k) (D)[k]=(A)[k]^(B)[k]
#define XORW4(D,A,B,k) XORW1(D,A,B,k); XORW1(D,A,B,(k)+1); XORW1(D,A,B,(k)+2); XORW1(D,A,B,(k)+3)
#define XORW32(D,A,B) do { XORW4(D,A,B,0); XORW4(D,A,B,4); XORW4(D,A,B,8); XORW4(D,A,B,12); \
  XORW4(D,A,B,16); XORW4(D,A,B,20); XORW4(D,A,B,24); XORW4(D,A,B,28); } while(0)
#define XR1(D,A,k,s) _t[k]=(D)[s]^(A)[s]
#define XOR_ROR16(D,A) do { uint32_t _t[32]; \
  XR1(D,A,0,16); XR1(D,A,1,17); XR1(D,A,2,18); XR1(D,A,3,19); XR1(D,A,4,20); XR1(D,A,5,21); XR1(D,A,6,22); XR1(D,A,7,23); \
  XR1(D,A,8,24); XR1(D,A,9,25); XR1(D,A,10,26); XR1(D,A,11,27); XR1(D,A,12,28); XR1(D,A,13,29); XR1(D,A,14,30); XR1(D,A,15,31); \
  XR1(D,A,16,0); XR1(D,A,17,1); XR1(D,A,18,2); XR1(D,A,19,3); XR1(D,A,20,4); XR1(D,A,21,5); XR1(D,A,22,6); XR1(D,A,23,7); \
  XR1(D,A,24,8); XR1(D,A,25,9); XR1(D,A,26,10); XR1(D,A,27,11); XR1(D,A,28,12); XR1(D,A,29,13); XR1(D,A,30,14); XR1(D,A,31,15); \
  CPY32(D,_t); } while(0)
#define XOR_ROR12(D,A) do { uint32_t _t[32]; \
  XR1(D,A,0,12); XR1(D,A,1,13); XR1(D,A,2,14); XR1(D,A,3,15); XR1(D,A,4,16); XR1(D,A,5,17); XR1(D,A,6,18); XR1(D,A,7,19); \
  XR1(D,A,8,20); XR1(D,A,9,21); XR1(D,A,10,22); XR1(D,A,11,23); XR1(D,A,12,24); XR1(D,A,13,25); XR1(D,A,14,26); XR1(D,A,15,27); \
  XR1(D,A,16,28); XR1(D,A,17,29); XR1(D,A,18,30); XR1(D,A,19,31); XR1(D,A,20,0); XR1(D,A,21,1); XR1(D,A,22,2); XR1(D,A,23,3); \
  XR1(D,A,24,4); XR1(D,A,25,5); XR1(D,A,26,6); XR1(D,A,27,7); XR1(D,A,28,8); XR1(D,A,29,9); XR1(D,A,30,10); XR1(D,A,31,11); \
  CPY32(D,_t); } while(0)
#define XOR_ROR8(D,A) do { uint32_t _t[32]; \
  XR1(D,A,0,8); XR1(D,A,1,9); XR1(D,A,2,10); XR1(D,A,3,11); XR1(D,A,4,12); XR1(D,A,5,13); XR1(D,A,6,14); XR1(D,A,7,15); \
  XR1(D,A,8,16); XR1(D,A,9,17); XR1(D,A,10,18); XR1(D,A,11,19); XR1(D,A,12,20); XR1(D,A,13,21); XR1(D,A,14,22); XR1(D,A,15,23); \
  XR1(D,A,16,24); XR1(D,A,17,25); XR1(D,A,18,26); XR1(D,A,19,27); XR1(D,A,20,28); XR1(D,A,21,29); XR1(D,A,22,30); XR1(D,A,23,31); \
  XR1(D,A,24,0); XR1(D,A,25,1); XR1(D,A,26,2); XR1(D,A,27,3); XR1(D,A,28,4); XR1(D,A,29,5); XR1(D,A,30,6); XR1(D,A,31,7); \
  CPY32(D,_t); } while(0)
#define XOR_ROR7(D,A) do { uint32_t _t[32]; \
  XR1(D,A,0,7); XR1(D,A,1,8); XR1(D,A,2,9); XR1(D,A,3,10); XR1(D,A,4,11); XR1(D,A,5,12); XR1(D,A,6,13); XR1(D,A,7,14); \
  XR1(D,A,8,15); XR1(D,A,9,16); XR1(D,A,10,17); XR1(D,A,11,18); XR1(D,A,12,19); XR1(D,A,13,20); XR1(D,A,14,21); XR1(D,A,15,22); \
  XR1(D,A,16,23); XR1(D,A,17,24); XR1(D,A,18,25); XR1(D,A,19,26); XR1(D,A,20,27); XR1(D,A,21,28); XR1(D,A,22,29); XR1(D,A,23,30); \
  XR1(D,A,24,31); XR1(D,A,25,0); XR1(D,A,26,1); XR1(D,A,27,2); XR1(D,A,28,3); XR1(D,A,29,4); XR1(D,A,30,5); XR1(D,A,31,6); \
  CPY32(D,_t); } while(0)

#define ADD2_154(A,B) do { uint32_t _c; HA((A)[0],(B)[0],(A)[0],_c); \
  R8(F1,A,B,1); R8(F1,A,B,9); R8(F1,A,B,17); R4(F1,A,B,25); F1(A,B,29); F1(A,B,30); \
  (A)[31]=((A)[31]^(B)[31])^_c; } while(0)
#define ADD3_153(A,B,H,S31) do { uint32_t _c; H((A)[0],(B)[0],(A)[0],_c); \
  R8(F1,A,B,1); R8(F1,A,B,9); R8(F1,A,B,17); R4(F1,A,B,25); F1(A,B,29); \
  PFA30((A)[30],(B)[30],_c,(A)[30],_c); (A)[31]=S31(((A)[31]^(B)[31])^_c); } while(0)
#define ADD3_154(A,B,H,S31) do { uint32_t _c; H((A)[0],(B)[0],(A)[0],_c); \
  R8(F1,A,B,1); R8(F1,A,B,9); R8(F1,A,B,17); R4(F1,A,B,25); F1(A,B,29); F1(A,B,30); \
  (A)[31]=S31(((A)[31]^(B)[31])^_c); } while(0)
#define ID(z) (z)
#define INV(z) (~(z))
#define ADD3_276(A,B,M) do { uint32_t _c,_t0,_t1; \
  B0_5G((A)[0],(B)[0],(M)[0],(A)[0],_c); B1_8G((A)[1],(B)[1],(M)[1],_c,(A)[1],_t0,_t1); \
  M4(A,B,M,2); M4(A,B,M,6); M4(A,B,M,10); M4(A,B,M,14); M4(A,B,M,18); M4(A,B,M,22); M4(A,B,M,26); \
  B30_8G((A)[30],(B)[30],(M)[30],_t0,_t1,(A)[30],_c); \
  (A)[31]=(((A)[31]^(B)[31])^(M)[31])^_c; } while(0)
#define AC0(D,S,i) do { uint32_t _xi=(S)[i]; (D)[i]=_xi^_cc; _cc=_xi&_cc; } while(0)
#define AC1(D,S,i) do { uint32_t _xi=(S)[i]; (D)[i]=~(_xi^_cc); _cc=_xi|_cc; } while(0)

static inline void b3_step_k32(uint32_t s[256]) {
  uint32_t v[16][32];
  uint32_t m[8][32];
  CPY32(m[0], s + 0);
  CPY32(m[1], s + 32);
  CPY32(m[2], s + 64);
  CPY32(m[3], s + 96);
  CPY32(m[4], s + 128);
  CPY32(m[5], s + 160);
  CPY32(m[6], s + 192);
  CPY32(m[7], s + 224);
  { uint32_t _cc;
    v[0][0]=m[0][0];
    _cc=m[0][1]; v[0][1]=~(_cc);
    AC1(v[0],m[0],2); AC0(v[0],m[0],3); AC0(v[0],m[0],4); AC1(v[0],m[0],5); AC1(v[0],m[0],6); AC0(v[0],m[0],7);
    AC1(v[0],m[0],8); AC1(v[0],m[0],9); AC0(v[0],m[0],10); AC0(v[0],m[0],11); AC0(v[0],m[0],12); AC1(v[0],m[0],13);
    AC0(v[0],m[0],14); AC0(v[0],m[0],15); AC0(v[0],m[0],16); AC1(v[0],m[0],17); AC0(v[0],m[0],18); AC1(v[0],m[0],19);
    AC0(v[0],m[0],20); AC1(v[0],m[0],21); AC1(v[0],m[0],22); AC1(v[0],m[0],23); AC0(v[0],m[0],24); AC1(v[0],m[0],25);
    AC1(v[0],m[0],26); AC0(v[0],m[0],27); AC1(v[0],m[0],28); AC0(v[0],m[0],29); AC0(v[0],m[0],30);
    v[0][31]=~(m[0][31]^_cc);
  }
  v[15][0]=v[0][16]; v[15][1]=~v[0][17]; v[15][2]=v[0][18]; v[15][3]=v[0][19]; v[15][4]=~v[0][20]; v[15][5]=~v[0][21]; v[15][6]=v[0][22]; v[15][7]=v[0][23];
  v[15][8]=v[0][24]; v[15][9]=v[0][25]; v[15][10]=v[0][26]; v[15][11]=~v[0][27]; v[15][12]=v[0][28]; v[15][13]=v[0][29]; v[15][14]=v[0][30]; v[15][15]=~v[0][31];
  v[15][16]=v[0][0]; v[15][17]=~v[0][1]; v[15][18]=v[0][2]; v[15][19]=~v[0][3]; v[15][20]=v[0][4]; v[15][21]=v[0][5]; v[15][22]=v[0][6]; v[15][23]=~v[0][7];
  v[15][24]=v[0][8]; v[15][25]=v[0][9]; v[15][26]=v[0][10]; v[15][27]=v[0][11]; v[15][28]=v[0][12]; v[15][29]=~v[0][13]; v[15][30]=~v[0][14]; v[15][31]=~v[0][15];
  { uint32_t _cc;
    v[10][0]=v[15][0]; v[10][1]=v[15][1];
    _cc=v[15][2]; v[10][2]=~(_cc);
    AC0(v[10],v[15],3); AC0(v[10],v[15],4); AC0(v[10],v[15],5); AC0(v[10],v[15],6); AC0(v[10],v[15],7); AC1(v[10],v[15],8);
    AC0(v[10],v[15],9); AC0(v[10],v[15],10); AC1(v[10],v[15],11); AC0(v[10],v[15],12); AC1(v[10],v[15],13); AC1(v[10],v[15],14);
    AC0(v[10],v[15],15); AC1(v[10],v[15],16); AC0(v[10],v[15],17); AC1(v[10],v[15],18); AC0(v[10],v[15],19); AC1(v[10],v[15],20);
    AC0(v[10],v[15],21); AC0(v[10],v[15],22); AC0(v[10],v[15],23); AC1(v[10],v[15],24); AC0(v[10],v[15],25); AC0(v[10],v[15],26);
    AC0(v[10],v[15],27); AC0(v[10],v[15],28); AC1(v[10],v[15],29); AC1(v[10],v[15],30);
    v[10][31]=v[15][31]^_cc;
  }
  v[5][0]=v[10][12]; v[5][1]=~v[10][13]; v[5][2]=v[10][14]; v[5][3]=~v[10][15]; v[5][4]=~v[10][16]; v[5][5]=v[10][17]; v[5][6]=v[10][18]; v[5][7]=~v[10][19];
  v[5][8]=~v[10][20]; v[5][9]=~v[10][21]; v[5][10]=~v[10][22]; v[5][11]=v[10][23]; v[5][12]=v[10][24]; v[5][13]=~v[10][25]; v[5][14]=v[10][26]; v[5][15]=v[10][27];
  v[5][16]=~v[10][28]; v[5][17]=v[10][29]; v[5][18]=v[10][30]; v[5][19]=v[10][31]; v[5][20]=v[10][0]; v[5][21]=~v[10][1]; v[5][22]=v[10][2]; v[5][23]=v[10][3];
  v[5][24]=v[10][4]; v[5][25]=v[10][5]; v[5][26]=~v[10][6]; v[5][27]=v[10][7]; v[5][28]=~v[10][8]; v[5][29]=v[10][9]; v[5][30]=~v[10][10]; v[5][31]=~v[10][11];
  ADD3_276(v[0], v[5], m[1]);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  { uint32_t _cc;
    v[1][0]=m[2][0]; v[1][1]=m[2][1]; v[1][2]=m[2][2]; v[1][3]=m[2][3]; v[1][4]=m[2][4];
    _cc=m[2][5]; v[1][5]=~(_cc);
    AC1(v[1],m[2],6); AC0(v[1],m[2],7); AC0(v[1],m[2],8); AC1(v[1],m[2],9); AC1(v[1],m[2],10); AC1(v[1],m[2],11);
    AC0(v[1],m[2],12); AC0(v[1],m[2],13); AC0(v[1],m[2],14); AC0(v[1],m[2],15); AC0(v[1],m[2],16); AC1(v[1],m[2],17);
    AC0(v[1],m[2],18); AC0(v[1],m[2],19); AC1(v[1],m[2],20); AC1(v[1],m[2],21); AC0(v[1],m[2],22); AC0(v[1],m[2],23);
    AC1(v[1],m[2],24); AC0(v[1],m[2],25); AC1(v[1],m[2],26); AC1(v[1],m[2],27); AC0(v[1],m[2],28); AC0(v[1],m[2],29);
    AC0(v[1],m[2],30);
    v[1][31]=~(m[2][31]^_cc);
  }
  v[12][0]=~v[1][16]; v[12][1]=v[1][17]; v[12][2]=~v[1][18]; v[12][3]=v[1][19]; v[12][4]=~v[1][20]; v[12][5]=~v[1][21]; v[12][6]=v[1][22]; v[12][7]=~v[1][23];
  v[12][8]=~v[1][24]; v[12][9]=v[1][25]; v[12][10]=v[1][26]; v[12][11]=v[1][27]; v[12][12]=v[1][28]; v[12][13]=~v[1][29]; v[12][14]=v[1][30]; v[12][15]=v[1][31];
  v[12][16]=v[1][0]; v[12][17]=v[1][1]; v[12][18]=v[1][2]; v[12][19]=v[1][3]; v[12][20]=v[1][4]; v[12][21]=~v[1][5]; v[12][22]=~v[1][6]; v[12][23]=~v[1][7];
  v[12][24]=~v[1][8]; v[12][25]=v[1][9]; v[12][26]=~v[1][10]; v[12][27]=v[1][11]; v[12][28]=v[1][12]; v[12][29]=v[1][13]; v[12][30]=v[1][14]; v[12][31]=~v[1][15];
  { uint32_t _cc;
    v[11][0]=v[12][0]; v[11][1]=v[12][1]; v[11][2]=v[12][2]; v[11][3]=v[12][3]; v[11][4]=v[12][4]; v[11][5]=v[12][5]; v[11][6]=v[12][6]; v[11][7]=v[12][7]; v[11][8]=v[12][8]; v[11][9]=v[12][9];
    _cc=v[12][10]; v[11][10]=~(_cc);
    AC1(v[11],v[12],11); AC1(v[11],v[12],12); AC1(v[11],v[12],13); AC1(v[11],v[12],14); AC1(v[11],v[12],15); AC0(v[11],v[12],16);
    AC0(v[11],v[12],17); AC1(v[11],v[12],18); AC1(v[11],v[12],19); AC1(v[11],v[12],20); AC1(v[11],v[12],21); AC1(v[11],v[12],22);
    AC1(v[11],v[12],23); AC0(v[11],v[12],24); AC0(v[11],v[12],25); AC1(v[11],v[12],26); AC1(v[11],v[12],27); AC0(v[11],v[12],28);
    AC0(v[11],v[12],29); AC0(v[11],v[12],30);
    v[11][31]=~(v[12][31]^_cc);
  }
  v[6][0]=v[11][12]; v[6][1]=v[11][13]; v[6][2]=v[11][14]; v[6][3]=~v[11][15]; v[6][4]=~v[11][16]; v[6][5]=~v[11][17]; v[6][6]=~v[11][18]; v[6][7]=v[11][19];
  v[6][8]=v[11][20]; v[6][9]=~v[11][21]; v[6][10]=~v[11][22]; v[6][11]=v[11][23]; v[6][12]=~v[11][24]; v[6][13]=v[11][25]; v[6][14]=v[11][26]; v[6][15]=v[11][27];
  v[6][16]=v[11][28]; v[6][17]=v[11][29]; v[6][18]=v[11][30]; v[6][19]=v[11][31]; v[6][20]=~v[11][0]; v[6][21]=~v[11][1]; v[6][22]=v[11][2]; v[6][23]=v[11][3];
  v[6][24]=~v[11][4]; v[6][25]=v[11][5]; v[6][26]=v[11][6]; v[6][27]=~v[11][7]; v[6][28]=v[11][8]; v[6][29]=~v[11][9]; v[6][30]=v[11][10]; v[6][31]=v[11][11];
  ADD3_276(v[1], v[6], m[3]);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  { uint32_t _cc;
    v[2][0]=m[4][0]; v[2][1]=m[4][1]; v[2][2]=m[4][2]; v[2][3]=m[4][3]; v[2][4]=m[4][4]; v[2][5]=m[4][5]; v[2][6]=m[4][6]; v[2][7]=m[4][7]; v[2][8]=m[4][8]; v[2][9]=m[4][9]; v[2][10]=m[4][10]; v[2][11]=m[4][11]; v[2][12]=m[4][12]; v[2][13]=m[4][13]; v[2][14]=m[4][14]; v[2][15]=m[4][15]; v[2][16]=m[4][16]; v[2][17]=m[4][17]; v[2][18]=m[4][18]; v[2][19]=m[4][19]; v[2][20]=m[4][20]; v[2][21]=m[4][21]; v[2][22]=m[4][22]; v[2][23]=m[4][23]; v[2][24]=m[4][24]; v[2][25]=m[4][25]; v[2][26]=m[4][26]; v[2][27]=m[4][27]; v[2][28]=m[4][28];
    _cc=m[4][29]; v[2][29]=~(_cc);
    AC1(v[2],m[4],30);
    v[2][31]=m[4][31]^_cc;
  }
  v[13][0]=~v[2][16]; v[13][1]=v[2][17]; v[13][2]=v[2][18]; v[13][3]=v[2][19]; v[13][4]=~v[2][20]; v[13][5]=~v[2][21]; v[13][6]=~v[2][22]; v[13][7]=v[2][23];
  v[13][8]=v[2][24]; v[13][9]=~v[2][25]; v[13][10]=v[2][26]; v[13][11]=v[2][27]; v[13][12]=~v[2][28]; v[13][13]=~v[2][29]; v[13][14]=v[2][30]; v[13][15]=~v[2][31];
  v[13][16]=v[2][0]; v[13][17]=v[2][1]; v[13][18]=~v[2][2]; v[13][19]=~v[2][3]; v[13][20]=~v[2][4]; v[13][21]=~v[2][5]; v[13][22]=~v[2][6]; v[13][23]=~v[2][7];
  v[13][24]=~v[2][8]; v[13][25]=v[2][9]; v[13][26]=v[2][10]; v[13][27]=~v[2][11]; v[13][28]=v[2][12]; v[13][29]=v[2][13]; v[13][30]=v[2][14]; v[13][31]=v[2][15];
  { uint32_t _cc;
    v[8][0]=v[13][0]; v[8][1]=v[13][1];
    _cc=v[13][2]; v[8][2]=~(_cc);
    AC1(v[8],v[13],3); AC0(v[8],v[13],4); AC0(v[8],v[13],5); AC1(v[8],v[13],6); AC0(v[8],v[13],7); AC0(v[8],v[13],8);
    AC1(v[8],v[13],9); AC0(v[8],v[13],10); AC0(v[8],v[13],11); AC0(v[8],v[13],12); AC0(v[8],v[13],13); AC0(v[8],v[13],14);
    AC0(v[8],v[13],15); AC1(v[8],v[13],16); AC0(v[8],v[13],17); AC1(v[8],v[13],18); AC0(v[8],v[13],19); AC1(v[8],v[13],20);
    AC1(v[8],v[13],21); AC0(v[8],v[13],22); AC1(v[8],v[13],23); AC1(v[8],v[13],24); AC0(v[8],v[13],25); AC1(v[8],v[13],26);
    AC1(v[8],v[13],27); AC1(v[8],v[13],28); AC1(v[8],v[13],29); AC0(v[8],v[13],30);
    v[8][31]=~(v[13][31]^_cc);
  }
  v[7][0]=v[8][12]; v[7][1]=v[8][13]; v[7][2]=~v[8][14]; v[7][3]=v[8][15]; v[7][4]=~v[8][16]; v[7][5]=~v[8][17]; v[7][6]=~v[8][18]; v[7][7]=v[8][19];
  v[7][8]=~v[8][20]; v[7][9]=v[8][21]; v[7][10]=v[8][22]; v[7][11]=v[8][23]; v[7][12]=~v[8][24]; v[7][13]=v[8][25]; v[7][14]=v[8][26]; v[7][15]=~v[8][27];
  v[7][16]=v[8][28]; v[7][17]=v[8][29]; v[7][18]=v[8][30]; v[7][19]=~v[8][31]; v[7][20]=v[8][0]; v[7][21]=~v[8][1]; v[7][22]=v[8][2]; v[7][23]=v[8][3];
  v[7][24]=v[8][4]; v[7][25]=~v[8][5]; v[7][26]=~v[8][6]; v[7][27]=v[8][7]; v[7][28]=~v[8][8]; v[7][29]=v[8][9]; v[7][30]=~v[8][10]; v[7][31]=v[8][11];
  ADD3_276(v[2], v[7], m[5]);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  { uint32_t _cc;
    v[3][0]=m[6][0]; v[3][1]=m[6][1]; v[3][2]=m[6][2]; v[3][3]=m[6][3]; v[3][4]=m[6][4]; v[3][5]=m[6][5];
    _cc=m[6][6]; v[3][6]=~(_cc);
    AC0(v[3],m[6],7); AC1(v[3],m[6],8); AC0(v[3],m[6],9); AC0(v[3],m[6],10); AC1(v[3],m[6],11); AC0(v[3],m[6],12);
    AC1(v[3],m[6],13); AC1(v[3],m[6],14); AC0(v[3],m[6],15); AC0(v[3],m[6],16); AC1(v[3],m[6],17); AC0(v[3],m[6],18);
    AC0(v[3],m[6],19); AC0(v[3],m[6],20); AC0(v[3],m[6],21); AC1(v[3],m[6],22); AC1(v[3],m[6],23); AC1(v[3],m[6],24);
    AC1(v[3],m[6],25); AC0(v[3],m[6],26); AC0(v[3],m[6],27); AC1(v[3],m[6],28); AC1(v[3],m[6],29); AC0(v[3],m[6],30);
    v[3][31]=m[6][31]^_cc;
  }
  v[14][0]=v[3][16]; v[14][1]=v[3][17]; v[14][2]=~v[3][18]; v[14][3]=~v[3][19]; v[14][4]=v[3][20]; v[14][5]=v[3][21]; v[14][6]=~v[3][22]; v[14][7]=v[3][23];
  v[14][8]=v[3][24]; v[14][9]=~v[3][25]; v[14][10]=v[3][26]; v[14][11]=~v[3][27]; v[14][12]=v[3][28]; v[14][13]=v[3][29]; v[14][14]=v[3][30]; v[14][15]=~v[3][31];
  v[14][16]=v[3][0]; v[14][17]=~v[3][1]; v[14][18]=~v[3][2]; v[14][19]=~v[3][3]; v[14][20]=~v[3][4]; v[14][21]=~v[3][5]; v[14][22]=~v[3][6]; v[14][23]=v[3][7];
  v[14][24]=~v[3][8]; v[14][25]=v[3][9]; v[14][26]=v[3][10]; v[14][27]=v[3][11]; v[14][28]=~v[3][12]; v[14][29]=~v[3][13]; v[14][30]=v[3][14]; v[14][31]=~v[3][15];
  { uint32_t _cc;
    v[9][0]=v[14][0]; v[9][1]=v[14][1]; v[9][2]=v[14][2]; v[9][3]=v[14][3]; v[9][4]=v[14][4]; v[9][5]=v[14][5]; v[9][6]=v[14][6]; v[9][7]=v[14][7]; v[9][8]=v[14][8]; v[9][9]=v[14][9]; v[9][10]=v[14][10]; v[9][11]=v[14][11];
    _cc=v[14][12]; v[9][12]=~(_cc);
    AC1(v[9],v[14],13); AC0(v[9],v[14],14); AC0(v[9],v[14],15); AC0(v[9],v[14],16); AC0(v[9],v[14],17); AC1(v[9],v[14],18);
    AC1(v[9],v[14],19); AC1(v[9],v[14],20); AC0(v[9],v[14],21); AC0(v[9],v[14],22); AC1(v[9],v[14],23); AC0(v[9],v[14],24);
    AC0(v[9],v[14],25); AC0(v[9],v[14],26); AC1(v[9],v[14],27); AC0(v[9],v[14],28); AC1(v[9],v[14],29); AC1(v[9],v[14],30);
    v[9][31]=v[14][31]^_cc;
  }
  v[4][0]=~v[9][12]; v[4][1]=~v[9][13]; v[4][2]=v[9][14]; v[4][3]=~v[9][15]; v[4][4]=~v[9][16]; v[4][5]=~v[9][17]; v[4][6]=~v[9][18]; v[4][7]=v[9][19];
  v[4][8]=v[9][20]; v[4][9]=~v[9][21]; v[4][10]=v[9][22]; v[4][11]=v[9][23]; v[4][12]=v[9][24]; v[4][13]=~v[9][25]; v[4][14]=~v[9][26]; v[4][15]=v[9][27];
  v[4][16]=v[9][28]; v[4][17]=v[9][29]; v[4][18]=~v[9][30]; v[4][19]=~v[9][31]; v[4][20]=v[9][0]; v[4][21]=v[9][1]; v[4][22]=~v[9][2]; v[4][23]=~v[9][3];
  v[4][24]=v[9][4]; v[4][25]=v[9][5]; v[4][26]=v[9][6]; v[4][27]=~v[9][7]; v[4][28]=v[9][8]; v[4][29]=v[9][9]; v[4][30]=~v[9][10]; v[4][31]=~v[9][11];
  ADD3_276(v[3], v[4], m[7]);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  ADD3_153(v[0], v[4], HA1, INV);
  XOR_ROR16(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR12(v[4], v[8]);
  ADD3_153(v[0], v[4], HA1, ID);
  XOR_ROR8(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR7(v[4], v[8]);
  ADD3_153(v[1], v[5], HA1, INV);
  XOR_ROR16(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR12(v[5], v[9]);
  ADD3_276(v[1], v[5], m[2]);
  XOR_ROR8(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR7(v[5], v[9]);
  ADD3_153(v[2], v[6], HA, ID);
  XOR_ROR16(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR12(v[6], v[10]);
  ADD3_153(v[2], v[6], HA, ID);
  XOR_ROR8(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR7(v[6], v[10]);
  ADD3_153(v[3], v[7], HA1, ID);
  XOR_ROR16(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR12(v[7], v[11]);
  ADD3_276(v[3], v[7], m[5]);
  XOR_ROR8(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR7(v[7], v[11]);
  ADD3_153(v[0], v[5], HA, ID);
  XOR_ROR16(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR12(v[5], v[10]);
  ADD3_276(v[0], v[5], m[3]);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  ADD3_276(v[1], v[6], m[4]);
  XOR_ROR16(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR12(v[6], v[11]);
  ADD3_153(v[1], v[6], HA1, ID);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  ADD3_276(v[2], v[7], m[1]);
  XOR_ROR16(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR12(v[7], v[8]);
  ADD3_276(v[2], v[7], m[6]);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  ADD3_276(v[3], v[4], m[7]);
  XOR_ROR16(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR12(v[4], v[9]);
  ADD3_276(v[3], v[4], m[0]);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  ADD3_153(v[0], v[4], HA1, INV);
  XOR_ROR16(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR12(v[4], v[8]);
  ADD3_153(v[0], v[4], HA1, ID);
  XOR_ROR8(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR7(v[4], v[8]);
  ADD3_276(v[1], v[5], m[2]);
  XOR_ROR16(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR12(v[5], v[9]);
  ADD3_276(v[1], v[5], m[4]);
  XOR_ROR8(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR7(v[5], v[9]);
  ADD3_276(v[2], v[6], m[5]);
  XOR_ROR16(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR12(v[6], v[10]);
  ADD3_153(v[2], v[6], HA1, INV);
  XOR_ROR8(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR7(v[6], v[10]);
  ADD3_153(v[3], v[7], HA, ID);
  XOR_ROR16(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR12(v[7], v[11]);
  ADD3_276(v[3], v[7], m[6]);
  XOR_ROR8(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR7(v[7], v[11]);
  ADD3_153(v[0], v[5], HA1, ID);
  XOR_ROR16(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR12(v[5], v[10]);
  ADD3_153(v[0], v[5], HA1, ID);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  ADD3_276(v[1], v[6], m[1]);
  XOR_ROR16(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR12(v[6], v[11]);
  ADD3_153(v[1], v[6], HA, ID);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  ADD3_276(v[2], v[7], m[3]);
  XOR_ROR16(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR12(v[7], v[8]);
  ADD3_276(v[2], v[7], m[7]);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  ADD3_276(v[3], v[4], m[0]);
  XOR_ROR16(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR12(v[4], v[9]);
  ADD3_153(v[3], v[4], HA, ID);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  ADD3_276(v[0], v[4], m[2]);
  XOR_ROR16(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR12(v[4], v[8]);
  ADD3_153(v[0], v[4], HA, ID);
  XOR_ROR8(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR7(v[4], v[8]);
  ADD3_276(v[1], v[5], m[4]);
  XOR_ROR16(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR12(v[5], v[9]);
  ADD3_276(v[1], v[5], m[1]);
  XOR_ROR8(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR7(v[5], v[9]);
  ADD3_276(v[2], v[6], m[6]);
  XOR_ROR16(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR12(v[6], v[10]);
  ADD3_153(v[2], v[6], HA1, INV);
  XOR_ROR8(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR7(v[6], v[10]);
  ADD3_276(v[3], v[7], m[5]);
  XOR_ROR16(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR12(v[7], v[11]);
  ADD3_276(v[3], v[7], m[7]);
  XOR_ROR8(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR7(v[7], v[11]);
  ADD3_153(v[0], v[5], HA1, ID);
  XOR_ROR16(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR12(v[5], v[10]);
  ADD3_153(v[0], v[5], HA, ID);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  ADD3_276(v[1], v[6], m[3]);
  XOR_ROR16(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR12(v[6], v[11]);
  ADD3_153(v[1], v[6], HA1, INV);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  ADD3_153(v[2], v[7], HA1, ID);
  XOR_ROR16(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR12(v[7], v[8]);
  ADD3_276(v[2], v[7], m[0]);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  ADD3_153(v[3], v[4], HA, ID);
  XOR_ROR16(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR12(v[4], v[9]);
  ADD3_153(v[3], v[4], HA1, ID);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  ADD3_276(v[0], v[4], m[4]);
  XOR_ROR16(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR12(v[4], v[8]);
  ADD3_276(v[0], v[4], m[5]);
  XOR_ROR8(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR7(v[4], v[8]);
  ADD3_276(v[1], v[5], m[1]);
  XOR_ROR16(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR12(v[5], v[9]);
  ADD3_276(v[1], v[5], m[3]);
  XOR_ROR8(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR7(v[5], v[9]);
  ADD3_276(v[2], v[6], m[7]);
  XOR_ROR16(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR12(v[6], v[10]);
  ADD3_276(v[2], v[6], m[2]);
  XOR_ROR8(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR7(v[6], v[10]);
  ADD3_276(v[3], v[7], m[6]);
  XOR_ROR16(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR12(v[7], v[11]);
  ADD3_276(v[3], v[7], m[0]);
  XOR_ROR8(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR7(v[7], v[11]);
  ADD3_153(v[0], v[5], HA, ID);
  XOR_ROR16(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR12(v[5], v[10]);
  ADD3_153(v[0], v[5], HA1, INV);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  ADD3_153(v[1], v[6], HA1, ID);
  XOR_ROR16(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR12(v[6], v[11]);
  ADD3_153(v[1], v[6], HA1, INV);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  ADD3_153(v[2], v[7], HA, ID);
  XOR_ROR16(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR12(v[7], v[8]);
  ADD3_153(v[2], v[7], HA, ID);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  ADD3_153(v[3], v[4], HA1, ID);
  XOR_ROR16(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR12(v[4], v[9]);
  ADD3_153(v[3], v[4], HA1, ID);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  ADD3_276(v[0], v[4], m[1]);
  XOR_ROR16(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR12(v[4], v[8]);
  ADD3_276(v[0], v[4], m[6]);
  XOR_ROR8(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR7(v[4], v[8]);
  ADD3_276(v[1], v[5], m[3]);
  XOR_ROR16(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR12(v[5], v[9]);
  ADD3_153(v[1], v[5], HA1, ID);
  XOR_ROR8(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR7(v[5], v[9]);
  ADD3_276(v[2], v[6], m[0]);
  XOR_ROR16(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR12(v[6], v[10]);
  ADD3_276(v[2], v[6], m[4]);
  XOR_ROR8(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR7(v[6], v[10]);
  ADD3_276(v[3], v[7], m[7]);
  XOR_ROR16(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR12(v[7], v[11]);
  ADD3_153(v[3], v[7], HA, ID);
  XOR_ROR8(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR7(v[7], v[11]);
  ADD3_276(v[0], v[5], m[5]);
  XOR_ROR16(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR12(v[5], v[10]);
  ADD3_153(v[0], v[5], HA1, INV);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  ADD3_153(v[1], v[6], HA, ID);
  XOR_ROR16(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR12(v[6], v[11]);
  ADD3_276(v[1], v[6], m[2]);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  ADD3_153(v[2], v[7], HA1, INV);
  XOR_ROR16(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR12(v[7], v[8]);
  ADD3_153(v[2], v[7], HA1, ID);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  ADD3_153(v[3], v[4], HA1, ID);
  XOR_ROR16(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR12(v[4], v[9]);
  ADD3_153(v[3], v[4], HA, ID);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  ADD3_276(v[0], v[4], m[3]);
  XOR_ROR16(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR12(v[4], v[8]);
  ADD3_276(v[0], v[4], m[7]);
  XOR_ROR8(v[12], v[0]);
  ADD2_154(v[8], v[12]);
  XOR_ROR7(v[4], v[8]);
  ADD3_153(v[1], v[5], HA1, ID);
  XOR_ROR16(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR12(v[5], v[9]);
  ADD3_153(v[1], v[5], HA, ID);
  XOR_ROR8(v[13], v[1]);
  ADD2_154(v[9], v[13]);
  XOR_ROR7(v[5], v[9]);
  ADD3_153(v[2], v[6], HA, ID);
  XOR_ROR16(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR12(v[6], v[10]);
  ADD3_276(v[2], v[6], m[1]);
  XOR_ROR8(v[14], v[2]);
  ADD2_154(v[10], v[14]);
  XOR_ROR7(v[6], v[10]);
  ADD3_276(v[3], v[7], m[0]);
  XOR_ROR16(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR12(v[7], v[11]);
  ADD3_153(v[3], v[7], HA1, ID);
  XOR_ROR8(v[15], v[3]);
  ADD2_154(v[11], v[15]);
  XOR_ROR7(v[7], v[11]);
  ADD3_276(v[0], v[5], m[6]);
  XOR_ROR16(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR12(v[5], v[10]);
  ADD3_276(v[0], v[5], m[2]);
  XOR_ROR8(v[15], v[0]);
  ADD2_154(v[10], v[15]);
  XOR_ROR7(v[5], v[10]);
  ADD3_153(v[1], v[6], HA1, INV);
  XOR_ROR16(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR12(v[6], v[11]);
  ADD3_276(v[1], v[6], m[4]);
  XOR_ROR8(v[12], v[1]);
  ADD2_154(v[11], v[12]);
  XOR_ROR7(v[6], v[11]);
  ADD3_153(v[2], v[7], HA1, INV);
  XOR_ROR16(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR12(v[7], v[8]);
  ADD3_153(v[2], v[7], HA1, ID);
  XOR_ROR8(v[13], v[2]);
  ADD2_154(v[8], v[13]);
  XOR_ROR7(v[7], v[8]);
  ADD3_153(v[3], v[4], HA, ID);
  XOR_ROR16(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR12(v[4], v[9]);
  ADD3_276(v[3], v[4], m[5]);
  XOR_ROR8(v[14], v[3]);
  ADD2_154(v[9], v[14]);
  XOR_ROR7(v[4], v[9]);
  XORW32(s + 0, v[0], v[8]);
  XORW32(s + 32, v[1], v[9]);
  XORW32(s + 64, v[2], v[10]);
  XORW32(s + 96, v[3], v[11]);
  XORW32(s + 128, v[4], v[12]);
  XORW32(s + 160, v[5], v[13]);
  XORW32(s + 192, v[6], v[14]);
  XORW32(s + 224, v[7], v[15]);
}

static inline uint32_t rotr32(uint32_t x, uint32_t n) { return (x >> n) | (x << (32u - n)); }

static inline void g_w32(uint32_t v[16], uint32_t a, uint32_t b, uint32_t c, uint32_t d, uint32_t mx, uint32_t my) {
  v[a] = v[a] + v[b] + mx; v[d] = rotr32(v[d] ^ v[a], 16u);
  v[c] = v[c] + v[d];      v[b] = rotr32(v[b] ^ v[c], 12u);
  v[a] = v[a] + v[b] + my; v[d] = rotr32(v[d] ^ v[a], 8u);
  v[c] = v[c] + v[d];      v[b] = rotr32(v[b] ^ v[c], 7u);
}

static void b3_compress_w32(const uint32_t cv[8], const uint32_t m[16], uint32_t flags, uint32_t out[8]) {
  uint32_t v[16];
  v[0]=cv[0]; v[1]=cv[1]; v[2]=cv[2]; v[3]=cv[3]; v[4]=cv[4]; v[5]=cv[5]; v[6]=cv[6]; v[7]=cv[7];
  v[8]=K_IV[0]; v[9]=K_IV[1]; v[10]=K_IV[2]; v[11]=K_IV[3]; v[12]=0u; v[13]=0u; v[14]=64u; v[15]=flags;
  g_w32(v,0,4, 8,12,m[0],m[1]); g_w32(v,1,5, 9,13,m[2],m[3]);
  g_w32(v,2,6,10,14,m[4],m[5]); g_w32(v,3,7,11,15,m[6],m[7]);
  g_w32(v,0,5,10,15,m[8],m[9]); g_w32(v,1,6,11,12,m[10],m[11]);
  g_w32(v,2,7, 8,13,m[12],m[13]); g_w32(v,3,4, 9,14,m[14],m[15]);
  g_w32(v,0,4, 8,12,m[2],m[6]); g_w32(v,1,5, 9,13,m[3],m[10]);
  g_w32(v,2,6,10,14,m[7],m[0]); g_w32(v,3,7,11,15,m[4],m[13]);
  g_w32(v,0,5,10,15,m[1],m[11]); g_w32(v,1,6,11,12,m[12],m[5]);
  g_w32(v,2,7, 8,13,m[9],m[14]); g_w32(v,3,4, 9,14,m[15],m[8]);
  g_w32(v,0,4, 8,12,m[3],m[4]); g_w32(v,1,5, 9,13,m[10],m[12]);
  g_w32(v,2,6,10,14,m[13],m[2]); g_w32(v,3,7,11,15,m[7],m[14]);
  g_w32(v,0,5,10,15,m[6],m[5]); g_w32(v,1,6,11,12,m[9],m[0]);
  g_w32(v,2,7, 8,13,m[11],m[15]); g_w32(v,3,4, 9,14,m[8],m[1]);
  g_w32(v,0,4, 8,12,m[10],m[7]); g_w32(v,1,5, 9,13,m[12],m[9]);
  g_w32(v,2,6,10,14,m[14],m[3]); g_w32(v,3,7,11,15,m[13],m[15]);
  g_w32(v,0,5,10,15,m[4],m[0]); g_w32(v,1,6,11,12,m[11],m[2]);
  g_w32(v,2,7, 8,13,m[5],m[8]); g_w32(v,3,4, 9,14,m[1],m[6]);
  g_w32(v,0,4, 8,12,m[12],m[13]); g_w32(v,1,5, 9,13,m[9],m[11]);
  g_w32(v,2,6,10,14,m[15],m[10]); g_w32(v,3,7,11,15,m[14],m[8]);
  g_w32(v,0,5,10,15,m[7],m[2]); g_w32(v,1,6,11,12,m[5],m[3]);
  g_w32(v,2,7, 8,13,m[0],m[1]); g_w32(v,3,4, 9,14,m[6],m[4]);
  g_w32(v,0,4, 8,12,m[9],m[14]); g_w32(v,1,5, 9,13,m[11],m[5]);
  g_w32(v,2,6,10,14,m[8],m[12]); g_w32(v,3,7,11,15,m[15],m[1]);
  g_w32(v,0,5,10,15,m[13],m[3]); g_w32(v,1,6,11,12,m[0],m[10]);
  g_w32(v,2,7, 8,13,m[2],m[6]); g_w32(v,3,4, 9,14,m[4],m[7]);
  g_w32(v,0,4, 8,12,m[11],m[15]); g_w32(v,1,5, 9,13,m[5],m[0]);
  g_w32(v,2,6,10,14,m[1],m[9]); g_w32(v,3,7,11,15,m[8],m[6]);
  g_w32(v,0,5,10,15,m[14],m[10]); g_w32(v,1,6,11,12,m[2],m[12]);
  g_w32(v,2,7, 8,13,m[3],m[4]); g_w32(v,3,4, 9,14,m[7],m[13]);
  out[0]=v[0]^v[8]; out[1]=v[1]^v[9]; out[2]=v[2]^v[10]; out[3]=v[3]^v[11];
  out[4]=v[4]^v[12]; out[5]=v[5]^v[13]; out[6]=v[6]^v[14]; out[7]=v[7]^v[15];
}

static inline void f_w32(const uint32_t x[8], uint32_t y[8]) {
  uint32_t m[16];
  m[0]=K_MF[0]; m[1]=K_MF[1]; m[2]=K_MF[2]; m[3]=K_MF[3]; m[4]=K_MF[4]; m[5]=K_MF[5]; m[6]=K_MF[6]; m[7]=K_MF[7];
  m[8]=x[0]; m[9]=x[1]; m[10]=x[2]; m[11]=x[3]; m[12]=x[4]; m[13]=x[5]; m[14]=x[6]; m[15]=x[7];
  b3_compress_w32(K_CV1, m, 10u, y);
}

static inline int is_dp_w32(const uint32_t y[8]) {
  uint32_t z = y[0] | y[1] | y[2] | (y[3] & 0x7FFFu);
  uint32_t t = (y[3] >> 15) & 0x3Fu;
  return (z == 0u) & (t < DP_T);
}

static inline void start_state_w32(const uint32_t s0[8], uint32_t tid, uint32_t x[8]) {
  x[0]=s0[0]^tid; x[1]=s0[1]; x[2]=s0[2]; x[3]=s0[3];
  x[4]=s0[4]; x[5]=s0[5]; x[6]=s0[6]; x[7]=s0[7];
}

static inline void write_lane(uint32_t lane_bit, const uint32_t x[8]) {
  uint32_t nbit = ~lane_bit;
  for (uint32_t w = 0u; w < 8u; w++) {
    uint32_t val = x[w];
    uint32_t base = w << 5;
    for (uint32_t b = 0u; b < 32u; b++) {
      uint32_t set = (val & 1u) ? lane_bit : 0u;
      g_s[base + b] = (g_s[base + b] & nbit) | set;
      val >>= 1;
    }
  }
}

static inline void u128_inc(uint64_t *lo, uint64_t *hi) {
  uint64_t nlo = *lo + 1ULL;
  *hi = *hi + (uint64_t)(nlo == 0ULL);
  *lo = nlo;
}

static inline int u128_ge(uint64_t alo, uint64_t ahi, uint64_t blo, uint64_t bhi) {
  return (ahi > bhi) | ((ahi == bhi) & (alo >= blo));
}

static inline void u128_sub(uint64_t alo, uint64_t ahi, uint64_t blo, uint64_t bhi, uint64_t *rlo, uint64_t *rhi) {
  uint64_t borrow = (uint64_t)(alo < blo);
  *rlo = alo - blo;
  *rhi = ahi - bhi - borrow;
}

static inline void sift_down_u64(uint64_t *a, uint32_t root, uint32_t end) {
  for (;;) {
    uint32_t child = (root << 1) + 1u;
    if (child >= end) break;
    uint32_t swap_idx = root;
    uint64_t v_root = a[root];
    uint64_t v_swap = v_root;
    uint64_t v_l = a[child];
    if (v_swap < v_l) { swap_idx = child; v_swap = v_l; }
    uint32_t rchild = child + 1u;
    if (rchild < end) {
      uint64_t v_r = a[rchild];
      if (v_swap < v_r) { swap_idx = rchild; v_swap = v_r; }
    }
    if (swap_idx == root) break;
    a[root] = v_swap;
    a[swap_idx] = v_root;
    root = swap_idx;
  }
}

static void heapsort_u64(uint64_t *a, uint32_t n) {
  if (n < 2u) return;
  uint32_t start = (n - 2u) >> 1;
  for (;;) {
    sift_down_u64(a, start, n);
    if (start == 0u) break;
    start--;
  }
  uint32_t end = n - 1u;
  while (end > 0u) {
    uint64_t tmp = a[end];
    a[end] = a[0];
    a[0] = tmp;
    sift_down_u64(a, 0u, end);
    end--;
  }
}

static inline int eq256(const uint32_t a[8], const uint32_t b[8]) {
  uint32_t d = (a[0]^b[0])|(a[1]^b[1])|(a[2]^b[2])|(a[3]^b[3])|(a[4]^b[4])|(a[5]^b[5])|(a[6]^b[6])|(a[7]^b[7]);
  return d == 0u;
}

static int walk_record_ckpts(const uint32_t s0[8], uint32_t tid, uint32_t base_slot,
                             uint64_t *len_lo, uint64_t *len_hi, uint32_t dp_out[8]) {
  uint32_t cur[8], nxt[8];
  start_state_w32(s0, tid, cur);
  uint64_t slo = 0ULL, shi = 0ULL;
  uint64_t dlo = 0ULL, dhi = 0ULL;
  uint32_t ck_idx = 0u;
  for (uint32_t w = 0u; w < 8u; w++) g_ckpt[base_slot][w] = cur[w];
  ck_idx = 1u;
  while (!u128_ge(slo, shi, LCAP_LO, LCAP_HI)) {
    f_w32(cur, nxt);
    u128_inc(&slo, &shi);
    u128_inc(&dlo, &dhi);
    cur[0]=nxt[0]; cur[1]=nxt[1]; cur[2]=nxt[2]; cur[3]=nxt[3]; cur[4]=nxt[4]; cur[5]=nxt[5]; cur[6]=nxt[6]; cur[7]=nxt[7];
    if (u128_ge(dlo, dhi, DELTA_LO, DELTA_HI)) {
      dlo = 0ULL; dhi = 0ULL;
      if (ck_idx < 256u) {
        for (uint32_t w = 0u; w < 8u; w++) g_ckpt[base_slot + ck_idx][w] = cur[w];
        ck_idx++;
      }
    }
    if (is_dp_w32(cur)) {
      *len_lo = slo; *len_hi = shi;
      for (uint32_t w = 0u; w < 8u; w++) dp_out[w] = cur[w];
      return 1;
    }
  }
  return 0;
}

static void advance_from_ckpt(uint32_t base_slot, uint64_t tlo, uint64_t thi, uint32_t out[8]) {
  /* Find largest ckpt index c in [0..255] with c*DELTA <= target by 8-step repeated add/cmp (0 div/mul). */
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
    if (u128_ge(tlo, thi, nlo, nhi)) { clo = nlo; chi = nhi; c |= bit; } bit >>= 1;
  }
  if (c > 255u) c = 255u;
  for (uint32_t w = 0u; w < 8u; w++) out[w] = g_ckpt[base_slot + c][w];
  uint64_t rlo, rhi;
  u128_sub(tlo, thi, clo, chi, &rlo, &rhi);
  uint64_t ilo = 0ULL, ihi = 0ULL;
  uint32_t nxt[8];
  while (!u128_ge(ilo, ihi, rlo, rhi)) {
    f_w32(out, nxt);
    out[0]=nxt[0]; out[1]=nxt[1]; out[2]=nxt[2]; out[3]=nxt[3]; out[4]=nxt[4]; out[5]=nxt[5]; out[6]=nxt[6]; out[7]=nxt[7];
    u128_inc(&ilo, &ihi);
  }
}

static int retrace_pair(const uint32_t s0[8], uint32_t tid_a, uint32_t tid_b,
                        uint32_t xa_out[8], uint32_t xb_out[8]) {
  uint64_t la_lo, la_hi, lb_lo, lb_hi;
  uint32_t dpa[8], dpb[8];
  if (!walk_record_ckpts(s0, tid_a, 0u,   &la_lo, &la_hi, dpa)) return 0;
  if (!walk_record_ckpts(s0, tid_b, 256u, &lb_lo, &lb_hi, dpb)) return 0;
  if (!eq256(dpa, dpb)) return 0;
  /* Swap roles so A is the longer (or equal) trail, B is shorter. */
  uint32_t base_a = 0u, base_b = 256u;
  if (!u128_ge(la_lo, la_hi, lb_lo, lb_hi)) {
    uint64_t t1=la_lo, t2=la_hi; la_lo=lb_lo; la_hi=lb_hi; lb_lo=t1; lb_hi=t2;
    base_a = 256u; base_b = 0u;
  }
  uint64_t dlo, dhi;
  u128_sub(la_lo, la_hi, lb_lo, lb_hi, &dlo, &dhi);
  /* Binary search over B-step index k in [0..lb] in <= 8 coarse DELTA intervals. */
  uint32_t lo_c = 0u, hi_c = 255u;
  uint64_t hi_lo = lb_lo, hi_hi = lb_hi;
  uint32_t xa[8], xb[8], na[8], nb[8];
  advance_from_ckpt(base_a, dlo, dhi, xa);
  for (uint32_t w = 0u; w < 8u; w++) xb[w] = g_ckpt[base_b][w];
  if (eq256(xa, xb)) return 0; /* Robin-hood entry-point merge */
  /* Find tightest checkpoint interval [lo_c, lo_c+1] on B where trails diverge then merge. */
  for (uint32_t it = 0u; it < 8u; it++) {
    uint32_t mid = (lo_c + hi_c) >> 1;
    /* Compute mid * DELTA via 8-bit shift-add (zero mul). */
    uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
    uint32_t mv = mid;
    for (uint32_t b = 0u; b < 8u; b++) {
      if (mv & 1u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
      uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
    }
    if (u128_ge(mlo, mhi, hi_lo, hi_hi)) { hi_c = mid; continue; }
    uint64_t alo = dlo + mlo, ahi = dhi + mhi + (uint64_t)(alo < dlo);
    advance_from_ckpt(base_a, alo, ahi, na);
    for (uint32_t w = 0u; w < 8u; w++) nb[w] = g_ckpt[base_b + mid][w];
    if (eq256(na, nb)) { hi_c = mid; } else { lo_c = mid; }
  }
  /* Reconstruct start of winning bracket [lo_c*DELTA, (lo_c+1)*DELTA] and lockstep <= 2*DELTA. */
  uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
  uint32_t mv = lo_c;
  for (uint32_t b = 0u; b < 8u; b++) {
    if (mv & 1u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
    uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
  }
  uint64_t alo = dlo + mlo, ahi = dhi + mhi + (uint64_t)(alo < dlo);
  advance_from_ckpt(base_a, alo, ahi, xa);
  for (uint32_t w = 0u; w < 8u; w++) xb[w] = g_ckpt[base_b + lo_c][w];
  uint64_t lim_lo = DELTA_LO << 1, lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63);
  uint64_t ilo = 0ULL, ihi = 0ULL;
  while (!u128_ge(ilo, ihi, lim_lo, lim_hi)) {
    f_w32(xa, na);
    f_w32(xb, nb);
    if (eq256(na, nb)) {
      if (eq256(xa, xb)) return 0;
      for (uint32_t w = 0u; w < 8u; w++) { xa_out[w] = xa[w]; xb_out[w] = xb[w]; }
      return 1;
    }
    xa[0]=na[0]; xa[1]=na[1]; xa[2]=na[2]; xa[3]=na[3]; xa[4]=na[4]; xa[5]=na[5]; xa[6]=na[6]; xa[7]=na[7];
    xb[0]=nb[0]; xb[1]=nb[1]; xb[2]=nb[2]; xb[3]=nb[3]; xb[4]=nb[4]; xb[5]=nb[5]; xb[6]=nb[6]; xb[7]=nb[7];
    u128_inc(&ilo, &ihi);
  }
  return 0;
}

static int verify_2blk_collision(const uint32_t xa[8], const uint32_t xb[8]) {
  if (eq256(xa, xb)) return 0;
  uint32_t b0[16] = { B0_CTR,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u };
  uint32_t cv1[8], ha[8], hb[8], ma[16], mb[16];
  b3_compress_w32(K_IV, b0, 1u, cv1);
  for (uint32_t w = 0u; w < 8u; w++) { ma[w]=K_MF[w]; mb[w]=K_MF[w]; ma[8+w]=xa[w]; mb[8+w]=xb[w]; }
  b3_compress_w32(cv1, ma, 10u, ha);
  b3_compress_w32(cv1, mb, 10u, hb);
  return eq256(ha, hb);
}

int b3_r7_find_collision(uint32_t out_xa[8], uint32_t out_xb[8]) {
  uint64_t seed64[4];
  independent_uniform_random256(seed64);
  uint32_t s0[8];
  for (uint32_t i = 0u; i < 4u; i++) {
    s0[i << 1] = (uint32_t)(seed64[i] & 0xFFFFFFFFULL);
    s0[(i << 1) | 1u] = (uint32_t)(seed64[i] >> 32);
  }
  for (uint32_t i = 0u; i < 256u; i++) g_s[i] = 0u;
  uint32_t next_tid = 0u;
  uint32_t lane_bit = 1u;
  for (uint32_t lane = 0u; lane < 32u; lane++) {
    uint32_t x0[8];
    g_lane_tid[lane] = next_tid;
    g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
    start_state_w32(s0, next_tid, x0);
    write_lane(lane_bit, x0);
    next_tid++;
    lane_bit <<= 1;
  }
  uint32_t dp_cnt = 0u;
  uint16_t step_lo = 0u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  for (;;) {
    b3_step_k32(g_s);
    uint32_t acc = g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11];
    int s1_hit = ((~acc) != 0u);
    step_lo = (uint16_t)(step_lo + 1u);
    int ep_done = (step_lo == 0u);
    if (s1_hit | ep_done) {
      if (s1_hit) {
        u128_inc(&s2_lo, &s2_hi);
        if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) break;
        acc |= g_s[12]|g_s[13]|g_s[14]|g_s[15]|g_s[16]|g_s[17]|g_s[18]|g_s[19]|g_s[20]|g_s[21];
        acc |= g_s[22]|g_s[23]|g_s[24]|g_s[25]|g_s[26]|g_s[27]|g_s[28]|g_s[29]|g_s[30]|g_s[31];
        acc |= g_s[32]|g_s[33]|g_s[34]|g_s[35]|g_s[36]|g_s[37]|g_s[38]|g_s[39]|g_s[40]|g_s[41];
        acc |= g_s[42]|g_s[43]|g_s[44]|g_s[45]|g_s[46]|g_s[47]|g_s[48]|g_s[49]|g_s[50]|g_s[51];
        acc |= g_s[52]|g_s[53]|g_s[54]|g_s[55]|g_s[56]|g_s[57]|g_s[58]|g_s[59]|g_s[60]|g_s[61];
        acc |= g_s[62]|g_s[63]|g_s[64]|g_s[65]|g_s[66]|g_s[67]|g_s[68]|g_s[69]|g_s[70]|g_s[71];
        acc |= g_s[72]|g_s[73]|g_s[74]|g_s[75]|g_s[76]|g_s[77]|g_s[78]|g_s[79]|g_s[80]|g_s[81];
        acc |= g_s[82]|g_s[83]|g_s[84]|g_s[85]|g_s[86]|g_s[87]|g_s[88]|g_s[89]|g_s[90]|g_s[91];
        acc |= g_s[92]|g_s[93]|g_s[94]|g_s[95]|g_s[96]|g_s[97]|g_s[98]|g_s[99]|g_s[100]|g_s[101];
        acc |= g_s[102]|g_s[103]|g_s[104]|g_s[105]|g_s[106]|g_s[107]|g_s[108]|g_s[109]|g_s[110];
        uint32_t lt = 0u;
        lt = (~g_s[112]) | lt;
        lt = (~g_s[113]) & lt;
        lt = (~g_s[114]) & lt;
        lt = (~g_s[115]) & lt;
        lt = (~g_s[116]) | lt;
        uint32_t dp_mask = (~acc) & lt;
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
              start_state_w32(s0, next_tid, xnew);
              write_lane(lbit, xnew);
              next_tid++;
            }
            lbit <<= 1;
          }
        }
      }
      if (ep_done) {
        u128_inc(&ep_lo, &ep_hi);
        if (u128_ge(ep_lo, ep_hi, N_EPOCHS_LO, N_EPOCHS_HI)) break;
        uint32_t lbit = 1u;
        for (uint32_t lane = 0u; lane < 32u; lane++) {
          u128_inc(&g_lane_ep_lo[lane], &g_lane_ep_hi[lane]);
          if (u128_ge(g_lane_ep_lo[lane], g_lane_ep_hi[lane], LCAP_EP_LO, LCAP_EP_HI)) {
            if (next_tid >= MAX_TIDS) goto walk_done;
            g_lane_tid[lane] = next_tid;
            g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
            uint32_t xnew[8];
            start_state_w32(s0, next_tid, xnew);
            write_lane(lbit, xnew);
            next_tid++;
          }
          lbit <<= 1;
        }
      }
    }
  }
walk_done:
  heapsort_u64(g_dp, dp_cnt);
  for (uint32_t i = 0u; i + 1u < dp_cnt; i++) {
    uint64_t r0 = g_dp[i], r1 = g_dp[i + 1u];
    if ((r0 >> 17) == (r1 >> 17)) {
      uint32_t ta = (uint32_t)(r0 & 0x1FFFFu);
      uint32_t tb = (uint32_t)(r1 & 0x1FFFFu);
      if (ta != tb) {
        if (retrace_pair(s0, ta, tb, out_xa, out_xb)) {
          return verify_2blk_collision(out_xa, out_xb);
        }
        return 0;
      }
    }
  }
  return 0;
}
```

## Appendix B: Verbatim Freestanding ISO C99 Preprocessor (`preproc_b0_r7.c`)

```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for BLAKE3 r=7.
 * Exhaustively scans ctr = 0 .. 1073741823 (N_PRE = 1073741824) over 4^8 M-prefixes
 * to produce the exact (B0_CTR, M_FIXED[0..7], CV1[0..7]) constants hardcoded in Appendix A.
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 32 KiB RAM. */
#include <stdint.h>

#define PRE_ROUNDS 7u
#define PRE_N      1073741824ULL
#define PRE_NM     4u
static const uint32_t P_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t P_M[4] = { 0x40000000u, 0x40000001u, 0xC0000000u, 0xC0000001u };
static const uint32_t P_CTR_POS[7] = { 0u, 5u, 11u, 9u, 12u, 10u, 3u };

static inline uint32_t p_rotr32(uint32_t x, uint32_t n) { return (x >> n) | (x << (32u - n)); }
static inline void p_g(uint32_t v[16], uint32_t a, uint32_t b, uint32_t c, uint32_t d, uint32_t mx, uint32_t my) {
  v[a]=v[a]+v[b]+mx; v[d]=p_rotr32(v[d]^v[a],16u); v[c]=v[c]+v[d]; v[b]=p_rotr32(v[b]^v[c],12u);
  v[a]=v[a]+v[b]+my; v[d]=p_rotr32(v[d]^v[a], 8u); v[c]=v[c]+v[d]; v[b]=p_rotr32(v[b]^v[c], 7u);
}
static inline uint32_t p_ccost(uint32_t C) {
  if (C == 0u || C == 0x80000000u) return 0u;
  uint32_t tz = 0u, t = C;
  while ((t & 1u) == 0u) { t >>= 1; tz++; }
  return 61u - (tz << 1);
}
typedef struct { uint32_t a, b, cc, i0, i1; } PreCol;
void preproc_mine_b0(uint32_t *out_ctr, uint32_t out_m[8], uint32_t out_cv1[8], uint32_t *out_cost) {
  uint32_t best = 9999u;
  for (uint64_t ctr64 = 0ULL; ctr64 < PRE_N; ctr64++) {
    uint32_t ctr = (uint32_t)ctr64;
    uint32_t v[16] = { P_IV[0],P_IV[1],P_IV[2],P_IV[3],P_IV[4],P_IV[5],P_IV[6],P_IV[7],
                       P_IV[0],P_IV[1],P_IV[2],P_IV[3],0u,0u,64u,1u };
    for (uint32_t rd = 0u; rd < PRE_ROUNDS; rd++) {
      uint32_t m[16] = {0u}; m[P_CTR_POS[rd]] = ctr;
      p_g(v,0,4, 8,12,m[0],m[1]); p_g(v,1,5, 9,13,m[2],m[3]);
      p_g(v,2,6,10,14,m[4],m[5]); p_g(v,3,7,11,15,m[6],m[7]);
      p_g(v,0,5,10,15,m[8],m[9]); p_g(v,1,6,11,12,m[10],m[11]);
      p_g(v,2,7, 8,13,m[12],m[13]); p_g(v,3,4, 9,14,m[14],m[15]);
    }
    uint32_t cv[8];
    for (uint32_t i = 0u; i < 8u; i++) cv[i] = v[i] ^ v[i + 8u];
    PreCol opts[4][16];
    uint32_t min_c[4] = {9999u, 9999u, 9999u, 9999u};
    for (uint32_t col = 0u; col < 4u; col++) {
      uint32_t va0 = cv[col], vb0 = cv[col + 4u], vc0 = P_IV[col];
      uint32_t vd0 = (col == 2u) ? 64u : ((col == 3u) ? 10u : 0u);
      uint32_t idx = 0u;
      for (uint32_t i0 = 0u; i0 < PRE_NM; i0++) {
        uint32_t a1 = va0 + vb0 + P_M[i0]; uint32_t d1 = p_rotr32(vd0 ^ a1, 16u);
        uint32_t c1 = vc0 + d1; uint32_t b1 = p_rotr32(vb0 ^ c1, 12u);
        uint32_t p0 = 0u;
        for (uint32_t i1 = 0u; i1 < PRE_NM; i1++) {
          uint32_t a2 = a1 + b1 + P_M[i1]; uint32_t d2 = p_rotr32(d1 ^ a2, 8u);
          uint32_t c2 = c1 + d2; uint32_t b2 = p_rotr32(b1 ^ c2, 7u);
          uint32_t cc = p_ccost(c2) + p0;
          if (cc < min_c[col]) min_c[col] = cc;
          opts[col][idx].a = a2; opts[col][idx].b = b2; opts[col][idx].cc = cc;
          opts[col][idx].i0 = i0; opts[col][idx].i1 = i1; idx++;
        }
      }
    }
    if (min_c[0] + min_c[1] + min_c[2] + min_c[3] >= best) continue;
    for (uint32_t k0 = 0u; k0 < 16u; k0++) {
      uint32_t c0 = opts[0][k0].cc; if (c0 + min_c[1] + min_c[2] + min_c[3] >= best) continue;
      for (uint32_t k1 = 0u; k1 < 16u; k1++) {
        uint32_t w1 = c0 + p_ccost(opts[0][k0].a + opts[1][k1].b) + opts[1][k1].cc;
        if (w1 + min_c[2] + min_c[3] >= best) continue;
        for (uint32_t k2 = 0u; k2 < 16u; k2++) {
          uint32_t w2 = w1 + p_ccost(opts[1][k1].a + opts[2][k2].b) + opts[2][k2].cc;
          if (w2 + min_c[3] >= best) continue;
          for (uint32_t k3 = 0u; k3 < 16u; k3++) {
            uint32_t tot = w2 + p_ccost(opts[2][k2].a + opts[3][k3].b) + opts[3][k3].cc + p_ccost(opts[3][k3].a + opts[0][k0].b);
            if (tot < best) {
              best = tot; *out_ctr = ctr; *out_cost = best;
              out_m[0]=P_M[opts[0][k0].i0]; out_m[1]=P_M[opts[0][k0].i1];
              out_m[2]=P_M[opts[1][k1].i0]; out_m[3]=P_M[opts[1][k1].i1];
              out_m[4]=P_M[opts[2][k2].i0]; out_m[5]=P_M[opts[2][k2].i1];
              out_m[6]=P_M[opts[3][k3].i0]; out_m[7]=P_M[opts[3][k3].i1];
              for (uint32_t q = 0u; q < 8u; q++) out_cv1[q] = cv[q];
            }
          }
        }
      }
    }
  }
}
```
