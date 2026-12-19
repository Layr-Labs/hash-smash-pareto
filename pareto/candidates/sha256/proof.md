# SHA-256 Reduced to 64 Rounds: Audited Kepler Zero-Prefix & 4-Step Tail-Shear 4-Way DP Search (v3)

## 1. Target and Message Family
Target profile: `sha256-r64-prefix-v1` (FIPS 180-4 SHA-256 rounds `0..63` inclusive, standard IV, big-endian padding, full feed-forward, all 256 digest bits).
Messages are 64 bytes (two 512-bit blocks; block 2 is constant FIPS 180-4 padding `0x80 || 0^55 || 0x0000000000000200` for every message).
Block 1 fixes `W[0..7]` to `['0x3f777b3', '0xeec88896', '0x2ebcf339', '0x38b0c4f5', '0x99cddf33', '0xd839f21d', '0x484ee870', '0xead9bac4']`, yielding `state_8 = (0,0,0,0,0,0,0,0)` identically after round 7.
The 256-bit walk variable `y` occupies `W[8..15]`; equal block-1 chaining states imply equal complete two-block digests.

## 2. Explicit Boolean Circuit Gate Breakdown (collision-gates-v3)
Model: 2-input AND and XOR cost 1; NOT, constants, fixed wiring, and fanout cost 0.
Bijection: `F(y) = (a_60, a_59, a_58, a_57, T1_60, T1_61, T1_62, T1_63)` uniquely determines `state_64` and `IV + state_64` via `a_{r-k} = T1_{r-k-1} + S0(a_{r-k-1}) + Maj(a_{r-k-1}, a_{r-k-2}, a_{r-k-3})` and `e_{r-k} = a_{r-k-4} + T1_{r-k-1}` for `k = 3,2,1,0`.
Optimizations: (i) rounds 0..7 and round 8 are compile-time constants (0 gates); (ii) `Maj(a,b,c) = b ^ ((a^b) & (b^c))` reuses previous `(a^b)`; (iii) fused `h ^ Ch(e,f,g) = (h^g) ^ (e & (f^g))` reuses previous `(f^g)` inside the first `T1` CSA; (iv) 4-round tail shear omits `S0`, `Maj`, `a_new` on rounds `r-4..r-1` and `e_new` on round `r-1`; (v) carry-save trees use 1-AND 4-XOR full adders with constant folding.
| Component | Range | AND | XOR | Total |
|---|---|---:|---:|---:|
| Schedule `W[16..23]` (const `W[t-16]`) | 8 words | 519 | 1832 | 2351 |
| Schedule `W[24..63]` (variable) | 40 words | 3680 | 19360 | 23040 |
| Rounds `8..15` (zeroed start) | 8 rounds | 1725 | 6002 | 7727 |
| Rounds `16..59` (full body) | 44 rounds | 12232 | 43670 | 55902 |
| Rounds `60..63` (tail shear) | 4 rounds | 709 | 2350 | 3059 |
| **Total `F(y)` per evaluation** | **`64` rounds** | **`18865`** | **`73214`** | **`92079`** |
Reference test vector (verified bit-for-bit against `verifier/hash_functions.py:digest`):
  msg_hex = `03f777b3eec888962ebcf33938b0c4f599cddf33d839f21d484ee870ead9bac4bca900dade405a7fe883f18d5d29c56c38b206f897e78c7bba97b7255e97b28b`
  digest  = `d20c2abc0c4352ee7db34135c1555a4b841375c7a62767d469997297fe00046b`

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
Final candidate-pair verification: `4` literal `64`-round compressions (two blocks per colliding message).

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-116` and 4-way table of `8192` buckets x `4` slots.
Under H1, raw birthday collision probability in `L = 1.01 * 2^128` steps is `1 - exp(-L^2 / (2N)) = 0.399534`.
Expected completed trails = `1.01 * 2^12 = 4,137` (`lambda = 0.5050` trails/bucket); probability a colliding DP's bucket already holds 4 other DPs is `P(Poisson(0.5050) >= 4) = 0.001816`.
Per-trail truncation probability at `T_max = 18 / theta` is `exp(-18) = 1.52e-8`; union bound over `8192` trails is `0.000125`; 112-bit tag false-positive bound is `6.46e-27`; single-trail self-loop probability is `<= T_max^2 / (2N) < 10^-180`.
Therefore under H1, net success probability is at least `0.398684` (strictly exceeding claimed `0.39`).
