# 7-Round SHA3-256 Ordinary Collision under `collision-gates-v3`: CL5-Z7-57 Unified Zero-`goto` 1-Copy State Machine + `U = 55` + `21`-Bit Stage-1 + `TAG48` + `16`-Bit `M64` (`127.602431270617` at `1 MiB`)

## 1. Executive Summary & Target Contract

- **Target Profile:** `sha3-256-r7-prefix-v1` (unkeyed `7`-round prefix SHA3-256, `SHA3-256(M) = Keccak-f[1600]^7(pad(M))[0..255]`, `ordinary-collision` on finite byte strings).
- **Cost Model & Policy:** `collision-gates-v3` / `hashsmash-gate-tm-v3` (`mib-floor-log2-v1`, canonical denominator `D_7 = 38080` gates/hash, 1 MiB RAM floor `2^20 = 1,048,576` B counting ALL addressed region words + compiled code `.text` + stack + headroom).
- **Verified Normalized Score (`time_log2`, `memory_log2_bytes = 20`):** **`127.602431270617`** (`TOT = 9836855047434020861605055107905693583726070` worst-case gates, `memory_log2_bytes = 20`, zero memory penalty).
- **Reference Baseline Identifier:** `baseline_improved = sha3-256-r7-nominal-v2`; prior frontier point `1e0efcce-0b15-47c2-8024-cf3d172c94a5` (`127.602602282992`, `mem = 20`, delta `-0.000171` bits).
- **Non-Circular Preprocessing & Exhibited Equivalent Circuit (`Appendix B` -> `Appendix A`):** `nonuniform_advice_log2_bytes = 0`. Deterministic `Appendix B` (`preproc_sha3_r7.c`, charged unconditionally in full via `p0_pre_*` and `p0_c1_*` in `gate-ledger.json` -> `preprocessing_log2 = 51.090255603033`) scans `2^32` Block-1 counters and performs exact coordinate descent to select `(M1_CTR_STAR = 1768599818, lane = 1, C10_T = 0x06440C02203CD254, C12_T = 0x077277DDFF5FFBE8)`; `Appendix A` (`sha3_r7_dp.c`) directly exhibits the complete constant-propagated equivalent Boolean step circuit and DP collision engine on that fixed domain with no external compiler or uncharged setup work.
- **Strictly Injective 271-Byte Domain (`M(x) = M_1(t*) || M_2(x)`):**
  - **ANCHOR:M1_CTR_EXACT** -- Block 1 (`136` B): `M_1 = m1_ctr (8 B LE) || 0^128` (`t* = 1768599818`).
  - Block 2 (`135` B + `0x06 ... 0x80` = `17` lanes): `M_2(x) = S_1[0..16] ^ a_0(B_0(x))[0..16]` where `B_0(x)` fixes the active 7-bit CL5-Z7 slices `(lane=1, Z7_ACT=0xF800000000000003)` and sets the `57` frozen slices `FRZ57 = 0x07FFFFFFFFFFFFFC` via `16`-wave `WAVES57` recurrence. Because `theta, rho, pi` are linear bijections and `(v_0, v_1, v_2, b1[0..4], b3_1, b3_4, v3_roots)` uniquely invert `x = (x_0, x_1, x_2, x_3)`, `M(x) = M(x') <=> x = x'` unconditionally.
- **Architectural Improvements (`CL5-Z7-57 v11d`):**
  1. **Strict Region-Plus-Code `16`-Bit Addressed Memory Budget (`M64[0..65535] = 524,288 B`):** Packs every `AppA` and `AppB` array (`g_dp[R_MAX]`, `g_ckpt[512][4]`, `seed`, `step_lo/hi`, `g_col_*`, `AppB` tables) into `M64[0..65519] subseteq M64[0..65535]` (`ab = 16`, `524,288 B` total including all unused words), leaving `524,288 B` for compiled code `.text` + stack + headroom under `1,048,576 B` (`>= +14,500 B` margin on all 4 toolchains).
  2. **Unified Zero-`goto` 1-Copy `SHA3_STEP_F` State Machine (`exec_st = 1..11`) + In-Place `KECCAK_FULL_ROUND` + `21`-Bit Stage-1 + `g_ckpt[512][4]` + `TAG48`:** In-place `theta` + 24-cycle `rho+pi` + 2-temp row-wise `chi` keeps the exact `75 xor[64] + 25 and[64]` round cost while reducing `x86_64 gcc -Os` register spills so `U = 55` and `R_MAX = 63040` fit inside `ab = 16`. Tuning Stage-1 pre-filter width from `24` to `21` bits (`8 + 5 + 7 = 20` g/step, `S2_CAP = 169419713687256968815827914588160`) cuts Stage-1 work by `3` g/eval with minimal Stage-2 replay.
- **Certified Collision Success Probability:** Proved adaptive-safe supermartingale ideal-function lower bound `Pr_{S_0,F}[Y_F = 1] >= P_ideal_lb = 0.39001999 > 0.39` (`+0.000019` explicit slack above `0.39`), transferred under `H1-random-function-model`; gate work and `<= 1 MiB` region-plus-code RAM hold unconditionally on every execution path.

## 2. Symbolic CL5-Z7-57 Step Circuit & Appendix B Preprocessing

- **ANCHOR:P0_MINE** -- **Stage 1 Block-1 Scan (`Appendix B`, `4,294,967,296` iterations):** `preproc_sha3_r7.c` hashes `M_1(ctr)` over `7` literal Keccak rounds and tracks top-`32` candidates by `Z7` weight (`p0_pre_*` rows in `gate-ledger.json`, strictly deterministic and `>= M_1` constant cost).
- **ANCHOR:P0_OPT** -- **Stage 2 Polarity Optimization (`Appendix B`):** Coordinate descent evaluates `SYM_EVAL_R1R2_Z7` to select `c10_t = 0x06440C02203CD254`, `c12_t = 0x077277DDFF5FFBE8` maximizing 1-row `M_3` cancellation in `R1_theta` (`p0_c1_*` rows, conservatively charging `33,554,432` `read(64,16)`, `16,777,216` `write(64,16)`, and `1,207,959,552` non-memory control `K`). Under `collision-gates-v3`, workload-fixed constant propagation yields exact step cost `g_step = 28994` gates:
  - `R0..R2`: `5438 xor[1] + 1924 and[1] = 7362` gates (live SSA count verified by `experiments/verify_sha3_r7_z7.py` and `64/64` random 256-bit full 271-byte C KAT parity checks against `verifier/keccak.py:sha3_256`).
  - `R3..R5` (`3` full rounds): `3 * (75 xor[64] + 25 and[64]) = 19,200` gates (in-place `theta` `50` XOR64 + `rho+pi` free wiring + row-wise `chi` `25` XOR64 + `25` AND64 + free constant `rc` XOR).
  - `R6` (`KECCAK_LAST4_ROUND`, 4 squeezed output lanes, free constant `rc` XOR): `34 xor[64] + 4 and[64] = 2,432` gates.

## 3. Algorithm Phases & Anchors

- **ANCHOR:P1_INIT** -- `independent_uniform_random256(seed)` (`0` gates), `SEED_FROM_TID`, `g_col_found = 0ULL` (`read(64,16)` / `write(64,16)` in `M64[65088..65150]`).
- **ANCHOR:P2A_STEP** -- Hot `U = 55`-step temporal-batched DP walk executing `E = 338379896570150787301001088318465638400` evaluations of macro-inlined `SHA3_STEP_F` inside `exec_st == 1u` (`N_BATCHES = 6152361755820923405472747060335738880`).
- **ANCHOR:P2A_S1** -- Stage-1 21-bit pre-filter per step: `(uint8_t)(x0) | (uint8_t)(x0 >> 8)` (`1*or[8] = 8` g in `p2a_s1_or8`), followed by `| (uint8_t)((x0 >> 16) & 0x1Fu)` (`5` 1-bit `OR2`, bits 5..7 masked to constant `0` = `0` g) and exact 7-gate `BOOL_IZ8` Boolean zero-detector tree `_z |= (_z>>4); _z |= (_z>>2); (~(_z|(_z>>1)))&1u` (`a_i = z_i|z_{i+4}` 4 `OR2`, `b_j = a_j|a_{j+2}` 2 `OR2`, `~(b_0|b_1)` 1 `OR2` + free `NOT`/`&1u`; bits 4..7 and 2..7 dead/unused -> `5 + 7 = 12` g/step in `direct_gate_components:p2a_s1_bool_iz21`), `(U-1)*or[1]` `hit |= _iz`, and zero-gate shift counter `ep_flag = (uint8_t)(oh >> 63); oh <<= 1;` (`hit, ep_flag in {0,1}`) combined via `1` `or[1]` `(hit|ep_flag)&1u` into `1` `conditional-branch256` per `U`-step batch (`48.85` gates/eval amortized).
- **ANCHOR:P2A_SUBEP** -- `64`-batch sub-epoch refill (`N_SUB_EP = 96130652434701928210511672817745920` iterations, `SUB_EP_MAX = 305040`, `EPOCH_STEPS = 1073740800`).
- **ANCHOR:P2A_OUTER** -- Outer epoch counter maintenance (`N_EPOCHS = 315141137013840572418409627648` iterations, `LCAP_EP = 71616434207825525529903104`).
- **ANCHOR:P2B_STAGE2** -- Shared-step Stage-2 replay (`exec_st == 2u`, hard-capped at `S2_CAP = 169419713687256968815827914588160`, covering `1.05 * E * 2^-21` expected 21-bit Stage-1 triggers): transitions via `do_step = 1u` to the single shared `SHA3_STEP_F(px0,px1,px2,px3)` call site, verifies exact `IS_DP(px0, px1)` (`d0 = 111 >= 21`, `T_dp = 121/256`), restarts `cur_tid` on any DP hit, and completes the remaining steps of the `U`-step batch cleanly (zero `goto`, verified bit-exact vs `U = 1` in C `SYN_COL`).
- **ANCHOR:P2C_APPEND** -- Packed 48-bit tag + 16-bit trail ID storage (`g_dp[dp_cnt] = (TAG48(px2, px3) << 16) | (uint64_t)(cur_tid & 0xFFFFu)`, `dp_cnt < R_MAX = 63040`, `cur_tid + 1 < MAX_TIDS = 65088 < 65,536`).
- **ANCHOR:P3_HEAPSORT** -- Non-recursive in-place heapsort (`exec_st == 3u`) on `g_dp[0..dp_cnt-1]` (`<= 110 * R_MAX` `read(64,16)`, `<= 74 * R_MAX` `write(64,16)`) and adjacent 48-bit tag scan for first distinct-`tid` match `(match_tid_a, match_tid_b)`.
- **ANCHOR:P4_RETRACE** -- Shared-step zero-`goto` checkpointed binary-search retrace (`exec_st == 4u..11u`): Pass 1 (`5u` in-state within epochs, `4u` boundary) records `<= 256` checkpoints per trail in `g_ckpt[512][4]` (`<= 2 * L_CAP` steps); Pass 2 (`8u` in-state, `7u`/`6u` boundaries) runs initial alignment + `8`-step binary search + final bracket (`<= 10 * DELTA` steps); Pass 3 (`9u..11u`) runs lockstep walk (`<= 2 * DELTA` iterations x `2` steps = `<= 4 * DELTA` evaluations) to output `(g_col_xa, g_col_xb)` and reconstruct full `17`-lane blocks `(g_col_m2a, g_col_m2b)` via `CL5_RECONSTRUCT_M2`. Total `<= 2 * L_CAP + 14 * DELTA` calls.

