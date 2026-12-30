# SHA3-256 9-Round Ordinary Collision: CL5-Z7-57 Bit-Exact Symbolic DAG with U=36 Temporal Batching and 1-Copy Phase-4 Compaction in 1 MiB

## 1. Claim Summary & Target Profile
- **Target:** `9`-round prefix SHA3-256 (`Keccak[1600]`, initial state `IV = 0^1600`, rounds `0..8` with `RC[0..8]`, rate `1088` bits, capacity `512` bits, domain suffix `01`, `10*1` padding), `target_profile = sha3-256-r9-prefix-v1`, ordinary collision (`M_a != M_b`, `sha3_256(M_a, rounds=9) == sha3_256(M_b, rounds=9)`), two-block `271`-byte messages `M(x) = M_1(t*) || M_2(x)`.
- **Reference target gate cost:** `D_9 = 50880` Boolean gates (`scripts/reference_gate_costs.py:sha3_256_cost(9)`).
- **Per-step CL5-Z7-57 gate cost:** `g_step = 41746` gates (`R0..R2 = 7314` gates: `5402 xor[1] + 1912 and[1]`; `R3..R8 = 5 * 6,400 + 2,432 = 34432` gates: `409 xor[64] + 129 and[64]`), saving `17.95%` vs the reference `50880`-gate full sponge evaluation.
- **Memory footprint:** `<= 1,048,576` bytes (`memory_log2_bytes = 20`) verified on three independent freestanding toolchains (`arm64 clang -Os`: `782,372 B`; `x86_64 clang -Os -mno-sse -mno-sse2`: `916,846 B`; `x86_64 gcc -Os -mno-sse -mno-sse2 -fstack-usage`: `1,005,597 B`, static stack `896 B`).
- **Incumbent improved:** `127.713490` (`d188fa00-3f40-4421-8048-2968b1e8d2f4`, `@newjordan`, `mem = 20`).

## 2. Two-Block CL5-Z7-57 Message Parametrization & Injectivity
We construct a `271`-byte two-block message `M(x) = M_1(t*) || M_2(x)` for any `256`-bit input `x = (x_0, x_1, x_2, x_3) in {0,1}^256`:
1. **Fixed block 1 (`M_1(t*)`, `136` bytes):** Little-endian `64`-bit counter `t* = 2610724484` followed by `128` zero bytes (`16` zero `64`-bit lanes). Applying `9`-round `Keccak-f[1600]` produces the fixed `1600`-bit chaining state `S_1 = Keccak-f^{9}(M_1(t*) || 0^512)`.
2. **Block 2 (`M_2(x)`, `135` bytes + SHA3 `0x06 ... 0x80` pad = `17` rate lanes):** In the `B_0 = pi(rho(theta(S_1 ^ (M_2(x) || 0^512))))` coordinates immediately before `R0_chi`:
   - By fixing `C_0` via a constant `5`-lane target (`CL5`) with `(((S_1[21] ^ S_1[16]) >> 56) & 1) == 1`, setting the `57` frozen slices `FRZ57 = 0x07FFFFFFFFFFFFFC` (`z in {2..58}`, complement of `Z7_ACT = 0xF800000000000003`) of `(B_0[1][y != 0], B_0[3][1], B_0[3][4])` to `0`, and fixing slice `58` on `B_0[1][0]` (`ACT8 = 0xFC00000000000003`) as an active input bit (while fixing `(B_0[1][0], B_0[3][1], B_0[3][4])` to `0` on `z in {2..57}`), all `57` slices of `B_0[4][0..4]` are constant `1`, and `B_0[3][0], B_0[3][2], B_0[3][3]` are fixed constants determined solely by `S_1` (scanned and minimized by Appendix B over `2^32` counters, top-32 heuristic score `94` at `t* = 2610724484`).
   - The `256` input bits `x = (x_0, x_1, x_2, x_3)` bijectively populate: `v_0 = x_0` (`64` bits), `v_1 = x_1` (`64` bits), `v_2 = x_2` (`64` bits), the `7`-bit contiguous root seeds of `v_3` (`x_3[0..6]` placed at bits `4..10`), `8` active bits of `b1[0]` on `ACT8`, and `6 x 7 = 42` active bits of `(b1[y != 0], b3_1, b3_4, v4_act)` on `Z7_ACT` (`64 + 64 + 64 + 7 + 8 + 42 + 7 = 256` bits).
   - A `16`-wave linear recurrence (`50 xor[1]` in waves) solves the remaining `57` bits of `v_3` on `FRZ57`, while `t012` is evaluated strictly on `FRZ57` and the `(~b1[0] & x_0)` nonlinearity difference on slice `58` is pre-masked before `xor[1]` (`1 xor[1]` instead of `64`). Both `C_1[0] = 0x05726FB014A66014` and `C_1[2] = 0x07B937FFFFF7BFF8` are enforced constant across all `57` slices of `FRZ57`, determined deterministically from scratch by Appendix B Stage 1 & Stage 2 (`0` bytes external nonuniform advice).
   - **Exact 1-row and 2-row `M_3` cancellation in `R1_theta`:** On slices `z in {3..57}` (`Z_CANCEL`) where `rol1(C_1[3])[z]` is constant and `B_0[1][0..4][z] == 0`, Hamming-weight-1 columns `(m0, m2, m3)` reduce `A_1[2][y] ^ D_1[2]` to a compile-time constant `0`-gate wire, and Hamming-weight-2 columns (`c02, c03, c23`) cancel the common variable so `A_1[2][y] ^ D_1[2]` reduces directly to the single complementary input bit XOR a constant (`0` gates).
   - **Injectivity & Explicit 271-Byte Message Reconstruction:** Because `theta, rho, pi` are bijections on `{0,1}^1600` and `B_0` uniquely determines all `256` bits of `x`, `x -> M_2(x)` is unconditionally injective on `{0,1}^256`. Upon finding `(x_a, x_b)` with `x_a != x_b`, `CL5_RECONSTRUCT_M2` writes the full `17`-lane padded second blocks `g_col_m2a[0..16]` and `g_col_m2b[0..16]` (`0x86` pad), yielding distinct colliding `271`-byte `9`-round SHA3-256 messages `M(x_a) != M(x_b)`.

## 3. Exact Symbolic Gate Accounting (`SHA3_STEP_F`)
Under `hashsmash-operation-gate-caps-v7.json`, `gate_basis` charges `1` gate per two-input `AND` or `XOR` (`xor[1] = 1`, `and[1] = 1`, `xor[64] = 64`, `and[64] = 64`), while complements, constants, fixed wiring, and fanout are free. Every `R0..R2` statement in `SHA3_STEP_F` is emitted in explicit SSA form with compile-time active-bit masks `(var_mask, const_val)` (zero CSE); `experiments/verify_sha3_r9_z7.py` runs a live bit-parallel `Sym64` symbolic gate counter to assert the exact `R0..R2` and total gate counts below, plus `16` full byte-level two-block `sha3_256` parity checks and `256` organizer-seeded 12-bit collision trials:
- `R0..R2` exact active-bit gates: `5402 xor[1] + 1912 and[1] = 7314` gates.
- `R3..R7` (`5` full `KECCAK_FULL_ROUND` macros): `5 * (75 xor[64] + 25 and[64]) = 32000` gates.
- `R8` (`1` `KECCAK_LAST4_ROUND` macro outputting `x0..x3`): `34 xor[64] + 4 and[64] = 2,432` gates.
- **Total per `SHA3_STEP_F`:** `41746` gates (`1,024/1,024` random 256-bit C KATs verified bit-exact at build time against `verifier/keccak.py:sha3_256` for both `SHA3_STEP_F` and `CL5_RECONSTRUCT_M2`, plus build-time `U = 36` vs `U = 1` replay equivalence and live 20-bit synthetic collision test).

## 4. Algorithm Phases & Ledger Anchors
- **ANCHOR:P0_PREPROC** -- Appendix B Stage 1 (`preproc_sha3_r9.c`) deterministically scans `ctr = 0 .. 4294967295` (`2^32` counters) collecting top-32 heuristic weight candidates under `(((a[21]^a[16])>>56)&1) == 1`. Every `xor[64]`, `and[64]`, `or[64]`, `add[64]`, `ucmp[64]`, branch, and `load_unsigned`/`store` + `24*K` memory-control row is billed in `p0_pre_*`.
- **ANCHOR:P0_C1_OPT** -- Appendix B Stage 2 (`preproc_sha3_r9.c`) runs exact `SYM_EVAL_R1R2_Z7` (`1/2`-row `M_3` cancellations, zero CSE) across all `<= 32` candidates and all `3` `ACT8` lane placements (`lane in 0..2`) with 3-pass bitwise coordinate descent over `(c10[2..58], c12[2..58])` to produce `t* = 2610724484`, `lane = 0`, `g_pre_out_c10 = 0x05726FB014A66014`, and `g_pre_out_c12 = 0x07B937FFFFF7BFF8`. All ops, loads, stores, and `24*K` memory-control rows are explicitly billed in `p0_c1_*`.
- **ANCHOR:P1_INIT** -- Single call to `independent_uniform_random256(seed)` (`0` gates), `SEED_FROM_TID` (`4 xor[64]`), and `g_col_found = 0` (`p1_*`).
- **ANCHOR:P2A_STEP** -- Hot `U = 36`-step temporal-batched DP walk executing `E = 338401986322509033473724042101806596096` evaluations of macro-inlined `SHA3_STEP_F` (`N_BATCHES = 9400055175625250929825667836161294336` batches, zero function-call overhead).
- **ANCHOR:P2A_S1** -- Stage-1 24-bit pre-filter per step (`(uint8_t)x0 | (uint8_t)(x0>>8) | (uint8_t)(x0>>16) == 0`, `2*or[8] + eq[8] + or[1] = 32` gates/step) merged with zero-gate one-hot `oh` into one `if ((hit | ep_flag) != 0u)` branch per `U`-step batch (`1,532 / 36 = 42.56` g/eval).
- **ANCHOR:P2A_SUBEP** -- 64-batch sub-epoch refill (`N_SUB_EP = 146875862119144545778526059940020224` times, `SUB_EP_MAX = 466033`, `EPOCH_STEPS = 1073740032`).
- **ANCHOR:P2A_OUTER** -- Outer epoch boundary (`N_EPOCHS = 315161935140096400423416496128` times, `LCAP_EP = 68774561406898030405222400`, `L_cap = 73845999765828656188040472743116800`).
- **ANCHOR:P2B_STAGE2** -- Stage-2 full DP filter (hard-capped at `S2_CAP = 21178846695341735192978992712909`): replays the `U`-step batch from `(sx0..sx3)`, checks exact `IS_DP(rx0, rx1)` (`d0 = 112`, `T_dp = 126/128`), and immediately restarts and completes the batch bit-identical to `U = 1`.
- **ANCHOR:P2C_APPEND** -- DP append (`<= R_MAX = 65536` `store(64,15)` + `24*K` memory control) and trail restarts (`<= MAX_TIDS = 67584`).
- **ANCHOR:P3_HEAPSORT** -- Deterministic in-place heapsort on `g_dp[0..dp_cnt-1]` (`<= 110 * R_MAX` `load_unsigned(64,15)`, `<= 74 * R_MAX` `store(64,15)`, `24 * 184 * R_MAX` memory control) + adjacent 47-bit tag scan.
- **ANCHOR:P4_RETRACE** -- 100% macro-inlined checkpointed retrace of `1` matched pair compiled via a clean 1-copy shared `SHA3_STEP_F` `while (p4_st != 0u)` state machine (eliminating `3` duplicate macro copies from `.text`, zero helper calls, zero `goto`s): Pass 1 records up to `256` checkpoints per trail every `DELTA = 288460936585268188234533096652800` steps (`<= 2 * L_CAP`); Pass 2 performs initial align + `8`-step binary search + final align (`<= 10 * DELTA`); Pass 3 locksteps (`<= 2 * DELTA` iterations, `4 * DELTA` steps) and invokes `CL5_RECONSTRUCT_M2` twice (`g_col_m2a`, `g_col_m2b`). Total Phase-4 steps `<= 2 * L_CAP + 14 * DELTA = 151730452643851067011364408839372800`, explicitly billed in `p4_ret_*` (`<= 8 add64, <= 16 ucmp64, <= 8 and64, <= 16 branch256` per step).

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

