# SHA3-256 Reduced to 7 Rounds: Exhibited `ker(theta)` Subspace 4-Way DP Search (v4)

## 1. Target and Message Family
Target profile: `sha3-256-r7-prefix-v1` (FIPS 202 SHA3-256, rate 1088 / capacity 512, Keccak-f[1600] prefix rounds `0..6`, delimited suffix `0x06`, full 256-bit digest).
Messages are 135 bytes (single padded block of 136 bytes; byte 135 is `0x86` in lane 16 top byte).
The 256-bit walk variable `y = (y_0, y_1, y_2, y_3)` is placed in lanes `A[x, 0] = A[x, 1] = y_x` for `x = 0, 1, 2, 3`; all other 17 lanes are constants.
Because every column `x = 0..4` contains `y_x ^ y_x = 0` (or only constants), every column parity `C[x]` at round 0 is a compile-time constant.

## 2. Explicit Boolean Circuit Gate Breakdown (collision-gates-v3)
Model: 2-input AND and XOR cost 1; NOT, constants, fixed wiring (rho/pi), iota flips, and fanout cost 0.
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
Exhibited freestanding controller: `search.c` (hard-enforces `L+1`, `T_max`, `K_CAP = 8192`, and `3*T_max` recovery).
Main-loop step budget (including 1 overshoot step): `L + 1 = 343685190590147848098008353506085893571` (`floor(1.01 * 2^128) + 1`, fits in `129` bits).
Worst-case collision recovery budget: `3*T_max = 4486144485774091071050348828446162944` (`T_max = 1495381495258030357016782942815387648 = 18 * 2^116`, fits in `121` bits).
Total evaluated steps of `F`: `L + 3*T_max + 1 = 348171335075921939169058702334532056515`.
Distinguished-point predicate: low `116` bits of `y` equal zero (`theta = 2^-116`).
4-way set-associative DP table: `8192` buckets x `4` slots = `32768` (`2^15`) aligned `128`-bit entries (`1`-bit valid + `114`-bit tag + `13`-bit start-seed index `idx < 8192`) = `524,288` bytes (`0.5 MiB`).
Because `tlen` is not stored in the 128-bit DP entry, recovery re-walks the stored trail from its start seed once to measure `tlen_stored <= T_max`, then aligns and walks both trails in lockstep (`<= 2*T_max`), totaling at most `3*T_max` steps.
Total memory including state, counters, DP table (`0.5 MiB`), and circuit description is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`).
DP table accesses are hard-capped at `K_CAP = 8192` completed trails: `32768` addressed reads (`4` slots per DP) and `8192` addressed writes (`1` insert per DP) (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).

## 4. Control, Tag-Compare, Setup, Recovery, and Verification Charges
Main-loop per-step control (split from recovery equality): DP check (`115` AND) + `129`-bit step inc (`257`) + carry-only const compare `step < L+1` (`128`) + `121`-bit tlen inc (`241`) + carry-only const compare `tlen < T_max` (`120`) = `861` gates/step.
Total main-loop control across `343685190590147848098008353506085893571` steps: `861` gates per step.
Recovery per-step control: main-loop control (`861`) + non-constant `256`-bit equality (`256 XOR + 255 AND = 511`) = `1372` gates/step.
Total recovery control across `4486144485774091071050348828446162944` steps: `1372` gates per step.
4-way DP lookup/insert control per DP (`search.c`): `4*(114 XOR + 113 AND) = 908` tag compares + `4` valid-AND-match + `5` priority empty-slot select + `91` (`13`-bit matching-idx mux) + `3` any-match OR + `6` write-way select + `37` (`13`-bit trail-count inc/cmp) = `1054` gates/DP; across `8192` DPs = `8634368` gates.
Trail-start initialization (`search.c`: `13`-bit inc `25` + `256`-bit fixed domain-sep XOR `256` = `281` gates/trail) across `8192` trails = `2301952` gates.
Setup and register initialization (`129 + 121 + 13 + 256 + 256`): `775` gates.
One-time message output formation for both 135-byte colliding messages (2 x 1080b XOR copy): `2160` gates.
Final candidate-pair verification: `2` literal `7`-round single-block SHA3-256 permutations.

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-116` and 4-way table of `8192` buckets x `4` slots.
Under H1, raw birthday collision probability in `L = floor(1.01 * 2^128)` steps is `1 - exp(-L^2 / (2N)) = 0.399534`.
Expected completed trails = `1.01 * 2^12 = 4136.96` (`lambda = 0.5050` trails/bucket); bucket-overflow probability is `P(Poisson(0.5050) >= 4) = 0.001816`.
Chernoff upper tail on total trail count exceeding `K_CAP = 8192`: `P(Poisson(4136.96) > 8192) <= 10^-669.6` (negligible).
Per-trail truncation probability at `T_max = 18 / theta` is `exp(-18) = 1.52e-8`; union bound over `8192` trails is `0.000125`; `114`-bit tag false-positive bound is `<= C(8192,2) / 2^114 = 1.62e-27`; single-trail self-loop probability is `< 10^-180`.
Therefore under H1, net success probability is at least `0.398684` (strictly exceeding claimed `0.39`).
