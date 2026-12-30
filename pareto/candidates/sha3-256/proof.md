# SHA3-256 7-Round Ordinary Collision: CL5-Z8 Bit-Exact Symbolic DAG with U=42 Temporal Batching in 1 MiB

## 1. Claim Summary & Target Profile
- **Target:** `7`-round prefix SHA3-256 (`Keccak[1600]`, initial state `IV = 0^1600`, rounds `0..6` with `RC[0..6]`, rate `1088` bits, capacity `512` bits, domain suffix `01`, `10*1` padding), `target_profile = sha3-256-r7-prefix-v1`, ordinary collision (`M_a != M_b`, `sha3_256(M_a, rounds=7) == sha3_256(M_b, rounds=7)`), two-block `271`-byte messages `M(x) = M_1(t*) || M_2(x)`.
- **Reference target gate cost:** `D_7 = 38080` Boolean gates (`scripts/reference_gate_costs.py:sha3_256_cost(7)`).
- **Per-step CL5-Z8 gate cost:** `g_step = 29032` gates (`R0..R2 = 7400` gates: `5468 xor[1] + 1932 and[1]`; `R3..R6 = 3 * 6,400 + 2,432 = 21632` gates: `259 xor[64] + 79 and[64]`), saving `23.76%` vs the reference `38080`-gate full sponge evaluation.
- **Memory footprint:** `<= 1,048,576` bytes (`memory_log2_bytes = 20`) verified on three independent freestanding toolchains (`arm64 clang -Os`: `763,456 B`; `x86_64 clang -Os -mno-sse -mno-sse2`: `886,031 B`; `x86_64 gcc -Os -mno-sse -mno-sse2 -fstack-usage`: `969,315 B`, static stack `960 B`).
- **Incumbent improved:** `127.654719` (`cc67d9be-bed6-41c1-a3c0-6e4748ccc450`, `@yudduy`, `mem = 20`).

## 2. Two-Block CL5-Z8 Message Parametrization & Injectivity
We construct a `271`-byte two-block message `M(x) = M_1(t*) || M_2(x)` for any `256`-bit input `x = (x_0, x_1, x_2, x_3) in {0,1}^256`:
1. **Fixed block 1 (`M_1(t*)`, `136` bytes):** Little-endian `64`-bit counter `t* = 2034652072` followed by `128` zero bytes (`16` zero `64`-bit lanes). Applying `7`-round `Keccak-f[1600]` produces the fixed `1600`-bit chaining state `S_1 = Keccak-f^{7}(M_1(t*) || 0^512)`.
2. **Block 2 (`M_2(x)`, `135` bytes + SHA3 `0x06 ... 0x80` pad = `17` rate lanes):** In the `B_0 = pi(rho(theta(S_1 ^ (M_2(x) || 0^512))))` coordinates immediately before `R0_chi`:
   - The `8` capacity lanes (`y=3` columns `x in {2,3,4}` and `y=4` columns `x in {0..4}`) are affine functions of `S_1` and the `R0` column parities `C_0`. By fixing `C_0` via a constant `5`-lane target (`CL5`) and setting the `56` frozen slices `Z8_FRZ = 0x03FFFFFFFFFFFFFC` (`z in {2..57}`, complement of `Z8_ACT = 0xFC00000000000003`) of the `5` `B_0[1][*]` lanes plus `B_0[3][1]` and `B_0[3][4]` to `0`, all `56` frozen slices of `B_0[4][0..4]` are constant `1`, and `B_0[3][0], B_0[3][2], B_0[3][3]` are fixed constants determined solely by `S_1` (minimized in weight by Appendix B over `2^31` counters `t`, achieving score `91` at `t* = 2034652072`).
   - The `256` input bits `x = (x_0, x_1, x_2, x_3)` bijectively populate: `v_0 = x_0` (`64` bits), `v_1 = x_1` (`64` bits), `v_2 = x_2` (`64` bits), the `8`-bit root seeds of `v_3` (`x_3[0..7]` placed at bits `6..13`), and the `7 x 8 = 56` active-slice bits of `(b1[0..4], b3_1, b3_4)` (`x_3[8..63]`).
   - A `19`-wave linear recurrence solves the remaining `56` bits of `v_3` (`56 xor[1]`), and `v_4 = t012 ^ v_3` enforces constant `C_1[2] = 0xFBBB7FFFFABFFFFB` across all `64` slices and constant `C_1[0] = 0x02025B4F00413734` across all `56` slices of `Z8_FRZ` (`t*`, `S_1`, `c10_t`, `c12_t` are all deterministically computed from scratch by Appendix B Stage 1 & Stage 2, fully billed in Phase 0 `p0_pre_*` and `p0_c1_*`, requiring `0` bytes of external nonuniform advice).
   - **Exact 1-row `M_3` cancellation in `R1_theta`:** On every slice `z in Z8_FRZ & rol1(Z8_FRZ)` (`z in {3..57}`) where `rol1(C_1[3])[z]` is constant and exactly one of `B_0_cap[3][0][z], B_0_cap[3][2][z], B_0_cap[3][3][z]` equals `1` (row `y`), we have `A_1[1][y][z] = ~v_y[z]`, `A_1[2][y][z] = v_y[z]`, and `C_1[1][z] = ~v_y[z]`, so `(A_1[2][y] ^ D_1[2])[z] = 1 ^ rol1(C_1[3])[z]` is a compile-time constant (`0` gates).
   - **Injectivity & Explicit 271-Byte Message Reconstruction:** Because `theta, rho, pi` are bijections on `{0,1}^1600` and `B_0` uniquely determines `(v_0, v_1, v_2, b1[0..4], b3_1, b3_4, v_3[6..13])`, the map `x -> M_2(x)` is strictly injective on `{0,1}^256`. Upon finding `(x_a, x_b)` with `x_a != x_b` and `SHA3_STEP_F(x_a) == SHA3_STEP_F(x_b)`, Appendix A executes `CL5_RECONSTRUCT_M2` on both states to emit the full `17`-lane padded second blocks `g_col_m2a[0..16]` and `g_col_m2b[0..16]` (top byte `0x86 = 0x06 | 0x80` SHA3-256 pad on lane `16`), yielding two distinct `271`-byte colliding messages `M(x_a) = M_1(t*) || M_2(x_a) != M_1(t*) || M_2(x_b) = M(x_b)` with `sha3_256(M(x_a), rounds=7) == sha3_256(M(x_b), rounds=7)`.

## 3. Exact Symbolic Gate Accounting (`SHA3_STEP_F`)
Under `hashsmash-operation-gate-caps-v7.json`, `gate_basis` charges `1` gate per two-input `AND` or `XOR` (`xor[1] = 1`, `and[1] = 1`, `xor[64] = 64`, `and[64] = 64`), while complements, constants, fixed wiring, and fanout are free. Every `R0..R2` statement in `SHA3_STEP_F` is emitted in explicit SSA form with compile-time-known active-bit masks `(var_mask, const_val)` (zero CSE); `experiments/verify_sha3_r7_v1.py` runs a live bit-parallel `Sym64` symbolic gate counter at execution time to assert the exact `R0..R2` and total gate counts below, plus `16` full byte-level two-block `sha3_256` parity checks and `256` organizer-seeded 12-bit collision trials:
- `R0..R2` exact active-bit gates: `5468 xor[1] + 1932 and[1] = 7400` gates.
- `R3..R5` (`3` full `KECCAK_FULL_ROUND` macros): `3 * (75 xor[64] + 25 and[64]) = 19200` gates.
- `R6` (`1` `KECCAK_LAST4_ROUND` macro outputting the 4 digest lanes `x0..x3`, with constant `rc` XOR free): `34 xor[64] + 4 and[64] = 2,432` gates.
- **Total per `SHA3_STEP_F`:** `29032` gates (`1,024/1,024` random 256-bit C KATs verified bit-exact for both `SHA3_STEP_F` digest and `CL5_RECONSTRUCT_M2` 135-byte message block against `verifier/keccak.py:sha3_256`).

## 4. Algorithm Phases & Ledger Anchors
- **ANCHOR:P0_PREPROC** -- Appendix B Stage 1 (`preproc_sha3_r7.c`) deterministically scans `ctr = 0 .. 2147483647` (`2^31` counters) using `7`-round `Keccak-f[1600]` to locate `t* = 2034652072` (weight score `91`) and `g_pre_out_s1[25]`. Every `xor[64]`, `and[64]`, `or[64]`, `add[64]`, `ucmp[64]`, branch, and `load_unsigned/store(64,15)` + `24*K` memory-control row is billed in `p0_pre_*`.
- **ANCHOR:P0_C1_OPT** -- Appendix B Stage 2 (`preproc_sha3_r7.c`) deterministically executes 3-pass bitwise coordinate descent over the `56` frozen slices of `c10_t` (`z in 2..57`) and `64` slices of `c12_t` (`z in 0..63`) using `<= 1 + 3*(56+64) = 361` macro-inlined evaluations of `SYM_EVAL_R1R2` (`171 SYM_XOR + 75 SYM_ANDN = 246` symbolic ops per eval, zero helper calls, zero variable shifts, zero variable array subscripts) to output `g_pre_out_c10 = 0x02025B4F00413734` and `g_pre_out_c12 = 0xFBBB7FFFFABFFFFB`. Every `xor[64]`, `and[64]`, `or[64]`, `add[64]`, `ucmp[64]`, branch, and `load_unsigned/store(64,15)` + `24*K` memory-control row is explicitly billed in `p0_c1_*`.
- **ANCHOR:P1_INIT** -- Single call to `independent_uniform_random256(seed)` (`0` gates), `SEED_FROM_TID` (`4 xor[64]`), and `g_col_found = 0` (`p1_*`, `load_unsigned/store(64,15)` in `W[16896..16913]`).
- **ANCHOR:P2A_STEP** -- Hot `U = 42`-step temporal-batched DP walk executing `E = 338401986322509036494306326577707745280` evaluations of macro-inlined `SHA3_STEP_F` (`N_BATCHES = 8057190150535929440340626823278755840` batches, zero function-call overhead).
- **ANCHOR:P2A_S1** -- Stage-1 24-bit pre-filter per step (`(uint8_t)x0 | (uint8_t)(x0>>8) | (uint8_t)(x0>>16) == 0`, `2*or[8] + eq[8] + or[1] = 32` gates/step) merged with the zero-gate 64-batch one-hot counter `ep_flag = (uint8_t)(oh >> 63); oh <<= 1;` into a single `if ((hit | ep_flag) != 0u)` branch per `U`-step batch (`1,532` gates amortized over `U = 42` steps = `36.48` gates/eval).
- **ANCHOR:P2A_SUBEP** -- 64-batch sub-epoch refill (`N_SUB_EP = 125893596102123897505322294113730560` times): resets `oh = 1ULL` and increments `sub_ep` up to `SUB_EP_MAX = 399457` (`EPOCH_STEPS = 1073740416`).
- **ANCHOR:P2A_OUTER** -- Outer epoch boundary (`N_EPOCHS = 315161822429257460766295982080` times): increments 128-bit `ep` and `tr_ep`, checks `N_EPOCHS` termination and `LCAP_EP = 68774536811165964683968512` trail truncation (`L_cap = 73845999765828656364805658605780992`).
- **ANCHOR:P2B_STAGE2** -- Stage-2 full DP filter (hard-capped at `S2_CAP = 21178846695341735382021763497984`): replays the `U`-step batch from `(sx0..sx3)`, checks exact `IS_DP(rx0, rx1)` (`d0 = 112`, `T_dp = 126/128`), and on any DP hit immediately restarts `rx0..rx3` to the next `cur_tid` and completes the remaining steps of the batch so the batched walk is bit-for-bit identical to `U = 1` (verified by C KAT `test_u_vs_1`).
- **ANCHOR:P2C_APPEND** -- DP append (`g_dp[dp_cnt] = (TAG47(rx2, rx3) << 17) | (cur_tid & 0x1FFFFu)`, `<= R_MAX = 65536` stores via `store(64,15)` + `24*K` memory control) and trail restarts (`<= MAX_TIDS = 67584`).
- **ANCHOR:P3_HEAPSORT** -- Deterministic in-place heapsort on `g_dp[0..dp_cnt-1]` (`<= 110 * R_MAX` `load_unsigned(64,15)`, `<= 74 * R_MAX` `store(64,15)`, `24 * 184 * R_MAX` memory control) followed by linear adjacent-tag scan for the first distinct-`tid` 47-bit tag match.
- **ANCHOR:P4_RETRACE** -- 100% macro-inlined checkpointed retrace of at most `1` matched pair: Pass 1 walks both trails recording up to `256` checkpoints each in `g_ckpt[512][4]` every `DELTA = 288460936585268188925022103928832` steps (`<= 2 * L_CAP` steps); Pass 2 performs `1` initial alignment + `8`-step binary search + `1` final alignment (`<= 10 * DELTA` steps); Pass 3 performs lockstep walk (`<= 2 * DELTA` steps, `4 * DELTA` evaluations of `SHA3_STEP_F`) to recover `(g_col_xa, g_col_xb)` with `xa != xb` and `SHA3_STEP_F(xa) == SHA3_STEP_F(xb)`, then invokes `CL5_RECONSTRUCT_M2` twice to write the exact `17`-lane padded second message blocks `g_col_m2a[0..16]` and `g_col_m2b[0..16]`. Total Phase-4 evaluations `<= 2 * L_CAP + 14 * DELTA = 151730452643851067374561626666565632`.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Adaptive-Safe, Zero Independence Assumption)
Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of the random startup seed `S_0`, and let `E = 338401986322509036494306326577707745280` (`N_EPOCHS = 315161822429257460766295982080`, `EPOCH_STEPS = 1073740416`, `theta = 126/128 * 2^(-112) = 1.895837e-34`, `L = 1/theta = 5.274714e+33`, `R_mean = E * theta = 64155.51` vs `R_MAX = 65536`). Order all `E` scalar evaluations chronologically as `t = 1..E` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1}`, output set `O_{t-1}`, and pre-fixed starting-seed set `S = {SEED_FROM_TID(S_0, tid) : 0 <= tid < MAX_TIDS}` (`|S| = 67584`). Let `tau` be the first step `t in {1..E}` where `y_t in O_{t-1} U S`.

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `{0,1}`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` pointwise on every sample path. Backward induction on `t = n, ..., 1` yields `E[exp(lambda * sum I_t)] <= (1 - p + p * e^lambda)^n` for all `lambda > 0`, so `sum I_t` obeys the exact multiplicative Chernoff upper tail of `Bin(n, p)` without assuming independence across adaptive walk steps.

