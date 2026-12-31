# 4-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: 2-Block Constant-Collapse (`23,330`-Gate Zero-Copy `OptDAG` MDFA/PFA) + `K = 32` `U = 2` Temporal Batching + R0-Collapsed Epoch-Looped Retrace + Real-ELF `<= 1 MiB` (`127.759374908607`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `blake3-r4-prefix-v1` (unkeyed BLAKE3 prefix `4` rounds, standard IV, full chunk tree and flags, complete 256-bit root digest via `verifier/blake3.py:blake3`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical denominator `D_4 = 27,492` gates/hash, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.759374908607`** (`TOT = 7917907247581065952617470391955462685209349` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = blake3-r4-nominal-v2` (schema-required organizer reference identifier; the organizer reference is `nominal-reference-only`, and this document evaluates the standalone resource bounds of the submitted construction without asserting leaderboard improvement over external incumbents).
- **2-Block Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 128-byte (2-block, single-chunk) message `M(x) = B_0 || B_1(x)`:
  - Block 0 (`64` B, `CHUNK_START = 1`): `B_0 = [0x37DBB227, 0x00000000, 0, ..., 0]` (`16` little-endian 32-bit words, `ctr64 = 937144871`), producing constant chaining value `CV_1 = _compress(IV, B_0, 0, 64, 1, 4)[:8] = [0x5628D350, 0xB226948E, 0x26968A74, 0x8619F73C, 0xE354B4D2, 0x67679DCD, 0x53E0B8A3, 0x2E14B722]`.
  - Block 1 (`64` B, `CHUNK_END | ROOT = 10`): `B_1(x) = M_FIXED[0..7] || x[0..7]` with `M_FIXED = [0x40000001, 0x40000001, 0xC0000000, 0x40000000, 0xC0000001, 0x40000001, 0xC0000000, 0xC0000001]`.
  - Because `x` occupies bytes `96..127` verbatim, `M(x) = M(x') <=> x = x'` unconditionally, and complete BLAKE3-4 digest equals `blake3(M(x), rounds=4) = _compress(CV_1, B_1(x), 0, 64, 10, 4)[:8]`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39004999 > 0.39` (`+0.000049` explicit probability slack above `0.39`), transferred to fixed `f` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Non-Circular Preprocessing & Domain Advice:** `nonuniform_advice_log2_bytes = 4` (`8` B `ctr64` + `2..3` B packed `M_FIXED` `<= 16` B; derived domain constants `CV_1`, `K_V0`, and `R0` diagonal adders are algebraic consequences exhibited directly in `Appendix A`), `preprocessing_log2 = 68.428585491165` (exact deterministic Appendix B preprocessor `preproc_b0_r4.c` fully charged in `gate-ledger.json` as Phase 0).

## 2. 2-Block Constant-Collapse & Zero-Copy `OptDAG` MDFA/PFA Step Circuit

1. **Round-0 Column Elimination (`0` gates):** Because `CV_1`, `IV[0..3]`, `(0, 0, 64, 10)`, and `M_FIXED[0..7]` are compile-time constants, all four column quarter-rounds `R0.G0..G3` evaluate offline to exact constant words `v0[0..15]`.
2. **Round-0 Diagonal Constant-Add Collapse (`338` gates vs `468` single-block baseline):** In `R0.G4..G7`, `a += b + m_x` reduces to `const_add(m_x, v0[a] + v0[b])` and `c += d` reduces to `const_add(d_1, v0[c])`, while XOR with constants `v0[d], v0[b]` costs `0` gates (free wire negation). Adding a 32-bit constant `C` costs `0` gates if `C in {0, 0x80000000}` and `61 - 2 * ctz(C)` gates otherwise.

| Diagonal | `C_a = v0[a]+v0[b]` | `c_cost(C_a)` | `C_c = v0[c]` | `c_cost(C_c)` | Sum |
| --- | --- | ---: | --- | ---: | ---: |
| R0.G4 | `0x1F9A6000` | `35` | `0x65537028` | `55` | `90` |
| R0.G5 | `0x19DAC000` | `33` | `0x965AEC65` | `61` | `94` |
| R0.G6 | `0xA0000000` | `3` | `0xB2125DCA` | `59` | `62` |
| R0.G7 | `0xC0D97000` | `37` | `0x0008B518` | `55` | `92` |
| **Total `R0` Const-Adds** | | | | | **`338`** |

3. **Zero-Copy Compile-Time-Rotated `B3_STEP_K32()` (`32`-Lane Bitsliced, Exact `clang -E` Verified):**
   - Operates directly on fixed global `static uint32_t g_s[256]` (zero pointer arguments, zero variable indices, zero `m[8][32]` input copy, zero `_t[32]` rotation copy): every quarter-round XOR updates `v[d]` in place and advances the compile-time rotation offset `rot[d] = (rot[d] + R) mod 32`, resolving every array index `((k)+(r))%32` to a compile-time constant literal. This shrinks `x86_64 gcc -Os` `.text` by `> 20` KiB, expanding `R_MAX` to `66,176` within real compiled `<= 1 MiB` RAM across all four pinned toolchain targets.
   - `ADD2_154R` (`154` g = `123 XOR + 31 AND`), `ADD3_153R` (`153` g via 4-gate Stockmeyer `PFA30`), `ADD3_276R` (`276` g fixed target-independent Demenkov-2010 `MDFA` token-pair carry chain).
   - **Exact Step-Circuit Gate Total (`B3_STEP_K32`):**
     `G_step(4) = (4 - 1) * 6,920 + 0 (M154) + 2,232 + 338 = 23,330` gates (`4,172 AND + 113 OR + 19,045 XOR` per 32-lane vector eval), explicitly confirmed by `OptDAG` active-gate construction and tested on `1,024/1,024` OptDAG bit-exact parity (`32` batches of `32` lanes inside self-contained `experiments/verify_b3_r4_k32.py`).

## 3. `K = 32` Bitslicing, `U = 2` Temporal Batching, Zero-Gate `oh` Counter & Hard Caps

- **Temporal Batching (`U = 2` Steps per `if (slow != 0)` on `K = 32` Lanes):** Calling `B3_STEP_K32()` `U = 2` consecutive times per inner-loop branch (`64` evaluations per `conditional-branch256`). SAVE_SNAP(g_snap_u) performs fixed-address reads from g_s[13..166] and unconditional writes to fixed global destinations g_snap_u[0..153] (`0`-gate wiring under `ADDRESSED_MEMORY.md`).
- **Zero-Gate 64-Batch Shift Counter (`uint64_t oh`):** `ep_flag = (uint32_t)(oh >> 63); oh <<= 1;` fires once every `64` batches (`128` steps) using only compile-time constant shifts (`0` gates), merging into `slow = h_any | ep_flag`. Inner-batch control overhead drops to **`37.92` gates/eval** (down from `68.63` gates/eval at `K = 32, U = 1`). Every `64` batches, `sub_ep` increments up to `SUB_EP_MAX = 8388608` (`1,073,741,824 = 2^30` steps = `1` epoch).
- **Bit-Exact Per-Lane Catch-Up on Real DP Hits:** Inside `if (h_any != 0)` (`restarted = 0` initially, so entering `if (h_any != 0)` unconditionally executes at least one Stage-2 body and increments `s2_cnt`, hard-bounding slow-path entries by `<= S2_CAP`), each slot `u = 1 .. 2` masks `hu_u = h_u & (~restarted)`. On a real DP hit on lane `l` at step `u`, that lane records its DP, sets `restarted |= (lbit)`, restarts at `next_tid`, and advances `U - u` catch-up steps via scalar `f_w32` (checking `is_dp_w32` at each catch-up step and recording/restarting on any intermediate DP) before writing the synchronized step-`U` state into `g_s`. Thus every lane's state at batch boundaries is bit-for-bit identical to step-by-step `U = 1` execution by construction.
- **Distinguished Point Predicate `DP(y)` & Stage-1/Stage-2 Filter:**
  `DP(y) <=> (y[0 .. 111] == 0) AND (y[112 .. 118] < 127)`,
  exact rational density `theta = (127 / 128) * 2^-112` (`L = 1 / theta = 5.233181e+33`). Stage-1 tests `d_1 = 13` zero bits; Stage-2 enforces hard cap `S2_CAP = 42569198782595639449526167575755490` (`>= 1.03 * E * 2^-13`) inside every `if (hu_u != 0)` slot, evaluating `< 127` in `6` branch-free `32`-lane gates.
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` with `tag47 = y[120..166]` strictly bit-disjoint from the `119`-bit DP predicate (`120 > 118`). `g_dp[66176]` (`529,408` B packed `uint64_t` inside the `1,048,576`-B machine RAM, priced via published C/Wasm `load_unsigned`/`store` lowering at `address_bits = 15`, `2^15 = 32,768` aligned 256-bit words = `1 MiB`) enforces hard caps `dp_cnt < R_MAX` and `next_tid < MAX_TIDS = 68,224 < 2^17`. Starting points `x_0(t) = S_0 XOR t` are pairwise distinct with probability `1`; trails truncate at `LCAP_EP = 68232915551162691370352640` epochs (`L_min = 73264535200743393552751502123073536`, `L_cap = 73264535200743393552751503196815360`).

## 4. Deterministic In-Place Heapsort & R0-Collapsed Epoch-Looped Width-32 Retrace

- **In-Place Heapsort (`heapsort_u64`):** Non-recursive bottom-up heapify + extract-max on `g_dp[0 .. dp_cnt - 1]` (published C/Wasm `load_unsigned(64, 15)` / `store(64, 15)` over the full `1 MiB` address domain, `<= 110 * R_MAX` loads, `<= 74 * R_MAX` stores) + linear adjacent-tag scan locating the first distinct-`trail_id` tag match `(tid_a, tid_b)`.
- **R0-Collapsed Epoch-Looped Retrace (`retrace_pair`):** Uses `g_ckpt[512][8]` (`16,384` B packed `uint32_t`, published C/Wasm `store(32, 15)` over full `1 MiB` address domain) with epoch-aligned stride `DELTA_EP = ceil(LCAP_EP / 256) = 266534826371729263165440`, `DELTA = DELTA_EP * 2^30 = 286189590627903881065435559362560`, and compile-time R0-collapsed scalar `f_w32` (loads precomputed `K_V0[0..15]`, skipping `R0.G0..G3` to save `24 add[32]` and `16 xor[32]` per step -> exact `168 add[32] + 120 xor[32]` per call).
  - **Pass 1 (`walk_record_ckpts` x 2):** Walks Trail A and Trail B inside a `2^30`-step (`1,073,741,824`-step) inner epoch loop (moving all 128-bit `u128_inc`/`u128_ge` epoch and checkpoint counters outside the inner loop to once per `2^30` steps), executing `<= 2 * L_cap` calls to `f_w32` and saving `<= 256` checkpoints per trail at `DELTA_EP`-epoch boundaries.
  - **Pass 2 (`advance_from_ckpt` x 10 + lockstep):** Coarse alignment + 8-step binary search + bracket start invoke `advance_from_ckpt` `10` times (each clamping `r <= DELTA` -> `<= 10 * DELTA` calls to `f_w32`), followed by `<= 2 * DELTA` lockstep iterations (`<= 4 * DELTA` calls to `f_w32`) and `3`-call `verify_2blk_collision`.
  - **Unconditional Phase-4 Totals:** `<= 2 * L_cap + 14 * DELTA = 150535724670277441440419104224706560` calls to R0-collapsed `f_w32` + `3` target compressions in `verify_2blk_collision`.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Zero Adaptive-Independence Gap, Tight `F_delay`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, and let `E = 32 * N_STEPS = 338569782938857745990794528913193172992` (`N_STEPS = 10580305716839304562212329028537286656`, `N_EPOCHS = 9853677560425647126708486144`, `R_mean = E * theta <= 64696.7452`). Order all `E` evaluations chronologically as `t = 32 * (v - 1) + l in {1 .. E}` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1}`, and pre-fixed starting set `S = {S_0 XOR tid : 0 <= tid < MAX_TIDS}` (`|S| = 68224`). Let `tau` be the first scalar index `t in {1 .. E}` where `y_t in {y_1, ..., y_{t-1}} U S`.

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `{0,1}`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` pointwise on every sample path. Backward induction on `t = n, ..., 1` yields `E[exp(lambda * sum I_t)] <= (1 - p + p * e^lambda)^n` for all `lambda > 0`, so `sum I_t` obeys the exact multiplicative Chernoff upper tail of `Bin(n, p)` without requiring independence across adaptive steps.

We decompose all ideal-model failure events unconditionally (each term rounded outward):

1. **Ideal Birthday Collision (`tau <= E`):** Until `tau`, all queried inputs are pairwise distinct with independent uniform outputs in `{0,1}^256`, so `Pr[tau <= E] >= 1 - exp(-E * (E - 1) / (2 * 2^256)) >= 0.39041679` (excluding `F_robin` seed-hits `Pr[F_robin] <= E * MAX_TIDS / 2^256 <= 1.99484e-34`).
2. **Adaptive Merge & Seed-Hit Count (`E_m32`):** With `U_{t-1} = V_{t-1} U S U O_{t-1}` (`|U_{t-1}| <= 2*E + MAX_TIDS`), `M_t = 1[x_t not in V_{t-1} AND F(x_t) in U_{t-1}]` satisfies `Pr[M_t = 1 | F_{t-1}] <= (2*E + MAX_TIDS) / 2^256` surely. By the Supermartingale Lemma (`mu_M = E * (2 * E + MAX_TIDS) / 2^256 <= 1.979920`, `u_m = 32 / mu_M`), `Pr[E_m32] = Pr[M >= 32] <= exp(-mu_M * (u_m * ln(u_m) - (u_m - 1))) <= 2.31994e-26`.
3. **Tight Three-Part Collision Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** On `{tau <= E} \ F_robin`, let `s < tau` be the unique earlier index with `F(x_s) = F(x_tau)` (`x_s != x_tau`), occurring at steps `v_s <= v_tau <= N_STEPS` on trails `tid_s, tid_tau`, and let `d >= 0` be the forward distance from `y_tau` to its first DP. Because `v_s <= v_tau`, if `tid_s != tid_tau` and neither trail is truncated (`F_trunc`), then `v_tau + d <= N_STEPS` automatically implies `v_s + d <= v_tau + d <= N_STEPS`, so BOTH trails reach the identical DP before step `N_STEPS`. Moreover, outside `F_trunc`, `d < L_cap`, so `v_tau + d > N_STEPS` is possible ONLY when `v_tau > N_STEPS - L_cap` (i.e. `tau > E_0 := E - K * L_cap = 336225317812433957397106480810895081472`!). The failure event therefore partitions exhaustively into:
   - **Same-Trail Rho-Cycle (`F_same_trail`, `tid_s == tid_tau`):** Let `B_{t-1}` (`F_{t-1}`-measurable) be the number of prior states on evaluation `t`'s own active trail. For `t <= tau`, every prior step is fresh, so `B_t` resets to `0` with prob `>= theta` and satisfies `E[1[tau >= t] * B_{t-1}] <= (1 - theta)/theta < L` by exact backward recurrence. Summing over `t = 1..E`: `Pr[F_same_trail] <= E * L / 2^256 <= 1.53016e-05`.
   - **Active-Trail Hit in Final `L_cap` Steps (`F_active_late`, `tau > E_0` hitting one of the `K` active trails):** At each evaluation `t in (E_0, E]`, the `K` active trails hold `A_{t-1}` states (`F_{t-1}`-measurable, `E[A_{t-1}] <= K * L`). Summing over the `K * L_cap` final evaluations gives `Pr[F_active_late] <= (K * L_cap) * (K * L) / 2^256 <= 3.39064e-06`.
   - **Completed-Trail Late-Tail Hit (`F_late_tail`, `tau > E_0` hitting an already-completed trail `j <= R_MAX` at forward distance `d > N_STEPS - v_tau`):** Because `{tau > E_0}` is `F_{E_0}`-measurable and `E_0 <= t - 1` for every `t in (E_0, E]`, conditioning on `F_{t-1}` and summing over `r = N_STEPS - v = 0 .. L_cap - 1` across `K` lanes gives `Pr[F_late_tail] <= (K / 2^256) * E[1[tau > E_0] * sum_{j=1}^{R_MAX} L_j * (L_j - 1) / 2]`. Conditioned on `{tau > E_0}`, `(y_1, ..., y_{E_0})` is a uniform ordered `E_0`-tuple of distinct elements of `{0,1}^256` avoiding the `|S| = MAX_TIDS` starting set (sampling without replacement): at every step `i <= E_0`, at least `D - R_MAX - MAX_TIDS` of the remaining `<= 2^256` elements are DPs (`D = theta * 2^256 >= 2^144`), so per-step DP probability is `>= theta_min := theta * (1 - (R_MAX + MAX_TIDS) / D) >= theta * (1 - 2^-126)`, and at every fresh step `t > E_0` before `tau`, `F(x_t)` is unconditioned uniform (`theta >= theta_min`). Hence every trail length `L_j` is stochastically dominated by `Geom(theta_min)`, yielding `E[L_j(L_j - 1)/2 | tau > E_0] <= (1 - theta_min) / theta_min^2 < L^2 * (1 + 2^-125)`. Multiplying by `Pr[tau > E_0] <= exp(-E_0 * (E_0 - 1) / (2 * 2^256)) = 0.61376174` gives `Pr[F_late_tail] <= 3.07400e-04`.
