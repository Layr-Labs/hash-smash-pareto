# Ordinary Collision Attack on 40-Round SHA-256 (`sha256-r40-prefix-v1`) via Two-Block Prefix Folding, 105-Gate Joint $\sigma_0+\sigma_1$ Sharing, Saturated Shared-Pivot Round and Schedule Adders, Free Cross-Step Pivot Exports, Stage-1 Carry Taps, 5-Bit Counters, Static Straight-Line 4-Opcode Bit-Slicing, Optimized 32-Bit Recovery, and an End-of-Run Finishing Pool

## 1. Target Specification and Summary of Bound

We construct an ordinary two-block collision attack on complete FIPS 180-4 SHA-256 reduced to its first 40 compression steps (`r = 0..39`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding, full 256-bit digest, target profile `sha256-r40-prefix-v1`). Every candidate message has fixed length `128` bytes (`B_0 || B_1(Y)`), padded by FIPS 180-4 with the fixed third block `PAD_128 = 0x80 || 0x00^55 || 0x0000000000000400`. Two distinct `128`-byte messages `B_0 || B_1(Y_a)` and `B_0 || B_1(Y_b)` (`Y_a != Y_b`) collide in complete `sha256-r40` whenever their Walk-B intermediate 8-word states collide, because `Y -> B_0 || B_1(Y)` is injective, `walk_out -> CV_2` (`enc_invert_digest` in `experiments/r40_walkb.py`) is an exact bijection on `{0,1}^256` (proved in Section 3.3), and `PAD_128` is identical for both messages.

Under scoring policy `hashsmash-gate-tm-v2` and reorg policy `hashsmash-gate-ledger-v1-retained-v1` (ledger schema `hashsmash-gate-ledger-v2`, cost model `collision-gates-v2`, canonical 32-byte complete-hash denominator `D = 60,998` gates, literal 40-step compression numerator `N = 69,058` gates, memory floor `2^20 = 1,048,576` bytes), our exhibited program `experiments/r40_walkb.py` achieves:

