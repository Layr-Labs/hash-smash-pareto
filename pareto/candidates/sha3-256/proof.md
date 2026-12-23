# SHA3-256 Reduced to 7 Rounds: Self-Contained Randomized Brent Cycle-Finding (v12)

## 1. Target, Complete Message Domain, and Reference Test Vector
Target profile: `sha3-256-r7-prefix-v1` (FIPS 202 SHA3-256, rate 1088 / capacity 512, Keccak-f[1600] prefix rounds `0..6`, delimited suffix `0x06`, full 256-bit output, zero IV).
Output messages are complete 135-byte strings (`1080` bits `< 2^64`), produced by `encode_msg135(y, msg)` in Section 5 (pure wiring/constants, `0` gates). Bytes `0..31` and `80..111` store `y` in little-endian order (`A[0]=A[10]=y0`, `A[1]=A[11]=y1`, `A[2]=A[12]=y2`, `A[3]=A[13]=y3`); all other message bytes are `0`. Single-block SHA3-256 padding places `0x06 | 0x80 = 0x86` at byte `135` (`lane 16 = 0x86ULL << 56`).
Distinctness: because bytes `0..31` of `msg_a` and `msg_b` are literally `t` and `h` in little-endian order, `!eq256(t, h)` guarantees `msg_a != msg_b` as 135-byte messages. Final collision equality on all 256 output bits is checked directly with 2 target compressions (`return eq256(walk_F(t), walk_F(h))`).
Disclaimer: `baseline_improved: sha3-256-r7-nominal-v2` is retained solely as the schema-required reference identifier; this zero-memory Brent construction does NOT claim to improve the nominal `sha3-256-r7` frontier value.
Reference test vector (compiled cleanly with `gcc -O2 -Wall -Wextra -Werror` and matched bit-for-bit against official `verifier/keccak.py:sha3_256(msg, rounds=7)`):
  msg_hex = `4f43c2e204c04b2d2145705f98258279d07e3fd7d7e82b631351531e4a06323b0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000004f43c2e204c04b2d2145705f98258279d07e3fd7d7e82b631351531e4a06323b0000000000000000000000000000000000000000000000`
  digest  = `14db9e5d0c0d1945069942e38143664eb963c086c3c8e94bbf296b6438900f16`

## 2. Probability Space, Random Coins, Call Counts, and Iteration Bounds
Probability space: the probabilistic Boolean circuit draws a single 256-bit uniform random coin tape `coins[32] ~ Uniform({0,1}^256)` independent of the fixed target `sha3-256-r7`. Decoding `coins` into `u256 x0` (`load_le64`) and wiring into `encode_msg135` require `0` gates (free wiring and constants in `collision-gates-v3`).
Success event: `find_collision(coins, msg_a, msg_b)` returns `1` with `msg_a != msg_b` and `sha3_256_r7(msg_a) == sha3_256_r7(msg_b)`.
Phase 0 (init): `1` call to `walk_F(x0)`. Phase 1 (detect): `step` starts at `1`, `step < L_DET = 2 * 2^128` -> at most `L_DET - 1` iters and calls. Phase 2 (advance by `lam`): `adv < lam && adv < L_LOCK = 2^128` -> at most `L_LOCK` iters and calls. Phase 3 (lockstep): `lock < L_LOCK = 2^128` -> at most `L_LOCK` iters and `2 * L_LOCK` calls.
Exact upper bound on ALL search calls to `walk_F`: `1 + (L_DET - 1) + L_LOCK + 2 * L_LOCK = 5 * 2^128 = 1701411834604692317316873037158841057280`.
Exact upper bound on ALL loop iterations across Phases 1..3: `L_DET + 2 * L_LOCK = 4 * 2^128 = 1361129467683753853853498429727072845824`.
Total memory (`x0`, `coins[32]`, `msg_a[135]`, `msg_b[135]`, local 64-bit state, 192-bit counters, and code) is bounded by `2^14 = 16,384` bytes (`memory_log2_bytes = 14`). Zero DP table, zero addressed memory.
Final candidate-pair verification: `2` literal `7`-round single-block SHA3-256 permutations (`eq256(walk_F(t), walk_F(h))`).

