# 7-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: 2-Block Constant-Collapse (`44,100`-Gate Zero-Copy `OptDAG` MDFA/PFA) + `K = 32` `U = 8` Temporal Batching + R0-Collapsed Epoch-Looped Retrace + Real-ELF `<= 1 MiB` (`127.840920329476`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `blake3-r7-prefix-v1` (unkeyed BLAKE3 prefix `7` rounds, standard IV, full chunk tree and flags, complete 256-bit root digest via `verifier/blake3.py:blake3`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical denominator `D_7 = 49,044` gates/hash, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.840920329476`** (`TOT = 14946433569705505076611670062282698397774021` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = blake3-r7-nominal-v2` (schema-required organizer reference identifier; the organizer reference is `nominal-reference-only`, and this document evaluates the standalone resource bounds of the submitted construction without asserting leaderboard improvement over external incumbents).
- **2-Block Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 128-byte (2-block, single-chunk) message `M(x) = B_0 || B_1(x)`:
  - Block 0 (`64` B, `CHUNK_START = 1`): `B_0 = [0x793915A0, 0x00000003, 0, ..., 0]` (`16` little-endian 32-bit words, `ctr64 = 14918686112`), producing constant chaining value `CV_1 = _compress(IV, B_0, 0, 64, 1, 7)[:8] = [0x3C78B437, 0xE57B1D8D, 0x7017E95E, 0x6C80FA37, 0xF2A3B224, 0x3CD7EE2F, 0xACB454A7, 0xDD79E2F7]`.
  - Block 1 (`64` B, `CHUNK_END | ROOT = 10`): `B_1(x) = M_FIXED[0..7] || x[0..7]` with `M_FIXED = [0xC0000001, 0x40000000, 0xC0000001, 0x40000000, 0x40000001, 0x40000001, 0x40000001, 0x40000000]`.
  - Because `x` occupies bytes `96..127` verbatim, `M(x) = M(x') <=> x = x'` unconditionally, and complete BLAKE3-7 digest equals `blake3(M(x), rounds=7) = _compress(CV_1, B_1(x), 0, 64, 10, 7)[:8]`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.390050 > 0.39` (`0.000050` explicit probability slack above `0.39`), transferred to fixed `f` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Non-Circular Preprocessing & Advice:** `nonuniform_advice_log2_bytes = 4` (`8` B `ctr64` + `2..3` B packed `M_FIXED` `<= 16` B), `preprocessing_log2 = 67.593520706719` (exact deterministic Appendix B preprocessor `preproc_b0_r7.c` fully charged in `gate-ledger.json` as Phase 0).

## 2. 2-Block Constant-Collapse & Zero-Copy `OptDAG` MDFA/PFA Step Circuit

1. **Round-0 Column Elimination (`0` gates):** Because `CV_1`, `IV[0..3]`, `(0, 0, 64, 10)`, and `M_FIXED[0..7]` are compile-time constants, all four column quarter-rounds `R0.G0..G3` evaluate offline to exact constant words `v0[0..15]`.
2. **Round-0 Diagonal Constant-Add Collapse (`348` gates vs `468` single-block baseline):** In `R0.G4..G7`, `a += b + m_x` reduces to `const_add(m_x, v0[a] + v0[b])` and `c += d` reduces to `const_add(d_1, v0[c])`, while XOR with constants `v0[d], v0[b]` costs `0` gates (free wire negation). Adding a 32-bit constant `C` costs `0` gates if `C in {0, 0x80000000}` and `61 - 2 * ctz(C)` gates otherwise.

| Diagonal | `C_a = v0[a]+v0[b]` | `c_cost(C_a)` | `C_c = v0[c]` | `c_cost(C_c)` | Sum |
| --- | --- | ---: | --- | ---: | ---: |
| R0.G4 | `0xF8B11230` | `53` | `0x568D8000` | `31` | `84` |
| R0.G5 | `0x3210ECA4` | `57` | `0x84F09478` | `55` | `112` |
| R0.G6 | `0x491B28E0` | `51` | `0x7F36A800` | `39` | `90` |
| R0.G7 | `0x523B5700` | `45` | `0x7E400000` | `17` | `62` |
| **Total `R0` Const-Adds** | | | | | **`348`** |

3. **Zero-Copy Compile-Time-Rotated `b3_step_k32(void)` (Exact `clang -E` Verified):**
   - Operates directly on fixed global `static uint32_t g_s[256]` (zero pointer arguments, zero variable indices, zero `m[8][32]` input copy, zero `_t[32]` rotation copy): every quarter-round XOR updates `v[d]` in place and advances the compile-time rotation offset `rot[d] = (rot[d] + R) mod 32`, resolving every array index `((k)+(r))%32` to a compile-time constant literal. This trims `x86_64 gcc -Os` `.text` by `> 20` KiB, expanding `R_MAX` to `72,000` within real compiled `<= 1 MiB` RAM across all three toolchains.
   - `ADD2_154R` (`154` g = `123 XOR + 31 AND`), `ADD3_153R` (`153` g via 4-gate Stockmeyer `PFA30`), `ADD3_276R` (`276` g fixed target-independent Demenkov-2010 `MDFA` token-pair carry chain).
   - **Exact Step-Circuit Gate Total (`b3_step_k32`):**
     `G_step(7) = (7 - 1) * 6,920 + 0 (M154) + 2,232 + 348 = 44,100` gates (`7,873 AND + 161 OR + 36,066 XOR`), confirmed byte-exact by `clang -std=c99 -E` binary operator counting (`AND=7873, OR=161, XOR=36066`) and `1,024/1,024` bit-exact parity (`32` batches of `32` lanes in `experiments/verify_b3_r7_k32.py`) against literal `verifier/blake3.py:blake3(B_0 || B_1(x), rounds=7)`.

## 3. `K = 32` Bitslicing, `U = 8` Temporal Batching, Zero-Gate `oh` Counter & Hard Caps

- **Temporal Batching (`U = 8` Steps per `if (slow != 0u)` on `K = 32` Lanes):** Keeping `K = 32` lanes minimizes `F_active_late + F_late_tail` (which scales with `K / R_mean`) while calling `b3_step_k32()` `U = 8` consecutive times per inner-loop branch (`256` evaluations per `conditional-branch256`). After steps `u = 1 .. 7`, `SAVE_SNAP(g_snap_u)` performs fixed-address reads from `g_s[14..166]` and unconditional writes to fixed global destinations `g_snap_u[0..152]` (`0`-gate wiring under `ADDRESSED_MEMORY.md`).
- **Zero-Gate 64-Batch Shift Counter (`uint64_t oh`):** `ep_flag = (uint32_t)(oh >> 63); oh <<= 1;` fires once every `64` batches (`512` steps) using only compile-time constant shifts (`0` gates), merging into `slow = h_any | ep_flag`. Inner-batch control overhead drops to **`20.23` gates/eval** (down from `68.63` gates/eval at `U = 1`). Every `64` batches, `sub_ep` increments up to `SUB_EP_MAX = 2097152` (`1,073,741,824 = 2^30` steps = `1` epoch).
- **Bit-Exact Per-Lane Catch-Up on Real DP Hits:** Inside `if (h_any != 0u)` (`restarted = 0u` initially, so entering `if (h_any != 0u)` unconditionally executes at least one Stage-2 body and increments `s2_cnt`, hard-bounding slow-path entries by `<= S2_CAP`), each slot `u = 1 .. 8` masks `hu_u = h_u & (~restarted)`. On a real DP hit on lane `l` at step `u`, that lane records its DP, sets `restarted |= (1u << l)`, restarts at `next_tid`, and advances `U - u` catch-up steps via scalar `f_w32` (checking `is_dp_w32` at each catch-up step and recording/restarting on any intermediate DP) before writing the synchronized step-`U` state into `g_s`. Thus every lane's state at batch boundaries is bit-for-bit identical to step-by-step `U = 1` execution (verified by C KAT `test_u_vs_1`).
- **Distinguished Point Predicate `DP(y)` & Stage-1/Stage-2 Filter:**
  `DP(y) <=> (y[0 .. 110] == 0) AND (y[111 .. 116] < 34)`,
  exact rational density `theta = (34 / 64) * 2^-111` (`L = 1 / theta = 4.886868e+33`). Stage-1 tests `d_1 = 14` zero bits; Stage-2 enforces hard cap `S2_CAP = 21284082226280823532016907654287852` (`>= 1.03 * E * 2^-14`) inside every `if (hu_u != 0u)` slot, evaluating `< 34` in `5` branch-free 32-lane gates.
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` with `tag47 = y[120..166]` strictly bit-disjoint from the `117`-bit DP predicate (`120 > 116`). `g_dp[72000]` (`576,000` B packed `uint64_t` inside the `1,048,576`-B machine RAM, priced via published C/Wasm `load_unsigned`/`store` lowering at `address_bits = 15`, `2^15 = 32,768` aligned 256-bit words = `1 MiB`) enforces hard caps `dp_cnt < R_MAX` and `next_tid < MAX_TIDS = 74,048 < 2^17`. Starting points `x_0(t) = S_0 XOR t` are pairwise distinct with probability `1`; trails truncate at `LCAP_EP = 63717502022041628764536832` epochs (`L_min = 68416146841870666673564643433119744`, `L_cap = 68416146841870666673564644506861568`).

## 4. Deterministic In-Place Heapsort & R0-Collapsed Epoch-Looped Width-32 Retrace

- **In-Place Heapsort (`heapsort_u64`):** Non-recursive bottom-up heapify + extract-max on `g_dp[0 .. dp_cnt - 1]` (published C/Wasm `load_unsigned(64, 15)` / `store(64, 15)` over the full `1 MiB` address domain, `<= 110 * R_MAX` loads, `<= 74 * R_MAX` stores) + linear adjacent-tag scan locating the first distinct-`trail_id` tag match `(tid_a, tid_b)`.
- **R0-Collapsed Epoch-Looped Retrace (`retrace_pair`):** Uses `g_ckpt[512][8]` (`16,384` B packed `uint32_t`, published C/Wasm `store(32, 15)` over full `1 MiB` address domain) with epoch-aligned stride `DELTA_EP = ceil(LCAP_EP / 256) = 248896492273600112361472`, `DELTA = DELTA_EP * 2^30 = 267250573601057291693611892604928`, and compile-time R0-collapsed scalar `f_w32` (loads precomputed `K_V0[0..15]`, skipping `R0.G0..G3` to save `24 add[32]` and `16 xor[32]` per step -> exact `312 add[32] + 216 xor[32]` per call).
  - **Pass 1 (`walk_record_ckpts` x 2):** Walks Trail A and Trail B inside a `2^30`-step (`1,073,741,824`-step) inner epoch loop (moving all 128-bit `u128_inc`/`u128_ge` epoch and checkpoint counters outside the inner loop to once per `2^30` steps), executing `<= 2 * L_cap` calls to `f_w32` and saving `<= 256` checkpoints per trail at `DELTA_EP`-epoch boundaries.
  - **Pass 2 (`advance_from_ckpt` x 10 + lockstep):** Coarse alignment + 8-step binary search + bracket start invoke `advance_from_ckpt` `10` times (each clamping `r <= DELTA` -> `<= 10 * DELTA` calls to `f_w32`), followed by `<= 2 * DELTA` lockstep iterations (`<= 4 * DELTA` calls to `f_w32`) and `3`-call `verify_2blk_collision`.
  - **Unconditional Phase-4 Totals:** `<= 2 * L_cap + 14 * DELTA = 140573801714156135430839855510192128` calls to R0-collapsed `f_w32` + `3` target compressions in `verify_2blk_collision`.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Zero Adaptive-Independence Gap, Tight `F_delay`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, and let `E = 32 * N_STEPS = 338561556500373798785014577677526368256` (`N_STEPS = 10580048640636681212031705552422699008`, `N_EPOCHS = 9853438139554747577786171392`, `R_mean = E * theta = 69279.87`). Order all `E` evaluations chronologically as `t = 32 * (v - 1) + l in {1 .. E}` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1}`, and pre-fixed starting set `S = {S_0 XOR tid : 0 <= tid < MAX_TIDS}` (`|S| = 74048`). Let `tau` be the first scalar index `t in {1 .. E}` where `y_t in {y_1, ..., y_{t-1}} U S`.

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `{0,1}`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` pointwise on every sample path. Backward induction on `t = n, ..., 1` yields `E[exp(lambda * sum I_t)] <= (1 - p + p * e^lambda)^n` for all `lambda > 0`, so `sum I_t` obeys the exact multiplicative Chernoff upper tail of `Bin(n, p)` without requiring independence across adaptive steps.

We decompose all ideal-model failure events unconditionally:

1. **Ideal Birthday Collision (`tau <= E`):** Until `tau`, all queried inputs are pairwise distinct with independent uniform outputs in `{0,1}^256`, so `Pr[tau <= E] >= 1 - exp(-E * (E - 1) / (2 * 2^256)) = 0.39040214` (excluding `F_robin` seed-hits `Pr[F_robin] <= E * MAX_TIDS / 2^256 = 2.165e-34`).
2. **Adaptive Merge & Seed-Hit Count (`E_m32`):** With `U_{t-1} = V_{t-1} U S U O_{t-1}` (`|U_{t-1}| <= 2*E + MAX_TIDS`), `M_t = 1[x_t not in V_{t-1} AND F(x_t) in U_{t-1}]` satisfies `Pr[M_t = 1 | F_{t-1}] <= (2*E + MAX_TIDS) / 2^256` surely. By the Supermartingale Lemma (`mu_M = 1.979823`), `Pr[E_m32] = Pr[M >= 32] <= 2.317e-26`.
3. **Tight Three-Part Collision Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** On `{tau <= E} \ F_robin`, let `s < tau` be the unique earlier index with `F(x_s) = F(x_tau)` (`x_s != x_tau`), occurring at steps `v_s <= v_tau <= N_STEPS` on trails `tid_s, tid_tau`, and let `d >= 0` be the forward distance from `y_tau` to its first DP. Because `v_s <= v_tau`, if `tid_s != tid_tau` and neither trail is truncated (`F_trunc`), then `v_tau + d <= N_STEPS` automatically implies `v_s + d <= v_tau + d <= N_STEPS`, so BOTH trails reach the identical DP before step `N_STEPS`. Moreover, outside `F_trunc`, `d < L_cap`, so `v_tau + d > N_STEPS` is possible ONLY when `v_tau > N_STEPS - L_cap` (i.e. `tau > E_0 := E - K * L_cap = 336372239801433937451460509053306798080`!). The failure event therefore partitions exhaustively into:
   - **Same-Trail Rho-Cycle (`F_same_trail`, `tid_s == tid_tau`):** Let `B_{t-1}` (`F_{t-1}`-measurable) be the number of prior states on evaluation `t`'s own active trail. For `t <= tau`, every prior step is fresh, so `B_t` resets to `0` with prob `>= theta` and satisfies `E[1[tau >= t] * B_{t-1}] <= (1 - theta)/theta < L` by exact backward recurrence. Summing over `t = 1..E`: `Pr[F_same_trail] <= E * L / 2^256 = 1.428859e-05`.
   - **Active-Trail Hit in Final `L_cap` Steps (`F_active_late`, `tau > E_0` hitting one of the `K` active trails):** At each evaluation `t in (E_0, E]`, the `K` active trails hold `A_{t-1}` states (`F_{t-1}`-measurable, `E[A_{t-1}] <= K * L`). Summing over the `K * L_cap` final evaluations gives `Pr[F_active_late] <= (K * L_cap) * (K * L) / 2^256 = 2.956720e-06`.
   - **Completed-Trail Late-Tail Hit (`F_late_tail`, `tau > E_0` hitting an already-completed trail `j <= R_MAX` at forward distance `d > N_STEPS - v_tau`):** Because `{tau > E_0}` is `F_{E_0}`-measurable and `E_0 <= t - 1` for every `t in (E_0, E]`, conditioning on `F_{t-1}` and summing over `r = N_STEPS - v = 0 .. L_cap - 1` across `K` lanes gives `Pr[F_late_tail] <= (K / 2^256) * E[1[tau > E_0] * sum_{j=1}^{R_MAX} L_j * (L_j - 1) / 2]`. Conditioned on `{tau > E_0}`, `(y_1, ..., y_{E_0})` is a uniform ordered `E_0`-tuple of distinct elements of `{0,1}^256` avoiding the `|S| = MAX_TIDS` starting set (sampling without replacement): at every step `i <= E_0`, at least `D - R_MAX - MAX_TIDS` of the remaining `<= 2^256` elements are DPs (`D = theta * 2^256 >= 2^144`), so per-step DP probability is `>= theta_min := theta * (1 - (R_MAX + MAX_TIDS) / D) >= theta * (1 - 2^-126)`, and at every fresh step `t > E_0` before `tau`, `F(x_t)` is unconditioned uniform (`theta >= theta_min`). Hence every trail length `L_j` is stochastically dominated by `Geom(theta_min)`, yielding `E[L_j(L_j - 1)/2 | tau > E_0] <= (1 - theta_min) / theta_min^2 < L^2 * (1 + 2^-125)`. Multiplying by `Pr[tau > E_0] <= exp(-E_0 * (E_0 - 1) / (2 * 2^256)) = 0.61349989` gives `Pr[F_late_tail] <= 2.915273e-04`.
