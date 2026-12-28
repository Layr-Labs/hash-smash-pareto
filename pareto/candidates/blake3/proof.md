# Seven-Round BLAKE3 Ordinary Collision via MSB-to-LSB Bit-Stealing Static `OptDag` (`44,047` Gates), `K = 64` Parallel Bitslicing, and Aligned `98,304`-Entry Flat Heapsort DP Array

## 1. Exact Target, Scope, and Summary of Result

This submission constructs a classical ordinary collision algorithm (`B3R7-BITSTEAL-64-V2`) for full 7-round unkeyed BLAKE3 (`blake3-r7-prefix-v1`: standard IV, unkeyed mode, 1024-byte chunks, 64-byte blocks, actual block lengths, zero-based chunk counters, `CHUNK_START=1`, `CHUNK_END=2`, `PARENT=4`, `ROOT=8`, standard feed-forward `v[i] ^ v[i+8]`, complete 256-bit little-endian root output at output counter 0, prefix rounds `0..6` in every compression) under the `collision-gates-v3` / `hashsmash-gate-tm-v3` addressed-memory Boolean-gate cost model (canonical 32-byte denominator `D = 49,044` gates; one-MiB memory floor `2^20 = 1,048,576` B).

- **Scope & Disclaimer:** This is a generic classical distinguished-point collision search with zero differential or algebraic cryptanalysis of the 7 compression rounds; it produces no full-width 256-bit collision witness. The required schema field `baseline_improved = "blake3-r7-nominal-v2"` matches the organizer's nominal reference identifier (`128.0`), which is neither a qualified baseline nor a proved total-computation bound.
- **Message Domain & Walk Function:** Every evaluated message is a valid 128-byte (two-block, single-chunk) byte string `P* || M(x)`, where `P*` is the fixed 64-byte Block-1 prefix deterministically selected by the exhibited offline Phase-0a scan (`N_scan = 2^25`), and `M: {0,1}^256 -> {0,1}^512` is a fixed injective bit-placement map (Section 2). Because `P* || M(x)` is a two-block message within chunk 0, exact unkeyed 7-round BLAKE3 computes `CV* = compress_7(IV, P*, 0, 64, CHUNK_START)[:8]` and `blake3_r7(P* || M(x)) = compress_7(CV*, M(x), 0, 64, CHUNK_END | ROOT)[:8]`. The iterated walk function is `g(x) = blake3_r7(P* || M(x)) XOR Q`, where `Q` is the fixed 256-bit output-polarity mask absorbed at `0` gates by our static Boolean circuit. Since `M` is injective and `XOR Q` is a bijection on `{0,1}^256`, any distinct `x_1 != x_2` with `g(x_1) == g(x_2)` yields distinct 128-byte messages `P* || M(x_1) != P* || M(x_2)` whose complete 256-bit `blake3-r7` digests are identical.
- **Core Technical Advances:**
  1. **MSB-to-LSB Bit-Stealing with LSB-1 Constant Selection (`44,047` Gates):** Rather than placing all 256 variable bits in `m[8..15]` (`R1..6 = 41,520` gates), we steal the 4 lowest bits of `m[12]` (`m[12][0..3] = 0x1`, setting LSB bit 0 to `1` at zero extra gates in `R1..6` via 2-gate XNOR+OR at bit 0) and place those 4 variable bits at bit 31 of `m[1], m[3], m[5], m[7]`. In each of Rounds `1..6`, adding a variable bit at bit 31 of `m[1,3,5,7]` preserves the 4-gate bit-30 `NAE3` constant optimization and costs only `+1` XOR gate per word (`+4`/round), while fixing `m[12][0..3] = 0x1` collapses the bottom 4 columns of `add3` from `(FA, 4->3, MDFA, MDFA)` to `(XNOR+OR, FA, FA, FA)` (`-15`/round), saving a net `-11` gates/round (`-66` gates across Rounds `1..6`: `41,454` vs `41,520`). Combined with offline Phase-0a selection of `(P*, sl=2, m0=1, ks=(7,0,1,0))` so all four Round-0 column quarter-rounds `G0..G3` incur `0` carry gates (`G0..G3 = 0`) and Round-0 diagonal quarter-rounds `G4..G7` collapse to `2,337` gates, the complete 7-round step circuit uses exactly `44,047` two-input Boolean gates (`36,077 XOR`, `5,897 AND = 2,040 AND + 3,857 ANDN`, `2,073 OR`, `3,857` zero-cap `NOT`) with **zero dead nodes** (`44,304 = 1 const + 256 inputs + 44,047 live gates`), zero hash-table memoization, `PEAK_REGS = 773 <= 1,024`, and `misplaced = 0` (zero `MOV`s).
  2. **100% Exhibited Offline Ahead-of-Time Synthesis (`<= 925 KiB << 1 MiB`) + Compile-Time Fixed-Wiring Phase-1 Execution:** Both offline Phase 0a (the exact `2^25`-prefix scan deterministically returning `idx = 22653223`, `sl = 2`, `m0 = 1`, `ks = (7, 0, 1, 0)`, peak RAM `<= 28,672 B << 1 MiB`) and offline Phase 0b (the zero-hash-table linear-time rolled-loop circuit builder over explicitly charged arrays `NODES`, `LAST_USE`, `REG_OF`, `OUT_TARGET`, `POL`, `WIRES`, and `STEP_CODE_WORDS`, `< 64` live scalar registers, `< 5 KiB` code, peak RAM `924,768 B << 1 MiB`) depend **solely on the fixed public BLAKE3 `IV`** (zero random coins) and are exhibited verbatim in Appendix A and 100% charged in `gate-ledger.json` (including all addressed-memory reads/writes and subword mux/replace lowerings) and `preprocessing_log2`. Phase 0 runs offline ahead-of-time once (separate from the online Phase 1/2/3 resident image) to synthesize the compile-time fixed static combinational Boolean circuit `step_b3_r7_x64` (and fixed constants `(P*, sl, m0, K*, Q)`). During online Phase 1, `step_b3_r7_x64` executes strictly as **compile-time fixed wiring** over fixed 64-bit bit-plane registers `R[0..772]` (fixed-address reads and unconditional fixed-destination writes = `0` addressing gates under `collision-gates-v3`, zero runtime codegen, zero runtime instruction-table fetch/decode, zero indirect register-file addressing); its 32-byte-aligned static 5-byte native code-image footprint (`220,256 B`, explicitly disclosed under `H3-machine-convention`) is counted inside the `<= 1 MiB` online Phase-1/2 resident memory bound. Because every bit of `(P*, sl, m0, K*, Q)` and `step_b3_r7_x64` is uniformly derived by the charged Phase-0 algorithm from the public `IV`, `nonuniform_advice_log2_bytes = 0` (and even if the 69-byte offline-to-online tuple `(P*, sl, m0, K*, Q)` were counted separately as advice, it is `69 B <= 128 B` and already included in the `4,096 B` metadata budget).
  3. **Aligned `98,304`-Entry Flat DP Array + Deterministic In-Place Heapsort (`1,041,544 B <= 1 MiB`):** Under explicitly disclosed `H3-machine-convention` (fixed-width 5-byte / 40-bit 3-address 1,024-register native ISA; every phase offline and online uses `<= 773 < 1,024` live registers), online Phases 1 & 2 hold the 32-byte-aligned static step code (`220,256 B`), `24,576 B` of online Phase 1/2/3 control and handler code (`4,915` 5-byte instructions, `> 2.2x` headroom over `~2,200` actual online instructions; offline Phase 0a/0b binaries are strictly non-resident during online execution), `6,184 B` for `R[0..772]`, `4,096 B` of metadata, and `786,432 B` for the aligned flat append-only `uint64_t[98,304]` DP array (`24,576 <= 32,768` aligned 256-bit words, `address_bits = 15`), totaling `1,041,544 B <= 1,048,576 B` (`7,032 B` spare below `1 MiB`). Setting `theta = 23 / 2^116` (`mu_dp = 93931.27`, `14.27` sigma below `R_MAX = 98,304`, Chernoff `Pr[F_ovf] < 10^-41`, zero overwrites) pairs with a 63-gate Stage-1 AND-tree, a 15-gate 16-bit primitive LFSR (`EPOCH_LEN = 65,535`), and a single-branch unified Slow Path A.
  4. **Ultra-Conservative Non-Asymptotic Probability Proof (`P_ideal >= 0.3905500000`, `P_real >= 0.3900500000 > 0.39`):** Under declared `H1-random-function-model` with explicit total-variation transfer margin `delta_TV <= 0.0005` on the binary collision-success indicator `Y_g in {0,1}`, we prove an unconditional finite ideal-function lower bound `P_ideal >= 0.3905500000` (explicitly excluding all 64 active unfinished trails via `F_active <= 64*E*L/2^256` so zero cycles of any length occur on `NOT(F_active U F_head)`, bounding `F_late_tail` via the exact unconditional renewal identity `sum_{r>=0} N_rem(E, r) <= sum_{t=1}^E D_t` + prefix DP-indicator conditioning `I_{1..t-1}`, accounting for mid-epoch cutoffs `L_CUT_MIN >= 15.0 * L`, and bounding `F_tag`, `F_ovf`, `F_head`, `F_misc`), yielding `Pr_{S_0}[Y_g = 1] >= 0.3900500000 > 0.39`.

---

## 2. Bit-Stealing Message Map `M(x)` and Fixed Constants `(P*, K*, Q)`

Compile-time fixed Phase-0a search tables (statically unrolled in Appendix A):
- `K_EVEN[0..3] = [0x40000000, 0x40000001, 0xC0000000, 0xC0000001]` (the four 32-bit constants attaining `add3_const = 153` gates).
- `K_ODD1[0..1] = [0x40000000, 0x40000001]` (the two 31-bit lower constants attaining `add3_b31var = 154` gates with bit 31 variable).
- `INIT_D[0..3] = [0, 0, 64, 10]` (Block-2 BLAKE3 state words `v[12..15]` = `[counter_lo=0, counter_hi=0, block_len=64, flags=CHUNK_END|ROOT=10]`).

The fixed 64-byte Block-1 prefix `P*` (16 little-endian 32-bit words, deterministically returned by `phase0_scan()` in Appendix A over `idx = 0 .. 33,554,431` with `THRESH = 40`) is:
- `P*[0] = 22653223` (`0x0159a927`), `P*[1] = 0`, `P*[2] = 0x20261229`, `P*[3..15] = 0`.
- `P*` hex (64 bytes): `27a95901000000002912262000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`.
- Resulting Block-1 chaining value `CV* = compress_7(IV, P*, 0, 64, CHUNK_START)[:8]`:
  `CV* = [0x3cda0f1a, 0xfe43398a, 0xf3c7cb3b, 0x49fa3c31, 0xe2e224e2, 0x99c4a7c4, 0x1edea48a, 0x99b89457]`.

The 64-byte Block-2 message words `m[0..15]` are formed from the 256-bit walk state `x = (x_0, ..., x_255)` by the fixed injective bit map `M(x)` (`sl = 2`, `m0 = 1`, `ks = (7, 0, 1, 0)` where column `c` selects `K_EVEN[ks[c] >> 1]` and `K_ODD1[ks[c] & 1]`):
- Constant words `m[0], m[2], m[4], m[6]` (`0` variable bits each): `0xc0000001, 0x40000000, 0x40000000, 0x40000000`.
- Bit-31-stolen words `m[1], m[3], m[5], m[7]` (`1` variable bit each at bit 31; bits `0..30` fixed):
  `m[1] = 0x40000001 | (x_0 << 31)`, `m[3] = 0x40000000 | (x_1 << 31)`, `m[5] = 0x40000001 | (x_2 << 31)`, `m[7] = 0x40000000 | (x_3 << 31)`.
- Full 32-bit variable words `m[8], m[9], m[10], m[11], m[13], m[14], m[15]` (`224` variable bits total):
  `m[8] = x[4..35]`, `m[9] = x[36..67]`, `m[10] = x[68..99]`, `m[11] = x[100..131]`, `m[13] = x[160..191]`, `m[14] = x[192..223]`, `m[15] = x[224..255]`.
- LSB-fixed word `m[12]` (`28` variable bits in bits `4..31`; bits `0..3` fixed to `0x1`):
  `m[12] = 0x00000001 | (x[132..159] << 4)`.
- Total variable bits: `4*0 + 4*1 + 7*32 + 28 = 256`. Because every bit `x_0..x_255` maps to a distinct bit position of `m[0..15]`, `M` is injective (`x_1 != x_2 => M(x_1) != M(x_2)`).
- Fixed 256-bit output-polarity walk mask `Q` (absorbing final output polarities into `g(x) = blake3_r7(P* || M(x)) XOR Q` at `0` gates):
  `Q = 0xfc5c3498a8ac823d8b3aa76e54454dc496ba98c3fe556159df694a78d100c05c` (little-endian 32 bytes).

---

## 3. Complete Closed-Form Algebraic Specification of the `44,047`-Gate Static `OptDag`

Every gate of the compile-time fixed combinational Boolean circuit `step_b3_r7_x64` is deterministically defined by the closed-form bit-level Boolean subcircuits below over `{XOR, AND, OR, NOT}` (with `NOT` free at `0` gates and `OR(a,b) = ~(~a & ~b)` at `1` gate) and the exact Round-0 constant/identity-folding adder lowering exhibited verbatim in Phase 0b (Appendix A). Complement polarities are pushed forward statically during offline Phase 0b so every gate of `step_b3_r7_x64` is one of `XOR`, `AND`, `OR`, or `ANDN(a,b) = a & ~b` (charged as `not[64]` at `0` + `and[64]` at `64`).

### 3.1 Primitive Bit-Slice & 32-Bit Word Subcircuits

1. **5-Gate Full Adder `FA(a, b, c) -> (s, cout)`:**
   `p = a ^ b`; `s = p ^ c`; `t = a ^ c`; `u = p & t`; `cout = a ^ u` (`5` gates: `4 XOR, 1 AND`). Constant inputs fold via `FA(a,b,0) = (a^b, a&b)` (`2`) and `FA(a,b,1) = (~(a^b), a|b)` (`2`).
2. **4-Gate Bit-30 `NAE3` Slice (`a + b + c + 1 mod 4`):**
   `p = a ^ b`; `s = ~(p ^ c)`; `q = b ^ c`; `cout = p | q` (`4` gates: `3 XOR, 1 OR`). Exact check on all 8 inputs: `cout = 1` iff `a+b+c in {1,2}`, matching `floor((a+b+c+1)/2) mod 2`.
3. **8-Gate Demenkov-Kojevnikov-Kulikov-Yaroslavtsev `MDFA(d1, x2, x3, u, q) -> (s, u', q')`:**
   Given token pairs `(d1 = x1 ^ x2, x2)` and `(u, q = u ^ v)` where `C_in = u + (u ^ q) in {0,1,2}`, computes `s = S mod 2` and `(u', q')` with `u' + (u' ^ q') = floor(S/2)` for `S = x1 + x2 + x3 + u + (u ^ q)`:
   `g1 = d1 ^ x3`; `s = g1 ^ q`; `g2 = x2 ^ x3`; `g3 = d1 | g2`; `g4 = g1 ^ u`; `g5 = (~q) & g4`; `q' = g3 ^ g5`; `u' = g1 ^ g5` (`8` gates; at bit 30 omit `u'` -> `7` gates). Adding `d1 = x1 ^ x2` gives `9` gates per middle bit (`2..29`) and `8` gates at bit 30.
4. **8-Gate Exact `4 -> 3` Slice `ADD4(a, b, c, cin) -> (s, u', q')` (mode 1 -> mode 2 transition):**
   `v4 = a ^ b`; `u' = a & b`; `v5 = a | b`; `v6 = c ^ cin`; `v7 = c ^ v4`; `s = cin ^ v7`; `v9 = (~v6) & v7`; `q' = v5 ^ v9` (`8` gates; omit `u'` at bit 30 -> `7` gates).
