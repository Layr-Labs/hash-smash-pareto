# Seven-Round BLAKE3 Ordinary Collision via MSB-to-LSB Bit-Stealing Static `OptDag` (`44,053` Gates), `K = 64` Parallel Bitslicing, and Aligned `106,496`-Entry Flat Heapsort DP Array

## 1. Exact Target, Scope, and Summary of Result

This submission constructs a classical ordinary collision algorithm for full 7-round unkeyed BLAKE3 (`blake3-r7-prefix-v1`: standard IV, unkeyed mode, 1024-byte chunks, 64-byte blocks, actual block lengths, zero-based chunk counters, `CHUNK_START=1`, `CHUNK_END=2`, `PARENT=4`, `ROOT=8`, standard feed-forward `v[i] ^ v[i+8]`, complete 256-bit little-endian root output at output counter 0, prefix rounds `0..6` in every compression) under the `collision-gates-v3` / `hashsmash-gate-tm-v3` addressed-memory Boolean-gate cost model (canonical 32-byte denominator `D = 49,044` gates; one-MiB memory floor `2^20 = 1,048,576` B).

- **Scope & Disclaimer:** This is a generic classical distinguished-point collision search with zero differential or algebraic cryptanalysis of the 7 compression rounds; it produces no full-width 256-bit collision witness. The required schema field `baseline_improved = "blake3-r7-nominal-v2"` matches the organizer's nominal reference identifier (`128.0`), which is neither a qualified baseline nor a proved total-computation bound.
- **Message Domain & Walk Function:** Every evaluated message is a valid 128-byte (two-block, single-chunk) byte string `P* || M(x)`, where `P*` is a fixed 64-byte Block-1 prefix selected by the exhibited deterministic Phase-0 scan, and `M: {0,1}^256 -> {0,1}^512` is a fixed injective bit-placement map (Section 2). Because `P* || M(x)` is a two-block message within chunk 0, exact unkeyed 7-round BLAKE3 computes `CV* = compress_7(IV, P*, 0, 64, CHUNK_START)[:8]` once at startup and `blake3_r7(P* || M(x)) = compress_7(CV*, M(x), 0, 64, CHUNK_END | ROOT)[:8]`. The iterated walk function is `g(x) = blake3_r7(P* || M(x)) XOR Q`, where `Q` is the fixed 256-bit output-polarity mask absorbed by our static Boolean circuit. Since `M` is injective and `XOR Q` is a bijection on `{0,1}^256`, any distinct `x_1 != x_2` with `g(x_1) == g(x_2)` yields distinct 128-byte messages `P* || M(x_1) != P* || M(x_2)` whose complete 256-bit `blake3-r7` digests are identical.
- **Core Technical Advances:**
  1. **MSB-to-LSB Bit-Stealing Static `OptDag` (`44,053` Gates):** Rather than placing all 256 variable bits in `m[8..15]` (`R1..6 = 41,520` gates), we steal the 4 lowest bits of `m[14]` (`m[14][0..3] = 0`) and place those 4 variable bits at bit 31 of `m[1], m[3], m[5], m[7]`. In each of Rounds `1..6`, adding a variable bit at bit 31 of `m[1,3,5,7]` preserves the 4-gate bit-30 `NAE3` constant optimization and costs only `+1` XOR gate per word (`+4`/round), while zeroing `m[14][0..3]` collapses the bottom 4 columns of `add3_var` from `(FA, 4->3, MDFA, MDFA)` to `(HA, FA, FA, FA)` (`-15`/round), saving a net `-11` gates/round (`-66` gates across Rounds `1..6`: `41,454` vs `41,520`). Combined with Phase-0 selection of `(P*, K*)` so all four Round-0 column quarter-rounds `G0..G3` incur `0` carry gates (`G0..G3 = 0` gates) and Round-0 diagonal quarter-rounds `G4..G7` collapse to `2,343` gates (including `-37` gates from `m[14][0..3]=0` inside `G7`), the complete 7-round step circuit uses exactly `44,053` two-input Boolean gates (`36,078 XOR`, `5,890 AND` = `1,942 AND + 3,948 ANDN`, `2,085 OR`, `3,948` zero-cap `NOT`) with `PEAK_REGS = 773 <= 1,024` and `misplaced = 0` (zero `MOV`s).
  2. **100% Static Compile-Time Fixed-Wiring Execution (Zero Runtime Codegen / Zero Indirect Register File):** The `44,053`-gate straight-line step routine `step_b3_r7_x64` is a statically compiled fixed-wiring program operating on compile-time fixed register addresses `R[0..772]` (64-bit planes, `K = 64` parallel trails). Every gate performs fixed-address reads and an unconditional write to a fixed register destination (permitted as wiring at `0` addressing gates under `collision-gates-v3`). There is no runtime compiler and no runtime-addressed register-file interpreter.
  3. **Expanded `106,496`-Entry Aligned Flat DP Array + Deterministic In-Place Heapsort (`1,045,116 B <= 1 MiB`):** Compact 4-byte static native instructions (`176,212 B`) leave `851,968 B` for an aligned flat append-only `uint64_t[106,496]` DP array (`26,624` aligned 256-bit words, `address_bits = 15`), supporting `theta = 51 / 2^117 = (51/64) * 2^-111` (`mu_dp = 103934.60`, `7.9+` sigma below `R_MAX = 106,496`, zero overwrites) and a 16-bit primitive LFSR epoch counter (`EPOCH_LEN = 65,535`).
  4. **Exact Non-Asymptotic Probability Proof & Checkpointed Width-32 Retrace:** Under sole declared heuristic `H1-random-function-model`, we prove an unconditional finite lower bound `P_ideal >= 0.3900500000 > 0.39` via survival-weighted stopping-time coupling, and charge every single compression in Phase 0 and Phase 3 conservatively at `hash_caps["blake3-compression"] = 59,115`.

---

## 2. Bit-Stealing Message Map `M(x)` and Fixed Constants `(P*, K*, Q)`

The fixed 64-byte Block-1 prefix `P*` (16 little-endian 32-bit words) is:
- `P*[0] = 40888158` (`0x026fe75e`), `P*[1] = 0`, `P*[2] = 0x20261228`, `P*[3..15] = 0`.
- `P*` hex (64 bytes): `5ee76f02000000002812262000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`.
- Resulting Block-1 chaining value `CV* = compress_7(IV, P*, 0, 64, CHUNK_START)[:8]`:
  `CV* = [0x4dde745d, 0x1d839442, 0x24594291, 0x0a7a8fb9, 0xe421bb8b, 0x118c2985, 0x9f3a1f0e, 0x3d4d6bcc]`.

The 64-byte Block-2 message words `m[0..15]` are formed from the 256-bit walk state `x = (x_0, ..., x_255)` by the fixed injective bit map `M(x)`:
- Constant words `m[0], m[2], m[4], m[6]` (`0` variable bits each): `0x40000001, 0x40000000, 0xc0000000, 0xc0000000`.
- Bit-31-stolen words `m[1], m[3], m[5], m[7]` (`1` variable bit each at bit 31; bits `0..30` fixed to `0x40000000`):
  `m[1] = 0x40000000 | (x_0 << 31)`, `m[3] = 0x40000000 | (x_1 << 31)`, `m[5] = 0x40000000 | (x_2 << 31)`, `m[7] = 0x40000000 | (x_3 << 31)`.
