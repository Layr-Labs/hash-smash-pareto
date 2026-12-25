# SHA-256 (64-Round) Collision Bound via Fixed-Block-1 Algebraic Inversion, SAT-Synthesized MDFA Column-DP, and 6-Round Partial Bijection in 1 MiB

## 1. Scope, Target Semantics, and Honest Limitations

- **Target profile**: `sha256-r64-prefix-v1` (ordinary collision on full FIPS 180-4 padded messages with the first 64 SHA-256 compression rounds executed on every 512-bit block, standard IV and feed-forward retained).
- **Cost model**: `collision-gates-v3` (`hashsmash-gate-tm-v3`), where two-input `AND` and `XOR` cost 1 gate (`OR` via De Morgan = 1 gate), `NOT`/constants/wiring/fanout cost 0, addressed memory uses `addressed_memory_caps`, and scores normalize against canonical 32-byte complete-hash denominator `D_64 = 107216` gates (`N_64 = 115276` gates per target compression).
- **Honest scope boundary**: This submission establishes a constant-factor Boolean-circuit birthday collision upper bound conditional on heuristic `H1` (pseudorandom iteration behavior of the restricted compression map). It does **not** exhibit a concrete 256-bit collision witness and does **not** weaken practical preimage/PoW security of full SHA-256d.

## 2. Fixed-Block-1 3-Block Message Domain and 8-Step Algebraic Inversion

Every candidate message has fixed length 128 bytes (1,024 bits): `M(x) = M_1 || M_2(x)` with `M_2(x) = W[0..7] || x`, where `x in {0,1}^256` supplies words `W[8..15]`. FIPS 180-4 padding deterministically appends the constant third block `PAD_3 = 0x80000000 || 0^14 || 0x00000400`. Therefore `SHA256_r(M(x)) = Compress_r(Compress_r(H_1, W[0..7] || x), PAD_3)` where `H_1 = Compress_r(IV, M_1)` is fixed once across the entire walk.

Because `Compress_r(H_2, PAD_3)` is deterministic, any collision `H_2(x_a) = H_2(x_b)` with `x_a != x_b` yields a full-message collision `SHA256_r(M(x_a)) = SHA256_r(M(x_b))` with `M(x_a) != M(x_b)`. Moreover, fixing `H_1` and choosing any target round-8 internal state `S_8 = (a_8, b_8, c_8, d_8, e_8, f_8, g_8, h_8)` uniquely determines the 8 prefix words `W[0..7]` in closed form by inverting rounds `t = 0..7` backward from `S_8` to `H_1`:

1. Indexing compression state words as `(a_t, b_t, c_t, d_t, e_t, f_t, g_t, h_t)` with `a_0..a_{-3}` and `e_0..e_{-3}` fixed by `H_1`, and `a_8..a_5 = (a_8, b_8, c_8, d_8)` and `e_8..e_5 = (e_8, f_8, g_8, h_8)` fixed by `S_8`:
2. Rounds `t = 0..3` determine `T1_t = (a_{t+1} - Sigma_0(a_t) - Maj(a_t,b_t,c_t)) mod 2^32` and `e_{t+1} = (d_t + T1_t) mod 2^32` sequentially once `a_1..a_4` are fixed, while conversely `a_{t-3} = d_t = (e_{t+1} - T1_t) mod 2^32` for `t = 4..7` gives `a_4 = (e_8 - T1_7) mod 2^32`, `a_3 = (e_7 - T1_6) mod 2^32`, `a_2 = (e_6 - T1_5) mod 2^32`, `a_1 = (e_5 - T1_4) mod 2^32` in backward order `t = 7, 6, 5, 4` directly from `S_8`!
3. With all states `(a_t..h_t)` and `T1_t` for `t = 0..7` uniquely fixed, each prefix message word is determined in closed form by `W[t] = (T1_t - h_t - Sigma_1(e_t) - Ch(e_t,f_t,g_t) - K_t) mod 2^32` (`t = 0..7`). Choosing `a_8 = b_8 = c_8 = d_8 = 0` (up to single-bit MSB flips) and `e_8 = f_8 = -K_10 mod 2^32` (up to LSB/MSB variants) collapses Round 8 and Round 9 constants and cancels `K_10` in Round 10 while maximizing constant propagation in `W[16..23]`.

For `sha256-r64`, Phase 1 executes a 100% deterministic, zero-nonuniform-advice, **register-only (ZERO indexed RAM, ZERO multiply, ZERO divide)** runtime preprocessing search over `N_M1 = 5000000` deterministic 512-bit candidate blocks `M_1(tid, ctr)` (`tid in 0..9`, `ctr in 0..499999`, iterative `tid_mix = (tid_mix + 0x9E3779B9) mod 2^32` per `tid`). All Phase-1 state (`M_1[0..15]`, `H_1[0..7]`, `S_8[0..7]`, `W[0..7]`, best tuple, scalars = `<= 96` fixed 32-bit registers = `384 B`) resides in fixed registers; every non-compression operation is explicitly in `integer_caps_by_width[32]` (`add/sub = 154`, `xor/and/or = 32`, `equal = 63`, `less_than = 154`, `fixed_rotate/fixed_shift/load_immediate/move = 0`) or `old_word_ram_primitive_caps` (`conditional-branch256 = 1532`), all strictly `<= K = 6,375`:
- **Exhibited per-`M_1` candidate setup (`<= 24` K-ops)**: Load compile-time immediates `M_1[0..3] = ASCII("AGY_M1_R48_V8") | tid` (`4 or[32]`), `M_1[4] = 0x20261222`, `M_1[5] = 0xCAFEBABE ^ tid_mix` (`1 xor[32]`), `M_1[13] = ctr`, `M_1[6..12,14..15] = 0`; compute `H_1 = Compress_64(STD_IV, M_1)` (priced as 1 literal `target_compression` at `N_64 = 115276` gates); update outer `(tid, ctr, tid_mix)` loop counters (`<= 19` `add/equal/branch` ops).
- **Exhibited per-variant `(vi in 0..5, mask in 0..15)` body (`96` variants per `M_1`, `<= 708` K-ops/variant)**:
  1. *Construct `S_8`* (`<= 37` ops): select compile-time constant `v` from `{-K_10, 1-K_10, 2^31-K_10, 2^31+1-K_10, 2-K_11, 2^31+2-K_11}` via `<= 5` `equal[32]` + `5` `branch` + `move`; set `a_8 = b_8 = 0`, `c_8 = ((mask & 1) != 0) ? 2^31 : 0`, `d_8 = ((mask & 2) != 0) ? 2^31 : 0`, `e_8 = f_8 = v`, `g_8 = (0 - (K_9 + v)) ^ (((mask & 4) != 0) ? 2^31 : 0)`, `ch_8 = g_8 ^ (e_8 & (f_8 ^ g_8))`, `h_8 = (0 - (S1(e_8) + ch_8 + K_8)) ^ (((mask & 8) != 0) ? 2^31 : 0)`.
  2. *4 backward rounds `t = 7, 6, 5, 4`* (`4 x 9 = 36` ops): `T2 = S0(a_t) + Maj(a_t,b_t,c_t)` (`5 xor[32] + 1 and[32] + 1 add[32]`), `T1_t = a_{t+1} - T2` (`1 sub[32]`), `a_{t-3} = e_{t+1} - T1_t` (`1 sub[32]`).
  3. *4 forward rounds `t = 0, 1, 2, 3`* (`4 x 9 = 36` ops): `T2` (`7` ops), `T1_t = a_{t+1} - T2` (`1 sub[32]`), `e_{t+1} = d_t + T1_t` (`1 add[32]`).
  4. *8 closed-form `W[0..7]` words* (`8 x 9 = 72` ops): `W[t] = T1_t - h_t - S1(e_t) - Ch(e_t,f_t,g_t) - K_t` (`4 sub[32] + 4 xor[32] + 1 and[32]`).
  5. *7 sums `u_j = W[j] + sigma_0(W[j+1])` (`j = 0..6`)* (`7 x 3 = 21` ops): `2 xor[32] + 1 add[32]` each (`fixed_rotate = fixed_shift = 0`).
  6. *Exact bit-level penalty `score = sum_{j=0}^6 pen2(u_j) + pen3(W[7])`* (`<= 7 x 54 + 72 + 7 = 457` ops): using explicit 5-stage binary-search `ctz32(m)`: `n = 0; if ((m & 0xFFFF)==0) {n+=16; m>>=16}; if ((m & 0xFF)==0) {n+=8; m>>=8}; if ((m & 0xF)==0) {n+=4; m>>=4}; if ((m & 3)==0) {n+=2; m>>=2}; if ((m & 1)==0) {n+=1}` (`<= 20` ops: `5 and[32], 5 eq[32], 5 branch, 5 add[32]`); `pen2_raw(x)`: `m = x & 0x3FFFFFFE; return (m==0) ? 0 : 60 - (ctz32(m) << 1)` (`<= 25` ops); `pen2(C) = min(pen2_raw(C), pen2_raw(1 - C))` (`<= 54` ops); `pen3_raw(x)`: `if ((x & 3)==3) return 60; m = x & 0x3FFFFFFC; if (m==0) return (x & 1) + (((x >> 30) & 1) << 1); return 61 - (ctz32(m) << 1) + (x & 1)` (`<= 34` ops); `pen3(C) = min(pen3_raw(C), pen3_raw(2 - C))` (`<= 72` ops).
  7. *Lexicographic min update & `(vi, mask)` loop control* (`<= 43 + 6 = 49` ops): `if (score < best_score)` (`1 less_than[32] + 1 branch`) copy `41` fixed registers (`move`), plus `vi, mask` increment/compare/branch (`6` ops).