## 3. Exact Un-folded 64-Bit Operation Counts (hashsmash-operation-gate-caps-v7)
All work is priced exclusively through `categories` using published `integer_caps_by_width[64]`; `direct_gate_components` is empty (`[]`) and addressed memory ops are zero. Zero-cap ops (`not`, `fixed_shift`, `fixed_rotate`, byte wiring) have cap `0`.
Per call of fully-unrolled zero-loop `walk_F` (Section 5, exact token count with zero constant folding): `511` `xor` and `154` `and` (plus `154` `not` and `203` `rotl64`, cap `0`).
Across all `TOTAL_CALLS = 1701411834604692317316873037158841057280` search calls to `walk_F`: `511` `xor` per call and `154` `and` per call.
Per-iteration worst-case upper bound across Phases 1..3 (`TOTAL_ITERS = 1361129467683753853853498429727072845824`): `lt192` (`3` uc, `2` eq, `3` and, `2` or) + `eq256` (`4` eq, `3` and) + `eq192` (`3` eq, `2` and) + `power` 192b shift (`2` or) + `2x inc192` (`6` add, `4` eq, `2` and) + Phase 1 conditional updates (`t=h` `4` sel + `power` `3` sel + `lam=0` `3` sel = `10` sel) -> conservative envelope charged per iter: `14` `and`, `6` `or`, `6` `add`, `19` `eq`, `6` `uc`, `10` `sel` (Phase 1 worst-case: `10` and, `4` or, `6` add, `13` eq, `3` uc, `10` sel; Phase 2: `7` and, `4` or, `3` add, `6` eq, `6` uc, `0` sel; Phase 3: `9` and, `2` or, `3` add, `10` eq, `3` uc, `0` sel).
One-time exit-path conditional stores (`encode_msg135` into `msg_a[135]`, `msg_b[135]` + final equality test `eq256(walk_F(t), walk_F(h))`): `8` `select` operations at cap `192` (`1,536` gates total) plus `4` `equal` (`508` gates) and `3` `and` (`192` gates) for the final comparison (charged via `exit_sel64`, `exit_eq64`, `exit_and64`).

## 4. Success Probability over Uniform Coin Tape `coins[32]` and Heuristic H1
Heuristic H1 (score-critical): For a uniform random start `x0 ~ Uniform({0,1}^256)` derived from `coins[32]`, the tail length `mu` and cycle length `lam` of the fixed function `walk_F`'s rho sequence are distributed as for a uniformly random mapping on `N = 2^256` elements, including the probability that `x0` lies directly on a cycle (`mu = 0`).
Under H1, the probability over `coins[32]` that `mu + lam <= 2^128` is `1 - prod_{k=0}^{2^128} (1 - k / 2^256) = 1 - exp(-0.5) = 0.393469`, and the probability that `mu = 0` with `lam <= 2^128` is at most `2^128 / 2^256 = 2^-128`.
Whenever `mu > 0` and `mu + lam <= 2^128`, Brent's power-of-2 tortoise update detects the cycle within `step <= 2 * 2^128 - 2 < L_DET` (`power <= 2^128`, fitting in `u192` with 63 bits headroom), advances `h` by `lam <= 2^128` steps, and recovers distinct `t != h` with `walk_F(t) == walk_F(h)` within `mu <= 2^128` lockstep iterations.
Therefore, over the algorithmic random coins `coins[32]` and under H1, the success probability is at least `0.393469 - 2^-128 > 0.39`. This is a purely analytic bound; no empirical scaling experiment is claimed.

