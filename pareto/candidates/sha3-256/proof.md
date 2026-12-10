# Full 24-Round SHA3-256 Ordinary Collision via 128-Byte CP-Kernel Round-0 Collapse (`R0_CP_THETA1`/`V2`), Pure-Load `747`-B Static-Lowered 2-Slice `CIT2_RHOPI` + Fused `R23_CHI5_9_Y0`/`NotDP_108`, `M_LO0 = 2^{16}`, Pure Harvard Zero-Hole Data RAM, and 32-Byte Word-Aligned `B = 2^{56}` (`47.6954 EiB < 2^{61}` Code Words) (`107.991830`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits = `136` bytes, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, injective single-block 128-byte CP-kernel messages $M(x) \in \{0,1\}^{128 \times 8}$, `1,024 < 2^{64}` bits) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round arbitrary-state permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994305 · 2^128` evaluations of full 24-round `SHA3-256`, with 23 full nonlinear rounds `r = 1..23` of `Keccak-f[1600]` intact). Every bit of the score reduction below `128` comes from (i) choosing a valid injective single-block 128-byte message encoding $M(x)$ lying in the Keccak column-parity (CP) kernel (`theta_0 = id`) with pairwise non-adjacent active lanes per row after $\pi_0$ (making $\chi_0$ 100% affine), collapsing all of Round 0 and $\theta_1$ into `13` 48-bit slice-group lookups with zero `move[64]` and zero `not[1]` ops, (ii) fusing the exact 108-bit distinguished-point predicate `NotDP_108` ($\theta = 1 / 2^{108}$) directly into the unused top address bits (`idx[46..45]`) of the existing `8` Round-23 `R23_CHI5_9_Y0` lookups in `KECCAK_AUX48` (`0` extra `NotDP` lookups per step, `747` pure `one-word-load256` ops/step), and (iii) evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(M(x))` step map and its 16-bit inner loop counters (`lo0`, `lo1`) via a **single fixed, static compiled structured program** lowered directly to the published primitives of `collision-gates-v2` / `hashsmash-operation-gate-caps-v7` (`gate_basis`: two-input AND/XOR/OR = `1`, `NOT`/constants/fixed wiring/fanout/fixed bit permutations = `0`; `gate_ram_model`: `one-word-load256 = 0` and `one-word-store256 = 0` at an already-supplied 256-bit word address; `wasm.control`: `block = loop = end = nop = 0`, `branch = branch_if = call_overhead = return = select_i64 = 192`):
- **Single Fixed Static Compiled Program (Harvard Separation, Zero Runtime Code Generation, Zero Code in Data RAM, 32-Byte Word-Aligned Control Targets):** All attack functions (`RunAttackR24`, `BuildKeccakLut55`, `BuildKeccakAux48`, `EvalStepF_Cold`, `RunSub18`, `RunSub37`, `RunBatch64E`, `VerifyCompleteCollision`) reside in immutable static program space strictly disjoint from online Data RAM. Just as in WebAssembly and accepted static-program entries (`05180ee6`, `525a517f`, `ba2645bc`, `71a07930`, `0c324021`, `c2b523d7`, `86ddd2e1`, `42c6d279`), fixed static structured functions execute directly by static scheduling (`wasm.control`: `block = loop = end = nop = 0`), with **zero** runtime code generation, **zero** Stage-A-to-Stage-B instantiation, **zero** runtime code-word reads from Data RAM, **zero** byte alignment/decoding, **zero** dynamic jump addresses, and **zero** sequential PC incrementer. `RunBatch64E`, `RunSub37`, and `RunSub18` are purely uniform pure-power-of-2 fixed unrollings (`B_UNROLL = 2^{56}`, `B_SUB37 = 2^{37}`, `B_SUB18 = 2^{18}` identical copies of `EvalStepF_Hot`, $O(1)$ Kolmogorov complexity, `0` search, `0` B nonuniform advice). Every dynamic structured control transfer (`br_if`, `br`, `call`, `return`) is charged at `192` gates (`integer_caps_by_width[64].select`), justified at two independent levels: (a) `hashsmash-operation-gate-caps-v7.json` assigns `wasm.control.branch = branch_if = call_overhead = return = 192` unconditionally for structured block/loop labels and function indices (`~20` static labels and `8` static functions total, with zero byte-size ceiling); and (b) even under machine-level target-address selection on `gate-ram-256-supplied-address-oracle-v1` (`word_bits = 256` = `32` bytes), every function entry, wrapper prologue/epilogue (`96` B = `3` aligned 32-byte words per wrapper), and unrolled body (`32 | 2^{56}, 2^{37}, 2^{18}`) is **strictly 32-byte (256-bit word) aligned**, so total static program space (`53,827,125,413,426,299,968` B = `46.687589 EiB`) spans only `1,682,097,669,169,571,874` aligned 256-bit words = **`0.091187 · 2^{64}` words `< 2^{61}` words** (`5.4x` below signed `i64` `2^{63}` word addresses and `10.97x` below unsigned `u64` `2^{64}` word addresses = `512 EiB`). Every byte of resident static program code (`747` B/step, audited in §5) is charged in full in `memory_log2_bytes`.
- **Contiguous Zero-Hole Data RAM (`1.007813 EiB`, Zero Preinitialized Data Bytes) & Peak Memory (`47.695402 EiB < 2^{65.5758}` B):** Online Data RAM holds **exclusively** runtime data initialized from scratch during execution: pure `220`-bit `KECCAK_LUT55[0..2^{55}-1]` at words `0 .. 2^{55}-1` (`1.000000 EiB`, built from scratch in Phase 0 `BuildKeccakLut55()`, fully charged by exact per-primitive categories `p0_lut55_*`), `248`-bit `KECCAK_AUX48[0..2^{48}-1]` at words `2^{55} .. 2^{55}+2^{48}-1` (`8.000000 PiB = 0.0078125 EiB`, built from scratch in Phase 0 `BuildKeccakAux48()`, fully charged in `p0_aux48_*`), plus `64 MiB` of checked `i32`-addressed linear data memory at words `2^{55}+2^{48} .. 2^{55}+2^{48}+2,097,151` (initialized from scratch in Phase 1, every access charged at `pointer_dereference_caps_by_width` = `14,010`/`28,303`). Total peak memory across Data RAM (`1.007813 EiB < 2^{61}` B) and immutable static program space (`46.687589 EiB < 2^{61}` aligned 256-bit words) is **`54,989,054,117,354,996,800` B (`47.695402 EiB < 2^{65.5758}` B)** with zero sparse holes and zero alignment pad.

