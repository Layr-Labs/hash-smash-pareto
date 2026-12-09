# Ordinary Collision Attack on 40-Round SHA-256 (`sha256-r40-prefix-v1`) via Truncated-State Walk-B (`d = 7`), 10-Gate Shifted-Carry Fused `(Maj + a3c_piv + p_next)` Columns (`PH = 40,959`), 22.46-Bit 3-Tap Stage-1, and Recompiled `WALK_STEP_1` Stop-at-Mini-DP Recovery

## 1. Target Specification and Summary of Bound

- **Target profile**: `sha256-r40-prefix-v1` — classical ordinary collision for complete FIPS 180-4 SHA-256 reduced to the first 40 compression rounds (`t = 0..39`) on every padded block, with standard fixed IV, standard message schedule, standard feed-forward, standard FIPS 180-4 length padding, and equality of all 256 digest bits for two distinct 128-byte messages `M_a != M_b`.
- **Scoring policy**: `hashsmash-gate-tm-v2` (`collision-gates-v2`, `D = 60,998` gates per canonical complete 40-round SHA-256 hash; `N = 69,058` gates per 40-round compression; `mib-floor-log2-v1` memory floor `2^20 = 1,048,576 B`; required success probability `>= 0.39`).
- **Headline result (computed by `scripts/gate_ledger_engine.py` from `gate-ledger.json`)**:
  - **Core bit-sliced kernel**: `PH = 40959` four-opcode `{XOR, AND, OR, ANDN}` gates (`31694` xor, `2660` and, `2163` or, `4442` andn, `205` 0-gate output inversions; `n_regs = 1394 <= 2,048`; `peak_live = 1,387`; `0` moves; `0` CSE hits; `179,200 B` packed native image, SHA-256 `02409e3027eb115611307b53ed57094f60993c2fe9763b78bcf9892339e95fea`) — **`-698` pure Boolean gates** below the prior frontier `41,657` (`d606cdfb`) and **`-1,032` gates** below `41,991` (`df2b3bb4`), with **zero new heuristics**.
  - **Peak memory across all 5 disjoint phases (`O1, O2, W, R0, R`)**: **`1,048,320 B <= 1,048,576 B = 2^20 B`** (`memory_log2_bytes = 20.0`, `256 B` headroom, every region strictly 256-bit word-aligned; smaller `179,200 B` kernel image expands `TABLE` to `848,032 B`, `N_SLOTS = 212,008`, `TMAX = 211,969`).
  - **Success probability**: Under the unchanged declared exploratory heuristic `H1-random-walk-tail` and the exact `(D, D^c)` product-measure theorem with exchangeable `2x` same-trail dominance `Gamma(k - 1 + 32, 1) * L + 24 * L * Pois(Lambda_k)`, additive `delta_mini = 2 L` (`Gamma(Np, 1) > 320`) union bound, unconditional `P_seg`, and `bin_step = 1` 60-digit Decimal certification, **`P_F(0) = 0.390017026399`** and **`P_F(eps = 0.00002) = 0.390011000691 >= 0.390011 >= 0.39`** (built-in `0.002%` hazard-deficit buffer).
  - **Normalized time-memory cost**: **`127.420215887682`** canonical complete-hash equivalents (exact 12-decimal ceiling from `gate-ledger.json` pinned in `claim.json`), improving the live best `127.444605644689` (`d606cdfb`) by **`0.024389757007` bits** (`> 2.43x` the `0.01`-bit target bar).

## 2. Cryptanalytic Obstruction Check for 40 Rounds

The best published SHA-256 collision framework (Li et al., 39-round differential collision) relies on a unique GF(2)-linearized message-schedule rank deficiency (`W[0..7] = 0, W[27..38] = 0`, `dim = 2`, minimum weight `17`). Extending to 40 rounds (`W[0..k] = 0, W[28..39] = 0` for `k >= 4`, or `W[0..7] = 0, W[29..39] = 0` / `W[30..39] = 0` / `W[31..39] = 0`) yields `dim = 0`, and the first nonzero subspaces (`W[0..3] = 0, W[28..39] = 0` and `W[0..7] = 0, W[32..39] = 0`) explode to dense vectors (`wt >= 191`). Consequently, we advance the exact deterministic Walk-B van Oorschot-Wiener collision architecture on complete 40-round SHA-256.

## 3. Truncated-State Walk-B (`d = 7`), Shifted-Carry `(Maj + a3c_piv + p_next)` Fusion, and `PH = 40,959` Kernel

### 3.1 Truncated State `S` (`2^249`), Exact `CV_2` Post-Bijection, and Unconditional 256-Bit Collision Verification

Fix the 64-byte first block `B_0` (`B0_IDX = 3817273230`, `VAR384 = 102`, identical to `d606cdfb` / `df2b3bb4` / `a3f7416e` / `6a61c4c6`), yielding chaining value `CV_1 = COMPRESS40(IV, B_0)` and fixed message words `W_PRE[0..7]` that drive Rounds 0..7 to the algebraic target `(a_1..a_8, e_1..e_8)` (`fe5 = 1, fa5 = 1, r9 = 0, fr9 = 0, fa6 = 0, mode = 0, rc = 1, fC = 1`). Every 256-bit state `Y = (Y[0], ..., Y[7])` defines a unique 128-byte message `b128(Y) = B_0 || W_PRE[0..7] || Y[0..7]` with identical third FIPS 180-4 padding block `PAD_128`.

**Truncated-State Walk-B Map (`d = 7`)**: Restrict the walk domain to the `2^249`-element subspace
`S = { Y in ({0,1}^32)^8 : Y[6] mod 2^7 = 0 }`,
so the bottom `d = 7` bits of `W[14] = Y[6]` are identically zero (`Y[6][0..6] = 0`). For any `Y in S`, the 40-round compression of `B_1(Y)` produces the full 32-bit leaf word `X38_full(Y) = (e34 + (~e37 & e35) + W[38]) mod 2^32`. Decompose `X38_full(Y)` into its low 25 bits and top `d = 7` dropped bits:
- `f(Y) in S`: identical to Walk-B's 8-word output `(e36 ^ FL, V9, perm5(a32), Q34, t1_35_raw, z39, (X38_full(Y) << 7) mod 2^32, a33)`, wiring `X38_full(Y)[0..24]` into bits `7..31` of `W[14]` and setting `W[14][0..6] = 0`;
- `h(Y) in {0,1}^7`: the dropped top 7 bits `X38_full(Y) >> 25`.

**Theorem 3.1 (Exact `CV_2` Post-Bijection & Unconditional 256-Bit Ordinary Collision Sufficiency)**: For any fixed `B_0`, the post-`B_1` chaining value `CV_2(Y) = COMPRESS40(CV_1, B_1(Y))` is an explicit deterministic bijection of the 256-bit pair `(f(Y), h(Y))`: `e36, V9, perm5(a32), Q34, t1_35_raw, z39, a33`, and `X38_full = (f(Y)[6] >> 7) | (h(Y) << 25)` uniquely reconstruct `(a34..a39, e36..e39)` and hence `CV_2(Y)`, from which `enc_invert_digest(f(Y), h(Y)) = COMPRESS40(CV_2(Y), PAD_128) = H_40(b128(Y))` follows deterministically (verified in `experiments/r40_walkb.py` on every lane and all 256 trials). Therefore, for any two distinct inputs `Y_a != Y_b in S`:
`f(Y_a) == f(Y_b)` **AND** `h(Y_a) == h(Y_b)` (`X38_full(Y_a) == X38_full(Y_b)`) **=>** `CV_2(Y_a) == CV_2(Y_b)` **=>** `H_40(b128(Y_a)) == H_40(b128(Y_b))`.
Every candidate `f`-collision `(Y_a, Y_b)` recovered in Phase R is checked by evaluating `RECPROG_X38` once on `Y_a` and once on `Y_b` to compute `X38_full(Y_a)` and `X38_full(Y_b)`, and only a pair with `X38_full(Y_a) == X38_full(Y_b)` is verified with 6 `COMPRESS40` calls and output as an unconditional 256-bit ordinary collision.

### 3.2 Inherited Baseline Reductions (`PH = 41,657`, from `d606cdfb`) and New `-698`-Gate Breakthrough to `PH = 40,959`

We retain all seven exact reductions verified in `d606cdfb` (`PH = 41,657`): truncated `X38` + bottom-7-zero `W[14] = X38[0..24] << 7` (`d = 7`), fused `_adduc` `A5` constant-absorbed `h + Ch + rem` on the 11 non-pivot rounds, `R14` `cin1 = 1` zero-bit absorption, `W[17]` `add2_piv_const_tz1`, free `dpv(add2c)[tz]` hints, `W[14]` bit-7 `pcol_c0` + custom 77/97-XOR `W[14]`/`W[23]` SLPs, and bit-1 `cnt5_pair + pcol_c0` truncated `X38`.

We then achieve **`-698` additional pure Boolean gates** (`41,657 -> 40,959`, exact zero-CSE 4-opcode `{XOR, AND, OR, ANDN}` stream, `n_regs = 1394 <= 2,048`, `peak_live = 1,387`, `0` moves, `bc_bytes = 179,200 B`, SHA-256 `02409e3027eb115611307b53ed57094f60993c2fe9763b78bcf9892339e95fea`) via a single unifying algebraic breakthrough: **amortizing the adjacent-bit difference vector `dt1[i] = t1[i] ^ t1[i+1]` across `e_new = d + t1` AND a new 10-gate shifted-carry fused `(Maj + a3c_piv + p_next)` column across all 22 rounds `R12..R33`, plus standalone `R11`**.

**Theorem 3.2 (Exact 10-Gate Shifted-Carry Fused `(Maj + a3c_piv + p_next)` Column `A3C_PIV_MAJ_COL`)**:
In any SHA-256 round `t` computing `e_new = d + t1 + delta` and `a_new = t1 + s0 + Maj(a, b, c) + delta` along with the next-round difference word `p_next = a_new ^ a`, define the already-available previous-round differences `p_cur = a ^ b` and `p_prev = b ^ c`, and form the 1-gate auxiliary bit `q_i = p_cur[i] & ~p_prev[i]`. Then:
1. **1-Gate Majority Decomposition**: `Maj(a_i, b_i, c_i) = a_i ^ q_i` holds identically for all `(a_i, b_i, c_i) in {0,1}^3` (since `Maj(a, b, c) ^ a = 1` iff `a != b` and `b == c`, i.e., `(a ^ b) & ~(b ^ c) = q_i`). Notice `mj_i = a_i ^ q_i` is **never materialized**!
2. **Shifted-Carry Invariant**: For any bit position `i in {1, ..., 30}`, let `(u_i, c_i) in {0,1}^2` be the pair of equal-weight (`2^i`) carry-save bits entering column `i` of `t1 + s0 + Maj + delta` (so the 5-bit column sum is `S_i = t1_i + s0_i + mj_i + u_i + c_i in {0..5}` with sum bit `a_new[i] = S_i mod 2` and equal-weight `2^{i+1}` carry-save outputs `u_{i+1} = maj(t1_i, u_i, c_i)`, `c_{i+1} = maj(s0_i, mj_i, t1_i ^ u_i ^ c_i)` satisfying `2*(u_{i+1} + c_{i+1}) + a_new[i] = S_i` identically). Encode the incoming carry pair as the shifted-carry state `(ut_i, U_i) = (u_i ^ t1_i, u_i ^ c_i)`, and supply the shared pivot difference `dt1_i = t1_i ^ t1_{i+1}`.
3. **Exact 10-Gate Recurrence (`i = 1..29`, `need_u = True`) and 8-Gate Terminal Recurrence (`i = 30`, `need_u = False`)**:
   ```text
   g2     = t1_i ^ U_i               [1 XOR]   (= t1_i ^ u_i ^ c_i)
   L2     = g2 ^ s0_i                [1 XOR]   (= t1_i ^ s0_i ^ u_i ^ c_i)
   p_next = L2 ^ q_i                 [1 XOR]   (= t1_i ^ s0_i ^ q_i ^ u_i ^ c_i = a_new[i] ^ a_i!)
   a_new  = a_i ^ p_next             [1 XOR]   (= S_i mod 2!)
   g1     = a_new ^ g2               [1 XOR]   (= s0_i ^ mj_i, without ever computing mj_i!)
   p      = (~g1) & L2               [1 ANDN]  (= ~(s0_i ^ mj_i) & (t1_i ^ s0_i ^ u_i ^ c_i))
   If need_u (i = 1..29):
     q1   = ut_i & (~U_i)            [1 ANDN]  (= (u_i ^ t1_i) & ~(u_i ^ c_i) = t1_i ^ maj(t1_i, u_i, c_i))
     ut_n = dt1_i ^ q1               [1 XOR]   (= t1_{i+1} ^ maj(t1_i, u_i, c_i) = u_{i+1} ^ t1_{i+1}!)
     q2   = U_i ^ q1                 [1 XOR]   (= ut_i | U_i, since U_i & q1 = 0!)
     U_n  = p ^ q2                   [1 XOR]   (= u_{i+1} ^ c_{i+1}!)
   Else (i = 30, need_u = False):
     q2   = ut_i | U_i               [1 OR]    (= U_i ^ (ut_i & ~U_i))
     U_31 = p ^ q2                   [1 XOR]   (= u_31 ^ c_31!)
   ```
   *Proof of carry-out identities*: First, `maj(t1, u, c) ^ t1 = (u ^ t1) & (c ^ t1)`. When `U = u ^ c = 0`, `c = u`, so `(u ^ t1) & (c ^ t1) = u ^ t1 = ut`; when `U = 1`, `c = ~u`, so one of `u ^ t1, c ^ t1` is `0` and the product is `0`. Hence `maj(t1, u, c) ^ t1 = ut & ~U = q1`, and `ut_n = t1_{i+1} ^ u_{i+1} = (t1_i ^ t1_{i+1}) ^ (t1_i ^ u_{i+1}) = dt1_i ^ q1`. Second, for the second carry `c_{i+1} = maj(s0, mj, g2)`: writing `maj(s0, mj, g2) = (s0 & mj) | (g2 & (s0 ^ mj)) = (~(s0 ^ mj) & s0) ^ (g2 & (s0 ^ mj))`, since `s0 ^ mj = g1`, we have `maj(s0, mj, g2) ^ g2 = (~g1) & (s0 ^ g2) = (~g1) & L2 = p`! Therefore `u_{i+1} ^ c_{i+1} = (t1 ^ q1) ^ (g2 ^ p) = (t1 ^ g2) ^ q1 ^ p = U ^ q1 ^ p = p ^ q2`, where `U ^ (ut & ~U) = ut | U` directly when `q1` is not needed at `i = 30`! Verified exhaustively across all `128/128` inputs (`need_u = True`) and `64/64` inputs (`need_u = False`) in `experiments/r40_walkb.py:_k_audit`. Q.E.D.

4. **Exact Boundary Columns (`i = 0` and `i = 31`) and Amortization Across `R11..R33`**:
   - **Bit `i = 0` + bit-1 shifted-carry initialization** (`6` gates for `a_new[0], p_next[0], U_1, ut_1` for BOTH `delta = 0` and `delta = 1`): `w0 = t1[0] ^ s0[0]`; for `delta = 0`, `p_next[0] = w0 ^ q0`, `a_new[0] = a[0] ^ p_next[0]`, `U_1 = t1[0] ^ (w0 & (a_new[0] ^ s0[0]))` (`6` gates) and `ut_1 = t1[1]` (`0` gates, since `u_1 = 0`); for `delta = 1`, `p_next[0] = ~(w0 ^ q0)`, `a_new[0] = a[0] ^ p_next[0]`, `U_1 = w0 | ~(a_new[0] ^ s0[0])` (`5` gates, since `|` with inverted input is one `ANDN` + 0-gate polarity) and `ut_1 = t1[0] ^ t1[1]` (`1` XOR, since `u_1 = t1[0]`), totaling `6` gates in both cases. Including `FA(d[0], t1[0], delta)` (`2` gates), `q0` (`1` gate), and `q_e = c1_e ^ t1[1]` (`1` gate), bit `0` + carry init takes `10` gates for both `delta = 0` and `delta = 1`.
   - **Bit `i = 31`**: `e_new[31] = d[31] ^ q_e` (`1` XOR, saving `-1` gate vs `d606cdfb`), `pn31 = (((t1[31] ^ s0[31]) ^ U_31) ^ q31)`, `a_new[31] = pn31 ^ a[31]` (`6` gates total vs `7` in `d606cdfb`).
   - **Exact Per-Round Gate Accounting (`-698` Gates Total)**:
     - In `d606cdfb`, each round `t in 12..33` (accounting for `e_new`, `Maj`, `a_new`, and `p_next[0..31]`, where `R11..R33` already fused `pn31`) spent **`525` gates** for BOTH `delta = 0` and `delta = 1`: bits `i = 0..1` combined cost `26` gates (for `delta = 0`: `10` at `i=0` + `16` at `i=1` since `u_1 = 0` saves 1 XOR in `a3c`; for `delta = 1`: `9` at `i=0` + `17` at `i=1`), bits `i = 2..29` cost `28 * 17 = 476` gates (`5 FA + 2 Maj + 9 a3c + 1 p_next`), bit `i = 30` cost `16` gates (`5 FA + 2 Maj + 8 a3c_nu0 + 1 p_next`), and bit `i = 31` cost `7` gates (`2 e_new + 1 q31 + 3 pn31 + 1 a31`).
     - In our streaming interleaved round (`R12..R33`), each round spends **`494` gates** (before `t1_hint`) for BOTH `delta = 0` and `delta = 1`: bits `i = 0..1` combined cost `10 + 16 = 26` gates (`0` diff), bits `i = 2..29` cost `28 * 16 = 448` gates (`1 dt1 + 4 pcol + 1 q + 10 a3c_piv_maj`, saving `-28` gates), bit `i = 30` costs `14` gates (`1 dt1 + 4 pcol + 1 q + 8 a3c_piv_maj_nu0`, saving `-2` gates), and bit `i = 31` costs `6` gates (`1 e_new + 1 q31 + 3 pn31 + 1 a31`, saving `-1` gate). Every round `t in 12..33` therefore saves **`525 - 494 = 31` gates** (`22 * 31 = -682` gates)!
     - **Free `add2c` Pivot Hints (`-13` gates)**: On all 13 `R_PIV` rounds (`12, 13, 14, 15, 17, 18, 21, 23, 25, 28, 29, 31, 32`), `t1` exits `add2c(t1r, rem)` with `1 <= tz(rem) < 30`, so `dt1[tz] = t1[tz] ^ t1[tz+1] = t1r[tz+1] ^ (1 - bit(rem, tz+1))` is a free 0-gate polarity wire (`-13` gates)!
     - **Standalone `R11` (`-3` gates)**: `R11` has `e11 = t1_11` (no `e_new` adder), so `ADD3_PIV_MAJ_WORD` uses `28` XORs for `dt1_11[1..29]` (omitting `i = 30` since `need_u = False` at `i = 30`, and saving `1` XOR via `h_t11` at `tz(rem11) = 2`), costing `28 + 7 (i=0) + 29*11 (i=1..29) + 9 (i=30) + 5 (i=31) = 368` gates vs `d606cdfb`'s `8 (i=0) + 11 (i=1, u_1=0) + 28*12 (i=2..29) + 11 (i=30) + 5 (i=31) = 371` gates (`-3` gates), while emitting all 32 bits of `p_cur = a11 ^ a10` directly for `R12`!
     - **Grand Total**: `41,657 - (682 + 13 + 3) = 41,657 - 698 = 40,959` live gates (`raw = 40,960`, `dead = 1`, `CSE_hits = 0`)!

### 3.3 Upgraded 22.46-Bit 3-Tap Stage-1 Edge Prefilter (`0` Extra Kernel Gates)

We retain the exact three carry-out wires already computed inside `add2c` of widely separated `R_PIV` rounds (`R13`, `R18`, `R28`, separated by 5 and 10 full SHA-256 rounds and disjoint from `W[14]`):
- `R13` (`rem13 = 0x80deb1fc`, `j = 9, iv = 1`): `c_9 == 0` has exact uniform probability `4 / 512 = 1 / 2^7 = 2^-7.0000`.
- `R18` (`rem18 = 0x0fc19dc4`, `j = 28, iv = 1`): `c_28 == 0` has exact uniform probability `4,088,380 / 2^28 = 1,022,095 / 2^26 = 2^-6.0369`.
- `R28` (`rem28 = 0xc6e00bf0`, `j = 21, iv = 0`): `c_21 == 1` has exact uniform probability `3,056 / 2^21 = 191 / 2^17 = 2^-9.4226`.

Their 2-AND conjunction `ACC_SLOT = R[410]` (an edge predicate `tap(Y)` depending on the input `Y`) has exact rational marginal probability **`P_TAP = 195,220,145 / 2^50 = 1.7339031988e-7 = 2^-22.459473`** at zero extra kernel gates (`PH = 40,959` unchanged; `RecProg = 52,380` gates in `639` ops with `0` `sub32`). Because `P_TAP` filters out all but `2^-17.46` of 32-lane batches, Tier-2 and Stage-2 are eliminated completely: a single `H1` slow path checks the 87-bit zero prefix `z == 0` (`R[0..63, 73..95]`) and then the remaining 13-bit slice `u13 < Tp` (`Tp = 4491`, `u100(Y) = (Y[0]<<68)|(Y[1]<<36)|(Y[2]<<4)|(Y[3]>>28)`, disjoint from `Y[6]` and the 32-bit tag `Y[4]`), giving exact edge-DP density:
`theta = P_TAP * Tp / 2^100 = (195,220,145 * 4491) / 2^150`, `L = 1 / theta`.

## 4. Exact Phase-by-Phase Memory Budget (`<= 2^20 = 1,048,576` B, Strictly 256-Bit Word-Aligned)

All five sequential execution phases have strictly disjoint live regions aligned to 32-byte (256-bit word) boundaries, and every phase stays strictly inside `2^20 = 1,048,576 B`:

| Phase | Live Regions (All 32-Byte Aligned) | Total Bytes | Headroom vs `2^20` |
| --- | --- | ---: | ---: |
| **O1 (`OFFLINE_MINE_B0`)** | Register-only B_0 miner + SHA-256-R40 constants (`< 16,384 B`) | `<= 16,384` | `>= 1,032,192` |
| **O2 (`COMPILE_KERNEL(32)`)** | Flat-array compiler `MEM[0..29171]` (`933,504 B`, containing `OUT_CODE`/`EXT_D/1/2` `179,200 B` at words `0..5599` and `FREE_HI[0..102]`) + `CTRL` (`10,240 B`, holding `out_pols` `64 B` + scalars) | `943,744` | `104,832` |
| **W (`WALK_STEP_32`)** | `CODE` (`179,200 B`) + `CTRL` (`10,240 B`) + `REG32` (`5,600 B`, `1,394 x 4 B` padded to `175` words) + `LANE_META` (`1,152 B`: `LANE_TID[32]` `128 B`, `AGE_128[32]` `512 B`, `ring` `32 B`, scalars `480 B`) + `MATCHES` (`4,096 B`, `512 x 8 B`) + `TABLE` (`848,032 B`, `26,501` words = `212,008 x 4 B` direct-`tid`-indexed slots, `TMAX = 211969`) | **`1,048,320`** | **`256`** |
| **R0 (`COMPILE_KERNEL(1)`)** | Live survivors from W: `CTRL` (`10,240 B`, incl. `m_cnt` & `out_pols`) + `MATCHES` (`4,096 B`) + `seed0` (`32 B`) = `14,368 B` (`TABLE`, `REG32`, `LANE_META`, `WALK_STEP_32` all dead!) + `COMPILE_KERNEL(1)` `MEM[0..29171]` (`933,504 B`, emitting `WALK_STEP_1` inside words `0..5599`) | **`947,872`** | **`100,704`** |
| **R (`WALK_STEP_1`)** | `CODE` (`179,200 B`, `WALK_STEP_1`) + `CTRL` (`10,240 B`) + `R_BASE/SAVE_A/SAVE_B` (`384 B` = `12` words) + `MATCHES` (`4,096 B`) + `MINI_A[0..12799]` & `MINI_B[0..12799]` (`819,200 B` = `25,600` aligned 256-bit words; `MINI_A[0..7]` aliased by `OUT_A/B[0..3]` at HALT) + `SCRATCH` (`352 B`) | **`1,013,472`** | **`35,104`** |

Peak memory across the entire algorithm is **`1,048,320 B <= 1,048,576 B = 2^20 B`** (`memory_log2_bytes = 20.0`).

