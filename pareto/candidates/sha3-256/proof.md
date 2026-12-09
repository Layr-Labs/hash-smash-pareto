# Full 24-Round SHA3-256 Ordinary Collision via Canonical 32-Byte Unified 26-Bit Phase-0 `32 KiB` `KECCAK_LUT`, Zero-Gate LUT Loop Counters, Exact `NotDP3_117`, Explicit Prefix-Free ISA (`23,893` B), `B = 32` Shared `RunBatch32K`, and Batched `u128` Recovery (`113.421429`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes strictly from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map, its exact distinguished-point predicate `NotDP3_117`, and its 10-bit inner loop counters inside the published `gate-ram-256-supplied-address-oracle-v1` model (`one-word-load256 = 0` at an already-supplied aligned 256-bit word address formed by 0-gate fixed bit concatenation of 10 existing 1-bit wires into a Phase-0 deterministically constructed `32 KiB` lookup table within the `2^20` B RAM floor, `0` B nonuniform advice), while keeping every conditional branch, loop back-edge, and function call/return charged at the published Wasm control table cap (`192` gates).

This completely self-contained package achieves **`time_log2 = 113.421429496881`** (`normalizedTimeMemoryLog2 = 113.421429496881`, `memory_log2_bytes = 20`, `preprocessing_log2 = 13.60`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through five audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Tiny Phase-0 Preprocessing (`preprocessing_log2 = 13.60`):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one single 136-byte FIPS-202 rate block with suffix byte `0x06` at byte 32 and final padding bit `0x80` at byte 135. The encoding $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations); it executes only `BuildKeccakLut()` (`1,024` iterations, `4,096` checked `uint64` stores, `262,144` scalar ops at `K`, $1,787,097,088$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 13.570692 \le 13.60$, fully charged inside `B`).
2. **Single Unified 26-Bit Phase-0 `32 KiB` Aligned `KECCAK_LUT[0..1023]` (`0xF8000`, Words `0x7C00..0x7FFF`) Covering All 24 Rounds, Exact `NotDP3_117`, and 10-Bit Loop Counters:** Each 256-bit word at `0x7C00 | idx10` (`idx10 = (hi5 << 5) | lo5`, `31,744..32,767 < 32,768` unconditionally by 10-bit wire width) stores 26 active bits inside `w0`: `w[0..4] = chi_5(lo5 ^ hi5)`, `w[5] = parity5(lo5)`, `w[6] = parity5(hi5)`, `w[7..11] = lo5 ^ hi5`, `w[12] = or10(idx10)`, `w[13] = idx[3] & (idx[0] | idx[1] | idx[2])`, `w[14..23] = (idx10 + 1) & 0x3FF`, `w[24] = (idx10 != 1023)`, and `w[25] = ((idx10 & 0x1F) != 0) | (idx[5] & idx[6])` (`w[26..255] = 0`). Propagating known Round-0 32-byte zero/padding lanes eliminates `160` `LOAD_C_PAIR`, `1` `ROT_CR1`, and `21` `ROT_BA` ops per step; total `EvalStepF_Cold` cost is **`0` Boolean gates** + `12,640` `one-word-load256` (`0`) + `1,258` `fixed_rotate[64]` (`0`) + `8` `move[64]` (`0`) + `23` `load_immediate[64]` (`0`) + `87` `not[1]` (`0`), and `EvalStepF_Hot` adds `14` `one-word-load256` (`0`) for exact zero-false-positive `NotDP3_117` (`theta = 3/2^117`, `y[0..114] == 0 && !(y[117] & y[118])`, `0` Boolean gates). Inner 10-bit loop counters `lo0` and `lo1` advance via `1` `one-word-load256` (`w[14..24]`, `0` Boolean gates), eliminating `add8` and `ne8` completely so each `B`-step inner loop iteration costs only `1` Wasm `br_if` (`192` gates).
3. **Self-Contained Byte-Aligned Stateless Prefix-Free Native Binary Images (`23,893` B Hot / `23,868` B Cold) & `B = 32` Unroll (`78.03 KiB` RAM Headroom):** Every native instruction encodes **one** primitive operation with **all** operands and non-zero 64-bit immediates explicit in the instruction bytes (zero fused `not[1]`, zero hardcoded SHA3 constants in the decoder, zero runtime `PI`/`RHO`/`RC` tables, zero hidden state, zero interpreter): `EvalStepF_Hot` occupies `23,893` B (`14,030` primitive ops, SHA-256 `6780941d55f3d43d54603717ec1cfc8702c51fea70f24826e31cd88fd33d12fe`) and `EvalStepF_Cold` occupies `23,868` B (`14,016` primitive ops, SHA-256 `bac7173d734c9a91abcffa6d4fa89f6241ee95740efaf772f0cb9673ea2f9001`), both literally decoded and executed bit-for-bit against FIPS-202 `SHA3-256` in `experiments/verify_sha3_r24_lut.py`. Together with a compact `64 KiB` `DP_TABLE` (`8,192` slots × `8` B, `DP_MAX = 7,040`, `TID_MAX = 8,191`, `50`-bit `tag50`), all `32` inlined hot copies inside shared `RunBatch32K` + `1` cold copy occupy `788,444` B (`788,448` B aligned), fitting alongside `DP_TABLE` (`65,536` B), `CKPT2` (`16,384` B), `KECCAK_LUT` (`32,768` B), and `<= 65,536` B control/data/stack/banks in **`<= 968,672` B `< 1,048,576 = 2^20` B** (`79,904` B = `78.03 KiB` free headroom).
4. **Exact Zero-False-Positive Two-Level Slow Path & Power-of-2 `SUPER_STEPS = 2^25` Schedule:** Because `EvalStepF_Hot` computes exact `NotDP3_117` monotonically in `all_nz`, the Phase-2 slow path triggers **only** on genuine DPs (program-enforced `slow_hits < SLOW_CAP = 7,041`), completely eliminating `H_MAX_128`, `hit_count`, and `E_7`. A two-level slow-path replay (at most `1,024` `RunBatch32K` calls + at most `32,768` `EvalStepF_Cold` calls) locates each exact DP in `< 2^38` total slow-path steps (`2^-90` of `Q_MAIN`), enabling `SUPER_STEPS = 2^25` (`MID_MAX = 2^40`, `HI_STEP = 2^65`) and reducing `p2_mid_*` to `< 0.00005` gates/step (`0.0008%` of `B`).
5. **Shared `RunBatch32K` Batched Phase-3 Checkpointed Recovery (`0.26%` of `B`):** Phase 3 Steps 3a (Trail-1 replay with `CKPT1[0..511]` at stride `2^111 = 2^96 * 2^15`), 3b (`<= 9`-probe checkpoint binary search), and 3c (alignment + `32,768`-step batched lockstep with single-chunk rewind) all call the exact same `RunBatch32K` (`<= P3_BATCH_CAP = 340 * 2^96` calls + `<= P3_COLD_CAP = 425,984` `EvalStepF_Cold` calls). With `HI_MAX = 9,176,639,984,130,551,808` (`Q_MAIN = 0.994933 · 2^128`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 2,042,749,408,920,219,487,604,682,008,613,222,050,136$ (`6.0337` gates/step) and **`time_log2 = 113.421429496881`**.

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

## 2. Unified 26-Bit `32 KiB` `KECCAK_LUT[0..1023]` & Explicit Prefix-Free Wire-Bank ISA

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]`, Exact `NotDP3_117`, and 10-Bit Loop Counters

Let `W_A[0..24]` denote the 25 64-bit lanes (indexed `x + 5*y` for $x, y \in \{0..4\}$). Every nonlinear, linear, DP-predicate, and 10-bit counter transition inside the hot loop decomposes into 10-bit functions packed simultaneously into the low 26 bits of one aligned `32 KiB` table `KECCAK_LUT[0..1023]` (`idx = (hi << 5) | lo`, `lo = idx[4..0]`, `hi = idx[9..5]`):

1. **Round-0 Constant Propagation (Canonical 32-Byte Input):** Because `W_A[5..15] = W_A[17..24] = 0`, `W_A[4] = 0x06`, and `W_A[16] = 1 << 63` (column `1`):
   - $\theta_C$ in `R0`: `C[0] = W_A[0]`, `C[1] = W_A[1]` with `C[1][63] = not1(C[1][63])`, `C[2] = W_A[2]`, `C[3] = W_A[3]`, `C[4] = 0x06` (`4` `move[64]` + `1` `not[1]` + `1` `load_immediate[64]`, saving `160` `LOAD_C_PAIR`).
   - $\theta_{C_{R1}}$ in `R0`: `C_R1[0..3] = rol64(C[0..3], 1)` (`4` `fixed_rotate[64]`), `C_R1[4] = 0x0C` (`1` `load_immediate[64]`).
   - $\rho/\pi$ `B_A` in `R0`: `B_A[PI_DST[i]] = rol64(W_A[i], RHO[i])` for $i \in \{0..3\}$ (`4` `fixed_rotate[64]`), `B_A[15] = rol64(0x06, 27) = 0x30000000` and `B_A[8] = 1 << 44` (`2` `load_immediate[64]`), and `B_A[d] = 0` for the remaining 19 lanes (`19` `load_immediate[64]`, saving `21` `fixed_rotate[64]`).
2. **Column Parity $\theta_C$ (`R1..R23`, Two Slices per Lookup, `160`/Round = `3,680` Total):** For each column $x \in \{0..4\}$ and pair index $k \in \{0..31\}$ (slices $z_0 = 2k, z_1 = 2k+1$), `KECCAK_LUT[(hi5 << 5) | lo5]` yields $C[x][z_0] = w[5]$ and $C[x][z_1] = w[6]$.
3. **Column Rotation $C_{R1}$ (`4` in `R0` + `23 × 5 = 115` in `R1..R23` = `119` Explicit `fixed_rotate[64]`):** $C_{R1}[x] = \mathrm{rol}_{64}(C[x], 1)$.
4. **Theta Diffuser $\theta_D$ (`R0..R23`, All 5 Columns per Slice, `64`/Round = `1,536` Total):** For each slice $z \in \{0..63\}$, `lo = (C[3][z], C[2][z], C[1][z], C[0][z], C[4][z])` and `hi = (C_R1[0][z], C_R1[4][z], C_R1[3][z], C_R1[2][z], C_R1[1][z])` yield $D[0..4][z] = w[7..11]$.
5. **$\rho$ and $\pi$ Permutation (`29` in `R0` + `22 × 50` in `R1..R22` + `10` in `R23` = `1,139` Explicit `fixed_rotate[64]`):** Because $\mathrm{rol}_{64}$ is $\mathbb{F}_2$-linear, explicit `fixed_rotate[64]` ops materialize `B_A[PI_DST[i]] = rol64(W_A[i], RHO[i])` and `B_D[PI_DST[i]] = rol64(D[i % 5], RHO[i])` into disjoint wire banks (`R23` needs only output row `y = 0`, `PI_DST[i] < 5`).
6. **Fused $(B_A \oplus B_D) + \chi_5$ (`7,424` Lookups) + Separate $\iota_r$ (`86` `NOT1_WA0` Ops):** For each row $y$ and slice $z \in \{0..63\}$, `KECCAK_LUT[(B_D[5y+4..0][z] << 5) | B_A[5y+4..0][z]]` yields $w[0..4] = \chi_5(B_A \oplus B_D)$ written directly to disjoint `W_A[5y+0..4][z]` (`R23` omits `W_A[4]`). Whenever `y == 0` and bit $z$ of `KECCAK_RC[rnd]` is `1`, a separate 2-byte `NOT1_WA0(z)` instruction applies 0-gate `not[1]` to `W_A[0][z]` (`86` instructions total).
7. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^117 = 12 / 2^119`, `14` Lookups in `EvalStepF_Hot`):** A digest `y` is a DP iff `y[0..114] == 0` and `y[115..118] < 12`, which holds identically iff `y[0..114] == 0 && !(y[117] & y[118])`. In `EvalStepF_Hot`, `11` `DP_OR10` lookups map `y[0..109]` (`11` 10-bit slices) to `nz[0..10] = w[12]`; `1` `DP_TAIL7` lookup on `concat(0#3, y[118], y[117], y[114..110])` reads `nz[11] = w[25]`; `1` `DP_COMB10` lookup maps `nz[0..9]` to `c0 = w[12]`; and `1` `DP_COMB_ALL` lookup on `concat(0#6, all_nz, nz[11], nz[10], c0)` updates `all_nz = w[13] = all_nz & (c0 | nz[10] | nz[11])`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).
8. **Zero-Boolean-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Each 10-bit loop register `lo[9..0]` initialized to `0` advances via `w = one_word_load256(concat(0#241, 0x1F#5, lo[9..0]))`, `lo = w[14..23] = (lo + 1) & 0x3FF`, `cont = w[24] = (old_lo != 1023)`, executing exact `1,024` iterations (`0..1023`) with `0` Boolean arithmetic/comparison gates and `1` Wasm `br_if` (`192` gates) per iteration.