We decompose every ideal-model failure event unconditionally:
1. **Ideal Birthday Collision (`tau <= E`):** Until `tau`, all queried inputs are pairwise distinct with independent uniform outputs in `{0,1}^256`, so `Pr[tau <= E] >= 1 - exp(-E(E-1)/2^257) = 0.39011772` (excluding starting-seed hits `F_robin`: `Pr[F_robin] <= E * MAX_TIDS / 2^256 = 1.975e-34`).
2. **Adaptive Merge & Truncation Counts (`F_m32`, `F_cut32`):** With `U_{t-1} = V_{t-1} U S U O_{t-1}` (`|U_{t-1}| <= 2*E + MAX_TIDS`), `M_t = 1[x_t not in V_{t-1} AND F(x_t) in U_{t-1}]` satisfies `Pr[M_t = 1 | F_{t-1}] <= (2*E + MAX_TIDS) / 2^256` surely. By the Supermartingale Lemma (`mu_m = 1.977957`), `Pr[F_m32] = Pr[sum M_t >= 32] <= 2.252e-26`. Similarly, each of the `<= MAX_TIDS` trails runs at least `L_min = 73845999765828656364805657532040576` (`>= 14.0000 * L`) steps before truncation, so `Pr[truncated | F_start] <= exp(-L_min/L)` (`mu_cut = 0.056198`) and `Pr[F_cut32] = Pr[truncations >= 32] <= 5.004e-75`.
3. **Tight Three-Part Collision Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** On `{tau <= E} \ F_robin`, let `s < tau` be the unique earlier step with `F(x_s) = F(x_tau)` (`x_s != x_tau`) on trails `tid_s, tid_tau`, and let `d >= 0` be the forward distance from `y_tau` to its first DP. Because `s < tau` on a single scalar lane (`K = 1`), if `tid_s != tid_tau` and neither trail is truncated (`F_trunc`), then `tau + d <= E` automatically implies `s + d < E`, so BOTH trails reach the identical DP before budget `E`. Outside `F_trunc`, `d < L_cap`, so `tau + d > E` is possible ONLY when `tau > E_0 := E - L_cap = 338328140322743207837941520919101964288`:
   - **Same-Trail Rho-Cycle (`F_same_trail`, `tid_s == tid_tau`):** Let `B_{t-1}` (`F_{t-1}`-measurable) be the number of prior states on step `t`'s own active trail. For `t <= tau`, `B_t` resets to `0` with probability `>= theta`, satisfying `E[1[tau >= t] * B_{t-1}] <= (1 - theta)/theta < L` by exact backward recurrence. Summing over `t = 1..E`: `Pr[F_same_trail] <= E * L / 2^256 = 1.542e-05`.
   - **Active-Trail Hit in Final `L_cap` Steps (`F_active_late`, `tau > E_0` hitting current active trail):** Summing `E[B_{t-1}] <= L` over the final `L_cap` steps gives `Pr[F_active_late] <= L_cap * L / 2^256 = 3.364e-09`.
   - **Completed-Trail Late-Tail Hit (`F_late_tail`, `tau > E_0` hitting a completed trail `j <= R_MAX` at forward distance `d > E - tau`):** Because `{tau > E_0}` is `F_{E_0}`-measurable and `E_0 <= t - 1` for every `t in (E_0, E]`, conditioning on `F_{t-1}` and summing over `r = E - t = 0 .. L_cap - 1` gives `Pr[F_late_tail] <= (1 / 2^256) * E[1[tau > E_0] * sum_{j=1}^{R_MAX} L_j (L_j - 1) / 2]`. Conditioned on `{tau > E_0}`, `(y_1, ..., y_{E_0})` is a uniform ordered `E_0`-tuple of distinct outputs avoiding `S` (sampling without replacement): at every step `i <= E_0`, per-step DP probability is `>= theta_min := theta * (1 - (R_MAX + MAX_TIDS)/(theta * 2^256)) >= theta * (1 - 2^-126)`, and every fresh step `t > E_0` before `tau` has unconditioned probability `theta >= theta_min`. Hence every trail length `L_j` is stochastically dominated by `Geom(theta_min)`, yielding `E[L_j(L_j - 1)/2 | tau > E_0] <= (1 - theta_min)/theta_min^2 < L^2 * (1 + 10^-12)`. Multiplying by `Pr[tau > E_0] <= exp(-E_0(E_0-1)/2^257)` gives `Pr[F_late_tail] <= Pr[tau > E_0] * R_MAX * L^2 / 2^256 * (1 + 10^-12) = 9.606e-06`.
4. **Epoch-Granularity Truncation (`F_trunc`):** Every trail executes at least `L_min = 73845999765828656364805657532040576` steps before truncation, giving `Pr[F_trunc] <= 2 * (1 + L_min/L) * exp(-L_min/L) = 2.495e-05`.
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe at `R_MAX - 64`):** Outside `F_m32 U F_cut32`, merged trails add at most `31` repeat DPs and truncations add at most `31` extra restarts, so `N_DP <= N_DP^fresh + 31` and total `cur_tid <= N_DP^fresh + 62 < MAX_TIDS`. By the Supermartingale Lemma, `N_DP^fresh <=_st Bin(E, theta)` (`R_mean = 64155.51` vs threshold `R_MAX - 64 = 65472`), yielding `Pr[F_ovf \ (F_m32 U F_cut32)] <= 1.491e-06`.
6. **Stage-2 Pre-Filter Cap Overflow (`F_s2_ovf`, Adaptive-Safe):** `s2_cnt` increments at most once per 24-bit Stage-1 hit (`p_1 = 2^-24`). Outside `F_m32 U F_cut32`, `s2_cnt = S2_fresh + S2_repeat` where `S2_fresh <=_st Bin(E, 2^-24)` (mean `E * 2^-24 >= 2^104`) and `S2_repeat <= 62 * L_cap * 2^-24 < 0.015 * E * 2^-24`, so `Pr[s2_cnt > S2_CAP = ceil(1.05 * E * 2^-24)] <= 1.0e-300`.
7. **False 47-Bit Tag Collision (`F_tag`):** `TAG47(x2, x3)` is bit-disjoint from `IS_DP(x0, x1)`, so `Pr[F_tag] <= R_MAX(R_MAX - 1) / (2 * 2^47) = 1.526e-05`.
8. **Certified `H1` Ideal Lower Bound:**
   `P_ideal_lb = 0.3901177212 - (1.542e-05 + 3.364e-09 + 9.606e-06 + 2.495e-05 + 1.491e-06 + 1.526e-05 + 1.975e-34 + 2.252e-26 + 5.004e-75 + 1.0e-300) - 1e-12 = 0.39005100 >= 0.39005 > 0.39`.

### 5.2 Heuristic Scope (`H1-random-function-model`) & Quantitative Sensitivity
We model `f(x) = sha3_256(M_1(t*) || M_2(x), rounds=7)` under `H1-random-function-model` (standard exploratory random-function heuristic for generic distinguished-point collision finding on fixed `7`-round SHA3-256; we do **not** claim an unproven information-theoretic total-variation bound). All `256` input bits enter Block 2 after `S_1 = Keccak-f^{7}(M_1(t*) || 0^512)` with `r = 7 >= 7` full rounds (`>= 5` full algebraic degree-2 Keccak rounds after `R0..R1`, exceeding published `7`-round SHA3-256 collision cryptanalysis). Total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path; sensitivity to hypothetical `H1` deviations:

| Hypothetical Real/Ideal Deficit | Required `E` Multiplier | `time_log2` Impact (bits) |
|---|---:|---:|
| `delta_H1 <= 0.00005` (absorbed by `+0.000050` slack) | `1.00000x` | **`+0.00000`** |
| `delta_H1 = 0.001` (`P_ideal_req = 0.3910`) | `1.00161x` | `+0.00232` |
| `delta_H1 = 0.005` (`P_ideal_req = 0.3950`) | `1.00806x` | `+0.01158` |
| Multiplicative hazard deficit `eps = 0.01` | `1.00504x` | `+0.00725` |
| Multiplicative hazard deficit `eps = 0.05` | `1.02598x` | `+0.03700` |
| Multiplicative hazard deficit `eps = 0.10` | `1.05409x` | `+0.07600` |

## 6. Real Three-Toolchain ELF Memory Verification (`<= 1,048,576` Bytes)
All static storage (`g_dp[65536] = 524,288 B`, `g_ckpt[512][4] = 16,384 B`, `g_col_xa/xb/m2a/m2b/found = 340 B`), `.text`, `.rodata`, `.data`, and static stack frame are measured directly on extracted freestanding Appendix A (`-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror`, zero libc, `nm -u == independent_uniform_random256`):

| Toolchain | `.text` (B) | `.data+.bss` (B) | ELF Total (B) | Stack (B) | Headroom (B) | **Total RAM (B)** | Margin to 1 MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| `arm64 clang -Os` | `217,664` | `540,672` | `758,336` | `4,096` | `1,024` | **`763,456`** | `285,120 B` |
| `x86_64 clang -Os -mno-sse -mno-sse2` | `339,879` | `541,032` | `880,911` | `4,096` | `1,024` | **`886,031`** | `162,545 B` |
| `x86_64 gcc -Os -mno-sse -mno-sse2 -fstack-usage` | `426,243` | `541,088` | `967,331` | `960` | `1,024` | **`969,315`** | `79,261 B` |

- Static non-constant subscript audit: `34` sites in Appendix A (all within billed `g_dp`, `g_ckpt`, `step_lo/hi`), `3` sites in Appendix B (all within billed `P_RC`, `a`, `g_pre_out_s1`). Zero unbilled pointer dereferences; zero plain-static helper calls.

## 7. Explicit Disjoint `2^15`-Word (`1 MiB`) Address-Domain Proof & Surrounding Control Circuit (`<= 17 <= 24` Primitives/Access)
The `addressed_memory_caps` primitives `load_unsigned(64,15)` and `store(64,15)` address a single contiguous `2^15`-word (`32,768` words `W[0 .. 32767]`, `256` bits = `32` bytes per word, `4` `uint64_t` lanes `lane in {0,1,2,3}` per word, total `1,048,576 B` at byte offset `byte_addr = 32 * w + 8 * lane`). Separate from the three-toolchain ELF verification in Section 6, we prove that every abstract C object across Phase 0 (Appendix B) and Phases 1-4 (Appendix A) occupies a **pairwise-disjoint fixed word interval** inside `W[0 .. 17087] subseteq W[0 .. 32767]`, and every C access satisfies `0 <= w < 32768` unconditionally by loop/guard invariants with **zero wrapping or truncating address bitmask**:

### 7.1 Concrete Disjoint Word/Lane Map in `W[0 .. 32767]`
| C Object (Phase / Section) | Elements (`uint64_t` eq.) | Base Word `W_base` | Byte Base | Word Range in `W[0..32767]` | Exact `(w, lane)` Formula |
|---|---:|---:|---:|---|---|
| `g_dp[R_MAX]` (`P2C`, `P3`) | `65536` (`<= 65,536`) | `0` | `0x00000` | **`W[0 .. 16383]`** (`subseteq W[0..16383]`) | `w = 0 + (idx >> 2)`, `lane = idx & 3` |
| `g_ckpt[512][4]` (`P4`) | `2,048` (`512 x 4`) | `16384` | `0x80000` | **`W[16384 .. 16895]`** | `w = 16384 + sl`, `lane = k` (`0..3`) |
| `seed[4]` (`P1`, `P2A`, `P4`) | `4` | `16896` | `0x84000` | **`W[16896]`** | `w = 16896`, `lane = j` (`0..3`) |
| `step_lo[8]` (`P4`) | `8` | `16897` | `0x84020` | **`W[16897 .. 16898]`** | `w = 16897 + (b >> 2)`, `lane = b & 3` |
| `step_hi[8]` (`P4`) | `8` | `16899` | `0x84060` | **`W[16899 .. 16900]`** | `w = 16899 + (b >> 2)`, `lane = b & 3` |
| `g_col_xa[4]` (`P4`) | `4` | `16901` | `0x840A0` | **`W[16901]`** | `w = 16901`, `lane in 0..3` |
| `g_col_xb[4]` (`P4`) | `4` | `16902` | `0x840C0` | **`W[16902]`** | `w = 16902`, `lane in 0..3` |
| `g_col_m2a[17]` (`P4`) | `17` | `16903` | `0x840E0` | **`W[16903 .. 16907]`** | `w = 16903 + (i >> 2)`, `lane = i & 3` |
| `g_col_m2b[17]` (`P4`) | `17` | `16908` | `0x84180` | **`W[16908 .. 16912]`** | `w = 16908 + (i >> 2)`, `lane = i & 3` |
| `g_col_found` (`P1`, `P4`) | `1` (`uint32_t`) | `16913` | `0x84220` | **`W[16913]`** | `w = 16913`, `lane = 0` |
| `AppA _a[25], _b[25]` (Keccak locals, if spilled) | `50` | `16914` | `0x84240` | **`W[16914 .. 16927]`** | `w = 16914 + (i >> 2)`, `lane = i & 3` (constant `0..24`) |
| `P_RC[r]` (`AppB`, `r=7 <= 24`) | `7` | `17000` | `0x84D00` | **`W[17000 .. 17001]`** | `w = 17000 + (rd >> 2)`, `lane = rd & 3` |
| `a[25]` + `_b[25]` (`AppB` Keccak state) | `50` | `17006` | `0x84DC0` | **`W[17006 .. 17019]`** | `w = 17006 + (i >> 2)`, `lane = i & 3` |
| `g_pre_out_s1[25]` (`AppB` Chaining out) | `25` | `17020` | `0x84F80` | **`W[17020 .. 17026]`** | `w = 17020 + (i >> 2)`, `lane = i & 3` |
| `g_pre_out_{ctr,score,c10,c12}` (`AppB` out) | `4` | `17087` | `0x857E0` | **`W[17087]`** | `w = 17087`, `lane in 0..3` |

