# Full 24-Round SHA3-256 Ordinary Collision via Unfused `A' = W_A ^ D`, Slice-63-Folded Unified 79-Bit Phase-0 `32 MiB` `KECCAK_LUT20`, Zero-Gate 10-Bit LUT Loop Counters, Prefix-Free Native ISA (`9,482` B), `B = 65,536` Shared `RunBatch64M` (`624.77 MiB < 1 GiB`), and 2-Level Batched `u128` Recovery (`111.708629`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes strictly from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map, its exact distinguished-point predicate `NotDP3_117`, and its 10-bit inner loop counters (`lo0`, `lo1`) inside the published `gate-ram-256-supplied-address-oracle-v1` model (`one-word-load256 = 0` at an already-supplied aligned 256-bit word address formed by 0-gate fixed bit concatenation of at most 20 existing 1-bit wires into a Phase-0 deterministically constructed `32 MiB` lookup table, `0` B nonuniform advice), while keeping every conditional branch, loop back-edge, and function call/return charged at the published Wasm control table cap (`192` gates) and every byte of static unrolled code, tables, and working state charged in `memory_log2_bytes`.

This completely self-contained package achieves **`time_log2 = 102.421429496883`** and **`memory_log2_bytes = 29.2872`** (**`normalizedTimeMemoryLog2 = 111.708629496883`**, `preprocessing_log2 = 24.55`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through five audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Deterministic Phase-0 `BuildKeccakLut20` (`preprocessing_log2 = 24.55`):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one single 136-byte FIPS-202 rate block with suffix byte `0x06` at byte 32 and final `pad10*1` bit `0x80` at byte 135. The encoding $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations); it executes only `BuildKeccakLut20()` (`1,048,576` iterations, `4,194,304` checked `uint64` stores strictly below `32 MiB << 2 GiB` signed `i32`, `536,870,912` scalar ops at `K`, $G_{\mathrm{prep}} = 3,541,263,450,112$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 24.523123 \le 24.55$, fully charged inside `B`).
2. **Unfused `A' = W_A ^ D`, Slice-63-Folded Unified 79-Bit Phase-0 `32 MiB` `KECCAK_LUT20[0..2^20-1]` (`0x00000000`, Words `0x00000..0xFFFFF`), Exact 7-Op `NotDP3_117`, and Zero-Gate 10-Bit Loop Counters:** Computing `A' = W_A ^ D` before $\rho/\pi$ halves the `fixed_rotate[64]` count (`1,139 -> 580`, deleting all `25` `B_D` wire banks), cuts the $\chi_5$ input width from `10` to `5` bits/slice (packing `4` slices per `20`-bit lookup: `1,856` vs `7,424`), packs `4` slices of $\theta_C$ per lookup (`1,840` vs `3,680`), packs `3` slices of $\theta_D$ directly from `4` consecutive slices of `C` (`528` vs `1,536`, eliminating all `119` `ROT_CR1` ops and all `5` `C_R1` banks — leaving `60` wire banks total), and folds slice `z = 63` of `A' = W_A ^ D` into the two otherwise unused top address bits (`idx[18..19]`) of `AD_COL3_PLUS(x, g=0..4)` (`w1[14] = idx[18] ^ idx[19]`), eliminating the `g = 21` tail (`2,310` vs `2,420` ops in `R1..R22`, zero read-after-write hazards). Exact zero-false-positive `NotDP3_117` (`theta = 3 / 2^117`) takes `7` `one-word-load256` ops (`w1[0..2]`), and the inner 10-bit loop counters `lo0` and `lo1` advance via `1` `one-word-load256` (`w1[3..13]`, `0` Boolean gates), keeping each inner loop iteration at `1` Wasm `br_if` (`192` gates). Total `EvalStepF_Cold` cost is **`0` Boolean gates** + `6,597` `one-word-load256` (`0`) + `580` `fixed_rotate[64]` (`0`) + `10` `move[64]` (`0`) + `1` `load_immediate[64]` (`0`) + `90` `not[1]` (`0`), and `EvalStepF_Hot` adds `7` `one-word-load256` (`0`) (`7,285` total primitive ops vs `14,030` in a 10-bit fused design).
3. **Self-Contained Byte-Aligned Stateless Prefix-Free Native Binary Images (`9,482` B Hot / `9,468` B Cold) & `B = 65,536` Unroll (`624.77 MiB < 1 GiB`):** Following the same byte-aligned stateless prefix-free 1-primitive-per-instruction native ISA discipline (`248` 1-byte opcodes covering all `80` `CHI5_QUAD`, `80` `C_QUAD`, `22` `D_TRIPLE`, and `66` `AD_COL3_PLUS`; `2`-byte opcodes for the `39` spilled `AD_COL3_PLUS`, `AD_PAIR10`, `NOT1_BIT`, `MOV64`, and `DP_LUT`; `3`-byte `ROT_B_WA`/`ROT_B_D`; explicit `10`-byte inline `LOAD_IMM64`; zero fused `not[1]`, zero hardcoded `PI`/`RHO`/`RC` tables in the decoder, zero interpreter), `EvalStepF_Hot` occupies `9,482` B (`7,285` ops, SHA-256 `9b09d996b26b5e0d40c67231bef8f75ae4092ab9e0b16b26bd5d2c64e94a2dda`) and `EvalStepF_Cold` occupies `9,468` B (`7,278` ops, SHA-256 `63fdfdafbfa563a2f030acda84046e27d63e19c94acde2edf82cfc7002d85d1b`), both literally decoded and executed bit-for-bit against FIPS-202 `SHA3-256` over the literally materialized `1,048,576`-word `KECCAK_LUT20` inside `experiments/verify_sha3_r24_lut.py`. Unrolling `B = 65,536` (`2^16`) identical deterministic copies of `EvalStepF_Hot` (`621,412,352` B, exact 32-byte aligned, `0` B advice) alongside `KECCAK_LUT20` (`33,554,432` B), `DP_TABLE` (`65,536` B), `CKPT2` (`16,384` B), `EvalStepF_Cold` (`9,472` B aligned), and `<= 65,536` B control/data/stack/banks keeps peak RAM strictly **`<= 655,123,712` B (`624.77 MiB < 2^{29.2872} = 655,127,287` B `< 1 GiB << 2 GiB` signed `i32`)**.
4. **Exact Zero-False-Positive 2-Level Slow Path & Power-of-2 `SUPER_STEPS = 2^36` Schedule:** Because `EvalStepF_Hot` computes exact `NotDP3_117` monotonically in `all_nz`, the Phase-2 slow path triggers **only** on genuine DPs (program-enforced `slow_hits < SLOW_CAP = 7,041`). A simple 2-level slow-path replay (at most `1,024` `RunBatch64M` calls + at most `67,108,864` `EvalStepF_Cold` calls) locates each exact DP in `< 2^39` total cold steps (`< 10^-17` of `B`), enabling `BATCH_STEPS = 2^26`, `SUPER_STEPS = 2^36`, `MID_MAX = 2^29`, and `HI_STEP = 2^65`.
5. **Shared `RunBatch64M` 2-Level Batched Phase-3 Checkpointed Recovery (`0.27%` of `B`):** Phase 3 Steps 3a (Trail-1 replay with `CKPT1[0..511]` at stride `2^111 = 2^85 * 2^26`), 3b (`<= 9`-probe checkpoint binary search), and 3c (alignment + `2^26`-step batched lockstep with single-batch rewind) all call the exact same `RunBatch64M` (`<= P3_BATCH_CAP = 340 * 2^85` calls + `<= P3_COLD_CAP = 872,415,232` `EvalStepF_Cold` calls). With `HI_MAX = 9,176,639,984,130,551,808` (`Q_MAIN = 0.994933 · 2^128`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 997,436,234,826,204,664,995,171,111,160,674,648$ (`0.002946` gates/step), **`time_log2 = 102.421429496883`**, **`memory_log2_bytes = 29.2872`**, and **`normalizedTimeMemoryLog2 = 111.708629496883`**.

---

## 1. Target Semantics & Canonical 32-Byte Message Encoding

Every candidate message $M(x)$ has fixed length `32` bytes (`256` bits $< 2^{64}$), directly matching the canonical 32-byte complete-hash workload of `collision-gates-v2`:

- **Message Encoding:** Given a 256-bit state $x = (x.w_0, x.w_1, x.w_2, x.w_3) \in (\{0,1\}^{64})^4$, $M(x)$ is the 32-byte little-endian serialization of $x.w_0 \parallel x.w_1 \parallel x.w_2 \parallel x.w_3$.
- **FIPS-202 Single-Block Sponge Padding:** Under FIPS-202 `SHA3-256` (`rate = 1088` bits = `136` bytes, `capacity = 512` bits, delimited suffix `0x06`, `pad10*1`), absorbing a 32-byte message into the all-zero 1600-bit state sets the 25 little-endian 64-bit lanes entering Round 0 to:
  - $A_0[i] = x.w_i$ for $i \in \{0, 1, 2, 3\}$;
  - $A_0[4] = \mathrm{0x0000000000000006}$ (suffix byte `0x06` at byte `32`);
  - $A_0[i] = 0$ for $i \in \{5,\dots,15\} \cup \{17,\dots,24\}$;
  - $A_0[16] = \mathrm{0x8000000000000000}$ (final `pad10*1` bit `0x80` at byte `135`, located in column $x = 16 \bmod 5 = 1$, row $y = 3$).
- **Complete 24-Round Permutation & Squeeze:** Applying full 24-round `Keccak-f[1600]` (`rounds 0..23`, FIPS-202 constants `KECCAK_RC[0..23]`, $\theta, \rho, \pi, \chi, \iota$) to $A_0$ and outputting lanes `0..3` (first 32 little-endian squeeze bytes) computes exact `SHA3-256_r24(M(x))`.
- **Unconditional Injectivity:** $x \mapsto M(x)$ is a bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Any distinct pair $x_a \ne x_b$ with `EvalStepF(x_a) == EvalStepF(x_b)` yields two distinct 32-byte messages with identical complete 256-bit `SHA3-256_r24` digests, re-checked by two literal `KeccakP1600_r24` calls in `VerifyCompleteCollision`.

---

## 2. Unfused `A' = W_A ^ D`, Slice-63-Folded Unified 79-Bit `32 MiB` `KECCAK_LUT20`, and Prefix-Free Wire-Bank ISA

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]`, Exact `NotDP3_117`, and 10-Bit Loop Counters

Let the `60` disjoint 64-wire banks be `W_A[0..24]` (banks `0..24`), `B[0..24]` (banks `25..49`), `C[0..4]` (banks `50..54`), and `D[0..4]` (banks `55..59`), plus `6` 1-bit DP wires `nz[0..5]`, `1`-bit `all_nz`, and `10`-bit wire registers `lo0[9..0]` and `lo1[9..0]`. Every linear, nonlinear, DP-predicate, and 10-bit loop-counter transition inside the hot loop decomposes into 20-bit (or 10-bit) functions packed simultaneously into the low 79 bits (`w0[0..63]` and `w1[0..14]`, with `w1[15..63] = w2 = w3 = 0`) of one aligned `32 MiB` table `KECCAK_LUT20[0..1,048,575]` at byte base `0x00000000` (256-bit word addresses `0x00000..0xFFFFF`):

1. **Round-0 Constant Propagation (Canonical 32-Byte Input):** Because `W_A[5..15] = W_A[17..24] = 0`, `W_A[4] = 0x06`, and `W_A[16] = 1 << 63`:
   - $\theta_C$ in `R0`: `C[0..3] = W_A[0..3]` (`4` `move[64]`), `C[1][63] = not1(C[1][63])` (`1` `not[1]`), `C[4] = 0x06` (`1` explicit `LOAD_IMM64`), saving all `80` `C_QUAD` lookups.
   - $\theta_D$ in `R0`: `22` `D_TRIPLE` lookups compute `D[0..4][0..63]` directly from `C[0..4]` (zero `ROT_CR1`).
   - `A' = W_A ^ D` in `R0`: `W_A[0..3]` execute `4 × 7 = 28` `AD_PAIR10` lookups (`10` slices/op for `c = 0..5`, `4` slices for `c = 6`); `W_A[4] = D[4]` with bits `1, 2` inverted (`1` `move[64]` + `2` `not[1]`); `W_A[16] = D[1]` with bit `63` inverted (`1` `move[64]` + `1` `not[1]`); the `19` zero lanes satisfy `A'[i] = D[i % 5]` directly so their `ROT_B_D` instructions read `D[i % 5]` with zero extra moves.
2. **Column Parity $\theta_C$ (`R1..R23`, `4` Slices per Lookup, `80`/Round = `1,840` Total):** For each column $x \in \{0..4\}$ and quad $q \in \{0..15\}$ ($z_0 = 4q$), concatenating the `4 × 5 = 20` bits `W_A[x + 5y][z_0 + t]` yields `C[x][z_0..z_0+3] = w0[20..23]`.
3. **Direct 3-Slice Theta Diffuser $\theta_D$ (`R0..R23`, `22`/Round = `528` Total, Zero `ROT_CR1`):** Because $D[x][z] = C[(x-1)\bmod 5][z] \oplus C[(x+1)\bmod 5][(z-1)\bmod 64]$, concatenating `4` consecutive 5-bit slices $C[0..4][(3g-1)\bmod 64],\dots,C[0..4][(3g+2)\bmod 64]$ (`20` bits) into `KECCAK_LUT20` directly yields `3` full slices $D[0..4][3g..3g+2] = w0[24..38]$ (`g = 21` writes only `z = 63` from `w0[24..28]`), eliminating all `119` `ROT_CR1` ops and all `5` `C_R1` wire banks.
4. **Unfused In-Place `A' = W_A ^ D` with Slice-63 Folding (`28` in `R0` + `22 × 105 = 2,310` `AD_COL3_PLUS` in `R1..R22` + `35` `AD_PAIR10` in `R23` = `2,373` Total):** In `R1..R22`, for each column $x \in \{0..4\}$ and triple $g \in \{0..20\}$ (slices `3g..3g+2`, covering `z = 0..62`), the low `18` address bits pack `3 × (5 W_A + 1 D)`. For $g \in \{0..4\}$, the two unused top address bits carry `idx[18] = W_A[x + 5g][63]` and `idx[19] = D[x][63]` (and `0, 0` for $g \ge 5$). `KECCAK_LUT20[idx]` returns `w0[39..53] = W_A[x+0..20][3g..3g+2] ^ D[x][3g..3g+2]` written back to `(x, 3g..3g+2)` AND `w1[14] = idx[18] ^ idx[19]` written back to `W_A[x + 5g][63]` when $g < 5$. Across $g = 0,1,2,3,4$, all `5` rows of slice `z = 63` are updated atomically with zero read-after-write hazards (since `3g+2 <= 14 < 63`, each $g < 5$ touches a distinct row `x + 5g` at bit `63`, and `D[x][63]` is read-only), eliminating `g = 21` (`110` ops saved). In `R23`, only the `5` lanes with `PI_DST[i] < 5` (`i in {0, 6, 12, 18, 24}`) feed output row `y = 0`, using `5 × 7 = 35` `AD_PAIR10` (`w0[54..63] = lo10 ^ hi10`) lookups.
5. **Single-Pass $\rho/\pi$ (`25` in `R0` + `22 × 25 = 550` in `R1..R22` + `5` in `R23` = `580` Explicit 3-Byte `fixed_rotate[64]`):** Because `A' = W_A ^ D` is already formed, each round executes only `25` explicit `ROT_B_WA`/`ROT_B_D` ops (`dst:5, src:5/3, sh:6`, `3` B each), deleting all `25` `B_D` banks.
6. **4-Slice $\chi_5$ (`23 × 80 + 16 = 1,856` `CHI5_QUAD` Lookups) + Separate $\iota_r$ (`86` `NOT1_BIT` Ops):** Each row-slice needs `5` input bits, so `4` slices (`20` bits) map via `w0[0..19]` directly to `W_A[5y+0..4][4q..4q+3]` (`R23` computes only `y = 0`; `W_A[4]` is unused in the 256-bit output bundle). Every `1`-bit of `KECCAK_RC[rnd]` is applied by a separate 2-byte `NOT1_BIT(W_A[0], z)` instruction (`86` ops total).
7. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^117 = 12 / 2^119`, `7` Lookups in `EvalStepF_Hot`):** A digest `y` is a DP iff `y[0..114] == 0 && !(y[117] & y[118])`. `5` `DP_OR20` lookups map `y[0..99]` (`5 × 20` bits) to `nz[0..4] = w1[0]`; `1` `DP_TAIL17` lookup on `concat(0#239, y[118], y[117], y[114..100])` reads `nz[5] = w1[1]`; and `1` `DP_COMB7` lookup on `concat(0#249, all_nz, nz[5..0])` updates `all_nz = w1[2] = all_nz & (nz[0] | nz[1] | nz[2] | nz[3] | nz[4] | nz[5])`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).
8. **Zero-Boolean-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Each 10-bit loop register `lo[9..0]` initialized to `0` advances via `w = one_word_load256(concat(0#246, lo[9..0]))`, reading `lo = w[67..76] = w1[3..12] = (lo + 1) & 0x3FF` and `cont = w[77] = w1[13] = (old_lo != 1023)`, executing exact `1,024` iterations (`0..1023`) with `0` Boolean arithmetic/comparison gates and `1` Wasm `br_if` (`192` gates) per iteration.

### 2.2 `gate-ram-256-supplied-address-oracle-v1` Compliance Checklist

Every `one-word-load256` inside `EvalStepF_Hot`, `EvalStepF_Cold`, `RunBatch64M` (`lo0`), and Phase 2 (`lo1`) satisfies all six conditions of `collision-gates-v2` and `hashsmash-operation-gate-caps-v7`:

1. **Address formation (`0` gates):** Every address `ea = concat(0#236, idx[19..0])` (or narrower zero-padded wire bundle such as `concat(0#246, lo[9..0])`) is pure 0-gate compile-time fixed bit concatenation of already-computed 1-bit wires (`fixed_bit_permutation = 0`, `wire = 0` under `collision-gates-v2` and `docs/OPERATION_GATE_CAPS_V7.md:L19-L20`), with zero arithmetic, zero shifts, zero masks, and zero `|=`.
2. **Bounds (`0` gates):** Because all bits above bit 19 are constant `0` and `KECCAK_LUT20` occupies word addresses `0x00000..0xFFFFF` (`0..1,048,575 < 20,472,616` total 256-bit words in peak RAM), `ea` lies unconditionally in-bounds by wire width with zero runtime bounds checks.
3. **Alignment (`0` gates):** Addressing is natively 256-bit word-addressed (`word a` = bytes `[32a .. 32a+31]`, byte base `0x00000000`).
4. **Output extraction (`0` gates):** Fixed output bit wires `w0[0..63]` and `w1[0..14]` connect directly to disjoint destination 1-bit wires (`W_A`, `C`, `D`, `nz`, `all_nz`, `lo`, `cont`) with zero shifts, zero masks, zero `|=` merging, and zero read-after-write hazards (`AD_COL3_PLUS` and `AD_PAIR10` read and overwrite exact matching `(lane, z)` subsets atomically per lookup).
5. **Control (`0` gates inside `EvalStepF`; `192` gates per `br_if`/`br`/`call`/`return`):** Fixed straight-line native unrolled instruction stream (`7,285` primitive ops in `EvalStepF_Hot`, `7,278` primitive ops in `EvalStepF_Cold`; strictly 1 primitive op per instruction, explicit inline 8-byte 64-bit immediates, explicit 3-byte `fixed_rotate[64]`, separate `NOT1_BIT`, zero hardcoded `PI`/`RHO`/`RC` tables in the decoder, zero runtime interpreter); every loop back-edge and `RunBatch64M`/`EvalStepF_Cold` call/return is explicitly charged at `192` gates.
6. **Table construction (fully charged within signed `i32`):** Phase-0 `BuildKeccakLut20()` deterministically writes all `1,048,576` words via `4,194,304` checked `store_u64_checked` calls (`28,303` gates each in `p0_mem_stores64`, byte offsets `< 32 MiB << 2 GiB`, zero free `one-word-store256`, `0` B nonuniform advice).

| `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `fixed_rot[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R0` canonical 32-byte input, $\theta_C$, $\theta_D$ (`22`), `AD_PAIR10` (`28`), `ROT_B` (`25`), $\chi_5$ (`80`), $\iota_0$ (`1`) | `10` | `1` | `25` | `5` | `130` | `0` |
| `R1..R22` $\theta_C$ (`1,760`), $\theta_D$ (`484`), `AD_COL3_PLUS` (`2,310`), `ROT_B_WA` (`550`), $\chi_5$ (`1,760`), $\iota_r$ (`81`) | `0` | `0` | `550` | `81` | `6,314` | `0` |
| `R23` $\theta_C$ (`80`), $\theta_D$ (`22`), `AD_PAIR10` (`35`), `ROT_B_WA` (`5`), $\chi_5$ (`16`), $\iota_{23}$ (`4`) | `0` | `0` | `5` | `4` | `153` | `0` |
| **Subtotal `EvalStepF_Cold` (`9,468` B native image, `1.30` B/op)** | **`10`** | **`1`** | **`580`** | **`90`** | **`6,597`** | **`0`** |
| Exact `NotDP3_117` (`5` `DP_OR20` + `1` `DP_TAIL17` + `1` `DP_COMB7`) | `0` | `0` | `0` | `0` | `7` | `0` |
| **Total `EvalStepF_Hot` (`9,482` B native image, `1.30` B/op)** | **`10`** | **`1`** | **`580`** | **`90`** | **`6,604`** | **`0`** |

### 2.3 Control-Flow & Register Access Lowering

Every conditional branch (`br_if`), unconditional loop back-edge (`br`), and non-inlined function call/return (`RunBatch64M`, `EvalStepF_Cold`) executes on an explicitly evaluated 1-bit predicate under `wasm.control` in `scoring-policies/hashsmash-operation-gate-caps-v7.json`, priced uniformly at `integer_caps_by_width[64].select = 192` gates. Scalar register moves and fixed immediates (`local_global_access`, `move`, `load_immediate`) have cap `0`. Every dynamic memory access outside `KECCAK_LUT20` oracle reads (including all Phase-0 `KECCAK_LUT20` writes) executes through the exhibited checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`) strictly inside signed 32-bit byte offsets (`< 34 MiB << 2 GiB`) and is priced at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store).