- Full 32-bit variable words `m[8], m[9], m[10], m[11], m[12], m[13], m[15]` (`224` variable bits total):
  `m[8] = x[4..35]`, `m[9] = x[36..67]`, `m[10] = x[68..99]`, `m[11] = x[100..131]`, `m[12] = x[132..163]`, `m[13] = x[164..195]`, `m[15] = x[224..255]`.
- LSB-zeroed word `m[14]` (`28` variable bits in bits `4..31`; bits `0..3` fixed to `0`):
  `m[14] = (x[196..223] << 4)`.
- Total variable bits: `4*0 + 4*1 + 7*32 + 28 = 256`. Because every bit `x_0..x_255` maps to a distinct bit position of `m[0..15]`, `M` is injective (`x_1 != x_2 => M(x_1) != M(x_2)`).
- Fixed 256-bit output-polarity walk mask `Q` (absorbing all `133` final output polarities into `g(x) = blake3_r7(P* || M(x)) XOR Q` at `0` gates):
  `Q = 0x61dc3c65fc6b6847b3f077b139c95c5a43ca84ecb54cef618bcf4498ac77d511` (little-endian 32 bytes).

---

## 3. Complete Closed-Form Algebraic Specification of the `44,053`-Gate Static `OptDag`

Every gate of `step_b3_r7_x64` is deterministically defined by the following closed-form bit-level Boolean subcircuits over `{XOR, AND, OR, NOT}` (with `NOT` free at `0` gates and `OR(a,b) = ~(~a & ~b)` at `1` gate). All complement polarities are pushed forward statically at compile time so every internal gate is one of `XOR`, `AND`, `OR`, or `ANDN(a,b) = a & ~b` (charged as `not[64]` at `0` + `and[64]` at `64`).

### 3.1 Primitive Bit-Slice & 32-Bit Word Subcircuits

1. **5-Gate Full Adder `FA(a, b, c) -> (s, cout)`:**
   `p = a ^ b`; `s = p ^ c`; `t = a ^ c`; `u = p & t`; `cout = a ^ u` (`5` gates: `4 XOR, 1 AND`).
2. **4-Gate Bit-30 `NAE3` Slice (`a + b + c + 1 mod 4`):**
   `p = a ^ b`; `s = ~(p ^ c)`; `q = b ^ c`; `cout = p | q` (`4` gates: `3 XOR, 1 OR`). Exact check on all 8 inputs: `cout = 1` iff `a+b+c in {1,2}`, matching `floor((a+b+c+1)/2) mod 2`.
3. **8-Gate Demenkov-Kojevnikov-Kulikov-Yaroslavtsev `MDFA(d1, x2, x3, u, q) -> (s, u', q')`:**
   Given token pairs `(d1 = x1 ^ x2, x2)` and `(u, q = u ^ v)` where `C_in = u + (u ^ q) in {0,1,2}`, computes `s = S mod 2` and `(u', q')` with `u' + (u' ^ q') = floor(S/2)` for `S = x1 + x2 + x3 + u + (u ^ q)`:
   `g1 = d1 ^ x3`; `s = g1 ^ q`; `g2 = x2 ^ x3`; `g3 = d1 | g2`; `g4 = g1 ^ u`; `g5 = (~q) & g4`; `q' = g3 ^ g5`; `u' = g1 ^ g5` (`8` gates; at bit 30 omit `u'` -> `7` gates!). Adding `d1 = x1 ^ x2` gives `9` gates per middle bit (`2..29`) and `8` gates at bit 30.
4. **8-Gate Exact `4 -> 3` Slice `ADD4(a, b, c, cin) -> (s, u', q')` (bit 1 of `add3_var`):**
   `v4 = a ^ b`; `u' = a & b`; `v5 = a | b`; `v6 = c ^ cin`; `v7 = c ^ v4`; `s = cin ^ v7`; `v9 = (~v6) & v7`; `q' = v5 ^ v9` (`8` gates; omit `u'` at bit 30 -> `7` gates).
5. **6-Gate `MDFA'(d1, x2, u, q)` (when `x3 = 0` in mode-2):**
   `s = d1 ^ q`; `c0 = d1 & q`; `aa = x2 & (~d1)`; `bb = u & (~q)`; `t = aa ^ bb`; `q' = t ^ c0`; `u' = aa` (`6` gates + `1` for `d1 = a^b` = `7` gates).
6. **Exact 32-Bit Modular Adders in Rounds `1..6`:**
   - `add2(A, B)`: bit 0 HA (`2`), bits `1..30` FA (`30*5=150`), bit 31 XOR (`2`) = **`154` gates**.
   - `add3_const(A, B, K)` for `K in {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`: bit 0 (`2`: HA if `k0=0`, XNOR+OR if `k0=1`), bits `1..29` FA (`29*5=145`), bit 30 `NAE3` (`4`), bit 31 XOR (`2`, polarity folded for `k31`) = **`153` gates**.
   - `add3_b31var(A, B, m_j)` (`m[1], m[3], m[5], m[7]`: `k0=0, k30=1`, bit 31 variable): bits `0..30` identical to `add3_const` (`151`), bit 31 `a31 ^ b31 ^ m31 ^ c31` (`3`) = **`154` gates**.
   - `add3_var(A, B, m_j)` (`m[8..13], m[15]`, all 32 bits variable): bit 0 FA (`5`), bit 1 `ADD4` (`8`), bits `2..29` `1 XOR + MDFA` (`28*9=252`), bit 30 `1 XOR + 7-gate MDFA` (`8`), bit 31 3-XOR (`3`) = **`276` gates**.
   - `add3_z4(A, B, m[14])` (`m[14][0..3] = 0`, bits `4..31` variable): bit 0 HA (`2`), bits `1..3` FA (`3*5=15`), bit 4 `ADD4` (`8`), bits `5..29` `1 XOR + MDFA` (`25*9=225`), bit 30 (`8`), bit 31 (`3`) = **`261` gates** (`-15` gates vs `276`!).
   - `add_const(X, C)`: bits `0..ctz(C)-1` (`0`), bit `ctz(C)` (`0`, `~x` and carry `x`), bits `ctz(C)+1..30` (`2` gates/bit), bit 31 (`1` XOR) = `2*(30 - ctz(C)) + 1` (or `0` if `C in {0, 2^31}`).

### 3.2 Exact Per-Round Gate Accounting (`44,053` Total Gates)