- **Exact Phase-1 total per candidate `M_1`**: `96 x 708 + 24 = 67,992 <= 96 x 4,096 = 393,216` K-ops (5.7x safety headroom; zero indexed RAM, zero multiply, zero divide). For `r=64`, we evaluate the exact same fixed deterministic Block-1 seed `M_1` (label `AGY_M1_R48_V8`, priced conservatively under the `N_M1 = 5,000,000` Phase-1 budget cap) and target `S_8`, yielding exact `H_1 = Compress_64(STD_IV, M_1)` and 8-round inverse `W[0..7]`:
- `M_1` = `[0x4147595f, 0x4d315f52, 0x34385f56, 0x38000002, 0x20261222, 0xc6a079fc, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00048ef3, 0x00000000, 0x00000000]`
- `H_1` = `[0x0645cb8f, 0x3ca28adf, 0xbe684917, 0x2c3ae191, 0x6f4a789d, 0x36a73403, 0x538e8236, 0x1ad13f5f]`
- `S_8` = `[0x00000000, 0x00000000, 0x80000000, 0x00000000, 0x2af3823f, 0x2af3823f, 0x428922c0, 0x7a6d227c]`
- `W[0..7]` = `[0xba7af8cc, 0x732a0ba4, 0x61c6842c, 0xd23034f3, 0xe97f72cf, 0x1ed77ece, 0x12c292a7, 0x06da8d47]`

## 3. SAT-Synthesized B_2 Compressor Cells, Column-DP Adders, and 6-Round Partial Bijection Y_r

All modular 32-bit multi-operand additions in rounds `t = 8..r-1` and message schedule `W[16..r-1]` are lowered to exact 2-input `B_2` gates (`AND2 = 1`, `XOR2 = 1`, `NOT = 0`) using pair-encoded carries `(p, x2)` representing `x1 + x2` where `p = x1 ^ x2`, scheduled by exact column-level shortest-path dynamic programming over both direct and bit-complemented forms (`~sum = sum(~x_i) + (n-1) - c`):

- **`MDFA` (8 gates; 5 bits `(p1, x2, x3, x4, p2)` -> `(b0, pc, a1)` with `b0 + 2(a1 + (pc^a1)) = x1+x2+x3+x4+x5`)**: `g1=p1^x3`, `g2=x2^g1`, `g3=p2^g1`, `g4=p1|g2`, `g5=g1^g4`, `g6=x4^g3`, `g7=(~p2)&g6`, `g8=g4^g7`; outputs `(g3, g8, g5)` (6 XOR + 2 AND/OR).
- **`MDFA_c0` (6 gates; 4 bits `(p1, x2, x4, p2)` -> `(b0, pc, a1)`)**: `g1=p1^x4`, `g2=p1|x2`, `g3=(~p2)&g1`, `g4=p1^p2`, `g5=g2^g3`, `g6=p1^g2`; outputs `(g4, g5, g6)` (4 XOR + 2 AND/OR).
- **`MDFA_c1` (6 gates; 4 bits + const 1 -> `(b0, pc, a1)`)**: `g1=x4|p2`, `g2=x2^p2`, `g3=p1&(~g2)`, `g4=g1^g3`, `g5=p1^p2`, `g6=x2^g4`; outputs `(~g5, g6, g1)` (4 XOR + 2 AND/OR).
- **`P1S2` (7 gates; 1 pair + 2 singles `(p1, x2, x3, x4)` -> `(b0, pc, a1)`)**: `g1=x3&x4`, `g2=x3^x4`, `g3=p1|x2`, `g4=p1&(~g2)`, `g5=g3&(~g4)`, `g6=p1^g2`; outputs `(g6, g1^g5, g1)` (3 XOR + 4 AND/OR).
- **`PFA` (4 gates; 1 pair + 1 single `(p, x2, w)` -> `(s, cout)`)**: `s=p^w`, `q=x2^w`, `r=p&q`, `cout=x2^r` (3 XOR + 1 AND; collapses to 1 gate when `w in {0,1}`).
- **Pair-encoded `Ch` + `h` and `Maj`**: Using `y_fg = f ^ g` and `y_gh = g ^ h`, we compute `ch_xor_h = y_gh ^ (e & y_fg)` in 2 gates/bit so `(ch_xor_h, h)` enters `T1` as a pre-formed pair. `Maj(a,b,c) = b ^ ((a^b) & (b^c))` reuses `x_prev = b ^ c` across rounds (2 gates/bit, collapsing to 1 gate/bit when `c` is constant in Round 10).

### 3.1 Exact 6-Round Partial Back-End Bijection `Y_64`

Instead of completing the final 6 rounds and feed-forward `H_2 = H_1 + S_64` inside the online vOW kernel, the circuit halts early and outputs the 256-bit tuple `Y_64(x) = (hw_{r-1}, t1p_{r-2}, a_{r-6}, a_{r-7}, t1_{r-5}, ap_{r-5}, e_{r-2}, e_{r-3})` where:
- `ap_{r-5} = T1_{r-6} + Maj(a_{r-6}, a_{r-7}, a_{r-8})` (omitting `Sigma_0(a_{r-6})`),
- `t1_{r-5} = T1_{r-5}`, `e_{r-3} = a_{r-7} + T1_{r-4}`, `e_{r-2} = a_{r-6} + T1_{r-3}`,
- `t1p_{r-2} = W_{r-2} + Ch(e_{r-2}, e_{r-3}, e_{r-4}) + h_{r-2}` (omitting `Sigma_1(e_{r-2}) + K_{r-2}`),
- `hw_{r-1} = e_{r-4} + W_{r-1}` (omitting `Sigma_1(e_{r-1}) + Ch(e_{r-1}, e_{r-2}, e_{r-3}) + K_{r-1}`).

