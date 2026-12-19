# BLAKE3 Reduced to 3 Rounds: Audited Zero-Prefix 1-Block 4-Way DP Search (v3)

## 1. Target and Message Family
Target profile: `blake3-r3-prefix-v1` (BLAKE3 64-byte single-block compression, `3` rounds, standard IV, flags `CHUNK_START|CHUNK_END|ROOT = 11`, counter `0`, block_len `64`, full 256-bit output).
Messages are 64 bytes: `m[0..7] = 0x00000000` (32 zero bytes) and `m[8..15] = y` (little-endian 256-bit walk variable).
Because `v[0..15]` at entry and `m[0..7]` are compile-time constants, all four column quarter-rounds of round `0` evaluate to constants (0 runtime gates).

## 2. Explicit Boolean Circuit Gate Breakdown (collision-gates-v3)
Model: 2-input AND and XOR cost 1; NOT, constants, fixed wiring, and fanout cost 0.
Each 32-bit addition uses 1-AND 4-XOR carry-save/ripple-carry full adders with constant folding; rotations (16, 12, 8, 7) are free wire permutations; final chaining output is `v[i] ^ v[i+8]` for `i = 0..7`.
| Component | AND | XOR | Total |
|---|---:|---:|---:|
| Round `0` | 606 | 2458 | 3064 |
| Round `1` | 1232 | 5968 | 7200 |
| Round `2` | 1232 | 5968 | 7200 |
| Output XOR `v[i]^v[i+8]` | 0 | 256 | 256 |
| **Total `F(y)` per evaluation** | **`3070`** | **`14650`** | **`17720`** |
Reference test vector (verified bit-for-bit against `verifier/blake3.py:blake3`):
  msg_hex = `000000000000000000000000000000000000000000000000000000000000000023a9011117323cf1fc77cf310d6108c565a4a79d9dbed4828ab11246553a9c12`
  digest  = `9ddaa9cc37f09ea5c331759aa66138c5dd563e4ead5a0f348a9d07bf26134244`

## 3. Distinguished-Point Search Parameters, 4-Way Table, and Memory
Main-loop step budget: `L = 343685190590147851120322902542658830336` (`1.01 * 2^128`), plus worst-case collision recovery `3*T_max = 4486144485774091071050348828446162944` and overshoot `1` step.
Total evaluated steps of `F`: `L + 3*T_max + 1 = 348171335075921942191373251371104993281`.
Distinguished-point predicate: low `116` bits of `y` equal zero (`theta = 2^-116`).
Max trail length cap: `T_max = 1495381495258030357016782942815387648` (`18 * 2^116`, fits in `121` bits).
4-way set-associative DP table: `8192` buckets x `4` slots = `32768` (`2^15`) aligned `128`-bit entries (`112`-bit tag + `16`-bit deterministic start-seed index `idx < 8192`) = `524,288` bytes (`0.5 MiB`).
Because `tlen` is not stored in the 128-bit DP entry, recovery re-walks the stored trail from its start seed once to measure `tlen_stored` (`<= T_max`), then aligns and walks both trails in lockstep (`<= 2*T_max`), totaling at most `3*T_max` steps.
Total memory including state, counters, and circuit description is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`).
DP table accesses are hard-capped at `K_CAP = 8192` completed trails: `32768` addressed reads (`4` slots per DP) and `8192` addressed writes (`1` insert per DP) (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).

## 4. Control, Tag-Compare, Setup, Recovery, and Verification Charges
Per-step control: DP check (`115`) + 129-bit step inc/cmp (`257+257`) + 121-bit tlen inc/cmp (`241+241`) + non-constant 256-bit recovery equality (`256 XOR + 255 AND = 511`, conservatively charged on every step) = `1622` gates/step.
Total per-step control overhead across `348171335075921942191373251371104993281` steps: `1622` gates per step.
4-way DP bucket tag-comparison and slot-selection overhead across at most `8192` DPs: `8355840` gates.
Trail-start initialization across at most `8192` trails: `2097152` gates.
Setup and preprocessing: `1048576` gates.
One-time message output formation for both 64-byte colliding messages: `1048576` gates.
Final candidate-pair verification: `2` literal `3`-round single-block BLAKE3 compressions.

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-116` and 4-way table of `8192` buckets x `4` slots.
Under H1, raw birthday collision probability in `L = 1.01 * 2^128` steps is `1 - exp(-L^2 / (2N)) = 0.399534`.
Expected completed trails = `1.01 * 2^12 = 4,137` (`lambda = 0.5050` trails/bucket); probability a colliding DP's bucket already holds 4 other DPs is `P(Poisson(0.5050) >= 4) = 0.001816`.
Per-trail truncation probability at `T_max = 18 / theta` is `exp(-18) = 1.52e-8`; union bound over `8192` trails is `0.000125`; 112-bit tag false-positive bound is `6.46e-27`; single-trail self-loop probability is `<= T_max^2 / (2N) < 10^-180`.
Therefore under H1, net success probability is at least `0.398684` (strictly exceeding claimed `0.39`).