5. **6-Gate `MDFA'(d1, x2, u, q)` (when `x3 = 0` in mode-2):**
   `s = d1 ^ q`; `c0 = d1 & q`; `aa = x2 & (~d1)`; `bb = u & (~q)`; `t = aa ^ bb`; `q' = t ^ c0`; `u' = aa` (`6` gates + `1` for `d1 = a^b` = `7` gates).
6. **Exact 32-Bit Modular Adders in Rounds `1..6` (and Constant-Folding `add2`/`add3` in Round 0):**
   - `add2(A, B)`: bit 0 HA (`2`), bits `1..30` FA (`30*5=150`), bit 31 XOR (`2`) = **`154` gates**.
   - `add3_const(A, B, K)` for `K in K_EVEN`: bit 0 (`2`: HA if `k0=0`, XNOR+OR if `k0=1`), bits `1..29` FA (`29*5=145`), bit 30 `NAE3` (`4`), bit 31 XOR (`2`, polarity folded for `k31`) = **`153` gates**.
   - `add3_b31var(A, B, m_j)` (`m[1], m[3], m[5], m[7]`: `k0 in {0,1}, k30=1`, bit 31 variable): bits `0..30` identical to `add3_const` (`151`), bit 31 `a31 ^ b31 ^ m31 ^ c31` (`3`) = **`154` gates**.
   - `add3_var(A, B, m_j)` (`m[8..11], m[13..15]`, all 32 bits variable): bit 0 FA (`5`), bit 1 `ADD4` (`8`), bits `2..29` `1 XOR + MDFA` (`28*9=252`), bit 30 `1 XOR + 7-gate MDFA` (`8`), bit 31 3-XOR (`3`) = **`276` gates**.
   - `add3_z4m1(A, B, m[12])` (`m[12][0..3] = 0x1`, bits `4..31` variable): bit 0 XNOR+OR (`2`, exact carry `a0 | b0` in `{0,1}`), bits `1..3` FA (`3*5=15`), bit 4 `ADD4` (`8`), bits `5..29` `1 XOR + MDFA` (`25*9=225`), bit 30 (`8`), bit 31 (`3`) = **`261` gates** (`-15` gates vs `276`, identical to `m0=0` in `R1..6` while giving an extra Round-0 constant-folding degree of freedom).
   - `add_const(X, C)` & Round-0 constant-folding `_add_columns` / `_add_unfolded`: folds all constant bits (`0/1` literals) per column into a 32-bit constant `C` and propagates mode-1 (`c in {0,1}`) / mode-2 (`(u, q)`) carries exactly as exhibited in `emit_add_cols` and `emit_add_unfolded` (Appendix A Phase 0b).

### 3.2 Exact Per-Round & Per-Gate-Type Accounting (`44,047` Total Gates, Zero Dead Nodes)

- **Round 0 (`G0..G3`):** For `(P*, K*)`, all 4 column quarter-rounds satisfy `C_8[23] = C_9[23] = C_10[23] = C_11[23] = 0`, so `G0 = G1 = G2 = G3 = 0` gates (single variable bits at `v[0..3][31]`, `v[4..7][16]`, `v[8..11][23]`, `v[12..15][23]`; all remaining 496 bits constant).
- **Exact Per-Round & Per-Op Gate Breakdown (after Phase-0b polarity pushing; zero dead nodes, `44,304 = 1 const + 256 inputs + 44,047 live gates`):**

| Stage | `XOR` | Pure `AND` | `ANDN` (`and`+`not`) | `OR` | **Total Gates** |
| --- | ---: | ---: | ---: | ---: | ---: |
| Round 0 `G4` | `465` | `49` | `58` | `39` | **`611`** |
| Round 0 `G5` | `449` | `32` | `62` | `39` | **`582`** |
| Round 0 `G6` | `407` | `32` | `58` | `30` | **`527`** |
| Round 0 `G7` | `468` | `42` | `60` | `47` | **`617`** |
| Round 1 | `5672` | `301` | `607` | `329` | **`6909`** |
| Round 2 | `5672` | `324` | `593` | `320` | **`6909`** |
| Round 3 | `5672` | `292` | `608` | `337` | **`6909`** |
| Round 4 | `5672` | `332` | `598` | `307` | **`6909`** |
| Round 5 | `5672` | `304` | `629` | `304` | **`6909`** |
| Round 6 | `5672` | `332` | `584` | `321` | **`6909`** |
| Feed-Forward | `256` | `0` | `0` | `0` | **`256`** |
| **Total (`step_b3_r7_x64`)** | **`36077`** | **`2040`** | **`3857`** | **`2073`** | **`44047`** |

- **Total Charged Ops per 64-Lane Batch:** `36077` `xor[64]`, `5897` `and[64]` (`2040` pure `AND` + `3857` `ANDN`), `2073` `or[64]`, and `3857` zero-cap `not[64]`. Bit-exact 64-lane equivalence against complete 128-byte 7-round unkeyed BLAKE3 `XOR Q` is verified inside `experiments/verify_blake3_r7.py` against its embedded reference compression, and all 256 organizer-seeded 10-bit masked pairs returned by the isolated Docker experiment are independently recomputed by the organizer harness via `verifier/blake3.py:blake3` on mask `0x03ff`.
- **Compile-Time Fixed-Wiring Execution:** Offline Phase-0b register allocation assigns all `44,047` static gates to `PEAK_REGS = 773 <= 1,024` fixed 64-bit bit-plane registers `R[0..772]` with `misplaced = 0` (output bit `i` lands directly in `R[i]` for every `i in 0..255`, zero `MOV`s). Because Phase 0 depends solely on the fixed public `IV`, `step_b3_r7_x64` is a **compile-time fixed combinational Boolean circuit** (zero runtime fetch/decode/register-file addressing under `collision-gates-v3`: every read is a fixed-address read and every write is an unconditional fixed-destination write = `0` addressing gates). Its static 5-byte native code-image footprint (`220,235 B`) is conservatively counted inside Phase-1 resident RAM.

---

## 4. Complete Algorithm Specification (Phases 0a, 0b, 1, 2, 3)

### 4.1 Offline Phase 0a & 0b: Prefix Scan & Zero-Hash-Table Linear Circuit Synthesis (100% Charged)

Phase 0 executes offline once ahead-of-time from the public BLAKE3 `IV` (zero random coins), with every operation, subword lowering, and addressed-memory access exhibited verbatim in Appendix A and charged in `gate-ledger.json` and `preprocessing_log2`.

1. **Phase 0a (`phase0_scan`, scratchpad `SCR[0..255]`, `address_bits = 8, width = 32`, conservatively sized at `8,192 B` = `256` aligned 256-bit words using low 32 bits per word):**
   Iterates `idx = 0 .. N_scan - 1` (`N_scan = 2^25 = 33,554,432`), with early-exit caps `P0_PPASS_CAP = 65,536` and `P0_TUPLE_CAP = 1,048,576` (hence `phase0a_b3_compressions` has `count_basis = "program_enforced_limit"`):
   - Computes `cv = compress_7(IV, P_idx, 0, 64, CHUNK_START)[:8]` (`<= 33554432` `blake3-compression` at `59,115`).
   - Runs the statically unrolled `4 x 8 = 32` column evaluations (`K_EVEN`, `K_ODD1`, `INIT_D`, `IV`, `cv` compile-time fixed scalars, zero ROM indexing) storing `col_a[32], col_b[32], col_c[32], col_d[32], vlist[32], cnt[4]` in `SCR[32..195]` (`<= 256` slots, `ab=8, w=32`), plus the fast `ctz` filter (`max_c`, `max_ab`, `max_abz` against `THRESH = 40`): actual worst-case `~7,524` 32-bit ops (`add/sub=154, ctz=137, scmp=127, ucmp=125, select=96, eq=63, and/or/xor=32`, all caps `<= 154 = add[32]`), `<= 2,048` `SCR` reads, `<= 256` `SCR` writes, `<= 1,024` branches; charged conservatively at **`16,384`** 32-bit ops (`add[32]=154`), `1,024` branches (`1,532`), `2,048` `SCR` reads, `256` `SCR` writes per prefix.
   - Prefixes passing `c_sum + ab_sum + best_ex >= 40` enter the 4-tuple scan under hard cap `ppass_count < P0_PPASS_CAP = 65536` (observed `31,185 < 65,536`; ledger charges `P0_PPASS_EXEC = 65537` incl. abort check). Hoisting `c0..c3 = SCR[192..195]` and statically unrolling the 4-way `ab0..ab3` loop in `tuple_ctz_score`, worst-case `(8,8,8,8)` executes `4,096` tuples × (`16` `SCR` reads = `65,540` total reads, `~128` 32-bit ops = `~525k` ops, `<= 13,457` branches); charged conservatively at **`1,048,576`** 32-bit ops (`add[32]=154`), **`32,768`** branches (`1,532`), and **`131,072`** `SCR` reads (`ab=8, w=32`) per passing prefix (`> 2x` worst-case headroom on every row).
   - Tuples passing `tuple_ctz_score >= 40` invoke the fast column-cost proxy scorer `eval_diag_cost` (using fixed shift-by-1 registers, zero variable shifts; 4 full diagonals + 8 inlined `(sl, m0)` stolen-slot diagonals = 12 `eval_diag_cost` = 48 `add3_diag_cost` calls, `~44k–67k` ops/tuple, `<= 48` `SCR` reads/tuple) under hard cap `tuple_count < P0_TUPLE_CAP = 1048576` (observed `843,415 < 1,048,576`; ledger charges `P0_TUPLE_EXEC = 1048577` incl. abort check at **`131,072`** ops/tuple at `1,532` and **`128`** `SCR` reads/tuple at `ab=8, w=32`).
   - Deterministically returns `(best_idx = 22653223, best_sl = 2, best_m0 = 1, best_ks = (7, 0, 1, 0))` (proxy score `2,340`; exact `LinearOptDag` Round-0 total `2337`, full 7-round total `44047`).

2. **Phase 0b (`phase0_build_circuit`, Zero-Hash-Table Linear Rolled-Loop Static Circuit Synthesizer, Peak RAM `924,768 B << 1 MiB`):**
   Exhibited verbatim in Appendix A with zero hash tables, zero dynamic allocation, `< 64 << 1,024` scalar registers, compact rolled loops (`< 1,000` 5-byte instructions = `< 5 KiB`, budgeted at `16,384 B`), and explicit 256-bit aligned subword lowerings (`load/store_u64_w256`, `load/store_u32_w256`, `load/store_u16_w256`, `load/store_u8_w256`, and byte-wise `emit_step_code_5b` — zero `var_shift[256]`!):
   - Computes `CV* = blake3_r7_compress(IV, P*, 0, 64, 1)[:8]` (`1` `blake3-compression` explicitly charged in `phase0b_b3_compressions`).
   - Uses six fixed-size offline arrays (every array explicitly aligned to 256-bit word domains and 100% charged in `gate-ledger.json`): `NODES[0..45055]` (`uint64_t`, `360,448 B`, `ab=14`), `LAST_USE[0..45055]`, `REG_OF[0..45055]`, and `OUT_TARGET[0..45055]` (`uint16_t`, `90,112 B` each, `ab=12`), `POL[0..45055]` (`uint8_t`, `45,056 B`, `ab=11`), `WIRES[0..2047]` (`uint32_t`, `8,192 B` = `256` aligned 256-bit words, `ab=8, w=256`, holding `v[0..511]`, `cur_m[512..1023]`, `tmp_m[1024..1535]`, `out_lit[1536..1791]`, `ZERO_W32[1792..1823]`, and `TMP_W[1824..1855]`), plus the 32-byte-aligned output image `STEP_CODE_WORDS` (`6,883` aligned 256-bit words = `220,256 B`, `ab=13`), `IN_USE[0..15]` (`16 × uint64_t = 128 B` fixed registers), Phase-0b rolled code (`16,384 B`), and metadata (`4,096 B`). Peak offline Phase-0b synthesis RAM is `924,768 B << 1,048,576 B` (`123,808 B` spare).
   - Pass A runs compact rolled loops over `WIRES` emitting exact `44,304` nodes (`0` dead nodes; `< 101,000` `load_u32_w256` + `< 37,000` `store_u32_w256` => `< 138,000 <= 262,144` aligned reads and `< 37,000 <= 65,536` aligned writes on `WIRES`, `ab=8, w=256`); Pass B pushes polarities forward in-place and packs `Q` (fixed shift-by-1 `q_bit`, zero variable shifts); Pass C computes `LAST_USE`, populates `OUT_TARGET[0..45055]`, assigns fixed registers `R[0..772]` via unrolled 16-word `IN_USE[0..15]` bit ops (`1 var_shift[64]=1163`, `ctz64=312`), and writes the `44,047` static 5-byte instructions of `step_b3_r7_x64` via byte-wise `emit_step_code_5b` (`5 * 44,047 = 220,235 <= 262,144` reads & writes at `ab=13`).
   - Total actual non-memory ops across Passes A/B/C (including all 8-way `u32`, 16-way `u16`, and 32-way `u8` subword mux/replace ops) are `~50M–65M`, conservatively charged at **`134,217,728`** ops (`conditional-branch256 = 1,532`, `> 2x` headroom), plus `524,288 R / 262,144 W` on `ab=14`, `1,048,576 R / 524,288 W` on `ab=12`, `262,144 R / 131,072 W` on `ab=11`, `262,144 R / 65,536 W` on `ab=8` (`WIRES`), and `262,144 R / 262,144 W` on `ab=13`.

### 4.2 Phase 1: `K = 64` Bit-Sliced Walk, 16-Bit LFSR Epoch Control, and Flat Append-Only DP Array

- **Parameters & Hard Program-Enforced Limits:**
  - Parallel lanes: `K = 64`.
  - Epoch length: `EPOCH_LEN = 65535` (`2^16 - 1`), counted by the 16-bit primitive LFSR `x^16 + x^14 + x^13 + x^11 + 1` (`fb = lfsr[0] ^ lfsr[2] ^ lfsr[3] ^ lfsr[5]`; `lfsr = (lfsr >> 1) | (fb << 15)`, exact period `65,535`, initialized to `0x0001`).
  - Total epochs: `N_EPOCHS = 80892559734208710762033574869030`; total batches: `N_BATCHES = N_EPOCHS * 65535 = 5301293902181367859789870329041881050`; total walk evaluations: `E = 64 * N_BATCHES = 339282809739607543026551701058680387200`.
  - DP predicate `DP(y)`: `y[0..110] == 0` AND `(y[111..115] < 23)`, i.e. `NOT(y[115] & (y[114] | (y[113] & y[112] & y[111])))` (`23 = 0b10111`, `3 and[64] + 1 or[64]`, verified exhaustively over all `32` 5-bit values). Exact density `theta = 23 / 2^116 = (23/32) * 2^-111`; mean trail length `L = 2^116 / 23`.
  - Disjoint 47-bit tag: `tag47 = y[116..162]` (bit-disjoint from predicate bits `0..115`).
  - Flat append-only DP array: `DP[0..98303]` of `uint64_t`, packing `entry = (tag47 << 17) | trail_id` (`R_MAX = 98304`, `24,576 <= 32,768` aligned 256-bit words, `address_bits = 15`, `width = 256`).
  - Trail length cap: `D_EPOCHS = 1614729037877669384015624014`, `DELTA = D_EPOCHS * 65535 = 105821267497313063081463919757490`, `L_CAP_EPOCHS = 512 * D_EPOCHS = 826741267393366724615999495168`, `L_CAP_ACTUAL = L_CAP_EPOCHS * 65535 = 512 * DELTA = 54180488958624288297709526915834880`, guaranteeing every trail (regardless of mid-epoch start offset `0..65534`) runs at least `L_CUT_MIN = L_CAP_ACTUAL - EPOCH_LEN = 54180488958624288297709526915769345 >= 15.0 * L` steps before truncation.
  - Hard program-enforced slow-path budgets (each checked before execution, exiting cleanly to Phase 2 if hit; ledger rows charge `+1` for the final abort-triggering check!):
    - `S_SLOW_MAX = floor(N_BATCHES / 63) + N_EPOCHS = 84228414816581317596315530861248094` (`S_SLOW_CAP = 84228414816581317596315530861248095` incl. abort check).
    - `S2_MAX = ceil(N_BATCHES / 2^20) = 5055707838231437549390669182818` (`S2_CAP = 5055707838231437549390669182819` incl. abort check).
    - `D_DISP_MAX = 1 + S2_CAP + N_EPOCHS = 85948267572440148311424244051850` (slow-path dispatcher invocations).
    - `R_MAX = 98304` (DP table capacity; `dp_count < R_MAX`).
    - `T_CUT_MAX = 64` (trail truncation cap; `cut_count < T_CUT_MAX`).
    - `DP_EVENTS_MAX = R_MAX + T_CUT_MAX = 98368` (`DP_EVENTS_CAP = 98369` incl. abort check).
    - `TRAIL_MAX = R_MAX + T_CUT_MAX + 64 = 98432 < 2^17 = 131,072` (guarantees `trail_id` fits in 17 bits).

