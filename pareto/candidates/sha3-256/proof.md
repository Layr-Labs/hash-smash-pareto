# Full 24-Round SHA3-256 Ordinary Collision via Round-Boundary Fused `CHI_IOTA_THETA`, 143-Bit Phase-0 `32 GiB` `KECCAK_LUT30`, 2-Byte General `ROT_B_WA`, Prefix-Free Native ISA (`2,857` B), Phase-0 `BuildCodeImages()` Materialization, `lo0_start`-Parameterized `RunBatch512G` (`B = 2^{29}`), and 4-Level Batched `u128` Recovery (`109.945040`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes strictly from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map, its exact distinguished-point predicate `NotDP3_117`, and its 10-bit inner loop counters (`lo0`, `lo1`) inside the published `gate-ram-256-supplied-address-oracle-v1` model (`one-word-load256 = 0` and `one-word-store256 = 0` at an already-supplied aligned 256-bit word address formed by 0-gate fixed bit concatenation of a constant 6-bit base prefix `101101` with at most 30 existing 1-bit wires into a Phase-0 deterministically constructed `32 GiB` lookup table), while **deterministically constructing and charging all native code images (`EvalStepF_Cold`, `EvalStepF_Hot`, `TILE32`, `RunSub512K`, and `RunBatch512G`) in Phase 0 `BuildCodeImages()`** from `O(1)` FIPS-202 specification constants (`0` B nonuniform advice; all code and LUT strictly read-only/execute-only in Phases 1–3), keeping every conditional branch, loop back-edge, and function call/return charged at the published Wasm 64-bit control cap (`192` gates, strictly valid over our `1.4375 TiB < 2^{41} << 2^{63}` B address space), every low-memory (`< 1 MiB << 2 GiB` signed `i32`) byte/word pointer access charged at `pointer_dereference_caps_by_width` (`14,010`/`28,303`), and every byte of materialized code, tables, alignment padding, and working state charged in `memory_log2_bytes`.

This completely self-contained package achieves **`time_log2 = 89.421440477341`** and **`memory_log2_bytes = 40.5236`** (**`normalizedTimeMemoryLog2 = 109.945040477341`**, `preprocessing_log2 = 37.2`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through six audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Complete Phase-0 Deterministic Setup (`BuildKeccakLut30()` + `BuildCodeImages()`, `preprocessing_log2 = 37.2`, `0` B Advice):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one single 136-byte FIPS-202 rate block with suffix byte `0x06` at byte 32 and final `pad10*1` bit `0x80` at byte 135. The encoding $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations) and executes two complete, deterministic, bounds-guarded builders before Phase 1 begins:
   - `BuildKeccakLut30()`: writes all `2^{30} = 1,073,741,824` aligned 256-bit words of `KECCAK_LUT30` at word addresses `45 * 2^{30} + idx` (`1,073,741,824` `one-word-store256 = 0`, `549,755,814,912` scalar ops at `K = 6,375`).
   - `BuildCodeImages()`: deterministically emits `EvalStepF_Cold` (`2,870` B active incl. 4 return `MOV64` + `RET`, plus `5 × NOP` = `2,880` B) and `EvalStepF_Hot` (`2,857` B + `23` B unused pad = `2,880` B) from the `O(1)` FIPS-202 constants `KECCAK_RC[0..23]`, `RHO[0..24]`, `PI_DST[0..24]` with zero multiplication/division (`48` `load_u64_checked`, `2,320` `load_u8_checked`, `5,760` `store_u8_checked`), packs `32` consecutive copies of `EvalStepF_Hot` into the exact `256`-bit-word-aligned tile `TILE32` (`32 × 2,857 = 91,424` B = `2,857` words in low RAM `< 1 MiB`; `91,424` `load_u8_checked`, `91,424` `store_u8_checked`), and materializes all `46,809,090` aligned 256-bit words of `RunSub512K` and all `47,932,506,114` aligned 256-bit words of `RunBatch512G` (including their `4` literal 256-bit prologue/epilogue words formed from `16` inline 64-bit immediates) via explicit `add64` address calculation, explicit `lt64` bounds guards, `47,979,315,200` `one-word-load256`, `47,979,315,204` `one-word-store256`, and `3,071,221,956,864` scalar ops at `K = 6,375`. Total Phase-0 work is $G_{\mathrm{prep}} = 23,083,737,359,696,672$ gates ($\log_2(G_{\mathrm{prep}}/146{,}880) = 37.193448 \le 37.2$, fully included inside `B`). Phase 0 witnesses uniform construction (`0` B nonuniform advice) of a static execute-only binary image whose full `1.4375 TiB` size is charged in `memory_log2_bytes`.
2. **Round-Boundary Algebraic Re-Association (`CHI_IOTA_THETA` for `rc in {0, 1}`) & Unified 143-Bit Phase-0 `32 GiB` `KECCAK_LUT30[0..2^{30}-1]` (Word Base `45 * 2^{30}`):** Re-associating the 24-round Keccak-f[1600] composition $((\chi \circ \iota) \circ (\rho \circ \pi) \circ \theta)^{24}$ into $\theta_0 \to (\rho \circ \pi)_0 \to [(\theta_{r+1} \circ \iota_r \circ \chi_r) \to (\rho \circ \pi)_{r+1}]_{r=0..22} \to (\iota_{23} \circ \chi_{23})$ exploits the fact that $\chi_r$ and $\iota_r$ are 100% slice-local while $\theta_{r+1}$ is slice-sequential with 5-bit parity carry `C_PREV[0..4]`:
   - In each of the `23` transitions `r = 0..22`, `1` `CIT_INIT_C63(rc_63)` lookup on `concat(0#5, slice25(B, 63))` computes `C_PREV[0..4] = C_{r+1}[0..4][63]`, and `64` sequential `CIT_SLICE(z=0..63, rc_z)` lookups each take `idx = concat(C_PREV[4..0], slice25(B, z))` (`30` bits) and atomically output `(A'_{r+1}[0..24][z], C_{r+1}[0..4][z])` (`w0[0..29]` when `rc_z = 0`, `w0[30..59]` when `rc_z = 1`, linked by the exact 1-XOR algebraic identity `cit_rc1 = cit_rc0 ^ 0x02210843`). This **deletes all `1,242` `CHI5_6`/`CHI5_TAIL` ops and all `82` `NOT1_WA0` ops across `R0..R22`** (`1,324` ops deleted!), leaving just `65` `one-word-load256` per round boundary (`1,495` total) with zero `RC` table in the decoder and zero fused `not[1]`.
   - Round 0 computes $\theta_0$ in-place on `W_A[0..3]` via `1` explicit 10-byte `LOAD_IMM64(C4, 0x06)`, `13` `D_5` (`w1[0..24]`), `20` `AD_15` (`w1[25..39]`), `2` `MOV64`, `5` `NOT1_ANY`, and `25` explicit `ROT_B`. Round 23 computes only output row `y = 0` via `10` `CHI5_6` + `1` `CHI5_Y0_TAIL` (`w2[0..29]`) and `4` separate `NOT1_WA0` ops.
   - Exact zero-false-positive `NotDP3_117` (`theta = 3 / 2^{117}`) takes **`5` 1-byte lookups** (`4` `DP_OR30` + `1` `DP_COMB7`, `w1[40..41]`), and the 10-bit loop counters `lo0`, `lo1` advance via `1` `one-word-load256` (`w1[42..52]`, `0` Boolean gates), keeping each inner loop back-edge at `1` Wasm `br_if` (`192` gates).
   - Total `EvalStepF_Hot` cost is **`0` Boolean gates** + `1,544` `one-word-load256` (`0`) + `580` explicit `fixed_rotate[64]` (`0`) + `9` separate `not[1]` (`0`) + `2` `move[64]` (`0`) + `1` `load_immediate[64]` (`0`) = **`2,136` total primitive ops** (down from `3,460` at unfused `k = 30` and `7,285` at `k = 20`).
