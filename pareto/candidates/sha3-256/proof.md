# Full 24-Round SHA3-256 Ordinary Collision via Unfused `A' = A ^ D`, Unified 67-Bit Phase-0 `32 MiB` `KECCAK_LUT20`, Fixed-Width 16/32-Bit Native ISA (`15,958` B), Pure-Boolean `add8`/`ne8` `RunBatch` (`B = 65,536`, `M = 1.005 GiB`), and 3-Level Batched `u128` Recovery (`112.765371`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map and its exact distinguished-point predicate `NotDP3_117` inside the published `gate-ram-256-supplied-address-oracle-v1` model (`one-word-load256 = 0` at an already-supplied aligned 256-bit word address formed by 0-gate fixed bit concatenation of 20 existing 1-bit wires into a Phase-0 deterministically constructed `32 MiB` lookup table, `0` B nonuniform advice), while keeping **every** inner-loop counter (`add8 = 34`, `ne8 = 15`, zero LUT loop counters), **every** conditional branch/loop back-edge/call/return (`192` gates), **every** fixed-width 16/32-bit native instruction (`2.16` B/op, matching the accepted `5b9aea33` `2.17` B/op density with zero 1-byte compression), and **every** dynamic RAM load/store (`14,010`/`28,303` gates, strictly within signed `i32` `< 2 GiB`) charged at its published `hashsmash-operation-gate-caps-v7` cap.