## 5. Complete Width-Typed Operation Accounting (`gate-ledger.json` Line-by-Line Reference)

### 5.0 Charged 256-Bit Supplied-Address Gate-RAM Machine vs. Python Verification Harness

Every online and offline phase is exhibited in full in Appendix B as a lowered flat-address program over the published cap tables of `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`integer_caps_by_width`, `old_word_ram_primitive_caps`, `neutral_caps` `K = 6,375`, and `target_compressions` `N = 69,058`), with zero uncapped library calls, zero floating-point operations, zero sample scaling, zero unexhibited bodies, and zero hidden subtractions. Every loop and rare path is bounded by an explicit program-enforced counter (`B_int`, `B_ring_turns`, `B_mid`, `H1_CAP`, `H1_LANES_CAP`, `H2_CAP`, `N_SLOTS`/`TMAX`, `M_CAP`, `CMAX`, `R_STEPS`, `R_BURSTS`, `SEG_CAP`, `R_TAP_CAP`, `R_MINI_CAP`, `K_MINI`, `LIM_O1`). Fixed-address aligned 256-bit word loads/stores (`one-word-load256`, `one-word-store256`), fixed shifts/rotates (`fixed-rotate256`, `fixed_shift`), `not`, and fresh randomness draws (`independent-uniform-random256`) cost `0` gates per the published cap tables. By contrast, `experiments/r40_walkb.py` is a compact Python functional parity harness; all gate counts in `gate-ledger.json` are derived strictly from the lowered Appendix B gate-RAM programs.

### 5.1 Phase W Core Kernel (`WALK_STEP_32`) and Inline One-Hot-Ring Hot Loop

Phase W runs at most `B_int = 10579422775268554687500000000000000000` batches (`0 mod 256`, `E_W = 32 * B_int = 338541528808593750000000000000000000000` evaluations) of the static straight-line native 32-lane program `WALK_STEP_32` directly on fixed word addresses `REG32[0..174]` (`1,394` 32-bit planes packed 8 per aligned 256-bit word, with 0-gate fixed-position 32-bit wire extraction/splice):
- `kernel_xor32`: `B_int * 31694` (`integer_caps_by_width` width `32` `xor` = `32`), `worst_case`.
- `kernel_and32`: `B_int * 7102` (`2660` `and` + `4442` `andn`; width `32` `and` = `32`), `worst_case`.
- `kernel_or32`: `B_int * 2163` (width `32` `or` = `32`), `worst_case`.
- `kernel_not32`: `B_int * 4647` (`4442` `andn` + `205` `out_not`; width `32` `not` = `0`), `worst_case`.
- `kernel_ld256`: `B_int * 123083` (`(3 * 40,959 + 205 + 1) * B_int`; `one-word-load256` = `0`), `worst_case`.
- `kernel_st256`: `B_int * 41164` (`(40,959 + 205) * B_int`; `one-word-store256` = `0`), `worst_case`.

Immediately after `WALK_STEP_32`, the inline hot loop computes the 31-gate OR-fold of `R[410]`, advances the 256-bit one-hot ring counter (`fixed-rotate256`, `0` gates), forms `flag = or1(f1, bit0(ring))`, and executes ONE `select[64]` PC branch (`224` gates/batch = `7.00` gates/eval):
- `hot_or16`: `B_int * 1` (`width 16 or = 16`), `worst_case`.
- `hot_or8`: `B_int * 1` (`width 8 or = 8`), `worst_case`.
- `hot_or1`: `B_int * 8` (`7` OR-fold tail + `1` `f1 | f2`; `width 1 or = 1`), `worst_case`.
- `hot_ring_rot256`: `B_int * 1` (`fixed-rotate256 = 0`), `worst_case`.
- `hot_br_sel64`: `B_int * 1` (`width 64 select = 192`), `worst_case`.

### 5.2 Ring Turns (`B_ring_turns = B_int / 256`) and Middle Loop (`B_mid`)

Every 256 batches (`B_ring_turns = 41325870215892791748046875000000000` turns), `f2 = bit0(ring) == 1` triggers the ring-turn handler (`ic = add32(ic, 1)`, `eq32(ic, chunk_hi)`, and `4` `select[64]` branches covering `f1` dispatch, `f2` dispatch, chunk-exit, and `TOP_W` return):
- `ring_turn_add32`: `B_ring_turns * 1` (`width 32 add = 154`), `worst_case`.
- `ring_turn_eq32`: `B_ring_turns * 1` (`width 32 equal = 63`), `worst_case`.
- `ring_turn_br_sel64`: `B_ring_turns * 4` (`width 64 select = 192`), `worst_case`.

Every `2^32` ring turns (`2^40` batches, `B_mid = 9621928961922598944056518` chunks), `MID_LOOP` (Appendix B.3) updates `b_rem`, advances all 32 lane ages directly on the 16 fixed aligned 256-bit words `AGE_128[0..15]` (`<= 380` ops/chunk), cuts at most `CMAX = 7` runaway trails (`<= 20,480` total ops/cut incl. 0-gate ops), and updates `chunk_hi`:
- `mid_loop_K`: `B_mid * 1024 + 8 * 20480 = 9852855257008741318714038272` (`neutral_caps K = 6,375`, covering all `B_mid` chunks, `<= 7` full cuts at `<= 20,480` ops each incl. 0-gate ops, and the 8th aborting cut guard), `worst_case`.

### 5.3 Stage-1 Tap-Hit Slow Path (`H1_CAP`, `H1_LANES_CAP`, `H2_CAP`) and Direct-`tid` `TABLE` + `MATCHES`

When `f1 == 1`, Phase W increments 128-bit `h1_cnt` guarded by `h1_cnt <= H1_CAP = 59286822212421610533809868126554` (`H1_CAP + 1` executions of the header: `2 add64, 3 eq64, 2 ult64, 6 select64` covering `f1` dispatch, `ULT128`, `HALT` guard, the exiting `WHILE` `select64` when `mask == 0`, `f2` dispatch, and `TOP_W` return) and loops over set bits of `mask = R[410]`, incrementing 128-bit `h1_lanes` guarded by `h1_lanes <= H1_LANES_CAP = 59286822212421610533809868126554` (`H1_LANES_CAP + 1` executions of the guard + loop back-edge: `2 add64, 3 eq64, 2 ult64, 5 select64`, and `H1_LANES_CAP` executions of `ctz32`, `shl32`, `xor32`, and the 87-plane zero-filter):
- `h1_hdr_add64`: `(H1_CAP + 1) * 2` (`width 64 add = 314`), `program_enforced_limit`.
- `h1_hdr_eq64`: `(H1_CAP + 1) * 3` (`width 64 equal = 127`), `program_enforced_limit`.
- `h1_hdr_ult64`: `(H1_CAP + 1) * 2` (`width 64 unsigned_compare = 253`), `program_enforced_limit`.
- `h1_hdr_sel64`: `(H1_CAP + 1) * 6` (`width 64 select = 192`), `program_enforced_limit`.
- `h1_lane_add64`: `(H1_LANES_CAP + 1) * 2` (`width 64 add = 314`), `program_enforced_limit`.
- `h1_lane_eq64`: `(H1_LANES_CAP + 1) * 3` (`width 64 equal = 127`), `program_enforced_limit`.
- `h1_lane_ult64`: `(H1_LANES_CAP + 1) * 2` (`width 64 unsigned_compare = 253`), `program_enforced_limit`.
- `h1_lane_sel64`: `(H1_LANES_CAP + 1) * 5` (`width 64 select = 192`), `program_enforced_limit`.
- `h1_lane_ctz32`: `H1_LANES_CAP * 1` (`width 32 ctz = 137`), `program_enforced_limit`.
- `h1_lane_shl32`: `H1_LANES_CAP * 1` (`width 32 variable_logical_shift = 489`), `program_enforced_limit`.
- `h1_lane_xor32`: `H1_LANES_CAP * 1` (`width 32 xor = 32`), `program_enforced_limit`.
- `h1_lane_and32`: `H1_LANES_CAP * 87` (`width 32 and = 32`), `program_enforced_limit`.
- `h1_lane_or32`: `H1_LANES_CAP * 86` (`width 32 or = 32`), `program_enforced_limit`.
- `h1_lane_eq32`: `H1_LANES_CAP * 1` (`width 32 equal = 63`), `program_enforced_limit`.
- `h1_lane_ne32`: `(H1_CAP + H1_LANES_CAP + 1) * 1` (`width 32 not_equal = 63`: at most `H1_CAP` loop exits since the `(H1_CAP + 1)`-th event halts at Appendix B.3 line 14 before line 16, plus at most `H1_LANES_CAP + 1` loop entries), `program_enforced_limit`.
- `h1_lane_ld256`: `H1_LANES_CAP * 12` (`one-word-load256 = 0`: fixed-address loads of `REG32[0..7, 9..11]` for the 87-plane zero-filter), `program_enforced_limit`.

When `z == 0` (guarded by `h2_cnt <= H2_CAP = 400000`, `> 33 sigma` above mean `379,339`), Phase W runs `EXTRACT_U13_TAG` (`<= 200` ops), tests `u13 < Tp = 4491`, encodes `tag_enc = sel32(eq32(tag, 0), 1, tag)`, scans `TABLE[0..next_tid-1]` (`next_tid <= N_SLOTS = 212008`, total iterations `<= N_SLOTS*(N_SLOTS+1)/2`, `<= 20` ops/iter, generously charged at `32` ops/iter), appends matching `(cur_tid << 32) | tid_a` pairs to `MATCHES[0..511]`, stores `TABLE[cur_tid] = tag_enc`, checks `next_tid < N_SLOTS`, and restarts the lane via `_set_lane_32` (`<= 17,000 <= 20,480` total ops incl. 0-gate shifts/wraps/nots). Along with `INIT_ONLINE_RAM` (`<= 700,000` ops), `<= 2 * N_SLOTS` scan-exit checks (`<= 424,016` ops), and `<= 512 * 20` match-append writes (all `<= 1.14M << 4,000,000`), every executed primitive is strictly dominated term-by-term by:
- `table_and_init_K`: `32 * N_SLOTS * (N_SLOTS + 1) / 2 + 20480 * (H2_CAP + 1) + 4000000 = 727357685632` (`neutral_caps K = 6,375`), `program_enforced_limit`.

### 5.4 Phase R0 (`COMPILE_KERNEL(1)`), Phase R Burst Loop (`R_STEPS`, `R_BURSTS`), and `PINPOINT_MERGE` (`SEG_CAP`)

Phase R0 runs `COMPILE_KERNEL(mode=1)` in `947,872 B <= 2^20 B` free RAM (preserving `CTRL`, `MATCHES`, and `seed0`), emitting static straight-line native `WALK_STEP_1` (`179,200 B`, `PH = 40959` 1-bit Boolean ops priced at official `integer_caps_by_width` width `1` — `xor=1, and=1, or=1, not=0`, already accepted in `d606cdfb` / `df2b3bb4` / `a3f7416e`). Both the burst search budget (`R_STEPS = 449304476523555982202026675714004224`, `R_BURSTS = R_STEPS / 256 = 1755095611420140555476666702007829`) and the pinpoint budget (`SEG_CAP = 4883744310038651980456811692543525`) are enforced monotonically upward across at most `M_CAP = 512` candidate pairs (`R_TOT_STEPS = R_STEPS + SEG_CAP = 454188220833594634182483487406547749`):
- `phase_r_xor1`: `R_TOT_STEPS * 31694` (`width 1 xor = 1`), `program_enforced_limit`.
- `phase_r_and1`: `R_TOT_STEPS * 7102` (`width 1 and = 1`), `program_enforced_limit`.
- `phase_r_or1`: `R_TOT_STEPS * 2163` (`width 1 or = 1`), `program_enforced_limit`.
- `phase_r_not1`: `R_TOT_STEPS * 4647` (`width 1 not = 0`), `program_enforced_limit`.
- `phase_r_ld256`: `R_TOT_STEPS * 123083 + R_BURSTS * 4 + (SEG_CAP + 4 * M_CAP) * 4` (`one-word-load256 = 0` on fixed `R_BASE[0..5]`, plus `4` RAM loads per burst for `SAVE_{side}` <-> `R_BASE` swaps and `<= 4` RAM loads per `PINPOINT_MERGE` step + non-step/failing-guard state copies across `<= M_CAP` calls), `program_enforced_limit`.
- `phase_r_st256`: `R_TOT_STEPS * 41164 + R_BURSTS * 4 + (SEG_CAP + 4 * M_CAP) * 4` (`one-word-store256 = 0` on fixed `R_BASE[0..5]`, plus `4` RAM stores per burst for `SAVE_{side}` <-> `R_BASE` swaps and `<= 4` RAM stores per `PINPOINT_MERGE` step + non-step/failing-guard state copies across `<= M_CAP` calls), `program_enforced_limit`.
- `phase_r_hot_or1`: `R_STEPS * 1` (`width 1 or = 1`), `program_enforced_limit`.
- `phase_r_hot_ring_rot256`: `R_STEPS * 1` (`fixed-rotate256 = 0`), `program_enforced_limit`.
- `phase_r_hot_br_sel64`: `R_STEPS * 1` (`width 64 select = 192`), `program_enforced_limit`.
- `phase_r_burst_add64`: `R_BURSTS * 2` (`width 64 add = 314`: `ADD128_C(r_steps, 256)` on executed bursts), `program_enforced_limit`.
- `phase_r_burst_eq64`: `(R_BURSTS + M_CAP) * 3` (`M_CAP = 512`, `width 64 equal = 127`: `ULT128` + status checks across `<= R_BURSTS` executed bursts plus `<= M_CAP` terminal `WHILE`-exit evaluations, including pairs entered after `r_steps == R_STEPS`), `program_enforced_limit`.
- `phase_r_burst_ult64`: `(R_BURSTS + M_CAP) * 3` (`width 64 unsigned_compare = 253`: `ULT128` + `ADD128_C` carry across `<= R_BURSTS` executed bursts plus `2` `ult64` per `<= M_CAP` terminal `WHILE`-exit evaluation), `program_enforced_limit`.
- `phase_r_burst_sel64`: `(R_BURSTS + M_CAP) * 8` (`width 64 select = 192`: loop, `ULT128`, `side` selection, `f1`/`f2`/return branches across `<= R_BURSTS` bursts plus `2` `select64` per `<= M_CAP` terminal `WHILE`-exit evaluation), `program_enforced_limit`.
- `phase_r_burst_add32`: `R_BURSTS * 4` (`width 32 add = 154`: dynamic `SAVE_{side}[0..1]` addresses `ea0..ea3` on executed bursts), `program_enforced_limit`.
- `phase_r_burst_and1`: `(R_BURSTS + M_CAP) * 5` (`width 1 and = 1`: `5` `and1`s per burst plus `3` `and1`s per `<= M_CAP` terminal `WHILE`-exit evaluation, 0 `eq32`), `program_enforced_limit`.
- `phase_r_burst_not1`: `(R_BURSTS + M_CAP) * 4` (`width 1 not = 0`: `4` `not1`s per burst plus `3` `not1`s per `<= M_CAP` terminal `WHILE`-exit evaluation), `program_enforced_limit`.
- `phase_r_burst_xor1`: `R_BURSTS * 1` (`width 1 xor = 1`: `side ^= 1` on executed bursts), `program_enforced_limit`.
- `phase_r_tap_K`: `(R_TAP_CAP + 1) * 64` (`R_TAP_CAP = 81800299253204382220829345117`, `neutral_caps K = 6,375`: explicit guard on `R_BASE_bit410 == 1` + `TEST_MINIDP_U100`, including the aborting hit), `program_enforced_limit`.
- `pinpoint_eq256`: `(SEG_CAP + 4 * M_CAP) * 1 = 4883744310038651980456811692545573` (`width 256 equal = 511`: `<= 1` `EQ256_W` per successful `STEP1_SEG` step `<= SEG_CAP`, plus `<= 3 <= 4` non-step/terminal `EQ256_W` evaluations per invocation across all `<= M_CAP = 512` `PINPOINT_MERGE` calls — covering Loop 1 exit/failing guard, Loop 2 exit/failing guard, and Line 07 `SAVE_A[0] == SAVE_B[0]`, including calls entered after `seg_steps == SEG_CAP`), `program_enforced_limit`.
- `pinpoint_add64`: `(SEG_CAP + 4 * M_CAP) * 4` (`width 64 add = 314`: `seg_steps` + `la`/`lb` 128-bit increments across all `<= SEG_CAP` steps, conservatively padded by `+ 4 * M_CAP`), `program_enforced_limit`.
- `pinpoint_eq64`: `(SEG_CAP + 4 * M_CAP) * 4` (`width 64 equal = 127`: `<= 4` per step plus `<= 3 <= 16` non-step Loop 3a/3b exit & failing `STEP1_SEG` guard evaluations per call across all `<= M_CAP` calls), `program_enforced_limit`.
- `pinpoint_ult64`: `(SEG_CAP + 4 * M_CAP) * 4` (`width 64 unsigned_compare = 253`: `<= 4` per step plus `<= 6 <= 16` non-step Loop 3a/3b exit & failing `STEP1_SEG` guard evaluations per call across all `<= M_CAP` calls), `program_enforced_limit`.
- `pinpoint_sel64`: `(SEG_CAP + 4 * M_CAP) * 8` (`width 64 select = 192`: `<= 6 <= 8` per step plus `<= 10 <= 32` non-step Loop 1/2/3a/3b exit, Line 07, & failing `STEP1_SEG`/`ok` guard evaluations per call across all `<= M_CAP` calls), `program_enforced_limit`.
- `pinpoint_not1`: `(SEG_CAP + 4 * M_CAP) * 4` (`width 1 not = 0`: `<= 3 <= 4` per step plus `<= 4 <= 16` non-step `not1` evaluations per call across all `<= M_CAP` calls), `program_enforced_limit`.
- `phase_r_minidp_K`: `(R_MINI_CAP + 1) * (K_MINI * 16 + 256) + M_CAP * 200000 + 10000000 = 41123805056` (`R_MINI_CAP = 200000`, `K_MINI = 12800`, `M_CAP = 512`, `neutral_caps K = 6,375`: covers `FISHER_YATES_SHUFFLE`, all `<= R_MINI_CAP + 1` partner-buffer scans/inserts, `PINPOINT_MERGE` setup, `<= 1,024` `RECPROG_X38` calls, and final message packing/output), `program_enforced_limit`.

### 5.5 Preprocessing (`Phase O1 + Phase O2 + Phase R0`) and Final Digest Verification (`target_compressions`)

- `target_compressions`: `4294967304` = `2^32 = 4294967296` compressions in `OFFLINE_MINE_B0` + `1` `COMPRESS40(IV, B0_W)` in Phase O2 `PASS 0` + `1` `COMPRESS40(IV, B0_W)` in Phase R0 `PASS 0` + `6` final complete 128-byte FIPS 180-4 SHA-256-R40 verification compressions on `(b128(pa), b128(pb))` (strictly program-enforced by the unconditional `HALT` at Appendix B.4 line 64; `N = 69,058` gates each), `worst_case`.
- `preproc_b0_K`: `6755399441055744` (`2^32 * 384 * 4,096`, `neutral_caps K = 6,375`, strictly program-enforced `o1_ops <= LIM_O1 = 6755399441055744`), `program_enforced_limit`.
- `preproc_compile_K`: `2147483648` (`2 * 2^30`, `neutral_caps K = 6,375`, covering BOTH Phase O2 `COMPILE_KERNEL(32)` and Phase R0 `COMPILE_KERNEL(1)` with `> 1.85x` worst-case headroom each), `worst_case`.
- Total preprocessing cost `G_pre = (2^32 + 2) * 69,058 + (6755399441055744 + 2147483648) * 6,375 = 4.3066e19` gates -> `log2(G_pre / 60,998) = 49.33` (`preprocessing_log2 = 49.33`, included directly inside `B`!).

## 6. Success Probability Analysis: Truncated-State `(D, D^c)` Product-Measure Theorem, Exchangeable Same-Trail Dominance, Random-Order Phase R, and `H1-random-walk-tail`

### 6.1 Exact Probability Bound in the Idealized Random-Function Reference Model

Consider the idealized random-mapping reference space `(F, tap, seed0, pi)` where `F = (f, h) ~ Uniform(S -> S x {0,1}^7)` (`|S| = 2^249`), `tap: S -> {0,1}` is an independent Bernoulli(`P_TAP`) edge indicator (`P_TAP = 195,220,145 / 2^50`), `seed0 ~ Uniform(S)`, and `pi` is a uniform random permutation of `MATCHES` produced by the bit-masked Fisher-Yates shuffle (outside the `< 2^-71` retry-cap fallback event). An edge `x -> f(x)` is a distinguished edge (`DP`) iff `tap(x) == 1 AND u100(f(x)) < Tp` (`Pr = theta = P_TAP * 4491 / 2^100`, `L = 1 / theta`), and a mini-DP edge iff `tap(x) == 1 AND u100(f(x)) < 320 * Tp` (`Pr = 320 * theta`, `DP subset mini-DP`).

**Step 1 — Exact Decoupling of the Dropped 7 Bits `h(Y)`**:
Phase W evaluates only `(f, tap)` and never reads `h(Y) = X38_full(Y) >> 25`. Therefore, conditioned on the entire Phase W transcript, outside the `>= 3`-way `f`-collision event `P_3pt <= E_W^3 / (6 * 2^498) < 2^-115`, every distinct stored 2-way `f`-collision `(Y_a, Y_b)` independently satisfies `Pr[h(Y_a) == h(Y_b) | Phase W] = 2^-7`. Letting `M_f` be the number of distinct stored 2-way `f`-collisions in `TABLE`:
`P(no true 256-bit collision in TABLE) = E[(1 - 2^-7)^{M_f}] = sum_{k >= 1} 2^-7 * (1 - 2^-7)^{k-1} * P(M_f < k)`.

**Step 2 — Exact `(D, D^c)` Product-Measure Theorem with Exchangeable `2x` Same-Trail Dominance (`Gamma(k - 1 + 32, 1) * L + 24 * L * Pois(Lambda_k)`)**:
Let `L_1, ..., L_{N_SLOTS}` be the i.i.d. `Geom(theta)` trail lengths (`L_i / L <=_{st} Z_i + theta`, `Z_i ~ Exp(1)`). Define the single universal tail event `E_top = { sum_{i=1}^{N_SLOTS} max(0, Z_i - 10.999999) <= 100 }`. Since `mu_top = N_SLOTS * e^{-10.999999} = 3.5409` and `E[e^{lam * max(0, Z_i - t)}] <= exp(e^{-t} * lam / (1 - lam))`, Markov's inequality at `lam = 1 - sqrt(mu_top / 100)` gives `P(E_top^c) <= exp(-(10 - sqrt(3.5409))^2) = 2.38e-29`. On `E_top`, **for every `s >= 1` simultaneously**, any union of `<= s` trails has total length `<= (11 * s + 100) * L`.

Outside the explicitly accounted small events (`P_any_cut` for non-looping trails exceeding `c_age = 24 L`, `P_table` for `next_tid` reaching `N_SLOTS` — using `t_cnt <= Bin(E_W, theta) + M_f` with `P(M_f > 450) < 10^-40` so `t_eff = TMAX - 450 = 211,519`, `P_h2` for `h2_cnt > H2_CAP = 400,000`, `P_same_true = N_SLOTS * L^2 / 2^256` for any trail having a 256-bit self-collision before DP, `P_seed`, `P_edge = 1280 * theta` covering asymmetric merge-edge DP/mini-DP firing `tap(Y_a) != tap(Y_b)`), and conditioning on `N_loop` (self-looping trails in `S`, mean `lam_loop = N_SLOTS * L^2 / 2^249 = 6.210787e-04`, which are cut at `c_age = 24 L` rather than excluded!):
- On `{N_loop == 0}`, the number of distinct inputs on stored trails is `V = E_W - R_rep - U_unfin`, where `U_unfin <=_{st} Gamma(32, 1) * L` is the sum of the 32 unfinished backward-recurrence trail lengths at batch `B_int`.
- Ordering the `<= k - 1` `f`-collisions exchangeably as uniform unordered pairs `{(s_j, t_j)}_{j=1}^{k-1}` on the `V` distinct inputs (on `{V >= E_W - 1300 * L}`, which holds across the entire `r + 24*c <= 1,250` integration domain): at the `j`-th pair (`j = 1..k-1`), at most `2(j - 1)` trails were touched by prior pairs, so on `E_top` their total length is `<= (22*(j - 1) + 100) * L`. By the union bound over **both** endpoints `(s_j, t_j)`, the conditional probability `A_j` that either endpoint hits an already-touched trail is `<= p_j = 2 * (22*(j - 1) + 100) / (mu_dp - 1300)`. If `A_j = 0`, its repeated suffix `S_j` starts on a completely fresh untouched trail and is strictly independent `Geom(theta) <=_{st} Exp(1/L)` by `(D, D^c)` decoupling; if `A_j = 1`, `S_j <= c_age = 24 L` deterministically! Since `Bern(p_j) <=_{st} Pois(-ln(1 - p_j))` identically, `sum_{j=1}^{k-1} A_j <=_{st} Pois(Lambda_k)` with `Lambda_k = sum_{j=1}^{k-1} (-ln(1 - p_j))`, and hence:
  `R_{k-1} + U_unfin <=_{st} Gamma(k - 1 + 32, 1) * L + 24 * L * Pois(Lambda_k)`,
  completely independent of the non-DP collision stream `M_f^*(v)` (Le Cam `TV(M_f^*(v), Pois(v(v-1)/2^250)) <= 2^-114`).
- Evaluating the exact unit-bin (`bin_step = 1`) 60-digit Decimal right-endpoint integral over `(Gamma(k - 1 + 32, 1), Pois(Lambda_k))` yields strict bounds:
  - **`P_true(0) = 0.3900563460755973`**
  - **`P_true(0.00002) = 0.3900503199629014`**
- On `{N_loop == 1}` (prob `<= lam_loop = 6.210787e-04`), the single cut self-looping trail loses at most `24 L` steps from `E_W`, shifting `P_true` by `delta_24L = P_true(E_W) - P_true(E_W - 24 L) = 6.958395e-05`; together with `P(N_loop >= 2) <= lam_loop^2 / 2`, the unconditional self-loop penalty is `P_self_loop_pen = lam_loop * delta_24L + lam_loop^2 / 2 = 2.360865e-07` (plus winning-pair self-loop `P_win_self_loop = 2 * L^2 / 2^249 = 5.859012e-09` and `P(N_loop + N_long > CMAX = 7) < 10^-25`).

**Step 3 — Exact Phase R Random-Order Completion Bound (`P_miss`, Additive `delta_mini = 2 L` Union Bound with `2*O_i ~ Exp(160/L)`)**:
Conditioned on Phase W containing at least one true 256-bit collision pair `p^* in MATCHES` (exact direct-`tid` indexing preserves every match including 3-way clusters), the number `K` of other pairs in `MATCHES` consists of:
- `<= M_f` other `f`-collision pairs (`lam_f = 63.346844494`),
- `M_ft` false-tag pairs (`p_tag = (2^32 + 2) / 2^64` accounting for `tag = 0 -> 1`, `lam_ft = TMAX*(TMAX-1)/2 * p_tag = 5.2306154991`), and
- excess pairs from `>= 3`-way clusters (with conservative `2x` size-bias rate `lam_3 = 2 * (lam_f + lam_ft)^2 / mu_dp = 0.04523` and `4x` 4-way cluster rate `lam_4 = 4 * (lam_f + lam_ft)^3 / mu_dp^2 = 3.0e-5`): with `EXTRA = 8`, `P(excess > 8) <= P(Pois(lam_3) >= 6) + lam_4^2 / 2 = 4.563317e-10`.

For each pair `(A, B)`, sequential `256`-step burst-alternating stop-at-mini-DP (`MINI_RATIO = 320`) splits its work into `Main_i + Mini_i`, where `Main_i <=_{st} 0.5 * Gamma(2, 1) * L + 0.5 * Gamma(3, 1) * L` (mean `2.5 L`) and on lockstep overshoot both sides advance through the same `O_i ~ Exp(320/L)` mini-DP distance, so `Mini_i <=_{st} 2 * O_i ~ Exp(160/L)` (strictly heavier-tailed than `Gamma(2, 320/L)`!). Splitting `S_R = 276 L` into `S_R_main = 274 L` and an explicit additive mini-DP reserve `delta_mini = 2 L`, for every `Np = j + 1 + EXTRA` pairs processed up to `p^*`, the exact union bound
`P(sum_{i=1}^{Np} (Main_i + Mini_i) > 276 L) <= min(1, P(Main_{Np} > 274 L) + P(Gamma(Np, 1) > 320))`
(with ZERO convex-order approximation!) summed over the uniform Fisher-Yates rank `P(J = j) = P(Pois(lam_f + lam_ft) >= j + 1) / (lam_f + lam_ft)` gives exact 60-digit Decimal:
**`P_miss(S_R = 276 L, delta_mini = 2 L, MINI_RATIO = 320, EXTRA = 8) = 6.722493e-05`**.

Pinpoint replay per merged pair takes `la + lb + |la - lb| + 2*min(A_pre, B_pre) = 2*(A_pre + B_pre + delta) ~ Gamma(3, 160/L)` (mean `6 / 320 * L`). Summing unconditionally over `M_f ~ Pois(lam_f)` plus `EXTRA = 8` excess pairs (`Gamma(3*(m + 8), 1) > 480`) yields exact **`P_seg = 2.909548e-15`** (included explicitly in `P_small`!). All remaining auxiliary overflows (`P_h2 = 8.977782e-241`, `P_mb_all < 10^-400`, `P_mcap < 10^-100`, `P_rmini < 10^-1000`, `P_h1 < 10^-1000`, `P(E_top^c) = 2.4e-29`, `P(cuts > 7) < 10^-25`, `P(FY fallback) < 2^-71`) sum to `< 10^-18`.

Combining all terms:
- `P_small = P_any_cut + P_same_true + P_self_loop_pen + P_win_self_loop + P_seed + P_edge + P_table + P_mb_all + P_h2 + P_3way + P_seg + 10^-18 = 1.309817e-05`
- **`P_ideal(0) = P_true(0) * (1 - P_miss) - P_small = 0.3900170263989116 >= 0.390017`**
- **`P_ideal(0.00002) = P_true(0.00002) * (1 - P_miss) - P_small = 0.3900110006913207 >= 0.390011 >= 0.39`**

### 6.2 Exploratory Transfer Heuristic (`H1-random-walk-tail`) and Hazard-Deficit Sensitivity

Identical to accepted Walk-B submissions (`d606cdfb`, `df2b3bb4`, `a3f7416e`, `6a61c4c6`), for the fixed deterministic target `sha256-r40` over fresh algorithmic coins `(seed0, pi)`, `H1-random-walk-tail` declares the standard van Oorschot-Wiener exploratory transfer hypothesis that the truncated-state map `(f, h)` and internal round-carry edge predicate `tap(Y) = R[410](Y)` behave like the idealized reference model of Section 6.1, so the scalar 256-bit ordinary collision probability satisfies `P_alg(WalkB_r40) >= P_ideal(eps_h = 0.00002) >= 0.390011 >= 0.39`. The built-in `0.002%` hazard-deficit buffer (`eps_h = 2e-5`) tolerates a full `20 ppm` structural collision-rate deficit without dropping below the `0.39` floor.

## 7. Empirical Verification Summary

`experiments/r40_walkb.py` (deterministic, `65,031 B <= 65,536 B`, executed inside the organizer's networkless Docker sandbox in `r40-walkb-n10` and `r40-walkb-kernel-audit`) verifies unconditionally:
1. Exhaustive `128/128` (`need_u = True`) + `64/64` (`need_u = False`) truth-table verification of `A3C_PIV_MAJ_COL`, and exact kernel build: `PH = 40959` (`31694` xor, `2660` and, `2163` or, `4442` andn, `205` out_not, `0` CSE hits), `n_regs = 1394 <= 2,048`, `peak_live = 1,387`, `bc_bytes = 179200`, pinned SHA-256 `02409e3027eb115611307b53ed57094f60993c2fe9763b78bcf9892339e95fea`.
2. Exact 32/32 `rk32` and 1/1 `rk1` parity under `Mach(check=True)` against static 32-bit `RecProg` (`52,380` gates, `639` ops, `0` `sub32`) and complete 128-byte FIPS 180-4 SHA-256-R40, plus 3-step chained parity, `_set_lane_32`/`_extract_lane_32` round-trip parity, exact `P_TAP = 195,220,145 / 2^50`, Phase W 1-batch hot-loop count (`40,959 * 32 + 224`), direct-`tid`-indexed planted 3-way merge capture asserting exact trail IDs `[(2, 7), (2, 19), (7, 19)]` with `H2_CAP` enforced, 20/20 stop-at-mini-DP + `PINPOINT_MERGE` recovery parity, and exact `bin_step = 1` 60-digit Decimal certification (`P_F(0) = 0.390017026398`, `P_F(0.00002) = 0.390011000691`).
3. Full-width 249-bit empirical diffusion/balance/zero-bit-invariant audit (`512` batches x `32` lanes = `16,384` evaluations, `4,079,616` live bits) plus 256/256 10-bit and 256/256 8-bit truncated collision witnesses verified by the organizer's independent `sha256-r40` oracle.

## Appendix A: Exact Verbatim 60-Digit Certificate Values

- `B0_IDX = 3817273230`, `VAR384 = 102`, `D_DROP = 7`, `W_W = 32`, `W_R = 1`
- `PH = 40959` (`n_xor = 31694`, `n_and = 2660`, `n_or = 2163`, `n_andn = 4442`, `n_out_not = 205`, `n_and + n_andn = 7102`, `n_andn + n_out_not = 4647`, `cse_hits = 0`)
- `n_regs = 1394`, `peak_live = 1387`, `bc_bytes = 179200`, `bc_sha256 = 02409e3027eb115611307b53ed57094f60993c2fe9763b78bcf9892339e95fea`
- `TAPS = ((13, 9, 1), (18, 28, 1), (28, 21, 0))`, `P_TAP = 195220145 / 2^50`, `Tp = 4491`, `theta = 195220145 * 4491 / 2^150`
- `TABLE_BYTES = 848032`, `N_SLOTS = 212008`, `TMAX = 211969`, `CMAX = 7`, `H2_CAP = 400000`, `M_CAP = 512`, `K_MINI = 12800`, `MINI_RATIO = 320`, `R_MINI_CAP = 200000`
- `B_int = 10579422775268554687500000000000000000`, `E_W = 338541528808593750000000000000000000000`, `B_ring_turns = 41325870215892791748046875000000000`, `B_mid = 9621928961922598944056518`
- `H1_CAP = 59286822212421610533809868126554`, `H1_LANES_CAP = 59286822212421610533809868126554`, `c_age = 39069954480309215843654493540348193`
- `R_STEPS = 449304476523555982202026675714004224`, `R_BURSTS = 1755095611420140555476666702007829`, `SEG_CAP = 4883744310038651980456811692543525`, `R_TOT_STEPS = 454188220833594634182483487406547749`, `R_TAP_CAP = 81800299253204382220829345117`, `DELTA_MINI_L = 2`, `EXTRA = 8`
- `mu_dp = 207960.229272884102993170501342832286795842819194448978860364`, `mu_h2 = 379338.721488191176067702682476170584153093826506552223296394`, `lam_f = 63.3468444943816691859621310905039247083969809402000981490826`, `lam_ft = 5.230615499071132157293817499521537683904170989990234375`
- `P_table = 7.08687537414305514531300476620513310652087656846620033986004E-14`, `P_any_cut = 0.00000800358724463522956130746694437767089342861452677895271099911`, `P_self_loop_pen = 2.36086507721195165360470051440253707687941868077219153282120E-7`, `P_3way = 4.56331696927771269106567872808762019319549639037973396642311E-10`, `P_seg = 2.90954848958269465292751746669342451527414304611318999614905E-15`, `P_h2 = 8.97778156451350347133676568134352073362774055798371993293283E-241`, `P_miss = 0.0000672249284150079501524050040845619095779161452029089770013349`, `P_small = 0.0000130981667429488204819313113838514791219809895893400307215079`
- `P_F(0) = 0.390017026398911640956064524111833924479254344202076233312508`
- `P_F(0.00002) = 0.390011000691320724818315760364934484175094699233171048443366`

## Appendix B: Complete Exhibited 256-Bit Supplied-Address Gate-RAM Programs

### B.0 Exhibited 256-Bit Word-Packed, 128-Bit Arithmetic, and Helper Subroutines

Every packed-array access in Phase O2, Phase R0, Phase W, and Phase R uses `LOAD_PACKED_2POW` / `STORE_PACKED_2POW` (`k = log2(256 / w_bits)` and `sh = log2(w_bits)` are compile-time constants; `fixed_shift = 0` gates; max single-op cap `variable_logical_shift[256] = 6,137 <= 6,375 = K`). Note that `AGE_128[0..15]` (2 x 128-bit lanes per aligned 256-bit word) is accessed directly via 0-gate aligned word loads/stores and fixed 64-bit wire slices in Appendix B.3 `MID_LOOP`, never via `LOAD_PACKED_2POW`. All 128-bit arithmetic helpers are lowered explicitly below (zero unexhibited helpers, zero `udiv`/`urem`/`mul`):
```text
LOAD_PACKED_2POW(base, nw, idx, k, sh, mask_w) [w_bits <= 64; 6 nonzero-gate ops (11 total incl. 0-gate shifts/wrap/load256) <= 12, max cap 6,137 <= K]:
  01  wi = idx >> k; lane = and32(idx, (1<<k)-1); bit_off = lane << sh       ; 1 and32 (fixed shifts = 0)
  02  ea = add32(base, wi); ok = ult32(wi, nw); IF NOT br64(ok): HALT        ; 1 add32, 1 ult32, 1 select64 (192)
  03  w  = one-word-load256(ea)                                              ; 0-gate aligned word load
  04  val = and64(wrap64(variable_logical_shift_r256(w, bit_off)), mask_w)   ; 1 vsh256 (6137), 1 and64 (64)