## 5. Complete Exhibited Self-Contained Freestanding C Program (GCC `-Wall -Wextra -Werror` Clean)
```c
typedef unsigned long long u64;
typedef struct { u64 w[4]; } u256;
typedef struct { u64 lo, mid, hi; } u192;
static inline u64 rotl64(u64 x, int r) { return (x << r) | (x >> (64 - r)); }
static u256 walk_F(u256 y) {
  u64 A[25] = { y.w[0], y.w[1], y.w[2], y.w[3], 0, 0,0,0,0,0, y.w[0], y.w[1], y.w[2], y.w[3], 0, 0, 0x86ULL<<56, 0,0,0,0,0,0,0,0 };
  u64 B[25], C[5], D[5], T[25];
  /* Round 0 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  T[4]=B[4]^((~B[0])&B[1]);
  T[5]=B[5]^((~B[6])&B[7]);
  T[6]=B[6]^((~B[7])&B[8]);
  T[7]=B[7]^((~B[8])&B[9]);
  T[8]=B[8]^((~B[9])&B[5]);
  T[9]=B[9]^((~B[5])&B[6]);
  T[10]=B[10]^((~B[11])&B[12]);
  T[11]=B[11]^((~B[12])&B[13]);
  T[12]=B[12]^((~B[13])&B[14]);
  T[13]=B[13]^((~B[14])&B[10]);
  T[14]=B[14]^((~B[10])&B[11]);
  T[15]=B[15]^((~B[16])&B[17]);
  T[16]=B[16]^((~B[17])&B[18]);
  T[17]=B[17]^((~B[18])&B[19]);
  T[18]=B[18]^((~B[19])&B[15]);
  T[19]=B[19]^((~B[15])&B[16]);
  T[20]=B[20]^((~B[21])&B[22]);
  T[21]=B[21]^((~B[22])&B[23]);
  T[22]=B[22]^((~B[23])&B[24]);
  T[23]=B[23]^((~B[24])&B[20]);
  T[24]=B[24]^((~B[20])&B[21]);
  A[0]=T[0]^0x1ULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  A[4]=T[4];
  A[5]=T[5];
  A[6]=T[6];
  A[7]=T[7];
  A[8]=T[8];
  A[9]=T[9];
  A[10]=T[10];
  A[11]=T[11];
  A[12]=T[12];
  A[13]=T[13];
  A[14]=T[14];
  A[15]=T[15];
  A[16]=T[16];
  A[17]=T[17];
  A[18]=T[18];
  A[19]=T[19];
  A[20]=T[20];
  A[21]=T[21];
  A[22]=T[22];
  A[23]=T[23];
  A[24]=T[24];
  /* Round 1 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  T[4]=B[4]^((~B[0])&B[1]);
  T[5]=B[5]^((~B[6])&B[7]);
  T[6]=B[6]^((~B[7])&B[8]);
  T[7]=B[7]^((~B[8])&B[9]);
  T[8]=B[8]^((~B[9])&B[5]);
  T[9]=B[9]^((~B[5])&B[6]);
  T[10]=B[10]^((~B[11])&B[12]);
  T[11]=B[11]^((~B[12])&B[13]);
  T[12]=B[12]^((~B[13])&B[14]);
  T[13]=B[13]^((~B[14])&B[10]);
  T[14]=B[14]^((~B[10])&B[11]);
  T[15]=B[15]^((~B[16])&B[17]);
  T[16]=B[16]^((~B[17])&B[18]);
  T[17]=B[17]^((~B[18])&B[19]);
  T[18]=B[18]^((~B[19])&B[15]);
  T[19]=B[19]^((~B[15])&B[16]);
  T[20]=B[20]^((~B[21])&B[22]);
  T[21]=B[21]^((~B[22])&B[23]);
  T[22]=B[22]^((~B[23])&B[24]);
  T[23]=B[23]^((~B[24])&B[20]);
  T[24]=B[24]^((~B[20])&B[21]);
  A[0]=T[0]^0x8082ULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  A[4]=T[4];
  A[5]=T[5];
  A[6]=T[6];
  A[7]=T[7];
  A[8]=T[8];
  A[9]=T[9];
  A[10]=T[10];
  A[11]=T[11];
  A[12]=T[12];
  A[13]=T[13];
  A[14]=T[14];
  A[15]=T[15];
  A[16]=T[16];
  A[17]=T[17];
  A[18]=T[18];
  A[19]=T[19];
  A[20]=T[20];
  A[21]=T[21];
  A[22]=T[22];
  A[23]=T[23];
  A[24]=T[24];
  /* Round 2 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  T[4]=B[4]^((~B[0])&B[1]);
  T[5]=B[5]^((~B[6])&B[7]);
  T[6]=B[6]^((~B[7])&B[8]);
  T[7]=B[7]^((~B[8])&B[9]);
  T[8]=B[8]^((~B[9])&B[5]);
  T[9]=B[9]^((~B[5])&B[6]);
  T[10]=B[10]^((~B[11])&B[12]);
  T[11]=B[11]^((~B[12])&B[13]);
  T[12]=B[12]^((~B[13])&B[14]);
  T[13]=B[13]^((~B[14])&B[10]);
  T[14]=B[14]^((~B[10])&B[11]);
  T[15]=B[15]^((~B[16])&B[17]);
  T[16]=B[16]^((~B[17])&B[18]);
  T[17]=B[17]^((~B[18])&B[19]);
  T[18]=B[18]^((~B[19])&B[15]);
  T[19]=B[19]^((~B[15])&B[16]);
  T[20]=B[20]^((~B[21])&B[22]);
  T[21]=B[21]^((~B[22])&B[23]);
  T[22]=B[22]^((~B[23])&B[24]);
  T[23]=B[23]^((~B[24])&B[20]);
  T[24]=B[24]^((~B[20])&B[21]);
  A[0]=T[0]^0x800000000000808aULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  A[4]=T[4];
  A[5]=T[5];
  A[6]=T[6];
  A[7]=T[7];
  A[8]=T[8];
  A[9]=T[9];
  A[10]=T[10];
  A[11]=T[11];
  A[12]=T[12];
  A[13]=T[13];
  A[14]=T[14];
  A[15]=T[15];
  A[16]=T[16];
  A[17]=T[17];
  A[18]=T[18];
  A[19]=T[19];
  A[20]=T[20];
  A[21]=T[21];
  A[22]=T[22];
  A[23]=T[23];
  A[24]=T[24];
  /* Round 3 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  T[4]=B[4]^((~B[0])&B[1]);
  T[5]=B[5]^((~B[6])&B[7]);
  T[6]=B[6]^((~B[7])&B[8]);
  T[7]=B[7]^((~B[8])&B[9]);
  T[8]=B[8]^((~B[9])&B[5]);
  T[9]=B[9]^((~B[5])&B[6]);
  T[10]=B[10]^((~B[11])&B[12]);
  T[11]=B[11]^((~B[12])&B[13]);
  T[12]=B[12]^((~B[13])&B[14]);
  T[13]=B[13]^((~B[14])&B[10]);
  T[14]=B[14]^((~B[10])&B[11]);
  T[15]=B[15]^((~B[16])&B[17]);
  T[16]=B[16]^((~B[17])&B[18]);
  T[17]=B[17]^((~B[18])&B[19]);
  T[18]=B[18]^((~B[19])&B[15]);
  T[19]=B[19]^((~B[15])&B[16]);
  T[20]=B[20]^((~B[21])&B[22]);
  T[21]=B[21]^((~B[22])&B[23]);
  T[22]=B[22]^((~B[23])&B[24]);
  T[23]=B[23]^((~B[24])&B[20]);
  T[24]=B[24]^((~B[20])&B[21]);
  A[0]=T[0]^0x8000000080008000ULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  A[4]=T[4];
  A[5]=T[5];
  A[6]=T[6];
  A[7]=T[7];
  A[8]=T[8];
  A[9]=T[9];
  A[10]=T[10];
  A[11]=T[11];
  A[12]=T[12];
  A[13]=T[13];
  A[14]=T[14];
  A[15]=T[15];
  A[16]=T[16];
  A[17]=T[17];
  A[18]=T[18];
  A[19]=T[19];
  A[20]=T[20];
  A[21]=T[21];
  A[22]=T[22];
  A[23]=T[23];
  A[24]=T[24];
  /* Round 4 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  T[4]=B[4]^((~B[0])&B[1]);
  T[5]=B[5]^((~B[6])&B[7]);
  T[6]=B[6]^((~B[7])&B[8]);
  T[7]=B[7]^((~B[8])&B[9]);
  T[8]=B[8]^((~B[9])&B[5]);
  T[9]=B[9]^((~B[5])&B[6]);
  T[10]=B[10]^((~B[11])&B[12]);
  T[11]=B[11]^((~B[12])&B[13]);
  T[12]=B[12]^((~B[13])&B[14]);
  T[13]=B[13]^((~B[14])&B[10]);
  T[14]=B[14]^((~B[10])&B[11]);
  T[15]=B[15]^((~B[16])&B[17]);
  T[16]=B[16]^((~B[17])&B[18]);
  T[17]=B[17]^((~B[18])&B[19]);
  T[18]=B[18]^((~B[19])&B[15]);
  T[19]=B[19]^((~B[15])&B[16]);
  T[20]=B[20]^((~B[21])&B[22]);
  T[21]=B[21]^((~B[22])&B[23]);
  T[22]=B[22]^((~B[23])&B[24]);
  T[23]=B[23]^((~B[24])&B[20]);
  T[24]=B[24]^((~B[20])&B[21]);
  A[0]=T[0]^0x808bULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  A[4]=T[4];
  A[5]=T[5];
  A[6]=T[6];
  A[7]=T[7];
  A[8]=T[8];
  A[9]=T[9];
  A[10]=T[10];
  A[11]=T[11];
  A[12]=T[12];
  A[13]=T[13];
  A[14]=T[14];
  A[15]=T[15];
  A[16]=T[16];
  A[17]=T[17];
  A[18]=T[18];
  A[19]=T[19];
  A[20]=T[20];
  A[21]=T[21];
  A[22]=T[22];
  A[23]=T[23];
  A[24]=T[24];
  /* Round 5 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  T[4]=B[4]^((~B[0])&B[1]);
  T[5]=B[5]^((~B[6])&B[7]);
  T[6]=B[6]^((~B[7])&B[8]);
  T[7]=B[7]^((~B[8])&B[9]);
  T[8]=B[8]^((~B[9])&B[5]);
  T[9]=B[9]^((~B[5])&B[6]);
  T[10]=B[10]^((~B[11])&B[12]);
  T[11]=B[11]^((~B[12])&B[13]);
  T[12]=B[12]^((~B[13])&B[14]);
  T[13]=B[13]^((~B[14])&B[10]);
  T[14]=B[14]^((~B[10])&B[11]);
  T[15]=B[15]^((~B[16])&B[17]);
  T[16]=B[16]^((~B[17])&B[18]);
  T[17]=B[17]^((~B[18])&B[19]);
  T[18]=B[18]^((~B[19])&B[15]);
  T[19]=B[19]^((~B[15])&B[16]);
  T[20]=B[20]^((~B[21])&B[22]);
  T[21]=B[21]^((~B[22])&B[23]);
  T[22]=B[22]^((~B[23])&B[24]);
  T[23]=B[23]^((~B[24])&B[20]);
  T[24]=B[24]^((~B[20])&B[21]);
  A[0]=T[0]^0x80000001ULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  A[4]=T[4];
  A[5]=T[5];
  A[6]=T[6];
  A[7]=T[7];
  A[8]=T[8];
  A[9]=T[9];
  A[10]=T[10];
  A[11]=T[11];
  A[12]=T[12];
  A[13]=T[13];
  A[14]=T[14];
  A[15]=T[15];
  A[16]=T[16];
  A[17]=T[17];
  A[18]=T[18];
  A[19]=T[19];
  A[20]=T[20];
  A[21]=T[21];
  A[22]=T[22];
  A[23]=T[23];
  A[24]=T[24];
  /* Round 6 */
  C[0]=A[0]^A[5]^A[10]^A[15]^A[20];
  C[1]=A[1]^A[6]^A[11]^A[16]^A[21];
  C[2]=A[2]^A[7]^A[12]^A[17]^A[22];
  C[3]=A[3]^A[8]^A[13]^A[18]^A[23];
  C[4]=A[4]^A[9]^A[14]^A[19]^A[24];
  D[0]=C[4]^rotl64(C[1],1);
  D[1]=C[0]^rotl64(C[2],1);
  D[2]=C[1]^rotl64(C[3],1);
  D[3]=C[2]^rotl64(C[4],1);
  D[4]=C[3]^rotl64(C[0],1);
  B[0]=A[0]^D[0];
  B[16]=rotl64(A[5]^D[0],36);
  B[7]=rotl64(A[10]^D[0],3);
  B[23]=rotl64(A[15]^D[0],41);
  B[14]=rotl64(A[20]^D[0],18);
  B[10]=rotl64(A[1]^D[1],1);
  B[1]=rotl64(A[6]^D[1],44);
  B[17]=rotl64(A[11]^D[1],10);
  B[8]=rotl64(A[16]^D[1],45);
  B[24]=rotl64(A[21]^D[1],2);
  B[20]=rotl64(A[2]^D[2],62);
  B[11]=rotl64(A[7]^D[2],6);
  B[2]=rotl64(A[12]^D[2],43);
  B[18]=rotl64(A[17]^D[2],15);
  B[9]=rotl64(A[22]^D[2],61);
  B[5]=rotl64(A[3]^D[3],28);
  B[21]=rotl64(A[8]^D[3],55);
  B[12]=rotl64(A[13]^D[3],25);
  B[3]=rotl64(A[18]^D[3],21);
  B[19]=rotl64(A[23]^D[3],56);
  B[15]=rotl64(A[4]^D[4],27);
  B[6]=rotl64(A[9]^D[4],20);
  B[22]=rotl64(A[14]^D[4],39);
  B[13]=rotl64(A[19]^D[4],8);
  B[4]=rotl64(A[24]^D[4],14);
  T[0]=B[0]^((~B[1])&B[2]);
  T[1]=B[1]^((~B[2])&B[3]);
  T[2]=B[2]^((~B[3])&B[4]);
  T[3]=B[3]^((~B[4])&B[0]);
  A[0]=T[0]^0x8000000080008081ULL;
  A[1]=T[1];
  A[2]=T[2];
  A[3]=T[3];
  u256 out = {{ A[0], A[1], A[2], A[3] }};
  return out;
}
static inline void store_le64(unsigned char *dst, u64 v) {
  dst[0]=(unsigned char)(v&0xffULL); dst[1]=(unsigned char)((v>>8)&0xffULL);
  dst[2]=(unsigned char)((v>>16)&0xffULL); dst[3]=(unsigned char)((v>>24)&0xffULL);
  dst[4]=(unsigned char)((v>>32)&0xffULL); dst[5]=(unsigned char)((v>>40)&0xffULL);
  dst[6]=(unsigned char)((v>>48)&0xffULL); dst[7]=(unsigned char)((v>>56)&0xffULL);
}
static inline u64 load_le64(const unsigned char *src) {
  return ((u64)src[0]) | ((u64)src[1]<<8) | ((u64)src[2]<<16) | ((u64)src[3]<<24)
       | ((u64)src[4]<<32) | ((u64)src[5]<<40) | ((u64)src[6]<<48) | ((u64)src[7]<<56);
}
/* Pure wiring/constants: maps y in {0,1}^256 injectively to a 135-byte SHA3-256 message */
static void encode_msg135(u256 y, unsigned char msg[135]) {
  int i;
  for (i = 0; i < 135; i++) msg[i] = 0;
  store_le64(msg + 0,  y.w[0]); store_le64(msg + 8,  y.w[1]);
  store_le64(msg + 16, y.w[2]); store_le64(msg + 24, y.w[3]);
  store_le64(msg + 80, y.w[0]); store_le64(msg + 88, y.w[1]);
  store_le64(msg + 96, y.w[2]); store_le64(msg + 104, y.w[3]);
}
static inline int eq256(u256 a, u256 b) { return (a.w[0]==b.w[0]) & (a.w[1]==b.w[1]) & (a.w[2]==b.w[2]) & (a.w[3]==b.w[3]); }
static inline u192 inc192(u192 a) { a.lo += 1ULL; u64 c0 = (a.lo == 0ULL); a.mid += c0; u64 c1 = (c0 & (a.mid == 0ULL)); a.hi += c1; return a; }
static inline int lt192(u192 a, u192 b) { return (a.hi < b.hi) | ((a.hi == b.hi) & ((a.mid < b.mid) | ((a.mid == b.mid) & (a.lo < b.lo)))); }
static inline int eq192(u192 a, u192 b) { return (a.hi == b.hi) & (a.mid == b.mid) & (a.lo == b.lo); }
/* coins[32] is the 256-bit uniform random coin tape; outputs distinct 135-byte colliding messages */
int find_collision(const unsigned char coins[32], unsigned char msg_a[135], unsigned char msg_b[135]) {
  u256 x0 = {{ load_le64(coins+0), load_le64(coins+8), load_le64(coins+16), load_le64(coins+24) }};
  u192 L_DET = {0ULL, 0ULL, 2ULL}, L_LOCK = {0ULL, 0ULL, 1ULL};
  u256 t = x0, h = walk_F(x0);
  u192 power = {1,0,0}, lam = {1,0,0}, step = {1,0,0};
  int found = 0;
  while (lt192(step, L_DET)) {
    if (eq256(t, h)) { found = 1; break; }
    if (eq192(power, lam)) { t = h; power.hi = (power.hi<<1)|(power.mid>>63); power.mid = (power.mid<<1)|(power.lo>>63); power.lo <<= 1; lam.lo=0; lam.mid=0; lam.hi=0; }
    h = walk_F(h); lam = inc192(lam); step = inc192(step);
  }
  if (!found) return 0;
  t = x0; h = x0; u192 adv = {0,0,0};
  while (lt192(adv, lam) & lt192(adv, L_LOCK)) { h = walk_F(h); adv = inc192(adv); }
  u192 lock = {0,0,0};
  while (lt192(lock, L_LOCK)) {
    u256 nt = walk_F(t), nh = walk_F(h);
    if (eq256(nt, nh)) {
      if (!eq256(t, h)) {
        /* Emit distinct 135-byte messages and verify with 2 target compressions */
        encode_msg135(t, msg_a);
        encode_msg135(h, msg_b);
        return eq256(walk_F(t), walk_F(h));
      }
      return 0;
    }
    t = nt; h = nh; lock = inc192(lock);
  }
  return 0;
}
```
