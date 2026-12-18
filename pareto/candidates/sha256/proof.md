# SHA-256 Reduced to 64 Rounds: Audited Kepler Zero-Prefix & 4-Step Tail-Shear DP Search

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
Setup and preprocessing (constants/start-seed init): `1048576` gates.
One-time message output formation for both 64-byte colliding messages: `1048576` gates.
Final candidate-pair verification: `4` literal `64`-round compressions (two blocks per colliding message).

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-114` and table capacity `M = 2^15`.
Under H1, collision probability in `L = 1.01 * 2^128` steps is `1 - exp(-L^2 / (2N)) = 1 - exp(-1.01^2 / 2) = 0.399543`.
Expected completed trails = `1.01 * 2^14 = 16,548` (50.5% load factor); overflow probability `< 2^-1000` by Chernoff bound.
Per-trail truncation probability at `T_max = 20 / theta` is `exp(-20) < 2.1e-9`; union bound `< 3.5e-5`.
Therefore under H1, total success probability is at least `0.39` (strictly exceeding minimum `0.39`).