**Theorem (Bijection)**: For fixed `H_1`, `Y_64(x) -> S_64(x) -> H_2(x) = H_1 + S_64(x)` is a bijection on `{0,1}^256`. Proof by explicit inverse: recover `a_{r-5} = ap_{r-5} + Sigma_0(a_{r-6})`, `a_{r-4} = t1_{r-5} + T2(a_{r-5}, a_{r-6}, a_{r-7})`, `T1_{r-4} = e_{r-3} - a_{r-7}`, `a_{r-3} = T1_{r-4} + T2(a_{r-4}, a_{r-5}, a_{r-6})`, `T1_{r-3} = e_{r-2} - a_{r-6}`, `a_{r-2} = T1_{r-3} + T2(a_{r-3}, a_{r-4}, a_{r-5})`, `T1_{r-2} = t1p_{r-2} + Sigma_1(e_{r-2}) + K_{r-2}`, `a_{r-1} = T1_{r-2} + T2(a_{r-2}, a_{r-3}, a_{r-4})`, `e_{r-1} = a_{r-5} + T1_{r-2}`, `T1_{r-1} = hw_{r-1} + Sigma_1(e_{r-1}) + Ch(e_{r-1}, e_{r-2}, e_{r-3}) + K_{r-1}`, `a_r = T1_{r-1} + T2(a_{r-1}, a_{r-2}, a_{r-3})`, `e_r = a_{r-4} + T1_{r-1}`. Hence `Y_64(x_a) = Y_64(x_b)` if and only if `H_2(x_a) = H_2(x_b)`, so iterating `x <- Y_64(x)` preserves the exact collision set of `H_2` and `SHA256_64(M(x))`.

### 3.2 Exact Per-Round Gate Breakdown and Peak Register Liveness for `Y_64`

Evaluating `W[t]` on the fly inside each round `t = 16..63` keeps at most **`960`** live 1-bit wires simultaneously (`<= 1,024`, so every register index fits in 10 bits). Executing `K = 64` parallel vOW lanes in 64-bit bitsliced registers (`uint64_t`) maps every `XOR` node 1-to-1 to `integer_caps_by_width[64].xor = 64` and every `AND`/`OR` node 1-to-1 to `integer_caps_by_width[64].and = 64` (with `NOT` free at `not[64] = 0`). The exact live gate count of `Y_64` (independently compiled and verified bit-exact by `experiments/verify_mdfa_v7.py`) is:
- **Exact `Y_64` gate count per 64-lane batch**: **`66689`** `xor[64]` operations + **`18422`** `and[64]` operations = **`85111`** 64-bit bitwise operations (`5447104` gates per 64-lane batch = **`85111`** gates per evaluation).

| Round | XOR2 | AND2/OR2 | Total |
| --- | ---: | ---: | ---: |
| r= 8 |     0 |     0 |     0 |
| r= 9 |   404 |    64 |   468 |
| r=10 |   652 |   216 |   868 |
| r=11 |   688 |   186 |   874 |
| r=12 |   897 |   279 |  1176 |
| r=13 |   926 |   279 |  1205 |
| r=14 |   926 |   279 |  1205 |
| r=15 |   926 |   279 |  1205 |
| r=16 |  1125 |   336 |  1461 |
| r=17 |  1126 |   337 |  1463 |
| r=18 |  1130 |   341 |  1471 |
| r=19 |  1130 |   341 |  1471 |
| r=20 |  1126 |   337 |  1463 |
| r=21 |  1129 |   340 |  1469 |
| r=22 |  1130 |   341 |  1471 |
| r=23 |  1253 |   370 |  1623 |
| r=24 |  1376 |   370 |  1746 |
| r=25 |  1378 |   372 |  1750 |
| r=26 |  1377 |   371 |  1748 |
| r=27 |  1378 |   372 |  1750 |
| r=28 |  1376 |   370 |  1746 |
| r=29 |  1378 |   372 |  1750 |
| r=30 |  1376 |   370 |  1746 |
| r=31 |  1378 |   372 |  1750 |
| r=32 |  1378 |   372 |  1750 |
| r=33 |  1377 |   371 |  1748 |
| r=34 |  1378 |   372 |  1750 |
| r=35 |  1376 |   370 |  1746 |
| r=36 |  1378 |   372 |  1750 |
| r=37 |  1377 |   371 |  1748 |
| r=38 |  1378 |   372 |  1750 |
| r=39 |  1378 |   372 |  1750 |
| r=40 |  1375 |   369 |  1744 |
| r=41 |  1377 |   371 |  1748 |
| r=42 |  1376 |   370 |  1746 |
| r=43 |  1375 |   369 |  1744 |
| r=44 |  1377 |   371 |  1748 |
| r=45 |  1378 |   372 |  1750 |
| r=46 |  1378 |   372 |  1750 |
| r=47 |  1376 |   370 |  1746 |
| r=48 |  1378 |   372 |  1750 |
| r=49 |  1377 |   371 |  1748 |
| r=50 |  1378 |   372 |  1750 |
| r=51 |  1378 |   372 |  1750 |
| r=52 |  1376 |   370 |  1746 |
| r=53 |  1377 |   371 |  1748 |
| r=54 |  1378 |   372 |  1750 |
| r=55 |  1376 |   370 |  1746 |
| r=56 |  1378 |   372 |  1750 |
| r=57 |  1378 |   372 |  1750 |
| r=58 |  1220 |   343 |  1563 |
| r=59 |  1033 |   278 |  1311 |
| r=60 |  1005 |   275 |  1280 |
| r=61 |   975 |   276 |  1251 |
| r=62 |   665 |   185 |   850 |
| r=63 |   545 |   121 |   666 |
| **Total (`Y_64`)** | **66689** | **18422** | **85111** |

### 3.3 Exact Straight-Line Single-Lane 32-Bit Word Routine `Y_64_word` (Phase 4 Retrace)

During Phase 4 collision retrace, single-lane transitions evaluate `Y_64` via a fully unrolled, straight-line 32-bit word routine `Y_64_word(x)` operating solely on fixed 32-bit registers (`W[0..15]` initialized to compile-time constants `W[0..7]` and fixed 32-bit slices `x[0..7]`, sliding window updated in fixed registers, compile-time `K[t]` immediates — ZERO indexed RAM, ZERO loops, ZERO branches, ZERO calls to `target_compressions`). Splitting/packing the 256-bit state into `8` 32-bit words, constant rotations (`fixed_rotate = 0`), constant shifts (`fixed_shift = 0`), moves (`move = 0`), and immediates (`load_immediate = 0`) cost `0` gates in `integer_caps_by_width[32]`; `Ch(e,f,g) = g ^ (e & (f ^ g))` uses `2 xor[32] + 1 and[32]` and `Maj(a,b,c) = b ^ ((a ^ b) & (b ^ c))` uses `3 xor[32] + 1 and[32]`. Exact per-evaluation counts (verified op-exact and bit-exact against `Y_64`):
- Message schedule `W[16..63]` (`48` words, `W[j] = W[j-16] + s0(W[j-15]) + W[j-7] + s1(W[j-2])`): `144` `add[32]` + `192` `xor[32]` + `0` `and[32]`.
- Full rounds `t = 8..57` (`50` rounds, `7 add[32] + 9 xor[32] + 2 and[32]` each): `350` `add[32]` + `450` `xor[32]` + `100` `and[32]`.
- Partial tail rounds `t = 58..63` (`r-6`: `6A,7X,2&`; `r-5..r-3`: `5A,4X,1&` each; `r-2`: `2A,2X,1&`; `r-1`: `1A,0X,0&`): `24` `add[32]` + `21` `xor[32]` + `6` `and[32]`.
- **Exact `Y_64_word` total per retrace step**: **`518`** `add[32]` (`154` gates) + **`663`** `xor[32]` (`32` gates) + **`106`** `and[32]` (`32` gates) = **`104380`** gates/step (`1263` straight-line 4 B instructions = `5052 B` including all `376` explicit fixed rotate/shift instructions).

## 4. Complete Freestanding Algorithm, Memory Layout (<= 1 MiB), and Hard Caps

### 4.1 Exact 1 MiB (`1,048,576` Bytes) Resident Memory Budget