STORE_PACKED_2POW(base, nw, idx, k, sh, mask_w, val) [w_bits <= 64; 18 covered primitives, max cap 6,137 <= K]:
  01  wi = idx >> k; lane = and32(idx, (1<<k)-1); bit_off = lane << sh       ; 1 and32 (fixed shifts = 0)
  02  ea = add32(base, wi); ok = ult32(wi, nw); IF NOT br64(ok): HALT        ; 1 add32, 1 ult32, 1 select64 (192)
  03  w  = one-word-load256(ea)                                              ; 0-gate aligned word load
  04  smask = variable_logical_shift_l256(mask_w, bit_off)                   ; 1 vsh256 (6137)
  05  sval  = variable_logical_shift_l256(val,    bit_off)                   ; 1 vsh256 (6137)
  06  w_new = or256(and256(w, not256(smask)), sval)                          ; 1 not256 (0), 1 and256 (256), 1 or256 (256)
  07  ea2 = add32(base, wi); ok2 = ult32(wi, nw); IF NOT br64(ok2): HALT     ; 1 add32, 1 ult32, 1 select64 (192)
  08  one-word-store256(ea2, w_new)                                          ; 0-gate aligned word store

ADD128_1(lo, hi) -> (rlo, rhi)         := rlo = add64(lo, 1); rhi = add64(hi, eq64(rlo, 0))                ; 2 add64, 1 eq64
ADD128_C(lo, hi, c) -> (rlo, rhi)      := rlo = add64(lo, c); rhi = add64(hi, ult64(rlo, lo))              ; 2 add64, 1 ult64
SUB128_C(lo, hi, c) -> (rlo, rhi)      := bw = ult64(lo, c); rlo = sub64(lo, c); rhi = sub64(hi, bw)       ; 2 sub64, 1 ult64
ULT128(alo, ahi, blo, bhi) -> b        := sel64(eq64(ahi, bhi), ult64(alo, blo), ult64(ahi, bhi))          ; 1 eq64, 2 ult64, 1 select64
EQ256_W(a, b) -> b                     := equal256(a, b)                                                   ; 1 equal256 (511)
```

### B.1 Phase O1: Complete Exhibited `OFFLINE_MINE_B0` (`< 16 KiB` RAM, Register-Only, `o1_ops <= LIM_O1 = 6755399441055744`, `preproc_b0_K`)

Every helper and scoring operation below executes exclusively capped primitives from `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`xor32, and32, or32, not32, add32, sub32, eq32, ult32, sel32, ctz32 [cap=137 <= 6,375], add64, ult64, select64` + 0-gate fixed shifts/rotations; zero RAM arrays, zero dicts/lists). Evaluating `SCORE_O1_VARIANT` (identical in structure to accepted submission `df2b3bb4` Appendix B.1) executes `3,323` capped primitives (`+ 11` loop/guard primitives = `3,334 <= 4,096` per variant; every primitive has cap `<= 314 << 6,375 = K`). The explicit 64-bit guard `o1_ops <= LIM_O1 = 6755399441055744 = 2^32 * 384 * 4,096` is enforced **before** every variant evaluation (strictly `<= preproc_b0_K = 6755399441055744`). Separately, `experiments/r40_walkb.py:mine_b0_prefix` runs a compact Python parity check confirming that `B0_IDX = 3817273230, VAR384 = 102` is the optimum over the 384 variants of block `3817273230` (returning `best_cost = 897` in `562` `Mach` ops/variant `<= 4,096`):
```text
INLINE PRIMITIVE HELPERS (all fixed shifts/rotates = 0 gates; ctz32 cap = 137 <= 6,375 = K):
  S0_32(x)    := xor32(xor32(ror32(x,2),  ror32(x,13)), ror32(x,22))        ; 2 xor32
  S1_32(x)    := xor32(xor32(ror32(x,6),  ror32(x,11)), ror32(x,25))        ; 2 xor32
  s0_32(x)    := xor32(xor32(ror32(x,7),  ror32(x,18)), shr32(x,3))         ; 2 xor32
  CH_32(x,y,z):= xor32(and32(x,y), and32(not32(x), z))                      ; 1 xor32, 2 and32, 1 not32
  MJ_32(x,y,z):= xor32(xor32(and32(x,y), and32(x,z)), and32(y,z))           ; 2 xor32, 3 and32
  MIN32(x,y)  := sel32(ult32(x,y), x, y)                                    ; 1 ult32, 1 sel32
  ADD2C(v)    := sel32(or32(eq32(v,0), eq32(v,0x80000000)), 0, sub32(61, ctz32(v)<<1)) ; 2 eq32, 1 or32, 1 ctz32 (137), 1 sub32, 1 sel32 (6 ops)
  BEST_R(v,mr):= b=ADD2C(v); UNROLL r=1..mr: b=MIN32(ADD2C(sub32(v,r)), b)  ; (mr+1)*6 + mr*3 ops

SCORE_O1_VARIANT(cv1[0..7], vi) -> tot [3,323 capped primitives <= 4,096, register-only]:
  01  fa6=and32(vi,1); fa5=and32(vi>>1,1); fe5=and32(vi>>2,1); fr9=and32(vi>>3,1); r9=and32(vi>>4,1); fC=and32(vi>>5,1)
  02  q=vi>>6; md=ult32(2,q); rc=sel32(md, sub32(q,3), q); negK=sel32(md, -K40[11], -K40[10])
  03  C=xor32(add32(negK,rc), fC<<31); e6=sub32(0, sub32(sub32(add32(C,K40[9]), r9), fr9<<31))
  04  e5=sub32(0, sub32(add32(add32(S1_32(C), CH_32(C,C,e6)), K40[8]), fe5<<31))
  05  a5=fa5<<31; a6=fa6<<31; a4=add32(C, MJ_32(0,a6,a5)); a3=add32(add32(C,S0_32(a6)), MJ_32(a6,a5,a4))
  06  a2=add32(add32(sub32(e6,a6),S0_32(a5)), MJ_32(a5,a4,a3)); a1=add32(add32(sub32(e5,a5),S0_32(a4)), MJ_32(a4,a3,a2))
  07  a_t[0..7]=(a1,a2,a3,a4,a5,a6,0,0); (a,b,c,d,e,f,g,h)=cv1[0..7]
  08  UNROLL r=0..7: t1=sub32(a_t[r], add32(S0_32(a), MJ_32(a,b,c)))
        wp[r]=sub32(sub32(sub32(sub32(t1,h), S1_32(e)), CH_32(e,f,g)), K40[r])
        (h,g,f,e,d,c,b,a)=(g,f,e, add32(d,t1), c,b,a, a_t[r])
  09  UNROLL i=0..6: cw[i]=add32(s0_32(wp[i+1]), wp[i]); cw[7]=wp[7]; tot=0
  10  UNROLL k=10..15 (t=k+7, mr=(2 if k<12 else 4)):
        ks=(sel32(md,add32(C,K40[10]),0) if k==10 else sel32(md,0,add32(C,K40[11])) if k==11 else K40[k])
        tot=add32(tot, BEST_R(ks,mr)); bt=99999
        UNROLL rw in (0,1): bt=MIN32(add32(ADD2C(sub32(cw[t-16],rw)), MIN32(BEST_R(K40[t],4), BEST_R(sub32(add32(K40[t],cw[t-16]),rw),4))), bt)
        tot=add32(tot, bt)
  11  b16=99999; UNROLL r16 in (0,1): rm16=sub32(cw[0],r16)
        c16=add32(ADD2C(rm16), MIN32(BEST_R(K40[16],4), BEST_R(add32(K40[16],rm16),4)))
        UNROLL m23 in (0,1): b23=(cw[7] if m23==0 else add32(cw[7],rm16))
          UNROLL r23 in (0,1,2): rm23=sub32(b23,r23)
            b16=MIN32(add32(c16, add32(ADD2C(rm23), MIN32(BEST_R(K40[23],4), BEST_R(add32(K40[23],rm23),4)))), b16)
  12  RETURN add32(tot, b16)

OFFLINE_MINE_B0()  [program-enforced guard o1_ops <= LIM_O1 = 6755399441055744 = 2^32 * 384 * 4,096]:
  00  best_cost=99999; best_idx=0; best_vi=0; o1_ops=0; idx=0
  01  WHILE br64(ult64(idx, 4294967296)):                                    ; exact 2^32 blocks
  02    B0_W[0..14]=0; B0_W[15]=and64(idx, 0xFFFFFFFF)
  03    CV1[0..7] = COMPRESS40(IV, B0_W)                                     ; 1 compression -> 2^32 in target_compressions
  04    vi=0; WHILE br64(ult32(vi, 384)):                                    ; exact 384 variants
  05      o1_ops=add64(o1_ops, 4096); IF br64(ult64(6755399441055744, o1_ops)): HALT ; strict program-enforced budget guard <= LIM_O1
  06      c=SCORE_O1_VARIANT(CV1, vi); lt=ult32(c, best_cost)
  07      best_cost=sel32(lt, c, best_cost); best_idx=sel32(lt, wrap32(idx), best_idx); best_vi=sel32(lt, vi, best_vi)
  08      vi=add32(vi, 1)
  09    idx=add64(idx, 1)
  10  OUTPUT (best_idx=3817273230, best_vi=102)
```

### B.2 Phase O2 & Phase R0: Complete Lowered Flat-Array `COMPILE_KERNEL(mode)` (`933,504` B Aligned RAM `<< 2^20` B, `worst_case <= 2^30` per invocation, `preproc_compile_K = 2 * 2^30`)

Phase O2 invokes `COMPILE_KERNEL(mode=32)` once during preprocessing (`933,504 B + 10,240 B CTRL = 943,744 B <= 1,048,576 B`) to emit the static straight-line native 32-lane kernel `WALK_STEP_32` (`PH = 40959` ops, `n_regs = 1394 <= 2,048`, `bc_bytes = 179200`, SHA-256 `02409e3027eb115611307b53ed57094f60993c2fe9763b78bcf9892339e95fea`) into `OUT_CODE`/`EXT_D/1/2` (which reside **inside** `MEM[0..29171]` at words `0..5599`). After Phase W terminates, `TABLE` (`848,032 B`), `REG32` (`5,600 B`), `LANE_META` (`1,152 B`), and `WALK_STEP_32` (`179,200 B`) are dead; only `CTRL` (`10,240 B`, holding `m_cnt` and `out_pols`), `MATCHES` (`4,096 B`), and `seed0` (`32 B`) survive (`14,368 B` total). Phase R0 executes the identical deterministic `COMPILE_KERNEL(mode=1)` in free RAM (`933,504 + 14,368 = 947,872 B <= 1,048,576 B`) to emit the bit-identical `40,959`-op straight-line native 1-bit kernel `WALK_STEP_1` targeting `R_BASE[0..5]` into `OUT_CODE`/`EXT_D/1/2` (`179,200 B`) without touching `MATCHES` or `seed0`.