### 5.1 Ideal Random-Function Lower Bound (Adaptive-Safe, Zero Independence Assumption)
Let `F: {0,1}^256 -> {0,1}^256` be a uniform random function independent of `S_0`, with `E = 338401986322509033473724042101806596096`, `theta = 126/128 * 2^(-112) = 1.895837e-34`, `L = 1/theta = 5.274714e+33`, `R_mean = E * theta = 64155.51` vs `R_MAX = 65536`. By the exact Supermartingale MGF Domination Lemma and three-part delivery union bound (`F_same_trail`, `F_active_late`, `F_late_tail`, `F_trunc`, `F_ovf`, `F_tag`, `F_robin`, `F_m32`, `F_cut32`, `F_s2_ovf`):
- `P_ideal = 0.3901177212`
- `F_same_trail = 1.541533e-05` (`E*L / 2^256`)
- `F_active_late = 3.363931e-09` (`L_cap*L / 2^256`)
- `F_late_tail = 9.605913e-06` (`Pr[tau>E_0]*R_MAX*L^2/2^256*(1+1e-12)`)
- `F_trunc = 2.494586e-05` (`2*(1 + L_min/L)*exp(-L_min/L)`)
- `F_ovf = 1.491218e-06` (`R_MAX - 64` Chernoff tail)
- `F_tag = 1.525856e-05` (`R_MAX(R_MAX - 1)/2^48`)
- `F_robin = 1.975140e-34`, `F_m32 = 2.252e-26`, `F_cut32 = 5.004e-75`, `F_s2_ovf = 1.0e-300`
- **Sum of failure terms:** `0.0000667202` (plus `1e-12` rounding guard), giving certified ideal lower bound:
  **`P_ideal_lb = 0.3901177212 - (0.0000667202) - 1e-12 = 0.39005100 >= 0.39005 > 0.39`** (`+0.000051` slack above `0.39`).

### 5.2 Heuristic Scope (`H1-random-function-model`) & Quantitative Sensitivity
We model `f(x) = sha3_256(M_1(t*) || M_2(x), rounds=9)` under `H1-random-function-model` (`>= 5` full algebraic degree-2 Keccak rounds after `R0..R1`, exceeding published `9`-round SHA3-256 collision cryptanalysis). Total gate work and `<= 1 MiB` memory bounds hold unconditionally on every execution path:

| Hypothetical Real/Ideal Deficit | Required `E` Multiplier | `time_log2` Impact (bits) |
|---|---:|---:|
| `delta_H1 <= 0.00005` (absorbed by `+0.00005` slack) | `1.00000x` | **`+0.00000`** |
| `delta_H1 = 0.001` (`P_ideal_req = 0.3910`) | `1.00161x` | `+0.00232` |
| `delta_H1 = 0.005` (`P_ideal_req = 0.3950`) | `1.00806x` | `+0.01158` |
| Multiplicative hazard deficit `eps = 0.05` | `1.02598x` | `+0.03700` |

## 6. Real Three-Toolchain ELF Memory Verification (`<= 1,048,576` Bytes)
| Toolchain | `.text` (B) | `.data+.bss` (B) | ELF Total (B) | Stack (B) | Headroom (B) | **Total RAM (B)** | Margin to 1 MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| `arm64 clang -Os` | `236,580` | `540,672` | `777,252` | `4,096` | `1,024` | **`782,372`** | `266,204 B` |
| `x86_64 clang -Os -mno-sse -mno-sse2` | `370,694` | `541,032` | `911,726` | `4,096` | `1,024` | **`916,846`** | `131,730 B` |
| `x86_64 gcc -Os -mno-sse -mno-sse2 -fstack-usage` | `462,589` | `541,088` | `1,003,677` | `896` | `1,024` | **`1,005,597`** | `42,979 B` |

- Static non-constant subscript audit: `34` sites in Appendix A, `22` sites in Appendix B (all explicitly billed). Zero unbilled pointers; zero plain-static helper calls.

## 7. Explicit Disjoint `2^15`-Word (`1 MiB`) Address-Domain Proof & Surrounding Control Circuit (`<= 17 <= 24` Primitives/Access)
The `addressed_memory_caps` primitives `load_unsigned(64,15)` and `store(64,15)` address a single contiguous `2^15`-word (`32,768` words `W[0 .. 32767]`, `256` bits = `32` bytes per word, `4` `uint64_t` lanes `lane in {0,1,2,3}` per word, total `1,048,576 B` at byte offset `byte_addr = 32 * w + 8 * lane`). Separate from the three-toolchain ELF verification in Section 6, we prove that every abstract C object across Phase 0 (Appendix B) and Phases 1-4 (Appendix A) occupies a **pairwise-disjoint fixed word interval** inside `W[0 .. 17087]` / `W[0 .. 17088]` (`subseteq W[0 .. 32767]`), and every C access satisfies `0 <= w < 32768` unconditionally by loop/guard invariants with **zero wrapping or truncating address bitmask**:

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
| `P_RC[r]` (`AppB`, `r=9 <= 24`) | `9` | `17000` | `0x84D00` | **`W[17000 .. 17002]`** | `w = 17000 + (rd >> 2)`, `lane = rd & 3` |
| `a[25]` + `_b[25]` (`AppB` Keccak state) | `50` | `17006` | `0x84DC0` | **`W[17006 .. 17019]`** | `w = 17006 + (i >> 2)`, `lane = i & 3` |
| `g_pre_out_s1[25]` (`AppB` Chaining out) | `25` | `17020` | `0x84F80` | **`W[17020 .. 17026]`** | `w = 17020 + (i >> 2)`, `lane = i & 3` |
| `g_top_ctr[32]` (`AppB` Stage 1/2) | `32` | `17027` | `0x85060` | **`W[17027 .. 17034]`** | `w = 17027 + (idx >> 2)`, `lane = idx & 3` |
| `g_top_sc[32]` (`AppB` Stage 1/2) | `32` (`uint32_t`) | `17035` | `0x85160` | **`W[17035 .. 17042]`** | `w = 17035 + (idx >> 2)`, `lane = idx & 3` |
| `g_top_ws[32]` (`AppB` Stage 1/2) | `32` (`uint32_t`) | `17043` | `0x85260` | **`W[17043 .. 17050]`** | `w = 17043 + (idx >> 2)`, `lane = idx & 3` |
| `AppB Stage-2 _sv,_sc,_tv,_tc,_c1,_d1` (if spilled) | `120` | `17051` | `0x85360` | **`W[17051 .. 17086]`** | Constant indices `0..24` / `0..4` |
| `g_pre_out_{ctr,lane,score,c10,c12}` (`AppB` out) | `5` | `17087` | `0x857E0` | **`W[17087 .. 17088]`** | `w = 17087 + (j >> 2)`, `lane = j & 3` |

*(Words `W[17089 .. 32767]` (`501,728` B) remain unused; Phase 0 and Phases 1-4 occupy strictly non-overlapping intervals in `W[0 .. 32767]`.)*

### 7.2 Unconditional Index-Range Proofs (All Variable & Constant Subscripts)
1. **`g_dp[idx]` (`idx < R_MAX = 65536 <= 65,536`, `w in [0 .. 16383] subseteq [0 .. 16383]`):**
   - **Phase 2C (`p2c_dp_write`):** `dp_cnt` starts at `0u` and stores ONLY inside `if (dp_cnt < R_MAX) { g_dp[dp_cnt] = ...; dp_cnt += 1u; }`. Hence `0 <= dp_cnt < R_MAX <= 65,536` (`0 <= w <= 16383`).
   - **Phase 3 Heapsort (`p3_heap_read`, `p3_heap_write`):** Guarded by `if (dp_cnt > 1u)` with `n = dp_cnt <= R_MAX`. In heapify (`start` from `n >> 1` down to `0`, `while ((root << 1) + 1u < n)`), `root < n`, `ch < n`, and `ch + 1u < n` hold on every branch (`ch` increments only under `if (ch + 1u < n)`). In extract-max (`end = n - 1u` down to `1u`), `0 <= root, ch, ch + 1u < end < n`. In adjacent scan (`for (i = 0u; i + 1u < dp_cnt; i += 1u)`), both `i` and `i + 1u` satisfy `< dp_cnt <= R_MAX`.
2. **`g_ckpt[sl][k]` (`0 <= sl <= 511`, `0 <= k <= 3`, `w in [16384 .. 16895]`):**
   - **Pass 1 (`p4_ckpt_mem_w`):** `side in {0u, 1u}` gives `base in {0u, 256u}`, `ck_idx` stores ONLY under `if (ck_idx < 256u)`, so `sl = base + ck_idx in [0 .. 511]`.
   - **Pass 2 (`p4_ckpt_mem_r`):** `base_a, base_b in {0u, 256u}`. `c_idx` ORs powers `128..1` (`0 <= c_idx <= 255`), so `sl_a = base_a + c_idx in [0 .. 511]`. Binary search initializes `lo_c = 0u`, `hi_c = 255u`, computes `q_idx in [lo_c .. hi_c]`, and shrinks `[lo_c, hi_c]`, preserving `0 <= q_idx <= 255 => sl_b = base_b + q_idx in [0 .. 511]`. Hence `16384 <= w <= 16895`.
3. **`seed[4]`, `step_lo[8]`, `step_hi[8]`, `g_col_*` (`w in [16896 .. 16913]`):** `seed`, `g_col_xa`, `g_col_xb`, `g_col_m2a`, `g_col_m2b` use solely compile-time literal indices `< length` (`0..3` or `0..16`). `step_lo[b]` / `step_hi[b]` run under `b = 0u .. < 8u` and `b = bi - 1u` for `bi = 8u..1u`, confining `0 <= b <= 7 => w in [16897 .. 16900]`.
4. **Appendix B `P_RC[r]`, `a[25]`, `g_pre_out_s1[25]`, `g_top_*[32]` (`p0_pre_mem_*`, `p0_c1_mem_*`, `w in [17000 .. 17088]`):**
   - `P_RC[rd]`: `for (rd = 0u; rd < PRE_ROUNDS; rd += 1u)` with `PRE_ROUNDS = 9 <= 24 => w in [17000 .. 17002]`.
   - `a[i]` & `g_pre_out_s1[i]`: constant subscripts `0..24` in `KECCAK_PRE_ROUND` / Stage 2, and `for (i = 0u; i < 25u; i += 1u) => 0 <= i <= 24 => w in [17006 .. 17026]`.
   - `g_top_{ctr,sc,ws}[idx]`: Stage 1 writes `g_top_*[top_cnt]` strictly under `if (top_cnt < 32u)` (`top_cnt` initialized to `0u`), argmax loop runs `k = 1u .. < 32u` tracking `wi in [0 .. 31]`, and Stage 2 iterates `ci = 0u .. < top_cnt <= 32 => 0 <= idx < 32 => w in [17027 .. 17050]`.