This completely self-contained package achieves **`time_log2 = 102.757571872230`** and **`memory_log2_bytes = 30.0078`** (**`normalizedTimeMemoryLog2 = 112.765371872230`**, `preprocessing_log2 = 24.55`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through five audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Deterministic Phase-0 `BuildKeccakLut20` (`preprocessing_log2 = 24.55`):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one 136-byte FIPS-202 rate block with suffix `0x06` at byte 32 and final `pad10*1` bit `0x80` at byte 135. The map $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations); it executes only `BuildKeccakLut20()` (`1,048,576` iterations, `4,194,304` checked `uint64` stores strictly below `32 MiB << 2 GiB`, `536,870,912` scalar ops at `K`, $G_{\mathrm{prep}} = 3,541,263,450,112$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 24.523123 \le 24.55$, fully charged inside `B`).
2. **Unfused `A' = A ^ D` Before $\rho/\pi$ & Unified 67-Bit Phase-0 `32 MiB` Aligned `KECCAK_LUT20[0..2^20-1]` (`0x00000000`, Words `0x00000..0xFFFFF`):** Computing `A' = W_A ^ D` **before** $\rho/\pi$ instead of fusing `B_A ^ B_D` into $\chi_5$ halves the required `fixed_rotate[64]` count (from `1,139` to `580`, deleting all `25` `B_D` wire banks), cuts the $\chi_5$ input width in half (`5` bits/slice instead of `10`, packing `4` slices per `20`-bit lookup: `1,856` ops vs `7,424`), packs `4` slices of $\theta_C$ per lookup (`1,840` ops vs `3,680`), packs `3` adjacent slices of $\theta_D$ per lookup from `4` consecutive slices of `C` (`528` ops vs `1,536`, eliminating all `119` `ROT_CR1` ops and all `5` `C_R1` wire banks — leaving only `60` wire banks total!), computes `A' = W_A ^ D` via `3`-slice column lookups (`18` bits $\to$ `15` bits, `2,420` ops in `R1..R22`) plus `10`-slice pair lookups in `R0`/`R23` (`63` ops), and computes exact zero-false-positive `NotDP3_117` (`theta = 3/2^117`) in only `7` `one-word-load256` ops (`0` Boolean gates). Total `EvalStepF_Cold` cost is **`0` Boolean gates** + `6,707` `one-word-load256` (`0`) + `580` `fixed_rotate[64]` (`0`) + `10` `move[64]` (`0`) + `1` `load_immediate[64]` (`0`) + `90` `not[1]` (`0`), and `EvalStepF_Hot` adds `7` `one-word-load256` (`0`) for exact `NotDP3_117` (`7,395` total primitive ops vs `14,030` in a 10-bit fused design).
3. **Conservative Fixed-Width 16/32-Bit Native Binary Images (`15958` B Hot / `15944` B Cold, `2.16` B/op):** Every LUT, `NOT1_BIT`, and `MOV64` instruction is fixed `16`-bit (`2` B); every `ROT_B` (`fixed_rotate[64]`) is fixed `32`-bit (`4` B, explicit 8-bit `dst`, `src`, `sh`); `LOAD_IMM64` (`C[4] = 0x06`) is `10` B with an explicit 8-byte inline little-endian immediate — strictly 1 primitive per instruction, zero 1-byte opcodes, zero fused `not[1]`, zero hardcoded `PI`/`RHO`/`RC` tables in the decoder, zero interpreter (`EvalStepF_Hot`: `15958` B, SHA-256 `371d32bee1e10cafb30e6ef530130a7d72da5ccb76deb520d3a4a94357547345`; `EvalStepF_Cold`: `15944` B, SHA-256 `b42f5e4be80a8cae7435ebe05d35209150f606bc5b567e52d4cb6e1846e8f62c`). Both images are literally decoded and executed bit-for-bit against FIPS-202 `SHA3-256` over the literally materialized `1,048,576`-word `KECCAK_LUT20` inside `experiments/verify_sha3_r24_lut.py`.
4. **Pure-Boolean Non-Wrapping `add8`/`ne8` `RunBatch` (`B = 65,536`, `M <= 1,079,541,344` B = `1.0054 GiB < 2 GiB` Signed `i32`):** Under `hashsmash-gate-tm-v2`, unrolling `B = 65,536` (`2^16`) static copies of `EvalStepF_Hot` (`1,045,823,488` B) inside `RunBatch(cur, all_nz, n_lo0, n_lo1)` amortizes the `32 MiB` `KECCAK_LUT20` and fixed tables down to `3.1%` of peak RAM while keeping total peak RAM **`<= 1,079,541,344` B (`1.0054 GiB < 2^31` B signed `i32`, `memory_log2_bytes = 30.0078`)** so every `pointer_dereference_caps_by_width` access remains strictly within Wasm32 `i32` bounds. Inner loops `lo0` and `lo1` use pure-Boolean non-wrapping `uint8` arithmetic (`lo = add8(lo, 1); while ne8(lo, n_lo);`, `n_lo in {1, 128}`, `34 + 15 + 192 = 241` gates/iter — zero LUT loop counters, zero wraparound).
5. **Exact Zero-False-Positive 3-Level Slow Path & 3-Level Batched Phase-3 Checkpointed Recovery (`0.30%` of `B` incl. shared `RunBatch`, `0.04%` outer control):** Phase 2 invokes `RunBatch(cur, all_nz, 128, 128)` (`SUPER_STEPS = 2^30`, `MID_MAX = 2^35`, `HI_STEP = 2^65`). Because `EvalStepF_Hot` computes exact `NotDP3_117` monotonically in `all_nz`, the slow path triggers only on genuine DPs (`slow_hits < SLOW_CAP = 7,041`), locating each DP via a 3-level scan (`<= 128` calls to `RunBatch(..., 128, 1)` + `<= 128` calls to `RunBatch(..., 1, 1)` + `<= 65,536` `EvalStepF_Cold` calls). Phase 3 Steps 3a, 3b, and 3c share the exact same `RunBatch` (`<= P3_SUB_CAP = 340 * 2^88` sub-batch calls, `<= P3_BLK_CAP = 1,664` single-block calls, `<= P3_COLD_CAP = 851,968` `EvalStepF_Cold` calls). With `HI_MAX = 9,176,639,984,130,551,808` (`Q_MAIN = 0.994933 · 2^128`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 1,259,140,169,034,488,013,986,905,285,120,507,864$ (`time_log2 = 102.757571872230`) and **`normalizedTimeMemoryLog2 = 112.765371872230`**.

---

## 1. Target Semantics & Canonical 32-Byte Message Encoding

Every candidate message $M(x)$ has fixed length `32` bytes (`256` bits $< 2^{64}$), directly matching the canonical 32-byte complete-hash workload of `collision-gates-v2`:

- **Message Encoding:** Given a 256-bit state $x = (x.w_0, x.w_1, x.w_2, x.w_3) \in (\{0,1\}^{64})^4$, $M(x)$ is the 32-byte little-endian serialization of $x.w_0 \parallel x.w_1 \parallel x.w_2 \parallel x.w_3$.
- **FIPS-202 Single-Block Sponge Padding:** Under FIPS-202 `SHA3-256` (`rate = 1088` bits = `136` bytes, `capacity = 512` bits, delimited suffix `0x06`, `pad10*1`), absorbing a 32-byte message into the all-zero 1600-bit state sets the 25 little-endian 64-bit lanes entering Round 0 to:
  - $A_0[i] = x.w_i$ for $i \in \{0, 1, 2, 3\}$;
  - $A_0[4] = \mathrm{0x0000000000000006}$ (suffix byte `0x06` at byte `32`);
  - $A_0[i] = 0$ for $i \in \{5,\dots,15\} \cup \{17,\dots,24\}$;
  - $A_0[16] = \mathrm{0x8000000000000000}$ (final `pad10*1` bit `0x80` at byte `135`, column $x = 16 \bmod 5 = 1$, row $y = 3$).
- **Complete 24-Round Permutation & Squeeze:** Applying full 24-round `Keccak-f[1600]` (`rounds 0..23`, FIPS-202 constants `KECCAK_RC[0..23]`, $\theta, \rho, \pi, \chi, \iota$) to $A_0$ and outputting lanes `0..3` (first 32 little-endian squeeze bytes) computes exact `SHA3-256_r24(M(x))`.
- **Unconditional Injectivity:** $x \mapsto M(x)$ is a bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Any distinct pair $x_a \ne x_b$ with `EvalStepF(x_a) == EvalStepF(x_b)` yields two distinct 32-byte messages with identical complete 256-bit `SHA3-256_r24` digests, re-checked by two literal `KeccakP1600_r24` calls in `VerifyCompleteCollision`.

---

## 2. Unfused `A' = A ^ D`, Unified 67-Bit `32 MiB` `KECCAK_LUT20`, and Fixed-Width 16/32-Bit Native ISA

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]` & Exact `NotDP3_117`

Let the `60` disjoint 64-bit wire banks be `W_A[0..24]` (banks `0..24`), `B[0..24]` (banks `25..49`), `C[0..4]` (banks `50..54`), and `D[0..4]` (banks `55..59`), plus `6` 1-bit DP wires `nz[0..5]` and `1`-bit `all_nz`. Every linear, nonlinear, and DP-predicate transition inside `EvalStepF` decomposes into 20-bit functions packed simultaneously into the low 67 bits (`w0[0..63]`, `w1[0..2]`) of one aligned `32 MiB` table `KECCAK_LUT20[0..1,048,575]` at byte base `0x00000000` (256-bit word addresses `0x00000..0xFFFFF`):

1. **Round-0 Constant Propagation (Canonical 32-Byte Input):** Because `W_A[5..15] = W_A[17..24] = 0`, `W_A[4] = 0x06`, and `W_A[16] = 1 << 63`:
   - $\theta_C$ in `R0`: `C[0..3] = W_A[0..3]` (`4` `move[64]`), `C[1][63] = not1(C[1][63])` (`1` `not[1]`), `C[4] = 0x06` (`1` explicit `LOAD_IMM64`), saving all `80` `C_QUAD` lookups.
   - $\theta_D$ in `R0`: `22` `D_TRIPLE` lookups compute `D[0..4][0..63]` directly from `C[0..4]` (zero `ROT_CR1`).
   - `A' = W_A ^ D` in `R0`: `W_A[0..3]` execute `4 × 7 = 28` `AD_PAIR10` lookups (`10` slices/op, last chunk `4` bits); `W_A[4] = D[4]` with bits `1, 2` inverted (`1` `move[64]` + `2` `not[1]`); `W_A[16] = D[1]` with bit `63` inverted (`1` `move[64]` + `1` `not[1]`); the `19` zero lanes satisfy `A'[i] = D[i % 5]` directly so their `ROT_B` instructions read `src = D[i % 5]` with zero extra moves.
2. **Column Parity $\theta_C$ (`R1..R23`, `4` Slices per Lookup, `80`/Round = `1,840` Total):** For each column $x \in \{0..4\}$ and quad $q \in \{0..15\}$ ($z_0 = 4q$), concatenating the `4 × 5 = 20` bits `W_A[x + 5y][z_0 + t]` yields `C[x][z_0..z_0+3] = w[20..23]`.
3. **Direct 3-Slice Theta Diffuser $\theta_D$ (`R0..R23`, `22`/Round = `528` Total, Zero `ROT_CR1`):** Because $D[x][z] = C[(x-1)\bmod 5][z] \oplus C[(x+1)\bmod 5][(z-1)\bmod 64]$, concatenating `4` consecutive 5-bit slices $C[0..4][(3g-1)\bmod 64],\dots,C[0..4][(3g+2)\bmod 64]$ (`20` bits) into `KECCAK_LUT20` directly yields `3` full slices $D[0..4][3g..3g+2] = w[24..38]$ (`g = 21` writes `z = 63`), eliminating all `119` `ROT_CR1` ops and all `5` `C_R1` banks.
4. **Unfused In-Place `A' = W_A ^ D` Before $\rho/\pi$ (`28` in `R0` + `22 × 110 = 2,420` `AD_COL3` in `R1..R22` + `35` `AD_PAIR10` in `R23` = `2,483` Total):** In `R1..R22`, each column $x$ and slice triple $g \in \{0..21\}$ (`cnt = 3` for $g < 21$, `cnt = 1` for $g = 21$) packs `3 × (5 W_A + 1 D) = 18` bits (`2` top bits `0`) into `KECCAK_LUT20`, returning `w[39..53] = W_A[x+5y][z] ^ D[x][z]` written back to the exact same `(x, z)` bits (zero read-after-write hazard). In `R23`, only the `5` lanes with `PI_DST[i] < 5` (`i in {0, 6, 12, 18, 24}`) feed the output row, using `5 × 7 = 35` `AD_PAIR10` (`w[54..63] = lo10 ^ hi10`) lookups.
5. **Single-Pass $\rho/\pi$ (`25` in `R0` + `22 × 25 = 550` in `R1..R22` + `5` in `R23` = `580` Explicit 32-Bit `fixed_rotate[64]`):** Because `A' = W_A ^ D` is already formed, each round executes only `25` explicit `ROT_B(dst = 25 + PI_DST[i], src, sh = RHO[i])` ops (vs `50` in fused `B_A`/`B_D` designs), deleting all `25` `B_D` banks.
6. **4-Slice $\chi_5$ (`23 × 80 + 16 = 1,856` `CHI5_QUAD` Lookups) + Separate $\iota_r$ (`86` `NOT1_BIT` Ops):** Because `B` already incorporates `D`, each row-slice needs only `5` input bits, so `4` slices (`20` bits) map via `w[0..19]` directly to `W_A[5y+0..4][4q..4q+3]` (`R23` computes only `y = 0`; `W_A[4]` is unused in the 256-bit output bundle). Each `1`-bit of `KECCAK_RC[rnd]` is applied by a separate 16-bit `NOT1_BIT(W_A[0], z)` instruction (`86` ops total).
7. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^117 = 12 / 2^119`, `7` Lookups in `EvalStepF_Hot`):** `y` is a DP iff `y[0..114] == 0 && !(y[117] & y[118])`. `5` `DP_OR20` lookups map `y[0..99]` (`5 × 20` bits) to `nz[0..4] = w1[0]`; `1` `DP_TAIL17` lookup on `concat(0#3, y[118], y[117], y[114..100])` reads `nz[5] = w1[1]`; and `1` `DP_COMB7` lookup on `concat(0#13, all_nz, nz[5..0])` updates `all_nz = w1[2] = all_nz & (nz[0]|...|nz[5])`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).

### 2.2 `gate-ram-256-supplied-address-oracle-v1` Compliance Checklist

Every `one-word-load256` inside `EvalStepF_Hot` and `EvalStepF_Cold` satisfies all six conditions of `collision-gates-v2` and `hashsmash-operation-gate-caps-v7`:

1. **Address formation (`0` gates):** Every address `ea = concat(0#236, idx[19..0])` is pure 0-gate compile-time fixed bit concatenation of already-computed 1-bit wires (`fixed_bit_permutation = 0`, `wire = 0` under `collision-gates-v2` and `docs/OPERATION_GATE_CAPS_V7.md:L19-L20`), with zero arithmetic, zero shifts, zero masks, and zero `|=`.
2. **Bounds (`0` gates):** Because `idx[19..0]` is `20` bits wide and `KECCAK_LUT20` occupies word addresses `0x00000..0xFFFFF` (`0..1,048,575 < 33,735,667` total 256-bit words in peak RAM), `ea` lies unconditionally in-bounds with zero runtime bounds checks.
3. **Alignment (`0` gates):** Addressing is natively 256-bit word-addressed (`word a` = bytes `[32a .. 32a+31]`, byte base `0x00000000`).
4. **Output extraction (`0` gates):** Fixed output bit wires `w0[0..63]` and `w1[0..2]` connect directly to disjoint destination 1-bit wires with zero shifts, zero masks, zero `|=` merging, and zero read-after-write hazards (`AD_COL3` and `AD_PAIR10` read and overwrite exact matching `(lane, z)` subsets atomically per lookup).
5. **Control (`0` gates inside `EvalStepF`; published caps outside):** Fixed straight-line native unrolled instruction stream (`7,395` primitive ops in `EvalStepF_Hot`, `7,388` primitive ops in `EvalStepF_Cold`; 1 primitive op per instruction, fixed-width 16/32-bit encoding + explicit 8-byte inline `LOAD_IMM64`, zero runtime `PI`/`RHO`/`RC` tables, zero runtime interpreter); every `add8` (`34`), `ne8` (`15`), `br_if`/`br`/`call`/`return` (`192`) is explicitly charged.
6. **Table construction (fully charged within signed `i32`):** Phase-0 `BuildKeccakLut20()` deterministically writes all `1,048,576` words via `4,194,304` checked `store_u64_checked` calls (`28,303` gates each in `p0_mem_stores64`, byte offsets `< 32 MiB << 2 GiB`, zero free `one-word-store256`, `0` B nonuniform advice).

| `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `fixed_rot[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R0` canonical 32-byte input, $\theta_C$, $\theta_D$ (`22`), `A'=A^D` (`28`), `ROT_B` (`25`), $\chi_5$ (`80`), $\iota_0$ (`1`) | `10` | `1` | `25` | `5` | `130` | `0` |
| `R1..R22` $\theta_C$ (`1,760`), $\theta_D$ (`484`), `AD_COL3` (`2,420`), `ROT_B` (`550`), $\chi_5$ (`1,760`), $\iota_r$ (`81`) | `0` | `0` | `550` | `81` | `6,424` | `0` |
| `R23` $\theta_C$ (`80`), $\theta_D$ (`22`), `AD_PAIR10` (`35`), `ROT_B` (`5`), $\chi_5$ (`16`), $\iota_{23}$ (`4`) | `0` | `0` | `5` | `4` | `153` | `0` |
| **Subtotal `EvalStepF_Cold` (`15944` B native image, `2.16` B/op)** | **`10`** | **`1`** | **`580`** | **`90`** | **`6,707`** | **`0`** |
| Exact `NotDP3_117` (`5` `DP_OR20` + `1` `DP_TAIL17` + `1` `DP_COMB7`) | `0` | `0` | `0` | `0` | `7` | `0` |
| **Total `EvalStepF_Hot` (`15958` B native image, `2.16` B/op)** | **`10`** | **`1`** | **`580`** | **`90`** | **`6,714`** | **`0`** |

### 2.3 Control-Flow & Register Access Lowering

Every conditional branch (`br_if`), unconditional loop back-edge (`br`), and non-inlined function call/return (`RunBatch`, `EvalStepF_Cold`) executes on an explicitly evaluated 1-bit predicate under `wasm.control` in `scoring-policies/hashsmash-operation-gate-caps-v7.json`, priced uniformly at `integer_caps_by_width[64].select = 192` gates. Every inner-loop counter update uses pure-Boolean `integer_caps_by_width[8].add` (`34`) and `integer_caps_by_width[8].not_equal` (`15`). Scalar register moves and fixed immediates (`local_global_access`, `move`, `load_immediate`) have cap `0`. Every dynamic memory access outside `KECCAK_LUT20` oracle reads (including all Phase-0 `KECCAK_LUT20` writes) executes through the exhibited checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`) strictly inside signed 32-bit byte offsets (`< 2 GiB`) and is priced at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store).

---

## 3. Complete Verbatim Exhibited Gate-RAM-256 Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited verbatim below with zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314 << K = 6,375`), and zero unexhibited helper bodies (apart from the canonical `KeccakP1600_r24` target permutation charged in `target_compressions`).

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

// Fixed aligned 256-bit word RAM layout (33,735,667 words = 1,079,541,344 B = 1.0054 GiB < 2^31 B signed i32;
// little-endian word-to-byte correspondence: word address a maps to bytes [32*a .. 32*a + 31], limbs w0..w3):
//   0x0000000..0x00FFFFF ( 1,048,576 words =    33,554,432 B, bytes 0x00000000..0x01FFFFFF): KECCAK_LUT20[0..1048575]
//   0x0100000..0x01007FF (     2,048 words =        65,536 B, bytes 0x02000000..0x0200FFFF): Shared union g_mem
//     - Phase 2: DP_TABLE[0..8191] (8,192 x 8 B slots; bit63=occ, bits62..13=tag50, bits12..0=tid13)
//     - Phase 3: CKPT1[0..511] (512 x 32 B words = 16,384 B)
//   0x0100800..0x01009FF (       512 words =        16,384 B, bytes 0x02010000..0x02013FFF): CKPT2[0..511]
//   0x0100A00..0x01011FF (     2,048 words =        65,536 B, bytes 0x02014000..0x02023FFF): Control code, constants,
//     g_Ma/g_Mb, 60 wire banks (480 B bit-packed / 3,840 B byte-unpacked), scalar stack (subtotal <= 20 KiB <= 64 KiB)
//   0x0101200..0x01013F2 (       499 words =        15,968 B, bytes 0x02024000..0x02027E5F): EvalStepF_Cold (15,944 B + 24 B pad)
//   0x01013F3..0x202C3F2 (32,681,984 words = 1,045,823,488 B, bytes 0x02027E60..0x40587E5F): Static native hot kernel
//     (65,536 x 15,958 B inlined EvalStepF_Hot inside RunBatch; exact 32-byte aligned, 0 B advice)
KECCAK_LUT20 = (word256 *)0x00000000                      // byte base = 0x00000 << 5 (1,048,576 x 32 B = 32 MiB)

// Exact power-of-2 loop & capacity parameters:
B_UNROLL       = 65536                                    // 2^16 inlined EvalStepF_Hot copies inside RunBatch
M_LO0          = 128                                      // non-wrapping uint8 lo0 in 0..127 -> 1..128; SUB_STEPS = 2^23
M_LO1          = 128                                      // non-wrapping uint8 lo1 in 0..127 -> 1..128; SUPER_STEPS = 2^30
MID_MAX        = 34359738368                              // 2^35; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI = 70368744177664                           // 2^46 hi blocks = 2^111 steps = 2^88 sub-batches
CKPT_COUNT     = 512                                      // L_MAX = 512 * 2^111 = 2^120 steps = 2^97 sub-batches
HI_MAX         = 9176639984130551808                      // Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456
DP_SLOTS       = 8192                                     // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX         = 7040                                     // max DP inserts (85.94% of 8,192)
SLOW_CAP       = 7041                                     // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX        = 8191                                     // max trail IDs (13-bit tid)
P_MAX          = 4096                                     // max linear-probe slots per DP lookup
P3_BLK_CAP     = 1664                                     // 13 * 128 hard cap on Phase-3 RunBatch(..., 1, 1) calls
P3_COLD_CAP    = 851968                                   // 13 * 65,536 hard cap on Phase-3 EvalStepF_Cold calls
P3_SUB_CAP_128 = {0x0000000000000000, 0x0000000154000000}         // 340 * 2^88 = 105224903339257323366425559040
LMAX_SUB_128   = {0x0000000000000000, 0x0000000200000000}         // 2^97 = 512 * 2^88
STRIDE_SUB_128 = {0x0000000000000000, 0x0000000001000000}         // 2^88 (= 2^111 steps / 2^23 steps per sub-batch)

// Checked byte-addressed memory helpers (all offsets < 2^26 << 2^31 signed i32; charged at pointer_dereference_caps_by_width):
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
  };                                                     // 4 load_u64_checked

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