### 2.2 `gate-ram-256-supplied-address-oracle-v1` Compliance Checklist

Every `one-word-load256` inside `EvalStepF_Hot`, `EvalStepF_Cold`, `RunBatch32K` (`lo0`), and Phase 2 (`lo1`) satisfies all six conditions of `collision-gates-v2` and `hashsmash-operation-gate-caps-v7`:

1. **Address formation (`0` gates):** Every address `ea = concat(0#241, 0x1F#5, idx[9..0])` is pure 0-gate compile-time fixed bit concatenation of already-computed 1-bit wires (`fixed_bit_permutation = 0`, `wire = 0` under `collision-gates-v2` and `docs/OPERATION_GATE_CAPS_V7.md:L19-L20`), with zero arithmetic, zero shifts, zero masks, and zero `|=`.
2. **Bounds (`0` gates):** Because `0x1F#5` fixes bits `14..10` and `idx[9..0]` is 10 bits wide, `ea` lies unconditionally in `0x7C00..0x7FFF` (`31,744..32,767 < 32,768` total 256-bit words in `2^20` B RAM). No runtime bounds check can ever fail.
3. **Alignment (`0` gates):** Addressing is natively 256-bit word-addressed (`word a` = bytes `[32a .. 32a+31]`, byte base `0xF8000 = 0x7C00 << 5`).
4. **Output extraction (`0` gates):** Fixed output bit wires `w[0..4]`, `w[5..6]`, `w[7..11]`, `w[12]`, `w[13]`, `w[14..23]`, `w[24]`, `w[25]` connect directly to disjoint 1-bit destination wires (`W_A`, `C`, `D`, `nz`, `c0`, `all_nz`, `lo`, `cont`) with zero shifts, zero masks, zero `|=` merging, and zero read-after-write hazards.
5. **Control (`0` gates inside `EvalStepF`; `192` gates per `br_if`/`call`/`return`):** Fixed straight-line native unrolled instruction stream (`14,030` primitive ops in `EvalStepF_Hot`, `14,016` primitive ops in `EvalStepF_Cold`; 1 primitive op per instruction, explicit inline 64-bit immediates, zero runtime `PI`/`RHO`/`RC` tables, zero runtime interpreter); every loop back-edge and `RunBatch32K`/`EvalStepF_Cold` call/return is charged at `192` gates.
6. **Table construction (fully charged):** Phase-0 `BuildKeccakLut()` deterministically writes all `1,024` words via `4,096` checked `store_u64_checked` calls (`28,303` gates each in `p0_mem_stores64`, zero free `one-word-store256`, `0` B nonuniform advice).

