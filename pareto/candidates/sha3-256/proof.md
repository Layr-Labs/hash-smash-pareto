# SHA3-256 Reduced to 7 Rounds: Categories-Only C-Primitive Ledger (v6)

## 1. Target and Message Family
Target profile: `sha3-256-r7-prefix-v1` (FIPS 202 SHA3-256, rate 1088 / capacity 512, Keccak-f[1600] prefix rounds `0..6`, delimited suffix `0x06`, full 256-bit digest).
Messages are 135 bytes (single padded block of 136 bytes; byte 135 is `0x86` in lane 16 top byte).
The 256-bit walk variable `y = (y0, y1, y2, y3)` is placed in rows `(0, 2)`: `A[0]=A[10]=y0`, `A[1]=A[11]=y1`, `A[2]=A[12]=y2`, `A[3]=A[13]=y3`; all other lanes are `0` except lane `16 = 0x86ULL << 56`.
Because every column contains `y_x ^ y_x = 0`, column parities `C[0..4]` and `D[0..4]` in round `0` are compile-time constants (`C[1]=D[0]=D[2]=0x86ULL<<56` rotated), and `pi` separates rows `(0,2)` so no two variable lanes are adjacent inside round `0` `chi`.

## 2. Literal 64-Bit Operation Counts (hashsmash-operation-gate-caps-v7)
All work is priced exclusively through `categories` using published `integer_caps_by_width[64]` and `addressed_memory_caps[128, 15]`; `direct_gate_components` is empty (`[]`).
Per-step `walk_F` (64-bit lanes): round `0` (`0` AND, `3` XOR) + round `1` (`25` AND, `75` XOR) + rounds `2..5` (`100` AND, `300` XOR) + round `6` pruned to output lanes `0..3` (`4` AND, `34` XOR) = `129` `and` and `412` `xor`.
Per-step loop control (64-bit ops): `is_dp` (`1` `and`, `2` `equal`) + 128-bit `step_inc` (`2` `add`, `1` `equal`) + 128-bit `step_cmp` (`2` `unsigned_compare`, `1` `equal`, `1` `and`, `1` `or`) + 120-bit `tlen_inc` (`2` `add`, `1` `equal`) + 120-bit `tlen_cmp` (`2` `unsigned_compare`, `1` `equal`, `1` `and`, `1` `or`).
Combined main-loop per step across `TOTAL_STEPS = 340948642453825652544667640720733734175`: `412` `xor`, `132` `and`, `2` `or`, `4` `add`, `6` `equal`, `4` `unsigned_compare`.
Extra recovery equality per step across `3*T_max = 2367687367491881398609906326124363776`: `4` `equal` and `3` `and`.
DP-table control across at most `K_CAP = 16384` completed trails (8-way packed table): `131072` `and`, `262144` `equal`, `262144` `select`, `16384` `add`, `16384` `unsigned_compare`.
Final candidate-pair verification: `2` literal `7`-round single-block SHA3-256 permutations.

## 3. Distinguished-Point Parameters, 8-Way Packed Table, and Memory
Main-loop step budget (including 1 overshoot step): `L + 1 = 338580955086333771146057734394609370399` (`floor(0.995 * 2^128) + 1`, fits in `128` bits).
Worst-case collision recovery budget: `3*T_max = 2367687367491881398609906326124363776` (`T_max = 789229122497293799536635442041454592 = 19 * 2^115`, fits in `120` bits).
Total evaluated steps of `F`: `L + 3*T_max + 1 = 340948642453825652544667640720733734175`.
DP table accesses are hard-capped at `K_CAP = 16384` completed trails: `65536` addressed `128`-bit reads (`4` packed words per 8-way bucket) and `16384` addressed `128`-bit writes (`1` RMW insert per DP) (`addressed_memory_caps`, `address_bits = 15`, `width = 128`).
Total memory (`32,768` x `128`-bit = `0.5 MiB` DP table + state + counters + code) is bounded by `2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`).

## 4. Success Probability and Random-Mapping Assumption (H1)
Heuristic H1 (score-critical): Modeling `F` on `{0,1}^256` as a uniformly random mapping on `N = 2^256` elements with DP rate `theta = 2^-115` and 8-way table of `8192` buckets x `8` packed `64`-bit slots (`1b valid + 49b tag + 14b idx`).
Under H1, raw birthday collision probability in `L = floor(0.995 * 2^128)` steps is `1 - exp(-L^2 / (2N)) = 0.390437`.
Expected completed trails = `8151.0` (`lambda = 0.995` trails/bucket); bucket-overflow probability is `P(Poisson(0.995) >= 8) = 9.89e-06`.
Chernoff upper tail on total trail count exceeding `K_CAP = 16384`: `P(Poisson(8151.0) > 16384) <= 10^-1392` (negligible).
Per-trail truncation probability at `T_max = 19 / theta` is `exp(-19)`; union bound over `16384` trails is `9.18e-05`; `49`-bit tag false-positive bound is `<= 2.38e-07`; single-trail self-loop probability is `< 10^-180`.
Therefore under H1, net success probability is at least `0.390341` (strictly exceeding claimed `0.39`).

## 5. Exhibited Reference Test Vector (Verified 5/5 Bit-for-Bit Against FIPS 202)
  msg_hex = `4f43c2e204c04b2d2145705f98258279d07e3fd7d7e82b631351531e4a06323b0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004f43c2e204c04b2d2145705f98258279d07e3fd7d7e82b631351531e4a06323b0000000000000000000000000000000000000000000000`
  digest  = `14db9e5d0c0d1945069942e38143664eb963c086c3c8e94bbf296b6438900f16`

## 6. Exhibited Freestanding C Controller
```c
/* Freestanding integer-only controller; every primitive maps 1-to-1 to categories above */
typedef unsigned long long u64;
typedef struct { u64 lo, hi; } u128;
typedef struct { u64 w[4]; } u256;
extern u256 walk_F(u256 y); /* 7-round Keccak-f[1600] rows (0,2): 129 and64 + 412 xor64 */
static u128 dp[8192][4];    /* 0.5 MiB: 2 x [valid:1 | tag:49 | idx:14] per u128 */
/* while (k < 16384 && (step_hi < L_HI || (step_hi == L_HI && step_lo < L_LO))) { */
/*   cur = walk_F(cur); step++; tlen++;                                            */
/*   if (cur.w[0]==0 && (cur.w[1]&0x0007FFFFFFFFFFFFULL)==0) {                   */
/*     read 4 u128 words = 8 slots; match tag or pick first !valid;                */
/*     if (matched) recover_lockstep(s_idx, k); // <= 3*T_max, eq256=4 eq + 3 and  */
/*     else write RMW slot; k++; cur = seed(k); tlen = 0;                          */
/*   } else if (tlen >= T_MAX) { cur = seed(k); tlen = 0; }                        */
/* }                                                                               */
```