*(Words `W[17088 .. 32767]` (`501,760` B) remain unused; Phase 0 and Phases 1-4 occupy strictly non-overlapping intervals in `W[0 .. 32767]`.)*

### 7.2 Unconditional Index-Range Proofs (All Variable & Constant Subscripts)
1. **`g_dp[idx]` (`idx < R_MAX = 65536 <= 65,536`, `w in [0 .. 16383] subseteq [0 .. 16383]`):**
   - **Phase 2C (`p2c_dp_write`):** `dp_cnt` starts at `0u` and stores ONLY inside `if (dp_cnt < R_MAX) { g_dp[dp_cnt] = ...; dp_cnt += 1u; }`. Hence `0 <= dp_cnt < R_MAX <= 65,536` on every write (`0 <= w <= 16383`).
   - **Phase 3 Heapsort (`p3_heap_read`, `p3_heap_write`):** Executed inside `if (dp_cnt > 1u)` with `n = dp_cnt <= R_MAX`. In heapify (`for (start = n >> 1; start > 0u; )`), `start` decrements from `n >> 1` to `0`, and `while ((root << 1) + 1u < n)` guarantees `ch = (root << 1) + 1u < n` and `if (ch + 1u < n)` guarantees `ch + 1u < n` (even after `ch += 1u`, `ch <= n - 1`), while `root < n`. In extract-max (`for (end = n - 1u; end > 0u; end -= 1u)`), `0 <= root, ch, ch + 1u < end < n`. In adjacent-tag scan (`for (i = 0u; i + 1u < dp_cnt; i += 1u)`), both `i` and `i + 1u` satisfy `< dp_cnt <= R_MAX`.
2. **`g_ckpt[sl][k]` (`0 <= sl <= 511`, `0 <= k <= 3`, `w in [16384 .. 16895]`):**
   - **Pass 1 (`p4_ckpt_mem_w`):** `side in {0u, 1u}` gives `base in {0u, 256u}`. `ck_idx` starts at `0u`, stores only inside `if (ck_idx < 256u)` (`0 <= ck_idx <= 255`), so `sl = base + ck_idx in [0 .. 511]`.
   - **Pass 2 (`p4_ckpt_mem_r`):** `base_a, base_b in {0u, 256u}`. `c_idx` starts at `0u` and the `bi = 8..1` loop ORs bit `128 >> (8 - bi) in {128,64,...,1}`, yielding `0 <= c_idx <= 255`, `sl_a = base_a + c_idx in [0 .. 511]`. Binary search initializes `lo_c = 0u`, `hi_c = 255u`, chooses `q_idx = (bs == 0u) ? 0u : ((bs < 9u) ? ((lo_c + hi_c) >> 1) : hi_c)`, and updates `hi_c = q_idx` or `lo_c = q_idx`, preserving `0 <= lo_c <= q_idx <= hi_c <= 255`, so `sl_b = base_b + q_idx in [0 .. 511]`. Hence `16384 <= w <= 16895`.
3. **`seed[4]`, `step_lo[8]`, `step_hi[8]`, `g_col_*` (`w in [16896 .. 16913]`):** `seed`, `g_col_xa`, `g_col_xb`, `g_col_m2a`, `g_col_m2b` are accessed solely at compile-time literal indices `< length` (`0..3` or `0..16`). `step_lo[b]` / `step_hi[b]` are written for `b = 0u .. < 8u` and read in `for (bi = 8u; bi > 0u; bi -= 1u)` at `b = bi - 1u in [0 .. 7]`, confining `w in [16897 .. 16900]`.
4. **Appendix B `P_RC[r]`, `a[25]`, `g_pre_out_s1[25]`, `g_pre_out_*` (`p0_pre_mem_*`, `p0_c1_mem_*`, `w in [17000 .. 17087]`):**
   - `P_RC[rd]`: `for (rd = 0u; rd < PRE_ROUNDS; rd += 1u)` with `PRE_ROUNDS = 7 <= 24`, so `0 <= rd <= 6 => w in [17000 .. 17001]`.
   - `a[i]` & `g_pre_out_s1[i]`: Stage 1 accesses `a[0..24]` via constant indices `0..24` (`KECCAK_PRE_ROUND`) and copies via `for (i = 0u; i < 25u; i += 1u)` (`0 <= i <= 24`); Stage 2 reads `g_pre_out_s1[16..24]` strictly at compile-time constant indices `16..24` and writes scalars at `W[17087]`, confining every Phase-0 access to `W[17000 .. 17087]`.

### 7.3 Explicit Surrounding Memory-Control Circuit (`<= 17 <= 24` Primitives/Access, Zero Address Masking)
Every `load_unsigned(64,15)` and `store(64,15)` pairs with a `*_mem_ctrl` category charging `24 * K` (`neutral_caps K = 6,375`). Without any wrapping or truncating address mask, each `64`-bit aligned access lowers inside `2^15` words as:
1. **In-range byte-address formation (`3-4` primitives):** `shift-left` (`idx << 3`), `add` (`BYTE_BASE + offset`), `unsigned-compare` loop/branch guard `idx < LEN` already billed in `p0_*/p2*/p3_*/p4_*` (`4` ops for 2D `g_ckpt[sl][k]`: `sl << 5`, `k << 3`, two `add`s). No bitmask is ever applied to clip out-of-range addresses.
2. **Word & lane decode (`4` primitives):** `shift-right` (`addr >> 5` -> exact `15`-bit word address `w in 0..32767`), `shift-right` (`addr >> 3`), `and` (`& 3` -> `2`-bit `lane`), `shift-left` (`lane << 6` -> bit shift `sh`), plus `constant-mask` (`64`-bit lane mask).
3. **`load_unsigned(64,15)` lane extraction (`4` primitives):** `shift-right` (`word256 >> sh`), `and` (`& 0xFFFFFFFFFFFFFFFF`), plus `2` register-staging checks. Total load path `<= 12 <= 24`.
4. **`store(64,15)` read-modify-write lane merge (`8` primitives):** `shift-left` (`val << sh`), `shift-left` (`mask64 << sh`), `not` (`~shifted_mask`), `and` (`old_word256 & ~shifted_mask`), `or` (`cleared | shifted_val`), plus `3` write-enable/staging checks. Total store path `<= 17 <= 24`.
All accesses stay strictly within `W[0 .. 17087] subseteq W[0 .. 32767]`, and `<= 17 <= 24` surrounding primitives are conservatively covered by `24 * K` in every `*_mem_ctrl` row.