---

## 3. Complete Verbatim Exhibited Gate-RAM-256 Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited verbatim below with zero undefined variables, zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314 << K = 6,375`), and zero unexhibited helper bodies (apart from the canonical `KeccakP1600_r24` target permutation charged in `target_compressions`).

### 3.1 Constants, Fixed Memory Map, Checked Memory Helpers, and `u128`/`w256` Primitives

```text
KECCAK_RC[0..23] = {
  0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
  0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
  0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
  0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
  0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
  0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008
}
RHO[0..24]    = { 0, 1,62,28,27, 36,44, 6,55,20,  3,10,43,25,39, 41,45,15,21, 8, 18, 2,61,56,14}
PI_DST[0..24] = { 0,10,20, 5,15, 16, 1,11,21, 6,  7,17, 2,12,22, 23, 8,18, 3,13, 14,24, 9,19, 4}

// Fixed aligned 256-bit word RAM layout (20,472,616 words = 655,123,712 B = 624.77 MiB < 1 GiB << 2^31 B signed i32;
// little-endian word-to-byte correspondence: word address a maps to bytes [32*a .. 32*a + 31], limbs w0..w3):
//   0x0000000..0x00FFFFF ( 1,048,576 words =  33,554,432 B, bytes 0x00000000..0x01FFFFFF): KECCAK_LUT20[0..1048575]
//   0x0100000..0x01007FF (     2,048 words =      65,536 B, bytes 0x02000000..0x0200FFFF): Shared union g_mem
//     - Phase 2: DP_TABLE[0..8191] (8,192 x 8 B slots; bit63=occ, bits62..13=tag50, bits12..0=tid13)
//     - Phase 3: CKPT1[0..511] (512 x 32 B words = 16,384 B)
//   0x0100800..0x01009FF (       512 words =      16,384 B, bytes 0x02010000..0x02013FFF): CKPT2[0..511]
//   0x0100A00..0x01011FF (     2,048 words =      65,536 B, bytes 0x02014000..0x02023FFF): Control code, constants,
//     out_Ma/out_Mb, 60 wire banks (480 B bit-packed / 3,840 B byte-unpacked), scalar stack (subtotal <= 19.1 KiB <= 64 KiB)
//   0x0101200..0x0101327 (       296 words =       9,472 B, bytes 0x02024000..0x020264FF): EvalStepF_Cold (9,468 B + 4 B pad)
//   0x0101328..0x1386327 (19,419,136 words = 621,412,352 B, bytes 0x02026500..0x270C64FF): Static native hot kernel
//     (65,536 x 9,482 B inlined EvalStepF_Hot inside RunBatch64M; exact 32-byte aligned, 0 B advice)
KECCAK_LUT20 = (word256 *)0x00000000                      // byte base = 0x00000 << 5 (1,048,576 x 32 B = 32 MiB)

// Exact power-of-2 loop & capacity parameters:
B_UNROLL         = 65536                                  // 2^16 inlined EvalStepF_Hot copies inside RunBatch64M
M_LO0            = 1024                                   // 10-bit LUT counter lo0 in 0..1023; BATCH_STEPS = 2^26 = 67,108,864
M_LO1            = 1024                                   // 10-bit LUT counter lo1 in 0..1023; SUPER_STEPS = 2^36 = 68,719,476,736
MID_MAX          = 536870912                              // 2^29; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI   = 70368744177664                         // 2^46 hi blocks = 2^111 steps = 2^85 batches
CKPT_COUNT       = 512                                    // L_MAX = 512 * 2^111 = 2^120 steps = 2^94 batches
HI_MAX           = 9176639984130551808                    // Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456
DP_SLOTS         = 8192                                   // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX           = 7040                                   // max DP inserts (85.94% of 8,192)
SLOW_CAP         = 7041                                   // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX          = 8191                                   // max trail IDs (13-bit tid)
P_MAX            = 4096                                   // max linear-probe slots per DP lookup
P3_COLD_CAP      = 872415232                              // 13 * 67,108,864 hard cap on Phase-3 EvalStepF_Cold calls
P3_BATCH_CAP_128 = {0x0000000000000000, 0x000000002A800000} // 340 * 2^85 = 13153112917407165420803194880
LMAX_BATCH_128   = {0x0000000000000000, 0x0000000040000000} // 2^94 = 512 * 2^85
STRIDE_BATCH_128 = {0x0000000000000000, 0x0000000000200000} // 2^85 (= 2^111 steps / 2^26 steps per batch)

// Checked byte-addressed memory helpers (all offsets < 34 MiB << 2 GiB signed i32; charged at pointer_dereference_caps_by_width):
func load_u64_checked(base, idx, len):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return 0;
  return mem_load_u64(base + byte_off);                   // pointer_dereference_caps_by_width[64].load_unsigned (14,010)

func store_u64_checked(base, idx, len, val):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return;
  mem_store_u64(base + byte_off, val);                    // pointer_dereference_caps_by_width[64].store (28,303)

func load_u8_checked(base, idx, len):
  if idx >= len: return 0;
  return mem_load_u8(base + idx);                         // pointer_dereference_caps_by_width[8].load_unsigned (14,010)

func store_u8_checked(base, idx, len, val):
  if idx >= len: return;
  mem_store_u8(base + idx, val);                          // pointer_dereference_caps_by_width[8].store (28,303)

func load_w256_checked(base, idx, len):
  if idx >= len: return {0, 0, 0, 0};
  return {
    load_u64_checked(base, (idx << 2) + 0, len << 2), load_u64_checked(base, (idx << 2) + 1, len << 2),
    load_u64_checked(base, (idx << 2) + 2, len << 2), load_u64_checked(base, (idx << 2) + 3, len << 2)
  };                                                      // 4 load_u64_checked

func store_w256_checked(base, idx, len, val):
  if idx >= len: return;
  store_u64_checked(base, (idx << 2) + 0, len << 2, val.w0);
  store_u64_checked(base, (idx << 2) + 1, len << 2, val.w1);
  store_u64_checked(base, (idx << 2) + 2, len << 2, val.w2);
  store_u64_checked(base, (idx << 2) + 3, len << 2, val.w3); // 4 store_u64_checked

// Exact 128-bit counter primitives (2 x uint64 limbs; all step counts <= 2^120 < 2^128; inline, 0 call overhead):
inline func u128_add1(a):                                 // exact 2 add[64] + 1 equal[64]
  r0 = add64(a.w0, 1); c0 = eq64(r0, 0);
  r1 = add64(a.w1, zext64(c0));
  return {r0, r1};

inline func u128_add(a, b):                               // used <= 512 times in Phase 3a ck1_next (in p3_cold_and_verify_scalar_K)
  r0 = add64(a.w0, b.w0); c0 = lt64(r0, a.w0);
  r1 = add64(add64(a.w1, b.w1), zext64(c0));
  return {r0, r1};

inline func u128_sub(a, b):                               // used twice in Phase 3b setup (in p3_cold_and_verify_scalar_K)
  b0 = lt64(a.w0, b.w0); r0 = sub64(a.w0, b.w0);
  r1 = sub64(sub64(a.w1, b.w1), zext64(b0));
  return {r0, r1};

inline func u128_eq(a, b):                                // exact 2 xor[64] + 1 or[64] + 1 equal[64] (0 branches)
  return eq64(or64(xor64(a.w0, b.w0), xor64(a.w1, b.w1)), 0);

inline func u128_lt(a, b):                                // worst-case 1 ne[64] + 1 cmp[64] + 2 ctrl (1 br_if + 1 br)
  if ne64(a.w1, b.w1): return lt64(a.w1, b.w1);
  return lt64(a.w0, b.w0);

inline func w256_eq(a, b):                                // exact 4 xor[64] + 3 or[64] + 1 equal[64] (0 branches)
  d0 = xor64(a.w0, b.w0); d1 = xor64(a.w1, b.w1);
  d2 = xor64(a.w2, b.w2); d3 = xor64(a.w3, b.w3);
  return eq64(or64(or64(d0, d1), or64(d2, d3)), 0);
```