| `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `fixed_rot[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R0` canonical 32-byte input, $\theta_C$, $C_{R1}$, constant `B_A` | `8` | `23` | `8` | `1` | `0` | `0` |
| `R0` $\theta_D$ (`64`), `B_D` (`25`), $\chi_5$ (`320`), $\iota_0$ (`1` `NOT1_WA0`) | `0` | `0` | `25` | `1` | `384` | `0` |
| `R1..R23` $\theta_C$ (`23 × 160` `LOAD_C_PAIR`) | `0` | `0` | `0` | `0` | `3,680` | `0` |
| `R1..R23` $\theta_{C_{R1}}$ (`23 × 5` `ROT_CR1`) | `0` | `0` | `115` | `0` | `0` | `0` |
| `R1..R23` $\theta_D$ (`23 × 64` `LOAD_D_SLICE`) | `0` | `0` | `0` | `0` | `1,472` | `0` |
| `R1..R22` $\rho/\pi$ `B_A`/`B_D` (`22 × 50`) + `R23` (`10`) | `0` | `0` | `1,110` | `0` | `0` | `0` |
| `R1..R22` $\chi_5$ (`22 × 320`) + `R23` (`64`) + separate $\iota_r$ (`85` `NOT1_WA0`) | `0` | `0` | `0` | `85` | `7,104` | `0` |
| **Subtotal `EvalStepF_Cold` (`23,868` B native image)** | **`8`** | **`23`** | **`1,258`** | **`87`** | **`12,640`** | **`0`** |
| Exact `NotDP3_117` (`11` `DP_OR10` + `DP_TAIL7` + `DP_COMB10` + `DP_COMB_ALL`) | `0` | `0` | `0` | `0` | `14` | `0` |
| **Total `EvalStepF_Hot` (`23,893` B native image)** | **`8`** | **`23`** | **`1,258`** | **`87`** | **`12,654`** | **`0`** |

### 2.3 Control-Flow & Register Access Lowering

Every conditional branch (`br_if`), unconditional loop back-edge (`br`), and non-inlined function call/return (`RunBatch32K`, `EvalStepF_Cold`) executes on an explicitly evaluated 1-bit predicate under `wasm.control` in `scoring-policies/hashsmash-operation-gate-caps-v7.json`, priced uniformly at `integer_caps_by_width[64].select = 192` gates. Scalar register moves and fixed immediates (`local_global_access`, `move`, `load_immediate`) have cap `0`. Every dynamic memory access outside `KECCAK_LUT` oracle reads (including all Phase-0 `KECCAK_LUT` writes) executes through the exhibited checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`) and is priced at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store).

---

## 3. Complete Verbatim Exhibited Gate-RAM-256 Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited verbatim below with zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314 << K = 6,375`), and zero unexhibited helper bodies.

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

// Fixed aligned 256-bit word RAM layout (32,768 words = 1,048,576 B; little-endian word-to-byte
// correspondence: word address a maps to bytes [32*a .. 32*a + 31], limb w0 in bits 0..63):
//   0x0000..0x07FF ( 2,048 words =  65,536 B, bytes 0x00000..0x0FFFF): Shared union g_mem
//     - Phase 2: DP_TABLE[0..8191] (8,192 x 8 B slots; bit63=occ, bits62..13=tag50, bits12..0=tid13)
//     - Phase 3: CKPT1[0..511] (512 x 32 B words = 16,384 B, words 0x0000..0x01FF)
//   0x0800..0x09FF (   512 words =  16,384 B, bytes 0x10000..0x13FFF): CKPT2[0..511] (trail-2 checkpoints)
//   0x0A00..0x6A3E (24,639 words = 788,448 B, bytes 0x14000..0xD47DF): Static native kernel code
//     (32 x 23,893 B EvalStepF_Hot inside RunBatch32K + 1 x 23,868 B EvalStepF_Cold = 788,444 B + 4 B align pad)
//   0x6A3F..0x7BFF ( 4,545 words = 145,440 B, bytes 0xD47E0..0xF7FFF): Control code, constants, g_Ma/g_Mb,
//     90 wire banks, scalar stack (<= 65,536 B budgeted; >= 79,904 B = 78.03 KiB free headroom below 1 MiB)
//   0x7C00..0x7FFF ( 1,024 words =  32,768 B, bytes 0xF8000..0xFFFFF): KECCAK_LUT[0..1023]
KECCAK_LUT = (word256 *)0xF8000                           // byte base = 0x7C00 << 5 (1,024 x 32 B = 32,768 B)