- **Exact Phase-1 Execution Structure (exhibited verbatim in Appendix A):**
  1. **Startup (`Phase 1a`):** Compute `CV*` (`1` `blake3-compression`), draw fresh uniform 256-bit `S_0` (`independent-uniform-random256 = 0`), initialize statically unrolled fixed registers `lane_tid[0..63]` and `lane_epochs[0..63]`, and scatter `S_0 ^ j` across all 64 lanes into fixed registers `R[0..255]` via the statically unrolled `256`-op `select64` sequence (`6` `select64` using compile-time constants `LANE_MASK[0..5]` + `250` `select64` broadcast ops; zero addressed memory, zero variable shifts; `< 512` total startup ops, conservatively charged at `4,096` × `1,532`).
  2. **Inner Fast Path (`<= N_BATCHES` iterations, hard stop at `epoch_idx == N_EPOCHS`):**
     - `step_b3_r7_x64(R[0..772])`: compile-time fixed-wiring Boolean circuit executing exact `36077 xor[64]`, `5897 and[64]`, `2073 or[64]`, `3857 not[64]`.
     - Stage-1 12-bit DP filter: `z1 = R[0] | ... | R[11]` (`11 or[64]`), followed by exact 63-gate constant-all-ones AND-tree (`1 and[32] + 1 and[16] + 1 and[8] + 7 and[1] + 1 not[1]`; fixed bit slices = `0`).
     - 16-bit primitive LFSR: `3 xor[1]`, fixed rotate wiring (`0`), exact 15-gate constant-`0x0001` OR-tree (`1 not[1] + 1 or[8] + 7 or[1] + 1 not[1]`).
     - Combined fast-path trigger: `slow = s1_hit | ep_done` (`1 or[1]`); `if slow == 0: goto inner_loop_head` (`1 conditional-branch256`, `0` extra `not[1]`, total exact `3` `not[1]` per batch).
  3. **Unified Slow Path A (`<= S_SLOW_CAP` executions, incl. final abort check):**
     - `slow_ovf = (slow_count >= S_SLOW_MAX)` (`1 ucmp[128] = 509`); `slow_count += 1` (`1 add[128] = 634`).
     - `z2 = z1 | R[12] | ... | R[27]` (`16 or[64]`); `s2a_hit = (z2 != 0xFFFFFFFFFFFFFFFF)` (`1 not_equal[64] = 127`). Note that if `s1_hit == 0` then `z1 == ~0`, so `z2 == ~0` and `s2a_hit == 0` identically.
     - `dispatch = slow_ovf | s2a_hit | ep_done` (`2 or[1]`); `if dispatch == 0: goto inner_loop_head` (`1 conditional-branch256`).
  4. **Slow-Path Dispatcher (`<= D_DISP_MAX` executions):**
     - `if slow_ovf != 0: goto phase2`; `if s2a_hit != 0: stage2b()` (executed **before** `epoch_update` so any DP hit on batch `N_BATCHES` is recorded before exit); `if ep_done != 0: epoch_update()`; `goto inner_loop_head` (`4` branches per dispatch).
  5. **Stage-2b (`<= S2_CAP`), DP Insert & Restart (`<= DP_EVENTS_CAP`), and Outer Epoch Update (`<= N_EPOCHS`):**
     - Stage-2b uses `94 <= 128` ops per call (all caps `<= 1,532`).
     - Inside `dp_insert_loop(dp_mask)` and `restart_lane(j, mask_j, do_append, tag47)`, `mask_j = 1ULL << j` is computed ONCE (`1 variable_logical_shift[64] = 1,163` per event) and passed to `restart_lane`; all reads/writes to compile-time fixed registers `lane_tid[0..63]` and `lane_epochs[0..63]` use the exhibited statically unrolled 64-way `equal[8]` + `select[32]`/`select[128]` scan (zero addressed memory), and `store_dp_u64` uses the exhibited `replace_lane4_u64` (`4 eq[8] + 4 sel[64]`) + `1` read + `1` write at `address_bits=15, width=256` (`< 1,350` total non-memory ops/event, conservatively charged at `2,048` × `1,532` across all `DP_EVENTS_CAP = 98369` events).

### 4.3 Phase 2: Deterministic In-Place Heapsort & Adjacent Scan on `DP[0..dp_count-1]`

Phase 2 runs in-place on `n = dp_count <= R_MAX = 98304` packed `uint64_t` entries stored in `DP_WORDS[0..24575]` (`address_bits = 15, width = 256`), using the exhibited `load_dp_u64(idx)` (`1` aligned 256-bit read + exhibited `mux4_u64` = `5` ops) and `store_dp_u64(idx, val)` (`1` aligned 256-bit read + exhibited `replace_lane4_u64` = `8` ops + `1` aligned 256-bit write). Build-heap (`<= 2*R_MAX` sift iterations) + extract-max (`<= 16*R_MAX` sift iterations) + adjacent scan (`<= R_MAX` reads) execute at most `<= 78*R_MAX` reads, `<= 38*R_MAX` writes, and `<= 650*R_MAX` non-memory ops — conservatively charged at `128 * R_MAX` reads (`width=256, address_bits=15`), `64 * R_MAX` writes (`width=256, address_bits=15`), and `1,024 * R_MAX` non-memory ops (`conditional-branch256 = 1,532`). On the **first** adjacent entry pair with equal 47-bit tags and distinct 17-bit `trail_id`s, Phase 2 records `(tid_a, tid_b)` and breaks immediately to Phase 3.

### 4.4 Phase 3: Cap-Exact Checkpointed Width-32 Retrace & Full-Hash Verification (At Most 1 Pair)

If Phase 2 found no matching tag pair (`NO_MATCH`), `main()` exits immediately. Otherwise, Phase 3 reuses the dead `786,432 B` DP region as one unified 1,024-entry 256-bit checkpoint buffer `CHK[0..1023]` (`32,768 B << 786,432 B`, `address_bits = 10`, `width = 256`), with scalar offsets `base_a = 0` and `base_b = 512`. Every walk step `g_w32(x) = compress_7(CV*, M(x), 0, 64, CHUNK_END | ROOT)[:8] XOR Q` is priced at `hash_caps["blake3-compression"] = 59,115` (with `M(x)` packed by compile-time fixed bit wiring = `0` gates).
- **Zero Dynamic Multiply / Zero Dynamic Shift:** Pass 2 precomputes `(diff_q, diff_r) = divmod_delta(diff)` ONCE, so `(mid * DELTA + diff) divmod DELTA == (mid + diff_q, diff_r)` directly without multiplication. Both `mul10_delta(blk)` and `divmod_delta(pos)` (valid for all `0 <= pos <= 512*DELTA`) are exhibited verbatim in Appendix A as 10-step fixed-shift-by-1 add/subtract loops (every op cap `<= 1,532`).
- **Bounds & Exact Compression Count:**
  - Pass 1A & 1B (`walk_store_chk`): `<= 2 * L_CAP_ACTUAL` compressions, `<= 1,024` aligned 256-bit checkpoint writes into `CHK[0..1023]`.
  - Pass 2 Binary Search (`lo = 0, hi = ceil(len_b / DELTA) <= 512`, `<= 9` iterations): since `mid < hi = ceil(len_b / DELTA)`, `mid * DELTA <= len_b - 1`, hence `(mid + diff_q) * DELTA + diff_r = mid * DELTA + diff <= len_a - 1 < 512 * DELTA`, guaranteeing `0 <= mid + diff_q <= 511` strictly in-bounds (`CHK[0..1023]`). Each call to bottom-tested `advance_g(x, r)` executes `<= r < DELTA` compressions and **at most `1` inner branch per compression** (`<= 9 * DELTA` compressions total in binary search; `<= 10` outer `r == 0` guard checks charged in `p3_outer_ctrl_ops`).
  - Pass 2 Alignment & Lockstep: `<= 1 * DELTA` compressions to align `xa` plus `<= 2 * DELTA` compressions in lockstep (`<= 12 * DELTA` total in Pass 2).
  - Final Full-Hash Verification: `4` literal 7-round compressions from standard `IV` on the two complete 128-byte messages `m1 = P* || M(xa)` and `m2 = P* || M(xb)`, followed by explicit distinctness (`xa != xb`, `not_equal[256]=511`) and full 256-bit digest equality (`d1 == d2`, `equal[256]=511`) checks (both charged in `p3_outer_ctrl_ops`).
  - Total compressions: `H_RETRACE = 2 * L_CAP_ACTUAL + 12 * DELTA + 4 = 109630833127216333352396620868759644` × `59,115`.
- **Exact Per-Step Control Accounting:** Every single retrace step executes at most `1 xor[256]` (`256`), `1 equal[256]` (`511`), `1 add[128]` (`634`), `1 equal[128]` (`255`, covering both `off == DELTA` and `off == r`), `1 or[64]` (`64`), `1 not_equal[64]` (`127`), `1 unsigned_compare[8]` (`29`), `2 or[1]` (`2`), `1 not[1]` (`0`), and `1 conditional-branch256` (`1,532`, bottom-tested in `walk_store_chk`, `advance_g`, and lockstep) = `3,410` gates/step, charged explicitly in 10 exact per-op categories across `H_RETRACE` steps, PLUS `p3_outer_ctrl_ops = 16,384` × `1,532` covering all outer `blk` loops, all `<= 10` `r == 0` guards in `advance_g`, `mul10_delta`, `divmod_delta`, binary-search control, swaps, and final distinctness + 256-bit digest equality checks (`< 6,000` actual ops), PLUS `64` reads and `1,024` writes on `CHK[0..1023]` (`address_bits = 10, width = 256`).

---

## 5. Peak Resident Memory Accounting & Disclosed Machine Convention (`H3-machine-convention`, `<= 1,048,576 B`, `memory_log2_bytes = 20`)

**Explicit Score-Critical Machine Convention (`H3-machine-convention`, declared in `claim.json`):** Memory accounting under `hashsmash-gate-tm-v3` (`memory_includes: ["code", ...]`) assumes a custom fixed-width **5-byte (40-bit), 1,024-register 3-address native ISA** (`bits40`: 8-bit opcode + three 10-bit register indices `0..1023`), where every offline and online phase uses strictly `<= 773 < 1,024` live registers (Phase 0a: `< 64`, Phase 0b: `< 64` using addressed `WIRES`, Phases 1/2: `773`, Phase 3: `< 64`) and offline Phase 0a/0b binaries run ahead-of-time and are strictly non-resident during online Phases 1/2/3. Under a wider instruction encoding (e.g., `6 B/instr`) or a narrow 16/32-register ISA requiring register spills for `773` live bit-planes, the resident footprint would exceed `1 MiB` and increase `normalizedTimeMemoryLog2`.

| Online Region (Phases 1 & 2 — Peak Across All Phases) | Exact Layout | Bytes |
| --- | --- | ---: |
| Static compile-time `step_b3_r7_x64` code (`STEP_CODE_WORDS`) | `44,047` × `5 B` (`220,235 B`), padded `+21 B` to `6,883` aligned 256-bit words | `220,256` |
| 64-lane bit-plane register file `R[0..772]` | `773` × `8 B` (`uint64_t`), `773 < 1,024` ISA regs | `6,184` |
| Online Phase 1, 2, 3 static control & handler code (non-resident Phase 0 excluded) | `4,915` 5-byte instructions (`> 2.2x` headroom over `~2,200` actual online instrs) | `24,576` |
| Fixed metadata (`lane_epochs[64]`, `lane_tid[64]`, `P*,CV*,K*,Q,S_0`, counters) | `64*16 + 64*4 + 192 + 2,624` B | `4,096` |
| Flat append-only DP array `DP[0..98303]` | `24,576` aligned 256-bit words (`address_bits=15`) | `786,432` |
| **Peak Resident Memory (Online Phases 1 & 2)** | **Sum of all online live regions** | **`1,041,544`** |
| **One-MiB Memory Floor (`2^20`)** | **Zero time-memory penalty (`7,032 B` spare)** | **`1,048,576`** |

- **Offline Phase 0a (separate ahead-of-time stage):** `SCR[0..255]` (`ab=8, w=32`, conservatively sized at `8,192 B` = `256` aligned 256-bit words using low 32 bits per word) + Phase-0a static code (`16,384 B` = `3,276` 5-byte instrs, `> 3.5x` headroom over `~862` actual instrs) + metadata/scalars (`4,096 B`) = **`28,672 B << 1,048,576 B`** (`< 64` live registers).
- **Offline Phase 0b (separate ahead-of-time stage):** `NODES[0..45055]` (`360,448 B`), `LAST_USE[0..45055]` (`90,112 B`), `REG_OF[0..45055]` (`90,112 B`), `OUT_TARGET[0..45055]` (`90,112 B`), `POL[0..45055]` (`45,056 B`), `WIRES[0..2047]` (`8,192 B`, `256` aligned 256-bit words, `ab=8, w=256`), `STEP_CODE_WORDS` (`220,256 B`), Phase-0b rolled-loop code (`16,384 B`, `> 3x` headroom over `< 1,000` actual instrs), and metadata/scalars (`4,096 B`), totaling **`924,768 B << 1,048,576 B`** (`123,808 B` spare, `< 64` live registers). Phase 0 completes offline and outputs `(P*, CV*, K*, Q, STEP_CODE_WORDS)` before online Phase 1 starts.
- **Online Phase 3:** Reuses the dead `786,432 B` DP buffer for `CHK[0..1023]` (`32,768 B << 786,432 B`), so peak resident memory across every offline and online phase never exceeds **`1,041,544 B <= 1,048,576 B`** (`memory_log2_bytes = 20`).

---

## 6. Non-Asymptotic Collision Success Probability Proof (`P_ideal >= 0.3905500000`, `P_real >= 0.3900500000 > 0.39`)

### 6.1 Declared Heuristic `H1-random-function-model`
Under `H1-random-function-model`, the fixed deterministic walk map `g(x) = blake3_r7(P* || M(x)) XOR Q` on `{0,1}^256` satisfies the total-variation transfer bound `|Pr_{S_0}[Y_g = 1] - Pr_{S_0,F}[Y_F = 1]| <= delta_TV = 0.0005` on the binary collision-success indicator `Y in {0,1}` against a uniformly random function `F: {0,1}^256 -> {0,1}^256` drawn independently of the fresh uniform master seed `S_0`. Empirical evidence in `experiments/verify_blake3_r7.py` verifies exact 64-lane bit-sliced circuit equivalence on full 256-bit outputs against its embedded 7-round BLAKE3 compression, exhaustive truth tables (`FA`, `NAE3`, `MDFA`, `MDFA'`, `ADD4`, `ge23`), zero dead nodes, Heapsort load/store bounds, and `256/256` organizer-seeded 10-bit masked walk trials independently checked by `verifier/blake3.py:blake3` on mask `0x03ff` (testing end-to-end DP + Heapsort + checkpointed retrace plumbing and 128-byte formatting); extrapolating random-function collision statistics to 256 bits relies on `H1-random-function-model` and is not proved unconditionally.

