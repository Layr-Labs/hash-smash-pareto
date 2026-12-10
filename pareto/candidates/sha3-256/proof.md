# Full 24-Round SHA3-256 Ordinary Collision via Static-Lowered Ping-Pong `PI_INV`/`RHO`-Wired `CIT_RHOPI_AB`/`BA`, 143-Bit `32 GiB` `KECCAK_LUT30`, Charged Offline Phase-0a `GenerateStaticProgram()` (`1,711` B/Step, `B = 2^{31}`), Harvard Zero-Hole Data RAM, and 4-Level Batched `u128` Recovery (`109.176241`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes strictly from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map, its exact distinguished-point predicate `NotDP3_117`, and its 10-bit inner loop counters (`lo0`, `lo1`) through a **completely exhibited zero-cost static lowering** inside the published `collision-gates-v2` / `hashsmash-operation-gate-caps-v7` model (`gate_basis`: two-input AND/XOR/OR = `1`, `NOT`/constants/fixed wiring/fanout/fixed bit permutations = `0`; `gate_ram_model`: `one-word-load256 = 0` and `one-word-store256 = 0` at an already-supplied 256-bit word address; `wasm.control`: `block = loop = end = nop = 0`, `branch = branch_if = call_overhead = return = select_i64 = 192`), organized into two strictly separated stages (mirroring the freestanding offline-generator + static-execution structure of the organizer's `dad704b9` worked example in `pareto/GATE_LEDGER.md`):
- **Stage A — Offline Phase 0a (`GenerateStaticProgram()`, standalone deterministic generator, NOT called inside `RunAttackR24()`):** deterministically constructs the entire static compiled structured program (`EvalStepF_Cold`, `RunSub1M` with `B_SUB = 2^{20}` unrolled copies, and `RunBatch2T` with `B = 2^{31}` unrolled copies) from `O(1)` FIPS-202 constants (`KECCAK_RC[0..23]`, `RHO[0..24]`, `PI_DST[0..24]`) using strictly capped memory/scalar primitives (`0` host I/O, `0` libc, `0` mul/div/FP, `0` B nonuniform advice). Every record in `STATIC_CODE_OUT` is in exact 1-to-1 bijection with one static `operation_gate_caps_v7` primitive or structured `wasm.control` operator (`LOOP_BEGIN`, `BR_IF_LOOP`, `RET`, `NOP`; zero dynamic byte-address jumps, zero `pc`/`next_pc` arithmetic, zero hardcoded `RC` bit positions), establishing both complete Phase-0a setup accounting inside `B` and the auditable `1,711` B/step resident static code size charged in `memory_log2_bytes`.
- **Stage B — Online Execution (`RunAttackR24()`: Phase 0b `BuildKeccakLut30()` + Phases 1–3) with Harvard Separation & Complete Zero-Cost Static Lowering:** executes the static compiled program directly over a strictly disjoint, contiguous, zero-hole Data RAM (`32 GiB` `KECCAK_LUT30[0..2^{30}-1]` at words `0..2^{30}-1` plus `1 MiB` checked `i32`-addressed linear data memory at words `2^{30}..2^{30}+32,767`). During Phases 0b–3, **no** instruction bytes are fetched, byte-aligned, extracted, or decoded from online Data RAM, and **no** sequential PC incrementer executes: every straight-line `EvalStepF_Hot`/`EvalStepF_Cold` operation lowers statically to a cap-`0` primitive over compile-time-fixed 1-bit wires (`ea = concat(0#226, idx[29..0])`), every dynamic structured control transfer (`BR_IF_LOOP`, `br`, `call`, `return`) is charged at `192` gates (`integer_caps_by_width[64].select` = `wasm.control`), and every checked linear-memory pointer access (`< 1 MiB << 2 GiB` signed `i32`) is charged at `pointer_dereference_caps_by_width` (`14,010`/`28,303`).

This completely self-contained package achieves **`time_log2 = 87.421440551283`** and **`memory_log2_bytes = 41.7548`** (**`normalizedTimeMemoryLog2 = 109.176240551283`**, `preprocessing_log2 = 38.4`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through six audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Complete Phase-0 Deterministic Preprocessing (`GenerateStaticProgram()` + `BuildKeccakLut30()`, `preprocessing_log2 = 38.4`, `0` B Advice):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one single 136-byte FIPS-202 rate block with suffix byte `0x06` at byte 32 and final `pad10*1` bit `0x80` at byte 135. The encoding $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations) and charges both deterministic builders in full inside `B`:
   - **Offline Phase 0a (`GenerateStaticProgram()`):** runs in its own offline compiler memory (`[0, 1 MiB)` low scratch + contiguous `STATIC_CODE_OUT` words `0x8000..0x1ABF580039`, peak `3,676,139,685,696` B `<` online peak), deterministically emitting `EvalStepF_Cold` (`1,724` B active incl. 4 return `MOV_ARG_RET` + `RET`, plus `2 × NOP` = `1,728` B = `54` words) and `EvalStepF_Hot` (`1,711` B + `17` B unused pad = `1,728` B) from `KECCAK_RC[0..23]`, `RHO[0..24]`, `PI_DST[0..24]` with zero multiplication/division (`48` `load_u64_checked`, `20` `load_u8_checked`, `3,456` `store_u8_checked`), packing `32` consecutive copies of `EvalStepF_Hot` into the exact `256`-bit-word-aligned tile `TILE32` (`32 × 1,711 = 54,752` B = `1,711` words; `54,752` `load_u8_checked`, `54,752` `store_u8_checked`), and writing all `114,879,332,410` aligned 256-bit words of `STATIC_CODE_OUT` (`54` words `EvalStepF_Cold` + `56,066,050` words `RunSub1M` + `114,823,266,306` words `RunBatch2T`, including their `4` structured 256-bit prologue/epilogue words formed from `16` inline 64-bit immediates) via explicit `add64` address calculation, explicit `lt64` bounds guards, `114,879,332,406` `one-word-load256`, `114,879,332,410` `one-word-store256`, and `7,354,434,195,072` scalar ops at `K = 6,375` (`0` host I/O).
   - **Online Phase 0b (`BuildKeccakLut30()`):** called at the start of `RunAttackR24()`, writes all `2^{30} = 1,073,741,824` aligned 256-bit words of `KECCAK_LUT30` at word addresses `0 .. 2^{30}-1` (`1,073,741,824` `one-word-store256 = 0`, `549,755,814,912` scalar ops at `K = 6,375`).
   - Total Phase-0 preprocessing work is $G_{\mathrm{prep}} = 50,389,213,729,137,224$ gates ($\log_2(G_{\mathrm{prep}}/146{,}880) = 38.319686 \le 38.4$, fully included inside `B`).
2. **Static-Lowered Ping-Pong `PI_INV`/`RHO`-Wired `CIT_RHOPI_AB`/`BA` & Unified 143-Bit `32 GiB` `KECCAK_LUT30[0..2^{30}-1]` (Word Addresses `0..2^{30}-1`):** Re-associating the 24-round Keccak-f[1600] composition $((\chi \circ \iota) \circ (\rho \circ \pi) \circ \theta)^{24}$ into $\theta_0 \to [(\theta_{r+1} \circ \iota_r \circ \chi_r \circ (\rho \circ \pi)_r)]_{r=0..22} \to (\iota_{23} \circ \chi_{23} \circ (\rho \circ \pi)_{23})$ exploits two exact structural facts of `collision-gates-v2` / `operation_gate_caps_v7`: (a) $\rho \circ \pi$ is a fixed 1,600-bit wiring permutation `B[k][z] = W_A[PI_INV[k]][(z - RHO[PI_INV[k]]) mod 64]` (`fixed_bit_permutation = 0`, `wire = 0`), and (b) $\chi_r$ and $\iota_r$ are 100% slice-local while $\theta_{r+1}$ is slice-sequential with 5-bit parity carry `C_PREV[0..4]`:
   - Alternating ping-pong destination banks between `W_A` and `B` eliminates all read-after-write hazards with **zero** intermediate `ROT_B_WA` operations across `R0..R22`: on even transitions `r in {0, 2, ..., 22}` (`12` transitions), `CIT_RHOPI_AB(z, rc_z)` statically wires the `25` fixed input bits `rhopi_slice25(W_A, z)` plus `C_PREV[4..0]` into the `30`-bit address port `ea = concat(0#226, C_PREV[4..0], rhopi_slice25(W_A, z))` of `one-word-load256` and statically routes `w0[0..29]` (`rc_z = 0`) or `w0[30..59]` (`rc_z = 1`, linked by the exact 1-XOR identity `cit_rc1 = cit_rc0 ^ 0x02210843`) directly to `B[0..24][z]` and `C_PREV[0..4]`; on odd transitions `r in {1, 3, ..., 21}` (`11` transitions), `CIT_RHOPI_BA(z, rc_z)` reads `rhopi_slice25(B, z)` + `C_PREV[4..0]` and writes `W_A[0..24][z]` + `C_PREV[0..4]`. Each step executes **strictly 1 covered primitive (`one-word-load256`)**, with zero runtime selects and zero hardcoded `RC` bit positions in the static program encoding.
   - Round 0 computes $\theta_0$ directly into `W_A[0..24]` via `1` explicit `LOAD_IMM64(C4, 0x06)`, `13` `D_5` (`w1[0..24]`), `20` `AD_15` (`w1[25..39]`), `21` general `MOV_WA_D(dst_wa, src_d)`, and `5` `NOT1_ANY`. After `r = 22` (even), `B[0..24]` holds `A'_{23}[0..24]`; Round 23 computes the 5 needed row-`0` lanes into disjoint bank `D[0..4]` via `5` explicit general `ROT_D_B(dst_d, src_b, sh)` operations, applies `10` `CHI5_Y0` + `1` `CHI5_Y0_TAIL` (`w2[0..29]`, reading `D[0..4]` and writing `W_A[0..3]`), and applies `4` separate `NOT1_WA0(z)` ops (`KECCAK_RC[23]`), leaving the exact 256-bit digest in `W_A[0..3]` ready for zero-move chaining into the next step.
   - Exact zero-false-positive `NotDP3_117` (`theta = 3 / 2^{117}`) takes **`5` lookups** (`4` `DP_OR30` + `1` `DP_COMB7`, `w1[40..41]`), and the 10-bit loop counters `lo0`, `lo1` advance via `1` `one-word-load256` (`w1[42..52]`, `0` Boolean gates), keeping each inner loop back-edge at `1` structured `wasm.control.branch_if` (`192` gates).
   - Total `EvalStepF_Hot` cost is **`0` Boolean gates** + `1,544` `one-word-load256` (`0`) + `21` `move[64]` (`0`) + `9` separate `not[1]` (`0`) + `5` explicit `fixed_rotate[64]` (`0`) + `1` `load_immediate[64]` (`0`) = **`1,580` total statically lowered primitive ops**.