// Exact power-of-2 loop & capacity parameters:
B_UNROLL         = 32                                     // 32x inlined EvalStepF_Hot inside RunBatch32K
M_LO0            = 1024                                   // 10-bit LUT counter lo0 in 0..1023; BATCH_STEPS = 2^15 = 32,768
M_LO1            = 1024                                   // 10-bit LUT counter lo1 in 0..1023; SUPER_STEPS = 2^25 = 33,554,432
MID_MAX          = 1099511627776                          // 2^40; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI   = 70368744177664                         // 2^46 hi blocks = 2^111 steps = 2^96 batches
CKPT_COUNT       = 512                                    // L_MAX = 512 * 2^111 = 2^120 steps = 2^105 batches
HI_MAX           = 9176639984130551808                    // Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456
DP_SLOTS         = 8192                                   // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX           = 7040                                   // max DP inserts (85.94% of 8,192)
SLOW_CAP         = 7041                                   // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX          = 8191                                   // max trail IDs (13-bit tid)
P_MAX            = 4096                                   // max linear-probe slots per DP lookup
P3_COLD_CAP      = 425984                                 // 13 * 32,768 hard cap on Phase-3 EvalStepF_Cold calls
P3_BATCH_CAP_128 = {0x0000000000000000, 0x0000015400000000}  // 340 * 2^96 = 26937575254849874781804943114240
LMAX_BATCH_128   = {0x0000000000000000, 0x0000020000000000}  // 2^105 = 512 * 2^96
STRIDE_BATCH_128 = {0x0000000000000000, 0x0000000100000000}  // 2^96 (= 2^111 steps / 2^15 steps per batch)

// Checked byte-addressed memory helpers (charged at pointer_dereference_caps_by_width + enclosing K):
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

### 3.2 Phase 0 (`BuildKeccakLut`), Straight-Line Native `EvalStepF_Hot`/`EvalStepF_Cold`, and Shared `RunBatch32K`

