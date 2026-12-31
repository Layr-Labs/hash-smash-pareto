# 4-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: 2-Block Constant-Collapse (`23,330`-Gate Zero-Copy `OptDAG`) + `K = 32` `U = 2` + `BOOL_OR32` + Pure `M64[0..65535]` (`ab = 16`, Region + Code + Stack `<= 1 MiB`) (`127.759328431598`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `blake3-r4-prefix-v1` (unkeyed BLAKE3 prefix `4` rounds, standard IV, full chunk tree and flags, complete 256-bit root digest via `verifier/blake3.py:blake3`, `ordinary-collision` on finite byte strings of bit length `< 2^64`).
- **Cost Model & Scoring Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical denominator `D_4 = 27,492` gates/hash, 1 MiB floor `2^20 = 1,048,576` B).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.759328431598`** (`TOT = 7917652173079581526397870805232600857305984` total worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = blake3-r4-nominal-v2` (schema-required organizer reference identifier; evaluates standalone resource bounds of the submitted construction).
- **2-Block Ordinary Collision Message Domain:** Every walk state `x in {0,1}^256` maps strictly injectively to a 128-byte (2-block, single-chunk) message `M(x) = B_0 || B_1(x)`:
  - Block 0 (`64` B, `CHUNK_START = 1`): `B_0 = [0x37DBB227, 0x00000000, 0, ..., 0]` (`16` little-endian 32-bit words, `ctr64 = 937144871`), producing constant chaining value `CV_1 = _compress(IV, B_0, 0, 64, 1, 4)[:8] = [0x5628D350, 0xB226948E, 0x26968A74, 0x8619F73C, 0xE354B4D2, 0x67679DCD, 0x53E0B8A3, 0x2E14B722]`.
  - Block 1 (`64` B, `CHUNK_END | ROOT = 10`): `B_1(x) = M_FIXED[0..7] || x[0..7]` with `M_FIXED = [0x40000001, 0x40000001, 0xC0000000, 0x40000000, 0xC0000001, 0x40000001, 0xC0000000, 0xC0000001]`.
  - Because `x` occupies bytes `96..127` verbatim, `M(x) = M(x') <=> x = x'` unconditionally, and complete BLAKE3-4 digest equals `blake3(M(x), rounds=4) = _compress(CV_1, B_1(x), 0, 64, 10, 4)[:8]`.
- **Certified Collision Success Probability:** Proved adaptive-safe ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39000499 > 0.39` (`+0.000004` explicit probability slack above `0.39`), transferred to fixed `f` under sole declared exploratory heuristic `H1-random-function-model`; total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path.
- **Non-Circular Preprocessing & Domain Advice:** `nonuniform_advice_log2_bytes = 4` (`8` B `ctr64` + `2..3` B packed `M_FIXED` `<= 16` B; derived constants `CV_1`, `K_V064`, and `R0` diagonal adders are algebraic consequences exhibited in `Appendix A`), `preprocessing_log2 = 66.907217163728` (exact deterministic Appendix B preprocessor `preproc_b0_r4.c` fully charged in `gate-ledger.json` as Phase 0).

## 2. 2-Block Constant-Collapse & Zero-Copy `OptDAG` Step Circuit

1. **Round-0 Column Elimination (`0` gates):** All four column quarter-rounds `R0.G0..G3` evaluate offline to exact constant words `v0[0..15]`.
2. **Round-0 Diagonal Constant-Add Collapse (`338` gates vs `468` single-block baseline):** Adding a 32-bit constant `C` costs `0` gates if `C in {0, 0x80000000}` and `61 - 2 * ctz(C)` gates otherwise; XOR with constants costs `0` gates.

| Diagonal | `C_a = v0[a]+v0[b]` | `c_cost(C_a)` | `C_c = v0[c]` | `c_cost(C_c)` | Sum |
| --- | --- | ---: | --- | ---: | ---: |
| R0.G4 | `0x1F9A6000` | `35` | `0x65537028` | `55` | `90` |
| R0.G5 | `0x19DAC000` | `33` | `0x965AEC65` | `61` | `94` |
| R0.G6 | `0xA0000000` | `3` | `0xB2125DCA` | `59` | `62` |
| R0.G7 | `0xC0D97000` | `37` | `0x0008B518` | `55` | `92` |
| **Total `R0` Const-Adds** | | | | | **`338`** |

3. **Zero-Copy Compile-Time-Rotated Macro-Inlined `B3_STEP_K32()` (`32`-Lane Bitsliced, Exact `clang -E` Verified):**
   - Operates directly on fixed global `static uint64_t g_s[256]` (zero pointer args, zero variable indices, casting `(uint32_t)g_s[k]` at `R0` and storing `(uint64_t)(...)` at output so all ALU ops remain 32-bit with zero REX.W `.text` bloat across all 4 pinned toolchain targets).
   - `ADD2_154R` (`154` g = `123 XOR + 31 AND`), `ADD3_153R` (`153` g via 4-gate Stockmeyer `PFA30`), `ADD3_VR` (`276` g fixed target-independent Demenkov-2010 `MDFA` token-pair carry chain `B0_5G` + `B1_8G` + `28 * MID_9G` + `B30_8G` + `3` XORs, verified on finite truth tables).
   - **Exact Step-Circuit Gate Total (`B3_STEP_K32`, `ADD3_276`):** `G_step(4) = 4,172 AND + 113 OR + 19,045 XOR = 23,330` gates per 32-lane vector eval (tested on `1,024/1,024` OptDAG bit-exact parity inside `experiments/verify_b3_r4_k32.py`).

## 3. `K = 32` Bitslicing, `U = 2` Batching, Exact `BOOL_OR32` Predicate & Hard Caps

- **Batching (`U = 2` Steps per `if (slow != 0u)` on `K = 32` Lanes):** SAVE_SNAP(g_snap_u) performs fixed-address reads from g_s[13..166] and unconditional writes to fixed global destinations g_snap_u[0..153] (`0`-gate wiring).
- **Exact `BOOL_OR32` Zero-Detector + Zero-Gate `oh` Shift Counter:** `ep_flag = (uint32_t)(oh >> 63); oh <<= 1;` (`0` g fixed shifts) fires every `64` batches (`128` steps). `BOOL_OR32(h_any, _nz)` reduces 32-bit `h_any` via `16 + 8 + 4 + 2 + 1 = 31` `OR2` gates (`_o16`, `_o8`, `_o4`, `_o2`, `_nz`; upper bits dead/unused, shifts and `& 1u` = `0` g wiring), and `slow = (_nz | ep_flag) & 1u` adds `1` `OR2` gate (`32` gates total in `direct_gate_components:p2a_s1_bool_nz32`), followed by `1` `not_equal[1]` (`1` g) and `1` `conditional-branch256` (`1,532` g) -- exact inner-loop control **`36.95` gates/eval**, cutting `-62` gates/batch vs `or[32] + not_equal[32]` (`95` g) with zero probability change.
- **Bit-Exact Per-Lane Catch-Up on Real DP Hits:** Inside `if (h_any != 0u)` (`restarted = 0u` initially, so entering unconditionally executes at least one Stage-2 body and increments `s2_cnt`, hard-bounding slow-path entries by `<= S2_CAP + 1 = 42567885206741964067755547513638094`), each slot `u = 1 .. 2` masks `hu_u = h_u & (~restarted)` and runs `U - u` catch-up steps via scalar `F_W32` on DP hits.
- **Distinguished Point Predicate `DP(y)` & Stage-1/Stage-2 Filter:** `DP(y) <=> (y[0 .. 110] == 0) AND (y[111 .. 118] < 117)`, rational density `theta = (117 / 256) * 2^-111` (`L = 1 / theta = 5.680462e+33`). Stage-1 tests `d_1 = 13` zero bits; Stage-2 enforces hard cap `S2_CAP = 42567885206741964067755547513638093` (`S2_CAP + 1 = 42567885206741964067755547513638094`, `>= 1.03 * E * 2^-13`).
- **Zero-Overwrite Flat DP Storage & Disjoint 47-Bit Tag:** `rec = (tag47 << 17) | (trail_id & 0x1FFFF)` with `tag47 = y[120..166]` strictly bit-disjoint from `DP(y)` (`120 > 118`). `g_dp[61000]` (`488,000` B `uint64_t` in `M64[0..60999]`) enforces `dp_cnt < R_MAX` and `next_tid < MAX_TIDS = 63,048 < 2^17`. Trails truncate at `LCAP_EP = 74064788675193703407550464` epochs (`L_min = 79526461286277030650138249513664512`, `L_cap = 79526461286277030650138250587406336`).

## 4. Deterministic In-Place Heapsort & R0-Collapsed Epoch-Looped Retrace

- **In-Place Heapsort (`heapsort_u64`):** Non-recursive bottom-up heapify + extract-max on `g_dp[0 .. dp_cnt - 1]` (`read(64,16)` `<= 110 * R_MAX`, `write(64,16)` `<= 74 * R_MAX` in `M64[0..65535]`) + linear adjacent-tag scan locating first distinct-`trail_id` tag match `(tid_a, tid_b)`.
- **R0-Collapsed Epoch-Looped Retrace (`retrace_pair`):** Uses packed `uint64_t g_ckpt[512][4]` (`16,384` B in `M64[61000..63047]`) with epoch-aligned stride `DELTA_EP = 289315580762475403935744`, `DELTA = 310650239399519650977102541357056`, and R0-collapsed scalar macro `F_W32` (`168 add[32] + 120 xor[32]`/call). Pass 1 (`walk_record_ckpts` x 2) executes `<= 2 * L_cap` calls inside a `2^30`-step inner loop; Pass 2 (`advance_from_ckpt` x 10 + lockstep) executes `<= 14 * DELTA` calls; total `<= 163402025924147336413955936753811456` calls + `3` target compressions in `verify_2blk_collision`.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Zero Adaptive-Independence Gap, Tight `F_delay`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, and let `E = 32 * N_STEPS = 338559335547213756935003344885168209920` (`N_STEPS = 10579979235850429904218854527661506560`, `N_EPOCHS = 9853373501310525372828221440`, `R_mean = E * theta <= 59600.6741`). Order all `E` evaluations chronologically as `t = 32 * (v - 1) + l in {1 .. E}` (`x_t -> y_t = F(x_t)`) with natural filtration `F_{t-1}`, visited input set `V_{t-1}`, and pre-fixed starting set `S = {S_0 XOR tid : 0 <= tid < MAX_TIDS}` (`|S| = 63048`). Let `tau` be the first scalar index `t in {1 .. E}` where `y_t in {y_1, ..., y_{t-1}} U S`.

**Lemma (Supermartingale MGF Domination -- Zero Independence Assumption):** Let `(I_1, ..., I_n)` be any `{0,1}`-valued process adapted to `(F_t)` such that `Pr[I_t = 1 | F_{t-1}] <= p` pointwise on every sample path. Backward induction on `t = n, ..., 1` yields `E[exp(lambda * sum I_t)] <= (1 - p + p * e^lambda)^n` for all `lambda > 0`, so `sum I_t` obeys the exact multiplicative Chernoff upper tail of `Bin(n, p)` without requiring independence across adaptive steps.

We decompose all ideal-model failure events unconditionally (each term rounded outward):

1. **Ideal Birthday Collision (`tau <= E`):** `Pr[tau <= E] >= 1 - exp(-E * (E - 1) / (2 * 2^256)) >= 0.39039817` (excluding `F_robin` seed-hits `Pr[F_robin] <= E * MAX_TIDS / 2^256 <= 1.84344e-34`).
2. **Adaptive Merge & Seed-Hit Count (`E_m32`):** `mu_M = E * (2 * E + MAX_TIDS) / 2^256 <= 1.979798`, `u_m = 32 / mu_M`, `Pr[E_m32] <= exp(-mu_M * (u_m * ln(u_m) - (u_m - 1))) <= 2.31565e-26`.
3. **Tight Three-Part Collision Delivery Bound (`F_same_trail + F_active_late + F_late_tail`):** Outside `F_trunc`, `d < L_cap`, so `v_tau + d > N_STEPS` requires `tau > E_0 := E - 32 * L_cap = 336014488786052891954198920866371207168`:
   - **Same-Trail Rho-Cycle (`F_same_trail`):** `Pr[F_same_trail] <= E * L / 2^256 <= 1.66089e-05`.
   - **Active-Trail Hit in Final `L_cap` Steps (`F_active_late`):** `Pr[F_active_late] <= (32 * L_cap) * (32 * L) / 2^256 <= 3.99500e-06`.
   - **Completed-Trail Late-Tail Hit (`F_late_tail`):** Conditioned on `F_{E_0}`-measurable `{tau > E_0}`, sampling without replacement yields `theta_min := theta * (1 - (R_MAX + MAX_TIDS) / D) >= theta * (1 - 2^-126)` (`D = theta * 2^256 >= 2^144`), so `E[L_j(L_j - 1)/2 | tau > E_0] < L^2 * (1 + 2^-125)`. Multiplying by `Pr[tau > E_0] <= exp(-E_0 * (E_0 - 1) / (2 * 2^256)) = 0.61413747` gives `Pr[F_late_tail] <= 3.34068e-04`.
4. **Epoch-Granularity Truncation (`F_trunc`, `E_cut32`):** Every trail runs `>= L_min = 79526461286277030650138249513664512` steps before truncation (`L_min ~= 14 * L`, exact ratio `L_min / L = 14.000000000000000`), giving `Pr[F_trunc] <= 2 * (1 + L_min / L) * exp(-L_min / L) <= 2.49459e-05` and `Pr[E_cut32] <= exp(-mu_cut * (u_c * ln(u_c) - (u_c - 1))) <= 5.43764e-76` (`mu_cut = MAX_TIDS * exp(-L_min / L) <= 0.0525`, `u_c = 32 / mu_cut`).
5. **DP Table Overflow (`F_ovf`, Adaptive-Safe):** Outside `E_m32 U E_cut32`, `N_DP <= N_DP^fresh + 31` and `u_ovf = (R_MAX - 62) / R_mean` (`R_MAX - 62 = 60938`), yielding `Pr[F_ovf \ (E_m32 U E_cut32)] <= exp(-R_mean * (u_ovf * ln(u_ovf) - (u_ovf - 1))) <= 3.40602e-07`.
6. **Stage-2 Cap Overflow (`F_s2`, Adaptive-Safe):** `Pr[S2_fresh > 1.01 * mu_s2] <= 1.0e-99` (`mu_s2 = E * 2^-13`) and `S2_repeat <= 62 * L_cap * 2^-13 = 0.01456 * E * 2^-13 < 0.019 * E * 2^-13`, so `s2_cnt <= 1.03 * E * 2^-13 <= S2_CAP` except with probability `<= 1.0e-99`.
7. **False 47-Bit Tag Collision (`F_tag`):** `Pr[F_tag] <= C(R_MAX, 2) / 2^47 <= 1.32195e-05`.
8. **Ideal-Model Total Lower Bound:**
   `P_ideal_lb = 0.39039817 - (1.66089e-05 + 3.99500e-06 + 3.34068e-04 + 2.49459e-05 + 3.40602e-07 + 1.32195e-05 + 1.84344e-34 + 2.31565e-26 + 5.43764e-76 + 1.0e-99) >= 0.39000499 > 0.39`.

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

  On `100,000` full 256-bit evaluations (`10,000` SAC trials): mean Hamming weight = **`128.0051`** (`z = +0.201`), 12-bit prefilter hits = **`28`** (exp `24.41`, `z = +0.726`), `tag47` max bit bias = **`0.00502`**, SAC mean flip rate = **`0.500413`**, 2-step chain Hamming distance = **`128.0788`** (`z = +0.985`). Live `experiments/verify_b3_r4_k32.py` runs `256` un-amplified `E_cal = 64` 12-bit walks and `256/256` distinct 128-byte 2-block DP-retrace trials. Scaled tests provide plausibility evidence only; full 256-bit behavior remains conditional on `H1-random-function-model`.
- **Deviation Margin:** Proved ideal-model slack is `+0.000004` above the `0.39` schema floor (`P_ideal_lb = 0.39000499`); any real-vs-ideal deficit `delta_H1` exceeding `+0.000004` under `H1-random-function-model` is not proved at full 256-bit width.

## 6. Real Compiled Freestanding Memory & Build Verification Matrix

Compiled verbatim Appendix A (`b3_r4_k32_dp.c`, SHA-256 `1b7e609ea9482db523fb7154996b5dceb3d6aa6d64aec7e1758d40964c821f82`) and Appendix B (`preproc_b0_r4.c`, SHA-256 `b76ce027bcf5c89db24fc329866ee9b6c9e50fb30dba41f02e339046c2ac9c26`) with `-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror` (`-mno-sse -mno-sse2` on `x86_64`). Zero libc, zero FP, zero variable shifts, zero mul/div, sole undefined external symbol `independent_uniform_random256`. All 4 pinned toolchain targets stay strictly `<= 1,048,576` B **both** as compiled `.text + .data + .bss + stack + 1,024` AND under the strict full-region check (`2^16 * 8 = 524,288` B entire `M64[0..65535]` region including unused addresses + `.text` + `stack + 1,024` `<= 1,048,576` B):

| Toolchain (Pinned Version & Triple) | `.text` (B) | `.data + .bss` (B) | Max Stack (B) | **ELF Peak (+1 KiB)** | **`524,288` Region + `.text` + Stack (+1 KiB)** | Spare vs `1,048,576` B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Apple clang 21.0.0 (arm64-apple-darwin25.6.0) -Os` | `345,440` | `508,688` | `4,464` | `859,616` | **`875,216`** | `173,360` |
| `Apple clang 21.0.0 (x86_64-unknown-linux-gnu) -Os -mno-sse -mno-sse2` | `436,264` | `508,496` | `4,464` | `950,248` | **`966,040`** | `82,536` |
| `Ubuntu clang 21.1.8 (6ubuntu1, x86_64-pc-linux-gnu) -Os -mno-sse -mno-sse2` | `436,257` | `508,496` | `4,464` | `950,241` | **`966,033`** | `82,543` |
| `Ubuntu gcc 15.2.0 (15.2.0-16ubuntu1, x86_64-linux-gnu) -Os -mno-sse -mno-sse2` | `471,908` | `508,512` | `4,464` | `985,908` | **`1,001,684`** | `46,892` |