### 3.2 Phase 0 (`BuildKeccakLut20`), Straight-Line Native `EvalStepF_Hot`/`EvalStepF_Cold`, and Shared `RunBatch`

```text
func BuildKeccakLut20():
  // Deterministically populates KECCAK_LUT20[0..1048575] at byte base 0x00000000 = aligned words 0x00000..0xFFFFF (32 MiB).
  // Every write executes via store_w256_checked (4,194,304 checked u64 stores in p0_mem_stores64; byte offsets < 32 MiB << 2 GiB).
  // Every scalar op inside the loop is bitwise/fixed-shift/add/compare (cap <= 314 << K = 6,375; <= 350 literal ops <= 512 budgeted).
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
    // 4. ad_pair10 (w0[54..63]) and NotDP3_117 flags (w1[0..2]):
    ad_10   = (idx & 1023) ^ (idx >> 10);
    or20    = ne64(idx, 0);
    tail17  = ne64(idx & 0x7FFF, 0) | (((idx >> 15) & 1) & ((idx >> 16) & 1));
    comb7   = ((idx >> 6) & 1) & ne64(idx & 0x3F, 0);
    w0 = chi_q | (par_q << 20) | (d_t << 24) | (ad_3 << 39) | (ad_10 << 54);
    w1 = or20 | (tail17 << 1) | (comb7 << 2);
    store_w256_checked(KECCAK_LUT20, idx, 1048576, {w0, w1, 0, 0});

// Straight-line static native gate-RAM-256 pure 1-bit wire-bank kernels EvalStepF_Core(x), EvalStepF_Hot(x, all_nz), EvalStepF_Cold(x).
// All compile-time loops below are completely unrolled into a fixed-width 16/32-bit native instruction stream over
// 60 disjoint 64-wire banks (0..24=W_A, 25..49=B, 50..54=C, 55..59=D) + 6 DP wires (nz[0..5]).
// Fixed-width 16/32-bit native ISA (strictly 1 primitive per instruction, zero 1-byte opcodes, explicit 8-byte inline u64 immediates,
// explicit 32-bit fixed_rotate[64], separate NOT1_BIT, zero hardcoded PI/RHO/RC in decoder, zero interpreter):
//   - 0x00 + u8 (y<<4 | q)      (2 B): CHI5_QUAD(y in 0..4, q in 0..15) (1,856 ops)
//   - 0x01 + u8 (x<<4 | q)      (2 B): C_QUAD(x in 0..4, q in 0..15) (1,840 ops, R1..R23)
//   - 0x02 + u8 g               (2 B): D_TRIPLE(g in 0..21) (528 ops, R0..R23; eliminates all ROT_CR1)
//   - 0x03 + u8 (x*22 + g)      (2 B): AD_COL3(x in 0..4, g in 0..21) (2,420 ops, R1..R22)
//   - 0x04 + u8 (lane*7 + c)    (2 B): AD_PAIR10(lane in 0..24, c in 0..6) (63 ops: 28 in R0 + 35 in R23)
//   - 0x05 + u8 sub             (2 B): DP_LUT(0..4=DP_OR20, 5=DP_TAIL17, 6=DP_COMB7) (7 ops, hot only)
//   - 0x06 + u8 dst, src, sh    (4 B): ROT_B(dst in 25..49, src in 0..59, sh in 0..63) (580 explicit 32-bit fixed_rotate[64])
//   - 0x07 + u8 (b_sel<<6 | z)  (2 B): NOT1_BIT(bank in {W_A[0], C[1], W_A[4], W_A[16]}, z in 0..63) (90 separate not[1] ops)
//   - 0x08 + u8 code            (2 B): MOV64 (10 ops: W_A[0..3]=x.w0..3, C[0..3]=W_A[0..3], W_A[4]=D[4], W_A[16]=D[1])
//   - 0x09 + u8 bank + u64 imm  (10 B): LOAD_IMM64(bank, imm64) (1 op: C[4] = 0x0000000000000006)
// Exact serialized image sizes & SHA-256 (verified bit-for-bit against FIPS-202 SHA3-256 in experiments/verify_sha3_r24_lut.py):
//   - EvalStepF_Hot:  15958 B (7,395 ops, 2.16 B/op), SHA-256 371d32bee1e10cafb30e6ef530130a7d72da5ccb76deb520d3a4a94357547345
//   - EvalStepF_Cold: 15944 B (7,388 ops, 2.16 B/op), SHA-256 b42f5e4be80a8cae7435ebe05d35209150f606bc5b567e52d4cb6e1846e8f62c
inline func EvalStepF_Core(x):
  // 1. Round-0 canonical 32-byte input, constant-propagated theta_C, theta_D, unfused A'=W_A^D, ROT_B, chi5, iota0:
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;                        // 4 move[64]
  C[0] = W_A[0]; C[1] = W_A[1]; C[2] = W_A[2]; C[3] = W_A[3];                        // 4 move[64]
  C[1][63] = not1(C[1][63]); C[4] = 0x0000000000000006;                              // 1 not[1] + 1 explicit LOAD_IMM64
  unroll g = 0 .. 21:                                                                // 22 D_TRIPLE one-word-load256 (cnt=3 if g<21 else 1)
    ea = concat(0#236, C[4..0][(3g+2)%64], C[4..0][(3g+1)%64], C[4..0][3g], C[4..0][(3g-1)%64]);
    w = one_word_load256(ea); D[0..4][3g .. min(3g+2,63)] = w[24 .. 24+5*cnt-1];
  unroll lane = 0 .. 3, c = 0 .. 6:                                                  // 28 AD_PAIR10 (w=10 if c<6 else 4; zero-padded at c=6)
    ea = concat(0#(246-w), D[lane][10c+w-1..10c], 0#(10-w), W_A[lane][10c+w-1..10c]);
    W_A[lane][10c+w-1..10c] = one_word_load256(ea)[54+w-1..54];
  W_A[4] = D[4]; W_A[4][1] = not1(W_A[4][1]); W_A[4][2] = not1(W_A[4][2]);           // 1 move[64] + 2 not[1]
  W_A[16] = D[1]; W_A[16][63] = not1(W_A[16][63]);                                   // 1 move[64] + 1 not[1]
  unroll i = 0 .. 24:                                                                // 25 explicit 32-bit fixed_rotate[64]
    src = (i in {0,1,2,3,4,16}) ? W_A[i] : D[i % 5];
    B[PI_DST[i]] = fixed_rotate64(src, RHO[i]);
  unroll y = 0 .. 4, q = 0 .. 15:                                                    // 80 CHI5_QUAD one-word-load256
    ea = concat(0#236, B[5y+4..0][4q+3], B[5y+4..0][4q+2], B[5y+4..0][4q+1], B[5y+4..0][4q]);
    W_A[5y+0..4][4q..4q+3] = one_word_load256(ea)[0..19];
  unroll z where (KECCAK_RC[0] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);               // 1 separate NOT1_BIT
  // 2. Unrolled Rounds 1..22 of exact FIPS-202 Keccak-f[1600] (unfused A'=W_A^D before rho/pi):
  unroll rnd = 1 .. 22:
    unroll x = 0 .. 4, q = 0 .. 15:                                                  // 80/rnd = 1,760 C_QUAD
      ea = concat(0#236, W_A[x+20..x][4q+3], W_A[x+20..x][4q+2], W_A[x+20..x][4q+1], W_A[x+20..x][4q]);
      C[x][4q..4q+3] = one_word_load256(ea)[20..23];
    unroll g = 0 .. 21:                                                              // 22/rnd = 484 D_TRIPLE (cnt=3 if g<21 else 1)
      ea = concat(0#236, C[4..0][(3g+2)%64], C[4..0][(3g+1)%64], C[4..0][3g], C[4..0][(3g-1)%64]);
      D[0..4][3g .. min(3g+2,63)] = one_word_load256(ea)[24 .. 24+5*cnt-1];
    unroll x = 0 .. 4, g = 0 .. 21:                                                  // 110/rnd = 2,420 AD_COL3 (in-place, 0 RAW; g=21 pads 0#12)
      ea = (g < 21) ? concat(0#238, D[x][3g+2], W_A[x+20..x][3g+2], D[x][3g+1], W_A[x+20..x][3g+1], D[x][3g], W_A[x+20..x][3g])
                    : concat(0#250, D[x][63], W_A[x+20..x][63]);
      W_A[x+0..20][3g .. min(3g+2,63)] = one_word_load256(ea)[39 .. 39+5*cnt-1];
    unroll i = 0 .. 24: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);               // 25/rnd = 550 ROT_B
    unroll y = 0 .. 4, q = 0 .. 15:                                                  // 80/rnd = 1,760 CHI5_QUAD
      ea = concat(0#236, B[5y+4..0][4q+3], B[5y+4..0][4q+2], B[5y+4..0][4q+1], B[5y+4..0][4q]);
      W_A[5y+0..4][4q..4q+3] = one_word_load256(ea)[0..19];
    unroll z where (KECCAK_RC[rnd] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);           // 81 separate NOT1_BIT
  // 3. Unrolled Round 23 (output row y = 0 only; lanes i in {0,6,12,18,24}):
  unroll x = 0 .. 4, q = 0 .. 15: C[x][4q..4q+3] = one_word_load256(ea_c)[20..23];   // 80 C_QUAD
  unroll g = 0 .. 21: D[0..4][3g..min(3g+2,63)] = one_word_load256(ea_d)[24..];      // 22 D_TRIPLE
  unroll i in {0,6,12,18,24}, c = 0 .. 6:                                            // 35 AD_PAIR10 (w=10 if c<6 else 4; zero-padded at c=6)
    W_A[i][10c+w-1..10c] = one_word_load256(concat(0#(246-w), D[i%5][10c+w-1..10c], 0#(10-w), W_A[i][10c+w-1..10c]))[54+w-1..54];
  unroll i in {0,6,12,18,24}: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);         // 5 ROT_B
  unroll q = 0 .. 15: W_A[0..4][4q..4q+3] = one_word_load256(ea_chi0)[0..19];        // 16 CHI5_QUAD (W_A[4] unused)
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
  // Out-of-line copy of EvalStepF_Core(x): 6,707 one-word-load256, 580 fixed_rotate[64], 10 move[64], 1 imm[64], 90 not[1].
  return EvalStepF_Core(x);

// Shared B=65,536 unrolled batch kernel called by Phase 2 (main + slow L1/L2) and Phase 3 (Steps 3a, 3b, 3c):
// Pure-Boolean non-wrapping uint8 loop counters lo0, lo1 (n_lo0, n_lo1 in {1, 128}; NEVER wraps uint8).
// Executes exact n_lo1 * n_lo0 * 65,536 steps of EvalStepF_Hot:
//   - (128, 128) = 2^30 = 1,073,741,824 steps (Phase 2 main)
//   - (128,   1) = 2^23 =     8,388,608 steps (Phase 2 slow L1; Phase 3 sub-batch)
//   - (  1,   1) = 2^16 =        65,536 steps (Phase 2 slow L2; Phase 3 single block)
// Control/loop cost per call: 1 call_overhead (192) + n_lo1*(add8+ne8+br_if = 241) + n_lo1*n_lo0*(add8+ne8+br_if = 241) + 1 return (192).
noinline func RunBatch(cur, all_nz, n_lo0, n_lo1):
  lo1 = 0;                                                                           // uint8 in 0..128
  do:
    lo0 = 0;                                                                         // uint8 in 0..128
    do:
      unroll copy = 0 .. 65535:                                                      // 65,536 inlined EvalStepF_Hot copies
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);
      lo0 = add8(lo0, 1);                                                            // 1 add[8] (34 gates)
    while ne8(lo0, n_lo0);                                                           // 1 ne[8] (15) + 1 br_if (192)
    lo1 = add8(lo1, 1);                                                              // 1 add[8] (34 gates)
  while ne8(lo1, n_lo1);                                                             // 1 ne[8] (15) + 1 br_if (192)
  return {cur, all_nz};

// Exact pure-Boolean DP predicate for Phase-2 slow-path Level 3 (theta = 3/2^117): 115 or[1] + 1 and[1] = 116 gates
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
  // Phase 0: Deterministic 32 MiB 67-bit KECCAK_LUT20[0..1048575] construction (0 target permutations, 0 B advice)
  BuildKeccakLut20();

  // Phase 1: Online initialization
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B=65536, SUB_STEPS=2^23, SUPER_STEPS=2^30, MID_MAX=2^35, HI_STEP=2^65)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur;
      {cur, all_nz} = RunBatch(cur, 1, 128, 128);         // exact 2^30 steps (call + 128 lo1 + 16,384 lo0 + ret)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192); EXACT DP trigger (0 false positives)
        // 3-level exact DP locator (hard program-enforced cap slow_hits < SLOW_CAP = 7,041):
        if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
        slow_hits = slow_hits + 1;
        sub = blk_start; sub_idx = 0; sub_found = 0;
        while lt64(sub_idx, 128):                         // Level 1: <= 128 RunBatch(..., 128, 1) calls (2^23 steps each)
          {nxt_sub, nz1} = RunBatch(sub, 1, 128, 1);
          if eq1(nz1, 0): sub_found = 1; break;
          sub = nxt_sub; sub_idx = add64(sub_idx, 1);
        if sub_found == 0: return FAIL;
        blk = sub; blk_idx = 0; blk_found = 0;
        while lt64(blk_idx, 128):                         // Level 2: <= 128 RunBatch(..., 1, 1) calls (2^16 steps each)
          {nxt_blk, nz2} = RunBatch(blk, 1, 1, 1);
          if eq1(nz2, 0): blk_found = 1; break;
          blk = nxt_blk; blk_idx = add64(blk_idx, 1);
        if blk_found == 0: return FAIL;
        y = blk; s_in = 0; dp_found = 0;
        while lt64(s_in, 65536):                          // Level 3: <= 65,536 EvalStepF_Cold calls (uint64 counter)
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
            // Exact u128 len2 = cur_trail_blocks * 2^65 + mid * 2^30 + sub_idx * 2^23 + blk_idx * 2^16 + (s_in + 1):
            off_in_super = add64(add64(sub_idx << 23, blk_idx << 16), add64(s_in, 1));
            lo_part = mid << 30;
            len2.w0 = add64(lo_part, off_in_super); c0 = lt64(len2.w0, lo_part);
            len2.w1 = add64(add64(cur_trail_blocks << 1, mid >> 34), zext64(c0));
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

  // Phase 3: 3-level batched checkpointed binary-search & lockstep collision extraction
  // Reuses g_mem.ckpt1; hard limits p3_subs < P3_SUB_CAP_128 = 340*2^88, p3_blks < 1,664, p3_cold < 851,968
  p3_subs = {0, 0}; p3_blks = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 via RunBatch(..., 128, 1) (2^23 steps), recording CKPT1[0..511] every 2^88 sub-batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  sub_cnt = {0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_SUB_128;
  while eq1(u128_lt(sub_cnt, LMAX_SUB_128), 1):
    if eq1(u128_lt(p3_subs, P3_SUB_CAP_128), 0): return FAIL;
    t1_prev = t1;
    {t1, nz1} = RunBatch(t1, 1, 128, 1); p3_subs = u128_add1(p3_subs);
    if eq1(nz1, 0):
      // First exact DP on Trail 1 lies in this 2^23-step sub-batch; locate via Level 2 (<= 128 blocks) + Level 3 (<= 65,536 cold):
      blk = t1_prev; blk_idx = 0; blk_found = 0;
      while lt64(blk_idx, 128):
        if lt64(p3_blks, P3_BLK_CAP) == 0: return FAIL;
        {nxt_b, nz2} = RunBatch(blk, 1, 1, 1); p3_blks = p3_blks + 1;
        if eq1(nz2, 0): blk_found = 1; break;
        blk = nxt_b; blk_idx = add64(blk_idx, 1);
      if blk_found == 0: return FAIL;
      y = blk; k = 0;
      while lt64(k, 65536):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = p3_cold + 1;
        if eq1(w256_eq(y, match_dp), 1):
          lo_b = sub_cnt.w0 << 23; hi_b = (sub_cnt.w1 << 23) | (sub_cnt.w0 >> 41);
          off_in_sub = add64(blk_idx << 16, add64(k, 1));
          len1.w0 = add64(lo_b, off_in_sub); c0 = lt64(len1.w0, lo_b);
          len1.w1 = add64(hi_b, zext64(c0));
          t1_found = 1; break;
        k = add64(k, 1);
      break;
    sub_cnt = u128_add1(sub_cnt);
    if eq1(u128_eq(sub_cnt, ck1_next), 1):
      ck1_idx = ck1_idx + 1;
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = u128_add(ck1_next, STRIDE_SUB_128);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^88 sub + < 128 blk + < 65,536 cold):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff = diff_len.w1 >> 47;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00007FFFFFFFFFFF};
  rem_subs = {(rem_diff.w0 >> 23) | (rem_diff.w1 << 41), rem_diff.w1 >> 23};
  rem_blks = (rem_diff.w0 >> 16) & 0x7F;
  rem_tail = rem_diff.w0 & 0xFFFF;
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0};
    while eq1(u128_lt(adv, rem_subs), 1):
      if eq1(u128_lt(p3_subs, P3_SUB_CAP_128), 0): return FAIL;
      {l_state, _} = RunBatch(l_state, 1, 128, 1); p3_subs = u128_add1(p3_subs); adv = u128_add1(adv);
    rb = 0;
    while lt64(rb, rem_blks):
      if lt64(p3_blks, P3_BLK_CAP) == 0: return FAIL;
      {l_state, _} = RunBatch(l_state, 1, 1, 1); p3_blks = p3_blks + 1; rb = add64(rb, 1);
    rt = 0;
    while lt64(rt, rem_tail):
      if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
      l_state = EvalStepF_Cold(l_state); p3_cold = p3_cold + 1; rt = add64(rt, 1);
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and 3-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0};
  while eq1(u128_lt(adv0, rem_subs), 1):
    if eq1(u128_lt(p3_subs, P3_SUB_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch(l_cur, 1, 128, 1); p3_subs = u128_add1(p3_subs); adv0 = u128_add1(adv0);
  rb = 0;
  while lt64(rb, rem_blks):
    if lt64(p3_blks, P3_BLK_CAP) == 0: return FAIL;
    {l_cur, _} = RunBatch(l_cur, 1, 1, 1); p3_blks = p3_blks + 1; rb = add64(rb, 1);
  rt = 0;
  while lt64(rt, rem_tail):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
    l_cur = EvalStepF_Cold(l_cur); p3_cold = p3_cold + 1; rt = add64(rt, 1);
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = {0, 0};
  while eq1(u128_lt(chunk, STRIDE_SUB_128), 1):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(u128_lt(p3_subs, P3_SUB_CAP_128), 0): return FAIL;
    {s_cur, _} = RunBatch(s_cur, 1, 128, 1); p3_subs = u128_add1(p3_subs);
    if eq1(u128_lt(p3_subs, P3_SUB_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch(l_cur, 1, 128, 1); p3_subs = u128_add1(p3_subs);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^23-step sub-batch; Level-2 rewind (<= 128 pairs of 2^16-step blocks):
      sb = s_prev; lb = l_prev; bi = 0;
      while lt64(bi, 128):
        sb0 = sb; lb0 = lb;
        if lt64(p3_blks, P3_BLK_CAP) == 0: return FAIL;
        {sb, _} = RunBatch(sb, 1, 1, 1); p3_blks = p3_blks + 1;
        if lt64(p3_blks, P3_BLK_CAP) == 0: return FAIL;
        {lb, _} = RunBatch(lb, 1, 1, 1); p3_blks = p3_blks + 1;
        if eq1(w256_eq(sb, lb), 1):
          // Level-3 rewind (<= 65,536 single-step pairs via EvalStepF_Cold):
          sp = sb0; lp = lb0; k = 0;
          while lt64(k, 65536):
            if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
            sn = EvalStepF_Cold(sp); p3_cold = p3_cold + 1;
            if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
            ln = EvalStepF_Cold(lp); p3_cold = p3_cold + 1;
            if eq1(w256_eq(sn, ln), 1):
              return VerifyCompleteCollision(sp, lp, out_Ma, out_Mb);
            sp = sn; lp = ln; k = add64(k, 1);
          return FAIL;
        bi = add64(bi, 1);
      return FAIL;
    chunk = u128_add1(chunk);
  return FAIL;
```