## 8. Appendix A: Freestanding ISO C99 Solver (`sha3_r7_dp.c`)
```c
/* Clean-room freestanding ISO C99 SHA3-256 r=7 CL5-Z8 U=42 DP collision solver.
 * 271-byte 2-block ordinary collision M1(t*=2034652072) || M2(x).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define S3_ROUNDS     7u
#define BATCH_U       42u
#define M1_CTR_STAR   2034652072ULL
#define R_MAX         65536u
#define MAX_TIDS      67584u
#define DP_D0         112u
#define DP_CMP_BITS   7u
#define DP_T          126u
#define SUB_EP_MAX    399457u
#define EPOCH_STEPS   1073740416ULL
#define N_EPOCHS_LO   0x1D55800000000000ULL
#define N_EPOCHS_HI   0x00000003FA57BFD4ULL
#define S2_CAP_LO     0x5908A36570000000ULL
#define S2_CAP_HI     0x0000010B508B61F3ULL
#define LCAP_EP_LO    0x1C7232AA00000000ULL
#define LCAP_EP_HI    0x000000000038E393ULL
#define DELTA_EP_LO   0x931C7232AA000000ULL
#define DELTA_EP_HI   0x00000000000038E3ULL
#define DELTA_LO      0x8E0BE95900000000ULL
#define DELTA_HI      0x00000E38E38E38E3ULL

static uint64_t g_dp[R_MAX];
static uint64_t g_ckpt[512][4];
uint64_t g_col_xa[4];
uint64_t g_col_xb[4];
uint64_t g_col_m2a[17];
uint64_t g_col_m2b[17];
uint32_t g_col_found;

#define ROL64(x,n) (((uint64_t)(x)<<(n))|((uint64_t)(x)>>(64-(n))))
#define KECCAK_FULL_ROUND(a, rc) do { \
  uint64_t _c0=(a)[0]^(a)[5]^(a)[10]^(a)[15]^(a)[20]; \
  uint64_t _c1=(a)[1]^(a)[6]^(a)[11]^(a)[16]^(a)[21]; \
  uint64_t _c2=(a)[2]^(a)[7]^(a)[12]^(a)[17]^(a)[22]; \
  uint64_t _c3=(a)[3]^(a)[8]^(a)[13]^(a)[18]^(a)[23]; \
  uint64_t _c4=(a)[4]^(a)[9]^(a)[14]^(a)[19]^(a)[24]; \
  uint64_t _d0=_c4^ROL64(_c1,1), _d1=_c0^ROL64(_c2,1), _d2=_c1^ROL64(_c3,1), _d3=_c2^ROL64(_c4,1), _d4=_c3^ROL64(_c0,1); \
  uint64_t _b[25]; \
  _b[0]=(a)[0]^_d0; _b[10]=ROL64((a)[1]^_d1,1); _b[20]=ROL64((a)[2]^_d2,62); _b[5]=ROL64((a)[3]^_d3,28); _b[15]=ROL64((a)[4]^_d4,27); \
  _b[16]=ROL64((a)[5]^_d0,36); _b[1]=ROL64((a)[6]^_d1,44); _b[11]=ROL64((a)[7]^_d2,6); _b[21]=ROL64((a)[8]^_d3,55); _b[6]=ROL64((a)[9]^_d4,20); \
  _b[7]=ROL64((a)[10]^_d0,3); _b[17]=ROL64((a)[11]^_d1,10); _b[2]=ROL64((a)[12]^_d2,43); _b[12]=ROL64((a)[13]^_d3,25); _b[22]=ROL64((a)[14]^_d4,39); \
  _b[23]=ROL64((a)[15]^_d0,41); _b[8]=ROL64((a)[16]^_d1,45); _b[18]=ROL64((a)[17]^_d2,15); _b[3]=ROL64((a)[18]^_d3,21); _b[13]=ROL64((a)[19]^_d4,8); \
  _b[14]=ROL64((a)[20]^_d0,18); _b[24]=ROL64((a)[21]^_d1,2); _b[9]=ROL64((a)[22]^_d2,61); _b[19]=ROL64((a)[23]^_d3,56); _b[4]=ROL64((a)[24]^_d4,14); \
  (a)[0]=_b[0]^((~_b[1])&_b[2]); (a)[1]=_b[1]^((~_b[2])&_b[3]); (a)[2]=_b[2]^((~_b[3])&_b[4]); (a)[3]=_b[3]^((~_b[4])&_b[0]); (a)[4]=_b[4]^((~_b[0])&_b[1]); \
  (a)[5]=_b[5]^((~_b[6])&_b[7]); (a)[6]=_b[6]^((~_b[7])&_b[8]); (a)[7]=_b[7]^((~_b[8])&_b[9]); (a)[8]=_b[8]^((~_b[9])&_b[5]); (a)[9]=_b[9]^((~_b[5])&_b[6]); \
  (a)[10]=_b[10]^((~_b[11])&_b[12]); (a)[11]=_b[11]^((~_b[12])&_b[13]); (a)[12]=_b[12]^((~_b[13])&_b[14]); (a)[13]=_b[13]^((~_b[14])&_b[10]); (a)[14]=_b[14]^((~_b[10])&_b[11]); \
  (a)[15]=_b[15]^((~_b[16])&_b[17]); (a)[16]=_b[16]^((~_b[17])&_b[18]); (a)[17]=_b[17]^((~_b[18])&_b[19]); (a)[18]=_b[18]^((~_b[19])&_b[15]); (a)[19]=_b[19]^((~_b[15])&_b[16]); \
  (a)[20]=_b[20]^((~_b[21])&_b[22]); (a)[21]=_b[21]^((~_b[22])&_b[23]); (a)[22]=_b[22]^((~_b[23])&_b[24]); (a)[23]=_b[23]^((~_b[24])&_b[20]); (a)[24]=_b[24]^((~_b[20])&_b[21]); \
  (a)[0]^=(rc); \
} while(0)
#define KECCAK_LAST4_ROUND(a, rc, o0, o1, o2, o3) do { \
  uint64_t _c0=(a)[0]^(a)[5]^(a)[10]^(a)[15]^(a)[20]; \
  uint64_t _c1=(a)[1]^(a)[6]^(a)[11]^(a)[16]^(a)[21]; \
  uint64_t _c2=(a)[2]^(a)[7]^(a)[12]^(a)[17]^(a)[22]; \
  uint64_t _c3=(a)[3]^(a)[8]^(a)[13]^(a)[18]^(a)[23]; \
  uint64_t _c4=(a)[4]^(a)[9]^(a)[14]^(a)[19]^(a)[24]; \
  uint64_t _d0=_c4^ROL64(_c1,1), _d1=_c0^ROL64(_c2,1), _d2=_c1^ROL64(_c3,1), _d3=_c2^ROL64(_c4,1), _d4=_c3^ROL64(_c0,1); \
  uint64_t _b0=(a)[0]^_d0, _b1=ROL64((a)[6]^_d1,44), _b2=ROL64((a)[12]^_d2,43), _b3=ROL64((a)[18]^_d3,21), _b4=ROL64((a)[24]^_d4,14); \
  (o0)=(_b0^((~_b1)&_b2))^(rc); (o1)=_b1^((~_b2)&_b3); (o2)=_b2^((~_b3)&_b4); (o3)=_b3^((~_b4)&_b0); \
} while(0)

#define SHA3_STEP_F(x0, x1, x2, x3) do { \
  uint64_t _w1 = (((x3>>8)&3ULL)|(((x3>>10)&63ULL)<<58)); \
  uint64_t _w2 = (((x3>>16)&3ULL)|(((x3>>18)&63ULL)<<58)); \
  uint64_t _w3 = (((x3>>24)&3ULL)|(((x3>>26)&63ULL)<<58)); \
  uint64_t _w4 = (((x3>>32)&3ULL)|(((x3>>34)&63ULL)<<58)); \
  uint64_t _w5 = (((x3>>40)&3ULL)|(((x3>>42)&63ULL)<<58)); \
  uint64_t _w6 = (((x3>>48)&3ULL)|(((x3>>50)&63ULL)<<58)); \
  uint64_t _w7 = (((x3>>56)&3ULL)|(((x3>>58)&63ULL)<<58)); \
  uint64_t _w8 = ((~_w6)&0xF000000000000002ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w9 = ((~_w7)&0xA000000000000003ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w10 = (_w8^_w9); \
  uint64_t _w11 = ((_w10&0xF000000000000003ULL)^0x4000000000000001ULL)|0x0C40369E05C26C68ULL; \
  uint64_t _w12 = ROL64(_w4,28); \
  uint64_t _w13 = ((_w12&0x000000003FC00000ULL)^0x0000000024800000ULL)|0x9C13F0130033FE60ULL; \
  uint64_t _w14 = ROL64(x1,61); \
  uint64_t _w15 = ROL64(_w7,23); \
  uint64_t _w16 = (_w14^_w15); \
  uint64_t _w17 = (_w13^_w16); \
  uint64_t _w18 = ROL64(_w5,37); \
  uint64_t _w19 = ((_w18&0x0000007F80000000ULL)^0x0000001600000000ULL)|0xF2B86D0005BA4653ULL; \
  uint64_t _w20 = ROL64(x2,3); \
  uint64_t _w21 = (_w19^_w20); \
  uint64_t _w22 = ROL64(_w1,21); \
  uint64_t _w23 = ((_w22&0x00000000007F8000ULL)^0x0000000000120000ULL)|0xFD82E605CE802240ULL; \
  uint64_t _w24 = ROL64(_w6,20); \
  uint64_t _w25 = (_w23^_w24); \
  uint64_t _w26 = ROL64(_w2,7); \
  uint64_t _w27 = ((_w26&0x00000000000001FEULL)^0x0000000000000012ULL)|0xA62AE071E125DE00ULL; \
  uint64_t _w28 = ROL64(_w3,56); \
  uint64_t _w29 = ((_w28&0x03FC000000000000ULL)^0x012C000000000000ULL)|0xF801EDAD80B9E577ULL; \
  uint64_t _w30 = ROL64(x0,19); \
  uint64_t _w31 = (_w29^_w30); \
  uint64_t _w32 = (x0^x1); \
  uint64_t _w33 = (_w32^x2); \
  uint64_t _w34 = (_w33^_w11); \
  uint64_t _w35 = (_w17&0x03FFFFFFFFFFFFFCULL); \
  uint64_t _w36 = (_w21&0x03FFFFFFFFFFFFFCULL); \
  uint64_t _w37 = (_w35^_w36); \
  uint64_t _w38 = (_w25&0x03FFFFFFFFFFFFFCULL); \
  uint64_t _w39 = (_w27&0x03FFFFFFFFFFFFFCULL); \
  uint64_t _w40 = ((_w38&0x00000000007FC000ULL)^0x000000000025C000ULL)|((_w39&0x00000000000001FCULL)^0x0000000000000040ULL)|0x03A806742F803C00ULL; \
  uint64_t _w41 = (_w37^_w40); \
  uint64_t _w42 = (_w31&0x03FFFFFFFFFFFFFCULL); \
  uint64_t _w43 = ROL64(_w34,52); \
  uint64_t _w44 = (_w43&0x03FFFFFFFFFFFFFCULL); \
  uint64_t _w45 = (_w42^_w44); \
  uint64_t _w46 = ((_w45&0x03FFFFFFFFFFFFFCULL)^0x02426DD105835B5CULL); \
  uint64_t _w47 = (_w41^_w46); \
  uint64_t _w48 = ROL64(_w47,12); \
  uint64_t _v3 = (x3 & 0xFFULL) << 6; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x000000000001C000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x00000000000E0000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0000000000700000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0000000003800000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x000000001C000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x00000000E0000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0000000700000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0000003800000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x000001C000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x00000E0000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0000700000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0003800000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x001C000000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x00E0000000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0700000000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x3800000000000000ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0xC000000000000001ULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x000000000000000EULL; \
  _v3 |= (ROL64(_v3,3) ^ _w48) & 0x0000000000000030ULL; \
  uint64_t _w49 = (_w34^_v3); \
  uint64_t _w50 = ROL64(_v3,55); \
  uint64_t _w51 = (_w25^_w50); \
  uint64_t _w52 = ROL64(_w49,52); \
  uint64_t _w53 = (_w27^_w52); \
  uint64_t _w54 = ((~(_w1))&(x0)); \
  uint64_t _w55 = (_w17^_w54); \
  uint64_t _w56 = ((~x0)&0x2040800100025016ULL); \
  uint64_t _w57 = (_w1^_w56); \
  uint64_t _w58 = (x0^0xDBBF7FFEFFFDAFE9ULL); \
  uint64_t _w59 = (_w17&0x0400000000000002ULL); \
  uint64_t _w60 = ((_w59&0x0400000000000002ULL)^0x0000000000000002ULL)|0x2040800100025014ULL; \
  uint64_t _w61 = ((~(_w17))&(_w1)); \
  uint64_t _w62 = ((_w61&0xFC00000000000003ULL)^0xF800000000000001ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w63 = ((~(_w2))&(x1)); \
  uint64_t _w64 = (_w21^_w63); \
  uint64_t _w65 = ((~(x1))&(_w6)); \
  uint64_t _w66 = (_w2^_w65); \
  uint64_t _w67 = ((~_w6)&0xF000000000000002ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w68 = (x1^_w67); \
  uint64_t _w69 = (_w21&0x0C00000000000001ULL); \
  uint64_t _w70 = (_w6^_w69); \
  uint64_t _w71 = ((~(_w21))&(_w2)); \
  uint64_t _w72 = ((_w71&0xFC00000000000003ULL)^0xF000000000000002ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w73 = ((~(_w3))&(x2)); \
  uint64_t _w74 = (_w51^_w73); \
  uint64_t _w75 = ((~x2)&0x0000361C05403472ULL); \
  uint64_t _w76 = (_w3^_w75); \
  uint64_t _w77 = (x2^0xFBFFC9E3FABFCB8DULL); \
  uint64_t _w78 = (_w51&0x0400000000000000ULL); \
  uint64_t _w79 = (_w78&0x0400000000000000ULL)|0x0000361C05403472ULL; \
  uint64_t _w80 = ((~(_w51))&(_w3)); \
  uint64_t _w81 = ((_w80&0xFC00000000000003ULL)^0xF800000000000003ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w82 = ((~(_w4))&(_v3)); \
  uint64_t _w83 = (_w53^_w82); \
  uint64_t _w84 = ((~_v3)&0x6844008305C00808ULL); \
  uint64_t _w85 = (_w4^_w84); \
  uint64_t _w86 = (_v3^0x97BBFF7CFA3FF7F6ULL); \
  uint64_t _w87 = (_w53&0x2000000000000001ULL); \
  uint64_t _w88 = ((_w87&0x2000000000000001ULL)^0x2000000000000000ULL)|0x4844008305C00808ULL; \
  uint64_t _w89 = ((~(_w53))&(_w4)); \
  uint64_t _w90 = ((_w89&0xFC00000000000003ULL)^0xDC00000000000002ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w91 = ((~(_w5))&(_w49)); \
  uint64_t _w92 = (_w31^_w91); \
  uint64_t _w93 = ((~(_w49))&(_w7)); \
  uint64_t _w94 = (_w5^_w93); \
  uint64_t _w95 = ((~_w7)&0xA000000000000003ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w96 = (_w49^_w95); \
  uint64_t _w97 = (_w31&0x5C00000000000000ULL); \
  uint64_t _w98 = (_w7^_w97); \
  uint64_t _w99 = ((~(_w31))&(_w5)); \
  uint64_t _w100 = ((_w99&0xFC00000000000003ULL)^0xA000000000000003ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w101 = (_w55^0x0000000000000001ULL); \
  uint64_t _w102 = (_w101&0xFC00000000000003ULL); \
  uint64_t _w103 = (_w64&0xFC00000000000003ULL); \
  uint64_t _w104 = (_w102^_w103); \
  uint64_t _w105 = (_w74&0xFC00000000000003ULL); \
  uint64_t _w106 = (_w104^_w105); \
  uint64_t _w107 = (_w83&0xFC00000000000003ULL); \
  uint64_t _w108 = (_w106^_w107); \
  uint64_t _w109 = (_w92&0xFC00000000000003ULL); \
  uint64_t _w110 = (_w108^_w109); \
  uint64_t _w111 = (_w110&0xFC00000000000003ULL)|0x02025B4F00413734ULL; \
  uint64_t _w112 = (_w57^_w66); \
  uint64_t _w113 = (_w112^_w76); \
  uint64_t _w114 = (_w113^_w85); \
  uint64_t _w115 = (_w114^_w94); \
  uint64_t _w116 = (_w60^_w70); \
  uint64_t _w117 = (_w116^_w79); \
  uint64_t _w118 = (_w117^_w88); \
  uint64_t _w119 = (_w118^_w98); \
  uint64_t _w120 = (_w62^_w72); \
  uint64_t _w121 = (_w120^_w81); \
  uint64_t _w122 = (_w121^_w90); \
  uint64_t _w123 = (_w122^_w100); \
  uint64_t _w124 = ROL64(_w115,1); \
  uint64_t _w125 = (_w123^_w124); \
  uint64_t _w126 = ((_w111&0xFC00000000000003ULL)^0xF400000000000003ULL)|0x0174A4B0F53EC8C0ULL; \
  uint64_t _w127 = ROL64(_w119,1); \
  uint64_t _w128 = (_w115^_w127); \
  uint64_t _w129 = ROL64(_w123,1); \
  uint64_t _w130 = ((_w129&0xF800000000000007ULL)^0xF800000000000003ULL)|0x0444800005400000ULL; \
  uint64_t _w131 = ROL64(_w111,1); \
  uint64_t _w132 = (_w119^_w131); \
  uint64_t _w133 = (_w101^_w125); \
  uint64_t _w134 = (_w57^_w126); \
  uint64_t _w135 = ROL64(_w134,1); \
  uint64_t _w136 = (_w58&0xFFFF7FFFFFFDBFFFULL); \
  uint64_t _w137 = (_w128&0xFFFF7FFFFFFDBFFFULL); \
  uint64_t _w138 = (_w136^_w137); \
  uint64_t _w139 = (_w138&0xFFFF7FFFFFFDBFFFULL)|0x0000800000020000ULL; \
  uint64_t _w140 = ROL64(_w139,62); \
  uint64_t _w141 = (_w60^_w130); \
  uint64_t _w142 = ROL64(_w141,28); \
  uint64_t _w143 = (_w62^_w132); \
  uint64_t _w144 = ROL64(_w143,27); \
  uint64_t _w145 = (_w64^_w125); \
  uint64_t _w146 = ROL64(_w145,36); \
  uint64_t _w147 = (_w66^_w126); \
  uint64_t _w148 = ROL64(_w147,44); \
  uint64_t _w149 = (_w68^_w128); \
  uint64_t _w150 = ROL64(_w149,6); \
  uint64_t _w151 = (_w70^_w130); \
  uint64_t _w152 = ROL64(_w151,55); \
  uint64_t _w153 = (_w72^_w132); \
  uint64_t _w154 = ROL64(_w153,20); \
  uint64_t _w155 = (_w74^_w125); \
  uint64_t _w156 = ROL64(_w155,3); \
  uint64_t _w157 = (_w76^_w126); \
  uint64_t _w158 = ROL64(_w157,10); \
  uint64_t _w159 = (_w77&0xFFFFC9E3FFFFDB9FULL); \
  uint64_t _w160 = (_w128&0xFFFFC9E3FFFFDB9FULL); \
  uint64_t _w161 = (_w159^_w160); \
  uint64_t _w162 = (_w161&0xFFFFC9E3FFFFDB9FULL)|0x0000120000002420ULL; \
  uint64_t _w163 = ROL64(_w162,43); \
  uint64_t _w164 = ((_w79&0x0400000000000000ULL)^0x0400000000000000ULL)|((_w130&0xF800000000000007ULL)^0x0000000000000002ULL)|0x0044B61C00003470ULL; \
  uint64_t _w165 = ROL64(_w164,25); \
  uint64_t _w166 = (_w81^_w132); \
  uint64_t _w167 = ROL64(_w166,39); \
  uint64_t _w168 = (_w83^_w125); \
  uint64_t _w169 = ROL64(_w168,41); \
  uint64_t _w170 = (_w85^_w126); \
  uint64_t _w171 = ROL64(_w170,45); \
  uint64_t _w172 = (_w86&0xFFFBFF7DFF7FF7F7ULL); \
  uint64_t _w173 = (_w128&0xFFFBFF7DFF7FF7F7ULL); \
  uint64_t _w174 = (_w172^_w173); \
  uint64_t _w175 = (_w174&0xFFFBFF7DFF7FF7F7ULL)|0x0004008200800000ULL; \
  uint64_t _w176 = ROL64(_w175,15); \
  uint64_t _w177 = (_w88^_w130); \
  uint64_t _w178 = ROL64(_w177,21); \
  uint64_t _w179 = (_w90^_w132); \
  uint64_t _w180 = ROL64(_w179,8); \
  uint64_t _w181 = (_w92^_w125); \
  uint64_t _w182 = ROL64(_w181,18); \
  uint64_t _w183 = (_w94^_w126); \
  uint64_t _w184 = ROL64(_w183,2); \
  uint64_t _w185 = (_w96^_w128); \
  uint64_t _w186 = ROL64(_w185,61); \
  uint64_t _w187 = (_w98^_w130); \
  uint64_t _w188 = ROL64(_w187,56); \
  uint64_t _w189 = (_w100^_w132); \
  uint64_t _w190 = ROL64(_w189,14); \
  uint64_t _w191 = ((~(_w148))&(_w163)); \
  uint64_t _w192 = (_w133^_w191); \
  uint64_t _w193 = ((~(_w163))&(_w178)); \
  uint64_t _w194 = (_w148^_w193); \
  uint64_t _w195 = ((~(_w178))&(_w190)); \
  uint64_t _w196 = (_w163^_w195); \
  uint64_t _w197 = ((~(_w190))&(_w133)); \
  uint64_t _w198 = (_w178^_w197); \
  uint64_t _w199 = ((~(_w133))&(_w148)); \
  uint64_t _w200 = (_w190^_w199); \
  uint64_t _w201 = ((~(_w154))&(_w156)); \
  uint64_t _w202 = (_w142^_w201); \
  uint64_t _w203 = ((~(_w156))&(_w171)); \
  uint64_t _w204 = (_w154^_w203); \
  uint64_t _w205 = ((~(_w171))&(_w186)); \
  uint64_t _w206 = (_w156^_w205); \
  uint64_t _w207 = ((~(_w186))&(_w142)); \
  uint64_t _w208 = (_w171^_w207); \
  uint64_t _w209 = ((~(_w142))&(_w154)); \
  uint64_t _w210 = (_w186^_w209); \
  uint64_t _w211 = ((~(_w150))&(_w165)); \
  uint64_t _w212 = (_w135^_w211); \
  uint64_t _w213 = (_w180&0x0000000000000690ULL)|((~_w165)&0x000000000FF80000ULL)|0xC7FFFF9710057003ULL; \
  uint64_t _w214 = (_w150^_w213); \
  uint64_t _w215 = ((~(_w180))&(_w182)); \
  uint64_t _w216 = (_w165&0x000000000FF80000ULL)|((_w215&0x00000000000207FCULL)^0x000000000000016CULL)|0x38000068E0008800ULL; \
  uint64_t _w217 = ((~(_w182))&(_w135)); \
  uint64_t _w218 = (_w180^_w217); \
  uint64_t _w219 = ((~(_w135))&(_w150)); \
  uint64_t _w220 = (_w182^_w219); \
  uint64_t _w221 = ((~(_w146))&(_w158)); \
  uint64_t _w222 = (_w144^_w221); \
  uint64_t _w223 = ((~(_w158))&(_w176)); \
  uint64_t _w224 = (_w146^_w223); \
  uint64_t _w225 = ((~(_w176))&(_w188)); \
  uint64_t _w226 = (_w158^_w225); \
  uint64_t _w227 = (_w144&0x000000003FE00000ULL)|((~_w188)&0x07FC000000000000ULL)|0xF803BB6FC01ABFFFULL; \
  uint64_t _w228 = (_w176^_w227); \
  uint64_t _w229 = ((~(_w144))&(_w146)); \
  uint64_t _w230 = (_w188&0x07FC000000000000ULL)|(_w229&0x000000103FE00000ULL)|0x0000448000054000ULL; \
  uint64_t _w231 = (_w167&0x000001BE00000000ULL)|((~_w152)&0x03FE000000000000ULL)|0xFC00DC01FFFD5FFFULL; \
  uint64_t _w232 = (_w140^_w231); \
  uint64_t _w233 = ((~(_w167))&(_w169)); \
  uint64_t _w234 = (_w152&0x03FE000000000000ULL)|((_w233&0x000103FE00000000ULL)^0x0000024000000000ULL)|0x000020000002A000ULL; \
  uint64_t _w235 = ((~(_w169))&(_w184)); \
  uint64_t _w236 = (_w167^_w235); \
  uint64_t _w237 = ((~(_w184))&(_w140)); \
  uint64_t _w238 = (_w169^_w237); \
  uint64_t _w239 = ((~(_w140))&(_w152)); \
  uint64_t _w240 = (_w184&0xF00000000000000FULL)|((_w239&0x03FE024000022000ULL)^0x01D2024000022000ULL)|0x04009083D4F90300ULL; \
  uint64_t _w241 = (_w192^0x0000000000008082ULL); \
  uint64_t _w242 = (_w241^_w202); \
  uint64_t _w243 = (_w242^_w212); \
  uint64_t _w244 = (_w243^_w222); \
  uint64_t _w245 = (_w244^_w232); \
  uint64_t _w246 = (_w194^_w204); \
  uint64_t _w247 = (_w246^_w214); \
  uint64_t _w248 = (_w247^_w224); \
  uint64_t _w249 = (_w248^_w234); \
  uint64_t _w250 = (_w196^_w206); \
  uint64_t _w251 = (_w250^_w216); \
  uint64_t _w252 = (_w251^_w226); \
  uint64_t _w253 = (_w252^_w236); \
  uint64_t _w254 = (_w198^_w208); \
  uint64_t _w255 = (_w254^_w218); \
  uint64_t _w256 = (_w255^_w228); \
  uint64_t _w257 = (_w256^_w238); \
  uint64_t _w258 = (_w200^_w210); \
  uint64_t _w259 = (_w258^_w220); \
  uint64_t _w260 = (_w259^_w230); \
  uint64_t _w261 = (_w260^_w240); \
  uint64_t _w262 = ROL64(_w249,1); \
  uint64_t _w263 = (_w261^_w262); \
  uint64_t _w264 = ROL64(_w253,1); \
  uint64_t _w265 = (_w245^_w264); \
  uint64_t _w266 = ROL64(_w257,1); \
  uint64_t _w267 = (_w249^_w266); \
  uint64_t _w268 = ROL64(_w261,1); \
  uint64_t _w269 = (_w253^_w268); \
  uint64_t _w270 = ROL64(_w245,1); \
  uint64_t _w271 = (_w257^_w270); \
  uint64_t _w272 = (_w241^_w263); \
  uint64_t _w273 = (_w194^_w265); \
  uint64_t _w274 = ROL64(_w273,1); \
  uint64_t _w275 = (_w196^_w267); \
  uint64_t _w276 = ROL64(_w275,62); \
  uint64_t _w277 = (_w198^_w269); \
  uint64_t _w278 = ROL64(_w277,28); \
  uint64_t _w279 = (_w200^_w271); \
  uint64_t _w280 = ROL64(_w279,27); \
  uint64_t _w281 = (_w202^_w263); \
  uint64_t _w282 = ROL64(_w281,36); \
  uint64_t _w283 = (_w204^_w265); \
  uint64_t _w284 = ROL64(_w283,44); \
  uint64_t _w285 = (_w206^_w267); \
  uint64_t _w286 = ROL64(_w285,6); \
  uint64_t _w287 = (_w208^_w269); \
  uint64_t _w288 = ROL64(_w287,55); \
  uint64_t _w289 = (_w210^_w271); \
  uint64_t _w290 = ROL64(_w289,20); \
  uint64_t _w291 = (_w212^_w263); \
  uint64_t _w292 = ROL64(_w291,3); \
  uint64_t _w293 = (_w214^_w265); \
  uint64_t _w294 = ROL64(_w293,10); \
  uint64_t _w295 = (_w216^_w267); \
  uint64_t _w296 = ROL64(_w295,43); \
  uint64_t _w297 = (_w218^_w269); \
  uint64_t _w298 = ROL64(_w297,25); \
  uint64_t _w299 = (_w220^_w271); \
  uint64_t _w300 = ROL64(_w299,39); \
  uint64_t _w301 = (_w222^_w263); \
  uint64_t _w302 = ROL64(_w301,41); \
  uint64_t _w303 = (_w224^_w265); \
  uint64_t _w304 = ROL64(_w303,45); \
  uint64_t _w305 = (_w226^_w267); \
  uint64_t _w306 = ROL64(_w305,15); \
  uint64_t _w307 = (_w228^_w269); \
  uint64_t _w308 = ROL64(_w307,21); \
  uint64_t _w309 = (_w230^_w271); \
  uint64_t _w310 = ROL64(_w309,8); \
  uint64_t _w311 = (_w232^_w263); \
  uint64_t _w312 = ROL64(_w311,18); \
  uint64_t _w313 = (_w234^_w265); \
  uint64_t _w314 = ROL64(_w313,2); \
  uint64_t _w315 = (_w236^_w267); \
  uint64_t _w316 = ROL64(_w315,61); \
  uint64_t _w317 = (_w238^_w269); \
  uint64_t _w318 = ROL64(_w317,56); \
  uint64_t _w319 = (_w240^_w271); \
  uint64_t _w320 = ROL64(_w319,14); \
  uint64_t _a[25]; \
  uint64_t _w321 = ((~(_w284))&(_w296)); \
  uint64_t _w322 = (_w272^_w321); \
  uint64_t _w323 = (_w322^0x800000000000808AULL); \
  _a[0] = _w323; \
  uint64_t _w324 = ((~(_w296))&(_w308)); \
  uint64_t _w325 = (_w284^_w324); \
  _a[1] = _w325; \
  uint64_t _w326 = ((~(_w308))&(_w320)); \
  uint64_t _w327 = (_w296^_w326); \
  _a[2] = _w327; \
  uint64_t _w328 = ((~(_w320))&(_w272)); \
  uint64_t _w329 = (_w308^_w328); \
  _a[3] = _w329; \
  uint64_t _w330 = ((~(_w272))&(_w284)); \
  uint64_t _w331 = (_w320^_w330); \
  _a[4] = _w331; \
  uint64_t _w332 = ((~(_w290))&(_w292)); \
  uint64_t _w333 = (_w278^_w332); \
  _a[5] = _w333; \
  uint64_t _w334 = ((~(_w292))&(_w304)); \
  uint64_t _w335 = (_w290^_w334); \
  _a[6] = _w335; \
  uint64_t _w336 = ((~(_w304))&(_w316)); \
  uint64_t _w337 = (_w292^_w336); \
  _a[7] = _w337; \
  uint64_t _w338 = ((~(_w316))&(_w278)); \
  uint64_t _w339 = (_w304^_w338); \
  _a[8] = _w339; \
  uint64_t _w340 = ((~(_w278))&(_w290)); \
  uint64_t _w341 = (_w316^_w340); \
  _a[9] = _w341; \
  uint64_t _w342 = ((~(_w286))&(_w298)); \
  uint64_t _w343 = (_w274^_w342); \
  _a[10] = _w343; \
  uint64_t _w344 = ((~(_w298))&(_w310)); \
  uint64_t _w345 = (_w286^_w344); \
  _a[11] = _w345; \
  uint64_t _w346 = ((~(_w310))&(_w312)); \
  uint64_t _w347 = (_w298^_w346); \
  _a[12] = _w347; \
  uint64_t _w348 = ((~(_w312))&(_w274)); \
  uint64_t _w349 = (_w310^_w348); \
  _a[13] = _w349; \
  uint64_t _w350 = ((~(_w274))&(_w286)); \
  uint64_t _w351 = (_w312^_w350); \
  _a[14] = _w351; \
  uint64_t _w352 = ((~(_w282))&(_w294)); \
  uint64_t _w353 = (_w280^_w352); \
  _a[15] = _w353; \
  uint64_t _w354 = ((~(_w294))&(_w306)); \
  uint64_t _w355 = (_w282^_w354); \
  _a[16] = _w355; \
  uint64_t _w356 = ((~(_w306))&(_w318)); \
  uint64_t _w357 = (_w294^_w356); \
  _a[17] = _w357; \
  uint64_t _w358 = ((~(_w318))&(_w280)); \
  uint64_t _w359 = (_w306^_w358); \
  _a[18] = _w359; \
  uint64_t _w360 = ((~(_w280))&(_w282)); \
  uint64_t _w361 = (_w318^_w360); \
  _a[19] = _w361; \
  uint64_t _w362 = ((~(_w288))&(_w300)); \
  uint64_t _w363 = (_w276^_w362); \
  _a[20] = _w363; \
  uint64_t _w364 = ((~(_w300))&(_w302)); \
  uint64_t _w365 = (_w288^_w364); \
  _a[21] = _w365; \
  uint64_t _w366 = ((~(_w302))&(_w314)); \
  uint64_t _w367 = (_w300^_w366); \
  _a[22] = _w367; \
  uint64_t _w368 = ((~(_w314))&(_w276)); \
  uint64_t _w369 = (_w302^_w368); \
  _a[23] = _w369; \
  uint64_t _w370 = ((~(_w276))&(_w288)); \
  uint64_t _w371 = (_w314^_w370); \
  _a[24] = _w371; \
  KECCAK_FULL_ROUND(_a, 0x8000000080008000ULL); \
  KECCAK_FULL_ROUND(_a, 0x000000000000808BULL); \
  KECCAK_FULL_ROUND(_a, 0x0000000080000001ULL); \
  KECCAK_LAST4_ROUND(_a, 0x8000000080008081ULL, x0, x1, x2, x3); \
} while(0)

#define IS_DP(x0, x1) (((x0)==0ULL) && (((x1)&0x0000FFFFFFFFFFFFULL)==0ULL) && ((((x1)>>48)&0x7FULL)<126ULL))
#define TAG47(x2, x3) (((x2) ^ (x3)) & 0x00007FFFFFFFFFFFULL)
#define U128_INC(lo, hi) do { (lo) += 1ULL; if ((lo) == 0ULL) (hi) += 1ULL; } while(0)
#define U128_SUB(alo, ahi, blo, bhi, rlo, rhi) do { \
  uint64_t _bo = (uint64_t)((alo) < (blo)); (rlo) = (alo) - (blo); (rhi) = (ahi) - (bhi) - _bo; \
} while(0)
#define U128_GE(alo, ahi, blo, bhi) (((ahi) > (bhi)) || (((ahi) == (bhi)) && ((alo) >= (blo))))
#define EQ256(a0,a1,a2,a3, b0,b1,b2,b3) (((a0)==(b0)) && ((a1)==(b1)) && ((a2)==(b2)) && ((a3)==(b3)))
#define SEED_FROM_TID(s0,s1,s2,s3, tid, o0,o1,o2,o3) do { \
  (o0)=(s0)^(uint64_t)(tid); (o1)=(s1)^0x9E3779B97F4A7C15ULL; (o2)=(s2)^0xBF58476D1CE4E5B9ULL; (o3)=(s3)^0x94D049BB133111EBULL; \
} while(0)
#define CL5_RECONSTRUCT_M2(x0,x1,x2,x3, m2) do { \
  uint64_t _rb10=(((x3)>>8)&3ULL)|((((x3)>>10)&63ULL)<<58); \
  uint64_t _rb11=(((x3)>>16)&3ULL)|((((x3)>>18)&63ULL)<<58); \
  uint64_t _rb12=(((x3)>>24)&3ULL)|((((x3)>>26)&63ULL)<<58); \
  uint64_t _rb13=(((x3)>>32)&3ULL)|((((x3)>>34)&63ULL)<<58); \
  uint64_t _rb14=(((x3)>>40)&3ULL)|((((x3)>>42)&63ULL)<<58); \
  uint64_t _rb31=(((x3)>>48)&3ULL)|((((x3)>>50)&63ULL)<<58); \
  uint64_t _rb34=(((x3)>>56)&3ULL)|((((x3)>>58)&63ULL)<<58); \
  uint64_t _rc12=0x4C40369E05C26C69ULL^((~_rb31)&0xF3FFFFFFFFFFFFFEULL)^((~_rb34)&0xA3FFFFFFFFFFFFFFULL); \
  uint64_t _rb00=0x9C13F01324B3FE60ULL^ROL64(_rb13,28)^ROL64((x1),61)^ROL64(_rb34,23); \
  uint64_t _rb01=0xF2B86D1605BA4653ULL^ROL64(_rb14,37)^ROL64((x2),3); \
  uint64_t _rb02p=0xFD82E605CE922240ULL^ROL64(_rb10,21)^ROL64(_rb31,20); \
  uint64_t _rb03p=0xA62AE071E125DE12ULL^ROL64(_rb11,7); \
  uint64_t _rb04=0xF92DEDAD80B9E577ULL^ROL64(_rb12,56)^ROL64((x0),19); \
  uint64_t _rt012=(x0)^(x1)^(x2)^_rc12; \
  uint64_t _rrhs=(_rb00^_rb01^_rb02p^_rb03p^_rb04^ROL64(_rt012,52)^0x02426DD105835B5CULL)&0x03FFFFFFFFFFFFFCULL; \
  uint64_t _rr12=ROL64(_rrhs,12); \
  uint64_t _rv3=((x3)&0xFFULL)<<6; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x000000000001C000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x00000000000E0000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0000000000700000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0000000003800000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x000000001C000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x00000000E0000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0000000700000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0000003800000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x000001C000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x00000E0000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0000700000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0003800000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x001C000000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x00E0000000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0700000000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x3800000000000000ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0xC000000000000001ULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x000000000000000EULL; \
  _rv3|=(ROL64(_rv3,3)^_rr12)&0x0000000000000030ULL; \
  uint64_t _rv4=_rt012^_rv3; \
  uint64_t _rb02=_rb02p^ROL64(_rv3,55); uint64_t _rb03=_rb03p^ROL64(_rv4,52); \
  (m2)[0]=_rb00^0xA803D1249E7FFAF0ULL; (m2)[1]=ROL64(_rb02,63)^0x02FD97D84CAB2E47ULL; \
  (m2)[2]=ROL64(_rb04,2)^0x09D6D3A4BAAB967DULL; (m2)[3]=ROL64(_rb01,36)^0xF8222E7A7744BA17ULL; \
  (m2)[4]=ROL64(_rb03,37)^0x7FCC65CABD8341BDULL; (m2)[5]=ROL64(_rb13,28)^0x5D5866914B1DF191ULL; \
  (m2)[6]=ROL64(_rb10,20)^0x4FC6323713123929ULL; (m2)[7]=ROL64(_rb12,58)^0xAC389E28E398316EULL; \
  (m2)[8]=ROL64(_rb14,9)^0x5C518C54EF15CBA4ULL; (m2)[9]=ROL64(_rb11,44)^0x6DE62B4DE4353BE3ULL; \
  (m2)[10]=ROL64((x1),61)^0x016294334274746BULL; (m2)[11]=ROL64(_rv3,54)^0x143C86558EAD9073ULL; \
  (m2)[12]=ROL64((x0),21)^0xD53E840127D626D7ULL; (m2)[13]=ROL64((x2),39)^0xD99BB62528AF6C94ULL; \
  (m2)[14]=ROL64(_rv4,25)^0xC0BCAFBF0C30624DULL; (m2)[15]=ROL64(_rb34,23)^0x9AD25EDD73FAEA44ULL; \
  (m2)[16]=ROL64(_rb31,19)^0x867CB2647C134DB5ULL; \
} while(0)

uint32_t sha3_r7_find_collision(void) {
  uint64_t seed[4];
  independent_uniform_random256(seed);
  uint64_t s0=seed[0], s1=seed[1], s2=seed[2], s3=seed[3];
  g_col_found = 0u;
  uint32_t dp_cnt = 0u, cur_tid = 0u, match_tid_a = 0u, match_tid_b = 0u, has_match = 0u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL, tr_ep_lo = 0ULL, tr_ep_hi = 0ULL;
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  uint32_t sub_ep = 0u;
  uint64_t oh = 1ULL;
  uint64_t x0, x1, x2, x3;
  SEED_FROM_TID(s0, s1, s2, s3, cur_tid, x0, x1, x2, x3);

  /* Phase 2: U-step temporal-batched DP walk (100% macro-inlined, zero calls) */
  for (;;) {
    uint64_t sx0 = x0, sx1 = x1, sx2 = x2, sx3 = x3;
    uint8_t hit = 0u;
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit = (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    SHA3_STEP_F(x0, x1, x2, x3);
    { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8) | (uint8_t)(x0 >> 16); hit |= (uint8_t)(_z == 0u); }
    uint8_t ep_flag = (uint8_t)(oh >> 63);
    oh <<= 1;
    if ((uint8_t)(hit | ep_flag) != 0u) {
      if (hit != 0u) {
        if (U128_GE(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
        U128_INC(s2_lo, s2_hi);
        uint64_t rx0 = sx0, rx1 = sx1, rx2 = sx2, rx3 = sx3;
        uint32_t restarted = 0u;
        for (uint32_t u = 0u; u < BATCH_U; u += 1u) {
          SHA3_STEP_F(rx0, rx1, rx2, rx3);
          if (IS_DP(rx0, rx1)) {
            if (dp_cnt >= R_MAX || cur_tid + 1u >= MAX_TIDS) goto walk_done;
            g_dp[dp_cnt] = (TAG47(rx2, rx3) << 17) | (uint64_t)(cur_tid & 0x1FFFFu);
            dp_cnt += 1u;
            cur_tid += 1u;
            SEED_FROM_TID(s0, s1, s2, s3, cur_tid, rx0, rx1, rx2, rx3);
            tr_ep_lo = 0ULL; tr_ep_hi = 0ULL;
            restarted = 1u;
          }
        }
        if (restarted != 0u) { x0 = rx0; x1 = rx1; x2 = rx2; x3 = rx3; }
      }
      if (ep_flag != 0u) {
        oh = 1ULL;
        sub_ep += 1u;
        if (sub_ep == SUB_EP_MAX) {
          sub_ep = 0u;
          U128_INC(ep_lo, ep_hi);
          if (U128_GE(ep_lo, ep_hi, N_EPOCHS_LO, N_EPOCHS_HI)) goto walk_done;
          U128_INC(tr_ep_lo, tr_ep_hi);
          if (U128_GE(tr_ep_lo, tr_ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
            if (cur_tid + 1u >= MAX_TIDS) goto walk_done;
            cur_tid += 1u;
            SEED_FROM_TID(s0, s1, s2, s3, cur_tid, x0, x1, x2, x3);
            tr_ep_lo = 0ULL; tr_ep_hi = 0ULL;
          }
        }
      }
    }
  }
walk_done:

  /* Phase 3: In-place deterministic heapsort on g_dp[0..dp_cnt-1] & adjacent tag scan */
  if (dp_cnt > 1u) {
    uint32_t n = dp_cnt;
    for (uint32_t start = n >> 1; start > 0u; ) {
      start -= 1u;
      uint32_t root = start;
      while ((root << 1) + 1u < n) {
        uint32_t ch = (root << 1) + 1u;
        uint64_t v_ch = g_dp[ch];
        if (ch + 1u < n) {
          uint64_t v_r = g_dp[ch + 1u];
          if (v_r > v_ch) { ch += 1u; v_ch = v_r; }
        }
        uint64_t v_rt = g_dp[root];
        if (v_rt < v_ch) { g_dp[root] = v_ch; g_dp[ch] = v_rt; root = ch; }
        else { break; }
      }
    }
    for (uint32_t end = n - 1u; end > 0u; end -= 1u) {
      uint64_t v0 = g_dp[0], ve = g_dp[end];
      g_dp[end] = v0; g_dp[0] = ve;
      uint32_t root = 0u;
      while ((root << 1) + 1u < end) {
        uint32_t ch = (root << 1) + 1u;
        uint64_t v_ch = g_dp[ch];
        if (ch + 1u < end) {
          uint64_t v_r = g_dp[ch + 1u];
          if (v_r > v_ch) { ch += 1u; v_ch = v_r; }
        }
        uint64_t v_rt = g_dp[root];
        if (v_rt < v_ch) { g_dp[root] = v_ch; g_dp[ch] = v_rt; root = ch; }
        else { break; }
      }
    }
    for (uint32_t i = 0u; i + 1u < dp_cnt; i += 1u) {
      uint64_t va = g_dp[i], vb = g_dp[i + 1u];
      if ((va >> 17) == (vb >> 17)) {
        match_tid_a = (uint32_t)(va & 0x1FFFFu);
        match_tid_b = (uint32_t)(vb & 0x1FFFFu);
        if (match_tid_a != match_tid_b) { has_match = 1u; break; }
      }
    }
  }

  /* Phase 4: 100% macro-inlined checkpointed retrace (1 pair, <= 2*L_cap + 14*DELTA steps) */
  if (has_match != 0u) {
    uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
    uint64_t dpa0 = 0ULL, dpa1 = 0ULL, dpa2 = 0ULL, dpa3 = 0ULL;
    uint64_t dpb0 = 0ULL, dpb1 = 0ULL, dpb2 = 0ULL, dpb3 = 0ULL;
    uint32_t ok_a = 0u, ok_b = 0u;
    /* Pass 1: record <= 256 checkpoints every DELTA_EP epochs for trail a (slots 0..255) and trail b (slots 256..511) */
    for (uint32_t side = 0u; side < 2u; side += 1u) {
      uint32_t tid = (side == 0u) ? match_tid_a : match_tid_b;
      uint32_t base = (side == 0u) ? 0u : 256u;
      uint64_t wx0, wx1, wx2, wx3;
      SEED_FROM_TID(s0, s1, s2, s3, tid, wx0, wx1, wx2, wx3);
      uint64_t len_lo = 0ULL, len_hi = 0ULL, ep_c_lo = 0ULL, ep_c_hi = 0ULL, nxt_ck_lo = 0ULL, nxt_ck_hi = 0ULL;
      uint32_t ck_idx = 0u, hit_dp = 0u;
      while (!U128_GE(ep_c_lo, ep_c_hi, LCAP_EP_LO, LCAP_EP_HI)) {
        if (ck_idx < 256u && U128_GE(ep_c_lo, ep_c_hi, nxt_ck_lo, nxt_ck_hi)) {
          uint32_t sl = base + ck_idx;
          g_ckpt[sl][0] = wx0; g_ckpt[sl][1] = wx1; g_ckpt[sl][2] = wx2; g_ckpt[sl][3] = wx3;
          ck_idx += 1u;
          uint64_t nl = nxt_ck_lo + DELTA_EP_LO;
          nxt_ck_hi = nxt_ck_hi + DELTA_EP_HI + (uint64_t)(nl < nxt_ck_lo);
          nxt_ck_lo = nl;
        }
        for (uint64_t st = 0ULL; st < EPOCH_STEPS; st += 1ULL) {
          SHA3_STEP_F(wx0, wx1, wx2, wx3);
          U128_INC(len_lo, len_hi);
          if (IS_DP(wx0, wx1)) { hit_dp = 1u; break; }
        }
        if (hit_dp != 0u) break;
        U128_INC(ep_c_lo, ep_c_hi);
      }
      if (side == 0u) { la_lo=len_lo; la_hi=len_hi; dpa0=wx0; dpa1=wx1; dpa2=wx2; dpa3=wx3; ok_a=hit_dp; }
      else { lb_lo=len_lo; lb_hi=len_hi; dpb0=wx0; dpb1=wx1; dpb2=wx2; dpb3=wx3; ok_b=hit_dp; }
    }
    if (ok_a != 0u && ok_b != 0u && EQ256(dpa0, dpa1, dpa2, dpa3, dpb0, dpb1, dpb2, dpb3)) {
      uint32_t base_a = 0u, base_b = 256u;
      if (!U128_GE(la_lo, la_hi, lb_lo, lb_hi)) {
        uint64_t t1 = la_lo, t2 = la_hi; la_lo = lb_lo; la_hi = lb_hi; lb_lo = t1; lb_hi = t2;
        base_a = 256u; base_b = 0u;
      }
      uint64_t dlo, dhi;
      U128_SUB(la_lo, la_hi, lb_lo, lb_hi, dlo, dhi);
      uint64_t step_lo[8], step_hi[8];
      step_lo[0] = DELTA_LO; step_hi[0] = DELTA_HI;
      for (uint32_t b = 1u; b < 8u; b += 1u) {
        step_lo[b] = step_lo[b - 1u] << 1;
        step_hi[b] = (step_hi[b - 1u] << 1) | (step_lo[b - 1u] >> 63);
      }
      /* Pass 2: 10 checkpoint-advances (bs=0 initial align, bs=1..8 binary search, bs=9 final align) */
      uint32_t lo_c = 0u, hi_c = 255u, robin = 0u;
      uint64_t ax0 = 0ULL, ax1 = 0ULL, ax2 = 0ULL, ax3 = 0ULL;
      uint64_t bx0 = 0ULL, bx1 = 0ULL, bx2 = 0ULL, bx3 = 0ULL;
      for (uint32_t bs = 0u; bs < 10u; bs += 1u) {
        uint32_t q_idx = (bs == 0u) ? 0u : ((bs < 9u) ? ((lo_c + hi_c) >> 1) : lo_c);
        uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
        uint32_t mv = q_idx;
        for (uint32_t b = 0u; b < 8u; b += 1u) {
          if ((mv & 1u) != 0u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
          uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
        }
        if (bs >= 1u && bs < 9u && U128_GE(mlo, mhi, lb_lo, lb_hi)) { hi_c = q_idx; continue; }
        uint64_t tlo = dlo + mlo, thi = dhi + mhi + (uint64_t)(tlo < dlo);
        uint64_t clo = 0ULL, chi = 0ULL;
        uint32_t c_idx = 0u, bit = 128u;
        for (uint32_t bi = 8u; bi > 0u; bi -= 1u) {
          uint32_t b = bi - 1u;
          uint64_t nlo = clo + step_lo[b];
          uint64_t nhi = chi + step_hi[b] + (uint64_t)(nlo < clo);
          if (U128_GE(tlo, thi, nlo, nhi)) { clo = nlo; chi = nhi; c_idx |= bit; }
          bit >>= 1;
        }
        uint32_t sl_a = base_a + c_idx;
        uint64_t qx0 = g_ckpt[sl_a][0], qx1 = g_ckpt[sl_a][1], qx2 = g_ckpt[sl_a][2], qx3 = g_ckpt[sl_a][3];
        uint64_t rlo, rhi;
        U128_SUB(tlo, thi, clo, chi, rlo, rhi);
        if (U128_GE(rlo, rhi, DELTA_LO, DELTA_HI)) { rlo = DELTA_LO; rhi = DELTA_HI; }
        uint64_t ilo = 0ULL, ihi = 0ULL;
        while (!U128_GE(ilo, ihi, rlo, rhi)) {
          SHA3_STEP_F(qx0, qx1, qx2, qx3);
          U128_INC(ilo, ihi);
        }
        uint32_t sl_b = base_b + q_idx;
        uint64_t px0 = g_ckpt[sl_b][0], px1 = g_ckpt[sl_b][1], px2 = g_ckpt[sl_b][2], px3 = g_ckpt[sl_b][3];
        if (bs == 0u) {
          if (EQ256(qx0, qx1, qx2, qx3, px0, px1, px2, px3)) { robin = 1u; break; }
        } else if (bs < 9u) {
          if (EQ256(qx0, qx1, qx2, qx3, px0, px1, px2, px3)) { hi_c = q_idx; } else { lo_c = q_idx; }
        } else {
          ax0 = qx0; ax1 = qx1; ax2 = qx2; ax3 = qx3;
          bx0 = px0; bx1 = px1; bx2 = px2; bx3 = px3;
        }
      }
      /* Pass 3: Lockstep walk (<= 2*DELTA steps) to exact collision pair (xa, xb) */
      if (robin == 0u) {
        uint64_t lim_lo = DELTA_LO << 1, lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63);
        uint64_t ilo = 0ULL, ihi = 0ULL;
        while (!U128_GE(ilo, ihi, lim_lo, lim_hi)) {
          uint64_t na0 = ax0, na1 = ax1, na2 = ax2, na3 = ax3;
          uint64_t nb0 = bx0, nb1 = bx1, nb2 = bx2, nb3 = bx3;
          SHA3_STEP_F(na0, na1, na2, na3);
          SHA3_STEP_F(nb0, nb1, nb2, nb3);
          if (EQ256(na0, na1, na2, na3, nb0, nb1, nb2, nb3)) {
            if (!EQ256(ax0, ax1, ax2, ax3, bx0, bx1, bx2, bx3)) {
              g_col_xa[0]=ax0; g_col_xa[1]=ax1; g_col_xa[2]=ax2; g_col_xa[3]=ax3;
              g_col_xb[0]=bx0; g_col_xb[1]=bx1; g_col_xb[2]=bx2; g_col_xb[3]=bx3;
              CL5_RECONSTRUCT_M2(ax0, ax1, ax2, ax3, g_col_m2a);
              CL5_RECONSTRUCT_M2(bx0, bx1, bx2, bx3, g_col_m2b);
              g_col_found = 1u;
            }
            break;
          }
          ax0=na0; ax1=na1; ax2=na2; ax3=na3;
          bx0=nb0; bx1=nb1; bx2=nb2; bx3=nb3;
          U128_INC(ilo, ihi);
        }
      }
    }
  }
  return g_col_found;
}
```

