# Ordinary Collision Attack on 40-Round SHA-256 (`sha256-r40-prefix-v1`) via Two-Block Prefix Folding, 105-Gate Joint $\sigma_0+\sigma_1$ Sharing, Shared-Pivot Schedule Adders, 5-Bit Counters, Static Straight-Line 4-Opcode Bit-Slicing, and Word-Aligned Two-Pass Checkpoint Recovery

## 1. Target Specification and Summary of Bound

We construct an ordinary two-block collision attack on complete FIPS 180-4 SHA-256 reduced to its first 40 compression steps (`r = 0..39`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding, full 256-bit digest, target profile `sha256-r40-prefix-v1`). Every candidate message has fixed length `128` bytes (`B_0 || B_1(Y)`), padded by FIPS 180-4 with the fixed third block `PAD_128 = 0x80 || 0x00^55 || 0x0000000000000400`. Two distinct `128`-byte messages `B_0 || B_1(Y_a)` and `B_0 || B_1(Y_b)` (`Y_a != Y_b`) collide in complete `sha256-r40` whenever their Walk-B intermediate 8-word states collide, because `Y -> B_0 || B_1(Y)` is injective, `walk_out -> CV_2` (`enc_invert_digest` in `experiments/r40_walkb.py`) is an exact bijection on `{0,1}^256` (proved in Section 3.3), and `PAD_128` is identical for both messages.

Under scoring policy `hashsmash-gate-tm-v2` and reorg policy `hashsmash-gate-ledger-v1-retained-v1` (ledger schema `hashsmash-gate-ledger-v2`, cost model `collision-gates-v2`, canonical 32-byte complete-hash denominator `D = 60,998` gates, literal 40-step compression numerator `N = 69,058` gates, memory floor `2^20 = 1,048,576` bytes), our exhibited program `experiments/r40_walkb.py` achieves:

- **Static straight-line 256-lane Walk-B kernel (`WALK_STEP_256`, `PH = 42,358`)**: `42,358` fixed static straight-line four-opcode `{XOR, AND, OR, ANDN}` gate-RAM instructions per 256-lane batch (`33,040` `xor256`, `2,666` `and256`, `2,147` `or256`, `4,505` `andn256` = `7,171` total `and256` + `4,693` explicit `0`-gate `not256` including `188` output-polarity flips), **`0` register moves**, directly addressing `1,275` compile-time fixed 256-bit words `R[0..1274]`, of which `R[0..374]` are the `375` fixed in/out slots (`256` walk-state planes `R[0..255]` plus `119` retained planes `R[256..374]`, Section 3.2 items 3 and 4) (`one-word-load256 = 0`, `one-word-store256 = 0`; zero runtime bytecode interpreter, zero dynamic register indexing; static program code footprint `35` bits/instruction (a `32`-bit instruction word plus three `1`-bit register-extension planes, `4.375` B/instruction) = `185,376` B counted in the `<= 2^20` B code+data memory budget, SHA-256 `fa68fbf3f9d1dc0385221b4b3bc11b901fa28ee24fd0aad066fcd0fbed0735a9` of the image: the instruction words padded to a 256-bit boundary, then the three planes).
- **Static 32-bit two-pass checkpoint recovery (`CK = 1`)**: `rec_eval_1lane` executes exactly `712` static 32-bit primitives (the `648` primitives of one 40-step SHA-256 walk step, the `63` primitives of the fixed output bit relabeling `a32p_i = a32_{5i mod 32}`: `32` `and32` + `31` `or32`, rotations are `0`-gate wiring, and the `1` extra `subtract32` that forms the output word `V9 = e37 - Sigma1(e36) - r9`, `r9 = 0`) (`274` `xor32`, `113` `and32`, `56` `or32`, `1` `not32`, `266` `add32`, `2` `subtract32`, `0` dynamic RAM addresses, `0` branches) totaling exactly `55,448` Boolean gates per 1-lane step (`0.030%` of total attack gates).
- **Peak memory across all 4 phases (`O1, O2, W, R`)**: `max(16,384, 935,712, 1,048,404, 1,048,404) = 1,048,404` bytes as an itemized payload sum (the word-aligned Phase W map of Section 4 occupies `1,048,448` bytes) (`<= 1,048,576 = 2^20` bytes, `memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`), using `NW = 25,192` 256-bit aligned DP table words (`5` aligned 48-bit sentinel slots per 256-bit word = `125,960` slots, `tmax = 125,697` stored trails, zero cross-word unaligned splits) reused in place as `12,596` 256-bit word-aligned checkpoint pairs (`1` aligned 256-bit word per checkpoint, `25,192 == 25,192` words).
- **Certified success probability (with full 0.02% hazard-deficit margin)**: In the idealized random-mapping reference space `(F, seed8)`, Lemma 2A proves unconditionally `P_ideal >= 0.390060325094 > 0.39006` and `P_ideal(eps = 0.0002) >= 0.390000001000 >= 0.39` (so by Fubini's theorem `E_F[P_alg(F)] >= 0.390060325094`). Under the single declared exploratory transfer heuristic `H1-random-walk-tail` (Section 6), the fixed-target algorithmic success probability over fresh coins `seed8 ~ Uniform({0, 1}^256)` satisfies `P_alg(WalkB) >= P_ideal(eps = 0.0002) >= 0.39` (verified to 60 decimal digits).

## 2. Cryptanalytic Obstruction Check for 40 Rounds

Before optimizing the generic 256-lane bit-sliced collision walk, we verified that the 39-step differential collision characteristic (Li et al., ePrint 2026/1120 Table 23; active words `{8, 9, 10, 11, 12, 16, 17, 24, 26}`, zero state difference across steps `r = 27..38`) cannot extend directly to `r = 39`: at step `39`, `W[39] = s1(W[37]) + W[32] + s0(W[24]) + W[23]` has `dW[37] = dW[32] = dW[23] = 0` while `dW[24] = 0x03010000 != 0` is forced by canceling `dE[21]`. Because `s0` is a full-rank `GF(2)` bijection on `{0,1}^32`, `dW[39] = s0(W'[24]) - s0(W[24]) != 0 (mod 2^32)` with probability `1`. Shifting the local collision forward by `+1` step moves the unconstrained word `W[15]` into the message schedule `W[16]`, forcing nonzero differences into `W[0], W[1],` or `W[14]` and breaking the fixed-IV prefix. Accordingly, Round 40 remains in the generic van Oorschot-Wiener (VW) regime, where every gate saved per 256-lane step directly lowers `time_log2`.

## 3. Algebraic Two-Block Prefix, Linear-Layer Sharing, and Arithmetic Templates

### 3.1 Two-Block Prefix `B_0` and 384 Zero-Gate Algebraic Variants

The deterministic uniform offline preprocessing routine `OFFLINE_MINE_B0` (Appendix B.1; `2^32` compressions charged in `target_compressions` and `preproc_b0_*`, `< 16 KiB` RAM) discovers `(B0_IDX, VAR384) = (3817273230, 102)`, defining the fixed 64-byte first block `B_0` (`W_0[0..13] = 0`, `W_0[14] = 0x0`, `W_0[15] = 0xe386f78e`) and intermediate chaining value `CV_1 = compress40(IV, B_0) = (0x28e7d6ea, 0x197c5903, 0xcc9f20f3, 0x6010a8ac, 0x868a18db, 0xebd15c14, 0x4f0bab2c, 0xb6b357ad)`. On the second block `B_1(Y) = W_PRE[0..7] || Y[0..7]` (`Y` is the 256-bit walk state), the first 8 words `W_PRE[0..7] = (0xa246fe47, 0x444a9eb4, 0xdd1e8ca5, 0x969159e2, 0x7366aeb1, 0x785e34d5, 0x16bdaecc, 0x84e47452)` are solved deterministically from `CV_1` and the algebraic target state `a_tgt[0..7]` indexed by `VAR384 = 102` (`mode=0, rc=1, fC=1, r9=0, fr9=0, fe5=1, fa5=1, fa6=0, C=0x5bce7a43`):

1. Setting `a_tgt[6] = a_tgt[7] = 0` and `a_tgt[4] = fa5 << 31`, `a_tgt[5] = fa6 << 31`, and solving `a_tgt[0..3]` so `e_7 = e_8 = C` collapses Round 8 to `a_8 = W[8] ^ (fe5 << 31)` and `e_8 = W[8] ^ ((fe5 ^ fa5) << 31)` at zero gates, Round 9 `Ch(W[8], C, C) = C` at zero gates, and Round 10 `Ch(e_9, W[8], C)` to 32 single-gate `AND`/`OR` ops (`~e_9 | W[8]` when `C_i = 1`, `e_9 & W[8]` when `C_i = 0`, since `not256 = 0`).
2. Setting `C = (-K40[10] + rc) ^ (fC << 31)` (for `mode = 0`, or `-K40[11] + rc` for `mode = 1`) completely eliminates the 32-bit constant adder in Round 10 (or Round 11), saving ~57 gates immediately.
3. Varying `B_0` varies `CV_1`, hence `W_PRE[0..7]`, hence the 8 constant message-schedule injections `CW_MSG[16..23]` (`s0(W_PRE[t-15]) + W_PRE[t-16]` for `t=16..22`, `W_PRE[7]` for `t=23`). Across `2^32` blocks × `384` variants, `(3817273230, 102)` achieves `OFF_SHIFT = {}` (`W[8..15] = Y[0..7]` directly), reducing coupled constant-adder cost across Rounds `10..23` and `W[16..23]` from `1,214` (standard IV) to `1,023` gates (`-191` gates; verified by `mine_b0_prefix(3817273230, 1)` in `run_selftest`).

### 3.2 Fixed Compile-Time Linear-Layer Sharing Templates, Cross-Step Reuse and Shared-Pivot Schedule Adders (`-705` Gates: `-32`, `-110`, `-244`, `-319`)

The two linear-layer identities of items 1 and 2 are fixed compile-time Boolean templates for SHA-256's public rotation constants embedded directly in program code (`mem_code_ctrl_rec`) and verified algebraically across all 32 basis vectors; item 3 reuses words across the walk-step boundary and item 4 is an exact adder identity applied to eight pairs of schedule words:
1. **Shared `S0(W[8]) + s0(W[8])` (`-32` XOR gates)**: Because `a_8 = W[8]` (up to a zero-gate bit-31 polarity flip), both `S0(a_8)` (rotations `2, 13, 22`) and `s0(W[8])` (rotations `7, 18` and shift `>>3`) share rotation difference `11`: `p11[j] = W[8][j] ^ W[8][(j+11) mod 32]`. Computing `p11` once (`32` XORs) evaluates `S0(a_8)` in `32` XORs and `s0(W[8])` in `29` XORs (`93` total vs `64 + 61 = 125`, saving `32` XORs).
2. **Joint 105-XOR `s0 + s1` template on `W[14..24]` (`-110` XOR gates, `cross = 21`)**: Each of the 11 words `W[14..24]` feeds both `s1(W[k])` (at `W[k+2]`) and `s0(W[k])` (at `W[k+15]`). Standard evaluation uses `54 + 61 = 115` XORs per word. The fixed 105-XOR straight-line template `S0S1_STEPS` (`210` B in `experiments/r40_walkb.py`, verified algebraically on all 32 unit vectors by `_verify_s0s1_plan()`) splits into Phase 1 (`s1` cone, `64` gates emitted at `W[k+2]`) and Phase 2 (remaining `s0` gates, `41` gates emitted at `W[k+15]`) with `21` cross-phase wires (the cover has `105` gates against `108` before; every one of its `64` outputs is checked by `_verify_s0s1_plan()`), saving `11 * 10 = 110` XOR gates against the standard `115`-XOR evaluation; the larger cross-phase set and the pivot `Delta` planes of item 4 raise the live-register peak by `170` to `1,275 <= 2,048` (`11`-bit register fields, Section 3.3 item 3).
3. **Cross-step reuse at the walk-step boundary (`-244` gates in total: `-186` from (a) and `-58` from (b); `61` retained planes)**: the `8` walk-output words are the next step's `W[8..15]`, so a word that the kernel already holds can be handed to the next step through fixed in/out slots (`0` moves, `0` gates), and the output words may be any fixed bijective re-coordinatization of the final state (the decoder `enc_invert_digest` of Section 3.3 item 4 is an analysis map: it shows that equal output words give equal digests and is run by `run_selftest`; the charged attack does not execute it, its output path is Appendix B.4.5). (a) **The next step's `t1_9` is the already computed `e37` (`-186` gates)**: the output word `e36` is placed in slot word `0` up to the fixed bit-31 polarity flip `F = (fe5 ^ fa5) << 31` (a `0`-gate wire polarity), so that in the next step `e8 = e36` exactly (`e8` is the kernel variable of Appendix B.2 step 02: `e8 = W[8]` up to the flip `F`, the `e` word that enters the first variable round, not the prefix constant `C` of Section 3.1). In the head of a step `Sigma1(e8)` is used only by the first adder `t1_9 = Sigma1(e8) + W[9] + r9` (mod `2^32`; the `64`-XOR `S1_w8 = Sigma1(W[8])` plus a `2`-operand ripple adder of `154` gates). Slot word `1` carries `V9 = e37 - Sigma1(e36) - r9` (mod `2^32`) instead of `e37`, so the next step's `W[9] = V9` gives `t1_9 = Sigma1(e36) + V9 + r9 = e37` identically; the `32` words `R[285..316] = e37` (the kernel's own round-`37` output, additionally registered as in/out slots) are therefore consumed directly as `t1_9` (before the fixed `fr9` flip), and the `64` XORs and the `154`-gate adder of the head disappear (`-218`). The decoder recovers `e37 = V9 + Sigma1(e36) + r9` from slots `0` and `1` alone, so the coordinates stay an exact bijection. The price is in the round-`37` adder `e37 = e33 + Ch(e36, e35, e34) + a33 + W[37] + Sigma1(e36) + K40[37]` (the plan absorbs `r37 = 3` carries, `rem37 = K40[37] - 3`): the operand `Sigma1(e36)`, which is computed anyway for `e37`, moves to a last `add2`: `P = first3(e33, u37, a33; cin 2)` (the first `3`-operand stage of the fused adder, the same gates with `a33` in the place of `Sigma1(e36)`), `T = P + W[37] + (1 - r9)`, `V9 = T + rem37` (the unchanged constant adder), `e37 = V9 + Sigma1(e36) + r9`, with `2 + (1 - r9) + r9 = 3 = r37`; the former `3`-operand stage `add3(P, a33, W[37]; cin 1)` (`276` gates) becomes two `2`-operand adders (`154 + 154 = 308` gates), `+32`; net `-218 + 32 = -186`. (b) **`s0(W[10])` from `Sigma0(a32)` (`-58` XOR gates)**: the output word `a32` is placed in slot word `2` through the fixed bit relabeling `W[10]_i = a32_{5i mod 32}` (`i = 0..31`; a permutation of output wires, `0` gates). For `i = 0..28`, `s0(W[10])_i = W[10]_{i+7} ^ W[10]_{i+18} ^ W[10]_{i+3} = a32_{5i+35} ^ a32_{5i+90} ^ a32_{5i+15} = a32_{5i+3} ^ a32_{5i+26} ^ a32_{5i+15} = Sigma0(a32)_{5i+13}` (all indices mod `32`, `Sigma0(x)_b = x_{b+2} ^ x_{b+13} ^ x_{b+22}`, `35 = 3` and `90 = 26 (mod 32)`; `5*13 = 65 = 1 (mod 32)`, so the relabeling is invertible: `a32_b = W[10]_{13b mod 32}`), so the `29` words `R[256..284] = Sigma0(a32)_{(5i+13) mod 32}`, `i = 0..28` (the `S0_BIT` wires of round `t = 33`, where the round input is `a = a32`, computed anyway) supply bits `0..28` of the `s0` operand of the `W[25] = s1(W[23]) + W[18] + s0(W[10]) + W[9]` `add4_interleaved` columns `0..28`, `2` XORs per bit (`29 * 2 = 58`); bits `29..31` have only two taps and stay the in-column `s0_bit` (`1` XOR each). The retained words live in the in/out slots `R[256..316]` (counted in the `1,275` registers, reusable as temporaries between their last use and the birth of the next retained output); the live-register peak is `1,275 <= 2,048` (`11`-bit register fields; builder assertion `next_reg <= 2048`).
4. **Shared-pivot carry encoding of nine adder pairs: eight pairs of schedule words, two of them across the walk-step boundary, and the pair of round 34 (`-319` gates: `-29` for each of seven pairs and `-58` for each of two)**: for a ripple adder `x + b` with carries `c_i` the sum bit is `x_i ^ b_i ^ c_i` and the carry out is `c_{i+1} = x_i ^ ((x_i ^ b_i) & (x_i ^ c_i))`. Carrying `q_i = c_i ^ x_i` instead of `c_i` gives `sum_i = b_i ^ q_i` and `q_{i+1} = (x_i ^ x_{i+1}) ^ ((x_i ^ b_i) & q_i)`: a column costs `4` gates (`x_i ^ b_i`, the `&`, the XOR with `Delta_i = x_i ^ x_{i+1}`, and `b_i ^ q_i`) plus `Delta_i`, which depends on `x` alone, so every further adder that has the same operand `x` reuses it. Two adders with a common operand therefore take `9` gates per column instead of `2 x 5 = 10`, with the same number of AND-type gates (`AND`, `ANDN` and `OR`: `9,318` in total before and after, only their split moves with the free output polarities; the identity is exact; `run_selftest` exercises every pair below: all schedule words feed the rounds, so a wrong word changes the digests and the `256/256` lane parity against complete 128-byte FIPS 180-4 digests would fail). In `W[t] = s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]` the raw word `W[j]` is the `W[t-7]` operand of `W[j+7]` and the `W[t-16]` operand of `W[j+16]`; the four operands of a schedule word may be summed in any order, so both words take `W[j]` as the operand of their final ripple adder (the earlier word sums its other three operands first, i.e. `B` and `D` of `add4_interleaved` are swapped) and share `Delta_2..Delta_30` of `W[j]`. A word is an endpoint (a word summed with the pivot) of at most one pair: the pairs `(t, t+9)` form the paths `16-25-34`, `17-26-35`, `18-27-36`, `19-28-37`, `20-29`, `21-30`, `22-31`, `24-33` (`W[23]` is a `3`-operand sum and `W[32]`, `W[38]`, `W[39]` have no partner in `add4_interleaved` form), and a maximum matching has one pair per path; a pivot is only read, so a word may be an endpoint of one pair and the pivot of another (`W[19]` and `W[20]` are the pivots of `(26, 35)` and `(27, 36)` and the earlier endpoints of `(19, 28)` and `(20, 29)`; the `Delta` planes of such a pivot are formed from the finished word): `(24, 33)` with `W[17]`, `(26, 35)` with `W[19]`, `(27, 36)` with `W[20]` and `(20, 29)`, `(21, 30)`, `(22, 31)` with `W[13]`, `W[14]`, `W[15]` (six pairs whose pivot `Delta` planes are formed in the step, net `-29` each), and `(16, 25)` with `W[9]` and `(19, 28)` with `W[12]` (two pairs whose pivot `Delta` planes arrive from the previous step, net `-58` each, see below), where the earlier word of `(16, 25)`, `(19, 28)`, `(20, 29)`, `(21, 30)`, `(22, 31)` is the `2`-operand ripple sum `s1(W[k-2]) + W[k-7]` (its constant remainder `rem` is added afterwards as before) and every other endpoint is `add4_interleaved`. Per pair: columns `0, 1` of each adder keep the ordinary code (`add4_interleaved` column `1` is a half adder whose carry `c_2` becomes `q_2 = c_2 ^ x_2`, `+1` gate; the `2`-operand sum keeps its columns `0, 1` as full adders and forms `q_2` likewise, `+1`), columns `2..30` cost `4` gates per adder instead of `5` (`-29` each), the `29` gates `Delta_2..Delta_30` are shared (`+29`), and column `31` outputs `s3_31 ^ q_31` directly (`-1` per adder, the old `x_31 ^ c_31` XOR disappears): net `(-29 + 1 - 1) + (-29 + 1 - 1) + 29 = -29` gates for each of the six pairs whose `Delta` planes are formed in the step, and `(-29 + 1 - 1) + (-29 + 1 - 1) = -58` gates for each of the two pairs whose `Delta` planes are imported (no `Delta` gates), so `6 x 29 + 2 x 58 = -290` gates for the schedule words. **Imported `Delta` planes.** The words `W[9]` and `W[12]` of a step are the output words `V9 = Y[1]` and `t1_35 = Y[4]` of the previous step (`off_shift[9] = off_shift[12] = 0`, a builder assertion), and each of the two is an operand of a `2`-operand ripple adder of that step: `e37 = Sigma1(e36) + V9 + r9` and `e35 = a31 + t1_35 + delta35`. The producer is therefore written as a pivot adder with the pivot `V9` resp. `t1_35`: columns `0, 1` as full adders, `q_2 = c_2 ^ x_2`, columns `2..30` with `4` gates each plus the `29` XORs `Delta_2..Delta_30`, and column `31` as `a_31 ^ q_31`, in all `2 + 5 + 1 + 29 x 4 + 29 + 1 = 154` gates, exactly the `2 + 30 x 5 + 2 = 154` gates of the plain adder (column `0` has the constant carry-in `r9` resp. `delta35` and costs `2` gates; the `29` `Delta` XORs replace the `29` saved gates, so the kernel count does not change). The `29` planes `Delta_2..Delta_30` of each pivot are registered as `58` additional in/out slots `R[317..345]` (`Delta(V9)`) and `R[346..374]` (`Delta(t1_35)`), and the next step reads them as the shared `Delta` of the pairs `(16, 25)` and `(19, 28)` instead of forming them (item 5 states why they are consistent): `W[16]` is the `2`-operand pivot adder with the pivot `W[9]` and `W[25]` takes `W[9]` as the operand of its final ripple adder, `W[19]` and `W[28]` likewise with `W[12]`. A word is the endpoint of only one pair (its final adder has one pivot), so `W[25]` and `W[28]` serve the pairs `(16, 25)` and `(19, 28)`, not `(25, 34)` and `(28, 37)`; `W[34]` and `W[37]` are plain `add4_interleaved` sums. **Round 34.** In round `34` the new `e` word `e34 = d + T1 + delta` (with `d = a31`) and the coordinate word `Q34 = T1 + mj_sh + delta`, `mj_sh = (a ^ b) & c` (Section 3.3), where `delta` is the constant carry bit (`0` or `1`) that the round takes from its constant `K[34]` (the carry-in of both adders), are two `2`-operand ripple adders with the same operand `T1`, the finished sum of round `34` (`t1_34`, after its constant adder). They form a ninth pair with the pivot `t1_34`: the `29` XORs `Delta_2..Delta_30` of `t1_34` are formed once, both adders carry `q_i = c_i ^ t1_i` (`b = d` resp. `b = mj_sh`), net `-29` gates as for the other formed pairs, and the `32` bits of `t1_34` and of `mj_sh` are collected in the column loop of the round before the two pivot adders and their `Delta` planes are emitted. The rounds `12..33` have no such pair: their `a` word is the `3`-operand sum `T1 + S0 + Maj` (`ADD3_COL`, `9` gates per column, as many as a `2`-operand adder plus a pivot adder, `5 + 4`), so a pivot `T1` would save one gate per column in `e_new` and cost one for `Delta`. In all `7 x 29 + 2 x 58 = -319` gates. The `29` `Delta` wires of each of the `7` formed pivots live from the earlier adder to the later one; with the `375` in/out slots the live-register peak is `1,275 <= 2,048`.
### 3.3 Full-`B_2` Arithmetic Templates, Zero-Move Scheduling, and Walk-B Bijection Proof