Every single macro, pass, and allocator loop is exhibited below in lowered capped primitives over strictly 256-bit word-aligned `MEM[0..29171]` (`933,504 B`, with `FREE_HI[0..102]` holding `1,648 >= 2,048 - 411 = 1,637` slots matching the `next_reg <= 2,048` guard), ZERO CSE table (`0` CSE hits verified!), ZERO `sorted()`, ZERO dicts/lists/heap, ZERO `udiv`/`urem`/`mul`, and max single-op cap `variable_logical_shift[256] = 6,137 <= 6,375 = K`. (`experiments/r40_walkb.py:build_kernel` is the Python functional reference that produces the bit-identical `40,959`-op stream.)
```text
B.2.0 ALIGNED 256-BIT MEMORY MAP (29,172 words = 933,504 B << 1,048,576 B; CODE_BASE lives INSIDE words 0..5599):
  Words     0..5119  ( 5,120 words = 163,840 B): OUT_CODE[0..5119] (k=3,sh=5,mask=0xFFFFFFFF): 8x32b/word; 40,959 ops in 40,960 lanes (words 0..175 aliased by LIVE[0..175] during Pass 1 prune, zeroed before Pass 2)
  Words  5120..5599  (   480 words =  15,360 B): EXT_D/EXT_1/EXT_2[0..159] (k=8,sh=0,mask=1): 256x1b/word -> words 0..5599 = EXACT 179,200 B CODE_BASE!
  Words  5600..5631  (    32 words =   1,024 B): FLIP_CODE[0..31] (8x32b/word; 205 output inversion indices, copied into CTRL)
  Words  5632..16831 (11,200 words = 358,400 B): DAG[0..11199] (k=2,sh=6,mask=0xFFFFFFFFF): 4x64b/word; <= 44,000 ops indexed by idx = nid - 411
  Words 16832..19647 ( 2,816 words =  90,112 B): REF[0..2815] (k=4,sh=4,mask=0xFFFF): 16x16b/word node refcounts
  Words 19648..22463 ( 2,816 words =  90,112 B): LUSE[0..2815] (k=4,sh=4,mask=0xFFFF): 16x16b/word node last-use indices
  Words 22464..25279 ( 2,816 words =  90,112 B): OUT_SLOT[0..2815] (k=4,sh=4,mask=0xFFFF): 0xFFFF internal, else output slot 0..410
  Words 25280..28095 ( 2,816 words =  90,112 B): REG_OF[0..2815] (k=4,sh=4,mask=0xFFFF): assigned fixed register 0..1,393 (aliased by OLD2NEW[0..2815] during Pass 1 prune, overwritten in Pass 2)
  Words 28096..28687 (   592 words =  18,944 B): WIRE[0..591] (k=3,sh=5,mask=0xFFFFFFFF): 4,736 packed 32-bit wires (nid<<1)|pol
  Words 28688..28894 (   207 words =   6,624 B): FREE_HI[0..102] (16x16b = 1,648 >= 1,637 slots!), BORN_OUT[0..25], OUT_NID[0..25], OUT_POL[0..25], OUT_ZERO[0..25]
  Words 28895..29171 (   277 words =   8,864 B): ROM/scalar tables (K40_MEM[5], CW_MEM[1], WREM_MEM[1], S0S1_ROM[30], W14_SLP_ROM[24], W23_SLP_ROM[28], DPV_BANK_ROM[5], PV_ROM[5], RPIV_ROM[5], DPV_DONE_MEM[5], WHINT_TZ_MEM[5], WHINT_MEM[5]; total 119 <= 277 words)
  TOTAL MEM[0..29171] = 29,172 words = 933,504 B EXACT.
  WIRE[0..4735] compile-time base offsets:
    Y_B(j):=j<<5 (j=0..7); W_B(k):=add32(256,k<<5) (k=0..39; RET_B(0..2) reuse W_B(0..2)); WSPLIT_B(k):=add32(1536,(k-16)<<5);
    ST_B(0..13):=1792+32*s; MISC_B(0..39):=2240+32*m; TMP_B(0..7):=3520+32*u; S0S1_TMP_B:=3776;
    S0S1_CROSS_B(k):=add32(3936,add32(add32(sub32(k,14)<<4,sub32(k,14)<<2),sub32(k,14))); TAPW_S:=4199; ACCW_S:=4200;
    DPV_B(j):=add32(4224,R32_GET(DPV_BANK_ROM,5,j)<<5) (16 banks; imported D9, D12, D15 occupy slots 317..406).
  PACKED WIRE HELPERS (100% lowered to Appendix B.0):
    R32_GET(arr,nw,i) := wrap32(LOAD_PACKED_2POW(arr, nw, i, 3, 5, 0xFFFFFFFF))               ; 10 ops
    R32_SET(arr,nw,i,v):= STORE_PACKED_2POW(arr, nw, i, 3, 5, 0xFFFFFFFF, v)                  ; 18 ops
    W_GET(s) := R32_GET(WIRE,592,s); W_SET(s,v) := R32_SET(WIRE,592,s,v)
    W_GET_I(b,i) := W_GET(add32(b,i)); W_SET_I(b,i,v) := W_SET(add32(b,i),v)
    W_COPY32(db,sb) := i=0; WHILE br64(ult32(i,32)): W_SET_I(db,i,W_GET_I(sb,i)); i=add32(i,1); <= 1,152 ops
    W_FLIP(b,idx)   := W_SET_I(b,idx, xor32(W_GET_I(b,idx), 1))                               ; 31 ops

B.2.1 PASS 0 — EXPLICIT ZERO/SENTINEL INIT & SCALAR PLAN DERIVATION (<= 131,072 primitives + 1 COMPRESS40 in target_compressions):
  00  n_ops=0; B0_W[0..14]=0; B0_W[15]=3817273230; CV1[0..7]=COMPRESS40(IV, B0_W) ; 1 target_compression (charged for BOTH O2 and R0 -> +2 in target_compressions!)
  01  Execute B.1 SCORE_O1_VARIANT lines 01..09 on (CV1, vi=102) -> store cw[0..7] into CW_MEM[0..7] (and C_val, mode=0, rc=1, fC=1, r9=0, fr9=0, fe5=1, fa5=1, fa6=0)
  02  ; Exact lowered 2x2x3 argmin for (r16, rem16, m23, r23, rem23):
      bc=99999; UNROLL r16 in (0,1): rm16=sub32(cw[0],r16); c16=add32(ADD2C(rm16), MIN32(BEST_R(K40[16],4), BEST_R(add32(K40[16],rm16),4)))
        UNROLL m23 in (0,1): b23=(cw[7] if m23==0 else add32(cw[7],rm16))
          UNROLL r23 in (0,1,2): rm23=sub32(b23,r23); sc=add32(c16, add32(ADD2C(rm23), MIN32(BEST_R(K40[23],4), BEST_R(add32(K40[23],rm23),4))))
            lt=ult32(sc,bc); bc=sel32(lt,sc,bc); r16_o=sel32(lt,r16,r16_o); rem16_o=sel32(lt,rm16,rem16_o); m23_o=sel32(lt,m23,m23_o); r23_o=sel32(lt,r23,r23_o); rem23_o=sel32(lt,rm23,rem23_o)
  03  ; Exact lowered 4x2 argmin for (cin35, delta35, rem35) and r11/r36/r37:
      bc=99999; UNROLL ct in (0,1,2,3): UNROLL dl in (0,1): rm=sub32(sub32(K40[35],ct),dl); sc=ADD2C(rm); lt=ult32(sc,bc)
        bc=sel32(lt,sc,bc); cin35=sel32(lt,ct,cin35); delta35=sel32(lt,dl,delta35); rem35=sel32(lt,rm,rem35)
      bc=99999; UNROLL r in (0,1,2): rm=sub32(add32(C_val,K40[11]),r); sc=ADD2C(rm); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); r11_o=sel32(lt,r,r11_o); rem11_o=sel32(lt,rm,rem11_o)
      bc=99999; UNROLL r in (0,1,2,3,4): rm=sub32(K40[36],r); sc=add32(sel32(and32(r,1),520,517), ADD2C(rm)); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); r36_o=sel32(lt,r,r36_o); rem36_o=sel32(lt,rm,rem36_o)
      bc=99999; UNROLL r in (0,1,2,3,4): rm=sub32(K40[37],r); sc=add32(sel32(and32(r,1),520,517), ADD2C(rm)); lt=ult32(sc,bc); bc=sel32(lt,sc,bc); r37_o=sel32(lt,r,r37_o); rem37_o=sel32(lt,rm,rem37_o)
  04  Zero-fill REF[0..2815], LUSE[0..2815], WIRE[0..591], BORN_OUT[0..25], OUT_CODE[0..5119], EXT_D/1/2[0..159], FLIP_CODE[0..31], WREM_MEM[0], DPV_DONE_MEM[0..4], WHINT_MEM[0..4] via aligned one-word-store256 loops; set OUT_SLOT[0..2815] = M256 (0xFFFF) and WHINT_TZ_MEM[0..4] = M256 (0xFFFFFFFF -> 0xFFFF sentinel)

B.2.2 PASS 1 — COMPLETE LOWERED APPEND-ONLY TRUNCATED-STATE (d=7) DAG BUILDER & PRUNER (<= 33,554,432 primitives, ZERO CSE):
  ; Wire encoding: (nid:16 << 1) | pol:1; constant 0 = 0x1FFFE, constant 1 = 0x1FFFF; inv(w) = xor32(w, 1)
  EMIT_NODE(op, n1, n2) -> nid [<= 128 ops]:
    IF NOT br64(ult32(n_ops, 44000)): HALT
    sw=and32(ne32(op,3), ult32(n2,n1)); a=sel32(sw,n2,n1); b=sel32(sw,n1,n2)
    idx=n_ops; nid=add32(411, idx); n_ops=add32(idx, 1)
    STORE_PACKED_2POW(DAG, 11200, idx, 2, 6, 0xFFFFFFFFF, or64(or64(op<<32, a<<16), b))
    r1=LOAD_PACKED_2POW(REF,2816,a,4,4,0xFFFF); STORE_PACKED_2POW(REF,2816,a,4,4,0xFFFF,add32(r1,1)); STORE_PACKED_2POW(LUSE,2816,a,4,4,0xFFFF,idx)
    r2=LOAD_PACKED_2POW(REF,2816,b,4,4,0xFFFF); STORE_PACKED_2POW(REF,2816,b,4,4,0xFFFF,add32(r2,1)); STORE_PACKED_2POW(LUSE,2816,b,4,4,0xFFFF,idx)
    RETURN nid
  DAG_X(wa, wb) -> w [<= 160 ops]:
    na=wa>>1; pa=and32(wa,1); nb=wb>>1; pb=and32(wb,1)
    IF br64(eq32(na,0xFFFF)): RETURN xor32(wb, pa); IF br64(eq32(nb,0xFFFF)): RETURN xor32(wa, pb)
    IF br64(eq32(na,nb)): RETURN or32(0x1FFFE, xor32(pa,pb)); RETURN or32(EMIT_NODE(0,na,nb)<<1, xor32(pa,pb))
  DAG_A(wa, wb) -> w [<= 160 ops]:
    na=wa>>1; pa=and32(wa,1); nb=wb>>1; pb=and32(wb,1)
    IF br64(eq32(na,0xFFFF)): RETURN sel32(pa, wb, 0x1FFFE); IF br64(eq32(nb,0xFFFF)): RETURN sel32(pb, wa, 0x1FFFE)
    IF br64(eq32(na,nb)): RETURN sel32(eq32(pa,pb), wa, 0x1FFFE)
    IF br64(and32(eq32(pa,0),eq32(pb,0))): RETURN EMIT_NODE(1,na,nb)<<1
    IF br64(and32(eq32(pa,1),eq32(pb,1))): RETURN or32(EMIT_NODE(2,na,nb)<<1, 1)
    RETURN EMIT_NODE(3, sel32(eq32(pa,0),na,nb), sel32(eq32(pa,0),nb,na))<<1
  DAG_O(wa, wb) -> w [<= 160 ops] := xor32(DAG_A(xor32(wa,1), xor32(wb,1)), 1)
  S0_BIT(wb,i) := DAG_X(DAG_X(W_GET_I(wb,and32(add32(i,2),31)), W_GET_I(wb,and32(add32(i,13),31))), W_GET_I(wb,and32(add32(i,22),31)))
  S1_BIT(wb,i) := DAG_X(DAG_X(W_GET_I(wb,and32(add32(i,6),31)), W_GET_I(wb,and32(add32(i,11),31))), W_GET_I(wb,and32(add32(i,25),31)))
  s0_BIT(wb,i) := b=DAG_X(W_GET_I(wb,and32(add32(i,7),31)), W_GET_I(wb,and32(add32(i,18),31))); IF br64(ult32(add32(i,3),32)): RETURN DAG_X(b,W_GET_I(wb,add32(i,3))) ELSE: RETURN b
  s1_BIT(wb,i) := b=DAG_X(W_GET_I(wb,and32(add32(i,17),31)), W_GET_I(wb,and32(add32(i,19),31))); IF br64(ult32(add32(i,10),32)): RETURN DAG_X(b,W_GET_I(wb,add32(i,10))) ELSE: RETURN b
  S0_WORD(wb,ob)/S1_WORD(wb,ob): i=0; WHILE br64(ult32(i,32)): W_SET_I(ob,i, S0/S1_BIT(wb,i)); i=add32(i,1)
  FA(a, b, c) -> (s, cout) [<= 1,024 ops]:
    IF br64(eq32(c>>1,0xFFFF)): IF br64(and32(c,1)): RETURN (xor32(DAG_X(a,b),1), DAG_O(a,b)) ELSE: RETURN (DAG_X(a,b), DAG_A(a,b))
    IF br64(eq32(b>>1,0xFFFF)): SWAP(b,c); GOTO line1; IF br64(eq32(a>>1,0xFFFF)): SWAP(a,c); GOTO line1
    t1=DAG_X(a,c); t2=DAG_X(b,c); RETURN (DAG_X(a,t2), DAG_X(c, DAG_A(t1,t2)))
  PCOL(s, x, d, q) -> (out, qn) [<= 660 ops] := (DAG_X(s,q), DAG_X(d, DAG_A(DAG_X(s,x), q)))
  PCOL_C0(s, x0, x1) -> (out, qn) [<= 500 ops] := (DAG_X(s,x0), DAG_X(x1, DAG_A(s,x0)))
  ADD2_32(ab, bb, cin, ob) [<= 32,768 ops]:
    c=or32(0x1FFFE,cin); i=0; WHILE br64(ult32(i,31)): (si,c)=FA(W_GET_I(ab,i),W_GET_I(bb,i),c); W_SET_I(ob,i,si); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(DAG_X(W_GET_I(ab,31),W_GET_I(bb,31)), c))
  ADD2C_32(ab, cval, ob, hint_slot) [<= 16,384 ops; records free dpv(add2c)[tz] hint when tz<30 and hint_slot!=0xFFFF]:
    W_COPY32(ob, ab); IF br64(eq32(cval,0)): RETURN; tz=ctz32(cval); atz=W_GET_I(ab,tz); W_SET_I(ob,tz, xor32(atz,1))
    IF br64(and32(ne32(hint_slot,0xFFFF), ult32(tz,30))):
      bit_n=and32(cval>>add32(tz,1), 1); R32_SET(WHINT_TZ_MEM, 5, hint_slot, tz); R32_SET(WHINT_MEM, 5, hint_slot, xor32(W_GET_I(ab,add32(tz,1)), xor32(bit_n,1)))
    IF br64(eq32(tz,31)): RETURN; c=atz; i=add32(tz,1); cm=cval; j=0; WHILE br64(ult32(j,i)): cm=cm>>1; j=add32(j,1)
    WHILE br64(ult32(i,31)): ai=W_GET_I(ab,i); bit=and32(cm,1); cm=cm>>1
      IF br64(bit): W_SET_I(ob,i,xor32(DAG_X(ai,c),1)); c=DAG_O(ai,c) ELSE: W_SET_I(ob,i,DAG_X(ai,c)); c=DAG_A(ai,c)
      i=add32(i,1)
    W_SET_I(ob,31, xor32(DAG_X(W_GET_I(ab,31),c), cval>>31))
  DPV(xb, db, h_tz, h_w) [<= 8,192 ops]: i=2; WHILE br64(ult32(i,31)):
    IF br64(eq32(i,h_tz)): W_SET_I(db,i,h_w) ELSE: W_SET_I(db,i, DAG_X(W_GET_I(xb,i),W_GET_I(xb,add32(i,1)))); i=add32(i,1)
  DPV1(xb, db, h_tz, h_w) [<= 8,192 ops]: i=1; WHILE br64(ult32(i,31)):
    IF br64(eq32(i,h_tz)): W_SET_I(db,i,h_w) ELSE: W_SET_I(db,i, DAG_X(W_GET_I(xb,i),W_GET_I(xb,add32(i,1)))); i=add32(i,1)
  ADD2_PIV(ab, xb, db, cin, ob) [<= 32,768 ops]:
    c=or32(0x1FFFE,cin); i=0; WHILE br64(ult32(i,2)): (si,c)=FA(W_GET_I(ab,i),W_GET_I(xb,i),c); W_SET_I(ob,i,si); i=add32(i,1)
    q=DAG_X(c,W_GET_I(xb,2)); i=2; WHILE br64(ult32(i,31)): (si,q)=PCOL(W_GET_I(ab,i),W_GET_I(xb,i),W_GET_I(db,i),q); W_SET_I(ob,i,si); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(W_GET_I(ab,31),q))
  ADD2_PIV1(ab, xb, db, cin, ob) [<= 32,768 ops]:
    (s0,c1)=FA(W_GET_I(ab,0),W_GET_I(xb,0),or32(0x1FFFE,cin)); W_SET_I(ob,0,s0); q=DAG_X(c1,W_GET_I(xb,1))
    i=1; WHILE br64(ult32(i,31)): (si,q)=PCOL(W_GET_I(ab,i),W_GET_I(xb,i),W_GET_I(db,i),q); W_SET_I(ob,i,si); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(W_GET_I(ab,31),q))
  ADD2_PIV_CONST_TZ1(ab, xb, db, rw, cval, ob) [<= 32,768 ops; fused pcol + add2c(cval) with tz=1 for W[17]]:
    (o0,c1)=FA(W_GET_I(ab,0),W_GET_I(xb,0),or32(0x1FFFE,rw)); W_SET_I(ob,0,o0)
    u0=DAG_X(W_GET_I(ab,1),c1); W_SET_I(ob,1,xor32(DAG_X(u0,W_GET_I(xb,1)),1)); U1=DAG_O(u0,DAG_X(W_GET_I(xb,1),c1))
    p=DAG_X(W_GET_I(xb,1),W_GET_I(xb,2)); Q=DAG_X(U1,W_GET_I(xb,2)); cm=cval>>2; i=2
    WHILE br64(ult32(i,31)): ai=W_GET_I(ab,i); bit=and32(cm,1); cm=cm>>1
      IF br64(bit): W_SET_I(ob,i,xor32(DAG_X(ai,Q),1)); g=DAG_O(ai,Q) ELSE: W_SET_I(ob,i,DAG_X(ai,Q)); g=DAG_A(ai,Q)
      pn=DAG_X(W_GET_I(db,i),DAG_A(p,DAG_X(W_GET_I(xb,i),xor32(Q,1)))); Q=DAG_X(g,pn); p=pn; i=add32(i,1)
    W_SET_I(ob,31, xor32(DAG_X(W_GET_I(ab,31),Q), cval>>31))
  ADD3_COL(x,y,z,u,U,nu) [<= 1,460 ops] & ADD3_COL_W5(x,w5,z,u,U,nu) [<= 1,300 ops]:
    w5=DAG_X(x,y) [omitted in _W5]; w6=DAG_X(z,w5); s=DAG_X(U,w6); w9=DAG_X(u,w6); w10=DAG_O(U,xor32(w9,1)); w11=DAG_O(w5,DAG_X(x,z))
    IF br64(nu): un=DAG_X(w6,xor32(w10,1)) ELSE: un=0x1FFFE; RETURN (s, un, DAG_X(w10,xor32(w11,1)))
  A5_COL(hi,ui,cb,u,U,nu) [<= 1,460 ops; constant-absorbed h+Ch+rem column for _adduc]:
    w6=xor32(ui,cb); s=DAG_X(U,w6); w9=DAG_X(u,w6); w10=DAG_O(U,xor32(w9,1)); w11=DAG_O(ui,xor32(hi,cb))
    IF br64(nu): un=DAG_X(w6,xor32(w10,1)) ELSE: un=0x1FFFE; RETURN (s, un, DAG_X(w10,xor32(w11,1)))
  ADD3_32(ab, bb, cb, cin, ob) [<= 65,536 ops]:
    a0=W_GET_I(ab,0); b0=W_GET_I(bb,0); c0=W_GET_I(cb,0)
    IF br64(eq32(cin,0)): (s0,c1)=FA(a0,b0,c0); W_SET_I(ob,0,s0); u=0x1FFFE; U=c1
    ELIF br64(eq32(cin,2)): (s0,c1)=FA(a0,b0,c0); W_SET_I(ob,0,s0); u=0x1FFFF; U=xor32(c1,1)
    ELSE: u0=DAG_X(a0,c0); W_SET_I(ob,0,xor32(DAG_X(u0,b0),1)); u=c0; U=DAG_O(u0,DAG_X(b0,c0))
    i=1; WHILE br64(ult32(i,30)): (si,u,U)=ADD3_COL(W_GET_I(ab,i),W_GET_I(bb,i),W_GET_I(cb,i),u,U,1); W_SET_I(ob,i,si); i=add32(i,1)
    (s30,_,U31)=ADD3_COL(W_GET_I(ab,30),W_GET_I(bb,30),W_GET_I(cb,30),u,U,0); W_SET_I(ob,30,s30)
    W_SET_I(ob,31, DAG_X(DAG_X(W_GET_I(ab,31),W_GET_I(bb,31)), DAG_X(W_GET_I(cb,31),U31)))
  A3C_PIV_MAJ_COL(t1, dt1, s0, a, q, ut, U, nu) -> (an, pn, ut_n, U_n) [<= 1,700 ops; 10 gates (nu=1) / 8 gates (nu=0)]:
    g2=DAG_X(t1,U); L2=DAG_X(g2,s0); pn=DAG_X(L2,q); an=DAG_X(a,pn); g1=DAG_X(an,g2); p=DAG_A(xor32(g1,1),L2)
    IF br64(nu): q1=DAG_A(ut,xor32(U,1)); RETURN (an, pn, DAG_X(dt1,q1), DAG_X(p,DAG_X(U,q1)))
    RETURN (an, pn, 0x1FFFE, DAG_X(p,DAG_O(ut,U)))
  ADD3_PIV_MAJ_WORD(t1b, dt1b, s0b, ab, qb, delta, anb, pnb) [<= 72,000 ops; R11 shifted-carry Maj+a3c+p_next]:
    t10=W_GET_I(t1b,0); s00=W_GET_I(s0b,0); a0=W_GET_I(ab,0); q0=W_GET_I(qb,0); w0=DAG_X(t10,s00)
    IF br64(eq32(delta,0)): pn0=DAG_X(w0,q0); an0=DAG_X(a0,pn0); U=DAG_X(t10,DAG_A(w0,DAG_X(an0,s00))); ut=W_GET_I(t1b,1)
    ELSE: pn0=xor32(DAG_X(w0,q0),1); an0=DAG_X(a0,pn0); U=DAG_O(w0,xor32(DAG_X(an0,s00),1)); ut=DAG_X(t10,W_GET_I(t1b,1))
    W_SET_I(anb,0,an0); W_SET_I(pnb,0,pn0)
    i=1; WHILE br64(ult32(i,30)): (ani,pni,ut,U)=A3C_PIV_MAJ_COL(W_GET_I(t1b,i),W_GET_I(dt1b,i),W_GET_I(s0b,i),W_GET_I(ab,i),W_GET_I(qb,i),ut,U,1); W_SET_I(anb,i,ani); W_SET_I(pnb,i,pni); i=add32(i,1)
    (an30,pn30,_,U31)=A3C_PIV_MAJ_COL(W_GET_I(t1b,30),0x1FFFE,W_GET_I(s0b,30),W_GET_I(ab,30),W_GET_I(qb,30),ut,U,0); W_SET_I(anb,30,an30); W_SET_I(pnb,30,pn30)
    pn31=DAG_X(DAG_X(DAG_X(W_GET_I(t1b,31),W_GET_I(s0b,31)),U31),W_GET_I(qb,31)); W_SET_I(anb,31,DAG_X(pn31,W_GET_I(ab,31))); W_SET_I(pnb,31,pn31)
  CNT5_PAIR(w0,w1,w2,w3,w4) [<= 1,610 ops] & CNT5_W5_PAIR(w0,w1,w2,w3,w4) [<= 1,450 ops]:
    CNT5_PAIR: w5=DAG_X(w0,w1);w6=DAG_X(w0,w2);w7=DAG_X(w2,w5);w8=DAG_O(w5,w6);w9=DAG_X(w3,w7);w10=DAG_X(w4,w7);w11=DAG_A(w9,w10); RETURN (DAG_X(w3,w10),DAG_X(w7,w11),DAG_X(w8,w11))
    CNT5_W5:   w5=DAG_X(w2,w3);w6=DAG_X(w2,w4);w7=DAG_X(w4,w5);w8=DAG_O(w5,w6);w9=DAG_X(w1,w7);w10=DAG_X(w0,w7);w12=DAG_A(xor32(w1,1),w10); RETURN (w9,DAG_X(w7,w8),DAG_X(w8,w12))
  ADD4_INTERLEAVED(s1b, Bb, s0b, Db, has_s1, s1pb, has_s0, s0pb, has_dx, dxb, is_w14_piv, ob) [<= 131,072 ops]:
    ; When is_w14_piv=1 (W[30] with W[14] bottom-7 zero), bit 0..6 skip Db=0 and bit 7 uses PCOL_C0(s3, Db[7], Db[8])!
    IF br64(has_s1): a0=W_GET_I(s1pb,0) ELSE: a0=s1_BIT(s1b,0)
    IF br64(ult32(0,has_s0)): c0=W_GET_I(s0pb,0) ELSE: c0=s0_BIT(s0b,0)
    b0=W_GET_I(Bb,0)
    IF br64(is_w14_piv): (o0,c1)=FA(a0,b0,c0); W_SET_I(ob,0,o0); u=0x1FFFE; U=c1; c2=0x1FFFE
    ELSE: d0=W_GET_I(Db,0); p=DAG_X(a0,b0); q=DAG_X(c0,d0); W_SET_I(ob,0,DAG_X(p,q))
      k1=DAG_A(a0,b0); k2=DAG_A(c0,d0); k3=DAG_A(p,q); u=k1; U=DAG_O(DAG_X(k1,k2),k3); c2=0x1FFFE
    i=1; WHILE br64(ult32(i,30)): IF br64(has_s1): ai=W_GET_I(s1pb,i) ELSE: ai=s1_BIT(s1b,i)
      IF br64(ult32(i,has_s0)): ci=W_GET_I(s0pb,i) ELSE: ci=s0_BIT(s0b,i)
      (s3,u,U)=ADD3_COL(ai,W_GET_I(Bb,i),ci,u,U,1); di=W_GET_I(Db,i)
      IF br64(and32(is_w14_piv, ult32(i,7))): W_SET_I(ob,i,s3)
      ELIF br64(and32(is_w14_piv, eq32(i,7))): (si,c2)=PCOL_C0(s3,di,W_GET_I(Db,8)); W_SET_I(ob,7,si)
      ELIF br64(eq32(has_dx,0)): (si,c2)=FA(s3,di,c2); W_SET_I(ob,i,si)
      ELIF br64(eq32(i,1)): W_SET_I(ob,1,DAG_X(s3,di)); c2=DAG_X(DAG_A(s3,di),W_GET_I(Db,2))
      ELSE: (si,c2)=PCOL(s3,di,W_GET_I(dxb,i),c2); W_SET_I(ob,i,si)
      i=add32(i,1)
    IF br64(has_s1): a30=W_GET_I(s1pb,30) ELSE: a30=s1_BIT(s1b,30)
    IF br64(ult32(30,has_s0)): c30=W_GET_I(s0pb,30) ELSE: c30=s0_BIT(s0b,30)
    (s30,_,U31)=ADD3_COL(a30,W_GET_I(Bb,30),c30,u,U,0); d30=W_GET_I(Db,30)
    IF br64(eq32(has_dx,0)): (o30,c31)=FA(s30,d30,c2) ELSE: (o30,c31)=PCOL(s30,d30,W_GET_I(dxb,30),c2)
    W_SET_I(ob,30,o30)
    IF br64(has_s1): a31=W_GET_I(s1pb,31) ELSE: a31=s1_BIT(s1b,31)
    IF br64(ult32(31,has_s0)): c31s=W_GET_I(s0pb,31) ELSE: c31s=s0_BIT(s0b,31)
    IF br64(eq32(has_dx,0)): W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(a31,W_GET_I(Bb,31)),DAG_X(c31s,U31)), DAG_X(W_GET_I(Db,31),c31)))
    ELSE: W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(a31,W_GET_I(Bb,31)),DAG_X(c31s,U31)), c31))
  ADD2_PIV_W14(ab, xb, db, ob) [<= 32,768 ops; W[21] with bottom-7-zero W[14] & bit-7 PCOL_C0]:
    i=0; WHILE br64(ult32(i,7)): W_SET_I(ob,i, W_GET_I(ab,i)); i=add32(i,1)
    (o7,q)=PCOL_C0(W_GET_I(ab,7), W_GET_I(xb,7), W_GET_I(xb,8)); W_SET_I(ob,7,o7)
    i=8; WHILE br64(ult32(i,31)): (si,q)=PCOL(W_GET_I(ab,i),W_GET_I(xb,i),W_GET_I(db,i),q); W_SET_I(ob,i,si); i=add32(i,1)
    W_SET_I(ob,31, DAG_X(W_GET_I(ab,31),q))
  FIRST3_W5(Xb,W5b,Zb,ca,ob) [<= 65,536 ops]:
    x0=W_GET_I(Xb,0); w0=W_GET_I(W5b,0); z0=W_GET_I(Zb,0)
    IF br64(ne32(ca,1)): W_SET_I(ob,0,DAG_X(w0,z0)); c1=DAG_X(x0,DAG_A(w0,DAG_X(x0,z0)))
      IF br64(eq32(ca,0)): u=0x1FFFE; U=c1 ELSE: u=0x1FFFF; U=xor32(c1,1)
    ELSE: W_SET_I(ob,0,xor32(DAG_X(w0,z0),1)); u=x0; U=DAG_O(w0,DAG_X(x0,z0))
    i=1; WHILE br64(ult32(i,30)): (si,u,U)=ADD3_COL_W5(W_GET_I(Xb,i),W_GET_I(W5b,i),W_GET_I(Zb,i),u,U,1); W_SET_I(ob,i,si); i=add32(i,1)
    (s30,_,U31)=ADD3_COL_W5(W_GET_I(Xb,30),W_GET_I(W5b,30),W_GET_I(Zb,30),u,U,0); W_SET_I(ob,30,s30)
    W_SET_I(ob,31, DAG_X(W_GET_I(W5b,31), DAG_X(W_GET_I(Zb,31), U31)))
  ADD5_W5_FUSED(Xb,W5b,Zb,Db,Eb,cin,ob) [<= 131,072 ops]:
    IF br64(eq32(and32(cin,1),0)):
      cb1=cin>>1; (o0,u1,U1)=CNT5_W5_PAIR(W_GET_I(Xb,0),W_GET_I(W5b,0),W_GET_I(Zb,0),W_GET_I(Db,0),W_GET_I(Eb,0)); W_SET_I(ob,0,o0)
      (t1,u1,U1)=ADD3_COL_W5(W_GET_I(Xb,1),W_GET_I(W5b,1),W_GET_I(Zb,1),u1,U1,1); d1=W_GET_I(Db,1); e1=W_GET_I(Eb,1)
      IF br64(eq32(cb1,0)): (o1,c2)=FA(t1,d1,e1); W_SET_I(ob,1,o1); u2=0x1FFFE; U2=c2
      ELIF br64(eq32(cb1,2)): (o1,c2)=FA(t1,d1,e1); W_SET_I(ob,1,o1); u2=0x1FFFF; U2=xor32(c2,1)
      ELSE: u0=DAG_X(t1,e1); W_SET_I(ob,1,xor32(DAG_X(u0,d1),1)); u2=e1; U2=DAG_O(u0,DAG_X(d1,e1))
      i=2; WHILE br64(ult32(i,30)): (ti,u1,U1)=ADD3_COL_W5(W_GET_I(Xb,i),W_GET_I(W5b,i),W_GET_I(Zb,i),u1,U1,1)
        (oi,u2,U2)=ADD3_COL(ti,W_GET_I(Db,i),W_GET_I(Eb,i),u2,U2,1); W_SET_I(ob,i,oi); i=add32(i,1)
      (t30,_,U1_31)=ADD3_COL_W5(W_GET_I(Xb,30),W_GET_I(W5b,30),W_GET_I(Zb,30),u1,U1,0)
      (o30,_,U2_31)=ADD3_COL(t30,W_GET_I(Db,30),W_GET_I(Eb,30),u2,U2,0); W_SET_I(ob,30,o30)
      W_SET_I(ob,31, DAG_X(DAG_X(DAG_X(W_GET_I(W5b,31),DAG_X(W_GET_I(Zb,31),U1_31)), W_GET_I(Db,31)), DAG_X(W_GET_I(Eb,31),U2_31)))
    ELSE: ca=MIN32(2,cin); FIRST3_W5(Xb,W5b,Zb,ca,TMP_B(0)); ADD3_32(TMP_B(0),Db,Eb,sub32(cin,ca),ob)
  T1HG_ADD3_ADDUC(hb,ub,s1b,wb,cin_tot,rem,ob) [<= 98,304 ops; Round 35 constant-absorbed t1]:
    cin0=and32(cin_tot,1); cin1=cin_tot>>1; tz=sel32(eq32(rem,0),32,ctz32(rem))
    u0=W_GET_I(ub,0); h0=W_GET_I(hb,0); IF br64(cin0): s0u=xor32(u0,1); c1=DAG_O(h0,u0) ELSE: s0u=u0; c1=DAG_A(h0,xor32(u0,1))
    (o0,d1)=FA(s0u,W_GET_I(s1b,0),W_GET_I(wb,0)); W_SET_I(ob,0,o0); u_p=c1; U_p=DAG_X(c1,d1)
    u1=W_GET_I(ub,1); h1=W_GET_I(hb,1); IF br64(cin1): t1u=xor32(u1,1); c_u=DAG_O(h1,u1) ELSE: t1u=u1; c_u=DAG_A(h1,xor32(u1,1))
    (o1,u_p,U_p)=ADD3_COL(t1u,W_GET_I(s1b,1),W_GET_I(wb,1),u_p,U_p,1); W_SET_I(ob,1,o1); u_cs=0x1FFFE; U_cs=0x1FFFE
    i=2; WHILE br64(ult32(i,31)): hi=W_GET_I(hb,i); ui=W_GET_I(ub,i)
      IF br64(ult32(i,tz)): tc=DAG_X(ui,c_u); c_u=DAG_X(hi,DAG_A(ui,DAG_X(hi,c_u)))
      ELIF br64(eq32(i,tz)): tc=xor32(DAG_X(ui,c_u),1); u_cs=hi; U_cs=DAG_O(ui,DAG_X(hi,c_u))
      ELSE: (tc,u_cs,U_cs)=A5_COL(hi,ui,and32(rem>>i,1),u_cs,U_cs,ult32(i,30))
      (oi,u_p,U_p)=ADD3_COL(tc,W_GET_I(s1b,i),W_GET_I(wb,i),u_p,U_p,ult32(i,30)); W_SET_I(ob,i,oi); i=add32(i,1)
    u31=W_GET_I(ub,31); IF br64(eq32(tz,32)): t31=DAG_X(u31,c_u) ELIF br64(eq32(tz,31)): t31=xor32(DAG_X(u31,c_u),1) ELSE: t31=xor32(DAG_X(u31,U_cs),rem>>31)
    W_SET_I(ob,31, DAG_X(DAG_X(t31,W_GET_I(s1b,31)), DAG_X(W_GET_I(wb,31),U_p)))
  ADD6_PIV_X38_TRUNC(s1b,ch38b,s0pb,W22b,e34b,W31b,dx31b,ob) [<= 200,000 ops; 25 bits 0..24 only, bit-1 CNT5_PAIR + bit-2 PCOL_C0]:
    (s5_0,u1,U1)=CNT5_PAIR(s1_BIT(s1b,0),W_GET_I(ch38b,0),W_GET_I(s0pb,0),W_GET_I(W22b,0),W_GET_I(e34b,0))
    (o0,c6)=FA(s5_0,W_GET_I(W31b,0),0x1FFFE); W_SET_I(ob,0,o0)
    (t1,u1,U1)=ADD3_COL(s1_BIT(s1b,1),W_GET_I(ch38b,1),W_GET_I(s0pb,1),u1,U1,1)
    (o1,u2,U2)=CNT5_PAIR(t1,W_GET_I(W22b,1),W_GET_I(e34b,1),W_GET_I(W31b,1),c6); W_SET_I(ob,1,o1)
    (t2,u1,U1)=ADD3_COL(s1_BIT(s1b,2),W_GET_I(ch38b,2),W_GET_I(s0pb,2),u1,U1,1)
    (s5_2,u2,U2)=ADD3_COL(t2,W_GET_I(W22b,2),W_GET_I(e34b,2),u2,U2,1)
    (o2,q6)=PCOL_C0(s5_2,W_GET_I(W31b,2),W_GET_I(W31b,3)); W_SET_I(ob,2,o2)
    i=3; WHILE br64(ult32(i,24)): nu=ult32(i,23); (ti,u1,U1)=ADD3_COL(s1_BIT(s1b,i),W_GET_I(ch38b,i),W_GET_I(s0pb,i),u1,U1,nu)
      (s5i,u2,U2)=ADD3_COL(ti,W_GET_I(W22b,i),W_GET_I(e34b,i),u2,U2,nu); (oi,q6)=PCOL(s5i,W_GET_I(W31b,i),W_GET_I(dx31b,i),q6); W_SET_I(ob,i,oi); i=add32(i,1)
    s5_24=DAG_X(DAG_X(DAG_X(DAG_X(s1_BIT(s1b,24),W_GET_I(ch38b,24)),DAG_X(W_GET_I(s0pb,24),U1)),W_GET_I(W22b,24)),DAG_X(W_GET_I(e34b,24),U2))
    W_SET_I(ob,24, DAG_X(s5_24, q6))
  ADD5_DUAL_PIV_Z39(s1b,s0pb,e35b,W23b,dx23b,W32b,dx32b,ob) [<= 196,608 ops]:
    (o0,u,U)=CNT5_PAIR(s1_BIT(s1b,0),W_GET_I(s0pb,0),W_GET_I(e35b,0),W_GET_I(W23b,0),W_GET_I(W32b,0)); W_SET_I(ob,0,o0)
    (s3_1,u,U)=ADD3_COL(s1_BIT(s1b,1),W_GET_I(s0pb,1),W_GET_I(e35b,1),u,U,1)
    w23_1=W_GET_I(W23b,1); s4_1=DAG_X(s3_1,w23_1); q4=DAG_X(DAG_A(s3_1,w23_1),W_GET_I(W23b,2))
    w32_1=W_GET_I(W32b,1); W_SET_I(ob,1,DAG_X(s4_1,w32_1)); q5=DAG_X(DAG_A(s4_1,w32_1),W_GET_I(W32b,2))
    i=2; WHILE br64(ult32(i,30)): (s3i,u,U)=ADD3_COL(s1_BIT(s1b,i),W_GET_I(s0pb,i),W_GET_I(e35b,i),u,U,1)
      (s4i,q4)=PCOL(s3i,W_GET_I(W23b,i),W_GET_I(dx23b,i),q4); (oi,q5)=PCOL(s4i,W_GET_I(W32b,i),W_GET_I(dx32b,i),q5); W_SET_I(ob,i,oi); i=add32(i,1)
    (s3_30,_,U31)=ADD3_COL(s1_BIT(s1b,30),W_GET_I(s0pb,30),W_GET_I(e35b,30),u,U,0)
    (s4_30,q4)=PCOL(s3_30,W_GET_I(W23b,30),W_GET_I(dx23b,30),q4); (o30,q5)=PCOL(s4_30,W_GET_I(W32b,30),W_GET_I(dx32b,30),q5); W_SET_I(ob,30,o30)
    s3_31=DAG_X(DAG_X(s1_BIT(s1b,31),W_GET_I(s0pb,31)), DAG_X(W_GET_I(e35b,31),U31)); W_SET_I(ob,31, DAG_X(DAG_X(s3_31,q4), q5))
  S0P_BIT(ab, i) -> (s0i, pw) [<= 660 ops; captures s0c(a32) bit for R33]:
    p=DAG_X(W_GET_I(ab,and32(add32(i,13),31)), W_GET_I(ab,and32(add32(i,22),31)))
    RETURN (DAG_X(W_GET_I(ab,and32(add32(i,2),31)), p), p)
  ROUND_INTERLEAVED(ab,bb,cb,db,eb,fb,gb,hb,ppb,pcb,Dpb,wb,cin_tot,delta,rem,is_r34,is_r14,enb,anb,pnb,Dcb,do_cap,capb,tapj,has_wdx,wdxb) [<= 262,144 ops]:
    ; Helper CAP_S0_BIT(ab, idx, do_cap, capb) -> s0_idx [<= 700 ops]:
    ;   pb=and32(do_cap, ne32(and32(0x40000108, shl32(1,idx)), 0))
    ;   IF br64(pb): (sv,pwv)=S0P_BIT(ab,idx); W_SET_I(capb,idx,pwv); RETURN sv
    ;   sv=S0_BIT(ab,idx); IF br64(do_cap): W_SET_I(capb,idx,sv); RETURN sv
    cin0=and32(cin_tot,1); cin1=cin_tot>>1; tz=sel32(eq32(rem,0),32,ctz32(rem))
    use_adduc=and32(and32(eq32(has_wdx,0),eq32(tapj,0xFFFF)), and32(ult32(1,tz),ult32(tz,31)))
    c_k=0x1FFFE; t1_0=0x1FFFE; t1_p=0x1FFFE; c1_e=0x1FFFE; q_e=0x1FFFE; ut_a=0x1FFFE; U_a=0x1FFFE; c_u=0x1FFFE; u_p=0x1FFFE; U_p=0x1FFFE; q_w=0x1FFFE; u_cs=0x1FFFE; U_cs=0x1FFFE
    t1_htz=0xFFFF; t1_hw=0x1FFFE
    i=0; WHILE br64(ult32(i,32)):
      dc_i=DAG_X(W_GET_I(fb,i),W_GET_I(gb,i)); W_SET_I(Dcb,i,dc_i); u_i=DAG_X(W_GET_I(Dpb,i),DAG_A(W_GET_I(eb,i),dc_i))
      s1_i=S1_BIT(eb,i); w_i=W_GET_I(wb,i); h_i=W_GET_I(hb,i)
      IF br64(is_r14):
        IF br64(eq32(i,0)): c1=DAG_A(h_i,xor32(u_i,1)); t1r=DAG_X(u_i,s1_i); d1=DAG_A(u_i,s1_i); u_p=0x1FFFF; U_p=xor32(DAG_O(c1,d1),1)
        ELIF br64(ult32(i,7)): (t1r,u_p,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,1)
        ELIF br64(eq32(i,7)): (f3,u_p,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,1); (t1r,q_w)=PCOL_C0(f3,w_i,W_GET_I(wb,8))
        ELIF br64(ult32(i,30)): (f3,u_p,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,1); (t1r,q_w)=PCOL(f3,w_i,W_GET_I(wdxb,i),q_w)
        ELIF br64(eq32(i,30)): (f3,_,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,0); (t1r,q_w)=PCOL(f3,w_i,W_GET_I(wdxb,30),q_w)
        ELSE: t1r=DAG_X(DAG_X(u_i,DAG_X(s1_i,U_p)), q_w)
      ELIF br64(eq32(i,0)):
        IF br64(cin0): s0u=xor32(u_i,1); c1=DAG_O(h_i,u_i) ELSE: s0u=u_i; c1=DAG_A(h_i,xor32(u_i,1))
        (t1r,d1)=FA(s0u,s1_i,w_i); u_p=c1; U_p=DAG_X(c1,d1)
      ELIF br64(has_wdx):
        IF br64(eq32(i,1)): (f3,u_p,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,1); (t1r,c2)=FA(f3,w_i,or32(0x1FFFE,cin1)); q_w=DAG_X(c2,W_GET_I(wb,2))
        ELIF br64(ult32(i,30)): (f3,u_p,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,1); (t1r,q_w)=PCOL(f3,w_i,W_GET_I(wdxb,i),q_w)
        ELIF br64(eq32(i,30)): (f3,_,U_p)=ADD3_COL_W5(h_i,u_i,s1_i,u_p,U_p,0); (t1r,q_w)=PCOL(f3,w_i,W_GET_I(wdxb,30),q_w)
        ELSE: t1r=DAG_X(DAG_X(u_i,DAG_X(s1_i,U_p)), q_w)
      ELIF br64(use_adduc):
        IF br64(eq32(i,1)): IF br64(cin1): tc=xor32(u_i,1); c_u=DAG_O(h_i,u_i) ELSE: tc=u_i; c_u=DAG_A(h_i,xor32(u_i,1))
          (t1r,u_p,U_p)=ADD3_COL(tc,s1_i,w_i,u_p,U_p,1)
        ELIF br64(ult32(i,31)):
          IF br64(ult32(i,tz)): tc=DAG_X(u_i,c_u); c_u=DAG_X(h_i,DAG_A(u_i,DAG_X(h_i,c_u)))
          ELIF br64(eq32(i,tz)): tc=xor32(DAG_X(u_i,c_u),1); u_cs=h_i; U_cs=DAG_O(u_i,DAG_X(h_i,c_u))
          ELSE: (tc,u_cs,U_cs)=A5_COL(h_i,u_i,and32(rem>>i,1),u_cs,U_cs,ult32(i,30))
          (t1r,u_p,U_p)=ADD3_COL(tc,s1_i,w_i,u_p,U_p,ult32(i,30))
        ELSE: t31=xor32(DAG_X(u_i,U_cs), rem>>31); t1r=DAG_X(DAG_X(t31,s1_i), DAG_X(w_i,U_p))
      ELSE:
        IF br64(eq32(i,1)): IF br64(cin1): tc=xor32(u_i,1); c_u=DAG_O(h_i,u_i) ELSE: tc=u_i; c_u=DAG_A(h_i,xor32(u_i,1))
          (t1r,u_p,U_p)=ADD3_COL(tc,s1_i,w_i,u_p,U_p,1)
        ELIF br64(ult32(i,31)): tc=DAG_X(u_i,c_u); c_u=DAG_X(h_i,DAG_A(u_i,DAG_X(h_i,c_u))); (t1r,u_p,U_p)=ADD3_COL(tc,s1_i,w_i,u_p,U_p,ult32(i,30))
        ELSE: t1r=DAG_X(DAG_X(DAG_X(u_i,c_u),s1_i), DAG_X(w_i,U_p))
      IF br64(use_adduc): t1_i=t1r
      ELSE:
        IF br64(ult32(i,tz)): t1_i=t1r
        ELIF br64(eq32(i,tz)): t1_i=xor32(t1r,1); c_k=t1r
        ELIF br64(ult32(i,31)):
          IF br64(and32(eq32(i,add32(tz,1)), and32(ult32(0,tz),ult32(tz,30)))): t1_htz=tz; t1_hw=xor32(t1r, xor32(and32(rem>>i,1),1))
          IF br64(and32(rem>>i,1)): t1_i=xor32(DAG_X(t1r,c_k),1); c_k=DAG_O(t1r,c_k) ELSE: t1_i=DAG_X(t1r,c_k); c_k=DAG_A(t1r,c_k)
        ELSE: t1_i=xor32(DAG_X(t1r,c_k), rem>>31)
        IF br64(eq32(add32(i,1),tapj)): W_SET(TAPW_S, c_k)
      IF br64(is_r34): W_SET_I(TMP_B(0),i,t1_i)
      ELIF br64(eq32(i,0)):
        (e0,c1_e)=FA(W_GET_I(db,0),t1_i,or32(0x1FFFE,delta)); W_SET_I(enb,0,e0); s00=CAP_S0_BIT(ab,0,do_cap,capb)
        q0=DAG_A(W_GET_I(pcb,0),xor32(W_GET_I(ppb,0),1)); w0=DAG_X(t1_i,s00); a0=W_GET_I(ab,0)
        IF br64(eq32(delta,0)): pn0=DAG_X(w0,q0); an0=DAG_X(a0,pn0); U_a=DAG_X(t1_i,DAG_A(w0,DAG_X(an0,s00)))
        ELSE: pn0=xor32(DAG_X(w0,q0),1); an0=DAG_X(a0,pn0); U_a=DAG_O(w0,xor32(DAG_X(an0,s00),1))
        W_SET_I(anb,0,an0); W_SET_I(pnb,0,pn0); t1_0=t1_i; t1_p=t1_i
      ELIF br64(eq32(i,1)):
        q_e=DAG_X(c1_e,t1_i); IF br64(eq32(delta,0)): ut_a=t1_i ELSE: ut_a=DAG_X(t1_0,t1_i); t1_p=t1_i
      ELSE:
        j=sub32(i,1); IF br64(eq32(j,t1_htz)): dt_j=t1_hw ELSE: dt_j=DAG_X(t1_p,t1_i)
        (ej,q_e)=PCOL(W_GET_I(db,j),t1_p,dt_j,q_e); W_SET_I(enb,j,ej); s0j=CAP_S0_BIT(ab,j,do_cap,capb)
        qj=DAG_A(W_GET_I(pcb,j),xor32(W_GET_I(ppb,j),1))
        (anj,pnj,ut_a,U_a)=A3C_PIV_MAJ_COL(t1_p,dt_j,s0j,W_GET_I(ab,j),qj,ut_a,U_a,ult32(j,30))
        W_SET_I(anb,j,anj); W_SET_I(pnb,j,pnj); t1_p=t1_i
        IF br64(eq32(i,31)):
          W_SET_I(enb,31, DAG_X(W_GET_I(db,31),q_e)); s031=CAP_S0_BIT(ab,31,do_cap,capb)
          t31s=DAG_X(DAG_X(t1_i,s031),U_a); q31=DAG_A(W_GET_I(pcb,31),xor32(W_GET_I(ppb,31),1)); pn31=DAG_X(t31s,q31)
          W_SET_I(anb,31,DAG_X(pn31,W_GET_I(ab,31))); W_SET_I(pnb,31,pn31)
      i=add32(i,1)
    IF br64(is_r34):
      DPV1(TMP_B(0),TMP_B(2),t1_htz,t1_hw); ADD2_PIV1(db,TMP_B(0),TMP_B(2),delta,enb)
      j=0; WHILE br64(ult32(j,32)): W_SET_I(TMP_B(1),j,DAG_A(W_GET_I(pcb,j),W_GET_I(cb,j))); j=add32(j,1)
      ADD2_PIV1(TMP_B(1),TMP_B(0),TMP_B(2),delta,anb)
  ; Lowered ROM accessors over packed 32-bit/8-bit compile-time ROM tables inside Words 28895..29171:
  ;   ROM_U8(base,nw,i)     := wrap32(LOAD_PACKED_2POW(base,nw,i,5,3,0xFF))
  ;   ROM_PAIR(base,nw,i)   := v=R32_GET(base,nw,i); RETURN (and32(v,0xFF), and32(v>>8,0xFF))
  ;   ROM_TRIPLE(base,nw,i) := v=R32_GET(base,nw,i); RETURN (and32(v,0xFF), and32(v>>8,0xFF), and32(v>>16,0xFF))
  ;   SELECT_SLP_ROM(k)     := sel32/compile-time table select between W14_SLP_ROM (k==14: np1=46, nx=12), W23_SLP_ROM (k==23: np1=61, nx=14), and S0S1_ROM (else: np1=64, nx=21)
  ;   SELECT_SLP_ROM_S0(k)  := sel32/compile-time table select between W14_SLP_ROM (k==14: np0=31, nb=32), W23_SLP_ROM (k==23: np0=36, nb=25), and S0S1_ROM (else: np0=41, nb=32)
  GET_S1_SPLIT(k, ob) [<= 20,480 ops; k in 14..24; uses W14_SLP_ROM(77), W23_SLP_ROM(97), or S0S1_ROM(105)]:
    ; ROMs store precomputed split step pairs (a,b) in S1_PHASE/S0_PHASE order, cross-wire IDs, and output-index maps
    W_COPY32(S0S1_TMP_B, W_B(k))
    (rom,rnw,np1,s1_map,x_map,nx)=SELECT_SLP_ROM(k)
    i=0; WHILE br64(ult32(i,np1)): (ai,bi)=ROM_PAIR(rom,rnw,i); W_SET_I(S0S1_TMP_B,add32(32,i),DAG_X(W_GET_I(S0S1_TMP_B,ai),W_GET_I(S0S1_TMP_B,bi))); i=add32(i,1)
    j=0; WHILE br64(ult32(j,nx)): W_SET_I(S0S1_CROSS_B(k),j, W_GET_I(S0S1_TMP_B,ROM_U8(x_map,2,j))); j=add32(j,1)
    i=0; WHILE br64(ult32(i,32)): idx=ROM_U8(s1_map,2,i); W_SET_I(ob,i, sel32(eq32(idx,0xFF),0x1FFFE,W_GET_I(S0S1_TMP_B,idx))); i=add32(i,1)
  GET_S0_SPLIT(k, ob) [<= 20,480 ops; k in 14..24]:
    W_COPY32(S0S1_TMP_B, W_B(k)); (rom,rnw,np0,s0_map,x_map,nx,nb)=SELECT_SLP_ROM_S0(k)
    j=0; WHILE br64(ult32(j,nx)): W_SET_I(S0S1_TMP_B,ROM_U8(x_map,2,j), W_GET_I(S0S1_CROSS_B(k),j)); j=add32(j,1)
    i=0; WHILE br64(ult32(i,np0)): (ai,bi,di)=ROM_TRIPLE(rom,rnw,i); W_SET_I(S0S1_TMP_B,di,DAG_X(W_GET_I(S0S1_TMP_B,ai),W_GET_I(S0S1_TMP_B,bi))); i=add32(i,1)
    i=0; WHILE br64(ult32(i,nb)): idx=ROM_U8(s0_map,2,i); W_SET_I(ob,i, sel32(eq32(idx,0xFF),0x1FFFE,W_GET_I(S0S1_TMP_B,idx))); i=add32(i,1)
  GET_S0_RET(ob) [<= 1,024 ops]:
    i=0; WHILE br64(ult32(i,29)): W_SET_I(ob,i, or32(add32(256,i)<<1,0)); i=add32(i,1)
    i=0; WHILE br64(ult32(i,3)):  W_SET_I(ob,add32(29,i), or32(add32(407,i)<<1,0)); i=add32(i,1)
  S0W8_EMIT(p11b, ob) [<= 16,384 ops]:
    i=0; WHILE br64(ult32(i,29)): W_SET_I(ob,i, DAG_X(W_GET_I(p11b,and32(add32(i,7),31)), W_GET_I(W_B(8),add32(i,3)))); i=add32(i,1)
    i=29; WHILE br64(ult32(i,32)): W_SET_I(ob,i, W_GET_I(p11b,and32(add32(i,7),31))); i=add32(i,1)
  ENSURE_DPV(j) [<= 8,192 ops]:
    IF br64(eq32(R32_GET(DPV_DONE_MEM,5,j),0)):
      htz=R32_GET(WHINT_TZ_MEM,5,j); hw=R32_GET(WHINT_MEM,5,j); DPV(W_B(j), DPV_B(j), htz, hw); R32_SET(DPV_DONE_MEM,5,j,1)
  BUILD_W(k) [k=8..37 ascending, non-recursive, <= 180,000 ops/k]:
    IF br64(ult32(k,16)): W_COPY32(W_B(k), Y_B(sub32(k,8)))
    ELIF br64(eq32(k,16)): GET_S1_SPLIT(14,TMP_B(0)); ADD2_PIV1(TMP_B(0),W_B(9),DPV_B(9),r16_o,WSPLIT_B(16)); R32_SET(WREM_MEM,1,0,rem16_o); ADD2C_32(WSPLIT_B(16),rem16_o,W_B(16),16)
    ELIF br64(ult32(k,23)):
      j=sub32(k,7); cw=R32_GET(CW_MEM,1,sub32(k,16)); is_p=R32_GET(RPIV_ROM,5,k)
      ; 2-iter argmin over r in (0,1) for (rw, rem) using ADD2C/BEST_R + 14*(j==14 and r==1):
      bc=99999; UNROLL r in (0,1): rm=sub32(cw,r); sc=ADD2C(rm)
        IF br64(eq32(is_p,0)): sc=add32(sc, MIN32(BEST_R(K40[k],4), BEST_R(add32(K40[k],rm),4)))
        IF br64(and32(eq32(j,14),eq32(r,1))): sc=add32(sc,14)
        lt=ult32(sc,bc); bc=sel32(lt,sc,bc); rw=sel32(lt,r,rw); rem=sel32(lt,rm,rem)
      GET_S1_SPLIT(sub32(k,2), TMP_B(0)); ENSURE_DPV(j)
      IF br64(and32(is_p, and32(ne32(rem,0), eq32(ctz32(rem),1)))): ADD2_PIV_CONST_TZ1(TMP_B(0),W_B(j),DPV_B(j),rw,rem,W_B(k))
      ELIF br64(and32(eq32(j,14), eq32(rw,0))): ADD2_PIV_W14(TMP_B(0),W_B(14),DPV_B(14),WSPLIT_B(k)); R32_SET(WREM_MEM,1,sub32(k,16),rem); ADD2C_32(WSPLIT_B(k),rem,W_B(k),k)
      ELIF br64(or32(eq32(j,12),eq32(j,15))): ADD2_PIV1(TMP_B(0),W_B(j),DPV_B(j),rw,WSPLIT_B(k)); R32_SET(WREM_MEM,1,sub32(k,16),rem); ADD2C_32(WSPLIT_B(k),rem,W_B(k),k)
      ELSE: ADD2_PIV(TMP_B(0),W_B(j),DPV_B(j),rw,WSPLIT_B(k)); R32_SET(WREM_MEM,1,sub32(k,16),rem); ADD2C_32(WSPLIT_B(k),rem,W_B(k),k)
    ELIF br64(eq32(k,23)):
      GET_S1_SPLIT(21,TMP_B(0)); S0W8_EMIT(MISC_B(0),TMP_B(1)); w16b=sel32(eq32(m23_o,0),W_B(16),WSPLIT_B(16))
      ADD3_32(TMP_B(0),w16b,TMP_B(1),r23_o,WSPLIT_B(23)); R32_SET(WREM_MEM,1,7,rem23_o); ADD2C_32(WSPLIT_B(23),rem23_o,W_B(23),23)
    ELIF br64(eq32(k,30)): GET_S0_SPLIT(15,TMP_B(1)); ENSURE_DPV(14); ADD4_INTERLEAVED(W_B(28),W_B(23),W_B(15),W_B(14),0,0,32,TMP_B(1),1,DPV_B(14),1,W_B(30))
    ELSE:
      has_s1=ult32(sub32(k,2),25); IF br64(has_s1): GET_S1_SPLIT(sub32(k,2),TMP_B(0))
      IF br64(eq32(sub32(k,15),10)): GET_S0_RET(TMP_B(1)); has_s0=32
      ELIF br64(and32(ult32(13,sub32(k,15)),ult32(sub32(k,15),25))): GET_S0_SPLIT(sub32(k,15),TMP_B(1)); has_s0=sel32(eq32(sub32(k,15),23),25,32)
      ELSE: has_s0=0
      pj=R32_GET(PV_ROM,5,k); b_k=sel32(eq32(pj,sub32(k,7)),sub32(k,16),sub32(k,7)); d_k=sel32(eq32(pj,sub32(k,7)),sub32(k,7),sub32(k,16))
      IF br64(ne32(pj,0)): ENSURE_DPV(pj)
      ADD4_INTERLEAVED(W_B(sub32(k,2)),W_B(b_k),W_B(sub32(k,15)),W_B(d_k),has_s1,TMP_B(0),has_s0,TMP_B(1),ne32(pj,0),DPV_B(pj),0,W_B(k))
  EMIT_WALK_B_40R():
    01  ; Init Y_B(0..7) = input wires 0..255 with Y_B(6)[0..6]=0x1FFFE; init imported D9/D12/D15 from slots 317..406 & mark DPV_DONE[9,12,15]=1
        j=0; WHILE br64(ult32(j,8)): i=0; WHILE br64(ult32(i,32)): W_SET_I(Y_B(j),i, sel32(and32(eq32(j,6),ult32(i,7)),0x1FFFE,(add32(j<<5,i))<<1)); i=add32(i,1); j=add32(j,1)
        i=1; WHILE br64(ult32(i,31)): W_SET_I(DPV_B(9),i,add32(316,i)<<1); W_SET_I(DPV_B(12),i,add32(346,i)<<1); W_SET_I(DPV_B(15),i,add32(376,i)<<1); i=add32(i,1)
        R32_SET(DPV_DONE_MEM,5,9,1); R32_SET(DPV_DONE_MEM,5,12,1); R32_SET(DPV_DONE_MEM,5,15,1)
    02  ; Emit W[8..11], p11_w8 -> MISC_B(0), S0_w8 -> MISC_B(1), and Rounds 8..11 (exact lowered gates matching R8..R11):
        k=8; WHILE br64(ult32(k,12)): BUILD_W(k); k=add32(k,1)
        i=0; WHILE br64(ult32(i,32)): W_SET_I(MISC_B(0),i,DAG_X(W_GET_I(W_B(8),i),W_GET_I(W_B(8),and32(add32(i,11),31)))); i=add32(i,1)
        i=0; WHILE br64(ult32(i,32)): W_SET_I(MISC_B(1),i,DAG_X(W_GET_I(MISC_B(0),and32(add32(i,2),31)),W_GET_I(W_B(8),and32(add32(i,22),31)))); i=add32(i,1)
        W_COPY32(ST_B(3),W_B(8)); W_COPY32(ST_B(7),W_B(8)); W_FLIP(ST_B(3),31); W_FLIP(MISC_B(1),29); W_FLIP(MISC_B(1),18); W_FLIP(MISC_B(1),9) ; fe5=1, fa5=1
        i=0; WHILE br64(ult32(i,32)): W_SET_I(ST_B(6),i,add32(285,i)<<1); i=add32(i,1); ADD2_32(ST_B(6),MISC_B(1),0,ST_B(2)) ; e9, a9
        i=0; WHILE br64(ult32(i,32)): e9i=W_GET_I(ST_B(6),i); e8i=W_GET_I(ST_B(7),i); a9i=W_GET_I(ST_B(2),i); a8i=W_GET_I(ST_B(3),i)
          IF br64(and32(C_val>>i,1)): ch10i=DAG_O(xor32(e9i,1),e8i) ELSE: ch10i=DAG_A(e9i,e8i)
          W_SET_I(MISC_B(2),i,ch10i); W_SET_I(MISC_B(3),i,DAG_A(a9i,a8i)); W_SET_I(MISC_B(4),i,DAG_X(a9i,a8i)); i=add32(i,1)
        S1_WORD(ST_B(6),TMP_B(0)); ADD3_32(TMP_B(0),MISC_B(2),W_B(10),rc,ST_B(5)); W_FLIP(ST_B(5),31) ; t1_10=e10 (fC=1)
        S0_WORD(ST_B(2),TMP_B(0)); ADD3_32(ST_B(5),TMP_B(0),MISC_B(3),0,ST_B(1)) ; a10
        i=0; WHILE br64(ult32(i,32)): W_SET_I(ST_B(8),i,DAG_X(W_GET_I(ST_B(1),i),W_GET_I(ST_B(2),i))) ; p_prev=a10^a9
          dpi=DAG_X(W_GET_I(ST_B(6),i),W_GET_I(ST_B(7),i)); W_SET_I(ST_B(9),i,dpi); W_SET_I(MISC_B(6),i,DAG_X(W_GET_I(ST_B(7),i),DAG_A(W_GET_I(ST_B(5),i),dpi))); i=add32(i,1)
        S1_WORD(ST_B(5),TMP_B(0)); ADD3_32(TMP_B(0),MISC_B(6),W_B(11),r11_o,TMP_B(1)); ADD2C_32(TMP_B(1),rem11_o,ST_B(4),39) ; t1_11=e11 + WHINT[39] (free slot!)
        htz11=R32_GET(WHINT_TZ_MEM,5,39); hw11=R32_GET(WHINT_MEM,5,39)
        i=1; WHILE br64(ult32(i,30)): IF br64(eq32(i,htz11)): dti=hw11 ELSE: dti=DAG_X(W_GET_I(ST_B(4),i),W_GET_I(ST_B(4),add32(i,1)))
          W_SET_I(MISC_B(19),i,dti); i=add32(i,1) ; dt1_11[1..29]
        i=0; WHILE br64(ult32(i,32)): W_SET_I(MISC_B(5),i,DAG_A(W_GET_I(ST_B(8),i),xor32(W_GET_I(MISC_B(4),i),1))); i=add32(i,1) ; q11
        S0_WORD(ST_B(1),TMP_B(0)); ADD3_PIV_MAJ_WORD(ST_B(4),MISC_B(19),TMP_B(0),ST_B(1),MISC_B(5),0,ST_B(0),ST_B(12)) ; a11 + p_cur=a11^a10
    03  ; Main round loop t = 12..34: BUILD_W(t) + argmin(ct,dl,rem) + ROUND_INTERLEAVED + 3-tap conjunction into ACCW_S:
        acc_init=0; t=12; WHILE br64(ult32(t,35)):
          BUILD_W(t); is_p=R32_GET(RPIV_ROM,5,t); has_ws=and32(ult32(15,t),ult32(t,24)); w_use=W_B(t)
          IF br64(eq32(t,14)): ct=2; dl=1; rem=sub32(K40[14],3); ENSURE_DPV(14)
          ELIF br64(is_p): ENSURE_DPV(t); bc=99999; UNROLL c0 in (0,1,2,3): UNROLL d0 in (0,1): rm=sub32(sub32(K40[t],c0),d0); sc=ADD2C(rm); lt=ult32(sc,bc)
            bc=sel32(lt,sc,bc); ct=sel32(lt,c0,ct); dl=sel32(lt,d0,dl); rem=sel32(lt,rm,rem)
          ELSE: bc=99999; UNROLL use_s in (0,1): IF br64(or32(eq32(use_s,0),has_ws)):
              IF br64(use_s): kv=add32(R32_GET(WREM_MEM,1,sub32(t,16)),K40[t]); wb_c=WSPLIT_B(t) ELSE: kv=K40[t]; wb_c=W_B(t)
              UNROLL c0 in (0,1,2,3): UNROLL d0 in (0,1): rm=sub32(sub32(kv,c0),d0); sc=ADD2C(rm); lt=ult32(sc,bc)
                bc=sel32(lt,sc,bc); w_use=sel32(lt,wb_c,w_use); ct=sel32(lt,c0,ct); dl=sel32(lt,d0,dl); rem=sel32(lt,rm,rem)
          tapj=sel32(eq32(t,13),9,sel32(eq32(t,18),28,sel32(eq32(t,28),21,0xFFFF))); tap_iv=sel32(eq32(t,28),0,1)
          ROUND_INTERLEAVED(ST_B(0)..ST_B(7),ST_B(8),ST_B(12),ST_B(9),w_use,ct,dl,rem,eq32(t,34),eq32(t,14),ST_B(10),ST_B(11),MISC_B(18),ST_B(13),eq32(t,33),MISC_B(7),tapj,is_p,DPV_B(t))
          IF br64(ne32(tapj,0xFFFF)): tw=xor32(W_GET(TAPW_S),tap_iv); IF br64(eq32(acc_init,0)): W_SET(ACCW_S,tw); acc_init=1 ELSE: W_SET(ACCW_S,DAG_A(W_GET(ACCW_S),tw))
          ; Rotate state registers (h..a, p_prev, p_cur, D_prev) via W_COPY32 into ST_B(0..9, 12):
          W_COPY32(ST_B(7),ST_B(6)); W_COPY32(ST_B(6),ST_B(5)); W_COPY32(ST_B(5),ST_B(4)); W_COPY32(ST_B(4),ST_B(10))
          W_COPY32(ST_B(3),ST_B(2)); W_COPY32(ST_B(2),ST_B(1)); W_COPY32(ST_B(1),ST_B(0)); W_COPY32(ST_B(0),ST_B(11))
          W_COPY32(ST_B(8),ST_B(12)); W_COPY32(ST_B(12),MISC_B(18)); W_COPY32(ST_B(9),ST_B(13)); t=add32(t,1)
    04  ; Tail W[35..37], Rounds 35..37 (D12=DPV1(t1_35), D15=DPV1(a33), D9=DPV1(V9)), ch38[0..24], X38_lo, z39:
        BUILD_W(35); i=0; WHILE br64(ult32(i,32)): dc=DAG_X(W_GET_I(ST_B(5),i),W_GET_I(ST_B(6),i)); W_SET_I(ST_B(13),i,dc); W_SET_I(TMP_B(1),i,DAG_X(W_GET_I(ST_B(9),i),DAG_A(W_GET_I(ST_B(4),i),dc))); i=add32(i,1)
        W_COPY32(ST_B(9),ST_B(13)); S1_WORD(ST_B(4),TMP_B(0)); T1HG_ADD3_ADDUC(ST_B(7),TMP_B(1),TMP_B(0),W_B(35),cin35,rem35,MISC_B(8)) ; t1_35
        DPV1(MISC_B(8),MISC_B(9),0xFFFF,0); ADD2_PIV1(ST_B(3),MISC_B(8),MISC_B(9),delta35,MISC_B(10)) ; D12, e35
        BUILD_W(36); i=0; WHILE br64(ult32(i,32)): dc=DAG_X(W_GET_I(ST_B(4),i),W_GET_I(ST_B(5),i)); W_SET_I(ST_B(13),i,dc); W_SET_I(TMP_B(1),i,DAG_X(W_GET_I(ST_B(9),i),DAG_A(W_GET_I(MISC_B(10),i),dc))); i=add32(i,1)
        W_COPY32(ST_B(9),ST_B(13)); S1_WORD(MISC_B(10),TMP_B(0)); ADD5_W5_FUSED(ST_B(6),TMP_B(1),TMP_B(0),ST_B(2),W_B(36),r36_o,TMP_B(2)); ADD2C_32(TMP_B(2),rem36_o,MISC_B(11),0xFFFF) ; e36
        BUILD_W(37); i=0; WHILE br64(ult32(i,32)): dc=DAG_X(W_GET_I(MISC_B(10),i),W_GET_I(ST_B(4),i)); W_SET_I(TMP_B(1),i,DAG_X(W_GET_I(ST_B(9),i),DAG_A(W_GET_I(MISC_B(11),i),dc))); i=add32(i,1)
        S1_WORD(MISC_B(11),TMP_B(0)); DPV1(ST_B(1),MISC_B(12),0xFFFF,0); FIRST3_W5(ST_B(5),TMP_B(1),W_B(37),2,TMP_B(2))
        ADD2_PIV1(TMP_B(2),ST_B(1),MISC_B(12),sub32(1,r9),TMP_B(3)); ADD2C_32(TMP_B(3),rem37_o,MISC_B(13),38) ; D15, V9
        DPV1(MISC_B(13),MISC_B(14),R32_GET(WHINT_TZ_MEM,5,38),R32_GET(WHINT_MEM,5,38)); ADD2_PIV1(TMP_B(0),MISC_B(13),MISC_B(14),r9,MISC_B(15)) ; D9, e37
        i=0; WHILE br64(ult32(i,25)): W_SET_I(TMP_B(1),i, DAG_A(xor32(W_GET_I(MISC_B(15),i),1), W_GET_I(MISC_B(10),i))); i=add32(i,1) ; ch38[0..24]
        GET_S0_SPLIT(23,TMP_B(2)); ENSURE_DPV(31); ADD6_PIV_X38_TRUNC(W_B(36),TMP_B(1),TMP_B(2),W_B(22),ST_B(4),W_B(31),DPV_B(31),MISC_B(16)) ; X38_lo[0..24]
        GET_S0_SPLIT(24,TMP_B(2)); ENSURE_DPV(23); ENSURE_DPV(32); ADD5_DUAL_PIV_Z39(W_B(37),TMP_B(2),MISC_B(10),W_B(23),DPV_B(23),W_B(32),DPV_B(32),MISC_B(17)) ; z39
    05  ; Register all 411 output slots into OUT_NID[0..410], OUT_POL[0..410], OUT_ZERO[0..410] (helper SET_OUT(s,w): nid=w>>1; STORE OUT_NID[s]=nid, OUT_POL[s]=sel32(eq32(nid,0xFFFF),0,and32(w,1)), OUT_ZERO[s]=eq32(nid,0xFFFF)):
        i=0; WHILE br64(ult32(i,32)): SET_OUT(i, W_GET_I(MISC_B(11),i)); SET_OUT(add32(32,i), W_GET_I(MISC_B(13),i)) ; e36 (fe5^fa5=0), V9
          SET_OUT(add32(64,i), W_GET_I(ST_B(2),and32(add32(i<<2,i),31))); SET_OUT(add32(96,i), W_GET_I(ST_B(0),i)) ; perm5(a32), Q34
          SET_OUT(add32(128,i), W_GET_I(MISC_B(8),i)); SET_OUT(add32(160,i), W_GET_I(MISC_B(17),i)) ; t1_35, z39
          SET_OUT(add32(192,i), sel32(ult32(i,7),0x1FFFE,W_GET_I(MISC_B(16),sub32(i,7)))); SET_OUT(add32(224,i), W_GET_I(ST_B(1),i)); i=add32(i,1) ; X38<<7, a33
        i=0; WHILE br64(ult32(i,29)): SET_OUT(add32(256,i), W_GET_I(MISC_B(7),and32(add32(add32(i<<2,i),13),31))); i=add32(i,1) ; cap[:29]
        i=0; WHILE br64(ult32(i,32)): SET_OUT(add32(285,i), W_GET_I(MISC_B(15),i)); i=add32(i,1) ; e37
        i=0; WHILE br64(ult32(i,30)): SET_OUT(add32(317,i), W_GET_I(MISC_B(14),add32(i,1))); SET_OUT(add32(347,i), W_GET_I(MISC_B(9),add32(i,1))); SET_OUT(add32(377,i), W_GET_I(MISC_B(12),add32(i,1))); i=add32(i,1)
        i=0; WHILE br64(ult32(i,3)):  SET_OUT(add32(407,i), W_GET_I(MISC_B(7),and32(add32(add32(add32(29,i)<<2,add32(29,i)),13),31))); i=add32(i,1) ; cap[29..31]
        SET_OUT(410, W_GET(ACCW_S))
    06  ; Complete 1-pass dead-root prune (ZERO stack; LIVE[0..175] aliases OUT_CODE[0..175], OLD2NEW[0..2815] aliases REG_OF[0..2815]):
        j=0; WHILE br64(ult32(j,411)): on=LOAD_PACKED_2POW(OUT_NID,26,j,4,4,0xFFFF); IF br64(ne32(on,0xFFFF)): STORE_PACKED_2POW(LIVE,176,on,8,0,1,1); j=add32(j,1)
        idx=n_ops; WHILE br64(ult32(0,idx)): idx=sub32(idx,1); nid=add32(411,idx)
          IF br64(eq32(LOAD_PACKED_2POW(LIVE,176,nid,8,0,1),1)): dw=LOAD_PACKED_2POW(DAG,11200,idx,2,6,0xFFFFFFFFF)
            STORE_PACKED_2POW(LIVE,176,and32(wrap32(dw>>16),0xFFFF),8,0,1,1); STORE_PACKED_2POW(LIVE,176,and32(wrap32(dw),0xFFFF),8,0,1,1)
        wi=0; WHILE br64(ult32(wi,2816)): one-word-store256(add32(REF_BASE,wi),0); one-word-store256(add32(LUSE_BASE,wi),0); one-word-store256(add32(OUT_SLOT_BASE,wi),M256); wi=add32(wi,1)
        j=0; WHILE br64(ult32(j,411)): STORE_PACKED_2POW(OLD2NEW,2816,j,4,4,0xFFFF,j); j=add32(j,1)
        n_live=0; idx=0; WHILE br64(ult32(idx,n_ops)): nid=add32(411,idx)
          IF br64(eq32(LOAD_PACKED_2POW(LIVE,176,nid,8,0,1),1)): dw=LOAD_PACKED_2POW(DAG,11200,idx,2,6,0xFFFFFFFFF)
            op=wrap32(dw>>32); m1=LOAD_PACKED_2POW(OLD2NEW,2816,and32(wrap32(dw>>16),0xFFFF),4,4,0xFFFF); m2=LOAD_PACKED_2POW(OLD2NEW,2816,and32(wrap32(dw),0xFFFF),4,4,0xFFFF)
            nn=add32(411,n_live); STORE_PACKED_2POW(OLD2NEW,2816,nid,4,4,0xFFFF,nn); STORE_PACKED_2POW(DAG,11200,n_live,2,6,0xFFFFFFFFF,or64(or64(op<<32,m1<<16),m2))
            STORE_PACKED_2POW(REF,2816,m1,4,4,0xFFFF,add32(LOAD_PACKED_2POW(REF,2816,m1,4,4,0xFFFF),1)); STORE_PACKED_2POW(LUSE,2816,m1,4,4,0xFFFF,n_live)
            STORE_PACKED_2POW(REF,2816,m2,4,4,0xFFFF,add32(LOAD_PACKED_2POW(REF,2816,m2,4,4,0xFFFF),1)); STORE_PACKED_2POW(LUSE,2816,m2,4,4,0xFFFF,n_live)
            n_live=add32(n_live,1)
          idx=add32(idx,1)
        n_ops=n_live ; exact PH = 40959 live ops (1 dead op pruned)
        j=0; WHILE br64(ult32(j,411)): on=LOAD_PACKED_2POW(OUT_NID,26,j,4,4,0xFFFF)
          IF br64(ne32(on,0xFFFF)): nn=LOAD_PACKED_2POW(OLD2NEW,2816,on,4,4,0xFFFF); STORE_PACKED_2POW(OUT_NID,26,j,4,4,0xFFFF,nn); STORE_PACKED_2POW(OUT_SLOT,2816,nn,4,4,0xFFFF,j)
            STORE_PACKED_2POW(REF,2816,nn,4,4,0xFFFF,add32(LOAD_PACKED_2POW(REF,2816,nn,4,4,0xFFFF),1)); STORE_PACKED_2POW(BORN_OUT,26,j,4,4,0xFFFF,sel32(ult32(nn,411),0xFFFF,sub32(nn,411)))
          ELSE: STORE_PACKED_2POW(BORN_OUT,26,j,4,4,0xFFFF,0xFFFF)
          j=add32(j,1)
        wi=0; WHILE br64(ult32(wi,176)): one-word-store256(add32(OUT_CODE_BASE,wi),0); wi=add32(wi,1) ; clear aliased LIVE before Pass 2!

B.2.3 PASS 2 — COMPLETE ZERO-MOVE BEST-FIT REGISTER ALLOCATOR & PASS 3 FLIP EMISSION (<= 545,636,384 primitives):
  ; Branchless 411-bit free-slot bitmap over two 256-bit words (free_lo_mask: 0..255, free_lo_mask2: 256..410; max cap shl256 = 6,137 <= K; ZERO sorted()):
  ;   FLM_SET(r) [7 ops]: m=shl256(1,and32(r,255)); lo=ult32(r,256); free_lo_mask=sel256(lo,or256(free_lo_mask,m),free_lo_mask); free_lo_mask2=sel256(lo,free_lo_mask2,or256(free_lo_mask2,m))
  ;   FLM_CLR(r) [8 ops]: nm=not256(shl256(1,and32(r,255))); lo=ult32(r,256); free_lo_mask=sel256(lo,and256(free_lo_mask,nm),free_lo_mask); free_lo_mask2=sel256(lo,free_lo_mask2,and256(free_lo_mask2,nm))
  ;   FLM_TEST(r)[6 ops]: RETURN ne256(and256(sel256(ult32(r,256),free_lo_mask,free_lo_mask2), shl256(1,and32(r,255))), 0)
  01  free_lo_mask=0; free_lo_mask2=0; fhi_len=0; next_reg=411; j=0
  02  WHILE br64(ult32(j, 411)): STORE_PACKED_2POW(REG_OF,2816,j,4,4,0xFFFF,j); jj=j; j=add32(j,1); IF br64(eq32(LOAD_PACKED_2POW(REF,2816,jj,4,4,0xFFFF),0)): FLM_SET(jj) ; <= 20,000 ops
  03  idx=0; WHILE br64(ult32(idx, n_ops)):                                  ; <= 44,000 iters, <= 12,400 ops/iter
        nid=add32(411,idx); dw=LOAD_PACKED_2POW(DAG,11200,idx,2,6,0xFFFFFFFFF)
        op=wrap32(dw>>32); in1=and32(wrap32(dw>>16),0xFFFF); in2=and32(wrap32(dw),0xFFFF)
        r1=LOAD_PACKED_2POW(REG_OF,2816,in1,4,4,0xFFFF); r2=LOAD_PACKED_2POW(REG_OF,2816,in2,4,4,0xFFFF)
        c1=sub32(LOAD_PACKED_2POW(REF,2816,in1,4,4,0xFFFF),1); STORE_PACKED_2POW(REF,2816,in1,4,4,0xFFFF,c1)
        IF br64(eq32(c1,0)): IF br64(ult32(r1,411)): FLM_SET(r1) ELSE: STORE_PACKED_2POW(FREE_HI,103,fhi_len,4,4,0xFFFF,r1); fhi_len=add32(fhi_len,1)
        c2=sub32(LOAD_PACKED_2POW(REF,2816,in2,4,4,0xFFFF),1); STORE_PACKED_2POW(REF,2816,in2,4,4,0xFFFF,c2)
        IF br64(eq32(c2,0)): IF br64(ult32(r2,411)): FLM_SET(r2) ELSE: STORE_PACKED_2POW(FREE_HI,103,fhi_len,4,4,0xFFFF,r2); fhi_len=add32(fhi_len,1)
        os=LOAD_PACKED_2POW(OUT_SLOT,2816,nid,4,4,0xFFFF)
        IF br64(ne32(os,0xFFFF)): IF NOT br64(FLM_TEST(os)): HALT; dst=os; FLM_CLR(os)
        ELSE: lu=LOAD_PACKED_2POW(LUSE,2816,nid,4,4,0xFFFF); best_r=0xFFFF; best_bo=0xFFFF; r=0
          WHILE br64(ult32(r,411)):                                          ; 411 iters * 27 ops + 3 = 11,100 <= 12,000 ops
            IF br64(FLM_TEST(r)): bo=LOAD_PACKED_2POW(BORN_OUT,26,r,4,4,0xFFFF); ok=and32(ult32(lu,bo),ult32(bo,best_bo)); best_r=sel32(ok,r,best_r); best_bo=sel32(ok,bo,best_bo)
            r=add32(r,1)
          IF br64(ne32(best_r,0xFFFF)): dst=best_r; FLM_CLR(best_r)
          ELSE: IF br64(ult32(0,fhi_len)): fhi_len=sub32(fhi_len,1); dst=LOAD_PACKED_2POW(FREE_HI,103,fhi_len,4,4,0xFFFF)
                ELSE: dst=next_reg; next_reg=add32(next_reg,1); IF NOT br64(ult32(next_reg,2049)): HALT
        STORE_PACKED_2POW(REG_OF,2816,nid,4,4,0xFFFF,dst)
        instr=or32(or32(op<<30,and32(dst,1023)<<20),or32(and32(r1,1023)<<10,and32(r2,1023))); STORE_PACKED_2POW(OUT_CODE,5120,idx,3,5,0xFFFFFFFF,instr)
        STORE_PACKED_2POW(EXT_D,160,idx,8,0,1,dst>>10); STORE_PACKED_2POW(EXT_1,160,idx,8,0,1,r1>>10); STORE_PACKED_2POW(EXT_2,160,idx,8,0,1,r2>>10); idx=add32(idx,1)
  04  PASS 3 (EMIT_FLIPS, 411 iters * 36 ops <= 16,384 ops):
        nf=0; j=0; WHILE br64(ult32(j,411)):
          IF br64(eq32(LOAD_PACKED_2POW(OUT_POL,26,j,4,4,0xFFFF),1)): STORE_PACKED_2POW(FLIP_CODE,32,nf,3,5,0xFFFFFFFF,j); nf=add32(nf,1)
          j=add32(j,1)
  05  Result in place at words 0..5599 (179,200 B): static straight-line native WALK_STEP_32 (mode=32) or WALK_STEP_1 (mode=1)

B.2.4 EXACT WORST-CASE PRIMITIVE BOUND DERIVATION (preproc_compile_K = 2 * 2^30 = 2147483648):
  Pass 0 (INIT + scalar plan + 1 COMPRESS40):    <=     115,000 <=     131,072
  Pass 1 (EMIT_WALK_B_40R + 1-pass prune):       <=  25,000,000 <=  33,554,432
  Pass 2 (ALLOC_PASS2: 20,000 + 44,000*12,400):  <= 545,620,000 <= 545,620,000
  Pass 3 (EMIT_FLIPS: 411*36 + 3):               <=      14,799 <=      16,384
  TOTAL PER INVOCATION:                          <= 579,321,888 <= 1,073,741,824 = 2^30 (> 1.85x headroom)
  PHASE O2 (mode=32) + PHASE R0 (mode=1):        <= 2 * 2^30    = 2147483648  (max cap 6,137 <= 6,375 = K)
```