3. **Byte-Aligned Stateless Prefix-Free Native ISA with 2-Byte General `ROT_B_WA` (`2,857` B Hot / `2,870` B Cold) & `B = 2^{29}` Unroll (`1.4375 TiB << 2^{63}` B Signed `i64` PC):** Packing all `25 × 25 × 64 = 40,000` general `B[dst] = rol64(W_A[src], sh)` instructions (`0x0000..0x9C3F`, `code = (dst * 25 + src) * 64 + sh`, zero hardcoded `PI`/`RHO` in decoder) into `2` bytes instead of `3` bytes leaves `99` 1-byte opcodes (`0x9D..0xFF`: `64` `CIT_SLICE_RC0`, `2` `CIT_INIT_C63`, `13` `D_5`, `11` R23 `CHI5_Y0`, `5` `DP_LUT`, `4` escapes `0xFC..0xFF`) and `192` 2-byte sub-opcodes under `0x9C 0x40..0xFF` (`64` `CIT_SLICE_RC1`, `64` `NOT1_WA0`, `20` `AD_15`, plus `0x9C 0xD4..0xD7` for `NOP`, `RET`, `LUT_LO0`, and 10-byte `BR_IF_REL64`). `EvalStepF_Hot` occupies **`2,857` B** (`2,136` ops, `1.338` B/op, SHA-256 `ca25c429971e786e2302c4508a5b8602af73e3b112510ee53ba6bb4451da0e32`) and `EvalStepF_Cold` occupies **`2,870` B** active (`2,140` ops including `4` entry + `4` return `MOV64` and `RET`, SHA-256 `ff8eb716f3b165d5ccb17c31f6615bec7f51b891ea2bf8be5963134e2f7c6c37`, padded with `5 × NOP` to `2,880` B = `90` words, SHA-256 `64a866d1009c56a2d8d5f98c3cb38a038eeaf13da9e873345c9fa5299ab023c6`), both literally emitted, decoded, and executed bit-for-bit against FIPS-202 `SHA3-256` inside `experiments/verify_sha3_r24_lut.py` alongside the `4` decoded 256-bit prologue/epilogue words. Contiguous flat RAM placement of low data + `EvalStepF_Cold` + `EvalStepF_Hot` template + `TILE32` (`[0, 1 MiB)`), `RunSub512K` (`1.395 GiB`), `RunBatch512G` (`1,428.50 GiB`), `10.104 GiB` alignment pad (`0.69%`), and `KECCAK_LUT30` (`32.00 GiB` at `[1,440 GiB, 1,472 GiB)`) gives peak flat RAM **`<= 1,580,547,964,928` B (`1,472.00 GiB = 1.4375 TiB < 2^{40.5236} = 1,580,589,644,609.3` B `<< 2^{63}` B signed `i64` PC, `38%` less RAM than unfused `k = 30`, `0` B advice)**.
4. **Exact Zero-False-Positive 4-Level Phase-2 Narrowing & `lo0_start`-Parameterized `RunBatch512G` (`SUPER_STEPS = 2^{49}`, `MID_MAX = 2^{16}`, `HI_STEP = 2^{65}`):** Passing `lo0_start` (`0` for `1,024` iterations = `2^{39}` steps, `1023` for `1` iteration = `2^{29}` steps) to `RunBatch512G` plus a single compact `RunSub512K` (`2^{19}` steps, `0.098%` extra code RAM) narrows any genuine DP (`slow_hits < SLOW_CAP = 7,041`) across 4 levels (`2^{49} -> 2^{39} -> 2^{29} -> 2^{19} -> 1`) in at most `524,288` `EvalStepF_Cold` calls (`< 10^{-15}` of `B`), while preserving `HI_STEP = 2^{65}` identically.
5. **Shared `RunBatch512G` / `RunSub512K` 4-Level Batched `u128` Phase-3 Checkpointed Recovery (`0.27%` of `B`):** Phase 3 Steps 3a (`CKPT1[0..511]` at stride `2^{111} = 2^{72} * 2^{39}`), 3b (`<= 9`-probe binary search), and 3c (alignment + 4-level `2^{39} -> 2^{29} -> 2^{19} -> 1` batched lockstep rewind) enforce hard caps `P3_BATCH_CAP = 340 * 2^{72}`, `P3_SINGLE_CAP = 13,312`, `P3_SUB_CAP = 13,312`, and `P3_COLD_CAP = 6,815,744`.
6. **Complete Disjoint 45-Category + `H = 2` Gate Ledger:** With `HI_MAX = 9,176,639,984,130,551,808` (`Q_MAIN = 0.994933 · 2^{128}`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 121,758,279,591,741,114,735,065,828,913,632$ (`3.59e-7` gates/evaluated step), **`time_log2 = 89.421440477341`**, **`memory_log2_bytes = 40.5236`**, and **`normalizedTimeMemoryLog2 = 109.945040477341`**.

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

## 2. Round-Boundary Fused `CHI_IOTA_THETA`, 143-Bit `32 GiB` `KECCAK_LUT30`, and 2-Byte `ROT_B_WA` Wire-Bank ISA

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]`, Exact `NotDP3_117`, and 10-Bit Loop Counters

Let the `56` disjoint 64-wire banks be `W_A[0..24]` (banks `0..24`), `B[0..24]` (banks `25..49`), `D[0..4]` (banks `50..54`), and `C4` (bank `55`, used only in Round 0), plus a `5`-wire sequential parity register `C_PREV[0..4]`, `4` 1-bit DP wires `nz[0..3]`, `1`-bit `all_nz`, and `10`-bit wire registers `lo0[9..0]` and `lo1[9..0]`. Every linear, nonlinear, round-constant, DP-predicate, and 10-bit loop-counter transition inside the hot loop decomposes into 30-bit (or narrower zero-padded) functions packed simultaneously into `143` active bits (`w0[0..59]`, `w1[0..52]`, and `w2[0..29]`, with `w0[60..63] = w1[53..63] = w2[30..63] = w3 = 0`) of one aligned `32 GiB` table `KECCAK_LUT30[0..1,073,741,823]` placed at 256-bit word addresses `45 * 2^{30} .. 46 * 2^{30} - 1` (`concat(0#220, 101101#6, idx[29..0])`, byte addresses `[1,440 GiB, 1,472 GiB)`):

1. **Round-0 Constant Propagation ($\theta_0 \to (\rho \circ \pi)_0$, In-Place on `W_A[0..3]`):** Entering Round 0 inside `EvalStepF_Hot`, `W_A[0..3]` already holds `x.w0..3` (loaded once on entry to `RunBatch512G`/`RunSub512K`, `0` entry moves per step; `EvalStepF_Cold` loads `W_A[0..3] = x.w0..3` via `4` `MOV64`). Because `A_0[5..15] = A_0[17..24] = 0`, `A_0[4] = 0x06`, and `A_0[16] = 1 << 63`:
   - `C4 = 0x0000000000000006` (`1` explicit 10-byte `LOAD_IMM64`) and `W_A[1][63] = not1(W_A[1][63])` (`1` `NOT1_ANY`) make `(W_A[0], W_A[1], W_A[2], W_A[3], C4)` equal exact `C_0[0..4]`.
   - `13` `D_5(g=0..12)` lookups read `6` consecutive 5-bit slices of `(W_A[0..3], C4)` (`30` bits) and write `5` slices of `D[0..4][5g..5g+4] = w1[0..24]` (`g = 12` writes `4` slices `z = 60..63` from `w1[0..19]`).
   - `W_A[1][63] = not1(W_A[1][63])` (`1` `NOT1_ANY`) restores `W_A[1]` to `x.w1`.
   - `20` `AD_15(lane=0..3, c=0..4)` lookups compute `W_A[lane] ^= D[lane]` in `15`-bit chunks (`w1[25..39]`, `c = 4` writes `4` bits `z = 60..63` from `w1[25..28]`).
   - `W_A[4] = D[4]` with bits `1, 2` inverted (`1` `MOV64` + `2` `NOT1_ANY`); `W_A[16] = D[1]` with bit `63` inverted (`1` `MOV64` + `1` `NOT1_ANY`); the `19` zero lanes satisfy `A'_0[i] = D[i % 5]` directly so their `ROT_B_D` ops read `D[i % 5]`.
   - `25` explicit rotations (`6` 2-byte `ROT_B_WA` + `19` 3-byte `ROT_B_D`) compute `B_0[0..24] = (\rho \circ \pi)_0(A'_0)`.
2. **Round-Boundary Fused `CHI_IOTA_THETA` (`23` Transitions `r = 0..22`, `65` Ops/Transition = `1,495` Lookups Total):** Re-associating `Keccak-f[1600]` across rounds `r = 0..22` composes the slice-local nonlinear map $\chi_r$, the round-constant XOR $\iota_r$ (`a[0] ^= rc_z` where `rc_z = (KECCAK_RC[r] >> z) & 1 in {0, 1}`), and the slice-sequential linear map $\theta_{r+1}$ into one 30-bit-input, 30-bit-output transition `CIT(B[0..24][z], C_PREV[0..4]; rc_z) -> (W_A[0..24][z], C_PREV[0..4])`:
   - **Algebraic Proof of the Exact 1-XOR `rc = 1` Identity:** Let $a_0[0..24] = \chi(b[0..24])$, $c_0[x] = \bigoplus_{y=0}^{4} a_0[x + 5y]$, and $d_0[x] = c_0[(x-1)\bmod 5] \oplus cp[(x+1)\bmod 5]$. Flipping $a[0] = a_0[0] \oplus 1$ (for `rc = 1`) flips **only** $c[0] = c_0[0] \oplus 1$, which flips **only** $d[1] = d_0[1] \oplus 1$ across all 5 rows $y \in \{0..4\}$ (output lanes $1, 6, 11, 16, 21$). Hence toggling `rc` from `0` to `1` XORs the 30-bit output `(a'[0..24], c[0..4])` by the exact constant mask $2^0 + (2^1 + 2^6 + 2^{11} + 2^{16} + 2^{21}) + 2^{25} = \mathrm{0x02210843}$. Both `rc = 0` (`w0[0..29]`) and `rc = 1` (`w0[30..59]`) are stored in every word of `KECCAK_LUT30` during Phase 0!
   - At each boundary `r = 0..22`: `1` `CIT_INIT_C63(rc_63)` lookup on `concat(0#5, slice25(B, 63))` extracts `C_PREV[0..4] = w0[25..29]` (if `rc_63 = 0`) or `w0[55..59]` (if `rc_63 = 1`). Then for `z = 0..63`, `CIT_SLICE(z, rc_z)` reads `concat(C_PREV[4..0], slice25(B, z))` and writes `W_A[0..24][z]` and `C_PREV[0..4]` from `w0[0..29]` (`rc_z = 0`) or `w0[30..59]` (`rc_z = 1`). Because `CIT_SLICE` reads `B` and writes disjoint bank `W_A`, there are zero RAW hazards and zero `C`/`D` banks needed in `R1..R23`. Every `rc_z` bit is encoded explicitly in the instruction opcode stream (`0x9D+z` for `rc_z = 0`, `0x9C, 0x40+z` for `rc_z = 1`, `0xDD`/`0xDE` for `CIT_INIT_C63`), with **zero `RC` table in the decoder** and **zero fused `not[1]`**.
3. **Single-Pass Explicit $\rho/\pi$ (`25` in `R0` + `22 × 25 = 550` in `R1..R22` + `5` in `R23` = `580` Explicit `fixed_rotate[64]`):** Every `W_A -> B` rotation (`561` ops, including lane `0`) uses the general 2-byte instruction `ROT_B_WA(dst, src, sh)` (`0x0000..0x9C3F`, `code = (dst * 25 + src) * 64 + sh`, covering all `25 × 25 × 64 = 40,000` combinations with zero hardcoded `PI`/`RHO` in the decoder); the `19` Round-0 `D -> B` rotations use explicit 3-byte `ROT_B_D`.
4. **Round-23 Output Row (`y = 0`) `CHI5_6` (`11` Lookups) + Separate $\iota_{23}$ (`4` `NOT1_WA0` Ops):** Only lanes `0..3` (row `y = 0`) are needed for the 256-bit digest (`10` `CHI5_Y0` for `z = 0..59` + `1` `CHI5_Y0_TAIL` for `z = 60..63`, reading `w2[0..29]`/`w2[0..19]`), followed by `4` separate 2-byte `NOT1_WA0(z)` ops for `KECCAK_RC[23] = 0x8000000080008008` (`z in {3, 15, 31, 63}`).
5. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^{117} = 12 / 2^{119}`, `5` 1-Byte Lookups in `EvalStepF_Hot`):** A digest `y` is a DP iff `y[0..114] == 0 && !(y[117] & y[118])`. `4` `DP_OR30` lookups map `y[0..29]`, `y[30..59]`, `y[60..89]`, and `concat(0#5, y[114..90])` to `nz[0..3] = w1[40]`, and `1` `DP_COMB7` lookup on `concat(0#23, all_nz, y[118], y[117], nz[3..0])` directly writes `all_nz = w1[41] = all_nz & (nz[0] | nz[1] | nz[2] | nz[3] | (y[117] & y[118]))`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).
6. **Zero-Boolean-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Each 10-bit loop register `lo[9..0]` advances via `w = one_word_load256(concat(0#220, 101101#6, 0#20, lo[9..0]))`, reading `lo = w[106..115] = w1[42..51] = (lo + 1) & 0x3FF` and `cont = w[116] = w1[52] = (old_lo != 1023)`. Starting `lo0` at `0` executes exact `1,024` iterations (`0..1023`); starting `lo0` at `1023` executes exact `1` iteration (`1023 -> 0, cont = 0`), with `0` Boolean arithmetic/comparison gates and `1` Wasm `br_if` (`192` gates) per iteration.

### 2.2 `gate-ram-256-supplied-address-oracle-v1` & Address-Space Compliance Checklist

Every `one-word-load256` and `one-word-store256` satisfies all six conditions of `collision-gates-v2` and `hashsmash-operation-gate-caps-v7`, with clean, non-overlapping address domains inside our single flat `1,472.00 GiB` (`2^{40.5236}` B `<< 2^{63}` B) RAM:

1. **Hot-loop LUT address formation (`0` gates):** Every `KECCAK_LUT30` word address `ea = concat(0#220, 101101#6, idx[29..0])` (or zero-padded narrower wire bundle) is pure 0-gate compile-time fixed bit concatenation of the constant 6-bit base `45 = 0b101101` with already-computed 1-bit wires (`fixed_bit_permutation = 0`, `wire = 0`), with zero arithmetic, zero shifts, zero masks, and zero `|=`.
2. **Bounds & non-overlap (`0` gates on LUT reads; explicit charged `lt64` bounds on all Phase-0 writes/copies):** Because bits `30..255` are constant `45`, every `KECCAK_LUT30` read lies strictly in word range `[45 * 2^{30}, 46 * 2^{30} - 1]` = bytes `[1,440 GiB, 1,472 GiB)`, strictly above the end of all low data and materialized code (`1,429.896 GiB < 1,440 GiB`). Every Phase-0 write (`BuildKeccakLut30()` and `BuildCodeImages()`) executes explicit `add64` address calculation and explicit `lt64` bounds guards charged at `K = 6,375` before each aligned `one-word-load256` / `one-word-store256`.
3. **Alignment (`0` gates):** Oracle addressing is natively 256-bit word-addressed (`word a` = bytes `[32a .. 32a+31]`). `TILE32` (`32 × 2,857 = 91,424` B = `2,857` words), `RunSub512K` (`46,809,090` words), `RunBatch512G` (`47,932,506,114` words), and `KECCAK_LUT30` (`2^{30}` words) are all exact 256-bit word-aligned by construction.
4. **Output extraction (`0` gates):** Fixed output bit wires `w0[0..59]`, `w1[0..52]`, `w2[0..29]` connect directly to disjoint destination 1-bit wires (`W_A`, `C_PREV`, `D`, `nz`, `all_nz`, `lo`, `cont`) with zero shifts, zero masks, zero `|=` merging, and zero read-after-write hazards.
5. **Control & distinct pointer domains (`0` gates inside `EvalStepF`; `192` gates per `br_if`/`br`/`call`/`return`):**
   - **Low data (`[0, 1 MiB)` `<< 2 GiB` signed `i32`):** Every dynamic byte/64-bit pointer access (`DP_TABLE`, `CKPT1`, `CKPT2`, `st[25]`, `out_Ma`/`out_Mb`, Phase-0 emission/tiling buffers `EvalStepF_Cold`, `EvalStepF_Hot`, `TILE32`, and FIPS-202 constant tables) lives strictly below `1 MiB`, executes through the exhibited checked `i32`-offset helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`), and is priced at `pointer_dereference_caps_by_width` (`14,010` / `28,303`).
   - **Materialized native code segment (`[1 MiB, 1,429.90 GiB)` `< 2^{41} << 2^{63}` B signed `i64` PC):** Written once deterministically in Phase 0 `BuildCodeImages()` (fully charged in `p0_code_*`), then strictly immutable and execute-only throughout Phases 1–3 (`2,136` primitive ops in `EvalStepF_Hot`, `2,140` in `EvalStepF_Cold` incl. 4 return `MOV64` + `RET`; 1 primitive op per instruction, explicit inline 8-byte immediates, explicit general 2-byte `ROT_B_WA` + 3-byte `ROT_B_D`, separate `NOT1`, zero hardcoded `PI`/`RHO`/`RC` in decoder, zero interpreter); every `br_if`, `br`, `call`, and `return` across the `64`-bit PC space is priced at `integer_caps_by_width[64].select = 192`.
   - **`KECCAK_LUT30` (`[1,440 GiB, 1,472 GiB)`):** Written once deterministically in Phase 0 `BuildKeccakLut30()` via `2^{30}` aligned `one-word-store256` (fully charged in `p0_lut_store256` + `p0_scalar_K`, `0` B nonuniform advice), then strictly read-only throughout Phases 1–3.

| `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `fixed_rot[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R0` canonical 32-byte input, `D_5` (`13`), `AD_15` (`20`), `ROT_B` (`25`: `6` `WA` + `19` `D`) | `2` (`+4` entry cold) | `1` | `25` | `5` | `33` | `0` |
| `23` round boundaries `r = 0..22`: `CIT_INIT_C63` (`23`), `CIT_SLICE` (`1,472`), `ROT_B_WA` (`550` + `5`) | `0` | `0` | `555` | `0` | `1,495` | `0` |
| `R23` output row `y = 0`: `CHI5_Y0` (`10`), `CHI5_Y0_TAIL` (`1`), `iota_{23}` `NOT1_WA0` (`4`) | `0` (`+4` ret cold) | `0` | `0` | `4` | `11` | `0` |
| **Subtotal `EvalStepF_Cold` (`2,870` B active + `5×NOP` = `2,880` B; `+1 RET` in `p2_slow`/`p3_cold`)** | **`10`** | **`1`** | **`580`** | **`9`** | **`1,539`** | **`0`** |
| Exact `NotDP3_117` (`4` `DP_OR30` + `1` `DP_COMB7`, in-place `W_A[0..3]`, no cold entry/ret) | `-8` (caller) | `0` | `0` | `0` | `5` | `0` |
| **Total `EvalStepF_Hot` (`2,857` B native image, `1.338` B/op)** | **`2`** | **`1`** | **`580`** | **`9`** | **`1,544`** | **`0`** |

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
  0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
}
RHO[0..24]    = { 0, 1,62,28,27, 36,44, 6,55,20,  3,10,43,25,39, 41,45,15,21, 8, 18, 2,61,56,14}
PI_DST[0..24] = { 0,10,20, 5,15, 16, 1,11,21, 6,  7,17, 2,12,22, 23, 8,18, 3,13, 14,24, 9,19, 4}

// Fixed aligned 256-bit word RAM layout (49,392,123,904 words = 1,580,547,964,928 B = 1,472.00 GiB = 1.4375 TiB
// < 2^40.5236 B << 2^63 B signed i64 PC; word address a maps to bytes [32*a .. 32*a + 31], limbs w0..w3):
//   Word 0x000000000..0x0000007FF (     2,048 words =        65,536 B, bytes 0x00000000..0x0000FFFF): Shared union g_mem
//     - Phase 2: DP_TABLE[0..8191] (8,192 x 8 B slots; bit63=occ, bits62..13=tag50, bits12..0=tid13)
//     - Phase 3: CKPT1[0..511] (512 x 32 B words = 16,384 B)
//   Word 0x000000800..0x0000009FF (       512 words =        16,384 B, bytes 0x00010000..0x00013FFF): CKPT2[0..511]
//   Word 0x000000A00..0x0000011FF (     2,048 words =        65,536 B, bytes 0x00014000..0x00023FFF): O(1) control program,
//     FIPS-202 constants (KECCAK_RC/RHO/PI_DST), out_Ma/out_Mb, st[25], 56 wire banks, scalar stack (subtotal <= 24 KiB <= 64 KiB)
//   Word 0x000001200..0x000001259 (        90 words =         2,880 B, bytes 0x00024000..0x00024B3F): EvalStepF_Cold (2,870 B active + 5xNOP = 2,880 B; built in Phase 0)
//   Word 0x00000125A..0x0000012B3 (        90 words =         2,880 B, bytes 0x00024B40..0x0002567F): EvalStepF_Hot template (2,857 B + 23 B pad; built in Phase 0)
//   Word 0x0000012B4..0x000001DDC (     2,857 words =        91,424 B, bytes 0x00025680..0x0003BB9F): TILE32 (32 x 2,857 B aligned tile; built in Phase 0)
//   Word 0x000001DDD..0x000007FFF (    25,123 words =       803,936 B, bytes 0x0003BBA0..0x000FFFFF): Low-segment pad to 1 MiB (never read/written)
//     (ALL dynamic checked i32 pointer accesses live strictly below 1 MiB << 2 GiB signed i32!)
//   Word 0x0000008000..0x0002CAC001 (    46,809,090 words =  1,497,890,880 B, bytes 0x00000100000..0x0005958003F):
//     Phase-0-materialized native RunSub512K (1 prologue word + 16,384 x 2,857-word TILE32 [= 2^19 x 2,857 B] + 1 epilogue word; read-only in Phases 1..3)
//   Word 0x0002CAC002..0x0B2BCAC003 (47,932,506,114 words = 1,533,840,195,648 B, bytes 0x00059580040..0x1657958007F):
//     Phase-0-materialized native RunBatch512G (1 prologue word + 16,777,216 x 2,857-word TILE32 [= 2^29 x 2,857 B] + 1 loop-footer/epilogue word; read-only in Phases 1..3)
//   Word 0x0B2BCAC004..0x0B3FFFFFFF (   339,034,108 words = 10,849,091,456 B = 10.104 GiB, bytes 0x16579580080..0x167FFFFFFFF):
//     Alignment pad to 45 * 2^30 words (never read or written)
//   Word 0x0B40000000..0x0B7FFFFFFF ( 1,073,741,824 words = 34,359,738,368 B = 32.00 GiB, bytes 0x16800000000..0x16FFFFFFFFF):
//     Phase-0-built KECCAK_LUT30[0..1073741823] at word base 45 * 2^30 (ea = concat(0#220, 101101#6, idx[29..0]); read-only in Phases 1..3)

// Exact low-RAM byte buffers, aligned word-address constants, and inline 256-bit prologue/epilogue literals for Phase-0 BuildCodeImages():
EVAL_COLD_BUF       = 0x00024000                          // low-RAM byte buffer for EvalStepF_Cold (2,880 B < 1 MiB)
EVAL_HOT_BUF        = 0x00024B40                          // low-RAM byte buffer for EvalStepF_Hot template (2,880 B < 1 MiB)
TILE32_BUF          = 0x00025680                          // low-RAM byte buffer for 32-copy TILE32 (91,424 B < 1 MiB)
TILE32_WBASE        = 0x00000012B4                        // 4,788 (2,857 aligned 256-bit words)
TILE32_WEND         = 0x0000001DDD                        // 7,645 (exclusive)
CODE_SUB_WBASE      = 0x0000008000                        // 32,768 (1 MiB; prologue word)
CODE_SUB_BODY_END   = 0x0002CAC001                        // 46,841,857 (exclusive; 16,384 * 2,857 body words)
CODE_SUB_EPI_W      = 0x0002CAC001                        // 46,841,857 (epilogue word)
CODE_BATCH_WBASE    = 0x0002CAC002                        // 46,841,858 (prologue word)
CODE_BATCH_BODY_END = 0x0B2BCAC003                        // 47,979,347,971 (exclusive; 16,777,216 * 2,857 body words)
CODE_BATCH_EPI_W    = 0x0B2BCAC003                        // 47,979,347,971 (loop-footer + epilogue word)
LUT30_WBASE         = 0x0B40000000                        // 48,318,382,080 (45 * 2^30)
// Four 32-byte little-endian prologue/epilogue words formed from 16 inline load_immediate[64] ops (charged in p0_code_scalar_K, 0 memory reads):
//   SUB_PROLOGUE_W256:   4xMOV64(0..3) [FE 00..03] + 12xNOP [9C D4]
//   SUB_EPILOGUE_W256:   4xMOV64(6..9) [FE 06..09] + RET [9C D5] + 11xNOP [9C D4]
//   BATCH_PROLOGUE_W256: 4xMOV64(0..3) [FE 00..03] + MOV_LO0 [FE 0A] + 11xNOP [9C D4]
//   BATCH_EPILOGUE_W256: LUT_LO0 [9C D6] + BR_IF_REL64(-1533840195596) [9C D7 F4 FF FF DF 9A FE FF FF] + 4xMOV64(6..9) + RET + 5xNOP
SUB_PROLOGUE_W256   = {0x03FE02FE01FE00FE, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C}
SUB_EPILOGUE_W256   = {0x09FE08FE07FE06FE, 0xD49CD49CD49CD59C, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C}
BATCH_PROLOGUE_W256 = {0x03FE02FE01FE00FE, 0xD49CD49CD49C0AFE, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C}
BATCH_EPILOGUE_W256 = {0xDFFFFFF4D79CD69C, 0x07FE06FEFFFFFE9A, 0xD49CD59C09FE08FE, 0xD49CD49CD49CD49C}

// Exact power-of-2 loop & capacity parameters:
B_UNROLL         = 536870912                              // 2^29 inlined EvalStepF_Hot copies inside RunBatch512G
B_SUB            = 524288                                 // 2^19 inlined EvalStepF_Hot copies inside RunSub512K
M_LO0            = 1024                                   // 10-bit LUT counter lo0 in 0..1023; BATCH_STEPS = 2^39 = 549,755,813,888
M_LO1            = 1024                                   // 10-bit LUT counter lo1 in 0..1023; SUPER_STEPS = 2^49 = 562,949,953,421,312
MID_MAX          = 65536                                  // 2^16; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI   = 70368744177664                         // 2^46 hi blocks = 2^111 steps = 2^72 batches
CKPT_COUNT       = 512                                    // L_MAX = 512 * 2^111 = 2^120 steps = 2^81 batches
HI_MAX           = 9176639984130551808                    // Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456
DP_SLOTS         = 8192                                   // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX           = 7040                                   // max DP inserts (85.94% of 8,192)
SLOW_CAP         = 7041                                   // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX          = 8191                                   // max trail IDs (13-bit tid)
P_MAX            = 4096                                   // max linear-probe slots per DP lookup
P3_SINGLE_CAP    = 13312                                  // 13 * 1,024 hard cap on Phase-3 single-iter RunBatch512G(..., 1023) calls
P3_SUB_CAP       = 13312                                  // 13 * 1,024 hard cap on Phase-3 RunSub512K calls
P3_COLD_CAP      = 6815744                                // 13 * 524,288 hard cap on Phase-3 EvalStepF_Cold calls
P3_BATCH_CAP_128 = {0x0000000000000000, 0x0000000000015400} // 340 * 2^72 = 1605604604175679372656640
LMAX_BATCH_128   = {0x0000000000000000, 0x0000000000020000} // 2^81 = 512 * 2^72
STRIDE_BATCH_128 = {0x0000000000000000, 0x0000000000000100} // 2^72 (= 2^111 steps / 2^39 steps per batch)

// Checked byte-addressed memory helpers (ALL dynamic offsets < 1 MiB << 2 GiB signed i32; priced at pointer_dereference_caps_by_width):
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

### 3.2 Phase 0 (`BuildKeccakLut30` & `BuildCodeImages`), Native `EvalStepF_Hot`/`EvalStepF_Cold`, `RunBatch512G`, and `RunSub512K`

```text
func BuildKeccakLut30():
  // Deterministically populates KECCAK_LUT30[0..1073741823] at aligned 256-bit word addresses 45*2^30 .. 46*2^30 - 1
  // (bytes [1,440 GiB, 1,472 GiB), 32 GiB). Every write uses old_word_ram_primitive_caps.one-word-store256 (cap 0)
  // at supplied word address concat(0#220, 101101#6, idx[29..0]) with explicit lt64 bounds guard.
  // Every scalar op is bitwise/fixed-shift/add/compare/branch (cap <= 314 << K = 6,375; <= 290 literal ops/iter <= 512 budgeted).
  idx = 0;
  while lt64(idx, 1073741824):                            // exact 1,073,741,824 = 2^30 iterations
    if eq1(lt64(idx, 1073741824), 0): return;             // explicit bounds guard
    r0 = idx & 31; r1 = (idx >> 5) & 31; r2 = (idx >> 10) & 31; r3 = (idx >> 15) & 31; r4 = (idx >> 20) & 31;
    cp = (idx >> 25) & 31;
    // 1. CHI5_6 (w2[0..29]): 6 unrolled 5-bit slices (c0..c4 reused directly for CHI_IOTA_THETA)
    c0  = r0 ^ (((((r0 >> 1) | ((r0 & 1) << 4)) & 31) ^ 31) & (((r0 >> 2) | ((r0 & 3) << 3)) & 31));
    c1  = r1 ^ (((((r1 >> 1) | ((r1 & 1) << 4)) & 31) ^ 31) & (((r1 >> 2) | ((r1 & 3) << 3)) & 31));
    c2  = r2 ^ (((((r2 >> 1) | ((r2 & 1) << 4)) & 31) ^ 31) & (((r2 >> 2) | ((r2 & 3) << 3)) & 31));
    c3  = r3 ^ (((((r3 >> 1) | ((r3 & 1) << 4)) & 31) ^ 31) & (((r3 >> 2) | ((r3 & 3) << 3)) & 31));
    c4  = r4 ^ (((((r4 >> 1) | ((r4 & 1) << 4)) & 31) ^ 31) & (((r4 >> 2) | ((r4 & 3) << 3)) & 31));
    c5q = cp ^ (((((cp >> 1) | ((cp & 1) << 4)) & 31) ^ 31) & (((cp >> 2) | ((cp & 3) << 3)) & 31));
    chi_out = c0 | (c1 << 5) | (c2 << 10) | (c3 << 15) | (c4 << 20) | (c5q << 25);
    // 2. CHI_IOTA_THETA_RC0 (w0[0..29]) and CHI_IOTA_THETA_RC1 (w0[30..59])
    a25 = c0 | (c1 << 5) | (c2 << 10) | (c3 << 15) | (c4 << 20);
    par5 = c0 ^ c1 ^ c2 ^ c3 ^ c4;
    d5 = (((par5 << 1) | (par5 >> 4)) & 31) ^ (((cp >> 1) | ((cp & 1) << 4)) & 31);
    d25 = d5 | (d5 << 5) | (d5 << 10) | (d5 << 15) | (d5 << 20);
    cit_rc0 = (a25 ^ d25) | (par5 << 25);
    cit_rc1 = cit_rc0 ^ 0x02210843;                       // flips a'[0], d[1] (bits 1,6,11,16,21), par5[0] (bit 25)
    // 3. D_5 (w1[0..24]): 5 slices D[0..4] from 6 consecutive slices r0..r4, cp
    dt0 = (((r1 << 1) | (r1 >> 4)) & 31) ^ (((r0 >> 1) | ((r0 & 1) << 4)) & 31);
    dt1 = (((r2 << 1) | (r2 >> 4)) & 31) ^ (((r1 >> 1) | ((r1 & 1) << 4)) & 31);
    dt2 = (((r3 << 1) | (r3 >> 4)) & 31) ^ (((r2 >> 1) | ((r2 & 1) << 4)) & 31);
    dt3 = (((r4 << 1) | (r4 >> 4)) & 31) ^ (((r3 >> 1) | ((r3 & 1) << 4)) & 31);
    dt4 = (((cp << 1) | (cp >> 4)) & 31) ^ (((r4 >> 1) | ((r4 & 1) << 4)) & 31);
    d5_out = dt0 | (dt1 << 5) | (dt2 << 10) | (dt3 << 15) | (dt4 << 20);
    // 4. AD_15 (w1[25..39]), NotDP3_117 flags (w1[40..41]), 10-bit loop counter (w1[42..52]):
    ad15     = (idx & 0x7FFF) ^ ((idx >> 15) & 0x7FFF);
    dp_or30  = ne64(idx, 0);
    dp_comb7 = ((idx >> 6) & 1) & (ne64(idx & 0xF, 0) | (((idx >> 4) & 1) & ((idx >> 5) & 1)));
    inc10    = add64(idx, 1) & 0x3FF;                     // w1[42..51] = w[106..115]
    cont10   = ne64(idx & 0x3FF, 1023);                   // w1[52]     = w[116]
    w0 = cit_rc0 | (cit_rc1 << 30);
    w1 = d5_out | (ad15 << 25) | (dp_or30 << 40) | (dp_comb7 << 41) | (inc10 << 42) | (cont10 << 52);
    w2 = chi_out;
    one_word_store256(concat(0#220, 101101#6, idx[29..0]), {w0, w1, w2, 0});
    idx = add64(idx, 1);

// Phase-0 deterministic materialization of ALL native code images (EvalStepF_Cold, EvalStepF_Hot, TILE32,
// RunSub512K, and RunBatch512G) from O(1) FIPS-202 specification constants (zero multiplication/division;
// every byte/word read/write and scalar op is explicitly charged in p0_code_*; all code is immutable in Phases 1..3):
inline func EmitRotWA(buf, pos, dst, src, sh):
  d25 = add64(add64(dst << 4, dst << 3), dst);            // dst * 25 without multiplication
  code = (add64(d25, src) << 6) | sh;                     // 0..39,999 = 0x0000..0x9C3F
  store_u8_checked(buf, pos, 2880, (code >> 8) & 0xFF); pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, code & 0xFF);        pos = add64(pos, 1);
  return pos;

func EmitEvalStepF(buf, include_dp):
  // Emits exact EvalStepF_Cold (include_dp=0: 2,870 B active incl. 4 return MOV64 + RET, plus 5xNOP = 2,880 B) or
  // EvalStepF_Hot template (include_dp=1: 2,857 B active + 23 B unused zero pad = 2,880 B) into low RAM (< 1 MiB).
  // Exact table reads per call: 24 load_u64_checked(KECCAK_RC) + 1,160 load_u8_checked(PI_DST/RHO).
  pos = 0;
  if eq1(include_dp, 0):
    for i = 0 .. 3: { store_u8_checked(buf, pos, 2880, 0xFE); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, i); pos = add64(pos, 1); }
  store_u8_checked(buf, pos, 2880, 0xFF); pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, 55);   pos = add64(pos, 1);
  v = 0x0000000000000006;
  for b = 0 .. 7: { store_u8_checked(buf, pos, 2880, v & 0xFF); pos = add64(pos, 1); v >>= 8; }
  store_u8_checked(buf, pos, 2880, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 63); pos = add64(pos, 1);
  for g = 0 .. 12: { store_u8_checked(buf, pos, 2880, add64(0xDF, g)); pos = add64(pos, 1); }
  store_u8_checked(buf, pos, 2880, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 63); pos = add64(pos, 1);
  for lane = 0 .. 3:
    base_c = add64(lane << 2, lane);                      // lane * 5 without multiplication
    for c = 0 .. 4:
      store_u8_checked(buf, pos, 2880, 0x9C); pos = add64(pos, 1);
      store_u8_checked(buf, pos, 2880, add64(0xC0, add64(base_c, c))); pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, 0xFE); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 4);    pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 0x41); pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 0x42); pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, 0xFE); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 5);    pos = add64(pos, 1);
  store_u8_checked(buf, pos, 2880, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 0xBF); pos = add64(pos, 1);
  for y = 0 .. 4:
    y5 = add64(y << 2, y);                                // y * 5 without multiplication
    for x = 0 .. 4:
      i = add64(y5, x); dst = load_u8_checked(PI_DST, i, 25); sh = load_u8_checked(RHO, i, 25);
      if (i <= 4) || (i == 16): pos = EmitRotWA(buf, pos, dst, i, sh);
      else:
        arg = (dst << 11) | (x << 6) | sh;
        store_u8_checked(buf, pos, 2880, 0xFC); pos = add64(pos, 1);
        store_u8_checked(buf, pos, 2880, arg & 0xFF); pos = add64(pos, 1);
        store_u8_checked(buf, pos, 2880, (arg >> 8) & 0xFF); pos = add64(pos, 1);
  for r = 0 .. 22:
    rc_cur = load_u64_checked(KECCAK_RC, r, 24);
    store_u8_checked(buf, pos, 2880, ((rc_cur >> 63) & 1) ? 0xDE : 0xDD); pos = add64(pos, 1);
    for z = 0 .. 63:
      if (rc_cur & 1) != 0:
        store_u8_checked(buf, pos, 2880, 0x9C); pos = add64(pos, 1);
        store_u8_checked(buf, pos, 2880, add64(0x40, z)); pos = add64(pos, 1);
      else:
        store_u8_checked(buf, pos, 2880, add64(0x9D, z)); pos = add64(pos, 1);
      rc_cur >>= 1;
    if lt64(r, 22):
      for i = 0 .. 24: pos = EmitRotWA(buf, pos, load_u8_checked(PI_DST, i, 25), i, load_u8_checked(RHO, i, 25));
    else:
      for i in {0, 6, 12, 18, 24}: pos = EmitRotWA(buf, pos, load_u8_checked(PI_DST, i, 25), i, load_u8_checked(RHO, i, 25));
  for g = 0 .. 9: { store_u8_checked(buf, pos, 2880, add64(0xEC, g)); pos = add64(pos, 1); }
  store_u8_checked(buf, pos, 2880, 0xF6); pos = add64(pos, 1);
  rc23 = load_u64_checked(KECCAK_RC, 23, 24);
  for z = 0 .. 63:
    if (rc23 & 1) != 0:
      store_u8_checked(buf, pos, 2880, 0x9C); pos = add64(pos, 1);
      store_u8_checked(buf, pos, 2880, add64(0x80, z)); pos = add64(pos, 1);
    rc23 >>= 1;
  if ne64(include_dp, 0):
    for sub = 0 .. 4: { store_u8_checked(buf, pos, 2880, add64(0xF7, sub)); pos = add64(pos, 1); }
    while lt64(pos, 2880): { store_u8_checked(buf, pos, 2880, 0); pos = add64(pos, 1); } // unused pad (only 0..2856 copied to TILE32)
  else:
    for i = 0 .. 3: { store_u8_checked(buf, pos, 2880, 0xFE); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, add64(6, i)); pos = add64(pos, 1); } // 4 return MOV64(6..9)
    store_u8_checked(buf, pos, 2880, 0x9C); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 0xD5); pos = add64(pos, 1); // RET
    while lt64(pos, 2880): { store_u8_checked(buf, pos, 2880, 0x9C); pos = add64(pos, 1); store_u8_checked(buf, pos, 2880, 0xD4); pos = add64(pos, 1); } // 5xNOP -> exact 2,880 B

func BuildCodeImages():
  // 1. Emit EvalStepF_Cold (EVAL_COLD_BUF, 2,880 B) and EvalStepF_Hot template (EVAL_HOT_BUF, 2,880 B) into low RAM (< 1 MiB):
  EmitEvalStepF(EVAL_COLD_BUF, 0);
  EmitEvalStepF(EVAL_HOT_BUF, 1);
  // 2. Pack 32 consecutive copies of EvalStepF_Hot (2,857 B) into aligned 2,857-word TILE32 (TILE32_BUF, 91,424 B < 1 MiB):
  dst_b = 0;
  for copy = 0 .. 31:
    for k = 0 .. 2856:
      b = load_u8_checked(EVAL_HOT_BUF, k, 2880);
      store_u8_checked(TILE32_BUF, dst_b, 91424, b);
      dst_b = add64(dst_b, 1);
  // 3. Materialize RunSub512K (word 0x8000 prologue + 16,384 x 2,857 aligned words + word 0x2CAC001 epilogue):
  if eq1(lt64(CODE_SUB_WBASE, LUT30_WBASE), 0): return;   // explicit bounds guard
  one_word_store256(zext256(CODE_SUB_WBASE), SUB_PROLOGUE_W256);
  dst_w = add64(CODE_SUB_WBASE, 1); tile = 0;
  while lt64(tile, 16384):                                // exact 2^14 tiles = 2^19 copies = 46,809,088 words
    j = 0;
    while lt64(j, 2857):
      if eq1(lt64(dst_w, CODE_SUB_BODY_END), 0): return;  // explicit bounds guard
      src_w = add64(TILE32_WBASE, j);
      if eq1(lt64(src_w, TILE32_WEND), 0): return;        // explicit bounds guard
      word = one_word_load256(zext256(src_w));
      one_word_store256(zext256(dst_w), word);
      dst_w = add64(dst_w, 1); j = add64(j, 1);
    tile = add64(tile, 1);
  if eq1(lt64(CODE_SUB_EPI_W, LUT30_WBASE), 0): return;   // explicit bounds guard
  one_word_store256(zext256(CODE_SUB_EPI_W), SUB_EPILOGUE_W256);
  // 4. Materialize RunBatch512G (word 0x2CAC002 prologue + 16,777,216 x 2,857 aligned words + word 0xB2BCAC003 loop-footer/epilogue):
  if eq1(lt64(CODE_BATCH_WBASE, LUT30_WBASE), 0): return; // explicit bounds guard
  one_word_store256(zext256(CODE_BATCH_WBASE), BATCH_PROLOGUE_W256);
  dst_w = add64(CODE_BATCH_WBASE, 1); tile = 0;
  while lt64(tile, 16777216):                             // exact 2^24 tiles = 2^29 copies = 47,932,506,112 words
    j = 0;
    while lt64(j, 2857):
      if eq1(lt64(dst_w, CODE_BATCH_BODY_END), 0): return; // explicit bounds guard
      src_w = add64(TILE32_WBASE, j);
      if eq1(lt64(src_w, TILE32_WEND), 0): return;         // explicit bounds guard
      word = one_word_load256(zext256(src_w));
      one_word_store256(zext256(dst_w), word);
      dst_w = add64(dst_w, 1); j = add64(j, 1);
    tile = add64(tile, 1);
  if eq1(lt64(CODE_BATCH_EPI_W, LUT30_WBASE), 0): return;  // explicit bounds guard
  one_word_store256(zext256(CODE_BATCH_EPI_W), BATCH_EPILOGUE_W256);

// Straight-line Phase-0-materialized native gate-RAM-256 pure 1-bit wire-bank kernels EvalStepF_Core(), EvalStepF_Hot(all_nz), EvalStepF_Cold(x).
// All compile-time loops below are emitted into a byte-aligned stateless prefix-free native instruction stream over
// 56 disjoint 64-wire banks (0..24=W_A, 25..49=B, 50..54=D, 55=C4) + 5-wire C_PREV[0..4] + 4 DP wires (nz[0..3]).
// Byte-aligned stateless prefix-free native ISA (strictly 1 primitive per instruction, explicit 8-byte inline u64 immediates,
// 2-byte general ROT_B_WA covering all 25x25x64=40,000 combinations, explicit 3-byte ROT_B_D, separate NOT1, zero hardcoded PI/RHO/RC in decoder):
//   - 0x0000..0x9C3F   (2 B): ROT_B_WA(code = (dst*25 + src)*64 + sh; dst,src in 0..24, sh in 0..63) -> B[dst]=rol64(W_A[src],sh) (561 ops)
//   - 0x9C 0x40..0x7F  (2 B): CIT_SLICE_RC1(z = b1 - 0x40 in 0..63) -> w0[30..59] (82 ops across R0..R22)
//   - 0x9C 0x80..0xBF  (2 B): NOT1_WA0(z = b1 - 0x80 in 0..63) -> W_A[0][z] = not1(W_A[0][z]) (4 ops in R23)
//   - 0x9C 0xC0..0xD3  (2 B): AD_15(code = b1 - 0xC0 in 0..19; lane = code/5, c = code%5) (20 ops, R0)
//   - 0x9C 0xD4        (2 B): NOP (prologue/epilogue/cold alignment pad; 0 gates)
//   - 0x9C 0xD5        (2 B): RET (function return; charged at select[64] = 192 gates in batch_sub_call_ret / p2_slow / p3_cold)
//   - 0x9C 0xD6        (2 B): LUT_LO0 (w = one_word_load256(concat(LUT30_BASE, 0#20, lo0[9..0])); lo0 = w[106..115]; cont_lo0 = w[116])
//   - 0x9C 0xD7 + i64 (10 B): BR_IF_REL64(little-endian signed i64 rel64: if cont_lo0 then pc += rel64; charged at select[64] = 192 gates)
//   - 0x9D..0xDC       (1 B): CIT_SLICE_RC0(z = op - 0x9D in 0..63) -> w0[0..29] (1,390 ops across R0..R22)
//   - 0xDD..0xDE       (1 B): CIT_INIT_C63(rc = op - 0xDD in {0, 1}) -> C_PREV[0..4] (23 ops across R0..R22)
//   - 0xDF..0xEB       (1 B): D_5(g = op - 0xDF in 0..12) (13 ops, R0)
//   - 0xEC..0xF5       (1 B): CHI5_Y0(g = op - 0xEC in 0..9; y=0, z=6g..6g+5) -> w2[0..29] (10 ops, R23)
//   - 0xF6             (1 B): CHI5_Y0_TAIL(y=0, z=60..63) -> w2[0..19] (1 op, R23)
//   - 0xF7..0xFB       (1 B): DP_LUT(sub = op - 0xF7 in 0..4: 0..3=DP_OR30, 4=DP_COMB7) (5 ops, hot only)
//   - 0xFC + u16       (3 B): ROT_B_D(little-endian u16 = (dst<<11)|(src_d<<6)|sh; dst in 0..24, src_d in 0..4, sh in 0..63) -> B[dst]=rol64(D[src_d],sh) (19 ops)
//   - 0xFD + u8        (2 B): NOT1_ANY(u8 = (b_sel<<6)|z; b_sel 0..3 -> {W_A[1], W_A[4], W_A[16], W_A[0]}, z in 0..63) (5 separate R0 not[1] ops)
//   - 0xFE + u8 code   (2 B): MOV64(code 0..3 -> W_A[code]=arg.w[code]; 4 -> W_A[4]=D[4]; 5 -> W_A[16]=D[1]; 6..9 -> ret.w[code-6]=W_A[code-6]; 10 -> lo0=lo0_start) (2 hot / 10 cold)
//   - 0xFF + u8 + u64 (10 B): LOAD_IMM64(bank=55, little-endian u64 imm64=0x06) (1 op, explicit inline 8-byte immediate)
// Exact serialized image sizes & SHA-256 (verified bit-for-bit against FIPS-202 SHA3-256 in experiments/verify_sha3_r24_lut.py):
//   - EvalStepF_Hot:  2,857 B (2,136 ops, 1.338 B/op), SHA-256 ca25c429971e786e2302c4508a5b8602af73e3b112510ee53ba6bb4451da0e32
//   - EvalStepF_Cold: 2,870 B active (2,140 ops incl. 4 return MOV64 + RET, SHA-256 ff8eb716f3b165d5ccb17c31f6615bec7f51b891ea2bf8be5963134e2f7c6c37) + 5xNOP = 2,880 B (SHA-256 64a866d1009c56a2d8d5f98c3cb38a038eeaf13da9e873345c9fa5299ab023c6)
// Slice notation: slice25(B, z) = (B[24][z], ..., B[0][z]) (MSB..LSB);
// row_bits(B, y, z) = (B[5y+4][z], B[5y+3][z], B[5y+2][z], B[5y+1][z], B[5y][z]) (MSB..LSB);
// c0_bits(z) = (C4[z], W_A[3][z], W_A[2][z], W_A[1][z], W_A[0][z]) (MSB..LSB);
// multi-slice LHS assignments unpack consecutive 5-bit slices with lane index varying fastest and slice z varying slowest;
// LUT30_BASE = concat(0#220, 101101#6) (word base 45 * 2^30 = 0x0B40000000).
inline func EvalStepF_Core():
  // Precondition: W_A[0..3] holds input state x.w0..3. Postcondition: W_A[0..3] holds SHA3-256_r24(M(x)).
  // 1. Round-0 canonical 32-byte input, constant-propagated theta_0 (D_5 + AD_15) and (rho o pi)_0 (ROT_B):
  C4 = 0x0000000000000006;                                                           // 1 explicit 10-byte LOAD_IMM64
  W_A[1][63] = not1(W_A[1][63]);                                                     // 1 NOT1_ANY -> (W_A[0..3], C4) == C_0[0..4]
  unroll g = 0 .. 12:                                                                // 13 D_5 one-word-load256
    cnt = (g < 12) ? 5 : 4;
    ea = (g < 12)
       ? concat(LUT30_BASE, c0_bits((5g+4)%64), c0_bits((5g+3)%64), c0_bits((5g+2)%64), c0_bits((5g+1)%64), c0_bits(5g), c0_bits((5g+63)%64))
       : concat(LUT30_BASE, 0#5, c0_bits(63), c0_bits(62), c0_bits(61), c0_bits(60), c0_bits(59));
    w = one_word_load256(ea); D[0..4][5g .. 5g+cnt-1] = w[64 .. 64+5*cnt-1];
  W_A[1][63] = not1(W_A[1][63]);                                                     // 1 NOT1_ANY -> restores W_A[1] == x.w1
  unroll lane = 0 .. 3, c = 0 .. 4:                                                  // 20 AD_15 (zero-padded at c=4)
    cw = (c < 4) ? 15 : 4;
    ea = concat(LUT30_BASE, 0#(15-cw), D[lane][15c+cw-1..15c], 0#(15-cw), W_A[lane][15c+cw-1..15c]);
    W_A[lane][15c+cw-1..15c] = one_word_load256(ea)[89+cw-1..89];
  W_A[4] = D[4]; W_A[4][1] = not1(W_A[4][1]); W_A[4][2] = not1(W_A[4][2]);           // 1 MOV64 + 2 NOT1_ANY
  W_A[16] = D[1]; W_A[16][63] = not1(W_A[16][63]);                                   // 1 MOV64 + 1 NOT1_ANY
  unroll i = 0 .. 24:                                                                // 25 explicit fixed_rotate[64] (6 ROT_B_WA + 19 ROT_B_D)
    if i in {0,1,2,3,4,16}: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);
    else:                   B[PI_DST[i]] = fixed_rotate64(D[i % 5], RHO[i]);
  // 2. Unrolled 23 round-boundary transitions r = 0..22: (theta_{r+1} o iota_r o chi_r) followed by (rho o pi)_{r+1}:
  unroll r = 0 .. 22:
    rc63 = (KECCAK_RC[r] >> 63) & 1;                                                 // compile-time opcode bit (0xDD or 0xDE)
    w = one_word_load256(concat(LUT30_BASE, 0#5, slice25(B, 63)));                   // 1/rnd = 23 CIT_INIT_C63
    C_PREV[0..4] = rc63 ? w[55..59] : w[25..29];
    unroll z = 0 .. 63:                                                              // 64/rnd = 1,472 CIT_SLICE (reads B, writes W_A, 0 RAW)
      rc_z = (KECCAK_RC[r] >> z) & 1;                                                // compile-time opcode (1B RC0 or 2B RC1)
      w = one_word_load256(concat(LUT30_BASE, C_PREV[4..0], slice25(B, z)));
      W_A[0..24][z] = rc_z ? w[30..54] : w[0..24];
      C_PREV[0..4]  = rc_z ? w[55..59] : w[25..29];
    if r < 22:
      unroll i = 0 .. 24: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);             // 22 * 25 = 550 explicit 2-byte ROT_B_WA
    else:
      unroll i in {0,6,12,18,24}: B[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);     // 5 explicit 2-byte ROT_B_WA for R23 y=0
  // 3. Unrolled Round-23 output row y = 0 CHI5_6 + separate iota_{23}:
  unroll g = 0 .. 9:                                                                 // 10 CHI5_Y0 (y=0, z=0..59; w2[0..29] = w[128..157])
    ea = concat(LUT30_BASE, row_bits(B,0,6g+5), row_bits(B,0,6g+4), row_bits(B,0,6g+3), row_bits(B,0,6g+2), row_bits(B,0,6g+1), row_bits(B,0,6g));
    (W_A[0..4])[6g..6g+5] = one_word_load256(ea)[128..157];
  w = one_word_load256(concat(LUT30_BASE, 0#10, row_bits(B,0,63), row_bits(B,0,62), row_bits(B,0,61), row_bits(B,0,60))); // 1 CHI5_Y0_TAIL
  (W_A[0..4])[60..63] = w[128..147];
  unroll z where (KECCAK_RC[23] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);              // 4 separate 2-byte NOT1_WA0

inline func EvalStepF_Hot(all_nz):
  EvalStepF_Core();                                                                  // in-place on W_A[0..3] (0 call overhead)
  // Exact zero-false-positive NotDP3_117 & all_nz accumulation (5 1-byte one-word-load256 = 0 Boolean gates):
  // Digest y = concat(W_A[3], W_A[2], W_A[1], W_A[0]):
  nz[0]  = one_word_load256(concat(LUT30_BASE, y[29..0]))[104];                      // w1[40] = dp_or30
  nz[1]  = one_word_load256(concat(LUT30_BASE, y[59..30]))[104];                     // w1[40] = dp_or30
  nz[2]  = one_word_load256(concat(LUT30_BASE, y[89..60]))[104];                     // w1[40] = dp_or30
  nz[3]  = one_word_load256(concat(LUT30_BASE, 0#5, y[114..90]))[104];               // w1[40] = dp_or30
  all_nz = one_word_load256(concat(LUT30_BASE, 0#23, all_nz, y[118], y[117], nz[3..0]))[105]; // w1[41] = dp_comb7
  return all_nz;

noinline func EvalStepF_Cold(x):
  // Materialized in Phase 0 at word 0x1200: 4 entry move[64] + EvalStepF_Core() + 4 return move[64] + RET (1,539 one-word-load256, 580 fixed_rotate[64], 10 move[64], 1 imm[64], 9 not[1], 1 RET).
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  EvalStepF_Core();
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

// Shared lo0_start-parameterized B=2^29 batch kernel (materialized in Phase 0 at word 0x0002CAC002, immutable in Phases 1..3):
//   - lo0_start = 0    -> exact 1,024 * 2^29 = 2^39 = 549,755,813,888 steps (1 call + 1,024 br_if + 1 ret)
//   - lo0_start = 1023 -> exact     1 * 2^29 = 2^29 =     536,870,912 steps (1 call +     1 br_if + 1 ret)
noinline func RunBatch512G(cur, all_nz, lo0_start):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  lo0 = lo0_start;                                                                   // 10-bit wire register lo0[9..0]
  do:
    unroll copy = 0 .. 536870911:                                                    // 2^29 inlined EvalStepF_Hot copies
      all_nz = EvalStepF_Hot(all_nz);
    w        = one_word_load256(concat(LUT30_BASE, 0#20, lo0[9..0]));                // 0-gate KECCAK_LUT30[lo0]
    lo0      = w[106..115];                                                          // w1[42..51] = (lo0 + 1) & 0x3FF
    cont_lo0 = w[116];                                                               // w1[52]     = (old lo0 != 1023)
  while cont_lo0;                                                                    // 1 br_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 ret (192)

// Single compact sub-batch kernel (materialized in Phase 0 at word 0x0000008000, 2^19 copies = 1.395 GiB, immutable in Phases 1..3):
// Control cost per call: 1 call_overhead (192) + 1 return (192).
noinline func RunSub512K(cur, all_nz):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 524287:                                                         // 2^19 inlined EvalStepF_Hot copies
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 ret (192)

// Exact pure-Boolean DP predicate for Phase-2 slow-path Level 4 (theta = 3/2^117): 115 or[1] + 1 and[1] = 116 gates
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

### 3.3 Complete Verbatim `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, `AdvanceTail39`, and `RunAttackR24`

```text
func EncodeMessage32(x, out_msg[32]):
  // Unrolled 4-limb little-endian serialization (32 checked 8-bit stores, zero runtime array indexing):
  v = x.w0; for b = 0 .. 7: { store_u8_checked(out_msg,  0 + b, 32, v & 0xFF); v >>= 8; }
  v = x.w1; for b = 0 .. 7: { store_u8_checked(out_msg,  8 + b, 32, v & 0xFF); v >>= 8; }
  v = x.w2; for b = 0 .. 7: { store_u8_checked(out_msg, 16 + b, 32, v & 0xFF); v >>= 8; }
  v = x.w3; for b = 0 .. 7: { store_u8_checked(out_msg, 24 + b, 32, v & 0xFF); v >>= 8; }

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

// Inline 3-level tail advance for tail39 < 2^39 in Phase 3 Steps 3b and 3c (0 extra call overhead):
// Advances state by tail39 = t_c * 2^29 + t_d * 2^19 + t_r steps under hard caps p3_single/p3_sub/p3_cold.
inline func AdvanceTail39(state, tail39, p3_single, p3_sub, p3_cold):
  t_c = tail39 >> 29; t_d = (tail39 >> 19) & 0x3FF; t_r = tail39 & 0x7FFFF;
  i = 0;
  while lt64(i, t_c):
    if lt64(p3_single, P3_SINGLE_CAP) == 0: return {state, p3_single, p3_sub, p3_cold, 0};
    {state, _} = RunBatch512G(state, 1, 1023); p3_single = add64(p3_single, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_d):
    if lt64(p3_sub, P3_SUB_CAP) == 0: return {state, p3_single, p3_sub, p3_cold, 0};
    {state, _} = RunSub512K(state, 1); p3_sub = add64(p3_sub, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_r):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return {state, p3_single, p3_sub, p3_cold, 0};
    state = EvalStepF_Cold(state); p3_cold = add64(p3_cold, 1); i = add64(i, 1);
  return {state, p3_single, p3_sub, p3_cold, 1};

func RunAttackR24(out_Ma[32], out_Mb[32]):
  // Phase 0: Deterministic construction of BOTH 32 GiB KECCAK_LUT30 and ALL native code images (0 target perms, 0 B advice)
  BuildKeccakLut30();
  BuildCodeImages();

  // Phase 1: Online initialization (all checked stores strictly < 1 MiB << 2 GiB signed i32)
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B=2^29, BATCH_STEPS=2^39, SUPER_STEPS=2^49, MID_MAX=2^16, HI_STEP=2^65)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur; all_nz = 1; lo1 = 0;               // 10-bit wire register lo1[9..0] = 0
      do:
        {cur, all_nz} = RunBatch512G(cur, all_nz, 0);     // exact 2^39 steps (call + 1,024*br_if + ret)
        w        = one_word_load256(concat(LUT30_BASE, 0#20, lo1[9..0])); // 0-gate KECCAK_LUT30[lo1]
        lo1      = w[106..115];                           // w1[42..51] = (lo1 + 1) & 0x3FF
        cont_lo1 = w[116];                                // w1[52]     = (old lo1 != 1023)
      while cont_lo1;                                     // 1 br_if (192 gates)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192); EXACT DP trigger (0 false positives)
        // 4-level exact DP locator (2^49 -> 2^39 -> 2^29 -> 2^19 -> 1; hard cap slow_hits < SLOW_CAP = 7,041):
        if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
        slow_hits = slow_hits + 1;
        sub = blk_start; sub_b = 0; b_found = 0;
        while lt64(sub_b, 1024):                          // Level 1: <= 1,024 RunBatch512G(..., 0) calls (stride 2^39)
          {nxt_sub, sub_nz} = RunBatch512G(sub, 1, 0);
          if eq1(sub_nz, 0): b_found = 1; break;
          sub = nxt_sub; sub_b = add64(sub_b, 1);
        if b_found == 0: return FAIL;
        sub2 = sub; sub_c = 0; c_found = 0;
        while lt64(sub_c, 1024):                          // Level 2: <= 1,024 RunBatch512G(..., 1023) calls (stride 2^29)
          {nxt_sub2, sub_nz2} = RunBatch512G(sub2, 1, 1023);
          if eq1(sub_nz2, 0): c_found = 1; break;
          sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
        if c_found == 0: return FAIL;
        sub3 = sub2; sub_d = 0; d_found = 0;
        while lt64(sub_d, 1024):                          // Level 3: <= 1,024 RunSub512K calls (stride 2^19)
          {nxt_sub3, sub_nz3} = RunSub512K(sub3, 1);
          if eq1(sub_nz3, 0): d_found = 1; break;
          sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
        if d_found == 0: return FAIL;
        y = sub3; s_in = 0; dp_found = 0;
        while lt64(s_in, 524288):                         // Level 4: <= 524,288 EvalStepF_Cold calls (stride 1)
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
            // Exact u128 len2 = cur_trail_blocks * 2^65 + mid * 2^49 + sub_b * 2^39 + sub_c * 2^29 + sub_d * 2^19 + (s_in + 1):
            off_in_super = add64(add64(sub_b << 39, sub_c << 29), add64(sub_d << 19, add64(s_in, 1)));
            lo_part = mid << 49;                          // (mid & 0x7FFF) << 49
            len2.w0 = add64(lo_part, off_in_super); c0 = lt64(len2.w0, lo_part);
            len2.w1 = add64(add64(cur_trail_blocks << 1, mid >> 15), zext64(c0));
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

  // Phase 3: 4-level batched checkpointed binary-search & lockstep collision extraction
  // Reuses g_mem.ckpt1; hard limits p3_batches < P3_BATCH_CAP_128, p3_single < 13,312, p3_sub < 13,312, p3_cold < 6,815,744
  p3_batches = {0, 0}; p3_single = 0; p3_sub = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch512G(..., 0), recording CKPT1[0..511] every 2^72 batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = {0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH_128;
  while eq1(u128_lt(b_cnt, LMAX_BATCH_128), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch512G(t1, 1, 0); p3_batches = u128_add1(p3_batches);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^39-step batch; narrow 2^39 -> 2^29 -> 2^19 -> 1 and break:
      sc_st = t1_prev; c_idx = 0; c_ok = 0;
      while lt64(c_idx, 1024):
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc_nxt, sc_nz} = RunBatch512G(sc_st, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(sc_nz, 0): c_ok = 1; break;
        sc_st = sc_nxt; c_idx = add64(c_idx, 1);
      if c_ok == 0: return FAIL;
      sd_st = sc_st; d_idx = 0; d_ok = 0;
      while lt64(d_idx, 1024):
        if lt64(p3_sub, P3_SUB_CAP) == 0: return FAIL;
        {sd_nxt, sd_nz} = RunSub512K(sd_st, 1); p3_sub = add64(p3_sub, 1);
        if eq1(sd_nz, 0): d_ok = 1; break;
        sd_st = sd_nxt; d_idx = add64(d_idx, 1);
      if d_ok == 0: return FAIL;
      y = sd_st; k = 0;
      while lt64(k, 524288):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(y, match_dp), 1):
          off39 = add64(add64(c_idx << 29, d_idx << 19), add64(k, 1));
          lo_b = b_cnt.w0 << 39; hi_b = (b_cnt.w1 << 39) | (b_cnt.w0 >> 25);
          len1.w0 = add64(lo_b, off39); c0 = lt64(len1.w0, lo_b);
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

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^72 RunBatch512G(..., 0) + AdvanceTail39):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff = diff_len.w1 >> 47;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00007FFFFFFFFFFF};
  rem_batches = {(rem_diff.w0 >> 39) | (rem_diff.w1 << 25), rem_diff.w1 >> 39};
  rem_tail = rem_diff.w0 & 0x0000007FFFFFFFFF;            // < 2^39
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0};
    while eq1(u128_lt(adv, rem_batches), 1):
      if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
      {l_state, _} = RunBatch512G(l_state, 1, 0); p3_batches = u128_add1(p3_batches); adv = u128_add1(adv);
    {l_state, p3_single, p3_sub, p3_cold, adv_ok} = AdvanceTail39(l_state, rem_tail, p3_single, p3_sub, p3_cold);
    if adv_ok == 0: return FAIL;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and 4-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0};
  while eq1(u128_lt(adv0, rem_batches), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch512G(l_cur, 1, 0); p3_batches = u128_add1(p3_batches); adv0 = u128_add1(adv0);
  {l_cur, p3_single, p3_sub, p3_cold, adv_ok} = AdvanceTail39(l_cur, rem_tail, p3_single, p3_sub, p3_cold);
  if adv_ok == 0: return FAIL;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = {0, 0};
  while eq1(u128_lt(chunk, STRIDE_BATCH_128), 1):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {s_cur, _} = RunBatch512G(s_cur, 1, 0); p3_batches = u128_add1(p3_batches);
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch512G(l_cur, 1, 0); p3_batches = u128_add1(p3_batches);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^39-step chunk; lockstep rewind 2^39 -> 2^29 -> 2^19 -> 1:
      sc = s_prev; lc = l_prev; ci = 0; c_hit = 0;
      while lt64(ci, 1024):
        sc_prev = sc; lc_prev = lc;
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc, _} = RunBatch512G(sc, 1, 1023); p3_single = add64(p3_single, 1);
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {lc, _} = RunBatch512G(lc, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(w256_eq(sc, lc), 1): c_hit = 1; break;
        ci = add64(ci, 1);
      if c_hit == 0: return FAIL;
      sd = sc_prev; ld = lc_prev; di = 0; d_hit = 0;
      while lt64(di, 1024):
        sd_prev = sd; ld_prev = ld;
        if lt64(p3_sub, P3_SUB_CAP) == 0: return FAIL;
        {sd, _} = RunSub512K(sd, 1); p3_sub = add64(p3_sub, 1);
        if lt64(p3_sub, P3_SUB_CAP) == 0: return FAIL;
        {ld, _} = RunSub512K(ld, 1); p3_sub = add64(p3_sub, 1);
        if eq1(w256_eq(sd, ld), 1): d_hit = 1; break;
        di = add64(di, 1);
      if d_hit == 0: return FAIL;
      sp = sd_prev; lp = ld_prev; k = 0;
      while lt64(k, 524288):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        sn = EvalStepF_Cold(sp); p3_cold = add64(p3_cold, 1);
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        ln = EvalStepF_Cold(lp); p3_cold = add64(p3_cold, 1);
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

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,191`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 143-bit `KECCAK_LUT30[0..2^{30}-1]` semantics (round-boundary fused `CHI_IOTA_THETA` for `rc in {0, 1}` via exact 1-XOR identity `cit_rc1 = cit_rc0 ^ 0x02210843`, `R0` `D_5`/`AD_15`, `R23` `CHI5_6`, exact 5-op `NotDP3_117`, and the 10-bit `lo0`/`lo1` loop counters including `lo0_start = 1023` single-iteration exit), Phase-0 deterministic `BuildCodeImages()` materialization (`EmitEvalStepF` + `TILE32` aligned word tiling of `RunSub512K` and `RunBatch512G`, read-only/execute-only in Phases 1–3), exact operation counts (`0` Boolean gates + `1,544`/`1,539` `one-word-load256` + `580` `fixed_rotate[64]` + `2`/`10` `move[64]` + `1` `load_immediate[64]` + `9` `not[1]`), self-contained native image sizes (`2,857` B / `2,870` B active + `5×NOP`), strict bijectivity of $M(x)$, peak flat RAM bound (`<= 1,580,547,964,928` B `< 2^{40.5236}` B `<< 2^{63}` B signed `i64` PC), and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-cit-lut30-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) bit-exact cross-check of the verbatim exhibited integer/SWAR `BuildKeccakLut30` body against an independent bit-by-bit reference across `17,463` distinct edge and random 30-bit indices (including all `1,024` `lo10` entries and both `lo0_start = 0` and `lo0_start = 1023` traces) + exhaustive 256-bit single-bit + 16-nibble + monotonicity + pure-Boolean equivalence tests of the decoded 5-op `NotDP3_117` tail; (ii) multiplication/division-free Phase-0 `BuildCodeImages()` emission verification (`EvalStepF_Hot` `2,857` B SHA-256 `ca25c429...`, `EvalStepF_Cold` `2,870` B active SHA-256 `ff8eb716...` / `2,880` B padded SHA-256 `64a866d1...`, exact `2,320` `load_u8` + `48` `load_u64` table reads, and prefix-free decoding of all `4` literal 256-bit prologue/epilogue words including `BR_IF_REL64(-1533840195596)`), `TILE32` alignment (`91,424` B = `2,857` aligned 256-bit words) + 64-copy aligned 256-bit word tiling reconstruction + non-overlapping word-boundary audit, and bit-exact decoded execution of `EvalStepF_Hot` (`48` endpoint states + `8` chained in-place `W_A[0..3]` steps) and `EvalStepF_Cold` (`16` states with non-zero dirty banks) against FIPS-202 `SHA3-256`; (iii) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (iv) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin nibble $\chi^2 \le 60$ on `y[119..134]` (covering all 13 `bucket` bits + low 3 `tag50` bits, measured over all walk outputs unconditioned on DP since `y[119..181]` is disjoint from the DP prefix); (v) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) 1-step and 4-step distinctness, bit balance, and pairwise Hamming distance (`[120, 136]`) across trials `0..3`; and (vi) `u128` 4-level length-packing/splitting edge tests (`mid = 0, 32767, 32768, 65535`, `off_in_super = 2^{49}`) plus mini end-to-end 14-bit 4-level batched Phase-2 (`lo0_start`-parameterized batch + sub-batch + packed 64-bit linear-probing `DP_TABLE` + multi-batch 1-super-block checkpoint stride) + 4-level slow-path + 4-level batched Phase-3 binary-search & lockstep collision extraction across trials `0..23` (asserting `>= 16` checkpoints, `>= 8` binary-search probes exercising both `hi_c` and `lo_c` branches and `>= 8` distinct extracted collisions). Because `KECCAK_LUT30` (`32 GiB`) and the materialized unrolled code (`1.4375 TiB`) exceed the `128 MiB` sandbox RAM, the experiment invokes the exact verbatim `BuildKeccakLut30` integer body on demand during decoded image execution and verifies `TILE32` word tiling on a 64-copy slice; empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_BATCH\_CAP} = 340 \cdot 2^{72}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a $2^{49}$-step super-block), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338558258487652480975110404918189490176$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$ (which fixes all completed trails and every $d_s$ on them):
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP, including merged-trail truncation):** Since $\theta L_{\max} = 24$, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$. Moreover, if the first cross-trail collision occurs at prefix length $a \le L_{\max}$ on trail $\tau_2$ into a completed trail $\tau_1$ at suffix distance $d_s$ to $\mathrm{DP}_1$, trail $\tau_2$ is truncated before reaching $\mathrm{DP}_1$ iff $a + d_s > L_{\max}$ (where $a \sim \mathrm{Geom}(\theta)$ and $d_s \sim \mathrm{Geom}(\theta)$ on fresh steps are conditionally independent); by the filtration union bound over all $\le Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/2$ pairs, $\Pr[a + d_s > L_{\max}] \le \frac{Q_{\mathrm{eff}}^2}{2N}(1 + 24)e^{-24} < 13\,e^{-24} < 40\,e^{-24}$. Summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107e-07$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** Conservatively over all $\le \mathrm{TID\_MAX}$ trails ($\mathbb{E}[\sum L_i(L_i-1)/2] \le \mathrm{TID\_MAX}(1-\theta)/\theta^2$), $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit, including the `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395e-35 < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977e-30 < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Any probe run of length $\ge P_{\max} = 4{,}096$ implies a maximal occupied circular block of length $L \in [4{,}096, 7{,}040]$ containing $L$ items hashed into its $L$ slots. Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289e-36 < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, bounded above by $\sum_{k=0}^{7040} \frac{1}{2}((1 - k/8192)^{-2} - 1) = 21523.51$), at most $21523.51$ expected occupied-slot tag comparisons occur across $\le 7{,}041$ probes, so $\Pr[E_6] \le 21523.51 / 2^{50} = 1.912e-11 < 10^{-10}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 340 * 2^{72}`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^{39})` full calls to `RunBatch512G(..., 0)`; Step 3b executes `<= 9` probes each calling `RunBatch512G(..., 0)` `< 2^{72}` times (`< 9 * 2^{72}`); Step 3c executes `1` alignment (`< 2^{72}`) plus `<= 2^{72}` lockstep pairs (`<= 2 * 2^{72}`), totaling `< L_1 / 2^{39} + 12 * 2^{72}` full calls (and unconditionally `<= 13 * 1,024 = P3_SINGLE_CAP` single-iter `RunBatch512G(..., 1023)` calls, `<= 13 * 1,024 = P3_SUB_CAP` `RunSub512K` calls, and `<= 13 * 524,288 = P3_COLD_CAP` `EvalStepF_Cold` calls across `1` Step-3a + `<= 9` Step-3b + `1` Step-3c align + `2` Step-3c lockstep narrows). Hence `P3_BATCH_CAP = 340 * 2^{72}` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using the exact identity $\sum_{l > L_c} l\,\theta(1-\theta)^{l-1} = \theta^{-1}(1 + \theta L_c)(1-\theta)^{L_c} \le \theta^{-1}(1 + x)e^{-x}$ and the non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{eff}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 1,580,547,964,928` B `< 2^{40.5236}` B `<< 2^{63}` B Signed `i64` PC, `memory_log2_bytes = 40.5236`)