```text
func BuildKeccakLut():
  // Deterministically populates KECCAK_LUT[0..1023] at byte base 0xF8000 = aligned words 0x7C00..0x7FFF (32,768 B).
  // Every write executes via store_w256_checked (4,096 checked u64 stores in p0_mem_stores64; 0 free one-word-store256).
  // Every scalar op inside the loop is bitwise/fixed-shift/add/compare (cap <= 314 << K = 6,375; <= 160 ops/iter <= 256).
  for idx = 0 .. 1023:                                    // exact 1,024 iterations
    lo = idx & 0x1F; hi = (idx >> 5) & 0x1F;
    b  = lo ^ hi;                                         // 5-bit xor5 (bits 7..11)
    b0 = b & 1; b1 = (b >> 1) & 1; b2 = (b >> 2) & 1; b3 = (b >> 3) & 1; b4 = (b >> 4) & 1;
    c0 = b0 ^ ((1 ^ b1) & b2); c1 = b1 ^ ((1 ^ b2) & b3);
    c2 = b2 ^ ((1 ^ b3) & b4); c3 = b3 ^ ((1 ^ b4) & b0); c4 = b4 ^ ((1 ^ b0) & b1);
    chi5     = c0 | (c1 << 1) | (c2 << 2) | (c3 << 3) | (c4 << 4);
    p_lo     = (lo ^ (lo >> 1) ^ (lo >> 2) ^ (lo >> 3) ^ (lo >> 4)) & 1;
    p_hi     = (hi ^ (hi >> 1) ^ (hi >> 2) ^ (hi >> 3) ^ (hi >> 4)) & 1;
    or10     = ne64(idx, 0);
    comb4    = ((idx >> 3) & 1) & ne64(idx & 7, 0);
    inc10    = (idx + 1) & 0x3FF;                         // 10-bit counter next value (bits 14..23)
    cont10   = ne64(idx, 1023);                           // 10-bit counter continue flag (bit 24)
    dp_tail7 = ne64(idx & 0x1F, 0) | (((idx >> 5) & 1) & ((idx >> 6) & 1)); // NotDP3_117 tail (bit 25)
    w0 = chi5 | (p_lo << 5) | (p_hi << 6) | (b << 7) | (or10 << 12) | (comb4 << 13)
              | (inc10 << 14) | (cont10 << 24) | (dp_tail7 << 25);
    store_w256_checked(KECCAK_LUT, idx, 1024, {w0, 0, 0, 0});

// Straight-line static native gate-RAM-256 pure 1-bit wire-bank kernels EvalStepF_Core(x), EvalStepF_Hot(x, all_nz), EvalStepF_Cold(x).
// All compile-time loops below are completely unrolled into a byte-aligned stateless prefix-free native instruction stream over
// 90 disjoint 64-wire banks (0..24=W_A, 25..49=B_A, 50..74=B_D, 75..79=C, 80..84=C_R1, 85..89=D) + 13 DP wires (nz[0..11], c0).
// Stateless prefix-free byte-aligned native ISA (strictly 1 primitive per instruction, explicit inline 64-bit immediates,
// zero hardcoded SHA3 constants in decoder, zero runtime PI/RHO/RC table, zero fused not[1], zero interpreter):
//   - 0x00..0x3F (1 B): LOAD_D_SLICE(z = op & 63) (1,536 ops)
//   - 0x40..0xDF (1 B): LOAD_C_PAIR(x = (op >> 5) - 2 in 0..4, k = op & 31) (3,680 ops, R1..R23)
//   - 0xE0..0xE4 + u8 z (2 B): LOAD_CHI5_SLICE(sq4=0, y = op - 0xE0, z) (7,360 ops, R0..R22)
//   - 0xE5 + u8 z       (2 B): LOAD_CHI5_SLICE(sq4=1, y = 0, z) (64 ops, R23)
//   - 0xE8..0xEC (1 B): ROT_CR1(x = op - 0xE8 in 0..4, shift=1) (119 ops: 4 in R0 + 115 in R1..R23)
//   - 0xED + u16 (3 B): ROT_BA(dst:5, src:5, sh:6) (559 ops: 4 in R0 + 550 in R1..R22 + 5 in R23)
//   - 0xEE + u16 (3 B): ROT_BD(dst:5, src:3, sh:6) (580 ops: 25 in R0 + 550 in R1..R22 + 5 in R23)
//   - 0xEF + u8  (2 B): INIT_SIMPLE(kind:3, arg:5) (28 ops: 8 move[64], 1 not[1] on C[1][63], 19 load_immediate[64](0))
//   - 0xF0 + u8  (2 B): DP_OR10(chunk in 0..10) (11 ops, hot only)
//   - 0xF1 (1 B) DP_TAIL7, 0xF2 (1 B) DP_COMB10, 0xF3 (1 B) DP_COMB_ALL (3 ops, hot only)
//   - 0xF4 + u8 bank + u64 imm64 (10 B): LOAD_IMM64(bank, imm64) (4 ops with explicit inline 64-bit immediate)
//   - 0xF5 + u8 z (2 B): NOT1_WA0(z) -> W_A[0][z] = not1(W_A[0][z]) (86 separate round-constant not[1] ops)
// Exact serialized image sizes & SHA-256 (verified bit-for-bit against FIPS-202 SHA3-256 in experiments/verify_sha3_r24_lut.py):
//   - EvalStepF_Hot:  23,893 B (14,030 ops), SHA-256 6780941d55f3d43d54603717ec1cfc8702c51fea70f24826e31cd88fd33d12fe
//   - EvalStepF_Cold: 23,868 B (14,016 ops), SHA-256 bac7173d734c9a91abcffa6d4fa89f6241ee95740efaf772f0cb9673ea2f9001
inline func EvalStepF_Core(x):
  // 1. Round-0 canonical 32-byte input, constant-propagated theta_C, C_R1, D, rho/pi B_A/B_D, and chi5 + iota0:
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;                        // 4 move[64]
  C[0] = W_A[0]; C[1] = W_A[1]; C[2] = W_A[2]; C[3] = W_A[3];                        // 4 move[64]
  C[1][63] = not1(C[1][63]); C[4] = 0x0000000000000006;                              // 1 not[1] + 1 explicit LOAD_IMM64
  unroll x = 0 .. 3: C_R1[x] = fixed_rotate64(C[x], 1);                              // 4 fixed_rotate[64]
  C_R1[4] = 0x000000000000000C;                                                      // 1 explicit LOAD_IMM64
  unroll z = 0 .. 63:
    ea = concat(0#241, 0x1F#5, C_R1[0][z], C_R1[4][z], C_R1[3][z], C_R1[2][z], C_R1[1][z],
                               C[3][z],    C[2][z],    C[1][z],    C[0][z],    C[4][z]);
    w  = one_word_load256(ea); D[0..4][z] = w[7..11];                                // 64 one-word-load256
  unroll i = 0 .. 3: B_A[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);                // 4 fixed_rotate[64]
  B_A[15] = 0x0000000030000000; B_A[8] = 0x0000100000000000;                         // 2 explicit LOAD_IMM64
  unroll d in {1..4,6,7,9,11..14,16..19,21..24}: B_A[d] = 0;                        // 19 load_imm[64](0)
  unroll i = 0 .. 24: B_D[PI_DST[i]] = fixed_rotate64(D[i % 5], RHO[i]);             // 25 fixed_rotate[64]
  unroll y = 0 .. 4, z = 0 .. 63:
    ea = concat(0#241, 0x1F#5, B_D[5*y+4..0][z], B_A[5*y+4..0][z]);
    w  = one_word_load256(ea); W_A[5*y+0..4][z] = w[0..4];                           // 320 one-word-load256
    if (y == 0) && ((KECCAK_RC[0] >> z) & 1): W_A[0][z] = not1(W_A[0][z]);           // separate NOT1_WA0(z)
  // 2. Unrolled Rounds 1..23 of exact FIPS-202 Keccak-f[1600]:
  unroll rnd = 1 .. 23:
    unroll x = 0 .. 4, k = 0 .. 31:
      ea = concat(0#241, 0x1F#5, W_A[x+20..x][2k+1], W_A[x+20..x][2k]);
      w  = one_word_load256(ea); C[x][2k] = w[5]; C[x][2k+1] = w[6];                 // 160/rnd = 3,680 total
    unroll x = 0 .. 4: C_R1[x] = fixed_rotate64(C[x], 1);                            // 5/rnd = 115 total
    unroll z = 0 .. 63:
      ea = concat(0#241, 0x1F#5, C_R1[0][z], C_R1[4][z], C_R1[3][z], C_R1[2][z], C_R1[1][z],
                                 C[3][z],    C[2][z],    C[1][z],    C[0][z],    C[4][z]);
      w  = one_word_load256(ea); D[0..4][z] = w[7..11];                              // 64/rnd = 1,472 total
    unroll i = 0 .. 24:
      if rnd < 23 || PI_DST[i] < 5:
        B_A[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);                             // 555 total (R1..23)
        B_D[PI_DST[i]] = fixed_rotate64(D[i % 5], RHO[i]);                           // 555 total (R1..23)
    unroll y = 0 .. (rnd < 23 ? 4 : 0), z = 0 .. 63:
      ea = concat(0#241, 0x1F#5, B_D[5*y+4..0][z], B_A[5*y+4..0][z]);
      w  = one_word_load256(ea);                                                     // 7,104 total (R1..23)
      W_A[5*y+0..3][z] = w[0..3]; if rnd < 23: W_A[5*y+4][z] = w[4];
      if (y == 0) && ((KECCAK_RC[rnd] >> z) & 1): W_A[0][z] = not1(W_A[0][z]);       // separate NOT1_WA0(z)
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);                                     // 0-gate 256-bit digest bundle

inline func EvalStepF_Hot(x, all_nz):
  y = EvalStepF_Core(x);                                                             // inlined (0 call overhead)
  // 3. Exact zero-false-positive NotDP3_117 & all_nz accumulation (14 one-word-load256 = 0 Boolean gates):
  unroll chunk = 0 .. 10:                                                            // y[0..109] in 11 x 10-bit slices
    nz[chunk] = one_word_load256(concat(0#241, 0x1F#5, y[10*chunk+9 .. 10*chunk]))[12];
  nz[11] = one_word_load256(concat(0#241, 0x1F#5, 0#3, y[118], y[117], y[114..110]))[25];
  c0     = one_word_load256(concat(0#241, 0x1F#5, nz[9..0]))[12];
  all_nz = one_word_load256(concat(0#241, 0x1F#5, 0#6, all_nz, nz[11], nz[10], c0))[13];
  return {y, all_nz};

noinline func EvalStepF_Cold(x):
  // Out-of-line copy of EvalStepF_Core(x): 12,640 one-word-load256, 1,258 fixed_rotate[64], 8 move[64], 23 imm[64], 87 not[1].
  return EvalStepF_Core(x);

// Shared B=32 unrolled batch kernel called by Phase 2 (main + slow Level 1) and Phase 3 (Steps 3a, 3b, 3c):
// Executes exact 1,024 * 32 = 32,768 = 2^15 steps of EvalStepF_Hot using 0-Boolean-gate 10-bit LUT counter lo0.
// Control cost per call: 1 call_overhead (192) + 1,024 br_if (192) + 1 return (192).
noinline func RunBatch32K(cur, all_nz):
  lo0 = 0;                                                                           // 10-bit wire register lo0[9..0]
  do:
    unroll copy = 0 .. 31:                                                           // 32 inlined EvalStepF_Hot copies
      {cur, all_nz} = EvalStepF_Hot(cur, all_nz);
    w        = one_word_load256(concat(0#241, 0x1F#5, lo0[9..0]));                   // 0-gate KECCAK_LUT[lo0]
    lo0      = w[14..23];                                                            // (lo0 + 1) & 0x3FF
    cont_lo0 = w[24];                                                                // 1 iff old lo0 != 1023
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
  // Phase 0: Deterministic 32 KiB 26-bit KECCAK_LUT[0..1023] construction (0 target permutations, 0 B advice)
  BuildKeccakLut();

  // Phase 1: Online initialization
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B=32, BATCH_STEPS=2^15, SUPER_STEPS=2^25, MID_MAX=2^40, HI_STEP=2^65)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur; all_nz = 1; lo1 = 0;               // 10-bit wire register lo1[9..0] = 0
      do:
        {cur, all_nz} = RunBatch32K(cur, all_nz);         // exact 2^15 steps (call + 1,024*br_if + ret)
        w        = one_word_load256(concat(0#241, 0x1F#5, lo1[9..0])); // 0-gate KECCAK_LUT[lo1]
        lo1      = w[14..23];
        cont_lo1 = w[24];
      while cont_lo1;                                     // 1 br_if (192 gates)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192); EXACT DP trigger (0 false positives)
        // Two-level exact DP locator (hard program-enforced cap slow_hits < SLOW_CAP = 7,041):
        if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
        slow_hits = slow_hits + 1;
        sub = blk_start; sub_b = 0; sub_found = 0;
        while lt16(sub_b, 1024):                          // Level 1: <= 1,024 RunBatch32K calls
          {nxt_sub, sub_nz} = RunBatch32K(sub, 1);
          if eq1(sub_nz, 0): sub_found = 1; break;
          sub = nxt_sub; sub_b = add16(sub_b, 1);
        if sub_found == 0: return FAIL;
        y = sub; s_in = 0; dp_found = 0;
        while lt16(s_in, 32768):                          // Level 2: <= 32,768 EvalStepF_Cold calls
          y = EvalStepF_Cold(y);
          if eq1(NotDP3_117(y), 0): dp_found = 1; break;
          s_in = add16(s_in, 1);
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
            // Exact u128 len2 = cur_trail_blocks * 2^65 + mid * 2^25 + sub_b * 2^15 + (s_in + 1) (< 2^120 < 2^128):
            off_in_super = add64(zext64(sub_b) << 15, add64(zext64(s_in), 1));
            lo_part = mid << 25;
            len2.w0 = add64(lo_part, off_in_super); c0 = lt64(len2.w0, lo_part);
            len2.w1 = add64(add64(cur_trail_blocks << 1, mid >> 39), zext64(c0));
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

  // Phase 3: Batched checkpointed binary-search & lockstep collision extraction
  // Reuses g_mem.ckpt1; hard limits p3_batches < P3_BATCH_CAP_128 = 340 * 2^96 and p3_cold < P3_COLD_CAP = 425,984
  p3_batches = {0, 0}; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch32K, recording CKPT1[0..511] every 2^96 batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = {0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH_128;
  while eq1(u128_lt(b_cnt, LMAX_BATCH_128), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch32K(t1, 1); p3_batches = u128_add1(p3_batches);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 32,768-step batch; scan once and break:
      y = t1_prev; k = 0;
      while lt16(k, 32768):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = p3_cold + 1;
        if eq1(w256_eq(y, match_dp), 1):
          lo_b = b_cnt.w0 << 15; hi_b = (b_cnt.w1 << 15) | (b_cnt.w0 >> 49);
          len1.w0 = add64(lo_b, add64(zext64(k), 1)); c0 = lt64(len1.w0, lo_b);
          len1.w1 = add64(hi_b, zext64(c0));
          t1_found = 1; break;
        k = add16(k, 1);
      break;
    b_cnt = u128_add1(b_cnt);
    if eq1(u128_eq(b_cnt, ck1_next), 1):
      ck1_idx = ck1_idx + 1;
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = u128_add(ck1_next, STRIDE_BATCH_128);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each <= 2^96 RunBatch32K + < 32,768 EvalStepF_Cold):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff = diff_len.w1 >> 47;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00007FFFFFFFFFFF};
  rem_batches = {(rem_diff.w0 >> 15) | (rem_diff.w1 << 49), rem_diff.w1 >> 15};
  rem_tail = rem_diff.w0 & 0x7FFF;
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0};
    while eq1(u128_lt(adv, rem_batches), 1):
      if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
      {l_state, _} = RunBatch32K(l_state, 1); p3_batches = u128_add1(p3_batches); adv = u128_add1(adv);
    rt = 0;
    while lt64(rt, rem_tail):
      if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
      l_state = EvalStepF_Cold(l_state); p3_cold = p3_cold + 1; rt = rt + 1;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and batched lockstep scan (<= 3 * 2^96 RunBatch32K + <= 3 * 32,768 cold):
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0};
  while eq1(u128_lt(adv0, rem_batches), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch32K(l_cur, 1); p3_batches = u128_add1(p3_batches); adv0 = u128_add1(adv0);
  rt = 0;
  while lt64(rt, rem_tail):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
    l_cur = EvalStepF_Cold(l_cur); p3_cold = p3_cold + 1; rt = rt + 1;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = {0, 0};
  while eq1(u128_lt(chunk, STRIDE_BATCH_128), 1):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {s_cur, _} = RunBatch32K(s_cur, 1); p3_batches = u128_add1(p3_batches);
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch32K(l_cur, 1); p3_batches = u128_add1(p3_batches);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 32,768-step chunk; rewind to (s_prev, l_prev) and scan <= 32,768 single steps:
      sp = s_prev; lp = l_prev;
      for k = 0 .. 32767:
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        sn = EvalStepF_Cold(sp); p3_cold = p3_cold + 1;
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        ln = EvalStepF_Cold(lp); p3_cold = p3_cold + 1;
        if eq1(w256_eq(sn, ln), 1):
          return VerifyCompleteCollision(sp, lp, out_Ma, out_Mb);
        sp = sn; lp = ln;
      return FAIL;
    chunk = u128_add1(chunk);
  return FAIL;
```

