# SHA3-256 Reduced to 7 Rounds: Rows-(0,2) `ker(theta)` Zero-AND-Round-0 8-Way Packed DP Search (v5)

## 1. Target and Message Family
Target profile: `sha3-256-r7-prefix-v1` (FIPS 202 SHA3-256, rate 1088 / capacity 512, Keccak-f[1600] prefix rounds `0..6`, delimited suffix `0x06`, full 256-bit digest).
Messages are 135 bytes (single padded block of 136 bytes; byte 135 is `0x86` in lane 16 top byte).
The 256-bit walk variable `y = (y_0, y_1, y_2, y_3)` is placed in **rows `(0, 2)`**: `A[x, 0] = A[x, 2] = y_x` (lane indices `(0,10), (1,11), (2,12), (3,13)`); all other 17 lanes are constants (zero except lane-16 padding).
Because every column `x = 0..4` contains `y_x ^ y_x = 0`, every column parity `C[x]` at round 0 is constant, **and** `pi` separates rows `(0, 2)` so no two variable lanes are adjacent inside Round 0 `chi` — reducing Round 0 to **0 AND gates** and saving `677` gates across Rounds 0+1 compared to rows `(0, 1)`.

## 2. Explicit Boolean Circuit Gate Breakdown (collision-gates-v3)
Model: 2-input AND and XOR cost 1; NOT, constants, fixed wiring, and fanout cost 0.
| Component | AND | XOR | Total |
|---|---:|---:|---:|
| Round `0` | 0 | 189 | 189 |
| Round `1` | 1588 | 2913 | 4501 |
| Round `2` | 1600 | 4800 | 6400 |
| Round `3` | 1600 | 4800 | 6400 |
| Round `4` | 1600 | 4800 | 6400 |
| Round `5` | 1600 | 4800 | 6400 |
| Round `6` | 256 | 2176 | 2432 |
| **Total `F(y)` per evaluation** | **`8244`** | **`24478`** | **`32722`** |
Reference test vector (verified bit-for-bit against `verifier/keccak.py:sha3_256`):
  msg_hex = `4f43c2e204c04b2d2145705f98258279d07e3fd7d7e82b631351531e4a06323b0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004f43c2e204c04b2d2145705f98258279d07e3fd7d7e82b631351531e4a06323b0000000000000000000000000000000000000000000000`
  digest  = `14db9e5d0c0d1945069942e38143664eb963c086c3c8e94bbf296b6438900f16`