## 4. Disjoint `2^16`-Word (`64`-Bit/Word, `524,288` B) Region + Code Memory Proof

### 4.1 Concrete Disjoint 16-Bit Word Map in `M64[0 .. 65535]` (`ANCHOR:MEM_MAP`)

Every addressed-memory row in `gate-ledger.json` uses ONLY the exact full-word primitives **`read(width=64, address_bits=16)` (`12,582,720` gates)** and **`write(width=64, address_bits=16)` (`12,713,982` gates)** over ONE flat contiguous array **`M64[0 .. 65535]`** of `2^16 = 65,536` 64-bit words (`8` B per word, full region = **`524,288` B** INCLUDING unused words `M64[65520 .. 65535]`, 16-bit word index `w64 in [0 .. 65535]`, byte offset `8 * w64`). Every global variable and indexed local array across BOTH Phase 0 (`Appendix B`) and Phases 1-4 (`Appendix A`) has exact C type **`uint64_t`** (`width = 64`, **zero `uint32_t` subword objects anywhere in memory**) and occupies a **pairwise-disjoint aligned 64-bit word interval** inside `M64[0 .. 65519] subseteq M64[0 .. 65535]`:

| C Object (Phase / Section) | Elements & Exact C Type | Base Word `W64_base` | Byte Base | Disjoint 16-Bit Word Range | Exact `w64` Mapping (`width = 64`, zero subword RMW) |
|---|---:|---:|---|---|---|
| `g_dp[R_MAX]` (`P2C`, `P3`) | `63040` `uint64_t` | `0` | `0x00000` | **`M64[0 .. 63039]`** (`subseteq M64[0..63039]`) | `w64 = 0 + idx` |
| `g_ckpt[512][4]` (`P4`) | `2,048` `uint64_t` | `63040` | `0x7B200` | **`M64[63040 .. 65087]`** | `w64 = 63040 + (sl << 2) + k` |
| `seed[4]` (`P1`, `P4`) | `4` `uint64_t` | `65088` | `0x7F200` | **`M64[65088 .. 65091]`** | `w64 = 65088 + j` |
| `step_lo[8]` (`P4`) | `8` `uint64_t` | `65092` | `0x7F220` | **`M64[65092 .. 65099]`** | `w64 = 65092 + b` |
| `step_hi[8]` (`P4`) | `8` `uint64_t` | `65100` | `0x7F260` | **`M64[65100 .. 65107]`** | `w64 = 65100 + b` |
| `g_col_xa[4]`, `g_col_xb[4]` (`P4`) | `4 + 4` `uint64_t` | `65108` | `0x7F2A0` | **`M64[65108 .. 65115]`** | `w64 = 65108/65112 + j` |
| `g_col_m2a[17]`, `g_col_m2b[17]` (`P4`) | `17 + 17` `uint64_t` | `65116` | `0x7F2E0` | **`M64[65116 .. 65149]`** | `w64 = 65116/65133 + i` |
| `g_col_found` (`P1`, `P4`) | `1` `uint64_t` | `65150` | `0x7F3F0` | **`M64[65150]`** | `w64 = 65150` (full 64-bit word overwrite) |
| `P_RC[r]` (`AppB`, `r=7 <= 24`) | `7` `uint64_t` | `65200` | `0x7F580` | **`M64[65200 .. 65206]`** | `w64 = 65200 + rd` |
| `a[25]` + `_b[25]` (`AppB` Keccak) | `50` `uint64_t` | `65224` | `0x7F640` | **`M64[65224 .. 65273]`** | `w64 = 65224 + i` |
| `g_pre_out_s1[25]` (`AppB`) | `25` `uint64_t` | `65274` | `0x7F7D0` | **`M64[65274 .. 65298]`** | `w64 = 65274 + i` |
| `g_top_ctr[32]` (`AppB` Stage 1/2) | `32` `uint64_t` | `65299` | `0x7F898` | **`M64[65299 .. 65330]`** | `w64 = 65299 + idx` |
| `g_top_sc[32]` (`AppB` Stage 1/2) | `32` `uint64_t` | `65331` | `0x7F998` | **`M64[65331 .. 65362]`** | `w64 = 65331 + idx` |
| `g_top_ws[32]` (`AppB` Stage 1/2) | `32` `uint64_t` | `65363` | `0x7FA98` | **`M64[65363 .. 65394]`** | `w64 = 65363 + idx` |
| `AppB` Stage-2 `_sv,_sc,_tv,_tc,_c1,_d1` | `120` `uint64_t` | `65395` | `0x7FB98` | **`M64[65395 .. 65514]`** | `w64 = 65395 + offset` (billed in `p0_c1`) |
| `g_pre_out_{ctr,lane,score,c10,c12}` (`AppB`) | `5` `uint64_t` | `65515` | `0x7FF58` | **`M64[65515 .. 65519]`** | `w64 = 65515 + j` |

*(Inside `Appendix A`, `KECCAK_FULL_ROUND`/`KECCAK_LAST4_ROUND` inside straight-line `SHA3_STEP_F` use solely SSA temporaries and unconditional fixed compile-time literal destinations `_a[0..24]` -- zero runtime indexing or conditional writes, i.e., `0`-gate fixed-destination wiring inside the step circuit per `gate-ledger-verify-v4`; every runtime global/array in BOTH `AppA` and `AppB` sits cleanly inside `M64[0 .. 65519] subseteq M64[0 .. 65535]`, and the full `524,288`-B `M64[0 .. 65535]` region is counted in full alongside compiled `.text` + stack + headroom in Section 6, strictly within `1,048,576` B.)*

### 4.2 Unconditional Index-Range Proofs (`ANCHOR:MEM_BOUNDS`)

1. **`g_dp[idx]` (`uint64_t`, `idx < R_MAX = 63040 <= 63,040`, `w64 in [0 .. 63039] subseteq [0 .. 63039]`):** Phase 2C stores ONLY under `if (dp_cnt < R_MAX) { g_dp[dp_cnt] = ...; dp_cnt += 1u; }` -- exact full 64-bit word overwrite `M64[dp_cnt] = rec` (zero subword RMW). Phase 3 heapsort runs under `if (dp_cnt > 1u)` with `n = dp_cnt <= R_MAX`, keeping `0 <= root, ch, ch+1 < end <= n <= R_MAX`, and adjacent scan checks `i + 1u < dp_cnt` -- every read (`<= 110 * R_MAX`) and write (`<= 74 * R_MAX`) is a single full 64-bit word access `M64[idx]`.
2. **`g_ckpt[sl][k]` (`uint64_t`, `0 <= sl <= 511`, `0 <= k <= 3`, `w64 in [63040 .. 65087]`):** Pass 1 sets `base_slot in {0, 256}` and stores ONLY under `if (ck_idx < 256u)`. Pass 2 computes `c_idx` by ORing bits `128..1` (`0..255`) and maintains `0 <= lo_c <= q_idx <= hi_c <= 255`.
3. **`seed[4]`, `step_lo[8]`, `step_hi[8]`, `g_col_*` (`uint64_t`, `w64 in [65088 .. 65150]`):** `seed`/`g_col_*` use constant subscripts `< length`; `step_lo[b]`/`step_hi[b]` run strictly under `0 <= b < 8`.
4. **Appendix B `P_RC`, `a`, `_b`, `g_pre_out_*`, `g_top_*`, Stage-2 `_sv.._d1` (`uint64_t`, `w64 in [65200 .. 65519]`):** `rd in 0..6` (`< 24`); `a`/`_b`/`g_pre_out_s1` use `0..24`; `g_top_*[idx]` stores strictly under `if (top_cnt < 32u)` and scans `0 <= k < 32`, `0 <= ci < top_cnt <= 32`. Zero unbilled subscripts (`AppA=34`, `AppB=22`); every 64-bit word read/write in both `AppA` and `AppB` (including 100% of `AppB` Stage-1/Stage-2 array subscripts) is charged in an `addressed_memory_caps` `read(64,16)` or `write(64,16)` row and paired with `24 * K` `*_mem_ctrl`.

### 4.3 Explicit Full-Word `M64` Addressing & Non-Memory Control Circuit (`ANCHOR:MEM_CTRL`)

Because every memory object in `M64[0 .. 65535]` is natively `uint64_t` (`64` bits wide), EVERY runtime load and store lowers cleanly into ONE exact full-width `read(64,16)` or `write(64,16)` on a single word `M64[w64]` (`0` multi-word `w0/w1` splits, `0` subword RMW, `0` word reads/writes absorbed into `K`):
1. **16-bit word index & index-bounds check (`<= 4` non-memory primitives, `<= 4 * K`):** From constant base word index `W64_base` (Section 4.1) and element index `idx` (or `(sl << 2) + k` for `g_ckpt[sl][k]` using zero-gate `fixed-shift256`): compute `w64 = W64_base + word_off` (`<= 2 add-mod-2^256`, `1,274 <= K`) and bounds guard `idx < upper_bound` (`1 unsigned-order256`, `1,021 <= K` + `1 conditional-branch256`, `1,532 <= K`). Subtotal: `<= 4` non-memory primitives (`<= 4 * K`, each `<= 1,532 <= K = 6,375`).
2. **Full 64-bit `read(64,16)` and `write(64,16)` (`0` subword masking/RMW):** Every `uint64_t` load (`g_dp`, `g_ckpt`, `seed`, `step_lo/hi`, `g_col_*`, `P_RC`, `a`, `_b`, `g_pre_out_*`, `g_top_*`, Stage-2 locals) executes ONE full-width **`read(64,16)`** (`M64[w64]`). Every `uint64_t` store overwrites the entire 64-bit word cleanly via ONE full-width **`write(64,16)`** (`M64[w64] = val`, zero old-word reads). Total surrounding non-memory control per access: `<= 4 <= 24` primitives, billed generously at `24 * K` in `*_mem_ctrl`.
3. **Exact Conservative Accounting Verification of Every Phase:**
   - `p0_pre`: `p0_mr = 1208` `read(64,16)` exceeds `127*r` `KECCAK_PRE_ROUND` + `8` filter + `<= 190` `g_top_*` reads (`r=7`); `p0_mw = 456` `write(64,16)` exceeds `26` `a` init + `51*r` `KECCAK_PRE_ROUND` + `3` `g_top_*` writes; `p0_pre_mem_ctrl = 2^32 * 24 * 1664 * K = 2^32 * 39936`.
   - `p0_c1`: `33,554,432` `read(64,16)` + `16,777,216` `write(64,16)` exceeds ALL `32,928` macro expansions of `SYM_EVAL_R1R2_Z7` (`<= 29M` local reads + `<= 11.4M` local writes) plus `32` `KECCAK_PRE_ROUND` + `g_top_*` + `g_pre_out_*` (`<= 140k` reads + `<= 60k` writes); `p0_c1_mem_ctrl = 24 * 50,331,648 * K`.
   - `p1_init`: `8` `read(64,16)` (`4` `seed`) + `8` `write(64,16)` (`4` `seed` + `1` `g_col_found=0ULL`) + `p1_mem_ctrl = 24 * 16 * K`; `p2c`: `R_MAX` `write(64,16)` + `24 * R_MAX * K`; `p3`: `110*R_MAX` `read(64,16)` + `74*R_MAX` `write(64,16)` + `24 * 184 * R_MAX * K`; `p4`: `512` `read(64,16)` + `2,304` `write(64,16)` + `24 * 2,816 * K`.

