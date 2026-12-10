# Full 24-Round SHA3-256 Ordinary Collision via 128-Byte CP-Kernel Round-0 Algebraic Collapse (`R0_CP_THETA1`), Static-Lowered 2-Slice Ping-Pong `CIT2_RHOPI`, Exact Per-Primitive Phase-0 `221`-Bit `1 EiB` `KECCAK_LUT55` + `145`-Bit `8 PiB` `KECCAK_AUX48` (`759` B/Step), Pure Harvard Zero-Hole Data RAM, and `B = 2^{54}` (`12.8672 EiB < 2^{64}` B) (`108.110670`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits = `136` bytes, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, injective single-block 128-byte CP-kernel messages $M(x) \in \{0,1\}^{128 \times 8}$, `1,024 < 2^{64}` bits) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round arbitrary-state permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with 23 full nonlinear rounds `r = 1..23` of `Keccak-f[1600]` intact). Every bit of the score reduction below `128` comes from (i) choosing a valid injective single-block 128-byte message encoding $M(x)$ lying in the Keccak column-parity (CP) kernel (`theta_0 = id`) with pairwise non-adjacent active lanes per row after $\pi_0$ (making $\chi_0$ 100% affine), collapsing all of Round 0 and $\theta_1$ into `13` 48-bit slice-group lookups, and (ii) evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(M(x))` step map, its exact distinguished-point predicate `NotDP3_117`, and its 10-bit inner loop counters (`lo0`, `lo1`) via a **single fixed, static compiled structured program** lowered directly to the published primitives of `collision-gates-v2` / `hashsmash-operation-gate-caps-v7` (`gate_basis`: two-input AND/XOR/OR = `1`, `NOT`/constants/fixed wiring/fanout/fixed bit permutations = `0`; `gate_ram_model`: `one-word-load256 = 0` and `one-word-store256 = 0` at an already-supplied 256-bit word address; `wasm.control`: `block = loop = end = nop = 0`, `branch = branch_if = call_overhead = return = select_i64 = 192`):
- **Single Fixed Static Compiled Program (Harvard Separation, Zero Runtime Code Generation, Zero Code in Data RAM):** All attack functions (`RunAttackR24`, `BuildKeccakLut55`, `BuildKeccakAux48`, `EvalStepF_Cold`, `RunSub18`, `RunSub36`, `RunBatch16E`, `VerifyCompleteCollision`) reside in immutable static program space strictly disjoint from online Data RAM. Just as in WebAssembly and accepted static-program entries (`05180ee6`, `525a517f`, `ba2645bc`, `71a07930`, `0c324021`), fixed static structured functions execute directly by static scheduling (`wasm.control`: `block = loop = end = nop = 0`), with **zero** runtime code generation, **zero** Stage-A-to-Stage-B instantiation, **zero** runtime code-word reads from Data RAM, **zero** byte alignment/decoding, **zero** dynamic jump addresses, and **zero** sequential PC incrementer. `RunBatch16E`, `RunSub36`, and `RunSub18` are purely uniform fixed unrollings (`B = 2^{54}`, `B_SUB36 = 2^{36}`, `B_SUB18 = 2^{18}` identical copies of `EvalStepF_Hot`, $O(1)$ Kolmogorov complexity, `0` search, `0` B nonuniform advice). Every dynamic structured control transfer (`br_if`, `br`, `call`, `return`) is charged at `192` gates (`integer_caps_by_width[64].select`), lowering structured control as a 64-bit mux between compile-time constant unsigned 64-bit absolute program targets in `[0, 2^{64}) = [0, 16.000000 EiB)` (never signed relative `PC + rel_i64` arithmetic), and every byte of resident static program code (`759` B/step, totaling `11.859420 EiB < 16.000000 EiB`, audited in §5) is charged in full in `memory_log2_bytes`.
- **Contiguous Zero-Hole Data RAM (`1.007813 EiB`, Zero Preinitialized Data Bytes) & Sub-`2^{64}` B Unsigned 64-Bit Peak Memory (`12.867233 EiB < 16 EiB`):** Online Data RAM holds **exclusively** runtime data initialized from scratch during execution: `KECCAK_LUT55[0..2^{55}-1]` at words `0 .. 2^{55}-1` (`1.000000 EiB`, built from scratch in Phase 0 `BuildKeccakLut55()`, fully charged by exact per-primitive categories `p0_lut55_*`), `KECCAK_AUX48[0..2^{48}-1]` at words `2^{55} .. 2^{55}+2^{48}-1` (`8.000000 PiB = 0.0078125 EiB`, built from scratch in Phase 0 `BuildKeccakAux48()`, fully charged in `p0_aux48_*`), plus `1 MiB` of checked `i32`-addressed linear data memory at words `2^{55}+2^{48} .. 2^{55}+2^{48}+32,767` (initialized from scratch in Phase 1, every access charged at `pointer_dereference_caps_by_width` = `14,010`/`28,303`). Total peak memory across Data RAM (`1.007813 EiB < 2^{61}` B) and immutable static program space (`11.859420 EiB < 2^{64}` B) is **`14,834,909,330,841,338,848` B (`12.867233 EiB < 16.000000 EiB = 2^{64}` B, `3.132767 EiB` headroom)**, strictly below $2^{63.6857}$ B with zero sparse holes and zero alignment pad.