4. **Epoch-Granularity Truncation (`F_trunc`, `E_cut32`):** Every trail runs `>= L_min = 73264535200743393552751502123073536` (`>= 14.0000 * L`) steps before truncation, giving `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) <= 2.49459e-05` and `Pr[E_cut32] <= exp(-mu_cut * (u_c * ln(u_c) - (u_c - 1))) <= 6.76159e-75` (`mu_cut = MAX_TIDS * exp(-L_min / L) <= 0.0568`, `u_c = 32 / mu_cut`).
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** Outside `E_m32 U E_cut32`, `N_DP <= N_DP^fresh + 31` (`<= R_MAX - 62` whenever `N_DP^fresh <= R_MAX - 93`, and `u_ovf = (R_MAX - 62) / R_mean` strictly bounds `Pr[N_DP^fresh >= R_MAX - 31]` since `R_MAX - 62 < R_MAX - 31`) and total restarts `<= N_DP^fresh + 62 < MAX_TIDS`. By the Supermartingale Lemma, `N_DP^fresh <=_st Bin(E, theta)` (`R_mean <= 64696.7452` vs `R_MAX - 62 = 66114`), yielding `Pr[F_ovf \ (E_m32 U E_cut32)] <= exp(-R_mean * (u_ovf * ln(u_ovf) - (u_ovf - 1))) <= 2.02779e-07`.
6. **Stage-2 Cap Overflow (`F_s2`, Adaptive-Safe):** Because `s2_cnt <= sum_{all E evals} 1[S1(y)]` deterministically (each `if (hu_u != 0)` increment corresponds to `>= 1` lane hitting `S1`), decomposing `s2_cnt = S2_fresh + S2_repeat` via the Supermartingale Lemma gives `Pr[S2_fresh > 1.01 * mu_s2] <= exp(-mu_s2 * (1.01 * ln(1.01) - 0.01)) <= 1.0e-99` (`mu_s2 = E * 2^-13`) and `S2_repeat <= 62 * L_cap * 2^-13 = 0.01342 * E * 2^-13 < 0.019 * E * 2^-13`, so `s2_cnt <= 1.03 * E * 2^-13 <= S2_CAP` except with probability `<= 1.0e-99`.
7. **False 47-Bit Tag Collision (`F_tag`):** `tag47 = y[120..166]` is bit-disjoint from `DP(y)`, so `Pr[F_tag] <= C(R_MAX, 2) / 2^47 <= 1.55581e-05`.
8. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39041679 - (1.53016e-05 + 3.39064e-06 + 3.07400e-04 + 2.49459e-05 + 2.02779e-07 + 1.55581e-05 + 1.99484e-34 + 2.31994e-26 + 6.76159e-75 + 1.0e-99) >= 0.39004999 > 0.39`.

### 5.2 Cryptanalytic & Empirical Justification and Sensitivity Analysis for `H1-random-function-model`

- **Exact Exploratory Heuristic Statement (`H1-random-function-model`):** Standard exploratory random-function model for generic distinguished-point collision finding on `4`-round BLAKE3 (`r >= 4`): under a fresh uniform random 256-bit base seed `S_0`, `f(x) = blake3(B_0 || M_FIXED || x, rounds=4)` behaves indistinguishably from an independent uniform random function `F: {0,1}^256 -> {0,1}^256` with respect to DP walk statistics and the binary collision-success indicator `Y_f in {0,1}`, transferring the proved Section 5.1 ideal lower bound **`Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39004999`** (`+0.000049` explicit probability slack above `0.39`) to **`Pr_{S_0}[Y_f = 1] >= 0.39`**.
- **Cryptanalytic Basis (`r = 4` Prefix Rounds):** Block 0 compresses `[B0_CTR_LO, B0_CTR_HI, 0..0]` through `4` full rounds (`CHUNK_START = 1`) into a diffused 256-bit `CV_1`. Block 1 (`CHUNK_END | ROOT = 10`) injects all 256 bits of `x` into `m[8..15]` in Round 0 diagonals (`G4..G7`), followed by `3` full ARX rounds (`>= 3`) plus the Davies-Meyer feedforward `v[0..7] ^ v[8..15]`. No structural collision, rotational distinguisher, integral distinguisher, or output bias is known for unkeyed `r >= 4`-round BLAKE3 compression outputs.
- **Direct Multi-Width Empirical Comparison of `Y_f` vs `Y_F` (`n = 12..28` Bits) & Full 256-Bit Diagnostics:**
  Across `14,848` un-amplified single-shot fixed-budget birthday DP walks (`E_n = 2^(n/2)`, `p ~ 0.393`) comparing real 2-block `4`-round BLAKE3 `f` against exact finite-domain birthday theory `P_exact(E_n, 2^n)` and an independent RFC 8439 ChaCha20-CTR CSPRNG control:

| Domain Width `n` | Fixed Budget `E_n` | Trials `N` | Real BLAKE3-4 `Y_f` (`p_hat`) | Exact Birthday `P_theory` | ChaCha20-CTR `Y_F` (`p_cc`) | `z` vs Theory | `z` vs ChaCha20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12` (`2^12`) | `64` | `4,096` | `1567/4096` (`0.3826`) | `0.3903` | `0.3916` | `-1.01` | `-0.84` |
| `16` (`2^16`) | `256` | `4,096` | `1583/4096` (`0.3865`) | `0.3927` | `0.3931` | `-0.81` | `-0.61` |
| `20` (`2^20`) | `1,024` | `4,096` | `1647/4096` (`0.4021`) | `0.3933` | `0.3843` | `+1.16` | `+1.65` |
| `24` (`2^24`) | `4,096` | `2,048` | `770/2048` (`0.3760`) | `0.3934` | `0.3877` | `-1.62` | `-0.77` |
| `28` (`2^28`) | `16,384` | `512` | `196/512` (`0.3828`) | `0.3935` | `0.4082` | `-0.49` | `-0.83` |

  On `100,000` full 256-bit evaluations (`10,000` single-bit-flip SAC trials): mean Hamming weight = **`128.0051`** (`z = +0.201`), 12-bit prefilter hits = **`28`** (expected `24.41`, `z = +0.726`), `tag47` max bit bias = **`0.00502`**, SAC mean flip rate = **`0.500413`** (max bit dev `0.01830`), and 2-step chain `f(f(x))` Hamming distance = **`128.0788`** (`z = +0.985`). Live organizer script `experiments/verify_b3_r4_k32.py` additionally runs `256` un-amplified `E_cal = 64` 12-bit walks (`P_exact = 0.390277`) and `256/256` distinct 128-byte 2-block DP-retrace collision trials. Scaled tests provide plausibility evidence only and do not prove full 256-bit `2^128`-step random-function behavior, which remains conditional on `H1-random-function-model`.
- **Proved Absorbed Deviation Margin for `H1-random-function-model`:**
  The proved ideal-model slack (`+0.000049` above `0.39`) absorbs hypothetical additive deficits `delta_TV <= 0.00004` at zero additional gate work relative to the `0.39` schema floor. Restoring the ideal-model target `P_ideal_lb` against a hypothetical deficit `delta_TV` requires scaling `E` by `E' / E = sqrt(ln(1 - P_ideal_lb - delta_TV) / ln(1 - P_ideal_lb)) > 1` (larger hypothetical deficits above `0.00004` remain unproved at full 256-bit width).

## 6. Real Compiled Freestanding Memory & Build Verification Matrix

