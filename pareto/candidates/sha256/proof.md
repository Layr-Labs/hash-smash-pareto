# SHA-256 (40-Round) Collision Bound via Fixed-Block-1 Algebraic Inversion, SAT-Synthesized MDFA Column-DP, and 6-Round Partial Bijection in 1 MiB

## 1. Scope, Target Semantics, and Honest Limitations

- **Target profile**: `sha256-r40-prefix-v1` (ordinary collision on full FIPS 180-4 padded messages with the first 40 SHA-256 compression rounds executed on every 512-bit block, standard IV and feed-forward retained).
- **Cost model**: `collision-gates-v3` (`hashsmash-gate-tm-v3`), where two-input `AND` and `XOR` cost 1 gate (`OR` via De Morgan = 1 gate), `NOT`/constants/wiring/fanout cost 0, addressed memory uses `addressed_memory_caps`, and scores normalize against canonical 32-byte complete-hash denominator `D_40 = 60998` gates (`N_40 = 69058` gates per target compression).
- **Honest scope boundary**: This submission establishes a constant-factor Boolean-circuit birthday collision upper bound conditional on heuristic `H1` (pseudorandom iteration behavior of the restricted compression map). It does **not** exhibit a concrete 256-bit collision witness and does **not** weaken practical preimage/PoW security of full SHA-256d.

## 2. Fixed-Block-1 3-Block Message Domain and 8-Step Algebraic Inversion

Every candidate message has fixed length 128 bytes (1,024 bits): `M(x) = M_1 || M_2(x)` with `M_2(x) = W[0..7] || x`, where `x in {0,1}^256` supplies words `W[8..15]`. FIPS 180-4 padding deterministically appends the constant third block `PAD_3 = 0x80000000 || 0^14 || 0x00000400`. Therefore `SHA256_r(M(x)) = Compress_r(Compress_r(H_1, W[0..7] || x), PAD_3)` where `H_1 = Compress_r(IV, M_1)` is fixed once across the entire walk.

Because `Compress_r(H_2, PAD_3)` is deterministic, any collision `H_2(x_a) = H_2(x_b)` with `x_a != x_b` yields a full-message collision `SHA256_r(M(x_a)) = SHA256_r(M(x_b))` with `M(x_a) != M(x_b)`. Moreover, fixing `H_1` and choosing any target round-8 internal state `S_8 = (a_8, b_8, c_8, d_8, e_8, f_8, g_8, h_8)` uniquely determines the 8 prefix words `W[0..7]` in closed form by inverting rounds `t = 0..7` backward from `S_8` to `H_1`:

1. Indexing compression state words as `(a_t, b_t, c_t, d_t, e_t, f_t, g_t, h_t)` with `a_0..a_{-3}` and `e_0..e_{-3}` fixed by `H_1`, and `a_8..a_5 = (a_8, b_8, c_8, d_8)` and `e_8..e_5 = (e_8, f_8, g_8, h_8)` fixed by `S_8`:
2. Rounds `t = 0..3` determine `T1_t = (a_{t+1} - Sigma_0(a_t) - Maj(a_t,b_t,c_t)) mod 2^32` and `e_{t+1} = (d_t + T1_t) mod 2^32` sequentially once `a_1..a_4` are fixed, while conversely `a_{t-3} = d_t = (e_{t+1} - T1_t) mod 2^32` for `t = 4..7` gives `a_4 = (e_8 - T1_7) mod 2^32`, `a_3 = (e_7 - T1_6) mod 2^32`, `a_2 = (e_6 - T1_5) mod 2^32`, `a_1 = (e_5 - T1_4) mod 2^32` in backward order `t = 7, 6, 5, 4` directly from `S_8`!
3. With all states `(a_t..h_t)` and `T1_t` for `t = 0..7` uniquely fixed, each prefix message word is determined in closed form by `W[t] = (T1_t - h_t - Sigma_1(e_t) - Ch(e_t,f_t,g_t) - K_t) mod 2^32` (`t = 0..7`). Choosing `a_8 = b_8 = c_8 = d_8 = 0` (up to single-bit MSB flips) and `e_8 = f_8 = -K_10 mod 2^32` (up to LSB/MSB variants) collapses Round 8 and Round 9 constants and cancels `K_10` in Round 10 while maximizing constant propagation in `W[16..23]`.