## 3. Distinguished-Point Search Parameters, 8-Way Packed Table, and Memory
Main-loop step budget (including 1 overshoot step): `L + 1 = 338580955086333771146057734394609370399` (`floor(0.995 * 2^128) + 1`, fits in `128` bits).
Worst-case collision recovery budget: `3*T_max = 2367687367491881398609906326124363776` (`T_max = 789229122497293799536635442041454592 = 19 * 2^115`, fits in `120` bits).
Total evaluated steps of `F`: `L + 3*T_max + 1 = 340948642453825652544667640720733734175`.
Distinguished-point predicate: low `115` bits of `y` equal zero (`theta = 2^-115`).
8-way set-associative packed DP table: `8192` buckets x `8` slots (`65,536` slots) packed two per `128`-bit word = `32768` (`2^15`) aligned `128`-bit words = `524,288` bytes (`0.5 MiB`).
Each `64`-bit DP slot stores: bit `63` = `valid` (`1` occupied, `0` empty), bits `62..14` = `49`-bit tag (`y[128..176]`), bits `13..0` = `14`-bit deterministic start-seed index `idx < 16384`.
Because `tlen` is not stored in the 64-bit DP entry, recovery re-walks the stored trail from its start seed once to measure `tlen_stored <= T_max`, then aligns and walks both trails in lockstep (`<= 2*T_max`), totaling at most `3*T_max` steps.
Total memory including state, counters, DP table (`0.5 MiB`), and circuit description is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`).
DP table accesses are hard-capped at `K_CAP = 16384` completed trails: `65536` addressed `128`-bit reads (`4` packed words per 8-way bucket) and `16384` addressed `128`-bit writes (`1` RMW insert per DP) (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).

## 4. Control, Tag-Compare, Setup, Recovery, and Verification Charges
Main-loop per-step control (split from recovery equality): DP check (`114` AND) + `128`-bit step inc (`255`) + carry-only const compare `step < L+1` (`127`) + `120`-bit tlen inc (`239`) + carry-only const compare `tlen < T_max` (`119`) = `854` gates/step.
Total main-loop control across `338580955086333771146057734394609370399` steps: `854` gates per step.
Recovery per-step control: main-loop control (`854`) + non-constant `256`-bit equality (`256 XOR + 255 AND = 511`) = `1365` gates/step.
Total recovery control across `2367687367491881398609906326124363776` steps: `1365` gates per step.
8-way packed DP lookup/insert control per DP: `8*(49 XOR + 48 AND) = 776` tag compares + `8` valid-AND-match + `14` priority empty select + `210` (`14`-bit matching-idx mux) + `7` any-match OR + `12` write-way select + `64` RMW half-word mux + `40` (`14`-bit trail-count inc/cmp) = `1131` gates/DP; across `16384` DPs = `18530304` gates.
Trail-start initialization (`14`-bit inc `27` + `256`-bit fixed domain-sep XOR `256` = `283` gates/trail) across `16384` trails = `4636672` gates.
Setup and register initialization (`128 + 120 + 14 + 256 + 256`): `774` gates.
One-time message output formation for both 135-byte colliding messages (2 x 1080b XOR copy): `2160` gates.
Final candidate-pair verification: `2` literal `7`-round single-block SHA3-256 permutations.

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-115` and 8-way table of `8192` buckets x `8` slots (`64`-bit packed slots).
Under H1, raw birthday collision probability in `L = floor(0.995 * 2^128)` steps is `1 - exp(-L^2 / (2N)) = 0.390437`.
Expected completed trails = `0.995 * 2^13 = 8151.0` (`lambda = 0.995` trails/bucket); bucket-overflow probability is `P(Poisson(0.995) >= 8) = 9.89e-06`.
Chernoff upper tail on total trail count exceeding `K_CAP = 16384`: `P(Poisson(8151.0) > 16384) <= 10^-1392` (negligible).
Per-trail truncation probability at `T_max = 19 / theta` is `exp(-19) = 5.60e-9`; union bound over `16384` trails is `9.18e-05`; `49`-bit tag false-positive bound is `<= C(16384,2) / 2^49 = 2.38e-07`; single-trail self-loop probability is `< 10^-180`.
Therefore under H1, net success probability is at least `0.390341` (strictly exceeding claimed `0.39`).

## 6. Inline Freestanding Controller Pseudocode (Hard-Enforcing All Bounds)
```c
/* Hard-enforced bounds: step < L+1 (128b), tlen < T_max (120b), k < 16384 (14b) */
// seed(idx) = (0x5A37000000000000ULL << 192) | (idx & 0x3FFFU)
// dp_table[8192][4] of u128 (0.5 MiB); each u128 holds two 64-bit slots: [valid:1 | tag:49 | idx:14]
// while (k < 16384 && step < L+1) {
//   cur = walk_F(cur); step++; tlen++;
//   if (is_dp(cur)) {
//     b = bucket_of(cur); // y[115..127]
//     read 4 u128 words = 8 slots; match (valid && tag_eq); else find first !valid;
//     if (matched) recover_lockstep(seed(s_idx), seed(cur_idx)) /* <= 3*T_max */;
//     else if (empty >= 0) RMW write packed slot into dp_table[b][empty>>1];
//     k++; cur_idx = k; cur = seed(cur_idx); tlen = 0;
//   } else if (tlen == T_max) { cur = seed(cur_idx); tlen = 0; }
// }
```