Every resident byte — including the **full power-of-two padded sizes** of both addressed-memory regions (`2^14 x 32 B = 524,288 B` for `T` and `2^9 x 32 B = 16,384 B` for `CP`), all straight-line and auxiliary code, constants, and fixed registers — fits strictly within `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`, zero memory penalty):

| Region | Exact Layout | Bytes |
| --- | --- | ---: |
| DP table `T[0..R_max-1]` | `65536` 64-bit slots (`17`-bit `seed_id` + `47`-bit `dp_tag`) at byte addresses `T_base + 8*i` occupying the exact full power-of-two region of `2^14 = 16384` aligned 256-bit words (`524288` B padded, ZERO padding overhead; `load_unsigned`/`store`, `width = 64`, `address_bits = 14`) | `524288` |
| Retrace checkpoint buffer `CP[0..511]` | Exact full power-of-two region of `2^9 = 512` aligned 256-bit words (`256` checkpoints x `2` trails, `address_bits = 9`, `width = 256`, ZERO padding overhead) | `16384` |
| `K = 64` bitsliced `Y_64` registers | `960` live `uint64_t` wires (`<= 1,024`) | `7680` |
| Per-lane trail metadata & loop scalars | `64` lanes x (`4 B` `seed_id` + `12 B` `epoch_ctr` + `16 B` scratch) | `2048` |
| Fixed constants & coins | `M_1`, `H_1`, `S_8`, `W[0..7]`, `K[0..47]`, `salt_256` (Phase 1 `< 8 KiB` scratch reuses DP RAM prior to Phase 2) | `1024` |
| Straight-line `Y_64` native code | `85111` 2-input instructions x `4 B` (`2`-bit op + `3 x 10`-bit reg index) | `340444` |
| Auxiliary code (unrolled `Y_64_word` `5052 B` + straight-line tag-extract/lane-scatter `5,872 B` + compact vOW/Heapsort/Phase-1/Phase-4 rolled `Compress_64` `<= 13652 B`) | Fully itemized resident routines | `24576` |
| **Total resident memory** | **Strictly `<= 1,048,576 B` (`132132` B headroom)** | **`916444`** |

### 4.2 Exact Algorithm Pseudocode and Program-Enforced Hard Limits

Parameters:
- Parallel bitsliced lanes: `K = 64` (`uint64_t`), unrolling factor `U = 1` (zero replay).
- Distinguished-point predicate `DP(y)`: `(y[0..111] == 0) AND NOT(y[112] AND y[113] AND y[114] AND y[115])` with exact density `theta = (15/16) * 2^-112` and mean trail length `L = floor(1/theta) = 5538449982437149470432529417834769`.
- Hard DP table capacity: `R_max = 65536` (zero overwrites; online walk halts immediately if `dp_count == R_max`).
- Hard online batch budget: `B_max = 5297231218007316865094862714826723601` batches of 64 lanes (`N_online = 64 * B_max = 339022797952468279366071213748910310464` evaluations), partitioned into `N_outer = ceil(B_max / (2^32 - 1)) = 1233357754359178854956766956` outer epochs of at most `E_INNER = 2^32 - 1 = 0xFFFFFFFF = 4,294,967,295` inner batches (fitting strictly in unsigned 32-bit `inner_ctr` and `inner_limit` with ZERO wraparound).
- Hard Stage-1 prefilter hit cap (`d_1 = 13`, checking `y[0..12] == 0`): `H_max = 41591541985135573823596383034381698` (abort if `stage1_hits == H_max`).
- Hard per-trail online truncation cap: `L_max = 24 * L` (`E_max = ceil(24 * L / (2^32 - 1))` outer epochs; checked once per outer epoch; if ANY trail reaches `E_max`, the algorithm immediately aborts, guaranteeing zero discarded truncated-trail evaluations on every non-aborting run).
- Compile-time power-of-two retrace checkpoint stride: `Delta = 2^109 = 649037107316853453566312041152512` (satisfies `256 * Delta > 22 * L`, so every trail of length `<= 22 * L` uses `<= 256` checkpoints and `d mod Delta = d & (Delta - 1)`, `floor(d / Delta) = d >> 109`, and `floor(len_short / Delta) = len_short >> 109` execute with ZERO runtime division or remainder).
- Hard retrace step cap: `R_steps_max = 22 * L + 11 * Delta = 128985307794102676338745079645042550` single-lane `Y_64_word` calls (Pass 1 `<= 22 * L` + Pass 2 binary search `<= 8 * Delta`, alignment `<= 1 * Delta`, and lockstep `<= 2 * Delta`; priced directly in `integer_caps_by_width[32]`, NOT in `target_compressions`).