### 6.2 Finite Ideal-Function Lower Bound (`Pr[Y_F = 1] >= 0.3905500000`)

All lower bounds below are rounded strictly **downward** (`floor`) and all failure upper bounds strictly **upward** (`ceil`) to 10 decimal places. Consider the sequential evaluation stream of `E = 339282809739607543026551701058680387200` queries in Phase 1 (ordered by `(batch, lane)`), with `F` lazily sampled on each fresh input `x_t` producing output `y_t = F(x_t)`. Let `tau` be the index of the first output collision (`1 <= tau <= E`, i.e., the smallest `tau` such that `y_tau = y_s` for some `1 <= s < tau`, with head collisions `y_t in {S_0 ^ tid : 0 <= tid < TRAIL_MAX}` excluded separately by `F_head`).

1. **Exact Birthday Collision Lower Bound (`p_bday`):**
   Absent `F_head`, all inputs `x_1, ..., x_tau` prior to `tau` are pairwise distinct fresh queries. Using `1 - u <= exp(-u)` for all `u >= 0`:
   `Pr[tau <= E] = 1 - prod_{j=0}^{E-1} (1 - j / 2^256) >= 1 - exp(-E*(E - 1) / 2^257) >= 0.3916877013`.

2. **Exhaustive Failure Events (Union Bound, Zero Conditioning Gaps):**
   Because Stage-2b executes before `epoch_update` on every batch (Appendix A), any colliding DP reached on batch `N_BATCHES` is written to `DP[]` before Phase 1 exits. Conditioned on `tau <= E`, absent `F_active`, `F_cut`, and `F_head`, `y_s` lies on an already-completed (non-truncated) trail `T_v` whose DP is already in `DP[]` (with `|T_v| <= L_CAP_ACTUAL`); absent `F_late_tail`, `F_ovf`, and `F_misc`, `y_tau`'s lane reaches that same DP before `N_BATCHES` and before truncation and writes a second entry with identical 47-bit tag and distinct `trail_id`; absent `F_tag`, Phase 2's first adjacent matching tag pair is a true DP collision (not a false 47-bit tag match), and Phase 3 deterministically recovers and verifies the colliding 128-byte pair. Thus the algorithm fails only if at least one of the following mutually exhaustive events occurs:
   - **`F_active` (Collision onto any of the 64 currently-active unfinished trails):** At each query `t in 1..E`, the 64 currently active unfinished trails have backward lengths `A_0(t), ..., A_63(t)` each stochastically dominated by `Geom(theta)` independently of the fresh output `y_t = F(x_t)`, so `E[sum_{j=0}^{63} A_j(t)] <= 64 * L`. Summing `E[sum A_j(t)] / 2^256` over `t = 1..E` (subsuming both same-trail rho cycles of ANY length and cross-lane active merges):
     `Pr[F_active] <= 64 * E * L / 2^256 <= 0.0006773523`.
   - **`F_late_tail` (Late-tail after colliding onto an already-completed trail `T_v`):** Absent `F_active` and `F_cut`, `y_s` lies on an already-completed trail `T_v` with `|T_v| <= L_CAP_ACTUAL`, so the remaining distance `D(y_s) <= |T_v| - 1 < L_CAP_ACTUAL`. Let `t_0 = E - 64 * L_CAP_ACTUAL = 335815258446255588575498291336066954880`. For every `t <= t_0`, the remaining batch budget is `r(t) = N_BATCHES - ceil(t/64) >= L_CAP_ACTUAL > D(y_s)`, so `F_late_tail` is **deterministically impossible** for `t <= t_0`. For each `t > t_0`, condition pointwise on the prefix sequence of DP indicators `I_{1..t-1} = (1[DP(y_1)], ..., 1[DP(y_{t-1})])` with `sum I_{1..t-1} <= R_MAX` (which completely fixes every already-completed trail prior to `t`, the count `N_rem(t-1, r(t)) = sum_{s < t: completed} 1[D(y_s) > r(t)] <= N_rem(E, r(t))`, and leaves the fresh draw `y_t = F(x_t)` completely uniform over all `2^256` outputs). For each non-DP step `j <= t - 2`, `y_{j+1}` is uniform over the `2^256 - M_DP` non-DPs, of which at least `max(0, j - R_MAX)` were already visited, so avoiding collisions has probability `<= 1 - max(0, j - R_MAX)/(2^256 - M_DP) <= exp(-max(0, j - R_MAX)/2^256)`. Multiplying over `j = 0..t-2` (skipping at most `R_MAX` DP steps) yields the pointwise bound `Pr[tau > t - 1 | I_{1..t-1}, sum I_{1..t-1} <= R_MAX] <= exp(-t_0*(t_0 - 1)/2^257) * exp(2*R_MAX*E/2^256) <= 0.6144925243`. Multiplying by the fresh-draw hit probability `N_rem(t-1, r(t))/2^256 <= N_rem(E, r(t))/2^256` and applying the exact unconditional renewal identity `sum_{r=0}^{L_CAP_ACTUAL-1} 64 * N_rem(E, r) <= 64 * sum_{s=1}^E D_s` (each query `s` contributes `1` to `N_rem(E, r)` for at most `D_s` values of `r`, where `D_s` is the number of non-DP steps following `y_s` with `E[D_s] <= (1 - theta)/theta < L`), taking unconditional expectation gives `E[sum_{s=1}^E D_s] <= E * L` with zero stopping-count subtlety:
     `Pr[F_late_tail] <= 0.6144925243 * (64 * E * L / 2^256) <= 0.0004162280`.
   - **`F_cut` (Either colliding trail is truncated before reaching the shared DP):** Any trail started mid-epoch (`offset in 0..65534`) reaches `lane_epochs == L_CAP_EPOCHS` after `L_CAP_ACTUAL - offset >= L_CUT_MIN = 54180488958624288297709526915769345 >= 15.0 * L` steps. By an unconditional union bound over pairs `(s, t)` (`1 <= s < t <= E`, factor `E*(E-1)/2^257 < 1`), for each colliding trail both backward age and forward remaining length are stochastically dominated by independent `Geom(theta)` variables (`G_1 + G_2 - 1`):
     `Pr[F_cut] <= 2 * exp(-(L_CUT_MIN - 1) * theta) * (1 + (L_CUT_MIN - 1) * theta) <= 0.0000097889`.
   - **`F_tag` (47-bit tag false match among `<= R_MAX` distinct DP outputs):** Because `tag47 = y[116..162]` is bit-disjoint from `y[0..115]`, distinct DP outputs have independent uniform 47-bit tags:
     `Pr[F_tag] <= R_MAX * (R_MAX - 1) / 2^48 <= 0.0000343320`.
   - **`F_ovf`, `F_head`, and `F_misc`:**
     - `F_ovf`: Every fresh query is an independent `Bernoulli(theta)` DP (`mu_dp = 93931.27`, `14.27` sigma below `R_MAX = 98304`), and collisions contribute at most `96` replayed DPs (`Pr[>96 collisions] < 10^-150`). Multiplicative Chernoff with `delta = (98304 - 96)/mu_dp - 1 = 0.045530` gives `Pr[F_ovf] <= exp(-mu_dp * delta^2 / (2 + delta)) + 10^-100 < 10^-41`.
     - `F_head`: Collision onto any trail head `S_0 ^ tid` (`tid < TRAIL_MAX = 98432`): `Pr[F_head] <= TRAIL_MAX * E / 2^256 < 10^-33`.
     - `F_misc`: Hard-budget aborts (`S_SLOW_MAX`, `S2_MAX`, `T_CUT_MAX`). Because `F_active` already excludes **every** collision onto any of the 64 active trails across all `1..E`, on `NOT(F_active U F_head)` **zero non-DP cycles of any length occur**. The total number of non-cyclic collisions across `[1, E]` has mean `< 0.5` (`Pr[> 20 collisions] < 10^-25`). Every fresh trail of length `<= L_CAP_ACTUAL` has independent `Bernoulli(2^-12)` Stage-1 and `Bernoulli(2^-28)` Stage-2a hits on its fresh queries; by a union bound over all `<= TRAIL_MAX = 98,432` trails, Chernoff concentration ensures every single trail contains `<= 2 * L_CAP_ACTUAL * 2^-12` Stage-1 hits and `<= 2 * L_CAP_ACTUAL * 2^-28` Stage-2a hits with failure probability `< TRAIL_MAX * exp(-10^25) << 10^-100`. Hence `<= 20` merged-trail replays contribute at most `<= 40 * L_CAP_ACTUAL * 2^-12 = 5.30 * 10^32` Stage-1 hits (`< 28%` of `slow_headroom = floor(N_BATCHES/63) - N_BATCHES*(1-(1-2^-12)^64) = 1.95 * 10^33`) and `<= 40 * L_CAP_ACTUAL * 2^-28 = 8.08 * 10^27` Stage-2a hits (`< 0.22%` of `s2_headroom = S2_MAX - N_BATCHES*(1-(1-2^-28)^64) = 3.80 * 10^30`), leaving `> 10^14` sigma Chernoff margin on the fresh-query counts (`Pr < 10^-100`), while `T_CUT_MAX = 64` vs `E[cuts] < 0.030` gives `Pr < 10^-100`. Conservatively `Pr[F_misc] <= 10^-12`.
     - Combined: `Pr[F_ovf] + Pr[F_head] + Pr[F_misc] < 0.0000000001`.

3. **Certified Lower Bound (Strictly Conservative Rounded Arithmetic):**
   `Pr[F_fail] <= 0.0006773523 + 0.0004162280 + 0.0000097889 + 0.0000343320 + 0.0000000001 = 0.0011377013`.
   `P_ideal = Pr_{S_0,F}[Y_F = 1] >= 0.3916877013 - 0.0011377013 = 0.3905500000`.
   Applying `H1-random-function-model` (`delta_TV <= 0.0005`):
   `Pr_{S_0}[Y_g = 1] >= 0.3905500000 - 0.0005 = 0.3900500000 > 0.39 = claim.success_probability`.

---

## 7. Complete Gate-Ledger Category Cross-Reference (`hashsmash-gate-ledger-v3`)

- **ANCHOR:target_compressions_zero**: Every executed operation across Phases 0a, 0b, 1, 2, and 3 is covered by a non-overlapping category below (all counts are exact or program-enforced worst-case upper bounds; `target_compressions = 0` because every literal 7-round BLAKE3 compression across Phases 0a, 0b, 1, and 3 is priced conservatively at `hash_caps["blake3-compression"] = 59,115`):

