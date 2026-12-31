# 4-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: `K = 64` `U = 8` (`23,330`-Gate `b3_step_k64`, `CALL_RET = 1,085`) + `BOOL_OR64` + Closed-Form Round-Robin Scalar Drain (`U_d = 2`) + Pure `M64[0..65535]` (`ab = 16`, Region + Code `<= 1 MiB`) (`127.758720369081`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `blake3-r4-prefix-v1` (unkeyed BLAKE3 prefix `4` rounds, standard IV, full chunk tree and flags, complete 256-bit root digest via `verifier/blake3.py:blake3`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical denominator `D_4 = 27,492` gates/hash, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.758720369081`** (`TOT = 7914315769381914457215265089422134538595825` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = blake3-r4-nominal-v2` (schema-required organizer reference identifier; evaluates standalone resource bounds of the submitted construction).
- **2-Block Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 128-byte (2-block, single-chunk) message `M(x) = B_0 || B_1(x)`:
  - Block 0 (`64` B, `CHUNK_START = 1`): `B_0 = [0x37DBB227, 0x00000000, 0, ..., 0]` (`ctr64 = 937144871`), producing constant chaining value `CV_1 = _compress(IV, B_0, 0, 64, 1, 4)[:8] = [0x5628D350, 0xB226948E, 0x26968A74, 0x8619F73C, 0xE354B4D2, 0x67679DCD, 0x53E0B8A3, 0x2E14B722]`.
  - Block 1 (`64` B, `CHUNK_END | ROOT = 10`): `B_1(x) = M_FIXED[0..7] || x[0..7]` with `M_FIXED = [0x40000001, 0x40000001, 0xC0000000, 0x40000000, 0xC0000001, 0x40000001, 0xC0000000, 0xC0000001]` (all 8 words in `M153`).
  - Because `x` occupies bytes `96..127` verbatim, `M(x) = M(x') <=> x = x'` unconditionally, and complete BLAKE3-4 digest equals `blake3(M(x), rounds=4) = _compress(CV_1, B_1(x), 0, 64, 10, 4)[:8]`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39000499 > 0.39` (`+0.000004` explicit probability slack above `0.39`), transferred to fixed `f` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Non-Circular Preprocessing & Domain Advice:** `nonuniform_advice_log2_bytes = 4` (`8` B `ctr64` + `2..3` B packed `M_FIXED` `<= 16` B), `preprocessing_log2 = 66.907380331459` (exact deterministic Appendix B preprocessor `preproc_b0_r4.c` fully charged in Phase 0 at `width = 64` across all compute categories).

## 2. 2-Block Constant-Collapse & Zero-Copy `OptDAG` Step Circuit

1. **Round-0 Column Elimination (`0` gates):** All four column quarter-rounds `R0.G0..G3` evaluate offline to exact constant words `v0[0..15]`.
2. **Round-0 Diagonal Constant-Add Collapse (`338` gates vs `468` single-block baseline):**

| Diagonal | `C_a = v0[a]+v0[b]` | `c_cost(C_a)` | `C_c = v0[c]` | `c_cost(C_c)` | Sum |
| --- | --- | ---: | --- | ---: | ---: |
| R0.G4 | `0x1F9A6000` | `35` | `0x65537028` | `55` | `90` |
| R0.G5 | `0x19DAC000` | `33` | `0x965AEC65` | `61` | `94` |
| R0.G6 | `0xA0000000` | `3` | `0xB2125DCA` | `59` | `62` |
| R0.G7 | `0xC0D97000` | `37` | `0x0008B518` | `55` | `92` |
| **Total `R0` Const-Adds** | | | | | **`338`** |

3. **Zero-Copy Compile-Time-Rotated Plain-`static b3_step_k64()` (`64`-Lane Bitsliced, `CALL_RET = 1,085` Explicitly Charged):**
   - Operates directly on fixed global `static uint64_t g_s[256]` (single copy in `.text`, zero pointer args, zero variable indices, compile-time rotation offsets resolved to literals).
   - `ADD2_154R` (`154` g = `123 XOR + 31 AND`), `ADD3_153R` (`153` g via 4-gate Stockmeyer `PFA30`), `ADD3_VR` (`276` g fixed target-independent Demenkov-2010 `MDFA` carry chain `B0_5G` + `B1_8G` + `28 * MID_9G` + `B30_8G` + `3` XORs, verified on finite truth tables).
   - **Exact Step-Circuit Gate Total (`b3_step_k64`):** `G_step(4) = 4,172 AND + 113 OR + 19,045 XOR = 23,330` 64-lane vector gates (`CALL_RET = 1,085` charged per call in `p2a_step_callret`).

## 3. `K = 64` Batching (`U = 8`), `BOOL_OR64` & Round-Robin Scalar Drain (`U_d = 2`)

- **Main Walk Batching (`U = 8`, `K = 64`):** `SAVE_SNAP(g_snap_u)` saves `g_s[13..166]` to fixed global `g_snap_u[0..153]` (`0`-gate wiring). `BOOL_OR64(h_any, _nz)` (`32+16+8+4+2+1 = 63` `OR2`) + `slow = (_nz | ep_flag) & 1u` (`1` `OR2`) = `64` gates in `direct_gate_components:p2a_s1_bool_nz64`, plus `1` `not_equal[1]` (`1` g) and `1` `conditional-branch256` (`1,532` g) -- total inner-loop overhead **`32.95` g/eval** (including `1,085 / 64 = 16.95` g/eval for `b3_step_k64` `CALL_RET`).
- **Distinguished Point Predicate & Stage-1/Stage-2 Filter:** `DP(y) <=> (y[0..111] == 0) AND (y[112..119] < 229)`, `theta = (229 / 256) * 2^-112`, `L = 1 / theta = 5.804489e+33`. Stage-1 tests `d_1 = 13` bits; Stage-2 enforces hard cap `S2_CAP = 321915344037847824690088772` (`S2_CAP + 1 = 321915344037847824690088773`, multiplier `1.047`).
- **Closed-Form Round-Robin Scalar Drain (`drain_lanes_rr`, `beta = 1.15`, `D_EP = 397870685115301196719980544`, `D_TOT = 427210395151833157275494726559072256`):**
  - Reuses `g_ckpt[0..63][0..3]` (dead after the main walk finishes and completely overwritten before reading inside `retrace_pair`) to hold all `64` active lane states (`0` extra RAM bytes).
  - Schedules active lanes round-robin in `2^30`-step epoch slices (`<= D_EP` total slices = `<= D_TOT` scalar `F_W32_DRAIN` steps), switching lanes once per epoch (`M64` overhead `< 10^-7` g/eval) while preserving `LCAP_EP` truncation.
  - Each `U_d = 2`-unrolled batch calls `F_W32_DRAIN` (`140` `add[32]`, `120` `xor[32]`, and `24` 1-bit `XOR2` gates in `direct_gate_components:p2d_drain_mtop_xor1` via `~(~a + ~b)` and exact bit-31 `ADD_M{4000,4001,C000,C001}` -- bits `0..29` untouched identity wires, bit `30` NOT = `0` g, bit `31` XOR2 = `1` g), tests all `U_d` `d_0 = 112` zero prefixes using `BOOL_OR32` + `OR2` reduction (`63` `OR2` in `direct_gate_components:p2d_drain_bool_nz` + `1` `not_equal[1]` + `1` `conditional-branch256`), and hard-caps zero-hit entries at `DRAIN_ZERO_CAP = 512` (`513` entries).
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` with `tag47 = y[120..166]` strictly bit-disjoint from `DP(y)` (`120 > 119`). `g_dp[59800]` (`478,400` B `uint64_t` in `M64[0..59799]`) caps DP writes across BOTH Phase 2C and Phase 2D at `<= R_MAX = 59,800`, and `next_tid < MAX_TIDS = 61,848 < 2^17`.

## 4. Deterministic In-Place Heapsort & R0-Collapsed Epoch-Looped Retrace

- **In-Place Heapsort (`heapsort_u64`):** Non-recursive bottom-up heapify + extract-max on `g_dp[0 .. dp_cnt - 1]` (`read(64,16)` `<= 110 * R_MAX`, `write(64,16)` `<= 74 * R_MAX` in `M64[0..65535]`) + linear adjacent-tag scan locating first distinct-`trail_id` tag match `(tid_a, tid_b)`.
- **R0-Collapsed Epoch-Looped Retrace (`retrace_pair`):** Uses packed `uint64_t g_ckpt[512][4]` (`16,384` B in `M64[59800..61847]`) with epoch-aligned stride `DELTA_EP = 337865731246009882771456`, `DELTA = 362780566535184444249049340575744`. Pass 1 shares `run_epoch_u_drain` across both trails under hard global cap `RET_EP = 129740440798467794984239104` (`RET_TOT = 139307737549510826591634946781085696`, `RET_ZERO_CAP = 256`, billed in `p2d_drain_*`); Pass 2 executes `<= 14 * DELTA = 5078927931492582219486690768060416` scalar `F_W32` calls (`192 add[32] + 136 xor[32]`/call, incl. 8 feed-forward XORs) + `3` target compressions in `verify_2blk_collision`.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Closed-Form Round-Robin Drain Analysis, Zero Monte Carlo)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, `E_main = 64 * N_STEPS = 338060806045009664065692634172172009472`, `D_TOT = D_EP * 2^30 = 427210395151833157275494726559072256`, `E_ovf = E_main + D_TOT = 338488016440161497222968128898731081728`, and `R_mean = E_ovf * theta <= 58314.8685`. Order all `<= E_ovf` evaluations chronologically (`E_main` main-walk steps followed by `W = min(D_TOT, sum_{l=0}^{63} T_l)` round-robin drain steps, where `T_l` is the remaining length of lane `l` at the end of `E_main`).

**Lemma 1 (Supermartingale MGF Domination):** Any `{0,1}`-process `(I_t)` adapted to `(F_t)` with `Pr[I_t = 1 | F_{t-1}] <= p` pointwise obeys the multiplicative Chernoff upper tail of `Bin(n, p)` without independence across adaptive steps.

**Lemma 2 (Closed-Form Round-Robin Drain Bounds):** Let `M = D_TOT / L >= 73.5999` and `S^*` solve `sum_{l=0}^{63} min(T_l, S^*) = min(M, sum T_l)` (discrete `2^30`-step epoch granularity shifts `S^*` by `< 2^-81 * L`, absorbed by `1 + 1e-6`).
- **Useful Drain Evaluations `E[W]`:** Under `theta_max = theta * (1 + 2^-127)`, `E[W] / L >= E[min(M, Gamma(64, 1))] = M * P(Gamma(64,1) > M) + 64 * P(Gamma(65,1) <= M)` (exact finite Erlang sum) `>= 63.475759`, giving `E_eff = E_main + E[W]`. Since `f(x) = 1 - exp(-x(x-1)/(2*2^256))` is convex for `x <= 2^128` (`f''(x) = (1 - x^2/2^256) exp(...) / 2^256 > 0`), Jensen's inequality gives `E[f(E_main + W)] >= f(E_main + E[W]) >= 0.39016631`.
- **Combined Main + Drain Late-Tail Attenuation (`F_late_tail`):** For any lane `l^*` colliding at `tau <= E_main` (distance `r = N_STEPS - v_tau`) or during drain (step `q in [0, S_{-l^*}^*]`), monotonicity gives `s_{l^*} >= S_{-l^*}^*` (independent of `T_{l^*}` and `d_tau`), so integrating over `r` (main) and `q` (drain) gives attenuation factor `E[(1 + S_{-0}^*) * exp(-S_{-0}^*)]`. Because `g(s) = (1 + s) * exp(-s)` is strictly decreasing for `s >= 0` (`g'(s) = -s * exp(-s) <= 0`), partitioning `[0, min(M, 10)]` into `250` uniform intervals and bounding `Pr[S_{-0}^* < s_i] = Pr[sum_{j=1}^{63} min(T_j, s_i) > M - s_i]` via the exact truncated-exponential Chernoff MGF `E[exp(lam * min(T, s))] = (1 - lam * exp((lam - 1) * s)) / (1 - lam)` gives the 100%-rigorous closed-form upper bound **`E[(1 + S_{-0}^*) * exp(-S_{-0}^*)] <= 0.121482`** (using `theta_min = theta * (1 - 2^-126)`).

All ideal-model failure terms (rounded outward):

1. **Ideal Birthday Collision (`E_eff = E_main + E[W]`):** `Pr[tau <= E_main + W] >= 0.39016631` (excluding seed-hits `Pr[F_robin] <= E_ovf * MAX_TIDS / 2^256 <= 1.80797e-34`).
2. **Adaptive Merge & Seed-Hit Count (`E_m32`):** `mu_M = E_ovf * (2 * E_ovf + MAX_TIDS) / 2^256 <= 1.978964`, `Pr[E_m32] <= 2.28654e-26`.
3. **Three-Part Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** With `E_0 = E_main - 64 * L_cap = 332117009242897202131116209776179019776` and `Pr[tau > E_0] <= 0.62108206`:
   - `Pr[F_same_trail] <= E_ovf * L / 2^256 <= 1.69680e-05`.
   - `Pr[F_active_late] <= (64 * L_cap) * (64 * L) / 2^256 <= 1.90691e-05`.
   - `Pr[F_late_tail] <= Pr[tau > E_0] * (K * R_MAX * L^2 / 2^256) * E[(1 + S_0^*) * exp(-S_0^*)] * (1 + 2^-125) <= 8.40217e-05` (`K = 64`, `R_MAX = 59800`, attenuation `0.121482`).
4. **Epoch-Granularity Truncation (`F_trunc`, `E_cut32`):** Every trail runs `>= L_min = 92871825033007217727756630113648640` steps before truncation (`L_min / L >= 15.9999`), giving `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) <= 3.82620e-06` and `Pr[E_cut32] <= 4.93456e-104` (`mu_cut <= 0.0070`).
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** `N_DP <= N_DP^fresh + 63` outside `E_m32 U E_cut32`, `u_ovf = (R_MAX - 126) / R_mean`, `Pr[F_ovf \ (E_m32 U E_cut32)] <= 1.49369e-07`.
6. **Stage-2, Drain & Retrace Caps (`F_s2`, `F_dz`, `F_ret`, `F_rz`):** `S2_CAP = 321915344037847824690088772` (`>= 1.047 * E_main * 2^-13`, repeat share `0.03461`, `Pr[F_s2] <= 1.0e-99`). Drain zero-hit cap `DRAIN_ZERO_CAP = 512` vs `mu_dz <= 82.28` gives `Pr[F_dz] <= 1.27154e-220`. Shared Pass-1 retrace cap `RET_EP = 129740440798467794984239104` (`R = 24 * L`) satisfies `Pr[L_a + L_b > R] = 4*exp(-R/2) - (3+R)*exp(-R) <= 2.45759e-05` (since colliding trails decompose into `X_i + Y_1 + 2*Z` with i.i.d. `Exp(1)` components by renewal memorylessness); retrace zero-hit cap `RET_ZERO_CAP = 256` vs `mu_rz <= 26.83` gives `Pr[F_rz] <= 5.54107e-152`.
7. **False 47-Bit Tag Collision (`F_tag`):** `Pr[F_tag] <= C(R_MAX, 2) / 2^47 <= 1.27045e-05`.
8. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39016631 - (1.69680e-05 + 1.90691e-05 + 8.40217e-05 + 3.82620e-06 + 1.49369e-07 + 1.27045e-05 + 1.80797e-34 + 2.28654e-26 + 4.93456e-104 + 1.27154e-220 + 2.45759e-05 + 5.54107e-152 + 1.0e-99) >= 0.39000499 > 0.39`.

### 5.2 Cryptanalytic & Empirical Justification and Sensitivity Analysis for `H1-random-function-model`

- **Exact Exploratory Heuristic Statement (`H1-random-function-model`):** Standard exploratory random-function model for generic distinguished-point collision finding on `4`-round BLAKE3 (`r >= 4`): under a fresh uniform random 256-bit base seed `S_0`, `f(x) = blake3(B_0 || M_FIXED || x, rounds=4)` behaves indistinguishably from an independent uniform random function `F: {0,1}^256 -> {0,1}^256` with respect to DP walk statistics and `Y_f in {0,1}`, transferring `Pr_{S_0,F}[Y_F = 1] >= 0.39000499` (`+0.000004` slack above `0.39`) to `Pr_{S_0}[Y_f = 1] >= 0.39`.
- **Direct Multi-Width Empirical Comparison (`n = 12..28` Bits) & Full 256-Bit Diagnostics:**

| Domain Width `n` | Fixed Budget `E_n` | Trials `N` | Real BLAKE3-4 `Y_f` (`p_hat`) | Exact Birthday `P_theory` | ChaCha20-CTR `Y_F` (`p_cc`) | `z` vs Theory | `z` vs ChaCha20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12` (`2^12`) | `64` | `4,096` | `1567/4096` (`0.3826`) | `0.3903` | `0.3916` | `-1.01` | `-0.84` |
| `16` (`2^16`) | `256` | `4,096` | `1583/4096` (`0.3865`) | `0.3927` | `0.3931` | `-0.81` | `-0.61` |
| `20` (`2^20`) | `1,024` | `4,096` | `1647/4096` (`0.4021`) | `0.3933` | `0.3843` | `+1.16` | `+1.65` |
| `24` (`2^24`) | `4,096` | `2,048` | `770/2048` (`0.3760`) | `0.3934` | `0.3877` | `-1.62` | `-0.77` |
| `28` (`2^28`) | `16,384` | `512` | `196/512` (`0.3828`) | `0.3935` | `0.4082` | `-0.49` | `-0.83` |

  On `100,000` full 256-bit evaluations (`10,000` SAC trials): mean Hamming weight = **`128.0051`** (`z = +0.201`), 12-bit prefilter hits = **`28`** (exp `24.41`, `z = +0.726`), `tag47` max bit bias = **`0.00502`**, SAC mean flip rate = **`0.500413`**, 2-step chain Hamming distance = **`128.0788`** (`z = +0.985`). Live `experiments/verify_b3_r4_k64.py` runs `256` un-amplified `E_cal = 64` 12-bit walks and `256/256` distinct 128-byte 2-block DP-retrace trials. Scaled tests provide plausibility evidence only; full 256-bit behavior remains conditional on `H1-random-function-model`.