Every byte of Phase-0-materialized native code, lookup table, alignment padding, DP storage, checkpoints, FIPS-202 constants, wire banks, Phase-0 emission/tiling buffers, message buffers, and stack is accounted for simultaneously inside one flat `49,392,123,904`-word (`1,580,547,964,928` B = `1,472.00 GiB = 1.4375 TiB < 2^{40.5236} = 1,580,589,644,609.3` B `<< 2^{63}` B signed `i64` PC) gate-RAM-256 address space. Under `collision-gates-v2`, fixed native instruction dispatch and compile-time wire routing cost `0` gates once materialized in Phase 0 (`BuildCodeImages()`, fully charged in `p0_code_*`), while every byte of materialized unrolled code (`2^{29}` identical copies of `EvalStepF_Hot` inside `RunBatch512G` + `2^{19}` inside `RunSub512K`, plus explicit `64` B prologue/epilogue per function, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+20.5236` bits above the `1 MiB` floor). Unused alignment pads are never read or written.

| Component | Exact / Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Low segment (`[0, 1 MiB)` `<< 2 GiB` signed `i32`): shared `g_mem` (`DP_TABLE[8192]` `65,536` B / `CKPT1[512]` `16,384` B) + `CKPT2[512]` (`16,384` B) + `O(1)` control/builder code, FIPS-202 constants, `out_Ma`/`out_Mb`, `st[25]`, `56` wire banks, scalar stack (`<= 65,536` B) + `EvalStepF_Cold` (`2,880` B) + `EvalStepF_Hot` template (`2,880` B) + `TILE32` (`91,424` B) + unused low-segment pad to `1 MiB` (`803,936` B) | `1,048,576` | Phases 0–3 |
| Phase-0-materialized native `RunSub512K` (`2^{19} = 524,288 × 2,857` B `EvalStepF_Hot` + `64` B prologue/epilogue, exact `46,809,090` words) | `1,497,890,880` | Built Phase 0; read-only Phases 1–3 |
| Phase-0-materialized native `RunBatch512G` (`2^{29} = 536,870,912 × 2,857` B `EvalStepF_Hot` + `64` B prologue/epilogue/loop-footer, exact `47,932,506,114` words) | `1,533,840,195,648` | Built Phase 0; read-only Phases 1–3 |
| Unused alignment pad from end of `RunBatch512G` (`1,535,339,135,104` B) to `KECCAK_LUT30` base (`45 × 32 GiB = 1,546,188,226,560` B) | `10,849,091,456` | Unused (never read/written) |
| Phase-0-built `KECCAK_LUT30[0..1073741823]` (`2^{30} × 32` B at word base `45 × 2^{30}`, bytes `[1,440 GiB, 1,472 GiB)`) | `34,359,738,368` | Built Phase 0; read-only Phases 1–3 |
| **Total Peak Flat Memory (Online + Offline, Zero Unaccounted Holes)** | **`<= 1,580,547,964,928`** | **$< 2^{40.5236} = 1{,}580{,}589{,}644{,}609.3$ B (`1.4375 TiB << 2^{63}` B)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 — including complete Phase-0 construction of both `KECCAK_LUT30` and all native code images (`EvalStepF_Cold`, `EvalStepF_Hot`, `TILE32`, `RunSub512K`, `RunBatch512G`) — is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `45` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). All 1-bit `br_if`, loop back-edge `br`, and `RunBatch512G`/`RunSub512K`/`EvalStepF_Cold` `call`/`return` control ops are priced uniformly at `integer_caps_by_width[64].select = 192`. Let `Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456`, `N_BATCH_P2 = Q_MAIN / 2^39 = 615833884671979359528026112`, `N_BATCH_SLOW_L1 = 7041 * 1024 = 7209984`, `P3_BATCH_CAP = 340 * 2^72 = 1605604604175679372656640`, `N_BATCH_FULL_TOT = N_BATCH_P2 + N_BATCH_SLOW_L1 + P3_BATCH_CAP = 617439489276155038907892736`, `N_SINGLE_TOT = 7041 * 1024 + 13312 = 7223296`, `N_BATCH_CALLS_TOT = N_BATCH_FULL_TOT + N_SINGLE_TOT = 617439489276155038915116032`, `N_SUB_CALLS_TOT = 7041 * 1024 + 13312 = 7223296`, `LO0_ITERS_TOT = N_BATCH_FULL_TOT * 1024 + N_SINGLE_TOT = 632258037018782759841689384960`, `Q_HOT_TOT = LO0_ITERS_TOT * 536870912 + N_SUB_CALLS_TOT * 524288 = 339440948953603661406084759511281696768`, `Q_COLD_SLOW = 7041 * 524288 = 3691511808`, `Q_COLD_TOT = Q_COLD_SLOW + 6815744 = 3698327552`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953603661406084759514980024320`, `MID_BODIES = Q_MAIN / 2^49 = 601400277999979843289088`, `HI_CKPT_CAP = floor(HI_MAX / 2^46) + 1 = 130408`, `N_CODE_BODY_WORDS = (16384 + 16777216) * 2857 = 47979315200`, `N_CODE_WORDS_TOT = N_CODE_BODY_WORDS + 4 = 47979315204`, and `N_CODE_TILES_TOT = 16384 + 16777216 = 16793600`.

### Operation-Capped Categories
- `[LEDGER:C_P0_STORE256]` Phase 0 `BuildKeccakLut30` aligned 256-bit oracle writes at supplied word addresses `concat(0#220, 101101#6, idx[29..0])` (`2^30 = 1,073,741,824` words): `program_enforced_limit` `1073741824` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `BuildKeccakLut30` loop, explicit `lt64` bounds guard, bitwise, fixed-shift, add, compare, and call/return scalar ops (`2^30 * 512 + 1024 = 549,755,814,912 >= 311,385,129,984` literal ops at `<= 290`/iter + exit/call/ret; every op cap `<= 314 << K`): `program_enforced_limit` `549755814912` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P0_CODE_LD64]` Phase 0 `BuildCodeImages` (`EmitEvalStepF` called twice) checked 64-bit reads of `KECCAK_RC[0..23]` (`2 * 24 = 48`): `program_enforced_limit` `48` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_CODE_LD8]` Phase 0 `BuildCodeImages` checked 8-bit reads of `PI_DST`/`RHO` (`2 * 1,160 = 2,320`) plus `TILE32` byte-copy reads from `EVAL_HOT_BUF` (`32 * 2,857 = 91,424`): `program_enforced_limit` `93744` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_CODE_ST8]` Phase 0 `BuildCodeImages` checked 8-bit writes for `EvalStepF_Cold` (`2,880`), `EvalStepF_Hot` (`2,880`), and `TILE32` (`91,424`): `program_enforced_limit` `97184` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P0_CODE_LOAD256]` Phase 0 `BuildCodeImages` aligned 256-bit oracle reads from `TILE32` across `RunSub512K` (`46,809,088`) and `RunBatch512G` (`47,932,506,112`) with explicit `add64` address calculation and `lt64` bounds guards (`N_CODE_BODY_WORDS = 47,979,315,200`): `program_enforced_limit` `47979315200` reads at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_P0_CODE_STORE256]` Phase 0 `BuildCodeImages` aligned 256-bit oracle writes materializing all `4` prologue/epilogue words plus all `47,979,315,200` body words of `RunSub512K` and `RunBatch512G` (`N_CODE_WORDS_TOT = 47,979,315,204`): `program_enforced_limit` `47979315204` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_CODE_SCALAR_K]` Phase 0 `BuildCodeImages` all scalar ops across `EmitEvalStepF` (2 calls), `TILE32` packing, `4` prologue/epilogue writes (incl. `16` inline `load_immediate[64]` forming the `4` `*_W256` literals + `4` `lt64` bounds guards: `<= 2^23 = 8,388,608`), outer tile loops (`N_CODE_TILES_TOT * 32 = 537,395,200`), and inner word-copy loops (`add64` `src_w`/`dst_w`/`j`, `lt64` bounds guards, `eq1`, `br_if`, `br`, `zext256`, moves/immediates: `<= 16` literal ops/word, conservatively budgeted at `64`/word across `N_CODE_WORDS_TOT = 3,070,676,173,056`; every op cap `<= 314 << K`, zero multiplication/division): `program_enforced_limit` `N_CODE_WORDS_TOT * 64 + N_CODE_TILES_TOT * 32 + 8388608 = 3071221956864` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and bounds scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` All non-`K` 64-bit/wire register moves: `EvalStepF_Hot` (`2`/call) + `EvalStepF_Cold` (`10`/call including 4 entry + 2 internal + 4 return) + `RunBatch512G`/`RunSub512K` caller/callee arg & return moves (`<= 24`/call) + Phase-2 `mid` `blk_start = cur` & state updates (`<= 12 * MID_BODIES`) + Phase-3 `t1_prev`/`s_prev`/`l_prev`/counter updates (`<= 16 * (P3_BATCH_CAP + 32)`): `program_enforced_limit` `Q_HOT_TOT * 2 + Q_COLD_TOT * 10 + (N_BATCH_CALLS_TOT + N_SUB_CALLS_TOT) * 24 + MID_BODIES * 12 + (P3_BATCH_CAP + 32) * 16 = 678881897922058777031800050621764788736` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` All non-`K` 64-bit/wire load-immediates: `EvalStepF_Hot` + `EvalStepF_Cold` explicit `R0` `C4 = 0x06` (`1`/call across `Q_EV_TOT`) + Phase-2 `mid` loop header/body constants (`MID_MAX`, `0`, `1`: `<= 8 * MID_BODIES + 4 * HI_MAX`) + `RunBatch512G` call constant arguments (`2 * N_BATCH_CALLS_TOT`) + Phase-3 full-batch loop constants (`<= 16 * (P3_BATCH_CAP + 32)`): `program_enforced_limit` `Q_EV_TOT + MID_BODIES * 8 + HI_MAX * 4 + N_BATCH_CALLS_TOT * 2 + (P3_BATCH_CAP + 32) * 16 = 339440948954869041297234440238041283072` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit 2-byte `ROT_B_WA` + 3-byte `ROT_B_D` `fixed_rotate[64]` ops (`25` in `R0` + `550` in `R1..R22` + `5` in `R23` = `580`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 580 = 196875750393090123615529160518688414105600` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` separate `NOT1` inversions (`5` `R0` padding/restoration flips + `4` `R23` `NOT1_WA0` round-constant flips = `9`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 9 = 3054968540582432952654762835634820218880` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT30[0..1073741823]` oracle reads (`1,539`/call across `Q_EV_TOT` + `5`/call exact `NotDP3_117` across `Q_HOT_TOT` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all addresses in `45*2^30..46*2^30-1`): `program_enforced_limit` `Q_EV_TOT * 1539 + Q_HOT_TOT * 5 + LO0_ITERS_TOT + N_BATCH_P2 = 524096825184996927081898323430311883323392` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch512G` inner `lo0` loop 1-bit `br_if` back-edge across all full (`1,024` iters) and single-iter (`lo0_start = 1023`, `1` iter) calls (`LO0_ITERS_TOT = 632258037018782759841689384960`): `program_enforced_limit` `632258037018782759841689384960` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` Shared `RunBatch512G` + `RunSub512K` `call_overhead` + `return` control ops across all calls (`(N_BATCH_CALLS_TOT + N_SUB_CALLS_TOT) * 2 = 1234878978552310077844678656`): `program_enforced_limit` `1234878978552310077844678656` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 615833884671979359528026112`): `program_enforced_limit` `615833884671979359528026112` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 601409454639963973840896`): `program_enforced_limit` `601409454639963973840896` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 601400277999979843289088`): `program_enforced_limit` `601400277999979843289088` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`: `3 * MID_BODIES + 2 * HI_MAX = 1804219187279907790970880`): `program_enforced_limit` `1804219187279907790970880` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 3007028919919851608100864` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops (`(HI_MAX + 1) * 32 + HI_CKPT_CAP * 128 = 293652479492194350112`): `program_enforced_limit` `293652479492194350112` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 normal (`cidx < CKPT_COUNT`) `CKPT2[cidx]` checkpoint `store_u64_checked` writes at the `else` branch only (since `cur_trail_blocks` starts at `0`, increments by `1` at most once per `hi < HI_MAX`, and resets only to `0`, the `(cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0` trigger fires at most `floor(HI_MAX / CKPT_STRIDE_HI) = 130,407 <= HI_CKPT_CAP = 130,408` times, so normal checkpoint writes execute `<= HI_CKPT_CAP * 4 = 521632` stores; truncation-reset `CKPT2[0]` writes are disjoint and charged in `p2_dp_stores64`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 4-level slow-path guard (`7,042 * 64`, covering `<= 7,041` entries plus the at-most-1 terminal `slow_hits == SLOW_CAP` abort check), Level-1 `sub_b` (`7,209,984 * 32`), Level-2 `sub_c` (`7,209,984 * 32`), Level-3 `sub_d` (`7,209,984 * 32`), and Level-4 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control `<= 256` ops/step across `Q_COLD_SLOW`): `program_enforced_limit` `7042 * 64 + 7209984 * 96 + 3691511808 * 256 = 945719632000` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`<= DP_MAX = 7,040`, gated by `dp_count < DP_MAX`) plus **all** Phase-2 trail-reset `CKPT2[0]` writes across **both** the DP-driven reset path **and** the checkpoint-truncation reset path: every execution of either trail-reset `CKPT2[0]` write is preceded by `cur_tid = cur_tid + 1; if cur_tid >= TID_MAX: return FAIL;` (`cur_tid` initializes to `0` in Phase 1 and is never decremented), strictly enforcing combined trail-reset writes `<= TID_MAX - 1 = 8,190 < TID_MAX = 8,191` (`<= 8,191 * 4 = 32,764` stores): `program_enforced_limit` `7040 + 8191 * 4 = 39804` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset scalar ops (`7041 * 262144 = 1845755904`, `64` ops per probe iteration across `P_MAX = 4,096` including all shifts/immediates/bounds checks + post-loop ops): `program_enforced_limit` `1845755904` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-full-batch branchless `u128_add1` 64-bit additions (`(P3_BATCH_CAP + 32) * 4 = 6422418416702717490626688`): `program_enforced_limit` `6422418416702717490626688` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-full-batch `u128_lt` 64-bit unsigned compares (`(P3_BATCH_CAP + 32) * 2 = 3211209208351358745313344`): `program_enforced_limit` `3211209208351358745313344` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-full-batch `u128_lt` 64-bit inequalities (`(P3_BATCH_CAP + 32) * 2 = 3211209208351358745313344`): `program_enforced_limit` `3211209208351358745313344` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-full-batch `u128_add1` carry (`2`) + `u128_eq`/`w256_eq` (`<= 2`) 64-bit zero-equality checks (`(P3_BATCH_CAP + 32) * 4 = 6422418416702717490626688`): `program_enforced_limit` `6422418416702717490626688` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-full-batch `u128_eq`/`w256_eq` 64-bit XOR ops (`(P3_BATCH_CAP + 32) * 4 = 6422418416702717490626688`): `program_enforced_limit` `6422418416702717490626688` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-full-batch `u128_eq`/`w256_eq` 64-bit OR reduction ops (`(P3_BATCH_CAP + 32) * 3 = 4816813812527038117970016`): `program_enforced_limit` `4816813812527038117970016` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-full-batch outer 1-bit predicate tests (`(P3_BATCH_CAP + 32) * 4 = 6422418416702717490626688`): `program_enforced_limit` `6422418416702717490626688` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_EXT64]` Phase 3 per-full-batch `u128_add1` carry zero-extensions `zext64(c0)` (`(P3_BATCH_CAP + 32) * 2 = 3211209208351358745313344`): `program_enforced_limit` `3211209208351358745313344` ops at `integer_caps_by_width[64].extend` (`0`).
- `[LEDGER:C_P3_BR]` Phase 3 per-full-batch 1-bit `br_if`/`br` control ops (`<= 9` literal: `4` inside 2× `u128_lt` + `4` outer branches + `1` back-edge `br`, conservatively widened to `12`/batch: `(P3_BATCH_CAP + 32) * 12 = 19267255250108152471880064`; `RunBatch512G` `call`/`return` charged in `batch_sub_call_ret`): `program_enforced_limit` `19267255250108152471880064` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80` short-circuit, conservatively widened to `160` covering even eager evaluation of both `?:` arms across all `9` probes + Step 3c): `program_enforced_limit` `160` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`64`) & `HashComplete32` (`64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 6,815,744 * 64 = 436,207,616` scalar/control/call/ret ops) + Level-2/3 sub-loops (`<= (13,312 + 13,312) * 64 = 1,703,936`) + inline `AdvanceTail39`, `CKPT1` updates, outer binary search, `u128_sub`, `EncodeMessage32`, `HashComplete32`, and `VerifyCompleteCollision` scalar ops (`<= 438,960,128`): `program_enforced_limit` `438960128` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_rot64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `45` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 37.2`, fully included inside `B`):**
  - `p0_lut_store256` (`1,073,741,824 × 0`): `0` gates
  - `p0_scalar_K` (`549,755,814,912 × 6,375`): `3,504,693,320,064,000` gates
  - `p0_code_ld64` (`48 × 14,010`) + `p0_code_ld8` (`93,744 × 14,010`) + `p0_code_st8` (`97,184 × 28,303`): `4,064,624,672` gates
  - `p0_code_load256` (`47,979,315,200 × 0`) + `p0_code_store256` (`47,979,315,204 × 0`): `0` gates
  - `p0_code_scalar_K` (`3,071,221,956,864 × 6,375`): `19,579,039,975,008,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 23,083,737,359,696,672$ gates $\implies G_{\mathrm{prep}} / D(24) = 157160521239.76492\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 37.193448\ldots \le 37.2$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`632,258,037,018,782,759,841,689,384,960 × 192`): `121,393,543,107,606,289,889,604,361,912,320` gates (`99.7004%` of `B`)
  - `batch_sub_call_ret` (`1,234,878,978,552,310,077,844,678,656 × 192`): `237,096,763,882,043,534,946,178,301,952` gates (`0.1947%` of `B`)
  - `p2_lo1_branch` (`615,833,884,671,979,359,528,026,112 × 192`): `118,240,105,857,020,037,029,381,013,504` gates (`0.0971%` of `B`)
  - `p3_*` per-full-batch control (`9` categories): `8,477,592,310,047,587,087,627,228,160` gates (`0.0070%` of `B`)
  - `p2_mid_*` (`4` categories): `920,150,051,127,795,972,720,857,088` gates (`0.0008%` of `B`)
  - All remaining categories (`p0_*`, `p1_*`, `p2_hi_*`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `1,872,034,585,890,425,559,600,608` gates (`0.0000%` of `B`)
  - **Exact Sum:**
    $$B = 121,758,279,591,741,114,735,065,828,913,632\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 8.28964321839196\ldots \times 10^{26},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 89.421440477341,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 89.421440477341 + \max(0,\, 40.5236 - 20) = 109.945040477341.$$