1. **All `cin_tot in {0, 1, 2, 3}` fused in `t1hg_add3_fused` at `397` gates**: Using cached `D_prev = h ^ g = e_{t-3} ^ e_{t-2}`, `u = D_prev ^ (e & (f ^ g)) = h ^ Ch(e,f,g)`. At bit 0, `h[0] + (h[0]^u[0]) + cin0` emits carry `c1 = h[0] & ~u[0]` (`cin0=0`) or `h[0] | u[0]` (`cin0=1`) into the `add3` carry pair `(u_p, U_p)`, leaving the `add_u` carry slot at bit 1 free to absorb `cin1 in {0, 1}` (`+2`) in a single gate (`h[1] & ~u[1]` or `h[1] | u[1]`). Thus all `cin_tot in {0, 1, 2, 3}` plus `delta in {0, 1}` (`r in 0..4`) execute at exact `397` gates.
2. **Fixed 10-gate `cnt5_pair` and 9-gate `cnt5_w5_pair` 5-bit counter templates**: Fixed small-truth-table Boolean identities over `B_2 = {XOR, AND, OR, ANDN}` (with free `NOT = 0`, verified exhaustively on all `2^5 = 32` inputs) compute the 3-bit popcount pair `(s, c1, c2)` in 10 gates (`z39`: `add5_fused` = `549` vs `552` gates) and in 9 gates given precomputed `w1 = w0 ^ B` (`e36`/`e37`, extended to all even `cin in {0, 2, 4}` by injecting `cin >> 1` into bit 1 of the second `add3` chain: `517` vs `520` gates on `e36` where `r36 = 4`). On `X38`, `add6_interleaved_x38` fuses `add5_fused + add2` (`703` vs `705` gates).
3. **Column-interleaved scheduling + static straight-line zero-move allocation**: Offline compilation (`COMPILE_KERNEL`, Appendix B.2) interleaves bit columns `i = 0..31` across Rounds `12..34`, `add4_interleaved`, and `add6_interleaved_x38`, keeping true live-plane peak at `1,275` and binding every instruction statically to compile-time fixed 256-bit word addresses `R[0..1274]` (`1,275 <= 2,048`, `11`-bit register fields) with `0` moves (`35` bits/instruction: a `32`-bit instruction word holding the opcode and the low `10` bits of the three register fields, plus three `1`-bit extension planes holding bit `10` of each field, `4.375` B/instruction = `185,376` B static program code). Every 256-lane output word lands directly in fixed words `R[0..255]` and every retained word in `R[256..374]`. **Bit-31 majority-carry merge (`-22` gates):** in round `t` the bit-31 majority `mj[31] = b[31] ^ (p_cur[31] & p_prev[31])` (with `p_cur = a ^ b` and `p_prev` the previous round's `p_cur`) feeds only the top column of the `a_new` adder, whose carry-out is discarded, and the next round needs only `p_next[31] = a_new[31] ^ a[31]`. Because `a[31] ^ b[31] = p_cur[31]`, this equals `p_next[31] = (t1[31] ^ s0[31] ^ U_a) ^ (p_cur[31] & ~p_prev[31])` (one `ANDN`), and `a_new[31] = p_next[31] ^ a[31]`. Rounds `t = 12..33` therefore emit `p_next[31]` directly (round `11` and all earlier rounds are unchanged), and rounds `t = 13..34` take it as their `p_cur[31]` instead of computing `a[31] ^ b[31]`, which removes exactly one gate in each of those `22` rounds. Together with the `105`-XOR joint linear-template cover (`-66` against the earlier `111`-XOR joint template, `11` words times `6`), the cross-step reuse of Section 3.2 item 3 (`-244`) and the shared-pivot adder pairs of Section 3.2 item 4 (`-319`), this lowers the straight-line program by `651` gates in total (`22 + 66 + 244 + 319`), from `43,009` to `42,358` four-opcode gates (`33,040` `xor256`, `7,171` `and256`, `2,147` `or256`, `4,693` `0`-gate `not256`) at live-register peak `1,275 <= 2,048`, verified unconditionally by `len(ops) == 42,358` and `256/256`-lane bit-exact parity against complete 40-step FIPS 180-4 SHA-256 in `run_selftest` (`experiments/r40_walkb.py`).
4. **Walk-B Post-Bijection Proof**: Walk-B outputs `walk_out = (e36o, V9, a32p, X38, t1_35_raw, Q34, a33, z39) in {0,1}^256` (these are the next step's `W[8..15]` in this order, so the order is a fixed relabeling of output wires; `e36o = e36 ^ F` with the fixed bit-31 flip `F = (fe5 ^ fa5) << 31`; `V9 = e37 - Sigma1(e36) - r9` (mod `2^32`); `a32p` is `a32` with its bits relabeled by the fixed permutation `a32p_i = a32_{5i mod 32}`, equivalently `a32_{5i mod 32} = a32p_i`; `5` is odd, so this is a bijection of the `32` bit positions). Function `enc_invert_digest` first undoes the fixed word order, the flip `e36 = e36o ^ F`, the bit relabeling `a32_{5i mod 32} = a32p_i`, and the map `e37 = V9 + Sigma1(e36) + r9` (mod `2^32`; `Sigma1(e36)` is a function of `e36` alone, so `(e36o, V9) <-> (e36, e37)` is a bijection of the `64` wires; altogether a bijection of the `256` output wires, so every statement below about the old coordinate order carries over verbatim) and then maps `(z39, X38, a33, a32, t1_35_raw, Q34, e37, e36)` deterministically to post-feed-forward `CV_2 = (a39..a36, e39..e36) + CV_1 (mod 2^32)` and then to `compress40(CV_2, PAD_128)`. The map `walk_out <-> (a39, a38, a37, a36, e39, e38, e37, e36)` is an exact closed-form bijection on `{0,1}^256`: given `(a39..a36, e39..e36)`, one recovers uniquely in order (all arithmetic mod `2^32`): (i) `t1_39 = a39 - S0(a38) - Maj(a38, a37, a36)`, `z39 = t1_39 - S1(e38) - Ch(e38, e37, e36) - K40[39]`, `a35 = e39 - t1_39`; (ii) `t1_38 = a38 - S0(a37) - Maj(a37, a36, a35)`, `X38 = t1_38 - (e37 & e36) - S1(e37) - K40[38]`, `a34 = e38 - t1_38`; (iii) `t1_37 = a37 - S0(a36) - Maj(a36, a35, a34)`, `a33 = e37 - t1_37`; (iv) `t1_36 = a36 - S0(a35) - Maj(a35, a34, a33)`, `a32 = e36 - t1_36`; (v) `Q34 = a34 - (a33 & a32) - S0(a33)`; and (vi) `t1_35_raw = a35 - S0(a34) - Maj(a34, a33, a32) - delta35`. Hence `walk_out` preserves full 256-bit state entropy, and `WalkB(Y_a) == WalkB(Y_b)` with `Y_a != Y_b` implies `sha256_r40_digest(B_0 || B_1(Y_a)) == sha256_r40_digest(B_0 || B_1(Y_b))` with `B_0 || B_1(Y_a) != B_0 || B_1(Y_b)` unconditionally (`256/256` bit-exact verified in `run_selftest`).
5. **Retained-plane consistency and seeding**: the `119` retained planes of a lane (`61` from item 3 and `58` from item 4) are a deterministic function of its `256`-bit walk state `Y`: `R[285+i] = (Sigma1(Y[0] ^ F) + Y[1] + r9 mod 2^32)_i` (`i = 0..31`, the next step's `t1_9`) and `R[256+i] = Sigma0(x)_{(5i+13) mod 32}` (`i = 0..28`) with `x_{5k mod 32} = Y[2]_k`, `R[317+i] = Y[1]_{i+2} ^ Y[1]_{i+3}` and `R[346+i] = Y[4]_{i+2} ^ Y[4]_{i+3}` (`i = 0..28`, the `Delta` planes of item 4). The kernel preserves this invariant because its retained outputs are `e37` and `Sigma0(a32)` of the very step whose outputs `e36 ^ F`, `V9 = e37 - Sigma1(e36) - r9` and `a32p` become `Y'[0]`, `Y'[1]` and `Y'[2]` (so `Sigma1(Y'[0] ^ F) + Y'[1] + r9 = Sigma1(e36) + V9 + r9 = e37`), and because its outputs `R[317..345]` and `R[346..374]` are the `Delta` planes `Delta_2..Delta_30` of the very words `V9` and `t1_35` that become `Y'[1]` and `Y'[4]` (the producer pivot adders of item 4); every lane (re)seeding (`_set_lane_256`: initial `256` lanes, DP restarts, age cuts) writes all `375` planes from the seed's static 32-bit `RecProg` evaluation `(Y, Sigma0(a32), e37)` (the two words are by-products of that evaluation, `0` additional gates; the seed is the evaluation's own output, hence consistent) and from the two words `Y[1] ^ (Y[1] >> 1)` and `Y[4] ^ (Y[4] >> 1)` (`2` `xor[32]` per seed with fixed shifts; plane `R[317+i]` is bit `i + 2` of the first word and `R[346+i]` bit `i + 2` of the second). Hence the machine computes the function `Y -> walk_out(Y)` exactly, independent of lane history; `run_selftest` checks (i) for all `256` lanes after one step: the message digest against complete 128-byte FIPS 180-4 and all `119` retained planes against their defining formulas (`_ret_ok`); (ii) for `4` lanes after one step: the `8` state words against the counted 1-lane `RecProg`; (iii) for `8` lanes after `3` chained steps: the `8` state words against the iterated 1-lane `RecProg` and all `119` retained planes; (iv) for a lane seeded by `_set_lane_256` from an arbitrary state `Y` and the two by-product words (the `Delta` words are formed inside the seeding): all `119` retained planes against their defining formulas (`_ret_ok`).
## 4. Exact Phase-by-Phase Memory Budget (`<= 2^20 = 1,048,576` Bytes, Strictly 256-Bit Word-Aligned)

All four execution phases are sequential and non-overlapping inside a single `2^20 = 1,048,576`-byte (`32,768` 256-bit words) static flat RAM (`memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`). Every data array in every phase is strictly 256-bit word-aligned (`MEM[0..32767]`), accessed exclusively through the supplied-address `one-word-load256` / `one-word-store256` oracle with exhibited lowering:

- **Phase O1 (`OFFLINE_MINE_B0`, Appendix B.1)**: Register-only (`< 64` 32-bit registers + `K40/IV` ROM + loop code): **`<= 16,384` B** (`<< 1,048,576` B). Deterministically outputs `(B0_IDX, VAR384) = (3817273230, 102)`.
- **Phase O2 (`COMPILE_KERNEL`, Appendix B.2 — Offline Static Compilation)**: Strictly 256-bit word-aligned flat arrays (`29,241` words = **`935,712` B** `<< 1,048,576` B, `112,864` B headroom): `DAG[0..11199]` (`4 x 64`-bit nodes/word, capacity `44,800` ops = `358,400` B) + `REF[0..2815]`, `LUSE[0..2815]`, `OUT_SLOT[0..2815]`, `REG_OF[0..2815]` (`16 x 16`-bit/word, capacity `45,056` nodes = `360,448` B) + emitted static program image `OUT_CODE[0..5294]` (`8 x 32`-bit instruction words/word = `169,440` B) + its register-extension planes `EXT_D[0..165]`, `EXT_1[0..165]`, `EXT_2[0..165]` (`256 x 1`-bit entries/word, `498` words = `15,936` B) + flat wire bank `WIRE[0..559]` (`8 x 32`-bit packed `(nid<<1)|pol` wire slots/word, `4,480` slots = `17,920` B) + `FREE_HI[0..63]`, `BORN_OUT[0..23]`, `OUT_NID[0..23]`, `OUT_POL[0..23]`, `FLIP_CODE[0..31]` (`168` aligned words = `5,376` B) + O2 program code, `S0S1` ROM tables, and scalar constants (`256` aligned words = `8,192` B). Because all `42,358` emitted DAG nodes are live (verified in `r40_walkb.py` via `all(u > 0 for u in uses[375:])`), no dead-node compaction pass or bitmap is needed. Emits the fixed static straight-line native program `WALK_STEP_256` (SHA-256 `fa68fbf3f9d1dc0385221b4b3bc11b901fa28ee24fd0aad066fcd0fbed0735a9`) and `188` flip addresses before online search begins. Emission is in place: the resident image is exactly the four image arrays `OUT_CODE`, `EXT_D`, `EXT_1`, `EXT_2`, allocated first and consecutively (words `0..5294`, `5295..5460`, `5461..5626`, `5627..5792`; `5,295 + 3 x 166 = 5,793` words, with no unused suffix; the `42,360` instruction lanes of `OUT_CODE` hold the `42,358` emitted instructions, and every unused lane is `0` by Pass 0 steps 07-08); nothing is moved; `FLIP_CODE` (`32` words, of which the first `24` hold the `188` flip addresses) follows directly (words `5793..5824`); its first `24` words are kept, as the flip-code part of the control region of Phase W (the `4` unused lanes of the last kept word are `0` by Pass 0 step 09); every other Phase O2 array is allocated after word `5824`, is dead after Pass 3, and its words are reused by Phase W.
- **Phase W (Online 256-Lane Walk-B Search, Appendix B.3)**:
  - Static straight-line native program code `WALK_STEP_256` (`42,358` fixed straight-line native `35`-bit instructions (`5,295` words of `8 x 32`-bit instruction words plus `3 x 166` words of `1`-bit register-extension planes) directly addressing compile-time constant words `R[0..1274]`, NOT interpreted data-RAM bytecode): `185,376` B.
  - Control, Stage-1/Tier-2/Stage-2/Stage-3 filter, `188` static output-polarity `not256` instructions (`752` B), and static straight-line 32-bit `RecProg` (`712` static 32-bit ops = `2,848` B + control/init/filter loop `<= 5,124` B): `8,724` B.
  - Fixed 256-bit working word bank `R[0..1274]` (`1,275` data words + `4` fixed scratch words `acc/mask/bit/tmp` + `2` fixed `out_pols` words (`375` polarity flags) = `1,281` aligned 256-bit words): `40,992` B.
  - Active 256-lane trail metadata (strictly 256-bit word-aligned: `LANE_TID[0..31]` packing `8 x 32`-bit tids/word = `1,024` B + `AGE_128[0..127]` packing `2 x 128`-bit ages/word = `4,096` B): `5,120` B.
  - Scalar counters, caps, and public constants (`B, H1_CAP, H2_CAP, H3_CAP, Tp, cr, c_age, K40, W_PRE, CV1, IV`): `2,048` B.
  - Append-only 256-bit word-aligned DP table `TABLE[0..25191]`: `806,144` B (`NW = 25,192` aligned 256-bit words; each 256-bit word packs exactly `5` aligned 48-bit sentinel slots at compile-time fixed bit offsets `0, 48, 96, 144, 192` (`5 x 48 = 240 <= 256` bits, upper `16` bits zero, ZERO cross-word unaligned accesses); total `125,960` slots, capacity `tmax = 125,960 - 256 - 7 = 125,697` finished trails).
  - **Phase W peak RAM**: `185,376 + 8,724 + 40,992 + 5,120 + 2,048 + 806,144 = 1,048,404` B `<= 1,048,576` B (`172` B headroom). **Phase W address map** (32 B words, every region word-aligned): image `[0..5792]` (the same words as in Phase O2), control/`RecProg`/flip code `[5793..6066]` (its first `24` words are the kept `FLIP_CODE` words, `188 x 4 = 752` B; the other `7,972` B are the `RecProg` and control code; `8,724` B in all, rounded up to `274` words), registers and scratch `[6067..7347]`, trail metadata `[7348..7507]`, scalars `[7508..7571]`, table `[7572..32763]`; `32764 <= 32,768` words (`128` B headroom after the rounding).
- **Phase R (Two-Pass Binary-Search Checkpoint Recovery, `CK = 1`, Appendix B.4)**: Reuses `TABLE[0..25191]` (`25,192` aligned 256-bit words) directly as `chk_a[0..12595]` (`12,596` words) and `chk_b[0..12595]` (`12,596` words; total `25,192 == 25,192` aligned 256-bit words — **1 exact aligned 256-bit word per 8-word state, ZERO sub-word packing!**) plus resident `RecProg` and scalars -> **`<= 1,048,404` B `<= 1,048,576` B** (itemized sum; `1,048,448` B in the word-aligned map).

## 5. Complete Width-Typed Operation Accounting (`gate-ledger.json` Line-by-Line Reference)

### 5.0 Charged 256-Bit Supplied-Address Gate-RAM Machine vs. Python Verification Harness

The charged attack (Phases O1, O2, W, R) executes on the standalone 256-bit supplied-address gate-RAM machine (`gate-ram-256-supplied-address-oracle-v1`, `32,768` aligned 256-bit words = `2^20` B, compile-time ROM constants `IV, K40, PAD_128, S0S1_STEPS`, fixed 5-bit counter/adder templates, fixed public algorithm specification constants in `mem_scalars`, and `0`-gate `RAND` oracle `independent-uniform-random256`). Every online search, filter, table, `RecProg`, and checkpoint-word, and final-output category (`100` categories) is priced strictly at its tight per-width cap in `integer_caps_by_width` (`32`, `64`, `256`) or `old_word_ram_primitive_caps` (`one-word-load256 = 0`, `one-word-store256 = 0`) from `hashsmash-operation-gate-caps-v7.json` (zero `neutral_K` in all online search, filter, table, and `RecProg` evaluation), while `rec_ctrl_K` in Appendix B.4 (every op a fixed-width integer primitive with cap `<= add64 = sub64 = 314`) is priced at `integer_caps_by_width add/64 = 314`, and the two completely exhibited low-frequency preprocessing aggregates (`preproc_b0_K` in Appendix B.1 and `preproc_compile_K` in Appendix B.2 — each 100% lowered into covered old-word-RAM primitives with maximum single-op cap `<= 6,137 <= 6,375 = K` and explicit calculator-checkable worst-case or program-enforced counts) are priced at `neutral_caps / K = 6,375` (with literal target compressions charged separately in `target_compressions`), with zero `exec()`, zero module imports, zero heap allocation, zero Python containers, zero recursion, zero floating point, and zero external libraries. **Crucial execution-model properties:** (1) `WALK_STEP_256` in Phase W is a **fixed static straight-line native gate-RAM program** (compiled offline once by Phases O1+O2 from SHA-256's public constants) whose `42,358` sequential instructions directly name compile-time fixed 256-bit word addresses `R[0..1274]` (`0`-gate `one-word-load256`/`one-word-store256`, zero runtime bytecode interpreter, zero instruction-fetch loop, zero opcode extraction, zero dynamic register indexing; its `185,376` B static code size (`35`-bit instructions, `4.375` B each) is charged in the `<= 2^20` B code+data memory budget); (2) every dynamic RAM access across Phases O2, W, and R is explicitly lowered in Appendix B.0–B.4 to 256-bit word-aligned `one-word-load256` / `one-word-store256` with explicit bounds checks, effective word-address addition, alignment/shift extraction, masking, merge, and branch control (`add[32] + select[32]`) all charged in `gate-ledger.json`, with **zero uninitialized-RAM assumptions** (Pass 0 of Phase O2 and `INIT_ONLINE_RAM` of Phase W explicitly zero-fill every sentinel/counter word before first read); (3) all walk-schedule hyperparameters (`s1 = 12, s2 = 18, Tp = 1930, B = 1324808280737901466321343068686987136, tmax = 125697, kchk = 12595, cr, D_chk, c_age, H1_CAP, H2_CAP, H3_CAP`) are **fixed public algorithm specification constants** baked into the `2,048` B scalar ROM (`mem_scalars`) — depending only on the public architectural dimensions (`256`-bit state width and `2^20`-byte RAM floor) and on the table size `NW = 25,192` that the exhibited program footprint leaves in that floor, and containing no collision data — so NO parameter-selection search runs during Phases O1, O2, W, or R. The shipped file `experiments/r40_walkb.py` is the Python host verification harness emulating this machine (including the external 60-digit mathematical proof-verification checker `certify_plan`, `run_selftest`, `find_truncated_collision_vw`, and `run_organizer_mode`, none of which execute inside the charged gate-RAM attack).

### 5.1 Online Search Limits and Phase A (Static Straight-Line 256-Lane Kernel `WALK_STEP_256`)

- Program-enforced batch limit: `B = 1324808280737901466321343068686987136` (`256 * B = 339150919868902775378263825583868706816` total Walk-B step evaluations), structured as an outer/middle 128-bit counter `B_mid = ceil(B / 2^32) = 308455964722182011772259854` wrapping an inner 32-bit loop `b_lo` of up to `2^32` batches (`run_attack_loop_counted`).
- `kernel_xor256`: `B * 33040` executions of `xor[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[0] == 33040` in `run_selftest`).
- `kernel_and256`: `B * 7171` executions of `and[256]` (cap `256`, `program_enforced_limit`, counting both `2666` `AND` and `4505` `ANDN` instructions; verified exact by `m256.c[1] == 7171`).
- `kernel_or256`: `B * 2147` executions of `or[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[2] == 2147`).
- `kernel_not256`: `B * 4693` executions of `not[256]` (cap `0`, `program_enforced_limit`, explicitly counting `4505` `ANDN` complements plus `188` output-polarity flips; verified exact by `m256.c[3] == 4693`).
- Static compile-time-addressed word accesses for `WALK_STEP_256` on fixed words `R[0..1274]` (explicitly counting BOTH the `42,358` 4-opcode instructions AND all `188` in-place output-polarity `not256` flips): `kernel_static_ld256 = B * 84904` (`2 * 42358 + 188 = 84904` `one-word-load256`/batch, cap `0`) and `kernel_static_st256 = B * 42546` (`42358 + 188 = 42546` `one-word-store256`/batch, cap `0`).

### 5.2 Phase B (Stage-1 Parallel Filter `s1 = 12` and Inner/Middle Loop Control)

- Per batch (`<= B` times): Stage-1 loads the `s1 = 12` fixed words `R[0..11]` (`stage1_ld256 = B * 12`, `one-word-load256`, cap `0`), ANDs them via `11` `and[256]` (`stage1_and256 = B * 11`), tests `1` `not_equal[256]` (`stage1_ne256 = B`, cap `511`), and executes `1` PC branch (`add[32] + select[32]`). The inner 32-bit batch loop adds `1` `add[32]` (`b_lo += 1`), `1` `not_equal[32]` (`b_lo != end_lo`, cap `63`), and `1` PC branch (`add[32] + select[32]`). Totals: `hot_loop_add32 = B * 3` (cap `154`), `hot_loop_ne32 = B` (cap `63`), `hot_loop_sel32 = B * 2` (cap `96`).
- Every `2^32` batches (`<= B_mid = 308455964722182011772259854` bodies, `<= B_mid + 1` outer header checks): middle 128-bit counter `(bm_lo, bm_hi)`, final-chunk selector `(is_last, end_lo, chunk_lo)`, and unrolled 256-lane 128-bit age-cap check (`AGE_128[0..127]` at compile-time fixed word offsets, `2` lanes/word via compile-time fixed shift `128`, plus `<= CMAX = 7` cut restarts whose packed `LANE_TID`/`AGE_128` stores are charged in `table_meta_*`), where every `lt128(alo, ahi, blo, bhi)` call (the outer header test and each of the `256` age-cap tests here, the H1 and H2 guards below) is lowered as the branch-free `ULT128` of Appendix B.4 (`sel64(eq64(ahi,bhi), ult64(alo,blo), ult64(ahi,bhi))`: `1` `eq64`, `2` `ult64`, `1` `sel64`, no control flow, so the choice between the two limb comparisons costs no PC branch), execute at most `mid_loop_add64 = B_mid * 514` (cap `314`), `mid_loop_and64 = B_mid * 513` (`1` `is_last` AND + `512` limb-extraction masks on `AGE_128[0..127]`, cap `64`), `mid_loop_eq64 = B_mid * 260 + 1` (cap `127`), `mid_loop_ult64 = B_mid * 770 + 2` (`256` lane-age carry compares + `2` per `lt128` call x `257` calls per chunk, `+ 2` for the terminal header test, cap `253`), `mid_loop_sel64 = B_mid * 258 + 65` (`1` `chunk_lo` select + `1` per `lt128` call x `257` calls per chunk, `+ 1` for the terminal header test, `+ 64` cut margin, cap `192`), `mid_loop_br_add32 = B_mid * 257 + 128` (cap `154`), `mid_loop_cut_ult32 = 64` (cap `125`), `mid_loop_br_sel32 = B_mid * 258 + 128` (cap `96`), plus `mid_loop_age_ld256 = B_mid * 128` (`one-word-load256`, cap `0`), `mid_loop_age_st256 = B_mid * 128` (`one-word-store256`, cap `0`), and `mid_loop_age_pack_or256 = B_mid * 384` (`3` `or[256]` per 2-lane word to pack `(age_lo_0, age_hi_0, age_lo_1, age_hi_1)` at fixed shifts `0, 64, 128, 192`, cap `256`).

### 5.3 Phase C (Tier-2 Parallel Filter `s2 = 18`, Program-Enforced Limit `H1_CAP`)

- Whenever Stage-1 `acc != 0`, `run_attack_loop_counted` increments `(h1_lo, h1_hi)` and halts immediately if `h1 > H1_CAP = 83462921686487792378244613327280190` (charging `H1_CAP + 1` on every counter/guard op):
- `tier2_ld256`: `83462921686487792378244613327280190 * 18` fixed-address reads of `R[12..29]` (`one-word-load256`, cap `0`); `tier2_and256`: `83462921686487792378244613327280190 * 18` executions of `and[256]` (cap `256`).
- `tier2_ne256`: `83462921686487792378244613327280190` executions of `not_equal[256]` (cap `511`).
- `tier2_add64`: `(83462921686487792378244613327280190 + 1) * 2` (`add[64]`, cap `314`); `tier2_eq64`: `(83462921686487792378244613327280190 + 1) * 2` (`equal[64]`, cap `127`); `tier2_ult64`: `(83462921686487792378244613327280190 + 1) * 2` (`unsigned_compare[64]`, cap `253`; the H1 guard `lt128` is the `ULT128` of line 75: `1` `eq64` inside `tier2_eq64`, `2` `ult64`, `1` `sel64`); `tier2_sel64`: `83462921686487792378244613327280190 + 1` (`select[64]`, cap `192`); `tier2_br_add32` and `tier2_br_sel32`: `(83462921686487792378244613327280190 + 1) * 2` each (cap `154` / `96`).

### 5.4 Phase D (Stage-2 80-Bit Zero Filter `H2_CAP`, Stage-3 Lane Extraction `H3_CAP`, Word-Aligned 5-Slot Table `TABLE[0..25191]`, and Packed Trail Metadata)

- **Stage-2 Parallel 80-Bit Zero Filter (`H2_CAP`)**: Whenever Tier-2 `acc != 0`, increments `(h2_lo, h2_hi)`, halts if `h2 > H2_CAP = 631717815751028760109588178963`, loads and ORs the `80` fixed zero-check planes `_Z80_PLANES` (`stage2_ld256 = 631717815751028760109588178963 * 80`, `one-word-load256`, cap `0`), masks `acc = acc & ~z80`, and tests `acc != 0`: `stage2_or256 = 631717815751028760109588178963 * 79` (`or[256]`, cap `256`), `stage2_not256 = 631717815751028760109588178963` (`not[256]`, cap `0`), `stage2_and256 = 631717815751028760109588178963` (`and[256]`, cap `256`), `stage2_ne256 = 631717815751028760109588178963` (`not_equal[256]`, cap `511`), `stage2_ctrl_add64 = (631717815751028760109588178963 + 1) * 2` (`add[64]`, cap `314`), `stage2_ctrl_eq64 = (631717815751028760109588178963 + 1) * 2` (`equal[64]`, cap `127`), `stage2_ctrl_ult64 = (631717815751028760109588178963 + 1) * 2` (`unsigned_compare[64]`, cap `253`; the H2 guard `lt128` is the `ULT128` of line 75: `1` `eq64` inside `stage2_ctrl_eq64`, `2` `ult64`, `1` `sel64`), `stage2_ctrl_sel64 = 631717815751028760109588178963 + 1` (`select[64]`, cap `192`), `stage2_br_add32 = (631717815751028760109588178963 + 1) * 2` (`add[32]`, cap `154`), `stage2_br_sel32 = (631717815751028760109588178963 + 1) * 2` (`select[32]`, cap `96`).
- **Stage-3 Metered Lane Extraction, 12-Bit `< Tp` Window, 47-Bit Tag, and Branchless Lane Seed Restarts (`H3_CAP`, `tmax`, `n_slots`)**: Whenever Stage-2 `acc != 0`, increments `h3` and halts if `h3 > H3_CAP = 326591`. Every fixed-plane read/write (`stage3_ld256 = 326591 * 256 * 12 + 125697 * 47 + 125960 * 375` `one-word-load256` and `stage3_st256 = 125960 * 375` `one-word-store256`, cap `0`, covering `_WIN12_PLANES`, `_TAG47_PLANES`, and `_set_lane_256` on the `375` planes `R[0..374]`), lane bit-read (`_get_bits_256`), and branchless 375-plane lane seed injection (`256` walk-state planes, `29` retained `Sigma0(a32)` planes, `32` retained `e37` planes and `58` retained `Delta` planes, from the seed's `RecProg` output, its two by-products and the two words `Y[1] ^ (Y[1] >> 1)`, `Y[4] ^ (Y[4] >> 1)`) (`_set_lane_256` across `<= n_slots = 125960` seeds) is metered directly: `stage3_ctz256 = 326591 * 256` (`ctz[256]`, cap `1526`), `stage3_sub256 = 326591 * 256` (`subtract[256]`, cap `1274`), `stage3_shl256 = 326591 * 256 + 125960` (`variable_logical_shift[256]`, cap `6137`), `stage3_and256 = 326591 * 256 * 13 + 125697 * 47 + 125960 * 375` (`and[256]`, cap `256`), `stage3_or256 = 125960 * 375` (`or[256]`, cap `256`), `stage3_not256 = 125960` (`not[256]`, cap `0`), `stage3_sel256 = 125960 * 375` (`select[256]`, cap `768`), `stage3_ne256 = 326591 * 257 + 326591 * 256 * 12 + 125697 * 47` (`not_equal[256]`, cap `511`), `stage3_or64 = 125697 * 48` (`or[64]`, cap `64`), `stage3_or32 = 326591 * 256 * 12` (`or[32]`, cap `32`), `stage3_and32 = 125960 * 375` (`and[32]`, cap `32`), `stage3_ne32 = 125960 * 375` (`not_equal[32]`, cap `63`), `stage3_xor32 = 3 * 125960 + 2` (`xor[32]`, cap `32`), `stage3_add32 = 326591 * 515 + 125697 * 4 + 4` (`add[32]`, cap `154`), `stage3_ult32 = 326591 * 257 + 125699` (`125699 = tmax + 2`; `unsigned_compare[32]`, cap `125`), `stage3_sel32 = 326591 * 514 + 125699` (`125699 = tmax + 2`; `select[32]`, cap `96`).
- **256-Bit Word-Aligned 5-Slot-Per-Word DP Table Zero-Initialization (`INIT_ONLINE_RAM`), Scan, & Branchless Insert (Appendix B.3, `NW = 25192`, `tmax = 125697`, `N_SCAN = tmax * NW = 3166558824`)**: No initial RAM state is assumed. Before batch `0`, `INIT_ONLINE_RAM` executes an explicit bounds-checked clearing loop storing `0` into every word `TABLE[0..25191]` (`25192` aligned `one-word-store256`, `100772` `add[32]`, `50386` `unsigned_compare[32]`, `50386` `select[32]`), guaranteeing every unused slot holds the `0` sentinel before the first scan. Each scan word iteration loads one aligned 256-bit word `TABLE[wi]` via bounds-checked `one-word-load256`, extracts all `5` aligned 48-bit slots at compile-time fixed shifts `0, 48, 96, 144, 192` (`0` gates) via `5 and[64]`, compares via `5 equal[64]`, reduces via `5 or[64]` + `5 select[32]`, and branches (`<= 6 add[32], 2 ult[32], 9 sel[32]` total/word). Each insert (`<= tmax` times) computes `(twi, tsl) = (tid // 5, tid % 5)` (`1 udiv[32] + 1 urem[32]`), loads `TABLE[twi]`, builds all 5 fixed-shift masked-merge candidates (`5 and[256] + 5 or[256]`), selects via `5 eq[32] + 5 sel[256]`, and writes back via bounds-checked `one-word-store256`. Charged categories (explicitly summing zero-fill setup + scan + insert): `table_ld256 = 3166684521` (`one-word-load256`, cap `0`), `table_st256 = 150889` (`25192` zero-fill setup stores + `125697` insert stores, `one-word-store256`, cap `0`), `table_and64 = 15832794120` (`and[64]`, cap `64`), `table_eq64 = 15832794120` (`equal[64]`, cap `127`), `table_or64 = 15832794120` (`or[64]`, cap `64`), `table_add32 = 19001464868` (`add[32]`, cap `154`), `table_ult32 = 6333922216` (`unsigned_compare[32]`, cap `125`), `table_sel32 = 28500085378` (`select[32]`, cap `96`), `table_udiv32 = 125697` (`unsigned_divide[32]`, cap `12063`), `table_urem32 = 125697` (`unsigned_remainder[32]`, cap `12063`), `table_eq32 = 628485` (`equal[32]`, cap `63`), `table_ins_and256 = 628485` (`and[256]`, cap `256`), `table_ins_or256 = 628485` (`or[256]`, cap `256`), `table_ins_sel256 = 628485` (`select[256]`, cap `768`).
- **Packed Trail Metadata `LANE_TID[0..31]` & `AGE_128[0..127]` Init + Dynamic Accesses (`<= n_meta = 4 * n_slots + 160 = 504000`: `128` `AGE_128` zero-fill words + `32` `LANE_TID` init words in `INIT_ONLINE_RAM` plus `<= 4 * n_slots` runtime Appendix B.0 `LOAD_PACKED_2POW`/`STORE_PACKED_2POW` calls)**: Conservatively priced at worst-case `STORE_PACKED_2POW` per word/access: `table_meta_ld256 = 504000` (`one-word-load256`, cap `0`), `table_meta_st256 = 504000` (`one-word-store256`, cap `0`), `table_meta_vsh256 = 1008000` (`variable_logical_shift[256]`, cap `6137`), `table_meta_not256 = 504000` (`not[256]`, cap `0`), `table_meta_and256 = 504000` (`and[256]`, cap `256`), `table_meta_or256 = 504000` (`or[256]`, cap `256`), `table_meta_and64 = 504000` (`and[64]`, cap `64`), `table_meta_and32 = 504000` (`and[32]`, cap `32`), `table_meta_add32 = 2016000` (`add[32]`, cap `154`), `table_meta_ult32 = 1008000` (`unsigned_compare[32]`, cap `125`), `table_meta_sel32 = 1008000` (`select[32]`, cap `96`).

### 5.5 Phase E (Word-Aligned Two-Pass Checkpoint Recovery `CK = 1` and Deterministic Trail Seeding via Static 32-Bit `RecProg`)

- On the first matching DP tag `(tid_a, tid_b)`, `RECOVER_2PASS` (Appendix B.4) reuses `TABLE[0..25191]` directly as `chk_a[0..12594]` and `chk_b[0..12594]` (**1 exact aligned 256-bit word per checkpoint state**, stride `D_chk = ceil(cr / kchk) = 3171553139374952254201573101271` where `cr = 39945711790427523641668813210497402`). Pass 1 walks each trail at most `cr` steps (`<= 2 * cr` calls, storing `<= 25194` aligned 256-bit checkpoint words via `ST_CHK` on countdown `rem_d == 0`); 14-level binary search + alignment loads `<= 64` aligned 256-bit checkpoint words via `LD_CHK` and runs `eval_at`; lockstep finds `(pa, pb)` (`rec_calls = 79945339984224421471659053163716411`). Including `n_slots = 125960` deterministic trail-seed evaluations (`_trail_seed_y8`) plus `2` seed recomputations gives `rec_calls_total = rec_calls + 125960 + 2 = 79945339984224421471659053163842373`.
- Each 1-lane `rec_eval_1lane` call executes exact static straight-line 32-bit ops (`0` dynamic RAM addresses, `0` branches, verified under `Mach(check=True)`): `274` `xor[32]`, `113` `and[32]` (`81` of the SHA-256 step + `32` of the output relabeling), `56` `or[32]` (`25` + `31`), `1` `not[32]`, `266` `add[32]`, `2` `subtract[32]` (`55,448` gates/call; the output relabeling `a32p_i = a32_{5i mod 32}` is `32` `and32` of `ror32(a32, 4i mod 32)` with `1 << i` and `31` `or32`, rotations are `0`-gate wiring; the second `subtract[32]` forms `V9 = e37 - Sigma1(e36)` (`r9 = 0`, so no further subtraction), the flip `F` is `0` for the fixed variant, and `RecProg` also yields `Sigma0(a32)` and `e37` as by-products of its own steps). Charged categories: `rec_xor32 = 79945339984224421471659053163842373 * 274`, `rec_and32 = 79945339984224421471659053163842373 * 113`, `rec_or32 = 79945339984224421471659053163842373 * 56`, `rec_not32 = 79945339984224421471659053163842373 * 1`, `rec_add32 = 79945339984224421471659053163842373 * 266`, `rec_sub32 = 79945339984224421471659053163842373 * 2`.
- **Exhibited 256-bit word-aligned checkpoint loads/stores (`ST_CHK` `<= 25194` times, `LD_CHK` `<= 64` times, Appendix B.4)**: `rec_chk_st256 = 25194` (`one-word-store256`, cap `0`), `rec_chk_ld256 = 64` (`one-word-load256`, cap `0`), `rec_chk_or256 = 176358` (`7` `or[256]` per `ST_CHK` packing 8 words at compile-time fixed shifts `0,32..224`, cap `256`), `rec_chk_and32 = 512` (`8` `and[32]` per `LD_CHK` unpacking 8 words, cap `32`), plus bounds checks/addressing (`2 add[32], 1 ult[32], 1 sel[32]` per load/store) included in `rec_ctrl_K` below.
- **Complete Lowered Recovery Control Aggregate (`rec_ctrl_K`, Appendix B.4, `worst_case`, `integer_caps_by_width` `add` width `64` = `314`)**: Every non-`RecProg`, non-checkpoint-word operation of `RECOVER_2PASS` (nested 3-level `WALK_P1` × 2, `IS_DP_122`, `ADD128`/`ADD128_1`/`SUB128`/`SUB128_1`/`ULT128`/`EQ8`, `2x DIVMOD128` 128-iteration restoring shift-subtract, `<= 15` `EVAL_AT_QR` calls with cached `xa_lo`, `<= 14`-level binary search, `<= D_chk + 2` lockstep pairs, `ST_CHK`/`LD_CHK` address & bounds checks, and `BUILD_128B_MSG` + `EQ8(Ha, Hb)`) is completely lowered in Appendix B.4 exclusively into covered old-word-RAM primitives (`xor32, and32, or32, add32, sub32, eq32, ult32, sel32, add64, sub64, eq64, ne64, ult64, and64, or64, sel64`, `br = add32 + sel32`, and fixed shifts — every listed primitive's `integer_caps_by_width` cap is `<= add64 = sub64 = 314` (`xor32`/`and32`/`or32` `32`, `eq32` `63`, `sel32` `96`, `ult32` `125`, `add32`/`sub32` `154`; `and64`/`or64` `64`, `eq64`/`ne64` `127`, `sel64` `192`, `ult64` `253`, `add64`/`sub64` `314`; fixed shifts and `wrap32` `0`), so the whole aggregate is conservatively priced at the single cap `integer_caps_by_width add/64 = 314` (the largest cap among its operation kinds, strictly below the neutral cap `K = 6,375`), zero `udiv`/`urem`/`mul`/`vsh`). Summing exact worst-case per-stage primitive bounds from Appendix B.4 (`N_P1 = 2 * cr = 79891423580855047283337626420994804`, `N_BS = 15 * D_chk = 47573297090624283813023596519065`, `N_LS = D_chk + 2 = 3171553139374952254201573101273`, `N_GH = 2 * kchk * (D_hi + 1) = 4330922750486860`): `16 * N_P1` (`15` actual/step) `+ 16 * N_BS` (`9` actual/step) `+ 32 * N_LS` (`26` actual/pair) `+ 32 * N_GH` (`19` actual/`gh`-slice) `+ 1,048,576` (`<= 422,000` actual for `2*kchk` `ci` headers, `2x DIVMOD128`, R2, R3 overhead, R4 exit, and R5) `= 1279125439747590743685134378636090736` fixed-width integer primitives, each priced at its `integer_caps_by_width` cap `<= 314`.

### 5.6 Phase F (Exhibited Deterministic Offline Preprocessing `O1 + O2`, `preprocessing_log2 = 49.33`)

- `target_compressions`: `4294967312` (`2^32 + 16`) literal 40-step SHA-256 compressions (`N = 69,058` gates each): `4294967296` compressions for `OFFLINE_MINE_B0` (`idx in [0, 2^32)`, Appendix B.1), `1` compression for setup `CV_1 = compress40(IV, B_0)`, `6` compressions for final complete 3-block verification of the emitted 128-byte pair `(M_a, M_b)`, plus `9` spare margin.
- **Phase O1 (`preproc_b0_K`, `OFFLINE_MINE_B0`, Appendix B.1, `< 16 KiB` RAM, `program_enforced_limit`, `neutral_caps / K = 6,375`)**: Complete exhibited register-only primitive implementation (`XOR, AND, OR, NOT, ADD, SUB, EQ, LTU, SEL, CTZ, BNZ`, fixed shifts/rotations = `0`, zero dicts/lists/RAM arrays) scanning `idx in [0, 2^32)` × `vi in [0, 384)` (`1649267441664` variants) with explicit program-enforced budget guard `o1_ops < LIM_O1 = 6755399441121280` (`2^32 * 384 * 4,096 + 65,536` covered old-word-RAM primitives; exact single-block count verified under `Mach(check=True)` in `experiments/r40_walkb.py`: `1,162,378` ops across `384` variants = `3,027.03` ops/variant `<= 4,096`, `o1_ops` overhead `+4`/variant `= 3,031 <= 4,096`).
- **Phase O2 (`preproc_compile_K`, `COMPILE_KERNEL`, Appendix B.0 + B.2, `935,712` B 256-Bit Word-Aligned RAM `<< 2^20` B, `worst_case`, `neutral_caps / K = 6,375`)**: Complete flat-array old-word-RAM implementation of Pass 0 (`INIT_O2_RAM` zero/sentinel init + `r16/r23/cin35` argmin loops), Pass 1 (`EMIT_WALK_B_40R`, pure append-only DAG builder with explicit `n_ops < 44,800` bound, zero CSE table, zero dead-node compaction pass since `all(u > 0 for u in uses[375:])`, and every wire vector and temporary stored in aligned `WIRE[0..559]` accessed exclusively via `W_GET_I`/`W_SET_I` = Appendix B.0 `LOAD_PACKED_2POW`/`STORE_PACKED_2POW`), Pass 2 (`ALLOC_PASS2`, zero-move best-fit register allocator over `n_ops <= 44,800` nodes with two 256-bit `free_lo_mask` words for the `375` in/out slots), and Pass 3 (`EMIT_FLIPS`, `375` iterations). Every called helper, array access, and parameter-argmin loop is 100% lowered into covered old-word-RAM primitives (max single-op cap `variable_logical_shift[256] = 6,137 <= 6,375 = K`, zero `udiv`/`urem`/`mul`, zero surrogate guard counter). The explicit per-pass worst-case primitive derivation in Appendix B.2.4 sums `131,072` (Pass 0) `+ 16,777,216` (Pass 1) `+ 480,000,000` (Pass 2) `+ 16,384` (Pass 3) `= 496,924,672 <= 536,870,912 = 2^29` (`ceil_power_of_two(29)`) covered old-word-RAM primitives.
- **Combined Phase F Preprocessing Total**: `4294967312 * 69,058 + 6755399441121280 * 6,375 + 536870912 * 6,375 = 43065971461552856096` Boolean gates = `log2(43065971461552856096 / 60,998) = 49.326708 <= 49.33` canonical complete-hash equivalents (`preprocessing_log2 = 49.33` in `claim.json`, fully included in `B_gates`). Note that Phases O1 and O2 exhaust all preprocessing: the walk-schedule hyperparameters `(Tp = 1930, B = 1324808280737901466321343068686987136, H1_CAP = 83462921686487792378244613327280190, H2_CAP = 631717815751028760109588178963, H3_CAP = 326591, cr = 39945711790427523641668813210497402, D_chk = 3171553139374952254201573101271, c_age = 66117040204845556372417346003581907)` are fixed public algorithm specification constants baked directly into the `2,048` B scalar ROM (`mem_scalars`; they follow from the formulas of Sections 4 to 6 and from the table size `NW = 25,192` that the exhibited program image, register file, control code and scalars leave in the `2^20`-byte RAM floor, and encode no collision data), and are NOT computed by a preprocessing search.

## 6. Success Probability Analysis: Fixed-Target Coin Space, Idealized Random-Mapping Theorem (Lemma 2A), and Exploratory Transfer Heuristic `H1-random-walk-tail`

**1. Required Fixed-Target Algorithmic Coin Space (`P_alg`)**: In strict compliance with `benchmark.cost_model.probability_space` (*fresh independent algorithmic coins, fixed selected target*), the target `sha256-r40` (and thus `WalkB: {0, 1}^256 -> {0, 1}^256`) is **fixed and deterministic**. At online attack start, the bounded gate-RAM algorithm `A` draws a single fresh 256-bit uniform random base seed `seed8 ~ Uniform({0, 1}^256)` via the `0`-gate `RAND` oracle (`independent-uniform-random256`), and initializes trail `tid in {0, ..., n_slots - 1}` at `seed(tid) = WalkB(seed8[0] ^ tid, seed8[1..7])` (`_trail_seed_y8`). For ANY fixed deterministic map `f: {0, 1}^256 -> {0, 1}^256`, the true algorithmic success probability over fresh algorithmic coins is the well-defined scalar fraction `P_alg(f) := Pr_{seed8 ~ Uniform({0, 1}^256)}[A^f(seed8) outputs a valid distinct 128-byte collision] in [0, 1]`. **Important mathematical distinction**: for fixed `f = WalkB` and a 256-bit coin `seed8`, the entire execution transcript is a deterministic function of `seed8` and has support at most `2^256`; we therefore **never** claim that fixed `WalkB` literally produces independent uniform outputs under `seed8`. Instead, we separate the exact theorem in the idealized random-mapping reference space `(F, seed8)` (Lemma 2A) from the single declared exploratory transfer heuristic `H1-random-walk-tail` below.

**2. Idealized Random-Mapping Reference Space `(F, seed8)` and Fubini Identity**: Consider the standard van Oorschot-Wiener (J. Cryptology 1999) reference experiment on the **product probability space `(F, seed8)`**, where `F ~ Uniform({0, 1}^256 -> {0, 1}^256)` is an idealized uniform random mapping (support size `(2^256)^(2^256)`) drawn independently of `seed8 ~ Uniform({0, 1}^256)`, and our exact same bounded algorithm `A^F(seed8)` calls `F` in place of `WalkB`. On this product space `(F, seed8)`, distinct fresh (previously unqueried) calls to `F` genuinely return conditionally independent `Uniform({0, 1}^256)` values, so all birthday, geometric-delay, and adaptive filtration MGF bounds in Lemma 2A hold as **exact unconditional theorems** yielding `P_ideal := Pr_{F, seed8}[A^F(seed8) succeeds]`. Moreover, by **Fubini's theorem**, `P_ideal = E_F[P_alg(F)]`: the idealized random-mapping bound is literally the exact expectation of the fixed-target single-seed algorithmic success probability `P_alg(F)` across all maps `F: {0, 1}^256 -> {0, 1}^256`.

**3. Declared Exploratory Transfer Heuristic (`H1-random-walk-tail`, sole score-critical heuristic)**: Because `sha256-r40` is a concrete fixed cryptographic hash function, proving `P_alg(WalkB) >= 0.39` unconditionally without an unproven cryptographic assumption on 40-round SHA-256 is an open problem shared by all generic van Oorschot-Wiener collision attacks. Under `lane = exploratory`, we declare the **scalar event-probability transfer hypothesis** `H1-random-walk-tail`: namely, that the fixed deterministic 40-round SHA-256 map `WalkB` behaves as a typical member of the function ensemble with respect to this collision-finding event up to at most a `0.02%` multiplicative collision-hazard deficit, i.e., **`P_alg(WalkB) >= P_ideal(eps = 0.0002) >= 0.390000001000 >= 0.39`**. This heuristic makes a macroscopic scalar inequality claim on `P_alg(WalkB) in [0, 1]` in the required single-seed fixed-target probability space, without asserting impossible multi-output independence within a `2^256`-element sample space.

**Lemma 2A (Unconditional Lower Bound on `P_ideal` in the Idealized Random-Mapping Product Space `(F, seed8)`)**: For the fixed public algorithm specification constants `s1 = 12, s2 = 18, Tp = 1930, B = 1324808280737901466321343068686987136, tmax = 125697, CMAX = 7, KR = 14.5, KAPPA = 24, H1_CAP = 83462921686487792378244613327280190, H2_CAP = 631717815751028760109588178963, H3_CAP = 326591` baked into the `2,048` B scalar ROM (`mem_scalars`), the idealized random-mapping success probability `P_ideal = Pr_{F, seed8}[A^F(seed8) succeeds] = E_F[P_alg(F)]` satisfies:

```text
P_ideal >= P(coll AND DP by B) - P_same - P_2nd_cycle - P_active_delay - P_rec - P_any_cut - P_key - P_table - P_seed - P_h1 - P_h2 - P_h3
```

**Proof of Lemma 2A (In Product Space `(F, seed8)` — Exhaustive Event Decomposition + Adaptive Filtration MGF Domination)**:
1. **Exact Summation-by-Parts Birthday Collision-and-DP Term**: In `(F, seed8)`, let `S(t) = prod_{j=0}^{256*t - 1} (1 - j / 2^256)` be the exact probability that the first `256 * t` step evaluations of `F` contain no collision of any kind. Since `1 - x <= exp(-x)`, `S(t) <= U(t) := exp(-(256*t)*(256*t - 1) / 2^257)`, so `1 - S(t) >= 1 - U(t)` for every `t`. Partition `[0, B]` into `M` slices `0 = t_0 < t_1 < ... < t_M = B` (`50` coarse slices on `[0, B - 14*L]` and `350` fine slices on `[B - 14*L, B]`) and set `w_k = (1 - theta)^(B - t_k)`. When the first collision occurs at batch `T in (t_{k-1}, t_k]` between two distinct trails `A != B` (after excluding `E_same`, `E_2nd_cycle`, `E_active_delay`, `E_any_cut`, and `E_seed` below), trail `A` has already terminated at a DP `D` (since `E_any_cut` did not occur) or reaches `D` via fresh queries of `F`, and the remaining forward distance from the collision point `x*` to `D` has exact distribution `Geom(theta)` under `F`, so hitting `D` by batch `B` has probability `>= 1 - w_k`. By exact summation by parts (`w_M = 1`):
   `P(coll AND DP by B) >= sum_{k=1}^{M} (S(t_{k-1}) - S(t_k)) * (1 - w_k) = sum_{k=1}^{M-1} (1 - S(t_k)) * (w_{k+1} - w_k) >= sum_{k=1}^{M-1} (1 - U(t_k)) * (w_{k+1} - w_k)`.
   Evaluated in 60-digit Decimal arithmetic by the external proof-verification checker `certify_plan` in `experiments/r40_walkb.py` (strictly outside the charged gate-RAM attack), this yields `1 - P_no_coll = 0.391452618698249` and effective delay loss `P_delay = 0.001282332835333`.
2. **Same-Trail Self-Collision / DP-Free Cycle Exclusion (`P_same`)**: Explicitly excludes the failure mode in which ANY of the `<= n_slots` trails collides with one of its own earlier states before hitting a DP (entering an already-traversed DP-free cycle with no fresh Bernoulli DP trials and no stored endpoint pair). Non-circular proof in `(F, seed8)`: along any trail `r`, at step `k >= 0`, conditioned on no prior DP and no prior self-collision, `x_1, ..., x_k` are `k` distinct non-DP states (probability `<= (1 - theta)^k`) and `x_k` is fresh, so `P(F(x_k) in {x_0, ..., x_k}) = (k + 1) / 2^256`. Summing over `k = 0..infty` gives `(1 / 2^256) * sum_{k=0}^infty (k + 1) * (1 - theta)^k = L^2 / 2^256` per trail. Union bound over all `<= n_slots = 125960` trails started during the entire run yields **`P_same <= n_slots * L^2 / 2^256 = 8.255779517570942e-6`**.
3. **Post-Collision Second-Collision / Cycle Exclusion (`P_2nd_cycle`)**: Explicitly excludes the event that after the first collision at `(T, x*)` between distinct trails `A != B`, the forward continuation from the current head of `A` hits ANY of the `<= E = 256 * B` previously visited states before reaching a DP. At step `k >= 0` along the fresh continuation of `F`, survival without prior DP or second collision is `<= (1 - theta)^k` and hitting any of `<= E + k` visited states has probability `<= (E + k) / 2^256`. Summing `k = 0..infty` yields **`P_2nd_cycle <= (E * L + L^2) / 2^256 = 8.069001552866873e-6`**. On the complement of `E_same U E_2nd_cycle`, the first collision is strictly cross-trail (`A != B`) and the merged trajectory never cycles before reaching a DP.
4. **Active-Other-Trail Extra Lag Exclusion (`P_active_delay`)**: If the first collision at batch `T` hits another currently active (unfinished) trail `A != B` whose head is `Delta <= a_{T, l'}` steps ahead of `x*`, trail `B` arrives at the shared DP `Delta` batches after trail `A` (at `T + R + Delta`). For any fixed batch `T = B - m`, lane `l`, and other lane `l' != l`, `a_{T, l'}` satisfies `P(a_{T, l'} = a) <= theta*(1 - theta)^a` (`a < T`) and `P(a_{T, l'} = T) = (1 - theta)^T`, independently of future fresh queries of `F` (`R ~ Geom(theta)`). Summing `a * P(a_{T, l'} = a) * (1 - theta)^{max(0, m - a)}` over `a >= 1` and then over all `m = 0..B-1` yields `< 4 * L^2`. Union bound over all `256 * 255` ordered lane pairs gives **`P_active_delay <= 4 * 256 * 255 * L^2 / 2^256 = 1.711455341082983e-5`**.
5. **Unconditional Recovery Length Cap (`P_rec`)**: By union bound over the two length-biased colliding trails exceeding `cr = ceil(14.5 * L) = 39945711790427523641668813210497402` (dropping `(1 - P_no_coll)` for an unconditional upper bound), **`P_rec <= 2 * (1 - theta)^(cr - 1) * (1 + (cr - 1) * theta / (1 - theta)) = 0.000015634777540`**.
6. **Zero-Age-Cut Event (`P_any_cut`)**: With `KAPPA = 24` (`c_age = ceil(24 * L) = 66117040204845556372417346003581907`), union bound over ALL `<= n_slots` trails bounds the probability that EVEN ONE trail in the entire run reaches `c_age` by **`P_any_cut <= n_slots * (1 - theta)^c_age = 4.755159471973952e-6`**. On its complement, zero age cuts occur (`CMAX` never triggers, and every earlier finished trail terminated cleanly at a DP).
7. **False 47-Bit Key Match (`P_key`)**: Union bound over all `binom(tmax, 2)` stored trail pairs in the 48-bit (`47` random bits + `1` nonzero bit) sentinel table gives **`P_key <= tmax*(tmax - 1) / 2^48 = 5.613149096461712e-5`**. On its complement, the first matching tag is guaranteed to be a true DP collision.
8. **Adaptive Filtration & MGF Supermartingale Coupling for Table Overflow (`P_table`) and All Filter Caps (`P_h1, P_h2, P_h3`) — Zero Batch-Independence Assumption**: Working strictly in the product space `(F, seed8)`, lane merges, DP terminations, restarts, and repeated states are adaptive, so we do NOT assume batch indicators are independent across batches. Instead, we prove exact Binomial Chernoff tails via sequential filtration + multiplicative MGF supermartingale domination: (i) *Adaptive merge count `C_tot <= 60`*: let `G_{j-1}` be the sigma-algebra generated by `seed8` and all `F`-outputs revealed prior to the `j`-th step evaluation (`j = 1..E`, `E = 256 * B`), and let `M_j in {0, 1}` indicate that evaluation `j` queries a fresh input whose `F`-output collides with a previously visited state. Conditioned on `G_{j-1}`, `P(M_j = 1 | G_{j-1}) <= (j - 1) / 2^256 < E / 2^256 =: q_c` almost surely (being `0` whenever evaluation `j` is non-fresh). By tower-property induction on the MGF, `E[exp(lambda * sum_{j=1}^E M_j)] = E[prod_{j=1}^E E[exp(lambda * M_j) | G_{j-1}]] <= (1 - q_c + q_c * exp(lambda))^E` for all `lambda > 0`, so `C_tot <=_st Bin(E, q_c)` (`mu_c = E^2 / 2^256 < 1.0`), giving `P(C_tot > 60) < exp(-150) < 10^-65` (asserted in `certify_plan`). (ii) *Per-trail fresh filter bounds*: along any trail `r in {1..n_slots}` on the complement of `E_same U E_any_cut`, let `H_{r,i-1}` be the history before step `i < c_age` of trail `r`; the indicator `U_{r,i}` that step `i` is fresh and hits an `s`-bit filter (`s in {12, 30, 110}`) satisfies `P(U_{r,i} = 1 | H_{r,i-1}) in {0, 2^-s} <= 2^-s` a.s., so `sum_{i<c_age} U_{r,i} <=_st Bin(c_age, 2^-s)`. Chernoff + union bound over all `n_slots = 125960` trails certifies (failure `< 10^-80`) that no trail exceeds `M_1 = ceil(1.5 * c_age / 2^12)`, `M_2 = ceil(2 * c_age / 2^30)`, or `M_3 = 256` fresh filter hits. (iii) *Adaptive batch-level MGF supermartingale for `H1_CAP, H2_CAP, H3_CAP` and `DP_actual`*: for each batch `t in {1..B}`, let `F_{t-1}` be the filtration generated by `seed8` and all `F`-outputs revealed before batch `t`, and let `k_t in {0, ..., 256}` be the `F_{t-1}`-measurable count of distinct fresh inputs among the 256 lanes in batch `t`. Let `Y_t^(r) in {0, 1}` indicate that at least one of those `k_t` fresh lanes triggers the `r`-bit filter (`r in {12, 30, 110}`). Conditioned on `F_{t-1}`, the `k_t` fresh `F`-outputs are mutually independent `Uniform({0, 1}^256)` in `(F, seed8)`, so **`P(Y_t^(r) = 1 | F_{t-1}) = 1 - (1 - 2^-r)^{k_t} <= 1 - (1 - 2^-r)^256 =: p_r` almost surely**, regardless of adaptive merges, DPs, or restarts. By tower-property MGF induction, `E[exp(lambda * sum_{t=1}^B Y_t^(r))] <= (1 - p_r + p_r * exp(lambda))^B` for all `lambda > 0`, proving `sum_{t=1}^B Y_t^(r) <=_st Bin(B, p_r)` without any independence assumption across batches. Identically, fresh DP indicators `Z_j` satisfy `P(Z_j = 1 | G_{j-1}) <= theta` a.s., so `sum_{j=1}^E Z_j <=_st Bin(E, theta)`. Every batch's total filter trigger indicator is at most `Y_t^(r) + (re-traversed lanes in batch t hitting the r-bit filter)`. On `{C_tot <= 60}`, each of the `<= 60` merges re-traverses a suffix of one `< c_age`-step fresh DP-terminated trail, adding at most `60` repeated DPs and at most `60 * M_k` filter triggers (`k = 1, 2, 3`). Therefore `DP_actual <=_st Bin(E, theta) + 60` yields **`P_table <= P(Bin(E, theta) > tmax - 60) + 10^-60 = 6.405168004438010e-12`** (for `mu = 123109.293030 < tmax - 60 = 125637`), and all three residual fresh filter margins `H1_CAP - 60*M_1`, `H2_CAP - 60*M_2`, `H3_CAP - 60*M_3` have verified exact MGF-Chernoff exponents `> 1,000` (`certify_plan`), bounding `P(C_tot > 60) + P(trail filter tail) + P_h1 + P_h2 + P_h3 <= 4e-60`.
9. **Seed-Hit / Seed-Collision Degeneracy (`P_seed`)**: In `(F, seed8)`, landing on any of `<= n_slots` distinct trail seeds or any two seeds colliding at step 0 has probability **`P_seed <= n_slots * (E + n_slots) / 2^256 = 3.689323696296158e-34`**.
10. **Certified Idealized Bound & Transfer to Fixed `sha256-r40`**: On the intersection of the collision-and-DP event with the complements of all 9 failure events above, two distinct trails `A != B` collide at a non-seed state `x*` with distinct predecessors `pa != pb`, both reach their shared DP `D` by batch `B` with lengths `<= cr`, trigger the first tag match, and `RECOVER_2PASS` deterministically recovers `(pa, pb)` yielding distinct colliding 128-byte messages `B_0 || B_1(pa)` and `B_0 || B_1(pb)`. Subtracting all failure terms proves unconditionally in `(F, seed8)` that **`E_F[P_alg(F)] = P_ideal >= 0.390060325094054 > 0.39006`** and **`P_ideal(eps = 0.0002) >= 0.390000001000000 >= 0.39`** under a `0.02%` multiplicative hazard deficit. Applying the declared exploratory transfer heuristic `H1-random-walk-tail` yields **`P_alg(WalkB) >= P_ideal(eps = 0.0002) >= 0.39`** for fixed `sha256-r40` over `seed8 ~ Uniform({0, 1}^256)` (Q.E.D.).

### 6.1 Hazard-Deficit Sensitivity Audit (0.02% Deficit Buffer Built In)

For the fixed public algorithm specification constants `(Tp = 1930, B = 1324808280737901466321343068686987136)` baked into the scalar ROM (`mem_scalars`, independently verified to 60 decimal digits by the external proof-verification checker `certify_plan` outside the charged attack), the claimed `success_probability = 0.39` remains certified under a full `0.02%` multiplicative collision-hazard deficit (`eps = 0.0002`), but the margin is thin: the same checker (`sens["0.0003"]`) gives `P_F(eps = 0.0003) = 0.389969836715 < 0.39`, so a hazard deficit above about `0.02%` would put the certified lower bound below the claimed `0.39`:

| Hazard deficit `eps` | Certified `P_F(eps)` | vs. `0.39` target |
| ---: | ---: | --- |
| `0.00` (ideal) | `0.390060325094` | **`+0.000060` above `0.39`** |
| `0.0002` | `0.390000001000` | **`>= 0.39` (certified)** |
| `0.05` | `0.374792040026` | `-0.015208` |
| `0.10` | `0.359141476639` | `-0.030859` |
| `0.25` | `0.309799198012` | `-0.080201` |

## 7. Empirical Verification Summary

Two isolated organizer experiments (`experiments/manifest.json`) execute `experiments/r40_walkb.py` under deterministic SHA-256 seeds:
1. `r40-walkb-n10`: Trial 0 executes the full deterministic self-test (`mine_b0_prefix(3817273230, 1)` exact `coupled_cost = 1,023`, `256/256` bit-sliced lane parity vs complete 128-byte FIPS 180-4 `sha256-r40`, exact `PH = 42,358` / `REGISTERS = 1,275` / `0` moves / `185,376` B program image with SHA-256 `fa68fbf3f9d1dc0385221b4b3bc11b901fa28ee24fd0aad066fcd0fbed0735a9`, exact static 32-bit `RecProg` parity and `55,448`-gate count with `0` dynamic addresses and `0` branches, 3-step chained parity, `Mach(check=True)` bounded search loop + metered `_set_lane_256`/`_get_bits_256` compliance, `20/20` two-pass checkpointed recovery parity across `kchk=16` vs `kchk=3`, itemized RAM `1,048,404 B <= 2^20 B`, and 60-digit Lemma-2 certification `P_F >= 0.390060325094` with `P_F(eps = 0.0002) = 0.390000001000 >= 0.39`). All `256/256` trials produce distinct 128-byte pairs colliding on the low 10 bits of complete `sha256-r40` via Walk-B and two-pass checkpoint recovery.
2. `r40-walkb-kernel-audit`: Trial 0 audits the exact 4-opcode kernel breakdown and runs `audit_fullwidth_walkb(kernel, 128)` — **`32,768` chained evaluations of the actual full-width 256-bit `WalkB` iteration** (`8,388,608` output bits, observing bit-1 fraction `0.499874` vs `0.500000`, consecutive-step avalanche `127.960/256` vs `128.000`, `8`-bit prefix hits `141` vs expected `128`, and `12`-bit Stage-1 filter hits `10` vs expected `8`; this finite-scale check supports diffusion plausibility on the real 256-bit `WalkB` map without claiming to prove `H1-random-walk-tail` at `2^128` scale). Trials `1..255` independently verify Walk-B post-bijection equivalence and produce `256/256` distinct 128-byte pairs colliding on the low 8 bits of complete `sha256-r40`.

## Appendix A: Exact Verbatim 60-Digit Certificate Values

```text
B0_IDX              = 3817273230
VAR384              = 102
COUPLED_COST        = 1023 (vs std_IV 1214, saved 191)
B0_W                = ['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0xe386f78e']
CV1                 = ['0x28e7d6ea', '0x197c5903', '0xcc9f20f3', '0x6010a8ac', '0x868a18db', '0xebd15c14', '0x4f0bab2c', '0xb6b357ad']
W_PRE               = ['0xa246fe47', '0x444a9eb4', '0xdd1e8ca5', '0x969159e2', '0x7366aeb1', '0x785e34d5', '0x16bdaecc', '0x84e47452']
OFF_SHIFT           = {}
PH                  = 42358 (xor=33040, and=2666, or=2147, andn=4505, out_not=188)
REGISTERS           = 1275 (peak_live=1275, moves=0, code_bytes=185376, sha256=fa68fbf3f9d1dc0385221b4b3bc11b901fa28ee24fd0aad066fcd0fbed0735a9)
RecProg_1lane_gates = 55448 (xor32=274, and32=113, or32=56, not32=1, add32=266, sub32=2)
phase_O1_mem_bytes  = 16384 (<= 1048576)
phase_O2_mem_bytes  = 935712 (<= 1048576)
phase_W_R_mem_bytes = 1048404 (<= 1048576)
table_bytes         = 806144 (nw_tbl=25192 aligned 256b words, n_slots=125960, tmax=125697, kchk=12595)
s1, s2, Tp, KR      = 12, 18, 1930, 14.5
KAPPA, CMAX         = 24, 7
B                   = 1324808280737901466321343068686987136
B_mid               = 308455964722182011772259854
H1_CAP              = 83462921686487792378244613327280190
H2_CAP              = 631717815751028760109588178963
H3_CAP              = 326591
cr                  = 39945711790427523641668813210497402
D_chk               = 3171553139374952254201573101271
rec_calls           = 79945339984224421471659053163716411
rec_calls_total     = 79945339984224421471659053163842373
c_age               = 66117040204845556372417346003581907
P_F                 = 0.390060325094054
P_no_coll           = 0.608547381301750
P_delay             = 0.001282332835333
P_same              = 8.255779517570942e-6
P_2nd_cycle         = 8.069001552866873e-6
P_active_delay      = 1.711455341082983e-5
P_rec               = 0.000015634777540
P_any_cut           = 4.755159471973952e-6
P_key               = 5.613149096461712e-5
P_table             = 6.405168004438010e-12
P_seed              = 3.689323696296158e-34
preprocessing_log2  = 49.33 (exact 49.326708)
```

## Appendix B: Complete Exhibited 256-Bit Supplied-Address Gate-RAM Programs

### B.0 Exhibited 256-Bit Word-Packed Subroutines (`LOAD_PACKED_2POW`, `STORE_PACKED_2POW`)

Used by Phase O2 (`dag` 4x64b/word, `reg_of` 16x16b/word, `out_code` 8x32b/word, aux arrays) and Phase W trail metadata (`LANE_TID` 8x32b/word, `AGE_128` 2x128b/word). Here `k = log2(256 / w_bits)` and `sh = log2(w_bits)` are compile-time constants (`fixed_shift = 0` gates):
```text
LOAD_PACKED_2POW(base, nw, idx, k, sh, mask_w):
  01  wi = idx >> k; lane = and32(idx, (1<<k)-1); bit_off = lane << sh      ; 1 and32 (fixed shifts 0)
  02  ea = add32(base, wi); ok = ult32(wi, nw); IF NOT br(ok): HALT         ; 2 add32, 1 ult32, 1 sel32
  03  w  = one-word-load256(ea)                                             ; 0-gate aligned word load
  04  val = and64(wrap64(variable_logical_shift_r256(w, bit_off)), mask_w)  ; 1 vsh256 (6137), 1 and64 (64)

STORE_PACKED_2POW(base, nw, idx, k, sh, mask_w, val):
  01  wi = idx >> k; lane = and32(idx, (1<<k)-1); bit_off = lane << sh      ; 1 and32
  02  ea = add32(base, wi); ok = ult32(wi, nw); IF NOT br(ok): HALT         ; 2 add32, 1 ult32, 1 sel32
  03  w  = one-word-load256(ea)                                             ; 0-gate aligned word load
  04  smask = variable_logical_shift_l256(mask_w, bit_off)                  ; 1 vsh256 (6137)
  05  sval  = variable_logical_shift_l256(val,    bit_off)                  ; 1 vsh256 (6137)
  06  w_new = or256(and256(w, not256(smask)), sval)                         ; 1 not256 (0), 1 and256 (256), 1 or256 (256)
  07  ea2 = add32(base, wi); ok2 = ult32(wi, nw); IF NOT br(ok2): HALT      ; 2 add32, 1 ult32, 1 sel32
  08  one-word-store256(ea2, w_new)                                         ; 0-gate aligned word store
```

### B.1 Phase O1: Complete Exhibited `OFFLINE_MINE_B0` (`< 16 KiB` RAM, Register-Only, `o1_ops < LIM_O1 = 6755399441121280`, `preproc_b0_K`)

Every helper and scoring operation below executes exclusively covered old-word-RAM primitives (`xor32, and32, or32, not32, add32, sub32, eq32, ult32, sel32, ctz32, add64, ult64, br` + free fixed shifts/rotations; zero RAM arrays, zero dicts/lists), mirroring `_score_o1_variant` and `mine_b0_prefix` in `experiments/r40_walkb.py` line-for-line (exact verified count under `Mach(check=True)`: `1,162,378` ops per `B_0` block = `3,027.03` ops/variant `<= 4,096`):
```text
INLINE PRIMITIVE HELPERS (all fixed shifts/rotates = 0 gates):
  S0_32(x)    := xor32(xor32(ror32(x,2),  ror32(x,13)), ror32(x,22))        ; 2 xor32
  S1_32(x)    := xor32(xor32(ror32(x,6),  ror32(x,11)), ror32(x,25))        ; 2 xor32
  s0_32(x)    := xor32(xor32(ror32(x,7),  ror32(x,18)), shr32(x,3))         ; 2 xor32
  CH_32(x,y,z):= xor32(and32(x,y), and32(not32(x), z))                      ; 1 xor32, 2 and32, 1 not32
  MJ_32(x,y,z):= xor32(xor32(and32(x,y), and32(x,z)), and32(y,z))           ; 2 xor32, 3 and32
  MIN32(x,y)  := sel32(ult32(x,y), x, y)                                    ; 1 ult32, 1 sel32
  ADD2C(v)    := sel32(or32(eq32(v,0), eq32(v,0x80000000)), 0, sub32(61, ctz32(v)<<1)) ; 2 eq32, 1 or32, 1 ctz32, 1 sub32, 1 sel32
  BEST_R(v,mr):= b=ADD2C(v); UNROLL r=1..mr: b=MIN32(ADD2C(sub32(v,r)), b)  ; (mr+1) ADD2C + mr*(sub32+MIN32)

SCORE_O1_VARIANT(cv1[0..7], vi) -> tot [exact 3,027 covered primitives, register-only]:
  01  fa6=and32(vi,1); fa5=and32(vi>>1,1); fe5=and32(vi>>2,1); fr9=and32(vi>>3,1); r9=and32(vi>>4,1); fC=and32(vi>>5,1)
  02  q=vi>>6; md=ult32(2,q); rc=sel32(md, sub32(q,3), q); negK=sel32(md, -K40[11], -K40[10])
  03  C=xor32(add32(negK,rc), fC<<31); e6=sub32(0, sub32(sub32(add32(C,K40[9]), r9), fr9<<31))
  04  e5=sub32(0, sub32(add32(add32(S1_32(C), CH_32(C,C,e6)), K40[8]), fe5<<31))
  05  a5=fa5<<31; a6=fa6<<31; a4=add32(C, MJ_32(0,a6,a5)); a3=add32(add32(C,S0_32(a6)), MJ_32(a6,a5,a4))
  06  a2=add32(add32(sub32(e6,a6),S0_32(a5)), MJ_32(a5,a4,a3)); a1=add32(add32(sub32(e5,a5),S0_32(a4)), MJ_32(a4,a3,a2))
  07  a_t[0..7]=(a1,a2,a3,a4,a5,a6,0,0); (a,b,c,d,e,f,g,h)=cv1[0..7]
  08  UNROLL r=0..7: t1=sub32(a_t[r], add32(S0_32(a), MJ_32(a,b,c)))
        wp[r]=sub32(sub32(sub32(sub32(t1,h), S1_32(e)), CH_32(e,f,g)), K40[r])
        (h,g,f,e,d,c,b,a)=(g,f,e, add32(d,t1), c,b,a, a_t[r])
  09  UNROLL i=0..6: cw[i]=add32(s0_32(wp[i+1]), wp[i]); cw[7]=wp[7]; tot=0
  10  UNROLL k=10..15 (t=k+7, mr=(2 if k<12 else 4)):
        ks=(sel32(md,add32(C,K40[10]),0) if k==10 else sel32(md,0,add32(C,K40[11])) if k==11 else K40[k])
        tot=add32(tot, BEST_R(ks,mr)); bt=99999
        UNROLL rw in (0,1): bt=MIN32(add32(ADD2C(sub32(cw[t-16],rw)), MIN32(BEST_R(K40[t],4), BEST_R(sub32(add32(K40[t],cw[t-16]),rw),4))), bt)
        tot=add32(tot, bt)
  11  b16=99999; UNROLL r16 in (0,1): rm16=sub32(cw[0],r16)
        c16=add32(ADD2C(rm16), MIN32(BEST_R(K40[16],4), BEST_R(add32(K40[16],rm16),4)))
        UNROLL m23 in (0,1): b23=(cw[7] if m23==0 else add32(cw[7],rm16))
          UNROLL r23 in (0,1,2): rm23=sub32(b23,r23)
            b16=MIN32(add32(c16, add32(ADD2C(rm23), MIN32(BEST_R(K40[23],4), BEST_R(add32(K40[23],rm23),4)))), b16)
  12  RETURN add32(tot, b16)

OFFLINE_MINE_B0()  [program-enforced guard o1_ops < LIM_O1 = 6755399441121280]:
  00  best_cost=99999; best_idx=0; best_vi=0; o1_ops=0; idx=0
  01  WHILE br(ult64(idx, 4294967296)):                                     ; exact 2^32 blocks
  02    B0_W[0..14]=0; B0_W[15]=and64(idx, 0xFFFFFFFF)
  03    CV1[0..7] = COMPRESS40(IV, B0_W)                                    ; 1 compression -> 2^32 in target_compressions
  04    vi=0; WHILE br(ult32(vi, 384)):                                     ; exact 384 variants
  05      o1_ops=add64(o1_ops, 3040); IF NOT br(ult64(o1_ops, 6755399441117184)): HALT ; 64-bit program-enforced budget guard
  06      c=SCORE_O1_VARIANT(CV1, vi); lt=ult32(c, best_cost)
  07      best_cost=sel32(lt, c, best_cost); best_idx=sel32(lt, wrap32(idx), best_idx); best_vi=sel32(lt, vi, best_vi)
  08      vi=add32(vi, 1)
  09    idx=add64(idx, 1)
  10  OUTPUT (best_idx=3817273230, best_vi=102, best_cost=1023)
```

### B.2 Phase O2: Complete Lowered Flat-Array `COMPILE_KERNEL` (`935,712` B Aligned RAM `<< 2^20` B, `worst_case <= 2^29`, `preproc_compile_K`)

Every array and temporary wire vector below lives inside strictly 256-bit word-aligned `MEM[0..29240]` (`935,712 B <= 1,048,576 B`) and is accessed exclusively via Appendix B.0 `LOAD_PACKED_2POW` (`10` primitives incl. fixed shifts & load) / `STORE_PACKED_2POW` (`18` primitives incl. fixed shifts, not, load, store) or aligned `one-word-store256`. Every helper passes 32-bit `WIRE` base indices (zero unlowered array notation, zero list returns, zero `pick best` prose, zero surrogate counter, zero `udiv`/`urem`/`mul`, max single-op cap `variable_logical_shift[256] = 6,137 <= 6,375 = K`). Because `experiments/r40_walkb.py` verifies `len(ops) == 42,358` with `all(u > 0 for u in uses[375:])`, zero dead nodes exist and no Pass 1.5 compaction is needed (`EMIT_NODE` populates `REF` and `LUSE` directly and hard-bounds `n_ops < 44,800`):
```text
B.2.0 ALIGNED 256-BIT MEMORY MAP (29,241 words = 935,712 B << 1,048,576 B) & WIRE BANK:
  DAG[0..11199]      (k=2,sh=6,mask=0xFFFFFFFFF) : 4x64b/word; 44,800 ops indexed by idx = nid-375 (nodes 0..374 are the 375 in/out slots)
  REF[0..2815]       (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; 45,056 node refcounts indexed by nid
  LUSE[0..2815]      (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; 45,056 node last-use indices
  OUT_SLOT[0..2815]  (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; 0xFFFF internal, else output slot 0..374
  REG_OF[0..2815]    (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; assigned fixed 256-bit word reg 0..1274
  OUT_CODE[0..5294]  (k=3,sh=5,mask=0xFFFFFFFF)  : 8x32b/word; the 42,358 emitted instruction words in its 42,360 lanes (opcode + low 10 bits of dst, r1, r2); EXT_D/EXT_1/EXT_2[0..165] (k=8,sh=0,mask=1): 256x1b/word, bit 10 of dst/r1/r2 of each instruction; these four arrays are allocated first and consecutively (OUT_CODE at word 0, then EXT_D, EXT_1, EXT_2: words 0..5792, the resident image), then FLIP_CODE (words 5793..5824; its first 24 words, the 188 flip addresses, are kept for Phase W), and the other arrays follow; a packed store beyond a capacity halts (B.0 line 02)
  WIRE[0..559]       (k=3,sh=5,mask=0xFFFFFFFF)  : 8x32b/word; 4,480 packed 32-bit wires (nid<<1)|pol
  FREE_HI[0..63] (16x16b), BORN_OUT[0..23] (16x16b), OUT_NID[0..23] (16x16b), OUT_POL[0..23] (16x16b), FLIP_CODE[0..31] (8x32b)
  O2 code + aligned ROM/scalar tables (<= 256 words = 8,192 B): K40_MEM[0..4] (8x32b/w), CW_MEM[0..0] (8x32b/w),
    WREM_MEM[0..0] (8x32b/w), S0S1_A_ROM[0..13], S0S1_B_ROM[0..13], S1_PH_ROM[0..7], S0_PH_ROM[0..6],
    S0S1_CR_ROM[0..2], S1_IX_ROM[0..3], S0_IX_ROM[0..3] (all 8x32b/w, accessed via R32_GET/R32_SET below)
  WIRE[0..4479] compile-time base offsets (all slots in 0..4479):
    Y_B(j)       := j<<5                  (j=0..7,    slots 0..255)
    W_B(k)       := add32(256, k<<5)      (k=0..39,   slots 256..1535); BUILD_W writes only k=8..37, so W_B(0..2) are reused: RET_B(0):=W_B(0) holds the 32 relabeled a32 wires, RET_B(1):=W_B(1) the 32 S0(a32) wires captured in round t=33, RET_B(2):=W_B(2) the 32 S1(e36) wires
    WSPLIT_B(k)  := add32(1536,(k-16)<<5) (k=16..23,  slots 1536..1791)
    ST_B(0..13)  := 1792 + 32*s           (a,b,c_st,d,e,f,g_st,h,p_prev,D_prev,p_cur,D_cur,e_new,a_new: 1792..2239)
    MISC_B(0..39):= 2240 + 32*m           (p11,S0_w8,V9,s0_w8,a8,e8,S0_a8,T37,t1_9,a9,e9,ch10,a9a8,p_a9a8,
                                           t1_10,e10,a10,maj11,ch11,t1_11,e11,a11,u35,t1_35,e35,u36,e36,u37,e37,
                                           ch38,X38,z39,Q34,a33,a32,a31,e34,e33,e32,e31: 2240..3519)
    TMP_B(0..7)  := 3520 + 32*u           (8 scratch 32-wire vectors: 3520..3775)
    S0S1_TMP_B   := 3776                  (143 wire slots 3776..3918 reserved; the 105-step s0+s1 template uses 32 input + 105 gate slots = 137)
    S0S1_CROSS_B(k) := add32(3936, add32(add32(sub32(k,14)<<4, sub32(k,14)<<2), sub32(k,14))) (11x21=231 slots 3936..4166); PN31_S := 3919 (1 wire slot carrying the next round's p_cur[31]; wire slots 3920..3935 and 4167..4223 are otherwise unused)
    DPV_B(j)     := add32(4224, sel32(ult32(j,13), sel32(eq32(j,9),4,7), sel32(ult32(j,16), sub32(j,13), sub32(j,14)))<<5) (the pivot words j=13..15, 17, 19, 20 (banks 0..2, 3, 5, 6, formed Delta planes) and j=9, 12 (banks 4, 7, imported Delta planes): 8 banks of 32 slots, slots 4224..4479; bank slot i = 2..30 holds Delta_i = W[j]_i ^ W[j]_(i+1), Section 3.2 item 4; the banks of j=9 and 12 are filled with the wires of the retained input nodes in step 02 and, after their last use in BUILD_W(25) and BUILD_W(28), with the Delta planes that the producers e37 and e35 register as outputs; slots 4224..4479)
  PACKED 32-BIT ROM/RAM & WIRE ACCESS PRIMITIVES (100% lowered to Appendix B.0):
    R32_GET(arr,nw,i) := wrap32(LOAD_PACKED_2POW(arr, nw, i, 3, 5, 0xFFFFFFFF))               ; 10 primitives
    R32_SET(arr,nw,i,v):= STORE_PACKED_2POW(arr, nw, i, 3, 5, 0xFFFFFFFF, v)                  ; 18 primitives
    W_GET(slot)       := R32_GET(WIRE, 560, slot)                                             ; 10 primitives
    W_SET(slot, val)  := R32_SET(WIRE, 560, slot, val)                                        ; 18 primitives
    W_GET_I(base, i)  := W_GET(add32(base, i))                                                ; 11 primitives
    W_SET_I(base,i,v) := W_SET(add32(base, i), v)                                             ; 19 primitives
    W_COPY32(db, sb)  := i=0; WHILE br(ult32(i,32)): W_SET_I(db,i,W_GET_I(sb,i)); i=add32(i,1); 1,091 <= 1,152 ops
    W_FLIP(base, idx) := W_SET_I(base, idx, xor32(W_GET_I(base, idx), 1))                     ; 31 primitives

B.2.1 PASS 0 — EXPLICIT ZERO/SENTINEL INIT & SCALAR PLAN DERIVATION (<= 131,072 primitives):
  00  n_ops=0; CV1=COMPRESS40(IV, B0_W(best_idx))                         ; +1 compression in target_compressions
  01  Execute B.1 SCORE_O1_VARIANT lines 01..09 on (CV1, best_vi); store cw[0..7] into CW_MEM via R32_SET(CW_MEM,1,i,cw_i)
  02  b16=99999; r16=0; m23=0; r23=0; rem16=0; rem23=0; r16i=0; WHILE br(ult32(r16i,2)): rm16i=sub32(R32_GET(CW_MEM,1,0),r16i)
        c16=add32(ADD2C(rm16i), MIN32(BEST_R(K40[16],4), BEST_R(add32(K40[16],rm16i),4))); m23i=0
        WHILE br(ult32(m23i,2)): b23=sel32(eq32(m23i,0),R32_GET(CW_MEM,1,7),add32(R32_GET(CW_MEM,1,7),rm16i)); r23i=0
          WHILE br(ult32(r23i,3)): rm23i=sub32(b23,r23i); sc=add32(c16,add32(ADD2C(rm23i),MIN32(BEST_R(K40[23],4),BEST_R(add32(K40[23],rm23i),4))))
            lt=ult32(sc,b16); b16=sel32(lt,sc,b16); r16=sel32(lt,r16i,r16); rem16=sel32(lt,rm16i,rem16)
            m23=sel32(lt,m23i,m23); r23=sel32(lt,r23i,r23); rem23=sel32(lt,rm23i,rem23); r23i=add32(r23i,1)
          m23i=add32(m23i,1)
        r16i=add32(r16i,1)
  03  b35=99999; cin35=0; delta35=0; rem35=0; ct=0; WHILE br(ult32(ct,4)): dl=0
        WHILE br(ult32(dl,2)): rm=sub32(sub32(K40[35],ct),dl); sc=ADD2C(rm); lt=ult32(sc,b35)
          b35=sel32(lt,sc,b35); cin35=sel32(lt,ct,cin35); delta35=sel32(lt,dl,delta35); rem35=sel32(lt,rm,rem35); dl=add32(dl,1)
        ct=add32(ct,1)
  04  wi=0; WHILE br(ult32(wi, 2816)):                                    ; 2,816*13+3 = 36,611 ops (zero uninitialized RAM)
        IF NOT br(ult32(wi, 2816)): HALT
        one-word-store256(add32(REF_BASE,wi), 0); one-word-store256(add32(LUSE_BASE,wi), 0)
        one-word-store256(add32(OUT_SLOT_BASE,wi), M256); wi=add32(wi, 1) ; OUT_SLOT[*] = 0xFFFF
  05  wi=0; WHILE br(ult32(wi, 560)): IF NOT br(ult32(wi,560)): HALT; one-word-store256(add32(WIRE_BASE,wi), 0); wi=add32(wi, 1)
  06  wi=0; WHILE br(ult32(wi, 24)):  IF NOT br(ult32(wi,24)):  HALT; one-word-store256(add32(BORN_OUT_BASE,wi), 0); wi=add32(wi, 1)
  07  wi=0; WHILE br(ult32(wi, 5295)):                                    ; 5,295*9+3 = 47,658 ops (every OUT_CODE lane that no instruction writes stays 0, so the padded image is exact)
        IF NOT br(ult32(wi, 5295)): HALT
        one-word-store256(add32(OUT_CODE_BASE,wi), 0); wi=add32(wi, 1)
  08  wi=0; WHILE br(ult32(wi, 166)):                                     ; 166*13+3 = 2,161 ops (the three extension planes likewise)
        IF NOT br(ult32(wi, 166)): HALT
        one-word-store256(add32(EXT_D_BASE,wi), 0); one-word-store256(add32(EXT_1_BASE,wi), 0)
        one-word-store256(add32(EXT_2_BASE,wi), 0); wi=add32(wi, 1)
  09  wi=0; WHILE br(ult32(wi, 32)):                                      ; 32*9+3 = 291 ops (FLIP_CODE: the 188 flip addresses leave the last 4 lanes of its word 23 unwritten, so they stay 0)
        IF NOT br(ult32(wi, 32)): HALT
        one-word-store256(add32(FLIP_CODE_BASE,wi), 0); wi=add32(wi, 1)

B.2.2 PASS 1 — COMPLETE LOWERED APPEND-ONLY DAG BUILDER (<= 16,777,216 primitives, ZERO CSE, ZERO Pass 1.5):
  ; Wire encoding: 32-bit packed (nid:16 << 1) | pol:1; constant bit b in {0,1}: cbit(b)=or32(0x1FFFE,b); inv(w)=xor32(w,1)
  EMIT_NODE(op, n1, n2) -> nid [exact <= 126 <= 128 primitives]:
    IF NOT br(ult32(n_ops, 44680)): HALT                                  ; hard cap n_ops <= 44,680 (nid = 375 + idx <= 45,055 < 45,056 node-array entries; DAG capacity 44,800)
    sw=and32(ne32(op,3), ult32(n2,n1)); a=sel32(sw,n2,n1); b=sel32(sw,n1,n2)
    idx=n_ops; nid=add32(375, idx); n_ops=add32(idx, 1)
    STORE_PACKED_2POW(DAG, 11200, idx, 2, 6, 0xFFFFFFFFF, or64(or64(op<<32, a<<16), b))
    r1=LOAD_PACKED_2POW(REF,2816,a,4,4,0xFFFF); STORE_PACKED_2POW(REF,2816,a,4,4,0xFFFF, add32(r1,1)); STORE_PACKED_2POW(LUSE,2816,a,4,4,0xFFFF, idx)
    r2=LOAD_PACKED_2POW(REF,2816,b,4,4,0xFFFF); STORE_PACKED_2POW(REF,2816,b,4,4,0xFFFF, add32(r2,1)); STORE_PACKED_2POW(LUSE,2816,b,4,4,0xFFFF, idx)
    RETURN nid
  DAG_X(wa, wb) -> w [<= 145 <= 160 ops]:
    na=wa>>1; pa=and32(wa,1); nb=wb>>1; pb=and32(wb,1)
    IF br(eq32(na,0xFFFF)): RETURN xor32(wb, pa); IF br(eq32(nb,0xFFFF)): RETURN xor32(wa, pb)
    IF br(eq32(na,nb)): RETURN or32(0x1FFFE, xor32(pa,pb)); RETURN or32(EMIT_NODE(0,na,nb)<<1, xor32(pa,pb))
  DAG_A(wa, wb) -> w [<= 154 <= 160 ops]:
    na=wa>>1; pa=and32(wa,1); nb=wb>>1; pb=and32(wb,1)
    IF br(eq32(na,0xFFFF)): RETURN sel32(pa, wb, 0x1FFFE); IF br(eq32(nb,0xFFFF)): RETURN sel32(pb, wa, 0x1FFFE)
    IF br(eq32(na,nb)): RETURN sel32(eq32(pa,pb), wa, 0x1FFFE)
    IF br(and32(eq32(pa,0),eq32(pb,0))): RETURN EMIT_NODE(1,na,nb)<<1
    IF br(and32(eq32(pa,1),eq32(pb,1))): RETURN or32(EMIT_NODE(2,na,nb)<<1, 1)
    RETURN EMIT_NODE(3, sel32(eq32(pa,0),na,nb), sel32(eq32(pa,0),nb,na))<<1   ; mixed polarity: operands chosen first, ONE EMIT_NODE call (21 + 3 + 126 = 150 <= 154)
  DAG_O(wa, wb) -> w [<= 157 <= 160 ops] := xor32(DAG_A(xor32(wa,1), xor32(wb,1)), 1)
  S0_BIT(wb,i) := DAG_X(DAG_X(W_GET_I(wb,and32(add32(i,2),31)), W_GET_I(wb,and32(add32(i,13),31))), W_GET_I(wb,and32(add32(i,22),31))) ; <= 365 ops
  S1_BIT(wb,i) := DAG_X(DAG_X(W_GET_I(wb,and32(add32(i,6),31)), W_GET_I(wb,and32(add32(i,11),31))), W_GET_I(wb,and32(add32(i,25),31))) ; <= 365 ops
  s0_BIT(wb,i) := b=DAG_X(W_GET_I(wb,and32(add32(i,7),31)), W_GET_I(wb,and32(add32(i,18),31))); IF br(ult32(add32(i,3),32)): RETURN DAG_X(b,W_GET_I(wb,add32(i,3))) ELSE: RETURN b
  s1_BIT(wb,i) := b=DAG_X(W_GET_I(wb,and32(add32(i,17),31)), W_GET_I(wb,and32(add32(i,19),31))); IF br(ult32(add32(i,10),32)): RETURN DAG_X(b,W_GET_I(wb,add32(i,10))) ELSE: RETURN b
  S0_WORD(wb,ob)/S1_WORD(wb,ob)/s1_WORD(wb,ob): i=0; WHILE br(ult32(i,32)): W_SET_I(ob,i, S0/S1/s1_BIT(wb,i)); i=add32(i,1) ; <= 16,384 ops
  FA(a, b, c) -> (s, cout) [<= 820 <= 1,024 ops]:
    IF br(eq32(c>>1,0xFFFF)): IF br(and32(c,1)): RETURN (xor32(DAG_X(a,b),1), DAG_O(a,b)) ELSE: RETURN (DAG_X(a,b), DAG_A(a,b))
    IF br(eq32(b>>1,0xFFFF)): SWAP(b,c); GOTO line1; IF br(eq32(a>>1,0xFFFF)): SWAP(a,c); GOTO line1
    t1=DAG_X(a,c); t2=DAG_X(b,c); RETURN (DAG_X(a,t2), DAG_X(c, DAG_A(t1,t2)))
  ADD2_32(ab, bb, cin, ob) [<= 32,768 ops]:
    c=or32(0x1FFFE,cin); i=0; WHILE br(ult32(i,31)): (si,c)=FA(W_GET_I(ab,i),W_GET_I(bb,i),c); W_SET_I(ob,i,si); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(DAG_X(W_GET_I(ab,31),W_GET_I(bb,31)), c))
  ADD2C_32(ab, cval, ob) [<= 16,384 ops]:
    W_COPY32(ob, ab); IF br(eq32(cval,0)): RETURN; tz=ctz32(cval); atz=W_GET_I(ab,tz); W_SET_I(ob,tz, xor32(atz,1))
    IF br(eq32(tz,31)): RETURN; c=atz; i=add32(tz,1); cm=cval; j=0; WHILE br(ult32(j,i)): cm=cm>>1; j=add32(j,1)
    WHILE br(ult32(i,31)): ai=W_GET_I(ab,i); bit=and32(cm,1); cm=cm>>1
      IF br(bit): W_SET_I(ob,i,xor32(DAG_X(ai,c),1)); c=DAG_O(ai,c); i=add32(i,1) ELSE: W_SET_I(ob,i,DAG_X(ai,c)); c=DAG_A(ai,c); i=add32(i,1)
    W_SET_I(ob,31, xor32(DAG_X(W_GET_I(ab,31),c), cval>>31))
  DPV(xb, db) [<= 8,192 ops]: i=2; WHILE br(ult32(i,31)): W_SET_I(db,i, DAG_X(W_GET_I(xb,i),W_GET_I(xb,add32(i,1)))); i=add32(i,1)       ; Delta_i = x_i ^ x_(i+1), i = 2..30 (29 gates)
  ADD2_PIV(ab, xb, db, cin, ob) [<= 32,768 ops]:                  ; ab + xb (x = the shared pivot, Section 3.2 item 4); the carry from column 2 on is q_i = c_i ^ x_i
    c=or32(0x1FFFE,cin); i=0; WHILE br(ult32(i,2)): (si,c)=FA(W_GET_I(ab,i),W_GET_I(xb,i),c); W_SET_I(ob,i,si); i=add32(i,1)
    q=DAG_X(c,W_GET_I(xb,2)); i=2; WHILE br(ult32(i,31)): ai=W_GET_I(ab,i); W_SET_I(ob,i,DAG_X(ai,q)); q=DAG_X(W_GET_I(db,i),DAG_A(DAG_X(ai,W_GET_I(xb,i)),q)); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(W_GET_I(ab,31),q))
  ADD3_COL(x,y,z,u,U,need_u) [<= 1,460 ops] & ADD3_COL_W5(x,w5,z,u,U,need_u) [<= 1,300 ops]:
    w5=DAG_X(x,y) [omitted in _W5]; w6=DAG_X(z,w5); s=DAG_X(U,w6); w9=DAG_X(u,w6); w10=DAG_O(U,xor32(w9,1)); w11=DAG_O(w5,DAG_X(x,z))
    IF br(need_u): un=DAG_X(w6,xor32(w10,1)) ELSE: un=0x1FFFE; RETURN (s, un, DAG_X(w10,xor32(w11,1)))
  ADD3_32(ab, bb, cb, cin, ob) [<= 65,536 ops]:
    a0=W_GET_I(ab,0); b0=W_GET_I(bb,0); c0=W_GET_I(cb,0)
    IF br(eq32(cin,0)): (s0,c1)=FA(a0,b0,c0); W_SET_I(ob,0,s0); u=0x1FFFE; U=c1
    ELIF br(eq32(cin,2)): (s0,c1)=FA(a0,b0,c0); W_SET_I(ob,0,s0); u=0x1FFFF; U=xor32(c1,1)
    ELSE: u0=DAG_X(a0,c0); W_SET_I(ob,0,xor32(DAG_X(u0,b0),1)); u=c0; U=DAG_O(u0,DAG_X(b0,c0))
    i=1; WHILE br(ult32(i,30)): (si,u,U)=ADD3_COL(W_GET_I(ab,i),W_GET_I(bb,i),W_GET_I(cb,i),u,U,1); W_SET_I(ob,i,si); i=add32(i,1)
    (s30,_,U31)=ADD3_COL(W_GET_I(ab,30),W_GET_I(bb,30),W_GET_I(cb,30),u,U,0); W_SET_I(ob,30,s30)
    W_SET_I(ob,31, DAG_X(DAG_X(W_GET_I(ab,31),W_GET_I(bb,31)), DAG_X(W_GET_I(cb,31),U31)))
  CNT5_PAIR(w0,w1,w2,w3,w4) [<= 1,610 ops] & CNT5_W5_PAIR(w0,w1,w2,w3,w4) [<= 1,450 ops]:
    CNT5_PAIR: w5=DAG_X(w0,w1);w6=DAG_X(w0,w2);w7=DAG_X(w2,w5);w8=DAG_O(w5,w6);w9=DAG_X(w3,w7);w10=DAG_X(w4,w7);w11=DAG_A(w9,w10); RETURN (DAG_X(w3,w10),DAG_X(w7,w11),DAG_X(w8,w11))
    CNT5_W5:   w5=DAG_X(w2,w3);w6=DAG_X(w2,w4);w7=DAG_X(w4,w5);w8=DAG_O(w5,w6);w9=DAG_X(w1,w7);w10=DAG_X(w0,w7);w12=DAG_A(xor32(w1,1),w10); RETURN (w9,DAG_X(w7,w8),DAG_X(w8,w12))
  ADD4_INTERLEAVED(s1b, Bb, s0b, Db, has_s1, s1pb, has_s0, s0pb, has_dx, dxb, ob) [<= 131,072 ops; has_s0 = number of leading columns i < has_s0 whose s0 wire is read from s0pb: 0 none, 32 joint-template split, 29 retained Sigma0(a32) bits; later columns use s0_BIT(s0b,i); has_dx = 1: Db is the shared pivot x of Section 3.2 item 4 and dxb holds Delta_i = x_i ^ x_(i+1), i = 2..30, so the final ripple adder carries q_i = c_i ^ x_i]:
    IF br(has_s1): a0=W_GET_I(s1pb,0) ELSE: a0=s1_BIT(s1b,0)
    IF br(ult32(0,has_s0)): c0=W_GET_I(s0pb,0) ELSE: c0=s0_BIT(s0b,0)
    b0=W_GET_I(Bb,0); d0=W_GET_I(Db,0); p=DAG_X(a0,b0); q=DAG_X(c0,d0); W_SET_I(ob,0,DAG_X(p,q))
    k1=DAG_A(a0,b0); k2=DAG_A(c0,d0); k3=DAG_A(p,q); u=k1; U=DAG_O(DAG_X(k1,k2),k3); c2=0x1FFFE
    i=1; WHILE br(ult32(i,30)): IF br(has_s1): ai=W_GET_I(s1pb,i) ELSE: ai=s1_BIT(s1b,i)
      IF br(ult32(i,has_s0)): ci=W_GET_I(s0pb,i) ELSE: ci=s0_BIT(s0b,i)
      (s3,u,U)=ADD3_COL(ai,W_GET_I(Bb,i),ci,u,U,1); di=W_GET_I(Db,i)
      IF br(eq32(has_dx,0)): (si,c2)=FA(s3,di,c2); W_SET_I(ob,i,si)
      ELIF br(eq32(i,1)): W_SET_I(ob,1,DAG_X(s3,di)); c2=DAG_X(DAG_A(s3,di),W_GET_I(Db,2))      ; column 1 stays the half adder; c2 becomes q_2 = c_2 ^ x_2
      ELSE: W_SET_I(ob,i,DAG_X(s3,c2)); c2=DAG_X(W_GET_I(dxb,i),DAG_A(DAG_X(s3,di),c2))    ; sum_i = s3_i ^ q_i, q_(i+1) = Delta_i ^ ((s3_i ^ x_i) & q_i)
      i=add32(i,1)
    IF br(has_s1): a30=W_GET_I(s1pb,30) ELSE: a30=s1_BIT(s1b,30)
    IF br(ult32(30,has_s0)): c30=W_GET_I(s0pb,30) ELSE: c30=s0_BIT(s0b,30)
    (s30,_,U31)=ADD3_COL(a30,W_GET_I(Bb,30),c30,u,U,0); d30=W_GET_I(Db,30)
    IF br(eq32(has_dx,0)): (o30,c31)=FA(s30,d30,c2); W_SET_I(ob,30,o30)
    ELSE: W_SET_I(ob,30,DAG_X(s30,c2)); c31=DAG_X(W_GET_I(dxb,30),DAG_A(DAG_X(s30,d30),c2))
    IF br(has_s1): a31=W_GET_I(s1pb,31) ELSE: a31=s1_BIT(s1b,31)
    IF br(ult32(31,has_s0)): c31s=W_GET_I(s0pb,31) ELSE: c31s=s0_BIT(s0b,31)
    IF br(eq32(has_dx,0)): W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(a31,W_GET_I(Bb,31)),DAG_X(c31s,U31)), DAG_X(W_GET_I(Db,31),c31)))
    ELSE: W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(a31,W_GET_I(Bb,31)),DAG_X(c31s,U31)), c31))        ; c31 = q_31 already contains x_31
  T1HG_ADD3_FUSED(hb, ub, S1b, Wb, cin_tot, ob) [<= 131,072 ops]:
    cin0=and32(cin_tot,1); cin1=cin_tot>>1; u0=W_GET_I(ub,0); h0=W_GET_I(hb,0); s0_u=xor32(u0,cin0)
    IF br(cin0): c1=DAG_O(h0,u0) ELSE: c1=DAG_A(h0,xor32(u0,1))
    (o0,d1)=FA(s0_u,W_GET_I(S1b,0),W_GET_I(Wb,0)); W_SET_I(ob,0,o0); u_p=c1; U_p=DAG_X(c1,d1)
    u1=W_GET_I(ub,1); h1=W_GET_I(hb,1); t1_u=xor32(u1,cin1); IF br(cin1): c_u=DAG_O(h1,u1) ELSE: c_u=DAG_A(h1,xor32(u1,1))
    (o1,u_p,U_p)=ADD3_COL(t1_u,W_GET_I(S1b,1),W_GET_I(Wb,1),u_p,U_p,1); W_SET_I(ob,1,o1)
    i=2; WHILE br(ult32(i,30)): ui=W_GET_I(ub,i); hi=W_GET_I(hb,i); tc=DAG_X(ui,c_u); c_u=DAG_X(hi,DAG_A(ui,DAG_X(hi,c_u)))
      (oi,u_p,U_p)=ADD3_COL(tc,W_GET_I(S1b,i),W_GET_I(Wb,i),u_p,U_p,1); W_SET_I(ob,i,oi); i=add32(i,1)
    u30=W_GET_I(ub,30); h30=W_GET_I(hb,30); t30=DAG_X(u30,c_u); c31=DAG_X(h30,DAG_A(u30,DAG_X(h30,c_u)))
    (o30,_,U31)=ADD3_COL(t30,W_GET_I(S1b,30),W_GET_I(Wb,30),u_p,U_p,0); W_SET_I(ob,30,o30)
    W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(W_GET_I(ub,31),c31),W_GET_I(S1b,31)), DAG_X(W_GET_I(Wb,31),U31)))
  ADD5_FUSED(Ab,Bb,Cb,Db,Eb,ob) [<= 131,072 ops]:
    (o0,u1,U1)=CNT5_PAIR(W_GET_I(Ab,0),W_GET_I(Bb,0),W_GET_I(Cb,0),W_GET_I(Db,0),W_GET_I(Eb,0)); W_SET_I(ob,0,o0)
    (t1,u1,U1)=ADD3_COL(W_GET_I(Ab,1),W_GET_I(Bb,1),W_GET_I(Cb,1),u1,U1,1); (o1,c2)=FA(t1,W_GET_I(Db,1),W_GET_I(Eb,1)); W_SET_I(ob,1,o1); u2=0x1FFFE; U2=c2
    i=2; WHILE br(ult32(i,30)): (ti,u1,U1)=ADD3_COL(W_GET_I(Ab,i),W_GET_I(Bb,i),W_GET_I(Cb,i),u1,U1,1)
      (oi,u2,U2)=ADD3_COL(ti,W_GET_I(Db,i),W_GET_I(Eb,i),u2,U2,1); W_SET_I(ob,i,oi); i=add32(i,1)
    (t30,_,U1_31)=ADD3_COL(W_GET_I(Ab,30),W_GET_I(Bb,30),W_GET_I(Cb,30),u1,U1,0)
    (o30,_,U2_31)=ADD3_COL(t30,W_GET_I(Db,30),W_GET_I(Eb,30),u2,U2,0); W_SET_I(ob,30,o30)
    W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(DAG_X(W_GET_I(Ab,31),W_GET_I(Bb,31)),DAG_X(W_GET_I(Cb,31),U1_31)),W_GET_I(Db,31)), DAG_X(W_GET_I(Eb,31),U2_31)))
  ADD5_W5_FUSED(Xb,W5b,Zb,Db,Eb,cin,ob) [<= 131,072 ops]:
    IF br(eq32(and32(cin,1),0)): cb1=cin>>1
      (o0,u1,U1)=CNT5_W5_PAIR(W_GET_I(Xb,0),W_GET_I(W5b,0),W_GET_I(Zb,0),W_GET_I(Db,0),W_GET_I(Eb,0)); W_SET_I(ob,0,o0)
      (t1,u1,U1)=ADD3_COL_W5(W_GET_I(Xb,1),W_GET_I(W5b,1),W_GET_I(Zb,1),u1,U1,1); d1=W_GET_I(Db,1); e1=W_GET_I(Eb,1)
      IF br(eq32(cb1,0)): (o1,c2)=FA(t1,d1,e1); W_SET_I(ob,1,o1); u2=0x1FFFE; U2=c2
      ELIF br(eq32(cb1,2)): (o1,c2)=FA(t1,d1,e1); W_SET_I(ob,1,o1); u2=0x1FFFF; U2=xor32(c2,1)
      ELSE: u0=DAG_X(t1,e1); W_SET_I(ob,1,xor32(DAG_X(u0,d1),1)); u2=e1; U2=DAG_O(u0,DAG_X(d1,e1))
      i=2; WHILE br(ult32(i,30)): (ti,u1,U1)=ADD3_COL_W5(W_GET_I(Xb,i),W_GET_I(W5b,i),W_GET_I(Zb,i),u1,U1,1)
        (oi,u2,U2)=ADD3_COL(ti,W_GET_I(Db,i),W_GET_I(Eb,i),u2,U2,1); W_SET_I(ob,i,oi); i=add32(i,1)
      (t30,_,U1_31)=ADD3_COL_W5(W_GET_I(Xb,30),W_GET_I(W5b,30),W_GET_I(Zb,30),u1,U1,0)
      (o30,_,U2_31)=ADD3_COL(t30,W_GET_I(Db,30),W_GET_I(Eb,30),u2,U2,0); W_SET_I(ob,30,o30)
      W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(W_GET_I(W5b,31),DAG_X(W_GET_I(Zb,31),U1_31)),W_GET_I(Db,31)), DAG_X(W_GET_I(Eb,31),U2_31))); RETURN
    ca=MIN32(2,cin); cb=sub32(cin,ca); FIRST3_W5(Xb,W5b,Zb,ca,TMP_B(7)); ADD3_32(TMP_B(7),Db,Eb,cb,ob)
  FIRST3_W5(Xb,W5b,Zb,ca,tb) [<= 65,536 ops; the first 3-operand stage of the odd-cin path of ADD5_W5_FUSED: tb = (Xb + Ch pair W5b + Zb + ca) mod 2^32]:
    x0=W_GET_I(Xb,0); w0=W_GET_I(W5b,0); z0=W_GET_I(Zb,0)
    IF br(eq32(ca,0)): W_SET_I(tb,0,DAG_X(w0,z0)); c1=DAG_X(x0,DAG_A(w0,DAG_X(x0,z0))); u=0x1FFFE; U=c1
    ELIF br(eq32(ca,2)): W_SET_I(tb,0,DAG_X(w0,z0)); c1=DAG_X(x0,DAG_A(w0,DAG_X(x0,z0))); u=0x1FFFF; U=xor32(c1,1)
    ELSE: W_SET_I(tb,0,xor32(DAG_X(w0,z0),1)); u=x0; U=DAG_O(w0,DAG_X(x0,z0))
    i=1; WHILE br(ult32(i,30)): (oi,u,U)=ADD3_COL_W5(W_GET_I(Xb,i),W_GET_I(W5b,i),W_GET_I(Zb,i),u,U,1); W_SET_I(tb,i,oi); i=add32(i,1)
    (o30,_,U31)=ADD3_COL_W5(W_GET_I(Xb,30),W_GET_I(W5b,30),W_GET_I(Zb,30),u,U,0); W_SET_I(tb,30,o30)
    W_SET_I(tb,31, DAG_X(W_GET_I(W5b,31),DAG_X(W_GET_I(Zb,31),U31)))
  ADD6_INTERLEAVED_X38(s1b,W31b,s0pb,W22b,e34b,ch38b,ob) [<= 262,144 ops]:
    (s5_0,u1,U1)=CNT5_PAIR(s1_BIT(s1b,0),W_GET_I(W31b,0),W_GET_I(s0pb,0),W_GET_I(W22b,0),W_GET_I(e34b,0)); (o0,c6)=FA(s5_0,W_GET_I(ch38b,0),0x1FFFE); W_SET_I(ob,0,o0)
    (t1,u1,U1)=ADD3_COL(s1_BIT(s1b,1),W_GET_I(W31b,1),W_GET_I(s0pb,1),u1,U1,1); (s5_1,c2)=FA(t1,W_GET_I(W22b,1),W_GET_I(e34b,1))
    u2=0x1FFFE; U2=c2; (o1,c6)=FA(s5_1,W_GET_I(ch38b,1),c6); W_SET_I(ob,1,o1)
    i=2; WHILE br(ult32(i,30)): (ti,u1,U1)=ADD3_COL(s1_BIT(s1b,i),W_GET_I(W31b,i),W_GET_I(s0pb,i),u1,U1,1)
      (s5i,u2,U2)=ADD3_COL(ti,W_GET_I(W22b,i),W_GET_I(e34b,i),u2,U2,1); (oi,c6)=FA(s5i,W_GET_I(ch38b,i),c6); W_SET_I(ob,i,oi); i=add32(i,1)
    (t30,_,U1_31)=ADD3_COL(s1_BIT(s1b,30),W_GET_I(W31b,30),W_GET_I(s0pb,30),u1,U1,0)
    (s5_30,_,U2_31)=ADD3_COL(t30,W_GET_I(W22b,30),W_GET_I(e34b,30),u2,U2,0); (o30,c6)=FA(s5_30,W_GET_I(ch38b,30),c6); W_SET_I(ob,30,o30)
    s5_31=DAG_X(DAG_X(DAG_X(DAG_X(s1_BIT(s1b,31),W_GET_I(W31b,31)),DAG_X(W_GET_I(s0pb,31),U1_31)),W_GET_I(W22b,31)),DAG_X(W_GET_I(e34b,31),U2_31))
    W_SET_I(ob,31, DAG_X(DAG_X(s5_31,W_GET_I(ch38b,31)), c6))
  ROUND_INTERLEAVED(ab,bb,cb,db,eb,fb,gb,hb,ppb,Dpb,wb,cin_tot,delta,rem,is_r34,have31,emit31,enb,anb,pcb,Dcb,capb) [<= 262,144 ops; capb != 0 (only t=33) copies the 32 S0_BIT wires s0i to the wire vector capb; have31=(t>12) reads PN31_S, emit31=(t<34) writes it]:
    cin0=and32(cin_tot,1); cin1=cin_tot>>1; tz=sel32(eq32(rem,0),32,ctz32(rem)); c_e=or32(0x1FFFE,delta); c_a=or32(0x1FFFE,delta); rm=rem; i=0
    WHILE br(ult32(i,32)): ei=W_GET_I(eb,i); fi=W_GET_I(fb,i); gi=W_GET_I(gb,i); hi=W_GET_I(hb,i); ai=W_GET_I(ab,i); bi=W_GET_I(bb,i)
      dci=DAG_X(fi,gi); W_SET_I(Dcb,i,dci); ui=DAG_X(W_GET_I(Dpb,i),DAG_A(ei,dci)); s1i=S1_BIT(eb,i); wi=W_GET_I(wb,i)
      IF br(eq32(i,0)): s0u=xor32(ui,cin0); IF br(cin0): c1=DAG_O(hi,ui) ELSE: c1=DAG_A(hi,xor32(ui,1)); (t1r,d1)=FA(s0u,s1i,wi); u_p=c1; U_p=DAG_X(c1,d1)
      ELIF br(eq32(i,1)): tc=xor32(ui,cin1); IF br(cin1): c_u=DAG_O(hi,ui) ELSE: c_u=DAG_A(hi,xor32(ui,1)); (t1r,u_p,U_p)=ADD3_COL(tc,s1i,wi,u_p,U_p,1)
      ELIF br(ult32(i,30)): tc=DAG_X(ui,c_u); c_u=DAG_X(hi,DAG_A(ui,DAG_X(hi,c_u))); (t1r,u_p,U_p)=ADD3_COL(tc,s1i,wi,u_p,U_p,1)
      ELIF br(eq32(i,30)): tc=DAG_X(ui,c_u); c_u=DAG_X(hi,DAG_A(ui,DAG_X(hi,c_u))); (t1r,_,U_p)=ADD3_COL(tc,s1i,wi,u_p,U_p,0)
      ELSE: t1r=DAG_X(DAG_X(DAG_X(ui,c_u),s1i), DAG_X(wi,U_p))
      rbit=and32(rm,1); rm=rm>>1
      IF br(ult32(i,tz)): t1i=t1r
      ELIF br(eq32(i,tz)): t1i=xor32(t1r,1); c_k=t1r
      ELIF br(ult32(i,31)): IF br(rbit): t1i=xor32(DAG_X(t1r,c_k),1); c_k=DAG_O(t1r,c_k) ELSE: t1i=DAG_X(t1r,c_k); c_k=DAG_A(t1r,c_k)
      ELSE: t1i=xor32(DAG_X(t1r,c_k), rbit)
      di=W_GET_I(db,i)
      IF br(is_r34): W_SET_I(TMP_B(2),i,t1i)                                                   ; round 34: t1 bits are collected, e34 = d + T1 + delta is a pivot adder after the loop (Section 3.2 item 4)
      ELIF br(ult32(i,31)): (eni,c_e)=FA(di,t1i,c_e); W_SET_I(enb,i,eni)
      ELSE: W_SET_I(enb,31,DAG_X(DAG_X(di,t1i),c_e))
      IF br(and32(eq32(i,31),have31)): pci=W_GET(PN31_S) ELSE: pci=DAG_X(ai,bi)
      W_SET_I(pcb,i,pci); IF br(eq32(is_r34,0)): IF br(eq32(and32(eq32(i,31),emit31),0)): mji=DAG_X(bi,DAG_A(pci,W_GET_I(ppb,i))) END IF
        s0i=S0_BIT(ab,i); IF br(ne32(capb,0)): W_SET_I(capb,i,s0i)
        IF br(eq32(i,0)): IF br(eq32(delta,0)): (an0,c1a)=FA(t1i,s0i,mji); W_SET_I(anb,0,an0); u_a=0x1FFFE; U_a=c1a
                          ELSE: u0a=DAG_X(t1i,mji); W_SET_I(anb,0,xor32(DAG_X(u0a,s0i),1)); u_a=mji; U_a=DAG_O(u0a,DAG_X(s0i,mji))
        ELIF br(ult32(i,30)): (ani,u_a,U_a)=ADD3_COL(t1i,s0i,mji,u_a,U_a,1); W_SET_I(anb,i,ani)
        ELIF br(eq32(i,30)): (an30,_,U_a)=ADD3_COL(t1i,s0i,mji,u_a,U_a,0); W_SET_I(anb,30,an30)
        ELSE: IF br(emit31): pn=DAG_X(DAG_X(DAG_X(t1i,s0i),U_a),DAG_A(pci,xor32(W_GET_I(ppb,i),1))); W_SET_I(anb,31,DAG_X(pn,ai)); W_SET(PN31_S,pn) ELSE: W_SET_I(anb,31, DAG_X(DAG_X(t1i,s0i), DAG_X(mji,U_a)))
      ELSE: W_SET_I(TMP_B(3),i,DAG_A(pci,W_GET_I(cb,i)))                                       ; round 34: mj_sh bits are collected
      i=add32(i, 1)
    IF br(is_r34):                                                                           ; pivot pair of round 34: e34 = d + t1 + delta, Q34 = mj_sh + t1 + delta (DPV_B(13) is free after BUILD_W(31))
      DPV(TMP_B(2),DPV_B(13))
      ADD2_PIV(db,TMP_B(2),DPV_B(13),delta,enb)
      ADD2_PIV(TMP_B(3),TMP_B(2),DPV_B(13),delta,anb)
  GET_S1_SPLIT(k, ob) [<= 20,480 ops]:
    W_COPY32(S0S1_TMP_B, W_B(k)); p=0; WHILE br(ult32(p,64)): si=R32_GET(S1_PH_ROM,8,p); ia=R32_GET(S0S1_A_ROM,14,si); ib=R32_GET(S0S1_B_ROM,14,si)
      W_SET_I(S0S1_TMP_B, add32(32,si), DAG_X(W_GET_I(S0S1_TMP_B,ia), W_GET_I(S0S1_TMP_B,ib))); p=add32(p,1)
    c=0; WHILE br(ult32(c,21)): W_SET_I(S0S1_CROSS_B(k),c, W_GET_I(S0S1_TMP_B, R32_GET(S0S1_CR_ROM,3,c))); c=add32(c,1)
    i=0; WHILE br(ult32(i,32)): W_SET_I(ob,i, W_GET_I(S0S1_TMP_B, R32_GET(S1_IX_ROM,4,i))); i=add32(i,1)
  GET_S0_SPLIT(k, ob) [<= 20,480 ops]:
    W_COPY32(S0S1_TMP_B, W_B(k)); c=0; WHILE br(ult32(c,21)): W_SET_I(S0S1_TMP_B, R32_GET(S0S1_CR_ROM,3,c), W_GET_I(S0S1_CROSS_B(k),c)); c=add32(c,1)
    p=0; WHILE br(ult32(p,41)): si=R32_GET(S0_PH_ROM,7,p); ia=R32_GET(S0S1_A_ROM,14,si); ib=R32_GET(S0S1_B_ROM,14,si)
      W_SET_I(S0S1_TMP_B, add32(32,si), DAG_X(W_GET_I(S0S1_TMP_B,ia), W_GET_I(S0S1_TMP_B,ib))); p=add32(p,1)
    i=0; WHILE br(ult32(i,32)): W_SET_I(ob,i, W_GET_I(S0S1_TMP_B, R32_GET(S0_IX_ROM,4,i))); i=add32(i,1)
  GET_S0_RET(ob) [<= 1,024 ops]: i=0; WHILE br(ult32(i,29)): W_SET_I(ob,i,add32(256,i)<<1); i=add32(i,1)      ; wires of the retained input nodes 256..284
  S0W8_EMIT() [<= 16,384 ops]: i=0; WHILE br(ult32(i,29)): pi=W_GET_I(MISC_B(p11),and32(add32(i,7),31)); W_SET_I(MISC_B(s0_w8),i, DAG_X(pi,W_GET_I(W_B(8),add32(i,3)))); i=add32(i,1)
        i=29; WHILE br(ult32(i,32)): W_SET_I(MISC_B(s0_w8),i, W_GET_I(MISC_B(p11),and32(add32(i,7),31))); i=add32(i,1)      ; bits 29..31 of s0(W[8]) have two terms: no gate
  BUILD_W(k) [called once per k=8..37 in ascending order, non-recursive]:
    IF br(ult32(k,16)): W_COPY32(W_B(k), Y_B(sub32(k,8)))
    ELIF br(eq32(k,16)): GET_S1_SPLIT(14,TMP_B(0)); ADD2_PIV(TMP_B(0),W_B(9),DPV_B(9),r16,WSPLIT_B(16)); R32_SET(WREM_MEM,1,0,rem16); ADD2C_32(WSPLIT_B(16),rem16,W_B(16))
    ELIF br(ult32(k,23)): cwk=R32_GET(CW_MEM,1,sub32(k,16)); Kk=R32_GET(K40_MEM,5,k); bc=99999; brw=0; rw=0
      WHILE br(ult32(rw,2)): rm=sub32(cwk,rw); sc=add32(ADD2C(rm), MIN32(BEST_R(Kk,4), BEST_R(add32(Kk,rm),4)))
        lt=ult32(sc,bc); bc=sel32(lt,sc,bc); brw=sel32(lt,rw,brw); rw=add32(rw,1)
      GET_S1_SPLIT(sub32(k,2),TMP_B(0))
      IF br(ult32(18,k)):                                                                     ; k=19..22
        j=sub32(k,7)
        IF br(ult32(12,j)): DPV(W_B(j),DPV_B(j))                                                  ; k=20..22: formed Delta planes of W[13..15]; k=19: the planes of W[12] are imported
        ADD2_PIV(TMP_B(0),W_B(j),DPV_B(j),brw,WSPLIT_B(k))                                       ; k=19..22: earlier word of the pair (k,k+9), pivot W[j], j=12..15
      ELSE: ADD2_32(TMP_B(0),W_B(sub32(k,7)),brw,WSPLIT_B(k))
      rmk=sub32(cwk,brw); R32_SET(WREM_MEM,1,sub32(k,16),rmk); ADD2C_32(WSPLIT_B(k),rmk,W_B(k))
    ELIF br(eq32(k,23)): GET_S1_SPLIT(21,TMP_B(0)); w16b=sel32(eq32(m23,0),W_B(16),WSPLIT_B(16))
      S0W8_EMIT(); ADD3_32(TMP_B(0),w16b,MISC_B(s0_w8),r23,WSPLIT_B(23)); R32_SET(WREM_MEM,1,7,rem23); ADD2C_32(WSPLIT_B(23),rem23,W_B(23))
    ELSE: hs1=ult32(k,27); hs0=and32(ult32(28,k),ult32(k,40))
      IF br(hs1): GET_S1_SPLIT(sub32(k,2),TMP_B(0))
      IF br(hs0): GET_S0_SPLIT(sub32(k,15),TMP_B(1))
      IF br(eq32(k,25)): GET_S0_RET(TMP_B(1))                                  ; k=25: s0(W[10]) bits 0..28 are the retained Sigma0(a32) input wires
      pv=0
      IF br(ult32(23,k)):
        IF br(or32(eq32(k,25),eq32(k,28))): pv=sub32(k,16)                                 ; k=25 (W[9]) and k=28 (W[12]): later endpoints of (16,25) and (19,28), imported Delta planes
        ELIF br(ult32(k,28)): pv=sub32(k,7)                                                 ; k=24, 26, 27: earlier endpoints of (24,33), (26,35), (27,36), pivot W[k-7]
        ELIF br(ult32(k,32)): pv=sub32(k,16)                                                ; k=29..31: later endpoints of (20,29), (21,30), (22,31), pivot W[k-16]
        ELIF br(or32(eq32(k,33),or32(eq32(k,35),eq32(k,36)))): pv=sub32(k,16)             ; k=33, 35, 36: later endpoints of (24,33), (26,35), (27,36); k=32, 34, 37: none
      sh=sel32(eq32(k,25),29,sel32(hs0,32,0))
      IF br(eq32(pv,0)): ADD4_INTERLEAVED(W_B(sub32(k,2)),W_B(sub32(k,7)),W_B(sub32(k,15)),W_B(sub32(k,16)),hs1,TMP_B(0),sh,TMP_B(1),0,0,W_B(k))
      ELIF br(eq32(pv,sub32(k,7))): DPV(W_B(pv),DPV_B(pv)); ADD4_INTERLEAVED(W_B(sub32(k,2)),W_B(sub32(k,16)),W_B(sub32(k,15)),W_B(pv),hs1,TMP_B(0),sh,TMP_B(1),1,DPV_B(pv),W_B(k))   ; earlier word of the pair: B and D swapped so that D = pivot
      ELSE: ADD4_INTERLEAVED(W_B(sub32(k,2)),W_B(sub32(k,7)),W_B(sub32(k,15)),W_B(pv),hs1,TMP_B(0),sh,TMP_B(1),1,DPV_B(pv),W_B(k))   ; later word: D = W[k-16] = pivot, Delta planes from the earlier word or imported (k=25, 28)
  EMIT_WALK_B_40R():
    01  j=0; WHILE br(ult32(j,8)): i=0; WHILE br(ult32(i,32)): W_SET_I(Y_B(j),i, add32(j<<5,i)<<1); i=add32(i,1); j=add32(j,1)
        BUILD_W(8); BUILD_W(9); BUILD_W(10); BUILD_W(11)
    02  i=0; WHILE br(ult32(i,32)): W_SET_I(MISC_B(p11),i, DAG_X(W_GET_I(W_B(8),i), W_GET_I(W_B(8),and32(add32(i,11),31)))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(MISC_B(S0_w8),i, DAG_X(W_GET_I(MISC_B(p11),and32(add32(i,2),31)), W_GET_I(W_B(8),and32(add32(i,22),31))))
          W_SET_I(MISC_B(t1_9),i, add32(285,i)<<1); i=add32(i,1)   ; t1_9 = wires of the retained e37 input nodes 285..316 (no gate; Sigma1(W[8]) is not formed)
        i=2; WHILE br(ult32(i,31)): W_SET_I(DPV_B(9),i, add32(317,sub32(i,2))<<1); W_SET_I(DPV_B(12),i, add32(346,sub32(i,2))<<1); i=add32(i,1)   ; imported Delta planes: wires of the retained input nodes 317..345 (Delta(V9)) and 346..374 (Delta(t1_35)), no gate
          ; no s0_w8 emission here: the 29 XORs of s0(W[8]) are emitted by S0W8_EMIT inside BUILD_W(23), where the first consumer needs them
        W_COPY32(a8,W_B(8)); W_COPY32(e8,W_B(8)); W_COPY32(S0_a8,S0_w8)
        IF br(fe5): W_FLIP(a8,31); W_FLIP(S0_a8,29); W_FLIP(S0_a8,18); W_FLIP(S0_a8,9)
        IF br(xor32(fe5,fa5)): W_FLIP(e8,31)
    03  IF br(fr9): W_FLIP(t1_9,31)
        W_COPY32(e9,t1_9)
        IF br(fa6): W_FLIP(e9,31)
        ADD2_32(t1_9,S0_a8,0,a9)
    04  cm=C; i=0; WHILE br(ult32(i,32)): e9i=W_GET_I(e9,i); e8i=W_GET_I(e8,i)
          IF br(and32(cm,1)): W_SET_I(ch10,i,DAG_O(xor32(e9i,1),e8i)) ELSE: W_SET_I(ch10,i,DAG_A(e9i,e8i))
          cm=cm>>1; i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(a9a8,i,DAG_A(W_GET_I(a9,i),W_GET_I(a8,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(p_a9a8,i,DAG_X(W_GET_I(a9,i),W_GET_I(a8,i))); i=add32(i,1)
        S1_WORD(e9,TMP_B(0)); ke10=sel32(eq32(mode,0),0,add32(C,R32_GET(K40_MEM,5,10)))
        IF br(eq32(mode,0)): ADD3_32(TMP_B(0),ch10,W_B(10),rc,t1_10); IF br(fC): W_FLIP(t1_10,31)
        ELSE: bc=99999; br10=0; r=0; WHILE br(ult32(r,3)): sc=ADD2C(sub32(ke10,r)); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br10=sel32(lt,r,br10); r=add32(r,1)
          ADD3_32(TMP_B(0),ch10,W_B(10),br10,TMP_B(1)); ADD2C_32(TMP_B(1),sub32(ke10,br10),t1_10)
        W_COPY32(e10,t1_10); S0_WORD(a9,TMP_B(0)); ADD3_32(t1_10,TMP_B(0),a9a8,0,a10)
    05  i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(p_prev),i,DAG_X(W_GET_I(a10,i),W_GET_I(a9,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(maj11,i,DAG_X(W_GET_I(a9,i),DAG_A(W_GET_I(ST_B(p_prev),i),W_GET_I(p_a9a8,i)))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_prev),i,DAG_X(W_GET_I(e9,i),W_GET_I(e8,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ch11,i,DAG_X(W_GET_I(e8,i),DAG_A(W_GET_I(e10,i),W_GET_I(ST_B(D_prev),i)))); i=add32(i,1)
        S1_WORD(e10,TMP_B(0)); ke11=sel32(eq32(mode,1),0,add32(C,R32_GET(K40_MEM,5,11)))
        IF br(eq32(mode,1)): ADD3_32(TMP_B(0),ch11,W_B(11),rc,t1_11); IF br(fC): W_FLIP(t1_11,31)
        ELSE: bc=99999; br11=0; r=0; WHILE br(ult32(r,3)): sc=ADD2C(sub32(ke11,r)); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br11=sel32(lt,r,br11); r=add32(r,1)
          ADD3_32(TMP_B(0),ch11,W_B(11),br11,TMP_B(1)); ADD2C_32(TMP_B(1),sub32(ke11,br11),t1_11)
        W_COPY32(e11,t1_11); S0_WORD(a10,TMP_B(0)); ADD3_32(t1_11,TMP_B(0),maj11,0,a11)
        W_COPY32(ST_B(a),a11); W_COPY32(ST_B(b),a10); W_COPY32(ST_B(c_st),a9); W_COPY32(ST_B(d),a8)
        W_COPY32(ST_B(e),e11); W_COPY32(ST_B(f),e10); W_COPY32(ST_B(g_st),e9); W_COPY32(ST_B(h),e8)
    06  t=12; WHILE br(ult32(t,35)): BUILD_W(t); Kt=R32_GET(K40_MEM,5,t); bc=99999; bw=W_B(t); bct=0; bdl=0; brm=0
          has_sp=and32(ult32(15,t),ult32(t,24)); n_c=sel32(has_sp,2,1); ci=0
          WHILE br(ult32(ci,n_c)): wb=sel32(eq32(ci,0),W_B(t),WSPLIT_B(t)); kv=sel32(eq32(ci,0),Kt,add32(R32_GET(WREM_MEM,1,and32(sub32(t,16),7)),Kt))   ; index masked to 0..7: the operand not selected (ci=0) is read in range
            ct=0; WHILE br(ult32(ct,4)): dl=0; WHILE br(ult32(dl,2)): rm=sub32(sub32(kv,ct),dl); sc=ADD2C(rm)
              lt=ult32(sc,bc); bc=sel32(lt,sc,bc); bw=sel32(lt,wb,bw); bct=sel32(lt,ct,bct); bdl=sel32(lt,dl,bdl); brm=sel32(lt,rm,brm); dl=add32(dl,1)
            ct=add32(ct,1)
          ci=add32(ci,1)
          ROUND_INTERLEAVED(ST_B(a..h,p_prev,D_prev),bw,bct,bdl,brm,eq32(t,34),ult32(12,t),ult32(t,34),ST_B(e_new,a_new,p_cur,D_cur),sel32(eq32(t,33),RET_B(1),0))
          W_COPY32(ST_B(p_prev),ST_B(p_cur)); W_COPY32(ST_B(D_prev),ST_B(D_cur)); W_COPY32(ST_B(h),ST_B(g_st)); W_COPY32(ST_B(g_st),ST_B(f))
          W_COPY32(ST_B(f),ST_B(e)); W_COPY32(ST_B(e),ST_B(e_new)); W_COPY32(ST_B(d),ST_B(c_st)); W_COPY32(ST_B(c_st),ST_B(b)); W_COPY32(ST_B(b),ST_B(a)); W_COPY32(ST_B(a),ST_B(a_new)); t=add32(t,1)
    07  W_COPY32(Q34,ST_B(a)); W_COPY32(a33,ST_B(b)); W_COPY32(a32,ST_B(c_st)); W_COPY32(a31,ST_B(d))
        W_COPY32(e34,ST_B(e)); W_COPY32(e33,ST_B(f)); W_COPY32(e32,ST_B(g_st)); W_COPY32(e31,ST_B(h)); BUILD_W(35)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_cur),i,DAG_X(W_GET_I(e33,i),W_GET_I(e32,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(u35,i,DAG_X(W_GET_I(ST_B(D_prev),i),DAG_A(W_GET_I(e34,i),W_GET_I(ST_B(D_cur),i)))); i=add32(i,1)
        W_COPY32(ST_B(D_prev),ST_B(D_cur)); S1_WORD(e34,TMP_B(0)); T1HG_ADD3_FUSED(e31,u35,TMP_B(0),W_B(35),cin35,TMP_B(1)); ADD2C_32(TMP_B(1),rem35,t1_35); DPV(t1_35,DPV_B(12)); ADD2_PIV(a31,t1_35,DPV_B(12),delta35,e35)
    08  BUILD_W(36); K36=R32_GET(K40_MEM,5,36); bc=99999; br36=0; r=0; WHILE br(ult32(r,5)): sc=add32(sel32(eq32(and32(r,1),0),517,520),ADD2C(sub32(K36,r))); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br36=sel32(lt,r,br36); r=add32(r,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_cur),i,DAG_X(W_GET_I(e34,i),W_GET_I(e33,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(u36,i,DAG_X(W_GET_I(ST_B(D_prev),i),DAG_A(W_GET_I(e35,i),W_GET_I(ST_B(D_cur),i)))); i=add32(i,1)
        W_COPY32(ST_B(D_prev),ST_B(D_cur)); S1_WORD(e35,TMP_B(0)); ADD5_W5_FUSED(e32,u36,TMP_B(0),a32,W_B(36),br36,TMP_B(1)); ADD2C_32(TMP_B(1),sub32(K36,br36),e36)
        BUILD_W(37); K37=R32_GET(K40_MEM,5,37); bc=99999; br37=0; r=0; WHILE br(ult32(r,5)): sc=add32(sel32(eq32(and32(r,1),0),517,520),ADD2C(sub32(K37,r))); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br37=sel32(lt,r,br37); r=add32(r,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_cur),i,DAG_X(W_GET_I(e35,i),W_GET_I(e34,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(u37,i,DAG_X(W_GET_I(ST_B(D_prev),i),DAG_A(W_GET_I(e36,i),W_GET_I(ST_B(D_cur),i)))); i=add32(i,1)
        S1_WORD(e36,RET_B(2)); FIRST3_W5(e33,u37,a33,2,TMP_B(2)); ADD2_32(TMP_B(2),W_B(37),sub32(1,r9),T37); ADD2C_32(T37,sub32(K37,br37),V9); DPV(V9,DPV_B(9)); ADD2_PIV(RET_B(2),V9,DPV_B(9),r9,e37)   ; br37=3 (builder assertion): first stage cin 2 + (1-r9) + r9 = 3; V9 = e37 - Sigma1(e36) - r9 is the output word of slot 1; DPV_B(12) and DPV_B(9) now hold the Delta planes of t1_35 and V9 (the banks of the imported planes are free after BUILD_W(28))
    09  i=0; WHILE br(ult32(i,32)): W_SET_I(ch38,i, DAG_A(xor32(W_GET_I(e37,i),1), W_GET_I(e35,i))); i=add32(i,1)
        GET_S0_SPLIT(23,TMP_B(0)); ADD6_INTERLEAVED_X38(W_B(36),W_B(31),TMP_B(0),W_B(22),e34,ch38,X38)
        s1_WORD(W_B(37),TMP_B(0)); GET_S0_SPLIT(24,TMP_B(1)); ADD5_FUSED(TMP_B(0),W_B(32),TMP_B(1),W_B(23),e35,z39)
    10  Output registration (375 slots): first the slot-0 polarity flip e36o = e36 ^ F (W_FLIP(e36,31), executed only when xor32(fe5,fa5) = 1); then the relabeling i=0; WHILE br(ult32(i,32)): W_SET_I(RET_B(0),i, W_GET_I(a32,and32(add32(i<<2,i),31))); i=add32(i,1). Then OUT_W(j,i) := W_GET_I(OUT_B[j],i) for j=0..7 with compile-time bases OUT_B = (e36,V9,RET_B(0),X38,t1_35,Q34,a33,z39); OUT_W(8,i) := W_GET_I(RET_B(1),and32(add32(add32(i<<2,i),13),31)) (retained Sigma0(a32) bit (5i+13) mod 32); OUT_W(9,i) := W_GET_I(e37,i); OUT_W(10,i) := W_GET_I(DPV_B(9),add32(i,2)); OUT_W(11,i) := W_GET_I(DPV_B(12),add32(i,2)) (the retained Delta planes of V9 and t1_35):
        UNROLL j=0..11 (slot base sb=j<<5 for j<=7, sb=256 for j=8, sb=285 for j=9, sb=317 for j=10, sb=346 for j=11; count nw=29 for j=8, 10, 11, nw=32 otherwise): i=0; WHILE br(ult32(i,nw)): sl=add32(sb,i); w=OUT_W(j,i); nn=w>>1; pl=and32(w,1)
          STORE_PACKED_2POW(OUT_NID,24,sl,4,4,0xFFFF,nn); STORE_PACKED_2POW(OUT_POL,24,sl,4,4,0xFFFF,pl)
          STORE_PACKED_2POW(OUT_SLOT,2816,nn,4,4,0xFFFF,sl); STORE_PACKED_2POW(BORN_OUT,24,sl,4,4,0xFFFF,sub32(nn,375))
          rc=LOAD_PACKED_2POW(REF,2816,nn,4,4,0xFFFF); STORE_PACKED_2POW(REF,2816,nn,4,4,0xFFFF,add32(rc,1)); i=add32(i,1)
    11  Zero-dead-node check (idx=0..n_ops-1): IF br(eq32(LOAD_PACKED_2POW(REF,2816,add32(375,idx),4,4,0xFFFF),0)): HALT

B.2.3 PASS 2 — COMPLETE ZERO-MOVE BEST-FIT REGISTER ALLOCATOR & PASS 3 FLIP EMISSION (<= 480,016,384 primitives; FLM_SET(r) := IF br(ult32(r,256)): free_lo_mask=or256(free_lo_mask,vsl256(1,r)) ELSE: free_lo_mask2=or256(free_lo_mask2,vsl256(1,sub32(r,256))) [<= 6 ops]; FLM_CLR(r) := the same with and256(.., not256(vsl256(1,..))) [<= 7 ops]; FLM_TEST(r) := ne256(and256(sel256(ult32(r,256),free_lo_mask,free_lo_mask2), vsl256(1,and32(r,255))), 0) [6 ops]):
  01  free_lo_mask=0; free_lo_mask2=0 (two 256-bit regs: slots 0..255 and slots 256..374 as bits 0..118); fhi_len=0; next_reg=375; j=0
  02  WHILE br(ult32(j, 375)): STORE_PACKED_2POW(REG_OF,2816,j,4,4,0xFFFF, j); j=add32(j, 1) ; 375*22+3 = 8,253 <= 8,448 ops
  03  idx=0; WHILE br(ult32(idx, n_ops)):                                 ; <= 44,800 iters, <= 10,700 ops/iter
        nid=add32(375, idx); dw=LOAD_PACKED_2POW(DAG,11200,idx,2,6,0xFFFFFFFFF)
        op=wrap32(dw>>32); in1=and32(wrap32(dw>>16),0xFFFF); in2=and32(wrap32(dw),0xFFFF)
        r1=LOAD_PACKED_2POW(REG_OF,2816,in1,4,4,0xFFFF); r2=LOAD_PACKED_2POW(REG_OF,2816,in2,4,4,0xFFFF)
        c1=sub32(LOAD_PACKED_2POW(REF,2816,in1,4,4,0xFFFF),1); STORE_PACKED_2POW(REF,2816,in1,4,4,0xFFFF, c1)
        IF br(eq32(c1,0)): IF br(ult32(r1,375)): FLM_SET(r1)
                           ELSE: STORE_PACKED_2POW(FREE_HI,64,fhi_len,4,4,0xFFFF,r1); fhi_len=add32(fhi_len,1)
        c2=sub32(LOAD_PACKED_2POW(REF,2816,in2,4,4,0xFFFF),1); STORE_PACKED_2POW(REF,2816,in2,4,4,0xFFFF, c2)
        IF br(eq32(c2,0)): IF br(ult32(r2,375)): FLM_SET(r2)
                           ELSE: STORE_PACKED_2POW(FREE_HI,64,fhi_len,4,4,0xFFFF,r2); fhi_len=add32(fhi_len,1)
        os=LOAD_PACKED_2POW(OUT_SLOT,2816,nid,4,4,0xFFFF)
        IF br(ne32(os, 0xFFFF)): dst=os; FLM_CLR(os)
        ELSE: lu=LOAD_PACKED_2POW(LUSE,2816,nid,4,4,0xFFFF); best_r=0xFFFF; best_bo=0xFFFF; r=0
          WHILE br(ult32(r, 375)):                                        ; 375 iters * 27 ops = 10,125 <= 10,200 ops
            IF br(FLM_TEST(r)):
              bo=LOAD_PACKED_2POW(BORN_OUT,24,r,4,4,0xFFFF); ok=and32(ult32(lu,bo), ult32(bo,best_bo))
              best_r=sel32(ok,r,best_r); best_bo=sel32(ok,bo,best_bo)
            r=add32(r, 1)
          IF br(ne32(best_r,0xFFFF)): dst=best_r; FLM_CLR(best_r)
          ELSE: IF br(ult32(0,fhi_len)): fhi_len=sub32(fhi_len,1); dst=LOAD_PACKED_2POW(FREE_HI,64,fhi_len,4,4,0xFFFF)
                ELSE: dst=next_reg; next_reg=add32(next_reg,1)
        STORE_PACKED_2POW(REG_OF,2816,nid,4,4,0xFFFF, dst)
        instr=or32(or32(op<<30, and32(dst,1023)<<20), or32(and32(r1,1023)<<10, and32(r2,1023))); STORE_PACKED_2POW(OUT_CODE,5295,idx,3,5,0xFFFFFFFF, instr)
        STORE_PACKED_2POW(EXT_D,166,idx,8,0,1, dst>>10); STORE_PACKED_2POW(EXT_1,166,idx,8,0,1, r1>>10); STORE_PACKED_2POW(EXT_2,166,idx,8,0,1, r2>>10); idx=add32(idx, 1)
  04  PASS 3 (EMIT_FLIPS, 375 iters * 36 ops = 13,500 <= 16,384 ops):
        nf=0; j=0; WHILE br(ult32(j, 375)):
          IF br(eq32(LOAD_PACKED_2POW(OUT_POL,24,j,4,4,0xFFFF), 1)): STORE_PACKED_2POW(FLIP_CODE,32,nf,3,5,0xFFFFFFFF,j); nf=add32(nf,1)
          j=add32(j, 1)
  05  EMIT static straight-line native program WALK_STEP_256 (42,358 4-opcode + 188 NOT R[j]; in place, no data movement: the resident image is words 0..5792, OUT_CODE then EXT_D, EXT_1, EXT_2; sha256=fa68fbf3... of those 5,793 words in this order)

B.2.4 EXACT WORST-CASE PRIMITIVE BOUND DERIVATION (preproc_compile_K = 2^29 = 536,870,912):
  Pass 0 (INIT_O2_RAM + plan argmins):        <=      114,688 <=     131,072
  Pass 1 (EMIT_WALK_B_40R, n_ops <= 44,800):  <=   12,558,080 <=  16,777,216
    [init+S0/S1/s0(W8)+r8..11: <= 327,680; BUILD_W(8..37, including the 6 DPV emissions): <= 3,670,016; 23x ROUND_INTERLEAVED+copies: <= 6,553,600;
     r35..39 (including the 2 DPV emissions of the exported Delta planes): <= 1,179,648; 375 output regs + retained-slot additions (k=25 fill, round-33 capture, a32 relabeling, 119 extra registrations): <= 65,536; zero-dead-node check 44,800*17: <= 761,600]
  Pass 2 (ALLOC_PASS2: 8,448 + 44,800*10,700): <=  479,368,448 <= 480,000,000
  Pass 3 (EMIT_FLIPS: 375*36 + 3):            <=       13,503 <=      16,384
  GRAND TOTAL WORST-CASE COVERED PRIMITIVES:  <=  496,924,672 <= 536,870,912 = 2^29  (max op cap = 6,137 <= 6,375 = K)
```

### B.3 Phase W: Online 256-Lane Walk-B Search & Aligned 5-Slot Table (`1,048,404` B RAM)

Online search first executes `INIT_ONLINE_RAM` (explicitly zero-filling all `25,192` words of `TABLE`, zero-filling `AGE_128[0..127]`, initializing `LANE_TID[0..31]`, and seeding `R[0..374]` (256 walk-state planes and 119 retained planes) from `seed8 ~ RAND()`, with zero initial RAM-state assumptions), then executes the fixed static straight-line native program `WALK_STEP_256` directly on fixed 256-bit word addresses `R[0..1274]` (`0`-gate `one-word-load256`/`one-word-store256`, zero interpreter loop), followed by Stage-1 (`s1=12`), Tier-2 (`s2=18`), Stage-2 (80-bit OR), Stage-3 (`ctz256`, `shl256`, `_get_bits_256`, `_set_lane_256`, `_trail_seed_y8`), and the exhibited aligned 5-slot-per-word table scan/insert below (emulated under `Mach(check=True)` in `experiments/r40_walkb.py`):
```text
INIT_ONLINE_RAM()  [explicit zero-fill of TABLE[0..25191], AGE_128[0..127], LANE_TID[0..31], and 256-lane seeding]:
  01  wi = 0; WHILE br(ult32(wi, 25192)):                                 ; 25193 ult32, 25193 br (add32+sel32)
  02    ea = add32(TBL_BASE, wi); ok = ult32(wi, 25192); IF NOT br(ok): HALT ; 25192*(2 add32, 1 ult32, 1 sel32)
  03    one-word-store256(ea, 0); wi = add32(wi, 1)                         ; 25192 table_st256 (0), 25192 add32
  04  wi = 0; WHILE br(ult32(wi, 128)):                                     ; charged in table_meta_* (+160 words)
  05    ea = add32(AGE_BASE, wi); ok = ult32(wi, 128); IF NOT br(ok): HALT
  06    one-word-store256(ea, 0); wi = add32(wi, 1)
  07  UNROLL w in 0..31: one-word-store256(LANE_TID_BASE + w, CONST_TID[w]) ; 32 stores charged in table_meta_*
  08  seed8 = RAND(); UNROLL lane in 0..255: _set_lane_256(R, 1<<lane, _trail_seed_y8(seed8, lane)) [sets 375 planes: Y planes from the RecProg output, R[256..284] from its Sigma0(a32) by-product (bit (5i+13) mod 32), R[285..316] from its e37 by-product, R[317..374] from the two words Y[1]^(Y[1]>>1) and Y[4]^(Y[4]>>1) (bit i+2 of the first word for R[317+i], of the second for R[346+i])] ; compile-time lane and 1<<lane, zero loop control; in rec_calls_total & stage3_*

TABLE_SCAN(tag, tid)  [TABLE[0..25191] aligned 256-bit words, 5 x 48-bit slots at fixed shifts 0,48,96,144,192]:
  01  wi = 0; WHILE br(ult32(wi, 25192)):
  02    ea = add32(TBL_BASE, wi); ok = ult32(wi, 25192); IF NOT br(ok): HALT
  03    w = one-word-load256(ea); hit = 0; h_sl = 0                        ; 0-gate aligned word load
  04    UNROLL sl in (0, 1, 2, 3, 4):                                      ; compile-time fixed shifts 0,48,96,144,192 = 0 gates
          s  = and64(wrap64(w >> (48*sl)), 0xFFFFFFFFFFFF)                 ; 5 and64
          eq = equal64(s, tag); hit = or64(hit, eq); h_sl = sel32(eq, sl, h_sl) ; 5 eq64, 5 or64, 5 sel32
  05    IF br(hit): RETURN COLL_CAND(add32(add32(wi << 2, wi), h_sl), tid) ; 1 br (+ 2 add32 once on hit)
  06    wi = add32(wi, 1)                                                  ; 1 add32 + loop ult32/br

TABLE_INSERT(tid, tag, lane, next_tid):
  01  twi = udiv32(tid, 5); tsl = urem32(tid, 5)                           ; 1 udiv32 (12063), 1 urem32 (12063)
  02  ea = add32(TBL_BASE, twi); ok = ult32(twi, 25192); IF NOT br(ok): HALT
  03  w0 = one-word-load256(ea); wn = w0                                   ; 0-gate aligned word load
  04  UNROLL sl in (0, 1, 2, 3, 4):                                        ; compile-time fixed shifts 0,48,96,144,192 = 0 gates
        cand = or256(and256(w0, ~(0xFFFFFFFFFFFF << (48*sl))), tag << (48*sl)) ; 5 and256, 5 or256
        wn   = sel256(eq32(tsl, sl), cand, wn)                                 ; 5 eq32, 5 sel256
  05  ea2 = add32(TBL_BASE, twi); ok2 = ult32(twi, 25192); IF NOT br(ok2): HALT
  06  one-word-store256(ea2, wn)                                           ; 0-gate aligned word store
  07  STORE_PACKED_2POW(LANE_TID, lane, next_tid); STORE_PACKED_2POW(AGE_128, lane, 0) ; App. B.0 (charged in table_meta_*)
```

### B.4 Phase R: Complete Lowered Two-Pass Checkpoint Recovery `RECOVER_2PASS` (`1,048,404` B RAM, `rec_ctrl_K`)

Reuses `TABLE[0..25191]` directly as `CHK_A = TBL_BASE` (`12596` aligned 256-bit words) and `CHK_B = TBL_BASE + 12596` (`12596` aligned 256-bit words; `25192 == 25192` exact). Every single subroutine below is lowered operation-by-operation into covered old-word-RAM primitives (max single-op cap `add64/sub64 = 314 << 6,375 = K`; zero `udiv`/`urem`/`mul`/`vsh`). Static `RecProg` calls (`<= 2*cr + 15*(D_chk-1) + 2*(D_chk+2) < 2*cr + 17*D_chk = rec_calls`) are charged in `rec_xor32..rec_sub32`; checkpoint 256-bit word loads/stores/packs (`<= 25194` `ST_CHK`, `<= 31 <= 64` `LD_CHK`) in `rec_chk_*`; `2` seed `xor32`s in `stage3_xor32`; `6` final `COMPRESS40` calls in `target_compressions`; and EVERY remaining control, arithmetic, DP-check, division, search, lockstep, address, and formatting primitive in `rec_ctrl_K`:
```text
B.4.0 LOWERED ARITHMETIC, PREDICATE, AND CHECKPOINT HELPERS (exact primitive counts):
  ADD128(alo,ahi,blo,bhi)    := rlo=add64(alo,blo); c=ult64(rlo,alo); rhi=add64(add64(ahi,bhi),c)  ; 4 ops
  ADD128_1(lo,hi)            := rlo=add64(lo,1); rhi=add64(hi, eq64(rlo,0))                        ; 3 ops
  SUB128_1(lo,hi)            := b=eq64(lo,0); rlo=sub64(lo,1); rhi=sub64(hi,b)                     ; 3 ops
  SUB128(alo,ahi,blo,bhi)    := bw=ult64(alo,blo); rlo=sub64(alo,blo); rhi=sub64(sub64(ahi,bhi),bw); 4 ops
  ULT128(alo,ahi,blo,bhi)    := sel64(eq64(ahi,bhi), ult64(alo,blo), ult64(ahi,bhi))               ; 4 ops
  EQ8(x[0..7], y[0..7])      := e=eq32(x[0],y[0]); UNROLL j=1..7: e=and32(e, eq32(x[j],y[j]))      ; 15 ops (8 eq32, 7 and32)
  IS_DP_122(x[0..7])         := z=or32(or32(xor32(x[0],0x3FFFFFFF),x[1]), or32(x[2],and32(x[3],0x03FFF000)))
                                RETURN and32(eq32(z,0), ult32(and32(x[3],0xFFF), Tp))              ; 9 ops (exact bit-for-bit match to Walk-B)
  ST_CHK(base, idx, y[0..7]) := st256=or256(...) [7 or256 in rec_chk_or256]; ea=add32(base,idx);
                                IF NOT br(ult32(idx,12596)): HALT; one-word-store256(ea,st256)  ; 4 ctrl ops (+ rec_chk_st256)
  LD_CHK(base, idx) -> y     := ea=add32(base,idx); IF NOT br(ult32(idx,12596)): HALT; st256=one-word-load256(ea);
                                UNROLL j=0..7: y[j]=and32(wrap32(st256>>(32*j)),0xFFFFFFFF)        ; 4 ctrl ops (+ rec_chk_ld256/and32)

B.4.1 LOWERED 128-BIT RESTORING SHIFT-SUBTRACT DIVISION (DIVMOD128, 2 calls total, 3,332 ops/call):
  DIVMOD128(nlo, nhi, dlo, dhi) -> (qlo, qhi, rlo, rhi):
    01  rlo=0; rhi=0; qlo=0; qhi=0; i=0
    02  WHILE br(ult32(i, 128)):                                          ; 128 fixed iters, ZERO variable shifts
          rhi=or64(rhi<<1, rlo>>63); rlo=or64(rlo<<1, nhi>>63)            ; 2 or64 + 4 fixed shifts
          nhi=or64(nhi<<1, nlo>>63); nlo=nlo<<1                           ; 1 or64 + 3 fixed shifts
          lt=ULT128(rlo,rhi,dlo,dhi); (tlo,thi)=SUB128(rlo,rhi,dlo,dhi)   ; 8 ops
          rlo=sel64(lt,rlo,tlo); rhi=sel64(lt,rhi,thi)                    ; 2 sel64
          qhi=or64(qhi<<1, qlo>>63); qlo=or64(qlo<<1, sel64(lt,0,1))      ; 2 or64 + 1 sel64 + 3 fixed shifts
          i=add32(i, 1)                                                   ; 1 add32 (+ 3 loop ult32/br) -> <= 26 ops/iter

B.4.2 LOWERED NESTED 3-LEVEL PASS-1 WALK (WALK_P1, 2 calls, exact <= cr steps/call, 15 <= 16 ctrl ops/step):
  ; Compile-time ROM constants: kchk=12595, (D_hi,D_lo)=(171930240193,3269748344361799383), rem_last=cr-(kchk-1)*D_chk -> (L_hi,L_lo)=(171930240193,3269748344361788540)
  WALK_P1(seed[0..7], base_chk) -> (found, len_lo, len_hi, dp[0..7]):
    01  x[0..7]=seed[0..7]; base_lo=0; base_hi=0; found=0; ci=0
    02  WHILE br(ult32(ci, 12595)):                                      ; <= kchk iters -> <= kchk ST_CHK calls
    03    ST_CHK(base_chk, ci, x[0..7])                                   ; 4 ctrl ops
    04    is_last=eq32(ci, 12594); chunk_hi=sel64(is_last,L_hi,D_hi); chunk_lo=sel64(is_last,L_lo,D_lo)
    05    gh=0; WHILE br(ult64(gh, add64(chunk_hi, 1))):                  ; <= D_hi+1 iters/chunk, 19 <= 32 ctrl ops/iter
    06      is_tail=eq64(gh, chunk_hi); IF br(and64(is_tail, eq64(chunk_lo, 0))): BREAK
    07      end_lo=sel64(is_tail, chunk_lo, 0); j_lo=0
    08      DO:                                                           ; exact 15 <= 16 ctrl ops/step (<= cr steps/call)
              x[0..7] = RecProg(x[0..7])                                  ; static 32-bit (charged in rec_xor32..rec_sub32)
              j_lo = add64(j_lo, 1)                                       ; 1 add64
              dp   = IS_DP_122(x[0..7])                                   ; 9 ops (1 xor32, 3 or32, 2 and32, 1 eq32, 1 ult32, 1 and32)
              IF br(dp): found=1; BREAK                                   ; 2 ops (1 add32, 1 sel32)
            WHILE br(ne64(j_lo, end_lo))                                  ; 3 ops (1 ne64, 1 add32, 1 sel32)
    09      IF br(found): (len_lo,len_hi)=ADD128(base_lo,base_hi, j_lo, eq64(j_lo,0)); RETURN (1, len_lo, len_hi, x[0..7])
    10      (base_lo,base_hi)=ADD128(base_lo,base_hi, sel64(is_tail,chunk_lo,0), sel64(is_tail,0,1)); gh=add64(gh, 1)
    11    ci=add32(ci, 1)
    12  RETURN (0, 0, 0, x[0..7])

B.4.3 LOWERED EVAL_AT_QR & COMPLETE RECOVER_2PASS (<= 15 EVAL_AT_QR calls, caching xa_lo):
  EVAL_AT_QR(base, q_idx, rlo, rhi) -> x[0..7]:                           ; <= D_chk-1 RecProg calls, 9*D_chk+4 <= 16*D_chk ctrl ops
    01  x[0..7]=LD_CHK(base, q_idx); tlo=0; thi=0
    02  WHILE br(ULT128(tlo,thi, rlo,rhi)): x[0..7]=RecProg(x[0..7]); (tlo,thi)=ADD128_1(tlo,thi)
    03  RETURN x[0..7]

  RECOVER_2PASS(seed8, tid_a, tid_b):
    01  seed_a=RecProg((xor32(seed8[0],tid_a), seed8[1..7])); seed_b=RecProg((xor32(seed8[0],tid_b), seed8[1..7])) ; in stage3_xor32 & rec_calls_total
    02  (fa,la_lo,la_hi,dp_a)=WALK_P1(seed_a, CHK_A); (fb,lb_lo,lb_hi,dp_b)=WALK_P1(seed_b, CHK_B)
    03  IF NOT br(and32(and32(fa,fb), EQ8(dp_a,dp_b))): HALT
    04  sw=ULT128(la_lo,la_hi,lb_lo,lb_hi); branchless sel64 swap of (la,lb) and sel32 swap of (base_a,base_b) (7 ops)
    05  (diff_lo,diff_hi)=SUB128(la_lo,la_hi,lb_lo,lb_hi); (q_diff_lo,_,r_diff_lo,r_diff_hi)=DIVMOD128(diff_lo,diff_hi,D_lo,D_hi); q_diff=wrap32(q_diff_lo)
    06  (lbm1_lo,lbm1_hi)=SUB128_1(lb_lo,lb_hi); (qb_lo,_,_,_)=DIVMOD128(lbm1_lo,lbm1_hi,D_lo,D_hi); hi=wrap32(qb_lo); lo=0
    07  xa_lo[0..7]=EVAL_AT_QR(base_a, q_diff, r_diff_lo, r_diff_hi); xb0[0..7]=LD_CHK(base_b, 0); IF br(EQ8(xa_lo,xb0)): HALT
    08  bs_i=0; WHILE br(and32(ult32(lo,hi), ult32(bs_i, 14))):           ; <= 14 iters (since hi <= kchk-1 < 2^14)
          mid=add32(add32(lo,hi),1)>>1; xa[0..7]=EVAL_AT_QR(base_a, add32(q_diff,mid), r_diff_lo, r_diff_hi); xb[0..7]=LD_CHK(base_b, mid)
          eq=EQ8(xa,xb); hi=sel32(eq,sub32(mid,1),hi); lo=sel32(eq,lo,mid); UNROLL j=0..7: xa_lo[j]=sel32(eq,xa_lo[j],xa[j]); bs_i=add32(bs_i,1)
    09  xa[0..7]=xa_lo[0..7]; xb[0..7]=LD_CHK(base_b, lo); ls_lo=0; ls_hi=0; found_c=0
    10  WHILE br(ULT128(ls_lo,ls_hi, Dp2_lo,Dp2_hi)):                     ; <= D_chk+2 pairs (26 <= 32 ctrl ops/pair)
          na[0..7]=RecProg(xa[0..7]); nb[0..7]=RecProg(xb[0..7])          ; <= 2*(D_chk+2) in rec_xor32..rec_sub32
          IF br(EQ8(na,nb)): IF br(EQ8(xa,xb)): HALT; pa=xa; pb=xb; found_c=1; BREAK
          xa=na; xb=nb; (ls_lo,ls_hi)=ADD128_1(ls_lo,ls_hi)
    11  IF NOT br(found_c): HALT
    12  UNROLL j=0..7: Ma_w[j]=W_PRE[j]; Mb_w[j]=W_PRE[j]; Ma_w[8+j]=sub32(pa[j],OFF_SHIFT[8+j]); Mb_w[8+j]=sub32(pb[j],OFF_SHIFT[8+j])
    13  Ha=COMPRESS40(COMPRESS40(COMPRESS40(IV,B0_W),Ma_w),PAD_128); Hb=COMPRESS40(COMPRESS40(COMPRESS40(IV,B0_W),Mb_w),PAD_128) ; 6 in target_compressions
    14  IF NOT br(EQ8(Ha,Hb)): HALT; OUTPUT (B0_W || Ma_w, B0_W || Mb_w)

B.4.4 EXACT WORST-CASE PRIMITIVE BOUND DERIVATION (rec_ctrl_K = 1279125439747590743685134378636090736):
  Stage R1 inner (2x WALK_P1, <= N_P1 = 2*cr = 79891423580855047283337626420994804):        15*N_P1 <= 16*N_P1
  Stage R1 gh-slices (<= N_GH = 2*kchk*(D_hi+1) = 4330922750486860):     19*N_GH <= 32*N_GH
  Stage R3 EVAL_AT_QR (<= 15 calls, N_BS = 15*D_chk = 47573297090624283813023596519065):  9*N_BS <= 16*N_BS
  Stage R4 Lockstep (<= N_LS = D_chk+2 = 3171553139374952254201573101273):              26*N_LS <= 32*N_LS
  Tail (2*kchk ci-hdrs <= 403,040 + 2x DIVMOD128 <= 6,668 + R2/R3/R4/R5 <= 1,400): <= 411,108 <= 1,048,576
  RecProg check: 2*cr + 15*(D_chk-1) + 2*(D_chk+2) = 2*cr + 17*D_chk - 11 < rec_calls = 79945339984224421471659053163716411
  LD_CHK/ST_CHK check: ST_CHK <= 2*kchk <= 25194; LD_CHK <= 1+15+14+1 = 31 <= 64
```

```text
B.4.5 LOWERED FINAL MESSAGE MATERIALIZATION AND SUPPLIED-ADDRESS OUTPUT (rec_out_*):
  The Ma_w/Mb_w arrays of B.4.3 line 12 are 32 fixed 32-bit registers, not RAM arrays: Ma_w[0..7] = Mb_w[0..7] = W_PRE[0..7] are compile-time constants (16 load_immediate[32], cap 0, charged in rec_out_imm32); for j=0..7, dA[j] = Ma_w[8+j] = sub32(pa[j],OFF_SHIFT[8+j]) and dB[j] = Mb_w[8+j] = sub32(pb[j],OFF_SHIFT[8+j]) (16 subtract[32], cap 154, charged in rec_out_sub32). No heap, list, byte serialization, runtime allocation, or RAM materialization exists.
  OUTPUT of B.4.3 line 14 is the following straight-line supplied-address circuit, executed only after the 6 charged COMPRESS40 calls and EQ8(Ha,Hb) succeed. The caller supplies 8 fixed aligned output word addresses OUT_A[0..3], OUT_B[0..3] through the supplied-address interface, aliasing the already-charged TABLE words TBL_BASE+0..7 after their last checkpoint use (zero additional peak RAM). All addresses are compile-time constants: zero address arithmetic, zero bounds branches, zero library/system I/O. The output contract is word-addressed: for X in {A,B}, the word stored at OUT_X[k] holds message words X[8k..8k+7] in lanes j=0..7 (lane j = bits 32j..32j+31), exactly the PACK8 order below:
    OA0 = CONST256(0[0..7]);   OA1 = SHL256(ZEXT256(B0_W[15]),224);   OA2 = CONST256(W_PRE[0..7]);   OA3 = PACK8(dA[0..7])
    OB0 = CONST256(0[0..7]);   OB1 = SHL256(ZEXT256(B0_W[15]),224);   OB2 = CONST256(W_PRE[0..7]);   OB3 = PACK8(dB[0..7])
    PACK8(y[0..7]) := or256(or256(or256(or256(or256(or256(or256(y[0], y[1]<<32), y[2]<<64), y[3]<<96), y[4]<<128), y[5]<<160), y[6]<<192), y[7]<<224)  ; 7 or256, fixed shifts 0
    UNROLL k=0..3: one-word-store256(OUT_A[k], OA_k); one-word-store256(OUT_B[k], OB_k)  ; 8 stores, cap 0 (rec_out_st256)
  Each 32-bit result is zero-extended by the width-typed 32-bit operation and placed at its fixed lane by a compile-time fixed shift (0 gates), exactly the ST_CHK packing idiom of B.4.0: ZEXT256 is that zero extension and SHL256 is one fixed-shift256 (both 0 gates), so the 14 or256 are charged in rec_out_or256 (cap 256). B0_W[0..14] are compile-time zero constants; B0_W[15] is the runtime 32-bit word already materialized by B.1 line 258 (no new operation), and SHL256(ZEXT256(B0_W[15]),224) has only lane 7 nonzero. CONST256 words are compile-time constants (0 gates). The common third block PAD_128 is fixed public input and is not message-specific output.
  Exact output data-path count: 16 subtract[32] (rec_out_sub32), 16 load_immediate[32] (rec_out_imm32), 14 or[256] (rec_out_or256), 8 one-word-store256 (rec_out_st256). The B.4.4 tail allowance R5 <= 1,400 remains conservative control slack and is not reduced; these separately charged data-path ops are additional, never substituted for missing control.
  Output correctness: OA0||OA1||OA2||OA3 = B0_W || W_PRE || (pa-OFF_SHIFT) = B0_W || Ma_w and OB0||OB1||OB2||OB3 = B0_W || Mb_w, exactly the pair verified by line 13, so the emitted 128-byte messages are precisely those whose common-PAD_128 third-block compressions are equal.
```