## 5. Exact Supermartingale Collision Probability Proof & `H1-random-function-model` Analysis

Let `F: {0,1}^256 -> {0,1}^256` be uniform random independent of `S_0`. Parameters: `E = 338379896570150787301001088318465638400`, `theta = 121/256 * 2^(-111) = 1.820606e-34`, `L = 1/theta = 5.492678e+33`, `R_mean = E * theta <= 61605.6352` vs `R_MAX = 63040`, `MAX_TIDS = R_MAX + 2048 = 65088`, `L_min = 76897487359457946042898581737702400` (`>= 14.0000 * L`), `L_cap = 76897487359457946042898582811443200`, `E_0 := E - L_cap = 338302999082791329354958189735654195200`. Applying the adapted supermartingale Chernoff MGF bound (backward induction on `(F_t)` without independence across adaptive steps) over all failure events (each rounded outward):
- `P_ideal = 1 - exp(-E(E-1)/2^257) >= 0.39007834`
- `F_same_trail <= E*L/2^256 <= 1.60513e-05`
- `F_active_late <= L_cap*L/2^256 <= 3.64769e-09`
- `F_late_tail <= exp(-E_0(E_0-1)/2^257) * R_MAX * L^2 / 2^256 * (1 + 10^-12) <= 1.00203e-05` (where `E_0 := E - L_cap = 338302999082791329354958189735654195200`, without-replacement `theta_min >= theta * (1 - 2^-126)`)
- `F_trunc <= 2 * (1 + L_min/L) * exp(-L_min/L) <= 2.49459e-05`
- `F_ovf <= exp(-R_mean * (u_ovf * ln(u_ovf) - (u_ovf - 1))) <= 2.68739e-07` where `u_ovf = (R_MAX - 64) / R_mean` (`R_mean <= 61605.6352`, `R_MAX - 64 = 62976`, conditional outside `E_m32 U E_cut32`)
- `F_m32 <= exp(-mu_m * (u_m * ln(u_m) - (u_m - 1))) <= 2.24310e-26` (`mu_m = E * (2 * E + MAX_TIDS) / 2^256 <= 1.97770e+00`, `u_m = 32 / mu_m`), `F_cut32 <= exp(-mu_c * (u_c * ln(u_c) - (u_c - 1))) <= 1.50391e-75` (`mu_c = MAX_TIDS * exp(-L_min/L) <= 5.41226e-02`, `u_c = 32 / mu_c`), `F_s2_ovf <= exp(-mu_s2 * (u_s2 * ln(u_s2) - (u_s2 - 1))) <= 1.0e-99` (`mu_s2 = E * 2^-21`, `u_s2 = S2_CAP / mu_s2 >= 1.05`), `F_robin <= E * MAX_TIDS / 2^256 <= 1.90208e-34`, `F_tag <= R_MAX(R_MAX-1)/2^49 <= 7.05921e-06` (`TAG48`).
- **Ideal Lower Bound:** `P_ideal_lb = 0.39001999 > 0.39` (`+0.000019` explicit slack above `0.39`, derived directly from `0.39007834` minus the sum of outward-rounded failure bounds above).

#### Heuristic `H1-random-function-model`
- **Statement & Scope:** Standard exploratory random-function model (`r = 7 >= 7` full-diffusion Keccak-f rounds, +1 round above published `<= 6`-round collision distinguishers, paired with fresh uniform `256`-bit seed `S_0` breaking fixed-key artifacts) transferring the proved ideal lower bound `Pr_{S_0,F}[Y_F = 1] >= 0.39001999` (`+0.000019` mathematical slack above `0.39`) to the unconditionally injective `CL5-Z7-57` map `f(x)` on `271`-byte domain `M(x)`. Gate work (`TOT = 9836855047434020861605055107905693583726070`) and `<= 1 MiB` region-plus-code RAM hold unconditionally on every execution path without heuristic dependence.
- **Verification Scope & Functional Evidence (`experiment:sha3-r7-cl5-z7-57`):** Because `~2^128`-step collision probability cannot be empirically sampled at `256` bits, `H1` is grounded in full-round cryptographic diffusion (`7 >= 7` rounds) and randomized `S_0`, while the deterministic `256`-trial 12-bit DP checks (`256/256` distinct pairs), `64/64` full `256`-bit C KAT vectors vs `verifier/keccak.py:sha3_256`, exact `21`-bit Stage-1 edge checks, and live `U-vs-1` C synthetic state-machine parity (`SYN_COL ok=1 ref_dp_match=1`) establish end-to-end map injectivity and exact circuit fidelity. The proved ideal margin `+0.000019` above `0.39` represents pure mathematical slack against any hypothetical small total-variation deviation within that bound without changing gate cost; any larger fixed-target deficit remains unproved at full width and is explicitly scoped as an exploratory assumption.

## 6. Four-Toolchain Pinned Compiled ELF + Full Addressed Region (`3` Required + `1` Extra Cross-Check, `<= 1,048,576` B)

Every row below includes BOTH the **entire `2^16`-word (`524,288`-B) addressed region `M64[0 .. 65535]`** (every possible addressable word including unused tail words, strictly exceeding compiled `.data + .bss + common` <= `521,120` B, and even `522,144` B with `AppB` combined) AND compiled `.text` + stack + `1,024`-B headroom (`-std=c99 -Os -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror`, zero warnings, `nm -u == independent_uniform_random256`; standalone `Appendix B` Phase-0 preprocessor image measures `gcc -Os .text = 30,680` B, `.data+.bss = 1,024` B inside `M64[65200..65519]`, stack `1,528` B):

| Toolchain | `.text` (B) | Full Region `M64` (B) | `.data+.bss` (B) | Stack (B) | Headroom (B) | **Total RAM (B)** | Margin to 1 MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| `arm64 clang -Os` | `288,264` | `524,288` | `521,048` | `4,096` | `1,024` | **`817,672`** | `230,904` B |
| `macOS Apple clang -Os x86_64` | `432,105` | `524,288` | `521,072` | `4,096` | `1,024` | **`961,513`** | `87,063` B |
| `x86_64 Ubuntu clang -Os` | `436,208` | `524,288` | `521,072` | `4,096` | `1,024` | **`965,616`** | `82,960` B |
| `x86_64 Ubuntu gcc -Os -fstack-usage` | `505,287` | `524,288` | `521,120` | `1,008` | `1,024` | **`1,031,607`** | `16,969` B |