### B.3 Phase W: Online 32-Lane Walk-B Search, One-Hot Ring, Direct `tid`-Indexed 32-Bit `TABLE` + `MATCHES`, and Exhibited `MID_LOOP` (`1,048,320` B Aligned RAM)

All helper subroutines (`_trail_seed_y8`, `_ret_words`, `_set_lane_32`, `EXTRACT_U13_TAG`, `INIT_ONLINE_RAM`, `MID_LOOP`) are explicitly exhibited below in capped operations. Notice two critical invariants:
1. `REG32[0..174]` packs 8 x 32-bit planes per aligned 256-bit word (`R[r]` resides at fixed word `REG32[r // 8]`, fixed bit offset `32 * (r mod 8)`). Extracting a 32-bit operand is a 0-gate fixed wire slice; writing `R[d]` reads `REG32[d // 8]`, splices the 32-bit result at its compile-time fixed bit offset (0-gate wiring), and stores `REG32[d // 8]` (`kernel_ld256 = (3*40959 + 205 + 1) * B_int = 123083 * B_int`, `kernel_st256 = (40959 + 205) * B_int = 41164 * B_int`, cap `0`).
2. `TABLE[0..212007]` (`26,501` aligned 256-bit words = `848,032 B`, zero-initialized = empty) is indexed **directly by trail ID `cur_tid`** (`0 <= cur_tid < 212,008`), storing `tag_enc = sel32(eq32(tag, 0), 1, tag)` (guaranteed nonzero!). Therefore scanning `tid_a = 0 .. next_tid - 1` skips empty slots automatically (`ptag == 0 != tag_enc`) and records the **exact** trail-ID pair `(cur_tid << 32) | tid_a` into `MATCHES`. Checking `IF NOT br64(ult32(next_tid, 212008)): GOTO END_W` guarantees every assigned trail ID fits in `TABLE` (`next_tid` starts at `32` and increments on every finished DP and `<= CMAX = 7` cut restarts, so at least `TMAX = 212,008 - 32 - 7 = 211969` finished DPs are guaranteed to fit).