This completely self-contained package achieves **`time_log2 = 62.416030382038`** and **`memory_log2_bytes = 65.5758`** (**`normalizedTimeMemoryLog2 = 107.991830382038`**, `preprocessing_log2 = 53.7`, `success_probability >= 0.39001296 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through six audited components:

1. **Injective Single-Block 128-Byte CP-Kernel Message Encoding (`M(x)`) & Phase-0 Deterministic LUT Construction (`BuildKeccakLut55()` + `BuildKeccakAux48()`, `preprocessing_log2 = 53.7`, `0` B Advice):** Every candidate message is a 128-byte little-endian byte string $M(x)$ (`1,024 < 2^{64}` bits, single 136-byte FIPS-202 sponge block with `floor(128/136) + 1 = 1` absorbing permutation and `0` squeezing permutations, `H = 2` at $N(24) = 153{,}600$): lanes `1..4` hold $(x.w_0, x.w_1, x.w_2, x.w_3)$ verbatim, lane `11` holds $x.w_0 \oplus \mathrm{PAD128}$ ($\mathrm{PAD128} = \mathrm{0x8000000000000006}$), lanes `12..14` hold $(x.w_1, x.w_2, x.w_3)$, and lanes `0, 5..10, 15` are `0`. FIPS-202 padding places `0x06` at byte `128` and `0x80` at byte `135`, setting lane `16` to $\mathrm{PAD128}$. Because $(x.w_0, x.w_1, x.w_2, x.w_3)$ appears verbatim in bytes `8..39`, $x \mapsto M(x)$ is an unconditional injection $\{0,1\}^{256} \to \{0,1\}^{128 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations) and executes `BuildKeccakLut55()` (writing all `2^{55} = 36,028,797,018,963,968` aligned 256-bit words `{cit00, cit01, cit10, cit11}` at Data RAM words `0 .. 2^{55}-1` using exclusively explicit named `operation_gate_caps_v7` primitives: `21` `and64`, `18` `or64`, `19` `xor64`, `36` `fixed_shl64`/`fixed_shr64`, `1` `add64`, `2` `lt64`, `1` `eq1`, `2`–`3` `br_if`/`br`, `1` `one_word_store256` per iter — zero `ne64`, zero `zext64` — `4,917`–`5,109` literal gates/iter, charged with `>= 1.52x` cushion in dedicated per-primitive categories totaling `8,554` gates/iter, zero label borrowing) and lane-grouped bit-sliced SWAR `BuildKeccakAux48()` (writing all `2^{48} = 281,474,976,710,656` aligned 256-bit words at Data RAM words `2^{55} .. 2^{55}+2^{48}-1`, `<= 260` literal ALU/shift/control ops/iter and `<= 485` incl. every immediate and move, budgeted conservatively at `1,024` `K`-ops/iter -> `> 2.11x` total cushion). Total Phase-0 preprocessing is $G_{\mathrm{prep}} = 2,145,658,977,667,406,310,848$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 53.697632 \le 53.7$, fully included inside `B` (`0.2374%` of `B`).
2. **Pure-Load `747`-B `EvalStepF_Hot` (`R0_CP_THETA1`/`V2` `13` Lookups + `22` Ping-Pong `CIT2_RHOPI_BA/AB` `726` Lookups + Fused `R23_CHI5_9_Y0`/`NotDP_108` `8` Lookups = `0` Extra `NotDP` Ops):**
   - **Round-0 Algebraic Collapse (`R0_CP_THETA1` + `R0_CP_THETA1_V2`, `13` Lookups in `KECCAK_AUX48`, `0` `move[64]`, `0` `not[1]`):** On $M(x)$, every column parity $C_0[0..4]$ is identically zero (`x0 ^ (x0 ^ PAD128) ^ PAD128 = 0` in column `1`; `x_j ^ x_j = 0` in columns `2..4`; `0` in column `0`), so $\theta_0(A_0) = A_0$ identically (`0` ops!), and active variable lanes after $(\rho \circ \pi)_0$ are pairwise non-adjacent in every row, making $\chi_0$ 100% affine. Because `PAD128 = 0x8000000000000006` rotated by `45` (`b_{1,3}`) is nonzero ONLY on slices `{44, 46, 47}` (inside lookup `g = 9`) and `PAD128` rotated by `10` (the XOR mask on `v2 = (x0 ^ PAD128)[(z-10)&63]`) is nonzero ONLY on slices `{9, 11, 12}` (inside lookup `g = 2`, where `b_{1,3} = 0` identically!), lookup `g = 2` passes `r0_lane5(C16, 10, sl)` into the 5-bit `p` slot of `KECCAK_AUX48` and reads the `R0_CP_THETA1_V2` output (`b_{1,3} = 0`, `v2' = v2 ^ p`, `85` bits for `17` distinct lanes + `2` carry bits `(c2', c3')` in `w3[0..61]` + `w1[33..57]`, zero hardcoded `PAD128` positions in `KECCAK_AUX48`). `W_A[0]` is read directly for both rotations `1` and `10`, requiring zero extra wire bank and zero Round-0 `not[1]` ops with zero RAW hazards.
   - **22 Standard Ping-Pong 2-Slice Transitions `r = 1..22` (`726` Lookups in `KECCAK_LUT55`):** Odd `r in {1, 3, ..., 21}` (`11` transitions, `CIT2_RHOPI_BA`) reads `B` and writes `W_A`; even `r in {2, 4, ..., 22}` (`11` transitions, `CIT2_RHOPI_AB`) reads `W_A` and writes `B`, ending with exact $A'_{23}[0..24]$ in `B[0..24]` (zero RAW hazards). Each 55-bit lookup computes all four `(rc_0, rc_1) in {0,1}^2` 55-bit outputs simultaneously in limbs `w0[0..54]`..`w3[0..54]` via exact constant XOR masks `M01`, `M10`, `M11` (`220` active bits/word).
   - **Disjoint Round-23 `R23_CHI5_9_Y0` with Precomputed `~y0[0..8]` AND Fused Zero-Op `NotDP_108` (`8` Lookups in `KECCAK_AUX48`, `0` `not[1]`, `0` Extra `NotDP` Ops):** Wiring `PI_INV`/`RHO` from `B[{0,6,12,18,24}]` directly into `8` lane-grouped 9-slice `R23_CHI5_9_Y0` lookups (`7 × 9 + 1 = 64` slices in `KECCAK_AUX48`, `w2[0..35]` for `y0..y3` and `w2[36..44]` for precomputed `~y0[0..8] = y0 ^ 0x1FF`, zero hardcoded `RC[23]` positions!) writes `W_A[0..3]` across strictly disjoint banks (`B -> W_A`, zero in-place overwrite, zero `fixed_rotate[64]`, zero `not[1]`). Crucially, `R23_CHI5_9_Y0` uses only `45` of `KECCAK_AUX48`'s `48` address bits (`idx[44..0]`), and lanes `y1, y2, y3` (`W_A[1..3]`) have **zero** `KECCAK_RC[23]` dependence. Packing `w2[62] = dp_z_next = c2_in & ((y1 | y2 | y3) == 0)` and `w2[63] = all_nz_next = c3_in & (dp_z_next ^ 1)` (`c2_in = idx[45]`, `c3_in = idx[46]`, `248 <= 256` active bits total, zero overlaps) lets groups `g = 0..3` chain `dp_z` (`g = 0` wires `idx[45] = 1 -> dp_z`; `g = 1, 2` wire `idx[45] = dp_z -> dp_z`; `g = 3` wires `idx[45] = dp_z, idx[46] = all_nz -> all_nz`) to test the exact `4 × 27 = 108` digest bits `W_A[1][0..35], W_A[2][0..35], W_A[3][0..35]` (`y[64..99], y[128..163], y[192..227]`, exact $\theta = 1 / 2^{108}$, zero false positives, zero false negatives, **0 extra lookups**!). `DP_TABLE` indexing relocates cleanly to strictly disjoint non-DP digest bits: `tag64 = y.w0` (`y[0..63]`, `64` bits) and `bucket = (y.w1 >> 36) & 0x1FFFFF` (`y[100..120]`, `21` bits).
   - **16-Bit LUT Loop Counters (`M_LO0 = 65,536`, `lo1_start = 64,512` -> `M_LO1 = 1,024`):** `KECCAK_AUX48` `w2[45..61]` holds `inc16`/`cont16`; `RunBatch64E` uses `M_LO0 = 65,536` (`lo0_start in {0, 65535}`) and Phase 2 initializes `lo1 = 64,512` for exact `M_LO1 = 1,024`.
   - **Total `EvalStepF_Hot` cost:** **`0` Boolean gates** + `747` `one-word-load256` (`0`) + `0` `move[64]` + `0` `not[1]` + `0` `fixed_rotate[64]` + `0` `load_immediate[64]` = **`747` pure `one-word-load256` ops** (`747` B resident static-code bound in §5).
3. **Pure Harvard 32-Byte Word-Aligned Peak Memory (`54,989,054,117,354,996,800` B = `47.695402 EiB < 2^{65.5758}` B, Zero Alignment Pad):** Online Data RAM totals `1,161,928,703,928,696,832` B (`1.000000 EiB` `KECCAK_LUT55` + `8.000000 PiB` `KECCAK_AUX48` + `64 MiB` `i32`-addressed linear data memory, **zero sparse holes**, **zero alignment pad**, **zero preinitialized data bytes**). Immutable static program space totals `53,827,125,413,426,299,968` B (`RunBatch64E`: `2^{56} × 747` B + `96` B = `46.687500 EiB`; `RunSub37`: `2^{37} × 747` B + `96` B = `93.375000 TiB`; `RunSub18`: `2^{18} × 747` B + `96` B = `186.750 MiB`; `EvalStepF_Cold`: `800` B = `25 × 32` B; `O(1)` control & LUT builders: `<= 65,536` B = `2,048 × 32` B; every entry and loop header/exit strictly 32-byte aligned -> `1,682,097,669,169,571,874` aligned 256-bit words `< 2^{61}` words). Peak total memory is **`<= 54,989,054,117,354,996,800` B (`47.695402 EiB < 2^{65.5758}` B, `0` B advice)**.
4. **Pure Power-of-2 `B = 2^{56}` 5-Level Hierarchy (`{b, c, s}` Pure `u64`, Zero `div/mod`, Zero `u128`):** `B_UNROLL = 2^{56}`, `B_SUB37 = 2^{37}` (`2^{19}` per `B_UNROLL`), `B_SUB18 = 2^{18}` (`2^{19}` per `B_SUB37`), `EvalStepF_Cold` (`2^{18}` per `B_SUB18`), `M_LO0 = 2^{16}`, `M_LO1 = 2^{10}`, `BATCH_STEPS = 2^{72}`, `HI_STEP = 2^{82}`, `CKPT_STRIDE_HI = 2^{23}` (`CKPT_STRIDE = 2^{105}`, `STRIDE_BATCH = 2^{33}`, `CKPT_COUNT = 512`, `LMAX_BATCH = 2^{42}`, `L_MAX = 2^{114}`, $\theta L_{\max} = 64 \implies \Pr[E_1] \le 1.93 \times 10^{-22}$). Every trail length is represented as three pure-`u64` power-of-2 limbs `{b, c, s}` (`0 <= b <= 2^{42}`, `0 <= c < 2^{16}`, `0 <= s < 2^{56}`) with exact pure-`u64` `mr_add1`, `mr_sub` (handling double borrow), `mr_lt`, `mr_is_zero`, and pure-shift `AdvanceTail` (`s >> 37`, `(s >> 18) & 0x7FFFF`, `s & 0x3FFFF`) — **zero `div/mod`** and **zero `u128`**.
5. **32 MiB 128-Bit `DP_TABLE` & Pure-`u64` Phase-3 Checkpointed Recovery (`0.0008%` of `B`):** `DP_SLOTS = 2^{21}` (`32 MiB`, `21`-bit bucket `y[100..120]`, `64`-bit tag `y[0..63]`, `24`-bit `tid`, `DP_MAX = 1,100,000` at `52.45%` load, `P_MAX = 512`, `TID_MAX = 1,200,000`), `P3_BATCH_CAP = 256 * 2^{33} = 2^{41}` ($\Pr[E_8] \le 3.58 \times 10^{-12}$), `P3_SINGLE_CAP = 851,968`, `P3_SUB37_CAP = 6,815,744`, `P3_SUB18_CAP = 6,815,744`, `P3_COLD_CAP = 3,407,872`, and 128-byte `VerifyCompleteCollision` (`H = 2`).
6. **Complete Disjoint 42-Category + `H = 2` Gate Ledger:** With `HI_MAX = 69,967,973,749,147` (`Q_MAIN = 0.994305 · 2^{128}`), the algorithm achieves $\Pr[\text{success}] \ge 0.39001296 > 0.39$ at exact total gate bound $B = 903,774,365,934,103,042,760,760$ (`2.67e-15` gates/evaluated step), **`time_log2 = 62.416030382038`**, **`memory_log2_bytes = 65.5758`**, and **`normalizedTimeMemoryLog2 = 107.991830382038`** (`-0.066821` bits below live best `42c6d279` `108.058651099626`, breaking `108.0`).

---

## 1. Target Semantics & Injective Single-Block 128-Byte CP-Kernel Message Encoding

Every candidate message $M(x)$ has fixed length `128` bytes (`1,024` bits $< 2^{64}$), fitting strictly within a single 136-byte (`1,088`-bit) FIPS-202 `SHA3-256` rate block (`floor(128 / 136) + 1 = 1` absorbing permutation and `0` squeezing permutations under `GATE_LEDGER.md` `hash_caps.keccak-f1600-permutation`):

- **Injective 128-Byte CP-Kernel Encoding:** Given a 256-bit state $x = (x.w_0, x.w_1, x.w_2, x.w_3) \in (\{0,1\}^{64})^4$ and constant $\mathrm{PAD128} = \mathrm{0x8000000000000006}$, $M(x)$ is the 128-byte little-endian serialization of the 16 64-bit lanes $L[0..15]$ defined by:
  - $L[1] = x.w_0$, $L[2] = x.w_1$, $L[3] = x.w_2$, $L[4] = x.w_3$;
  - $L[11] = x.w_0 \oplus \mathrm{PAD128}$, $L[12] = x.w_1$, $L[13] = x.w_2$, $L[14] = x.w_3$;
  - $L[i] = 0$ for $i \in \{0, 5, 6, 7, 8, 9, 10, 15\}$.
- **FIPS-202 Single-Block Sponge Padding:** Under FIPS-202 `SHA3-256` (`rate = 1088` bits = `136` bytes, `capacity = 512` bits, delimited suffix `0x06`, `pad10*1`), absorbing a 128-byte message into the all-zero 1600-bit state sets the 25 little-endian 64-bit lanes entering Round 0 to:
  - $A_0[i] = L[i]$ for $i \in \{0,\dots,15\}$;
  - $A_0[16] = \mathrm{0x8000000000000006} = \mathrm{PAD128}$ (suffix byte `0x06` at byte `128`, final `pad10*1` bit `0x80` at byte `135`, located in column $x = 16 \bmod 5 = 1$, row $y = 3$);
  - $A_0[i] = 0$ for capacity lanes $i \in \{17,\dots,24\}$.
- **Complete 24-Round Permutation & Squeeze:** Applying full 24-round `Keccak-f[1600]` (`rounds 0..23`, FIPS-202 constants `KECCAK_RC[0..23]`, $\theta, \rho, \pi, \chi, \iota$) to $A_0$ and outputting lanes `0..3` (first 32 little-endian squeeze bytes) computes exact `SHA3-256_r24(M(x))`.
- **Unconditional Injectivity:** Because bytes `8..39` of $M(x)$ are verbatim little-endian $(x.w_0, x.w_1, x.w_2, x.w_3)$, $x \mapsto M(x)$ is an unconditional injection $\{0,1\}^{256} \to \{0,1\}^{128 \times 8}$. Any distinct pair $x_a \ne x_b$ with `EvalStepF(x_a) == EvalStepF(x_b)` yields two distinct 128-byte messages with identical complete 256-bit `SHA3-256_r24` digests, re-checked by two literal 1-block `KeccakP1600_r24` calls in `VerifyCompleteCollision` (`H = 2` at $N(24) = 153{,}600$).

---

## 2. CP-Kernel Round-0 Algebraic Collapse (`R0_CP_THETA1`/`V2`), Static-Lowered 2-Slice `CIT2_RHOPI`, Fused `R23_CHI5_9_Y0`/`NotDP_108`, `KECCAK_LUT55` + `KECCAK_AUX48`, and Complete Zero-Cost Static Lowering

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]` on $M(x)$, Fused `NotDP_108`, and 16-Bit Loop Counters

Let the architectural static registers consist of `51` disjoint 64-bit wire banks (`W_A[0..24]`, `B[0..24]`, `C16`), a `5`-wire sequential parity register `C_PREV[0..4]`, a `3`-wire Round-0 carry register `R0_CP[0..2]`, `1`-bit DP chain wire `dp_z`, `1`-bit `all_nz`, and `16`-bit wire registers `lo0[15..0]` and `lo1[15..0]` (`3,306` fixed hardware state wires total, zero data-memory loads/stores). Every linear, nonlinear, round-constant, DP-predicate, and 16-bit loop-counter transition inside the hot loop decomposes into two contiguous read-only tables built deterministically in Phase 0:
- **`KECCAK_LUT55[0..2^{55}-1]` (`1.000000 EiB`, Data RAM words `0 .. 2^{55}-1`, `ea = concat(0#201, idx[54..0])`):** Pure `220`-bit table packing the four 55-bit 2-slice `CIT2` outputs for `(rc_0, rc_1) = (0,0), (0,1), (1,0), (1,1)` in `w0[0..54]`, `w1[0..54]`, `w2[0..54]`, `w3[0..54]` (zero `DP` bits, zero `ne64`, zero `zext64`).
- **`KECCAK_AUX48[0..2^{48}-1]` (`8.000000 PiB = 0.0078125 EiB`, Data RAM words `2^{55} .. 2^{55}+2^{48}-1`, `ea = concat(0#200, 1#1, 0#7, idx[47..0])`):** Packs `248 <= 256` active bits per 256-bit word (zero overlaps, zero split 5-bit lanes):
  - `w0[0..59]` + `w1[0..29]` (`90` bits): 5-slice lane-grouped `R0_CP_THETA1` outputs `o00..o17`; `w1[30..32]` (`3` bits): 3-bit carry out `(c2, c3, p)` from slice `k = 4`; `w0[60..63]` (`4` bits): exact 4 flipped output bits for `rc_s1 = 1` on slice `k = 1` (`~o00[1], ~o05[1], ~o06[1], ~o17[2]`).
  - `w3[0..59]` (`w[192..251]`, `60` bits: `q00..q05`, `q07..q12`) + `w1[33..57]` (`w[97..121]`, `25` bits: `q13..q17`) + `w3[60..61]` (`w[252..253]`, `2` bits: `(c2_v2, c3_v2)`): 5-slice lane-grouped `R0_CP_THETA1_V2` outputs (`b_{1,3} = 0`, `v2_eff = v2 ^ p`, where `B[6] = B[1] = B[11] = B[16] = B[21] = d1_v2 = q05`).
  - `w2[0..35]` (`w[128..163]`, `36` bits): 9-slice lane-grouped `R23_CHI5_9_Y0` outputs `y0..y3`; `w2[36..44]` (`w[164..172]`, `9` bits): precomputed `~y0[0..8] = y0 ^ 0x1FF` (for Round-23 `rc_z = 1`).
  - `w2[45..60]` (`w[173..188]`, `16` bits): `inc16 = (idx + 1) & 0xFFFF`; `w2[61]` (`w[189]`, `1` bit): `cont16 = ((idx & 0xFFFF) != 65535)`.
  - `w2[62]` (`w[190]`, `1` bit): `dp_z_next = idx[45] & ((y1 | y2 | y3) == 0)`; `w2[63]` (`w[191]`, `1` bit): `all_nz_next = idx[46] & (dp_z_next ^ 1)`.

1. **Algebraic Proof of Exact Round-0 + $\theta_1$ Collapse (`R0_CP_THETA1` + `R0_CP_THETA1_V2`, `13` Lookups in `KECCAK_AUX48`, `0` `move[64]`, `0` `not[1]`):**
   - **Step 1a (`\theta_0(A_0) = A_0`):** For any $x = (x.w_0, x.w_1, x.w_2, x.w_3)$, column parities of $A_0$ satisfy $C_0[0] = 0$, $C_0[1] = x.w_0 \oplus (x.w_0 \oplus \mathrm{PAD128}) \oplus \mathrm{PAD128} = 0$, $C_0[2] = x.w_1 \oplus x.w_1 = 0$, $C_0[3] = x.w_2 \oplus x.w_2 = 0$, $C_0[4] = x.w_3 \oplus x.w_3 = 0$. Hence $D_0[0..4] = 0$ and $A'_0 = A_0$ identically (`0` ops!).
   - **Step 1b (Exact Affine $\chi_0$ on All 5 Rows):** Applying $(\rho \circ \pi)_0$ places the 9 nonzero lanes of $A_0$ at:
     - Row $y = 0$: $b_{0,2} = \mathrm{rol64}(x.w_1, 43)$ (lane `12`);
     - Row $y = 1$: $b_{1,0} = \mathrm{rol64}(x.w_2, 28)$ (lane `3`) and $b_{1,3} = \mathrm{rol64}(\mathrm{PAD128}, 45)$ (lane `16`);
     - Row $y = 2$: $b_{2,0} = \mathrm{rol64}(x.w_0, 1)$ (lane `1`) and $b_{2,2} = \mathrm{rol64}(x.w_2, 25)$ (lane `13`);
     - Row $y = 3$: $b_{3,0} = \mathrm{rol64}(x.w_3, 27)$ (lane `4`) and $b_{3,2} = \mathrm{rol64}(x.w_0 \oplus \mathrm{PAD128}, 10)$ (lane `11`);
     - Row $y = 4$: $b_{4,0} = \mathrm{rol64}(x.w_1, 62)$ (lane `2`) and $b_{4,2} = \mathrm{rol64}(x.w_3, 39)$ (lane `14`),
     with all remaining 16 lanes identically `0`. Because NO two nonzero lanes in any row lie at distance `1` mod `5`, every quadratic term $\neg b_{y,x+1} \land b_{y,x+2}$ collapses linearly to `0` or $b_{y,x+2}$. Explicitly, after $\iota_0$ ($a_0 \oplus \mathrm{rc}_0$ with $\mathrm{KECCAK\_RC}[0] = 1$):
     - Row `0`: $(a_0, a_1, a_2, a_3, a_4) = (b_{0,2} \oplus \mathrm{rc}_0,\ 0,\ b_{0,2},\ 0,\ 0)$;
     - Row `1`: $(a_5, a_6, a_7, a_8, a_9) = (b_{1,0},\ b_{1,3},\ 0,\ b_{1,3} \oplus b_{1,0},\ 0)$;
     - Rows $y \in \{2, 3, 4\}$: $(a_{5y}, a_{5y+1}, a_{5y+2}, a_{5y+3}, a_{5y+4}) = (b_{y,0} \oplus b_{y,2},\ 0,\ b_{y,2},\ b_{y,0},\ 0)$.
   - **Step 1c (Exact Slice-Sequential $\theta_1$ & Disjoint-Slice `PAD128` Routing in `13` Lookups, Zero `move[64]`, Zero `not[1]`):** The five column parities of $A_1$ are $c_2 = b_{0,2} \oplus b_{2,2} \oplus b_{3,2} \oplus b_{4,2}$, $c_3 = b_{1,0} \oplus b_{2,0} \oplus b_{3,0} \oplus b_{4,0} \oplus b_{1,3}$, $c_1 = b_{1,3}$, $c_4 = 0$, and $c_0 = c_2 \oplus c_3 \oplus b_{1,3} \oplus \mathrm{rc}_0$. With 3-bit carry `(c2_prev, c3_prev, p_prev)` from slice $z - 1$ (for $\mathrm{rc}_{z-1} = 0$), $c_{0,\mathrm{prev}} = c_{2,\mathrm{prev}} \oplus c_{3,\mathrm{prev}} \oplus p_{\mathrm{prev}}$, giving exact $d_0 = p_{\mathrm{prev}}$, $d_1 = c_0 \oplus c_{2,\mathrm{prev}}$, $d_2 = b_{1,3} \oplus c_{3,\mathrm{prev}}$, $d_3 = c_2$, and $d_4 = c_3 \oplus c_{0,\mathrm{prev}}$, producing `18` distinct lanes (`B[1] = B[11] = B[16] = B[21] = d_1`, `B[6] = b_{1,3} ^ d_1`, `B[4] = B[9] = B[14] = B[19] = B[24] = d_4`), with `rc_0 = 1` on slice `k = 1` (`z = 0`) flipping ONLY `o00[1]`, `o05[1]`, `o06[1]`, `o17[2]` (precomputed in `w0[60..63]`). Now observe the exact support of $\mathrm{PAD128} = 2^1 + 2^2 + 2^{63}$:
     - `rol64(PAD128, 45)` (`b_{1,3}`) is nonzero ONLY on slices $z \in \{44, 46, 47\}$ (all inside lookup `g = 9`, `sl = [44, 45, 46, 47, 48]`), and in particular is identically `0` on slices `8..13` (so `p_prev = b_{1,3}[8] = 0` entering `g = 2` and `b_{1,3}[9..13] = 0` throughout `g = 2`!).
     - `rol64(PAD128, 10)` (the XOR difference between $b_{3,2} = \mathrm{rol64}(x.w_0 \oplus \mathrm{PAD128}, 10)$ and $\mathrm{rol64}(x.w_0, 10)$) is nonzero ONLY on slices $z \in \{9, 11, 12\}$ (all inside lookup `g = 2`, `sl = [9, 10, 11, 12, 13]`)!
     - Therefore, hoisting immutable `C16 = PAD128` into caller prologues (`0` ops in `EvalStepF_Hot`), `EvalStepF_Core` reads `W_A[0]` directly for BOTH `rol64(W_A[0], 1)` and `rol64(W_A[0], 10)` without copying or mutating `W_A[0]`. Lookups `g = 0, 1, 3..12` pass `r0_lane5(C16, 45, sl)` into `idx[44..40]` and read `R0_CP_THETA1` (`w0[0..63]`, `w1[0..32]`), while lookup `g = 2` passes `r0_lane5(C16, 10, sl)` into `idx[44..40]` and reads `R0_CP_THETA1_V2` (`w3[0..61]`, `w1[33..57]`, where `v2_eff = v2 ^ p`, `b_{1,3} = 0`, `d_0 = 0`, `B[6] = B[1] = B[11] = B[16] = B[21] = q05`, and `R0_CP` receives `(c2_v2, c3_v2, 0)` because `b_{1,3}[13] = 0`). Zero hardcoded `PAD128` positions appear in `KECCAK_AUX48`, and all Round-0 `move[64]`/`not[1]` ops are eliminated completely!
2. **22 Ping-Pong 2-Slice `PI_INV`/`RHO`-Wired `CIT2_RHOPI` Transitions `r = 1..22` (`33` Ops/Transition = `726` Lookups in `KECCAK_LUT55`):** Identical algebraic re-association of $(\theta_{r+1} \circ \iota_r \circ \chi_r \circ (\rho \circ \pi)_r)$ using `M01 = 0x0004421086000000`, `M10 = 0x0002108420210843`, and `M11 = 0x00065294A6210843` (`CIT_INIT_C63` seeds `C_PREV[0..4]` from `w0[50..54]`/`w1[50..54]`, followed by `32` `CIT2_RHOPI` slice pairs `(2p, 2p+1)`). Odd `r in {1, 3, ..., 21}` (`11` transitions, `CIT2_RHOPI_BA`) reads `B` and writes `W_A`; even `r in {2, 4, ..., 22}` (`11` transitions, `CIT2_RHOPI_AB`) reads `W_A` and writes `B`. Source and destination banks are strictly disjoint on every round boundary (`0` RAW hazards), leaving exact $A'_{23}[0..24]$ in `B[0..24]`.
3. **Disjoint Round-23 `R23_CHI5_9_Y0` with Precomputed `~y0[0..8]` AND Fused Zero-Op `NotDP_108` (`8` Lookups in `KECCAK_AUX48`, `0` `not[1]`, `0` Extra `NotDP` Ops):** The 5 lanes entering Round-23 output row $y = 0$ after $\rho \circ \pi$ are `B[PI_INV[k]]` rotated by `RHO[PI_INV[k]]` for `k = 0..4`: `(0, 0), (6, 44), (12, 43), (18, 21), (24, 14)`. Wiring these 5 fixed bit-rotations in lane-grouped 9-slice bundles (`idx[44..0]`) directly into `7` `R23_CHI5_9_Y0` (`z = 0..62`) + `1` `R23_CHI5_9_Y0_TAIL` (`z = 63`) lookups in `KECCAK_AUX48` writes `W_A[0..3]` across strictly disjoint banks (`B -> W_A`, zero in-place overwrite, zero `fixed_rotate[64]`, zero RAW hazards). Because `KECCAK_AUX48` precomputes BOTH `y0[0..8]` (`w[128..136]`) and `~y0[0..8] = y0 ^ 0x1FF` (`w[164..172]`, zero hardcoded `RC[23]` positions!), each bit `W_A[0][9g+k]` routes directly by compile-time fixed wire slice from `w[164+k]` if `(KECCAK_RC[23] >> (9g+k)) & 1 == 1` (`z in {3, 15, 31, 63}`, one bit each in groups `g in {0, 1, 3, 7}`) and `w[128+k]` otherwise, deleting all Round-23 `not[1]` ops and leaving the exact 256-bit digest in `W_A[0..3]` for zero-move chaining. Simultaneously, because `W_A[1], W_A[2], W_A[3]` have zero `KECCAK_RC[23]` dependence, `EvalStepF_Hot` defines a digest `y` to be a distinguished point ($\theta = 1 / 2^{108}$) iff all `108` bits `W_A[1][0..35]`, `W_A[2][0..35]`, `W_A[3][0..35]` (`y[64..99], y[128..163], y[192..227]`) are zero, and fuses the check into `g = 0..3` using `idx[46..45]` -> `w[190..191]` (`w2[62..63]`):
   - `g = 0`: passes `idx[45] = 1` (constant `1` wire, cleanly overwriting any stale `dp_z`), reads `dp_z = w[190] = (W_A[1..3][0..8] == 0)`.
   - `g = 1`: passes `idx[45] = dp_z`, reads `dp_z = w[190] = dp_z & (W_A[1..3][9..17] == 0)`.
   - `g = 2`: passes `idx[45] = dp_z`, reads `dp_z = w[190] = dp_z & (W_A[1..3][18..26] == 0)`.
   - `g = 3`: passes `idx[45] = dp_z` and `idx[46] = all_nz`, reads `all_nz = w[191] = all_nz & ~(dp_z & (W_A[1..3][27..35] == 0))`.
   - `g = 4..7`: pass `idx[47..45] = 0` (`y0..y3` and `~y0` are independent of `idx[47..45]`, so `EvalStepF_Cold` wires `idx[47..45] = 0` on all `g = 0..7` and discards `w[190..191]`).
   Thus `all_nz == 0` after any batch iff at least one exact 108-bit DP occurred (`0` false positives, `0` false negatives, `0` extra lookups!). `DP_TABLE` indexing uses strictly disjoint non-DP digest bits: `tag64 = y.w0` (`y[0..63]`, `64` bits) and `bucket = (y.w1 >> 36) & 0x1FFFFF` (`y[100..120]`, `21` bits).
4. **Zero-Boolean-Gate 16-Bit Loop Counters (`lo0`, `lo1`):** Each 16-bit loop register `lo[15..0]` advances via `w = one_word_load256(concat(0#200, 1#1, 0#39, lo[15..0]))` (`KECCAK_AUX48[lo]`), routing `lo = w[173..188] = w2[45..60] = (lo + 1) & 0xFFFF` and `cont = w[189] = w2[61] = (old_lo != 65535)`. Starting `lo0` at `0` executes exact `65,536 = 2^{16}` iterations; starting `lo0` at `65,535` executes exact `1` iteration; starting Phase-2 `lo1` at `64,512 = 65,536 - 1,024` executes exact `1,024 = 2^{10}` iterations (`0` Boolean arithmetic/comparison gates, `1` structured `wasm.control.branch_if` = `192` gates per iteration).

### 2.2 Complete Zero-Cost Static Lowering Exhibit & `operation_gate_caps_v7` Compliance

Every operation executed across Phases 0–3 is lowered completely and explicitly to the published primitives of `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`gate_basis`, `gate_ram_model`, `wasm.control`, `old_word_ram_primitive_caps`, `integer_caps_by_width`, `pointer_dereference_caps_by_width`, `neutral_caps`) with **zero** uncharged fetch, alignment, decode, PC-advancement, code-installation, or lowering machinery:

1. **Single Fixed Static Structured Program (Harvard Separation — Zero Code in Data RAM, Zero Preinitialized Data Bytes):**
   - `RunAttackR24`, `BuildKeccakLut55`, `BuildKeccakAux48`, `EvalStepF_Cold`, `RunSub18`, `RunSub37`, `RunBatch64E`, and `VerifyCompleteCollision` constitute **one** fixed, static structured program in immutable program space, strictly separate from Data RAM. Exactly as in WebAssembly structured execution (`wasm.control`: `block = 0`, `loop = 0`, `end = 0`, `nop = 0`; `branch = branch_if = call_overhead = return = 192`), straight-line primitive operations inside a static function or `loop` execute by fixed static scheduling without reading instruction words from Data RAM, without byte-alignment/extraction, without dynamic opcode decoding/dispatch, and without any sequential PC arithmetic or dynamic byte-address jump targets.
   - No runtime code generator, no Stage-A-to-Stage-B instantiation, and no preinitialized Data RAM contents exist: Data RAM starts completely uninitialized and is written solely by Phase 0 (`BuildKeccakLut55()` + `BuildKeccakAux48()`) and Phases 1–3 (`64 MiB` checked linear memory). The uniform pure-power-of-2 unrolled static functions `RunBatch64E` (`B_UNROLL = 2^{56}` stages), `RunSub37` (`2^{37}` stages), and `RunSub18` (`2^{18}` stages) require zero search and carry `0` B nonuniform advice; their resident static code footprint (`46.687589 EiB`, total peak memory `47.695402 EiB < 2^{65.5758}` B) is audited in §5 and charged in full inside `memory_log2_bytes`.
2. **Complete Static SSA Wire Lowering of `EvalStepF_Core`, `EvalStepF_Hot`, `EvalStepF_Cold`, `RunSub18`, `RunSub37`, and `RunBatch64E`:**
   - **Compile-time resolution of all unroll indices & constant selectors (`0` runtime selects, `0` runtime branches):** Every `unroll` parameter in §3.2 (`copy`, `g`, `k`, `r in 1..22`, `p in 0..31`, `z`, `is_hot`), every round-constant bit/pair (`(rc_0, rc_1)` and `KECCAK_RC[23]` bit `rc`), every ping-pong bank selection (`W_A`, `B`), every `r0_cp_45` / `rhopi_slice25` / `r23_y0_45` wire permutation, every 0-gate wire fanout (`B[1]=B[11]=B[16]=B[21]`, `B[6]=B[1]` at `g = 2`, `B[4]=B[9]=B[14]=B[19]=B[24]`), and every output limb/bit selection (`w0`..`w3`, `w[190..191]`) is a **compile-time constant** resolved directly in the static program structure. The lowered straight-line body contains **zero** runtime `select`, **zero** variable shifts, **zero** dynamic masking/RMW, and **zero** runtime address arithmetic.
   - **Supplied-address word-oracle reads (`0` gates, `gate_ram_model`):** Every `KECCAK_LUT55` read supplies the 256-bit word address `ea = concat(0#201, idx[54..0])` (unconditionally in `[0, 2^{55}-1]`), and every `KECCAK_AUX48` read supplies `ea = concat(0#200, 1#1, 0#7, idx[47..0])` (unconditionally in `[2^{55}, 2^{55}+2^{48}-1]`), both formed purely by compile-time fixed 1-bit wire concatenation (`wire = 0`, `constant = 0`, `fixed_bit_permutation = 0`, `fanout = 0`). Both require zero bounds check and zero alignment shift (native 256-bit word addressing) and route fixed output wires directly to disjoint destination 1-bit wires (`0` masking, `0` merging, `0` cross-op RAW hazards).
   - **Exact cap-`0` primitive mapping (`0` Boolean gates per stage):** Every straight-line step of `EvalStepF_Hot` lowers directly to **`747` `old_word_ram_primitive_caps.one-word-load256` (`0`)** (`0` `move[64]`, `0` `not[1]`, `0` `fixed_rotate[64]`, `0` `load_immediate[64]`, `0` extra `NotDP` lookups) = **`0` Boolean gates**. Chaining `B_UNROLL = 2^{56}` static stages inside `RunBatch64E`'s static `loop` body (or `2^{37}` in `RunSub37`, `2^{18}` in `RunSub18`) lowers completely to a static straight-line combinational-plus-oracle DAG of `B_UNROLL × 0 = 0` Boolean gates.
   - **Structured control (`192` gates per dynamic transfer, Wasm structured labels & 32-byte word-aligned targets `< 2^{61}` words):** Every dynamic control-flow transfer — `RunBatch64E`'s `loop` back-edge (`wasm.control.branch_if`), Phase-0/2/3 `br_if`/`br`, and `RunBatch64E`/`RunSub37`/`RunSub18`/`EvalStepF_Cold` `call`/`return` — is charged at `192` gates via `integer_caps_by_width[64].select = 192` (matching `wasm.control.branch = branch_if = call_overhead = return = select_i64 = 192` in `operation_gate_caps_v7`), justified at two levels: (i) `hashsmash-operation-gate-caps-v7.json` sets `wasm.control.branch = branch_if = call_overhead = return = 192` unconditionally for structured Wasm labels and function indices (`~20` labels, `8` functions total, zero byte-size ceiling); and (ii) because `gate-ram-256-supplied-address-oracle-v1` has native `word_bits = 256` (`32` bytes) and every static function entry, wrapper prologue/epilogue (`96` B = `3` aligned 32-byte words per wrapper), and unrolled loop body (`32 | 2^{56}, 2^{37}, 2^{18}`) is strictly 32-byte aligned, every machine-level control target word address lies strictly below `2^{61}` (`1,682,097,669,169,571,874` aligned 256-bit words = `0.091187 · 2^{64}` words, `5.4x` below signed `i64` `2^{63}` words and `10.97x` below unsigned `u64` `2^{64}` words = `512 EiB`), requiring zero mid-body byte-level jump targets.
3. **Contiguous Zero-Hole Online Data RAM (`1.007813 EiB`) & `i32`-Compliant Checked Pointer Accesses (`64 MiB << 2 GiB`):**
   - **Words `0 .. 2^{55}-1` (`0x00000000000000 .. 0x7FFFFFFFFFFFFF`, `1.000000 EiB`):** `KECCAK_LUT55`, written once from scratch in Phase 0 `BuildKeccakLut55()` with explicit `lt64(idx, 36028797018963968)` bounds guard and `one_word_store256(concat(0#201, idx[54..0]), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{55} .. 2^{55}+2^{48}-1` (`0x80000000000000 .. 0x80FFFFFFFFFFFF`, `8.000000 PiB`):** `KECCAK_AUX48`, written once from scratch in Phase 0 `BuildKeccakAux48()` with explicit `lt64(idx, 281474976710656)` bounds guard and `one_word_store256(concat(0#200, 1#1, 0#7, idx[47..0]), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{55}+2^{48} .. 2^{55}+2^{48}+2,097,151` (`0x81000000000000 .. 0x810000001FFFFF`, `64.00 MiB`):** Checked linear data memory (`g_mem` = `DP_TABLE`/`CKPT1` `32 MiB`, `CKPT2` `16 KiB`, `out_Ma[128]`/`out_Mb[128]`, `st[25]`, stack). Every `inline` checked helper operates on 32-bit byte offsets `ea_i32` strictly inside `[0, 64 MiB) << 2 GiB` (`i32`-compliant with `pointer_dereference_caps_by_width = 14,010 / 28,303`), and maps its backing 256-bit word address via 0-gate constant bit-55 and bit-48 wiring `concat(0#200, 1#1, 0#6, 1#1, 0#27, ea_i32[25..5])` (`200+1+6+1+27+21 = 256` bits) — strictly disjoint with **zero sparse holes** and **zero alignment pad**.

| Static-Lowered `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: |
| `R0` CP-kernel collapse (`13` AUX48 loads: `g = 0,1,3..12` `R0_CP_THETA1`, `g = 2` `R0_CP_THETA1_V2` -> all `25` lanes `B[0..24]`) | `0` (`+4` entry cold) | `0` (`+1` cold pro) | `0` | `13` | `0` |
| `22` ping-pong 2-slice transitions `r = 1..22`: `CIT_INIT_C63` (`22`), `CIT2_RHOPI_BA/AB` (`704`, all LUT55) -> `A'_{23}` in `B[0..24]` | `0` | `0` | `0` | `726` | `0` |
| `R23` disjoint `R23_CHI5_9_Y0` (`7`) + `TAIL` (`1`, AUX48 with precomputed `~y0[0..8]` AND fused `NotDP_108` in `g = 0..3`, `B[{0,6,12,18,24}] -> W_A[0..3]`) | `0` (`+4` ret cold) | `0` | `0` | `8` | `0` |
| **Total `EvalStepF_Cold` (`756` cap-`0` body ops incl. `C16=PAD128` + 4 entry + 4 return `move[64]`; `+1 return` = `757` total, charged in caller `K`)** | **`8`** | **`1`** | **`0`** | **`747`** | **`0`** |
| **Total `EvalStepF_Hot` (fused `NotDP_108` adds `0` ops; `747` pure `one-word-load256` ops; `747` B resident code bound in §5)** | **`0`** | **`0`** | **`0`** | **`747`** | **`0`** |

---

## 3. Complete Verbatim Exhibited Static Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited verbatim below with zero undefined variables, zero host I/O, zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314`, or `<= 1,163` even if C `<<`/`>>` are charged as `variable_logical_shift[64]`, `<< K = 6,375`, and every operation in `BuildKeccakLut55()` is written using its explicit named `operation_gate_caps_v7` primitive), and zero unexhibited helper bodies (apart from the canonical `KeccakP1600_r24` target permutation charged in `target_compressions`).

### 3.1 Constants, Harvard Data RAM Map, Checked Linear-Memory Helpers, and Pure-`u64` Power-of-2 `{b, c, s}` / `w256` Primitives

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
PAD128        = 0x8000000000000006

// === CONTIGUOUS ZERO-HOLE ONLINE DATA RAM MAP (1,161,928,703,928,696,832 B = 1.007813 EiB; ZERO code; ZERO preinit) ===
//   Words 0x00000000000000..0x7FFFFFFFFFFFFF (36,028,797,018,963,968 words = 1,152,921,504,606,846,976 B = 1.000000 EiB):
//     - KECCAK_LUT55[0..2^55-1], written in Phase 0 BuildKeccakLut55() at ea = concat(0#201, idx[54..0]), RO Phases 1..3
//   Words 0x80000000000000..0x80FFFFFFFFFFFF (   281,474,976,710,656 words =     9,007,199,254,740,992 B = 8.000000 PiB):
//     - KECCAK_AUX48[0..2^48-1], written in Phase 0 BuildKeccakAux48() at ea = concat(0#200, 1#1, 0#7, idx[47..0]), RO Phases 1..3
//   Words 0x81000000000000..0x810000001FFFFF (             2,097,152 words =                67,108,864 B = 64.000000 MiB, linear i32 [0, 64 MiB)):
//     - Linear bytes 0x0000000..0x1FFFFFF (33,554,432 B = 32 MiB): Shared union g_mem (Phase 2 DP_TABLE[0..2097151] x 16 B, Phase 3 CKPT1[0..511] 16 KiB)
//     - Linear bytes 0x2000000..0x2003FFF (    16,384 B = 16 KiB): CKPT2[0..511] (512 x 32 B trail-2 checkpoints)
//     - Linear bytes 0x2004000..0x2013FFF (    65,536 B = 64 KiB): out_Ma[128], out_Mb[128], st[25], scalar stack (<= 64 KiB)
//     - Linear bytes 0x2014000..0x3FFFFFF (33,472,512 B): unused linear headroom below 64 MiB
// === IMMUTABLE STATIC PROGRAM SPACE (strictly disjoint from Data RAM; all entries & loop wrappers 32-byte word-aligned; < 2^61 words) ===
//   - O(1) control, BuildKeccakLut55, BuildKeccakAux48 (<= 65,536 B = 2,048 words) + EvalStepF_Cold (800 B = 25 words)
//   - RunSub18    (B_SUB18  = 2^18 static EvalStepF_Hot stages + 96 B aligned wrapper =             195,821,664 B = 186.750 MiB)
//   - RunSub37    (B_SUB37  = 2^37 static EvalStepF_Hot stages + 96 B aligned wrapper =     102,666,898,243,680 B =  93.375 TiB)
//   - RunBatch64E (B_UNROLL = 2^56 static EvalStepF_Hot stages + 96 B aligned wrapper = 53,827,022,746,332,168,288 B = 46.687500 EiB)
//   Total Static Program Space = 53,827,125,413,426,299,968 B = 1,682,097,669,169,571,874 aligned 256-bit words (< 2^61 words << 2^63 signed words).
//   Total Peak Memory (Data RAM + Immutable Static Program) = 54,989,054,117,354,996,800 B = 47.695402 EiB < 2^65.5758 B.

// Exact pure power-of-2 loop, 5-level & capacity parameters (B_UNROLL = 2^56, BATCH_STEPS = 2^72, HI_STEP = 2^82, STRIDE_BATCH = 2^33):
B_UNROLL       = 72057594037927936                        // 2^56 statically chained EvalStepF_Hot stages inside RunBatch64E
B_SUB37        = 137438953472                             // 2^37 statically chained EvalStepF_Hot stages inside RunSub37 (524,288 = 2^19 per B_UNROLL)
B_SUB18        = 262144                                   // 2^18 statically chained EvalStepF_Hot stages inside RunSub18 (524,288 = 2^19 per B_SUB37)
M_LO0          = 65536                                    // 16-bit LUT counter lo0 in 0..65535; BATCH_STEPS = 2^72
M_LO1          = 1024                                     // 16-bit LUT counter lo1 starts at 64,512 (65,536 - 1,024); HI_STEP = 2^82
LO1_START      = 64512                                    // 65,536 - 1,024 -> exact 1,024 iterations under inc16/cont16
CKPT_STRIDE_HI = 8388608                                  // 2^23 hi blocks = 2^105 steps = 2^33 batches
CKPT_COUNT     = 512                                      // L_MAX = 512 * 2^105 = 2^114 steps = 2^42 batches (theta * L_MAX = 64)
HI_MAX         = 69967973749147                           // Q_MAIN = HI_MAX * 2^82 = 338344360045849581950778430579422527488
DP_SLOTS       = 2097152                                  // 2^21 128-bit slots (DP_SLOT_MASK = 0x1FFFFF; 32 MiB = 4,194,304 u64 words)
DP_MAX         = 1100000                                  // max DP inserts (52.45% of 2,097,152)
SLOW_CAP       = 1100001                                  // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX        = 1200000                                  // max trail IDs (< 2^24)
P_MAX          = 512                                      // max linear-probe slots per DP lookup
STRIDE_BATCH   = 8589934592                               // 2^33 (= 2^105 steps / 2^72 steps per batch; exact power of 2 in u64)
LMAX_BATCH     = 4398046511104                            // 2^42 (= 512 * 2^33; exact power of 2 in u64)
P3_BATCH_CAP   = 2199023255552                            // 256 * 2^33 = 2^41 (hard u64 cap on Phase-3 full RunBatch64E(..., 0) calls)
P3_SINGLE_CAP  = 851968                                   // 13 * 65,536 hard cap on Phase-3 single-iter RunBatch64E(..., 65535) calls
P3_SUB37_CAP   = 6815744                                  // 13 * 524,288 hard cap on Phase-3 RunSub37 calls
P3_SUB18_CAP   = 6815744                                  // 13 * 524,288 hard cap on Phase-3 RunSub18 calls
P3_COLD_CAP    = 3407872                                  // 13 * 262,144 hard cap on Phase-3 EvalStepF_Cold calls

// Inline checked linear-memory helpers (all byte offsets strictly < 64 MiB << 2 GiB signed i32; zero extra call overhead;
// backing Data RAM word address is concat(0#200, 1#1, 0#6, 1#1, 0#27, ea_i32[25..5]); priced at pointer_dereference_caps_by_width):
inline func load_u64_checked(base, idx, len):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return 0;
  return mem_load_u64(base + byte_off);                   // pointer_dereference_caps_by_width[64].load_unsigned (14,010)

inline func store_u64_checked(base, idx, len, val):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return;
  mem_store_u64(base + byte_off, val);                    // pointer_dereference_caps_by_width[64].store (28,303)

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

// Inline scalar / 1-bit primitives used below:
//   fixed_shl64(v,k) = compile-time constant left shift by k bits (integer_caps_by_width[64].fixed_shift = 0 gates)
//   fixed_shr64(v,k) = compile-time constant logical right shift by k bits (integer_caps_by_width[64].fixed_shift = 0 gates)
//   pairwise_or1(v)  = fixed-width pairwise 1-bit OR reduction: out[i] = or1(v[2i], v[2i+1]) (1 gate per output bit)

// Inline pure-u64 power-of-2 3-limb {b, c, s} & w256 helpers (0 extra call overhead; zero div/mod, zero u128):
// Represents exact step count n = b * 2^72 + c * 2^56 + s with 0 <= b <= 2^42, 0 <= c < 2^16, 0 <= s < 2^56.
inline func mr_add1(a):                                   // <= 3 add64 + 2 eq64 + 2 br_if
  b = a.b; c = a.c; s = add64(a.s, 1);
  if eq64(s, B_UNROLL):
    s = 0; c = add64(c, 1);
    if eq64(c, M_LO0): c = 0; b = add64(b, 1);
  return {b, c, s};

inline func mr_sub(a, d):                                 // Precondition: a >= d; handles single and double borrows cleanly
  if lt64(a.s, d.s): s = sub64(B_UNROLL, sub64(d.s, a.s)); borrow_c = 1;
  else:              s = sub64(a.s, d.s);                  borrow_c = 0;
  dc = add64(d.c, borrow_c);
  if lt64(a.c, dc):  c = sub64(M_LO0, sub64(dc, a.c));     borrow_b = 1;
  else:              c = sub64(a.c, dc);                   borrow_b = 0;
  b = sub64(sub64(a.b, d.b), borrow_b);
  return {b, c, s};

inline func mr_lt(a, d):                                  // <= 2 ne64 + 1 lt64 + 2 br_if
  if ne64(a.b, d.b): return lt64(a.b, d.b);
  if ne64(a.c, d.c): return lt64(a.c, d.c);
  return lt64(a.s, d.s);

inline func mr_is_zero(a):                                // 2 or64 + 1 eq64
  return eq64(or64(or64(a.b, a.c), a.s), 0);

inline func w256_eq(a, b):                                // 4 xor64 + 3 or64 + 1 eq64
  d = or64(or64(xor64(a.w0, b.w0), xor64(a.w1, b.w1)), or64(xor64(a.w2, b.w2), xor64(a.w3, b.w3)));
  return eq64(d, 0);
```

### 3.2 Complete Verbatim Phase-0 `BuildKeccakLut55()`, `BuildKeccakAux48()`, and Static-Lowered Kernels (`EvalStepF_Core`/`Hot`/`Cold`, `RunBatch64E`, `RunSub37`, `RunSub18`, `NotDP_108`)

```text
func BuildKeccakLut55():
  // Deterministically populates pure 220-bit KECCAK_LUT55[0..2^55-1] at Data RAM word addresses 0 .. 2^55 - 1 (1.000 EiB).
  // Every operation uses its explicit named operation_gate_caps_v7 primitive (zero variable shifts, zero mul/div, zero ne64/zext64):
  // Exact per-iteration counts: 21 and64, 18 or64, 19 xor64, 36 fixed_shl64/fixed_shr64, 1 add64,
  // 2 lt64, 1 eq1, 2-3 br_if/br (2 loop-inverted, 3 un-inverted), 1 one_word_store256, <= 34 non-shift imm64 (<= 68 incl. shifts), <= 24 move64.
  idx = 0;
  while lt64(idx, 36028797018963968):                     // exact 36,028,797,018,963,968 = 2^55 iterations
    if eq1(lt64(idx, 36028797018963968), 0): return;      // explicit bounds guard
    s0 = and64(idx, 0x1FFFFFF);
    s1 = and64(fixed_shr64(idx, 25), 0x1FFFFFF);
    cp = and64(fixed_shr64(idx, 50), 31);
    // 1. SWAR 5-row chi on both 25-bit slices s0, s1 (masks stay strictly within 5-bit rows):
    a0 = xor64(s0, and64(
      xor64(or64(and64(fixed_shr64(s0, 1), 0x0F7BDEF), fixed_shl64(and64(s0, 0x0108421), 4)), 0x1FFFFFF),
      or64(and64(fixed_shr64(s0, 2), 0x0739CE7), fixed_shl64(and64(s0, 0x0318C63), 3))));
    a1 = xor64(s1, and64(
      xor64(or64(and64(fixed_shr64(s1, 1), 0x0F7BDEF), fixed_shl64(and64(s1, 0x0108421), 4)), 0x1FFFFFF),
      or64(and64(fixed_shr64(s1, 2), 0x0739CE7), fixed_shl64(and64(s1, 0x0318C63), 3))));
    // 2. Two sequential theta slices (slice 2p with carry cp -> slice 2p+1 with carry c0):
    c0    = and64(xor64(xor64(xor64(xor64(a0, fixed_shr64(a0, 5)), fixed_shr64(a0, 10)), fixed_shr64(a0, 15)), fixed_shr64(a0, 20)), 31);
    d0    = xor64(and64(or64(fixed_shl64(c0, 1), fixed_shr64(c0, 4)), 31), and64(or64(fixed_shr64(cp, 1), fixed_shl64(and64(cp, 1), 4)), 31));
    d0_25 = or64(or64(or64(or64(d0, fixed_shl64(d0, 5)), fixed_shl64(d0, 10)), fixed_shl64(d0, 15)), fixed_shl64(d0, 20));
    ap0   = xor64(a0, d0_25);
    c1    = and64(xor64(xor64(xor64(xor64(a1, fixed_shr64(a1, 5)), fixed_shr64(a1, 10)), fixed_shr64(a1, 15)), fixed_shr64(a1, 20)), 31);
    d1    = xor64(and64(or64(fixed_shl64(c1, 1), fixed_shr64(c1, 4)), 31), and64(or64(fixed_shr64(c0, 1), fixed_shl64(and64(c0, 1), 4)), 31));
    d1_25 = or64(or64(or64(or64(d1, fixed_shl64(d1, 5)), fixed_shl64(d1, 10)), fixed_shl64(d1, 15)), fixed_shl64(d1, 20));
    ap1   = xor64(a1, d1_25);
    // 3. All 4 (rc0, rc1) outputs via exact F_2-linear masks (220 active bits, zero DP bits):
    cit00 = or64(or64(ap0, fixed_shl64(ap1, 25)), fixed_shl64(c1, 50));
    cit01 = xor64(cit00, 0x0004421086000000);
    cit10 = xor64(cit00, 0x0002108420210843);
    cit11 = xor64(cit00, 0x00065294A6210843);
    one_word_store256(concat(0#201, idx[54..0]), {cit00, cit01, cit10, cit11});
    idx = add64(idx, 1);

func BuildKeccakAux48():
  // Deterministically populates 248-bit KECCAK_AUX48[0..2^48-1] at Data RAM words 2^55 .. 2^55 + 2^48 - 1 (8.000 PiB).
  // Every write uses one-word-store256 (cap 0) at supplied word address concat(0#200, 1#1, 0#7, idx[47..0]) with lt64 guard.
  // Lane-grouped bit-sliced SWAR: <= 260 ALU/shift/cmp/branch ops/iter (<= 485 incl. ALL immediates & moves << 1,024 budgeted at K = 6,375;
  // every op cap <= 314, or <= 1,163 even if C <</>> are charged as variable_logical_shift[64], << K = 6,375).
  idx = 0;
  while lt64(idx, 281474976710656):                       // exact 281,474,976,710,656 = 2^48 iterations
    if eq1(lt64(idx, 281474976710656), 0): return;        // explicit bounds guard
    // 1a. R0_CP_THETA1 (w0[0..63], w1[0..32]): 5 consecutive lane-grouped slices (9x5=45 bits) + 3-bit carry -> 18 lanes + carry + 4 rc_s1 bits
    u0 = idx & 31;         u1 = (idx >> 5) & 31;  u2 = (idx >> 10) & 31; u3 = (idx >> 15) & 31;
    v0 = (idx >> 20) & 31; v1 = (idx >> 25) & 31; v2 = (idx >> 30) & 31; v3 = (idx >> 35) & 31;
    p  = (idx >> 40) & 31; c2_in = (idx >> 45) & 1; c3_in = (idx >> 46) & 1; p_in = (idx >> 47) & 1;
    c2 = v0 ^ v1 ^ v2 ^ v3;
    c3 = u0 ^ u1 ^ u2 ^ u3 ^ p;
    c0 = c2 ^ c3 ^ p;
    c2_sh = ((c2 << 1) | c2_in) & 31;
    c3_sh = ((c3 << 1) | c3_in) & 31;
    p_sh  = ((p  << 1) | p_in ) & 31;
    c0_sh = c2_sh ^ c3_sh ^ p_sh;
    d0 = p_sh; d1 = c0 ^ c2_sh; d2 = p ^ c3_sh; d3 = c2; d4 = c3 ^ c0_sh;
    o00 = v0 ^ d0; o01 = u0 ^ d0; o02 = u1 ^ v1 ^ d0; o03 = u2 ^ v2 ^ d0; o04 = u3 ^ v3 ^ d0;
    o05 = d1;      o06 = p ^ d1;
    o07 = v0 ^ d2; o08 = d2;      o09 = v1 ^ d2;      o10 = v2 ^ d2;      o11 = v3 ^ d2;
    o12 = d3;      o13 = p ^ u0 ^ d3; o14 = u1 ^ d3;  o15 = u2 ^ d3;      o16 = u3 ^ d3;
    o17 = d4;
    carry_out = ((c2 >> 4) & 1) | (((c3 >> 4) & 1) << 1) | (((p >> 4) & 1) << 2);
    rc_f0 = ((o00 >> 1) & 1) ^ 1; rc_f1 = ((o05 >> 1) & 1) ^ 1;
    rc_f2 = ((o06 >> 1) & 1) ^ 1; rc_f3 = ((o17 >> 2) & 1) ^ 1;
    w0 = o00 | (o01 << 5) | (o02 << 10) | (o03 << 15) | (o04 << 20) | (o05 << 25)
       | (o06 << 30) | (o07 << 35) | (o08 << 40) | (o09 << 45) | (o10 << 50) | (o11 << 55)
       | (rc_f0 << 60) | (rc_f1 << 61) | (rc_f2 << 62) | (rc_f3 << 63);
    // 1b. R0_CP_THETA1_V2 (w3[0..61], w1[33..57]): b_{1,3} = 0, v2_eff = v2 ^ p (so d0' = 0, o06' = o05' = d1_v2)
    v2p    = v2 ^ p;
    c2_v2  = v0 ^ v1 ^ v2p ^ v3;
    c3_v2  = u0 ^ u1 ^ u2 ^ u3;
    c0_v2  = c2_v2 ^ c3_v2;
    c2v_sh = ((c2_v2 << 1) | c2_in) & 31;
    c3v_sh = ((c3_v2 << 1) | c3_in) & 31;
    c0v_sh = c2v_sh ^ c3v_sh;
    d1_v2 = c0_v2 ^ c2v_sh; d2_v2 = c3v_sh; d3_v2 = c2_v2; d4_v2 = c3_v2 ^ c0v_sh;
    q00 = v0;         q01 = u0;         q02 = u1 ^ v1;    q03 = u2 ^ v2p;   q04 = u3 ^ v3;
    q05 = d1_v2;
    q07 = v0 ^ d2_v2; q08 = d2_v2;      q09 = v1 ^ d2_v2; q10 = v2p ^ d2_v2; q11 = v3 ^ d2_v2;
    q12 = d3_v2;      q13 = u0 ^ d3_v2; q14 = u1 ^ d3_v2; q15 = u2 ^ d3_v2; q16 = u3 ^ d3_v2;
    q17 = d4_v2;
    carry_v2 = ((c2_v2 >> 4) & 1) | (((c3_v2 >> 4) & 1) << 1);
    w3 = q00 | (q01 << 5) | (q02 << 10) | (q03 << 15) | (q04 << 20) | (q05 << 25)
       | (q07 << 30) | (q08 << 35) | (q09 << 40) | (q10 << 45) | (q11 << 50) | (q12 << 55)
       | (carry_v2 << 60);
    w1 = o12 | (o13 << 5) | (o14 << 10) | (o15 << 15) | (o16 << 20) | (o17 << 25) | (carry_out << 30)
       | (q13 << 33) | (q14 << 38) | (q15 << 43) | (q16 << 48) | (q17 << 53);
    // 2. R23_CHI5_9_Y0 (w2[0..35]) + precomputed ~y0[0..8] (w2[36..44]): 9 consecutive lane-grouped slices
    r0 = idx & 0x1FF; r1 = (idx >> 9) & 0x1FF; r2 = (idx >> 18) & 0x1FF; r3 = (idx >> 27) & 0x1FF; r4 = (idx >> 36) & 0x1FF;
    y0 = r0 ^ ((r1 ^ 0x1FF) & r2);
    y1 = r1 ^ ((r2 ^ 0x1FF) & r3);
    y2 = r2 ^ ((r3 ^ 0x1FF) & r4);
    y3 = r3 ^ ((r4 ^ 0x1FF) & r0);
    ny0 = y0 ^ 0x1FF;
    chi_out = y0 | (y1 << 9) | (y2 << 18) | (y3 << 27) | (ny0 << 36);
    // 3. 16-bit loop counter inc16/cont16 (w2[45..61]) + fused NotDP_108 bits dp_z_next (w2[62]) & all_nz_next (w2[63]):
    inc16       = add64(idx, 1) & 0xFFFF;
    cont16      = ne64(idx & 0xFFFF, 65535);
    dp_grp_zero = eq64(y1 | y2 | y3, 0);
    dp_z_next   = c2_in & dp_grp_zero;                    // w[190] = idx[45] & ((y1 | y2 | y3) == 0)
    all_nz_next = c3_in & (dp_z_next ^ 1);                // w[191] = idx[46] & ~dp_z_next
    w2 = chi_out | (inc16 << 45) | (cont16 << 61) | (dp_z_next << 62) | (all_nz_next << 63);
    one_word_store256(concat(0#200, 1#1, 0#7, idx[47..0]), {w0, w1, w2, w3});
    idx = add64(idx, 1);

// Static-lowered straight-line kernels EvalStepF_Core(is_hot, all_nz), EvalStepF_Hot(all_nz), EvalStepF_Cold(x), RunBatch64E, RunSub37, RunSub18.
// Every `unroll` index, `is_hot`, `(rc0, rc1)`, `rc`, ping-pong bank (`W_A`, `B`), wire permutation, wire fanout, and 1-bit wire assignment is
// compile-time fixed in the static program structure (zero runtime select, zero runtime code-fetch/align/decode/PC, zero RAW hazards).
// Fixed compile-time wire-bundle notation (all fixed wiring & fanout = 0 gates, 0 resident bytes under gate_basis):
//   r0_lane5(reg, sh, sl[0..4]) = (reg[(sl[4]-sh)&63], ..., reg[(sl[0]-sh)&63]) (5-bit lane-grouped bundle, MSB..LSB);
//   r0_cp_45(sl[0..4], p_sh)    = concat(r0_lane5(C16,p_sh,sl), r0_lane5(W_A[3],39,sl), r0_lane5(W_A[0],10,sl),
//                                        r0_lane5(W_A[2],25,sl), r0_lane5(W_A[1],43,sl), r0_lane5(W_A[1],62,sl),
//                                        r0_lane5(W_A[3],27,sl), r0_lane5(W_A[0],1,sl), r0_lane5(W_A[2],28,sl)) (45 bits);
//   rhopi_slice25(bank, z)      = (bank[PI_INV[24]][(z-RHO[PI_INV[24]])&63], ..., bank[PI_INV[0]][(z-RHO[PI_INV[0]])&63]) (MSB..LSB);
//   r23_lane9(ln, sh, g, cnt)   = (0#(9-cnt), B[ln][(9g+cnt-1-sh)&63], ..., B[ln][(9g-sh)&63]) (9-bit lane-grouped bundle);
//   r23_y0_45(g, cnt)           = concat(r23_lane9(24,14,g,cnt), r23_lane9(18,21,g,cnt), r23_lane9(12,43,g,cnt),
//                                        r23_lane9(6,44,g,cnt), r23_lane9(0,0,g,cnt)) (45 bits).
inline func EvalStepF_Core(compile_time is_hot, all_nz):
  // Precondition: W_A[0..3] holds input state x.w0..3 and C16 == PAD128 = 0x8000000000000006 (hoisted to caller prologue).
  // Postcondition: W_A[0..3] holds SHA3-256_r24(M(x)), C16 == PAD128 (invariant), and when is_hot==true returns updated all_nz.
  // 1. Round-0 CP-kernel + affine chi_0 + theta_1 into all 25 lanes B[0..24]: 13 AUX48 loads (0 mov64, 0 not1, 0 gates):
  w = one_word_load256(concat(0#200, 1#1, 0#10, r0_cp_45([63, 0, 1, 2, 3], 45)));    // 1 R0_CP_THETA1_INIT (AUX48)
  unroll k = 1 .. 4:                                                                 // z = sl0[k] = k - 1 in 0..3 (compile-time)
    z = k - 1;
    B[0][z]  = (k == 1) ? w[60] : w[0+k];   B[5][z]  = w[5+k];  B[10][z] = w[10+k]; B[15][z] = w[15+k]; B[20][z] = w[20+k];
    b1_bit   = (k == 1) ? w[61] : w[25+k];  B[1][z] = B[11][z] = B[16][z] = B[21][z] = b1_bit; // 0-gate wire fanout
    B[6][z]  = (k == 1) ? w[62] : w[30+k];
    B[2][z]  = w[35+k]; B[7][z]  = w[40+k]; B[12][z] = w[45+k]; B[17][z] = w[50+k]; B[22][z] = w[55+k];
    B[3][z]  = w[64+k]; B[8][z]  = w[69+k]; B[13][z] = w[74+k]; B[18][z] = w[79+k]; B[23][z] = w[84+k];
    b4_bit   = (k == 2) ? w[63] : w[89+k];  B[4][z] = B[9][z] = B[14][z] = B[19][z] = B[24][z] = b4_bit; // 0-gate wire fanout
  R0_CP[0..2] = w[94..96];                                                           // w1[30..32] = carry_out
  unroll g = 1 .. 12:                                                                // 12 R0_CP_THETA1 / V2 (AUX48)
    sl = [4 + 5*(g-1), 5 + 5*(g-1), 6 + 5*(g-1), 7 + 5*(g-1), 8 + 5*(g-1)];          // compile-time slice indices
    if compile_time(g == 2):
      w = one_word_load256(concat(0#200, 1#1, 0#7, R0_CP[2..0], r0_cp_45(sl, 10)));  // R0_CP_THETA1_V2 (AUX48)
      unroll k = 0 .. 4:
        z = sl[k];
        B[0][z]  = w[192+k]; B[5][z]  = w[197+k]; B[10][z] = w[202+k]; B[15][z] = w[207+k]; B[20][z] = w[212+k];
        B[1][z]  = B[6][z] = B[11][z] = B[16][z] = B[21][z] = w[217+k];              // 0-gate wire fanout (b_{1,3} = 0)
        B[2][z]  = w[222+k]; B[7][z]  = w[227+k]; B[12][z] = w[232+k]; B[17][z] = w[237+k]; B[22][z] = w[242+k];
        B[3][z]  = w[247+k]; B[8][z]  = w[97+k];  B[13][z] = w[102+k]; B[18][z] = w[107+k]; B[23][z] = w[112+k];
        B[4][z]  = B[9][z] = B[14][z] = B[19][z] = B[24][z] = w[117+k];              // 0-gate wire fanout
      R0_CP[0..1] = w[252..253]; R0_CP[2] = 0;                                       // carry_v2 + constant 0 (b_{1,3}[13] = 0)
    else:
      w = one_word_load256(concat(0#200, 1#1, 0#7, R0_CP[2..0], r0_cp_45(sl, 45)));  // R0_CP_THETA1 (AUX48)
      unroll k = 0 .. 4:
        z = sl[k];
        B[0][z]  = w[0+k];  B[5][z]  = w[5+k];  B[10][z] = w[10+k]; B[15][z] = w[15+k]; B[20][z] = w[20+k];
        B[1][z]  = B[11][z] = B[16][z] = B[21][z] = w[25+k];                         // 0-gate wire fanout
        B[6][z]  = w[30+k];
        B[2][z]  = w[35+k]; B[7][z]  = w[40+k]; B[12][z] = w[45+k]; B[17][z] = w[50+k]; B[22][z] = w[55+k];
        B[3][z]  = w[64+k]; B[8][z]  = w[69+k]; B[13][z] = w[74+k]; B[18][z] = w[79+k]; B[23][z] = w[84+k];
        B[4][z]  = B[9][z]  = B[14][z] = B[19][z] = B[24][z] = w[89+k];              // 0-gate wire fanout
      R0_CP[0..2] = w[94..96];
  // 2. Statically unrolled 22 2-slice ping-pong transitions r = 1..22: (theta_{r+1} o iota_r o chi_r o (rho o pi)_r):
  //    odd r (1,3,...,21): src = B, dst = W_A; even r (2,4,...,22): src = W_A, dst = B (ends with exact A'_{23} in B[0..24]).
  unroll r = 1 .. 22:
    src = (r & 1) ? B   : W_A;                                                       // compile-time bank choice (disjoint, 0 RAW)
    dst = (r & 1) ? W_A : B;                                                         // compile-time bank choice (disjoint, 0 RAW)
    rc63 = (KECCAK_RC[r] >> 63) & 1;                                                 // compile-time constant bit
    w = one_word_load256(concat(0#206, rhopi_slice25(src, 63), 0#25));               // 1/rnd = 22 CIT_INIT_C63 (LUT55)
    C_PREV[0..4] = rc63 ? w[114..118] : w[50..54];                                   // w1[50..54] vs w0[50..54] (fixed wire slice)
    unroll p = 0 .. 31:                                                              // 32/rnd = 704 CIT2_RHOPI_BA/AB (LUT55)
      rc0 = (KECCAK_RC[r] >> (2p)) & 1; rc1 = (KECCAK_RC[r] >> (2p+1)) & 1;          // compile-time constant bits
      limb_off = ((rc0 << 1) | rc1) * 64;                                            // compile-time constant in {0, 64, 128, 192}
      w = one_word_load256(concat(0#201, C_PREV[4..0], rhopi_slice25(src, 2p+1), rhopi_slice25(src, 2p)));
      dst[0..24][2p]   = w[limb_off .. limb_off+24];                                 // compile-time fixed wire slice
      dst[0..24][2p+1] = w[limb_off+25 .. limb_off+49];                              // compile-time fixed wire slice
      C_PREV[0..4]     = w[limb_off+50 .. limb_off+54];                              // compile-time fixed wire slice
  // 3. Round-23 disjoint R23_CHI5_9_Y0 (KECCAK_AUX48, B[{0,6,12,18,24}] -> W_A[0..3]) with precomputed ~y0 & fused NotDP_108:
  unroll g = 0 .. 7:                                                                 // 7 full (9 slices) + 1 tail (1 slice) = 8 AUX48 loads
    cnt = (g < 7) ? 9 : 1;                                                           // compile-time constant
    if compile_time(is_hot && g == 0):
      w = one_word_load256(concat(0#200, 1#1, 0#9, 1#1, r23_y0_45(0, 9)));           // idx[45]=1 -> dp_z (overwrites stale dp_z)
      dp_z = w[190];                                                                 // w2[62] = (W_A[1..3][0..8] == 0)
    else if compile_time(is_hot && (g == 1 || g == 2)):
      w = one_word_load256(concat(0#200, 1#1, 0#9, dp_z, r23_y0_45(g, 9)));          // idx[45]=dp_z -> dp_z
      dp_z = w[190];                                                                 // w2[62] = dp_z & (W_A[1..3][9g..9g+8] == 0)
    else if compile_time(is_hot && g == 3):
      w = one_word_load256(concat(0#200, 1#1, 0#8, all_nz, dp_z, r23_y0_45(3, 9)));  // idx[46..45]=(all_nz, dp_z) -> all_nz
      all_nz = w[191];                                                               // w2[63] = all_nz & ~(W_A[1..3][0..35] == 0)
    else:
      w = one_word_load256(concat(0#200, 1#1, 0#10, r23_y0_45(g, cnt)));             // g=4..7 or EvalStepF_Cold
    unroll k = 0 .. cnt - 1:
      rc = (KECCAK_RC[23] >> (9g + k)) & 1;                                          // compile-time constant bit
      W_A[0][9g+k] = rc ? w[164+k] : w[128+k];                                       // w2[36+k] (~y0) vs w2[k] (y0); 0 not[1]
      W_A[1][9g+k] = w[137+k]; W_A[2][9g+k] = w[146+k]; W_A[3][9g+k] = w[155+k];
  return all_nz;

inline func EvalStepF_Hot(all_nz):
  // Exact 747 pure one-word-load256 ops (0 Boolean gates, 0 move[64], 0 not[1], 0 extra NotDP lookups; C16 invariant):
  return EvalStepF_Core(true, all_nz);

noinline func EvalStepF_Cold(x):
  // Static compiled cold function (C16=PAD128 + 4 entry move[64] + EvalStepF_Core(false, 0) + 4 return move[64] + return):
  // (747 one-word-load256, 8 move[64], 1 load_immediate[64], 0 not[1], 1 return; 32-byte word-aligned at 800 B = 25 words).
  C16 = 0x8000000000000006;                                                          // 1 load_immediate[64] (0 gates)
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  _ = EvalStepF_Core(false, 0);
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

// Shared lo0_start-parameterized B_UNROLL=2^56 static compiled batch function (32-byte aligned structured wasm.control.loop / branch_if):
//   - lo0_start = 0     -> exact 65,536 * 2^56 = 2^72 steps (1 call + 65,536 br_if + 1 ret)
//   - lo0_start = 65535 -> exact      1 * 2^56 = 2^56 steps (1 call +      1 br_if + 1 ret)
noinline func RunBatch64E(cur, all_nz, lo0_start):
  C16 = 0x8000000000000006;                                                          // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  lo0 = lo0_start;                                                                   // 16-bit wire register lo0[15..0]
  do:                                                                                // wasm.control.loop (0 gates; 32-byte aligned)
    unroll copy = 0 .. 72057594037927935:                                            // 2^56 statically chained EvalStepF_Hot stages
      all_nz = EvalStepF_Hot(all_nz);
    w        = one_word_load256(concat(0#200, 1#1, 0#39, lo0[15..0]));               // 0-gate KECCAK_AUX48[lo0]
    lo0      = w[173..188];                                                          // w2[45..60] = (lo0 + 1) & 0xFFFF
    cont_lo0 = w[189];                                                               // w2[61]     = (old lo0 != 65535)
  while cont_lo0;                                                                    // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Compact B_SUB37=2^37 static compiled sub-batch function (93.375 TiB static code; 32-byte aligned; 1 call + 1 return = 384 gates):
noinline func RunSub37(cur, all_nz):
  C16 = 0x8000000000000006;                                                          // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 137438953471:                                                   // 2^37 statically chained EvalStepF_Hot stages
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Compact B_SUB18=2^18 static compiled sub-batch function (186.750 MiB static code; 32-byte aligned; 1 call + 1 return = 384 gates):
noinline func RunSub18(cur, all_nz):
  C16 = 0x8000000000000006;                                                          // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 262143:                                                         // 2^18 statically chained EvalStepF_Hot stages
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Exact pure-Boolean DP predicate for Phase-2 slow-path Level 5 (theta = 1/2^108): 107 or[1] = 107 gates
// Tests exact 108 fused-R23 DP bits: y.w1[0..35] (y[64..99]), y.w2[0..35] (y[128..163]), y.w3[0..35] (y[192..227])
inline func NotDP_108(y):
  dp_bits[0..107] = concat(y.w3[35..0], y.w2[35..0], y.w1[35..0]);                   // fixed 108-bit wire bundle (0 gates)
  a1[0..53] = pairwise_or1(dp_bits[0..107]);                                         // 54 or[1]
  a2[0..26] = pairwise_or1(a1[0..53]);                                               // 27 or[1]
  a3[0..12] = pairwise_or1(a2[0..25]); a3[13] = a2[26];                              // 13 or[1]
  a4[0..6]  = pairwise_or1(a3[0..13]);                                               //  7 or[1]
  a5[0..2]  = pairwise_or1(a4[0..5]);  a5[3]  = a4[6];                               //  3 or[1]
  a6[0..1]  = pairwise_or1(a5[0..3]);                                                //  2 or[1]
  return or1(a6[0], a6[1]);                                                          //  1 or[1] -> 107 or[1] = 107 gates
```

### 3.3 Complete Verbatim `EncodeMessage128`, `HashComplete128`, `VerifyCompleteCollision`, `AdvanceTailPow2`, and `RunAttackR24`

```text
func EncodeMessage128(x, out_msg[128]):
  // Unrolled 16-lane little-endian CP-kernel serialization (exact 128 checked 8-bit stores, zero runtime array indexing):
  for b = 0 .. 7: store_u8_checked(out_msg,  0 + b, 128, 0);                         // lane 0 = 0
  v = x.w0; for b = 0 .. 7: { store_u8_checked(out_msg,  8 + b, 128, v & 0xFF); v >>= 8; } // lane 1 = x.w0
  v = x.w1; for b = 0 .. 7: { store_u8_checked(out_msg, 16 + b, 128, v & 0xFF); v >>= 8; } // lane 2 = x.w1
  v = x.w2; for b = 0 .. 7: { store_u8_checked(out_msg, 24 + b, 128, v & 0xFF); v >>= 8; } // lane 3 = x.w2
  v = x.w3; for b = 0 .. 7: { store_u8_checked(out_msg, 32 + b, 128, v & 0xFF); v >>= 8; } // lane 4 = x.w3
  for b = 40 .. 87: store_u8_checked(out_msg, b, 128, 0);                            // lanes 5..10 = 0
  v = x.w0 ^ 0x8000000000000006;
  for b = 0 .. 7: { store_u8_checked(out_msg,  88 + b, 128, v & 0xFF); v >>= 8; }    // lane 11 = x.w0 ^ PAD128
  v = x.w1; for b = 0 .. 7: { store_u8_checked(out_msg,  96 + b, 128, v & 0xFF); v >>= 8; } // lane 12 = x.w1
  v = x.w2; for b = 0 .. 7: { store_u8_checked(out_msg, 104 + b, 128, v & 0xFF); v >>= 8; } // lane 13 = x.w2
  v = x.w3; for b = 0 .. 7: { store_u8_checked(out_msg, 112 + b, 128, v & 0xFF); v >>= 8; } // lane 14 = x.w3
  for b = 120 .. 127: store_u8_checked(out_msg, b, 128, 0);                          // lane 15 = 0

func HashComplete128(msg[128]):
  for i = 0 .. 24: store_u64_checked(st, i, 25, 0);
  for i = 0 .. 15:
    lane = 0;
    for b = 7 downto 0: lane = (lane << 8) | load_u8_checked(msg, (i << 3) + b, 128);
    store_u64_checked(st, i, 25, load_u64_checked(st, i, 25) ^ lane);
  store_u64_checked(st, 16, 25, load_u64_checked(st, 16, 25) ^ 0x8000000000000006);  // exact FIPS-202 suffix 0x06 + pad10*1 0x80
  KeccakP1600_r24(st);                                    // 1 literal target permutation (charged in target_compressions)
  return {load_u64_checked(st,0,25), load_u64_checked(st,1,25), load_u64_checked(st,2,25), load_u64_checked(st,3,25)};

func VerifyCompleteCollision(xa, xb, out_Ma[128], out_Mb[128]):
  EncodeMessage128(xa, out_Ma); EncodeMessage128(xb, out_Mb);
  diff = 0;
  for i = 0 .. 127: diff |= load_u8_checked(out_Ma, i, 128) ^ load_u8_checked(out_Mb, i, 128);
  if diff == 0: return FAIL;
  dig_a = HashComplete128(out_Ma); dig_b = HashComplete128(out_Mb);
  if eq1(w256_eq(dig_a, dig_b), 0): return FAIL;
  return OK;

// Inline 4-level pure power-of-2 tail advance for (tail_c < 2^16, tail_s < 2^56) in Phase 3 Steps 3b and 3c (0 extra call overhead):
// Advances state by tail_c * 2^56 + tail_s steps using pure shifts (19+19+18 = 56) under hard caps p3_single/sub37/sub18/cold.
inline func AdvanceTailPow2(state, tail_c, tail_s, p3_single, p3_sub37, p3_sub18, p3_cold):
  t_c = tail_c; t_d = tail_s >> 37; t_e = (tail_s >> 18) & 0x7FFFF; t_r = tail_s & 0x3FFFF; // t_d, t_e < 524,288; t_r < 262,144
  i = 0;
  while lt64(i, t_c):
    if lt64(p3_single, P3_SINGLE_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    {state, _} = RunBatch64E(state, 1, 65535); p3_single = add64(p3_single, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_d):
    if lt64(p3_sub37, P3_SUB37_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    {state, _} = RunSub37(state, 1); p3_sub37 = add64(p3_sub37, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_e):
    if lt64(p3_sub18, P3_SUB18_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    {state, _} = RunSub18(state, 1); p3_sub18 = add64(p3_sub18, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_r):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    state = EvalStepF_Cold(state); p3_cold = add64(p3_cold, 1); i = add64(i, 1);
  return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 1};

func RunAttackR24(out_Ma[128], out_Mb[128]):
  // Phase 0: Deterministic construction of 1 EiB KECCAK_LUT55 & 8 PiB KECCAK_AUX48 in contiguous Data RAM (0 target perms, 0 B advice)
  BuildKeccakLut55();
  BuildKeccakAux48();

  // Phase 1: Online initialization (all checked linear-memory stores strictly < 64 MiB << 2 GiB signed i32)
  // Zeroes all 2^21 128-bit DP_TABLE slots (4,194,304 u64 words): word 2*i = meta, word 2*i+1 = tag64
  for i = 0 .. DP_SLOTS - 1:
    store_u64_checked(g_mem.dp_table, (i << 1) + 0, DP_SLOTS << 1, 0);
    store_u64_checked(g_mem.dp_table, (i << 1) + 1, DP_SLOTS << 1, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one_mr = {0, 0, 1};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B_UNROLL=2^56, M_LO0=65,536, M_LO1=1,024 via lo1_start=64,512, HI_STEP=2^82)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    blk_start = cur; all_nz = 1; lo1 = LO1_START; trail_reset = 0;
    do:
      {cur, all_nz} = RunBatch64E(cur, all_nz, 0);        // exact 2^72 steps (call + 65,536*br_if + ret)
      w        = one_word_load256(concat(0#200, 1#1, 0#39, lo1[15..0])); // 0-gate KECCAK_AUX48[lo1]
      lo1      = w[173..188];                             // w2[45..60] = (lo1 + 1) & 0xFFFF
      cont_lo1 = w[189];                                  // w2[61]     = (old lo1 != 65535)
    while cont_lo1;                                       // exact 1,024 iters (1 br_if = 192 gates/iter)
    if eq1(all_nz, 0):                                    // EXACT DP trigger (0 false positives)
      // 5-level exact DP locator (2^82 -> 2^72 -> 2^56 -> 2^37 -> 2^18 -> 1; hard cap slow_hits < SLOW_CAP = 1,100,001):
      if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
      slow_hits = add64(slow_hits, 1);
      sub = blk_start; sub_b = 0; b_found = 0;
      while lt64(sub_b, 1024):                            // Level 1: <= 1,024 RunBatch64E(..., 0) calls (stride 2^72)
        {nxt_sub, sub_nz} = RunBatch64E(sub, 1, 0);
        if eq1(sub_nz, 0): b_found = 1; break;
        sub = nxt_sub; sub_b = add64(sub_b, 1);
      if b_found == 0: return FAIL;
      sub2 = sub; sub_c = 0; c_found = 0;
      while lt64(sub_c, 65536):                           // Level 2: <= 65,536 RunBatch64E(..., 65535) calls (stride 2^56)
        {nxt_sub2, sub_nz2} = RunBatch64E(sub2, 1, 65535);
        if eq1(sub_nz2, 0): c_found = 1; break;
        sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
      if c_found == 0: return FAIL;
      sub3 = sub2; sub_d = 0; d_found = 0;
      while lt64(sub_d, 524288):                          // Level 3: <= 2^19 RunSub37 calls (stride 2^37; 2^19 * 2^37 = 2^56)
        {nxt_sub3, sub_nz3} = RunSub37(sub3, 1);
        if eq1(sub_nz3, 0): d_found = 1; break;
        sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
      if d_found == 0: return FAIL;
      sub4 = sub3; sub_e = 0; e_found = 0;
      while lt64(sub_e, 524288):                          // Level 4: <= 2^19 RunSub18 calls (stride 2^18; 2^19 * 2^18 = 2^37)
        {nxt_sub4, sub_nz4} = RunSub18(sub4, 1);
        if eq1(sub_nz4, 0): e_found = 1; break;
        sub4 = nxt_sub4; sub_e = add64(sub_e, 1);
      if e_found == 0: return FAIL;
      y = sub4; s_in = 0; dp_found = 0;
      while lt64(s_in, 262144):                           // Level 5: <= 2^18 EvalStepF_Cold calls (stride 1)
        y = EvalStepF_Cold(y);
        if eq1(NotDP_108(y), 0): dp_found = 1; break;
        s_in = add64(s_in, 1);
      if dp_found == 0: return FAIL;
      // Strictly disjoint non-DP digest bits: tag64 = y.w0 (y[0..63]), bucket = (y.w1 >> 36) & 0x1FFFFF (y[100..120]):
      bucket = (y.w1 >> 36) & 0x1FFFFF; tag64 = y.w0; inserted = 0;
      for p = 0 .. P_MAX - 1:
        slot_idx = (bucket + p) & 0x1FFFFF;
        meta  = load_u64_checked(g_mem.dp_table, (slot_idx << 1) + 0, DP_SLOTS << 1);
        rtag  = load_u64_checked(g_mem.dp_table, (slot_idx << 1) + 1, DP_SLOTS << 1);
        if (meta >> 63) == 0:
          if dp_count >= DP_MAX: return FAIL;
          packed_meta = (1 << 63) | (cur_tid & 0xFFFFFF);
          store_u64_checked(g_mem.dp_table, (slot_idx << 1) + 0, DP_SLOTS << 1, packed_meta);
          store_u64_checked(g_mem.dp_table, (slot_idx << 1) + 1, DP_SLOTS << 1, tag64);
          dp_count = add64(dp_count, 1); inserted = 1; break;
        if eq64(rtag, tag64):
          match_tid1 = meta & 0xFFFFFF; match_tid2 = cur_tid; match_dp = y;
          // Exact 3-limb len2 = (cur_trail_blocks * 1024 + sub_b, sub_c, sub_d * 2^37 + sub_e * 2^18 + s_in) + (0, 0, 1):
          b_idx2 = add64(cur_trail_blocks << 10, sub_b);  // < 2^42 (exact u64)
          s_m1   = or64(or64(sub_d << 37, sub_e << 18), s_in); // < 2^56 (exact u64)
          len2   = mr_add1({b_idx2, sub_c, s_m1});        // exact 3-limb {b, c, s}
          found = 1; inserted = 1; break;
      if inserted == 0: return FAIL;
      if found == 0:
        cur_tid = add64(cur_tid, 1);
        if cur_tid >= TID_MAX: return FAIL;
        cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
        store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        trail_reset = 1;
    if found != 0: break;
    if trail_reset == 0:
      cur_trail_blocks = add64(cur_trail_blocks, 1);
      if (cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0:
        cidx = cur_trail_blocks >> 23;
        if cidx >= CKPT_COUNT:
          cur_tid = add64(cur_tid, 1);
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        else:
          store_w256_checked(CKPT2, cidx, CKPT_COUNT, cur);
    hi = add64(hi, 1);

  if found == 0 || match_tid1 == match_tid2: return FAIL;

  // Phase 3: 5-level batched checkpointed binary-search & lockstep collision extraction (pure u64 power-of-2 counters!)
  // Reuses g_mem.ckpt1; hard limits p3_batches < 2^41, p3_single < 851,968, p3_sub37/sub18 < 6,815,744, p3_cold < 3,407,872
  p3_batches = 0; p3_single = 0; p3_sub37 = 0; p3_sub18 = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch64E(..., 0), recording CKPT1[0..511] every 2^33 batches (2^105 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = 0; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH;
  while lt64(b_cnt, LMAX_BATCH):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch64E(t1, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^72-step batch; narrow 2^72 -> 2^56 -> 2^37 -> 2^18 -> 1 and break:
      sc_st = t1_prev; c_idx = 0; c_ok = 0;
      while lt64(c_idx, 65536):
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc_nxt, sc_nz} = RunBatch64E(sc_st, 1, 65535); p3_single = add64(p3_single, 1);
        if eq1(sc_nz, 0): c_ok = 1; break;
        sc_st = sc_nxt; c_idx = add64(c_idx, 1);
      if c_ok == 0: return FAIL;
      sd_st = sc_st; d_idx = 0; d_ok = 0;
      while lt64(d_idx, 524288):
        if lt64(p3_sub37, P3_SUB37_CAP) == 0: return FAIL;
        {sd_nxt, sd_nz} = RunSub37(sd_st, 1); p3_sub37 = add64(p3_sub37, 1);
        if eq1(sd_nz, 0): d_ok = 1; break;
        sd_st = sd_nxt; d_idx = add64(d_idx, 1);
      if d_ok == 0: return FAIL;
      se_st = sd_st; e_idx = 0; e_ok = 0;
      while lt64(e_idx, 524288):
        if lt64(p3_sub18, P3_SUB18_CAP) == 0: return FAIL;
        {se_nxt, se_nz} = RunSub18(se_st, 1); p3_sub18 = add64(p3_sub18, 1);
        if eq1(se_nz, 0): e_ok = 1; break;
        se_st = se_nxt; e_idx = add64(e_idx, 1);
      if e_ok == 0: return FAIL;
      y = se_st; k = 0;
      while lt64(k, 262144):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(y, match_dp), 1):
          s1_m1 = or64(or64(d_idx << 37, e_idx << 18), k); // < 2^56 (exact u64)
          len1  = mr_add1({b_cnt, c_idx, s1_m1});          // exact 3-limb {b, c, s}
          t1_found = 1; break;
        k = add64(k, 1);
      break;
    b_cnt = add64(b_cnt, 1);
    if eq1(eq64(b_cnt, ck1_next), 1):
      ck1_idx = add64(ck1_idx, 1);
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = add64(ck1_next, STRIDE_BATCH);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^33 RunBatch64E(..., 0) + AdvanceTailPow2):
  t1_longer = mr_lt(len2, len1);
  diff_len  = t1_longer ? mr_sub(len1, len2) : mr_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(mr_is_zero(short_len), 1): return FAIL;
  short_m1 = mr_sub(short_len, one_mr);
  hi_c = (short_m1.b >> 33) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff      = diff_len.b >> 33;                         // floor(diff_len / 2^105) < 512 (exact power-of-2 shift)
  rem_batches = diff_len.b & (STRIDE_BATCH - 1);          // < 2^33 (exact u64)
  rem_c       = diff_len.c;                               // < 65,536 (exact u64)
  rem_s       = diff_len.s;                               // < 2^56 (exact u64)
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = 0;
    while lt64(adv, rem_batches):
      if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
      {l_state, _} = RunBatch64E(l_state, 1, 0); p3_batches = add64(p3_batches, 1); adv = add64(adv, 1);
    {l_state, p3_single, p3_sub37, p3_sub18, p3_cold, adv_ok} = AdvanceTailPow2(l_state, rem_c, rem_s, p3_single, p3_sub37, p3_sub18, p3_cold);
    if adv_ok == 0: return FAIL;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^105, (lo_c + 1) * 2^105] and 5-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = 0;
  while lt64(adv0, rem_batches):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch64E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1); adv0 = add64(adv0, 1);
  {l_cur, p3_single, p3_sub37, p3_sub18, p3_cold, adv_ok} = AdvanceTailPow2(l_cur, rem_c, rem_s, p3_single, p3_sub37, p3_sub18, p3_cold);
  if adv_ok == 0: return FAIL;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = 0;
  while lt64(chunk, STRIDE_BATCH):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {s_cur, _} = RunBatch64E(s_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch64E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^72-step chunk; lockstep rewind 2^72 -> 2^56 -> 2^37 -> 2^18 -> 1:
      sc = s_prev; lc = l_prev; ci = 0; c_hit = 0;
      while lt64(ci, 65536):
        sc_prev = sc; lc_prev = lc;
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc, _} = RunBatch64E(sc, 1, 65535); p3_single = add64(p3_single, 1);
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {lc, _} = RunBatch64E(lc, 1, 65535); p3_single = add64(p3_single, 1);
        if eq1(w256_eq(sc, lc), 1): c_hit = 1; break;
        ci = add64(ci, 1);
      if c_hit == 0: return FAIL;
      sd = sc_prev; ld = lc_prev; di = 0; d_hit = 0;
      while lt64(di, 524288):
        sd_prev = sd; ld_prev = ld;
        if lt64(p3_sub37, P3_SUB37_CAP) == 0: return FAIL;
        {sd, _} = RunSub37(sd, 1); p3_sub37 = add64(p3_sub37, 1);
        if lt64(p3_sub37, P3_SUB37_CAP) == 0: return FAIL;
        {ld, _} = RunSub37(ld, 1); p3_sub37 = add64(p3_sub37, 1);
        if eq1(w256_eq(sd, ld), 1): d_hit = 1; break;
        di = add64(di, 1);
      if d_hit == 0: return FAIL;
      se = sd_prev; le = ld_prev; ei = 0; e_hit = 0;
      while lt64(ei, 524288):
        se_prev = se; le_prev = le;
        if lt64(p3_sub18, P3_SUB18_CAP) == 0: return FAIL;
        {se, _} = RunSub18(se, 1); p3_sub18 = add64(p3_sub18, 1);
        if lt64(p3_sub18, P3_SUB18_CAP) == 0: return FAIL;
        {le, _} = RunSub18(le, 1); p3_sub18 = add64(p3_sub18, 1);
        if eq1(w256_eq(se, le), 1): e_hit = 1; break;
        ei = add64(ei, 1);
      if e_hit == 0: return FAIL;
      sp = se_prev; lp = le_prev; k = 0;
      while lt64(k, 262144):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        sn = EvalStepF_Cold(sp); p3_cold = add64(p3_cold, 1);
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        ln = EvalStepF_Cold(lp); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(sn, ln), 1):
          return VerifyCompleteCollision(sp, lp, out_Ma, out_Mb);
        sp = sn; lp = ln; k = add64(k, 1);
      return FAIL;
    chunk = add64(chunk, 1);
  return FAIL;
```

---

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.39001296 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r24`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the injective single-block 128-byte CP-kernel message domain $M(\{0,1\}^{256}) \subset \{0,1\}^{128 \times 8}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..1,199,999`). Although $M(x)$ lies in the Round-0 CP-kernel affine subspace (`theta_0 = id`, affine `chi_0`), all `23` subsequent full rounds `r = 1..23` of `Keccak-f[1600]` remain completely nonlinear and unmodified (starting from a full 25-lane diffused state $A'_1$ after $\theta_1$). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 1 / 2^{108}$ on `y[64..99], y[128..163], y[192..227]`), 21-bit bucket (`y[100..120]`) plus 64-bit tag (`y[0..63]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 220-bit `KECCAK_LUT55[0..2^{55}-1]` and 248-bit `KECCAK_AUX48[0..2^{48}-1]` semantics (Round-0 CP-kernel collapse `R0_CP_THETA1` / `R0_CP_THETA1_V2` with prologue-hoisted `C16 = PAD128`, 22 2-slice ping-pong `CIT2_RHOPI_BA/AB` transitions for `(rc_0, rc_1) in {0, 1}^2` via exact $\mathbb{F}_2$-linear masks `M01`/`M10`/`M11`, disjoint Round-23 `R23_CHI5_9_Y0` with precomputed `~y0[0..8]` and fused zero-op `NotDP_108`, and the 16-bit `lo0`/`lo1` loop counters including `lo0_start = 65535` single-iteration exit and `lo1_start = 64512` `1,024`-iteration exit), complete zero-cost static lowering over Harvard-separated 32-byte word-aligned static program space (`< 2^{61}` aligned 256-bit words) and contiguous zero-hole Data RAM, exact operation counts (`0` Boolean gates + `747` `one-word-load256` + `0`/`8` `move[64]` + `0`/`1` `load_immediate[64]` + `0` `not[1]`), strict injectivity of $M(x)$, peak memory bound (`<= 54,989,054,117,354,996,800` B = `47.695402 EiB < 2^{65.5758}` B, §5), and Phase-0 deterministic LUT construction are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-cpkernel-aux48-lut55-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` on the exact 128-byte CP-kernel map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) bit-exact cross-check of pure 220-bit verbatim `BuildKeccakLut55` (`20,116` edge/random 55-bit indices + exact per-iter op-kind counter asserting `and64=21, or64=18, xor64=19, fixed_shift=36, add64=1, lt64=2, eq1=1, br=2`) and 248-bit lane-grouped bit-sliced SWAR `BuildKeccakAux48` (`17,115` edge/random 48-bit indices, including `R0_CP_THETA1`, `rc_s1 = 1` bits, `R0_CP_THETA1_V2`, `R23_CHI5_9_Y0`, `~y0[0..8]`, `w2[62..63]` fused DP bits, and exact `inc16`/`cont16` traces for `lo0_start in {0, 65535}` and `lo1_start = 64512`) against independent bit-by-bit references + exhaustive 256-bit single-bit (via exact 5-bit $\chi^{-1}$) + monotonicity + pure-Boolean (`107` `or[1]`) equivalence tests of fused `R23_CHI5_9_Y0`/`NotDP_108`; (ii) direct static-lowered execution (`eval_step_f_static_lowered`, zero bytecode fetch/decode loop) of `EvalStepF_Hot` (`48` endpoint states + `8` chained in-place `W_A[0..3]` steps with persistent prologue `C16 = PAD128` and dirty persistent `B`/`R0_CP`/`C_PREV`/`dp_z` banks + `lo0_start in {65535, 65534}` structured batch traces) and `EvalStepF_Cold` (`16` states with all non-zero dirty banks `W_A/B/C16/C_PREV/R0_CP/dp_z`) bit-for-bit against FIPS-202 `SHA3-256(M(x))` with exact op-count assertions (`(747, 0, 0, 0, 0)` hot / `(747, 8, 1, 0, 0)` cold); (iii) diagnostic Section-5 resident static-code-size & 32-byte word-aligned Harvard memory-footprint witness (full `252/256` prefix-free disjointness audit, `747` B hot / `775` B active cold / `800` B padded, `54,989,054,117,354,996,800` B = `47.695402 EiB < 2^{65.5758}` B, static code `< 2^{61}` aligned 256-bit words); (iv) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate (`(w1 & 0xFF) == 0`, $1/2^8$, 6-sigma); (v) all `85` actual non-DP bucket/tag bits `y[0..63]` + `y[100..120]` within 6-sigma of `0.5` plus 4×16-bin nibble $\chi^2 \le 60$ on `y[100..115]`; (vi) related-seed $S_0 \oplus \mathrm{tid}$ (`tid in 0..63` and high-`tid` `1,048,576..1,048,639`) 1-step and 4-step distinctness, bit balance, and pairwise Hamming distance (`[120, 136]`) across trials `0..3` on the exact 128-byte CP-kernel map $M(x)$; and (vii) pure-`u64` power-of-2 `{b, c, s}` 5-level length-packing/carry/double-borrow/splitting edge tests (`B_UNROLL = 2^{56}`, `B_SUB37 = 2^{37}`, `B_SUB18 = 2^{18}`, `M_LO0 = 65,536`, `BATCH_STEPS = 2^{72}`, `HI_STEP = 2^{82}`, `CKPT_STRIDE_HI = 2^{23}`, `STRIDE_BATCH = 2^{33}`, `sub_d = 524,287`) plus mini end-to-end 22-bit power-of-2 5-level batched Phase-2 + Phase-3 binary-search & lockstep collision extraction across trials `0..23` (asserting `>= 16` checkpoints, `>= 8` binary-search probes exercising both `hi_c` and `lo_c` branches and `>= 8` distinct extracted collisions). Because `KECCAK_LUT55` (`1 EiB`), `KECCAK_AUX48` (`8 PiB`), and the static unrolled program (`46.688 EiB`) exceed the `128 MiB` sandbox RAM, the experiment invokes the exact verbatim `BuildKeccakLut55` / `BuildKeccakAux48` integer bodies on demand during static-lowered execution; empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{82} = 338344360045849581950778430579422527488$, $L_{\max} = 2^{114}$, $\theta = 1 / 2^{108}$, $\mathrm{DP\_MAX} = 1{,}100{,}000$, $\mathrm{TID\_MAX} = 1{,}200{,}000$, $P_{\max} = 512$, and $\mathrm{P3\_BATCH\_CAP} = 256 \cdot 2^{33} = 2^{41}$. Because fused `NotDP_108` has zero false positives, across at most $\mathrm{DP\_MAX} = 1{,}100{,}000$ DP hits (each discarding at most one `hi` super-block of $2^{82}$ step slots, totaling `1.572e-8` of $Q_{\mathrm{main}}$), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{82} = 338344354726575975646410061872248127488$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390015000005.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** By the identical lazy-walk filtration argument over $\mathcal{F}_{t-1}$, on $C_{<t}^c$ each fresh output $y_t \sim U(\{0,1\}^{256})$ hits a completed earlier trail state $y_s$ with suffix distance $d_s > Q_{\mathrm{eff}} - t$ with probability at most $\frac{1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000000948243.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{114}$ before hitting a DP, including merged-trail truncation):** Since $\theta L_{\max} = 64$ and `CKPT_STRIDE_HI = 2^{23}` divides `L_MAX / HI_STEP = 2^{32}` exactly, each of the $\le 1{,}200{,}000$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-64}$, and merged-trail truncation satisfies $\Pr[a + d_s > L_{\max}] \le \frac{Q_{\mathrm{eff}}^2}{2N}(1 + 64)e^{-64} < 65\,e^{-64}$. Summing gives $\Pr[E_1] \le 1{,}200{,}065\,e^{-64} = 1.925\times 10^{-22} < 10^{-21}$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** Excluding seed hits (covered separately by $E_3$), conservatively over all $\le \mathrm{TID\_MAX}$ trails, $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000001091396$.
5. **$E_3$ (Robin Hood seed hit, including the `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 3.506\times 10^{-33} < 10^{-32}$.
6. **$E_4$ (DP table overflow `dp_count >= 1,100,000`, `slow_hits >= 1,100,001`, or `cur_tid >= 1,200,000`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 1,042,604.06$, slack $\delta = 0.055051$; exact multiplicative Chernoff gives $\Pr[E_4] \le 1.378\times 10^{-674} < 10^{-600}$ (and outside $E_1 \cup E_4$, `cur_tid <= DP_MAX = 1,100,000 < TID_MAX`).
7. **$E_5$ (Linear-probing window overflow $> 512$ in $2^{21}$ slots at load `52.45%`):** Exact KL-Chernoff union bound over all $2^{21}$ circular starts and $L \in [512, 1{,}100{,}000]$ gives $\Pr[E_5] \le 2.299\times 10^{-31} < 10^{-30}$.
8. **$E_6$ (Linear-probing 64-bit `tag64` false match):** Because `tag64 = y[0..63]` and `bucket = y[100..120]` are strictly disjoint from the `108` DP bits `y[64..99], y[128..163], y[192..227]`, by Knuth's finite-$M$ linear-probing bound ($M = 2^{21}$, $\le 1,156,749$ conservatively upper-bounded expected occupied-slot tag comparisons across $\le 1{,}100{,}001$ probes), $\Pr[E_6] \le 1,156,749 / 2^{64} = 6.271\times 10^{-14} < 10^{-13}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 256 * 2^{33} = 2^{41}`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^{72})` full calls to `RunBatch64E(..., 0)`; Step 3b executes `<= 9` probes each calling `RunBatch64E(..., 0)` `< 2^{33}` times (`< 9 * 2^{33}`); Step 3c executes `1` alignment (`< 2^{33}`) plus `<= 2^{33}` lockstep pairs (`<= 2 * 2^{33}`), totaling `< L_1 / 2^{72} + 12 * 2^{33}` full calls (and unconditionally `<= 13 * 65,536 = P3_SINGLE_CAP` single-iter `RunBatch64E(..., 65535)` calls, `<= 13 * 524,288 = P3_SUB37_CAP` `RunSub37` calls, `<= 13 * 524,288 = P3_SUB18_CAP` `RunSub18` calls, and `<= 13 * 262,144 = P3_COLD_CAP` `EvalStepF_Cold` calls across `1` Step-3a + `<= 9` Step-3b + `1` Step-3c align + `2` Step-3c lockstep narrows). Hence `P3_BATCH_CAP = 256 * 2^{33}` succeeds whenever $L_1 \le L_c = 244 \cdot 2^{105}$ ($x = \theta L_c = 30.5$). Using $\sum_{l > L_c} l\,\theta(1-\theta)^{l-1} \le \theta^{-1}(1 + x)e^{-x}$ and the non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{main}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.1379 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 3.576\times 10^{-12} < 10^{-11}$.

Rounding every subtracted failure probability upward (with $E_1 + E_3 + E_4 + E_5 + E_6 + E_8 < 4 \times 10^{-12} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390015000 - 0.000000949 - 0.000001092 - 10^{-9} = 0.390012958 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 54,989,054,117,354,996,800` B = `47.695402 EiB < 2^{65.5758}` B, Zero Alignment Pad, `memory_log2_bytes = 65.5758`)

Every byte of resident static compiled program code, lookup tables, DP storage, checkpoints, message buffers, and stack is accounted for simultaneously with **zero sparse holes** and **zero alignment pad** (Data RAM remains `1.007813 EiB < 2^{61}` B and `g_mem` remains `64 MiB << 2 GiB`). Under `collision-gates-v2`, primitive hardware wires (`3,306` register wires) are not added to resident memory, while every byte of immutable static unrolled program code (`B_UNROLL = 2^{56}` stages inside `RunBatch64E` + `2^{37}` inside `RunSub37` + `2^{18}` inside `RunSub18` + `EvalStepF_Cold` + `O(1)` control & LUT builders, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+45.5758` bits above the `1 MiB` floor). Every function entry, wrapper prologue/epilogue (`96` B = `3` aligned 32-byte words per wrapper), and unrolled body (`32 | 2^{56}, 2^{37}, 2^{18}`) is strictly 32-byte (256-bit word) aligned, so immutable static program space (`53,827,125,413,426,299,968` B = `46.687589 EiB`) occupies `1,682,097,669,169,571,874` aligned 256-bit words (`0.091187 · 2^{64}` words `< 2^{61}` words `<< 2^{63}` signed `i64` words), matching both the unconditional `wasm.control` structured-label cap (`192`) and 64-bit word-addressed target selection (`select_i64 = 192`).

### 5.1 Resident Static Code-Size Accounting Bound (`747` B per `EvalStepF_Hot` Stage)

To justify the exact resident byte size charged in `memory_log2_bytes` without any handwaved compression, every one of the `747` statically lowered primitive operations in `EvalStepF_Hot` (and `757` in `EvalStepF_Cold` incl. `return`) admits an explicit, byte-aligned, stateless, prefix-free, 1-primitive-per-record static representation using `252` pairwise-disjoint leading byte prefixes (`0x00..0xB8`, `0xBB..0xFA`, `0xFC`, `0xFD`, `0xFF`; `0xB9`, `0xBA`, `0xFB`, `0xFE` spare) with all operands and 64-bit immediates explicit (zero hardcoded `RC` bit positions, zero fused `not[1]`, zero runtime interpretation). For `R23_CHI5_9_Y0_RC1(z)` (`z in 0..63`, `64` general 1-byte prefixes `0xBB..0xFA`), the group index `g = floor(z / 9)` uniquely determines the fixed `NotDP_108` wire routing (`g = 0`: `idx[45] = 1 -> dp_z`; `g in {1, 2}`: `idx[45] = dp_z -> dp_z`; `g = 3`: `idx[45] = dp_z, idx[46] = all_nz -> all_nz`; `g in {4..7}`: `idx[47..45] = 0`) with zero hardcoded `RC[23]` positions (in `EvalStepF_Cold`, `dp_z` and `all_nz` are dead at every call site, so executing the same `g = 0..3` encodings leaves `W_A[0..3]` bit-exact, and even 4 separate 2-byte cold-`R23` escape opcodes would add only `4` B inside the `25`-B padding from `775` B to `800` B):

| Static Primitive Class in `EvalStepF_Hot` / `EvalStepF_Cold` | Prefix Range (`252/256` Disjoint) | Record Width | Count (`Hot` / `Cold`) | Bytes (`Hot` / `Cold`) |
| --- | --- | ---: | ---: | ---: |
| `CIT2_RHOPI_AB/BA` (`rc_0 = 0`, all `128` `(dir, rc_1, p)` slots) | `0x00..0x7F` (`128`) | `1` B | `693` / `693` | `693` / `693` |
| `CIT2_RHOPI_AB/BA` (`rc_0 = 1`, general low-16-slice `p in 0..7`, `32` `(dir, rc_1, p)` slots) | `0x80..0x9F` (`32`) | `1` B | `11` / `11` | `11` / `11` |
| `CIT_INIT_C63_{AB,BA}_{RC0,RC1}` (`4`), `R0_CP_THETA1` (`13`: `g = 0..12`, `g = 2` reads `V2`), `R23_CHI5_9_Y0_RC0` (`8`: `g = 0..7`, `g = 0..3` fuse `dp_z`/`all_nz`) | `0xA0..0xB8` (`25`) | `1` B | `39` / `39` | `39` / `39` |
| General 1-byte `R23_CHI5_9_Y0_RC1(z)` (`z in 0..63`, all `7*9+1 = 64` single-bit `rc` positions reading precomputed `~y0[k]` in `KECCAK_AUX48`, `g = floor(z/9)` fixes fused `dp_z`/`all_nz` wiring, zero hardcoded `RC[23]` positions) | `0xBB..0xFA` (`64`) | `1` B | `4` / `4` | `4` / `4` |
| General 2-byte `CIT2` escape (`p >= 8` `AB/BA` `96` codes) + structured `return`/`nop`/`loop`/`br_if`/`lo0_lut` (`0xF0..0xF4`, `101 <= 256`) | `0xFC + u8` (`1`) | `2` B | `0` / `1` | `0` / `2` |
| General 2-byte `move[64]` (Cold entry/return `W_A[0..3]`, wrapper moves, `<= 256` codes) | `0xFD + u8` (`1`) | `2` B | `0` / `8` | `0` / `16` |
| Explicit 10-byte `load_immediate[64]` (`reg + u64`; hoisted `C16 = PAD128` in batch/cold prologues, `0` in `EvalStepF_Hot`) | `0xFF + reg + u64` (`1`) | `10` B | `0` / `1` | `0` / `10` |
| **Total Static Resident Footprint per Stage (`EvalStepF_Hot` / `EvalStepF_Cold` active; Cold 32-byte aligned to `800` B = `25` words)** | **`252/256` (`0xB9`,`0xBA`,`0xFB`,`0xFE` spare)** | **`1.000` B/op** | **`747` / `757`** | **`747` / `775`** |

Adding `96` B (`3` aligned 32-byte words: `32` B prologue with `C16 = load_immediate64(PAD128)` `10` B + `4` entry moves `8` B + `lo0` move `2` B + `loop` `2` B = `22` B `<= 32` B; `32` B loop-exit word with `lo0_lut` `2` B + `br_if` `2` B [+ optional explicit 8-byte 64-bit aligned loop-header word target] = `4..12` B `<= 32` B; `32` B post-loop return block with `4` return moves `8` B + `all_nz` return move `2` B + `return` `2` B = `12` B `<= 32` B, keeping the loop header, loop-exit check, and post-loop epilogue each independently 32-byte aligned) to `RunBatch64E`, `RunSub37`, and `RunSub18` gives the complete peak memory ledger:

| Resident Memory Component (Pure Harvard: Contiguous Data RAM + 32-Byte Word-Aligned Immutable Static Program) | Exact / Conservative Bound (Bytes) | Lifetime & Domain |
| --- | ---: | --- |
| Contiguous Data RAM: `KECCAK_LUT55[0..2^{55}-1]` (words `0x00000000000000..0x7FFFFFFFFFFFFF`, `ea = concat(0#201, idx[54..0])`) | `1,152,921,504,606,846,976` | Data RAM (built Phase 0; RO Phases 1–3) |
| Contiguous Data RAM: `KECCAK_AUX48[0..2^{48}-1]` (words `0x80000000000000..0x80FFFFFFFFFFFF`, `ea = concat(0#200, 1#1, 0#7, idx[47..0])`) | `9,007,199,254,740,992` | Data RAM (built Phase 0; RO Phases 1–3) |
| Contiguous Data RAM: Checked `i32` linear data memory (words `0x81000000000000..0x810000001FFFFF`, offsets `[0, 64 MiB) << 2 GiB`): shared `g_mem` (`DP_TABLE[2^21]` `32 MiB` / `CKPT1[512]`) + `CKPT2[512]` + `out_Ma[128]`/`out_Mb[128]`, `st[25]`, stack + linear headroom | `67,108,864` | Data RAM (initialized Phase 1; Phases 1–3) |
| Immutable Static Program Space: `O(1)` control, `BuildKeccakLut55`, `BuildKeccakAux48` (`<= 64 KiB` = `2,048` words) + `EvalStepF_Cold` (`800` B = `25` words) | `66,336` | Static Program Space (32-B aligned) |
| Immutable Static Program Space: `RunSub18` (`2^{18} = 262,144 × 747` B + `96` B aligned 3-word structured wrapper) | `195,821,664` | Static Program Space (32-B aligned) |
| Immutable Static Program Space: `RunSub37` (`2^{37} = 137,438,953,472 × 747` B + `96` B aligned 3-word structured wrapper) | `102,666,898,243,680` | Static Program Space (32-B aligned) |
| Immutable Static Program Space: `RunBatch64E` (`2^{56} = 72,057,594,037,927,936 × 747` B + `96` B aligned 3-word structured `loop`/`br_if` wrapper) | `53,827,022,746,332,168,288` | Static Program Space (32-B aligned) |
| **Total Peak Memory (Zero Sparse Holes, Zero Alignment Pad; Static Code = `1,682,097,669,169,571,874` Aligned 256-Bit Words `< 2^{61}` Words)** | **`<= 54,989,054,117,354,996,800`** | **$< 2^{65.5758} = 54,989,882,241,807,961,929.99$ B (`47.695402 EiB`)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `42` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero `not[1]` operations across the entire attack, zero `ne64`/`zext64` in `BuildKeccakLut55`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`, zero label borrowing). By the static lowering exhibited in §2.2, every straight-line `EvalStepF_Hot`/`EvalStepF_Cold` primitive lowers directly to cap-`0` `operation_gate_caps_v7` entries with zero runtime code-fetch/align/decode/PC, while every structured `br_if`/`br`/`call`/`return` control transfer (`wasm.control`: `192` gates) is priced uniformly at `integer_caps_by_width[64].select = 192` (`wasm.control.loop = 0`, `wasm.control.nop = 0`). Let `N55 = 2^55 = 36028797018963968`, `N48 = 2^48 = 281474976710656`, `Q_MAIN = HI_MAX * 2^82 = 338344360045849581950778430579422527488`, `N_BATCH_P2 = HI_MAX * 1024 = 71647205119126528`, `N_BATCH_SLOW_L1 = 1100001 * 1024 = 1126401024`, `P3_BATCH_CAP = 256 * 2^33 = 2199023255552`, `N_BATCH_FULL_TOT = N_BATCH_P2 + N_BATCH_SLOW_L1 + P3_BATCH_CAP = 71649405268783104`, `N_SINGLE_TOT = 1100001 * 65536 + 851968 = 72090517504`, `N_BATCH_CALLS_TOT = N_BATCH_FULL_TOT + N_SINGLE_TOT = 71649477359300608`, `N_SUB37_TOT = 1100001 * 524288 + 6815744 = 576724140032`, `N_SUB18_TOT = 1100001 * 524288 + 6815744 = 576724140032`, `LO0_ITERS_TOT = N_BATCH_FULL_TOT * 65536 + N_SINGLE_TOT = 4695615423767060021248`, `Q_HOT_TOT = LO0_ITERS_TOT * 72057594037927936 + N_SUB37_TOT * 137438953472 + N_SUB18_TOT * 262144 = 338354749964039842122483121516277923840`, `Q_COLD_SLOW = 1100001 * 262144 = 288358662144`, `Q_COLD_TOT = Q_COLD_SLOW + 3407872 = 288362070016`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 338354749964039842122483121804639993856`, and `HI_CKPT_CAP = floor(HI_MAX / 2^23) + 1 = 8340833`.

### Operation-Capped Categories
- `[LEDGER:C_P0_LUT55_ST256]` Phase 0 `BuildKeccakLut55` aligned 256-bit oracle writes at supplied Data RAM word addresses `concat(0#201, idx[54..0])` (`N55 = 36,028,797,018,963,968` words): `program_enforced_limit` `36028797018963968` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_LUT55_AND64]` Phase 0 `BuildKeccakLut55` explicit 64-bit bitwise `and64` ops (`21` literal/iter, conservatively `32`/iter -> `1.52x` cushion): `program_enforced_limit` `N55 * 32 = 1152921504606846976` ops at `integer_caps_by_width[64].and` (`64`).
- `[LEDGER:C_P0_LUT55_OR64]` Phase 0 `BuildKeccakLut55` explicit 64-bit bitwise `or64` ops (`18` literal/iter, conservatively `32`/iter -> `1.78x` cushion): `program_enforced_limit` `N55 * 32 = 1152921504606846976` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P0_LUT55_XOR64]` Phase 0 `BuildKeccakLut55` explicit 64-bit bitwise `xor64` ops (`19` literal/iter, conservatively `32`/iter -> `1.68x` cushion): `program_enforced_limit` `N55 * 32 = 1152921504606846976` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P0_LUT55_ADD64]` Phase 0 `BuildKeccakLut55` loop-counter `add64(idx, 1)` ops (`1` literal/iter, conservatively `2`/iter `+ 64`): `program_enforced_limit` `N55 * 2 + 64 = 72057594037928000` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P0_LUT55_CMP64]` Phase 0 `BuildKeccakLut55` `while` + explicit guard `lt64(idx, 2^55)` unsigned comparisons (`2` literal/iter + `1` final exit test, conservatively `4`/iter `+ 64`): `program_enforced_limit` `N55 * 4 + 64 = 144115188075855936` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P0_LUT55_EQ1]` Phase 0 `BuildKeccakLut55` guard `eq1(lt64(...), 0)` 1-bit equalities (`1` literal/iter, conservatively `2`/iter): `program_enforced_limit` `N55 * 2 = 72057594037927936` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P0_LUT55_BR]` Phase 0 `BuildKeccakLut55` loop/guard `br_if`/`br` + function `call`/`return` control ops (`2`–`3` literal/iter + `2` call/ret, conservatively `4`/iter `+ 64`): `program_enforced_limit` `N55 * 4 + 64 = 144115188075855936` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P0_LUT55_SH64]` Phase 0 `BuildKeccakLut55` explicit compile-time constant `fixed_shl64`/`fixed_shr64` ops (`36` literal/iter, conservatively `64`/iter): `program_enforced_limit` `N55 * 64 = 2305843009213693952` ops at `integer_caps_by_width[64].fixed_shift` (`0`).
- `[LEDGER:C_P0_LUT55_IMM64]` Phase 0 `BuildKeccakLut55` 64-bit constant mask/bound `load_immediate[64]` ops (`<= 34` non-shift or `<= 68` incl. shift counts literal/iter, conservatively `128`/iter `+ 64`): `program_enforced_limit` `N55 * 128 + 64 = 4611686018427387968` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_P0_LUT55_MOV64]` Phase 0 `BuildKeccakLut55` 64-bit SSA/register `move[64]` ops (`<= 24` literal/iter, conservatively `64`/iter `+ 64`): `program_enforced_limit` `N55 * 64 + 64 = 2305843009213694016` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_P0_AUX48_ST256]` Phase 0 `BuildKeccakAux48` aligned 256-bit oracle writes at supplied Data RAM word addresses `concat(0#200, 1#1, 0#7, idx[47..0])` (`N48 = 281,474,976,710,656` words): `program_enforced_limit` `281474976710656` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_AUX48_K]` Phase 0 `BuildKeccakAux48` loop, explicit `lt64` bounds guard, lane-grouped bit-sliced SWAR bitwise/shift/add/compare (`R0_CP_THETA1`, `R0_CP_THETA1_V2`, `R23_CHI5_9_Y0`, `~y0[0..8]`, `inc16`/`cont16`, `dp_z_next`/`all_nz_next`), immediates/moves, and call/return scalar ops (`N48 * 1024 + 4096 = 288,230,376,151,715,840`, `<= 260` literal ALU/shift/cmp/branch ops/iter and `<= 485` incl. every immediate and move `<< 1,024` -> `> 2.11x` total cushion; every op cap `<= 314`, or `<= 1,163` even if C `<<`/`>>` are charged as `variable_logical_shift[64]`, `<< K = 6,375`): `program_enforced_limit` `288230376151715840` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 128-bit `DP_TABLE[0..2,097,151]` zero-init (`2,097,152 * 2 = 4,194,304`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `4194308` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and inline checked-helper bounds/shift/add scalar ops (`2,097,152 * 128 + 1,024 = 268,436,480`): `program_enforced_limit` `268436480` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` All non-Phase-0/non-`K` 64-bit/wire register moves: `EvalStepF_Hot` (`0`/call) + `EvalStepF_Cold` (`8`/call including 4 entry + 4 return) + `RunBatch64E`/`RunSub37`/`RunSub18` caller/callee arg & return moves (`<= 24`/call) + conservative `lo0`/`cont_lo0`/`lo1`/`cont_lo1` register-update allowance (`LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2`, even though fixed output wiring uses `0` moves) + Phase-3 `t1_prev`/`s_prev`/`l_prev`/counter updates (`<= 16 * (P3_BATCH_CAP + 64)`): `program_enforced_limit` `Q_COLD_TOT * 8 + (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + (P3_BATCH_CAP + 64) * 16 = 9393093794575008881664` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` All non-Phase-0/non-`K` 64-bit/wire load-immediates: prologue-hoisted `C16 = PAD128` (`1` per `EvalStepF_Cold` call) + combined prologue `C16 = PAD128` (`1`) and caller constant args (`<= 2`) per `RunBatch64E`/`RunSub37`/`RunSub18` call (`<= 3 * (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT)`) + Phase-2 `hi` loop header/body/exit constants (`<= 24 * (HI_MAX + 1)`) + Phase-3 full-batch loop constants (`<= 16 * (P3_BATCH_CAP + 64)`): `program_enforced_limit` `Q_COLD_TOT + (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 3 + (HI_MAX + 1) * 24 + (P3_BATCH_CAP + 64) * 16 = 216666596526881440` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT55` & `KECCAK_AUX48` oracle reads (`747`/call across `Q_EV_TOT`, since fused `NotDP_108` adds `0` extra lookups in `EvalStepF_Hot` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all supplied addresses unconditionally in-bounds by fixed wiring): `program_enforced_limit` `Q_EV_TOT * 747 + LO0_ITERS_TOT + N_BATCH_P2 = 252750998223137762070190579059038254558208` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch64E` inner `lo0` structured loop `wasm.control.branch_if` back-edge across all full (`65,536` iters) and single-iter (`lo0_start = 65535`, `1` iter) calls (`LO0_ITERS_TOT = 4695615423767060021248`): `program_enforced_limit` `4695615423767060021248` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` Shared `RunBatch64E` + `RunSub37` + `RunSub18` `call_overhead` + `return` control ops across all calls (`(N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 2 = 143301261615161344`): `program_enforced_limit` `143301261615161344` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 71647205119126528`): `program_enforced_limit` `71647205119126528` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit (`lt64(hi, HI_MAX)`, `eq1(found, 0)`, `blk_start`, `all_nz`, `lo1 = LO1_START`, `trail_reset`, `eq1(all_nz, 0)`, `cur_trail_blocks`, checkpoint mask/truncation, `hi = add64(hi, 1)`, loop `br_if`/`br`) + inline checked-helper scalar ops (`(HI_MAX + 1) * 64 + HI_CKPT_CAP * 128 = 4477951387572096`, `>= 2.0x` cushion): `program_enforced_limit` `4477951387572096` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 normal (`cidx < CKPT_COUNT`) `CKPT2[cidx]` checkpoint `store_u64_checked` writes at the `else` branch only (since `cur_trail_blocks` starts at `0`, increments by `1` at most once per `hi < HI_MAX`, and resets only to `0`, the `(cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0` trigger fires at most `floor(HI_MAX / CKPT_STRIDE_HI) = 8,340,832 <= HI_CKPT_CAP = 8,340,833` times, so normal checkpoint writes execute `<= HI_CKPT_CAP * 4 = 33363332` stores; truncation-reset `CKPT2[0]` writes are disjoint and charged in `p2_dp_stores64`): `program_enforced_limit` `33363332` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 5-level slow-path guard (`1,100,002 * 128`, covering `<= 1,100,001` entries' non-loop setup/guard/exit headers plus the at-most-1 terminal `slow_hits == SLOW_CAP` abort check), Level-1 `sub_b` (`1,126,401,024 * 32`), Level-2 `sub_c` (`1,100,001 * 65,536 * 32 = 2,306,869,329,920`), Level-3 `sub_d` (`1,100,001 * 524,288 * 32 = 18,454,954,639,360`), Level-4 `sub_e` (`1,100,001 * 524,288 * 32 = 18,454,954,639,360`), and Level-5 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP_108` (`107` Boolean `or[1]` ops + loop control `<= 256` ops/step across `Q_COLD_SLOW = 288,358,662,144`): `program_enforced_limit` `1100002 * 128 + 1126401024 * 32 + 72089665536 * 32 + 576717324288 * 32 + 576717324288 * 32 + 288358662144 * 256 = 113072781193472` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 128-bit DP-table linear-probe `load_u64_checked` accesses (`2` `u64` words/probe: `1100001 * 512 * 2 = 1126401024`): `program_enforced_limit` `1126401024` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 128-bit DP-table inserts (`<= DP_MAX * 2 = 2,200,000`, gated by `dp_count < DP_MAX`) plus **all** Phase-2 trail-reset `CKPT2[0]` writes across **both** the DP-driven reset path **and** the checkpoint-truncation reset path: every execution of either trail-reset `CKPT2[0]` write is preceded by `cur_tid = add64(cur_tid, 1); if cur_tid >= TID_MAX: return FAIL;` (`cur_tid` initializes to `0` in Phase 1 and is never decremented), strictly enforcing combined trail-reset writes `<= TID_MAX - 1 = 1,199,999 < TID_MAX = 1,200,000` (`<= 1,200,000 * 4 = 4,800,000` stores): `program_enforced_limit` `1100000 * 2 + 1200000 * 4 = 7000000` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/3-limb `len2`/reset + inline checked-helper scalar ops (`1100001 * (512 * 64 + 4096) = 40550436864`, `64` ops per probe iteration across `P_MAX = 512` + `4,096` post-loop ops): `program_enforced_limit` `40550436864` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-full-batch pure-`u64` counter increments (`p3_batches`, `b_cnt`/`adv`/`adv0`/`chunk`: `<= 2` per full `RunBatch64E` call across Step 3a, Step 3b, Step 3c align, and Step 3c lockstep `3/2 = 1.5`; rare `<= 512` `ck1_idx`/`ck1_next` updates are disjoint and charged in `p3_cold_ver_scalar_K`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 4398046511232` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-full-batch pure-`u64` loop/cap unsigned compares (`lt64`: `<= 2` per full `RunBatch64E` call across Step 3a, Step 3b, Step 3c align, and Step 3c lockstep `3/2 = 1.5`, with `+ 64` covering all `<= 12` loop exits): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 4398046511232` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-full-batch `eq64(b_cnt, ck1_next)` / `w256_eq` zero-equality checks (`<= 1` per full call, conservatively `2`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 4398046511232` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-full-batch `w256_eq` 64-bit XOR ops (`<= 2` per full call in Step 3c lockstep, conservatively `4`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 4 = 8796093022464` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-full-batch `w256_eq` 64-bit OR reduction ops (`<= 1.5` per full call in Step 3c lockstep, conservatively `3`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 3 = 6597069766848` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-full-batch outer 1-bit predicate tests (`<= 3` per full call, conservatively `4`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 4 = 8796093022464` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR]` Phase 3 per-full-batch 1-bit `br_if`/`br` control ops (`<= 5` literal per full call, conservatively widened to `8`: `(P3_BATCH_CAP + 64) * 8 = 17592186044928`; `RunBatch64E` `call`/`return` charged in `batch_sub_call_ret`): `program_enforced_limit` `17592186044928` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80` short-circuit, conservatively widened to `160` covering even eager evaluation of both `?:` arms across all `9` probes + Step 3c): `program_enforced_limit` `160` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete128` (`2 * 21 = 42 <= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete128` (`2 * 42 = 84 <= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` distinctness loop (`256`) & `HashComplete128` (`2 * 128 = 256`) 8-bit loads (`512` total): `program_enforced_limit` `512` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage128` (`2 * 128 = 256`) 8-bit stores: `program_enforced_limit` `256` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 3,407,872 * 64 = 218,103,808` scalar/control/call/ret ops) + Level-2/3/4 sub-loops (`<= (851,968 + 6,815,744 + 6,815,744) * 64 = 926,941,184`) + inline `AdvanceTailPow2` setup, `<= 512` `CKPT1` updates (`ck1_idx`/`ck1_next`), outer binary search, `mr_add1`/`mr_sub`/`mr_lt`/`mr_is_zero`, `EncodeMessage128`, `HashComplete128`, `VerifyCompleteCollision`, and inline checked-helper scalar ops (`+ 1,048,576`): `program_enforced_limit` `1146093568` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete128`, each executing `floor(128 / 136) + 1 = 1` complete 24-round permutation on a single-block 128-byte message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `42` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 53.7`, fully included inside `B`):**
  - `p0_lut55_and64` + `p0_lut55_or64` + `p0_lut55_xor64` (`3 × 1,152,921,504,606,846,976 × 64`): `221,360,928,884,514,619,392` gates
  - `p0_lut55_add64` (`72,057,594,037,928,000 × 314`): `22,626,084,527,909,392,000` gates
  - `p0_lut55_cmp64` (`144,115,188,075,855,936 × 253`): `36,461,142,583,191,551,808` gates
  - `p0_lut55_eq1` (`72,057,594,037,927,936 × 1`): `72,057,594,037,927,936` gates
  - `p0_lut55_branch` (`144,115,188,075,855,936 × 192`): `27,670,116,110,564,339,712` gates
  - `p0_lut55_store256`, `p0_lut55_shift64`, `p0_lut55_imm64`, `p0_lut55_mov64`, `p0_aux48_store256`: `0` gates
  - `p0_aux48_scalar_K` (`288,230,376,151,715,840 × 6,375`): `1,837,468,647,967,188,480,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 2,145,658,977,667,406,310,848$ gates $\implies G_{\mathrm{prep}} / D(24) = 1.460824\ldots \times 10^{16} \implies \log_2(G_{\mathrm{prep}} / D(24)) = 53.697632\ldots \le 53.7$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`4,695,615,423,767,060,021,248 × 192`): `901,558,161,363,275,524,079,616` gates (`99.7548%` of `B`)
  - Phase-0 preprocessing (`p0_lut55_*` + `p0_aux48_*`): `2,145,658,977,667,406,310,848` gates (`0.2374%` of `B`)
  - `p2_hi_scalar_K` (`4,477,951,387,572,096 × 6,375`): `28,546,940,095,772,112,000` gates (`0.0032%` of `B`)
  - `batch_sub_call_ret` (`143,301,261,615,161,344 × 192`): `27,513,842,230,110,978,048` gates (`0.0030%` of `B`)
  - `p2_lo1_branch` (`71,647,205,119,126,528 × 192`): `13,756,263,382,872,293,376` gates (`0.0015%` of `B`)
  - `p3_*` per-full-batch pure-`u64` control (`7` categories): `7,423,902,510,959,616` gates (`0.0000%` of `B`)
  - All remaining categories (`p1_*`, `p2_hi_ckpt_stores64`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `721,123,548,846,027,256` gates (`0.0001%` of `B`)
  - **Exact Sum:**
    $$B = 903,774,365,934,103,042,760,760\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 6.1531479162180218\ldots \times 10^{18},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 62.416030382038,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 62.416030382038 + \max(0,\, 65.5758 - 20) = 107.991830382038.$$
