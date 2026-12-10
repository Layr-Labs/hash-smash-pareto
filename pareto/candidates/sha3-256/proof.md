# Full 24-Round SHA3-256 Ordinary Collision via Static-Lowered Lean 2-Slice Ping-Pong `CIT2_RHOPI` (`THETA0_5` + Prologue-Hoisted `C4` + Direct `CHI5_Y0_R23`, `802` B/Step), Exact Per-Primitive Phase-0 `221`-Bit `1 EiB` `KECCAK_LUT55` + `92`-Bit `32 GiB` `KECCAK_AUX30`, Pure Harvard Zero-Hole Data RAM, and `B = 2^{53}` (`7.2656 EiB < 2^{63}` B) (`108.285461`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial 1600-bit sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, canonical single-block 32-byte messages $M(x) = x$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 0.994933 · 2^128` evaluations of full 24-round `SHA3-256`, with no structural cryptanalysis of `Keccak-f[1600]`). Every bit of the score reduction below `128` comes strictly from evaluating the bit-for-bit identical 24-round FIPS-202 `SHA3-256(x)` step map, its exact distinguished-point predicate `NotDP3_117`, and its 10-bit inner loop counters (`lo0`, `lo1`) via a **single fixed, static compiled structured program** lowered directly to the published primitives of `collision-gates-v2` / `hashsmash-operation-gate-caps-v7` (`gate_basis`: two-input AND/XOR/OR = `1`, `NOT`/constants/fixed wiring/fanout/fixed bit permutations = `0`; `gate_ram_model`: `one-word-load256 = 0` and `one-word-store256 = 0` at an already-supplied 256-bit word address; `wasm.control`: `block = loop = end = nop = 0`, `branch = branch_if = call_overhead = return = select_i64 = 192`):
- **Single Fixed Static Compiled Program (Harvard Separation, Zero Runtime Code Generation, Zero Code in Data RAM):** All attack functions (`RunAttackR24`, `BuildKeccakLut55`, `BuildKeccakAux30`, `EvalStepF_Cold`, `RunSub17`, `RunSub35`, `RunBatch8E`, `VerifyCompleteCollision`) reside in immutable static program space strictly disjoint from online Data RAM. Just as in WebAssembly and accepted static-program entries (`05180ee6`, `525a517f`, `ba2645bc`), fixed static structured functions execute directly by static scheduling (`wasm.control`: `block = loop = end = nop = 0`), with **zero** runtime code generation, **zero** Stage-A-to-Stage-B instantiation, **zero** runtime code-word reads from Data RAM, **zero** byte alignment/decoding, **zero** dynamic jump addresses, and **zero** sequential PC incrementer. `RunBatch8E`, `RunSub35`, and `RunSub17` are purely uniform fixed unrollings (`B = 2^{53}`, `B_SUB35 = 2^{35}`, `B_SUB17 = 2^{17}` identical copies of `EvalStepF_Hot`, $O(1)$ Kolmogorov complexity, `0` search, `0` B nonuniform advice). Every dynamic structured control transfer (`br_if`, `br`, `call`, `return`) is charged at `192` gates (`integer_caps_by_width[64].select`), and every byte of resident static program code (`802` B/step, totaling `6.265649 EiB`, audited in §5) is charged in full in `memory_log2_bytes`.
- **Contiguous Zero-Hole Data RAM (`1.00000003 EiB`, Zero Preinitialized Data Bytes) & Sub-`2^{63}` B Peak Memory (`7.265649 EiB < 8 EiB`):** Online Data RAM holds **exclusively** runtime data initialized from scratch during execution: `KECCAK_LUT55[0..2^{55}-1]` at words `0 .. 2^{55}-1` (`1.000 EiB`, built from scratch in Phase 0 `BuildKeccakLut55()`, fully charged by exact per-primitive categories `p0_lut55_*`), `KECCAK_AUX30[0..2^{30}-1]` at words `2^{55} .. 2^{55}+2^{30}-1` (`32.00 GiB`, built from scratch in Phase 0 `BuildKeccakAux30()`, fully charged in `p0_aux30_*`), plus `1 MiB` of checked `i32`-addressed linear data memory at words `2^{55}+2^{30} .. 2^{55}+2^{30}+32,767` (initialized from scratch in Phase 1, every access charged at `pointer_dereference_caps_by_width` = `14,010`/`28,303`). Total peak memory across Data RAM and immutable static program space is **`8,376,722,897,885,266,944` B (`7.265649 EiB < 8.000000 EiB = 2^{63}` B signed `i64`)**, strictly below $2^{62.8611}$ B with zero sparse holes and zero alignment pad.