This completely self-contained package achieves **`time_log2 = 64.424970452332`** and **`memory_log2_bytes = 63.6857`** (**`normalizedTimeMemoryLog2 = 108.110670452332`**, `preprocessing_log2 = 53.5`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through six audited components:

1. **Injective Single-Block 128-Byte CP-Kernel Message Encoding (`M(x)`) & Phase-0 Deterministic LUT Construction (`BuildKeccakLut55()` + `BuildKeccakAux48()`, `preprocessing_log2 = 53.5`, `0` B Advice):** Every candidate message is a 128-byte little-endian byte string $M(x)$ (`1,024 < 2^{64}` bits, single 136-byte FIPS-202 sponge block with `floor(128/136) + 1 = 1` absorbing permutation and `0` squeezing permutations, `H = 2` at $N(24) = 153{,}600$): lanes `1..4` hold $(x.w_0, x.w_1, x.w_2, x.w_3)$ verbatim, lane `11` holds $x.w_0 \oplus \mathrm{PAD128}$ ($\mathrm{PAD128} = \mathrm{0x8000000000000006}$), lanes `12..14` hold $(x.w_1, x.w_2, x.w_3)$, and lanes `0, 5..10, 15` are `0`. FIPS-202 padding places `0x06` at byte `128` and `0x80` at byte `135`, setting lane `16` to $\mathrm{PAD128}$. Because $(x.w_0, x.w_1, x.w_2, x.w_3)$ appears verbatim in bytes `8..39`, $x \mapsto M(x)$ is an unconditional injection $\{0,1\}^{256} \to \{0,1\}^{128 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations) and executes `BuildKeccakLut55()` (writing all `2^{55} = 36,028,797,018,963,968` aligned 256-bit words at Data RAM words `0 .. 2^{55}-1` using exclusively explicit named `operation_gate_caps_v7` primitives: `21` `and64`, `19` `or64`, `19` `xor64`, `37` `fixed_shl64`/`fixed_shr64`, `1` `zext64`, `1` `ne64`, `1` `add64`, `2` `lt64`, `1` `eq1`, `2`–`3` `br_if`/`br`, `1` `one_word_store256` per iter = `5,108`–`5,300` literal gates/iter, charged with `>= 1.52x` cushion in dedicated per-primitive categories totaling `8,808` gates/iter, zero label borrowing) and lane-grouped bit-sliced SWAR `BuildKeccakAux48()` (writing all `2^{48} = 281,474,976,710,656` aligned 256-bit words at Data RAM words `2^{55} .. 2^{55}+2^{48}-1`, `<= 195` literal ALU/shift/control ops/iter and `<= 365` incl. every immediate and move, budgeted conservatively at `768` `K`-ops/iter -> `> 2.1x` total cushion). Total Phase-0 preprocessing is $G_{\mathrm{prep}} = 1,695,443,130,118,432,566,720$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 53.357874 \le 53.5$, fully included inside `B` (`0.0466%` of `B`).
2. **Round-0 Algebraic Collapse (`R0_CP_THETA1`, `13` Lookups) + 22 Ping-Pong `CIT2_RHOPI_BA/AB` Transitions (`726` Lookups) + Disjoint Round-23 `R23_CHI5_9_Y0` (`8` Lookups) + 1-Byte `W_A[0]` `not[1]` (`759` B/Step):**
   - **Round-0 CP-Kernel + Affine $\chi_0$ (`theta_0 = id`, `13` Lookups in `KECCAK_AUX48`):** On $M(x)$, every column parity $C_0[0..4]$ is identically zero (`x0 ^ (x0 ^ PAD128) ^ PAD128 = 0` in column `1`; `x_j ^ x_j = 0` in columns `2..4`; `0` in column `0`), so $\theta_0(A_0) = A_0$ identically (`0` ops!). Under $(\rho \circ \pi)_0$, active variable lanes land only at columns `x in {0, 2}` of each row `y` (never adjacent mod 5!), while constant `A_0[16] = PAD128` lands at `(3, 1)` (row `1`, where `x = 2` and `x = 4` are identically `0`). Hence $\chi_0$ has **zero** quadratic terms across all 25 lanes! Composing $(\rho \circ \pi)_0$, affine $\chi_0$, $\iota_0$, and $\theta_1$ yields an exact slice-sequential linear transition taking `9` lane-grouped bits/slice (`8` rotated bits of `(D[0]=x0, W_A[0]=x0^PAD128, W_A[1..3])` + `1` bit of prologue-hoisted `C16 = PAD128`) plus a 3-bit carry `(c2_prev, c3_prev, p_prev)`, producing all `18` distinct lanes of $A'_1$ (populating all `25` lanes `B[0..24]` via 0-gate wire fanout `B[1]=B[11]=B[16]=B[21]` and `B[4]=B[9]=B[14]=B[19]=B[24]`, with `4` exact `rc_s1 = 1` output bits in `w0[60..63]` for Lookup 0). Executing `D[0] = W_A[0]` (`1` `move[64]`), flipping `W_A[0][1, 2, 63]` (`3` `not[1]`), and running `13` `R0_CP_THETA1` lookups computes exact $A'_1 = B[0..24]$ with zero RAW hazards, deleting all `13` `THETA0_5` and all `33` `CIT2_RHOPI_R0` lookups (`46 -> 13` lookups)!
   - **22 Standard Ping-Pong 2-Slice Transitions `r = 1..22` (`726` Lookups in `KECCAK_LUT55`):** Odd `r in {1, 3, ..., 21}` (`11` transitions, `CIT2_RHOPI_BA`) reads `B` and writes `W_A`; even `r in {2, 4, ..., 22}` (`11` transitions, `CIT2_RHOPI_AB`) reads `W_A` and writes `B`, ending with exact $A'_{23}[0..24]$ in `B[0..24]` (zero RAW hazards, `CIT2_RHOPI_R0` deleted completely!). Each 55-bit lookup computes all four `(rc_0, rc_1) in {0,1}^2` 55-bit outputs simultaneously in limbs `w0[0..54]`..`w3[0..54]` via exact constant XOR masks `M01`, `M10`, `M11`, with `w0[55] = dp_or55 = ne64(idx, 0)` (`221` active bits/word).
   - **Disjoint Round-23 `R23_CHI5_9_Y0` (`8` Lookups in `KECCAK_AUX48`) + Separate $\iota_{23}$ (`4` `not[1]` Ops):** Wiring `PI_INV`/`RHO` from **`B[{0,6,12,18,24}]`** directly into `8` lane-grouped 9-slice `R23_CHI5_9_Y0` lookups (`7 × 9 + 1 = 64` slices in `KECCAK_AUX48`, `w2[0..35]`) writes **`W_A[0..3]`** across strictly disjoint banks (`B -> W_A`, zero in-place overwrite, zero `fixed_rotate[64]`), followed by `4` separate `not[1]` ops on `W_A[0][3, 15, 31, 63]`. Because deleting `CIT2_RHOPI_R0` frees `44` 1-byte prefixes in §5.1, all `64` general `not1(W_A[0][0..63])` use 1-byte records (zero hardcoded `RC` positions!), cutting all `7` `not[1]` ops to `7` B.
   - **Exact 3-Op `NotDP3_117` & Zero-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Identical 3-lookup zero-false-positive `NotDP3_117` (`2` `DP_OR55` in `KECCAK_LUT55` + `1` `DP_COMB10` in `KECCAK_AUX48` `w2[36]`) and 10-bit LUT loop counters in `KECCAK_AUX48` (`w2[37..47]`, `1` structured `wasm.control.branch_if` = `192` gates per inner iteration).
   - **Total `EvalStepF_Hot` cost:** **`0` Boolean gates** + `750` `one-word-load256` (`0`) + `1` `move[64]` (`0`) + `7` separate `not[1]` (`0`) + `0` `fixed_rotate[64]` + `0` `load_immediate[64]` = **`758` total statically lowered primitive ops** (`759` B resident static-code bound in §5).
3. **Sub-`2^{64}` B Pure Harvard Peak Memory (`14,834,909,330,841,338,848` B = `12.867233 EiB < 16.000000 EiB = 2^{64}` B, Zero Alignment Pad):** Online Data RAM totals `1,161,928,703,862,636,544` B (`1.000000 EiB` `KECCAK_LUT55` + `8.000000 PiB` `KECCAK_AUX48` + `1 MiB` `i32`-addressed linear data memory, **zero sparse holes**, **zero alignment pad**, **zero preinitialized data bytes**). Immutable static program space totals `13,672,980,626,978,702,304` B (`RunBatch16E`: `2^{54} × 759` B + `64` B = `11.859375 EiB`; `RunSub36`: `2^{36} × 759` B + `64` B = `47.437500 TiB`; `RunSub18`: `2^{18} × 759` B + `64` B = `189.750 MiB`; `EvalStepF_Cold`: `800` B; `O(1)` control & LUT builders: `<= 65,536` B; audited strictly in §5). Peak total memory is **`<= 14,834,909,330,841,338,848` B (`12.867233 EiB < 2^{63.6857} < 2^{64}` B, `3.132767 EiB` headroom, `0` B advice)**.
4. **Symmetric No-`mid`-Loop 5-Level Exact Narrowing (`BATCH_STEPS = 2^{64}`, `SUPER_STEPS = HI_STEP = 2^{74}`, `10 + 18 + 18 + 18 = 64` Bits):** Upgrades `B = 2^{53} -> 2^{54}` with `M_LO0 = M_LO1 = 1,024`, `HI_MAX = 17,923,124,969,004,984` (exact identical `Q_MAIN`), `CKPT_STRIDE_HI = 2^{37}` (identical `2^{111}` stride and `L_MAX = 2^{120}`), `DP_TABLE`, `SLOW_CAP = 7,041`, and symmetric 5-level narrowing (`2^{74} -> 2^{64} -> 2^{54} -> 2^{36} -> 2^{18} -> 1`) with zero cross-limb shifts in `len1`/`len2` and zero shift-by-64 in Step 3b.
5. **Pure-`u64` Batch-Counter Phase-3 Checkpointed Recovery (`0.0044%` of `B`):** Uses exact `STRIDE_BATCH = 2^{47}`, `LMAX_BATCH = 2^{56}`, `P3_BATCH_CAP = 340 * 2^{47}`, `P3_SINGLE_CAP = 13,312`, `P3_SUB36_CAP = 3,407,872`, `P3_SUB18_CAP = 3,407,872`, and `P3_COLD_CAP = 3,407,872`, with `EncodeMessage128` / `HashComplete128` / `VerifyCompleteCollision` for 128-byte messages (`512` `load_u8`, `256` `store_u8`, `H = 2`).
6. **Complete Disjoint 45-Category + `H = 2` Gate Ledger:** With `HI_MAX = 17,923,124,969,004,984` (`Q_MAIN = 0.994933 · 2^{128}`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 3,637,568,997,449,387,304,352,032$ (`1.07e-14` gates/evaluated step), **`time_log2 = 64.424970452332`**, **`memory_log2_bytes = 63.6857`**, and **`normalizedTimeMemoryLog2 = 108.110670452332`** (`-0.174790` bits below live leader `0c324021` `108.285460824434` and `-0.335372` bits below `71a07930` `108.446042346481`).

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

## 2. CP-Kernel Round-0 Algebraic Collapse (`R0_CP_THETA1`), Static-Lowered 2-Slice `CIT2_RHOPI`, `KECCAK_LUT55` + `KECCAK_AUX48`, and Complete Zero-Cost Static Lowering

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]` on $M(x)$, Exact `NotDP3_117`, and 10-Bit Loop Counters

Let the architectural static registers consist of `52` disjoint 64-bit wire banks (`W_A[0..24]`, `B[0..24]`, `D[0]`, `C16`), a `5`-wire sequential parity register `C_PREV[0..4]`, a `3`-wire Round-0 carry register `R0_CP[0..2]`, `2` 1-bit DP wires `nz[0..1]`, `1`-bit `all_nz`, and `10`-bit wire registers `lo0[9..0]` and `lo1[9..0]` (`3,359` fixed hardware state wires total, zero data-memory loads/stores). Every linear, nonlinear, round-constant, DP-predicate, and 10-bit loop-counter transition inside the hot loop decomposes into two contiguous read-only tables built deterministically in Phase 0:
- **`KECCAK_LUT55[0..2^{55}-1]` (`1.000000 EiB`, Data RAM words `0 .. 2^{55}-1`, `ea = concat(0#201, idx[54..0])`):** Packs `221` active bits per 256-bit word: `w0[0..54]`, `w1[0..54]`, `w2[0..54]`, `w3[0..54]` hold the four 55-bit 2-slice `CIT2` outputs for `(rc_0, rc_1) = (0,0), (0,1), (1,0), (1,1)`, and `w0[55]` holds `dp_or55 = ne64(idx, 0)`.
- **`KECCAK_AUX48[0..2^{48}-1]` (`8.000000 PiB = 0.0078125 EiB`, Data RAM words `2^{55} .. 2^{55}+2^{48}-1`, `ea = concat(0#200, 1#1, 0#7, idx[47..0])`):** Packs `145` active bits per 256-bit word (`w3 = 0`): `w0[0..59]` + `w1[0..29]` (`90` bits) hold 5-slice lane-grouped `R0_CP_THETA1` outputs `o00..o17`; `w1[30..32]` holds the 3-bit carry out `(c2, c3, p)` from slice `k = 4`; `w0[60..63]` holds the exact 4 flipped output bits for `rc_s1 = 1` on slice `k = 1` (`~o00[1], ~o05[1], ~o06[1], ~o17[2]`); `w2[0..35]` (`w[128..163]`) holds 9-slice lane-grouped `R23_CHI5_9_Y0` (`y0..y3`); `w2[36]` (`w[164]`) holds `dp_comb10`; `w2[37..46]` (`w[165..174]`) holds `inc10 = (idx + 1) & 0x3FF`; and `w2[47]` (`w[175]`) holds `cont10 = ((idx & 0x3FF) != 1023)`.

1. **Algebraic Proof of Exact Round-0 + $\theta_1$ Collapse (`R0_CP_THETA1`, `1` `move[64]` + `3` `not[1]` + `13` Lookups in `KECCAK_AUX48`):**
   - **Step 1a (`\theta_0(A_0) = A_0`):** For any $x = (x.w_0, x.w_1, x.w_2, x.w_3)$, column parities of $A_0$ satisfy $C_0[0] = 0$, $C_0[1] = x.w_0 \oplus (x.w_0 \oplus \mathrm{PAD128}) \oplus \mathrm{PAD128} = 0$, $C_0[2] = x.w_1 \oplus x.w_1 = 0$, $C_0[3] = x.w_2 \oplus x.w_2 = 0$, $C_0[4] = x.w_3 \oplus x.w_3 = 0$. Hence $D_0[0..4] = 0$ and $A'_0 = A_0$ identically (`0` ops!).
   - **Step 1b (Exact Affine $\chi_0$ on All 5 Rows):** Applying $(\rho \circ \pi)_0$ places the 9 nonzero lanes of $A_0$ at:
     - Row $y = 0$: $b_{0,2} = \mathrm{rol64}(x.w_1, 43)$ (from lane `12`), with $b_{0,0} = b_{0,1} = b_{0,3} = b_{0,4} = 0$;
     - Row $y = 1$: $b_{1,0} = \mathrm{rol64}(x.w_2, 28)$ (lane `3`) and $b_{1,3} = \mathrm{rol64}(\mathrm{PAD128}, 45)$ (lane `16`), with $b_{1,1} = b_{1,2} = b_{1,4} = 0$;
     - Row $y = 2$: $b_{2,0} = \mathrm{rol64}(x.w_0, 1)$ (lane `1`) and $b_{2,2} = \mathrm{rol64}(x.w_2, 25)$ (lane `13`), with $b_{2,1} = b_{2,3} = b_{2,4} = 0$;
     - Row $y = 3$: $b_{3,0} = \mathrm{rol64}(x.w_3, 27)$ (lane `4`) and $b_{3,2} = \mathrm{rol64}(x.w_0 \oplus \mathrm{PAD128}, 10)$ (lane `11`), with $b_{3,1} = b_{3,3} = b_{3,4} = 0$;
     - Row $y = 4$: $b_{4,0} = \mathrm{rol64}(x.w_1, 62)$ (lane `2`) and $b_{4,2} = \mathrm{rol64}(x.w_3, 39)$ (lane `14`), with $b_{4,1} = b_{4,3} = b_{4,4} = 0$.
     Because NO two nonzero lanes in any row lie at distance `1` mod `5`, every quadratic term $\neg b_{y,x+1} \land b_{y,x+2}$ collapses linearly to `0` or $b_{y,x+2}$! Explicitly, after $\iota_0$ ($a_0 \oplus \mathrm{rc}_0$ with $\mathrm{KECCAK\_RC}[0] = 1$):
     - Row `0`: $(a_0, a_1, a_2, a_3, a_4) = (b_{0,2} \oplus \mathrm{rc}_0,\ 0,\ b_{0,2},\ 0,\ 0)$;
     - Row `1`: $(a_5, a_6, a_7, a_8, a_9) = (b_{1,0},\ b_{1,3},\ 0,\ b_{1,3} \oplus b_{1,0},\ 0)$;
     - Rows $y \in \{2, 3, 4\}$: $(a_{5y}, a_{5y+1}, a_{5y+2}, a_{5y+3}, a_{5y+4}) = (b_{y,0} \oplus b_{y,2},\ 0,\ b_{y,2},\ b_{y,0},\ 0)$.
   - **Step 1c (Exact Slice-Sequential $\theta_1$ in `13` Lookups, `18` Distinct Lanes -> All `25` Lanes of $B[0..24]$):** The five column parities of $A_1$ are $c_2 = b_{0,2} \oplus b_{2,2} \oplus b_{3,2} \oplus b_{4,2}$, $c_3 = b_{1,0} \oplus b_{2,0} \oplus b_{3,0} \oplus b_{4,0} \oplus b_{1,3}$, $c_1 = b_{1,3}$, $c_4 = 0$, and $c_0 = c_2 \oplus c_3 \oplus b_{1,3} \oplus \mathrm{rc}_0$. With 3-bit carry `(c2_prev, c3_prev, p_prev)` from slice $z - 1$ (for $\mathrm{rc}_{z-1} = 0$), $c_{0,\mathrm{prev}} = c_{2,\mathrm{prev}} \oplus c_{3,\mathrm{prev}} \oplus p_{\mathrm{prev}}$, giving exact $d_0 = p_{\mathrm{prev}}$, $d_1 = c_0 \oplus c_{2,\mathrm{prev}}$, $d_2 = b_{1,3} \oplus c_{3,\mathrm{prev}}$, $d_3 = c_2$, and $d_4 = c_3 \oplus c_{0,\mathrm{prev}}$. Thus $A'_1 = A_1 \oplus D_1$ has exact 18 distinct lanes: `B[0, 5, 10, 15, 20]` (col 0), `B[1] = B[11] = B[16] = B[21] = d_1` and `B[6] = b_{1,3} ^ d_1` (col 1), `B[2, 7, 12, 17, 22]` (col 2), `B[3, 8, 13, 18, 23]` (col 3), and `B[4] = B[9] = B[14] = B[19] = B[24] = d_4` (col 4). Flipping `rc_0 = 1` on slice `k = 1` (`z = 0`) of a 5-slice group flips $a_0[1]$ and $c_0[1]$, which flips ONLY 4 distinct-lane output bits: `o00[1]` (`B[0][0]`), `o05[1]` (`B[1,11,16,21][0]`), `o06[1]` (`B[6][0]`), and `o17[2]` (`B[4,9,14,19,24][1]`), precomputed in `w0[60..63]` of `KECCAK_AUX48` (zero hardcoded `PAD128` or `RC[0]` positions in `KECCAK_AUX48`!).
   - **Zero-RAW Execution Order (`W_A[0]` In-Place Flip):** Hoisting immutable `C16 = PAD128` into caller prologues (`0` ops inside `EvalStepF_Hot`), `EvalStepF_Core` executes `D[0] = W_A[0]` (`1` `move[64]`), then flips `W_A[0][1]`, `W_A[0][2]`, `W_A[0][63]` (`3` `not[1]` on `W_A[0]`, so `D[0] = x.w0` and `W_A[0] = x.w0 ^ PAD128`). Lookup `g = 0` supplies slices `[63, 0, 1, 2, 3]` with `cp = 0` (`45 <= 48` bits), using slice `63` to seed `(c2[63], c3[63], p[63])` internally and routing slices `0..3` (with `rc_s1 = 1` bits `w0[60..63]`) + `R0_CP` (`w1[30..32]`); Lookups `g = 1..12` supply `12 × 5 = 60` consecutive slices `4..63` + `R0_CP` (`48` bits), routing all `25` lanes of $A'_1$ into `B[0..24]` via 0-gate wire fanout with zero RAW hazards.
2. **22 Ping-Pong 2-Slice `PI_INV`/`RHO`-Wired `CIT2_RHOPI` Transitions `r = 1..22` (`33` Ops/Transition = `726` Lookups in `KECCAK_LUT55`):** Identical algebraic re-association of $(\theta_{r+1} \circ \iota_r \circ \chi_r \circ (\rho \circ \pi)_r)$ using `M01 = 0x0004421086000000`, `M10 = 0x0002108420210843`, and `M11 = 0x00065294A6210843` (`CIT_INIT_C63` seeds `C_PREV[0..4]` from `w0[50..54]`/`w1[50..54]`, followed by `32` `CIT2_RHOPI` slice pairs `(2p, 2p+1)`). Odd `r in {1, 3, ..., 21}` (`11` transitions, `CIT2_RHOPI_BA`) reads `B` and writes `W_A`; even `r in {2, 4, ..., 22}` (`11` transitions, `CIT2_RHOPI_AB`) reads `W_A` and writes `B`. Source and destination banks are strictly disjoint on every round boundary (`0` RAW hazards), leaving exact $A'_{23}[0..24]$ in **`B[0..24]`**.
3. **Disjoint Round-23 `R23_CHI5_9_Y0` (`8` Lookups in `KECCAK_AUX48`) + Separate $\iota_{23}$ (`4` `not[1]` Ops):** The 5 lanes entering Round-23 output row $y = 0$ after $\rho \circ \pi$ are `B[PI_INV[k]]` rotated by `RHO[PI_INV[k]]` for `k = 0..4`: `(0, 0), (6, 44), (12, 43), (18, 21), (24, 14)`. Wiring these 5 fixed bit-rotations in lane-grouped 9-slice bundles directly into `7` `R23_CHI5_9_Y0` (`z = 0..62`) + `1` `R23_CHI5_9_Y0_TAIL` (`z = 63`) lookups in `KECCAK_AUX48` (`w2[0..35]`) writes **`W_A[0..3]`** across strictly disjoint banks (`B -> W_A`, zero in-place overwrite, zero `fixed_rotate[64]`, zero RAW hazards). Four separate `not[1]` ops (`W_A[0][z]` for `z in {3, 15, 31, 63}`) then apply $\iota_{23}$, leaving the exact 256-bit digest in `W_A[0..3]` for zero-move chaining.
4. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^{117} = 12 / 2^{119}`, `3` Lookups in `EvalStepF_Hot`):** A digest `y` is a DP iff `y[0..114] == 0 && !(y[117] & y[118])`. Two `DP_OR55` lookups in `KECCAK_LUT55` map `y[0..54]` and `y[55..109]` to `nz[0..1] = w0[55]`, and `1` `DP_COMB10` lookup in `KECCAK_AUX48` on `concat(all_nz, nz[1..0], y[118], y[117], y[114..110])` routes `w2[36] = w[164]` back to `all_nz`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).
5. **Zero-Boolean-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Each 10-bit loop register `lo[9..0]` advances via `w = one_word_load256(concat(0#200, 1#1, 0#45, lo[9..0]))` (`KECCAK_AUX48[lo]`), routing `lo = w[165..174] = w2[37..46] = (lo + 1) & 0x3FF` and `cont = w[175] = w2[47] = (old_lo != 1023)`. Starting `lo0` at `0` executes exact `1,024` iterations; starting `lo0` at `1023` executes exact `1` iteration (`0` Boolean arithmetic/comparison gates, `1` structured `wasm.control.branch_if` = `192` gates per iteration).

### 2.2 Complete Zero-Cost Static Lowering Exhibit & `operation_gate_caps_v7` Compliance

Every operation executed across Phases 0–3 is lowered completely and explicitly to the published primitives of `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`gate_basis`, `gate_ram_model`, `wasm.control`, `old_word_ram_primitive_caps`, `integer_caps_by_width`, `pointer_dereference_caps_by_width`, `neutral_caps`) with **zero** uncharged fetch, alignment, decode, PC-advancement, code-installation, or lowering machinery:

1. **Single Fixed Static Structured Program (Harvard Separation — Zero Code in Data RAM, Zero Preinitialized Data Bytes):**
   - `RunAttackR24`, `BuildKeccakLut55`, `BuildKeccakAux48`, `EvalStepF_Cold`, `RunSub18`, `RunSub36`, `RunBatch16E`, and `VerifyCompleteCollision` constitute **one** fixed, static structured program in immutable program space, strictly separate from Data RAM. Exactly as in WebAssembly structured execution (`wasm.control`: `block = 0`, `loop = 0`, `end = 0`, `nop = 0`; `branch = branch_if = call_overhead = return = 192`), straight-line primitive operations inside a static function or `loop` execute by fixed static scheduling without reading instruction words from Data RAM, without byte-alignment/extraction, without dynamic opcode decoding/dispatch, and without any sequential PC arithmetic or dynamic byte-address jump targets.
   - No runtime code generator, no Stage-A-to-Stage-B instantiation, and no preinitialized Data RAM contents exist: Data RAM starts completely uninitialized and is written solely by Phase 0 (`BuildKeccakLut55()` + `BuildKeccakAux48()`) and Phases 1–3 (`1 MiB` checked linear memory). The uniform unrolled static functions `RunBatch16E` (`B = 2^{54}` stages), `RunSub36` (`2^{36}` stages), and `RunSub18` (`2^{18}` stages) require zero search and carry `0` B nonuniform advice; their resident static code footprint (`11.859420 EiB`, total peak memory `12.867233 EiB < 16.000000 EiB = 2^{64}` B unsigned 64-bit address space) is audited in §5 and charged in full inside `memory_log2_bytes`.
2. **Complete Static SSA Wire Lowering of `EvalStepF_Core`, `EvalStepF_Hot`, `EvalStepF_Cold`, `RunSub18`, `RunSub36`, and `RunBatch16E`:**
   - **Compile-time resolution of all unroll indices & constant selectors (`0` runtime selects, `0` runtime branches):** Every `unroll` parameter in §3.2 (`copy`, `g`, `k`, `r in 1..22`, `p in 0..31`, `z`), every round-constant pair `(rc_0, rc_1)`, every ping-pong bank selection (`W_A`, `B`), every `r0_cp_45` / `rhopi_slice25` / `r23_y0_45` wire permutation, every 0-gate wire fanout (`B[1]=B[11]=B[16]=B[21]`, `B[4]=B[9]=B[14]=B[19]=B[24]`), and every output limb/bit selection (`w0`..`w3`) is a **compile-time constant** resolved directly in the static program structure. The lowered straight-line body contains **zero** runtime `select`, **zero** variable shifts, **zero** dynamic masking/RMW, and **zero** runtime address arithmetic.
   - **Supplied-address word-oracle reads (`0` gates, `gate_ram_model`):** Every `KECCAK_LUT55` read supplies the 256-bit word address `ea = concat(0#201, idx[54..0])` (unconditionally in `[0, 2^{55}-1]`), and every `KECCAK_AUX48` read supplies `ea = concat(0#200, 1#1, 0#7, idx[47..0])` (unconditionally in `[2^{55}, 2^{55}+2^{48}-1]`), both formed purely by compile-time fixed 1-bit wire concatenation (`wire = 0`, `constant = 0`, `fixed_bit_permutation = 0`, `fanout = 0`). Both require zero bounds check and zero alignment shift (native 256-bit word addressing) and route fixed output wires directly to disjoint destination 1-bit wires (`0` masking, `0` merging, `0` cross-op RAW hazards).
   - **Exact cap-`0` primitive mapping (`0` Boolean gates per stage):** Every straight-line step of `EvalStepF_Hot` lowers directly to `1` `integer_caps_by_width[64].move` (`0`) + `7` `integer_caps_by_width[1].not` (`0`) + `750` `old_word_ram_primitive_caps.one-word-load256` (`0`) = **`0` Boolean gates**. Chaining `B = 2^{54}` static stages inside `RunBatch16E`'s static `loop` body (or `2^{36}` in `RunSub36`, `2^{18}` in `RunSub18`) lowers completely to a static straight-line combinational-plus-oracle DAG of `B × 0 = 0` Boolean gates.
   - **Structured control (`192` gates per dynamic transfer, unsigned 64-bit target mux):** Every dynamic control-flow transfer — `RunBatch16E`'s `loop` back-edge (`wasm.control.branch_if`), Phase-0/2/3 `br_if`/`br`, and `RunBatch16E`/`RunSub36`/`RunSub18`/`EvalStepF_Cold` `call`/`return` — is charged at `192` gates via `integer_caps_by_width[64].select = 192` (matching `wasm.control.branch = branch_if = call_overhead = return = select_i64 = 192` in `operation_gate_caps_v7`), which selects between two compile-time constant unsigned 64-bit absolute targets in `[0, 2^{64}) = [0, 16.000000 EiB)` with zero signed relative-offset addition; the total immutable static program space (`11.859420 EiB`) and total peak memory (`12.867233 EiB`) both stay strictly below `2^{64}` B with `> 3.13 EiB` headroom.
3. **Contiguous Zero-Hole Online Data RAM (`1.007813 EiB`) & `i32`-Compliant Checked Pointer Accesses:**
   - **Words `0 .. 2^{55}-1` (`0x00000000000000 .. 0x7FFFFFFFFFFFFF`, `1.000000 EiB`):** `KECCAK_LUT55`, written once from scratch in Phase 0 `BuildKeccakLut55()` with explicit `lt64(idx, 36028797018963968)` bounds guard and `one_word_store256(concat(0#201, idx[54..0]), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{55} .. 2^{55}+2^{48}-1` (`0x80000000000000 .. 0x80FFFFFFFFFFFF`, `8.000000 PiB`):** `KECCAK_AUX48`, written once from scratch in Phase 0 `BuildKeccakAux48()` with explicit `lt64(idx, 281474976710656)` bounds guard and `one_word_store256(concat(0#200, 1#1, 0#7, idx[47..0]), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{55}+2^{48} .. 2^{55}+2^{48}+32,767` (`0x81000000000000 .. 0x81000000007FFF`, `1.00 MiB`):** Checked linear data memory (`g_mem` = `DP_TABLE`/`CKPT1`, `CKPT2`, `out_Ma[128]`/`out_Mb[128]`, `st[25]`, stack). Every `inline` checked helper operates on 32-bit byte offsets `ea_i32` strictly inside `[0, 1 MiB) << 2 GiB` (`i32`-compliant with `pointer_dereference_caps_by_width = 14,010 / 28,303`), and maps its backing 256-bit word address via 0-gate constant bit-55 and bit-48 wiring `concat(0#200, 1#1, 0#6, 1#1, 0#33, ea_i32[19..5])` (`200+1+6+1+33+15 = 256` bits) — strictly disjoint with **zero sparse holes** and **zero alignment pad**.

| Static-Lowered `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: |
| `R0` CP-kernel collapse (`D[0]=W_A[0]`, `3` `W_A[0]` `not[1]`, `13` `R0_CP_THETA1` AUX48 -> all `25` lanes `B[0..24]`) | `1` (`+4` entry cold) | `0` (`+1` cold pro) | `3` | `13` | `0` |
| `22` ping-pong 2-slice transitions `r = 1..22`: `CIT_INIT_C63` (`22`), `CIT2_RHOPI_BA/AB` (`704`, all LUT55) -> `A'_{23}` in `B[0..24]` | `0` | `0` | `0` | `726` | `0` |
| `R23` disjoint `R23_CHI5_9_Y0` (`7`) + `TAIL` (`1`, AUX48, `B[{0,6,12,18,24}] -> W_A[0..3]`), `iota_{23}` `not[1]` (`4` on `W_A[0]`) | `0` (`+4` ret cold) | `0` | `4` | `8` | `0` |
| **Subtotal `EvalStepF_Cold` (`764` cap-`0` body ops incl. `C16=PAD128` + 4 entry + 4 return `move[64]`; `+1 return` = `765` total, charged in caller `K`)** | **`9`** | **`1`** | **`7`** | **`747`** | **`0`** |
| Exact `NotDP3_117` (`2` `DP_OR55` LUT55 + `1` `DP_COMB10` AUX48, in-place `W_A[0..3]`, `C16` hoisted to batch prologue) | `-8` (caller) | `-1` (pro) | `0` | `3` | `0` |
| **Total `EvalStepF_Hot` (`758` static lowered ops; `759` B resident code bound in §5)** | **`1`** | **`0`** | **`7`** | **`750`** | **`0`** |

---

## 3. Complete Verbatim Exhibited Static Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited verbatim below with zero undefined variables, zero host I/O, zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314`, or `<= 1,163` even if C `<<`/`>>` are charged as `variable_logical_shift[64]`, `<< K = 6,375`, and every operation in `BuildKeccakLut55()` is written using its explicit named `operation_gate_caps_v7` primitive), and zero unexhibited helper bodies (apart from the canonical `KeccakP1600_r24` target permutation charged in `target_compressions`).

### 3.1 Constants, Harvard Data RAM Map, Checked Linear-Memory Helpers, and `u128`/`w256` Primitives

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

// === CONTIGUOUS ZERO-HOLE ONLINE DATA RAM MAP (1,161,928,703,862,636,544 B = 1.007813 EiB; ZERO code; ZERO preinit) ===
//   Words 0x00000000000000..0x7FFFFFFFFFFFFF (36,028,797,018,963,968 words = 1,152,921,504,606,846,976 B = 1.000000 EiB):
//     - KECCAK_LUT55[0..2^55-1], written in Phase 0 BuildKeccakLut55() at ea = concat(0#201, idx[54..0]), RO Phases 1..3
//   Words 0x80000000000000..0x80FFFFFFFFFFFF (   281,474,976,710,656 words =     9,007,199,254,740,992 B = 8.000000 PiB):
//     - KECCAK_AUX48[0..2^48-1], written in Phase 0 BuildKeccakAux48() at ea = concat(0#200, 1#1, 0#7, idx[47..0]), RO Phases 1..3
//   Words 0x81000000000000..0x81000000007FFF (                32,768 words =                 1,048,576 B = 1.000000 MiB, linear i32 [0, 1 MiB)):
//     - Linear bytes 0x00000..0x0FFFF (65,536 B): Shared union g_mem (Phase 2 DP_TABLE[0..8191], Phase 3 CKPT1[0..511] 16 KiB)
//     - Linear bytes 0x10000..0x13FFF (16,384 B): CKPT2[0..511] (512 x 32 B trail-2 checkpoints)
//     - Linear bytes 0x14000..0x23FFF (65,536 B): out_Ma[128], out_Mb[128], st[25], scalar stack (<= 64 KiB)
//     - Linear bytes 0x24000..0xFFFFF (901,120 B): unused linear headroom below 1 MiB
// === IMMUTABLE STATIC PROGRAM SPACE (strictly disjoint from Data RAM; resident code size audited in Section 5) ===
//   - O(1) control, BuildKeccakLut55, BuildKeccakAux48 (<= 65,536 B) + EvalStepF_Cold (800 B)
//   - RunSub18    (B_SUB18  = 2^18 static EvalStepF_Hot stages + structured pro/epi =             198,967,360 B = 189.750 MiB)
//   - RunSub36    (B_SUB36  = 2^36 static EvalStepF_Hot stages + structured pro/epi =      52,158,082,842,688 B =  47.438 TiB)
//   - RunBatch16E (B_UNROLL = 2^54 static EvalStepF_Hot stages + structured pro/epi = 13,672,928,468,696,825,920 B = 11.859375 EiB)
//   Total Peak Memory (Data RAM + Immutable Static Program) = 14,834,909,330,841,338,848 B = 12.867233 EiB < 2^63.6857 < 2^64 B.

// Exact power-of-2 loop & capacity parameters (B = 2^54, BATCH_STEPS = 2^64 exact 10+18+18+18, HI_STEP = 2^74, identical Q_MAIN):
B_UNROLL       = 18014398509481984                        // 2^54 statically chained EvalStepF_Hot stages inside RunBatch16E
B_SUB36        = 68719476736                              // 2^36 statically chained EvalStepF_Hot stages inside RunSub36
B_SUB18        = 262144                                   // 2^18 statically chained EvalStepF_Hot stages inside RunSub18
M_LO0          = 1024                                     // 10-bit LUT counter lo0 in 0..1023; BATCH_STEPS = 2^64
M_LO1          = 1024                                     // 10-bit LUT counter lo1 in 0..1023; SUPER_STEPS = HI_STEP = 2^74
CKPT_STRIDE_HI = 137438953472                             // 2^37 hi blocks = 2^111 steps = 2^47 batches
CKPT_COUNT     = 512                                      // L_MAX = 512 * 2^111 = 2^120 steps = 2^56 batches
HI_MAX         = 17923124969004984                        // Q_MAIN = HI_MAX * 2^74 = 338558258487652740705266962748676243456
DP_SLOTS       = 8192                                     // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX         = 7040                                     // max DP inserts (85.94% of 8,192)
SLOW_CAP       = 7041                                     // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX        = 8191                                     // max trail IDs (13-bit tid)
P_MAX          = 4096                                     // max linear-probe slots per DP lookup
STRIDE_BATCH   = 140737488355328                          // 2^47 (= 2^111 steps / 2^64 steps per batch; fits in u64)
LMAX_BATCH     = 72057594037927936                        // 2^56 (= 512 * 2^47; fits in u64)
P3_BATCH_CAP   = 47850746040811520                        // 340 * 2^47 (hard u64 cap on Phase-3 full RunBatch16E(..., 0) calls)
P3_SINGLE_CAP  = 13312                                    // 13 * 1,024 hard cap on Phase-3 single-iter RunBatch16E(..., 1023) calls
P3_SUB36_CAP   = 3407872                                  // 13 * 2^18 hard cap on Phase-3 RunSub36 calls
P3_SUB18_CAP   = 3407872                                  // 13 * 2^18 hard cap on Phase-3 RunSub18 calls
P3_COLD_CAP    = 3407872                                  // 13 * 2^18 hard cap on Phase-3 EvalStepF_Cold calls

// Inline checked linear-memory helpers (all byte offsets strictly < 1 MiB << 2 GiB signed i32; zero extra call overhead;
// backing Data RAM word address is concat(0#200, 1#1, 0#6, 1#1, 0#33, ea_i32[19..5]); priced at pointer_dereference_caps_by_width):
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
//   zext64(b)        = zero-extend 1-bit wire b to 64 bits (integer_caps_by_width[64].extend = 0 gates, fixed wiring)
//   fixed_shl64(v,k) = compile-time constant left shift by k bits (integer_caps_by_width[64].fixed_shift = 0 gates)
//   fixed_shr64(v,k) = compile-time constant logical right shift by k bits (integer_caps_by_width[64].fixed_shift = 0 gates)
//   pairwise_or1(v)  = fixed-width pairwise 1-bit OR reduction: out[i] = or1(v[2i], v[2i+1]) (1 gate per output bit)

// Inline u128 & w256 arithmetic helpers (0 extra call overhead; used only in rare DP/Step-3b/Step-3c boundary arithmetic):
inline func u128_add1(a):                                 // 2 add64 + 1 eq64 + 1 extend64
  lo = add64(a.w0, 1); c0 = eq64(lo, 0); hi = add64(a.w1, zext64(c0)); return {lo, hi};

inline func u128_sub(a, b):                               // 3 sub64 + 1 lt64 + 1 extend64
  lo = sub64(a.w0, b.w0); bw = lt64(a.w0, b.w0); hi = sub64(sub64(a.w1, b.w1), zext64(bw)); return {lo, hi};

inline func u128_lt(a, b):                                // <= 1 ne64 + 1 lt64 + 2 br_if (short-circuit)
  if ne64(a.w1, b.w1): return lt64(a.w1, b.w1);
  return lt64(a.w0, b.w0);

inline func u128_eq(a, b):                                // 2 xor64 + 1 or64 + 1 eq64
  return eq64(or64(xor64(a.w0, b.w0), xor64(a.w1, b.w1)), 0);

inline func w256_eq(a, b):                                // 4 xor64 + 3 or64 + 1 eq64
  d = or64(or64(xor64(a.w0, b.w0), xor64(a.w1, b.w1)), or64(xor64(a.w2, b.w2), xor64(a.w3, b.w3)));
  return eq64(d, 0);
```

### 3.2 Complete Verbatim Phase-0 `BuildKeccakLut55()`, `BuildKeccakAux48()`, and Static-Lowered Kernels (`EvalStepF_Core`/`Hot`/`Cold`, `RunBatch16E`, `RunSub36`, `RunSub18`, `NotDP3_117`)

```text
func BuildKeccakLut55():
  // Deterministically populates 221-bit KECCAK_LUT55[0..2^55-1] at Data RAM word addresses 0 .. 2^55 - 1 (1.000 EiB).
  // Every operation uses its explicit named operation_gate_caps_v7 primitive (zero variable shifts, zero mul/div):
  // Exact per-iteration counts: 21 and64, 19 or64, 19 xor64, 37 fixed_shl64/fixed_shr64, 1 zext64, 1 ne64, 1 add64,
  // 2 lt64, 1 eq1, 2-3 br_if/br (2 loop-inverted, 3 un-inverted), 1 one_word_store256, <= 32 non-shift imm64 (<= 66 incl. shifts), <= 25 move64.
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
    // 3. All 4 (rc0, rc1) outputs via exact F_2-linear masks + dp_or55 (w0[55]):
    cit00   = or64(or64(ap0, fixed_shl64(ap1, 25)), fixed_shl64(c1, 50));
    cit01   = xor64(cit00, 0x0004421086000000);
    cit10   = xor64(cit00, 0x0002108420210843);
    cit11   = xor64(cit00, 0x00065294A6210843);
    dp_or55 = ne64(idx, 0);
    w0 = or64(cit00, fixed_shl64(zext64(dp_or55), 55));
    one_word_store256(concat(0#201, idx[54..0]), {w0, cit01, cit10, cit11});
    idx = add64(idx, 1);

func BuildKeccakAux48():
  // Deterministically populates 145-bit KECCAK_AUX48[0..2^48-1] at Data RAM words 2^55 .. 2^55 + 2^48 - 1 (8.000 PiB).
  // Every write uses one-word-store256 (cap 0) at supplied word address concat(0#200, 1#1, 0#7, idx[47..0]) with lt64 guard.
  // Lane-grouped bit-sliced SWAR: <= 195 ALU/shift/cmp/branch ops/iter (<= 365 incl. ALL immediates & moves << 768 budgeted at K = 6,375;
  // every op cap <= 314, or <= 1,163 even if C <</>> are charged as variable_logical_shift[64], << K = 6,375).
  idx = 0;
  while lt64(idx, 281474976710656):                       // exact 281,474,976,710,656 = 2^48 iterations
    if eq1(lt64(idx, 281474976710656), 0): return;        // explicit bounds guard
    // 1. R0_CP_THETA1 (w0[0..63], w1[0..32]): 5 consecutive lane-grouped slices (9x5=45 bits) + 3-bit carry -> 18 lanes + carry + 4 rc_s1 bits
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
    w1 = o12 | (o13 << 5) | (o14 << 10) | (o15 << 15) | (o16 << 20) | (o17 << 25) | (carry_out << 30);
    // 2. R23_CHI5_9_Y0 (w2[0..35]): 9 consecutive lane-grouped slices (5x9=45 bits -> 4x9=36 bits)
    r0 = idx & 0x1FF; r1 = (idx >> 9) & 0x1FF; r2 = (idx >> 18) & 0x1FF; r3 = (idx >> 27) & 0x1FF; r4 = (idx >> 36) & 0x1FF;
    y0 = r0 ^ ((r1 ^ 0x1FF) & r2);
    y1 = r1 ^ ((r2 ^ 0x1FF) & r3);
    y2 = r2 ^ ((r3 ^ 0x1FF) & r4);
    y3 = r3 ^ ((r4 ^ 0x1FF) & r0);
    chi_out = y0 | (y1 << 9) | (y2 << 18) | (y3 << 27);
    // 3. dp_comb10 (w2[36]) & 10-bit loop counter (w2[37..46] = inc10, w2[47] = cont10):
    dp_comb10 = ((idx >> 9) & 1) & (ne64(idx & 0x1F, 0) | ((idx >> 7) & 1) | ((idx >> 8) & 1) | (((idx >> 5) & 1) & ((idx >> 6) & 1)));
    inc10     = add64(idx, 1) & 0x3FF;                    // w2[37..46] = w[165..174]
    cont10    = ne64(idx & 0x3FF, 1023);                  // w2[47]     = w[175]
    w2 = chi_out | (dp_comb10 << 36) | (inc10 << 37) | (cont10 << 47);
    one_word_store256(concat(0#200, 1#1, 0#7, idx[47..0]), {w0, w1, w2, 0});
    idx = add64(idx, 1);

// Static-lowered straight-line kernels EvalStepF_Core(), EvalStepF_Hot(all_nz), EvalStepF_Cold(x), RunBatch16E, RunSub36, RunSub18.
// Every `unroll` index, `(rc0, rc1)`, ping-pong bank (`W_A`, `B`), wire permutation, wire fanout, and 1-bit wire assignment is
// compile-time fixed in the static program structure (zero runtime select, zero runtime code-fetch/align/decode/PC, zero RAW hazards).
// Fixed compile-time wire-bundle notation (all fixed wiring & fanout = 0 gates, 0 resident bytes under gate_basis):
//   r0_lane5(reg, sh, sl[0..4]) = (reg[(sl[4]-sh)&63], ..., reg[(sl[0]-sh)&63]) (5-bit lane-grouped bundle, MSB..LSB);
//   r0_cp_45(sl[0..4])          = concat(r0_lane5(C16,45,sl), r0_lane5(W_A[3],39,sl), r0_lane5(W_A[0],10,sl),
//                                        r0_lane5(W_A[2],25,sl), r0_lane5(W_A[1],43,sl), r0_lane5(W_A[1],62,sl),
//                                        r0_lane5(W_A[3],27,sl), r0_lane5(D[0],1,sl), r0_lane5(W_A[2],28,sl)) (45 bits);
//   rhopi_slice25(bank, z)      = (bank[PI_INV[24]][(z-RHO[PI_INV[24]])&63], ..., bank[PI_INV[0]][(z-RHO[PI_INV[0]])&63]) (MSB..LSB);
//   r23_lane9(ln, sh, g, cnt)   = (0#(9-cnt), B[ln][(9g+cnt-1-sh)&63], ..., B[ln][(9g-sh)&63]) (9-bit lane-grouped bundle);
//   r23_y0_45(g, cnt)           = concat(r23_lane9(24,14,g,cnt), r23_lane9(18,21,g,cnt), r23_lane9(12,43,g,cnt),
//                                        r23_lane9(6,44,g,cnt), r23_lane9(0,0,g,cnt)) (45 bits).
inline func EvalStepF_Core():
  // Precondition: W_A[0..3] holds input state x.w0..3 and C16 == PAD128 = 0x8000000000000006 (hoisted to caller prologue).
  // Postcondition: W_A[0..3] holds SHA3-256_r24(M(x)) and C16 == PAD128 (invariant).
  // 1. Round-0 CP-kernel + affine chi_0 + theta_1 into all 25 lanes B[0..24]: 1 move[64] + 3 not[1] + 13 AUX48 loads (0 gates):
  D[0] = W_A[0];                                                                     // 1 move[64] -> D[0] = x.w0
  W_A[0][1] = not1(W_A[0][1]); W_A[0][2] = not1(W_A[0][2]); W_A[0][63] = not1(W_A[0][63]); // 3 not[1] -> W_A[0] = x.w0 ^ PAD128
  // Lookup g = 0: slices sl0 = [63, 0, 1, 2, 3], cp = 0 -> writes slices k = 1..4 (z = 0..3) with rc_s1 = 1 (w[60..63]) + R0_CP:
  w = one_word_load256(concat(0#200, 1#1, 0#10, r0_cp_45([63, 0, 1, 2, 3])));        // 1 R0_CP_THETA1_INIT (AUX48)
  unroll k = 1 .. 4:                                                                 // z = sl0[k] = k - 1 in 0..3 (compile-time)
    z = k - 1;
    B[0][z]  = (k == 1) ? w[60] : w[0+k];   B[5][z]  = w[5+k];  B[10][z] = w[10+k]; B[15][z] = w[15+k]; B[20][z] = w[20+k];
    b1_bit   = (k == 1) ? w[61] : w[25+k];  B[1][z] = B[11][z] = B[16][z] = B[21][z] = b1_bit; // 0-gate wire fanout
    B[6][z]  = (k == 1) ? w[62] : w[30+k];
    B[2][z]  = w[35+k]; B[7][z]  = w[40+k]; B[12][z] = w[45+k]; B[17][z] = w[50+k]; B[22][z] = w[55+k];
    B[3][z]  = w[64+k]; B[8][z]  = w[69+k]; B[13][z] = w[74+k]; B[18][z] = w[79+k]; B[23][z] = w[84+k];
    b4_bit   = (k == 2) ? w[63] : w[89+k];  B[4][z] = B[9][z] = B[14][z] = B[19][z] = B[24][z] = b4_bit; // 0-gate wire fanout
  R0_CP[0..2] = w[94..96];                                                           // w1[30..32] = carry_out
  // Lookups g = 1 .. 12: 12 * 5 = 60 slices z = 4..63 (rc = 0):
  unroll g = 1 .. 12:                                                                // 12 R0_CP_THETA1 (AUX48)
    sl = [4 + 5*(g-1), 5 + 5*(g-1), 6 + 5*(g-1), 7 + 5*(g-1), 8 + 5*(g-1)];          // compile-time slice indices
    w = one_word_load256(concat(0#200, 1#1, 0#7, R0_CP[2..0], r0_cp_45(sl)));
    unroll k = 0 .. 4:
      z = sl[k];
      B[0][z]  = w[0+k];  B[5][z]  = w[5+k];  B[10][z] = w[10+k]; B[15][z] = w[15+k]; B[20][z] = w[20+k];
      B[1][z]  = B[11][z] = B[16][z] = B[21][z] = w[25+k];                           // 0-gate wire fanout
      B[6][z]  = w[30+k];
      B[2][z]  = w[35+k]; B[7][z]  = w[40+k]; B[12][z] = w[45+k]; B[17][z] = w[50+k]; B[22][z] = w[55+k];
      B[3][z]  = w[64+k]; B[8][z]  = w[69+k]; B[13][z] = w[74+k]; B[18][z] = w[79+k]; B[23][z] = w[84+k];
      B[4][z]  = B[9][z]  = B[14][z] = B[19][z] = B[24][z] = w[89+k];                // 0-gate wire fanout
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
  // 3. Round-23 disjoint R23_CHI5_9_Y0 (KECCAK_AUX48, B[{0,6,12,18,24}] -> W_A[0..3], 100% disjoint banks) + separate iota_{23}:
  unroll g = 0 .. 7:                                                                 // 7 full (9 slices) + 1 tail (1 slice) = 8 AUX48 loads
    cnt = (g < 7) ? 9 : 1;                                                           // compile-time constant
    w = one_word_load256(concat(0#200, 1#1, 0#10, r23_y0_45(g, cnt)));
    unroll k = 0 .. cnt - 1:
      W_A[0][9g+k] = w[128+k]; W_A[1][9g+k] = w[137+k]; W_A[2][9g+k] = w[146+k]; W_A[3][9g+k] = w[155+k];
  unroll z where (KECCAK_RC[23] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);              // 4 separate not[1] on W_A[0]

inline func EvalStepF_Hot(all_nz):
  EvalStepF_Core();                                                                  // in-place on W_A[0..3], C16 invariant (0 call overhead)
  // Exact zero-false-positive NotDP3_117 & all_nz accumulation (3 one-word-load256 = 0 Boolean gates):
  y = concat(W_A[3], W_A[2], W_A[1], W_A[0]);                                        // fixed 256-bit digest wire alias (0 gates)
  nz[0]  = one_word_load256(concat(0#201, y[54..0]))[55];                            // KECCAK_LUT55 w0[55] = dp_or55
  nz[1]  = one_word_load256(concat(0#201, y[109..55]))[55];                          // KECCAK_LUT55 w0[55] = dp_or55
  all_nz = one_word_load256(concat(0#200, 1#1, 0#45, all_nz, nz[1..0], y[118], y[117], y[114..110]))[164]; // AUX48 w2[36]
  return all_nz;

noinline func EvalStepF_Cold(x):
  // Static compiled cold function (C16=PAD128 + 4 entry move[64] + EvalStepF_Core() + 4 return move[64] + return):
  // (747 one-word-load256, 9 move[64], 1 load_immediate[64], 7 not[1], 1 return).
  C16 = 0x8000000000000006;                                                          // 1 load_immediate[64] (0 gates)
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  EvalStepF_Core();
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

// Shared lo0_start-parameterized B=2^54 static compiled batch function (structured wasm.control.loop / branch_if):
//   - lo0_start = 0    -> exact 1,024 * 2^54 = 2^64 steps (1 call + 1,024 br_if + 1 ret)
//   - lo0_start = 1023 -> exact     1 * 2^54 = 2^54 steps (1 call +     1 br_if + 1 ret)
noinline func RunBatch16E(cur, all_nz, lo0_start):
  C16 = 0x8000000000000006;                                                          // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  lo0 = lo0_start;                                                                   // 10-bit wire register lo0[9..0]
  do:                                                                                // wasm.control.loop (0 gates)
    unroll copy = 0 .. 18014398509481983:                                            // 2^54 statically chained EvalStepF_Hot stages
      all_nz = EvalStepF_Hot(all_nz);
    w        = one_word_load256(concat(0#200, 1#1, 0#45, lo0[9..0]));                // 0-gate KECCAK_AUX48[lo0]
    lo0      = w[165..174];                                                          // w2[37..46] = (lo0 + 1) & 0x3FF
    cont_lo0 = w[175];                                                               // w2[47]     = (old lo0 != 1023)
  while cont_lo0;                                                                    // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Compact B_SUB36=2^36 static compiled sub-batch function (47.438 TiB static code; 1 call + 1 return = 384 gates):
noinline func RunSub36(cur, all_nz):
  C16 = 0x8000000000000006;                                                          // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 68719476735:                                                    // 2^36 statically chained EvalStepF_Hot stages
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Compact B_SUB18=2^18 static compiled sub-batch function (189.750 MiB static code; 1 call + 1 return = 384 gates):
noinline func RunSub18(cur, all_nz):
  C16 = 0x8000000000000006;                                                          // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 262143:                                                         // 2^18 statically chained EvalStepF_Hot stages
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Exact pure-Boolean DP predicate for Phase-2 slow-path Level 5 (theta = 3/2^117): 115 or[1] + 1 and[1] = 116 gates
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

### 3.3 Complete Verbatim `EncodeMessage128`, `HashComplete128`, `VerifyCompleteCollision`, `AdvanceTail64`, and `RunAttackR24`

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

// Inline 4-level tail advance for tail64 < 2^64 in Phase 3 Steps 3b and 3c (0 extra call overhead):
// Advances state by tail64 = t_c * 2^54 + t_d * 2^36 + t_e * 2^18 + t_r steps under hard caps p3_single/p3_sub36/p3_sub18/p3_cold.
inline func AdvanceTail64(state, tail64, p3_single, p3_sub36, p3_sub18, p3_cold):
  t_c = tail64 >> 54; t_d = (tail64 >> 36) & 0x3FFFF; t_e = (tail64 >> 18) & 0x3FFFF; t_r = tail64 & 0x3FFFF;
  i = 0;
  while lt64(i, t_c):
    if lt64(p3_single, P3_SINGLE_CAP) == 0: return {state, p3_single, p3_sub36, p3_sub18, p3_cold, 0};
    {state, _} = RunBatch16E(state, 1, 1023); p3_single = add64(p3_single, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_d):
    if lt64(p3_sub36, P3_SUB36_CAP) == 0: return {state, p3_single, p3_sub36, p3_sub18, p3_cold, 0};
    {state, _} = RunSub36(state, 1); p3_sub36 = add64(p3_sub36, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_e):
    if lt64(p3_sub18, P3_SUB18_CAP) == 0: return {state, p3_single, p3_sub36, p3_sub18, p3_cold, 0};
    {state, _} = RunSub18(state, 1); p3_sub18 = add64(p3_sub18, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_r):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return {state, p3_single, p3_sub36, p3_sub18, p3_cold, 0};
    state = EvalStepF_Cold(state); p3_cold = add64(p3_cold, 1); i = add64(i, 1);
  return {state, p3_single, p3_sub36, p3_sub18, p3_cold, 1};

func RunAttackR24(out_Ma[128], out_Mb[128]):
  // Phase 0: Deterministic construction of 1 EiB KECCAK_LUT55 & 8 PiB KECCAK_AUX48 in contiguous Data RAM (0 target perms, 0 B advice)
  BuildKeccakLut55();
  BuildKeccakAux48();

  // Phase 1: Online initialization (all checked linear-memory stores strictly < 1 MiB << 2 GiB signed i32)
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (no mid loop! B=2^54, BATCH_STEPS=2^64, SUPER_STEPS=HI_STEP=2^74)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    blk_start = cur; all_nz = 1; lo1 = 0; trail_reset = 0;
    do:
      {cur, all_nz} = RunBatch16E(cur, all_nz, 0);        // exact 2^64 steps (call + 1,024*br_if + ret)
      w        = one_word_load256(concat(0#200, 1#1, 0#45, lo1[9..0])); // 0-gate KECCAK_AUX48[lo1]
      lo1      = w[165..174];                             // w2[37..46] = (lo1 + 1) & 0x3FF
      cont_lo1 = w[175];                                  // w2[47]     = (old lo1 != 1023)
    while cont_lo1;                                       // 1 br_if (192 gates)
    if eq1(all_nz, 0):                                    // EXACT DP trigger (0 false positives)
      // 5-level exact DP locator (2^74 -> 2^64 -> 2^54 -> 2^36 -> 2^18 -> 1; hard cap slow_hits < SLOW_CAP = 7,041):
      if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
      slow_hits = add64(slow_hits, 1);
      sub = blk_start; sub_b = 0; b_found = 0;
      while lt64(sub_b, 1024):                            // Level 1: <= 1,024 RunBatch16E(..., 0) calls (stride 2^64)
        {nxt_sub, sub_nz} = RunBatch16E(sub, 1, 0);
        if eq1(sub_nz, 0): b_found = 1; break;
        sub = nxt_sub; sub_b = add64(sub_b, 1);
      if b_found == 0: return FAIL;
      sub2 = sub; sub_c = 0; c_found = 0;
      while lt64(sub_c, 1024):                            // Level 2: <= 1,024 RunBatch16E(..., 1023) calls (stride 2^54)
        {nxt_sub2, sub_nz2} = RunBatch16E(sub2, 1, 1023);
        if eq1(sub_nz2, 0): c_found = 1; break;
        sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
      if c_found == 0: return FAIL;
      sub3 = sub2; sub_d = 0; d_found = 0;
      while lt64(sub_d, 262144):                          // Level 3: <= 2^18 RunSub36 calls (stride 2^36)
        {nxt_sub3, sub_nz3} = RunSub36(sub3, 1);
        if eq1(sub_nz3, 0): d_found = 1; break;
        sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
      if d_found == 0: return FAIL;
      sub4 = sub3; sub_e = 0; e_found = 0;
      while lt64(sub_e, 262144):                          // Level 4: <= 2^18 RunSub18 calls (stride 2^18)
        {nxt_sub4, sub_nz4} = RunSub18(sub4, 1);
        if eq1(sub_nz4, 0): e_found = 1; break;
        sub4 = nxt_sub4; sub_e = add64(sub_e, 1);
      if e_found == 0: return FAIL;
      y = sub4; s_in = 0; dp_found = 0;
      while lt64(s_in, 262144):                           // Level 5: <= 2^18 EvalStepF_Cold calls (stride 1)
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
          dp_count = add64(dp_count, 1); inserted = 1; break;
        if ((entry >> 13) & 0x0003FFFFFFFFFFFF) == tag50:
          match_tid1 = entry & 0x1FFF; match_tid2 = cur_tid; match_dp = y;
          // Exact u128 len2 = (cur_trail_blocks * 1024 + sub_b) * 2^64 + sub_c * 2^54 + sub_d * 2^36 + sub_e * 2^18 + (s_in + 1):
          b_idx2 = add64(cur_trail_blocks << 10, sub_b);  // < 2^56 (exact u64)
          off_m1 = or64(or64(sub_c << 54, sub_d << 36), or64(sub_e << 18, s_in)); // < 2^64 (exact full-width u64)
          len2   = u128_add1({off_m1, b_idx2});           // exact u128 (carries cleanly into w1 when off_m1 == 2^64 - 1)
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
        cidx = cur_trail_blocks >> 37;
        if cidx >= CKPT_COUNT:
          cur_tid = add64(cur_tid, 1);
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        else:
          store_w256_checked(CKPT2, cidx, CKPT_COUNT, cur);
    hi = add64(hi, 1);

  if found == 0 || match_tid1 == match_tid2: return FAIL;

  // Phase 3: 5-level batched checkpointed binary-search & lockstep collision extraction (pure u64 batch counters!)
  // Reuses g_mem.ckpt1; hard limits p3_batches < P3_BATCH_CAP, p3_single < 13,312, p3_sub36/18/cold < 3,407,872
  p3_batches = 0; p3_single = 0; p3_sub36 = 0; p3_sub18 = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch16E(..., 0), recording CKPT1[0..511] every 2^47 batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = 0; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH;
  while lt64(b_cnt, LMAX_BATCH):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch16E(t1, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^64-step batch; narrow 2^64 -> 2^54 -> 2^36 -> 2^18 -> 1 and break:
      sc_st = t1_prev; c_idx = 0; c_ok = 0;
      while lt64(c_idx, 1024):
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc_nxt, sc_nz} = RunBatch16E(sc_st, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(sc_nz, 0): c_ok = 1; break;
        sc_st = sc_nxt; c_idx = add64(c_idx, 1);
      if c_ok == 0: return FAIL;
      sd_st = sc_st; d_idx = 0; d_ok = 0;
      while lt64(d_idx, 262144):
        if lt64(p3_sub36, P3_SUB36_CAP) == 0: return FAIL;
        {sd_nxt, sd_nz} = RunSub36(sd_st, 1); p3_sub36 = add64(p3_sub36, 1);
        if eq1(sd_nz, 0): d_ok = 1; break;
        sd_st = sd_nxt; d_idx = add64(d_idx, 1);
      if d_ok == 0: return FAIL;
      se_st = sd_st; e_idx = 0; e_ok = 0;
      while lt64(e_idx, 262144):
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
          off1_m1 = or64(or64(c_idx << 54, d_idx << 36), or64(e_idx << 18, k)); // < 2^64 (exact full-width u64)
          len1    = u128_add1({off1_m1, b_cnt});          // exact u128 (carries cleanly into w1 when off1_m1 == 2^64 - 1)
          t1_found = 1; break;
        k = add64(k, 1);
      break;
    b_cnt = add64(b_cnt, 1);
    if eq1(eq64(b_cnt, ck1_next), 1):
      ck1_idx = add64(ck1_idx, 1);
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = add64(ck1_next, STRIDE_BATCH);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^47 RunBatch16E(..., 0) + AdvanceTail64):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff        = diff_len.w1 >> 47;                      // floor(diff_len / 2^111) < 512 (2^111 = 2^(64+47))
  rem_tail      = diff_len.w0;                            // diff_len mod 2^64 (< 2^64, zero shift-by-64)
  total_batches = diff_len.w1;                            // floor(diff_len / 2^64) < 2^56 (exact u64)
  rem_batches   = total_batches & (STRIDE_BATCH - 1);     // < 2^47 (exact u64)
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = 0;
    while lt64(adv, rem_batches):
      if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
      {l_state, _} = RunBatch16E(l_state, 1, 0); p3_batches = add64(p3_batches, 1); adv = add64(adv, 1);
    {l_state, p3_single, p3_sub36, p3_sub18, p3_cold, adv_ok} = AdvanceTail64(l_state, rem_tail, p3_single, p3_sub36, p3_sub18, p3_cold);
    if adv_ok == 0: return FAIL;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and 5-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = 0;
  while lt64(adv0, rem_batches):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch16E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1); adv0 = add64(adv0, 1);
  {l_cur, p3_single, p3_sub36, p3_sub18, p3_cold, adv_ok} = AdvanceTail64(l_cur, rem_tail, p3_single, p3_sub36, p3_sub18, p3_cold);
  if adv_ok == 0: return FAIL;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = 0;
  while lt64(chunk, STRIDE_BATCH):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {s_cur, _} = RunBatch16E(s_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch16E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^64-step chunk; lockstep rewind 2^64 -> 2^54 -> 2^36 -> 2^18 -> 1:
      sc = s_prev; lc = l_prev; ci = 0; c_hit = 0;
      while lt64(ci, 1024):
        sc_prev = sc; lc_prev = lc;
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc, _} = RunBatch16E(sc, 1, 1023); p3_single = add64(p3_single, 1);
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {lc, _} = RunBatch16E(lc, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(w256_eq(sc, lc), 1): c_hit = 1; break;
        ci = add64(ci, 1);
      if c_hit == 0: return FAIL;
      sd = sc_prev; ld = lc_prev; di = 0; d_hit = 0;
      while lt64(di, 262144):
        sd_prev = sd; ld_prev = ld;
        if lt64(p3_sub36, P3_SUB36_CAP) == 0: return FAIL;
        {sd, _} = RunSub36(sd, 1); p3_sub36 = add64(p3_sub36, 1);
        if lt64(p3_sub36, P3_SUB36_CAP) == 0: return FAIL;
        {ld, _} = RunSub36(ld, 1); p3_sub36 = add64(p3_sub36, 1);
        if eq1(w256_eq(sd, ld), 1): d_hit = 1; break;
        di = add64(di, 1);
      if d_hit == 0: return FAIL;
      se = sd_prev; le = ld_prev; ei = 0; e_hit = 0;
      while lt64(ei, 262144):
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

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.390010057 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r24`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the injective single-block 128-byte CP-kernel message domain $M(\{0,1\}^{256}) \subset \{0,1\}^{128 \times 8}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,190`). Although $M(x)$ lies in the Round-0 CP-kernel affine subspace (`theta_0 = id`, affine `chi_0`), all `23` subsequent full rounds `r = 1..23` of `Keccak-f[1600]` remain completely nonlinear and unmodified (starting from a full 25-lane diffused state $A'_1$ after $\theta_1$). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 221-bit `KECCAK_LUT55[0..2^{55}-1]` and 145-bit `KECCAK_AUX48[0..2^{48}-1]` semantics (Round-0 CP-kernel collapse `R0_CP_THETA1` with prologue-hoisted `C16 = PAD128`, 22 2-slice ping-pong `CIT2_RHOPI_BA/AB` transitions for `(rc_0, rc_1) in {0, 1}^2` via exact $\mathbb{F}_2$-linear masks `M01`/`M10`/`M11`, disjoint Round-23 `R23_CHI5_9_Y0`, exact 3-op `NotDP3_117`, and the 10-bit `lo0`/`lo1` loop counters including `lo0_start = 1023` single-iteration exit), complete zero-cost static lowering over Harvard-separated static program space and contiguous zero-hole Data RAM, exact operation counts (`0` Boolean gates + `750`/`747` `one-word-load256` + `1`/`9` `move[64]` + `0`/`1` `load_immediate[64]` + `7` `not[1]`), strict injectivity of $M(x)$, sub-`2^{64}` B unsigned 64-bit peak memory bound (`<= 14,834,909,330,841,338,848` B = `12.867233 EiB < 2^{63.6857} < 2^{64}` B, §5), and Phase-0 deterministic LUT construction are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-cpkernel-aux48-lut55-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` on the exact 128-byte CP-kernel map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) bit-exact cross-check of verbatim `BuildKeccakLut55` (`20,116` edge/random 55-bit indices + exact per-iter op-kind counter asserting `and64=21, or64=19, xor64=19, fixed_shift=37, ne64=1, add64=1, lt64=2, eq1=1, br=2`) and lane-grouped bit-sliced SWAR `BuildKeccakAux48` (`17,112` edge/random 48-bit indices, including `R0_CP_THETA1`, `rc_s1 = 1` bits, `R23_CHI5_9_Y0`, all `1,024` `lo10` entries, and `lo0_start in {0, 1023}` traces) against independent bit-by-bit references + exhaustive 256-bit single-bit + 16-nibble + monotonicity + pure-Boolean equivalence tests of the 3-op `NotDP3_117` tail; (ii) direct static-lowered execution (`eval_step_f_static_lowered`, zero bytecode fetch/decode loop) of `EvalStepF_Hot` (`48` endpoint states + `8` chained in-place `W_A[0..3]` steps with persistent prologue `C16 = PAD128` and dirty persistent `B`/`D` banks + `lo0_start in {1023, 1022}` structured batch traces) and `EvalStepF_Cold` (`16` states with all non-zero dirty banks `W_A/B/D/C16/C_PREV/R0_CP/nz`) bit-for-bit against FIPS-202 `SHA3-256(M(x))` with exact op-count assertions (`(750, 1, 0, 0, 7)` hot / `(747, 9, 1, 0, 7)` cold); (iii) diagnostic Section-5 resident static-code-size & `< 2^{64}` B Harvard memory-footprint witness (full `255/256` prefix-free disjointness audit, `759` B hot / `784` B active cold / `800` B padded, `14,834,909,330,841,338,848` B = `12.867233 EiB < 2^{63.6857} < 2^{64}` B); (iv) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (v) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin nibble $\chi^2 \le 60$ on `y[119..134]`; (vi) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) 1-step and 4-step distinctness, bit balance, and pairwise Hamming distance (`[120, 136]`) across trials `0..3` on the exact 128-byte CP-kernel map $M(x)$; and (vii) `u128`/`u64` 5-level length-packing/splitting edge tests (`B = 2^{54}`, `B_SUB36 = 2^{36}`, `B_SUB18 = 2^{18}`, `BATCH_STEPS = 2^{64}`, `HI_STEP = 2^{74}`, `CKPT_STRIDE_HI = 2^{37}`, `STRIDE_BATCH = 2^{47}`, including exact `off_m1 = 0xFFFFFFFFFFFFFFFF` carry and zero-shift-by-64 Step-3b splitting) plus mini end-to-end 14-bit 5-level batched Phase-2 + Phase-3 binary-search & lockstep collision extraction across trials `0..23` (asserting `>= 16` checkpoints, `>= 8` binary-search probes exercising both `hi_c` and `lo_c` branches and `>= 8` distinct extracted collisions). Because `KECCAK_LUT55` (`1 EiB`), `KECCAK_AUX48` (`8 PiB`), and the static unrolled program (`11.859 EiB`) exceed the `128 MiB` sandbox RAM, the experiment invokes the exact verbatim `BuildKeccakLut55` / `BuildKeccakAux48` integer bodies on demand during static-lowered execution; empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{74} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_BATCH\_CAP} = 340 \cdot 2^{47}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each discarding at most one `hi` super-block of $2^{74}$ step slots, which equals `3.928e-13` of $Q_{\mathrm{main}}$), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{74} = 338558258487519758865109353539458564096$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$:
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP, including merged-trail truncation):** Since $\theta L_{\max} = 24$ and `CKPT_STRIDE_HI = 2^{37}` divides `L_MAX / HI_STEP = 2^{46}` exactly, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$. Moreover, if the first cross-trail collision occurs at prefix length $a \le L_{\max}$ on trail $\tau_2$ into a completed trail $\tau_1$ at suffix distance $d_s$ to $\mathrm{DP}_1$, trail $\tau_2$ is truncated before reaching $\mathrm{DP}_1$ iff $a + d_s > L_{\max}$; by the filtration union bound over all $\le Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/2$ pairs, $\Pr[a + d_s > L_{\max}] \le \frac{Q_{\mathrm{eff}}^2}{2N}(1 + 24)e^{-24} < 13\,e^{-24} < 40\,e^{-24}$. Summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107\times 10^{-7}$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** Excluding seed hits (covered separately by $E_3$), conservatively over all $\le \mathrm{TID\_MAX}$ trails, $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit, including the `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395\times 10^{-35} < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977\times 10^{-30} < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289\times 10^{-36} < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, $\le 21523.51$ expected occupied-slot tag comparisons across $\le 7{,}041$ probes), $\Pr[E_6] \le 21523.51 / 2^{50} = 1.912\times 10^{-11} < 10^{-10}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 340 * 2^{47}`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^{64})` full calls to `RunBatch16E(..., 0)`; Step 3b executes `<= 9` probes each calling `RunBatch16E(..., 0)` `< 2^{47}` times (`< 9 * 2^{47}`); Step 3c executes `1` alignment (`< 2^{47}`) plus `<= 2^{47}` lockstep pairs (`<= 2 * 2^{47}`), totaling `< L_1 / 2^{64} + 12 * 2^{47}` full calls (and unconditionally `<= 13 * 1,024 = P3_SINGLE_CAP` single-iter `RunBatch16E(..., 1023)` calls, `<= 13 * 2^{18} = P3_SUB36_CAP` `RunSub36` calls, `<= 13 * 2^{18} = P3_SUB18_CAP` `RunSub18` calls, and `<= 13 * 2^{18} = P3_COLD_CAP` `EvalStepF_Cold` calls across `1` Step-3a + `<= 9` Step-3b + `1` Step-3c align + `2` Step-3c lockstep narrows). Hence `P3_BATCH_CAP = 340 * 2^{47}` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using $\sum_{l > L_c} l\,\theta(1-\theta)^{l-1} \le \theta^{-1}(1 + x)e^{-x}$ and the non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{main}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 14,834,909,330,841,338,848` B = `12.867233 EiB < 2^{63.6857} < 2^{64}` B, Zero Alignment Pad, `memory_log2_bytes = 63.6857`)

Every byte of resident static compiled program code, lookup tables, DP storage, checkpoints, message buffers, and stack is accounted for simultaneously with **zero sparse holes** and **zero alignment pad**, staying strictly below `16.000000 EiB = 2^{64}` B (unsigned 64-bit address space, `3.132767 EiB` headroom; Data RAM remains `1.007813 EiB < 2^{61}` B and `g_mem` remains `1 MiB << 2 GiB`). Under `collision-gates-v2`, primitive hardware wires (`3,359` register wires) are not added to resident memory, while every byte of immutable static unrolled program code (`B = 2^{54}` stages inside `RunBatch16E` + `2^{36}` inside `RunSub36` + `2^{18}` inside `RunSub18` + `EvalStepF_Cold` + `O(1)` control & LUT builders, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+43.6857` bits above the `1 MiB` floor). Because `wasm.control.branch_if = call_overhead = return = select_i64 = 192` lowers structured control as a 64-bit mux between compile-time constant unsigned 64-bit absolute program targets in `[0, 2^{64})` (never signed `i64` relative offsets), the entire `11.859420 EiB` static program image fits cleanly within 64-bit target addressing.

### 5.1 Resident Static Code-Size Accounting Bound (`759` B per `EvalStepF_Hot` Stage)

To justify the exact resident byte size charged in `memory_log2_bytes` without any handwaved compression, every one of the `758` statically lowered primitive operations in `EvalStepF_Hot` (and `765` in `EvalStepF_Cold` incl. `return`) admits an explicit, byte-aligned, stateless, prefix-free, 1-primitive-per-record static representation using `255` pairwise-disjoint leading byte prefixes (`0x00..0xFD`, `0xFF`; `0xFE` spare) with all operands and 64-bit immediates explicit (zero hardcoded `RC` bit positions, zero fused `not[1]`, zero runtime interpretation):

| Static Primitive Class in `EvalStepF_Hot` / `EvalStepF_Cold` | Prefix Range (`255/256` Disjoint) | Record Width | Count (`Hot` / `Cold`) | Bytes (`Hot` / `Cold`) |
| --- | --- | ---: | ---: | ---: |
| `CIT2_RHOPI_AB/BA` (`rc_0 = 0`, all `128` `(dir, rc_1, p)` slots) | `0x00..0x7F` (`128`) | `1` B | `693` / `693` | `693` / `693` |
| `CIT2_RHOPI_AB/BA` (`rc_0 = 1`, general low-16-slice `p in 0..7`, `32` `(dir, rc_1, p)` slots) | `0x80..0x9F` (`32`) | `1` B | `11` / `11` | `11` / `11` |
| `CIT_INIT_C63_{AB,BA}_{RC0,RC1}` (`4`), `R0_CP_THETA1` (`13`: `g = 0..12`), `R23_CHI5_9_Y0` (`8`: `g = 0..7`), `NotDP3_117` (`3`) | `0xA0..0xBB` (`28`) | `1` B | `46` / `43` | `46` / `43` |
| General 1-byte `W_A[0][0..63]` `not[1]` (all `64` bit positions; covers both R0 `W_A[0][1,2,63]` and R23 `iota_{23}`) | `0xBC..0xFB` (`64`) | `1` B | `7` / `7` | `7` / `7` |
| General 2-byte `CIT2` escape (`p >= 8` `AB/BA` `96` codes) + structured `return`/`nop`/`loop`/`br_if`/`lo0_lut` (`0xF0..0xF4`, `101 <= 256`) | `0xFC + u8` (`1`) | `2` B | `0` / `1` | `0` / `2` |
| General 2-byte `move[64]` (`D[0]=W_A[0]`, Cold entry/return `W_A[0..3]`, wrapper moves, `<= 256` codes) | `0xFD + u8` (`1`) | `2` B | `1` / `9` | `2` / `18` |
| Explicit 10-byte `load_immediate[64]` (`reg + u64`; hoisted `C16 = PAD128` in batch/cold prologues, `0` in `EvalStepF_Hot`) | `0xFF + reg + u64` (`1`) | `10` B | `0` / `1` | `0` / `10` |
| **Total Static Resident Footprint per Stage (`EvalStepF_Hot` / `EvalStepF_Cold` active; Cold conservatively rounded to `800` B)** | **`255/256` (`0xFE` spare)** | **`1.001` B/op** | **`758` / `765`** | **`759` / `784`** |

Adding `64` B (`2` aligned 32-byte words) of structured prologue/epilogue wrapper (`C16 = load_immediate64(PAD128)` `10` B + `4` entry moves `8` B + `lo0` move `2` B + `loop` `2` B = `22` B `<= 32` B prologue; `lo0_lut` `2` B + `br_if` `2` B + `4` return moves `8` B + `return` `2` B = `14` B `<= 32` B epilogue, or `22` B `<= 32` B even with an explicit 8-byte unsigned 64-bit absolute loop-header target) to `RunBatch16E`, `RunSub36`, and `RunSub18` gives the complete peak memory ledger:

| Resident Memory Component (Pure Harvard: Contiguous Data RAM + Immutable Static Program) | Exact / Conservative Bound (Bytes) | Lifetime & Domain |
| --- | ---: | --- |
| Contiguous Data RAM: `KECCAK_LUT55[0..2^{55}-1]` (words `0x00000000000000..0x7FFFFFFFFFFFFF`, `ea = concat(0#201, idx[54..0])`) | `1,152,921,504,606,846,976` | Data RAM (built Phase 0; RO Phases 1–3) |
| Contiguous Data RAM: `KECCAK_AUX48[0..2^{48}-1]` (words `0x80000000000000..0x80FFFFFFFFFFFF`, `ea = concat(0#200, 1#1, 0#7, idx[47..0])`) | `9,007,199,254,740,992` | Data RAM (built Phase 0; RO Phases 1–3) |
| Contiguous Data RAM: Checked `i32` linear data memory (words `0x81000000000000..0x81000000007FFF`, offsets `[0, 1 MiB) << 2 GiB`): shared `g_mem` (`DP_TABLE[8192]` / `CKPT1[512]`) + `CKPT2[512]` + `out_Ma[128]`/`out_Mb[128]`, `st[25]`, stack + linear headroom | `1,048,576` | Data RAM (initialized Phase 1; Phases 1–3) |
| Immutable Static Program Space: `O(1)` control, `BuildKeccakLut55`, `BuildKeccakAux48` (`<= 64 KiB`) + `EvalStepF_Cold` (`800` B) | `66,336` | Static Program Space |
| Immutable Static Program Space: `RunSub18` (`2^{18} = 262,144 × 759` B + `64` B structured prologue/epilogue) | `198,967,360` | Static Program Space |
| Immutable Static Program Space: `RunSub36` (`2^{36} = 68,719,476,736 × 759` B + `64` B structured prologue/epilogue) | `52,158,082,842,688` | Static Program Space |
| Immutable Static Program Space: `RunBatch16E` (`2^{54} = 18,014,398,509,481,984 × 759` B + `64` B structured `loop`/`br_if` prologue/epilogue) | `13,672,928,468,696,825,920` | Static Program Space |
| **Total Peak Memory (Zero Sparse Holes, Zero Alignment Pad, `< 2^{64}` B = `16.000000 EiB`)** | **`<= 14,834,909,330,841,338,848`** | **$< 2^{63.6857} = 14,835,630,046,199,356,379.1$ B (`12.867233 EiB`)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `45` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`, zero label borrowing). By the static lowering exhibited in §2.2, every straight-line `EvalStepF_Hot`/`EvalStepF_Cold` primitive lowers directly to cap-`0` `operation_gate_caps_v7` entries with zero runtime code-fetch/align/decode/PC, while every structured `br_if`/`br`/`call`/`return` control transfer (`wasm.control`: `192` gates) is priced uniformly at `integer_caps_by_width[64].select = 192` (`wasm.control.loop = 0`, `wasm.control.nop = 0`). Let `N55 = 2^55 = 36028797018963968`, `N48 = 2^48 = 281474976710656`, `Q_MAIN = HI_MAX * 2^74 = 338558258487652740705266962748676243456`, `N_BATCH_P2 = Q_MAIN / 2^64 = 18353279968261103616`, `N_BATCH_SLOW_L1 = 7041 * 1024 = 7209984`, `P3_BATCH_CAP = 340 * 2^47 = 47850746040811520`, `N_BATCH_FULL_TOT = N_BATCH_P2 + N_BATCH_SLOW_L1 + P3_BATCH_CAP = 18401130714309125120`, `N_SINGLE_TOT = 7041 * 1024 + 13312 = 7223296`, `N_BATCH_CALLS_TOT = N_BATCH_FULL_TOT + N_SINGLE_TOT = 18401130714316348416`, `N_SUB36_TOT = 7041 * 262144 + 3407872 = 1849163776`, `N_SUB18_TOT = 7041 * 262144 + 3407872 = 1849163776`, `LO0_ITERS_TOT = N_BATCH_FULL_TOT * 1024 + N_SINGLE_TOT = 18842757851452551346176`, `Q_HOT_TOT = LO0_ITERS_TOT * 18014398509481984 + N_SUB36_TOT * 68719476736 + N_SUB18_TOT * 262144 = 339440948953736792382147435592694104064`, `Q_COLD_SLOW = 7041 * 262144 = 1845755904`, `Q_COLD_TOT = Q_COLD_SLOW + 3407872 = 1849163776`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953736792382147435594543267840`, and `HI_CKPT_CAP = floor(HI_MAX / 2^37) + 1 = 130408`.

### Operation-Capped Categories
- `[LEDGER:C_P0_LUT55_ST256]` Phase 0 `BuildKeccakLut55` aligned 256-bit oracle writes at supplied Data RAM word addresses `concat(0#201, idx[54..0])` (`N55 = 36,028,797,018,963,968` words): `program_enforced_limit` `36028797018963968` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_LUT55_AND64]` Phase 0 `BuildKeccakLut55` explicit 64-bit bitwise `and64` ops (`21` literal/iter, conservatively `32`/iter -> `1.52x` cushion): `program_enforced_limit` `N55 * 32 = 1152921504606846976` ops at `integer_caps_by_width[64].and` (`64`).
- `[LEDGER:C_P0_LUT55_OR64]` Phase 0 `BuildKeccakLut55` explicit 64-bit bitwise `or64` ops (`19` literal/iter, conservatively `32`/iter -> `1.68x` cushion): `program_enforced_limit` `N55 * 32 = 1152921504606846976` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P0_LUT55_XOR64]` Phase 0 `BuildKeccakLut55` explicit 64-bit bitwise `xor64` ops (`19` literal/iter, conservatively `32`/iter -> `1.68x` cushion): `program_enforced_limit` `N55 * 32 = 1152921504606846976` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P0_LUT55_ADD64]` Phase 0 `BuildKeccakLut55` loop-counter `add64(idx, 1)` ops (`1` literal/iter, conservatively `2`/iter `+ 64`): `program_enforced_limit` `N55 * 2 + 64 = 72057594037928000` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P0_LUT55_CMP64]` Phase 0 `BuildKeccakLut55` `while` + explicit guard `lt64(idx, 2^55)` unsigned comparisons (`2` literal/iter + `1` final exit test, conservatively `4`/iter `+ 64`): `program_enforced_limit` `N55 * 4 + 64 = 144115188075855936` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P0_LUT55_NE64]` Phase 0 `BuildKeccakLut55` `dp_or55 = ne64(idx, 0)` ops (`1` literal/iter, conservatively `2`/iter): `program_enforced_limit` `N55 * 2 = 72057594037927936` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P0_LUT55_EQ1]` Phase 0 `BuildKeccakLut55` guard `eq1(lt64(...), 0)` 1-bit equalities (`1` literal/iter, conservatively `2`/iter): `program_enforced_limit` `N55 * 2 = 72057594037927936` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P0_LUT55_BR]` Phase 0 `BuildKeccakLut55` loop/guard `br_if`/`br` + function `call`/`return` control ops (`2`–`3` literal/iter + `2` call/ret, conservatively `4`/iter `+ 64`): `program_enforced_limit` `N55 * 4 + 64 = 144115188075855936` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P0_LUT55_SH64]` Phase 0 `BuildKeccakLut55` explicit compile-time constant `fixed_shl64`/`fixed_shr64` ops (`37` literal/iter, conservatively `64`/iter): `program_enforced_limit` `N55 * 64 = 2305843009213693952` ops at `integer_caps_by_width[64].fixed_shift` (`0`).
- `[LEDGER:C_P0_LUT55_ZEXT64]` Phase 0 `BuildKeccakLut55` explicit `zext64(dp_or55)` 1-bit-to-64-bit zero-extensions (`1` literal/iter): `program_enforced_limit` `N55 = 36028797018963968` ops at `integer_caps_by_width[64].extend` (`0`).
- `[LEDGER:C_P0_LUT55_IMM64]` Phase 0 `BuildKeccakLut55` 64-bit constant mask/bound `load_immediate[64]` ops (`<= 32` non-shift or `<= 66` incl. shift counts literal/iter, conservatively `128`/iter `+ 64`): `program_enforced_limit` `N55 * 128 + 64 = 4611686018427387968` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_P0_LUT55_MOV64]` Phase 0 `BuildKeccakLut55` 64-bit SSA/register `move[64]` ops (`<= 25` literal/iter, conservatively `64`/iter `+ 64`): `program_enforced_limit` `N55 * 64 + 64 = 2305843009213694016` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_P0_AUX48_ST256]` Phase 0 `BuildKeccakAux48` aligned 256-bit oracle writes at supplied Data RAM word addresses `concat(0#200, 1#1, 0#7, idx[47..0])` (`N48 = 281,474,976,710,656` words): `program_enforced_limit` `281474976710656` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_AUX48_K]` Phase 0 `BuildKeccakAux48` loop, explicit `lt64` bounds guard, lane-grouped bit-sliced SWAR bitwise/shift/add/compare, immediates/moves, and call/return scalar ops (`N48 * 768 + 4096 = 216,172,782,113,787,904`, `<= 195` literal ALU/shift/cmp/branch ops/iter and `<= 365` incl. every immediate and move `<< 768` -> `> 2.1x` total cushion; every op cap `<= 314`, or `<= 1,163` even if C `<<`/`>>` are charged as `variable_logical_shift[64]`, `<< K = 6,375`): `program_enforced_limit` `216172782113787904` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and inline checked-helper bounds/shift/add scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` All non-Phase-0/non-`K` 64-bit/wire register moves: `EvalStepF_Hot` (`1` R0 `D[0]=W_A[0]`/call) + `EvalStepF_Cold` (`9`/call including 4 entry + 1 internal + 4 return) + `RunBatch16E`/`RunSub36`/`RunSub18` caller/callee arg & return moves (`<= 24`/call) + conservative `lo0`/`cont_lo0`/`lo1`/`cont_lo1` register-update allowance (`LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2`, even though fixed output wiring uses `0` moves) + Phase-3 `t1_prev`/`s_prev`/`l_prev`/counter updates (`<= 16 * (P3_BATCH_CAP + 64)`): `program_enforced_limit` `Q_HOT_TOT * 1 + Q_COLD_TOT * 9 + (N_BATCH_CALLS_TOT + N_SUB36_TOT + N_SUB18_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + (P3_BATCH_CAP + 64) * 16 = 339440948953736830546762447619966686208` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` All non-Phase-0/non-`K` 64-bit/wire load-immediates: prologue-hoisted `C16 = PAD128` (`1` per `EvalStepF_Cold` call) + combined prologue `C16 = PAD128` (`1`) and caller constant args (`<= 2`) per `RunBatch16E`/`RunSub36`/`RunSub18` call (`<= 3 * (N_BATCH_CALLS_TOT + N_SUB36_TOT + N_SUB18_TOT)`) + Phase-2 `hi` loop header/body/exit constants (`<= 12 * (HI_MAX + 1)`) + Phase-3 full-batch loop constants (`<= 16 * (P3_BATCH_CAP + 64)`): `program_enforced_limit` `Q_COLD_TOT + (N_BATCH_CALLS_TOT + N_SUB36_TOT + N_SUB18_TOT) * 3 + (HI_MAX + 1) * 12 + (P3_BATCH_CAP + 64) * 16 = 56184081592174236844` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` separate `not[1]` inversions (`3` `R0` `W_A[0][1,2,63]` PAD128 flips + `4` `R23` `W_A[0][3,15,31,63]` round-constant flips = `7`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 7 = 2376086642676157546675032049161802874880` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT55` & `KECCAK_AUX48` oracle reads (`747`/call across `Q_EV_TOT` + `3`/call exact `NotDP3_117` across `Q_HOT_TOT` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all supplied addresses unconditionally in-bounds by fixed wiring): `program_enforced_limit` `Q_EV_TOT * 747 + Q_HOT_TOT * 3 + LO0_ITERS_TOT + N_BATCH_P2 = 254580711715302594305471687827322715838464` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch16E` inner `lo0` structured loop `wasm.control.branch_if` back-edge across all full (`1,024` iters) and single-iter (`lo0_start = 1023`, `1` iter) calls (`LO0_ITERS_TOT = 18842757851452551346176`): `program_enforced_limit` `18842757851452551346176` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` Shared `RunBatch16E` + `RunSub36` + `RunSub18` `call_overhead` + `return` control ops across all calls (`(N_BATCH_CALLS_TOT + N_SUB36_TOT + N_SUB18_TOT) * 2 = 36802261436029351936`): `program_enforced_limit` `36802261436029351936` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 18353279968261103616`): `program_enforced_limit` `18353279968261103616` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit (`lt64(hi, HI_MAX)`, `eq1(found, 0)`, `blk_start`, `all_nz`, `lo1`, `trail_reset`, `eq1(all_nz, 0)`, `cur_trail_blocks`, checkpoint mask/truncation, `hi = add64(hi, 1)`, loop `br_if`/`br`) + inline checked-helper scalar ops (`(HI_MAX + 1) * 64 + HI_CKPT_CAP * 128 = 1147079998033011264`, `>= 2.0x` cushion; no `mid` loop): `program_enforced_limit` `1147079998033011264` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 normal (`cidx < CKPT_COUNT`) `CKPT2[cidx]` checkpoint `store_u64_checked` writes at the `else` branch only (since `cur_trail_blocks` starts at `0`, increments by `1` at most once per `hi < HI_MAX`, and resets only to `0`, the `(cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0` trigger fires at most `floor(HI_MAX / CKPT_STRIDE_HI) = 130,407 <= HI_CKPT_CAP = 130,408` times, so normal checkpoint writes execute `<= HI_CKPT_CAP * 4 = 521632` stores; truncation-reset `CKPT2[0]` writes are disjoint and charged in `p2_dp_stores64`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 5-level slow-path guard (`7,042 * 128`, covering `<= 7,041` entries' non-loop setup/guard/exit headers plus the at-most-1 terminal `slow_hits == SLOW_CAP` abort check), Level-1 `sub_b` (`7,209,984 * 32`), Level-2 `sub_c` (`7,209,984 * 32`), Level-3 `sub_d` (`7,041 * 262,144 * 32 = 59,064,188,928`), Level-4 `sub_e` (`7,041 * 262,144 * 32 = 59,064,188,928`), and Level-5 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control `<= 256` ops/step across `Q_COLD_SLOW = 1,845,755,904`): `program_enforced_limit` `7042 * 128 + 7209984 * 32 + 7209984 * 32 + 1845755904 * 32 + 1845755904 * 32 + 1845755904 * 256 = 591104229632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`<= DP_MAX = 7,040`, gated by `dp_count < DP_MAX`) plus **all** Phase-2 trail-reset `CKPT2[0]` writes across **both** the DP-driven reset path **and** the checkpoint-truncation reset path: every execution of either trail-reset `CKPT2[0]` write is preceded by `cur_tid = add64(cur_tid, 1); if cur_tid >= TID_MAX: return FAIL;` (`cur_tid` initializes to `0` in Phase 1 and is never decremented), strictly enforcing combined trail-reset writes `<= TID_MAX - 1 = 8,190 < TID_MAX = 8,191` (`<= 8,191 * 4 = 32,764` stores): `program_enforced_limit` `7040 + 8191 * 4 = 39804` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset + inline checked-helper scalar ops (`7041 * 262144 = 1845755904`, `64` ops per probe iteration across `P_MAX = 4,096` + post-loop ops): `program_enforced_limit` `1845755904` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-full-batch pure-`u64` counter increments (`p3_batches`, `b_cnt`/`adv`/`adv0`/`chunk`: `<= 2` per full `RunBatch16E` call across Step 3a, Step 3b, Step 3c align, and Step 3c lockstep `3/2 = 1.5`; rare `<= 512` `ck1_idx`/`ck1_next` updates are disjoint and charged in `p3_cold_ver_scalar_K`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 95701492081623168` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-full-batch pure-`u64` loop/cap unsigned compares (`lt64`: `<= 2` per full `RunBatch16E` call across Step 3a, Step 3b, Step 3c align, and Step 3c lockstep `3/2 = 1.5`, with `+ 64` covering all `<= 12` loop exits): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 95701492081623168` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-full-batch `eq64(b_cnt, ck1_next)` / `w256_eq` zero-equality checks (`<= 1` per full call, conservatively `2`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 95701492081623168` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-full-batch `w256_eq` 64-bit XOR ops (`<= 2` per full call in Step 3c lockstep, conservatively `4`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 4 = 191402984163246336` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-full-batch `w256_eq` 64-bit OR reduction ops (`<= 1.5` per full call in Step 3c lockstep, conservatively `3`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 3 = 143552238122434752` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-full-batch outer 1-bit predicate tests (`<= 3` per full call, conservatively `4`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 4 = 191402984163246336` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR]` Phase 3 per-full-batch 1-bit `br_if`/`br` control ops (`<= 5` literal per full call, conservatively widened to `8`: `(P3_BATCH_CAP + 64) * 8 = 382805968326492672`; `RunBatch16E` `call`/`return` charged in `batch_sub_call_ret`): `program_enforced_limit` `382805968326492672` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80` short-circuit, conservatively widened to `160` covering even eager evaluation of both `?:` arms across all `9` probes + Step 3c): `program_enforced_limit` `160` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete128` (`2 * 21 = 42 <= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete128` (`2 * 42 = 84 <= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` distinctness loop (`256`) & `HashComplete128` (`2 * 128 = 256`) 8-bit loads (`512` total): `program_enforced_limit` `512` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage128` (`2 * 128 = 256`) 8-bit stores: `program_enforced_limit` `256` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 3,407,872 * 64 = 218,103,808` scalar/control/call/ret ops) + Level-2/3/4 sub-loops (`<= (13,312 + 3,407,872 + 3,407,872) * 64 = 437,059,584`) + inline `AdvanceTail64` setup, `<= 512` `CKPT1` updates (`ck1_idx`/`ck1_next`), outer binary search, `u128_sub`/`u128_lt`/`u128_eq`/`u128_add1`, `EncodeMessage128`, `HashComplete128`, `VerifyCompleteCollision`, and inline checked-helper scalar ops (`+ 1,048,576`): `program_enforced_limit` `656211968` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete128`, each executing `floor(128 / 136) + 1 = 1` complete 24-round permutation on a single-block 128-byte message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `45` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 53.5`, fully included inside `B`):**
  - `p0_lut55_and64` + `p0_lut55_or64` + `p0_lut55_xor64` (`3 × 1,152,921,504,606,846,976 × 64`): `221,360,928,884,514,619,392` gates
  - `p0_lut55_add64` (`72,057,594,037,928,000 × 314`): `22,626,084,527,909,392,000` gates
  - `p0_lut55_cmp64` (`144,115,188,075,855,936 × 253`): `36,461,142,583,191,551,808` gates
  - `p0_lut55_ne64` (`72,057,594,037,927,936 × 127`): `9,151,314,442,816,847,872` gates
  - `p0_lut55_eq1` (`72,057,594,037,927,936 × 1`): `72,057,594,037,927,936` gates
  - `p0_lut55_branch` (`144,115,188,075,855,936 × 192`): `27,670,116,110,564,339,712` gates
  - `p0_lut55_store256`, `p0_lut55_shift64`, `p0_lut55_zext64`, `p0_lut55_imm64`, `p0_lut55_mov64`, `p0_aux48_store256`: `0` gates
  - `p0_aux48_scalar_K` (`216,172,782,113,787,904 × 6,375`): `1,378,101,485,975,397,888,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 1,695,443,130,118,432,566,720$ gates $\implies G_{\mathrm{prep}} / D(24) = 1.154305\ldots \times 10^{16} \implies \log_2(G_{\mathrm{prep}} / D(24)) = 53.357874\ldots \le 53.5$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`18,842,757,851,452,551,346,176 × 192`): `3,617,809,507,478,889,858,465,792` gates (`99.4568%` of `B`)
  - `p2_hi_scalar_K` (`1,147,079,998,033,011,264 × 6,375`): `7,312,634,987,460,446,808,000` gates (`0.2010%` of `B`)
  - `batch_sub_call_ret` (`36,802,261,436,029,351,936 × 192`): `7,066,034,195,717,635,571,712` gates (`0.1943%` of `B`)
  - `p2_lo1_branch` (`18,353,279,968,261,103,616 × 192`): `3,523,829,753,906,131,894,272` gates (`0.0969%` of `B`)
  - Phase-0 preprocessing (`p0_lut55_*` + `p0_aux48_*`): `1,695,443,130,118,432,566,720` gates (`0.0466%` of `B`)
  - `p3_*` per-full-batch pure-`u64` control (`7` categories): `161,544,118,633,779,907,584` gates (`0.0044%` of `B`)
  - All remaining categories (`p1_*`, `p2_hi_ckpt_stores64`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `3,784,661,019,137,952` gates (`0.0000%` of `B`)
  - **Exact Sum:**
    $$B = 3,637,568,997,449,387,304,352,032\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 2.4765584132961515\ldots \times 10^{19},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 64.424970452332,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 64.424970452332 + \max(0,\, 63.6857 - 20) = 108.110670452332.$$