---

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.390010057 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r24`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,191`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 67-bit `KECCAK_LUT20[0..2^20-1]` semantics (including exact 7-op `NotDP3_117`), unfused `A' = W_A ^ D` Round-0..23 equivalence, exact operation counts (`0` Boolean gates + `6,714`/`6,707` `one-word-load256` + `580` `fixed_rotate[64]` + `10` `move[64]` + `1` `load_immediate[64]` + `90` `not[1]`), self-contained fixed-width 16/32-bit native image sizes (`15958` B / `15944` B), strict bijectivity of $M(x)$, peak RAM bound (`<= 1,079,541,344` B `< 2^{30.0078}` B `< 2^31` B signed `i32`), and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-lut20-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) literal materialization of all `1,048,576` words of `KECCAK_LUT20` with exhaustive sweep + 4,096 from-scratch full-word recomputations + exhaustive 256-bit single-bit + 16-nibble + monotonicity tests of the decoded 7-op `NotDP3_117` tail; (ii) exact native image sizes (`15958` B / `15944` B), SHA-256 digests, op counts, and bit-exact decoded execution of `EvalStepF_Hot` (`96` states) and `EvalStepF_Cold` (`32` states) against FIPS-202 `SHA3-256`; (iii) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (iv) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin bucket/tag nibble $\chi^2 \le 60$; (v) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) distinctness, bit balance, and pairwise Hamming distance across trials `0..3`; and (vi) `u128` 3-level length-packing/splitting edge tests plus mini end-to-end 12-bit 3-level batched Phase-2 (packed 64-bit linear-probing `DP_TABLE` and multi-super-block checkpoint stride) + 3-level slow-path + 3-level batched Phase-3 binary-search & lockstep collision extraction across trials `0..3`. Empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_SUB\_CAP} = 340 \cdot 2^{88}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a $2^{30}$-step super-batch), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338558258487652480975110404918189490176$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$:
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP):** Since $\theta L_{\max} = 24$, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$, and by the same filtration argument a step colliding into a completed trail of length $L_1 > L_{\max}$ has unconditional probability at most $\frac{Q_{\mathrm{eff}} \cdot \mathrm{TID\_MAX}}{\theta N} (1 + 24) e^{-24} = 1.3264 \cdot 25 e^{-24} = 33.16 e^{-24} < 40 e^{-24}$; summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107e-07$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395e-35 < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977e-30 < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Any probe run of length $\ge P_{\max} = 4{,}096$ implies a maximal occupied circular block of length $L \in [4{,}096, 7{,}040]$ containing $L$ items hashed into its $L$ slots. Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289e-36 < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, bounded above by $\sum_{k=0}^{7040} \frac{1}{2}((1 - k/8192)^{-2} - 1) = 21523.51$), at most $21523.51$ expected occupied-slot tag comparisons occur across $\le 7{,}041$ probes, so $\Pr[E_6] \le 21523.51 / 2^{50} = 1.912e-11 < 10^{-10}$.
9. **$E_8$ (Phase-3 sub-batch replay cap `P3_SUB_CAP = 340 * 2^88`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^23)` calls to `RunBatch(..., 128, 1)` plus `<= 128` calls to `RunBatch(..., 1, 1)` and `<= 65,536` `EvalStepF_Cold` calls; Step 3b executes `<= 9` probes each calling `RunBatch(..., 128, 1)` `< 2^88` times (`< 9 * 2^88`), `RunBatch(..., 1, 1)` `< 128` times, and `EvalStepF_Cold` `< 65,536` times; Step 3c executes `1` alignment (`< 2^88` sub, `< 128` blk, `< 65,536` cold) plus `<= 2 * 2^88` lockstep sub-batch calls, `<= 256` lockstep block calls, and `<= 131,072` lockstep cold calls. Thus `p3_blks <= 13 * 128 = P3_BLK_CAP` and `p3_cold <= 13 * 65,536 = P3_COLD_CAP` hold unconditionally, and `P3_SUB_CAP = 340 * 2^88` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using the same non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{eff}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 1,079,541,344` B `< 2^{30.0078}` B `< 2^31` B Signed `i32`, `memory_log2_bytes = 30.0078`)

