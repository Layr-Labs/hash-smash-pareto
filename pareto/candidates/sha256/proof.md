# SHA-256 Reduced to 64 Rounds: Kepler All-Zero Prefix & 4-Step Tail-Shear DP Search

## 1. Target and Message Family
Target profile: `sha256-r64-prefix-v1` (FIPS 180-4 SHA-256 compression rounds `0..63` inclusive, standard IV, big-endian padding, full feed-forward, all 256 digest bits).
Messages are 64 bytes (padded to two 512-bit blocks; block 2 is identical FIPS 180-4 padding `0x80 || 0^55 || 0x0000000000000200` for all messages).
Block 1 fixes `W[0..7]` to constant prefix `['0x3f777b3', '0xeec88896', '0x2ebcf339', '0x38b0c4f5', '0x99cddf33', '0xd839f21d', '0x484ee870', '0xead9bac4']`.
After rounds `0..7` from the standard SHA-256 IV, all eight working-state words `(a_8, b_8, c_8, d_8, e_8, f_8, g_8, h_8)` equal `0x00000000` identically.
The 256-bit walk variable `y` occupies `W[8..15]`; equal block-1 chaining states imply equal complete two-block digests.

## 2. Exact Boolean Circuit F(y) (collision-gates-v3)
Two-input AND and XOR gates cost 1; complemented wires, constants, fixed wiring, and fanout cost 0.
The walk map `F(y) = (a_60, a_59, a_58, a_57, T1_60, T1_61, T1_62, T1_63)` is an explicit bijection of the round-64 state `(a_64,..a_61, e_64,..e_61)` (and hence of the block-1 chaining value `IV + state_64`).
Inverse reconstruction computes `a_{r-k} = T1_{r-k-1} + S0(a_{r-k-1}) + Maj(a_{r-k-1}, a_{r-k-2}, a_{r-k-3})` and `e_{r-k} = a_{r-k-4} + T1_{r-k-1}` for `k = 3, 2, 1, 0`.
Circuit optimizations: (i) rounds `0..7` and round `8` evaluate to compile-time constants (0 gates); (ii) `Maj(a, b, c) = b ^ ((a ^ b) & (b ^ c))` reuses `(a ^ b)` from the previous round as `(b ^ c)`; (iii) fused `h ^ Ch(e,f,g) = (h^g) ^ (e & (f^g))` reusing previous `(f^g)` inside the first `T1` CSA + carry-save reduction trees with 1-AND 4-XOR full adders; (iv) tail shear omits `S0`, `Maj`, and `a_new` for rounds `60..63` and `e_new` for round `63`.
Exact verified gate count of `F(y)` at `64` rounds: `18865` AND + `73214` XOR = `92079` gates.
Reference test vector (verified bit-for-bit against `verifier/hash_functions.py:digest`):
  msg_hex = `03f777b3eec888962ebcf33938b0c4f599cddf33d839f21d484ee870ead9bac4bca900dade405a7fe883f18d5d29c56c38b206f897e78c7bba97b7255e97b28b`
  digest  = `d20c2abc0c4352ee7db34135c1555a4b841375c7a62767d469997297fe00046b`

## 3. Distinguished-Point Search Parameters and Memory
Total main-loop step budget: `L = 343685190590147848098008353506085893570` (`1.01 * 2^128` evaluations of `F`).
Distinguished-point predicate: low `114` bits of `y` are zero (`theta = 2^-114`).
Max trail length cap: `T_max = 415383748682786210282439706337607680` (`20 * 2^114`).
DP table: `M = 32768` (`2^15`) aligned `128`-bit entries (112-bit tag + 16-bit start index) = `524,288` bytes (`0.5 MiB`).
Total memory including state, counters, and fixed circuit description is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`, zero memory penalty).
Main-loop + recovery evaluation count: `L + 2*T_max = 344515958087513420518573232918761108930` evaluations of `F`.
DP table accesses are capped at `MAX_DPS = 32768` addressed reads and `32768` addressed writes (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).

## 4. Per-Step Control Gate Counts
DP predicate check (low 114 bits == 0): `113` 2-input gates per step (`344515958087513420518573232918761108930` steps).
Global step counter increment (129-bit half-adder chain): `257` gates per step (`344515958087513420518573232918761108930` steps).
Global step limit comparison (`step == L`, 129-bit equality): `257` gates per step (`344515958087513420518573232918761108930` steps).
Trail-length increment (119-bit half-adder chain): `237` gates per step (`344515958087513420518573232918761108930` steps).
Trail-length cap comparison (`tlen == T_max`, 119-bit equality): `237` gates per step (`344515958087513420518573232918761108930` steps).
Total per-step control overhead: `1101` gates per step.
One-time message output formation for both 64-byte colliding messages: `1048576` gates.
Final candidate-pair verification: `4` literal `64`-round compressions (two blocks for each of the two colliding messages).

## 5. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling the fixed bijection-composed walk `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP predicate `theta = 2^-114` and table capacity `M = 2^15`.
Under H1, the collision probability in `L = 1.01 * 2^128` distinct steps is `1 - exp(-L^2 / (2N)) = 1 - exp(-1.01^2 / 2) = 0.399543`.
Expected number of completed DP trails is `L * theta = 1.01 * 2^14 = 16,548` (50.5% table load factor); table-overflow probability is `< 2^-1000` by Chernoff bound.
Per-trail truncation probability at `T_max = 20 / theta` is `exp(-20) < 2.1e-9`; union bound across all trails is `< 3.5e-5`.
Therefore under H1, total success probability is at least `0.39` (strictly exceeding the minimum required `0.39`).