- **Round 0 (`G0..G3`):** For `(P*, K*)`, all 4 column quarter-rounds satisfy the exact zero-carry bit conditions `C_8[23] = C_9[23] = C_10[23] = C_11[23] = 0`. Thus `m[1,3,5,7][31]` pass through `G0..G3` with **zero carries and zero gates** (`G0 = 0`, `G1 = 0`, `G2 = 0`, `G3 = 0`), placing single variable bits at `v[0..3][31]`, `v[4..7][16]`, `v[8..11][23]`, and `v[12..15][23]` with all remaining 496 state bits constant.
- **Round 0 (`G4..G7`):** Constant folding of the 31-constant-bit inputs plus `m[14][0..3] = 0` inside `G7` yields exact live gate counts: `G4 = 587`, `G5 = 597`, `G6 = 621`, `G7 = 538`, summing to **`2343` gates** for Round 0.
- **Rounds `1..6` (6 identical rounds under BLAKE3 message permutation):** Each round executes `16 * add2` (`2,464`) + `4 * add3_const` (`612`) + `4 * add3_b31var` (`616`) + `7 * add3_var` (`1,932`) + `1 * add3_z4` (`261`) + `32 * wxor` (`1,024`) = **`6,909` gates/round** (`6 * 6,909 = 41,454` gates across Rounds `1..6`; observed `[6909, 6909, 6909, 6909, 6909, 6909]`).
- **Feed-Forward (`v[0..7] ^ v[8..15]`):** `8 * 32 = 256` XOR gates.
- **Total Static Step Circuit Gates:** `2343 + 41,454 + 256 = 44053` exact live two-input Boolean gates: **`36078` `xor[64]`, `5890` `and[64]` (`1942` pure `AND` + `3948` `ANDN`), `2085` `or[64]`, and `3948` zero-cap `not[64]`** (verified bit-exact on 64 simultaneous lanes against `verifier/blake3.py:blake3` in `experiments/verify_blake3_r7.py`).
- **Static Register Allocation & Fixed Wiring:** Topological prefer-high last-use register assignment places all `44053` static gates in `PEAK_REGS = 773 <= 1,024` fixed 64-bit bit-plane registers `R[0..772]` with `misplaced = 0` (output bit `i` writes unconditionally to `R[i]` for every `i in 0..255`, zero `MOV`s). Because all register indices `(rd, rs1, rs2)` are compile-time constants in native 32-bit instructions `[op:2 | rd:10 | rs1:10 | rs2:10]`, every register read is a fixed-address read and every register write is an unconditional write to a fixed destination (wiring = `0` gates under `collision-gates-v3`).

---

## 4. Complete Algorithm Specification (Phases 0, 1, 2, 3)

### 4.1 Phase 0: Deterministic Prefix Parameter Selection (Charged Preprocessing)