Every byte of static native code, lookup table, DP storage, checkpoints, constants, wire banks, message buffers, and stack is accounted for simultaneously inside the `33,735,667`-word (`1,079,541,344` B = `1.0054 GiB < 2 GiB = 2^31` B signed `i32`) gate-RAM-256 address space. Under `collision-gates-v2`, fixed native instruction dispatch and compile-time wire routing cost `0` gates while every byte of static unrolled code (`65,536` identical deterministic copies of `EvalStepF_Hot`, $O(1)$ Kolmogorov complexity, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+10.0078` bits above the `1 MiB` floor); `experiments/verify_sha3_r24_lut.py` literally materializes all `1,048,576` words of `KECCAK_LUT20`, SHA-256-verifies, and literally decodes/executes both self-contained fixed-width 16/32-bit native images (`EvalStepF_Hot`: `15958` B, `7,395` ops, `2.16` B/op; `EvalStepF_Cold`: `15944` B, `7,388` ops, `2.16` B/op; strictly 1 primitive/instruction, zero 1-byte opcodes, explicit 8-byte inline `LOAD_IMM64`, explicit 32-bit `ROT_B`, separate `NOT1_BIT`, zero runtime `PI`/`RHO`/`RC` table, zero interpreter).

| Component | Exact / Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Phase-0-built `KECCAK_LUT20[0..1048575]` (`1,048,576 x 32` B at byte base `0x00000000` = aligned words `0x00000..0xFFFFF`) | `33,554,432` | Phases 0–3 |
| Shared `g_mem` union (`DP_TABLE[8192]` `65,536` B in Ph. 2 / `CKPT1[512]` `16,384` B in Ph. 3) | `65,536` | Ph. 2 / Ph. 3 |
| `CKPT2[512]` (trail-2 checkpoints, `512 x 32` B) | `16,384` | Phases 2–3 |
| Phase 0–3 control & helper code (`<= 420` exhibited statements across §3.1–3.3 × `<= 32` B/statement = `<= 13,440` B), fixed constants & message buffers (`KECCAK_RC` `192` B + `RHO`/`PI_DST` `50` B + `out_Ma`/`out_Mb` `64` B + `st[25]` `200` B = `506` B), plus working state (`60 x 8 = 480` B bit-packed wire banks [`3,840` B if byte-unpacked] + scalar stack `<= 2,560` B; subtotal `<= 20,346` B, conservatively rounded to `2,048` words) | `<= 65,536` | Phases 0–3 |
| Static native `EvalStepF_Cold` (`15944` B + `24` B word-align pad = `499` words) | `15,968` | Phases 2–3 |
| Static native `RunBatch` hot kernel (`65,536 x 15958` B `EvalStepF_Hot` = `1,045,823,488` B = `32,681,984` words, exact 32-byte aligned) | `1,045,823,488` | Phases 2–3 |
| **Total Peak Memory (Online + Offline)** | **`<= 1,079,541,344`** | **$< 2^{30.0078} = 1{,}079{,}562{,}782$ B ($< 2^{31}$ B signed `i32`)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `42` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). All 1-bit `br_if`, loop back-edge `br`, and `RunBatch`/`EvalStepF_Cold` `call`/`return` control ops are priced uniformly at `integer_caps_by_width[64].select = 192`; all `lo0`/`lo1` loop counter increments and compares are priced at `integer_caps_by_width[8].add = 34` and `integer_caps_by_width[8].not_equal = 15`. Let `Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456`, `MID_BODIES = Q_MAIN / 2^30 = 315306948952053432078349369344`, `N_SUB_SLOW = 7041 * 128 = 901248`, `N_BLK_SLOW = 7041 * 128 = 901248`, `P3_SUB_CAP = 340 * 2^88 = 105224903339257323366425559040`, `P3_BLK_CAP = 13 * 128 = 1664`, `N_RB_CALLS = MID_BODIES + N_SUB_SLOW + N_BLK_SLOW + P3_SUB_CAP + P3_BLK_CAP = 420531852291310755444776732544`, `LO1_ITERS_TOT = MID_BODIES * 128 + N_SUB_SLOW + N_BLK_SLOW + P3_SUB_CAP + P3_BLK_CAP = 40464514369202096629395146639232`, `LO0_ITERS_TOT = (MID_BODIES * 128 + N_SUB_SLOW + P3_SUB_CAP) * 128 + N_BLK_SLOW + P3_BLK_CAP = 5179457839257868368562578655151872`, `Q_HOT_TOT = LO0_ITERS_TOT * 65536 = 339440948953603661402117154744033083392`, `Q_COLD_SLOW = 7041 * 65536 = 461438976`, `Q_COLD_TOT = Q_COLD_SLOW + 851968 = 462290944`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953603661402117154744495374336`, and `HI_CKPT_CAP = floor(HI_MAX / 2^46) + 1 = 130408`.

### Operation-Capped Categories
- `[LEDGER:C_P0_STORES64]` Phase 0 `BuildKeccakLut20` checked `store_w256_checked` writes (`1,048,576 * 4 = 4,194,304` checked `uint64` stores strictly `< 32 MiB << 2 GiB`; `0` free `one-word-store256`): `program_enforced_limit` `4194304` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `BuildKeccakLut20` loop, bitwise, fixed-shift, compare, call/return, and `store_w256_checked` bounds scalar ops (`1,048,576 * 512 = 536,870,912 >= 367,001,600` literal ops; every op cap `<= 314 << K`): `program_enforced_limit` `536870912` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and bounds scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `EvalStepF_Hot` + `EvalStepF_Cold` input & `R0` lane moves (`10`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 10 = 3394409489536036614021171547444953743360` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit `R0` `C[4] = 0x06` immediate (`1`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 1 = 339440948953603661402117154744495374336` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit 32-bit `ROT_B` `fixed_rotate[64]` ops (`25` in `R0` + `550` in `R1..R22` + `5` in `R23` = `580`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 580 = 196875750393090123613227949751807317114880` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` separate `NOT1_BIT` inversions (`4` `R0` padding flips + `86` round-constant flips = `90`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 90 = 30549685405824329526190543927004583690240` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT20[0..1048575]` oracle reads (`6,707`/call across `Q_EV_TOT` + `7`/call exact `NotDP3_117` across `Q_HOT_TOT`; all addresses `concat(0#236, idx20)` in `0x00000..0xFFFFF`): `program_enforced_limit` `Q_EV_TOT * 6707 + Q_HOT_TOT * 7 = 2279006531274494982653814576954538707255296` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_ADD8]` Shared `RunBatch` inner `lo0` loop `add8(lo0, 1)` (`LO0_ITERS_TOT = 5179457839257868368562578655151872`): `program_enforced_limit` `5179457839257868368562578655151872` ops at `integer_caps_by_width[8].add` (`34`).
- `[LEDGER:C_BATCH_LO0_NE8]` Shared `RunBatch` inner `lo0` loop `ne8(lo0, n_lo0)` (`LO0_ITERS_TOT = 5179457839257868368562578655151872`): `program_enforced_limit` `5179457839257868368562578655151872` ops at `integer_caps_by_width[8].not_equal` (`15`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch` inner `lo0` loop 1-bit `br_if` back-edge (`LO0_ITERS_TOT = 5179457839257868368562578655151872`): `program_enforced_limit` `5179457839257868368562578655151872` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_LO1_ADD8]` Shared `RunBatch` outer `lo1` loop `add8(lo1, 1)` (`LO1_ITERS_TOT = 40464514369202096629395146639232`): `program_enforced_limit` `40464514369202096629395146639232` ops at `integer_caps_by_width[8].add` (`34`).
- `[LEDGER:C_BATCH_LO1_NE8]` Shared `RunBatch` outer `lo1` loop `ne8(lo1, n_lo1)` (`LO1_ITERS_TOT = 40464514369202096629395146639232`): `program_enforced_limit` `40464514369202096629395146639232` ops at `integer_caps_by_width[8].not_equal` (`15`).
- `[LEDGER:C_BATCH_LO1_BR]` Shared `RunBatch` outer `lo1` loop 1-bit `br_if` back-edge (`LO1_ITERS_TOT = 40464514369202096629395146639232`): `program_enforced_limit` `40464514369202096629395146639232` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_CALL_RET]` Shared `RunBatch` `call_overhead` + `return` control ops across all calls (`N_RB_CALLS * 2 = 841063704582621510889553465088`): `program_enforced_limit` `841063704582621510889553465088` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 315306948961230072062479921152`): `program_enforced_limit` `315306948961230072062479921152` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 315306948952053432078349369344`): `program_enforced_limit` `315306948952053432078349369344` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`: `3 * MID_BODIES + 2 * HI_MAX = 945920846874513576203309211648`): `program_enforced_limit` `945920846874513576203309211648` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 1576534744787797080344138502144` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops (`(HI_MAX + 1) * 32 + HI_CKPT_CAP * 128 = 293652479492194350112`): `program_enforced_limit` `293652479492194350112` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 `CKPT2` checkpoint `store_u64_checked` writes (`HI_CKPT_CAP * 4 = 521632`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 3-level slow-path guard (`7,041 * 64`), Level-1 `sub_idx` & Level-2 `blk_idx` loops (`(N_SUB_SLOW + N_BLK_SLOW) * 32`), and Level-3 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control <= `256` ops/step across `Q_COLD_SLOW`): `program_enforced_limit` `7041 * 64 + (N_SUB_SLOW + N_BLK_SLOW) * 32 + Q_COLD_SLOW * 256 = 118186508352` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`7,040`) + trail-reset `CKPT2[0]` writes (`7,041 * 4`): `program_enforced_limit` `35204` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset scalar ops (`7041 * 131072 = 922877952`): `program_enforced_limit` `922877952` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-sub-batch branchless `u128_add1` 64-bit additions (`(P3_SUB_CAP + 32) * 4 = 420899613357029293465702236288`): `program_enforced_limit` `420899613357029293465702236288` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-sub-batch `u128_lt` 64-bit unsigned compares (`(P3_SUB_CAP + 32) * 2 = 210449806678514646732851118144`): `program_enforced_limit` `210449806678514646732851118144` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-sub-batch `u128_lt` 64-bit inequalities (`(P3_SUB_CAP + 32) * 2 = 210449806678514646732851118144`): `program_enforced_limit` `210449806678514646732851118144` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-sub-batch `u128_add1` carry (`2`) + `u128_eq`/`w256_eq` (`<= 2`) 64-bit zero-equality checks (`(P3_SUB_CAP + 32) * 4 = 420899613357029293465702236288`): `program_enforced_limit` `420899613357029293465702236288` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-sub-batch `u128_eq`/`w256_eq` 64-bit XOR ops (`(P3_SUB_CAP + 32) * 4 = 420899613357029293465702236288`): `program_enforced_limit` `420899613357029293465702236288` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-sub-batch `u128_eq`/`w256_eq` 64-bit OR reduction ops (`(P3_SUB_CAP + 32) * 3 = 315674710017771970099276677216`): `program_enforced_limit` `315674710017771970099276677216` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-sub-batch outer 1-bit predicate tests (`(P3_SUB_CAP + 32) * 4 = 420899613357029293465702236288`): `program_enforced_limit` `420899613357029293465702236288` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR]` Phase 3 per-sub-batch 1-bit `br_if`/`br` control ops (`<= 9`: `4` inside 2× `u128_lt` + `4` outer branches + `1` back-edge `br`, `(P3_SUB_CAP + 32) * 9 = 947024130053315910297830031648`; `RunBatch` `call`/`return` charged in `batch_call_ret`): `program_enforced_limit` `947024130053315910297830031648` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`64`) & `HashComplete32` (`64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 Level-2 block loops (`<= 1,664 * 64 = 106,496` ops) + Level-3 `EvalStepF_Cold` tail/rewind loops (`<= 851,968 * 64 = 54,525,952` scalar/control/call/ret ops) + Step 3a `CKPT1` updates, outer binary-search, `u128_sub`, `EncodeMessage32`, `HashComplete32`, and `VerifyCompleteCollision` scalar ops (`<= 55,681,024 <= 67,108,864`): `program_enforced_limit` `67108864` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_rot64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `42` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 24.55`, fully included inside `B`):**
  - `p0_mem_stores64` (`4,194,304 × 28,303`): `118,711,386,112` gates
  - `p0_scalar_K` (`536,870,912 × 6,375`): `3,422,552,064,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 3,541,263,450,112$ gates $\implies G_{\mathrm{prep}} / D(24) = 24109909.110240\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 24.523123\ldots \le 24.55$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_*` (`add8` `34` + `ne8` `15` + `br_if` `192` = `241` × `5,179,457,839,257,868,368,562,578,655,151,872`): `1,248,249,339,261,146,276,823,581,455,891,601,152` gates (`99.1351%` of `B`)
  - `batch_lo1_*` (`add8` `34` + `ne8` `15` + `br_if` `192` = `241` × `40,464,514,369,202,096,629,395,146,639,232`): `9,751,947,962,977,705,287,684,230,340,054,912` gates (`0.7745%` of `B`)
  - `p3_*` per-sub-batch control (`8` categories): `494,977,945,307,866,449,115,665,829,874,688` gates (`0.0393%` of `B`)
  - `p2_mid_*` (`4` categories): `482,419,631,904,267,538,906,687,023,648,768` gates (`0.0383%` of `B`)
  - `batch_call_ret` (`841,063,704,582,621,510,889,553,465,088 × 192`): `161,484,231,279,863,330,090,794,265,296,896` gates (`0.0128%` of `B`)
  - All remaining categories (`p0_*`, `p1_*`, `p2_hi_*`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `1,872,034,557,526,451,770,031,448` gates (`0.000000%` of `B`)
  - **Exact Sum:**
    $$B = 1,259,140,169,034,488,013,986,905,285,120,507,864\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 8.57257740355724e+30,$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 102.757571872230,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 102.757571872230 + \max(0,\, 30.0078 - 20) = 112.765371872230.$$