For `sha256-r40`, Phase 1 executes a 100% deterministic, zero-nonuniform-advice runtime preprocessing search (sequentially reusing `< 8 KiB` of the same `1 MiB` RAM before Phase 2 starts) over `N_M1 = 20000000` deterministic 512-bit candidate blocks `M_1(tid, ctr)` (`tid in 0..9`, `ctr in 0..1999999`): `M_1[0..3] = ASCII("AGY_M1_R40_V8") | tid`, `M_1[4] = 0x20261222`, `M_1[5] = 0xCAFEBABE ^ (tid * 0x9E3779B9)`, `M_1[13] = ctr`, all other words `0`. For each block, Phase 1 computes `H_1 = Compress_40(STD_IV, M_1)` (priced as 1 full `target_compression` at `N_40 = 69058` gates) and evaluates all `96` explicit zero-cost `S_8` variants (`6` values of `v = e_8 = f_8` in `{-K_10, 1-K_10, 2^31-K_10, 2^31+1-K_10, 2-K_11, 2^31+2-K_11}` x `16` MSB-flip masks on `(c_8, d_8, g_8, h_8)` with `a_8 = b_8 = 0`, each variant priced conservatively at `64` neutral word-RAM ops at cap `K = 6,375`), computing closed-form `W[0..7]` and retaining the lexicographically first `(M_1*, S_8*)` minimizing the exact constant-propagation penalty `sum_{j=0}^6 pen2(W[j] + sigma_0(W[j+1])) + pen3(W[7])` of the `W[16..23]` column-DP adders. This deterministic search yields:
- `M_1` = `[0x4147595f, 0x4d315f52, 0x34305f56, 0x38000003, 0x20261222, 0x1058d795, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x0012fdf8, 0x00000000, 0x00000000]`
- `H_1` = `[0xb5a4079b, 0x50de99b3, 0xe981b3d3, 0x8843cd67, 0x8f818e1b, 0xca7882d1, 0x0f69c775, 0x005f4a1f]`
- `S_8` = `[0x00000000, 0x00000000, 0x00000000, 0x00000000, 0xdbce7a43, 0xdbce7a43, 0x91ae2abc, 0x2be0789e]`
- `W[0..7]` = `[0xb6a8b3d0, 0x350a8a37, 0xfd302991, 0x5b72d174, 0x839ed8dc, 0xd18c5fce, 0xfa5b6ece, 0xfc9c44e1]`

## 3. SAT-Synthesized B_2 Compressor Cells, Column-DP Adders, and 6-Round Partial Bijection Y_r

All modular 32-bit multi-operand additions in rounds `t = 8..r-1` and message schedule `W[16..r-1]` are lowered to exact 2-input `B_2` gates (`AND2 = 1`, `XOR2 = 1`, `NOT = 0`) using pair-encoded carries `(p, x2)` representing `x1 + x2` where `p = x1 ^ x2`, scheduled by exact column-level shortest-path dynamic programming over both direct and bit-complemented forms (`~sum = sum(~x_i) + (n-1) - c`):

- **`MDFA` (8 gates; 5 bits `(p1, x2, x3, x4, p2)` -> `(b0, pc, a1)` with `b0 + 2(a1 + (pc^a1)) = x1+x2+x3+x4+x5`)**: `g1=p1^x3`, `g2=x2^g1`, `g3=p2^g1`, `g4=p1|g2`, `g5=g1^g4`, `g6=x4^g3`, `g7=(~p2)&g6`, `g8=g4^g7`; outputs `(g3, g8, g5)` (6 XOR + 2 AND/OR).
- **`MDFA_c0` (6 gates; 4 bits `(p1, x2, x4, p2)` -> `(b0, pc, a1)`)**: `g1=p1^x4`, `g2=p1|x2`, `g3=(~p2)&g1`, `g4=p1^p2`, `g5=g2^g3`, `g6=p1^g2`; outputs `(g4, g5, g6)` (4 XOR + 2 AND/OR).
- **`MDFA_c1` (6 gates; 4 bits + const 1 -> `(b0, pc, a1)`)**: `g1=x4|p2`, `g2=x2^p2`, `g3=p1&(~g2)`, `g4=g1^g3`, `g5=p1^p2`, `g6=x2^g4`; outputs `(~g5, g6, g1)` (4 XOR + 2 AND/OR).
- **`P1S2` (7 gates; 1 pair + 2 singles `(p1, x2, x3, x4)` -> `(b0, pc, a1)`)**: `g1=x3&x4`, `g2=x3^x4`, `g3=p1|x2`, `g4=p1&(~g2)`, `g5=g3&(~g4)`, `g6=p1^g2`; outputs `(g6, g1^g5, g1)` (3 XOR + 4 AND/OR).
- **`PFA` (4 gates; 1 pair + 1 single `(p, x2, w)` -> `(s, cout)`)**: `s=p^w`, `q=x2^w`, `r=p&q`, `cout=x2^r` (3 XOR + 1 AND; collapses to 1 gate when `w in {0,1}`).
- **Pair-encoded `Ch` + `h` and `Maj`**: Using `y_fg = f ^ g` and `y_gh = g ^ h`, we compute `ch_xor_h = y_gh ^ (e & y_fg)` in 2 gates/bit so `(ch_xor_h, h)` enters `T1` as a pre-formed pair. `Maj(a,b,c) = b ^ ((a^b) & (b^c))` reuses `x_prev = b ^ c` across rounds (2 gates/bit, collapsing to 1 gate/bit when `c` is constant in Round 10).