- **ANCHOR:phase0a_b3_compressions**: Phase 0a prefix scan executes `<= N_scan = 33554432` literal 7-round BLAKE3 Block-1 compressions (`program_enforced_limit`, `hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:phase0a_col_filter_i32**: Phase 0a statically unrolled column evaluation (`32` states) and fast `ctz` filter executes `~7,524 <= 16,384` 32-bit `add/sub/xor/and/or/ctz/eq/scmp/ucmp/select` ops per prefix (`33554432 * 16384`, all op caps `<= 154 = add[32]`).
- **ANCHOR:phase0a_col_filter_br**: Phase 0a per-prefix column/filter conditional branches execute `<= 1,024` branches per prefix (`33554432 * 1024`, `conditional-branch256 = 1,532`).
- **ANCHOR:phase0a_scr_reads**: Phase 0a per-prefix reads from `SCR[0..255]` execute `<= 2,048` reads per prefix (`33554432 * 2048`, `addressed_memory_caps["read"](width=32, address_bits=8)`).
- **ANCHOR:phase0a_scr_writes**: Phase 0a per-prefix writes to `SCR[0..255]` execute `<= 256` writes per prefix (`33554432 * 256`, `addressed_memory_caps["write"](width=32, address_bits=8)`).
- **ANCHOR:phase0a_ppass_i32**: Phase 0a filter-passing 4-tuple scan (`<= P0_PPASS_EXEC = 65537`, incl. abort check; hoisted `c0..c3`, unrolled `ab0..ab3`) executes `<= 525,000 <= 1,048,576` 32-bit ops per passing prefix (`65537 * 1048576`, all caps `<= 154 = add[32]`, covering `add/sub=154, ctz=137, scmp=127, ucmp=125, select=96`).
- **ANCHOR:phase0a_ppass_br**: Phase 0a filter-passing 4-tuple scan (`<= P0_PPASS_EXEC = 65537`) executes `<= 13,457 <= 32,768` branches per passing prefix (`65537 * 32768`, `conditional-branch256 = 1,532`).
- **ANCHOR:phase0a_ppass_scr_reads**: Phase 0a filter-passing 4-tuple scan (`<= P0_PPASS_EXEC = 65537`) executes `<= 65,540 <= 131,072` reads from `SCR[0..255]` (`65537 * 131072`, `addressed_memory_caps["read"](width=32, address_bits=8)`).
- **ANCHOR:phase0a_diag_ops**: Phase 0a diagonal proxy scorer (`<= P0_TUPLE_EXEC = 1048577`, incl. abort check; 12 `eval_diag_cost` calls, fixed shift-by-1 only) executes `<= 67,000 <= 131,072` ops/tuple (`1048577 * 131072`, covering `popcount[32]=192`, `add/sub[32]=154`, shifts, comparisons, and branches; all caps `<= 1,532 = conditional-branch256`).
- **ANCHOR:phase0a_diag_scr_reads**: Phase 0a diagonal proxy scorer (`<= P0_TUPLE_EXEC = 1048577`) executes `<= 48 <= 128` reads from `SCR[0..255]` per tuple (`1048577 * 128`, `addressed_memory_caps["read"](width=32, address_bits=8)`).
- **ANCHOR:phase0b_b3_compressions**: Phase 0b static circuit synthesizer executes `1` literal 7-round BLAKE3 Block-1 compression to compute `CV*` (`exact`, `hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:phase0b_compile_ops**: Phase 0b zero-hash-table linear static circuit synthesizer (`phase0_build_circuit`, Passes A/B/C over `44,304` nodes, `IN_USE[0..15]`, and all exhibited `u64`/`u16`/`u8`/5-byte subword mux/replace helpers) executes `< 65,000,000 <= 134,217,728` non-memory ops (all caps `<= 1,532 = conditional-branch256`, covering `ctz[64]=312`, `var_shift[64]=1163`, `select`, `add/sub`, and branches; zero `var_shift[256]`).
- **ANCHOR:phase0b_nodes_reads**: Phase 0b `NODES[0..45055]` reads execute `<= 524,288` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=14)`).
- **ANCHOR:phase0b_nodes_writes**: Phase 0b `NODES[0..45055]` writes execute `<= 262,144` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=14)`).
- **ANCHOR:phase0b_lureg_reads**: Phase 0b `LAST_USE[0..45055]`, `REG_OF[0..45055]`, and `OUT_TARGET[0..45055]` reads execute `<= 1,048,576` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=12)`).
- **ANCHOR:phase0b_lureg_writes**: Phase 0b `LAST_USE[0..45055]`, `REG_OF[0..45055]`, and `OUT_TARGET[0..45055]` writes execute `<= 524,288` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=12)`).
- **ANCHOR:phase0b_pol_reads**: Phase 0b `POL[0..45055]` reads execute `<= 262,144` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=11)`).
- **ANCHOR:phase0b_pol_writes**: Phase 0b `POL[0..45055]` writes execute `<= 131,072` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=11)`).
- **ANCHOR:phase0b_wires_reads**: Phase 0b Pass-A wire scratchpad `WIRES[0..2047]` (`v`, `cur_m`, `tmp_m`, `out_lit`, `ZERO_W32`, `TMP_W`) reads (incl. RMW reads in `store_u32_w256`) execute `< 138,000 <= 262,144` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=8)`).
- **ANCHOR:phase0b_wires_writes**: Phase 0b Pass-A wire scratchpad `WIRES[0..2047]` writes execute `< 37,000 <= 65,536` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=8)`).
- **ANCHOR:phase0b_code_reads**: Phase 0b byte-wise `STEP_CODE_WORDS` (`5 * 44,047 = 220,235` byte writes) read-modify-write reads execute `<= 262,144` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=13)`).
- **ANCHOR:phase0b_code_writes**: Phase 0b byte-wise `STEP_CODE_WORDS` (`5 * 44,047 = 220,235` byte writes) writes execute `<= 262,144` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=13)`).
- **ANCHOR:phase1_init_b3**: Phase 1 startup executes `1` literal 7-round BLAKE3 Block-1 compression to compute `CV*` (`hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:phase1_init_ops**: Phase 1 startup draws `S_0` (`independent-uniform-random256 = 0`) and initializes statically unrolled fixed registers `lane_tid[0..63]`, `lane_epochs[0..63]`, and `R[0..255]` via the exhibited `256`-op `select64` scatter sequence (`< 512 <= 4,096` ops, `conditional-branch256 = 1,532`, strictly dominating every op kind used; zero addressed memory, zero variable shifts).
- **ANCHOR:p1_step_xor64**: Phase 1 compile-time fixed-wiring step circuit executes `<= N_BATCHES = 5301293902181367859789870329041881050` batches × `36077` `xor[64]` (`xor[64] = 64`).
- **ANCHOR:p1_step_and64**: Phase 1 compile-time fixed-wiring step circuit executes `<= N_BATCHES` × `5897` `and[64]` (`2040` pure `AND` + `3857` `ANDN`, `and[64] = 64`).
- **ANCHOR:p1_step_or64**: Phase 1 compile-time fixed-wiring step circuit executes `<= N_BATCHES` × `2073` `or[64]` (`or[64] = 64`).
- **ANCHOR:p1_step_not64**: Phase 1 compile-time fixed-wiring step circuit executes `<= N_BATCHES` × `3857` zero-cap `not[64]` (`not[64] = 0`).
- **ANCHOR:p1_s1_or64**: Phase 1 Stage-1 12-bit DP filter executes `11` `or[64]` per batch (`N_BATCHES * 11`, `or[64] = 64`).
- **ANCHOR:p1_s1_and32**: Phase 1 Stage-1 constant-all-ones AND-tree executes `1` `and[32]` per batch (`N_BATCHES`, `and[32] = 32`).
- **ANCHOR:p1_s1_and16**: Phase 1 Stage-1 constant-all-ones AND-tree executes `1` `and[16]` per batch (`N_BATCHES`, `and[16] = 16`).
- **ANCHOR:p1_s1_and8**: Phase 1 Stage-1 constant-all-ones AND-tree executes `1` `and[8]` per batch (`N_BATCHES`, `and[8] = 8`).
- **ANCHOR:p1_s1_and1**: Phase 1 Stage-1 constant-all-ones AND-tree executes `7` `and[1]` per batch (`N_BATCHES * 7`, `and[1] = 1`).
- **ANCHOR:p1_lfsr_xor1**: Phase 1 16-bit primitive LFSR executes `3` `xor[1]` per batch (`N_BATCHES * 3`, `xor[1] = 1`).
- **ANCHOR:p1_lfsr_or8**: Phase 1 16-bit LFSR `== 0x0001` OR-tree executes `1` `or[8]` per batch (`N_BATCHES`, `or[8] = 8`).
- **ANCHOR:p1_loop_or1**: Phase 1 LFSR OR-tree (`7 or[1]`) + trigger combine `s1_hit | ep_done` (`1 or[1]`) executes `8` `or[1]` per batch (`N_BATCHES * 8`, `or[1] = 1`).
- **ANCHOR:p1_loop_not1**: Phase 1 Stage-1 & LFSR inversions execute exact `3` zero-cap `not[1]` per batch (`N_BATCHES * 3`, `not[1] = 0`).
- **ANCHOR:p1_loop_branch**: Phase 1 inner fast-path loop executes `1` `conditional-branch256` per batch (`N_BATCHES`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_s2a_or64**: Phase 1 unified Slow Path A (`<= S_SLOW_CAP = 84228414816581317596315530861248095`, incl. abort check) executes `16` `or[64]` per slow hit (`S_SLOW_CAP * 16`, `or[64] = 64`).
- **ANCHOR:p1_s2a_ne64**: Phase 1 unified Slow Path A executes `1` `not_equal[64]` per slow hit (`S_SLOW_CAP`, `not_equal[64] = 127`).
- **ANCHOR:p1_s2a_add128**: Phase 1 unified Slow Path A executes `1` `add[128]` (`slow_count += 1`) per slow hit (`S_SLOW_CAP`, `add[128] = 634`).
- **ANCHOR:p1_s2a_ucmp128**: Phase 1 unified Slow Path A executes `1` `unsigned_compare[128]` (`slow_count >= S_SLOW_MAX`) per slow hit (`S_SLOW_CAP`, `unsigned_compare[128] = 509`).
- **ANCHOR:p1_s2a_or1**: Phase 1 unified Slow Path A executes `2` `or[1]` (`slow_ovf | s2a_hit | ep_done`) per slow hit (`S_SLOW_CAP * 2`, `or[1] = 1`).
- **ANCHOR:p1_s2a_branch**: Phase 1 unified Slow Path A executes `1` `conditional-branch256` (`if dispatch == 0: goto inner_loop_head`) per slow hit (`S_SLOW_CAP`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_disp_branch**: Phase 1 slow-path dispatcher (`<= D_DISP_MAX = 85948267572440148311424244051850`) executes `4` `conditional-branch256` per dispatch (`D_DISP_MAX * 4`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_s2b_ops**: Phase 1 Stage-2b (`<= S2_CAP = 5055707838231437549390669182819`, incl. abort check) executes `<= 94 <= 128` ops per hit (`S2_CAP * 128`, all op caps `<= 1,532 = conditional-branch256`).
- **ANCHOR:p1_epoch_add128**: Phase 1 outer epoch update (`<= N_EPOCHS = 80892559734208710762033574869030`) executes `<= 65` `add[128]` + `65` `unsigned_compare[128]` per epoch (`N_EPOCHS * 130`, all caps `<= 634 = add[128]`).
- **ANCHOR:p1_epoch_branch**: Phase 1 outer epoch update executes `<= 65` `conditional-branch256` per epoch (`N_EPOCHS * 65`, `conditional-branch256 = 1,532`).
- **ANCHOR:p1_dp_handler_ops**: Phase 1 DP insertion & trail-restart handler (`<= DP_EVENTS_CAP = 98369`, incl. abort check) executes `< 1,350 <= 2,048` non-memory ops per lane-event (`DP_EVENTS_CAP * 2048`, covering `ctz[64]=312`, `1 var_shift[64]=1163`, `select[128]=384`, `select[64]=192`, `select[32]=96`, `replace_lane4_u64`, `and/or/xor/ne`, `branch=1532`; all caps `<= 1,532`).
- **ANCHOR:p1_dp_mem_reads**: Phase 1 DP appends execute `<= R_MAX = 98304` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=15)`).
- **ANCHOR:p1_dp_mem_writes**: Phase 1 DP appends execute `<= R_MAX = 98304` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=15)`).
- **ANCHOR:p2_sort_mem_reads**: Phase 2 in-place Heapsort & adjacent scan executes `<= 128 * R_MAX = 12582912` aligned 256-bit reads (`addressed_memory_caps["read"](width=256, address_bits=15)`).
- **ANCHOR:p2_sort_mem_writes**: Phase 2 in-place Heapsort executes `<= 64 * R_MAX = 6291456` aligned 256-bit writes (`addressed_memory_caps["write"](width=256, address_bits=15)`).
- **ANCHOR:p2_sort_ctrl_ops**: Phase 2 Heapsort & scan executes `<= 1,024 * R_MAX = 100663296` non-memory ops (`conditional-branch256 = 1,532`, covering exhibited `mux4_u64`, `replace_lane4_u64`, comparisons, and loop branches; all caps `<= 1,532`).
- **ANCHOR:p3_retrace_b3_compressions**: Phase 3 checkpointed width-32 retrace & full 2-block verification executes `<= H_RETRACE = 109630833127216333352396620868759644` literal 7-round BLAKE3 compressions (`hash_caps["blake3-compression"] = 59,115`).
- **ANCHOR:p3_step_xor256**: Phase 3 per-step output mask `^ Q` executes `<= H_RETRACE` `xor[256]` (`xor[256] = 256`).
- **ANCHOR:p3_step_eq256**: Phase 3 per-step lockstep equality check executes `<= H_RETRACE` `equal[256]` (`equal[256] = 511`).
- **ANCHOR:p3_step_add128**: Phase 3 per-step counter increment `off += 1` executes `<= H_RETRACE` `add[128]` (`add[128] = 634`).
- **ANCHOR:p3_step_eq128**: Phase 3 per-step counter check (`off == DELTA` or `off == r`) executes `<= H_RETRACE` `equal[128]` (`equal[128] = 255`).
- **ANCHOR:p3_step_or64**: Phase 3 per-step DP predicate low-111 fold executes `<= H_RETRACE` `or[64]` (`or[64] = 64`).
- **ANCHOR:p3_step_eq64**: Phase 3 per-step DP predicate zero check executes `<= H_RETRACE` `not_equal[64]` (`not_equal[64] = 127`).
- **ANCHOR:p3_step_ucmp8**: Phase 3 per-step DP predicate `>= 23` check executes `<= H_RETRACE` `unsigned_compare[8]` (`unsigned_compare[8] = 29`).
- **ANCHOR:p3_step_or1**: Phase 3 per-step predicate/stop combine executes `<= 2 * H_RETRACE` `or[1]` (`or[1] = 1`).
- **ANCHOR:p3_step_not1**: Phase 3 per-step DP predicate inversion (`is_dp = ~not_dp`) executes `<= H_RETRACE` zero-cap `not[1]` (`not[1] = 0`).
- **ANCHOR:p3_step_branch**: Phase 3 per-step bottom-tested loop back-edge (`walk_store_chk`, `advance_g`, lockstep) executes `<= H_RETRACE` `conditional-branch256` (`conditional-branch256 = 1,532`).
- **ANCHOR:p3_outer_ctrl_ops**: Phase 3 outer `blk` loops, all `<= 10` `advance_g` `r == 0` guards, `mul10_delta`, `divmod_delta`, binary-search control, swaps, and final distinctness + 256-bit digest equality checks execute `< 6,000 <= 16,384` ops (every op cap `<= 1,532 = conditional-branch256`).
- **ANCHOR:p3_chk_mem_reads**: Phase 3 binary search & lockstep loads `<= 64` aligned 256-bit checkpoints from `CHK[0..1023]` (`addressed_memory_caps["read"](width=256, address_bits=10)`).
- **ANCHOR:p3_chk_mem_writes**: Phase 3 Pass 1 stores `<= 1,024` aligned 256-bit checkpoints into `CHK[0..1023]` (`addressed_memory_caps["write"](width=256, address_bits=10)`).

---

## Appendix A: Complete Exhibited Pseudocode (Phases 0a, 0b, 1, 2, 3 & `main()` — Zero Omissions)

```text
// =========================================================================
// COMPILE-TIME FIXED CONSTANTS & ALIGNED 256-BIT SUBWORD LOWERING HELPERS
// =========================================================================
// K_EVEN[0..3] = [0x40000000, 0x40000001, 0xC0000000, 0xC0000001]
// K_ODD1[0..1] = [0x40000000, 0x40000001]
// INIT_D[0..3] = [0, 0, 64, 10]
// LANE_MASK[0..5] = [0xAAAAAAAAAAAAAAAA, 0xCCCCCCCCCCCCCCCC, 0xF0F0F0F0F0F0F0F0,
//                    0xFF00FF00FF00FF00, 0xFFFF0000FFFF0000, 0xFFFFFFFF00000000]

function mux4_u64(lane, w0, w1, w2, w3): // 5 ops (eq[8]=15, sel[64]=192)
  r0 = select64(lane == 1, w1, w0)
  r1 = select64(lane == 3, w3, w2)
  return select64((lane >> 1) & 1, r1, r0)

function replace_lane4_u64(W, lane, val): // 8 ops (eq[8]=15, sel[64]=192)
  w0 = select64(lane == 0, val, W[0..63])
  w1 = select64(lane == 1, val, W[64..127])
  w2 = select64(lane == 2, val, W[128..191])
  w3 = select64(lane == 3, val, W[192..255])
  return concat256(w0, w1, w2, w3)

function load_u64_w256(ARR, idx): // 1 read(256, ab) + 5 ops
  W = ARR[idx >> 2]
  return mux4_u64(idx & 3, W[0..63], W[64..127], W[128..191], W[192..255])

function store_u64_w256(ARR, idx, val): // 1 read(256, ab) + 8 ops + 1 write(256, ab)
  W = ARR[idx >> 2]
  ARR[idx >> 2] = replace_lane4_u64(W, idx & 3, val)

function load_u32_w256(ARR, idx): // 1 read(256, ab) + 16 ops (unrolled 8-way eq[8]+sel[32], 0 var_shift!)
  W = ARR[idx >> 3]; lane = idx & 7; res = 0
  for k = 0 to 7: // statically unrolled
    res = select32(lane == k, W[32*k .. 32*k+31], res)
  return res

function store_u32_w256(ARR, idx, val): // 1 read + 1 write(256, ab) + 16 ops (unrolled 8-way)
  W = ARR[idx >> 3]; lane = idx & 7
  for k = 0 to 7: // statically unrolled fixed bit slices
    s_k = select32(lane == k, val, W[32*k .. 32*k+31])
  ARR[idx >> 3] = concat256_u32(s_0, ..., s_7)

function load_u16_w256(ARR, idx): // 1 read(256, ab) + 32 ops (unrolled 16-way eq[8]+sel[16], 0 var_shift!)
  W = ARR[idx >> 4]; lane = idx & 15; res = 0
  for k = 0 to 15: // statically unrolled
    res = select16(lane == k, W[16*k .. 16*k+15], res)
  return res

function store_u16_w256(ARR, idx, val): // 1 read + 1 write(256, ab) + 32 ops (unrolled 16-way)
  W = ARR[idx >> 4]; lane = idx & 15
  for k = 0 to 15: // statically unrolled fixed bit slices
    s_k = select16(lane == k, val, W[16*k .. 16*k+15])
  ARR[idx >> 4] = concat256_u16(s_0, ..., s_15)

function load_u8_w256(ARR, idx): // 1 read(256, ab) + 64 ops (unrolled 32-way eq[8]+sel[8], 0 var_shift!)
  W = ARR[idx >> 5]; lane = idx & 31; res = 0
  for k = 0 to 31: // statically unrolled
    res = select8(lane == k, W[8*k .. 8*k+7], res)
  return res

function store_u8_w256(ARR, idx, val): // 1 read + 1 write(256, ab) + 64 ops (unrolled 32-way)
  W = ARR[idx >> 5]; lane = idx & 31
  for k = 0 to 31: // statically unrolled fixed bit slices
    s_k = select8(lane == k, val, W[8*k .. 8*k+7])
  ARR[idx >> 5] = concat256_u8(s_0, ..., s_31)