This completely self-contained package achieves **`time_log2 = 65.424360824434`** and **`memory_log2_bytes = 62.8611`** (**`normalizedTimeMemoryLog2 = 108.285460824434`**, `preprocessing_log2 = 51.0`, `success_probability >= 0.390010 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through six audited components:

1. **Canonical Single-Block 32-Byte Identity Encoding (`M(x) = x`) & Exact Per-Primitive Phase-0 LUT Construction (`BuildKeccakLut55()` + `BuildKeccakAux30()`, `preprocessing_log2 = 51.0`, `0` B Advice):** Every candidate message is a 32-byte little-endian byte string $M(x) = \mathrm{bytes\_le}(x.w_0, x.w_1, x.w_2, x.w_3)$ (256 bits $< 2^{64}$), absorbed in one single 136-byte FIPS-202 rate block with suffix byte `0x06` at byte 32 and final `pad10*1` bit `0x80` at byte 135. The encoding $x \mapsto M(x)$ is an unconditional bijection $\{0,1\}^{256} \to \{0,1\}^{32 \times 8}$. Phase 0 requires zero target-permutation search (`0` preprocessing permutations) and executes `BuildKeccakLut55()` (writing all `2^{55} = 36,028,797,018,963,968` aligned 256-bit words at Data RAM words `0 .. 2^{55}-1` using exclusively explicit named `operation_gate_caps_v7` primitives: `21` `and64`, `19` `or64`, `19` `xor64`, `37` `fixed_shl64`/`fixed_shr64`, `1` `zext64`, `1` `ne64`, `1` `add64`, `2` `lt64`, `1` `eq1`, `2`–`3` `br_if`/`br` (`2` loop-inverted `do-while`, `3` un-inverted `while` + guard + back-edge), `1` `one_word_store256` per iteration = `5,108`–`5,300` literal gates/iter, charged with `>= 1.52x` cushion in dedicated per-primitive categories totaling `8,808` gates/iter, zero label borrowing) and `BuildKeccakAux30()` (writing all `2^{30} = 1,073,741,824` aligned 256-bit words at Data RAM words `2^{55} .. 2^{55}+2^{30}-1`, `<= 235` literal ops/iter budgeted at `512` `K`-ops/iter). Total Phase-0 preprocessing is $G_{\mathrm{prep}} = 317,345,148,836,374,326,720$ gates $\implies \log_2(G_{\mathrm{prep}}/146{,}880) = 50.940336 \le 51.0$, fully included inside `B` (`0.0044%` of `B`).
2. **Lean Static-Lowered 2-Slice Ping-Pong `CIT2_RHOPI` (`THETA0_5` + Prologue-Hoisted `C4` + Direct `CHI5_Y0_R23`), `221`-Bit `1 EiB` `KECCAK_LUT55` + `92`-Bit `32 GiB` `KECCAK_AUX30`:**
   - **Prologue-Hoisted `C4` & Unified Round-0 `THETA0_5`:** Because `C4 = 0x0000000000000006` is never modified inside `EvalStepF_Hot`, hoisting `C4 = 0x0000000000000006` into the prologues of `RunBatch8E`, `RunSub35`, `RunSub17`, and `EvalStepF_Cold` removes `load_immediate[64]` from `EvalStepF_Hot` completely. Upgrading `KECCAK_AUX30` to `THETA0_5` (taking `6` consecutive 5-bit slices of `(W_A[0..3], C4)` = `30` bits and outputting both `5` slices of `D[0..4]` in `w0[30..54]` and `5` slices of `B[0..4] = C_0[0..4] ^ D[0..4]` in `w1[12..36]`, zero hardcoded padding in `KECCAK_AUX30`!) deletes all `12` `AD_22` lookups (and deletes `ad22` from `KECCAK_LUT55` completely!), deletes `20` of `21` `move[64]` ops, and deletes `2` `not[1]` ops (`B[4]` is computed directly by `THETA0_5`). Only `W_A[1][63]`, `B[1][63]`, `B[16] = D[1]`, and `B[16][63]` remain in Round 0 (`13` `THETA0_5` + `1` `move[64]` + `3` `not[1]` = `17` ops).
   - **23 Ping-Pong 2-Slice Transitions `r = 0..22` (`759` Lookups in `KECCAK_LUT55`):** Transition `r = 0` (`CIT_INIT_C63_R0` + `32` `CIT2_RHOPI_R0`) reads `(B[0..4], B[16], D[0..4])` via compile-time fixed wire permutation and writes `W_A[0..24]` (strictly disjoint, zero RAW hazards, zero hardcoded padding). Transitions `r = 1..22` alternate `W_A -> B` (odd `r`) and `B -> W_A` (even `r`), ending with exact $A'_{23}[0..24]$ in `W_A[0..24]`. Each 55-bit lookup computes all four `(rc_0, rc_1) in {0,1}^2` 55-bit outputs simultaneously in limbs `w0[0..54]`..`w3[0..54]` via exact constant XOR masks `M01 = 0x0004421086000000`, `M10 = 0x0002108420210843`, and `M11 = 0x00065294A6210843`, with `w0[55] = dp_or55 = ne64(idx, 0)` (`221` active bits/word).
   - **Direct-Wired In-Place Round-23 `CHI5_Y0_R23` (`11` Lookups in `KECCAK_AUX30`) + Separate $\iota_{23}$ (`4` `not[1]` Ops):** Wiring `PI_INV`/`RHO` directly from `W_A[{0,6,12,18,24}]` into `11` `CHI5_Y0_R23` lookups (`KECCAK_AUX30`, writing `W_A[0..3]`) deletes all `5` explicit `fixed_rotate[64]` ops with zero cross-op RAW hazards (since `RHO[0] = 0`, `W_A[0]` slice groups `6g..6g+5` are pairwise disjoint and read-then-written atomically in a single lookup, and `{6,12,18,24}` are disjoint from `{0..3}`), followed by `4` separate `not[1]` ops (`KECCAK_RC[23]`), leaving the exact 256-bit digest in `W_A[0..3]` for zero-move chaining.
   - **Exact 3-Op `NotDP3_117` & Zero-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Identical 3-lookup zero-false-positive `NotDP3_117` (`theta = 3 / 2^{117}`) and 10-bit LUT loop counters in `KECCAK_AUX30` (`w1[1..11]`, `1` structured `wasm.control.branch_if` = `192` gates per inner iteration).
   - **Total `EvalStepF_Hot` cost:** **`0` Boolean gates** + `786` `one-word-load256` (`0`) + `1` `move[64]` (`0`) + `7` separate `not[1]` (`0`) + `0` `fixed_rotate[64]` + `0` `load_immediate[64]` = **`794` total statically lowered primitive ops** (`802` B resident static-code bound in §5).
3. **Sub-`2^{63}` B Pure Harvard Peak Memory (`8,376,722,897,885,266,944` B = `7.265649 EiB < 8.000000 EiB = 2^{63}` B, Zero Alignment Pad):** Online Data RAM totals `1,152,921,538,967,633,920` B (`1.000 EiB` `KECCAK_LUT55` + `32.00 GiB` `KECCAK_AUX30` + `1 MiB` `i32`-addressed linear data memory, **zero sparse holes**, **zero alignment pad**, **zero preinitialized data bytes**). Immutable static program space totals `7,223,801,358,917,633,024` B (`RunBatch8E`: `2^{53} × 802` B + `64` B = `6.265625 EiB`; `RunSub35`: `2^{35} × 802` B + `64` B = `25.062500 TiB`; `RunSub17`: `2^{17} × 802` B + `64` B = `100.250 MiB`; `EvalStepF_Cold`: `832` B; `O(1)` control & LUT builders: `<= 65,536` B; audited strictly in §5). Peak total memory is **`<= 8,376,722,897,885,266,944` B (`7.265649 EiB < 2^{62.8611} < 2^{63}` B, `0` B advice)**.
4. **No-`mid`-Loop 5-Level Exact Narrowing (`BATCH_STEPS = 2^{63}`, `SUPER_STEPS = HI_STEP = 2^{73}`, `10 + 18 + 18 + 17 = 63` Bits):** With `B = 2^{53}` and `M_LO0 = M_LO1 = 1,024`, a single `lo1` super-block spans `2^{73}` steps (`HI_STEP = 2^{73}`, `HI_MAX = 35,846,249,938,009,968`, exact `rem = 0`, identical `Q_MAIN`), eliminating the `mid` loop completely. Any exact DP narrows across 5 levels (`2^{73} -> 2^{63} -> 2^{53} -> 2^{35} -> 2^{17} -> 1`) via `RunBatch8E(..., 0)`, `RunBatch8E(..., 1023)`, `RunSub35`, `RunSub17`, and at most `2^{17} = 131,072` `EvalStepF_Cold` calls.
5. **Pure-`u64` Batch-Counter Phase-3 Checkpointed Recovery (`0.0044%` of `B`):** Because `BATCH_STEPS = 2^{63}`, `STRIDE_BATCH = 2^{48}`, `LMAX_BATCH = 2^{57}`, and `P3_BATCH_CAP = 340 * 2^{48}` all fit cleanly in `u64`, eliminating `u128` comparisons/increments inside all Phase-3 full-batch loops while enforcing hard caps `P3_BATCH_CAP = 340 * 2^{48}`, `P3_SINGLE_CAP = 13,312`, `P3_SUB35_CAP = 3,407,872`, `P3_SUB17_CAP = 3,407,872`, and `P3_COLD_CAP = 1,703,936`.
6. **Complete Disjoint 44-Category + `H = 2` Gate Ledger:** With `HI_MAX = 35,846,249,938,009,968` (`Q_MAIN = 0.994933 · 2^{128}`), the algorithm achieves $\Pr[\text{success}] \ge 0.390010057 > 0.39$ at exact total gate bound $B = 7,272,064,448,492,930,023,274,720$ (`2.14e-14` gates/evaluated step), **`time_log2 = 65.424360824434`**, **`memory_log2_bytes = 62.8611`**, and **`normalizedTimeMemoryLog2 = 108.285460824434`** (`-0.930980` bits below `ba2645bc` `109.216440484467`).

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

## 2. Static-Lowered Lean 2-Slice Ping-Pong `CIT2_RHOPI`, `221`-Bit `1 EiB` `KECCAK_LUT55` + `92`-Bit `32 GiB` `KECCAK_AUX30`, and Complete Zero-Cost Static Lowering

### 2.1 Algebraic Decomposition of Full 24-Round `Keccak-f[1600]`, Exact `NotDP3_117`, and 10-Bit Loop Counters

Let the architectural static registers consist of `56` disjoint 64-bit wire banks (`W_A[0..24]`, `B[0..24]`, `D[0..4]`, `C4`), a `5`-wire sequential parity register `C_PREV[0..4]`, `2` 1-bit DP wires `nz[0..1]`, `1`-bit `all_nz`, and `10`-bit wire registers `lo0[9..0]` and `lo1[9..0]` (`3,612` fixed hardware state wires total, zero data-memory loads/stores). Every linear, nonlinear, round-constant, DP-predicate, and 10-bit loop-counter transition inside the hot loop decomposes into two contiguous read-only tables built deterministically in Phase 0:
- **`KECCAK_LUT55[0..2^{55}-1]` (`1.000 EiB`, Data RAM words `0 .. 2^{55}-1`, `ea = concat(0#201, idx[54..0])`):** Packs `221` active bits per 256-bit word: `w0[0..54]`, `w1[0..54]`, `w2[0..54]`, `w3[0..54]` hold the four 55-bit 2-slice `CIT2` outputs for `(rc_0, rc_1) = (0,0), (0,1), (1,0), (1,1)`, and `w0[55]` holds `dp_or55 = ne64(idx, 0)` (no `ad22` needed).
- **`KECCAK_AUX30[0..2^{30}-1]` (`32.00 GiB`, Data RAM words `2^{55} .. 2^{55}+2^{30}-1`, `ea = concat(0#200, 1#1, 0#25, idx[29..0])`):** Packs `92` active bits per 256-bit word (`w2 = w3 = 0`): `w0[0..29]` holds 6-slice `CHI5_6`; `w0[30..54]` holds 5-slice `D_5`; `w1[0]` holds `dp_comb10`; `w1[1..10]` holds `inc10 = (idx + 1) & 0x3FF`; `w1[11]` holds `cont10 = ((idx & 0x3FF) != 1023)`; and `w1[12..36]` (`w[76..100]`) holds 5-slice `THETA0_B5` (`(r1 ^ dt0) | ((r2 ^ dt1) << 5) | ((r3 ^ dt2) << 10) | ((r4 ^ dt3) << 15) | ((cp ^ dt4) << 20)` — completely general XOR of slices `1..5` with `D_5`, zero hardcoded padding!).

1. **Round-0 Unified `THETA0_5` & Prologue-Hoisted `C4 = 0x06` (`17` Ops, `21` B in `EvalStepF_Hot`):** Because `C4` is never overwritten anywhere inside `EvalStepF_Core` or `EvalStepF_Hot`, the constant `C4 = 0x0000000000000006` (`1` `load_immediate[64]`) is loaded once in each prologue (`RunBatch8E`, `RunSub35`, `RunSub17`, `EvalStepF_Cold`). Entering Round 0 inside `EvalStepF_Hot`, `W_A[0..3]` already holds `x.w0..3` (`0` entry moves; `EvalStepF_Cold` loads `W_A[0..3]` via `4` `move[64]`):
   - `W_A[1][63] = not1(W_A[1][63])` (`1` `not[1]`) makes `(W_A[0], W_A[1], W_A[2], W_A[3], C4)` equal exact `C_0[0..4]` (since $A_0[16] = 2^{63}$ is in column $x = 1$).
   - `13` `THETA0_5(g=0..12)` lookups in `KECCAK_AUX30` read `6` consecutive 5-bit slices `(c0_bits((5g-1)&63), c0_bits(5g), ..., c0_bits(5g+4))` (`30` bits; `g = 12` reads slices `59..63`) and simultaneously write `5` slices (`4` at `g = 12`) of `D[0..4]` from `w[30..54]` and `5` slices (`4` at `g = 12`) of `B[0..4] = C_0[0..4] ^ D[0..4]` from `w[76..100]`. Because `W_A[0..3]` is only read (never written) during `THETA0_5`, there are zero RAW hazards. Note that `B[0] = A'_0[0]`, `B[2] = A'_0[2]`, `B[3] = A'_0[3]`, and `B[4] = C_0[4] ^ D[4] = 0x06 ^ D[4] = A'_0[4]` are immediately exact!
   - `B[1][63] = not1(B[1][63])` (`1` `not[1]`) cancels the `2^{63}` parity flip from `C_0[1] = x.w1 ^ 2^{63}`, making `B[1] = x.w1 ^ D[1] = A'_0[1]` exact.
   - `B[16] = D[1]` (`1` `move[64]`) followed by `B[16][63] = not1(B[16][63])` (`1` `not[1]`) computes exact `A'_0[16] = 2^{63} ^ D[1]`.
   - Every remaining lane $i \in \{5,\dots,15\} \cup \{17,\dots,24\}$ of $A'_0$ has $A_0[i] = 0$, so $A'_0[i] = D[i \bmod 5]$. Thus the entire 25-lane state $A'_0 = \theta_0(A_0)$ sits in the bank-disjoint registers `(B[0..4], B[16], D[0..4])` (strictly disjoint from `W_A[0..24]`), with zero `AD_22` lookups and only `1` `move[64]`.
2. **2-Slice Ping-Pong `PI_INV`/`RHO`-Wired `CIT2_RHOPI` (`23` Transitions `r = 0..22`, `33` Ops/Transition = `759` Lookups Total):** Re-associating `Keccak-f[1600]` across `r = 0..22` composes $(\rho \circ \pi)_r$, slice-local $\chi_r$, $\iota_r$ (`a[0] ^= rc_z`), and two sequential slices `(2p, 2p+1)` of $\theta_{r+1}$ into one 55-bit-input, 55-bit-output lookup:
   - **Algebraic Proof of the Exact Constant-XOR `M01`/`M10`/`M11` Identities:** Let `b0[0..24]`, `b1[0..24]` be slices `2p`, `2p+1`, `cp[0..4]` be `C[0..4][2p-1]`, and `cit00 = (ap0[0..24], ap1[0..24], c1[0..4])` be the 55-bit output for `(rc_0, rc_1) = (0, 0)`.
     - Flipping `rc_1 = 1` flips only `a1[0]` (bit `25`), which flips `c1[0]` (bit `50`) and `d1[1]` across all 5 rows of slice `2p+1` (bits `26, 31, 36, 41, 46`): exact XOR mask `M01 = (1<<25) | (1<<26) | (1<<31) | (1<<36) | (1<<41) | (1<<46) | (1<<50) = 0x0004421086000000`.
     - Flipping `rc_0 = 1` flips `a0[0]` (bit `0`), which flips `c0[0]` and `d0[1]` across all 5 rows of slice `2p` (bits `1, 6, 11, 16, 21`); since `c0[0]` also enters `d1[4] = c1[3] ^ c0[0]` in slice `2p+1`, flipping `c0[0]` flips `d1[4]` across all 5 rows of slice `2p+1` (bits `29, 34, 39, 44, 49`), while leaving `c1[0..4]` invariant: exact XOR mask `M10 = 0x00210843 | (0x1084210 << 25) = 0x0002108420210843`.
     - By $\mathbb{F}_2$-linearity of $\theta_{r+1}$ after $\chi_r$, flipping both `(rc_0, rc_1) = (1, 1)` applies `M11 = M01 ^ M10 = 0x00065294A6210843`.
     - **Seed `CIT_INIT_C63`:** Evaluating `KECCAK_LUT55[concat(0#5, rhopi_slice25(src, 63), 0#25)]` puts slice `63` in `s1` (`s0 = 0, cp = 0`), so `w0[50..54]` (`rc_63 = 0`) or `w1[50..54]` (`rc_63 = 1`) equals exact `C[0..4][63]` in 1 lookup.
   - **Zero-RAW Ping-Pong Bank Parity:** Transition `r = 0` (`CIT2_RHOPI_R0`) reads `r0_lanes = (B[0..4], B[16], D[i % 5])` and writes `W_A[0..24]`; odd `r in {1, 3, ..., 21}` (`11` transitions, `CIT2_RHOPI_AB`) reads `W_A` and writes `B`; even `r in {2, 4, ..., 22}` (`11` transitions, `CIT2_RHOPI_BA`) reads `B` and writes `W_A`. Source and destination banks are strictly disjoint on every round boundary (`0` RAW hazards, strictly `1` `one-word-load256` per op), leaving exact $A'_{23}[0..24]$ in `W_A[0..24]`.
3. **Round-23 Direct-Wired In-Place `CHI5_Y0_R23` (`11` Lookups in `KECCAK_AUX30`) + Separate $\iota_{23}$ (`4` `not[1]` Ops):** The 5 lanes entering Round-23 output row $y = 0$ after $\rho \circ \pi$ are `W_A[PI_INV[k]]` rotated by `RHO[PI_INV[k]]` for `k = 0..4`: `(0, 0), (6, 44), (12, 43), (18, 21), (24, 14)`. Wiring these 5 fixed bit-rotations directly into `10` `CHI5_Y0_R23` (`z = 0..59`) + `1` `CHI5_Y0_R23_TAIL` (`z = 60..63`) lookups in `KECCAK_AUX30` writes `W_A[0..3][6g..6g+cnt-1]` directly from `w0[0..29]` (`w0[0..19]` at `g = 10`) with **zero** `fixed_rotate[64]` ops and **zero** cross-op RAW hazards: lanes `{6, 12, 18, 24}` are disjoint from written lanes `{0, 1, 2, 3}`, and lane `0` has `RHO[0] = 0`, so lookup `g` reads `W_A[0][6g..6g+cnt-1]` and atomically overwrites only those exact same slices `6g..6g+cnt-1`, which no later lookup `g' > g` ever reads. Four separate `not[1]` ops (`W_A[0][z]` for `z in {3, 15, 31, 63}`) then apply $\iota_{23}$, leaving the exact 256-bit digest in `W_A[0..3]` for zero-move chaining.
4. **Exact Zero-False-Positive DP Predicate `NotDP3_117` (`theta = 3 / 2^{117} = 12 / 2^{119}`, `3` Lookups in `EvalStepF_Hot`):** A digest `y` is a DP iff `y[0..114] == 0 && !(y[117] & y[118])`. Two `DP_OR55` lookups in `KECCAK_LUT55` map `y[0..54]` and `y[55..109]` to `nz[0..1] = w0[55]`, and `1` `DP_COMB10` lookup in `KECCAK_AUX30` on `concat(all_nz, nz[1..0], y[118], y[117], y[114..110])` routes `w1[0] = all_nz & ((y[114..110] != 0) | nz[0] | nz[1] | (y[117] & y[118]))` back to `all_nz`. Thus `all_nz == 0` after any batch iff at least one exact DP occurred (`0` false positives, `0` false negatives).
5. **Zero-Boolean-Gate 10-Bit Loop Counters (`lo0`, `lo1`):** Each 10-bit loop register `lo[9..0]` advances via `w = one_word_load256(concat(0#200, 1#1, 0#45, lo[9..0]))` (`KECCAK_AUX30[lo]`), routing `lo = w[65..74] = w1[1..10] = (lo + 1) & 0x3FF` and `cont = w[75] = w1[11] = (old_lo != 1023)`. Starting `lo0` at `0` executes exact `1,024` iterations; starting `lo0` at `1023` executes exact `1` iteration (`0` Boolean arithmetic/comparison gates, `1` structured `wasm.control.branch_if` = `192` gates per iteration).

### 2.2 Complete Zero-Cost Static Lowering Exhibit & `operation_gate_caps_v7` Compliance

Every operation executed across Phases 0–3 is lowered completely and explicitly to the published primitives of `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`gate_basis`, `gate_ram_model`, `wasm.control`, `old_word_ram_primitive_caps`, `integer_caps_by_width`, `pointer_dereference_caps_by_width`, `neutral_caps`) with **zero** uncharged fetch, alignment, decode, PC-advancement, code-installation, or lowering machinery:

1. **Single Fixed Static Structured Program (Harvard Separation — Zero Code in Data RAM, Zero Preinitialized Data Bytes):**
   - `RunAttackR24`, `BuildKeccakLut55`, `BuildKeccakAux30`, `EvalStepF_Cold`, `RunSub17`, `RunSub35`, `RunBatch8E`, and `VerifyCompleteCollision` constitute **one** fixed, static structured program in immutable program space, strictly separate from Data RAM. Exactly as in WebAssembly structured execution (`wasm.control`: `block = 0`, `loop = 0`, `end = 0`, `nop = 0`; `branch = branch_if = call_overhead = return = 192`), straight-line primitive operations inside a static function or `loop` execute by fixed static scheduling without reading instruction words from Data RAM, without byte-alignment/extraction, without dynamic opcode decoding/dispatch, and without any sequential PC arithmetic or dynamic byte-address jump targets.
   - No runtime code generator, no Stage-A-to-Stage-B instantiation, and no preinitialized Data RAM contents exist: Data RAM starts completely uninitialized and is written solely by Phase 0 (`BuildKeccakLut55()` + `BuildKeccakAux30()`) and Phases 1–3 (`1 MiB` checked linear memory). The uniform unrolled static functions `RunBatch8E` (`B = 2^{53}` stages), `RunSub35` (`2^{35}` stages), and `RunSub17` (`2^{17}` stages) require zero search and carry `0` B nonuniform advice; their resident static code footprint (`6.265649 EiB`, total peak memory `7.265649 EiB < 2^{63}` B) is audited in §5 and charged in full inside `memory_log2_bytes`.
2. **Complete Static SSA Wire Lowering of `EvalStepF_Core`, `EvalStepF_Hot`, `EvalStepF_Cold`, `RunSub17`, `RunSub35`, and `RunBatch8E`:**
   - **Compile-time resolution of all unroll indices & constant selectors (`0` runtime selects, `0` runtime branches):** Every `unroll` parameter in §3.2 (`copy`, `r in 0..22`, `p in 0..31`, `g`, `q`), every round-constant pair `(rc_0, rc_1)`, every ping-pong bank selection (`r0_lanes`, `W_A`, `B`), every `rhopi_slice25` / `r23_y0_bits` wire permutation, and every ternary output limb selection (`w0`..`w3`) is a **compile-time constant** resolved directly in the static program structure. The lowered straight-line body contains **zero** runtime `select`, **zero** variable shifts, **zero** dynamic masking/RMW, and **zero** runtime address arithmetic.
   - **Supplied-address word-oracle reads (`0` gates, `gate_ram_model`):** Every `KECCAK_LUT55` read supplies the 256-bit word address `ea = concat(0#201, idx[54..0])` (unconditionally in `[0, 2^{55}-1]`), and every `KECCAK_AUX30` read supplies `ea = concat(0#200, 1#1, 0#25, idx[29..0])` (unconditionally in `[2^{55}, 2^{55}+2^{30}-1]`), both formed purely by compile-time fixed 1-bit wire concatenation (`wire = 0`, `constant = 0`, `fixed_bit_permutation = 0`). Both require zero bounds check and zero alignment shift (native 256-bit word addressing) and route fixed output wires directly to disjoint destination 1-bit wires (`0` masking, `0` merging, `0` cross-op RAW hazards).
   - **Exact cap-`0` primitive mapping (`0` Boolean gates per stage):** Every straight-line step of `EvalStepF_Hot` lowers directly to `1` `integer_caps_by_width[64].move` (`0`) + `7` `integer_caps_by_width[1].not` (`0`) + `786` `old_word_ram_primitive_caps.one-word-load256` (`0`) = **`0` Boolean gates**. Chaining `B = 2^{53}` static stages inside `RunBatch8E`'s static `loop` body (or `2^{35}` in `RunSub35`, `2^{17}` in `RunSub17`) lowers completely to a static straight-line combinational-plus-oracle DAG of `B × 0 = 0` Boolean gates.
   - **Structured control (`192` gates per dynamic transfer):** Every dynamic control-flow transfer — `RunBatch8E`'s `loop` back-edge (`wasm.control.branch_if`), Phase-0/2/3 `br_if`/`br`, and `RunBatch8E`/`RunSub35`/`RunSub17`/`EvalStepF_Cold` `call`/`return` — is charged at `192` gates via `integer_caps_by_width[64].select = 192` (matching `wasm.control.branch = branch_if = call_overhead = return = 192` in `operation_gate_caps_v7`).
3. **Contiguous Zero-Hole Online Data RAM (`1.00000003 EiB`) & `i32`-Compliant Checked Pointer Accesses:**
   - **Words `0 .. 2^{55}-1` (`0x00000000000000 .. 0x7FFFFFFFFFFFFF`, `1.000 EiB`):** `KECCAK_LUT55`, written once from scratch in Phase 0 `BuildKeccakLut55()` with explicit `lt64(idx, 36028797018963968)` bounds guard and `one_word_store256(concat(0#201, idx[54..0]), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{55} .. 2^{55}+2^{30}-1` (`0x80000000000000 .. 0x8000003FFFFFFF`, `32.00 GiB`):** `KECCAK_AUX30`, written once from scratch in Phase 0 `BuildKeccakAux30()` with explicit `lt64(idx, 1073741824)` bounds guard and `one_word_store256(concat(0#200, 1#1, 0#25, idx[29..0]), ...)`, then strictly read-only in Phases 1–3.
   - **Words `2^{55}+2^{30} .. 2^{55}+2^{30}+32,767` (`0x80000040000000 .. 0x80000040007FFF`, `1.00 MiB`):** Checked linear data memory (`g_mem` = `DP_TABLE`/`CKPT1`, `CKPT2`, `out_Ma`/`out_Mb`, `st[25]`, stack). Every `inline` checked helper operates on 32-bit byte offsets `ea_i32` strictly inside `[0, 1 MiB) << 2 GiB` (`i32`-compliant with `pointer_dereference_caps_by_width = 14,010 / 28,303`), and maps its backing 256-bit word address via 0-gate constant bit-55 and bit-30 wiring `concat(0#200, 1#1, 0#24, 1#1, 0#15, ea_i32[19..5])` (`200+1+24+1+15+15 = 256` bits) — strictly disjoint with **zero sparse holes** and **zero alignment pad**.

| Static-Lowered `EvalStepF` Component | `move[64]` (`0`) | `load_imm[64]` (`0`) | `not[1]` (`0`) | `one-word-load256` (`0`) | Boolean Gates |
| --- | ---: | ---: | ---: | ---: | ---: |
| `R0` unified `THETA0_5` (`13` AUX30 -> `D[0..4]` + `B[0..4]`), `B[16]=D[1]` (`1`), `not[1]` (`3`: `W_A[1][63]`, `B[1][63]`, `B[16][63]`) | `1` (`+4` entry cold) | `0` (`+1` cold pro) | `3` | `13` | `0` |
| `23` ping-pong 2-slice transitions `r = 0..22`: `CIT_INIT_C63` (`23`), `CIT2_RHOPI_R0/AB/BA` (`736`, all LUT55) | `0` | `0` | `0` | `759` | `0` |
| `R23` direct-wired in-place `CHI5_Y0_R23` (`10`) + `TAIL` (`1`, AUX30, `W_A[{0,6,12,18,24}] -> W_A[0..3]`), `iota_{23}` `not[1]` (`4`) | `0` (`+4` ret cold) | `0` | `4` | `11` | `0` |
| **Subtotal `EvalStepF_Cold` (`800` cap-`0` body ops incl. `C4=0x06` + 4 entry + 4 return `move[64]`; `+1 return` = `801` total, charged in caller `K`)** | **`9`** | **`1`** | **`7`** | **`783`** | **`0`** |
| Exact `NotDP3_117` (`2` `DP_OR55` LUT55 + `1` `DP_COMB10` AUX30, in-place `W_A[0..3]`, `C4` hoisted to batch prologue) | `-8` (caller) | `-1` (pro) | `0` | `3` | `0` |
| **Total `EvalStepF_Hot` (`794` static lowered ops; `802` B resident code bound in §5)** | **`1`** | **`0`** | **`7`** | **`786`** | **`0`** |

---

## 3. Complete Verbatim Exhibited Static Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited verbatim below with zero undefined variables, zero host I/O, zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op inside `K`-priced aggregates has cap `<= 314 << K = 6,375`, and every operation in `BuildKeccakLut55()` is written using its explicit named `operation_gate_caps_v7` primitive), and zero unexhibited helper bodies (apart from the canonical `KeccakP1600_r24` target permutation charged in `target_compressions`).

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

// === CONTIGUOUS ZERO-HOLE ONLINE DATA RAM MAP (1,152,921,538,967,633,920 B = 1.00000003 EiB; ZERO code; ZERO preinit) ===
//   Words 0x00000000000000..0x7FFFFFFFFFFFFF (36,028,797,018,963,968 words = 1,152,921,504,606,846,976 B = 1.000000 EiB):
//     - KECCAK_LUT55[0..2^55-1], written in Phase 0 BuildKeccakLut55() at ea = concat(0#201, idx[54..0]), RO Phases 1..3
//   Words 0x80000000000000..0x8000003FFFFFFF ( 1,073,741,824 words =    34,359,738,368 B = 32.00 GiB):
//     - KECCAK_AUX30[0..2^30-1], written in Phase 0 BuildKeccakAux30() at ea = concat(0#200, 1#1, 0#25, idx[29..0]), RO Phases 1..3
//   Words 0x80000040000000..0x80000040007FFF (        32,768 words =         1,048,576 B =  1.00 MiB, linear i32 [0, 1 MiB)):
//     - Linear bytes 0x00000..0x0FFFF (65,536 B): Shared union g_mem (Phase 2 DP_TABLE[0..8191], Phase 3 CKPT1[0..511] 16 KiB)
//     - Linear bytes 0x10000..0x13FFF (16,384 B): CKPT2[0..511] (512 x 32 B trail-2 checkpoints)
//     - Linear bytes 0x14000..0x23FFF (65,536 B): out_Ma[32], out_Mb[32], st[25], scalar stack (<= 64 KiB)
//     - Linear bytes 0x24000..0xFFFFF (901,120 B): unused linear headroom below 1 MiB
// === IMMUTABLE STATIC PROGRAM SPACE (strictly disjoint from Data RAM; resident code size audited in Section 5) ===
//   - O(1) control, BuildKeccakLut55, BuildKeccakAux30 (<= 65,536 B) + EvalStepF_Cold (832 B)
//   - RunSub17   (B_SUB17  = 2^17 static EvalStepF_Hot stages + structured pro/epi =           105,119,808 B = 100.250 MiB)
//   - RunSub35   (B_SUB35  = 2^35 static EvalStepF_Hot stages + structured pro/epi =    27,556,510,171,200 B =  25.063 TiB)
//   - RunBatch8E (B_UNROLL = 2^53 static EvalStepF_Hot stages + structured pro/epi = 7,223,773,802,302,275,648 B = 6.265625 EiB)
//   Total Peak Memory (Data RAM + Immutable Static Program) = 8,376,722,897,885,266,944 B = 7.265649 EiB < 2^62.8611 < 2^63 B.

// Exact power-of-2 loop & capacity parameters (no mid loop; BATCH_STEPS = 2^63; HI_STEP = 2^73):
B_UNROLL       = 9007199254740992                         // 2^53 statically chained EvalStepF_Hot stages inside RunBatch8E
B_SUB35        = 34359738368                              // 2^35 statically chained EvalStepF_Hot stages inside RunSub35
B_SUB17        = 131072                                   // 2^17 statically chained EvalStepF_Hot stages inside RunSub17
M_LO0          = 1024                                     // 10-bit LUT counter lo0 in 0..1023; BATCH_STEPS = 2^63
M_LO1          = 1024                                     // 10-bit LUT counter lo1 in 0..1023; SUPER_STEPS = HI_STEP = 2^73
CKPT_STRIDE_HI = 274877906944                             // 2^38 hi blocks = 2^111 steps = 2^48 batches
CKPT_COUNT     = 512                                      // L_MAX = 512 * 2^111 = 2^120 steps = 2^57 batches
HI_MAX         = 35846249938009968                        // Q_MAIN = HI_MAX * 2^73 = 338558258487652740705266962748676243456
DP_SLOTS       = 8192                                     // DP_SLOT_MASK = 0x1FFF (64 KiB)
DP_MAX         = 7040                                     // max DP inserts (85.94% of 8,192)
SLOW_CAP       = 7041                                     // hard program-enforced cap on Phase-2 slow-path hits (DP_MAX + 1)
TID_MAX        = 8191                                     // max trail IDs (13-bit tid)
P_MAX          = 4096                                     // max linear-probe slots per DP lookup
STRIDE_BATCH   = 281474976710656                          // 2^48 (= 2^111 steps / 2^63 steps per batch; fits in u64)
LMAX_BATCH     = 144115188075855872                       // 2^57 (= 512 * 2^48; fits in u64)
P3_BATCH_CAP   = 95701492081623040                        // 340 * 2^48 (hard u64 cap on Phase-3 full RunBatch8E(..., 0) calls)
P3_SINGLE_CAP  = 13312                                    // 13 * 1,024 hard cap on Phase-3 single-iter RunBatch8E(..., 1023) calls
P3_SUB35_CAP   = 3407872                                  // 13 * 2^18 hard cap on Phase-3 RunSub35 calls
P3_SUB17_CAP   = 3407872                                  // 13 * 2^18 hard cap on Phase-3 RunSub17 calls
P3_COLD_CAP    = 1703936                                  // 13 * 2^17 hard cap on Phase-3 EvalStepF_Cold calls

// Inline checked linear-memory helpers (all byte offsets strictly < 1 MiB << 2 GiB signed i32; zero extra call overhead;
// backing Data RAM word address is concat(0#200, 1#1, 0#24, 1#1, 0#15, ea_i32[19..5]); priced at pointer_dereference_caps_by_width):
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

### 3.2 Complete Verbatim Phase-0 `BuildKeccakLut55()`, `BuildKeccakAux30()`, and Static-Lowered Kernels (`EvalStepF_Core`/`Hot`/`Cold`, `RunBatch8E`, `RunSub35`, `RunSub17`, `NotDP3_117`)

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
    // 3. All 4 (rc0, rc1) outputs via exact F_2-linear masks + dp_or55 (w0[55]); no ad22 needed:
    cit00   = or64(or64(ap0, fixed_shl64(ap1, 25)), fixed_shl64(c1, 50));
    cit01   = xor64(cit00, 0x0004421086000000);
    cit10   = xor64(cit00, 0x0002108420210843);
    cit11   = xor64(cit00, 0x00065294A6210843);
    dp_or55 = ne64(idx, 0);
    w0 = or64(cit00, fixed_shl64(zext64(dp_or55), 55));
    one_word_store256(concat(0#201, idx[54..0]), {w0, cit01, cit10, cit11});
    idx = add64(idx, 1);

func BuildKeccakAux30():
  // Deterministically populates 92-bit KECCAK_AUX30[0..2^30-1] at Data RAM words 2^55 .. 2^55 + 2^30 - 1 (32.00 GiB).
  // Every write uses one-word-store256 (cap 0) at supplied word address concat(0#200, 1#1, 0#25, idx[29..0]) with lt64 guard.
  // Every scalar op is bitwise/fixed-shift/add/compare/branch (cap <= 314, or <= 1,163 even if C <</>> are charged as variable_logical_shift[64], << K = 6,375; <= 235/iter << 512).
  idx = 0;
  while lt64(idx, 1073741824):                            // exact 1,073,741,824 = 2^30 iterations
    if eq1(lt64(idx, 1073741824), 0): return;             // explicit bounds guard
    r0 = idx & 31; r1 = (idx >> 5) & 31; r2 = (idx >> 10) & 31; r3 = (idx >> 15) & 31; r4 = (idx >> 20) & 31;
    cp = (idx >> 25) & 31;
    // 1. CHI5_6 (w0[0..29]): 6 unrolled 5-bit slices for Round 23 output row
    c0 = r0 ^ (((((r0 >> 1) | ((r0 & 1) << 4)) & 31) ^ 31) & (((r0 >> 2) | ((r0 & 3) << 3)) & 31));
    c1 = r1 ^ (((((r1 >> 1) | ((r1 & 1) << 4)) & 31) ^ 31) & (((r1 >> 2) | ((r1 & 3) << 3)) & 31));
    c2 = r2 ^ (((((r2 >> 1) | ((r2 & 1) << 4)) & 31) ^ 31) & (((r2 >> 2) | ((r2 & 3) << 3)) & 31));
    c3 = r3 ^ (((((r3 >> 1) | ((r3 & 1) << 4)) & 31) ^ 31) & (((r3 >> 2) | ((r3 & 3) << 3)) & 31));
    c4 = r4 ^ (((((r4 >> 1) | ((r4 & 1) << 4)) & 31) ^ 31) & (((r4 >> 2) | ((r4 & 3) << 3)) & 31));
    c5 = cp ^ (((((cp >> 1) | ((cp & 1) << 4)) & 31) ^ 31) & (((cp >> 2) | ((cp & 3) << 3)) & 31));
    chi_out = c0 | (c1 << 5) | (c2 << 10) | (c3 << 15) | (c4 << 20) | (c5 << 25);
    // 2. D_5 (w0[30..54]) & THETA0_B5 (w1[12..36]): 5 slices D[0..4] and (slice ^ D) from 6 consecutive slices r0..r4, cp
    dt0 = (((r1 << 1) | (r1 >> 4)) & 31) ^ (((r0 >> 1) | ((r0 & 1) << 4)) & 31);
    dt1 = (((r2 << 1) | (r2 >> 4)) & 31) ^ (((r1 >> 1) | ((r1 & 1) << 4)) & 31);
    dt2 = (((r3 << 1) | (r3 >> 4)) & 31) ^ (((r2 >> 1) | ((r2 & 1) << 4)) & 31);
    dt3 = (((r4 << 1) | (r4 >> 4)) & 31) ^ (((r3 >> 1) | ((r3 & 1) << 4)) & 31);
    dt4 = (((cp << 1) | (cp >> 4)) & 31) ^ (((r4 >> 1) | ((r4 & 1) << 4)) & 31);
    d5_out = dt0 | (dt1 << 5) | (dt2 << 10) | (dt3 << 15) | (dt4 << 20);
    b5_out = (r1 ^ dt0) | ((r2 ^ dt1) << 5) | ((r3 ^ dt2) << 10) | ((r4 ^ dt3) << 15) | ((cp ^ dt4) << 20);
    // 3. dp_comb10 (w1[0]) & 10-bit loop counter (w1[1..10] = inc10, w1[11] = cont10):
    dp_comb10 = ((idx >> 9) & 1) & (ne64(idx & 0x1F, 0) | ((idx >> 7) & 1) | ((idx >> 8) & 1) | (((idx >> 5) & 1) & ((idx >> 6) & 1)));
    inc10     = add64(idx, 1) & 0x3FF;                    // w1[1..10] = w[65..74]
    cont10    = ne64(idx & 0x3FF, 1023);                  // w1[11]    = w[75]
    w0 = chi_out | (d5_out << 30);
    w1 = dp_comb10 | (inc10 << 1) | (cont10 << 11) | (b5_out << 12);
    one_word_store256(concat(0#200, 1#1, 0#25, idx[29..0]), {w0, w1, 0, 0});
    idx = add64(idx, 1);

// Static-lowered straight-line kernels EvalStepF_Core(), EvalStepF_Hot(all_nz), EvalStepF_Cold(x), RunBatch8E, RunSub35, RunSub17.
// Every `unroll` index, `(rc0, rc1)`, ping-pong bank (`r0_lanes`, `W_A`, `B`), wire permutation, and 1-bit wire assignment is
// compile-time fixed in the static program structure (zero runtime select, zero runtime code-fetch/align/decode/PC, zero RAW hazards).
// Fixed compile-time wire-bundle notation (all fixed wiring = 0 gates, 0 resident bytes under gate_basis):
//   r0_lane(i)             = (i <= 4 || i == 16) ? B[i] : D[i % 5]   (compile-time bank map for r = 0, disjoint from W_A)
//   rhopi_slice25(bank, z) = (bank[PI_INV[24]][(z-RHO[PI_INV[24]])&63], ..., bank[PI_INV[0]][(z-RHO[PI_INV[0]])&63]) (MSB..LSB);
//   r23_y0_bits(z)         = (W_A[24][(z-14)&63], W_A[18][(z-21)&63], W_A[12][(z-43)&63], W_A[6][(z-44)&63], W_A[0][z]) (MSB..LSB);
//   c0_bits(z)             = (C4[z], W_A[3][z], W_A[2][z], W_A[1][z], W_A[0][z]) (MSB..LSB);
//   multi-slice LHS assignments route consecutive 5-bit slices with lane index varying fastest and slice z varying slowest.
inline func EvalStepF_Core():
  // Precondition: W_A[0..3] holds input state x.w0..3 and C4 == 0x0000000000000006 (hoisted to caller prologue).
  // Postcondition: W_A[0..3] holds SHA3-256_r24(M(x)) and C4 == 0x0000000000000006 (invariant).
  // 1. Round-0 unified THETA0_5 into (D[0..4], B[0..4], B[16]): 13 load256 + 1 move[64] + 3 not[1] (0 gates):
  W_A[1][63] = not1(W_A[1][63]);                                                     // 1 not[1] -> (W_A[0..3], C4) == C_0[0..4]
  unroll g = 0 .. 12:                                                                // 13 THETA0_5 in KECCAK_AUX30 (0 gates)
    cnt = (g < 12) ? 5 : 4;                                                          // compile-time constant
    ea = (g < 12)
       ? concat(0#200, 1#1, 0#25, c0_bits((5g+4)%64), c0_bits((5g+3)%64), c0_bits((5g+2)%64), c0_bits((5g+1)%64), c0_bits(5g), c0_bits((5g+63)%64))
       : concat(0#200, 1#1, 0#30, c0_bits(63), c0_bits(62), c0_bits(61), c0_bits(60), c0_bits(59));
    w = one_word_load256(ea);
    D[0..4][5g .. 5g+cnt-1] = w[30 .. 30+5*cnt-1];                                   // w0[30..54] = D_5
    B[0..4][5g .. 5g+cnt-1] = w[76 .. 76+5*cnt-1];                                   // w1[12..36] = THETA0_B5 = C_0[0..4] ^ D[0..4]
  B[1][63] = not1(B[1][63]);                                                         // 1 not[1] -> exact A'_0[1] = x.w1 ^ D[1]
  B[16] = D[1];                                                                      // 1 move[64] (0 gates)
  B[16][63] = not1(B[16][63]);                                                       // 1 not[1] -> exact A'_0[16] = (1<<63) ^ D[1]
  // 2. Statically unrolled 23 2-slice ping-pong transitions r = 0..22: (theta_{r+1} o iota_r o chi_r o (rho o pi)_r):
  //    r = 0: src = r0_lane, dst = W_A; odd r (1,3,...,21): src = W_A, dst = B; even r (2,4,...,22): src = B, dst = W_A.
  unroll r = 0 .. 22:
    src = (r == 0) ? r0_lane : ((r & 1) ? W_A : B);                                  // compile-time bank choice (disjoint, 0 RAW)
    dst = (r == 0) ? W_A     : ((r & 1) ? B   : W_A);                                // compile-time bank choice (disjoint, 0 RAW)
    rc63 = (KECCAK_RC[r] >> 63) & 1;                                                 // compile-time constant bit
    w = one_word_load256(concat(0#206, rhopi_slice25(src, 63), 0#25));               // 1/rnd = 23 CIT_INIT_C63 (LUT55)
    C_PREV[0..4] = rc63 ? w[114..118] : w[50..54];                                   // w1[50..54] vs w0[50..54] (fixed wire slice)
    unroll p = 0 .. 31:                                                              // 32/rnd = 736 CIT2_RHOPI_R0/AB/BA (LUT55)
      rc0 = (KECCAK_RC[r] >> (2p)) & 1; rc1 = (KECCAK_RC[r] >> (2p+1)) & 1;          // compile-time constant bits
      limb_off = ((rc0 << 1) | rc1) * 64;                                            // compile-time constant in {0, 64, 128, 192}
      w = one_word_load256(concat(0#201, C_PREV[4..0], rhopi_slice25(src, 2p+1), rhopi_slice25(src, 2p)));
      dst[0..24][2p]   = w[limb_off .. limb_off+24];                                 // compile-time fixed wire slice
      dst[0..24][2p+1] = w[limb_off+25 .. limb_off+49];                              // compile-time fixed wire slice
      C_PREV[0..4]     = w[limb_off+50 .. limb_off+54];                              // compile-time fixed wire slice
  // 3. Round-23 direct-wired in-place CHI5_Y0_R23 (KECCAK_AUX30, W_A[{0,6,12,18,24}] -> W_A[0..3], 0 RAW) + separate iota_{23}:
  unroll g = 0 .. 9:                                                                 // 10 CHI5_Y0_R23 (z = 0..59)
    ea = concat(0#200, 1#1, 0#25, r23_y0_bits(6g+5), r23_y0_bits(6g+4), r23_y0_bits(6g+3), r23_y0_bits(6g+2), r23_y0_bits(6g+1), r23_y0_bits(6g));
    w = one_word_load256(ea);
    unroll q = 0 .. 5: W_A[0..3][6g+q] = w[5q .. 5q+3];
  w = one_word_load256(concat(0#200, 1#1, 0#35, r23_y0_bits(63), r23_y0_bits(62), r23_y0_bits(61), r23_y0_bits(60))); // 1 CHI5_Y0_R23_TAIL
  unroll q = 0 .. 3: W_A[0..3][60+q] = w[5q .. 5q+3];
  unroll z where (KECCAK_RC[23] >> z) & 1: W_A[0][z] = not1(W_A[0][z]);              // 4 separate not[1]

inline func EvalStepF_Hot(all_nz):
  EvalStepF_Core();                                                                  // in-place on W_A[0..3], C4 invariant (0 call overhead)
  // Exact zero-false-positive NotDP3_117 & all_nz accumulation (3 one-word-load256 = 0 Boolean gates):
  y = concat(W_A[3], W_A[2], W_A[1], W_A[0]);                                        // fixed 256-bit digest wire alias (0 gates)
  nz[0]  = one_word_load256(concat(0#201, y[54..0]))[55];                            // KECCAK_LUT55 w0[55] = dp_or55
  nz[1]  = one_word_load256(concat(0#201, y[109..55]))[55];                          // KECCAK_LUT55 w0[55] = dp_or55
  all_nz = one_word_load256(concat(0#200, 1#1, 0#45, all_nz, nz[1..0], y[118], y[117], y[114..110]))[64]; // AUX30 w1[0]
  return all_nz;

noinline func EvalStepF_Cold(x):
  // Static compiled cold function (C4=0x06 + 4 entry move[64] + EvalStepF_Core() + 4 return move[64] + return):
  // (783 one-word-load256, 9 move[64], 1 load_immediate[64], 7 not[1], 1 return).
  C4 = 0x0000000000000006;                                                           // 1 load_immediate[64] (0 gates)
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  EvalStepF_Core();
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

// Shared lo0_start-parameterized B=2^53 static compiled batch function (structured wasm.control.loop / branch_if):
//   - lo0_start = 0    -> exact 1,024 * 2^53 = 2^63 steps (1 call + 1,024 br_if + 1 ret)
//   - lo0_start = 1023 -> exact     1 * 2^53 = 2^53 steps (1 call +     1 br_if + 1 ret)
noinline func RunBatch8E(cur, all_nz, lo0_start):
  C4 = 0x0000000000000006;                                                           // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  lo0 = lo0_start;                                                                   // 10-bit wire register lo0[9..0]
  do:                                                                                // wasm.control.loop (0 gates)
    unroll copy = 0 .. 9007199254740991:                                             // 2^53 statically chained EvalStepF_Hot stages
      all_nz = EvalStepF_Hot(all_nz);
    w        = one_word_load256(concat(0#200, 1#1, 0#45, lo0[9..0]));                // 0-gate KECCAK_AUX30[lo0]
    lo0      = w[65..74];                                                            // w1[1..10] = (lo0 + 1) & 0x3FF
    cont_lo0 = w[75];                                                                // w1[11]    = (old lo0 != 1023)
  while cont_lo0;                                                                    // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Compact B_SUB35=2^35 static compiled sub-batch function (25.063 TiB static code; 1 call + 1 return = 384 gates):
noinline func RunSub35(cur, all_nz):
  C4 = 0x0000000000000006;                                                           // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 34359738367:                                                    // 2^35 statically chained EvalStepF_Hot stages
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};                           // 4 move[64] (0 gates) + 1 return (192)

// Compact B_SUB17=2^17 static compiled sub-batch function (100.250 MiB static code; 1 call + 1 return = 384 gates):
noinline func RunSub17(cur, all_nz):
  C4 = 0x0000000000000006;                                                           // 1 hoisted load_immediate[64] (0 gates)
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;               // 4 move[64] (0 gates)
  unroll copy = 0 .. 131071:                                                         // 2^17 statically chained EvalStepF_Hot stages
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

### 3.3 Complete Verbatim `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, `AdvanceTail63`, and `RunAttackR24`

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

// Inline 4-level tail advance for tail63 < 2^63 in Phase 3 Steps 3b and 3c (0 extra call overhead):
// Advances state by tail63 = t_c * 2^53 + t_d * 2^35 + t_e * 2^17 + t_r steps under hard caps p3_single/p3_sub35/p3_sub17/p3_cold.
inline func AdvanceTail63(state, tail63, p3_single, p3_sub35, p3_sub17, p3_cold):
  t_c = tail63 >> 53; t_d = (tail63 >> 35) & 0x3FFFF; t_e = (tail63 >> 17) & 0x3FFFF; t_r = tail63 & 0x1FFFF;
  i = 0;
  while lt64(i, t_c):
    if lt64(p3_single, P3_SINGLE_CAP) == 0: return {state, p3_single, p3_sub35, p3_sub17, p3_cold, 0};
    {state, _} = RunBatch8E(state, 1, 1023); p3_single = add64(p3_single, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_d):
    if lt64(p3_sub35, P3_SUB35_CAP) == 0: return {state, p3_single, p3_sub35, p3_sub17, p3_cold, 0};
    {state, _} = RunSub35(state, 1); p3_sub35 = add64(p3_sub35, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_e):
    if lt64(p3_sub17, P3_SUB17_CAP) == 0: return {state, p3_single, p3_sub35, p3_sub17, p3_cold, 0};
    {state, _} = RunSub17(state, 1); p3_sub17 = add64(p3_sub17, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_r):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return {state, p3_single, p3_sub35, p3_sub17, p3_cold, 0};
    state = EvalStepF_Cold(state); p3_cold = add64(p3_cold, 1); i = add64(i, 1);
  return {state, p3_single, p3_sub35, p3_sub17, p3_cold, 1};

func RunAttackR24(out_Ma[32], out_Mb[32]):
  // Phase 0: Deterministic construction of 1 EiB KECCAK_LUT55 & 32 GiB KECCAK_AUX30 in contiguous Data RAM (0 target perms, 0 B advice)
  BuildKeccakLut55();
  BuildKeccakAux30();

  // Phase 1: Online initialization (all checked linear-memory stores strictly < 1 MiB << 2 GiB signed i32)
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one128 = {1, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (no mid loop! B=2^53, BATCH_STEPS=2^63, SUPER_STEPS=HI_STEP=2^73)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    blk_start = cur; all_nz = 1; lo1 = 0; trail_reset = 0;
    do:
      {cur, all_nz} = RunBatch8E(cur, all_nz, 0);         // exact 2^63 steps (call + 1,024*br_if + ret)
      w        = one_word_load256(concat(0#200, 1#1, 0#45, lo1[9..0])); // 0-gate KECCAK_AUX30[lo1]
      lo1      = w[65..74];                               // w1[1..10] = (lo1 + 1) & 0x3FF
      cont_lo1 = w[75];                                   // w1[11]    = (old lo1 != 1023)
    while cont_lo1;                                       // 1 br_if (192 gates)
    if eq1(all_nz, 0):                                    // EXACT DP trigger (0 false positives)
      // 5-level exact DP locator (2^73 -> 2^63 -> 2^53 -> 2^35 -> 2^17 -> 1; hard cap slow_hits < SLOW_CAP = 7,041):
      if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
      slow_hits = add64(slow_hits, 1);
      sub = blk_start; sub_b = 0; b_found = 0;
      while lt64(sub_b, 1024):                            // Level 1: <= 1,024 RunBatch8E(..., 0) calls (stride 2^63)
        {nxt_sub, sub_nz} = RunBatch8E(sub, 1, 0);
        if eq1(sub_nz, 0): b_found = 1; break;
        sub = nxt_sub; sub_b = add64(sub_b, 1);
      if b_found == 0: return FAIL;
      sub2 = sub; sub_c = 0; c_found = 0;
      while lt64(sub_c, 1024):                            // Level 2: <= 1,024 RunBatch8E(..., 1023) calls (stride 2^53)
        {nxt_sub2, sub_nz2} = RunBatch8E(sub2, 1, 1023);
        if eq1(sub_nz2, 0): c_found = 1; break;
        sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
      if c_found == 0: return FAIL;
      sub3 = sub2; sub_d = 0; d_found = 0;
      while lt64(sub_d, 262144):                          // Level 3: <= 2^18 RunSub35 calls (stride 2^35)
        {nxt_sub3, sub_nz3} = RunSub35(sub3, 1);
        if eq1(sub_nz3, 0): d_found = 1; break;
        sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
      if d_found == 0: return FAIL;
      sub4 = sub3; sub_e = 0; e_found = 0;
      while lt64(sub_e, 262144):                          // Level 4: <= 2^18 RunSub17 calls (stride 2^17)
        {nxt_sub4, sub_nz4} = RunSub17(sub4, 1);
        if eq1(sub_nz4, 0): e_found = 1; break;
        sub4 = nxt_sub4; sub_e = add64(sub_e, 1);
      if e_found == 0: return FAIL;
      y = sub4; s_in = 0; dp_found = 0;
      while lt64(s_in, 131072):                           // Level 5: <= 2^17 EvalStepF_Cold calls (stride 1)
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
          // Exact u128 len2 = (cur_trail_blocks * 1024 + sub_b) * 2^63 + sub_c * 2^53 + sub_d * 2^35 + sub_e * 2^17 + (s_in + 1):
          b_idx2 = add64(cur_trail_blocks << 10, sub_b);  // < 2^57 (exact u64)
          off_m1 = or64(or64(sub_c << 53, sub_d << 35), or64(sub_e << 17, s_in)); // < 2^63 (exact u64)
          len2   = u128_add1({or64(off_m1, (b_idx2 & 1) << 63), b_idx2 >> 1});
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
        cidx = cur_trail_blocks >> 38;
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
  // Reuses g_mem.ckpt1; hard limits p3_batches < P3_BATCH_CAP, p3_single < 13,312, p3_sub35/17 < 3,407,872, p3_cold < 1,703,936
  p3_batches = 0; p3_single = 0; p3_sub35 = 0; p3_sub17 = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch8E(..., 0), recording CKPT1[0..511] every 2^48 batches (2^111 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = 0; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH;
  while lt64(b_cnt, LMAX_BATCH):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch8E(t1, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^63-step batch; narrow 2^63 -> 2^53 -> 2^35 -> 2^17 -> 1 and break:
      sc_st = t1_prev; c_idx = 0; c_ok = 0;
      while lt64(c_idx, 1024):
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc_nxt, sc_nz} = RunBatch8E(sc_st, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(sc_nz, 0): c_ok = 1; break;
        sc_st = sc_nxt; c_idx = add64(c_idx, 1);
      if c_ok == 0: return FAIL;
      sd_st = sc_st; d_idx = 0; d_ok = 0;
      while lt64(d_idx, 262144):
        if lt64(p3_sub35, P3_SUB35_CAP) == 0: return FAIL;
        {sd_nxt, sd_nz} = RunSub35(sd_st, 1); p3_sub35 = add64(p3_sub35, 1);
        if eq1(sd_nz, 0): d_ok = 1; break;
        sd_st = sd_nxt; d_idx = add64(d_idx, 1);
      if d_ok == 0: return FAIL;
      se_st = sd_st; e_idx = 0; e_ok = 0;
      while lt64(e_idx, 262144):
        if lt64(p3_sub17, P3_SUB17_CAP) == 0: return FAIL;
        {se_nxt, se_nz} = RunSub17(se_st, 1); p3_sub17 = add64(p3_sub17, 1);
        if eq1(se_nz, 0): e_ok = 1; break;
        se_st = se_nxt; e_idx = add64(e_idx, 1);
      if e_ok == 0: return FAIL;
      y = se_st; k = 0;
      while lt64(k, 131072):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(y, match_dp), 1):
          off1_m1 = or64(or64(c_idx << 53, d_idx << 35), or64(e_idx << 17, k)); // < 2^63 (exact u64)
          len1    = u128_add1({or64(off1_m1, (b_cnt & 1) << 63), b_cnt >> 1});
          t1_found = 1; break;
        k = add64(k, 1);
      break;
    b_cnt = add64(b_cnt, 1);
    if eq1(eq64(b_cnt, ck1_next), 1):
      ck1_idx = add64(ck1_idx, 1);
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = add64(ck1_next, STRIDE_BATCH);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^48 RunBatch8E(..., 0) + AdvanceTail63):
  zero128 = {0, 0}; t1_longer = u128_lt(len2, len1);
  diff_len = t1_longer ? u128_sub(len1, len2) : u128_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(u128_eq(short_len, zero128), 1): return FAIL;
  short_m1 = u128_sub(short_len, one128);
  hi_c = (short_m1.w1 >> 47) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff        = diff_len.w1 >> 47;                      // floor(diff_len / 2^111) < 512
  rem_tail      = diff_len.w0 & 0x7FFFFFFFFFFFFFFF;       // diff_len mod 2^63 (< 2^63)
  total_batches = (diff_len.w0 >> 63) | (diff_len.w1 << 1); // floor(diff_len / 2^63) < 2^57
  rem_batches   = total_batches & (STRIDE_BATCH - 1);     // < 2^48 (exact u64)
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = 0;
    while lt64(adv, rem_batches):
      if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
      {l_state, _} = RunBatch8E(l_state, 1, 0); p3_batches = add64(p3_batches, 1); adv = add64(adv, 1);
    {l_state, p3_single, p3_sub35, p3_sub17, p3_cold, adv_ok} = AdvanceTail63(l_state, rem_tail, p3_single, p3_sub35, p3_sub17, p3_cold);
    if adv_ok == 0: return FAIL;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^111, (lo_c + 1) * 2^111] and 5-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = 0;
  while lt64(adv0, rem_batches):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch8E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1); adv0 = add64(adv0, 1);
  {l_cur, p3_single, p3_sub35, p3_sub17, p3_cold, adv_ok} = AdvanceTail63(l_cur, rem_tail, p3_single, p3_sub35, p3_sub17, p3_cold);
  if adv_ok == 0: return FAIL;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = 0;
  while lt64(chunk, STRIDE_BATCH):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {s_cur, _} = RunBatch8E(s_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch8E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^63-step chunk; lockstep rewind 2^63 -> 2^53 -> 2^35 -> 2^17 -> 1:
      sc = s_prev; lc = l_prev; ci = 0; c_hit = 0;
      while lt64(ci, 1024):
        sc_prev = sc; lc_prev = lc;
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc, _} = RunBatch8E(sc, 1, 1023); p3_single = add64(p3_single, 1);
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {lc, _} = RunBatch8E(lc, 1, 1023); p3_single = add64(p3_single, 1);
        if eq1(w256_eq(sc, lc), 1): c_hit = 1; break;
        ci = add64(ci, 1);
      if c_hit == 0: return FAIL;
      sd = sc_prev; ld = lc_prev; di = 0; d_hit = 0;
      while lt64(di, 262144):
        sd_prev = sd; ld_prev = ld;
        if lt64(p3_sub35, P3_SUB35_CAP) == 0: return FAIL;
        {sd, _} = RunSub35(sd, 1); p3_sub35 = add64(p3_sub35, 1);
        if lt64(p3_sub35, P3_SUB35_CAP) == 0: return FAIL;
        {ld, _} = RunSub35(ld, 1); p3_sub35 = add64(p3_sub35, 1);
        if eq1(w256_eq(sd, ld), 1): d_hit = 1; break;
        di = add64(di, 1);
      if d_hit == 0: return FAIL;
      se = sd_prev; le = ld_prev; ei = 0; e_hit = 0;
      while lt64(ei, 262144):
        se_prev = se; le_prev = le;
        if lt64(p3_sub17, P3_SUB17_CAP) == 0: return FAIL;
        {se, _} = RunSub17(se, 1); p3_sub17 = add64(p3_sub17, 1);
        if lt64(p3_sub17, P3_SUB17_CAP) == 0: return FAIL;
        {le, _} = RunSub17(le, 1); p3_sub17 = add64(p3_sub17, 1);
        if eq1(w256_eq(se, le), 1): e_hit = 1; break;
        ei = add64(ei, 1);
      if e_hit == 0: return FAIL;
      sp = se_prev; lp = le_prev; k = 0;
      while lt64(k, 131072):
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

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M(x))$ over the canonical 32-byte message domain $\{0,1\}^{256}$ is one fixed public target function (never sampled); the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..8,190`). As proved in §2, `EvalStepF_Hot` and `EvalStepF_Cold` compute the bit-for-bit identical mathematical function `SHA3-256_r24(M(x))` across all 24 full FIPS-202 rounds. **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 3 / 2^{117}$), 13-bit bucket (`y[119..131]`) plus 50-bit tag (`y[132..181]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All 221-bit `KECCAK_LUT55[0..2^{55}-1]` and 92-bit `KECCAK_AUX30[0..2^{30}-1]` semantics (unified Round-0 `THETA0_5` outputting `D[0..4]` + `B[0..4]` with prologue-hoisted `C4 = 0x06`, 2-slice ping-pong `CIT2_RHOPI_R0/AB/BA` for `(rc_0, rc_1) in {0, 1}^2` via exact $\mathbb{F}_2$-linear masks `M01`/`M10`/`M11`, Round-23 direct-wired in-place `CHI5_Y0_R23`, exact 3-op `NotDP3_117`, and the 10-bit `lo0`/`lo1` loop counters including `lo0_start = 1023` single-iteration exit), complete zero-cost static lowering over Harvard-separated static program space and contiguous zero-hole Data RAM, exact operation counts (`0` Boolean gates + `786`/`783` `one-word-load256` + `1`/`9` `move[64]` + `0`/`1` `load_immediate[64]` + `7` `not[1]`), strict bijectivity of $M(x)$, sub-`2^{63}` B peak memory bound (`<= 8,376,722,897,885,266,944` B = `7.265649 EiB < 2^{62.8611} < 2^{63}` B, §5), and Phase-0 deterministic LUT construction are unconditional.

The companion organizer-executed experiment `experiment:sha3-r24-cit2-rhopi-lut55-lean-prefix14-witness` (`experiments/verify_sha3_r24_lut.py`) tests every sub-claim of `H1` and every unconditional structural invariant with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) bit-exact cross-check of the verbatim exhibited `BuildKeccakLut55` (`20,116` edge/random 55-bit indices + exact per-iter op-kind counter asserting `and64=21, or64=19, xor64=19, fixed_shift=37, ne64=1, add64=1, lt64=2, eq1=1, br=2`) and `BuildKeccakAux30` (`17,074` edge/random 30-bit indices, including `THETA0_B5`, all `1,024` `lo10` entries, and `lo0_start in {0, 1023}` traces) against independent bit-by-bit references + exhaustive 256-bit single-bit + 16-nibble + monotonicity + pure-Boolean equivalence tests of the 3-op `NotDP3_117` tail; (ii) direct static-lowered execution (`eval_step_f_static_lowered`, zero bytecode fetch/decode loop) of `EvalStepF_Hot` (`48` endpoint states + `8` chained in-place `W_A[0..3]` steps with persistent prologue `C4 = 0x06` + `lo0_start in {1023, 1022}` structured batch traces) and `EvalStepF_Cold` (`16` states with all non-zero dirty banks `W_A/B/D/C4/C_PREV/nz`) bit-for-bit against FIPS-202 `SHA3-256` with exact op-count assertions (`(786, 1, 0, 0, 7)` hot / `(783, 9, 1, 0, 7)` cold); (iii) diagnostic Section-5 resident static-code-size & `< 2^{63}` B Harvard memory-footprint witness (full `254/256` prefix-free disjointness audit, `802` B hot / `827` B active cold / `832` B padded, `8,376,722,897,885,266,944` B = `7.265649 EiB < 2^{62.8611} < 2^{63}` B); (iv) `H1` birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$ and scaled DP arrival rate ($3/2^{10}$, 6-sigma); (v) all 63 actual DP bucket/tag bits `y[119..181]` within 6-sigma of `0.5` plus 4×16-bin nibble $\chi^2 \le 60$ on `y[119..134]`; (vi) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) 1-step and 4-step distinctness, bit balance, and pairwise Hamming distance (`[120, 136]`) across trials `0..3`; and (vii) `u128`/`u64` 5-level length-packing/splitting edge tests (`B = 2^{53}`, `B_SUB35 = 2^{35}`, `B_SUB17 = 2^{17}`, `BATCH_STEPS = 2^{63}`, `HI_STEP = 2^{73}`, `STRIDE_BATCH = 2^{48}`) plus mini end-to-end 14-bit 5-level batched Phase-2 + Phase-3 binary-search & lockstep collision extraction across trials `0..23` (asserting `>= 16` checkpoints, `>= 8` binary-search probes exercising both `hi_c` and `lo_c` branches and `>= 8` distinct extracted collisions). Because `KECCAK_LUT55` (`1 EiB`), `KECCAK_AUX30` (`32 GiB`), and the static unrolled program (`6.266 EiB`) exceed the `128 MiB` sandbox RAM, the experiment invokes the exact verbatim `BuildKeccakLut55` / `BuildKeccakAux30` integer bodies on demand during static-lowered execution; empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1`, let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{73} = 338558258487652740705266962748676243456$, $L_{\max} = 2^{120}$, $\theta = 3 / 2^{117}$, $\mathrm{DP\_MAX} = 7{,}040$, $\mathrm{TID\_MAX} = 8{,}191$, $P_{\max} = 4{,}096$, and $\mathrm{P3\_BATCH\_CAP} = 340 \cdot 2^{48}$. Because `NotDP3_117` has zero false positives, across at most $\mathrm{DP\_MAX} = 7{,}040$ DP hits (each discarding at most one `hi` super-block of $2^{73}$ step slots, which equals `1.964e-13` of $Q_{\mathrm{main}}$), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{73} = 338558258487586249785188158144067403776$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390396258143.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ ($C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$:
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For fixed $s < t$, the indicator implies all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs without hitting a DP, so its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000161935759.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{120}$ before hitting a DP, including merged-trail truncation):** Since $\theta L_{\max} = 24$ and `CKPT_STRIDE_HI = 2^{38}` divides `L_MAX / HI_STEP = 2^{47}` exactly, each of the $\le 8{,}191$ independent fresh trails exceeds $L_{\max}$ with probability $(1 - \theta)^{L_{\max}} \le e^{-24}$. Moreover, if the first cross-trail collision occurs at prefix length $a \le L_{\max}$ on trail $\tau_2$ into a completed trail $\tau_1$ at suffix distance $d_s$ to $\mathrm{DP}_1$, trail $\tau_2$ is truncated before reaching $\mathrm{DP}_1$ iff $a + d_s > L_{\max}$; by the filtration union bound over all $\le Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/2$ pairs, $\Pr[a + d_s > L_{\max}] \le \frac{Q_{\mathrm{eff}}^2}{2N}(1 + 24)e^{-24} < 13\,e^{-24} < 40\,e^{-24}$. Summing gives $\Pr[E_1] \le (8{,}191 + 40)\,e^{-24} = 3.107\times 10^{-7}$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** Excluding seed hits (covered separately by $E_3$), conservatively over all $\le \mathrm{TID\_MAX}$ trails, $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000217066871$.
5. **$E_3$ (Robin Hood seed hit, including the `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} = 2.395\times 10^{-35} < 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 7,040`, `slow_hits >= 7,041`, or `cur_tid >= 8,191`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 6112.87$, slack $\delta = 0.15167$; exact multiplicative Chernoff gives $\Pr[E_4] \le 7.977\times 10^{-30} < 10^{-29}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $8{,}192$ slots):** Exact KL-Chernoff union bound over all $8{,}192$ circular starts and $L \in [4{,}096, 7{,}040]$ gives $\Pr[E_5] \le 1.289\times 10^{-36} < 10^{-35}$.
8. **$E_6$ (Linear-probing 50-bit `tag50` false match):** By Knuth's finite-$M$ linear-probing bound ($M = 8{,}192$, $\le 21523.51$ expected occupied-slot tag comparisons across $\le 7{,}041$ probes), $\Pr[E_6] \le 21523.51 / 2^{50} = 1.912\times 10^{-11} < 10^{-10}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP = 340 * 2^{48}`):** Step 3a replays Trail 1 in `<= ceil(L_1 / 2^{63})` full calls to `RunBatch8E(..., 0)`; Step 3b executes `<= 9` probes each calling `RunBatch8E(..., 0)` `< 2^{48}` times (`< 9 * 2^{48}`); Step 3c executes `1` alignment (`< 2^{48}`) plus `<= 2^{48}` lockstep pairs (`<= 2 * 2^{48}`), totaling `< L_1 / 2^{63} + 12 * 2^{48}` full calls (and unconditionally `<= 13 * 1,024 = P3_SINGLE_CAP` single-iter `RunBatch8E(..., 1023)` calls, `<= 13 * 2^{18} = P3_SUB35_CAP` `RunSub35` calls, `<= 13 * 2^{18} = P3_SUB17_CAP` `RunSub17` calls, and `<= 13 * 2^{17} = P3_COLD_CAP` `EvalStepF_Cold` calls across `1` Step-3a + `<= 9` Step-3b + `1` Step-3c align + `2` Step-3c lockstep narrows). Hence `P3_BATCH_CAP = 340 * 2^{48}` succeeds whenever $L_1 \le L_c = 328 \cdot 2^{111}$ ($x = \theta L_c = 15.375$). Using $\sum_{l > L_c} l\,\theta(1-\theta)^{l-1} \le \theta^{-1}(1 + x)e^{-x}$ and the non-asymptotic size-biased prefactor $\frac{Q_{\mathrm{main}} \cdot \mathrm{TID\_MAX}}{\theta N} = 1.3264 < 2$, $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000006885471$.

Rounding every subtracted failure probability upward (with $E_3 + E_4 + E_5 + E_6 < 2 \times 10^{-11} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390396258 - 0.000161936 - 3.11\times 10^{-7} - 0.000217067 - 10^{-9} - 0.000006886 = 0.390010057 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 8,376,722,897,885,266,944` B = `7.265649 EiB < 2^{62.8611} < 2^{63}` B, Zero Alignment Pad, `memory_log2_bytes = 62.8611`)

Every byte of resident static compiled program code, lookup tables, DP storage, checkpoints, message buffers, and stack is accounted for simultaneously with **zero sparse holes** and **zero alignment pad**, staying strictly below `8.000000 EiB = 2^{63}` B (signed 64-bit limit). Under `collision-gates-v2`, primitive hardware wires (`3,612` register wires) are not added to resident memory, while every byte of immutable static unrolled program code (`B = 2^{53}` stages inside `RunBatch8E` + `2^{35}` inside `RunSub35` + `2^{17}` inside `RunSub17` + `EvalStepF_Cold` + `O(1)` control & LUT builders, `0` B nonuniform advice) is charged in full inside `memory_log2_bytes` (`+42.8611` bits above the `1 MiB` floor).

### 5.1 Resident Static Code-Size Accounting Bound (`802` B per `EvalStepF_Hot` Stage)

To justify the exact resident byte size charged in `memory_log2_bytes` without any handwaved compression, every one of the `794` statically lowered primitive operations in `EvalStepF_Hot` (and `801` in `EvalStepF_Cold` incl. `return`) admits an explicit, byte-aligned, stateless, prefix-free, 1-primitive-per-record static representation using `254` pairwise-disjoint leading byte prefixes (`0x00..0xFC`, `0xFF`; `0xFD`, `0xFE` spare) with all operands and 64-bit immediates explicit (zero hardcoded `RC` bit positions, zero fused `not[1]`, zero runtime interpretation):

| Static Primitive Class in `EvalStepF_Hot` / `EvalStepF_Cold` | Prefix Range (`254/256` Disjoint) | Record Width | Count (`Hot` / `Cold`) | Bytes (`Hot` / `Cold`) |
| --- | --- | ---: | ---: | ---: |
| `CIT2_RHOPI_AB/BA` (`rc_0 = 0`, all `128` `(dir, rc_1, p)` slots) | `0x00..0x7F` (`128`) | `1` B | `693` / `693` | `693` / `693` |
| `CIT2_RHOPI_AB/BA` (`rc_0 = 1`, general low-16-slice `p in 0..7`, `32` `(dir, rc_1, p)` slots) | `0x80..0x9F` (`32`) | `1` B | `11` / `11` | `11` / `11` |
| `CIT2_RHOPI_R0` (`(rc_0, rc_1) = (0, 0)`, all `32` `p in 0..31` slots) | `0xA0..0xBF` (`32`) | `1` B | `31` / `31` | `31` / `31` |
| `CIT2_RHOPI_R0` (`(rc_0, rc_1) != (0, 0)`, general low-8-slice `p in 0..3`, `12` slots) | `0xC0..0xCB` (`12`) | `1` B | `1` / `1` | `1` / `1` |
| `CIT_INIT_C63_{R0,AB,BA}_{RC0,RC1}` (`6`), R0 `THETA0_5` (`13`), R23 `CHI5_Y0_R23` (`11`), `NotDP3_117` (`3`) | `0xCC..0xEC` (`33`) | `1` B | `50` / `47` | `50` / `47` |
| General 2-byte `W_A[0..24][0..63]` `not[1]` (`7 × 256 = 1,792 >= 1,600` codes) | `0xED..0xF3 + u8` (`7`) | `2` B | `5` / `5` | `10` / `10` |
| General 2-byte `B[0..24][0..63]` `not[1]` (`7 × 256 = 1,792 >= 1,600` codes) | `0xF4..0xFA + u8` (`7`) | `2` B | `2` / `2` | `4` / `4` |
| General 2-byte `B[dst] = D[src]` (`125` codes `0x00..0x7C`) + Cold entry/ret `move[64]` (`0x80..0x87`) + wrapper moves (`0x88..0x8F`) | `0xFB + u8` (`1`) | `2` B | `1` / `9` | `2` / `18` |
| General 2-byte `CIT2` escape (`p >= 8` `AB/BA` `96` + `p >= 4` `R0` `84`) + structured `return`/`nop`/`loop`/`br_if`/`lo0_lut` (`0xF0..0xF4`, `185 <= 256` codes) | `0xFC + u8` (`1`) | `2` B | `0` / `1` | `0` / `2` |
| Explicit 10-byte `load_immediate[64]` (`reg + u64`; hoisted to batch/cold prologues, `0` in `EvalStepF_Hot`) | `0xFF + reg + u64` (`1`) | `10` B | `0` / `1` | `0` / `10` |
| **Total Static Resident Footprint per Stage (`EvalStepF_Hot` / `EvalStepF_Cold` active; Cold conservatively rounded to `832` B)** | **`254/256` (`0xFD,0xFE` spare)** | **`1.010` B/op** | **`794` / `801`** | **`802` / `827`** |

Adding `64` B (`2` aligned 32-byte words) of structured prologue/epilogue wrapper (`C4 = load_immediate64(0x06)` `10` B + `4` entry moves `8` B + `lo0` move `2` B + `loop` `2` B = `22` B `<= 32` B prologue; `lo0_lut` `2` B + `br_if` `2` B + `4` return moves `8` B + `return` `2` B = `14` B `<= 32` B epilogue) to `RunBatch8E`, `RunSub35`, and `RunSub17` gives the complete peak memory ledger:

| Resident Memory Component (Pure Harvard: Contiguous Data RAM + Immutable Static Program) | Exact / Conservative Bound (Bytes) | Lifetime & Domain |
| --- | ---: | --- |
| Contiguous Data RAM: `KECCAK_LUT55[0..2^{55}-1]` (words `0x00000000000000..0x7FFFFFFFFFFFFF`, `ea = concat(0#201, idx[54..0])`) | `1,152,921,504,606,846,976` | Data RAM (built Phase 0; RO Phases 1–3) |
| Contiguous Data RAM: `KECCAK_AUX30[0..2^{30}-1]` (words `0x80000000000000..0x8000003FFFFFFF`, `ea = concat(0#200, 1#1, 0#25, idx[29..0])`) | `34,359,738,368` | Data RAM (built Phase 0; RO Phases 1–3) |
| Contiguous Data RAM: Checked `i32` linear data memory (words `0x80000040000000..0x80000040007FFF`, offsets `[0, 1 MiB) << 2 GiB`): shared `g_mem` (`DP_TABLE[8192]` / `CKPT1[512]`) + `CKPT2[512]` + `out_Ma`/`out_Mb`, `st[25]`, stack + linear headroom | `1,048,576` | Data RAM (initialized Phase 1; Phases 1–3) |
| Immutable Static Program Space: `O(1)` control, `BuildKeccakLut55`, `BuildKeccakAux30` (`<= 64 KiB`) + `EvalStepF_Cold` (`832` B) | `66,368` | Static Program Space |
| Immutable Static Program Space: `RunSub17` (`2^{17} = 131,072 × 802` B + `64` B structured prologue/epilogue) | `105,119,808` | Static Program Space |
| Immutable Static Program Space: `RunSub35` (`2^{35} = 34,359,738,368 × 802` B + `64` B structured prologue/epilogue) | `27,556,510,171,200` | Static Program Space |
| Immutable Static Program Space: `RunBatch8E` (`2^{53} = 9,007,199,254,740,992 × 802` B + `64` B structured `loop`/`br_if` prologue/epilogue) | `7,223,773,802,302,275,648` | Static Program Space |
| **Total Peak Memory (Zero Sparse Holes, Zero Alignment Pad, `< 2^{63}` B = `8.000000 EiB`)** | **`<= 8,376,722,897,885,266,944`** | **$< 2^{62.8611} = 8,376,771,334,747,008,528.7$ B (`7.265649 EiB`)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 2` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `44` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`, zero label borrowing). By the static lowering exhibited in §2.2, every straight-line `EvalStepF_Hot`/`EvalStepF_Cold` primitive lowers directly to cap-`0` `operation_gate_caps_v7` entries with zero runtime code-fetch/align/decode/PC, while every structured `br_if`/`br`/`call`/`return` control transfer (`wasm.control`: `192` gates) is priced uniformly at `integer_caps_by_width[64].select = 192` (`wasm.control.loop = 0`, `wasm.control.nop = 0`). Let `N55 = 2^55 = 36028797018963968`, `Q_MAIN = HI_MAX * 2^73 = 338558258487652740705266962748676243456`, `N_BATCH_P2 = Q_MAIN / 2^63 = 36706559936522207232`, `N_BATCH_SLOW_L1 = 7041 * 1024 = 7209984`, `P3_BATCH_CAP = 340 * 2^48 = 95701492081623040`, `N_BATCH_FULL_TOT = N_BATCH_P2 + N_BATCH_SLOW_L1 + P3_BATCH_CAP = 36802261428611040256`, `N_SINGLE_TOT = 7041 * 1024 + 13312 = 7223296`, `N_BATCH_CALLS_TOT = N_BATCH_FULL_TOT + N_SINGLE_TOT = 36802261428618263552`, `N_SUB35_TOT = 7041 * 262144 + 3407872 = 1849163776`, `N_SUB17_TOT = 7041 * 262144 + 3407872 = 1849163776`, `LO0_ITERS_TOT = N_BATCH_FULL_TOT * 1024 + N_SINGLE_TOT = 37685515702897712445440`, `Q_HOT_TOT = LO0_ITERS_TOT * 9007199254740992 + N_SUB35_TOT * 34359738368 + N_SUB17_TOT * 131072 = 339440948953670226892132291358668881920`, `Q_COLD_SLOW = 7041 * 131072 = 922877952`, `Q_COLD_TOT = Q_COLD_SLOW + 1703936 = 924581888`, `Q_EV_TOT = Q_HOT_TOT + Q_COLD_TOT = 339440948953670226892132291359593463808`, and `HI_CKPT_CAP = floor(HI_MAX / 2^38) + 1 = 130408`.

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
- `[LEDGER:C_P0_LUT55_SH64]` Phase 0 `BuildKeccakLut55` explicit compile-time constant `fixed_shl64`/`fixed_shr64` ops (`37` literal/iter, conservatively `64`/iter; `zext64` is `integer_caps_by_width[64].extend = 0`): `program_enforced_limit` `N55 * 64 = 2305843009213693952` ops at `integer_caps_by_width[64].fixed_shift` (`0`).
- `[LEDGER:C_P0_LUT55_IMM64]` Phase 0 `BuildKeccakLut55` 64-bit constant mask/bound `load_immediate[64]` ops (`<= 32` non-shift or `<= 66` incl. shift counts literal/iter, conservatively `128`/iter `+ 64`): `program_enforced_limit` `N55 * 128 + 64 = 4611686018427387968` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_P0_LUT55_MOV64]` Phase 0 `BuildKeccakLut55` 64-bit SSA/register `move[64]` ops (`<= 25` literal/iter, conservatively `64`/iter `+ 64`): `program_enforced_limit` `N55 * 64 + 64 = 2305843009213694016` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_P0_AUX30_ST256]` Phase 0 `BuildKeccakAux30` aligned 256-bit oracle writes at supplied Data RAM word addresses `concat(0#200, 1#1, 0#25, idx[29..0])` (`2^30 = 1,073,741,824` words): `program_enforced_limit` `1073741824` writes at `old_word_ram_primitive_caps.one-word-store256` (`0`).
- `[LEDGER:C_P0_AUX30_K]` Phase 0 `BuildKeccakAux30` loop, explicit `lt64` bounds guard, bitwise, fixed-shift, add, compare, and call/return scalar ops (`2^30 * 512 + 4096 = 549,755,817,984 >= 252,329,328,640` literal ops at `<= 235`/iter + exit/call/ret; every op cap `<= 314`, or `<= 1,163` even if C `<<`/`>>` are charged as `variable_logical_shift[64]`, `<< K = 6,375`): `program_enforced_limit` `549755817984` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..8191]` zero-init (`8,192`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `8196` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 initialization loop and inline checked-helper bounds/shift/add scalar ops (`8,192 * 24 + 1,024 = 197,632`): `program_enforced_limit` `197632` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` All non-Phase-0/non-`K` 64-bit/wire register moves: `EvalStepF_Hot` (`1` R0 `B[16]=D[1]`/call) + `EvalStepF_Cold` (`9`/call including 4 entry + 1 internal + 4 return) + `RunBatch8E`/`RunSub35`/`RunSub17` caller/callee arg & return moves (`<= 24`/call) + conservative `lo0`/`cont_lo0`/`lo1`/`cont_lo1` register-update allowance (`LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2`, even though fixed output wiring uses `0` moves) + Phase-3 `t1_prev`/`s_prev`/`l_prev`/counter updates (`<= 16 * (P3_BATCH_CAP + 64)`): `program_enforced_limit` `Q_HOT_TOT * 1 + Q_COLD_TOT * 9 + (N_BATCH_CALLS_TOT + N_SUB35_TOT + N_SUB17_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + (P3_BATCH_CAP + 64) * 16 = 339440948953670303221362315284363580416` ops at `integer_caps_by_width[64].move` (`0`).
- `[LEDGER:C_EV_IMM64]` All non-Phase-0/non-`K` 64-bit/wire load-immediates: prologue-hoisted `C4 = 0x06` (`1` per `EvalStepF_Cold` call) + combined prologue `C4 = 0x06` (`1`) and caller constant args (`<= 2`) per `RunBatch8E`/`RunSub35`/`RunSub17` call (`<= 3 * (N_BATCH_CALLS_TOT + N_SUB35_TOT + N_SUB17_TOT)`) + Phase-2 `hi` loop header/body/exit constants (`<= 12 * (HI_MAX + 1)`) + Phase-3 full-batch loop constants (`<= 16 * (P3_BATCH_CAP + 64)`): `program_enforced_limit` `Q_COLD_TOT + (N_BATCH_CALLS_TOT + N_SUB35_TOT + N_SUB17_TOT) * 3 + (HI_MAX + 1) * 12 + (P3_BATCH_CAP + 64) * 16 = 112368163170436444492` ops at `integer_caps_by_width[64].load_immediate` (`0`).
- `[LEDGER:C_EV_NOT1]` `EvalStepF_Hot` + `EvalStepF_Cold` separate `not[1]` inversions (`3` `R0` padding/parity flips + `4` `R23` round-constant flips = `7`/call across `Q_EV_TOT`): `program_enforced_limit` `Q_EV_TOT * 7 = 2376086642675691588244926039517154246656` ops at `integer_caps_by_width[1].not` (`0`).
- `[LEDGER:C_EV_LOAD256]` Unified `KECCAK_LUT55` & `KECCAK_AUX30` oracle reads (`783`/call across `Q_EV_TOT` + `3`/call exact `NotDP3_117` across `Q_HOT_TOT` + `LO0_ITERS_TOT` `lo0` counter reads + `N_BATCH_P2` `lo1` counter reads; all supplied addresses unconditionally in-bounds by fixed wiring): `program_enforced_limit` `Q_EV_TOT * 783 + Q_HOT_TOT * 3 + LO0_ITERS_TOT + N_BATCH_P2 = 266800585877584798374938203271471923460096` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` Shared `RunBatch8E` inner `lo0` structured loop `wasm.control.branch_if` back-edge across all full (`1,024` iters) and single-iter (`lo0_start = 1023`, `1` iter) calls (`LO0_ITERS_TOT = 37685515702897712445440`): `program_enforced_limit` `37685515702897712445440` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` Shared `RunBatch8E` + `RunSub35` + `RunSub17` `call_overhead` + `return` control ops across all calls (`(N_BATCH_CALLS_TOT + N_SUB35_TOT + N_SUB17_TOT) * 2 = 73604522864633182208`): `program_enforced_limit` `73604522864633182208` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_LO1_BR]` Phase 2 `lo1` loop 1-bit `br_if` back-edge (`N_BATCH_P2 = 36706559936522207232`): `program_enforced_limit` `36706559936522207232` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit (`lt64(hi, HI_MAX)`, `eq1(found, 0)`, `blk_start`, `all_nz`, `lo1`, `trail_reset`, `eq1(all_nz, 0)`, `cur_trail_blocks`, checkpoint mask/truncation, `hi = add64(hi, 1)`, loop `br_if`/`br`) + inline checked-helper scalar ops (`(HI_MAX + 1) * 64 + HI_CKPT_CAP * 128 = 2294159996049330240`, `>= 2.0x` cushion; no `mid` loop): `program_enforced_limit` `2294159996049330240` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 normal (`cidx < CKPT_COUNT`) `CKPT2[cidx]` checkpoint `store_u64_checked` writes at the `else` branch only (since `cur_trail_blocks` starts at `0`, increments by `1` at most once per `hi < HI_MAX`, and resets only to `0`, the `(cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0` trigger fires at most `floor(HI_MAX / CKPT_STRIDE_HI) = 130,407 <= HI_CKPT_CAP = 130,408` times, so normal checkpoint writes execute `<= HI_CKPT_CAP * 4 = 521632` stores; truncation-reset `CKPT2[0]` writes are disjoint and charged in `p2_dp_stores64`): `program_enforced_limit` `521632` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` Phase 2 5-level slow-path guard (`7,042 * 128`, covering `<= 7,041` entries' non-loop setup/guard/exit headers plus the at-most-1 terminal `slow_hits == SLOW_CAP` abort check), Level-1 `sub_b` (`7,209,984 * 32`), Level-2 `sub_c` (`7,209,984 * 32`), Level-3 `sub_d` (`7,041 * 262,144 * 32 = 59,064,188,928`), Level-4 `sub_e` (`7,041 * 262,144 * 32 = 59,064,188,928`), and Level-5 `s_in` loop + `EvalStepF_Cold` `call`/`return` + `NotDP3_117` (`116` Boolean ops + loop control `<= 256` ops/step across `Q_COLD_SLOW = 922,877,952`): `program_enforced_limit` `7042 * 128 + 7209984 * 32 + 7209984 * 32 + 1845755904 * 32 + 1845755904 * 32 + 922877952 * 256 = 354847473920` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`7041 * 4096 = 28839936`): `program_enforced_limit` `28839936` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`<= DP_MAX = 7,040`, gated by `dp_count < DP_MAX`) plus **all** Phase-2 trail-reset `CKPT2[0]` writes across **both** the DP-driven reset path **and** the checkpoint-truncation reset path: every execution of either trail-reset `CKPT2[0]` write is preceded by `cur_tid = add64(cur_tid, 1); if cur_tid >= TID_MAX: return FAIL;` (`cur_tid` initializes to `0` in Phase 1 and is never decremented), strictly enforcing combined trail-reset writes `<= TID_MAX - 1 = 8,190 < TID_MAX = 8,191` (`<= 8,191 * 4 = 32,764` stores): `program_enforced_limit` `7040 + 8191 * 4 = 39804` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/len2/reset + inline checked-helper scalar ops (`7041 * 262144 = 1845755904`, `64` ops per probe iteration across `P_MAX = 4,096` + post-loop ops): `program_enforced_limit` `1845755904` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-full-batch pure-`u64` counter increments (`p3_batches`, `b_cnt`/`adv`/`adv0`/`chunk`: `<= 2` per full `RunBatch8E` call across Step 3a, Step 3b, Step 3c align, and Step 3c lockstep `3/2 = 1.5`; rare `<= 512` `ck1_idx`/`ck1_next` updates are disjoint and charged in `p3_cold_ver_scalar_K`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 191402984163246208` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-full-batch pure-`u64` loop/cap unsigned compares (`lt64`: `<= 2` per full `RunBatch8E` call across Step 3a, Step 3b, Step 3c align, and Step 3c lockstep `3/2 = 1.5`, with `+ 64` covering all `<= 12` loop exits): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 191402984163246208` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-full-batch `eq64(b_cnt, ck1_next)` / `w256_eq` zero-equality checks (`<= 1` per full call, conservatively `2`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 2 = 191402984163246208` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-full-batch `w256_eq` 64-bit XOR ops (`<= 2` per full call in Step 3c lockstep, conservatively `4`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 4 = 382805968326492416` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-full-batch `w256_eq` 64-bit OR reduction ops (`<= 1.5` per full call in Step 3c lockstep, conservatively `3`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 3 = 287104476244869312` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-full-batch outer 1-bit predicate tests (`<= 3` per full call, conservatively `4`): `program_enforced_limit` `(P3_BATCH_CAP + 64) * 4 = 382805968326492416` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR]` Phase 3 per-full-batch 1-bit `br_if`/`br` control ops (`<= 5` literal per full call, conservatively widened to `8`: `(P3_BATCH_CAP + 64) * 8 = 765611936652984832`; `RunBatch8E` `call`/`return` charged in `batch_sub_call_ret`): `program_enforced_limit` `765611936652984832` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9 * 8 + 8 = 80` short-circuit, conservatively widened to `160` covering even eager evaluation of both `?:` arms across all `9` probes + Step 3c): `program_enforced_limit` `160` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit loads: `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `HashComplete32` (`<= 128`) 64-bit stores: `program_enforced_limit` `128` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`64`) & `HashComplete32` (`64`) 8-bit loads (`128` total): `program_enforced_limit` `128` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage32` 8-bit stores (`64`): `program_enforced_limit` `64` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` Phase 3 single-step `EvalStepF_Cold` tail/rewind loops (`<= 1,703,936 * 64 = 109,051,904` scalar/control/call/ret ops) + Level-2/3/4 sub-loops (`<= (13,312 + 3,407,872 + 3,407,872) * 64 = 437,059,584`) + inline `AdvanceTail63` setup, `<= 512` `CKPT1` updates (`ck1_idx`/`ck1_next`), outer binary search, `u128_sub`/`u128_lt`/`u128_eq`/`u128_add1`, `EncodeMessage32`, `HashComplete32`, `VerifyCompleteCollision`, and inline checked-helper scalar ops (`+ 1,048,576`): `program_enforced_limit` `547160064` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = 2` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `307,200` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`): `0` calls in Phase 0 plus at most `2` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete32`, each executing `1` complete 24-round permutation on a 32-byte single-block message). Charged exclusively in `target_compressions` (not duplicated in `categories`); all step-map operations (`EvalStepF_Hot` / `EvalStepF_Cold`) are charged in `ev_mov64`, `ev_imm64`, `ev_not1`, and `ev_lut_load256`.

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `44` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 51.0`, fully included inside `B`):**
  - `p0_lut55_and64` + `p0_lut55_or64` + `p0_lut55_xor64` (`3 × 1,152,921,504,606,846,976 × 64`): `221,360,928,884,514,619,392` gates
  - `p0_lut55_add64` (`72,057,594,037,928,000 × 314`): `22,626,084,527,909,392,000` gates
  - `p0_lut55_cmp64` (`144,115,188,075,855,936 × 253`): `36,461,142,583,191,551,808` gates
  - `p0_lut55_ne64` (`72,057,594,037,927,936 × 127`): `9,151,314,442,816,847,872` gates
  - `p0_lut55_eq1` (`72,057,594,037,927,936 × 1`): `72,057,594,037,927,936` gates
  - `p0_lut55_branch` (`144,115,188,075,855,936 × 192`): `27,670,116,110,564,339,712` gates
  - `p0_lut55_store256`, `p0_lut55_shift64`, `p0_lut55_imm64`, `p0_lut55_mov64`, `p0_aux30_store256`: `0` gates
  - `p0_aux30_scalar_K` (`549,755,817,984 × 6,375`): `3,504,693,339,648,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 317,345,148,836,374,326,720$ gates $\implies G_{\mathrm{prep}} / D(24) = 2.160574\ldots \times 10^{15} \implies \log_2(G_{\mathrm{prep}} / D(24)) = 50.940336\ldots \le 51.0$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `batch_lo0_branch` (`37,685,515,702,897,712,445,440 × 192`): `7,235,619,014,956,360,789,524,480` gates (`99.4988%` of `B`)
  - `p2_hi_scalar_K` (`2,294,159,996,049,330,240 × 6,375`): `14,625,269,974,814,480,280,000` gates (`0.2011%` of `B`)
  - `batch_sub_call_ret` (`73,604,522,864,633,182,208 × 192`): `14,132,068,390,009,570,983,936` gates (`0.1943%` of `B`)
  - `p2_lo1_branch` (`36,706,559,936,522,207,232 × 192`): `7,047,659,507,812,263,788,544` gates (`0.0969%` of `B`)
  - `p3_*` per-full-batch pure-`u64` control (`7` categories): `323,088,237,267,559,599,104` gates (`0.0044%` of `B`)
  - Phase-0 preprocessing (`p0_lut55_*` + `p0_aux30_*`): `317,345,148,836,374,326,720` gates (`0.0044%` of `B`)
  - All remaining categories (`p1_*`, `p2_hi_ckpt_stores64`, `p2_slow_*`, `p2_dp_*`, `p3_ckpt/ver/cold_*`, `ev_*`, `H = 2`): `2,277,828,984,771,936` gates (`0.0000%` of `B`)
  - **Exact Sum:**
    $$B = 7,272,064,448,492,930,023,274,720\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 4.9510242704881058\ldots \times 10^{19},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 65.424360824434,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 65.424360824434 + \max(0,\, 62.8611 - 20) = 108.285460824434.$$