4. **Epoch-Granularity Truncation (`F_trunc`, `E_cut32`):** Every trail runs `>= L_min = 68416146841870666673564643433119744` (`>= 14.0000 * L`) steps before truncation, giving `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) = 2.494586e-05` and `Pr[E_cut32] <= 9.255e-74` (`mu_cut = 0.0616`).
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** Outside `E_m32 U E_cut32`, `N_DP <= N_DP^fresh + 31` and total restarts `<= N_DP^fresh + 62 < MAX_TIDS`. By the Supermartingale Lemma, `N_DP^fresh <=_st Bin(E, theta)` (`R_mean = 69279.87` vs `R_MAX - 62 = 71938`), yielding `Pr[F_ovf \ (E_m32 U E_cut32)] <= 1.354278e-22`.
6. **Stage-2 Cap Overflow (`F_s2`, Adaptive-Safe):** Because `s2_cnt <= sum_{all E evals} 1[S1(y)]` deterministically (each `if (hu_u != 0u)` increment corresponds to `>= 1` lane hitting `S1`), decomposing `s2_cnt = S2_fresh + S2_repeat` via the Supermartingale Lemma gives `S2_fresh <= 1.01 * E * 2^-14` and `S2_repeat <= 62 * L_cap * 2^-14 = 0.01253 * E * 2^-14 < 0.019 * E * 2^-14`, so `s2_cnt <= 1.03 * E * 2^-14 <= S2_CAP` except with probability `< 10^-99`.
7. **False 47-Bit Tag Collision (`F_tag`):** `tag47 = y[120..166]` is bit-disjoint from `DP(y)`, so `Pr[F_tag] <= C(R_MAX, 2) / 2^47 = 1.841701e-05`.
8. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39040214 - (1.428859e-05 + 2.956720e-06 + 2.915273e-04 + 2.494586e-05 + 1.354278e-22 + 1.841701e-05 + 2.165e-34 + 2.317e-26 + 9.255e-74) = 0.39005000 > 0.39`.

### 5.2 Cryptanalytic & Empirical Justification and Sensitivity Analysis for `H1-random-function-model`

- **Exact Exploratory Heuristic Statement (`H1-random-function-model`):** Standard exploratory random-function model for generic distinguished-point collision finding on `7`-round BLAKE3 (`r >= 4`): under a fresh uniform random 256-bit base seed `S_0`, `f(x) = blake3(B_0 || M_FIXED || x, rounds=7)` behaves indistinguishably from an independent uniform random function `F: {0,1}^256 -> {0,1}^256` with respect to DP walk statistics and the binary collision-success indicator `Y_f in {0,1}`, transferring the proved Section 5.1 ideal lower bound **`Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39005000`** (`0.000050` explicit probability slack above `0.39`) to **`Pr_{S_0}[Y_f = 1] >= 0.39`**.
- **Cryptanalytic Basis (`r = 7` Prefix Rounds):** Block 0 compresses `[B0_CTR_LO, B0_CTR_HI, 0..0]` through `7` full rounds (`CHUNK_START = 1`) into a diffused 256-bit `CV_1`. Block 1 (`CHUNK_END | ROOT = 10`) injects all 256 bits of `x` into `m[8..15]` in Round 0 diagonals (`G4..G7`), followed by `6` full ARX rounds (`>= 3`) plus the Davies-Meyer feedforward `v[0..7] ^ v[8..15]`. No structural collision, rotational distinguisher, integral distinguisher, or output bias is known for unkeyed `r >= 4`-round BLAKE3 compression outputs.
- **Direct Multi-Width Empirical Comparison of `Y_f` vs `Y_F` (`n = 12..28` Bits) & Full 256-Bit Diagnostics:**
  Across `14,848` un-amplified single-shot fixed-budget birthday DP walks (`E_n = 2^(n/2)`, `p ~ 0.393`) comparing real 2-block `7`-round BLAKE3 `f` against exact finite-domain birthday theory `P_exact(E_n, 2^n)` and an independent RFC 8439 ChaCha20-CTR CSPRNG control:

| Domain Width `n` | Fixed Budget `E_n` | Trials `N` | Real BLAKE3-7 `Y_f` (`p_hat`) | Exact Birthday `P_theory` | ChaCha20-CTR `Y_F` (`p_cc`) | `z` vs Theory | `z` vs ChaCha20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12` (`2^12`) | `64` | `4,096` | `1558/4096` (`0.3804`) | `0.3903` | `0.3840` | `-1.30` | `-0.34` |
| `16` (`2^16`) | `256` | `4,096` | `1635/4096` (`0.3992`) | `0.3927` | `0.3909` | `+0.85` | `+0.77` |
| `20` (`2^20`) | `1,024` | `4,096` | `1578/4096` (`0.3853`) | `0.3933` | `0.3899` | `-1.05` | `-0.43` |
| `24` (`2^24`) | `4,096` | `2,048` | `820/2048` (`0.4004`) | `0.3934` | `0.3979` | `+0.65` | `+0.16` |
| `28` (`2^28`) | `16,384` | `512` | `189/512` (`0.3691`) | `0.3935` | `0.3984` | `-1.13` | `-0.96` |

  On `100,000` full 256-bit evaluations (`10,000` single-bit-flip SAC trials): mean Hamming weight = **`128.0127`** (`z = +0.501`), 12-bit prefilter hits = **`22`** (expected `24.41`, `z = -0.489`), `tag47` max bit bias = **`0.00376`**, SAC mean flip rate = **`0.500120`** (max bit dev `0.01690`), and 2-step chain `f(f(x))` Hamming distance = **`128.0493`** (`z = +0.616`). Live organizer script `experiments/verify_b3_r7_k32.py` additionally runs `256` un-amplified `E_cal = 64` 12-bit walks (`P_exact = 0.390277`) and `256/256` distinct 128-byte 2-block DP-retrace collision trials. Scaled tests provide plausibility evidence only and do not prove full 256-bit `2^128`-step random-function behavior, which remains conditional on `H1-random-function-model`.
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