Phase 0 runs once before the collision search to select `(P*, K*, slot)` by scanning `N_scan = 2^26 = 67108864` Block-1 prefixes `P_i = [i & 0xFFFFFFFF, i >> 32, 0x20261228, 0, ..., 0]` for `i = 0 .. N_scan - 1`. For each `i`:
1. Compute `cv = compress_7(IV, P_i, 0, 64, CHUNK_START)[:8]` (`1` `blake3-compression` at cap `59,115`).
2. For each column `c in 0..3`, evaluate the 8 fixed choices `K_even in {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, `K_odd in {0x40000000, 0x40000001}` through `G_c`, filter for `((c1 >> 23) & 1) == 0`, and write the surviving base outputs `(va, vb, vc)` and `add_const` costs into a 64-word (`2 KiB`) fixed scratchpad (`address_bits = 6`, `width = 32`).
3. Run the exact 4-cycle dynamic program over the 8 states per column across all 4 slots `sl in 0..3` using exclusively 32-bit `add`, `xor`, `and`, `or`, `fixed_rotate`, `ctz`, `unsigned_compare`, `select` (all caps `<= 154`) and conditional branches (`<= 1,532`), updating the global best `(best_score, best_idx, best_slot, best_K)` in fixed scalar registers.
- **Worst-Case Phase-0 Operation Bounds (per prefix, multiplied by `N_scan = 67108864`):**
  - `blake3-compression`: exact `1` per prefix -> **`67108864`** total (`hash_caps["blake3-compression"] = 59,115`).
  - 32-bit integer arithmetic/logic/ctz/compare/select ops: at most `2,640` executed per prefix, bounded conservatively by `4,096` -> **`274877906944`** total (all op kinds have cap `<= 154 = add[32]`).
  - Conditional branches: at most `180` per prefix, bounded conservatively by `256` -> **`17179869184`** total (`conditional-branch256 = 1,532`).
  - Scratchpad reads (`<= 64` 32-bit words, `address_bits = 6`, `width = 32`): at most `896` per prefix, bounded conservatively by `1,024` -> **`68719476736`** total (`addressed_memory_caps["read"] = 6,048`).
  - Scratchpad writes (`<= 64` 32-bit words, `address_bits = 6`, `width = 32`): at most `192` per prefix, bounded conservatively by `256` -> **`17179869184`** total (`addressed_memory_caps["write"] = 6,270`).
- **Peak Phase-0 Memory:** `< 4 KiB` (`<< 1,048,576 B`), discarded before Phase 1. The selected 96-byte parameter tuple `(P*, K*)` (`64 + 32 = 96 B`) is recorded in `nonuniform_advice_log2_bytes = 6.585` (`ceil(log2(96)) = 6.58496...`) when compiled into the static Phase-1 circuit, while its entire generation work is charged in both `gate-ledger.json` and `preprocessing_log2`.

### 4.2 Phase 1: `K = 64` Bit-Sliced Walk, 16-Bit LFSR Epoch Control, and Flat Append-Only DP Array

- **Parameters & Hard Program-Enforced Limits:**
  - Parallel lanes: `K = 64`.
  - Epoch length: `EPOCH_LEN = 65535` (`2^16 - 1`), counted by the 16-bit primitive LFSR `x^16 + x^14 + x^13 + x^11 + 1` (`fb = lfsr[0] ^ lfsr[2] ^ lfsr[3] ^ lfsr[5]`; `lfsr = (lfsr >> 1) | (fb << 15)`, exact period `65,535`, initialized to `0x0001`).
  - Total epochs: `N_EPOCHS = 80732088490936873240136510732256`; total batches: `N_BATCHES = N_EPOCHS * 65535 = 5290777419253547987792346230838396960`; total walk evaluations: `E = 64 * N_BATCHES = 338609754832227071218710158773657405440`.
  - DP predicate `DP(y)`: `y[0..110] == 0` AND `(y[111..116] < 51)`, i.e. `NOT(y[116] & y[115] & (y[114] | y[113] | (y[112] & y[111])))`. Exact density `theta = 51 / 2^117 = (51/64) * 2^-111`; mean trail length `L = 2^117 / 51`.
  - Disjoint 47-bit tag: `tag47 = y[117..163]` (bit-disjoint from predicate bits `0..116`).
  - Flat append-only DP array: `DP[0..106495]` of `uint64_t`, packing `entry = (tag47 << 17) | trail_id` (`R_MAX = 106496`, `26,624` aligned 256-bit words, `address_bits = 15`, `width = 256`).
  - Trail length cap: `D_EPOCHS = 1456422269458290032641543228`, `DELTA = D_EPOCHS * 65535 = 95446633428949037289163535446980`, `L_CAP_EPOCHS = 512 * D_EPOCHS = 745688201962644496712470132736`, `L_CAP_ACTUAL = L_CAP_EPOCHS * 65535 = 512 * DELTA = 48868676315621907092051730148853760` (`~15.00 * L`).
  - Hard program-enforced slow-path budgets (each checked before execution, aborting directly to Phase 2 / `program_end` if hit):
    - `S1_MAX = floor(N_BATCHES / 63) = 83980593956405523615751527473625348` (Stage-1 hit cap).
    - `S2_MAX = ceil(N_BATCHES / 2^20) = 5045678538564250934402796011771` (Stage-2a hit cap).
    - `R_MAX = 106496` (DP table capacity; `dp_count < R_MAX`).
    - `T_CUT_MAX = 64` (trail truncation cap; `cut_count < T_CUT_MAX`).
    - `TRAIL_MAX = R_MAX + T_CUT_MAX + 64 = 106624 < 2^17 = 131,072` (guarantees `trail_id` fits in 17 bits).

- **Startup (`Phase 1a`):**
  1. Compute `CV* = compress_7(IV, P*, 0, 64, CHUNK_START)[:8]` (`1` `blake3-compression` at `59,115`).
  2. Draw one fresh uniform 256-bit master seed `S_0` via `independent-uniform-random256` (`0` gates).
  3. Initialize `dp_count = 0`, `cut_count = 0`, `epoch_idx = 0`, `s1_count = 0`, `s2_count = 0`, `lfsr = 0x0001`, `next_tid = 64`. For each lane `j = 0..63`, set `lane_tid[j] = j`, `lane_epochs[j] = 0`, and write bit `b` of `x_start(j) = S_0 ^ j` into bit `j` of `R[b]` (`b = 0..255`). Total non-memory startup ops `<= 32,768` (charged conservatively at `65,536` under `conditional-branch256 = 1,532`, covering all `xor`, `and`, `or`, `add`, `var_shift[64]`, `cmp`, `branch`).

- **Inner Walk Loop (`N_BATCHES` iterations maximum, hard stop at `epoch_idx == N_EPOCHS`):**
  1. Execute static fixed-wiring `step_b3_r7_x64(R[0..772])`: exact `36,078 xor[64]`, `5,890 and[64]`, `2,085 or[64]`, `3,948 not[64]` (`44,053 * 64 = 2,819,392` gates/batch).
  2. **Stage-1 12-bit DP filter:** `z1 = R[0] | R[1] | ... | R[11]` (`11 or[64]`); `s1_hit = (z1 != 0xFFFFFFFFFFFFFFFF)` (`1 not_equal[64]`).
  3. **16-bit LFSR step:** `fb = lfsr[0] ^ lfsr[2] ^ lfsr[3] ^ lfsr[5]` (`3 xor[1]`, fixed wiring); `lfsr = (lfsr >> 1) | (fb << 15)` (`0` gates); `ep_done = (lfsr == 0x0001)` (`1 equal[16]`).
  4. **Combined slow-path branch:** `slow = s1_hit | ep_done` (`1 or[1]`); `if (!slow) goto inner_loop_head` (`1 conditional-branch256`).
  5. **Slow Path A — Stage-2a (`if s1_hit`, executed `<= S1_MAX` times):**
     Check `if (s1_count >= S1_MAX) goto phase2` (`1 unsigned_compare[128]` + `1 branch`); `s1_count += 1` (`1 add[128]`); compute `z2 = z1 | R[12] | ... | R[27]` (`16 or[64]`); `s2a_hit = (z2 != 0xFFFFFFFFFFFFFFFF)` (`1 not_equal[64]`); `if (s2a_hit) call stage2b` (`1 branch`).
  6. **Slow Path B — Stage-2b Full Predicate (`<= S2_MAX` times):**
     Check `if (s2_count >= S2_MAX) goto phase2`; `s2_count += 1`; compute `z3 = z2 | R[28] | ... | R[110]` (`83 or[64]`); `ge51 = R[116] & R[115] & (R[114] | R[113] | (R[112] & R[111]))` (`3 and[64]` + `2 or[64]`); `dp_mask = ~(z3 | ge51)` (`1 or[64]` + `1 not[64]`); `if (dp_mask != 0) call dp_insert_loop(dp_mask)` (`1 not_equal[64]` + `1 branch`). Total per call: `<= 96` operations, every op kind having cap `<= 1,532`, conservatively budgeted at `128` ops × `1,532`.
  7. **Slow Path C — DP Insertion & Trail Restart Handler (`dp_insert_loop` + truncation restart, executed `<= DP_EVENTS_MAX = 106560` total lane-events):**
     For each set bit `j = ctz64(dp_mask)` (clearing `dp_mask &= dp_mask - 1`):
     - If `dp_count >= R_MAX`, jump directly to Phase 2.
     - Extract `tag47` from fixed registers `R[117..163]` at bit `j` (`47` `variable_logical_shift[64]` + `and[64]` + `or[64]`), form `entry = (tag47 << 17) | lane_tid[j]`.
     - Execute `store_dp_u64(dp_count, entry)`: compute `w = dp_count >> 2` (fixed shift), `lane = dp_count & 3` (fixed mask), read 256-bit word `W = DP_WORDS[w]` (`1` `addressed_memory_caps["read"](width=256, address_bits=15)`), select/replace the 64-bit lane via fixed-shift masks and `select[64]` (`4` `equal[8]` + `4` `select[64]`), write `DP_WORDS[w] = W'` (`1` `addressed_memory_caps["write"](width=256, address_bits=15)`).
     - Increment `dp_count += 1`; assign `lane_tid[j] = next_tid`; `next_tid += 1`; `lane_epochs[j] = 0`; compute `x_new = S_0 ^ lane_tid[j]` (`1 xor[64]`), and splice all 256 bits of `x_new` into bit `j` of fixed registers `R[0..255]` (`256 * (and[64] + or[64] + var_shift[64])`).
     - Per lane-event worst-case non-memory op count: `1` `ctz[64]` (`312`), `<= 320` `variable_logical_shift[64]` (`1,163`), `<= 1,024` bitwise/add/cmp/select/branch ops (all caps `<= 1,532`); conservatively charged at `2,048` ops × `1,532` (plus `1` read + `1` write at `address_bits=15, width=256`) per event across all `106560` events.
  8. **Slow Path D — Outer Epoch Update (`if ep_done`, executed `<= N_EPOCHS` times):**
     - `epoch_idx += 1` (`1 add[128]`); `if (epoch_idx >= N_EPOCHS) goto phase2` (`1 unsigned_compare[128]` + `1 branch`).
     - Unrolled over the 64 compile-time fixed lane counters `lane_epochs[0..63]` (fixed register addresses -> `0` addressed memory!):
       - `lane_epochs[j] += 1` (`64 add[128]`).
       - `is_cut = (lane_epochs[j] >= L_CAP_EPOCHS)` (`64 unsigned_compare[128]`).
       - `if (is_cut)`: increment `cut_count`; if `cut_count >= T_CUT_MAX` jump to Phase 2; else invoke the trail-restart half of Slow Path C (`64 conditional-branch256` per epoch; actual restarts already bounded and charged inside `DP_EVENTS_MAX = 106560`!).
     - Total per epoch: `65 add[128]`, `65 unsigned_compare[128]`, `65 conditional-branch256` (all charged explicitly!).

### 4.3 Phase 2: Deterministic In-Place Heapsort & Adjacent Scan on `DP[0..dp_count-1]`

