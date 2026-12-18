# SHA3-256 Reduced to 7 Rounds: Audited `ker(theta)` Subspace DP Search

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

## 3. Distinguished-Point Search Parameters, Coverage, and Memory
Main-loop step budget: `L = 343685190590147848098008353506085893570` (`1.01 * 2^128`), plus recovery `2*T_max = 830767497365572420564879412675215360` and overshoot `1` step.
Total evaluated steps of `F`: `L + 2*T_max + 1 = 344515958087513420518573232918761108931`.
Distinguished-point predicate: low `114` bits of `y` equal zero (`theta = 2^-114`).
Max trail length cap: `T_max = 415383748682786210282439706337607680` (`20 * 2^114`).
DP table: `M = 32768` (`2^15`) aligned `128`-bit entries (112-bit tag + 16-bit start index) = `524,288` bytes (`0.5 MiB`).
Total memory including state, counters, and circuit description is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`).
DP table accesses are hard-capped at `MAX_DPS = 32768` addressed reads and `32768` addressed writes (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).

## 4. Control, Setup, Recovery, and Verification Charges
Per-step control: DP check (`113`) + 129-bit step inc/cmp (`257+257`) + 119-bit tlen inc/cmp (`237+237`) + 256-bit recovery equality (`255`, conservatively charged on every step) = `1356` gates/step.
Total per-step control overhead across `344515958087513420518573232918761108931` steps: `1356` gates per step.
Trail-start initialization across at most `32768` trails: `8388608` gates.
Setup and preprocessing: `1048576` gates.
One-time message output formation for both 135-byte colliding messages: `1048576` gates.
Final candidate-pair verification: `2` literal `7`-round single-block SHA3-256 permutations.

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-114` and table capacity `M = 2^15`.
Under H1, collision probability in `L = 1.01 * 2^128` steps is `1 - exp(-L^2 / (2N)) = 1 - exp(-1.01^2 / 2) = 0.399543`.
Expected completed trails = `1.01 * 2^14 = 16,548` (50.5% load factor); overflow probability `< 2^-1000` by Chernoff bound.
Per-trail truncation probability at `T_max = 20 / theta` is `exp(-20) < 2.1e-9`; union bound `< 3.5e-5`.
Therefore under H1, total success probability is at least `0.39` (strictly exceeding minimum `0.39`).