### 7.3 Explicit Surrounding Memory-Control Circuit (`<= 17 <= 24` Primitives/Access, Zero Address Masking)
Every `load_unsigned(64,15)` and `store(64,15)` pairs with a `*_mem_ctrl` row at `24 * K` (`neutral_caps K = 6,375`). With **no wrapping or truncating address bitmask**, each aligned `64`-bit access lowers inside `2^15` words as:
1. **In-range byte-address formation (`3-4` primitives):** `shift-left` (`idx << 3`), `add` (`BYTE_BASE + offset`), `unsigned-compare` loop/branch guard `idx < LEN` already billed in `p0_*/p2*/p3_*/p4_*` (`4` ops for 2D `g_ckpt[sl][k]`: `sl << 5`, `k << 3`, two `add`s). No bitmask is ever used to clip out-of-range addresses.
2. **Word & lane decode (`4` primitives):** `shift-right` (`addr >> 5` -> exact `15`-bit word `w in 0..32767`), `shift-right` (`addr >> 3`), `and` (`& 3` -> `2`-bit `lane`), `shift-left` (`lane << 6` -> `sh`), `constant-mask` (`0xFFFFFFFFFFFFFFFF`).
3. **`load_unsigned(64,15)` lane extraction (`4` primitives):** `shift-right` (`word256 >> sh`), `and` (`& 0xFFFFFFFFFFFFFFFF`), plus `2` staging checks (`<= 12 <= 24`).
4. **`store(64,15)` read-modify-write lane merge (`8` primitives):** `shift-left` (`val << sh`), `shift-left` (`mask64 << sh`), `not` (`~shifted_mask`), `and` (`old_word256 & ~shifted_mask`), `or` (`cleared | shifted_val`), plus `3` write-enable/staging checks (`<= 17 <= 24`).
All accesses stay strictly inside `W[0 .. 17088] subseteq W[0 .. 32767]`, strictly covered by `24 * K` in every `*_mem_ctrl` category.

