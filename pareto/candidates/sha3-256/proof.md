# SHA3-256 Reduced to 7 Rounds: Audited `ker(theta)` Subspace 4-Way DP Search (v3)

## 1. Target and Message Family
Target profile: `sha3-256-r7-prefix-v1` (FIPS 202 SHA3-256, rate 1088 / capacity 512, Keccak-f[1600] prefix rounds `0..6`, delimited suffix `0x06`, full 256-bit digest).
Messages are 135 bytes (single padded block of 136 bytes; byte 135 is `0x86` in lane 16 top byte).
The 256-bit walk variable `y = (y_0, y_1, y_2, y_3)` is placed in lanes `A[x, 0] = A[x, 1] = y_x` for `x = 0, 1, 2, 3`; all other 17 lanes are constants.
Because every column `x = 0..4` contains `y_x ^ y_x = 0` (or only constants), every column parity `C[x]` at round 0 is a compile-time constant.

## 2. Explicit Boolean Circuit Gate Breakdown (collision-gates-v3)
Model: 2-input AND and XOR cost 1; NOT, constants, fixed wiring (rho/pi), iota flips, and fanout cost 0.
Round 0 theta evaluates to 0 gates and constant-folds chi on rows `y = 2, 3, 4`. Final round `r - 1` computes only the 5 lanes entering row-0 chi and outputs only lanes `0..3`.
| Component | AND | XOR | Total |
|---|---:|---:|---:|
| Round `0` | 192 | 3 | 195 |
| Round `1` | 1600 | 3572 | 5172 |
| Round `2` | 1600 | 4800 | 6400 |
| Round `3` | 1600 | 4800 | 6400 |
| Round `4` | 1600 | 4800 | 6400 |
| Round `5` | 1600 | 4800 | 6400 |
| Round `6` | 256 | 2176 | 2432 |
| **Total `F(y)` per evaluation** | **`8448`** | **`24951`** | **`33399`** |
Reference test vector (verified bit-for-bit against `verifier/keccak.py:sha3_256`):
  msg_hex = `9e2bc5bf409afd1694a770c3cadaa92bfe86492b0bbe78a3bedc6559ea92e99500000000000000009e2bc5bf409afd1694a770c3cadaa92bfe86492b0bbe78a3bedc6559ea92e995000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`
  digest  = `ec8a47de801f4f6bb9f6034c118d7d2ac563730ce6d0f1291dae33e2ebb07be7`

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
One-time message output formation for both 135-byte colliding messages: `1048576` gates.
Final candidate-pair verification: `2` literal `7`-round single-block SHA3-256 permutations.

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-116` and 4-way table of `8192` buckets x `4` slots.
Under H1, raw birthday collision probability in `L = 1.01 * 2^128` steps is `1 - exp(-L^2 / (2N)) = 0.399534`.
Expected completed trails = `1.01 * 2^12 = 4,137` (`lambda = 0.5050` trails/bucket); probability a colliding DP's bucket already holds 4 other DPs is `P(Poisson(0.5050) >= 4) = 0.001816`.
Per-trail truncation probability at `T_max = 18 / theta` is `exp(-18) = 1.52e-8`; union bound over `8192` trails is `0.000125`; 112-bit tag false-positive bound is `6.46e-27`; single-trail self-loop probability is `<= T_max^2 / (2N) < 10^-180`.
Therefore under H1, net success probability is at least `0.398684` (strictly exceeding claimed `0.39`).