Per-function `gcc -fstack-usage` frames (non-recursive call graph, peak path `4,464` B; Appendix B `preproc_b0_r4.c` compiles to `3,070` B `<= 32 KiB`):

| Function | Frame Size | Kind |
| --- | ---: | --- |
| `advance_from_ckpt` | `192` B | `static` |
| `b3_compress_w32` | `88` B | `static` |
| `b3_r4_find_collision` | `3888` B | `dynamic,bounded` |
| `finish_dp_restart` | `216` B | `static` |
| `retrace_pair` | `384` B | `static` |
| `sift_down_u64.constprop` | `8` B | `static` |
| `walk_record_ckpts.constprop` | `88` B | `static` |
| `write_lane` | `24` B | `static` |

Verbatim build logs:

```text
[arm64 clang -std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror]
__TEXT	__DATA	__OBJC	others	dec	hex
345440	508688	0	0	854128	d0870
nm -u: _independent_uniform_random256

[x86_64 clang & gcc -std=c99 -Os -mno-sse -mno-sse2 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror -fstack-usage]
CLANG_SIZE
   text	   data	    bss	    dec	    hex	filename
 436257	      0	 508496	 944753	  e6a71	b3_r4_v22_cl.o
CLANG_NM
                 U independent_uniform_random256
GCC_SIZE
   text	   data	    bss	    dec	    hex	filename
 471908	      0	 508512	 980420	  ef5c4	b3_r4_v22_gc.o
GCC_NM
                 U independent_uniform_random256
GCC_SU
b3_r4_k32_dp.c:493:13:b3_compress_w32	88	static
b3_r4_k32_dp.c:561:13:write_lane	24	static
b3_r4_k32_dp.c:649:13:advance_from_ckpt	192	static
b3_r4_k32_dp.c:755:12:finish_dp_restart	216	static
b3_r4_k32_dp.c:613:12:walk_record_ckpts.constprop	88	static
b3_r4_k32_dp.c:681:12:retrace_pair	384	static
b3_r4_k32_dp.c:574:20:sift_down_u64.constprop	8	static
b3_r4_k32_dp.c:781:5:b3_r4_find_collision	3888	dynamic,bounded
PRE_SIZE
   text	   data	    bss	    dec	    hex	filename
   2910	      0	    160	   3070	    bfe	preproc_b0_r4_v22_cl.o
RODATA_CHECK
.text             436225      0
.bss              508496      0
.rodata               32      0
Total             944794
.text                471268      0
.data                     0      0
.bss                 508512      0
.rodata                  32      0
Total                980459
```

## 7. Complete Gate-Ledger Anchor Table (Pure `M64[0..65535]`, `ab = 16`, Region + Code `<= 1 MiB`)