// =========================================================================
// PHASE 0a: Offline Exact Prefix Scanner (N_scan = 33,554,432; 8 KiB SCR)
// =========================================================================
function ctz32_safe(x): return select32(x == 0, 32, ctz32(x))

function add3_diag_cost(a_val, a_msk, b_val, b_msk, m_val, m_msk):
  // Fast column-cost proxy scorer (32 fixed-shift-by-1 iterations, 0 variable shifts,
  // <= 1,600 ops total, all caps <= 1,532; agrees within 3 gates of exact LinearOptDag on P*).
  C = (a_val & ~a_msk) + (b_val & ~b_msk) + (m_val & ~m_msk)
  am = a_msk; bm = b_msk; mm = m_msk; bit = 1
  mode = 1; cv_var = 0; cv_val = 0; uv_var = 0; qv_var = 0; uv_val = 0; qv_val = 0
  gates = 0; ov = 0; om = 0
  for i = 0 to 31:
    cb = C & 1; nv = (am & 1) + (bm & 1) + (mm & 1)
    if i == 31:
      tv = nv + select32(mode == 1, cv_var, qv_var)
      if tv == 0:
        if ((cb ^ select32(mode == 1, cv_val, qv_val)) & 1) != 0: ov |= bit
      else: om |= bit; gates += (tv - 1)
      break
    if mode == 2 and uv_var == 0 and qv_var == 0:
      cval = uv_val + (uv_val ^ qv_val)
      if cval <= 1: mode = 1; cv_var = 0; cv_val = cval
    if mode == 1:
      nw = nv + cv_var; ctot = cb + select32(cv_var != 0, 0, cv_val)
      if nw == 0:
        if (ctot & 1) != 0: ov |= bit
        cv = ctot >> 1
        if cv <= 1: cv_var = 0; cv_val = cv
        else: mode = 2; uv_var = 0; qv_var = 0; uv_val = 1; qv_val = 0
      else if nw == 1:
        om |= bit; clo = ctot >> 1; chi = (ctot + 1) >> 1
        if clo == chi:
          if clo <= 1: cv_var = 0; cv_val = clo
          else: mode = 2; uv_var = 0; qv_var = 0; uv_val = 1; qv_val = 0
        else if clo == 0: cv_var = 1
        else: mode = 2; uv_var = 0; uv_val = 1; qv_var = 1
      else if nw == 2:
        om |= bit; gates += 2
        if ctot <= 1 or i == 30: cv_var = 1
        else: mode = 2; uv_var = 0; uv_val = 1; qv_var = 1
      else if nw == 3:
        om |= bit
        if ctot == 0: gates += 5; cv_var = 1
        else:
          gates += 4
          if i == 30: cv_var = 1 else: mode = 2; uv_var = 1; qv_var = 1
      else:
        om |= bit; gates += select32(i < 30, 8, 7)
        if i == 30: cv_var = 1 else: mode = 2; uv_var = 1; qv_var = 1
    else:
      om |= bit
      if nv == 3: gates += select32(i < 30, 9, 8)
      else if nv == 2 and cb == 0: gates += select32(uv_var != 0, 7, 6)
      else if nv == 2: gates += select32(i < 30, 8, 7)
      else if nv == 1: gates += select32(uv_var != 0, 5, 4) - select32(i == 30, 1, 0)
      else: gates += 2
      if i == 30: mode = 1; cv_var = 1 else: uv_var = 1; qv_var = 1
    C = C >> 1; am = am >> 1; bm = bm >> 1; mm = mm >> 1; bit = bit << 1 // fixed shift by 1!
  return (gates, ov, om)

function eval_diag_cost(av, am, bv, bm, cv, cm, dv, dm, mx_val, mx_msk):
  // Round-0 diagonal proxy cost (<= 6,500 ops, all caps <= 1,532 incl. popcount[32]=192).
  (g0, a0v, a0m) = add3_diag_cost(av, am, bv, bm, mx_val, mx_msk)
  g1 = popcount32(dm & a0m)
  d0v = ror32((dv ^ a0v) & ~(dm | a0m), 16); d0m = ror32(dm | a0m, 16)
  (g2, c0v, c0m) = add3_diag_cost(cv, cm, d0v, d0m, 0, 0)
  g3 = popcount32(bm & c0m)
  b0v = ror32((bv ^ c0v) & ~(bm | c0m), 12); b0m = ror32(bm | c0m, 12)
  (g4, a1v, a1m) = add3_diag_cost(a0v, a0m, b0v, b0m, 0, 0xFFFFFFFF)
  g5 = popcount32(d0m & a1m)
  d1v = ror32((d0v ^ a1v) & ~(d0m | a1m), 8); d1m = ror32(d0m | a1m, 8)
  (g6, c1v, c1m) = add3_diag_cost(c0v, c0m, d1v, d1m, 0, 0)
  g7 = popcount32(b0m & c1m)
  return g0 + g1 + g2 + g3 + g4 + g5 + g6 + g7

function tuple_ctz_score(SCR, s0, s1, s2, s3): // 12 SCR reads, <= 128 32-bit ops (all caps <= 154)
  ab0 = SCR[32 + s0] + SCR[72 + s1]; ab1 = SCR[40 + s1] + SCR[80 + s2]
  ab2 = SCR[48 + s2] + SCR[88 + s3]; ab3 = SCR[56 + s3] + SCR[64 + s0]
  base = ctz32_safe(ab0 & 0x7FFF) + ctz32_safe(ab1 & 0x7FFF) + ctz32_safe(ab2 & 0x7FFF) + ctz32_safe(ab3 & 0x7FFF)
  base += ctz32_safe(SCR[96 + s0] & 0xFFFF) + ctz32_safe(SCR[104 + s1] & 0xFFFF)
  base += ctz32_safe(SCR[112 + s2] & 0xFFFF) + ctz32_safe(SCR[120 + s3] & 0xFFFF)
  ex = 0
  // Statically unrolled 4-way signed-compare excess check (scmp[32]=127 <= 154):
  for ab in (ab0, ab1, ab2, ab3): // statically unrolled
    t0 = ctz32_safe(ab >> 4); t1 = ctz32_safe((ab + 1) >> 4)
    d = select32(t0 > t1, t0, t1) - ctz32_safe(ab & 0x7FFF)
    ex = select32(d >_s ex, d, ex)
  return base + ex

function phase0_scan():
  // SCR[0..31]=ok, SCR[32..63]=a, SCR[64..95]=b, SCR[96..127]=c, SCR[128..159]=d,
  // SCR[160..191]=vlist, SCR[192..195]=cnt (196 <= 256 words, address_bits=8, width=32).
  best_r0 = 0x7FFFFFFF; best_idx = 0; best_sl = 0; best_m0 = 0; best_s0 = 0; best_s1 = 0; best_s2 = 0; best_s3 = 0
  ppass_count = 0; tuple_count = 0
  for idx = 0 to 33554431:
    P = [idx, 0, 0x20261229, 0, ..., 0]
    cv = blake3_r7_compress(IV, P, 0, 64, CHUNK_START)[:8]
    all_ok = 1
    for c = 0 to 3: // statically unrolled (compile-time INIT_D[c], IV[c], cv[c], cv[c+4])
      cnt_c = 0
      for s = 0 to 7: // statically unrolled (compile-time K_EVEN[s>>1], K_ODD1[s&1])
        a0 = cv[c] + cv[c+4] + K_EVEN[s >> 1]
        d0 = ror32(INIT_D[c] ^ a0, 16)
        c0 = IV[c] + d0
        b0 = ror32(cv[c+4] ^ c0, 12)
        a1 = a0 + b0 + K_ODD1[s & 1]
        d1 = ror32(d0 ^ a1, 8) & 0xFF7FFFFF
        c1 = c0 + d1
        ok = (((c1 >> 23) & 1) == 0)
        b1 = ror32(b0 ^ c1, 7) & 0xFFFEFFFF
        idx_s = (c << 3) | s
        SCR[32 + idx_s] = a1 & 0x7FFFFFFF
        SCR[64 + idx_s] = b1; SCR[96 + idx_s] = c1; SCR[128 + idx_s] = d1
        if ok: SCR[160 + (c << 3) + cnt_c] = s; cnt_c += 1
      SCR[192 + c] = cnt_c
      if cnt_c == 0: all_ok = 0; break
    if all_ok == 0: continue
    c_sum = 0
    for c = 0 to 3: // statically unrolled
      mc = 0; cnt_c = SCR[192 + c]
      for i = 0 to cnt_c - 1:
        s = SCR[160 + (c << 3) + i]; tz = ctz32_safe(SCR[96 + (c << 3) + s] & 0xFFFF)
        mc = select32(tz > mc, tz, mc)
      c_sum += mc
    if c_sum < 4: continue
    ab_sum = 0; best_ex = 0
    for c = 0 to 3: // statically unrolled
      nc = (c + 1) & 3; mab = 0; mabz = 0; cnt_c = SCR[192 + c]; cnt_n = SCR[192 + nc]
      for i = 0 to cnt_c - 1:
        av = SCR[32 + (c << 3) + SCR[160 + (c << 3) + i]]
        for k = 0 to cnt_n - 1:
          sv = av + SCR[64 + (nc << 3) + SCR[160 + (nc << 3) + k]]
          tz = ctz32_safe(sv & 0x7FFF); mab = select32(tz > mab, tz, mab)
          t0 = ctz32_safe(sv >> 4); t1 = ctz32_safe((sv + 1) >> 4)
          tb = select32(t0 > t1, t0, t1); mabz = select32(tb > mabz, tb, mabz)
      ab_sum += mab; ex = mabz - mab; best_ex = select32(ex >_s best_ex, ex, best_ex)
    if c_sum + ab_sum + best_ex < 40: continue
    if ppass_count >= 65536: break              // hard cap P0_PPASS_CAP
    ppass_count += 1
    c0_n = SCR[192]; c1_n = SCR[193]; c2_n = SCR[194]; c3_n = SCR[195] // hoisted scalars
    for i0 = 0 to c0_n - 1:
      for i1 = 0 to c1_n - 1:
        for i2 = 0 to c2_n - 1:
          for i3 = 0 to c3_n - 1:
            s0 = SCR[160 + i0]; s1 = SCR[168 + i1]; s2 = SCR[176 + i2]; s3 = SCR[184 + i3]
            if tuple_ctz_score(SCR, s0, s1, s2, s3) < 40: continue
            if tuple_count >= 1048576: goto phase0_done // hard cap P0_TUPLE_CAP
            tuple_count += 1
            a0=SCR[32+s0]; a1=SCR[40+s1]; a2=SCR[48+s2]; a3=SCR[56+s3]
            b0=SCR[64+s0]; b1=SCR[72+s1]; b2=SCR[80+s2]; b3=SCR[88+s3]
            c0=SCR[96+s0]; c1=SCR[104+s1]; c2=SCR[112+s2]; c3=SCR[120+s3]
            d0=SCR[128+s0]; d1=SCR[136+s1]; d2=SCR[144+s2]; d3=SCR[152+s3]
            gf0 = eval_diag_cost(a0, 0x80000000, b1, 0x10000, c2, 0x800000, d3, 0x800000, 0, 0xFFFFFFFF)
            gf1 = eval_diag_cost(a1, 0x80000000, b2, 0x10000, c3, 0x800000, d0, 0x800000, 0, 0xFFFFFFFF)
            gf2 = eval_diag_cost(a2, 0x80000000, b3, 0x10000, c0, 0x800000, d1, 0x800000, 0, 0xFFFFFFFF)
            gf3 = eval_diag_cost(a3, 0x80000000, b0, 0x10000, c1, 0x800000, d2, 0x800000, 0, 0xFFFFFFFF)
            sf = gf0 + gf1 + gf2 + gf3
            for m0 = 0 to 1: // statically unrolled; 4 slots inlined explicitly (zero gf[] array!)
              r0_0 = sf - gf0 + eval_diag_cost(a0, 0x80000000, b1, 0x10000, c2, 0x800000, d3, 0x800000, m0, 0xFFFFFFF0)
              if r0_0 < best_r0: best_r0=r0_0; best_idx=idx; best_sl=0; best_m0=m0; best_s0=s0; best_s1=s1; best_s2=s2; best_s3=s3
              r0_1 = sf - gf1 + eval_diag_cost(a1, 0x80000000, b2, 0x10000, c3, 0x800000, d0, 0x800000, m0, 0xFFFFFFF0)
              if r0_1 < best_r0: best_r0=r0_1; best_idx=idx; best_sl=1; best_m0=m0; best_s0=s0; best_s1=s1; best_s2=s2; best_s3=s3
              r0_2 = sf - gf2 + eval_diag_cost(a2, 0x80000000, b3, 0x10000, c0, 0x800000, d1, 0x800000, m0, 0xFFFFFFF0)
              if r0_2 < best_r0: best_r0=r0_2; best_idx=idx; best_sl=2; best_m0=m0; best_s0=s0; best_s1=s1; best_s2=s2; best_s3=s3
              r0_3 = sf - gf3 + eval_diag_cost(a3, 0x80000000, b0, 0x10000, c1, 0x800000, d2, 0x800000, m0, 0xFFFFFFF0)
              if r0_3 < best_r0: best_r0=r0_3; best_idx=idx; best_sl=3; best_m0=m0; best_s0=s0; best_s1=s1; best_s2=s2; best_s3=s3
phase0_done:
  // On public BLAKE3 IV, deterministically evaluates to (22653223, 2, 1, (7, 0, 1, 0)).
  return (best_idx, best_sl, best_m0, (best_s0, best_s1, best_s2, best_s3))

// =========================================================================
// PHASE 0b: Offline Zero-Hash-Table Linear Rolled-Loop Static Circuit Synthesizer
// (Separate offline stage: peak RAM 924,768 B << 1 MiB, < 64 scalar regs, < 5 KiB code;
//  WIRES[0..2047] in ab=8 w=256 addressed RAM: v=0..511, cur_m=512..1023,
//  tmp_m=1024..1535, out_lit=1536..1791, ZERO_W32=1792..1823, TMP_W=1824..1855)
// =========================================================================
function emit_xor(a, b): // appends to NODES[n_nodes] via store_u64_w256 (ab=14)
  if a == 0: return b
  if b == 0: return a
  if a == 1: return b ^ 1
  if b == 1: return a ^ 1
  if a == b: return 0
  if a == (b ^ 1): return 1
  neg = (a & 1) ^ (b & 1); nid = n_nodes; n_nodes += 1
  store_u64_w256(NODES, nid, (0ULL << 40) | ((a & ~1) << 20) | (b & ~1))
  return (nid << 1) ^ neg

function emit_and(a, b):
  if a == 0 or b == 0: return 0
  if a == 1: return b
  if b == 1: return a
  if a == b: return a
  if a == (b ^ 1): return 0
  nid = n_nodes; n_nodes += 1
  store_u64_w256(NODES, nid, (1ULL << 40) | (a << 20) | b)
  return nid << 1

function emit_or(a, b): return emit_and(a ^ 1, b ^ 1) ^ 1

function emit_fa(a, b, c):
  if c == 0: return (emit_xor(a, b), emit_and(a, b))
  if c == 1: return (emit_xor(a, b) ^ 1, emit_or(a, b))
  if a <= 1: return emit_fa(b, c, a)
  if b <= 1: return emit_fa(a, c, b)
  p = emit_xor(a, b); return (emit_xor(p, c), emit_xor(a, emit_and(p, emit_xor(a, c))))

function emit_mdfa(x1, x2, x3, u, q, need_u):
  d1 = emit_xor(x1, x2); g1 = emit_xor(d1, x3); s = emit_xor(g1, q)
  g2 = emit_xor(x2, x3); g3 = emit_or(d1, g2); g4 = emit_xor(g1, u)
  g5 = emit_and(q ^ 1, g4)
  if need_u != 0: u2 = emit_xor(g1, g5) else: u2 = 0
  return (s, u2, emit_xor(g3, g5))