### 3.1 Exact 6-Round Partial Back-End Bijection `Y_40`

Instead of completing the final 6 rounds and feed-forward `H_2 = H_1 + S_40` inside the online vOW kernel, the circuit halts early and outputs the 256-bit tuple `Y_40(x) = (hw_{r-1}, t1p_{r-2}, a_{r-6}, a_{r-7}, t1_{r-5}, ap_{r-5}, e_{r-2}, e_{r-3})` where:
- `ap_{r-5} = T1_{r-6} + Maj(a_{r-6}, a_{r-7}, a_{r-8})` (omitting `Sigma_0(a_{r-6})`),
- `t1_{r-5} = T1_{r-5}`, `e_{r-3} = a_{r-7} + T1_{r-4}`, `e_{r-2} = a_{r-6} + T1_{r-3}`,
- `t1p_{r-2} = W_{r-2} + Ch(e_{r-2}, e_{r-3}, e_{r-4}) + h_{r-2}` (omitting `Sigma_1(e_{r-2}) + K_{r-2}`),
- `hw_{r-1} = e_{r-4} + W_{r-1}` (omitting `Sigma_1(e_{r-1}) + Ch(e_{r-1}, e_{r-2}, e_{r-3}) + K_{r-1}`).

**Theorem (Bijection)**: For fixed `H_1`, `Y_40(x) -> S_40(x) -> H_2(x) = H_1 + S_40(x)` is a bijection on `{0,1}^256`. Proof by explicit inverse: recover `a_{r-5} = ap_{r-5} + Sigma_0(a_{r-6})`, `a_{r-4} = t1_{r-5} + T2(a_{r-5}, a_{r-6}, a_{r-7})`, `T1_{r-4} = e_{r-3} - a_{r-7}`, `a_{r-3} = T1_{r-4} + T2(a_{r-4}, a_{r-5}, a_{r-6})`, `T1_{r-3} = e_{r-2} - a_{r-6}`, `a_{r-2} = T1_{r-3} + T2(a_{r-3}, a_{r-4}, a_{r-5})`, `T1_{r-2} = t1p_{r-2} + Sigma_1(e_{r-2}) + K_{r-2}`, `a_{r-1} = T1_{r-2} + T2(a_{r-2}, a_{r-3}, a_{r-4})`, `e_{r-1} = a_{r-5} + T1_{r-2}`, `T1_{r-1} = hw_{r-1} + Sigma_1(e_{r-1}) + Ch(e_{r-1}, e_{r-2}, e_{r-3}) + K_{r-1}`, `a_r = T1_{r-1} + T2(a_{r-1}, a_{r-2}, a_{r-3})`, `e_r = a_{r-4} + T1_{r-1}`. Hence `Y_40(x_a) = Y_40(x_b)` if and only if `H_2(x_a) = H_2(x_b)`, so iterating `x <- Y_40(x)` preserves the exact collision set of `H_2` and `SHA256_40(M(x))`.

### 3.2 Exact Per-Round Gate Breakdown and Peak Register Liveness for `Y_40`