## 8. Appendix A: Freestanding ISO C99 Solver (`sha3_r9_dp.c`)
```c
/* Clean-room freestanding ISO C99 SHA3-256 r=9 CL5-Z7-57 U=36 DP collision solver.
 * 271-byte 2-block ordinary collision M1(t*=2610724484) || M2(x) with 57 frozen slices (FRZ57).
 * Zero libc, zero FP, zero variable shifts, zero mul/div, <= 1,048,576 B total RAM. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define S3_ROUNDS     9u
#define BATCH_U       36u
#define M1_CTR_STAR   2610724484ULL
#define R_MAX         65536u
#define MAX_TIDS      67584u
#define DP_D0         112u
#define DP_CMP_BITS   7u
#define DP_T          126u
#define SUB_EP_MAX    466033u
#define EPOCH_STEPS   1073740032ULL
#define N_EPOCHS_LO   0x2E70C00000000000ULL
#define N_EPOCHS_HI   0x00000003FA57D7B2ULL
#define S2_CAP_LO     0x5907F7767CCCCCCDULL
#define S2_CAP_HI     0x0000010B508B61F3ULL
#define LCAP_EP_LO    0x71C7CAAA00000000ULL
#define LCAP_EP_HI    0x000000000038E394ULL
#define DELTA_EP_LO   0x9471C7CAAA000000ULL
#define DELTA_EP_HI   0x00000000000038E3ULL
#define DELTA_LO      0x8E09755A00000000ULL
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
  uint64_t _w1 = (((x3>>7)&3ULL)|(((x3>>9)&63ULL)<<58)); \
  uint64_t _w2 = (((x3>>15)&3ULL)|(((x3>>17)&31ULL)<<59)); \
  uint64_t _w3 = (((x3>>22)&3ULL)|(((x3>>24)&31ULL)<<59)); \
  uint64_t _w4 = (((x3>>29)&3ULL)|(((x3>>31)&31ULL)<<59)); \
  uint64_t _w5 = (((x3>>36)&3ULL)|(((x3>>38)&31ULL)<<59)); \
  uint64_t _w6 = (((x3>>43)&3ULL)|(((x3>>45)&31ULL)<<59)); \
  uint64_t _w7 = (((x3>>50)&3ULL)|(((x3>>52)&31ULL)<<59)); \
  uint64_t _w8 = (((x3>>57)&3ULL)|(((x3>>59)&31ULL)<<59)); \
  uint64_t _w9 = ROL64(_w4,28); \
  uint64_t _w10 = ((_w9&0x000000003F800000ULL)^0x0000000020800000ULL)|0xAF85CB3A0079C1F2ULL; \
  uint64_t _w11 = ROL64(x1,61); \
  uint64_t _w12 = ROL64(_w7,23); \
  uint64_t _w13 = (_w11^_w12); \
  uint64_t _w14 = (_w10^_w13); \
  uint64_t _w15 = ROL64(_w5,37); \
  uint64_t _w16 = ((_w15&0x0000007F00000000ULL)^0x0000006600000000ULL)|0xE534CE806CA5BE76ULL; \
  uint64_t _w17 = ROL64(x2,3); \
  uint64_t _w18 = (_w16^_w17); \
  uint64_t _w19 = ROL64(_w1,21); \
  uint64_t _w20 = ((_w19&0x00000000007F8000ULL)^0x00000000007A0000ULL)|0x6BC0EC212D002546ULL; \
  uint64_t _w21 = ROL64(_w6,20); \
  uint64_t _w22 = (_w20^_w21); \
  uint64_t _w23 = ROL64(_w2,7); \
  uint64_t _w24 = ((_w23&0x00000000000001FCULL)^0x00000000000000E0ULL)|0xF7A7A70299BCD202ULL; \
  uint64_t _w25 = ROL64(_w3,56); \
  uint64_t _w26 = ((_w25&0x03F8000000000000ULL)^0x01A0000000000000ULL)|0xC000441A37A78C68ULL; \
  uint64_t _w27 = ROL64(x0,19); \
  uint64_t _w28 = (_w26^_w27); \
  uint64_t _w29 = (x0&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w30 = (x1&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w31 = (x2&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w32 = (_w29^_w31); \
  uint64_t _w33 = (_w32^_w30); \
  uint64_t _w34 = ((_w33&0x07FFFFFFFFFFFFFCULL)^0x02A217602944802CULL); \
  uint64_t _w35 = ((~(_w1))&(x0)); \
  uint64_t _w36 = (x0&0x0400000000000000ULL); \
  uint64_t _w37 = (_w35&0x0400000000000000ULL); \
  uint64_t _w38 = (_w36^_w37); \
  uint64_t _w39 = (_w34&0x07FFFFFFFFFFFFFCULL)|(_w8&0xF800000000000003ULL); \
  uint64_t _w40 = (_w14&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w41 = (_w18&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w42 = (_w40^_w41); \
  uint64_t _w43 = (_w22&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w44 = (_w24&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w45 = ((_w43&0x00000000007F8000ULL)^0x00000000003C8000ULL)|((_w44&0x00000000000001FCULL)^0x0000000000000144ULL)|0x04674B23B4807600ULL; \
  uint64_t _w46 = (_w42^_w45); \
  uint64_t _w47 = (_w28&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w48 = ROL64(_w39,52); \
  uint64_t _w49 = (_w48&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w50 = (_w47^_w49); \
  uint64_t _w51 = ((_w38&0x0400000000000000ULL)^0x0400000000000000ULL)|0x03D078D03DE2E038ULL; \
  uint64_t _w52 = (_w50^_w51); \
  uint64_t _w53 = (_w46^_w52); \
  uint64_t _v3 = (x3 & 0x7FULL) << 4; \
  _v3 |= (ROL64(_w53,9)) & 0x7F00000000000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x00E000000000000EULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x801C000000000001ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0003800000000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0000700000000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x00000E0000000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x000001C000000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0000003800000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0000000700000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x00000000E0000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x000000001C000000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0000000003800000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0000000000700000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x00000000000E0000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x000000000001C000ULL; \
  _v3 |= (ROL64(_w53,9)^ROL64(_v3,61)) & 0x0000000000003800ULL; \
  uint64_t _w54 = (_v3&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w55 = (_w39^_w54); \
  uint64_t _w56 = ROL64(_v3,55); \
  uint64_t _w57 = (_w22^_w56); \
  uint64_t _w58 = ROL64(_w55,52); \
  uint64_t _w59 = (_w24^_w58); \
  uint64_t _w60 = (_w14^_w35); \
  uint64_t _w61 = ((~x0)&0x10078C0000491008ULL); \
  uint64_t _w62 = (_w1^_w61); \
  uint64_t _w63 = (x0^0xA7F873FFFFB6EFF5ULL); \
  uint64_t _w64 = (_w14&0x5800000000000002ULL); \
  uint64_t _w65 = ((_w64&0x5800000000000002ULL)^0x1000000000000000ULL)|0x00078C0000491008ULL; \
  uint64_t _w66 = ((~(_w14))&(_w1)); \
  uint64_t _w67 = ((_w66&0xFC00000000000003ULL)^0xA400000000000001ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w68 = ((~(_w2))&(x1)); \
  uint64_t _w69 = (_w18^_w68); \
  uint64_t _w70 = ((~(x1))&(_w6)); \
  uint64_t _w71 = (_w2^_w70); \
  uint64_t _w72 = ((~_w6)&0x4000000000000001ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w73 = (x1^_w72); \
  uint64_t _w74 = (_w18&0xB800000000000002ULL); \
  uint64_t _w75 = (_w6^_w74); \
  uint64_t _w76 = ((~(_w18))&(_w2)); \
  uint64_t _w77 = ((_w76&0xF800000000000003ULL)^0x4000000000000001ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w78 = ((~(_w3))&(x2)); \
  uint64_t _w79 = (_w57^_w78); \
  uint64_t _w80 = ((~x2)&0x800030000845C020ULL); \
  uint64_t _w81 = (_w3^_w80); \
  uint64_t _w82 = (x2^0x77FFCFFFF7BA3FDFULL); \
  uint64_t _w83 = (_w57&0x0800000000000000ULL); \
  uint64_t _w84 = (_w83&0x0800000000000000ULL)|0x800030000845C020ULL; \
  uint64_t _w85 = ((~(_w57))&(_w3)); \
  uint64_t _w86 = ((_w85&0xF800000000000003ULL)^0xF000000000000003ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w87 = ((~(_w4))&(_v3)); \
  uint64_t _w88 = (_w59^_w87); \
  uint64_t _w89 = ((~_v3)&0x42E3636021401002ULL); \
  uint64_t _w90 = (_w4^_w89); \
  uint64_t _w91 = (_v3^0x151C9C9FDEBFEFFCULL); \
  uint64_t _w92 = (_w59&0xA800000000000003ULL); \
  uint64_t _w93 = ((_w92&0xA800000000000003ULL)^0x0000000000000002ULL)|0x42E3636021401000ULL; \
  uint64_t _w94 = ((~(_w59))&(_w4)); \
  uint64_t _w95 = ((_w94&0xF800000000000003ULL)^0x5000000000000000ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w96 = ((~(_w5))&(_w55)); \
  uint64_t _w97 = (_w28^_w96); \
  uint64_t _w98 = ((~(_w55))&(_w7)); \
  uint64_t _w99 = (_w5^_w98); \
  uint64_t _w100 = ((~_w7)&0xE800000000000001ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w101 = (_w55^_w100); \
  uint64_t _w102 = (_w28&0x1000000000000002ULL); \
  uint64_t _w103 = (_w7^_w102); \
  uint64_t _w104 = ((~(_w28))&(_w5)); \
  uint64_t _w105 = ((_w104&0xF800000000000003ULL)^0xE800000000000001ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w106 = (_w60^0x0000000000000001ULL); \
  uint64_t _w107 = (_w106&0xF800000000000003ULL); \
  uint64_t _w108 = (_w69&0xF800000000000003ULL); \
  uint64_t _w109 = (_w107^_w108); \
  uint64_t _w110 = (_w79&0xF800000000000003ULL); \
  uint64_t _w111 = (_w109^_w110); \
  uint64_t _w112 = (_w88&0xF800000000000003ULL); \
  uint64_t _w113 = (_w111^_w112); \
  uint64_t _w114 = (_w97&0xF800000000000003ULL); \
  uint64_t _w115 = (_w113^_w114); \
  uint64_t _w116 = (_w115&0xF800000000000003ULL)|0x05726FB014A66014ULL; \
  uint64_t _w117 = (_w63&0xF800000000000003ULL); \
  uint64_t _w118 = (_w73&0xF800000000000003ULL); \
  uint64_t _w119 = (_w117^_w118); \
  uint64_t _w120 = (_w82&0xF800000000000003ULL); \
  uint64_t _w121 = (_w119^_w120); \
  uint64_t _w122 = (_w91&0xF800000000000003ULL); \
  uint64_t _w123 = (_w121^_w122); \
  uint64_t _w124 = (_w101&0xF800000000000003ULL); \
  uint64_t _w125 = (_w123^_w124); \
  uint64_t _w126 = (_w125&0xF800000000000003ULL)|0x07B937FFFFF7BFF8ULL; \
  uint64_t _w127 = (_w62^_w71); \
  uint64_t _w128 = (_w127^_w81); \
  uint64_t _w129 = (_w128^_w90); \
  uint64_t _w130 = (_w129^_w99); \
  uint64_t _w131 = (_w65^_w75); \
  uint64_t _w132 = (_w131^_w84); \
  uint64_t _w133 = (_w132^_w93); \
  uint64_t _w134 = (_w133^_w103); \
  uint64_t _w135 = (_w67^_w77); \
  uint64_t _w136 = (_w135^_w86); \
  uint64_t _w137 = (_w136^_w95); \
  uint64_t _w138 = (_w137^_w105); \
  uint64_t _w139 = ROL64(_w130,1); \
  uint64_t _w140 = (_w138^_w139); \
  uint64_t _w141 = ROL64(_w126,1); \
  uint64_t _w142 = (_w116^_w141); \
  uint64_t _w143 = ROL64(_w134,1); \
  uint64_t _w144 = (_w130^_w143); \
  uint64_t _w145 = ROL64(_w138,1); \
  uint64_t _w146 = (_w126^_w145); \
  uint64_t _w147 = ROL64(_w116,1); \
  uint64_t _w148 = (_w134^_w147); \
  uint64_t _w149 = (_w106^_w140); \
  uint64_t _w150 = (_w62^_w142); \
  uint64_t _w151 = ROL64(_w150,1); \
  uint64_t _w152 = (_w63&0xFFF873FFFFF6EFF7ULL); \
  uint64_t _w153 = (_w144&0xFFF873FFFFF6EFF7ULL); \
  uint64_t _w154 = (_w152^_w153); \
  uint64_t _w155 = (x2&0x0000000000010000ULL); \
  uint64_t _w156 = ((_w155&0x0000000000010000ULL)^0x0000000000010000ULL); \
  uint64_t _w157 = (_v3&0x0003000000001000ULL); \
  uint64_t _w158 = ((_w157&0x0003000000001000ULL)^0x0001000000000000ULL); \
  uint64_t _w159 = (_w154&0xFFF873FFFFF6EFF7ULL)|0x0004000000000008ULL; \
  uint64_t _w160 = (_w159&0xFFF873FFFFF6EFF7ULL)|(_w156&0x0000000000010000ULL)|0x0004000000000008ULL; \
  uint64_t _w161 = (_w160&0xFFF873FFFFF7EFF7ULL)|(_w158&0x0003000000001000ULL)|0x0004000000000008ULL; \
  uint64_t _w162 = ROL64(_w161,62); \
  uint64_t _w163 = (_w65^_w146); \
  uint64_t _w164 = ROL64(_w163,28); \
  uint64_t _w165 = (_w67^_w148); \
  uint64_t _w166 = ROL64(_w165,27); \
  uint64_t _w167 = (_w69^_w140); \
  uint64_t _w168 = ROL64(_w167,36); \
  uint64_t _w169 = (_w71^_w142); \
  uint64_t _w170 = ROL64(_w169,44); \
  uint64_t _w171 = (_w73^_w144); \
  uint64_t _w172 = ROL64(_w171,6); \
  uint64_t _w173 = (_w75^_w146); \
  uint64_t _w174 = ROL64(_w173,55); \
  uint64_t _w175 = (_w77^_w148); \
  uint64_t _w176 = ROL64(_w175,20); \
  uint64_t _w177 = (_w79^_w140); \
  uint64_t _w178 = ROL64(_w177,3); \
  uint64_t _w179 = (_w81^_w142); \
  uint64_t _w180 = ROL64(_w179,10); \
  uint64_t _w181 = (_w82&0xFFFFCFFFF7FA3FDFULL); \
  uint64_t _w182 = (_w144&0xFFFFCFFFF7FA3FDFULL); \
  uint64_t _w183 = (_w181^_w182); \
  uint64_t _w184 = (x0&0x0000000000010000ULL); \
  uint64_t _w185 = ((_w184&0x0000000000010000ULL)^0x0000000000010000ULL); \
  uint64_t _w186 = (_v3&0x0000200000000000ULL); \
  uint64_t _w187 = ((_w186&0x0000200000000000ULL)^0x0000200000000000ULL); \
  uint64_t _w188 = (_w183&0xFFFFCFFFF7FA3FDFULL)|0x0000000008044020ULL; \
  uint64_t _w189 = (_w188&0xFFFFCFFFF7FA3FDFULL)|(_w185&0x0000000000010000ULL)|0x0000000008044020ULL; \
  uint64_t _w190 = (_w189&0xFFFFCFFFF7FB3FDFULL)|(_w187&0x0000200000000000ULL)|0x0000000008044020ULL; \
  uint64_t _w191 = ROL64(_w190,43); \
  uint64_t _w192 = (_w84^_w146); \
  uint64_t _w193 = ROL64(_w192,25); \
  uint64_t _w194 = (_w86^_w148); \
  uint64_t _w195 = ROL64(_w194,39); \
  uint64_t _w196 = (_w88^_w140); \
  uint64_t _w197 = ROL64(_w196,41); \
  uint64_t _w198 = (_w90^_w142); \
  uint64_t _w199 = ROL64(_w198,45); \
  uint64_t _w200 = (_w91&0xFD1C9C9FDEFFEFFFULL); \
  uint64_t _w201 = (_w144&0xFD1C9C9FDEFFEFFFULL); \
  uint64_t _w202 = (_w200^_w201); \
  uint64_t _w203 = (x0&0x0003000000001000ULL); \
  uint64_t _w204 = ((_w203&0x0003000000001000ULL)^0x0001000000000000ULL); \
  uint64_t _w205 = (x2&0x0000200000000000ULL); \
  uint64_t _w206 = ((_w205&0x0000200000000000ULL)^0x0000200000000000ULL); \
  uint64_t _w207 = (_w202&0xFD1C9C9FDEFFEFFFULL)|0x0220412021000000ULL; \
  uint64_t _w208 = (_w207&0xFD1C9C9FDEFFEFFFULL)|(_w204&0x0003000000001000ULL)|0x0220412021000000ULL; \
  uint64_t _w209 = (_w208&0xFD1F9C9FDEFFFFFFULL)|(_w206&0x0000200000000000ULL)|0x0220412021000000ULL; \
  uint64_t _w210 = ROL64(_w209,15); \
  uint64_t _w211 = (_w93^_w146); \
  uint64_t _w212 = ROL64(_w211,21); \
  uint64_t _w213 = (_w95^_w148); \
  uint64_t _w214 = ROL64(_w213,8); \
  uint64_t _w215 = (_w97^_w140); \
  uint64_t _w216 = ROL64(_w215,18); \
  uint64_t _w217 = (_w99^_w142); \
  uint64_t _w218 = ROL64(_w217,2); \
  uint64_t _w219 = (_w101^_w144); \
  uint64_t _w220 = ROL64(_w219,61); \
  uint64_t _w221 = (_w103^_w146); \
  uint64_t _w222 = ROL64(_w221,56); \
  uint64_t _w223 = (_w105^_w148); \
  uint64_t _w224 = ROL64(_w223,14); \
  uint64_t _w225 = ((~(_w170))&(_w191)); \
  uint64_t _w226 = (_w149^_w225); \
  uint64_t _w227 = ((~(_w176))&(_w178)); \
  uint64_t _w228 = (_w164&0x000000007F800000ULL)|((_w227&0x00000000007F8000ULL)^0x0000000000040000ULL)|0x0004150080001440ULL; \
  uint64_t _w229 = ((~(_w172))&(_w193)); \
  uint64_t _w230 = (_w151^_w229); \
  uint64_t _w231 = ((~(_w168))&(_w180)); \
  uint64_t _w232 = (_w166^_w231); \
  uint64_t _w233 = (_w195&0x0000009800000000ULL)|((~_w174)&0x03FC000000000000ULL)|0xFC03DC03FFFFFBDFULL; \
  uint64_t _w234 = (_w162^_w233); \
  uint64_t _w235 = ((~(_w191))&(_w212)); \
  uint64_t _w236 = (_w170^_w235); \
  uint64_t _w237 = ((~(_w178))&(_w199)); \
  uint64_t _w238 = (_w176^_w237); \
  uint64_t _w239 = (_w214&0x0000000000000208ULL)|((~_w193)&0x000000000FF00000ULL)|0xFFEF64FFB00F7007ULL; \
  uint64_t _w240 = (_w172^_w239); \
  uint64_t _w241 = ((~(_w180))&(_w210)); \
  uint64_t _w242 = (_w168^_w241); \
  uint64_t _w243 = ((~(_w195))&(_w197)); \
  uint64_t _w244 = (_w174&0x03FC000000000000ULL)|((_w243&0x000003FC00000000ULL)^0x0000036400000000ULL)|0x0000200000000420ULL; \
  uint64_t _w245 = ((~(_w212))&(_w224)); \
  uint64_t _w246 = (_w191^_w245); \
  uint64_t _w247 = ((~(_w199))&(_w220)); \
  uint64_t _w248 = (_w178^_w247); \
  uint64_t _w249 = ((~(_w214))&(_w216)); \
  uint64_t _w250 = (_w193&0x000000000FF00000ULL)|((_w249&0x00000000000007F8ULL)^0x00000000000005F0ULL)|0x00109B0040008800ULL; \
  uint64_t _w251 = ((~(_w210))&(_w222)); \
  uint64_t _w252 = (_w180^_w251); \
  uint64_t _w253 = ((~(_w197))&(_w218)); \
  uint64_t _w254 = (_w195^_w253); \
  uint64_t _w255 = ((~(_w224))&(_w149)); \
  uint64_t _w256 = (_w212^_w255); \
  uint64_t _w257 = ((~(_w220))&(_w164)); \
  uint64_t _w258 = (_w199^_w257); \
  uint64_t _w259 = ((~(_w216))&(_w151)); \
  uint64_t _w260 = (_w214^_w259); \
  uint64_t _w261 = (_w166&0x000000003FE00000ULL)|((~_w222)&0x07F8000000000000ULL)|0xF807B937C01FF7BFULL; \
  uint64_t _w262 = (_w210^_w261); \
  uint64_t _w263 = ((~(_w218))&(_w162)); \
  uint64_t _w264 = (_w197^_w263); \
  uint64_t _w265 = ((~(_w149))&(_w170)); \
  uint64_t _w266 = (_w224^_w265); \
  uint64_t _w267 = (_w176&0x00000000007B8000ULL)|((~_w164)&0x000000007F800000ULL)|0xFFFBEAFF00006BBFULL; \
  uint64_t _w268 = (_w220^_w267); \
  uint64_t _w269 = ((~(_w151))&(_w172)); \
  uint64_t _w270 = (_w216^_w269); \
  uint64_t _w271 = ((~(_w166))&(_w168)); \
  uint64_t _w272 = (_w222&0x07F8000000000000ULL)|(_w271&0x000000003FE00000ULL)|0x000046C800000840ULL; \
  uint64_t _w273 = ((~(_w162))&(_w174)); \
  uint64_t _w274 = (_w218&0xE00000000000001FULL)|((_w273&0x03FC006400000420ULL)^0x0000002400000400ULL)|0x0800221BAD247B80ULL; \
  uint64_t _w275 = (_w226^0x0000000000008082ULL); \
  uint64_t _w276 = (_w275^_w228); \
  uint64_t _w277 = (_w276^_w230); \
  uint64_t _w278 = (_w277^_w232); \
  uint64_t _w279 = (_w278^_w234); \
  uint64_t _w280 = (_w236^_w238); \
  uint64_t _w281 = (_w280^_w240); \
  uint64_t _w282 = (_w281^_w242); \
  uint64_t _w283 = (_w282^_w244); \
  uint64_t _w284 = (_w246^_w248); \
  uint64_t _w285 = (_w284^_w250); \
  uint64_t _w286 = (_w285^_w252); \
  uint64_t _w287 = (_w286^_w254); \
  uint64_t _w288 = (_w256^_w258); \
  uint64_t _w289 = (_w288^_w260); \
  uint64_t _w290 = (_w289^_w262); \
  uint64_t _w291 = (_w290^_w264); \
  uint64_t _w292 = (_w266^_w268); \
  uint64_t _w293 = (_w292^_w270); \
  uint64_t _w294 = (_w293^_w272); \
  uint64_t _w295 = (_w294^_w274); \
  uint64_t _w296 = ROL64(_w283,1); \
  uint64_t _w297 = (_w295^_w296); \
  uint64_t _w298 = ROL64(_w287,1); \
  uint64_t _w299 = (_w279^_w298); \
  uint64_t _w300 = ROL64(_w291,1); \
  uint64_t _w301 = (_w283^_w300); \
  uint64_t _w302 = ROL64(_w295,1); \
  uint64_t _w303 = (_w287^_w302); \
  uint64_t _w304 = ROL64(_w279,1); \
  uint64_t _w305 = (_w291^_w304); \
  uint64_t _w306 = (_w275^_w297); \
  uint64_t _w307 = (_w236^_w299); \
  uint64_t _w308 = ROL64(_w307,1); \
  uint64_t _w309 = (_w246^_w301); \
  uint64_t _w310 = ROL64(_w309,62); \
  uint64_t _w311 = (_w256^_w303); \
  uint64_t _w312 = ROL64(_w311,28); \
  uint64_t _w313 = (_w266^_w305); \
  uint64_t _w314 = ROL64(_w313,27); \
  uint64_t _w315 = (_w228^_w297); \
  uint64_t _w316 = ROL64(_w315,36); \
  uint64_t _w317 = (_w238^_w299); \
  uint64_t _w318 = ROL64(_w317,44); \
  uint64_t _w319 = (_w248^_w301); \
  uint64_t _w320 = ROL64(_w319,6); \
  uint64_t _w321 = (_w258^_w303); \
  uint64_t _w322 = ROL64(_w321,55); \
  uint64_t _w323 = (_w268^_w305); \
  uint64_t _w324 = ROL64(_w323,20); \
  uint64_t _w325 = (_w230^_w297); \
  uint64_t _w326 = ROL64(_w325,3); \
  uint64_t _w327 = (_w240^_w299); \
  uint64_t _w328 = ROL64(_w327,10); \
  uint64_t _w329 = (_w250^_w301); \
  uint64_t _w330 = ROL64(_w329,43); \
  uint64_t _w331 = (_w260^_w303); \
  uint64_t _w332 = ROL64(_w331,25); \
  uint64_t _w333 = (_w270^_w305); \
  uint64_t _w334 = ROL64(_w333,39); \
  uint64_t _w335 = (_w232^_w297); \
  uint64_t _w336 = ROL64(_w335,41); \
  uint64_t _w337 = (_w242^_w299); \
  uint64_t _w338 = ROL64(_w337,45); \
  uint64_t _w339 = (_w252^_w301); \
  uint64_t _w340 = ROL64(_w339,15); \
  uint64_t _w341 = (_w262^_w303); \
  uint64_t _w342 = ROL64(_w341,21); \
  uint64_t _w343 = (_w272^_w305); \
  uint64_t _w344 = ROL64(_w343,8); \
  uint64_t _w345 = (_w234^_w297); \
  uint64_t _w346 = ROL64(_w345,18); \
  uint64_t _w347 = (_w244^_w299); \
  uint64_t _w348 = ROL64(_w347,2); \
  uint64_t _w349 = (_w254^_w301); \
  uint64_t _w350 = ROL64(_w349,61); \
  uint64_t _w351 = (_w264^_w303); \
  uint64_t _w352 = ROL64(_w351,56); \
  uint64_t _w353 = (_w274^_w305); \
  uint64_t _w354 = ROL64(_w353,14); \
  uint64_t _a[25]; \
  uint64_t _w355 = ((~(_w318))&(_w330)); \
  uint64_t _w356 = (_w306^_w355); \
  uint64_t _w357 = (_w356^0x800000000000808AULL); \
  _a[0] = _w357; \
  uint64_t _w358 = ((~(_w330))&(_w342)); \
  uint64_t _w359 = (_w318^_w358); \
  _a[1] = _w359; \
  uint64_t _w360 = ((~(_w342))&(_w354)); \
  uint64_t _w361 = (_w330^_w360); \
  _a[2] = _w361; \
  uint64_t _w362 = ((~(_w354))&(_w306)); \
  uint64_t _w363 = (_w342^_w362); \
  _a[3] = _w363; \
  uint64_t _w364 = ((~(_w306))&(_w318)); \
  uint64_t _w365 = (_w354^_w364); \
  _a[4] = _w365; \
  uint64_t _w366 = ((~(_w324))&(_w326)); \
  uint64_t _w367 = (_w312^_w366); \
  _a[5] = _w367; \
  uint64_t _w368 = ((~(_w326))&(_w338)); \
  uint64_t _w369 = (_w324^_w368); \
  _a[6] = _w369; \
  uint64_t _w370 = ((~(_w338))&(_w350)); \
  uint64_t _w371 = (_w326^_w370); \
  _a[7] = _w371; \
  uint64_t _w372 = ((~(_w350))&(_w312)); \
  uint64_t _w373 = (_w338^_w372); \
  _a[8] = _w373; \
  uint64_t _w374 = ((~(_w312))&(_w324)); \
  uint64_t _w375 = (_w350^_w374); \
  _a[9] = _w375; \
  uint64_t _w376 = ((~(_w320))&(_w332)); \
  uint64_t _w377 = (_w308^_w376); \
  _a[10] = _w377; \
  uint64_t _w378 = ((~(_w332))&(_w344)); \
  uint64_t _w379 = (_w320^_w378); \
  _a[11] = _w379; \
  uint64_t _w380 = ((~(_w344))&(_w346)); \
  uint64_t _w381 = (_w332^_w380); \
  _a[12] = _w381; \
  uint64_t _w382 = ((~(_w346))&(_w308)); \
  uint64_t _w383 = (_w344^_w382); \
  _a[13] = _w383; \
  uint64_t _w384 = ((~(_w308))&(_w320)); \
  uint64_t _w385 = (_w346^_w384); \
  _a[14] = _w385; \
  uint64_t _w386 = ((~(_w316))&(_w328)); \
  uint64_t _w387 = (_w314^_w386); \
  _a[15] = _w387; \
  uint64_t _w388 = ((~(_w328))&(_w340)); \
  uint64_t _w389 = (_w316^_w388); \
  _a[16] = _w389; \
  uint64_t _w390 = ((~(_w340))&(_w352)); \
  uint64_t _w391 = (_w328^_w390); \
  _a[17] = _w391; \
  uint64_t _w392 = ((~(_w352))&(_w314)); \
  uint64_t _w393 = (_w340^_w392); \
  _a[18] = _w393; \
  uint64_t _w394 = ((~(_w314))&(_w316)); \
  uint64_t _w395 = (_w352^_w394); \
  _a[19] = _w395; \
  uint64_t _w396 = ((~(_w322))&(_w334)); \
  uint64_t _w397 = (_w310^_w396); \
  _a[20] = _w397; \
  uint64_t _w398 = ((~(_w334))&(_w336)); \
  uint64_t _w399 = (_w322^_w398); \
  _a[21] = _w399; \
  uint64_t _w400 = ((~(_w336))&(_w348)); \
  uint64_t _w401 = (_w334^_w400); \
  _a[22] = _w401; \
  uint64_t _w402 = ((~(_w348))&(_w310)); \
  uint64_t _w403 = (_w336^_w402); \
  _a[23] = _w403; \
  uint64_t _w404 = ((~(_w310))&(_w322)); \
  uint64_t _w405 = (_w348^_w404); \
  _a[24] = _w405; \
  KECCAK_FULL_ROUND(_a, 0x8000000080008000ULL); \
  KECCAK_FULL_ROUND(_a, 0x000000000000808BULL); \
  KECCAK_FULL_ROUND(_a, 0x0000000080000001ULL); \
  KECCAK_FULL_ROUND(_a, 0x8000000080008081ULL); \
  KECCAK_FULL_ROUND(_a, 0x8000000000008009ULL); \
  KECCAK_LAST4_ROUND(_a, 0x000000000000008AULL, x0, x1, x2, x3); \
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
  uint64_t _rb10=(((x3)>>7)&3ULL)|((((x3)>>9)&63ULL)<<58); \
  uint64_t _rb11=(((x3)>>15)&3ULL)|((((x3)>>17)&31ULL)<<59); \
  uint64_t _rb12=(((x3)>>22)&3ULL)|((((x3)>>24)&31ULL)<<59); \
  uint64_t _rb13=(((x3)>>29)&3ULL)|((((x3)>>31)&31ULL)<<59); \
  uint64_t _rb14=(((x3)>>36)&3ULL)|((((x3)>>38)&31ULL)<<59); \
  uint64_t _rb31=(((x3)>>43)&3ULL)|((((x3)>>45)&31ULL)<<59); \
  uint64_t _rb34=(((x3)>>50)&3ULL)|((((x3)>>52)&31ULL)<<59); \
  uint64_t _rv4a=(((x3)>>57)&3ULL)|((((x3)>>59)&31ULL)<<59); \
  uint64_t _rb00=0xAF85CB3A20F9C1F2ULL^ROL64(_rb13,28)^ROL64((x1),61)^ROL64(_rb34,23); \
  uint64_t _rb01=0xE534CEE66CA5BE76ULL^ROL64(_rb14,37)^ROL64((x2),3); \
  uint64_t _rb02p=0x6BC0EC212D7A2546ULL^ROL64(_rb10,21)^ROL64(_rb31,20); \
  uint64_t _rb03p=0xF7A7A70299BCD2E2ULL^ROL64(_rb11,7); \
  uint64_t _rb04=0xC1A0441A37A78C68ULL^ROL64(_rb12,56)^ROL64((x0),19); \
  uint64_t _rt012=((x0)^(x1)^(x2)^0xC2A217602944802EULL)&0x07FFFFFFFFFFFFFCULL; \
  uint64_t _rv4nv3=_rt012|_rv4a; \
  uint64_t _rnl=(~_rb10)&(x0); \
  uint64_t _rnld=((x0)^_rnl)&0x0400000000000000ULL; \
  uint64_t _rrhs=(_rb00^_rb01^_rb02p^_rb03p^_rb04^ROL64(_rv4nv3,52)^_rnld^0x07D078D03DE2E038ULL)&0x07FFFFFFFFFFFFFCULL; \
  uint64_t _rv3=((x3)&0x7FULL)<<4; \
  _rv3|=(ROL64(_rrhs,9))&0x7F00000000000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x00E000000000000EULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x801C000000000001ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0003800000000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0000700000000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x00000E0000000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x000001C000000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0000003800000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0000000700000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x00000000E0000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x000000001C000000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0000000003800000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0000000000700000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x00000000000E0000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x000000000001C000ULL; \
  _rv3|=(ROL64(_rrhs,9)^ROL64(_rv3,61))&0x0000000000003800ULL; \
  uint64_t _rv4=_rv4nv3^(_rv3&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _rb02=_rb02p^ROL64(_rv3,55); uint64_t _rb03=_rb03p^ROL64(_rv4,52); \
  (m2)[0]=_rb00^0xC3BA56210F85B624ULL; (m2)[1]=ROL64(_rb02,63)^0xF77DADC16E39ACB4ULL; \
  (m2)[2]=ROL64(_rb04,2)^0x55C5DAEEEF5AAD85ULL; (m2)[3]=ROL64(_rb01,36)^0x853CFD62BE54D9A7ULL; \
  (m2)[4]=ROL64(_rb03,37)^0x2A5C3F07FC730245ULL; (m2)[5]=ROL64(_rb13,28)^0x719E6FBD70DFD81FULL; \
  (m2)[6]=ROL64(_rb10,20)^0xDF0DEE9022EE01D5ULL; (m2)[7]=ROL64(_rb12,58)^0x603D59CF20BFD86DULL; \
  (m2)[8]=ROL64(_rb14,9)^0xEBDCB5C3C01D6551ULL; (m2)[9]=ROL64(_rb11,44)^0x2E21E1DB429F73B0ULL; \
  (m2)[10]=ROL64((x1),61)^0x7CBF81585D0DF76DULL; (m2)[11]=ROL64(_rv3,54)^0x3156A3EFFEE3ADB1ULL; \
  (m2)[12]=ROL64((x0),21)^0xBC93E1E4DE27601DULL; (m2)[13]=ROL64((x2),39)^0x80B0ACD865291EDCULL; \
  (m2)[14]=ROL64(_rv4,25)^0x0A1D2FFB1767F74DULL; (m2)[15]=ROL64(_rb34,23)^0x55568933ECCC67F1ULL; \
  (m2)[16]=ROL64(_rb31,19)^0x86452AA1E76118A7ULL; \
} while(0)

uint32_t sha3_r9_find_collision(void) {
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

  /* Phase 4: 100% macro-inlined checkpointed retrace (1 shared SHA3_STEP_F copy, zero calls/gotos) */
  if (has_match != 0u) {
    uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
    uint64_t dpa0 = 0ULL, dpa1 = 0ULL, dpa2 = 0ULL, dpa3 = 0ULL;
    uint64_t dpb0 = 0ULL, dpb1 = 0ULL, dpb2 = 0ULL, dpb3 = 0ULL;
    uint32_t ok_a = 0u, ok_b = 0u;
    uint64_t dlo = 0ULL, dhi = 0ULL, step_lo[8], step_hi[8];
    uint32_t base_a = 0u, base_b = 256u, lo_c = 0u, hi_c = 255u, robin = 0u;
    uint64_t ax0 = 0ULL, ax1 = 0ULL, ax2 = 0ULL, ax3 = 0ULL;
    uint64_t bx0 = 0ULL, bx1 = 0ULL, bx2 = 0ULL, bx3 = 0ULL;
    uint64_t px0 = 0ULL, px1 = 0ULL, px2 = 0ULL, px3 = 0ULL;
    /* State variables shared across Passes 1, 2, 3 */
    uint32_t side = 0u, ck_idx = 0u, hit_dp = 0u, bs = 0u, q_idx = 0u;
    uint64_t len_lo = 0ULL, len_hi = 0ULL, ep_c_lo = 0ULL, ep_c_hi = 0ULL, nxt_ck_lo = 0ULL, nxt_ck_hi = 0ULL;
    uint64_t st_idx = 0ULL, rlo = 0ULL, rhi = 0ULL, ilo = 0ULL, ihi = 0ULL;
    uint64_t lim_lo = 0ULL, lim_hi = 0ULL, na0 = 0ULL, na1 = 0ULL, na2 = 0ULL, na3 = 0ULL;
    uint32_t tid = (match_tid_a);
    SEED_FROM_TID(s0, s1, s2, s3, tid, px0, px1, px2, px3);
    /* states: 1=pass1_prestep, 2=pass1_poststep, 3=pass2_init, 4=pass2_prestep, 5=pass2_poststep,
               6=pass3_preA, 7=pass3_postA, 8=pass3_postB, 0=done */
    uint32_t p4_st = 1u;
    while (p4_st != 0u) {
      uint32_t do_step = 0u;
      if (p4_st == 1u) {
        if (!U128_GE(ep_c_lo, ep_c_hi, LCAP_EP_LO, LCAP_EP_HI)) {
          if (st_idx == 0ULL && ck_idx < 256u && U128_GE(ep_c_lo, ep_c_hi, nxt_ck_lo, nxt_ck_hi)) {
            uint32_t sl = ((side == 0u) ? 0u : 256u) + ck_idx;
            g_ckpt[sl][0] = px0; g_ckpt[sl][1] = px1; g_ckpt[sl][2] = px2; g_ckpt[sl][3] = px3;
            ck_idx += 1u;
            uint64_t nl = nxt_ck_lo + DELTA_EP_LO;
            nxt_ck_hi = nxt_ck_hi + DELTA_EP_HI + (uint64_t)(nl < nxt_ck_lo);
            nxt_ck_lo = nl;
          }
          if (st_idx < EPOCH_STEPS) { do_step = 1u; p4_st = 2u; }
          else { st_idx = 0ULL; U128_INC(ep_c_lo, ep_c_hi); continue; }
        } else {
          if (side == 0u) {
            la_lo = len_lo; la_hi = len_hi; dpa0 = px0; dpa1 = px1; dpa2 = px2; dpa3 = px3; ok_a = hit_dp;
            side = 1u; len_lo = 0ULL; len_hi = 0ULL; ep_c_lo = 0ULL; ep_c_hi = 0ULL;
            nxt_ck_lo = 0ULL; nxt_ck_hi = 0ULL; ck_idx = 0u; hit_dp = 0u; st_idx = 0ULL;
            SEED_FROM_TID(s0, s1, s2, s3, match_tid_b, px0, px1, px2, px3);
          } else {
            lb_lo = len_lo; lb_hi = len_hi; dpb0 = px0; dpb1 = px1; dpb2 = px2; dpb3 = px3; ok_b = hit_dp;
            if (ok_a != 0u && ok_b != 0u && EQ256(dpa0, dpa1, dpa2, dpa3, dpb0, dpb1, dpb2, dpb3)) {
              if (!U128_GE(la_lo, la_hi, lb_lo, lb_hi)) {
                uint64_t t1 = la_lo, t2 = la_hi; la_lo = lb_lo; la_hi = lb_hi; lb_lo = t1; lb_hi = t2;
                base_a = 256u; base_b = 0u;
              }
              U128_SUB(la_lo, la_hi, lb_lo, lb_hi, dlo, dhi);
              step_lo[0] = DELTA_LO; step_hi[0] = DELTA_HI;
              for (uint32_t b = 1u; b < 8u; b += 1u) {
                step_lo[b] = step_lo[b - 1u] << 1;
                step_hi[b] = (step_hi[b - 1u] << 1) | (step_lo[b - 1u] >> 63);
              }
              p4_st = 3u;
            } else { p4_st = 0u; }
          }
        }
      } else if (p4_st == 2u) {
        U128_INC(len_lo, len_hi);
        st_idx += 1ULL;
        if (IS_DP(px0, px1)) {
          hit_dp = 1u;
          ep_c_lo = LCAP_EP_LO; ep_c_hi = LCAP_EP_HI;
        }
        p4_st = 1u;
      } else if (p4_st == 3u) {
        if (bs < 10u) {
          q_idx = (bs == 0u) ? 0u : ((bs < 9u) ? ((lo_c + hi_c) >> 1) : lo_c);
          uint64_t mlo = 0ULL, mhi = 0ULL, plo = DELTA_LO, phi = DELTA_HI;
          uint32_t mv = q_idx;
          for (uint32_t b = 0u; b < 8u; b += 1u) {
            if ((mv & 1u) != 0u) { uint64_t nl = mlo + plo; mhi = mhi + phi + (uint64_t)(nl < mlo); mlo = nl; }
            uint64_t cy = plo >> 63; phi = (phi << 1) | cy; plo <<= 1; mv >>= 1;
          }
          if (bs >= 1u && bs < 9u && U128_GE(mlo, mhi, lb_lo, lb_hi)) { hi_c = q_idx; bs += 1u; continue; }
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
          px0 = g_ckpt[sl_a][0]; px1 = g_ckpt[sl_a][1]; px2 = g_ckpt[sl_a][2]; px3 = g_ckpt[sl_a][3];
          U128_SUB(tlo, thi, clo, chi, rlo, rhi);
          if (U128_GE(rlo, rhi, DELTA_LO, DELTA_HI)) { rlo = DELTA_LO; rhi = DELTA_HI; }
          ilo = 0ULL; ihi = 0ULL;
          p4_st = 4u;
        } else {
          if (robin == 0u) {
            lim_lo = DELTA_LO << 1; lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63);
            ilo = 0ULL; ihi = 0ULL;
            p4_st = 6u;
          } else { p4_st = 0u; }
        }
      } else if (p4_st == 4u) {
        if (!U128_GE(ilo, ihi, rlo, rhi)) { do_step = 1u; p4_st = 5u; }
        else {
          uint32_t sl_b = base_b + q_idx;
          uint64_t bx_0 = g_ckpt[sl_b][0], bx_1 = g_ckpt[sl_b][1], bx_2 = g_ckpt[sl_b][2], bx_3 = g_ckpt[sl_b][3];
          if (bs == 0u) {
            if (EQ256(px0, px1, px2, px3, bx_0, bx_1, bx_2, bx_3)) { robin = 1u; bs = 10u; }
            else { bs += 1u; }
          } else if (bs < 9u) {
            if (EQ256(px0, px1, px2, px3, bx_0, bx_1, bx_2, bx_3)) { hi_c = q_idx; } else { lo_c = q_idx; }
            bs += 1u;
          } else {
            ax0 = px0; ax1 = px1; ax2 = px2; ax3 = px3;
            bx0 = bx_0; bx1 = bx_1; bx2 = bx_2; bx3 = bx_3;
            bs += 1u;
          }
          p4_st = 3u;
        }
      } else if (p4_st == 5u) {
        U128_INC(ilo, ihi);
        p4_st = 4u;
      } else if (p4_st == 6u) {
        if (!U128_GE(ilo, ihi, lim_lo, lim_hi)) {
          px0 = ax0; px1 = ax1; px2 = ax2; px3 = ax3;
          do_step = 1u; p4_st = 7u;
        } else { p4_st = 0u; }
      } else if (p4_st == 7u) {
        na0 = px0; na1 = px1; na2 = px2; na3 = px3;
        px0 = bx0; px1 = bx1; px2 = bx2; px3 = bx3;
        do_step = 1u; p4_st = 8u;
      } else {
        if (EQ256(na0, na1, na2, na3, px0, px1, px2, px3)) {
          if (!EQ256(ax0, ax1, ax2, ax3, bx0, bx1, bx2, bx3)) {
            g_col_xa[0]=ax0; g_col_xa[1]=ax1; g_col_xa[2]=ax2; g_col_xa[3]=ax3;
            g_col_xb[0]=bx0; g_col_xb[1]=bx1; g_col_xb[2]=bx2; g_col_xb[3]=bx3;
            CL5_RECONSTRUCT_M2(ax0, ax1, ax2, ax3, g_col_m2a);
            CL5_RECONSTRUCT_M2(bx0, bx1, bx2, bx3, g_col_m2b);
            g_col_found = 1u;
          }
          p4_st = 0u;
        } else {
          ax0=na0; ax1=na1; ax2=na2; ax3=na3;
          bx0=px0; bx1=px1; bx2=px2; bx3=px3;
          U128_INC(ilo, ihi);
          p4_st = 6u;
        }
      }
      if (do_step != 0u) {
        SHA3_STEP_F(px0, px1, px2, px3);
      }
    }
  }
  return g_col_found;
}
```