Every addressed-memory access across BOTH Appendix A and Appendix B is a **pure 64-bit full-word access** inside `M64[0 .. 65535]` (`address_bits = 16`, `2^16 = 65,536` `uint64_t` words = `524,288` B total region, leaving `524,288` B for `.text` + stack + headroom so `region + code + stack + 1,024 <= 1,048,576` B on all 4 pinned toolchains; **zero subword RMWs anywhere**), priced in two separate, complementary layers:
1. **Pure 64-Bit Addressed-Memory Layer (`addressed_memory_caps`, `read(64,16) = 12,582,720`, `write(64,16) = 12,713,982`):** Every read-modify-write (e.g., `g_s[base + b] = (g_s[base + b] & nbit) | set`) explicitly charges **both** `read(64,16)` and `write(64,16)`.
2. **Explicit Surrounding Address-Formation, Bounds & Control Layer (`ANCHOR:MEM_CTRL`, `neutral_caps: K = 6,375`, `24 * K` per access in every phase's `*_mem_ctrl` row):** Covers `byte_addr = B + idx * S + field_off` (`<= 4` `add-mod-2^256`), word-index bounds checks, `PreCol` struct offset math (`S = 40 = 32 + 8`), and alignment verification (`<= 24` listed non-memory old word-RAM primitives per access).

### 7.1 Concrete Disjoint `uint64_t` Word Map in `M64[0 .. 65535]` (`ANCHOR:MEM_MAP`)

| C Object (Phase / Section) | Elements & Type | Word Range in `M64[0..65535]` | Exact Word Index Formula |
| --- | --- | --- | --- |
| `g_dp[R_MAX]` (`AppA`, `P2C`/`P3`) | `61,000` `u64` (`<= 61,000`) | **`M64[0 .. 60999]`** (`subseteq M64[0..60999]`) | `idx` (`0 <= idx < R_MAX`) |
| `g_ckpt[512][4]` (`AppA`, `P4`) | `2,048` `u64` (packed `512 x 256b`) | **`M64[61000 .. 63047]`** | `61000 + slot * 4 + k` (`0<=slot<512, 0<=k<4`) |
| `g_s[256]` (`AppA`, `P1`/`P2A`/`P2C`) | `256` `u64` (`32` active lanes) | **`M64[63048 .. 63303]`** | `63048 + idx` (`0 <= idx < 256`) |
| `g_snap1..1[154]` (`AppA`) | `1 x 154` `u64` | **`M64[63304 .. 63463]`** (`subseteq M64[63304..63463]`) | `63304 + (u-1)*160 + idx` |
| `g_lane_tid[32]` (`AppA`, `P1`/`P2C`) | `32` `u64` | **`M64[63464 .. 63495]`** | `63464 + lane` (`0 <= lane < 32`) |
| `g_lane_ep_lo[32]` (`AppA`, `P1`/`P2A`/`P2C`) | `32` `u64` | **`M64[63496 .. 63527]`** | `63496 + lane` (`0 <= lane < 32`) |
| `g_lane_ep_hi[32]` (`AppA`, `P1`/`P2A`/`P2C`) | `32` `u64` | **`M64[63528 .. 63559]`** | `63528 + lane` (`0 <= lane < 32`) |
| `g_col_xa[4]`, `g_col_xb[4]` (`AppA`, `P4`) | `4 + 4` `u64` | **`M64[63560 .. 63567]`** | `63560 + k`, `63564 + k` (`0<=k<4`) |
| `K_IV64[4]`, `K_MF64[4]`, `K_V064[8]` (`AppA` ROM) | `16` `u64` | **`M64[63568 .. 63583]`** | constant `0..3` / `0..7` |
| `AppA` stack/locals (`<= 4,464` B, `6,000` B cap) | `<= 750` `u64` | **`M64[63584 .. 64333]`** | `63584 + (frame_off >> 3)` |
| `P_IV/P_M/P_CTR0_POS/P_CTR1_POS` (`AppB` ROM) | `20` `u64` (`<= 32`) | **`M64[64336 .. 64367]`** | constant / `rd < 4` |
| `v[16]`, `m[16]`, `cv[8]`, `min_c[4]` (`AppB`) | `44` `u64` | **`M64[64368 .. 64411]`** | constant / `P_CTR*_POS[rd] < 16` |
| `PreCol opts[4][16]` (`AppB`, `5 u64`/struct) | `320` `u64` (`<= 320`) | **`M64[64412 .. 64731]`** (`subseteq M64[64412..64731]`) | `64412 + (col*16+idx)*5 + f` |
| `g_pre_out_*` + `AppB` frame/spills | `19 u64` + `<= 6,280 B` | **`M64[64732 .. 65535]`** | strictly disjoint `< 65536` |

*(Zero words exist at index `>= 65,536`. Entire `524,288` B `ab = 16` region + compiled `.text` + stack + `1,024` B headroom is `<= 1,001,684` B `<= 1,048,576` B on all 4 pinned toolchains. Zero `uint8_t`, `uint16_t`, or `uint32_t` global/addressed arrays exist anywhere in Appendix A or Appendix B.)*

### 7.2 Unconditional C Index-Range & Stack-Domain Proofs (`ANCHOR:MEM_BOUNDS`)

1. **`g_dp[idx]` (`idx < R_MAX = 61000`):** `finish_dp_restart` writes ONLY under `if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;`. `heapsort_u64`/`sift_down_u64` guards `n >= 2u`, `child = (root<<1)+1u < end <= n`, optional `rchild = child+1u < end`, extract-max `end = n-1u .. 1u`, and scan `i + 1u < dp_cnt`.
2. **`g_s[0..255]` & `g_snap*`:** `B3_STEP_K32` and `SAVE_SNAP` use compile-time constant indices `< 256` (`< 154`). `write_lane` loops `w in 0..3`, `b in 0..63` -> `(w << 6) + b in [0..255]`; Stage-2 tag extraction loops `tb = 166 down to 120` (on `g_s`) / `153 down to 107` (on `g_snap`) strictly `in [107..166] subset [0..255]`.
3. **`g_lane_tid/ep_lo/ep_hi[32]`:** Strictly `0 <= lane < 32`.
4. **`g_ckpt[512][4]`:** `base_slot in {0u, 256u}`, `ck_idx < 256u`, binary search `0 <= lo_c <= mid <= hi_c <= 255` -> `slot in [0..511]`, `k in 0..3`.
5. **Stack Locals & Outputs:** `step_lo/hi[b]` strictly `0 <= b < 8`; `g_col_xa/xb[0..3]` constant; statically acyclic call graph (`max_stack = 4,464` B < `6,000` B in `M64[63584..64333]`).
6. **Appendix B (`M64[64336..65535]`):** `rd in 0..3`, `P_CTR0/1_POS[rd] in 0..15`, `col in 0..3`, `i0/i1 in 0..3`, `idx in 0..15`, `k0..k3 in 0..15`, `g_pre_out_*` constant; all `uint64_t` in `<= 9,600` B.

- `ANCHOR:P0_PREPROC`: Appendix B deterministic preprocessor (`preproc_b0_r4.c`, pure `uint64_t` in `M64[64336..65535]`) exhaustive `ctr64 = 0 .. 68719476735` over `M153 = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, fully charged unconditionally in Phase 0 (`preprocessing_log2 = 66.907217163728`): `p0_pre_ctr64_add`, `p0_pre_ctr64_cmp`, `p0_pre_add32`, `p0_pre_xor32`, `p0_pre_cmp32`, `p0_pre_sel32`, `p0_pre_branch`, `p0_pre_mem_r` (`2754624` `read(64,16)`/ctr), `p0_pre_mem_w` (`1574336` `write(64,16)`/ctr), and `p0_pre_mem_ctrl` (`24 * K` per access). `P_G`, `P_ROTR32`, AND `P_CCOST` are all preprocessor-macro expanded inline (zero `static` or `static inline` calls anywhere in Appendix B; `P_CCOST` inner while-loop is covered by `p0_pre_cmp32` and `p0_pre_branch`).
- `ANCHOR:P1_INIT`: Startup single `independent_uniform_random256(s0)` (`0` g), zero-init + 32-lane `write_lane` on `uint64_t g_s[256]` (`p1_init_mem_gs_r` `8,192` `read(64,16)` RMW pre-reads + `p1_init_mem_gs_w` `8,448` `write(64,16)` writes), `g_lane_tid/ep_lo/ep_hi[32]` (`p1_init_lane_mem` `96` `write(64,16)`), local `uint64_t[4]` reads (`p1_init_local_mem` `512` `read(64,16)`), `p1_mem_ctrl` (`413,952` `K`), plus `p1_init_add32`, `p1_init_cmp32`, `p1_init_bit_sel`, `p1_init_ctrl` (`CALL_RET=1,085` x `34`).
- `ANCHOR:P2A_STEP`: Hot inner-loop straight-line macro-inlined `B3_STEP_K32()` on fixed global `uint64_t g_s[256]` (`4172 AND + 113 OR + 19045 XOR = 23330` 32-lane gates/step across `N_STEPS = 10579979235850429904218854527661506560`, zero calls, zero pointer args, compile-time literal indices only).
- `ANCHOR:P2A_S1`: Temporal `U = 2` batching across `N_BATCHES = 5289989617925214952109427263830753280`: `p2a_s1_or32` (`25` `or[32]` = `U*(d_1-1)` Stage-1 ORs + `U-1` `h_any` reduction ORs), exact 32-gate `BOOL_OR32(h_any, _nz)` (`16+8+4+2+1 = 31` `OR2`) + `slow = (_nz | ep_flag) & 1u` (`1` `OR2`) in `direct_gate_components:p2a_s1_bool_nz32` (`32` gates/batch, upper bits dead/unused, shifts/`& 1u` = `0` g wiring), `p2a_slow_neq1` (`1` `not_equal[1]` = `1` g), and `p2a_slow_branch` (`1` `conditional-branch256`); `oh >> 63` / `oh <<= 1` are compile-time constant shifts (`0` g), and `SAVE_SNAP` wiring (when `U > 1`) is `0` g.
- `ANCHOR:P2A_SUBEP`: 64-batch sub-epoch refill (`N_SUB_EP = 82656087780081483626709800997355520`): `p2a_sub_add32`, `p2a_sub_eq32` (`3`), `p2a_sub_branch` (`3`).
- `ANCHOR:P2A_OUTER`: Outer `2^30`-step epoch boundary (`N_EPOCHS = 9853373501310525372828221440`): `p2a_out_mem_r64` (`160` `read(64,16)`/epoch), `p2a_out_mem_w64` (`64` `write(64,16)`/epoch), `p2a_out_mem_ctrl` (`5,376` `K`/epoch), `p2a_out_add64`, `p2a_out_ucmp64`, `p2a_out_bit64`, `p2a_out_branch` (any `LCAP_EP` lane restart is coupled to and fully billed inside `p2c_*`, capped at `MAX_TIDS + 1`).
- `ANCHOR:P2B_STAGE2`: Stage-2 full DP filter hard-capped at `S2_CAP = 42567885206741964067755547513638093` (`S2_CAP + 1 = 42567885206741964067755547513638094` outer `if (h_any != 0u)` entries): `p2b_s2_mask_and32`, `p2b_s2_slot_neq32`, `p2b_s2_slot_branch`, `p2b_s2_or32`, `p2b_s2_and32`, `p2b_s2_neq32`, `p2b_s2_cap_add64`, `p2b_s2_cap_cmp64`, `p2b_s2_cap_bit64`, `p2b_s2_body_branch`.
- `ANCHOR:P2C_APPEND`: Packed `uint64_t` DP append (`p2c_dp_write` `R_MAX` `write(64,16)`), `g_s[256]` RMW (`p2c_gs_r` `304` `read(64,16)` + `p2c_gs_w` `256` `write(64,16)`), `g_snap1..1` tag reads `p2c_snap_r` `read(64,16)`; `g_lane_tid/ep` (`p2c_tid_ep_r` `2` `read(64,16)` + `p2c_tid_ep_w` `6` `write(64,16)`), local `uint64_t[4]` (`p2c_local_mem` `32` `read(64,16)` + `p2c_local_mem_w` `32` `write(64,16)`), `p2c_mem_ctrl` (`24 * K` per access across `R_MAX + 680 * (MAX_TIDS + 1)`), plus catch-up `F_W32` and `finish_dp_restart` + `write_lane` `CALL_RET=1,085` x `2`, all capped at `MAX_TIDS + 1 = 63049`.
- `ANCHOR:P3_HEAPSORT`: Non-recursive `heapsort_u64` (`1 x CALL_RET=1,085`) + `sift_down_u64` (`<= 2 * R_MAX x CALL_RET=1,085`) + adjacent-tag scan (`p3_heap_read` `<= 110 * R_MAX` `read(64,16)`, `p3_heap_write` `<= 74 * R_MAX` `write(64,16)`, `p3_mem_ctrl` `24 * K * 184 * R_MAX`, `p3_heap_add32`, `p3_heap_bit64`, `p3_heap_cmp64`, `p3_heap_branch`).
- `ANCHOR:P4_RETRACE`: R0-collapsed macro-inlined scalar `F_W32` retrace (`<= 163402025924147336413955936753811456` calls; `p4_w32_add32`, `p4_w32_xor32`, `p4_walk_*`, `p4_ep_*` incl. `13 x CALL_RET=1,085 = 14,105`), packed `uint64_t g_ckpt[512][4]` (`p4_ckpt_r` `2,048` `read(64,16)` + `p4_ckpt_w` `2,048` `write(64,16)`), stack locals (`p4_local_mem64_r` `512` `read(64,16)` + `p4_local_mem64_w` `512` `write(64,16)`), `g_col_xa/xb[4]` (`p4_out_mem_r` `16` `read(64,16)` + `p4_out_mem_w` `16` `write(64,16)`), `p4_mem_ctrl` (`24 * K * 5,152 = 123,648`), `p4_out_sel` (`16 select[64]`), and 3-call `verify_2blk_collision` (`verify_2blk_collision` x1 + `b3_compress_w32` x3 at `CALL_RET=1,085 = 4,340` -> `4,356 conditional-branch256`, `target_compressions = 3`, `p4_verify_eq256`, `p4_verify_ctrl`).

## 8. Non-Circular Preprocessing & Reproducible Verification Experiment

- `experiments/verify_b3_r4_k32.py` (`experiment:b3-r4-k32-mask12`): Self-contained `python-message-pairs-v1` verifier testing `B_0 -> CV_1`, exact `23330`-gate `OptDAG` count, `1,024/1,024` `K = 32` bitsliced OptDAG parity, `256/256` comparator parity, `32/32` strict injectivity, `BOOL_OR32` sanity, `heapsort_u64` bounds, `256` un-amplified `E_cal = 64` 12-bit birthday calibration trials, `256/256` distinct 12-bit masked (`0xff0f`) 2-block DP-retrace collisions, and 256-bit local avalanche diagnostics.

## Appendix A: Verbatim Freestanding ISO C99 Solver (`b3_r4_k32_dp.c`)

```c
/* Clean-room freestanding ISO C99 BLAKE3 r=4 K=32 U=2 bitsliced DP collision solver (v22).
 * 2-block ordinary collision M(x) = B0 || B1(x), B0=[0x37DBB227, 0x00000000, 0..0].
 * Pure M64[0..65535] (ab=16, 524,288 B region + .text + stack <= 1 MiB, zero subword RMWs),
 * zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define B3_ROUNDS    4u
#define BATCH_U      2u
#define B0_CTR_LO    0x37DBB227u
#define B0_CTR_HI    0x00000000u
#define R_MAX        61000u
#define MAX_TIDS     63048u
#define DP_D0        111u
#define DP_CMP_BITS  8u
#define DP_T         117u
#define DP_D1        13u
#define SNAP_LEN     154u
#define SUB_EP_MAX   8388608u
#define N_EPOCHS_LO  0xD2544A0000000000ULL
#define N_EPOCHS_HI  0x000000001FD684FFULL
#define S2_CAP_LO    0x2CCCCCCCCCCCCCCDULL
#define S2_CAP_HI    0x000832C23F506658ULL
#define LCAP_EP_LO   0x3D43D44000000000ULL
#define LCAP_EP_HI   0x00000000003D43D4ULL
#define DELTA_EP_LO  0xD43D43D440000000ULL
#define DELTA_EP_HI  0x0000000000003D43ULL
#define DELTA_LO     0x1000000000000000ULL
#define DELTA_HI     0x00000F50F50F50F5ULL

static const uint64_t K_IV64[4] = { 0xBB67AE856A09E667ULL, 0xA54FF53A3C6EF372ULL, 0x9B05688C510E527FULL, 0x5BE0CD191F83D9ABULL };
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
static uint64_t g_s[256];
static uint64_t g_snap1[SNAP_LEN];
static uint64_t g_lane_tid[32];
static uint64_t g_lane_ep_lo[32];
static uint64_t g_lane_ep_hi[32];

#define PACK64(lo_, hi_) (((uint64_t)(uint32_t)(lo_)) | (((uint64_t)(uint32_t)(hi_)) << 32))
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
#define M1R(A,ra,B,rb,M,k) MID_9G((A)[IX(k,ra)],(B)[IX(k,rb)],(uint32_t)(M)[k],_t0,_t1,(A)[IX(k,ra)],_t0,_t1)
#define M4R(A,ra,B,rb,M,k) M1R(A,ra,B,rb,M,k); M1R(A,ra,B,rb,M,(k)+1); M1R(A,ra,B,rb,M,(k)+2); M1R(A,ra,B,rb,M,(k)+3)
#define XR1R(D,rd,A,ra,k) (D)[IX(k,rd)]^=(A)[IX(k,ra)]
#define XR4R(D,rd,A,ra,k) XR1R(D,rd,A,ra,k); XR1R(D,rd,A,ra,(k)+1); XR1R(D,rd,A,ra,(k)+2); XR1R(D,rd,A,ra,(k)+3)
#define XR8R(D,rd,A,ra,k) XR4R(D,rd,A,ra,k); XR4R(D,rd,A,ra,(k)+4)
#define XOR_INP(D,rd,A,ra) do { XR8R(D,rd,A,ra,0); XR8R(D,rd,A,ra,8); XR8R(D,rd,A,ra,16); XR8R(D,rd,A,ra,24); } while(0)
#define XW1R(D,A,ra,B,rb,k) (D)[k]=(uint64_t)((A)[IX(k,ra)]^(B)[IX(k,rb)])
#define XW4R(D,A,ra,B,rb,k) XW1R(D,A,ra,B,rb,k); XW1R(D,A,ra,B,rb,(k)+1); XW1R(D,A,ra,B,rb,(k)+2); XW1R(D,A,ra,B,rb,(k)+3)
#define XW8R(D,A,ra,B,rb,k) XW4R(D,A,ra,B,rb,k); XW4R(D,A,ra,B,rb,(k)+4)
#define XORW32R(D,A,ra,B,rb) do { XW8R(D,A,ra,B,rb,0); XW8R(D,A,ra,B,rb,8); XW8R(D,A,ra,B,rb,16); XW8R(D,A,ra,B,rb,24); } while(0)
#define CP1(D,S,k) (D)[k]=(uint32_t)(S)[k]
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
#define ADD3_VR(A,ra,B,rb,M) do { uint32_t _c,_t0,_t1; \
  B0_5G((A)[IX(0,ra)],(B)[IX(0,rb)],(uint32_t)(M)[0],(A)[IX(0,ra)],_c); B1_8G((A)[IX(1,ra)],(B)[IX(1,rb)],(uint32_t)(M)[1],_c,(A)[IX(1,ra)],_t0,_t1); \
  M4R(A,ra,B,rb,M,2); M4R(A,ra,B,rb,M,6); M4R(A,ra,B,rb,M,10); M4R(A,ra,B,rb,M,14); M4R(A,ra,B,rb,M,18); M4R(A,ra,B,rb,M,22); M4R(A,ra,B,rb,M,26); \
  B30_8G((A)[IX(30,ra)],(B)[IX(30,rb)],(uint32_t)(M)[30],_t0,_t1,(A)[IX(30,ra)],_c); \
  (A)[IX(31,ra)]=(((A)[IX(31,ra)]^(B)[IX(31,rb)])^(uint32_t)(M)[31])^_c; } while(0)
#define AC0(D,S,i) do { uint32_t _xi=(uint32_t)(S)[i]; (D)[i]=_xi^_cc; _cc=_xi&_cc; } while(0)
#define AC1(D,S,i) do { uint32_t _xi=(uint32_t)(S)[i]; (D)[i]=~(_xi^_cc); _cc=_xi|_cc; } while(0)

#define B3_STEP_K32() do { \
  uint32_t _sv[16][32]; \
  { uint32_t _cc; \
    _sv[0][0]=(uint32_t)(g_s + 0)[0]; _sv[0][1]=(uint32_t)(g_s + 0)[1]; _sv[0][2]=(uint32_t)(g_s + 0)[2]; _sv[0][3]=(uint32_t)(g_s + 0)[3]; _sv[0][4]=(uint32_t)(g_s + 0)[4]; _sv[0][5]=(uint32_t)(g_s + 0)[5]; _sv[0][6]=(uint32_t)(g_s + 0)[6]; _sv[0][7]=(uint32_t)(g_s + 0)[7]; _sv[0][8]=(uint32_t)(g_s + 0)[8]; _sv[0][9]=(uint32_t)(g_s + 0)[9]; _sv[0][10]=(uint32_t)(g_s + 0)[10]; _sv[0][11]=(uint32_t)(g_s + 0)[11]; _sv[0][12]=(uint32_t)(g_s + 0)[12]; \
    _cc=(uint32_t)(g_s + 0)[13]; _sv[0][13]=~(_cc); \
    AC1(_sv[0],(g_s + 0),14); AC0(_sv[0],(g_s + 0),15); AC0(_sv[0],(g_s + 0),16); AC1(_sv[0],(g_s + 0),17); AC0(_sv[0],(g_s + 0),18); AC1(_sv[0],(g_s + 0),19); \
    AC1(_sv[0],(g_s + 0),20); AC0(_sv[0],(g_s + 0),21); AC0(_sv[0],(g_s + 0),22); AC1(_sv[0],(g_s + 0),23); AC1(_sv[0],(g_s + 0),24); AC1(_sv[0],(g_s + 0),25); \
    AC1(_sv[0],(g_s + 0),26); AC1(_sv[0],(g_s + 0),27); AC1(_sv[0],(g_s + 0),28); AC0(_sv[0],(g_s + 0),29); AC0(_sv[0],(g_s + 0),30); \
    _sv[0][31]=((uint32_t)(g_s + 0)[31])^_cc; \
  } \
  _sv[15][0]=_sv[0][16]; _sv[15][1]=~_sv[0][17]; _sv[15][2]=~_sv[0][18]; _sv[15][3]=_sv[0][19]; _sv[15][4]=~_sv[0][20]; _sv[15][5]=~_sv[0][21]; _sv[15][6]=_sv[0][22]; _sv[15][7]=~_sv[0][23]; \
  _sv[15][8]=_sv[0][24]; _sv[15][9]=~_sv[0][25]; _sv[15][10]=_sv[0][26]; _sv[15][11]=_sv[0][27]; _sv[15][12]=_sv[0][28]; _sv[15][13]=_sv[0][29]; _sv[15][14]=~_sv[0][30]; _sv[15][15]=_sv[0][31]; \
  _sv[15][16]=~_sv[0][0]; _sv[15][17]=_sv[0][1]; _sv[15][18]=~_sv[0][2]; _sv[15][19]=~_sv[0][3]; _sv[15][20]=~_sv[0][4]; _sv[15][21]=~_sv[0][5]; _sv[15][22]=~_sv[0][6]; _sv[15][23]=~_sv[0][7]; \
  _sv[15][24]=_sv[0][8]; _sv[15][25]=~_sv[0][9]; _sv[15][26]=_sv[0][10]; _sv[15][27]=_sv[0][11]; _sv[15][28]=_sv[0][12]; _sv[15][29]=_sv[0][13]; _sv[15][30]=_sv[0][14]; _sv[15][31]=~_sv[0][15]; \
  { uint32_t _cc; \
    _sv[10][0]=(uint32_t)_sv[15][0]; _sv[10][1]=(uint32_t)_sv[15][1]; _sv[10][2]=(uint32_t)_sv[15][2]; \
    _cc=(uint32_t)_sv[15][3]; _sv[10][3]=~(_cc); \
    AC0(_sv[10],_sv[15],4); AC1(_sv[10],_sv[15],5); AC0(_sv[10],_sv[15],6); AC0(_sv[10],_sv[15],7); AC0(_sv[10],_sv[15],8); AC0(_sv[10],_sv[15],9); \
    AC0(_sv[10],_sv[15],10); AC0(_sv[10],_sv[15],11); AC1(_sv[10],_sv[15],12); AC1(_sv[10],_sv[15],13); AC1(_sv[10],_sv[15],14); AC0(_sv[10],_sv[15],15); \
    AC1(_sv[10],_sv[15],16); AC1(_sv[10],_sv[15],17); AC0(_sv[10],_sv[15],18); AC0(_sv[10],_sv[15],19); AC1(_sv[10],_sv[15],20); AC0(_sv[10],_sv[15],21); \
    AC1(_sv[10],_sv[15],22); AC0(_sv[10],_sv[15],23); AC1(_sv[10],_sv[15],24); AC0(_sv[10],_sv[15],25); AC1(_sv[10],_sv[15],26); AC0(_sv[10],_sv[15],27); \
    AC0(_sv[10],_sv[15],28); AC1(_sv[10],_sv[15],29); AC1(_sv[10],_sv[15],30); \
    _sv[10][31]=((uint32_t)_sv[15][31])^_cc; \
  } \
  _sv[5][0]=_sv[10][12]; _sv[5][1]=_sv[10][13]; _sv[5][2]=~_sv[10][14]; _sv[5][3]=~_sv[10][15]; _sv[5][4]=~_sv[10][16]; _sv[5][5]=~_sv[10][17]; _sv[5][6]=_sv[10][18]; _sv[5][7]=~_sv[10][19]; \
  _sv[5][8]=~_sv[10][20]; _sv[5][9]=~_sv[10][21]; _sv[5][10]=_sv[10][22]; _sv[5][11]=~_sv[10][23]; _sv[5][12]=_sv[10][24]; _sv[5][13]=~_sv[10][25]; _sv[5][14]=_sv[10][26]; _sv[5][15]=_sv[10][27]; \
  _sv[5][16]=~_sv[10][28]; _sv[5][17]=~_sv[10][29]; _sv[5][18]=_sv[10][30]; _sv[5][19]=~_sv[10][31]; _sv[5][20]=_sv[10][0]; _sv[5][21]=~_sv[10][1]; _sv[5][22]=~_sv[10][2]; _sv[5][23]=~_sv[10][3]; \
  _sv[5][24]=~_sv[10][4]; _sv[5][25]=~_sv[10][5]; _sv[5][26]=_sv[10][6]; _sv[5][27]=_sv[10][7]; _sv[5][28]=_sv[10][8]; _sv[5][29]=_sv[10][9]; _sv[5][30]=_sv[10][10]; _sv[5][31]=_sv[10][11]; \
  ADD3_VR(_sv[0],0,_sv[5],0,(g_s+32)); \
  XOR_INP(_sv[15],0,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],8); \
  XOR_INP(_sv[5],0,_sv[10],0); \
  { uint32_t _cc; \
    _sv[1][0]=(uint32_t)(g_s + 64)[0]; _sv[1][1]=(uint32_t)(g_s + 64)[1]; _sv[1][2]=(uint32_t)(g_s + 64)[2]; _sv[1][3]=(uint32_t)(g_s + 64)[3]; _sv[1][4]=(uint32_t)(g_s + 64)[4]; _sv[1][5]=(uint32_t)(g_s + 64)[5]; _sv[1][6]=(uint32_t)(g_s + 64)[6]; _sv[1][7]=(uint32_t)(g_s + 64)[7]; _sv[1][8]=(uint32_t)(g_s + 64)[8]; _sv[1][9]=(uint32_t)(g_s + 64)[9]; _sv[1][10]=(uint32_t)(g_s + 64)[10]; _sv[1][11]=(uint32_t)(g_s + 64)[11]; _sv[1][12]=(uint32_t)(g_s + 64)[12]; _sv[1][13]=(uint32_t)(g_s + 64)[13]; \
    _cc=(uint32_t)(g_s + 64)[14]; _sv[1][14]=~(_cc); \
    AC1(_sv[1],(g_s + 64),15); AC0(_sv[1],(g_s + 64),16); AC1(_sv[1],(g_s + 64),17); AC0(_sv[1],(g_s + 64),18); AC1(_sv[1],(g_s + 64),19); AC1(_sv[1],(g_s + 64),20); \
    AC0(_sv[1],(g_s + 64),21); AC1(_sv[1],(g_s + 64),22); AC1(_sv[1],(g_s + 64),23); AC1(_sv[1],(g_s + 64),24); AC0(_sv[1],(g_s + 64),25); AC0(_sv[1],(g_s + 64),26); \
    AC1(_sv[1],(g_s + 64),27); AC1(_sv[1],(g_s + 64),28); AC0(_sv[1],(g_s + 64),29); AC0(_sv[1],(g_s + 64),30); \
    _sv[1][31]=((uint32_t)(g_s + 64)[31])^_cc; \
  } \
  _sv[12][0]=_sv[1][16]; _sv[12][1]=_sv[1][17]; _sv[12][2]=~_sv[1][18]; _sv[12][3]=_sv[1][19]; _sv[12][4]=_sv[1][20]; _sv[12][5]=~_sv[1][21]; _sv[12][6]=~_sv[1][22]; _sv[12][7]=~_sv[1][23]; \
  _sv[12][8]=~_sv[1][24]; _sv[12][9]=~_sv[1][25]; _sv[12][10]=~_sv[1][26]; _sv[12][11]=~_sv[1][27]; _sv[12][12]=~_sv[1][28]; _sv[12][13]=~_sv[1][29]; _sv[12][14]=_sv[1][30]; _sv[12][15]=~_sv[1][31]; \
  _sv[12][16]=_sv[1][0]; _sv[12][17]=~_sv[1][1]; _sv[12][18]=~_sv[1][2]; _sv[12][19]=_sv[1][3]; _sv[12][20]=_sv[1][4]; _sv[12][21]=~_sv[1][5]; _sv[12][22]=~_sv[1][6]; _sv[12][23]=~_sv[1][7]; \
  _sv[12][24]=~_sv[1][8]; _sv[12][25]=_sv[1][9]; _sv[12][26]=~_sv[1][10]; _sv[12][27]=~_sv[1][11]; _sv[12][28]=~_sv[1][12]; _sv[12][29]=~_sv[1][13]; _sv[12][30]=~_sv[1][14]; _sv[12][31]=~_sv[1][15]; \
  { uint32_t _cc; \
    _cc=(uint32_t)_sv[12][0]; _sv[11][0]=~(_cc); \
    AC0(_sv[11],_sv[12],1); AC1(_sv[11],_sv[12],2); AC0(_sv[11],_sv[12],3); AC0(_sv[11],_sv[12],4); AC1(_sv[11],_sv[12],5); AC1(_sv[11],_sv[12],6); \
    AC0(_sv[11],_sv[12],7); AC0(_sv[11],_sv[12],8); AC0(_sv[11],_sv[12],9); AC1(_sv[11],_sv[12],10); AC1(_sv[11],_sv[12],11); AC0(_sv[11],_sv[12],12); \
    AC1(_sv[11],_sv[12],13); AC1(_sv[11],_sv[12],14); AC1(_sv[11],_sv[12],15); AC0(_sv[11],_sv[12],16); AC1(_sv[11],_sv[12],17); AC0(_sv[11],_sv[12],18); \
    AC1(_sv[11],_sv[12],19); AC1(_sv[11],_sv[12],20); AC0(_sv[11],_sv[12],21); AC1(_sv[11],_sv[12],22); AC0(_sv[11],_sv[12],23); AC0(_sv[11],_sv[12],24); \
    AC1(_sv[11],_sv[12],25); AC1(_sv[11],_sv[12],26); AC0(_sv[11],_sv[12],27); AC1(_sv[11],_sv[12],28); AC0(_sv[11],_sv[12],29); AC0(_sv[11],_sv[12],30); \
    _sv[11][31]=~(((uint32_t)_sv[12][31])^_cc); \
  } \
  _sv[6][0]=_sv[11][12]; _sv[6][1]=~_sv[11][13]; _sv[6][2]=~_sv[11][14]; _sv[6][3]=~_sv[11][15]; _sv[6][4]=~_sv[11][16]; _sv[6][5]=~_sv[11][17]; _sv[6][6]=_sv[11][18]; _sv[6][7]=_sv[11][19]; \
  _sv[6][8]=_sv[11][20]; _sv[6][9]=~_sv[11][21]; _sv[6][10]=~_sv[11][22]; _sv[6][11]=_sv[11][23]; _sv[6][12]=_sv[11][24]; _sv[6][13]=~_sv[11][25]; _sv[6][14]=_sv[11][26]; _sv[6][15]=_sv[11][27]; \
  _sv[6][16]=_sv[11][28]; _sv[6][17]=~_sv[11][29]; _sv[6][18]=_sv[11][30]; _sv[6][19]=~_sv[11][31]; _sv[6][20]=_sv[11][0]; _sv[6][21]=_sv[11][1]; _sv[6][22]=~_sv[11][2]; _sv[6][23]=_sv[11][3]; \
  _sv[6][24]=_sv[11][4]; _sv[6][25]=~_sv[11][5]; _sv[6][26]=~_sv[11][6]; _sv[6][27]=_sv[11][7]; _sv[6][28]=~_sv[11][8]; _sv[6][29]=~_sv[11][9]; _sv[6][30]=_sv[11][10]; _sv[6][31]=_sv[11][11]; \
  ADD3_VR(_sv[1],0,_sv[6],0,(g_s+96)); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],8); \
  XOR_INP(_sv[6],0,_sv[11],0); \
  { uint32_t _cc; \
    _sv[2][0]=(uint32_t)(g_s + 128)[0]; _sv[2][1]=(uint32_t)(g_s + 128)[1]; _sv[2][2]=(uint32_t)(g_s + 128)[2]; _sv[2][3]=(uint32_t)(g_s + 128)[3]; _sv[2][4]=(uint32_t)(g_s + 128)[4]; _sv[2][5]=(uint32_t)(g_s + 128)[5]; _sv[2][6]=(uint32_t)(g_s + 128)[6]; _sv[2][7]=(uint32_t)(g_s + 128)[7]; _sv[2][8]=(uint32_t)(g_s + 128)[8]; _sv[2][9]=(uint32_t)(g_s + 128)[9]; _sv[2][10]=(uint32_t)(g_s + 128)[10]; _sv[2][11]=(uint32_t)(g_s + 128)[11]; _sv[2][12]=(uint32_t)(g_s + 128)[12]; _sv[2][13]=(uint32_t)(g_s + 128)[13]; _sv[2][14]=(uint32_t)(g_s + 128)[14]; _sv[2][15]=(uint32_t)(g_s + 128)[15]; _sv[2][16]=(uint32_t)(g_s + 128)[16]; _sv[2][17]=(uint32_t)(g_s + 128)[17]; _sv[2][18]=(uint32_t)(g_s + 128)[18]; _sv[2][19]=(uint32_t)(g_s + 128)[19]; _sv[2][20]=(uint32_t)(g_s + 128)[20]; _sv[2][21]=(uint32_t)(g_s + 128)[21]; _sv[2][22]=(uint32_t)(g_s + 128)[22]; _sv[2][23]=(uint32_t)(g_s + 128)[23]; _sv[2][24]=(uint32_t)(g_s + 128)[24]; _sv[2][25]=(uint32_t)(g_s + 128)[25]; _sv[2][26]=(uint32_t)(g_s + 128)[26]; _sv[2][27]=(uint32_t)(g_s + 128)[27]; _sv[2][28]=(uint32_t)(g_s + 128)[28]; \
    _cc=(uint32_t)(g_s + 128)[29]; _sv[2][29]=~(_cc); \
    AC0(_sv[2],(g_s + 128),30); \
    _sv[2][31]=~(((uint32_t)(g_s + 128)[31])^_cc); \
  } \
  _sv[13][0]=~_sv[2][16]; _sv[13][1]=_sv[2][17]; _sv[13][2]=~_sv[2][18]; _sv[13][3]=_sv[2][19]; _sv[13][4]=_sv[2][20]; _sv[13][5]=_sv[2][21]; _sv[13][6]=~_sv[2][22]; _sv[13][7]=_sv[2][23]; \
  _sv[13][8]=_sv[2][24]; _sv[13][9]=~_sv[2][25]; _sv[13][10]=_sv[2][26]; _sv[13][11]=_sv[2][27]; _sv[13][12]=~_sv[2][28]; _sv[13][13]=_sv[2][29]; _sv[13][14]=_sv[2][30]; _sv[13][15]=_sv[2][31]; \
  _sv[13][16]=~_sv[2][0]; _sv[13][17]=_sv[2][1]; _sv[13][18]=~_sv[2][2]; _sv[13][19]=_sv[2][3]; _sv[13][20]=_sv[2][4]; _sv[13][21]=_sv[2][5]; _sv[13][22]=_sv[2][6]; _sv[13][23]=_sv[2][7]; \
  _sv[13][24]=~_sv[2][8]; _sv[13][25]=_sv[2][9]; _sv[13][26]=~_sv[2][10]; _sv[13][27]=~_sv[2][11]; _sv[13][28]=_sv[2][12]; _sv[13][29]=~_sv[2][13]; _sv[13][30]=_sv[2][14]; _sv[13][31]=_sv[2][15]; \
  { uint32_t _cc; \
    _sv[8][0]=(uint32_t)_sv[13][0]; \
    _cc=(uint32_t)_sv[13][1]; _sv[8][1]=~(_cc); \
    AC0(_sv[8],_sv[13],2); AC1(_sv[8],_sv[13],3); AC0(_sv[8],_sv[13],4); AC0(_sv[8],_sv[13],5); AC1(_sv[8],_sv[13],6); AC1(_sv[8],_sv[13],7); \
    AC1(_sv[8],_sv[13],8); AC0(_sv[8],_sv[13],9); AC1(_sv[8],_sv[13],10); AC1(_sv[8],_sv[13],11); AC1(_sv[8],_sv[13],12); AC0(_sv[8],_sv[13],13); \
    AC1(_sv[8],_sv[13],14); AC0(_sv[8],_sv[13],15); AC0(_sv[8],_sv[13],16); AC1(_sv[8],_sv[13],17); AC0(_sv[8],_sv[13],18); AC0(_sv[8],_sv[13],19); \
    AC1(_sv[8],_sv[13],20); AC0(_sv[8],_sv[13],21); AC0(_sv[8],_sv[13],22); AC0(_sv[8],_sv[13],23); AC0(_sv[8],_sv[13],24); AC1(_sv[8],_sv[13],25); \
    AC0(_sv[8],_sv[13],26); AC0(_sv[8],_sv[13],27); AC1(_sv[8],_sv[13],28); AC1(_sv[8],_sv[13],29); AC0(_sv[8],_sv[13],30); \
    _sv[8][31]=~(((uint32_t)_sv[13][31])^_cc); \
  } \
  _sv[7][0]=~_sv[8][12]; _sv[7][1]=~_sv[8][13]; _sv[7][2]=~_sv[8][14]; _sv[7][3]=~_sv[8][15]; _sv[7][4]=~_sv[8][16]; _sv[7][5]=_sv[8][17]; _sv[7][6]=~_sv[8][18]; _sv[7][7]=_sv[8][19]; \
  _sv[7][8]=_sv[8][20]; _sv[7][9]=~_sv[8][21]; _sv[7][10]=~_sv[8][22]; _sv[7][11]=~_sv[8][23]; _sv[7][12]=_sv[8][24]; _sv[7][13]=_sv[8][25]; _sv[7][14]=_sv[8][26]; _sv[7][15]=_sv[8][27]; \
  _sv[7][16]=~_sv[8][28]; _sv[7][17]=_sv[8][29]; _sv[7][18]=~_sv[8][30]; _sv[7][19]=~_sv[8][31]; _sv[7][20]=_sv[8][0]; _sv[7][21]=~_sv[8][1]; _sv[7][22]=~_sv[8][2]; _sv[7][23]=~_sv[8][3]; \
  _sv[7][24]=_sv[8][4]; _sv[7][25]=~_sv[8][5]; _sv[7][26]=~_sv[8][6]; _sv[7][27]=_sv[8][7]; _sv[7][28]=_sv[8][8]; _sv[7][29]=~_sv[8][9]; _sv[7][30]=_sv[8][10]; _sv[7][31]=~_sv[8][11]; \
  ADD3_VR(_sv[2],0,_sv[7],0,(g_s+160)); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],8); \
  XOR_INP(_sv[7],0,_sv[8],0); \
  { uint32_t _cc; \
    _sv[3][0]=(uint32_t)(g_s + 192)[0]; _sv[3][1]=(uint32_t)(g_s + 192)[1]; _sv[3][2]=(uint32_t)(g_s + 192)[2]; _sv[3][3]=(uint32_t)(g_s + 192)[3]; _sv[3][4]=(uint32_t)(g_s + 192)[4]; _sv[3][5]=(uint32_t)(g_s + 192)[5]; _sv[3][6]=(uint32_t)(g_s + 192)[6]; _sv[3][7]=(uint32_t)(g_s + 192)[7]; _sv[3][8]=(uint32_t)(g_s + 192)[8]; _sv[3][9]=(uint32_t)(g_s + 192)[9]; _sv[3][10]=(uint32_t)(g_s + 192)[10]; _sv[3][11]=(uint32_t)(g_s + 192)[11]; \
    _cc=(uint32_t)(g_s + 192)[12]; _sv[3][12]=~(_cc); \
    AC1(_sv[3],(g_s + 192),13); AC1(_sv[3],(g_s + 192),14); AC0(_sv[3],(g_s + 192),15); AC1(_sv[3],(g_s + 192),16); AC0(_sv[3],(g_s + 192),17); AC0(_sv[3],(g_s + 192),18); \
    AC1(_sv[3],(g_s + 192),19); AC1(_sv[3],(g_s + 192),20); AC0(_sv[3],(g_s + 192),21); AC1(_sv[3],(g_s + 192),22); AC1(_sv[3],(g_s + 192),23); AC0(_sv[3],(g_s + 192),24); \
    AC0(_sv[3],(g_s + 192),25); AC0(_sv[3],(g_s + 192),26); AC0(_sv[3],(g_s + 192),27); AC0(_sv[3],(g_s + 192),28); AC0(_sv[3],(g_s + 192),29); AC1(_sv[3],(g_s + 192),30); \
    _sv[3][31]=~(((uint32_t)(g_s + 192)[31])^_cc); \
  } \
  _sv[14][0]=_sv[3][16]; _sv[14][1]=_sv[3][17]; _sv[14][2]=~_sv[3][18]; _sv[14][3]=~_sv[3][19]; _sv[14][4]=_sv[3][20]; _sv[14][5]=_sv[3][21]; _sv[14][6]=_sv[3][22]; _sv[14][7]=~_sv[3][23]; \
  _sv[14][8]=~_sv[3][24]; _sv[14][9]=_sv[3][25]; _sv[14][10]=~_sv[3][26]; _sv[14][11]=_sv[3][27]; _sv[14][12]=_sv[3][28]; _sv[14][13]=~_sv[3][29]; _sv[14][14]=~_sv[3][30]; _sv[14][15]=~_sv[3][31]; \
  _sv[14][16]=~_sv[3][0]; _sv[14][17]=~_sv[3][1]; _sv[14][18]=~_sv[3][2]; _sv[14][19]=~_sv[3][3]; _sv[14][20]=~_sv[3][4]; _sv[14][21]=~_sv[3][5]; _sv[14][22]=_sv[3][6]; _sv[14][23]=_sv[3][7]; \
  _sv[14][24]=_sv[3][8]; _sv[14][25]=~_sv[3][9]; _sv[14][26]=_sv[3][10]; _sv[14][27]=_sv[3][11]; _sv[14][28]=_sv[3][12]; _sv[14][29]=_sv[3][13]; _sv[14][30]=~_sv[3][14]; _sv[14][31]=_sv[3][15]; \
  { uint32_t _cc; \
    _sv[9][0]=(uint32_t)_sv[14][0]; _sv[9][1]=(uint32_t)_sv[14][1]; _sv[9][2]=(uint32_t)_sv[14][2]; \
    _cc=(uint32_t)_sv[14][3]; _sv[9][3]=~(_cc); \
    AC1(_sv[9],_sv[14],4); AC0(_sv[9],_sv[14],5); AC0(_sv[9],_sv[14],6); AC0(_sv[9],_sv[14],7); AC1(_sv[9],_sv[14],8); AC0(_sv[9],_sv[14],9); \
    AC1(_sv[9],_sv[14],10); AC0(_sv[9],_sv[14],11); AC1(_sv[9],_sv[14],12); AC1(_sv[9],_sv[14],13); AC0(_sv[9],_sv[14],14); AC1(_sv[9],_sv[14],15); \
    AC0(_sv[9],_sv[14],16); AC0(_sv[9],_sv[14],17); AC0(_sv[9],_sv[14],18); AC1(_sv[9],_sv[14],19); AC0(_sv[9],_sv[14],20); AC0(_sv[9],_sv[14],21); \
    AC0(_sv[9],_sv[14],22); AC0(_sv[9],_sv[14],23); AC0(_sv[9],_sv[14],24); AC0(_sv[9],_sv[14],25); AC0(_sv[9],_sv[14],26); AC0(_sv[9],_sv[14],27); \
    AC0(_sv[9],_sv[14],28); AC0(_sv[9],_sv[14],29); AC0(_sv[9],_sv[14],30); \
    _sv[9][31]=((uint32_t)_sv[14][31])^_cc; \
  } \
  _sv[4][0]=_sv[9][12]; _sv[4][1]=~_sv[9][13]; _sv[4][2]=~_sv[9][14]; _sv[4][3]=~_sv[9][15]; _sv[4][4]=_sv[9][16]; _sv[4][5]=~_sv[9][17]; _sv[4][6]=_sv[9][18]; _sv[4][7]=_sv[9][19]; \
  _sv[4][8]=_sv[9][20]; _sv[4][9]=_sv[9][21]; _sv[4][10]=_sv[9][22]; _sv[4][11]=_sv[9][23]; _sv[4][12]=_sv[9][24]; _sv[4][13]=_sv[9][25]; _sv[4][14]=_sv[9][26]; _sv[4][15]=~_sv[9][27]; \
  _sv[4][16]=_sv[9][28]; _sv[4][17]=~_sv[9][29]; _sv[4][18]=_sv[9][30]; _sv[4][19]=~_sv[9][31]; _sv[4][20]=_sv[9][0]; _sv[4][21]=_sv[9][1]; _sv[4][22]=~_sv[9][2]; _sv[4][23]=_sv[9][3]; \
  _sv[4][24]=~_sv[9][4]; _sv[4][25]=_sv[9][5]; _sv[4][26]=_sv[9][6]; _sv[4][27]=~_sv[9][7]; _sv[4][28]=_sv[9][8]; _sv[4][29]=~_sv[9][9]; _sv[4][30]=~_sv[9][10]; _sv[4][31]=_sv[9][11]; \
  ADD3_VR(_sv[3],0,_sv[4],0,(g_s+224)); \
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
  ADD3_VR(_sv[1],0,_sv[5],19,(g_s+64)); \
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
  ADD3_VR(_sv[3],0,_sv[7],19,(g_s+160)); \
  XOR_INP(_sv[15],24,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],0); \
  XOR_INP(_sv[7],19,_sv[11],0); \
  ADD3_153R(_sv[0],0,_sv[5],26,HA1,ID); \
  XOR_INP(_sv[15],0,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],16); \
  XOR_INP(_sv[5],26,_sv[10],0); \
  ADD3_VR(_sv[0],0,_sv[5],6,(g_s+96)); \
  XOR_INP(_sv[15],16,_sv[0],0); \
  ADD2_154R(_sv[10],0,_sv[15],24); \
  XOR_INP(_sv[5],6,_sv[10],0); \
  ADD3_VR(_sv[1],0,_sv[6],26,(g_s+128)); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],16); \
  XOR_INP(_sv[6],26,_sv[11],0); \
  ADD3_153R(_sv[1],0,_sv[6],6,HA1,ID); \
  XOR_INP(_sv[12],16,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],24); \
  XOR_INP(_sv[6],6,_sv[11],0); \
  ADD3_VR(_sv[2],0,_sv[7],26,(g_s+32)); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],16); \
  XOR_INP(_sv[7],26,_sv[8],0); \
  ADD3_VR(_sv[2],0,_sv[7],6,(g_s+192)); \
  XOR_INP(_sv[13],16,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],24); \
  XOR_INP(_sv[7],6,_sv[8],0); \
  ADD3_VR(_sv[3],0,_sv[4],26,(g_s+224)); \
  XOR_INP(_sv[14],0,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],16); \
  XOR_INP(_sv[4],26,_sv[9],0); \
  ADD3_VR(_sv[3],0,_sv[4],6,(g_s+0)); \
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
  ADD3_VR(_sv[1],0,_sv[5],13,(g_s+64)); \
  XOR_INP(_sv[13],24,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],8); \
  XOR_INP(_sv[5],13,_sv[9],0); \
  ADD3_VR(_sv[1],0,_sv[5],25,(g_s+128)); \
  XOR_INP(_sv[13],8,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],16); \
  XOR_INP(_sv[5],25,_sv[9],0); \
  ADD3_VR(_sv[2],0,_sv[6],13,(g_s+160)); \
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
  ADD3_VR(_sv[3],0,_sv[7],25,(g_s+192)); \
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
  ADD3_VR(_sv[1],0,_sv[6],0,(g_s+32)); \
  XOR_INP(_sv[12],16,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],0); \
  XOR_INP(_sv[6],0,_sv[11],0); \
  ADD3_153R(_sv[1],0,_sv[6],12,HA1,ID); \
  XOR_INP(_sv[12],0,_sv[1],0); \
  ADD2_154R(_sv[11],0,_sv[12],8); \
  XOR_INP(_sv[6],12,_sv[11],0); \
  ADD3_VR(_sv[2],0,_sv[7],0,(g_s+96)); \
  XOR_INP(_sv[13],16,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],0); \
  XOR_INP(_sv[7],0,_sv[8],0); \
  ADD3_VR(_sv[2],0,_sv[7],12,(g_s+224)); \
  XOR_INP(_sv[13],0,_sv[2],0); \
  ADD2_154R(_sv[8],0,_sv[13],8); \
  XOR_INP(_sv[7],12,_sv[8],0); \
  ADD3_VR(_sv[3],0,_sv[4],0,(g_s+0)); \
  XOR_INP(_sv[14],16,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],0); \
  XOR_INP(_sv[4],0,_sv[9],0); \
  ADD3_153R(_sv[3],0,_sv[4],12,HA1,ID); \
  XOR_INP(_sv[14],0,_sv[3],0); \
  ADD2_154R(_sv[9],0,_sv[14],8); \
  XOR_INP(_sv[4],12,_sv[9],0); \
  ADD3_VR(_sv[0],0,_sv[4],19,(g_s+64)); \
  XOR_INP(_sv[12],8,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],24); \
  XOR_INP(_sv[4],19,_sv[8],0); \
  ADD3_153R(_sv[0],0,_sv[4],31,HA1,INV); \
  XOR_INP(_sv[12],24,_sv[0],0); \
  ADD2_154R(_sv[8],0,_sv[12],0); \
  XOR_INP(_sv[4],31,_sv[8],0); \
  ADD3_VR(_sv[1],0,_sv[5],19,(g_s+128)); \
  XOR_INP(_sv[13],8,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],24); \
  XOR_INP(_sv[5],19,_sv[9],0); \
  ADD3_VR(_sv[1],0,_sv[5],31,(g_s+32)); \
  XOR_INP(_sv[13],24,_sv[1],0); \
  ADD2_154R(_sv[9],0,_sv[13],0); \
  XOR_INP(_sv[5],31,_sv[9],0); \
  ADD3_VR(_sv[2],0,_sv[6],19,(g_s+192)); \
  XOR_INP(_sv[14],8,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],24); \
  XOR_INP(_sv[6],19,_sv[10],0); \
  ADD3_153R(_sv[2],0,_sv[6],31,HA,ID); \
  XOR_INP(_sv[14],24,_sv[2],0); \
  ADD2_154R(_sv[10],0,_sv[14],0); \
  XOR_INP(_sv[6],31,_sv[10],0); \
  ADD3_VR(_sv[3],0,_sv[7],19,(g_s+160)); \
  XOR_INP(_sv[15],8,_sv[3],0); \
  ADD2_154R(_sv[11],0,_sv[15],24); \
  XOR_INP(_sv[7],19,_sv[11],0); \
  ADD3_VR(_sv[3],0,_sv[7],31,(g_s+224)); \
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
  ADD3_VR(_sv[1],0,_sv[6],6,(g_s+96)); \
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
  ADD3_VR(_sv[2],0,_sv[7],18,(g_s+0)); \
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

#define F_W32(x_, out_) do { \
  uint32_t _fv[16] = { \
    K_V0_W(0),K_V0_W(1),K_V0_W(2),K_V0_W(3),K_V0_W(4),K_V0_W(5),K_V0_W(6),K_V0_W(7), \
    K_V0_W(8),K_V0_W(9),K_V0_W(10),K_V0_W(11),K_V0_W(12),K_V0_W(13),K_V0_W(14),K_V0_W(15) \
  }; \
  uint32_t _fm[16] = { \
    K_MF_W(0),K_MF_W(1),K_MF_W(2),K_MF_W(3),K_MF_W(4),K_MF_W(5),K_MF_W(6),K_MF_W(7), \
    (uint32_t)(x_)[0],(uint32_t)((x_)[0]>>32),(uint32_t)(x_)[1],(uint32_t)((x_)[1]>>32), \
    (uint32_t)(x_)[2],(uint32_t)((x_)[2]>>32),(uint32_t)(x_)[3],(uint32_t)((x_)[3]>>32) \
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
  (out_)[0]=PACK64(_fv[0]^_fv[8],_fv[1]^_fv[9]);   (out_)[1]=PACK64(_fv[2]^_fv[10],_fv[3]^_fv[11]); \
  (out_)[2]=PACK64(_fv[4]^_fv[12],_fv[5]^_fv[13]); (out_)[3]=PACK64(_fv[6]^_fv[14],_fv[7]^_fv[15]); \
} while (0)

#define IS_DP_W64(y_) (((((uint32_t)(y_)[0]|(uint32_t)((y_)[0]>>32)|(uint32_t)(y_)[1]|((uint32_t)((y_)[1]>>32)&0x7FFFu))==0u) & ((((uint32_t)((y_)[1]>>32)>>15)&0xFFu)<DP_T)))
#define TAG47_W64(y_) ((((y_)[2] >> 32) & 0x7Fu) << 40 | (((y_)[2] & 0xFFFFFFFFULL) << 8) | (((y_)[1] >> 56) & 0xFFULL))
#define START_STATE_W64(s0_, tid_, x_) do { \
  (x_)[0]=(s0_)[0]^((uint64_t)(uint32_t)(tid_)); (x_)[1]=(s0_)[1]; (x_)[2]=(s0_)[2]; (x_)[3]=(s0_)[3]; \
} while (0)
#define U128_INC(lo_, hi_) do { uint64_t _nlo = (lo_) + 1ULL; (hi_) = (hi_) + (uint64_t)(_nlo == 0ULL); (lo_) = _nlo; } while (0)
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

static int walk_record_ckpts(const uint64_t s0[4], uint32_t tid, uint32_t base_slot,
                             uint64_t *len_lo, uint64_t *len_hi, uint64_t dp_out[4]) {
  uint64_t cur[4], nxt[4];
  START_STATE_W64(s0, tid, cur);
  g_ckpt[base_slot][0]=cur[0]; g_ckpt[base_slot][1]=cur[1]; g_ckpt[base_slot][2]=cur[2]; g_ckpt[base_slot][3]=cur[3];
  uint32_t ck_idx = 1u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL;
  uint64_t dep_lo = 0ULL, dep_hi = 0ULL;
  while (!U128_GE(ep_lo, ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
    for (uint32_t st = 1u; st <= 1073741824u; st++) {
      F_W32(cur, nxt);
      cur[0]=nxt[0]; cur[1]=nxt[1]; cur[2]=nxt[2]; cur[3]=nxt[3];
      if (IS_DP_W64(cur)) {
        uint64_t base_lo = ep_lo << 30;
        uint64_t base_hi = (ep_hi << 30) | (ep_lo >> 34);
        uint64_t slo = base_lo + (uint64_t)st;
        uint64_t shi = base_hi + (uint64_t)(slo < base_lo);
        *len_lo = slo; *len_hi = shi;
        dp_out[0]=cur[0]; dp_out[1]=cur[1]; dp_out[2]=cur[2]; dp_out[3]=cur[3];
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
  uint64_t nxt[4];
  while (!U128_GE(ilo, ihi, rlo, rhi)) {
    F_W32(out, nxt);
    out[0]=nxt[0]; out[1]=nxt[1]; out[2]=nxt[2]; out[3]=nxt[3];
    U128_INC(ilo, ihi);
  }
}

static int retrace_pair(const uint64_t s0[4], uint32_t tid_a, uint32_t tid_b) {
  uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
  uint64_t dpa[4], dpb[4];
  if (!walk_record_ckpts(s0, tid_a, 0u,   &la_lo, &la_hi, dpa)) return 0;
  if (!walk_record_ckpts(s0, tid_b, 256u, &lb_lo, &lb_hi, dpb)) return 0;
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
    F_W32(xa, na);
    F_W32(xb, nb);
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
                             uint32_t rem_steps, uint32_t *dp_cnt, uint32_t *next_tid, uint32_t *restarted) {
  if (*dp_cnt >= R_MAX || *next_tid >= MAX_TIDS) return 0;
  g_dp[(*dp_cnt)++] = (tag << 17) | (g_lane_tid[lane] & 0x1FFFFULL);
  *restarted |= (uint32_t)lbit;
  g_lane_tid[lane] = (uint64_t)(*next_tid);
  g_lane_ep_lo[lane] = 0ULL; g_lane_ep_hi[lane] = 0ULL;
  uint64_t xnew[4], xtmp[4];
  START_STATE_W64(s0, *next_tid, xnew);
  (*next_tid)++;
  for (uint32_t cs = 0u; cs < rem_steps; cs++) {
    F_W32(xnew, xtmp);
    xnew[0]=xtmp[0]; xnew[1]=xtmp[1]; xnew[2]=xtmp[2]; xnew[3]=xtmp[3];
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

int b3_r4_find_collision(void) {
  uint64_t s0[4];
  independent_uniform_random256(s0);
  for (uint32_t i = 0u; i < 256u; i++) g_s[i] = 0ULL;
  uint32_t next_tid = 0u;
  uint64_t lane_bit = 1ULL;
  for (uint32_t lane = 0u; lane < 32u; lane++) {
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
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  for (;;) {
    B3_STEP_K32();
    SAVE_SNAP(g_snap1);
    uint32_t h1 = ~((uint32_t)g_s[0]|(uint32_t)g_s[1]|(uint32_t)g_s[2]|(uint32_t)g_s[3]|(uint32_t)g_s[4]|(uint32_t)g_s[5]|(uint32_t)g_s[6]|(uint32_t)g_s[7]|(uint32_t)g_s[8]|(uint32_t)g_s[9]|(uint32_t)g_s[10]|(uint32_t)g_s[11]|(uint32_t)g_s[12]);
    B3_STEP_K32();
    uint32_t h2 = ~((uint32_t)g_s[0]|(uint32_t)g_s[1]|(uint32_t)g_s[2]|(uint32_t)g_s[3]|(uint32_t)g_s[4]|(uint32_t)g_s[5]|(uint32_t)g_s[6]|(uint32_t)g_s[7]|(uint32_t)g_s[8]|(uint32_t)g_s[9]|(uint32_t)g_s[10]|(uint32_t)g_s[11]|(uint32_t)g_s[12]);
    uint32_t h_any = h1|h2;
    uint32_t _nz;
    BOOL_OR32(h_any, _nz);
    uint32_t ep_flag = (uint32_t)(oh >> 63);
    oh <<= 1;
    uint32_t slow = (_nz | ep_flag) & 1u;
    if (slow != 0u) {
      if (h_any != 0u) {
        uint32_t restarted = 0u;
        uint32_t hu1 = h1;
        if (hu1 != 0u) {
          U128_INC(s2_lo, s2_hi);
          if (U128_GE(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) goto walk_done;
          uint32_t acc2 = (uint32_t)g_snap1[0]|(uint32_t)g_snap1[1]|(uint32_t)g_snap1[2]|(uint32_t)g_snap1[3]|(uint32_t)g_snap1[4]|(uint32_t)g_snap1[5]|(uint32_t)g_snap1[6]|(uint32_t)g_snap1[7]|(uint32_t)g_snap1[8]|(uint32_t)g_snap1[9];
          acc2 |= (uint32_t)g_snap1[10]|(uint32_t)g_snap1[11]|(uint32_t)g_snap1[12]|(uint32_t)g_snap1[13]|(uint32_t)g_snap1[14]|(uint32_t)g_snap1[15]|(uint32_t)g_snap1[16]|(uint32_t)g_snap1[17]|(uint32_t)g_snap1[18]|(uint32_t)g_snap1[19];
          acc2 |= (uint32_t)g_snap1[20]|(uint32_t)g_snap1[21]|(uint32_t)g_snap1[22]|(uint32_t)g_snap1[23]|(uint32_t)g_snap1[24]|(uint32_t)g_snap1[25]|(uint32_t)g_snap1[26]|(uint32_t)g_snap1[27]|(uint32_t)g_snap1[28]|(uint32_t)g_snap1[29];
          acc2 |= (uint32_t)g_snap1[30]|(uint32_t)g_snap1[31]|(uint32_t)g_snap1[32]|(uint32_t)g_snap1[33]|(uint32_t)g_snap1[34]|(uint32_t)g_snap1[35]|(uint32_t)g_snap1[36]|(uint32_t)g_snap1[37]|(uint32_t)g_snap1[38]|(uint32_t)g_snap1[39];
          acc2 |= (uint32_t)g_snap1[40]|(uint32_t)g_snap1[41]|(uint32_t)g_snap1[42]|(uint32_t)g_snap1[43]|(uint32_t)g_snap1[44]|(uint32_t)g_snap1[45]|(uint32_t)g_snap1[46]|(uint32_t)g_snap1[47]|(uint32_t)g_snap1[48]|(uint32_t)g_snap1[49];
          acc2 |= (uint32_t)g_snap1[50]|(uint32_t)g_snap1[51]|(uint32_t)g_snap1[52]|(uint32_t)g_snap1[53]|(uint32_t)g_snap1[54]|(uint32_t)g_snap1[55]|(uint32_t)g_snap1[56]|(uint32_t)g_snap1[57]|(uint32_t)g_snap1[58]|(uint32_t)g_snap1[59];
          acc2 |= (uint32_t)g_snap1[60]|(uint32_t)g_snap1[61]|(uint32_t)g_snap1[62]|(uint32_t)g_snap1[63]|(uint32_t)g_snap1[64]|(uint32_t)g_snap1[65]|(uint32_t)g_snap1[66]|(uint32_t)g_snap1[67]|(uint32_t)g_snap1[68]|(uint32_t)g_snap1[69];
          acc2 |= (uint32_t)g_snap1[70]|(uint32_t)g_snap1[71]|(uint32_t)g_snap1[72]|(uint32_t)g_snap1[73]|(uint32_t)g_snap1[74]|(uint32_t)g_snap1[75]|(uint32_t)g_snap1[76]|(uint32_t)g_snap1[77]|(uint32_t)g_snap1[78]|(uint32_t)g_snap1[79];
          acc2 |= (uint32_t)g_snap1[80]|(uint32_t)g_snap1[81]|(uint32_t)g_snap1[82]|(uint32_t)g_snap1[83]|(uint32_t)g_snap1[84]|(uint32_t)g_snap1[85]|(uint32_t)g_snap1[86]|(uint32_t)g_snap1[87]|(uint32_t)g_snap1[88]|(uint32_t)g_snap1[89];
          acc2 |= (uint32_t)g_snap1[90]|(uint32_t)g_snap1[91]|(uint32_t)g_snap1[92]|(uint32_t)g_snap1[93]|(uint32_t)g_snap1[94]|(uint32_t)g_snap1[95]|(uint32_t)g_snap1[96]|(uint32_t)g_snap1[97];
          uint32_t lt = ~(uint32_t)g_snap1[98];
          lt = (~(uint32_t)g_snap1[99]) & lt;
          lt = (~(uint32_t)g_snap1[100]) | lt;
          lt = (~(uint32_t)g_snap1[101]) & lt;
          lt = (~(uint32_t)g_snap1[102]) | lt;
          lt = (~(uint32_t)g_snap1[103]) | lt;
          lt = (~(uint32_t)g_snap1[104]) | lt;
          lt = (~(uint32_t)g_snap1[105]) & lt;
          uint32_t dp_mask = (~acc2) & lt & hu1;
          if (dp_mask != 0u) {
            uint64_t lbit = 1ULL;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if ((dp_mask & (uint32_t)lbit) != 0u) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 153u; tb >= 107u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_snap1[tb] & lbit) != 0ULL);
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
          uint32_t acc2 = (uint32_t)g_s[13]|(uint32_t)g_s[14]|(uint32_t)g_s[15]|(uint32_t)g_s[16]|(uint32_t)g_s[17]|(uint32_t)g_s[18]|(uint32_t)g_s[19]|(uint32_t)g_s[20]|(uint32_t)g_s[21]|(uint32_t)g_s[22];
          acc2 |= (uint32_t)g_s[23]|(uint32_t)g_s[24]|(uint32_t)g_s[25]|(uint32_t)g_s[26]|(uint32_t)g_s[27]|(uint32_t)g_s[28]|(uint32_t)g_s[29]|(uint32_t)g_s[30]|(uint32_t)g_s[31]|(uint32_t)g_s[32];
          acc2 |= (uint32_t)g_s[33]|(uint32_t)g_s[34]|(uint32_t)g_s[35]|(uint32_t)g_s[36]|(uint32_t)g_s[37]|(uint32_t)g_s[38]|(uint32_t)g_s[39]|(uint32_t)g_s[40]|(uint32_t)g_s[41]|(uint32_t)g_s[42];
          acc2 |= (uint32_t)g_s[43]|(uint32_t)g_s[44]|(uint32_t)g_s[45]|(uint32_t)g_s[46]|(uint32_t)g_s[47]|(uint32_t)g_s[48]|(uint32_t)g_s[49]|(uint32_t)g_s[50]|(uint32_t)g_s[51]|(uint32_t)g_s[52];
          acc2 |= (uint32_t)g_s[53]|(uint32_t)g_s[54]|(uint32_t)g_s[55]|(uint32_t)g_s[56]|(uint32_t)g_s[57]|(uint32_t)g_s[58]|(uint32_t)g_s[59]|(uint32_t)g_s[60]|(uint32_t)g_s[61]|(uint32_t)g_s[62];
          acc2 |= (uint32_t)g_s[63]|(uint32_t)g_s[64]|(uint32_t)g_s[65]|(uint32_t)g_s[66]|(uint32_t)g_s[67]|(uint32_t)g_s[68]|(uint32_t)g_s[69]|(uint32_t)g_s[70]|(uint32_t)g_s[71]|(uint32_t)g_s[72];
          acc2 |= (uint32_t)g_s[73]|(uint32_t)g_s[74]|(uint32_t)g_s[75]|(uint32_t)g_s[76]|(uint32_t)g_s[77]|(uint32_t)g_s[78]|(uint32_t)g_s[79]|(uint32_t)g_s[80]|(uint32_t)g_s[81]|(uint32_t)g_s[82];
          acc2 |= (uint32_t)g_s[83]|(uint32_t)g_s[84]|(uint32_t)g_s[85]|(uint32_t)g_s[86]|(uint32_t)g_s[87]|(uint32_t)g_s[88]|(uint32_t)g_s[89]|(uint32_t)g_s[90]|(uint32_t)g_s[91]|(uint32_t)g_s[92];
          acc2 |= (uint32_t)g_s[93]|(uint32_t)g_s[94]|(uint32_t)g_s[95]|(uint32_t)g_s[96]|(uint32_t)g_s[97]|(uint32_t)g_s[98]|(uint32_t)g_s[99]|(uint32_t)g_s[100]|(uint32_t)g_s[101]|(uint32_t)g_s[102];
          acc2 |= (uint32_t)g_s[103]|(uint32_t)g_s[104]|(uint32_t)g_s[105]|(uint32_t)g_s[106]|(uint32_t)g_s[107]|(uint32_t)g_s[108]|(uint32_t)g_s[109]|(uint32_t)g_s[110];
          uint32_t lt = ~(uint32_t)g_s[111];
          lt = (~(uint32_t)g_s[112]) & lt;
          lt = (~(uint32_t)g_s[113]) | lt;
          lt = (~(uint32_t)g_s[114]) & lt;
          lt = (~(uint32_t)g_s[115]) | lt;
          lt = (~(uint32_t)g_s[116]) | lt;
          lt = (~(uint32_t)g_s[117]) | lt;
          lt = (~(uint32_t)g_s[118]) & lt;
          uint32_t dp_mask = (~acc2) & lt & hu2;
          if (dp_mask != 0u) {
            uint64_t lbit = 1ULL;
            for (uint32_t lane = 0u; lane < 32u; lane++) {
              if ((dp_mask & (uint32_t)lbit) != 0u) {
                uint64_t tag = 0ULL;
                for (uint32_t tb = 166u; tb >= 120u; tb--) {
                  tag = (tag << 1) | (uint64_t)((g_s[tb] & lbit) != 0ULL);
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
          uint64_t lbit = 1ULL;
          for (uint32_t lane = 0u; lane < 32u; lane++) {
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
/* Deterministic freestanding ISO C99 Appendix B preprocessor for BLAKE3 r=4 (v22, pure M64 uint64_t).
 * Exhaustively scans ctr64 = 0 .. 68719476735 (PRE_N = 68719476736) over 4^8 M-prefixes
 * with B0 = [ctr_lo, ctr_hi, 0..0] to produce exact (B0_CTR_LO, B0_CTR_HI, M_FIXED[0..7], CV1[0..7]).
 * Pure uint64_t objects in M64[64336..65535] (ab=16), macro-inlined P_CCOST, zero libc, zero FP. */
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
typedef struct { uint64_t a, b, cc, i0, i1; } PreCol;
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
    PreCol opts[4][16];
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
          opts[col][idx].a = a2; opts[col][idx].b = b2; opts[col][idx].cc = cc;
          opts[col][idx].i0 = (uint64_t)i0; opts[col][idx].i1 = (uint64_t)i1; idx++;
        }
      }
    }
    if (min_c[0] + min_c[1] + min_c[2] + min_c[3] >= best) continue;
    for (uint32_t k0 = 0u; k0 < 16u; k0++) {
      uint64_t c0 = opts[0][k0].cc; if (c0 + min_c[1] + min_c[2] + min_c[3] >= best) continue;
      for (uint32_t k1 = 0u; k1 < 16u; k1++) {
        uint64_t cc1; P_CCOST(opts[0][k0].a + opts[1][k1].b, cc1);
        uint64_t w1 = c0 + cc1 + opts[1][k1].cc;
        if (w1 + min_c[2] + min_c[3] >= best) continue;
        for (uint32_t k2 = 0u; k2 < 16u; k2++) {
          uint64_t cc2; P_CCOST(opts[1][k1].a + opts[2][k2].b, cc2);
          uint64_t w2 = w1 + cc2 + opts[2][k2].cc;
          if (w2 + min_c[3] >= best) continue;
          for (uint32_t k3 = 0u; k3 < 16u; k3++) {
            uint64_t cc3, cc4;
            P_CCOST(opts[2][k2].a + opts[3][k3].b, cc3);
            P_CCOST(opts[3][k3].a + opts[0][k0].b, cc4);
            uint64_t tot = w2 + cc3 + opts[3][k3].cc + cc4;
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