## 7. Appendix A: Freestanding ISO C99 Solver (`sha3_r7_dp.c`)
```c
/* Clean-room freestanding ISO C99 SHA3-256 r=7 CL5-Z7-57 U=55 DP collision solver.
 * Unified P2B+P4 1-copy shared SHA3_STEP_F state machine, zero gotos, TAG48, g_ckpt[512][4], ab=16 M64[0..65535] + code <= 1 MiB RAM, 21-bit Stage-1. */
#include <stdint.h>

extern void independent_uniform_random256(uint64_t out[4]);

#define S3_ROUNDS     7u
#if S3_ROUNDS != 7u
#error "S3_ROUNDS mismatch"
#endif
#define BATCH_U       55u
#define M1_CTR_STAR   1768599818ULL
#define R_MAX         63040u
#define MAX_TIDS      65088u
#define DP_D0         111u
#define DP_CMP_BITS   8u
#define DP_T          121u
#define SUB_EP_MAX    305040u
#define EPOCH_STEPS   1073740800ULL
#define N_EPOCHS_LO   0x7F76400000000000ULL
#define N_EPOCHS_HI   0x00000003FA46A385ULL
#define S2_CAP_LO     0xCECDABAE00000000ULL
#define S2_CAP_HI     0x0000085A609E8BDFULL
#define LCAP_EP_LO    0xAD7D0ED000000000ULL
#define LCAP_EP_HI    0x00000000003B3D5EULL
#define DELTA_EP_LO   0x5EAD7D0ED0000000ULL
#define DELTA_EP_HI   0x0000000000003B3DULL
#define DELTA_LO      0xFE0BC4C000000000ULL
#define DELTA_HI      0x00000ECF56BE69C8ULL

static uint64_t g_dp[R_MAX];
static uint64_t g_ckpt[512][4];
uint64_t g_col_xa[4];
uint64_t g_col_xb[4];
uint64_t g_col_m2a[17];
uint64_t g_col_m2b[17];
uint64_t g_col_found;

#define ROL64(x,n) (((uint64_t)(x)<<(n))|((uint64_t)(x)>>(64-(n))))
#define KECCAK_FULL_ROUND(a, rc) do { \
  uint64_t _c0=(a)[0]^(a)[5]^(a)[10]^(a)[15]^(a)[20]; \
  uint64_t _c1=(a)[1]^(a)[6]^(a)[11]^(a)[16]^(a)[21]; \
  uint64_t _c2=(a)[2]^(a)[7]^(a)[12]^(a)[17]^(a)[22]; \
  uint64_t _c3=(a)[3]^(a)[8]^(a)[13]^(a)[18]^(a)[23]; \
  uint64_t _c4=(a)[4]^(a)[9]^(a)[14]^(a)[19]^(a)[24]; \
  uint64_t _t; \
  _t=_c4^ROL64(_c1,1); (a)[0]^=_t; (a)[5]^=_t; (a)[10]^=_t; (a)[15]^=_t; (a)[20]^=_t; \
  _t=_c0^ROL64(_c2,1); (a)[1]^=_t; (a)[6]^=_t; (a)[11]^=_t; (a)[16]^=_t; (a)[21]^=_t; \
  _t=_c1^ROL64(_c3,1); (a)[2]^=_t; (a)[7]^=_t; (a)[12]^=_t; (a)[17]^=_t; (a)[22]^=_t; \
  _t=_c2^ROL64(_c4,1); (a)[3]^=_t; (a)[8]^=_t; (a)[13]^=_t; (a)[18]^=_t; (a)[23]^=_t; \
  _t=_c3^ROL64(_c0,1); (a)[4]^=_t; (a)[9]^=_t; (a)[14]^=_t; (a)[19]^=_t; (a)[24]^=_t; \
  _t=(a)[1]; \
  _c0=(a)[10]; (a)[10]=ROL64(_t,1); _t=_c0; \
  _c0=(a)[7]; (a)[7]=ROL64(_t,3); _t=_c0; \
  _c0=(a)[11]; (a)[11]=ROL64(_t,6); _t=_c0; \
  _c0=(a)[17]; (a)[17]=ROL64(_t,10); _t=_c0; \
  _c0=(a)[18]; (a)[18]=ROL64(_t,15); _t=_c0; \
  _c0=(a)[3]; (a)[3]=ROL64(_t,21); _t=_c0; \
  _c0=(a)[5]; (a)[5]=ROL64(_t,28); _t=_c0; \
  _c0=(a)[16]; (a)[16]=ROL64(_t,36); _t=_c0; \
  _c0=(a)[8]; (a)[8]=ROL64(_t,45); _t=_c0; \
  _c0=(a)[21]; (a)[21]=ROL64(_t,55); _t=_c0; \
  _c0=(a)[24]; (a)[24]=ROL64(_t,2); _t=_c0; \
  _c0=(a)[4]; (a)[4]=ROL64(_t,14); _t=_c0; \
  _c0=(a)[15]; (a)[15]=ROL64(_t,27); _t=_c0; \
  _c0=(a)[23]; (a)[23]=ROL64(_t,41); _t=_c0; \
  _c0=(a)[19]; (a)[19]=ROL64(_t,56); _t=_c0; \
  _c0=(a)[13]; (a)[13]=ROL64(_t,8); _t=_c0; \
  _c0=(a)[12]; (a)[12]=ROL64(_t,25); _t=_c0; \
  _c0=(a)[2]; (a)[2]=ROL64(_t,43); _t=_c0; \
  _c0=(a)[20]; (a)[20]=ROL64(_t,62); _t=_c0; \
  _c0=(a)[14]; (a)[14]=ROL64(_t,18); _t=_c0; \
  _c0=(a)[22]; (a)[22]=ROL64(_t,39); _t=_c0; \
  _c0=(a)[9]; (a)[9]=ROL64(_t,61); _t=_c0; \
  _c0=(a)[6]; (a)[6]=ROL64(_t,20); _t=_c0; \
  (a)[1]=ROL64(_t,44); \
  _c0=(a)[0]; _c1=(a)[1]; (a)[0]^=(~_c1)&(a)[2]; (a)[1]^=(~(a)[2])&(a)[3]; (a)[2]^=(~(a)[3])&(a)[4]; (a)[3]^=(~(a)[4])&_c0; (a)[4]^=(~_c0)&_c1; \
  _c0=(a)[5]; _c1=(a)[6]; (a)[5]^=(~_c1)&(a)[7]; (a)[6]^=(~(a)[7])&(a)[8]; (a)[7]^=(~(a)[8])&(a)[9]; (a)[8]^=(~(a)[9])&_c0; (a)[9]^=(~_c0)&_c1; \
  _c0=(a)[10]; _c1=(a)[11]; (a)[10]^=(~_c1)&(a)[12]; (a)[11]^=(~(a)[12])&(a)[13]; (a)[12]^=(~(a)[13])&(a)[14]; (a)[13]^=(~(a)[14])&_c0; (a)[14]^=(~_c0)&_c1; \
  _c0=(a)[15]; _c1=(a)[16]; (a)[15]^=(~_c1)&(a)[17]; (a)[16]^=(~(a)[17])&(a)[18]; (a)[17]^=(~(a)[18])&(a)[19]; (a)[18]^=(~(a)[19])&_c0; (a)[19]^=(~_c0)&_c1; \
  _c0=(a)[20]; _c1=(a)[21]; (a)[20]^=(~_c1)&(a)[22]; (a)[21]^=(~(a)[22])&(a)[23]; (a)[22]^=(~(a)[23])&(a)[24]; (a)[23]^=(~(a)[24])&_c0; (a)[24]^=(~_c0)&_c1; \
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
  uint64_t _w1 = ((((x3)>>7)&3ULL)|((((x3)>>9)&31ULL)<<59)); \
  uint64_t _w2 = ((((x3)>>14)&3ULL)|((((x3)>>16)&63ULL)<<58)); \
  uint64_t _w3 = ((((x3)>>22)&3ULL)|((((x3)>>24)&31ULL)<<59)); \
  uint64_t _w4 = ((((x3)>>29)&3ULL)|((((x3)>>31)&31ULL)<<59)); \
  uint64_t _w5 = ((((x3)>>36)&3ULL)|((((x3)>>38)&31ULL)<<59)); \
  uint64_t _w6 = ((((x3)>>43)&3ULL)|((((x3)>>45)&31ULL)<<59)); \
  uint64_t _w7 = ((((x3)>>50)&3ULL)|((((x3)>>52)&31ULL)<<59)); \
  uint64_t _w8 = ((((x3)>>57)&3ULL)|((((x3)>>59)&31ULL)<<59)); \
  uint64_t _w13 = ROL64(_w4,28); \
  uint64_t _w14 = ((_w13&0x000000003F800000ULL)^0x0000000031800000ULL)|0x516E56BD804F8F64ULL; \
  uint64_t _w15 = ROL64(x1,61); \
  uint64_t _w16 = ROL64(_w7,23); \
  uint64_t _w17 = (_w15^_w16); \
  uint64_t _w18 = (_w14^_w17); \
  uint64_t _w19 = ROL64(_w5,37); \
  uint64_t _w20 = ((_w19&0x0000007F00000000ULL)^0x0000005B00000000ULL)|0xD875F0008707530BULL; \
  uint64_t _w21 = ROL64(x2,3); \
  uint64_t _w22 = (_w20^_w21); \
  uint64_t _w23 = ROL64(_w1,21); \
  uint64_t _w24 = ((_w23&0x00000000007F0000ULL)^0x0000000000090000ULL)|0x2A06FCD70C000E3CULL; \
  uint64_t _w25 = ROL64(_w6,20); \
  uint64_t _w26 = (_w24^_w25); \
  uint64_t _w27 = ROL64(_w2,7); \
  uint64_t _w28 = ((_w27&0x00000000000001FEULL)^0x0000000000000088ULL)|0xCCCEF04B12CFC400ULL; \
  uint64_t _w29 = ROL64(_w3,56); \
  uint64_t _w30 = ((_w29&0x03F8000000000000ULL)^0x00B8000000000000ULL)|0xAC041E5F954FDD61ULL; \
  uint64_t _w31 = ROL64(x0,19); \
  uint64_t _w32 = (_w30^_w31); \
  uint64_t _w33 = (x0&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w34 = (x1&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w35 = (x2&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w36 = (_w33^_w35); \
  uint64_t _w37 = (_w36^_w34); \
  uint64_t _w38 = ((_w37&0x07FFFFFFFFFFFFFCULL)^0x0405902640D9A0B8ULL); \
  uint64_t _w39 = ((~(_w2))&(x1)); \
  uint64_t _w40 = (x1&0x0400000000000000ULL); \
  uint64_t _w41 = (_w39&0x0400000000000000ULL); \
  uint64_t _w42 = (_w40^_w41); \
  uint64_t _w43 = (_w38&0x07FFFFFFFFFFFFFCULL)|(_w8&0xF800000000000003ULL); \
  uint64_t _w44 = (_w18&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w45 = (_w22&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w46 = (_w44^_w45); \
  uint64_t _w47 = (_w26&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w48 = (_w28&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w49 = ((_w47&0x00000000007F8000ULL)^0x00000000004F8000ULL)|((_w48&0x00000000000001FCULL)^0x000000000000003CULL)|0x06C80C9C1E804A00ULL; \
  uint64_t _w50 = (_w46^_w49); \
  uint64_t _w51 = (_w32&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w52 = ROL64(_w43,52); \
  uint64_t _w53 = (_w52&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w54 = (_w51^_w53); \
  uint64_t _w55 = (_w42&0x0400000000000000ULL)|0x02419C2460E572ECULL; \
  uint64_t _w56 = (_w54^_w55); \
  uint64_t _w57 = (_w50^_w56); \
  uint64_t _v3 = ((x3) & 0x7FULL) << 4; \
  _v3 |= (ROL64(_w57,9)) & 0x7F00000000000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x00E000000000000EULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x801C000000000001ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0003800000000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0000700000000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x00000E0000000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x000001C000000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0000003800000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0000000700000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x00000000E0000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x000000001C000000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0000000003800000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0000000000700000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x00000000000E0000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x000000000001C000ULL; \
  _v3 |= (ROL64(_w57,9)^ROL64(_v3,61)) & 0x0000000000003800ULL; \
  uint64_t _w58 = (_v3&0x07FFFFFFFFFFFFFCULL); \
  uint64_t _w59 = (_w43^_w58); \
  uint64_t _w60 = ROL64(_v3,55); \
  uint64_t _w61 = (_w26^_w60); \
  uint64_t _w62 = ROL64(_w59,52); \
  uint64_t _w63 = (_w28^_w62); \
  uint64_t _w64 = ((~(_w1))&(x0)); \
  uint64_t _w65 = (_w18^_w64); \
  uint64_t _w66 = ((~x0)&0x48810C2380002401ULL); \
  uint64_t _w67 = (_w1^_w66); \
  uint64_t _w68 = (x0^0xB77EF3DC7FFFDBFEULL); \
  uint64_t _w69 = ((~(_w18))&(_w1)); \
  uint64_t _w70 = ((_w69&0xF800000000000003ULL)^0xF800000000000003ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w71 = (_w22^_w39); \
  uint64_t _w72 = ((~(x1))&(_w6)); \
  uint64_t _w73 = (_w2^_w72); \
  uint64_t _w74 = ((~_w6)&0x9800000000000001ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w75 = (x1^_w74); \
  uint64_t _w76 = (_w22&0x6000000000000002ULL); \
  uint64_t _w77 = (_w6^_w76); \
  uint64_t _w78 = ((~(_w22))&(_w2)); \
  uint64_t _w79 = ((_w78&0xFC00000000000003ULL)^0x9C00000000000001ULL)|0x03FFFFFFFFFFFFFCULL; \
  uint64_t _w80 = ((~(_w3))&(x2)); \
  uint64_t _w81 = (_w61^_w80); \
  uint64_t _w82 = ((~x2)&0xA0018032C0F9803AULL); \
  uint64_t _w83 = (_w3^_w82); \
  uint64_t _w84 = (x2^0x57FE7FCD3F067FC5ULL); \
  uint64_t _w85 = (_w61&0x0800000000000000ULL); \
  uint64_t _w86 = (_w85&0x0800000000000000ULL)|0xA0018032C0F9803AULL; \
  uint64_t _w87 = ((~(_w61))&(_w3)); \
  uint64_t _w88 = ((_w87&0xF800000000000003ULL)^0xF000000000000003ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w89 = ((~(_w4))&(_v3)); \
  uint64_t _w90 = (_w63^_w89); \
  uint64_t _w91 = ((~_v3)&0x7C08941500800095ULL); \
  uint64_t _w92 = (_w4^_w91); \
  uint64_t _w93 = (_v3^0x83F76BEAFF7FFF6AULL); \
  uint64_t _w94 = (_w63&0x7000000000000000ULL); \
  uint64_t _w95 = ((_w94&0x7000000000000000ULL)^0x7000000000000000ULL)|0x0C08941500800095ULL; \
  uint64_t _w96 = ((~(_w63))&(_w4)); \
  uint64_t _w97 = ((_w96&0xF800000000000003ULL)^0x8800000000000003ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w98 = ((~(_w5))&(_w59)); \
  uint64_t _w99 = (_w32^_w98); \
  uint64_t _w100 = ((~(_w59))&(_w7)); \
  uint64_t _w101 = (_w5^_w100); \
  uint64_t _w102 = ((~_w7)&0xF000000000000003ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w103 = (_w59^_w102); \
  uint64_t _w104 = (_w32&0x0800000000000000ULL); \
  uint64_t _w105 = (_w7^_w104); \
  uint64_t _w106 = ((~(_w32))&(_w5)); \
  uint64_t _w107 = ((_w106&0xF800000000000003ULL)^0xF000000000000003ULL)|0x07FFFFFFFFFFFFFCULL; \
  uint64_t _w108 = (_w65^0x0000000000000001ULL); \
  uint64_t _w109 = (_w108&0xF800000000000003ULL); \
  uint64_t _w110 = (_w71&0xF800000000000003ULL); \
  uint64_t _w111 = (_w109^_w110); \
  uint64_t _w112 = (_w81&0xF800000000000003ULL); \
  uint64_t _w113 = (_w111^_w112); \
  uint64_t _w114 = (_w90&0xF800000000000003ULL); \
  uint64_t _w115 = (_w113^_w114); \
  uint64_t _w116 = (_w99&0xF800000000000003ULL); \
  uint64_t _w117 = (_w115^_w116); \
  uint64_t _w118 = (_w117&0xF800000000000003ULL)|0x06440C02203CD254ULL; \
  uint64_t _w119 = (_w68&0xF800000000000003ULL); \
  uint64_t _w120 = (_w75&0xF800000000000003ULL); \
  uint64_t _w121 = (_w119^_w120); \
  uint64_t _w122 = (_w84&0xF800000000000003ULL); \
  uint64_t _w123 = (_w121^_w122); \
  uint64_t _w124 = (_w93&0xF800000000000003ULL); \
  uint64_t _w125 = (_w123^_w124); \
  uint64_t _w126 = (_w103&0xF800000000000003ULL); \
  uint64_t _w127 = (_w125^_w126); \
  uint64_t _w128 = (_w127&0xF800000000000003ULL)|0x077277DDFF5FFBE8ULL; \
  uint64_t _w129 = (_w67^_w73); \
  uint64_t _w130 = (_w129^_w83); \
  uint64_t _w131 = (_w130^_w92); \
  uint64_t _w132 = (_w131^_w101); \
  uint64_t _w133 = ((_w77&0xF800000000000003ULL)^0x4800000000000001ULL)|0x00810C2380002400ULL; \
  uint64_t _w134 = (_w133^_w86); \
  uint64_t _w135 = (_w134^_w95); \
  uint64_t _w136 = (_w135^_w105); \
  uint64_t _w137 = (_w70^_w79); \
  uint64_t _w138 = (_w137^_w88); \
  uint64_t _w139 = (_w138^_w97); \
  uint64_t _w140 = (_w139^_w107); \
  uint64_t _w141 = ROL64(_w132,1); \
  uint64_t _w142 = (_w140^_w141); \
  uint64_t _w143 = ROL64(_w128,1); \
  uint64_t _w144 = (_w118^_w143); \
  uint64_t _w145 = ROL64(_w136,1); \
  uint64_t _w146 = (_w132^_w145); \
  uint64_t _w147 = ROL64(_w140,1); \
  uint64_t _w148 = (_w128^_w147); \
  uint64_t _w149 = ROL64(_w118,1); \
  uint64_t _w150 = (_w136^_w149); \
  uint64_t _w151 = (_w108^_w142); \
  uint64_t _w152 = (_w67^_w144); \
  uint64_t _w153 = ROL64(_w152,1); \
  uint64_t _w154 = (_w68&0xFF7EF3DC7FFFDBFFULL); \
  uint64_t _w155 = (_w146&0xFF7EF3DC7FFFDBFFULL); \
  uint64_t _w156 = (_w154^_w155); \
  uint64_t _w157 = (x2&0x0001002280000000ULL); \
  uint64_t _w158 = ((_w157&0x0001002280000000ULL)^0x0000000080000000ULL); \
  uint64_t _w159 = (_v3&0x0000040100000000ULL); \
  uint64_t _w160 = (_w159&0x0000040100000000ULL); \
  uint64_t _w161 = (_w156&0xFF7EF3DC7FFFDBFFULL)|0x0080080000002400ULL; \
  uint64_t _w162 = (_w161&0xFF7EF3DC7FFFDBFFULL)|(_w158&0x0001002280000000ULL)|0x0080080000002400ULL; \
  uint64_t _w163 = (_w162&0xFF7FF3FEFFFFDBFFULL)|(_w160&0x0000040100000000ULL)|0x0080080000002400ULL; \
  uint64_t _w164 = ROL64(_w163,62); \
  uint64_t _w165 = ((_w148&0xF800000000000007ULL)^0x4800000000000001ULL)|0x000C840180A02010ULL; \
  uint64_t _w166 = ROL64(_w165,28); \
  uint64_t _w167 = (_w70^_w150); \
  uint64_t _w168 = ROL64(_w167,27); \
  uint64_t _w169 = (_w71^_w142); \
  uint64_t _w170 = ROL64(_w169,36); \
  uint64_t _w171 = (_w73^_w144); \
  uint64_t _w172 = ROL64(_w171,44); \
  uint64_t _w173 = (_w75^_w146); \
  uint64_t _w174 = ROL64(_w173,6); \
  uint64_t _w175 = (_w77^_w148); \
  uint64_t _w176 = ROL64(_w175,55); \
  uint64_t _w177 = (_w79^_w150); \
  uint64_t _w178 = ROL64(_w177,20); \
  uint64_t _w179 = (_w81^_w142); \
  uint64_t _w180 = ROL64(_w179,3); \
  uint64_t _w181 = (_w83^_w144); \
  uint64_t _w182 = ROL64(_w181,10); \
  uint64_t _w183 = (_w84&0xFFFE7FCD3F067FC7ULL); \
  uint64_t _w184 = (_w146&0xFFFE7FCD3F067FC7ULL); \
  uint64_t _w185 = (_w183^_w184); \
  uint64_t _w186 = (x0&0x0001002280000000ULL); \
  uint64_t _w187 = ((_w186&0x0001002280000000ULL)^0x0000000080000000ULL); \
  uint64_t _w188 = (_v3&0x0000801000800010ULL); \
  uint64_t _w189 = ((_w188&0x0000801000800010ULL)^0x0000000000800010ULL); \
  uint64_t _w190 = (_w185&0xFFFE7FCD3F067FC7ULL)|0x0000000040088020ULL; \
  uint64_t _w191 = (_w190&0xFFFE7FCD3F067FC7ULL)|(_w187&0x0001002280000000ULL)|0x0000000040088020ULL; \
  uint64_t _w192 = (_w191&0xFFFF7FEFBF067FC7ULL)|(_w189&0x0000801000800010ULL)|0x0000000040088020ULL; \
  uint64_t _w193 = ROL64(_w192,43); \
  uint64_t _w194 = (_w86^_w148); \
  uint64_t _w195 = ROL64(_w194,25); \
  uint64_t _w196 = (_w88^_w150); \
  uint64_t _w197 = ROL64(_w196,39); \
  uint64_t _w198 = (_w90^_w142); \
  uint64_t _w199 = ROL64(_w198,41); \
  uint64_t _w200 = (_w92^_w144); \
  uint64_t _w201 = ROL64(_w200,45); \
  uint64_t _w202 = (_w93&0xFFF76BEAFF7FFF6FULL); \
  uint64_t _w203 = (_w146&0xFFF76BEAFF7FFF6FULL); \
  uint64_t _w204 = (_w202^_w203); \
  uint64_t _w205 = (x0&0x0000040100000000ULL); \
  uint64_t _w206 = (_w205&0x0000040100000000ULL); \
  uint64_t _w207 = (x2&0x0000801000800010ULL); \
  uint64_t _w208 = ((_w207&0x0000801000800010ULL)^0x0000000000800010ULL); \
  uint64_t _w209 = (_w204&0xFFF76BEAFF7FFF6FULL)|0x0008000400000080ULL; \
  uint64_t _w210 = (_w209&0xFFF76BEAFF7FFF6FULL)|(_w206&0x0000040100000000ULL)|0x0008000400000080ULL; \
  uint64_t _w211 = (_w210&0xFFF76FEBFF7FFF6FULL)|(_w208&0x0000801000800010ULL)|0x0008000400000080ULL; \
  uint64_t _w212 = ROL64(_w211,15); \
  uint64_t _w213 = (_w95^_w148); \
  uint64_t _w214 = ROL64(_w213,21); \
  uint64_t _w215 = (_w97^_w150); \
  uint64_t _w216 = ROL64(_w215,8); \
  uint64_t _w217 = (_w99^_w142); \
  uint64_t _w218 = ROL64(_w217,18); \
  uint64_t _w219 = (_w101^_w144); \
  uint64_t _w220 = ROL64(_w219,2); \
  uint64_t _w221 = (_w103^_w146); \
  uint64_t _w222 = ROL64(_w221,61); \
  uint64_t _w223 = (_w105^_w148); \
  uint64_t _w224 = ROL64(_w223,56); \
  uint64_t _w225 = (_w107^_w150); \
  uint64_t _w226 = ROL64(_w225,14); \
  uint64_t _w227 = ((~(_w172))&(_w193)); \
  uint64_t _w228 = (_w151^_w227); \
  uint64_t _w229 = ((~(_w178))&(_w180)); \
  uint64_t _w230 = (_w166&0x000000007F800000ULL)|((_w229&0x00000000007FC000ULL)^0x000000000000C000ULL)|0x180A020100000840ULL; \
  uint64_t _w231 = ((~(_w174))&(_w195)); \
  uint64_t _w232 = (_w153^_w231); \
  uint64_t _w233 = ((~(_w170))&(_w182)); \
  uint64_t _w234 = (_w168^_w233); \
  uint64_t _w235 = (_w197&0x0000013800000000ULL)|((~_w176)&0x03FC000000000000ULL)|0xF403B803EEFFAFFDULL; \
  uint64_t _w236 = (_w164^_w235); \
  uint64_t _w237 = ((~(_w193))&(_w214)); \
  uint64_t _w238 = (_w172^_w237); \
  uint64_t _w239 = ((~(_w180))&(_w201)); \
  uint64_t _w240 = (_w178^_w239); \
  uint64_t _w241 = (_w216&0x00000000000007E8ULL)|((~_w195)&0x000000000FF00000ULL)|0xDE7F4CF7A00EE007ULL; \
  uint64_t _w242 = (_w174^_w241); \
  uint64_t _w243 = ((~(_w182))&(_w212)); \
  uint64_t _w244 = (_w170^_w243); \
  uint64_t _w245 = ((~(_w197))&(_w199)); \
  uint64_t _w246 = (_w176&0x03FC000000000000ULL)|((_w245&0x000003FC00000000ULL)^0x000002C400000000ULL)|0x0800440011005002ULL; \
  uint64_t _w247 = ((~(_w214))&(_w226)); \
  uint64_t _w248 = (_w193^_w247); \
  uint64_t _w249 = ((~(_w201))&(_w222)); \
  uint64_t _w250 = (_w180^_w249); \
  uint64_t _w251 = ((~(_w216))&(_w218)); \
  uint64_t _w252 = (_w195&0x000000000FF00000ULL)|((_w251&0x00000000000007F8ULL)^0x0000000000000010ULL)|0x2180B30850011800ULL; \
  uint64_t _w253 = ((~(_w212))&(_w224)); \
  uint64_t _w254 = (_w182^_w253); \
  uint64_t _w255 = ((~(_w199))&(_w220)); \
  uint64_t _w256 = (_w197^_w255); \
  uint64_t _w257 = ((~(_w226))&(_w151)); \
  uint64_t _w258 = (_w214^_w257); \
  uint64_t _w259 = ((~(_w222))&(_w166)); \
  uint64_t _w260 = (_w201^_w259); \
  uint64_t _w261 = ((~(_w218))&(_w153)); \
  uint64_t _w262 = (_w216^_w261); \
  uint64_t _w263 = (_w168&0x000000001DC00000ULL)|((~_w224)&0x07F8000000000000ULL)|0xE8077277C03F5FFBULL; \
  uint64_t _w264 = (_w212^_w263); \
  uint64_t _w265 = ((~(_w220))&(_w164)); \
  uint64_t _w266 = (_w199^_w265); \
  uint64_t _w267 = ((~(_w151))&(_w172)); \
  uint64_t _w268 = (_w226^_w267); \
  uint64_t _w269 = (_w178&0x00000000007F0000ULL)|((~_w166)&0x000000007F800000ULL)|0xE7F5FDFE800037BFULL; \
  uint64_t _w270 = (_w222^_w269); \
  uint64_t _w271 = ((~(_w153))&(_w174)); \
  uint64_t _w272 = (_w218^_w271); \
  uint64_t _w273 = ((~(_w168))&(_w170)); \
  uint64_t _w274 = (_w224&0x07F8000000000000ULL)|((_w273&0x000000003FC00000ULL)^0x0000000022000000ULL)|0x10008D880000A004ULL; \
  uint64_t _w275 = ((~(_w164))&(_w176)); \
  uint64_t _w276 = (_w220^_w275); \
  uint64_t _w277 = (_w228^0x0000000000008082ULL); \
  uint64_t _w278 = (_w277^_w230); \
  uint64_t _w279 = (_w278^_w232); \
  uint64_t _w280 = (_w279^_w234); \
  uint64_t _w281 = (_w280^_w236); \
  uint64_t _w282 = (_w238^_w240); \
  uint64_t _w283 = (_w282^_w242); \
  uint64_t _w284 = (_w283^_w244); \
  uint64_t _w285 = (_w284^_w246); \
  uint64_t _w286 = (_w248^_w250); \
  uint64_t _w287 = (_w286^_w252); \
  uint64_t _w288 = (_w287^_w254); \
  uint64_t _w289 = (_w288^_w256); \
  uint64_t _w290 = (_w258^_w260); \
  uint64_t _w291 = (_w290^_w262); \
  uint64_t _w292 = (_w291^_w264); \
  uint64_t _w293 = (_w292^_w266); \
  uint64_t _w294 = (_w268^_w270); \
  uint64_t _w295 = (_w294^_w272); \
  uint64_t _w296 = (_w295^_w274); \
  uint64_t _w297 = (_w296^_w276); \
  uint64_t _w298 = ROL64(_w285,1); \
  uint64_t _w299 = (_w297^_w298); \
  uint64_t _w300 = ROL64(_w289,1); \
  uint64_t _w301 = (_w281^_w300); \
  uint64_t _w302 = ROL64(_w293,1); \
  uint64_t _w303 = (_w285^_w302); \
  uint64_t _w304 = ROL64(_w297,1); \
  uint64_t _w305 = (_w289^_w304); \
  uint64_t _w306 = ROL64(_w281,1); \
  uint64_t _w307 = (_w293^_w306); \
  uint64_t _w308 = (_w277^_w299); \
  uint64_t _w309 = (_w238^_w301); \
  uint64_t _w310 = ROL64(_w309,1); \
  uint64_t _w311 = (_w248^_w303); \
  uint64_t _w312 = ROL64(_w311,62); \
  uint64_t _w313 = (_w258^_w305); \
  uint64_t _w314 = ROL64(_w313,28); \
  uint64_t _w315 = (_w268^_w307); \
  uint64_t _w316 = ROL64(_w315,27); \
  uint64_t _w317 = (_w230^_w299); \
  uint64_t _w318 = ROL64(_w317,36); \
  uint64_t _w319 = (_w240^_w301); \
  uint64_t _w320 = ROL64(_w319,44); \
  uint64_t _w321 = (_w250^_w303); \
  uint64_t _w322 = ROL64(_w321,6); \
  uint64_t _w323 = (_w260^_w305); \
  uint64_t _w324 = ROL64(_w323,55); \
  uint64_t _w325 = (_w270^_w307); \
  uint64_t _w326 = ROL64(_w325,20); \
  uint64_t _w327 = (_w232^_w299); \
  uint64_t _w328 = ROL64(_w327,3); \
  uint64_t _w329 = (_w242^_w301); \
  uint64_t _w330 = ROL64(_w329,10); \
  uint64_t _w331 = (_w252^_w303); \
  uint64_t _w332 = ROL64(_w331,43); \
  uint64_t _w333 = (_w262^_w305); \
  uint64_t _w334 = ROL64(_w333,25); \
  uint64_t _w335 = (_w272^_w307); \
  uint64_t _w336 = ROL64(_w335,39); \
  uint64_t _w337 = (_w234^_w299); \
  uint64_t _w338 = ROL64(_w337,41); \
  uint64_t _w339 = (_w244^_w301); \
  uint64_t _w340 = ROL64(_w339,45); \
  uint64_t _w341 = (_w254^_w303); \
  uint64_t _w342 = ROL64(_w341,15); \
  uint64_t _w343 = (_w264^_w305); \
  uint64_t _w344 = ROL64(_w343,21); \
  uint64_t _w345 = (_w274^_w307); \
  uint64_t _w346 = ROL64(_w345,8); \
  uint64_t _w347 = (_w236^_w299); \
  uint64_t _w348 = ROL64(_w347,18); \
  uint64_t _w349 = (_w246^_w301); \
  uint64_t _w350 = ROL64(_w349,2); \
  uint64_t _w351 = (_w256^_w303); \
  uint64_t _w352 = ROL64(_w351,61); \
  uint64_t _w353 = (_w266^_w305); \
  uint64_t _w354 = ROL64(_w353,56); \
  uint64_t _w355 = (_w276^_w307); \
  uint64_t _w356 = ROL64(_w355,14); \
  uint64_t _a[25]; \
  uint64_t _w357 = ((~(_w320))&(_w332)); \
  uint64_t _w358 = (_w308^_w357); \
  uint64_t _w359 = (_w358^0x800000000000808AULL); \
  _a[0] = _w359; \
  uint64_t _w360 = ((~(_w332))&(_w344)); \
  uint64_t _w361 = (_w320^_w360); \
  _a[1] = _w361; \
  uint64_t _w362 = ((~(_w344))&(_w356)); \
  uint64_t _w363 = (_w332^_w362); \
  _a[2] = _w363; \
  uint64_t _w364 = ((~(_w356))&(_w308)); \
  uint64_t _w365 = (_w344^_w364); \
  _a[3] = _w365; \
  uint64_t _w366 = ((~(_w308))&(_w320)); \
  uint64_t _w367 = (_w356^_w366); \
  _a[4] = _w367; \
  uint64_t _w368 = ((~(_w326))&(_w328)); \
  uint64_t _w369 = (_w314^_w368); \
  _a[5] = _w369; \
  uint64_t _w370 = ((~(_w328))&(_w340)); \
  uint64_t _w371 = (_w326^_w370); \
  _a[6] = _w371; \
  uint64_t _w372 = ((~(_w340))&(_w352)); \
  uint64_t _w373 = (_w328^_w372); \
  _a[7] = _w373; \
  uint64_t _w374 = ((~(_w352))&(_w314)); \
  uint64_t _w375 = (_w340^_w374); \
  _a[8] = _w375; \
  uint64_t _w376 = ((~(_w314))&(_w326)); \
  uint64_t _w377 = (_w352^_w376); \
  _a[9] = _w377; \
  uint64_t _w378 = ((~(_w322))&(_w334)); \
  uint64_t _w379 = (_w310^_w378); \
  _a[10] = _w379; \
  uint64_t _w380 = ((~(_w334))&(_w346)); \
  uint64_t _w381 = (_w322^_w380); \
  _a[11] = _w381; \
  uint64_t _w382 = ((~(_w346))&(_w348)); \
  uint64_t _w383 = (_w334^_w382); \
  _a[12] = _w383; \
  uint64_t _w384 = ((~(_w348))&(_w310)); \
  uint64_t _w385 = (_w346^_w384); \
  _a[13] = _w385; \
  uint64_t _w386 = ((~(_w310))&(_w322)); \
  uint64_t _w387 = (_w348^_w386); \
  _a[14] = _w387; \
  uint64_t _w388 = ((~(_w318))&(_w330)); \
  uint64_t _w389 = (_w316^_w388); \
  _a[15] = _w389; \
  uint64_t _w390 = ((~(_w330))&(_w342)); \
  uint64_t _w391 = (_w318^_w390); \
  _a[16] = _w391; \
  uint64_t _w392 = ((~(_w342))&(_w354)); \
  uint64_t _w393 = (_w330^_w392); \
  _a[17] = _w393; \
  uint64_t _w394 = ((~(_w354))&(_w316)); \
  uint64_t _w395 = (_w342^_w394); \
  _a[18] = _w395; \
  uint64_t _w396 = ((~(_w316))&(_w318)); \
  uint64_t _w397 = (_w354^_w396); \
  _a[19] = _w397; \
  uint64_t _w398 = ((~(_w324))&(_w336)); \
  uint64_t _w399 = (_w312^_w398); \
  _a[20] = _w399; \
  uint64_t _w400 = ((~(_w336))&(_w338)); \
  uint64_t _w401 = (_w324^_w400); \
  _a[21] = _w401; \
  uint64_t _w402 = ((~(_w338))&(_w350)); \
  uint64_t _w403 = (_w336^_w402); \
  _a[22] = _w403; \
  uint64_t _w404 = ((~(_w350))&(_w312)); \
  uint64_t _w405 = (_w338^_w404); \
  _a[23] = _w405; \
  uint64_t _w406 = ((~(_w312))&(_w324)); \
  uint64_t _w407 = (_w350^_w406); \
  _a[24] = _w407; \
  KECCAK_FULL_ROUND(_a, 0x8000000080008000ULL); \
  KECCAK_FULL_ROUND(_a, 0x000000000000808BULL); \
  KECCAK_FULL_ROUND(_a, 0x0000000080000001ULL); \
  KECCAK_LAST4_ROUND(_a, 0x8000000080008081ULL, x0, x1, x2, x3); \
} while(0)

#define IS_DP(x0, x1) (((x0)==0ULL) && (((x1)&0x00007FFFFFFFFFFFULL)==0ULL) && ((((x1)>>47)&0xFFULL)<121ULL))
#define TAG48(x2, x3) (((x2) ^ (x3)) & 0x0000FFFFFFFFFFFFULL)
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
  uint64_t _rb10=(((x3)>>7)&3ULL)|((((x3)>>9)&31ULL)<<59); \
  uint64_t _rb11=(((x3)>>14)&3ULL)|((((x3)>>16)&63ULL)<<58); \
  uint64_t _rb12=(((x3)>>22)&3ULL)|((((x3)>>24)&31ULL)<<59); \
  uint64_t _rb13=(((x3)>>29)&3ULL)|((((x3)>>31)&31ULL)<<59); \
  uint64_t _rb14=(((x3)>>36)&3ULL)|((((x3)>>38)&31ULL)<<59); \
  uint64_t _rb31=(((x3)>>43)&3ULL)|((((x3)>>45)&31ULL)<<59); \
  uint64_t _rb34=(((x3)>>50)&3ULL)|((((x3)>>52)&31ULL)<<59); \
  uint64_t _rv4a=(((x3)>>57)&3ULL)|((((x3)>>59)&31ULL)<<59); \
  uint64_t _rb00=0x516E56BDB1CF8F64ULL^ROL64(_rb13,28)^ROL64((x1),61)^ROL64(_rb34,23); \
  uint64_t _rb01=0xD875F05B8707530BULL^ROL64(_rb14,37)^ROL64((x2),3); \
  uint64_t _rb02p=0x2A06FCD70C090E3CULL^ROL64(_rb10,21)^ROL64(_rb31,20); \
  uint64_t _rb03p=0xCCCEF04B12CFC488ULL^ROL64(_rb11,7); \
  uint64_t _rb04=0xACBC1E5F954FDD61ULL^ROL64(_rb12,56)^ROL64((x0),19); \
  uint64_t _rt012=((x0)^(x1)^(x2)^0x6405902640D9A0B9ULL)&0x07FFFFFFFFFFFFFCULL; \
  uint64_t _rv4nv3=_rt012|_rv4a; \
  uint64_t _rnl=(~_rb11)&(x1); \
  uint64_t _rnld=((x1)^_rnl)&0x0400000000000000ULL; \
  uint64_t _rrhs=(_rb00^_rb01^_rb02p^_rb03p^_rb04^ROL64(_rv4nv3,52)^_rnld^0x02419C2460E572ECULL)&0x07FFFFFFFFFFFFFCULL; \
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
  (m2)[0]=_rb00^0xED46B391BD399BA0ULL; (m2)[1]=ROL64(_rb02,63)^0x890F77E8A23492B7ULL; \
  (m2)[2]=ROL64(_rb04,2)^0x9E483F76ADDC172EULL; (m2)[3]=ROL64(_rb01,36)^0x30EF01CB2C00C099ULL; \
  (m2)[4]=ROL64(_rb03,37)^0xAD1C1C40CF8F1C91ULL; (m2)[5]=ROL64(_rb13,28)^0x4DD4DE7C4D92FAC5ULL; \
  (m2)[6]=ROL64(_rb10,20)^0x9979D76F94B26CA0ULL; (m2)[7]=ROL64(_rb12,58)^0x825192C116663242ULL; \
  (m2)[8]=ROL64(_rb14,9)^0x89457307B1ADE1EFULL; (m2)[9]=ROL64(_rb11,44)^0xE81BA28E9C5E5F1FULL; \
  (m2)[10]=ROL64((x1),61)^0xC1AB5EEA99CB1AA2ULL; (m2)[11]=ROL64(_rv3,54)^0xE1540403ACB18596ULL; \
  (m2)[12]=ROL64((x0),21)^0x3B49F8427402FE8DULL; (m2)[13]=ROL64((x2),39)^0x8005A824E40D5BADULL; \
  (m2)[14]=ROL64(_rv4,25)^0x4EAAE2572C7B13CAULL; (m2)[15]=ROL64(_rb34,23)^0xC3CEA3CC2C87B26EULL; \
  (m2)[16]=ROL64(_rb31,19)^0x86F91BD1D71EB36AULL; \
} while(0)

uint32_t sha3_r7_find_collision(void) {
  uint64_t seed[4];
  independent_uniform_random256(seed);
  uint64_t s0=seed[0], s1=seed[1], s2=seed[2], s3=seed[3];
  g_col_found = 0ULL;
  uint32_t dp_cnt = 0u, cur_tid = 0u, match_tid_a = 0u, match_tid_b = 0u, has_match = 0u;
  uint64_t ep_lo = 0ULL, ep_hi = 0ULL, tr_ep_lo = 0ULL, tr_ep_hi = 0ULL;
  uint64_t s2_lo = 0ULL, s2_hi = 0ULL;
  uint32_t sub_ep = 0u;
  uint64_t oh = 1ULL;
  uint64_t x0, x1, x2, x3;
  SEED_FROM_TID(s0, s1, s2, s3, cur_tid, x0, x1, x2, x3);
  uint64_t px0 = 0ULL, px1 = 0ULL, px2 = 0ULL, px3 = 0ULL;
  uint32_t p2b_u = 0u, p2b_restarted = 0u;
  uint8_t  p2b_ep = 0u;
  uint64_t la_lo = 0ULL, la_hi = 0ULL, lb_lo = 0ULL, lb_hi = 0ULL;
  uint64_t dpa0 = 0ULL, dpa1 = 0ULL, dpa2 = 0ULL, dpa3 = 0ULL;
  uint64_t dpb0 = 0ULL, dpb1 = 0ULL, dpb2 = 0ULL, dpb3 = 0ULL;
  uint32_t ok_a = 0u, ok_b = 0u;
  uint64_t dlo = 0ULL, dhi = 0ULL, step_lo[8], step_hi[8];
  uint32_t base_a = 0u, base_b = 256u, lo_c = 0u, hi_c = 255u, robin = 0u;
  uint64_t ax0 = 0ULL, ax1 = 0ULL, ax2 = 0ULL, ax3 = 0ULL;
  uint64_t bx0 = 0ULL, bx1 = 0ULL, bx2 = 0ULL, bx3 = 0ULL;
  uint32_t side = 0u, ck_idx = 0u, hit_dp = 0u, bs = 0u, q_idx = 0u;
  uint64_t len_lo = 0ULL, len_hi = 0ULL, ep_c_lo = 0ULL, ep_c_hi = 0ULL, nxt_ck_lo = 0ULL, nxt_ck_hi = 0ULL;
  uint64_t st_idx = 0ULL, rlo = 0ULL, rhi = 0ULL, ilo = 0ULL, ihi = 0ULL;
  uint64_t lim_lo = 0ULL, lim_hi = 0ULL, na0 = 0ULL, na1 = 0ULL, na2 = 0ULL, na3 = 0ULL;
  /* exec_st: 1=P2A_fast, 2=P2B_replay_post, 3=P3_heapsort, 4..11=P4_states, 0=done */
  uint32_t exec_st = 1u;
  while (exec_st != 0u) {
    uint32_t do_step = 0u;
    if (exec_st == 1u) {
      /* Phase 2A: U-step temporal-batched DP walk (zero calls, zero gotos) */
      for (;;) {
        uint64_t sx0 = x0, sx1 = x1, sx2 = x2, sx3 = x3;
        uint8_t hit = 0u;
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit = (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        SHA3_STEP_F(x0, x1, x2, x3);
        { uint8_t _z = (uint8_t)(x0) | (uint8_t)(x0 >> 8); _z |= (uint8_t)((x0 >> 16) & 0x1Fu); _z |= (uint8_t)(_z >> 4); _z |= (uint8_t)(_z >> 2); hit |= (uint8_t)((~(_z | (uint8_t)(_z >> 1))) & 1u); }
        uint8_t ep_flag = (uint8_t)(oh >> 63);
        oh <<= 1;
        if ((uint8_t)((hit | ep_flag) & 1u)) {
          if ((uint8_t)(hit & 1u)) {
            if (U128_GE(s2_lo, s2_hi, S2_CAP_LO, S2_CAP_HI)) { exec_st = 3u; break; }
            U128_INC(s2_lo, s2_hi);
            px0 = sx0; px1 = sx1; px2 = sx2; px3 = sx3;
            p2b_u = 0u; p2b_restarted = 0u; p2b_ep = ep_flag;
            exec_st = 2u; do_step = 1u; break;
          }
          oh = 1ULL;
          sub_ep += 1u;
          if (sub_ep == SUB_EP_MAX) {
            sub_ep = 0u;
            U128_INC(ep_lo, ep_hi);
            if (U128_GE(ep_lo, ep_hi, N_EPOCHS_LO, N_EPOCHS_HI)) { exec_st = 3u; break; }
            U128_INC(tr_ep_lo, tr_ep_hi);
            if (U128_GE(tr_ep_lo, tr_ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
              if (cur_tid + 1u >= MAX_TIDS) { exec_st = 3u; break; }
              cur_tid += 1u;
              SEED_FROM_TID(s0, s1, s2, s3, cur_tid, x0, x1, x2, x3);
              tr_ep_lo = 0ULL; tr_ep_hi = 0ULL;
            }
          }
        }
      }
    } else if (exec_st == 5u) {
      /* Phase 4 Pass 1 poststep (stays in 5u inside each epoch) */
      U128_INC(len_lo, len_hi); st_idx += 1ULL;
      if (IS_DP(px0, px1)) { hit_dp = 1u; ep_c_lo = LCAP_EP_LO; ep_c_hi = LCAP_EP_HI; exec_st = 4u; }
      else if (st_idx < EPOCH_STEPS) { do_step = 1u; }
      else { st_idx = 0ULL; U128_INC(ep_c_lo, ep_c_hi); exec_st = 4u; }
    } else if (exec_st == 2u) {
      /* Phase 2B: shared-step Stage-2 catch-up */
      if (IS_DP(px0, px1)) {
        if (dp_cnt >= R_MAX || cur_tid + 1u >= MAX_TIDS) { exec_st = 3u; }
        else {
          g_dp[dp_cnt] = (TAG48(px2, px3) << 16) | (uint64_t)(cur_tid & 0xFFFFu);
          dp_cnt += 1u; cur_tid += 1u;
          SEED_FROM_TID(s0, s1, s2, s3, cur_tid, px0, px1, px2, px3);
          tr_ep_lo = 0ULL; tr_ep_hi = 0ULL; p2b_restarted = 1u;
        }
      }
      if (exec_st == 2u) {
        p2b_u += 1u;
        if (p2b_u < BATCH_U) { do_step = 1u; }
        else {
          if (p2b_restarted != 0u) { x0 = px0; x1 = px1; x2 = px2; x3 = px3; }
          exec_st = 1u;
          if (p2b_ep != 0u) {
            oh = 1ULL; sub_ep += 1u;
            if (sub_ep == SUB_EP_MAX) {
              sub_ep = 0u;
              U128_INC(ep_lo, ep_hi);
              if (U128_GE(ep_lo, ep_hi, N_EPOCHS_LO, N_EPOCHS_HI)) { exec_st = 3u; }
              else {
                U128_INC(tr_ep_lo, tr_ep_hi);
                if (U128_GE(tr_ep_lo, tr_ep_hi, LCAP_EP_LO, LCAP_EP_HI)) {
                  if (cur_tid + 1u >= MAX_TIDS) { exec_st = 3u; }
                  else {
                    cur_tid += 1u;
                    SEED_FROM_TID(s0, s1, s2, s3, cur_tid, x0, x1, x2, x3);
                    tr_ep_lo = 0ULL; tr_ep_hi = 0ULL;
                  }
                }
              }
            }
          }
        }
      }
    } else if (exec_st == 8u) {
      /* Phase 4 Pass 2 poststep (stays in 8u until ilo == rlo) */
      U128_INC(ilo, ihi);
      if (!U128_GE(ilo, ihi, rlo, rhi)) { do_step = 1u; }
      else { exec_st = 7u; }
    } else if (exec_st >= 9u) {
      if (exec_st == 9u) {
        if (!U128_GE(ilo, ihi, lim_lo, lim_hi)) { px0 = ax0; px1 = ax1; px2 = ax2; px3 = ax3; do_step = 1u; exec_st = 10u; }
        else { exec_st = 0u; }
      } else if (exec_st == 10u) {
        na0 = px0; na1 = px1; na2 = px2; na3 = px3; px0 = bx0; px1 = bx1; px2 = bx2; px3 = bx3; do_step = 1u; exec_st = 11u;
      } else {
        if (EQ256(na0, na1, na2, na3, px0, px1, px2, px3)) {
          if (!EQ256(ax0, ax1, ax2, ax3, bx0, bx1, bx2, bx3)) {
            g_col_xa[0]=ax0; g_col_xa[1]=ax1; g_col_xa[2]=ax2; g_col_xa[3]=ax3;
            g_col_xb[0]=bx0; g_col_xb[1]=bx1; g_col_xb[2]=bx2; g_col_xb[3]=bx3;
            CL5_RECONSTRUCT_M2(ax0, ax1, ax2, ax3, g_col_m2a);
            CL5_RECONSTRUCT_M2(bx0, bx1, bx2, bx3, g_col_m2b);
            g_col_found = 1ULL;
          }
          exec_st = 0u;
        } else {
          ax0 = na0; ax1 = na1; ax2 = na2; ax3 = na3; bx0 = px0; bx1 = px1; bx2 = px2; bx3 = px3;
          U128_INC(ilo, ihi); exec_st = 9u;
        }
      }
    } else if (exec_st == 4u) {
      /* Phase 4 Pass 1 epoch entry / side switch */
      if (!U128_GE(ep_c_lo, ep_c_hi, LCAP_EP_LO, LCAP_EP_HI)) {
        if (st_idx == 0ULL && ck_idx < 256u && U128_GE(ep_c_lo, ep_c_hi, nxt_ck_lo, nxt_ck_hi)) {
          uint32_t sl = ((side == 0u) ? 0u : 256u) + ck_idx;
          g_ckpt[sl][0] = px0; g_ckpt[sl][1] = px1; g_ckpt[sl][2] = px2; g_ckpt[sl][3] = px3;
          ck_idx += 1u;
          uint64_t nl = nxt_ck_lo + DELTA_EP_LO;
          nxt_ck_hi = nxt_ck_hi + DELTA_EP_HI + (uint64_t)(nl < nxt_ck_lo);
          nxt_ck_lo = nl;
        }
        if (st_idx < EPOCH_STEPS) { do_step = 1u; exec_st = 5u; }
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
            exec_st = 6u;
          } else { exec_st = 0u; }
        }
      }
    } else if (exec_st == 7u) {
      if (!U128_GE(ilo, ihi, rlo, rhi)) { do_step = 1u; exec_st = 8u; }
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
          ax0 = px0; ax1 = px1; ax2 = px2; ax3 = px3; bx0 = bx_0; bx1 = bx_1; bx2 = bx_2; bx3 = bx_3; bs += 1u;
        }
        exec_st = 6u;
      }
    } else if (exec_st == 6u) {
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
        ilo = 0ULL; ihi = 0ULL; exec_st = 7u;
      } else {
        if (robin == 0u) { lim_lo = DELTA_LO << 1; lim_hi = (DELTA_HI << 1) | (DELTA_LO >> 63); ilo = 0ULL; ihi = 0ULL; exec_st = 9u; }
        else { exec_st = 0u; }
      }
    } else {
      /* Phase 3: In-place deterministic heapsort on g_dp[0..dp_cnt-1] & adjacent TAG48 scan */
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
          if ((va >> 16) == (vb >> 16)) {
            match_tid_a = (uint32_t)(va & 0xFFFFu);
            match_tid_b = (uint32_t)(vb & 0xFFFFu);
            if (match_tid_a != match_tid_b) { has_match = 1u; break; }
          }
        }
      }
      if (has_match != 0u) { SEED_FROM_TID(s0, s1, s2, s3, match_tid_a, px0, px1, px2, px3); exec_st = 4u; }
      else { exec_st = 0u; }
    }
    if (do_step != 0u) {
      SHA3_STEP_F(px0, px1, px2, px3);
    }
  }
  return (uint32_t)g_col_found;
}
```