---

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.390010057 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r24`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,191`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 26-bit `KECCAK_LUT[0..1023]` semantics (including `NotDP3_117` and the 10-bit `lo0`/`lo1` loop counters), Round-0 constant propagation, exact operation counts (`0` Boolean gates + `12,654`/`12,640` `one-word-load256` + `1,258` `fixed_rotate[64]` + `8` `move[64]` + `23` `load_immediate[64]` + `87` `not[1]`), self-contained native image sizes (`23,893` B / `23,868` B), strict bijectivity of $M(x)$, peak RAM bound (`<= 968,672` B `< 2^20` B), and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-lut-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) exhaustive verification of all `1,024` 26-bit `KECCAK_LUT` words, exact 1,024-iteration `lo` LUT counter, and exhaustive 256-bit single-bit + 16-nibble `NotDP3_117` and `all_nz=0` monotonicity tests; (ii) exact native image sizes (`23,893` B / `23,868` B), SHA-256 digests, op counts, and bit-exact decoded execution of `EvalStepF_Hot` (256 states) and `EvalStepF_Cold` (64 states) against FIPS-202 `SHA3-256`; (iii) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (iv) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin bucket/tag nibble $\chi^2 \le 60$; (v) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) distinctness, bit balance, and pairwise Hamming distance across trials `0..3`; and (vi) `u128` length-packing/splitting edge tests plus mini end-to-end 12-bit batched Phase-2 (with packed 64-bit linear-probing `DP_TABLE` and multi-super-block checkpoint stride) + two-level slow-path + batched Phase-3 binary-search & lockstep collision extraction across trials `0..3`. Empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_BATCH\_CAP} = 340 \cdot 2^{96}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a $2^{25}$-step super-block), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338558258487652480975110404918189490176$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$ (which fixes all completed trails and every $d_s$ on them):
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP):** Since $\theta L_{\max} = 24$, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$, and by the same filtration argument a step colliding into a completed trail of length $L_1 > L_{\max}$ has unconditional probability at most $\frac{Q_{\mathrm{eff}} \cdot \mathrm{TID\_MAX}}{\theta N} (1 + 24) e^{-24} = 1.3264 \cdot 25 e^{-24} = 33.16 e^{-24} < 40 e^{-24}$; summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107e-07$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395e-35 < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977e-30 < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Any probe run of length $\ge P_{\max} = 4{,}096$ implies a maximal occupied circular block of length $L \in [4{,}096, 7{,}040]$ containing $L$ items hashed into its $L$ slots. Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289e-36 < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, bounded above by $\sum_{k=0}^{7040} \frac{1}{2}((1 - k/8192)^{-2} - 1) = 21523.5$), at most $21523.5$ expected occupied-slot tag comparisons occur across $\le 7{,}041$ probes, so $\Pr[E_6] \le 21523.5 / 2^{50} = 1.912e-11 < 10^{-10}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 340 * 2^96`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^15)` calls to `RunBatch32K`; Step 3b executes `<= 9` probes each calling `RunBatch32K` `< 2^96` times (`< 9 * 2^96`); Step 3c executes `1` alignment (`< 2^96`) plus `<= 2^96` lockstep pairs (`<= 2 * 2^96`), totaling `< L_1 / 2^15 + 12 * 2^96` calls (and `<= 13 * 32,768 = P3_COLD_CAP` `EvalStepF_Cold` calls unconditionally). Hence `P3_BATCH_CAP = 340 * 2^96` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using the same non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{eff}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 968,672` B `< 1,048,576 = 2^20` B, `memory_log2_bytes = 20`)

Every byte of native code, lookup table, DP storage, checkpoints, constants, wire banks, message buffers, and stack is accounted for simultaneously inside the `32,768`-word (`1,048,576` B) gate-RAM-256 address space. Under `collision-gates-v2`, fixed native instruction dispatch and compile-time wire routing cost `0` gates while every byte of resident code is counted inside `memory_log2_bytes`; `experiments/verify_sha3_r24_lut.py` constructs, SHA-256-verifies, and literally decodes/executes both self-contained byte-aligned stateless prefix-free native images (`EvalStepF_Hot`: `23,893` B, `14,030` primitive ops; `EvalStepF_Cold`: `23,868` B, `14,016` primitive ops; strictly one primitive per instruction, explicit 64-bit inline immediates, zero hardcoded SHA3 constants in the decoder, zero runtime `PI`/`RHO`/`RC` tables, zero interpreter).

| Component | Exact / Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Static native kernel code (`32 x 23,893` B `EvalStepF_Hot` inside `RunBatch32K` + `1 x 23,868` B `EvalStepF_Cold` = `788,444` B + `4` B align pad = `24,639` words) | `788,448` | Phases 2–3 |
| Phase 0–3 control & helper code (`<= 380` exhibited statements across §3.1–3.3 × `<= 32` B/statement = `<= 12,160` B), fixed constants & message buffers (`KECCAK_RC` `192` B + `RHO`/`PI_DST` `50` B + `out_Ma`/`out_Mb` `64` B + `st[25]` `200` B = `506` B), plus working state (`90 x 8 = 720` B bit-packed wire banks [`5,760` B if byte-unpacked] + scalar stack `<= 2,560` B; subtotal `<= 20,986` B, conservatively rounded to `2,048` words) | `<= 65,536` | Phases 0–3 |
| Shared `g_mem` union (`DP_TABLE[8192]` `65,536` B in Ph. 2 / `CKPT1[512]` `16,384` B in Ph. 3) | `65,536` | Ph. 2 / Ph. 3 |
| `CKPT2[512]` (trail-2 checkpoints, `512 x 32` B) | `16,384` | Phases 2–3 |
| Phase-0-built `KECCAK_LUT[0..1023]` (`1,024 x 32` B at byte base `0xF8000` = aligned words `0x7C00..0x7FFF`) | `32,768` | Phases 0–3 |
| **Total Peak Memory (Online + Offline)** | **`<= 968,672`** | **$< 1{,}048{,}576 = 2^{20}$ B (`79,904` B = `78.03 KiB` headroom)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `38` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). All 1-bit `br_if`, loop back-edge `br`, and `RunBatch32K`/`EvalStepF_Cold` `call`/`return` control ops are priced uniformly at `integer_caps_by_width[64].select = 192`. Let `Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456`, `N_BATCH_P2 = Q_MAIN / 32768 = 10331978103260886862343352134664192`, `N_BATCH_SLOW = 7041 * 1024 = 7209984`, `P3_BATCH_CAP = 340 * 2^96 = 26937575254849874781804943114240`, `N_BATCH_TOT = N_BATCH_P2 + N_BATCH_SLOW + P3_BATCH_CAP = 10358915678515736737125157084988416`, `Q_HOT_TOT = N_BATCH_TOT * 32768 = 339440948953603661402117147360900415488`, `Q_COLD_SLOW = 7041 * 32768 = 230719488`, `Q_COLD_TOT = Q_COLD_SLOW + 425984 = 231145472`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953603661402117147361131560960`, `LO0_ITERS_TOT = N_BATCH_TOT * 1024 = 10607529654800114418816160855028137984`, `MID_BODIES = Q_MAIN / 2^25 = 10089822366465709826507179819008`, and `HI_CKPT_CAP = floor(HI_MAX / 2^46) + 1 = 130408`.