```text
ALGORITHM SHA256_R_VOW_COLLISION:
  // Phase 1: Deterministic Runtime Preprocessing (zero nonuniform advice; < 8 KiB scratch inside 1 MiB RAM)
  1. tid_mix = 0; for tid = 0..9: for ctr = 0..499999: form M_1(tid, tid_mix, ctr), compute H_1 = Compress_64(STD_IV, M_1),
     evaluate all 96 explicit S_8 variants via closed-form W[0..7] inversion and exact constant-penalty scoring,
     and retain the lexicographically first minimum (M_1, H_1, S_8, W[0..7]); tid_mix = (tid_mix + 0x9E3779B9) mod 2^32.
  2. Draw salt_256 <- independent-uniform-random256 (fresh algorithmic coins; 0 gates).
  // Exhibited straight-line fixed-register helpers (ZERO indexed RAM, ZERO variable shifts, every op <= 1,532 < K = 6,375):
  //   EXTRACT_TAG47(y[116..162], lane_bit):  // 47 unrolled fixed-register steps -> 47 x 4 = 188 K-ops (752 B)
  //     tag47 = 0; for k = 0..46 (unrolled): if ((y[116+k] & lane_bit) != 0) tag47 = tag47 | (1ULL << k)
  //       // per bit k: 1 and[64] + 1 equal[64] + 1 conditional-branch256 + 1 or[64] (compile-time immediate 1ULL<<k)
  //   SCATTER_LANE256(x[0..255], lane_bit, x_0): // 256 unrolled fixed-register steps -> 256 x 5 + 1 = 1,281 K-ops (5,120 B)
  //     not_lane = ~lane_bit; // 1 not[64] (0 gates)
  //     for k = 0..255 (unrolled): x[k] = x[k] & not_lane; if ((x_0 & (1<<k)) != 0) x[k] = x[k] | lane_bit
  //       // per bit k: 1 and[64] + 1 and[256] (const mask 1<<k) + 1 equal256 + 1 conditional-branch256 + 1 or[64]
  3. lane_bit = 1ULL; for j = 0..63: seed_id[j] = j+1; x_0 = salt_256 XOR zero_extend_256(seed_id[j]);
     SCATTER_LANE256(x[0..255], lane_bit, x_0); epoch[j] = 0; lane_bit = lane_bit << 1 (fixed_shift). // <= 64 x 1,290 <= 64 x 2,048 K-ops
     next_seed_id = 64; dp_count = 0; stage1_hits = 0; remaining_batches = B_max (128-bit unsigned).

  // Phase 2: Online 64-lane bitsliced vOW walk (2-level nested loop; E_INNER = 2^32 - 1 = 0xFFFFFFFF, ZERO 32-bit wrap)
  4. While remaining_batches != 0 and dp_count < R_max (= 65536):   // at most N_outer = 1233357754359178854956766956 outer epochs
       inner_limit = (remaining_batches >= 0xFFFFFFFF) ? 0xFFFFFFFF : low32(remaining_batches) // 1 <= inner_limit <= 2^32 - 1 (exact uint32_t)
       remaining_batches = remaining_batches - zero_extend_128(inner_limit) // guarantees sum(inner_limit) == B_max exactly
       inner_ctr = 0                                           // uint32_t; visits 1..inner_limit <= 0xFFFFFFFF (NEVER wraps)
       Loop (inner):
         y[0..255] = Y_64_bitsliced_64(x[0..255])        // 66689 xor[64] + 18422 and[64]
         m = y[0] | y[1] | ... | y[12]                   // 12 or[64] (Stage-1 d1=13)
         s1_hit = (m != 0xFFFFFFFFFFFFFFFF)              // 1 not_equal[64] (127 gates)
         inner_ctr = inner_ctr + 1                       // 1 add[32] (154 gates; 1 <= inner_ctr <= inner_limit <= 2^32 - 1)
         inner_done = (inner_ctr == inner_limit)         // 1 equal[32] (63 gates; fires after exact inner_limit iterations)
         x = y                                           // wiring / register rename (0 gates)
         if (s1_hit | inner_done) goto slow_path         // 1 or[1] (1) + 1 conditional-branch256 (1532)
       slow_path:
         if (s1_hit):                                    // <= H_max times (hard-capped)
           stage1_hits += 1; if (stage1_hits == H_max) abort
           z111 = m | y[13] | ... | y[110]; dp_mask = Stage2(z111, y[111..115])  // (y[0..111] == 0) AND NOT(y[112] AND y[113] AND y[114] AND y[115]): 99 or[64] + 4 and[64] (not[64]=0)
           if (dp_mask != 0):                            // <= R_max DP events total
             lane_bit = 1ULL; for j = 0..63 (unrolled over fixed scalar regs seed_id_0..63, epoch_0..63; 0 indexed RAM; <= 64 x 8 = 512 K-ops):
               if (((dp_mask & lane_bit) != 0) && dp_count != R_max):
                 tag47 = EXTRACT_TAG47(y[116..162], lane_bit) // exhibited above: exact 188 K-ops (0 indexed RAM, disjoint from y[0..115])
                 store_u64(T_base + (dp_count << 3), (seed_id_j << 47) | tag47) // addressed_memory_caps store(64, 14)
                 dp_count += 1; seed_id_j = ++next_seed_id; epoch_j = 0
                 x_0 = salt_256 XOR zero_extend_256(seed_id_j); SCATTER_LANE256(x[0..255], lane_bit, x_0) // exhibited above: exact 1,281 K-ops (0 indexed RAM)
               lane_bit = lane_bit << 1                  // fixed_shift = 0 gates
         if (dp_count == R_max) break outer loop         // explicit eq128 + branch256 (s1_hit entries in stage2_hit_*; inner_done-only entries in outer_epoch_ctrl_k6375)
         if (!inner_done) continue inner loop            // explicit eq128 + branch256 (s1_hit entries in stage2_hit_*; inner_done-only entries in outer_epoch_ctrl_k6375)
       // Outer epoch maintenance (executed <= N_outer times; <= 208 + 10 slow-path-exit = 218 <= 256 primitive ops per epoch):
       if (remaining_batches == 0) break
       for j = 0..63: epoch[j] += 1; if (epoch[j] == E_max) abort // 64 x 3 = 192 ops; L_max = 24*L

  // Phase 3: Explicit In-Place Heapsort + Adjacent Scan (zero hash-table overwrites; every access guarded to 0..R_max-1)
  // Helper SIFT_DOWN(start, end) [invariant: 0 <= start <= end <= dp_count - 1 <= R_max - 1 = 65535]:
  //   root = start;
  //   while (true):                                                    // at most floor(log2(R_max)) = 16 load/store iterations
  //     left = (root << 1) + 1;
  //     if (left > end) break;                                         // explicit guard: 0 <= root < left <= end <= R_max - 1 (word <= 2^14 - 1)
  //     val_root = load_u64(T[root]); best = root; val_best = val_root;
  //     val_left = load_u64(T[left]);
  //     if ((val_left & TAG47) > (val_best & TAG47)) { best = left; val_best = val_left; }
  //     right = left + 1;
  //     if (right <= end) {                                            // explicit right-child guard: right <= end <= R_max - 1 (word <= 2^14 - 1)
  //       val_right = load_u64(T[right]);
  //       if ((val_right & TAG47) > (val_best & TAG47)) { best = right; val_best = val_right; }
  //     }
  //     if (best == root) break;
  //     store_u64(T[root], val_best); store_u64(T[best], val_root);    // guarded: best in {left, right} <= end <= R_max - 1 (word <= 2^14 - 1)
  //     root = best;
  //   // Per iteration: <= 3 in-range load_u64, <= 2 in-range store_u64, <= 20 <= 32 K-ops (ZERO out-of-range indices!).
  5a. Build max-heap: if (dp_count >= 2): for i = (dp_count >> 1) - 1 down to 0: SIFT_DOWN(i, dp_count - 1) // <= 24*R_max loads, <= 16*R_max stores
  5b. Extract max:    if (dp_count >= 2): for end = dp_count - 1 down to 1:                                  // <= R_max iters (0 < end <= R_max - 1):
        a = load_u64(T[0]); b = load_u64(T[end]); store_u64(T[0], b); store_u64(T[end], a)                   // 2 loads, 2 stores (in-range)
        SIFT_DOWN(0, end - 1)                                                                                // <= 48*R_max loads, <= 32*R_max stores
  6.  Adjacent scan:  if (dp_count >= 2): for i = 0..dp_count - 2: a = load_u64(T[i]); b = load_u64(T[i+1]); if ((a & TAG47) == (b & TAG47)) { s_1=a>>47; s_2=b>>47; break }
      // Exact Phase 2+3 totals: <= 76*R_max (<= 128*R_max) load_unsigned(64,14); <= 51*R_max (<= 128*R_max) store(64,14); <= 3,022*R_max (<= 4,096*R_max) non-mem ops (every index in 0..65535, word in 0..16383).

  // Phase 4: Explicit Checkpointed Binary-Search Retrace + Full 3-Block Confirmation (ZERO runtime division/remainder)
  // Helper STEP_YR(state, local_step, stride_ctr, save_cp, cp_base, cp_idx, step_limit) [Pass 1: step_limit = 22*L; Pass 2: step_limit = R_steps_max = 22*L + 11*Delta]:
  //   if (total_steps == step_limit) abort; total_steps += 1;   // 1 eq256, 1 branch256, 1 add128
  //   state = Y_64_word(state)                                 // straight-line 32-bit word routine: 518 add[32] + 663 xor[32] + 106 and[32] (0 indexed RAM)
  //   local_step += 1; stride_ctr += 1                          // 2 add128
  //   if (save_cp && stride_ctr == Delta) { CP[cp_base + cp_idx] = state; cp_idx += 1; stride_ctr = 0 } // 1 eq256, 1 branch256, 1 add128, 1 write(256,9)
  //   DP(state) / merge / loop-exit checks: <= 3 and[256] (constant bitmasks for DP(state) & save_cp), <= 4 eq256, <= 4 branch256
  //   => Per-step totals: 518 add[32], 663 xor[32], 106 and[32], <= 4 add[128], <= 3 and[256], <= 6 equal256, <= 6 conditional-branch256.
  7. Pass 1 (step_limit = 22*L, guaranteeing len_1 + len_2 <= 22*L < 256*Delta and <= 256 checkpoints/trail on every path): Compile-time constant Delta = 2^109, total_steps = 0. Store CP[0] = x_0(s_1) = salt_256 XOR s_1 (1 write(256,9))
     and walk trail 1 via STEP_YR until DP(state) (saving checkpoints at steps k*Delta for k >= 1 into CP[1..255], recording len_1);
     then store CP[256] = x_0(s_2) = salt_256 XOR s_2 (1 write(256,9)) and walk trail 2 via STEP_YR (saving into CP[257..511], recording len_2).
  8. Pass 2 (setup & <= 8 binary-search probe controls covered by retrace_binsearch_setup_k6375 <= 4096 K-ops; ZERO runtime division/remainder):
     Let (short, long) order trails by len_short <= len_long; set d = len_long - len_short, r_off = d & (Delta - 1) (1 and256 with constant mask 2^109-1),
     d_win = d >> 109 (fixed-shift256 = 0 gates), lo = 0, hi = (len_short >> 109) + 1 <= 256 (fixed-shift256 + add-mod-2^256).
     While (lo + 1 < hi) (<= 8 iterations since hi - lo <= 256 = 2^8): mid = (lo + hi) >> 1 (1 <= mid <= 255 and mid + d_win <= floor(len_long/Delta) <= 255);
     read CP_short[mid] and CP_long[mid + d_win] (2 read(256,9)), advance CP_long[mid + d_win] by r_off (< Delta) calls to STEP_YR,
     compare with CP_short[mid] (equal256) to update lo or hi (<= 8 * Delta calls to STEP_YR total).
     Then read CP_short[lo] and CP_long[lo + d_win] (2 read(256,9)), advance CP_long[lo + d_win] by r_off (<= 1 * Delta calls to STEP_YR),
     and walk both trails in lockstep (2 single-state STEP_YR calls per iteration -> <= 2 * Delta calls) until Y_r(x_a) == Y_r(x_b) with x_a != x_b
     (Pass 2 total <= 11 * Delta calls; Pass 1 + Pass 2 total <= 22 * L + 11 * Delta = R_steps_max).
  9. Compute full 3-block SHA256_64(M(x_a)) and SHA256_64(M(x_b)) (6 literal target_compressions at N_64), verify equality, and output (M(x_a), M(x_b)).
```

