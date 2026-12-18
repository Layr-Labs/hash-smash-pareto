# BLAKE3 Reduced to 3 Rounds: Zero-Prefix 1-Block DP Collision Search

## 1. Target and Message Family
Target profile: `blake3-r3-prefix-v1` (BLAKE3 64-byte single-block compression, `3` rounds, standard IV, flags `CHUNK_START|CHUNK_END|ROOT = 11`, counter `0`, block_len `64`, full 256-bit output).
Messages are 64 bytes: `m[0..7] = 0x00000000` (32 zero bytes) and `m[8..15] = y` (little-endian 256-bit walk variable).
Because `v[0..15]` at entry and `m[0..7]` are compile-time constants, all four column quarter-rounds of round `0` evaluate to constants (0 runtime gates).

## 2. Exact Boolean Circuit F(y) (collision-gates-v3)
Two-input AND and XOR gates cost 1; complemented wires, constants, fixed wiring, and fanout cost 0.
Each 32-bit addition uses 1-AND 4-XOR ripple-carry / carry-save full adders (constant 0/1 folded); rotations (16, 12, 8, 7) are free wire permutations; final chaining output is `v[i] ^ v[i+8]` for `i = 0..7`.
Exact verified gate count of `F(y)` at `3` rounds: `3070` AND + `14650` XOR = `17720` gates.
Reference test vector (verified bit-for-bit against `verifier/blake3.py:blake3`):
  msg_hex = `000000000000000000000000000000000000000000000000000000000000000023a9011117323cf1fc77cf310d6108c565a4a79d9dbed4828ab11246553a9c12`
  digest  = `9ddaa9cc37f09ea5c331759aa66138c5dd563e4ead5a0f348a9d07bf26134244`

## 3. Distinguished-Point Search Parameters and Memory
Total main-loop step budget: `L = 343685190590147848098008353506085893570` (`1.01 * 2^128` evaluations of `F`).
Distinguished-point predicate: low `114` bits of `y` are zero (`theta = 2^-114`).
Max trail length cap: `T_max = 415383748682786210282439706337607680` (`20 * 2^114`).
DP table: `M = 32768` (`2^15`) aligned `128`-bit entries (112-bit tag + 16-bit start index) = `524,288` bytes (`0.5 MiB`).
Total memory including state, counters, and fixed circuit description is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`, zero memory penalty).
Main-loop + recovery evaluation count: `L + 2*T_max = 344515958087513420518573232918761108930` evaluations of `F`.
DP table accesses are capped at `MAX_DPS = 32768` addressed reads and `32768` addressed writes (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).

## 4. Per-Step Control, Recovery, and Verification Gate Counts
DP predicate check (low 114 bits == 0): `113` gates per step.
Global step counter increment & limit compare (129-bit): `257 + 257` gates per step.
Trail-length increment & cap compare (119-bit): `237 + 237` gates per step.
Recovery equality comparison (`x_a == x_b`, 256-bit): `255` gates per step (conservatively charged on every step).
Total per-step control overhead: `1356` gates per step.
Trail-start initialization across at most `32768` trails: `8388608` gates.
One-time message output formation for both 64-byte colliding messages: `1048576` gates.
Final candidate-pair verification: `2` literal `3`-round single-block BLAKE3 compressions.

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling the fixed function `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP predicate `theta = 2^-114` and table capacity `M = 2^15`.
Under H1, the collision probability in `L = 1.01 * 2^128` steps is `1 - exp(-L^2 / (2N)) = 1 - exp(-1.01^2 / 2) = 0.399543`.
Expected number of completed DP trails is `L * theta = 1.01 * 2^14 = 16,548` (50.5% table load factor); table-overflow probability is `< 2^-1000` by Chernoff bound.
Per-trail truncation probability at `T_max = 20 / theta` is `exp(-20) < 2.1e-9`; union bound across all trails is `< 3.5e-5`.
Therefore under H1, total success probability is at least `0.39` (strictly exceeding the minimum required `0.39`).