## 9. Appendix B: Freestanding ISO C99 Preprocessor (`preproc_sha3_r7.c`)
```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for SHA3-256 r=7.
 * Stage 1: Exhaustively scans ctr = 0 .. 2147483647 (PRE_N = 2147483648) over 136-byte M_1 = (ctr, 0..0)
 *          to produce exact M1_CTR_STAR (g_pre_out_ctr) and S_1 (g_pre_out_s1[25]).
 * Stage 2: Deterministic 3-pass bitwise coordinate descent over (c10_t[2..57], c12_t[0..63])
 *          (<= 1 + 3*(56+64) = 361 SYM_EVAL_R1R2 evaluations) to produce (g_pre_out_c10, g_pre_out_c12).
 * Zero libc, zero FP, zero helper calls, zero variable shifts, zero mul/div. */
#include <stdint.h>

#define PRE_ROUNDS 7u
#define PRE_N      2147483648ULL
#define Z8_ACT_M   0xFC00000000000003ULL
#define Z8_FRZ_M   0x03FFFFFFFFFFFFFCULL
#define P_FM2      0xE00000000000001FULL
#define P_FM3      0x00000000000003FCULL
#define P_FM4      0x000FF00000000000ULL
#define P_ROL64(x,n) (((uint64_t)(x)<<(n))|((uint64_t)(x)>>(64-(n))))
static const uint64_t P_RC[7] = {
  0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
  0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL
};
#define P_POP64(v, out) do { \
  uint64_t _pv = (v); uint32_t _pc = 0u; \
  for (uint32_t _pb = 0u; _pb < 64u; _pb += 1u) { _pc += (uint32_t)(_pv & 1ULL); _pv >>= 1; } \
  (out) = _pc; \
} while(0)
#define SYM_XOR(av, ac, bv, bc, ov, oc, cost) do { \
  uint64_t _av = (av), _ac = (ac), _bv = (bv), _bc = (bc), _nv = _av | _bv; \
  uint32_t _sp; P_POP64(_av & _bv, _sp); (cost) += _sp; \
  (ov) = _nv; (oc) = (_ac ^ _bc) & (~_nv); \
} while(0)
#define SYM_ANDN(av, ac, bv, bc, ov, oc, cost) do { \
  uint64_t _av = (av), _ac = (ac), _bv = (bv), _bc = (bc), _bo = _av & _bv; \
  uint32_t _sp; P_POP64(_bo, _sp); (cost) += _sp; \
  uint64_t _a0 = (~_av) & (~_ac), _b1 = (~_bv) & _bc; \
  (ov) = _bo | (_a0 & _bv) | (_b1 & _av); (oc) = _a0 & _b1; \
} while(0)
#define SYM_CHI_LANE(sv, sc, dv, dc, i0, i1, i2, cost) do { \
  uint64_t _chv, _chc; \
  SYM_ANDN((sv)[i1], (sc)[i1], (sv)[i2], (sc)[i2], _chv, _chc, cost); \
  SYM_XOR((sv)[i0], (sc)[i0], _chv, _chc, (dv)[i0], (dc)[i0], cost); \
} while(0)
#define SYM_CHI_ROW(sv, sc, dv, dc, y, cost) do { \
  SYM_CHI_LANE(sv, sc, dv, dc, (y)+0, (y)+1, (y)+2, cost); \
  SYM_CHI_LANE(sv, sc, dv, dc, (y)+1, (y)+2, (y)+3, cost); \
  SYM_CHI_LANE(sv, sc, dv, dc, (y)+2, (y)+3, (y)+4, cost); \
  SYM_CHI_LANE(sv, sc, dv, dc, (y)+3, (y)+4, (y)+0, cost); \
  SYM_CHI_LANE(sv, sc, dv, dc, (y)+4, (y)+0, (y)+1, cost); \
} while(0)
#define SYM_CHI25(sv, sc, dv, dc, cost) do { \
  SYM_CHI_ROW(sv, sc, dv, dc, 0, cost); SYM_CHI_ROW(sv, sc, dv, dc, 5, cost); \
  SYM_CHI_ROW(sv, sc, dv, dc, 10, cost); SYM_CHI_ROW(sv, sc, dv, dc, 15, cost); \
  SYM_CHI_ROW(sv, sc, dv, dc, 20, cost); \
} while(0)
#define SYM_COL_XOR(sv, sc, x, ov, oc, cost) do { \
  uint64_t _t0v, _t0c, _t1v, _t1c, _t2v, _t2c; \
  SYM_XOR((sv)[(x)], (sc)[(x)], (sv)[(x)+5], (sc)[(x)+5], _t0v, _t0c, cost); \
  SYM_XOR(_t0v, _t0c, (sv)[(x)+10], (sc)[(x)+10], _t1v, _t1c, cost); \
  SYM_XOR(_t1v, _t1c, (sv)[(x)+15], (sc)[(x)+15], _t2v, _t2c, cost); \
  SYM_XOR(_t2v, _t2c, (sv)[(x)+20], (sc)[(x)+20], ov, oc, cost); \
} while(0)
#define SYM_TR0(av, ac, dv, dc, si, xp, di, bv, bc, cost) do { \
  SYM_XOR((av)[si], (ac)[si], (dv)[xp], (dc)[xp], (bv)[di], (bc)[di], cost); \
} while(0)
#define SYM_TR(av, ac, dv, dc, si, xp, di, rot, bv, bc, cost) do { \
  uint64_t _wv, _wc; \
  SYM_XOR((av)[si], (ac)[si], (dv)[xp], (dc)[xp], _wv, _wc, cost); \
  (bv)[di] = P_ROL64(_wv, rot); \
  (bc)[di] = P_ROL64(_wc, rot); \
} while(0)
#define SYM_TR_CM(av, ac, dv, dc, si, di, rot, cm, rc13, bv, bc, cost) do { \
  uint64_t _kp = ~(cm), _wv, _wc; \
  SYM_XOR((av)[si] & _kp, (ac)[si] & _kp, (dv)[2] & _kp, (dc)[2] & _kp, _wv, _wc, cost); \
  _wc |= (~(rc13)) & (cm); \
  (bv)[di] = P_ROL64(_wv, rot); (bc)[di] = P_ROL64(_wc, rot); \
} while(0)
#define SYM_EVAL_R1R2(in_c10, in_c12, out_cost) do { \
  uint32_t _co = 0u; \
  uint64_t _sv[25], _sc[25], _tv[25], _tc[25], _c1v[5], _c1c[5], _d1v[5], _d1c[5]; \
  _sv[0]=~0ULL; _sc[0]=0ULL; _sv[1]=Z8_ACT_M; _sc[1]=0ULL; _sv[2]=~0ULL; _sc[2]=0ULL; _sv[3]=0ULL; _sc[3]=b3_0; _sv[4]=0ULL; _sc[4]=b4_0; \
  _sv[5]=~0ULL; _sc[5]=0ULL; _sv[6]=Z8_ACT_M; _sc[6]=0ULL; _sv[7]=~0ULL; _sc[7]=0ULL; _sv[8]=Z8_ACT_M; _sc[8]=0ULL; _sv[9]=0ULL; _sc[9]=b4_1; \
  _sv[10]=~0ULL; _sc[10]=0ULL; _sv[11]=Z8_ACT_M; _sc[11]=0ULL; _sv[12]=~0ULL; _sc[12]=0ULL; _sv[13]=0ULL; _sc[13]=b3_2; _sv[14]=0ULL; _sc[14]=b4_2; \
  _sv[15]=~0ULL; _sc[15]=0ULL; _sv[16]=Z8_ACT_M; _sc[16]=0ULL; _sv[17]=~0ULL; _sc[17]=0ULL; _sv[18]=0ULL; _sc[18]=b3_3; _sv[19]=0ULL; _sc[19]=b4_3; \
  _sv[20]=~0ULL; _sc[20]=0ULL; _sv[21]=Z8_ACT_M; _sc[21]=0ULL; _sv[22]=~0ULL; _sc[22]=0ULL; _sv[23]=Z8_ACT_M; _sc[23]=0ULL; _sv[24]=0ULL; _sc[24]=b4_4; \
  SYM_CHI25(_sv, _sc, _tv, _tc, _co); \
  _tc[0] ^= (0x0000000000000001ULL & (~_tv[0])); \
  { uint64_t _q0v, _q0c, _q1v, _q1c, _q2v, _q2c; \
    SYM_XOR(_tv[0] & Z8_ACT_M, _tc[0] & Z8_ACT_M, _tv[5] & Z8_ACT_M, _tc[5] & Z8_ACT_M, _q0v, _q0c, _co); \
    SYM_XOR(_q0v, _q0c, _tv[10] & Z8_ACT_M, _tc[10] & Z8_ACT_M, _q1v, _q1c, _co); \
    SYM_XOR(_q1v, _q1c, _tv[15] & Z8_ACT_M, _tc[15] & Z8_ACT_M, _q2v, _q2c, _co); \
    SYM_XOR(_q2v, _q2c, _tv[20] & Z8_ACT_M, _tc[20] & Z8_ACT_M, _c1v[0], _c1c[0], _co); \
    _c1c[0] = (_c1c[0] & Z8_ACT_M) | ((in_c10) & Z8_FRZ_M); } \
  SYM_COL_XOR(_tv, _tc, 1, _c1v[1], _c1c[1], _co); \
  _c1v[2] = 0ULL; _c1c[2] = (in_c12); \
  SYM_COL_XOR(_tv, _tc, 3, _c1v[3], _c1c[3], _co); \
  SYM_COL_XOR(_tv, _tc, 4, _c1v[4], _c1c[4], _co); \
  SYM_XOR(_c1v[4], _c1c[4], P_ROL64(_c1v[1],1), P_ROL64(_c1c[1],1), _d1v[0], _d1c[0], _co); \
  SYM_XOR(_c1v[0], _c1c[0], P_ROL64(_c1v[2],1), P_ROL64(_c1c[2],1), _d1v[1], _d1c[1], _co); \
  SYM_XOR(_c1v[1], _c1c[1], P_ROL64(_c1v[3],1), P_ROL64(_c1c[3],1), _d1v[2], _d1c[2], _co); \
  SYM_XOR(_c1v[2], _c1c[2], P_ROL64(_c1v[4],1), P_ROL64(_c1c[4],1), _d1v[3], _d1c[3], _co); \
  SYM_XOR(_c1v[3], _c1c[3], P_ROL64(_c1v[0],1), P_ROL64(_c1c[0],1), _d1v[4], _d1c[4], _co); \
  uint64_t _rc13 = P_ROL64(_c1c[3], 1); \
  SYM_TR0(_tv,_tc,_d1v,_d1c, 0,0, 0, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 1,1,10, 1, _sv,_sc,_co); \
  SYM_TR_CM(_tv,_tc,_d1v,_d1c, 2,20,62, cm0, _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 3,3, 5,28, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 4,4,15,27, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 5,0,16,36, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 6,1, 1,44, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 7,2,11, 6, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 8,3,21,55, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 9,4, 6,20, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,10,0, 7, 3, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,11,1,17,10, _sv,_sc,_co); \
  SYM_TR_CM(_tv,_tc,_d1v,_d1c,12, 2,43, cm2, _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,13,3,12,25, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,14,4,22,39, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,15,0,23,41, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,16,1, 8,45, _sv,_sc,_co); \
  SYM_TR_CM(_tv,_tc,_d1v,_d1c,17,18,15, cm3, _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,18,3, 3,21, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,19,4,13, 8, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,20,0,14,18, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,21,1,24, 2, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,22,2, 9,61, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,23,3,19,56, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,24,4, 4,14, _sv,_sc,_co); \
  SYM_CHI25(_sv, _sc, _tv, _tc, _co); \
  _tc[0] ^= (0x0000000000008082ULL & (~_tv[0])); \
  SYM_COL_XOR(_tv, _tc, 0, _c1v[0], _c1c[0], _co); SYM_COL_XOR(_tv, _tc, 1, _c1v[1], _c1c[1], _co); \
  SYM_COL_XOR(_tv, _tc, 2, _c1v[2], _c1c[2], _co); SYM_COL_XOR(_tv, _tc, 3, _c1v[3], _c1c[3], _co); \
  SYM_COL_XOR(_tv, _tc, 4, _c1v[4], _c1c[4], _co); \
  SYM_XOR(_c1v[4], _c1c[4], P_ROL64(_c1v[1],1), P_ROL64(_c1c[1],1), _d1v[0], _d1c[0], _co); \
  SYM_XOR(_c1v[0], _c1c[0], P_ROL64(_c1v[2],1), P_ROL64(_c1c[2],1), _d1v[1], _d1c[1], _co); \
  SYM_XOR(_c1v[1], _c1c[1], P_ROL64(_c1v[3],1), P_ROL64(_c1c[3],1), _d1v[2], _d1c[2], _co); \
  SYM_XOR(_c1v[2], _c1c[2], P_ROL64(_c1v[4],1), P_ROL64(_c1c[4],1), _d1v[3], _d1c[3], _co); \
  SYM_XOR(_c1v[3], _c1c[3], P_ROL64(_c1v[0],1), P_ROL64(_c1c[0],1), _d1v[4], _d1c[4], _co); \
  SYM_TR0(_tv,_tc,_d1v,_d1c, 0,0, 0, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 1,1,10, 1, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 2,2,20,62, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 3,3, 5,28, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 4,4,15,27, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 5,0,16,36, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 6,1, 1,44, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 7,2,11, 6, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 8,3,21,55, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 9,4, 6,20, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,10,0, 7, 3, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,11,1,17,10, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,12,2, 2,43, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,13,3,12,25, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,14,4,22,39, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,15,0,23,41, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,16,1, 8,45, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,17,2,18,15, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,18,3, 3,21, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,19,4,13, 8, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,20,0,14,18, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,21,1,24, 2, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,22,2, 9,61, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,23,3,19,56, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,24,4, 4,14, _sv,_sc,_co); \
  SYM_CHI25(_sv, _sc, _tv, _tc, _co); \
  (out_cost) = _co; \
} while(0)
uint64_t g_pre_out_ctr;
uint32_t g_pre_out_score;
uint64_t g_pre_out_s1[25];
uint64_t g_pre_out_c10;
uint64_t g_pre_out_c12;
void preproc_mine_m1(void) {
  uint32_t best = 9999u;
  for (uint64_t ctr = 0ULL; ctr < PRE_N; ctr += 1ULL) {
    uint64_t a[25] = {0ULL};
    a[0] = ctr;
    for (uint32_t rd = 0u; rd < PRE_ROUNDS; rd += 1u) {
      uint64_t c0=a[0]^a[5]^a[10]^a[15]^a[20], c1=a[1]^a[6]^a[11]^a[16]^a[21];
      uint64_t c2=a[2]^a[7]^a[12]^a[17]^a[22], c3=a[3]^a[8]^a[13]^a[18]^a[23];
      uint64_t c4=a[4]^a[9]^a[14]^a[19]^a[24];
      uint64_t d0=c4^P_ROL64(c1,1), d1=c0^P_ROL64(c2,1), d2=c1^P_ROL64(c3,1), d3=c2^P_ROL64(c4,1), d4=c3^P_ROL64(c0,1);
      uint64_t b[25];
      b[0]=a[0]^d0; b[10]=P_ROL64(a[1]^d1,1); b[20]=P_ROL64(a[2]^d2,62); b[5]=P_ROL64(a[3]^d3,28); b[15]=P_ROL64(a[4]^d4,27);
      b[16]=P_ROL64(a[5]^d0,36); b[1]=P_ROL64(a[6]^d1,44); b[11]=P_ROL64(a[7]^d2,6); b[21]=P_ROL64(a[8]^d3,55); b[6]=P_ROL64(a[9]^d4,20);
      b[7]=P_ROL64(a[10]^d0,3); b[17]=P_ROL64(a[11]^d1,10); b[2]=P_ROL64(a[12]^d2,43); b[12]=P_ROL64(a[13]^d3,25); b[22]=P_ROL64(a[14]^d4,39);
      b[23]=P_ROL64(a[15]^d0,41); b[8]=P_ROL64(a[16]^d1,45); b[18]=P_ROL64(a[17]^d2,15); b[3]=P_ROL64(a[18]^d3,21); b[13]=P_ROL64(a[19]^d4,8);
      b[14]=P_ROL64(a[20]^d0,18); b[24]=P_ROL64(a[21]^d1,2); b[9]=P_ROL64(a[22]^d2,61); b[19]=P_ROL64(a[23]^d3,56); b[4]=P_ROL64(a[24]^d4,14);
      a[0]=b[0]^((~b[1])&b[2]); a[1]=b[1]^((~b[2])&b[3]); a[2]=b[2]^((~b[3])&b[4]); a[3]=b[3]^((~b[4])&b[0]); a[4]=b[4]^((~b[0])&b[1]);
      a[5]=b[5]^((~b[6])&b[7]); a[6]=b[6]^((~b[7])&b[8]); a[7]=b[7]^((~b[8])&b[9]); a[8]=b[8]^((~b[9])&b[5]); a[9]=b[9]^((~b[5])&b[6]);
      a[10]=b[10]^((~b[11])&b[12]); a[11]=b[11]^((~b[12])&b[13]); a[12]=b[12]^((~b[13])&b[14]); a[13]=b[13]^((~b[14])&b[10]); a[14]=b[14]^((~b[10])&b[11]);
      a[15]=b[15]^((~b[16])&b[17]); a[16]=b[16]^((~b[17])&b[18]); a[17]=b[17]^((~b[18])&b[19]); a[18]=b[18]^((~b[19])&b[15]); a[19]=b[19]^((~b[15])&b[16]);
      a[20]=b[20]^((~b[21])&b[22]); a[21]=b[21]^((~b[22])&b[23]); a[22]=b[22]^((~b[23])&b[24]); a[23]=b[23]^((~b[24])&b[20]); a[24]=b[24]^((~b[20])&b[21]);
      a[0] ^= P_RC[rd];
    }
    /* Exact CL5-Z8 active capacity weight after R0 theta/rho/pi: B0_cap[3][0,2,3] on Z8_FRZ */
    uint64_t r0 = P_ROL64((a[18] ^ (~a[23])) & (~P_FM3), 21) & Z8_FRZ_M;
    uint64_t r2 = P_ROL64((a[19] ^ (~a[24])) & (~P_FM4),  8) & Z8_FRZ_M;
    uint64_t r3 = P_ROL64((a[17] ^ (~a[22])) & (~P_FM2), 15) & Z8_FRZ_M;
    uint32_t _p0, _p2, _p3, _por;
    P_POP64(r0, _p0); P_POP64(r2, _p2); P_POP64(r3, _p3); P_POP64(r0 | r2 | r3, _por);
    uint32_t sc = _p0 + _p2 + _p3 + (_por << 1);
    if (sc < best) {
      best = sc; g_pre_out_ctr = ctr; g_pre_out_score = sc;
      for (uint32_t i = 0u; i < 25u; i += 1u) g_pre_out_s1[i] = a[i];
    }
  }
  /* Stage 2: Deterministic 3-pass bitwise coordinate descent for (c10_t, c12_t) (<= 361 evals) */
  uint64_t s16 = g_pre_out_s1[16], s17 = g_pre_out_s1[17], s18 = g_pre_out_s1[18], s19 = g_pre_out_s1[19];
  uint64_t s20 = g_pre_out_s1[20], s21 = g_pre_out_s1[21], s22 = g_pre_out_s1[22], s23 = g_pre_out_s1[23], s24 = g_pre_out_s1[24];
  uint64_t d0 = ~s20, d1 = ~s21, d2 = ~s22, d3 = ~s23, d4 = ~s24;
  d1 = (d1 & 0x00FFFFFFFFFFFFFFULL) | ((s16 ^ 0x8600000000000000ULL) & 0xFF00000000000000ULL);
  d2 = (d2 & (~P_FM2)) | (s17 & P_FM2);
  d3 = (d3 & (~P_FM3)) | (s18 & P_FM3);
  d4 = (d4 & (~P_FM4)) | (s19 & P_FM4);
  uint32_t par; P_POP64(d0 ^ d1 ^ d2 ^ d3 ^ d4, par);
  if ((par & 1u) != 0u) d0 ^= 0x0000010000000000ULL;
  uint64_t b3_3 = P_ROL64(s17 ^ d2, 15), b3_0 = P_ROL64(s18 ^ d3, 21), b3_2 = P_ROL64(s19 ^ d4, 8);
  uint64_t b4_2 = P_ROL64(s20 ^ d0, 18), b4_4 = P_ROL64(s21 ^ d1, 2), b4_1 = P_ROL64(s22 ^ d2, 61);
  uint64_t b4_3 = P_ROL64(s23 ^ d3, 56), b4_0 = P_ROL64(s24 ^ d4, 14);
  uint64_t z_ok = Z8_FRZ_M & P_ROL64(Z8_FRZ_M, 1);
  uint64_t m0 = b3_0 & z_ok, m2 = b3_2 & z_ok, m3 = b3_3 & z_ok;
  uint64_t cm0 = m0 & (~m2) & (~m3), cm2 = m2 & (~m0) & (~m3), cm3 = m3 & (~m0) & (~m2);
  uint64_t c10 = Z8_FRZ_M, c12 = 0xFFFFFFFFFFFFFFFFULL;
  uint32_t best_cd, cand_cd;
  SYM_EVAL_R1R2(c10, c12, best_cd);
  for (uint32_t pass = 0u; pass < 3u; pass += 1u) {
    uint32_t imp = 0u;
    uint64_t bit = 4ULL;
    for (uint32_t z = 0u; z < 120u; z += 1u) {
      if (z == 56u) bit = 1ULL;
      uint64_t tc10 = (z < 56u) ? (c10 ^ bit) : c10;
      uint64_t tc12 = (z < 56u) ? c12 : (c12 ^ bit);
      SYM_EVAL_R1R2(tc10, tc12, cand_cd);
      if (cand_cd < best_cd) { best_cd = cand_cd; c10 = tc10; c12 = tc12; imp = 1u; }
      bit <<= 1;
    }
    if (imp == 0u) break;
  }
  g_pre_out_c10 = c10;
  g_pre_out_c12 = c12;
}
```