## 8. Appendix B: Deterministic Block-1 Search & Polarity Optimizer (`preproc_sha3_r7.c`)
```c
/* Deterministic freestanding ISO C99 Appendix B preprocessor for SHA3-256 r=7 CL5-Z7-57.
 * Stage 1: Exhaustively scans ctr = 0 .. 4294967295 (PRE_N = 4294967296) filtering ((a[21]^a[16])>>56)&1
 *          and maintaining top-32 lowest-weight Z7_FRZ M_1 candidates in static top_ctr[32].
 * Stage 2: Runs exact 3-pass bitwise coordinate descent over (lane in 0..2, c10_t[2..58], c12_t[2..58])
 *          using SYM_EVAL_R1R2 (1-row + 2-row M3 cancellations, ZERO CSE) to select global optimum.
 * Zero libc, zero FP, zero helper calls, zero variable shifts, zero mul/div. */
#include <stdint.h>

#define PRE_ROUNDS 7u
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
#define SYM_TR_CM2(av, ac, dv, dc, si, di, rot, c1m, c2a, c2b, va, vb, rc13, bv, bc, cost) do { \
  uint64_t _all = (c1m) | (c2a) | (c2b), _kp = ~_all, _wv = 0ULL, _wc = 0ULL; \
  if (_kp != 0ULL) { \
    SYM_XOR((av)[si] & _kp, (ac)[si] & _kp, (dv)[2] & _kp, (dc)[2] & _kp, _wv, _wc, cost); \
  } \
  _wc |= (~(rc13)) & (c1m); \
  _wv |= ((va) & (c2a)) | ((vb) & (c2b)); \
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
  SYM_TR_CM2(_tv,_tc,_d1v,_d1c, 2,20,62, cm0, c02, c03, _sv[12], _sv[17], _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 3,3, 5,28, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 4,4,15,27, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 5,0,16,36, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 6,1, 1,44, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 7,2,11, 6, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c, 8,3,21,55, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c, 9,4, 6,20, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,10,0, 7, 3, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,11,1,17,10, _sv,_sc,_co); \
  SYM_TR_CM2(_tv,_tc,_d1v,_d1c,12, 2,43, cm2, c02, c23, _sv[2], _sv[17], _rc13, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,13,3,12,25, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,14,4,22,39, _sv,_sc,_co); \
  SYM_TR(_tv,_tc,_d1v,_d1c,15,0,23,41, _sv,_sc,_co); SYM_TR(_tv,_tc,_d1v,_d1c,16,1, 8,45, _sv,_sc,_co); \
  SYM_TR_CM2(_tv,_tc,_d1v,_d1c,17,18,15, cm3, c03, c23, _sv[2], _sv[12], _rc13, _sv,_sc,_co); \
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
uint64_t g_pre_out_lane;
uint64_t g_pre_out_score;
uint64_t g_pre_out_s1[25];
uint64_t g_pre_out_c10;
uint64_t g_pre_out_c12;
static uint64_t g_top_ctr[TOPK];
static uint64_t g_top_sc[TOPK];
static uint64_t g_top_ws[TOPK];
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
      g_top_ctr[top_cnt] = ctr; g_top_sc[top_cnt] = (uint64_t)sc; g_top_ws[top_cnt] = (uint64_t)ws; top_cnt += 1u;
    } else {
      uint32_t wi = 0u;
      for (uint32_t k = 1u; k < TOPK; k += 1u) {
        if (g_top_sc[k] > g_top_sc[wi] || (g_top_sc[k] == g_top_sc[wi] && g_top_ws[k] > g_top_ws[wi])) wi = k;
      }
      if ((uint64_t)sc < g_top_sc[wi] || ((uint64_t)sc == g_top_sc[wi] && (uint64_t)ws < g_top_ws[wi])) {
        g_top_ctr[wi] = ctr; g_top_sc[wi] = (uint64_t)sc; g_top_ws[wi] = (uint64_t)ws;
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
        { uint64_t bit = 4ULL;
          for (uint32_t _zi = 2u; _zi < 59u; _zi += 1u, bit <<= 1) {
            (void)_zi; SYM_EVAL_R1R2_Z7(li, c10 ^ bit, c12, cand_cd);
            if (cand_cd < best_cd) { best_cd = cand_cd; c10 ^= bit; imp = 1u; }
          }
        }
        { uint64_t bit = 4ULL;
          for (uint32_t _zi = 2u; _zi < 59u; _zi += 1u, bit <<= 1) {
            (void)_zi; SYM_EVAL_R1R2_Z7(li, c10, c12 ^ bit, cand_cd);
            if (cand_cd < best_cd) { best_cd = cand_cd; c12 ^= bit; imp = 1u; }
          }
        }
        if (imp == 0u) break;
      }
      if (best_cd < global_best) {
        global_best = best_cd;
        g_pre_out_ctr = g_top_ctr[ci];
        g_pre_out_lane = (uint64_t)li;
        g_pre_out_score = g_top_sc[ci];
        g_pre_out_c10 = c10;
        g_pre_out_c12 = c12;
        for (uint32_t i = 0u; i < 25u; i += 1u) g_pre_out_s1[i] = a[i];
      }
    }
  }
}
```