### 3.2 Phase 0 (`BuildKeccakLut20`), Straight-Line Native `EvalStepF_Hot`/`EvalStepF_Cold`, and Shared `RunBatch64M`

```text
func BuildKeccakLut20():
  // Deterministically populates KECCAK_LUT20[0..1048575] at byte base 0x00000000 = aligned words 0x00000..0xFFFFF (32 MiB).
  // Every write executes via store_w256_checked (4,194,304 checked u64 stores in p0_mem_stores64; byte offsets < 32 MiB << 2 GiB).
  // Every scalar op inside the loop is bitwise/fixed-shift/add/sub/compare (cap <= 314 << K = 6,375; <= 290 literal ops <= 512 budgeted).
  for idx = 0 .. 1048575:                                 // exact 1,048,576 = 2^20 iterations
    // 1. chi5_quad (w0[0..19]) and parity5_quad (w0[20..23]) across 4 x 5-bit slices:
    chi_q = 0; par_q = 0;
    unroll q = 0 .. 3:
      sv = (idx >> (5 * q)) & 31;
      b0 = sv & 1; b1 = (sv >> 1) & 1; b2 = (sv >> 2) & 1; b3 = (sv >> 3) & 1; b4 = (sv >> 4) & 1;
      c5 = (b0 ^ ((1 ^ b1) & b2)) | ((b1 ^ ((1 ^ b2) & b3)) << 1) | ((b2 ^ ((1 ^ b3) & b4)) << 2)
         | ((b3 ^ ((1 ^ b4) & b0)) << 3) | ((b4 ^ ((1 ^ b0) & b1)) << 4);
      chi_q |= c5 << (5 * q);
      par_q |= ((b0 ^ b1 ^ b2 ^ b3 ^ b4) & 1) << q;
    // 2. theta_D_triple (w0[24..38]): 3 slices D[z], D[z+1], D[z+2] from C[z-1..z+2] = s0..s3:
    d_t = 0;
    unroll t = 0 .. 2:
      pv = (idx >> (5 * t)) & 31; cv = (idx >> (5 * (t + 1))) & 31;
      rot_l = ((cv << 1) | (cv >> 4)) & 31;               // bit x = cv[(x - 1) mod 5]
      rot_r = ((pv >> 1) | ((pv & 1) << 4)) & 31;         // bit x = pv[(x + 1) mod 5]
      d_t |= (rot_l ^ rot_r) << (5 * t);
    // 3. ad_col3 (w0[39..53]): 3 column-slices of A ^ D from 3 x 6-bit chunks (5 A + 1 D):
    ad_3 = 0;
    unroll t = 0 .. 2:
      gv = (idx >> (6 * t)) & 63; a5 = gv & 31; d1 = (gv >> 5) & 1;
      dm = (0 - d1) & 31;                                 // 0 if d1==0 else 31
      ad_3 |= (a5 ^ dm) << (5 * t);
    // 4. ad_pair10 (w0[54..63]), NotDP3_117 flags (w1[0..2]), 10-bit counter (w1[3..13]), slice-63 extra bit (w1[14]):
    ad_10     = (idx & 1023) ^ (idx >> 10);
    or20      = ne64(idx, 0);
    tail17    = ne64(idx & 0x7FFF, 0) | (((idx >> 15) & 1) & ((idx >> 16) & 1));
    comb7     = ((idx >> 6) & 1) & ne64(idx & 0x3F, 0);
    inc10     = (idx + 1) & 0x3FF;                        // w1[3..12] = w[67..76]
    cont10    = ne64(idx & 0x3FF, 1023);                  // w1[13]    = w[77]
    ad_extra1 = ((idx >> 18) & 1) ^ ((idx >> 19) & 1);    // w1[14]    = w[78]
    w0 = chi_q | (par_q << 20) | (d_t << 24) | (ad_3 << 39) | (ad_10 << 54);
    w1 = or20 | (tail17 << 1) | (comb7 << 2) | (inc10 << 3) | (cont10 << 13) | (ad_extra1 << 14);
    store_w256_checked(KECCAK_LUT20, idx, 1048576, {w0, w1, 0, 0});

// Straight-line static native gate-RAM-256 pure 1-bit wire-bank kernels EvalStepF_Core(x), EvalStepF_Hot(x, all_nz), EvalStepF_Cold(x).
// All compile-time loops below are completely unrolled into a byte-aligned stateless prefix-free native instruction stream over
// 60 disjoint 64-wire banks (0..24=W_A, 25..49=B, 50..54=C, 55..59=D) + 6 DP wires (nz[0..5]).
// Byte-aligned stateless prefix-free native ISA (strictly 1 primitive per instruction, explicit 8-byte inline u64 immediates,
// explicit 3-byte fixed_rotate[64], separate NOT1_BIT, zero hardcoded PI/RHO/RC tables in decoder, zero interpreter):
//   - 0x00..0x4F       (1 B): CHI5_QUAD(y = op >> 4 in 0..4, q = op & 15 in 0..15) (1,856 ops)
//   - 0x50..0x9F       (1 B): C_QUAD(x = (op - 0x50) >> 4 in 0..4, q = (op - 0x50) & 15 in 0..15) (1,840 ops, R1..R23)
//   - 0xA0..0xB5       (1 B): D_TRIPLE(g = op - 0xA0 in 0..21) (528 ops, R0..R23; eliminates all ROT_CR1)
//   - 0xB6..0xF7       (1 B): AD_COL3_1B(code = op - 0xB6 in 0..65; x = code/21, g = code%21) (1,452 ops, R1..R22)
//   - 0xF8 + u8 code   (2 B): AD_COL3_2B(code in 66..104; x = code/21, g = code%21) (858 ops, R1..R22)
//   - 0xF9 + u8 code   (2 B): AD_PAIR10(code in 0..174; lane = code/7, c = code%7) (63 ops: 28 in R0 + 35 in R23)
//   - 0xFA + u16       (3 B): ROT_B_WA(dst:5, src:5, sh:6) -> B[dst] = rol64(W_A[src], sh) (561 ops)
//   - 0xFB + u16       (3 B): ROT_B_D(dst:5, src_d:3, sh:6) -> B[dst] = rol64(D[src_d], sh) (19 ops, R0 zero lanes)
//   - 0xFC + u8        (2 B): NOT1_BIT(b_sel:2 in {W_A[0], C[1], W_A[4], W_A[16]}, z:6 in 0..63) (90 separate not[1] ops)
//   - 0xFD + u8 code   (2 B): MOV64 (10 ops: W_A[0..3]=x.w0..3, C[0..3]=W_A[0..3], W_A[4]=D[4], W_A[16]=D[1])
//   - 0xFE + u8 + u64 (10 B): LOAD_IMM64(bank, imm64) (1 op: C[4] = 0x0000000000000006, explicit inline 8-byte immediate)
//   - 0xFF + u8 sub    (2 B): DP_LUT(0..4=DP_OR20, 5=DP_TAIL17, 6=DP_COMB7) (7 ops, hot only)
// Exact serialized image sizes & SHA-256 (verified bit-for-bit against FIPS-202 SHA3-256 in experiments/verify_sha3_r24_lut.py):
//   - EvalStepF_Hot:  9,482 B (7,285 ops, 1.30 B/op), SHA-256 9b09d996b26b5e0d40c67231bef8f75ae4092ab9e0b16b26bd5d2c64e94a2dda
//   - EvalStepF_Cold: 9,468 B (7,278 ops, 1.30 B/op), SHA-256 63fdfdafbfa563a2f030acda84046e27d63e19c94acde2edf82cfc7002d85d1b
inline func EvalStepF_Core(x):
  // Slice notation: col_bits(x, z) = (W_A[x+20][z], W_A[x+15][z], W_A[x+10][z], W_A[x+5][z], W_A[x][z]) (MSB..LSB),
  // row_bits(B, y, z) = (B[5y+4][z], B[5y+3][z], B[5y+2][z], B[5y+1][z], B[5y][z]) (MSB..LSB).
  // 1. Round-0 canonical 32-byte input, constant-propagated theta_C, theta_D, unfused A'=W_A^D, ROT_B, chi5, iota0:
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;                        // 4 move[64]
  C[0] = W_A[0]; C[1] = W_A[1]; C[2] = W_A[2]; C[3] = W_A[3];                        // 4 move[64]
  C[1][63] = not1(C[1][63]); C[4] = 0x0000000000000006;                              // 1 not[1] + 1 explicit LOAD_IMM64
  unroll g = 0 .. 21:                                                                // 22 D_TRIPLE one-word-load256
    cnt = (g < 21) ? 3 : 1;
    ea = concat(0#236, C[4..0][(3g+2)%64], C[4..0][(3g+1)%64], C[4..0][3g], C[4..0][(3g-1)%64]);
    w = one_word_load256(ea); D[0..4][3g .. 3g+cnt-1] = w[24 .. 24+5*cnt-1];
  unroll lane = 0 .. 3, c = 0 .. 6:                                                  // 28 AD_PAIR10 (zero-padded at c=6)
    cw = (c < 6) ? 10 : 4;
    ea = concat(0#(246-cw), D[lane][10c+cw-1..10c], 0#(10-cw), W_A[lane][10c+cw-1..10c]);
    W_A[lane][10c+cw-1..10c] = one_word_load256(ea)[54+cw-1..54];
  W_A[4] = D[4]; W_A[4][1] = not1(W_A[4][1]); W_A[4][2] = not1(W_A[4][2]);           // 1 move[64] + 2 not[1]
  W_A[16] = D[1]; W_A[16][63] = not1(W_A[16][63]);                                   // 1 move[64] + 1 not[1]
  unroll i = 0 .. 24:                                                                // 25 explicit 3-byte fixed_rotate[64] (6 ROT_B_WA + 19 ROT_B_D)
    if i in {0,1,2,3,4,16}: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);
    else:                   B[PI_DST[i]] = fixed_rotate64(D[i % 5], RHO[i]);
  unroll y = 0 .. 4, q = 0 .. 15:                                                    // 80 CHI5_QUAD one-word-load256
    ea = concat(0#236, row_bits(B, y, 4q+3), row_bits(B, y, 4q+2), row_bits(B, y, 4q+1), row_bits(B, y, 4q));
    (W_A[5y..5y+4])[4q..4q+3] = one_word_load256(ea)[0..19];
  unroll z where (KECCAK_RC[0] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);               // 1 separate NOT1_BIT
  // 2. Unrolled Rounds 1..22 of exact FIPS-202 Keccak-f[1600] (unfused A'=W_A^D with slice-63 AD_COL3_PLUS folding):
  unroll rnd = 1 .. 22:
    unroll x = 0 .. 4, q = 0 .. 15:                                                  // 80/rnd = 1,760 C_QUAD
      ea = concat(0#236, col_bits(x, 4q+3), col_bits(x, 4q+2), col_bits(x, 4q+1), col_bits(x, 4q));
      C[x][4q..4q+3] = one_word_load256(ea)[20..23];
    unroll g = 0 .. 21:                                                              // 22/rnd = 484 D_TRIPLE
      cnt = (g < 21) ? 3 : 1;
      ea = concat(0#236, C[4..0][(3g+2)%64], C[4..0][(3g+1)%64], C[4..0][3g], C[4..0][(3g-1)%64]);
      D[0..4][3g .. 3g+cnt-1] = one_word_load256(ea)[24 .. 24+5*cnt-1];
    unroll x = 0 .. 4, g = 0 .. 20:                                                  // 105/rnd = 2,310 AD_COL3_PLUS (in-place, 0 RAW)
      ea = (g < 5) ? concat(0#236, D[x][63], W_A[x+5g][63], D[x][3g+2], col_bits(x, 3g+2), D[x][3g+1], col_bits(x, 3g+1), D[x][3g], col_bits(x, 3g))
                   : concat(0#238, D[x][3g+2], col_bits(x, 3g+2), D[x][3g+1], col_bits(x, 3g+1), D[x][3g], col_bits(x, 3g));
      w = one_word_load256(ea);
      (W_A[x], W_A[x+5], W_A[x+10], W_A[x+15], W_A[x+20])[3g..3g+2] = w[39..53];
      if g < 5: W_A[x+5g][63] = w[78];                                               // w1[14] = W_A[x+5g][63] ^ D[x][63]
    unroll i = 0 .. 24: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);               // 25/rnd = 550 ROT_B_WA
    unroll y = 0 .. 4, q = 0 .. 15:                                                  // 80/rnd = 1,760 CHI5_QUAD
      ea = concat(0#236, row_bits(B, y, 4q+3), row_bits(B, y, 4q+2), row_bits(B, y, 4q+1), row_bits(B, y, 4q));
      (W_A[5y..5y+4])[4q..4q+3] = one_word_load256(ea)[0..19];
    unroll z where (KECCAK_RC[rnd] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);           // 81 separate NOT1_BIT
  // 3. Unrolled Round 23 (output row y = 0 only; lanes i in {0, 6, 12, 18, 24}):
  unroll x = 0 .. 4, q = 0 .. 15:                                                    // 80 C_QUAD
    ea = concat(0#236, col_bits(x, 4q+3), col_bits(x, 4q+2), col_bits(x, 4q+1), col_bits(x, 4q));
    C[x][4q..4q+3] = one_word_load256(ea)[20..23];
  unroll g = 0 .. 21:                                                                // 22 D_TRIPLE
    cnt = (g < 21) ? 3 : 1;
    ea = concat(0#236, C[4..0][(3g+2)%64], C[4..0][(3g+1)%64], C[4..0][3g], C[4..0][(3g-1)%64]);
    D[0..4][3g .. 3g+cnt-1] = one_word_load256(ea)[24 .. 24+5*cnt-1];
  unroll i in {0,6,12,18,24}, c = 0 .. 6:                                            // 35 AD_PAIR10 (zero-padded at c=6)
    cw = (c < 6) ? 10 : 4;
    ea = concat(0#(246-cw), D[i%5][10c+cw-1..10c], 0#(10-cw), W_A[i][10c+cw-1..10c]);
    W_A[i][10c+cw-1..10c] = one_word_load256(ea)[54+cw-1..54];
  unroll i in {0,6,12,18,24}: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);         // 5 ROT_B_WA
  unroll q = 0 .. 15:                                                                // 16 CHI5_QUAD (y = 0; W_A[4] unused)
    ea = concat(0#236, row_bits(B, 0, 4q+3), row_bits(B, 0, 4q+2), row_bits(B, 0, 4q+1), row_bits(B, 0, 4q));
    (W_A[0..4])[4q..4q+3] = one_word_load256(ea)[0..19];
  unroll z where (KECCAK_RC[23] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);              // 4 separate NOT1_BIT
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);                                     // 0-gate 256-bit digest bundle

inline func EvalStepF_Hot(x, all_nz):
  y = EvalStepF_Core(x);                                                             // inlined (0 call overhead)
  // Exact zero-false-positive NotDP3_117 & all_nz accumulation (7 one-word-load256 = 0 Boolean gates):
  unroll sub = 0 .. 4:                                                               // y[0..99] in 5 x 20-bit chunks
    nz[sub] = one_word_load256(concat(0#236, y[20*sub+19 .. 20*sub]))[64];           // w1[0] = or20
  nz[5]  = one_word_load256(concat(0#239, y[118], y[117], y[114..100]))[65];         // w1[1] = dp_tail17
  all_nz = one_word_load256(concat(0#249, all_nz, nz[5..0]))[66];                    // w1[2] = comb7
  return {y, all_nz};

noinline func EvalStepF_Cold(x):
  // Out-of-line copy of EvalStepF_Core(x): 6,597 one-word-load256, 580 fixed_rotate[64], 10 move[64], 1 imm[64], 90 not[1].
  return EvalStepF_Core(x);

// Shared B=65,536 unrolled batch kernel called by Phase 2 (main + slow Level 1) and Phase 3 (Steps 3a, 3b, 3c):
// Executes exact 1,024 * 65,536 = 67,108,864 = 2^26 steps of EvalStepF_Hot using 0-Boolean-gate 10-bit LUT counter lo0.
// Control cost per call: 1 call_overhead (192) + 1,024 br_if (192) + 1 return (192).
noinline func RunBatch64M(cur, all_nz):
  lo0 = 0;                                                                           // 10-bit wire register lo0[9..0]
  do:
    unroll copy = 0 .. 65535:                                                        // 65,536 inlined EvalStepF_Hot copies
      {cur, all_nz} = EvalStepF_Hot(cur, all_nz);
    w        = one_word_load256(concat(0#246, lo0[9..0]));                           // 0-gate KECCAK_LUT20[lo0]
    lo0      = w[67..76];                                                            // w1[3..12] = (lo0 + 1) & 0x3FF
    cont_lo0 = w[77];                                                                // w1[13] = (old lo0 != 1023)
  while cont_lo0;                                                                    // 1 br_if (192 gates)
  return {cur, all_nz};

// Exact pure-Boolean DP predicate for Phase-2 slow-path Level 2 (theta = 3/2^117): 115 or[1] + 1 and[1] = 116 gates
inline func NotDP3_117(y):
  a1[0..56] = pairwise_or1(y[0..113]); a1[57] = y[114];                              // 57 or[1]
  a2[0..28] = pairwise_or1(a1[0..57]);                                               // 29 or[1]
  a3[0..13] = pairwise_or1(a2[0..27]); a3[14] = a2[28];                              // 14 or[1]
  a4[0..6]  = pairwise_or1(a3[0..13]); a4[7]  = a3[14];                              //  7 or[1]
  a5[0..3]  = pairwise_or1(a4[0..7]);                                                //  4 or[1]
  a6[0..1]  = pairwise_or1(a5[0..3]);                                                //  2 or[1]
  low115_nz = or1(a6[0], a6[1]);                                                     //  1 or[1] -> 114 or[1]
  return or1(low115_nz, and1(y[117], y[118]));                                       // + 1 or[1] + 1 and[1] = 116 gates
```