function emit_add4(a, b, c, cin, need_u):
  v4 = emit_xor(a, b)
  if need_u != 0: u2 = emit_and(a, b) else: u2 = 0
  v5 = emit_or(a, b); v6 = emit_xor(c, cin); v7 = emit_xor(c, v4)
  return (emit_xor(cin, v7), u2, emit_xor(v5, emit_and(v6 ^ 1, v7)))

function emit_add_const(dst_base, x_base, C): // rolled loop over WIRES (ab=8, w=256), 0 var_shift
  c = 0; cs = C
  for i = 0 to 31:
    cb = cs & 1; cs = cs >> 1; x = load_u32_w256(WIRES, x_base + i)
    if i == 31: o = emit_xor(x, c) ^ cb
    else if cb == 0: o = emit_xor(x, c); c = emit_and(x, c)
    else: o = emit_xor(x, c) ^ 1; c = emit_or(x, c)
    store_u32_w256(WIRES, 1824 + i, o)
  for i = 0 to 31: store_u32_w256(WIRES, dst_base + i, load_u32_w256(WIRES, 1824 + i))

function emit_add_step(nv, w0, w1, w2, ctot, i, mode, c, u, q, A_i, B_i, M_i, unfolded):
  // Exact 1-bit column step of Section 3.1 (mode 1: 0..4 wires; mode 2: MDFA / MDFA').
  if i == 31:
    acc = ctot & 1
    if nv >= 1: acc = emit_xor(acc, w0)
    if nv >= 2: acc = emit_xor(acc, w1)
    if nv >= 3: acc = emit_xor(acc, w2)
    return (emit_xor(acc, select32(mode == 1, c, q)), mode, c, u, q)
  if mode == 2 and u <= 1 and q <= 1:
    cval = u + (u ^ q); if cval <= 1: mode = 1; c = cval
  if mode == 1:
    if c <= 1: ctot += c
    else: // append carry wire c as wire nv
      if nv == 0: w0 = c else if nv == 1: w1 = c else if nv == 2: w2 = c else: w3 = c
      nv += 1
    if nv == 0:
      cv = ctot >> 1
      if cv <= 1: return (ctot & 1, 1, cv, 0, 0) else: return (ctot & 1, 2, 0, 1, 0)
    if nv == 1:
      clo = ctot >> 1; chi = (ctot + 1) >> 1
      if clo == chi: return (w0 ^ (ctot & 1), select32(clo<=1,1,2), select32(clo<=1,clo,0), 1, 0)
      if clo == 0: return (w0 ^ (ctot & 1), 1, w0, 0, 0)
      return (w0 ^ (ctot & 1), 2, 0, 1, w0 ^ 1)
    if nv == 2:
      if ctot == 0: return (emit_xor(w0, w1), 1, emit_and(w0, w1), 0, 0)
      if ctot == 1: return (emit_xor(w0, w1) ^ 1, 1, emit_or(w0, w1), 0, 0)
      if i == 30: return (emit_xor(w0, w1), 1, emit_and(w0, w1) ^ 1, 0, 0)
      return (emit_xor(w0, w1), 2, 0, 1, emit_and(w0, w1) ^ 1)
    if nv == 3:
      if ctot == 0: (s, c2) = emit_fa(w0, w1, w2); return (s, 1, c2, 0, 0)
      p = emit_xor(w0, w1); s = emit_xor(p, w2) ^ 1; qt = emit_or(p, emit_xor(w1, w2))
      if i == 30: return (s, 1, qt, 0, 0) else: return (s, 2, 0, w0, qt)
    (s, u2, q2) = emit_add4(w0, w1, w2, w3, i < 30)
    if i == 30: return (s, 1, q2, 0, 0) else: return (s, 2, 0, u2, q2)
  else:
    if nv == 3: (s, u2, q2) = emit_mdfa(w0, w1, w2, u, q, i < 30)
    else if nv == 2 and ctot == 0:
      d1 = emit_xor(w0, w1); s = emit_xor(d1, q); c0 = emit_and(d1, q)
      aa = emit_and(w1, d1 ^ 1); bb = emit_and(u, q ^ 1); q2 = emit_xor(emit_xor(aa, bb), c0); u2 = aa
    else if unfolded != 0: (s, u2, q2) = emit_mdfa(A_i, B_i, M_i, u, q, i < 30)
    else if nv == 2: (s, u2, q2) = emit_mdfa(w0, w1, 1, u, q, i < 30)
    else if nv == 1: (s, u2, q2) = emit_mdfa(w0, ctot, 0, u, q, i < 30)
    else: (s, u2, q2) = emit_mdfa(ctot, 0, 0, u, q, i < 30)
    if i == 30: return (s, 1, q2, 0, 0) else: return (s, 2, 0, u2, q2)

function emit_add3(dst_base, a_base, b_base, m_base): // rolled loops over WIRES (ab=8, w=256), 0 var_shift
  C = 0; bit = 1; max_nv = 0
  for i = 0 to 31:
    ai = load_u32_w256(WIRES, a_base + i); bi = load_u32_w256(WIRES, b_base + i); mi = load_u32_w256(WIRES, m_base + i)
    nv_i = 0
    if ai <= 1: (if ai == 1: C += bit) else: nv_i += 1
    if bi <= 1: (if bi == 1: C += bit) else: nv_i += 1
    if mi <= 1: (if mi == 1: C += bit) else: nv_i += 1
    if nv_i > max_nv: max_nv = nv_i
    bit = bit << 1
  if max_nv == 0:
    cs = C
    for i = 0 to 31: store_u32_w256(WIRES, dst_base + i, cs & 1); cs = cs >> 1
    return
  if max_nv == 1:
    for i = 0 to 31:
      ai = load_u32_w256(WIRES, a_base + i); bi = load_u32_w256(WIRES, b_base + i); mi = load_u32_w256(WIRES, m_base + i)
      w0 = select32(ai > 1, ai, select32(bi > 1, bi, select32(mi > 1, mi, 0)))
      store_u32_w256(WIRES, 1824 + i, w0)
    emit_add_const(dst_base, 1824, C); return
  unfolded = 0; cs = C
  for i = 0 to 31:
    ai = load_u32_w256(WIRES, a_base + i); bi = load_u32_w256(WIRES, b_base + i); mi = load_u32_w256(WIRES, m_base + i)
    if (ai > 1) and (bi > 1) and (mi > 1) and ((cs & 1) != 0): unfolded = 1
    cs = cs >> 1
  mode = 1; c = 0; u = 0; q = 0; cs = C
  for i = 0 to 31:
    ai = load_u32_w256(WIRES, a_base + i); bi = load_u32_w256(WIRES, b_base + i); mi = load_u32_w256(WIRES, m_base + i)
    nv_i = 0; w0_i = 0; w1_i = 0; w2_i = 0; ci_i = 0
    if ai <= 1: ci_i += ai else: w0_i = ai; nv_i = 1
    if bi <= 1: ci_i += bi else: (if nv_i == 0: w0_i = bi else: w1_i = bi); nv_i += 1
    if mi <= 1: ci_i += mi else: (if nv_i == 0: w0_i = mi else if nv_i == 1: w1_i = mi else: w2_i = mi); nv_i += 1
    ctot = select32(unfolded != 0, ci_i, cs & 1); cs = cs >> 1
    (oi, mode, c, u, q) = emit_add_step(nv_i, w0_i, w1_i, w2_i, ctot, i, mode, c, u, q, ai, bi, mi, unfolded)
    store_u32_w256(WIRES, 1824 + i, oi)
  for i = 0 to 31: store_u32_w256(WIRES, dst_base + i, load_u32_w256(WIRES, 1824 + i))

function emit_wxor_ror(dst_base, a_base, b_base, ror): // rolled 32-bit XOR + rotate over WIRES (0 var_shift!)
  for i = 0 to 31:
    o = emit_xor(load_u32_w256(WIRES, a_base + i), load_u32_w256(WIRES, b_base + i))
    store_u32_w256(WIRES, 1824 + ((i - ror) & 31), o)
  for i = 0 to 31: store_u32_w256(WIRES, dst_base + i, load_u32_w256(WIRES, 1824 + i))

function emit_G(a, b, c, d, mx_idx, my_idx): // compact rolled subroutine over WIRES (v=0..511, cur_m=512..1023, ZERO_W32=1792)
  va = a << 5; vb = b << 5; vc = c << 5; vd = d << 5
  mx = 512 + (mx_idx << 5); my = 512 + (my_idx << 5)
  emit_add3(va, va, vb, mx);   emit_wxor_ror(vd, vd, va, 16)
  emit_add3(vc, vc, vd, 1792); emit_wxor_ror(vb, vb, vc, 12)
  emit_add3(va, va, vb, my);   emit_wxor_ror(vd, vd, va, 8)
  emit_add3(vc, vc, vd, 1792); emit_wxor_ror(vb, vb, vc, 7)

function inuse_set_clr(r, val): // unrolled 16-word fixed-register bitset IN_USE[0..15]
  w_idx = r >> 6; mask = 1ULL << (r & 63)       // 1 var_shift[64] = 1163
  for w = 0 to 15: // statically unrolled
    eq = (w_idx == w)
    nw = select64(val != 0, IN_USE[w] | mask, IN_USE[w] & ~mask)
    IN_USE[w] = select64(eq, nw, IN_USE[w])

function inuse_test(r):
  w_idx = r >> 6; mask = 1ULL << (r & 63); word = 0
  for w = 0 to 15: word = select64(w_idx == w, IN_USE[w], word)
  return (word & mask) != 0

function inuse_find_free(peak_regs): // scan 256..peak_regs-1 in IN_USE[4..15], else allocate peak_regs
  found = 0xFFFF
  for w = 4 to 15: // statically unrolled (registers 256..1023)
    inv = ~IN_USE[w]
    if found == 0xFFFF and inv != 0:
      cand = (w << 6) + ctz64(inv)
      if cand < peak_regs: found = cand
  return select32(found != 0xFFFF, found, peak_regs)

function emit_step_code_5b(gi, op, rd, ra, rb): // 5 byte writes via store_u8_w256 (ab=13, 0 var_shift[256]!)
  bits40 = (op & 0xFF) | ((rd & 0x3FF) << 8) | ((ra & 0x3FF) << 18) | ((rb & 0x3FF) << 28)
  base = (gi << 2) + gi // 5 * gi (0 multiply!)
  for b = 0 to 4: // statically unrolled
    store_u8_w256(STEP_CODE_WORDS, base + b, (bits40 >> (8 * b)) & 0xFF)

function select_init_word(i, CV*, IV, INIT_D): // 16-way scalar select32 (zero ROM addressing!)
  w = select32(i == 0, CV*[0], select32(i == 1, CV*[1], select32(i == 2, CV*[2], select32(i == 3, CV*[3], 0))))
  w = select32(i == 4, CV*[4], select32(i == 5, CV*[5], select32(i == 6, CV*[6], select32(i == 7, CV*[7], w))))
  w = select32(i == 8, IV[0],  select32(i == 9, IV[1],  select32(i == 10, IV[2], select32(i == 11, IV[3], w))))
  return select32(i == 12, INIT_D[0], select32(i == 13, INIT_D[1], select32(i == 14, INIT_D[2], select32(i == 15, INIT_D[3], w))))

function select_perm16(i): // 16-way scalar select32 for BLAKE3 PERM = [2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8]
  p = select32(i == 0, 2,  select32(i == 1, 6,  select32(i == 2, 3,  select32(i == 3, 10, 0))))
  p = select32(i == 4, 7,  select32(i == 5, 0,  select32(i == 6, 4,  select32(i == 7, 13, p))))
  p = select32(i == 8, 1,  select32(i == 9, 11, select32(i == 10, 12, select32(i == 11, 5, p))))
  return select32(i == 12, 9, select32(i == 13, 14, select32(i == 14, 15, select32(i == 15, 8, p))))