- **Static straight-line 256-lane Walk-B kernel (`WALK_STEP_256`, `PH = 41,991`)**: `41,991` fixed static straight-line four-opcode `{XOR, AND, OR, ANDN}` gate-RAM instructions per 256-lane batch (`32,663` `xor256`, `2,624` `and256`, `2,144` `or256`, `4,560` `andn256` = `7,184` total `and256` + `4,767` explicit `0`-gate `not256` including `207` output-polarity flips), **`0` register moves**, directly addressing `1,384` compile-time fixed 256-bit words `R[0..1383]`, of which `R[0..410]` are the `411` fixed in/out slots (`256` walk-state planes `R[0..255]`, `154` retained planes `R[256..409]`, Section 3.2 items 3 to 6, and the stage-1 tap plane `R[410]`, Section 3.2 item 7) (`one-word-load256 = 0`, `one-word-store256 = 0`; zero runtime bytecode interpreter, zero dynamic register indexing; static program code footprint `35` bits/instruction (a `32`-bit instruction word plus three `1`-bit register-extension planes, `4.375` B/instruction) = `183,808` B counted in the `<= 2^20` B code+data memory budget, SHA-256 `985ac1b9e5ff39aebfca668cf2e6fc36ba8ab2e5f3a11acf4b47c4835a5b67b1` of the image: the instruction words padded to a 256-bit boundary, then the three planes).
- **Static 32-bit two-pass checkpoint recovery (`CK = 1`)**: `rec_eval_1lane` executes exactly `639` static 32-bit primitives (`298` `xor32`, `71` `and32`, `7` `or32`, `1` `not32`, `262` `add32`, `0` `subtract32`, `0` dynamic RAM addresses, `0` branches — itemized component-by-component in Section 5.5) totaling exactly `52,380` Boolean gates per 1-lane step (`0.028%` of total attack gates): the fixed `VAR384 = 102` flags fold Rounds 8–11 directly, Rounds 12–33 reuse cached `p_cur = a ^ b` for `Maj`, the three stage-1 tap bits are read directly from `t1_pre` with `0` `subtract32`, `V9` is computed before adding `Sigma1(e36)` to obtain `e37` with `0` `subtract32`, and the output bit relabeling `a32p_i = a32_{5i mod 32}` groups bits by `(5i - i) mod 32 = 4(i mod 8)` into `8` `and32` + `7` `or32` (`480` gates vs `2,016` gates).
- **End-of-run finishing pool (`FIN_POOL`, Section 5.4a)**: if the `B` batches end without a tag match, the `256` trails that are still running are finished by at most `G = Gb * 2^32 = 671066560978792479524252109020069888` scalar `RecProg` steps (`Gb = 156244859327281005569792378`, `G = 260.000000000000 * L`, `L = 2^122 / Tp`; `53,323` Boolean gates per step including the `IS_DP_EDGE` test and the program-enforced step counter, i.e. `1.270` kernel lane-steps), the lanes in a uniformly random cyclic order, every finishing trail going through the same table scan and insert as in the kernel phase; a tag hit goes to `RECOVER_2PASS`. The pool is charged at its cap and returns most of the success probability that abandoning the running trails costs: of the end-of-run delay loss `0.001201340342281` (Section 6 item 1) a lane at a uniformly random position of the cyclic order stays unfinished with probability `ubar = 0.018014079363224`, and collisions among the finishing steps themselves are credited as well (Section 6 item 11), which lets `B` shrink cleanly (`0.2515%` of the total attack gates are spent in the pool).
- **Peak memory across all 4 phases (`O1, O2, W, R`)**: `max(16,384, 935,360, 1,048,452, 1,048,452) = 1,048,452` bytes as an itemized payload sum (the word-aligned Phase W map of Section 4 occupies `1,048,480` bytes) (`<= 1,048,576 = 2^20` bytes, `memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`), using `NW = 25,026` 256-bit aligned DP table words (`8,342` aligned groups of `3` words, each group packing `16` aligned 48-bit slots at fixed bit offsets `48 * sl`, `133,472` slots, `tmax = 133,209` stored trails; the slots `5` and `10` of a group are assembled from fixed shifts of two aligned words, `0` gates) reused in place as `12,513` 256-bit word-aligned checkpoint pairs (`1` aligned 256-bit word per checkpoint, `25,026 == 25,026` words, `kchk = 12,512`).
- **Certified success probability (with full 0.002% hazard-deficit margin)**: In the idealized random-mapping reference space `(F, seed8)`, Lemma 2A (with the finishing pool, item 11) proves unconditionally `P_ideal >= 0.390006032474 > 0.390006` and `P_ideal(eps = 0.00002) >= 0.390000001000 >= 0.39` (so by Fubini's theorem `E_F[P_alg(F)] >= 0.390006032474`). Under the single declared exploratory transfer heuristic `H1-random-walk-tail` (Section 6), the fixed-target algorithmic success probability over fresh coins `(seed8, off)` satisfies `P_alg(WalkB) >= P_ideal(eps = 0.00002) >= 0.39` (verified to 60 decimal digits).

## 2. Cryptanalytic Obstruction Check for 40 Rounds

Before optimizing the generic 256-lane bit-sliced collision walk, we verified that the 39-step differential collision characteristic (Li et al., ePrint 2026/1120 Table 23; active words `{8, 9, 10, 11, 12, 16, 17, 24, 26}`, zero state difference across steps `r = 27..38`) cannot extend directly to `r = 39`: at step `39`, `W[39] = s1(W[37]) + W[32] + s0(W[24]) + W[23]` has `dW[37] = dW[32] = dW[23] = 0` while `dW[24] = 0x03010000 != 0` is forced by canceling `dE[21]`. Because `s0` is a full-rank `GF(2)` bijection on `{0,1}^32`, `dW[39] = s0(W'[24]) - s0(W[24]) != 0 (mod 2^32)` with probability `1`. Shifting the local collision forward by `+1` step moves the unconstrained word `W[15]` into the message schedule `W[16]`, forcing nonzero differences into `W[0], W[1],` or `W[14]` and breaking the fixed-IV prefix. Accordingly, Round 40 remains in the generic van Oorschot-Wiener (VW) regime, where every gate saved per 256-lane step directly lowers `time_log2`.

## 3. Algebraic Two-Block Prefix, Linear-Layer Sharing, and Arithmetic Templates

### 3.1 Two-Block Prefix `B_0` and 384 Zero-Gate Algebraic Variants

The deterministic uniform offline preprocessing routine `OFFLINE_MINE_B0` (Appendix B.1; `2^32` compressions charged in `target_compressions` and `preproc_b0_*`, `< 16 KiB` RAM) discovers `(B0_IDX, VAR384) = (3817273230, 102)`, defining the fixed 64-byte first block `B_0` (`W_0[0..13] = 0`, `W_0[14] = 0x0`, `W_0[15] = 0xe386f78e`) and intermediate chaining value `CV_1 = compress40(IV, B_0) = (0x28e7d6ea, 0x197c5903, 0xcc9f20f3, 0x6010a8ac, 0x868a18db, 0xebd15c14, 0x4f0bab2c, 0xb6b357ad)`. On the second block `B_1(Y) = W_PRE[0..7] || Y[0..7]` (`Y` is the 256-bit walk state), the first 8 words `W_PRE[0..7] = (0xa246fe47, 0x444a9eb4, 0xdd1e8ca5, 0x969159e2, 0x7366aeb1, 0x785e34d5, 0x16bdaecc, 0x84e47452)` are solved deterministically from `CV_1` and the algebraic target state `a_tgt[0..7]` indexed by `VAR384 = 102` (`mode=0, rc=1, fC=1, r9=0, fr9=0, fe5=1, fa5=1, fa6=0, C=0x5bce7a43`):

1. Setting `a_tgt[6] = a_tgt[7] = 0` and `a_tgt[4] = fa5 << 31`, `a_tgt[5] = fa6 << 31`, and solving `a_tgt[0..3]` so `e_7 = e_8 = C` collapses Round 8 to `a_8 = W[8] ^ (fe5 << 31)` and `e_8 = W[8] ^ ((fe5 ^ fa5) << 31)` at zero gates, Round 9 `Ch(W[8], C, C) = C` at zero gates, and Round 10 `Ch(e_9, W[8], C)` to 32 single-gate `AND`/`OR` ops (`~e_9 | W[8]` when `C_i = 1`, `e_9 & W[8]` when `C_i = 0`, since `not256 = 0`).
2. Setting `C = (-K40[10] + rc) ^ (fC << 31)` (for `mode = 0`, or `-K40[11] + rc` for `mode = 1`) completely eliminates the 32-bit constant adder in Round 10 (or Round 11), saving ~57 gates immediately.
3. Varying `B_0` varies `CV_1`, hence `W_PRE[0..7]`, hence the 8 constant message-schedule injections `CW_MSG[16..23]` (`s0(W_PRE[t-15]) + W_PRE[t-16]` for `t=16..22`, `W_PRE[7]` for `t=23`). Across `2^32` blocks × `384` variants, `(3817273230, 102)` achieves `OFF_SHIFT = {}` (`W[8..15] = Y[0..7]` directly), reducing coupled constant-adder cost across Rounds `10..23` and `W[16..23]` from `1,214` (standard IV) to `1,023` gates (`-191` gates; verified by `mine_b0_prefix(3817273230, 1)` in `run_selftest`).


### 3.2 Fixed Compile-Time Linear-Layer Sharing Templates, Cross-Step Reuse, Saturated Shared-Pivot Round/Schedule/Tail Adders, Cached Pair, and Stage-1 Taps (`PH = 41,991`, `-360` Gates Below `42,351`)

The two linear-layer identities of items 1 and 2 are fixed compile-time Boolean templates for SHA-256's public rotation constants embedded directly in program code (`mem_code_ctrl_rec`) and verified algebraically across all 32 basis vectors; item 3 reuses words across the walk-step boundary; item 4 applies exact shared-pivot carry encoding across all `21` schedule adders `W[16..22], W[24..37]`, `13` full compression rounds `R_PIV`, Round 34, `X38`, `z39`, and three zero-cost cross-step pivot exports (`D9`, `D12`, `D14`); item 5 caches the three two-tap `s0(W[10])` XOR pairs; and item 6 exports the stage-1 tap plane:
1. **Shared `S0(W[8]) + s0(W[8])` (`-32` XOR gates)**: Because `a_8 = W[8]` (up to a zero-gate bit-31 polarity flip), both `S0(a_8)` (rotations `2, 13, 22`) and `s0(W[8])` (rotations `7, 18` and shift `>>3`) share rotation difference `11`: `p11[j] = W[8][j] ^ W[8][(j+11) mod 32]`. Computing `p11` once (`32` XORs) evaluates `S0(a_8)` in `32` XORs and `s0(W[8])` in `29` XORs (`93` total vs `64 + 61 = 125`, saving `32` XORs).
2. **Joint 105-XOR `s0 + s1` template on `W[14..24]` (`-110` XOR gates, `cross = 21`)**: Each of the 11 words `W[14..24]` feeds both `s1(W[k])` (at `W[k+2]`) and `s0(W[k])` (at `W[k+15]`). Standard evaluation uses `54 + 61 = 115` XORs per word. The fixed 105-XOR straight-line template `S0S1_STEPS` (`210` B in `experiments/r40_walkb.py`, verified algebraically on all 32 unit vectors by `_verify_s0s1_plan()`) splits into Phase 1 (`s1` cone, `64` gates emitted at `W[k+2]`) and Phase 2 (remaining `s0` gates, `41` gates emitted at `W[k+15]`) with `21` cross-phase wires, saving `11 * 10 = 110` XOR gates against standard `115`-XOR evaluation.
3. **Cross-step reuse at the walk-step boundary (`-244` gates from `e37` and `Sigma0(a32)`, plus free `D9`, `D12`, `D14` pivot exports in item 4)**: the `8` walk-output words are the next step's `W[8..15]`, so a word that the kernel already holds can be handed to the next step through fixed in/out slots (`0` moves, `0` gates), and the output words may be any fixed bijective re-coordinatization of the final state (the decoder `enc_invert_digest` of Section 3.3 item 4 is an analysis map showing that equal output words give equal digests and is run by `run_selftest`; the charged attack does not execute it, its output path is Appendix B.4.5).
   (a) **The next step's `t1_9` is the already computed `e37` (`-186` gates)**: output word `e36` is placed in slot word `0` up to the fixed bit-31 polarity flip `F = (fe5 ^ fa5) << 31` (`0`-gate wire polarity), so in the next step `e8 = e36` exactly. Slot word `1` carries `V9 = e37 - Sigma1(e36) - r9 (mod 2^32)` instead of `e37`, so the next step's `W[9] = V9` gives `t1_9 = Sigma1(e36) + V9 + r9 = e37` identically; the `32` words `R[285..316] = e37` are therefore consumed directly as `t1_9` (eliminating `Sigma1(W[8])` and the `t1_9` adder, `-218` gates). In Round 37 (`r37 = 3`, `rem37 = K40[37] - 3`), `V9` is computed via `first3_w5(e33, u37, w37, 2)` + `add2_piv1(..., a33, D14, 1 - r9)` + `add2c(..., rem37)` and then `e37 = add2_piv1(Sigma1(e36), V9, D9, r9)` (`2 + (1 - r9) + r9 = 3 = r37`). Putting `w37` inside `first3_w5` and `a33` as the pivot of the `add2_piv1` (`30` `Delta_1..30` gates + `124` pivot-adder gates = `154` gates, identical to plain `add2`) costs `0` extra gates in Round 37 while exporting `D14 = Delta_1..30(a33)` for FREE!
   (b) **`s0(W[10])` from `Sigma0(a32)` (`-58` XOR gates)**: output word `a32` is placed in slot word `2` via the fixed bit permutation `W[10]_i = a32_{5i mod 32}` (`i = 0..31`, `0` gates, inverse `a32_b = W[10]_{13b mod 32}`). For `i = 0..28`, `s0(W[10])_i = Sigma0(a32)_{(5i+13) mod 32}`, so the `29` retained slots `R[256..284]` supply bits `0..28` of `s0(W[10])` directly into `W[25]` (`-58` XORs); bits `29..31` are supplied by the three cached pair slots `R[407..409]` of item 5 (`-3` XORs).
4. **Saturated shared-pivot carry encoding across rounds, schedule, tail, and three cross-step exports (`-360` net gates vs. `42,351`)**: For a ripple adder `s + x` with carries `c_i`, carrying `q_i = c_i ^ x_i` gives `sum_i = s_i ^ q_i` and `q_{i+1} = Delta_i ^ ((s_i ^ x_i) & q_i)` with `Delta_i = x_i ^ x_{i+1}` (`pcol`: `4` gates/column instead of `5`).
   - **Full-range `Delta_1..30` (`dpv1` + `add2_piv1`, `124` vs `154` gates, `-30` per consumer)**: When a pivot `x` is formed by `dpv1(x)` (`30` XORs, `Delta_1..30`), column `0` is a constant-`cin` `FA` (`2` gates), `q_1 = c_1 ^ x_1` (`1` gate), columns `1..30` use `pcol` (`30 * 4 = 120` gates), and column `31` outputs `a_31 ^ q_31` (`1` gate): `124` gates total (`-30` vs plain `154`-gate `add2`). In a producer step (`e35 = add2_piv1(a31, t1_35, D12, delta35)`, `V9` inner sum `add2_piv1(first3_w5(e33, u37, w37, 2), a33, D14, 1 - r9)`, and `e37 = add2_piv1(Sigma1(e36), V9, D9, r9)`), `30 + 124 = 154` gates equals plain `add2` (`0` extra gates!) while exporting **all three** `30`-plane vectors `D9 = Delta_1..30(V9)` (`R[317..346]`), `D12 = Delta_1..30(t1_35)` (`R[347..376]`), and `D14 = Delta_1..30(a33)` (`R[377..406]`) to the next step for free! In Round 34, `dpv1(t1_34)` + two `add2_piv1` calls (`e34` and `Q34`) cost `30 + 124 + 124 = 278` gates vs `279` with `Delta_2..30` (`-1` gate).
   - **Pivot-encoded `t1` in `ROUND_INTERLEAVED` (`13` rounds `R_PIV = {12, 13, 14, 15, 17, 18, 21, 23, 25, 28, 29, 31, 32}`, `368` vs `397` gates, `-29` gates/round before `WSPLIT` trade-off)**: In `t1 = h + Ch(e, f, g) + Sigma1(e) + W[t] + cin_tot`, `u = h ^ Ch(e, f, g)` is already the `w5` XOR of `(h, Ch)`. Keeping column `0` identical to `t1hg_add3_fused` (`FA(u0^cin0, S1_0, W0)`, `c1 = h0 & ~u0` or `h0 | u0`, `u_p = c1`, `U_p = c1 ^ d1`), columns `1..30` compute `(f3_i, u_p, U_p) = add3_col_w5(h[i], u[i], S1[i], u_p, U_p)` (`8` gates/column), absorbing `cin1 = cin_tot >> 1` at column `1` via `FA(f3_1, W[1], cin1)` (`2` gates + `q_2 = c_2 ^ W[2]`, `1` gate), and columns `2..30` fold `W[t]` via `pcol(f3_i, W[i], Delta_i(W[t]), q_w)` (`4` gates/column, needing only `Delta_2..30`, **no `Delta_1`**), with column `31` emitting `(u[31] ^ (S1[31] ^ U_p)) ^ q_w` (`3` gates). Total: `368` gates (`12`/col) vs `397` gates (`13`/col) — saving `29` gates per pivoted round! In Round 12, pivoting on `W[12]` with imported `D12` saves `29` gates against plain `K[12]` (`+23` gates net after dropping the former `6`-gate `raw35` pre-remainder export and freeing its `27` retained slots `R3in` and its per-seed `subtract32`).
   - **100% saturated global pivot assignment across all `21` schedule words `W[16..22]` and `W[24..37]`**: Every one of the `7` schedule adders `W[16..22]` pivots on `W[k-7]` (`W[9..15]`): `W[16], W[19], W[21]` use imported `D9, D12, D14` via `add2_piv1` (`124` gates, `-30` each), while `W[17], W[18], W[20], W[22]` use `add2_piv` (`125` gates, `-29` each; `W[10], W[11]` form `Delta_2..30` at `W[17], W[18]`, while `W[13], W[15]` reuse `Delta_2..30` already formed at `R13, R15`). Every single one of the `14` four-operand schedule words `W[24..37]` uses `add4_interleaved` with a pre-existing pivot `PV = {24:17, 25:18, 26:10, 27:11, 28:21, 29:13, 30:14, 31:15, 32:25, 33:17, 34:18, 35:28, 36:29, 37:21}` (`14/14` saturated! Every pivot `j in {10, 11, 13, 14, 15, 17, 18, 21, 25, 28, 29}` is already formed in `R_PIV` or `W[17..18]` or imported as `D14`, so every `W[24..37]` saves `-29` gates with `0` extra `Delta` formation!).
   - **Pivoted `X38` (`add6_piv_x38`, `-29` gates) and dual-pivoted `z39` (`add5_dual_piv_z39`, `-27` gates)**: `X38 = s1(W[36]) + ch38 + s0(W[23]) + W[22] + e34 + W[31]` moves `W[31]` to the outer ripple adder using `Delta_2..30(W[31])` already formed at `R31`, cutting `X38` from `703` to `674` gates (`-29` gates). `z39 = s1(W[37]) + s0(W[24]) + e35 + W[23] + W[32]` uses `cnt5_pair` at column `0` (`10` gates), `add3_col` + two half-adders initializing `q4, q5` at column `1` (`9 + 6 = 15` gates), `add3_col + pcol(W[23]) + pcol(W[32])` at columns `2..30` (`17`/col vs `18`/col, reusing `Delta_2..30` of `W[23]` and `W[32]` already formed at `R23, R32`), and `5` XORs at column `31`: `522` gates vs `549` gates (`-27` gates).
   - **Round 11 -> Round 12 bit-31 majority-carry merge (`add3_r11_pn31`, `-1` gate)**: Extending the bit-31 majority-carry merge (Section 3.3 item 3) one round earlier to Round 11 emits `p_next[31]` directly from `t1_11, S0(a10), U31, p_prev[31], p_a9a8[31]` (`a_11[31] = p_next[31] ^ a_10[31]`), removing `1` XOR in Round 12 (`23` rounds merged instead of `22`).
   - **Exact reconciliation against `42,351` (`-360` gates total)**: Adding the `13` pivoted rounds `R_PIV` (`-377` base, net `-329` after replacing `raw35`'s `-6` in `R12` and `WSPLIT` constant-adder discounts in `R17, R18, R21, R23`), saturating all `21` schedule words (`+4` newly pivoted schedule adders + `D14` free export + `add2_piv1` `-1` gains on `W[16], W[19], W[21], R34`), adding pivoted `X38` (`-29`), dual-pivoted `z39` (`-27`), and Round 11 bit-31 merge (`-1`), less the extra formed `Delta_2..30` banks (`11` formed in `R_PIV` + `2` in `W[17..18]` = `13` formed banks vs `6` formed schedule banks before), yields exactly `41,991` four-opcode gates (`32,663` `xor256`, `2,624` `and256`, `2,144` `or256`, `4,560` `andn256`, `207` `out_not`, `n_regs = peak_live = 1,384 <= 2,048`, `0` dead nodes, `0` moves), verified bit-exact `256/256` against complete 128-byte FIPS 180-4 SHA-256 over 3 chained steps in `run_selftest`.
5. **Cached pair of the three two-tap `s0` bits (`-3` gates)**: In round `33` the kernel forms `Sigma0(a32)_b` for `b in {3, 8, 30}` as `a_{b+2} ^ pw_b` with `pw_b = a_{b+13} ^ a_{b+22}` (the same `2` XORs) and registers `pw_b` in slots `R[407..409]` (with `R[256..284]` holding `Sigma0(a32)_{(5i+13) mod 32}` for `i = 0..28`). The retained word is `s0c(x) = Sigma0(x) ^ (ror32(x, 2) & PM)` (`PM = 0x40000108`), obtained inside `RecProg` with `1 and32 + 1 xor32` (Section 5.5).
6. **Stage-1 tap plane (`+2` kernel `AND` gates; Stage-1 shrinks to `1` load per batch)**: Identical to the prior construction, the constant adders of rounds `13`, `14`, `15` (`rem_13 = 0x80deb1fc`, `rem_14 = 0x9bdc06a4`, `rem_15 = 0xc19bf170`, `tz = 2, 2, 4` — preserved unchanged because `R13, R14, R15` use `W[13..15]` directly with `K40[13..15]`) export `tap = (~c_8) & c_5 & (~c_7)` (`2` `AND` gates) into slot `R[410]` (`ACC_SLOT`), which has exact dyadic probability `P(tap = 1 | Y[0..4]) = (4/256) * (4/32) * (16/128) = 2^-12` independently of `Y[0..4]` (verified in `run_selftest`).

### 3.3 Full-`B_2` Arithmetic Templates, Zero-Move Scheduling, and Walk-B Bijection Proof

1. **All `cin_tot in {0, 1, 2, 3}` fused in `t1hg_add3_fused` (`397` gates, non-pivoted rounds) and pivoted `ROUND_INTERLEAVED` (`368` gates, `13` `R_PIV` rounds)**: Using cached `D_prev = h ^ g = e_{t-3} ^ e_{t-2}`, `u = D_prev ^ (e & (f ^ g)) = h ^ Ch(e,f,g)`. At bit 0, `h[0] + (h[0]^u[0]) + cin0` emits carry `c1 = h[0] & ~u[0]` (`cin0=0`) or `h[0] | u[0]` (`cin0=1`) into the `add3` carry pair `(u_p, U_p)`, absorbing `cin1 in {0, 1}` at bit 1 (`397` gates in plain rounds, `368` gates in the `13` `R_PIV` rounds via `add3_col_w5 + pcol`).
2. **Fixed 10-gate `cnt5_pair` and 9-gate `cnt5_w5_pair` 5-bit counter templates**: Verified exhaustively on all `2^5 = 32` inputs, these compute the 3-bit popcount pair `(s, c1, c2)` in 10 gates (used at column `0` of `add6_piv_x38` = `674` gates and `add5_dual_piv_z39` = `522` gates) and in 9 gates given precomputed `w1 = w0 ^ B` (`e36`: `add5_w5_fused` = `517` gates for even `r36 = 4`).
3. **Column-interleaved scheduling + static straight-line zero-move allocation**: Offline compilation (`COMPILE_KERNEL`, Appendix B.2) interleaves bit columns `i = 0..31` across Rounds `12..34`, `add4_interleaved`, `add6_piv_x38`, and `add5_dual_piv_z39`, keeping true live-plane peak at `1,384` and binding every instruction statically to compile-time fixed 256-bit word addresses `R[0..1383]` (`1,384 <= 2,048`, `11`-bit register fields) with `0` moves (`35` bits/instruction: a `32`-bit instruction word holding the opcode and low `10` bits of the three register fields, plus three `1`-bit extension planes holding bit `10` of each field, `4.375` B/instruction = `183,808` B static program code). Every 256-lane output word lands directly in fixed words `R[0..255]`, every retained word in `R[256..409]`, and the tap plane in `R[410]`. **Bit-31 majority-carry merge (`-23` gates across Rounds `11..33`)**: in round `t`, `p_next[31] = (t1[31] ^ s0[31] ^ U_a) ^ (p_cur[31] & ~p_prev[31])` and `a_new[31] = p_next[31] ^ a[31]`, emitted directly by Rounds `11..33` (`add3_r11_pn31` in Round 11 and `ROUND_INTERLEAVED` in Rounds `12..33`) and consumed by Rounds `12..34`. In total, `WALK_STEP_256` executes exactly `41,991` four-opcode gates (`32,663` `xor256`, `7,184` `and256`, `2,144` `or256`, `4,767` `0`-gate `not256`) at live-register peak `1,384 <= 2,048`, verified unconditionally by `len(ops) == 41,991` and `256/256`-lane bit-exact parity against complete 40-step FIPS 180-4 SHA-256 in `run_selftest` (`experiments/r40_walkb.py`).
4. **Walk-B Post-Bijection Proof**: Walk-B outputs `walk_out = (e36o, V9, a32p, X38, t1_35_raw, Q34, a33, z39) in {0,1}^256` (the next step's `W[8..15]` in this order; `e36o = e36 ^ F` with fixed bit-31 flip `F = (fe5 ^ fa5) << 31`; `V9 = e37 - Sigma1(e36) - r9 (mod 2^32)`; `a32p_i = a32_{5i mod 32}`, invertible since `5` is odd). Function `enc_invert_digest` first undoes the fixed word order, `e36 = e36o ^ F`, `a32_{5i mod 32} = a32p_i`, and `e37 = V9 + Sigma1(e36) + r9 (mod 2^32)` (an exact bijection on `{0,1}^256`), and then maps `(z39, X38, a33, a32, t1_35_raw, Q34, e37, e36)` deterministically to post-feed-forward `CV_2 = (a39..a36, e39..e36) + CV_1 (mod 2^32)` and `compress40(CV_2, PAD_128)`. The map `walk_out <-> (a39..a36, e39..e36)` is an exact closed-form bijection on `{0,1}^256`: given `(a39..a36, e39..e36)`, one recovers uniquely in order (all mod `2^32`): (i) `t1_39 = a39 - S0(a38) - Maj(a38, a37, a36)`, `z39 = t1_39 - S1(e38) - Ch(e38, e37, e36) - K40[39]`, `a35 = e39 - t1_39`; (ii) `t1_38 = a38 - S0(a37) - Maj(a37, a36, a35)`, `X38 = t1_38 - (e37 & e36) - S1(e37) - K40[38]`, `a34 = e38 - t1_38`; (iii) `t1_37 = a37 - S0(a36) - Maj(a36, a35, a34)`, `a33 = e37 - t1_37`; (iv) `t1_36 = a36 - S0(a35) - Maj(a35, a34, a33)`, `a32 = e36 - t1_36`; (v) `Q34 = a34 - (a33 & a32) - S0(a33)`; and (vi) `t1_35_raw = a35 - S0(a34) - Maj(a34, a33, a32) - delta35`. Hence `WalkB(Y_a) == WalkB(Y_b)` with `Y_a != Y_b` implies `sha256_r40_digest(B_0 || B_1(Y_a)) == sha256_r40_digest(B_0 || B_1(Y_b))` with `B_0 || B_1(Y_a) != B_0 || B_1(Y_b)` unconditionally (`256/256` bit-exact verified in `run_selftest`).
5. **Retained-plane consistency and seeding**: The `154` retained planes of a lane (`29` `s0c` + `32` `e37` + `90` `Delta_1..30` + `3` `s0c` pair) are a deterministic function of its `256`-bit walk state `Y`: `R[256+i] = s0c(x)_{(5i+13) mod 32}` (`i = 0..28`) and `R[407+j] = s0c(x)_{(5(29+j)+13) mod 32}` (`j = 0..2`) with `x_{5k mod 32} = Y[2]_k`; `R[285+i] = (Sigma1(Y[0] ^ F) + Y[1] + r9 mod 2^32)_i` (`i = 0..31`); `R[317+i] = Y[1]_{i+1} ^ Y[1]_{i+2}` (`i = 0..29`, `Delta_1..30(V9)`); `R[347+i] = Y[4]_{i+1} ^ Y[4]_{i+2}` (`i = 0..29`, `Delta_1..30(t1_35)`); and `R[377+i] = Y[6]_{i+1} ^ Y[6]_{i+2}` (`i = 0..29`, `Delta_1..30(a33)`). The kernel preserves this invariant because its retained outputs are `s0c(a32)`, `e37`, `dpv1(V9)`, `dpv1(t1_35)`, and `dpv1(a33)` of the very step whose outputs `e36 ^ F`, `V9`, `a32p`, `t1_35`, and `a33` become `Y'[0]`, `Y'[1]`, `Y'[2]`, `Y'[4]`, and `Y'[6]`. Every lane (re)seeding (`_set_lane_256`: initial `256` lanes, DP restarts, age cuts) writes all `410` planes `R[0..409]` from the seed's static 32-bit `RecProg` evaluation `(Y, s0c(a32), e37)` (the two words are by-products of `RecProg`, `0` additional gates) and from the three `Delta` words `Y[1] ^ (Y[1] >> 1)`, `Y[4] ^ (Y[4] >> 1)`, `Y[6] ^ (Y[6] >> 1)` (`3` `xor[32]` with fixed shifts per seed, `0` `subtract[32]`; plane `R[317+i]`, `R[347+i]`, `R[377+i]` take bit `i + 1` of each word for `i = 0..29`; plane `R[410]` is recomputed by the next batch). Hence the machine computes `Y -> walk_out(Y)` identically independent of lane history. `run_selftest` verifies: (i) all `256` lanes after one step against complete 128-byte FIPS 180-4 and all `154` retained planes (`_ret_ok`); (ii) `4` lanes after one step against counted 1-lane `RecProg` (`639` ops, `52,380` gates); (iii) `8` lanes after `3` chained steps against iterated `RecProg` and all `154` retained planes; (iv) a lane seeded by `_set_lane_256` against `_ret_ok`; (v) plane `R[410]` of all `256` lanes against `RecProg` tap bit and an injected lane stepped once; (vi) `run_attack_loop_counted` stage logic and 16-slot table scan/insert under `Mach(check=True)` on planted lanes (including straddling slots `5, 10, 15, 21` and tag `0 -> 1`); and (vii) `FIN_POOL` under `Mach(check=True)` (exact gate count `211,713 + 3 * 53,323 + 1,823`, toy collision recovery, pool limits `5` and `3`, last-step DP scan, `Gb = 2^64` high-limb carry, cyclic wrap at offset `250`, tag assembly, and `IS_DP_EDGE` single-bit mutation tests).

## 4. Exact Phase-by-Phase Memory Budget (`<= 2^20 = 1,048,576` Bytes, Strictly 256-Bit Word-Aligned)

All four execution phases are sequential and non-overlapping inside a single `2^20 = 1,048,576`-byte (`32,768` 256-bit words) static flat RAM (`memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`). Every data array in every phase is strictly 256-bit word-aligned (`MEM[0..32767]`), accessed exclusively through the supplied-address `one-word-load256` / `one-word-store256` oracle with exhibited lowering:

- **Phase O1 (`OFFLINE_MINE_B0`, Appendix B.1)**: Register-only (`< 64` 32-bit registers + `K40/IV` ROM + loop code): **`<= 16,384` B** (`<< 1,048,576` B). Deterministically outputs `(B0_IDX, VAR384) = (3817273230, 102)`.
- **Phase O2 (`COMPILE_KERNEL`, Appendix B.2 — Offline Static Compilation)**: Strictly 256-bit word-aligned flat arrays (`29,230` words = **`935,360` B** `<< 1,048,576` B, `113,216` B headroom): emitted static program image `OUT_CODE[0..5248]` (`8 x 32`-bit instruction words/word = `167,968` B) + its register-extension planes `EXT_D[0..164]`, `EXT_1[0..164]`, `EXT_2[0..164]` (`256 x 1`-bit entries/word, `495` words = `15,840` B; together `[0..5743]`, `5,744` words = `183,808` B) + `FLIP_CODE[0..31]` (`32` words = `1,024` B, words `[5744..5775]`; its first `26` words hold the `207` flip addresses and are kept in place for Phase W, with the `1` unused lane of word `25` cleared by Pass 0 step 09) + `DAG[0..11199]` (`4 x 64`-bit nodes/word, capacity `44,800` ops = `358,400` B) + `REF[0..2815]`, `LUSE[0..2815]`, `OUT_SLOT[0..2815]`, `REG_OF[0..2815]` (`16 x 16`-bit/word, capacity `45,056` nodes = `360,448` B) + flat wire bank `WIRE[0..591]` (`8 x 32`-bit packed `(nid<<1)|pol` wire slots/word, `4,736` slots = `18,944` B) + `FREE_HI[0..63]`, `BORN_OUT[0..25]`, `OUT_NID[0..25]`, `OUT_POL[0..25]` (`142` aligned words = `4,544` B; `26 * 16 = 416 >= 411` in/out slots) + O2 program code, `S0S1`/pivot ROM tables, and scalar constants (`256` aligned words = `8,192` B). Because all `41,991` emitted DAG nodes are live (verified in `r40_walkb.py` via `all(u > 0 for u in uses[411:])`), no dead-node compaction pass or bitmap is needed. Emits the fixed static straight-line native program `WALK_STEP_256` (SHA-256 `985ac1b9e5ff39aebfca668cf2e6fc36ba8ab2e5f3a11acf4b47c4835a5b67b1`) and `207` flip addresses in place before online search begins; every array after word `5775` is dead after Pass 3 and reused by Phase W.
- **Phase W (Online 256-Lane Walk-B Search, Appendix B.3)**:
  - Static straight-line native program code `WALK_STEP_256` (`41,991` fixed straight-line native `35`-bit instructions: `5,249` words of `8 x 32`-bit instruction words plus `3 x 165` words of `1`-bit register-extension planes, directly addressing compile-time constant words `R[0..1383]`, NOT interpreted data-RAM bytecode): `183,808` B (`5,744` words).
  - Control, Stage-1/Tier-2/Stage-2/Stage-3 filter, `207` static output-polarity `not256` instructions (`828` B payload in `26` kept `FLIP_CODE` words = `832` B), static straight-line 32-bit `RecProg` (`639` static 32-bit ops = `2,556` B + control/init/filter/table/recovery loops `<= 5,324` B: `INIT_ONLINE_RAM` `~200` B, inner loop + Stage-1/Tier-2 `~160` B, Stage-2 `~724` B, rolled 128-word `mid_loop` `~300` B, Stage-3 + rolled `_set_lane_256` `~1,180` B, `TABLE_SCAN`/`TABLE_INSERT` `~840` B, `LOAD/STORE_PACKED_2POW` `~160` B, `RECOVER_2PASS` `~1,000` B -> `~4,564` B actual `<= 5,324` B), and finishing-pool code `FIN_POOL` (`768` unrolled lane-extraction instructions and `<= 96` control instructions, `<= 3,456` B): `12,164` B itemized (`12,168` B with word-25 `FLIP_CODE` padding, rounded to `381` words = `12,192` B in the word-aligned map).
  - Fixed 256-bit working word bank `R[0..1383]` (`1,384` data words + `4` fixed scratch words `acc/mask/bit/tmp` + `2` fixed `out_pols` words holding `411 <= 512` polarity flags = `1,390` aligned 256-bit words): `44,480` B.
  - Active 256-lane trail metadata (strictly 256-bit word-aligned: `LANE_TID[0..31]` packing `8 x 32`-bit tids/word = `1,024` B + `AGE_128[0..127]` packing `2 x 128`-bit ages/word = `4,096` B): `5,120` B (`160` words).
  - Scalar counters, caps, and public constants (`B, Gb, H1_CAP, H2_CAP, H3_CAP, Tp, cr, c_age, K40, W_PRE, CV1, IV`): `2,048` B (`64` words).
  - Append-only 256-bit word-aligned DP table `TABLE[0..25025]`: `800,832` B (`NW = 25,026` aligned 256-bit words = `8,342` aligned groups of `3` consecutive words; each group packs `16` aligned 48-bit slots at compile-time fixed bit offsets `48 * sl`, `sl = 0..15`, ZERO unaligned RAM accesses; nonzero `48`-bit tag, `0` empty sentinel; total `133,472` slots, capacity `tmax = 133,472 - 256 - 7 = 133,209` finished trails).
  - **Phase W peak RAM**: `183,808 + 12,164 + 44,480 + 5,120 + 2,048 + 800,832 = 1,048,452` B `<= 1,048,576` B (`124` B headroom). **Phase W word-aligned address map** (`32` B words): image `[0..5743]` (`5,744` words), control/`RecProg`/flip code `[5744..6124]` (`381` words: first `26` words `[5744..5769]` kept `FLIP_CODE`, remaining `355` words `[5770..6124]` holding `11,336` B of `RecProg`, control, and `FIN_POOL`), registers and scratch `[6125..7514]` (`1,390` words), trail metadata `[7515..7674]` (`160` words), scalars `[7675..7738]` (`64` words), table `[7739..32764]` (`25,026` words); total `32,765 <= 32,768` words (`1,048,480` B, `96` B headroom).
- **Phase R (Two-Pass Binary-Search Checkpoint Recovery, `CK = 1`, Appendix B.4)**: Reuses `TABLE[0..25025]` (`25,026` aligned 256-bit words) directly as `chk_a[0..12512]` (`12,513` words) and `chk_b[0..12512]` (`12,513` words; total `25,026 == 25,026` aligned 256-bit words — **1 exact aligned 256-bit word per 8-word state, ZERO sub-word packing!**) plus resident `RecProg` and scalars -> **`<= 1,048,452` B `<= 1,048,576` B** (itemized sum; `1,048,480` B in the word-aligned map).

## 5. Complete Width-Typed Operation Accounting (`gate-ledger.json` Line-by-Line Reference)

### 5.0 Charged 256-Bit Supplied-Address Gate-RAM Machine vs. Python Verification Harness

The charged attack (Phases O1, O2, W, R) executes on the standalone 256-bit supplied-address gate-RAM machine (`gate-ram-256-supplied-address-oracle-v1`, `32,768` aligned 256-bit words = `2^20` B, compile-time ROM constants `IV, K40, PAD_128, S0S1_STEPS`, fixed 5-bit counter/adder templates, fixed public algorithm specification constants in `mem_scalars`, and `0`-gate `RAND` oracle `independent-uniform-random256`). Every online search, filter, table, `RecProg`, checkpoint-word, and final-output category (`122` per-width primitive categories) is priced strictly at its tight per-width cap in `integer_caps_by_width` (`32`, `64`, `256`) or `old_word_ram_primitive_caps` (`one-word-load256 = 0`, `one-word-store256 = 0`) from `hashsmash-operation-gate-caps-v7.json` (zero `neutral_K` in all online search, filter, table, and `RecProg` evaluation), while `rec_ctrl_K` in Appendix B.4 (every op a fixed-width integer primitive with cap `<= add64 = sub64 = 314`) is priced at `integer_caps_by_width add/64 = 314`, and the two completely exhibited low-frequency preprocessing aggregates (`preproc_b0_K` in Appendix B.1 and `preproc_compile_K` in Appendix B.2 — each 100% lowered into covered old-word-RAM primitives with maximum single-op cap `<= 6,137 <= 6,375 = K` and explicit calculator-checkable worst-case or program-enforced counts) are priced at `neutral_caps / K = 6,375` (with literal target compressions charged separately in `target_compressions`), with zero `exec()`, zero module imports, zero heap allocation, zero Python containers, zero recursion, zero floating point, and zero external libraries. **Crucial execution-model properties:** (1) `WALK_STEP_256` in Phase W is a **fixed static straight-line native gate-RAM program** (compiled offline once by Phases O1+O2 from SHA-256's public constants) whose `41,991` sequential instructions directly name compile-time fixed 256-bit word addresses `R[0..1383]` (`0`-gate `one-word-load256`/`one-word-store256`, zero runtime bytecode interpreter, zero instruction-fetch loop, zero opcode extraction, zero dynamic register indexing; its `183,808` B static code size (`35`-bit instructions, `4.375` B each) is charged in the `<= 2^20` B code+data memory budget); (2) every dynamic RAM access across Phases O2, W, and R is explicitly lowered in Appendix B.0–B.4 to 256-bit word-aligned `one-word-load256` / `one-word-store256` with explicit bounds checks, effective word-address addition, alignment/shift extraction, masking, merge, and branch control (`add[32] + select[32]`) all charged in `gate-ledger.json`, with **zero uninitialized-RAM assumptions** (Pass 0 of Phase O2 and `INIT_ONLINE_RAM` of Phase W explicitly zero-fill every sentinel/counter word before first read); (3) all walk-schedule hyperparameters (`s1 = 12, s2 = 7, Tp = 2060, B = 1319410838571830958234999133759181586, Gb = 156244859327281005569792378, tmax = 133209, kchk = 12512, cr, D_chk, c_age, H1_CAP, H2_CAP, H3_CAP`) are **fixed public algorithm specification constants** baked into the `2,048` B scalar ROM (`mem_scalars`) — depending only on the public architectural dimensions (`256`-bit state width and `2^20`-byte RAM floor) and on the table size `NW = 25,026` that the exhibited program footprint leaves in that floor, and containing no collision data — so NO parameter-selection search runs during Phases O1, O2, W, or R. The shipped file `experiments/r40_walkb.py` is the Python host verification harness emulating this machine (including the external 60-digit mathematical proof-verification checker `certify_plan`, `run_selftest`, `find_truncated_collision_vw`, and `run_organizer_mode`, none of which execute inside the charged gate-RAM attack).

### 5.1 Online Search Limits and Phase A (Static Straight-Line 256-Lane Kernel `WALK_STEP_256`)

- Program-enforced batch limit: `B = 1319410838571830958234999133759181586` (`256 * B = 337769174674388725308159778242350486016` total Walk-B step evaluations), structured as an outer/middle 128-bit counter `B_mid = ceil(B / 2^32) = 307199274788571279085008226` wrapping an inner 32-bit loop `b_lo` of up to `2^32` batches (`run_attack_loop_counted`).
- `kernel_xor256`: `B * 32663` executions of `xor[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[0] == 32663` in `run_selftest`).
- `kernel_and256`: `B * 7184` executions of `and[256]` (cap `256`, `program_enforced_limit`, counting both `2624` `AND` and `4560` `ANDN` instructions; verified exact by `m256.c[1] == 7184`).
- `kernel_or256`: `B * 2144` executions of `or[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[2] == 2144`).
- `kernel_not256`: `B * 4767` executions of `not[256]` (cap `0`, `program_enforced_limit`, explicitly counting `4560` `ANDN` complements plus `207` output-polarity flips; verified exact by `m256.c[3] == 4767`).
- Static compile-time-addressed word accesses for `WALK_STEP_256` on fixed words `R[0..1383]` (explicitly counting BOTH the `41,991` 4-opcode instructions AND all `207` in-place output-polarity `not256` flips): `kernel_static_ld256 = B * 84189` (`2 * 41991 + 207 = 84189` `one-word-load256`/batch, cap `0`) and `kernel_static_st256 = B * 42198` (`41991 + 207 = 42198` `one-word-store256`/batch, cap `0`).

### 5.2 Phase B (Stage-1 Tap-Plane Filter `s1 = 12` and Inner/Middle Loop Control)

- Per batch (`<= B` times): Stage-1 loads the exported tap plane `R[410]` (`stage1_ld256 = B`, `one-word-load256`, cap `0`; the stage-1 filter is `tap != 0`, probability `2^-12` per lane, Section 3.2 item 6) and tests it with `1` `not_equal[256]` (`stage1_ne256 = B`, cap `511`, flag `f1`). The inner 32-bit batch loop is merged with the stage-1 dispatch: it adds `1` `add[32]` (`b_lo += 1`), computes `f2 = (b_lo == end_lo)` with `1` `equal[32]` (cap `63`), forms `f1 | f2` with `1` `or[32]` (cap `32`) and executes `1` PC branch (`add[32] + select[32]`) on it. Totals: `hot_loop_add32 = B * 2` (cap `154`), `hot_loop_eq32 = B` (cap `63`), `hot_loop_or32 = B` (cap `32`), `hot_loop_sel32 = B` (cap `96`). Only when `f1 | f2` holds does the dispatch run: it executes `1` PC branch on `f1` (then the tier-2 work of Section 5.3) and, after it, `1` PC branch on `f2` (the end of a chunk of `2^32` batches); these are charged in `tier2_br_*` (every `f1` event) and in `mid_loop_br_*` (every chunk end, `2` per chunk).
- Every `2^32` batches (`<= B_mid = 307199274788571279085008226` bodies, `<= B_mid + 1` outer header checks): middle 128-bit counter `(bm_lo, bm_hi)`, final-chunk selector `(is_last, end_lo, chunk_lo)`, and a rolled `128`-iteration loop (`w = 0..127`) over `AGE_128[0..127]` (`2` lanes/word via compile-time fixed shift `128`, with explicit bounds check `ult32(w, 128)`, effective address `add32(AGE_BASE, w)`, `lane0 = w << 1`, `lane1 = add32(lane0, 1)`, and `<= CMAX = 7` cut restarts whose packed `LANE_TID`/`AGE_128` stores are charged in `table_meta_*`), where every `lt128(alo, ahi, blo, bhi)` call (the outer header test and each of the `256` age-cap tests here, the H1 and H2 guards below) is lowered as the branch-free `ULT128` of Appendix B.4 (`sel64(eq64(ahi,bhi), ult64(alo,blo), ult64(ahi,bhi))`: `1` `eq64`, `2` `ult64`, `1` `sel64`, no control flow), execute at most `mid_loop_add64 = B_mid * 514` (cap `314`), `mid_loop_and64 = B_mid * 513` (`1` `is_last` AND + `512` limb-extraction masks on `AGE_128[0..127]`, cap `64`), `mid_loop_eq64 = B_mid * 260 + 1` (cap `127`), `mid_loop_ult64 = B_mid * 770 + 2` (`256` lane-age carry compares + `2` per `lt128` call x `257` calls per chunk, `+ 2` for the terminal header test, cap `253`), `mid_loop_sel64 = B_mid * 258 + 65` (`1` `chunk_lo` select + `1` per `lt128` call x `257` calls per chunk, `+ 1` for the terminal header test, `+ 64` cut margin, cap `192`), `mid_loop_br_add32 = B_mid * 900 + 130` (`259` chunk/age branches + `641` rolled `w=0..127` loop/bounds/address/increment/`lane1` adds per chunk + `130` cut margin, cap `154`), `mid_loop_cut_ult32 = B_mid * 257 + 64` (`129` loop tests + `128` bounds checks per chunk + `64` cut limit compares, cap `125`), `mid_loop_br_sel32 = B_mid * 517 + 130` (`260` chunk/age branches + `257` rolled `w=0..127` loop/bounds branch selects per chunk + `130` cut margin, cap `96`), plus `mid_loop_age_ld256 = B_mid * 128` (`one-word-load256`, cap `0`), `mid_loop_age_st256 = B_mid * 128` (`one-word-store256`, cap `0`), and `mid_loop_age_pack_or256 = B_mid * 384` (`3` `or[256]` per 2-lane word to pack `(age_lo_0, age_hi_0, age_lo_1, age_hi_1)` at fixed shifts `0, 64, 128, 192`, cap `256`).

### 5.3 Phase C (Tier-2 Parallel Filter `s2 = 7`, Program-Enforced Limit `H1_CAP`)

- Whenever Stage-1 `tap != 0` (`f1`), `run_attack_loop_counted` increments `(h1_lo, h1_hi)` and halts immediately if `h1 > H1_CAP = 83122882830025350368804945426828440` (charging `H1_CAP + 1` on every counter/guard op):
- `tier2_ld256`: `83122882830025350368804945426828440 * 7` fixed-address reads of `R[12..18]` (`one-word-load256`, cap `0`); `tier2_and256`: `83122882830025350368804945426828440 * 7` executions of `and[256]` (cap `256`; the tap plane is ANDed with planes `R[12..18]`, i.e., output predicate bits `12..18` of `Y[0]` equal to `1`).
- `tier2_ne256`: `83122882830025350368804945426828440` executions of `not_equal[256]` (cap `511`).
- `tier2_add64`: `(83122882830025350368804945426828440 + 1) * 2` (`add[64]`, cap `314`); `tier2_eq64`: `(83122882830025350368804945426828440 + 1) * 2` (`equal[64]`, cap `127`); `tier2_ult64`: `(83122882830025350368804945426828440 + 1) * 2` (`unsigned_compare[64]`, cap `253`; the H1 guard `lt128` is `ULT128`: `1` `eq64` inside `tier2_eq64`, `2` `ult64`, `1` `sel64`); `tier2_sel64`: `83122882830025350368804945426828440 + 1` (`select[64]`, cap `192`); `tier2_br_add32` and `tier2_br_sel32`: `(83122882830025350368804945426828440 + 1) * 4` each (cap `154` / `96`; per `f1` event the `f1` dispatch branch, the `H1` guard branch, the tier-2 `not_equal` branch, and the `f2` dispatch branch).

### 5.4 Phase D (Stage-2 91-Bit Zero Filter `H2_CAP`, Stage-3 Lane Extraction `H3_CAP`, Word-Aligned 16-Slot-per-3-Words Table `TABLE[0..25025]`, and Packed Trail Metadata)

- **Stage-2 Parallel 91-Bit Zero Filter (`H2_CAP`)**: Whenever Tier-2 `acc != 0`, increments `(h2_lo, h2_hi)`, halts if `h2 > H2_CAP = 1288487147042803670151366341561701`, loads and ORs the `91` fixed zero-check planes `_Z80_PLANES` (`R[19..31]`, `R[32..95]`, `R[108..121]`: output predicate bits `19..31` of `Y[0]`, all bits of `Y[1]` and `Y[2]`, and bits `12..25` of `Y[3]` are `0`; `stage2_ld256 = 1288487147042803670151366341561701 * 91`, `one-word-load256`, cap `0`), masks `acc = acc & ~z80`, and tests `acc != 0`: `stage2_or256 = 1288487147042803670151366341561701 * 90` (`or[256]`, cap `256`), `stage2_not256 = 1288487147042803670151366341561701` (`not[256]`, cap `0`), `stage2_and256 = 1288487147042803670151366341561701` (`and[256]`, cap `256`), `stage2_ne256 = 1288487147042803670151366341561701` (`not_equal[256]`, cap `511`), `stage2_ctrl_add64 = (1288487147042803670151366341561701 + 1) * 2` (`add[64]`, cap `314`), `stage2_ctrl_eq64 = (1288487147042803670151366341561701 + 1) * 2` (`equal[64]`, cap `127`), `stage2_ctrl_ult64 = (1288487147042803670151366341561701 + 1) * 2` (`unsigned_compare[64]`, cap `253`; the H2 guard `lt128` is `ULT128`: `1` `eq64` inside `stage2_ctrl_eq64`, `2` `ult64`, `1` `sel64`), `stage2_ctrl_sel64 = 1288487147042803670151366341561701 + 1` (`select[64]`, cap `192`), `stage2_br_add32 = (1288487147042803670151366341561701 + 1) * 2` (`add[32]`, cap `154`), `stage2_br_sel32 = (1288487147042803670151366341561701 + 1) * 2` (`select[32]`, cap `96`).
- **Stage-3 Metered Lane Extraction, 12-Bit `< Tp` Window, 48-Bit Tag, and Rolled Branchless Lane Seed Restarts (`H3_CAP`, `tmax`, `n_slots`)**: Whenever Stage-2 `acc != 0`, increments `h3` and halts if `h3 > H3_CAP = 325260`. Every plane read/write (`stage3_ld256 = 325260 * 256 * 12 + 133209 * 48 + 133472 * 410` `one-word-load256` and `stage3_st256 = 133472 * 410` `one-word-store256`, cap `0`, covering `_WIN12_PLANES`, `_TAG48_PLANES`, and `_set_lane_256` on the `410` seeded planes `R[0..409]`), lane bit-read (`_get_bits_256`), and rolled 410-plane lane seed injection (`_set_lane_256` in Appendix B.3: forms `s0c_perm` via `8` `and32` + `7` `or32` on fixed rotations `(4r+13) mod 32` and the three `Delta` words `Y[1] ^ (Y[1] >> 1)`, `Y[4] ^ (Y[4] >> 1)`, `Y[6] ^ (Y[6] >> 1)`, then calls the rolled bounds-checked helper `INJECT_WORD` `14` times covering all `410` planes `R[0..409]`, zero `subtract[32]`) across `<= n_slots = 133472` seeds (including the rolled `lane = 0..255` initial seeding loop of `INIT_ONLINE_RAM`) is metered directly: `stage3_ctz256 = 325260 * 256` (`ctz[256]`, cap `1526`), `stage3_sub256 = 325260 * 256` (`subtract[256]`, cap `1274`), `stage3_shl256 = 325260 * 256 + 133472` (`variable_logical_shift[256]`, cap `6137`), `stage3_and256 = 325260 * 256 * 13 + 133209 * 48 + 133472 * 410` (`and[256]`, cap `256`), `stage3_or256 = 133472 * 410` (`or[256]`, cap `256`), `stage3_not256 = 133472` (`not[256]`, cap `0`), `stage3_sel256 = 133472 * 410` (`select[256]`, cap `768`), `stage3_ne256 = 325260 * 257 + 325260 * 256 * 12 + 133209 * 48` (`not_equal[256]`, cap `511`), `stage3_or64 = 133209 * 48` (`or[64]`, cap `64`; the `48` planes of the tag), `stage3_eq64 = 133209` (`equal[64]`, cap `127`; the tag `0` test) and `stage3_sel64 = 133209` (`select[64]`, cap `192`; replacement of tag `0` by `1`), `stage3_or32 = 325260 * 256 * 12 + 133472 * 7` (`or[32]`, cap `32`; `12`-bit window plus `7` `s0c_perm` ORs per seed), `stage3_and32 = 133472 * 418` (`and[32]`, cap `32`; `410` bit extractions + `8` `s0c_perm` masks per seed), `stage3_ne32 = 133472 * 410` (`not_equal[32]`, cap `63`), `stage3_xor32 = 4 * 133472 + 2 = 533890` (`xor[32]`, cap `32`; `1` per seed in `_trail_seed_y8` plus `3` per seed for `Delta` words of `Y[1], Y[4], Y[6]`, plus `2` seed recomputations in `RECOVER_2PASS`), `stage3_add32 = 325260 * 515 + 133209 * 4 + 133472 * 1654 + 517` (`add[32]`, cap `154`; Stage-3 counters/branches + `1654` rolled `INJECT_WORD` loop/bounds/address adds per seed + `513` for `INIT_ONLINE_RAM` line 08 + `4`), `stage3_ult32 = 325260 * 257 + 133211 + 133472 * 834 + 257` (`unsigned_compare[32]`, cap `125`; Stage-3 compares + `834` rolled `INJECT_WORD` loop/bounds compares per seed + `257` for `INIT_ONLINE_RAM` line 08), `stage3_sel32 = 325260 * 514 + 133211 + 133472 * 834 + 257` (`select[32]`, cap `96`; Stage-3 branch selects + `834` rolled `INJECT_WORD` loop/bounds selects per seed + `257` for `INIT_ONLINE_RAM` line 08).
- **256-Bit Word-Aligned 16-Slot-per-3-Words DP Table Zero-Initialization (`INIT_ONLINE_RAM`), Scan, & Branchless Insert (Appendix B.3, `NW = 25026`, `NG = NW / 3 = 8342` groups, `ts = tmax + 256 = 133465`, `N_SCAN = ts * NW = 3340095090` word reads = `3 * ts * NG`)**: No initial RAM state is assumed. Before batch `0`, `INIT_ONLINE_RAM` executes an explicit bounds-checked clearing loop storing `0` into every word `TABLE[0..25025]` (`25026` aligned `one-word-store256`, `100108` `add[32]`, `50054` `unsigned_compare[32]`, `50054` `select[32]`), guaranteeing every unused slot holds the `0` sentinel before the first scan. Each scan iteration handles one group: one bounds check and `3` word-address additions, `3` aligned `one-word-load256`, then all `16` aligned 48-bit slots are extracted at compile-time fixed shifts `48 * sl` (`0` gates; slots `5` and `10` are the `or[64]` of two fixed-shift pieces of two words) via `16 and[64]`, compared via `16 equal[64]`, reduced via `16 or[64]` (+ `2 or[64]` for the two straddling slots) and `16 select[32]`, and the group branches (`<= 8 add[32], 2 ult[32], 19 sel[32]` per group). Each insert (`<= ts` times) computes `(tgi, tsl) = (tid >> 4, tid & 15)` (fixed shift + `1 and[32]`), loads the `3` words of group `tgi` (one bounds check, `3` address adds), builds the `16` fixed-shift masked-merge candidates (`18 and[256] + 18 or[256]`), selects via `16 eq[32] + 18 sel[256]`, and writes the `3` words back via `one-word-store256`. Charged categories (`ts * NG = 1113365030` group iterations): `table_ld256 = 3340495485` (`N_SCAN + 3 * ts`, `one-word-load256`, cap `0`), `table_st256 = 425421` (`25026` zero-fill setup stores + `3 * ts = 400395` insert stores, `one-word-store256`, cap `0`), `table_and64 = 17813840480` (`16 * ts * NG`, `and[64]`, cap `64`), `table_eq64 = 17813840480` (`16 * ts * NG`, `equal[64]`, cap `127`), `table_or64 = 20040570540` (`18 * ts * NG`, `or[64]`, cap `64`), `table_add32 = 8909155788` (`8 * ts * NG + 16 * ts + 4 * (NW + 1)`, `add[32]`, cap `154`), `table_ult32 = 2227580904` (`2 * ts * NG + 6 * ts + 2 * (NW + 1)`, `unsigned_compare[32]`, cap `125`), `table_sel32 = 21155053344` (`19 * ts * NG + 8 * ts + 2 * (NW + 1)`, `select[32]`, cap `96`), `table_ins_and32 = 133465` (`and[32]`, cap `32`; `tid & 15`), `table_eq32 = 2135440` (`16 * ts`, `equal[32]`, cap `63`), `table_ins_and256 = 2402370` (`18 * ts`, `and[256]`, cap `256`), `table_ins_or256 = 2402370` (`18 * ts`, `or[256]`, cap `256`), `table_ins_sel256 = 2402370` (`18 * ts`, `select[256]`, cap `768`); zero division (`tid >> 4` is a fixed shift). Per finished trail, beyond its group iterations, the scan has a terminal loop header (`1` `ult32`, `1` `add32`, `1` `sel32`) and one hit-index addition (`1` `add32`), and the insert has `6` `add32`, `1` `ult32`, and `1` `sel32`: `<= 8` `add32`, `2` `ult32`, `2` `sel32` in all, within the allowances `16 * ts`, `6 * ts`, and `8 * ts`.
- **Packed Trail Metadata `LANE_TID[0..31]` & `AGE_128[0..127]` Init + Dynamic Accesses (`<= n_meta = 4 * n_slots + 768 = 534656`: `128` `AGE_128` zero-fill words + rolled `32`-word `LANE_TID` init loop packing `8` consecutive tids/word in `INIT_ONLINE_RAM`, `<= 4 * n_slots` runtime Appendix B.0 `LOAD_PACKED_2POW`/`STORE_PACKED_2POW` calls and the `256` `LOAD_PACKED_2POW` calls of `FIN_POOL`, Section 5.4a)**: Conservatively priced at worst-case `STORE_PACKED_2POW` per word/access (with `+352` spare allowance covering all `224` `or256` + `~350` loop/packing `add32`/`ult32`/`sel32` of `INIT_ONLINE_RAM` line 07): `table_meta_ld256 = 534656` (`one-word-load256`, cap `0`), `table_meta_st256 = 534656` (`one-word-store256`, cap `0`), `table_meta_vsh256 = 1069312` (`variable_logical_shift[256]`, cap `6137`), `table_meta_not256 = 534656` (`not[256]`, cap `0`), `table_meta_and256 = 534656` (`and[256]`, cap `256`), `table_meta_or256 = 534656` (`or[256]`, cap `256`), `table_meta_and64 = 534656` (`and[64]`, cap `64`), `table_meta_and32 = 534656` (`and[32]`, cap `32`), `table_meta_add32 = 2138624` (`add[32]`, cap `154`), `table_meta_ult32 = 1069312` (`unsigned_compare[32]`, cap `125`), `table_meta_sel32 = 1069312` (`select[32]`, cap `96`).

### 5.4a Phase D2 (End-of-Run Finishing Pool `FIN_POOL`, `G = Gb * 2^32` Scalar `RecProg` Steps, Appendix B.3)

- **Control flow and program-enforced limit**: if the batch loop of Section 5.1 ends with status `DONE` (the limit `B` is reached and no tag has matched), `FIN_POOL` (Appendix B.3) finishes the `256` trails that are still running. One fresh random byte `off` (the `RAND` word costs `0`, one `and32` extracts the byte) fixes the cyclic lane order `lane = (off + li) mod 256`, `li = 0..255`; the walk state of each lane is read from the fixed planes `R[0..255]` into eight `32`-bit words by `256` unrolled `and256`/`ne256`/`or32` triples (`fin_ext_*`) and the lane is walked by the static 32-bit `RecProg` (Section 5.5), one step per iteration of the inner loop, until its trail ends at a distinguished edge (`IS_DP_EDGE`, Appendix B.4.0); the tag `(Y[5] << 16) | (Y[4] & 0xFFFF)` of the stepped state (a tag `0` is replaced by `1`, as in Section 5.4) is scanned in the table of Section 5.4 (a hit leaves `FIN_POOL` for `RECOVER_2PASS` with the pair `(slot, tid)`) and otherwise inserted at the reserved slot `tid` of the lane (`n_slots = tmax + 256 + 7`; no new slot is allocated and no age cap is tested in `FIN_POOL`). A `32`-bit counter `j` wraps every `2^32` steps and a `128`-bit block counter `(bl, bh)` is compared at every wrap with the ROM constant `Gb = 156244859327281005569792378`; `FIN_POOL` halts when `Gb` blocks have been completed, so it executes at most `G = Gb * 2^32 = 671066560978792479524252109020069888` steps (the step completing the last block finishes in full, including tag handling if it ends at a DP edge), visits at most `256` lanes, and makes at most `256` table scans and inserts. Every `fin_*` count below is bounded by that step counter, by the lane loop, or by the number of distinguished edges (`<= 256`, one per lane), so its `count_basis` is `program_enforced_limit`.
- **`fin_step_*` (per step, `x G`)**: `RecProg` (`298` `xor32`, `71` `and32`, `7` `or32`, `1` `not32`, `262` `add32`, `0` `subtract32`), `IS_DP_EDGE` (`1` `xor32`, `3` `or32`, `4` `and32`, `1` `eq32`, `1` `ult32`, Appendix B.4.0), the counter increment (`1` `add32`), the wrap test (`1` `eq32`), the dispatch `f = dp | wr` (`1` `or32`), and one PC branch (`1` `add32` and `1` `sel32`): `fin_step_xor32 = G * 299` (`xor[32]`, cap `32`), `fin_step_and32 = G * 75` (`and[32]`, cap `32`), `fin_step_or32 = G * 11` (`or[32]`, cap `32`), `fin_step_not32 = G * 1` (`not[32]`, cap `0`), `fin_step_add32 = G * 264` (`add[32]`, cap `154`), `fin_step_eq32 = G * 2` (`equal[32]`, cap `63`), `fin_step_ult32 = G * 1` (`unsigned_compare[32]`, cap `125`), and `fin_step_sel32 = G * 1` (`select[32]`, cap `96`), i.e. `53,323` Boolean gates per step (`52,380` of `RecProg` and `943` of the test, counter, and dispatch) and `G * 53,323 = 35783282231072151385671695209277186637824` Boolean gates in all (`1.270` kernel lane-steps per step; `0.2515%` of the total attack gates).
- **`fin_misc_*` and `fin_ext_*` (per event, per lane)**: lines 10-17 of `FIN_POOL` cost, per completed block (`<= Gb` wraps), `2` `add64`, `3` `eq64`, `1` `and64`, and `4` PC branches (dispatch tests of lines 10, 14, 16, and 17), and per distinguished edge (`<= 256`) the tag assembly (`1` `and32`, `1` `or64`, `1` `eq64`, `1` `sel64`) and `3` PC branches (lines 10, 14, and 17); the scan and insert themselves are charged in `table_*` (Section 5.4, `ts = tmax + 256`). Per lane (`<= 256` iterations and one final test): `1` `ult32` and `1` PC branch for the loop test, `1` `add32` and `1` `and32` for the lane index, `1` `add32` for the loop counter, `shl256(1, lane)` (`variable_logical_shift[256]`, cap `6137`), and extraction of the `256` planes (`256` `one-word-load256`, cap `0`, `256` `and256`, `256` `ne256`, and `256` `or32`; bit shifts are fixed, `0` gates); line 01 adds `1` `and32`. The `256` reads of `LANE_TID` are `LOAD_PACKED_2POW` calls charged in `table_meta_*` (`n_meta` above). Categories: `fin_misc_add32 = 4 * Gb + 1537` (`add[32]`, cap `154`), `fin_misc_sel32 = 4 * Gb + 1025` (`select[32]`, cap `96`), `fin_misc_add64 = 2 * Gb` (`add[64]`, cap `314`), `fin_misc_eq64 = 3 * Gb + 256` (`equal[64]`, cap `127`), `fin_misc_and64 = Gb` (`and[64]`, cap `64`), `fin_misc_or64 = 256` (`or[64]`, cap `64`), `fin_misc_sel64 = 256` (`select[64]`, cap `192`), `fin_misc_and32 = 513` (`and[32]`, cap `32`), `fin_misc_ult32 = 257` (`unsigned_compare[32]`, cap `125`), `fin_lane_vsh256 = 256` (`variable_logical_shift[256]`, cap `6137`), `fin_ext_ld256 = 65536` (`one-word-load256`, cap `0`), `fin_ext_and256 = 65536` (`and[256]`, cap `256`), `fin_ext_ne256 = 65536` (`not_equal[256]`, cap `511`), and `fin_ext_or32 = 65536` (`or[32]`, cap `32`).

### 5.5 Phase E (Word-Aligned Two-Pass Checkpoint Recovery `CK = 1` and Deterministic Trail Seeding via Static 32-Bit `RecProg`)

- On the first matching DP tag `(tid_a, tid_b)` (a DP is an EDGE `(y, F(y))` of the walk: `tap(y)` and the output predicate of `F(y)`, Section 6 item 1; the tag is taken from the state `F(y)`), `RECOVER_2PASS` (Appendix B.4) reuses `TABLE[0..25025]` directly as `chk_a[0..12512]` and `chk_b[0..12512]` (**1 exact aligned 256-bit word per checkpoint state**, stride `D_chk = ceil(cr / kchk) = 2991117798972214659496623416133` where `cr = 37424865900740349819621752182650479` and `kchk = 12512`). Pass 1 walks each trail at most `cr` steps (`<= 2 * cr` calls, storing `<= 25028` aligned 256-bit checkpoint words via `ST_CHK` on countdown); 14-level binary search + alignment loads `<= 64` aligned 256-bit checkpoint words via `LD_CHK` and runs `eval_at`; lockstep finds `(pa, pb)` (`rec_calls = 74900580804063227288454946963375219`). Including `n_slots = 133472` deterministic trail-seed evaluations (`_trail_seed_y8`) plus `2` seed recomputations gives `rec_calls_total = rec_calls + 133472 + 2 = 74900580804063227288454946963508693`.
- **Exact static 32-bit `RecProg` primitive breakdown (`639` ops, `52,380` Boolean gates/call, `0` `subtract32`, `0` dynamic addresses, `0` branches; verified under `Mach(check=True)` in `run_selftest`)**:
  1. Message schedule `W[16..39]`: `W[16..22]` (`7` words x `(2 xor32 + 2 add32)` = `14 xor32, 14 add32`, folding `CW_MSG[16..22]` directly) + `W[23]` (`4 xor32, 3 add32`) + `W[24..39]` (`16` words x `(4 xor32 + 3 add32)` = `64 xor32, 48 add32`) = `82 xor32, 65 add32`.
  2. Folded Rounds `8..11` (using fixed `VAR384 = 102` flags `mode=0, fe5=1, fa5=1, r9=0, fr9=0, fa6=0`): `a8 = w8 ^ 0x80000000` (`1 xor32`), `t1_9 = S1(e8) + w9` and `a9 = t1_9 + S0(a8)` (`4 xor32, 2 add32`), `ch10 = C ^ (e9 & (e8 ^ C))` (`2 xor32, 1 and32`), `t1_10` and `a10 = t1_10 + S0(a9) + (a9 & a8)` (`4 xor32, 1 and32, 5 add32`), `p_a9a8 = a9 ^ a8`, `p_prev = a10 ^ a9`, `maj11 = a9 ^ (p_prev & p_a9a8)` (`3 xor32, 1 and32`), `ch11`, `t1_11`, `a11` (`6 xor32, 1 and32, 5 add32`) = `20 xor32, 4 and32, 12 add32`.
  3. Rounds `12..33` (`22` rounds) + Stage-1 taps + `s0c(a32)`: each round executes `ch` (`2 xor32, 1 and32`), cached-XOR `p_cur = a ^ b` and `mj = b ^ (p_cur & p_prev)` (`2 xor32, 1 and32`), `S1(e)` and `S0(a)` (`4 xor32`), and `t1, t2, e_new, a_new` (`7 add32`) -> `176 xor32, 44 and32, 154 add32`; for rounds `13, 14, 15`, splitting `t1 = t1_pre + (K40[t] - ct_t)` (`t1_pre` adds compile-time constant `ct_t` inside the `4` `add32`s) reads the carry bit `tb_t = (((t1_pre & mk_j) + (rem_t & mk_j)) >> j) & 1` directly with `0` `subtract32` (`+2 add32, +2 and32` per tap round, plus `2 xor32` for `iv = 1` in rounds `13, 15` and `2 and32` to AND `tb_13 & tb_14 & tb_15` -> `+2 xor32, +8 and32, +6 add32`); in round `33`, `s0c = S0(a) ^ (ror32(a, 2) & PM)` (`+1 xor32, +1 and32`) -> `179 xor32, 53 and32, 160 add32`.
  4. Round `34`: `ch, S1, t1_34, e34, Q34 = t1_34 + ((a ^ b) & c)` = `5 xor32, 2 and32, 6 add32`.
  5. Rounds `35..39`: Round `35` forms `t1_35_raw` (using compile-time constant `K40[35] - delta35`) and `e35 = a31 + (t1_35_raw + delta35)` (`4 xor32, 1 and32, 6 add32`); Round `36` forms `e36` (`4 xor32, 1 and32, 5 add32`); Round `37` forms `V9 = (a33 + e33) + (ch + (K40[37] + w37))` first and then `e37 = V9 + S1(e36)` (`4 xor32, 1 and32, 5 add32`, `0` `subtract32`); Round `38` forms `X38 = (e34 + (~e37 & e35)) + w38` (`1 not32, 1 and32, 2 add32`); Round `39` forms `z39 = e35 + w39` (`1 add32`) = `12 xor32, 4 and32, 1 not32, 19 add32`.
  6. Output permutation `a32p_i = a32_{5i mod 32}`: since `(5i - i) mod 32 = 4(i mod 8)`, all `32` bits partition into `8` rotation classes `r = 0..7`, evaluated as `OR_{r=0..7} (ror32(a32, 4r) & (0x01010101 << r))` = `8 and32 + 7 or32` (`480` gates vs `2,016`, rotations are `0`-gate wiring).
  - Summing items 1–6: `298 xor[32]` (`9,536` gates), `71 and[32]` (`2,272` gates), `7 or[32]` (`224` gates), `1 not[32]` (`0` gates), `262 add[32]` (`40,348` gates), `0 subtract[32]` -> **`639` ops, `52,380` Boolean gates/call**. Charged categories: `rec_xor32 = 74900580804063227288454946963508693 * 298`, `rec_and32 = 74900580804063227288454946963508693 * 71`, `rec_or32 = 74900580804063227288454946963508693 * 7`, `rec_not32 = 74900580804063227288454946963508693 * 1`, `rec_add32 = 74900580804063227288454946963508693 * 262`. The `RecProg` calls of `FIN_POOL` (Section 5.4a) are charged separately in `fin_step_*`.
- **Exhibited 256-bit word-aligned checkpoint loads/stores (`ST_CHK` `<= 25028` times, `LD_CHK` `<= 64` times, Appendix B.4)**: `rec_chk_st256 = 25028` (`one-word-store256`, cap `0`), `rec_chk_ld256 = 64` (`one-word-load256`, cap `0`), `rec_chk_or256 = 175196` (`7` `or[256]` per `ST_CHK` packing 8 words at compile-time fixed shifts `0,32..224`, cap `256`), `rec_chk_and32 = 512` (`8` `and[32]` per `LD_CHK` unpacking 8 words, cap `32`), plus bounds checks/addressing (`2 add[32], 1 ult[32], 1 sel[32]` per load/store) included in `rec_ctrl_K` below.
- **Complete Lowered Recovery Control Aggregate (`rec_ctrl_K`, Appendix B.4, `worst_case`, `integer_caps_by_width` `add` width `64` = `314`)**: Every non-`RecProg`, non-checkpoint-word operation of `RECOVER_2PASS` (nested 3-level `WALK_P1` × 2, `IS_DP_EDGE`, `ADD128`/`ADD128_1`/`SUB128`/`SUB128_1`/`ULT128`/`EQ8`, `2x DIVMOD128`, `<= 15` `EVAL_AT_QR` calls with cached `xa_lo`, `<= 14`-level binary search, `<= D_chk + 2` lockstep pairs, `ST_CHK`/`LD_CHK` address & bounds checks, and `BUILD_128B_MSG` + `EQ8(Ha, Hb)`) is completely lowered in Appendix B.4 exclusively into covered old-word-RAM primitives with single-op cap `<= add64 = sub64 = 314` (zero `udiv`/`urem`/`mul`/`vsh`). Summing exact worst-case per-stage primitive bounds from Appendix B.4 (`N_P1 = 2 * cr = 74849731801480699639243504365300958`, `N_BS = 15 * D_chk = 44866766984583219892449351241995`, `N_LS = D_chk + 2 = 2991117798972214659496623416135`, `N_GH = 2 * kchk * (D_hi + 1) = 4057612091473984`): `16 * N_P1 + 16 * N_BS + 32 * N_LS + 32 * N_GH + 1,048,576 = 1198409292865011636745122738342219632` fixed-width integer primitives, each priced at `integer_caps_by_width add/64 = 314`.

### 5.6 Phase F (Exhibited Deterministic Offline Preprocessing `O1 + O2`, `preprocessing_log2 = 49.33`)

- `target_compressions`: `4294967312` (`2^32 + 16`) literal 40-step SHA-256 compressions (`N = 69,058` gates each): `4294967296` compressions for `OFFLINE_MINE_B0` (`idx in [0, 2^32)`, Appendix B.1), `1` compression for setup `CV_1 = compress40(IV, B_0)`, `6` compressions for final complete 3-block verification of the emitted 128-byte pair `(M_a, M_b)`, plus `9` spare margin.
- **Phase O1 (`preproc_b0_K`, `OFFLINE_MINE_B0`, Appendix B.1, `< 16 KiB` RAM, `program_enforced_limit`, `neutral_caps / K = 6,375`)**: Complete exhibited register-only primitive implementation scanning `idx in [0, 2^32)` × `vi in [0, 384)` (`1649267441664` variants) with explicit program-enforced budget guard `o1_ops < LIM_O1 = 6755399441121280` (`2^32 * 384 * 4,096 + 65,536` covered old-word-RAM primitives; exact single-block count verified under `Mach(check=True)`: `1,162,378` ops across `384` variants = `3,027.03` ops/variant `<= 4,096`, `o1_ops` overhead `+4`/variant `= 3,031 <= 4,096`).
- **Phase O2 (`preproc_compile_K`, `COMPILE_KERNEL`, Appendix B.0 + B.2, `935,360` B 256-Bit Word-Aligned RAM `<< 2^20` B, `worst_case`, `neutral_caps / K = 6,375`)**: Complete flat-array old-word-RAM implementation of Pass 0 (`INIT_O2_RAM` zero/sentinel init + `r16/r23/cin35` argmin loops), Pass 1 (`EMIT_WALK_B_40R`, pure append-only DAG builder with explicit hard cap `n_ops < 44000`, zero CSE table, zero dead-node compaction pass since `all(u > 0 for u in uses[411:])`, and every wire vector and temporary stored in aligned `WIRE[0..591]` accessed exclusively via `W_GET_I`/`W_SET_I` = Appendix B.0 `LOAD_PACKED_2POW`/`STORE_PACKED_2POW`), Pass 2 (`ALLOC_PASS2`, zero-move best-fit register allocator over `n_ops < 44000` nodes with explicit lowered branchless `FLM_SET`/`FLM_CLR`/`FLM_TEST` primitives over two 256-bit `free_lo_mask`/`free_lo_mask2` words for the `411` in/out slots), and Pass 3 (`EMIT_FLIPS`, `411` iterations). Every called helper, array access, and parameter-argmin loop is 100% lowered into covered old-word-RAM primitives (max single-op cap `variable_logical_shift[256] = 6,137 <= 6,375 = K`, zero `udiv`/`urem`/`mul`, zero surrogate guard counter). The explicit per-pass worst-case primitive derivation in Appendix B.2.4 sums `131,072` (Pass 0) `+ 16,777,216` (Pass 1) `+ 545,620,000` (Pass 2) `+ 16,384` (Pass 3) `= 562,544,672 <= 1,073,741,824 = 2^30` (`ceil_power_of_two(30)`, `>1.9x` worst-case headroom) covered old-word-RAM primitives.
- **Combined Phase F Preprocessing Total**: `4294967312 * 69,058 + 6755399441121280 * 6,375 + 1073741824 * 6,375 = 43065974884104920096` Boolean gates = `log2(43065974884104920096 / 60,998) = 49.326708 <= 49.33` canonical complete-hash equivalents (`preprocessing_log2 = 49.33` in `claim.json`, fully included in `B_gates`). Note that Phases O1 and O2 exhaust all preprocessing: the walk-schedule hyperparameters `(Tp = 2060, B = 1319410838571830958234999133759181586, Gb = 156244859327281005569792378, H1_CAP = 83122882830025350368804945426828440, H2_CAP = 1288487147042803670151366341561701, H3_CAP = 325260, cr = 37424865900740349819621752182650479, D_chk = 2991117798972214659496623416133, c_age = 61944605628811613494546348440249068)` are fixed public algorithm specification constants baked directly into the `2,048` B scalar ROM (`mem_scalars`), following from the formulas of Sections 4–6 and `NW = 25,026`, encoding no collision data, and are NOT computed by a preprocessing search.

## 6. Success Probability Analysis: Fixed-Target Coin Space, Idealized Random-Mapping Theorem (Lemma 2A), and Exploratory Transfer Heuristic `H1-random-walk-tail`

**1. Required Fixed-Target Algorithmic Coin Space (`P_alg`)**: In strict compliance with `benchmark.cost_model.probability_space` (*fresh independent algorithmic coins, fixed selected target*), the target `sha256-r40` (and thus `WalkB: {0, 1}^256 -> {0, 1}^256`) is **fixed and deterministic**. At online attack start, the bounded gate-RAM algorithm `A` draws a fresh 256-bit uniform random base seed `seed8 ~ Uniform({0, 1}^256)` via the `0`-gate `RAND` oracle (`independent-uniform-random256`), and initializes trail `tid in {0, ..., n_slots - 1}` at `seed(tid) = WalkB(seed8[0] ^ tid, seed8[1..7])` (`_trail_seed_y8`); if the batch loop ends in status `DONE`, `FIN_POOL` draws one further uniform byte `off` from the same oracle (item 11), so the algorithmic coin is the pair `(seed8, off)` of `264` bits and `seed8` stands for this pair below wherever the coin is meant. For ANY fixed deterministic map `f: {0, 1}^256 -> {0, 1}^256`, the true algorithmic success probability over fresh algorithmic coins is the well-defined scalar fraction `P_alg(f) := Pr_{(seed8, off) ~ Uniform({0, 1}^256 x {0, ..., 255})}[A^f(seed8, off) outputs a valid distinct 128-byte collision] in [0, 1]`. **Important mathematical distinction**: for fixed `f = WalkB` and a coin `(seed8, off)`, the entire execution transcript is a deterministic function of the coin and has support at most `2^264`; we therefore **never** claim that fixed `WalkB` literally produces independent uniform outputs under `seed8`. Instead, we separate the exact theorem in the idealized random-mapping reference space `(F, seed8)` (Lemma 2A) from the single declared exploratory transfer heuristic `H1-random-walk-tail` below.

**2. Idealized Random-Mapping Reference Space `(F, seed8)` and Fubini Identity**: Consider the standard van Oorschot-Wiener (J. Cryptology 1999) reference experiment on the **product probability space `(F, seed8)`**, where `F ~ Uniform({0, 1}^256 -> {0, 1}^256)` is an idealized uniform random mapping (support size `(2^256)^(2^256)`) drawn independently of `seed8 ~ Uniform({0, 1}^256)` (and of the byte `off` of item 11), and our exact same bounded algorithm `A^F(seed8)` calls `F` in place of `WalkB`. On this product space `(F, seed8)`, distinct fresh (previously unqueried) calls to `F` genuinely return conditionally independent `Uniform({0, 1}^256)` values, so all birthday, geometric-delay, and adaptive filtration MGF bounds in Lemma 2A hold as **exact unconditional theorems** yielding `P_ideal := Pr_{F, seed8}[A^F(seed8) succeeds]`. Moreover, by **Fubini's theorem**, `P_ideal = E_F[P_alg(F)]`: the idealized random-mapping bound is literally the exact expectation of the fixed-target algorithmic success probability `P_alg(F)` across all maps `F: {0, 1}^256 -> {0, 1}^256`.

**3. Declared Exploratory Transfer Heuristic (`H1-random-walk-tail`, sole score-critical heuristic)**: Because `sha256-r40` is a concrete fixed cryptographic hash function, proving `P_alg(WalkB) >= 0.39` unconditionally without an unproven cryptographic assumption on 40-round SHA-256 is an open problem shared by all generic van Oorschot-Wiener collision attacks. Under `lane = exploratory`, we declare the **scalar event-probability transfer hypothesis** `H1-random-walk-tail`: namely, that the fixed deterministic 40-round SHA-256 map `WalkB` behaves as a typical member of the function ensemble with respect to this collision-finding event up to at most a `0.002%` multiplicative collision-hazard deficit, i.e., **`P_alg(WalkB) >= P_ideal(eps = 0.00002) >= 0.390000001000 >= 0.39`**. This heuristic makes a macroscopic scalar inequality claim on `P_alg(WalkB) in [0, 1]` in the required fixed-target probability space of one algorithmic coin, without asserting impossible multi-output independence within a `2^264`-element sample space.

**Lemma 2A (Unconditional Lower Bound on `P_ideal` in the Idealized Random-Mapping Product Space `(F, seed8)`)**: For the fixed public algorithm specification constants `s1 = 12, s2 = 7, Tp = 2060, B = 1319410838571830958234999133759181586, Gb = 156244859327281005569792378, tmax = 133209, CMAX = 7, KR = 14.5, KAPPA = 24, H1_CAP = 83122882830025350368804945426828440, H2_CAP = 1288487147042803670151366341561701, H3_CAP = 325260` baked into the `2,048` B scalar ROM (`mem_scalars`), the idealized random-mapping success probability `P_ideal = Pr_{F, seed8}[A^F(seed8) succeeds] = E_F[P_alg(F)]` satisfies:

```text
P_ideal >= P_KF - P_same - P_2nd_cycle - P_active_delay - P_rec - P_any_cut - P_key - P_table - P_seed - P_edge - P_fin1 - P_fin2 - P_fin3 - P_h1 - P_h2 - P_h3
```

where `P_KF` is the success mass of the first collision over the kernel slices and the slices of the finishing pool, one summation by parts with nonnegative coefficients (item 11(iii); without a finishing pool it is the sum of item 1), and `P_fin1`, `P_fin2`, `P_fin3` are the three charges of item 11(iv).

**Proof of Lemma 2A (In Product Space `(F, seed8)` — Exhaustive Event Decomposition + Adaptive Filtration MGF Domination)**:
1. **Exact Summation-by-Parts Birthday Collision-and-DP Term**: In `(F, seed8)`, let `S(t) = prod_{j=0}^{256*t - 1} (1 - j / 2^256)` be the exact probability that the first `256 * t` step evaluations of `F` contain no collision of any kind. Since `1 - x <= exp(-x)`, `S(t) <= U(t) := exp(-(256*t)*(256*t - 1) / 2^257)`, so `1 - S(t) >= 1 - U(t)` for every `t`. Partition `[0, B]` into `M` slices `0 = t_0 < t_1 < ... < t_M = B` (`50` coarse slices on `[0, B - 14*L]` and `350` fine slices on `[B - 14*L, B]`) and set `w_k = min(1, (1 - theta)^(B - t_k - 1))` (the exponent is shifted by one step because the first edge out of the merge point gets no credit, see the edge structure below). When the first collision occurs at batch `T in (t_{k-1}, t_k]` between two distinct trails `A != B` (after excluding `E_same`, `E_2nd_cycle`, `E_active_delay`, `E_any_cut`, and `E_seed` below), trail `A` has already terminated at a DP `D` (since `E_any_cut` did not occur) or reaches `D` via fresh queries of `F`, and the remaining forward distance from the collision point `x*` to `D` is dominated by `1 + Geom(theta)` under `F` (the first edge out of `x*` has the hazard `a_{x*} theta'` of the edge structure below, `theta' = 2^12 theta`, and gets no credit; every later edge is an independent `Bernoulli(theta)` DP trial), so hitting `D` by batch `B` has probability `>= 1 - w_k`. By exact summation by parts (`w_M = 1`):
   `P(coll AND DP by B) >= sum_{k=1}^{M} (S(t_{k-1}) - S(t_k)) * (1 - w_k) = sum_{k=1}^{M-1} (1 - S(t_k)) * (w_{k+1} - w_k) >= sum_{k=1}^{M-1} (1 - U(t_k)) * (w_{k+1} - w_k)`.
   **Edge-based DP structure (used by every item below).** A distinguished point is detected on an EDGE `(y, F(y))`: it is a DP edge iff `tap(y) = 1` (Section 3.2 item 6: a function of the input point `y`, equal to `1` with probability exactly `2^-12`, independently of the words `Y[0..4]` of `y`) and `P_out(F(y))` holds (`F(y)[0] >> 12 = 0x7F`, `F(y)[1] = F(y)[2] = 0`, `F(y)[3] & 0x03FFF000 = 0` and `(F(y)[3] & 0xFFF) < Tp`: a function of `Y[0..3]` of `F(y)` alone, with probability `theta' = Tp * 2^-110`). Every point `u` produced by a fresh evaluation of `F` is uniform in `{0, 1}^256` and carries the two bits `a_u = tap(u)` and `c_u = P_out(u)`; they are independent (conditionally on `Y[0..4]` of `u` the bit `a_u` is Bernoulli(`2^-12`) and `c_u` is a function of `Y[0..3]`), and independent of the past and of all other fresh points. The DP indicators `Z_j = a_{u_j} c_{u_{j+1}}` of consecutive edges of a trail are therefore independent Bernoulli(`theta`) variables with `P(Z_j = 1) = 2^-12 * theta' = Tp * 2^-122 = theta` (functions of the disjoint families `{a_{u_j}, c_{u_{j+1}}}`), exactly as for point-based DPs, except for the first edge after a point whose tap bit is already known (the merge point of this item), which is the shift of `w_k` above. The same two-bit structure gives the adaptive moment bounds of item 8 (thinning).
   Evaluated in 60-digit Decimal arithmetic by the external proof-verification checker `certify_plan` in `experiments/r40_walkb.py` (strictly outside the charged gate-RAM attack), this yields `1 - P_no_coll = 0.388989824060354` and effective delay loss `P_delay = 0.001201340342281`; the finishing pool of item 11 replaces the kernel sum `sum_{k=1}^{M-1} (1 - U(t_k)) (w_{k+1} - w_k) = (1 - U(B)) - P_delay` by the combined sum `P_KF = 0.390102007019111` (`ubar = 0.018014079363224`).
2. **Same-Trail Self-Collision / DP-Free Cycle Exclusion (`P_same`)**: Explicitly excludes the failure mode in which ANY of the `<= n_slots` trails collides with one of its own earlier states before hitting a DP (entering an already-traversed DP-free cycle with no fresh Bernoulli DP trials and no stored endpoint pair). Non-circular proof in `(F, seed8)`: along any trail `r`, at step `k >= 0`, conditioned on no prior DP and no prior self-collision, `x_1, ..., x_k` are `k` distinct non-DP states (probability `<= (1 - theta)^k`) and `x_k` is fresh, so `P(F(x_k) in {x_0, ..., x_k}) = (k + 1) / 2^256`. Summing over `k = 0..infty` gives `(1 / 2^256) * sum_{k=0}^infty (k + 1) * (1 - theta)^k = L^2 / 2^256` per trail. Union bound over all `<= n_slots = 133472` trails started during the entire run yields **`P_same <= n_slots * L^2 / 2^256 = 7.678842845697050e-6`**.
3. **Post-Collision Second-Collision / Cycle Exclusion (`P_2nd_cycle`)**: Explicitly excludes the event that after the first collision at `(T, x*)` between distinct trails `A != B`, the forward continuation from the current head of `A` hits ANY of the `<= E + G` (`E = 256 * B`, `G` the pool of item 11) previously visited states before reaching a DP. At step `k >= 0` along the fresh continuation of `F`, survival without prior DP or second collision is `<= (1 - theta)^k` and hitting any of `<= E + G + k` visited states has probability `<= (E + G + k) / 2^256`. Summing `k = 0..infty` yields **`P_2nd_cycle <= ((E + G) * L + L^2) / 2^256 = 7.543947695003209e-6`**. On the complement of `E_same U E_2nd_cycle`, the first collision is strictly cross-trail (`A != B`) and the merged trajectory never cycles before reaching a DP.
4. **Active-Other-Trail Extra Lag Exclusion (`P_active_delay`)**: If the first collision at batch `T` hits another currently active (unfinished) trail `A != B` whose head is `Delta <= a_{T, l'}` steps ahead of `x*`, trail `B` arrives at the shared DP `Delta` batches after trail `A` (at `T + R + Delta`). For any fixed batch `T = B - m`, lane `l`, and other lane `l' != l`, `a_{T, l'}` satisfies `P(a_{T, l'} = a) <= theta*(1 - theta)^a` (`a < T`) and `P(a_{T, l'} = T) = (1 - theta)^T`, independently of future fresh queries of `F` (`R ~ Geom(theta)`). Summing `a * P(a_{T, l'} = a) * (1 - theta)^{max(0, m - a)}` over `a >= 1` and then over all `m = 0..B-1` yields `< 4 * L^2`. Union bound over all `256 * 255` ordered lane pairs gives **`P_active_delay <= 4 * 256 * 255 * L^2 / 2^256 = 1.502262230181921e-5`**. With the finishing pool of item 11 the failure of a first collision with a partner `A` that is still active at batch `T` is bounded by two events (`v = 1 - theta`): (a) the lag event `R + Delta > m` of the sum above, which the pool can only make less likely and whose total is `sum_{m >= 0} sum_{a >= 1} a * theta * v^a * v^{(m - a)^+} = (2 v + v^2) L^2 = 3 L^2 - 4 L + 1` per ordered pair of lanes, and (b) `A` itself still unfinished at batch `B` (both trails would then need the pool), whose total is `sum_{m >= 0} sum_{a >= 1} a * theta * v^a * v^m = (L - 1) * L`. Together `4 L^2 - 5 L + 1 < 4 L^2` per ordered pair, the bound used above. Collisions with an active partner are credited in items 1 and 11 with the same weight as all others and charged here: on them the failure probability is at most the sum of (a) and (b), neither of which uses the pool, and on all other first collisions it is at most `w_k * ubar` (item 11(ii)), so the total failure mass is at most the sum of the two.
5. **Unconditional Recovery Length Cap (`P_rec`)**: By union bound over the two length-biased colliding trails exceeding `cr = ceil(14.5 * L) = 37424865900740349819621752182650479` (dropping `(1 - P_no_coll)` for an unconditional upper bound), **`P_rec <= 2 * (1 - theta)^(cr - 1) * (1 + (cr - 1) * theta / (1 - theta)) = 0.000015634777540`**.
6. **Zero-Age-Cut Event (`P_any_cut`)**: With `KAPPA = 24` (`c_age = ceil(24 * L) = 61944605628811613494546348440249068`), union bound over ALL `<= n_slots` trails bounds the probability that EVEN ONE trail in the entire run reaches `c_age` by **`P_any_cut <= n_slots * (1 - theta)^c_age = 5.038747578940197e-6`**. On its complement, zero age cuts occur (`CMAX` never triggers, and every earlier finished trail terminated cleanly at a DP).
7. **False 48-Bit Key Match (`P_key`)**: Tags are `48` bits of the DP state (the planes `Y[4]_{0..15}` and `Y[5]_{0..31}`, which the DP predicate does not constrain) and a tag value `0` is replaced by `1` (`0` marks an empty slot), so two distinct DP states have equal normalised tags with probability at most `2^-48 + 2 * 2^-96 = 2^-48 (1 + 2^-47)` (a DP ends its trail, so the tap bit of a DP state itself is never used, and its tag planes are uniform and independent of those of every earlier DP); the union bound over all `binom(tmax + 256, 2)` stored trail pairs (the finished kernel trails and the at most `256` trails inserted by `FIN_POOL`) in the 48-bit nonzero-tag table gives **`P_key <= (tmax + 256)*(tmax + 255) / 2^49 * (1 + 2^-47) = 3.164184072090870e-5`**. On its complement, the first matching tag is guaranteed to be a true DP collision.
8. **Adaptive Filtration & MGF Supermartingale Coupling for Table Overflow (`P_table`) and All Filter Caps (`P_h1, P_h2, P_h3`) — Zero Batch-Independence Assumption**: Working strictly in the product space `(F, seed8)`, lane merges, DP terminations, restarts, and repeated states are adaptive, so we do NOT assume batch indicators are independent across batches. Instead, we prove exact Binomial Chernoff tails via sequential filtration + multiplicative MGF supermartingale domination: (i) *Adaptive merge count `C_tot <= 60`*: let `G_{j-1}` be the sigma-algebra generated by `seed8` and all `F`-outputs revealed prior to the `j`-th step evaluation (`j = 1..E`, `E = 256 * B`), and let `M_j in {0, 1}` indicate that evaluation `j` queries a fresh input whose `F`-output collides with a previously visited state. Conditioned on `G_{j-1}`, `P(M_j = 1 | G_{j-1}) <= (j - 1) / 2^256 < E / 2^256 =: q_c` almost surely (being `0` whenever evaluation `j` is non-fresh). By induction on `E` (conditioning on `G_{E-1}` bounds the last factor by `1 - q_c + q_c * exp(lambda)`), `E[exp(lambda * sum_{j=1}^E M_j)] <= (1 - q_c + q_c * exp(lambda))^E` for all `lambda > 0`, so `C_tot <=_st Bin(E, q_c)` (`mu_c = E^2 / 2^256 < 1.0`), giving `P(C_tot > 60) < exp(-150) < 10^-65` (asserted in `certify_plan`). (ii) *Per-trail fresh filter bounds*: along any trail `r in {1..n_slots}` on the complement of `E_same U E_any_cut`, let `H_{r,i-1}` be the history before step `i < c_age` of trail `r`; the filters are the tap filter (`s = 12`: the fresh point `u_i` of step `i` has `a_{u_i} = 1`), the tap filter with the first `7` output predicate planes (`s = 19`) and the complete predicate (`s = 110`: tap and all `98` zero/one planes); for `s = 12` the indicator `U_{r,i}` satisfies `P(U_{r,i} = 1 | H_{r,i-1}) = 2^-12` a.s., and for `s in {19, 110}` the indicator `U_{r,i} = a_{u_{i-1}} c^{(s)}_{u_i}` is the product of the tap bit of the previous point and `s - 12` output predicate bits of the fresh point `u_i`; the thinning potential `R_i = exp(lambda sum_{j<=i} U_{r,j}) (1 + a_{u_i} 2^{-(s-12)} (e^lambda - 1))` then satisfies `E[R_i | H_{r,i-1}] = R_{i-1} (1 + 2^-s (e^lambda - 1))`, because `a_{u_i}` and `c^{(s)}_{u_i}` are independent Bernoulli bits independent of `H_{r,i-1}`. In all three cases `E[exp(lambda sum_{i<c_age} U_{r,i})] <= (1 + 2^-s (e^lambda - 1))^{c_age + 1}`, the moment generating function bound of `Bin(c_age + 1, 2^-s)`, so the Chernoff bounds of that binomial apply to `sum_{i<c_age} U_{r,i}` (the one extra count is the tap factor of the seed point; replacing `c_age` by `c_age + 1` changes the exponents checked below by less than `10^-30`). Chernoff + union bound over all `n_slots = 133472` trails certifies (failure `< 10^-80`) that no trail exceeds `M_1 = ceil(1.5 * c_age / 2^12)`, `M_2 = ceil(2 * c_age / 2^19)`, or `M_3 = 256` fresh filter hits. (iii) *Adaptive batch-level MGF supermartingale for `H1_CAP, H2_CAP, H3_CAP` and `DP_actual`*: for each batch `t in {1..B}`, let `F_{t-1}` be the filtration generated by `seed8` and all `F`-outputs revealed before batch `t`, and let `k_t in {0, ..., 256}` be the `F_{t-1}`-measurable count of distinct fresh inputs among the 256 lanes in batch `t`. Let `Y_t^(r) in {0, 1}` indicate that at least one of the `k_t` fresh lanes of batch `t` (the lanes whose input point is fresh; the other lanes re-traverse visited points and are charged separately below) triggers the `r`-bit filter (`r in {12, 19, 110}`): the tap bit `a_{l,t}` of the lane's input point, together with the first `r - 12` output predicate bits `c^{(r)}_{l,t}` of its output point for `r > 12`, so `Y_t^(r) = max_{l fresh} a_{l,t} c^{(r)}_{l,t}` for `r > 12` and `Y_t^(12) = max_{l fresh} a_{l,t}`, which is `F_{t-1}`-measurable. The inputs of batch `t` are the fresh outputs of batch `t - 1` and the fresh seed points created by the restarts that follow it; the predicate bits are those of the outputs of batch `t`; for every fresh point the pair `(a, c^{(r)})` consists of independent bits with probabilities `2^-12` and `2^{-(r-12)}`, independent of everything revealed before the point was created (a point is non-fresh only if it equals a visited state, an event counted in `C_tot`; conditioning on freshness changes the law of its bits by at most `E / 2^256 < 10^-38`). Put `g_t = E[exp(lambda Y_t^(r)) | F_{t-1}]` (`g_t = exp(lambda Y_t^(12))` for `r = 12`; for `r > 12` `g_t = 1 + (e^lambda - 1)(1 - (1 - 2^{-(r-12)})^{n_t})`, with `n_t` the `F_{t-1}`-measurable number of lanes whose input point is fresh with `a = 1`) and `R_t = exp(lambda sum_{tau<=t} Y_tau^(r)) g_{t+1}`. Condition first on `F_{t-1}` and on all output-predicate bits of batch `t`: they fix `Y_t^(r)` given `F_{t-1}`, the DP stops and the restarts of batch `t` and with them the number `k'` (at most `256`) of fresh points that are inputs of batch `t + 1`; the tap bits of these points are independent Bernoulli(`2^-12`) given this conditioning, so `E[g_{t+1} | F_{t-1}, predicate bits] = 1 + (e^lambda - 1)(1 - (1 - 2^{-r})^{k'}) <= 1 + (e^lambda - 1) p_r` with **`p_r := 1 - (1 - 2^-r)^256`** (the identity `E[(1 - 2^{-(r-12)})^{n}] = (1 - 2^{-r})^{k'}` for `n ~ Bin(k', 2^-12)` is used; for `r = 12` the same value results from `E[exp(lambda Y_{t+1}^(12))]`), a bound that does not depend on the conditioning. Hence `E[R_t | F_{t-1}] <= (1 + (e^lambda - 1) p_r) exp(lambda sum_{tau<t} Y_tau^(r)) E[exp(lambda Y_t^(r)) | F_{t-1}] = R_{t-1} (1 - p_r + p_r e^lambda)`, regardless of adaptive merges, DPs, or restarts. Together with `E[g_1] = 1 + (e^lambda - 1) p_r` for the `256` initial seed points, induction gives `E[exp(lambda * sum_{t=1}^B Y_t^(r))] <= (1 - p_r + p_r * exp(lambda))^{B+1}` for all `lambda > 0`, proving the Chernoff bounds for `sum_{t=1}^B Y_t^(r)` with `Bin(B + 1, p_r)` without any independence assumption across batches. Identically, the thinning potential `R'_j = exp(lambda sum_{i<=j} Z_i) (1 + a_{u_{j+1}} theta' (e^lambda - 1))` of the DP indicators `Z_j = a_{u_j} c_{u_{j+1}}` gains the factor `1 + theta (e^lambda - 1)` per fresh evaluation, so the Chernoff bounds for `sum_{j=1}^E Z_j` hold with `Bin(E + n_slots, theta)` (the `n_slots` seed evaluations count as well; against the `Bin(E, theta)` used below this changes `P_table` and the filter exponents by less than `10^-33` in absolute value, which `P_edge` below covers). Every batch's total filter trigger indicator is at most `Y_t^(r) + (re-traversed lanes in batch t hitting the r-bit filter)`. On `{C_tot <= 60}`, each of the `<= 60` merges re-traverses a suffix of one `< c_age`-step fresh DP-terminated trail, adding at most `60` repeated DPs and at most `60 * M_k` filter triggers (`k = 1, 2, 3`). Therefore `DP_actual <=_st Bin(E, theta) + 60` yields **`P_table <= P(Bin(E, theta) > tmax - 60) + 10^-60 = 2.532322849938009e-9`** (for `mu = 130866.281412 < tmax - 60 = 133149`), and all three residual fresh filter margins `H1_CAP - 60*M_1`, `H2_CAP - 60*M_2`, `H3_CAP - 60*M_3` have verified exact MGF-Chernoff exponents `> 1,000` (`certify_plan`), bounding `P(C_tot > 60) + P(trail filter tail) + P_h1 + P_h2 + P_h3 <= 4e-60`. The finishing pool does not change these bounds: the at most `256` distinguished edges of `FIN_POOL` use the `256` slots reserved for the lanes that are active at batch `B` (`n_slots = tmax + 256 + 7`), and its table scans and inserts are charged for `ts = tmax + 256` trails in Section 5.4.
9. **Seed-Hit / Seed-Collision Degeneracy (`P_seed`)**: In `(F, seed8)`, landing on any of `<= n_slots` distinct trail seeds or any two seeds colliding at step 0 has probability **`P_seed <= n_slots * (E + G + n_slots) / 2^256 = 3.901155612244480e-34`**.
10. **Merge Point on the Output Predicate (`P_edge`)**: The edge-based DP flag of a lane depends on the tap bit of the lane's own predecessor. If two distinct trails merge at a point `z` (`z = F(a) = F(b)`, `a != b`) and `z` itself satisfies `P_out`, the arrival edges `(a, z)` and `(b, z)` may disagree (`tap(a) != tap(b)`): one trail stops at `z`, the other continues, and they end at different DPs. The merge value `z` is a fresh uniform point when it is first produced and satisfies `P_out` with probability `theta' = Tp * 2^-110`, independently of whether it is hit again later, and by the birthday bound the first collision hits one of the at most `E` produced points with probability `mu_c = E^2 / 2^256 < 1`, so **`P_edge <= mu_c * theta' < Tp / 2^110 = 1.586966274175082e-30`** (`mu_c` as in item 8). On its complement no arrival edge of the merge point is a DP edge and the two trails have identical edges from `z` on. This term also exceeds, by a factor `> 10^3`, the total effect of every first-edge and first-point correction on the other terms of this lemma.
11. **End-of-Run Finishing Pool `FIN_POOL` (Section 5.4a): Success Mass, Position Weights and the Charges `P_fin1`, `P_fin2`, `P_fin3`**: Notation: `v = 1 - theta`, `G = Gb * 2^32` the program-enforced pool (`Gb = 156244859327281005569792378`, `G = 260.000000000000 * L`), `E_B = E = 256 * B`, `N = 2^256`, `bcdf(n, j) = P(Bin(n, theta) <= j)`. If the batch loop ends in status `DONE`, `FIN_POOL` walks the `256` lanes in the cyclic order `lane = (off + li) mod 256` (`off` a byte drawn uniformly from the randomness oracle, independent of `F` and of every other coin) with at most `G` evaluations of `F` in all, each lane until its trail ends at a distinguished edge, and handles a distinguished edge exactly like Phase D (tag scan, insert at the reserved slot `tid` of the lane).
   (i) *Independence.* In `(F, seed8, off)` the evaluations of `F` are answered lazily: each evaluation returns a uniform value, independent of the past, whose marks `(a, c)` of item 1 are functions of the value; the value is a repeat of an earlier output with probability at most `(number of earlier outputs) / N` given the past, and conditioning on a new value changes the law of its marks by at most `(E + G) / N < 10^-38`, an effect of the kind already treated in item 8 and far below `P_edge` (item 10), which is not carried through the sums below (given the counts `x_c` of the four mark classes `(a, c)`, of sizes `n_c`, among the `E + G` answers, the probability that the answers are distinct is `prod_c prod_{j < x_c} (1 - j / n_c)`, and `x_c / n_c = (E + G) / N` in every class up to relative fluctuations of order `10^-17` while `sum_c x_c` is fixed, so it depends on the counts only at second order, `(E + G) / N`). On the event that all evaluations of `FIN_POOL` return new values, the DP indicators `Z_1, Z_2, ...` of its consecutive steps (lane after lane) are independent Bernoulli(`theta`) variables: within a lane by item 1, and across a lane boundary because the head point of the next lane is a previously produced point whose mark `a` has not been used by any DP test (its incoming edge used only its mark `c`). The lane at position `j` of the cyclic order is therefore finished within the pool iff the `j`-th DP occurs within the first `G` steps; with `u_j := bcdf(G - 1, j - 1)` (one step is withheld, because the first edge out of a merge point has no credit, as in item 1; `bcdf(G, j - 1) <= u_j`), `P(lane at position j unfinished) <= u_j`, and `ubar := (1/256) * sum_{j=1}^{256} u_j`.
   (ii) *Kernel-phase first collisions.* Let the first collision of the run occur at batch `T = B - d`, trail `B` in lane `l`, with a partner trail `A` whose DP is stored before `B` reaches `x*` (collisions with a partner that is still active at batch `T` are credited with the same weight and charged by `P_active_delay`, item 4, which covers their lag and the case that `A` is still unfinished at batch `B`). Let `R` be the number of steps from `x*` to the shared DP: by item 1, `P(R > r) <= v^(r - 1)` for every `r`, and `R` is a function of the marks of the points of the path of `A` after `x*`. `B` is unfinished at batch `B` iff `R > d`; then `l` is processed at some position `j` of the cyclic order, and `j` is uniform on `{1, ..., 256}` because the offset is uniform and independent of the kernel history, of `l` and of `R`. Let `Q` be the number of pool steps consumed by the `j - 1` lanes before `l`. Which lane is `l`, which trail is `A` and which output is repeated are decided by the addresses and by marks of points produced before batch `B`; given this selection `Q` keeps its law of (i), because it is a function of the marks `a` of the head points of those lanes (not used by any DP test so far) and of marks of points produced after batch `B`, on the complement of the events charged in `P_fin2` (a repeat among these evaluations), so `Q` is independent of `R`: `R` is determined by earlier answers, `Q` by later fresh answers and unused head marks, and the oracle returns every fresh answer independently of the past. `B` is finished by `FIN_POOL` iff `R <= d + (G - Q)^+`. Since this event is monotone in `R`, the unconditional tail of `R` suffices: `{R > d} and {R > d + (G - Q)^+}` is `{R > d + (G - Q)^+}`, so for `d >= 1` the probability that `B` stays unfinished is at most `E_Q[v^(d - 1 + (G - Q)^+)] = v^(d - 1) * bcdf(G, j - 1) <= v^(d - 1) * u_j` (the expectation is the probability that the `j`-th DP of the stream of (i) occurs after the `G`-th step), and for `d = 0` the first edge out of `x*` is the first step of the pool and has no credit, which gives `bcdf(G - 1, j - 1) = u_j`. Thus the weight of a first collision in kernel slice `k` is at least `v_k := 1 - w_k * ubar` (`v_M = 1 - ubar`).
   (iii) *Finishing-phase first collisions and the combined sum.* Let the first collision of the run be produced by the `s`-th evaluation of `FIN_POOL` (`1 <= s <= G`), the lane in progress being `B`. We credit only partner trails `A` that were completed in the kernel phase: `R` (the distance from `x*` to the DP stored by `A`) is then a function of the marks of kernel points and independent of the DP indicators of `FIN_POOL`. `FIN_POOL` performs step `s` iff fewer than `256` DPs occurred in its first `s - 1` steps, probability `rho(s) = bcdf(s - 1, 255)` (on the event that these steps return new values, the marks of their answers decide it); given the history, the answer of the `s`-th evaluation equals an earlier output with probability exactly `(E_B + s - 1) / N`, independently of the marks of the earlier answers, so the first collision is produced by evaluation `E_B + s` and the pool performs step `s` with probability `rho(s) * (S(E_B + s - 1) - S(E_B + s))` up to the effect of (i), and this is the probability used below; and `B` reaches the shared DP within the remaining `G - s` steps unless `R > G - s`, probability at most `v^((G - s - 1)^+)`. Put `s_i = floor(i * G / 240)` (`i = 0, ..., 240`), `f_i := min(1 - ubar, rho(s_i) * (1 - v^((G - s_i - 1)^+)))`: a first collision in the pool slice `(s_{i-1}, s_i]` has weight at least `f_i` (the weight `rho(s) * (1 - v^((G - s - 1)^+))` decreases in `s`, and the cap `1 - ubar` is never larger than the weight it replaces). The weights of the whole run, `v_1 >= ... >= v_M >= f_1 >= ... >= f_240`, are nonincreasing in time (the kernel weights decrease with `k` since `w_k` increases, and `f_1 <= 1 - ubar = v_M`). Let `e_j` be the number of evaluations at the end of slice `j` (`e_j = 256 * t_j` for the kernel slices `j <= M`, `e_{M+i} = E_B + s_i`) and `S` the survival function of item 1, `S <= U`. Since the probability that the first collision lies in slice `j` is `S(e_{j-1}) - S(e_j)`, summation by parts gives `P(success) >= sum_j (S(e_{j-1}) - S(e_j)) * v_j = sum_{j=1}^{M+239} (1 - S(e_j)) (v_j - v_{j+1}) + (1 - S(e_{M+240})) * v_{M+240} >= P_KF`, where `P_KF` is the same expression with `U` in place of `S` (every coefficient is nonnegative, so only the upper bound `S <= U` is used): `P_KF = ubar * sum_{k=1}^{M-1} (1 - U(t_k)) (w_{k+1} - w_k) + (1 - U(B)) * (v_M - f_1) + sum_{i=1}^{239} (1 - U(E_B + s_i)) (f_i - f_{i+1}) + (1 - U(E_B + s_{240})) * f_{240}`.
   (iv) *Charges.* (a) `P_fin1 := (G * 256 * (L + 1) + G * (G - 1) / 2) / N`: the target of a first collision in `FIN_POOL` is a previous output, and the previous outputs are partitioned into the points of trails completed in the kernel (credited in (iii)), the points of the trails that are still active at batch `B` (at most `256 * (age + 1)` points, with expectation at most `256 * (L + 1)` because the age of the current trail of a lane is dominated by a geometric variable: every earlier step of it was not a DP), the earlier outputs of `FIN_POOL` (at most `G` points) and the seed points (item 9); the second and the third class, which include the own trail of the lane in progress whose hit would also create a DP-free cycle, are counted as failures, each of the at most `G` evaluations hitting them with probability at most `(number of their points) / N`. (b) `P_fin2 := ((E_B + G) / N) * lambda * (256 * L^2 + (G + n_slots) * (L + 1))`, `lambda = 256 * E_B / N`, for the kernel-phase first collisions of (ii): the rescue depends on marks that are drawn after batch `B`, so a bound on the conditional probability of an interfering repeat given the kernel history cannot simply be multiplied by the delay mass; instead, for a first hit in batch `B - d` (probability at most `lambda`) whose trail is unfinished at batch `B` (probability at most `v^((d - 1)^+)`), every further new evaluation of another lane that can influence the rescue (a repeat of the lane of `B` along the path of `A` is the event of item 3; the repeat decision of an evaluation of another lane depends on its value only and is independent of the marks that decide whether `B` is unfinished; the `256 * d` evaluations of the batches after `T`, and the at most `G + n_slots` evaluations of `FIN_POOL` and of the lane seedings, there being at most `n_slots` trail starts in the run) is charged with the repeat probability `(E_B + G) / N`, and `sum_{d >= 0} v^((d - 1)^+) = L + 1`, `sum_{d >= 0} d * v^((d - 1)^+) = L^2`. For a first collision in `FIN_POOL` the only interference is a further repeat of the lane in progress along the stored path of `A`, which is the event of item 3. (c) `P_fin3 := G * (E_B + G) / N * (bcdf(cr - 1, 2) + bcdf(cr - 1, 1))`: the trail `B` of a first collision in `FIN_POOL` has three parts (its kernel age, the finishing walk before the hit, the replayed suffix of `A`) and `A` has two (age and suffix), each stochastically dominated by a geometric variable of parameter `theta` (the kernel age at batch `B` is the number of steps since the last restart of the lane, and each of them was not a DP edge; the finishing walk before the hit is a run of at most the steps of the lane in progress, by (i); the suffix is `R`; the three parts are functions of the marks of disjoint sets of points, the hit is chosen by its address, and the first edge at the merge costs one step, which the exponent `cr - 1` accounts for), so the recovery length cap `cr` of item 5 is exceeded with probability at most `P(Bin(cr - 1, theta) <= 2) + P(Bin(cr - 1, theta) <= 1)` per such hit.
   (v) *Other terms.* `P_same`, `P_any_cut`, `P_rec` and `P_table` keep their form (the trails of `FIN_POOL` are among the `n_slots` trails, their lengths are covered by the geometric bounds, no age cap is tested in `FIN_POOL`, and its at most `256` distinguished edges use the slots reserved for the lanes that are active at batch `B`), while `P_2nd_cycle`, `P_seed` and `P_key` count the `G` additional evaluations and the `256` additional tags (items 3, 7 and 9). Evaluated in 60-digit Decimal arithmetic by `certify_plan`: `ubar = 0.018014079363224`, `P_KF = 0.390102007019111`, `P_fin1 = 5.773860195353002e-6`, `P_fin2 = 7.502714089890650e-6`, `P_fin3 = 1.346593797452870e-7`.
12. **Certified Idealized Bound & Transfer to Fixed `sha256-r40`**: On the intersection of the collision-and-DP event (kernel phase or finishing pool) with the complements of all failure events above (items 2 to 10 and the charges of item 11), two distinct trails `A != B` collide at a non-seed state `x*` with distinct predecessors `pa != pb`, both reach their shared DP `D` by batch `B` or by the end of `FIN_POOL` with lengths `<= cr`, trigger the first tag match, and `RECOVER_2PASS` deterministically recovers `(pa, pb)` yielding distinct colliding 128-byte messages `B_0 || B_1(pa)` and `B_0 || B_1(pb)`. Subtracting all failure terms proves unconditionally in `(F, seed8)` that **`E_F[P_alg(F)] = P_ideal >= 0.390006032474441 > 0.390006`** and **`P_ideal(eps = 0.00002) >= 0.390000001000000 >= 0.39`** under a `0.002%` multiplicative hazard deficit. Applying the declared exploratory transfer heuristic `H1-random-walk-tail` yields **`P_alg(WalkB) >= P_ideal(eps = 0.00002) >= 0.39`** for fixed `sha256-r40` over `seed8 ~ Uniform({0, 1}^256)` (Q.E.D.).

### 6.1 Hazard-Deficit Sensitivity Audit (0.002% Deficit Buffer Built In)

For the fixed public algorithm specification constants `(Tp = 2060, B = 1319410838571830958234999133759181586, Gb = 156244859327281005569792378)` baked into the scalar ROM (`mem_scalars`, independently verified to 60 decimal digits by the external proof-verification checker `certify_plan` outside the charged attack), the claimed `success_probability = 0.39` remains certified under a full `0.002%` multiplicative collision-hazard deficit (`eps = 0.00002`), but the margin is thin: the same checker (`sens["0.00003"]`) gives `P_F(eps = 0.00003) = 0.389996985240 < 0.39`, so a hazard deficit above about `0.002%` would put the certified lower bound below the claimed `0.39`:

| Hazard deficit `eps` | Certified `P_F(eps)` | vs. `0.39` target |
| ---: | ---: | --- |
| `0.00` (ideal) | `0.390006032474` | **`+0.000006` above `0.39`** |
| `0.00002` | `0.390000001000` | **`>= 0.39` (certified)** |
| `0.05` | `0.374739479494` | `-0.015260` |
| `0.10` | `0.359090783974` | `-0.030908` |
| `0.25` | `0.309754983387` | `-0.080243` |


## 7. Empirical Verification Summary

Two isolated organizer experiments (`experiments/manifest.json`) execute `experiments/r40_walkb.py` under deterministic SHA-256 seeds:
1. `r40-walkb-n10`: Trial 0 executes the full deterministic self-test (`mine_b0_prefix(3817273230, 1)` exact `coupled_cost = 1,023`, `256/256` bit-sliced lane parity vs complete 128-byte FIPS 180-4 `sha256-r40`, exact `PH = 41,991` / `REGISTERS = 1,384` / `0` moves / `183,808` B program image with SHA-256 `985ac1b9e5ff39aebfca668cf2e6fc36ba8ab2e5f3a11acf4b47c4835a5b67b1`, exact static 32-bit `RecProg` parity and `52,380`-gate count in `639` ops with `0` `subtract32`, `0` dynamic addresses, and `0` branches, 3-step chained parity, tap-plane parity, planted-lane stage logic, and finishing-pool tests (Section 3.3 item 5 (v), (vi), and (vii)), `Mach(check=True)` bounded search loop + metered `_set_lane_256`/`_get_bits_256` compliance, `20/20` two-pass checkpointed recovery parity across `kchk=16` vs `kchk=3`, itemized RAM `1,048,452 B <= 2^20 B`, and 60-digit Lemma-2 certification `P_F >= 0.390006032474` with `P_F(eps = 0.00002) = 0.390000001000 >= 0.39`). All `256/256` trials produce distinct 128-byte pairs colliding on the low 10 bits of complete `sha256-r40` via Walk-B and two-pass checkpoint recovery.
2. `r40-walkb-kernel-audit`: Trial 0 audits the exact 4-opcode kernel breakdown and runs `audit_fullwidth_walkb(kernel, 128)` — **`32,768` chained evaluations of the actual full-width 256-bit `WalkB` iteration** (`8,388,608` output bits, observing bit-1 fraction `0.499874` vs `0.500000`, consecutive-step avalanche `127.960/256` vs `128.000`, `8`-bit output-prefix hits `141` vs expected `128`, and carry-tap plane (the Stage-1 filter) hits `9` vs expected `8`; this finite-scale check supports diffusion plausibility on the real 256-bit `WalkB` map without claiming to prove `H1-random-walk-tail` at `2^128` scale). Trials `1..255` independently verify Walk-B post-bijection equivalence and produce `256/256` distinct 128-byte pairs colliding on the low 8 bits of complete `sha256-r40`. **Scope.** The truncated collision searches of both experiments use a state-based DP on low bits and a list table (a scaled replica of the recovery path); the in-kernel tap plane, the edge-based DP, and the `16`-slot table are exercised by the self-test of trial 0 as listed in Section 3.3 item 5 (v) and (vi), and no experiment runs a full collision search with them.

## Appendix A: Exact Verbatim 60-Digit Certificate Values

```text
B0_IDX              = 3817273230
VAR384              = 102
COUPLED_COST        = 1023 (vs std_IV 1214, saved 191)
B0_W                = ['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0xe386f78e']
CV1                 = ['0x28e7d6ea', '0x197c5903', '0xcc9f20f3', '0x6010a8ac', '0x868a18db', '0xebd15c14', '0x4f0bab2c', '0xb6b357ad']
W_PRE               = ['0xa246fe47', '0x444a9eb4', '0xdd1e8ca5', '0x969159e2', '0x7366aeb1', '0x785e34d5', '0x16bdaecc', '0x84e47452']
OFF_SHIFT           = {}
PH                  = 41991 (xor=32663, and=2624, or=2144, andn=4560, out_not=207)
REGISTERS           = 1384 (peak_live=1384, moves=0, code_bytes=183808, sha256=985ac1b9e5ff39aebfca668cf2e6fc36ba8ab2e5f3a11acf4b47c4835a5b67b1)
RecProg_1lane_gates = 52380 (xor32=298, and32=71, or32=7, not32=1, add32=262, sub32=0)
phase_O1_mem_bytes  = 16384 (<= 1048576)
phase_O2_mem_bytes  = 935360 (<= 1048576)
phase_W_R_mem_bytes = 1048452 (<= 1048576; aligned map 1048480 <= 1048576)
table_bytes         = 800832 (nw_tbl=25026 aligned 256b words, n_slots=133472, tmax=133209, kchk=12512)
s1, s2, Tp, KR      = 12, 7, 2060, 14.5
KAPPA, CMAX         = 24, 7
B                   = 1319410838571830958234999133759181586
B_mid               = 307199274788571279085008226
H1_CAP              = 83122882830025350368804945426828440
H2_CAP              = 1288487147042803670151366341561701
H3_CAP              = 325260
cr                  = 37424865900740349819621752182650479
D_chk               = 2991117798972214659496623416133
rec_calls           = 74900580804063227288454946963375219
rec_calls_total     = 74900580804063227288454946963508693
c_age               = 61944605628811613494546348440249068
Gb                  = 156244859327281005569792378
G                   = 671066560978792479524252109020069888
ubar                = 0.018014079363224
P_KF                = 0.390102007019111
P_F                 = 0.390006032474441
P_no_coll           = 0.611010175939646
P_delay             = 0.001201340342281
P_same              = 7.678842845697050e-6
P_2nd_cycle         = 7.543947695003209e-6
P_active_delay      = 1.502262230181921e-5
P_rec               = 0.000015634777540
P_any_cut           = 5.038747578940197e-6
P_key               = 3.164184072090870e-5
P_table             = 2.532322849938009e-9
P_seed              = 3.901155612244480e-34
P_edge              = 1.586966274175082e-30
P_fin1              = 5.773860195353002e-6
P_fin2              = 7.502714089890650e-6
P_fin3              = 1.346593797452870e-7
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


### B.2 Phase O2: Complete Lowered Flat-Array `COMPILE_KERNEL` (`935,360` B Aligned RAM `<< 2^20` B, `worst_case <= 2^30`, `preproc_compile_K`)

Every array and temporary wire vector below lives inside strictly 256-bit word-aligned `MEM[0..29229]` (`935,360 B <= 1,048,576 B`) and is accessed exclusively via Appendix B.0 `LOAD_PACKED_2POW` (`10` primitives incl. fixed shifts & load) / `STORE_PACKED_2POW` (`18` primitives incl. fixed shifts, not, load, store) or aligned `one-word-store256`. Every helper passes 32-bit `WIRE` base indices (zero unlowered array notation, zero list returns, zero `pick best` prose, zero surrogate counter, zero `udiv`/`urem`/`mul`, max single-op cap `variable_logical_shift[256] = 6,137 <= 6,375 = K`). Because `experiments/r40_walkb.py` verifies `len(ops) == 41,991` with `all(u > 0 for u in uses[411:])`, zero dead nodes exist and no Pass 1.5 compaction is needed (`EMIT_NODE` populates `REF` and `LUSE` directly and hard-bounds `n_ops < 44000`):
```text
B.2.0 ALIGNED 256-BIT MEMORY MAP (29,230 words = 935,360 B << 1,048,576 B) & WIRE BANK:
  OUT_CODE[0..5248]  (k=3,sh=5,mask=0xFFFFFFFF)  : 8x32b/word; 41,991 emitted instruction words in 41,992 lanes (opcode + low 10 bits of dst, r1, r2); EXT_D/EXT_1/EXT_2[0..164] (k=8,sh=0,mask=1): 256x1b/word, bit 10 of dst/r1/r2; allocated first and consecutively at words 0..5743 (the resident 183,808 B image), followed by FLIP_CODE[0..31] (words 5744..5775; its first 26 words hold the 207 flip addresses and are kept for Phase W), and the remaining arrays follow
  DAG[0..11199]      (k=2,sh=6,mask=0xFFFFFFFFF) : 4x64b/word; 44,800 ops indexed by idx = nid-411 (nodes 0..410 are the 411 in/out slots)
  REF[0..2815]       (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; 45,056 node refcounts indexed by nid
  LUSE[0..2815]      (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; 45,056 node last-use indices
  OUT_SLOT[0..2815]  (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; 0xFFFF internal, else output slot 0..410
  REG_OF[0..2815]    (k=4,sh=4,mask=0xFFFF)      : 16x16b/word; assigned fixed 256-bit word reg 0..1383
  WIRE[0..591]       (k=3,sh=5,mask=0xFFFFFFFF)  : 8x32b/word; 4,736 packed 32-bit wires (nid<<1)|pol
  FREE_HI[0..63] (16x16b), BORN_OUT[0..25] (16x16b, 416>=411), OUT_NID[0..25] (16x16b), OUT_POL[0..25] (16x16b), FLIP_CODE[0..31] (8x32b)
  O2 code + aligned ROM/scalar tables (<= 256 words = 8,192 B): K40_MEM[0..4], CW_MEM[0..0], WREM_MEM[0..0],
    S0S1_A_ROM[0..13], S0S1_B_ROM[0..13], S1_PH_ROM[0..7], S0_PH_ROM[0..6], S0S1_CR_ROM[0..2], S1_IX_ROM[0..3], S0_IX_ROM[0..3],
    DPV_BANK_ROM[0..4] (maps j in {9..15,17,18,21,23,25,28,29,31,32} -> bank 0..15), PV_ROM[0..4] (PV[24..37]), RPIV_ROM[0..4] (1 iff t in R_PIV)
  WIRE[0..4735] compile-time base offsets (all slots in 0..4735):
    Y_B(j)       := j<<5                  (j=0..7,    slots 0..255)
    W_B(k)       := add32(256, k<<5)      (k=0..39,   slots 256..1535); BUILD_W writes k=8..37, so W_B(0..2) are reused: RET_B(0):=W_B(0) (relabeled a32), RET_B(1):=W_B(1) (round-33 s0c(a32)), RET_B(2):=W_B(2) (S1(e36))
    WSPLIT_B(k)  := add32(1536,(k-16)<<5) (k=16..23,  slots 1536..1791)
    ST_B(0..13)  := 1792 + 32*s           (a,b,c_st,d,e,f,g_st,h,p_prev,D_prev,p_cur,D_cur,e_new,a_new: 1792..2239)
    MISC_B(0..39):= 2240 + 32*m           (p11,S0_w8,V9,s0_w8,a8,e8,S0_a8,T37,t1_9,a9,e9,ch10,a9a8,p_a9a8,
                                           t1_10,e10,a10,maj11,ch11,t1_11,e11,a11,u35,t1_35,e35,u36,e36,u37,e37,
                                           ch38,X38,z39,Q34,a33,a32,a31,e34,e33,e32,e31: 2240..3519)
    TMP_B(0..7)  := 3520 + 32*u           (8 scratch 32-wire vectors: 3520..3775)
    S0S1_TMP_B   := 3776                  (143 slots 3776..3918; 105-step s0+s1 template uses 137)
    PN31_S := 3919; S0S1_CROSS_B(k) := add32(3936, add32(add32(sub32(k,14)<<4, sub32(k,14)<<2), sub32(k,14))) (11x21=231 slots 3936..4166); TAPW_S := 4199; ACCW_S := 4200
    DPV_B(j)     := add32(4224, R32_GET(DPV_BANK_ROM,5,j)<<5) (16 banks of 32 slots, slots 4224..4735, for j in {9..15,17,18,21,23,25,28,29,31,32}; bank slot i = 1..30 holds Delta_i = W[j]_i ^ W[j]_(i+1); banks of j=9,12,14 are filled with imported Delta_1..30 in step 02 and overwritten after their last read by exported Delta_1..30 of V9, t1_35, a33; round 34 reuses dead bank DPV_B(10) after BUILD_W(26))
  PACKED 32-BIT ROM/RAM & WIRE ACCESS PRIMITIVES (100% lowered to Appendix B.0):
    R32_GET(arr,nw,i) := wrap32(LOAD_PACKED_2POW(arr, nw, i, 3, 5, 0xFFFFFFFF))               ; 10 primitives
    R32_SET(arr,nw,i,v):= STORE_PACKED_2POW(arr, nw, i, 3, 5, 0xFFFFFFFF, v)                  ; 18 primitives
    W_GET(slot)       := R32_GET(WIRE, 592, slot)                                             ; 10 primitives
    W_SET(slot, val)  := R32_SET(WIRE, 592, slot, val)                                        ; 18 primitives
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
  05  wi=0; WHILE br(ult32(wi, 592)): IF NOT br(ult32(wi,592)): HALT; one-word-store256(add32(WIRE_BASE,wi), 0); wi=add32(wi, 1)
  06  wi=0; WHILE br(ult32(wi, 26)):  IF NOT br(ult32(wi,26)):  HALT; one-word-store256(add32(BORN_OUT_BASE,wi), 0); wi=add32(wi, 1)
  07  wi=0; WHILE br(ult32(wi, 5249)):                                    ; 5,249*9+3 = 47,244 ops (clears OUT_CODE)
        IF NOT br(ult32(wi, 5249)): HALT
        one-word-store256(add32(OUT_CODE_BASE,wi), 0); wi=add32(wi, 1)
  08  wi=0; WHILE br(ult32(wi, 165)):                                     ; 165*13+3 = 2,148 ops (clears EXT_D/1/2)
        IF NOT br(ult32(wi, 165)): HALT
        one-word-store256(add32(EXT_D_BASE,wi), 0); one-word-store256(add32(EXT_1_BASE,wi), 0)
        one-word-store256(add32(EXT_2_BASE,wi), 0); wi=add32(wi, 1)
  09  wi=0; WHILE br(ult32(wi, 32)):                                      ; 32*9+3 = 291 ops (clears FLIP_CODE; lane 7 of word 25 stays 0)
        IF NOT br(ult32(wi, 32)): HALT
        one-word-store256(add32(FLIP_CODE_BASE,wi), 0); wi=add32(wi, 1)
  10  one-word-store256(WREM_BASE, 0)                                     ; 1 op

B.2.2 PASS 1 — COMPLETE LOWERED APPEND-ONLY DAG BUILDER (<= 16,777,216 primitives, ZERO CSE, ZERO Pass 1.5):
  ; Wire encoding: 32-bit packed (nid:16 << 1) | pol:1; constant bit b in {0,1}: cbit(b)=or32(0x1FFFE,b); inv(w)=xor32(w,1)
  EMIT_NODE(op, n1, n2) -> nid [exact <= 126 <= 128 primitives]:
    IF NOT br(ult32(n_ops, 44000)): HALT                                  ; hard cap n_ops < 44000 (nid = 411 + idx <= 44,410 < 45,056; DAG cap 44,800)
    sw=and32(ne32(op,3), ult32(n2,n1)); a=sel32(sw,n2,n1); b=sel32(sw,n1,n2)
    idx=n_ops; nid=add32(411, idx); n_ops=add32(idx, 1)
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
    RETURN EMIT_NODE(3, sel32(eq32(pa,0),na,nb), sel32(eq32(pa,0),nb,na))<<1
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
  DPV(xb, db) [<= 8,192 ops]:  i=2; WHILE br(ult32(i,31)): W_SET_I(db,i, DAG_X(W_GET_I(xb,i),W_GET_I(xb,add32(i,1)))); i=add32(i,1)       ; Delta_2..30 (29 gates)
  DPV1(xb, db) [<= 8,192 ops]: i=1; WHILE br(ult32(i,31)): W_SET_I(db,i, DAG_X(W_GET_I(xb,i),W_GET_I(xb,add32(i,1)))); i=add32(i,1)       ; Delta_1..30 (30 gates)
  PCOL(s, x, d, q) -> (out, qn) [<= 660 ops] := (DAG_X(s,q), DAG_X(d, DAG_A(DAG_X(s,x), q)))
  ADD2_PIV(ab, xb, db, cin, ob) [<= 32,768 ops]:
    c=or32(0x1FFFE,cin); i=0; WHILE br(ult32(i,2)): (si,c)=FA(W_GET_I(ab,i),W_GET_I(xb,i),c); W_SET_I(ob,i,si); i=add32(i,1)
    q=DAG_X(c,W_GET_I(xb,2)); i=2; WHILE br(ult32(i,31)): (si,q)=PCOL(W_GET_I(ab,i),W_GET_I(xb,i),W_GET_I(db,i),q); W_SET_I(ob,i,si); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(W_GET_I(ab,31),q))
  ADD2_PIV1(ab, xb, db, cin, ob) [<= 32,768 ops]:
    (s0,c1)=FA(W_GET_I(ab,0),W_GET_I(xb,0),or32(0x1FFFE,cin)); W_SET_I(ob,0,s0); q=DAG_X(c1,W_GET_I(xb,1))
    i=1; WHILE br(ult32(i,31)): (si,q)=PCOL(W_GET_I(ab,i),W_GET_I(xb,i),W_GET_I(db,i),q); W_SET_I(ob,i,si); i=add32(i,1)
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
  ADD3_R11_PN31(t1b, s0b, mjb, pp31, pa31, a10_31, ob) [<= 65,536 ops]:
    (s0,c1)=FA(W_GET_I(t1b,0),W_GET_I(s0b,0),W_GET_I(mjb,0)); W_SET_I(ob,0,s0); u=0x1FFFE; U=c1
    i=1; WHILE br(ult32(i,30)): (si,u,U)=ADD3_COL(W_GET_I(t1b,i),W_GET_I(s0b,i),W_GET_I(mjb,i),u,U,1); W_SET_I(ob,i,si); i=add32(i,1)
    (s30,_,U31)=ADD3_COL(W_GET_I(t1b,30),W_GET_I(s0b,30),W_GET_I(mjb,30),u,U,0); W_SET_I(ob,30,s30)
    pn31=DAG_X(DAG_X(DAG_X(W_GET_I(t1b,31),W_GET_I(s0b,31)),U31), DAG_A(pp31,xor32(pa31,1)))
    W_SET_I(ob,31, DAG_X(pn31,a10_31)); W_SET(PN31_S, pn31)
  CNT5_PAIR(w0,w1,w2,w3,w4) [<= 1,610 ops] & CNT5_W5_PAIR(w0,w1,w2,w3,w4) [<= 1,450 ops]:
    CNT5_PAIR: w5=DAG_X(w0,w1);w6=DAG_X(w0,w2);w7=DAG_X(w2,w5);w8=DAG_O(w5,w6);w9=DAG_X(w3,w7);w10=DAG_X(w4,w7);w11=DAG_A(w9,w10); RETURN (DAG_X(w3,w10),DAG_X(w7,w11),DAG_X(w8,w11))
    CNT5_W5:   w5=DAG_X(w2,w3);w6=DAG_X(w2,w4);w7=DAG_X(w4,w5);w8=DAG_O(w5,w6);w9=DAG_X(w1,w7);w10=DAG_X(w0,w7);w12=DAG_A(xor32(w1,1),w10); RETURN (w9,DAG_X(w7,w8),DAG_X(w8,w12))
  ADD4_INTERLEAVED(s1b, Bb, s0b, Db, has_s1, s1pb, has_s0, s0pb, has_dx, dxb, ob) [<= 131,072 ops]:
    IF br(has_s1): a0=W_GET_I(s1pb,0) ELSE: a0=s1_BIT(s1b,0)
    IF br(ult32(0,has_s0)): c0=W_GET_I(s0pb,0) ELSE: c0=s0_BIT(s0b,0)
    b0=W_GET_I(Bb,0); d0=W_GET_I(Db,0); p=DAG_X(a0,b0); q=DAG_X(c0,d0); W_SET_I(ob,0,DAG_X(p,q))
    k1=DAG_A(a0,b0); k2=DAG_A(c0,d0); k3=DAG_A(p,q); u=k1; U=DAG_O(DAG_X(k1,k2),k3); c2=0x1FFFE
    i=1; WHILE br(ult32(i,30)): IF br(has_s1): ai=W_GET_I(s1pb,i) ELSE: ai=s1_BIT(s1b,i)
      IF br(ult32(i,has_s0)): ci=W_GET_I(s0pb,i) ELSE: ci=s0_BIT(s0b,i)
      (s3,u,U)=ADD3_COL(ai,W_GET_I(Bb,i),ci,u,U,1); di=W_GET_I(Db,i)
      IF br(eq32(has_dx,0)): (si,c2)=FA(s3,di,c2); W_SET_I(ob,i,si)
      ELIF br(eq32(i,1)): W_SET_I(ob,1,DAG_X(s3,di)); c2=DAG_X(DAG_A(s3,di),W_GET_I(Db,2))
      ELSE: (si,c2)=PCOL(s3,di,W_GET_I(dxb,i),c2); W_SET_I(ob,i,si)
      i=add32(i,1)
    IF br(has_s1): a30=W_GET_I(s1pb,30) ELSE: a30=s1_BIT(s1b,30)
    IF br(ult32(30,has_s0)): c30=W_GET_I(s0pb,30) ELSE: c30=s0_BIT(s0b,30)
    (s30,_,U31)=ADD3_COL(a30,W_GET_I(Bb,30),c30,u,U,0); d30=W_GET_I(Db,30)
    IF br(eq32(has_dx,0)): (o30,c31)=FA(s30,d30,c2); W_SET_I(ob,30,o30)
    ELSE: (o30,c31)=PCOL(s30,d30,W_GET_I(dxb,30),c2); W_SET_I(ob,30,o30)
    IF br(has_s1): a31=W_GET_I(s1pb,31) ELSE: a31=s1_BIT(s1b,31)
    IF br(ult32(31,has_s0)): c31s=W_GET_I(s0pb,31) ELSE: c31s=s0_BIT(s0b,31)
    IF br(eq32(has_dx,0)): W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(a31,W_GET_I(Bb,31)),DAG_X(c31s,U31)), DAG_X(W_GET_I(Db,31),c31)))
    ELSE: W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(a31,W_GET_I(Bb,31)),DAG_X(c31s,U31)), c31))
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
  FIRST3_W5(Xb,W5b,Zb,ca,tb) [<= 65,536 ops]:
    x0=W_GET_I(Xb,0); w0=W_GET_I(W5b,0); z0=W_GET_I(Zb,0)
    IF br(eq32(ca,0)): W_SET_I(tb,0,DAG_X(w0,z0)); c1=DAG_X(x0,DAG_A(w0,DAG_X(x0,z0))); u=0x1FFFE; U=c1
    ELIF br(eq32(ca,2)): W_SET_I(tb,0,DAG_X(w0,z0)); c1=DAG_X(x0,DAG_A(w0,DAG_X(x0,z0))); u=0x1FFFF; U=xor32(c1,1)
    ELSE: W_SET_I(tb,0,xor32(DAG_X(w0,z0),1)); u=x0; U=DAG_O(w0,DAG_X(x0,z0))
    i=1; WHILE br(ult32(i,30)): (oi,u,U)=ADD3_COL_W5(W_GET_I(Xb,i),W_GET_I(W5b,i),W_GET_I(Zb,i),u,U,1); W_SET_I(tb,i,oi); i=add32(i,1)
    (o30,_,U31)=ADD3_COL_W5(W_GET_I(Xb,30),W_GET_I(W5b,30),W_GET_I(Zb,30),u,U,0); W_SET_I(tb,30,o30)
    W_SET_I(tb,31, DAG_X(W_GET_I(W5b,31),DAG_X(W_GET_I(Zb,31),U31)))
  ADD6_PIV_X38(s1b,ch38b,s0pb,W22b,e34b,W31b,dx31b,ob) [<= 262,144 ops]:
    (s5_0,u1,U1)=CNT5_PAIR(s1_BIT(s1b,0),W_GET_I(ch38b,0),W_GET_I(s0pb,0),W_GET_I(W22b,0),W_GET_I(e34b,0))
    (o0,c6)=FA(s5_0,W_GET_I(W31b,0),0x1FFFE); W_SET_I(ob,0,o0)
    (t1,u1,U1)=ADD3_COL(s1_BIT(s1b,1),W_GET_I(ch38b,1),W_GET_I(s0pb,1),u1,U1,1); (s5_1,c2)=FA(t1,W_GET_I(W22b,1),W_GET_I(e34b,1))
    u2=0x1FFFE; U2=c2; (o1,c6)=FA(s5_1,W_GET_I(W31b,1),c6); W_SET_I(ob,1,o1); q6=DAG_X(c6,W_GET_I(W31b,2))
    i=2; WHILE br(ult32(i,30)): (ti,u1,U1)=ADD3_COL(s1_BIT(s1b,i),W_GET_I(ch38b,i),W_GET_I(s0pb,i),u1,U1,1)
      (s5i,u2,U2)=ADD3_COL(ti,W_GET_I(W22b,i),W_GET_I(e34b,i),u2,U2,1); (oi,q6)=PCOL(s5i,W_GET_I(W31b,i),W_GET_I(dx31b,i),q6); W_SET_I(ob,i,oi); i=add32(i,1)
    (t30,_,U1_31)=ADD3_COL(s1_BIT(s1b,30),W_GET_I(ch38b,30),W_GET_I(s0pb,30),u1,U1,0)
    (s5_30,_,U2_31)=ADD3_COL(t30,W_GET_I(W22b,30),W_GET_I(e34b,30),u2,U2,0); (o30,q6)=PCOL(s5_30,W_GET_I(W31b,30),W_GET_I(dx31b,30),q6); W_SET_I(ob,30,o30)
    s5_31=DAG_X(DAG_X(DAG_X(DAG_X(s1_BIT(s1b,31),W_GET_I(ch38b,31)),DAG_X(W_GET_I(s0pb,31),U1_31)),W_GET_I(W22b,31)),DAG_X(W_GET_I(e34b,31),U2_31))
    W_SET_I(ob,31, DAG_X(s5_31, q6))
  ADD5_DUAL_PIV_Z39(s1b,s0pb,e35b,W23b,dx23b,W32b,dx32b,ob) [<= 196,608 ops]:
    (o0,u,U)=CNT5_PAIR(s1_BIT(s1b,0),W_GET_I(s0pb,0),W_GET_I(e35b,0),W_GET_I(W23b,0),W_GET_I(W32b,0)); W_SET_I(ob,0,o0)
    (s3_1,u,U)=ADD3_COL(s1_BIT(s1b,1),W_GET_I(s0pb,1),W_GET_I(e35b,1),u,U,1)
    w23_1=W_GET_I(W23b,1); s4_1=DAG_X(s3_1,w23_1); q4=DAG_X(DAG_A(s3_1,w23_1),W_GET_I(W23b,2))
    w32_1=W_GET_I(W32b,1); W_SET_I(ob,1,DAG_X(s4_1,w32_1)); q5=DAG_X(DAG_A(s4_1,w32_1),W_GET_I(W32b,2))
    i=2; WHILE br(ult32(i,30)): (s3i,u,U)=ADD3_COL(s1_BIT(s1b,i),W_GET_I(s0pb,i),W_GET_I(e35b,i),u,U,1)
      (s4i,q4)=PCOL(s3i,W_GET_I(W23b,i),W_GET_I(dx23b,i),q4); (oi,q5)=PCOL(s4i,W_GET_I(W32b,i),W_GET_I(dx32b,i),q5); W_SET_I(ob,i,oi); i=add32(i,1)
    (s3_30,_,U31)=ADD3_COL(s1_BIT(s1b,30),W_GET_I(s0pb,30),W_GET_I(e35b,30),u,U,0)
    (s4_30,q4)=PCOL(s3_30,W_GET_I(W23b,30),W_GET_I(dx23b,30),q4); (o30,q5)=PCOL(s4_30,W_GET_I(W32b,30),W_GET_I(dx32b,30),q5); W_SET_I(ob,30,o30)
    s3_31=DAG_X(DAG_X(s1_BIT(s1b,31),W_GET_I(s0pb,31)), DAG_X(W_GET_I(e35b,31),U31))
    W_SET_I(ob,31, DAG_X(DAG_X(s3_31,q4), q5))
  ROUND_INTERLEAVED(ab,bb,cb,db,eb,fb,gb,hb,ppb,Dpb,wb,cin_tot,delta,rem,is_r34,have31,emit31,enb,anb,pcb,Dcb,capb,tapj,has_wdx,wdxb) [<= 262,144 ops; have31=1 for all t=12..34 since Round 11 emits PN31_S; has_wdx=1 for t in R_PIV uses add3_col_w5 + PCOL with wdxb]:
    cin0=and32(cin_tot,1); cin1=cin_tot>>1; tz=sel32(eq32(rem,0),32,ctz32(rem)); c_e=or32(0x1FFFE,delta); c_a=or32(0x1FFFE,delta); rm=rem; pm=0x40000108; i=0
    WHILE br(ult32(i,32)): ei=W_GET_I(eb,i); fi=W_GET_I(fb,i); gi=W_GET_I(gb,i); hi=W_GET_I(hb,i); ai=W_GET_I(ab,i); bi=W_GET_I(bb,i)
      dci=DAG_X(fi,gi); W_SET_I(Dcb,i,dci); ui=DAG_X(W_GET_I(Dpb,i),DAG_A(ei,dci)); s1i=S1_BIT(eb,i); wi=W_GET_I(wb,i)
      IF br(has_wdx):
        IF br(eq32(i,0)): s0u=xor32(ui,cin0); IF br(cin0): c1=DAG_O(hi,ui) ELSE: c1=DAG_A(hi,xor32(ui,1)); (t1r,d1)=FA(s0u,s1i,wi); u_p=c1; U_p=DAG_X(c1,d1)
        ELIF br(eq32(i,1)): (f3_1,u_p,U_p)=ADD3_COL_W5(hi,ui,s1i,u_p,U_p,1); (t1r,c2)=FA(f3_1,wi,or32(0x1FFFE,cin1)); q_w=DAG_X(c2,W_GET_I(wb,2))
        ELIF br(ult32(i,30)): (f3i,u_p,U_p)=ADD3_COL_W5(hi,ui,s1i,u_p,U_p,1); (t1r,q_w)=PCOL(f3i,wi,W_GET_I(wdxb,i),q_w)
        ELIF br(eq32(i,30)): (f3_30,_,U_p)=ADD3_COL_W5(hi,ui,s1i,u_p,U_p,0); (t1r,q_w)=PCOL(f3_30,wi,W_GET_I(wdxb,30),q_w)
        ELSE: t1r=DAG_X(DAG_X(ui,DAG_X(s1i,U_p)), q_w)
      ELSE:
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
      IF br(and32(ne32(tapj,0),eq32(add32(i,1),tapj))): W_SET(TAPW_S,c_k)
      di=W_GET_I(db,i)
      IF br(is_r34): W_SET_I(TMP_B(2),i,t1i)
      ELIF br(ult32(i,31)): (eni,c_e)=FA(di,t1i,c_e); W_SET_I(enb,i,eni)
      ELSE: W_SET_I(enb,31,DAG_X(DAG_X(di,t1i),c_e))
      IF br(and32(eq32(i,31),have31)): pci=W_GET(PN31_S) ELSE: pci=DAG_X(ai,bi)
      W_SET_I(pcb,i,pci); IF br(eq32(is_r34,0)): IF br(eq32(and32(eq32(i,31),emit31),0)): mji=DAG_X(bi,DAG_A(pci,W_GET_I(ppb,i))) END IF
        pbit=and32(pm,1); pm=pm>>1
        IF br(and32(ne32(capb,0),pbit)): pwi=DAG_X(W_GET_I(ab,and32(add32(i,13),31)),W_GET_I(ab,and32(add32(i,22),31))); s0i=DAG_X(W_GET_I(ab,and32(add32(i,2),31)),pwi); W_SET_I(capb,i,pwi)
        ELSE: s0i=S0_BIT(ab,i); IF br(ne32(capb,0)): W_SET_I(capb,i,s0i)
        IF br(eq32(i,0)): IF br(eq32(delta,0)): (an0,c1a)=FA(t1i,s0i,mji); W_SET_I(anb,0,an0); u_a=0x1FFFE; U_a=c1a
                          ELSE: u0a=DAG_X(t1i,mji); W_SET_I(anb,0,xor32(DAG_X(u0a,s0i),1)); u_a=mji; U_a=DAG_O(u0a,DAG_X(s0i,mji))
        ELIF br(ult32(i,30)): (ani,u_a,U_a)=ADD3_COL(t1i,s0i,mji,u_a,U_a,1); W_SET_I(anb,i,ani)
        ELIF br(eq32(i,30)): (an30,_,U_a)=ADD3_COL(t1i,s0i,mji,u_a,U_a,0); W_SET_I(anb,30,an30)
        ELSE: IF br(emit31): pn=DAG_X(DAG_X(DAG_X(t1i,s0i),U_a),DAG_A(pci,xor32(W_GET_I(ppb,i),1))); W_SET_I(anb,31,DAG_X(pn,ai)); W_SET(PN31_S,pn) ELSE: W_SET_I(anb,31, DAG_X(DAG_X(t1i,s0i), DAG_X(mji,U_a)))
      ELSE: W_SET_I(TMP_B(3),i,DAG_A(pci,W_GET_I(cb,i)))
      i=add32(i, 1)
    IF br(is_r34): DPV1(TMP_B(2),DPV_B(10)); ADD2_PIV1(db,TMP_B(2),DPV_B(10),delta,enb); ADD2_PIV1(TMP_B(3),TMP_B(2),DPV_B(10),delta,anb) ; DPV_B(10) dead after BUILD_W(26)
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
  GET_S0_RET(ob) [<= 1,024 ops]: i=0; WHILE br(ult32(i,29)): W_SET_I(ob,i,add32(256,i)<<1); i=add32(i,1); WHILE br(ult32(i,32)): W_SET_I(ob,i,add32(378,i)<<1); i=add32(i,1) ; slots 256..284 and 407..409
  S0W8_EMIT() [<= 16,384 ops]: i=0; WHILE br(ult32(i,29)): pi=W_GET_I(MISC_B(p11),and32(add32(i,7),31)); W_SET_I(MISC_B(s0_w8),i, DAG_X(pi,W_GET_I(W_B(8),add32(i,3)))); i=add32(i,1)
        i=29; WHILE br(ult32(i,32)): W_SET_I(MISC_B(s0_w8),i, W_GET_I(MISC_B(p11),and32(add32(i,7),31))); i=add32(i,1)
  BUILD_W(k) [called once per k=8..37 in ascending order, non-recursive]:
    IF br(ult32(k,16)): W_COPY32(W_B(k), Y_B(sub32(k,8)))
    ELIF br(eq32(k,16)): GET_S1_SPLIT(14,TMP_B(0)); ADD2_PIV1(TMP_B(0),W_B(9),DPV_B(9),r16,WSPLIT_B(16)); R32_SET(WREM_MEM,1,0,rem16); ADD2C_32(WSPLIT_B(16),rem16,W_B(16))
    ELIF br(ult32(k,23)): cwk=R32_GET(CW_MEM,1,sub32(k,16)); Kk=R32_GET(K40_MEM,5,k); bc=99999; brw=0; rw=0
      WHILE br(ult32(rw,2)): rm=sub32(cwk,rw); sc=add32(ADD2C(rm), MIN32(BEST_R(Kk,4), BEST_R(add32(Kk,rm),4)))
        lt=ult32(sc,bc); bc=sel32(lt,sc,bc); brw=sel32(lt,rw,brw); rw=add32(rw,1)
      GET_S1_SPLIT(sub32(k,2),TMP_B(0)); j=sub32(k,7)
      IF br(or32(eq32(j,12),eq32(j,14))): ADD2_PIV1(TMP_B(0),W_B(j),DPV_B(j),brw,WSPLIT_B(k))     ; imported D12, D14
      ELSE: IF br(ult32(j,12)): DPV(W_B(j),DPV_B(j)) END IF; ADD2_PIV(TMP_B(0),W_B(j),DPV_B(j),brw,WSPLIT_B(k)) ; j=10,11 formed here; j=13,15 already formed at R13,R15
      rmk=sub32(cwk,brw); R32_SET(WREM_MEM,1,sub32(k,16),rmk); ADD2C_32(WSPLIT_B(k),rmk,W_B(k))
    ELIF br(eq32(k,23)): GET_S1_SPLIT(21,TMP_B(0)); w16b=sel32(eq32(m23,0),W_B(16),WSPLIT_B(16))
      S0W8_EMIT(); ADD3_32(TMP_B(0),w16b,MISC_B(s0_w8),r23,WSPLIT_B(23)); R32_SET(WREM_MEM,1,7,rem23); ADD2C_32(WSPLIT_B(23),rem23,W_B(23))
    ELSE: hs1=ult32(k,27); hs0=and32(ult32(28,k),ult32(k,40))
      IF br(hs1): GET_S1_SPLIT(sub32(k,2),TMP_B(0))
      IF br(hs0): GET_S0_SPLIT(sub32(k,15),TMP_B(1))
      IF br(eq32(k,25)): GET_S0_RET(TMP_B(1))
      pv=R32_GET(PV_ROM,5,k); sh=sel32(or32(eq32(k,25),hs0),32,0)     ; every pv in PV[24..37] already populated in DPV_B(pv)
      IF br(eq32(pv,sub32(k,7))): ADD4_INTERLEAVED(W_B(sub32(k,2)),W_B(sub32(k,16)),W_B(sub32(k,15)),W_B(pv),hs1,TMP_B(0),sh,TMP_B(1),1,DPV_B(pv),W_B(k))
      ELSE: ADD4_INTERLEAVED(W_B(sub32(k,2)),W_B(sub32(k,7)),W_B(sub32(k,15)),W_B(pv),hs1,TMP_B(0),sh,TMP_B(1),1,DPV_B(pv),W_B(k))
  EMIT_WALK_B_40R():
    01  j=0; WHILE br(ult32(j,8)): i=0; WHILE br(ult32(i,32)): W_SET_I(Y_B(j),i, add32(j<<5,i)<<1); i=add32(i,1); j=add32(j,1)
        BUILD_W(8); BUILD_W(9); BUILD_W(10); BUILD_W(11)
    02  i=0; WHILE br(ult32(i,32)): W_SET_I(MISC_B(p11),i, DAG_X(W_GET_I(W_B(8),i), W_GET_I(W_B(8),and32(add32(i,11),31)))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(MISC_B(S0_w8),i, DAG_X(W_GET_I(MISC_B(p11),and32(add32(i,2),31)), W_GET_I(W_B(8),and32(add32(i,22),31))))
          W_SET_I(MISC_B(t1_9),i, add32(285,i)<<1); i=add32(i,1)   ; t1_9 = retained e37 nodes 285..316
        i=1; WHILE br(ult32(i,31)): W_SET_I(DPV_B(9),i, add32(317,sub32(i,1))<<1); W_SET_I(DPV_B(12),i, add32(347,sub32(i,1))<<1); W_SET_I(DPV_B(14),i, add32(377,sub32(i,1))<<1); i=add32(i,1) ; imported D9 (317..346), D12 (347..376), D14 (377..406)
        W_COPY32(a8,W_B(8)); W_COPY32(e8,W_B(8)); W_COPY32(S0_a8,S0_w8)
        IF br(fe5): W_FLIP(a8,31); W_FLIP(S0_a8,29); W_FLIP(S0_a8,18); W_FLIP(S0_a8,9)
        IF br(xor32(fe5,fa5)): W_FLIP(e8,31)
    03  IF br(fr9): W_FLIP(t1_9,31)
        W_COPY32(e9,t1_9); IF br(fa6): W_FLIP(e9,31); ADD2_32(t1_9,S0_a8,0,a9)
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
        i=0; WHILE br(ult32(i,31)): W_SET_I(maj11,i,DAG_X(W_GET_I(a9,i),DAG_A(W_GET_I(ST_B(p_prev),i),W_GET_I(p_a9a8,i)))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_prev),i,DAG_X(W_GET_I(e9,i),W_GET_I(e8,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ch11,i,DAG_X(W_GET_I(e8,i),DAG_A(W_GET_I(e10,i),W_GET_I(ST_B(D_prev),i)))); i=add32(i,1)
        S1_WORD(e10,TMP_B(0)); ke11=sel32(eq32(mode,1),0,add32(C,R32_GET(K40_MEM,5,11)))
        IF br(eq32(mode,1)): ADD3_32(TMP_B(0),ch11,W_B(11),rc,t1_11); IF br(fC): W_FLIP(t1_11,31)
        ELSE: bc=99999; br11=0; r=0; WHILE br(ult32(r,3)): sc=ADD2C(sub32(ke11,r)); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br11=sel32(lt,r,br11); r=add32(r,1)
          ADD3_32(TMP_B(0),ch11,W_B(11),br11,TMP_B(1)); ADD2C_32(TMP_B(1),sub32(ke11,br11),t1_11)
        W_COPY32(e11,t1_11); S0_WORD(a10,TMP_B(0)); ADD3_R11_PN31(t1_11,TMP_B(0),maj11,W_GET_I(ST_B(p_prev),31),W_GET_I(p_a9a8,31),W_GET_I(a10,31),a11)
        W_COPY32(ST_B(a),a11); W_COPY32(ST_B(b),a10); W_COPY32(ST_B(c_st),a9); W_COPY32(ST_B(d),a8)
        W_COPY32(ST_B(e),e11); W_COPY32(ST_B(f),e10); W_COPY32(ST_B(g_st),e9); W_COPY32(ST_B(h),e8)
    06  t=12; WHILE br(ult32(t,35)): BUILD_W(t); Kt=R32_GET(K40_MEM,5,t); is_rp=R32_GET(RPIV_ROM,5,t); bc=99999; bw=W_B(t); bct=0; bdl=0; brm=0
          IF br(is_rp):
            IF br(and32(ne32(t,12),ne32(t,14))): DPV(W_B(t),DPV_B(t))  ; 11 formed DPV banks (12, 14 imported)
            ct=0; WHILE br(ult32(ct,4)): dl=0; WHILE br(ult32(dl,2)): rm=sub32(sub32(Kt,ct),dl); sc=ADD2C(rm)
              lt=ult32(sc,bc); bc=sel32(lt,sc,bc); bct=sel32(lt,ct,bct); bdl=sel32(lt,dl,bdl); brm=sel32(lt,rm,brm); dl=add32(dl,1)
            ct=add32(ct,1)
          ELSE: has_sp=and32(ult32(15,t),ult32(t,24)); n_c=sel32(has_sp,2,1); ci=0
            WHILE br(ult32(ci,n_c)): wb=sel32(eq32(ci,0),W_B(t),WSPLIT_B(t)); kv=sel32(eq32(ci,0),Kt,add32(R32_GET(WREM_MEM,1,and32(sub32(t,16),7)),Kt))
              ct=0; WHILE br(ult32(ct,4)): dl=0; WHILE br(ult32(dl,2)): rm=sub32(sub32(kv,ct),dl); sc=ADD2C(rm)
                lt=ult32(sc,bc); bc=sel32(lt,sc,bc); bw=sel32(lt,wb,bw); bct=sel32(lt,ct,bct); bdl=sel32(lt,dl,bdl); brm=sel32(lt,rm,brm); dl=add32(dl,1)
              ct=add32(ct,1)
            ci=add32(ci,1)
          ROUND_INTERLEAVED(ST_B(a..h,p_prev,D_prev),bw,bct,bdl,brm,eq32(t,34),1,ult32(t,34),ST_B(e_new,a_new,p_cur,D_cur),sel32(eq32(t,33),RET_B(1),0),sel32(eq32(t,13),8,sel32(eq32(t,14),5,sel32(eq32(t,15),7,0))),is_rp,sel32(is_rp,DPV_B(t),0))
          IF br(and32(ult32(12,t),ult32(t,16))): tw=W_GET(TAPW_S); IF br(or32(eq32(t,13),eq32(t,15))): tw=xor32(tw,1)
              IF br(eq32(t,13)): W_SET(ACCW_S,tw) ELSE: W_SET(ACCW_S,DAG_A(W_GET(ACCW_S),tw))
          W_COPY32(ST_B(p_prev),ST_B(p_cur)); W_COPY32(ST_B(D_prev),ST_B(D_cur)); W_COPY32(ST_B(h),ST_B(g_st)); W_COPY32(ST_B(g_st),ST_B(f))
          W_COPY32(ST_B(f),ST_B(e)); W_COPY32(ST_B(e),ST_B(e_new)); W_COPY32(ST_B(d),ST_B(c_st)); W_COPY32(ST_B(c_st),ST_B(b)); W_COPY32(ST_B(b),ST_B(a)); W_COPY32(ST_B(a),ST_B(a_new)); t=add32(t,1)
    07  W_COPY32(Q34,ST_B(a)); W_COPY32(a33,ST_B(b)); W_COPY32(a32,ST_B(c_st)); W_COPY32(a31,ST_B(d))
        W_COPY32(e34,ST_B(e)); W_COPY32(e33,ST_B(f)); W_COPY32(e32,ST_B(g_st)); W_COPY32(e31,ST_B(h)); BUILD_W(35)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_cur),i,DAG_X(W_GET_I(e33,i),W_GET_I(e32,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(u35,i,DAG_X(W_GET_I(ST_B(D_prev),i),DAG_A(W_GET_I(e34,i),W_GET_I(ST_B(D_cur),i)))); i=add32(i,1)
        W_COPY32(ST_B(D_prev),ST_B(D_cur)); S1_WORD(e34,TMP_B(0)); T1HG_ADD3_FUSED(e31,u35,TMP_B(0),W_B(35),cin35,TMP_B(1)); ADD2C_32(TMP_B(1),rem35,t1_35); DPV1(t1_35,DPV_B(12)); ADD2_PIV1(a31,t1_35,DPV_B(12),delta35,e35)
    08  BUILD_W(36); K36=R32_GET(K40_MEM,5,36); bc=99999; br36=0; r=0; WHILE br(ult32(r,5)): sc=add32(sel32(eq32(and32(r,1),0),517,520),ADD2C(sub32(K36,r))); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br36=sel32(lt,r,br36); r=add32(r,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_cur),i,DAG_X(W_GET_I(e34,i),W_GET_I(e33,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(u36,i,DAG_X(W_GET_I(ST_B(D_prev),i),DAG_A(W_GET_I(e35,i),W_GET_I(ST_B(D_cur),i)))); i=add32(i,1)
        W_COPY32(ST_B(D_prev),ST_B(D_cur)); S1_WORD(e35,TMP_B(0)); ADD5_W5_FUSED(e32,u36,TMP_B(0),a32,W_B(36),br36,TMP_B(1)); ADD2C_32(TMP_B(1),sub32(K36,br36),e36)
        BUILD_W(37); K37=R32_GET(K40_MEM,5,37); bc=99999; br37=0; r=0; WHILE br(ult32(r,5)): sc=add32(sel32(eq32(and32(r,1),0),517,520),ADD2C(sub32(K37,r))); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); br37=sel32(lt,r,br37); r=add32(r,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(ST_B(D_cur),i,DAG_X(W_GET_I(e35,i),W_GET_I(e34,i))); i=add32(i,1)
        i=0; WHILE br(ult32(i,32)): W_SET_I(u37,i,DAG_X(W_GET_I(ST_B(D_prev),i),DAG_A(W_GET_I(e36,i),W_GET_I(ST_B(D_cur),i)))); i=add32(i,1)
        S1_WORD(e36,RET_B(2)); DPV1(a33,DPV_B(14)); FIRST3_W5(e33,u37,W_B(37),2,TMP_B(2)); ADD2_PIV1(TMP_B(2),a33,DPV_B(14),sub32(1,r9),T37); ADD2C_32(T37,sub32(K37,br37),V9); DPV1(V9,DPV_B(9)); ADD2_PIV1(RET_B(2),V9,DPV_B(9),r9,e37) ; DPV_B(9,12,14) now hold exported Delta_1..30(V9, t1_35, a33)
    09  i=0; WHILE br(ult32(i,32)): W_SET_I(ch38,i, DAG_A(xor32(W_GET_I(e37,i),1), W_GET_I(e35,i))); i=add32(i,1)
        GET_S0_SPLIT(23,TMP_B(0)); ADD6_PIV_X38(W_B(36),ch38,TMP_B(0),W_B(22),e34,W_B(31),DPV_B(31),X38)
        GET_S0_SPLIT(24,TMP_B(1)); ADD5_DUAL_PIV_Z39(W_B(37),TMP_B(1),e35,W_B(23),DPV_B(23),W_B(32),DPV_B(32),z39)
    10  Output registration (411 slots): slot-0 polarity flip e36o = e36 ^ F (only when fe5 ^ fa5 = 1); relabeling RET_B(0)[i] = a32[(5i) mod 32]. Then OUT_B = (e36o,V9,RET_B(0),X38,t1_35,Q34,a33,z39) for j=0..7 (OUT_W(j,i)=W_GET_I(OUT_B[j],i)); j=8: retained s0c(a32) bit (5i+13) mod 32 (OUT_W(8,i)=W_GET_I(RET_B(1),and32(add32(add32(i<<2,i),13),31)), i=0..28 -> slots 256..284, i=29..31 -> slots 407..409); j=9: e37 (OUT_W(9,i)=W_GET_I(e37,i), slots 285..316); j=10..12: DPV_B(9,12,14) bits 1..30 (OUT_W(j,i)=W_GET_I(DPV_B(d_j),add32(i,1)), slots 317..346, 347..376, 377..406); j=13: ACCW_S (OUT_W(13,0)=W_GET(ACCW_S), slot 410):
        UNROLL j=0..13 (sb=j<<5 for j<=7, 256, 285, 317, 347, 377, 410; nw=32 for j<=9, 30 for j=10..12, 1 for j=13): i=0; WHILE br(ult32(i,nw)): sl=add32(sb,i); IF br(and32(eq32(j,8),ult32(28,i))): sl=add32(378,i)
          w=OUT_W(j,i); nn=w>>1; pl=and32(w,1)
          STORE_PACKED_2POW(OUT_NID,26,sl,4,4,0xFFFF,nn); STORE_PACKED_2POW(OUT_POL,26,sl,4,4,0xFFFF,pl)
          IF NOT br(eq32(LOAD_PACKED_2POW(OUT_SLOT,2816,nn,4,4,0xFFFF),0xFFFF)): HALT
          STORE_PACKED_2POW(OUT_SLOT,2816,nn,4,4,0xFFFF,sl); STORE_PACKED_2POW(BORN_OUT,26,sl,4,4,0xFFFF,sub32(nn,411))
          rc=LOAD_PACKED_2POW(REF,2816,nn,4,4,0xFFFF); STORE_PACKED_2POW(REF,2816,nn,4,4,0xFFFF,add32(rc,1)); i=add32(i,1)
    11  Zero-dead-node check (idx=0..n_ops-1): IF br(eq32(LOAD_PACKED_2POW(REF,2816,add32(411,idx),4,4,0xFFFF),0)): HALT

B.2.3 PASS 2 — COMPLETE ZERO-MOVE BEST-FIT REGISTER ALLOCATOR & PASS 3 FLIP EMISSION (<= 545,636,384 primitives):
  ; Branchless lowered free-slot bitmap primitives over two 256-bit words (free_lo_mask: slots 0..255; free_lo_mask2: slots 256..410 as bits 0..154; max op cap = shl256 = 6,137 <= K):
  ;   FLM_SET(r) [7 ops]: m=shl256(1,and32(r,255)); lo=ult32(r,256); free_lo_mask=sel256(lo,or256(free_lo_mask,m),free_lo_mask); free_lo_mask2=sel256(lo,free_lo_mask2,or256(free_lo_mask2,m))
  ;   FLM_CLR(r) [8 ops]: nm=not256(shl256(1,and32(r,255))); lo=ult32(r,256); free_lo_mask=sel256(lo,and256(free_lo_mask,nm),free_lo_mask); free_lo_mask2=sel256(lo,free_lo_mask2,and256(free_lo_mask2,nm))
  ;   FLM_TEST(r)[6 ops]: RETURN ne256(and256(sel256(ult32(r,256),free_lo_mask,free_lo_mask2), shl256(1,and32(r,255))), 0)
  01  free_lo_mask=0; free_lo_mask2=0; fhi_len=0; next_reg=411; j=0
  02  WHILE br(ult32(j, 411)): STORE_PACKED_2POW(REG_OF,2816,j,4,4,0xFFFF, j); jj=j; j=add32(j, 1); IF br(eq32(LOAD_PACKED_2POW(REF,2816,jj,4,4,0xFFFF),0)): FLM_SET(jj) ; 411*42+3 = 17,265 <= 20,000 ops
  03  idx=0; WHILE br(ult32(idx, n_ops)):                                 ; <= 44,000 iters, <= 12,400 ops/iter (inner <= 11,100 + outer <= 400 <= 12,400)
        nid=add32(411, idx); dw=LOAD_PACKED_2POW(DAG,11200,idx,2,6,0xFFFFFFFFF)
        op=wrap32(dw>>32); in1=and32(wrap32(dw>>16),0xFFFF); in2=and32(wrap32(dw),0xFFFF)
        r1=LOAD_PACKED_2POW(REG_OF,2816,in1,4,4,0xFFFF); r2=LOAD_PACKED_2POW(REG_OF,2816,in2,4,4,0xFFFF)
        c1=sub32(LOAD_PACKED_2POW(REF,2816,in1,4,4,0xFFFF),1); STORE_PACKED_2POW(REF,2816,in1,4,4,0xFFFF, c1)
        IF br(eq32(c1,0)): IF br(ult32(r1,411)): FLM_SET(r1)
                           ELSE: STORE_PACKED_2POW(FREE_HI,64,fhi_len,4,4,0xFFFF,r1); fhi_len=add32(fhi_len,1)
        c2=sub32(LOAD_PACKED_2POW(REF,2816,in2,4,4,0xFFFF),1); STORE_PACKED_2POW(REF,2816,in2,4,4,0xFFFF, c2)
        IF br(eq32(c2,0)): IF br(ult32(r2,411)): FLM_SET(r2)
                           ELSE: STORE_PACKED_2POW(FREE_HI,64,fhi_len,4,4,0xFFFF,r2); fhi_len=add32(fhi_len,1)
        os=LOAD_PACKED_2POW(OUT_SLOT,2816,nid,4,4,0xFFFF)
        IF br(ne32(os, 0xFFFF)): IF NOT br(FLM_TEST(os)): HALT; dst=os; FLM_CLR(os)
        ELSE: lu=LOAD_PACKED_2POW(LUSE,2816,nid,4,4,0xFFFF); best_r=0xFFFF; best_bo=0xFFFF; r=0
          WHILE br(ult32(r, 411)):                                        ; 411 iters * 27 ops + 3 = 11,100 <= 12,000 ops
            IF br(FLM_TEST(r)):
              bo=LOAD_PACKED_2POW(BORN_OUT,26,r,4,4,0xFFFF); ok=and32(ult32(lu,bo), ult32(bo,best_bo))
              best_r=sel32(ok,r,best_r); best_bo=sel32(ok,bo,best_bo)
            r=add32(r, 1)
          IF br(ne32(best_r,0xFFFF)): dst=best_r; FLM_CLR(best_r)
          ELSE: IF br(ult32(0,fhi_len)): fhi_len=sub32(fhi_len,1); dst=LOAD_PACKED_2POW(FREE_HI,64,fhi_len,4,4,0xFFFF)
                ELSE: dst=next_reg; next_reg=add32(next_reg,1)
        STORE_PACKED_2POW(REG_OF,2816,nid,4,4,0xFFFF, dst)
        instr=or32(or32(op<<30, and32(dst,1023)<<20), or32(and32(r1,1023)<<10, and32(r2,1023))); STORE_PACKED_2POW(OUT_CODE,5249,idx,3,5,0xFFFFFFFF, instr)
        STORE_PACKED_2POW(EXT_D,165,idx,8,0,1, dst>>10); STORE_PACKED_2POW(EXT_1,165,idx,8,0,1, r1>>10); STORE_PACKED_2POW(EXT_2,165,idx,8,0,1, r2>>10); idx=add32(idx, 1)
  04  PASS 3 (EMIT_FLIPS, 411 iters * 36 ops = 14,796 <= 16,384 ops):
        nf=0; j=0; WHILE br(ult32(j, 411)):
          IF br(eq32(LOAD_PACKED_2POW(OUT_POL,26,j,4,4,0xFFFF), 1)): STORE_PACKED_2POW(FLIP_CODE,32,nf,3,5,0xFFFFFFFF,j); nf=add32(nf,1)
          j=add32(j, 1)
  05  EMIT static straight-line native program WALK_STEP_256 (41,991 4-opcode + 207 NOT R[j]; in place at words 0..5743; sha256=985ac1b9... of those 5,744 words in this order)

B.2.4 EXACT WORST-CASE PRIMITIVE BOUND DERIVATION (preproc_compile_K = 2^30 = 1,073,741,824):
  Pass 0 (INIT_O2_RAM + plan argmins):          <=      111,863 <=     131,072
  Pass 1 (EMIT_WALK_B_40R, n_ops < 44000):      <=   12,560,864 <=  16,777,216
    [init+S0/S1/s0(W8)+r8..11: <= 327,680; BUILD_W(8..37, incl. 2 DPV emissions): <= 3,670,016; 23x ROUND_INTERLEAVED (incl. 11 DPV + 1 DPV1)+copies: <= 6,553,600;
     r35..39 (incl. 3 DPV1 exports, ADD6_PIV_X38, ADD5_DUAL_PIV_Z39): <= 1,179,648; 411 output regs + retained-slot setup: <= 81,920; zero-dead-node check 44,000*17: <= 748,000]
  Pass 2 (ALLOC_PASS2: 20,000 + 44,000*12,400): <=  545,620,000 <= 545,620,000
  Pass 3 (EMIT_FLIPS: 411*36 + 3):              <=       14,799 <=      16,384
  GRAND TOTAL WORST-CASE COVERED PRIMITIVES:    <=  562,544,672 <= 1,073,741,824 = 2^30  (>1.9x headroom; max op cap = 6,137 <= 6,375 = K)
```

### B.3 Phase W: Online 256-Lane Walk-B Search & Aligned 16-Slot-per-3-Words Table (`1,048,452` B Itemized / `1,048,480` B Aligned RAM)

Online search first executes `INIT_ONLINE_RAM` (explicitly zero-filling all `25,026` words of `TABLE`, zero-filling `AGE_128[0..127]`, initializing `LANE_TID[0..31]`, and seeding `R[0..409]` (256 walk-state planes and 154 retained planes; tap plane `R[410]` is recomputed by the first batch) from `seed8 ~ RAND()`, with zero initial RAM-state assumptions), then executes the fixed static straight-line native program `WALK_STEP_256` directly on fixed 256-bit word addresses `R[0..1383]` (`0`-gate `one-word-load256`/`one-word-store256`, zero interpreter loop), followed by Stage-1 (tap plane `R[410]`, `s1=12`), Tier-2 (`s2=7`), Stage-2 (91-bit OR), Stage-3 (`ctz256`, `shl256`, `_get_bits_256`, `_set_lane_256`, `_trail_seed_y8`), the exhibited aligned 16-slot-per-3-words table scan/insert below and, when the batch loop ends in status `DONE`, the end-of-run finishing pool `FIN_POOL` below (all emulated under `Mach(check=True)` in `experiments/r40_walkb.py`):
```text
INIT_ONLINE_RAM()  [explicit zero-fill of TABLE[0..25025], AGE_128[0..127], LANE_TID[0..31], and 256-lane seeding]:
  01  wi = 0; WHILE br(ult32(wi, 25026)):                                 ; 25027 ult32, 25027 br (add32+sel32)
  02    ea = add32(TBL_BASE, wi); ok = ult32(wi, 25026); IF NOT br(ok): HALT ; 25026*(2 add32, 1 ult32, 1 sel32)
  03    one-word-store256(ea, 0); wi = add32(wi, 1)                         ; 25026 table_st256 (0), 25026 add32
  04  wi = 0; WHILE br(ult32(wi, 128)):                                     ; charged in table_meta_* (+160 words)
  05    ea = add32(AGE_BASE, wi); ok = ult32(wi, 128); IF NOT br(ok): HALT
  06    one-word-store256(ea, 0); wi = add32(wi, 1)
  07  w = 0; WHILE br(ult32(w, 32)):                                        ; rolled 32-word LANE_TID init (charged in table_meta_*)
        ea = add32(LANE_TID_BASE, w); IF NOT br(ult32(w, 32)): HALT
        t0 = w << 3; word = t0 | (add32(t0,1)<<32) | (add32(t0,2)<<64) | (add32(t0,3)<<96) | (add32(t0,4)<<128) | (add32(t0,5)<<160) | (add32(t0,6)<<192) | (add32(t0,7)<<224)
        one-word-store256(ea, word); w = add32(w, 1)
  08  seed8 = RAND(); lane = 0; WHILE br(ult32(lane, 256)):                 ; rolled 256-lane seeding (charged in rec_calls_total & stage3_*)
        lmask = shl256(1, lane); _set_lane_256(lmask, _trail_seed_y8(seed8, lane)); lane = add32(lane, 1)

_set_lane_256(lmask, (Y[0..7], s0c, e37))  [rolled 410-plane branchless lane injection, ~55 instructions, charged in stage3_*]:
  ; Helper INJECT_WORD(base_r, nbits, wval, lmask, nlmask):
  ;   i = 0; WHILE br(ult32(i, nbits)):
  ;     ea = add32(base_r, i); IF NOT br(ult32(ea, R_END)): HALT
  ;     pw = one-word-load256(ea); bit = ne32(and32(wval, 1), 0); wval = wval >> 1
  ;     one-word-store256(ea, sel256(bit, or256(pw, lmask), and256(pw, nlmask))); i = add32(i, 1)
  01  nlmask = not256(lmask)                                                ; 1 not256
  02  s0c_perm = OR_{r=0..7} (ror32(s0c, (4*r+13) mod 32) & (0x01010101 << r)) ; 8 and32 + 7 or32 (fixed rotations = 0 gates)
  03  d9 = xor32(Y[1], Y[1]>>1)>>1; d12 = xor32(Y[4], Y[4]>>1)>>1; d14 = xor32(Y[6], Y[6]>>1)>>1 ; 3 xor32 (0 subtract32)
  04  INJECT_WORD(R_BASE+32*j, 32, Y[j], lmask, nlmask) for j=0..7          ; 256 planes R[0..255]
  05  INJECT_WORD(R_BASE+256, 29, s0c_perm, lmask, nlmask); INJECT_WORD(R_BASE+285, 32, e37, lmask, nlmask) ; R[256..316]
  06  INJECT_WORD(R_BASE+317, 30, d9, lmask, nlmask); INJECT_WORD(R_BASE+347, 30, d12, lmask, nlmask); INJECT_WORD(R_BASE+377, 30, d14, lmask, nlmask) ; R[317..406]
  07  INJECT_WORD(R_BASE+407, 3, s0c_perm>>29, lmask, nlmask)               ; R[407..409] (410 planes total; 424 loop/410 bounds/410 ea/410 inc = 1654 add32, 834 ult32, 834 sel32)

TABLE_SCAN(tag, tid)  [TABLE[0..25025]: 8,342 groups of 3 aligned 256-bit words, 16 x 48-bit slots per group at fixed bit offsets 48*sl, sl = 0..15]:
  01  gi = 0; wi = 0; WHILE br(ult32(gi, 8342)):                              ; 8,343 ult32, 8,343 br (add32+sel32)
  02    ok = ult32(wi, 25024); IF NOT br(ok): HALT                              ; 1 ult32 + 1 br; wi = 3*gi <= 25023
  03    ea0 = add32(TBL_BASE, wi); ea1 = add32(ea0, 1); ea2 = add32(ea0, 2)   ; 3 add32
  04    w0 = one-word-load256(ea0); w1 = one-word-load256(ea1); w2 = one-word-load256(ea2); hit = 0; h_sl = 0     ; 3 aligned loads (0 gates)
  05    UNROLL sl in 0..15:                                                  ; word q = (48*sl) div 256, bit offset o = (48*sl) mod 256: compile-time constants, fixed shifts = 0 gates
          v  = wrap64(w_q >> o); IF o + 48 > 256 (sl = 5, 10): v = or64(v, wrap64(w_(q+1) << (256 - o)))      ; 2 or64 per group
          s  = and64(v, 0xFFFFFFFFFFFF)                                     ; 16 and64
          eq = equal64(s, tag); hit = or64(hit, eq); h_sl = sel32(eq, sl, h_sl)   ; 16 eq64, 16 or64, 16 sel32
  06    IF br(hit): RETURN COLL_CAND(add32(gi << 4, h_sl), tid)              ; 1 br (+ 1 add32 once on hit; slot index 16*gi + h_sl)
  07    gi = add32(gi, 1); wi = add32(wi, 3)                                  ; 2 add32     (per group: 8 add32, 2 ult32, 19 sel32, 16 and64, 16 eq64, 18 or64)

TABLE_INSERT(tid, tag, lane, next_tid):
  01  tgi = tid >> 4; tsl = and32(tid, 15); wi = add32(add32(tgi, tgi), tgi)  ; fixed shift (0 gates), 1 and32, 2 add32 (3*tgi)
  02  ok = ult32(wi, 25024); IF NOT br(ok): HALT                                 ; 1 ult32 + 1 br
  03  ea0 = add32(TBL_BASE, wi); ea1 = add32(ea0, 1); ea2 = add32(ea0, 2)      ; 3 add32
  04  w0 = one-word-load256(ea0); w1 = one-word-load256(ea1); w2 = one-word-load256(ea2); n0 = w0; n1 = w1; n2 = w2    ; 3 aligned loads (0 gates)
  05  UNROLL sl in 0..15 (q = (48*sl) div 256, o = (48*sl) mod 256; fixed shifts = 0 gates):
        c = eq32(tsl, sl)                                                          ; 16 eq32
        n_q = sel256(c, or256(and256(w_q, ~(0xFFFFFFFFFFFF << o)), tag << o), n_q)   ; 16 and256, 16 or256, 16 sel256
        sl = 5, 10 (o + 48 > 256) also: n_(q+1) = sel256(c, or256(and256(w_(q+1), ~(0xFFFFFFFFFFFF >> (256 - o))), tag >> (256 - o)), n_(q+1))   ; +2 and256, +2 or256, +2 sel256
  06  one-word-store256(ea0, n0); one-word-store256(ea1, n1); one-word-store256(ea2, n2)    ; 3 aligned stores (0 gates)
  07  STORE_PACKED_2POW(LANE_TID, lane, next_tid); STORE_PACKED_2POW(AGE_128, lane, 0)       ; App. B.0 (charged in table_meta_*)
```


FIN_POOL()  [executed once, only if the batch loop of Phase W ended with status DONE; Gb is the ROM constant of Section 5.4a and (Gb_lo, Gb_hi) its 64-bit limbs; x[0..7], tf, tag, dp, wr, f, j, off, li, bl, bh, lane, lmask, tid are fixed registers; R[0..255] are the fixed walk-state planes; TABLE_SCAN and TABLE_INSERT are the routines above]:
```text
  01  off = and32(wrap32(RAND256()), 255); j = 0; bl = 0; bh = 0; li = 0                  ; 1 and32 (the RAND word and immediates cost 0)
  02  WHILE br(ult32(li, 256)):                                                            ; <= 257 ult32, 257 br (add32+sel32)
  03    lane = and32(add32(off, li), 255); lmask = shl256(1, lane)                         ; 1 add32, 1 and32, 1 variable shift (cap 6137)
  04    x[0..7] = 0; UNROLL w in 0..7, i in 0..31: x[w] = or32(x[w], ne256(and256(one-word-load256(R[32*w+i]), lmask), 0) << i)   ; 256 loads (cap 0), 256 and256, 256 ne256, 256 or32; fixed shifts = 0
  05    tid = LOAD_PACKED_2POW(LANE_TID, lane)                                              ; Appendix B.0, charged in table_meta_* (n_meta includes these 256 calls)
  06    DO:                                                                                ; one scalar walk step per iteration
  07      (x[0..7], tf) = RecProg(x[0..7])                                                  ; static 32-bit (298 xor32, 71 and32, 7 or32, 1 not32, 262 add32, 0 sub32), tf = tap bit of input point
  08      j = add32(j, 1); dp = IS_DP_EDGE(tf, x[0..7]); wr = eq32(j, 0); f = or32(dp, wr)  ; 1 add32, 10 ops (B.4.0: 1 xor32, 3 or32, 4 and32, 1 eq32, 1 ult32), 1 eq32, 1 or32
  09      IF br(f):                                                                         ; 1 br per step (add32 + sel32)
  10        IF br(dp):                                                                      ; 1 br
  11          tag = or64(and32(x[4], 0xFFFF), x[5] << 16); tag = sel64(eq64(tag, 0), 1, tag) ; 1 and32, 1 or64, 1 eq64, 1 sel64
  12          TABLE_SCAN(tag, tid)                                                          ; a tag hit RETURNs COLL_CAND(slot, tid) from FIN_POOL (scan line 06); charged in table_*
  13          TABLE_INSERT(tid, tag), lines 01-06 only (no metadata update)                 ; charged in table_*
  14        IF br(wr):                                                                      ; 1 br
  15          bl = add64(bl, 1); bh = add64(bh, eq64(bl, 0))                                ; 2 add64, 1 eq64
  16          IF br(and64(eq64(bl, Gb_lo), eq64(bh, Gb_hi))): HALT                          ; 2 eq64, 1 and64, 1 br   (Gb blocks of 2^32 steps = G steps executed)
  17        IF br(dp): BREAK                                                                ; 1 br
  18      WHILE 1
  19    li = add32(li, 1)                                                                   ; 1 add32
  20  HALT                                                                                  ; all 256 lanes finished without a tag hit
```

Counts of `FIN_POOL` (Section 5.4a): `<= G` executions of lines 07-09 (at most `G` steps in all), `<= Gb` executions of lines 10, 14-17 as wrap events (`4` PC branches, `2` `add64`, `3` `eq64`, `1` `and64`), `<= 256` executions of lines 10-13 and 17 as distinguished edges (`3` PC branches and tag assembly of line 11), `<= 256` executions of lines 02-05 and 19 (lane loop) and one final loop test; these are `fin_step_*`, `fin_misc_*`, `fin_lane_vsh256`, and `fin_ext_*` of Section 5.4a. The `256` `LOAD_PACKED_2POW` calls of line 05 are inside `n_meta` (Section 5.4).

### B.4 Phase R: Complete Lowered Two-Pass Checkpoint Recovery `RECOVER_2PASS` (`1,048,452` B RAM, `rec_ctrl_K`)

Reuses `TABLE[0..25025]` directly as `CHK_A = TBL_BASE` (`12513` aligned 256-bit words) and `CHK_B = TBL_BASE + 12513` (`12513` aligned 256-bit words; `25026 == 25026` exact). Every single subroutine below is lowered operation-by-operation into covered old-word-RAM primitives (max single-op cap `add64/sub64 = 314 << 6,375 = K`; zero `udiv`/`urem`/`mul`/`vsh`). Static `RecProg` calls (`RecProg(x)` returns the stepped state and, as a by-product, the tap bit `tf` of `x`, which only `WALK_P1` uses; `<= 2*cr + 15*(D_chk-1) + 2*(D_chk+2) < 2*cr + 17*D_chk = rec_calls`) are charged in `rec_xor32..rec_add32`; checkpoint 256-bit word loads/stores/packs (`<= 25028` `ST_CHK`, `<= 31 <= 64` `LD_CHK`) in `rec_chk_*`; `2` seed `xor32`s in `stage3_xor32`; `6` final `COMPRESS40` calls in `target_compressions`; and EVERY remaining control, arithmetic, DP-check, division, search, lockstep, address, and formatting primitive in `rec_ctrl_K`:
```text
B.4.0 LOWERED ARITHMETIC, PREDICATE, AND CHECKPOINT HELPERS (exact primitive counts):
  ADD128(alo,ahi,blo,bhi)    := rlo=add64(alo,blo); c=ult64(rlo,alo); rhi=add64(add64(ahi,bhi),c)  ; 4 ops
  ADD128_1(lo,hi)            := rlo=add64(lo,1); rhi=add64(hi, eq64(rlo,0))                        ; 3 ops
  SUB128_1(lo,hi)            := b=eq64(lo,0); rlo=sub64(lo,1); rhi=sub64(hi,b)                     ; 3 ops
  SUB128(alo,ahi,blo,bhi)    := bw=ult64(alo,blo); rlo=sub64(alo,blo); rhi=sub64(sub64(ahi,bhi),bw); 4 ops
  ULT128(alo,ahi,blo,bhi)    := sel64(eq64(ahi,bhi), ult64(alo,blo), ult64(ahi,bhi))               ; 4 ops
  EQ8(x[0..7], y[0..7])      := e=eq32(x[0],y[0]); UNROLL j=1..7: e=and32(e, eq32(x[j],y[j]))      ; 15 ops (8 eq32, 7 and32)
  IS_DP_EDGE(tf, x[0..7])    := z=or32(or32(xor32(x[0]>>12,0x7F),x[1]), or32(x[2],and32(x[3],0x03FFF000)))              ; fixed shift x[0]>>12: 0 gates
                                RETURN and32(and32(eq32(z,0), ult32(and32(x[3],0xFFF), Tp)), tf)                            ; 10 ops (exact match to the Walk-B edge DP: tf = tap of the stepped point, x = its output)
  ST_CHK(base, idx, y[0..7]) := st256=or256(...) [7 or256 in rec_chk_or256]; ea=add32(base,idx);
                                IF NOT br(ult32(idx,12513)): HALT; one-word-store256(ea,st256)  ; 4 ctrl ops (+ rec_chk_st256)
  LD_CHK(base, idx) -> y     := ea=add32(base,idx); IF NOT br(ult32(idx,12513)): HALT; st256=one-word-load256(ea);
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

B.4.2 LOWERED NESTED 3-LEVEL PASS-1 WALK (WALK_P1, 2 calls, exact <= cr steps/call, 16 <= 16 ctrl ops/step):
  ; Compile-time ROM constants: kchk=12512, (D_hi,D_lo)=(162148820790,5290024002584519493), rem_last=cr-(kchk-1)*D_chk -> (L_hi,L_lo)=(162148820790,5290024002584513876)
  WALK_P1(seed[0..7], base_chk) -> (found, len_lo, len_hi, dp[0..7]):
    01  x[0..7]=seed[0..7]; base_lo=0; base_hi=0; found=0; ci=0
    02  WHILE br(ult32(ci, 12512)):                                      ; <= kchk iters -> <= kchk ST_CHK calls
    03    ST_CHK(base_chk, ci, x[0..7])                                   ; 4 ctrl ops
    04    is_last=eq32(ci, 12511); chunk_hi=sel64(is_last,L_hi,D_hi); chunk_lo=sel64(is_last,L_lo,D_lo)
    05    gh=0; WHILE br(ult64(gh, add64(chunk_hi, 1))):                  ; <= D_hi+1 iters/chunk, 19 <= 32 ctrl ops/iter
    06      is_tail=eq64(gh, chunk_hi); IF br(and64(is_tail, eq64(chunk_lo, 0))): BREAK
    07      end_lo=sel64(is_tail, chunk_lo, 0); j_lo=0
    08      DO:                                                           ; exact 16 <= 16 ctrl ops/step (<= cr steps/call)
              (x[0..7], tf) = RecProg(x[0..7])                            ; static 32-bit (charged in rec_xor32..rec_add32); tf = tap bit of the input point, computed inside RecProg
              j_lo = add64(j_lo, 1)                                       ; 1 add64
              dp   = IS_DP_EDGE(tf, x[0..7])                               ; 10 ops (1 xor32, 3 or32, 4 and32, 1 eq32, 1 ult32)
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
          na[0..7]=RecProg(xa[0..7]); nb[0..7]=RecProg(xb[0..7])          ; <= 2*(D_chk+2) in rec_xor32..rec_add32
          IF br(EQ8(na,nb)): IF br(EQ8(xa,xb)): HALT; pa=xa; pb=xb; found_c=1; BREAK
          xa=na; xb=nb; (ls_lo,ls_hi)=ADD128_1(ls_lo,ls_hi)
    11  IF NOT br(found_c): HALT
    12  UNROLL j=0..7: Ma_w[j]=W_PRE[j]; Mb_w[j]=W_PRE[j]; Ma_w[8+j]=sub32(pa[j],OFF_SHIFT[8+j]); Mb_w[8+j]=sub32(pb[j],OFF_SHIFT[8+j])
    13  Ha=COMPRESS40(COMPRESS40(COMPRESS40(IV,B0_W),Ma_w),PAD_128); Hb=COMPRESS40(COMPRESS40(COMPRESS40(IV,B0_W),Mb_w),PAD_128) ; 6 in target_compressions
    14  IF NOT br(EQ8(Ha,Hb)): HALT; OUTPUT (B0_W || Ma_w, B0_W || Mb_w)

B.4.4 EXACT WORST-CASE PRIMITIVE BOUND DERIVATION (rec_ctrl_K = 1198409292865011636745122738342219632):
  Stage R1 inner (2x WALK_P1, <= N_P1 = 2*cr = 74849731801480699639243504365300958):        16*N_P1 <= 16*N_P1
  Stage R1 gh-slices (<= N_GH = 2*kchk*(D_hi+1) = 4057612091473984):     19*N_GH <= 32*N_GH
  Stage R3 EVAL_AT_QR (<= 15 calls, N_BS = 15*D_chk = 44866766984583219892449351241995):  9*N_BS <= 16*N_BS
  Stage R4 Lockstep (<= N_LS = D_chk+2 = 2991117798972214659496623416135):              26*N_LS <= 32*N_LS
  Tail (2*kchk ci-hdrs <= 400,384 + 2x DIVMOD128 <= 6,668 + R2/R3/R4/R5 <= 1,400): <= 408,452 <= 1,048,576
  RecProg check: 2*cr + 15*(D_chk-1) + 2*(D_chk+2) = 2*cr + 17*D_chk - 11 < rec_calls = 74900580804063227288454946963375219
  LD_CHK/ST_CHK check: ST_CHK <= 2*kchk <= 25028; LD_CHK <= 1+15+14+1 = 31 <= 64
```

```text
B.4.5 LOWERED FINAL MESSAGE MATERIALIZATION AND SUPPLIED-ADDRESS OUTPUT (rec_out_*):
  The Ma_w/Mb_w arrays of B.4.3 line 12 are 32 fixed 32-bit registers, not RAM arrays: Ma_w[0..7] = Mb_w[0..7] = W_PRE[0..7] are compile-time constants (16 load_immediate[32], cap 0, charged in rec_out_imm32); for j=0..7, dA[j] = Ma_w[8+j] = sub32(pa[j],OFF_SHIFT[8+j]) and dB[j] = Mb_w[8+j] = sub32(pb[j],OFF_SHIFT[8+j]) (16 subtract[32], cap 154, charged in rec_out_sub32). No heap, list, byte serialization, runtime allocation, or RAM materialization exists.
  OUTPUT of B.4.3 line 14 is the following straight-line supplied-address circuit, executed only after the 6 charged COMPRESS40 calls and EQ8(Ha,Hb) succeed. The caller supplies 8 fixed aligned output word addresses OUT_A[0..3], OUT_B[0..3] through the supplied-address interface, aliasing the already-charged TABLE words TBL_BASE+0..7 after their last checkpoint use (zero additional peak RAM). All addresses are compile-time constants: zero address arithmetic, zero bounds branches, zero library/system I/O. The output contract is word-addressed: for X in {A,B}, the word stored at OUT_X[k] holds message words X[8k..8k+7] in lanes j=0..7 (lane j = bits 32j..32j+31), exactly the PACK8 order below:
    OA0 = CONST256(0[0..7]);   OA1 = SHL256(ZEXT256(B0_W[15]),224);   OA2 = CONST256(W_PRE[0..7]);   OA3 = PACK8(dA[0..7])
    OB0 = CONST256(0[0..7]);   OB1 = SHL256(ZEXT256(B0_W[15]),224);   OB2 = CONST256(W_PRE[0..7]);   OB3 = PACK8(dB[0..7])
    PACK8(y[0..7]) := or256(or256(or256(or256(or256(or256(or256(y[0], y[1]<<32), y[2]<<64), y[3]<<96), y[4]<<128), y[5]<<160), y[6]<<192), y[7]<<224)  ; 7 or256, fixed shifts 0
    UNROLL k=0..3: one-word-store256(OUT_A[k], OA_k); one-word-store256(OUT_B[k], OB_k)  ; 8 stores, cap 0 (rec_out_st256)
  Each 32-bit result is zero-extended by the width-typed 32-bit operation and placed at its fixed lane by a compile-time fixed shift (0 gates), exactly the ST_CHK packing idiom of B.4.0: ZEXT256 is that zero extension and SHL256 is one fixed-shift256 (both 0 gates), so the 14 or256 are charged in rec_out_or256 (cap 256). B0_W[0..14] are compile-time zero constants; B0_W[15] is the runtime 32-bit word already materialized by B.1 line 264 (no new operation), and SHL256(ZEXT256(B0_W[15]),224) has only lane 7 nonzero. CONST256 words are compile-time constants (0 gates). The common third block PAD_128 is fixed public input and is not message-specific output.
  Exact output data-path count: 16 subtract[32] (rec_out_sub32), 16 load_immediate[32] (rec_out_imm32), 14 or[256] (rec_out_or256), 8 one-word-store256 (rec_out_st256). The B.4.4 tail allowance R5 <= 1,400 remains conservative control slack and is not reduced; these separately charged data-path ops are additional, never substituted for missing control.
  Output correctness: OA0||OA1||OA2||OA3 = B0_W || W_PRE || (pa-OFF_SHIFT) = B0_W || Ma_w and OB0||OB1||OB2||OB3 = B0_W || Mb_w, exactly the pair verified by line 13, so the emitted 128-byte messages are precisely those whose common-PAD_128 third-block compressions are equal.
```