## 9. Appendix B: Freestanding ISO C99 Preprocessor (`preproc_sha3_r9.c`)
```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for SHA3-256 r=9 CL5-Z7-57.
 * Stage 1: Exhaustively scans ctr = 0 .. 4294967295 (PRE_N = 4294967296) filtering ((a[21]^a[16])>>56)&1
 *          and maintaining top-32 lowest-weight Z7_FRZ M_1 candidates in static top_ctr[32].
 * Stage 2: Runs exact 3-pass bitwise coordinate descent over (lane in 0..2, c10_t[2..58], c12_t[2..58])
 *          using SYM_EVAL_R1R2 (1-row + 2-row M3 cancellations, ZERO CSE) to select global optimum.
 * Zero libc, zero FP, zero helper calls, zero variable shifts, zero mul/div. */
#include <stdint.h>

#define PRE_ROUNDS 9u
#define PRE_N      4294967296ULL
#define TOPK       32u
#define Z7_ACT_M   0xF800000000000003ULL
#define ACT8_M     0xFC00000000000003ULL
#define FRZ57_M    0x07FFFFFFFFFFFFFCULL
#define Z_CANCEL_M 0x03FFFFFFFFFFFFF8ULL
#define P_FM2      0xC00000000000001FULL
#define P_FM3      0x00000000000003F8ULL
#define P_FM4      0x000FE00000000000ULL
#define P_ROL64(x,n) (((uint64_t)(x)<<(n))|((uint64_t)(x)>>(64-(n))))
static const uint64_t P_RC[9] = {
  0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
  0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
  0x000000000000008AULL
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
#define SYM_TR_CM2(av, ac, dv, dc, si, di, rot, c1m, c2a, c2b, rc13, bv, bc, cost) do { \
  uint64_t _all = (c1m) | (c2a) | (c2b), _kp = ~_all, _wv = 0ULL, _wc = 0ULL; \
  if (_kp != 0ULL) { \
    SYM_XOR((av)[si] & _kp, (ac)[si] & _kp, (dv)[2] & _kp, (dc)[2] & _kp, _wv, _wc, cost); \
  } \
  _wc |= (~(rc13)) & (c1m); \
  _wv |= ((c2a) | (c2b)); \
  _wc |= ((rc13) & ((c2a) | (c2b))); \
  (bv)[di] = P_ROL64(_wv, rot); (bc)[di] = P_ROL64(_wc, rot); \
} while(0)
#define KECCAK_PRE_ROUND(a, rc) do { \
  uint64_t _c0=(a)[0]^(a)[5]^(a)[10]^(a)[15]^(a)[20], _c1=(a)[1]^(a)[6]^(a)[11]^(a)[16]^(a)[21]; \
  uint64_t _c2=(a)[2]^(a)[7]^(a)[12]^(a)[17]^(a)[22], _c3=(a)[3]^(a)[8]^(a)[13]^(a)[18]^(a)[23]; \
  uint64_t _c4=(a)[4]^(a)[9]^(a)[14]^(a)[19]^(a)[24]; \
  uint64_t _d0=_c4^P_ROL64(_c1,1), _d1=_c0^P_ROL64(_c2,1), _d2=_c1^P_ROL64(_c3,1), _d3=_c2^P_ROL64(_c4,1), _d4=_c3^P_ROL64(_c0,1); \
  uint64_t _b[25]; \
  _b[0]=(a)[0]^_d0; _b[10]=P_ROL64((a)[1]^_d1,1); _b[20]=P_ROL64((a)[2]^_d2,62); _b[5]=P_ROL64((a)[3]^_d3,28); _b[15]=P_ROL64((a)[4]^_d4,27); \
  _b[16]=P_ROL64((a)[5]^_d0,36); _b[1]=P_ROL64((a)[6]^_d1,44); _b[11]=P_ROL64((a)[7]^_d2,6); _b[21]=P_ROL64((a)[8]^_d3,55); _b[6]=P_ROL64((a)[9]^_d4,20); \
  _b[7]=P_ROL64((a)[10]^_d0,3); _b[17]=P_ROL64((a)[11]^_d1,10); _b[2]=P_ROL64((a)[12]^_d2,43); _b[12]=P_ROL64((a)[13]^_d3,25); _b[22]=P_ROL64((a)[14]^_d4,39); \
  _b[23]=P_ROL64((a)[15]^_d0,41); _b[8]=P_ROL64((a)[16]^_d1,45); _b[18]=P_ROL64((a)[17]^_d2,15); _b[3]=P_ROL64((a)[18]^_d3,21); _b[13]=P_ROL64((a)[19]^_d4,8); \
  _b[14]=P_ROL64((a)[20]^_d0,18); _b[24]=P_ROL64((a)[21]^_d1,2); _b[9]=P_ROL64((a)[22]^_d2,61); _b[19]=P_ROL64((a)[23]^_d3,56); _b[4]=P_ROL64((a)[24]^_d4,14); \
  (a)[0]=_b[0]^((~_b[1])&_b[2]); (a)[1]=_b[1]^((~_b[2])&_b[3]); (a)[2]=_b[2]^((~_b[3])&_b[4]); (a)[3]=_b[3]^((~_b[4])&_b[0]); (a)[4]=_b[4]^((~_b[0])&_b[1]); \
  (a)[5]=_b[5]^((~_b[6])&_b[7]); (a)[6]=_b[6]^((~_b[7])&_b[8]); (a)[7]=_b[7]^((~_b[8])&_b[9]); (a)[8]=_b[8]^((~_b[9])&_b[5]); (a)[9]=_b[9]^((~_b[5])&_b[6]); \
  (a)[10]=_b[10]^((~_b[11])&_b[12]); (a)[11]=_b[11]^((~_b[12])&_b[13]); (a)[12]=_b[12]^((~_b[13])&_b[14]); (a)[13]=_b[13]^((~_b[14])&_b[10]); (a)[14]=_b[14]^((~_b[10])&_b[11]); \
  (a)[15]=_b[15]^((~_b[16])&_b[17]); (a)[16]=_b[16]^((~_b[17])&_b[18]); (a)[17]=_b[17]^((~_b[18])&_b[19]); (a)[18]=_b[18]^((~_b[19])&_b[15]); (a)[19]=_b[19]^((~_b[15])&_b[16]); \
  (a)[20]=_b[20]^((~_b[21])&_b[22]); (a)[21]=_b[21]^((~_b[22])&_b[23]); (a)[22]=_b[22]^((~_b[23])&_b[24]); (a)[23]=_b[23]^((~_b[24])&_b[20]); (a)[24]=_b[24]^((~_b[20])&_b[21]); \
  (a)[0] ^= (rc); \
} while(0)
#define SYM_EVAL_R1R2_Z7(lane_idx, in_c10, in_c12, out_cost) do { \
  uint32_t _co = 0u; \
  uint64_t _sv[25], _sc[25], _tv[25], _tc[25], _c1v[5], _c1c[5], _d1v[5], _d1c[5]; \
  _sv[0]=~0ULL; _sc[0]=0ULL; _sv[1]=((lane_idx)==0u)?ACT8_M:Z7_ACT_M; _sc[1]=0ULL; _sv[2]=~0ULL; _sc[2]=0ULL; _sv[3]=0ULL; _sc[3]=b3_0; _sv[4]=0ULL; _sc[4]=b4_0; \
  _sv[5]=~0ULL; _sc[5]=0ULL; _sv[6]=((lane_idx)==1u)?ACT8_M:Z7_ACT_M; _sc[6]=0ULL; _sv[7]=~0ULL; _sc[7]=0ULL; _sv[8]=Z7_ACT_M; _sc[8]=0ULL; _sv[9]=0ULL; _sc[9]=b4_1; \
  _sv[10]=~0ULL; _sc[10]=0ULL; _sv[11]=((lane_idx)==2u)?ACT8_M:Z7_ACT_M; _sc[11]=0ULL; _sv[12]=~0ULL; _sc[12]=0ULL; _sv[13]=0ULL; _sc[13]=b3_2; _sv[14]=0ULL; _sc[14]=b4_2; \
  _sv[15]=~0ULL; _sc[15]=0ULL; _sv[16]=Z7_ACT_M; _sc[16]=0ULL; _sv[17]=~0ULL; _sc[17]=0ULL; _sv[18]=0ULL; _sc[18]=b3_3; _sv[19]=0ULL; _sc[19]=b4_3; \
  _sv[20]=~0ULL; _sc[20]=0ULL; _sv[21]=Z7_ACT_M; _sc[21]=0ULL; _sv[22]=~0ULL; _sc[22]=0ULL; _sv[23]=Z7_ACT_M; _sc[23]=0ULL; _sv[24]=0ULL; _sc[24]=b4_4; \
  SYM_CHI25(_sv, _sc, _tv, _tc, _co); \
  _tc[0] ^= (0x0000000000000001ULL & (~_tv[0])); \
  { uint64_t _q0v, _q0c, _q1v, _q1c, _q2v, _q2c; \
    SYM_XOR(_tv[0] & Z7_ACT_M, _tc[0] & Z7_ACT_M, _tv[5] & Z7_ACT_M, _tc[5] & Z7_ACT_M, _q0v, _q0c, _co); \
    SYM_XOR(_q0v, _q0c, _tv[10] & Z7_ACT_M, _tc[10] & Z7_ACT_M, _q1v, _q1c, _co); \
    SYM_XOR(_q1v, _q1c, _tv[15] & Z7_ACT_M, _tc[15] & Z7_ACT_M, _q2v, _q2c, _co); \
    SYM_XOR(_q2v, _q2c, _tv[20] & Z7_ACT_M, _tc[20] & Z7_ACT_M, _c1v[0], _c1c[0], _co); \
    _c1c[0] = (_c1c[0] & Z7_ACT_M) | ((in_c10) & FRZ57_M); } \
  SYM_COL_XOR(_tv, _tc, 1, _c1v[1], _c1c[1], _co); \
  { uint64_t _p0v, _p0c, _p1v, _p1c, _p2v, _p2c; \
    SYM_XOR(_tv[2] & Z7_ACT_M, _tc[2] & Z7_ACT_M, _tv[7] & Z7_ACT_M, _tc[7] & Z7_ACT_M, _p0v, _p0c, _co); \
    SYM_XOR(_p0v, _p0c, _tv[12] & Z7_ACT_M, _tc[12] & Z7_ACT_M, _p1v, _p1c, _co); \
    SYM_XOR(_p1v, _p1c, _tv[17] & Z7_ACT_M, _tc[17] & Z7_ACT_M, _p2v, _p2c, _co); \
    SYM_XOR(_p2v, _p2c, _tv[22] & Z7_ACT_M, _tc[22] & Z7_ACT_M, _c1v[2], _c1c[2], _co); \
    _c1c[2] = (_c1c[2] & Z7_ACT_M) | ((in_c12) & FRZ57_M); } \
  SYM_COL_XOR(_tv, _tc, 3, _c1v[3], _c1c[3], _co); \
  SYM_COL_XOR(_tv, _tc, 4, _c1v[4], _c1c[4], _co); \
  SYM_XOR(_c1v[4], _c1c[4], P_ROL64(_c1v[1],1), P_ROL64(_c1c[1],1), _d1v[0], _d1c[0], _co); \
  SYM_XOR(_c1v[0], _c1c[0], P_ROL64(_c1v[2],1), P_ROL64(_c1c[2],1), _d1v[1], _d1c[1], _co); \
  SYM_XOR(_c1v[1], _c1c[1], P_ROL64(_c1v[3],1), P_ROL64(_c1c[3],1), _d1v[2], _d1c[2], _co); \
  SYM_XOR(_c1v[2], _c1c[2], P_ROL64(_c1v[4],1), P_ROL64(_c1c[4],1), _d1v[3], _d1c[3], _co); \
  SYM_XOR(_c1v[3], _c1c[3], P_ROL64(_c1v[0],1), P_ROL64(_c1c[0],1), _d1v[4], _d1c[4], _co); \
  uint64_t _rc13 = P_ROL64(_c1c[3], 1); \
  SYM_TR0(_tv,_tc,_d1v,_d1c, 0,0, 0, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 1,1,10, 1, _sv,_sc,_co); \
  SYM_TR_CM2(_tv,_tc,_d1v,_d1c, 2,20,62, cm0, c02, c03, _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 3,3, 5,28, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 4,4,15,27, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 5,0,16,36, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 6,1, 1,44, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 7,2,11, 6, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 8,3,21,55, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 9,4, 6,20, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,10,0, 7, 3, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,11,1,17,10, _sv,_sc,_co); \
  SYM_TR_CM2(_tv,_tc,_d1v,_d1c,12, 2,43, cm2, c02, c23, _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,13,3,12,25, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,14,4,22,39, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,15,0,23,41, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,16,1, 8,45, _sv,_sc,_co); \
  SYM_TR_CM2(_tv,_tc,_d1v,_d1c,17,18,15, cm3, c03, c23, _rc13, _sv,_sc,_co); \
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
uint32_t g_pre_out_lane;
uint32_t g_pre_out_score;
uint64_t g_pre_out_s1[25];
uint64_t g_pre_out_c10;
uint64_t g_pre_out_c12;
static uint64_t g_top_ctr[TOPK];
static uint32_t g_top_sc[TOPK];
static uint32_t g_top_ws[TOPK];
void preproc_mine_m1(void) {
  uint32_t top_cnt = 0u;
  for (uint64_t ctr = 0ULL; ctr < PRE_N; ctr += 1ULL) {
    uint64_t a[25] = {0ULL};
    a[0] = ctr;
    for (uint32_t rd = 0u; rd < PRE_ROUNDS; rd += 1u) { KECCAK_PRE_ROUND(a, P_RC[rd]); }
    if ((((a[21] ^ a[16]) >> 56) & 1ULL) == 0ULL) continue;
    uint64_t r0 = P_ROL64((a[18] ^ (~a[23])) & (~P_FM3), 21) & FRZ57_M;
    uint64_t r2 = P_ROL64((a[19] ^ (~a[24])) & (~P_FM4),  8) & FRZ57_M;
    uint64_t r3 = P_ROL64((a[17] ^ (~a[22])) & (~P_FM2), 15) & FRZ57_M;
    uint32_t _p0, _p2, _p3, _por;
    P_POP64(r0, _p0); P_POP64(r2, _p2); P_POP64(r3, _p3); P_POP64(r0 | r2 | r3, _por);
    uint32_t ws = _p0 + _p2 + _p3;
    uint32_t sc = ws + (_por << 1);
    if (top_cnt < TOPK) {
      g_top_ctr[top_cnt] = ctr; g_top_sc[top_cnt] = sc; g_top_ws[top_cnt] = ws; top_cnt += 1u;
    } else {
      uint32_t wi = 0u;
      for (uint32_t k = 1u; k < TOPK; k += 1u) {
        if (g_top_sc[k] > g_top_sc[wi] || (g_top_sc[k] == g_top_sc[wi] && g_top_ws[k] > g_top_ws[wi])) wi = k;
      }
      if (sc < g_top_sc[wi] || (sc == g_top_sc[wi] && ws < g_top_ws[wi])) {
        g_top_ctr[wi] = ctr; g_top_sc[wi] = sc; g_top_ws[wi] = ws;
      }
    }
  }
  /* Stage 2: Exact Z7-57 3-pass bitwise coordinate descent over top-K candidates */
  uint32_t global_best = 0xFFFFFFFFu;
  for (uint32_t ci = 0u; ci < top_cnt; ci += 1u) {
    uint64_t a[25] = {0ULL};
    a[0] = g_top_ctr[ci];
    for (uint32_t rd = 0u; rd < PRE_ROUNDS; rd += 1u) { KECCAK_PRE_ROUND(a, P_RC[rd]); }
    uint64_t s16 = a[16], s17 = a[17], s18 = a[18], s19 = a[19];
    uint64_t s20 = a[20], s21 = a[21], s22 = a[22], s23 = a[23], s24 = a[24];
    uint64_t d0 = ~s20, d1 = ~s21, d2 = ~s22, d3 = ~s23, d4 = ~s24;
    d1 = (d1 & 0x01FFFFFFFFFFFFFFULL) | ((s16 ^ 0x8600000000000000ULL) & 0xFE00000000000000ULL);
    d2 = (d2 & (~P_FM2)) | (s17 & P_FM2);
    d3 = (d3 & (~P_FM3)) | (s18 & P_FM3);
    d4 = (d4 & (~P_FM4)) | (s19 & P_FM4);
    uint32_t par; P_POP64(d0 ^ d1 ^ d2 ^ d3 ^ d4, par);
    if ((par & 1u) != 0u) d0 ^= 0x0000020000000000ULL;
    uint64_t b3_3 = P_ROL64(s17 ^ d2, 15), b3_0 = P_ROL64(s18 ^ d3, 21), b3_2 = P_ROL64(s19 ^ d4, 8);
    uint64_t b4_2 = P_ROL64(s20 ^ d0, 18), b4_4 = P_ROL64(s21 ^ d1, 2), b4_1 = P_ROL64(s22 ^ d2, 61);
    uint64_t b4_3 = P_ROL64(s23 ^ d3, 56), b4_0 = P_ROL64(s24 ^ d4, 14);
    uint64_t m0 = b3_0 & Z_CANCEL_M, m2 = b3_2 & Z_CANCEL_M, m3 = b3_3 & Z_CANCEL_M;
    uint64_t cm0 = m0 & (~m2) & (~m3), cm2 = (~m0) & m2 & (~m3), cm3 = (~m0) & (~m2) & m3;
    uint64_t c02 = m0 & m2 & (~m3), c03 = m0 & (~m2) & m3, c23 = (~m0) & m2 & m3;
    for (uint32_t li = 0u; li < 3u; li += 1u) {
      uint64_t c10 = FRZ57_M, c12 = FRZ57_M;
      uint32_t best_cd, cand_cd;
      SYM_EVAL_R1R2_Z7(li, c10, c12, best_cd);
      for (uint32_t pass = 0u; pass < 3u; pass += 1u) {
        uint32_t imp = 0u;
        uint64_t bit = 4ULL;
        for (uint32_t z = 2u; z < 59u; z += 1u) {
          SYM_EVAL_R1R2_Z7(li, c10 ^ bit, c12, cand_cd);
          if (cand_cd < best_cd) { best_cd = cand_cd; c10 ^= bit; imp = 1u; }
          bit <<= 1;
        }
        bit = 4ULL;
        for (uint32_t z = 2u; z < 59u; z += 1u) {
          SYM_EVAL_R1R2_Z7(li, c10, c12 ^ bit, cand_cd);
          if (cand_cd < best_cd) { best_cd = cand_cd; c12 ^= bit; imp = 1u; }
          bit <<= 1;
        }
        if (imp == 0u) break;
      }
      if (best_cd < global_best) {
        global_best = best_cd;
        g_pre_out_ctr = g_top_ctr[ci];
        g_pre_out_lane = li;
        g_pre_out_score = g_top_sc[ci];
        g_pre_out_c10 = c10;
        g_pre_out_c12 = c12;
        for (uint32_t i = 0u; i < 25u; i += 1u) g_pre_out_s1[i] = a[i];
      }
    }
  }
}
```