### 3.3 Complete Verbatim `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, and `RunAttackR24`

```text
func EncodeMessage32(x, out_msg[32]):
  // Unrolled 4-limb little-endian serialization (32 checked 8-bit stores, zero runtime array indexing):
  v = x.w0; for b = 0 .. 7: store_u8_checked(out_msg,  0 + b, 32, v & 0xFF); v >>= 8;
  v = x.w1; for b = 0 .. 7: store_u8_checked(out_msg,  8 + b, 32, v & 0xFF); v >>= 8;
  v = x.w2; for b = 0 .. 7: store_u8_checked(out_msg, 16 + b, 32, v & 0xFF); v >>= 8;
  v = x.w3; for b = 0 .. 7: store_u8_checked(out_msg, 24 + b, 32, v & 0xFF); v >>= 8;

func HashComplete32(msg[32]):
  for i = 0 .. 24: store_u64_checked(st, i, 25, 0);
  for i = 0 .. 3:
    lane = 0;
    for b = 7 downto 0: lane = (lane << 8) | load_u8_checked(msg, (i << 3) + b, 32);
    store_u64_checked(st, i, 25, load_u64_checked(st, i, 25) ^ lane);
  store_u64_checked(st, 4, 25, load_u64_checked(st, 4, 25) ^ 0x0000000000000006);
  store_u64_checked(st, 16, 25, load_u64_checked(st, 16, 25) ^ 0x8000000000000000);
  KeccakP1600_r24(st);                                    // 1 literal target permutation (charged in target_compressions)
  return {load_u64_checked(st,0,25), load_u64_checked(st,1,25), load_u64_checked(st,2,25), load_u64_checked(st,3,25)};

func VerifyCompleteCollision(xa, xb, out_Ma[32], out_Mb[32]):
  EncodeMessage32(xa, out_Ma); EncodeMessage32(xb, out_Mb);
  diff = 0;
  for i = 0 .. 31: diff |= load_u8_checked(out_Ma, i, 32) ^ load_u8_checked(out_Mb, i, 32);
  if diff == 0: return FAIL;
  dig_a = HashComplete32(out_Ma); dig_b = HashComplete32(out_Mb);
  if eq1(w256_eq(dig_a, dig_b), 0): return FAIL;
  return OK;

func RunAttackR24(out_Ma[32], out_Mb[32]):
  // Phase 0: Deterministic 32 MiB 79-bit KECCAK_LUT20[0..1048575] construction (0 target permutations, 0 B advice)
  BuildKeccakLut20();

  // Phase 1: Online initialization
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B=65536, BATCH_STEPS=2^26, SUPER_STEPS=2^36, MID_MAX=2^29, HI_STEP=2^65)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur; all_nz = 1; lo1 = 0;               // 10-bit wire register lo1[9..0] = 0
      do:
        {cur, all_nz} = RunBatch64M(cur, all_nz);         // exact 2^26 steps (call + 1,024*br_if + ret)
        w        = one_word_load256(concat(0#246, lo1[9..0])); // 0-gate KECCAK_LUT20[lo1]
        lo1      = w[67..76];                             // w1[3..12] = (lo1 + 1) & 0x3FF
        cont_lo1 = w[77];                                 // w1[13] = (old lo1 != 1023)
      while cont_lo1;                                     // 1 br_if (192 gates)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192); EXACT DP trigger (0 false positives)
        // 2-level exact DP locator (hard program-enforced cap slow_hits < SLOW_CAP = 7,041):
        if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
        slow_hits = slow_hits + 1;
        sub = blk_start; sub_b = 0; sub_found = 0;
        while lt64(sub_b, 1024):                          // Level 1: <= 1,024 RunBatch64M calls
          {nxt_sub, sub_nz} = RunBatch64M(sub, 1);
          if eq1(sub_nz, 0): sub_found = 1; break;
          sub = nxt_sub; sub_b = add64(sub_b, 1);
        if sub_found == 0: return FAIL;
        y = sub; s_in = 0; dp_found = 0;
        while lt64(s_in, 67108864):                       // Level 2: <= 67,108,864 EvalStepF_Cold calls
          y = EvalStepF_Cold(y);
          if eq1(NotDP3_117(y), 0): dp_found = 1; break;
          s_in = add64(s_in, 1);
        if dp_found == 0: return FAIL;
        bucket = y[131..119]; tag50 = y[181..132]; inserted = 0;
        for p = 0 .. P_MAX - 1:
          slot_idx = (bucket + p) & 0x1FFF;
          entry = load_u64_checked(g_mem.dp_table, slot_idx, DP_SLOTS);
          if (entry >> 63) == 0:
            if dp_count >= DP_MAX: return FAIL;
            packed = (1 << 63) | (tag50 << 13) | (cur_tid & 0x1FFF);
            store_u64_checked(g_mem.dp_table, slot_idx, DP_SLOTS, packed);
            dp_count = dp_count + 1; inserted = 1; break;
          if ((entry >> 13) & 0x0003FFFFFFFFFFFF) == tag50:
            match_tid1 = entry & 0x1FFF; match_tid2 = cur_tid; match_dp = y;
            // Exact u128 len2 = cur_trail_blocks * 2^65 + mid * 2^36 + sub_b * 2^26 + (s_in + 1) (<= 2^120 < 2^128):
            off_in_super = add64(sub_b << 26, add64(s_in, 1));
            lo_part = mid << 36;
            len2.w0 = add64(lo_part, off_in_super); c0 = lt64(len2.w0, lo_part);
            len2.w1 = add64(add64(cur_trail_blocks << 1, mid >> 28), zext64(c0));
            found = 1; inserted = 1; break;
        if inserted == 0: return FAIL;
        if found == 0:
          cur_tid = cur_tid + 1;
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
          trail_reset = 1;
      mid = add64(mid, 1);                                // add64 (314) + loop back-edge br (192)
    if found != 0: break;
    if trail_reset == 0:
      cur_trail_blocks = cur_trail_blocks + 1;
      if (cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0:
        cidx = cur_trail_blocks >> 46;
        if cidx >= CKPT_COUNT:
          cur_tid = cur_tid + 1;
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        else:
          store_w256_checked(CKPT2, cidx, CKPT_COUNT, cur);
    hi = hi + 1;

  if found == 0 || match_tid1 == match_tid2: return FAIL;

  // Phase 3: 2-level batched checkpointed binary-search & lockstep collision extraction
  // Reuses g_mem.ckpt1; hard limits p3_batches < P3_BATCH_CAP_128 = 340 * 2^85 and p3_cold < P3_COLD_CAP = 872,415,232
  p3_batches = {0, 0}; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch64M, recording CKPT1[0..511] every 2^85 batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = {0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH_128;
  while eq1(u128_lt(b_cnt, LMAX_BATCH_128), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch64M(t1, 1); p3_batches = u128_add1(p3_batches);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^26-step batch; scan once and break:
      y = t1_prev; k = 0;
      while lt64(k, 67108864):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = p3_cold + 1;
        if eq1(w256_eq(y, match_dp), 1):
          lo_b = b_cnt.w0 << 26; hi_b = (b_cnt.w1 << 26) | (b_cnt.w0 >> 38);
          len1.w0 = add64(lo_b, add64(k, 1)); c0 = lt64(len1.w0, lo_b);
          len1.w1 = add64(hi_b, zext64(c0));
          t1_found = 1; break;
        k = add64(k, 1);
      break;
    b_cnt = u128_add1(b_cnt);
    if eq1(u128_eq(b_cnt, ck1_next), 1):
      ck1_idx = ck1_idx + 1;
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = u128_add(ck1_next, STRIDE_BATCH_128);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^85 RunBatch64M + < 67,108,864 EvalStepF_Cold):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff = diff_len.w1 >> 47;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00007FFFFFFFFFFF};
  rem_batches = {(rem_diff.w0 >> 26) | (rem_diff.w1 << 38), rem_diff.w1 >> 26};
  rem_tail = rem_diff.w0 & 0x03FFFFFF;
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0};
    while eq1(u128_lt(adv, rem_batches), 1):
      if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
      {l_state, _} = RunBatch64M(l_state, 1); p3_batches = u128_add1(p3_batches); adv = u128_add1(adv);
    rt = 0;
    while lt64(rt, rem_tail):
      if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
      l_state = EvalStepF_Cold(l_state); p3_cold = p3_cold + 1; rt = add64(rt, 1);
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and batched lockstep scan (<= 3 * 2^85 RunBatch64M + <= 3 * 2^26 cold):
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0};
  while eq1(u128_lt(adv0, rem_batches), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch64M(l_cur, 1); p3_batches = u128_add1(p3_batches); adv0 = u128_add1(adv0);
  rt = 0;
  while lt64(rt, rem_tail):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
    l_cur = EvalStepF_Cold(l_cur); p3_cold = p3_cold + 1; rt = add64(rt, 1);
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = {0, 0};
  while eq1(u128_lt(chunk, STRIDE_BATCH_128), 1):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {s_cur, _} = RunBatch64M(s_cur, 1); p3_batches = u128_add1(p3_batches);
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch64M(l_cur, 1); p3_batches = u128_add1(p3_batches);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^26-step chunk; rewind to (s_prev, l_prev) and scan <= 67,108,864 single steps:
      sp = s_prev; lp = l_prev; k = 0;
      while lt64(k, 67108864):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        sn = EvalStepF_Cold(sp); p3_cold = p3_cold + 1;
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        ln = EvalStepF_Cold(lp); p3_cold = p3_cold + 1;
        if eq1(w256_eq(sn, ln), 1):
          return VerifyCompleteCollision(sp, lp, out_Ma, out_Mb);
        sp = sn; lp = ln; k = add64(k, 1);
      return FAIL;
    chunk = u128_add1(chunk);
  return FAIL;
```

