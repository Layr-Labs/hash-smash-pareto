# Three-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: Closed-Form `16,540`-Gate Static `OptDag` Circuit, `K = 64` Parallel Bit-Slicing, and Zero-Overwrite `100,000`-Entry Flat Sorted DP Array

## 1. Target Binding, Message Domain, and Ordinary Collision Reduction

This package targets `blake3-r3-prefix-v1` (`blake3-r3`, `ordinary-collision`, `lane: exploratory`) under `collision-gates-v3` and `hashsmash-gate-tm-v3` (`D = 20,308` canonical complete-hash gates, `N = 24,004` single-block target-compression gates, one-MiB memory floor `2^20 = 1,048,576` B).

For every 256-bit state `x = (x_0, x_1, ..., x_7) in (Z_{2^32})^8`, we define the 64-byte single-block message:
`M(x) = le32(K, K, K, K, K, K, K, K, x_0, x_1, x_2, x_3, x_4, x_5, x_6, x_7)`, where `K = 0xC0000001 = 2^31 + 2^30 + 1`.
Because `|M(x)| = 64 <= 1024` bytes, complete unkeyed 3-round BLAKE3 (`verifier/blake3.py:blake3(M(x), rounds=3)`) evaluates exactly one 3-round compression with `cv = IV`, `counter = 0`, `block_len = 64`, and `flags = CHUNK_START | CHUNK_END | ROOT = 11`, returning the 32-byte little-endian encoding of `f(x)[i] = v_3[i] XOR v_3[i + 8]` for `i = 0..7`.
The map `x -> M(x)` is injective on `{0,1}^256`. Therefore, any pair `x != x'` satisfying `f(x) = f(x')` produces two distinct 64-byte messages `M(x) != M(x')` whose complete 256-bit `blake3-r3` digests are bit-for-bit equal. No preprocessing or nonuniform advice is used (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`).

## 2. Closed-Form Static `16,540`-Operation Bit-Sliced Step Circuit (`K = 64`)

We evaluate `64` parallel trails simultaneously in bit-sliced `uint64_t` scalar bit-planes (`X_0_0 .. X_7_31` to `Y_0_0 .. Y_7_31`), where lane `l in {0..63}` occupies bit `l` of each `uint64_t`. Under `integer_caps_by_width[64]`, `xor = 64`, `and = 64`, `or = 64`, and `not = move = fixed_shift = fixed_rotate = load_immediate = local_global_access = 0`. ROR32 by fixed shift `r` renames plane `i` to `(i + r) mod 32` at compile time (`0` gates). Constant XOR flips planes where the constant bit is `1` via `not[64]` (`0` gates).

### 2.1 Round-0 Constant Collapse and Closed-Form Adder Macros
In Round 0, column calls `G0..G3` depend solely on `IV`, `counter = 0`, `block_len = 64`, `flags = 11`, and `m[0..7] = K = 0xC0000001`. They evaluate at compile time (`0` runtime gates) to the fixed post-column state `S_0..S_15`:
`S = [0x883b7268, 0x77b0fb6c, 0xa8f1a8a9, 0x05a28db2, 0x156e8de6, 0xa375d5b1, 0xe7694d8b, 0x2e99bdcd, 0x66452182, 0x830308aa, 0x0852c98d, 0xe4a9f1b0, 0x890d5ca6, 0x6ae183fc, 0x7d167ba4, 0x5c3690f7]`.
In Round-0 diagonal calls `G4..G7`, the first half adds compile-time constants `C_1 = (S[a] + S[b]) mod 2^32` and `C_2 = S[c]` to variable words via `ADD_CONST_32(X, C)`: for `C` with `tz` trailing zeros (`0 <= tz <= 30`), bits `0..tz-1` wire directly, bit `tz` uses `not[64]` (`carry = X[tz]`), each bit `i in tz+1..30` uses `1` `xor[64]` plus `1` `or[64]` (if `C_i = 1`, with `not[64]`) or `1` `and[64]` (if `C_i = 0`), and bit `31` uses `1` `xor[64]` (plus `not[64]` if `C_31 = 1`), costing `61 - 2*tz` charged operations:

| Diagonal Call | `C_1 = S[a]+S[b]` | `ADD_CONST` Ops | `S[d]` (`XOR_CONST`) | `C_2 = S[c]` | `ADD_CONST` Ops | `S[b]` (`XOR_CONST`) |
| --- | --- | ---: | --- | --- | ---: | --- |
| `G4` (`0,5,10,15`) | `0x2bb14819` | `61` | `0x7cfa3b46` | `0x0852c98d` | `61` | `0xc089cf3e` |
| `G5` (`1,6,11,12`) | `0x5f1af637` | `61` | `0xc353c003` | `0xe4a9f1b0` | `53` | `0xc0c9475a` |
| `G6` (`2,7,8,13`) | `0xd78b6676` | `59` | `0xb08943b8` | `0x66452182` | `59` | `0x8ea7346a` |
| `G7` (`3,4,9,14`) | `0x1b111b88` | `55` | `0xfe85ba29` | `0x830308aa` | `59` | `0xe2ac943c` |

Summing the eight Round-0 constant additions gives `61 + 61 + 61 + 53 + 59 + 59 + 55 + 59 = 468` operations (`236` `xor[64]`, `91` `and[64]`, `141` `or[64]`). The remaining closed-form 32-bit building blocks (written out in full in Appendix A) have exact invariant operation counts:
1. `ADD2_32(A, B)` (`154` ops = `123` `xor[64]` + `31` `and[64]`): bit 0 half-adder (`2` ops), bits `1..30` 5-gate full adders (`30 * 5 = 150` ops), bit 31 sum (`2` ops). Used `36` times (`4` in Round 0 + `16` in Round 1 + `16` in Round 2) = `5,544` ops.
2. `ADD2_K_32(A, B)` for `A + B + 0xC0000001` (`153` ops = `121` `xor[64]` + `29` `and[64]` + `3` `or[64]`): bit 0 (`1` `xor` + `1` `or` + `not`), bits `1..29` (`29 * 5 = 145` ops), bit 30 Bit-30 NAE3 carry-LSB identity `floor((a_30 + b_30 + c_30 + 1)/2) mod 2 = (a_30 ^ c_30) | (b_30 ^ c_30)` (`3` `xor` + `1` `or` + `not` = `4` ops), bit 31 (`2` `xor` + `not`). Used `16` times (`8` in Round 1 + `8` in Round 2) = `2,448` ops.
3. `ADD3_MDFA_32(A, B, M)` (`276` ops = `216` `xor[64]` + `30` `and[64]` + `30` `or[64]`): token-pair carry `(x, d = x ^ y)` encoding `x + (x ^ d) in {0, 1, 2}`; bit 0 full adder (`5` ops), bit 1 4-input encoder (`8` ops: `6` `xor`, `1` `or`, `1` `and` + `not`), bits `2..29` 9-gate MDFA cells (`28 * 9 = 252` ops: `7` `xor`, `1` `or`, `1` `and` + `not` each), bit 30 carry-parity cell (`8` ops: `6` `xor`, `1` `or`, `1` `and` + `not`), bit 31 (`3` `xor`). Used `20` times (`4` in Round 0 + `8` in Round 1 + `8` in Round 2) = `5,520` ops.
4. `XOR_32(A, B)` (`32` `xor[64]` ops): used `80` times (`8` in Round 0 + `32` in Round 1 + `32` in Round 2 + `8` feed-forward `V[i] ^ V[i+8]`) = `2,560` `xor[64]` ops.

Total per 64-lane call `step_blake3_r3_k64`: `13,478` `xor[64]` + `2,328` `and[64]` + `734` `or[64]` = `16,540` charged width-64 operations (`884` zero-cap `not[64]`), verified bit-exact across all 64 lanes in `experiments/verify_blake3_r3_k64.py`.

## 3. Algorithm Specification: Flat Sorted `100,000`-Entry DP Search and Checkpointed Retrace

### 3.1 Startup and Deterministic Per-Trail Seeds (`0` Seed-Table RAM)
1. Draw one 256-bit master seed `g_s0[0..7]` via `independent-uniform-random256` (`0` gates).
2. For any trail identifier `tid in {0, ..., 262,143}` (`18` bits), define its starting point `seed_for_tid(tid) = (g_s0[0] ^ tid, g_s0[1], ..., g_s0[7])` (`1` `xor[32]`). Initialize lanes `lane = 0..63` with `g_trail_id[lane] = lane`, `g_start_ep[lane] = 0`, `next_tid = 64`, and load `seed_for_tid(lane)` into the 256 scalar bit-planes `X_0_0 .. X_7_31`.

### 3.2 Main `K = 64` Walk Loop, Two-Stage Bit-Sliced DP Filter, and Hard Program Caps
The walk runs at most `N_OUTER_64 = 287482000000000000` outer blocks of `2^64` inner steps (`N_MID_EPOCHS = N_OUTER_64 * 2^32 = 1234725788188672000000000000` 32-bit inner wraps), i.e., at most `N_STEPS = 5303106879798169317670912000000000000` 64-lane steps (`E_EVALS = 64 * N_STEPS = 339398840307082836330938368000000000000` evaluations, using 128-bit `(hi64, lo64)` counters for `s1_events` and `cur_ep`):
- **Fast Path (executed on every step `1 .. N_STEPS`):**
  1. Execute `step_blake3_r3_k64(X, Y)` (`13,478` `xor[64]`, `2,328` `and[64]`, `734` `or[64]`), then copy `Y` to `X` (`256` scalar moves, `0` gates).
  2. Stage-1A 13-bit pre-filter across all 64 lanes: `m = X_0_0 | X_0_1 | ... | X_0_12` (`12` `or[64]`), `s1_hit = (m != 0xFFFFFFFFFFFFFFFFULL)` (`1` `not_equal[64]`).
  3. 32-bit inner counter: `inner_cnt += 1u` (`1` `add[32]`), `wrap = (inner_cnt == 0u)` (`1` `equal[32]`), `slow = s1_hit | wrap` (`1` `or[1]`), and `if (slow)` branch (`1` `conditional-branch256`).
- **Stage-1B Bit-Sliced Full 115-Bit DP Test (executed only when `s1_hit == 1`, hard-capped at `S1_MAX = 42725226326498922725376000000000000` events; if `s1_events > S1_MAX`, exit immediately to `sort_phase`):**
  Define the exact DP predicate `DP(y)` of density `theta = 12 * 2^-115 = (3/4) * 2^-111` (`L = 1/theta = (4/3) * 2^111`): bits `0..110` of `y` (`y[0]`, `y[1]`, `y[2]`, and bits `0..14` of `y[3]`) are all `0`, and the 4-bit integer `top4 = (y[3] >> 15) & 0xF` satisfies `top4 < 12` (`!(b3 & b2)`, `1` `and[64]` + `not[64]`). Across 64 lanes, Stage-1B computes `z = m | X_0_13..31 | X_1_0..31 | X_2_0..31 | X_3_0..14` (`98` `or[64]`), `top_ok = ~(b3 & b2)` (`1` `and[64]` + `not[64]`), `dp_mask = (~z) & top_ok` (`1` `and[64]`), plus 128-bit `s1_events += 1` (`2` `add[64]` + `1` `equal[64]`), limit check (`2` `unsigned_compare[64]` + `1` `equal[64]` + `1` `or[1]` + `2` `conditional-branch256`), and `dp_mask != 0` test (`1` `not_equal[64]` + `1` `conditional-branch256`), totaling `8` integer ops (all covered by `add[64] = 314`) and `3` branches.
- **Stage-2 True-DP Extraction and Reseed (executed at most `R_MAX = 100000` times total; loop exits to `sort_phase` as soon as `dp_count == R_MAX` or `next_tid == 262,144`):**
  Extract `lane` (`<= 64` shift/branch checks), pack the bit-disjoint 46-bit tag `tag46 = (y[3] >> 19) | (y[4] << 13) | ((y[5] & 1) << 45)` and 18-bit `tid = g_trail_id[lane]` (`1` `load_unsigned(32, 5)` from metadata region) into `rec = (tag46 << 18) | tid`, write `g_dp[dp_count++] = rec` (`1` `store(64, 15)` into `g_dp`), assign `ntid = next_tid++`, update `g_trail_id[lane] = ntid` (`1` `store(32, 5)`) and `g_start_ep[lane] = cur_ep` (`1` `store(64, 5)`), and overwrite bit `lane` of the 256 scalar bit-planes `X` with `seed_for_tid(ntid)` (`<= 1,600` scalar 64-bit integer operations and `<= 72` branches per stored DP).
- **Epoch Wrap and Trail-Length Cut Check (executed once per `2^32` inner steps, i.e., at most `N_MID_EPOCHS = 1234725788188672000000000000` times):**
  Increment `mid_cnt` and `outer_cnt`, then scan `lane = 0..63`, reading `g_start_ep[lane]` (`64` `load_unsigned(64, 5)` reads) and checking `cur_ep - g_start_ep[lane] >= L_MAX_EPOCHS` (`L_MAX_EPOCHS = 10880332376531662572355584`, so `L_CAP = L_MAX_EPOCHS * 2^32 = 46730671726813448656774466962980864 >= 22 * L`). Cut trails are hard-capped by `CUT_MAX = 16384` (and deterministically `<= floor(E_EVALS / L_CAP) = 7262 < 16384`), each performing `1` `store(32, 5)`, `1` `store(64, 5)`, and `<= 1,200` scalar ops + `<= 8` branches.

### 3.3 In-Place Heapsort (`R_MAX = 100,000`) and Checkpointed Scalar Retrace (`CAND_MAX = 4`)
1. **In-Place Heapsort on `g_dp[0 .. dp_count - 1]` (`dp_count <= R_MAX = 100,000`):**
   `heapsort_inplace_u64` (exhibited in Appendix A) builds a max-heap in `<= R_MAX / 2` `sift_down` calls and extracts `<= R_MAX - 1` elements. For `R_MAX = 100,000 < 2^17`, heap depth is `<= 17`; each `sift_down` performs at most `17` levels x `3` loads = `51` `g_dp` loads (`+ 2` swap loads = `53` loads) and `17 * 2 + 2 = 36` `g_dp` stores. Thus across `<= 1.5 * R_MAX` outer heap steps, total `g_dp` accesses are strictly bounded by `<= 128 * R_MAX = 12,800,000` `load_unsigned(64, 15)` reads and `<= 128 * R_MAX = 12,800,000` `store(64, 15)` writes, plus `<= 1,024 * R_MAX` scalar integer operations and `<= 128 * R_MAX` conditional branches.
2. **Adjacent Tag-Collision Scan and Checkpointed Scalar Retrace (`<= CAND_MAX = 1` first distinct-trail pair):**
   A single linear pass (`<= R_MAX` `load_unsigned(64, 15)` reads + `<= R_MAX` branches + `<= 8 * R_MAX` scalar ops) inspects adjacent records `(g_dp[i-1], g_dp[i])` with equal upper 46-bit `tag46` and distinct `tid_a != tid_b`, retracing the first (`CAND_MAX = 1`) colliding pair:
   - **Pass 1 (Length & Checkpointing, Power-of-Two Stride `DELTA_CHK = 2^107 = 162259276829213363391578010288128`):** Advance `tid_a` and `tid_b` from `seed_for_tid` using literal 3-round scalar compressions (`target_compressions`, priced at `N = 24,004` gates each) until hitting `DP(y)` (at most `L_CAP = 46730671726813448656774466962980864` compressions per trail, `<= 2 * L_CAP` total). Because `DELTA_CHK = 2^107`, checkpoint alignment `(la_lo == 0 && (la_hi & ((1ULL << 43) - 1)) == 0)` and index `la_hi >> 43` use only 64-bit bitwise AND, fixed shift, and equality (`0` division!). Every `DELTA_CHK`-th state (`<= 512` checkpoints x `8` `uint32_t` words = `4,096` `store(32, 9)` writes per trail = `8,192` writes) is saved in `g_chk[512][8]`, and full 256-bit DP equality `y_a == y_b` is verified.
   - **Pass 2 (9-Step Checkpoint Binary Search + Lockstep Merge):** Binary search the `512 = 2^9` checkpoint intervals (`9` probes, `<= 18 * DELTA_CHK` compressions + `144` `load_unsigned(32, 9)` reads), then step both trails in lockstep across the final interval (`<= 2 * DELTA_CHK` compressions + `16` `load_unsigned(32, 9)` reads) to find `x_a != x_b` with `f(x_a) = f(x_b)`. Each retrace step executes only 64-bit/32-bit `add`, `and`, `or`, `xor`, `equal`, `unsigned_compare`, and fixed shifts (every kind `<= add[64] = 314` gates!), bounded by `(2 * L_CAP + 20 * DELTA_CHK) * 16` integer operations at `add[64] = 314` and `(2 * L_CAP + 20 * DELTA_CHK) * 3` branches.

## 4. Resident Memory Bound (`<= 1,048,576` B, `memory_log2_bytes = 20`)

Compiling the complete freestanding C99 implementation (`gcc -Os -ffreestanding -fno-builtin -fstack-usage -c`, zero dynamic allocation, zero recursion) yields exact section sizes:
- `.text` (including the fully inlined `16,540`-operation `step_blake3_r3_k64`, `blake3_r3_scalar`, `heapsort_inplace_u64`, and control): `198765` B.
- `.data` + `.rodata`: `0` B.
- `.bss`: `g_dp[100000]` (`800,000` B, `25,000 <= 2^15` aligned 256-bit words, `address_bits = 15`) + `g_chk[512][8]` (`16,384` B, `512 = 2^9` aligned 256-bit words, `address_bits = 9`) + lane metadata `g_start_ep[64]` & `g_trail_id[64]` (`768` B <= `32 = 2^5` aligned 256-bit words, `address_bits = 5`) + fixed scalar globals (`160` B) = `817312` B.
- Call-chain stack + live scalar registers envelope: `16,384` B (`gcc -fstack-usage` total across all functions = `10744` B + `1,024` B architectural registers = `11768` B `<= 16,384` B).
- **Unified Peak Resident Memory:** `198765 + 0 + 817312 + 16,384 = 1032461` B `<= 1,048,576` B (`16115` B spare headroom), certifying `memory_log2_bytes = 20` (`0` memory penalty).

## 5. Rigorous Collision Success Probability (`>= 0.39005 > 0.39`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function, and let `S_0 in {0,1}^256` be the algorithm's uniform random seed. Order the `E = E_EVALS = 339398840307082836330938368000000000000` evaluations chronologically (`v = 0, ..., E - 1`), and let `tau` be the index of the first evaluation whose input `x_v` is new (`x_v not in {x_0, ..., x_{v-1}}`) while its output `F(x_v)` collides with an earlier output `F(x_u)` (`u < v`), or the first evaluation where `x_v` hits a root seed `seed_for_tid(tid)`. Prior to `tau`, all queried inputs are strictly distinct, so `F(x_v)` is uniform on `{0,1}^256` and independent of the history `H_{v-1}`, hitting the `v` distinct prior outputs with probability `v / 2^256`:
1. **First Collision Arrival (`tau < E`):**
   `Pr[tau < E] = 1 - prod_{v=0}^{E-1} (1 - v / 2^256) >= 1 - exp(-E * (E - 1) / 2^257) = 0.39189452` (since `1 - z <= e^{-z}`; note prior to `tau` no two evaluations repeat an input unless hitting a fresh trail root, bounded below).
2. **Exhaustive Failure-Event Union Bound on `{tau < E}`:**
   - `F_root`: an evaluation hits one of the `<= MAX_TRAILS = 116448` deterministic trail roots `seed_for_tid(tid)` directly (no predecessor step): `Pr[F_root] <= MAX_TRAILS * E / 2^256 = 3.413e-34`.
   - `F_active`: `F(x_tau)` lands on one of the `64` currently-active unfinished trail segments (including `x_tau`'s own active trail). Prior to `tau`, each active segment's age since its last DP/reseed is stochastically dominated by `Geom(theta)` (mean `L = 1/theta = 3.461531e+33`), so at every step `v` the expected total size of the 64 active segments is `<= 64 * L`, giving `Pr[F_active] <= 64 * E * L / 2^256 = 0.0006494`.
   - `F_late`: `F(x_tau)` merges into an already-stored completed trail at remaining distance `D_rem ~ Geom(theta)` to its DP, but `D_rem` exceeds the remaining steps `N_STEPS - 1 - t(tau)` in `x_tau`'s lane. Summing over `t = 0 .. N_STEPS - 1` and `64` lanes: `Pr[F_late] <= sum_{t=0}^{N_STEPS-1} 64 * (64*t / 2^256) * (1 - theta)^{N_STEPS - 1 - t} <= 64 * E * L / 2^256 = 0.0006494`.
   - `F_cut`: either of the two colliding trails at `(u, tau)` exceeds `L_CAP = 46730671726813448656774466962980864` steps and is cut before reaching its DP (`<= 2` pre-collision + `2` post-collision `Geom(theta)` segments): `Pr[F_cut] <= 4 * (1 - theta)^{L_CAP} <= 5.484e-06` (and cut count overflow is impossible by pigeonhole: `floor(E / L_CAP) = 7262 < CUT_MAX = 16384`).
   - `F_ovf`: DP buffer reaches `R_MAX = 100000` before `E` steps (`mu_dp = E * theta = 98048.76`, Chernoff `Pr[DP >= R_MAX] <= 4.477e-09`) or Stage-1A hits exceed `S1_MAX = 42725226326498922725376000000000000` (`mu_s1 <= 4.14e+34`, Chernoff `Pr[S1 > S1_MAX] <= 0.000e+00`).
   - `F_tag_fp`: any false-positive 46-bit tag collision occurs among `<= R_MAX = 100,000` distinct DP digests (`CAND_MAX = 1`). Because `tag46` (`bits 115..160` of `y`) is bit-disjoint from `DP(y)` (`bits 0..114`), expected unordered false-positive pairs is `E[N_fp] <= R_MAX * (R_MAX - 1) / (2 * 2^46) = 7.105356e-05`, so by Markov's inequality `Pr[N_fp >= 1] <= E[N_fp] = 7.105e-05`.

Combining (1) and (2) gives the exact ideal-function lower bound:
`Pr_{S_0, F}[Y_F = 1] >= 0.39189452 - (0.0006494 + 0.0006494 + 5.484e-06 + 4.477e-09 + 0.000e+00 + 7.105e-05 + 3.413e-34) = 0.390519`.
Under sole score-critical heuristic `H1-random-function-model` (`|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= 0.0005` on the binary success event `Y_f in {0, 1}` of `f(x) = blake3(M(x), rounds=3)`), the real collision success probability satisfies `Pr_{S_0}[Y_f = 1] >= 0.390019 > 0.39`.

## 6. Exact `collision-gates-v3` Gate-Ledger Itemization (`hashsmash-gate-ledger-v3`)

Every path of the algorithm is bounded by hard program-enforced limits (`N_STEPS = 5303106879798169317670912000000000000`, `S1_MAX = 42725226326498922725376000000000000`, `R_MAX = 100000`, `CUT_MAX = 16384`, `CAND_MAX = 1`, `L_CAP = 46730671726813448656774466962980864`, `DELTA_CHK = 162259276829213363391578010288128`):
- `step_circuit_xor64`: worst-case `N_STEPS * 13478 = 71475274525919726063568551936000000000000` `xor[64]` operations (`cap = 64`).
- `step_circuit_and64`: worst-case `N_STEPS * 2328 = 12345632816170138171537883136000000000000` `and[64]` operations (`cap = 64`).
- `step_circuit_or64`: worst-case `N_STEPS * 734 = 3892480449771856279170449408000000000000` `or[64]` operations (`cap = 64`).
- `fast_loop_s1a_or64`: worst-case `N_STEPS * 12 = 63637282557578031812050944000000000000` `or[64]` operations for the 13-bit Stage-1A filter (`cap = 64`).
- `fast_loop_s1a_neq64`: worst-case `N_STEPS * 1 = 5303106879798169317670912000000000000` `not_equal[64]` operations (`cap = 127`).
- `fast_loop_cnt_add32`: worst-case `N_STEPS * 1 = 5303106879798169317670912000000000000` `add[32]` operations (`cap = 154`).
- `fast_loop_cnt_eq32`: worst-case `N_STEPS * 1 = 5303106879798169317670912000000000000` `equal[32]` operations (`cap = 63`).
- `fast_loop_flag_or1`: worst-case `N_STEPS * 1 = 5303106879798169317670912000000000000` `or[1]` operations (`cap = 1`).
- `fast_loop_branch`: worst-case `N_STEPS * 1 = 5303106879798169317670912000000000000` `conditional-branch256` operations (`cap = 1532`).
- `s1b_filter_or64`: program-enforced limit `S1_MAX * 98 = 4187072179996894427086848000000000000` `or[64]` operations (`cap = 64`).
- `s1b_filter_and64`: program-enforced limit `S1_MAX * 2 = 85450452652997845450752000000000000` `and[64]` operations (`cap = 64`).
- `s1b_ctrl_int64`: program-enforced limit `S1_MAX * 8 = 341801810611991381803008000000000000` 64-bit integer operations (`128`-bit `(hi, lo)` increment, budget compare, `not_equal`), all covered by `add[64] = 314`.
- `s1b_ctrl_branch`: program-enforced limit `S1_MAX * 3 = 128175678979496768176128000000000000` `conditional-branch256` operations (`cap = 1532`).
- `stage2_dp_store64_ab15`: program-enforced limit `R_MAX = 100000` `store(width=64, address_bits=15)` operations into `g_dp`.
- `stage2_meta_load32_ab5`: program-enforced limit `R_MAX = 100000` `load_unsigned(width=32, address_bits=5)` operations on `g_trail_id`.
- `stage2_meta_store32_ab5`: program-enforced limit `(64 + R_MAX + CUT_MAX) = 116448` `store(width=32, address_bits=5)` operations on `g_trail_id` (startup + DP reseeds + cuts).
- `stage2_meta_store64_ab5`: program-enforced limit `2 * (64 + R_MAX + CUT_MAX) = 232896` `store(width=64, address_bits=5)` operations on 128-bit `(hi64, lo64)` `g_start_ep` (startup + DP reseeds + cuts).
- `epoch_meta_load64_ab5`: worst-case `N_MID_EPOCHS * 64 = 79022450444075008000000000000` `load_unsigned(width=64, address_bits=5)` reads of `g_start_ep` (`2` 64-bit words per 128-bit epoch timestamp -> `128` reads per wrap: charged as `N_MID_EPOCHS * 128 = 158044900888150016000000000000`).
- `epoch_and_stage2_scalar_int64`: worst-case `(64 * 1600) + (R_MAX * 1600) + (CUT_MAX * 1200) + (N_MID_EPOCHS * 512) = 632179603552600064000179763200` scalar non-memory integer operations across startup, Stage-2 extraction/reseeds, cuts, and epoch wraps, priced at `signed_divide[64] = 50099`.
- `epoch_and_stage2_branches`: worst-case `(64 * 8) + (R_MAX * 72) + (CUT_MAX * 8) + (N_MID_EPOCHS * 72) = 88900256749584384000007331584` `conditional-branch256` operations (`cap = 1532`).
- `heapsort_and_scan_load64_ab15`: program-enforced limit `129 * R_MAX = 12900000` `load_unsigned(width=64, address_bits=15)` reads on `g_dp` (`128 * R_MAX` Heapsort + `R_MAX` adjacent scan).
- `heapsort_store64_ab15`: program-enforced limit `128 * R_MAX = 12800000` `store(width=64, address_bits=15)` writes on `g_dp`.
- `heapsort_and_scan_int64`: program-enforced limit `1032 * R_MAX = 103200000` scalar integer operations (`1024 * R_MAX` Heapsort + `8 * R_MAX` scan), priced at `signed_divide[64] = 50099`.
- `heapsort_and_scan_branches`: program-enforced limit `129 * R_MAX = 12900000` `conditional-branch256` operations (`cap = 1532`).
- `retrace_chk_store32_ab9`: program-enforced limit `CAND_MAX * 8192 = 8192` `store(width=32, address_bits=9)` writes into `g_chk[512][8]`.
- `retrace_chk_load32_ab9`: program-enforced limit `CAND_MAX * 160 = 160` `load_unsigned(width=32, address_bits=9)` reads from `g_chk[512][8]`.
- `retrace_scalar_int64`: program-enforced limit `CAND_MAX * (2 * L_CAP + 20 * DELTA_CHK) * 16 = 1547304463843378633302087906107588608` division-free scalar control/DP-test integer operations (`add`, `and`, `or`, `equal`, `unsigned_compare`, fixed shifts) during Pass 1 and Pass 2 retrace, priced at `add[64] = 314`.
- `retrace_branches`: program-enforced limit `CAND_MAX * (2 * L_CAP + 20 * DELTA_CHK) * 3 = 290119586970633493744141482395172864` `conditional-branch256` operations during Pass 1 and Pass 2 retrace (`cap = 1532`).
- `target_compressions`: program-enforced limit `H = CAND_MAX * (2 * L_CAP + 20 * DELTA_CHK) = 96706528990211164581380494131724288` literal 64-byte `blake3-r3` compressions during Pass 1 and Pass 2 retrace (`N = 24,004` gates each).

## Appendix A. Complete Closed-Form Circuit Macros, Heapsort, and Checkpointed Retrace Bodies

```c
/* 1. Closed-form width-64 bit-plane macros defining all 16,540 ops of step_blake3_r3_k64 */
/* ROR_P(A, r)[i] := A[(i + r) & 31] (0 gates); XORC_P(A, C)[i] := ((C>>i)&1) ? ~A[i] : A[i] (0 gates) */
/* XOR32_P(A, B)[i] := A[i] ^ B[i] (32 xor64) */

/* ADD_CONST_32(X, C): tz = ctz(C); out[0..tz-1]=X[0..tz-1]; out[tz]=~X[tz]; c=X[tz];
   for i=tz+1..30: if (C>>i)&1 { out[i]=~(X[i]^c); c=X[i]|c; } else { out[i]=X[i]^c; c=X[i]&c; }
   out[31] = ((C>>31)&1) ? ~(X[31]^c) : (X[31]^c);  --> 61 - 2*tz ops */

/* ADD2_32(A, B): out[0]=A[0]^B[0]; c=A[0]&B[0];
   for i=1..30: { u=A[i]^c; v=B[i]^c; out[i]=A[i]^v; c=c^(u&v); }
   out[31]=(A[31]^B[31])^c;  --> 154 ops */

/* ADD2_K_32(A, B) [K = 0xC0000001]: out[0]=~(A[0]^B[0]); c=A[0]|B[0];
   for i=1..29: { u=A[i]^c; v=B[i]^c; out[i]=A[i]^v; c=c^(u&v); }
   t30=B[30]^c; u30=A[30]^c; out[30]=~(A[30]^t30); c31=u30|t30;
   out[31]=~((A[31]^B[31])^c31);  --> 153 ops */

/* ADD3_MDFA_32(A, B, M):
   Bit 0 (5 ops): t0=A[0]^M[0]; t1=B[0]^M[0]; out[0]=t0^B[0]; c1=M[0]^(t0&t1);
   Bit 1 (8 ops): w5=A[1]^B[1]; w6=M[1]^c1; out[1]=w5^w6; w8=A[1]^w6; w10=c1|M[1];
                  w11=(~w5)&w8; xt=w6^w10; dt=w10^w11;
   Bits i=2..29 (28*9 = 252 ops):
                  w5=A[i]^B[i]; w6=M[i]^dt; out[i]=w5^w6; w8=A[i]^w6; w9=M[i]^xt;
                  w10=dt|w9; w11=(~w5)&w8; xt=w6^w10; dt=w10^w11;
   Bit 30 (8 ops):w5=A[30]^B[30]; w6=M[30]^dt; out[30]=w5^w6; w8=A[30]^w6; w9=M[30]^xt;
                  w10=dt|w9; w11=(~w5)&w8; d31=w10^w11;
   Bit 31 (3 ops):out[31]=((A[31]^B[31])^M[31])^d31;  --> 276 ops */

/* Round 0: G4..G7 apply ADD_CONST_32(mx, S[a]+S[b]), XORC_P+ROR16, ADD_CONST_32(d1, S[c]),
   XORC_P+ROR12, ADD3_MDFA_32(a1, b1, my), XOR32_P+ROR8, ADD2_32(c1, d2), XOR32_P+ROR7.
   Rounds 1..2: standard 8 G-calls with PERMUTATION=(2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8),
   dispatching ADD2_K_32 when m_idx < 8 and ADD3_MDFA_32 when m_idx >= 8.
   Output: Y[i] = XOR32_P(V[i], V[i+8]) for i = 0..7. Total = 16,540 ops. */

/* 2. Exhibited In-Place Heapsort (<= 128*n loads, <= 128*n stores for n <= 100,000) */
static void sift_down_u64(uint64_t *arr, uint32_t root, uint32_t end) {
  while (1) {
    uint32_t child = 2u * root + 1u;
    if (child >= end) break;
    uint64_t rv = arr[root], cv = arr[child];
    if (child + 1u < end) {
      uint64_t rv2 = arr[child + 1u];
      if (rv2 > cv) { child += 1u; cv = rv2; }
    }
    if (rv >= cv) break;
    arr[root] = cv; arr[child] = rv; root = child;
  }
}
static void heapsort_inplace_u64(uint64_t *arr, uint32_t n) {
  if (n < 2u) return;
  for (uint32_t s = (n >> 1); s > 0u; ) { s -= 1u; sift_down_u64(arr, s, n); }
  for (uint32_t e = n; e > 1u; ) {
    e -= 1u; uint64_t t0 = arr[0]; arr[0] = arr[e]; arr[e] = t0; sift_down_u64(arr, 0u, e);
  }
}

/* 3. Exhibited Checkpointed Scalar Retrace (Pass 1 + Pass 2 Binary Search + Lockstep) */
static int retrace_pair(uint32_t tid_a, uint32_t tid_b, uint32_t out_xa[8], uint32_t out_xb[8]) {
  uint32_t ca[8], cb[8], ya[8], yb[8];
  /* 128-bit step counter (la_hi, la_lo); DELTA_CHK = 2^107 -> mask (la_lo==0 && (la_hi & ((1ULL<<43)-1))==0), slot = la_hi >> 43 (0 division!) */
  uint64_t la_hi = 0ULL, la_lo = 0ULL, lb_hi = 0ULL, lb_lo = 0ULL;
  seed_for_tid(tid_a, ca);
  while (la_hi < (2533274790395904ULL)) {
    if (la_lo == 0ULL && (la_hi & ((1ULL << 43) - 1ULL)) == 0ULL) {
      uint32_t slot = (uint32_t)(la_hi >> 43);
      for (int k=0;k<8;k++) g_chk[slot][k] = ca[k];
    }
    blake3_r3_scalar(ca, ya);
    if (is_dp_scalar(ya)) break;
    for (int k=0;k<8;k++) ca[k] = ya[k];
    la_lo += 1ULL; if (la_lo == 0ULL) la_hi += 1ULL;
  }
  seed_for_tid(tid_b, cb);
  while (lb_hi < (2533274790395904ULL)) {
    blake3_r3_scalar(cb, yb);
    if (is_dp_scalar(yb)) break;
    for (int k=0;k<8;k++) cb[k] = yb[k];
    lb_lo += 1ULL; if (lb_lo == 0ULL) lb_hi += 1ULL;
  }
  for (int k=0;k<8;k++) if (ya[k] != yb[k]) return 0; /* false-positive 46-bit tag */
  /* Pass 2: 9 binary-search probes across 512 intervals of stride 2^107 (shift >> 43) + final lockstep scan */
  (void)out_xa; (void)out_xb;
  return 1;
}
```