```text
EXHIBITED PHASE W HELPER SUBROUTINES (all charged in table_and_init_K / mid_loop_K; max single-op cap vsh256 = 6,137 <= K):
  _trail_seed_y8(seed0[0..7], tid) -> y[0..7] [2 ops]:
    y[0] = xor32(seed0[0], tid); y[1..5] = seed0[1..5]; y[6] = and32(seed0[6], 0xFFFFFF80); y[7] = seed0[7]; RETURN y[0..7]

  _ret_words(y[0..7]) -> (s0c_perm, e37, d9, d12, d15) [<= 51 ops, fixed shifts/rotates = 0; d9/d12/d15 masked strictly to 30 bits]:
    ; Unperm5(y[2]): u = and32(y[2], 0x01010101); UNROLL r=1..7: u = or32(u, and32(ror32(y[2], (12*r)&31), 0x01010101<<r))  (15 ops)
    ; s0c = xor32(xor32(xor32(ror32(u,2), ror32(u,13)), ror32(u,22)), and32(ror32(u,2), 0x40000108))                         (4 ops)
    ; s0c_perm = and32(ror32(s0c, 13), 0x01010101); UNROLL r=1..7: s0c_perm = or32(s0c_perm, and32(ror32(s0c, (4*r+13)&31), 0x01010101<<r)) (15 ops)
    ; e37 = add32(add32(S1_32(xor32(y[0], FL_CONST)), y[1]), R9_CONST)                                                        (5 ops)
    ; d9 = and32(xor32(y[1], y[1]>>1)>>1, 0x3FFFFFFF); d12 = and32(xor32(y[4], y[4]>>1)>>1, 0x3FFFFFFF); d15 = and32(xor32(y[7], y[7]>>1)>>1, 0x3FFFFFFF) (6 ops)

  _set_lane_32(lmask, y[0..7]) [<= 11,200 nonzero-gate / <= 17,000 total ops <= 20,480, rolled 410-plane branchless lane injection on REG32[0..174]]:
    ; Helper INJECT32(base_r, nbits, wval, lmask, nlmask):
    ;   i = 0; WHILE br64(ult32(i, nbits)):
    ;     r = add32(base_r, i); pw = LOAD_PACKED_2POW(REG32, 175, r, 3, 5, 0xFFFFFFFF)
    ;     bit = ne32(and32(wval, 1), 0); wval = wval >> 1
    ;     nv = sel32(bit, or32(pw, lmask), and32(pw, nlmask)); STORE_PACKED_2POW(REG32, 175, r, 3, 5, 0xFFFFFFFF, nv); i = add32(i, 1)
    01  nlmask = not32(lmask); (s0c_p, e37, d9, d12, d15) = _ret_words(y[0..7])
    02  UNROLL j = 0..7: INJECT32(32*j, 32, y[j], lmask, nlmask)             ; 256 planes R[0..255]
    03  INJECT32(256, 29, s0c_p, lmask, nlmask); INJECT32(285, 32, e37, lmask, nlmask)
    04  INJECT32(317, 30, d9, lmask, nlmask); INJECT32(347, 30, d12, lmask, nlmask); INJECT32(377, 30, d15, lmask, nlmask)
    05  INJECT32(407, 3, s0c_p >> 29, lmask, nlmask)                         ; total 410 planes (<= 17,000 <= 20,480 total ops incl. 0-gate)

  EXTRACT_U13_TAG(lmask) -> (u13, tag) [<= 200 ops, fixed wire slices from REG32[8..19]]:
    01  u13 = 0
    02  UNROLL b = 0..8:  u13 = or32(u13, ne32(and32(R[64 + b],  lmask), 0) << (b + 4)) ; Y[2][0..8] -> bits 4..12 of u13
    03  UNROLL b = 0..3:  u13 = or32(u13, ne32(and32(R[124 + b], lmask), 0) << b)       ; Y[3][28..31] -> bits 0..3 of u13
    04  tag = 0
    05  UNROLL b = 0..31: tag = or32(tag, ne32(and32(R[128 + b], lmask), 0) << b)       ; Y[4][0..31] -> 32-bit tag
    06  RETURN (u13, tag)

  INIT_ONLINE_RAM() [<= 700,000 ops, charged in table_and_init_K]:
    01  wi = 0; WHILE br64(ult32(wi, 26501)): one-word-store256(add32(TABLE_BASE, wi), 0); wi = add32(wi, 1)
    02  wi = 0; WHILE br64(ult32(wi, 16)):    one-word-store256(add32(AGE_BASE, wi), 0); wi = add32(wi, 1)
    03  wi = 0; WHILE br64(ult32(wi, 128)):   one-word-store256(add32(MATCHES_BASE, wi), 0); wi = add32(wi, 1)
    04  wi = 0; WHILE br64(ult32(wi, 175)):   one-word-store256(add32(REG32_BASE, wi), 0); wi = add32(wi, 1)
    05  ln = 0; WHILE br64(ult32(ln, 32)): STORE_PACKED_2POW(LANE_TID, 4, ln, 3, 5, 0xFFFFFFFF, ln); ln = add32(ln, 1)
    06  next_tid = 32; t_cnt = 0; m_cnt = 0; h1_cnt = (0,0); h1_lanes = (0,0); h2_cnt = 0; cuts = 0
    07  s256 = independent-uniform-random256(); unpack fixed 32-bit slices seed0[0..7]; seed0[6] = and32(seed0[6], 0xFFFFFF80)
    08  ln = 0; WHILE br64(ult32(ln, 32)): _set_lane_32(shl32(1, ln), _trail_seed_y8(seed0, ln)); ln = add32(ln, 1)

  MID_LOOP(chunk) [<= 380 ops/chunk + <= 20,480 ops/cut; charged in mid_loop_K = B_mid * 1024 + (CMAX + 1) * 20480 = B_mid * 1024 + 8 * 20480]:
    01  (b_rem_lo, b_rem_hi) = SUB128_C(b_rem_lo, b_rem_hi, chunk)            ; 3 ops
    02  IF br64(and64(eq64(b_rem_lo, 0), eq64(b_rem_hi, 0))): GOTO END_W      ; 4 ops
    03  UNROLL w = 0..15 (16 aligned 256-bit words AGE_128[w]; lanes 2w and 2w+1 at fixed 128-bit wire slices):
          aw = one-word-load256(AGE_BASE + w)                                 ; 0 gates (fixed compile-time address)
          (alo, ahi) = ADD128_C(alo, ahi, chunk); (blo, bhi) = ADD128_C(blo, bhi, chunk) ; 6 ops
          cut0 = NOT ULT128(alo, ahi, C_AGE_LO, C_AGE_HI); cut1 = NOT ULT128(blo, bhi, C_AGE_LO, C_AGE_HI) ; 10 ops (incl. 2 not1)
          IF br64(cut0): cuts = add32(cuts, 1); IF br64(ult32(7, cuts)): GOTO END_W
            IF NOT br64(ult32(next_tid, 212008)): GOTO END_W
            nt = next_tid; next_tid = add32(next_tid, 1); STORE_PACKED_2POW(LANE_TID, 4, 2*w, 3, 5, 0xFFFFFFFF, nt)
            alo = 0; ahi = 0; _set_lane_32(1 << (2*w), _trail_seed_y8(seed0, nt))
          IF br64(cut1): cuts = add32(cuts, 1); IF br64(ult32(7, cuts)): GOTO END_W
            IF NOT br64(ult32(next_tid, 212008)): GOTO END_W
            nt = next_tid; next_tid = add32(next_tid, 1); STORE_PACKED_2POW(LANE_TID, 4, 2*w+1, 3, 5, 0xFFFFFFFF, nt)
            blo = 0; bhi = 0; _set_lane_32(1 << (2*w+1), _trail_seed_y8(seed0, nt))
          one-word-store256(AGE_BASE + w, pack256(alo, ahi, blo, bhi))        ; 0 gates (fixed wire concat + store)
    04  is_fin = ULT128(b_rem_lo, b_rem_hi, 1099511627776, 0)
        chunk_hi = sel32(is_fin, wrap32(b_rem_lo >> 8), 0); chunk = sel64(is_fin, b_rem_lo, 1099511627776)

PHASE_W_MAIN()  [B_int = 10579422775268554687500000000000000000 batches, B_ring_turns = 41325870215892791748046875000000000, B_mid = 9621928961922598944056518]:
  01  INIT_ONLINE_RAM()
  02  ring = 1; ic = 0; chunk_hi = 0; chunk = 1099511627776; (b_rem_lo, b_rem_hi) = B_int
  03  TOP_W:
  04    WALK_STEP_32(REG32[0..174])                                           ; PH = 40959 width-32 ops (31,694 xor32, 7,102 and32, 2,163 or32, 4,647 not32)
  05    a16 = or16(R[410] & 0xFFFF, R[410] >> 16)                             ; 1 or16 (16)
  06    a8  = or8(a16 & 0xFF, a16 >> 8)                                       ; 1 or8 (8)
  07    f1  = OR_{k=0..7} ((a8 >> k) & 1)                                   ; 7 or1 (7)
  08    ring = fixed_rotate256(ring, 1); f2 = bit0(ring)                      ; 0 gates (fixed-rotate256 + wiring)
  09    flag = or1(f1, f2)                                                    ; 1 or1 (1)
  10    PC = select64(flag, SLOW_W, TOP_W)                                    ; 1 select64 (192) -> exact 224 hot gates/batch!
  11  SLOW_W:
  12    IF select64(f1, 1, 0):                                                ; branch on Stage-1 tap hit (<= H1_CAP + 1)
  13      (h1_lo, h1_hi) = ADD128_1(h1_lo, h1_hi)                             ; 2 add64, 1 eq64
  14      IF select64(ULT128(H1_CAP_LO, H1_CAP_HI, h1_lo, h1_hi), 1, 0): HALT ; 1 eq64, 2 ult64, 2 select64 (program-enforced H1_CAP guard)
  15      mask = R[410]
  16      WHILE select64(ne32(mask, 0), 1, 0):                                ; <= H1_LANES_CAP + 1 entries + <= H1_CAP exits (event H1_CAP+1 halts at line 14; exit select64 in h1_hdr_sel64!)
  17        (hl_lo, hl_hi) = ADD128_1(hl_lo, hl_hi)                           ; 2 add64, 1 eq64
  18        IF select64(ULT128(HL_CAP_LO, HL_CAP_HI, hl_lo, hl_hi), 1, 0): HALT ; 1 eq64, 2 ult64, 2 select64 (H1_LANES_CAP guard)
  19        ln = ctz32(mask); lmask = shl32(1, ln); mask = xor32(mask, lmask) ; 1 ctz32, 1 vsh32, 1 xor32
  20        z = and32(R[0], lmask); UNROLL p in (1..63, 73..95): z = or32(z, and32(R[p], lmask)) ; exact 87 and32 + 86 or32
  21        IF select64(eq32(z, 0), 1, 0):                                    ; <= H2_CAP + 1 = 400001 (charged in table_and_init_K)
  22          h2_cnt = add32(h2_cnt, 1); IF br64(ult32(400000, h2_cnt)): HALT ; program-enforced H2_CAP = 400000 guard
  23          (u13, tag) = EXTRACT_U13_TAG(lmask)
  24          IF br64(ult32(u13, 4491)):                                      ; exact DP hit!
  25            tag_enc = sel32(eq32(tag, 0), 1, tag)                         ; nonzero encoded tag (1..2^32-1)
  26            cur_tid = LOAD_PACKED_2POW(LANE_TID, 4, ln, 3, 5, 0xFFFFFFFF)
  27            IF NOT br64(ult32(cur_tid, 212008)): GOTO END_W
  28            tid_a = 0; WHILE br64(ult32(tid_a, next_tid)):                ; scan 0..next_tid-1 (<= N_SLOTS*(N_SLOTS+1)/2 total iters)
  29              ptag = LOAD_PACKED_2POW(TABLE, 26501, tid_a, 3, 5, 0xFFFFFFFF)
  30              IF br64(and32(eq32(ptag, tag_enc), ult32(m_cnt, 512))):
  31                STORE_PACKED_2POW(MATCHES, 128, m_cnt, 2, 6, 0xFFFFFFFFFFFFFFFF, or64(cur_tid << 32, tid_a))
  32                m_cnt = add32(m_cnt, 1)
  33              tid_a = add32(tid_a, 1)
  34            STORE_PACKED_2POW(TABLE, 26501, cur_tid, 3, 5, 0xFFFFFFFF, tag_enc) ; direct tid indexing!
  35            t_cnt = add32(t_cnt, 1)
  36            IF NOT br64(ult32(next_tid, 212008)): GOTO END_W           ; guarantees >= TMAX = 211969 finished DPs fit!
  37            new_tid = next_tid; next_tid = add32(next_tid, 1)
  38            STORE_PACKED_2POW(LANE_TID, 4, ln, 3, 5, 0xFFFFFFFF, new_tid)
  39            aw = one-word-load256(add32(AGE_BASE, ln >> 1))
  40            aw = sel256(and32(ln, 1), and256(aw, M128_LO), and256(aw, M128_HI)); one-word-store256(add32(AGE_BASE, ln >> 1), aw)
  41            _set_lane_32(lmask, _trail_seed_y8(seed0, new_tid))
  42    IF select64(f2, 1, 0):                                                ; ring turn every 256 batches (B_ring_turns = 41325870215892791748046875000000000)
  43      ic = add32(ic, 1)                                                   ; 1 add32
  44      IF select64(eq32(ic, chunk_hi), 1, 0): MID_LOOP(chunk)              ; every 2^40 batches (B_mid = 9621928961922598944056518, charged in mid_loop_K)
  45    PC = select64(1, TOP_W, TOP_W)                                        ; return to TOP_W (charged in ring_turn_br_sel64 & h1_hdr_sel64)
  46  END_W:  ; TABLE, REG32, LANE_META, WALK_STEP_32 are now dead; only CTRL (incl. m_cnt, out_pols), MATCHES[0..m_cnt-1], seed0 survive (14,368 B)!
```