function phase0_build_circuit(P*, sl, m0, ks):
  // Separate offline ahead-of-time synthesis from public IV (peak RAM 924,768 B << 1 MiB, < 64 scalar regs).
  CV* = blake3_r7_compress(IV, P*, 0, 64, CHUNK_START)[:8] // 1 b3-comp (phase0b_b3_compressions)
  // Pass A: initialize WIRES (v=0..511, cur_m=512..1023, tmp_m=1024..1535, out_lit=1536..1791, ZERO_W32=1792..1823):
  for b = 0 to 31: store_u32_w256(WIRES, 1792 + b, 0)      // ZERO_W32[0..31] = 0
  for c = 0 to 3: // 4 columns -> cur_m[0..7] in WIRES[512..767] (0 var_shift!)
    ks_c = select32(c == 0, ks[0], select32(c == 1, ks[1], select32(c == 2, ks[2], ks[3])))
    ke_c = select32((ks_c >> 1) == 0, 0x40000000, select32((ks_c >> 1) == 1, 0x40000001,
           select32((ks_c >> 1) == 2, 0xC0000000, 0xC0000001)))
    ko_c = select32((ks_c & 1) == 0, 0x40000000, 0x40000001)
    we = ke_c; wo = ko_c
    for b = 0 to 31:
      store_u32_w256(WIRES, 512 + ((2*c) << 5) + b, we & 1); we = we >> 1
      val_o = select32(b == 31, 2 * (1 + c), wo & 1)       // bit 31 = input literals 2, 4, 6, 8 (x_0..x_3)
      store_u32_w256(WIRES, 512 + ((2*c + 1) << 5) + b, val_o); wo = wo >> 1
  inp_id = 4                                                // next input index in 4..255
  for wi = 8 to 15: // cur_m[8..15] in WIRES[768..1023]
    is_sl = ((wi == 8) and (sl == 0)) or ((wi == 10) and (sl == 1)) or ((wi == 12) and (sl == 2)) or ((wi == 14) and (sl == 3))
    for b = 0 to 31:
      if is_sl and (b < 4):
        store_u32_w256(WIRES, 512 + (wi << 5) + b, select32(b == 0, m0 & 1, 0))
      else:
        store_u32_w256(WIRES, 512 + (wi << 5) + b, 2 * (1 + inp_id)); inp_id += 1
  for i = 0 to 15: // initialize v[0..15][0..31] in WIRES[0..511] (compile-time scalar select over CV*, IV, INIT_D)
    w = select_init_word(i, CV*, IV, INIT_D)               // 16-way scalar select32
    for b = 0 to 31: store_u32_w256(WIRES, (i << 5) + b, w & 1); w = w >> 1
  n_nodes = 257                                             // 0=const, 1..256=256 input wires
  for r = 0 to 6: // rolled 7-round loop (calls compact rolled emit_G)
    emit_G(0,4,8,12,  0,1);  emit_G(1,5,9,13,  2,3)
    emit_G(2,6,10,14, 4,5);  emit_G(3,7,11,15, 6,7)
    emit_G(0,5,10,15, 8,9);  emit_G(1,6,11,12, 10,11)
    emit_G(2,7,8,13,  12,13); emit_G(3,4,9,14, 14,15)
    if r < 6: // apply fixed BLAKE3 word permutation PERM via WIRES[1024..1535]
      for i = 0 to 15:
        src_w = select_perm16(i) // [2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8]
        for b = 0 to 31: store_u32_w256(WIRES, 1024 + (i << 5) + b, load_u32_w256(WIRES, 512 + (src_w << 5) + b))
      for idx = 0 to 511: store_u32_w256(WIRES, 512 + idx, load_u32_w256(WIRES, 1024 + idx))
  for i = 0 to 7: // feed-forward -> out_lit[0..255] in WIRES[1536..1791] (exact n_nodes = 44,304, 0 dead nodes)
    for b = 0 to 31:
      ol = emit_xor(load_u32_w256(WIRES, (i << 5) + b), load_u32_w256(WIRES, ((i + 8) << 5) + b))
      store_u32_w256(WIRES, 1536 + (i << 5) + b, ol)
  // Pass B: static polarity pushing into {XOR=0, AND=1, OR=2, ANDN=3}:
  for nid = 0 to 256: store_u8_w256(POL, nid, 0)
  for nid = 257 to 44303:
    raw = load_u64_w256(NODES, nid)
    kind = (raw >> 40) & 1; l1 = (raw >> 20) & 0xFFFFF; l2 = raw & 0xFFFFF
    n1 = l1 >> 1; p1 = (l1 & 1) ^ load_u8_w256(POL, n1)
    n2 = l2 >> 1; p2 = (l2 & 1) ^ load_u8_w256(POL, n2)
    if kind == 0:
      op = 0; p_out = p1 ^ p2; s1 = n1; s2 = n2
    else if p1 == 0 and p2 == 0: op = 1; p_out = 0; s1 = n1; s2 = n2
    else if p1 == 0 and p2 == 1: op = 3; p_out = 0; s1 = n1; s2 = n2
    else if p1 == 1 and p2 == 0: op = 3; p_out = 0; s1 = n2; s2 = n1
    else: op = 2; p_out = 1; s1 = n1; s2 = n2
    store_u8_w256(POL, nid, p_out)
    store_u64_w256(NODES, nid, (op << 40) | (s1 << 20) | s2)
  Q = 0; q_bit = 1
  for i = 0 to 255: // rolled loop with fixed shift-by-1 q_bit (0 var_shift!)
    ol = load_u32_w256(WIRES, 1536 + i)
    if ((ol & 1) ^ load_u8_w256(POL, ol >> 1)) != 0: Q |= q_bit
    q_bit = q_bit << 1
  // Pass C: last-use & greedy register allocation into fixed registers R[0..772]:
  for nid = 0 to 44303:
    store_u16_w256(LAST_USE, nid, 0xFFFF); store_u16_w256(OUT_TARGET, nid, 0xFFFF)
  for gi = 0 to 44046:
    raw = load_u64_w256(NODES, 257 + gi); n1 = (raw >> 20) & 0xFFFFF; n2 = raw & 0xFFFFF
    store_u16_w256(LAST_USE, n1, gi); store_u16_w256(LAST_USE, n2, gi)
  for i = 0 to 255: // rolled loop over out_lit in WIRES[1536..1791]
    on = load_u32_w256(WIRES, 1536 + i) >> 1; store_u16_w256(LAST_USE, on, 44047)
    if load_u16_w256(OUT_TARGET, on) == 0xFFFF: store_u16_w256(OUT_TARGET, on, i)
  IN_USE[0]=~0ULL; IN_USE[1]=~0ULL; IN_USE[2]=~0ULL; IN_USE[3]=~0ULL
  for w = 4 to 15: IN_USE[w] = 0ULL             // statically unrolled
  for nid = 1 to 256: store_u16_w256(REG_OF, nid, nid - 1)
  peak_regs = 256
  for gi = 0 to 44046:
    nid = 257 + gi; raw = load_u64_w256(NODES, nid)
    op = (raw >> 40) & 3; n1 = (raw >> 20) & 0xFFFFF; n2 = raw & 0xFFFFF
    ra = load_u16_w256(REG_OF, n1); rb = load_u16_w256(REG_OF, n2)
    if load_u16_w256(LAST_USE, n1) == gi: inuse_set_clr(ra, 0)
    if n2 != n1 and load_u16_w256(LAST_USE, n2) == gi: inuse_set_clr(rb, 0)
    ot = load_u16_w256(OUT_TARGET, nid)
    if ot != 0xFFFF and inuse_test(ot) == 0: rd = ot
    else:
      rd = inuse_find_free(peak_regs)
      if rd == peak_regs: peak_regs += 1
    inuse_set_clr(rd, 1); store_u16_w256(REG_OF, nid, rd)
    emit_step_code_5b(gi, op, rd, ra, rb)       // static offline code image (never interpreted in Phase 1!)
  return (STEP_CODE_WORDS, Q)

// =========================================================================
// PHASE 1: K=64 Compile-Time Fixed-Wiring Walk, LFSR Epochs, Flat DP Append
// =========================================================================
function load_dp_u64(idx):  return load_u64_w256(DP_WORDS, idx)   // ab=15, w=256
function store_dp_u64(idx, val): store_u64_w256(DP_WORDS, idx, val) // ab=15, w=256

function restart_lane(j, mask_j, do_append, tag47): // compile-time fixed lane_tid[0..63], lane_epochs[0..63]
  tid = 0
  for k = 0 to 63: // statically unrolled branchless fixed-register mux (0 addressed memory!)
    eq = (j == k)
    tid = select32(eq, lane_tid[k], tid)
    lane_tid[k] = select32(eq, next_tid, lane_tid[k])
    lane_epochs[k] = select128(eq, 0, lane_epochs[k])
  if do_append != 0:
    store_dp_u64(dp_count, (tag47 << 17) | tid) // 1 read + 1 write (256b, ab=15)
    dp_count += 1
  x_new = S_0 ^ next_tid
  next_tid += 1
  not_mask_j = ~mask_j
  for b = 0 to 255: // statically unrolled fixed-address R[0..255]
    R[b] = select64((x_new >> b) & 1, R[b] | mask_j, R[b] & not_mask_j)

function dp_insert_loop(dp_mask):
  while dp_mask != 0:
    if dp_count >= R_MAX: goto phase2
    j = ctz64(dp_mask); dp_mask &= (dp_mask - 1)
    mask_j = 1ULL << j                          // 1 var_shift[64] = 1163
    tag47 = 0
    for b = 0 to 46: // statically unrolled fixed-address R[116..162]
      bit_b = ((R[116 + b] & mask_j) != 0)
      tag47 |= (bit_b << b)                     // compile-time fixed shift b
    restart_lane(j, mask_j, do_append=1, tag47=tag47)

function stage2b():
  if s2_count >= S2_MAX: goto phase2
  s2_count += 1
  z3 = z2 | R[28] | R[29] | ... | R[110]        // 83 or[64]
  ge23 = R[115] & (R[114] | (R[113] & R[112] & R[111])) // 3 and[64] + 1 or[64]
  dp_mask = ~(z3 | ge23)
  if dp_mask != 0: dp_insert_loop(dp_mask)

function epoch_update():
  epoch_idx += 1                                // 1 add[128]
  if epoch_idx >= N_EPOCHS: goto phase2         // 1 ucmp[128] + 1 branch
  for j = 0 to 63: // statically unrolled compile-time fixed lane_epochs[0..63]
    lane_epochs[j] += 1                         // 64 add[128]
    if lane_epochs[j] >= L_CAP_EPOCHS:          // 64 ucmp[128] + 64 branch
      if cut_count >= T_CUT_MAX: goto phase2
      cut_count += 1
      restart_lane(j, 1ULL << j, do_append=0, tag47=0) // compile-time constant mask 1ULL << j!

function phase1_walk():
  CV* = blake3_r7_compress(IV, P*, 0, 64, CHUNK_START)[:8]
  S_0 = independent_uniform_random256()
  dp_count = 0; cut_count = 0; epoch_idx = 0; slow_count = 0; s2_count = 0
  lfsr = 0x0001; next_tid = 64
  for j = 0 to 63: // statically unrolled compile-time fixed registers
    lane_tid[j] = j; lane_epochs[j] = 0
  // Statically unrolled 256-op select64 scatter of S_0 ^ j into fixed registers R[0..255]:
  for b = 0 to 5:   // statically unrolled (compile-time constant LANE_MASK[b] & bit b)
    R[b] = select64((S_0 >> b) & 1, ~LANE_MASK[b], LANE_MASK[b])
  for b = 6 to 255: // statically unrolled (compile-time bit b, 0 var_shift!)
    R[b] = select64((S_0 >> b) & 1, 0xFFFFFFFFFFFFFFFF, 0)
inner_loop_head:
  step_b3_r7_x64(R[0..772])                     // 44,047 compile-time fixed-wiring Boolean gates
  z1 = R[0] | R[1] | ... | R[11]                // 11 or[64]
  z1_32 = z1[0..31] & z1[32..63]                // 1 and[32]
  z1_16 = z1_32[0..15] & z1_32[16..31]          // 1 and[16]
  z1_8  = z1_16[0..7] & z1_16[8..15]            // 1 and[8]
  s1_hit = ~(z1_8[0] & z1_8[1] & ... & z1_8[7]) // 7 and[1] + 1 not[1]
  fb = lfsr[0] ^ lfsr[2] ^ lfsr[3] ^ lfsr[5]    // 3 xor[1]
  lfsr = (lfsr >> 1) | (fb << 15)               // fixed wiring (0)
  t = lfsr ^ 0x0001                             // 1 not[1]
  t8 = t[0..7] | t[8..15]                       // 1 or[8]
  ep_done = ~(t8[0] | t8[1] | ... | t8[7])      // 7 or[1] + 1 not[1]
  slow = s1_hit | ep_done                       // 1 or[1]
  if slow == 0: goto inner_loop_head            // 1 branch (0 extra not[1])
  slow_ovf = (slow_count >= S_SLOW_MAX)         // 1 ucmp[128]
  slow_count += 1                               // 1 add[128]
  z2 = z1 | R[12] | R[13] | ... | R[27]         // 16 or[64]
  s2a_hit = (z2 != 0xFFFFFFFFFFFFFFFF)          // 1 not_equal[64]
  dispatch = slow_ovf | s2a_hit | ep_done       // 2 or[1]
  if dispatch == 0: goto inner_loop_head        // 1 branch
  if slow_ovf != 0: goto phase2                 // dispatcher branch 1
  if s2a_hit != 0: stage2b()                    // dispatcher branch 2 (BEFORE epoch_update!)
  if ep_done != 0: epoch_update()               // dispatcher branch 3
  goto inner_loop_head                          // dispatcher branch 4
phase2:
  return dp_count

// =========================================================================
// PHASE 2: In-Place 0-Indexed Max-Heap Heapsort on DP[0..n-1] (n <= 98,304)
// =========================================================================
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
  if n < 2: return (0, 0, 0)                    // NO_MATCH
  for start = (n >> 1) - 1 downto 0: sift_down(start, n)
  for end = n - 1 downto 1:
    top = load_dp_u64(0); last = load_dp_u64(end)
    store_dp_u64(end, top); store_dp_u64(0, last)
    sift_down(0, end)
  prev = load_dp_u64(0)
  for i = 1 to n - 1:
    cur = load_dp_u64(i)
    if (cur >> 17) == (prev >> 17) and (cur & 0x1FFFF) != (prev & 0x1FFFF):
      return (prev & 0x1FFFF, cur & 0x1FFFF, 1)
    prev = cur
  return (0, 0, 0)                              // NO_MATCH

// =========================================================================
// PHASE 3: Cap-Exact Checkpointed Width-32 Retrace (CHK[0..1023], ab=10)
// =========================================================================
function mul10_delta(m): // 0 <= m <= 512, fixed shift by 1 only (0 multiply[128])
  acc = 0; cur = DELTA
  for b = 0 to 9:
    if (m & 1) != 0: acc = acc + cur            // add[128]
    m = m >> 1; cur = cur << 1                  // fixed shift by 1 (0 gates)
  return acc

function divmod_delta(pos): // 0 <= pos <= 512*DELTA, fixed shift by 1 only (0 var_shift)
  q = 0; rem = pos; cur = DELTA_SHL_9           // compile-time constant DELTA << 9
  for b = 0 to 9:
    q = q << 1
    if rem >= cur: rem = rem - cur; q = q | 1   // ucmp[128], sub[128]
    cur = cur >> 1                              // fixed shift by 1 (0 gates)
  return (q, rem)

function walk_store_chk(x0, base_off): // <= L_CAP_ACTUAL compressions, <= 512 writes
  x = x0
  for blk = 0 to 511:
    CHK[base_off + blk] = x                     // 1 write(width=256, address_bits=10)
    off = 0
    while true: // bottom-tested: 1 branch per compression
      x = blake3_r7_compress(CV*, M(x), 0, 64, 10)[:8] ^ Q // 1 b3-comp + 1 xor[256]
      off += 1                                  // 1 add[128]
      not_dp = ((x[0..63] | x[64..110]) != 0) | (x[111..115] >= 23) // or[64], ne[64], ucmp[8], or[1]
      is_dp = ~not_dp                           // not[1] (0)
      if is_dp | (off == DELTA): break          // eq[128], or[1], branch
    if is_dp: return (mul10_delta(blk) + off, x, 1)
  return (0, 0, 0)

function advance_g(x, r): // 0 <= r < DELTA; bottom-tested: <= r compressions & <= r inner branches!
  if r == 0: return x                           // <= 10 outer guards charged in p3_outer_ctrl_ops
  off = 0
  while true:
    x = blake3_r7_compress(CV*, M(x), 0, 64, 10)[:8] ^ Q
    off += 1
    if off == r: return x                       // 1 eq[128] + 1 branch per step

function retrace_pair(tid_a, tid_b):
  base_a = 0; base_b = 512
  (len_a, dp_a, ok_a) = walk_store_chk(S_0 ^ tid_a, base_a)
  (len_b, dp_b, ok_b) = walk_store_chk(S_0 ^ tid_b, base_b)
  if !(ok_a and ok_b and dp_a == dp_b): return FAIL
  if len_a < len_b: swap(len_a, len_b); swap(base_a, base_b)
  diff = len_a - len_b
  (diff_q, diff_r) = divmod_delta(diff)
  lo = 0; (hi_q, hi_r) = divmod_delta(len_b); hi = hi_q + (hi_r != 0) // hi <= 512
  for iter = 0 to 8: // <= 9 steps; lo < hi <= 512 => 0 <= mid + diff_q <= 511 strictly!
    if hi - lo <= 1: break
    mid = (lo + hi) >> 1
    xa = advance_g(CHK[base_a + mid + diff_q], diff_r); xb = CHK[base_b + mid]
    if xa == xb: hi = mid else: lo = mid
  xa = advance_g(CHK[base_a + lo + diff_q], diff_r); xb = CHK[base_b + lo]
  if xa == xb: return FAIL
  off = 0; hit = 0
  while true: // bottom-tested: <= 2 * DELTA compressions, <= DELTA branches
    na = blake3_r7_compress(CV*, M(xa), 0, 64, 10)[:8] ^ Q
    nb = blake3_r7_compress(CV*, M(xb), 0, 64, 10)[:8] ^ Q
    off += 1; hit = (na == nb)
    if hit | (off == DELTA): break
    xa = na; xb = nb
  if hit and (xa != xb):
    m1 = P* || M(xa); m2 = P* || M(xb)
    d1 = blake3_r7_full_128(m1); d2 = blake3_r7_full_128(m2) // 4 compressions
    if d1 == d2: return (m1, m2) // equal[256] + not_equal[256] charged in p3_outer_ctrl_ops
  return FAIL

// =========================================================================
// TOP-LEVEL DRIVER (Offline Phase 0 + Online Phases 1, 2, 3)
// =========================================================================
function main():
  // Offline ahead-of-time synthesis (depends solely on public BLAKE3 IV; 100% charged):
  (best_idx, best_sl, best_m0, best_ks) = phase0_scan()
  P* = [best_idx, 0, 0x20261229, 0, ..., 0]
  (STEP_CODE_WORDS, Q) = phase0_build_circuit(P*, best_sl, best_m0, best_ks)
  // Online attack using the compiled fixed-wiring circuit step_b3_r7_x64:
  n_dp = phase1_walk()
  (tid_a, tid_b, found) = heapsort_and_scan(n_dp)
  if found == 0: return FAIL
  return retrace_pair(tid_a, tid_b)
```