Compiled verbatim Appendix A (`b3_r7_k32_dp.c`, SHA-256 `0e1b4e08af635d675bd789752ba77a7960e6fc46f678e1a10ad812d2160c561f`) and Appendix B (`preproc_b0_r7.c`, SHA-256 `1345639e2d8ca6af34f56e79685af942dc329d519b8151624afa41f66fdbe8cd`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP, zero variable shifts, zero mul/div, sole undefined external symbol `independent_uniform_random256`.

| Toolchain / Architecture | `.text` (B) | `.data + .bss` (B) | Max Call-Graph Stack (B) | Safety Headroom (B) | **Total Peak RAM (B)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `arm64` `clang -Os` | `317,892` | `599,400` | `5,152` (conservative envelope) | `1,024` | **`923,468`** | `125,108` |
| `x86_64` `clang -Os -mno-sse -mno-sse2` | `379,633` | `598,480` | `5,152` (conservative envelope) | `1,024` | **`984,289`** | `64,287` |
| `x86_64` `gcc -Os -mno-sse -mno-sse2` | `441,889` | `598,592` | `5,152` (`-fstack-usage` exact) | `1,024` | **`1,046,657`** | `1,919` |

Per-function `gcc -fstack-usage` frames (non-recursive call graph, peak path `5,152` B; Appendix B `preproc_b0_r7.c` compiles to `2,170` B `<= 32 KiB`):

| Function | Frame Size | Kind |
| --- | ---: | --- |
| `advance_from_ckpt` | `216` B | `static` |
| `b3_compress_w32` | `56` B | `static` |
| `b3_r7_find_collision` | `2832` B | `dynamic,bounded` |
| `b3_step_k32` | `2320` B | `static` |
| `eq256` | `8` B | `static` |
| `f_w32` | `56` B | `static` |
| `finish_dp_restart` | `136` B | `static` |
| `retrace_pair` | `376` B | `static` |
| `sift_down_u64.constprop` | `8` B | `static` |
| `verify_2blk_collision` | `320` B | `static` |
| `walk_record_ckpts.constprop` | `160` B | `static` |
| `write_lane` | `24` B | `static` |

Verbatim build logs (`arm64` `size`/`nm -u` and `x86_64` `clang`/`gcc -fstack-usage` on extracted Appendix A & B):

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
317892	599400	0	0	917292	dff2c
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 379633	      0	 598480	 978113	  eecc1	b3_r7_v16_cl.o
CLANG_NM
                 U independent_uniform_random256
GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 441889	      0	 598592	1040481	  fe061	b3_r7_v16_gc.o
GCC_NM
                 U independent_uniform_random256
GCC_SU
b3_r7_k32_dp.c:151:13:b3_step_k32	2320	static
b3_r7_k32_dp.c:685:13:b3_compress_w32	56	static
b3_r7_k32_dp.c:721:13:f_w32	56	static
b3_r7_k32_dp.c:775:13:write_lane	24	static
b3_r7_k32_dp.c:843:19:eq256	8	static
b3_r7_k32_dp.c:985:12:verify_2blk_collision	320	static
b3_r7_k32_dp.c:804:20:sift_down_u64.constprop	8	static
b3_r7_k32_dp.c:886:13:advance_from_ckpt	216	static
b3_r7_k32_dp.c:998:12:finish_dp_restart	136	static
b3_r7_k32_dp.c:848:12:walk_record_ckpts.constprop	160	static
b3_r7_k32_dp.c:920:12:retrace_pair	376	static
b3_r7_k32_dp.c:1025:5:b3_r7_find_collision	2832	dynamic,bounded
PRE_SIZE
   text	   data	    bss	    dec	    hex	filename
   2090	      0	     80	   2170	    87a	preproc_b0_r7_v16_cl.o
```

## 7. Complete Gate-Ledger Anchor Table

Every category in `gate-ledger.json` cites the exact anchor line below. Every variable-index or packed C array/struct/ROM/output dereference in BOTH Appendix A and Appendix B is explicitly lowered and charged in **two separate, complementary ledger layers** (never assuming an addressed-memory primitive alone pays surrounding address or subword control):
1. **Aligned 256-Bit Word Access Layer (`addressed_memory_caps`, `address_bits = 15`, full `1,048,576`-byte / `2^15`-word domain):** Every read is charged via `load_unsigned(w, 15)` (`50,344,122` g) and every write or read-modify-write via `store(w, 15)` (`100,821,131` g >= `load_unsigned`, with `store(64,15) == store(32,15)`), bounding all aligned 256-bit word accesses across the entire `1 MiB` RAM (`0` raw `read`/`write` rows).
2. **Explicit Surrounding Address-Formation, Alignment, Lane-Selection & Subword Mask/Merge Circuit Layer (`neutral_caps: K = 6,375`, billed separately in `p0_pre_mem_ctrl`, `p1_mem_ctrl`, `p2a_out_mem_ctrl`, `p2c_mem_ctrl`, `p3_mem_ctrl`, `p4_mem_ctrl` at `24` listed non-memory old word-RAM primitives per addressed access):** For any `w`-bit (`w in {32, 64}`) element at base byte address `B`, index `idx`, and byte stride `S` (including 2D arrays `g_ckpt[slot][w]` and `PreCol opts[4][16]` with `S = 20 = 16 + 4`, row stride `320 = 256 + 64`):
   - *Byte-address formation:* `byte_addr = B + scaled_idx + field_off` uses fixed constant shifts (`0` g) plus `<= 4` `add-mod-2^256` (`1,274 <= K`).
   - *Aligned word index & in-word lane offset:* `word_idx = byte_addr >> 5` (fixed shift `0` g, strictly `< 2^15`), `word_idx_hi = word_idx + 1` (`1 add-mod-2^256`), `lane_bytes = byte_addr & 31` (`1 and256`), `lane_bits = lane_bytes << 3` (fixed shift `0` g), `inv_bits = 256 - lane_bits` (`1 subtract-mod-2^256`) -> `3` ops (`<= K`).
   - *Load lane-selection & cross-boundary merge:* `lo = w0 >> lane_bits`, `hi = w1 << inv_bits`, `val = (lo | hi) & elem_mask` -> `2` `variable-logical-shift256` (`6,137 <= K`) + `1 or256` + `1 and256` = `4` ops.
   - *Store subword mask generation & two-word read-modify-write merge:* `m_lo = elem_mask << lane_bits`, `m_hi = elem_mask >> inv_bits`, `v_lo = val << lane_bits`, `v_hi = val >> inv_bits`, `nm_lo = m_lo ^ ~0`, `nm_hi = m_hi ^ ~0`, `w0' = (w0 & nm_lo) | (v_lo & m_lo)`, `w1' = (w1 & nm_hi) | (v_hi & m_hi)`, plus cross-word boundary check (`1 unsigned-order256` + `1 conditional-branch256`) -> `4 variable-logical-shift256 + 2 xor256 + 4 and256 + 2 or256 + 1 unsigned-order256 + 1 conditional-branch256 = 14` ops (`<= K`). (Furthermore, every `uint32_t`/`PreCol` field is 4-byte aligned and every `uint64_t` is 8-byte aligned, so no access in Appendix A or B crosses a 32-byte/256-bit word boundary.)
   - Total worst-case surrounding non-memory old word-RAM primitives per addressed access: `4 + 3 + 14 = 21 <= 24`, charged at `24 * K` per access in every phase's dedicated `*_mem_ctrl` category.

All fixed-address reads and unconditional assignments to fixed global destinations (`b3_step_k32` on `g_s[0..255]` and `SAVE_SNAP` to `g_snap1..7`) use zero-gate wiring per `ADDRESSED_MEMORY.md`, and all runtime conditional branches are charged via `conditional-branch256 = 1532`:

- `ANCHOR:P0_PREPROC`: Appendix B deterministic preprocessor (`preproc_b0_r7.c`) exhaustive `ctr64 = 0 .. 68719476735` (`B_0 = [ctr_lo, ctr_hi, 0..0]`) over `M153 = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, fully charged unconditionally in Phase 0 (`preprocessing_log2 = 67.593520706719`): `p0_pre_ctr64_add`, `p0_pre_ctr64_cmp`, `p0_pre_add32`, `p0_pre_xor32`, `p0_pre_cmp32`, `p0_pre_sel32`, `p0_pre_branch`, all 32-bit C array/struct/ROM/output dereferences (`opts[4][16]`, `min_c[4]`, `P_IV[8]`, `P_M`, `P_CTR0_POS`, `P_CTR1_POS`, `m[16]`, `cv[8]`, `g_pre_out_*`; `< 6 KiB` RAM) charged via `p0_pre_mem_w` (`store(32, 15)` over full `1 MiB` aligned 256-bit word domain), AND their explicit surrounding address-formation, alignment, lane-selection, and subword mask/merge circuit charged separately via `p0_pre_mem_ctrl` (`24 * K` per access); `P_G`/`P_ROTR32` are preprocessor-macro expanded inline with compile-time indices, and fixed-amount rotations `P_ROTR32(x, 16/12/8/7)` are 0-gate wire permutations under `collision-gates-v3`.
- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(seed64)` (`0` g), unrolled `seed64 -> s0[0..7]`, zero-init and `32`-lane `write_lane` on `g_s[256]` (`p1_init_mem_gs` `16,640` `store(32, 15)`), `g_lane_tid/ep_lo/ep_hi` (`p1_init_lane_mem` `96` `store(64, 15)`), local `x[w]` loads inside `write_lane` (`p1_init_local_mem` `512` `load_unsigned(32, 15)`), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `17,248` accesses (`p1_mem_ctrl` `413,952` `K`), plus `p1_init_add32`, `p1_init_cmp32`, `p1_init_bit_sel`, `p1_init_ctrl`.
- `ANCHOR:P2A_STEP`: Hot inner-loop straight-line zero-copy `b3_step_k32()` operating directly on fixed global `g_s[256]` (`7873 AND + 161 OR + 36066 XOR = 44100` 32-lane gates/step across `N_STEPS = 10580048640636681212031705552422699008`, zero pointer args, compile-time literal indices only).
- `ANCHOR:P2A_S1`: Temporal `U = 8` batching across `N_BATCHES = 1322506080079585151503963194052837376` batches: `U * (d_1 - 1) = 104` Stage-1 `d_1 = 14` zero-bit ORs + `(U - 1)` `h_any` reduction ORs + `1` `slow = h_any | ep_flag` OR = `112` `or[32]` (`p2a_s1_or32`), `1` `not_equal[32]` (`p2a_slow_neq32`), and `1` `conditional-branch256` (`p2a_slow_branch`) per batch; `SAVE_SNAP(g_snap_u)` performs fixed-address reads and unconditional fixed-destination writes (`0` g wiring), and `oh >> 63` / `oh <<= 1` are compile-time constant shifts (`0` g).
- `ANCHOR:P2A_SUBEP`: 64-batch sub-epoch refill (`N_SUB_EP = 20664157501243517992249424907075584` executions): resets `oh = 1ULL` (`0` g), increments `sub_ep` (`p2a_sub_add32` `add[32]`), evaluates `h_any != 0u`, `ep_flag != 0u`, `sub_ep == SUB_EP_MAX` (`p2a_sub_eq32` `3 equal[32]`), and branches (`p2a_sub_branch` `3 conditional-branch256`).
- `ANCHOR:P2A_OUTER`: Outer `2^30`-step epoch boundary (`N_EPOCHS = 9853438139554747577786171392` executions): `g_lane_ep_lo/hi` (`p2a_out_mem_r64` `128` `load_unsigned(64, 15)` + `p2a_out_mem_w64` `64` `store(64, 15)` over full `1 MiB` domain), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `192` accesses/epoch (`p2a_out_mem_ctrl` `4,608` `K`/epoch), `100 add[64]`, `168 ucmp[64]`, `66 and[64]/or[64]`, and `104 conditional-branch256`.
- `ANCHOR:P2B_STAGE2`: Stage-2 full DP filter hard-capped at `S2_CAP = 21284082226280823532016907654287852`: entering `if (h_any != 0u)` has `restarted = 0u` so at least one `if (hu_u != 0u)` executes and increments `s2_cnt`, unconditionally bounding BOTH outer `h_any` entries (`<= S2_CAP + 1`) and total inner Stage-2 body executions (`<= S2_CAP`): `p2b_s2_mask_and32` (`7 and[32]`), `p2b_s2_slot_neq32` (`10 not_equal[32]`), `p2b_s2_slot_branch` (`10 conditional-branch256`), `p2b_s2_or32` (`99 or[32]`), `p2b_s2_and32` (`5 and[32]`), `p2b_s2_neq32` (`1`), `p2b_s2_cap_add64` (`2`), `p2b_s2_cap_cmp64` (`4`), `p2b_s2_cap_bit64` (`2`), and `p2b_s2_body_branch` (`2`).
- `ANCHOR:P2C_APPEND`: Packed `uint64_t` DP record append (`g_dp[R_MAX]`, `p2c_dp_write` `store(64, 15)`), lane restarts (`g_s[256]` `p2c_gs_rw` `store(32, 15)`; `g_snap1..7` tag loads `p2c_snap_read` `load_unsigned(32, 15)`; `g_lane_tid/ep` `p2c_tid_ep_rw` `store(64, 15)`; local `x[w]` `p2c_local_mem` `load_unsigned(32, 15)`), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `R_MAX + 630 * (MAX_TIDS + 1)` accesses (`p2c_mem_ctrl` `24 * K`/access), and bit-exact `<= U - 1` scalar `f_w32` per-lane catch-up steps (`<= 7 * (MAX_TIDS + 1)` calls explicitly charged in `p2c_add32`, `p2c_cmp32`, `p2c_bit_sel` [billing XORs at `select[32]=96 >= xor[32]=32`], `p2c_ctrl_branch`), all hard-capped at `MAX_TIDS = 74048` (billed at `MAX_TIDS + 1` for final cap-exit check).
- `ANCHOR:P3_HEAPSORT`: Non-recursive in-place `heapsort_u64(g_dp, dp_cnt)` + `sift_down_u64` + linear adjacent-tag scan over full `1 MiB` domain (`p3_heap_read` `<= 110 * R_MAX` `load_unsigned(64, 15)`, `p3_heap_write` `<= 74 * R_MAX` `store(64, 15)`, explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `184 * R_MAX` accesses in `p3_mem_ctrl` at `24 * K`/access, plus `p3_heap_add32`, `p3_heap_bit64`, `p3_heap_cmp64`, `p3_heap_branch`).
- `ANCHOR:P4_RETRACE`: R0-collapsed scalar `f_w32` checkpointed retrace (`<= 2 * L_cap` in `walk_record_ckpts` x 2 + `<= 10 * DELTA` in clamped `advance_from_ckpt` + `<= 4 * DELTA` in lockstep = `140573801714156135430839855510192128` calls to R0-collapsed `f_w32` with precomputed `K_V0[0..15]` and macro-expanded `G_W32` billed via `p4_w32_add32` `312/call` and `p4_w32_xor32` `216/call`, where compile-time constant rotations `ROTR32(x, 16/12/8/7)` are 0-gate fixed wire permutations under `collision-gates-v3` identical to `b3_step_k32`; `walk_record_ckpts` `2^30`-step inner epoch loop control and `is_dp_w32` billed via `p4_walk_isdp_bit`, `p4_walk_add32`, `p4_walk_cmp32`, `p4_walk_branch`; outer `2 * L_CAP_EP` epochs + Pass-2 `advance_from_ckpt`/binary-search/lockstep 128-bit control billed via `p4_ep_add64`, `p4_ep_ucmp64`, `p4_ep_bit64`, `p4_ep_branch`) + `g_ckpt[512][8]` (`p4_ckpt_mem` `4,608` `store(32, 15)`), local `step_lo/hi` (`p4_local_mem64` `1,024` `store(64, 15)`), output globals `g_col_xa/xb` (`p4_out_mem` `32` `store(32, 15)`, `p4_out_sel`), explicit surrounding address/alignment/lane-selection/mask-merge circuit for all `5,664` Phase-4 memory accesses (`p4_mem_ctrl` `135,936` `K`), and 3-call `verify_2blk_collision` (`target_compressions = 3`, `p4_verify_eq256`, `p4_verify_ctrl`).

## 8. Non-Circular Preprocessing & Reproducible Verification Experiment

- `experiments/verify_b3_r7_k32.py` (`experiment:b3-r7-k32-mask12`): Self-contained `python-message-pairs-v1` script verifying `B_0 = [B0_CTR_LO, B0_CTR_HI, 0..0] -> CV_1`, exact `44100`-gate `OptDAG` count, `1,024/1,024` `K = 32` bitsliced parity vs literal `r`-round 2-block BLAKE3, `64/64` `< 34` comparator parity, `32/32` strict injectivity, `heapsort_u64` load/store bounds, `256` un-amplified `E_cal = 64` 12-bit birthday calibration trials, `256/256` distinct 12-bit masked (`0xff0f`) 2-block DP-retrace collisions, and 256-bit local avalanche/bit-balance diagnostics.

## Appendix A: Verbatim Freestanding ISO C99 Solver (`b3_r7_k32_dp.c`)

```c
/* Clean-room freestanding ISO C99 BLAKE3 r=7 K=32 U=8 bitsliced DP collision solver (v16).
 * 2-block ordinary collision M(x) = B0 || B1(x), B0=[0x793915A0, 0x00000003, 0..0].
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define B3_ROUNDS    7u
#define BATCH_U      8u
#define B0_CTR_LO    0x793915A0u
#define B0_CTR_HI    0x00000003u
#define R_MAX        72000u
#define MAX_TIDS     74048u
#define DP_D0        111u
#define DP_CMP_BITS  6u
#define DP_T         34u
#define DP_D1        14u
#define SNAP_LEN     153u
#define SUB_EP_MAX   2097152u
#define N_EPOCHS_LO  0xDE2AB60000000000ULL
#define N_EPOCHS_HI  0x000000001FD692AFULL
#define S2_CAP_LO    0x0851EB851EB851ECULL
#define S2_CAP_HI    0x00041962E2CD9061ULL
#define LCAP_EP_LO   0xB4B4B4B400000000ULL
#define LCAP_EP_HI   0x000000000034B4B4ULL
#define DELTA_EP_LO  0xB4B4B4B4B4000000ULL
#define DELTA_EP_HI  0x00000000000034B4ULL
#define DELTA_LO     0x2D00000000000000ULL
#define DELTA_HI     0x00000D2D2D2D2D2DULL

static const uint32_t K_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t K_MF[8] = {
  0xC0000001u, 0x40000000u, 0xC0000001u, 0x40000000u,
  0x40000001u, 0x40000001u, 0x40000001u, 0x40000000u
};
static const uint32_t K_V0[16] = {
  0xA98E92B2u, 0x11D2CAE4u, 0xE6699E17u, 0xA630CDF8u,
  0xAC0A8908u, 0x4F227F7Eu, 0x203E21C0u, 0x62B18AC9u,
  0x7F36A800u, 0x7E400000u, 0x568D8000u, 0x84F09478u,
  0xAECFD27Du, 0xB71A6F28u, 0xDBD82FC2u, 0x027B1544u
};

static uint64_t g_dp[R_MAX];
static uint32_t g_ckpt[512][8];
uint32_t g_col_xa[8];
uint32_t g_col_xb[8];
static uint32_t g_s[256];
static uint32_t g_snap1[SNAP_LEN], g_snap2[SNAP_LEN], g_snap3[SNAP_LEN], g_snap4[SNAP_LEN], g_snap5[SNAP_LEN], g_snap6[SNAP_LEN], g_snap7[SNAP_LEN];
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

static void b3_step_k32(void) {
  uint32_t v[16][32];
  { uint32_t _cc;
    v[0][0]=(g_s + 0)[0]; v[0][1]=(g_s + 0)[1]; v[0][2]=(g_s + 0)[2]; v[0][3]=(g_s + 0)[3];
    _cc=(g_s + 0)[4]; v[0][4]=~(_cc);
    AC1(v[0],(g_s + 0),5); AC0(v[0],(g_s + 0),6); AC0(v[0],(g_s + 0),7); AC0(v[0],(g_s + 0),8); AC1(v[0],(g_s + 0),9); AC0(v[0],(g_s + 0),10);
    AC0(v[0],(g_s + 0),11); AC1(v[0],(g_s + 0),12); AC0(v[0],(g_s + 0),13); AC0(v[0],(g_s + 0),14); AC0(v[0],(g_s + 0),15); AC1(v[0],(g_s + 0),16);
    AC0(v[0],(g_s + 0),17); AC0(v[0],(g_s + 0),18); AC0(v[0],(g_s + 0),19); AC1(v[0],(g_s + 0),20); AC1(v[0],(g_s + 0),21); AC0(v[0],(g_s + 0),22);
    AC1(v[0],(g_s + 0),23); AC0(v[0],(g_s + 0),24); AC0(v[0],(g_s + 0),25); AC0(v[0],(g_s + 0),26); AC1(v[0],(g_s + 0),27); AC1(v[0],(g_s + 0),28);
    AC1(v[0],(g_s + 0),29); AC1(v[0],(g_s + 0),30);
    v[0][31]=~((g_s + 0)[31]^_cc);
  }
  v[15][0]=~v[0][16]; v[15][1]=~v[0][17]; v[15][2]=v[0][18]; v[15][3]=~v[0][19]; v[15][4]=~v[0][20]; v[15][5]=~v[0][21]; v[15][6]=~v[0][22]; v[15][7]=v[0][23];
  v[15][8]=v[0][24]; v[15][9]=~v[0][25]; v[15][10]=v[0][26]; v[15][11]=v[0][27]; v[15][12]=v[0][28]; v[15][13]=v[0][29]; v[15][14]=v[0][30]; v[15][15]=v[0][31];
  v[15][16]=v[0][0]; v[15][17]=v[0][1]; v[15][18]=~v[0][2]; v[15][19]=v[0][3]; v[15][20]=v[0][4]; v[15][21]=v[0][5]; v[15][22]=~v[0][6]; v[15][23]=v[0][7];
  v[15][24]=~v[0][8]; v[15][25]=v[0][9]; v[15][26]=~v[0][10]; v[15][27]=v[0][11]; v[15][28]=~v[0][12]; v[15][29]=v[0][13]; v[15][30]=v[0][14]; v[15][31]=v[0][15];
  { uint32_t _cc;
    v[10][0]=v[15][0]; v[10][1]=v[15][1]; v[10][2]=v[15][2]; v[10][3]=v[15][3]; v[10][4]=v[15][4]; v[10][5]=v[15][5]; v[10][6]=v[15][6]; v[10][7]=v[15][7]; v[10][8]=v[15][8]; v[10][9]=v[15][9]; v[10][10]=v[15][10]; v[10][11]=v[15][11]; v[10][12]=v[15][12]; v[10][13]=v[15][13]; v[10][14]=v[15][14];
    _cc=v[15][15]; v[10][15]=~(_cc);
    AC1(v[10],v[15],16); AC0(v[10],v[15],17); AC1(v[10],v[15],18); AC1(v[10],v[15],19); AC0(v[10],v[15],20); AC0(v[10],v[15],21);
    AC0(v[10],v[15],22); AC1(v[10],v[15],23); AC0(v[10],v[15],24); AC1(v[10],v[15],25); AC1(v[10],v[15],26); AC0(v[10],v[15],27);
    AC1(v[10],v[15],28); AC0(v[10],v[15],29); AC1(v[10],v[15],30);
    v[10][31]=v[15][31]^_cc;
  }
  v[5][0]=~v[10][12]; v[5][1]=~v[10][13]; v[5][2]=~v[10][14]; v[5][3]=v[10][15]; v[5][4]=v[10][16]; v[5][5]=~v[10][17]; v[5][6]=v[10][18]; v[5][7]=v[10][19];
  v[5][8]=v[10][20]; v[5][9]=~v[10][21]; v[5][10]=v[10][22]; v[5][11]=v[10][23]; v[5][12]=~v[10][24]; v[5][13]=~v[10][25]; v[5][14]=~v[10][26]; v[5][15]=~v[10][27];
  v[5][16]=v[10][28]; v[5][17]=v[10][29]; v[5][18]=~v[10][30]; v[5][19]=v[10][31]; v[5][20]=v[10][0]; v[5][21]=~v[10][1]; v[5][22]=~v[10][2]; v[5][23]=~v[10][3];
  v[5][24]=~v[10][4]; v[5][25]=~v[10][5]; v[5][26]=~v[10][6]; v[5][27]=v[10][7]; v[5][28]=~v[10][8]; v[5][29]=~v[10][9]; v[5][30]=~v[10][10]; v[5][31]=~v[10][11];
  ADD3_276R(v[0],0,v[5],0,(g_s+32));
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],8);
  XOR_INP(v[5],0,v[10],0);
  { uint32_t _cc;
    v[1][0]=(g_s + 64)[0]; v[1][1]=(g_s + 64)[1];
    _cc=(g_s + 64)[2]; v[1][2]=~(_cc);
    AC0(v[1],(g_s + 64),3); AC0(v[1],(g_s + 64),4); AC1(v[1],(g_s + 64),5); AC0(v[1],(g_s + 64),6); AC1(v[1],(g_s + 64),7); AC0(v[1],(g_s + 64),8);
    AC0(v[1],(g_s + 64),9); AC1(v[1],(g_s + 64),10); AC1(v[1],(g_s + 64),11); AC0(v[1],(g_s + 64),12); AC1(v[1],(g_s + 64),13); AC1(v[1],(g_s + 64),14);
    AC1(v[1],(g_s + 64),15); AC0(v[1],(g_s + 64),16); AC0(v[1],(g_s + 64),17); AC0(v[1],(g_s + 64),18); AC0(v[1],(g_s + 64),19); AC1(v[1],(g_s + 64),20);
    AC0(v[1],(g_s + 64),21); AC0(v[1],(g_s + 64),22); AC0(v[1],(g_s + 64),23); AC0(v[1],(g_s + 64),24); AC1(v[1],(g_s + 64),25); AC0(v[1],(g_s + 64),26);
    AC0(v[1],(g_s + 64),27); AC1(v[1],(g_s + 64),28); AC1(v[1],(g_s + 64),29); AC0(v[1],(g_s + 64),30);
    v[1][31]=(g_s + 64)[31]^_cc;
  }
  v[12][0]=~v[1][16]; v[12][1]=~v[1][17]; v[12][2]=~v[1][18]; v[12][3]=~v[1][19]; v[12][4]=v[1][20]; v[12][5]=v[1][21]; v[12][6]=~v[1][22]; v[12][7]=~v[1][23];
  v[12][8]=v[1][24]; v[12][9]=~v[1][25]; v[12][10]=~v[1][26]; v[12][11]=~v[1][27]; v[12][12]=v[1][28]; v[12][13]=~v[1][29]; v[12][14]=v[1][30]; v[12][15]=~v[1][31];
  v[12][16]=~v[1][0]; v[12][17]=v[1][1]; v[12][18]=~v[1][2]; v[12][19]=~v[1][3]; v[12][20]=~v[1][4]; v[12][21]=~v[1][5]; v[12][22]=~v[1][6]; v[12][23]=v[1][7];
  v[12][24]=v[1][8]; v[12][25]=~v[1][9]; v[12][26]=v[1][10]; v[12][27]=v[1][11]; v[12][28]=~v[1][12]; v[12][29]=v[1][13]; v[12][30]=~v[1][14]; v[12][31]=~v[1][15];
  { uint32_t _cc;
    v[11][0]=v[12][0]; v[11][1]=v[12][1]; v[11][2]=v[12][2];
    _cc=v[12][3]; v[11][3]=~(_cc);
    AC1(v[11],v[12],4); AC1(v[11],v[12],5); AC1(v[11],v[12],6); AC0(v[11],v[12],7); AC0(v[11],v[12],8); AC0(v[11],v[12],9);
    AC1(v[11],v[12],10); AC0(v[11],v[12],11); AC1(v[11],v[12],12); AC0(v[11],v[12],13); AC0(v[11],v[12],14); AC1(v[11],v[12],15);
    AC0(v[11],v[12],16); AC0(v[11],v[12],17); AC0(v[11],v[12],18); AC0(v[11],v[12],19); AC1(v[11],v[12],20); AC1(v[11],v[12],21);
    AC1(v[11],v[12],22); AC1(v[11],v[12],23); AC0(v[11],v[12],24); AC0(v[11],v[12],25); AC1(v[11],v[12],26); AC0(v[11],v[12],27);
    AC0(v[11],v[12],28); AC0(v[11],v[12],29); AC0(v[11],v[12],30);
    v[11][31]=~(v[12][31]^_cc);
  }
  v[6][0]=v[11][12]; v[6][1]=~v[11][13]; v[6][2]=v[11][14]; v[6][3]=v[11][15]; v[6][4]=v[11][16]; v[6][5]=~v[11][17]; v[6][6]=~v[11][18]; v[6][7]=~v[11][19];
  v[6][8]=~v[11][20]; v[6][9]=~v[11][21]; v[6][10]=v[11][22]; v[6][11]=v[11][23]; v[6][12]=v[11][24]; v[6][13]=v[11][25]; v[6][14]=v[11][26]; v[6][15]=v[11][27];
  v[6][16]=v[11][28]; v[6][17]=~v[11][29]; v[6][18]=v[11][30]; v[6][19]=v[11][31]; v[6][20]=v[11][0]; v[6][21]=v[11][1]; v[6][22]=v[11][2]; v[6][23]=v[11][3];
  v[6][24]=v[11][4]; v[6][25]=v[11][5]; v[6][26]=~v[11][6]; v[6][27]=~v[11][7]; v[6][28]=~v[11][8]; v[6][29]=v[11][9]; v[6][30]=v[11][10]; v[6][31]=v[11][11];
  ADD3_276R(v[1],0,v[6],0,(g_s+96));
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],8);
  XOR_INP(v[6],0,v[11],0);
  { uint32_t _cc;
    v[2][0]=(g_s + 128)[0]; v[2][1]=(g_s + 128)[1]; v[2][2]=(g_s + 128)[2]; v[2][3]=(g_s + 128)[3]; v[2][4]=(g_s + 128)[4];
    _cc=(g_s + 128)[5]; v[2][5]=~(_cc);
    AC1(v[2],(g_s + 128),6); AC1(v[2],(g_s + 128),7); AC0(v[2],(g_s + 128),8); AC0(v[2],(g_s + 128),9); AC0(v[2],(g_s + 128),10); AC1(v[2],(g_s + 128),11);
    AC0(v[2],(g_s + 128),12); AC1(v[2],(g_s + 128),13); AC0(v[2],(g_s + 128),14); AC0(v[2],(g_s + 128),15); AC1(v[2],(g_s + 128),16); AC1(v[2],(g_s + 128),17);
    AC0(v[2],(g_s + 128),18); AC1(v[2],(g_s + 128),19); AC1(v[2],(g_s + 128),20); AC0(v[2],(g_s + 128),21); AC0(v[2],(g_s + 128),22); AC0(v[2],(g_s + 128),23);
    AC1(v[2],(g_s + 128),24); AC0(v[2],(g_s + 128),25); AC0(v[2],(g_s + 128),26); AC1(v[2],(g_s + 128),27); AC0(v[2],(g_s + 128),28); AC0(v[2],(g_s + 128),29);
    AC1(v[2],(g_s + 128),30);
    v[2][31]=(g_s + 128)[31]^_cc;
  }
  v[13][0]=v[2][16]; v[13][1]=~v[2][17]; v[13][2]=v[2][18]; v[13][3]=~v[2][19]; v[13][4]=~v[2][20]; v[13][5]=v[2][21]; v[13][6]=v[2][22]; v[13][7]=v[2][23];
  v[13][8]=~v[2][24]; v[13][9]=~v[2][25]; v[13][10]=~v[2][26]; v[13][11]=v[2][27]; v[13][12]=~v[2][28]; v[13][13]=~v[2][29]; v[13][14]=v[2][30]; v[13][15]=~v[2][31];
  v[13][16]=v[2][0]; v[13][17]=v[2][1]; v[13][18]=v[2][2]; v[13][19]=~v[2][3]; v[13][20]=v[2][4]; v[13][21]=~v[2][5]; v[13][22]=v[2][6]; v[13][23]=v[2][7];
  v[13][24]=~v[2][8]; v[13][25]=~v[2][9]; v[13][26]=~v[2][10]; v[13][27]=~v[2][11]; v[13][28]=v[2][12]; v[13][29]=~v[2][13]; v[13][30]=~v[2][14]; v[13][31]=v[2][15];
  { uint32_t _cc;
    v[8][0]=v[13][0]; v[8][1]=v[13][1]; v[8][2]=v[13][2]; v[8][3]=v[13][3]; v[8][4]=v[13][4]; v[8][5]=v[13][5]; v[8][6]=v[13][6]; v[8][7]=v[13][7]; v[8][8]=v[13][8]; v[8][9]=v[13][9]; v[8][10]=v[13][10];
    _cc=v[13][11]; v[8][11]=~(_cc);
    AC0(v[8],v[13],12); AC1(v[8],v[13],13); AC0(v[8],v[13],14); AC1(v[8],v[13],15); AC0(v[8],v[13],16); AC1(v[8],v[13],17);
    AC1(v[8],v[13],18); AC0(v[8],v[13],19); AC1(v[8],v[13],20); AC1(v[8],v[13],21); AC0(v[8],v[13],22); AC0(v[8],v[13],23);
    AC1(v[8],v[13],24); AC1(v[8],v[13],25); AC1(v[8],v[13],26); AC1(v[8],v[13],27); AC1(v[8],v[13],28); AC1(v[8],v[13],29);
    AC1(v[8],v[13],30);
    v[8][31]=v[13][31]^_cc;
  }
  v[7][0]=v[8][12]; v[7][1]=v[8][13]; v[7][2]=v[8][14]; v[7][3]=~v[8][15]; v[7][4]=~v[8][16]; v[7][5]=v[8][17]; v[7][6]=v[8][18]; v[7][7]=v[8][19];
  v[7][8]=~v[8][20]; v[7][9]=~v[8][21]; v[7][10]=v[8][22]; v[7][11]=~v[8][23]; v[7][12]=v[8][24]; v[7][13]=~v[8][25]; v[7][14]=v[8][26]; v[7][15]=v[8][27];
  v[7][16]=v[8][28]; v[7][17]=~v[8][29]; v[7][18]=~v[8][30]; v[7][19]=v[8][31]; v[7][20]=~v[8][0]; v[7][21]=v[8][1]; v[7][22]=v[8][2]; v[7][23]=~v[8][3];
  v[7][24]=v[8][4]; v[7][25]=v[8][5]; v[7][26]=~v[8][6]; v[7][27]=~v[8][7]; v[7][28]=v[8][8]; v[7][29]=~v[8][9]; v[7][30]=v[8][10]; v[7][31]=~v[8][11];
  ADD3_276R(v[2],0,v[7],0,(g_s+160));
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],8);
  XOR_INP(v[7],0,v[8],0);
  { uint32_t _cc;
    v[3][0]=(g_s + 192)[0]; v[3][1]=(g_s + 192)[1]; v[3][2]=(g_s + 192)[2]; v[3][3]=(g_s + 192)[3]; v[3][4]=(g_s + 192)[4]; v[3][5]=(g_s + 192)[5]; v[3][6]=(g_s + 192)[6]; v[3][7]=(g_s + 192)[7];
    _cc=(g_s + 192)[8]; v[3][8]=~(_cc);
    AC1(v[3],(g_s + 192),9); AC1(v[3],(g_s + 192),10); AC0(v[3],(g_s + 192),11); AC1(v[3],(g_s + 192),12); AC0(v[3],(g_s + 192),13); AC1(v[3],(g_s + 192),14);
    AC0(v[3],(g_s + 192),15); AC1(v[3],(g_s + 192),16); AC1(v[3],(g_s + 192),17); AC0(v[3],(g_s + 192),18); AC1(v[3],(g_s + 192),19); AC1(v[3],(g_s + 192),20);
    AC1(v[3],(g_s + 192),21); AC0(v[3],(g_s + 192),22); AC0(v[3],(g_s + 192),23); AC0(v[3],(g_s + 192),24); AC1(v[3],(g_s + 192),25); AC0(v[3],(g_s + 192),26);
    AC0(v[3],(g_s + 192),27); AC1(v[3],(g_s + 192),28); AC0(v[3],(g_s + 192),29); AC1(v[3],(g_s + 192),30);
    v[3][31]=(g_s + 192)[31]^_cc;
  }
  v[14][0]=v[3][16]; v[14][1]=v[3][17]; v[14][2]=v[3][18]; v[14][3]=~v[3][19]; v[14][4]=~v[3][20]; v[14][5]=v[3][21]; v[14][6]=~v[3][22]; v[14][7]=~v[3][23];
  v[14][8]=~v[3][24]; v[14][9]=~v[3][25]; v[14][10]=v[3][26]; v[14][11]=~v[3][27]; v[14][12]=~v[3][28]; v[14][13]=v[3][29]; v[14][14]=~v[3][30]; v[14][15]=~v[3][31];
  v[14][16]=v[3][0]; v[14][17]=~v[3][1]; v[14][18]=v[3][2]; v[14][19]=v[3][3]; v[14][20]=v[3][4]; v[14][21]=v[3][5]; v[14][22]=~v[3][6]; v[14][23]=~v[3][7];
  v[14][24]=~v[3][8]; v[14][25]=~v[3][9]; v[14][26]=~v[3][10]; v[14][27]=~v[3][11]; v[14][28]=v[3][12]; v[14][29]=~v[3][13]; v[14][30]=v[3][14]; v[14][31]=v[3][15];
  { uint32_t _cc;
    v[9][0]=v[14][0]; v[9][1]=v[14][1]; v[9][2]=v[14][2]; v[9][3]=v[14][3]; v[9][4]=v[14][4]; v[9][5]=v[14][5]; v[9][6]=v[14][6]; v[9][7]=v[14][7]; v[9][8]=v[14][8]; v[9][9]=v[14][9]; v[9][10]=v[14][10]; v[9][11]=v[14][11]; v[9][12]=v[14][12]; v[9][13]=v[14][13]; v[9][14]=v[14][14]; v[9][15]=v[14][15]; v[9][16]=v[14][16]; v[9][17]=v[14][17]; v[9][18]=v[14][18]; v[9][19]=v[14][19]; v[9][20]=v[14][20]; v[9][21]=v[14][21];
    _cc=v[14][22]; v[9][22]=~(_cc);
    AC0(v[9],v[14],23); AC0(v[9],v[14],24); AC1(v[9],v[14],25); AC1(v[9],v[14],26); AC1(v[9],v[14],27); AC1(v[9],v[14],28);
    AC1(v[9],v[14],29); AC1(v[9],v[14],30);
    v[9][31]=v[14][31]^_cc;
  }
  v[4][0]=v[9][12]; v[4][1]=v[9][13]; v[4][2]=v[9][14]; v[4][3]=~v[9][15]; v[4][4]=v[9][16]; v[4][5]=~v[9][17]; v[4][6]=v[9][18]; v[4][7]=~v[9][19];
  v[4][8]=v[9][20]; v[4][9]=v[9][21]; v[4][10]=v[9][22]; v[4][11]=v[9][23]; v[4][12]=v[9][24]; v[4][13]=v[9][25]; v[4][14]=~v[9][26]; v[4][15]=~v[9][27];
  v[4][16]=v[9][28]; v[4][17]=~v[9][29]; v[4][18]=v[9][30]; v[4][19]=~v[9][31]; v[4][20]=v[9][0]; v[4][21]=v[9][1]; v[4][22]=v[9][2]; v[4][23]=~v[9][3];
  v[4][24]=v[9][4]; v[4][25]=v[9][5]; v[4][26]=v[9][6]; v[4][27]=v[9][7]; v[4][28]=~v[9][8]; v[4][29]=v[9][9]; v[4][30]=v[9][10]; v[4][31]=~v[9][11];
  ADD3_276R(v[3],0,v[4],0,(g_s+224));
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],8);
  XOR_INP(v[4],0,v[9],0);
  ADD3_153R(v[0],0,v[4],7,HA1,INV);
  XOR_INP(v[12],8,v[0],0);
  ADD2_154R(v[8],0,v[12],24);
  XOR_INP(v[4],7,v[8],0);
  ADD3_153R(v[0],0,v[4],19,HA1,ID);
  XOR_INP(v[12],24,v[0],0);
  ADD2_154R(v[8],0,v[12],0);
  XOR_INP(v[4],19,v[8],0);
  ADD3_153R(v[1],0,v[5],7,HA,ID);
  XOR_INP(v[13],8,v[1],0);
  ADD2_154R(v[9],0,v[13],24);
  XOR_INP(v[5],7,v[9],0);
  ADD3_276R(v[1],0,v[5],19,(g_s+64));
  XOR_INP(v[13],24,v[1],0);
  ADD2_154R(v[9],0,v[13],0);
  XOR_INP(v[5],19,v[9],0);
  ADD3_153R(v[2],0,v[6],7,HA,ID);
  XOR_INP(v[14],8,v[2],0);
  ADD2_154R(v[10],0,v[14],24);
  XOR_INP(v[6],7,v[10],0);
  ADD3_153R(v[2],0,v[6],19,HA1,INV);
  XOR_INP(v[14],24,v[2],0);
  ADD2_154R(v[10],0,v[14],0);
  XOR_INP(v[6],19,v[10],0);
  ADD3_153R(v[3],0,v[7],7,HA1,ID);
  XOR_INP(v[15],8,v[3],0);
  ADD2_154R(v[11],0,v[15],24);
  XOR_INP(v[7],7,v[11],0);
  ADD3_276R(v[3],0,v[7],19,(g_s+160));
  XOR_INP(v[15],24,v[3],0);
  ADD2_154R(v[11],0,v[15],0);
  XOR_INP(v[7],19,v[11],0);
  ADD3_153R(v[0],0,v[5],26,HA,ID);
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],16);
  XOR_INP(v[5],26,v[10],0);
  ADD3_276R(v[0],0,v[5],6,(g_s+96));
  XOR_INP(v[15],16,v[0],0);
  ADD2_154R(v[10],0,v[15],24);
  XOR_INP(v[5],6,v[10],0);
  ADD3_276R(v[1],0,v[6],26,(g_s+128));
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],16);
  XOR_INP(v[6],26,v[11],0);
  ADD3_153R(v[1],0,v[6],6,HA1,ID);
  XOR_INP(v[12],16,v[1],0);
  ADD2_154R(v[11],0,v[12],24);
  XOR_INP(v[6],6,v[11],0);
  ADD3_276R(v[2],0,v[7],26,(g_s+32));
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],16);
  XOR_INP(v[7],26,v[8],0);
  ADD3_276R(v[2],0,v[7],6,(g_s+192));
  XOR_INP(v[13],16,v[2],0);
  ADD2_154R(v[8],0,v[13],24);
  XOR_INP(v[7],6,v[8],0);
  ADD3_276R(v[3],0,v[4],26,(g_s+224));
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],16);
  XOR_INP(v[4],26,v[9],0);
  ADD3_276R(v[3],0,v[4],6,(g_s+0));
  XOR_INP(v[14],16,v[3],0);
  ADD2_154R(v[9],0,v[14],24);
  XOR_INP(v[4],6,v[9],0);
  ADD3_153R(v[0],0,v[4],13,HA,ID);
  XOR_INP(v[12],24,v[0],0);
  ADD2_154R(v[8],0,v[12],8);
  XOR_INP(v[4],13,v[8],0);
  ADD3_153R(v[0],0,v[4],25,HA1,ID);
  XOR_INP(v[12],8,v[0],0);
  ADD2_154R(v[8],0,v[12],16);
  XOR_INP(v[4],25,v[8],0);
  ADD3_276R(v[1],0,v[5],13,(g_s+64));
  XOR_INP(v[13],24,v[1],0);
  ADD2_154R(v[9],0,v[13],8);
  XOR_INP(v[5],13,v[9],0);
  ADD3_276R(v[1],0,v[5],25,(g_s+128));
  XOR_INP(v[13],8,v[1],0);
  ADD2_154R(v[9],0,v[13],16);
  XOR_INP(v[5],25,v[9],0);
  ADD3_276R(v[2],0,v[6],13,(g_s+160));
  XOR_INP(v[14],24,v[2],0);
  ADD2_154R(v[10],0,v[14],8);
  XOR_INP(v[6],13,v[10],0);
  ADD3_153R(v[2],0,v[6],25,HA1,INV);
  XOR_INP(v[14],8,v[2],0);
  ADD2_154R(v[10],0,v[14],16);
  XOR_INP(v[6],25,v[10],0);
  ADD3_153R(v[3],0,v[7],13,HA,ID);
  XOR_INP(v[15],24,v[3],0);
  ADD2_154R(v[11],0,v[15],8);
  XOR_INP(v[7],13,v[11],0);
  ADD3_276R(v[3],0,v[7],25,(g_s+192));
  XOR_INP(v[15],8,v[3],0);
  ADD2_154R(v[11],0,v[15],16);
  XOR_INP(v[7],25,v[11],0);
  ADD3_153R(v[0],0,v[5],0,HA1,ID);
  XOR_INP(v[15],16,v[0],0);
  ADD2_154R(v[10],0,v[15],0);
  XOR_INP(v[5],0,v[10],0);
  ADD3_153R(v[0],0,v[5],12,HA1,ID);
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],8);
  XOR_INP(v[5],12,v[10],0);
  ADD3_276R(v[1],0,v[6],0,(g_s+32));
  XOR_INP(v[12],16,v[1],0);
  ADD2_154R(v[11],0,v[12],0);
  XOR_INP(v[6],0,v[11],0);
  ADD3_153R(v[1],0,v[6],12,HA1,INV);
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],8);
  XOR_INP(v[6],12,v[11],0);
  ADD3_276R(v[2],0,v[7],0,(g_s+96));
  XOR_INP(v[13],16,v[2],0);
  ADD2_154R(v[8],0,v[13],0);
  XOR_INP(v[7],0,v[8],0);
  ADD3_276R(v[2],0,v[7],12,(g_s+224));
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],8);
  XOR_INP(v[7],12,v[8],0);
  ADD3_276R(v[3],0,v[4],0,(g_s+0));
  XOR_INP(v[14],16,v[3],0);
  ADD2_154R(v[9],0,v[14],0);
  XOR_INP(v[4],0,v[9],0);
  ADD3_153R(v[3],0,v[4],12,HA,ID);
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],8);
  XOR_INP(v[4],12,v[9],0);
  ADD3_276R(v[0],0,v[4],19,(g_s+64));
  XOR_INP(v[12],8,v[0],0);
  ADD2_154R(v[8],0,v[12],24);
  XOR_INP(v[4],19,v[8],0);
  ADD3_153R(v[0],0,v[4],31,HA,ID);
  XOR_INP(v[12],24,v[0],0);
  ADD2_154R(v[8],0,v[12],0);
  XOR_INP(v[4],31,v[8],0);
  ADD3_276R(v[1],0,v[5],19,(g_s+128));
  XOR_INP(v[13],8,v[1],0);
  ADD2_154R(v[9],0,v[13],24);
  XOR_INP(v[5],19,v[9],0);
  ADD3_276R(v[1],0,v[5],31,(g_s+32));
  XOR_INP(v[13],24,v[1],0);
  ADD2_154R(v[9],0,v[13],0);
  XOR_INP(v[5],31,v[9],0);
  ADD3_276R(v[2],0,v[6],19,(g_s+192));
  XOR_INP(v[14],8,v[2],0);
  ADD2_154R(v[10],0,v[14],24);
  XOR_INP(v[6],19,v[10],0);
  ADD3_153R(v[2],0,v[6],31,HA,ID);
  XOR_INP(v[14],24,v[2],0);
  ADD2_154R(v[10],0,v[14],0);
  XOR_INP(v[6],31,v[10],0);
  ADD3_276R(v[3],0,v[7],19,(g_s+160));
  XOR_INP(v[15],8,v[3],0);
  ADD2_154R(v[11],0,v[15],24);
  XOR_INP(v[7],19,v[11],0);
  ADD3_276R(v[3],0,v[7],31,(g_s+224));
  XOR_INP(v[15],24,v[3],0);
  ADD2_154R(v[11],0,v[15],0);
  XOR_INP(v[7],31,v[11],0);
  ADD3_153R(v[0],0,v[5],6,HA1,ID);
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],16);
  XOR_INP(v[5],6,v[10],0);
  ADD3_153R(v[0],0,v[5],18,HA1,INV);
  XOR_INP(v[15],16,v[0],0);
  ADD2_154R(v[10],0,v[15],24);
  XOR_INP(v[5],18,v[10],0);
  ADD3_276R(v[1],0,v[6],6,(g_s+96));
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],16);
  XOR_INP(v[6],6,v[11],0);
  ADD3_153R(v[1],0,v[6],18,HA1,INV);
  XOR_INP(v[12],16,v[1],0);
  ADD2_154R(v[11],0,v[12],24);
  XOR_INP(v[6],18,v[11],0);
  ADD3_153R(v[2],0,v[7],6,HA1,ID);
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],16);
  XOR_INP(v[7],6,v[8],0);
  ADD3_276R(v[2],0,v[7],18,(g_s+0));
  XOR_INP(v[13],16,v[2],0);
  ADD2_154R(v[8],0,v[13],24);
  XOR_INP(v[7],18,v[8],0);
  ADD3_153R(v[3],0,v[4],6,HA,ID);
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],16);
  XOR_INP(v[4],6,v[9],0);
  ADD3_153R(v[3],0,v[4],18,HA1,ID);
  XOR_INP(v[14],16,v[3],0);
  ADD2_154R(v[9],0,v[14],24);
  XOR_INP(v[4],18,v[9],0);
  ADD3_276R(v[0],0,v[4],25,(g_s+128));
  XOR_INP(v[12],24,v[0],0);
  ADD2_154R(v[8],0,v[12],8);
  XOR_INP(v[4],25,v[8],0);
  ADD3_276R(v[0],0,v[4],5,(g_s+160));
  XOR_INP(v[12],8,v[0],0);
  ADD2_154R(v[8],0,v[12],16);
  XOR_INP(v[4],5,v[8],0);
  ADD3_276R(v[1],0,v[5],25,(g_s+32));
  XOR_INP(v[13],24,v[1],0);
  ADD2_154R(v[9],0,v[13],8);
  XOR_INP(v[5],25,v[9],0);
  ADD3_276R(v[1],0,v[5],5,(g_s+96));
  XOR_INP(v[13],8,v[1],0);
  ADD2_154R(v[9],0,v[13],16);
  XOR_INP(v[5],5,v[9],0);
  ADD3_276R(v[2],0,v[6],25,(g_s+224));
  XOR_INP(v[14],24,v[2],0);
  ADD2_154R(v[10],0,v[14],8);
  XOR_INP(v[6],25,v[10],0);
  ADD3_276R(v[2],0,v[6],5,(g_s+64));
  XOR_INP(v[14],8,v[2],0);
  ADD2_154R(v[10],0,v[14],16);
  XOR_INP(v[6],5,v[10],0);
  ADD3_276R(v[3],0,v[7],25,(g_s+192));
  XOR_INP(v[15],24,v[3],0);
  ADD2_154R(v[11],0,v[15],8);
  XOR_INP(v[7],25,v[11],0);
  ADD3_276R(v[3],0,v[7],5,(g_s+0));
  XOR_INP(v[15],8,v[3],0);
  ADD2_154R(v[11],0,v[15],16);
  XOR_INP(v[7],5,v[11],0);
  ADD3_153R(v[0],0,v[5],12,HA,ID);
  XOR_INP(v[15],16,v[0],0);
  ADD2_154R(v[10],0,v[15],0);
  XOR_INP(v[5],12,v[10],0);
  ADD3_153R(v[0],0,v[5],24,HA1,INV);
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],8);
  XOR_INP(v[5],24,v[10],0);
  ADD3_153R(v[1],0,v[6],12,HA1,ID);
  XOR_INP(v[12],16,v[1],0);
  ADD2_154R(v[11],0,v[12],0);
  XOR_INP(v[6],12,v[11],0);
  ADD3_153R(v[1],0,v[6],24,HA,ID);
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],8);
  XOR_INP(v[6],24,v[11],0);
  ADD3_153R(v[2],0,v[7],12,HA1,INV);
  XOR_INP(v[13],16,v[2],0);
  ADD2_154R(v[8],0,v[13],0);
  XOR_INP(v[7],12,v[8],0);
  ADD3_153R(v[2],0,v[7],24,HA,ID);
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],8);
  XOR_INP(v[7],24,v[8],0);
  ADD3_153R(v[3],0,v[4],12,HA1,ID);
  XOR_INP(v[14],16,v[3],0);
  ADD2_154R(v[9],0,v[14],0);
  XOR_INP(v[4],12,v[9],0);
  ADD3_153R(v[3],0,v[4],24,HA1,ID);
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],8);
  XOR_INP(v[4],24,v[9],0);
  ADD3_276R(v[0],0,v[4],31,(g_s+32));
  XOR_INP(v[12],8,v[0],0);
  ADD2_154R(v[8],0,v[12],24);
  XOR_INP(v[4],31,v[8],0);
  ADD3_276R(v[0],0,v[4],11,(g_s+192));
  XOR_INP(v[12],24,v[0],0);
  ADD2_154R(v[8],0,v[12],0);
  XOR_INP(v[4],11,v[8],0);
  ADD3_276R(v[1],0,v[5],31,(g_s+96));
  XOR_INP(v[13],8,v[1],0);
  ADD2_154R(v[9],0,v[13],24);
  XOR_INP(v[5],31,v[9],0);
  ADD3_153R(v[1],0,v[5],11,HA1,ID);
  XOR_INP(v[13],24,v[1],0);
  ADD2_154R(v[9],0,v[13],0);
  XOR_INP(v[5],11,v[9],0);
  ADD3_276R(v[2],0,v[6],31,(g_s+0));
  XOR_INP(v[14],8,v[2],0);
  ADD2_154R(v[10],0,v[14],24);
  XOR_INP(v[6],31,v[10],0);
  ADD3_276R(v[2],0,v[6],11,(g_s+128));
  XOR_INP(v[14],24,v[2],0);
  ADD2_154R(v[10],0,v[14],0);
  XOR_INP(v[6],11,v[10],0);
  ADD3_276R(v[3],0,v[7],31,(g_s+224));
  XOR_INP(v[15],8,v[3],0);
  ADD2_154R(v[11],0,v[15],24);
  XOR_INP(v[7],31,v[11],0);
  ADD3_153R(v[3],0,v[7],11,HA,ID);
  XOR_INP(v[15],24,v[3],0);
  ADD2_154R(v[11],0,v[15],0);
  XOR_INP(v[7],11,v[11],0);
  ADD3_276R(v[0],0,v[5],18,(g_s+160));
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],16);
  XOR_INP(v[5],18,v[10],0);
  ADD3_153R(v[0],0,v[5],30,HA,ID);
  XOR_INP(v[15],16,v[0],0);
  ADD2_154R(v[10],0,v[15],24);
  XOR_INP(v[5],30,v[10],0);
  ADD3_153R(v[1],0,v[6],18,HA1,INV);
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],16);
  XOR_INP(v[6],18,v[11],0);
  ADD3_276R(v[1],0,v[6],30,(g_s+64));
  XOR_INP(v[12],16,v[1],0);
  ADD2_154R(v[11],0,v[12],24);
  XOR_INP(v[6],30,v[11],0);
  ADD3_153R(v[2],0,v[7],18,HA1,INV);
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],16);
  XOR_INP(v[7],18,v[8],0);
  ADD3_153R(v[2],0,v[7],30,HA1,ID);
  XOR_INP(v[13],16,v[2],0);
  ADD2_154R(v[8],0,v[13],24);
  XOR_INP(v[7],30,v[8],0);
  ADD3_153R(v[3],0,v[4],18,HA1,ID);
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],16);
  XOR_INP(v[4],18,v[9],0);
  ADD3_153R(v[3],0,v[4],30,HA,ID);
  XOR_INP(v[14],16,v[3],0);
  ADD2_154R(v[9],0,v[14],24);
  XOR_INP(v[4],30,v[9],0);
  ADD3_276R(v[0],0,v[4],5,(g_s+96));
  XOR_INP(v[12],24,v[0],0);
  ADD2_154R(v[8],0,v[12],8);
  XOR_INP(v[4],5,v[8],0);
  ADD3_276R(v[0],0,v[4],17,(g_s+224));
  XOR_INP(v[12],8,v[0],0);
  ADD2_154R(v[8],0,v[12],16);
  XOR_INP(v[4],17,v[8],0);
  ADD3_153R(v[1],0,v[5],5,HA1,ID);
  XOR_INP(v[13],24,v[1],0);
  ADD2_154R(v[9],0,v[13],8);
  XOR_INP(v[5],5,v[9],0);
  ADD3_153R(v[1],0,v[5],17,HA1,INV);
  XOR_INP(v[13],8,v[1],0);
  ADD2_154R(v[9],0,v[13],16);
  XOR_INP(v[5],17,v[9],0);
  ADD3_153R(v[2],0,v[6],5,HA,ID);
  XOR_INP(v[14],24,v[2],0);
  ADD2_154R(v[10],0,v[14],8);
  XOR_INP(v[6],5,v[10],0);
  ADD3_276R(v[2],0,v[6],17,(g_s+32));
  XOR_INP(v[14],8,v[2],0);
  ADD2_154R(v[10],0,v[14],16);
  XOR_INP(v[6],17,v[10],0);
  ADD3_276R(v[3],0,v[7],5,(g_s+0));
  XOR_INP(v[15],24,v[3],0);
  ADD2_154R(v[11],0,v[15],8);
  XOR_INP(v[7],5,v[11],0);
  ADD3_153R(v[3],0,v[7],17,HA1,ID);
  XOR_INP(v[15],8,v[3],0);
  ADD2_154R(v[11],0,v[15],16);
  XOR_INP(v[7],17,v[11],0);
  ADD3_276R(v[0],0,v[5],24,(g_s+192));
  XOR_INP(v[15],16,v[0],0);
  ADD2_154R(v[10],0,v[15],0);
  XOR_INP(v[5],24,v[10],0);
  ADD3_276R(v[0],0,v[5],4,(g_s+64));
  XOR_INP(v[15],0,v[0],0);
  ADD2_154R(v[10],0,v[15],8);
  XOR_INP(v[5],4,v[10],0);
  ADD3_153R(v[1],0,v[6],24,HA1,INV);
  XOR_INP(v[12],16,v[1],0);
  ADD2_154R(v[11],0,v[12],0);
  XOR_INP(v[6],24,v[11],0);
  ADD3_276R(v[1],0,v[6],4,(g_s+128));
  XOR_INP(v[12],0,v[1],0);
  ADD2_154R(v[11],0,v[12],8);
  XOR_INP(v[6],4,v[11],0);
  ADD3_153R(v[2],0,v[7],24,HA,ID);
  XOR_INP(v[13],16,v[2],0);
  ADD2_154R(v[8],0,v[13],0);
  XOR_INP(v[7],24,v[8],0);
  ADD3_153R(v[2],0,v[7],4,HA1,ID);
  XOR_INP(v[13],0,v[2],0);
  ADD2_154R(v[8],0,v[13],8);
  XOR_INP(v[7],4,v[8],0);
  ADD3_153R(v[3],0,v[4],24,HA,ID);
  XOR_INP(v[14],16,v[3],0);
  ADD2_154R(v[9],0,v[14],0);
  XOR_INP(v[4],24,v[9],0);
  ADD3_276R(v[3],0,v[4],4,(g_s+160));
  XOR_INP(v[14],0,v[3],0);
  ADD2_154R(v[9],0,v[14],8);
  XOR_INP(v[4],4,v[9],0);
  XORW32R((g_s+0),v[0],0,v[8],0);
  XORW32R((g_s+32),v[1],0,v[9],0);
  XORW32R((g_s+64),v[2],0,v[10],0);
  XORW32R((g_s+96),v[3],0,v[11],0);
  XORW32R((g_s+128),v[4],11,v[12],8);
  XORW32R((g_s+160),v[5],11,v[13],8);
  XORW32R((g_s+192),v[6],11,v[14],8);
  XORW32R((g_s+224),v[7],11,v[15],8);
}

#define SCPY1(D,k) (D)[k]=g_s[(k)+DP_D1]
#define SCPY4(D,k) SCPY1(D,k); SCPY1(D,(k)+1); SCPY1(D,(k)+2); SCPY1(D,(k)+3)
#define SCPY8(D,k) SCPY4(D,k); SCPY4(D,(k)+4)
#define SAVE_SNAP(D) do { \
  SCPY8(D,0); SCPY8(D,8); SCPY8(D,16); SCPY8(D,24); SCPY8(D,32); SCPY8(D,40); SCPY8(D,48); SCPY8(D,56); \
  SCPY8(D,64); SCPY8(D,72); SCPY8(D,80); SCPY8(D,88); SCPY8(D,96); SCPY8(D,104); SCPY8(D,112); SCPY8(D,120); \
  SCPY8(D,128); SCPY8(D,136); SCPY8(D,144); SCPY1(D,152); \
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
  G_W32(v,0,4, 8,12,m[12],m[13]); G_W32(v,1,5, 9,13,m[9],m[11]);
  G_W32(v,2,6,10,14,m[15],m[10]); G_W32(v,3,7,11,15,m[14],m[8]);
  G_W32(v,0,5,10,15,m[7],m[2]); G_W32(v,1,6,11,12,m[5],m[3]);
  G_W32(v,2,7, 8,13,m[0],m[1]); G_W32(v,3,4, 9,14,m[6],m[4]);
  G_W32(v,0,4, 8,12,m[9],m[14]); G_W32(v,1,5, 9,13,m[11],m[5]);
  G_W32(v,2,6,10,14,m[8],m[12]); G_W32(v,3,7,11,15,m[15],m[1]);
  G_W32(v,0,5,10,15,m[13],m[3]); G_W32(v,1,6,11,12,m[0],m[10]);
  G_W32(v,2,7, 8,13,m[2],m[6]); G_W32(v,3,4, 9,14,m[4],m[7]);
  G_W32(v,0,4, 8,12,m[11],m[15]); G_W32(v,1,5, 9,13,m[5],m[0]);
  G_W32(v,2,6,10,14,m[1],m[9]); G_W32(v,3,7,11,15,m[8],m[6]);
  G_W32(v,0,5,10,15,m[14],m[10]); G_W32(v,1,6,11,12,m[2],m[12]);
  G_W32(v,2,7, 8,13,m[3],m[4]); G_W32(v,3,4, 9,14,m[7],m[13]);
  out[0]=v[0]^v[8]; out[1]=v[1]^v[9]; out[2]=v[2]^v[10]; out[3]=v[3]^v[11];
  out[4]=v[4]^v[12]; out[5]=v[5]^v[13]; out[6]=v[6]^v[14]; out[7]=v[7]^v[15];
}

static void f_w32(const uint32_t x[8], uint32_t out[8]) {
  uint32_t v[16] = {
    K_V0[0],K_V0[1],K_V0[2],K_V0[3],K_V0[4],K_V0[5],K_V0[6],K_V0[7],
    K_V0[8],K_V0[9],K_V0[10],K_V0[11],K_V0[12],K_V0[13],K_V0[14],K_V0[15]
  };
  uint32_t m[16] = {
    K_MF[0],K_MF[1],K_MF[2],K_MF[3],K_MF[4],K_MF[5],K_MF[6],K_MF[7],
    x[0],x[1],x[2],x[3],x[4],x[5],x[6],x[7]
  };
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
  G_W32(v,0,4, 8,12,m[12],m[13]); G_W32(v,1,5, 9,13,m[9],m[11]);
  G_W32(v,2,6,10,14,m[15],m[10]); G_W32(v,3,7,11,15,m[14],m[8]);
  G_W32(v,0,5,10,15,m[7],m[2]); G_W32(v,1,6,11,12,m[5],m[3]);
  G_W32(v,2,7, 8,13,m[0],m[1]); G_W32(v,3,4, 9,14,m[6],m[4]);
  G_W32(v,0,4, 8,12,m[9],m[14]); G_W32(v,1,5, 9,13,m[11],m[5]);
  G_W32(v,2,6,10,14,m[8],m[12]); G_W32(v,3,7,11,15,m[15],m[1]);
  G_W32(v,0,5,10,15,m[13],m[3]); G_W32(v,1,6,11,12,m[0],m[10]);
  G_W32(v,2,7, 8,13,m[2],m[6]); G_W32(v,3,4, 9,14,m[4],m[7]);
  G_W32(v,0,4, 8,12,m[11],m[15]); G_W32(v,1,5, 9,13,m[5],m[0]);
  G_W32(v,2,6,10,14,m[1],m[9]); G_W32(v,3,7,11,15,m[8],m[6]);
  G_W32(v,0,5,10,15,m[14],m[10]); G_W32(v,1,6,11,12,m[2],m[12]);
  G_W32(v,2,7, 8,13,m[3],m[4]); G_W32(v,3,4, 9,14,m[7],m[13]);
  out[0]=v[0]^v[8]; out[1]=v[1]^v[9]; out[2]=v[2]^v[10]; out[3]=v[3]^v[11];
  out[4]=v[4]^v[12]; out[5]=v[5]^v[13]; out[6]=v[6]^v[14]; out[7]=v[7]^v[15];
}

static inline int is_dp_w32(const uint32_t y[8]) {
  uint32_t z = y[0] | y[1] | y[2] | (y[3] & 0x7FFFu);
  uint32_t t = (y[3] >> 15) & 0x3Fu;
  return (z == 0u) & (t < DP_T);
}

static inline uint64_t tag47_w32(const uint32_t y[8]) {
  return ((uint64_t)(y[5] & 0x7Fu) << 40) | ((uint64_t)y[4] << 8) | (uint64_t)(y[3] >> 24);
}

static inline void start_state_w32(const uint32_t s0[8], uint32_t tid, uint32_t x[8]) {
  x[0]=s0[0]^tid; x[1]=s0[1]; x[2]=s0[2]; x[3]=s0[3];
  x[4]=s0[4]; x[5]=s0[5]; x[6]=s0[6]; x[7]=s0[7];
}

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
  g_ckpt[base_slot][0]=cur[0]; g_ckpt[base_slot][1]=cur[1]; g_ckpt[base_slot][2]=cur[2]; g_ckpt[base_slot][3]=cur[3];
  g_ckpt[base_slot][4]=cur[4]; g_ckpt[base_slot][5]=cur[5]; g_ckpt[base_slot][6]=cur[6]; g_ckpt[base_slot][7]=cur[7];
  uint32_t ck_idx = 1u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t dep_lo = 0ULL, dep_hi = 0ULL;
  while (!u128_ge(ep_lo, ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
    for (uint32_t st = 1u; st <= 1073741824u; st++) {
      f_w32(cur, nxt);
      cur[0]=nxt[0]; cur[1]=nxt[1]; cur[2]=nxt[2]; cur[3]=nxt[3]; cur[4]=nxt[4]; cur[5]=nxt[5]; cur[6]=nxt[6]; cur[7]=nxt[7];
      if (is_dp_w32(cur)) {
        uint64_t base_lo = ep_lo << 30;
        uint64_t base_hi = (ep_hi << 30) | (ep_lo >> 34);
        uint64_t slo = base_lo + (uint64_t)st;
        uint64_t shi = base_hi + (uint64_t)(slo < base_lo);
        *len_lo = slo; *len_hi = shi;
        dp_out[0]=cur[0]; dp_out[1]=cur[1]; dp_out[2]=cur[2]; dp_out[3]=cur[3]; dp_out[4]=cur[4]; dp_out[5]=cur[5]; dp_out[6]=cur[6]; dp_out[7]=cur[7];
        return 1;
      }
    }
    u128_inc(&ep_lo, &ep_hi);
    u128_inc(&dep_lo, &dep_hi);
    if (u128_ge(dep_lo, dep_hi, DELTA_EP_LO, DELTA_EP_HI)) {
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
    if (u128_ge(tlo, thi, nlo, nhi)) { clo = nlo; chi = nhi; c |= bit; }
    bit >>= 1;
  }
  if (c > 255u) c = 255u;
  uint32_t slot = base_slot + c;
  out[0]=g_ckpt[slot][0]; out[1]=g_ckpt[slot][1]; out[2]=g_ckpt[slot][2]; out[3]=g_ckpt[slot][3];
  out[4]=g_ckpt[slot][4]; out[5]=g_ckpt[slot][5]; out[6]=g_ckpt[slot][6]; out[7]=g_ckpt[slot][7];
  uint64_t rlo, rhi;
  u128_sub(tlo, thi, clo, chi, &rlo, &rhi);
  if (u128_ge(rlo, rhi, DELTA_LO, DELTA_HI)) { rlo = DELTA_LO; rhi = DELTA_HI; }
  uint64_t ilo = 0ULL, ihi = 0ULL;
  uint32_t nxt[8];
  while (!u128_ge(ilo, ihi, rlo, rhi)) {
    f_w32(out, nxt);
    out[0]=nxt[0]; out[1]=nxt[1]; out[2]=nxt[2]; out[3]=nxt[3]; out[4]=nxt[4]; out[5]=nxt[5]; out[6]=nxt[6]; out[7]=nxt[7];
    u128_inc(&ilo, &ihi);
  }
}

static int retrace_pair(const uint32_t s0[8], uint32_t tid_a, uint32_t tid_b) {
  uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
  uint32_t dpa[8], dpb[8];
  if (!walk_record_ckpts(s0, tid_a, 0u,   &la_lo, &la_hi, dpa)) return 0;
  if (!walk_record_ckpts(s0, tid_b, 256u, &lb_lo, &lb_hi, dpb)) return 0;
  if (!eq256(dpa, dpb)) return 0;
  uint32_t base_a = 0u, base_b = 256u;
  if (!u128_ge(la_lo, la_hi, lb_lo, lb_hi)) {
    uint64_t t1=la_lo, t2=la_hi; la_lo=lb_lo; la_hi=lb_hi; lb_lo=t1; lb_hi=t2;
    base_a = 256u; base_b = 0u;
  }
  uint64_t dlo, dhi;
  u128_sub(la_lo, la_hi, lb_lo, lb_hi, &dlo, &dhi);
  uint32_t lo_c = 0u, hi_c = 255u;
  uint64_t hi_lo = lb_lo, hi_hi = lb_hi;
  uint32_t xa[8], xb[8], na[8], nb[8];
  advance_from_ckpt(base_a, dlo, dhi, xa);
  xb[0]=g_ckpt[base_b][0]; xb[1]=g_ckpt[base_b][1]; xb[2]=g_ckpt[base_b][2]; xb[3]=g_ckpt[base_b][3];
  xb[4]=g_ckpt[base_b][4]; xb[5]=g_ckpt[base_b][5]; xb[6]=g_ckpt[base_b][6]; xb[7]=g_ckpt[base_b][7];
  if (eq256(xa, xb)) return 0;
  for (uint32_t it = 0u; it < 8u; it++) {
    uint32_t mid = (lo_c + hi_c) >> 1;
    uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
    uint32_t mv = mid;
    for (uint32_t b = 0u; b < 8u; b++) {
      if (mv & 1u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
      uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
    }
    if (u128_ge(mlo, mhi, hi_lo, hi_hi)) { hi_c = mid; continue; }
    uint64_t alo = dlo + mlo, ahi = dhi + mhi + (uint64_t)(alo < dlo);
    advance_from_ckpt(base_a, alo, ahi, na);
    uint32_t mslot = base_b + mid;
    nb[0]=g_ckpt[mslot][0]; nb[1]=g_ckpt[mslot][1]; nb[2]=g_ckpt[mslot][2]; nb[3]=g_ckpt[mslot][3];
    nb[4]=g_ckpt[mslot][4]; nb[5]=g_ckpt[mslot][5]; nb[6]=g_ckpt[mslot][6]; nb[7]=g_ckpt[mslot][7];
    if (eq256(na, nb)) { hi_c = mid; } else { lo_c = mid; }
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
  while (!u128_ge(ilo, ihi, lim_lo, lim_hi)) {
    f_w32(xa, na);
    f_w32(xb, nb);
    if (eq256(na, nb)) {
      if (eq256(xa, xb)) return 0;
      g_col_xa[0]=xa[0]; g_col_xa[1]=xa[1]; g_col_xa[2]=xa[2]; g_col_xa[3]=xa[3]; g_col_xa[4]=xa[4]; g_col_xa[5]=xa[5]; g_col_xa[6]=xa[6]; g_col_xa[7]=xa[7];
      g_col_xb[0]=xb[0]; g_col_xb[1]=xb[1]; g_col_xb[2]=xb[2]; g_col_xb[3]=xb[3]; g_col_xb[4]=xb[4]; g_col_xb[5]=xb[5]; g_col_xb[6]=xb[6]; g_col_xb[7]=xb[7];
      return 1;
    }
    xa[0]=na[0]; xa[1]=na[1]; xa[2]=na[2]; xa[3]=na[3]; xa[4]=na[4]; xa[5]=na[5]; xa[6]=na[6]; xa[7]=na[7];
    xb[0]=nb[0]; xb[1]=nb[1]; xb[2]=nb[2]; xb[3]=nb[3]; xb[4]=nb[4]; xb[5]=nb[5]; xb[6]=nb[6]; xb[7]=nb[7];
    u128_inc(&ilo, &ihi);
  }
  return 0;
}

static int verify_2blk_collision(void) {
  const uint32_t *xa = g_col_xa, *xb = g_col_xb;
  if (eq256(xa, xb)) return 0;
  uint32_t b0[16] = { B0_CTR_LO,B0_CTR_HI,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u };
  uint32_t cv1[8], ha[8], hb[8];
  b3_compress_w32(K_IV, b0, 1u, cv1);
  uint32_t ma[16] = { K_MF[0],K_MF[1],K_MF[2],K_MF[3],K_MF[4],K_MF[5],K_MF[6],K_MF[7], xa[0],xa[1],xa[2],xa[3],xa[4],xa[5],xa[6],xa[7] };
  uint32_t mb[16] = { K_MF[0],K_MF[1],K_MF[2],K_MF[3],K_MF[4],K_MF[5],K_MF[6],K_MF[7], xb[0],xb[1],xb[2],xb[3],xb[4],xb[5],xb[6],xb[7] };
  b3_compress_w32(cv1, ma, 10u, ha);
  b3_compress_w32(cv1, mb, 10u, hb);
  return eq256(ha, hb);
}

static int finish_dp_restart(const uint32_t s0[8], uint32_t lane, uint32_t lbit, uint64_t tag,
                             uint32_t rem_steps, uint32_t *dp_cnt, uint32_t *next_tid, uint32_t *restarted) {
  if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
  g_dp[(*dp_cnt)++] = (tag << 17) | (uint64_t)(g_lane_tid[lane] & 0x1FFFFu);
  *restarted |= lbit;
  g_lane_tid[lane] = *next_tid;
  g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
  uint32_t xnew[8], xtmp[8];
  start_state_w32(s0, *next_tid, xnew);
  (*next_tid)++;
  for (uint32_t cs = 0u; cs < rem_steps; cs++) {
    f_w32(xnew, xtmp);
    xnew[0]=xtmp[0]; xnew[1]=xtmp[1]; xnew[2]=xtmp[2]; xnew[3]=xtmp[3];
    xnew[4]=xtmp[4]; xnew[5]=xtmp[5]; xnew[6]=xtmp[6]; xnew[7]=xtmp[7];
    if (is_dp_w32(xnew)) {
      if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
      g_dp[(*dp_cnt)++] = (tag47_w32(xnew) << 17) | (uint64_t)(g_lane_tid[lane] & 0x1FFFFu);
      g_lane_tid[lane] = *next_tid;
      g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
      start_state_w32(s0, *next_tid, xnew);
      (*next_tid)++;
    }
  }
  write_lane(lbit, xnew);
  return 1;
}

int b3_r7_find_collision(void) {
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
    start_state_w32(s0, next_tid, x0);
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
    b3_step_k32();
    SAVE_SNAP(g_snap1);
    uint32_t h1 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    SAVE_SNAP(g_snap2);
    uint32_t h2 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    SAVE_SNAP(g_snap3);
    uint32_t h3 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    SAVE_SNAP(g_snap4);
    uint32_t h4 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    SAVE_SNAP(g_snap5);
    uint32_t h5 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    SAVE_SNAP(g_snap6);
    uint32_t h6 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    SAVE_SNAP(g_snap7);
    uint32_t h7 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    b3_step_k32();
    uint32_t h8 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]|g_s[13]);
    uint32_t h_any = h1|h2|h3|h4|h5|h6|h7|h8;
    uint32_t ep_flag = (uint32_t)(oh >> 63);
    oh <<= 1;
    uint32_t slow = h_any | ep_flag;
    if (slow != 0u) {
      if (h_any != 0u) {
        uint32_t restarted = 0u;
        uint32_t hu1 = h1;
        if (hu1 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap1[0]|g_snap1[1]|g_snap1[2]|g_snap1[3]|g_snap1[4]|g_snap1[5]|g_snap1[6]|g_snap1[7]|g_snap1[8]|g_snap1[9];
          acc2 |= g_snap1[10]|g_snap1[11]|g_snap1[12]|g_snap1[13]|g_snap1[14]|g_snap1[15]|g_snap1[16]|g_snap1[17]|g_snap1[18]|g_snap1[19];
          acc2 |= g_snap1[20]|g_snap1[21]|g_snap1[22]|g_snap1[23]|g_snap1[24]|g_snap1[25]|g_snap1[26]|g_snap1[27]|g_snap1[28]|g_snap1[29];
          acc2 |= g_snap1[30]|g_snap1[31]|g_snap1[32]|g_snap1[33]|g_snap1[34]|g_snap1[35]|g_snap1[36]|g_snap1[37]|g_snap1[38]|g_snap1[39];
          acc2 |= g_snap1[40]|g_snap1[41]|g_snap1[42]|g_snap1[43]|g_snap1[44]|g_snap1[45]|g_snap1[46]|g_snap1[47]|g_snap1[48]|g_snap1[49];
          acc2 |= g_snap1[50]|g_snap1[51]|g_snap1[52]|g_snap1[53]|g_snap1[54]|g_snap1[55]|g_snap1[56]|g_snap1[57]|g_snap1[58]|g_snap1[59];
          acc2 |= g_snap1[60]|g_snap1[61]|g_snap1[62]|g_snap1[63]|g_snap1[64]|g_snap1[65]|g_snap1[66]|g_snap1[67]|g_snap1[68]|g_snap1[69];
          acc2 |= g_snap1[70]|g_snap1[71]|g_snap1[72]|g_snap1[73]|g_snap1[74]|g_snap1[75]|g_snap1[76]|g_snap1[77]|g_snap1[78]|g_snap1[79];
          acc2 |= g_snap1[80]|g_snap1[81]|g_snap1[82]|g_snap1[83]|g_snap1[84]|g_snap1[85]|g_snap1[86]|g_snap1[87]|g_snap1[88]|g_snap1[89];
          acc2 |= g_snap1[90]|g_snap1[91]|g_snap1[92]|g_snap1[93]|g_snap1[94]|g_snap1[95]|g_snap1[96];
          uint32_t lt = 0u;
          lt = (~g_snap1[98]) | lt;
          lt = (~g_snap1[99]) & lt;
          lt = (~g_snap1[100]) & lt;
          lt = (~g_snap1[101]) & lt;
          lt = (~g_snap1[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu1;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap1[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 7u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu2 = h2 & (~restarted);
        if (hu2 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap2[0]|g_snap2[1]|g_snap2[2]|g_snap2[3]|g_snap2[4]|g_snap2[5]|g_snap2[6]|g_snap2[7]|g_snap2[8]|g_snap2[9];
          acc2 |= g_snap2[10]|g_snap2[11]|g_snap2[12]|g_snap2[13]|g_snap2[14]|g_snap2[15]|g_snap2[16]|g_snap2[17]|g_snap2[18]|g_snap2[19];
          acc2 |= g_snap2[20]|g_snap2[21]|g_snap2[22]|g_snap2[23]|g_snap2[24]|g_snap2[25]|g_snap2[26]|g_snap2[27]|g_snap2[28]|g_snap2[29];
          acc2 |= g_snap2[30]|g_snap2[31]|g_snap2[32]|g_snap2[33]|g_snap2[34]|g_snap2[35]|g_snap2[36]|g_snap2[37]|g_snap2[38]|g_snap2[39];
          acc2 |= g_snap2[40]|g_snap2[41]|g_snap2[42]|g_snap2[43]|g_snap2[44]|g_snap2[45]|g_snap2[46]|g_snap2[47]|g_snap2[48]|g_snap2[49];
          acc2 |= g_snap2[50]|g_snap2[51]|g_snap2[52]|g_snap2[53]|g_snap2[54]|g_snap2[55]|g_snap2[56]|g_snap2[57]|g_snap2[58]|g_snap2[59];
          acc2 |= g_snap2[60]|g_snap2[61]|g_snap2[62]|g_snap2[63]|g_snap2[64]|g_snap2[65]|g_snap2[66]|g_snap2[67]|g_snap2[68]|g_snap2[69];
          acc2 |= g_snap2[70]|g_snap2[71]|g_snap2[72]|g_snap2[73]|g_snap2[74]|g_snap2[75]|g_snap2[76]|g_snap2[77]|g_snap2[78]|g_snap2[79];
          acc2 |= g_snap2[80]|g_snap2[81]|g_snap2[82]|g_snap2[83]|g_snap2[84]|g_snap2[85]|g_snap2[86]|g_snap2[87]|g_snap2[88]|g_snap2[89];
          acc2 |= g_snap2[90]|g_snap2[91]|g_snap2[92]|g_snap2[93]|g_snap2[94]|g_snap2[95]|g_snap2[96];
          uint32_t lt = 0u;
          lt = (~g_snap2[98]) | lt;
          lt = (~g_snap2[99]) & lt;
          lt = (~g_snap2[100]) & lt;
          lt = (~g_snap2[101]) & lt;
          lt = (~g_snap2[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu2;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap2[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 6u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu3 = h3 & (~restarted);
        if (hu3 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap3[0]|g_snap3[1]|g_snap3[2]|g_snap3[3]|g_snap3[4]|g_snap3[5]|g_snap3[6]|g_snap3[7]|g_snap3[8]|g_snap3[9];
          acc2 |= g_snap3[10]|g_snap3[11]|g_snap3[12]|g_snap3[13]|g_snap3[14]|g_snap3[15]|g_snap3[16]|g_snap3[17]|g_snap3[18]|g_snap3[19];
          acc2 |= g_snap3[20]|g_snap3[21]|g_snap3[22]|g_snap3[23]|g_snap3[24]|g_snap3[25]|g_snap3[26]|g_snap3[27]|g_snap3[28]|g_snap3[29];
          acc2 |= g_snap3[30]|g_snap3[31]|g_snap3[32]|g_snap3[33]|g_snap3[34]|g_snap3[35]|g_snap3[36]|g_snap3[37]|g_snap3[38]|g_snap3[39];
          acc2 |= g_snap3[40]|g_snap3[41]|g_snap3[42]|g_snap3[43]|g_snap3[44]|g_snap3[45]|g_snap3[46]|g_snap3[47]|g_snap3[48]|g_snap3[49];
          acc2 |= g_snap3[50]|g_snap3[51]|g_snap3[52]|g_snap3[53]|g_snap3[54]|g_snap3[55]|g_snap3[56]|g_snap3[57]|g_snap3[58]|g_snap3[59];
          acc2 |= g_snap3[60]|g_snap3[61]|g_snap3[62]|g_snap3[63]|g_snap3[64]|g_snap3[65]|g_snap3[66]|g_snap3[67]|g_snap3[68]|g_snap3[69];
          acc2 |= g_snap3[70]|g_snap3[71]|g_snap3[72]|g_snap3[73]|g_snap3[74]|g_snap3[75]|g_snap3[76]|g_snap3[77]|g_snap3[78]|g_snap3[79];
          acc2 |= g_snap3[80]|g_snap3[81]|g_snap3[82]|g_snap3[83]|g_snap3[84]|g_snap3[85]|g_snap3[86]|g_snap3[87]|g_snap3[88]|g_snap3[89];
          acc2 |= g_snap3[90]|g_snap3[91]|g_snap3[92]|g_snap3[93]|g_snap3[94]|g_snap3[95]|g_snap3[96];
          uint32_t lt = 0u;
          lt = (~g_snap3[98]) | lt;
          lt = (~g_snap3[99]) & lt;
          lt = (~g_snap3[100]) & lt;
          lt = (~g_snap3[101]) & lt;
          lt = (~g_snap3[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu3;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap3[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 5u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu4 = h4 & (~restarted);
        if (hu4 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap4[0]|g_snap4[1]|g_snap4[2]|g_snap4[3]|g_snap4[4]|g_snap4[5]|g_snap4[6]|g_snap4[7]|g_snap4[8]|g_snap4[9];
          acc2 |= g_snap4[10]|g_snap4[11]|g_snap4[12]|g_snap4[13]|g_snap4[14]|g_snap4[15]|g_snap4[16]|g_snap4[17]|g_snap4[18]|g_snap4[19];
          acc2 |= g_snap4[20]|g_snap4[21]|g_snap4[22]|g_snap4[23]|g_snap4[24]|g_snap4[25]|g_snap4[26]|g_snap4[27]|g_snap4[28]|g_snap4[29];
          acc2 |= g_snap4[30]|g_snap4[31]|g_snap4[32]|g_snap4[33]|g_snap4[34]|g_snap4[35]|g_snap4[36]|g_snap4[37]|g_snap4[38]|g_snap4[39];
          acc2 |= g_snap4[40]|g_snap4[41]|g_snap4[42]|g_snap4[43]|g_snap4[44]|g_snap4[45]|g_snap4[46]|g_snap4[47]|g_snap4[48]|g_snap4[49];
          acc2 |= g_snap4[50]|g_snap4[51]|g_snap4[52]|g_snap4[53]|g_snap4[54]|g_snap4[55]|g_snap4[56]|g_snap4[57]|g_snap4[58]|g_snap4[59];
          acc2 |= g_snap4[60]|g_snap4[61]|g_snap4[62]|g_snap4[63]|g_snap4[64]|g_snap4[65]|g_snap4[66]|g_snap4[67]|g_snap4[68]|g_snap4[69];
          acc2 |= g_snap4[70]|g_snap4[71]|g_snap4[72]|g_snap4[73]|g_snap4[74]|g_snap4[75]|g_snap4[76]|g_snap4[77]|g_snap4[78]|g_snap4[79];
          acc2 |= g_snap4[80]|g_snap4[81]|g_snap4[82]|g_snap4[83]|g_snap4[84]|g_snap4[85]|g_snap4[86]|g_snap4[87]|g_snap4[88]|g_snap4[89];
          acc2 |= g_snap4[90]|g_snap4[91]|g_snap4[92]|g_snap4[93]|g_snap4[94]|g_snap4[95]|g_snap4[96];
          uint32_t lt = 0u;
          lt = (~g_snap4[98]) | lt;
          lt = (~g_snap4[99]) & lt;
          lt = (~g_snap4[100]) & lt;
          lt = (~g_snap4[101]) & lt;
          lt = (~g_snap4[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu4;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap4[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 4u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu5 = h5 & (~restarted);
        if (hu5 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap5[0]|g_snap5[1]|g_snap5[2]|g_snap5[3]|g_snap5[4]|g_snap5[5]|g_snap5[6]|g_snap5[7]|g_snap5[8]|g_snap5[9];
          acc2 |= g_snap5[10]|g_snap5[11]|g_snap5[12]|g_snap5[13]|g_snap5[14]|g_snap5[15]|g_snap5[16]|g_snap5[17]|g_snap5[18]|g_snap5[19];
          acc2 |= g_snap5[20]|g_snap5[21]|g_snap5[22]|g_snap5[23]|g_snap5[24]|g_snap5[25]|g_snap5[26]|g_snap5[27]|g_snap5[28]|g_snap5[29];
          acc2 |= g_snap5[30]|g_snap5[31]|g_snap5[32]|g_snap5[33]|g_snap5[34]|g_snap5[35]|g_snap5[36]|g_snap5[37]|g_snap5[38]|g_snap5[39];
          acc2 |= g_snap5[40]|g_snap5[41]|g_snap5[42]|g_snap5[43]|g_snap5[44]|g_snap5[45]|g_snap5[46]|g_snap5[47]|g_snap5[48]|g_snap5[49];
          acc2 |= g_snap5[50]|g_snap5[51]|g_snap5[52]|g_snap5[53]|g_snap5[54]|g_snap5[55]|g_snap5[56]|g_snap5[57]|g_snap5[58]|g_snap5[59];
          acc2 |= g_snap5[60]|g_snap5[61]|g_snap5[62]|g_snap5[63]|g_snap5[64]|g_snap5[65]|g_snap5[66]|g_snap5[67]|g_snap5[68]|g_snap5[69];
          acc2 |= g_snap5[70]|g_snap5[71]|g_snap5[72]|g_snap5[73]|g_snap5[74]|g_snap5[75]|g_snap5[76]|g_snap5[77]|g_snap5[78]|g_snap5[79];
          acc2 |= g_snap5[80]|g_snap5[81]|g_snap5[82]|g_snap5[83]|g_snap5[84]|g_snap5[85]|g_snap5[86]|g_snap5[87]|g_snap5[88]|g_snap5[89];
          acc2 |= g_snap5[90]|g_snap5[91]|g_snap5[92]|g_snap5[93]|g_snap5[94]|g_snap5[95]|g_snap5[96];
          uint32_t lt = 0u;
          lt = (~g_snap5[98]) | lt;
          lt = (~g_snap5[99]) & lt;
          lt = (~g_snap5[100]) & lt;
          lt = (~g_snap5[101]) & lt;
          lt = (~g_snap5[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu5;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap5[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 3u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu6 = h6 & (~restarted);
        if (hu6 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap6[0]|g_snap6[1]|g_snap6[2]|g_snap6[3]|g_snap6[4]|g_snap6[5]|g_snap6[6]|g_snap6[7]|g_snap6[8]|g_snap6[9];
          acc2 |= g_snap6[10]|g_snap6[11]|g_snap6[12]|g_snap6[13]|g_snap6[14]|g_snap6[15]|g_snap6[16]|g_snap6[17]|g_snap6[18]|g_snap6[19];
          acc2 |= g_snap6[20]|g_snap6[21]|g_snap6[22]|g_snap6[23]|g_snap6[24]|g_snap6[25]|g_snap6[26]|g_snap6[27]|g_snap6[28]|g_snap6[29];
          acc2 |= g_snap6[30]|g_snap6[31]|g_snap6[32]|g_snap6[33]|g_snap6[34]|g_snap6[35]|g_snap6[36]|g_snap6[37]|g_snap6[38]|g_snap6[39];
          acc2 |= g_snap6[40]|g_snap6[41]|g_snap6[42]|g_snap6[43]|g_snap6[44]|g_snap6[45]|g_snap6[46]|g_snap6[47]|g_snap6[48]|g_snap6[49];
          acc2 |= g_snap6[50]|g_snap6[51]|g_snap6[52]|g_snap6[53]|g_snap6[54]|g_snap6[55]|g_snap6[56]|g_snap6[57]|g_snap6[58]|g_snap6[59];
          acc2 |= g_snap6[60]|g_snap6[61]|g_snap6[62]|g_snap6[63]|g_snap6[64]|g_snap6[65]|g_snap6[66]|g_snap6[67]|g_snap6[68]|g_snap6[69];
          acc2 |= g_snap6[70]|g_snap6[71]|g_snap6[72]|g_snap6[73]|g_snap6[74]|g_snap6[75]|g_snap6[76]|g_snap6[77]|g_snap6[78]|g_snap6[79];
          acc2 |= g_snap6[80]|g_snap6[81]|g_snap6[82]|g_snap6[83]|g_snap6[84]|g_snap6[85]|g_snap6[86]|g_snap6[87]|g_snap6[88]|g_snap6[89];
          acc2 |= g_snap6[90]|g_snap6[91]|g_snap6[92]|g_snap6[93]|g_snap6[94]|g_snap6[95]|g_snap6[96];
          uint32_t lt = 0u;
          lt = (~g_snap6[98]) | lt;
          lt = (~g_snap6[99]) & lt;
          lt = (~g_snap6[100]) & lt;
          lt = (~g_snap6[101]) & lt;
          lt = (~g_snap6[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu6;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap6[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 2u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu7 = h7 & (~restarted);
        if (hu7 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_snap7[0]|g_snap7[1]|g_snap7[2]|g_snap7[3]|g_snap7[4]|g_snap7[5]|g_snap7[6]|g_snap7[7]|g_snap7[8]|g_snap7[9];
          acc2 |= g_snap7[10]|g_snap7[11]|g_snap7[12]|g_snap7[13]|g_snap7[14]|g_snap7[15]|g_snap7[16]|g_snap7[17]|g_snap7[18]|g_snap7[19];
          acc2 |= g_snap7[20]|g_snap7[21]|g_snap7[22]|g_snap7[23]|g_snap7[24]|g_snap7[25]|g_snap7[26]|g_snap7[27]|g_snap7[28]|g_snap7[29];
          acc2 |= g_snap7[30]|g_snap7[31]|g_snap7[32]|g_snap7[33]|g_snap7[34]|g_snap7[35]|g_snap7[36]|g_snap7[37]|g_snap7[38]|g_snap7[39];
          acc2 |= g_snap7[40]|g_snap7[41]|g_snap7[42]|g_snap7[43]|g_snap7[44]|g_snap7[45]|g_snap7[46]|g_snap7[47]|g_snap7[48]|g_snap7[49];
          acc2 |= g_snap7[50]|g_snap7[51]|g_snap7[52]|g_snap7[53]|g_snap7[54]|g_snap7[55]|g_snap7[56]|g_snap7[57]|g_snap7[58]|g_snap7[59];
          acc2 |= g_snap7[60]|g_snap7[61]|g_snap7[62]|g_snap7[63]|g_snap7[64]|g_snap7[65]|g_snap7[66]|g_snap7[67]|g_snap7[68]|g_snap7[69];
          acc2 |= g_snap7[70]|g_snap7[71]|g_snap7[72]|g_snap7[73]|g_snap7[74]|g_snap7[75]|g_snap7[76]|g_snap7[77]|g_snap7[78]|g_snap7[79];
          acc2 |= g_snap7[80]|g_snap7[81]|g_snap7[82]|g_snap7[83]|g_snap7[84]|g_snap7[85]|g_snap7[86]|g_snap7[87]|g_snap7[88]|g_snap7[89];
          acc2 |= g_snap7[90]|g_snap7[91]|g_snap7[92]|g_snap7[93]|g_snap7[94]|g_snap7[95]|g_snap7[96];
          uint32_t lt = 0u;
          lt = (~g_snap7[98]) | lt;
          lt = (~g_snap7[99]) & lt;
          lt = (~g_snap7[100]) & lt;
          lt = (~g_snap7[101]) & lt;
          lt = (~g_snap7[102]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu7;
          if (dp_mask != 0u) {
            uint32_t lbit = 1u;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if (dp_mask & lbit) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 152u; tb >= 106u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap7[tb] & lbit) != 0u);
                }
                if (!finish_dp_restart(s0, lane, lbit, tag, 1u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
              }
              lbit <<= 1;
            }
          }
        }
        uint32_t hu8 = h8 & (~restarted);
        if (hu8 != 0u) {
          u128_inc(&s2_lo, &s2_hi);
          if (u128_ge(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = g_s[14]|g_s[15]|g_s[16]|g_s[17]|g_s[18]|g_s[19]|g_s[20]|g_s[21]|g_s[22]|g_s[23];
          acc2 |= g_s[24]|g_s[25]|g_s[26]|g_s[27]|g_s[28]|g_s[29]|g_s[30]|g_s[31]|g_s[32]|g_s[33];
          acc2 |= g_s[34]|g_s[35]|g_s[36]|g_s[37]|g_s[38]|g_s[39]|g_s[40]|g_s[41]|g_s[42]|g_s[43];
          acc2 |= g_s[44]|g_s[45]|g_s[46]|g_s[47]|g_s[48]|g_s[49]|g_s[50]|g_s[51]|g_s[52]|g_s[53];
          acc2 |= g_s[54]|g_s[55]|g_s[56]|g_s[57]|g_s[58]|g_s[59]|g_s[60]|g_s[61]|g_s[62]|g_s[63];
          acc2 |= g_s[64]|g_s[65]|g_s[66]|g_s[67]|g_s[68]|g_s[69]|g_s[70]|g_s[71]|g_s[72]|g_s[73];
          acc2 |= g_s[74]|g_s[75]|g_s[76]|g_s[77]|g_s[78]|g_s[79]|g_s[80]|g_s[81]|g_s[82]|g_s[83];
          acc2 |= g_s[84]|g_s[85]|g_s[86]|g_s[87]|g_s[88]|g_s[89]|g_s[90]|g_s[91]|g_s[92]|g_s[93];
          acc2 |= g_s[94]|g_s[95]|g_s[96]|g_s[97]|g_s[98]|g_s[99]|g_s[100]|g_s[101]|g_s[102]|g_s[103];
          acc2 |= g_s[104]|g_s[105]|g_s[106]|g_s[107]|g_s[108]|g_s[109]|g_s[110];
          uint32_t lt = 0u;
          lt = (~g_s[112]) | lt;
          lt = (~g_s[113]) & lt;
          lt = (~g_s[114]) & lt;
          lt = (~g_s[115]) & lt;
          lt = (~g_s[116]) | lt;
          uint32_t dp_mask = (~acc2) & lt & hu8;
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

## Appendix B: Verbatim Freestanding ISO C99 Preprocessor (`preproc_b0_r7.c`)

```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for BLAKE3 r=7 (v16, 64-bit ctr64).
 * Exhaustively scans ctr64 = 0 .. 68719476735 (PRE_N = 68719476736) over 4^8 M-prefixes
 * with B0 = [ctr_lo, ctr_hi, 0..0] to produce exact (B0_CTR_LO, B0_CTR_HI, M_FIXED[0..7], CV1[0..7]).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 32 KiB RAM. */
#include <stdint.h>

#define PRE_ROUNDS 7u
#define PRE_N      68719476736ULL
#define PRE_NM     4u
static const uint32_t P_IV[8] = {
  0x6A09E667u, 0xBB67AE85u, 0x3C6EF372u, 0xA54FF53Au,
  0x510E527Fu, 0x9B05688Cu, 0x1F83D9ABu, 0x5BE0CD19u
};
static const uint32_t P_M[4] = { 0x40000000u, 0x40000001u, 0xC0000000u, 0xC0000001u };
static const uint32_t P_CTR0_POS[7] = { 0u, 5u, 11u, 9u, 12u, 10u, 3u };
static const uint32_t P_CTR1_POS[7] = { 1u, 8u, 15u, 14u, 13u, 7u, 4u };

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