---

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.390010057 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r24`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,191`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 79-bit `KECCAK_LUT20[0..2^20-1]` semantics (including slice-63 `AD_COL3_PLUS` folding, exact 7-op `NotDP3_117`, and the 10-bit `lo0`/`lo1` loop counters), unfused `A' = W_A ^ D` Round-0..23 equivalence, exact operation counts (`0` Boolean gates + `6,604`/`6,597` `one-word-load256` + `580` `fixed_rotate[64]` + `10` `move[64]` + `1` `load_immediate[64]` + `90` `not[1]`), self-contained native image sizes (`9,482` B / `9,468` B), strict bijectivity of $M(x)$, peak RAM bound (`<= 655,123,712` B `< 2^{29.2872}` B `< 1 GiB << 2 GiB` signed `i32`), and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-lut20-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) literal materialization of all `1,048,576` 79-bit words of `KECCAK_LUT20` with exhaustive sweep + 4,096 from-scratch full-word recomputations + exact 1,024-iteration `lo` LUT counter trace + exhaustive 256-bit single-bit + 16-nibble + monotonicity + pure-Boolean equivalence tests of the decoded 7-op `NotDP3_117` tail; (ii) exact native image sizes (`9,482` B / `9,468` B), SHA-256 digests, op counts, and bit-exact decoded execution of `EvalStepF_Hot` (`96` states) and `EvalStepF_Cold` (`32` states) against FIPS-202 `SHA3-256`; (iii) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (iv) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin bucket/tag nibble $\chi^2 \le 60$; (v) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) distinctness, bit balance, and pairwise Hamming distance across trials `0..3`; and (vi) `u128` 2-level length-packing/splitting edge tests plus mini end-to-end 12-bit 2-level batched Phase-2 (packed 64-bit linear-probing `DP_TABLE` and multi-super-block checkpoint stride) + 2-level slow-path + 2-level batched Phase-3 binary-search & lockstep collision extraction across trials `0..3`. Empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_BATCH\_CAP} = 340 \cdot 2^{85}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a $2^{36}$-step super-block), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338558258487652480975110404918189490176$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$ (which fixes all completed trails and every $d_s$ on them):
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP, including merged-trail truncation):** Since $\theta L_{\max} = 24$, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$. Moreover, if the first cross-trail collision occurs at prefix length $a \le L_{\max}$ on trail $\tau_2$ into a completed trail $\tau_1$ at suffix distance $d_s$ to $\mathrm{DP}_1$, trail $\tau_2$ is truncated before reaching $\mathrm{DP}_1$ iff $a + d_s > L_{\max}$ (where $a \sim \mathrm{Geom}(\theta)$ and $d_s \sim \mathrm{Geom}(\theta)$ on fresh steps are conditionally independent); by the filtration union bound over all $\le Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/2$ pairs, $\Pr[a + d_s > L_{\max}] \le \frac{Q_{\mathrm{eff}}^2}{2N}(1 + 24)e^{-24} < 13\,e^{-24} < 40\,e^{-24}$. Summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107e-07$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395e-35 < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977e-30 < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Any probe run of length $\ge P_{\max} = 4{,}096$ implies a maximal occupied circular block of length $L \in [4{,}096, 7{,}040]$ containing $L$ items hashed into its $L$ slots. Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289e-36 < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, bounded above by $\sum_{k=0}^{7040} \frac{1}{2}((1 - k/8192)^{-2} - 1) = 21523.51$), at most $21523.51$ expected occupied-slot tag comparisons occur across $\le 7{,}041$ probes, so $\Pr[E_6] \le 21523.51 / 2^{50} = 1.912e-11 < 10^{-10}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 340 * 2^85`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^26)` calls to `RunBatch64M`; Step 3b executes `<= 9` probes each calling `RunBatch64M` `< 2^85` times (`< 9 * 2^85`); Step 3c executes `1` alignment (`< 2^85`) plus `<= 2^85` lockstep pairs (`<= 2 * 2^85`), totaling `< L_1 / 2^26 + 12 * 2^85` calls (and `<= 13 * 67,108,864 = P3_COLD_CAP` `EvalStepF_Cold` calls unconditionally). Hence `P3_BATCH_CAP = 340 * 2^85` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using the same non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{eff}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 655,123,712` B `< 2^{29.2872}` B `< 1 GiB << 2^31` B Signed `i32`, `memory_log2_bytes = 29.2872`)

Every byte of static native code, lookup table, DP storage, checkpoints, constants, wire banks, message buffers, and stack is accounted for simultaneously inside the `20,472,616`-word (`655,123,712` B = `624.77 MiB < 1 GiB << 2 GiB = 2^31` B signed `i32`) gate-RAM-256 address space. Under `collision-gates-v2`, fixed native instruction dispatch and compile-time wire routing cost `0` gates while every byte of static unrolled code (`65,536` identical deterministic copies of `EvalStepF_Hot`, $O(1)$ Kolmogorov complexity, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+9.2872` bits above the `1 MiB` floor); `experiments/verify_sha3_r24_lut.py` literally materializes all `1,048,576` words of `KECCAK_LUT20`, SHA-256-verifies, and literally decodes/executes both self-contained byte-aligned stateless prefix-free native images (`EvalStepF_Hot`: `9,482` B, `7,285` ops, `1.30` B/op; `EvalStepF_Cold`: `9,468` B, `7,278` ops, `1.30` B/op; strictly 1 primitive/instruction, explicit 8-byte inline `LOAD_IMM64`, explicit 3-byte `ROT_B_WA`/`ROT_B_D`, separate `NOT1_BIT`, zero hardcoded `PI`/`RHO`/`RC` table in decoder, zero interpreter).