Compiled verbatim Appendix A (`b3_r4_k32_dp.c`, SHA-256 `5cb2d6f3a8852cb775a6d2fcbe8e2afa8da1f2cea10183455d36fec02276eb14`) and Appendix B (`preproc_b0_r4.c`, SHA-256 `e1aba00afed9ccfd6d5eb1ab09418fdcb2bd136601628bd1d2d4c214680ee8ae`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP, zero variable shifts, zero mul/div, sole undefined external symbol `independent_uniform_random256`.

| Toolchain (Pinned Version & Triple) | `.text` (B) | `.data + .bss` (B) | Max Call-Graph Stack (B) | Safety Headroom (B) | **Total Peak RAM (B)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Apple clang 21.0.0 (arm64-apple-darwin25.6.0) -Os` | `345,316` | `548,200` | `4,160` (conservative envelope) | `1,024` | **`898,700`** | `149,876` |
| `Apple clang 21.0.0 (x86_64-unknown-linux-gnu) -Os -mno-sse -mno-sse2` | `423,054` | `548,144` | `4,160` (conservative envelope) | `1,024` | **`976,382`** | `72,194` |
| `Ubuntu clang 21.1.8 (6ubuntu1, x86_64-pc-linux-gnu) -Os -mno-sse -mno-sse2` | `422,982` | `548,144` | `4,160` (conservative envelope) | `1,024` | **`976,310`** | `72,266` |
| `Ubuntu gcc 15.2.0 (15.2.0-16ubuntu1, x86_64-linux-gnu) -Os -mno-sse -mno-sse2` | `470,598` | `548,160` | `4,160` (`-fstack-usage` exact) | `1,024` | **`1,023,942`** | `24,634` |

Per-function `gcc -fstack-usage` frames (non-recursive call graph, peak path `4,160` B; Appendix B `preproc_b0_r4.c` compiles to `2,142` B `<= 32 KiB`):

| Function | Frame Size | Kind |
| --- | ---: | --- |
| `advance_from_ckpt` | `128` B | `static` |
| `b3_compress_w32` | `56` B | `static` |
| `b3_r4_find_collision` | `3680` B | `dynamic,bounded` |
| `finish_dp_restart` | `184` B | `static` |
| `retrace_pair` | `352` B | `static` |
| `sift_down_u64.constprop` | `8` B | `static` |
| `verify_2blk_collision` | `392` B | `static` |
| `walk_record_ckpts.constprop` | `56` B | `static` |
| `write_lane` | `24` B | `static` |

Verbatim build logs (`arm64` `size`/`nm -u` and `x86_64` `clang`/`gcc -fstack-usage` on extracted Appendix A & B):

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
345316	548200	0	0	893516	da24c
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 422982	      0	 548144	 971126	  ed176	b3_r4_v21_cl.o
CLANG_NM
                 U independent_uniform_random256
GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 470598	      0	 548160	1018758	  f8b86	b3_r4_v21_gc.o
GCC_NM
                 U independent_uniform_random256
GCC_SU
b3_r4_k32_dp.c:489:13:b3_compress_w32	56	static
b3_r4_k32_dp.c:551:13:write_lane	24	static
b3_r4_k32_dp.c:641:13:advance_from_ckpt	128	static
b3_r4_k32_dp.c:739:12:verify_2blk_collision	392	static
b3_r4_k32_dp.c:752:12:finish_dp_restart	184	static
b3_r4_k32_dp.c:603:12:walk_record_ckpts.constprop	56	static
b3_r4_k32_dp.c:674:12:retrace_pair	352	static
b3_r4_k32_dp.c:564:20:sift_down_u64.constprop	8	static
b3_r4_k32_dp.c:779:5:b3_r4_find_collision	3680	dynamic,bounded
PRE_SIZE
   text	   data	    bss	    dec	    hex	filename
   2062	      0	     80	   2142	    85e	preproc_b0_r4_v21_cl.o
```

## 7. Complete Gate-Ledger Anchor Table

Every category in `gate-ledger.json` cites the exact anchor line below. Every variable-index or packed C array/struct/ROM/output dereference in BOTH Appendix A and Appendix B is explicitly lowered and charged in **two separate, complementary ledger layers** (never assuming an addressed-memory primitive alone pays surrounding address or subword control):
1. **Aligned 256-Bit Word Access Layer (`addressed_memory_caps`, `address_bits = 15`, full `1,048,576`-byte / `2^15`-word domain):** Every read is charged via `load_unsigned(w, 15)` (`50,344,122` g) and every write or read-modify-write via `store(w, 15)` (`100,821,131` g >= `load_unsigned`, with `store(64,15) == store(32,15)`), bounding all aligned 256-bit word accesses across the entire `1 MiB` RAM (`0` raw `read`/`write` rows).
2. **Explicit Surrounding Address-Formation, Alignment, Lane-Selection & Subword Mask/Merge Circuit Layer (`ANCHOR:MEM_CTRL`, `neutral_caps: K = 6,375`, billed separately in `p0_pre_mem_ctrl`, `p1_mem_ctrl`, `p2a_out_mem_ctrl`, `p2c_mem_ctrl`, `p3_mem_ctrl`, `p4_mem_ctrl` at `24` listed non-memory old word-RAM primitives per addressed access):** For any `w`-bit (`w in {32, 64}`) element at base byte address `B`, index `idx`, and byte stride `S` (including `g_dp[idx]` with `B=0x00000, S=8` across heapsort/scan/append, `g_ckpt[slot][w]` with `B=0xBB800`, and 2D structs `PreCol opts[4][16]` with `S = 20 = 16 + 4`, row stride `320 = 256 + 64`):
   - *Byte-address formation:* `byte_addr = B + scaled_idx + field_off` uses fixed constant shifts (`0` g) plus `<= 4` `add-mod-2^256` (`1,274 <= K`).
   - *Aligned word index & in-word lane offset:* `word_idx = byte_addr >> 5` (fixed shift `0` g, strictly `< 2^15`), `word_idx_hi = word_idx + 1` (`1 add-mod-2^256`), `lane_bytes = byte_addr & 31` (`1 and256`), `lane_bits = lane_bytes << 3` (fixed shift `0` g), `inv_bits = 256 - lane_bits` (`1 subtract-mod-2^256`) -> `3` ops (`<= K`).
   - *Load lane-selection & cross-boundary merge:* `lo = w0 >> lane_bits`, `hi = w1 << inv_bits`, `val = (lo | hi) & elem_mask` -> `2` `variable-logical-shift256` (`6,137 <= K`) + `1 or256` + `1 and256` = `4` ops.
   - *Store subword mask generation & two-word read-modify-write merge:* `m_lo = elem_mask << lane_bits`, `m_hi = elem_mask >> inv_bits`, `v_lo = val << lane_bits`, `v_hi = val >> inv_bits`, `nm_lo = m_lo ^ ~0`, `nm_hi = m_hi ^ ~0`, `w0' = (w0 & nm_lo) | (v_lo & m_lo)`, `w1' = (w1 & nm_hi) | (v_hi & m_hi)`, plus cross-word boundary check (`1 unsigned-order256` + `1 conditional-branch256`) -> `4 variable-logical-shift256 + 2 xor256 + 4 and256 + 2 or256 + 1 unsigned-order256 + 1 conditional-branch256 = 14` ops (`<= K`). (Furthermore, every `uint32_t`/`PreCol` field is 4-byte aligned and every `uint64_t` is 8-byte aligned, so no access in Appendix A or B crosses a 32-byte/256-bit word boundary.)
   - Total worst-case surrounding non-memory old word-RAM primitives per addressed access: `4 + 3 + 14 = 21 <= 24`, charged at `24 * K` per access in every phase's dedicated `*_mem_ctrl` category.

All fixed-address reads and unconditional assignments to fixed global destinations (`B3_STEP_K32` on `g_s[0..255]`, and `SAVE_SNAP` to `g_snap1..1` when `U > 1`) use zero-gate wiring per `ADDRESSED_MEMORY.md`, and all runtime conditional branches are charged via `conditional-branch256 = 1532`:

### 7.1 Concrete Disjoint Word/Lane Map in `W[0 .. 32767]` (`ANCHOR:MEM_MAP`)

Separate from the three-toolchain ELF verification in Section 6, every static global, constant ROM, struct, and bounded call-tree stack local across BOTH Phase 0 (`Appendix B`) and Phases 1-4 (`Appendix A`) occupies a **pairwise-disjoint aligned 256-bit word interval** in `W[0 .. 25799] subseteq W[0 .. 32767]` (`address_bits = 15`, `2^15 = 32,768` words = `1,048,576` B, byte offset `byte_addr = 32 * w + 8 * lane64` or `32 * w + 4 * lane32`), with **zero truncation or wrapping bitmasks**:

| C Object (Phase / Section) | Elements & Type | Base Word `W_base` | Byte Base | Disjoint Word Range | Exact `(w, lane)` Mapping |
| --- | --- | ---: | --- | --- | --- |
| `g_dp[R_MAX]` (`AppA`, `P2C`/`P3`) | `66,176` `u64` (`<= 96,000`) | `0` | `0x00000` | **`W[0 .. 16543]`** (`subseteq W[0..23999]`) | `w = 0 + (idx >> 2)`, `lane64 = idx & 3` |
| `g_ckpt[512][8]` (`AppA`, `P4`) | `4,096` `u32` (`512 x 8`) | `24000` | `0xBB800` | **`W[24000 .. 24511]`** | `w = 24000 + sl`, `lane32 = k` (`0..7`) |
| `g_s[256]` (`AppA`, `P1`/`P2A`/`P2C`) | `256` `32`-bit | `24512` | `0xBF800` | **`W[24512 .. 24543]`** (`subseteq W[24512..24575]`) | `w = 24512 + (idx >> 3)`, `lane = idx & 7` |
| `g_snap1..1[154]` (`AppA`) | `1 x 154` `32`-bit | `24576` | `0xC0000` | **`W[24576 .. 24639]`** (`subseteq W[24576..25087]`) | `w = 24576 + (u-1)*64 + (idx >> 3)` |
| `g_lane_tid[32]` (`AppA`, `P1`/`P2C`) | `32` `u32` | `25088` | `0xC4000` | **`W[25088 .. 25091]`** (`subseteq W[25088..25095]`) | `w = 25088 + (lane >> 3)`, `lane32 = lane & 7` |
| `g_lane_ep_lo[32]` (`AppA`, `P1`/`P2A`/`P2C`) | `32` `u64` | `25096` | `0xC4100` | **`W[25096 .. 25103]`** (`subseteq W[25096..25111]`) | `w = 25096 + (lane >> 2)`, `lane64 = lane & 3` |
| `g_lane_ep_hi[32]` (`AppA`, `P1`/`P2A`/`P2C`) | `32` `u64` | `25112` | `0xC4300` | **`W[25112 .. 25119]`** (`subseteq W[25112..25127]`) | `w = 25112 + (lane >> 2)`, `lane64 = lane & 3` |
| `g_col_xa[8]`, `g_col_xb[8]` (`AppA`, `P4`) | `8 + 8` `u32` | `25128` | `0xC4500` | **`W[25128]`, `W[25129]`** | `w = 25128` / `25129`, `lane32 in 0..7` |
| `K_IV[8]`, `K_MF[8]`, `K_V0[16]` (`AppA` ROM) | `32` `u32` | `25130` | `0xC4540` | **`W[25130 .. 25133]`** | Constant `0..7` / `0..15` |
| `AppA` stack/locals (`seed64[4]`, `s0[8]`, `x0/xnew/xtmp[8]`, `_fm[16]`, `x[8]`, `cur/nxt[8]`, `step_lo/hi[8]`, `dpa/dpb/xa/xb/na/nb[8]`, `b0/ma/mb[16]`, `cv1/ha/hb[8]`, `v[16]`, spills `<= 4,160` B) | `<= 4,160` B (`9,600` B cap) | `25200` | `0xC4E00` | **`W[25200 .. 25499]`** | `w = 25200 + (frame_off >> 5)`, `frame_off < 9,600` |
| `P_IV[8]`, `P_M[4]`, `P_CTR0/1_POS[4]` (`AppB` ROM) | `20` `u32` | `25600` | `0xC8000` | **`W[25600 .. 25603]`** | `0..7`, `0..3`, `rd < 4` -> `w in 25600..25603` |
| `v[16]`, `m[16]`, `cv[8]` (`AppB` stack) | `40` `u32` | `25604` | `0xC8080` | **`W[25604 .. 25608]`** | Constant `0..15` and `m[P_CTR*_POS[rd]]` (`0..15`) |
| `PreCol opts[4][16]` (`AppB` `S = 20` B) | `64 x 5` `u32` (`1,280` B) | `25609` | `0xC8120` | **`W[25609 .. 25648]`** | `off = (col*16+idx)*20 + f*4 < 1,280`, `w = 25609 + (off >> 5)` |
| `min_c[4]` & `g_pre_out_*` (`AppB`) | `4 + 19` `u32` | `25649` | `0xC8620` | **`W[25649 .. 25652]`** | `col in 0..3`, `g_pre_out_m/cv1[0..7]` |
| `AppB` remaining frame/register spills (`< 2` KiB) | `<= 4,704` B cap | `25653` | `0xC86A0` | **`W[25653 .. 25799]`** | `w = 25653 + (off >> 5)`, `off < 4,704` |

*(Words `W[25800 .. 32767]` = `222,976` B remain completely unused. Every phase accesses strictly disjoint intervals inside `W[0 .. 25799] subseteq W[0 .. 32767]`.)*

### 7.2 Unconditional C Index-Range & Stack-Domain Proofs (`ANCHOR:MEM_BOUNDS`)

1. **`g_dp[idx]` (`idx < R_MAX = 66176`, `w in [0 .. 16543] subseteq [0 .. 23999]`):** `finish_dp_restart` stores ONLY under `if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;`, maintaining `0 <= dp_cnt < R_MAX`. `heapsort_u64`/`sift_down_u64` executes under `if (n >= 2u)` with `n = dp_cnt <= R_MAX`: bottom-up heapify preserves `0 <= start <= (n-2)>>1 < n`, loop guard `child = (root<<1)+1u < end <= n` keeps `root, child < n`, optional `rchild = child+1u < end` keeps `rchild < n`, extract-max iterates `end = n-1u` down to `1u`, and adjacent scan checks `i + 1u < dp_cnt`. Zero out-of-range indices are reachable.
2. **`g_s[0..255]` & `g_snap*` (`W[24512..25087]`):** Zero-copy `B3_STEP_K32` and `SAVE_SNAP` emit solely compile-time constant indices `< 256` (`< 154`). `write_lane` loops `w in 0..7` and `b in 0..31` -> `(w << 5) + b in [0 .. 255]`; Stage-2 tag extraction loops `tb = 166 down to 120` (on `g_s`) and `tb = 153 down to 107` (on `g_snap`) strictly `in [107 .. 166] subset [0 .. 255]` (never underflowing `uint32_t`).
3. **`g_lane_tid/ep_lo/ep_hi[32]` (`W[25088..25127]`):** Every index is a loop counter `0 <= lane < 32` in Phase 1 initialization, `ep_flag` epoch boundary loop, or Stage-2 `0 <= lane < 32` loop passed into `finish_dp_restart`.
4. **`g_ckpt[512][8]` (`W[24000..24511]`):** `base_slot in {0u, 256u}`. `walk_record_ckpts` writes ONLY under `if (ck_idx < 256u) { g_ckpt[base_slot + ck_idx][0..7] = ...; ck_idx++; }` (`0 <= sl <= 511`). `advance_from_ckpt` reads `g_ckpt[base_slot + q_idx]` where Pass 2 ORs `c_idx` over `bit in {128,64,32,16,8,4,2,1}` (`0 <= c_idx <= 255`) and binary search maintains `0 <= lo_c <= mid <= hi_c <= 255`. Thus `0 <= sl <= 511 => 24000 <= w <= 24511`.
5. **Stack Locals & Outputs (`W[25128..25499]`):** `step_lo[b]`/`step_hi[b]` run strictly under `0 <= b < 8`; `g_col_xa/xb`, `x`, `s0`, `cur`, `nxt`, `dpa/dpb`, `xa/xb/na/nb`, `b0/cv1/ma/mb/ha/hb`, `v` use only constant indices `< length`. The entire `AppA` call graph is statically acyclic (`max_stack = 4,160` B via `gcc -fstack-usage` < `9,600` B reserved in `W[25200..25499]`).
6. **Appendix B (`W[25600..25799]`):** `rd in 0..3` constrains `P_CTR0_POS[rd], P_CTR1_POS[rd] in 0..15`; `col in 0..3`; `i0, i1 in 0..3`; `idx` increments `0..15` inside the `4 x 4` nested column loop (`opts[col][idx]` strictly `0 <= col <= 3, 0 <= idx <= 15`); `k0..k3 in 0..15`; `opts[col][k].i0/i1 in 0..3` bounds `P_M[...]`; `min_c[col]`, `cv`, `v`, and `g_pre_out_*` use strictly in-range indices within a non-recursive `< 2 KiB` frame inside `W[25600..25799]`.

- `ANCHOR:P0_PREPROC`: Appendix B deterministic preprocessor (`preproc_b0_r4.c`) exhaustive `ctr64 = 0 .. 68719476735` (`B_0 = [ctr_lo, ctr_hi, 0..0]`) over `M153 = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, fully charged unconditionally in Phase 0 (`preprocessing_log2 = 68.428585491165`): `p0_pre_ctr64_add`, `p0_pre_ctr64_cmp`, `p0_pre_add32`, `p0_pre_xor32`, `p0_pre_cmp32`, `p0_pre_sel32`, `p0_pre_branch`, all 32-bit C array/struct/ROM/output dereferences (`opts[4][16]`, `min_c[4]`, `P_IV[8]`, `P_M`, `P_CTR0_POS`, `P_CTR1_POS`, `m[16]`, `cv[8]`, `g_pre_out_*`; `< 6 KiB` RAM in `W[25600..25799]`) charged via `p0_pre_mem_w` (`store(32, 15)` over full `1 MiB` aligned 256-bit word domain), AND their explicit surrounding address-formation, alignment, lane-selection, and subword mask/merge circuit charged separately via `p0_pre_mem_ctrl` (`24 * K` per access); `P_G`/`P_ROTR32` are preprocessor-macro expanded inline with compile-time indices, and fixed-amount rotations `P_ROTR32(x, 16/12/8/7)` are 0-gate wire permutations under `collision-gates-v3`.
- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(seed64)` (`0` g), unrolled `seed64 -> s0[0..7]`, zero-init and `32`-lane `write_lane` on `g_s[256]` (`p1_init_mem_gs` `16,640` `store(32, 15)`), `g_lane_tid/ep_lo/ep_hi` (`p1_init_lane_mem` `96` `store(64, 15)`), local `x[w]` loads inside `write_lane` (`p1_init_local_mem` `512` `load_unsigned(32, 15)`), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `17,248` accesses (`p1_mem_ctrl` `413,952` `K`), plus `p1_init_add32`, `p1_init_cmp32`, `p1_init_bit_sel`, `p1_init_ctrl` (explicit `CALL_RET=1,085` for `32` `write_lane` calls, `1` `independent_uniform_random256` call, and `1` `b3_r4_find_collision` entry).
- `ANCHOR:P2A_STEP`: Hot inner-loop straight-line macro-inlined `B3_STEP_K32()` expanded directly inside `b3_r4_find_collision` on fixed global `g_s[256]` (`4172 AND + 113 OR + 19045 XOR = 23330` `32`-lane gates/step across `N_STEPS = 10580305716839304562212329028537286656`, ZERO function call/return instructions, zero pointer args, compile-time literal indices only).
- `ANCHOR:P2A_S1`: Temporal `U = 2` batching across `N_BATCHES = 5290152858419652281106164514268643328` batches: `U * (d_1 - 1) = 24` Stage-1 `d_1 = 13` zero-bit ORs + `(U - 1)` `h_any` reduction ORs + `1` `slow = h_any | ep_flag` OR = `26` `or[32]` (`p2a_s1_or32`), `1` `not_equal[32]` (`p2a_slow_neq32`), and `1` `conditional-branch256` (`p2a_slow_branch`) per batch; `oh >> 63` / `oh <<= 1` are compile-time constant shifts (`0` g), and fixed-address `SAVE_SNAP` wiring (when `U > 1`) is `0` g.
- `ANCHOR:P2A_SUBEP`: 64-batch sub-epoch refill (`N_SUB_EP = 82658638412807066892283820535447552` executions): resets `oh = 1ULL` (`0` g), increments `sub_ep` (`p2a_sub_add32` `add[32]`), evaluates `h_any != 0`, `ep_flag != 0`, `sub_ep == SUB_EP_MAX` (`p2a_sub_eq32` `3` checks at `32`b width cap), and branches (`p2a_sub_branch` `3 conditional-branch256`).
- `ANCHOR:P2A_OUTER`: Outer `2^30`-step epoch boundary (`N_EPOCHS = 9853677560425647126708486144` executions): `g_lane_ep_lo/hi` loaded once per lane into scalar `le_lo/le_hi` (`64` actual reads, conservatively billed at `p2a_out_mem_r64` `160` `load_unsigned(64, 15)` + `p2a_out_mem_w64` `64` `store(64, 15)` over full `1 MiB` domain), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `224` billed accesses/epoch (`p2a_out_mem_ctrl` `5,376` `K`/epoch), `100 add[64]`, `168 ucmp[64]`, `66 and[64]/or[64]`, and `104 conditional-branch256`.
- `ANCHOR:P2B_STAGE2`: Stage-2 full DP filter hard-capped at `S2_CAP = 42569198782595639449526167575755490`: entering `if (h_any != 0)` has `restarted = 0` so at least one `if (hu_u != 0)` executes and increments `s2_cnt`, unconditionally bounding BOTH outer `h_any` entries (`<= S2_CAP + 1`) and total inner Stage-2 body executions (`<= S2_CAP`): `p2b_s2_mask_and32` (`1 and[32]`), `p2b_s2_slot_neq32` (`4 not_equal[32]`), `p2b_s2_slot_branch` (`4 conditional-branch256`), `p2b_s2_or32` (`105 or[32]`), `p2b_s2_and32` (`2 and[32]`), `p2b_s2_neq32` (`1`), `p2b_s2_cap_add64` (`2`), `p2b_s2_cap_cmp64` (`4`), `p2b_s2_cap_bit64` (`2`), and `p2b_s2_body_branch` (`2`).
- `ANCHOR:P2C_APPEND`: Packed `uint64_t` DP record append (`g_dp[R_MAX]`, `p2c_dp_write` `store(64, 15)`), lane restarts (`g_s[256]` `p2c_gs_rw` `store(32, 15)`; `g_snap1..1` tag loads `p2c_snap_read` `load_unsigned(32, 15)`; `g_lane_tid/ep` `p2c_tid_ep_rw` `store(64, 15)`; local `x[w]` `p2c_local_mem` `load_unsigned(32, 15)`), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `R_MAX + 630 * (MAX_TIDS + 1)` accesses (`p2c_mem_ctrl` `24 * K`/access), and bit-exact `<= U - 1` scalar `f_w32` per-lane catch-up steps (`<= 1 * (MAX_TIDS + 1)` macro expansions plus `finish_dp_restart` and `write_lane` `CALL_RET=1,085` x `2` per event explicitly charged in `p2c_add32`, `p2c_cmp32`, `p2c_bit_sel`, `p2c_ctrl_branch`), all hard-capped at `MAX_TIDS = 68224` (billed at `MAX_TIDS + 1` for final cap-exit check).
- `ANCHOR:P3_HEAPSORT`: Non-recursive in-place `heapsort_u64(g_dp, dp_cnt)` (`1` x `CALL_RET=1,085`) + `sift_down_u64` (`<= 2 * R_MAX` x `CALL_RET=1,085`) + linear adjacent-tag scan over full `1 MiB` domain (`p3_heap_read` `<= 110 * R_MAX` `load_unsigned(64, 15)`, `p3_heap_write` `<= 74 * R_MAX` `store(64, 15)`, explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `184 * R_MAX` accesses in `p3_mem_ctrl` at `24 * K`/access, plus `p3_heap_add32`, `p3_heap_bit64`, `p3_heap_cmp64`, `p3_heap_branch`).
- `ANCHOR:P4_RETRACE`: R0-collapsed preprocessor-macro-inlined scalar `F_W32` checkpointed retrace (`<= 2 * L_cap` in `walk_record_ckpts` x 2 + `<= 10 * DELTA` in clamped `advance_from_ckpt` + `<= 4 * DELTA` in lockstep = `150535724670277441440419104224706560` inline macro expansions of `F_W32` with precomputed `K_V0[0..15]`, macro-expanded `G_W32`, `IS_DP_W32`, `U128_INC`, `U128_GE`, `U128_SUB`, and `EQ256` -> ZERO inner function call/return instructions; arithmetic billed via `p4_w32_add32` `168/step` and `p4_w32_xor32` `120/step` plus `8 * 14 * DELTA` lockstep `EQ256` XORs, where compile-time constant rotations `ROTR32(x, 16/12/8/7)` are 0-gate fixed wire permutations under `collision-gates-v3`; `walk_record_ckpts` `2^30`-step inner epoch loop control and inline `IS_DP_W32` billed via `p4_walk_isdp_bit`, `p4_walk_add32`, `p4_walk_cmp32`, `p4_walk_branch`; outer `2 * L_CAP_EP` epochs + Pass-2 `advance_from_ckpt`/binary-search/lockstep 128-bit control AND all `13` helper function calls (`retrace_pair` x1, `walk_record_ckpts` x2, `advance_from_ckpt` x10 at `CALL_RET=1,085 = 14,105`) billed via `p4_ep_add64`, `p4_ep_ucmp64`, `p4_ep_bit64`, `p4_ep_branch`) + `g_ckpt[512][8]` (`p4_ckpt_mem` `4,608` `store(32, 15)`), local `step_lo/hi` (`p4_local_mem64` `1,024` `store(64, 15)`), output globals `g_col_xa/xb` (`p4_out_mem` `32` `store(32, 15)`, `p4_out_sel`), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `5,664` Phase-4 memory accesses (`p4_mem_ctrl` `135,936` `K`), and 3-call `verify_2blk_collision` (`verify_2blk_collision` x1 + `b3_compress_w32` x3 at `CALL_RET=1,085 = 4,340` -> `4,356 conditional-branch256`, `target_compressions = 3`, `p4_verify_eq256`, `p4_verify_ctrl`).

## 8. Non-Circular Preprocessing & Reproducible Verification Experiment

- `experiments/verify_b3_r4_k32.py` (`experiment:b3-r4-k32-mask12`): Self-contained `python-message-pairs-v1` script verifying `B_0 = [B0_CTR_LO, B0_CTR_HI, 0..0] -> CV_1`, exact `23330`-gate `OptDAG` count, `1,024/1,024` `K = 32` bitsliced OptDAG parity vs literal `r`-round 2-block BLAKE3, `64/64` `< 127` comparator parity, `32/32` strict injectivity inverse recovery, `heapsort_u64` load/store bounds, `256` un-amplified `E_cal = 64` 12-bit birthday calibration trials, `256/256` distinct 12-bit masked (`0xff0f`) 2-block DP-retrace collisions, and 256-bit local avalanche/bit-balance diagnostics (while build-time freestanding C99 harnesses additionally cross-checked `1,024` `B3_STEP_K32` and `64` `f_w32` C KATs).

## Appendix A: Verbatim Freestanding ISO C99 Solver (`b3_r4_k32_dp.c`)

```c
/* Clean-room freestanding ISO C99 BLAKE3 r=4 K=32 U=2 bitsliced DP collision solver (v21).
 * 2-block ordinary collision M(x) = B0 || B1(x), B0=[0x37DBB227, 0x00000000, 0..0].
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define B3_ROUNDS    4u
#define BATCH_U      2u
#define B0_CTR_LO    0x37DBB227u
#define B0_CTR_HI    0x00000000u
#define R_MAX        66176u
#define MAX_TIDS     68224u
#define DP_D0        112u
#define DP_CMP_BITS  7u
#define DP_T         127u
#define DP_D1        13u
#define SNAP_LEN     154u
#define SUB_EP_MAX   8388608u
#define N_EPOCHS_LO  0xE635BF0000000000ULL
#define N_EPOCHS_HI  0x000000001FD6C562ULL
#define S2_CAP_LO    0x247AE147AE147AE2ULL
#define S2_CAP_HI    0x000832D2D3B4E10AULL
#define LCAP_EP_LO   0xC3870E1C00000000ULL
#define LCAP_EP_HI   0x00000000003870E1ULL
#define DELTA_EP_LO  0xE1C3870E1C000000ULL
#define DELTA_EP_HI  0x0000000000003870ULL
#define DELTA_LO     0x8700000000000000ULL
#define DELTA_HI     0x00000E1C3870E1C3ULL

static const uint32_t K_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t K_MF[8] = {
  0x40000001u, 0x40000001u, 0xC0000000u, 0x40000000u,
  0xC0000001u, 0x40000001u, 0xC0000000u, 0xC0000001u
};
static const uint32_t K_V0[16] = {
  0x6CDE9FC2u, 0x7776DC9Cu, 0xCF1A0592u, 0x18D6896Cu,
  0xA802E694u, 0xB2BBC03Eu, 0xA263E364u, 0xD0E5FA6Eu,
  0xB2125DCAu, 0x0008B518u, 0x65537028u, 0x965AEC65u,
  0xBFE4FDE6u, 0x12452D05u, 0xE58C423Fu, 0x42B682FDu
};

static uint64_t g_dp[R_MAX];
static uint32_t g_ckpt[512][8];
uint32_t g_col_xa[8];
uint32_t g_col_xb[8];
static uint32_t g_s[256];
static uint32_t g_snap1[SNAP_LEN];
static uint32_t g_lane_tid[32];
static uint64_t g_lane_ep_lo[32];
static uint64_t g_lane_ep_hi[32];

#define IX(k,r) (((k)+(r))%32)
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

#define F1R(A,ra,B,rb,k) FA((A)[IX(k,ra)],(B)[IX(k,rb)],_c,(A)[IX(k,ra)],_c)
#define F4R(A,ra,B,rb,k) F1R(A,ra,B,rb,k); F1R(A,ra,B,rb,(k)+1); F1R(A,ra,B,rb,(k)+2); F1R(A,ra,B,rb,(k)+3)
#define F8R(A,ra,B,rb,k) F4R(A,ra,B,rb,k); F4R(A,ra,B,rb,(k)+4)
#define M1R(A,ra,B,rb,M,k) MID_9G((A)[IX(k,ra)],(B)[IX(k,rb)],(M)[k],_t0,_t1,(A)[IX(k,ra)],_t0,_t1)
#define M4R(A,ra,B,rb,M,k) M1R(A,ra,B,rb,M,k); M1R(A,ra,B,rb,M,(k)+1); M1R(A,ra,B,rb,M,(k)+2); M1R(A,ra,B,rb,M,(k)+3)
#define XR1R(D,rd,A,ra,k) (D)[IX(k,rd)]^=(A)[IX(k,ra)]
#define XR4R(D,rd,A,ra,k) XR1R(D,rd,A,ra,k); XR1R(D,rd,A,ra,(k)+1); XR1R(D,rd,A,ra,(k)+2); XR1R(D,rd,A,ra,(k)+3)
#define XR8R(D,rd,A,ra,k) XR4R(D,rd,A,ra,k); XR4R(D,rd,A,ra,(k)+4)
#define XOR_INP(D,rd,A,ra) do { XR8R(D,rd,A,ra,0); XR8R(D,rd,A,ra,8); XR8R(D,rd,A,ra,16); XR8R(D,rd,A,ra,24); } while(0)
#define XW1R(D,A,ra,B,rb,k) (D)[k]=(A)[IX(k,ra)]^(B)[IX(k,rb)]
#define XW4R(D,A,ra,B,rb,k) XW1R(D,A,ra,B,rb,k); XW1R(D,A,ra,B,rb,(k)+1); XW1R(D,A,ra,B,rb,(k)+2); XW1R(D,A,ra,B,rb,(k)+3)
#define XW8R(D,A,ra,B,rb,k) XW4R(D,A,ra,B,rb,k); XW4R(D,A,ra,B,rb,(k)+4)
#define XORW32R(D,A,ra,B,rb) do { XW8R(D,A,ra,B,rb,0); XW8R(D,A,ra,B,rb,8); XW8R(D,A,ra,B,rb,16); XW8R(D,A,ra,B,rb,24); } while(0)
#define CP1(D,S,k) (D)[k]=(S)[k]
#define CP4(D,S,k) CP1(D,S,k); CP1(D,S,(k)+1); CP1(D,S,(k)+2); CP1(D,S,(k)+3)
#define CP8(D,S,k) CP4(D,S,k); CP4(D,S,(k)+4)
#define CPY32(D,S) do { CP8(D,S,0); CP8(D,S,8); CP8(D,S,16); CP8(D,S,24); } while(0)

#define ADD2_154R(A,ra,B,rb) do { uint32_t _c; HA((A)[IX(0,ra)],(B)[IX(0,rb)],(A)[IX(0,ra)],_c); \
  F8R(A,ra,B,rb,1); F8R(A,ra,B,rb,9); F8R(A,ra,B,rb,17); F4R(A,ra,B,rb,25); F1R(A,ra,B,rb,29); F1R(A,ra,B,rb,30); \
  (A)[IX(31,ra)]=((A)[IX(31,ra)]^(B)[IX(31,rb)])^_c; } while(0)
#define ADD3_153R(A,ra,B,rb,H,S31) do { uint32_t _c; H((A)[IX(0,ra)],(B)[IX(0,rb)],(A)[IX(0,ra)],_c); \
  F8R(A,ra,B,rb,1); F8R(A,ra,B,rb,9); F8R(A,ra,B,rb,17); F4R(A,ra,B,rb,25); F1R(A,ra,B,rb,29); \
  PFA30((A)[IX(30,ra)],(B)[IX(30,rb)],_c,(A)[IX(30,ra)],_c); (A)[IX(31,ra)]=S31(((A)[IX(31,ra)]^(B)[IX(31,rb)])^_c); } while(0)
#define ADD3_154R(A,ra,B,rb,H,S31) do { uint32_t _c; H((A)[IX(0,ra)],(B)[IX(0,rb)],(A)[IX(0,ra)],_c); \
  F8R(A,ra,B,rb,1); F8R(A,ra,B,rb,9); F8R(A,ra,B,rb,17); F4R(A,ra,B,rb,25); F1R(A,ra,B,rb,29); F1R(A,ra,B,rb,30); \
  (A)[IX(31,ra)]=S31(((A)[IX(31,ra)]^(B)[IX(31,rb)])^_c); } while(0)
#define ID(z) (z)
#define INV(z) (~(z))
#define ADD3_276R(A,ra,B,rb,M) do { uint32_t _c,_t0,_t1; \
  B0_5G((A)[IX(0,ra)],(B)[IX(0,rb)],(M)[0],(A)[IX(0,ra)],_c); B1_8G((A)[IX(1,ra)],(B)[IX(1,rb)],(M)[1],_c,(A)[IX(1,ra)],_t0,_t1); \
  M4R(A,ra,B,rb,M,2); M4R(A,ra,B,rb,M,6); M4R(A,ra,B,rb,M,10); M4R(A,ra,B,rb,M,14); M4R(A,ra,B,rb,M,18); M4R(A,ra,B,rb,M,22); M4R(A,ra,B,rb,M,26); \
  B30_8G((A)[IX(30,ra)],(B)[IX(30,rb)],(M)[30],_t0,_t1,(A)[IX(30,ra)],_c); \
  (A)[IX(31,ra)]=(((A)[IX(31,ra)]^(B)[IX(31,rb)])^(M)[31])^_c; } while(0)
#define AC0(D,S,i) do { uint32_t _xi=(S)[i]; (D)[i]=_xi^_cc; _cc=_xi&_cc; } while(0)
#define AC1(D,S,i) do { uint32_t _xi=(S)[i]; (D)[i]=~(_xi^_cc); _cc=_xi|_cc; } while(0)

#define B3_STEP_K32() do { \
  uint32_t _sv[16][32]; \
  { uint32_t _cc; \
    _sv[0][0]=(g_s + 0)[0]; _sv[0][1]=(g_s + 0)[1]; _sv[0][2]=(g_s + 0)[2]; _sv[0][3]=(g_s + 0)[3]; _sv[0][4]=(g_s + 0)[4]; _sv[0][5]=(g_s + 0)[5]; _sv[0][6]=(g_s + 0)[6]; _sv[0][7]=(g_s + 0)[7]; _sv[0][8]=(g_s + 0)[8]; _sv[0][9]=(g_s + 0)[9]; _sv[0][10]=(g_s + 0)[10]; _sv[0][11]=(g_s + 0)[11]; _sv[0][12]=(g_s + 0)[12]; \
    _cc=(g_s + 0)[13]; _sv[0][13]=~(_cc); \
    AC1(_sv[0],(g_s + 0),14); AC0(_sv[0],(g_s + 0),15); AC0(_sv[0],(g_s + 0),16); AC1(_sv[0],(g_s + 0),17); AC0(_sv[0],(g_s + 0),18); AC1(_sv[0],(g_s + 0),19); \
    AC1(_sv[0],(g_s + 0),20); AC0(_sv[0],(g_s + 0),21); AC0(_sv[0],(g_s + 0),22); AC1(_sv[0],(g_s + 0),23); AC1(_sv[0],(g_s + 0),24); AC1(_sv[0],(g_s + 0),25); \
    AC1(_sv[0],(g_s + 0),26); AC1(_sv[0],(g_s + 0),27); AC1(_sv[0],(g_s + 0),28); AC0(_sv[0],(g_s + 0),29); AC0(_sv[0],(g_s + 0),30); \
    _sv[0][31]=(g_s + 0)[31]^_cc; \
  } \
  _sv[15][0]=_sv[0][16]; _sv[15][1]=~_sv[0][17]; _sv[15][2]=~_sv[0][18]; _sv[15][3]=_sv[0][19]; _sv[15][4]=~_sv[0][20]; _sv[15][5]=~_sv[0][21]; _sv[15][6]=_sv[0][22]; _sv[15][7]=~_sv[0][23]; \
  _sv[15][8]=_sv[0][24]; _sv[15][9]=~_sv[0][25]; _sv[15][10]=_sv[0][26]; _sv[15][11]=_sv[0][27]; _sv[15][12]=_sv[0][28]; _sv[15][13]=_sv[0][29]; _sv[15][14]=~_sv[0][30]; _sv[15][15]=_sv[0][31]; \
  _sv[15][16]=~_sv[0][0]; _sv[15][17]=_sv[0][1]; _sv[15][18]=~_sv[0][2]; _sv[15][19]=~_sv[0][3]; _sv[15][20]=~_sv[0][4]; _sv[15][21]=~_sv[0][5]; _sv[15][22]=~_sv[0][6]; _sv[15][23]=~_sv[0][7]; \
  _sv[15][24]=_sv[0][8]; _sv[15][25]=~_sv[0][9]; _sv[15][26]=_sv[0][10]; _sv[15][27]=_sv[0][11]; _sv[15][28]=_sv[0][12]; _sv[15][29]=_sv[0][13]; _sv[15][30]=_sv[0][14]; _sv[15][31]=~_sv[0][15]; \
  { uint32_t _cc; \
    _sv[10][0]=_sv[15][0]; _sv[10][1]=_sv[15][1]; _sv[10][2]=_sv[15][2]; \
    _cc=_sv[15][3]; _sv[10][3]=~(_cc); \
    AC0(_sv[10],_sv[15],4); AC1(_sv[10],_sv[15],5); AC0(_sv[10],_sv[15],6); AC0(_sv[10],_sv[15],7); AC0(_sv[10],_sv[15],8); AC0(_sv[10],_sv[15],9); \
    AC0(_sv[10],_sv[15],10); AC0(_sv[10],_sv[15],11); AC1(_sv[10],_sv[15],12); AC1(_sv[10],_sv[15],13); AC1(_sv[10],_sv[15],14); AC0(_sv[10],_sv[15],15); \
    AC1(_sv[10],_sv[15],16); AC1(_sv[10],_sv[15],17); AC0(_sv[10],_sv[15],18); AC0(_sv[10],_sv[15],19); AC1(_sv[10],_sv[15],20); AC0(_sv[10],_sv[15],21); \
    AC1(_sv[10],_sv[15],22); AC0(_sv[10],_sv[15],23); AC1(_sv[10],_sv[15],24); AC0(_sv[10],_sv[15],25); AC1(_sv[10],_sv[15],26); AC0(_sv[10],_sv[15],27); \
    AC0(_sv[10],_sv[15],28); AC1(_sv[10],_sv[15],29); AC1(_sv[10],_sv[15],30); \
    _sv[10][31]=_sv[15][31]^_cc; \
  } \
  _sv[5][0]=_sv[10][12]; _sv[5][1]=_sv[10][13]; _sv[5][2]=~_sv[10][14]; _sv[5][3]=~_sv[10][15]; _sv[5][4]=~_sv[10][16]; _sv[5][5]=~_sv[10][17]; _sv[5][6]=_sv[10][18]; _sv[5][7]=~_sv[10][19]; \
  _sv[5][8]=~_sv[10][20]; _sv[5][9]=~_sv[10][21]; _sv[5][10]=_sv[10][22]; _sv[5][11]=~_sv[10][23]; _sv[5][12]=_sv[10][24]; _sv[5][13]=~_sv[10][25]; _sv[5][14]=_sv[10][26]; _sv[5][15]=_sv[10][27]; \
  _sv[5][16]=~_sv[10][28]; _sv[5][17]=~_sv[10][29]; _sv[5][18]=_sv[10][30]; _sv[5][19]=~_sv[10][31]; _sv[5][20]=_sv[10][0]; _sv[5][21]=~_sv[10][1]; _sv[5][22]=~_sv[10][2]; _sv[5][23]=~_sv[10][3]; \
  _sv[5][24]=~_sv[10][4]; _sv[5][25]=~_sv[10][5]; _sv[5][26]=_sv[10][6]; _sv[5][27]=_sv[10][7]; _sv[5][28]=_sv[10][8]; _sv[5][29]=_sv[10][9]; _sv[5][30]=_sv[10][10]; _sv[5][31]=_sv[10][11]; \
  ADD3_276R(_sv[0],0,_sv[5],0,(g_s+32)); \
  XOR_INP(_sv[15],0,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],8); \
  XOR_INP(_sv[5],0,_sv[10],0); \
  { uint32_t _cc; \
    _sv[1][0]=(g_s + 64)[0]; _sv[1][1]=(g_s + 64)[1]; _sv[1][2]=(g_s + 64)[2]; _sv[1][3]=(g_s + 64)[3]; _sv[1][4]=(g_s + 64)[4]; _sv[1][5]=(g_s + 64)[5]; _sv[1][6]=(g_s + 64)[6]; _sv[1][7]=(g_s + 64)[7]; _sv[1][8]=(g_s + 64)[8]; _sv[1][9]=(g_s + 64)[9]; _sv[1][10]=(g_s + 64)[10]; _sv[1][11]=(g_s + 64)[11]; _sv[1][12]=(g_s + 64)[12]; _sv[1][13]=(g_s + 64)[13]; \
    _cc=(g_s + 64)[14]; _sv[1][14]=~(_cc); \
    AC1(_sv[1],(g_s + 64),15); AC0(_sv[1],(g_s + 64),16); AC1(_sv[1],(g_s + 64),17); AC0(_sv[1],(g_s + 64),18); AC1(_sv[1],(g_s + 64),19); AC1(_sv[1],(g_s + 64),20); \
    AC0(_sv[1],(g_s + 64),21); AC1(_sv[1],(g_s + 64),22); AC1(_sv[1],(g_s + 64),23); AC1(_sv[1],(g_s + 64),24); AC0(_sv[1],(g_s + 64),25); AC0(_sv[1],(g_s + 64),26); \
    AC1(_sv[1],(g_s + 64),27); AC1(_sv[1],(g_s + 64),28); AC0(_sv[1],(g_s + 64),29); AC0(_sv[1],(g_s + 64),30); \
    _sv[1][31]=(g_s + 64)[31]^_cc; \
  } \
  _sv[12][0]=_sv[1][16]; _sv[12][1]=_sv[1][17]; _sv[12][2]=~_sv[1][18]; _sv[12][3]=_sv[1][19]; _sv[12][4]=_sv[1][20]; _sv[12][5]=~_sv[1][21]; _sv[12][6]=~_sv[1][22]; _sv[12][7]=~_sv[1][23]; \
  _sv[12][8]=~_sv[1][24]; _sv[12][9]=~_sv[1][25]; _sv[12][10]=~_sv[1][26]; _sv[12][11]=~_sv[1][27]; _sv[12][12]=~_sv[1][28]; _sv[12][13]=~_sv[1][29]; _sv[12][14]=_sv[1][30]; _sv[12][15]=~_sv[1][31]; \
  _sv[12][16]=_sv[1][0]; _sv[12][17]=~_sv[1][1]; _sv[12][18]=~_sv[1][2]; _sv[12][19]=_sv[1][3]; _sv[12][20]=_sv[1][4]; _sv[12][21]=~_sv[1][5]; _sv[12][22]=~_sv[1][6]; _sv[12][23]=~_sv[1][7]; \
  _sv[12][24]=~_sv[1][8]; _sv[12][25]=_sv[1][9]; _sv[12][26]=~_sv[1][10]; _sv[12][27]=~_sv[1][11]; _sv[12][28]=~_sv[1][12]; _sv[12][29]=~_sv[1][13]; _sv[12][30]=~_sv[1][14]; _sv[12][31]=~_sv[1][15]; \
  { uint32_t _cc; \
    _cc=_sv[12][0]; _sv[11][0]=~(_cc); \
    AC0(_sv[11],_sv[12],1); AC1(_sv[11],_sv[12],2); AC0(_sv[11],_sv[12],3); AC0(_sv[11],_sv[12],4); AC1(_sv[11],_sv[12],5); AC1(_sv[11],_sv[12],6); \
    AC0(_sv[11],_sv[12],7); AC0(_sv[11],_sv[12],8); AC0(_sv[11],_sv[12],9); AC1(_sv[11],_sv[12],10); AC1(_sv[11],_sv[12],11); AC0(_sv[11],_sv[12],12); \
    AC1(_sv[11],_sv[12],13); AC1(_sv[11],_sv[12],14); AC1(_sv[11],_sv[12],15); AC0(_sv[11],_sv[12],16); AC1(_sv[11],_sv[12],17); AC0(_sv[11],_sv[12],18); \
    AC1(_sv[11],_sv[12],19); AC1(_sv[11],_sv[12],20); AC0(_sv[11],_sv[12],21); AC1(_sv[11],_sv[12],22); AC0(_sv[11],_sv[12],23); AC0(_sv[11],_sv[12],24); \
    AC1(_sv[11],_sv[12],25); AC1(_sv[11],_sv[12],26); AC0(_sv[11],_sv[12],27); AC1(_sv[11],_sv[12],28); AC0(_sv[11],_sv[12],29); AC0(_sv[11],_sv[12],30); \
    _sv[11][31]=~(_sv[12][31]^_cc); \
  } \
  _sv[6][0]=_sv[11][12]; _sv[6][1]=~_sv[11][13]; _sv[6][2]=~_sv[11][14]; _sv[6][3]=~_sv[11][15]; _sv[6][4]=~_sv[11][16]; _sv[6][5]=~_sv[11][17]; _sv[6][6]=_sv[11][18]; _sv[6][7]=_sv[11][19]; \
  _sv[6][8]=_sv[11][20]; _sv[6][9]=~_sv[11][21]; _sv[6][10]=~_sv[11][22]; _sv[6][11]=_sv[11][23]; _sv[6][12]=_sv[11][24]; _sv[6][13]=~_sv[11][25]; _sv[6][14]=_sv[11][26]; _sv[6][15]=_sv[11][27]; \
  _sv[6][16]=_sv[11][28]; _sv[6][17]=~_sv[11][29]; _sv[6][18]=_sv[11][30]; _sv[6][19]=~_sv[11][31]; _sv[6][20]=_sv[11][0]; _sv[6][21]=_sv[11][1]; _sv[6][22]=~_sv[11][2]; _sv[6][23]=_sv[11][3]; \
  _sv[6][24]=_sv[11][4]; _sv[6][25]=~_sv[11][5]; _sv[6][26]=~_sv[11][6]; _sv[6][27]=_sv[11][7]; _sv[6][28]=~_sv[11][8]; _sv[6][29]=~_sv[11][9]; _sv[6][30]=_sv[11][10]; _sv[6][31]=_sv[11][11]; \
  ADD3_276R(_sv[1],0,_sv[6],0,(g_s+96)); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],8); \
  XOR_INP(_sv[6],0,_sv[11],0); \
  { uint32_t _cc; \
    _sv[2][0]=(g_s + 128)[0]; _sv[2][1]=(g_s + 128)[1]; _sv[2][2]=(g_s + 128)[2]; _sv[2][3]=(g_s + 128)[3]; _sv[2][4]=(g_s + 128)[4]; _sv[2][5]=(g_s + 128)[5]; _sv[2][6]=(g_s + 128)[6]; _sv[2][7]=(g_s + 128)[7]; _sv[2][8]=(g_s + 128)[8]; _sv[2][9]=(g_s + 128)[9]; _sv[2][10]=(g_s + 128)[10]; _sv[2][11]=(g_s + 128)[11]; _sv[2][12]=(g_s + 128)[12]; _sv[2][13]=(g_s + 128)[13]; _sv[2][14]=(g_s + 128)[14]; _sv[2][15]=(g_s + 128)[15]; _sv[2][16]=(g_s + 128)[16]; _sv[2][17]=(g_s + 128)[17]; _sv[2][18]=(g_s + 128)[18]; _sv[2][19]=(g_s + 128)[19]; _sv[2][20]=(g_s + 128)[20]; _sv[2][21]=(g_s + 128)[21]; _sv[2][22]=(g_s + 128)[22]; _sv[2][23]=(g_s + 128)[23]; _sv[2][24]=(g_s + 128)[24]; _sv[2][25]=(g_s + 128)[25]; _sv[2][26]=(g_s + 128)[26]; _sv[2][27]=(g_s + 128)[27]; _sv[2][28]=(g_s + 128)[28]; \
    _cc=(g_s + 128)[29]; _sv[2][29]=~(_cc); \
    AC0(_sv[2],(g_s + 128),30); \
    _sv[2][31]=~((g_s + 128)[31]^_cc); \
  } \
  _sv[13][0]=~_sv[2][16]; _sv[13][1]=_sv[2][17]; _sv[13][2]=~_sv[2][18]; _sv[13][3]=_sv[2][19]; _sv[13][4]=_sv[2][20]; _sv[13][5]=_sv[2][21]; _sv[13][6]=~_sv[2][22]; _sv[13][7]=_sv[2][23]; \
  _sv[13][8]=_sv[2][24]; _sv[13][9]=~_sv[2][25]; _sv[13][10]=_sv[2][26]; _sv[13][11]=_sv[2][27]; _sv[13][12]=~_sv[2][28]; _sv[13][13]=_sv[2][29]; _sv[13][14]=_sv[2][30]; _sv[13][15]=_sv[2][31]; \
  _sv[13][16]=~_sv[2][0]; _sv[13][17]=_sv[2][1]; _sv[13][18]=~_sv[2][2]; _sv[13][19]=_sv[2][3]; _sv[13][20]=_sv[2][4]; _sv[13][21]=_sv[2][5]; _sv[13][22]=_sv[2][6]; _sv[13][23]=_sv[2][7]; \
  _sv[13][24]=~_sv[2][8]; _sv[13][25]=_sv[2][9]; _sv[13][26]=~_sv[2][10]; _sv[13][27]=~_sv[2][11]; _sv[13][28]=_sv[2][12]; _sv[13][29]=~_sv[2][13]; _sv[13][30]=_sv[2][14]; _sv[13][31]=_sv[2][15]; \
  { uint32_t _cc; \
    _sv[8][0]=_sv[13][0]; \
    _cc=_sv[13][1]; _sv[8][1]=~(_cc); \
    AC0(_sv[8],_sv[13],2); AC1(_sv[8],_sv[13],3); AC0(_sv[8],_sv[13],4); AC0(_sv[8],_sv[13],5); AC1(_sv[8],_sv[13],6); AC1(_sv[8],_sv[13],7); \
    AC1(_sv[8],_sv[13],8); AC0(_sv[8],_sv[13],9); AC1(_sv[8],_sv[13],10); AC1(_sv[8],_sv[13],11); AC1(_sv[8],_sv[13],12); AC0(_sv[8],_sv[13],13); \
    AC1(_sv[8],_sv[13],14); AC0(_sv[8],_sv[13],15); AC0(_sv[8],_sv[13],16); AC1(_sv[8],_sv[13],17); AC0(_sv[8],_sv[13],18); AC0(_sv[8],_sv[13],19); \
    AC1(_sv[8],_sv[13],20); AC0(_sv[8],_sv[13],21); AC0(_sv[8],_sv[13],22); AC0(_sv[8],_sv[13],23); AC0(_sv[8],_sv[13],24); AC1(_sv[8],_sv[13],25); \
    AC0(_sv[8],_sv[13],26); AC0(_sv[8],_sv[13],27); AC1(_sv[8],_sv[13],28); AC1(_sv[8],_sv[13],29); AC0(_sv[8],_sv[13],30); \
    _sv[8][31]=~(_sv[13][31]^_cc); \
  } \
  _sv[7][0]=~_sv[8][12]; _sv[7][1]=~_sv[8][13]; _sv[7][2]=~_sv[8][14]; _sv[7][3]=~_sv[8][15]; _sv[7][4]=~_sv[8][16]; _sv[7][5]=_sv[8][17]; _sv[7][6]=~_sv[8][18]; _sv[7][7]=_sv[8][19]; \
  _sv[7][8]=_sv[8][20]; _sv[7][9]=~_sv[8][21]; _sv[7][10]=~_sv[8][22]; _sv[7][11]=~_sv[8][23]; _sv[7][12]=_sv[8][24]; _sv[7][13]=_sv[8][25]; _sv[7][14]=_sv[8][26]; _sv[7][15]=_sv[8][27]; \
  _sv[7][16]=~_sv[8][28]; _sv[7][17]=_sv[8][29]; _sv[7][18]=~_sv[8][30]; _sv[7][19]=~_sv[8][31]; _sv[7][20]=_sv[8][0]; _sv[7][21]=~_sv[8][1]; _sv[7][22]=~_sv[8][2]; _sv[7][23]=~_sv[8][3]; \
  _sv[7][24]=_sv[8][4]; _sv[7][25]=~_sv[8][5]; _sv[7][26]=~_sv[8][6]; _sv[7][27]=_sv[8][7]; _sv[7][28]=_sv[8][8]; _sv[7][29]=~_sv[8][9]; _sv[7][30]=_sv[8][10]; _sv[7][31]=~_sv[8][11]; \
  ADD3_276R(_sv[2],0,_sv[7],0,(g_s+160)); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],8); \
  XOR_INP(_sv[7],0,_sv[8],0); \
  { uint32_t _cc; \
    _sv[3][0]=(g_s + 192)[0]; _sv[3][1]=(g_s + 192)[1]; _sv[3][2]=(g_s + 192)[2]; _sv[3][3]=(g_s + 192)[3]; _sv[3][4]=(g_s + 192)[4]; _sv[3][5]=(g_s + 192)[5]; _sv[3][6]=(g_s + 192)[6]; _sv[3][7]=(g_s + 192)[7]; _sv[3][8]=(g_s + 192)[8]; _sv[3][9]=(g_s + 192)[9]; _sv[3][10]=(g_s + 192)[10]; _sv[3][11]=(g_s + 192)[11]; \
    _cc=(g_s + 192)[12]; _sv[3][12]=~(_cc); \
    AC1(_sv[3],(g_s + 192),13); AC1(_sv[3],(g_s + 192),14); AC0(_sv[3],(g_s + 192),15); AC1(_sv[3],(g_s + 192),16); AC0(_sv[3],(g_s + 192),17); AC0(_sv[3],(g_s + 192),18); \
    AC1(_sv[3],(g_s + 192),19); AC1(_sv[3],(g_s + 192),20); AC0(_sv[3],(g_s + 192),21); AC1(_sv[3],(g_s + 192),22); AC1(_sv[3],(g_s + 192),23); AC0(_sv[3],(g_s + 192),24); \
    AC0(_sv[3],(g_s + 192),25); AC0(_sv[3],(g_s + 192),26); AC0(_sv[3],(g_s + 192),27); AC0(_sv[3],(g_s + 192),28); AC0(_sv[3],(g_s + 192),29); AC1(_sv[3],(g_s + 192),30); \
    _sv[3][31]=~((g_s + 192)[31]^_cc); \
  } \
  _sv[14][0]=_sv[3][16]; _sv[14][1]=_sv[3][17]; _sv[14][2]=~_sv[3][18]; _sv[14][3]=~_sv[3][19]; _sv[14][4]=_sv[3][20]; _sv[14][5]=_sv[3][21]; _sv[14][6]=_sv[3][22]; _sv[14][7]=~_sv[3][23]; \
  _sv[14][8]=~_sv[3][24]; _sv[14][9]=_sv[3][25]; _sv[14][10]=~_sv[3][26]; _sv[14][11]=_sv[3][27]; _sv[14][12]=_sv[3][28]; _sv[14][13]=~_sv[3][29]; _sv[14][14]=~_sv[3][30]; _sv[14][15]=~_sv[3][31]; \
  _sv[14][16]=~_sv[3][0]; _sv[14][17]=~_sv[3][1]; _sv[14][18]=~_sv[3][2]; _sv[14][19]=~_sv[3][3]; _sv[14][20]=~_sv[3][4]; _sv[14][21]=~_sv[3][5]; _sv[14][22]=_sv[3][6]; _sv[14][23]=_sv[3][7]; \
  _sv[14][24]=_sv[3][8]; _sv[14][25]=~_sv[3][9]; _sv[14][26]=_sv[3][10]; _sv[14][27]=_sv[3][11]; _sv[14][28]=_sv[3][12]; _sv[14][29]=_sv[3][13]; _sv[14][30]=~_sv[3][14]; _sv[14][31]=_sv[3][15]; \
  { uint32_t _cc; \
    _sv[9][0]=_sv[14][0]; _sv[9][1]=_sv[14][1]; _sv[9][2]=_sv[14][2]; \
    _cc=_sv[14][3]; _sv[9][3]=~(_cc); \
    AC1(_sv[9],_sv[14],4); AC0(_sv[9],_sv[14],5); AC0(_sv[9],_sv[14],6); AC0(_sv[9],_sv[14],7); AC1(_sv[9],_sv[14],8); AC0(_sv[9],_sv[14],9); \
    AC1(_sv[9],_sv[14],10); AC0(_sv[9],_sv[14],11); AC1(_sv[9],_sv[14],12); AC1(_sv[9],_sv[14],13); AC0(_sv[9],_sv[14],14); AC1(_sv[9],_sv[14],15); \
    AC0(_sv[9],_sv[14],16); AC0(_sv[9],_sv[14],17); AC0(_sv[9],_sv[14],18); AC1(_sv[9],_sv[14],19); AC0(_sv[9],_sv[14],20); AC0(_sv[9],_sv[14],21); \
    AC0(_sv[9],_sv[14],22); AC0(_sv[9],_sv[14],23); AC0(_sv[9],_sv[14],24); AC0(_sv[9],_sv[14],25); AC0(_sv[9],_sv[14],26); AC0(_sv[9],_sv[14],27); \
    AC0(_sv[9],_sv[14],28); AC0(_sv[9],_sv[14],29); AC0(_sv[9],_sv[14],30); \
    _sv[9][31]=_sv[14][31]^_cc; \
  } \
  _sv[4][0]=_sv[9][12]; _sv[4][1]=~_sv[9][13]; _sv[4][2]=~_sv[9][14]; _sv[4][3]=~_sv[9][15]; _sv[4][4]=_sv[9][16]; _sv[4][5]=~_sv[9][17]; _sv[4][6]=_sv[9][18]; _sv[4][7]=_sv[9][19]; \
  _sv[4][8]=_sv[9][20]; _sv[4][9]=_sv[9][21]; _sv[4][10]=_sv[9][22]; _sv[4][11]=_sv[9][23]; _sv[4][12]=_sv[9][24]; _sv[4][13]=_sv[9][25]; _sv[4][14]=_sv[9][26]; _sv[4][15]=~_sv[9][27]; \
  _sv[4][16]=_sv[9][28]; _sv[4][17]=~_sv[9][29]; _sv[4][18]=_sv[9][30]; _sv[4][19]=~_sv[9][31]; _sv[4][20]=_sv[9][0]; _sv[4][21]=_sv[9][1]; _sv[4][22]=~_sv[9][2]; _sv[4][23]=_sv[9][3]; \
  _sv[4][24]=~_sv[9][4]; _sv[4][25]=_sv[9][5]; _sv[4][26]=_sv[9][6]; _sv[4][27]=~_sv[9][7]; _sv[4][28]=_sv[9][8]; _sv[4][29]=~_sv[9][9]; _sv[4][30]=~_sv[9][10]; _sv[4][31]=_sv[9][11]; \
  ADD3_276R(_sv[3],0,_sv[4],0,(g_s+224)); \
  XOR_INP(_sv[14],0,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],8); \
  XOR_INP(_sv[4],0,_sv[9],0); \
  ADD3_153R(_sv[0],0,_sv[4],7,HA,INV); \
  XOR_INP(_sv[12],8,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],24); \
  XOR_INP(_sv[4],7,_sv[8],0); \
  ADD3_153R(_sv[0],0,_sv[4],19,HA,INV); \
  XOR_INP(_sv[12],24,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],0); \
  XOR_INP(_sv[4],19,_sv[8],0); \
  ADD3_153R(_sv[1],0,_sv[5],7,HA,ID); \
  XOR_INP(_sv[13],8,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],24); \
  XOR_INP(_sv[5],7,_sv[9],0); \
  ADD3_276R(_sv[1],0,_sv[5],19,(g_s+64)); \
  XOR_INP(_sv[13],24,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],0); \
  XOR_INP(_sv[5],19,_sv[9],0); \
  ADD3_153R(_sv[2],0,_sv[6],7,HA1,INV); \
  XOR_INP(_sv[14],8,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],24); \
  XOR_INP(_sv[6],7,_sv[10],0); \
  ADD3_153R(_sv[2],0,_sv[6],19,HA1,ID); \
  XOR_INP(_sv[14],24,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],0); \
  XOR_INP(_sv[6],19,_sv[10],0); \
  ADD3_153R(_sv[3],0,_sv[7],7,HA1,INV); \
  XOR_INP(_sv[15],8,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],24); \
  XOR_INP(_sv[7],7,_sv[11],0); \
  ADD3_276R(_sv[3],0,_sv[7],19,(g_s+160)); \
  XOR_INP(_sv[15],24,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],0); \
  XOR_INP(_sv[7],19,_sv[11],0); \
  ADD3_153R(_sv[0],0,_sv[5],26,HA1,ID); \
  XOR_INP(_sv[15],0,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],16); \
  XOR_INP(_sv[5],26,_sv[10],0); \
  ADD3_276R(_sv[0],0,_sv[5],6,(g_s+96)); \
  XOR_INP(_sv[15],16,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],24); \
  XOR_INP(_sv[5],6,_sv[10],0); \
  ADD3_276R(_sv[1],0,_sv[6],26,(g_s+128)); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],16); \
  XOR_INP(_sv[6],26,_sv[11],0); \
  ADD3_153R(_sv[1],0,_sv[6],6,HA1,ID); \
  XOR_INP(_sv[12],16,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],24); \
  XOR_INP(_sv[6],6,_sv[11],0); \
  ADD3_276R(_sv[2],0,_sv[7],26,(g_s+32)); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],16); \
  XOR_INP(_sv[7],26,_sv[8],0); \
  ADD3_276R(_sv[2],0,_sv[7],6,(g_s+192)); \
  XOR_INP(_sv[13],16,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],24); \
  XOR_INP(_sv[7],6,_sv[8],0); \
  ADD3_276R(_sv[3],0,_sv[4],26,(g_s+224)); \
  XOR_INP(_sv[14],0,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],16); \
  XOR_INP(_sv[4],26,_sv[9],0); \
  ADD3_276R(_sv[3],0,_sv[4],6,(g_s+0)); \
  XOR_INP(_sv[14],16,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],24); \
  XOR_INP(_sv[4],6,_sv[9],0); \
  ADD3_153R(_sv[0],0,_sv[4],13,HA,ID); \
  XOR_INP(_sv[12],24,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],8); \
  XOR_INP(_sv[4],13,_sv[8],0); \
  ADD3_153R(_sv[0],0,_sv[4],25,HA1,INV); \
  XOR_INP(_sv[12],8,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],16); \
  XOR_INP(_sv[4],25,_sv[8],0); \
  ADD3_276R(_sv[1],0,_sv[5],13,(g_s+64)); \
  XOR_INP(_sv[13],24,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],8); \
  XOR_INP(_sv[5],13,_sv[9],0); \
  ADD3_276R(_sv[1],0,_sv[5],25,(g_s+128)); \
  XOR_INP(_sv[13],8,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],16); \
  XOR_INP(_sv[5],25,_sv[9],0); \
  ADD3_276R(_sv[2],0,_sv[6],13,(g_s+160)); \
  XOR_INP(_sv[14],24,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],8); \
  XOR_INP(_sv[6],13,_sv[10],0); \
  ADD3_153R(_sv[2],0,_sv[6],25,HA,INV); \
  XOR_INP(_sv[14],8,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],16); \
  XOR_INP(_sv[6],25,_sv[10],0); \
  ADD3_153R(_sv[3],0,_sv[7],13,HA1,INV); \
  XOR_INP(_sv[15],24,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],8); \
  XOR_INP(_sv[7],13,_sv[11],0); \
  ADD3_276R(_sv[3],0,_sv[7],25,(g_s+192)); \
  XOR_INP(_sv[15],8,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],16); \
  XOR_INP(_sv[7],25,_sv[11],0); \
  ADD3_153R(_sv[0],0,_sv[5],0,HA,INV); \
  XOR_INP(_sv[15],16,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],0); \
  XOR_INP(_sv[5],0,_sv[10],0); \
  ADD3_153R(_sv[0],0,_sv[5],12,HA1,ID); \
  XOR_INP(_sv[15],0,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],8); \
  XOR_INP(_sv[5],12,_sv[10],0); \
  ADD3_276R(_sv[1],0,_sv[6],0,(g_s+32)); \
  XOR_INP(_sv[12],16,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],0); \
  XOR_INP(_sv[6],0,_sv[11],0); \
  ADD3_153R(_sv[1],0,_sv[6],12,HA1,ID); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],8); \
  XOR_INP(_sv[6],12,_sv[11],0); \
  ADD3_276R(_sv[2],0,_sv[7],0,(g_s+96)); \
  XOR_INP(_sv[13],16,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],0); \
  XOR_INP(_sv[7],0,_sv[8],0); \
  ADD3_276R(_sv[2],0,_sv[7],12,(g_s+224)); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],8); \
  XOR_INP(_sv[7],12,_sv[8],0); \
  ADD3_276R(_sv[3],0,_sv[4],0,(g_s+0)); \
  XOR_INP(_sv[14],16,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],0); \
  XOR_INP(_sv[4],0,_sv[9],0); \
  ADD3_153R(_sv[3],0,_sv[4],12,HA1,ID); \
  XOR_INP(_sv[14],0,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],8); \
  XOR_INP(_sv[4],12,_sv[9],0); \
  ADD3_276R(_sv[0],0,_sv[4],19,(g_s+64)); \
  XOR_INP(_sv[12],8,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],24); \
  XOR_INP(_sv[4],19,_sv[8],0); \
  ADD3_153R(_sv[0],0,_sv[4],31,HA1,INV); \
  XOR_INP(_sv[12],24,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],0); \
  XOR_INP(_sv[4],31,_sv[8],0); \
  ADD3_276R(_sv[1],0,_sv[5],19,(g_s+128)); \
  XOR_INP(_sv[13],8,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],24); \
  XOR_INP(_sv[5],19,_sv[9],0); \
  ADD3_276R(_sv[1],0,_sv[5],31,(g_s+32)); \
  XOR_INP(_sv[13],24,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],0); \
  XOR_INP(_sv[5],31,_sv[9],0); \
  ADD3_276R(_sv[2],0,_sv[6],19,(g_s+192)); \
  XOR_INP(_sv[14],8,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],24); \
  XOR_INP(_sv[6],19,_sv[10],0); \
  ADD3_153R(_sv[2],0,_sv[6],31,HA,ID); \
  XOR_INP(_sv[14],24,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],0); \
  XOR_INP(_sv[6],31,_sv[10],0); \
  ADD3_276R(_sv[3],0,_sv[7],19,(g_s+160)); \
  XOR_INP(_sv[15],8,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],24); \
  XOR_INP(_sv[7],19,_sv[11],0); \
  ADD3_276R(_sv[3],0,_sv[7],31,(g_s+224)); \
  XOR_INP(_sv[15],24,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],0); \
  XOR_INP(_sv[7],31,_sv[11],0); \
  ADD3_153R(_sv[0],0,_sv[5],6,HA1,INV); \
  XOR_INP(_sv[15],0,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],16); \
  XOR_INP(_sv[5],6,_sv[10],0); \
  ADD3_153R(_sv[0],0,_sv[5],18,HA1,ID); \
  XOR_INP(_sv[15],16,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],24); \
  XOR_INP(_sv[5],18,_sv[10],0); \
  ADD3_276R(_sv[1],0,_sv[6],6,(g_s+96)); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],16); \
  XOR_INP(_sv[6],6,_sv[11],0); \
  ADD3_153R(_sv[1],0,_sv[6],18,HA,INV); \
  XOR_INP(_sv[12],16,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],24); \
  XOR_INP(_sv[6],18,_sv[11],0); \
  ADD3_153R(_sv[2],0,_sv[7],6,HA1,ID); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],16); \
  XOR_INP(_sv[7],6,_sv[8],0); \
  ADD3_276R(_sv[2],0,_sv[7],18,(g_s+0)); \
  XOR_INP(_sv[13],16,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],24); \
  XOR_INP(_sv[7],18,_sv[8],0); \
  ADD3_153R(_sv[3],0,_sv[4],6,HA1,ID); \
  XOR_INP(_sv[14],0,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],16); \
  XOR_INP(_sv[4],6,_sv[9],0); \
  ADD3_153R(_sv[3],0,_sv[4],18,HA,INV); \
  XOR_INP(_sv[14],16,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],24); \
  XOR_INP(_sv[4],18,_sv[9],0); \
  XORW32R((g_s+0),_sv[0],0,_sv[8],0); \
  XORW32R((g_s+32),_sv[1],0,_sv[9],0); \
  XORW32R((g_s+64),_sv[2],0,_sv[10],0); \
  XORW32R((g_s+96),_sv[3],0,_sv[11],0); \
  XORW32R((g_s+128),_sv[4],25,_sv[12],24); \
  XORW32R((g_s+160),_sv[5],25,_sv[13],24); \
  XORW32R((g_s+192),_sv[6],25,_sv[14],24); \
  XORW32R((g_s+224),_sv[7],25,_sv[15],24); \
} while (0)

#define SCPY1(D,k) (D)[k]=g_s[(k)+DP_D1]
#define SCPY4(D,k) SCPY1(D,k); SCPY1(D,(k)+1); SCPY1(D,(k)+2); SCPY1(D,(k)+3)
#define SCPY8(D,k) SCPY4(D,k); SCPY4(D,(k)+4)
#define SAVE_SNAP(D) do { \
  SCPY8(D,0); SCPY8(D,8); SCPY8(D,16); SCPY8(D,24); SCPY8(D,32); SCPY8(D,40); SCPY8(D,48); SCPY8(D,56); \
  SCPY8(D,64); SCPY8(D,72); SCPY8(D,80); SCPY8(D,88); SCPY8(D,96); SCPY8(D,104); SCPY8(D,112); SCPY8(D,120); \
  SCPY8(D,128); SCPY8(D,136); SCPY8(D,144); SCPY1(D,152); SCPY1(D,153); \
} while(0)

#define ROTR32(x, n) (((x) >> (n)) | ((x) << (32u - (n))))
#define G_W32(v, a, b, c, d, mx, my) do { \
  (v)[a] = (v)[a] + (v)[b] + (mx); (v)[d] = ROTR32((v)[d] ^ (v)[a], 16u); \
  (v)[c] = (v)[c] + (v)[d];        (v)[b] = ROTR32((v)[b] ^ (v)[c], 12u); \
  (v)[a] = (v)[a] + (v)[b] + (my); (v)[d] = ROTR32((v)[d] ^ (v)[a], 8u);  \
  (v)[c] = (v)[c] + (v)[d];        (v)[b] = ROTR32((v)[b] ^ (v)[c], 7u);  \
} while (0)

static void b3_compress_w32(const uint32_t cv[8], const uint32_t m[16], uint32_t flags, uint32_t out[8]) {
  uint32_t v[16];
  v[0]=cv[0]; v[1]=cv[1]; v[2]=cv[2]; v[3]=cv[3]; v[4]=cv[4]; v[5]=cv[5]; v[6]=cv[6]; v[7]=cv[7];
  v[8]=K_IV[0]; v[9]=K_IV[1]; v[10]=K_IV[2]; v[11]=K_IV[3]; v[12]=0u; v[13]=0u; v[14]=64u; v[15]=flags;
  G_W32(v,0,4, 8,12,m[0],m[1]); G_W32(v,1,5, 9,13,m[2],m[3]);
  G_W32(v,2,6,10,14,m[4],m[5]); G_W32(v,3,7,11,15,m[6],m[7]);
  G_W32(v,0,5,10,15,m[8],m[9]); G_W32(v,1,6,11,12,m[10],m[11]);
  G_W32(v,2,7, 8,13,m[12],m[13]); G_W32(v,3,4, 9,14,m[14],m[15]);
  G_W32(v,0,4, 8,12,m[2],m[6]); G_W32(v,1,5, 9,13,m[3],m[10]);
  G_W32(v,2,6,10,14,m[7],m[0]); G_W32(v,3,7,11,15,m[4],m[13]);
  G_W32(v,0,5,10,15,m[1],m[11]); G_W32(v,1,6,11,12,m[12],m[5]);
  G_W32(v,2,7, 8,13,m[9],m[14]); G_W32(v,3,4, 9,14,m[15],m[8]);
  G_W32(v,0,4, 8,12,m[3],m[4]); G_W32(v,1,5, 9,13,m[10],m[12]);
  G_W32(v,2,6,10,14,m[13],m[2]); G_W32(v,3,7,11,15,m[7],m[14]);
  G_W32(v,0,5,10,15,m[6],m[5]); G_W32(v,1,6,11,12,m[9],m[0]);
  G_W32(v,2,7, 8,13,m[11],m[15]); G_W32(v,3,4, 9,14,m[8],m[1]);
  G_W32(v,0,4, 8,12,m[10],m[7]); G_W32(v,1,5, 9,13,m[12],m[9]);
  G_W32(v,2,6,10,14,m[14],m[3]); G_W32(v,3,7,11,15,m[13],m[15]);
  G_W32(v,0,5,10,15,m[4],m[0]); G_W32(v,1,6,11,12,m[11],m[2]);
  G_W32(v,2,7, 8,13,m[5],m[8]); G_W32(v,3,4, 9,14,m[1],m[6]);
  out[0]=v[0]^v[8]; out[1]=v[1]^v[9]; out[2]=v[2]^v[10]; out[3]=v[3]^v[11];
  out[4]=v[4]^v[12]; out[5]=v[5]^v[13]; out[6]=v[6]^v[14]; out[7]=v[7]^v[15];
}

#define F_W32(x_, out_) do { \
  uint32_t _fv[16] = { \
    K_V0[0],K_V0[1],K_V0[2],K_V0[3],K_V0[4],K_V0[5],K_V0[6],K_V0[7], \
    K_V0[8],K_V0[9],K_V0[10],K_V0[11],K_V0[12],K_V0[13],K_V0[14],K_V0[15] \
  }; \
  uint32_t _fm[16] = { \
    K_MF[0],K_MF[1],K_MF[2],K_MF[3],K_MF[4],K_MF[5],K_MF[6],K_MF[7], \
    (x_)[0],(x_)[1],(x_)[2],(x_)[3],(x_)[4],(x_)[5],(x_)[6],(x_)[7] \
  }; \
  G_W32(_fv,0,5,10,15,_fm[8],_fm[9]); G_W32(_fv,1,6,11,12,_fm[10],_fm[11]); \
  G_W32(_fv,2,7, 8,13,_fm[12],_fm[13]); G_W32(_fv,3,4, 9,14,_fm[14],_fm[15]); \
  G_W32(_fv,0,4, 8,12,_fm[2],_fm[6]); G_W32(_fv,1,5, 9,13,_fm[3],_fm[10]); \
  G_W32(_fv,2,6,10,14,_fm[7],_fm[0]); G_W32(_fv,3,7,11,15,_fm[4],_fm[13]); \
  G_W32(_fv,0,5,10,15,_fm[1],_fm[11]); G_W32(_fv,1,6,11,12,_fm[12],_fm[5]); \
  G_W32(_fv,2,7, 8,13,_fm[9],_fm[14]); G_W32(_fv,3,4, 9,14,_fm[15],_fm[8]); \
  G_W32(_fv,0,4, 8,12,_fm[3],_fm[4]); G_W32(_fv,1,5, 9,13,_fm[10],_fm[12]); \
  G_W32(_fv,2,6,10,14,_fm[13],_fm[2]); G_W32(_fv,3,7,11,15,_fm[7],_fm[14]); \
  G_W32(_fv,0,5,10,15,_fm[6],_fm[5]); G_W32(_fv,1,6,11,12,_fm[9],_fm[0]); \
  G_W32(_fv,2,7, 8,13,_fm[11],_fm[15]); G_W32(_fv,3,4, 9,14,_fm[8],_fm[1]); \
  G_W32(_fv,0,4, 8,12,_fm[10],_fm[7]); G_W32(_fv,1,5, 9,13,_fm[12],_fm[9]); \
  G_W32(_fv,2,6,10,14,_fm[14],_fm[3]); G_W32(_fv,3,7,11,15,_fm[13],_fm[15]); \
  G_W32(_fv,0,5,10,15,_fm[4],_fm[0]); G_W32(_fv,1,6,11,12,_fm[11],_fm[2]); \
  G_W32(_fv,2,7, 8,13,_fm[5],_fm[8]); G_W32(_fv,3,4, 9,14,_fm[1],_fm[6]); \
  (out_)[0]=_fv[0]^_fv[8]; (out_)[1]=_fv[1]^_fv[9]; (out_)[2]=_fv[2]^_fv[10]; (out_)[3]=_fv[3]^_fv[11]; \
  (out_)[4]=_fv[4]^_fv[12]; (out_)[5]=_fv[5]^_fv[13]; (out_)[6]=_fv[6]^_fv[14]; (out_)[7]=_fv[7]^_fv[15]; \
} while (0)

#define IS_DP_W32(y_) (((((y_)[0]|(y_)[1]|(y_)[2]|((y_)[3]&0xFFFFu))==0u) & ((((y_)[3]>>16)&0x7Fu)<DP_T)))
#define TAG47_W32(y_) ((((uint64_t)((y_)[5] & 0x7Fu) << 40) | ((uint64_t)(y_)[4] << 8) | (uint64_t)((y_)[3] >> 24)))
#define START_STATE_W32(s0_, tid_, x_) do { \
  (x_)[0]=(s0_)[0]^(tid_); (x_)[1]=(s0_)[1]; (x_)[2]=(s0_)[2]; (x_)[3]=(s0_)[3]; \
  (x_)[4]=(s0_)[4]; (x_)[5]=(s0_)[5]; (x_)[6]=(s0_)[6]; (x_)[7]=(s0_)[7]; \
} while (0)
#define U128_INC(lo_, hi_) do { uint64_t _nlo = (lo_) + 1ULL; (hi_) = (hi_) + (uint64_t)(_nlo == 0ULL); (lo_) = _nlo; } while (0)
#define U128_GE(alo_, ahi_, blo_, bhi_) (((ahi_) > (bhi_)) | (((ahi_) == (bhi_)) & ((alo_) >= (blo_))))
#define U128_SUB(alo_, ahi_, blo_, bhi_, rlo_, rhi_) do { uint64_t _bw = (uint64_t)((alo_) < (blo_)); (rlo_) = (alo_) - (blo_); (rhi_) = (ahi_) - (bhi_) - _bw; } while (0)
#define EQ256(a_, b_) ((((a_)[0]^(b_)[0])|((a_)[1]^(b_)[1])|((a_)[2]^(b_)[2])|((a_)[3]^(b_)[3])|((a_)[4]^(b_)[4])|((a_)[5]^(b_)[5])|((a_)[6]^(b_)[6])|((a_)[7]^(b_)[7])) == 0u)

static void write_lane(uint32_t lane_bit, const uint32_t x[8]) {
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

static int walk_record_ckpts(const uint32_t s0[8], uint32_t tid, uint32_t base_slot,
                             uint64_t *len_lo, uint64_t *len_hi, uint32_t dp_out[8]) {
  uint32_t cur[8], nxt[8];
  START_STATE_W32(s0, tid, cur);
  g_ckpt[base_slot][0]=cur[0]; g_ckpt[base_slot][1]=cur[1]; g_ckpt[base_slot][2]=cur[2]; g_ckpt[base_slot][3]=cur[3];
  g_ckpt[base_slot][4]=cur[4]; g_ckpt[base_slot][5]=cur[5]; g_ckpt[base_slot][6]=cur[6]; g_ckpt[base_slot][7]=cur[7];
  uint32_t ck_idx = 1u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t dep_lo = 0ULL, dep_hi = 0ULL;
  while (!U128_GE(ep_lo, ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
    for (uint32_t st = 1u; st <= 1073741824u; st++) {
      F_W32(cur, nxt);
      cur[0]=nxt[0]; cur[1]=nxt[1]; cur[2]=nxt[2]; cur[3]=nxt[3]; cur[4]=nxt[4]; cur[5]=nxt[5]; cur[6]=nxt[6]; cur[7]=nxt[7];
      if (IS_DP_W32(cur)) {
        uint64_t base_lo = ep_lo << 30;
        uint64_t base_hi = (ep_hi << 30) | (ep_lo >> 34);
        uint64_t slo = base_lo + (uint64_t)st;
        uint64_t shi = base_hi + (uint64_t)(slo < base_lo);
        *len_lo = slo; *len_hi = shi;
        dp_out[0]=cur[0]; dp_out[1]=cur[1]; dp_out[2]=cur[2]; dp_out[3]=cur[3]; dp_out[4]=cur[4]; dp_out[5]=cur[5]; dp_out[6]=cur[6]; dp_out[7]=cur[7];
        return 1;
      }
    }
    U128_INC(ep_lo, ep_hi);
    U128_INC(dep_lo, dep_hi);
    if (U128_GE(dep_lo, dep_hi, DELTA_EP_LO, DELTA_EP_HI)) {
      dep_lo = 0ULL; dep_hi = 0ULL;
      if (ck_idx < 256u) {
        uint32_t slot = base_slot + ck_idx;
        g_ckpt[slot][0]=cur[0]; g_ckpt[slot][1]=cur[1]; g_ckpt[slot][2]=cur[2]; g_ckpt[slot][3]=cur[3];
        g_ckpt[slot][4]=cur[4]; g_ckpt[slot][5]=cur[5]; g_ckpt[slot][6]=cur[6]; g_ckpt[slot][7]=cur[7];
        ck_idx++;
      }
    }
  }
  return 0;
}

static void advance_from_ckpt(uint32_t base_slot, uint64_t tlo, uint64_t thi, uint32_t out[8]) {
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
  uint32_t slot = base_slot + c;
  out[0]=g_ckpt[slot][0]; out[1]=g_ckpt[slot][1]; out[2]=g_ckpt[slot][2]; out[3]=g_ckpt[slot][3];
  out[4]=g_ckpt[slot][4]; out[5]=g_ckpt[slot][5]; out[6]=g_ckpt[slot][6]; out[7]=g_ckpt[slot][7];
  uint64_t rlo, rhi;
  U128_SUB(tlo, thi, clo, chi, rlo, rhi);
  if (U128_GE(rlo, rhi, DELTA_LO, DELTA_HI)) { rlo = DELTA_LO; rhi = DELTA_HI; }
  uint64_t ilo = 0ULL, ihi = 0ULL;
  uint32_t nxt[8];
  while (!U128_GE(ilo, ihi, rlo, rhi)) {
    F_W32(out, nxt);
    out[0]=nxt[0]; out[1]=nxt[1]; out[2]=nxt[2]; out[3]=nxt[3]; out[4]=nxt[4]; out[5]=nxt[5]; out[6]=nxt[6]; out[7]=nxt[7];
    U128_INC(ilo, ihi);
  }
}

static int retrace_pair(const uint32_t s0[8], uint32_t tid_a, uint32_t tid_b) {
  uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
  uint32_t dpa[8], dpb[8];
  if (!walk_record_ckpts(s0, tid_a, 0u,   &la_lo, &la_hi, dpa)) return 0;
  if (!walk_record_ckpts(s0, tid_b, 256u, &lb_lo, &lb_hi, dpb)) return 0;
  if (!EQ256(dpa, dpb)) return 0;
  uint32_t base_a = 0u, base_b = 256u;
  if (!U128_GE(la_lo, la_hi, lb_lo, lb_hi)) {
    uint64_t t1=la_lo, t2=la_hi; la_lo=lb_lo; la_hi=lb_hi; lb_lo=t1; lb_hi=t2;
    base_a = 256u; base_b = 0u;
  }
  uint64_t dlo, dhi;
  U128_SUB(la_lo, la_hi, lb_lo, lb_hi, dlo, dhi);
  uint32_t lo_c = 0u, hi_c = 255u;
  uint64_t hi_lo = lb_lo, hi_hi = lb_hi;
  uint32_t xa[8], xb[8], na[8], nb[8];
  advance_from_ckpt(base_a, dlo, dhi, xa);
  xb[0]=g_ckpt[base_b][0]; xb[1]=g_ckpt[base_b][1]; xb[2]=g_ckpt[base_b][2]; xb[3]=g_ckpt[base_b][3];
  xb[4]=g_ckpt[base_b][4]; xb[5]=g_ckpt[base_b][5]; xb[6]=g_ckpt[base_b][6]; xb[7]=g_ckpt[base_b][7];
  if (EQ256(xa, xb)) return 0;
  for (uint32_t it = 0u; it < 8u; it++) {
    uint32_t mid = (lo_c + hi_c) >> 1;
    uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
    uint32_t mv = mid;
    for (uint32_t b = 0u; b < 8u; b++) {
      if (mv & 1u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
      uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
    }
    if (U128_GE(mlo, mhi, hi_lo, hi_hi)) { hi_c = mid; continue; }
    uint64_t alo = dlo + mlo, ahi = dhi + mhi + (uint64_t)(alo < dlo);
    advance_from_ckpt(base_a, alo, ahi, na);
    uint32_t mslot = base_b + mid;
    nb[0]=g_ckpt[mslot][0]; nb[1]=g_ckpt[mslot][1]; nb[2]=g_ckpt[mslot][2]; nb[3]=g_ckpt[mslot][3];
    nb[4]=g_ckpt[mslot][4]; nb[5]=g_ckpt[mslot][5]; nb[6]=g_ckpt[mslot][6]; nb[7]=g_ckpt[mslot][7];
    if (EQ256(na, nb)) { hi_c = mid; } else { lo_c = mid; }
  }
  uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
  uint32_t mv = lo_c;
  for (uint32_t b = 0u; b < 8u; b++) {
    if (mv & 1u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
    uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
  }
  uint64_t alo = dlo + mlo, ahi = dhi + mhi + (uint64_t)(alo < dlo);
  advance_from_ckpt(base_a, alo, ahi, xa);
  uint32_t lslot = base_b + lo_c;
  xb[0]=g_ckpt[lslot][0]; xb[1]=g_ckpt[lslot][1]; xb[2]=g_ckpt[lslot][2]; xb[3]=g_ckpt[lslot][3];
  xb[4]=g_ckpt[lslot][4]; xb[5]=g_ckpt[lslot][5]; xb[6]=g_ckpt[lslot][6]; xb[7]=g_ckpt[lslot][7];
  uint64_t lim_lo = DELTA_LO << 1, lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63);
  uint64_t ilo = 0ULL, ihi = 0ULL;
  while (!U128_GE(ilo, ihi, lim_lo, lim_hi)) {
    F_W32(xa, na);
    F_W32(xb, nb);
    if (EQ256(na, nb)) {
      if (EQ256(xa, xb)) return 0;
      g_col_xa[0]=xa[0]; g_col_xa[1]=xa[1]; g_col_xa[2]=xa[2]; g_col_xa[3]=xa[3]; g_col_xa[4]=xa[4]; g_col_xa[5]=xa[5]; g_col_xa[6]=xa[6]; g_col_xa[7]=xa[7];
      g_col_xb[0]=xb[0]; g_col_xb[1]=xb[1]; g_col_xb[2]=xb[2]; g_col_xb[3]=xb[3]; g_col_xb[4]=xb[4]; g_col_xb[5]=xb[5]; g_col_xb[6]=xb[6]; g_col_xb[7]=xb[7];
      return 1;
    }
    xa[0]=na[0]; xa[1]=na[1]; xa[2]=na[2]; xa[3]=na[3]; xa[4]=na[4]; xa[5]=na[5]; xa[6]=na[6]; xa[7]=na[7];
    xb[0]=nb[0]; xb[1]=nb[1]; xb[2]=nb[2]; xb[3]=nb[3]; xb[4]=nb[4]; xb[5]=nb[5]; xb[6]=nb[6]; xb[7]=nb[7];
    U128_INC(ilo, ihi);
  }
  return 0;
}

static int verify_2blk_collision(void) {
  const uint32_t *xa = g_col_xa, *xb = g_col_xb;
  if (EQ256(xa, xb)) return 0;
  uint32_t b0[16] = { B0_CTR_LO,B0_CTR_HI,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u };
  uint32_t cv1[8], ha[8], hb[8];
  b3_compress_w32(K_IV, b0, 1u, cv1);
  uint32_t ma[16] = { K_MF[0],K_MF[1],K_MF[2],K_MF[3],K_MF[4],K_MF[5],K_MF[6],K_MF[7], xa[0],xa[1],xa[2],xa[3],xa[4],xa[5],xa[6],xa[7] };
  uint32_t mb[16] = { K_MF[0],K_MF[1],K_MF[2],K_MF[3],K_MF[4],K_MF[5],K_MF[6],K_MF[7], xb[0],xb[1],xb[2],xb[3],xb[4],xb[5],xb[6],xb[7] };
  b3_compress_w32(cv1, ma, 10u, ha);
  b3_compress_w32(cv1, mb, 10u, hb);
  return EQ256(ha, hb);
}

static int finish_dp_restart(const uint32_t s0[8], uint32_t lane, uint32_t lbit, uint64_t tag,
                             uint32_t rem_steps, uint32_t *dp_cnt, uint32_t *next_tid, uint32_t *restarted) {
  if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
  g_dp[(*dp_cnt)++] = (tag << 17) | (uint64_t)(g_lane_tid[lane] & 0x1FFFFu);
  *restarted |= lbit;
  g_lane_tid[lane] = *next_tid;
  g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
  uint32_t xnew[8], xtmp[8];
  START_STATE_W32(s0, *next_tid, xnew);
  (*next_tid)++;
  for (uint32_t cs = 0u; cs < rem_steps; cs++) {
    F_W32(xnew, xtmp);
    xnew[0]=xtmp[0]; xnew[1]=xtmp[1]; xnew[2]=xtmp[2]; xnew[3]=xtmp[3];
    xnew[4]=xtmp[4]; xnew[5]=xtmp[5]; xnew[6]=xtmp[6]; xnew[7]=xtmp[7];
    if (IS_DP_W32(xnew)) {
      if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
      g_dp[(*dp_cnt)++] = (TAG47_W32(xnew) << 17) | (uint64_t)(g_lane_tid[lane] & 0x1FFFFu);
      g_lane_tid[lane] = *next_tid;
      g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
      START_STATE_W32(s0, *next_tid, xnew);
      (*next_tid)++;
    }
  }
  write_lane(lbit, xnew);
  return 1;
}

int b3_r4_find_collision(void) {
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
    write_lane(lane_bit, x0);
    next_tid++;
    lane_bit <<= 1;
  }
  uint32_t dp_cnt = 0u;
  uint64_t oh = 1ULL;
  uint32_t sub_ep = 0u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  for (;;) {
    B3_STEP_K32();
    SAVE_SNAP(g_snap1);
    uint32_t h1 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    B3_STEP_K32();
    uint32_t h2 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    uint32_t h_any = h1|h2;
    uint32_t ep_flag = (uint32_t)(oh >> 63);
    oh <<= 1;
    uint32_t slow = h_any | (uint32_t)ep_flag;
    if (slow != 0u) {
      if (h_any != 0u) {
        uint32_t restarted = 0u;
        uint32_t hu1 = h1;
        if (hu1 != 0u) {
          U128_INC(s2_lo, s2_hi);
          if (U128_GE(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap1[0]|g_snap1[1]|g_snap1[2]|g_snap1[3]|g_snap1[4]|g_snap1[5]|g_snap1[6]|g_snap1[7]|g_snap1[8]|g_snap1[9];
          acc2 |= g_snap1[10]|g_snap1[11]|g_snap1[12]|g_snap1[13]|g_snap1[14]|g_snap1[15]|g_snap1[16]|g_snap1[17]|g_snap1[18]|g_snap1[19];
          acc2 |= g_snap1[20]|g_snap1[21]|g_snap1[22]|g_snap1[23]|g_snap1[24]|g_snap1[25]|g_snap1[26]|g_snap1[27]|g_snap1[28]|g_snap1[29];
          acc2 |= g_snap1[30]|g_snap1[31]|g_snap1[32]|g_snap1[33]|g_snap1[34]|g_snap1[35]|g_snap1[36]|g_snap1[37]|g_snap1[38]|g_snap1[39];
          acc2 |= g_snap1[40]|g_snap1[41]|g_snap1[42]|g_snap1[43]|g_snap1[44]|g_snap1[45]|g_snap1[46]|g_snap1[47]|g_snap1[48]|g_snap1[49];
          acc2 |= g_snap1[50]|g_snap1[51]|g_snap1[52]|g_snap1[53]|g_snap1[54]|g_snap1[55]|g_snap1[56]|g_snap1[57]|g_snap1[58]|g_snap1[59];
          acc2 |= g_snap1[60]|g_snap1[61]|g_snap1[62]|g_snap1[63]|g_snap1[64]|g_snap1[65]|g_snap1[66]|g_snap1[67]|g_snap1[68]|g_snap1[69];
          acc2 |= g_snap1[70]|g_snap1[71]|g_snap1[72]|g_snap1[73]|g_snap1[74]|g_snap1[75]|g_snap1[76]|g_snap1[77]|g_snap1[78]|g_snap1[79];
          acc2 |= g_snap1[80]|g_snap1[81]|g_snap1[82]|g_snap1[83]|g_snap1[84]|g_snap1[85]|g_snap1[86]|g_snap1[87]|g_snap1[88]|g_snap1[89];
          acc2 |= g_snap1[90]|g_snap1[91]|g_snap1[92]|g_snap1[93]|g_snap1[94]|g_snap1[95]|g_snap1[96]|g_snap1[97]|g_snap1[98];
          uint32_t lt = ~g_snap1[99];
          lt = (~g_snap1[100]) | lt;
          lt = (~g_snap1[101]) | lt;
          lt = (~g_snap1[102]) | lt;
          lt = (~g_snap1[103]) | lt;
          lt = (~g_snap1[104]) | lt;
          lt = (~g_snap1[105]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu1;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 153u; tb >= 107u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap1[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 1u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu2 = h2 & (~restarted);
        if (hu2 != 0u) {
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
          uint32_t lt = ~g_s[112];
          lt = (~g_s[113]) | lt;
          lt = (~g_s[114]) | lt;
          lt = (~g_s[115]) | lt;
          lt = (~g_s[116]) | lt;
          lt = (~g_s[117]) | lt;
          lt = (~g_s[118]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu2;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 166u; tb >= 120u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_s[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 0u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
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
              write_lane(lbit, xnew);
              next_tid++;
            }
            lbit <<= 1;
          }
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
        if (retrace_pair(s0, ta, tb)) {
          return verify_2blk_collision();
        }
        return 0;
      }
    }
  }
  return 0;
}
```

## Appendix B: Verbatim Freestanding ISO C99 Preprocessor (`preproc_b0_r4.c`)

```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for BLAKE3 r=4 (v16, 64-bit ctr64).
 * Exhaustively scans ctr64 = 0 .. 68719476735 (PRE_N = 68719476736) over 4^8 M-prefixes
 * with B0 = [ctr_lo, ctr_hi, 0..0] to produce exact (B0_CTR_LO, B0_CTR_HI, M_FIXED[0..7], CV1[0..7]).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 32 KiB RAM. */
#include <stdint.h>

#define PRE_ROUNDS 4u
#define PRE_N      68719476736ULL
#define PRE_NM     4u
static const uint32_t P_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t P_M[4] = { 0x40000000u, 0x40000001u, 0xC0000000u, 0xC0000001u };
static const uint32_t P_CTR0_POS[4] = { 0u, 5u, 11u, 9u };
static const uint32_t P_CTR1_POS[4] = { 1u, 8u, 15u, 14u };

#define P_ROTR32(x, n) (((x) >> (n)) | ((x) << (32u - (n))))
#define P_G(v, a, b, c, d, mx, my) do { \
  (v)[a]=(v)[a]+(v)[b]+(mx); (v)[d]=P_ROTR32((v)[d]^(v)[a],16u); (v)[c]=(v)[c]+(v)[d]; (v)[b]=P_ROTR32((v)[b]^(v)[c],12u); \
  (v)[a]=(v)[a]+(v)[b]+(my); (v)[d]=P_ROTR32((v)[d]^(v)[a], 8u); (v)[c]=(v)[c]+(v)[d]; (v)[b]=P_ROTR32((v)[b]^(v)[c], 7u); \
} while (0)
static inline uint32_t p_ccost(uint32_t C) {
  if (C == 0u || C == 0x80000000u) return 0u;
  uint32_t tz = 0u, t = C;
  while ((t & 1u) == 0u) { t >>= 1; tz++; }
  return 61u - (tz << 1);
}
typedef struct { uint32_t a, b, cc, i0, i1; } PreCol;
uint32_t g_pre_out_ctr_lo, g_pre_out_ctr_hi, g_pre_out_cost, g_pre_out_m[8], g_pre_out_cv1[8];
void preproc_mine_b0(void) {
  uint32_t best = 9999u;
  for (uint64_t ctr64 = 0ULL; ctr64 < PRE_N; ctr64++) {
    uint32_t ctr_lo = (uint32_t)(ctr64 & 0xFFFFFFFFULL);
    uint32_t ctr_hi = (uint32_t)(ctr64 >> 32);
    uint32_t v[16] = { P_IV[0],P_IV[1],P_IV[2],P_IV[3],P_IV[4],P_IV[5],P_IV[6],P_IV[7],
                       P_IV[0],P_IV[1],P_IV[2],P_IV[3],0u,0u,64u,1u };
    for (uint32_t rd = 0u; rd < PRE_ROUNDS; rd++) {
      uint32_t m[16] = {0u}; m[P_CTR0_POS[rd]] = ctr_lo; m[P_CTR1_POS[rd]] = ctr_hi;
      P_G(v,0,4, 8,12,m[0],m[1]); P_G(v,1,5, 9,13,m[2],m[3]);
      P_G(v,2,6,10,14,m[4],m[5]); P_G(v,3,7,11,15,m[6],m[7]);
      P_G(v,0,5,10,15,m[8],m[9]); P_G(v,1,6,11,12,m[10],m[11]);
      P_G(v,2,7, 8,13,m[12],m[13]); P_G(v,3,4, 9,14,m[14],m[15]);
    }
    uint32_t cv[8] = { v[0]^v[8], v[1]^v[9], v[2]^v[10], v[3]^v[11], v[4]^v[12], v[5]^v[13], v[6]^v[14], v[7]^v[15] };
    PreCol opts[4][16];
    uint32_t min_c[4] = {9999u, 9999u, 9999u, 9999u};
    for (uint32_t col = 0u; col < 4u; col++) {
      uint32_t va0 = cv[col], vb0 = cv[col + 4u], vc0 = P_IV[col];
      uint32_t vd0 = (col == 2u) ? 64u : ((col == 3u) ? 10u : 0u);
      uint32_t idx = 0u;
      for (uint32_t i0 = 0u; i0 < PRE_NM; i0++) {
        uint32_t a1 = va0 + vb0 + P_M[i0]; uint32_t d1 = P_ROTR32(vd0 ^ a1, 16u);
        uint32_t c1 = vc0 + d1; uint32_t b1 = P_ROTR32(vb0 ^ c1, 12u);
        uint32_t p0 = 0u;
        for (uint32_t i1 = 0u; i1 < PRE_NM; i1++) {
          uint32_t a2 = a1 + b1 + P_M[i1]; uint32_t d2 = P_ROTR32(d1 ^ a2, 8u);
          uint32_t c2 = c1 + d2; uint32_t b2 = P_ROTR32(b1 ^ c2, 7u);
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
              best = tot; g_pre_out_ctr_lo = ctr_lo; g_pre_out_ctr_hi = ctr_hi; g_pre_out_cost = best;
              g_pre_out_m[0]=P_M[opts[0][k0].i0]; g_pre_out_m[1]=P_M[opts[0][k0].i1];
              g_pre_out_m[2]=P_M[opts[1][k1].i0]; g_pre_out_m[3]=P_M[opts[1][k1].i1];
              g_pre_out_m[4]=P_M[opts[2][k2].i0]; g_pre_out_m[5]=P_M[opts[2][k2].i1];
              g_pre_out_m[6]=P_M[opts[3][k3].i0]; g_pre_out_m[7]=P_M[opts[3][k3].i1];
              g_pre_out_cv1[0]=cv[0]; g_pre_out_cv1[1]=cv[1]; g_pre_out_cv1[2]=cv[2]; g_pre_out_cv1[3]=cv[3];
              g_pre_out_cv1[4]=cv[4]; g_pre_out_cv1[5]=cv[5]; g_pre_out_cv1[6]=cv[6]; g_pre_out_cv1[7]=cv[7];
            }
          }
        }
      }
    }
  }
}
```