## 5. Exact Discrete Success Probability Union Bound (`P_succ >= 0.39005 > 0.39`)

Under the single declared heuristic `H1` (modeling `x -> Y_64(x)` on `{0,1}^256` as a uniformly random function — with zero secondary hash/PRG seed expander because all trail starts `s_i = salt_256 XOR i` (`i = 1..65600`) are provably distinct inputs to `Y_64` whose images `Y_64(s_i)` are i.i.d. uniform under `H1` alone), we condition sequentially on the first collision among completed-trail evaluations. Before the first collision occurs, every evaluated point is provably distinct (`0` revisits, overlaps, or cycles). The attack succeeds whenever (a) a collision occurs within the first `N_d = 338419106904382630073794068042366320640` distinct completed-trail evaluations and (b) none of the following explicitly bounded discrete failure events occurs:
1. **Birthday collision probability on `N_d` distinct points**: `P_coll >= 1 - prod_{j=0}^{N_d-1} (1 - j/2^256) >= 1 - exp(-N_d(N_d-1) / 2^257) = 0.39014824`.
2. **Zero online trail truncations (`L_max = 24 * L`)**: At most `M_trails = R_max + 64 = 65600` trails start. Each trail has exact discrete probability `(1 - theta)^(24*L) <= exp(-24)` of reaching `24*L` without hitting a DP. By union bound, `P_trunc_any <= 65600 * exp(-24) = 2.476e-06`. On the complement event, zero trails truncate and zero evaluations are discarded to truncation.
3. **Exact discrete `NegBin(64, theta)` unfinished active-lane tail (`Z_active >= 109 * L`)**: Let `Z_active = sum_{j=1}^64 G_j` (`G_j ~ i.i.d. Geom(theta)` on `{1,2,...}`, MGF `E[u^G] = theta*u / (1 - (1-theta)*u)`). Applying the exact discrete Chernoff bound at `u = (1 - 64/(109*L)) / (1 - theta) > 1` yields `P(Z_active >= 109*L) <= (109/64)^64 * ((1 - theta)/(1 - 64/(109*L)))^(109*L - 64) <= 1.000001 * exp(-64*(109/64 - 1 - ln(109/64))) = 1.805e-05` (no continuous Gamma approximation). Combined with (2), at least `N_online - 109*L >= N_d` evaluations belong to completed, retained DP trails.
4. **Same-trail rho cycle & start-set hit**: The probability that a collision lies inside a single trail (rather than merging two distinct trails) is at most `sum_{i=1}^{M_trails} E[L_i(L_i-1)/2] / 2^256 = M_trails * (1 - theta) / (theta^2 * 2^256) <= 1.738e-05`. The probability any online evaluation hits a starting state `s_i = salt_256 XOR i` (`i <= 65600`) is `P_start_hit <= N_online * 65600 / 2^256 = 1.921e-34`.
5. **Adaptive-query DP table overflow (`DPs > R_max = 65536`)**: Because adaptive iteration of a random function repeats outputs after merges, we decompose every query into **fresh** vs **repeated** evaluations. At each fresh step `t <= N_online`, hitting any previously seen state has conditional probability `<= (t-1)/2^256 < N_online/2^256`, so total collision events `C_total` are stochastically `<= Bin(N_online, N_online/2^256)` with mean `mu_c = N_online^2/2^256 = 0.99261`, giving `Pr[C_total >= 12] <= (e * mu_c / 12)^12 = 1.670e-08`. On `{C_total <= 11}` intersected with no rho cycle (4) and no trail truncation (2), each of the `<= 11` collision events causes at most one merging lane to follow an already-visited suffix to its terminal DP (adding at most `1` repeated DP per collision event, even under multi-way merges), while fresh queries have exact independent DP probability `theta` (`DP_fresh <= Bin(N_online, theta)`, `mu_dp = 61212.58`). Hence `DP_total <= DP_fresh + 11`, and by the exact Binomial Chernoff bound at `R_max - 11 = 65525` (`delta = 0.07045`), `P(DP_total > 65536) <= P(Bin(N_online, theta) > 65525) + Pr[C_total >= 12] <= 1.876e-64 + 1.670e-08`.
6. **False 47-bit DP tag match**: Because `tag47 = y[116..162]` is strictly disjoint from the DP predicate bits `y[0..115]`, the 47 tag bits are uniform and independent of `DP(y) = 1` under `H1`. Among at most `R_max = 65536` distinct DPs, `P(any false 47-bit tag match) <= R_max * (R_max - 1) / 2^48 = 1.526e-05`.
7. **Exact length-biased, shared-suffix retrace budget bound (`R_steps_max = 22 * L + 11 * Delta`)**: Colliding trails are NOT i.i.d. geometric: collision selection length-biases `(L_1, L_2)` and merged trails share a common suffix `S`, so `L_1 + L_2 = A_1 + A_2 + 2*S` where `A_1, A_2 >= 1` are the pre-merge prefixes and `S >= 0` is the post-merge shared suffix to the DP. We avoid any unconditional iid assumption via a direct union bound over ALL chronological fresh-merging step pairs `1 <= i < j <= N_online` (where `x_i, x_j` are first visits, not in a same-trail rho cycle). Fix any `(i, j)` and reveal all oracle outputs before step `j`: (a) backward fresh steps along `i`'s lane determine `A_1(i)` (stochastically `<= G_1 ~ Geom(theta)`), (b) backward fresh steps along `j`'s lane determine `A_2(j)` (stochastically `<= G_2 ~ Geom(theta)`, independent of `A_1(i)` because `x_j` is fresh so its current trail has never merged), and (c) `Y_r(x_j)` is drawn independently of all pre-`j` outputs so `Pr[Y_r(x_j) = Y_r(x_i) | F_{j-1}] = 2^-256` exactly. Forward steps along `i`'s lane from `Y_r(x_i)` to the DP (excluding a second/3-way collision along the suffix before reaching a DP, union-bounded across all pairs by `p_coll2 <= pair_factor * sum_{k>=1} (1 - theta)^(k-1) * (N_online / 2^256) = (N_online*(N_online-1)/2^257) * (N_online / (theta * 2^256)) = 8.048e-06`) are disjoint from `A_1(i)` and `A_2(j)` and independent of `{Y_r(x_j) = Y_r(x_i)}`, so `S(i)` is stochastically `<= G_3 - 1` (`G_3 ~ Geom(theta)` independent of `G_1, G_2`). For any even integer `K = 2*M + 2 = 22 * L` (`q = 1 - theta`), exact discrete summation gives `Pr[G_1 + G_2 + 2*(G_3 - 1) > K] = q^(K/2) + sum_{s=0}^{K/2-1} theta*q^(K-1-s)*(1 + (K-1-2*s)*theta)`; substituting `m = K/2 - 1 - s` (`K - 1 - 2*s = 1 + 2*m`) yields `q^(K/2) * (1 + sum_{m>=0} theta*q^m + sum_{m>=0} theta^2*(1+2*m)*q^m) = (4 - theta)*q^(K/2) < 4*exp(-theta*K/2) = 4*exp(-11)`. Summing over all `N_online*(N_online-1)/2` pairs `(i, j)` (which explicitly accounts for length-biased weighting `L_1 * L_2` and holds simultaneously for EVERY colliding trail pair in the run) gives `P(exists colliding pair with L_1 + L_2 > 22*L) <= (N_online*(N_online-1)/2^257) * 4*exp(-11) + p_coll2 = 0.49631 * 4*exp(-11) + 8.048e-06 = 4.120e-05`. On the complement event, Pass 1 takes `<= 22*L` steps (`len_1, len_2 <= 22*L < 256 * Delta`, fitting `<= 256` checkpoints per trail at compile-time `Delta = 2^109`), and Pass 2 takes `<= 8*Delta` (`<= 8` binary-search probes) `+ 1*Delta` (window alignment) `+ 2*Delta` (lockstep, 2 single-state `STEP_YR` calls per iteration) `= 11*Delta` single-state `STEP_YR` calls, so total retrace work is strictly `<= 22*L + 11*Delta = R_steps_max`.
8. **Adaptive-query Stage-1 prefilter cap (`H_max = 41591541985135573823596383034381698`, `0.5%` slack)**: Every batch with `s1_hit = 1` contains either a fresh lane evaluation with `y[0..12] == 0` or a repeated lane evaluation along one of the `<= 11` merged suffixes (on `{C_total <= 11}`, no rho cycle, no truncation). Total fresh lane Stage-1 hits `H_fresh` are stochastically `<= Bin(N_online, 2^-13)` (`mu_1 = 4.1385e+34`, exceeding `mu_1 + 10^31` with probability `< exp(-10^25)`). Each of the `<= 11` merged suffixes (including any cascaded/multi-way merges) copies a sub-segment of an already-evaluated fresh trail of length `< 24 * L`; for every trail `i in 1..65600`, its fresh Stage-1 hits `H_trail(i) <= Bin(24 * L, 2^-13)` exceed `1.01 * 24 * L * 2^-13` with probability `< exp(-10^26)` (union bound `< 10^(-10^26)` across all `65600` trails). Thus total repeated Stage-1 hits are `<= 11 * max_i H_trail(i) <= 11 * 1.01 * 24 * L * 2^-13 = 1.8027e+32`, and `H_fresh + H_repeated <= 4.1575e+34 < H_max = 4.1592e+34` with failure probability already covered by `Pr[C_total >= 12]` plus `< 10^(-10^25)`.
- **Combined exact discrete lower bound**: `P_succ >= 0.39005385 > 0.39`.