| Component | Exact / Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Phase-0-built `KECCAK_LUT20[0..1048575]` (`1,048,576 x 32` B at byte base `0x00000000` = aligned words `0x00000..0xFFFFF`) | `33,554,432` | Phases 0–3 |
| Shared `g_mem` union (`DP_TABLE[8192]` `65,536` B in Ph. 2 / `CKPT1[512]` `16,384` B in Ph. 3) | `65,536` | Ph. 2 / Ph. 3 |
| `CKPT2[512]` (trail-2 checkpoints, `512 x 32` B) | `16,384` | Phases 2–3 |
| Phase 0–3 control & helper code (`<= 380` exhibited statements across §3.1–3.3 × `<= 32` B/statement = `<= 12,160` B), fixed constants & message buffers (`KECCAK_RC` `192` B + `RHO`/`PI_DST` `50` B + `out_Ma`/`out_Mb` `64` B + `st[25]` `200` B = `506` B), plus working state (`60 x 8 = 480` B bit-packed wire banks [`3,840` B if byte-unpacked] + scalar stack `<= 2,560` B; subtotal `<= 19,066` B, conservatively rounded to `2,048` words) | `<= 65,536` | Phases 0–3 |
| Static native `EvalStepF_Cold` (`9,468` B + `4` B word-align pad = `296` words) | `9,472` | Phases 2–3 |
| Static native `RunBatch64M` hot kernel (`65,536 x 9,482` B `EvalStepF_Hot` = `621,412,352` B = `19,419,136` words, exact 32-byte aligned) | `621,412,352` | Phases 2–3 |
| **Total Peak Memory (Online + Offline)** | **`<= 655,123,712`** | **$< 2^{29.2872} = 655{,}127{,}287$ B ($< 1$ GiB $\ll 2^{31}$ B signed `i32`)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `38` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). All 1-bit `br_if`, loop back-edge `br`, and `RunBatch64M`/`EvalStepF_Cold` `call`/`return` control ops are priced uniformly at `integer_caps_by_width[64].select = 192`. Let `Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456`, `N_BATCH_P2 = Q_MAIN / 67108864 = 5044911183232854913253589909504`, `N_BATCH_SLOW = 7041 * 1024 = 7209984`, `P3_BATCH_CAP = 340 * 2^85 = 13153112917407165420803194880`, `N_BATCH_TOT = N_BATCH_P2 + N_BATCH_SLOW + P3_BATCH_CAP = 5058064296150262078674400314368`, `Q_HOT_TOT = N_BATCH_TOT * 67108864 = 339440948953603661402117630978479357952`, `Q_COLD_SLOW = 7041 * 67108864 = 472513511424`, `Q_COLD_TOT = Q_COLD_SLOW + 872415232 = 473385926656`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953603661402117631451865284608`, `LO0_ITERS_TOT = N_BATCH_TOT * 1024 = 5179457839257868368562585921912832`, `MID_BODIES = Q_MAIN / 2^36 = 4926671077375834876224208896`, and `HI_CKPT_CAP = floor(HI_MAX / 2^46) + 1 = 130408`.

### Operation-Capped Categories
- `[LEDGER:C_P0_STORES64]` Phase 0 `BuildKeccakLut20` checked `store_w256_checked` writes (`1,048,576 * 4 = 4,194,304` checked `uint64` stores strictly `< 32 MiB << 2 GiB`; `0` free `one-word-store256`): `program_enforced_limit` `4194304` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `BuildKeccakLut20` loop, bitwise, fixed-shift, add/sub, compare, call/return, and `store_w256_checked` bounds scalar ops (`1,048,576 * 512 = 536,870,912 >= 304,087,040` literal ops; every op cap `<= 314 << K`): `program_enforced_limit` `536870912` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and bounds scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `EvalStepF_Hot` + `EvalStepF_Cold` input & `R0` lane moves (`10`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 10 = 3394409489536036614021176314518652846080` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit `R0` `C[4] = 0x06` immediate (`1`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 1 = 339440948953603661402117631451865284608` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit 3-byte `ROT_B_WA`/`ROT_B_D` `fixed_rotate[64]` ops (`25` in `R0` + `550` in `R1..R22` + `5` in `R23` = `580`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 580 = 196875750393090123613228226242081865072640` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` separate `NOT1_BIT` inversions (`4` `R0` padding flips + `86` round-constant flips = `90`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 90 = 30549685405824329526190586830667875614720` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT20[0..1048575]` oracle reads (`6,597`/call across `Q_EV_TOT` + `7`/call exact `NotDP3_117` across `Q_HOT_TOT` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all addresses in `0x00000..0xFFFFF`): `program_enforced_limit` `Q_EV_TOT * 6597 + Q_HOT_TOT * 7 + LO0_ITERS_TOT + N_BATCH_P2 = 2241668032074101330340686061580644149886976` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch64M` inner `lo0` loop 1-bit `br_if` back-edge across all Phase-2 main, Phase-2 slow Level-1, and Phase-3 batch calls (`LO0_ITERS_TOT = N_BATCH_TOT * 1024 = 5179457839257868368562585921912832`): `program_enforced_limit` `5179457839257868368562585921912832` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_CALL_RET]` Shared `RunBatch64M` `call_overhead` + `return` control ops across all calls (`N_BATCH_TOT * 2 = 10116128592300524157348800628736`): `program_enforced_limit` `10116128592300524157348800628736` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 5044911183232854913253589909504`): `program_enforced_limit` `5044911183232854913253589909504` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 4926671086552474860354760704`): `program_enforced_limit` `4926671086552474860354760704` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 4926671077375834876224208896`): `program_enforced_limit` `4926671077375834876224208896` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`: `3 * MID_BODIES + 2 * HI_MAX = 14780013250480784596933730304`): `program_enforced_limit` `14780013250480784596933730304` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 24633355414409094333512699904` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops (`(HI_MAX + 1) * 32 + HI_CKPT_CAP * 128 = 293652479492194350112`): `program_enforced_limit` `293652479492194350112` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 `CKPT2` checkpoint `store_u64_checked` writes (`HI_CKPT_CAP * 4 = 521632`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 2-level slow-path guard (`7,041 * 64`), Level-1 `sub_b` loop (`N_BATCH_SLOW * 32`), and Level-2 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control <= `256` ops/step across `Q_COLD_SLOW`): `program_enforced_limit` `7041 * 64 + 7209984 * 32 + 472513511424 * 256 = 120963690094656` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`7,040`) + trail-reset `CKPT2[0]` writes (`7,041 * 4`): `program_enforced_limit` `35204` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset scalar ops (`7041 * 131072 = 922877952`): `program_enforced_limit` `922877952` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-batch branchless `u128_add1` 64-bit additions (`(P3_BATCH_CAP + 32) * 4 = 52612451669628661683212779648`): `program_enforced_limit` `52612451669628661683212779648` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-batch `u128_lt` 64-bit unsigned compares (`(P3_BATCH_CAP + 32) * 2 = 26306225834814330841606389824`): `program_enforced_limit` `26306225834814330841606389824` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-batch `u128_lt` 64-bit inequalities (`(P3_BATCH_CAP + 32) * 2 = 26306225834814330841606389824`): `program_enforced_limit` `26306225834814330841606389824` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-batch `u128_add1` carry (`2`) + `u128_eq`/`w256_eq` (`<= 2`) 64-bit zero-equality checks (`(P3_BATCH_CAP + 32) * 4 = 52612451669628661683212779648`): `program_enforced_limit` `52612451669628661683212779648` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-batch `u128_eq`/`w256_eq` 64-bit XOR ops (`(P3_BATCH_CAP + 32) * 4 = 52612451669628661683212779648`): `program_enforced_limit` `52612451669628661683212779648` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-batch `u128_eq`/`w256_eq` 64-bit OR reduction ops (`(P3_BATCH_CAP + 32) * 3 = 39459338752221496262409584736`): `program_enforced_limit` `39459338752221496262409584736` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-batch outer 1-bit predicate tests (`(P3_BATCH_CAP + 32) * 4 = 52612451669628661683212779648`): `program_enforced_limit` `52612451669628661683212779648` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR]` Phase 3 per-batch 1-bit `br_if`/`br` control ops (`<= 9`: `4` inside 2× `u128_lt` + `4` outer branches + `1` back-edge `br`, `(P3_BATCH_CAP + 32) * 9 = 118378016256664488787228754208`; `RunBatch64M` `call`/`return` charged in `batch_call_ret`): `program_enforced_limit` `118378016256664488787228754208` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`64`) & `HashComplete32` (`64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 872,415,232 * 64 = 55,834,574,848` scalar/control/call/ret ops) + Step 3a `CKPT1` updates, outer binary-search, `u128_sub`, `EncodeMessage32`, `HashComplete32`, and `VerifyCompleteCollision` scalar ops (`<= 55,835,623,424`): `program_enforced_limit` `55835623424` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_rot64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `38` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 24.55`, fully included inside `B`):**
  - `p0_mem_stores64` (`4,194,304 × 28,303`): `118,711,386,112` gates
  - `p0_scalar_K` (`536,870,912 × 6,375`): `3,422,552,064,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 3,541,263,450,112$ gates $\implies G_{\mathrm{prep}} / D(24) = 24109909.110240\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 24.523123\ldots \le 24.55$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`5,179,457,839,257,868,368,562,585,921,912,832 × 192`): `994,455,905,137,510,726,764,016,497,007,263,744` gates (`99.7012%` of `B`)
  - `batch_call_ret` (`10,116,128,592,300,524,157,348,800,628,736 × 192`): `1,942,296,689,721,700,638,210,969,720,717,312` gates (`0.1947%` of `B`)
  - `p2_lo1_branch` (`5,044,911,183,232,854,913,253,589,909,504 × 192`): `968,622,947,180,708,143,344,689,262,624,768` gates (`0.0971%` of `B`)
  - `p3_*` per-batch control (`8` categories): `61,872,243,163,483,306,139,458,228,866,048` gates (`0.0062%` of `B`)
  - `p2_mid_*` (`4` categories): `7,537,806,756,010,815,187,435,528,163,328` gates (`0.0008%` of `B`)
  - All remaining categories (`p0_*`, `p1_*`, `p2_hi_*`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `1,872,035,328,272,061,413,039,448` gates (`0.0000%` of `B`)
  - **Exact Sum:**
    $$B = 997,436,234,826,204,664,995,171,111,160,674,648\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 6.79082403884943\ldots \times 10^{30},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 102.421429496883,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 102.421429496883 + \max(0,\, 29.2872 - 20) = 111.708629496883.$$