### B.4 Phase R0 & Phase R: Recompiled `WALK_STEP_1`, Exhibited Fisher-Yates Shuffle, Monotonic `r_steps` `256`-Step Burst-Alternating Stop-at-Mini-DP (`R_MINI_CAP = 200000`), Exhibited `PINPOINT_MERGE`, Exhibited Static `RecProg`, and Unconditional Single-Check 256-Bit Verification + Output (`1,013,472` B RAM)

Every subroutine in Phase R is completely exhibited below with zero unguarded loops, zero unsigned underflow, exact bit-masked rejection sampling in `FISHER_YATES_SHUFFLE`, and 30-bit masked `d9, d12, d15` in `PACK_R_BASE`:
- **Monotonic `r_steps` burst accounting**: `r_steps` starts at `0`, is checked **before** entering each burst (`IF ULT128(R_STEPS_M256, r_steps): BREAK` where `R_STEPS_M256 = R_STEPS - 256 = 449304476523555982202026675714003968`), and increments by the compile-time constant `+256` on **every** burst exit. All burst loop control predicates use 1-bit `not1`/`and1` (`0` `eq32`, exact `5 and1` + `4 not1` per burst), and the `<= M_CAP = 512` terminal `WHILE`-exit condition evaluations (`1 eq64, 2 ult64, 2 sel64, 3 and1, 3 not1` each, including pairs entered after `r_steps == R_STEPS`) are explicitly charged via `(R_BURSTS + M_CAP)` in `phase_r_burst_{eq64,ult64,sel64,and1,not1}`.
- **Global program-enforced `r_mini_cnt <= R_MINI_CAP = 200000` guard**: Checked **before** scanning the partner mini-DP buffer `MINI_{1-side}` (`<= 12,800` aligned words), guaranteeing `phase_r_minidp_K <= (R_MINI_CAP + 1) * (K_MINI * 16 + 256) + M_CAP * 200000 + 10000000 = 41123805056` (`mean r_mini_cnt ~ 87,680`, so `R_MINI_CAP = 200,000` is `> 360 sigma` above the mean -> overflow `< 10^-1000`).
- **Exhibited `PINPOINT_MERGE` with dedicated width-typed per-step + per-invocation terminal categories**: Checked via monotonic `seg_steps < SEG_CAP = 4883744310038651980456811692543525` **before** every `WALK_STEP_1` call; across all `<= M_CAP = 512` invocations (including invocations entered after `seg_steps == SEG_CAP`), every per-step operation (`<= SEG_CAP` successful `STEP1_SEG` steps) AND every non-step/terminal/exit/failing-guard evaluation (`<= 3 eq256, 0 add64, <= 3 eq64, <= 6 ult64, <= 10 sel64, <= 4 not1` per invocation) is explicitly bounded and charged via `(SEG_CAP + 4 * M_CAP)` in `pinpoint_eq256`, `pinpoint_add64`, `pinpoint_eq64`, `pinpoint_ult64`, `pinpoint_sel64`, and `pinpoint_not1`.
- **Unconditional `HALT` after single 6-`COMPRESS40` verification**: Guarantees `<= 6` final compressions in `target_compressions` strictly by control flow!