Evaluating `W[t]` on the fly inside each round `t = 16..39` keeps at most **`960`** live 1-bit wires simultaneously (`<= 1,024`, so every register index fits in 10 bits). Executing `K = 64` parallel vOW lanes in 64-bit bitsliced registers (`uint64_t`) maps every `XOR` node 1-to-1 to `integer_caps_by_width[64].xor = 64` and every `AND`/`OR` node 1-to-1 to `integer_caps_by_width[64].and = 64` (with `NOT` free at `not[64] = 0`). The exact live gate count of `Y_40` (independently compiled and verified bit-exact by `experiments/verify_mdfa_v7.py`) is:
- **Exact `Y_40` gate count per 64-lane batch**: **`33662`** `xor[64]` operations + **`9466`** `and[64]` operations = **`43128`** 64-bit bitwise operations (`2760192` gates per 64-lane batch = **`43128`** gates per evaluation).

| Round | XOR2 | AND2/OR2 | Total |
| --- | ---: | ---: | ---: |
| r= 8 |     0 |     0 |     0 |
| r= 9 |   404 |    64 |   468 |
| r=10 |   622 |   187 |   809 |
| r=11 |   714 |   215 |   929 |
| r=12 |   895 |   279 |  1174 |
| r=13 |   924 |   279 |  1203 |
| r=14 |   924 |   279 |  1203 |
| r=15 |   924 |   279 |  1203 |
| r=16 |  1120 |   333 |  1453 |
| r=17 |  1127 |   340 |  1467 |
| r=18 |  1124 |   337 |  1461 |
| r=19 |  1123 |   336 |  1459 |
| r=20 |  1103 |   316 |  1419 |
| r=21 |  1123 |   336 |  1459 |
| r=22 |  1120 |   333 |  1453 |
| r=23 |  1246 |   366 |  1612 |
| r=24 |  1373 |   370 |  1743 |
| r=25 |  1375 |   372 |  1747 |
| r=26 |  1374 |   371 |  1745 |
| r=27 |  1375 |   372 |  1747 |
| r=28 |  1373 |   370 |  1743 |
| r=29 |  1375 |   372 |  1747 |
| r=30 |  1373 |   370 |  1743 |
| r=31 |  1375 |   372 |  1747 |
| r=32 |  1375 |   372 |  1747 |
| r=33 |  1374 |   371 |  1745 |
| r=34 |  1218 |   343 |  1561 |
| r=35 |  1030 |   277 |  1307 |
| r=36 |  1001 |   273 |  1274 |
| r=37 |   972 |   276 |  1248 |
| r=38 |   663 |   185 |   848 |
| r=39 |   543 |   121 |   664 |
| **Total (`Y_40`)** | **33662** | **9466** | **43128** |

## 4. Complete Freestanding Algorithm, Memory Layout (<= 1 MiB), and Hard Caps

### 4.1 Exact 1 MiB (`1,048,576` Bytes) Resident Memory Budget

Every resident byte (code, constants, working state, DP table, retrace checkpoint buffer) fits strictly within `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`):

| Region | Exact Layout | Bytes |
| --- | --- | ---: |
| DP table `T[0..R_max-1]` | `100000` aligned `uint64_t` slots (`17`-bit `seed_id` + `47`-bit `dp_tag`, `address_bits = 17`, `width = 64`) | `800000` |
| Retrace checkpoint buffer `CP[0..511]` | `512` aligned 256-bit words (`256` checkpoints x `2` trails, `address_bits = 9`, `width = 256`) | `16384` |
| `K = 64` bitsliced `Y_40` registers | `960` live `uint64_t` wires (`<= 1,024`) | `7680` |
| Per-lane trail metadata & loop scalars | `64` lanes x (`4 B` `seed_id` + `12 B` `epoch_ctr` + `16 B` scratch) | `2048` |
| Fixed constants & coins | `M_1`, `H_1`, `S_8`, `W[0..7]`, `K[0..39]`, `salt_256` (Phase 1 `< 8 KiB` scratch reuses DP RAM prior to Phase 2) | `1024` |
| Straight-line `Y_40` native code | `43128` 2-input instructions x `4 B` (`2`-bit op + `3 x 10`-bit reg index) | `172512` |
| Auxiliary code (vOW, Heapsort, rolled `SHA256_40`, `M_1` search) | Compact loop/sort/retrace/search routines | `12288` |
| **Total resident memory** | **Strictly `<= 1,048,576 B` (`36640` B headroom)** | **`1011936`** |