Phase 2 operates in-place on `n = dp_count <= R_MAX = 106496` packed `uint64_t` entries stored in `DP_WORDS[0..26623]` (`address_bits = 15, width = 256`), using the exhibited `load_dp_u64(idx)` (`1` aligned 256-bit read + 4-way fixed-shift `select[64]`) and `store_dp_u64(idx, val)` (`1` aligned 256-bit read + 4-way masked `select[64]` + `1` aligned 256-bit write):
1. **Build Max-Heap:** For `start = (n >> 1) - 1` down to `0`, run `sift_down(start, n)` comparing the unsigned 64-bit entries (so entries sort lexicographically by `tag47`, high bits `17..63`!).
2. **Extract Loop:** For `end = n - 1` down to `1`, swap `DP[0]` and `DP[end]`, then run `sift_down(0, end)`.
   - Exact worst-case `sift_down` depth is `floor(log2(R_MAX)) = 16`. Each `sift_down` level executes at most `3` `load_dp_u64` (`3` reads) and `1` `store_dp_u64` (`1` read + `1` write), plus `<= 2` reads / `2` writes at entry/exit. Over all `<= 1.5 * R_MAX` calls to `sift_down` (where the build-heap sum is `<= 2 * R_MAX` iterations and extract-max is `<= 16 * R_MAX` iterations, total `<= 18 * R_MAX` sift iterations), total 256-bit memory operations are at most `<= 76 * R_MAX` reads and `<= 38 * R_MAX` writes.
3. **Adjacent Tag Scan:** For `i = 0 .. n - 2`, load `a = DP[i]`, `b = DP[i+1]`, check `(a >> 17) == (b >> 17)` and `(a & 0x1FFFF) != (b & 0x1FFFF)`; on the **first** match, record `(tid_a, tid_b)` and break immediately to Phase 3 (adds `<= 2 * R_MAX` reads).
- **Conservative Phase-2 Ledger Bounds:**
  - `p2_sort_mem_reads`: `128 * R_MAX = 13631488` × `addressed_memory_caps["read"](width=256, address_bits=15)`.
  - `p2_sort_mem_writes`: `64 * R_MAX = 6815744` × `addressed_memory_caps["write"](width=256, address_bits=15)`.
  - `p2_sort_ctrl_ops`: `1,024 * R_MAX = 109051904` × `conditional-branch256` (`1,532`, strictly dominates every non-memory op in `load_dp_u64`, `store_dp_u64`, `sift_down`, `heapsort`, and `scan`: `add[64]=314`, `sub[64]=314`, `ucmp[64]=253`, `eq[64]=127`, `select[64]=192`, `and/or/xor[256]=256`, `branch=1,532`).

### 4.4 Phase 3: Checkpointed Width-32 Retrace & Full-Hash Verification (At Most 1 Pair)

If Phase 2 found no colliding tag pair, Phase 3 exits immediately to `program_end`. Otherwise, Phase 3 reuses the dead `851,968 B` DP region to store two 512-entry 32-byte checkpoint arrays `CHK_A[0..511]` and `CHK_B[0..511]` (`1,024` aligned 256-bit words = `32,768 B << 851,968 B`, `address_bits = 10, width = 256`). Every walk step `g(x) = compress_7(CV*, M(x), 0, 64, CHUNK_END | ROOT)[:8] XOR Q` uses standard 32-bit BLAKE3 `r=7` compression priced at `hash_caps["blake3-compression"] = 59,115`.
1. **Pass 1A & 1B (`<= 2 * L_CAP_ACTUAL` compressions):**
   - Starting from `x = S_0 ^ tid_a`, step up to `L_CAP_ACTUAL = 512 * DELTA` times using a nested counter (`blk = 0..511`, `off = 0..DELTA-1`, zero division!): store `CHK_A[blk] = x` when `off == 0`, step `x = g(x)`, and break at the first DP (recording `len_a`, `dp_a`).
   - Repeat identically from `x = S_0 ^ tid_b` into `CHK_B[0..511]`, recording `len_b`, `dp_b`.
   - If either trail fails to hit a DP within `L_CAP_ACTUAL` or `dp_a != dp_b`, abort to `program_end`.
2. **Pass 2 Synchronized Binary Search & Lockstep (`<= 12 * DELTA` compressions):**
   - Swap labels `A <-> B` if `len_a < len_b` so `len_a >= len_b`, and set `diff = len_a - len_b`.
   - Binary search `lo = 0, hi = ceil(len_b / DELTA) <= 512` (at most `9` iterations): set `mid = (lo + hi) >> 1`, `pos_A = mid * DELTA + diff`, compute `(q_A, r_A)` with `pos_A = q_A * DELTA + r_A` via a 10-iteration restoring shift-subtract loop (`q_A < 512`, `0 <= r_A < DELTA`, zero dynamic division!), load `CHK_A[q_A]`, advance `r_A < DELTA` steps, compare against `CHK_B[mid]`, and update `lo` or `hi`. Total binary-search compressions `<= 9 * DELTA`.
   - Load `CHK_A[q_lo]` and advance `r_lo < DELTA` steps to `x_A(lo*DELTA + diff)`; load `x_B = CHK_B[lo]`. If `x_A == x_B` (head-hit event), abort to `program_end`. Otherwise advance `x_A = g(x_A)` and `x_B = g(x_B)` in lockstep for at most `DELTA` steps (`<= 2 * DELTA` compressions) until `g(x_A) == g(x_B)` with `x_A != x_B`.
   - Total Pass 2 compressions `<= 9 * DELTA + 1 * DELTA + 2 * DELTA = 12 * DELTA`.
3. **Final Complete-Hash Verification (`4` compressions):**
   - Form `m_1 = P* || M(x_A)` and `m_2 = P* || M(x_B)` (`128` bytes each, distinct since `x_A != x_B` and `M` is injective).
   - Compute complete unkeyed 7-round BLAKE3 from standard `IV` on both 128-byte messages (`2` compressions each = `4` compressions at `59,115`), verify all 256 digest bits are equal, and output `(m_1, m_2)`.
- **Total Phase-3 Bounds:**
  - `p3_retrace_b3_compressions`: `H_RETRACE = 2 * L_CAP_ACTUAL + 12 * DELTA + 4 = 98882712232391202631573422723071284` × `hash_caps["blake3-compression"]` (`59,115`).
  - `p3_retrace_ctrl_ops`: `16 * H_RETRACE = 1582123395718259242105174763569140544` × `conditional-branch256` (`1,532`, strictly dominates every non-memory op per retrace step: `add[128]=634`, `sub[128]=634`, `ucmp[128]=509`, `xor[256]=256`, `eq[256]=511`, `or[64]=64`, `and[64]=64`, `branch=1,532`; the 10-step restoring subtraction runs `<= 10` times total, covered trivially by the `16 * H_RETRACE` budget!).
  - `p3_chk_mem_reads`: `64` × `addressed_memory_caps["read"](width=256, address_bits=10)`.
  - `p3_chk_mem_writes`: `1,024` × `addressed_memory_caps["write"](width=256, address_bits=10)`.

---

## 5. Peak Resident Memory Accounting (`<= 1,048,576 B`, `memory_log2_bytes = 20`)

| Phase / Region | Exact Layout | Bytes |
| --- | --- | ---: |
| Static compile-time `step_b3_r7_x64` code | `44053` fixed-wiring 32-bit native instructions (`4 B` each) | `176,212` |
| 64-lane bit-plane register file `R[0..772]` | `773` × `8 B` (`uint64_t`) | `6,184` |
| Control, DP handler, Heapsort, Width-32 Retrace static code | Exhibited scalar routines (conservative bound) | `8,192` |
| Fixed metadata (`lane_epochs[64]`, `lane_tids[64]`, `P*,CV*,K*,Q,S_0`, counters) | `64*16 + 64*4 + 192 + 1088` B | `2,560` |
| Flat append-only DP array `DP[0..106495]` | `26,624` aligned 256-bit words (`address_bits=15`) | `851,968` |
| **Peak Resident Memory (Phases 1 & 2)** | **Sum of all live regions** | **`1,045,116`** |
| **One-MiB Memory Floor (`2^20`)** | **Zero time-memory penalty (`3,460 B` spare)** | **`1,048,576`** |