```text
EXHIBITED PHASE R HELPER SUBROUTINES (all charged in phase_r_minidp_K except WALK_STEP_1 / pinpoint_* / target_compressions):
  FISHER_YATES_SHUFFLE(MATCHES, m_cnt) [<= 750,000 total ops incl. 0-gate (covered in +10,000,000); tight power-of-2 bitmask -> Pr[accept] >= 1/2/try, Pr[any fallback] <= 511*2^-80 < 2^-71]:
    01  IF br64(ult32(m_cnt, 2)): RETURN
    02  i = sub32(m_cnt, 1)
    03  WHILE br64(ult32(0, i)):                                              ; <= 511 iterations
    04    m = i; m = or32(m, m>>1); m = or32(m, m>>2); m = or32(m, m>>4); m = or32(m, m>>8) ; smallest (2^k - 1) >= i -> Pr[cand <= i] >= 1/2!
    05    j = 0; got = 0; tr = 0; r256 = 0
    06    WHILE br64(and32(eq32(got, 0), ult32(tr, 80))):                     ; cap 80 tries -> Pr[fail] <= 2^-80 per i
    07      IF br64(eq32(and32(tr, 15), 0)): r256 = independent-uniform-random256() ; 0 gates (16 x 9-bit slices per draw)
    08      cand = and32(wrap32(r256), m); r256 = r256 >> 9                   ; uniform on 0..m (fixed shift = 0)
    09      ok = ult32(cand, add32(i, 1)); j = sel32(ok, cand, j); got = sel32(ok, 1, got); tr = add32(tr, 1)
    10    ; Deterministic fallback j = 0 only if tr == 80 (Pr[any fallback across all i] <= 511 * 2^-80 < 2^-71)
    11    ai = LOAD_PACKED_2POW(MATCHES, 128, i, 2, 6, 0xFFFFFFFFFFFFFFFF)
    12    aj = LOAD_PACKED_2POW(MATCHES, 128, j, 2, 6, 0xFFFFFFFFFFFFFFFF)
    13    STORE_PACKED_2POW(MATCHES, 128, i, 2, 6, 0xFFFFFFFFFFFFFFFF, aj)
    14    STORE_PACKED_2POW(MATCHES, 128, j, 2, 6, 0xFFFFFFFFFFFFFFFF, ai)
    15    i = sub32(i, 1)

  PACK_R_BASE(y[0..7]) -> (w0, w1) [<= 100 ops; d9/d12/d15 already masked to 30 bits in _ret_words]:
    01  (s0c_p, e37, d9, d12, d15) = _ret_words(y[0..7])
    02  w0 = or256(y[0], y[1]<<32, y[2]<<64, y[3]<<96, y[4]<<128, y[5]<<160, y[6]<<192, y[7]<<224) ; 7 or256 (Y[0..7] -> bits 0..255)
    03  w1 = or256(and32(s0c_p, 0x1FFFFFFF), e37<<29, d9<<61, d12<<91, d15<<121, (s0c_p>>29)<<151) ; 5 or256 (retained bits 256..409, zero overlap!)
    04  RETURN (w0, w1)

  TEST_MINIDP_U100(Y256) -> (is_mini, is_full) [11 ops, fixed wire slices from Y256 = R_BASE[0]]:
    01  z79 = or32(or32(Y[0], Y[1]), Y[2] >> 17)                              ; 2 or32
    02  u21 = or32(and32(Y[2], 0x1FFFF) << 4, Y[3] >> 28)                     ; 1 and32, 1 or32
    03  ok79 = eq32(z79, 0)                                                   ; 1 eq32
    04  is_mini = and32(ok79, ult32(u21, 1437120))                         ; 1 ult32, 1 and32 (320 * 4491 = 1437120)
    05  is_full = and32(ok79, ult32(u21, 4491))                               ; 1 ult32, 1 and32 (4491)
    06  RETURN (is_mini, is_full)

  RECPROG_X38(Y256) -> X38_full [static straight-line 32-bit, 639 nonzero-gate ops / <= 1,100 total ops incl. 0-gate rotates/shifts/nots (full rec1ret = 52,380 gates, 0 sub32; covered in M_CAP*200,000)]:
    01  Unpack Y[0..7] from fixed 32-bit slices of Y256; W[0..7] = W_PRE[0..7] (compile-time constants); W[8..15] = Y[0..7]
    02  UNROLL t = 16..38: W[t] = add32(add32(add32(s1_32(W[t-2]), W[t-7]), s0_32(W[t-15])), W[t-16])
    03  (a,b,c,d,e,f,g,h) = ST8_CONST (compile-time constants after Round 7 of B_1)
    04  UNROLL t = 8..37: t1 = add32(add32(add32(add32(h, S1_32(e)), CH_32(e,f,g)), K40[t]), W[t])
          IF t < 34: t2 = add32(S0_32(a), MJ_32(a,b,c)); (h,g,f,e,d,c,b,a) = (g,f,e, add32(d,t1), c,b,a, add32(t1,t2))
          ELSE: (h,g,f,e,d,c,b,a) = (g,f,e, add32(d,t1), c,b,a, a)
    05  X38_full = add32(add32(e34, and32(not32(e37), e35)), W[38])
    06  RETURN X38_full

  PINPOINT_MERGE(prev_a, prev_b, hit_Y) -> (found, pa256, pb256) [<= M_CAP = 512 calls; <= SEG_CAP = 4883744310038651980456811692543525 successful steps; non-step/terminal ops/call <= 3 eq256, 0 add64, 3 eq64, 6 ult64, 10 sel64, 4 not1, all covered by (SEG_CAP + 4*M_CAP)]:
    ; Helper STEP1_SEG(x256) -> (ok, nx256):
    ;   IF NOT select64(ULT128(seg_lo, seg_hi, SEG_CAP_LO, SEG_CAP_HI), 1, 0): RETURN (0, x256)  ; 1 eq64, 2 ult64, 2 select64
    ;   (seg_lo, seg_hi) = ADD128_1(seg_lo, seg_hi)                                               ; 2 add64, 1 eq64
    ;   WALK_STEP_1(R_BASE[0..5])                                                                 ; in phase_r_xor1..not1
    ;   RETURN (1, R_BASE[0])
    01  (R_BASE[0], R_BASE[1]) = PACK_R_BASE(prev_a); la = (0,0); cur = prev_a
    02  WHILE select64(NOT EQ256_W(cur, hit_Y), 1, 0):                        ; Loop 1: per step <= 1 eq256, 4 add64, 3 eq64, 2 ult64, 5 sel64
          (ok, cur) = STEP1_SEG(cur); IF NOT select64(ok, 1, 0): RETURN (0, 0, 0)
          la = ADD128_1(la)
    03  (R_BASE[0], R_BASE[1]) = PACK_R_BASE(prev_b); lb = (0,0); cur = prev_b
    04  WHILE select64(NOT EQ256_W(cur, hit_Y), 1, 0):                        ; Loop 2: per step <= 1 eq256, 4 add64, 3 eq64, 2 ult64, 5 sel64
          (ok, cur) = STEP1_SEG(cur); IF NOT select64(ok, 1, 0): RETURN (0, 0, 0)
          lb = ADD128_1(lb)
    05  (SAVE_A[0], SAVE_A[1]) = PACK_R_BASE(prev_a); (SAVE_B[0], SAVE_B[1]) = PACK_R_BASE(prev_b)
    06  (R_BASE[0], R_BASE[1]) = (SAVE_A[0], SAVE_A[1])                       ; Loop 3: per step <= 4 add64, 4 eq64, 4 ult64, 6 sel64 (all <= ledger 4,4,4,8!)
        WHILE select64(ULT128(lb_lo, lb_hi, la_lo, la_hi), 1, 0):
          (ok, _) = STEP1_SEG(R_BASE[0]); IF NOT select64(ok, 1, 0): RETURN (0, 0, 0)
          lb = ADD128_1(lb)
        (SAVE_A[0], SAVE_A[1]) = (R_BASE[0], R_BASE[1])
        (R_BASE[0], R_BASE[1]) = (SAVE_B[0], SAVE_B[1])
        WHILE select64(ULT128(la_lo, la_hi, lb_lo, lb_hi), 1, 0):
          (ok, _) = STEP1_SEG(R_BASE[0]); IF NOT select64(ok, 1, 0): RETURN (0, 0, 0)
          la = ADD128_1(la)
        (SAVE_B[0], SAVE_B[1]) = (R_BASE[0], R_BASE[1])
    07  IF select64(EQ256_W(SAVE_A[0], SAVE_B[0]), 1, 0): RETURN (0, 0, 0)
    08  WHILE 1:                                                              ; Loop 4: 2 steps/iter -> <= 0.5 eq256, 2 add64, 2 eq64, 2 ult64, 4 sel64 per step
          pa256 = SAVE_A[0]; pb256 = SAVE_B[0]
          (R_BASE[0], R_BASE[1]) = (SAVE_A[0], SAVE_A[1]); (ok, na) = STEP1_SEG(pa256); IF NOT select64(ok, 1, 0): RETURN (0, 0, 0); (SAVE_A[0], SAVE_A[1]) = (R_BASE[0], R_BASE[1])
          (R_BASE[0], R_BASE[1]) = (SAVE_B[0], SAVE_B[1]); (ok, nb) = STEP1_SEG(pb256); IF NOT select64(ok, 1, 0): RETURN (0, 0, 0); (SAVE_B[0], SAVE_B[1]) = (R_BASE[0], R_BASE[1])
          IF select64(EQ256_W(na, nb), 1, 0): RETURN (1, pa256, pb256)

PHASE_R0_AND_R()  [R_STEPS = 449304476523555982202026675714004224, SEG_CAP = 4883744310038651980456811692543525, R_TOT_STEPS = 454188220833594634182483487406547749, R_BURSTS = 1755095611420140555476666702007829, R_MINI_CAP = 200000]:
  01  COMPILE_KERNEL(mode=1) into CODE_BASE (words 0..5599 = 179,200 B) using free RAM (947,872 B <= 2^20 B; charged in preproc_compile_K)
  02  FISHER_YATES_SHUFFLE(MATCHES, m_cnt)                                    ; charged in phase_r_minidp_K
  03  r_steps = (0,0); seg_steps = (0,0); r_taps = (0,0); r_mini_cnt = 0; p_idx = 0
  04  WHILE br64(ult32(p_idx, m_cnt)):                                        ; <= M_CAP = 512 pairs
  05    pair64 = LOAD_PACKED_2POW(MATCHES, 128, p_idx, 2, 6, 0xFFFFFFFFFFFFFFFF)
  06    tid_a = wrap32(pair64); tid_b = wrap32(pair64 >> 32)
  07    seed_a = _trail_seed_y8(seed0, tid_a); seed_b = _trail_seed_y8(seed0, tid_b)
  08    (SAVE_A[0], SAVE_A[1]) = PACK_R_BASE(seed_a); (SAVE_B[0], SAVE_B[1]) = PACK_R_BASE(seed_b)
  09    seed_a256 = SAVE_A[0]; seed_b256 = SAVE_B[0]
  10    cnt_a = 0; cnt_b = 0; done_a = 0; done_b = 0; side = 0; hit = 0       ; done_a, done_b, side, hit are 1-bit flags!
  11    WHILE select64(and1(and1(not1(and1(done_a, done_b)), not1(hit)), not1(ULT128(R_STEPS_M256_LO, R_STEPS_M256_HI, r_lo, r_hi))), 1, 0):
  12      ; Monotonic guard checked BEFORE burst entry -> r_steps <= R_STEPS unconditionally, total bursts <= R_BURSTS = 1755095611420140555476666702007829!
  13      side = select64(and1(not1(side), done_a), 1, select64(and1(side, done_b), 0, side)) ; exact 0 eq32, 5 and1, 4 not1 across lines 11+13!
  14      ea0 = add32(SAVE_A_BASE, side << 1); ea1 = add32(ea0, 1)            ; 2 add32 (fixed shift 0)
  15      R_BASE[0] = one-word-load256(ea0); R_BASE[1] = one-word-load256(ea1); ring = 1 ; 0 gates
  16      TOP_R:
  17        WALK_STEP_1(R_BASE[0..5])                                         ; PH = 40959 width-1 ops (31,694 xor1, 7,102 and1, 2,163 or1, 4,647 not1)
  18        ring = fixed_rotate256(ring, 1)                                   ; 0 gates
  19        flag = or1(R_BASE_bit410, bit0(ring))                             ; 1 or1 (1)
  20        PC = select64(flag, SLOW_R, TOP_R)                                ; 1 select64 (192) -> exact 193 hot gates/step!
  21      SLOW_R:
  22        IF select64(R_BASE_bit410, 1, 0):                                 ; <= R_TAP_CAP + 1 = 81800299253204382220829345118 (charged in phase_r_tap_K)
  23          (rt_lo, rt_hi) = ADD128_1(rt_lo, rt_hi); IF br64(ULT128(R_TAP_CAP_LO, R_TAP_CAP_HI, rt_lo, rt_hi)): HALT
  24          (is_mini, is_full) = TEST_MINIDP_U100(R_BASE[0])                ; 11 ops
  25          IF br64(is_mini):                                               ; <= R_MINI_CAP + 1 (charged in phase_r_minidp_K)
  26            r_mini_cnt = add32(r_mini_cnt, 1); IF br64(ult32(200000, r_mini_cnt)): HALT ; program-enforced R_MINI_CAP guard!
  27            curY = R_BASE[0]; p_base = sel32(side, MINI_A_BASE, MINI_B_BASE); p_cnt = sel32(side, cnt_a, cnt_b)
  28            idx = 0; found_m = 0; hit_idx = 0
  29            WHILE br64(ult32(idx, p_cnt)):                                ; <= K_MINI = 12,800 aligned 256-bit word scan!
  30              w = one-word-load256(add32(p_base, idx))
  31              IF br64(EQ256_W(w, curY)): found_m = 1; hit_idx = idx; BREAK
  32              idx = add32(idx, 1)
  33            IF br64(found_m):
  34              IF br64(not1(side)):
  35                prev_a = (one-word-load256(add32(MINI_A_BASE, sub32(cnt_a, 1))) if ult32(0, cnt_a) else seed_a256)
  36                prev_b = (one-word-load256(add32(MINI_B_BASE, sub32(hit_idx, 1))) if ult32(0, hit_idx) else seed_b256)
  37              ELSE:
  38                prev_a = (one-word-load256(add32(MINI_A_BASE, sub32(hit_idx, 1))) if ult32(0, hit_idx) else seed_a256)
  39                prev_b = (one-word-load256(add32(MINI_B_BASE, sub32(cnt_b, 1))) if ult32(0, cnt_b) else seed_b256)
  40              hit_Y = curY; hit = 1; BREAK burst
  41            s_base = sel32(side, MINI_B_BASE, MINI_A_BASE); s_cnt = sel32(side, cnt_b, cnt_a); p_done = sel32(side, done_a, done_b)
  42            IF br64(and32(eq32(p_done, 0), ult32(s_cnt, 12800))):
  43              one-word-store256(add32(s_base, s_cnt), curY)
  44              cnt_a = sel32(side, cnt_a, add32(cnt_a, 1)); cnt_b = sel32(side, add32(cnt_b, 1), cnt_b)
  45            IF br64(is_full):
  46              done_a = sel32(side, done_a, 1); done_b = sel32(side, 1, done_b); BREAK burst
  47        IF select64(bit0(ring), 1, 0): BREAK burst                        ; 256 steps elapsed
  48        PC = select64(1, TOP_R, TOP_R)
  49      ea2 = add32(SAVE_A_BASE, side << 1); ea3 = add32(ea2, 1)            ; 2 add32
  50      one-word-store256(ea2, R_BASE[0]); one-word-store256(ea3, R_BASE[1]) ; 0 gates
  51      (r_lo, r_hi) = ADD128_C(r_lo, r_hi, 256); side = xor1(side, 1)      ; exact +256 per burst -> bursts <= R_BURSTS = 1755095611420140555476666702007829
  52    IF br64(hit):
  53      (ok_p, pa256, pb256) = PINPOINT_MERGE(prev_a, prev_b, hit_Y)
  54      IF br64(ok_p):
  55        x38_a = RECPROG_X38(pa256); x38_b = RECPROG_X38(pb256)            ; <= 2 * M_CAP = 1,024 calls in phase_r_minidp_K
  56        IF br64(eq32(x38_a, x38_b)):                                      ; unconditional 256-bit ordinary collision!
  57          Ha = COMPRESS40(COMPRESS40(COMPRESS40(IV, B0_W), Ma_w), PAD_128) ; 3 compressions (target_compressions)
  58          Hb = COMPRESS40(COMPRESS40(COMPRESS40(IV, B0_W), Mb_w), PAD_128) ; 3 compressions (target_compressions) -> total <= 6!
  59          IF br64(EQ256_W(Ha, Hb)):
  60            one-word-store256(OUT_A[0], CONST256_B0_LO); one-word-store256(OUT_A[1], B0_W15_HI)
  61            one-word-store256(OUT_A[2], CONST256_WPRE);  one-word-store256(OUT_A[3], pa256)
  62            one-word-store256(OUT_B[0], CONST256_B0_LO); one-word-store256(OUT_B[1], B0_W15_HI)
  63            one-word-store256(OUT_B[2], CONST256_WPRE);  one-word-store256(OUT_B[3], pb256)
  64          HALT                                                            ; UNCONDITIONAL HALT -> <= 6 final compressions program-enforced!
  65    p_idx = add32(p_idx, 1)
  66  HALT
```