### 4.2 Exact Algorithm Pseudocode and Program-Enforced Hard Limits

Parameters:
- Parallel bitsliced lanes: `K = 64` (`uint64_t`), unrolling factor `U = 1` (zero replay).
- Distinguished-point predicate `DP(y)`: `(y[0..110] == 0) AND NOT(y[111] AND y[112])` with exact density `theta = (3/2) * 2^-112` and mean trail length `L = floor(1/theta) = 3461531239023218419020330886146730`.
- Hard DP table capacity: `R_max = 100000` (zero overwrites; online walk halts immediately if `dp_count == R_max`).
- Hard online batch budget: `B_max = 5293689642927717893773594782679607978` batches of 64 lanes (`N_online = 64 * B_max = 338796137147373945201510066091494910592` evaluations), partitioned into `N_outer = ceil(B_max / 2^32) = 1232533166866683842095917739` outer epochs of at most `2^32` inner batches.
- Hard Stage-1 prefilter hit cap (`d_1 = 13`, checking `y[0..12] == 0`): `H_max = 41398307285708168841151315448924122` (abort if `stage1_hits == H_max`).
- Hard per-trail online truncation cap: `L_max = 22 * L` (`E_max = ceil(22 * L / 2^32)` outer epochs; checked once per outer epoch; if ANY trail reaches `E_max`, the algorithm immediately aborts, guaranteeing zero discarded truncated-trail evaluations on every non-aborting run).
- Hard retrace compression cap: `R_steps_max = 16 * L = 55384499824371494704325294178347680` single-lane `Y_40`/`SHA256_40` compressions (Pass 1 `<= 15 * L` + Pass 2 binary search `<= 1 * L`).

```text
ALGORITHM SHA256_R_VOW_COLLISION:
  // Phase 1: Deterministic Runtime Preprocessing (zero nonuniform advice; < 8 KiB scratch inside 1 MiB RAM)
  1. Deterministically enumerate tid=0..9, ctr=0..1999999: form M_1(tid, ctr), compute H_1 = Compress_40(STD_IV, M_1),
     evaluate all 96 explicit S_8 variants via closed-form W[0..7] inversion and exact constant-penalty scoring,
     and retain the lexicographically first minimum (M_1, H_1, S_8, W[0..7]).
  2. Draw salt_256 <- independent-uniform-random256 (fresh algorithmic coins; 0 gates).
  3. For lane j = 0..63: seed_id[j] = j+1; x_0 = salt_256 XOR zero_extend_256(seed_id[j]); load lane j; epoch[j] = 0.
     next_seed_id = 64; dp_count = 0; stage1_hits = 0; outer_ctr = 0.

  // Phase 2: Online 64-lane bitsliced vOW walk (2-level nested loop)
  4. While outer_ctr < N_outer (= 1232533166866683842095917739) and dp_count < R_max (= 100000):
       inner_ctr = 0; inner_limit = min(2^32, B_max - outer_ctr * 2^32)
       Loop (inner):
         y[0..255] = Y_40_bitsliced_64(x[0..255])        // 33662 xor[64] + 9466 and[64]
         m = y[0] | y[1] | ... | y[12]                   // 12 or[64] (Stage-1 d1=13)
         s1_hit = (m != 0xFFFFFFFFFFFFFFFF)              // 1 not_equal[64] (127 gates)
         inner_ctr = inner_ctr + 1                       // 1 add[32] (154 gates)
         inner_done = (inner_ctr == inner_limit)         // 1 equal[32] (63 gates)
         x = y                                           // wiring / register rename (0 gates)
         if (s1_hit | inner_done) goto slow_path         // 1 or[1] (1) + 1 conditional-branch256 (1532)
       slow_path:
         if (s1_hit):                                    // <= H_max times (hard-capped)
           stage1_hits += 1; if (stage1_hits == H_max) abort
           z111 = m | y[13] | ... | y[110]; dp_mask = Stage2(z111, y[111..114])  // 98 or[64] + 2 and[64]
           if (dp_mask != 0):                            // <= R_max DP events total
             for each set bit j in dp_mask (if dp_count < R_max):
               tag47 = extract_lane_bits(y, j, 115..161)
               T[dp_count++] = (seed_id[j] << 47) | tag47   // addressed_memory_caps write(64, 17)
               seed_id[j] = ++next_seed_id; epoch[j] = 0
               x_0 = salt_256 XOR zero_extend_256(seed_id[j]); transpose_into_lane(x, j, x_0)
         if (!inner_done && dp_count < R_max) continue inner loop
       // Outer epoch maintenance (executed <= N_outer times):
       outer_ctr += 1
       for j = 0..63: epoch[j] += 1; if (epoch[j] >= E_max) abort   // L_max = 22*L; zero discarded truncated trails

  // Phase 3: Deterministic in-place Heapsort + Adjacent Scan (zero hash-table overwrites)
  5. In-place Heapsort T[0..dp_count-1] by low 47-bit dp_tag (<= 36 * R_max reads & writes at width=64, address_bits=17).
  6. Linearly scan i = 0..dp_count-2 for T[i].dp_tag == T[i+1].dp_tag (first match gives pair (s_1, s_2)).

  // Phase 4: Checkpointed Binary-Search Retrace + Full 3-Block Confirmation
  7. Pass 1: Walk s_1 from x_0(s_1) = salt_256 XOR s_1 and s_2 from x_0(s_2) = salt_256 XOR s_2 using rolled 1-lane Y_40
     (same bijection transition as Phase 2, conservatively priced at 1 full target_compression = N_40 gates per step),
     saving CP1[k] / CP2[k] every Delta = ceil(15 * L / 256) steps into CP[0..511] (width=256, address_bits=9),
     halting if cumulative steps reach R_steps_max = 16 * L (= 55384499824371494704325294178347680).
  8. Pass 2: Let d = |len_1 - len_2|. Binary-search j in [0, floor(min(len_1,len_2)/Delta)] (<= 8 probes x < Delta steps)
     to isolate the Delta-window containing the merge, then step <= Delta steps to find x_a != x_b with H_2(x_a) == H_2(x_b).
  9. Compute full 3-block SHA256_40(M(x_a)) and SHA256_40(M(x_b)) (6 target_compressions at N_40) and output (M(x_a), M(x_b)).
```