### 5.1 Cryptanalytic & Scaled Empirical Support for Heuristic `H1`

- **Cryptanalytic basis**: Every evaluation `x -> Y_64(x)` executes `56` full nonlinear rounds of SHA-256 (`t = 8..63`) mapping the 256-bit free block words `W[8..15] = x` into a bijective image of the `64`-round chaining value `H_2(x)`. In published SHA-256 cryptanalysis, the best known standard-IV collision attacks reach `31` rounds and semi-free-start collisions reach `38` rounds, with no known structural distinguisher on the 256-bit state transition of `64`-round SHA-256 (`56` active rounds from `S_8` with standard IV and fixed `M_1`). Modeling `x -> Y_64(x)` as a random mapping for van Oorschot-Wiener collision search is therefore the standard exploratory-lane assumption.
- **Reproducible scaled empirical diagnostics (executed inside `experiments/verify_mdfa_v7.py`)**: On the exact submitted `(M_1, W[0..7], Y_64)` map, deterministic scaled tests directly check the three distributional properties invoked by `H1` — (a) **counter-salted start uniformity & avalanche** (`512` starts `Y_64(salt_0 XOR i)`: bit-1 frequency `0.50042` vs `0.5000`, mean adjacent avalanche `128.503` / `256` bits vs `128.0`), (b) **scaled 5-bit DP geometric hitting-time & disjoint `tag47` independence** (`128` trails with `theta_5 = 1/32`: mean trail length `28.789` vs `32.0`, tail fraction `L > 64` equal to `0.1172` vs `(31/32)^64 = 0.1311`, conditional `tag47 = y[116..162]` bit-1 frequency `0.5` vs `0.5000`), and (c) **scaled 12-bit birthday collision step count** (`32` trails iterating `Y_64`: mean steps `80.312` vs theoretical `sqrt(pi/2 * 2^12) = 80.21`). Honest limitation: these scaled diagnostics test local consistency with random-mapping statistics and do not prove 256-bit uniformity at `2^128` scale.

## 6. Exact Gate-Ledger Category Definitions and Worst-Case Counts