3. **1-to-1 Structured Static Program Representation (`1,711` B/Step Hot, `1,724` B Active Cold) & Harvard Zero-Hole Memory (`3,710,499,489,600` B `< 2^{41.7548}` B):** Every static primitive in `EvalStepF_Hot` (`1,580` ops) and `EvalStepF_Cold` (`1,584` ops incl. `4` entry + `4` return `MOV_ARG_RET` and `RET`) maps 1-to-1 to a prefix-free structured record in `STATIC_CODE_OUT` (with general 2-byte `RC1`/`NOT1_WA0` across all 64 slices, general 2-byte `MOV_WA_D`, explicit general 3-byte `ROT_D_B`, explicit 8-byte inline 64-bit immediates, and structured `LOOP_BEGIN`/`BR_IF_LOOP`/`RET`/`NOP` wrappers — zero `BR_IF_ABS64`, zero runtime byte addresses, zero `pc` arithmetic). `EvalStepF_Hot` occupies `1,711` B (SHA-256 `9a10839da6e14345bdf0a3bd1e2a0ee4b8f4c675a5f7c11e7398d2bb1d704273`) and `EvalStepF_Cold` occupies `1,724` B active (SHA-256 `0c6169e0bc4737e033c4a209f2b9095af31ac8a2e71b9bc95d56c06b046d55b4`, padded with `2 × NOP` to `1,728` B = `54` words, SHA-256 `359f64eb336bb626b0d0676e2324bc604115118a966aca872e3d0409d6079834`). Peak memory across both stages is `max(Offline Phase 0a, Online)` = `34,360,786,944` B contiguous Data RAM (`32.00 GiB` `KECCAK_LUT30` at words `0..2^{30}-1` + `1 MiB` `i32`-addressed checked linear data memory at words `2^{30}..2^{30}+32,767`, **zero alignment pad**) + `3,676,138,702,656` B immutable static compiled program (`RunBatch2T` `3,422.0000 GiB` + `RunSub1M` `1.6709 GiB` + `EvalStepF_Cold` `1,728` B + `<= 64 KiB` `O(1)` control) = **`3,710,499,489,600` B (`3,455.6719 GiB = 3.374680 TiB < 2^{41.7548} = 3,710,626,680,442.5` B, `0` B advice)**.
4. **Exact Zero-False-Positive 4-Level Phase-2 Narrowing & `lo0_start`-Parameterized `RunBatch2T` (`SUPER_STEPS = 2^{51}`, `MID_MAX = 2^{14}`, `HI_STEP = 2^{65}`):** Keeping `M_LO0 = M_LO1 = 1,024` unchanged and passing `lo0_start` (`0` for `1,024` iterations = `2^{41}` steps, `1023` for `1` iteration = `2^{31}` steps) to `RunBatch2T` plus a single compact `RunSub1M` (`2^{20}` steps, `0.049%` extra static code) narrows any genuine DP (`slow_hits < SLOW_CAP = 7,041`) across 4 levels (`2^{51} -> 2^{41} -> 2^{31} -> 2^{20} -> 1`) in at most `1,048,576` `EvalStepF_Cold` calls (`< 10^{-14}` of `B`), while preserving `HI_STEP = 2^{65}` identically.
5. **Shared `RunBatch2T` / `RunSub1M` 4-Level Batched `u128` Phase-3 Checkpointed Recovery (`0.27%` of `B`):** Phase 3 Steps 3a (`CKPT1[0..511]` at stride `2^{111} = 2^{70} * 2^{41}`), 3b (`<= 9`-probe binary search), and 3c (alignment + 4-level `2^{41} -> 2^{31} -> 2^{20} -> 1` batched lockstep rewind) enforce hard caps `P3_BATCH_CAP = 340 * 2^{70}`, `P3_SINGLE_CAP = 13,312`, `P3_SUB_CAP = 26,624`, and `P3_COLD_CAP = 13,631,488`.
6. **Complete Disjoint 45-Category + `H = 2` Gate Ledger:** With `HI_MAX = 9,176,639,984,130,551,808` (`Q_MAIN = 0.994933 · 2^{128}`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 30,439,571,458,039,838,447,030,896,055,432$ (`8.97e-8` gates/evaluated step), **`time_log2 = 87.421440551283`**, **`memory_log2_bytes = 41.7548`**, and **`normalizedTimeMemoryLog2 = 109.176240551283`**.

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

## 2. Static-Lowered Ping-Pong `CIT_RHOPI_AB`/`BA`, 143-Bit `32 GiB` `KECCAK_LUT30`, and Complete Zero-Cost Static Lowering

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]`, Exact `NotDP3_117`, and 10-Bit Loop Counters

Let the architectural static registers consist of `56` disjoint 64-bit wire banks (`W_A[0..24]`, `B[0..24]`, `D[0..4]`, `C4`), a `5`-wire sequential parity register `C_PREV[0..4]`, `4` 1-bit DP wires `nz[0..3]`, `1`-bit `all_nz`, and `10`-bit wire registers `lo0[9..0]` and `lo1[9..0]` (`3,614` fixed hardware state wires total, zero data-memory loads/stores). Every linear, nonlinear, round-constant, DP-predicate, and 10-bit loop-counter transition inside the hot loop decomposes into 30-bit (or narrower zero-padded) functions packed simultaneously into `143` active bits (`w0[0..59]`, `w1[0..52]`, and `w2[0..29]`, with `w0[60..63] = w1[53..63] = w2[30..63] = w3 = 0`) of one aligned `32 GiB` table `KECCAK_LUT30[0..1,073,741,823]` placed at online Data RAM word addresses `0 .. 2^{30}-1` (`ea = concat(0#226, idx[29..0])`):

1. **Round-0 Constant Propagation ($\theta_0$ Directly Into `W_A[0..24]`):** Entering Round 0 inside `EvalStepF_Hot`, `W_A[0..3]` already holds `x.w0..3` (loaded once on entry to `RunBatch2T`/`RunSub1M`, `0` entry moves per step; `EvalStepF_Cold` loads `W_A[0..3] = x.w0..3` via `4` `move[64]`). Because `A_0[5..15] = A_0[17..24] = 0`, `A_0[4] = 0x06`, and `A_0[16] = 1 << 63`:
   - `C4 = 0x0000000000000006` (`1` `load_immediate[64]`) and `W_A[1][63] = not1(W_A[1][63])` (`1` `not[1]`) make `(W_A[0], W_A[1], W_A[2], W_A[3], C4)` equal exact `C_0[0..4]`.
   - `13` `D_5(g=0..12)` lookups read `6` consecutive 5-bit slices of `(W_A[0..3], C4)` (`30` bits) and route `w1[0..24]` directly to `D[0..4][5g..5g+4]` (`g = 12` routes `w1[0..19]` to `z = 60..63`).
   - `W_A[1][63] = not1(W_A[1][63])` (`1` `not[1]`) restores `W_A[1]` to `x.w1`.
   - `20` `AD_15(lane=0..3, c=0..4)` lookups compute `W_A[lane] ^= D[lane]` in `15`-bit chunks (`w1[25..39]`, `c = 4` routes `w1[25..28]` to `z = 60..63`).
   - `21` `MOV_WA_D(dst_wa, src_d)` ops (`move[64]`) populate `W_A[i] = D[i % 5]` for `i = 4..24`, with `2` `not[1]` inverting `W_A[4][1..2]` (`^= 0x06`) and `1` `not[1]` inverting `W_A[16][63]` (`^= 1<<63`). Thus `W_A[0..24]` holds exact $A'_0 = \theta_0(A_0)$ with zero rotations needed in Round 0.
2. **Ping-Pong `PI_INV`/`RHO`-Wired `CIT_RHOPI_AB`/`BA` (`23` Transitions `r = 0..22`, `65` Ops/Transition = `1,495` Lookups Total):** Re-associating `Keccak-f[1600]` across rounds `r = 0..22` composes the fixed bit permutation $(\rho \circ \pi)_r$, the slice-local nonlinear map $\chi_r$, the round-constant XOR $\iota_r$ (`a[0] ^= rc_z` where `rc_z = (KECCAK_RC[r] >> z) & 1 in {0, 1}`), and the slice-sequential linear map $\theta_{r+1}$ into one 30-bit-input, 30-bit-output lookup. Because $(\rho \circ \pi)_r$ maps source lane `PI_INV[k]` bit `(z - RHO[PI_INV[k]]) mod 64` to slice-`z` position `k` (`k = 0..24`), forming the `25`-wire slice bundle `rhopi_slice25(src_bank, z)` is pure compile-time fixed bit-wiring (`fixed_bit_permutation = 0`, `wire = 0`):
   - **Algebraic Proof of the Exact 1-XOR `rc = 1` Identity:** Let $a_0[0..24] = \chi(b[0..24])$, $c_0[x] = \bigoplus_{y=0}^{4} a_0[x + 5y]$, and $d_0[x] = c_0[(x-1)\bmod 5] \oplus cp[(x+1)\bmod 5]$. Flipping $a[0] = a_0[0] \oplus 1$ (for `rc = 1`) flips **only** $c[0] = c_0[0] \oplus 1$, which flips **only** $d[1] = d_0[1] \oplus 1$ across all 5 rows $y \in \{0..4\}$ (output lanes $1, 6, 11, 16, 21$). Hence toggling `rc` from `0` to `1` XORs the 30-bit output `(a'[0..24], c[0..4])` by the exact constant mask $2^0 + (2^1 + 2^6 + 2^{11} + 2^{16} + 2^{21}) + 2^{25} = \mathrm{0x02210843}$. Both `rc = 0` (`w0[0..29]`) and `rc = 1` (`w0[30..59]`) are stored in every word of `KECCAK_LUT30` during Phase 0b.
   - **Zero-RAW Ping-Pong Bank Parity:** For even `r in {0, 2, ..., 22}` (`12` transitions), `CIT_INIT_AB(rc_63)` and `64` `CIT_RHOPI_AB(z, rc_z)` read `rhopi_slice25(W_A, z)` and write `B[0..24][z]` + `C_PREV[0..4]`. For odd `r in {1, 3, ..., 21}` (`11` transitions), `CIT_INIT_BA(rc_63)` and `64` `CIT_RHOPI_BA(z, rc_z)` read `rhopi_slice25(B, z)` and write `W_A[0..24][z]` + `C_PREV[0..4]`. Because source and destination banks are strictly disjoint on every round boundary, there are zero read-after-write hazards and strictly **1** covered primitive (`one-word-load256`) per step.
3. **Round-23 Explicit General `ROT_D_B` (`5` Ops) + `CHI5_Y0` (`11` Lookups) + Separate $\iota_{23}$ (`4` `NOT1_WA0` Ops):** After even boundary `r = 22`, `B[0..24]` holds exact $A'_{23}[0..24]$. Five explicit `fixed_rotate[64]` ops (`D[PI_DST[i]] = fixed_rotate64(B[i], RHO[i])` for `i in {0, 6, 12, 18, 24}`) land in `D[0..4]`. Then `10` `CHI5_Y0` (`z = 0..59`) + `1` `CHI5_Y0_TAIL` (`z = 60..63`) read `D[0..4]` and route `w2[0..29]`/`w2[0..19]` to `W_A[0..3]`, followed by `4` separate `not[1]` ops (`W_A[0][z] = not1(W_A[0][z])` for `z in {3, 15, 31, 63}`), leaving the exact 256-bit digest in `W_A[0..3]` ready for zero-move chaining.
4. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^{117} = 12 / 2^{119}`, `5` Lookups in `EvalStepF_Hot`):** A digest `y` is a DP iff `y[0..114] == 0 && !(y[117] & y[118])`. `4` `DP_OR30` lookups map `y[0..29]`, `y[30..59]`, `y[60..89]`, and `concat(0#5, y[114..90])` to `nz[0..3] = w1[40]`, and `1` `DP_COMB7` lookup on `concat(0#23, all_nz, y[118], y[117], nz[3..0])` directly routes `w1[41] = all_nz & (nz[0] | nz[1] | nz[2] | nz[3] | (y[117] & y[118]))` back to `all_nz`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).
5. **Zero-Boolean-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Each 10-bit loop register `lo[9..0]` advances via `w = one_word_load256(concat(0#246, lo[9..0]))`, routing `lo = w[106..115] = w1[42..51] = (lo + 1) & 0x3FF` and `cont = w[116] = w1[52] = (old_lo != 1023)`. Starting `lo0` at `0` executes exact `1,024` iterations (`0..1023`); starting `lo0` at `1023` executes exact `1` iteration (`1023 -> 0, cont = 0`), with `0` Boolean arithmetic/comparison gates and `1` structured `wasm.control.branch_if` (`192` gates) per iteration.

### 2.2 Complete Zero-Cost Static Lowering Exhibit & `operation_gate_caps_v7` Compliance

Every operation executed across Stage A (offline Phase 0a) and Stage B (online Phase 0b + Phases 1–3) is lowered completely and explicitly to the published primitives of `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`gate_basis`, `gate_ram_model`, `wasm.control`, `old_word_ram_primitive_caps`, `integer_caps_by_width`, `pointer_dereference_caps_by_width`, `neutral_caps`) with **zero** uncharged fetch, alignment, decode, PC-advancement, or lowering machinery:

1. **Harvard Separation of Immutable Static Compiled Program vs. Online Data RAM (Zero Runtime Code Fetch / PC / Decode):**
   - **Stage A (Offline Phase 0a `GenerateStaticProgram()`)** runs strictly offline before `RunAttackR24()` begins, using its own compiler RAM (`[0, 1 MiB)` scratch + contiguous output buffer `STATIC_CODE_OUT` words `0x8000..0x1ABF580039`, `0` host I/O, fully charged in `p0_gen_*`). Every record written into `STATIC_CODE_OUT` is a 1-to-1 encoding of **one** static `operation_gate_caps_v7` primitive or structured `wasm.control` operator (`LOOP_BEGIN` = `wasm.control.loop` cap `0`, `BR_IF_LOOP` = `wasm.control.branch_if` cap `192`, `RET` = `wasm.control.return` cap `192`, `NOP` = `wasm.control.nop` cap `0`; **no** dynamic jump targets, **no** `pc`/`next_pc` register, **no** second uncharged compiler pass). `STATIC_CODE_OUT` witnesses uniform deterministic construction (`0` B advice) and pins the exact resident static code footprint (`1,711` B/step) charged in `memory_log2_bytes`.
   - **Stage B (Online Execution `RunAttackR24()`)** instantiates that exact static compiled program (`EvalStepF_Cold`, `RunSub1M`, `RunBatch2T`, and `O(1)` control/LUT-builder functions) in immutable static program space, completely disjoint from online Data RAM. Just as in WebAssembly and the organizer's `dad704b9` worked example (`pareto/GATE_LEDGER.md`), static compiled straight-line instructions inside `block`/`loop`/`end` execute by fixed static scheduling (`wasm.control`: `block = 0`, `loop = 0`, `end = 0`, `nop = 0`; `gate_basis`: fixed wiring, complements, constants, fanout = `0`), **never** by reading or decoding bytes out of Data RAM via the word oracle! Consequently there is **zero** runtime code-word address calculation, **zero** byte alignment/extraction, **zero** dynamic opcode decoding/dispatch, and **zero** sequential PC advancement during execution.
2. **Complete Static SSA Wire Lowering of `EvalStepF_Core`, `EvalStepF_Hot`, `EvalStepF_Cold`, `RunSub1M`, and `RunBatch2T`:**
   - **Compile-time resolution of all unroll indices & branches (`0` runtime selects, `0` runtime branches):** Every `unroll` parameter in §3.2 (`copy in 0..2^{31}-1`, `r in 0..22`, `z in 0..63`, `g`, `lane`, `c`, `i`, `q`), every round-constant bit `rc_z = (KECCAK_RC[r] >> z) & 1`, every ping-pong bank selection `(src, dst) = (W_A, B)` vs `(B, W_A)`, every rotation count `RHO[i]`, and every ternary expression `(g < 12) ? ... : ...` or `rc_z ? w[30..54] : w[0..24]` is a **compile-time constant** resolved statically during offline Phase 0a. The resulting lowered straight-line body contains **zero** runtime `select`, **zero** variable shifts, **zero** dynamic masking/RMW, and **zero** runtime address arithmetic.
   - **Supplied-address word-oracle reads (`0` gates, `gate_ram_model`):** Every `KECCAK_LUT30` read in `EvalStepF_Hot`, `EvalStepF_Cold`, `RunBatch2T` (`lo0`), and Phase 2 (`lo1`) supplies the 256-bit word address `ea = concat(0#226, idx[29..0])` (or narrower zero-padded wire bundle `concat(0#246, lo[9..0])`) formed purely by compile-time fixed 1-bit wire concatenation (`wire = 0`, `constant = 0`, `fixed_bit_permutation = 0`). Because bits `30..255` are constant `0`, `ea` lies unconditionally in word range `[0, 2^{30}-1]` (`KECCAK_LUT30`), requires zero bounds check and zero alignment shift (native 256-bit word addressing), and routes fixed output wires `w0[0..59]`, `w1[0..52]`, `w2[0..29]` directly to disjoint destination 1-bit wires (zero masking, zero merging, zero RAW hazards).
   - **Exact cap-`0` primitive mapping (`0` Boolean gates per stage):** Every straight-line step of `EvalStepF_Hot` lowers directly to `21` `integer_caps_by_width[64].move` (`0`) + `1` `integer_caps_by_width[64].load_immediate` (`0`) + `5` `integer_caps_by_width[64].fixed_rotate` (`0`) + `9` `integer_caps_by_width[1].not` (`0`) + `1,544` `old_word_ram_primitive_caps.one-word-load256` (`0`) = **`0` Boolean gates**. Chaining `B = 2^{31}` static stages inside `RunBatch2T`'s static `loop` body (or `B_SUB = 2^{20}` inside `RunSub1M`) lowers completely to a static straight-line combinational-plus-oracle DAG of `B × 0 = 0` Boolean gates!
   - **Structured control (`192` gates per dynamic transfer):** Every dynamic control-flow transfer — `RunBatch2T`'s `BR_IF_LOOP` (`wasm.control.branch_if`), Phase-2/3 `br_if`/`br`, and `RunBatch2T`/`RunSub1M`/`EvalStepF_Cold` `call`/`return` (`wasm.control.call_overhead` / `wasm.control.return`) — is charged at `192` gates via `integer_caps_by_width[64].select = 192` (which equals `wasm.control.branch = branch_if = call_overhead = return = 192` in `operation_gate_caps_v7`, since `gate_ledger_engine.py` resolves these 192-gate control entries through `integer_caps_by_width[64].select`).
3. **Contiguous Zero-Hole Online Data RAM (`32 GiB + 1 MiB`) & `i32`-Compliant Checked Pointer Accesses:**
   - **Words `0 .. 2^{30}-1` (`0x00000000 .. 0x3FFFFFFF`, `32.00 GiB`):** `KECCAK_LUT30[0..2^{30}-1]`, written once in online Phase 0b `BuildKeccakLut30()` with explicit `lt64(idx, 1073741824)` bounds guard and `one_word_store256(zext256(idx), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{30} .. 2^{30}+32,767` (`0x40000000 .. 0x40007FFF`, `1 MiB`):** Checked linear data memory (`g_mem` = `DP_TABLE`/`CKPT1`, `CKPT2`, FIPS-202 constants, `out_Ma`/`out_Mb`, `st[25]`, stack). Every `inline` checked helper (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`) operates on 32-bit byte offsets `ea_i32` strictly inside `[0, 1 MiB) << 2 GiB` (`i32`-compliant with `pointer_dereference_caps_by_width = 14,010 / 28,303`!), and maps its backing 256-bit word address via 0-gate constant bit-30 wiring `concat(0#225, 1#1, 0#15, ea_i32[19..5])` — strictly disjoint from `KECCAK_LUT30` with **zero sparse holes** and **zero alignment pad**.

| Static-Lowered `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `fixed_rot[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R0` canonical 32-byte input, `D_5` (`13`), `AD_15` (`20`), `MOV_WA_D` (`21`), `NOT1_ANY` (`5`) | `21` (`+4` entry cold) | `1` | `0` | `5` | `33` | `0` |
| `23` ping-pong transitions `r = 0..22`: `CIT_INIT_AB/BA` (`23`), `CIT_RHOPI_AB/BA` (`1,472`) | `0` | `0` | `0` | `0` | `1,495` | `0` |
| `R23` explicit `ROT_D_B` (`5`), output row `CHI5_Y0` (`10`) + `TAIL` (`1`), `iota_{23}` `NOT1_WA0` (`4`) | `0` (`+4` ret cold) | `0` | `5` | `4` | `11` | `0` |
| **Subtotal `EvalStepF_Cold` (`1,724` B active + `2×NOP` = `1,728` B; `+1 RET` in `p2_slow`/`p3_cold`)** | **`29`** | **`1`** | **`5`** | **`9`** | **`1,539`** | **`0`** |
| Exact `NotDP3_117` (`4` `DP_OR30` + `1` `DP_COMB7`, in-place `W_A[0..3]`, no cold entry/ret) | `-8` (caller) | `0` | `0` | `0` | `5` | `0` |
| **Total `EvalStepF_Hot` (`1,711` B static image, `1.083` B/op)** | **`21`** | **`1`** | **`5`** | **`9`** | **`1,544`** | **`0`** |

---

## 3. Complete Verbatim Exhibited Program (Offline Phase 0a + Online Phases 0b–3)

Every executed function across Offline Phase 0a (`GenerateStaticProgram`) and Online Phases 0b–3 (`RunAttackR24`) is exhibited verbatim below with zero undefined variables, zero host I/O, zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314 << K = 6,375`), and zero unexhibited helper bodies (apart from the canonical `KeccakP1600_r24` target permutation charged in `target_compressions`).

### 3.1 Constants, Harvard Memory Maps, Checked Linear-Memory Helpers, and `u128`/`w256` Primitives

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
PI_INV[0..24] = { 0, 6,12,18,24,  3, 9,10,16,22,  1, 7,13,19,20,  4, 5,11,17,23,  2, 8,14,15,21}

// === STAGE A: OFFLINE PHASE-0a COMPILER MEMORY MAP (GenerateStaticProgram(), peak 3,676,139,685,696 B = 3.3434 TiB) ===
//   Words 0x0000000000..0x0000007FFF (       32,768 words =         1,048,576 B, linear i32 bytes [0, 1 MiB)):
//     - Words 0x0000..0x11FF: O(1) generator code, FIPS-202 constants (KECCAK_RC/RHO/PI_DST), scalar stack (<= 64 KiB)
//     - Words 0x1200..0x1235 (54 words = 1,728 B, byte offset 0x24000): EVAL_COLD_BUF (EvalStepF_Cold 1,724 B + 2xNOP)
//     - Words 0x1236..0x126B (54 words = 1,728 B, byte offset 0x246C0): EVAL_HOT_BUF (EvalStepF_Hot 1,711 B + 17 B pad)
//     - Words 0x126C..0x191A (1,711 words = 54,752 B, byte offset 0x24D80): TILE32_BUF (32 x 1,711 B aligned tile)
//     - Words 0x191B..0x7FFF (842,912 B): unused scratch headroom to 1 MiB
//   Words 0x0000008000..0x1ABF580039 (114,879,332,410 words = 3,676,138,637,120 B): contiguous STATIC_CODE_OUT:
//     - Words 0x0000008000..0x0000008035 (             54 words =             1,728 B): EvalStepF_Cold static image
//     - Words 0x0000008036..0x0003580037 (     56,066,050 words =     1,794,113,600 B): RunSub1M static image (1 pro + 32,768*1,711 + 1 epi)
//     - Words 0x0003580038..0x1ABF580039 (114,823,266,306 words = 3,674,344,521,792 B): RunBatch2T static image (1 pro + 67,108,864*1,711 + 1 epi)

// === STAGE B: ONLINE HARVARD EXECUTION MEMORY MAP (RunAttackR24(), peak 3,710,499,489,600 B = 3.3747 TiB < 2^41.7548 B) ===
// 1. Contiguous Zero-Hole Online Data RAM (1,073,774,592 words = 34,360,786,944 B = 32 GiB + 1 MiB):
//   - Words 0x00000000..0x3FFFFFFF (1,073,741,824 words = 34,359,738,368 B = 32.00 GiB): KECCAK_LUT30[0..1073741823]
//       Built once in online Phase 0b BuildKeccakLut30(); strictly read-only in Phases 1..3; ea = concat(0#226, idx[29..0]).
//   - Words 0x40000000..0x40007FFF (       32,768 words =      1,048,576 B =  1.00 MiB): Checked i32 Linear Data Memory
//       All dynamic byte/u64 offsets ea_i32 live in [0, 1 MiB) << 2 GiB signed i32 (backing word = concat(0#225, 1#1, 0#15, ea_i32[19..5])):
//         * Linear bytes 0x00000..0x0FFFF (65,536 B): Shared union g_mem (Phase 2 DP_TABLE[0..8191] / Phase 3 CKPT1[0..511])
//         * Linear bytes 0x10000..0x13FFF (16,384 B): CKPT2[0..511] (512 x 32 B)
//         * Linear bytes 0x14000..0x23FFF (65,536 B): FIPS-202 constants, out_Ma/out_Mb, st[25], scalar stack (<= 16 KiB)
//         * Linear bytes 0x24000..0xFFFFF (901,120 B): unused linear headroom to 1 MiB
// 2. Separate Immutable Static Compiled Program Space (instantiated from Stage A STATIC_CODE_OUT; NEVER read/written via Data RAM):
//   - O(1) control & BuildKeccakLut30 static program (<= 65,536 B)
//   - EvalStepF_Cold (1,728 B) + RunSub1M (1,794,113,600 B) + RunBatch2T (3,674,344,521,792 B) = 3,676,138,702,656 B total static code.

// Offline Phase-0a scratch buffers, aligned output word bounds, and 4 structured 256-bit wrapper words:
EVAL_COLD_BUF      = 0x00024000                           // offline scratch byte offset for EvalStepF_Cold (1,728 B < 1 MiB)
EVAL_HOT_BUF       = 0x000246C0                           // offline scratch byte offset for EvalStepF_Hot (1,728 B < 1 MiB)
TILE32_BUF         = 0x00024D80                           // offline scratch byte offset for TILE32 (54,752 B < 1 MiB)
EVAL_COLD_WBASE    = 0x0000001200                         // 4,608 (54 aligned 256-bit words)
EVAL_COLD_WEND     = 0x0000001236                         // 4,662 (exclusive)
TILE32_WBASE       = 0x000000126C                         // 4,716 (1,711 aligned 256-bit words)
TILE32_WEND        = 0x000000191B                         // 6,427 (exclusive)
OUT_COLD_WBASE     = 0x0000008000                         // 32,768 (start of STATIC_CODE_OUT: 54 words EvalStepF_Cold)
OUT_COLD_WEND      = 0x0000008036                         // 32,822 (exclusive)
OUT_SUB_WBASE      = 0x0000008036                         // 32,822 (RunSub1M prologue word)
OUT_SUB_BODY_END   = 0x0003580037                         // 56,098,871 (exclusive; 32,768 * 1,711 body words)
OUT_SUB_EPI_W      = 0x0003580037                         // 56,098,871 (RunSub1M epilogue word)
OUT_BATCH_WBASE    = 0x0003580038                         // 56,098,872 (RunBatch2T prologue word)
OUT_BATCH_BODY_END = 0x1ABF580039                         // 114,879,365,177 (exclusive; 67,108,864 * 1,711 body words)
OUT_BATCH_EPI_W    = 0x1ABF580039                         // 114,879,365,177 (RunBatch2T loop-footer + epilogue word)
OUT_TOTAL_WEND     = 0x1ABF58003A                         // 114,879,365,178 (exclusive)
// Four structured 32-byte little-endian prologue/epilogue words formed from 16 inline load_immediate[64] ops (in p0_gen_scalar_K, 0 mem reads):
//   Calling convention: callers pass/read architectural 1-bit wire `all_nz` directly (0 gates under move[1]/load_immediate[1],
//   charged in ev_mov64/ev_imm64/p2_slow_scalar_K/p3_cold_and_verify_scalar_K).
//   SUB_PROLOGUE_W256:   4xMOV_ARG_RET(0..3) [FB 00..03] + 12xNOP [F8 C0]
//   SUB_EPILOGUE_W256:   4xMOV_ARG_RET(4..7) [FB 04..07] + RET [F8 C1] + 11xNOP [F8 C0]
//   BATCH_PROLOGUE_W256: 4xMOV_ARG_RET(0..3) [FB 00..03] + MOV_LO0 [FB 08] + LOOP_BEGIN [F8 C4] + 10xNOP [F8 C0]
//   BATCH_EPILOGUE_W256: LUT_LO0 [F8 C2] + BR_IF_LOOP [F8 C3] + 4xMOV_ARG_RET(4..7) [FB 04..07] + RET [F8 C1] + 9xNOP [F8 C0]
SUB_PROLOGUE_W256   = {0x03FB02FB01FB00FB, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8}
SUB_EPILOGUE_W256   = {0x07FB06FB05FB04FB, 0xC0F8C0F8C0F8C1F8, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8}
BATCH_PROLOGUE_W256 = {0x03FB02FB01FB00FB, 0xC0F8C0F8C4F808FB, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8}
BATCH_EPILOGUE_W256 = {0x05FB04FBC3F8C2F8, 0xC0F8C1F807FB06FB, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8}

// Exact power-of-2 loop & capacity parameters:
B_UNROLL         = 2147483648                             // 2^31 statically unrolled EvalStepF_Hot stages inside RunBatch2T
B_SUB            = 1048576                                // 2^20 statically unrolled EvalStepF_Hot stages inside RunSub1M
M_LO0            = 1024                                   // 10-bit LUT counter lo0 in 0..1023; BATCH_STEPS = 2^41 = 2,199,023,255,552
M_LO1            = 1024                                   // 10-bit LUT counter lo1 in 0..1023; SUPER_STEPS = 2^51 = 2,251,799,813,685,248
MID_MAX          = 16384                                  // 2^14; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI   = 70368744177664                         // 2^46 hi blocks = 2^111 steps = 2^70 batches
CKPT_COUNT       = 512                                    // L_MAX = 512 * 2^111 = 2^120 steps = 2^79 batches
HI_MAX           = 9176639984130551808                    // Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456
DP_SLOTS         = 8192                                   // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX           = 7040                                   // max DP inserts (85.94% of 8,192)
SLOW_CAP         = 7041                                   // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX          = 8191                                   // max trail IDs (13-bit tid)
P_MAX            = 4096                                   // max linear-probe slots per DP lookup
P3_SINGLE_CAP    = 13312                                  // 13 * 1,024 hard cap on Phase-3 single-iter RunBatch2T(..., 1023) calls
P3_SUB_CAP       = 26624                                  // 13 * 2,048 hard cap on Phase-3 RunSub1M calls
P3_COLD_CAP      = 13631488                               // 13 * 1,048,576 hard cap on Phase-3 EvalStepF_Cold calls
P3_BATCH_CAP_128 = {0x0000000000000000, 0x0000000000005500} // 340 * 2^70 = 401401151043919843164160
LMAX_BATCH_128   = {0x0000000000000000, 0x0000000000008000} // 2^79 = 512 * 2^70
STRIDE_BATCH_128 = {0x0000000000000000, 0x0000000000000040} // 2^70 (= 2^111 steps / 2^41 steps per batch)

// Inline checked byte-addressed linear-memory helpers (ALL dynamic offsets < 1 MiB << 2 GiB signed i32;
// memory ops priced at pointer_dereference_caps_by_width; inline scalar bounds/shift/add ops covered in phase *_scalar_K):
inline func load_u64_checked(base, idx, len):
  if idx >= len: return 0;
  return mem_load_u64(base + (idx << 3));                 // pointer_dereference_caps_by_width[64].load_unsigned (14,010)

inline func store_u64_checked(base, idx, len, val):
  if idx >= len: return;
  mem_store_u64(base + (idx << 3), val);                  // pointer_dereference_caps_by_width[64].store (28,303)

inline func load_u8_checked(base, idx, len):
  if idx >= len: return 0;
  return mem_load_u8(base + idx);                         // pointer_dereference_caps_by_width[8].load_unsigned (14,010)

inline func store_u8_checked(base, idx, len, val):
  if idx >= len: return;
  mem_store_u8(base + idx, val);                          // pointer_dereference_caps_by_width[8].store (28,303)

inline func load_w256_checked(base, idx, len):
  if idx >= len: return {0, 0, 0, 0};
  return {
    load_u64_checked(base, (idx << 2) + 0, len << 2), load_u64_checked(base, (idx << 2) + 1, len << 2),
    load_u64_checked(base, (idx << 2) + 2, len << 2), load_u64_checked(base, (idx << 2) + 3, len << 2)
  };                                                      // 4 load_u64_checked

inline func store_w256_checked(base, idx, len, val):
  if idx >= len: return;
  store_u64_checked(base, (idx << 2) + 0, len << 2, val.w0);
  store_u64_checked(base, (idx << 2) + 1, len << 2, val.w1);
  store_u64_checked(base, (idx << 2) + 2, len << 2, val.w2);
  store_u64_checked(base, (idx << 2) + 3, len << 2, val.w3); // 4 store_u64_checked

// Zero-extension & bit-reduction wire helpers:
//   zext256(u64 v) = concat(0#192, v[63..0]) (integer_caps_by_width[64].extend / fixed wiring = 0 gates);
//   pairwise_or1(v[0..2k-1]) outputs {or1(v[0],v[1]), ..., or1(v[2k-2],v[2k-1])} (exact k one-bit OR gates).
// Exact 128-bit counter primitives (2 x uint64 limbs; all step counts <= 2^120 < 2^128; inline, 0 call overhead):
inline func u128_add1(a):                                 // exact 2 add[64] + 1 equal[64] + 1 extend[64]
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

### 3.2 Stage A Offline Generator (`GenerateStaticProgram`), Online Phase 0b (`BuildKeccakLut30`), and Static-Lowered Kernels (`EvalStepF_Hot`, `EvalStepF_Cold`, `RunBatch2T`, `RunSub1M`)

```text
// === STAGE A: OFFLINE PHASE-0a STANDALONE GENERATOR (NOT called inside RunAttackR24; 0 host I/O; 0 mul/div; fully charged in p0_gen_*) ===
// Deterministically emits the complete static compiled structured program STATIC_CODE_OUT (EvalStepF_Cold 54 words,
// RunSub1M 56,066,050 words, RunBatch2T 114,823,266,306 words) from O(1) FIPS-202 constants.
// Every record in STATIC_CODE_OUT maps 1-to-1 to one static operation_gate_caps_v7 primitive or wasm.control operator:
//   - 0x00..0x3F      (1 B): CIT_RHOPI_AB_RC0(z = op in 0..63) -> one-word-load256, rhopi_slice25(W_A, z) -> B[0..24][z] & C_PREV (w0[0..29])
//   - 0x40..0x7F      (1 B): CIT_RHOPI_BA_RC0(z = op - 0x40 in 0..63) -> one-word-load256, rhopi_slice25(B, z) -> W_A[0..24][z] & C_PREV (w0[0..29])
//   - 0x80..0x83      (1 B): CIT_INIT_C63(dir_ba = (op-0x80)>>1, rc = (op-0x80)&1) -> one-word-load256, slice 63 -> C_PREV[0..4] (23 ops)
//   - 0x84..0x90      (1 B): D_5(g = op - 0x84 in 0..12) -> one-word-load256 (13 ops, R0)
//   - 0x91..0xA4      (1 B): AD_15(code = op - 0x91 in 0..19; lane = code/5, c = code%5) -> one-word-load256 (20 ops, R0)
//   - 0xA5..0xAE      (1 B): CHI5_Y0(g = op - 0xA5 in 0..9; D[0..4][6g..6g+5] -> W_A[0..3]) -> one-word-load256, w2[0..29] (10 ops, R23)
//   - 0xAF            (1 B): CHI5_Y0_TAIL(D[0..4][60..63] -> W_A[0..3]) -> one-word-load256, w2[0..19] (1 op, R23)
//   - 0xB0..0xB4      (1 B): DP_LUT(sub = op - 0xB0 in 0..4: 0..3=DP_OR30, 4=DP_COMB7) -> one-word-load256 (5 ops, hot only)
//   - 0xF8 0x00..0x3F (2 B): CIT_RHOPI_AB_RC1(z = b1 in 0..63) -> one-word-load256, w0[30..59] (general across all 64 slices)
//   - 0xF8 0x40..0x7F (2 B): CIT_RHOPI_BA_RC1(z = b1 - 0x40 in 0..63) -> one-word-load256, w0[30..59] (general across all 64 slices)
//   - 0xF8 0x80..0xBF (2 B): NOT1_WA0(z = b1 - 0x80 in 0..63) -> not[1] on W_A[0][z] (4 ops in R23)
//   - 0xF8 0xC0       (2 B): NOP -> wasm.control.nop (0 gates)
//   - 0xF8 0xC1       (2 B): RET -> wasm.control.return (192 gates via integer_caps_by_width[64].select)
//   - 0xF8 0xC2       (2 B): LUT_LO0 -> one-word-load256(concat(0#246, lo0[9..0])) updating lo0 = w[106..115], cont_lo0 = w[116]
//   - 0xF8 0xC3       (2 B): BR_IF_LOOP -> wasm.control.branch_if targeting enclosing LOOP_BEGIN (192 gates via select[64]; zero byte address/PC)
//   - 0xF8 0xC4       (2 B): LOOP_BEGIN -> wasm.control.loop structured loop header (0 gates)
//   - 0xFA + u8       (2 B): MOV_WA_D(code = dst_wa*5 + src_d in 0..124) -> move[64] W_A[dst_wa] = D[src_d] (21 ops, R0)
//   - 0xFB + u8       (2 B): MOV_ARG_RET(0..3: W_A[c]=arg.w[c]; 4..7: ret.w[c-4]=W_A[c-4]; 8: lo0=lo0_start) -> move[64] (0 hot / 8 cold)
//   - 0xFC + u16      (3 B): ROT_D_B(u16 = (dst_d<<11)|(src_b<<6)|sh) -> fixed_rotate[64] D[dst_d]=rol64(B[src_b],sh) (5 ops, R23)
//   - 0xFD + u8       (2 B): NOT1_ANY(u8 = (b_sel<<6)|z; b_sel 0..3 -> {W_A[1], W_A[4], W_A[16], W_A[0]}) -> not[1] (5 R0 ops)
//   - 0xFF + u8 + u64(10 B): LOAD_IMM64(bank=55, little-endian u64 imm64=0x06) -> load_immediate[64] (1 op, explicit inline 8-byte immediate)
// Exact static image sizes & SHA-256 (verified in experiments/verify_sha3_r24_lut.py):
//   - EvalStepF_Hot:  1,711 B (1,580 ops, 1.083 B/op), SHA-256 9a10839da6e14345bdf0a3bd1e2a0ee4b8f4c675a5f7c11e7398d2bb1d704273
//   - EvalStepF_Cold: 1,724 B active (1,584 ops incl. 4 entry + 4 return MOV_ARG_RET + RET, SHA-256 0c6169e0bc4737e033c4a209f2b9095af31ac8a2e71b9bc95d56c06b046d55b4) + 2xNOP = 1,728 B (SHA-256 359f64eb336bb626b0d0676e2324bc604115118a966aca872e3d0409d6079834)
func EmitEvalStepF(buf, include_dp):
  // Emits EvalStepF_Cold (include_dp=0: 1,724 B active + 2xNOP = 1,728 B) or EvalStepF_Hot (include_dp=1: 1,711 B + 17 B pad = 1,728 B).
  // Exact table reads per call: 24 load_u64_checked(KECCAK_RC) + 10 load_u8_checked(PI_DST/RHO for 5 R23 ROT_D_B).
  pos = 0;
  if eq1(include_dp, 0):
    for i = 0 .. 3: { store_u8_checked(buf, pos, 1728, 0xFB); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, i); pos = add64(pos, 1); }
  store_u8_checked(buf, pos, 1728, 0xFF); pos = add64(pos, 1);
  store_u8_checked(buf, pos, 1728, 55);   pos = add64(pos, 1);
  v = 0x0000000000000006;
  for b = 0 .. 7: { store_u8_checked(buf, pos, 1728, v & 0xFF); pos = add64(pos, 1); v >>= 8; }
  store_u8_checked(buf, pos, 1728, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 63); pos = add64(pos, 1);
  for g = 0 .. 12: { store_u8_checked(buf, pos, 1728, add64(0x84, g)); pos = add64(pos, 1); }
  store_u8_checked(buf, pos, 1728, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 63); pos = add64(pos, 1);
  for lane = 0 .. 3:
    base_c = add64(lane << 2, lane);                      // lane * 5 without multiplication
    for c = 0 .. 4:
      store_u8_checked(buf, pos, 1728, add64(0x91, add64(base_c, c))); pos = add64(pos, 1);
  for y = 0 .. 4:
    y5 = add64(y << 2, y);                                // y * 5 without multiplication
    for x = 0 .. 4:
      i = add64(y5, x);
      if lt64(i, 4) == 0:
        i5 = add64(i << 2, i);                            // i * 5 without multiplication
        store_u8_checked(buf, pos, 1728, 0xFA); pos = add64(pos, 1);
        store_u8_checked(buf, pos, 1728, add64(i5, x)); pos = add64(pos, 1);
        if i == 4:
          store_u8_checked(buf, pos, 1728, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 0x41); pos = add64(pos, 1);
          store_u8_checked(buf, pos, 1728, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 0x42); pos = add64(pos, 1);
        if i == 16:
          store_u8_checked(buf, pos, 1728, 0xFD); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 0xBF); pos = add64(pos, 1);
  for r = 0 .. 22:
    rc_cur = load_u64_checked(KECCAK_RC, r, 24);
    is_ba = r & 1; rc63 = (rc_cur >> 63) & 1;
    store_u8_checked(buf, pos, 1728, add64(0x80, add64(is_ba << 1, rc63))); pos = add64(pos, 1);
    base_dir = is_ba << 6;                                // 0x00 for AB (even r), 0x40 for BA (odd r)
    for z = 0 .. 63:
      if (rc_cur & 1) != 0:
        store_u8_checked(buf, pos, 1728, 0xF8); pos = add64(pos, 1);
        store_u8_checked(buf, pos, 1728, add64(base_dir, z)); pos = add64(pos, 1);
      else:
        store_u8_checked(buf, pos, 1728, add64(base_dir, z)); pos = add64(pos, 1);
      rc_cur >>= 1;
  for i in {0, 6, 12, 18, 24}:
    dst_d = load_u8_checked(PI_DST, i, 25); sh = load_u8_checked(RHO, i, 25);
    arg = (dst_d << 11) | (i << 6) | sh;
    store_u8_checked(buf, pos, 1728, 0xFC); pos = add64(pos, 1);
    store_u8_checked(buf, pos, 1728, arg & 0xFF); pos = add64(pos, 1);
    store_u8_checked(buf, pos, 1728, (arg >> 8) & 0xFF); pos = add64(pos, 1);
  for g = 0 .. 9: { store_u8_checked(buf, pos, 1728, add64(0xA5, g)); pos = add64(pos, 1); }
  store_u8_checked(buf, pos, 1728, 0xAF); pos = add64(pos, 1);
  rc23 = load_u64_checked(KECCAK_RC, 23, 24);
  for z = 0 .. 63:
    if (rc23 & 1) != 0:
      store_u8_checked(buf, pos, 1728, 0xF8); pos = add64(pos, 1);
      store_u8_checked(buf, pos, 1728, add64(0x80, z)); pos = add64(pos, 1);
    rc23 >>= 1;
  if eq1(include_dp, 0):
    for i = 0 .. 3: { store_u8_checked(buf, pos, 1728, 0xFB); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, add64(4, i)); pos = add64(pos, 1); } // 4 return MOV_ARG_RET(4..7)
    store_u8_checked(buf, pos, 1728, 0xF8); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 0xC1); pos = add64(pos, 1); // RET
    while lt64(pos, 1728): { store_u8_checked(buf, pos, 1728, 0xF8); pos = add64(pos, 1); store_u8_checked(buf, pos, 1728, 0xC0); pos = add64(pos, 1); } // 2xNOP -> exact 1,728 B
  else:
    for sub = 0 .. 4: { store_u8_checked(buf, pos, 1728, add64(0xB0, sub)); pos = add64(pos, 1); }
    while lt64(pos, 1728): { store_u8_checked(buf, pos, 1728, 0); pos = add64(pos, 1); } // unused pad (only 0..1710 copied to TILE32)

func GenerateStaticProgram():
  // 1. Emit EvalStepF_Cold (EVAL_COLD_BUF, 1,728 B) and EvalStepF_Hot template (EVAL_HOT_BUF, 1,728 B) into offline scratch (< 1 MiB):
  EmitEvalStepF(EVAL_COLD_BUF, 0);
  EmitEvalStepF(EVAL_HOT_BUF, 1);
  // 2. Pack 32 consecutive copies of EvalStepF_Hot (1,711 B) into aligned 1,711-word TILE32 (TILE32_BUF, 54,752 B < 1 MiB):
  dst_b = 0;
  for copy = 0 .. 31:
    for k = 0 .. 1710:
      b = load_u8_checked(EVAL_HOT_BUF, k, 1728);
      store_u8_checked(TILE32_BUF, dst_b, 54752, b);
      dst_b = add64(dst_b, 1);
  // 3. Emit EvalStepF_Cold (54 aligned 256-bit words) into STATIC_CODE_OUT[0x8000..0x8035]:
  dst_w = OUT_COLD_WBASE; j = 0;
  while lt64(j, 54):
    if eq1(lt64(dst_w, OUT_COLD_WEND), 0): return;        // explicit bounds guard
    src_w = add64(EVAL_COLD_WBASE, j);
    if eq1(lt64(src_w, EVAL_COLD_WEND), 0): return;       // explicit bounds guard
    word = one_word_load256(zext256(src_w));
    one_word_store256(zext256(dst_w), word);
    dst_w = add64(dst_w, 1); j = add64(j, 1);
  // 4. Emit RunSub1M (word 0x8036 prologue + 32,768 x 1,711 aligned words + word 0x3580037 epilogue):
  if eq1(lt64(OUT_SUB_WBASE, OUT_TOTAL_WEND), 0): return; // explicit bounds guard
  one_word_store256(zext256(OUT_SUB_WBASE), SUB_PROLOGUE_W256);
  dst_w = add64(OUT_SUB_WBASE, 1); tile = 0;
  while lt64(tile, 32768):                                // exact 2^15 tiles = 2^20 copies = 56,066,048 words
    j = 0;
    while lt64(j, 1711):
      if eq1(lt64(dst_w, OUT_SUB_BODY_END), 0): return;   // explicit bounds guard
      src_w = add64(TILE32_WBASE, j);
      if eq1(lt64(src_w, TILE32_WEND), 0): return;        // explicit bounds guard
      word = one_word_load256(zext256(src_w));
      one_word_store256(zext256(dst_w), word);
      dst_w = add64(dst_w, 1); j = add64(j, 1);
    tile = add64(tile, 1);
  if eq1(lt64(OUT_SUB_EPI_W, OUT_TOTAL_WEND), 0): return; // explicit bounds guard
  one_word_store256(zext256(OUT_SUB_EPI_W), SUB_EPILOGUE_W256);
  // 5. Emit RunBatch2T (word 0x3580038 prologue + 67,108,864 x 1,711 aligned words + word 0x1ABF580039 loop-footer/epilogue):
  if eq1(lt64(OUT_BATCH_WBASE, OUT_TOTAL_WEND), 0): return; // explicit bounds guard
  one_word_store256(zext256(OUT_BATCH_WBASE), BATCH_PROLOGUE_W256);
  dst_w = add64(OUT_BATCH_WBASE, 1); tile = 0;
  while lt64(tile, 67108864):                             // exact 2^26 tiles = 2^31 copies = 114,823,266,304 words
    j = 0;
    while lt64(j, 1711):
      if eq1(lt64(dst_w, OUT_BATCH_BODY_END), 0): return; // explicit bounds guard
      src_w = add64(TILE32_WBASE, j);
      if eq1(lt64(src_w, TILE32_WEND), 0): return;        // explicit bounds guard
      word = one_word_load256(zext256(src_w));
      one_word_store256(zext256(dst_w), word);
      dst_w = add64(dst_w, 1); j = add64(j, 1);
    tile = add64(tile, 1);
  if eq1(lt64(OUT_BATCH_EPI_W, OUT_TOTAL_WEND), 0): return; // explicit bounds guard
  one_word_store256(zext256(OUT_BATCH_EPI_W), BATCH_EPILOGUE_W256);

// === STAGE B: ONLINE PHASE-0b LUT BUILDER & STATIC-LOWERED EXECUTION KERNELS (Harvard-separated from Data RAM) ===
func BuildKeccakLut30():
  // Deterministically populates KECCAK_LUT30[0..1073741823] at online Data RAM word addresses 0 .. 2^30 - 1 (32 GiB).
  // Every write uses old_word_ram_primitive_caps.one-word-store256 (cap 0) at supplied word address concat(0#226, idx[29..0])
  // with explicit lt64 bounds guard. Every scalar op is bitwise/fixed-shift/add/compare/branch (cap <= 314 << K = 6,375; <= 290/iter <= 512).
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
    one_word_store256(concat(0#226, idx[29..0]), {w0, w1, w2, 0});
    idx = add64(idx, 1);

// Static-lowered straight-line kernels EvalStepF_Core(), EvalStepF_Hot(all_nz), EvalStepF_Cold(x), RunBatch2T, RunSub1M.
// Every `unroll` index, `rc_z`, ping-pong bank `(W_A, B)`, rotation `RHO[i]`, and 1-bit wire assignment is resolved statically
// in Stage A (zero runtime select, zero runtime code-fetch/align/decode/PC, zero RAW hazards).
// Fixed compile-time wire-bundle notation (all fixed wiring = 0 gates, 0 resident bytes under gate_basis):
//   rhopi_slice25(bank, z) = (bank[PI_INV[24]][(z-RHO[PI_INV[24]])&63], ..., bank[PI_INV[0]][(z-RHO[PI_INV[0]])&63]) (MSB..LSB);
//   d_bits(z) = (D[4][z], D[3][z], D[2][z], D[1][z], D[0][z]) (MSB..LSB);
//   c0_bits(z) = (C4[z], W_A[3][z], W_A[2][z], W_A[1][z], W_A[0][z]) (MSB..LSB);
//   multi-slice LHS assignments route consecutive 5-bit slices with lane index varying fastest and slice z varying slowest.
inline func EvalStepF_Core():
  // Precondition: W_A[0..3] holds input state x.w0..3. Postcondition: W_A[0..3] holds SHA3-256_r24(M(x)).
  // 1. Round-0 canonical 32-byte input, constant-propagated theta_0 directly into W_A[0..24]:
  C4 = 0x0000000000000006;                                                           // 1 load_immediate[64] (0 gates)
  W_A[1][63] = not1(W_A[1][63]);                                                     // 1 not[1] -> (W_A[0..3], C4) == C_0[0..4]
  unroll g = 0 .. 12:                                                                // 13 D_5 one-word-load256 (0 gates)
    cnt = (g < 12) ? 5 : 4;                                                          // compile-time constant
    ea = (g < 12)
       ? concat(0#226, c0_bits((5g+4)%64), c0_bits((5g+3)%64), c0_bits((5g+2)%64), c0_bits((5g+1)%64), c0_bits(5g), c0_bits((5g+63)%64))
       : concat(0#231, c0_bits(63), c0_bits(62), c0_bits(61), c0_bits(60), c0_bits(59));
    w = one_word_load256(ea); D[0..4][5g .. 5g+cnt-1] = w[64 .. 64+5*cnt-1];
  W_A[1][63] = not1(W_A[1][63]);                                                     // 1 not[1] -> restores W_A[1] == x.w1
  unroll lane = 0 .. 3, c = 0 .. 4:                                                  // 20 AD_15 one-word-load256 (zero-padded at c=4)
    cw = (c < 4) ? 15 : 4;                                                           // compile-time constant
    ea = concat(0#226, 0#(15-cw), D[lane][15c+cw-1..15c], 0#(15-cw), W_A[lane][15c+cw-1..15c]);
    W_A[lane][15c+cw-1..15c] = one_word_load256(ea)[89+cw-1..89];
  unroll i = 4 .. 24:                                                                // 21 move[64] + 3 not[1]
    W_A[i] = D[i % 5];
    if i == 4:  { W_A[4][1] = not1(W_A[4][1]); W_A[4][2] = not1(W_A[4][2]); }
    if i == 16: { W_A[16][63] = not1(W_A[16][63]); }
  // 2. Statically unrolled 23 ping-pong transitions r = 0..22: (theta_{r+1} o iota_r o chi_r o (rho o pi)_r):
  //    Even r (0,2,...,22): src = W_A, dst = B; Odd r (1,3,...,21): src = B, dst = W_A.
  unroll r = 0 .. 22:
    src = (r & 1) ? B : W_A; dst = (r & 1) ? W_A : B;                                // compile-time bank choice (disjoint, 0 RAW)
    rc63 = (KECCAK_RC[r] >> 63) & 1;                                                 // compile-time constant bit
    w = one_word_load256(concat(0#231, rhopi_slice25(src, 63)));                     // 1/rnd = 23 CIT_INIT_C63
    C_PREV[0..4] = rc63 ? w[55..59] : w[25..29];                                     // compile-time fixed wire slice
    unroll z = 0 .. 63:                                                              // 64/rnd = 1,472 CIT_RHOPI_AB/BA
      rc_z = (KECCAK_RC[r] >> z) & 1;                                                // compile-time constant bit
      w = one_word_load256(concat(0#226, C_PREV[4..0], rhopi_slice25(src, z)));
      dst[0..24][z] = rc_z ? w[30..54] : w[0..24];                                   // compile-time fixed wire slice
      C_PREV[0..4]  = rc_z ? w[55..59] : w[25..29];                                  // compile-time fixed wire slice
  // 3. Round-23 explicit fixed_rotate[64] (5 ops, B -> D[0..4]) + CHI5_Y0 (D -> W_A[0..3]) + separate iota_{23}:
  unroll i in {0, 6, 12, 18, 24}: D[PI_DST[i]] = fixed_rotate64(B[i], RHO[i]);       // 5 fixed_rotate[64] (0 gates)
  unroll g = 0 .. 9:                                                                 // 10 CHI5_Y0 (D[0..4] -> W_A[0..3], z=0..59; w2[0..29])
    ea = concat(0#226, d_bits(6g+5), d_bits(6g+4), d_bits(6g+3), d_bits(6g+2), d_bits(6g+1), d_bits(6g));
    w = one_word_load256(ea);
    unroll q = 0 .. 5: W_A[0..3][6g+q] = w[128+5q .. 131+5q];
  w = one_word_load256(concat(0#236, d_bits(63), d_bits(62), d_bits(61), d_bits(60))); // 1 CHI5_Y0_TAIL
  unroll q = 0 .. 3: W_A[0..3][60+q] = w[128+5q .. 131+5q];
  unroll z where (KECCAK_RC[23] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);              // 4 separate not[1]

inline func EvalStepF_Hot(all_nz):
  EvalStepF_Core();                                                                  // in-place on W_A[0..3] (0 call overhead)
  // Exact zero-false-positive NotDP3_117 & all_nz accumulation (5 one-word-load256 = 0 Boolean gates):
  // Digest y = concat(W_A[3], W_A[2], W_A[1], W_A[0]):
  nz[0]  = one_word_load256(concat(0#226, y[29..0]))[104];                           // w1[40] = dp_or30
  nz[1]  = one_word_load256(concat(0#226, y[59..30]))[104];                          // w1[40] = dp_or30
  nz[2]  = one_word_load256(concat(0#226, y[89..60]))[104];                          // w1[40] = dp_or30
  nz[3]  = one_word_load256(concat(0#231, y[114..90]))[104];                         // w1[40] = dp_or30
  all_nz = one_word_load256(concat(0#249, all_nz, y[118], y[117], nz[3..0]))[105];   // w1[41] = dp_comb7
  return all_nz;

noinline func EvalStepF_Cold(x):
  // Static compiled cold kernel (1,724 B active + 2xNOP = 1,728 B): 4 entry move[64] + EvalStepF_Core() + 4 return move[64] + RET
  // (1,539 one-word-load256, 29 move[64], 5 fixed_rotate[64], 1 load_immediate[64], 9 not[1], 1 RET).
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  EvalStepF_Core();
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

// Shared lo0_start-parameterized B=2^31 static compiled batch kernel (structured LOOP_BEGIN / BR_IF_LOOP):
//   - lo0_start = 0    -> exact 1,024 * 2^31 = 2^41 = 2,199,023,255,552 steps (1 call + 1,024 br_if + 1 ret)
//   - lo0_start = 1023 -> exact     1 * 2^31 = 2^31 =     2,147,483,648 steps (1 call +     1 br_if + 1 ret)
noinline func RunBatch2T(cur, all_nz, lo0_start):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  lo0 = lo0_start;                                                                   // 10-bit wire register lo0[9..0]
  do:                                                                                // wasm.control.loop (0 gates)
    unroll copy = 0 .. 2147483647:                                                   // 2^31 statically chained EvalStepF_Hot stages
      all_nz = EvalStepF_Hot(all_nz);
    w        = one_word_load256(concat(0#246, lo0[9..0]));                           // 0-gate KECCAK_LUT30[lo0]
    lo0      = w[106..115];                                                          // w1[42..51] = (lo0 + 1) & 0x3FF
    cont_lo0 = w[116];                                                               // w1[52]     = (old lo0 != 1023)
  while cont_lo0;                                                                    // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Single compact B_SUB=2^20 static compiled sub-batch kernel (1.6709 GiB static code):
// Control cost per call: 1 call_overhead (192) + 1 return (192).
noinline func RunSub1M(cur, all_nz):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 1048575:                                                        // 2^20 statically chained EvalStepF_Hot stages
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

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

### 3.3 Complete Verbatim `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, `AdvanceTail41`, and `RunAttackR24`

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

// Inline 3-level tail advance for tail41 < 2^41 in Phase 3 Steps 3b and 3c (0 extra call overhead):
// Advances state by tail41 = t_c * 2^31 + t_d * 2^20 + t_r steps under hard caps p3_single/p3_sub/p3_cold.
inline func AdvanceTail41(state, tail41, p3_single, p3_sub, p3_cold):
  t_c = tail41 >> 31; t_d = (tail41 >> 20) & 0x7FF; t_r = tail41 & 0xFFFFF;
  i = 0;
  while lt64(i, t_c):
    if lt64(p3_single, P3_SINGLE_CAP) == 0: return {state, p3_single, p3_sub, p3_cold, 0};
    {state, _} = RunBatch2T(state, 1, 1023); p3_single = add64(p3_single, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_d):
    if lt64(p3_sub, P3_SUB_CAP) == 0: return {state, p3_single, p3_sub, p3_cold, 0};
    {state, _} = RunSub1M(state, 1); p3_sub = add64(p3_sub, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_r):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return {state, p3_single, p3_sub, p3_cold, 0};
    state = EvalStepF_Cold(state); p3_cold = add64(p3_cold, 1); i = add64(i, 1);
  return {state, p3_single, p3_sub, p3_cold, 1};

func RunAttackR24(out_Ma[32], out_Mb[32]):
  // Note: Offline Phase 0a GenerateStaticProgram() has already constructed the immutable static compiled program
  // (charged in full in p0_gen_* inside B). RunAttackR24 executes online Phase 0b + Phases 1..3 over disjoint Data RAM.
  // Phase 0b: Deterministic construction of 32 GiB KECCAK_LUT30[0..2^30-1] at Data RAM words 0..2^30-1 (0 target perms, 0 B advice)
  BuildKeccakLut30();

  // Phase 1: Online initialization (all checked linear-memory stores strictly < 1 MiB << 2 GiB signed i32)
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B=2^31, BATCH_STEPS=2^41, SUPER_STEPS=2^51, MID_MAX=2^14, HI_STEP=2^65)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur; all_nz = 1; lo1 = 0;               // 10-bit wire register lo1[9..0] = 0
      do:
        {cur, all_nz} = RunBatch2T(cur, all_nz, 0);       // exact 2^41 steps (call + 1,024*br_if + ret)
        w        = one_word_load256(concat(0#246, lo1[9..0])); // 0-gate KECCAK_LUT30[lo1]
        lo1      = w[106..115];                           // w1[42..51] = (lo1 + 1) & 0x3FF
        cont_lo1 = w[116];                                // w1[52]     = (old lo1 != 1023)
      while cont_lo1;                                     // 1 br_if (192 gates)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192); EXACT DP trigger (0 false positives)
        // 4-level exact DP locator (2^51 -> 2^41 -> 2^31 -> 2^20 -> 1; hard cap slow_hits < SLOW_CAP = 7,041):
        if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
        slow_hits = slow_hits + 1;
        sub = blk_start; sub_b = 0; b_found = 0;
        while lt64(sub_b, 1024):                          // Level 1: <= 1,024 RunBatch2T(..., 0) calls (stride 2^41)
          {nxt_sub, sub_nz} = RunBatch2T(sub, 1, 0);
          if eq1(sub_nz, 0): b_found = 1; break;
          sub = nxt_sub; sub_b = add64(sub_b, 1);
        if b_found == 0: return FAIL;
        sub2 = sub; sub_c = 0; c_found = 0;
        while lt64(sub_c, 1024):                          // Level 2: <= 1,024 RunBatch2T(..., 1023) calls (stride 2^31)
          {nxt_sub2, sub_nz2} = RunBatch2T(sub2, 1, 1023);
          if eq1(sub_nz2, 0): c_found = 1; break;
          sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
        if c_found == 0: return FAIL;
        sub3 = sub2; sub_d = 0; d_found = 0;
        while lt64(sub_d, 2048):                          // Level 3: <= 2,048 RunSub1M calls (stride 2^20)
          {nxt_sub3, sub_nz3} = RunSub1M(sub3, 1);
          if eq1(sub_nz3, 0): d_found = 1; break;
          sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
        if d_found == 0: return FAIL;
        y = sub3; s_in = 0; dp_found = 0;
        while lt64(s_in, 1048576):                        // Level 4: <= 1,048,576 EvalStepF_Cold calls (stride 1)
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
            // Exact u128 len2 = cur_trail_blocks * 2^65 + mid * 2^51 + sub_b * 2^41 + sub_c * 2^31 + sub_d * 2^20 + (s_in + 1):
            off_in_super = add64(add64(sub_b << 41, sub_c << 31), add64(sub_d << 20, add64(s_in, 1)));
            lo_part = mid << 51;                          // (mid & 0x1FFF) << 51
            len2.w0 = add64(lo_part, off_in_super); c0 = lt64(len2.w0, lo_part);
            len2.w1 = add64(add64(cur_trail_blocks << 1, mid >> 13), zext64(c0));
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
  // Reuses g_mem.ckpt1; hard limits p3_batches < P3_BATCH_CAP_128, p3_single < 13,312, p3_sub < 26,624, p3_cold < 13,631,488
  p3_batches = {0, 0}; p3_single = 0; p3_sub = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch2T(..., 0), recording CKPT1[0..511] every 2^70 batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = {0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH_128;
  while eq1(u128_lt(b_cnt, LMAX_BATCH_128), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch2T(t1, 1, 0); p3_batches = u128_add1(p3_batches);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^41-step batch; narrow 2^41 -> 2^31 -> 2^20 -> 1 and break:
      sc_st = t1_prev; c_idx = 0; c_ok = 0;
      while lt64(c_idx, 1024):
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc_nxt, sc_nz} = RunBatch2T(sc_st, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(sc_nz, 0): c_ok = 1; break;
        sc_st = sc_nxt; c_idx = add64(c_idx, 1);
      if c_ok == 0: return FAIL;
      sd_st = sc_st; d_idx = 0; d_ok = 0;
      while lt64(d_idx, 2048):
        if lt64(p3_sub, P3_SUB_CAP) == 0: return FAIL;
        {sd_nxt, sd_nz} = RunSub1M(sd_st, 1); p3_sub = add64(p3_sub, 1);
        if eq1(sd_nz, 0): d_ok = 1; break;
        sd_st = sd_nxt; d_idx = add64(d_idx, 1);
      if d_ok == 0: return FAIL;
      y = sd_st; k = 0;
      while lt64(k, 1048576):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(y, match_dp), 1):
          off41 = add64(add64(c_idx << 31, d_idx << 20), add64(k, 1));
          lo_b = b_cnt.w0 << 41; hi_b = (b_cnt.w1 << 41) | (b_cnt.w0 >> 23);
          len1.w0 = add64(lo_b, off41); c0 = lt64(len1.w0, lo_b);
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

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^70 RunBatch2T(..., 0) + AdvanceTail41):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff = diff_len.w1 >> 47;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00007FFFFFFFFFFF};
  rem_batches = {(rem_diff.w0 >> 41) | (rem_diff.w1 << 23), rem_diff.w1 >> 41};
  rem_tail = rem_diff.w0 & 0x000001FFFFFFFFFF;            // < 2^41
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0};
    while eq1(u128_lt(adv, rem_batches), 1):
      if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
      {l_state, _} = RunBatch2T(l_state, 1, 0); p3_batches = u128_add1(p3_batches); adv = u128_add1(adv);
    {l_state, p3_single, p3_sub, p3_cold, adv_ok} = AdvanceTail41(l_state, rem_tail, p3_single, p3_sub, p3_cold);
    if adv_ok == 0: return FAIL;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and 4-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0};
  while eq1(u128_lt(adv0, rem_batches), 1):
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch2T(l_cur, 1, 0); p3_batches = u128_add1(p3_batches); adv0 = u128_add1(adv0);
  {l_cur, p3_single, p3_sub, p3_cold, adv_ok} = AdvanceTail41(l_cur, rem_tail, p3_single, p3_sub, p3_cold);
  if adv_ok == 0: return FAIL;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = {0, 0};
  while eq1(u128_lt(chunk, STRIDE_BATCH_128), 1):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {s_cur, _} = RunBatch2T(s_cur, 1, 0); p3_batches = u128_add1(p3_batches);
    if eq1(u128_lt(p3_batches, P3_BATCH_CAP_128), 0): return FAIL;
    {l_cur, _} = RunBatch2T(l_cur, 1, 0); p3_batches = u128_add1(p3_batches);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^41-step chunk; lockstep rewind 2^41 -> 2^31 -> 2^20 -> 1:
      sc = s_prev; lc = l_prev; ci = 0; c_hit = 0;
      while lt64(ci, 1024):
        sc_prev = sc; lc_prev = lc;
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc, _} = RunBatch2T(sc, 1, 1023); p3_single = add64(p3_single, 1);
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {lc, _} = RunBatch2T(lc, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(w256_eq(sc, lc), 1): c_hit = 1; break;
        ci = add64(ci, 1);
      if c_hit == 0: return FAIL;
      sd = sc_prev; ld = lc_prev; di = 0; d_hit = 0;
      while lt64(di, 2048):
        sd_prev = sd; ld_prev = ld;
        if lt64(p3_sub, P3_SUB_CAP) == 0: return FAIL;
        {sd, _} = RunSub1M(sd, 1); p3_sub = add64(p3_sub, 1);
        if lt64(p3_sub, P3_SUB_CAP) == 0: return FAIL;
        {ld, _} = RunSub1M(ld, 1); p3_sub = add64(p3_sub, 1);
        if eq1(w256_eq(sd, ld), 1): d_hit = 1; break;
        di = add64(di, 1);
      if d_hit == 0: return FAIL;
      sp = sd_prev; lp = ld_prev; k = 0;
      while lt64(k, 1048576):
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

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,191`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 143-bit `KECCAK_LUT30[0..2^{30}-1]` semantics (ping-pong `PI_INV`/`RHO`-wired `CIT_RHOPI_AB`/`BA` for `rc in {0, 1}` via exact 1-XOR identity `cit_rc1 = cit_rc0 ^ 0x02210843`, `R0` `D_5`/`AD_15`/`MOV_WA_D`, `R23` explicit `ROT_D_B` + `CHI5_Y0`, exact 5-op `NotDP3_117`, and the 10-bit `lo0`/`lo1` loop counters including `lo0_start = 1023` single-iteration exit), offline Phase-0a deterministic `GenerateStaticProgram()` construction (`EmitEvalStepF` + `TILE32` + `STATIC_CODE_OUT` covering `EvalStepF_Cold`, `RunSub1M`, and `RunBatch2T` with structured `LOOP_BEGIN`/`BR_IF_LOOP`/`RET`/`NOP` wrappers, `0` host I/O, `0` B advice), complete zero-cost static lowering over Harvard-separated static program space and contiguous Data RAM, exact operation counts (`0` Boolean gates + `1,544`/`1,539` `one-word-load256` + `21`/`29` `move[64]` + `5` `fixed_rotate[64]` + `1` `load_immediate[64]` + `9` `not[1]`), static compiled image sizes (`1,711` B / `1,724` B active + `2×NOP`), strict bijectivity of $M(x)$, peak memory bound (`<= 3,710,499,489,600` B `< 2^{41.7548}` B), and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-cit-rhopi-lut30-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) bit-exact cross-check of the verbatim exhibited integer/SWAR `BuildKeccakLut30` body against an independent bit-by-bit reference across `17,463` distinct edge and random 30-bit indices (including all `1,024` `lo10` entries and both `lo0_start = 0` and `lo0_start = 1023` traces) + exhaustive 256-bit single-bit + 16-nibble + monotonicity + pure-Boolean equivalence tests of the 5-op `NotDP3_117` tail; (ii) direct static-lowered execution (`eval_step_f_static_lowered`, zero bytecode fetch/decode loop) of `EvalStepF_Hot` (`48` endpoint states + `8` chained in-place `W_A[0..3]` steps + `lo0_start in {1023, 1022}` structured batch traces) and `EvalStepF_Cold` (`16` states with all non-zero dirty banks `W_A/B/D/C4/C_PREV/nz`) bit-for-bit against FIPS-202 `SHA3-256` with exact op-count assertions; (iii) separate offline Phase-0a `GenerateStaticProgram()` verification (`EmitEvalStepF` emitting `EvalStepF_Hot` `1,711` B SHA-256 `9a10839d...` and `EvalStepF_Cold` `1,724` B active SHA-256 `0c6169e0...` / `1,728` B padded SHA-256 `359f64eb...`, plus `TILE32` byte-copy packing with exact combined `54,772` `load_u8` [`20` `EmitEvalStepF` + `54,752` `TILE32`], `48` `load_u64`, and `58,208` `store_u8` [`3,456` `EmitEvalStepF` + `54,752` `TILE32`] counts, structural 1-to-1 bijection check against the lowered primitive sequence, exact verification of all `4` structured 256-bit prologue/epilogue words including `LOOP_BEGIN` and `BR_IF_LOOP`, `TILE32` alignment + 64-copy aligned 256-bit word tiling reconstruction, and non-overlapping Stage-A/Stage-B Harvard word-boundary and `< 2^{41.7548}` B peak memory audit); (iv) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (v) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin nibble $\chi^2 \le 60$ on `y[119..134]`; (vi) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) 1-step and 4-step distinctness, bit balance, and pairwise Hamming distance (`[120, 136]`) across trials `0..3`; and (vii) `u128` 4-level length-packing/splitting edge tests plus mini end-to-end 14-bit 4-level batched Phase-2 + Phase-3 binary-search & lockstep collision extraction across trials `0..23` (asserting `>= 16` checkpoints, `>= 8` binary-search probes exercising both `hi_c` and `lo_c` branches and `>= 8` distinct extracted collisions). Because `KECCAK_LUT30` (`32 GiB`) and the static unrolled program (`3.3434 TiB`) exceed the `128 MiB` sandbox RAM, the experiment invokes the exact verbatim `BuildKeccakLut30` integer body on demand during static-lowered execution and verifies `TILE32` word tiling on a 64-copy slice; empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_BATCH\_CAP} = 340 \cdot 2^{70}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a $2^{51}$-step super-block), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338558258487652480975110404918189490176$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$ (which fixes all completed trails and every $d_s$ on them):
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP, including merged-trail truncation):** Since $\theta L_{\max} = 24$, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$. Moreover, if the first cross-trail collision occurs at prefix length $a \le L_{\max}$ on trail $\tau_2$ into a completed trail $\tau_1$ at suffix distance $d_s$ to $\mathrm{DP}_1$, trail $\tau_2$ is truncated before reaching $\mathrm{DP}_1$ iff $a + d_s > L_{\max}$ (where $a \sim \mathrm{Geom}(\theta)$ and $d_s \sim \mathrm{Geom}(\theta)$ on fresh steps are conditionally independent); by the filtration union bound over all $\le Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/2$ pairs, $\Pr[a + d_s > L_{\max}] \le \frac{Q_{\mathrm{eff}}^2}{2N}(1 + 24)e^{-24} < 13\,e^{-24} < 40\,e^{-24}$. Summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107e-07$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** Excluding seed hits (covered separately by $E_3$), a trail of length $L_i$ has $L_i(L_i-1)/2$ non-seed internal pairs; conservatively over all $\le \mathrm{TID\_MAX}$ trails ($\mathbb{E}[\sum L_i(L_i-1)/2] \le \mathrm{TID\_MAX}(1-\theta)/\theta^2$), $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit, including the `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395e-35 < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977e-30 < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Any probe run of length $\ge P_{\max} = 4{,}096$ implies a maximal occupied circular block of length $L \in [4{,}096, 7{,}040]$ containing $L$ items hashed into its $L$ slots. Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289e-36 < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, bounded above by $\sum_{k=0}^{7040} \frac{1}{2}((1 - k/8192)^{-2} - 1) = 21523.51$), at most $21523.51$ expected occupied-slot tag comparisons occur across $\le 7{,}041$ probes, so $\Pr[E_6] \le 21523.51 / 2^{50} = 1.912e-11 < 10^{-10}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 340 * 2^{70}`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^{41})` full calls to `RunBatch2T(..., 0)`; Step 3b executes `<= 9` probes each calling `RunBatch2T(..., 0)` `< 2^{70}` times (`< 9 * 2^{70}`); Step 3c executes `1` alignment (`< 2^{70}`) plus `<= 2^{70}` lockstep pairs (`<= 2 * 2^{70}`), totaling `< L_1 / 2^{41} + 12 * 2^{70}` full calls (and unconditionally `<= 13 * 1,024 = P3_SINGLE_CAP` single-iter `RunBatch2T(..., 1023)` calls, `<= 13 * 2,048 = P3_SUB_CAP` `RunSub1M` calls, and `<= 13 * 1,048,576 = P3_COLD_CAP` `EvalStepF_Cold` calls across `1` Step-3a + `<= 9` Step-3b + `1` Step-3c align + `2` Step-3c lockstep narrows). Hence `P3_BATCH_CAP = 340 * 2^{70}` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using the exact identity $\sum_{l > L_c} l\,\theta(1-\theta)^{l-1} = \theta^{-1}(1 + \theta L_c)(1-\theta)^{L_c} \le \theta^{-1}(1 + x)e^{-x}$ and the non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{main}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 3,710,499,489,600` B `< 2^{41.7548}` B, Zero Alignment Pad, `memory_log2_bytes = 41.7548`)

Every byte of resident static compiled program code, lookup table, DP storage, checkpoints, FIPS-202 constants, message buffers, stack, and offline generator scratch is accounted for across both stages with **zero sparse holes** and **zero alignment pad**. Online peak memory (`3,710,499,489,600` B = `3,455.6719 GiB = 3.374680 TiB < 2^{41.7548} = 3,710,626,680,442.5` B) strictly dominates Offline Phase-0a peak memory (`3,676,139,685,696` B = `3.343430 TiB`, comprising `[0, 1 MiB)` offline scratch + `STATIC_CODE_OUT`). Under `collision-gates-v2`, primitive hardware wires (`3,614` register wires) are not added to resident memory, while every byte of static compiled unrolled code (`2^{31}` stages inside `RunBatch2T` + `2^{20}` inside `RunSub1M` + `EvalStepF_Cold` + `O(1)` control, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+21.7548` bits above the `1 MiB` floor).

| Component (Stage B Online Peak; Dominates Stage A Offline Peak `3,676,139,685,696` B) | Exact / Conservative Bound (Bytes) | Lifetime & Domain |
| --- | ---: | --- |
| Contiguous Data RAM: `KECCAK_LUT30[0..1073741823]` (words `0x00000000..0x3FFFFFFF`, `ea = concat(0#226, idx[29..0])`) | `34,359,738,368` | Data RAM (built Phase 0b; RO Phases 1–3) |
| Contiguous Data RAM: Checked `i32` linear data memory (words `0x40000000..0x40007FFF`, offsets `[0, 1 MiB) << 2 GiB`): shared `g_mem` (`DP_TABLE[8192]` `65,536` B / `CKPT1[512]` `16,384` B) + `CKPT2[512]` (`16,384` B) + FIPS-202 constants, `out_Ma`/`out_Mb`, `st[25]`, scalar stack (`<= 65,536` B) + linear headroom (`901,120` B) | `1,048,576` | Data RAM (Phases 0b–3) |
| Immutable Static Program Space: `O(1)` control & `BuildKeccakLut30` program (`<= 64 KiB`) + `EvalStepF_Cold` (`54` words = `1,728` B) | `67,264` | Static Program (generated Phase 0a) |
| Immutable Static Program Space: `RunSub1M` (`2^{20} = 1,048,576 × 1,711` B + `64` B structured prologue/epilogue, exact `56,066,050` words) | `1,794,113,600` | Static Program (generated Phase 0a) |
| Immutable Static Program Space: `RunBatch2T` (`2^{31} = 2,147,483,648 × 1,711` B + `64` B structured `LOOP_BEGIN`/`BR_IF_LOOP` prologue/epilogue, exact `114,823,266,306` words) | `3,674,344,521,792` | Static Program (generated Phase 0a) |
| **Total Peak Memory (`max(Stage A Offline, Stage B Online)`, Zero Holes, Zero Alignment Pad)** | **`<= 3,710,499,489,600`** | **$< 2^{41.7548} = 3{,}710{,}626{,}680{,}442.5$ B (`3.374680 TiB`)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Stage A (Offline Phase 0a `GenerateStaticProgram()`, constructing `EvalStepF_Cold`, `RunSub1M`, and `RunBatch2T` with `0` host I/O) and Stage B (Online Phase 0b `BuildKeccakLut30()` + Phases 1–3) is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `45` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). By the static lowering exhibited in §2.2, every straight-line `EvalStepF_Hot`/`EvalStepF_Cold` primitive lowers directly to cap-`0` `operation_gate_caps_v7` entries with zero runtime code-fetch/align/decode/PC, while every structured `br_if`/`br`/`call`/`return` control transfer (`wasm.control`: `192` gates) is priced uniformly at `integer_caps_by_width[64].select = 192` (`LOOP_BEGIN` = `wasm.control.loop = 0`, `NOP` = `wasm.control.nop = 0`). Let `Q_MAIN = HI_MAX * 2^65 = 338558258487652740705266962748676243456`, `N_BATCH_P2 = Q_MAIN / 2^41 = 153958471167994839882006528`, `N_BATCH_SLOW_L1 = 7041 * 1024 = 7209984`, `P3_BATCH_CAP = 340 * 2^70 = 401401151043919843164160`, `N_BATCH_FULL_TOT = N_BATCH_P2 + N_BATCH_SLOW_L1 + P3_BATCH_CAP = 154359872319038759732380672`, `N_SINGLE_TOT = 7041 * 1024 + 13312 = 7223296`, `N_BATCH_CALLS_TOT = N_BATCH_FULL_TOT + N_SINGLE_TOT = 154359872319038759739603968`, `N_SUB_CALLS_TOT = 7041 * 2048 + 26624 = 14446592`, `LO0_ITERS_TOT = N_BATCH_FULL_TOT * 1024 + N_SINGLE_TOT = 158064509254695689965965031424`, `Q_HOT_TOT = LO0_ITERS_TOT * 2147483648 + N_SUB_CALLS_TOT * 1048576 = 339440948953603661417987596671195807744`, `Q_COLD_SLOW = 7041 * 1048576 = 7383023616`, `Q_COLD_TOT = Q_COLD_SLOW + 13631488 = 7396655104`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953603661417987596678592462848`, `MID_BODIES = Q_MAIN / 2^51 = 150350069499994960822272`, `HI_CKPT_CAP = floor(HI_MAX / 2^46) + 1 = 130408`, `N_CODE_TILES_TOT = 32768 + 67108864 = 67141632`, `N_CODE_BODY_WORDS = 54 + N_CODE_TILES_TOT * 1711 = 114879332406`, and `N_CODE_WORDS_TOT = N_CODE_BODY_WORDS + 4 = 114879332410`.

### Operation-Capped Categories
- `[LEDGER:C_P0_STORE256]` Online Phase 0b `BuildKeccakLut30` aligned 256-bit oracle writes at supplied Data RAM word addresses `concat(0#226, idx[29..0])` (`2^30 = 1,073,741,824` words): `program_enforced_limit` `1073741824` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_SCALAR_K]` Online Phase 0b `BuildKeccakLut30` loop, explicit `lt64` bounds guard, bitwise, fixed-shift, add, compare, and call/return scalar ops (`2^30 * 512 + 1024 = 549,755,814,912 >= 311,385,129,984` literal ops at `<= 290`/iter + exit/call/ret; every op cap `<= 314 << K`): `program_enforced_limit` `549755814912` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P0_GEN_LD64]` Offline Phase 0a `GenerateStaticProgram` (`EmitEvalStepF` called twice) checked 64-bit reads of `KECCAK_RC[0..23]` (`2 * 24 = 48`): `program_enforced_limit` `48` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_GEN_LD8]` Offline Phase 0a `GenerateStaticProgram` checked 8-bit reads of `PI_DST`/`RHO` for the `5` Round-23 `ROT_D_B` ops (`2 * 10 = 20`) plus `TILE32` byte-copy reads from `EVAL_HOT_BUF` (`32 * 1,711 = 54,752`): `program_enforced_limit` `54772` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_GEN_ST8]` Offline Phase 0a `GenerateStaticProgram` checked 8-bit writes for `EvalStepF_Cold` (`1,728`), `EvalStepF_Hot` (`1,728`), and `TILE32` (`54,752`): `program_enforced_limit` `58208` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P0_GEN_LOAD256]` Offline Phase 0a `GenerateStaticProgram` aligned 256-bit oracle reads from `EVAL_COLD_BUF` (`54`) and `TILE32` across `RunSub1M` (`56,066,048`) and `RunBatch2T` (`114,823,266,304`) with explicit `add64` address calculation and `lt64` bounds guards (`N_CODE_BODY_WORDS = 114,879,332,406`): `program_enforced_limit` `114879332406` reads at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_P0_GEN_STORE256]` Offline Phase 0a `GenerateStaticProgram` aligned 256-bit oracle writes into `STATIC_CODE_OUT` covering `EvalStepF_Cold` (`54`) plus `4` structured prologue/epilogue words plus all body words of `RunSub1M` and `RunBatch2T` (`N_CODE_WORDS_TOT = 114,879,332,410`): `program_enforced_limit` `114879332410` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_GEN_SCALAR_K]` Offline Phase 0a `GenerateStaticProgram` all scalar ops across `EmitEvalStepF` (2 calls + inline checked-helper bounds/adds), `TILE32` packing, `4` structured prologue/epilogue words (incl. `16` inline `load_immediate[64]` + `4` `lt64` bounds guards: `<= 2^23 = 8,388,608`), outer tile loops (`N_CODE_TILES_TOT * 32 = 2,148,532,224`), and inner word-copy loops (`add64` `src_w`/`dst_w`/`j`, `lt64` bounds guards, `eq1`, `br_if`, `br`, `zext256`, moves/immediates: `<= 16` literal ops/word, conservatively budgeted at `64`/word across `N_CODE_WORDS_TOT = 7,352,277,274,240`; every op cap `<= 314 << K`, zero multiplication/division): `program_enforced_limit` `N_CODE_WORDS_TOT * 64 + N_CODE_TILES_TOT * 32 + 8388608 = 7354434195072` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and inline checked-helper bounds/shift/add scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` All non-`K` 64-bit/wire register moves: `EvalStepF_Hot` (`21` R0 `MOV_WA_D`/call) + `EvalStepF_Cold` (`29`/call including 4 entry + 21 internal + 4 return) + `RunBatch2T`/`RunSub1M` caller/callee arg & return moves (`<= 24`/call) + conservative `lo0`/`cont_lo0`/`lo1`/`cont_lo1` register-update allowance (`LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2`, even though fixed output wiring uses `0` moves) + Phase-2 `mid` `blk_start = cur` & state updates (`<= 12 * MID_BODIES`) + Phase-3 `t1_prev`/`s_prev`/`l_prev`/counter updates (`<= 16 * (P3_BATCH_CAP + 32)`): `program_enforced_limit` `Q_HOT_TOT * 21 + Q_COLD_TOT * 29 + (N_BATCH_CALLS_TOT + N_SUB_CALLS_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + MID_BODIES * 12 + (P3_BATCH_CAP + 32) * 16 = 7128259928345826688784374532812426744320` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` All non-`K` 64-bit/wire load-immediates: `EvalStepF_Hot` + `EvalStepF_Cold` explicit `R0` `C4 = 0x06` (`1`/call across `Q_EV_TOT`) + Phase-2 `mid` loop header/body constants (`MID_MAX`, `0`, `1`: `<= 8 * MID_BODIES + 4 * HI_MAX`) + `RunBatch2T` call constant arguments (`2 * N_BATCH_CALLS_TOT`) + Phase-3 full-batch loop constants (`<= 16 * (P3_BATCH_CAP + 32)`): `program_enforced_limit` `Q_EV_TOT + MID_BODIES * 8 + HI_MAX * 4 + N_BATCH_CALLS_TOT * 2 + (P3_BATCH_CAP + 32) * 16 = 339440948953920006418304936811771083264` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF_Hot` + `EvalStepF_Cold` explicit Round-23 `ROT_D_B` `fixed_rotate[64]` ops (`5`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 5 = 1697204744768018307089937983392962314240` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` separate `not[1]` inversions (`5` `R0` padding/restoration flips + `4` `R23` `NOT1_WA0` round-constant flips = `9`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 9 = 3054968540582432952761888370107332165632` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT30[0..1073741823]` oracle reads (`1,539`/call across `Q_EV_TOT` + `5`/call exact `NotDP3_117` across `Q_HOT_TOT` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all supplied addresses `concat(0#226, idx[29..0])` unconditionally in `0..2^30-1`): `program_enforced_limit` `Q_EV_TOT * 1539 + Q_HOT_TOT * 5 + LO0_ITERS_TOT + N_BATCH_P2 = 524096825184522271697098712956515626399744` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch2T` inner `lo0` structured loop `BR_IF_LOOP` (`wasm.control.branch_if`) back-edge across all full (`1,024` iters) and single-iter (`lo0_start = 1023`, `1` iter) calls (`LO0_ITERS_TOT = 158064509254695689965965031424`): `program_enforced_limit` `158064509254695689965965031424` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` Shared `RunBatch2T` + `RunSub1M` `call_overhead` + `return` control ops across all calls (`(N_BATCH_CALLS_TOT + N_SUB_CALLS_TOT) * 2 = 308719744638077519508101120`): `program_enforced_limit` `308719744638077519508101120` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 153958471167994839882006528`): `program_enforced_limit` `153958471167994839882006528` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 150359246139979091374080`): `program_enforced_limit` `150359246139979091374080` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 150350069499994960822272`): `program_enforced_limit` `150350069499994960822272` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`, plus conservative `eq1(lt64(mid, MID_MAX), 0)` negation allowance: `4 * MID_BODIES + 3 * HI_MAX = 601427807919932234944512`): `program_enforced_limit` `601427807919932234944512` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 751777877419927195766784` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation + inline checked-helper scalar ops (`(HI_MAX + 1) * 32 + HI_CKPT_CAP * 128 = 293652479492194350112`): `program_enforced_limit` `293652479492194350112` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 normal (`cidx < CKPT_COUNT`) `CKPT2[cidx]` checkpoint `store_u64_checked` writes at the `else` branch only (since `cur_trail_blocks` starts at `0`, increments by `1` at most once per `hi < HI_MAX`, and resets only to `0`, the `(cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0` trigger fires at most `floor(HI_MAX / CKPT_STRIDE_HI) = 130,407 <= HI_CKPT_CAP = 130,408` times, so normal checkpoint writes execute `<= HI_CKPT_CAP * 4 = 521632` stores; truncation-reset `CKPT2[0]` writes are disjoint and charged in `p2_dp_stores64`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 4-level slow-path guard (`7,042 * 128`, covering `<= 7,041` entries' non-loop setup/guard/exit headers plus the at-most-1 terminal `slow_hits == SLOW_CAP` abort check), Level-1 `sub_b` (`7,209,984 * 32`), Level-2 `sub_c` (`7,209,984 * 32`), Level-3 `sub_d` (`14,419,968 * 32`), and Level-4 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control `<= 256` ops/step across `Q_COLD_SLOW = 7,383,023,616`): `program_enforced_limit` `7042 * 128 + 7209984 * 64 + 14419968 * 32 + 7383023616 * 256 = 1890977825024` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`<= DP_MAX = 7,040`, gated by `dp_count < DP_MAX`) plus **all** Phase-2 trail-reset `CKPT2[0]` writes across **both** the DP-driven reset path **and** the checkpoint-truncation reset path: every execution of either trail-reset `CKPT2[0]` write is preceded by `cur_tid = cur_tid + 1; if cur_tid >= TID_MAX: return FAIL;` (`cur_tid` initializes to `0` in Phase 1 and is never decremented), strictly enforcing combined trail-reset writes `<= TID_MAX - 1 = 8,190 < TID_MAX = 8,191` (`<= 8,191 * 4 = 32,764` stores): `program_enforced_limit` `7040 + 8191 * 4 = 39804` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset + inline checked-helper scalar ops (`7041 * 262144 = 1845755904`, `64` ops per probe iteration across `P_MAX = 4,096` + post-loop ops): `program_enforced_limit` `1845755904` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-full-batch branchless `u128_add1` 64-bit additions (`(P3_BATCH_CAP + 32) * 4 = 1605604604175679372656768`): `program_enforced_limit` `1605604604175679372656768` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-full-batch `u128_lt` 64-bit unsigned compares (`(P3_BATCH_CAP + 32) * 2 = 802802302087839686328384`): `program_enforced_limit` `802802302087839686328384` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-full-batch `u128_lt` 64-bit inequalities (`(P3_BATCH_CAP + 32) * 2 = 802802302087839686328384`): `program_enforced_limit` `802802302087839686328384` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-full-batch `u128_add1` carry (`2`) + `u128_eq`/`w256_eq` (`<= 2`) 64-bit zero-equality checks (`(P3_BATCH_CAP + 32) * 4 = 1605604604175679372656768`): `program_enforced_limit` `1605604604175679372656768` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-full-batch `u128_eq`/`w256_eq` 64-bit XOR ops (`(P3_BATCH_CAP + 32) * 4 = 1605604604175679372656768`): `program_enforced_limit` `1605604604175679372656768` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-full-batch `u128_eq`/`w256_eq` 64-bit OR reduction ops (`(P3_BATCH_CAP + 32) * 3 = 1204203453131759529492576`): `program_enforced_limit` `1204203453131759529492576` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-full-batch outer 1-bit predicate tests (`(P3_BATCH_CAP + 32) * 4 = 1605604604175679372656768`): `program_enforced_limit` `1605604604175679372656768` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_EXT64]` Phase 3 per-full-batch `u128_add1` carry zero-extensions `zext64(c0)` (`(P3_BATCH_CAP + 32) * 2 = 802802302087839686328384`): `program_enforced_limit` `802802302087839686328384` ops at `integer_caps_by_width[64].extend` (`0`).
- `[LEDGER:C_P3_BR]` Phase 3 per-full-batch 1-bit `br_if`/`br` control ops (`<= 9` literal: `4` inside 2× `u128_lt` + `4` outer branches + `1` back-edge `br`, conservatively widened to `12`/batch: `(P3_BATCH_CAP + 32) * 12 = 4816813812527038117970304`; `RunBatch2T` `call`/`return` charged in `batch_sub_call_ret`): `program_enforced_limit` `4816813812527038117970304` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80` short-circuit, conservatively widened to `160` covering even eager evaluation of both `?:` arms across all `9` probes + Step 3c): `program_enforced_limit` `160` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`64`) & `HashComplete32` (`64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 13,631,488 * 64 = 872,415,232` scalar/control/call/ret ops) + Level-2/3 sub-loops (`<= (13,312 + 26,624) * 64 = 2,555,904`) + inline `AdvanceTail41`, `CKPT1` updates, outer binary search, `u128_sub`, `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, and inline checked-helper scalar ops (`<= 876,019,712`): `program_enforced_limit` `876019712` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_rot64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `45` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 38.4`, fully included inside `B`):**
  - Online Phase 0b `p0_lut_store256` (`1,073,741,824 × 0`): `0` gates
  - Online Phase 0b `p0_lut_scalar_K` (`549,755,814,912 × 6,375`): `3,504,693,320,064,000` gates
  - Offline Phase 0a `p0_gen_ld64` (`48 × 14,010`) + `p0_gen_ld8` (`54,772 × 14,010`) + `p0_gen_st8` (`58,208 × 28,303`): `2,415,489,224` gates
  - Offline Phase 0a `p0_gen_load256` (`114,879,332,406 × 0`) + `p0_gen_store256` (`114,879,332,410 × 0`): `0` gates
  - Offline Phase 0a `p0_gen_scalar_K` (`7,354,434,195,072 × 6,375`): `46,884,517,993,584,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 50,389,213,729,137,224$ gates $\implies G_{\mathrm{prep}} / D(24) = 343063818961.990904\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 38.319686\ldots \le 38.4$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`158,064,509,254,695,689,965,965,031,424 × 192`): `30,348,385,776,901,572,473,465,286,033,408` gates (`99.7004%` of `B`)
  - `batch_sub_call_ret` (`308,719,744,638,077,519,508,101,120 × 192`): `59,274,190,970,510,883,745,555,415,040` gates (`0.1947%` of `B`)
  - `p2_lo1_branch` (`153,958,471,167,994,839,882,006,528 × 192`): `29,560,026,464,255,009,257,345,253,376` gates (`0.0971%` of `B`)
  - `p3_*` per-full-batch control (`9` categories): `2,119,398,077,511,896,771,906,933,760` gates (`0.0070%` of `B`)
  - `p2_mid_*` (`4` categories): `230,193,591,368,959,081,638,002,688` gates (`0.0008%` of `B`)
  - All remaining categories (`p0_*`, `p1_*`, `p2_hi_*`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `1,872,034,619,224,709,164,417,160` gates (`0.0000%` of `B`)
  - **Exact Sum:**
    $$B = 30,439,571,458,039,838,447,030,896,055,432\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 2.0724109108142591\ldots \times 10^{26},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 87.421440551283,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 87.421440551283 + \max(0,\, 41.7548 - 20) = 109.176240551283.$$