## 5. Exact Discrete Success Probability Union Bound (`P_succ >= 0.39005 > 0.39`)

Under the single declared heuristic `H1` (modeling `x -> Y_40(x)` on `{0,1}^256` as a uniformly random function — with zero secondary hash/PRG seed expander because all trail starts `s_i = salt_256 XOR i` (`i = 1..100064`) are provably distinct inputs to `Y_40` whose images `Y_40(s_i)` are i.i.d. uniform under `H1` alone), we condition sequentially on the first collision among completed-trail evaluations. Before the first collision occurs, every evaluated point is provably distinct (`0` revisits, overlaps, or cycles). The attack succeeds whenever (a) a collision occurs within the first `N_d = 338418830242320414393836850024904916992` distinct completed-trail evaluations and (b) none of the following explicitly bounded discrete failure events occurs:
1. **Birthday collision probability on `N_d` distinct points**: `P_coll >= 1 - prod_{j=0}^{N_d-1} (1 - j/2^256) >= 1 - exp(-N_d(N_d-1) / 2^257) = 0.39014774`.
2. **Zero online trail truncations (`L_max = 22 * L`)**: At most `M_trails = R_max + 64 = 100064` trails start. Each trail has exact discrete probability `(1 - theta)^(22*L) <= exp(-22)` of reaching `22*L` without hitting a DP. By union bound, `P_trunc_any <= 100064 * exp(-22) = 2.791e-05`. On the complement event, zero trails truncate and zero evaluations are discarded to truncation.
3. **Exact discrete `NegBin(64, theta)` unfinished active-lane tail (`Z_active >= 109 * L`)**: Let `Z_active = sum_{j=1}^64 G_j` (`G_j ~ i.i.d. Geom(theta)` on `{1,2,...}`, MGF `E[u^G] = theta*u / (1 - (1-theta)*u)`). Applying the exact discrete Chernoff bound at `u = (1 - 64/(109*L)) / (1 - theta) > 1` yields `P(Z_active >= 109*L) <= (109/64)^64 * ((1 - theta)/(1 - 64/(109*L)))^(109*L - 64) <= 1.000001 * exp(-64*(109/64 - 1 - ln(109/64))) = 1.805e-05` (no continuous Gamma approximation). Combined with (2), at least `N_online - 109*L >= N_d` evaluations belong to completed, retained DP trails.
4. **Same-trail rho cycle & start-set hit**: The probability that the first collision lies inside a single trail (rather than merging two distinct trails) is at most `sum_{i=1}^{M_trails} E[L_i(L_i-1)/2] / 2^256 = M_trails * (1 - theta) / (theta^2 * 2^256) <= 1.035e-05`. The probability any online evaluation hits a starting state `s_i = salt_256 XOR i` (`i <= 100064`) is `P_start_hit <= N_online * 100064 / 2^256 = 2.928e-34`.
5. **DP table overflow (`DPs > R_max = 100000`)**: Expected DPs `mu_dp = N_online * theta = 97874.64`. By the exact discrete Binomial Chernoff bound (`delta = 0.02172`), `P(Bin(N_online, theta) > 100000) <= 1.218e-10`.
6. **False 47-bit DP tag match**: Among at most `R_max = 100000` distinct DPs, `P(any false 47-bit tag match) <= R_max * (R_max - 1) / 2^48 = 3.553e-05`.
7. **Retrace budget exhaustion (`R_steps_max = 16 * L`)**: For the two colliding trails (`L_1, L_2 ~ i.i.d. Geom(theta)`), exact discrete `NegBin(2, theta)` gives `P(L_1 + L_2 > 15*L) = (1 - theta)^(15*L) * (1 + 15*L*theta/(1-theta)) <= 16.01 * exp(-15) = 4.897e-06`. With `Delta = ceil(15*L / 256)`, Pass 2 binary search uses at most `9 * Delta < 0.53 * L < L` steps, so total retrace work is strictly `<= 16 * L = R_steps_max`.
8. **Stage-1 prefilter cap (`H_max = 41398307285708168841151315448924122`)**: By union bound over 64 lanes, `P(any lane triggers Stage-1 in a batch) <= 64 * 2^-13`, so `E[stage1_hits] <= N_online * 2^-13`; `H_max` exceeds this by `0.1%` (`> 10^12` standard deviations, `P(abort) < 10^-1000`).
- **Combined exact discrete lower bound**: `P_succ >= 0.39005100 > 0.39`.