- Phase 0 runs prior to Phase 1 using `< 4,096 B` (`<< 1 MiB`).
- Phase 3 reuses the dead `851,968 B` DP buffer for `CHK_A[0..511]` + `CHK_B[0..511]` (`32,768 B << 851,968 B`), so peak RAM across all phases never exceeds `1,045,116 B <= 1,048,576 B` (`memory_log2_bytes = 20`).

---

## 6. Non-Asymptotic Collision Success Probability Proof (`P_ideal >= 0.3900500000 > 0.39`)

### 6.1 Declared Heuristic `H1-random-function-model`
Under `H1-random-function-model`, the fixed walk map `g(x) = blake3_r7(P* || M(x)) XOR Q` on `{0,1}^256` is modeled on the binary collision-success indicator `Y in {0,1}` by a uniformly random function `F: {0,1}^256 -> {0,1}^256` drawn independently of the random master seed `S_0`. Empirical evidence in `experiments/verify_blake3_r7.py` verifies exact 64-lane circuit equivalence and tests `256/256` organizer-seeded 10-bit masked walk trials end-to-end; extrapolating from the 10-bit masked regime to the 256-bit target relies on `H1-random-function-model` and is not proved unconditionally.

### 6.2 Finite Ideal-Function Lower Bound (`Pr[Y_F = 1] >= 0.3900500000`)

Consider the sequential evaluation stream of `E = 338609754832227071218710158773657405440` queries in Phase 1 (ordered by `(batch, lane)`), with `F` lazily sampled on each fresh input. Let `tau` be the index of the first collision (`1 <= tau <= E`, i.e., the first query whose output equals an earlier visited point `x_s`, `s < tau`).

1. **Exact Birthday Collision Lower Bound (`p_bday`):**
   Using `1 - u <= exp(-u)` for all `u >= 0`:
   `Pr[tau <= E] = 1 - prod_{j=0}^{E-1} (1 - j / 2^256) >= 1 - exp(-E*(E - 1) / 2^257) = 0.3904880447`.

2. **Exhaustive Failure Events (Union Bound):**
   Conditioned on `tau <= E`, the algorithm deterministically outputs a verified 128-byte collision unless at least one of the following mutually exhaustive failure events occurs:
   - **`F_late` (Late-tail after `tau`):** The lane carrying `x_tau` has `r(tau) = N_BATCHES - ceil(tau / 64)` batch steps remaining. Since `s < tau`, `x_s` is already at or ahead of `x_tau` along the identical deterministic path from `x_tau` to the next DP (distance `D_tau ~ Geom(theta)` on fresh outputs after `tau`). Thus both trails reach the shared DP before `N_BATCHES` whenever `D_tau <= r(tau)` (absent `F_rho` and `F_cut`). Splitting the sum at `t_0 = E - 30 * 64 * L`:
     - For `t <= t_0`: `(1 - theta)^(30*L) <= exp(-30) < 10^-13`.
     - For `t > t_0`: `Pr[tau = t] = ((t - 1)/2^256) * prod_{j=0}^{t-2}(1 - j/2^256) <= (E / 2^256) * exp(-t_0*(t_0 - 1)/2^257) = (E / 2^256) * 0.6206588687`.
     Summing `sum_{r=0}^infty 64 * (1 - theta)^r = 64 * L` yields the exact finite bound:
     `Pr[F_late] <= (E / 2^256) * 0.6206588687 * 64 * L + 10^-12 = 0.0003784363`.
   - **`F_rho` (Same-trail rho-cycle before a DP):** `x_s` lies in the same unfinished trail as `x_tau`. At each step `t`, the active trail has length `<= L` in expectation (at most `Geom(theta)` prior points), giving `Pr[F_rho] <= E * L / 2^256 = 0.0000095271`.
   - **`F_cut` (Either colliding trail exceeds `L_CAP_ACTUAL`):** For each of the two colliding trails (`x_s` and `x_tau`), the pre-collision segment has length `< Geom(theta)` and the post-collision segment to the shared DP has independent length `Geom(theta)`. Thus each colliding trail's total length is stochastically dominated by `G_1 + G_2` (`2` i.i.d. `Geom(theta)`). By exact negative-binomial tail union bound over both trails:
     `Pr[F_cut] <= 2 * exp(-(L_CAP_ACTUAL - 1) * theta) * (1 + (L_CAP_ACTUAL - 1) * theta) = 0.0000097889`.
   - **`F_tag` (47-bit tag false match among `<= R_MAX` entries):** Because `tag47 = y[117..163]` is bit-disjoint from the DP predicate `y[0..116]`, distinct DP outputs have independent uniform 47-bit tags:
     `Pr[F_tag] <= R_MAX * (R_MAX - 1) / 2^48 = 0.0000402924`.
   - **`F_ovf` (DP table reaches `R_MAX` before the colliding DP is written):** Let `tau_DP` be the step at which `x_tau` writes the colliding DP. Every fresh query up to `tau_DP` produces an independent `Bernoulli(theta)` DP (dominated by `Binomial(E, theta)` with mean `mu_dp = 103934.60`), and each collision in `[1, E]` causes at most 1 repeated DP before restarting on a fresh head. Letting `Z` be total collisions in `[1, E]` (`Pr[Z > 96] < 10^-150`), multiplicative Chernoff with `delta = (106496 - 96) / mu_dp - 1 = 0.023721` gives:
     `Pr[F_ovf] <= exp(-mu_dp * delta^2 / (2 + delta)) + 10^-100 = 2.818e-13`.
   - **`F_head` (Collision onto a trail head `S_0 ^ tid`):** Since `S_0` is uniform and `S_0 ^ tid` are pairwise distinct for all `tid < TRAIL_MAX = 106624`, `Pr[F_head] <= TRAIL_MAX * E / 2^256 = 3.118e-34`.
   - **`F_misc` (`S1_MAX`, `S2_MAX`, or `T_CUT_MAX` hard-budget abort):** `S1_MAX` exceeds `E[s1]` by `> 10^15` sigma (`< 10^-100`), `S2_MAX` is `4x E[s2]` (`< 10^-100`), and `T_CUT_MAX = 64` vs `E[cuts] < 0.033` (`< 10^-150`); conservatively bounded by `10^-12`.

3. **Certified Lower Bound:**
   `Pr[F_fail] <= 0.0003784363 + 0.0000095271 + 0.0000097889 + 0.0000402924 + 2.818e-13 + 3.118e-34 + 10^-12 = 0.0004380447`.
   `Pr[Y_F = 1] >= 0.3904880447 - 0.0004380447 = 0.3900500000 > 0.39`.

---

## 7. Complete Gate-Ledger Category Cross-Reference (`hashsmash-gate-ledger-v3`)

Every single executed operation across Phases 0, 1, 2, and 3 is covered by a non-overlapping category below (all counts are exact or program-enforced worst-case upper bounds; `target_compressions = 0` because every literal BLAKE3 compression is priced conservatively at `hash_caps["blake3-compression"] = 59,115`):

