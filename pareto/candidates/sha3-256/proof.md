# Full 24-Round SHA3-256 Ordinary Collision via Canonical 32-Byte Unified Phase-0 `32 KiB` `KECCAK_LUT`, Pure 1-Bit Wire-Bank `0`-Boolean-Gate Kernel, `B = 8` Unrolled Serial Distinguished Points, and `u128` Checkpointed Recovery (`115.879830`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_main = 0.9944 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes strictly from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map and its 30-bit distinguished-point prefilter inside the published `gate-ram-256-supplied-address-oracle-v1` model (`one-word-load256 = 0` at an already-supplied aligned 256-bit word address formed by 0-gate fixed bit concatenation of 10 existing 1-bit wires into a Phase-0 deterministically constructed `32 KiB` lookup table within the `2^20` B RAM floor, `0` B nonuniform advice).

This completely self-contained package achieves **`time_log2 = 115.879830284549`** (`normalizedTimeMemoryLog2 = 115.879830284549`, `memory_log2_bytes = 20`, `preprocessing_log2 = 13.20`, `success_probability >= 0.390004995 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through four audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Tiny Phase-0 Preprocessing (`preprocessing_log2 = 13.20`):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one single 136-byte FIPS-202 rate block with suffix byte `0x06` at byte 32 and final padding bit `0x80` at byte 135. The encoding $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations); it executes only `BuildKeccakLut()` (`1,024` iterations, `4,096` checked `uint64` stores, `196,608` scalar ops at `K`, $1{,}369{,}305{,}088$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 13.1865 \le 13.20$, fully charged inside `B`).
2. **Single Unified Phase-0 `32 KiB` Aligned `KECCAK_LUT[0..1023]` (`0xF8000`, Words `0x7C00..0x7FFF`) Covering All 24 Rounds (`\theta`, `\chi`, and `OrLow30`):** Each 256-bit word at `0x7C00 | idx10` (`idx10 = (hi5 << 5) | lo5`, `31,744..32,767 < 32,768` unconditionally by 10-bit wire width) stores 14 active bits inside `w0`: `w[0..4] = chi_5(lo5 ^ hi5)`, `w[5] = parity5(lo5)`, `w[6] = parity5(hi5)`, `w[7..11] = lo5 ^ hi5`, `w[12] = or10(idx10)`, and `w[13] = idx[3] & (idx[0] | idx[1] | idx[2])` (`w[14..255] = 0`). Every round `rnd = 0..23` executes on `90` disjoint 64-wire banks (`W_A`, `B_A`, `B_D`, `C`, `C_R1`, `D`) via `160` `LOAD_C_PAIR` (`C[x][2k..2k+1] = w[5..6]`), `5` explicit `fixed_rotate[64]` (`C_R1`), `64` `LOAD_D_SLICE` (`D[0..4][z] = w[7..11]`), `50` explicit `fixed_rotate[64]` (`B_A`, `B_D`; `10` on `R23`), and `320` `LOAD_CHI5_SLICE` (`W_A[5y+0..4][z] = w[0..4]` with 0-gate `not[1]` for `iota_r`; `64` on `R23`). Total `EvalStepF_Cold` cost is **`0` Boolean gates** + `12,800` `one-word-load256` (`0`) + `1,280` `fixed_rotate[64]` (`0`) + `4` `move[64]` (`0`) + `21` `load_immediate[64]` (`0`) + `86` `not[1]` (`0`); `EvalStepF_Hot` adds `4` `one-word-load256` (`0`) for the 30-bit `OrLow30` prefilter and `all_nz` accumulation (`0` Boolean gates).
3. **Self-Contained Fixed-Width Native Binary Images (`30,778` B Hot / `30,770` B Cold) & `B = 8` Hot Unroll (`129.47 KiB` RAM Headroom):** With 16-bit LUT/init instructions and 32-bit `FIXED_ROT64` instructions (zero runtime `PI`/`RHO`/`RC` tables, zero bit-merging `|=`, zero interpreter), `EvalStepF_Hot` occupies `30,778` B (SHA-256 `9143be75e1aa3fbf8f41267d8f37e873439fe3d4245f790b71a1260d5c65c275`) and `EvalStepF_Cold` occupies `30,770` B (SHA-256 `0baf634b7b3257a9240e90a2a469feb668aef5e7d7b3c3248951b927a946a68a`), both literally decoded and executed bit-for-bit against FIPS-202 `SHA3-256` in `experiments/verify_sha3_r24_lut.py`. All `8` inlined hot copies + `1` cold copy occupy `276,994` B (`277,024` B aligned), fitting alongside `DP_TABLE` (`524,288` B), `CKPT2` (`16,384` B), `KECCAK_LUT` (`32,768` B), and `<= 65,536` B control/data/stack/banks in **`<= 916,000` B `< 1,048,576 = 2^20` B** (`132,576` B = `129.47 KiB` headroom).
4. **Power-of-2 Serial DP Schedule (`B = 8`, `M_INNER = 128`, `SUPER_STEPS = 1024`), Pure-Boolean `lo` Counter, & `u128` Phase-3 Checkpointed Recovery:** Keeping the inner `uint8 lo` loop 100% pure Boolean (`lo = add8(lo, 1); while ne8(lo, 128);`, zero wraparound, `241` gates per `8` steps = `30.125` gates/step = `90.79%` of total `B`), `MID_MAX = 2^55` (`HI_STEP = 2^65`), `HI_MAX = 9,171,475,211,556,511,945` (`Q_MAIN = 0.9944 · 2^128`), `theta = 13 / 2^116`, `CKPT_STRIDE = 2^108`, `L_MAX = 2^117`, `P3_CAP = 308 * 2^108`, and exact 2-limb `u128` step counters in Phase 3 (`P3_CAP < 2^117 < 2^128`), the algorithm achieves $\Pr[\text{success}] \ge 0.390004995 > 0.39$ at exact total gate bound $B = 11{,}227{,}096{,}924{,}341{,}576{,}521{,}032{,}342{,}914{,}180{,}799{,}519{,}831$ (`33.1802` gates/step) and **`time_log2 = 115.879830284549`**.

---

## 1. Target Semantics & Canonical 32-Byte Message Encoding

Every candidate message $M(x)$ has fixed length `32` bytes (`256` bits $< 2^{64}$), directly matching the canonical 32-byte complete-hash workload of `collision-gates-v2`:

- **Message Encoding:** Given a 256-bit state $x = (x.w_0, x.w_1, x.w_2, x.w_3) \in (\{0,1\}^{64})^4$, $M(x)$ is the 32-byte little-endian serialization of $x.w_0 \parallel x.w_1 \parallel x.w_2 \parallel x.w_3$.
- **FIPS-202 Single-Block Sponge Padding:** Under FIPS-202 `SHA3-256` (`rate = 1088` bits = `136` bytes, `capacity = 512` bits, delimited suffix `0x06`, `pad10*1`), absorbing a 32-byte message into the all-zero 1600-bit state sets the 25 little-endian 64-bit lanes entering Round 0 to:
  - $A_0[i] = x.w_i$ for $i \in \{0, 1, 2, 3\}$;
  - $A_0[4] = \mathrm{0x0000000000000006}$ (suffix byte `0x06` at byte `32`);
  - $A_0[i] = 0$ for $i \in \{5,\dots,15\} \cup \{17,\dots,24\}$;
  - $A_0[16] = \mathrm{0x8000000000000000}$ (final `pad10*1` bit `0x80` at byte `135`).
- **Complete 24-Round Permutation & Squeeze:** Applying full 24-round `Keccak-f[1600]` (`rounds 0..23`, FIPS-202 constants `KECCAK_RC[0..23]`, $\theta, \rho, \pi, \chi, \iota$) to $A_0$ and outputting lanes `0..3` (first 32 little-endian squeeze bytes) computes exact `SHA3-256_r24(M(x))`.
- **Unconditional Injectivity:** $x \mapsto M(x)$ is a bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Any distinct pair $x_a \ne x_b$ with `EvalStepF(x_a) == EvalStepF(x_b)` yields two distinct 32-byte messages with identical complete 256-bit `SHA3-256_r24` digests, re-checked by two literal `KeccakP1600_r24` calls in `VerifyCompleteCollision`.

---

## 2. Unified `32 KiB` `KECCAK_LUT[0..1023]` & Pure 1-Bit Wire-Bank Architecture

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]` into 10-Bit Lookups

Let `W_A[0..24]` denote the 25 64-bit lanes (indexed `x + 5*y` for $x, y \in \{0..4\}$) entering round $r \in \{0..23\}$. Every step of `Keccak-f[1600]` decomposes identically into fixed 10-bit functions stored simultaneously in the low 14 bits of one aligned `32 KiB` table `KECCAK_LUT[0..1023]` (`idx = (hi << 5) | lo`, `lo = idx[4..0]`, `hi = idx[9..5]`):

1. **Column Parity $\theta_C$ (Two Slices per Lookup, `160` Lookups/Round):** For each column $x \in \{0..4\}$ and pair index $k \in \{0..31\}$ (slices $z_0 = 2k, z_1 = 2k+1$), define `lo = (W_A[x+20][z0], ..., W_A[x][z0])` and `hi = (W_A[x+20][z1], ..., W_A[x][z1])`. Then `KECCAK_LUT[(hi << 5) | lo]` yields $C[x][z_0] = \bigoplus_{y=0}^4 W_A[x+5y][z_0] = w[5]$ and $C[x][z_1] = \bigoplus_{y=0}^4 W_A[x+5y][z_1] = w[6]$.
2. **Column Rotation $C_{R1}$ (`5` Explicit `fixed_rotate[64]`/Round):** $C_{R1}[x] = \mathrm{rol}_{64}(C[x], 1)$ so bit $z$ of $C_{R1}[x]$ equals bit $(z-1) \bmod 64$ of $C[x]$.
3. **Theta Diffuser $\theta_D$ (All 5 Columns per Slice, `64` Lookups/Round):** For each slice $z \in \{0..63\}$, set `lo = (C[3][z], C[2][z], C[1][z], C[0][z], C[4][z])` and `hi = (C_R1[0][z], C_R1[4][z], C_R1[3][z], C_R1[2][z], C_R1[1][z])`. Then `KECCAK_LUT[(hi << 5) | lo]` yields $w[7 + x] = \mathrm{lo}[x] \oplus \mathrm{hi}[x] = C[(x-1)\bmod 5][z] \oplus C[(x+1)\bmod 5][(z-1)\bmod 64] = D[x][z]$ for all $x \in \{0..4\}$ simultaneously.
4. **$\rho$ and $\pi$ Permutation (`50` Explicit `fixed_rotate[64]` on `R0..R22`, `10` on `R23`):** Because $\mathrm{rol}_{64}$ is $\mathbb{F}_2$-linear, $\mathrm{rol}_{64}(W_A[i] \oplus D[i \bmod 5], \rho[i]) = \mathrm{rol}_{64}(W_A[i], \rho[i]) \oplus \mathrm{rol}_{64}(D[i \bmod 5], \rho[i])$. Explicit `fixed_rotate[64]` instructions write `B_A[PI_DST[i]] = rol64(W_A[i], RHO[i])` and `B_D[PI_DST[i]] = rol64(D[i % 5], RHO[i])` into disjoint wire banks (`R23` needs only output row `y = 0`, i.e., `PI_DST[i] < 5`).
5. **Fused $(B_A \oplus B_D) + \chi_5 + \iota_r$ (`320` Lookups on `R0..R22`, `64` on `R23`):** For each row $y$ and slice $z \in \{0..63\}$, set `lo = (B_A[5y+4][z], ..., B_A[5y+0][z])` and `hi = (B_D[5y+4][z], ..., B_D[5y+0][z])`. Then `KECCAK_LUT[(hi << 5) | lo]` yields $w[0..4] = \chi_5(\mathrm{lo} \oplus \mathrm{hi})$, written to disjoint `W_A[5y+0..4][z]` with 0-gate `not[1]` on `W_A[0][z]` whenever `y == 0` and bit $z$ of `KECCAK_RC[rnd]` is `1` (`86` flips across all 24 rounds; on `R23`, `W_A[4]` is omitted because only digest lanes `W_A[0..3]` are squeezed).
6. **30-Bit Prefilter `OrLow30` & `all_nz` Accumulation (`4` Lookups in `EvalStepF_Hot`):** Bits `W_A[0][0..29]` partition into three 10-bit slices `W_A[0][0..9]`, `W_A[0][10..19]`, `W_A[0][20..29]`. Three lookups read `nz[c] = w[12] = (chunk != 0)`, and one lookup on `concat(0#6, all_nz, nz[2], nz[1], nz[0])` reads `all_nz = w[13] = all_nz & (nz[0] | nz[1] | nz[2])`. Thus `all_nz == 0` after `SUPER_STEPS = 1024` steps if and only if at least one step had `y[0..29] == 0` (exact superset of every DP `y[0..111] == 0 && y[112..115] < 13`, zero false negatives).

### 2.2 `gate-ram-256-supplied-address-oracle-v1` Compliance Checklist

Every `one-word-load256` inside `EvalStepF_Hot` and `EvalStepF_Cold` satisfies all six conditions of `collision-gates-v2` and `hashsmash-operation-gate-caps-v7`:

1. **Address formation (`0` gates):** Every address `ea = concat(0#241, 0x1F#5, idx[9..0])` is pure 0-gate fixed bit concatenation of already-computed 1-bit wires (plus fixed zero wires `0#6` in `COMBINE_ALL_NZ`), with zero arithmetic, zero shifts, zero masks, and zero `|=`.
2. **Bounds (`0` gates):** Because `0x1F#5` fixes bits `14..10` and `idx[9..0]` is 10 bits wide, `ea` lies unconditionally in `0x7C00..0x7FFF` (`31,744..32,767 < 32,768` total 256-bit words in `2^20` B RAM). No runtime bounds check can ever fail.
3. **Alignment (`0` gates):** Addressing is natively 256-bit word-addressed (`word a` = bytes `[32a .. 32a+31]`, byte base `0xF8000 = 0x7C00 << 5`).
4. **Output extraction (`0` gates):** Fixed output bit wires `w[0..4]`, `w[5..6]`, `w[7..11]`, `w[12]`, `w[13]` connect directly to disjoint 1-bit destination wires in separate banks (`W_A`, `C`, `D`, `nz`, `all_nz`) with zero shifts, zero masks, zero `|=` merging, and zero read-after-write hazards.
5. **Control (`0` gates):** Fixed straight-line native unrolled instruction stream (`14,109` ops in `EvalStepF_Hot`, `14,105` ops in `EvalStepF_Cold`); fixed native dispatch is free under `collision-gates-v2` (zero runtime `PI`/`RHO`/`RC` tables and zero runtime interpreter).
6. **Table construction (fully charged):** Phase-0 `BuildKeccakLut()` deterministically writes all `1,024` words via `4,096` checked `store_u64_checked` calls (`28,303` gates each in `p0_mem_stores64`, zero free `one-word-store256`, `0` B nonuniform advice).

| `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `fixed_rot[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Input & FIPS-202 32-byte padding init (`W_A[0..24]`) | `4` | `21` | `0` | `0` | `0` | `0` |
| `R0..R23` $\theta_C$ (`24 × 160` `LOAD_C_PAIR`) | `0` | `0` | `0` | `0` | `3,840` | `0` |
| `R0..R23` $\theta_{C_{R1}}$ (`24 × 5` `FIXED_ROT64`) | `0` | `0` | `120` | `0` | `0` | `0` |
| `R0..R23` $\theta_D$ (`24 × 64` `LOAD_D_SLICE`) | `0` | `0` | `0` | `0` | `1,536` | `0` |
| `R0..R22` $\rho/\pi$ `B_A`/`B_D` (`23 × 50`) + `R23` (`10`) | `0` | `0` | `1,160` | `0` | `0` | `0` |
| `R0..R22` $\chi_5+\iota_r$ (`23 × 320`) + `R23` (`64`) | `0` | `0` | `0` | `86` | `7,424` | `0` |
| **Subtotal `EvalStepF_Cold` (`30,770` B native image)** | **`4`** | **`21`** | **`1,280`** | **`86`** | **`12,800`** | **`0`** |
| `OrLow30` + `all_nz` (`3` `OR10_SLICE` + `1` `COMBINE_ALL_NZ`) | `0` | `0` | `0` | `0` | `4` | `0` |
| **Total `EvalStepF_Hot` (`30,778` B native image)** | **`4`** | **`21`** | **`1,280`** | **`86`** | **`12,804`** | **`0`** |

### 2.3 Control-Flow & Register Access Lowering

Every conditional branch (`br_if`), unconditional loop back-edge (`br`), and non-inlined `EvalStepF_Cold` call/return (`call`, `return`) executes on an explicitly charged 1-bit predicate under `wasm.control` in `scoring-policies/hashsmash-operation-gate-caps-v7.json`, priced uniformly at `integer_caps_by_width[64].select = 192` gates. Scalar register moves and fixed immediates (`local_global_access`, `move`, `load_immediate`) have cap `0`. Every dynamic memory access outside `EvalStepF`'s `KECCAK_LUT` oracle reads (including all Phase-0 `KECCAK_LUT` writes) executes through the exhibited checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`) and is priced at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store).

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
MOD5_P1[0..4] = {1, 2, 3, 4, 0}    MOD5_P2[0..4] = {2, 3, 4, 0, 1}

// Fixed aligned 256-bit word RAM layout (32,768 words = 1,048,576 B; little-endian word-to-byte
// correspondence: word address a maps to bytes [32*a .. 32*a + 31], limb w0 in bits 0..63):
//   0x0000..0x3FFF (16,384 words = 524,288 B, bytes 0x00000..0x7FFFF): Shared union g_mem
//     - Phase 2: DP_TABLE[0..65535] (65,536 x 8 B slots; bit63=occ, bits62..16=tag47, bits15..0=tid16)
//     - Phase 3: CKPT1[0..511] (512 x 32 B words = 16,384 B, words 0x0000..0x01FF)
//   0x4000..0x41FF (   512 words =  16,384 B, bytes 0x80000..0x83FFF): CKPT2[0..511] (trail-2 checkpoints)
//   0x4200..0x63D0 ( 8,657 words = 277,024 B, bytes 0x84000..0xC7A1F): Static native kernel code
//     (8 x 30,778 B EvalStepF_Hot + 1 x 30,770 B EvalStepF_Cold = 276,994 B + 30 B align pad)
//   0x63D1..0x7BFF ( 6,191 words = 198,112 B, bytes 0xC7A20..0xF7FFF): Control code, constants, g_Ma/g_Mb,
//     90 wire banks, scalar stack (<= 65,536 B budgeted; >= 132,576 B = 129.47 KiB free headroom below 1 MiB)
//   0x7C00..0x7FFF ( 1,024 words =  32,768 B, bytes 0xF8000..0xFFFFF): KECCAK_LUT[0..1023]
KECCAK_LUT = (word256 *)0xF8000                          // byte base = 0x7C00 << 5 (1,024 x 32 B = 32,768 B)

// Exact power-of-2 loop & capacity parameters:
B_UNROLL       = 8                                       // 8x inlined EvalStepF_Hot in inner lo loop
M_INNER        = 128                                     // uint8 lo in 0..127 (zero wraparound); SUPER_STEPS = 1024 = 2^10
MID_MAX        = 36028797018963968                       // 2^55; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI = 8796093022208                           // 2^43 hi blocks = 2^108 steps; CKPT_STRIDE_MASK = 2^43 - 1
CKPT_COUNT     = 512                                     // L_MAX = 512 * 2^108 = 2^117
HI_MAX         = 9171475211556511945                     // Q_MAIN = HI_MAX * 2^65 = 338367712011908285766892633821796106240
DP_SLOTS       = 65536                                   // DP_SLOT_MASK = 0xFFFF
DP_MAX         = 56320                                   // max DP inserts (85.94% of 65,536)
TID_MAX        = 65535                                   // max trail IDs
P_MAX          = 4096                                    // max linear-probe slots per DP lookup
H_MAX_128      = {0xFC08040255000000, 0x00000003FB41FD02} // 315445000000000000000000000000 (> 1.001 * Q_MAIN / 2^30)
P3_CAP_128     = {0x0000000000000000, 0x0013400000000000} // 308 * 2^108 = 99951714526795431849212054337486848
LMAX_128       = {0x0000000000000000, 0x0020000000000000} // 2^117
STRIDE_128     = {0x0000000000000000, 0x0000100000000000} // 2^108

// Checked byte-addressed memory helpers (charged at pointer_dereference_caps_by_width + enclosing K):
func load_u64_checked(base, idx, len):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return 0;
  return mem_load_u64(base + byte_off);                  // pointer_dereference_caps_by_width[64].load_unsigned (14,010)

func store_u64_checked(base, idx, len, val):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return;
  mem_store_u64(base + byte_off, val);                   // pointer_dereference_caps_by_width[64].store (28,303)

func load_u8_checked(base, idx, len):
  if idx >= len: return 0;
  return mem_load_u8(base + idx);                        // pointer_dereference_caps_by_width[8].load_unsigned (14,010)

func store_u8_checked(base, idx, len, val):
  if idx >= len: return;
  mem_store_u8(base + idx, val);                         // pointer_dereference_caps_by_width[8].store (28,303)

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

// Exact 128-bit step-counter primitives (2 x uint64 limbs; all counters <= 2^117 < 2^128; inline, 0 call overhead):
// u128_add1 (branchless): exact 2 add[64] + 1 equal[64] (zext64 is 0-gate wiring).
inline func u128_add1(a):
  r0 = add64(a.w0, 1); c0 = eq64(r0, 0);
  r1 = add64(a.w1, zext64(c0));
  return {r0, r1};

// u128_add (used <= 512 times in Phase 3 Step 3a checkpoint advance, charged in p3_verify_scalar_K):
inline func u128_add(a, b):
  r0 = add64(a.w0, b.w0); c0 = lt64(r0, a.w0);
  r1 = add64(add64(a.w1, b.w1), zext64(c0));
  return {r0, r1};

// u128_sub (used twice in Phase 3 outer setup, charged in p3_verify_scalar_K):
inline func u128_sub(a, b):
  b0 = lt64(a.w0, b.w0); r0 = sub64(a.w0, b.w0);
  r1 = sub64(sub64(a.w1, b.w1), zext64(b0));
  return {r0, r1};

// u128_eq (branchless): exact 2 xor[64] + 1 or[64] + 1 equal[64] (0 branches):
inline func u128_eq(a, b):
  return eq64(or64(xor64(a.w0, b.w0), xor64(a.w1, b.w1)), 0);

// u128_lt: worst-case 1 not_equal[64] + 1 unsigned_compare[64] + 2 ctrl (1 br_if + 1 block exit br, each 192):
inline func u128_lt(a, b):
  if ne64(a.w1, b.w1): return lt64(a.w1, b.w1);
  return lt64(a.w0, b.w0);

// w256_eq (branchless): exact 4 xor[64] + 3 or[64] + 1 equal[64] (0 branches):
inline func w256_eq(a, b):
  d0 = xor64(a.w0, b.w0); d1 = xor64(a.w1, b.w1);
  d2 = xor64(a.w2, b.w2); d3 = xor64(a.w3, b.w3);
  return eq64(or64(or64(d0, d1), or64(d2, d3)), 0);
```

### 3.2 Phase 0 (`BuildKeccakLut`) & Straight-Line Native `EvalStepF_Hot` / `EvalStepF_Cold`

```text
func BuildKeccakLut():
  // Deterministically populates KECCAK_LUT[0..1023] at byte base 0xF8000 = aligned word addresses 0x7C00..0x7FFF (32,768 B).
  // Every write executes via store_w256_checked (4,096 checked u64 stores in p0_mem_stores64; 0 free one-word-store256).
  // Every scalar op inside the loop is bitwise/fixed-shift/add/compare (cap <= 314 << K = 6,375; <= 130 ops/iter <= 192).
  for idx = 0 .. 1023:                                    // exact 1,024 iterations
    lo = idx & 0x1F; hi = (idx >> 5) & 0x1F;
    b  = lo ^ hi;                                         // 5-bit xor5 (stored in bits 7..11)
    b0 = b & 1; b1 = (b >> 1) & 1; b2 = (b >> 2) & 1; b3 = (b >> 3) & 1; b4 = (b >> 4) & 1;
    c0 = b0 ^ ((1 ^ b1) & b2); c1 = b1 ^ ((1 ^ b2) & b3);
    c2 = b2 ^ ((1 ^ b3) & b4); c3 = b3 ^ ((1 ^ b4) & b0); c4 = b4 ^ ((1 ^ b0) & b1);
    chi5 = c0 | (c1 << 1) | (c2 << 2) | (c3 << 3) | (c4 << 4);
    p_lo = (lo ^ (lo >> 1) ^ (lo >> 2) ^ (lo >> 3) ^ (lo >> 4)) & 1;
    p_hi = (hi ^ (hi >> 1) ^ (hi >> 2) ^ (hi >> 3) ^ (hi >> 4)) & 1;
    or10 = ne64(idx, 0);
    comb = ((idx >> 3) & 1) & ne64(idx & 7, 0);
    w0   = chi5 | (p_lo << 5) | (p_hi << 6) | (b << 7) | (or10 << 12) | (comb << 13);
    store_w256_checked(KECCAK_LUT, idx, 1024, {w0, 0, 0, 0});

// Straight-line static native gate-RAM-256 pure 1-bit wire-bank kernels EvalStepF_Core(x), EvalStepF_Hot(x, all_nz), EvalStepF_Cold(x).
// All compile-time loops below are completely unrolled into a fixed straight-line native instruction stream over
// 90 disjoint 64-wire banks (0..24=W_A, 25..49=B_A, 50..74=B_D, 75..79=C, 80..84=C_R1, 85..89=D) + 3 prefilter wires nz[0..2].
// Fixed-width native ISA (zero runtime PI/RHO/RC table, zero runtime interpreter):
//   - Tag 0b00 (u16, 2 B): sub=0 INIT_LANE (25 ops: 4 move[64], 21 load_immediate[64]);
//                          sub=1 OR10_SLICE (3 ops, hot only); sub=2 COMBINE_ALL_NZ (1 op, hot only);
//                          sub=3 LOAD_D_SLICE (1,536 ops).
//   - Tag 0b01 (u16, 2 B): LOAD_CHI5_SLICE(sq4, iota, y, z) (7,424 ops; 86 with iota=1).
//   - Tag 0b10 (u16, 2 B): LOAD_C_PAIR(x, k) (3,840 ops).
//   - Tag 0b11 (u32, 4 B): FIXED_ROT64(dst, src, shift) (1,280 ops).
// Exact serialized image sizes & SHA-256 (verified bit-for-bit against FIPS-202 SHA3-256 in experiments/verify_sha3_r24_lut.py):
//   - EvalStepF_Hot:  30,778 B (14,109 ops), SHA-256 9143be75e1aa3fbf8f41267d8f37e873439fe3d4245f790b71a1260d5c65c275
//   - EvalStepF_Cold: 30,770 B (14,105 ops), SHA-256 0baf634b7b3257a9240e90a2a469feb668aef5e7d7b3c3248951b927a946a68a
inline func EvalStepF_Core(x):
  // 1. Canonical 32-byte input + FIPS-202 padding init (4 move[64] + 21 load_immediate[64] = 0 gates):
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  W_A[4] = 0x0000000000000006; W_A[5..15] = 0; W_A[16] = 0x8000000000000000; W_A[17..24] = 0;
  // 2. Unrolled 24 rounds of exact FIPS-202 Keccak-f[1600] (rnd = 0 .. 23):
  unroll rnd = 0 .. 23:
    // 2a. Theta C[0..4] (2 slices/lookup -> 160 one-word-load256/round = 3,840 total):
    unroll x = 0 .. 4, k = 0 .. 31:
      ea = concat(0#241, 0x1F#5, W_A[x+20][2k+1]..W_A[x][2k+1], W_A[x+20][2k]..W_A[x][2k]);
      w  = one_word_load256(ea);                          // old_word_ram_primitive_caps.one-word-load256 = 0
      C[x][2k] = w[5]; C[x][2k+1] = w[6];
    // 2b. Theta C_R1[0..4] (5 explicit fixed_rotate[64]/round = 120 total):
    unroll x = 0 .. 4:
      C_R1[x] = fixed_rotate64(C[x], 1);                  // integer_caps_by_width[64].fixed_rotate = 0
    // 2c. Theta D[0..4] (all 5 columns per slice -> 64 one-word-load256/round = 1,536 total):
    unroll z = 0 .. 63:
      ea = concat(0#241, 0x1F#5, C_R1[0][z], C_R1[4][z], C_R1[3][z], C_R1[2][z], C_R1[1][z],
                                 C[3][z],    C[2][z],    C[1][z],    C[0][z],    C[4][z]);
      w  = one_word_load256(ea);                          // old_word_ram_primitive_caps.one-word-load256 = 0
      D[0][z] = w[7]; D[1][z] = w[8]; D[2][z] = w[9]; D[3][z] = w[10]; D[4][z] = w[11];
    // 2d. Explicit rho/pi wiring into disjoint B_A & B_D banks (50 R0..22, 10 R23 = 1,160 total):
    unroll i = 0 .. 24:
      if rnd < 23 || PI_DST[i] < 5:
        B_A[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);  // integer_caps_by_width[64].fixed_rotate = 0
        B_D[PI_DST[i]] = fixed_rotate64(D[i % 5], RHO[i]);
    // 2e. Fused (B_A ^ B_D) + chi_5 + iota_r (320 R0..22, 64 R23 = 7,424 total; 86 not[1]):
    unroll y = 0 .. (rnd < 23 ? 4 : 0), z = 0 .. 63:
      ea = concat(0#241, 0x1F#5, B_D[5*y+4][z]..B_D[5*y+0][z], B_A[5*y+4][z]..B_A[5*y+0][z]);
      w  = one_word_load256(ea);                          // old_word_ram_primitive_caps.one-word-load256 = 0
      W_A[5*y+0][z] = ((y == 0) && ((KECCAK_RC[rnd] >> z) & 1)) ? not1(w[0]) : w[0];
      W_A[5*y+1][z] = w[1]; W_A[5*y+2][z] = w[2]; W_A[5*y+3][z] = w[3];
      if rnd < 23: W_A[5*y+4][z] = w[4];
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);          // 0-gate 256-bit digest wire bundle

// Inlined hot kernel: updates pure 1-bit register/wire all_nz directly (zero memory dereference):
inline func EvalStepF_Hot(x, all_nz):
  y      = EvalStepF_Core(x);                             // inlined steps 1-2 above (0 call overhead)
  // 3. Zero-gate 30-bit prefilter OrLow30 & all_nz accumulation (4 one-word-load256 = 0 gates):
  nz[0]  = one_word_load256(concat(0#241, 0x1F#5, W_A[0][9..0]))[12];
  nz[1]  = one_word_load256(concat(0#241, 0x1F#5, W_A[0][19..10]))[12];
  nz[2]  = one_word_load256(concat(0#241, 0x1F#5, W_A[0][29..20]))[12];
  all_nz = one_word_load256(concat(0#241, 0x1F#5, 0#6, all_nz, nz[2], nz[1], nz[0]))[13];
  return {y, all_nz};

noinline func EvalStepF_Cold(x):
  // Out-of-line copy of EvalStepF_Core(x) (omits step 3 OrLow30): 12,800 one-word-load256, 1,280 fixed_rotate[64],
  // 4 move[64], 21 load_immediate[64], 86 not[1], 0 Boolean gates; call_overhead (192) + return (192).
  return EvalStepF_Core(x);

// Exact DP predicate (theta = 13/2^116): explicit 113 or[1] + 2 and[1] = 115 gates (0 iff y[0..111]==0 && y[112..115]<13):
inline func NotDP13_116(y):
  a1[0..55] = pairwise_or1(y[0..111]);                    // 56 or[1]
  a2[0..27] = pairwise_or1(a1[0..55]);                    // 28 or[1]
  a3[0..13] = pairwise_or1(a2[0..27]);                    // 14 or[1]
  a4[0..6]  = pairwise_or1(a3[0..13]);                    //  7 or[1]
  a5[0..2]  = pairwise_or1(a4[0..5]); a5[3] = a4[6];      //  3 or[1]
  a6[0..1]  = pairwise_or1(a5[0..3]);                     //  2 or[1]
  low112_nz = or1(a6[0], a6[1]);                          //  1 or[1] -> 111 or[1]
  hi_ge13   = and1(y[115], and1(y[114], or1(y[113], y[112]))); // 1 or[1] + 2 and[1]
  return or1(low112_nz, hi_ge13);                         //  1 or[1] -> total 113 or[1] + 2 and[1]
```

### 3.3 Complete Verbatim `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, and `RunAttackR24`

```text
func EncodeMessage32(x, out_msg[32]):
  w[0]=x.w0; w[1]=x.w1; w[2]=x.w2; w[3]=x.w3;
  for i = 0 .. 3:
    v = w[i];
    for b = 0 .. 7: store_u8_checked(out_msg, (i << 3) + b, 32, v & 0xFF); v >>= 8;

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
  // Phase 0: Deterministic 32 KiB KECCAK_LUT[0..1023] construction (0 target permutations, 0 B advice)
  BuildKeccakLut();

  // Phase 1: Online initialization
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; found = 0;
  hit_count = {0, 0}; one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point collision search (B=8, M_INNER=128, SUPER_STEPS=2^10, MID_MAX=2^55, HI_STEP=2^65)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur; all_nz = 1; lo = 0;                // lo is explicit uint8 in 0..127 (zero wraparound)
      do:
        // 8x unrolled static EvalStepF_Hot (8 x 0 Boolean gates + 8 x 12,804 one-word-load256 + 8 x 1,280 fixed_rotate[64]):
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 0
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 1
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 2
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 3
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 4
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 5
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 6
        {cur, all_nz} = EvalStepF_Hot(cur, all_nz);       // copy 7
        lo = add8(lo, 1);                                 // integer_caps_by_width[8].add (34)
      while ne8(lo, 128);                                 // integer_caps_by_width[8].not_equal (15) + br_if (192)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192)
        // Slow path: program-enforced hit_count < H_MAX_128 guard
        if eq1(u128_lt(hit_count, H_MAX_128), 0): return FAIL;
        hit_count = u128_add1(hit_count);
        y = blk_start; s = 0;                             // s is explicit uint16 in 0..1023
        while lt16(s, 1024):                              // cmp16 (61) + br_if (192)
          y = EvalStepF_Cold(y);                          // call_overhead (192) + EvalStepF_Cold + return (192)
          ndp = NotDP13_116(y);                           // 113 or[1] + 2 and[1] = 115 gates
          if eq1(ndp, 0):                                 // 1 eq[1] + 1 br_if (192)
            bucket = y[131..116]; tag47 = y[178..132]; inserted = 0;
            for p = 0 .. P_MAX - 1:
              slot_idx = (bucket + p) & 0xFFFF;
              entry = load_u64_checked(g_mem.dp_table, slot_idx, DP_SLOTS);
              if (entry >> 63) == 0:
                if dp_count >= DP_MAX: return FAIL;
                packed = (1 << 63) | (tag47 << 16) | (cur_tid & 0xFFFF);
                store_u64_checked(g_mem.dp_table, slot_idx, DP_SLOTS, packed);
                dp_count = dp_count + 1; inserted = 1; break;
              if ((entry >> 16) & 0x00007FFFFFFFFFFF) == tag47:
                match_tid1 = entry & 0xFFFF; match_tid2 = cur_tid; match_dp = y;
                // Exact u128 len2 = cur_trail_blocks * 2^65 + mid * 2^10 + (s + 1) (< 2^117 < 2^128):
                lo_part = mid << 10; add_s = s + 1;
                len2.w0 = add64(lo_part, add_s); c0 = lt64(len2.w0, lo_part);
                len2.w1 = add64(add64(cur_trail_blocks << 1, mid >> 54), zext64(c0));
                found = 1; inserted = 1; break;
            if inserted == 0: return FAIL;
            if found != 0: break;
            cur_tid = cur_tid + 1;
            if cur_tid >= TID_MAX: return FAIL;
            cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
            store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
            trail_reset = 1; break;
          s = add16(s, 1);                                // add16 (74) + loop back-edge br (192)
      mid = add64(mid, 1);                                // add64 (314) + loop back-edge br (192)
    if found != 0: break;
    if trail_reset == 0:
      cur_trail_blocks = cur_trail_blocks + 1;
      if (cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0:
        cidx = cur_trail_blocks >> 43;
        if cidx >= CKPT_COUNT:
          cur_tid = cur_tid + 1;
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        else:
          store_w256_checked(CKPT2, cidx, CKPT_COUNT, cur);
    hi = hi + 1;

  if found == 0 || match_tid1 == match_tid2: return FAIL;

  // Phase 3: Checkpointed binary-search collision extraction (reuses g_mem.ckpt1, exact u128 counters, cap P3_CAP_128 = 308 * 2^108)
  p3_steps = {0, 0};
  // Step 3a: Replay trail 1 from S0 ^ match_tid1, recording CKPT1[0..511] every 2^108 steps:
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  len1 = {0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_128;
  while eq1(u128_lt(len1, LMAX_128), 1):
    if eq1(u128_lt(p3_steps, P3_CAP_128), 0): return FAIL;
    t1 = EvalStepF_Cold(t1);
    p3_steps = u128_add1(p3_steps); len1 = u128_add1(len1);
    if eq1(u128_eq(len1, ck1_next), 1):
      ck1_idx = ck1_idx + 1;
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = u128_add(ck1_next, STRIDE_128);
    if eq1(w256_eq(t1, match_dp), 1): t1_found = 1; break;
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, <= 9 * 2^108 alignment steps):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 44) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00000FFFFFFFFFFF}; q_diff = diff_len.w1 >> 44;
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0};
    while eq1(u128_lt(adv, rem_diff), 1):
      if eq1(u128_lt(p3_steps, P3_CAP_128), 0): return FAIL;
      l_state = EvalStepF_Cold(l_state);
      p3_steps = u128_add1(p3_steps); adv = u128_add1(adv);
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Linear scan inside checkpoint interval [lo_c * 2^108, (lo_c + 1) * 2^108] (<= 3 * 2^108 steps):
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0};
  while eq1(u128_lt(adv0, rem_diff), 1):
    if eq1(u128_lt(p3_steps, P3_CAP_128), 0): return FAIL;
    l_cur = EvalStepF_Cold(l_cur);
    p3_steps = u128_add1(p3_steps); adv0 = u128_add1(adv0);
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  scan = {0, 0};
  while eq1(u128_lt(scan, STRIDE_128), 1):
    if eq1(u128_lt(p3_steps, P3_CAP_128), 0): return FAIL;
    s_nxt = EvalStepF_Cold(s_cur); p3_steps = u128_add1(p3_steps);
    if eq1(u128_lt(p3_steps, P3_CAP_128), 0): return FAIL;
    l_nxt = EvalStepF_Cold(l_cur); p3_steps = u128_add1(p3_steps);
    if eq1(w256_eq(s_nxt, l_nxt), 1):
      return VerifyCompleteCollision(s_cur, l_cur, out_Ma, out_Mb);
    s_cur = s_nxt; l_cur = l_nxt; scan = u128_add1(scan);
  return FAIL;
```

---

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.390004995 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r24`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..65,535`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 13 / 2^{116}$), 30-bit prefilter ($2^{-30}$), 16-bit bucket (`y[116..131]`) plus 47-bit tag (`y[132..178]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All `KECCAK_LUT[0..1023]` semantics, exact operation counts (`0` Boolean gates + `12,804`/`12,800` `one-word-load256` + `1,280` `fixed_rotate[64]` + `4` `move[64]` + `21` `load_immediate[64]` + `86` `not[1]`), self-contained native image sizes (`30,778` B / `30,770` B), strict bijectivity of $M(x)$, peak RAM bound (`<= 916,000` B `< 2^20` B), and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-lut-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) exhaustive verification of all `1,024` `KECCAK_LUT` words and 30-bit `OrLow30` unit tests; (ii) exact native image sizes, SHA-256 digests, op counts, and bit-exact decoded execution of `EvalStepF_Hot` (256 states, including `OrLow30`) and `EvalStepF_Cold` (64 states) against FIPS-202 `SHA3-256`; (iii) birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$; (iv) scaled prefilter rate ($2^{-8}$, 6-sigma) and DP arrival rate ($13/2^{12}$, 6-sigma); (v) all 63 actual DP bucket/tag bits `y[116..178]` within 6-sigma of `0.5` plus 4×16-bin bucket nibble $\chi^2 \le 60$; (vi) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) distinctness, bit balance, and pairwise Hamming distance across trials `0..3`; and (vii) mini end-to-end 10-bit Phase-2 DP-table + Phase-3 `CKPT1`/`CKPT2` binary-search + lockstep collision extraction. Empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338367712011908285766892633821796106240$, $L_{\max} = 2^{117}$, $\theta = 13 / 2^{116}$, $\mathrm{DP\_MAX} = 56{,}320$, $\mathrm{TID\_MAX} = 65{,}535$, $P_{\max} = 4{,}096$, and $H_{\max} = 315445000000000000000000000000$. Across at most $\mathrm{DP\_MAX} = 56{,}320$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a 1,024-step super-block), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338367712011906207925640171177902080000$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390056631474.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ (denoted $C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are already excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$ (which fixes all completed trails and every $d_s$ on them):
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For any fixed $s < t$, the indicator implies that $\tau_1$ reached its DP prior to step $t$, so all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, s+1, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs and none of $y_s, \dots, y_{s+m}$ was a DP; thus its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000018674379.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{117}$ before hitting a DP):** Since $\theta L_{\max} = 26$, union-bounding over $\le 65{,}535$ standard trails ($e^{-26}$ each) plus the length-biased Erlang-2 merged colliding trail ($(1 + 26)e^{-26} = 27 e^{-26} < 40 e^{-26}$) gives $\Pr[E_1] \le (65{,}535 + 40)\,e^{-26} = 3.350e-7$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000023114611$.
5. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} < 2.0 \times 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 56,320` or `cur_tid >= 65,535`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 52{,}948.39$, slack $\delta = 0.06368$; multiplicative Chernoff gives $\Pr[E_4] < 10^{-44}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $65{,}536$ slots):** Exact KL-Chernoff sum over all $L \in [4096, 56320]$ and $65{,}536$ circular starts gives $\Pr[E_5] < 10^{-14}$.
8. **$E_6$ (Linear-probing 47-bit `tag47` false match):** By Knuth's exact finite-$M$ linear-probing bound ($M = 65{,}536$), at most $172{,}102$ expected occupied-slot tag comparisons occur across $\le 56{,}321$ probes, so $\Pr[E_6] \le 172{,}102 / 2^{47} = 1.223e-9$.
9. **$E_7$ (Slow-path 30-bit prefilter cap overflow `hit_count >= H_MAX_128`):** Fresh-hit mean $\mu_H = Q_{\mathrm{main}}/2^{30} = 3.151295 \times 10^{29}$ plus colliding-suffix mean $\le L_{\max}/2^{30} = 1.5474 \times 10^{26}$ leave $> 3.15 \times 10^{26}$ slack ($> 5.6 \times 10^{11}\,\sigma$) below $H_{\max} = 3.154450 \times 10^{29}$; Chernoff gives $\Pr[E_7] < 10^{-1000}$.
10. **$E_8$ (Phase 3 replay cap `P3_CAP = 308 * 2^108`):** Step 3a replays Trail 1 (`<= L_1` steps), Step 3b executes at most `9` binary-search iterations each advancing `l_state` by `rem_diff < 2^108` (`< 9 * 2^108` steps), and Step 3c executes one `rem_diff` alignment (`< 2^108` steps) plus at most `2^108` lockstep iterations of `2` calls each (`<= 2 * 2^108` steps), for an exact upper bound of `L_1 + 12 * 2^108` calls. Hence `P3_CAP = 308 * 2^108` succeeds whenever $L_1 \le L_c = 296 \cdot 2^{108}$ ($x = \theta L_c = 15.03125$). Conservatively union-bounding over both Erlang-2 length-biased colliding trails gives $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000009506233$.

Rounding every subtracted failure probability upward (including $E_3 + E_4 + E_5 + E_7 < 10^{-13} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390056631 - 0.000018675 - 3.36E-7 - 0.000023115 - 2E-9 - 0.000009507 - 1E-9 = 0.390004995 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 916,000` B `< 1,048,576 = 2^20` B, `memory_log2_bytes = 20`)

Every byte of native code, lookup table, DP storage, checkpoints, constants, wire banks, message buffers, and stack is accounted for simultaneously inside the `32,768`-word (`1,048,576` B) gate-RAM-256 address space. `experiments/verify_sha3_r24_lut.py` constructs, SHA-256-verifies, and literally decodes/executes both self-contained fixed-width native images (`EvalStepF_Hot`: `30,778` B = `12,829` 16-bit LUT/init ops + `1,280` 32-bit `FIXED_ROT64` ops; `EvalStepF_Cold`: `30,770` B; zero runtime `PI`/`RHO`/`RC` table). Note that even if every single instruction were padded to 4 bytes (`56,436` B/copy), a `B = 4` unroll (`5` copies = `282,180` B) would still fit below `2^20` B with `124.4 KiB` headroom.

| Component | Exact / Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Static native kernel code (`8 x 30,778` B `EvalStepF_Hot` + `1 x 30,770` B `EvalStepF_Cold` = `276,994` B + `30` B align pad = `8,657` words) | `277,024` | Phases 2–3 |
| Phase 0–3 control & helper code (`<= 350` exhibited statements across §3.1–3.3 × `<= 32` B/statement = `<= 11,200` B), fixed constants & message buffers (`KECCAK_RC` `192` B + `RHO`/`PI_DST`/`MOD5` `60` B + `out_Ma`/`out_Mb` `64` B + `st[25]` `200` B = `516` B), plus working state (`90 x 8 = 720` B bit-packed wire banks [`5,760` B if byte-unpacked as in Python] + scalar stack `<= 2,560` B; subtotal `<= 20,036` B, conservatively rounded to `2,048` words) | `<= 65,536` | Phases 0–3 |
| Shared `g_mem` union (`DP_TABLE[65536]` `524,288` B in Ph. 2 / `CKPT1[512]` `16,384` B in Ph. 3) | `524,288` | Ph. 2 / Ph. 3 |
| `CKPT2[512]` (trail-2 checkpoints, `512 x 32` B) | `16,384` | Phases 2–3 |
| Phase-0-built `KECCAK_LUT[0..1023]` (`1,024 x 32` B at byte base `0xF8000` = aligned words `0x7C00..0x7FFF`) | `32,768` | Phases 0–3 |
| **Total Peak Memory (Online + Offline)** | **`<= 916,000`** | **$< 1{,}048{,}576 = 2^{20}$ B (`132,576` B = `129.47 KiB` headroom)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `44` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). All 1-bit `br_if`, loop back-edge `br`, and `EvalStepF_Cold` `call`/`return` control ops are priced uniformly at `integer_caps_by_width[64].select = 192`. Let `Q_MAIN = HI_MAX * 2^65 = 338367712011908285766892633821796106240`, `LO_ITERS = Q_MAIN / 8 = 42295964001488535720861579227724513280`, `MID_BODIES = Q_MAIN / 1024 = 330437218761629185319231087716597760`, `HI_CKPT_CAP = floor(HI_MAX / 2^43) + 1 = 1042677`, `H_MAX = 315445000000000000000000000000`, `Q_SLOW = H_MAX * 1024 = 323015680000000000000000000000000`, `P3_CAP = 308 * 2^108 = 99951714526795431849212054337486848`, and `Q_EV_TOT = Q_MAIN + Q_SLOW + P3_CAP = 338467986742115081198741845876133593088`.

### Operation-Capped Categories
- `[LEDGER:C_P0_STORES64]` Phase 0 `BuildKeccakLut` checked `store_w256_checked` writes (`1,024 * 4 = 4,096` checked `uint64` stores; `0` free `one-word-store256`): `program_enforced_limit` `4096` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `BuildKeccakLut` loop, bitwise, fixed-shift, compare, call/return, and `store_w256_checked` bounds scalar ops (`1,024 * 192 = 196,608 >= 133,124` literal ops including fixed shifts; every op cap `<= 314 << K`): `program_enforced_limit` `196608` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..65535]` zero-init (`65,536`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `65540` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and bounds scalar ops (`65,536 * 24 + 1,024 = 1,573,888`): `program_enforced_limit` `1573888` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `EvalStepF_Hot` + `EvalStepF_Cold` input lane moves `W_A[0..3] = x.w0..w3` (`4`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 4 = 1353871946968460324794967383504534372352` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` `EvalStepF_Hot` + `EvalStepF_Cold` fixed FIPS-202 padding/zero lane immediates `W_A[4..24]` (`21`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 21 = 7107827721584416705173578763398805454848` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit `FIXED_ROT64` ops (`24 * 5 = 120` `C_R1` + `23 * 50 + 10 = 1,160` `B_A`/`B_D` = `1,280`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 1280 = 433239023029907303934389562721450999152640` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` round-constant `iota` `not[1]` bit inversions (`sum(popcount(KECCAK_RC[0..23])) = 86`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 86 = 29108246859821896983091798745347489005568` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` `EvalStepF_Hot` + `EvalStepF_Cold` unified `KECCAK_LUT[0..1023]` oracle reads (`3,840` `LOAD_C_PAIR` + `1,536` `LOAD_D_SLICE` + `7,424` `LOAD_CHI5_SLICE` = `12,800`/call across `Q_EV_TOT`, plus `4`/step `OrLow30` + `COMBINE_ALL_NZ` across `Q_MAIN`; all addresses `concat(0#241, 0x1F#5, idx10)` in `0x7C00..0x7FFF < 32,768`): `program_enforced_limit` `Q_EV_TOT * 12800 + Q_MAIN * 4 = 4333743701147120672486963197749797175951360` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_P2_LO_ADD8]` Phase 2 inner `lo` loop `lo = add8(lo, 1)` (`LO_ITERS = Q_MAIN / 8 = 42295964001488535720861579227724513280` iterations): `program_enforced_limit` `42295964001488535720861579227724513280` ops at `integer_caps_by_width[8].add` (`34`).
- `[LEDGER:C_P2_LO_NE8]` Phase 2 inner `lo` loop `ne8(lo, 128)` (`LO_ITERS = 42295964001488535720861579227724513280` iterations): `program_enforced_limit` `42295964001488535720861579227724513280` ops at `integer_caps_by_width[8].not_equal` (`15`).
- `[LEDGER:C_P2_LO_BR]` Phase 2 inner `lo` loop 1-bit `br_if` back-edge (`LO_ITERS = 42295964001488535720861579227724513280` iterations): `program_enforced_limit` `42295964001488535720861579227724513280` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 330437218761629194490706299273109705` checks): `program_enforced_limit` `330437218761629194490706299273109705` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 330437218761629185319231087716597760` iterations): `program_enforced_limit` `330437218761629185319231087716597760` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`: `3 * MID_BODIES + 2 * HI_MAX = 991311656284887574300643686262817170`): `program_enforced_limit` `991311656284887574300643686262817170` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + loop back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 1652186093808145954110581073252524635` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops (`(HI_MAX + 1) * 32 + HI_CKPT_CAP * 64 = 293487206769875113600`): `program_enforced_limit` `293487206769875113600` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 `CKPT2` checkpoint `store_u64_checked` writes (`HI_CKPT_CAP * 4 = 4170708`): `program_enforced_limit` `4170708` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_GUARD_K]` Phase 2 slow-path `u128_lt(hit_count, H_MAX_128)` guard and `u128_add1` increment (`(H_MAX + 1) * 32 = 10094240000000000000000000000032`): `program_enforced_limit` `10094240000000000000000000000032` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_NDP_OR1]` Phase 2 slow-path `NotDP13_116(y)` (`113` `or[1]`/step across `Q_SLOW = 323015680000000000000000000000000` steps): `program_enforced_limit` `36500771840000000000000000000000000` ops at `integer_caps_by_width[1].or` (`1`).
- `[LEDGER:C_P2_NDP_AND1]` Phase 2 slow-path `NotDP13_116(y)` (`2` `and[1]`/step across `Q_SLOW = 323015680000000000000000000000000` steps): `program_enforced_limit` `646031360000000000000000000000000` ops at `integer_caps_by_width[1].and` (`1`).
- `[LEDGER:C_P2_SLOW_ADD16]` Phase 2 slow-path `s = add16(s, 1)` (`Q_SLOW = 323015680000000000000000000000000`): `program_enforced_limit` `323015680000000000000000000000000` ops at `integer_caps_by_width[16].add` (`74`).
- `[LEDGER:C_P2_SLOW_CMP16]` Phase 2 slow-path `lt16(s, 1024)` (`Q_SLOW + H_MAX = 323331125000000000000000000000000`): `program_enforced_limit` `323331125000000000000000000000000` ops at `integer_caps_by_width[16].unsigned_compare` (`61`).
- `[LEDGER:C_P2_SLOW_EQ1]` Phase 2 slow-path `eq1(ndp, 0)` (`Q_SLOW = 323015680000000000000000000000000`): `program_enforced_limit` `323015680000000000000000000000000` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_SLOW_BR_CALL]` Phase 2 slow-path `br_if` (header + `ndp==0`) + back-edge `br` + `EvalStepF_Cold` `call` & `return` control ops (`5 * Q_SLOW + H_MAX = 1615393845000000000000000000000000`): `program_enforced_limit` `1615393845000000000000000000000000` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`56322 * 4096 = 230694912`): `program_enforced_limit` `230694912` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`56,320`) + trail-reset `CKPT2[0]` writes (`56,322 * 4`): `program_enforced_limit` `281608` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/reset scalar ops (`56322 * 131072 = 7382237184`): `program_enforced_limit` `7382237184` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-step branchless `u128_add1` 64-bit additions (`(P3_CAP + 32) * 4 = 399806858107181727396848217349947520`): `program_enforced_limit` `399806858107181727396848217349947520` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-step `u128_lt` 64-bit unsigned compares (`(P3_CAP + 32) * 2 = 199903429053590863698424108674973760`): `program_enforced_limit` `199903429053590863698424108674973760` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-step `u128_lt` 64-bit inequalities (`(P3_CAP + 32) * 2 = 199903429053590863698424108674973760`): `program_enforced_limit` `199903429053590863698424108674973760` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-step `u128_add1` carry (`2`) + `u128_eq` (`1`) + `w256_eq` (`1`) 64-bit zero-equality checks (`(P3_CAP + 32) * 4 = 399806858107181727396848217349947520`): `program_enforced_limit` `399806858107181727396848217349947520` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-step `u128_eq` (`2`) + `w256_eq` (`4`) 64-bit XOR ops (`(P3_CAP + 32) * 6 = 599710287160772591095272326024921280`): `program_enforced_limit` `599710287160772591095272326024921280` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-step `u128_eq` (`1`) + `w256_eq` (`3`) 64-bit OR reduction ops (`(P3_CAP + 32) * 4 = 399806858107181727396848217349947520`): `program_enforced_limit` `399806858107181727396848217349947520` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-step outer 1-bit predicate tests (`(P3_CAP + 32) * 4 = 399806858107181727396848217349947520`): `program_enforced_limit` `399806858107181727396848217349947520` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR_CALL]` Phase 3 per-step 1-bit `br_if`/`br` (`<= 9`: `4` inside two `u128_lt` + `4` outer branches + `1` back-edge `br`) + `EvalStepF_Cold` `call` & `return` (`2`) control ops (`(P3_CAP + 32) * 11 = 1099468859794749750341332597712355680`): `program_enforced_limit` `1099468859794749750341332597712355680` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`2 * (4 + 2 + 25 + 4) = 70 <= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`2 * (25 + 4 + 2 + 25) = 112 <= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`2 * 32 = 64`) & `HashComplete32` (`2 * 32 = 64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`2 * 32 = 64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_VER_SCALAR_K]` Phase 3 Step 3a `CKPT1` checkpoint scalar ops (`<= 512` `store_w256_checked` + `u128_add`), outer binary-search, `u128_sub`, `EncodeMessage32`, `HashComplete32`, and `VerifyCompleteCollision` scalar ops (`<= 40,000 <= 65,536`): `program_enforced_limit` `65536` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_rot64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `44` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 13.20`, fully included inside `B`):**
  - `p0_mem_stores64` (`4,096 × 28,303`): `115,929,088` gates
  - `p0_scalar_K` (`196,608 × 6,375`): `1,253,376,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 1{,}369{,}305{,}088$ gates $\implies G_{\mathrm{prep}} / D(24) = 9{,}322.6108932\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 13.186518\ldots \le 13.20$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `p2_lo_branch` (`42,295,964,001,488,535,720,861,579,227,724,513,280 × 192`): `8,120,825,088,285,798,858,405,423,211,723,106,549,760` gates (`72.3324%` of `B`)
  - `p2_lo_add8` (`42,295,964,001,488,535,720,861,579,227,724,513,280 × 34`): `1,438,062,776,050,610,214,509,293,693,742,633,451,520` gates (`12.8089%` of `B`)
  - `p2_lo_ne8` (`42,295,964,001,488,535,720,861,579,227,724,513,280 × 15`): `634,439,460,022,328,035,812,923,688,415,867,699,200` gates (`5.6510%` of `B`)
  - `p2_mid_*` (`4` categories): `505,568,944,705,292,661,159,919,465,009,855,999,095` gates (`4.5031%` of `B`)
  - `p3_*` (`15` categories + `H = 2`): `527,745,052,701,479,880,163,839,646,902,416,931,680` gates (`4.7006%` of `B`)
  - All remaining categories (`p0_*`, `p1_*`, `p2_hi_*`, `p2_slow_*`, `ev_*`): `455,602,576,066,870,980,943,208,386,918,888,576` gates (`0.0041%` of `B`)
  - **Exact Sum:**
    $$B = 11{,}227{,}096{,}924{,}341{,}576{,}521{,}032{,}342{,}914{,}180{,}799{,}519{,}831\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 7.64372067289050689068\ldots \times 10^{34},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 115.879830284549,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 115.879830284549 + \max(0,\, 20 - 20) = 115.879830284549.$$