## 6. Exact Gate-Ledger Category Definitions and Worst-Case Counts

- **`core_yr_xor64`** (`exact`, `integer_caps_by_width[64].xor = 64`): `B_max * 33662 = 5293689642927717893773594782679607978 * 33662` (`64`-bit XOR gates across all `B_max` batches of `Y_40`).
- **`core_yr_and64`** (`exact`, `integer_caps_by_width[64].and = 64`): `B_max * 9466 = 5293689642927717893773594782679607978 * 9466` (`64`-bit AND/OR gates across all `B_max` batches of `Y_40`; `not[64] = 0`).
- **`inner_stage1_or64`** (`exact`, `integer_caps_by_width[64].or = 64`): `B_max * 12 = 5293689642927717893773594782679607978 * 12` (`12` `or[64]` ops per batch testing `y[0..12] == 0` across all 64 lanes).
- **`inner_stage1_neq64`** (`exact`, `integer_caps_by_width[64].not_equal = 127`): `B_max = 5293689642927717893773594782679607978` (`1` `not_equal[64]` testing `m != ~0ULL` per batch).
- **`inner_ctr_add32`** (`exact`, `integer_caps_by_width[32].add = 154`): `B_max = 5293689642927717893773594782679607978` (`1` `add[32]` incrementing `inner_ctr` per batch).
- **`inner_ctr_eq32`** (`exact`, `integer_caps_by_width[32].equal = 63`): `B_max = 5293689642927717893773594782679607978` (`1` `equal[32]` comparing `inner_ctr == inner_limit` per batch).
- **`inner_exit_or1`** (`exact`, `integer_caps_by_width[1].or = 1`): `B_max = 5293689642927717893773594782679607978` (`1` `or[1]` combining `s1_hit | inner_done` per batch).
- **`inner_loop_branch256`** (`exact`, `old_word_ram_primitive_caps.conditional-branch256 = 1532`): `B_max = 5293689642927717893773594782679607978` (`1` combined conditional branch per inner batch).
- **`outer_epoch_ctrl_k6375`** (`worst_case`, `neutral_caps.K = 6375`): `N_outer * 256 = 1232533166866683842095917739 * 256` (covers all outer-epoch counter increments, slow-path `s1_hit`/`inner_done` checks on epoch boundaries, `64` per-lane `epoch[j]` checks/branches, and loop exits once per `2^32` batches).
- **`stage2_dp_filter_or64`** (`program_enforced_limit`, `integer_caps_by_width[64].or = 64`): `H_max * 98 = 41398307285708168841151315448924122 * 98` (remaining Stage-2 OR-reductions per Stage-1 hit, hard-capped at `H_max`).
- **`stage2_dp_filter_and64`** (`program_enforced_limit`, `integer_caps_by_width[64].and = 64`): `H_max * 2 = 41398307285708168841151315448924122 * 2` (exact dyadic `theta = (3/2)*2^-112` mask ANDs per Stage-1 hit).
- **`stage2_hit_add128`** (`program_enforced_limit`, `integer_caps_by_width[128].add = 634`): `H_max = 41398307285708168841151315448924122` (`1` `add[128]` incrementing `stage1_hits` per Stage-1 hit).
- **`stage2_hit_eq128`** (`program_enforced_limit`, `integer_caps_by_width[128].equal = 255`): `H_max * 2 = 41398307285708168841151315448924122 * 2` (covers `stage1_hits == H_max` and `dp_mask != 0` comparisons per Stage-1 hit).
- **`stage2_hit_branches`** (`program_enforced_limit`, `old_word_ram_primitive_caps.conditional-branch256 = 1532`): `H_max * 4 = 41398307285708168841151315448924122 * 4` (covers `if (s1_hit)`, `if (stage1_hits == H_max)`, `if (dp_mask != 0)`, and the return-to-inner-loop branch per Stage-1 hit).
- **`dp_table_reads_64b`** (`worst_case`, `addressed_memory_caps.read`, `width = 64`, `address_bits = 17`): `R_max * 36 = 100000 * 36` (deterministic worst-case in-place Heapsort + adjacent scan reads over `R_max <= 2^17` aligned 64-bit slots).
- **`dp_table_writes_64b`** (`worst_case`, `addressed_memory_caps.write`, `width = 64`, `address_bits = 17`): `R_max * 36 = 100000 * 36` (deterministic worst-case DP recording + in-place Heapsort writes over `R_max <= 2^17` aligned 64-bit slots).
- **`dp_record_sort_and_prep_k6375`** (`worst_case`, `neutral_caps.K = 6375`): `R_max * 8192 + N_M1 * 96 * 64 = 100000 * 8192 + 20000000 * 6144` (covers all counter-salted trail-start XORs `salt_256 XOR seed_id`, DP lane extraction/transposition, Heapsort comparisons/index arithmetic/branches, adjacent scan control, and all `N_M1 * 96` deterministic Phase-1 `S_8` variant evaluations).
- **`retrace_checkpoint_reads_256b`** (`worst_case`, `addressed_memory_caps.read`, `width = 256`, `address_bits = 9`): `512` (binary-search Pass-2 reads from `CP[0..511]`).
- **`retrace_checkpoint_writes_256b`** (`worst_case`, `addressed_memory_caps.write`, `width = 256`, `address_bits = 9`): `512` (Pass-1 periodic checkpoint saves into `CP[0..511]`).
- **`retrace_step_add128`** (`program_enforced_limit`, `integer_caps_by_width[128].add = 634`): `R_steps_max * 2 = 55384499824371494704325294178347680 * 2` (step counter and checkpoint-stride counter increments per retrace step).
- **`retrace_step_eq256`** (`program_enforced_limit`, `old_word_ram_primitive_caps.equal256 = 511`): `R_steps_max * 3 = 55384499824371494704325294178347680 * 3` (step-cap, checkpoint-stride, and DP/state equality comparisons per retrace step).
- **`retrace_step_branches`** (`program_enforced_limit`, `old_word_ram_primitive_caps.conditional-branch256 = 1532`): `R_steps_max * 3 = 55384499824371494704325294178347680 * 3` (step-cap, checkpoint-save, and loop-exit branches per retrace step).
- **`target_compressions`** (priced at official `N_40 = 69058` gates): `N_M1 + R_steps_max + 6 = 20000000 + 55384499824371494704325294178347680 + 6` (covers all `N_M1` Phase-1 deterministic `M_1` preprocessing compressions, all `<= 16 * L` single-lane `Y_40` retrace steps, and the final 6 compressions confirming full 3-block `SHA256_40(M(x_a)) == SHA256_40(M(x_b))`).