- **`core_yr_xor64`** (`program_enforced_limit`, `integer_caps_by_width[64].xor = 64`): `B_max * 66689 = 5297231218007316865094862714826723601 * 66689` (`64`-bit XOR gates across at most `B_max` batches of `Y_64`).
- **`core_yr_and64`** (`program_enforced_limit`, `integer_caps_by_width[64].and = 64`): `B_max * 18422 = 5297231218007316865094862714826723601 * 18422` (`64`-bit AND/OR gates across at most `B_max` batches of `Y_64`; `not[64] = 0`).
- **`inner_stage1_or64`** (`program_enforced_limit`, `integer_caps_by_width[64].or = 64`): `B_max * 12 = 5297231218007316865094862714826723601 * 12` (`12` `or[64]` ops per batch testing `y[0..12] == 0` across all 64 lanes).
- **`inner_stage1_neq64`** (`program_enforced_limit`, `integer_caps_by_width[64].not_equal = 127`): `B_max = 5297231218007316865094862714826723601` (`1` `not_equal[64]` testing `m != ~0ULL` per batch).
- **`inner_ctr_add32`** (`program_enforced_limit`, `integer_caps_by_width[32].add = 154`): `B_max = 5297231218007316865094862714826723601` (`1` `add[32]` incrementing `inner_ctr` per batch).
- **`inner_ctr_eq32`** (`program_enforced_limit`, `integer_caps_by_width[32].equal = 63`): `B_max = 5297231218007316865094862714826723601` (`1` `equal[32]` comparing `inner_ctr == inner_limit` per batch).
- **`inner_exit_or1`** (`program_enforced_limit`, `integer_caps_by_width[1].or = 1`): `B_max = 5297231218007316865094862714826723601` (`1` `or[1]` combining `s1_hit | inner_done` per batch).
- **`inner_loop_branch256`** (`program_enforced_limit`, `old_word_ram_primitive_caps.conditional-branch256 = 1532`): `B_max = 5297231218007316865094862714826723601` (`1` combined conditional branch per inner batch).
- **`outer_epoch_ctrl_k6375`** (`worst_case`, `neutral_caps.K = 6375`): `N_outer * 256 = 1233357754359178854956766956 * 256` (explicitly covers `<= 218 <= 256` fixed-width integer/branch ops per outer epoch: `remaining_batches != 0`, `inner_limit = min(0xFFFFFFFF, remaining_batches)`, `remaining_batches -= inner_limit`, the `<= 10` ops on slow-path exit when `inner_done == 1` & `s1_hit == 0`, and `64` fixed-register lane checks `epoch_j += 1`, `epoch_j == E_max`, branch — every op `<= K = 6,375`).
- **`stage2_dp_filter_or64`** (`program_enforced_limit`, `integer_caps_by_width[64].or = 64`): `H_max * 99 = 41591541985135573823596383034381698 * 99` (remaining Stage-2 OR-reductions per Stage-1 hit, hard-capped at `H_max`).
- **`stage2_dp_filter_and64`** (`program_enforced_limit`, `integer_caps_by_width[64].and = 64`): `H_max * 4 = 41591541985135573823596383034381698 * 4` (exact dyadic `theta = (15/16)*2^-112` mask ANDs per Stage-1 hit).
- **`stage2_hit_add128`** (`program_enforced_limit`, `integer_caps_by_width[128].add = 634`): `H_max = 41591541985135573823596383034381698` (`1` `add[128]` incrementing `stage1_hits` per Stage-1 hit).
- **`stage2_hit_eq128`** (`program_enforced_limit`, `integer_caps_by_width[128].equal = 255`): `H_max * 4 = 41591541985135573823596383034381698 * 4` (explicitly covers all 4 comparisons at Stage-1 hit frequency: `stage1_hits == H_max`, `dp_mask != 0`, `dp_count == R_max`, and `inner_done == 0`).
- **`stage2_hit_branches`** (`program_enforced_limit`, `old_word_ram_primitive_caps.conditional-branch256 = 1532`): `H_max * 5 = 41591541985135573823596383034381698 * 5` (explicitly covers all 5 slow-path branches at Stage-1 hit frequency: `if (s1_hit)`, `if (stage1_hits == H_max)`, `if (dp_mask != 0)`, `if (dp_count == R_max)`, and `if (!inner_done) continue`).
- **`dp_table_reads_64b`** (`worst_case`, `addressed_memory_caps.load_unsigned`, `width = 64`, `address_bits = 14`): `R_max * 128 = 65536 * 128` (published C/Wasm 64-bit dereference lowering including physical 256-bit word indexing, subword selection, alignment, and full 256-bit reads across `2^14 = 16384` 32-byte words = `524288` B padded; exact Phase-3 Heapsort + scan bound `<= (24 + 50 + 2) * R_max = 76 * R_max <= 128 * R_max`).
- **`dp_table_writes_64b`** (`worst_case`, `addressed_memory_caps.store`, `width = 64`, `address_bits = 14`): `R_max * 128 = 65536 * 128` (published C/Wasm 64-bit store lowering including physical 256-bit word read-modify-write, masking/merge, and alignment across `2^14 = 16384` 32-byte words = `524288` B padded; exact Phase-2 recording + Phase-3 Heapsort bound `<= (1 + 16 + 34) * R_max = 51 * R_max <= 128 * R_max`).
- **`dp_record_sort_and_prep_k6375`** (`worst_case`, `neutral_caps.K = 6375`): `64 * 2048 + R_max * 4096 + N_M1 * 96 * 4096 = 131072 + 65536 * 4096 + 5000000 * 393216` (explicitly bounds non-memory fixed-width integer/bitwise/compare/branch ops, each `<= 1,532 < K = 6,375`, zero indexed RAM: (a) Phase-2 64-lane init via exhibited `SCATTER_LANE256` (`<= 64 * 1,290 <= 64 * 2,048` K-ops); (b) `<= 1,997` K-ops/DP for 64 fixed-lane checks (`512`), exhibited `EXTRACT_TAG47` (`188`), pack/address/counters (`16`), `salt_256 XOR seed_id` + exhibited `SCATTER_LANE256` (`1,281`), plus `<= 800` K-ops/record for `<= 24*R_max` `SIFT_DOWN` levels x `<= 32` ops + `extract_max`/`adjacent_scan` (`<= 2,797 <= 4,096` K-ops/record total); and (c) Phase-1 register-only exhibited body from Section 2 (`<= 24` ops candidate setup + `96` explicit `(vi, mask)` variants x `<= 708` K-covered 32-bit/branch ops including explicit 5-stage `ctz32` / `pen2` / `pen3` = `67,992 <= 96 * 4,096 = 393,216` K-ops per `M_1`, zero indexed RAM, zero multiply/divide)).
- **`retrace_checkpoint_reads_256b`** (`worst_case`, `addressed_memory_caps.read`, `width = 256`, `address_bits = 9`): `512` (binary-search Pass-2 aligned 256-bit reads from `CP[0..511]`).
- **`retrace_checkpoint_writes_256b`** (`worst_case`, `addressed_memory_caps.write`, `width = 256`, `address_bits = 9`): `512` (Pass-1 periodic aligned 256-bit checkpoint writes into `CP[0..511]`).
- **`retrace_yr_add32`** (`program_enforced_limit`, `integer_caps_by_width[32].add = 154`): `R_steps_max * 518 = 128985307794102676338745079645042550 * 518` (exact straight-line 32-bit additions inside `Y_64_word` per `STEP_YR` call; zero indexed RAM, zero loops).
- **`retrace_yr_xor32`** (`program_enforced_limit`, `integer_caps_by_width[32].xor = 32`): `R_steps_max * 663 = 128985307794102676338745079645042550 * 663` (exact straight-line 32-bit XORs inside `Y_64_word` per `STEP_YR` call; `fixed_rotate = fixed_shift = move = 0` gates).
- **`retrace_yr_and32`** (`program_enforced_limit`, `integer_caps_by_width[32].and = 32`): `R_steps_max * 106 = 128985307794102676338745079645042550 * 106` (exact straight-line 32-bit ANDs inside `Y_64_word` per `STEP_YR` call).
- **`retrace_step_add128`** (`program_enforced_limit`, `integer_caps_by_width[128].add = 634`): `R_steps_max * 4 = 128985307794102676338745079645042550 * 4` (explicitly covers all 4 increments inside `STEP_YR`: `total_steps`, `local_step`, `stride_ctr`, `cp_idx`).
- **`retrace_step_and256`** (`program_enforced_limit`, `integer_caps_by_width[256].and = 256`): `R_steps_max * 3 = 128985307794102676338745079645042550 * 3` (explicitly covers the 256-bit constant bitmask `AND`s for `DP(state)` and `save_cp` predicate inside `STEP_YR`).
- **`retrace_step_eq256`** (`program_enforced_limit`, `old_word_ram_primitive_caps.equal256 = 511`): `R_steps_max * 6 = 128985307794102676338745079645042550 * 6` (explicitly covers all 6 comparisons inside `STEP_YR`: `total_steps == R_steps_max`, `stride_ctr == Delta`, up to three `DP(state)` mask comparisons, and `x1 == x2`/window limit).
- **`retrace_step_branches`** (`program_enforced_limit`, `old_word_ram_primitive_caps.conditional-branch256 = 1532`): `R_steps_max * 6 = 128985307794102676338745079645042550 * 6` (explicitly covers all 6 conditional branches inside `STEP_YR`: cap abort, checkpoint save, `DP(state)` branches, merge check, and loop back).
- **`retrace_binsearch_setup_k6375`** (`worst_case`, `neutral_caps.K = 6375`): `4096` (explicitly covers all non-per-step Phase-4 setup using compile-time power-of-two `Delta = 2^109` — ZERO runtime division, remainder, or multiplication: `x_0(s_1)`/`x_0(s_2)` XORs, `d = len_long - len_short`, `r_off = d & (Delta - 1)` (`and256`), `d_win = d >> 109` (`fixed-shift256`), `hi = (len_short >> 109) + 1` (`fixed-shift256` + `add-mod-2^256`), `<= 8` binary-search probes with `mid = (lo + hi) >> 1` and checkpoint indexing (`<= 250` covered old word-RAM primitives total), and final 3-block digest equality check — every op `<= K = 6,375`).
- **`target_compressions`** (priced at official `N_64 = 115276` gates; literal full `Compress_64` calls ONLY): `N_M1 + 6 = 5000000 + 6` (covers the `N_M1` literal Phase-1 deterministic `M_1` preprocessing compressions and the final `6` literal compressions confirming full 3-block `SHA256_64(M(x_a)) == SHA256_64(M(x_b))`; partial single-lane `Y_64_word` retrace calls are NOT placed in `H` and are charged directly via `retrace_yr_add32`/`xor32`/`and32`).