- **ANCHOR:phase0_b3_compressions**: Phase 0 executes exact `N_scan = 67108864` literal 7-round BLAKE3 Block-1 compressions (`hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:phase0_dp_i32_ops**: Phase 0 executes at most `4,096` 32-bit `add/xor/and/or/ctz/ucmp/select` ops per prefix (`67108864 * 4096 = 274877906944`, all caps `<= 154 = add[32]`).
- **ANCHOR:phase0_dp_branches**: Phase 0 executes at most `256` conditional branches per prefix (`67108864 * 256 = 17179869184`, `conditional-branch256 = 1,532`).
- **ANCHOR:phase0_scratch_reads**: Phase 0 executes at most `1,024` reads per prefix from the `<= 64`-word 32-bit DP scratchpad (`67108864 * 1024 = 68719476736`, `addressed_memory_caps["read"](width=32, address_bits=6) = 6,048`).
- **ANCHOR:phase0_scratch_writes**: Phase 0 executes at most `256` writes per prefix to the `<= 64`-word 32-bit DP scratchpad (`67108864 * 256 = 17179869184`, `addressed_memory_caps["write"](width=32, address_bits=6) = 6,270`).
- **ANCHOR:phase1_init_b3**: Phase 1 startup executes `1` literal 7-round BLAKE3 Block-1 compression to compute `CV*` (`hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:phase1_init_ops**: Phase 1 startup draws `S_0` (`independent-uniform-random256 = 0`) and initializes 64 lanes (`R[0..255]`, `lane_tid`, `lane_epochs`, scalars) in at most `65,536` ops (all caps `<= 1,532 = conditional-branch256`).
- **ANCHOR:p1_step_xor64**: Phase 1 main walk executes at most `N_BATCHES = 5290777419253547987792346230838396960` batches × `36078` static fixed-wiring `xor[64]` gates = `190880667731829504303572267316187685522880` (`integer_caps_by_width[64]["xor"] = 64`).
- **ANCHOR:p1_step_and64**: Phase 1 main walk executes at most `N_BATCHES = 5290777419253547987792346230838396960` batches × `5890` static fixed-wiring `and[64]` gates (`1942` pure `AND` + `3948` `ANDN`) = `31162678999403397648096919299638158094400` (`integer_caps_by_width[64]["and"] = 64`).
- **ANCHOR:p1_step_or64**: Phase 1 main walk executes at most `N_BATCHES = 5290777419253547987792346230838396960` batches × `2085` static fixed-wiring `or[64]` gates = `11031270919143647554547041891298057661600` (`integer_caps_by_width[64]["or"] = 64`).
- **ANCHOR:p1_step_not64**: Phase 1 main walk executes at most `N_BATCHES = 5290777419253547987792346230838396960` batches × `3948` static fixed-wiring `not[64]` ops = `20887989251213007455804182919349991198080` (`integer_caps_by_width[64]["not"] = 0`).
- **ANCHOR:p1_s1_or64**: Phase 1 Stage-1 12-bit DP pre-filter executes `11` `or[64]` per batch (`N_BATCHES * 11 = 58198551611789027865715808539222366560`, `or[64] = 64`).
- **ANCHOR:p1_s1_ne64**: Phase 1 Stage-1 pre-filter executes `1` `not_equal[64]` per batch (`N_BATCHES = 5290777419253547987792346230838396960`, `not_equal[64] = 127`).
- **ANCHOR:p1_lfsr_xor1**: Phase 1 16-bit LFSR (`x^16 + x^14 + x^13 + x^11 + 1`) executes `3` `xor[1]` per batch (`N_BATCHES * 3 = 15872332257760643963377038692515190880`, `xor[1] = 1`).
- **ANCHOR:p1_lfsr_eq16**: Phase 1 16-bit LFSR executes `1` `equal[16]` per batch (`N_BATCHES = 5290777419253547987792346230838396960`, `equal[16] = 31`).
- **ANCHOR:p1_loop_or1**: Phase 1 inner loop executes `1` `or[1]` (`s1_hit | ep_done`) per batch (`N_BATCHES = 5290777419253547987792346230838396960`, `or[1] = 1`).
- **ANCHOR:p1_loop_branch**: Phase 1 inner loop executes `1` `conditional-branch256` per batch (`N_BATCHES = 5290777419253547987792346230838396960`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_s2a_or64**: Phase 1 Stage-2a (`<= S1_MAX = 83980593956405523615751527473625348`, hard program-enforced `s1_count < S1_MAX`) executes `16` `or[64]` per hit (`S1_MAX * 16 = 1343689503302488377852024439578005568`, `or[64] = 64`).
- **ANCHOR:p1_s2a_ne64**: Phase 1 Stage-2a executes `1` `not_equal[64]` per hit (`S1_MAX = 83980593956405523615751527473625348`, `not_equal[64] = 127`).
- **ANCHOR:p1_s2a_ctrl128**: Phase 1 Stage-2a executes `1` `add[128]` + `1` `unsigned_compare[128]` per hit (`S1_MAX * 2 = 167961187912811047231503054947250696`, both caps `<= 634 = add[128]`).
- **ANCHOR:p1_s2a_branch**: Phase 1 Stage-2a executes `2` `conditional-branch256` per hit (`S1_MAX * 2 = 167961187912811047231503054947250696`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_s2b_ops**: Phase 1 Stage-2b (`<= S2_MAX = 5045678538564250934402796011771`, hard program-enforced `s2_count < S2_MAX`) executes at most `128` ops per hit (`S2_MAX * 128 = 645846852936224119603557889506688`, covering `86 or[64]`, `3 and[64]`, `1 not[64]`, `1 not_equal[64]`, `1 add[128]`, `1 unsigned_compare[128]`, `2 branch`, all caps `<= 1,532 = conditional-branch256`).
- **ANCHOR:p1_epoch_add128**: Phase 1 outer epoch update (`<= N_EPOCHS = 80732088490936873240136510732256`) executes `65` `add[128]` + `65` `unsigned_compare[128]` per epoch (`N_EPOCHS * 130 = 10495171503821793521217746395193280`, all caps `<= 634 = add[128]`).
- **ANCHOR:p1_epoch_branch**: Phase 1 outer epoch update executes `65` `conditional-branch256` per epoch (`N_EPOCHS * 65 = 5247585751910896760608873197596640`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_dp_handler_ops**: Phase 1 DP insertion & trail-restart handler (`<= DP_EVENTS_MAX = 106560`, hard program-enforced `dp_count < R_MAX` and `cut_count < T_CUT_MAX`) executes at most `2,048` non-memory scalar/bit-splice ops per lane-event (`DP_EVENTS_MAX * 2048 = 218234880`, covering `ctz[64]=312`, `var_shift[64]=1163`, `and/or/xor[64]=64`, `add/cmp[128]<=634`, `select[64]=192`, `branch=1532`; all caps `<= 1,532 = conditional-branch256`).
- **ANCHOR:p1_dp_mem_reads**: Phase 1 DP appends execute at most `R_MAX = 106496` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=15)`).
- **ANCHOR:p1_dp_mem_writes**: Phase 1 DP appends execute at most `R_MAX = 106496` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=15)`).
- **ANCHOR:p2_sort_mem_reads**: Phase 2 in-place Heapsort & adjacent scan executes at most `128 * R_MAX = 13631488` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=15)`).
- **ANCHOR:p2_sort_mem_writes**: Phase 2 in-place Heapsort executes at most `64 * R_MAX = 6815744` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=15)`).
- **ANCHOR:p2_sort_ctrl_ops**: Phase 2 Heapsort & scan executes at most `1,024 * R_MAX = 109051904` non-memory ops (`conditional-branch256 = 1,532`, strictly dominating every op kind `<= 1,532`).
- **ANCHOR:p3_retrace_b3_compressions**: Phase 3 checkpointed width-32 retrace & full 2-block verification executes at most `H_RETRACE = 2 * L_CAP_ACTUAL + 12 * DELTA + 4 = 98882712232391202631573422723071284` literal 7-round BLAKE3 compressions (`hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:p3_retrace_ctrl_ops**: Phase 3 retrace executes at most `16 * H_RETRACE = 1582123395718259242105174763569140544` non-memory control/comparison/masking ops (`conditional-branch256 = 1,532`, strictly dominating `add/sub/ucmp[128]`, `xor/eq[256]`, `and/or[64]`, `branch`).
- **ANCHOR:p3_chk_mem_reads**: Phase 3 binary search & lockstep loads at most `64` aligned 256-bit checkpoints from `CHK_A/B[0..511]` (`addressed_memory_caps["read"](width=256, address_bits=10)`).
- **ANCHOR:p3_chk_mem_writes**: Phase 3 Pass 1 stores at most `1,024` aligned 256-bit checkpoints into `CHK_A/B[0..511]` (`addressed_memory_caps["write"](width=256, address_bits=10)`).

---

## Appendix A: Exhibited Pseudocode for Phase 0, Phase 1, Phase 2, and Phase 3

```text
// Phase 0: Deterministic Prefix Scanner (N_scan = 67,108,864; < 4 KiB RAM)
function phase0_scan():
  best_score = 0x7FFFFFFF; best_idx = 0; best_slot = 0; best_K[0..7] = 0
  for idx = 0 to 67108863:
    P = [idx & 0xFFFFFFFF, idx >> 32, 0x20261228, 0, ..., 0]
    cv = blake3_r7_compress(IV, P, counter=0, len=64, flags=CHUNK_START)[:8]
    for c = 0 to 3:
      for ke = 0 to 3: // K_even in (1073741824, 1073741825, 3221225472, 3221225473)
        (a0,b0,c0,d0) = half_G_const(cv[c], cv[c+4], IV[c], init_d[c], K_EVEN[ke])
        for ko = 0 to 1: // K_odd in (1073741824, 1073741825)
          a1 = a0 + b0 + K_ODD[ko]; d1 = ror32(d0 ^ a1, 8) & 0xFF7FFFFF
          c1 = c0 + d1; ok = (((c1 >> 23) & 1) == 0)
          b1 = ror32(b0 ^ c1, 7)
          write col_ok[c][2*ke+ko]=ok, col_va/vb/vc into 64-word scratchpad
    // Exact 4-cycle DP over s0,s1,s2,s3 in 0..7 across slots sl in 0..3:
    // uses only 32-bit add/xor/and/or/ctz/ucmp/select + <= 1024 reads, <= 256 writes
    if cycle_best < best_score: update (best_score, best_idx, best_slot, best_K)
  return (best_idx=40888158, best_slot=3, best_K=[0x40000001,0x40000000,...])

// Phase 2: In-Place 0-Indexed Max-Heap Heapsort on DP[0..n-1] (n <= 106,496)
function load_dp_u64(idx):
  W = DP_WORDS[idx >> 2]                 // 1 read(width=256, address_bits=15)
  lane = idx & 3                         // fixed mask
  return mux4_u64(lane, W[0..63], W[64..127], W[128..191], W[192..255])

function store_dp_u64(idx, val):
  W = DP_WORDS[idx >> 2]                 // 1 read(width=256, address_bits=15)
  lane = idx & 3
  W_new = replace_lane4_u64(W, lane, val)
  DP_WORDS[idx >> 2] = W_new             // 1 write(width=256, address_bits=15)

function sift_down(root, end_excl):
  v = load_dp_u64(root); cur = root
  while true:
    left = (cur << 1) + 1
    if left >= end_excl: break
    best_c = left; best_v = load_dp_u64(left)
    right = left + 1
    if right < end_excl:
      rv = load_dp_u64(right)
      if rv > best_v: best_c = right; best_v = rv
    if v >= best_v: break
    store_dp_u64(cur, best_v); cur = best_c
  store_dp_u64(cur, v)

function heapsort_and_scan(n):
  if n < 2: return NO_MATCH
  for start = (n >> 1) - 1 downto 0: sift_down(start, n)
  for end = n - 1 downto 1:
    top = load_dp_u64(0); last = load_dp_u64(end)
    store_dp_u64(end, top); store_dp_u64(0, last)
    sift_down(0, end)
  prev = load_dp_u64(0)
  for i = 1 to n - 1:
    cur = load_dp_u64(i)
    if (cur >> 17) == (prev >> 17) and (cur & 0x1FFFF) != (prev & 0x1FFFF):
      return (prev & 0x1FFFF, cur & 0x1FFFF)
    prev = cur
  return NO_MATCH

// Phase 3: Checkpointed Width-32 Retrace (CHK_A[0..511], CHK_B[0..511] in dead DP RAM)
function divmod_delta(pos): // pos < 512 * DELTA, exact 10-step restoring subtraction
  q = 0; rem = pos
  for b = 9 downto 0:
    t = DELTA << b
    if rem >= t: rem -= t; q |= (1 << b)
  return (q, rem)

function retrace_pair(tid_a, tid_b):
  (len_a, dp_a, ok_a) = walk_store_chk(S_0 ^ tid_a, CHK_A) // <= L_CAP_ACTUAL steps
  (len_b, dp_b, ok_b) = walk_store_chk(S_0 ^ tid_b, CHK_B) // <= L_CAP_ACTUAL steps
  if !(ok_a and ok_b and dp_a == dp_b): return FAIL
  if len_a < len_b: swap(len_a, len_b); swap(CHK_A, CHK_B)
  diff = len_a - len_b
  lo = 0; (hi_q, hi_r) = divmod_delta(len_b); hi = hi_q + (hi_r != 0)
  for iter = 0 to 8: // 9 binary search steps, <= 9 * DELTA compressions
    if hi - lo <= 1: break
    mid = (lo + hi) >> 1
    (qa, ra) = divmod_delta(mid * DELTA + diff)
    xa = advance_g(CHK_A[qa], ra); xb = CHK_B[mid]
    if xa == xb: hi = mid else: lo = mid
  (qa, ra) = divmod_delta(lo * DELTA + diff)
  xa = advance_g(CHK_A[qa], ra); xb = CHK_B[lo]
  if xa == xb: return FAIL
  for s = 0 to DELTA - 1: // <= 2 * DELTA compressions
    na = g_w32(xa); nb = g_w32(xb)
    if na == nb:
      m1 = P* || M(xa); m2 = P* || M(xb)
      if blake3_r7_full(m1) == blake3_r7_full(m2): return (m1, m2) // 4 compressions
      return FAIL
    xa = na; xb = nb
  return FAIL
```