- **Deviation Margin:** Proved ideal-model slack is `+0.000004` above the `0.39` schema floor (`P_ideal_lb = 0.39000499`); any real-vs-ideal deficit `delta_H1` exceeding `+0.000004` under `H1-random-function-model` is not proved at full 256-bit width.

## 6. Real Compiled Freestanding Memory & Build Verification Matrix

Compiled verbatim Appendix A (`b3_r4_k64_dp.c`, SHA-256 `94d0bc36e6409cddae24c569fd398a5ae1f16e22c72669dfa1a700b54be83b69`) and Appendix B (`preproc_b0_r4.c`, SHA-256 `e59a43cdac252c891421b2fcafdce675a38016600965465118956f2953331892`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP; zero mul/div/madd in BOTH Appendix A and Appendix B (verified by disassembly; Appendix B uses power-of-2 SoA arrays opts_{a,b,cc,i0,i1}[4][16]), sole undefined external symbol `independent_uniform_random256`. All 4 pinned toolchain targets stay strictly `<= 1,048,576` B **both** as compiled `.text + .data + .bss + stack + 1,024` AND under the strict full-region check (`2^16 * 8 = 524,288` B entire `M64[0..65535]` region + `.text` + `stack + 1,024` `<= 1,048,576` B):

| Toolchain (Pinned Version & Triple) | `.text` (B) | `.data + .bss` (B) | Max Stack (B) | **ELF Peak (+1 KiB)** | **`524,288` Region + `.text` + Stack (+1 KiB)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Apple clang 21.0.0 (arm64-apple-darwin25.6.0) -Os` | `180,316` | `508,288` | `6,672` | `696,300` | **`712,300`** | `336,276` |
| `Apple clang 21.0.0 (x86_64-unknown-linux-gnu) -Os -mno-sse -mno-sse2` | `252,756` | `508,352` | `6,672` | `768,804` | **`784,740`** | `263,836` |
| `Ubuntu clang 21.1.8 (6ubuntu1, x86_64-pc-linux-gnu) -Os -mno-sse -mno-sse2` | `252,756` | `508,352` | `6,672` | `768,804` | **`784,740`** | `263,836` |
| `Ubuntu gcc 15.2.0 (15.2.0-16ubuntu1, x86_64-linux-gnu) -Os -mno-sse -mno-sse2` | `281,107` | `508,352` | `6,672` | `797,155` | **`813,091`** | `235,485` |

Per-function `gcc -fstack-usage` frames (non-recursive call graph, peak path `6,672` B; Appendix B `preproc_b0_r4.c` compiles under x86_64 clang to `2,988` B `<= 32 KiB`):

| Function | Frame Size | Kind |
| --- | ---: | --- |
| `advance_from_ckpt` | `176` B | `static` |
| `b3_compress_w32` | `88` B | `static` |
| `b3_r4_find_collision` | `1984` B | `dynamic,bounded` |
| `b3_step_k64` | `4688` B | `static` |
| `f_w32_step` | `72` B | `static` |
| `run_epoch_u_drain` | `56` B | `static` |
| `sift_down_u64.constprop` | `8` B | `static` |
| `walk_record_ckpts.constprop` | `168` B | `static` |
| `write_lane` | `24` B | `static` |

Verbatim build logs:

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
180316	508288	0	0	688604	a81dc
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 252756	      0	 508352	 761108	  b9d14	b3_r4_v25_cl.o
CLANG_NM
                 U independent_uniform_random256
GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 281107	      0	 508352	 789459	  c0bd3	b3_r4_v25_gc.o
GCC_NM
                 U independent_uniform_random256
GCC_SU
b3_r4_k64_dp.c:164:13:b3_step_k64	4688	static
b3_r4_k64_dp.c:524:13:b3_compress_w32	88	static
b3_r4_k64_dp.c:554:13:f_w32_step	72	static
b3_r4_k64_dp.c:635:13:write_lane	24	static
b3_r4_k64_dp.c:687:12:run_epoch_u_drain	56	static
b3_r4_k64_dp.c:764:13:advance_from_ckpt	176	static
b3_r4_k64_dp.c:720:12:walk_record_ckpts.constprop	168	static
b3_r4_k64_dp.c:648:20:sift_down_u64.constprop	8	static
b3_r4_k64_dp.c:953:5:b3_r4_find_collision	1984	dynamic,bounded
PRE_SIZE
   text	   data	    bss	    dec	    hex	filename
   2828	      0	    160	   2988	    bac	preproc_b0_r4_v25_cl.o
PRE_MUL
NONE
APPA_MUL
NONE
APPA_GC_MUL
NONE
RODATA_CHECK
.text             252692      0
.bss              508352      0
.rodata               64      0
.comment              40      0
Total             761151
.text                280419      0
.data                     0      0
.bss                 508352      0
.rodata                  64      0
.comment                 39      0
.eh_frame               592      0
Total                789498
```

## 7. Complete Gate-Ledger Anchor Table (Pure `M64[0..65535]`, `ab = 16`, Region + Code `<= 1 MiB`)

Every addressed-memory access across BOTH Appendix A and Appendix B is a **pure 64-bit full-word access** inside `M64[0 .. 65535]` (`address_bits = 16`, `2^16 = 65,536` `uint64_t` words = `524,288` B total region; **zero subword RMWs anywhere**), priced via `addressed_memory_caps` (`read(64,16) = 12,582,720`, `write(64,16) = 12,713,982`) plus `24 * K` (`K = 6,375`) surrounding `*_mem_ctrl` primitives in every phase (`ANCHOR:MEM_CTRL`).

### 7.1 Concrete Disjoint `uint64_t` Word Map in `M64[0 .. 65535]` (`ANCHOR:MEM_MAP`)

| C Object (Phase / Section) | Elements & Type | Word Range in `M64[0..65535]` | Exact Word Index Formula |
| --- | --- | --- | --- |
| `g_dp[R_MAX]` (`AppA`, `P2C`/`P2D`/`P3`) | `59,800` `u64` (`<= 59,800`) | **`M64[0 .. 59799]`** (`subseteq M64[0..59799]`) | `idx` (`0 <= idx < R_MAX`) |
| `g_ckpt[512][4]` (`AppA`, `P2D` drain/`P4` retrace) | `2,048` `u64` (`512 x 256b`) | **`M64[59800 .. 61847]`** | `59800 + slot * 4 + k` (`0<=slot<512, 0<=k<4`) |
| `g_s[256]` (`AppA`, `P1`/`P2A`/`P2C`/`P2D`) | `256` `u64` (`64` active lanes) | **`M64[61848 .. 62103]`** | `61848 + idx` (`0 <= idx < 256`) |
| `g_snap[1232]` (`AppA`) | `8 x 154` `u64` | **`M64[62104 .. 63335]`** (`subseteq M64[62104..63335]`) | `62104 + u*154 + idx` |
| `g_lane_tid[64]` (`AppA`, `P1`/`P2C`/`P2D`) | `64` `u64` | **`M64[63336 .. 63399]`** | `63336 + lane` (`0 <= lane < 64`) |
| `g_lane_ep_lo[64]` (`AppA`, `P1`/`P2A`/`P2C`/`P2D`) | `64` `u64` | **`M64[63400 .. 63463]`** | `63400 + lane` (`0 <= lane < 64`) |
| `g_lane_ep_hi[64]` (`AppA`, `P1`/`P2A`/`P2C`/`P2D`) | `64` `u64` | **`M64[63464 .. 63527]`** | `63464 + lane` (`0 <= lane < 64`) |
| `g_col_xa[4]`, `g_col_xb[4]` (`AppA`, `P4`) | `4 + 4` `u64` | **`M64[63528 .. 63535]`** | `63528 + k`, `63532 + k` (`0<=k<4`) |
| `K_IV64[4]`, `K_CV164[4]`, `K_MF64[4]`, `K_V064[8]`, `g_w32_in/out[4]` (`AppA`) | `28` `u64` | **`M64[63536 .. 63563]`** | constant / scalar |
| `AppA` stack/locals (`<= 6,672` B, `8,288` B cap) | `<= 1,036` `u64` | **`M64[63564 .. 64599]`** | `63564 + (frame_off >> 3)` |
| `P_IV/P_M/P_CTR0_POS/P_CTR1_POS` (`AppB` ROM) | `20` `u64` (`<= 32`) | **`M64[64600 .. 64631]`** | constant / `rd < 4` |
| `v[16]`, `m[16]`, `cv[8]`, `min_c[4]` (`AppB`) | `44` `u64` | **`M64[64632 .. 64675]`** | constant / `P_CTR*_POS[rd] < 16` |
| `opts_{a,b,cc,i0,i1}[4][16]` (`AppB` SoA, zero mul) | `320` `u64` (`320`) | **`M64[64676 .. 64995]`** | `64676 + (f<<6) + (col<<4) + idx` |
| `g_pre_out_*` + `AppB` frame/spills | `19 u64` + `<= 4,168 B` | **`M64[64996 .. 65535]`** | strictly disjoint `< 65536` |

### 7.2 Unconditional C Index-Range & Stack-Domain Proofs (`ANCHOR:MEM_BOUNDS`)

1. **`g_dp[idx]` (`idx < R_MAX = 59800`):** `finish_dp_restart` and `drain_lanes_rr` write ONLY under `dp_cnt < R_MAX`; `heapsort_u64`/`sift_down_u64` guard `n >= 2u`, `child < end <= n`, `rchild < end`, `i + 1u < dp_cnt`.
2. **`g_s[0..255]` & `g_snap[1232]`:** `b3_step_k64` and hot-loop `SAVE_SNAP` use compile-time literal indices `< 256` (`< 154`); Stage-2d bounds `0 <= u < 8`, `0 <= j < 154`, `27 <= zb < 99`, `107 <= tb <= 153 < 154`; `write_lane` and `drain_lanes_rr` loop `w in 0..3`, `b in 0..63` -> `(w << 6) + b in [0..255]`.
3. **`g_lane_tid/ep_lo/ep_hi[64]`:** Strictly `0 <= lane < 64`.
4. **`g_ckpt[512][4]`:** `drain_lanes_rr` writes/reads `lane in [0..63]` (overwritten by `retrace_pair` before reading); `retrace_pair` uses `base_slot in {0, 256}`, `ck_idx < 256`, `0 <= lo_c <= mid <= hi_c <= 255`.
5. **Stack Locals & Appendix B:** `step_lo/hi[0..7]`, `max_stack = 6,672 <= 8,288` B; Appendix B `uint64_t` in `M64[64600..65535]`, all compute categories explicitly priced at `width = 64`.

- `ANCHOR:P0_PREPROC`: Appendix B deterministic preprocessor (`preproc_b0_r4.c`, pure `uint64_t` in `M64[64600..65535]`) exhaustive `ctr64 = 0 .. 68719476735` over `M153 = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, fully charged unconditionally at **`width = 64`** (`p0_pre_ctr64_add`, `p0_pre_ctr64_cmp`, `p0_pre_add64`, `p0_pre_xor64`, `p0_pre_cmp64`, `p0_pre_sel64`, `p0_pre_branch`, `p0_pre_mem_r` `2754624`/ctr, `p0_pre_mem_w` `1574336`/ctr, `p0_pre_mem_ctrl` `24 * K`/access; `P_G`, `P_ROTR32`, `P_CCOST` all macro-expanded, zero calls in Appendix B).
- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(s0)` (`0` g), zero-init + 64-lane `write_lane` on `g_s[256]` (`p1_init_mem_gs_r` `16,384` + `p1_init_mem_gs_w` `16,640`), `g_lane_*[64]` (`192`), local reads (`1,024`), `p1_mem_ctrl` (`821,760` `K`), plus `p1_init_add32`, `p1_init_cmp32`, `p1_init_bit_sel`, `p1_init_ctrl` (`CALL_RET=1,085` x `66`).
- `ANCHOR:P2A_STEP`: Plain-`static void b3_step_k64(void)` (`1` copy in `.text`, `4172 AND + 113 OR + 19045 XOR = 23330` 64-lane gates/step at `width = 64` across `N_STEPS = 5282200094453276001026447408940187648`) plus `direct_gate_components:p2a_step_callret` (`CALL_RET = 1,085` gates/call exact: `target-PC select[64] 192 + PC+4 add[64] 314 + lr write select[64] 192 + return-PC select[64] 192 + lr restore select[64] 192 + mux1 3`, `x 5282200094453276001026447408940187648` calls).
- `ANCHOR:P2A_S1`: Temporal `U = 8` batching across `N_BATCHES = 660275011806659500128305926117523456`: `p2a_s1_or64` (`103` `or[64]`), exact 64-gate `BOOL_OR64(h_any, _nz)` + `ep_flag` `OR2` in `direct_gate_components:p2a_s1_bool_nz64` (`64` g/batch), `p2a_slow_neq1` (`1` `not_equal[1]`), and `p2a_slow_branch` (`1` `conditional-branch256`).
- `ANCHOR:P2A_SUBEP`: 64-batch sub-epoch refill (`N_SUB_EP = 10316797059479054689504780095586304`): `p2a_sub_add32`, `p2a_sub_eq64` (`3`), `p2a_sub_branch` (`3`).
- `ANCHOR:P2A_OUTER`: Outer `2^30`-step epoch boundary (`N_EPOCHS = 4919432191600348801376714752`): `p2a_out_mem_r64` (`320`), `p2a_out_mem_w64` (`128`), `p2a_out_mem_ctrl` (`10,752` `K`), `p2a_out_add64`, `p2a_out_ucmp64`, `p2a_out_bit64`, `p2a_out_branch`.
- `ANCHOR:P2B_STAGE2`: 4-stage zero-bit filter (`D1=13 -> D2=17 -> D3=21 -> D4=40 -> FULL`, hard-capped at `S2A_CAP=43206746085098281039646019040315442`, `S2B_CAP=2700421630318642564977876190019716`, `S2C_CAP=168776351894915160311117261876233`, `S2_CAP=321915344037847824690088772`; runtime `u` loop only inside Stage-2d at `D4=40`, with `p2b_s2d_snap_rw_r`, `p2b_s2d_snap_rw_w`, `p2b_s2d_local_r`, `p2b_s2d_mem_ctrl` explicitly billed at `read/write(64,16)` + `24*K`, plus `direct_gate_components:p2b_s2a/b/c_bool_nz64`!).
- `ANCHOR:P2C_APPEND`: Packed `uint64_t` DP append (`p2c_dp_write` `R_MAX` covering BOTH Phase 2C and Phase 2D), `g_s[256]` RMW (`304`/`256`), `g_snap*` (`48`), `g_lane_*` (`2`/`6`), local `u64[4]` (`32`/`32`), `p2c_mem_ctrl` (`24 * K`), plus catch-up `f_w32_step`/`b3_compress_w32` and `finish_dp_restart`/`write_lane` `CALL_RET=1,085` x `(2 + 2*(U-1))`, capped at `MAX_TIDS + 1 = 61849`.
- `ANCHOR:P2D_DRAIN`: Shared plain-`static` `run_epoch_u_drain` (called by `drain_lanes_rr` `D_EP = 397870685115301196719980544` times and Pass-1 `walk_record_ckpts` `RET_EP = 129740440798467794984239104` times; `D_EP + RET_EP = 527611125913768991704219648` `CALL_RET=1,085` calls + `1` `drain_lanes_rr` call isolated in `direct_gate_components:p2d_drain_callret`, `D_TOT + RET_TOT = 566518132701343983867129673340157952`, `DRAIN_ZERO_CAP = 512`, `RET_ZERO_CAP = 256`): `p2d_drain_add32`, `p2d_drain_xor32`, `direct_gate_components:p2d_drain_mtop_xor1`, `p2d_drain_or32`, `p2d_drain_and32`, `direct_gate_components:p2d_drain_bool_nz`, `p2d_drain_bat_*` (incl. `+(D_EP+RET_EP)` final failed exit `cmp` and branch), `p2d_drain_ep_*`, `p2d_drain_hit_misc`, `p2d_drain_mem_r`, `p2d_drain_mem_w`, `p2d_drain_mem_ctrl` (`24 * K * 4774448221383614360639783681`).
- `ANCHOR:P3_HEAPSORT`: Non-recursive `heapsort_u64` (`1 x CALL_RET=1,085`) + `sift_down_u64` (`<= 2 * R_MAX x CALL_RET=1,085`) + adjacent scan (`p3_heap_read`, `p3_heap_write`, `p3_mem_ctrl`, `p3_heap_add32`, `p3_heap_bit64`, `p3_heap_cmp64`, `p3_heap_branch`).
- `ANCHOR:P4_RETRACE`: Pass-1 retrace runs via shared `run_epoch_u_drain` (`RET_EP = 129740440798467794984239104`, fully billed in `p2d_drain_*`); Pass-2 calls `f_w32_step`/`b3_compress_w32` (`<= 5078927931492582219486690768060416 = 14 * DELTA` calls; `p4_w32_add32`, `p4_w32_xor32`, `p4_ep_*` incl. `13 x CALL_RET=1,085`, plus `direct_gate_components:p4_f_w32_callret` `28 * DELTA * 1,085` gates), `g_ckpt[512][4]` (`2,048`/`2,048`), stack locals (`512`/`512`), `g_col_xa/xb[4]` (`16`/`16`), `p4_mem_ctrl` (`123,648`), `p4_out_sel`, and `verify_2blk_collision` (`4 x CALL_RET=1,085 = 4,340`, `target_compressions = 3`, `p4_verify_eq256`, `p4_verify_ctrl`).

## 8. Non-Circular Preprocessing, Certificate Note & Reproducible Verification Experiment

- `certificates/manifest.json` is intentionally empty (`{"schema_version": 2, "certificates": []}`); all score-critical and reproducibility evidence resides directly in `experiments/verify_b3_r4_k64.py` and `proof.md` Sections 2-7.
- `experiments/verify_b3_r4_k64.py` (`experiment:b3-r4-k64-mask12`): Self-contained `python-message-pairs-v1` verifier testing `B_0 -> CV_1`, exact `23330`-gate `OptDAG` count, `2,048/2,048` `K = 64` bitsliced OptDAG parity, `ADD_M{4000,4001,C000,C001}` and `F_W32_DRAIN` parity, `BOOL_OR64`/`BOOL_OR32` sanity, `256/256` comparator parity, `32/32` strict injectivity, `heapsort_u64` bounds, `256` un-amplified `E_cal = 64` 12-bit birthday calibration trials, `256/256` distinct 128-byte 2-block DP-retrace collisions, and 256-bit local avalanche diagnostics.

## Appendix A: Verbatim Freestanding ISO C99 Solver (`b3_r4_k64_dp.c`)

```c
/* Clean-room freestanding ISO C99 BLAKE3 r=4 K=64 U=8 U_d=2 bitsliced DP solver (v25).
 * 2-block ordinary collision M(x) = B0 || B1(x), B0=[0x37DBB227, 0x00000000, 0..0].
 * Pure M64[0..65535] (ab=16, 524,288 B region + .text + stack + 1,024 <= 1 MiB, zero subword RMWs),
 * plain-static b3_step_k64 billed CALL_RET=1,085, round-robin scalar drain reusing g_ckpt[0..63],
 * zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define B3_ROUNDS       4u
#define BATCH_U         8u
#define DRAIN_U         2u
#define DRAIN_ZERO_CAP  512u
#define B0_CTR_LO       0x37DBB227u
#define B0_CTR_HI       0x00000000u
#define R_MAX           59800u
#define MAX_TIDS        61848u
#define DP_D0           112u
#define DP_CMP_BITS     8u
#define DP_T            229u
#define DP_D1           13u
#define SNAP_LEN        154u
#define SUB_EP_MAX      2097152u
#define N_EPOCHS_LO     0x79F6160000000000ULL
#define N_EPOCHS_HI     0x000000000FE54249ULL
#define S2A_CAP_LO      0xFF3B645A1CAC0832ULL
#define S2A_CAP_HI      0x00085241CE25183FULL
#define S2B_CAP_LO      0xFFF3B645A1CAC084ULL
#define S2B_CAP_HI      0x000085241CE25183ULL
#define S2C_CAP_LO      0x3FFF3B645A1CAC09ULL
#define S2C_CAP_HI      0x0000085241CE2518ULL
#define S2_CAP_LO       0xC4A307FFE76C8B44ULL
#define S2_CAP_HI       0x00000000010A4839ULL
#define LCAP_EP_LO      0xECFEE1D000000000ULL
#define LCAP_EP_HI      0x0000000000478BBCULL
#define DRAIN_EP_LO     0x0EFADB8000000000ULL
#define DRAIN_EP_HI     0x0000000001491C65ULL
#define RET_EP_LO       0x637E52B800000000ULL
#define RET_EP_HI       0x00000000006B519BULL
#define RET_ZERO_CAP    256u
#define DELTA_EP_LO     0xBCECFEE1D0000000ULL
#define DELTA_EP_HI     0x000000000000478BULL
#define DELTA_LO        0x7400000000000000ULL
#define DELTA_HI        0x000011E2EF3B3FB8ULL

static const uint64_t K_IV64[4] = { 0xBB67AE856A09E667ULL, 0xA54FF53A3C6EF372ULL, 0x9B05688C510E527FULL, 0x5BE0CD191F83D9ABULL };
static const uint64_t K_CV164[4] = { 0xB226948E5628D350ULL, 0x8619F73C26968A74ULL, 0x67679DCDE354B4D2ULL, 0x2E14B72253E0B8A3ULL };
static const uint64_t K_MF64[4] = { 0x4000000140000001ULL, 0x40000000C0000000ULL, 0x40000001C0000001ULL, 0xC0000001C0000000ULL };
static const uint64_t K_V064[8] = {
  0x7776DC9C6CDE9FC2ULL, 0x18D6896CCF1A0592ULL, 0xB2BBC03EA802E694ULL, 0xD0E5FA6EA263E364ULL,
  0x0008B518B2125DCAULL, 0x965AEC6565537028ULL, 0x12452D05BFE4FDE6ULL, 0x42B682FDE58C423FULL };
#define K_IV_W(i) ((uint32_t)(K_IV64[(i)>>1] >> (((i)&1)*32)))
#define K_MF_W(i) ((uint32_t)(K_MF64[(i)>>1] >> (((i)&1)*32)))
#define K_V0_W(i) ((uint32_t)(K_V064[(i)>>1] >> (((i)&1)*32)))

static uint64_t g_dp[R_MAX];
static uint64_t g_ckpt[512][4];
uint64_t g_col_xa[4];
uint64_t g_col_xb[4];
static uint64_t g_w32_in[4];
static uint64_t g_w32_out[4];
static uint64_t g_s[256];
static uint64_t g_snap[BATCH_U * SNAP_LEN];
static uint64_t g_lane_tid[64];
static uint64_t g_lane_ep_lo[64];
static uint64_t g_lane_ep_hi[64];

#define PACK64(lo_, hi_) (((uint64_t)(uint32_t)(lo_)) | (((uint64_t)(uint32_t)(hi_)) << 32))
#define IX(k,r) (((k)+(r))%32)
#define HA(a,b,s,c) do { uint64_t _x=(a),_y=(b); (s)=_x^_y; (c)=_x&_y; } while(0)
#define HA1(a,b,s,c) do { uint64_t _x=(a),_y=(b); (s)=~(_x^_y); (c)=_x|_y; } while(0)
#define FA(a,b,ci,s,co) do { uint64_t _x=(a),_y=(b),_p=_x^_y; (s)=_p^(ci); (co)=_x^(_p&(_x^(ci))); } while(0)
#define PFA30(a,b,ci,s,co) do { uint64_t _x=(a),_y=(b),_z=(ci),_p=_x^_y,_q=_x^_z; (s)=~(_p^_z); (co)=_p|_q; } while(0)
#define B0_5G(_a,_b,_m,_s,_c) do { \
  uint64_t _g0,_g1,_g2,_g3,_g4; \
  _g0 = (_b) & (_m); \
  _g1 = (_b) ^ (_m); \
  _g2 = (_a) ^ (_g1); \
  _g3 = (_g1) & (~(_g2)); \
  _g4 = (_g0) ^ (_g3); \
  (_s) = (_g2); \
  (_c) = (_g4); \
} while (0)
#define B1_8G(_a,_b,_m,_ci,_s,_t0,_t1) do { \
  uint64_t _g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7; \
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
  uint64_t _g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7,_g8; \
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
  uint64_t _g0,_g1,_g2,_g3,_g4,_g5,_g6,_g7; \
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

#define ADD2_154R(A,ra,B,rb) do { uint64_t _c; HA((A)[IX(0,ra)],(B)[IX(0,rb)],(A)[IX(0,ra)],_c); \
  F8R(A,ra,B,rb,1); F8R(A,ra,B,rb,9); F8R(A,ra,B,rb,17); F4R(A,ra,B,rb,25); F1R(A,ra,B,rb,29); F1R(A,ra,B,rb,30); \
  (A)[IX(31,ra)]=((A)[IX(31,ra)]^(B)[IX(31,rb)])^_c; } while(0)
#define ADD3_153R(A,ra,B,rb,H,S31) do { uint64_t _c; H((A)[IX(0,ra)],(B)[IX(0,rb)],(A)[IX(0,ra)],_c); \
  F8R(A,ra,B,rb,1); F8R(A,ra,B,rb,9); F8R(A,ra,B,rb,17); F4R(A,ra,B,rb,25); F1R(A,ra,B,rb,29); \
  PFA30((A)[IX(30,ra)],(B)[IX(30,rb)],_c,(A)[IX(30,ra)],_c); (A)[IX(31,ra)]=S31(((A)[IX(31,ra)]^(B)[IX(31,rb)])^_c); } while(0)
#define ADD3_154R(A,ra,B,rb,H,S31) do { uint64_t _c; H((A)[IX(0,ra)],(B)[IX(0,rb)],(A)[IX(0,ra)],_c); \
  F8R(A,ra,B,rb,1); F8R(A,ra,B,rb,9); F8R(A,ra,B,rb,17); F4R(A,ra,B,rb,25); F1R(A,ra,B,rb,29); F1R(A,ra,B,rb,30); \
  (A)[IX(31,ra)]=S31(((A)[IX(31,ra)]^(B)[IX(31,rb)])^_c); } while(0)
#define ID(z) (z)
#define INV(z) (~(z))
#define ADD3_VR(A,ra,B,rb,M) do { uint64_t _c,_t0,_t1; \
  B0_5G((A)[IX(0,ra)],(B)[IX(0,rb)],(M)[0],(A)[IX(0,ra)],_c); B1_8G((A)[IX(1,ra)],(B)[IX(1,rb)],(M)[1],_c,(A)[IX(1,ra)],_t0,_t1); \
  M4R(A,ra,B,rb,M,2); M4R(A,ra,B,rb,M,6); M4R(A,ra,B,rb,M,10); M4R(A,ra,B,rb,M,14); M4R(A,ra,B,rb,M,18); M4R(A,ra,B,rb,M,22); M4R(A,ra,B,rb,M,26); \
  B30_8G((A)[IX(30,ra)],(B)[IX(30,rb)],(M)[30],_t0,_t1,(A)[IX(30,ra)],_c); \
  (A)[IX(31,ra)]=(((A)[IX(31,ra)]^(B)[IX(31,rb)])^(M)[31])^_c; } while(0)
#define AC0(D,S,i) do { uint64_t _xi=(S)[i]; (D)[i]=_xi^_cc; _cc=_xi&_cc; } while(0)
#define AC1(D,S,i) do { uint64_t _xi=(S)[i]; (D)[i]=~(_xi^_cc); _cc=_xi|_cc; } while(0)

static void b3_step_k64(void) {
  uint64_t _sv[16][32];
  { uint64_t _cc;
    _sv[0][0]=(g_s + 0)[0]; _sv[0][1]=(g_s + 0)[1]; _sv[0][2]=(g_s + 0)[2]; _sv[0][3]=(g_s + 0)[3]; _sv[0][4]=(g_s + 0)[4]; _sv[0][5]=(g_s + 0)[5]; _sv[0][6]=(g_s + 0)[6]; _sv[0][7]=(g_s + 0)[7]; _sv[0][8]=(g_s + 0)[8]; _sv[0][9]=(g_s + 0)[9]; _sv[0][10]=(g_s + 0)[10]; _sv[0][11]=(g_s + 0)[11]; _sv[0][12]=(g_s + 0)[12];
    _cc=(g_s + 0)[13]; _sv[0][13]=~(_cc);
    AC1(_sv[0],(g_s + 0),14); AC0(_sv[0],(g_s + 0),15); AC0(_sv[0],(g_s + 0),16); AC1(_sv[0],(g_s + 0),17); AC0(_sv[0],(g_s + 0),18); AC1(_sv[0],(g_s + 0),19);
    AC1(_sv[0],(g_s + 0),20); AC0(_sv[0],(g_s + 0),21); AC0(_sv[0],(g_s + 0),22); AC1(_sv[0],(g_s + 0),23); AC1(_sv[0],(g_s + 0),24); AC1(_sv[0],(g_s + 0),25);
    AC1(_sv[0],(g_s + 0),26); AC1(_sv[0],(g_s + 0),27); AC1(_sv[0],(g_s + 0),28); AC0(_sv[0],(g_s + 0),29); AC0(_sv[0],(g_s + 0),30);
    _sv[0][31]=((g_s + 0)[31])^_cc;
  }
  _sv[15][0]=_sv[0][16]; _sv[15][1]=~_sv[0][17]; _sv[15][2]=~_sv[0][18]; _sv[15][3]=_sv[0][19]; _sv[15][4]=~_sv[0][20]; _sv[15][5]=~_sv[0][21]; _sv[15][6]=_sv[0][22]; _sv[15][7]=~_sv[0][23];
  _sv[15][8]=_sv[0][24]; _sv[15][9]=~_sv[0][25]; _sv[15][10]=_sv[0][26]; _sv[15][11]=_sv[0][27]; _sv[15][12]=_sv[0][28]; _sv[15][13]=_sv[0][29]; _sv[15][14]=~_sv[0][30]; _sv[15][15]=_sv[0][31];
  _sv[15][16]=~_sv[0][0]; _sv[15][17]=_sv[0][1]; _sv[15][18]=~_sv[0][2]; _sv[15][19]=~_sv[0][3]; _sv[15][20]=~_sv[0][4]; _sv[15][21]=~_sv[0][5]; _sv[15][22]=~_sv[0][6]; _sv[15][23]=~_sv[0][7];
  _sv[15][24]=_sv[0][8]; _sv[15][25]=~_sv[0][9]; _sv[15][26]=_sv[0][10]; _sv[15][27]=_sv[0][11]; _sv[15][28]=_sv[0][12]; _sv[15][29]=_sv[0][13]; _sv[15][30]=_sv[0][14]; _sv[15][31]=~_sv[0][15];
  { uint64_t _cc;
    _sv[10][0]=_sv[15][0]; _sv[10][1]=_sv[15][1]; _sv[10][2]=_sv[15][2];
    _cc=_sv[15][3]; _sv[10][3]=~(_cc);
    AC0(_sv[10],_sv[15],4); AC1(_sv[10],_sv[15],5); AC0(_sv[10],_sv[15],6); AC0(_sv[10],_sv[15],7); AC0(_sv[10],_sv[15],8); AC0(_sv[10],_sv[15],9);
    AC0(_sv[10],_sv[15],10); AC0(_sv[10],_sv[15],11); AC1(_sv[10],_sv[15],12); AC1(_sv[10],_sv[15],13); AC1(_sv[10],_sv[15],14); AC0(_sv[10],_sv[15],15);
    AC1(_sv[10],_sv[15],16); AC1(_sv[10],_sv[15],17); AC0(_sv[10],_sv[15],18); AC0(_sv[10],_sv[15],19); AC1(_sv[10],_sv[15],20); AC0(_sv[10],_sv[15],21);
    AC1(_sv[10],_sv[15],22); AC0(_sv[10],_sv[15],23); AC1(_sv[10],_sv[15],24); AC0(_sv[10],_sv[15],25); AC1(_sv[10],_sv[15],26); AC0(_sv[10],_sv[15],27);
    AC0(_sv[10],_sv[15],28); AC1(_sv[10],_sv[15],29); AC1(_sv[10],_sv[15],30);
    _sv[10][31]=(_sv[15][31])^_cc;
  }
  _sv[5][0]=_sv[10][12]; _sv[5][1]=_sv[10][13]; _sv[5][2]=~_sv[10][14]; _sv[5][3]=~_sv[10][15]; _sv[5][4]=~_sv[10][16]; _sv[5][5]=~_sv[10][17]; _sv[5][6]=_sv[10][18]; _sv[5][7]=~_sv[10][19];
  _sv[5][8]=~_sv[10][20]; _sv[5][9]=~_sv[10][21]; _sv[5][10]=_sv[10][22]; _sv[5][11]=~_sv[10][23]; _sv[5][12]=_sv[10][24]; _sv[5][13]=~_sv[10][25]; _sv[5][14]=_sv[10][26]; _sv[5][15]=_sv[10][27];
  _sv[5][16]=~_sv[10][28]; _sv[5][17]=~_sv[10][29]; _sv[5][18]=_sv[10][30]; _sv[5][19]=~_sv[10][31]; _sv[5][20]=_sv[10][0]; _sv[5][21]=~_sv[10][1]; _sv[5][22]=~_sv[10][2]; _sv[5][23]=~_sv[10][3];
  _sv[5][24]=~_sv[10][4]; _sv[5][25]=~_sv[10][5]; _sv[5][26]=_sv[10][6]; _sv[5][27]=_sv[10][7]; _sv[5][28]=_sv[10][8]; _sv[5][29]=_sv[10][9]; _sv[5][30]=_sv[10][10]; _sv[5][31]=_sv[10][11];
  ADD3_VR(_sv[0],0,_sv[5],0,(g_s+32));
  XOR_INP(_sv[15],0,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],8);
  XOR_INP(_sv[5],0,_sv[10],0);
  { uint64_t _cc;
    _sv[1][0]=(g_s + 64)[0]; _sv[1][1]=(g_s + 64)[1]; _sv[1][2]=(g_s + 64)[2]; _sv[1][3]=(g_s + 64)[3]; _sv[1][4]=(g_s + 64)[4]; _sv[1][5]=(g_s + 64)[5]; _sv[1][6]=(g_s + 64)[6]; _sv[1][7]=(g_s + 64)[7]; _sv[1][8]=(g_s + 64)[8]; _sv[1][9]=(g_s + 64)[9]; _sv[1][10]=(g_s + 64)[10]; _sv[1][11]=(g_s + 64)[11]; _sv[1][12]=(g_s + 64)[12]; _sv[1][13]=(g_s + 64)[13];
    _cc=(g_s + 64)[14]; _sv[1][14]=~(_cc);
    AC1(_sv[1],(g_s + 64),15); AC0(_sv[1],(g_s + 64),16); AC1(_sv[1],(g_s + 64),17); AC0(_sv[1],(g_s + 64),18); AC1(_sv[1],(g_s + 64),19); AC1(_sv[1],(g_s + 64),20);
    AC0(_sv[1],(g_s + 64),21); AC1(_sv[1],(g_s + 64),22); AC1(_sv[1],(g_s + 64),23); AC1(_sv[1],(g_s + 64),24); AC0(_sv[1],(g_s + 64),25); AC0(_sv[1],(g_s + 64),26);
    AC1(_sv[1],(g_s + 64),27); AC1(_sv[1],(g_s + 64),28); AC0(_sv[1],(g_s + 64),29); AC0(_sv[1],(g_s + 64),30);
    _sv[1][31]=((g_s + 64)[31])^_cc;
  }
  _sv[12][0]=_sv[1][16]; _sv[12][1]=_sv[1][17]; _sv[12][2]=~_sv[1][18]; _sv[12][3]=_sv[1][19]; _sv[12][4]=_sv[1][20]; _sv[12][5]=~_sv[1][21]; _sv[12][6]=~_sv[1][22]; _sv[12][7]=~_sv[1][23];
  _sv[12][8]=~_sv[1][24]; _sv[12][9]=~_sv[1][25]; _sv[12][10]=~_sv[1][26]; _sv[12][11]=~_sv[1][27]; _sv[12][12]=~_sv[1][28]; _sv[12][13]=~_sv[1][29]; _sv[12][14]=_sv[1][30]; _sv[12][15]=~_sv[1][31];
  _sv[12][16]=_sv[1][0]; _sv[12][17]=~_sv[1][1]; _sv[12][18]=~_sv[1][2]; _sv[12][19]=_sv[1][3]; _sv[12][20]=_sv[1][4]; _sv[12][21]=~_sv[1][5]; _sv[12][22]=~_sv[1][6]; _sv[12][23]=~_sv[1][7];
  _sv[12][24]=~_sv[1][8]; _sv[12][25]=_sv[1][9]; _sv[12][26]=~_sv[1][10]; _sv[12][27]=~_sv[1][11]; _sv[12][28]=~_sv[1][12]; _sv[12][29]=~_sv[1][13]; _sv[12][30]=~_sv[1][14]; _sv[12][31]=~_sv[1][15];
  { uint64_t _cc;
    _cc=_sv[12][0]; _sv[11][0]=~(_cc);
    AC0(_sv[11],_sv[12],1); AC1(_sv[11],_sv[12],2); AC0(_sv[11],_sv[12],3); AC0(_sv[11],_sv[12],4); AC1(_sv[11],_sv[12],5); AC1(_sv[11],_sv[12],6);
    AC0(_sv[11],_sv[12],7); AC0(_sv[11],_sv[12],8); AC0(_sv[11],_sv[12],9); AC1(_sv[11],_sv[12],10); AC1(_sv[11],_sv[12],11); AC0(_sv[11],_sv[12],12);
    AC1(_sv[11],_sv[12],13); AC1(_sv[11],_sv[12],14); AC1(_sv[11],_sv[12],15); AC0(_sv[11],_sv[12],16); AC1(_sv[11],_sv[12],17); AC0(_sv[11],_sv[12],18);
    AC1(_sv[11],_sv[12],19); AC1(_sv[11],_sv[12],20); AC0(_sv[11],_sv[12],21); AC1(_sv[11],_sv[12],22); AC0(_sv[11],_sv[12],23); AC0(_sv[11],_sv[12],24);
    AC1(_sv[11],_sv[12],25); AC1(_sv[11],_sv[12],26); AC0(_sv[11],_sv[12],27); AC1(_sv[11],_sv[12],28); AC0(_sv[11],_sv[12],29); AC0(_sv[11],_sv[12],30);
    _sv[11][31]=~((_sv[12][31])^_cc);
  }
  _sv[6][0]=_sv[11][12]; _sv[6][1]=~_sv[11][13]; _sv[6][2]=~_sv[11][14]; _sv[6][3]=~_sv[11][15]; _sv[6][4]=~_sv[11][16]; _sv[6][5]=~_sv[11][17]; _sv[6][6]=_sv[11][18]; _sv[6][7]=_sv[11][19];
  _sv[6][8]=_sv[11][20]; _sv[6][9]=~_sv[11][21]; _sv[6][10]=~_sv[11][22]; _sv[6][11]=_sv[11][23]; _sv[6][12]=_sv[11][24]; _sv[6][13]=~_sv[11][25]; _sv[6][14]=_sv[11][26]; _sv[6][15]=_sv[11][27];
  _sv[6][16]=_sv[11][28]; _sv[6][17]=~_sv[11][29]; _sv[6][18]=_sv[11][30]; _sv[6][19]=~_sv[11][31]; _sv[6][20]=_sv[11][0]; _sv[6][21]=_sv[11][1]; _sv[6][22]=~_sv[11][2]; _sv[6][23]=_sv[11][3];
  _sv[6][24]=_sv[11][4]; _sv[6][25]=~_sv[11][5]; _sv[6][26]=~_sv[11][6]; _sv[6][27]=_sv[11][7]; _sv[6][28]=~_sv[11][8]; _sv[6][29]=~_sv[11][9]; _sv[6][30]=_sv[11][10]; _sv[6][31]=_sv[11][11];
  ADD3_VR(_sv[1],0,_sv[6],0,(g_s+96));
  XOR_INP(_sv[12],0,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],8);
  XOR_INP(_sv[6],0,_sv[11],0);
  { uint64_t _cc;
    _sv[2][0]=(g_s + 128)[0]; _sv[2][1]=(g_s + 128)[1]; _sv[2][2]=(g_s + 128)[2]; _sv[2][3]=(g_s + 128)[3]; _sv[2][4]=(g_s + 128)[4]; _sv[2][5]=(g_s + 128)[5]; _sv[2][6]=(g_s + 128)[6]; _sv[2][7]=(g_s + 128)[7]; _sv[2][8]=(g_s + 128)[8]; _sv[2][9]=(g_s + 128)[9]; _sv[2][10]=(g_s + 128)[10]; _sv[2][11]=(g_s + 128)[11]; _sv[2][12]=(g_s + 128)[12]; _sv[2][13]=(g_s + 128)[13]; _sv[2][14]=(g_s + 128)[14]; _sv[2][15]=(g_s + 128)[15]; _sv[2][16]=(g_s + 128)[16]; _sv[2][17]=(g_s + 128)[17]; _sv[2][18]=(g_s + 128)[18]; _sv[2][19]=(g_s + 128)[19]; _sv[2][20]=(g_s + 128)[20]; _sv[2][21]=(g_s + 128)[21]; _sv[2][22]=(g_s + 128)[22]; _sv[2][23]=(g_s + 128)[23]; _sv[2][24]=(g_s + 128)[24]; _sv[2][25]=(g_s + 128)[25]; _sv[2][26]=(g_s + 128)[26]; _sv[2][27]=(g_s + 128)[27]; _sv[2][28]=(g_s + 128)[28];
    _cc=(g_s + 128)[29]; _sv[2][29]=~(_cc);
    AC0(_sv[2],(g_s + 128),30);
    _sv[2][31]=~(((g_s + 128)[31])^_cc);
  }
  _sv[13][0]=~_sv[2][16]; _sv[13][1]=_sv[2][17]; _sv[13][2]=~_sv[2][18]; _sv[13][3]=_sv[2][19]; _sv[13][4]=_sv[2][20]; _sv[13][5]=_sv[2][21]; _sv[13][6]=~_sv[2][22]; _sv[13][7]=_sv[2][23];
  _sv[13][8]=_sv[2][24]; _sv[13][9]=~_sv[2][25]; _sv[13][10]=_sv[2][26]; _sv[13][11]=_sv[2][27]; _sv[13][12]=~_sv[2][28]; _sv[13][13]=_sv[2][29]; _sv[13][14]=_sv[2][30]; _sv[13][15]=_sv[2][31];
  _sv[13][16]=~_sv[2][0]; _sv[13][17]=_sv[2][1]; _sv[13][18]=~_sv[2][2]; _sv[13][19]=_sv[2][3]; _sv[13][20]=_sv[2][4]; _sv[13][21]=_sv[2][5]; _sv[13][22]=_sv[2][6]; _sv[13][23]=_sv[2][7];
  _sv[13][24]=~_sv[2][8]; _sv[13][25]=_sv[2][9]; _sv[13][26]=~_sv[2][10]; _sv[13][27]=~_sv[2][11]; _sv[13][28]=_sv[2][12]; _sv[13][29]=~_sv[2][13]; _sv[13][30]=_sv[2][14]; _sv[13][31]=_sv[2][15];
  { uint64_t _cc;
    _sv[8][0]=_sv[13][0];
    _cc=_sv[13][1]; _sv[8][1]=~(_cc);
    AC0(_sv[8],_sv[13],2); AC1(_sv[8],_sv[13],3); AC0(_sv[8],_sv[13],4); AC0(_sv[8],_sv[13],5); AC1(_sv[8],_sv[13],6); AC1(_sv[8],_sv[13],7);
    AC1(_sv[8],_sv[13],8); AC0(_sv[8],_sv[13],9); AC1(_sv[8],_sv[13],10); AC1(_sv[8],_sv[13],11); AC1(_sv[8],_sv[13],12); AC0(_sv[8],_sv[13],13);
    AC1(_sv[8],_sv[13],14); AC0(_sv[8],_sv[13],15); AC0(_sv[8],_sv[13],16); AC1(_sv[8],_sv[13],17); AC0(_sv[8],_sv[13],18); AC0(_sv[8],_sv[13],19);
    AC1(_sv[8],_sv[13],20); AC0(_sv[8],_sv[13],21); AC0(_sv[8],_sv[13],22); AC0(_sv[8],_sv[13],23); AC0(_sv[8],_sv[13],24); AC1(_sv[8],_sv[13],25);
    AC0(_sv[8],_sv[13],26); AC0(_sv[8],_sv[13],27); AC1(_sv[8],_sv[13],28); AC1(_sv[8],_sv[13],29); AC0(_sv[8],_sv[13],30);
    _sv[8][31]=~((_sv[13][31])^_cc);
  }
  _sv[7][0]=~_sv[8][12]; _sv[7][1]=~_sv[8][13]; _sv[7][2]=~_sv[8][14]; _sv[7][3]=~_sv[8][15]; _sv[7][4]=~_sv[8][16]; _sv[7][5]=_sv[8][17]; _sv[7][6]=~_sv[8][18]; _sv[7][7]=_sv[8][19];
  _sv[7][8]=_sv[8][20]; _sv[7][9]=~_sv[8][21]; _sv[7][10]=~_sv[8][22]; _sv[7][11]=~_sv[8][23]; _sv[7][12]=_sv[8][24]; _sv[7][13]=_sv[8][25]; _sv[7][14]=_sv[8][26]; _sv[7][15]=_sv[8][27];
  _sv[7][16]=~_sv[8][28]; _sv[7][17]=_sv[8][29]; _sv[7][18]=~_sv[8][30]; _sv[7][19]=~_sv[8][31]; _sv[7][20]=_sv[8][0]; _sv[7][21]=~_sv[8][1]; _sv[7][22]=~_sv[8][2]; _sv[7][23]=~_sv[8][3];
  _sv[7][24]=_sv[8][4]; _sv[7][25]=~_sv[8][5]; _sv[7][26]=~_sv[8][6]; _sv[7][27]=_sv[8][7]; _sv[7][28]=_sv[8][8]; _sv[7][29]=~_sv[8][9]; _sv[7][30]=_sv[8][10]; _sv[7][31]=~_sv[8][11];
  ADD3_VR(_sv[2],0,_sv[7],0,(g_s+160));
  XOR_INP(_sv[13],0,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],8);
  XOR_INP(_sv[7],0,_sv[8],0);
  { uint64_t _cc;
    _sv[3][0]=(g_s + 192)[0]; _sv[3][1]=(g_s + 192)[1]; _sv[3][2]=(g_s + 192)[2]; _sv[3][3]=(g_s + 192)[3]; _sv[3][4]=(g_s + 192)[4]; _sv[3][5]=(g_s + 192)[5]; _sv[3][6]=(g_s + 192)[6]; _sv[3][7]=(g_s + 192)[7]; _sv[3][8]=(g_s + 192)[8]; _sv[3][9]=(g_s + 192)[9]; _sv[3][10]=(g_s + 192)[10]; _sv[3][11]=(g_s + 192)[11];
    _cc=(g_s + 192)[12]; _sv[3][12]=~(_cc);
    AC1(_sv[3],(g_s + 192),13); AC1(_sv[3],(g_s + 192),14); AC0(_sv[3],(g_s + 192),15); AC1(_sv[3],(g_s + 192),16); AC0(_sv[3],(g_s + 192),17); AC0(_sv[3],(g_s + 192),18);
    AC1(_sv[3],(g_s + 192),19); AC1(_sv[3],(g_s + 192),20); AC0(_sv[3],(g_s + 192),21); AC1(_sv[3],(g_s + 192),22); AC1(_sv[3],(g_s + 192),23); AC0(_sv[3],(g_s + 192),24);
    AC0(_sv[3],(g_s + 192),25); AC0(_sv[3],(g_s + 192),26); AC0(_sv[3],(g_s + 192),27); AC0(_sv[3],(g_s + 192),28); AC0(_sv[3],(g_s + 192),29); AC1(_sv[3],(g_s + 192),30);
    _sv[3][31]=~(((g_s + 192)[31])^_cc);
  }
  _sv[14][0]=_sv[3][16]; _sv[14][1]=_sv[3][17]; _sv[14][2]=~_sv[3][18]; _sv[14][3]=~_sv[3][19]; _sv[14][4]=_sv[3][20]; _sv[14][5]=_sv[3][21]; _sv[14][6]=_sv[3][22]; _sv[14][7]=~_sv[3][23];
  _sv[14][8]=~_sv[3][24]; _sv[14][9]=_sv[3][25]; _sv[14][10]=~_sv[3][26]; _sv[14][11]=_sv[3][27]; _sv[14][12]=_sv[3][28]; _sv[14][13]=~_sv[3][29]; _sv[14][14]=~_sv[3][30]; _sv[14][15]=~_sv[3][31];
  _sv[14][16]=~_sv[3][0]; _sv[14][17]=~_sv[3][1]; _sv[14][18]=~_sv[3][2]; _sv[14][19]=~_sv[3][3]; _sv[14][20]=~_sv[3][4]; _sv[14][21]=~_sv[3][5]; _sv[14][22]=_sv[3][6]; _sv[14][23]=_sv[3][7];
  _sv[14][24]=_sv[3][8]; _sv[14][25]=~_sv[3][9]; _sv[14][26]=_sv[3][10]; _sv[14][27]=_sv[3][11]; _sv[14][28]=_sv[3][12]; _sv[14][29]=_sv[3][13]; _sv[14][30]=~_sv[3][14]; _sv[14][31]=_sv[3][15];
  { uint64_t _cc;
    _sv[9][0]=_sv[14][0]; _sv[9][1]=_sv[14][1]; _sv[9][2]=_sv[14][2];
    _cc=_sv[14][3]; _sv[9][3]=~(_cc);
    AC1(_sv[9],_sv[14],4); AC0(_sv[9],_sv[14],5); AC0(_sv[9],_sv[14],6); AC0(_sv[9],_sv[14],7); AC1(_sv[9],_sv[14],8); AC0(_sv[9],_sv[14],9);
    AC1(_sv[9],_sv[14],10); AC0(_sv[9],_sv[14],11); AC1(_sv[9],_sv[14],12); AC1(_sv[9],_sv[14],13); AC0(_sv[9],_sv[14],14); AC1(_sv[9],_sv[14],15);
    AC0(_sv[9],_sv[14],16); AC0(_sv[9],_sv[14],17); AC0(_sv[9],_sv[14],18); AC1(_sv[9],_sv[14],19); AC0(_sv[9],_sv[14],20); AC0(_sv[9],_sv[14],21);
    AC0(_sv[9],_sv[14],22); AC0(_sv[9],_sv[14],23); AC0(_sv[9],_sv[14],24); AC0(_sv[9],_sv[14],25); AC0(_sv[9],_sv[14],26); AC0(_sv[9],_sv[14],27);
    AC0(_sv[9],_sv[14],28); AC0(_sv[9],_sv[14],29); AC0(_sv[9],_sv[14],30);
    _sv[9][31]=(_sv[14][31])^_cc;
  }
  _sv[4][0]=_sv[9][12]; _sv[4][1]=~_sv[9][13]; _sv[4][2]=~_sv[9][14]; _sv[4][3]=~_sv[9][15]; _sv[4][4]=_sv[9][16]; _sv[4][5]=~_sv[9][17]; _sv[4][6]=_sv[9][18]; _sv[4][7]=_sv[9][19];
  _sv[4][8]=_sv[9][20]; _sv[4][9]=_sv[9][21]; _sv[4][10]=_sv[9][22]; _sv[4][11]=_sv[9][23]; _sv[4][12]=_sv[9][24]; _sv[4][13]=_sv[9][25]; _sv[4][14]=_sv[9][26]; _sv[4][15]=~_sv[9][27];
  _sv[4][16]=_sv[9][28]; _sv[4][17]=~_sv[9][29]; _sv[4][18]=_sv[9][30]; _sv[4][19]=~_sv[9][31]; _sv[4][20]=_sv[9][0]; _sv[4][21]=_sv[9][1]; _sv[4][22]=~_sv[9][2]; _sv[4][23]=_sv[9][3];
  _sv[4][24]=~_sv[9][4]; _sv[4][25]=_sv[9][5]; _sv[4][26]=_sv[9][6]; _sv[4][27]=~_sv[9][7]; _sv[4][28]=_sv[9][8]; _sv[4][29]=~_sv[9][9]; _sv[4][30]=~_sv[9][10]; _sv[4][31]=_sv[9][11];
  ADD3_VR(_sv[3],0,_sv[4],0,(g_s+224));
  XOR_INP(_sv[14],0,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],8);
  XOR_INP(_sv[4],0,_sv[9],0);
  ADD3_153R(_sv[0],0,_sv[4],7,HA,INV);
  XOR_INP(_sv[12],8,_sv[0],0);
  ADD2_154R(_sv[8],0,_sv[12],24);
  XOR_INP(_sv[4],7,_sv[8],0);
  ADD3_153R(_sv[0],0,_sv[4],19,HA,INV);
  XOR_INP(_sv[12],24,_sv[0],0);
  ADD2_154R(_sv[8],0,_sv[12],0);
  XOR_INP(_sv[4],19,_sv[8],0);
  ADD3_153R(_sv[1],0,_sv[5],7,HA,ID);
  XOR_INP(_sv[13],8,_sv[1],0);
  ADD2_154R(_sv[9],0,_sv[13],24);
  XOR_INP(_sv[5],7,_sv[9],0);
  ADD3_VR(_sv[1],0,_sv[5],19,(g_s+64));
  XOR_INP(_sv[13],24,_sv[1],0);
  ADD2_154R(_sv[9],0,_sv[13],0);
  XOR_INP(_sv[5],19,_sv[9],0);
  ADD3_153R(_sv[2],0,_sv[6],7,HA1,INV);
  XOR_INP(_sv[14],8,_sv[2],0);
  ADD2_154R(_sv[10],0,_sv[14],24);
  XOR_INP(_sv[6],7,_sv[10],0);
  ADD3_153R(_sv[2],0,_sv[6],19,HA1,ID);
  XOR_INP(_sv[14],24,_sv[2],0);
  ADD2_154R(_sv[10],0,_sv[14],0);
  XOR_INP(_sv[6],19,_sv[10],0);
  ADD3_153R(_sv[3],0,_sv[7],7,HA1,INV);
  XOR_INP(_sv[15],8,_sv[3],0);
  ADD2_154R(_sv[11],0,_sv[15],24);
  XOR_INP(_sv[7],7,_sv[11],0);
  ADD3_VR(_sv[3],0,_sv[7],19,(g_s+160));
  XOR_INP(_sv[15],24,_sv[3],0);
  ADD2_154R(_sv[11],0,_sv[15],0);
  XOR_INP(_sv[7],19,_sv[11],0);
  ADD3_153R(_sv[0],0,_sv[5],26,HA1,ID);
  XOR_INP(_sv[15],0,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],16);
  XOR_INP(_sv[5],26,_sv[10],0);
  ADD3_VR(_sv[0],0,_sv[5],6,(g_s+96));
  XOR_INP(_sv[15],16,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],24);
  XOR_INP(_sv[5],6,_sv[10],0);
  ADD3_VR(_sv[1],0,_sv[6],26,(g_s+128));
  XOR_INP(_sv[12],0,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],16);
  XOR_INP(_sv[6],26,_sv[11],0);
  ADD3_153R(_sv[1],0,_sv[6],6,HA1,ID);
  XOR_INP(_sv[12],16,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],24);
  XOR_INP(_sv[6],6,_sv[11],0);
  ADD3_VR(_sv[2],0,_sv[7],26,(g_s+32));
  XOR_INP(_sv[13],0,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],16);
  XOR_INP(_sv[7],26,_sv[8],0);
  ADD3_VR(_sv[2],0,_sv[7],6,(g_s+192));
  XOR_INP(_sv[13],16,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],24);
  XOR_INP(_sv[7],6,_sv[8],0);
  ADD3_VR(_sv[3],0,_sv[4],26,(g_s+224));
  XOR_INP(_sv[14],0,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],16);
  XOR_INP(_sv[4],26,_sv[9],0);
  ADD3_VR(_sv[3],0,_sv[4],6,(g_s+0));
  XOR_INP(_sv[14],16,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],24);
  XOR_INP(_sv[4],6,_sv[9],0);
  ADD3_153R(_sv[0],0,_sv[4],13,HA,ID);
  XOR_INP(_sv[12],24,_sv[0],0);
  ADD2_154R(_sv[8],0,_sv[12],8);
  XOR_INP(_sv[4],13,_sv[8],0);
  ADD3_153R(_sv[0],0,_sv[4],25,HA1,INV);
  XOR_INP(_sv[12],8,_sv[0],0);
  ADD2_154R(_sv[8],0,_sv[12],16);
  XOR_INP(_sv[4],25,_sv[8],0);
  ADD3_VR(_sv[1],0,_sv[5],13,(g_s+64));
  XOR_INP(_sv[13],24,_sv[1],0);
  ADD2_154R(_sv[9],0,_sv[13],8);
  XOR_INP(_sv[5],13,_sv[9],0);
  ADD3_VR(_sv[1],0,_sv[5],25,(g_s+128));
  XOR_INP(_sv[13],8,_sv[1],0);
  ADD2_154R(_sv[9],0,_sv[13],16);
  XOR_INP(_sv[5],25,_sv[9],0);
  ADD3_VR(_sv[2],0,_sv[6],13,(g_s+160));
  XOR_INP(_sv[14],24,_sv[2],0);
  ADD2_154R(_sv[10],0,_sv[14],8);
  XOR_INP(_sv[6],13,_sv[10],0);
  ADD3_153R(_sv[2],0,_sv[6],25,HA,INV);
  XOR_INP(_sv[14],8,_sv[2],0);
  ADD2_154R(_sv[10],0,_sv[14],16);
  XOR_INP(_sv[6],25,_sv[10],0);
  ADD3_153R(_sv[3],0,_sv[7],13,HA1,INV);
  XOR_INP(_sv[15],24,_sv[3],0);
  ADD2_154R(_sv[11],0,_sv[15],8);
  XOR_INP(_sv[7],13,_sv[11],0);
  ADD3_VR(_sv[3],0,_sv[7],25,(g_s+192));
  XOR_INP(_sv[15],8,_sv[3],0);
  ADD2_154R(_sv[11],0,_sv[15],16);
  XOR_INP(_sv[7],25,_sv[11],0);
  ADD3_153R(_sv[0],0,_sv[5],0,HA,INV);
  XOR_INP(_sv[15],16,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],0);
  XOR_INP(_sv[5],0,_sv[10],0);
  ADD3_153R(_sv[0],0,_sv[5],12,HA1,ID);
  XOR_INP(_sv[15],0,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],8);
  XOR_INP(_sv[5],12,_sv[10],0);
  ADD3_VR(_sv[1],0,_sv[6],0,(g_s+32));
  XOR_INP(_sv[12],16,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],0);
  XOR_INP(_sv[6],0,_sv[11],0);
  ADD3_153R(_sv[1],0,_sv[6],12,HA1,ID);
  XOR_INP(_sv[12],0,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],8);
  XOR_INP(_sv[6],12,_sv[11],0);
  ADD3_VR(_sv[2],0,_sv[7],0,(g_s+96));
  XOR_INP(_sv[13],16,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],0);
  XOR_INP(_sv[7],0,_sv[8],0);
  ADD3_VR(_sv[2],0,_sv[7],12,(g_s+224));
  XOR_INP(_sv[13],0,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],8);
  XOR_INP(_sv[7],12,_sv[8],0);
  ADD3_VR(_sv[3],0,_sv[4],0,(g_s+0));
  XOR_INP(_sv[14],16,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],0);
  XOR_INP(_sv[4],0,_sv[9],0);
  ADD3_153R(_sv[3],0,_sv[4],12,HA1,ID);
  XOR_INP(_sv[14],0,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],8);
  XOR_INP(_sv[4],12,_sv[9],0);
  ADD3_VR(_sv[0],0,_sv[4],19,(g_s+64));
  XOR_INP(_sv[12],8,_sv[0],0);
  ADD2_154R(_sv[8],0,_sv[12],24);
  XOR_INP(_sv[4],19,_sv[8],0);
  ADD3_153R(_sv[0],0,_sv[4],31,HA1,INV);
  XOR_INP(_sv[12],24,_sv[0],0);
  ADD2_154R(_sv[8],0,_sv[12],0);
  XOR_INP(_sv[4],31,_sv[8],0);
  ADD3_VR(_sv[1],0,_sv[5],19,(g_s+128));
  XOR_INP(_sv[13],8,_sv[1],0);
  ADD2_154R(_sv[9],0,_sv[13],24);
  XOR_INP(_sv[5],19,_sv[9],0);
  ADD3_VR(_sv[1],0,_sv[5],31,(g_s+32));
  XOR_INP(_sv[13],24,_sv[1],0);
  ADD2_154R(_sv[9],0,_sv[13],0);
  XOR_INP(_sv[5],31,_sv[9],0);
  ADD3_VR(_sv[2],0,_sv[6],19,(g_s+192));
  XOR_INP(_sv[14],8,_sv[2],0);
  ADD2_154R(_sv[10],0,_sv[14],24);
  XOR_INP(_sv[6],19,_sv[10],0);
  ADD3_153R(_sv[2],0,_sv[6],31,HA,ID);
  XOR_INP(_sv[14],24,_sv[2],0);
  ADD2_154R(_sv[10],0,_sv[14],0);
  XOR_INP(_sv[6],31,_sv[10],0);
  ADD3_VR(_sv[3],0,_sv[7],19,(g_s+160));
  XOR_INP(_sv[15],8,_sv[3],0);
  ADD2_154R(_sv[11],0,_sv[15],24);
  XOR_INP(_sv[7],19,_sv[11],0);
  ADD3_VR(_sv[3],0,_sv[7],31,(g_s+224));
  XOR_INP(_sv[15],24,_sv[3],0);
  ADD2_154R(_sv[11],0,_sv[15],0);
  XOR_INP(_sv[7],31,_sv[11],0);
  ADD3_153R(_sv[0],0,_sv[5],6,HA1,INV);
  XOR_INP(_sv[15],0,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],16);
  XOR_INP(_sv[5],6,_sv[10],0);
  ADD3_153R(_sv[0],0,_sv[5],18,HA1,ID);
  XOR_INP(_sv[15],16,_sv[0],0);
  ADD2_154R(_sv[10],0,_sv[15],24);
  XOR_INP(_sv[5],18,_sv[10],0);
  ADD3_VR(_sv[1],0,_sv[6],6,(g_s+96));
  XOR_INP(_sv[12],0,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],16);
  XOR_INP(_sv[6],6,_sv[11],0);
  ADD3_153R(_sv[1],0,_sv[6],18,HA,INV);
  XOR_INP(_sv[12],16,_sv[1],0);
  ADD2_154R(_sv[11],0,_sv[12],24);
  XOR_INP(_sv[6],18,_sv[11],0);
  ADD3_153R(_sv[2],0,_sv[7],6,HA1,ID);
  XOR_INP(_sv[13],0,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],16);
  XOR_INP(_sv[7],6,_sv[8],0);
  ADD3_VR(_sv[2],0,_sv[7],18,(g_s+0));
  XOR_INP(_sv[13],16,_sv[2],0);
  ADD2_154R(_sv[8],0,_sv[13],24);
  XOR_INP(_sv[7],18,_sv[8],0);
  ADD3_153R(_sv[3],0,_sv[4],6,HA1,ID);
  XOR_INP(_sv[14],0,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],16);
  XOR_INP(_sv[4],6,_sv[9],0);
  ADD3_153R(_sv[3],0,_sv[4],18,HA,INV);
  XOR_INP(_sv[14],16,_sv[3],0);
  ADD2_154R(_sv[9],0,_sv[14],24);
  XOR_INP(_sv[4],18,_sv[9],0);
  XORW32R((g_s+0),_sv[0],0,_sv[8],0);
  XORW32R((g_s+32),_sv[1],0,_sv[9],0);
  XORW32R((g_s+64),_sv[2],0,_sv[10],0);
  XORW32R((g_s+96),_sv[3],0,_sv[11],0);
  XORW32R((g_s+128),_sv[4],25,_sv[12],24);
  XORW32R((g_s+160),_sv[5],25,_sv[13],24);
  XORW32R((g_s+192),_sv[6],25,_sv[14],24);
  XORW32R((g_s+224),_sv[7],25,_sv[15],24);
}

#define SCPY1(D,k) (D)[k]=g_s[(k)+DP_D1]
#define SCPY4(D,k) SCPY1(D,k); SCPY1(D,(k)+1); SCPY1(D,(k)+2); SCPY1(D,(k)+3)
#define SCPY8(D,k) SCPY4(D,k); SCPY4(D,(k)+4)
#define SAVE_SNAP(D) do { \
  SCPY8(D,0); SCPY8(D,8); SCPY8(D,16); SCPY8(D,24); SCPY8(D,32); SCPY8(D,40); SCPY8(D,48); SCPY8(D,56); \
  SCPY8(D,64); SCPY8(D,72); SCPY8(D,80); SCPY8(D,88); SCPY8(D,96); SCPY8(D,104); SCPY8(D,112); SCPY8(D,120); \
  SCPY8(D,128); SCPY8(D,136); SCPY8(D,144); SCPY1(D,152); SCPY1(D,153); \
} while(0)

#define BOOL_OR64(x_, out_) do { \
  uint64_t _o32 = (x_) | ((x_) >> 32); \
  uint64_t _o16 = _o32 | (_o32 >> 16); \
  uint64_t _o8  = _o16 | (_o16 >> 8); \
  uint64_t _o4  = _o8  | (_o8  >> 4); \
  uint64_t _o2  = _o4  | (_o4  >> 2); \
  (out_) = (uint32_t)((_o2 | (_o2 >> 1)) & 1ULL); \
} while (0)

#define BOOL_OR32(x_, out_) do { \
  uint32_t _o16 = (x_) | ((x_) >> 16); \
  uint32_t _o8  = _o16 | (_o16 >> 8); \
  uint32_t _o4  = _o8  | (_o8  >> 4); \
  uint32_t _o2  = _o4  | (_o4  >> 2); \
  (out_) = (_o2 | (_o2 >> 1)) & 1u; \
} while (0)

#define ROTR32(x, n) (((x) >> (n)) | ((x) << (32u - (n))))
#define G_W32(v, a, b, c, d, mx, my) do { \
  (v)[a] = (v)[a] + (v)[b] + (mx); (v)[d] = ROTR32((v)[d] ^ (v)[a], 16u); \
  (v)[c] = (v)[c] + (v)[d];        (v)[b] = ROTR32((v)[b] ^ (v)[c], 12u); \
  (v)[a] = (v)[a] + (v)[b] + (my); (v)[d] = ROTR32((v)[d] ^ (v)[a], 8u);  \
  (v)[c] = (v)[c] + (v)[d];        (v)[b] = ROTR32((v)[b] ^ (v)[c], 7u);  \
} while (0)

#define ADD_M4000(a_, b_, out_) do { uint32_t _t = (a_) + (b_); (out_) = _t ^ (0x40000000u | ((_t & 0x40000000u) << 1)); } while (0)
#define ADD_M4001(a_, b_, out_) do { uint32_t _t = ~((~(a_)) + (~(b_))); (out_) = _t ^ (0x40000000u | ((_t & 0x40000000u) << 1)); } while (0)
#define ADD_MC000(a_, b_, out_) do { uint32_t _t = (a_) + (b_); (out_) = _t ^ (0x40000000u | (((~_t) & 0x40000000u) << 1)); } while (0)
#define ADD_MC001(a_, b_, out_) do { uint32_t _t = ~((~(a_)) + (~(b_))); (out_) = _t ^ (0x40000000u | (((~_t) & 0x40000000u) << 1)); } while (0)

static void b3_compress_w32(const uint64_t cv[4], const uint64_t m[8], uint32_t flags, uint64_t out[4]) {
  uint32_t v[16];
  uint32_t mw[16] = {
    (uint32_t)m[0],(uint32_t)(m[0]>>32),(uint32_t)m[1],(uint32_t)(m[1]>>32),
    (uint32_t)m[2],(uint32_t)(m[2]>>32),(uint32_t)m[3],(uint32_t)(m[3]>>32),
    (uint32_t)m[4],(uint32_t)(m[4]>>32),(uint32_t)m[5],(uint32_t)(m[5]>>32),
    (uint32_t)m[6],(uint32_t)(m[6]>>32),(uint32_t)m[7],(uint32_t)(m[7]>>32) };
  v[0]=(uint32_t)cv[0]; v[1]=(uint32_t)(cv[0]>>32); v[2]=(uint32_t)cv[1]; v[3]=(uint32_t)(cv[1]>>32);
  v[4]=(uint32_t)cv[2]; v[5]=(uint32_t)(cv[2]>>32); v[6]=(uint32_t)cv[3]; v[7]=(uint32_t)(cv[3]>>32);
  v[8]=K_IV_W(0); v[9]=K_IV_W(1); v[10]=K_IV_W(2); v[11]=K_IV_W(3); v[12]=0u; v[13]=0u; v[14]=64u; v[15]=flags;
  G_W32(v,0,4, 8,12,mw[0],mw[1]); G_W32(v,1,5, 9,13,mw[2],mw[3]);
  G_W32(v,2,6,10,14,mw[4],mw[5]); G_W32(v,3,7,11,15,mw[6],mw[7]);
  G_W32(v,0,5,10,15,mw[8],mw[9]); G_W32(v,1,6,11,12,mw[10],mw[11]);
  G_W32(v,2,7, 8,13,mw[12],mw[13]); G_W32(v,3,4, 9,14,mw[14],mw[15]);
  G_W32(v,0,4, 8,12,mw[2],mw[6]); G_W32(v,1,5, 9,13,mw[3],mw[10]);
  G_W32(v,2,6,10,14,mw[7],mw[0]); G_W32(v,3,7,11,15,mw[4],mw[13]);
  G_W32(v,0,5,10,15,mw[1],mw[11]); G_W32(v,1,6,11,12,mw[12],mw[5]);
  G_W32(v,2,7, 8,13,mw[9],mw[14]); G_W32(v,3,4, 9,14,mw[15],mw[8]);
  G_W32(v,0,4, 8,12,mw[3],mw[4]); G_W32(v,1,5, 9,13,mw[10],mw[12]);
  G_W32(v,2,6,10,14,mw[13],mw[2]); G_W32(v,3,7,11,15,mw[7],mw[14]);
  G_W32(v,0,5,10,15,mw[6],mw[5]); G_W32(v,1,6,11,12,mw[9],mw[0]);
  G_W32(v,2,7, 8,13,mw[11],mw[15]); G_W32(v,3,4, 9,14,mw[8],mw[1]);
  G_W32(v,0,4, 8,12,mw[10],mw[7]); G_W32(v,1,5, 9,13,mw[12],mw[9]);
  G_W32(v,2,6,10,14,mw[14],mw[3]); G_W32(v,3,7,11,15,mw[13],mw[15]);
  G_W32(v,0,5,10,15,mw[4],mw[0]); G_W32(v,1,6,11,12,mw[11],mw[2]);
  G_W32(v,2,7, 8,13,mw[5],mw[8]); G_W32(v,3,4, 9,14,mw[1],mw[6]);
  out[0]=PACK64(v[0]^v[8], v[1]^v[9]);  out[1]=PACK64(v[2]^v[10], v[3]^v[11]);
  out[2]=PACK64(v[4]^v[12], v[5]^v[13]); out[3]=PACK64(v[6]^v[14], v[7]^v[15]);
}

static void f_w32_step(void) {
  uint64_t m[8] = { K_MF64[0],K_MF64[1],K_MF64[2],K_MF64[3], g_w32_in[0],g_w32_in[1],g_w32_in[2],g_w32_in[3] };
  b3_compress_w32(K_CV164, m, 10u, g_w32_out);
}

#define F_W32_DRAIN(in_, out_) do { \
  uint32_t _dv0=K_V0_W(0),_dv1=K_V0_W(1),_dv2=K_V0_W(2),_dv3=K_V0_W(3),_dv4=K_V0_W(4),_dv5=K_V0_W(5),_dv6=K_V0_W(6),_dv7=K_V0_W(7); \
  uint32_t _dv8=K_V0_W(8),_dv9=K_V0_W(9),_dv10=K_V0_W(10),_dv11=K_V0_W(11),_dv12=K_V0_W(12),_dv13=K_V0_W(13),_dv14=K_V0_W(14),_dv15=K_V0_W(15); \
  uint32_t _dm8=(in_)[0],_dm9=(in_)[1],_dm10=(in_)[2],_dm11=(in_)[3],_dm12=(in_)[4],_dm13=(in_)[5],_dm14=(in_)[6],_dm15=(in_)[7]; \
  _dv0=_dm8+0x1F9A6000u; _dv15=ROTR32(_dv0^0x42B682FDu,16u); _dv10=_dv15+0x65537028u; _dv5=ROTR32(_dv10^0xB2BBC03Eu,12u); \
  _dv0=_dv0+_dv5+_dm9; _dv15=ROTR32(_dv15^_dv0,8u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,7u); \
  _dv1=_dm10+0x19DAC000u; _dv12=ROTR32(_dv1^0xBFE4FDE6u,16u); _dv11=_dv12+0x965AEC65u; _dv6=ROTR32(_dv11^0xA263E364u,12u); \
  _dv1=_dv1+_dv6+_dm11; _dv12=ROTR32(_dv12^_dv1,8u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,7u); \
  _dv2=_dm12+0xA0000000u; _dv13=ROTR32(_dv2^0x12452D05u,16u); _dv8=_dv13+0xB2125DCAu; _dv7=ROTR32(_dv8^0xD0E5FA6Eu,12u); \
  _dv2=_dv2+_dv7+_dm13; _dv13=ROTR32(_dv13^_dv2,8u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,7u); \
  _dv3=_dm14+0xC0D97000u; _dv14=ROTR32(_dv3^0xE58C423Fu,16u); _dv9=_dv14+0x0008B518u; _dv4=ROTR32(_dv9^0xA802E694u,12u); \
  _dv3=_dv3+_dv4+_dm15; _dv14=ROTR32(_dv14^_dv3,8u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,7u); \
  ADD_MC000(_dv0,_dv4,_dv0); _dv12=ROTR32(_dv12^_dv0,16u); _dv8=_dv8+_dv12; _dv4=ROTR32(_dv4^_dv8,12u); \
  ADD_MC000(_dv0,_dv4,_dv0); _dv12=ROTR32(_dv12^_dv0,8u); _dv8=_dv8+_dv12; _dv4=ROTR32(_dv4^_dv8,7u); \
  ADD_M4000(_dv1,_dv5,_dv1); _dv13=ROTR32(_dv13^_dv1,16u); _dv9=_dv9+_dv13; _dv5=ROTR32(_dv5^_dv9,12u); \
  _dv1=_dv1+_dv5+_dm10; _dv13=ROTR32(_dv13^_dv1,8u); _dv9=_dv9+_dv13; _dv5=ROTR32(_dv5^_dv9,7u); \
  ADD_MC001(_dv2,_dv6,_dv2); _dv14=ROTR32(_dv14^_dv2,16u); _dv10=_dv10+_dv14; _dv6=ROTR32(_dv6^_dv10,12u); \
  ADD_M4001(_dv2,_dv6,_dv2); _dv14=ROTR32(_dv14^_dv2,8u); _dv10=_dv10+_dv14; _dv6=ROTR32(_dv6^_dv10,7u); \
  ADD_MC001(_dv3,_dv7,_dv3); _dv15=ROTR32(_dv15^_dv3,16u); _dv11=_dv11+_dv15; _dv7=ROTR32(_dv7^_dv11,12u); \
  _dv3=_dv3+_dv7+_dm13; _dv15=ROTR32(_dv15^_dv3,8u); _dv11=_dv11+_dv15; _dv7=ROTR32(_dv7^_dv11,7u); \
  ADD_M4001(_dv0,_dv5,_dv0); _dv15=ROTR32(_dv15^_dv0,16u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,12u); \
  _dv0=_dv0+_dv5+_dm11; _dv15=ROTR32(_dv15^_dv0,8u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,7u); \
  _dv1=_dv1+_dv6+_dm12; _dv12=ROTR32(_dv12^_dv1,16u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,12u); \
  ADD_M4001(_dv1,_dv6,_dv1); _dv12=ROTR32(_dv12^_dv1,8u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,7u); \
  _dv2=_dv2+_dv7+_dm9; _dv13=ROTR32(_dv13^_dv2,16u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,12u); \
  _dv2=_dv2+_dv7+_dm14; _dv13=ROTR32(_dv13^_dv2,8u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,7u); \
  _dv3=_dv3+_dv4+_dm15; _dv14=ROTR32(_dv14^_dv3,16u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,12u); \
  _dv3=_dv3+_dv4+_dm8; _dv14=ROTR32(_dv14^_dv3,8u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,7u); \
  ADD_M4000(_dv0,_dv4,_dv0); _dv12=ROTR32(_dv12^_dv0,16u); _dv8=_dv8+_dv12; _dv4=ROTR32(_dv4^_dv8,12u); \
  ADD_MC001(_dv0,_dv4,_dv0); _dv12=ROTR32(_dv12^_dv0,8u); _dv8=_dv8+_dv12; _dv4=ROTR32(_dv4^_dv8,7u); \
  _dv1=_dv1+_dv5+_dm10; _dv13=ROTR32(_dv13^_dv1,16u); _dv9=_dv9+_dv13; _dv5=ROTR32(_dv5^_dv9,12u); \
  _dv1=_dv1+_dv5+_dm12; _dv13=ROTR32(_dv13^_dv1,8u); _dv9=_dv9+_dv13; _dv5=ROTR32(_dv5^_dv9,7u); \
  _dv2=_dv2+_dv6+_dm13; _dv14=ROTR32(_dv14^_dv2,16u); _dv10=_dv10+_dv14; _dv6=ROTR32(_dv6^_dv10,12u); \
  ADD_MC000(_dv2,_dv6,_dv2); _dv14=ROTR32(_dv14^_dv2,8u); _dv10=_dv10+_dv14; _dv6=ROTR32(_dv6^_dv10,7u); \
  ADD_MC001(_dv3,_dv7,_dv3); _dv15=ROTR32(_dv15^_dv3,16u); _dv11=_dv11+_dv15; _dv7=ROTR32(_dv7^_dv11,12u); \
  _dv3=_dv3+_dv7+_dm14; _dv15=ROTR32(_dv15^_dv3,8u); _dv11=_dv11+_dv15; _dv7=ROTR32(_dv7^_dv11,7u); \
  ADD_MC000(_dv0,_dv5,_dv0); _dv15=ROTR32(_dv15^_dv0,16u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,12u); \
  ADD_M4001(_dv0,_dv5,_dv0); _dv15=ROTR32(_dv15^_dv0,8u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,7u); \
  _dv1=_dv1+_dv6+_dm9; _dv12=ROTR32(_dv12^_dv1,16u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,12u); \
  ADD_M4001(_dv1,_dv6,_dv1); _dv12=ROTR32(_dv12^_dv1,8u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,7u); \
  _dv2=_dv2+_dv7+_dm11; _dv13=ROTR32(_dv13^_dv2,16u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,12u); \
  _dv2=_dv2+_dv7+_dm15; _dv13=ROTR32(_dv13^_dv2,8u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,7u); \
  _dv3=_dv3+_dv4+_dm8; _dv14=ROTR32(_dv14^_dv3,16u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,12u); \
  ADD_M4001(_dv3,_dv4,_dv3); _dv14=ROTR32(_dv14^_dv3,8u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,7u); \
  _dv0=_dv0+_dv4+_dm10; _dv12=ROTR32(_dv12^_dv0,16u); _dv8=_dv8+_dv12; _dv4=ROTR32(_dv4^_dv8,12u); \
  ADD_MC001(_dv0,_dv4,_dv0); _dv12=ROTR32(_dv12^_dv0,8u); _dv8=_dv8+_dv12; _dv4=ROTR32(_dv4^_dv8,7u); \
  _dv1=_dv1+_dv5+_dm12; _dv13=ROTR32(_dv13^_dv1,16u); _dv9=_dv9+_dv13; _dv5=ROTR32(_dv5^_dv9,12u); \
  _dv1=_dv1+_dv5+_dm9; _dv13=ROTR32(_dv13^_dv1,8u); _dv9=_dv9+_dv13; _dv5=ROTR32(_dv5^_dv9,7u); \
  _dv2=_dv2+_dv6+_dm14; _dv14=ROTR32(_dv14^_dv2,16u); _dv10=_dv10+_dv14; _dv6=ROTR32(_dv6^_dv10,12u); \
  ADD_M4000(_dv2,_dv6,_dv2); _dv14=ROTR32(_dv14^_dv2,8u); _dv10=_dv10+_dv14; _dv6=ROTR32(_dv6^_dv10,7u); \
  _dv3=_dv3+_dv7+_dm13; _dv15=ROTR32(_dv15^_dv3,16u); _dv11=_dv11+_dv15; _dv7=ROTR32(_dv7^_dv11,12u); \
  _dv3=_dv3+_dv7+_dm15; _dv15=ROTR32(_dv15^_dv3,8u); _dv11=_dv11+_dv15; _dv7=ROTR32(_dv7^_dv11,7u); \
  ADD_MC001(_dv0,_dv5,_dv0); _dv15=ROTR32(_dv15^_dv0,16u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,12u); \
  ADD_M4001(_dv0,_dv5,_dv0); _dv15=ROTR32(_dv15^_dv0,8u); _dv10=_dv10+_dv15; _dv5=ROTR32(_dv5^_dv10,7u); \
  _dv1=_dv1+_dv6+_dm11; _dv12=ROTR32(_dv12^_dv1,16u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,12u); \
  ADD_MC000(_dv1,_dv6,_dv1); _dv12=ROTR32(_dv12^_dv1,8u); _dv11=_dv11+_dv12; _dv6=ROTR32(_dv6^_dv11,7u); \
  ADD_M4001(_dv2,_dv7,_dv2); _dv13=ROTR32(_dv13^_dv2,16u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,12u); \
  _dv2=_dv2+_dv7+_dm8; _dv13=ROTR32(_dv13^_dv2,8u); _dv8=_dv8+_dv13; _dv7=ROTR32(_dv7^_dv8,7u); \
  ADD_M4001(_dv3,_dv4,_dv3); _dv14=ROTR32(_dv14^_dv3,16u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,12u); \
  ADD_MC000(_dv3,_dv4,_dv3); _dv14=ROTR32(_dv14^_dv3,8u); _dv9=_dv9+_dv14; _dv4=ROTR32(_dv4^_dv9,7u); \
  (out_)[0]=_dv0^_dv8; (out_)[1]=_dv1^_dv9; (out_)[2]=_dv2^_dv10; (out_)[3]=_dv3^_dv11; \
  (out_)[4]=_dv4^_dv12; (out_)[5]=_dv5^_dv13; (out_)[6]=_dv6^_dv14; (out_)[7]=_dv7^_dv15; \
} while (0)

#define IS_DP_W64(y_) (((((uint32_t)(y_)[0]|(uint32_t)((y_)[0]>>32)|(uint32_t)(y_)[1]|((uint32_t)((y_)[1]>>32)&0xFFFFu))==0u) & ((((uint32_t)((y_)[1]>>32)>>16)&0xFFu)<DP_T)))
#define TAG47_W64(y_) ((((y_)[2] >> 32) & 0x7Fu) << 40 | (((y_)[2] & 0xFFFFFFFFULL) << 8) | (((y_)[1] >> 56) & 0xFFULL))
#define TAG47_W32(o_) ((((uint64_t)((o_)[5] & 0x7Fu)) << 40) | (((uint64_t)(o_)[4]) << 8) | ((uint64_t)((o_)[3] >> 24)))
#define START_STATE_W64(s0_, tid_, x_) do { \
  (x_)[0]=(s0_)[0]^((uint64_t)(uint32_t)(tid_)); (x_)[1]=(s0_)[1]; (x_)[2]=(s0_)[2]; (x_)[3]=(s0_)[3]; \
} while (0)
#define U128_INC(lo_, hi_) do { uint64_t _nlo = (lo_) + 1ULL; (hi_) = (hi_) + (uint64_t)(_nlo == 0ULL); (lo_) = _nlo; } while (0)
#define U128_DEC(lo_, hi_) do { uint64_t _bw = (uint64_t)((lo_) == 0ULL); (lo_) = (lo_) - 1ULL; (hi_) = (hi_) - _bw; } while (0)
#define U128_GE(alo_, ahi_, blo_, bhi_) (((ahi_) > (bhi_)) | (((ahi_) == (bhi_)) & ((alo_) >= (blo_))))
#define U128_SUB(alo_, ahi_, blo_, bhi_, rlo_, rhi_) do { uint64_t _bw = (uint64_t)((alo_) < (blo_)); (rlo_) = (alo_) - (blo_); (rhi_) = (ahi_) - (bhi_) - _bw; } while (0)
#define EQ256_64(a_, b_) ((((a_)[0]^(b_)[0])|((a_)[1]^(b_)[1])|((a_)[2]^(b_)[2])|((a_)[3]^(b_)[3])) == 0ULL)

static void write_lane(uint64_t lane_bit, const uint64_t x[4]) {
  uint64_t nbit = ~lane_bit;
  for (uint32_t w = 0u; w < 4u; w++) {
    uint64_t val = x[w];
    uint32_t base = w << 6;
    for (uint32_t b = 0u; b < 64u; b++) {
      uint64_t set = (val & 1ULL) ? lane_bit : 0ULL;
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

static int run_epoch_u_drain(uint32_t cur[8], uint32_t *zero_cnt, uint32_t zero_cap, uint32_t *hit_step, uint32_t dp32[8]) {
  for (uint32_t bat = 0u; bat < 536870912u; bat++) {
    uint32_t d1[8]; F_W32_DRAIN(cur, d1);
    uint32_t _dz1 = d1[0] | d1[1] | d1[2] | (d1[3] & 0xFFFFu);
    uint32_t _dn1; BOOL_OR32(_dz1, _dn1);
    uint32_t _dh1 = (~_dn1) & 1u;
    uint32_t d2[8]; F_W32_DRAIN(d1, d2);
    uint32_t _dz2 = d2[0] | d2[1] | d2[2] | (d2[3] & 0xFFFFu);
    uint32_t _dn2; BOOL_OR32(_dz2, _dn2);
    uint32_t _dh2 = (~_dn2) & 1u;
    uint32_t _dhit = (_dh1 | _dh2) & 1u;
    if (_dhit != 0u) {
      *zero_cnt = *zero_cnt + 1u;
      if (*zero_cnt > zero_cap) return 2;
      if (_dh1 != 0u && (((d1[3] >> 16) & 0xFFu) < DP_T)) {
        *hit_step = (bat * DRAIN_U) + 1u;
        dp32[0]=d1[0]; dp32[1]=d1[1]; dp32[2]=d1[2]; dp32[3]=d1[3];
        dp32[4]=d1[4]; dp32[5]=d1[5]; dp32[6]=d1[6]; dp32[7]=d1[7];
        return 1;
      }
      if (_dh2 != 0u && (((d2[3] >> 16) & 0xFFu) < DP_T)) {
        *hit_step = (bat * DRAIN_U) + 2u;
        dp32[0]=d2[0]; dp32[1]=d2[1]; dp32[2]=d2[2]; dp32[3]=d2[3];
        dp32[4]=d2[4]; dp32[5]=d2[5]; dp32[6]=d2[6]; dp32[7]=d2[7];
        return 1;
      }
    }
    cur[0]=d2[0]; cur[1]=d2[1]; cur[2]=d2[2]; cur[3]=d2[3];
    cur[4]=d2[4]; cur[5]=d2[5]; cur[6]=d2[6]; cur[7]=d2[7];
  }
  return 0;
}

static int walk_record_ckpts(const uint64_t s0[4], uint32_t tid, uint32_t base_slot,
                             uint64_t *ret_ep_lo, uint64_t *ret_ep_hi, uint32_t *rzero_cnt,
                             uint64_t *len_lo, uint64_t *len_hi, uint64_t dp_out[4]) {
  uint64_t cur64[4];
  START_STATE_W64(s0, tid, cur64);
  g_ckpt[base_slot][0]=cur64[0]; g_ckpt[base_slot][1]=cur64[1]; g_ckpt[base_slot][2]=cur64[2]; g_ckpt[base_slot][3]=cur64[3];
  uint32_t cur[8] = {
    (uint32_t)cur64[0], (uint32_t)(cur64[0] >> 32), (uint32_t)cur64[1], (uint32_t)(cur64[1] >> 32),
    (uint32_t)cur64[2], (uint32_t)(cur64[2] >> 32), (uint32_t)cur64[3], (uint32_t)(cur64[3] >> 32)
  };
  uint32_t ck_idx = 1u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t dep_lo = 0ULL, dep_hi = 0ULL;
  while (!U128_GE(ep_lo, ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
    if ((*ret_ep_lo | *ret_ep_hi) == 0ULL) return 0;
    U128_DEC(*ret_ep_lo, *ret_ep_hi);
    uint32_t hit_st = 0u, dp32[8];
    int rc = run_epoch_u_drain(cur, rzero_cnt, RET_ZERO_CAP, &hit_st, dp32);
    if (rc == 2) return 0;
    if (rc == 1) {
      uint64_t base_lo = ep_lo << 30;
      uint64_t base_hi = (ep_hi << 30) | (ep_lo >> 34);
      uint64_t slo = base_lo + (uint64_t)hit_st;
      uint64_t shi = base_hi + (uint64_t)(slo < base_lo);
      *len_lo = slo; *len_hi = shi;
      dp_out[0]=PACK64(dp32[0],dp32[1]); dp_out[1]=PACK64(dp32[2],dp32[3]);
      dp_out[2]=PACK64(dp32[4],dp32[5]); dp_out[3]=PACK64(dp32[6],dp32[7]);
      return 1;
    }
    U128_INC(ep_lo, ep_hi);
    U128_INC(dep_lo, dep_hi);
    if (U128_GE(dep_lo, dep_hi, DELTA_EP_LO, DELTA_EP_HI)) {
      dep_lo = 0ULL; dep_hi = 0ULL;
      if (ck_idx < 256u) {
        uint32_t slot = base_slot + ck_idx;
        g_ckpt[slot][0]=PACK64(cur[0],cur[1]); g_ckpt[slot][1]=PACK64(cur[2],cur[3]);
        g_ckpt[slot][2]=PACK64(cur[4],cur[5]); g_ckpt[slot][3]=PACK64(cur[6],cur[7]);
        ck_idx++;
      }
    }
  }
  return 0;
}

static void advance_from_ckpt(uint32_t base_slot, uint64_t tlo, uint64_t thi, uint64_t out[4]) {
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
  uint64_t rlo, rhi;
  U128_SUB(tlo, thi, clo, chi, rlo, rhi);
  if (U128_GE(rlo, rhi, DELTA_LO, DELTA_HI)) { rlo = DELTA_LO; rhi = DELTA_HI; }
  uint64_t ilo = 0ULL, ihi = 0ULL;
  while (!U128_GE(ilo, ihi, rlo, rhi)) {
    g_w32_in[0]=out[0]; g_w32_in[1]=out[1]; g_w32_in[2]=out[2]; g_w32_in[3]=out[3];
    f_w32_step();
    out[0]=g_w32_out[0]; out[1]=g_w32_out[1]; out[2]=g_w32_out[2]; out[3]=g_w32_out[3];
    U128_INC(ilo, ihi);
  }
}

static int retrace_pair(const uint64_t s0[4], uint32_t tid_a, uint32_t tid_b) {
  uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
  uint64_t dpa[4], dpb[4];
  uint64_t ret_ep_lo = RET_EP_LO, ret_ep_hi = RET_EP_HI;
  uint32_t rzero_cnt = 0u;
  if (!walk_record_ckpts(s0, tid_a, 0u,   &ret_ep_lo, &ret_ep_hi, &rzero_cnt, &la_lo, &la_hi, dpa)) return 0;
  if (!walk_record_ckpts(s0, tid_b, 256u, &ret_ep_lo, &ret_ep_hi, &rzero_cnt, &lb_lo, &lb_hi, dpb)) return 0;
  if (!EQ256_64(dpa, dpb)) return 0;
  uint32_t base_a = 0u, base_b = 256u;
  if (!U128_GE(la_lo, la_hi, lb_lo, lb_hi)) {
    uint64_t t1=la_lo, t2=la_hi; la_lo=lb_lo; la_hi=lb_hi; lb_lo=t1; lb_hi=t2;
    base_a = 256u; base_b = 0u;
  }
  uint64_t dlo, dhi;
  U128_SUB(la_lo, la_hi, lb_lo, lb_hi, dlo, dhi);
  uint32_t lo_c = 0u, hi_c = 255u;
  uint64_t hi_lo = lb_lo, hi_hi = lb_hi;
  uint64_t xa[4], xb[4], na[4], nb[4];
  advance_from_ckpt(base_a, dlo, dhi, xa);
  xb[0]=g_ckpt[base_b][0]; xb[1]=g_ckpt[base_b][1]; xb[2]=g_ckpt[base_b][2]; xb[3]=g_ckpt[base_b][3];
  if (EQ256_64(xa, xb)) return 0;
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
    if (EQ256_64(na, nb)) { hi_c = mid; } else { lo_c = mid; }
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
  uint64_t lim_lo = DELTA_LO << 1, lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63);
  uint64_t ilo = 0ULL, ihi = 0ULL;
  while (!U128_GE(ilo, ihi, lim_lo, lim_hi)) {
    g_w32_in[0]=xa[0]; g_w32_in[1]=xa[1]; g_w32_in[2]=xa[2]; g_w32_in[3]=xa[3];
    f_w32_step();
    na[0]=g_w32_out[0]; na[1]=g_w32_out[1]; na[2]=g_w32_out[2]; na[3]=g_w32_out[3];
    g_w32_in[0]=xb[0]; g_w32_in[1]=xb[1]; g_w32_in[2]=xb[2]; g_w32_in[3]=xb[3];
    f_w32_step();
    nb[0]=g_w32_out[0]; nb[1]=g_w32_out[1]; nb[2]=g_w32_out[2]; nb[3]=g_w32_out[3];
    if (EQ256_64(na, nb)) {
      if (EQ256_64(xa, xb)) return 0;
      g_col_xa[0]=xa[0]; g_col_xa[1]=xa[1]; g_col_xa[2]=xa[2]; g_col_xa[3]=xa[3];
      g_col_xb[0]=xb[0]; g_col_xb[1]=xb[1]; g_col_xb[2]=xb[2]; g_col_xb[3]=xb[3];
      return 1;
    }
    xa[0]=na[0]; xa[1]=na[1]; xa[2]=na[2]; xa[3]=na[3];
    xb[0]=nb[0]; xb[1]=nb[1]; xb[2]=nb[2]; xb[3]=nb[3];
    U128_INC(ilo, ihi);
  }
  return 0;
}

static int verify_2blk_collision(void) {
  if (EQ256_64(g_col_xa, g_col_xb)) return 0;
  uint64_t b0[8] = { PACK64(B0_CTR_LO, B0_CTR_HI), 0ULL, 0ULL, 0ULL, 0ULL, 0ULL, 0ULL, 0ULL };
  uint64_t cv1[4], ha[4], hb[4];
  b3_compress_w32(K_IV64, b0, 1u, cv1);
  uint64_t ma[8] = { K_MF64[0],K_MF64[1],K_MF64[2],K_MF64[3], g_col_xa[0],g_col_xa[1],g_col_xa[2],g_col_xa[3] };
  uint64_t mb[8] = { K_MF64[0],K_MF64[1],K_MF64[2],K_MF64[3], g_col_xb[0],g_col_xb[1],g_col_xb[2],g_col_xb[3] };
  b3_compress_w32(cv1, ma, 10u, ha);
  b3_compress_w32(cv1, mb, 10u, hb);
  return EQ256_64(ha, hb);
}

static int finish_dp_restart(const uint64_t s0[4], uint32_t lane, uint64_t lbit, uint64_t tag,
                             uint32_t rem_steps, uint32_t *dp_cnt, uint32_t *next_tid, uint64_t *restarted) {
  if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
  g_dp[(*dp_cnt)++] = (tag << 17) | (g_lane_tid[lane] & 0x1FFFFULL);
  *restarted |= lbit;
  g_lane_tid[lane] = (uint64_t)(*next_tid);
  g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
  uint64_t xnew[4];
  START_STATE_W64(s0, *next_tid, xnew);
  (*next_tid)++;
  for (uint32_t cs = 0u; cs < rem_steps; cs++) {
    g_w32_in[0]=xnew[0]; g_w32_in[1]=xnew[1]; g_w32_in[2]=xnew[2]; g_w32_in[3]=xnew[3];
    f_w32_step();
    xnew[0]=g_w32_out[0]; xnew[1]=g_w32_out[1]; xnew[2]=g_w32_out[2]; xnew[3]=g_w32_out[3];
    if (IS_DP_W64(xnew)) {
      if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
      g_dp[(*dp_cnt)++] = (TAG47_W64(xnew) << 17) | (g_lane_tid[lane] & 0x1FFFFULL);
      g_lane_tid[lane] = (uint64_t)(*next_tid);
      g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
      START_STATE_W64(s0, *next_tid, xnew);
      (*next_tid)++;
    }
  }
  write_lane(lbit, xnew);
  return 1;
}

static void drain_lanes_rr(uint32_t *dp_cnt) {
  uint64_t lbit = 1ULL;
  for (uint32_t lane = 0u; lane < 64u; lane++) {
    for (uint32_t w = 0u; w < 4u; w++) {
      uint64_t val = 0ULL, m = 1ULL;
      uint32_t base = w << 6;
      for (uint32_t b = 0u; b < 64u; b++) {
        if ((g_s[base + b] & lbit) != 0ULL) val |= m;
        m <<= 1;
      }
      g_ckpt[lane][w] = val;
    }
    lbit <<= 1;
  }
  uint64_t active_mask = ~0ULL;
  uint64_t drain_ep_lo = DRAIN_EP_LO, drain_ep_hi = DRAIN_EP_HI;
  uint32_t zero_cnt = 0u;
  while (active_mask != 0ULL && (drain_ep_lo | drain_ep_hi) != 0ULL) {
    uint64_t bit_scan = 1ULL;
    for (uint32_t lane = 0u; lane < 64u; lane++) {
      uint64_t bit_l = bit_scan;
      bit_scan <<= 1;
      if ((active_mask & bit_l) == 0ULL) continue;
      if ((drain_ep_lo | drain_ep_hi) == 0ULL) return;
      U128_DEC(drain_ep_lo, drain_ep_hi);
      uint32_t cur[8] = {
        (uint32_t)g_ckpt[lane][0], (uint32_t)(g_ckpt[lane][0] >> 32),
        (uint32_t)g_ckpt[lane][1], (uint32_t)(g_ckpt[lane][1] >> 32),
        (uint32_t)g_ckpt[lane][2], (uint32_t)(g_ckpt[lane][2] >> 32),
        (uint32_t)g_ckpt[lane][3], (uint32_t)(g_ckpt[lane][3] >> 32)
      };
      uint32_t hit_st = 0u, dp32[8];
      int rc = run_epoch_u_drain(cur, &zero_cnt, DRAIN_ZERO_CAP, &hit_st, dp32);
      if (rc == 2) return;
      if (rc == 1) {
        if (*dp_cnt >= R_MAX) return;
        g_dp[(*dp_cnt)++] = (TAG47_W32(dp32) << 17) | (g_lane_tid[lane] & 0x1FFFFULL);
        active_mask &= ~bit_l;
        continue;
      }
      g_ckpt[lane][0]=PACK64(cur[0],cur[1]); g_ckpt[lane][1]=PACK64(cur[2],cur[3]);
      g_ckpt[lane][2]=PACK64(cur[4],cur[5]); g_ckpt[lane][3]=PACK64(cur[6],cur[7]);
      uint64_t le_lo = g_lane_ep_lo[lane], le_hi = g_lane_ep_hi[lane];
      U128_INC(le_lo, le_hi);
      g_lane_ep_lo[lane] = le_lo; g_lane_ep_hi[lane] = le_hi;
      if (U128_GE(le_lo, le_hi, LCAP_EP_LO, LCAP_EP_HI)) active_mask &= ~bit_l;
    }
  }
}

int b3_r4_find_collision(void) {
  uint64_t s0[4];
  independent_uniform_random256(s0);
  for (uint32_t i = 0u; i < 256u; i++) g_s[i] = 0ULL;
  uint32_t next_tid = 0u;
  uint64_t lane_bit = 1ULL;
  for (uint32_t lane = 0u; lane < 64u; lane++) {
    uint64_t x0[4];
    g_lane_tid[lane] = (uint64_t)next_tid;
    g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
    START_STATE_W64(s0, next_tid, x0);
    write_lane(lane_bit, x0);
    next_tid++;
    lane_bit <<= 1;
  }
  uint32_t dp_cnt = 0u;
  uint64_t oh = 1ULL;
  uint32_t sub_ep = 0u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t s2a_lo = 0ULL, s2a_hi = 0ULL;
  uint64_t s2b_lo = 0ULL, s2b_hi = 0ULL;
  uint64_t s2c_lo = 0ULL, s2c_hi = 0ULL;
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  for (;;) {
    b3_step_k64();
    SAVE_SNAP((g_snap + 0u));
    uint64_t h1 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    SAVE_SNAP((g_snap + 154u));
    uint64_t h2 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    SAVE_SNAP((g_snap + 308u));
    uint64_t h3 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    SAVE_SNAP((g_snap + 462u));
    uint64_t h4 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    SAVE_SNAP((g_snap + 616u));
    uint64_t h5 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    SAVE_SNAP((g_snap + 770u));
    uint64_t h6 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    SAVE_SNAP((g_snap + 924u));
    uint64_t h7 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    b3_step_k64();
    uint64_t h8 = ~(g_s[0]|g_s[1]|g_s[2]|g_s[3]|g_s[4]|g_s[5]|g_s[6]|g_s[7]|g_s[8]|g_s[9]|g_s[10]|g_s[11]|g_s[12]);
    uint64_t h_any = h1|h2|h3|h4|h5|h6|h7|h8;
    uint32_t _nz;
    BOOL_OR64(h_any, _nz);
    uint32_t ep_flag = (uint32_t)(oh >> 63);
    oh <<= 1;
    uint32_t slow = (_nz | ep_flag) & 1u;
    if (slow != 0u) {
      if (_nz != 0u) {
        U128_INC(s2a_lo, s2a_hi);
        if (U128_GE(s2a_lo, s2a_hi, S2A_CAP_LO, S2A_CAP_HI)) goto walk_done;
        h1 &= ~((g_snap + 0u)[0]|(g_snap + 0u)[1]|(g_snap + 0u)[2]|(g_snap + 0u)[3]);
        h2 &= ~((g_snap + 154u)[0]|(g_snap + 154u)[1]|(g_snap + 154u)[2]|(g_snap + 154u)[3]);
        h3 &= ~((g_snap + 308u)[0]|(g_snap + 308u)[1]|(g_snap + 308u)[2]|(g_snap + 308u)[3]);
        h4 &= ~((g_snap + 462u)[0]|(g_snap + 462u)[1]|(g_snap + 462u)[2]|(g_snap + 462u)[3]);
        h5 &= ~((g_snap + 616u)[0]|(g_snap + 616u)[1]|(g_snap + 616u)[2]|(g_snap + 616u)[3]);
        h6 &= ~((g_snap + 770u)[0]|(g_snap + 770u)[1]|(g_snap + 770u)[2]|(g_snap + 770u)[3]);
        h7 &= ~((g_snap + 924u)[0]|(g_snap + 924u)[1]|(g_snap + 924u)[2]|(g_snap + 924u)[3]);
        h8 &= ~(g_s[13]|g_s[14]|g_s[15]|g_s[16]);
        uint64_t h2_any = h1|h2|h3|h4|h5|h6|h7|h8;
        uint32_t _nz2;
        BOOL_OR64(h2_any, _nz2);
        if (_nz2 != 0u) {
          U128_INC(s2b_lo, s2b_hi);
          if (U128_GE(s2b_lo, s2b_hi, S2B_CAP_LO, S2B_CAP_HI)) goto walk_done;
          h1 &= ~((g_snap + 0u)[4]|(g_snap + 0u)[5]|(g_snap + 0u)[6]|(g_snap + 0u)[7]);
          h2 &= ~((g_snap + 154u)[4]|(g_snap + 154u)[5]|(g_snap + 154u)[6]|(g_snap + 154u)[7]);
          h3 &= ~((g_snap + 308u)[4]|(g_snap + 308u)[5]|(g_snap + 308u)[6]|(g_snap + 308u)[7]);
          h4 &= ~((g_snap + 462u)[4]|(g_snap + 462u)[5]|(g_snap + 462u)[6]|(g_snap + 462u)[7]);
          h5 &= ~((g_snap + 616u)[4]|(g_snap + 616u)[5]|(g_snap + 616u)[6]|(g_snap + 616u)[7]);
          h6 &= ~((g_snap + 770u)[4]|(g_snap + 770u)[5]|(g_snap + 770u)[6]|(g_snap + 770u)[7]);
          h7 &= ~((g_snap + 924u)[4]|(g_snap + 924u)[5]|(g_snap + 924u)[6]|(g_snap + 924u)[7]);
          h8 &= ~(g_s[17]|g_s[18]|g_s[19]|g_s[20]);
          uint64_t h3_any = h1|h2|h3|h4|h5|h6|h7|h8;
          uint32_t _nz3;
          BOOL_OR64(h3_any, _nz3);
          if (_nz3 != 0u) {
            U128_INC(s2c_lo, s2c_hi);
            if (U128_GE(s2c_lo, s2c_hi, S2C_CAP_LO, S2C_CAP_HI)) goto walk_done;
            h1 &= ~((g_snap + 0u)[8]|(g_snap + 0u)[9]|(g_snap + 0u)[10]|(g_snap + 0u)[11]|(g_snap + 0u)[12]|(g_snap + 0u)[13]|(g_snap + 0u)[14]|(g_snap + 0u)[15]|(g_snap + 0u)[16]|(g_snap + 0u)[17]|(g_snap + 0u)[18]|(g_snap + 0u)[19]|(g_snap + 0u)[20]|(g_snap + 0u)[21]|(g_snap + 0u)[22]|(g_snap + 0u)[23]|(g_snap + 0u)[24]|(g_snap + 0u)[25]|(g_snap + 0u)[26]);
            h2 &= ~((g_snap + 154u)[8]|(g_snap + 154u)[9]|(g_snap + 154u)[10]|(g_snap + 154u)[11]|(g_snap + 154u)[12]|(g_snap + 154u)[13]|(g_snap + 154u)[14]|(g_snap + 154u)[15]|(g_snap + 154u)[16]|(g_snap + 154u)[17]|(g_snap + 154u)[18]|(g_snap + 154u)[19]|(g_snap + 154u)[20]|(g_snap + 154u)[21]|(g_snap + 154u)[22]|(g_snap + 154u)[23]|(g_snap + 154u)[24]|(g_snap + 154u)[25]|(g_snap + 154u)[26]);
            h3 &= ~((g_snap + 308u)[8]|(g_snap + 308u)[9]|(g_snap + 308u)[10]|(g_snap + 308u)[11]|(g_snap + 308u)[12]|(g_snap + 308u)[13]|(g_snap + 308u)[14]|(g_snap + 308u)[15]|(g_snap + 308u)[16]|(g_snap + 308u)[17]|(g_snap + 308u)[18]|(g_snap + 308u)[19]|(g_snap + 308u)[20]|(g_snap + 308u)[21]|(g_snap + 308u)[22]|(g_snap + 308u)[23]|(g_snap + 308u)[24]|(g_snap + 308u)[25]|(g_snap + 308u)[26]);
            h4 &= ~((g_snap + 462u)[8]|(g_snap + 462u)[9]|(g_snap + 462u)[10]|(g_snap + 462u)[11]|(g_snap + 462u)[12]|(g_snap + 462u)[13]|(g_snap + 462u)[14]|(g_snap + 462u)[15]|(g_snap + 462u)[16]|(g_snap + 462u)[17]|(g_snap + 462u)[18]|(g_snap + 462u)[19]|(g_snap + 462u)[20]|(g_snap + 462u)[21]|(g_snap + 462u)[22]|(g_snap + 462u)[23]|(g_snap + 462u)[24]|(g_snap + 462u)[25]|(g_snap + 462u)[26]);
            h5 &= ~((g_snap + 616u)[8]|(g_snap + 616u)[9]|(g_snap + 616u)[10]|(g_snap + 616u)[11]|(g_snap + 616u)[12]|(g_snap + 616u)[13]|(g_snap + 616u)[14]|(g_snap + 616u)[15]|(g_snap + 616u)[16]|(g_snap + 616u)[17]|(g_snap + 616u)[18]|(g_snap + 616u)[19]|(g_snap + 616u)[20]|(g_snap + 616u)[21]|(g_snap + 616u)[22]|(g_snap + 616u)[23]|(g_snap + 616u)[24]|(g_snap + 616u)[25]|(g_snap + 616u)[26]);
            h6 &= ~((g_snap + 770u)[8]|(g_snap + 770u)[9]|(g_snap + 770u)[10]|(g_snap + 770u)[11]|(g_snap + 770u)[12]|(g_snap + 770u)[13]|(g_snap + 770u)[14]|(g_snap + 770u)[15]|(g_snap + 770u)[16]|(g_snap + 770u)[17]|(g_snap + 770u)[18]|(g_snap + 770u)[19]|(g_snap + 770u)[20]|(g_snap + 770u)[21]|(g_snap + 770u)[22]|(g_snap + 770u)[23]|(g_snap + 770u)[24]|(g_snap + 770u)[25]|(g_snap + 770u)[26]);
            h7 &= ~((g_snap + 924u)[8]|(g_snap + 924u)[9]|(g_snap + 924u)[10]|(g_snap + 924u)[11]|(g_snap + 924u)[12]|(g_snap + 924u)[13]|(g_snap + 924u)[14]|(g_snap + 924u)[15]|(g_snap + 924u)[16]|(g_snap + 924u)[17]|(g_snap + 924u)[18]|(g_snap + 924u)[19]|(g_snap + 924u)[20]|(g_snap + 924u)[21]|(g_snap + 924u)[22]|(g_snap + 924u)[23]|(g_snap + 924u)[24]|(g_snap + 924u)[25]|(g_snap + 924u)[26]);
            h8 &= ~(g_s[21]|g_s[22]|g_s[23]|g_s[24]|g_s[25]|g_s[26]|g_s[27]|g_s[28]|g_s[29]|g_s[30]|g_s[31]|g_s[32]|g_s[33]|g_s[34]|g_s[35]|g_s[36]|g_s[37]|g_s[38]|g_s[39]);
            uint64_t h4_any = h1|h2|h3|h4|h5|h6|h7|h8;
            uint32_t _nz4;
            BOOL_OR64(h4_any, _nz4);
            if (_nz4 != 0u) {
              for (uint32_t j = 0u; j < SNAP_LEN; j++) g_snap[1078u + j] = g_s[13u + j];
              uint64_t h_arr[BATCH_U] = { h1, h2, h3, h4, h5, h6, h7, h8 };
              uint64_t restarted = 0ULL;
              uint32_t sbase = 0u;
              for (uint32_t u = 0u; u < BATCH_U; u++, sbase += SNAP_LEN) {
                uint64_t hu = (u == 0u) ? h_arr[0] : (h_arr[u] & (~restarted));
                if (hu != 0ULL) {
                  U128_INC(s2_lo, s2_hi);
                  if (U128_GE(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
                  uint64_t acc2 = g_snap[sbase + 27u];
                  for (uint32_t zb = 28u; zb < 99u; zb++) acc2 |= g_snap[sbase + zb];
                  uint64_t lt = ~g_snap[sbase + 99u];
                  lt = (~g_snap[sbase + 100u]) & lt;
                  lt = (~g_snap[sbase + 101u]) | lt;
                  lt = (~g_snap[sbase + 102u]) & lt;
                  lt = (~g_snap[sbase + 103u]) & lt;
                  lt = (~g_snap[sbase + 104u]) | lt;
                  lt = (~g_snap[sbase + 105u]) | lt;
                  lt = (~g_snap[sbase + 106u]) | lt;
                  uint64_t dp_mask = (~acc2) & lt & hu;
                  if (dp_mask != 0ULL) {
                    uint64_t lbit = 1ULL;
                    for (uint32_t lane = 0u; lane < 64u; lane++) {
                      if ((dp_mask & lbit) != 0ULL) {
                        uint64_t tag = 0ULL;
                        for (uint32_t tb = 153u; tb >= 107u; tb--) {
                          tag = (tag << 1) | (uint64_t)((g_snap[sbase + tb] & lbit) != 0ULL);
                        }
                        if (!finish_dp_restart(s0, lane, lbit, tag, BATCH_U - 1u - u, &dp_cnt, &next_tid, &restarted)) goto walk_done;
                      }
                      lbit <<= 1;
                    }
                  }
                }
              }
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
          uint64_t lbit = 1ULL;
          for (uint32_t lane = 0u; lane < 64u; lane++) {
            uint64_t le_lo = g_lane_ep_lo[lane];
            uint64_t le_hi = g_lane_ep_hi[lane];
            U128_INC(le_lo, le_hi);
            g_lane_ep_lo[lane] = le_lo;
            g_lane_ep_hi[lane] = le_hi;
            if (U128_GE(le_lo, le_hi, LCAP_EP_LO, LCAP_EP_HI)) {
              if (next_tid >= MAX_TIDS) goto walk_done;
              g_lane_tid[lane] = (uint64_t)next_tid;
              g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
              uint64_t xnew[4];
              START_STATE_W64(s0, next_tid, xnew);
              write_lane(lbit, xnew);
              next_tid++;
            }
            lbit <<= 1;
          }
        }
      }
    }
  }
  drain_lanes_rr(&dp_cnt);
walk_done:
  heapsort_u64(g_dp, dp_cnt);
  for (uint32_t i = 0u; i + 1u < dp_cnt; i++) {
    uint64_t r0 = g_dp[i], r1 = g_dp[i + 1u];
    if ((r0 >> 17) == (r1 >> 17)) {
      uint32_t ta = (uint32_t)(r0 & 0x1FFFFULL);
      uint32_t tb = (uint32_t)(r1 & 0x1FFFFULL);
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
/* Deterministic freestanding ISO C99 Appendix B preprocessor for BLAKE3 r=4 (v25, pure M64 uint64_t).
 * Exhaustively scans ctr64 = 0 .. 68719476735 (PRE_N = 68719476736) over 4^8 M-prefixes
 * with B0 = [ctr_lo, ctr_hi, 0..0] to produce exact (B0_CTR_LO, B0_CTR_HI, M_FIXED[0..7], CV1[0..7]).
 * Pure uint64_t objects in M64[64600..65535] (ab=16), ALL compute billed at width=64, zero libc, zero FP. */
#include <stdint.h>

#define PRE_ROUNDS 4u
#define PRE_N      68719476736ULL
#define PRE_NM     4u
#define M32        0xFFFFFFFFULL
static const uint64_t P_IV[8] = {
  0x6A09E667ULL, 0xBB67AE85ULL, 0x3C6EF372ULL, 0xA54FF53AULL,
  0x510E527FULL, 0x9B05688CULL, 0x1F83D9ABULL, 0x5BE0CD19ULL
};
static const uint64_t P_M[4] = { 0x40000000ULL, 0x40000001ULL, 0xC0000000ULL, 0xC0000001ULL };
static const uint64_t P_CTR0_POS[4] = { 0ULL, 5ULL, 11ULL, 9ULL };
static const uint64_t P_CTR1_POS[4] = { 1ULL, 8ULL, 15ULL, 14ULL };

#define P_ROTR32(x, n) ((((x) & M32) >> (n)) | (((x) << (32u - (n))) & M32))
#define P_G(v, a, b, c, d, mx, my) do { \
  (v)[a]=((v)[a]+(v)[b]+(mx))&M32; (v)[d]=P_ROTR32((v)[d]^(v)[a],16u); (v)[c]=((v)[c]+(v)[d])&M32; (v)[b]=P_ROTR32((v)[b]^(v)[c],12u); \
  (v)[a]=((v)[a]+(v)[b]+(my))&M32; (v)[d]=P_ROTR32((v)[d]^(v)[a], 8u); (v)[c]=((v)[c]+(v)[d])&M32; (v)[b]=P_ROTR32((v)[b]^(v)[c], 7u); \
} while (0)
#define P_CCOST(C_, out_) do { \
  uint64_t _cv = (C_) & M32; \
  if (_cv == 0ULL || _cv == 0x80000000ULL) { (out_) = 0ULL; } \
  else { uint64_t _tz = 0ULL; while ((_cv & 1ULL) == 0ULL) { _cv >>= 1; _tz++; } (out_) = 61ULL - (_tz << 1); } \
} while (0)
uint64_t g_pre_out_ctr_lo, g_pre_out_ctr_hi, g_pre_out_cost, g_pre_out_m[8], g_pre_out_cv1[8];
void preproc_mine_b0(void) {
  uint64_t best = 9999ULL;
  for (uint64_t ctr64 = 0ULL; ctr64 < PRE_N; ctr64++) {
    uint64_t ctr_lo = ctr64 & M32;
    uint64_t ctr_hi = ctr64 >> 32;
    uint64_t v[16] = { P_IV[0],P_IV[1],P_IV[2],P_IV[3],P_IV[4],P_IV[5],P_IV[6],P_IV[7],
                       P_IV[0],P_IV[1],P_IV[2],P_IV[3],0ULL,0ULL,64ULL,1ULL };
    for (uint32_t rd = 0u; rd < PRE_ROUNDS; rd++) {
      uint64_t m[16] = {0ULL}; m[P_CTR0_POS[rd]] = ctr_lo; m[P_CTR1_POS[rd]] = ctr_hi;
      P_G(v,0,4, 8,12,m[0],m[1]); P_G(v,1,5, 9,13,m[2],m[3]);
      P_G(v,2,6,10,14,m[4],m[5]); P_G(v,3,7,11,15,m[6],m[7]);
      P_G(v,0,5,10,15,m[8],m[9]); P_G(v,1,6,11,12,m[10],m[11]);
      P_G(v,2,7, 8,13,m[12],m[13]); P_G(v,3,4, 9,14,m[14],m[15]);
    }
    uint64_t cv[8] = { v[0]^v[8], v[1]^v[9], v[2]^v[10], v[3]^v[11], v[4]^v[12], v[5]^v[13], v[6]^v[14], v[7]^v[15] };
    uint64_t opts_a[4][16];
    uint64_t opts_b[4][16];
    uint64_t opts_cc[4][16];
    uint64_t opts_i0[4][16];
    uint64_t opts_i1[4][16];
    uint64_t min_c[4] = {9999ULL, 9999ULL, 9999ULL, 9999ULL};
    for (uint32_t col = 0u; col < 4u; col++) {
      uint64_t va0 = cv[col], vb0 = cv[col + 4u], vc0 = P_IV[col];
      uint64_t vd0 = (col == 2u) ? 64ULL : ((col == 3u) ? 10ULL : 0ULL);
      uint32_t idx = 0u;
      for (uint32_t i0 = 0u; i0 < PRE_NM; i0++) {
        uint64_t a1 = (va0 + vb0 + P_M[i0]) & M32; uint64_t d1 = P_ROTR32(vd0 ^ a1, 16u);
        uint64_t c1 = (vc0 + d1) & M32; uint64_t b1 = P_ROTR32(vb0 ^ c1, 12u);
        uint64_t p0 = 0ULL;
        for (uint32_t i1 = 0u; i1 < PRE_NM; i1++) {
          uint64_t a2 = (a1 + b1 + P_M[i1]) & M32; uint64_t d2 = P_ROTR32(d1 ^ a2, 8u);
          uint64_t c2 = (c1 + d2) & M32; uint64_t b2 = P_ROTR32(b1 ^ c2, 7u);
          uint64_t cc0; P_CCOST(c2, cc0);
          uint64_t cc = cc0 + p0;
          if (cc < min_c[col]) min_c[col] = cc;
          opts_a[col][idx] = a2; opts_b[col][idx] = b2; opts_cc[col][idx] = cc;
          opts_i0[col][idx] = (uint64_t)i0; opts_i1[col][idx] = (uint64_t)i1; idx++;
        }
      }
    }
    if (min_c[0] + min_c[1] + min_c[2] + min_c[3] >= best) continue;
    for (uint32_t k0 = 0u; k0 < 16u; k0++) {
      uint64_t c0 = opts_cc[0][k0]; if (c0 + min_c[1] + min_c[2] + min_c[3] >= best) continue;
      for (uint32_t k1 = 0u; k1 < 16u; k1++) {
        uint64_t cc1; P_CCOST(opts_a[0][k0] + opts_b[1][k1], cc1);
        uint64_t w1 = c0 + cc1 + opts_cc[1][k1];
        if (w1 + min_c[2] + min_c[3] >= best) continue;
        for (uint32_t k2 = 0u; k2 < 16u; k2++) {
          uint64_t cc2; P_CCOST(opts_a[1][k1] + opts_b[2][k2], cc2);
          uint64_t w2 = w1 + cc2 + opts_cc[2][k2];
          if (w2 + min_c[3] >= best) continue;
          for (uint32_t k3 = 0u; k3 < 16u; k3++) {
            uint64_t cc3, cc4;
            P_CCOST(opts_a[2][k2] + opts_b[3][k3], cc3);
            P_CCOST(opts_a[3][k3] + opts_b[0][k0], cc4);
            uint64_t tot = w2 + cc3 + opts_cc[3][k3] + cc4;
            if (tot < best) {
              best = tot; g_pre_out_ctr_lo = ctr_lo; g_pre_out_ctr_hi = ctr_hi; g_pre_out_cost = best;
              g_pre_out_m[0]=P_M[opts_i0[0][k0]]; g_pre_out_m[1]=P_M[opts_i1[0][k0]];
              g_pre_out_m[2]=P_M[opts_i0[1][k1]]; g_pre_out_m[3]=P_M[opts_i1[1][k1]];
              g_pre_out_m[4]=P_M[opts_i0[2][k2]]; g_pre_out_m[5]=P_M[opts_i1[2][k2]];
              g_pre_out_m[6]=P_M[opts_i0[3][k3]]; g_pre_out_m[7]=P_M[opts_i1[3][k3]];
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