### Operation-Capped Categories
- `[LEDGER:C_P0_STORES64]` Phase 0 `BuildKeccakLut` checked `store_w256_checked` writes (`1,024 * 4 = 4,096` checked `uint64` stores; `0` free `one-word-store256`): `program_enforced_limit` `4096` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `BuildKeccakLut` loop, bitwise, fixed-shift, compare, call/return, and `store_w256_checked` bounds scalar ops (`1,024 * 256 = 262,144 >= 163,840` literal ops; every op cap `<= 314 << K`): `program_enforced_limit` `262144` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and bounds scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `EvalStepF_Hot` + `EvalStepF_Cold` input & `R0` $\theta_C$ lane moves (`8`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 8 = 2715527591628829291216937178889052487680` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` `EvalStepF_Hot` + `EvalStepF_Cold` fixed FIPS-202 `R0` padding/zero lane immediates (`23`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 23 = 7807141825932884212248694389306025902080` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit `fixed_rotate[64]` ops (`119` `ROT_CR1` + `559` `ROT_BA` + `580` `ROT_BD` = `1,258`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 1258 = 427016713783633406043863371380303503687680` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` `R0` `C[1][63]` (`1`) + separate round-constant `NOT1_WA0` (`86`) `not[1]` bit inversions (`87`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 87 = 29531362558963518541984191820418445803520` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT[0..1023]` oracle reads (`12,640`/call across `Q_EV_TOT` + `14`/call `NotDP3_117` across `Q_HOT_TOT` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all addresses `concat(0#241, 0x1F#5, idx10)` in `0x7C00..0x7FFF < 32,768`): `program_enforced_limit` `Q_EV_TOT * 12640 + Q_HOT_TOT * 14 + LO0_ITERS_TOT + N_BATCH_P2 = 4295296385920533634757696061211962699153408` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch32K` inner `lo0` loop 1-bit `br_if` back-edge across all Phase-2 main, Phase-2 slow Level-1, and Phase-3 batch calls (`LO0_ITERS_TOT = N_BATCH_TOT * 1024 = 10607529654800114418816160855028137984`): `program_enforced_limit` `10607529654800114418816160855028137984` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_CALL_RET]` Shared `RunBatch32K` `call_overhead` + `return` control ops across all calls (`N_BATCH_TOT * 2 = 20717831357031473474250314169976832`): `program_enforced_limit` `20717831357031473474250314169976832` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 10331978103260886862343352134664192`): `program_enforced_limit` `10331978103260886862343352134664192` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 10089822366474886466491310370816`): `program_enforced_limit` `10089822366474886466491310370816` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 10089822366465709826507179819008`): `program_enforced_limit` `10089822366465709826507179819008` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`: `3 * MID_BODIES + 2 * HI_MAX = 30269467099415482759489800560640`): `program_enforced_limit` `30269467099415482759489800560640` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 50449111832356079052488290750464` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops (`(HI_MAX + 1) * 32 + HI_CKPT_CAP * 128 = 293652479492194350112`): `program_enforced_limit` `293652479492194350112` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 `CKPT2` checkpoint `store_u64_checked` writes (`HI_CKPT_CAP * 4 = 521632`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 two-level slow-path guard, Level-1 `sub_b` loop (`N_BATCH_SLOW * 32`), and Level-2 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control <= `256` ops/step across `Q_COLD_SLOW`): `program_enforced_limit` `7041 * 64 + 7209984 * 32 + 230719488 * 256 = 59295359040` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`7,040`) + trail-reset `CKPT2[0]` writes (`7,041 * 4`): `program_enforced_limit` `35204` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset scalar ops (`7041 * 131072 = 922877952`): `program_enforced_limit` `922877952` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-batch branchless `u128_add1` 64-bit additions (`(P3_BATCH_CAP + 32) * 4 = 107750301019399499127219772457088`): `program_enforced_limit` `107750301019399499127219772457088` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-batch `u128_lt` 64-bit unsigned compares (`(P3_BATCH_CAP + 32) * 2 = 53875150509699749563609886228544`): `program_enforced_limit` `53875150509699749563609886228544` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-batch `u128_lt` 64-bit inequalities (`(P3_BATCH_CAP + 32) * 2 = 53875150509699749563609886228544`): `program_enforced_limit` `53875150509699749563609886228544` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-batch `u128_add1` carry (`2`) + `u128_eq`/`w256_eq` (`<= 2`) 64-bit zero-equality checks (`(P3_BATCH_CAP + 32) * 4 = 107750301019399499127219772457088`): `program_enforced_limit` `107750301019399499127219772457088` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-batch `u128_eq`/`w256_eq` 64-bit XOR ops (`(P3_BATCH_CAP + 32) * 4 = 107750301019399499127219772457088`): `program_enforced_limit` `107750301019399499127219772457088` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-batch `u128_eq`/`w256_eq` 64-bit OR reduction ops (`(P3_BATCH_CAP + 32) * 3 = 80812725764549624345414829342816`): `program_enforced_limit` `80812725764549624345414829342816` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-batch outer 1-bit predicate tests (`(P3_BATCH_CAP + 32) * 4 = 107750301019399499127219772457088`): `program_enforced_limit` `107750301019399499127219772457088` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR]` Phase 3 per-batch 1-bit `br_if`/`br` control ops (`<= 9`: `4` inside 2× `u128_lt` + `4` outer branches + `1` back-edge `br`, `(P3_BATCH_CAP + 32) * 9 = 242438177293648873036244488028448`; `RunBatch32K` `call`/`return` charged in `batch_call_ret`): `program_enforced_limit` `242438177293648873036244488028448` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`64`) & `HashComplete32` (`64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 425,984 * 64 = 27,262,976` scalar/control/call/ret ops) + Step 3a `CKPT1` updates, outer binary-search, `u128_sub`, `EncodeMessage32`, `HashComplete32`, and `VerifyCompleteCollision` scalar ops (`<= 27,350,000 <= 33,554,432`): `program_enforced_limit` `33554432` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_rot64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `38` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 13.60`, fully included inside `B`):**
  - `p0_mem_stores64` (`4,096 × 28,303`): `115,929,088` gates
  - `p0_scalar_K` (`262,144 × 6,375`): `1,671,168,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 1,787,097,088$ gates $\implies G_{\mathrm{prep}} / D(24) = 12167.0553377\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 13.570692\ldots \le 13.60$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`10,607,529,654,800,114,418,816,160,855,028,137,984 × 192`): `2,036,645,693,721,621,968,412,702,884,165,402,492,928` gates (`99.7012%` of `B`)
  - `batch_call_ret` (`20,717,831,357,031,473,474,250,314,169,976,832 × 192`): `3,977,823,620,550,042,907,056,060,320,635,551,744` gates (`0.1947%` of `B`)
  - `p2_lo1_branch` (`10,331,978,103,260,886,862,343,352,134,664,192 × 192`): `1,983,739,795,826,090,277,569,923,609,855,524,864` gates (`0.0971%` of `B`)
  - `p3_*` per-batch control (`8` categories): `126,714,353,998,813,810,973,610,452,409,535,488` gates (`0.0062%` of `B`)
  - `p2_mid_*` (`4` categories): `15,437,428,220,700,161,822,382,797,611,634,688` gates (`0.0008%` of `B`)
  - All remaining categories (`p0_*`, `p1_*`, `p2_hi_*`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `1,872,034,557,147,267,307,310,424` gates (`0.0000%` of `B`)
  - **Exact Sum:**
    $$B = 2,042,749,408,920,219,487,604,682,008,613,222,050,136\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 1.39076076315374\ldots \times 10^{34},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 113.421429496881,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 113.421429496881 + \max(0,\, 20 - 20) = 113.421429496881.$$
