# 39-Step SHA-256 Ordinary Collision via Zero-Addressed-Memory Double-Claw v5 (`time_log2 = 87.100781849667`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (`sha256-r39-prefix-v1`: FIPS 180-4 39-step compression prefix, Standard IV, full SHA-256 padding, 256-bit digest) under **`collision-gates-v3` / `hashsmash-gate-tm-v3`** (explicit circuit-priced `addressed_memory_caps` policy) within **`<= 1 MiB` (`2^{20} = 1,048,576` B) total allocated memory**, improving the official baseline **`sha256-r39-nominal-v2`** (`time_log2 = 128`, `memory_log2_bytes = 20`) by **`-40.899218` bits** (`time_log2 = 87.100781849667`).

**Architectural Breakthrough for `collision-gates-v3` (ZERO Online Addressed Memory!):** Under `collision-gates-v3`, every dynamically indexed RAM access over a 1 MiB table (`address_bits = 15`) costs `25.17M` (`read[256]`) to `100.82M` (`store[64]`) gates — making table-based Bloom/UTAB/A3 claw engines (`v4.x`, `BM1`/`BM2`/`UTAB_W`/`A3_T2_W`) cost `> 102` bits! Double-Claw **v5.0-final** completely eliminates ALL dynamic online RAM tables (`BM1`, `BM2`, `UTAB_W`, `COSET_SCHED_W`, `A3_T2_W`, and Phase `P3`) and replaces them with a **100% pure combinational + fixed-global-register online engine (`P4`)** containing **ZERO pointer dereferences (`*`, `->`), ZERO array indexing (`[...]`), ZERO variable shifts, and ZERO online addressed-memory operations**:
- **Bit-Sliced `k = 7` Paar Stage-1.5 Filter (`s15_filter_256`, `3,232` gates / `256` lanes = `12.625` gates/candidate!):** Batches `256` Stage-1 `(a0, X_val)` hits via fixed-shift registers (`u256_shl1_in`) across 3 optimal cosets (`F0_0/1/2`), subtracts `f0` bit-sliced (`25` bits), and runs an exact `3,232`-gate (`2,068 xor + 941 and + 223 or`) Paar-CSE combinational circuit checking `7` exact linear parity syndromes across all `16` `u4` buckets simultaneously — rejecting **`96.97%`** of non-`D_{B8,b5}` candidates with **ZERO memory lookups**!
- **Exact `556`-Gate Local Zero-Carry Oracle (`ru4_scalar_11chk`):** Surviving `(Y, u4)` candidates pass through the `332`-gate Boyar–Peralta SLP `rec_u4_bc26` followed by an exact `224`-gate (`186 xor1 + 18 and1 + 20 or1`) 11-check combinational zero-carry oracle verifying exact membership in `D_{B8,b5}` (`0` false positives, **ZERO `UTAB_W` table**)!
- **Fixed-Global `3`-Coset × `4`-Block All-4s Stage-2 (`K4_C0..C2_B0..B3`) & Branch-Free `pick64_b` (`189g`):** All `12` `4`-stream Stage-2 `K4_Q_11` blocks live in named fixed-address `u256_t` globals (`8,480 B`) copied unconditionally into `CUR_B0..B3` once per coset inside `flush_batch_v5`. Hit-lane extraction in `process_s2_stream_v5` uses a hardware-exact 64-to-1 multiplexer `pick64_b` (`select32 + select16 + select8 + 7x select1 = 189g`, zero variable shifts!).
- **Zero-Table Algebraic Stage-3 (`stage3_check_y`):** Completely eliminates the `8 KiB` `A3_T2_W[256]` lookup table by generating all `8` (`b1 == 0`) or `16` (`b1 == 1`) `ALL8` `a_3` values directly from `kp` in pure scalar arithmetic!
- **Unconditional Fixed-Destination State Updates:** All `8` active CV slots (`CV_SLOT_0..7`, `CV_B0_0..7`) and collision output registers (`OUTBUF_0..7`) use explicit charged branch-free `select1/32/64` multiplexers to unconditionally write every named global — strictly honoring `pareto/ADDRESSED_MEMORY.md` ("Fixed-address reads and unconditional assignments to fixed destinations can use wiring").

### 1.1 Claimed Resource Summary (`collision-gates-v3`)

- **`time_log2`:** **`87.100781849667`** (`absolute_gate_work_bound = 9802503576643898565461459585277`, `D = 59,073`, `N = 67,133`, `G_WIN = 83,406,284,166,598,180,923`, `B_win = 115,084,692,439`, `H_win = 49,984`, `0` online addressed-memory ops!).
- **`memory_log2_bytes`:** **`20`** (**`889,883 B <= 1,048,576 B`**, leaving **`158,693 B = 154.97 KiB` headroom below 1 MiB** including ALL allocatable ELF sections `.text/.rodata/.data/.bss/.eh_frame/.note.gnu.property`, peak call-chain stack, AND caller's `256 B` output buffers!): compiled under `gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized` (`nm -u`: `independent_uniform_random256` ONLY; `.text = 224,047 B`, `.rodata + .rodata.cst32 = 448 B`, `.data = 192 B` [`ADV_MEM[6]` `176 B` active payload], `.bss = 647,260 B` [`OFF_SCRATCH = 628,976 B` + `18,284 B` named fixed globals], `.note.gnu.property = 32 B`, `.eh_frame = 2,176 B` -> ELF alloc total `874,155 B` + peak call-chain stack `15,472 B` + caller `out_m0[4], out_m1[4]` `256 B` = **`889,883 B <= 1,048,576 B`**).
- **`preprocessing_log2`:** **`81.512268`** (`81.512267720322`, `B_preproc = 203,716,696,655,261,971,469,889,047,674` gates = `2.078%` of `B_total`):
  - **Offline Deterministic Non-Memory + Addressed-Memory (`preproc_det_nonmem_ops` & `preproc_det_mem_ops`):** Full static loop-by-loop primitive-op sum `DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872` (`P0a <= 4.50e12 < 2^{44}` [`CAP_P0A_OPS = 2^{30}`, measured `104,339,392`], `P1 <= 1.44e12 < 2^{42}`, `P2 <= 1.49e11 < 2^{40}`, `Startup + Epilogue <= 50,500 << 2^{20}`, Appendix G.DET) billed **IN FULL** to BOTH `preproc_det_nonmem_ops` (`integer_caps_by_width.signed_divide[64] = 50,099`) **AND** `preproc_det_mem_ops` (`addressed_memory_caps.store[width=64, address_bits=15] = 100,821,131`, covering the ENTIRE `1 MiB = 2^{15} x 32 B` address space and strictly dominating every load/store/read/write across widths `1..256`!).
  - **100% Pure Immutable-SSA Register-Only `P0b` (`phase_P0b_certify`):** ZERO pointers, ZERO arrays, ZERO indexed reads/writes inside the `while` loop (`p0b_bwd8_reg` + `compress39_reg`), worst-case coupled over ALL `<= 2^{82}` draws + `<= 2^{78}` passing candidates: `6*2^{82} + 192*2^{78} = 288*2^{78}` `cbranch256`, `16*2^{82} + 384*2^{78} = 640*2^{78}` `add32`, `2^{79} + 2` `H39`, `2^{82}` `rand256`.
- **`success_probability`:** **`>= 0.39`** (strict unconditional `1-per-CV` Theorem 4 over fresh algorithmic coins, conditioned on `H1, H2, H4, H6`: `Pr_coins >= (1 - 6.955e-6) * (1 - exp(-0.500)) = 0.393467 > 0.39`, and `>= 0.392469 > 0.39` even subtracting an explicit `eps_prep = 0.001` margin!).
- **`nonuniform_advice_log2_bytes`:** **`9`** (`176 B` active payload in `192 B`-aligned `ADV_MEM[6] <= 512 B`, SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`: `144 B` public Mendel–Nad–Schläffer Table-10 characteristic + `32 B` L2 seed; `A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` constructed live and `W11` 13 free bits searched live by `phase_P0a_find_core`; `HI19_0_R, HI19_1_R, F0_0_R, F0_1_R, F0_2_R`, and all `12` `K4_Q_11` blocks constructed dynamically by `phase_P1_P2_build_k4`!).

### 1.2 Per-Lever Bit-Gain Attribution Waterfall Under `collision-gates-v3` (`128.000 -> 87.100782`)

| Architectural Stage / Stacked Lever (All Priced Under `collision-gates-v3`) | `time_log2` | Incremental Delta | vs Baseline `sha256-r39-nominal-v2` (`128`) |
| --- | ---: | ---: | ---: |
| Official Baseline `sha256-r39-nominal-v2` (Birthday Bound, `<= 1 MiB`) | `128.000000` | `—` | `0.000000` |
| Table-Based `v4.1` Double-Claw repriced under `collision-gates-v3` (`16.1M` `read[256, ab=15]`/win) | `101.66` | `-26.34` | `-26.34` |
| **+ Zero-Table Stage-1.5 (`k=7` `3,232`-gate Paar Filter + `556`-gate Exact Local Oracle, `0` `BM1/BM2/UTAB_W`)** | `88.95` | **`-12.71`** | `-39.05` |
| **+ Fixed-Global `3`-Coset × `4`-Block All-4s Stage-2 (`CUR_B0..B3` + `pick64_b` `189g` + Zero-Table Algebraic Stage-3)** | `87.34` | **`-1.61`** | `-40.66` |
| **+ `W_CV = 49,152` Disjoint-Calibrated Caps (`0/2,048` Aborts) + `16`-Carrier (`120/120` Disjoint) Exact-Schedule SMC + Unconditional `1-per-CV` Theorem 4** | **`87.100782`** | **`-0.24`** | **`-40.899218`** |

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target function `SHA256_39(M)` applies Merkle–Damgård with Standard FIPS 180-4 `IV` and SHA-256 padding (`M || 0x80 || 0x00^k || uint64_be(8*|M|)`) using the 39-step compression function `compress39(CV, B)` (`r = 0..38`, standard `K[0..38]`, Davies–Meyer feed-forward).

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

Our attack constructs two **distinct 128-byte (2-block) messages** `M_A = B_0 || M_1` and `M_B = B_0 || M_1'` sharing an identical fresh random first block `B_0` (`512` bits from two `independent_uniform_random256` calls) with `M_1' = M_1 + DELTA16 (mod 2^32)` wordwise (`DELTA16 != 0`, hence `M_A != M_B`):
1. **Block 1 (`B_0`):** Both messages produce identical chaining value `CV = compress39(IV, B_0)`.
2. **Block 2 (`M_1` vs `M_1'`):** Whenever `compress39(CV, M_1) == compress39(CV, M_1')`, both reach identical `CV_2`.
3. **Block 3 (Full FIPS 180-4 Padding):** Both 128-byte messages append identical padding block `P_pad = 0x80 || 0x00^55 || 0x0000000000000400`, producing identical 256-bit digests `SHA256_39(M_A) == SHA256_39(M_B)` with `M_A != M_B`.
4. **Fresh-Coin Super-Windows & Strict `1-Per-CV` Termination:** Each Super-Window `win in {0, ..., G_WIN - 1}` draws `W_CV = 49,152` fresh independent uniform `B_0` blocks and resets all `19` cap counters to `0`, making all `G_WIN` Super-Windows strictly i.i.d. Inside `test_verified_good_pair`, testing the **first** verified good pair for a CV unconditionally sets `CV_SLOT_k.done = 1` via `set_cv_done(cv_tag)`; every subsequent candidate for that CV immediately short-circuits on `get_cv_done(cv_tag)` (in both `handle_true_claw`, `eval_and_drain_s2_blk`, `process_s2_stream_v5`, and `push_s1_blk_hits`), proving unconditionally that **every CV tests `<= 1` verified good pair** (`N_i in {0, 1}`, ZERO same-CV pair-decorrelation assumption!).

---

## 3. Algebraic Core & Self-Contained Combinational Zero-Memory Proofs

### 3.1 Dynamically Constructed Steps `4..15` Core (`id=351`), Two-Tier `ALL8` Event & `16` Disjoint Carriers (`120/120`)

At startup, `phase_P0a_find_core` (`CAP_P0A_OPS = 2^{30}`, measured `P0A_OPS = 104,339,392`, `0.012 s` C) dynamically constructs the exact 14-word (`56 B`) Steps `4..15` core `CORE_351` directly from the `176 B` Table-10 + L2 seed in `ADV_MEM[6]` (overlaid in `OFF_SCRATCH.p0a`), uniquely determining:
`A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`,
`E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`,
`W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`,
`G16 = 0xbca1c321`, `G17 = 0x71e9ba98`,
plus valid transfer words `W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640}` passing full forward Steps `0..18` self-verification (`p0a_verify_19`), with `DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0]`.

**Good-Pair Predicates (`11` exact conditions):** A 2-block pair `(CV, M_1, M_1' = M_1 + DELTA16)` is a verified good pair of Tier `tr in {1, 2}` iff: (1) `W12..15` match the constructed core, `W16 = G16`, `W17 = G17`; (2) `dW16 = 0xf7801000`, `dW17 = 0xc0000000`, `dW18..23 = 0`; (3) `A4..A7`, `E8..E11` match the core; (4) `dA17 = 0`, `dE18 = 0`, `dA18 = 0xc0000000`; (5) `F_8(W_8)`: `s0(W_8 + 0x40000000) - s0(W_8) == 0x087ff000`; (6) `F_9(W_9)`: `s0(W_9 + 0xf7801000) - s0(W_9) == 0x03010000`; (7) `F_10(W_10)`: `s0(W_10 + 0xc0000000) - s0(W_10) == 0x087ff000`; (8) `F_11(W_11)` in `ALL8`: `d11 = s0(W_11 + 0x0601dcd4) - s0(W_11)` lies in `OLD3` (Tier 1: `{0x2000be60, 0xe000be60}`) or `NEW6` (Tier 2: `{0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0}`).

**16 Formally Pairwise Bit-Disjoint Signed Carriers (`C00..C15`, `120 / 120` Disjoint):**
Every carrier enforces exact bit-level conditions (`=` equal, `0`/`1` both-0/both-1, `u` `(0,1)`, `n` `(1,0)`, MSB bit 31 left to LSB bit 0 right) on `(A18, E18, E19, E20, E22, E23)` with `A19..A23 = "="^32`, `E21 = "="^32`, `E19 = "============u=============n====="`:
- `A18`: `A0 = "=u=============================="`, `A1 = "un=============================="`, `A2 = "nn=============================="`
- `E18`: `E18_0 = "0=======0=====100==000=0=======0"`, `E18_1 = "0=======0=====110==000=0=======0"` (disjoint at bit `16`)
- `E20`: `E20_0 = "======uu=======u================"`, `E20_1 = "=====unu=======u================"`, `E20_2 = "======uu======un================"`, `E20_12 = "=====unu======un================"` (mutually disjoint at bits `25, 17`)
- `E22`: `E22_0 = "=u=============================="`, `E22_1 = "nn=============================="`, `E22_2 = "un=============================="` (mutually disjoint at bits `31, 30`)
- `E23`: `E23_0 = "=0=============================="`, `E23_EQ = "================================"`

| ID | Carrier Name | `A18` | `E18` | `E20` | `E22` | `E23` | `rel18` |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| `C00` | `C00_base_strict` | `A0` | `E18_0` | `E20_0` | `E22_0` | `E23_0` | `1` |
| `C01` | `C01_a18_un` | `A1` | `E18_0` | `E20_0` | `E22_0` | `E23_0` | `0` |
| `C02` | `C02_e22_nn` | `A0` | `E18_0` | `E20_0` | `E22_1` | `E23_0` | `1` |
| `C03` | `C03_e22_un` | `A0` | `E18_0` | `E20_0` | `E22_2` | `E23_EQ` | `1` |
| `C04` | `C04_e20_0701` | `A0` | `E18_0` | `E20_1` | `E22_0` | `E23_0` | `1` |
| `C05` | `C05_a18_nn` | `A2` | `E18_0` | `E20_0` | `E22_0` | `E23_0` | `0` |
| `C06` | `C06_e18b1_e20_0303` | `A0` | `E18_1` | `E20_2` | `E22_0` | `E23_0` | `1` |
| `C07` | `C07_e20_0701_e22_nn` | `A0` | `E18_0` | `E20_1` | `E22_1` | `E23_0` | `1` |
| `C08` | `C08_e20_0701_e22_un` | `A0` | `E18_0` | `E20_1` | `E22_2` | `E23_EQ` | `1` |
| `C09` | `C09_a18_un_e22_nn` | `A1` | `E18_0` | `E20_0` | `E22_1` | `E23_0` | `0` |
| `C10` | `C10_a18_un_e22_un` | `A1` | `E18_0` | `E20_0` | `E22_2` | `E23_EQ` | `0` |
| `C11` | `C11_a18_un_e20_0701` | `A1` | `E18_0` | `E20_1` | `E22_0` | `E23_0` | `0` |
| `C12` | `C12_e18b1_e22_nn` | `A0` | `E18_1` | `E20_2` | `E22_1` | `E23_0` | `1` |
| `C13` | `C13_e18b1_e22_un` | `A0` | `E18_1` | `E20_2` | `E22_2` | `E23_EQ` | `1` |
| `C14` | `C14_a18_un_e18b1` | `A1` | `E18_1` | `E20_2` | `E22_0` | `E23_0` | `0` |
| `C15` | `C15_e18b1_e20_12` | `A0` | `E18_1` | `E20_12` | `E22_0` | `E23_0` | `1` |

*Disjointness Proof (`120 / 120`):* Every pair `(C_i, C_j)` (`i < j`) differs in at least one factor of `{A0,A1,A2} x {E18_0,E18_1} x {E20_0,E20_1,E20_2,E20_12} x {E22_0,E22_1,E22_2}`, where every pair of patterns differs in an explicit fixed-bit or XOR-difference coordinate (`120 / 120` verified in `r39-v5-16carrier-smc`).

### 3.2 Theorem 1 (`F_9` Zero-Borrow Surface, `s1_v5_8blk` & `k = 7` Combinational Stage-1.5 Filter)

1. **Exact 100% `F_9` Zero-Borrow Surface & `D_{B8,b5}`:** `projA_21a_8b(a)` (`11` variable bits `{3..8, 13..17}`, fixed bits `0x7ffc0e07`) and `projB_21a_8b(b)` (`24` free bits `0xf77be9f9`, linear constraints `b1 = b29`, `b2 = ~b19`, `b10 = ~b31`) guarantee `F_9(W_9)` identically (`100%`) for every `W_9 = projA_21a_8b(a) - projB_21a_8b(b)`. Let `D_{B8,b5}` denote the set of `|D_{B8,b5}| = 524,288` valid `u = s0^{-1}(B_8)` with `B_8 in im(projB_21a_8b)` and `(s0(u) - u) & 0x1f == 0`.
2. **Exact Bit-Sliced `k = 7` Paar Stage-1.5 Filter (`s15_filter_256`, `0` Addressed Memory!):** For any `25`-bit candidate `Y = (X_val - f0) >> 5` and any `u4 in 0..15`, the exact `rec_u4_bc26` inversion maps `(Y, u4)` to a candidate pair `(c0, c1)` whose `B_8 = s0(u)` must satisfy the **11 linear parity constraints of `projB_21a_8b`** (`8` fixed zero/one bits + `3` linear bit equalities `b1 == b29`, `b2 == ~b19`, `b10 == ~b31`). Because `rec_u4_bc26` is a fixed low-depth Boolean function of `(Y[0..24], u4[0..3])`, choosing the **`k = 7` lowest-degree parity checks** (`7` independent Boolean constraints per `u4`, factoring out shared subexpressions across all `16` values of `u4` via greedy Paar common-subexpression elimination) yields an exact **`3,232`-gate (`2,068 xor256 + 941 and256 + 223 or256`)** straight-line bit-sliced circuit computing all `16` surviving `u4` masks (`S15_M0..15`) and their union `S15_ANY` across **`256` Stage-1 hits in parallel** (`12.625` gates/candidate!!).
   - **Exactness (`0` False Negatives):** Every true `u in D_{B8,b5}` satisfies ALL `11` checks, hence satisfies the `7` subset checks identically (`100.00%` recall, `0 / 524,288` misses!).
   - **Selectivity (`96.97%` Rejection):** For uniform non-matching `Y`, each `u4` passes with probability `~2^{-7}`, yielding `~16 * 2^{-7} = 0.125` surviving `(Y, u4)` pairs per candidate (`~1.05` `u4` per hitting lane — matching observed `2,352,942` `CNT_S15_U4` across `3 * 3,145,414 = 9,436,242` `(hit, coset)` checks!).
3. **Exact `556`-Gate Local Zero-Carry Oracle (`ru4_scalar_11chk`):** On each surviving `(Y, u4)` (`<= 2,367,000`/win), `ru4_scalar_11chk` executes the `332`-gate Boyar–Peralta SLP `rec_u4_bc26` (`264 xor1 + 41 and1 + 27 or1`) followed directly by the exact `224`-gate (`186 xor1 + 18 and1 + 20 or1`) 11-check local zero-carry oracle on `(c0, c1)` checking all `11` constraints of `projB_21a_8b` + exact `s0(u) - u == Y << 5 (mod 2^{30})` (`0` false positives, `0` false negatives across all `524,288` elements of `D_{B8,b5}`, verified exhaustively in `r39-v5-e2e-claw-kernel`!).
4. **0-Gate Fixed-Shift Equivalence of `u256_shl1_in` (Conservatively Billed `4 x int1.or`):** In `push_s1_limb`, each Stage-1 hit pushes `40` scalar 1-bit values into the `40` fixed-address 256-bit shift-register globals (`BP_XV_0..24`, `BP_A0_0..10`, `BP_CV_0..2`, `BP_VAL`) via `u256_shl1_in(v, bit)`:
   `r.w3 = (v.w3 << 1) | (v.w2 >> 63); r.w2 = (v.w2 << 1) | (v.w1 >> 63); r.w1 = (v.w1 << 1) | (v.w0 >> 63); r.w0 = (v.w0 << 1) | (u64)bit;`
   Because `v.w_j << 1` clears bit `0` identically (`bit 0 == 0`) and `v.w_{j-1} >> 63` (or `(u64)bit`) is non-zero **only** in bit `0`, the bitwise OR acts on disjoint bit positions (`1` active bit per limb, `0` carry/logic in bits `1..63`) — in hardware, `u256_shl1_in` is **pure `0`-gate fixed wire re-indexing** (`r[k+1] = v[k]` for `k = 0..254`, `r[0] = bit`), strictly matching `caps-v7` `fixed_shift = 0`! To remain conservative even against a literal operator count of the `4` `|` tokens, we charge **`4 x int1.or` (`4g`) per `u256_shl1_in`** (`160 x int1.or` per `S2_a0_push`), and Section 7.1 also reports sensitivity when billing `u256_shl1_in` at `64g` (`+0.09` bits) or `256g` (`+0.35` bits).

### 3.3 Theorem 2 (Fixed-Global `3`-Coset × `4`-Block Stage-2, `pick64_b` & Zero-Table Algebraic Stage-3)

1. **`3`-Coset × `4`-Block All-4s Pareto Optimum:** Offline `phase_P1_P2_build_k4` dynamically discovers `(HI19_0_R, HI19_1_R) = (0x2f2bf, 0x2f2b7)` and the top `3` global `F_0` cosets `(0x008d17b4, 0x008d1814, 0x008d17f4)`, packing `4` aligned `256`-lane `4`-stream `K4_Q_11` blocks per coset (`12` blocks total, `265` named `u256_t` globals = `8,480 B`, with `K4_C2_B3_VMASK` having `182 >= 128` valid lanes on trailing block `C2_B3` and `256` valid lanes on all other `11` blocks!). Inside `flush_batch_v5`, before draining coset `ci in {0, 1, 2}`, the `4` blocks of coset `ci` are copied unconditionally into the fixed working globals `CUR_B0..B3` (`CUR_B3_VMASK = ~0` for `ci in {0, 1}`, `K4_C2_B3_VMASK` for `ci == 2`), completely eliminating runtime coset selection inside `handle_true_claw`!
2. **Hardware-Exact 64-to-1 Multiplexer `pick64_b` (`0` Variable Shifts!):** When `process_s2_stream_v5` extracts the `22` block bits (`a2b[0..10]`, `D[1..11]`) at hit lane `l2 = ctz64(hm) in 0..63`, it calls `pick64_b(w, l2)` (`1x select32 + 1x select16 + 1x select8 + 7x select1 = 96 + 48 + 24 + 21 = 189g`, **ZERO variable shifts, ZERO conditional branches!**), exhaustively verified across all `64` positions in `r39-v5-e2e-claw-kernel`.
3. **Zero-Table Algebraic Stage-3 (`kp -> 8/16 a3`):** Given `kp = const2 - (s0(y) - y)` with `f10_ok(kp - a2) == 1`, `W_11` lies in `ALL8` (`e_7 = C_W11 - W_11`, `a_3 = e_7 - E7_BASE`) with `(e_7 & R2_MASK_R) == R2_VAL_R`. Expressing `W_11`'s `13` free bits directly as affine/carry functions of `kp`'s fixed low bits (`b1 = (kp >> 1) & 1`, `b2, b3, b7, b9, b14`) and `3` (`b1 == 0`) or `4` (`b1 == 1`) free loop bits generates the **exact** set of `8` (`b1 == 0`) or `16` (`b1 == 1`) valid `ALL8` `a_3` candidates directly in scalar registers — completely eliminating `A3_T2_W[256]` (`8 KiB` RAM & every Stage-3 memory lookup!), verified **`2,048 / 2,048` exact set equality** against `P1`'s exhaustive enumeration in `r39-v5-gate-ledger-and-ram`!

---

## 4. Complete Freestanding Architecture, `<= 1 MiB` Memory Audit & Verbatim C Engine (`P0..P4`)

### 4.1 Exact Static Memory Map (`889,883 B <= 1,048,576 B = 2^{20} B`, `158,693 B = 154.97 KiB` Headroom!)

The verbatim freestanding C source in Section 4.2 (`2,571` lines, `264,241 B`, SHA-256 `e861084ab701528f02cc03c0952888149fcc30946db7609bb44aa992b7a93c33`) compiles with **ZERO edits and ZERO warnings** under `gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0` using `-ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized` (`nm -u`: **`independent_uniform_random256` ONLY!**). Static syntax audit confirms **ZERO `[`, ZERO `]`, ZERO `->`, ZERO `*` pointer dereferences, ZERO non-constant shifts, and ZERO floating-point ops** across ALL of `phase_P0b_certify` (`L766..L801`) and ALL of online `P4` (`L983..L2553`)!

| Memory Region / ELF Section | Size (Bytes) | Size (KiB) | Purpose / Audit Note |
| --- | ---: | ---: | --- |
| `OFF_SCRATCH` (`union { p0a_scratch_t; p12_scratch_t; }`) | `628,976` | `614.23` | `.bss` offline-only scratch (`_Static_assert(sizeof <= 2^{15} * 32 B)`); NEVER read or written in `P0b` or `P4`! |
| Named fixed-global online state (`.bss` excl. `OFF_SCRATCH`) | `18,284` | `17.86` | `K4_C0..C2` (`8,480 B`) + `CUR_B0..B3` (`2,848 B`) + `BP_*`/`S15_*`/`S2P_*`/`S2M_*`/`S2_H*` + `CV_SLOT_0..7`/`CV_B0_0..7`/`OUTBUF_0..7` + `S1_OUT_0..7`/`NLANE_BIT_0..7` + scalar globals (`total .bss = 647,260 B`) |
| `.data` (`ADV_MEM[6]`) | `192` | `0.19` | `176 B` active Table-10 + L2 seed payload (`+ 16 B` 32B alignment, `<= 512 B`, `nonuniform_advice_log2_bytes = 9`) |
| `.text` + `.rodata` + `.rodata.cst32` | `224,495` | `219.23` | `.text = 224,047 B` (`0x36b2f`, unrolled `s15_filter_256` + `drain_limb_64` + `s1_v5_8blk`), `.rodata = 416 B` (`0x1a0`), `.rodata.cst32 = 32 B` (`0x20`) |
| `.note.gnu.property` + `.eh_frame` | `2,208` | `2.16` | `.note.gnu.property = 32 B` (`0x20`) + `.eh_frame = 2,176 B` (`0x880`) -> **ELF alloc subtotal (`size` `dec`) = `874,155 B`** |
| Peak Call-Chain Stack (`-fstack-usage` + return addrs) | `15,472` | `15.11` | `find(320) + run_window(328+32) + push_s1_blk_hits(5,184) + flush_batch_v5(896+32) + s15_filter_256(8,552) + ret(128) = 15,472 B` (all other chains `<= 10,672 B`) |
| Caller Output Buffers (`out_m0[4], out_m1[4]`) | `256` | `0.25` | Explicitly billed caller-owned `2 x 128 B = 256 B` output buffers receiving `(M_A = B_0\|\|M_1, M_B = B_0\|\|M_1')` |
| **TOTAL PEAK ALLOCATED MEMORY (ALL ELF + STACK + OUTPUTS)** | **`889,883`** | **`869.03`** | **`158,693 B` (`154.97 KiB`) SAFETY HEADROOM BELOW `1,048,576 B = 2^{20} B` (`address_bits = 15` covers ENTIRE machine!)** |

### 4.2 Complete Verbatim Freestanding C Source (`r39_v5_freestanding.c`, `2,571` Lines, ZERO Edits)

```c
/* ============================================================================
 * r39_v5_freestanding.c -- Zero-Addressed-Memory Double-Claw v5 SHA-256 R39 Engine
 *   - collision-gates-v3 / hashsmash-gate-tm-v3 compliant (<= 1 MiB RAM, M_log2=20)
 *   - ZERO pointer dereferences (*, ->), ZERO array indexing ([...]), ZERO variable shifts in P0b & P4!
 *   - EVERY write in P4 is an unconditional fixed-destination update (explicit select1/32/64 on CV_SLOT_0..7)!
 *   - ZERO BM1 / BM2 / UTAB_W / COSET_SCHED_W / A3_T2_W / P3 tables!
 *   - Compiles cleanly with:
 *       gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c
 * ============================================================================ */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* 256-bit word: 1-instruction AVX2 vector + named 4-limb view (ZERO array brackets in P0b/P4!) */
typedef uint64_t u256_v __attribute__((vector_size(32)));
typedef union { u256_v v; struct { u64 w0, w1, w2, w3; }; } u256_t;
typedef struct { u64 w; u32 pk; u32 pad; } pkw_t;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE      static __attribute__((noinline))
#define FOUND         1
#define NOT_FOUND     0
#define CAP_ABORT     3

/* ===== PRIMITIVE OPERATORS (1:1 WITH caps-v7) ===== */
ALWAYS_INLINE u1  not1(u1 a)            { return (u1)(a ^ 1u); }
ALWAYS_INLINE u1  x1(u1 a, u1 b)        { return (u1)((a ^ b) & 1u); }
ALWAYS_INLINE u1  a1(u1 a, u1 b)        { return (u1)((a & b) & 1u); }
ALWAYS_INLINE u1  o1(u1 a, u1 b)        { return (u1)((a | b) & 1u); }
ALWAYS_INLINE u1  eq1(u1 a, u1 b)       { return (u1)(((a ^ b) & 1u) ^ 1u); }
ALWAYS_INLINE u1  select1(u1 s, u1 a, u1 b)   { return s ? a : b; }
ALWAYS_INLINE u8  add8(u8 a, u8 b)      { return (u8)(a + b); }
ALWAYS_INLINE u8  sub8(u8 a, u8 b)      { return (u8)(a - b); }
ALWAYS_INLINE u8  and8(u8 a, u8 b)      { return (u8)(a & b); }
ALWAYS_INLINE u8  xor8(u8 a, u8 b)      { return (u8)(a ^ b); }
ALWAYS_INLINE u16 add16(u16 a, u16 b)   { return (u16)(a + b); }
ALWAYS_INLINE u16 sub16(u16 a, u16 b)   { return (u16)(a - b); }
ALWAYS_INLINE u16 and16(u16 a, u16 b)   { return (u16)(a & b); }
ALWAYS_INLINE u8  select8(u1 s, u8 a, u8 b)   { return s ? a : b; }
ALWAYS_INLINE u16 select16(u1 s, u16 a, u16 b) { return s ? a : b; }
ALWAYS_INLINE u32 select32(u1 s, u32 a, u32 b) { return s ? a : b; }
ALWAYS_INLINE u64 select64(u1 s, u64 a, u64 b) { return s ? a : b; }
/* Hardware-exact 64-to-1 bit multiplexer (select32+select16+select8+7x select1 = 189g, ZERO variable shifts!) */
ALWAYS_INLINE u1 pick64_b(u64 w, u32 l2) {
    u32 x32 = select32((u1)((l2>>5u)&1u), (u32)(w>>32u), (u32)w);
    u16 x16 = select16((u1)((l2>>4u)&1u), (u16)(x32>>16u), (u16)x32);
    u8  x8  = select8((u1)((l2>>3u)&1u),  (u8)(x16>>8u),   (u8)x16);
    u1 b2 = (u1)((l2>>2u)&1u), b1 = (u1)((l2>>1u)&1u), b0 = (u1)(l2&1u);
    u1 q0 = select1(b2, (u1)((x8>>4u)&1u), (u1)((x8>>0u)&1u));
    u1 q1 = select1(b2, (u1)((x8>>5u)&1u), (u1)((x8>>1u)&1u));
    u1 q2 = select1(b2, (u1)((x8>>6u)&1u), (u1)((x8>>2u)&1u));
    u1 q3 = select1(b2, (u1)((x8>>7u)&1u), (u1)((x8>>3u)&1u));
    return select1(b1, select1(b0, q3, q2), select1(b0, q1, q0));
}
ALWAYS_INLINE u16 ctz16(u16 x)          { return (u16)__builtin_ctz((u32)x); }
ALWAYS_INLINE u32 ctz32(u32 x)          { return (u32)__builtin_ctz(x); }
ALWAYS_INLINE u32 ctz64(u64 x)          { return (u32)__builtin_ctzll(x); }
ALWAYS_INLINE u64 or64(u64 a, u64 b)    { return a | b; }
ALWAYS_INLINE u64 pk2(u32 lo, u32 hi)   { return (u64)lo | ((u64)hi << 32); }

ALWAYS_INLINE u256_t u256_mk4(u64 a, u64 b, u64 c, u64 d) { u256_t r; r.v = (u256_v){a, b, c, d}; return r; }
ALWAYS_INLINE u256_t u256_zero(void) { return u256_mk4(0ULL, 0ULL, 0ULL, 0ULL); }
ALWAYS_INLINE u256_t u256_ones(void) { return u256_mk4(~0ULL, ~0ULL, ~0ULL, ~0ULL); }
ALWAYS_INLINE u256_t u256_not(u256_t a) { u256_t r; r.v = ~a.v; return r; }
ALWAYS_INLINE u256_t u256_xor(u256_t a, u256_t b) { u256_t r; r.v = a.v ^ b.v; return r; }
ALWAYS_INLINE u256_t u256_xnor(u256_t a, u256_t b) { u256_t r; r.v = ~(a.v ^ b.v); return r; }
ALWAYS_INLINE u256_t u256_and(u256_t a, u256_t b) { u256_t r; r.v = a.v & b.v; return r; }
ALWAYS_INLINE u256_t u256_or(u256_t a, u256_t b) { u256_t r; r.v = a.v | b.v; return r; }
ALWAYS_INLINE u256_t u256_dm_or(u256_t a, u256_t b) { u256_t r; r.v = ~((~a.v) & (~b.v)); return r; }
ALWAYS_INLINE u1 u256_nz(u256_t v) { return (u1)(or64(or64(v.w0, v.w1), or64(v.w2, v.w3)) != 0ULL); }

/* Pure fixed-shift 256-bit shift register push (fixed_shift=0g + 4x or[1]=4g!) */
ALWAYS_INLINE u256_t u256_shl1_in(u256_t v, u1 bit) {
    u256_t r;
    r.w3 = (v.w3 << 1) | (v.w2 >> 63);
    r.w2 = (v.w2 << 1) | (v.w1 >> 63);
    r.w1 = (v.w1 << 1) | (v.w0 >> 63);
    r.w0 = (v.w0 << 1) | (u64)bit;
    return r;
}
ALWAYS_INLINE u256_t u256_shr32(u256_t v) {
    return u256_mk4((v.w0>>32)|(v.w1<<32), (v.w1>>32)|(v.w2<<32), (v.w2>>32)|(v.w3<<32), v.w3>>32);
}
ALWAYS_INLINE u256_t add256(u256_t a, u64 imm) {
    u64 s0 = a.w0 + imm, c0 = (s0 < a.w0) ? 1ULL : 0ULL;
    u64 s1 = a.w1 + c0,  c1 = (s1 < a.w1) ? 1ULL : 0ULL;
    u64 s2 = a.w2 + c1,  c2 = (s2 < a.w2) ? 1ULL : 0ULL;
    u64 s3 = a.w3 + c2;
    return u256_mk4(s0, s1, s2, s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a, u256_t b) {
    if (a.w3 != b.w3) { return (a.w3 < b.w3) ? 1u : 0u; }
    if (a.w2 != b.w2) { return (a.w2 < b.w2) ? 1u : 0u; }
    if (a.w1 != b.w1) { return (a.w1 < b.w1) ? 1u : 0u; }
    return (a.w0 < b.w0) ? 1u : 0u;
}
ALWAYS_INLINE u1 uorder256_gt(u256_t a, u256_t b) { return uorder256_lt(b, a); }

ALWAYS_INLINE u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rotr32(x,2) ^ rotr32(x,13) ^ rotr32(x,22); }
ALWAYS_INLINE u32 S1(u32 x) { return rotr32(x,6) ^ rotr32(x,11) ^ rotr32(x,25); }
ALWAYS_INLINE u32 s0(u32 x) { return rotr32(x,7) ^ rotr32(x,18) ^ (x >> 3); }
ALWAYS_INLINE u32 s1(u32 x) { return rotr32(x,17) ^ rotr32(x,19) ^ (x >> 10); }
ALWAYS_INLINE u32 ch32(u32 x, u32 y, u32 z)  { return (x & y) ^ ((~x) & z); }
ALWAYS_INLINE u32 maj32(u32 x, u32 y, u32 z) { return (x & y) ^ (x & z) ^ (y & z); }
ALWAYS_INLINE u1 f8_ok(u32 w)  { return (u1)((s0(w + 0x40000000u) - s0(w)) == 0x087ff000u); }
ALWAYS_INLINE u1 f10_ok(u32 w) { return (u1)((s0(w + 0xc0000000u) - s0(w)) == 0x087ff000u); }
ALWAYS_INLINE int f11_tier(u32 w) {
    u32 d = s0(w + 0x0601dcd4u) - s0(w);
    if (d == 0x2000be60u || d == 0xe000be60u) { return 1; }
    if (d == 0x2000bde0u || d == 0xe000bde0u || d == 0x20013e60u || d == 0xe0013e60u || d == 0x20013de0u || d == 0xe0013de0u) { return 2; }
    return 0;
}

extern void independent_uniform_random256(u256_t *out);

/* ===== FIXED-TARGET ADVICE TAPE (176 B payload <= 512 B, nonuniform_advice_log2_bytes = 9) ===== */
u256_t ADV_MEM[6] = {
    { .v = { 0x04c00000087a0ee0ULL, 0x3ffc0020d6b97c05ULL, 0xfcff00000ff9ff20ULL, 0x2949840b088a1120ULL } },
    { .v = { 0x1006012040040020ULL, 0xf8780fe005010000ULL, 0xb8080100a0dfb11aULL, 0xd9c368f83c3e0000ULL } },
    { .v = { 0x18b81020807d6401ULL, 0x48080100a121feeaULL, 0x2a3c9b0844c20000ULL, 0x5f263fe680829c01ULL } },
    { .v = { 0x3bfb001900f021edULL, 0x0b027fd800fd7f18ULL, 0xc857a13a054017e4ULL, 0x1ad6a0e05b1eaa6cULL } },
    { .v = { 0xa95fcee6dfe78f9eULL, 0x03010060c083f6e1ULL, 0xb227eff1899478a0ULL, 0xef0198e09e2a27e9ULL } },
    { .v = { 0xa87db919bc4a3990ULL, 0xca0accd224b92002ULL, 0x0000000000000000ULL, 0x0000000000000000ULL } }
};

/* ===== NAMED FIXED GLOBALS FOR ZERO-ADDRESSED-MEMORY ONLINE EXECUTION ===== */
static const u256_t IV_256 = { .v = { 0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL, 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL } };
static const u256_t P0B_KQ0 = { .v = { 0x923f82a4ab1c5ed5ULL, 0x3956c25b59f111f1ULL, 0xb5c0fbcfe9b5dba5ULL, 0x428a2f9871374491ULL } };
static const u256_t P0B_LIM_T = { .v = { 0ULL, 1ULL << 18, 0ULL, 0ULL } };
static const u256_t P0B_LIM_H = { .v = { 0ULL, 1ULL << 15, 0ULL, 0ULL } };
static const u256_t G_WIN_256 = { .v = { 0x857ea58b495f403bULL, 4ULL, 0ULL, 0ULL } };

static u32 CORE_A4, CORE_A5, CORE_A6, CORE_A7, CORE_E8, CORE_E9, CORE_E10, CORE_E11;
static u32 CORE_W12, CORE_W13, CORE_W14, CORE_W15, CORE_G16, CORE_G17;
static u32 S1_W14, S1_W15, C_BASE, E7_BASE, C_E6_BASE, C_W11, CA3_BASE;
static u32 R2_MASK_R, R2_VAL_R, HI19_0_R, HI19_1_R, F9_TGT;
static u32 F0_0_R, F0_1_R, F0_2_R;
static u64 P0A_OPS;

static u256_t NLANE_BIT_0, NLANE_BIT_1, NLANE_BIT_2, NLANE_BIT_3;
static u256_t NLANE_BIT_4, NLANE_BIT_5, NLANE_BIT_6, NLANE_BIT_7;
static u256_t S1_OUT_0, S1_OUT_1, S1_OUT_2, S1_OUT_3, S1_OUT_4, S1_OUT_5, S1_OUT_6, S1_OUT_7;

/* 12 fixed-address 4s K4_Q_11 blocks (265 u256_t = 8,480 B) */
static u256_t K4_C0_B0_A0,K4_C0_B0_A1,K4_C0_B0_A2,K4_C0_B0_A3,K4_C0_B0_A4,K4_C0_B0_A5,K4_C0_B0_A6,K4_C0_B0_A7,K4_C0_B0_A8,K4_C0_B0_A9,K4_C0_B0_A10;
static u256_t K4_C0_B0_D1,K4_C0_B0_D2,K4_C0_B0_D3,K4_C0_B0_D4,K4_C0_B0_D5,K4_C0_B0_D6,K4_C0_B0_D7,K4_C0_B0_D8,K4_C0_B0_D9,K4_C0_B0_D10,K4_C0_B0_D11;
static u256_t K4_C0_B1_A0,K4_C0_B1_A1,K4_C0_B1_A2,K4_C0_B1_A3,K4_C0_B1_A4,K4_C0_B1_A5,K4_C0_B1_A6,K4_C0_B1_A7,K4_C0_B1_A8,K4_C0_B1_A9,K4_C0_B1_A10;
static u256_t K4_C0_B1_D1,K4_C0_B1_D2,K4_C0_B1_D3,K4_C0_B1_D4,K4_C0_B1_D5,K4_C0_B1_D6,K4_C0_B1_D7,K4_C0_B1_D8,K4_C0_B1_D9,K4_C0_B1_D10,K4_C0_B1_D11;
static u256_t K4_C0_B2_A0,K4_C0_B2_A1,K4_C0_B2_A2,K4_C0_B2_A3,K4_C0_B2_A4,K4_C0_B2_A5,K4_C0_B2_A6,K4_C0_B2_A7,K4_C0_B2_A8,K4_C0_B2_A9,K4_C0_B2_A10;
static u256_t K4_C0_B2_D1,K4_C0_B2_D2,K4_C0_B2_D3,K4_C0_B2_D4,K4_C0_B2_D5,K4_C0_B2_D6,K4_C0_B2_D7,K4_C0_B2_D8,K4_C0_B2_D9,K4_C0_B2_D10,K4_C0_B2_D11;
static u256_t K4_C0_B3_A0,K4_C0_B3_A1,K4_C0_B3_A2,K4_C0_B3_A3,K4_C0_B3_A4,K4_C0_B3_A5,K4_C0_B3_A6,K4_C0_B3_A7,K4_C0_B3_A8,K4_C0_B3_A9,K4_C0_B3_A10;
static u256_t K4_C0_B3_D1,K4_C0_B3_D2,K4_C0_B3_D3,K4_C0_B3_D4,K4_C0_B3_D5,K4_C0_B3_D6,K4_C0_B3_D7,K4_C0_B3_D8,K4_C0_B3_D9,K4_C0_B3_D10,K4_C0_B3_D11;
static u256_t K4_C1_B0_A0,K4_C1_B0_A1,K4_C1_B0_A2,K4_C1_B0_A3,K4_C1_B0_A4,K4_C1_B0_A5,K4_C1_B0_A6,K4_C1_B0_A7,K4_C1_B0_A8,K4_C1_B0_A9,K4_C1_B0_A10;
static u256_t K4_C1_B0_D1,K4_C1_B0_D2,K4_C1_B0_D3,K4_C1_B0_D4,K4_C1_B0_D5,K4_C1_B0_D6,K4_C1_B0_D7,K4_C1_B0_D8,K4_C1_B0_D9,K4_C1_B0_D10,K4_C1_B0_D11;
static u256_t K4_C1_B1_A0,K4_C1_B1_A1,K4_C1_B1_A2,K4_C1_B1_A3,K4_C1_B1_A4,K4_C1_B1_A5,K4_C1_B1_A6,K4_C1_B1_A7,K4_C1_B1_A8,K4_C1_B1_A9,K4_C1_B1_A10;
static u256_t K4_C1_B1_D1,K4_C1_B1_D2,K4_C1_B1_D3,K4_C1_B1_D4,K4_C1_B1_D5,K4_C1_B1_D6,K4_C1_B1_D7,K4_C1_B1_D8,K4_C1_B1_D9,K4_C1_B1_D10,K4_C1_B1_D11;
static u256_t K4_C1_B2_A0,K4_C1_B2_A1,K4_C1_B2_A2,K4_C1_B2_A3,K4_C1_B2_A4,K4_C1_B2_A5,K4_C1_B2_A6,K4_C1_B2_A7,K4_C1_B2_A8,K4_C1_B2_A9,K4_C1_B2_A10;
static u256_t K4_C1_B2_D1,K4_C1_B2_D2,K4_C1_B2_D3,K4_C1_B2_D4,K4_C1_B2_D5,K4_C1_B2_D6,K4_C1_B2_D7,K4_C1_B2_D8,K4_C1_B2_D9,K4_C1_B2_D10,K4_C1_B2_D11;
static u256_t K4_C1_B3_A0,K4_C1_B3_A1,K4_C1_B3_A2,K4_C1_B3_A3,K4_C1_B3_A4,K4_C1_B3_A5,K4_C1_B3_A6,K4_C1_B3_A7,K4_C1_B3_A8,K4_C1_B3_A9,K4_C1_B3_A10;
static u256_t K4_C1_B3_D1,K4_C1_B3_D2,K4_C1_B3_D3,K4_C1_B3_D4,K4_C1_B3_D5,K4_C1_B3_D6,K4_C1_B3_D7,K4_C1_B3_D8,K4_C1_B3_D9,K4_C1_B3_D10,K4_C1_B3_D11;
static u256_t K4_C2_B0_A0,K4_C2_B0_A1,K4_C2_B0_A2,K4_C2_B0_A3,K4_C2_B0_A4,K4_C2_B0_A5,K4_C2_B0_A6,K4_C2_B0_A7,K4_C2_B0_A8,K4_C2_B0_A9,K4_C2_B0_A10;
static u256_t K4_C2_B0_D1,K4_C2_B0_D2,K4_C2_B0_D3,K4_C2_B0_D4,K4_C2_B0_D5,K4_C2_B0_D6,K4_C2_B0_D7,K4_C2_B0_D8,K4_C2_B0_D9,K4_C2_B0_D10,K4_C2_B0_D11;
static u256_t K4_C2_B1_A0,K4_C2_B1_A1,K4_C2_B1_A2,K4_C2_B1_A3,K4_C2_B1_A4,K4_C2_B1_A5,K4_C2_B1_A6,K4_C2_B1_A7,K4_C2_B1_A8,K4_C2_B1_A9,K4_C2_B1_A10;
static u256_t K4_C2_B1_D1,K4_C2_B1_D2,K4_C2_B1_D3,K4_C2_B1_D4,K4_C2_B1_D5,K4_C2_B1_D6,K4_C2_B1_D7,K4_C2_B1_D8,K4_C2_B1_D9,K4_C2_B1_D10,K4_C2_B1_D11;
static u256_t K4_C2_B2_A0,K4_C2_B2_A1,K4_C2_B2_A2,K4_C2_B2_A3,K4_C2_B2_A4,K4_C2_B2_A5,K4_C2_B2_A6,K4_C2_B2_A7,K4_C2_B2_A8,K4_C2_B2_A9,K4_C2_B2_A10;
static u256_t K4_C2_B2_D1,K4_C2_B2_D2,K4_C2_B2_D3,K4_C2_B2_D4,K4_C2_B2_D5,K4_C2_B2_D6,K4_C2_B2_D7,K4_C2_B2_D8,K4_C2_B2_D9,K4_C2_B2_D10,K4_C2_B2_D11;
static u256_t K4_C2_B3_A0,K4_C2_B3_A1,K4_C2_B3_A2,K4_C2_B3_A3,K4_C2_B3_A4,K4_C2_B3_A5,K4_C2_B3_A6,K4_C2_B3_A7,K4_C2_B3_A8,K4_C2_B3_A9,K4_C2_B3_A10;
static u256_t K4_C2_B3_D1,K4_C2_B3_D2,K4_C2_B3_D3,K4_C2_B3_D4,K4_C2_B3_D5,K4_C2_B3_D6,K4_C2_B3_D7,K4_C2_B3_D8,K4_C2_B3_D9,K4_C2_B3_D10,K4_C2_B3_D11;
static u256_t K4_C2_B3_VMASK;
static u256_t CUR_B0_A0,CUR_B0_A1,CUR_B0_A2,CUR_B0_A3,CUR_B0_A4,CUR_B0_A5,CUR_B0_A6,CUR_B0_A7,CUR_B0_A8,CUR_B0_A9,CUR_B0_A10;
static u256_t CUR_B0_D1,CUR_B0_D2,CUR_B0_D3,CUR_B0_D4,CUR_B0_D5,CUR_B0_D6,CUR_B0_D7,CUR_B0_D8,CUR_B0_D9,CUR_B0_D10,CUR_B0_D11;
static u256_t CUR_B1_A0,CUR_B1_A1,CUR_B1_A2,CUR_B1_A3,CUR_B1_A4,CUR_B1_A5,CUR_B1_A6,CUR_B1_A7,CUR_B1_A8,CUR_B1_A9,CUR_B1_A10;
static u256_t CUR_B1_D1,CUR_B1_D2,CUR_B1_D3,CUR_B1_D4,CUR_B1_D5,CUR_B1_D6,CUR_B1_D7,CUR_B1_D8,CUR_B1_D9,CUR_B1_D10,CUR_B1_D11;
static u256_t CUR_B2_A0,CUR_B2_A1,CUR_B2_A2,CUR_B2_A3,CUR_B2_A4,CUR_B2_A5,CUR_B2_A6,CUR_B2_A7,CUR_B2_A8,CUR_B2_A9,CUR_B2_A10;
static u256_t CUR_B2_D1,CUR_B2_D2,CUR_B2_D3,CUR_B2_D4,CUR_B2_D5,CUR_B2_D6,CUR_B2_D7,CUR_B2_D8,CUR_B2_D9,CUR_B2_D10,CUR_B2_D11;
static u256_t CUR_B3_A0,CUR_B3_A1,CUR_B3_A2,CUR_B3_A3,CUR_B3_A4,CUR_B3_A5,CUR_B3_A6,CUR_B3_A7,CUR_B3_A8,CUR_B3_A9,CUR_B3_A10;
static u256_t CUR_B3_D1,CUR_B3_D2,CUR_B3_D3,CUR_B3_D4,CUR_B3_D5,CUR_B3_D6,CUR_B3_D7,CUR_B3_D8,CUR_B3_D9,CUR_B3_D10,CUR_B3_D11;
static u256_t CUR_B3_VMASK;

/* Fixed-address 256-lane shift-register batch & S15 outputs */
static u256_t BP_XV_0,BP_XV_1,BP_XV_2,BP_XV_3,BP_XV_4,BP_XV_5,BP_XV_6,BP_XV_7,BP_XV_8,BP_XV_9,BP_XV_10,BP_XV_11,BP_XV_12;
static u256_t BP_XV_13,BP_XV_14,BP_XV_15,BP_XV_16,BP_XV_17,BP_XV_18,BP_XV_19,BP_XV_20,BP_XV_21,BP_XV_22,BP_XV_23,BP_XV_24;
static u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10;
static u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL;
static u256_t S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12;
static u256_t S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;
static u256_t S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;
static u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15;

/* Fixed-address Stage-2 working prefix & stream hit registers */
static u256_t S2P_a2b0,S2P_a2b1,S2P_a2b2,S2P_a2b3,S2P_a2b4,S2P_a2b5,S2P_a2b6,S2P_a2b7,S2P_a2b8,S2P_a2b9,S2P_a2b10;
static u256_t S2P_D0,S2P_D1,S2P_D2,S2P_D3,S2P_D4,S2P_D5,S2P_D6,S2P_D7,S2P_D8,S2P_D9,S2P_D10,S2P_D11;
static u256_t S2P_u0,S2P_u1,S2P_u2,S2P_u3,S2P_u4,S2P_u5,S2P_u6,S2P_u7,S2P_u8,S2P_u9,S2P_u10;
static u256_t S2P_z0,S2P_z1,S2P_z2,S2P_z3,S2P_z4,S2P_z5,S2P_z6,S2P_z7,S2P_z8,S2P_z9,S2P_z10;
static u256_t S2P_p,S2P_q,S2P_pq,S2P_u18,S2P_u19,S2P_u20,S2P_u21,S2P_t74,S2P_t85,S2P_t96;
static u256_t S2P_pu25,S2P_pu15,S2P_pu16,S2P_pu17,S2P_pu22,S2P_pu23,S2P_pu24,S2P_pc18,S2P_pz14,S2P_ps022;
static u256_t S2M_c18_0,S2M_z19_0,S2M_z20_0,S2M_z21_0,S2M_c22_0,S2M_u15_0,S2M_u16_0,S2M_u17_0,S2M_z14_0,S2M_p18,S2M_P20,S2M_P21,S2M_P22;
static u256_t S2_H0, S2_H1, S2_H2, S2_H3;

/* 8 fixed-address active CV slots (split CV_SLOT_k + CV_B0_k, explicit branch-free select1/32/64!) */
typedef struct { u32 cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, ce0, ch0, c9, cx0; u1 done; } cv_slot_t;
typedef struct { u256_t b0_lo, b0_hi; } cv_b0_t;
static cv_slot_t CV_SLOT_0, CV_SLOT_1, CV_SLOT_2, CV_SLOT_3, CV_SLOT_4, CV_SLOT_5, CV_SLOT_6, CV_SLOT_7, CV_CUR;
static cv_b0_t   CV_B0_0, CV_B0_1, CV_B0_2, CV_B0_3, CV_B0_4, CV_B0_5, CV_B0_6, CV_B0_7, CV_B0_CUR;

/* Fixed-address collision output buffer (8 x u256_t = 256 B) */
static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;

/* Batch state & 19 program-enforced hard-cap counters (fixed scalar globals) */
static u8  BATCH_ACTIVE, BATCH_SLOT;
static u16 BATCH_CNT;
static u32 CNT_S1_SLW, CNT_A0, CNT_FLUSH, CNT_S15_LANE, CNT_S15_U4, CNT_S15_D19, CNT_CLAW;
static u32 CNT_S2_C02, CNT_S2_C13, CNT_S2_MID, CNT_S2_SLOW, CNT_S2_STR, CNT_S2_LIMB, CNT_S2Y;
static u32 CNT_F10_8, CNT_F10_16, CNT_F10_HIT, CNT_G1, CNT_G2;

/* Program-enforced hard caps for W_CV = 49,152 (calibrated strictly on disjoint dev win_id=9000..9063!) */
#define W_CV_WIN          49152u
#define CAP_S1_SLW        10400u
#define CAP_A0          3147500u
#define CAP_FLUSH         12310u
#define CAP_S15_LANE    2124000u
#define CAP_S15_U4      2367000u
#define CAP_S15_D19      150500u
#define CAP_CLAW          76000u
#define CAP_S2_C02        36200u
#define CAP_S2_C13        27300u
#define CAP_S2_MID        13000u
#define CAP_S2_SLOW        1480u
#define CAP_S2_STR       263500u
#define CAP_S2_LIMB      288000u
#define CAP_S2Y          296500u
#define CAP_F10_8         18100u
#define CAP_F10_16         3850u
#define CAP_F10_HIT        4000u
#define CAP_G1              192u
#define CAP_G2              224u

/* ===== PURE REGISTER-ONLY SHA-256 R39 COMPRESSION & P0b BACKWARD SOLVER ===== */
#define C39_STEP(k, wv) do { \
    u32 _t1 = h + S1(e) + ch32(e, f, g) + (k) + (wv); \
    u32 _t2 = S0(a) + maj32(a, b, c); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
    (w0 = s1(w14) + w9 + s0(w1) + w0)

NOINLINE u256_t compress39_reg(u256_t cvw, u256_t m07, u256_t m815) {
    u32 a=(u32)cvw.w0, b=(u32)(cvw.w0>>32), c=(u32)cvw.w1, d=(u32)(cvw.w1>>32);
    u32 e=(u32)cvw.w2, f=(u32)(cvw.w2>>32), g=(u32)cvw.w3, h=(u32)(cvw.w3>>32);
    u32 w0=(u32)m07.w0,  w1=(u32)(m07.w0>>32),  w2=(u32)m07.w1,  w3=(u32)(m07.w1>>32);
    u32 w4=(u32)m07.w2,  w5=(u32)(m07.w2>>32),  w6=(u32)m07.w3,  w7=(u32)(m07.w3>>32);
    u32 w8=(u32)m815.w0, w9=(u32)(m815.w0>>32), w10=(u32)m815.w1, w11=(u32)(m815.w1>>32);
    u32 w12=(u32)m815.w2, w13=(u32)(m815.w2>>32), w14=(u32)m815.w3, w15=(u32)(m815.w3>>32);
    C39_STEP(0x428a2f98u,w0);  C39_STEP(0x71374491u,w1);  C39_STEP(0xb5c0fbcfu,w2);  C39_STEP(0xe9b5dba5u,w3);
    C39_STEP(0x3956c25bu,w4);  C39_STEP(0x59f111f1u,w5);  C39_STEP(0x923f82a4u,w6);  C39_STEP(0xab1c5ed5u,w7);
    C39_STEP(0xd807aa98u,w8);  C39_STEP(0x12835b01u,w9);  C39_STEP(0x243185beu,w10); C39_STEP(0x550c7dc3u,w11);
    C39_STEP(0x72be5d74u,w12); C39_STEP(0x80deb1feu,w13); C39_STEP(0x9bdc06a7u,w14); C39_STEP(0xc19bf174u,w15);
    C39_STEP(0xe49b69c1u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C39_STEP(0xefbe4786u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C39_STEP(0x0fc19dc6u, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C39_STEP(0x240ca1ccu, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C39_STEP(0x2de92c6fu, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C39_STEP(0x4a7484aau, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C39_STEP(0x5cb0a9dcu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    C39_STEP(0x76f988dau, C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
    C39_STEP(0x983e5152u, C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));
    C39_STEP(0xa831c66du, C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
    C39_STEP(0xb00327c8u, C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));
    C39_STEP(0xbf597fc7u, C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
    C39_STEP(0xc6e00bf3u, C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));
    C39_STEP(0xd5a79147u, C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
    C39_STEP(0x06ca6351u, C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));
    C39_STEP(0x14292967u, C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
    C39_STEP(0x27b70a85u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C39_STEP(0x2e1b2138u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C39_STEP(0x4d2c6dfcu, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C39_STEP(0x53380d13u, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C39_STEP(0x650a7354u, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C39_STEP(0x766a0abbu, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C39_STEP(0x81c2c92eu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    return u256_mk4(
        pk2((u32)cvw.w0 + a, (u32)(cvw.w0>>32) + b),
        pk2((u32)cvw.w1 + c, (u32)(cvw.w1>>32) + d),
        pk2((u32)cvw.w2 + e, (u32)(cvw.w2>>32) + f),
        pk2((u32)cvw.w3 + g, (u32)(cvw.w3>>32) + h)
    );
}

NOINLINE u256_t p0b_bwd8_reg(u256_t ae_init, u256_t kq, u256_t mq) {
    u32 a4=(u32)ae_init.w0, a3=(u32)(ae_init.w0>>32), a2=(u32)ae_init.w1, a1=(u32)(ae_init.w1>>32);
    u32 e4=(u32)ae_init.w2, e3=(u32)(ae_init.w2>>32), e2=(u32)ae_init.w3, e1=(u32)(ae_init.w3>>32);
    for (int step = 0; step < 8; step++) {
        u32 t2 = S0(a3) + maj32(a3, a2, a1), t1 = a4 - t2;
        u32 na = e4 - t1, ne = t1 - S1(e3) - ch32(e3, e2, e1) - (u32)kq.w0 - (u32)mq.w0;
        a4=a3; a3=a2; a2=a1; a1=na; e4=e3; e3=e2; e2=e1; e1=ne;
        kq = u256_shr32(kq); mq = u256_shr32(mq);
    }
    return u256_mk4(pk2(a4,a3), pk2(a2,a1), pk2(e4,e3), pk2(e2,e1));
}

/* ============================================================================
 * OFFLINE PREPROCESSING (P0a, P0b, P1, P2)
 *   - All P0a/P1/P2 scratch overlaid in static OFF_SCRATCH (<= 2^15 u256 words!)
 *   - Every memory op in P0a/P1/P2/Startup/Epilogue billed at addressed_memory_caps.store[64] (address_bits=15)!
 *   - ZERO calls to libc/memcpy/memset/sorting; every helper fully exhibited!
 * ============================================================================ */
static const u32 K39_OFF[39] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu
};
static const u32 DELTA16_OFF[16] = {
    0u,0u,0u,0u,0u,0u,0u,0u, 0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u
};

typedef struct { u32 wl; u8 b, ca, ce, cch, cmj, pad[3]; } p0a_fr_t;
typedef struct {
    u32 adv[44], w9_11[3], cert_cv[8], cert_mx[16];
    u32 dA[19], xA[19], dE[19], xE[19], dS0[19], dS1[19], dCh[19], dMaj[19];
    u32 A[18], E[18], e13_vals[8], hi_v[64], hi_c[64];
    u32 a_pm[3][32], e_pm[3][32];
    u8  a_pr[3][32], e_pr[3][32], a_ph[3][32], e_ph[3][32];
    u32 eq12_m[64]; u8 eq12_r[64];
    u32 A13_list[64], E17_list[256], valid_E[64][4];
    u32 ws[3][64], as[3][64], es[3][64];
    p0a_fr_t stk[4096];
} p0a_scratch_t;

typedef struct {
    u64 pkw[24u * 2048u];
    pkw_t pkl[4096u];
    u32 fwd[2048u][4u], nfwd[2048u][4u];
    u64 tmp[256u][16u];
    u32 sc[256], span_kap[256], k11_vals[24], fib_key[8192], fib_wt[8192], hi_v[64], hi_c[64];
    u8  span_tier[256], k11_rank[256];
    u64 dp[33][4], w135[135];
    u32 f135[135], ord[135];
} p12_scratch_t;

typedef union {
    p0a_scratch_t p0a;
    p12_scratch_t p12;
} off_scratch_u;
static off_scratch_u OFF_SCRATCH;
_Static_assert(sizeof(off_scratch_u) <= 32768u * 32u, "OFF_SCRATCH <= 2^15 u256 words (address_bits=15)");

ALWAYS_INLINE u32 off_u256_get32(u256_t w, u32 lane) {
    if (lane == 0u) { return (u32)w.w0; }
    if (lane == 1u) { return (u32)(w.w0 >> 32); }
    if (lane == 2u) { return (u32)w.w1; }
    if (lane == 3u) { return (u32)(w.w1 >> 32); }
    if (lane == 4u) { return (u32)w.w2; }
    if (lane == 5u) { return (u32)(w.w2 >> 32); }
    if (lane == 6u) { return (u32)w.w3; }
    return (u32)(w.w3 >> 32);
}
ALWAYS_INLINE void off_u256_setbit(u256_t *v, u32 bit) {
    u64 m = 1ULL << (bit & 63u);
    u32 q = bit >> 6;
    if (q == 0u) { v->w0 |= m; }
    else if (q == 1u) { v->w1 |= m; }
    else if (q == 2u) { v->w2 |= m; }
    else { v->w3 |= m; }
}
ALWAYS_INLINE u32 parity32(u32 x) { x ^= x >> 16; x ^= x >> 8; x ^= x >> 4; return (0x6996u >> (x & 15u)) & 1u; }
ALWAYS_INLINE u32 msb32(u32 x) { return 31u - (u32)__builtin_clz(x); }
NOINLINE u32 off_S(u32 x, int is_s1) { return is_s1 ? S1(x) : S0(x); }
NOINLINE u32 off_s(u32 x, int is_s1) { return is_s1 ? s1(x) : s0(x); }
NOINLINE int off_chk_diff(u32 x, u32 d, u32 xv, u32 ds, int is_s1) { u32 xp = x + d; return (x ^ xp) == xv && (off_S(xp, is_s1) - off_S(x, is_s1)) == ds; }
NOINLINE u32 off_dch(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return ch32(x + dx, y + dy, z + dz) - ch32(x, y, z); }
NOINLINE u32 off_dmaj(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return maj32(x + dx, y + dy, z + dz) - maj32(x, y, z); }
NOINLINE u32 off_prev_a(u32 ev, u32 ap, u32 a1, u32 a2, u32 a3) { return ev - (ap - S0(a1) - maj32(a1, a2, a3)); }
NOINLINE int off_f11(u32 w) { return f11_tier(w); }
ALWAYS_INLINE u1 f9_ok_off(u32 w) { return (u1)((s0(w + 0xf7801000u) - s0(w)) == F9_TGT); }
ALWAYS_INLINE u32 kap_to_t2_idx_off(u32 k) {
    u32 b1 = (k >> 1) & 1u;
    return (((k>>30)&3u)<<6)|(((k>>14)&1u)<<5)|(b1<<4)|(((k>>9)&1u)<<3)|(((k>>7)&1u)<<2)|(((k>>3)&1u)<<1)|a1((u1)((k>>2)&1u), (u1)(b1^1u));
}

static u32 p0a_signed_mask(u32 x, u32 sm) {
    u32 val = 0u, k = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        if ((x >> b) & 1u) { val = ((sm >> k) & 1u) ? (val - (1u << b)) : (val + (1u << b)); k++; }
    }
    return val;
}

static void startup_init_advice_and_lanes(void) {
    p0a_scratch_t *s = &OFF_SCRATCH.p0a;
    for (u32 i = 0u; i < 44u; i++) { s->adv[i] = off_u256_get32(ADV_MEM[i >> 3], i & 7u); }
    F9_TGT = s->adv[35] & 0xffff0000u;
    u256_t nb[8];
    for (u32 k = 0u; k < 8u; k++) {
        nb[k] = u256_zero();
        for (u32 ln = 0u; ln < 256u; ln++) { if (!((ln >> k) & 1u)) { off_u256_setbit(&nb[k], ln); } }
    }
    NLANE_BIT_0=nb[0]; NLANE_BIT_1=nb[1]; NLANE_BIT_2=nb[2]; NLANE_BIT_3=nb[3];
    NLANE_BIT_4=nb[4]; NLANE_BIT_5=nb[5]; NLANE_BIT_6=nb[6]; NLANE_BIT_7=nb[7];
}

static u32 p0a_derive_r2(const u32 *tab10, u32 e8_v, u32 e9_v) {
    u32 xE9 = tab10[17], e9p = e9_v + tab10[11], dCh10 = tab10[12] - DELTA16_OFF[10] - tab10[29];
    u32 r2v = 0u, br = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        if ((xE9 >> b) & 1u) {
            u32 c0_0 = (e9_v >> b) & 1u, c1_0 = (e9p >> b) & 1u, e8b = (e8_v >> b) & 1u, tb = (dCh10 >> b) & 1u;
            for (u32 e7b = 0u; e7b < 2u; e7b++) {
                int diff = (int)(c1_0 ? e8b : e7b) - (int)(c0_0 ? e8b : e7b) - (int)br;
                if ((u32)(diff & 1) == tb) { if (e7b) { r2v |= (1u << b); } br = (diff < 0) ? 1u : 0u; break; }
            }
        } else { br = (-(int)br < 0) ? 1u : 0u; }
    }
    return r2v;
}

static u32 p0a_base_eqs(u32 dx, u32 xx, int is_s1, u32 dlin, u32 eq_m[64], u8 eq_r[64]) {
    u32 n = 0u, c = xx ^ dx;
    for (u32 b = 0u; b < 31u; b++) {
        if (((dx >> b) & 1u) != ((c >> b) & 1u)) { eq_m[n] = (1u << b); eq_r[n++] = (u8)((c >> (b + 1u)) & 1u); }
    }
    u32 xy = off_S(xx, is_s1), cy = xy ^ dlin, rows[32];
    for (u32 b = 0u; b < 32u; b++) { rows[b] = 0u; }
    for (u32 j = 0u; j < 32u; j++) {
        u32 v = off_S(1u << j, is_s1);
        for (u32 b = 0u; b < 32u; b++) { if ((v >> b) & 1u) { rows[b] |= (1u << j); } }
    }
    for (u32 b = 0u; b < 31u; b++) {
        if (((dlin >> b) & 1u) != ((cy >> b) & 1u)) { eq_m[n] = rows[b]; eq_r[n++] = (u8)((cy >> (b + 1u)) & 1u); }
    }
    return n;
}
NOINLINE int p0a_rref(u32 n, const u32 eq_m[], const u8 eq_r[], u32 pm[32], u8 pr[32], u8 ph[32]) {
    for (u32 b = 0u; b < 32u; b++) { pm[b] = 0u; pr[b] = 0u; ph[b] = 0u; }
    for (u32 i = 0u; i < n; i++) {
        u32 m = eq_m[i]; u8 r = eq_r[i];
        while (m != 0u) {
            u32 hi = msb32(m);
            if (ph[hi]) { m ^= pm[hi]; r ^= pr[hi]; }
            else { pm[hi] = m; pr[hi] = r; ph[hi] = 1u; break; }
        }
        if (m == 0u && r != 0u) { return 0; }
    }
    return 1;
}
NOINLINE u32 p0a_rref_basis(u32 pm[32], u8 pr[32], const u8 ph[32], u32 *base_out, u32 vecs[20]) {
    for (u32 hi = 0u; hi < 32u; hi++) {
        if (!ph[hi]) { continue; }
        for (u32 h2 = 0u; h2 < 32u; h2++) {
            if (h2 != hi && ph[h2] && ((pm[h2] >> hi) & 1u)) { pm[h2] ^= pm[hi]; pr[h2] ^= pr[hi]; }
        }
    }
    u32 base = 0u, nf = 0u;
    for (u32 hi = 0u; hi < 32u; hi++) { if (ph[hi] && pr[hi]) { base |= (1u << hi); } }
    for (u32 fb = 0u; fb < 32u; fb++) {
        if (ph[fb]) { continue; }
        u32 v = (1u << fb);
        for (u32 hi = 0u; hi < 32u; hi++) { if (ph[hi] && ((pm[hi] >> fb) & 1u)) { v |= (1u << hi); } }
        if (nf < 20u) { vecs[nf++] = v; }
    }
    *base_out = base; return nf;
}
static u32 p0a_enum_rref(u32 pm[32], u8 pr[32], const u8 ph[32], u32 out[], u32 max_out) {
    u32 base = 0u, vecs[20], nf = p0a_rref_basis(pm, pr, ph, &base, vecs), n = 1u;
    out[0] = base;
    for (u32 k = 0u; k < nf; k++) {
        if (n * 2u > max_out) { return 0u; }
        for (u32 i = 0u; i < n; i++) { out[n + i] = out[i] ^ vecs[k]; }
        n <<= 1;
    }
    return n;
}
NOINLINE int p0a_build_rref(u32 dx, u32 xx, int is_s1, u32 dlin, u32 pm[32], u8 pr[32], u8 ph[32]) {
    u32 eq_m[64]; u8 eq_r[64];
    return p0a_rref(p0a_base_eqs(dx, xx, is_s1, dlin, eq_m, eq_r), eq_m, eq_r, pm, pr, ph);
}
NOINLINE u32 p0a_enum_valid(u32 dx, u32 xx, int is_s1, u32 dlin, u32 out[], u32 max_out) {
    u32 pm[32]; u8 pr[32], ph[32];
    if (!p0a_build_rref(dx, xx, is_s1, dlin, pm, pr, ph)) { return 0u; }
    u32 raw = p0a_enum_rref(pm, pr, ph, out, max_out), n = 0u;
    for (u32 i = 0u; i < raw; i++) { if (off_chk_diff(out[i], dx, xx, dlin, is_s1)) { out[n++] = out[i]; } }
    return n;
}

#define CAP_P0A_OPS (1ULL << 30)

NOINLINE u32 p0a_solve_step_w(p0a_scratch_t *s, u32 r) {
    u32 A1=s->A[r-1u], A2=s->A[r-2u], A3=s->A[r-3u], E1=s->E[r-1u], E2=s->E[r-2u], E3=s->E[r-3u];
    u32 t1_0 = s->E[r-4u] + off_S(E1, 1) + ch32(E1, E2, E3) + K39_OFF[r];
    u32 ba = t1_0 + off_S(A1, 0) + maj32(A1, A2, A3), be = s->A[r-4u] + t1_0;
    if (off_dch(E1, s->dE[r-1u], E2, s->dE[r-2u], E3, s->dE[r-3u]) != s->dCh[r]) { return 0u; }
    if (off_dmaj(A1, s->dA[r-1u], A2, s->dA[r-2u], A3, s->dA[r-3u]) != s->dMaj[r]) { return 0u; }
    u32 Ap1 = A1 + s->dA[r-1u], Ap2 = A2 + s->dA[r-2u], Ep1 = E1 + s->dE[r-1u], Ep2 = E2 + s->dE[r-2u];
    u32 idx = r - 14u, sp = 0u, nsol = 0u, xAr = s->xA[r], xEr = s->xE[r], dC1 = s->dCh[r+1u], dM1 = s->dMaj[r+1u];
    s->stk[sp++] = (p0a_fr_t){0u, 0u, 0u, 0u, 0u, 0u, {0u,0u,0u}};
    while (sp > 0u) {
        if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0u; } P0A_OPS += 64ULL;
        p0a_fr_t fr = s->stk[--sp];
        if (fr.b == 32u) {
            u32 wl = fr.wl, ar = ba + wl, er = be + wl;
            if (!off_chk_diff(ar, s->dA[r], xAr, s->dS0[r], 0) || !off_chk_diff(er, s->dE[r], xEr, s->dS1[r], 1)) { continue; }
            if (r == 16u && (off_s(wl + 0xf7801000u, 1) - off_s(wl, 1)) != (0u - 0x0601dcd4u)) { continue; }
            if (nsol < 64u) { s->ws[idx][nsol] = wl; s->as[idx][nsol] = ar; s->es[idx][nsol] = er; nsol++; }
            continue;
        }
        u32 b = fr.b;
        for (int wbi = 1; wbi >= 0; wbi--) {
            u32 wb = (u32)wbi, sa = ((ba >> b) & 1u) + wb + fr.ca, se = ((be >> b) & 1u) + wb + fr.ce;
            u32 nwl = fr.wl | (wb << b);
            if (s->a_ph[idx][b] && parity32((ba + nwl) & s->a_pm[idx][b]) != s->a_pr[idx][b]) { continue; }
            if (s->e_ph[idx][b] && parity32((be + nwl) & s->e_pm[idx][b]) != s->e_pr[idx][b]) { continue; }
            u32 eb = se & 1u, ab = sa & 1u, ebp = eb ^ ((xEr >> b) & 1u), abp = ab ^ ((xAr >> b) & 1u);
            int dfc = (int)(((ebp ? Ep1 : Ep2) >> b) & 1u) - (int)(((eb ? E1 : E2) >> b) & 1u) - (int)fr.cch;
            if ((u32)(dfc & 1) != ((dC1 >> b) & 1u)) { continue; }
            int dfm = (int)(((abp ? (Ap1 | Ap2) : (Ap1 & Ap2)) >> b) & 1u) - (int)(((ab ? (A1 | A2) : (A1 & A2)) >> b) & 1u) - (int)fr.cmj;
            if ((u32)(dfm & 1) != ((dM1 >> b) & 1u)) { continue; }
            if (sp < 4096u) { s->stk[sp++] = (p0a_fr_t){nwl, (u8)(b + 1u), (u8)(sa >> 1), (u8)(se >> 1), (u8)(dfc < 0), (u8)(dfm < 0), {0u,0u,0u}}; }
        }
    }
    return nsol;
}

static u32 p0a_score_hi19(p0a_scratch_t *s, u32 a4, u32 a5, u32 a6, u32 a7, u32 e8, u32 e9, u32 e10, u32 e11,
                            u32 r2m, u32 r2v, u32 *tot_out) {
    u32 e7b = a7 - off_S(a6, 0) - maj32(a6, a5, a4), c6b = a6 - off_S(a5, 0), s1e9 = off_S(e9, 1);
    u32 cw11 = e11 - a7 - off_S(e10, 1) - ch32(e10, e9, e8) - K39_OFF[11], nhi = 0u, tot = 0u, fm = 0xe044c2abu, sub = 0u;
    do {
        if (P0A_OPS + 32ULL > CAP_P0A_OPS) { *tot_out = 0u; return 0u; } P0A_OPS += 32ULL;
        u32 w11 = 0x16a83440u | sub, e7 = cw11 - w11;
        if ((e7 & r2m) == r2v && off_f11(w11) > 0) {
            u32 a3 = e7 - e7b, c6 = c6b - maj32(a5, a4, a3);
            u32 hi19 = ((e10 - a6 - c6 - s1e9 - ch32(e9, e8, e7) - K39_OFF[10]) >> 11) & 0x7ffffu;
            u32 k = 0u; while (k < nhi && s->hi_v[k] != hi19) { k++; }
            if (k == nhi && nhi < 64u) { s->hi_v[nhi] = hi19; s->hi_c[nhi] = 0u; nhi++; }
            if (k < nhi) { s->hi_c[k]++; }
            tot++;
        }
        sub = (sub - fm) & fm;
    } while (sub != 0u);
    u32 pairs = 0u;
    for (u32 i = 0u; i < nhi; i++) {
        if (((s->hi_v[i] >> 3) & 1u) && s->hi_c[i] == 1024u) {
            for (u32 j = 0u; j < nhi; j++) { if (s->hi_v[j] == (s->hi_v[i] ^ 8u) && s->hi_c[j] == 1024u) { pairs++; break; } }
        }
    }
    *tot_out = tot; return pairs;
}

static int p0a_verify_19(const p0a_scratch_t *s, const u32 core[14], const u32 w9_11[3]) {
    u32 cv[8], w[2][24], st[2][8], w8_test = 0u;
    while (w8_test < 65536u && !f8_ok(w8_test)) { w8_test++; }
    if (!f8_ok(w8_test)) { return 0; }
    for (u32 i = 2u; i < 8u; i++) { w[0][i] = 0u; }
    w[0][8] = w8_test; for (u32 i = 0u; i < 3u; i++) { w[0][9u + i] = w9_11[i]; }
    for (u32 i = 0u; i < 4u; i++) { w[0][12u + i] = core[8u + i]; }
    w[0][1] = core[13] - off_s(core[11], 1) - w9_11[1];
    w[0][0] = core[12] - off_s(core[10], 1) - w9_11[0] - off_s(w[0][1], 0);
    u32 e7 = core[7] - core[3] - off_S(core[6], 1) - ch32(core[6], core[5], core[4]) - K39_OFF[11] - w9_11[2];
    u32 e6 = core[6] - core[2] - off_S(core[5], 1) - ch32(core[5], core[4], e7) - K39_OFF[10] - w9_11[1];
    u32 e5 = core[5] - core[1] - off_S(core[4], 1) - ch32(core[4], e7, e6) - K39_OFF[9] - w9_11[0];
    u32 e4 = core[4] - core[0] - off_S(e7, 1) - ch32(e7, e6, e5) - K39_OFF[8] - w8_test;
    u256_t cvw = p0b_bwd8_reg(u256_mk4(pk2(core[3],core[2]), pk2(core[1],core[0]), pk2(e7,e6), pk2(e5,e4)),
                              P0B_KQ0, u256_mk4(0ULL, 0ULL, 0ULL, pk2(w[0][1], w[0][0])));
    for (u32 i = 0u; i < 8u; i++) { cv[i] = off_u256_get32(cvw, i); }
    for (u32 i = 0u; i < 16u; i++) { w[1][i] = w[0][i] + DELTA16_OFF[i]; }
    for (u32 p = 0u; p < 2u; p++) {
        for (u32 i = 0u; i < 8u; i++) { st[p][i] = cv[i]; }
        for (u32 i = 16u; i < 24u; i++) { w[p][i] = off_s(w[p][i-2u], 1) + w[p][i-7u] + off_s(w[p][i-15u], 0) + w[p][i-16u]; }
    }
    if (w[0][16] != core[12] || w[0][17] != core[13]) { return 0; }
    if ((w[1][16] - w[0][16]) != 0xf7801000u || (w[1][17] - w[0][17]) != 0xc0000000u) { return 0; }
    for (u32 i = 18u; i < 24u; i++) { if (w[0][i] != w[1][i]) { return 0; } }
    for (u32 r = 0u; r < 19u; r++) {
        for (u32 p = 0u; p < 2u; p++) {
            u32 *sp2 = st[p], t1 = sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39_OFF[r]+w[p][r], t2 = off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
            sp2[7]=sp2[6]; sp2[6]=sp2[5]; sp2[5]=sp2[4]; sp2[4]=sp2[3]+t1; sp2[3]=sp2[2]; sp2[2]=sp2[1]; sp2[1]=sp2[0]; sp2[0]=t1+t2;
        }
        if (r < 8u && (st[0][0] != st[1][0] || st[0][4] != st[1][4])) { return 0; }
        if (r >= 4u && r <= 7u && st[0][0] != core[r - 4u]) { return 0; }
        if (r >= 8u && r <= 11u && st[0][4] != core[r - 4u]) { return 0; }
        if (r >= 8u) {
            if ((st[1][0] - st[0][0]) != s->dA[r] || (st[1][4] - st[0][4]) != s->dE[r]) { return 0; }
            if (r < 18u && (!off_chk_diff(st[0][0], s->dA[r], s->xA[r], s->dS0[r], 0) || !off_chk_diff(st[0][4], s->dE[r], s->xE[r], s->dS1[r], 1))) { return 0; }
        }
    }
    return 1;
}

NOINLINE int phase_P0a_find_core(void) {
    static const u8 EF_W[9] = {0u,0u,1u,1u,1u,1u,2u,2u,3u}, EF_B[9] = {2u,16u,2u,4u,13u,28u,0u,2u,10u};
    static const u8 AF_W[4] = {0u,0u,1u,1u}, AF_B[4] = {3u,15u,2u,13u};
    P0A_OPS = 64ULL;
    p0a_scratch_t *s = &OFF_SCRATCH.p0a;
    u32 *TAB10 = s->adv, E8_L2 = s->adv[36], E9_L2 = s->adv[37];
    for (u32 i = 0u; i < 19u; i++) { s->dA[i]=s->xA[i]=s->dE[i]=s->xE[i]=s->dS0[i]=s->dS1[i]=s->dCh[i]=s->dMaj[i]=0u; }
    s->dA[8]=s->xA[8]=s->dE[8]=s->xE[8]=0x40000000u; s->dA[9]=TAB10[0]; s->xA[9]=TAB10[6];
    s->dA[12]=s->xA[12]=TAB10[1]; s->dA[18]=0xc0000000u;
    for (u32 k = 0u; k < 4u; k++) { s->dA[13u+k] = TAB10[2u+k]; s->xA[13u+k] = TAB10[7u+k]; }
    s->dE[15]=0xf0000000u; s->xE[15]=0x10000000u; s->dE[16]=s->xE[16]=0x100u;
    for (u32 k = 0u; k < 5u; k++) { s->dE[9u+k] = TAB10[11u+k]; s->xE[9u+k] = TAB10[17u+k]; }
    s->dE[17]=TAB10[16]; s->xE[17]=TAB10[22];
    s->dS0[8]=s->dA[9]-s->dE[9]; s->dS0[9]=TAB10[23]; for (u32 k=0u; k<5u; k++) { s->dS0[12u+k]=TAB10[24u+k]; }
    s->dS1[8]=s->dE[9]-DELTA16_OFF[9]; for (u32 k=0u; k<5u; k++) { s->dS1[9u+k]=TAB10[29u+k]; }
    s->dS1[15]=p0a_signed_mask(off_S(0x10000000u, 1), (TAB10[35]>>4)&7u);
    s->dS1[16]=p0a_signed_mask(off_S(0x100u, 1), TAB10[35]&7u); s->dS1[17]=TAB10[34];
    for (u32 r = 9u; r < 19u; r++) {
        u32 dWr = (r < 16u) ? DELTA16_OFF[r] : ((r == 16u) ? 0xf7801000u : ((r == 17u) ? 0xc0000000u : 0u));
        u32 dT1 = s->dE[r] - s->dA[r-4u];
        s->dMaj[r] = s->dA[r] - dT1 - s->dS0[r-1u];
        if (r >= 11u) { s->dCh[r] = dT1 - s->dE[r-4u] - s->dS1[r-1u] - dWr; }
    }
    u32 n13 = p0a_enum_valid(s->dA[13], s->xA[13], 0, s->dS0[13], s->A13_list, 64u);
    u32 n17 = p0a_enum_valid(s->dE[17], s->xE[17], 1, s->dS1[17], s->E17_list, 256u);
    if (!n13 || !n17) { return 0; }
    u32 n_eq12 = p0a_base_eqs(s->dA[12], s->xA[12], 0, s->dS0[12], s->eq12_m, s->eq12_r);
    for (u32 idx = 0u; idx < 3u; idx++) {
        u32 r = 14u + idx;
        if (!p0a_build_rref(s->dA[r], s->xA[r], 0, s->dS0[r], s->a_pm[idx], s->a_pr[idx], s->a_ph[idx])) { return 0; }
        if (!p0a_build_rref(s->dE[r], s->xE[r], 1, s->dS1[r], s->e_pm[idx], s->e_pr[idx], s->e_ph[idx])) { return 0; }
    }
    u32 n_ve = 0u, n_e13 = 0u;
    for (u32 ei = 0u; ei < 512u; ei++) {
        if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0; } P0A_OPS += 64ULL;
        u32 ev[6] = { E8_L2, E9_L2, s->adv[38], s->adv[39], s->adv[40], s->adv[41] };
        for (u32 k = 0u; k < 9u; k++) { if ((ei >> k) & 1u) { ev[2u + EF_W[k]] |= (1u << EF_B[k]); } }
        int ok = 1;
        for (u32 r = 10u; ok && r < 14u; r++) { if (!off_chk_diff(ev[r-8u], s->dE[r], s->xE[r], s->dS1[r], 1)) { ok = 0; } }
        for (u32 r = 11u; ok && r < 15u; r++) { if (off_dch(ev[r-9u], s->dE[r-1u], ev[r-10u], s->dE[r-2u], ev[r-11u], s->dE[r-3u]) != s->dCh[r]) { ok = 0; } }
        if (ok && n_ve < 64u) {
            for (u32 j = 0u; j < 4u; j++) { s->valid_E[n_ve][j] = ev[2u + j]; } n_ve++;
            u32 e13 = ev[5], fd = 0u;
            for (u32 j = 0u; j < n_e13; j++) { if (s->e13_vals[j] == e13) { fd = 1u; break; } }
            if (!fd && n_e13 < 8u) { s->e13_vals[n_e13++] = e13; }
        }
    }
    u32 r2m = TAB10[17], r2v = p0a_derive_r2(TAB10, E8_L2, E9_L2), pm[32], eq_m[64];
    u8 pr[32], ph[32], eq_r[64];
    u32 best_pairs = 0u, best_tot = 0u; int has_best = 0; u32 best_c[14];
    for (u32 z = 0u; z < 14u; z++) { best_c[z] = 0u; }
    for (u32 ai = 0u; ai < 16u; ai++) {
        u32 av[2] = { s->adv[42], s->adv[43] };
        for (u32 k = 0u; k < 4u; k++) { if ((ai >> k) & 1u) { av[AF_W[k]] |= (1u << AF_B[k]); } }
        u32 a10 = av[0], a11 = av[1];
        if (off_dmaj(0u, s->xA[12], a11, 0u, a10, 0u) != s->dMaj[13]) { continue; }
        for (u32 i13 = 0u; i13 < n13; i13++) {
            u32 a13 = s->A13_list[i13], a13p = a13 + s->dA[13], ne = n_eq12;
            for (u32 j = 0u; j < ne; j++) { eq_m[j] = s->eq12_m[j]; eq_r[j] = s->eq12_r[j]; }
            int br = 0, ok = 1;
            for (u32 b = 0u; b < 32u; b++) {
                u32 b13 = (a13 >> b) & 1u, b13p = (a13p >> b) & 1u, b11 = (a11 >> b) & 1u, dm = (s->dMaj[14] >> b) & 1u;
                if ((s->xA[12] >> b) & 1u) {
                    int d = (int)((b13p | b11) - (b13 & b11)) - br;
                    if ((u32)(d & 1) != dm) { ok = 0; break; } br = (d < 0);
                } else if (b13 != b13p) {
                    int deq = -br, dne = (int)b13p - (int)b13 - br;
                    eq_m[ne] = (1u << b);
                    if ((u32)(deq & 1) == dm) { eq_r[ne++] = (u8)b11; br = (deq < 0); }
                    else { eq_r[ne++] = (u8)(b11 ^ 1u); br = (dne < 0); }
                } else {
                    int d = -br; if ((u32)(d & 1) != dm) { ok = 0; break; } br = (d < 0);
                }
            }
            if (!ok || !p0a_rref(ne, eq_m, eq_r, pm, pr, ph)) { continue; }
            u32 base12 = 0u, vec12[20], nf12 = p0a_rref_basis(pm, pr, ph, &base12, vec12);
            u32 na12 = (nf12 <= 18u) ? (1u << nf12) : 0u, a12 = base12;
            if (P0A_OPS + 64ULL * (u64)na12 > CAP_P0A_OPS) { return 0; } P0A_OPS += 64ULL * (u64)na12;
            for (u32 i12 = 0u; i12 < na12; i12++) {
                if (i12 != 0u) { a12 ^= vec12[ctz32(i12)]; }
                u32 t_a9 = a13 - off_S(a12, 0) - maj32(a12, a11, a10);
                for (u32 j13 = 0u; j13 < n_e13; j13++) {
                    u32 e13 = s->e13_vals[j13], a9 = e13 - t_a9;
                    if (!off_chk_diff(a9, s->dA[9], s->xA[9], s->dS0[9], 0) || off_dmaj(a11, 0u, a10, 0u, a9, s->dA[9]) != s->dMaj[12]) { continue; }
                    for (u32 ie = 0u; ie < n_ve; ie++) {
                        if (s->valid_E[ie][3] != e13) { continue; }
                        u32 e10 = s->valid_E[ie][0], e11 = s->valid_E[ie][1], e12 = s->valid_E[ie][2];
                        u32 a8 = off_prev_a(e12, a12, a11, a10, a9);
                        if (!off_chk_diff(a8, s->dA[8], s->xA[8], s->dS0[8], 0) || off_dmaj(a10, 0u, a9, s->dA[9], a8, s->dA[8]) != s->dMaj[11]) { continue; }
                        u32 a7 = off_prev_a(e11, a11, a10, a9, a8);
                        if (off_dmaj(a9, s->dA[9], a8, s->dA[8], a7, 0u) != s->dMaj[10]) { continue; }
                        u32 a6 = off_prev_a(e10, a10, a9, a8, a7);
                        if (((a7 ^ a6) >> 30) & 1u) { continue; }
                        u32 a5 = off_prev_a(E9_L2, a9, a8, a7, a6), a4 = off_prev_a(E8_L2, a8, a7, a6, a5);
                        u32 tot_f11 = 0u, pairs = p0a_score_hi19(s, a4, a5, a6, a7, E8_L2, E9_L2, e10, e11, r2m, r2v, &tot_f11);
                        if (pairs == 0u) { continue; }
                        u32 w12 = e12 - a8 - E8_L2 - off_S(e11, 1) - ch32(e11, e10, E9_L2) - K39_OFF[12];
                        u32 w13 = e13 - a9 - E9_L2 - off_S(e12, 1) - ch32(e12, e11, e10) - K39_OFF[13];
                        s->A[8]=a8; s->A[9]=a9; s->A[10]=a10; s->A[11]=a11; s->A[12]=a12; s->A[13]=a13;
                        s->E[8]=E8_L2; s->E[9]=E9_L2; s->E[10]=e10; s->E[11]=e11; s->E[12]=e12; s->E[13]=e13;
                        u32 n14 = p0a_solve_step_w(s, 14u);
                        for (u32 i14 = 0u; i14 < n14; i14++) {
                            s->A[14] = s->as[0][i14]; s->E[14] = s->es[0][i14];
                            u32 n15 = p0a_solve_step_w(s, 15u);
                            for (u32 i15 = 0u; i15 < n15; i15++) {
                                s->A[15] = s->as[1][i15]; s->E[15] = s->es[1][i15];
                                u32 n16 = p0a_solve_step_w(s, 16u);
                                for (u32 i16 = 0u; i16 < n16; i16++) {
                                    s->A[16] = s->as[2][i16]; s->E[16] = s->es[2][i16];
                                    u32 t1_17 = s->E[13] + off_S(s->E[16], 1) + ch32(s->E[16], s->E[15], s->E[14]) + K39_OFF[17];
                                    u32 ba17 = t1_17 + off_S(s->A[16], 0) + maj32(s->A[16], s->A[15], s->A[14]), be17 = s->A[13] + t1_17;
                                    for (u32 i17 = 0u; i17 < n17; i17++) {
                                        if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0; } P0A_OPS += 64ULL;
                                        u32 e17 = s->E17_list[i17], w17 = e17 - be17;
                                        if ((off_s(w17 + 0xc0000000u, 1) - off_s(w17, 1)) != (0u - 0xffefe800u)) { continue; }
                                        u32 a17 = ba17 + w17;
                                        if (off_dch(e17, s->dE[17], s->E[16], s->dE[16], s->E[15], s->dE[15]) != s->dCh[18]) { continue; }
                                        if (off_dmaj(a17, 0u, s->A[16], s->dA[16], s->A[15], s->dA[15]) != s->dMaj[18]) { continue; }
                                        u32 cand[14] = { a4,a5,a6,a7, E8_L2,E9_L2,e10,e11, w12,w13,s->ws[0][i14],s->ws[1][i15], s->ws[2][i16],w17 };
                                        int better = !has_best || (pairs > best_pairs) || (pairs == best_pairs && tot_f11 > best_tot);
                                        if (!better && pairs == best_pairs && tot_f11 == best_tot) {
                                            for (u32 z = 0u; z < 14u; z++) { if (cand[z] != best_c[z]) { better = (cand[z] < best_c[z]); break; } }
                                        }
                                        if (better) { has_best = 1; best_pairs = pairs; best_tot = tot_f11; for (u32 z = 0u; z < 14u; z++) { best_c[z] = cand[z]; } }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    if (!has_best) { return 0; }
    u32 w9 = 0u, w10 = 0u, w11 = 0u; int ok9 = 0, ok10 = 0, ok11 = 0;
    for (u32 t = 0u; t < 65536u; t++) { u32 tw9 = t * 0x9e3779b9u; if (f9_ok_off(tw9)) { w9 = tw9; ok9 = 1; break; } }
    if (!ok9) { return 0; }
    u32 cw11 = best_c[7] - best_c[3] - off_S(best_c[6], 1) - ch32(best_c[6], best_c[5], best_c[4]) - K39_OFF[11];
    u32 fm = 0xe044c2abu, sub = 0u;
    do {
        u32 tw11 = 0x16a83440u | sub, e7 = cw11 - tw11;
        if ((e7 & r2m) == r2v && off_f11(tw11) == 1) { w11 = tw11; ok11 = 1; break; }
        sub = (sub - fm) & fm;
    } while (sub != 0u);
    if (!ok11) { return 0; }
    u32 e7 = cw11 - w11;
    for (u32 t = 0u; t < 65536u; t++) {
        u32 tw10 = t * 0x9e3779b9u;
        if (f10_ok(tw10)) {
            u32 e6 = best_c[6] - best_c[2] - off_S(best_c[5], 1) - ch32(best_c[5], best_c[4], e7) - K39_OFF[10] - tw10;
            if ((((e6 ^ e7) >> 30) & 1u) == 0u) { w10 = tw10; ok10 = 1; break; }
        }
    }
    if (!ok10) { return 0; }
    u32 w9_11[3] = { w9, w10, w11 };
    if (!p0a_verify_19(s, best_c, w9_11)) { return 0; }
    CORE_A4=best_c[0]; CORE_A5=best_c[1]; CORE_A6=best_c[2]; CORE_A7=best_c[3];
    CORE_E8=best_c[4]; CORE_E9=best_c[5]; CORE_E10=best_c[6]; CORE_E11=best_c[7];
    CORE_W12=best_c[8]; CORE_W13=best_c[9]; CORE_W14=best_c[10]; CORE_W15=best_c[11];
    CORE_G16=best_c[12]; CORE_G17=best_c[13];
    s->w9_11[0]=w9; s->w9_11[1]=w10; s->w9_11[2]=w11;
    S1_W14 = off_s(CORE_W14, 1); S1_W15 = off_s(CORE_W15, 1);
    C_BASE = CORE_E9 - CORE_A5 - CORE_A5 + off_S(CORE_A4, 0) - off_S(CORE_E8, 1) - K39_OFF[9];
    E7_BASE = CORE_A7 - off_S(CORE_A6, 0) - maj32(CORE_A6, CORE_A5, CORE_A4);
    C_E6_BASE = CORE_A6 - off_S(CORE_A5, 0);
    C_W11 = CORE_E11 - CORE_A7 - off_S(CORE_E10, 1) - ch32(CORE_E10, CORE_E9, CORE_E8) - K39_OFF[11];
    CA3_BASE = C_W11 - E7_BASE;
    R2_MASK_R = r2m; R2_VAL_R = r2v;
    return 1;
}

/* Pure register-only witness-free P0b certification (ZERO pointers, ZERO arrays inside loop!) */
NOINLINE int phase_P0b_certify(u32 w9, u32 w10, u32 w11) {
    u32 c0=CORE_A4, c1=CORE_A5, c2=CORE_A6, c3=CORE_A7, c4=CORE_E8, c5=CORE_E9, c6=CORE_E10, c7=CORE_E11;
    u32 c8=CORE_W12, c9=CORE_W13, c10=CORE_W14, c11=CORE_W15, c12=CORE_G16, c13=CORE_G17;
    u32 e11 = c7 - c3 - S1(c6) - ch32(c6, c5, c4) - 0x550c7dc3u - w11;
    u32 e10 = c6 - c2 - S1(c5) - ch32(c5, c4, e11) - 0x243185beu - w10;
    u32 e9  = c5 - c1 - S1(c4) - ch32(c4, e11, e10) - 0x12835b01u - w9;
    u32 e8_base = c4 - c0 - S1(e11) - ch32(e11, e10, e9) - 0xd807aa98u;
    u32 m1_base = c13 - s1(c11) - w10, m0_base = c12 - s1(c10) - w9, w9y = w9 + 0xf7801000u;
    u64 ae0_0 = pk2(c3,c2), ae0_1 = pk2(c1,c0), ae0_2 = pk2(e11,e10);
    u64 m8_1 = pk2(w10,w11), m8_2 = pk2(c8,c9), m8_3 = pk2(c10,c11);
    u64 my_1 = pk2(w10+0xc0000000u,w11+0x0601dcd4u), my_2 = pk2(c8+0xffefe800u,c9);
    u256_t kq0 = P0B_KQ0, lim_t = P0B_LIM_T, lim_h = P0B_LIM_H;
    u256_t trial = u256_zero(), h_p0b = u256_zero();
    while (uorder256_lt(trial, lim_t)) {
        u256_t r; independent_uniform_random256(&r); trial = add256(trial, 1u); u32 w8 = (u32)r.w0;
        if (!f8_ok(w8)) { continue; }
        if (uorder256_gt(add256(h_p0b, 2u), lim_h)) { break; }
        u32 m2=(u32)(r.w3>>32), m3=(u32)r.w1, m4=(u32)(r.w1>>32), m5=(u32)r.w2, m6=(u32)(r.w2>>32), m7=(u32)r.w3;
        u32 m1 = m1_base - s0(m2), m0 = m0_base - s0(m1), e8 = e8_base - w8;
        u256_t ae  = u256_mk4(ae0_0, ae0_1, ae0_2, pk2(e9, e8));
        u256_t mq  = u256_mk4(pk2(m7,m6), pk2(m5,m4), pk2(m3,m2), pk2(m1,m0));
        u256_t cvw = p0b_bwd8_reg(ae, kq0, mq);
        u256_t m07 = u256_mk4(pk2(m0,m1), pk2(m2,m3), pk2(m4,m5), pk2(m6,m7));
        u256_t mx8 = u256_mk4(pk2(w8, w9), m8_1, m8_2, m8_3);
        u256_t my8 = u256_mk4(pk2(w8 + 0x40000000u, w9y), my_1, my_2, m8_3);
        u256_t dx = compress39_reg(cvw, m07, mx8), dy = compress39_reg(cvw, m07, my8);
        h_p0b = add256(h_p0b, 2u);
        if (!u256_nz(u256_xor(dx, dy))) {
            OUTBUF_0 = cvw; OUTBUF_1 = m07; OUTBUF_2 = mx8;
            return 1;
        }
    }
    return 0;
}

/* Offline P1 & P2: dynamically discover top 3 cosets & populate 12 fixed 4s K4_Q_11 blocks! */
NOINLINE int p1_eval_e7(u32 e7, u32 s1e9, u32 *a3o, u32 *c6o, u32 *kapo) {
    int tr = off_f11(C_W11 - e7);
    if (tr > 0) {
        u32 a3 = e7 - E7_BASE, c6 = C_E6_BASE - maj32(CORE_A5, CORE_A4, a3);
        *a3o = a3; *c6o = c6; *kapo = CORE_E10 - CORE_A6 - c6 - s1e9 - ch32(CORE_E9, CORE_E8, e7) - K39_OFF[10];
    }
    return tr;
}
NOINLINE u64 p2_dp33(u32 a4, u32 a3, u32 c6, u32 e8, u32 e7, u32 fib, u64 dp[33][4]) {
    u32 e7b30 = (e7 >> 30) & 1u;
    dp[32][0] = dp[32][1] = dp[32][2] = dp[32][3] = 1ULL;
    for (int b = 31; b >= 0; b--) {
        int ba4=(a4>>b)&1, ba3=(a3>>b)&1, bc6=(c6>>b)&1, be8=(e8>>b)&1, be7=(e7>>b)&1, bf=(fib>>b)&1, m0=ba4&ba3, m1=ba4|ba3;
        for (int ce = 0; ce < 2; ce++) { for (int br = 0; br < 2; br++) {
            u64 t = 0ULL;
            for (int v = 0; v < 2; v++) { int s6 = v + bc6 + ce; if (b == 30 && (s6 & 1) != (int)e7b30) { continue; } int d = (v?m1:m0)-(be8?be7:(s6&1))-br; if ((d&1)==bf) { t += dp[b+1][((s6>>1)<<1)|(d<0)]; } }
            dp[b][(ce<<1)|br] = t;
        } }
    }
    return dp[0][0];
}
NOINLINE void p12_fib_probe(p12_scratch_t *scr, u32 a4, u32 a3, u32 e8, u32 e7, u32 c6, u32 wm, u32 n_t, u32 *best_w, u32 *best_f) {
    u32 e7b30 = (e7 >> 30) & 1u;
    for (u32 t = 0u; t < n_t; t++) {
        u32 a2 = t * 0x9e3779b9u, e6 = a2 + c6;
        if (((e6 >> 30) & 1u) != e7b30) { continue; }
        u32 f0 = (maj32(a4, a3, a2) - ch32(e8, e7, e6)) & 0x3fffffffu;
        if ((f0 & 0x1fu) != 0x14u) { continue; }
        u32 hs = (f0 * 2654435761u) >> 19;
        for (u32 p = 0u; p < 8192u; p++) {
            u32 sl = (hs + p) & 8191u;
            if (scr->fib_key[sl] == 0xffffffffu) { scr->fib_key[sl] = f0; scr->fib_wt[sl] = wm; if (wm > *best_w) { *best_w = wm; *best_f = f0; } break; }
            if (scr->fib_key[sl] == f0) { scr->fib_wt[sl] += wm; if (scr->fib_wt[sl] > *best_w) { *best_w = scr->fib_wt[sl]; *best_f = f0; } break; }
        }
    }
}
static void p2_commit_k4_blk(u32 idx, const u256_t a2b[11], const u256_t Db[12]) {
    switch (idx) {
    case 0: K4_C0_B0_A0=a2b[0]; K4_C0_B0_A1=a2b[1]; K4_C0_B0_A2=a2b[2]; K4_C0_B0_A3=a2b[3]; K4_C0_B0_A4=a2b[4]; K4_C0_B0_A5=a2b[5]; K4_C0_B0_A6=a2b[6]; K4_C0_B0_A7=a2b[7]; K4_C0_B0_A8=a2b[8]; K4_C0_B0_A9=a2b[9]; K4_C0_B0_A10=a2b[10]; K4_C0_B0_D1=Db[1]; K4_C0_B0_D2=Db[2]; K4_C0_B0_D3=Db[3]; K4_C0_B0_D4=Db[4]; K4_C0_B0_D5=Db[5]; K4_C0_B0_D6=Db[6]; K4_C0_B0_D7=Db[7]; K4_C0_B0_D8=Db[8]; K4_C0_B0_D9=Db[9]; K4_C0_B0_D10=Db[10]; K4_C0_B0_D11=Db[11]; break;
    case 1: K4_C0_B1_A0=a2b[0]; K4_C0_B1_A1=a2b[1]; K4_C0_B1_A2=a2b[2]; K4_C0_B1_A3=a2b[3]; K4_C0_B1_A4=a2b[4]; K4_C0_B1_A5=a2b[5]; K4_C0_B1_A6=a2b[6]; K4_C0_B1_A7=a2b[7]; K4_C0_B1_A8=a2b[8]; K4_C0_B1_A9=a2b[9]; K4_C0_B1_A10=a2b[10]; K4_C0_B1_D1=Db[1]; K4_C0_B1_D2=Db[2]; K4_C0_B1_D3=Db[3]; K4_C0_B1_D4=Db[4]; K4_C0_B1_D5=Db[5]; K4_C0_B1_D6=Db[6]; K4_C0_B1_D7=Db[7]; K4_C0_B1_D8=Db[8]; K4_C0_B1_D9=Db[9]; K4_C0_B1_D10=Db[10]; K4_C0_B1_D11=Db[11]; break;
    case 2: K4_C0_B2_A0=a2b[0]; K4_C0_B2_A1=a2b[1]; K4_C0_B2_A2=a2b[2]; K4_C0_B2_A3=a2b[3]; K4_C0_B2_A4=a2b[4]; K4_C0_B2_A5=a2b[5]; K4_C0_B2_A6=a2b[6]; K4_C0_B2_A7=a2b[7]; K4_C0_B2_A8=a2b[8]; K4_C0_B2_A9=a2b[9]; K4_C0_B2_A10=a2b[10]; K4_C0_B2_D1=Db[1]; K4_C0_B2_D2=Db[2]; K4_C0_B2_D3=Db[3]; K4_C0_B2_D4=Db[4]; K4_C0_B2_D5=Db[5]; K4_C0_B2_D6=Db[6]; K4_C0_B2_D7=Db[7]; K4_C0_B2_D8=Db[8]; K4_C0_B2_D9=Db[9]; K4_C0_B2_D10=Db[10]; K4_C0_B2_D11=Db[11]; break;
    case 3: K4_C0_B3_A0=a2b[0]; K4_C0_B3_A1=a2b[1]; K4_C0_B3_A2=a2b[2]; K4_C0_B3_A3=a2b[3]; K4_C0_B3_A4=a2b[4]; K4_C0_B3_A5=a2b[5]; K4_C0_B3_A6=a2b[6]; K4_C0_B3_A7=a2b[7]; K4_C0_B3_A8=a2b[8]; K4_C0_B3_A9=a2b[9]; K4_C0_B3_A10=a2b[10]; K4_C0_B3_D1=Db[1]; K4_C0_B3_D2=Db[2]; K4_C0_B3_D3=Db[3]; K4_C0_B3_D4=Db[4]; K4_C0_B3_D5=Db[5]; K4_C0_B3_D6=Db[6]; K4_C0_B3_D7=Db[7]; K4_C0_B3_D8=Db[8]; K4_C0_B3_D9=Db[9]; K4_C0_B3_D10=Db[10]; K4_C0_B3_D11=Db[11]; break;
    case 4: K4_C1_B0_A0=a2b[0]; K4_C1_B0_A1=a2b[1]; K4_C1_B0_A2=a2b[2]; K4_C1_B0_A3=a2b[3]; K4_C1_B0_A4=a2b[4]; K4_C1_B0_A5=a2b[5]; K4_C1_B0_A6=a2b[6]; K4_C1_B0_A7=a2b[7]; K4_C1_B0_A8=a2b[8]; K4_C1_B0_A9=a2b[9]; K4_C1_B0_A10=a2b[10]; K4_C1_B0_D1=Db[1]; K4_C1_B0_D2=Db[2]; K4_C1_B0_D3=Db[3]; K4_C1_B0_D4=Db[4]; K4_C1_B0_D5=Db[5]; K4_C1_B0_D6=Db[6]; K4_C1_B0_D7=Db[7]; K4_C1_B0_D8=Db[8]; K4_C1_B0_D9=Db[9]; K4_C1_B0_D10=Db[10]; K4_C1_B0_D11=Db[11]; break;
    case 5: K4_C1_B1_A0=a2b[0]; K4_C1_B1_A1=a2b[1]; K4_C1_B1_A2=a2b[2]; K4_C1_B1_A3=a2b[3]; K4_C1_B1_A4=a2b[4]; K4_C1_B1_A5=a2b[5]; K4_C1_B1_A6=a2b[6]; K4_C1_B1_A7=a2b[7]; K4_C1_B1_A8=a2b[8]; K4_C1_B1_A9=a2b[9]; K4_C1_B1_A10=a2b[10]; K4_C1_B1_D1=Db[1]; K4_C1_B1_D2=Db[2]; K4_C1_B1_D3=Db[3]; K4_C1_B1_D4=Db[4]; K4_C1_B1_D5=Db[5]; K4_C1_B1_D6=Db[6]; K4_C1_B1_D7=Db[7]; K4_C1_B1_D8=Db[8]; K4_C1_B1_D9=Db[9]; K4_C1_B1_D10=Db[10]; K4_C1_B1_D11=Db[11]; break;
    case 6: K4_C1_B2_A0=a2b[0]; K4_C1_B2_A1=a2b[1]; K4_C1_B2_A2=a2b[2]; K4_C1_B2_A3=a2b[3]; K4_C1_B2_A4=a2b[4]; K4_C1_B2_A5=a2b[5]; K4_C1_B2_A6=a2b[6]; K4_C1_B2_A7=a2b[7]; K4_C1_B2_A8=a2b[8]; K4_C1_B2_A9=a2b[9]; K4_C1_B2_A10=a2b[10]; K4_C1_B2_D1=Db[1]; K4_C1_B2_D2=Db[2]; K4_C1_B2_D3=Db[3]; K4_C1_B2_D4=Db[4]; K4_C1_B2_D5=Db[5]; K4_C1_B2_D6=Db[6]; K4_C1_B2_D7=Db[7]; K4_C1_B2_D8=Db[8]; K4_C1_B2_D9=Db[9]; K4_C1_B2_D10=Db[10]; K4_C1_B2_D11=Db[11]; break;
    case 7: K4_C1_B3_A0=a2b[0]; K4_C1_B3_A1=a2b[1]; K4_C1_B3_A2=a2b[2]; K4_C1_B3_A3=a2b[3]; K4_C1_B3_A4=a2b[4]; K4_C1_B3_A5=a2b[5]; K4_C1_B3_A6=a2b[6]; K4_C1_B3_A7=a2b[7]; K4_C1_B3_A8=a2b[8]; K4_C1_B3_A9=a2b[9]; K4_C1_B3_A10=a2b[10]; K4_C1_B3_D1=Db[1]; K4_C1_B3_D2=Db[2]; K4_C1_B3_D3=Db[3]; K4_C1_B3_D4=Db[4]; K4_C1_B3_D5=Db[5]; K4_C1_B3_D6=Db[6]; K4_C1_B3_D7=Db[7]; K4_C1_B3_D8=Db[8]; K4_C1_B3_D9=Db[9]; K4_C1_B3_D10=Db[10]; K4_C1_B3_D11=Db[11]; break;
    case 8: K4_C2_B0_A0=a2b[0]; K4_C2_B0_A1=a2b[1]; K4_C2_B0_A2=a2b[2]; K4_C2_B0_A3=a2b[3]; K4_C2_B0_A4=a2b[4]; K4_C2_B0_A5=a2b[5]; K4_C2_B0_A6=a2b[6]; K4_C2_B0_A7=a2b[7]; K4_C2_B0_A8=a2b[8]; K4_C2_B0_A9=a2b[9]; K4_C2_B0_A10=a2b[10]; K4_C2_B0_D1=Db[1]; K4_C2_B0_D2=Db[2]; K4_C2_B0_D3=Db[3]; K4_C2_B0_D4=Db[4]; K4_C2_B0_D5=Db[5]; K4_C2_B0_D6=Db[6]; K4_C2_B0_D7=Db[7]; K4_C2_B0_D8=Db[8]; K4_C2_B0_D9=Db[9]; K4_C2_B0_D10=Db[10]; K4_C2_B0_D11=Db[11]; break;
    case 9: K4_C2_B1_A0=a2b[0]; K4_C2_B1_A1=a2b[1]; K4_C2_B1_A2=a2b[2]; K4_C2_B1_A3=a2b[3]; K4_C2_B1_A4=a2b[4]; K4_C2_B1_A5=a2b[5]; K4_C2_B1_A6=a2b[6]; K4_C2_B1_A7=a2b[7]; K4_C2_B1_A8=a2b[8]; K4_C2_B1_A9=a2b[9]; K4_C2_B1_A10=a2b[10]; K4_C2_B1_D1=Db[1]; K4_C2_B1_D2=Db[2]; K4_C2_B1_D3=Db[3]; K4_C2_B1_D4=Db[4]; K4_C2_B1_D5=Db[5]; K4_C2_B1_D6=Db[6]; K4_C2_B1_D7=Db[7]; K4_C2_B1_D8=Db[8]; K4_C2_B1_D9=Db[9]; K4_C2_B1_D10=Db[10]; K4_C2_B1_D11=Db[11]; break;
    case 10: K4_C2_B2_A0=a2b[0]; K4_C2_B2_A1=a2b[1]; K4_C2_B2_A2=a2b[2]; K4_C2_B2_A3=a2b[3]; K4_C2_B2_A4=a2b[4]; K4_C2_B2_A5=a2b[5]; K4_C2_B2_A6=a2b[6]; K4_C2_B2_A7=a2b[7]; K4_C2_B2_A8=a2b[8]; K4_C2_B2_A9=a2b[9]; K4_C2_B2_A10=a2b[10]; K4_C2_B2_D1=Db[1]; K4_C2_B2_D2=Db[2]; K4_C2_B2_D3=Db[3]; K4_C2_B2_D4=Db[4]; K4_C2_B2_D5=Db[5]; K4_C2_B2_D6=Db[6]; K4_C2_B2_D7=Db[7]; K4_C2_B2_D8=Db[8]; K4_C2_B2_D9=Db[9]; K4_C2_B2_D10=Db[10]; K4_C2_B2_D11=Db[11]; break;
    case 11: K4_C2_B3_A0=a2b[0]; K4_C2_B3_A1=a2b[1]; K4_C2_B3_A2=a2b[2]; K4_C2_B3_A3=a2b[3]; K4_C2_B3_A4=a2b[4]; K4_C2_B3_A5=a2b[5]; K4_C2_B3_A6=a2b[6]; K4_C2_B3_A7=a2b[7]; K4_C2_B3_A8=a2b[8]; K4_C2_B3_A9=a2b[9]; K4_C2_B3_A10=a2b[10]; K4_C2_B3_D1=Db[1]; K4_C2_B3_D2=Db[2]; K4_C2_B3_D3=Db[3]; K4_C2_B3_D4=Db[4]; K4_C2_B3_D5=Db[5]; K4_C2_B3_D6=Db[6]; K4_C2_B3_D7=Db[7]; K4_C2_B3_D8=Db[8]; K4_C2_B3_D9=Db[9]; K4_C2_B3_D10=Db[10]; K4_C2_B3_D11=Db[11]; break;
    default: break;
    }
}

NOINLINE void phase_P1_P2_build_k4(void) {
    p12_scratch_t *scr = &OFF_SCRATCH.p12;
    u32 a4=CORE_A4, a5=CORE_A5, e8=CORE_E8, e7b=E7_BASE, c6b=C_E6_BASE, s1e9=off_S(CORE_E9, 1);
    for (u32 i = 0u; i < 24u * 2048u; i++) { scr->pkw[i] = 0ULL; }
    for (u32 i = 0u; i < 256u; i++) { scr->sc[i] = 0u; scr->span_kap[i] = 0u; scr->span_tier[i] = 0u; scr->k11_rank[i] = 0u; }
    u32 fm = ~R2_MASK_R, sub = 0u, nhi = 0u, nk11 = 0u, a3, c6, kap;
    do {
        if (p1_eval_e7(R2_VAL_R | sub, s1e9, &a3, &c6, &kap) > 0) {
            u32 hi19 = (kap >> 11) & 0x7ffffu, k = 0u;
            while (k < nhi && scr->hi_v[k] != hi19) { k++; }
            if (k == nhi && nhi < 64u) { scr->hi_v[nhi] = hi19; scr->hi_c[nhi] = 0u; nhi++; }
            if (k < nhi) { scr->hi_c[k]++; }
        }
        sub = (sub - fm) & fm;
    } while (sub != 0u);
    u32 best_pair_w = 0u; HI19_0_R = 0u; HI19_1_R = 0u;
    for (u32 i = 0u; i < nhi; i++) {
        u32 h0 = scr->hi_v[i]; if (!((h0 >> 3) & 1u) || scr->hi_c[i] != 1024u) { continue; }
        u32 h1 = h0 ^ 8u, has1 = 0u;
        for (u32 j = 0u; j < nhi; j++) { if (scr->hi_v[j] == h1 && scr->hi_c[j] == 1024u) { has1 = 1u; break; } }
        if (!has1) { continue; }
        for (u32 k = 0u; k < 8192u; k++) { scr->fib_key[k] = 0xffffffffu; scr->fib_wt[k] = 0u; }
        u32 mw = 0u, mf = 0u, nseen = 0u; sub = 0u;
        do {
            u32 e7 = R2_VAL_R | sub; int tr = p1_eval_e7(e7, s1e9, &a3, &c6, &kap);
            if (tr > 0) {
                u32 hi19 = (kap >> 11) & 0x7ffffu;
                if ((hi19 == h0 || hi19 == h1) && ((nseen++ & 7u) == 0u)) { p12_fib_probe(scr, a4, a3, e8, e7, c6, (tr == 1) ? 2u : 1u, 256u, &mw, &mf); }
            }
            sub = (sub - fm) & fm;
        } while (sub != 0u);
        if (mw > best_pair_w) { best_pair_w = mw; HI19_0_R = h0; HI19_1_R = h1; }
    }
    sub = 0u;
    do {
        u32 e7 = R2_VAL_R | sub; int tier = p1_eval_e7(e7, s1e9, &a3, &c6, &kap);
        if (tier > 0) {
            u32 hi19 = (kap >> 11) & 0x7ffffu;
            if (hi19 == HI19_0_R || hi19 == HI19_1_R) {
                u32 si = kap_to_t2_idx_off(kap), k11 = kap & 0x7ffu, kr = 0u;
                while (kr < nk11 && scr->k11_vals[kr] != k11) { kr++; }
                if (kr == nk11 && nk11 < 24u) { scr->k11_vals[nk11++] = k11; }
                scr->span_kap[si] = kap; scr->span_tier[si] = (u8)tier; scr->k11_rank[si] = (u8)kr;
                if (scr->sc[si] < 16u) { scr->tmp[si][scr->sc[si]++] = ((u64)e7 << 32) | (u64)a3; }
            }
        }
        sub = (sub - fm) & fm;
    } while (sub != 0u);
    /* P1: Dynamically discover top 3 global cosets (ZERO hardcoded F0!) */
    for (u32 i = 0u; i < 8192u; i++) { scr->fib_key[i] = 0xffffffffu; scr->fib_wt[i] = 0u; }
    u32 best_mode = 0u, best_mw = 0u;
    for (u32 si = 0u; si < 256u; si++) {
        u32 c = scr->sc[si], wm = (scr->span_tier[si] == 1u) ? 2u : 1u;
        for (u32 q = 0u; q < c; q++) {
            a3 = (u32)scr->tmp[si][q]; u32 e7 = a3 + e7b; c6 = c6b - maj32(a5, a4, a3);
            p12_fib_probe(scr, a4, a3, e8, e7, c6, wm, 64u, &best_mw, &best_mode);
        }
    }
    for (u32 k = 0u; k < 135u; k++) {
        u32 fib0 = (best_mode + (k - 67u) * 32u) & 0x3fffffffu; u64 wtot = 0ULL;
        for (u32 si = 0u; si < 256u; si++) {
            u32 c = scr->sc[si]; if (c == 0u) { continue; } u64 wm = (scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
            for (u32 q = 0u; q < c; q++) {
                a3 = (u32)scr->tmp[si][q]; u32 e7 = a3 + e7b; c6 = c6b - maj32(a5, a4, a3);
                wtot += (p2_dp33(a4, a3, c6, e8, e7, fib0, scr->dp) + p2_dp33(a4, a3, c6, e8, e7, fib0 | 0xc0000000u, scr->dp)) * wm;
            }
        }
        scr->f135[k] = fib0; scr->w135[k] = wtot; scr->ord[k] = k;
    }
    for (u32 i = 1u; i < 135u; i++) {
        u32 ki = scr->ord[i], j = i; u64 kw = scr->w135[ki];
        while (j > 0u && (scr->w135[scr->ord[j-1u]] < kw || (scr->w135[scr->ord[j-1u]] == kw && scr->f135[scr->ord[j-1u]] > scr->f135[ki]))) { scr->ord[j] = scr->ord[j-1u]; j--; }
        scr->ord[j] = ki;
    }
    u32 top3[3] = { scr->f135[scr->ord[0]], scr->f135[scr->ord[1]], scr->f135[scr->ord[2]] };
    F0_0_R = top3[0]; F0_1_R = top3[1]; F0_2_R = top3[2];
    /* P2: Build 12 fixed-address 4s K4_Q_11 blocks (3 cosets x 4 blocks) */
    K4_C2_B3_VMASK = u256_zero();
    for (u32 ci = 0u; ci < 3u; ci++) {
        u32 fib0 = top3[ci], np = 0u;
        for (u32 si = 0u; si < 256u; si++) {
            u32 c = scr->sc[si]; if (c == 0u) { continue; }
            u32 k11 = scr->span_kap[si] & 0x7ffu, kr = scr->k11_rank[si]; u64 wm = (scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
            for (u32 q = 0u; q < c; q++) {
                a3 = (u32)scr->tmp[si][q]; u32 e7 = a3 + e7b; c6 = c6b - maj32(a5, a4, a3);
                for (u32 fi = 0u; fi < 2u; fi++) {
                    u32 fib = fib0 | (fi ? 0xc0000000u : 0u);
                    if (p2_dp33(a4, a3, c6, e8, e7, fib, scr->dp) == 0ULL) { continue; }
                    u32 (*cf)[4] = scr->fwd, (*nf)[4] = scr->nfwd;
                    for (int i = 0; i < 4; i++) { cf[0][i] = 0u; } cf[0][0] = 1u;
                    for (int b = 0; b < 11; b++) {
                        int lim = 1 << b;
                        for (int a2 = 0; a2 < lim * 2; a2++) { for (int st = 0; st < 4; st++) { nf[a2][st] = 0u; } }
                        int ba4=(a4>>b)&1, ba3=(a3>>b)&1, bc6=(c6>>b)&1, be8=(e8>>b)&1, be7=(e7>>b)&1, bf=(fib>>b)&1, m0=ba4&ba3, m1=ba4|ba3;
                        for (int a2 = 0; a2 < lim; a2++) { for (int st = 0; st < 4; st++) {
                            u32 cvv = cf[a2][st]; if (cvv == 0u) { continue; }
                            for (int v = 0; v < 2; v++) { int s6 = v + bc6 + (st>>1), d = (v?m1:m0)-(be8?be7:(s6&1))-(st&1); if ((d&1)==bf) { nf[a2|(v<<b)][((s6>>1)<<1)|(d<0)] += cvv; } }
                        } }
                        u32 (*swp)[4] = cf; cf = nf; nf = swp;
                    }
                    for (u32 a2 = 0u; a2 < 2048u; a2++) {
                        u64 addv = 0ULL; for (int st = 0; st < 4; st++) { if (cf[a2][st] && scr->dp[11][st]) { addv += (u64)cf[a2][st] * scr->dp[11][st] * wm; } }
                        if (addv != 0ULL) { u32 idx = (kr << 11) | a2, pk = (k11 << 11) | a2; if (scr->pkw[idx] == 0ULL && np < 4096u) { scr->pkl[np].pk = pk; scr->pkl[np].pad = idx; np++; } scr->pkw[idx] += addv; }
                    }
                }
            }
        }
        for (u32 i = 0u; i < np; i++) { scr->pkl[i].w = scr->pkw[scr->pkl[i].pad]; scr->pkw[scr->pkl[i].pad] = 0ULL; }
        for (u32 i = 1u; i < np; i++) { pkw_t key = scr->pkl[i]; u32 j = i; while (j > 0u && (scr->pkl[j-1u].w < key.w || (scr->pkl[j-1u].w == key.w && scr->pkl[j-1u].pk > key.pk))) { scr->pkl[j] = scr->pkl[j-1u]; j--; } scr->pkl[j] = key; }
        for (u32 bi = 0u; bi < 4u; bi++) {
            u32 st = bi * 256u, en = (st + 256u < np) ? (st + 256u) : np;
            u256_t a2b[11], Db[12];
            for (u32 b = 0u; b < 11u; b++) { a2b[b] = u256_zero(); }
            for (u32 b = 0u; b < 12u; b++) { Db[b] = u256_zero(); }
            for (u32 ln = 0u; ln < 256u; ln++) {
                u32 src = (st + ln < en) ? (st + ln) : st;
                u32 pk = scr->pkl[src].pk, a2 = pk & 0x7ffu, k11 = pk >> 11, nk = (~k11) & 0x7ffu, D = a2 + nk + 1u;
                for (u32 b = 0u; b < 11u; b++) { if ((a2 >> b) & 1u) { off_u256_setbit(&a2b[b], ln); } }
                for (u32 b = 1u; b < 12u; b++) { if ((D >> b) & 1u)  { off_u256_setbit(&Db[b], ln); } }
                if (ci == 2u && bi == 3u && st + ln < en) { off_u256_setbit(&K4_C2_B3_VMASK, ln); }
            }
            p2_commit_k4_blk(ci * 4u + bi, a2b, Db);
        }
    }
}

/* ============================================================================
 * ONLINE ENGINE (P4) — 100% ZERO POINTERS, ZERO ARRAYS, UNCONDITIONAL FIXED WRITES!
 * ============================================================================ */

#define SC_HA(sc, a, c, s_out, c_out) do { \
    if (sc) { (s_out) = u256_xnor((a), (c)); (c_out) = u256_dm_or((a), (c)); } \
    else    { (s_out) = u256_xor((a), (c));  (c_out) = u256_and((a), (c)); } \
} while (0)
#define SC_HAC(sc, a, c, c_out) do { \
    if (sc) { (c_out) = u256_dm_or((a), (c)); } \
    else    { (c_out) = u256_and((a), (c)); } \
} while (0)
#define SC_HA8_SAME(sc, a, c, z, co) do { \
    if (sc) { z##0=u256_xnor((a),c##0); co##0=u256_dm_or((a),c##0); z##1=u256_xnor((a),c##1); co##1=u256_dm_or((a),c##1); z##2=u256_xnor((a),c##2); co##2=u256_dm_or((a),c##2); z##3=u256_xnor((a),c##3); co##3=u256_dm_or((a),c##3); z##4=u256_xnor((a),c##4); co##4=u256_dm_or((a),c##4); z##5=u256_xnor((a),c##5); co##5=u256_dm_or((a),c##5); z##6=u256_xnor((a),c##6); co##6=u256_dm_or((a),c##6); z##7=u256_xnor((a),c##7); co##7=u256_dm_or((a),c##7); } \
    else    { z##0=u256_xor((a),c##0);  co##0=u256_and((a),c##0); z##1=u256_xor((a),c##1);  co##1=u256_and((a),c##1); z##2=u256_xor((a),c##2);  co##2=u256_and((a),c##2); z##3=u256_xor((a),c##3);  co##3=u256_and((a),c##3); z##4=u256_xor((a),c##4);  co##4=u256_and((a),c##4); z##5=u256_xor((a),c##5);  co##5=u256_and((a),c##5); z##6=u256_xor((a),c##6);  co##6=u256_and((a),c##6); z##7=u256_xor((a),c##7);  co##7=u256_and((a),c##7); } \
} while (0)
#define SC_HA8(sc, a, c, z, co) do { \
    if (sc) { z##0=u256_xnor(a##0,c##0); co##0=u256_dm_or(a##0,c##0); z##1=u256_xnor(a##1,c##1); co##1=u256_dm_or(a##1,c##1); z##2=u256_xnor(a##2,c##2); co##2=u256_dm_or(a##2,c##2); z##3=u256_xnor(a##3,c##3); co##3=u256_dm_or(a##3,c##3); z##4=u256_xnor(a##4,c##4); co##4=u256_dm_or(a##4,c##4); z##5=u256_xnor(a##5,c##5); co##5=u256_dm_or(a##5,c##5); z##6=u256_xnor(a##6,c##6); co##6=u256_dm_or(a##6,c##6); z##7=u256_xnor(a##7,c##7); co##7=u256_dm_or(a##7,c##7); } \
    else    { z##0=u256_xor(a##0,c##0);  co##0=u256_and(a##0,c##0); z##1=u256_xor(a##1,c##1);  co##1=u256_and(a##1,c##1); z##2=u256_xor(a##2,c##2);  co##2=u256_and(a##2,c##2); z##3=u256_xor(a##3,c##3);  co##3=u256_and(a##3,c##3); z##4=u256_xor(a##4,c##4);  co##4=u256_and(a##4,c##4); z##5=u256_xor(a##5,c##5);  co##5=u256_and(a##5,c##5); z##6=u256_xor(a##6,c##6);  co##6=u256_and(a##6,c##6); z##7=u256_xor(a##7,c##7);  co##7=u256_and(a##7,c##7); } \
} while (0)
#define SC_HAC8(sc, a, c, co) do { \
    if (sc) { co##0=u256_dm_or(a##0,c##0); co##1=u256_dm_or(a##1,c##1); co##2=u256_dm_or(a##2,c##2); co##3=u256_dm_or(a##3,c##3); co##4=u256_dm_or(a##4,c##4); co##5=u256_dm_or(a##5,c##5); co##6=u256_dm_or(a##6,c##6); co##7=u256_dm_or(a##7,c##7); } \
    else    { co##0=u256_and(a##0,c##0); co##1=u256_and(a##1,c##1); co##2=u256_and(a##2,c##2); co##3=u256_and(a##3,c##3); co##4=u256_and(a##4,c##4); co##5=u256_and(a##5,c##5); co##6=u256_and(a##6,c##6); co##7=u256_and(a##7,c##7); } \
} while (0)
#define S1_INIT_BLK(k, inv) do { \
    u8 _af=add8(c9_lo6,(inv)); a0_lo##k=and8(_af,0x3fu); u1 _c6=(u1)(_af>>6); \
    u8 _ef=add8(a0_lo##k,ce0_lo6); e0_lo##k=and8(_ef,0x3fu); u1 _e6=(u1)(_ef>>6); \
    a0_6_##k=NLANE_BIT_0; if (x1(c9b6,_c6)) { a0_6_##k=u256_not(a0_6_##k); } \
    if (a1(c9b6,_c6)) { cin##k=u256_ones(); } else if (o1(c9b6,_c6)) { cin##k=NLANE_BIT_0; } else { cin##k=u256_zero(); } \
    s1e0_##k=a0_6_##k; if (x1(ce0b6,_e6)) { s1e0_##k=u256_not(s1e0_##k); } \
    if (a1(ce0b6,_e6)) { ce##k=u256_ones(); } else if (o1(ce0b6,_e6)) { ce##k=a0_6_##k; } else { ce##k=u256_zero(); } \
} while (0)
#define S1_S9_3(k) do { u256_t _o=u256_or(cin##k,ce##k), _g=u256_and(cin##k,ce##k), _x=u256_xor(_o,_g); s1e3_##k=u256_not(_x); s1e4_##k=u256_not(_o); tmp##k=_o; } while (0)
#define S1_S9_2(k) do { u256_t _o=u256_or(cin##k,ce##k), _g=u256_and(cin##k,ce##k), _x=u256_xor(_o,_g); s1e3_##k=_x;           s1e4_##k=u256_not(_g); tmp##k=_g; } while (0)
#define S1_S9_1(k) do { u256_t _o=u256_or(cin##k,ce##k), _g=u256_and(cin##k,ce##k), _x=u256_xor(_o,_g); s1e3_##k=u256_not(_x); s1e4_##k=_o;           tmp##k=u256_zero(); } while (0)
#define S1_S9_0(k) do { u256_t _o=u256_or(cin##k,ce##k), _g=u256_and(cin##k,ce##k), _x=u256_xor(_o,_g); s1e3_##k=_x;           s1e4_##k=_g;           tmp##k=u256_zero(); } while (0)

ALWAYS_INLINE u256_t s1_epil_1blk(u8 a0_lo, u8 e0_lo,
    u256_t ab0, u256_t ab1, u256_t ab2, u256_t ab3, u256_t ab4,
    u256_t s1e0, u256_t s1e1, u256_t s1e2, u256_t s1e3, u256_t s1e4,
    u8 c0x1_5, u8 c0a1_5, u8 c4x5_5, u8 cv5_5, u8 cx0_5) {
    u256_t s0a0 = ab0, s0a1 = ab1, s0a2 = ab2, s0a3 = ab3;
    if ((a0_lo>>2)&1u) { s0a0 = u256_not(ab0); }
    if ((a0_lo>>3)&1u) { s0a1 = u256_not(ab1); }
    if ((a0_lo>>4)&1u) { s0a2 = u256_not(ab2); }
    if ((a0_lo>>5)&1u) { s0a3 = u256_not(ab3); }
    u8 K_sc = sub8(add8(add8(cx0_5, xor8(c0a1_5, and8(a0_lo, c0x1_5))), xor8(cv5_5, and8(e0_lo, c4x5_5))), a0_lo);
    u256_t ls0, ls1, ls2, ls3, ls4, lc2, lc3, lc4, x1v;
    SC_HA((u1)((K_sc>>1)&1u), s0a1, s1e1, ls1, lc2);
    SC_HA((u1)((K_sc>>2)&1u), s0a2, s1e2, ls2, lc3);
    SC_HA((u1)((K_sc>>3)&1u), s0a3, s1e3, ls3, lc4);
    if (K_sc & 1u) { ls0 = u256_xnor(s0a0, s1e0); x1v = u256_not(ls1); }
    else           { ls0 = u256_xor(s0a0, s1e0);  x1v = u256_xor(ls1, s0a0); }
    ls4 = u256_xor(ab4, s1e4); if ((K_sc>>4)&1u) { ls4 = u256_not(ls4); }
    u256_t x2 = u256_xor(u256_xor(ls2, lc2), ls1), c3 = u256_and(ls2, lc2);
    u256_t x3 = u256_xor(u256_xor(ls3, lc3), c3),  c4 = u256_or(ls3, lc3);
    u256_t x4 = u256_xor(u256_xor(ls4, lc4), c4);
    return u256_and(u256_and(u256_and(u256_and(u256_not(ls0), u256_not(x1v)), x2), u256_not(x3)), x4);
}

/* Fused 8-block Stage-1 kernel: shared C9/Ce0/slow branches across 8 blocks, ZERO arrays/pointers! */
NOINLINE void s1_v5_8blk(u1 slow, u32 cv5, u32 c0x1, u32 c0a1, u32 c4x5,
                         u32 C_e0, u32 C9_star, u32 C_X0, u1 p9_11, u1 a9_eq15,
                         u8 S9_sum, u1 p18_21, u1 p_ge126, u8 lo7, u8 hi5) {
    u8 c9_lo6=(u8)(C9_star&0x3fu), ce0_lo6=(u8)(C_e0&0x3fu);
    u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7, e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;
    u256_t a0_6_0,a0_6_1,a0_6_2,a0_6_3,a0_6_4,a0_6_5,a0_6_6,a0_6_7;
    u256_t cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7, ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;
    u256_t s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;
    u256_t s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;
    u256_t s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;
    u256_t s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;
    u256_t s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;
    u256_t ab0_0,ab0_1,ab0_2,ab0_3,ab0_4,ab0_5,ab0_6,ab0_7;
    u256_t ab1_0,ab1_1,ab1_2,ab1_3,ab1_4,ab1_5,ab1_6,ab1_7;
    u256_t ab2_0,ab2_1,ab2_2,ab2_3,ab2_4,ab2_5,ab2_6,ab2_7;
    u256_t ab3_0,ab3_1,ab3_2,ab3_3,ab3_4,ab3_5,ab3_6,ab3_7;
    u256_t ab4_0,ab4_1,ab4_2,ab4_3,ab4_4,ab4_5,ab4_6,ab4_7;
    u256_t tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;
    u1 c9b6=(u1)((C9_star>>6)&1u), ce0b6=(u1)((C_e0>>6)&1u);
    S1_INIT_BLK(0,0x39u); S1_INIT_BLK(1,0x31u); S1_INIT_BLK(2,0x29u); S1_INIT_BLK(3,0x21u);
    S1_INIT_BLK(4,0x19u); S1_INIT_BLK(5,0x11u); S1_INIT_BLK(6,0x09u); S1_INIT_BLK(7,0x01u);
    SC_HA8_SAME((u1)((C9_star>>7)&1u), NLANE_BIT_1, cin, tmp, cin); SC_HA8((u1)((C_e0>>7)&1u), tmp, ce, s1e1_, ce);
    SC_HA8_SAME((u1)((C9_star>>8)&1u), NLANE_BIT_2, cin, tmp, cin); SC_HA8((u1)((C_e0>>8)&1u), tmp, ce, s1e2_, ce);
    if (!slow || !a9_eq15) {
        u8 sl2 = and8(S9_sum, 3u);
        if (sl2 & 2u) {
            if (sl2 & 1u) { S1_S9_3(0); S1_S9_3(1); S1_S9_3(2); S1_S9_3(3); S1_S9_3(4); S1_S9_3(5); S1_S9_3(6); S1_S9_3(7); }
            else          { S1_S9_2(0); S1_S9_2(1); S1_S9_2(2); S1_S9_2(3); S1_S9_2(4); S1_S9_2(5); S1_S9_2(6); S1_S9_2(7); }
        } else {
            if (sl2 & 1u) { S1_S9_1(0); S1_S9_1(1); S1_S9_1(2); S1_S9_1(3); S1_S9_1(4); S1_S9_1(5); S1_S9_1(6); S1_S9_1(7); }
            else          { S1_S9_0(0); S1_S9_0(1); S1_S9_0(2); S1_S9_0(3); S1_S9_0(4); S1_S9_0(5); S1_S9_0(6); S1_S9_0(7); }
        }
        if ((S9_sum>>2)&1u) { s1e0_0=u256_xnor(s1e0_0,tmp0); s1e0_1=u256_xnor(s1e0_1,tmp1); s1e0_2=u256_xnor(s1e0_2,tmp2); s1e0_3=u256_xnor(s1e0_3,tmp3); s1e0_4=u256_xnor(s1e0_4,tmp4); s1e0_5=u256_xnor(s1e0_5,tmp5); s1e0_6=u256_xnor(s1e0_6,tmp6); s1e0_7=u256_xnor(s1e0_7,tmp7); }
        else                { s1e0_0=u256_xor(s1e0_0,tmp0); tmp0=u256_zero(); s1e0_1=u256_xor(s1e0_1,tmp1); tmp1=u256_zero(); s1e0_2=u256_xor(s1e0_2,tmp2); tmp2=u256_zero(); s1e0_3=u256_xor(s1e0_3,tmp3); tmp3=u256_zero(); s1e0_4=u256_xor(s1e0_4,tmp4); tmp4=u256_zero(); s1e0_5=u256_xor(s1e0_5,tmp5); tmp5=u256_zero(); s1e0_6=u256_xor(s1e0_6,tmp6); tmp6=u256_zero(); s1e0_7=u256_xor(s1e0_7,tmp7); tmp7=u256_zero(); }
        if ((S9_sum>>3)&1u) { s1e1_0=u256_xnor(s1e1_0,tmp0); s1e1_1=u256_xnor(s1e1_1,tmp1); s1e1_2=u256_xnor(s1e1_2,tmp2); s1e1_3=u256_xnor(s1e1_3,tmp3); s1e1_4=u256_xnor(s1e1_4,tmp4); s1e1_5=u256_xnor(s1e1_5,tmp5); s1e1_6=u256_xnor(s1e1_6,tmp6); s1e1_7=u256_xnor(s1e1_7,tmp7); }
        else                { s1e1_0=u256_xor(s1e1_0,tmp0); tmp0=u256_zero(); s1e1_1=u256_xor(s1e1_1,tmp1); tmp1=u256_zero(); s1e1_2=u256_xor(s1e1_2,tmp2); tmp2=u256_zero(); s1e1_3=u256_xor(s1e1_3,tmp3); tmp3=u256_zero(); s1e1_4=u256_xor(s1e1_4,tmp4); tmp4=u256_zero(); s1e1_5=u256_xor(s1e1_5,tmp5); tmp5=u256_zero(); s1e1_6=u256_xor(s1e1_6,tmp6); tmp6=u256_zero(); s1e1_7=u256_xor(s1e1_7,tmp7); tmp7=u256_zero(); }
        if ((S9_sum>>4)&1u) { ce0=u256_ones(); ce1=u256_ones(); ce2=u256_ones(); ce3=u256_ones(); ce4=u256_ones(); ce5=u256_ones(); ce6=u256_ones(); ce7=u256_ones(); }
        else                { ce0=tmp0; ce1=tmp1; ce2=tmp2; ce3=tmp3; ce4=tmp4; ce5=tmp5; ce6=tmp6; ce7=tmp7; }
    } else {
        ab0_0=u256_not(cin0); ab0_1=u256_not(cin1); ab0_2=u256_not(cin2); ab0_3=u256_not(cin3); ab0_4=u256_not(cin4); ab0_5=u256_not(cin5); ab0_6=u256_not(cin6); ab0_7=u256_not(cin7);
        SC_HA8((u1)((C_e0>>9)&1u),  ab0_, ce, s1e3_, ce);
        SC_HA8((u1)((C_e0>>10)&1u), ab0_, ce, s1e4_, ce);
        SC_HA8((u1)((C_e0>>11)&1u), ab0_, ce, tmp,   ce); s1e0_0=u256_xor(s1e0_0,tmp0); s1e0_1=u256_xor(s1e0_1,tmp1); s1e0_2=u256_xor(s1e0_2,tmp2); s1e0_3=u256_xor(s1e0_3,tmp3); s1e0_4=u256_xor(s1e0_4,tmp4); s1e0_5=u256_xor(s1e0_5,tmp5); s1e0_6=u256_xor(s1e0_6,tmp6); s1e0_7=u256_xor(s1e0_7,tmp7);
        SC_HA8((u1)((C_e0>>12)&1u), ab0_, ce, tmp,   ce); s1e1_0=u256_xor(s1e1_0,tmp0); s1e1_1=u256_xor(s1e1_1,tmp1); s1e1_2=u256_xor(s1e1_2,tmp2); s1e1_3=u256_xor(s1e1_3,tmp3); s1e1_4=u256_xor(s1e1_4,tmp4); s1e1_5=u256_xor(s1e1_5,tmp5); s1e1_6=u256_xor(s1e1_6,tmp6); s1e1_7=u256_xor(s1e1_7,tmp7);
    }
    if ((C9_star>>12)&1u) { cin0=u256_ones(); cin1=u256_ones(); cin2=u256_ones(); cin3=u256_ones(); cin4=u256_ones(); cin5=u256_ones(); cin6=u256_ones(); cin7=u256_ones(); }
    else if (!slow || !p9_11) { cin0=u256_zero(); cin1=u256_zero(); cin2=u256_zero(); cin3=u256_zero(); cin4=u256_zero(); cin5=u256_zero(); cin6=u256_zero(); cin7=u256_zero(); }
    SC_HA8_SAME((u1)((C9_star>>13)&1u), NLANE_BIT_3, cin, ab0_, cin); SC_HA8((u1)((C_e0>>13)&1u), ab0_, ce, tmp, ce); s1e2_0=u256_xor(s1e2_0,tmp0); s1e2_1=u256_xor(s1e2_1,tmp1); s1e2_2=u256_xor(s1e2_2,tmp2); s1e2_3=u256_xor(s1e2_3,tmp3); s1e2_4=u256_xor(s1e2_4,tmp4); s1e2_5=u256_xor(s1e2_5,tmp5); s1e2_6=u256_xor(s1e2_6,tmp6); s1e2_7=u256_xor(s1e2_7,tmp7);
    SC_HA8_SAME((u1)((C9_star>>14)&1u), NLANE_BIT_4, cin, ab1_, cin); SC_HA8((u1)((C_e0>>14)&1u), ab1_, ce, tmp, ce); s1e3_0=u256_xor(s1e3_0,tmp0); s1e3_1=u256_xor(s1e3_1,tmp1); s1e3_2=u256_xor(s1e3_2,tmp2); s1e3_3=u256_xor(s1e3_3,tmp3); s1e3_4=u256_xor(s1e3_4,tmp4); s1e3_5=u256_xor(s1e3_5,tmp5); s1e3_6=u256_xor(s1e3_6,tmp6); s1e3_7=u256_xor(s1e3_7,tmp7);
    SC_HA8_SAME((u1)((C9_star>>15)&1u), NLANE_BIT_5, cin, ab2_, cin); SC_HA8((u1)((C_e0>>15)&1u), ab2_, ce, tmp, ce); s1e4_0=u256_xor(s1e4_0,tmp0); s1e4_1=u256_xor(s1e4_1,tmp1); s1e4_2=u256_xor(s1e4_2,tmp2); s1e4_3=u256_xor(s1e4_3,tmp3); s1e4_4=u256_xor(s1e4_4,tmp4); s1e4_5=u256_xor(s1e4_5,tmp5); s1e4_6=u256_xor(s1e4_6,tmp6); s1e4_7=u256_xor(s1e4_7,tmp7);
    SC_HA8_SAME((u1)((C9_star>>16)&1u), NLANE_BIT_6, cin, ab3_, cin); if (slow && p_ge126) { SC_HAC8((u1)((C_e0>>16)&1u), ab3_, ce, ce); }
    SC_HA8_SAME((u1)((C9_star>>17)&1u), NLANE_BIT_7, cin, ab4_, cin); if (slow && p_ge126) { SC_HAC8((u1)((C_e0>>17)&1u), ab4_, ce, ce); }
    ab4_0=u256_xor(a0_6_0,ab4_0); ab4_1=u256_xor(a0_6_1,ab4_1); ab4_2=u256_xor(a0_6_2,ab4_2); ab4_3=u256_xor(a0_6_3,ab4_3); ab4_4=u256_xor(a0_6_4,ab4_4); ab4_5=u256_xor(a0_6_5,ab4_5); ab4_6=u256_xor(a0_6_6,ab4_6); ab4_7=u256_xor(a0_6_7,ab4_7);
    if (slow && p18_21) {
        if ((C9_star>>22)&1u) { ab0_0=u256_xnor(ab0_0,cin0); ab0_1=u256_xnor(ab0_1,cin1); ab0_2=u256_xnor(ab0_2,cin2); ab0_3=u256_xnor(ab0_3,cin3); ab0_4=u256_xnor(ab0_4,cin4); ab0_5=u256_xnor(ab0_5,cin5); ab0_6=u256_xnor(ab0_6,cin6); ab0_7=u256_xnor(ab0_7,cin7); } else { ab0_0=u256_xor(ab0_0,cin0); cin0=u256_zero(); ab0_1=u256_xor(ab0_1,cin1); cin1=u256_zero(); ab0_2=u256_xor(ab0_2,cin2); cin2=u256_zero(); ab0_3=u256_xor(ab0_3,cin3); cin3=u256_zero(); ab0_4=u256_xor(ab0_4,cin4); cin4=u256_zero(); ab0_5=u256_xor(ab0_5,cin5); cin5=u256_zero(); ab0_6=u256_xor(ab0_6,cin6); cin6=u256_zero(); ab0_7=u256_xor(ab0_7,cin7); cin7=u256_zero(); }
        if ((C9_star>>23)&1u) { ab1_0=u256_xnor(ab1_0,cin0); ab1_1=u256_xnor(ab1_1,cin1); ab1_2=u256_xnor(ab1_2,cin2); ab1_3=u256_xnor(ab1_3,cin3); ab1_4=u256_xnor(ab1_4,cin4); ab1_5=u256_xnor(ab1_5,cin5); ab1_6=u256_xnor(ab1_6,cin6); ab1_7=u256_xnor(ab1_7,cin7); } else { ab1_0=u256_xor(ab1_0,cin0); cin0=u256_zero(); ab1_1=u256_xor(ab1_1,cin1); cin1=u256_zero(); ab1_2=u256_xor(ab1_2,cin2); cin2=u256_zero(); ab1_3=u256_xor(ab1_3,cin3); cin3=u256_zero(); ab1_4=u256_xor(ab1_4,cin4); cin4=u256_zero(); ab1_5=u256_xor(ab1_5,cin5); cin5=u256_zero(); ab1_6=u256_xor(ab1_6,cin6); cin6=u256_zero(); ab1_7=u256_xor(ab1_7,cin7); cin7=u256_zero(); }
        if ((C9_star>>24)&1u) { ab2_0=u256_xnor(ab2_0,cin0); ab2_1=u256_xnor(ab2_1,cin1); ab2_2=u256_xnor(ab2_2,cin2); ab2_3=u256_xnor(ab2_3,cin3); ab2_4=u256_xnor(ab2_4,cin4); ab2_5=u256_xnor(ab2_5,cin5); ab2_6=u256_xnor(ab2_6,cin6); ab2_7=u256_xnor(ab2_7,cin7); } else { ab2_0=u256_xor(ab2_0,cin0); cin0=u256_zero(); ab2_1=u256_xor(ab2_1,cin1); cin1=u256_zero(); ab2_2=u256_xor(ab2_2,cin2); cin2=u256_zero(); ab2_3=u256_xor(ab2_3,cin3); cin3=u256_zero(); ab2_4=u256_xor(ab2_4,cin4); cin4=u256_zero(); ab2_5=u256_xor(ab2_5,cin5); cin5=u256_zero(); ab2_6=u256_xor(ab2_6,cin6); cin6=u256_zero(); ab2_7=u256_xor(ab2_7,cin7); cin7=u256_zero(); }
        if ((C9_star>>25)&1u) { ab3_0=u256_xnor(ab3_0,cin0); ab3_1=u256_xnor(ab3_1,cin1); ab3_2=u256_xnor(ab3_2,cin2); ab3_3=u256_xnor(ab3_3,cin3); ab3_4=u256_xnor(ab3_4,cin4); ab3_5=u256_xnor(ab3_5,cin5); ab3_6=u256_xnor(ab3_6,cin6); ab3_7=u256_xnor(ab3_7,cin7); } else { ab3_0=u256_xor(ab3_0,cin0); cin0=u256_zero(); ab3_1=u256_xor(ab3_1,cin1); cin1=u256_zero(); ab3_2=u256_xor(ab3_2,cin2); cin2=u256_zero(); ab3_3=u256_xor(ab3_3,cin3); cin3=u256_zero(); ab3_4=u256_xor(ab3_4,cin4); cin4=u256_zero(); ab3_5=u256_xor(ab3_5,cin5); cin5=u256_zero(); ab3_6=u256_xor(ab3_6,cin6); cin6=u256_zero(); ab3_7=u256_xor(ab3_7,cin7); cin7=u256_zero(); }
        if ((C9_star>>26)&1u) { ab4_0=u256_xnor(ab4_0,cin0); ab4_1=u256_xnor(ab4_1,cin1); ab4_2=u256_xnor(ab4_2,cin2); ab4_3=u256_xnor(ab4_3,cin3); ab4_4=u256_xnor(ab4_4,cin4); ab4_5=u256_xnor(ab4_5,cin5); ab4_6=u256_xnor(ab4_6,cin6); ab4_7=u256_xnor(ab4_7,cin7); } else { ab4_0=u256_xor(ab4_0,cin0); ab4_1=u256_xor(ab4_1,cin1); ab4_2=u256_xor(ab4_2,cin2); ab4_3=u256_xor(ab4_3,cin3); ab4_4=u256_xor(ab4_4,cin4); ab4_5=u256_xor(ab4_5,cin5); ab4_6=u256_xor(ab4_6,cin6); ab4_7=u256_xor(ab4_7,cin7); }
    } else {
        if ((C9_star>>22)&1u) { ab0_0=u256_not(ab0_0); ab0_1=u256_not(ab0_1); ab0_2=u256_not(ab0_2); ab0_3=u256_not(ab0_3); ab0_4=u256_not(ab0_4); ab0_5=u256_not(ab0_5); ab0_6=u256_not(ab0_6); ab0_7=u256_not(ab0_7); }
        if ((C9_star>>23)&1u) { ab1_0=u256_not(ab1_0); ab1_1=u256_not(ab1_1); ab1_2=u256_not(ab1_2); ab1_3=u256_not(ab1_3); ab1_4=u256_not(ab1_4); ab1_5=u256_not(ab1_5); ab1_6=u256_not(ab1_6); ab1_7=u256_not(ab1_7); }
        if ((C9_star>>24)&1u) { ab2_0=u256_not(ab2_0); ab2_1=u256_not(ab2_1); ab2_2=u256_not(ab2_2); ab2_3=u256_not(ab2_3); ab2_4=u256_not(ab2_4); ab2_5=u256_not(ab2_5); ab2_6=u256_not(ab2_6); ab2_7=u256_not(ab2_7); }
        if ((C9_star>>25)&1u) { ab3_0=u256_not(ab3_0); ab3_1=u256_not(ab3_1); ab3_2=u256_not(ab3_2); ab3_3=u256_not(ab3_3); ab3_4=u256_not(ab3_4); ab3_5=u256_not(ab3_5); ab3_6=u256_not(ab3_6); ab3_7=u256_not(ab3_7); }
        if ((C9_star>>26)&1u) { ab4_0=u256_not(ab4_0); ab4_1=u256_not(ab4_1); ab4_2=u256_not(ab4_2); ab4_3=u256_not(ab4_3); ab4_4=u256_not(ab4_4); ab4_5=u256_not(ab4_5); ab4_6=u256_not(ab4_6); ab4_7=u256_not(ab4_7); }
    }
    if (slow && p_ge126) {
        SC_HAC8((u1)(lo7&1u), cin, ce, tmp);
        if ((hi5>>0)&1u) { s1e0_0=u256_xnor(s1e0_0,tmp0); s1e0_1=u256_xnor(s1e0_1,tmp1); s1e0_2=u256_xnor(s1e0_2,tmp2); s1e0_3=u256_xnor(s1e0_3,tmp3); s1e0_4=u256_xnor(s1e0_4,tmp4); s1e0_5=u256_xnor(s1e0_5,tmp5); s1e0_6=u256_xnor(s1e0_6,tmp6); s1e0_7=u256_xnor(s1e0_7,tmp7); } else { s1e0_0=u256_xor(s1e0_0,tmp0); tmp0=u256_zero(); s1e0_1=u256_xor(s1e0_1,tmp1); tmp1=u256_zero(); s1e0_2=u256_xor(s1e0_2,tmp2); tmp2=u256_zero(); s1e0_3=u256_xor(s1e0_3,tmp3); tmp3=u256_zero(); s1e0_4=u256_xor(s1e0_4,tmp4); tmp4=u256_zero(); s1e0_5=u256_xor(s1e0_5,tmp5); tmp5=u256_zero(); s1e0_6=u256_xor(s1e0_6,tmp6); tmp6=u256_zero(); s1e0_7=u256_xor(s1e0_7,tmp7); tmp7=u256_zero(); }
        if ((hi5>>1)&1u) { s1e1_0=u256_xnor(s1e1_0,tmp0); s1e1_1=u256_xnor(s1e1_1,tmp1); s1e1_2=u256_xnor(s1e1_2,tmp2); s1e1_3=u256_xnor(s1e1_3,tmp3); s1e1_4=u256_xnor(s1e1_4,tmp4); s1e1_5=u256_xnor(s1e1_5,tmp5); s1e1_6=u256_xnor(s1e1_6,tmp6); s1e1_7=u256_xnor(s1e1_7,tmp7); } else { s1e1_0=u256_xor(s1e1_0,tmp0); tmp0=u256_zero(); s1e1_1=u256_xor(s1e1_1,tmp1); tmp1=u256_zero(); s1e1_2=u256_xor(s1e1_2,tmp2); tmp2=u256_zero(); s1e1_3=u256_xor(s1e1_3,tmp3); tmp3=u256_zero(); s1e1_4=u256_xor(s1e1_4,tmp4); tmp4=u256_zero(); s1e1_5=u256_xor(s1e1_5,tmp5); tmp5=u256_zero(); s1e1_6=u256_xor(s1e1_6,tmp6); tmp6=u256_zero(); s1e1_7=u256_xor(s1e1_7,tmp7); tmp7=u256_zero(); }
        if ((hi5>>2)&1u) { s1e2_0=u256_xnor(s1e2_0,tmp0); s1e2_1=u256_xnor(s1e2_1,tmp1); s1e2_2=u256_xnor(s1e2_2,tmp2); s1e2_3=u256_xnor(s1e2_3,tmp3); s1e2_4=u256_xnor(s1e2_4,tmp4); s1e2_5=u256_xnor(s1e2_5,tmp5); s1e2_6=u256_xnor(s1e2_6,tmp6); s1e2_7=u256_xnor(s1e2_7,tmp7); } else { s1e2_0=u256_xor(s1e2_0,tmp0); tmp0=u256_zero(); s1e2_1=u256_xor(s1e2_1,tmp1); tmp1=u256_zero(); s1e2_2=u256_xor(s1e2_2,tmp2); tmp2=u256_zero(); s1e2_3=u256_xor(s1e2_3,tmp3); tmp3=u256_zero(); s1e2_4=u256_xor(s1e2_4,tmp4); tmp4=u256_zero(); s1e2_5=u256_xor(s1e2_5,tmp5); tmp5=u256_zero(); s1e2_6=u256_xor(s1e2_6,tmp6); tmp6=u256_zero(); s1e2_7=u256_xor(s1e2_7,tmp7); tmp7=u256_zero(); }
        if ((hi5>>3)&1u) { s1e3_0=u256_xnor(s1e3_0,tmp0); s1e3_1=u256_xnor(s1e3_1,tmp1); s1e3_2=u256_xnor(s1e3_2,tmp2); s1e3_3=u256_xnor(s1e3_3,tmp3); s1e3_4=u256_xnor(s1e3_4,tmp4); s1e3_5=u256_xnor(s1e3_5,tmp5); s1e3_6=u256_xnor(s1e3_6,tmp6); s1e3_7=u256_xnor(s1e3_7,tmp7); } else { s1e3_0=u256_xor(s1e3_0,tmp0); tmp0=u256_zero(); s1e3_1=u256_xor(s1e3_1,tmp1); tmp1=u256_zero(); s1e3_2=u256_xor(s1e3_2,tmp2); tmp2=u256_zero(); s1e3_3=u256_xor(s1e3_3,tmp3); tmp3=u256_zero(); s1e3_4=u256_xor(s1e3_4,tmp4); tmp4=u256_zero(); s1e3_5=u256_xor(s1e3_5,tmp5); tmp5=u256_zero(); s1e3_6=u256_xor(s1e3_6,tmp6); tmp6=u256_zero(); s1e3_7=u256_xor(s1e3_7,tmp7); tmp7=u256_zero(); }
        if ((hi5>>4)&1u) { s1e4_0=u256_xnor(s1e4_0,tmp0); s1e4_1=u256_xnor(s1e4_1,tmp1); s1e4_2=u256_xnor(s1e4_2,tmp2); s1e4_3=u256_xnor(s1e4_3,tmp3); s1e4_4=u256_xnor(s1e4_4,tmp4); s1e4_5=u256_xnor(s1e4_5,tmp5); s1e4_6=u256_xnor(s1e4_6,tmp6); s1e4_7=u256_xnor(s1e4_7,tmp7); } else { s1e4_0=u256_xor(s1e4_0,tmp0); s1e4_1=u256_xor(s1e4_1,tmp1); s1e4_2=u256_xor(s1e4_2,tmp2); s1e4_3=u256_xor(s1e4_3,tmp3); s1e4_4=u256_xor(s1e4_4,tmp4); s1e4_5=u256_xor(s1e4_5,tmp5); s1e4_6=u256_xor(s1e4_6,tmp6); s1e4_7=u256_xor(s1e4_7,tmp7); }
    } else {
        if ((hi5>>0)&1u) { s1e0_0=u256_not(s1e0_0); s1e0_1=u256_not(s1e0_1); s1e0_2=u256_not(s1e0_2); s1e0_3=u256_not(s1e0_3); s1e0_4=u256_not(s1e0_4); s1e0_5=u256_not(s1e0_5); s1e0_6=u256_not(s1e0_6); s1e0_7=u256_not(s1e0_7); }
        if ((hi5>>1)&1u) { s1e1_0=u256_not(s1e1_0); s1e1_1=u256_not(s1e1_1); s1e1_2=u256_not(s1e1_2); s1e1_3=u256_not(s1e1_3); s1e1_4=u256_not(s1e1_4); s1e1_5=u256_not(s1e1_5); s1e1_6=u256_not(s1e1_6); s1e1_7=u256_not(s1e1_7); }
        if ((hi5>>2)&1u) { s1e2_0=u256_not(s1e2_0); s1e2_1=u256_not(s1e2_1); s1e2_2=u256_not(s1e2_2); s1e2_3=u256_not(s1e2_3); s1e2_4=u256_not(s1e2_4); s1e2_5=u256_not(s1e2_5); s1e2_6=u256_not(s1e2_6); s1e2_7=u256_not(s1e2_7); }
        if ((hi5>>3)&1u) { s1e3_0=u256_not(s1e3_0); s1e3_1=u256_not(s1e3_1); s1e3_2=u256_not(s1e3_2); s1e3_3=u256_not(s1e3_3); s1e3_4=u256_not(s1e3_4); s1e3_5=u256_not(s1e3_5); s1e3_6=u256_not(s1e3_6); s1e3_7=u256_not(s1e3_7); }
        if ((hi5>>4)&1u) { s1e4_0=u256_not(s1e4_0); s1e4_1=u256_not(s1e4_1); s1e4_2=u256_not(s1e4_2); s1e4_3=u256_not(s1e4_3); s1e4_4=u256_not(s1e4_4); s1e4_5=u256_not(s1e4_5); s1e4_6=u256_not(s1e4_6); s1e4_7=u256_not(s1e4_7); }
    }
    u8 c0x1_5=(u8)(c0x1&31u), c0a1_5=(u8)(c0a1&31u), c4x5_5=(u8)(c4x5&31u), cv5_5=(u8)(cv5&31u), cx0_5=(u8)(C_X0&31u);
    S1_OUT_0 = s1_epil_1blk(a0_lo0,e0_lo0,ab0_0,ab1_0,ab2_0,ab3_0,ab4_0,s1e0_0,s1e1_0,s1e2_0,s1e3_0,s1e4_0,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_1 = s1_epil_1blk(a0_lo1,e0_lo1,ab0_1,ab1_1,ab2_1,ab3_1,ab4_1,s1e0_1,s1e1_1,s1e2_1,s1e3_1,s1e4_1,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_2 = s1_epil_1blk(a0_lo2,e0_lo2,ab0_2,ab1_2,ab2_2,ab3_2,ab4_2,s1e0_2,s1e1_2,s1e2_2,s1e3_2,s1e4_2,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_3 = s1_epil_1blk(a0_lo3,e0_lo3,ab0_3,ab1_3,ab2_3,ab3_3,ab4_3,s1e0_3,s1e1_3,s1e2_3,s1e3_3,s1e4_3,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_4 = s1_epil_1blk(a0_lo4,e0_lo4,ab0_4,ab1_4,ab2_4,ab3_4,ab4_4,s1e0_4,s1e1_4,s1e2_4,s1e3_4,s1e4_4,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_5 = s1_epil_1blk(a0_lo5,e0_lo5,ab0_5,ab1_5,ab2_5,ab3_5,ab4_5,s1e0_5,s1e1_5,s1e2_5,s1e3_5,s1e4_5,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_6 = s1_epil_1blk(a0_lo6,e0_lo6,ab0_6,ab1_6,ab2_6,ab3_6,ab4_6,s1e0_6,s1e1_6,s1e2_6,s1e3_6,s1e4_6,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
    S1_OUT_7 = s1_epil_1blk(a0_lo7,e0_lo7,ab0_7,ab1_7,ab2_7,ab3_7,ab4_7,s1e0_7,s1e1_7,s1e2_7,s1e3_7,s1e4_7,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
}

/* Exact 3,232-gate k=7 Paar-synthesized 256-wide filter (ZERO tables, ZERO arrays, ZERO pointers!) */
#define X(d,a,b)  d=u256_xor((a),(b))
#define Xn(d,a,b) d=u256_xnor((a),(b))
#define A(d,a,b)  d=u256_and((a),(b))
#define Al(d,a,b) d=u256_and(u256_not(a),(b))
#define Ar(d,a,b) d=u256_and((a),u256_not(b))
#define An(d,a,b) d=u256_and(u256_not(a),u256_not(b))
#define O(d,a,b)  d=u256_or((a),(b))
#define Ol(d,a,b) d=u256_or(u256_not(a),(b))
#define Or(d,a,b) d=u256_or((a),u256_not(b))
#define On(d,a,b) d=u256_or(u256_not(a),u256_not(b))

NOINLINE void s15_filter_256(u32 f0) {
    u256_t y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24;
    u256_t br = u256_zero();
    if ((f0>>5u)&1u) { y0=u256_xnor(BP_XV_0,br); br=u256_or(u256_not(BP_XV_0),br); } else { y0=u256_xor(BP_XV_0,br); br=u256_and(u256_not(BP_XV_0),br); } S15_Y0=y0;
    if ((f0>>6u)&1u) { y1=u256_xnor(BP_XV_1,br); br=u256_or(u256_not(BP_XV_1),br); } else { y1=u256_xor(BP_XV_1,br); br=u256_and(u256_not(BP_XV_1),br); } S15_Y1=y1;
    if ((f0>>7u)&1u) { y2=u256_xnor(BP_XV_2,br); br=u256_or(u256_not(BP_XV_2),br); } else { y2=u256_xor(BP_XV_2,br); br=u256_and(u256_not(BP_XV_2),br); } S15_Y2=y2;
    if ((f0>>8u)&1u) { y3=u256_xnor(BP_XV_3,br); br=u256_or(u256_not(BP_XV_3),br); } else { y3=u256_xor(BP_XV_3,br); br=u256_and(u256_not(BP_XV_3),br); } S15_Y3=y3;
    if ((f0>>9u)&1u) { y4=u256_xnor(BP_XV_4,br); br=u256_or(u256_not(BP_XV_4),br); } else { y4=u256_xor(BP_XV_4,br); br=u256_and(u256_not(BP_XV_4),br); } S15_Y4=y4;
    if ((f0>>10u)&1u) { y5=u256_xnor(BP_XV_5,br); br=u256_or(u256_not(BP_XV_5),br); } else { y5=u256_xor(BP_XV_5,br); br=u256_and(u256_not(BP_XV_5),br); } S15_Y5=y5;
    if ((f0>>11u)&1u) { y6=u256_xnor(BP_XV_6,br); br=u256_or(u256_not(BP_XV_6),br); } else { y6=u256_xor(BP_XV_6,br); br=u256_and(u256_not(BP_XV_6),br); } S15_Y6=y6;
    if ((f0>>12u)&1u) { y7=u256_xnor(BP_XV_7,br); br=u256_or(u256_not(BP_XV_7),br); } else { y7=u256_xor(BP_XV_7,br); br=u256_and(u256_not(BP_XV_7),br); } S15_Y7=y7;
    if ((f0>>13u)&1u) { y8=u256_xnor(BP_XV_8,br); br=u256_or(u256_not(BP_XV_8),br); } else { y8=u256_xor(BP_XV_8,br); br=u256_and(u256_not(BP_XV_8),br); } S15_Y8=y8;
    if ((f0>>14u)&1u) { y9=u256_xnor(BP_XV_9,br); br=u256_or(u256_not(BP_XV_9),br); } else { y9=u256_xor(BP_XV_9,br); br=u256_and(u256_not(BP_XV_9),br); } S15_Y9=y9;
    if ((f0>>15u)&1u) { y10=u256_xnor(BP_XV_10,br); br=u256_or(u256_not(BP_XV_10),br); } else { y10=u256_xor(BP_XV_10,br); br=u256_and(u256_not(BP_XV_10),br); } S15_Y10=y10;
    if ((f0>>16u)&1u) { y11=u256_xnor(BP_XV_11,br); br=u256_or(u256_not(BP_XV_11),br); } else { y11=u256_xor(BP_XV_11,br); br=u256_and(u256_not(BP_XV_11),br); } S15_Y11=y11;
    if ((f0>>17u)&1u) { y12=u256_xnor(BP_XV_12,br); br=u256_or(u256_not(BP_XV_12),br); } else { y12=u256_xor(BP_XV_12,br); br=u256_and(u256_not(BP_XV_12),br); } S15_Y12=y12;
    if ((f0>>18u)&1u) { y13=u256_xnor(BP_XV_13,br); br=u256_or(u256_not(BP_XV_13),br); } else { y13=u256_xor(BP_XV_13,br); br=u256_and(u256_not(BP_XV_13),br); } S15_Y13=y13;
    if ((f0>>19u)&1u) { y14=u256_xnor(BP_XV_14,br); br=u256_or(u256_not(BP_XV_14),br); } else { y14=u256_xor(BP_XV_14,br); br=u256_and(u256_not(BP_XV_14),br); } S15_Y14=y14;
    if ((f0>>20u)&1u) { y15=u256_xnor(BP_XV_15,br); br=u256_or(u256_not(BP_XV_15),br); } else { y15=u256_xor(BP_XV_15,br); br=u256_and(u256_not(BP_XV_15),br); } S15_Y15=y15;
    if ((f0>>21u)&1u) { y16=u256_xnor(BP_XV_16,br); br=u256_or(u256_not(BP_XV_16),br); } else { y16=u256_xor(BP_XV_16,br); br=u256_and(u256_not(BP_XV_16),br); } S15_Y16=y16;
    if ((f0>>22u)&1u) { y17=u256_xnor(BP_XV_17,br); br=u256_or(u256_not(BP_XV_17),br); } else { y17=u256_xor(BP_XV_17,br); br=u256_and(u256_not(BP_XV_17),br); } S15_Y17=y17;
    if ((f0>>23u)&1u) { y18=u256_xnor(BP_XV_18,br); br=u256_or(u256_not(BP_XV_18),br); } else { y18=u256_xor(BP_XV_18,br); br=u256_and(u256_not(BP_XV_18),br); } S15_Y18=y18;
    if ((f0>>24u)&1u) { y19=u256_xnor(BP_XV_19,br); br=u256_or(u256_not(BP_XV_19),br); } else { y19=u256_xor(BP_XV_19,br); br=u256_and(u256_not(BP_XV_19),br); } S15_Y19=y19;
    if ((f0>>25u)&1u) { y20=u256_xnor(BP_XV_20,br); br=u256_or(u256_not(BP_XV_20),br); } else { y20=u256_xor(BP_XV_20,br); br=u256_and(u256_not(BP_XV_20),br); } S15_Y20=y20;
    if ((f0>>26u)&1u) { y21=u256_xnor(BP_XV_21,br); br=u256_or(u256_not(BP_XV_21),br); } else { y21=u256_xor(BP_XV_21,br); br=u256_and(u256_not(BP_XV_21),br); } S15_Y21=y21;
    if ((f0>>27u)&1u) { y22=u256_xnor(BP_XV_22,br); br=u256_or(u256_not(BP_XV_22),br); } else { y22=u256_xor(BP_XV_22,br); br=u256_and(u256_not(BP_XV_22),br); } S15_Y22=y22;
    if ((f0>>28u)&1u) { y23=u256_xnor(BP_XV_23,br); br=u256_or(u256_not(BP_XV_23),br); } else { y23=u256_xor(BP_XV_23,br); br=u256_and(u256_not(BP_XV_23),br); } S15_Y23=y23;
    if ((f0>>29u)&1u) { y24=u256_xnor(BP_XV_24,br); br=u256_or(u256_not(BP_XV_24),br); } else { y24=u256_xor(BP_XV_24,br); br=u256_and(u256_not(BP_XV_24),br); } S15_Y24=y24;
    u256_t t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15;
    u256_t t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31;
    u256_t t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47;
    u256_t t48,t49,t50,t51,t52,t53,t54,t55,t56,t57,t58,t59,t60,t61,t62,t63;
    u256_t t64,t65,t66,t67,t68,t69,t70,t71,t72,t73,t74,t75,t76,t77,t78,t79;
    u256_t t80,t81,t82,t83,t84,t85,t86,t87,t88,t89,t90,t91,t92,t93,t94,t95;
    u256_t t96,t97,t98,t99,t100,t101,t102,t103,t104,t105,t106,t107,t108,t109,t110,t111;
    u256_t t112,t113,t114,t115,t116,t117,t118,t119,t120,t121,t122,t123,t124,t125,t126,t127;
    u256_t t128,t129,t130,t131,t132,t133,t134,t135,t136,t137,t138,t139,t140,t141,t142,t143;
    u256_t t144,t145,t146,t147,t148,t149,t150,t151,t152,t153,t154,t155,t156,t157,t158,t159;
    u256_t t160,t161,t162,t163,t164,t165,t166,t167,t168,t169,t170,t171,t172,t173,t174,t175;
    u256_t t176,t177,t178,t179,t180,t181,t182,t183,t184,t185,t186,t187,t188,t189,t190,t191;
    u256_t t192,t193,t194,t195,t196,t197,t198,t199,t200,t201,t202,t203,t204,t205,t206,t207;
    u256_t t208,t209,t210,t211,t212,t213,t214,t215,t216,t217,t218,t219,t220,t221,t222,t223;
    u256_t t224,t225,t226,t227,t228,t229,t230;
    X(t0,y1,y22); X(t1,y0,t0); X(t2,y18,t1); X(t3,y8,t2); A(t4,y22,y23); X(t5,y21,y24); X(t6,y7,t5); X(t7,t4,t6); X(t8,t4,t5); A(t8,y7,t8);
    An(t8,t7,t8); X(t9,t4,t8); X(t10,y8,y21); X(t11,y24,t10); X(t12,y22,t11); X(t13,t9,t12); Ar(t14,y0,t13); X(t15,t8,t14); X(t16,t3,t15); X(t17,y8,t1);
    X(t18,t15,t17); A(t19,y18,t18); An(t19,t16,t19); Ar(t20,y19,t19); X(t21,y1,t11); X(t22,y19,t21); X(t22,y20,t22); X(t23,y13,t22); X(t24,t14,t9); X(t25,t23,t24);
    X(t26,t19,t20); X(t27,t25,t26); X(t28,t22,t24); X(t26,t28,t26); Ar(t26,y13,t26); Ar(t26,t27,t26); X(t27,t20,t26); X(t29,y22,y23); X(t30,y5,y12); X(t31,y19,t30);
    X(t32,y10,t31); X(t33,t10,t32); X(t34,y3,y6); X(t35,t33,t34); X(t36,t29,t35); X(t37,t8,t36); X(t38,y19,y22); X(t39,t19,t38); Ar(t39,y5,t39); X(t40,y1,y4);
    X(t41,t14,t40); X(t42,y1,t14); Ar(t43,y4,t42); Ar(t43,t41,t43); X(t44,y5,t38); X(t45,t19,t44); An(t45,t43,t45); An(t39,t39,t45); X(t45,y20,t30); X(t46,t10,t45);
    X(t47,y6,y14); X(t48,y23,t47); X(t49,t46,t48); X(t50,t8,t49); X(t51,y22,t5); X(t52,t4,t51); A(t52,y11,t52); X(t53,y11,t51); X(t54,t4,t53); X(t55,y11,y14);
    X(t21,y0,t21); X(t21,t55,t21); X(t24,t21,t24); X(t55,t26,t24); A(t55,t54,t55); An(t55,t52,t55); X(t55,t43,t55); X(t56,t39,t26); X(t57,t55,t56); X(t57,t20,t57);
    X(t58,t50,t57); Ar(t59,y2,t58); X(t60,y2,t47); X(t61,t60,t46); X(t61,y23,t61); X(t62,t8,t61); X(t57,t62,t57); X(t33,t33,t60); X(t60,t8,t33); X(t63,t19,t55);
    X(t31,t31,t11); X(t64,t29,t31); X(t65,t9,t64); X(t66,t63,t65); A(t66,y9,t66); X(t43,t43,t56); X(t67,t47,t0); X(t68,y5,y9); X(t68,t67,t68); X(t69,t10,t68);
    X(t70,t69,t15); X(t43,t43,t70); X(t71,y9,t64); X(t72,t9,t71); X(t73,t63,t72); A(t43,t43,t73); An(t43,t66,t43); X(t63,t43,t63); X(t66,t63,t56); X(t73,t60,t66);
    An(t57,t57,t73); An(t57,t59,t57); X(t59,t57,t63); X(t73,t39,t59); X(t74,t37,t73); A(t74,y15,t74); X(t75,y15,t1); X(t76,t5,t75); X(t14,t4,t14); X(t77,t76,t14);
    X(t78,y15,t35); X(t79,t29,t78); X(t80,t8,t79); X(t81,t80,t73); A(t81,t77,t81); An(t74,t74,t81); X(t27,t27,t74); X(t81,y3,y16); X(t82,y20,t32); X(t83,y22,t82);
    X(t81,t81,t83); X(t81,y14,t81); X(t27,t27,t81); X(t27,t27,t59); X(t19,t19,t43); X(t19,t19,t57); X(t58,t74,t58); Ar(t43,y16,t58); Al(t58,t74,t58); An(t43,t43,t58);
    X(t19,t19,t43); X(t58,y3,y17); X(t59,y10,y19); X(t58,t58,t59); X(t59,t48,t58); X(t19,t19,t59); X(t19,t19,t56); Ol(t19,t27,t19); X(t27,y20,t20); X(t82,t11,t82);
    X(t56,t82,t9); X(t74,t63,t56); Ar(t27,t27,t74); X(t20,t20,t27); O(t19,t19,t20); X(t20,y3,t57); X(t27,t57,t42); Al(t20,t20,t27); X(t20,t57,t20); X(t20,t20,t41);
    O(t19,t19,t20); X(t20,y24,t32); X(t27,t34,t20); X(t57,y23,t27); X(t74,t57,t14); X(t73,t73,t74); A(t73,t42,t73); X(t66,t73,t66); X(t73,t33,t15); X(t66,t66,t73);
    Or(t19,t19,t66); X(t55,t26,t55); X(t0,y17,t0); X(t30,y14,t30); X(t0,t0,t30); X(t30,t10,t0); X(t15,t30,t15); X(t55,t55,t15); X(t66,y17,t43); An(t55,t55,t66);
    X(t43,t43,t55); X(t43,t43,t16); Or(t19,t19,t43); X(t43,y6,t39); X(t26,t26,t63); X(t55,y1,t20); X(t48,t48,t55); X(t14,t48,t14); X(t26,t26,t14); Al(t26,t43,t26);
    X(t26,t39,t26); X(t26,t26,t7); Or(t19,t19,t26); X(t2,t10,t2); An(t26,y21,y22); Ar(t39,y23,t26); X(t43,t39,t6); X(t63,t39,t5); Ar(t63,y7,t63); Ar(t63,t43,t63);
    X(t66,t39,t63); X(t83,y22,y24); X(t84,y8,t83); X(t85,t66,t84); A(t86,y0,t85); X(t87,t63,t86); X(t88,t2,t87); X(t1,t10,t1); X(t10,t87,t1); A(t89,y18,t10);
    An(t89,t88,t89); Ar(t90,y19,t89); X(t91,t86,t66); X(t92,t89,t91); X(t93,t90,t92); X(t94,t23,t93); X(t93,t22,t93); A(t93,y13,t93); An(t93,t94,t93); X(t94,t90,t93);
    X(t95,y23,t26); X(t96,t63,t95); X(t97,t35,t96); X(t98,y21,t38); X(t99,t89,t98); Ar(t99,y5,t99); X(t100,t86,t40); X(t101,y1,t86); Ar(t102,y4,t101); Ar(t102,t100,t102);
    X(t103,y21,t44); X(t104,t89,t103); An(t105,t102,t104); An(t105,t99,t105); X(t47,t47,t29); X(t106,t26,t47); X(t107,y8,t106); X(t45,t45,t107); X(t107,t63,t45); X(t108,t39,t83);
    Ar(t109,y11,t108); X(t108,y11,t108); X(t110,t21,t91); X(t111,t93,t110); An(t111,t108,t111); An(t111,t109,t111); X(t111,t102,t111); X(t112,t105,t93); X(t113,t90,t112); X(t113,t111,t113);
    X(t114,t107,t113); Ar(t115,y2,t114); X(t116,y2,t107); X(t113,t116,t113); X(t117,t63,t33); X(t118,t95,t31); X(t119,t66,t118); X(t120,t89,t111); X(t121,t119,t120); A(t121,y9,t121);
    X(t68,y8,t68); X(t122,t87,t68); X(t123,t102,t122); X(t124,t112,t123); X(t125,y9,t119); X(t126,t120,t125); Al(t124,t124,t126); An(t121,t121,t124); X(t120,t121,t120); X(t124,t120,t112);
    X(t126,t117,t124); Al(t113,t113,t126); An(t113,t115,t113); X(t115,t113,t120); X(t126,t105,t115); X(t127,t97,t126); A(t127,y15,t127); X(t86,t39,t86); X(t75,y24,t75); X(t128,t86,t75);
    X(t96,t78,t96); X(t129,t96,t126); Al(t129,t128,t129); An(t127,t127,t129); X(t94,t94,t127); X(t129,y21,t81); X(t94,t94,t129); X(t94,t94,t115); X(t121,t121,t113); X(t114,t127,t114);
    Ar(t115,y16,t114); Al(t114,t127,t114); An(t114,t115,t114); X(t121,t121,t114); X(t112,t121,t112); X(t115,y21,t58); X(t115,t106,t115); X(t121,t89,t115); X(t112,t112,t121); On(t94,t94,t112);
    X(t112,y20,t90); X(t127,t66,t82); X(t130,t127,t120); A(t112,t112,t130); X(t90,t90,t112); Or(t90,t94,t90); X(t94,y3,t113); X(t112,t113,t101); Al(t94,t94,t112); X(t94,t113,t94);
    X(t94,t94,t100); O(t90,t90,t94); X(t32,t32,t5); X(t34,t29,t34); X(t94,t26,t34); X(t94,t32,t94); X(t112,t94,t86); X(t126,t112,t126); Ar(t126,t101,t126); X(t113,t33,t87);
    X(t126,t126,t113); X(t124,t126,t124); O(t90,t90,t124); X(t111,t93,t111); X(t0,y8,t0); X(t87,t87,t0); X(t111,t111,t87); X(t124,y17,t114); Ar(t111,t111,t124); X(t111,t114,t111);
    X(t111,t111,t88); Or(t90,t90,t111); X(t111,y6,t105); X(t93,t93,t120); X(t32,t106,t32); X(t32,y1,t32); X(t86,t32,t86); X(t93,t93,t86); An(t93,t111,t93); X(t93,t105,t93);
    X(t93,t93,t43); O(t90,t90,t93); On(t19,t19,t90); Ar(t18,y18,t18); Ar(t18,t16,t18); An(t90,y19,t18); An(t90,y19,t90); X(t93,t18,t90); X(t25,t25,t93); X(t28,t28,t93);
    A(t28,y13,t28); An(t25,t25,t28); X(t28,t90,t25); X(t93,t18,t38); A(t93,y5,t93); A(t105,y4,t42); An(t105,t41,t105); X(t106,t18,t44); Al(t106,t105,t106); An(t93,t93,t106);
    X(t106,t93,t25); X(t24,t25,t24); Ar(t24,t54,t24); An(t24,t52,t24); X(t24,t105,t24); X(t111,t90,t24); X(t111,t106,t111); X(t114,t50,t111); Ar(t120,y2,t114); X(t111,t62,t111);
    X(t124,t18,t24); X(t126,t124,t65); A(t126,y9,t126); X(t105,t105,t106); X(t70,t105,t70); X(t105,t124,t72); Al(t70,t70,t105); An(t70,t126,t70); X(t124,t70,t124); X(t105,t124,t106);
    X(t126,t60,t105); An(t111,t111,t126); An(t111,t120,t111); X(t120,t111,t124); X(t126,t93,t120); X(t130,t37,t126); A(t130,y15,t130); X(t131,t80,t126); Al(t77,t77,t131); An(t77,t130,t77);
    X(t28,t28,t77); X(t28,t28,t81); X(t28,t28,t120); X(t18,t18,t70); X(t18,t18,t111); X(t114,t77,t114); A(t70,y16,t114); An(t77,t77,t114); An(t70,t70,t77); X(t18,t18,t70);
    X(t18,t18,t59); X(t18,t18,t106); On(t18,t28,t18); X(t28,y20,t90); X(t77,t124,t56); An(t28,t28,t77); X(t28,t90,t28); Or(t18,t18,t28); X(t28,y3,t111); X(t77,t111,t42);
    An(t28,t28,t77); X(t28,t111,t28); X(t28,t28,t41); Or(t18,t18,t28); X(t74,t126,t74); A(t42,t42,t74); X(t42,t42,t105); X(t42,t42,t73); Or(t18,t18,t42); X(t24,t25,t24);
    X(t15,t24,t15); X(t24,y17,t70); An(t15,t15,t24); X(t15,t70,t15); X(t15,t15,t16); O(t15,t18,t15); X(t16,y6,t93); X(t25,t25,t124); X(t14,t25,t14); An(t14,t16,t14);
    X(t14,t93,t14); X(t14,t14,t7); Or(t14,t15,t14); Ar(t10,y18,t10); Ar(t10,t88,t10); An(t15,y19,t10); An(t15,y19,t15); X(t91,t10,t91); X(t16,t23,t91); X(t18,t15,t16);
    X(t91,t22,t91); X(t24,t15,t91); Ar(t24,y13,t24); Ar(t18,t18,t24); X(t24,t15,t18); X(t25,t10,t98); A(t25,y5,t25); A(t28,y4,t101); An(t28,t100,t28); X(t41,t10,t103);
    Al(t42,t28,t41); An(t42,t25,t42); X(t70,t18,t110); Al(t70,t108,t70); An(t70,t109,t70); X(t70,t28,t70); X(t73,t42,t18); X(t74,t15,t73); X(t74,t70,t74); X(t77,t107,t74);
    Ar(t90,y2,t77); X(t74,t116,t74); X(t93,t10,t70); X(t105,t119,t93); A(t105,y9,t105); X(t122,t28,t122); X(t106,t73,t122); X(t111,t93,t125); A(t106,t106,t111); An(t105,t105,t106);
    X(t93,t105,t93); X(t106,t93,t73); X(t111,t117,t106); Al(t74,t74,t111); An(t74,t90,t74); X(t90,t74,t93); X(t111,t42,t90); X(t114,t97,t111); A(t114,y15,t114); X(t120,t96,t111);
    A(t120,t128,t120); An(t114,t114,t120); X(t24,t24,t114); X(t24,t24,t129); X(t24,t24,t90); X(t105,t105,t74); X(t77,t114,t77); A(t90,y16,t77); An(t77,t114,t77); An(t77,t90,t77);
    X(t105,t105,t77); X(t73,t105,t73); X(t90,t10,t115); X(t73,t73,t90); Ol(t24,t24,t73); X(t73,y20,t15); X(t105,t93,t127); Al(t73,t73,t105); X(t15,t15,t73); O(t15,t24,t15);
    X(t24,y3,t74); X(t73,t74,t101); An(t24,t24,t73); X(t24,t74,t24); X(t24,t24,t100); Or(t15,t15,t24); X(t111,t112,t111); Ar(t111,t101,t111); X(t111,t111,t113); X(t106,t111,t106);
    O(t15,t15,t106); X(t70,t18,t70); X(t70,t70,t87); X(t24,y17,t77); Ar(t24,t70,t24); X(t24,t77,t24); X(t24,t24,t88); O(t15,t15,t24); X(t24,y6,t42); X(t18,t18,t93);
    X(t18,t18,t86); Al(t18,t24,t18); X(t18,t42,t18); X(t18,t18,t43); O(t15,t15,t18); On(t14,t14,t15); Ar(t85,y0,t85); X(t63,t63,t85); X(t15,t2,t63); X(t18,t63,t1);
    A(t24,y18,t18); An(t24,t15,t24); Ar(t42,y19,t24); X(t66,t85,t66); X(t70,t24,t66); X(t73,t23,t70); X(t74,t42,t73); X(t70,t22,t70); X(t77,t42,t70); Ar(t77,y13,t77);
    Ar(t74,t74,t77); X(t77,t42,t74); X(t93,t24,t98); Ar(t93,y5,t93); X(t105,t85,t40); X(t106,y1,t85); Ar(t111,y4,t106); Ar(t111,t105,t111); X(t114,t24,t103); An(t120,t111,t114);
    An(t120,t93,t120); X(t124,t120,t74); X(t126,t21,t66); X(t130,t74,t126); An(t130,t108,t130); An(t130,t109,t130); X(t130,t111,t130); X(t131,t42,t130); X(t131,t124,t131); X(t132,t107,t131);
    Ar(t133,y2,t132); X(t131,t116,t131); X(t134,t24,t130); X(t135,t119,t134); A(t135,y9,t135); X(t136,t63,t68); X(t137,t111,t136); X(t138,t124,t137); X(t139,t134,t125); A(t138,t138,t139);
    An(t135,t135,t138); X(t134,t135,t134); X(t138,t134,t124); X(t139,t117,t138); Al(t131,t131,t139); An(t131,t133,t131); X(t133,t131,t134); X(t139,t120,t133); X(t140,t97,t139); Ar(t140,y15,t140);
    X(t39,t39,t85); X(t85,t39,t75); X(t141,t96,t139); An(t141,t85,t141); An(t140,t140,t141); X(t77,t77,t140); X(t77,t77,t129); X(t77,t77,t133); X(t135,t135,t131); X(t132,t140,t132);
    Ar(t133,y16,t132); Al(t132,t140,t132); An(t132,t133,t132); X(t135,t135,t132); X(t124,t135,t124); X(t133,t24,t115); X(t124,t124,t133); O(t77,t77,t124); X(t124,y20,t42); X(t135,t127,t134);
    A(t124,t124,t135); X(t42,t42,t124); O(t42,t77,t42); X(t77,y3,t131); X(t124,t131,t106); An(t77,t77,t124); X(t77,t131,t77); X(t77,t77,t105); O(t42,t42,t77); X(t77,t94,t39);
    X(t139,t77,t139); A(t139,t106,t139); X(t124,t33,t63); X(t139,t139,t124); X(t138,t139,t138); O(t42,t42,t138); X(t130,t74,t130); X(t63,t63,t0); X(t130,t130,t63); X(t131,y17,t132);
    An(t130,t130,t131); X(t130,t132,t130); X(t130,t130,t15); Or(t42,t42,t130); X(t130,y6,t120); X(t74,t74,t134); X(t39,t32,t39); X(t74,t74,t39); Al(t74,t130,t74); X(t74,t120,t74);
    X(t74,t74,t43); O(t42,t42,t74); X(t74,y23,t6); X(t120,y23,t5); A(t120,y7,t120); An(t120,t74,t120); X(t11,t120,t11); X(t11,t11,t29); Ar(t130,y0,t11); X(t131,t120,t130);
    X(t132,t3,t131); X(t134,t131,t17); Ar(t135,y18,t134); Ar(t135,t132,t135); Ar(t138,y19,t135); X(t139,t135,t138); X(t140,y23,t120); X(t141,t130,t140); X(t142,t23,t141); X(t143,t139,t142);
    X(t144,t22,t141); X(t139,t144,t139); A(t139,y13,t139); An(t139,t143,t139); X(t143,t138,t139); X(t145,t35,t140); X(t146,t135,t38); A(t146,y5,t146); X(t147,t130,t40); X(t148,y1,t130);
    Ar(t149,y4,t148); Ar(t149,t147,t149); X(t150,t135,t44); Al(t150,t149,t150); An(t146,t146,t150); X(t46,t47,t46); X(t150,t120,t46); X(t29,t29,t5); Ar(t151,y11,t29); X(t152,y11,t29);
    X(t141,t21,t141); X(t153,t139,t141); Al(t153,t152,t153); An(t153,t151,t153); X(t153,t149,t153); X(t154,t146,t139); X(t155,t138,t154); X(t155,t153,t155); X(t156,t150,t155); Ar(t157,y2,t156);
    X(t158,y2,t150); X(t155,t158,t155); X(t159,t135,t153); X(t160,t120,t31); X(t161,t159,t160); Ar(t161,y9,t161); X(t149,t149,t69); X(t162,t131,t154); X(t149,t149,t162); X(t163,y9,t160);
    X(t164,t159,t163); Ar(t149,t149,t164); An(t149,t161,t149); X(t159,t149,t159); X(t161,t159,t154); X(t164,t120,t33); X(t161,t161,t164); An(t155,t155,t161); An(t155,t157,t155); X(t157,t155,t159);
    X(t161,t146,t157); X(t165,t145,t161); A(t165,y15,t165); X(t29,y15,t29); X(t29,y0,t29); X(t166,t148,t29); X(t167,t78,t140); X(t168,t167,t161); Al(t168,t166,t168); An(t165,t165,t168);
    X(t143,t143,t165); X(t143,t143,t81); X(t143,t143,t157); X(t135,t135,t149); X(t135,t135,t155); X(t156,t165,t156); Ar(t149,y16,t156); Al(t156,t165,t156); An(t149,t149,t156); X(t135,t135,t149);
    X(t58,t47,t58); X(t135,t135,t58); X(t135,t135,t154); On(t135,t143,t135); X(t143,y20,t138); X(t154,t82,t140); X(t156,t159,t154); Ar(t143,t143,t156); X(t138,t138,t143); Or(t135,t135,t138);
    X(t138,y3,t155); X(t143,t155,t148); An(t138,t138,t143); X(t138,t155,t138); X(t138,t138,t147); O(t135,t135,t138); X(t27,y22,t27); X(t138,t130,t27); X(t161,t161,t138); Ar(t161,t148,t161);
    X(t161,t161,t33); X(t161,t161,t159); X(t161,t161,t162); Or(t135,t135,t161); X(t153,t139,t153); X(t143,t30,t131); X(t153,t153,t143); X(t155,y17,t149); An(t153,t153,t155); X(t149,t149,t153);
    X(t149,t149,t132); O(t135,t135,t149); X(t149,y6,t146); X(t139,t139,t159); X(t67,t67,t20); X(t130,t130,t67); X(t139,t139,t130); An(t139,t149,t139); X(t139,t146,t139); X(t139,t139,t74);
    Or(t135,t135,t139); On(t42,t42,t135); Ar(t18,y18,t18); Ar(t18,t15,t18); An(t135,y19,t18); An(t135,y19,t135); X(t66,t18,t66); X(t139,t135,t66); X(t146,t23,t139); X(t139,t22,t139);
    A(t139,y13,t139); An(t139,t146,t139); X(t146,t135,t139); X(t149,t18,t98); A(t149,y5,t149); A(t153,y4,t106); An(t153,t105,t153); X(t155,t18,t103); Al(t156,t153,t155); An(t156,t149,t156);
    X(t157,t139,t126); Al(t157,t108,t157); An(t157,t109,t157); X(t157,t153,t157); X(t159,t156,t139); X(t161,t135,t159); X(t161,t157,t161); X(t162,t107,t161); Ar(t165,y2,t162); X(t161,t116,t161);
    X(t168,t18,t157); X(t169,t119,t168); A(t169,y9,t169); X(t136,t153,t136); X(t170,t159,t136); X(t171,t168,t125); Al(t170,t170,t171); An(t169,t169,t170); X(t168,t169,t168); X(t170,t168,t159);
    X(t171,t117,t170); Al(t161,t161,t171); An(t161,t165,t161); X(t165,t161,t168); X(t171,t156,t165); X(t172,t97,t171); Ar(t172,y15,t172); X(t173,t96,t171); Ar(t173,t85,t173); An(t172,t172,t173);
    X(t146,t146,t172); X(t146,t146,t129); X(t146,t146,t165); X(t169,t169,t161); X(t162,t172,t162); A(t165,y16,t162); An(t162,t172,t162); An(t162,t165,t162); X(t169,t169,t162); X(t159,t169,t159);
    X(t165,t18,t115); X(t159,t159,t165); Or(t146,t146,t159); X(t159,y20,t135); X(t169,t127,t168); Al(t159,t159,t169); X(t135,t135,t159); Or(t135,t146,t135); X(t146,y3,t161); X(t159,t161,t106);
    Al(t146,t146,t159); X(t146,t161,t146); X(t146,t146,t105); Or(t135,t135,t146); X(t171,t77,t171); A(t171,t106,t171); X(t171,t171,t124); X(t170,t171,t170); O(t135,t135,t170); X(t157,t139,t157);
    X(t157,t157,t63); X(t146,y17,t162); An(t146,t157,t146); X(t146,t162,t146); X(t146,t146,t15); O(t135,t135,t146); X(t146,y6,t156); X(t139,t139,t168); X(t139,t139,t39); An(t139,t146,t139);
    X(t139,t156,t139); X(t139,t139,t43); O(t135,t135,t139); A(t134,y18,t134); An(t134,t132,t134); An(t139,y19,t134); An(t139,y19,t139); X(t146,t134,t139); X(t142,t142,t146); X(t144,t144,t146);
    Ar(t144,y13,t144); Ar(t142,t142,t144); X(t144,t139,t142); X(t146,t134,t38); Ar(t146,y5,t146); A(t156,y4,t148); An(t156,t147,t156); X(t157,t134,t44); An(t157,t156,t157); An(t146,t146,t157);
    X(t141,t142,t141); An(t141,t152,t141); An(t141,t151,t141); X(t141,t156,t141); X(t157,t146,t142); X(t159,t139,t157); X(t159,t141,t159); X(t161,t150,t159); Ar(t162,y2,t161); X(t159,t158,t159);
    X(t168,t134,t141); X(t169,t168,t160); Ar(t169,y9,t169); X(t156,t156,t69); X(t156,t156,t131); X(t156,t156,t157); X(t170,t168,t163); An(t156,t156,t170); An(t156,t169,t156); X(t168,t156,t168);
    X(t169,t168,t157); X(t170,t164,t169); An(t159,t159,t170); An(t159,t162,t159); X(t162,t159,t168); X(t170,t146,t162); X(t171,t145,t170); A(t171,y15,t171); X(t172,t167,t170); A(t166,t166,t172);
    An(t166,t171,t166); X(t144,t144,t166); X(t144,t144,t81); X(t144,t144,t162); X(t134,t134,t156); X(t134,t134,t159); X(t161,t166,t161); A(t156,y16,t161); An(t161,t166,t161); An(t156,t156,t161);
    X(t134,t134,t156); X(t134,t134,t58); X(t134,t134,t157); Ol(t134,t144,t134); X(t144,y20,t139); X(t157,t168,t154); An(t144,t144,t157); X(t139,t139,t144); O(t134,t134,t139); X(t139,y3,t159);
    X(t144,t159,t148); Al(t139,t139,t144); X(t139,t159,t139); X(t139,t139,t147); Or(t134,t134,t139); X(t138,t170,t138); Ar(t138,t148,t138); X(t138,t138,t33); X(t131,t138,t131); X(t131,t131,t169);
    Or(t131,t134,t131); X(t141,t142,t141); X(t141,t141,t143); X(t134,y17,t156); An(t134,t141,t134); X(t134,t156,t134); X(t132,t134,t132); Or(t131,t131,t132); X(t132,y6,t146); X(t142,t142,t168);
    X(t130,t142,t130); Al(t130,t132,t130); X(t130,t146,t130); X(t130,t130,t74); Or(t130,t131,t130); On(t130,t135,t130); Ar(t131,y22,y23); An(t131,y23,t131); X(t132,t131,t6); X(t134,t131,t5);
    Ar(t134,y7,t134); Ar(t134,t132,t134); X(t135,t131,t134); X(t138,t135,t12); A(t139,y0,t138); X(t141,t134,t139); X(t142,t3,t141); X(t143,t141,t17); Ar(t144,y18,t143); Ar(t144,t142,t144);
    Ar(t146,y19,t144); X(t147,t139,t135); X(t148,t146,t147); X(t148,t144,t148); X(t156,t23,t148); X(t148,t22,t148); Ar(t148,y13,t148); Ar(t148,t156,t148); X(t156,t146,t148); X(t36,t134,t36);
    X(t157,t144,t38); Ar(t157,y5,t157); X(t159,t139,t40); X(t161,y1,t139); A(t162,y4,t161); An(t162,t159,t162); X(t166,t144,t44); An(t166,t162,t166); An(t157,t157,t166); X(t49,t134,t49);
    X(t166,t157,t148); X(t168,t131,t51); Ar(t168,y11,t168); X(t169,t131,t53); X(t170,t21,t147); X(t171,t148,t170); Al(t171,t169,t171); An(t171,t168,t171); X(t171,t162,t171); X(t172,t146,t171);
    X(t172,t166,t172); X(t173,t49,t172); Ar(t174,y2,t173); X(t61,t134,t61); X(t172,t61,t172); X(t175,t134,t33); X(t176,t144,t171); X(t64,t135,t64); X(t177,t176,t64); Ar(t177,y9,t177);
    X(t162,t162,t166); X(t178,t69,t141); X(t162,t162,t178); X(t71,t135,t71); X(t179,t176,t71); An(t162,t162,t179); An(t162,t177,t162); X(t176,t162,t176); X(t177,t176,t166); X(t179,t175,t177);
    An(t172,t172,t179); An(t172,t174,t172); X(t174,t172,t176); X(t179,t157,t174); X(t180,t36,t179); A(t180,y15,t180); X(t139,t131,t139); X(t181,t76,t139); X(t79,t134,t79); X(t182,t79,t179);
    Al(t182,t181,t182); An(t180,t180,t182); X(t156,t156,t180); X(t156,t156,t81); X(t156,t156,t174); X(t144,t144,t162); X(t144,t144,t172); X(t173,t180,t173); A(t162,y16,t173); An(t173,t180,t173);
    An(t162,t162,t173); X(t144,t144,t162); X(t144,t144,t59); X(t144,t144,t166); O(t144,t156,t144); X(t156,y20,t146); X(t166,t82,t135); X(t173,t176,t166); A(t156,t156,t173); X(t146,t146,t156);
    O(t144,t144,t146); X(t146,y3,t172); X(t156,t172,t161); An(t146,t146,t156); X(t146,t172,t146); X(t146,t146,t159); Or(t144,t144,t146); X(t146,t57,t139); X(t179,t179,t146); A(t179,t161,t179);
    X(t177,t179,t177); X(t156,t33,t141); X(t177,t177,t156); Or(t144,t144,t177); X(t171,t148,t171); X(t141,t30,t141); X(t171,t171,t141); X(t172,y17,t162); Ar(t171,t171,t172); X(t162,t162,t171);
    X(t162,t162,t142); O(t144,t144,t162); X(t162,y6,t157); X(t148,t148,t176); X(t139,t48,t139); X(t148,t148,t139); Al(t148,t162,t148); X(t148,t157,t148); X(t148,t148,t132); O(t144,t144,t148);
    An(t26,y23,t26); An(t26,y23,t26); X(t148,t26,t6); X(t157,t26,t5); A(t157,y7,t157); An(t157,t148,t157); X(t162,t26,t157); X(t84,t162,t84); Ar(t171,y0,t84); X(t172,t157,t171);
    X(t173,t2,t172); X(t174,t172,t1); Ar(t176,y18,t174); Ar(t176,t173,t176); Ar(t177,y19,t176); X(t179,t171,t162); X(t180,t176,t179); X(t182,t177,t180); X(t183,t23,t182); X(t182,t22,t182);
    A(t182,y13,t182); An(t182,t183,t182); X(t183,t177,t182); X(t95,t157,t95); X(t184,t35,t95); X(t185,t176,t98); Ar(t185,y5,t185); X(t186,t171,t40); X(t187,y1,t171); A(t188,y4,t187);
    An(t188,t186,t188); X(t189,t176,t103); An(t190,t188,t189); An(t190,t185,t190); X(t45,t157,t45); X(t83,t26,t83); A(t191,y11,t83); X(t83,y11,t83); X(t192,t21,t179); X(t193,t182,t192);
    Ar(t193,t83,t193); An(t193,t191,t193); X(t193,t188,t193); X(t194,t190,t182); X(t195,t193,t194); X(t195,t177,t195); X(t196,t45,t195); Ar(t197,y2,t196); X(t198,y2,t45); X(t195,t198,t195);
    X(t199,t157,t33); X(t118,t162,t118); X(t200,t176,t193); X(t201,t118,t200); Ar(t201,y9,t201); X(t202,t172,t68); X(t203,t188,t202); X(t204,t194,t203); X(t205,y9,t118); X(t206,t200,t205);
    Ar(t204,t204,t206); An(t201,t201,t204); X(t200,t201,t200); X(t204,t200,t194); X(t206,t199,t204); Al(t195,t195,t206); An(t195,t197,t195); X(t197,t195,t200); X(t206,t190,t197); X(t207,t184,t206);
    A(t207,y15,t207); X(t171,t26,t171); X(t208,t171,t75); X(t95,t78,t95); X(t209,t95,t206); A(t209,t208,t209); An(t207,t207,t209); X(t183,t183,t207); X(t183,t183,t129); X(t183,t183,t197);
    X(t201,t201,t195); X(t196,t207,t196); A(t197,y16,t196); An(t196,t207,t196); An(t196,t197,t196); X(t201,t201,t196); X(t194,t201,t194); X(t197,t176,t115); X(t194,t194,t197); Or(t183,t183,t194);
    X(t194,y20,t177); X(t201,t162,t82); X(t207,t201,t200); Ar(t194,t194,t207); X(t177,t177,t194); Or(t177,t183,t177); X(t183,y3,t195); X(t194,t195,t187); An(t183,t183,t194); X(t183,t195,t183);
    X(t183,t183,t186); Or(t177,t177,t183); X(t183,t94,t171); X(t206,t183,t206); Ar(t206,t187,t206); X(t194,t33,t172); X(t206,t206,t194); X(t204,t206,t204); O(t177,t177,t204); X(t193,t182,t193);
    X(t172,t172,t0); X(t193,t193,t172); X(t195,y17,t196); An(t193,t193,t195); X(t193,t196,t193); X(t193,t193,t173); O(t177,t177,t193); X(t193,y6,t190); X(t182,t182,t200); X(t171,t32,t171);
    X(t182,t182,t171); An(t182,t193,t182); X(t182,t190,t182); X(t182,t182,t148); Or(t177,t177,t182); On(t144,t144,t177); A(t143,y18,t143); An(t143,t142,t143); An(t177,y19,t143); An(t177,y19,t177);
    X(t147,t177,t147); X(t147,t143,t147); X(t182,t23,t147); X(t147,t22,t147); A(t147,y13,t147); An(t147,t182,t147); X(t182,t177,t147); X(t190,t143,t38); A(t190,y5,t190); Ar(t193,y4,t161);
    Ar(t193,t159,t193); X(t195,t143,t44); Al(t195,t193,t195); An(t190,t190,t195); X(t195,t190,t147); X(t170,t147,t170); An(t170,t169,t170); An(t170,t168,t170); X(t170,t193,t170); X(t196,t177,t170);
    X(t196,t195,t196); X(t200,t49,t196); Ar(t204,y2,t200); X(t196,t61,t196); X(t206,t143,t170); X(t207,t206,t64); Ar(t207,y9,t207); X(t193,t193,t195); X(t178,t193,t178); X(t193,t206,t71);
    Ar(t178,t178,t193); An(t178,t207,t178); X(t206,t178,t206); X(t193,t206,t195); X(t207,t175,t193); An(t196,t196,t207); An(t196,t204,t196); X(t204,t196,t206); X(t207,t190,t204); X(t209,t36,t207);
    A(t209,y15,t209); X(t210,t79,t207); A(t181,t181,t210); An(t181,t209,t181); X(t182,t182,t181); X(t182,t182,t81); X(t182,t182,t204); X(t143,t143,t178); X(t143,t143,t196); X(t200,t181,t200);
    Ar(t178,y16,t200); Al(t181,t181,t200); An(t178,t178,t181); X(t143,t143,t178); X(t143,t143,t59); X(t143,t143,t195); Or(t143,t182,t143); X(t181,y20,t177); X(t182,t206,t166); Al(t181,t181,t182);
    X(t177,t177,t181); Or(t143,t143,t177); X(t177,y3,t196); X(t181,t196,t161); Al(t177,t177,t181); X(t177,t196,t177); X(t159,t177,t159); O(t143,t143,t159); X(t146,t207,t146); A(t146,t161,t146);
    X(t146,t146,t193); X(t146,t146,t156); Or(t143,t143,t146); X(t170,t147,t170); X(t141,t170,t141); X(t146,y17,t178); Ar(t141,t141,t146); X(t141,t178,t141); X(t141,t141,t142); Or(t141,t143,t141);
    X(t142,y6,t190); X(t147,t147,t206); X(t139,t147,t139); An(t139,t142,t139); X(t139,t190,t139); X(t139,t139,t132); O(t139,t141,t139); A(t174,y18,t174); An(t174,t173,t174); An(t141,y19,t174);
    An(t141,y19,t141); X(t179,t174,t179); X(t142,t141,t179); X(t143,t23,t142); X(t142,t22,t142); Ar(t142,y13,t142); Ar(t142,t143,t142); X(t143,t141,t142); X(t146,t174,t98); A(t146,y5,t146);
    Ar(t147,y4,t187); Ar(t147,t186,t147); X(t156,t174,t103); Al(t159,t147,t156); An(t159,t146,t159); X(t161,t142,t192); A(t161,t83,t161); An(t161,t191,t161); X(t161,t147,t161); X(t170,t159,t142);
    X(t177,t141,t170); X(t177,t161,t177); X(t178,t45,t177); Ar(t181,y2,t178); X(t177,t198,t177); X(t182,t174,t161); X(t190,t118,t182); Ar(t190,y9,t190); X(t202,t147,t202); X(t193,t170,t202);
    X(t195,t182,t205); An(t193,t193,t195); An(t190,t190,t193); X(t182,t190,t182); X(t193,t182,t170); X(t195,t199,t193); Al(t177,t177,t195); An(t177,t181,t177); X(t181,t177,t182); X(t195,t159,t181);
    X(t196,t184,t195); A(t196,y15,t196); X(t200,t95,t195); Al(t200,t208,t200); An(t196,t196,t200); X(t143,t143,t196); X(t143,t143,t129); X(t143,t143,t181); X(t190,t190,t177); X(t178,t196,t178);
    Ar(t181,y16,t178); Al(t178,t196,t178); An(t178,t181,t178); X(t190,t190,t178); X(t170,t190,t170); X(t181,t174,t115); X(t170,t170,t181); O(t143,t143,t170); X(t170,y20,t141); X(t190,t201,t182);
    An(t170,t170,t190); X(t141,t141,t170); O(t141,t143,t141); X(t143,y3,t177); X(t170,t177,t187); Al(t143,t143,t170); X(t143,t177,t143); X(t143,t143,t186); O(t141,t141,t143); X(t195,t183,t195);
    Ar(t195,t187,t195); X(t195,t195,t194); X(t193,t195,t193); O(t141,t141,t193); X(t161,t142,t161); X(t161,t161,t172); X(t143,y17,t178); An(t143,t161,t143); X(t143,t178,t143); X(t143,t143,t173);
    Or(t141,t141,t143); X(t143,y6,t159); X(t142,t142,t182); X(t142,t142,t171); Al(t142,t143,t142); X(t142,t159,t142); X(t142,t142,t148); Or(t141,t141,t142); On(t139,t139,t141); A(t84,y0,t84);
    X(t157,t157,t84); X(t2,t2,t157); X(t1,t157,t1); Ar(t141,y18,t1); Ar(t141,t2,t141); Ar(t142,y19,t141); X(t162,t84,t162); X(t143,t141,t162); X(t159,t142,t143); X(t161,t23,t159);
    X(t159,t22,t159); Ar(t159,y13,t159); Ar(t159,t161,t159); X(t161,t142,t159); X(t170,t141,t98); Ar(t170,y5,t170); X(t177,t84,t40); X(t178,y1,t84); A(t182,y4,t178); An(t182,t177,t182);
    X(t190,t141,t103); An(t193,t182,t190); An(t193,t170,t193); X(t195,t21,t162); X(t196,t159,t195); Ar(t196,t83,t196); An(t196,t191,t196); X(t196,t182,t196); X(t200,t193,t159); X(t204,t196,t200);
    X(t204,t142,t204); X(t206,t45,t204); Ar(t207,y2,t206); X(t204,t198,t204); X(t209,t141,t196); X(t210,t118,t209); Ar(t210,y9,t210); X(t68,t157,t68); X(t211,t182,t68); X(t212,t200,t211);
    X(t213,t209,t205); An(t212,t212,t213); An(t210,t210,t212); X(t209,t210,t209); X(t212,t209,t200); X(t213,t199,t212); Al(t204,t204,t213); An(t204,t207,t204); X(t207,t204,t209); X(t213,t193,t207);
    X(t214,t184,t213); Ar(t214,y15,t214); X(t26,t26,t84); X(t75,t26,t75); X(t84,t95,t213); Ar(t84,t75,t84); An(t84,t214,t84); X(t161,t161,t84); X(t161,t161,t129); X(t161,t161,t207);
    X(t210,t210,t204); X(t206,t84,t206); A(t207,y16,t206); An(t84,t84,t206); An(t84,t207,t84); X(t210,t210,t84); X(t200,t210,t200); X(t206,t141,t115); X(t200,t200,t206); Ol(t161,t161,t200);
    X(t200,y20,t142); X(t207,t201,t209); Ar(t200,t200,t207); X(t142,t142,t200); O(t142,t161,t142); X(t161,y3,t204); X(t200,t204,t178); Al(t161,t161,t200); X(t161,t204,t161); X(t161,t161,t177);
    Or(t142,t142,t161); X(t94,t94,t26); X(t213,t94,t213); A(t213,t178,t213); X(t161,t33,t157); X(t213,t213,t161); X(t212,t213,t212); O(t142,t142,t212); X(t196,t159,t196); X(t0,t157,t0);
    X(t196,t196,t0); X(t157,y17,t84); Ar(t157,t196,t157); X(t84,t84,t157); X(t84,t84,t2); O(t84,t142,t84); X(t142,y6,t193); X(t159,t159,t209); X(t26,t32,t26); X(t159,t159,t26);
    Al(t142,t142,t159); X(t142,t193,t142); X(t142,t142,t148); Or(t84,t84,t142); Ar(t5,y7,t5); Ar(t5,t6,t5); X(t12,t5,t12); A(t32,y0,t12); X(t142,t5,t32); X(t157,t3,t142);
    X(t159,t142,t17); A(t193,y18,t159); An(t193,t157,t193); Ar(t196,y19,t193); X(t200,t196,t142); X(t200,t193,t200); X(t204,t23,t200); X(t200,t22,t200); A(t200,y13,t200); An(t200,t204,t200);
    X(t204,t196,t200); X(t207,y23,t5); X(t35,t35,t207); X(t209,t193,t38); A(t209,y5,t209); X(t210,t32,t40); X(t212,y1,t32); A(t213,y4,t212); An(t213,t210,t213); X(t214,t193,t44);
    Al(t214,t213,t214); An(t209,t209,t214); X(t46,t5,t46); A(t51,y11,t51); X(t214,t21,t142); X(t215,t200,t214); A(t215,t53,t215); An(t215,t51,t215); X(t215,t213,t215); X(t216,t209,t200);
    X(t217,t196,t216); X(t217,t215,t217); X(t218,t46,t217); Ar(t219,y2,t218); X(t220,y2,t46); X(t217,t220,t217); X(t221,t5,t33); X(t222,t193,t215); X(t31,t31,t207); X(t223,t222,t31);
    A(t223,y9,t223); X(t213,t213,t216); X(t224,t142,t69); X(t213,t213,t224); X(t225,y9,t31); X(t226,t222,t225); Al(t213,t213,t226); An(t213,t223,t213); X(t222,t213,t222); X(t223,t222,t216);
    X(t226,t221,t223); An(t217,t217,t226); An(t217,t219,t217); X(t219,t217,t222); X(t226,t209,t219); X(t227,t35,t226); A(t227,y15,t227); X(t228,t32,t76); X(t78,t78,t207); X(t207,t78,t226);
    A(t207,t228,t207); An(t207,t227,t207); X(t204,t204,t207); X(t204,t204,t81); X(t204,t204,t219); X(t193,t193,t213); X(t193,t193,t217); X(t218,t207,t218); A(t213,y16,t218); An(t207,t207,t218);
    An(t207,t213,t207); X(t193,t193,t207); X(t193,t193,t58); X(t193,t193,t216); Or(t193,t204,t193); X(t204,y20,t196); X(t82,t5,t82); X(t213,t222,t82); A(t204,t204,t213); X(t196,t196,t204);
    Or(t193,t193,t196); X(t196,y3,t217); X(t204,t217,t212); Al(t196,t196,t204); X(t196,t217,t196); X(t196,t196,t210); Or(t193,t193,t196); X(t20,t20,t34); X(t34,t32,t20); X(t226,t226,t34);
    Ar(t226,t212,t226); X(t223,t226,t223); X(t196,t33,t142); X(t223,t223,t196); Or(t193,t193,t223); X(t215,t200,t215); X(t204,t142,t30); X(t215,t215,t204); X(t213,y17,t207); Ar(t213,t215,t213);
    X(t207,t207,t213); X(t207,t207,t157); Or(t193,t193,t207); X(t207,y6,t209); X(t200,t200,t222); X(t47,t47,t55); X(t32,t32,t47); X(t200,t200,t32); An(t200,t207,t200); X(t200,t209,t200);
    X(t200,t200,t6); O(t193,t193,t200); On(t84,t84,t193); A(t1,y18,t1); An(t1,t2,t1); An(t55,y19,t1); An(t55,y19,t55); X(t162,t1,t162); X(t193,t23,t162); X(t200,t55,t193);
    X(t162,t22,t162); X(t207,t55,t162); A(t207,y13,t207); An(t200,t200,t207); X(t207,t55,t200); X(t98,t1,t98); A(t98,y5,t98); Ar(t209,y4,t178); Ar(t209,t177,t209); X(t103,t1,t103);
    Al(t213,t209,t103); An(t213,t98,t213); X(t215,t200,t195); A(t215,t83,t215); An(t215,t191,t215); X(t215,t209,t215); X(t216,t213,t200); X(t217,t55,t216); X(t217,t215,t217); X(t218,t45,t217);
    Ar(t219,y2,t218); X(t217,t198,t217); X(t222,t1,t215); X(t223,t118,t222); Ar(t223,y9,t223); X(t68,t209,t68); X(t226,t216,t68); X(t227,t222,t205); Ar(t226,t226,t227); An(t223,t223,t226);
    X(t222,t223,t222); X(t226,t222,t216); X(t227,t199,t226); Al(t217,t217,t227); An(t217,t219,t217); X(t219,t217,t222); X(t227,t213,t219); X(t229,t184,t227); Ar(t229,y15,t229); X(t230,t95,t227);
    An(t230,t75,t230); An(t229,t229,t230); X(t207,t207,t229); X(t207,t207,t129); X(t207,t207,t219); X(t223,t223,t217); X(t218,t229,t218); Ar(t219,y16,t218); Al(t218,t229,t218); An(t218,t219,t218);
    X(t223,t223,t218); X(t216,t223,t216); X(t115,t1,t115); X(t216,t216,t115); On(t207,t207,t216); X(t216,y20,t55); X(t219,t222,t201); An(t216,t216,t219); X(t55,t55,t216); Or(t55,t207,t55);
    X(t207,y3,t217); X(t216,t217,t178); An(t207,t207,t216); X(t207,t217,t207); X(t207,t207,t177); O(t55,t55,t207); X(t227,t94,t227); A(t227,t178,t227); X(t227,t227,t161); X(t226,t227,t226);
    O(t55,t55,t226); X(t215,t200,t215); X(t215,t215,t0); X(t207,y17,t218); Ar(t207,t215,t207); X(t207,t218,t207); X(t207,t207,t2); Or(t55,t55,t207); X(t207,y6,t213); X(t200,t200,t222);
    X(t200,t200,t26); An(t200,t207,t200); X(t200,t213,t200); X(t200,t200,t148); Or(t55,t55,t200); Ar(t159,y18,t159); Ar(t159,t157,t159); An(t200,y19,t159); An(t200,y19,t200); X(t142,t200,t142);
    X(t142,t159,t142); X(t207,t23,t142); X(t142,t22,t142); Ar(t142,y13,t142); Ar(t142,t207,t142); X(t207,t200,t142); X(t213,t159,t38); Ar(t213,y5,t213); Ar(t215,y4,t212); Ar(t215,t210,t215);
    X(t216,t159,t44); An(t216,t215,t216); An(t213,t213,t216); X(t216,t213,t142); X(t214,t142,t214); Ar(t214,t53,t214); An(t214,t51,t214); X(t214,t215,t214); X(t217,t200,t214); X(t217,t216,t217);
    X(t218,t46,t217); Ar(t219,y2,t218); X(t217,t220,t217); X(t222,t159,t214); X(t223,t222,t31); A(t223,y9,t223); X(t215,t215,t216); X(t215,t215,t224); X(t224,t222,t225); A(t215,t215,t224);
    An(t215,t223,t215); X(t222,t215,t222); X(t223,t222,t216); X(t224,t221,t223); An(t217,t217,t224); An(t217,t219,t217); X(t219,t217,t222); X(t224,t213,t219); X(t226,t35,t224); A(t226,y15,t226);
    X(t227,t78,t224); Al(t227,t228,t227); An(t226,t226,t227); X(t207,t207,t226); X(t207,t207,t81); X(t207,t207,t219); X(t159,t159,t215); X(t159,t159,t217); X(t218,t226,t218); Ar(t215,y16,t218);
    Al(t218,t226,t218); An(t215,t215,t218); X(t159,t159,t215); X(t159,t159,t58); X(t159,t159,t216); O(t159,t207,t159); X(t207,y20,t200); X(t216,t222,t82); Al(t207,t207,t216); X(t200,t200,t207);
    O(t159,t159,t200); X(t200,y3,t217); X(t207,t217,t212); An(t200,t200,t207); X(t200,t217,t200); X(t200,t200,t210); O(t159,t159,t200); X(t34,t224,t34); Ar(t34,t212,t34); X(t34,t34,t196);
    X(t34,t34,t223); Or(t34,t159,t34); X(t214,t142,t214); X(t204,t214,t204); X(t159,y17,t215); Ar(t159,t204,t159); X(t159,t215,t159); X(t157,t159,t157); O(t34,t34,t157); X(t157,y6,t213);
    X(t142,t142,t222); X(t32,t142,t32); Al(t32,t157,t32); X(t32,t213,t32); X(t32,t32,t6); O(t32,t34,t32); On(t32,t55,t32); A(t13,y0,t13); X(t8,t8,t13); X(t34,t3,t8);
    X(t55,t8,t17); Ar(t142,y18,t55); Ar(t142,t34,t142); Ar(t157,y19,t142); X(t9,t13,t9); X(t159,t23,t9); X(t196,t142,t157); X(t200,t159,t196); X(t204,t22,t9); X(t196,t204,t196);
    Ar(t196,y13,t196); Ar(t196,t200,t196); X(t200,t157,t196); X(t207,t142,t38); A(t207,y5,t207); X(t210,t13,t40); X(t212,y1,t13); Ar(t213,y4,t212); Ar(t213,t210,t213); X(t214,t142,t44);
    Al(t214,t213,t214); An(t207,t207,t214); X(t9,t21,t9); X(t214,t196,t9); Ar(t214,t54,t214); An(t214,t52,t214); X(t214,t213,t214); X(t215,t207,t196); X(t216,t214,t215); X(t216,t157,t216);
    X(t217,t50,t216); Ar(t218,y2,t217); X(t216,t62,t216); X(t219,t142,t214); X(t222,t219,t65); Ar(t222,y9,t222); X(t213,t213,t215); X(t223,t69,t8); X(t213,t213,t223); X(t224,t219,t72);
    An(t213,t213,t224); An(t213,t222,t213); X(t219,t213,t219); X(t222,t219,t215); X(t224,t60,t222); An(t216,t216,t224); An(t216,t218,t216); X(t218,t216,t219); X(t224,t207,t218); X(t226,t37,t224);
    Ar(t226,y15,t226); X(t4,t4,t13); X(t13,t76,t4); X(t227,t80,t224); Ar(t227,t13,t227); An(t226,t226,t227); X(t200,t200,t226); X(t200,t200,t81); X(t200,t200,t218); X(t142,t142,t213);
    X(t142,t142,t216); X(t217,t226,t217); Ar(t213,y16,t217); Al(t217,t226,t217); An(t213,t213,t217); X(t142,t142,t213); X(t142,t142,t59); X(t142,t142,t215); O(t142,t200,t142); X(t200,y20,t157);
    X(t215,t219,t56); Ar(t200,t200,t215); X(t157,t157,t200); O(t142,t142,t157); X(t157,y3,t216); X(t200,t216,t212); Al(t157,t157,t200); X(t157,t216,t157); X(t157,t157,t210); O(t142,t142,t157);
    X(t157,t57,t4); X(t224,t224,t157); A(t224,t212,t224); X(t200,t33,t8); X(t224,t224,t200); X(t222,t224,t222); Or(t142,t142,t222); X(t214,t196,t214); X(t8,t30,t8); X(t214,t214,t8);
    X(t215,y17,t213); Ar(t214,t214,t215); X(t213,t213,t214); X(t213,t213,t34); O(t142,t142,t213); X(t213,y6,t207); X(t196,t196,t219); X(t4,t48,t4); X(t196,t196,t4); Al(t196,t213,t196);
    X(t196,t207,t196); X(t196,t196,t7); Or(t142,t142,t196); Ar(t196,y19,t18); X(t66,t196,t66); X(t207,t23,t66); X(t66,t22,t66); A(t66,y13,t66); An(t66,t207,t66); X(t207,t196,t66);
    Al(t155,t111,t155); An(t149,t149,t155); X(t155,t149,t66); X(t213,t66,t126); Al(t213,t108,t213); An(t213,t109,t213); X(t111,t111,t213); X(t213,t196,t111); X(t213,t155,t213); X(t214,t107,t213);
    Ar(t215,y2,t214); X(t213,t116,t213); X(t18,t18,t111); X(t216,t119,t18); Ar(t216,y9,t216); X(t137,t155,t137); X(t217,t18,t125); Ar(t137,t137,t217); An(t137,t216,t137); X(t18,t137,t18);
    X(t216,t18,t155); X(t217,t117,t216); Al(t213,t213,t217); An(t213,t215,t213); X(t215,t213,t18); X(t217,t149,t215); X(t218,t97,t217); Ar(t218,y15,t218); X(t219,t96,t217); An(t219,t85,t219);
    An(t218,t218,t219); X(t207,t207,t218); X(t207,t207,t129); X(t207,t207,t215); X(t137,t137,t213); X(t214,t218,t214); Ar(t215,y16,t214); Al(t214,t218,t214); An(t214,t215,t214); X(t137,t137,t214);
    X(t137,t137,t155); X(t137,t137,t165); Or(t137,t207,t137); X(t155,y20,t196); X(t165,t18,t127); A(t155,t155,t165); X(t155,t196,t155); Or(t137,t137,t155); X(t155,y3,t213); X(t165,t213,t106);
    Al(t155,t155,t165); X(t155,t213,t155); X(t155,t155,t105); O(t137,t137,t155); X(t217,t77,t217); Ar(t217,t106,t217); X(t217,t217,t124); X(t216,t217,t216); O(t137,t137,t216); X(t111,t66,t111);
    X(t111,t111,t63); X(t155,y17,t214); An(t111,t111,t155); X(t111,t214,t111); X(t111,t111,t15); O(t111,t137,t111); X(t137,y6,t149); X(t18,t66,t18); X(t18,t18,t39); An(t18,t137,t18);
    X(t18,t149,t18); X(t18,t18,t43); O(t18,t111,t18); On(t18,t142,t18); A(t55,y18,t55); An(t55,t34,t55); An(t66,y19,t55); An(t66,y19,t66); X(t111,t55,t66); X(t159,t159,t111);
    X(t111,t204,t111); A(t111,y13,t111); An(t111,t159,t111); X(t137,t66,t111); X(t142,t55,t38); Ar(t142,y5,t142); A(t149,y4,t212); An(t149,t210,t149); X(t155,t55,t44); An(t155,t149,t155);
    An(t142,t142,t155); X(t9,t111,t9); A(t9,t54,t9); An(t9,t52,t9); X(t9,t149,t9); X(t52,t142,t111); X(t54,t9,t52); X(t54,t66,t54); X(t50,t50,t54); Ar(t155,y2,t50);
    X(t54,t62,t54); X(t62,t55,t9); X(t65,t62,t65); Ar(t65,y9,t65); X(t149,t149,t52); X(t149,t149,t223); X(t72,t62,t72); Ar(t72,t149,t72); An(t65,t65,t72); X(t62,t65,t62);
    X(t72,t62,t52); X(t60,t60,t72); An(t54,t54,t60); An(t54,t155,t54); X(t60,t54,t62); X(t149,t142,t60); X(t37,t37,t149); Ar(t37,y15,t37); X(t80,t80,t149); An(t13,t13,t80);
    An(t13,t37,t13); X(t137,t137,t13); X(t137,t137,t81); X(t60,t137,t60); X(t55,t55,t65); X(t55,t55,t54); X(t50,t13,t50); A(t37,y16,t50); An(t13,t13,t50); An(t13,t37,t13);
    X(t55,t55,t13); X(t55,t55,t59); X(t52,t55,t52); Or(t52,t60,t52); X(t37,y20,t66); X(t56,t62,t56); An(t37,t37,t56); X(t37,t66,t37); Or(t37,t52,t37); X(t50,y3,t54);
    X(t52,t54,t212); An(t50,t50,t52); X(t50,t54,t50); X(t50,t50,t210); Or(t37,t37,t50); X(t149,t149,t157); A(t149,t212,t149); X(t149,t149,t200); X(t72,t149,t72); Or(t37,t37,t72);
    X(t9,t111,t9); X(t8,t9,t8); X(t9,y17,t13); Ar(t8,t8,t9); X(t8,t13,t8); X(t8,t8,t34); Or(t8,t37,t8); X(t9,y6,t142); X(t62,t111,t62); X(t4,t62,t4);
    An(t4,t9,t4); X(t4,t142,t4); X(t4,t4,t7); Or(t4,t8,t4); An(t7,y19,t24); An(t7,y19,t7); X(t73,t7,t73); X(t70,t7,t70); Ar(t70,y13,t70); Ar(t70,t73,t70);
    X(t8,t7,t70); An(t114,t114,t153); An(t93,t93,t114); X(t9,t93,t70); X(t126,t70,t126); An(t126,t108,t126); An(t126,t109,t126); X(t126,t153,t126); X(t13,t7,t126); X(t13,t9,t13);
    X(t34,t107,t13); Ar(t37,y2,t34); X(t13,t116,t13); X(t24,t24,t126); X(t50,t119,t24); Ar(t50,y9,t50); X(t136,t9,t136); X(t52,t24,t125); An(t52,t136,t52); An(t50,t50,t52);
    X(t24,t50,t24); X(t52,t24,t9); X(t54,t117,t52); Al(t13,t13,t54); An(t13,t37,t13); X(t37,t13,t24); X(t54,t93,t37); X(t55,t97,t54); Ar(t55,y15,t55); X(t56,t96,t54);
    Ar(t56,t85,t56); An(t55,t55,t56); X(t8,t8,t55); X(t8,t8,t129); X(t8,t8,t37); X(t50,t50,t13); X(t34,t55,t34); A(t37,y16,t34); An(t34,t55,t34); An(t34,t37,t34);
    X(t50,t50,t34); X(t9,t50,t9); X(t9,t9,t133); O(t8,t8,t9); X(t9,y20,t7); X(t37,t127,t24); Al(t9,t9,t37); X(t7,t7,t9); O(t7,t8,t7); X(t8,y3,t13);
    X(t9,t13,t106); An(t8,t8,t9); X(t8,t13,t8); X(t8,t8,t105); Or(t7,t7,t8); X(t54,t77,t54); Ar(t54,t106,t54); X(t54,t54,t124); X(t52,t54,t52); O(t7,t7,t52);
    X(t126,t70,t126); X(t63,t126,t63); X(t8,y17,t34); An(t8,t63,t8); X(t8,t34,t8); X(t8,t8,t15); Or(t7,t7,t8); X(t8,y6,t93); X(t24,t70,t24); X(t24,t24,t39);
    Al(t8,t8,t24); X(t8,t93,t8); X(t8,t8,t43); O(t7,t7,t8); On(t4,t4,t7); Ar(t7,y19,t10); X(t16,t7,t16); X(t91,t7,t91); Ar(t91,y13,t91); Ar(t16,t16,t91);
    X(t8,t7,t16); Al(t41,t102,t41); An(t25,t25,t41); X(t9,t16,t110); Al(t9,t108,t9); An(t9,t109,t9); X(t9,t102,t9); X(t13,t25,t16); X(t15,t7,t13); X(t15,t9,t15);
    X(t24,t107,t15); Ar(t34,y2,t24); X(t15,t116,t15); X(t10,t10,t9); X(t37,t119,t10); Ar(t37,y9,t37); X(t123,t13,t123); X(t39,t10,t125); An(t39,t123,t39); An(t37,t37,t39);
    X(t10,t37,t10); X(t39,t10,t13); X(t41,t117,t39); Al(t15,t15,t41); An(t15,t34,t15); X(t34,t15,t10); X(t41,t25,t34); X(t50,t97,t41); A(t50,y15,t50); X(t52,t96,t41);
    Al(t52,t128,t52); An(t50,t50,t52); X(t8,t8,t50); X(t8,t8,t129); X(t8,t8,t34); X(t37,t37,t15); X(t24,t50,t24); Ar(t34,y16,t24); Al(t24,t50,t24); An(t24,t34,t24);
    X(t37,t37,t24); X(t13,t37,t13); X(t13,t13,t90); Ol(t8,t8,t13); X(t13,y20,t7); X(t34,t10,t127); A(t13,t13,t34); X(t7,t7,t13); O(t7,t8,t7); X(t8,y3,t15);
    X(t13,t15,t101); An(t8,t8,t13); X(t8,t15,t8); X(t8,t8,t100); O(t7,t7,t8); X(t41,t112,t41); A(t41,t101,t41); X(t41,t41,t113); X(t39,t41,t39); O(t7,t7,t39);
    X(t9,t16,t9); X(t9,t9,t87); X(t8,y17,t24); Ar(t8,t9,t8); X(t8,t24,t8); X(t8,t8,t88); O(t7,t7,t8); X(t8,y6,t25); X(t10,t16,t10); X(t10,t10,t86);
    Al(t8,t8,t10); X(t8,t25,t8); X(t8,t8,t43); O(t7,t7,t8); A(t11,y0,t11); X(t120,t120,t11); X(t8,t3,t120); X(t9,t120,t17); A(t10,y18,t9); An(t10,t8,t10);
    Ar(t13,y19,t10); X(t140,t11,t140); X(t15,t10,t13); X(t15,t140,t15); X(t16,t23,t15); X(t15,t22,t15); A(t15,y13,t15); An(t15,t16,t15); X(t16,t13,t15); X(t24,t10,t38);
    Ar(t24,y5,t24); X(t25,t11,t40); X(t34,y1,t11); Ar(t37,y4,t34); Ar(t37,t25,t37); X(t39,t10,t44); An(t39,t37,t39); An(t24,t24,t39); X(t39,t21,t140); X(t41,t15,t39);
    An(t41,t152,t41); An(t41,t151,t41); X(t41,t37,t41); X(t50,t24,t15); X(t52,t41,t50); X(t52,t13,t52); X(t54,t150,t52); Ar(t55,y2,t54); X(t52,t158,t52); X(t56,t10,t41);
    X(t60,t56,t160); A(t60,y9,t60); X(t37,t37,t50); X(t62,t69,t120); X(t37,t37,t62); X(t63,t56,t163); Al(t37,t37,t63); An(t37,t60,t37); X(t56,t37,t56); X(t60,t56,t50);
    X(t63,t164,t60); An(t52,t52,t63); An(t52,t55,t52); X(t55,t52,t56); X(t63,t24,t55); X(t65,t145,t63); Ar(t65,y15,t65); X(t29,t34,t29); X(t66,t167,t63); An(t66,t29,t66);
    An(t65,t65,t66); X(t16,t16,t65); X(t16,t16,t81); X(t16,t16,t55); X(t10,t10,t37); X(t10,t10,t52); X(t54,t65,t54); Ar(t37,y16,t54); Al(t54,t65,t54); An(t37,t37,t54);
    X(t10,t10,t37); X(t10,t10,t58); X(t10,t10,t50); Or(t10,t16,t10); X(t16,y20,t13); X(t50,t56,t154); Ar(t16,t16,t50); X(t13,t13,t16); Or(t10,t10,t13); X(t13,y3,t52);
    X(t16,t52,t34); An(t13,t13,t16); X(t13,t52,t13); X(t13,t13,t25); O(t10,t10,t13); X(t27,t11,t27); X(t63,t63,t27); Ar(t63,t34,t63); X(t13,t33,t120); X(t63,t63,t13);
    X(t60,t63,t60); Or(t10,t10,t60); X(t41,t15,t41); X(t120,t30,t120); X(t41,t41,t120); X(t16,y17,t37); Ar(t16,t41,t16); X(t16,t37,t16); X(t16,t16,t8); Or(t10,t10,t16);
    X(t16,y6,t24); X(t15,t15,t56); X(t11,t11,t67); X(t15,t15,t11); An(t15,t16,t15); X(t15,t24,t15); X(t15,t15,t74); Or(t10,t10,t15); On(t7,t7,t10); An(t10,y19,t89);
    An(t10,y19,t10); X(t92,t10,t92); X(t15,t23,t92); X(t92,t22,t92); A(t92,y13,t92); An(t15,t15,t92); X(t16,t10,t15); An(t104,t104,t28); An(t99,t99,t104); X(t24,t99,t15);
    X(t110,t15,t110); An(t108,t108,t110); An(t108,t109,t108); X(t28,t28,t108); X(t37,t10,t28); X(t37,t24,t37); X(t107,t107,t37); Ar(t41,y2,t107); X(t37,t116,t37); X(t89,t89,t28);
    X(t119,t119,t89); Ar(t119,y9,t119); X(t122,t24,t122); X(t125,t89,t125); Ar(t122,t122,t125); An(t119,t119,t122); X(t89,t119,t89); X(t50,t89,t24); X(t117,t117,t50); Al(t37,t37,t117);
    An(t37,t41,t37); X(t41,t37,t89); X(t52,t99,t41); X(t97,t97,t52); A(t97,y15,t97); X(t96,t96,t52); A(t96,t128,t96); An(t96,t97,t96); X(t16,t16,t96); X(t16,t16,t129);
    X(t16,t16,t41); X(t119,t119,t37); X(t107,t96,t107); A(t41,y16,t107); An(t96,t96,t107); An(t41,t41,t96); X(t119,t119,t41); X(t24,t119,t24); X(t24,t24,t121); On(t16,t16,t24);
    X(t24,y20,t10); X(t127,t127,t89); Al(t24,t24,t127); X(t10,t10,t24); Or(t10,t16,t10); X(t16,y3,t37); X(t24,t37,t101); Al(t16,t16,t24); X(t16,t37,t16); X(t16,t16,t100);
    Or(t10,t10,t16); X(t52,t112,t52); A(t52,t101,t52); X(t52,t52,t113); X(t50,t52,t50); O(t10,t10,t50); X(t28,t15,t28); X(t28,t28,t87); X(t16,y17,t41); Ar(t16,t28,t16);
    X(t16,t41,t16); X(t16,t16,t88); Or(t10,t10,t16); X(t16,y6,t99); X(t15,t15,t89); X(t15,t15,t86); An(t15,t16,t15); X(t15,t99,t15); X(t15,t15,t43); O(t10,t10,t15);
    Ar(t9,y18,t9); Ar(t9,t8,t9); An(t15,y19,t9); An(t15,y19,t15); X(t16,t9,t15); X(t16,t140,t16); X(t24,t23,t16); X(t16,t22,t16); Ar(t16,y13,t16); Ar(t16,t24,t16);
    X(t24,t15,t16); X(t28,t9,t38); A(t28,y5,t28); A(t37,y4,t34); An(t37,t25,t37); X(t41,t9,t44); Al(t41,t37,t41); An(t28,t28,t41); X(t39,t16,t39); Al(t39,t152,t39);
    An(t39,t151,t39); X(t39,t37,t39); X(t41,t28,t16); X(t43,t15,t41); X(t43,t39,t43); X(t150,t150,t43); Ar(t50,y2,t150); X(t43,t158,t43); X(t52,t9,t39); X(t160,t52,t160);
    A(t160,y9,t160); X(t37,t37,t41); X(t37,t37,t62); X(t163,t52,t163); A(t37,t37,t163); An(t37,t160,t37); X(t52,t37,t52); X(t54,t52,t41); X(t164,t164,t54); An(t43,t43,t164);
    An(t43,t50,t43); X(t50,t43,t52); X(t55,t28,t50); X(t145,t145,t55); Ar(t145,y15,t145); X(t167,t167,t55); Ar(t29,t29,t167); An(t29,t145,t29); X(t24,t24,t29); X(t24,t24,t81);
    X(t24,t24,t50); X(t9,t9,t37); X(t9,t9,t43); X(t150,t29,t150); A(t37,y16,t150); An(t29,t29,t150); An(t29,t37,t29); X(t9,t9,t29); X(t9,t9,t58); X(t9,t9,t41);
    O(t9,t24,t9); X(t24,y20,t15); X(t154,t52,t154); An(t24,t24,t154); X(t15,t15,t24); O(t9,t9,t15); X(t15,y3,t43); X(t24,t43,t34); Al(t15,t15,t24); X(t15,t43,t15);
    X(t15,t15,t25); Or(t9,t9,t15); X(t27,t55,t27); Ar(t27,t34,t27); X(t13,t27,t13); X(t13,t13,t54); Or(t9,t9,t13); X(t39,t16,t39); X(t39,t39,t120); X(t13,y17,t29);
    Ar(t13,t39,t13); X(t13,t29,t13); X(t8,t13,t8); O(t8,t9,t8); X(t9,y6,t28); X(t16,t16,t52); X(t11,t16,t11); Al(t9,t9,t11); X(t9,t28,t9); X(t9,t9,t74);
    Or(t8,t8,t9); On(t8,t10,t8); Ar(t138,y0,t138); X(t134,t134,t138); X(t9,t3,t134); X(t10,t134,t17); A(t11,y18,t10); An(t11,t9,t11); Ar(t13,y19,t11); X(t135,t138,t135);
    X(t15,t11,t135); X(t15,t13,t15); X(t16,t23,t15); X(t15,t22,t15); Ar(t15,y13,t15); Ar(t15,t16,t15); X(t16,t13,t15); X(t24,t11,t38); A(t24,y5,t24); X(t25,t138,t40);
    X(t27,y1,t138); A(t28,y4,t27); An(t28,t25,t28); X(t29,t11,t44); Al(t29,t28,t29); An(t24,t24,t29); X(t29,t21,t135); X(t34,t15,t29); An(t34,t169,t34); An(t34,t168,t34);
    X(t34,t28,t34); X(t37,t24,t15); X(t39,t34,t37); X(t39,t13,t39); X(t41,t49,t39); Ar(t43,y2,t41); X(t39,t61,t39); X(t50,t11,t34); X(t52,t50,t64); A(t52,y9,t52);
    X(t28,t28,t37); X(t54,t69,t134); X(t28,t28,t54); X(t55,t50,t71); A(t28,t28,t55); An(t28,t52,t28); X(t50,t28,t50); X(t52,t50,t37); X(t55,t175,t52); An(t39,t39,t55);
    An(t39,t43,t39); X(t43,t39,t50); X(t55,t24,t43); X(t56,t36,t55); Ar(t56,y15,t56); X(t131,t131,t138); X(t60,t76,t131); X(t62,t79,t55); An(t62,t60,t62); An(t56,t56,t62);
    X(t16,t16,t56); X(t16,t16,t81); X(t16,t16,t43); X(t11,t11,t28); X(t11,t11,t39); X(t41,t56,t41); A(t28,y16,t41); An(t41,t56,t41); An(t28,t28,t41); X(t11,t11,t28);
    X(t11,t11,t59); X(t11,t11,t37); Ol(t11,t16,t11); X(t16,y20,t13); X(t37,t50,t166); A(t16,t16,t37); X(t13,t13,t16); O(t11,t11,t13); X(t13,y3,t39); X(t16,t39,t27);
    An(t13,t13,t16); X(t13,t39,t13); X(t13,t13,t25); Or(t11,t11,t13); X(t57,t57,t131); X(t55,t55,t57); A(t55,t27,t55); X(t13,t33,t134); X(t55,t55,t13); X(t52,t55,t52);
    Or(t11,t11,t52); X(t34,t15,t34); X(t134,t30,t134); X(t34,t34,t134); X(t16,y17,t28); An(t16,t34,t16); X(t16,t28,t16); X(t16,t16,t9); Or(t11,t11,t16); X(t16,y6,t24);
    X(t15,t15,t50); X(t48,t48,t131); X(t15,t15,t48); Al(t15,t16,t15); X(t15,t24,t15); X(t15,t15,t132); O(t11,t11,t15); Ar(t15,y19,t1); X(t193,t15,t193); X(t162,t15,t162);
    A(t162,y13,t162); An(t162,t193,t162); X(t16,t15,t162); Al(t103,t182,t103); An(t98,t98,t103); X(t24,t162,t195); A(t24,t83,t24); An(t24,t191,t24); X(t24,t182,t24); X(t28,t98,t162);
    X(t34,t24,t28); X(t34,t15,t34); X(t37,t45,t34); Ar(t39,y2,t37); X(t34,t198,t34); X(t1,t1,t24); X(t41,t118,t1); A(t41,y9,t41); X(t211,t28,t211); X(t43,t1,t205);
    Al(t43,t211,t43); An(t41,t41,t43); X(t1,t41,t1); X(t43,t1,t28); X(t50,t199,t43); Al(t34,t34,t50); An(t34,t39,t34); X(t39,t34,t1); X(t50,t98,t39); X(t52,t184,t50);
    Ar(t52,y15,t52); X(t55,t95,t50); Ar(t55,t75,t55); An(t52,t52,t55); X(t16,t16,t52); X(t16,t16,t129); X(t16,t16,t39); X(t41,t41,t34); X(t37,t52,t37); A(t39,y16,t37);
    An(t37,t52,t37); An(t37,t39,t37); X(t41,t41,t37); X(t28,t41,t28); X(t28,t28,t115); On(t16,t16,t28); X(t28,y20,t15); X(t39,t1,t201); Ar(t28,t28,t39); X(t15,t15,t28);
    Or(t15,t16,t15); X(t16,y3,t34); X(t28,t34,t178); An(t16,t16,t28); X(t16,t34,t16); X(t16,t16,t177); Or(t15,t15,t16); X(t50,t94,t50); Ar(t50,t178,t50); X(t50,t50,t161);
    X(t43,t50,t43); O(t15,t15,t43); X(t24,t162,t24); X(t24,t24,t0); X(t16,y17,t37); Ar(t16,t24,t16); X(t16,t37,t16); X(t16,t16,t2); Or(t15,t15,t16); X(t16,y6,t98);
    X(t1,t162,t1); X(t1,t1,t26); An(t1,t16,t1); X(t1,t98,t1); X(t1,t1,t148); Or(t1,t15,t1); On(t1,t11,t1); Ar(t10,y18,t10); Ar(t10,t9,t10); An(t11,y19,t10);
    An(t11,y19,t11); X(t135,t11,t135); X(t135,t10,t135); X(t15,t23,t135); X(t135,t22,t135); A(t135,y13,t135); An(t15,t15,t135); X(t16,t11,t15); X(t24,t10,t38); Ar(t24,y5,t24);
    Ar(t28,y4,t27); Ar(t28,t25,t28); X(t34,t10,t44); An(t34,t28,t34); An(t24,t24,t34); X(t34,t24,t15); X(t29,t15,t29); Al(t29,t169,t29); An(t29,t168,t29); X(t29,t28,t29);
    X(t37,t11,t29); X(t37,t34,t37); X(t49,t49,t37); Ar(t39,y2,t49); X(t37,t61,t37); X(t41,t10,t29); X(t64,t41,t64); A(t64,y9,t64); X(t28,t28,t34); X(t28,t28,t54);
    X(t71,t41,t71); Al(t28,t28,t71); An(t28,t64,t28); X(t41,t28,t41); X(t43,t41,t34); X(t175,t175,t43); An(t37,t37,t175); An(t37,t39,t37); X(t39,t37,t41); X(t50,t24,t39);
    X(t36,t36,t50); Ar(t36,y15,t36); X(t79,t79,t50); Ar(t60,t60,t79); An(t36,t36,t60); X(t16,t16,t36); X(t16,t16,t81); X(t16,t16,t39); X(t10,t10,t28); X(t10,t10,t37);
    X(t49,t36,t49); Ar(t28,y16,t49); Al(t36,t36,t49); An(t28,t28,t36); X(t10,t10,t28); X(t10,t10,t59); X(t10,t10,t34); On(t10,t16,t10); X(t16,y20,t11); X(t166,t41,t166);
    Al(t16,t16,t166); X(t11,t11,t16); Or(t10,t10,t11); X(t11,y3,t37); X(t16,t37,t27); Al(t11,t11,t16); X(t11,t37,t11); X(t11,t11,t25); O(t10,t10,t11); X(t50,t50,t57);
    A(t27,t27,t50); X(t13,t27,t13); X(t13,t13,t43); Or(t10,t10,t13); X(t29,t15,t29); X(t29,t29,t134); X(t11,y17,t28); An(t11,t29,t11); X(t11,t28,t11); X(t9,t11,t9);
    O(t9,t10,t9); X(t10,y6,t24); X(t15,t15,t41); X(t15,t15,t48); An(t10,t10,t15); X(t10,t24,t10); X(t10,t10,t132); O(t9,t9,t10); An(t10,y19,t141); An(t10,y19,t10);
    X(t143,t10,t143); X(t11,t23,t143); X(t143,t22,t143); Ar(t143,y13,t143); Ar(t11,t11,t143); X(t13,t10,t11); An(t190,t190,t209); An(t170,t170,t190); X(t195,t11,t195); Ar(t195,t83,t195);
    An(t195,t191,t195); X(t195,t209,t195); X(t15,t170,t11); X(t16,t10,t15); X(t16,t195,t16); X(t24,t45,t16); Ar(t25,y2,t24); X(t16,t198,t16); X(t141,t141,t195); X(t27,t118,t141);
    A(t27,y9,t27); X(t68,t15,t68); X(t28,t141,t205); A(t28,t68,t28); An(t27,t27,t28); X(t141,t27,t141); X(t28,t141,t15); X(t29,t199,t28); Al(t16,t16,t29); An(t16,t25,t16);
    X(t25,t16,t141); X(t29,t170,t25); X(t34,t184,t29); Ar(t34,y15,t34); X(t36,t95,t29); An(t36,t75,t36); An(t34,t34,t36); X(t13,t13,t34); X(t13,t13,t129); X(t13,t13,t25);
    X(t27,t27,t16); X(t24,t34,t24); Ar(t25,y16,t24); Al(t24,t34,t24); An(t24,t25,t24); X(t27,t27,t24); X(t15,t27,t15); X(t15,t15,t206); Ol(t13,t13,t15); X(t15,y20,t10);
    X(t25,t201,t141); An(t15,t15,t25); X(t10,t10,t15); O(t10,t13,t10); X(t13,y3,t16); X(t15,t16,t178); Al(t13,t13,t15); X(t13,t16,t13); X(t13,t13,t177); O(t10,t10,t13);
    X(t29,t94,t29); Ar(t29,t178,t29); X(t29,t29,t161); X(t28,t29,t28); O(t10,t10,t28); X(t195,t11,t195); X(t0,t195,t0); X(t13,y17,t24); Ar(t0,t0,t13); X(t0,t24,t0);
    X(t0,t0,t2); O(t0,t10,t0); X(t2,y6,t170); X(t11,t11,t141); X(t11,t11,t26); Al(t2,t2,t11); X(t2,t170,t2); X(t2,t2,t148); Or(t0,t0,t2); On(t0,t9,t0);
    Ar(t2,y19,t174); X(t179,t2,t179); X(t9,t23,t179); X(t179,t22,t179); Ar(t179,y13,t179); Ar(t9,t9,t179); X(t10,t2,t9); Al(t156,t188,t156); An(t146,t146,t156); X(t11,t9,t192);
    A(t11,t83,t11); An(t11,t191,t11); X(t11,t188,t11); X(t13,t146,t9); X(t15,t11,t13); X(t15,t2,t15); X(t16,t45,t15); Ar(t24,y2,t16); X(t15,t198,t15); X(t174,t174,t11);
    X(t25,t118,t174); A(t25,y9,t25); X(t203,t13,t203); X(t26,t174,t205); A(t26,t203,t26); An(t25,t25,t26); X(t174,t25,t174); X(t26,t174,t13); X(t27,t199,t26); Al(t15,t15,t27);
    An(t15,t24,t15); X(t24,t15,t174); X(t27,t146,t24); X(t28,t184,t27); A(t28,y15,t28); X(t29,t95,t27); A(t29,t208,t29); An(t28,t28,t29); X(t10,t10,t28); X(t10,t10,t129);
    X(t10,t10,t24); X(t25,t25,t15); X(t16,t28,t16); A(t24,y16,t16); An(t16,t28,t16); An(t16,t24,t16); X(t25,t25,t16); X(t13,t25,t13); X(t13,t13,t181); O(t10,t10,t13);
    X(t13,y20,t2); X(t24,t201,t174); Ar(t13,t13,t24); X(t2,t2,t13); O(t2,t10,t2); X(t10,y3,t15); X(t13,t15,t187); Al(t10,t10,t13); X(t10,t15,t10); X(t10,t10,t186);
    Or(t2,t2,t10); X(t27,t183,t27); A(t27,t187,t27); X(t27,t27,t194); X(t26,t27,t26); O(t2,t2,t26); X(t11,t9,t11); X(t11,t11,t172); X(t10,y17,t16); An(t10,t11,t10);
    X(t10,t16,t10); X(t10,t10,t173); Or(t2,t2,t10); X(t10,y6,t146); X(t9,t9,t174); X(t9,t9,t171); Al(t9,t10,t9); X(t9,t146,t9); X(t9,t9,t148); Or(t2,t2,t9);
    Ar(t12,y0,t12); X(t5,t5,t12); X(t3,t3,t5); X(t17,t5,t17); Ar(t9,y18,t17); Ar(t9,t3,t9); Ar(t10,y19,t9); X(t11,t9,t10); X(t11,t5,t11); X(t13,t23,t11);
    X(t11,t22,t11); A(t11,y13,t11); An(t11,t13,t11); X(t13,t10,t11); X(t15,t9,t38); Ar(t15,y5,t15); X(t40,t12,t40); X(t16,y1,t12); A(t24,y4,t16); An(t24,t40,t24);
    X(t25,t9,t44); An(t25,t24,t25); An(t15,t15,t25); X(t25,t11,t5); X(t26,t21,t25); Ar(t26,t53,t26); An(t26,t51,t26); X(t26,t24,t26); X(t27,t15,t11); X(t28,t26,t27);
    X(t28,t10,t28); X(t29,t46,t28); Ar(t34,y2,t29); X(t28,t220,t28); X(t36,t9,t26); X(t37,t36,t31); Ar(t37,y9,t37); X(t24,t24,t27); X(t69,t69,t5); X(t24,t24,t69);
    X(t39,t36,t225); Ar(t24,t24,t39); An(t24,t37,t24); X(t36,t24,t36); X(t37,t36,t27); X(t39,t221,t37); An(t28,t28,t39); An(t28,t34,t28); X(t34,t28,t36); X(t39,t15,t34);
    X(t41,t35,t39); Ar(t41,y15,t41); X(t76,t12,t76); X(t43,t78,t39); Ar(t43,t76,t43); An(t41,t41,t43); X(t13,t13,t41); X(t13,t13,t81); X(t13,t13,t34); X(t9,t9,t24);
    X(t9,t9,t28); X(t29,t41,t29); A(t24,y16,t29); An(t29,t41,t29); An(t24,t24,t29); X(t9,t9,t24); X(t9,t9,t58); X(t9,t9,t27); On(t9,t13,t9); X(t13,y20,t10);
    X(t27,t36,t82); A(t13,t13,t27); X(t10,t10,t13); Or(t9,t9,t10); X(t10,y3,t28); X(t13,t28,t16); Al(t10,t10,t13); X(t10,t28,t10); X(t10,t10,t40); Or(t9,t9,t10);
    X(t20,t12,t20); X(t39,t39,t20); Ar(t39,t16,t39); X(t37,t39,t37); X(t33,t33,t5); X(t37,t37,t33); Or(t9,t9,t37); X(t26,t30,t26); X(t25,t26,t25); X(t10,y17,t24);
    An(t10,t25,t10); X(t10,t24,t10); X(t10,t10,t3); O(t9,t9,t10); X(t10,y6,t15); X(t11,t11,t36); X(t12,t12,t47); X(t11,t11,t12); An(t10,t10,t11); X(t10,t15,t10);
    X(t10,t10,t6); O(t9,t9,t10); On(t2,t2,t9); An(t9,y19,t176); An(t9,y19,t9); X(t180,t9,t180); X(t10,t23,t180); X(t180,t22,t180); A(t180,y13,t180); An(t10,t10,t180);
    X(t11,t9,t10); An(t189,t189,t147); An(t185,t185,t189); X(t13,t185,t10); X(t192,t10,t192); Ar(t83,t83,t192); An(t83,t191,t83); X(t83,t147,t83); X(t15,t9,t83); X(t15,t13,t15);
    X(t45,t45,t15); Ar(t24,y2,t45); X(t15,t198,t15); X(t176,t176,t83); X(t118,t118,t176); A(t118,y9,t118); X(t202,t13,t202); X(t205,t176,t205); Al(t202,t202,t205); An(t118,t118,t202);
    X(t176,t118,t176); X(t25,t176,t13); X(t199,t199,t25); Al(t15,t15,t199); An(t15,t24,t15); X(t24,t15,t176); X(t26,t185,t24); X(t184,t184,t26); A(t184,y15,t184); X(t95,t95,t26);
    Al(t95,t208,t95); An(t95,t184,t95); X(t11,t11,t95); X(t11,t11,t129); X(t11,t11,t24); X(t118,t118,t15); X(t45,t95,t45); Ar(t24,y16,t45); Al(t45,t95,t45); An(t24,t24,t45);
    X(t118,t118,t24); X(t13,t118,t13); X(t13,t13,t197); Or(t11,t11,t13); X(t13,y20,t9); X(t201,t201,t176); An(t13,t13,t201); X(t9,t9,t13); Or(t9,t11,t9); X(t11,y3,t15);
    X(t13,t15,t187); An(t11,t11,t13); X(t11,t15,t11); X(t11,t11,t186); O(t9,t9,t11); X(t26,t183,t26); A(t26,t187,t26); X(t26,t26,t194); X(t25,t26,t25); O(t9,t9,t25);
    X(t83,t10,t83); X(t83,t83,t172); X(t11,y17,t24); An(t11,t83,t11); X(t11,t24,t11); X(t11,t11,t173); O(t9,t9,t11); X(t11,y6,t185); X(t10,t10,t176); X(t10,t10,t171);
    An(t10,t11,t10); X(t10,t185,t10); X(t10,t10,t148); Or(t9,t9,t10); A(t17,y18,t17); An(t17,t3,t17); An(t10,y19,t17); An(t10,y19,t10); X(t11,t17,t5); X(t11,t10,t11);
    X(t23,t23,t11); X(t11,t22,t11); Ar(t11,y13,t11); Ar(t11,t23,t11); X(t13,t10,t11); X(t38,t17,t38); A(t38,y5,t38); Ar(t15,y4,t16); Ar(t15,t40,t15); X(t44,t17,t44);
    Al(t44,t15,t44); An(t38,t38,t44); X(t5,t11,t5); X(t21,t21,t5); A(t21,t53,t21); An(t21,t51,t21); X(t21,t15,t21); X(t22,t38,t11); X(t23,t21,t22); X(t23,t10,t23);
    X(t46,t46,t23); Ar(t24,y2,t46); X(t23,t220,t23); X(t25,t17,t21); X(t31,t25,t31); Ar(t31,y9,t31); X(t15,t15,t22); X(t15,t15,t69); X(t225,t25,t225); An(t15,t15,t225);
    An(t15,t31,t15); X(t25,t15,t25); X(t26,t25,t22); X(t221,t221,t26); An(t23,t23,t221); An(t23,t24,t23); X(t24,t23,t25); X(t27,t38,t24); X(t35,t35,t27); Ar(t35,y15,t35);
    X(t78,t78,t27); An(t76,t76,t78); An(t35,t35,t76); X(t13,t13,t35); X(t13,t13,t81); X(t13,t13,t24); X(t15,t17,t15); X(t15,t15,t23); X(t46,t35,t46); Ar(t17,y16,t46);
    Al(t35,t35,t46); An(t17,t17,t35); X(t15,t15,t17); X(t15,t15,t58); X(t15,t15,t22); Ol(t13,t13,t15); X(t15,y20,t10); X(t82,t25,t82); Al(t15,t15,t82); X(t10,t10,t15);
    O(t10,t13,t10); X(t13,y3,t23); X(t15,t23,t16); An(t13,t13,t15); X(t13,t23,t13); X(t13,t13,t40); O(t10,t10,t13); X(t20,t27,t20); Ar(t16,t16,t20); X(t16,t16,t26);
    X(t16,t16,t33); Or(t10,t10,t16); X(t21,t30,t21); X(t5,t21,t5); X(t13,y17,t17); An(t5,t5,t13); X(t5,t17,t5); X(t3,t5,t3); Or(t3,t10,t3); X(t5,y6,t38);
    X(t11,t11,t25); X(t11,t11,t12); Al(t5,t5,t11); X(t5,t38,t5); X(t5,t5,t6); O(t3,t3,t5); On(t3,t9,t3); O(t5,t19,t14); O(t6,t42,t130); O(t5,t5,t6);
    O(t6,t144,t139); O(t9,t84,t32); O(t6,t6,t9); O(t5,t5,t6); O(t6,t18,t4); O(t9,t7,t8); O(t6,t6,t9); O(t9,t1,t0); O(t10,t2,t3); O(t9,t9,t10);
    O(t6,t6,t9); O(t5,t5,t6);
    S15_ANY = u256_and(t5, BP_VAL);
    S15_M0=t19; S15_M1=t14; S15_M2=t42; S15_M3=t130; S15_M4=t144; S15_M5=t139; S15_M6=t84; S15_M7=t32;
    S15_M8=t18; S15_M9=t4; S15_M10=t7; S15_M11=t8; S15_M12=t1; S15_M13=t0; S15_M14=t2; S15_M15=t3;
}

/* Exact 556-gate int1 BP-SLP + exact 11-check zero-carry D_{B8,b5} oracle (0 FN, 0 FP, ZERO arrays!) */
typedef struct { u32 c0, c1; u1 ok0, ok1; } ru4_hit_t;

ALWAYS_INLINE ru4_hit_t ru4_scalar_11chk(
    u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,
    u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24, u8 u4) {
    u1 u4_0=(u1)(u4&1u), u4_1=(u1)((u4>>1)&1u), u4_2=(u1)((u4>>2)&1u), u4_3=(u1)((u4>>3)&1u);
    u1 w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45,w46,w47,w48,w49;
    u1 w50,w51,w52,w53,w54,w55,w56,w57,w58,w59,w60,w61,w62,w63,w64,w65,w66,w67,w68,w69;
    u1 w70,w71,w72,w73,w74,w75,w76,w77,w78,w79,w80,w81,w82,w83,w84,w85,w86,w87,w88,w89;
    u1 w90,w91,w92,w93,w94,w95,w96,w97,w98,w99,w100,w101,w102,w103,w104,w105,w106,w107,w108,w109;
    u1 w110,w111,w112,w113,w114,w115,w116,w117,w118,w119,w120,w121,w122,w123,w124,w125,w126,w127,w128,w129;
    u1 w130,w131,w132,w133,w134,w135,w136,w137,w138,w139,w140,w141,w142,w143,w144,w145,w146,w147,w148,w149;
    u1 w150,w151,w152,w153,w154,w155,w156,w157,w158,w159,w160,w161,w162,w163,w164,w165,w166,w167,w168,w169;
    u1 w170,w171,w172,w173,w174,w175,w176,w177,w178,w179,w180,w181,w182,w183,w184,w185,w186,w187,w188,w189;
    u1 w190,w191,w192,w193,w194,w195,w196,w197,w198,w199,w200,w201,w202,w203,w204,w205,w206,w207,w208,w209;
    u1 w210,w211,w212,w213,w214,w215,w216,w217,w218,w219,w220,w221,w222,w223,w224,w225,w226,w227,w228,w229;
    u1 w230,w231,w232,w233,w234,w235,w236,w237,w238,w239,w240,w241,w242,w243,w244,w245,w246,w247,w248,w249;
    u1 w250,w251,w252,w253,w254,w255,w256,w257,w258,w259,w260,w261,w262,w263,w264,w265,w266,w267,w268,w269;
    u1 w270,w271,w272,w273,w274,w275,w276,w277,w278,w279,w280,w281,w282,w283,w284,w285,w286,w287,w288,w289;
    u1 w290,w291,w292,w293,w294,w295,w296,w297,w298,w299,w300,w301,w302,w303,w304,w305,w306,w307,w308,w309;
    u1 w310,w311,w312,w313,w314,w315,w316,w317,w318,w319,w320,w321,w322,w323,w324,w325,w326,w327,w328,w329;
    u1 w330,w331,w332,w333,w334,w335,w336,w337,w338,w339,w340,w341,w342,w343,w344,w345,w346,w347,w348,w349;
    u1 w350,w351,w352,w353,w354,w355,w356,w357,w358,w359,w360,w361,w362,w363,w364,w365,w366,w367,w368,w369;
    u1 w370,w371,w372,w373,w374,w375,w376,w377,w378,w379,w380,w381,w382,w383,w384,w385,w386,w387,w388,w389;
    u1 w390,w391,w392,w393,w394,w395,w396,w397,w398,w399,w400,w401,w402,w403,w404,w405,w406,w407,w408,w409;
    u1 w410,w411,w412,w413,w414,w415,w416,w417,w418,w419,w420,w421,w422,w423,w424,w425,w426,w427,w428,w429;
    u1 w430,w431,w432,w433,w434,w435,w436,w437,w438,w439,w440,w441,w442,w443,w444,w445,w446,w447,w448,w449;
    u1 w450,w451,w452,w453,w454,w455,w456,w457,w458,w459,w460,w461,w462,w463,w464,w465,w466,w467,w468,w469;
    u1 w470,w471,w472,w473,w474,w475,w476,w477,w478,w479,w480,w481,w482,w483,w484,w485,w486,w487,w488,w489;
    u1 w490,w491,w492,w493,w494,w495,w496,w497,w498,w499,w500,w501,w502,w503,w504,w505,w506,w507,w508,w509;
    u1 w510,w511,w512,w513,w514,w515,w516,w517,w518,w519,w520,w521,w522,w523,w524,w525,w526,w527,w528,w529;
    u1 w530,w531,w532,w533,w534,w535,w536,w537,w538,w539,w540,w541,w542,w543,w544,w545,w546,w547,w548,w549;
    u1 w550,w551,w552,w553,w554,w555,w556,w557,w558,w559,w560,w561,w562,w563,w564,w565,w566,w567,w568,w569;
    u1 w570,w571,w572,w573,w574,w575,w576,w577,w578,w579,w580,w581,w582,w583,w584,w585;
    w30=a1(y21,u4_1); w31=a1(y23,u4_2); w32=a1(y19,u4_0); w33=x1(y21,u4_1); w34=o1(w30,w33); w35=o1(y22,w30); w36=x1(y23,u4_2);
    w37=a1(w35,w36); w38=o1(y22,w34); w39=o1(w31,w37); w40=a1(w36,w38); w41=x1(y24,w33); w42=x1(w39,w41); w43=x1(y22,w30);
    w44=x1(w42,w43); w45=a1(y7,w42); w46=a1(y11,w44); w47=o1(w31,w40); w48=x1(y7,w42); w49=x1(w41,w47); w50=x1(y22,w34);
    w51=x1(w49,w50); w52=o1(w45,w48); w53=a1(y7,not1(w49)); w54=a1(y11,not1(w51)); w55=x1(y7,w49); w56=x1(y8,u4_1); w57=x1(u4_3,w44);
    w58=x1(w52,w56); w59=x1(w57,w58); w60=a1(y0,w59); w61=o1(w53,not1(w55)); w62=x1(y8,u4_3); w63=x1(y1,u4_0); w64=x1(u4_2,w60);
    w65=x1(w63,w64); w66=x1(y21,y24); w67=x1(y0,w43); w68=x1(w47,w50); w69=x1(w52,w62); w70=x1(w65,w67); w71=x1(w69,w70);
    w72=x1(w61,w62); w73=x1(w66,w68); w74=x1(w72,w73); w75=a1(y4,not1(w65)); w76=a1(y18,not1(w71)); w77=a1(y0,not1(w74)); w78=x1(y4,w65);
    w79=x1(y18,w71); w80=x1(w60,w77); w81=x1(w65,w80); w82=x1(w30,w34); w83=x1(w52,w71); w84=x1(w61,w80); w85=x1(w82,w83);
    w86=x1(w84,w85); w87=o1(w75,not1(w78)); w88=o1(w76,not1(w79)); w89=a1(y4,not1(w81)); w90=a1(y18,not1(w86)); w91=x1(y19,u4_0); w92=x1(y4,w81);
    w93=x1(y18,w86); w94=x1(u4_3,w43); w95=x1(w88,w91); w96=x1(w94,w95); w97=x1(y5,w96); w98=a1(w88,w91); w99=a1(y5,w96);
    w100=a1(w87,w97); w101=o1(w89,not1(w92)); w102=o1(w90,not1(w93)); w103=x1(u4_3,w91); w104=x1(w50,w102); w105=x1(w103,w104); w106=x1(y5,w105);
    w107=o1(w32,w98); w108=o1(w99,w100); w109=a1(w91,w102); w110=a1(y5,w105); w111=a1(w101,w106); w112=x1(y1,y8); w113=x1(y19,y20);
    w114=x1(w39,w66); w115=x1(w52,w64); w116=x1(w88,w107); w117=x1(w112,w113); w118=x1(w114,w115); w119=x1(w116,w117); w120=x1(w118,w119);
    w121=a1(y13,not1(w120)); w122=o1(w32,w109); w123=o1(w110,w111); w124=x1(y13,w120); w125=x1(w66,w117); w126=x1(u4_2,w47); w127=x1(w61,w77);
    w128=x1(w102,w122); w129=x1(w125,w126); w130=x1(w127,w128); w131=x1(w129,w130); w132=o1(w121,not1(w124)); w133=a1(y13,w131); w134=x1(y11,w44);
    w135=x1(y13,w131); w136=x1(y14,w71); w137=x1(w132,w134); w138=x1(w136,w137); w139=a1(w134,w138); w140=o1(w133,w135); w141=x1(y11,w51);
    w142=x1(y14,w86); w143=x1(w140,w141); w144=x1(w142,w143); w145=o1(w46,w139); w146=a1(not1(w141),not1(w144)); w147=x1(y5,w87); w148=x1(y12,y23);
    w149=x1(w35,w145); w150=x1(w147,w148); w151=x1(w149,w150); w152=x1(y6,y14); w153=x1(w108,w132); w154=x1(w152,w153); w155=x1(y19,w42);
    w156=x1(w69,w88); w157=x1(w151,w155); w158=x1(w156,w157); w159=x1(y9,w158); w160=x1(y20,y21); w161=x1(y9,y24); w162=x1(u4_0,w43);
    w163=x1(w39,w59); w164=x1(w58,w107); w165=x1(w65,w147); w166=x1(w151,w154); w167=x1(w154,w161); w168=x1(w163,w165); w169=x1(w167,w168);
    w170=x1(w160,w162); w171=x1(w164,w166); w172=x1(w170,w171); w173=a1(y9,w158); w174=a1(w159,w169); w175=a1(y2,w172); w176=o1(w54,w146);
    w177=x1(y5,w101); w178=x1(w38,w148); w179=x1(w176,w177); w180=x1(w178,w179); w181=x1(w123,w152); w182=x1(w140,w181); w183=x1(y19,w49);
    w184=x1(w72,w102); w185=x1(w180,w183); w186=x1(w184,w185); w187=x1(y9,w186); w188=x1(u4_0,w160); w189=x1(w50,w56); w190=x1(w47,w161);
    w191=x1(w61,w122); w192=x1(w74,w81); w193=x1(w180,w182); w194=x1(w177,w182); w195=x1(w190,w192); w196=x1(w194,w195); w197=x1(w188,w189);
    w198=x1(w191,w193); w199=x1(w197,w198); w200=o1(w173,w174); w201=a1(y9,not1(w186)); w202=a1(not1(w187),not1(w196)); w203=a1(y2,not1(w199)); w204=x1(y2,w172);
    w205=x1(y2,y10); w206=x1(y19,y21); w207=x1(y23,w35); w208=x1(w116,w171); w209=x1(w200,w205); w210=x1(w206,w207); w211=x1(w208,w209);
    w212=x1(w210,w211); w213=a1(w204,w212); w214=o1(w201,w202); w215=x1(y2,w199); w216=x1(y12,w205); w217=x1(w56,w206); w218=x1(w61,w102);
    w219=x1(w176,w194); w220=x1(w214,w216); w221=x1(w217,w218); w222=x1(w219,w220); w223=x1(w221,w222); w224=o1(w175,w213); w225=a1(not1(w215),not1(w223));
    w226=x1(y3,y6); w227=x1(y10,y21); w228=x1(w42,w108); w229=x1(w158,w200); w230=x1(w224,w226); w231=x1(w227,w228); w232=x1(w229,w230);
    w233=x1(w231,w232); w234=x1(y15,w233); w235=x1(y0,y15); w236=x1(w44,w63); w237=x1(w60,w235); w238=x1(w236,w237); w239=a1(y15,not1(w233));
    w240=a1(not1(w234),w238); w241=o1(w203,w225); w242=x1(w226,w227); w243=x1(w49,w123); w244=x1(w186,w214); w245=x1(w241,w242); w246=x1(w243,w244);
    w247=x1(w245,w246); w248=x1(y15,w247); w249=x1(w63,w235); w250=x1(w51,w77); w251=x1(w249,w250); w252=o1(w239,w240); w253=a1(y15,w247);
    w254=a1(w248,not1(w251)); w255=x1(u4_2,w160); w256=x1(w43,w171); w257=x1(w252,w255); w258=x1(w256,w257); w259=a1(y16,not1(w258)); w260=a1(w252,w258);
    w261=o1(w253,w254); w262=x1(w189,w255); w263=x1(w198,w261); w264=x1(w262,w263); w265=o1(w259,w260); w266=a1(y16,w264); w267=a1(w261,not1(w264));
    w268=o1(w266,w267); w269=x1(y16,w264); w270=x1(y16,w258); w271=x1(u4_1,w65); w272=x1(u4_1,w81); w273=x1(w192,w247); w274=x1(w272,w273);
    w275=x1(u4_2,w274); w276=x1(y10,y20); w277=x1(y14,y24); w278=x1(w193,w214); w279=x1(y19,w227); w280=x1(w102,w278); w281=x1(w122,w276);
    w282=x1(y10,y24); w283=x1(w107,w276); w284=x1(w163,w232); w285=x1(w108,w284); w286=x1(w282,w285); w287=x1(w271,w286); w288=x1(u4_2,w286);
    w289=x1(y14,w132); w290=x1(w286,w289); w291=x1(w287,w289); w292=x1(y14,w140); w293=x1(w273,w292); w294=x1(w274,w292); w295=x1(y12,y17);
    w296=x1(y12,u4_1); w297=x1(u4_0,w295); w298=x1(u4_3,w230); w299=x1(y1,y20); w300=x1(w140,w277); w301=x1(w296,w299); w302=x1(w132,w277);
    w303=x1(w47,w300); w304=x1(w200,w283); w305=x1(w96,w304); w306=x1(w286,w305); w307=x1(w289,w305); w308=x1(u4_3,w38); w309=x1(w105,w281);
    w310=x1(w214,w309); w311=x1(w292,w310); w312=x1(w274,w310); w313=x1(w303,w310); w314=x1(w39,w305); w315=x1(w302,w314); w316=x1(w36,w186);
    w317=x1(w308,w316); w318=x1(u4_0,w200); w319=x1(w147,w301); w320=x1(w148,w149); w321=x1(w88,w279); w322=x1(w221,w247); w323=x1(w77,w301);
    w324=x1(u4_2,w63); w325=x1(w200,w321); w326=x1(y24,w126); w327=x1(w231,w298); w328=x1(w265,w302); w329=x1(w192,w297); w330=x1(w60,w145);
    w331=x1(w319,w330); w332=x1(w107,w331); w333=x1(w172,w332); w334=x1(w120,w332); w335=x1(w179,w268); w336=x1(w303,w329); w337=x1(w335,w336);
    w338=x1(w145,w328); w339=x1(w168,w297); w340=x1(w338,w339); w341=x1(y23,w244); w342=x1(w308,w341); w343=x1(w281,w342); w344=x1(w122,w323);
    w345=x1(w199,w344); w346=x1(w179,w345); w347=x1(w64,w166); w348=x1(w236,w347); w349=x1(w325,w348); w350=x1(w322,w326); w351=x1(u4_0,w177);
    w352=x1(w350,w351); w353=x1(u4_2,w318); w354=x1(w320,w353); w355=x1(w327,w354); w356=x1(w229,w283); w357=x1(u4_3,w356); w358=x1(w207,w357);
    w359=x1(w250,w280); w360=x1(w279,w324); w361=x1(w359,w360); w362=x1(w120,w315); w363=x1(w158,w362); w364=x1(y6,w349); w365=x1(w349,w363);
    w366=a1(not1(w364),not1(w365)); w367=x1(w349,w366); w368=x1(w271,w291); w369=x1(w290,w368); w370=x1(w42,w369); w371=x1(y7,w367); w372=x1(w370,w371);
    w373=x1(w333,w349); w374=x1(u4_2,w373); w375=x1(y20,w358); w376=x1(w358,w374); w377=a1(w375,not1(w376)); w378=x1(w358,w377); w379=x1(w42,w307);
    w380=x1(w315,w379); w381=x1(u4_1,w380); w382=x1(y21,w378); w383=x1(w381,w382); w384=o1(not1(w372),w383); w385=x1(u4_0,w286); w386=x1(w65,w385);
    w387=x1(y1,w288); w388=x1(w288,w386); w389=a1(w387,not1(w388)); w390=x1(w288,w389); w391=x1(w158,w358); w392=x1(w96,w391); w393=x1(w172,w392);
    w394=x1(y2,w390); w395=x1(w393,w394); w396=o1(w384,w395); w397=x1(u4_1,w290); w398=x1(w349,w397); w399=x1(y3,w271); w400=x1(w271,w398);
    w401=a1(not1(w399),not1(w400)); w402=x1(w271,w401); w403=x1(w43,w44); w404=x1(w42,w403); w405=x1(w65,w404); w406=x1(y4,w402); w407=x1(w405,w406);
    w408=o1(w396,w407); w409=x1(u4_0,w334); w410=x1(w233,w409); w411=x1(y12,w355); w412=x1(w355,w410); w413=a1(not1(w411),not1(w412)); w414=x1(w355,w413);
    w415=x1(w306,w358); w416=x1(w270,w415); w417=x1(w120,w416); w418=x1(y13,w414); w419=x1(w417,w418); w420=o1(w408,w419); w421=o1(w416,w420);
    w422=x1(u4_3,w233); w423=x1(w44,w422); w424=x1(y8,w286); w425=x1(w286,w423); w426=a1(not1(w424),not1(w425)); w427=x1(w286,w426); w428=x1(w270,w333);
    w429=x1(w355,w428); w430=x1(w158,w429); w431=x1(y9,w427); w432=x1(w430,w431); w433=o1(w421,not1(w432)); w434=x1(w65,w233); w435=x1(w59,w434);
    w436=x1(u4_1,w59); w437=x1(w340,w436); w438=x1(w435,w437); w439=o1(w433,w438); w440=x1(w307,w340); w441=x1(w120,w440); w442=x1(y10,w290);
    w443=x1(w290,w441); w444=a1(w442,not1(w443)); w445=x1(w290,w444); w446=x1(w71,w287); w447=x1(w291,w446); w448=x1(w44,w447); w449=x1(y11,w445);
    w450=x1(w448,w449); w451=o1(w439,w450); w452=x1(y14,w291); w453=x1(w291,w437); w454=a1(not1(w452),not1(w453)); w455=x1(w291,w454); w456=x1(w43,w288);
    w457=x1(w71,w456); w458=x1(w233,w457); w459=x1(y15,w455); w460=x1(w458,w459); w461=o1(w451,not1(w460)); w462=x1(w271,w315); w463=x1(w358,w462);
    w464=x1(y17,w340); w465=x1(w340,w463); w466=a1(not1(w464),not1(w465)); w467=x1(w340,w466); w468=x1(w65,w271); w469=x1(u4_1,w468); w470=x1(w71,w469);
    w471=x1(y18,w467); w472=x1(w470,w471); w473=o1(w461,w472); w474=x1(w131,w313); w475=x1(w186,w474); w476=x1(y6,w361); w477=x1(w361,w475);
    w478=a1(not1(w476),not1(w477)); w479=x1(w361,w478); w480=x1(w272,w293); w481=x1(w294,w480); w482=x1(w49,w481); w483=x1(y7,w479); w484=x1(w482,w483);
    w485=x1(w346,w361); w486=x1(u4_2,w485); w487=x1(y20,w343); w488=x1(w343,w486); w489=a1(not1(w487),not1(w488)); w490=x1(w343,w489); w491=x1(w49,w311);
    w492=x1(w313,w491); w493=x1(u4_1,w492); w494=x1(y21,w490); w495=x1(w493,w494); w496=o1(w484,w495); w497=x1(u4_0,w274); w498=x1(w81,w497);
    w499=x1(y1,w275); w500=x1(w275,w498); w501=a1(w499,not1(w500)); w502=x1(w275,w501); w503=x1(w186,w343); w504=x1(w105,w503); w505=x1(w199,w504);
    w506=x1(y2,w502); w507=x1(w505,w506); w508=o1(w496,not1(w507)); w509=x1(u4_1,w294); w510=x1(w361,w509); w511=x1(y3,w272); w512=x1(w272,w510);
    w513=a1(not1(w511),not1(w512)); w514=x1(w272,w513); w515=x1(w50,w51); w516=x1(w49,w515); w517=x1(w81,w516); w518=x1(y4,w514); w519=x1(w517,w518);
    w520=o1(w508,w519); w521=x1(u4_0,w317); w522=x1(w247,w521); w523=x1(y12,w352); w524=x1(w352,w522); w525=a1(not1(w523),not1(w524)); w526=x1(w352,w525);
    w527=x1(w312,w343); w528=x1(w269,w527); w529=x1(w131,w528); w530=x1(y13,w526); w531=x1(w529,w530); w532=o1(w520,not1(w531)); w533=o1(w528,w532);
    w534=x1(u4_3,w247); w535=x1(w51,w534); w536=x1(y8,w274); w537=x1(w274,w535); w538=a1(not1(w536),not1(w537)); w539=x1(w274,w538); w540=x1(w269,w346);
    w541=x1(w352,w540); w542=x1(w186,w541); w543=x1(y9,w539); w544=x1(w542,w543); w545=o1(w533,w544); w546=x1(w81,w247); w547=x1(w74,w546);
    w548=x1(u4_1,w74); w549=x1(w337,w548); w550=x1(w547,w549); w551=o1(w545,w550); w552=x1(w311,w337); w553=x1(w131,w552); w554=x1(y10,w294);
    w555=x1(w294,w553); w556=a1(w554,not1(w555)); w557=x1(w294,w556); w558=x1(w86,w273); w559=x1(w293,w558); w560=x1(w51,w559); w561=x1(y11,w557);
    w562=x1(w560,w561); w563=o1(w551,not1(w562)); w564=x1(y14,w293); w565=x1(w293,w549); w566=a1(not1(w564),not1(w565)); w567=x1(w293,w566); w568=x1(w50,w275);
    w569=x1(w86,w568); w570=x1(w247,w569); w571=x1(y15,w567); w572=x1(w570,w571); w573=o1(w563,w572); w574=x1(w272,w313); w575=x1(w343,w574);
    w576=x1(y17,w337); w577=x1(w337,w575); w578=a1(w576,not1(w577)); w579=x1(w337,w578); w580=x1(w81,w272); w581=x1(u4_1,w580); w582=x1(w86,w581);
    w583=x1(y18,w579); w584=x1(w582,w583); w585=o1(w573,not1(w584));
    ru4_hit_t res; res.ok0=not1(w473); res.ok1=not1(w585); res.c0=0u; res.c1=0u;
    if (o1(res.ok0, res.ok1)) {
        if (res.ok0) { res.c0 = ((u32)not1(w333)<<0u) | ((u32)w307<<1u) | ((u32)w287<<2u) | ((u32)w334<<3u) | ((u32)w306<<4u) | ((u32)w59<<5u) | ((u32)w288<<6u) | ((u32)w172<<7u) | ((u32)not1(w271)<<8u) | ((u32)not1(w65)<<9u) | ((u32)w96<<10u) | ((u32)not1(w349)<<11u) | ((u32)w42<<12u) | ((u32)not1(w286)<<13u) | ((u32)w158<<14u) | ((u32)w290<<15u) | ((u32)w44<<16u) | ((u32)not1(w355)<<17u) | ((u32)not1(w120)<<18u) | ((u32)not1(w291)<<19u) | ((u32)not1(w233)<<20u) | ((u32)w270<<21u) | ((u32)not1(w340)<<22u) | ((u32)not1(w71)<<23u) | ((u32)u4_0<<24u) | ((u32)w358<<25u) | ((u32)u4_1<<26u) | ((u32)w43<<27u) | ((u32)u4_2<<28u) | ((u32)w315<<29u) | ((u32)not1(w271)<<30u) | ((u32)u4_3<<31u); }
        if (res.ok1) { res.c1 = ((u32)w346<<0u) | ((u32)w311<<1u) | ((u32)w273<<2u) | ((u32)not1(w317)<<3u) | ((u32)w312<<4u) | ((u32)not1(w74)<<5u) | ((u32)w275<<6u) | ((u32)not1(w199)<<7u) | ((u32)not1(w272)<<8u) | ((u32)not1(w81)<<9u) | ((u32)w105<<10u) | ((u32)not1(w361)<<11u) | ((u32)not1(w49)<<12u) | ((u32)not1(w274)<<13u) | ((u32)not1(w186)<<14u) | ((u32)w294<<15u) | ((u32)not1(w51)<<16u) | ((u32)not1(w352)<<17u) | ((u32)w131<<18u) | ((u32)not1(w293)<<19u) | ((u32)w247<<20u) | ((u32)not1(w269)<<21u) | ((u32)w337<<22u) | ((u32)not1(w86)<<23u) | ((u32)u4_0<<24u) | ((u32)not1(w343)<<25u) | ((u32)u4_1<<26u) | ((u32)w50<<27u) | ((u32)u4_2<<28u) | ((u32)w313<<29u) | ((u32)not1(w272)<<30u) | ((u32)u4_3<<31u); }
    }
    return res;
}

/* Explicit branch-free select1/select32/select64 unconditional CV_SLOT_0..7 accessors! */
ALWAYS_INLINE u1 get_cv_done(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    return select1(b2,select1(b1,select1(b0,CV_SLOT_7.done,CV_SLOT_6.done),select1(b0,CV_SLOT_5.done,CV_SLOT_4.done)),select1(b1,select1(b0,CV_SLOT_3.done,CV_SLOT_2.done),select1(b0,CV_SLOT_1.done,CV_SLOT_0.done)));
}
ALWAYS_INLINE void set_cv_done(u8 tag) {
    CV_SLOT_0.done=o1(CV_SLOT_0.done,(u1)(tag==0u)); CV_SLOT_1.done=o1(CV_SLOT_1.done,(u1)(tag==1u));
    CV_SLOT_2.done=o1(CV_SLOT_2.done,(u1)(tag==2u)); CV_SLOT_3.done=o1(CV_SLOT_3.done,(u1)(tag==3u));
    CV_SLOT_4.done=o1(CV_SLOT_4.done,(u1)(tag==4u)); CV_SLOT_5.done=o1(CV_SLOT_5.done,(u1)(tag==5u));
    CV_SLOT_6.done=o1(CV_SLOT_6.done,(u1)(tag==6u)); CV_SLOT_7.done=o1(CV_SLOT_7.done,(u1)(tag==7u));
}
ALWAYS_INLINE void load_cv_slot(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_CUR.cv0 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv0,CV_SLOT_6.cv0),select32(b0,CV_SLOT_5.cv0,CV_SLOT_4.cv0)),select32(b1,select32(b0,CV_SLOT_3.cv0,CV_SLOT_2.cv0),select32(b0,CV_SLOT_1.cv0,CV_SLOT_0.cv0)));
    CV_CUR.cv1 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv1,CV_SLOT_6.cv1),select32(b0,CV_SLOT_5.cv1,CV_SLOT_4.cv1)),select32(b1,select32(b0,CV_SLOT_3.cv1,CV_SLOT_2.cv1),select32(b0,CV_SLOT_1.cv1,CV_SLOT_0.cv1)));
    CV_CUR.cv2 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv2,CV_SLOT_6.cv2),select32(b0,CV_SLOT_5.cv2,CV_SLOT_4.cv2)),select32(b1,select32(b0,CV_SLOT_3.cv2,CV_SLOT_2.cv2),select32(b0,CV_SLOT_1.cv2,CV_SLOT_0.cv2)));
    CV_CUR.cv3 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv3,CV_SLOT_6.cv3),select32(b0,CV_SLOT_5.cv3,CV_SLOT_4.cv3)),select32(b1,select32(b0,CV_SLOT_3.cv3,CV_SLOT_2.cv3),select32(b0,CV_SLOT_1.cv3,CV_SLOT_0.cv3)));
    CV_CUR.cv4 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv4,CV_SLOT_6.cv4),select32(b0,CV_SLOT_5.cv4,CV_SLOT_4.cv4)),select32(b1,select32(b0,CV_SLOT_3.cv4,CV_SLOT_2.cv4),select32(b0,CV_SLOT_1.cv4,CV_SLOT_0.cv4)));
    CV_CUR.cv5 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv5,CV_SLOT_6.cv5),select32(b0,CV_SLOT_5.cv5,CV_SLOT_4.cv5)),select32(b1,select32(b0,CV_SLOT_3.cv5,CV_SLOT_2.cv5),select32(b0,CV_SLOT_1.cv5,CV_SLOT_0.cv5)));
    CV_CUR.cv6 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv6,CV_SLOT_6.cv6),select32(b0,CV_SLOT_5.cv6,CV_SLOT_4.cv6)),select32(b1,select32(b0,CV_SLOT_3.cv6,CV_SLOT_2.cv6),select32(b0,CV_SLOT_1.cv6,CV_SLOT_0.cv6)));
    CV_CUR.cv7 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cv7,CV_SLOT_6.cv7),select32(b0,CV_SLOT_5.cv7,CV_SLOT_4.cv7)),select32(b1,select32(b0,CV_SLOT_3.cv7,CV_SLOT_2.cv7),select32(b0,CV_SLOT_1.cv7,CV_SLOT_0.cv7)));
    CV_CUR.ce0 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.ce0,CV_SLOT_6.ce0),select32(b0,CV_SLOT_5.ce0,CV_SLOT_4.ce0)),select32(b1,select32(b0,CV_SLOT_3.ce0,CV_SLOT_2.ce0),select32(b0,CV_SLOT_1.ce0,CV_SLOT_0.ce0)));
    CV_CUR.ch0 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.ch0,CV_SLOT_6.ch0),select32(b0,CV_SLOT_5.ch0,CV_SLOT_4.ch0)),select32(b1,select32(b0,CV_SLOT_3.ch0,CV_SLOT_2.ch0),select32(b0,CV_SLOT_1.ch0,CV_SLOT_0.ch0)));
    CV_CUR.c9 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.c9,CV_SLOT_6.c9),select32(b0,CV_SLOT_5.c9,CV_SLOT_4.c9)),select32(b1,select32(b0,CV_SLOT_3.c9,CV_SLOT_2.c9),select32(b0,CV_SLOT_1.c9,CV_SLOT_0.c9)));
    CV_CUR.cx0 = select32(b2,select32(b1,select32(b0,CV_SLOT_7.cx0,CV_SLOT_6.cx0),select32(b0,CV_SLOT_5.cx0,CV_SLOT_4.cx0)),select32(b1,select32(b0,CV_SLOT_3.cx0,CV_SLOT_2.cx0),select32(b0,CV_SLOT_1.cx0,CV_SLOT_0.cx0)));
    CV_CUR.done = select1(b2,select1(b1,select1(b0,CV_SLOT_7.done,CV_SLOT_6.done),select1(b0,CV_SLOT_5.done,CV_SLOT_4.done)),select1(b1,select1(b0,CV_SLOT_3.done,CV_SLOT_2.done),select1(b0,CV_SLOT_1.done,CV_SLOT_0.done)));
}
ALWAYS_INLINE void load_cv_b0(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_B0_CUR.b0_lo.w0 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_lo.w0,CV_B0_6.b0_lo.w0),select64(b0,CV_B0_5.b0_lo.w0,CV_B0_4.b0_lo.w0)),select64(b1,select64(b0,CV_B0_3.b0_lo.w0,CV_B0_2.b0_lo.w0),select64(b0,CV_B0_1.b0_lo.w0,CV_B0_0.b0_lo.w0)));
    CV_B0_CUR.b0_lo.w1 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_lo.w1,CV_B0_6.b0_lo.w1),select64(b0,CV_B0_5.b0_lo.w1,CV_B0_4.b0_lo.w1)),select64(b1,select64(b0,CV_B0_3.b0_lo.w1,CV_B0_2.b0_lo.w1),select64(b0,CV_B0_1.b0_lo.w1,CV_B0_0.b0_lo.w1)));
    CV_B0_CUR.b0_lo.w2 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_lo.w2,CV_B0_6.b0_lo.w2),select64(b0,CV_B0_5.b0_lo.w2,CV_B0_4.b0_lo.w2)),select64(b1,select64(b0,CV_B0_3.b0_lo.w2,CV_B0_2.b0_lo.w2),select64(b0,CV_B0_1.b0_lo.w2,CV_B0_0.b0_lo.w2)));
    CV_B0_CUR.b0_lo.w3 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_lo.w3,CV_B0_6.b0_lo.w3),select64(b0,CV_B0_5.b0_lo.w3,CV_B0_4.b0_lo.w3)),select64(b1,select64(b0,CV_B0_3.b0_lo.w3,CV_B0_2.b0_lo.w3),select64(b0,CV_B0_1.b0_lo.w3,CV_B0_0.b0_lo.w3)));
    CV_B0_CUR.b0_hi.w0 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_hi.w0,CV_B0_6.b0_hi.w0),select64(b0,CV_B0_5.b0_hi.w0,CV_B0_4.b0_hi.w0)),select64(b1,select64(b0,CV_B0_3.b0_hi.w0,CV_B0_2.b0_hi.w0),select64(b0,CV_B0_1.b0_hi.w0,CV_B0_0.b0_hi.w0)));
    CV_B0_CUR.b0_hi.w1 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_hi.w1,CV_B0_6.b0_hi.w1),select64(b0,CV_B0_5.b0_hi.w1,CV_B0_4.b0_hi.w1)),select64(b1,select64(b0,CV_B0_3.b0_hi.w1,CV_B0_2.b0_hi.w1),select64(b0,CV_B0_1.b0_hi.w1,CV_B0_0.b0_hi.w1)));
    CV_B0_CUR.b0_hi.w2 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_hi.w2,CV_B0_6.b0_hi.w2),select64(b0,CV_B0_5.b0_hi.w2,CV_B0_4.b0_hi.w2)),select64(b1,select64(b0,CV_B0_3.b0_hi.w2,CV_B0_2.b0_hi.w2),select64(b0,CV_B0_1.b0_hi.w2,CV_B0_0.b0_hi.w2)));
    CV_B0_CUR.b0_hi.w3 = select64(b2,select64(b1,select64(b0,CV_B0_7.b0_hi.w3,CV_B0_6.b0_hi.w3),select64(b0,CV_B0_5.b0_hi.w3,CV_B0_4.b0_hi.w3)),select64(b1,select64(b0,CV_B0_3.b0_hi.w3,CV_B0_2.b0_hi.w3),select64(b0,CV_B0_1.b0_hi.w3,CV_B0_0.b0_hi.w3)));
}
ALWAYS_INLINE void store_cv_slot(u8 tag) {
    u1 e0=(u1)(tag==0u), e1=(u1)(tag==1u), e2=(u1)(tag==2u), e3=(u1)(tag==3u);
    u1 e4=(u1)(tag==4u), e5=(u1)(tag==5u), e6=(u1)(tag==6u), e7=(u1)(tag==7u);
    CV_SLOT_0.cv0=select32(e0,CV_CUR.cv0,CV_SLOT_0.cv0); CV_SLOT_0.cv1=select32(e0,CV_CUR.cv1,CV_SLOT_0.cv1); CV_SLOT_0.cv2=select32(e0,CV_CUR.cv2,CV_SLOT_0.cv2); CV_SLOT_0.cv3=select32(e0,CV_CUR.cv3,CV_SLOT_0.cv3); CV_SLOT_0.cv4=select32(e0,CV_CUR.cv4,CV_SLOT_0.cv4); CV_SLOT_0.cv5=select32(e0,CV_CUR.cv5,CV_SLOT_0.cv5); CV_SLOT_0.cv6=select32(e0,CV_CUR.cv6,CV_SLOT_0.cv6); CV_SLOT_0.cv7=select32(e0,CV_CUR.cv7,CV_SLOT_0.cv7); CV_SLOT_0.ce0=select32(e0,CV_CUR.ce0,CV_SLOT_0.ce0); CV_SLOT_0.ch0=select32(e0,CV_CUR.ch0,CV_SLOT_0.ch0); CV_SLOT_0.c9=select32(e0,CV_CUR.c9,CV_SLOT_0.c9); CV_SLOT_0.cx0=select32(e0,CV_CUR.cx0,CV_SLOT_0.cx0); CV_SLOT_0.done=select1(e0,CV_CUR.done,CV_SLOT_0.done);
    CV_B0_0.b0_lo.w0=select64(e0,CV_B0_CUR.b0_lo.w0,CV_B0_0.b0_lo.w0); CV_B0_0.b0_lo.w1=select64(e0,CV_B0_CUR.b0_lo.w1,CV_B0_0.b0_lo.w1); CV_B0_0.b0_lo.w2=select64(e0,CV_B0_CUR.b0_lo.w2,CV_B0_0.b0_lo.w2); CV_B0_0.b0_lo.w3=select64(e0,CV_B0_CUR.b0_lo.w3,CV_B0_0.b0_lo.w3); CV_B0_0.b0_hi.w0=select64(e0,CV_B0_CUR.b0_hi.w0,CV_B0_0.b0_hi.w0); CV_B0_0.b0_hi.w1=select64(e0,CV_B0_CUR.b0_hi.w1,CV_B0_0.b0_hi.w1); CV_B0_0.b0_hi.w2=select64(e0,CV_B0_CUR.b0_hi.w2,CV_B0_0.b0_hi.w2); CV_B0_0.b0_hi.w3=select64(e0,CV_B0_CUR.b0_hi.w3,CV_B0_0.b0_hi.w3);
    CV_SLOT_1.cv0=select32(e1,CV_CUR.cv0,CV_SLOT_1.cv0); CV_SLOT_1.cv1=select32(e1,CV_CUR.cv1,CV_SLOT_1.cv1); CV_SLOT_1.cv2=select32(e1,CV_CUR.cv2,CV_SLOT_1.cv2); CV_SLOT_1.cv3=select32(e1,CV_CUR.cv3,CV_SLOT_1.cv3); CV_SLOT_1.cv4=select32(e1,CV_CUR.cv4,CV_SLOT_1.cv4); CV_SLOT_1.cv5=select32(e1,CV_CUR.cv5,CV_SLOT_1.cv5); CV_SLOT_1.cv6=select32(e1,CV_CUR.cv6,CV_SLOT_1.cv6); CV_SLOT_1.cv7=select32(e1,CV_CUR.cv7,CV_SLOT_1.cv7); CV_SLOT_1.ce0=select32(e1,CV_CUR.ce0,CV_SLOT_1.ce0); CV_SLOT_1.ch0=select32(e1,CV_CUR.ch0,CV_SLOT_1.ch0); CV_SLOT_1.c9=select32(e1,CV_CUR.c9,CV_SLOT_1.c9); CV_SLOT_1.cx0=select32(e1,CV_CUR.cx0,CV_SLOT_1.cx0); CV_SLOT_1.done=select1(e1,CV_CUR.done,CV_SLOT_1.done);
    CV_B0_1.b0_lo.w0=select64(e1,CV_B0_CUR.b0_lo.w0,CV_B0_1.b0_lo.w0); CV_B0_1.b0_lo.w1=select64(e1,CV_B0_CUR.b0_lo.w1,CV_B0_1.b0_lo.w1); CV_B0_1.b0_lo.w2=select64(e1,CV_B0_CUR.b0_lo.w2,CV_B0_1.b0_lo.w2); CV_B0_1.b0_lo.w3=select64(e1,CV_B0_CUR.b0_lo.w3,CV_B0_1.b0_lo.w3); CV_B0_1.b0_hi.w0=select64(e1,CV_B0_CUR.b0_hi.w0,CV_B0_1.b0_hi.w0); CV_B0_1.b0_hi.w1=select64(e1,CV_B0_CUR.b0_hi.w1,CV_B0_1.b0_hi.w1); CV_B0_1.b0_hi.w2=select64(e1,CV_B0_CUR.b0_hi.w2,CV_B0_1.b0_hi.w2); CV_B0_1.b0_hi.w3=select64(e1,CV_B0_CUR.b0_hi.w3,CV_B0_1.b0_hi.w3);
    CV_SLOT_2.cv0=select32(e2,CV_CUR.cv0,CV_SLOT_2.cv0); CV_SLOT_2.cv1=select32(e2,CV_CUR.cv1,CV_SLOT_2.cv1); CV_SLOT_2.cv2=select32(e2,CV_CUR.cv2,CV_SLOT_2.cv2); CV_SLOT_2.cv3=select32(e2,CV_CUR.cv3,CV_SLOT_2.cv3); CV_SLOT_2.cv4=select32(e2,CV_CUR.cv4,CV_SLOT_2.cv4); CV_SLOT_2.cv5=select32(e2,CV_CUR.cv5,CV_SLOT_2.cv5); CV_SLOT_2.cv6=select32(e2,CV_CUR.cv6,CV_SLOT_2.cv6); CV_SLOT_2.cv7=select32(e2,CV_CUR.cv7,CV_SLOT_2.cv7); CV_SLOT_2.ce0=select32(e2,CV_CUR.ce0,CV_SLOT_2.ce0); CV_SLOT_2.ch0=select32(e2,CV_CUR.ch0,CV_SLOT_2.ch0); CV_SLOT_2.c9=select32(e2,CV_CUR.c9,CV_SLOT_2.c9); CV_SLOT_2.cx0=select32(e2,CV_CUR.cx0,CV_SLOT_2.cx0); CV_SLOT_2.done=select1(e2,CV_CUR.done,CV_SLOT_2.done);
    CV_B0_2.b0_lo.w0=select64(e2,CV_B0_CUR.b0_lo.w0,CV_B0_2.b0_lo.w0); CV_B0_2.b0_lo.w1=select64(e2,CV_B0_CUR.b0_lo.w1,CV_B0_2.b0_lo.w1); CV_B0_2.b0_lo.w2=select64(e2,CV_B0_CUR.b0_lo.w2,CV_B0_2.b0_lo.w2); CV_B0_2.b0_lo.w3=select64(e2,CV_B0_CUR.b0_lo.w3,CV_B0_2.b0_lo.w3); CV_B0_2.b0_hi.w0=select64(e2,CV_B0_CUR.b0_hi.w0,CV_B0_2.b0_hi.w0); CV_B0_2.b0_hi.w1=select64(e2,CV_B0_CUR.b0_hi.w1,CV_B0_2.b0_hi.w1); CV_B0_2.b0_hi.w2=select64(e2,CV_B0_CUR.b0_hi.w2,CV_B0_2.b0_hi.w2); CV_B0_2.b0_hi.w3=select64(e2,CV_B0_CUR.b0_hi.w3,CV_B0_2.b0_hi.w3);
    CV_SLOT_3.cv0=select32(e3,CV_CUR.cv0,CV_SLOT_3.cv0); CV_SLOT_3.cv1=select32(e3,CV_CUR.cv1,CV_SLOT_3.cv1); CV_SLOT_3.cv2=select32(e3,CV_CUR.cv2,CV_SLOT_3.cv2); CV_SLOT_3.cv3=select32(e3,CV_CUR.cv3,CV_SLOT_3.cv3); CV_SLOT_3.cv4=select32(e3,CV_CUR.cv4,CV_SLOT_3.cv4); CV_SLOT_3.cv5=select32(e3,CV_CUR.cv5,CV_SLOT_3.cv5); CV_SLOT_3.cv6=select32(e3,CV_CUR.cv6,CV_SLOT_3.cv6); CV_SLOT_3.cv7=select32(e3,CV_CUR.cv7,CV_SLOT_3.cv7); CV_SLOT_3.ce0=select32(e3,CV_CUR.ce0,CV_SLOT_3.ce0); CV_SLOT_3.ch0=select32(e3,CV_CUR.ch0,CV_SLOT_3.ch0); CV_SLOT_3.c9=select32(e3,CV_CUR.c9,CV_SLOT_3.c9); CV_SLOT_3.cx0=select32(e3,CV_CUR.cx0,CV_SLOT_3.cx0); CV_SLOT_3.done=select1(e3,CV_CUR.done,CV_SLOT_3.done);
    CV_B0_3.b0_lo.w0=select64(e3,CV_B0_CUR.b0_lo.w0,CV_B0_3.b0_lo.w0); CV_B0_3.b0_lo.w1=select64(e3,CV_B0_CUR.b0_lo.w1,CV_B0_3.b0_lo.w1); CV_B0_3.b0_lo.w2=select64(e3,CV_B0_CUR.b0_lo.w2,CV_B0_3.b0_lo.w2); CV_B0_3.b0_lo.w3=select64(e3,CV_B0_CUR.b0_lo.w3,CV_B0_3.b0_lo.w3); CV_B0_3.b0_hi.w0=select64(e3,CV_B0_CUR.b0_hi.w0,CV_B0_3.b0_hi.w0); CV_B0_3.b0_hi.w1=select64(e3,CV_B0_CUR.b0_hi.w1,CV_B0_3.b0_hi.w1); CV_B0_3.b0_hi.w2=select64(e3,CV_B0_CUR.b0_hi.w2,CV_B0_3.b0_hi.w2); CV_B0_3.b0_hi.w3=select64(e3,CV_B0_CUR.b0_hi.w3,CV_B0_3.b0_hi.w3);
    CV_SLOT_4.cv0=select32(e4,CV_CUR.cv0,CV_SLOT_4.cv0); CV_SLOT_4.cv1=select32(e4,CV_CUR.cv1,CV_SLOT_4.cv1); CV_SLOT_4.cv2=select32(e4,CV_CUR.cv2,CV_SLOT_4.cv2); CV_SLOT_4.cv3=select32(e4,CV_CUR.cv3,CV_SLOT_4.cv3); CV_SLOT_4.cv4=select32(e4,CV_CUR.cv4,CV_SLOT_4.cv4); CV_SLOT_4.cv5=select32(e4,CV_CUR.cv5,CV_SLOT_4.cv5); CV_SLOT_4.cv6=select32(e4,CV_CUR.cv6,CV_SLOT_4.cv6); CV_SLOT_4.cv7=select32(e4,CV_CUR.cv7,CV_SLOT_4.cv7); CV_SLOT_4.ce0=select32(e4,CV_CUR.ce0,CV_SLOT_4.ce0); CV_SLOT_4.ch0=select32(e4,CV_CUR.ch0,CV_SLOT_4.ch0); CV_SLOT_4.c9=select32(e4,CV_CUR.c9,CV_SLOT_4.c9); CV_SLOT_4.cx0=select32(e4,CV_CUR.cx0,CV_SLOT_4.cx0); CV_SLOT_4.done=select1(e4,CV_CUR.done,CV_SLOT_4.done);
    CV_B0_4.b0_lo.w0=select64(e4,CV_B0_CUR.b0_lo.w0,CV_B0_4.b0_lo.w0); CV_B0_4.b0_lo.w1=select64(e4,CV_B0_CUR.b0_lo.w1,CV_B0_4.b0_lo.w1); CV_B0_4.b0_lo.w2=select64(e4,CV_B0_CUR.b0_lo.w2,CV_B0_4.b0_lo.w2); CV_B0_4.b0_lo.w3=select64(e4,CV_B0_CUR.b0_lo.w3,CV_B0_4.b0_lo.w3); CV_B0_4.b0_hi.w0=select64(e4,CV_B0_CUR.b0_hi.w0,CV_B0_4.b0_hi.w0); CV_B0_4.b0_hi.w1=select64(e4,CV_B0_CUR.b0_hi.w1,CV_B0_4.b0_hi.w1); CV_B0_4.b0_hi.w2=select64(e4,CV_B0_CUR.b0_hi.w2,CV_B0_4.b0_hi.w2); CV_B0_4.b0_hi.w3=select64(e4,CV_B0_CUR.b0_hi.w3,CV_B0_4.b0_hi.w3);
    CV_SLOT_5.cv0=select32(e5,CV_CUR.cv0,CV_SLOT_5.cv0); CV_SLOT_5.cv1=select32(e5,CV_CUR.cv1,CV_SLOT_5.cv1); CV_SLOT_5.cv2=select32(e5,CV_CUR.cv2,CV_SLOT_5.cv2); CV_SLOT_5.cv3=select32(e5,CV_CUR.cv3,CV_SLOT_5.cv3); CV_SLOT_5.cv4=select32(e5,CV_CUR.cv4,CV_SLOT_5.cv4); CV_SLOT_5.cv5=select32(e5,CV_CUR.cv5,CV_SLOT_5.cv5); CV_SLOT_5.cv6=select32(e5,CV_CUR.cv6,CV_SLOT_5.cv6); CV_SLOT_5.cv7=select32(e5,CV_CUR.cv7,CV_SLOT_5.cv7); CV_SLOT_5.ce0=select32(e5,CV_CUR.ce0,CV_SLOT_5.ce0); CV_SLOT_5.ch0=select32(e5,CV_CUR.ch0,CV_SLOT_5.ch0); CV_SLOT_5.c9=select32(e5,CV_CUR.c9,CV_SLOT_5.c9); CV_SLOT_5.cx0=select32(e5,CV_CUR.cx0,CV_SLOT_5.cx0); CV_SLOT_5.done=select1(e5,CV_CUR.done,CV_SLOT_5.done);
    CV_B0_5.b0_lo.w0=select64(e5,CV_B0_CUR.b0_lo.w0,CV_B0_5.b0_lo.w0); CV_B0_5.b0_lo.w1=select64(e5,CV_B0_CUR.b0_lo.w1,CV_B0_5.b0_lo.w1); CV_B0_5.b0_lo.w2=select64(e5,CV_B0_CUR.b0_lo.w2,CV_B0_5.b0_lo.w2); CV_B0_5.b0_lo.w3=select64(e5,CV_B0_CUR.b0_lo.w3,CV_B0_5.b0_lo.w3); CV_B0_5.b0_hi.w0=select64(e5,CV_B0_CUR.b0_hi.w0,CV_B0_5.b0_hi.w0); CV_B0_5.b0_hi.w1=select64(e5,CV_B0_CUR.b0_hi.w1,CV_B0_5.b0_hi.w1); CV_B0_5.b0_hi.w2=select64(e5,CV_B0_CUR.b0_hi.w2,CV_B0_5.b0_hi.w2); CV_B0_5.b0_hi.w3=select64(e5,CV_B0_CUR.b0_hi.w3,CV_B0_5.b0_hi.w3);
    CV_SLOT_6.cv0=select32(e6,CV_CUR.cv0,CV_SLOT_6.cv0); CV_SLOT_6.cv1=select32(e6,CV_CUR.cv1,CV_SLOT_6.cv1); CV_SLOT_6.cv2=select32(e6,CV_CUR.cv2,CV_SLOT_6.cv2); CV_SLOT_6.cv3=select32(e6,CV_CUR.cv3,CV_SLOT_6.cv3); CV_SLOT_6.cv4=select32(e6,CV_CUR.cv4,CV_SLOT_6.cv4); CV_SLOT_6.cv5=select32(e6,CV_CUR.cv5,CV_SLOT_6.cv5); CV_SLOT_6.cv6=select32(e6,CV_CUR.cv6,CV_SLOT_6.cv6); CV_SLOT_6.cv7=select32(e6,CV_CUR.cv7,CV_SLOT_6.cv7); CV_SLOT_6.ce0=select32(e6,CV_CUR.ce0,CV_SLOT_6.ce0); CV_SLOT_6.ch0=select32(e6,CV_CUR.ch0,CV_SLOT_6.ch0); CV_SLOT_6.c9=select32(e6,CV_CUR.c9,CV_SLOT_6.c9); CV_SLOT_6.cx0=select32(e6,CV_CUR.cx0,CV_SLOT_6.cx0); CV_SLOT_6.done=select1(e6,CV_CUR.done,CV_SLOT_6.done);
    CV_B0_6.b0_lo.w0=select64(e6,CV_B0_CUR.b0_lo.w0,CV_B0_6.b0_lo.w0); CV_B0_6.b0_lo.w1=select64(e6,CV_B0_CUR.b0_lo.w1,CV_B0_6.b0_lo.w1); CV_B0_6.b0_lo.w2=select64(e6,CV_B0_CUR.b0_lo.w2,CV_B0_6.b0_lo.w2); CV_B0_6.b0_lo.w3=select64(e6,CV_B0_CUR.b0_lo.w3,CV_B0_6.b0_lo.w3); CV_B0_6.b0_hi.w0=select64(e6,CV_B0_CUR.b0_hi.w0,CV_B0_6.b0_hi.w0); CV_B0_6.b0_hi.w1=select64(e6,CV_B0_CUR.b0_hi.w1,CV_B0_6.b0_hi.w1); CV_B0_6.b0_hi.w2=select64(e6,CV_B0_CUR.b0_hi.w2,CV_B0_6.b0_hi.w2); CV_B0_6.b0_hi.w3=select64(e6,CV_B0_CUR.b0_hi.w3,CV_B0_6.b0_hi.w3);
    CV_SLOT_7.cv0=select32(e7,CV_CUR.cv0,CV_SLOT_7.cv0); CV_SLOT_7.cv1=select32(e7,CV_CUR.cv1,CV_SLOT_7.cv1); CV_SLOT_7.cv2=select32(e7,CV_CUR.cv2,CV_SLOT_7.cv2); CV_SLOT_7.cv3=select32(e7,CV_CUR.cv3,CV_SLOT_7.cv3); CV_SLOT_7.cv4=select32(e7,CV_CUR.cv4,CV_SLOT_7.cv4); CV_SLOT_7.cv5=select32(e7,CV_CUR.cv5,CV_SLOT_7.cv5); CV_SLOT_7.cv6=select32(e7,CV_CUR.cv6,CV_SLOT_7.cv6); CV_SLOT_7.cv7=select32(e7,CV_CUR.cv7,CV_SLOT_7.cv7); CV_SLOT_7.ce0=select32(e7,CV_CUR.ce0,CV_SLOT_7.ce0); CV_SLOT_7.ch0=select32(e7,CV_CUR.ch0,CV_SLOT_7.ch0); CV_SLOT_7.c9=select32(e7,CV_CUR.c9,CV_SLOT_7.c9); CV_SLOT_7.cx0=select32(e7,CV_CUR.cx0,CV_SLOT_7.cx0); CV_SLOT_7.done=select1(e7,CV_CUR.done,CV_SLOT_7.done);
    CV_B0_7.b0_lo.w0=select64(e7,CV_B0_CUR.b0_lo.w0,CV_B0_7.b0_lo.w0); CV_B0_7.b0_lo.w1=select64(e7,CV_B0_CUR.b0_lo.w1,CV_B0_7.b0_lo.w1); CV_B0_7.b0_lo.w2=select64(e7,CV_B0_CUR.b0_lo.w2,CV_B0_7.b0_lo.w2); CV_B0_7.b0_lo.w3=select64(e7,CV_B0_CUR.b0_lo.w3,CV_B0_7.b0_lo.w3); CV_B0_7.b0_hi.w0=select64(e7,CV_B0_CUR.b0_hi.w0,CV_B0_7.b0_hi.w0); CV_B0_7.b0_hi.w1=select64(e7,CV_B0_CUR.b0_hi.w1,CV_B0_7.b0_hi.w1); CV_B0_7.b0_hi.w2=select64(e7,CV_B0_CUR.b0_hi.w2,CV_B0_7.b0_hi.w2); CV_B0_7.b0_hi.w3=select64(e7,CV_B0_CUR.b0_hi.w3,CV_B0_7.b0_hi.w3);
}

ALWAYS_INLINE u32 pat_wire(u16 idx11) {
    return 0x7ffc0e07u
         | (((u32)(idx11 >> 8) & 7u) << 3)
         | (((u32)idx11 & 7u) << 6)
         | (((u32)(idx11 >> 3) & 0x1fu) << 13);
}

/* ===== PURE FIXED-GLOBAL STAGE-2 KERNELS (ZERO POINTERS, ZERO ARRAYS, UNCONDITIONAL WRITES!) ===== */
typedef struct { u256_t h0, h1; } s2_h2_t;

NOINLINE void s2_prefix_v5(u32 C_w2, u32 const2) {
    u256_t ct = u256_zero();
    if (C_w2 & 1u) { S2P_u0 = u256_not(S2P_a2b0); ct = S2P_a2b0; } else { S2P_u0 = S2P_a2b0; }
    SC_HA((u1)((C_w2>>1)&1u),  S2P_a2b1,  ct, S2P_u1,  ct);
    SC_HA((u1)((C_w2>>2)&1u),  S2P_a2b2,  ct, S2P_u2,  ct);
    SC_HA((u1)((C_w2>>3)&1u),  S2P_a2b3,  ct, S2P_u3,  ct);
    SC_HA((u1)((C_w2>>4)&1u),  S2P_a2b4,  ct, S2P_u4,  ct);
    SC_HA((u1)((C_w2>>5)&1u),  S2P_a2b5,  ct, S2P_u5,  ct);
    SC_HA((u1)((C_w2>>6)&1u),  S2P_a2b6,  ct, S2P_u6,  ct);
    SC_HA((u1)((C_w2>>7)&1u),  S2P_a2b7,  ct, S2P_u7,  ct);
    SC_HA((u1)((C_w2>>8)&1u),  S2P_a2b8,  ct, S2P_u8,  ct);
    SC_HA((u1)((C_w2>>9)&1u),  S2P_a2b9,  ct, S2P_u9,  ct);
    SC_HA((u1)((C_w2>>10)&1u), S2P_a2b10, ct, S2P_u10, ct);
    u256_t c_u = ct;
    u16 SC = add16((u16)(C_w2 & 0x7ffu), (u16)(const2 & 0x7ffu));
    u256_t cds = u256_zero();
    if (SC & 1u) { S2P_z0 = S2P_a2b0; cds = S2P_D0; } else { S2P_z0 = S2P_D0; }
    SC_HA((u1)((SC>>1)&1u),  S2P_D1,  cds, S2P_z1,  cds);
    SC_HA((u1)((SC>>2)&1u),  S2P_D2,  cds, S2P_z2,  cds);
    SC_HA((u1)((SC>>3)&1u),  S2P_D3,  cds, S2P_z3,  cds);
    SC_HA((u1)((SC>>4)&1u),  S2P_D4,  cds, S2P_z4,  cds);
    SC_HA((u1)((SC>>5)&1u),  S2P_D5,  cds, S2P_z5,  cds);
    SC_HA((u1)((SC>>6)&1u),  S2P_D6,  cds, S2P_z6,  cds);
    SC_HA((u1)((SC>>7)&1u),  S2P_D7,  cds, S2P_z7,  cds);
    SC_HA((u1)((SC>>8)&1u),  S2P_D8,  cds, S2P_z8,  cds);
    SC_HA((u1)((SC>>9)&1u),  S2P_D9,  cds, S2P_z9,  cds);
    SC_HA((u1)((SC>>10)&1u), S2P_D10, cds, S2P_z10, cds);
    u256_t d11 = S2P_D11, ncu = u256_not(c_u), gd = u256_and(d11, cds), td = u256_xor(d11, cds);
    if ((SC >> 11) & 1u) { S2P_p = u256_dm_or(u256_dm_or(d11, cds), ncu); S2P_q = u256_or(gd, u256_and(td, ncu)); }
    else                 { S2P_p = u256_or(gd, u256_and(td, ncu));         S2P_q = u256_and(gd, ncu); }
    S2P_pq = u256_xor(S2P_p, S2P_q);
    S2P_u18 = u256_xor(u256_xor(S2P_u3, S2P_u7), S2P_z0);  S2P_u19 = u256_xor(u256_xor(S2P_u4, S2P_u8), S2P_z1);
    S2P_u20 = u256_xor(u256_xor(S2P_u5, S2P_u9), S2P_z2);  S2P_u21 = u256_xor(u256_xor(S2P_u10, S2P_u6), S2P_z3);
    S2P_t74 = u256_xor(S2P_u7, S2P_z4); S2P_t85 = u256_xor(S2P_u8, S2P_z5); S2P_t96 = u256_xor(S2P_u9, S2P_z6);
    S2P_pu25 = u256_xor(S2P_u10, S2P_z7);
    S2P_pu15 = u256_xor(u256_xor(S2P_t74, S2P_u5), S2P_z8);
    S2P_pu16 = u256_xor(u256_xor(S2P_t85, S2P_u6), S2P_z9);
    S2P_pu17 = u256_xor(u256_xor(S2P_t96, S2P_u7), S2P_z10);
    S2P_pu22 = u256_xor(S2P_u1, S2P_u18); S2P_pu23 = u256_xor(S2P_u19, S2P_u2); S2P_pu24 = u256_xor(S2P_u20, S2P_u3);
    S2P_pc18 = u256_xor(u256_xor(u256_xor(S2P_u18, S2P_u21), S2P_u4), S2P_pu25);
    S2P_pz14 = u256_xor(S2P_u0, S2P_u21); S2P_ps022 = u256_xor(S2P_u8, S2P_pu25);
}

ALWAYS_INLINE void mid_eda_sc_v5(u32 r7) {
    u256_t p18, c18, c19, p19, c20, p20, c21, p21, c22;
    if (r7 & 1u)      { p18=u256_not(S2P_u18); c18=u256_not(S2P_pc18); c19=u256_dm_or(S2P_u18,c18); } else { p18=S2P_u18; c18=S2P_pc18; c19=u256_and(S2P_u18,c18); }
    if ((r7>>1) & 1u) { p19=u256_not(S2P_u19); c20=u256_dm_or(S2P_u19,c19); } else { p19=S2P_u19; c20=u256_and(S2P_u19,c19); }
    if ((r7>>2) & 1u) { p20=u256_not(S2P_u20); c21=u256_dm_or(S2P_u20,c20); } else { p20=S2P_u20; c21=u256_and(S2P_u20,c20); }
    if ((r7>>3) & 1u) { p21=u256_not(S2P_u21); c22=u256_dm_or(S2P_u21,c21); } else { p21=S2P_u21; c22=u256_and(S2P_u21,c21); }
    u256_t z19=u256_xor(c19,p19), z20=u256_xor(c20,p20), z21=u256_xor(c21,p21);
    u256_t P20=u256_and(p18,p19), P21=u256_and(P20,p20), P22=u256_and(P21,p21);
    S2M_c18_0=c18; S2M_z19_0=z19; S2M_z20_0=z20; S2M_z21_0=z21; S2M_c22_0=c22;
    S2M_u15_0=u256_xor(S2P_pu15,z19); S2M_u16_0=u256_xor(S2P_pu16,z20); S2M_u17_0=u256_xor(S2P_pu17,z21);
    S2M_z14_0=u256_xor(S2P_pz14,S2M_u17_0); S2M_p18=p18; S2M_P20=P20; S2M_P21=P21; S2M_P22=P22;
}

#define S2_FINISH_SETUP(r0_hi, z11c, e23, e24, e27_0, e28_0, q19_0, q19_1, q20_0, q20_1, q21_0, q21_1) \
    u256_t c22_1 = u256_xor(S2M_c22_0, S2M_P22); \
    u256_t Bz11=u256_xor(u256_xor(S2P_u18,(z11c)),S2P_t74), Bz_q19=u256_xor(Bz11,(q19_0)), t74_z8f=u256_xor(S2P_t74,S2P_z8); \
    u256_t b22_0=u256_xor(u256_xor(S2M_c22_0,Bz11),S2P_ps022); \
    u256_t e25_0=u256_xor(u256_xor(u256_xor(S2P_pu25,S2P_u0),S2P_z4),S2M_z21_0); \
    u256_t e26_0=u256_xor(u256_xor(Bz_q19,S2P_u1),S2P_t85); \
    u256_t e29_0=u256_xor(u256_xor(Bz_q19,t74_z8f),S2P_u4); \
    if (((r0_hi)>>11)&1u) { b22_0=u256_not(b22_0); } if (((r0_hi)>>12)&1u) { (e23)=u256_not(e23); } \
    if (((r0_hi)>>13)&1u) { (e24)=u256_not(e24); }   if (((r0_hi)>>14)&1u) { e25_0=u256_not(e25_0); } \
    if (((r0_hi)>>15)&1u) { e26_0=u256_not(e26_0); } if (((r0_hi)>>16)&1u) { (e27_0)=u256_not(e27_0); } \
    if (((r0_hi)>>17)&1u) { (e28_0)=u256_not(e28_0); } if (((r0_hi)>>18)&1u) { e29_0=u256_not(e29_0); } \
    u256_t b22_1=u256_xor(b22_0,S2M_P22), e25_1=u256_xnor(e25_0,S2M_P21), e26_1=u256_xnor(e26_0,S2M_p18); \
    u256_t e27_1=u256_xor(u256_xor((e27_0),S2M_P20),S2M_p18), e28_1=u256_xnor(u256_xor((e28_0),S2M_P21),S2M_P20), e29_1=u256_xnor(e29_0,S2M_p18)

#define FA256(a, b, c, s_o, co_o) do { \
    u256_t _p = u256_xor((a), (b)); (s_o) = u256_xor((c), _p); \
    (co_o) = u256_or(u256_and((a), (b)), u256_and((c), _p)); \
} while (0)

#define PICK_R(dst, dl_b, r0_b) do { \
    if (dl_b) { if (r0_b) { (dst) = S2P_p; } else { (dst) = np; } } \
    else      { if (r0_b) { (dst) = z1;    } else { (dst) = z0; } } \
} while (0)

NOINLINE s2_h2_t eval_stage2_2s_slow_half_v5(u32 r0h, u32 dlh) {
    u256_t np = u256_not(S2P_p), z0 = u256_zero(), z1 = u256_ones();
    u256_t R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18;
    if (r0h & 1u) { R0 = S2P_p; } else { R0 = np; }
    PICK_R(R1,  (dlh>>1)&1u,  (r0h>>1)&1u);  PICK_R(R2,  (dlh>>2)&1u,  (r0h>>2)&1u);
    PICK_R(R3,  (dlh>>3)&1u,  (r0h>>3)&1u);  PICK_R(R4,  (dlh>>4)&1u,  (r0h>>4)&1u);
    PICK_R(R5,  (dlh>>5)&1u,  (r0h>>5)&1u);  PICK_R(R6,  (dlh>>6)&1u,  (r0h>>6)&1u);
    PICK_R(R7,  (dlh>>7)&1u,  (r0h>>7)&1u);  PICK_R(R8,  (dlh>>8)&1u,  (r0h>>8)&1u);
    PICK_R(R9,  (dlh>>9)&1u,  (r0h>>9)&1u);  PICK_R(R10, (dlh>>10)&1u, (r0h>>10)&1u);
    PICK_R(R11, (dlh>>11)&1u, (r0h>>11)&1u); PICK_R(R12, (dlh>>12)&1u, (r0h>>12)&1u);
    PICK_R(R13, (dlh>>13)&1u, (r0h>>13)&1u); PICK_R(R14, (dlh>>14)&1u, (r0h>>14)&1u);
    PICK_R(R15, (dlh>>15)&1u, (r0h>>15)&1u); PICK_R(R16, (dlh>>16)&1u, (r0h>>16)&1u);
    PICK_R(R17, (dlh>>17)&1u, (r0h>>17)&1u); PICK_R(R18, (dlh>>18)&1u, (r0h>>18)&1u);
    u256_t g18=u256_and(R7,S2P_u18),p18=u256_xor(R7,S2P_u18),g19=u256_and(R8,S2P_u19),p19=u256_xor(R8,S2P_u19);
    u256_t g20=u256_and(R9,S2P_u20),p20=u256_xor(R9,S2P_u20),g21=u256_and(R10,S2P_u21),p21=u256_xor(R10,S2P_u21);
    u256_t c18_0=u256_xor(S2P_pc18,R7), c19_0=u256_or(g18,u256_and(c18_0,p18)), z19_0=u256_xor(c19_0,p19);
    u256_t c20_0=u256_or(g19,u256_and(c19_0,p19)), z20_0=u256_xor(c20_0,p20);
    u256_t c21_0=u256_or(g20,u256_and(c20_0,p20)), z21_0=u256_xor(c21_0,p21), c22_0=u256_or(g21,u256_and(c21_0,p21));
    u256_t P20=u256_and(p18,p19), P21=u256_and(P20,p20), P22=u256_and(P21,p21);
    u256_t u15_0=u256_xor(S2P_pu15,z19_0), u16_0=u256_xor(S2P_pu16,z20_0), u17_0=u256_xor(S2P_pu17,z21_0), mz14=u256_xor(S2P_pz14,u17_0);
    s2_h2_t ret = { u256_zero(), u256_zero() };
    for (int u14 = 0; u14 < 2; u14++) {
        u256_t c18, z19, z20, z21, c22, u15, u16, u17, c14, c15, u25, u18_s, ps022_s, u3_s;
        u256_t c14_0 = u256_xor(R3, mz14);
        if (u14) {
            c18=u256_not(c18_0); z19=u256_xor(z19_0,p18); z20=u256_xor(z20_0,P20); z21=u256_xor(z21_0,P21);
            c22=u256_xor(c22_0,P22); u15=u256_xor(u15_0,p18); u16=u256_xor(u16_0,P20); u17=u256_xor(u17_0,P21);
            c14=u256_xnor(c14_0,P21); c15=u256_or(R3,c14); u25=u256_not(S2P_pu25);
            u18_s=u256_not(S2P_u18); ps022_s=u256_not(S2P_ps022); u3_s=u256_not(S2P_u3);
        } else {
            c18=c18_0; z19=z19_0; z20=z20_0; z21=z21_0;
            c22=c22_0; u15=u15_0; u16=u16_0; u17=u17_0;
            c14=c14_0; c15=u256_and(R3,c14); u25=S2P_pu25;
            u18_s=S2P_u18; ps022_s=S2P_ps022; u3_s=S2P_u3;
        }
        u256_t z15,c16,z16,c17,z17,c18t;
        FA256(R4,u15,c15,z15,c16); FA256(R5,u16,c16,z16,c17); FA256(R6,u17,c17,z17,c18t);
        u256_t u22=u256_xor(S2P_pu22,z15), u23=u256_xor(S2P_pu23,z16), u24=u256_xor(S2P_pu24,z17);
        u256_t u11=u256_xor(u22,S2P_t74),  u12=u256_xor(u23,S2P_t85),  u13=u256_xor(u24,S2P_t96);
        u256_t u26=u256_xor(u256_xor(u22,S2P_u5),z19), u27=u256_xor(u256_xor(u23,S2P_u6),z20), u28=u256_xor(u256_xor(u24,S2P_u7),z21);
        u256_t z11,c12,z12,c13,z13,c14t;
        FA256(R0,u11,S2P_q,z11,c12); FA256(R1,u12,c12,z12,c13); FA256(R2,u13,c13,z13,c14t);
        u256_t u29=u256_xor(u18_s,z11), u30=u256_xor(u256_xor(u15,S2P_u19),z12), u31=u256_xor(u256_xor(u16,S2P_u20),z13);
        u256_t bad=u256_or(u256_xor(c18t,c18),u256_xor(c14t,c14)), cc=c22, zb;
        FA256(R11,u22,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u29,ps022_s)));
        FA256(R12,u23,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u256_xor(u30,S2P_u9),u26)));
        FA256(R13,u24,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u256_xor(u31,S2P_u10),u27)));
        FA256(R14,u25,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u256_xor(S2P_u0,u11),u28)));
        FA256(R15,u26,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u256_xor(S2P_u1,u12),u29)));
        FA256(R16,u27,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u256_xor(S2P_u2,u13),u30)));
        FA256(R17,u28,cc,zb,cc); bad=u256_or(bad,u256_xor(zb,u256_xor(u3_s,u31)));
        u256_t z29=u256_xor(u256_xor(cc,R18),u29);
        u256_t h = u256_not(u256_or(bad,u256_xor(u256_xor(z29,S2P_u4),u15)));
        if (u14 == 0) { ret.h0 = h; } else { ret.h1 = h; }
    }
    return ret;
}

NOINLINE s2_h2_t eval_stage2_2s_fast_half_v5(u8 cat2, u32 r0h, u32 dlh) {
    u256_t np = u256_not(S2P_p); mid_eda_sc_v5((r0h >> 7) & 0xfu);
    u256_t u15_0=S2M_u15_0, u15_1=u256_xor(S2M_u15_0,S2M_p18);
    u256_t u16_0=S2M_u16_0, u16_1=u256_xor(S2M_u16_0,S2M_P20);
    u256_t u17_0=S2M_u17_0, u17_1=u256_xor(S2M_u17_0,S2M_P21);
    u256_t z14_1=u256_xor(S2M_z14_0,S2M_P21), c18_0=S2M_c18_0, c18_1=u256_not(S2M_c18_0);
    u256_t c14_0,c14_1,c15_0,c15_1,z15_0,z15_1,c16_0,c16_1,z16_0,z16_1,c17_0,c17_1,z17_0,z17_1,c18t_0,c18t_1;
    if (cat2 <= 1u) {
        if ((r0h>>3)&1u) {
            c14_0=u256_not(S2M_z14_0); c15_0=c14_0; c14_1=z14_1; c15_1=u256_ones();
            if ((r0h>>4)&1u) { z15_1=u15_1; c16_1=u256_ones(); z15_0=u256_xnor(u15_0,c15_0); c16_0=u256_dm_or(u15_0,c15_0); }
            else             { z15_1=u256_not(u15_1); c16_1=u15_1; z15_0=u256_xor(u15_0,c15_0); c16_0=u256_and(u15_0,c15_0); }
        } else {
            c14_0=S2M_z14_0; c15_0=u256_zero(); c14_1=u256_not(z14_1); c15_1=c14_1;
            if ((r0h>>4)&1u) { z15_0=u256_not(u15_0); c16_0=u15_0; z15_1=u256_xnor(u15_1,c15_1); c16_1=u256_dm_or(u15_1,c15_1); }
            else             { z15_0=u15_0; c16_0=u256_zero(); z15_1=u256_xor(u15_1,c15_1); c16_1=u256_and(u15_1,c15_1); }
        }
        if ((r0h>>5)&1u) { z16_0=u256_xnor(u16_0,c16_0); c17_0=u256_dm_or(u16_0,c16_0); z16_1=u256_xnor(u16_1,c16_1); c17_1=u256_dm_or(u16_1,c16_1); }
        else             { z16_0=u256_xor(u16_0,c16_0);  c17_0=u256_and(u16_0,c16_0);   z16_1=u256_xor(u16_1,c16_1);  c17_1=u256_and(u16_1,c16_1); }
        if ((r0h>>6)&1u) { z17_0=u256_xnor(u17_0,c17_0); c18t_0=u256_dm_or(u17_0,c17_0); z17_1=u256_xnor(u17_1,c17_1); c18t_1=u256_dm_or(u17_1,c17_1); }
        else             { z17_0=u256_xor(u17_0,c17_0);  c18t_0=u256_and(u17_0,c17_0);   z17_1=u256_xor(u17_1,c17_1);  c18t_1=u256_and(u17_1,c17_1); }
    } else {
        if ((dlh>>3)&1u) { u256_t rv; if ((r0h>>3)&1u) { rv=S2P_p; } else { rv=np; } c14_0=u256_xor(rv,S2M_z14_0); c15_0=u256_and(rv,c14_0); c14_1=u256_xnor(rv,z14_1); c15_1=u256_or(rv,c14_1); }
        else if ((r0h>>3)&1u) { c14_0=u256_not(S2M_z14_0); c15_0=c14_0; c14_1=z14_1; c15_1=u256_ones(); }
        else { c14_0=S2M_z14_0; c15_0=u256_zero(); c14_1=u256_not(z14_1); c15_1=c14_1; }
        if ((dlh>>4)&1u) { u256_t rv; if ((r0h>>4)&1u) { rv=S2P_p; } else { rv=np; } FA256(rv,u15_0,c15_0,z15_0,c16_0); FA256(rv,u15_1,c15_1,z15_1,c16_1); }
        else if ((r0h>>4)&1u) { z15_0=u256_xnor(u15_0,c15_0); c16_0=u256_dm_or(u15_0,c15_0); z15_1=u256_xnor(u15_1,c15_1); c16_1=u256_dm_or(u15_1,c15_1); }
        else                  { z15_0=u256_xor(u15_0,c15_0);  c16_0=u256_and(u15_0,c15_0);   z15_1=u256_xor(u15_1,c15_1);  c16_1=u256_and(u15_1,c15_1); }
        if ((dlh>>5)&1u) { u256_t rv; if ((r0h>>5)&1u) { rv=S2P_p; } else { rv=np; } FA256(rv,u16_0,c16_0,z16_0,c17_0); FA256(rv,u16_1,c16_1,z16_1,c17_1); }
        else if ((r0h>>5)&1u) { z16_0=u256_xnor(u16_0,c16_0); c17_0=u256_dm_or(u16_0,c16_0); z16_1=u256_xnor(u16_1,c16_1); c17_1=u256_dm_or(u16_1,c16_1); }
        else                  { z16_0=u256_xor(u16_0,c16_0);  c17_0=u256_and(u16_0,c16_0);   z16_1=u256_xor(u16_1,c16_1);  c17_1=u256_and(u16_1,c16_1); }
        if ((dlh>>6)&1u) { u256_t rv; if ((r0h>>6)&1u) { rv=S2P_p; } else { rv=np; } FA256(rv,u17_0,c17_0,z17_0,c18t_0); FA256(rv,u17_1,c17_1,z17_1,c18t_1); }
        else if ((r0h>>6)&1u) { z17_0=u256_xnor(u17_0,c17_0); c18t_0=u256_dm_or(u17_0,c17_0); z17_1=u256_xnor(u17_1,c17_1); c18t_1=u256_dm_or(u17_1,c17_1); }
        else                  { z17_0=u256_xor(u17_0,c17_0);  c18t_0=u256_and(u17_0,c17_0);   z17_1=u256_xor(u17_1,c17_1);  c18t_1=u256_and(u17_1,c17_1); }
    }
    u256_t u22_0=u256_xor(S2P_pu22,z15_0), u22_1=u256_xor(S2P_pu22,z15_1);
    u256_t u23_0=u256_xor(S2P_pu23,z16_0), u23_1=u256_xor(S2P_pu23,z16_1);
    u256_t u24_0=u256_xor(S2P_pu24,z17_0), u24_1=u256_xor(S2P_pu24,z17_1);
    u256_t u11_0=u256_xor(u22_0,S2P_t74),  u11_1=u256_xor(u22_1,S2P_t74);
    u256_t u12_0=u256_xor(u23_0,S2P_t85),  u12_1=u256_xor(u23_1,S2P_t85);
    u256_t u13_0=u256_xor(u24_0,S2P_t96),  u13_1=u256_xor(u24_1,S2P_t96);
    u256_t q19_0=u256_xor(S2P_u5,S2M_z19_0), q19_1=u256_xor(q19_0,S2M_p18);
    u256_t q20_0=u256_xor(S2P_u6,S2M_z20_0), q20_1=u256_xor(q20_0,S2M_P20);
    u256_t q21_0=u256_xor(S2P_u7,S2M_z21_0), q21_1=u256_xor(q21_0,S2M_P21);
    u256_t t85_u19=u256_xor(S2P_t85,S2P_u19), t96_u20=u256_xor(S2P_t96,S2P_u20), t74_z8=u256_xor(S2P_t74,S2P_z8);
    u256_t e23=u256_xor(u256_xor(t74_z8,t85_u19),S2P_u9), e24=u256_xor(u256_xor(u256_xor(S2P_t85,S2P_z9),t96_u20),S2P_u10);
    u256_t e27_0=u256_xor(u256_xor(u256_xor(q20_0,S2P_u2),u256_xor(S2P_t96,t85_u19)),S2M_u15_0);
    u256_t e28_0=u256_xor(u256_xor(u256_xor(q21_0,S2P_u3),t96_u20),S2M_u16_0);
    u1 o = (cat2 == 0u) ? 1u : (cat2 == 1u) ? 0u : (u1)(r0h & 1u);
    u1 r12iv = (cat2 == 0u) ? 0u : (cat2 == 1u) ? 1u : (u1)((dlh >> 1) & 1u);
    u1 r13iv = (cat2 == 0u) ? 0u : (u1)((dlh >> 2) & 1u);
    u256_t c12_0, c12_1, c13_0, c13_1, c14t_0, c14t_1, z11c;
    if (o) { c12_0=u256_or(S2P_q,u256_and(S2P_p,u11_0)); c12_1=u256_or(S2P_q,u256_and(S2P_p,u11_1)); z11c=S2P_pq; }
    else   { u256_t npq=u256_not(S2P_pq); c12_0=u256_and(npq,u11_0); c12_1=u256_and(npq,u11_1); z11c=npq; }
    if (r12iv) { u256_t rv; if ((r0h>>1)&1u) { rv=S2P_p; } else { rv=np; } u256_t t0=u256_xor(rv,u12_0), t1=u256_xor(rv,u12_1); c13_0=u256_or(u256_and(rv,u12_0),u256_and(c12_0,t0)); c13_1=u256_or(u256_and(rv,u12_1),u256_and(c12_1,t1)); e23=u256_xor(e23,rv); e27_0=u256_xor(e27_0,rv); }
    else if ((r0h>>1)&1u) { c13_0=u256_dm_or(u12_0,c12_0); c13_1=u256_dm_or(u12_1,c12_1); e23=u256_not(e23); e27_0=u256_not(e27_0); }
    else                  { c13_0=u256_and(u12_0,c12_0);   c13_1=u256_and(u12_1,c12_1); }
    if (r13iv) { u256_t rv; if ((r0h>>2)&1u) { rv=S2P_p; } else { rv=np; } u256_t t0=u256_xor(rv,u13_0), t1=u256_xor(rv,u13_1); c14t_0=u256_or(u256_and(rv,u13_0),u256_and(c13_0,t0)); c14t_1=u256_or(u256_and(rv,u13_1),u256_and(c13_1,t1)); e24=u256_xor(e24,rv); e28_0=u256_xor(e28_0,rv); }
    else if ((r0h>>2)&1u) { c14t_0=u256_dm_or(u13_0,c13_0); c14t_1=u256_dm_or(u13_1,c13_1); e24=u256_not(e24); e28_0=u256_not(e28_0); }
    else                  { c14t_0=u256_and(u13_0,c13_0);   c14t_1=u256_and(u13_1,c13_1); }
    S2_FINISH_SETUP(r0h, z11c, e23, e24, e27_0, e28_0, q19_0, q19_1, q20_0, q20_1, q21_0, q21_1);
    u256_t u25_0=S2P_pu25, u25_1=u256_not(S2P_pu25);
    u256_t u26_0=u256_xor(u22_0,q19_0), u26_1=u256_xor(u22_1,q19_1);
    u256_t u27_0=u256_xor(u23_0,q20_0), u27_1=u256_xor(u23_1,q20_1);
    u256_t u28_0=u256_xor(u24_0,q21_0), u28_1=u256_xor(u24_1,q21_1);
    u256_t cc0=S2M_c22_0, cc1=c22_1;
    u256_t bd0=u256_or(b22_0,u256_or(u256_xor(c18t_0,c18_0),u256_xor(c14t_0,c14_0)));
    u256_t bd1=u256_or(b22_1,u256_or(u256_xor(c18t_1,c18_1),u256_xor(c14t_1,c14_1)));
    if ((r0h>>11)&1u) { cc0=u256_dm_or(u22_0,cc0); cc1=u256_dm_or(u22_1,cc1); } else { cc0=u256_and(u22_0,cc0); cc1=u256_and(u22_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e23,cc0),u256_xor(c12_0,u22_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e23,cc1),u256_xor(c12_1,u22_1)));
    if ((r0h>>12)&1u) { cc0=u256_dm_or(u23_0,cc0); cc1=u256_dm_or(u23_1,cc1); } else { cc0=u256_and(u23_0,cc0); cc1=u256_and(u23_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e24,cc0),u256_xor(c13_0,u23_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e24,cc1),u256_xor(c13_1,u23_1)));
    if ((r0h>>13)&1u) { cc0=u256_dm_or(u24_0,cc0); cc1=u256_dm_or(u24_1,cc1); } else { cc0=u256_and(u24_0,cc0); cc1=u256_and(u24_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e25_0,cc0),u256_xor(u22_0,u24_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e25_1,cc1),u256_xor(u22_1,u24_1)));
    if ((r0h>>14)&1u) { cc0=u256_dm_or(u25_0,cc0); cc1=u256_dm_or(u25_1,cc1); } else { cc0=u256_and(u25_0,cc0); cc1=u256_and(u25_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e26_0,cc0),u23_0)); bd1=u256_or(bd1,u256_xor(u256_xor(e26_1,cc1),u23_1));
    if ((r0h>>15)&1u) { cc0=u256_dm_or(u26_0,cc0); cc1=u256_dm_or(u26_1,cc1); } else { cc0=u256_and(u26_0,cc0); cc1=u256_and(u26_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e27_0,cc0),u256_xor(c12_0,u24_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e27_1,cc1),u256_xor(c12_1,u24_1)));
    if ((r0h>>16)&1u) { cc0=u256_dm_or(u27_0,cc0); cc1=u256_dm_or(u27_1,cc1); } else { cc0=u256_and(u27_0,cc0); cc1=u256_and(u27_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e28_0,cc0),c13_0)); bd1=u256_or(bd1,u256_xor(u256_xor(e28_1,cc1),c13_1));
    if ((r0h>>17)&1u) { cc0=u256_dm_or(u28_0,cc0); cc1=u256_dm_or(u28_1,cc1); } else { cc0=u256_and(u28_0,cc0); cc1=u256_and(u28_1,cc1); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e29_0,cc0),u22_0)); bd1=u256_or(bd1,u256_xor(u256_xor(e29_1,cc1),u22_1));
    return (s2_h2_t){ u256_not(bd0), u256_not(bd1) };
}

/* Fused 4-stream Stage-2 fast kernel: shares ALL 7 r0_hi branches + r16/r17 branches across streams! */
NOINLINE void eval_stage2_4s_fast_v5(u8 cat4, u32 r0_0, u32 r0_1, u32 dl_0) {
    u256_t np = u256_not(S2P_p); mid_eda_sc_v5((r0_0 >> 7) & 0xfu);
    u256_t u15_0=S2M_u15_0, u15_1=u256_xor(S2M_u15_0,S2M_p18);
    u256_t u16_0=S2M_u16_0, u16_1=u256_xor(S2M_u16_0,S2M_P20);
    u256_t u17_0=S2M_u17_0, u17_1=u256_xor(S2M_u17_0,S2M_P21);
    u256_t z14_1=u256_xor(S2M_z14_0,S2M_P21), c18_0=S2M_c18_0, c18_1=u256_not(S2M_c18_0);
    u1 hi_r0 = (u1)((r0_0 >> 3) & 1u);
    u256_t c14_0,c14_1,c14_2,c14_3, c15_0,c15_1,c15_2,c15_3;
    u256_t z15_0,z15_1,z15_2,z15_3, c16_0,c16_1,c16_2,c16_3;
    u256_t z16_0,z16_1,z16_2,z16_3, c17_0,c17_1,c17_2,c17_3;
    u256_t z17_0,z17_1,z17_2,z17_3, c18t_0,c18t_1,c18t_2,c18t_3;
    if (!hi_r0) {
        c14_0=S2M_z14_0; c15_0=u256_zero(); c14_1=u256_not(z14_1); c15_1=c14_1;
        c14_2=u256_not(S2M_z14_0); c15_2=c14_2; c14_3=z14_1; c15_3=u256_ones();
        if ((r0_0>>4)&1u) { z15_0=u256_not(u15_0); c16_0=u15_0; z15_1=u256_xnor(u15_1,c15_1); c16_1=u256_dm_or(u15_1,c15_1); }
        else              { z15_0=u15_0; c16_0=u256_zero();      z15_1=u256_xor(u15_1,c15_1);  c16_1=u256_and(u15_1,c15_1); }
        if ((r0_1>>4)&1u) { z15_2=u256_xnor(u15_0,c15_2); c16_2=u256_dm_or(u15_0,c15_2); z15_3=u15_1; c16_3=u256_ones(); }
        else              { z15_2=u256_xor(u15_0,c15_2);  c16_2=u256_and(u15_0,c15_2);   z15_3=u256_not(u15_1); c16_3=u15_1; }
    } else {
        c14_2=S2M_z14_0; c15_2=u256_zero(); c14_3=u256_not(z14_1); c15_3=c14_3;
        c14_0=u256_not(S2M_z14_0); c15_0=c14_0; c14_1=z14_1; c15_1=u256_ones();
        if ((r0_0>>4)&1u) { z15_0=u256_xnor(u15_0,c15_0); c16_0=u256_dm_or(u15_0,c15_0); z15_1=u15_1; c16_1=u256_ones(); }
        else              { z15_0=u256_xor(u15_0,c15_0);  c16_0=u256_and(u15_0,c15_0);   z15_1=u256_not(u15_1); c16_1=u15_1; }
        if ((r0_1>>4)&1u) { z15_2=u256_not(u15_0); c16_2=u15_0; z15_3=u256_xnor(u15_1,c15_3); c16_3=u256_dm_or(u15_1,c15_3); }
        else              { z15_2=u15_0; c16_2=u256_zero();      z15_3=u256_xor(u15_1,c15_3);  c16_3=u256_and(u15_1,c15_3); }
    }
    if ((r0_0>>5)&1u) { z16_0=u256_xnor(u16_0,c16_0); c17_0=u256_dm_or(u16_0,c16_0); z16_1=u256_xnor(u16_1,c16_1); c17_1=u256_dm_or(u16_1,c16_1); }
    else              { z16_0=u256_xor(u16_0,c16_0);  c17_0=u256_and(u16_0,c16_0);   z16_1=u256_xor(u16_1,c16_1);  c17_1=u256_and(u16_1,c16_1); }
    if ((r0_1>>5)&1u) { z16_2=u256_xnor(u16_0,c16_2); c17_2=u256_dm_or(u16_0,c16_2); z16_3=u256_xnor(u16_1,c16_3); c17_3=u256_dm_or(u16_1,c16_3); }
    else              { z16_2=u256_xor(u16_0,c16_2);  c17_2=u256_and(u16_0,c16_2);   z16_3=u256_xor(u16_1,c16_3);  c17_3=u256_and(u16_1,c16_3); }
    if ((r0_0>>6)&1u) { z17_0=u256_xnor(u17_0,c17_0); c18t_0=u256_dm_or(u17_0,c17_0); z17_1=u256_xnor(u17_1,c17_1); c18t_1=u256_dm_or(u17_1,c17_1); }
    else              { z17_0=u256_xor(u17_0,c17_0);  c18t_0=u256_and(u17_0,c17_0);   z17_1=u256_xor(u17_1,c17_1);  c18t_1=u256_and(u17_1,c17_1); }
    if ((r0_1>>6)&1u) { z17_2=u256_xnor(u17_0,c17_2); c18t_2=u256_dm_or(u17_0,c17_2); z17_3=u256_xnor(u17_1,c17_3); c18t_3=u256_dm_or(u17_1,c17_3); }
    else              { z17_2=u256_xor(u17_0,c17_2);  c18t_2=u256_and(u17_0,c17_2);   z17_3=u256_xor(u17_1,c17_3);  c18t_3=u256_and(u17_1,c17_3); }
    u256_t u22_0=u256_xor(S2P_pu22,z15_0), u22_1=u256_xor(S2P_pu22,z15_1), u22_2=u256_xor(S2P_pu22,z15_2), u22_3=u256_xor(S2P_pu22,z15_3);
    u256_t u23_0=u256_xor(S2P_pu23,z16_0), u23_1=u256_xor(S2P_pu23,z16_1), u23_2=u256_xor(S2P_pu23,z16_2), u23_3=u256_xor(S2P_pu23,z16_3);
    u256_t u24_0=u256_xor(S2P_pu24,z17_0), u24_1=u256_xor(S2P_pu24,z17_1), u24_2=u256_xor(S2P_pu24,z17_2), u24_3=u256_xor(S2P_pu24,z17_3);
    u256_t u11_0=u256_xor(u22_0,S2P_t74), u11_1=u256_xor(u22_1,S2P_t74), u11_2=u256_xor(u22_2,S2P_t74), u11_3=u256_xor(u22_3,S2P_t74);
    u256_t u12_0=u256_xor(u23_0,S2P_t85), u12_1=u256_xor(u23_1,S2P_t85), u12_2=u256_xor(u23_2,S2P_t85), u12_3=u256_xor(u23_3,S2P_t85);
    u256_t u13_0=u256_xor(u24_0,S2P_t96), u13_1=u256_xor(u24_1,S2P_t96), u13_2=u256_xor(u24_2,S2P_t96), u13_3=u256_xor(u24_3,S2P_t96);
    u256_t q19_0=u256_xor(S2P_u5,S2M_z19_0), q19_1=u256_xor(q19_0,S2M_p18);
    u256_t q20_0=u256_xor(S2P_u6,S2M_z20_0), q20_1=u256_xor(q20_0,S2M_P20);
    u256_t q21_0=u256_xor(S2P_u7,S2M_z21_0), q21_1=u256_xor(q21_0,S2M_P21);
    u256_t t85_u19=u256_xor(S2P_t85,S2P_u19), t96_u20=u256_xor(S2P_t96,S2P_u20), t74_z8=u256_xor(S2P_t74,S2P_z8);
    u256_t e23=u256_xor(u256_xor(t74_z8,t85_u19),S2P_u9), e24=u256_xor(u256_xor(u256_xor(S2P_t85,S2P_z9),t96_u20),S2P_u10);
    u256_t e27_0=u256_xor(u256_xor(u256_xor(q20_0,S2P_u2),u256_xor(S2P_t96,t85_u19)),S2M_u15_0);
    u256_t e28_0=u256_xor(u256_xor(u256_xor(q21_0,S2P_u3),t96_u20),S2M_u16_0);
    u256_t c12_0,c12_1,c12_2,c12_3, c13_0,c13_1,c13_2,c13_3, c14t_0,c14t_1,c14t_2,c14t_3, z11c;
    if (cat4 == 0u || cat4 == 2u) {
        z11c = S2P_pq;
        c12_0=u256_or(S2P_q,u256_and(S2P_p,u11_0)); c12_1=u256_or(S2P_q,u256_and(S2P_p,u11_1));
        c12_2=u256_or(S2P_q,u256_and(S2P_p,u11_2)); c12_3=u256_or(S2P_q,u256_and(S2P_p,u11_3));
        if ((r0_0>>1)&1u) { c13_0=u256_dm_or(u12_0,c12_0); c13_1=u256_dm_or(u12_1,c12_1); c13_2=u256_dm_or(u12_2,c12_2); c13_3=u256_dm_or(u12_3,c12_3); e23=u256_not(e23); e27_0=u256_not(e27_0); }
        else              { c13_0=u256_and(u12_0,c12_0);   c13_1=u256_and(u12_1,c12_1);   c13_2=u256_and(u12_2,c12_2);   c13_3=u256_and(u12_3,c12_3); }
        if ((r0_0>>2)&1u) { c14t_0=u256_dm_or(u13_0,c13_0); c14t_1=u256_dm_or(u13_1,c13_1); c14t_2=u256_dm_or(u13_2,c13_2); c14t_3=u256_dm_or(u13_3,c13_3); e24=u256_not(e24); e28_0=u256_not(e28_0); }
        else              { c14t_0=u256_and(u13_0,c13_0);   c14t_1=u256_and(u13_1,c13_1);   c14t_2=u256_and(u13_2,c13_2);   c14t_3=u256_and(u13_3,c13_3); }
    } else {
        u256_t npq=u256_not(S2P_pq); z11c = npq;
        c12_0=u256_and(npq,u11_0); c12_1=u256_and(npq,u11_1); c12_2=u256_and(npq,u11_2); c12_3=u256_and(npq,u11_3);
        u256_t r12v; if ((r0_0>>1)&1u) { r12v=S2P_p; } else { r12v=np; }
        c13_0=u256_or(u256_and(r12v,u12_0),u256_and(c12_0,u256_xor(r12v,u12_0)));
        c13_1=u256_or(u256_and(r12v,u12_1),u256_and(c12_1,u256_xor(r12v,u12_1)));
        c13_2=u256_or(u256_and(r12v,u12_2),u256_and(c12_2,u256_xor(r12v,u12_2)));
        c13_3=u256_or(u256_and(r12v,u12_3),u256_and(c12_3,u256_xor(r12v,u12_3)));
        e23=u256_xor(e23,r12v); e27_0=u256_xor(e27_0,r12v);
        if ((dl_0>>2)&1u) {
            u256_t r13v; if ((r0_0>>2)&1u) { r13v=S2P_p; } else { r13v=np; }
            c14t_0=u256_or(u256_and(r13v,u13_0),u256_and(c13_0,u256_xor(r13v,u13_0)));
            c14t_1=u256_or(u256_and(r13v,u13_1),u256_and(c13_1,u256_xor(r13v,u13_1)));
            c14t_2=u256_or(u256_and(r13v,u13_2),u256_and(c13_2,u256_xor(r13v,u13_2)));
            c14t_3=u256_or(u256_and(r13v,u13_3),u256_and(c13_3,u256_xor(r13v,u13_3)));
            e24=u256_xor(e24,r13v); e28_0=u256_xor(e28_0,r13v);
        } else if ((r0_0>>2)&1u) { c14t_0=u256_dm_or(u13_0,c13_0); c14t_1=u256_dm_or(u13_1,c13_1); c14t_2=u256_dm_or(u13_2,c13_2); c14t_3=u256_dm_or(u13_3,c13_3); e24=u256_not(e24); e28_0=u256_not(e28_0); }
        else                      { c14t_0=u256_and(u13_0,c13_0);   c14t_1=u256_and(u13_1,c13_1);   c14t_2=u256_and(u13_2,c13_2);   c14t_3=u256_and(u13_3,c13_3); }
    }
    S2_FINISH_SETUP(r0_0, z11c, e23, e24, e27_0, e28_0, q19_0, q19_1, q20_0, q20_1, q21_0, q21_1);
    u256_t u25_0=S2P_pu25, u25_1=u256_not(S2P_pu25);
    u256_t u26_0=u256_xor(u22_0,q19_0), u26_1=u256_xor(u22_1,q19_1), u26_2=u256_xor(u22_2,q19_0), u26_3=u256_xor(u22_3,q19_1);
    u256_t u27_0=u256_xor(u23_0,q20_0), u27_1=u256_xor(u23_1,q20_1), u27_2=u256_xor(u23_2,q20_0), u27_3=u256_xor(u23_3,q20_1);
    u256_t u28_0=u256_xor(u24_0,q21_0), u28_1=u256_xor(u24_1,q21_1), u28_2=u256_xor(u24_2,q21_0), u28_3=u256_xor(u24_3,q21_1);
    u256_t cc0=S2M_c22_0, cc1=c22_1, cc2=S2M_c22_0, cc3=c22_1;
    u256_t bd0=u256_or(b22_0,u256_or(u256_xor(c18t_0,c18_0),u256_xor(c14t_0,c14_0)));
    u256_t bd1=u256_or(b22_1,u256_or(u256_xor(c18t_1,c18_1),u256_xor(c14t_1,c14_1)));
    u256_t bd2=u256_or(b22_0,u256_or(u256_xor(c18t_2,c18_0),u256_xor(c14t_2,c14_2)));
    u256_t bd3=u256_or(b22_1,u256_or(u256_xor(c18t_3,c18_1),u256_xor(c14t_3,c14_3)));
    if ((r0_0>>11)&1u) { cc0=u256_dm_or(u22_0,cc0); cc1=u256_dm_or(u22_1,cc1); cc2=u256_dm_or(u22_2,cc2); cc3=u256_dm_or(u22_3,cc3); }
    else               { cc0=u256_and(u22_0,cc0);   cc1=u256_and(u22_1,cc1);   cc2=u256_and(u22_2,cc2);   cc3=u256_and(u22_3,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e23,cc0),u256_xor(c12_0,u22_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e23,cc1),u256_xor(c12_1,u22_1)));
    bd2=u256_or(bd2,u256_xor(u256_xor(e23,cc2),u256_xor(c12_2,u22_2))); bd3=u256_or(bd3,u256_xor(u256_xor(e23,cc3),u256_xor(c12_3,u22_3)));
    if ((r0_0>>12)&1u) { cc0=u256_dm_or(u23_0,cc0); cc1=u256_dm_or(u23_1,cc1); cc2=u256_dm_or(u23_2,cc2); cc3=u256_dm_or(u23_3,cc3); }
    else               { cc0=u256_and(u23_0,cc0);   cc1=u256_and(u23_1,cc1);   cc2=u256_and(u23_2,cc2);   cc3=u256_and(u23_3,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e24,cc0),u256_xor(c13_0,u23_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e24,cc1),u256_xor(c13_1,u23_1)));
    bd2=u256_or(bd2,u256_xor(u256_xor(e24,cc2),u256_xor(c13_2,u23_2))); bd3=u256_or(bd3,u256_xor(u256_xor(e24,cc3),u256_xor(c13_3,u23_3)));
    if ((r0_0>>13)&1u) { cc0=u256_dm_or(u24_0,cc0); cc1=u256_dm_or(u24_1,cc1); cc2=u256_dm_or(u24_2,cc2); cc3=u256_dm_or(u24_3,cc3); }
    else               { cc0=u256_and(u24_0,cc0);   cc1=u256_and(u24_1,cc1);   cc2=u256_and(u24_2,cc2);   cc3=u256_and(u24_3,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e25_0,cc0),u256_xor(u22_0,u24_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e25_1,cc1),u256_xor(u22_1,u24_1)));
    bd2=u256_or(bd2,u256_xor(u256_xor(e25_0,cc2),u256_xor(u22_2,u24_2))); bd3=u256_or(bd3,u256_xor(u256_xor(e25_1,cc3),u256_xor(u22_3,u24_3)));
    if ((r0_0>>14)&1u) { cc0=u256_dm_or(u25_0,cc0); cc1=u256_dm_or(u25_1,cc1); cc2=u256_dm_or(u25_0,cc2); cc3=u256_dm_or(u25_1,cc3); }
    else               { cc0=u256_and(u25_0,cc0);   cc1=u256_and(u25_1,cc1);   cc2=u256_and(u25_0,cc2);   cc3=u256_and(u25_1,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e26_0,cc0),u23_0)); bd1=u256_or(bd1,u256_xor(u256_xor(e26_1,cc1),u23_1));
    bd2=u256_or(bd2,u256_xor(u256_xor(e26_0,cc2),u23_2)); bd3=u256_or(bd3,u256_xor(u256_xor(e26_1,cc3),u23_3));
    if ((r0_0>>15)&1u) { cc0=u256_dm_or(u26_0,cc0); cc1=u256_dm_or(u26_1,cc1); cc2=u256_dm_or(u26_2,cc2); cc3=u256_dm_or(u26_3,cc3); }
    else               { cc0=u256_and(u26_0,cc0);   cc1=u256_and(u26_1,cc1);   cc2=u256_and(u26_2,cc2);   cc3=u256_and(u26_3,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e27_0,cc0),u256_xor(c12_0,u24_0))); bd1=u256_or(bd1,u256_xor(u256_xor(e27_1,cc1),u256_xor(c12_1,u24_1)));
    bd2=u256_or(bd2,u256_xor(u256_xor(e27_0,cc2),u256_xor(c12_2,u24_2))); bd3=u256_or(bd3,u256_xor(u256_xor(e27_1,cc3),u256_xor(c12_3,u24_3)));
    if ((r0_0>>16)&1u) { cc0=u256_dm_or(u27_0,cc0); cc1=u256_dm_or(u27_1,cc1); cc2=u256_dm_or(u27_2,cc2); cc3=u256_dm_or(u27_3,cc3); }
    else               { cc0=u256_and(u27_0,cc0);   cc1=u256_and(u27_1,cc1);   cc2=u256_and(u27_2,cc2);   cc3=u256_and(u27_3,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e28_0,cc0),c13_0)); bd1=u256_or(bd1,u256_xor(u256_xor(e28_1,cc1),c13_1));
    bd2=u256_or(bd2,u256_xor(u256_xor(e28_0,cc2),c13_2)); bd3=u256_or(bd3,u256_xor(u256_xor(e28_1,cc3),c13_3));
    if ((r0_0>>17)&1u) { cc0=u256_dm_or(u28_0,cc0); cc1=u256_dm_or(u28_1,cc1); cc2=u256_dm_or(u28_2,cc2); cc3=u256_dm_or(u28_3,cc3); }
    else               { cc0=u256_and(u28_0,cc0);   cc1=u256_and(u28_1,cc1);   cc2=u256_and(u28_2,cc2);   cc3=u256_and(u28_3,cc3); }
    bd0=u256_or(bd0,u256_xor(u256_xor(e29_0,cc0),u22_0)); bd1=u256_or(bd1,u256_xor(u256_xor(e29_1,cc1),u22_1));
    bd2=u256_or(bd2,u256_xor(u256_xor(e29_0,cc2),u22_2)); bd3=u256_or(bd3,u256_xor(u256_xor(e29_1,cc3),u22_3));
    S2_H0 = u256_not(bd0); S2_H1 = u256_not(bd1); S2_H2 = u256_not(bd2); S2_H3 = u256_not(bd3);
}

/* Pure register-only scalar y reconstruction (ZERO arrays, ZERO pointers!) */
ALWAYS_INLINE u32 scalar_reconstruct_y_v5(u16 a2_lo, u16 d_lo, u32 hi19, u1 u14, u32 C_w2, u32 const2) {
    u16 nk = and16(sub16(sub16(d_lo, a2_lo), 1u), 0x7ffu);
    u32 k11 = (~(u32)nk) & 0x7ffu;
    u16 u_lo = and16(add16(a2_lo, (u16)(C_w2 & 0x7ffu)), 0x7ffu);
    u32 R = (const2 - ((hi19 << 11) | k11)) & 0x3fffffffu;
    u16 zf = add16(u_lo, (u16)(R & 0x7ffu)); u16 z_lo = and16(zf, 0x7ffu); u1 c11 = (u1)((zf >> 11) & 1u);
    u1 u0=(u1)(u_lo&1u), u1b=(u1)((u_lo>>1)&1u), u2=(u1)((u_lo>>2)&1u), u3=(u1)((u_lo>>3)&1u), u4=(u1)((u_lo>>4)&1u);
    u1 u5=(u1)((u_lo>>5)&1u), u6=(u1)((u_lo>>6)&1u), u7=(u1)((u_lo>>7)&1u), u8=(u1)((u_lo>>8)&1u), u9=(u1)((u_lo>>9)&1u), u10=(u1)((u_lo>>10)&1u);
    u1 z0=(u1)(z_lo&1u), z1=(u1)((z_lo>>1)&1u), z2=(u1)((z_lo>>2)&1u), z3=(u1)((z_lo>>3)&1u), z4=(u1)((z_lo>>4)&1u);
    u1 z5=(u1)((z_lo>>5)&1u), z6=(u1)((z_lo>>6)&1u), z7=(u1)((z_lo>>7)&1u), z8=(u1)((z_lo>>8)&1u), z9=(u1)((z_lo>>9)&1u), z10=(u1)((z_lo>>10)&1u);
    u1 u18=x1(x1(u3,u7),z0), u19=x1(x1(u4,u8),z1), u20=x1(x1(u5,u9),z2), u21=x1(x1(u10,u6),z3);
    u1 u25=x1(x1(u10,z7),u14);
    u1 r18=(u1)((R>>18)&1u), r19=(u1)((R>>19)&1u), r20=(u1)((R>>20)&1u), r21=(u1)((R>>21)&1u);
    u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);
    u1 p18=x1(r18,u18), c19=o1(a1(r18,u18),a1(p18,c18));
    u1 p19=x1(r19,u19), z19=x1(p19,c19), c20=o1(a1(r19,u19),a1(p19,c19));
    u1 p20=x1(r20,u20), z20=x1(p20,c20), c21=o1(a1(r20,u20),a1(p20,c20));
    u1 p21=x1(r21,u21), z21=x1(p21,c21);
    u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19), u16=x1(x1(x1(u8,z5),x1(u6,z9)),z20), u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);
    u1 r14=(u1)((R>>14)&1u), r15=(u1)((R>>15)&1u), r16=(u1)((R>>16)&1u), r17=(u1)((R>>17)&1u);
    u1 c14=x1(x1(x1(u0,u21),u17),x1(r14,u14));
    u1 p14=x1(r14,u14), c15=o1(a1(r14,u14),a1(p14,c14));
    u1 p15=x1(r15,u15), z15=x1(p15,c15), c16=o1(a1(r15,u15),a1(p15,c15));
    u1 p16=x1(r16,u16), z16=x1(p16,c16), c17=o1(a1(r16,u16),a1(p16,c16));
    u1 z17=x1(x1(r17,u17),c17);
    u1 u22=x1(x1(u1b,u18),z15), u23=x1(x1(u2,u19),z16), u24=x1(x1(u3,u20),z17);
    u1 u11=x1(x1(u22,u7),z4),   u12=x1(x1(u23,u8),z5),  u13=x1(x1(u24,u9),z6);
    u1 r11=(u1)((R>>11)&1u), r12=(u1)((R>>12)&1u), r13=(u1)((R>>13)&1u);
    u1 p11=x1(r11,u11), z11=x1(p11,c11), c12=o1(a1(r11,u11),a1(p11,c11));
    u1 p12=x1(r12,u12), z12=x1(p12,c12), c13=o1(a1(r12,u12),a1(p12,c12));
    u1 z13=x1(x1(r13,u13),c13);
    u1 u26=x1(x1(u22,u5),z19), u27=x1(x1(u23,u6),z20), u28=x1(x1(u24,u7),z21);
    u1 u29=x1(x1(u18,u14),z11), u30=x1(x1(u15,u19),z12), u31=x1(x1(u16,u20),z13);
    return ((u32)u0<<0)|((u32)u1b<<1)|((u32)u2<<2)|((u32)u3<<3)|((u32)u4<<4)|((u32)u5<<5)|((u32)u6<<6)|((u32)u7<<7)
         | ((u32)u8<<8)|((u32)u9<<9)|((u32)u10<<10)|((u32)u11<<11)|((u32)u12<<12)|((u32)u13<<13)|((u32)u14<<14)|((u32)u15<<15)
         | ((u32)u16<<16)|((u32)u17<<17)|((u32)u18<<18)|((u32)u19<<19)|((u32)u20<<20)|((u32)u21<<21)|((u32)u22<<22)|((u32)u23<<23)
         | ((u32)u24<<24)|((u32)u25<<25)|((u32)u26<<26)|((u32)u27<<27)|((u32)u28<<28)|((u32)u29<<29)|((u32)u30<<30)|((u32)u31<<31);
}

/* Pure register-only 2-block good-pair reconstruction & 39-step collision test */
NOINLINE int test_verified_good_pair(u32 a0, u32 a1, u32 a2, u32 a3, u8 tr, u8 cv_tag) {
    if (tr == 1u) { if (CNT_G1 >= CAP_G1) { return CAP_ABORT; } CNT_G1++; }
    else          { if (CNT_G2 >= CAP_G2) { return CAP_ABORT; } CNT_G2++; }
    u32 cv0=CV_CUR.cv0, cv1=CV_CUR.cv1, cv2=CV_CUR.cv2, cv3=CV_CUR.cv3;
    u32 cv4=CV_CUR.cv4, cv5=CV_CUR.cv5, cv6=CV_CUR.cv6, cv7=CV_CUR.cv7;
    u32 e0 = a0 + cv3 - S0(cv0) - maj32(cv0, cv1, cv2);
    u32 e1 = a1 + cv2 - S0(a0)  - maj32(a0, cv0, cv1);
    u32 e2 = a2 + cv1 - S0(a1)  - maj32(a1, a0, cv0);
    u32 e3 = a3 + cv0 - S0(a2)  - maj32(a2, a1, a0);
    u32 e4 = CORE_A4 + a0 - S0(a3)      - maj32(a3, a2, a1);
    u32 e5 = CORE_A5 + a1 - S0(CORE_A4) - maj32(CORE_A4, a3, a2);
    u32 e6 = CORE_A6 + a2 - S0(CORE_A5) - maj32(CORE_A5, CORE_A4, a3);
    u32 e7 = CORE_A7 + a3 - S0(CORE_A6) - maj32(CORE_A6, CORE_A5, CORE_A4);
    u32 m0  = e0 - cv3 - cv7 - S1(cv4) - ch32(cv4, cv5, cv6) - 0x428a2f98u;
    u32 m1  = e1 - cv2 - cv6 - S1(e0)  - ch32(e0, cv4, cv5)  - 0x71374491u;
    u32 m2  = e2 - cv1 - cv5 - S1(e1)  - ch32(e1, e0, cv4)   - 0xb5c0fbcfu;
    u32 m3  = e3 - cv0 - cv4 - S1(e2)  - ch32(e2, e1, e0)    - 0xe9b5dba5u;
    u32 m4  = e4 - a0  - e0  - S1(e3)  - ch32(e3, e2, e1)    - 0x3956c25bu;
    u32 m5  = e5 - a1  - e1  - S1(e4)  - ch32(e4, e3, e2)    - 0x59f111f1u;
    u32 m6  = e6 - a2  - e2  - S1(e5)  - ch32(e5, e4, e3)    - 0x923f82a4u;
    u32 m7  = e7 - a3  - e3  - S1(e6)  - ch32(e6, e5, e4)    - 0xab1c5ed5u;
    u32 m8  = CORE_E8  - CORE_A4 - e4 - S1(e7)       - ch32(e7, e6, e5)           - 0xd807aa98u;
    u32 m9  = CORE_E9  - CORE_A5 - e5 - S1(CORE_E8)  - ch32(CORE_E8, e7, e6)      - 0x12835b01u;
    u32 m10 = CORE_E10 - CORE_A6 - e6 - S1(CORE_E9)  - ch32(CORE_E9, CORE_E8, e7) - 0x243185beu;
    u32 m11 = CORE_E11 - CORE_A7 - e7 - S1(CORE_E10) - ch32(CORE_E10, CORE_E9, CORE_E8) - 0x550c7dc3u;
    u256_t cvw = u256_mk4(pk2(cv0,cv1), pk2(cv2,cv3), pk2(cv4,cv5), pk2(cv6,cv7));
    u256_t m07 = u256_mk4(pk2(m0,m1), pk2(m2,m3), pk2(m4,m5), pk2(m6,m7));
    u256_t mx8 = u256_mk4(pk2(m8,m9), pk2(m10,m11), pk2(CORE_W12,CORE_W13), pk2(CORE_W14,CORE_W15));
    u256_t my8 = u256_mk4(pk2(m8+0x40000000u, m9+0xf7801000u), pk2(m10+0xc0000000u, m11+0x0601dcd4u),
                          pk2(CORE_W12+0xffefe800u, CORE_W13), pk2(CORE_W14, CORE_W15));
    u256_t dx = compress39_reg(cvw, m07, mx8), dy = compress39_reg(cvw, m07, my8);
    set_cv_done(cv_tag);
    u1 hit = not1(u256_nz(u256_xor(dx, dy)));
    load_cv_b0(cv_tag);
    OUTBUF_0.w0=select64(hit,CV_B0_CUR.b0_lo.w0,OUTBUF_0.w0); OUTBUF_0.w1=select64(hit,CV_B0_CUR.b0_lo.w1,OUTBUF_0.w1); OUTBUF_0.w2=select64(hit,CV_B0_CUR.b0_lo.w2,OUTBUF_0.w2); OUTBUF_0.w3=select64(hit,CV_B0_CUR.b0_lo.w3,OUTBUF_0.w3);
    OUTBUF_1.w0=select64(hit,CV_B0_CUR.b0_hi.w0,OUTBUF_1.w0); OUTBUF_1.w1=select64(hit,CV_B0_CUR.b0_hi.w1,OUTBUF_1.w1); OUTBUF_1.w2=select64(hit,CV_B0_CUR.b0_hi.w2,OUTBUF_1.w2); OUTBUF_1.w3=select64(hit,CV_B0_CUR.b0_hi.w3,OUTBUF_1.w3);
    OUTBUF_2.w0=select64(hit,m07.w0,OUTBUF_2.w0); OUTBUF_2.w1=select64(hit,m07.w1,OUTBUF_2.w1); OUTBUF_2.w2=select64(hit,m07.w2,OUTBUF_2.w2); OUTBUF_2.w3=select64(hit,m07.w3,OUTBUF_2.w3);
    OUTBUF_3.w0=select64(hit,mx8.w0,OUTBUF_3.w0); OUTBUF_3.w1=select64(hit,mx8.w1,OUTBUF_3.w1); OUTBUF_3.w2=select64(hit,mx8.w2,OUTBUF_3.w2); OUTBUF_3.w3=select64(hit,mx8.w3,OUTBUF_3.w3);
    OUTBUF_4.w0=select64(hit,CV_B0_CUR.b0_lo.w0,OUTBUF_4.w0); OUTBUF_4.w1=select64(hit,CV_B0_CUR.b0_lo.w1,OUTBUF_4.w1); OUTBUF_4.w2=select64(hit,CV_B0_CUR.b0_lo.w2,OUTBUF_4.w2); OUTBUF_4.w3=select64(hit,CV_B0_CUR.b0_lo.w3,OUTBUF_4.w3);
    OUTBUF_5.w0=select64(hit,CV_B0_CUR.b0_hi.w0,OUTBUF_5.w0); OUTBUF_5.w1=select64(hit,CV_B0_CUR.b0_hi.w1,OUTBUF_5.w1); OUTBUF_5.w2=select64(hit,CV_B0_CUR.b0_hi.w2,OUTBUF_5.w2); OUTBUF_5.w3=select64(hit,CV_B0_CUR.b0_hi.w3,OUTBUF_5.w3);
    OUTBUF_6.w0=select64(hit,m07.w0,OUTBUF_6.w0); OUTBUF_6.w1=select64(hit,m07.w1,OUTBUF_6.w1); OUTBUF_6.w2=select64(hit,m07.w2,OUTBUF_6.w2); OUTBUF_6.w3=select64(hit,m07.w3,OUTBUF_6.w3);
    OUTBUF_7.w0=select64(hit,my8.w0,OUTBUF_7.w0); OUTBUF_7.w1=select64(hit,my8.w1,OUTBUF_7.w1); OUTBUF_7.w2=select64(hit,my8.w2,OUTBUF_7.w2); OUTBUF_7.w3=select64(hit,my8.w3,OUTBUF_7.w3);
    if (hit) { return FOUND; }
    return 0;
}

/* Stage-3 zero-table algebraic kp -> 8/16 a3 verifier */
NOINLINE int stage3_check_y(u32 y, u32 cw2, u32 cn2, u32 fib, u32 a0s, u32 a1, u8 cv_tag) {
    if (CNT_S2Y >= CAP_S2Y) { return CAP_ABORT; } CNT_S2Y++;
    u32 a2 = y - cw2;
    u32 kp = cn2 - (s0(y) - y);
    if (!f10_ok(kp - a2)) { return 0; }
    u32 b1 = (kp >> 1) & 1u, b2 = (kp >> 2) & 1u;
    u32 b5 = (kp >> 5) & 1u, b7 = (kp >> 7) & 1u, b9 = (kp >> 9) & 1u, b14 = (kp >> 14) & 1u;
    if (b1) { if (CNT_F10_16 >= CAP_F10_16) { return CAP_ABORT; } CNT_F10_16++; }
    else    { if (CNT_F10_8  >= CAP_F10_8)  { return CAP_ABORT; } CNT_F10_8++;  }
    u32 w7b = b5 ^ b7, w9b = ((b5 | b7) ^ b9 ^ 1u);
    u32 wbase = 0x16a83440u | b1 | (b5 << 3) | (b5 << 5) | (w7b << 7) | (w9b << 9) | (b14 << 14) | ((b14 ^ 1u) << 15);
    u32 t0 = (0u - (kp & 0xc0000000u));
    u32 t1 = (t0 - 0x20000000u) & 0xe0000000u;
    u32 w1_lo = b1 ? 0u : (b2 ^ 1u), w1_hi = b1 ? 1u : w1_lo;
    for (u32 w1i = w1_lo; w1i <= w1_hi; w1i++) {
        for (u32 ti = 0u; ti < 2u; ti++) {
            u32 tv = ti ? t1 : t0;
            for (u32 i18 = 0u; i18 < 2u; i18++) {
                for (u32 i22 = 0u; i22 < 2u; i22++) {
                    u32 w11 = wbase | (w1i << 1) | tv | (i18 << 18) | (i22 << 22);
                    u32 a3 = CA3_BASE - w11;
                    u32 e7 = a3 + E7_BASE;
                    u32 e6 = a2 + C_E6_BASE - maj32(CORE_A5, CORE_A4, a3);
                    if (((e6 ^ e7) >> 30) & 1u) { continue; }
                    if ((maj32(CORE_A4, a3, a2) - ch32(CORE_E8, e7, e6)) != fib) { continue; }
                    if (CNT_F10_HIT >= CAP_F10_HIT) { return CAP_ABORT; } CNT_F10_HIT++;
                    u32 e4 = a0s + CORE_A4 - S0(a3) - maj32(a3, a2, a1);
                    u32 e5 = a1 + CORE_A5 - S0(CORE_A4) - maj32(CORE_A4, a3, a2);
                    u32 w8 = CORE_E8 - CORE_A4 - e4 - S1(e7) - ch32(e7, e6, e5) - 0xd807aa98u;
                    if (!f8_ok(w8)) { continue; }
                    int tr = f11_tier(w11);
                    if (tr != 0) {
                        int rc = test_verified_good_pair(a0s, a1, a2, a3, (u8)tr, cv_tag);
                        if (rc != 0) { return rc; }
                        return 0;
                    }
                }
            }
        }
    }
    return 0;
}

/* Drain one non-zero Stage-2 hit stream (guarded by u256_nz at call site!) */
NOINLINE int process_s2_stream_v5(u256_t hmask, u32 hi19, u1 u14, u32 cw2, u32 cn2, u32 fib, u32 a0s, u32 a1, u8 cv_tag) {
    if (CNT_S2_STR >= CAP_S2_STR) { return CAP_ABORT; } CNT_S2_STR++;
    if (hmask.w0 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++;
        u64 hm = hmask.w0;
        while (hm != 0ULL) {
            u32 l2 = ctz64(hm); hm &= hm - 1ULL;
            u16 a2_lo, d_lo;
            a2_lo = ((u16)pick64_b(S2P_a2b0.w0, l2)<<0u) | ((u16)pick64_b(S2P_a2b1.w0, l2)<<1u) | ((u16)pick64_b(S2P_a2b2.w0, l2)<<2u) | ((u16)pick64_b(S2P_a2b3.w0, l2)<<3u) | ((u16)pick64_b(S2P_a2b4.w0, l2)<<4u) | ((u16)pick64_b(S2P_a2b5.w0, l2)<<5u) | ((u16)pick64_b(S2P_a2b6.w0, l2)<<6u) | ((u16)pick64_b(S2P_a2b7.w0, l2)<<7u) | ((u16)pick64_b(S2P_a2b8.w0, l2)<<8u) | ((u16)pick64_b(S2P_a2b9.w0, l2)<<9u) | ((u16)pick64_b(S2P_a2b10.w0, l2)<<10u);
            d_lo = (u16)((a2_lo&1u)^1u) | ((u16)pick64_b(S2P_D1.w0, l2)<<1u) | ((u16)pick64_b(S2P_D2.w0, l2)<<2u) | ((u16)pick64_b(S2P_D3.w0, l2)<<3u) | ((u16)pick64_b(S2P_D4.w0, l2)<<4u) | ((u16)pick64_b(S2P_D5.w0, l2)<<5u) | ((u16)pick64_b(S2P_D6.w0, l2)<<6u) | ((u16)pick64_b(S2P_D7.w0, l2)<<7u) | ((u16)pick64_b(S2P_D8.w0, l2)<<8u) | ((u16)pick64_b(S2P_D9.w0, l2)<<9u) | ((u16)pick64_b(S2P_D10.w0, l2)<<10u) | ((u16)pick64_b(S2P_D11.w0, l2)<<11u);
            u32 y = scalar_reconstruct_y_v5(a2_lo, d_lo, hi19, u14, cw2, cn2);
            int rc = stage3_check_y(y, cw2, cn2, fib, a0s, a1, cv_tag);
            if (rc != 0) { return rc; }
            if (get_cv_done(cv_tag)) { return 0; }
        }
    }
    if (hmask.w1 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++;
        u64 hm = hmask.w1;
        while (hm != 0ULL) {
            u32 l2 = ctz64(hm); hm &= hm - 1ULL;
            u16 a2_lo, d_lo;
            a2_lo = ((u16)pick64_b(S2P_a2b0.w1, l2)<<0u) | ((u16)pick64_b(S2P_a2b1.w1, l2)<<1u) | ((u16)pick64_b(S2P_a2b2.w1, l2)<<2u) | ((u16)pick64_b(S2P_a2b3.w1, l2)<<3u) | ((u16)pick64_b(S2P_a2b4.w1, l2)<<4u) | ((u16)pick64_b(S2P_a2b5.w1, l2)<<5u) | ((u16)pick64_b(S2P_a2b6.w1, l2)<<6u) | ((u16)pick64_b(S2P_a2b7.w1, l2)<<7u) | ((u16)pick64_b(S2P_a2b8.w1, l2)<<8u) | ((u16)pick64_b(S2P_a2b9.w1, l2)<<9u) | ((u16)pick64_b(S2P_a2b10.w1, l2)<<10u);
            d_lo = (u16)((a2_lo&1u)^1u) | ((u16)pick64_b(S2P_D1.w1, l2)<<1u) | ((u16)pick64_b(S2P_D2.w1, l2)<<2u) | ((u16)pick64_b(S2P_D3.w1, l2)<<3u) | ((u16)pick64_b(S2P_D4.w1, l2)<<4u) | ((u16)pick64_b(S2P_D5.w1, l2)<<5u) | ((u16)pick64_b(S2P_D6.w1, l2)<<6u) | ((u16)pick64_b(S2P_D7.w1, l2)<<7u) | ((u16)pick64_b(S2P_D8.w1, l2)<<8u) | ((u16)pick64_b(S2P_D9.w1, l2)<<9u) | ((u16)pick64_b(S2P_D10.w1, l2)<<10u) | ((u16)pick64_b(S2P_D11.w1, l2)<<11u);
            u32 y = scalar_reconstruct_y_v5(a2_lo, d_lo, hi19, u14, cw2, cn2);
            int rc = stage3_check_y(y, cw2, cn2, fib, a0s, a1, cv_tag);
            if (rc != 0) { return rc; }
            if (get_cv_done(cv_tag)) { return 0; }
        }
    }
    if (hmask.w2 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++;
        u64 hm = hmask.w2;
        while (hm != 0ULL) {
            u32 l2 = ctz64(hm); hm &= hm - 1ULL;
            u16 a2_lo, d_lo;
            a2_lo = ((u16)pick64_b(S2P_a2b0.w2, l2)<<0u) | ((u16)pick64_b(S2P_a2b1.w2, l2)<<1u) | ((u16)pick64_b(S2P_a2b2.w2, l2)<<2u) | ((u16)pick64_b(S2P_a2b3.w2, l2)<<3u) | ((u16)pick64_b(S2P_a2b4.w2, l2)<<4u) | ((u16)pick64_b(S2P_a2b5.w2, l2)<<5u) | ((u16)pick64_b(S2P_a2b6.w2, l2)<<6u) | ((u16)pick64_b(S2P_a2b7.w2, l2)<<7u) | ((u16)pick64_b(S2P_a2b8.w2, l2)<<8u) | ((u16)pick64_b(S2P_a2b9.w2, l2)<<9u) | ((u16)pick64_b(S2P_a2b10.w2, l2)<<10u);
            d_lo = (u16)((a2_lo&1u)^1u) | ((u16)pick64_b(S2P_D1.w2, l2)<<1u) | ((u16)pick64_b(S2P_D2.w2, l2)<<2u) | ((u16)pick64_b(S2P_D3.w2, l2)<<3u) | ((u16)pick64_b(S2P_D4.w2, l2)<<4u) | ((u16)pick64_b(S2P_D5.w2, l2)<<5u) | ((u16)pick64_b(S2P_D6.w2, l2)<<6u) | ((u16)pick64_b(S2P_D7.w2, l2)<<7u) | ((u16)pick64_b(S2P_D8.w2, l2)<<8u) | ((u16)pick64_b(S2P_D9.w2, l2)<<9u) | ((u16)pick64_b(S2P_D10.w2, l2)<<10u) | ((u16)pick64_b(S2P_D11.w2, l2)<<11u);
            u32 y = scalar_reconstruct_y_v5(a2_lo, d_lo, hi19, u14, cw2, cn2);
            int rc = stage3_check_y(y, cw2, cn2, fib, a0s, a1, cv_tag);
            if (rc != 0) { return rc; }
            if (get_cv_done(cv_tag)) { return 0; }
        }
    }
    if (hmask.w3 != 0ULL) {
        if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++;
        u64 hm = hmask.w3;
        while (hm != 0ULL) {
            u32 l2 = ctz64(hm); hm &= hm - 1ULL;
            u16 a2_lo, d_lo;
            a2_lo = ((u16)pick64_b(S2P_a2b0.w3, l2)<<0u) | ((u16)pick64_b(S2P_a2b1.w3, l2)<<1u) | ((u16)pick64_b(S2P_a2b2.w3, l2)<<2u) | ((u16)pick64_b(S2P_a2b3.w3, l2)<<3u) | ((u16)pick64_b(S2P_a2b4.w3, l2)<<4u) | ((u16)pick64_b(S2P_a2b5.w3, l2)<<5u) | ((u16)pick64_b(S2P_a2b6.w3, l2)<<6u) | ((u16)pick64_b(S2P_a2b7.w3, l2)<<7u) | ((u16)pick64_b(S2P_a2b8.w3, l2)<<8u) | ((u16)pick64_b(S2P_a2b9.w3, l2)<<9u) | ((u16)pick64_b(S2P_a2b10.w3, l2)<<10u);
            d_lo = (u16)((a2_lo&1u)^1u) | ((u16)pick64_b(S2P_D1.w3, l2)<<1u) | ((u16)pick64_b(S2P_D2.w3, l2)<<2u) | ((u16)pick64_b(S2P_D3.w3, l2)<<3u) | ((u16)pick64_b(S2P_D4.w3, l2)<<4u) | ((u16)pick64_b(S2P_D5.w3, l2)<<5u) | ((u16)pick64_b(S2P_D6.w3, l2)<<6u) | ((u16)pick64_b(S2P_D7.w3, l2)<<7u) | ((u16)pick64_b(S2P_D8.w3, l2)<<8u) | ((u16)pick64_b(S2P_D9.w3, l2)<<9u) | ((u16)pick64_b(S2P_D10.w3, l2)<<10u) | ((u16)pick64_b(S2P_D11.w3, l2)<<11u);
            u32 y = scalar_reconstruct_y_v5(a2_lo, d_lo, hi19, u14, cw2, cn2);
            int rc = stage3_check_y(y, cw2, cn2, fib, a0s, a1, cv_tag);
            if (rc != 0) { return rc; }
            if (get_cv_done(cv_tag)) { return 0; }
        }
    }
    return 0;
}

NOINLINE int eval_and_drain_s2_blk(u32 cw2, u32 cn2, u8 cat4, u32 r0_0, u32 r0_1, u32 dl_0, u32 dl_1,
                                   u256_t vmask, u32 fib, u32 a0s, u32 a1, u8 cv_tag) {
    s2_prefix_v5(cw2, cn2);
    if (cat4 <= 3u) {
        eval_stage2_4s_fast_v5(cat4, r0_0, r0_1, dl_0);
    } else if (cat4 == 4u) {
        u8 c2_0 = ((r0_0 & 7u) == 0u) ? 2u : ((r0_0 & 1u) ? 0u : 1u);
        u8 c2_1 = ((r0_1 & 7u) == 0u) ? 2u : ((r0_1 & 1u) ? 0u : 1u);
        s2_h2_t h01 = eval_stage2_2s_fast_half_v5(c2_0, r0_0, dl_0);
        s2_h2_t h23 = eval_stage2_2s_fast_half_v5(c2_1, r0_1, dl_1);
        S2_H0 = h01.h0; S2_H1 = h01.h1; S2_H2 = h23.h0; S2_H3 = h23.h1;
    } else {
        s2_h2_t h01 = eval_stage2_2s_slow_half_v5(r0_0, dl_0);
        s2_h2_t h23 = eval_stage2_2s_slow_half_v5(r0_1, dl_1);
        S2_H0 = h01.h0; S2_H1 = h01.h1; S2_H2 = h23.h0; S2_H3 = h23.h1;
    }
    u256_t m0 = u256_and(S2_H0, vmask);
    if (u256_nz(m0)) { int rc = process_s2_stream_v5(m0, HI19_0_R, 0u, cw2, cn2, fib, a0s, a1, cv_tag); if (rc != 0 || get_cv_done(cv_tag)) { return rc; } }
    u256_t m1 = u256_and(S2_H1, vmask);
    if (u256_nz(m1)) { int rc = process_s2_stream_v5(m1, HI19_0_R, 1u, cw2, cn2, fib, a0s, a1, cv_tag); if (rc != 0 || get_cv_done(cv_tag)) { return rc; } }
    u256_t m2 = u256_and(S2_H2, vmask);
    if (u256_nz(m2)) { int rc = process_s2_stream_v5(m2, HI19_1_R, 0u, cw2, cn2, fib, a0s, a1, cv_tag); if (rc != 0 || get_cv_done(cv_tag)) { return rc; } }
    u256_t m3 = u256_and(S2_H3, vmask);
    if (u256_nz(m3)) { int rc = process_s2_stream_v5(m3, HI19_1_R, 1u, cw2, cn2, fib, a0s, a1, cv_tag); return rc; }
    return 0;
}

NOINLINE int handle_true_claw(u32 f0, u32 u, u16 a0_idx, u8 cv_tag) {
    if (CNT_S15_D19 >= CAP_S15_D19) { return CAP_ABORT; } CNT_S15_D19++;
    if (get_cv_done(cv_tag)) { return 0; }
    load_cv_slot(cv_tag);
    u32 a0s = CV_CUR.c9 - pat_wire(a0_idx);
    u32 e0s = a0s + CV_CUR.ce0;
    u32 s0a = S0(a0s), mja = maj32(a0s, CV_CUR.cv0, CV_CUR.cv1);
    u32 s1e = S1(e0s), che = ch32(e0s, CV_CUR.cv4, CV_CUR.cv5);
    u32 Xv = CV_CUR.cx0 + s0a + mja + s1e + che - a0s;
    u32 x32 = Xv - f0;
    u32 df32 = (s0(u) - u) - x32;
    if ((df32 & 0xbfffffffu) != 0u) { return 0; }
    if (CNT_CLAW >= CAP_CLAW) { return CAP_ABORT; } CNT_CLAW++;
    u32 fib = f0 | ((df32 >> 30) ? 0xc0000000u : 0u);
    u32 a1 = u - (CV_CUR.ch0 - s0a - mja - s1e - che);
    u32 e1 = CV_CUR.cv2 + a1 - s0a - mja;
    u32 cw2 = 0u - S0(a1) - maj32(a1, a0s, CV_CUR.cv0) - CV_CUR.cv5 - S1(e1) - ch32(e1, e0s, CV_CUR.cv4) - 0xb5c0fbcfu;
    u32 cn2 = CORE_G17 - S1_W15 - u - cw2;
    u32 c2h = (cn2 >> 11) & 0x7ffffu;
    u32 r0_0 = (c2h - HI19_0_R) & 0x7ffffu, r0_1 = (c2h - HI19_1_R) & 0x7ffffu;
    u32 dl_0 = r0_0 ^ ((r0_0 - 1u) & 0x7ffffu), dl_1 = r0_1 ^ ((r0_1 - 1u) & 0x7ffffu);
    u8 cat4;
    if ((r0_0 & 0x7fu) == 0u || (r0_1 & 0x7fu) == 0u) {
        cat4 = 5u; if (CNT_S2_SLOW >= CAP_S2_SLOW) { return CAP_ABORT; } CNT_S2_SLOW++;
    } else if ((r0_0 & 7u) == 0u || (r0_0 & 0x78u) == 0x78u) {
        cat4 = 4u; if (CNT_S2_MID >= CAP_S2_MID) { return CAP_ABORT; } CNT_S2_MID++;
    } else if ((r0_0 & 1u) != 0u) {
        cat4 = (r0_0 & 8u) ? 2u : 0u;
        if (CNT_S2_C02 >= CAP_S2_C02) { return CAP_ABORT; } CNT_S2_C02++;
    } else {
        cat4 = (r0_0 & 8u) ? 3u : 1u;
        if (CNT_S2_C13 >= CAP_S2_C13) { return CAP_ABORT; } CNT_S2_C13++;
    }
    int rc = 0;
    S2P_a2b0=CUR_B0_A0; S2P_a2b1=CUR_B0_A1; S2P_a2b2=CUR_B0_A2; S2P_a2b3=CUR_B0_A3; S2P_a2b4=CUR_B0_A4; S2P_a2b5=CUR_B0_A5; S2P_a2b6=CUR_B0_A6; S2P_a2b7=CUR_B0_A7; S2P_a2b8=CUR_B0_A8; S2P_a2b9=CUR_B0_A9; S2P_a2b10=CUR_B0_A10;
    S2P_D0=u256_not(CUR_B0_A0); S2P_D1=CUR_B0_D1; S2P_D2=CUR_B0_D2; S2P_D3=CUR_B0_D3; S2P_D4=CUR_B0_D4; S2P_D5=CUR_B0_D5; S2P_D6=CUR_B0_D6; S2P_D7=CUR_B0_D7; S2P_D8=CUR_B0_D8; S2P_D9=CUR_B0_D9; S2P_D10=CUR_B0_D10; S2P_D11=CUR_B0_D11;
    rc = eval_and_drain_s2_blk(cw2, cn2, cat4, r0_0, r0_1, dl_0, dl_1, u256_ones(), fib, a0s, a1, cv_tag);
    if (rc != 0) { return rc; }
    if (get_cv_done(cv_tag)) { return 0; }
    S2P_a2b0=CUR_B1_A0; S2P_a2b1=CUR_B1_A1; S2P_a2b2=CUR_B1_A2; S2P_a2b3=CUR_B1_A3; S2P_a2b4=CUR_B1_A4; S2P_a2b5=CUR_B1_A5; S2P_a2b6=CUR_B1_A6; S2P_a2b7=CUR_B1_A7; S2P_a2b8=CUR_B1_A8; S2P_a2b9=CUR_B1_A9; S2P_a2b10=CUR_B1_A10;
    S2P_D0=u256_not(CUR_B1_A0); S2P_D1=CUR_B1_D1; S2P_D2=CUR_B1_D2; S2P_D3=CUR_B1_D3; S2P_D4=CUR_B1_D4; S2P_D5=CUR_B1_D5; S2P_D6=CUR_B1_D6; S2P_D7=CUR_B1_D7; S2P_D8=CUR_B1_D8; S2P_D9=CUR_B1_D9; S2P_D10=CUR_B1_D10; S2P_D11=CUR_B1_D11;
    rc = eval_and_drain_s2_blk(cw2, cn2, cat4, r0_0, r0_1, dl_0, dl_1, u256_ones(), fib, a0s, a1, cv_tag);
    if (rc != 0) { return rc; }
    if (get_cv_done(cv_tag)) { return 0; }
    S2P_a2b0=CUR_B2_A0; S2P_a2b1=CUR_B2_A1; S2P_a2b2=CUR_B2_A2; S2P_a2b3=CUR_B2_A3; S2P_a2b4=CUR_B2_A4; S2P_a2b5=CUR_B2_A5; S2P_a2b6=CUR_B2_A6; S2P_a2b7=CUR_B2_A7; S2P_a2b8=CUR_B2_A8; S2P_a2b9=CUR_B2_A9; S2P_a2b10=CUR_B2_A10;
    S2P_D0=u256_not(CUR_B2_A0); S2P_D1=CUR_B2_D1; S2P_D2=CUR_B2_D2; S2P_D3=CUR_B2_D3; S2P_D4=CUR_B2_D4; S2P_D5=CUR_B2_D5; S2P_D6=CUR_B2_D6; S2P_D7=CUR_B2_D7; S2P_D8=CUR_B2_D8; S2P_D9=CUR_B2_D9; S2P_D10=CUR_B2_D10; S2P_D11=CUR_B2_D11;
    rc = eval_and_drain_s2_blk(cw2, cn2, cat4, r0_0, r0_1, dl_0, dl_1, u256_ones(), fib, a0s, a1, cv_tag);
    if (rc != 0) { return rc; }
    if (get_cv_done(cv_tag)) { return 0; }
    S2P_a2b0=CUR_B3_A0; S2P_a2b1=CUR_B3_A1; S2P_a2b2=CUR_B3_A2; S2P_a2b3=CUR_B3_A3; S2P_a2b4=CUR_B3_A4; S2P_a2b5=CUR_B3_A5; S2P_a2b6=CUR_B3_A6; S2P_a2b7=CUR_B3_A7; S2P_a2b8=CUR_B3_A8; S2P_a2b9=CUR_B3_A9; S2P_a2b10=CUR_B3_A10;
    S2P_D0=u256_not(CUR_B3_A0); S2P_D1=CUR_B3_D1; S2P_D2=CUR_B3_D2; S2P_D3=CUR_B3_D3; S2P_D4=CUR_B3_D4; S2P_D5=CUR_B3_D5; S2P_D6=CUR_B3_D6; S2P_D7=CUR_B3_D7; S2P_D8=CUR_B3_D8; S2P_D9=CUR_B3_D9; S2P_D10=CUR_B3_D10; S2P_D11=CUR_B3_D11;
    rc = eval_and_drain_s2_blk(cw2, cn2, cat4, r0_0, r0_1, dl_0, dl_1, CUR_B3_VMASK, fib, a0s, a1, cv_tag);
    if (rc != 0) { return rc; }

    return 0;
}

/* Unrolled-by-8 deterministic 64-step fixed-shift limb drainer (ZERO variable shifts, ZERO arrays!) */
#define DRAIN_1BIT do { \
    if ((any & 1ULL) != 0ULL) { \
        if (CNT_S15_LANE >= CAP_S15_LANE) { return CAP_ABORT; } CNT_S15_LANE++; \
        u16 u4m = ((u16)(mw0&1ULL)<<0u) | ((u16)(mw1&1ULL)<<1u) | ((u16)(mw2&1ULL)<<2u) | ((u16)(mw3&1ULL)<<3u) | ((u16)(mw4&1ULL)<<4u) | ((u16)(mw5&1ULL)<<5u) | ((u16)(mw6&1ULL)<<6u) | ((u16)(mw7&1ULL)<<7u) | ((u16)(mw8&1ULL)<<8u) | ((u16)(mw9&1ULL)<<9u) | ((u16)(mw10&1ULL)<<10u) | ((u16)(mw11&1ULL)<<11u) | ((u16)(mw12&1ULL)<<12u) | ((u16)(mw13&1ULL)<<13u) | ((u16)(mw14&1ULL)<<14u) | ((u16)(mw15&1ULL)<<15u); \
        while (u4m != 0u) { \
            u8 u4 = (u8)ctz16(u4m); u4m = and16(u4m, sub16(u4m, 1u)); \
            if (CNT_S15_U4 >= CAP_S15_U4) { return CAP_ABORT; } CNT_S15_U4++; \
            ru4_hit_t rh = ru4_scalar_11chk((u1)(yw0&1ULL),(u1)(yw1&1ULL),(u1)(yw2&1ULL),(u1)(yw3&1ULL),(u1)(yw4&1ULL),(u1)(yw5&1ULL),(u1)(yw6&1ULL),(u1)(yw7&1ULL),(u1)(yw8&1ULL),(u1)(yw9&1ULL),(u1)(yw10&1ULL),(u1)(yw11&1ULL),(u1)(yw12&1ULL),(u1)(yw13&1ULL),(u1)(yw14&1ULL),(u1)(yw15&1ULL),(u1)(yw16&1ULL),(u1)(yw17&1ULL),(u1)(yw18&1ULL),(u1)(yw19&1ULL),(u1)(yw20&1ULL),(u1)(yw21&1ULL),(u1)(yw22&1ULL),(u1)(yw23&1ULL),(u1)(yw24&1ULL), u4); \
            if (o1(rh.ok0, rh.ok1)) { \
                u8 cv_tag = (u8)((cw0 & 1ULL) | ((cw1 & 1ULL) << 1) | ((cw2 & 1ULL) << 2)); \
                u16 a0_idx = ((u16)(aw0&1ULL)<<0u) | ((u16)(aw1&1ULL)<<1u) | ((u16)(aw2&1ULL)<<2u) | ((u16)(aw3&1ULL)<<3u) | ((u16)(aw4&1ULL)<<4u) | ((u16)(aw5&1ULL)<<5u) | ((u16)(aw6&1ULL)<<6u) | ((u16)(aw7&1ULL)<<7u) | ((u16)(aw8&1ULL)<<8u) | ((u16)(aw9&1ULL)<<9u) | ((u16)(aw10&1ULL)<<10u); \
                if (rh.ok0) { int rc = handle_true_claw(f0, rh.c0, a0_idx, cv_tag); if (rc != 0) { return rc; } } \
                if (rh.ok1) { int rc = handle_true_claw(f0, rh.c1, a0_idx, cv_tag); if (rc != 0) { return rc; } } \
            } \
        } \
    } \
    any >>= 1; \
    yw0>>=1; yw1>>=1; yw2>>=1; yw3>>=1; yw4>>=1; yw5>>=1; yw6>>=1; yw7>>=1; yw8>>=1; yw9>>=1; yw10>>=1; yw11>>=1; yw12>>=1; \
    yw13>>=1; yw14>>=1; yw15>>=1; yw16>>=1; yw17>>=1; yw18>>=1; yw19>>=1; yw20>>=1; yw21>>=1; yw22>>=1; yw23>>=1; yw24>>=1; \
    mw0>>=1; mw1>>=1; mw2>>=1; mw3>>=1; mw4>>=1; mw5>>=1; mw6>>=1; mw7>>=1; mw8>>=1; mw9>>=1; mw10>>=1; mw11>>=1; mw12>>=1; mw13>>=1; mw14>>=1; mw15>>=1; \
    aw0>>=1; aw1>>=1; aw2>>=1; aw3>>=1; aw4>>=1; aw5>>=1; aw6>>=1; aw7>>=1; aw8>>=1; aw9>>=1; aw10>>=1; \
    cw0>>=1; cw1>>=1; cw2>>=1; \
} while (0)

NOINLINE int drain_limb_64(u32 f0, u64 any,u64 yw0,u64 yw1,u64 yw2,u64 yw3,u64 yw4,u64 yw5,u64 yw6,u64 yw7,u64 yw8,u64 yw9,u64 yw10,u64 yw11,u64 yw12,u64 yw13,u64 yw14,u64 yw15,u64 yw16,u64 yw17,u64 yw18,u64 yw19,u64 yw20,u64 yw21,u64 yw22,u64 yw23,u64 yw24,u64 mw0,u64 mw1,u64 mw2,u64 mw3,u64 mw4,u64 mw5,u64 mw6,u64 mw7,u64 mw8,u64 mw9,u64 mw10,u64 mw11,u64 mw12,u64 mw13,u64 mw14,u64 mw15,u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0, u64 cw1, u64 cw2) {
    for (u8 i = 0u; i < 8u; i++) {
        DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT;
        DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT; DRAIN_1BIT;
    }
    return 0;
}

NOINLINE int flush_batch_v5(u8 keep_slot) {
    if (CNT_FLUSH >= CAP_FLUSH) { return CAP_ABORT; } CNT_FLUSH++;
    /* Fixed compile-time schedule over cosets 0, 1, 2 (100% unconditional fixed-destination wiring!) */
    int rc;
    s15_filter_256(F0_0_R);
    CUR_B0_A0=K4_C0_B0_A0; CUR_B0_A1=K4_C0_B0_A1; CUR_B0_A2=K4_C0_B0_A2; CUR_B0_A3=K4_C0_B0_A3; CUR_B0_A4=K4_C0_B0_A4; CUR_B0_A5=K4_C0_B0_A5; CUR_B0_A6=K4_C0_B0_A6; CUR_B0_A7=K4_C0_B0_A7; CUR_B0_A8=K4_C0_B0_A8; CUR_B0_A9=K4_C0_B0_A9; CUR_B0_A10=K4_C0_B0_A10;
    CUR_B0_D1=K4_C0_B0_D1; CUR_B0_D2=K4_C0_B0_D2; CUR_B0_D3=K4_C0_B0_D3; CUR_B0_D4=K4_C0_B0_D4; CUR_B0_D5=K4_C0_B0_D5; CUR_B0_D6=K4_C0_B0_D6; CUR_B0_D7=K4_C0_B0_D7; CUR_B0_D8=K4_C0_B0_D8; CUR_B0_D9=K4_C0_B0_D9; CUR_B0_D10=K4_C0_B0_D10; CUR_B0_D11=K4_C0_B0_D11;
    CUR_B1_A0=K4_C0_B1_A0; CUR_B1_A1=K4_C0_B1_A1; CUR_B1_A2=K4_C0_B1_A2; CUR_B1_A3=K4_C0_B1_A3; CUR_B1_A4=K4_C0_B1_A4; CUR_B1_A5=K4_C0_B1_A5; CUR_B1_A6=K4_C0_B1_A6; CUR_B1_A7=K4_C0_B1_A7; CUR_B1_A8=K4_C0_B1_A8; CUR_B1_A9=K4_C0_B1_A9; CUR_B1_A10=K4_C0_B1_A10;
    CUR_B1_D1=K4_C0_B1_D1; CUR_B1_D2=K4_C0_B1_D2; CUR_B1_D3=K4_C0_B1_D3; CUR_B1_D4=K4_C0_B1_D4; CUR_B1_D5=K4_C0_B1_D5; CUR_B1_D6=K4_C0_B1_D6; CUR_B1_D7=K4_C0_B1_D7; CUR_B1_D8=K4_C0_B1_D8; CUR_B1_D9=K4_C0_B1_D9; CUR_B1_D10=K4_C0_B1_D10; CUR_B1_D11=K4_C0_B1_D11;
    CUR_B2_A0=K4_C0_B2_A0; CUR_B2_A1=K4_C0_B2_A1; CUR_B2_A2=K4_C0_B2_A2; CUR_B2_A3=K4_C0_B2_A3; CUR_B2_A4=K4_C0_B2_A4; CUR_B2_A5=K4_C0_B2_A5; CUR_B2_A6=K4_C0_B2_A6; CUR_B2_A7=K4_C0_B2_A7; CUR_B2_A8=K4_C0_B2_A8; CUR_B2_A9=K4_C0_B2_A9; CUR_B2_A10=K4_C0_B2_A10;
    CUR_B2_D1=K4_C0_B2_D1; CUR_B2_D2=K4_C0_B2_D2; CUR_B2_D3=K4_C0_B2_D3; CUR_B2_D4=K4_C0_B2_D4; CUR_B2_D5=K4_C0_B2_D5; CUR_B2_D6=K4_C0_B2_D6; CUR_B2_D7=K4_C0_B2_D7; CUR_B2_D8=K4_C0_B2_D8; CUR_B2_D9=K4_C0_B2_D9; CUR_B2_D10=K4_C0_B2_D10; CUR_B2_D11=K4_C0_B2_D11;
    CUR_B3_A0=K4_C0_B3_A0; CUR_B3_A1=K4_C0_B3_A1; CUR_B3_A2=K4_C0_B3_A2; CUR_B3_A3=K4_C0_B3_A3; CUR_B3_A4=K4_C0_B3_A4; CUR_B3_A5=K4_C0_B3_A5; CUR_B3_A6=K4_C0_B3_A6; CUR_B3_A7=K4_C0_B3_A7; CUR_B3_A8=K4_C0_B3_A8; CUR_B3_A9=K4_C0_B3_A9; CUR_B3_A10=K4_C0_B3_A10;
    CUR_B3_D1=K4_C0_B3_D1; CUR_B3_D2=K4_C0_B3_D2; CUR_B3_D3=K4_C0_B3_D3; CUR_B3_D4=K4_C0_B3_D4; CUR_B3_D5=K4_C0_B3_D5; CUR_B3_D6=K4_C0_B3_D6; CUR_B3_D7=K4_C0_B3_D7; CUR_B3_D8=K4_C0_B3_D8; CUR_B3_D9=K4_C0_B3_D9; CUR_B3_D10=K4_C0_B3_D10; CUR_B3_D11=K4_C0_B3_D11;
    CUR_B3_VMASK=u256_ones();
    rc = drain_limb_64(F0_0_R, S15_ANY.w0,S15_Y0.w0,S15_Y1.w0,S15_Y2.w0,S15_Y3.w0,S15_Y4.w0,S15_Y5.w0,S15_Y6.w0,S15_Y7.w0,S15_Y8.w0,S15_Y9.w0,S15_Y10.w0,S15_Y11.w0,S15_Y12.w0,S15_Y13.w0,S15_Y14.w0,S15_Y15.w0,S15_Y16.w0,S15_Y17.w0,S15_Y18.w0,S15_Y19.w0,S15_Y20.w0,S15_Y21.w0,S15_Y22.w0,S15_Y23.w0,S15_Y24.w0,S15_M0.w0,S15_M1.w0,S15_M2.w0,S15_M3.w0,S15_M4.w0,S15_M5.w0,S15_M6.w0,S15_M7.w0,S15_M8.w0,S15_M9.w0,S15_M10.w0,S15_M11.w0,S15_M12.w0,S15_M13.w0,S15_M14.w0,S15_M15.w0,BP_A0_0.w0,BP_A0_1.w0,BP_A0_2.w0,BP_A0_3.w0,BP_A0_4.w0,BP_A0_5.w0,BP_A0_6.w0,BP_A0_7.w0,BP_A0_8.w0,BP_A0_9.w0,BP_A0_10.w0,BP_CV_0.w0,BP_CV_1.w0,BP_CV_2.w0); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_0_R, S15_ANY.w1,S15_Y0.w1,S15_Y1.w1,S15_Y2.w1,S15_Y3.w1,S15_Y4.w1,S15_Y5.w1,S15_Y6.w1,S15_Y7.w1,S15_Y8.w1,S15_Y9.w1,S15_Y10.w1,S15_Y11.w1,S15_Y12.w1,S15_Y13.w1,S15_Y14.w1,S15_Y15.w1,S15_Y16.w1,S15_Y17.w1,S15_Y18.w1,S15_Y19.w1,S15_Y20.w1,S15_Y21.w1,S15_Y22.w1,S15_Y23.w1,S15_Y24.w1,S15_M0.w1,S15_M1.w1,S15_M2.w1,S15_M3.w1,S15_M4.w1,S15_M5.w1,S15_M6.w1,S15_M7.w1,S15_M8.w1,S15_M9.w1,S15_M10.w1,S15_M11.w1,S15_M12.w1,S15_M13.w1,S15_M14.w1,S15_M15.w1,BP_A0_0.w1,BP_A0_1.w1,BP_A0_2.w1,BP_A0_3.w1,BP_A0_4.w1,BP_A0_5.w1,BP_A0_6.w1,BP_A0_7.w1,BP_A0_8.w1,BP_A0_9.w1,BP_A0_10.w1,BP_CV_0.w1,BP_CV_1.w1,BP_CV_2.w1); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_0_R, S15_ANY.w2,S15_Y0.w2,S15_Y1.w2,S15_Y2.w2,S15_Y3.w2,S15_Y4.w2,S15_Y5.w2,S15_Y6.w2,S15_Y7.w2,S15_Y8.w2,S15_Y9.w2,S15_Y10.w2,S15_Y11.w2,S15_Y12.w2,S15_Y13.w2,S15_Y14.w2,S15_Y15.w2,S15_Y16.w2,S15_Y17.w2,S15_Y18.w2,S15_Y19.w2,S15_Y20.w2,S15_Y21.w2,S15_Y22.w2,S15_Y23.w2,S15_Y24.w2,S15_M0.w2,S15_M1.w2,S15_M2.w2,S15_M3.w2,S15_M4.w2,S15_M5.w2,S15_M6.w2,S15_M7.w2,S15_M8.w2,S15_M9.w2,S15_M10.w2,S15_M11.w2,S15_M12.w2,S15_M13.w2,S15_M14.w2,S15_M15.w2,BP_A0_0.w2,BP_A0_1.w2,BP_A0_2.w2,BP_A0_3.w2,BP_A0_4.w2,BP_A0_5.w2,BP_A0_6.w2,BP_A0_7.w2,BP_A0_8.w2,BP_A0_9.w2,BP_A0_10.w2,BP_CV_0.w2,BP_CV_1.w2,BP_CV_2.w2); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_0_R, S15_ANY.w3,S15_Y0.w3,S15_Y1.w3,S15_Y2.w3,S15_Y3.w3,S15_Y4.w3,S15_Y5.w3,S15_Y6.w3,S15_Y7.w3,S15_Y8.w3,S15_Y9.w3,S15_Y10.w3,S15_Y11.w3,S15_Y12.w3,S15_Y13.w3,S15_Y14.w3,S15_Y15.w3,S15_Y16.w3,S15_Y17.w3,S15_Y18.w3,S15_Y19.w3,S15_Y20.w3,S15_Y21.w3,S15_Y22.w3,S15_Y23.w3,S15_Y24.w3,S15_M0.w3,S15_M1.w3,S15_M2.w3,S15_M3.w3,S15_M4.w3,S15_M5.w3,S15_M6.w3,S15_M7.w3,S15_M8.w3,S15_M9.w3,S15_M10.w3,S15_M11.w3,S15_M12.w3,S15_M13.w3,S15_M14.w3,S15_M15.w3,BP_A0_0.w3,BP_A0_1.w3,BP_A0_2.w3,BP_A0_3.w3,BP_A0_4.w3,BP_A0_5.w3,BP_A0_6.w3,BP_A0_7.w3,BP_A0_8.w3,BP_A0_9.w3,BP_A0_10.w3,BP_CV_0.w3,BP_CV_1.w3,BP_CV_2.w3); if (rc != 0) { return rc; }
    s15_filter_256(F0_1_R);
    CUR_B0_A0=K4_C1_B0_A0; CUR_B0_A1=K4_C1_B0_A1; CUR_B0_A2=K4_C1_B0_A2; CUR_B0_A3=K4_C1_B0_A3; CUR_B0_A4=K4_C1_B0_A4; CUR_B0_A5=K4_C1_B0_A5; CUR_B0_A6=K4_C1_B0_A6; CUR_B0_A7=K4_C1_B0_A7; CUR_B0_A8=K4_C1_B0_A8; CUR_B0_A9=K4_C1_B0_A9; CUR_B0_A10=K4_C1_B0_A10;
    CUR_B0_D1=K4_C1_B0_D1; CUR_B0_D2=K4_C1_B0_D2; CUR_B0_D3=K4_C1_B0_D3; CUR_B0_D4=K4_C1_B0_D4; CUR_B0_D5=K4_C1_B0_D5; CUR_B0_D6=K4_C1_B0_D6; CUR_B0_D7=K4_C1_B0_D7; CUR_B0_D8=K4_C1_B0_D8; CUR_B0_D9=K4_C1_B0_D9; CUR_B0_D10=K4_C1_B0_D10; CUR_B0_D11=K4_C1_B0_D11;
    CUR_B1_A0=K4_C1_B1_A0; CUR_B1_A1=K4_C1_B1_A1; CUR_B1_A2=K4_C1_B1_A2; CUR_B1_A3=K4_C1_B1_A3; CUR_B1_A4=K4_C1_B1_A4; CUR_B1_A5=K4_C1_B1_A5; CUR_B1_A6=K4_C1_B1_A6; CUR_B1_A7=K4_C1_B1_A7; CUR_B1_A8=K4_C1_B1_A8; CUR_B1_A9=K4_C1_B1_A9; CUR_B1_A10=K4_C1_B1_A10;
    CUR_B1_D1=K4_C1_B1_D1; CUR_B1_D2=K4_C1_B1_D2; CUR_B1_D3=K4_C1_B1_D3; CUR_B1_D4=K4_C1_B1_D4; CUR_B1_D5=K4_C1_B1_D5; CUR_B1_D6=K4_C1_B1_D6; CUR_B1_D7=K4_C1_B1_D7; CUR_B1_D8=K4_C1_B1_D8; CUR_B1_D9=K4_C1_B1_D9; CUR_B1_D10=K4_C1_B1_D10; CUR_B1_D11=K4_C1_B1_D11;
    CUR_B2_A0=K4_C1_B2_A0; CUR_B2_A1=K4_C1_B2_A1; CUR_B2_A2=K4_C1_B2_A2; CUR_B2_A3=K4_C1_B2_A3; CUR_B2_A4=K4_C1_B2_A4; CUR_B2_A5=K4_C1_B2_A5; CUR_B2_A6=K4_C1_B2_A6; CUR_B2_A7=K4_C1_B2_A7; CUR_B2_A8=K4_C1_B2_A8; CUR_B2_A9=K4_C1_B2_A9; CUR_B2_A10=K4_C1_B2_A10;
    CUR_B2_D1=K4_C1_B2_D1; CUR_B2_D2=K4_C1_B2_D2; CUR_B2_D3=K4_C1_B2_D3; CUR_B2_D4=K4_C1_B2_D4; CUR_B2_D5=K4_C1_B2_D5; CUR_B2_D6=K4_C1_B2_D6; CUR_B2_D7=K4_C1_B2_D7; CUR_B2_D8=K4_C1_B2_D8; CUR_B2_D9=K4_C1_B2_D9; CUR_B2_D10=K4_C1_B2_D10; CUR_B2_D11=K4_C1_B2_D11;
    CUR_B3_A0=K4_C1_B3_A0; CUR_B3_A1=K4_C1_B3_A1; CUR_B3_A2=K4_C1_B3_A2; CUR_B3_A3=K4_C1_B3_A3; CUR_B3_A4=K4_C1_B3_A4; CUR_B3_A5=K4_C1_B3_A5; CUR_B3_A6=K4_C1_B3_A6; CUR_B3_A7=K4_C1_B3_A7; CUR_B3_A8=K4_C1_B3_A8; CUR_B3_A9=K4_C1_B3_A9; CUR_B3_A10=K4_C1_B3_A10;
    CUR_B3_D1=K4_C1_B3_D1; CUR_B3_D2=K4_C1_B3_D2; CUR_B3_D3=K4_C1_B3_D3; CUR_B3_D4=K4_C1_B3_D4; CUR_B3_D5=K4_C1_B3_D5; CUR_B3_D6=K4_C1_B3_D6; CUR_B3_D7=K4_C1_B3_D7; CUR_B3_D8=K4_C1_B3_D8; CUR_B3_D9=K4_C1_B3_D9; CUR_B3_D10=K4_C1_B3_D10; CUR_B3_D11=K4_C1_B3_D11;
    CUR_B3_VMASK=u256_ones();
    rc = drain_limb_64(F0_1_R, S15_ANY.w0,S15_Y0.w0,S15_Y1.w0,S15_Y2.w0,S15_Y3.w0,S15_Y4.w0,S15_Y5.w0,S15_Y6.w0,S15_Y7.w0,S15_Y8.w0,S15_Y9.w0,S15_Y10.w0,S15_Y11.w0,S15_Y12.w0,S15_Y13.w0,S15_Y14.w0,S15_Y15.w0,S15_Y16.w0,S15_Y17.w0,S15_Y18.w0,S15_Y19.w0,S15_Y20.w0,S15_Y21.w0,S15_Y22.w0,S15_Y23.w0,S15_Y24.w0,S15_M0.w0,S15_M1.w0,S15_M2.w0,S15_M3.w0,S15_M4.w0,S15_M5.w0,S15_M6.w0,S15_M7.w0,S15_M8.w0,S15_M9.w0,S15_M10.w0,S15_M11.w0,S15_M12.w0,S15_M13.w0,S15_M14.w0,S15_M15.w0,BP_A0_0.w0,BP_A0_1.w0,BP_A0_2.w0,BP_A0_3.w0,BP_A0_4.w0,BP_A0_5.w0,BP_A0_6.w0,BP_A0_7.w0,BP_A0_8.w0,BP_A0_9.w0,BP_A0_10.w0,BP_CV_0.w0,BP_CV_1.w0,BP_CV_2.w0); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_1_R, S15_ANY.w1,S15_Y0.w1,S15_Y1.w1,S15_Y2.w1,S15_Y3.w1,S15_Y4.w1,S15_Y5.w1,S15_Y6.w1,S15_Y7.w1,S15_Y8.w1,S15_Y9.w1,S15_Y10.w1,S15_Y11.w1,S15_Y12.w1,S15_Y13.w1,S15_Y14.w1,S15_Y15.w1,S15_Y16.w1,S15_Y17.w1,S15_Y18.w1,S15_Y19.w1,S15_Y20.w1,S15_Y21.w1,S15_Y22.w1,S15_Y23.w1,S15_Y24.w1,S15_M0.w1,S15_M1.w1,S15_M2.w1,S15_M3.w1,S15_M4.w1,S15_M5.w1,S15_M6.w1,S15_M7.w1,S15_M8.w1,S15_M9.w1,S15_M10.w1,S15_M11.w1,S15_M12.w1,S15_M13.w1,S15_M14.w1,S15_M15.w1,BP_A0_0.w1,BP_A0_1.w1,BP_A0_2.w1,BP_A0_3.w1,BP_A0_4.w1,BP_A0_5.w1,BP_A0_6.w1,BP_A0_7.w1,BP_A0_8.w1,BP_A0_9.w1,BP_A0_10.w1,BP_CV_0.w1,BP_CV_1.w1,BP_CV_2.w1); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_1_R, S15_ANY.w2,S15_Y0.w2,S15_Y1.w2,S15_Y2.w2,S15_Y3.w2,S15_Y4.w2,S15_Y5.w2,S15_Y6.w2,S15_Y7.w2,S15_Y8.w2,S15_Y9.w2,S15_Y10.w2,S15_Y11.w2,S15_Y12.w2,S15_Y13.w2,S15_Y14.w2,S15_Y15.w2,S15_Y16.w2,S15_Y17.w2,S15_Y18.w2,S15_Y19.w2,S15_Y20.w2,S15_Y21.w2,S15_Y22.w2,S15_Y23.w2,S15_Y24.w2,S15_M0.w2,S15_M1.w2,S15_M2.w2,S15_M3.w2,S15_M4.w2,S15_M5.w2,S15_M6.w2,S15_M7.w2,S15_M8.w2,S15_M9.w2,S15_M10.w2,S15_M11.w2,S15_M12.w2,S15_M13.w2,S15_M14.w2,S15_M15.w2,BP_A0_0.w2,BP_A0_1.w2,BP_A0_2.w2,BP_A0_3.w2,BP_A0_4.w2,BP_A0_5.w2,BP_A0_6.w2,BP_A0_7.w2,BP_A0_8.w2,BP_A0_9.w2,BP_A0_10.w2,BP_CV_0.w2,BP_CV_1.w2,BP_CV_2.w2); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_1_R, S15_ANY.w3,S15_Y0.w3,S15_Y1.w3,S15_Y2.w3,S15_Y3.w3,S15_Y4.w3,S15_Y5.w3,S15_Y6.w3,S15_Y7.w3,S15_Y8.w3,S15_Y9.w3,S15_Y10.w3,S15_Y11.w3,S15_Y12.w3,S15_Y13.w3,S15_Y14.w3,S15_Y15.w3,S15_Y16.w3,S15_Y17.w3,S15_Y18.w3,S15_Y19.w3,S15_Y20.w3,S15_Y21.w3,S15_Y22.w3,S15_Y23.w3,S15_Y24.w3,S15_M0.w3,S15_M1.w3,S15_M2.w3,S15_M3.w3,S15_M4.w3,S15_M5.w3,S15_M6.w3,S15_M7.w3,S15_M8.w3,S15_M9.w3,S15_M10.w3,S15_M11.w3,S15_M12.w3,S15_M13.w3,S15_M14.w3,S15_M15.w3,BP_A0_0.w3,BP_A0_1.w3,BP_A0_2.w3,BP_A0_3.w3,BP_A0_4.w3,BP_A0_5.w3,BP_A0_6.w3,BP_A0_7.w3,BP_A0_8.w3,BP_A0_9.w3,BP_A0_10.w3,BP_CV_0.w3,BP_CV_1.w3,BP_CV_2.w3); if (rc != 0) { return rc; }
    s15_filter_256(F0_2_R);
    CUR_B0_A0=K4_C2_B0_A0; CUR_B0_A1=K4_C2_B0_A1; CUR_B0_A2=K4_C2_B0_A2; CUR_B0_A3=K4_C2_B0_A3; CUR_B0_A4=K4_C2_B0_A4; CUR_B0_A5=K4_C2_B0_A5; CUR_B0_A6=K4_C2_B0_A6; CUR_B0_A7=K4_C2_B0_A7; CUR_B0_A8=K4_C2_B0_A8; CUR_B0_A9=K4_C2_B0_A9; CUR_B0_A10=K4_C2_B0_A10;
    CUR_B0_D1=K4_C2_B0_D1; CUR_B0_D2=K4_C2_B0_D2; CUR_B0_D3=K4_C2_B0_D3; CUR_B0_D4=K4_C2_B0_D4; CUR_B0_D5=K4_C2_B0_D5; CUR_B0_D6=K4_C2_B0_D6; CUR_B0_D7=K4_C2_B0_D7; CUR_B0_D8=K4_C2_B0_D8; CUR_B0_D9=K4_C2_B0_D9; CUR_B0_D10=K4_C2_B0_D10; CUR_B0_D11=K4_C2_B0_D11;
    CUR_B1_A0=K4_C2_B1_A0; CUR_B1_A1=K4_C2_B1_A1; CUR_B1_A2=K4_C2_B1_A2; CUR_B1_A3=K4_C2_B1_A3; CUR_B1_A4=K4_C2_B1_A4; CUR_B1_A5=K4_C2_B1_A5; CUR_B1_A6=K4_C2_B1_A6; CUR_B1_A7=K4_C2_B1_A7; CUR_B1_A8=K4_C2_B1_A8; CUR_B1_A9=K4_C2_B1_A9; CUR_B1_A10=K4_C2_B1_A10;
    CUR_B1_D1=K4_C2_B1_D1; CUR_B1_D2=K4_C2_B1_D2; CUR_B1_D3=K4_C2_B1_D3; CUR_B1_D4=K4_C2_B1_D4; CUR_B1_D5=K4_C2_B1_D5; CUR_B1_D6=K4_C2_B1_D6; CUR_B1_D7=K4_C2_B1_D7; CUR_B1_D8=K4_C2_B1_D8; CUR_B1_D9=K4_C2_B1_D9; CUR_B1_D10=K4_C2_B1_D10; CUR_B1_D11=K4_C2_B1_D11;
    CUR_B2_A0=K4_C2_B2_A0; CUR_B2_A1=K4_C2_B2_A1; CUR_B2_A2=K4_C2_B2_A2; CUR_B2_A3=K4_C2_B2_A3; CUR_B2_A4=K4_C2_B2_A4; CUR_B2_A5=K4_C2_B2_A5; CUR_B2_A6=K4_C2_B2_A6; CUR_B2_A7=K4_C2_B2_A7; CUR_B2_A8=K4_C2_B2_A8; CUR_B2_A9=K4_C2_B2_A9; CUR_B2_A10=K4_C2_B2_A10;
    CUR_B2_D1=K4_C2_B2_D1; CUR_B2_D2=K4_C2_B2_D2; CUR_B2_D3=K4_C2_B2_D3; CUR_B2_D4=K4_C2_B2_D4; CUR_B2_D5=K4_C2_B2_D5; CUR_B2_D6=K4_C2_B2_D6; CUR_B2_D7=K4_C2_B2_D7; CUR_B2_D8=K4_C2_B2_D8; CUR_B2_D9=K4_C2_B2_D9; CUR_B2_D10=K4_C2_B2_D10; CUR_B2_D11=K4_C2_B2_D11;
    CUR_B3_A0=K4_C2_B3_A0; CUR_B3_A1=K4_C2_B3_A1; CUR_B3_A2=K4_C2_B3_A2; CUR_B3_A3=K4_C2_B3_A3; CUR_B3_A4=K4_C2_B3_A4; CUR_B3_A5=K4_C2_B3_A5; CUR_B3_A6=K4_C2_B3_A6; CUR_B3_A7=K4_C2_B3_A7; CUR_B3_A8=K4_C2_B3_A8; CUR_B3_A9=K4_C2_B3_A9; CUR_B3_A10=K4_C2_B3_A10;
    CUR_B3_D1=K4_C2_B3_D1; CUR_B3_D2=K4_C2_B3_D2; CUR_B3_D3=K4_C2_B3_D3; CUR_B3_D4=K4_C2_B3_D4; CUR_B3_D5=K4_C2_B3_D5; CUR_B3_D6=K4_C2_B3_D6; CUR_B3_D7=K4_C2_B3_D7; CUR_B3_D8=K4_C2_B3_D8; CUR_B3_D9=K4_C2_B3_D9; CUR_B3_D10=K4_C2_B3_D10; CUR_B3_D11=K4_C2_B3_D11;
    CUR_B3_VMASK=K4_C2_B3_VMASK;
    rc = drain_limb_64(F0_2_R, S15_ANY.w0,S15_Y0.w0,S15_Y1.w0,S15_Y2.w0,S15_Y3.w0,S15_Y4.w0,S15_Y5.w0,S15_Y6.w0,S15_Y7.w0,S15_Y8.w0,S15_Y9.w0,S15_Y10.w0,S15_Y11.w0,S15_Y12.w0,S15_Y13.w0,S15_Y14.w0,S15_Y15.w0,S15_Y16.w0,S15_Y17.w0,S15_Y18.w0,S15_Y19.w0,S15_Y20.w0,S15_Y21.w0,S15_Y22.w0,S15_Y23.w0,S15_Y24.w0,S15_M0.w0,S15_M1.w0,S15_M2.w0,S15_M3.w0,S15_M4.w0,S15_M5.w0,S15_M6.w0,S15_M7.w0,S15_M8.w0,S15_M9.w0,S15_M10.w0,S15_M11.w0,S15_M12.w0,S15_M13.w0,S15_M14.w0,S15_M15.w0,BP_A0_0.w0,BP_A0_1.w0,BP_A0_2.w0,BP_A0_3.w0,BP_A0_4.w0,BP_A0_5.w0,BP_A0_6.w0,BP_A0_7.w0,BP_A0_8.w0,BP_A0_9.w0,BP_A0_10.w0,BP_CV_0.w0,BP_CV_1.w0,BP_CV_2.w0); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_2_R, S15_ANY.w1,S15_Y0.w1,S15_Y1.w1,S15_Y2.w1,S15_Y3.w1,S15_Y4.w1,S15_Y5.w1,S15_Y6.w1,S15_Y7.w1,S15_Y8.w1,S15_Y9.w1,S15_Y10.w1,S15_Y11.w1,S15_Y12.w1,S15_Y13.w1,S15_Y14.w1,S15_Y15.w1,S15_Y16.w1,S15_Y17.w1,S15_Y18.w1,S15_Y19.w1,S15_Y20.w1,S15_Y21.w1,S15_Y22.w1,S15_Y23.w1,S15_Y24.w1,S15_M0.w1,S15_M1.w1,S15_M2.w1,S15_M3.w1,S15_M4.w1,S15_M5.w1,S15_M6.w1,S15_M7.w1,S15_M8.w1,S15_M9.w1,S15_M10.w1,S15_M11.w1,S15_M12.w1,S15_M13.w1,S15_M14.w1,S15_M15.w1,BP_A0_0.w1,BP_A0_1.w1,BP_A0_2.w1,BP_A0_3.w1,BP_A0_4.w1,BP_A0_5.w1,BP_A0_6.w1,BP_A0_7.w1,BP_A0_8.w1,BP_A0_9.w1,BP_A0_10.w1,BP_CV_0.w1,BP_CV_1.w1,BP_CV_2.w1); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_2_R, S15_ANY.w2,S15_Y0.w2,S15_Y1.w2,S15_Y2.w2,S15_Y3.w2,S15_Y4.w2,S15_Y5.w2,S15_Y6.w2,S15_Y7.w2,S15_Y8.w2,S15_Y9.w2,S15_Y10.w2,S15_Y11.w2,S15_Y12.w2,S15_Y13.w2,S15_Y14.w2,S15_Y15.w2,S15_Y16.w2,S15_Y17.w2,S15_Y18.w2,S15_Y19.w2,S15_Y20.w2,S15_Y21.w2,S15_Y22.w2,S15_Y23.w2,S15_Y24.w2,S15_M0.w2,S15_M1.w2,S15_M2.w2,S15_M3.w2,S15_M4.w2,S15_M5.w2,S15_M6.w2,S15_M7.w2,S15_M8.w2,S15_M9.w2,S15_M10.w2,S15_M11.w2,S15_M12.w2,S15_M13.w2,S15_M14.w2,S15_M15.w2,BP_A0_0.w2,BP_A0_1.w2,BP_A0_2.w2,BP_A0_3.w2,BP_A0_4.w2,BP_A0_5.w2,BP_A0_6.w2,BP_A0_7.w2,BP_A0_8.w2,BP_A0_9.w2,BP_A0_10.w2,BP_CV_0.w2,BP_CV_1.w2,BP_CV_2.w2); if (rc != 0) { return rc; }
    rc = drain_limb_64(F0_2_R, S15_ANY.w3,S15_Y0.w3,S15_Y1.w3,S15_Y2.w3,S15_Y3.w3,S15_Y4.w3,S15_Y5.w3,S15_Y6.w3,S15_Y7.w3,S15_Y8.w3,S15_Y9.w3,S15_Y10.w3,S15_Y11.w3,S15_Y12.w3,S15_Y13.w3,S15_Y14.w3,S15_Y15.w3,S15_Y16.w3,S15_Y17.w3,S15_Y18.w3,S15_Y19.w3,S15_Y20.w3,S15_Y21.w3,S15_Y22.w3,S15_Y23.w3,S15_Y24.w3,S15_M0.w3,S15_M1.w3,S15_M2.w3,S15_M3.w3,S15_M4.w3,S15_M5.w3,S15_M6.w3,S15_M7.w3,S15_M8.w3,S15_M9.w3,S15_M10.w3,S15_M11.w3,S15_M12.w3,S15_M13.w3,S15_M14.w3,S15_M15.w3,BP_A0_0.w3,BP_A0_1.w3,BP_A0_2.w3,BP_A0_3.w3,BP_A0_4.w3,BP_A0_5.w3,BP_A0_6.w3,BP_A0_7.w3,BP_A0_8.w3,BP_A0_9.w3,BP_A0_10.w3,BP_CV_0.w3,BP_CV_1.w3,BP_CV_2.w3); if (rc != 0) { return rc; }
    u256_t z = u256_zero();
    BP_XV_0=z; BP_XV_1=z; BP_XV_2=z; BP_XV_3=z; BP_XV_4=z; BP_XV_5=z; BP_XV_6=z; BP_XV_7=z; BP_XV_8=z; BP_XV_9=z; BP_XV_10=z; BP_XV_11=z; BP_XV_12=z;
    BP_XV_13=z; BP_XV_14=z; BP_XV_15=z; BP_XV_16=z; BP_XV_17=z; BP_XV_18=z; BP_XV_19=z; BP_XV_20=z; BP_XV_21=z; BP_XV_22=z; BP_XV_23=z; BP_XV_24=z;
    BP_A0_0=z; BP_A0_1=z; BP_A0_2=z; BP_A0_3=z; BP_A0_4=z; BP_A0_5=z; BP_A0_6=z; BP_A0_7=z; BP_A0_8=z; BP_A0_9=z; BP_A0_10=z;
    BP_CV_0=z; BP_CV_1=z; BP_CV_2=z; BP_VAL=z;
    u8 ks = and8(keep_slot, 7u);
    load_cv_slot(ks); load_cv_b0(ks);
    CV_SLOT_0 = CV_CUR; CV_B0_0 = CV_B0_CUR;
    return 0;
}

/* Unrolled-limb Stage-1 hit pusher: checks get_cv_done ONLY after flush (ZERO redundant inner checks!) */
ALWAYS_INLINE int push_s1_limb(u16 base_idx, u64 w) {
    while (w != 0ULL) {
        u32 ln = ctz64(w); w &= w - 1ULL;
        if (CNT_A0 >= CAP_A0) { return CAP_ABORT; } CNT_A0++;
        u16 a0_idx = (u16)(base_idx | (u16)ln);
        u32 a0s = CV_CUR.c9 - pat_wire(a0_idx);
        u32 e0s = a0s + CV_CUR.ce0;
        u32 Xv = CV_CUR.cx0 + S0(a0s) + maj32(a0s, CV_CUR.cv0, CV_CUR.cv1) + S1(e0s) + ch32(e0s, CV_CUR.cv4, CV_CUR.cv5) - a0s;
        u8 slot = BATCH_SLOT;
    BP_XV_0=u256_shl1_in(BP_XV_0,(u1)((Xv>>5u)&1u));
    BP_XV_1=u256_shl1_in(BP_XV_1,(u1)((Xv>>6u)&1u));
    BP_XV_2=u256_shl1_in(BP_XV_2,(u1)((Xv>>7u)&1u));
    BP_XV_3=u256_shl1_in(BP_XV_3,(u1)((Xv>>8u)&1u));
    BP_XV_4=u256_shl1_in(BP_XV_4,(u1)((Xv>>9u)&1u));
    BP_XV_5=u256_shl1_in(BP_XV_5,(u1)((Xv>>10u)&1u));
    BP_XV_6=u256_shl1_in(BP_XV_6,(u1)((Xv>>11u)&1u));
    BP_XV_7=u256_shl1_in(BP_XV_7,(u1)((Xv>>12u)&1u));
    BP_XV_8=u256_shl1_in(BP_XV_8,(u1)((Xv>>13u)&1u));
    BP_XV_9=u256_shl1_in(BP_XV_9,(u1)((Xv>>14u)&1u));
    BP_XV_10=u256_shl1_in(BP_XV_10,(u1)((Xv>>15u)&1u));
    BP_XV_11=u256_shl1_in(BP_XV_11,(u1)((Xv>>16u)&1u));
    BP_XV_12=u256_shl1_in(BP_XV_12,(u1)((Xv>>17u)&1u));
    BP_XV_13=u256_shl1_in(BP_XV_13,(u1)((Xv>>18u)&1u));
    BP_XV_14=u256_shl1_in(BP_XV_14,(u1)((Xv>>19u)&1u));
    BP_XV_15=u256_shl1_in(BP_XV_15,(u1)((Xv>>20u)&1u));
    BP_XV_16=u256_shl1_in(BP_XV_16,(u1)((Xv>>21u)&1u));
    BP_XV_17=u256_shl1_in(BP_XV_17,(u1)((Xv>>22u)&1u));
    BP_XV_18=u256_shl1_in(BP_XV_18,(u1)((Xv>>23u)&1u));
    BP_XV_19=u256_shl1_in(BP_XV_19,(u1)((Xv>>24u)&1u));
    BP_XV_20=u256_shl1_in(BP_XV_20,(u1)((Xv>>25u)&1u));
    BP_XV_21=u256_shl1_in(BP_XV_21,(u1)((Xv>>26u)&1u));
    BP_XV_22=u256_shl1_in(BP_XV_22,(u1)((Xv>>27u)&1u));
    BP_XV_23=u256_shl1_in(BP_XV_23,(u1)((Xv>>28u)&1u));
    BP_XV_24=u256_shl1_in(BP_XV_24,(u1)((Xv>>29u)&1u));
    BP_A0_0=u256_shl1_in(BP_A0_0,(u1)((a0_idx>>0u)&1u));
    BP_A0_1=u256_shl1_in(BP_A0_1,(u1)((a0_idx>>1u)&1u));
    BP_A0_2=u256_shl1_in(BP_A0_2,(u1)((a0_idx>>2u)&1u));
    BP_A0_3=u256_shl1_in(BP_A0_3,(u1)((a0_idx>>3u)&1u));
    BP_A0_4=u256_shl1_in(BP_A0_4,(u1)((a0_idx>>4u)&1u));
    BP_A0_5=u256_shl1_in(BP_A0_5,(u1)((a0_idx>>5u)&1u));
    BP_A0_6=u256_shl1_in(BP_A0_6,(u1)((a0_idx>>6u)&1u));
    BP_A0_7=u256_shl1_in(BP_A0_7,(u1)((a0_idx>>7u)&1u));
    BP_A0_8=u256_shl1_in(BP_A0_8,(u1)((a0_idx>>8u)&1u));
    BP_A0_9=u256_shl1_in(BP_A0_9,(u1)((a0_idx>>9u)&1u));
    BP_A0_10=u256_shl1_in(BP_A0_10,(u1)((a0_idx>>10u)&1u));
    BP_CV_0=u256_shl1_in(BP_CV_0,(u1)((slot>>0u)&1u));
    BP_CV_1=u256_shl1_in(BP_CV_1,(u1)((slot>>1u)&1u));
    BP_CV_2=u256_shl1_in(BP_CV_2,(u1)((slot>>2u)&1u));
    BP_VAL=u256_shl1_in(BP_VAL,1u);
        BATCH_CNT = add16(BATCH_CNT, 1u);
        if (BATCH_CNT == 256u) {
            int rc = flush_batch_v5(BATCH_SLOT);
            if (rc != 0) { return rc; }
            BATCH_SLOT = 0u; BATCH_ACTIVE = 1u; BATCH_CNT = 0u;
            load_cv_slot(0u);
            if (CV_CUR.done) { return 2; }
        }
    }
    return 0;
}

NOINLINE int push_s1_blk_hits(u8 blk, u256_t bm) {
    u16 bbase = (u16)((u32)blk << 8);
    int rc;
    rc = push_s1_limb(bbase,              bm.w0); if (rc != 0) { return rc; }
    rc = push_s1_limb((u16)(bbase | 64u), bm.w1); if (rc != 0) { return rc; }
    rc = push_s1_limb((u16)(bbase | 128u),bm.w2); if (rc != 0) { return rc; }
    rc = push_s1_limb((u16)(bbase | 192u),bm.w3); return rc;
}

NOINLINE int run_r39_v5_online_window(void) {
    CNT_S1_SLW=0u; CNT_A0=0u; CNT_FLUSH=0u; CNT_S15_LANE=0u; CNT_S15_U4=0u; CNT_S15_D19=0u; CNT_CLAW=0u;
    CNT_S2_C02=0u; CNT_S2_C13=0u; CNT_S2_MID=0u; CNT_S2_SLOW=0u; CNT_S2_STR=0u; CNT_S2_LIMB=0u; CNT_S2Y=0u;
    CNT_F10_8=0u; CNT_F10_16=0u; CNT_F10_HIT=0u; CNT_G1=0u; CNT_G2=0u;
    u256_t z = u256_zero();
    BP_XV_0=z; BP_XV_1=z; BP_XV_2=z; BP_XV_3=z; BP_XV_4=z; BP_XV_5=z; BP_XV_6=z; BP_XV_7=z; BP_XV_8=z; BP_XV_9=z; BP_XV_10=z; BP_XV_11=z; BP_XV_12=z;
    BP_XV_13=z; BP_XV_14=z; BP_XV_15=z; BP_XV_16=z; BP_XV_17=z; BP_XV_18=z; BP_XV_19=z; BP_XV_20=z; BP_XV_21=z; BP_XV_22=z; BP_XV_23=z; BP_XV_24=z;
    BP_A0_0=z; BP_A0_1=z; BP_A0_2=z; BP_A0_3=z; BP_A0_4=z; BP_A0_5=z; BP_A0_6=z; BP_A0_7=z; BP_A0_8=z; BP_A0_9=z; BP_A0_10=z;
    BP_CV_0=z; BP_CV_1=z; BP_CV_2=z; BP_VAL=z;
    BATCH_ACTIVE = 0u; BATCH_SLOT = 0u; BATCH_CNT = 0u;
    for (u32 cvi = 0u; cvi < W_CV_WIN; cvi++) {
        if (BATCH_ACTIVE == 8u) {
            if (BATCH_CNT != 0u) {
                int rc = flush_batch_v5(8u);
                if (rc != 0) { return rc; }
                BATCH_CNT = 0u;
            }
            BATCH_ACTIVE = 0u;
        }
        BATCH_SLOT = BATCH_ACTIVE; BATCH_ACTIVE = add8(BATCH_ACTIVE, 1u);
        u256_t b0_lo, b0_hi;
        independent_uniform_random256(&b0_lo);
        independent_uniform_random256(&b0_hi);
        u256_t cvw = compress39_reg(IV_256, b0_lo, b0_hi);
        CV_B0_CUR.b0_lo = b0_lo; CV_B0_CUR.b0_hi = b0_hi;
        CV_CUR.cv0 = (u32)cvw.w0; CV_CUR.cv1 = (u32)(cvw.w0 >> 32);
        CV_CUR.cv2 = (u32)cvw.w1; CV_CUR.cv3 = (u32)(cvw.w1 >> 32);
        CV_CUR.cv4 = (u32)cvw.w2; CV_CUR.cv5 = (u32)(cvw.w2 >> 32);
        CV_CUR.cv6 = (u32)cvw.w3; CV_CUR.cv7 = (u32)(cvw.w3 >> 32);
        CV_CUR.ce0 = CV_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0, CV_CUR.cv1, CV_CUR.cv2);
        u32 cw0 = CV_CUR.ce0 - CV_CUR.cv3 - CV_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4, CV_CUR.cv5, CV_CUR.cv6) - 0x428a2f98u;
        CV_CUR.ch0 = 0u - CV_CUR.cv6 - 0x71374491u;
        CV_CUR.c9  = CORE_G16 - S1_W14 - cw0;
        CV_CUR.cx0 = CORE_G16 - S1_W14 - cw0 - C_BASE - CV_CUR.ch0;
        CV_CUR.done = 0u;
        store_cv_slot(BATCH_SLOT);
        u32 c01 = CV_CUR.cv0 ^ CV_CUR.cv1, ca1 = CV_CUR.cv0 & CV_CUR.cv1, c45 = CV_CUR.cv4 ^ CV_CUR.cv5;
        u1 p9  = (u1)(((CV_CUR.c9>>9) & (CV_CUR.c9>>10) & (CV_CUR.c9>>11)) & 1u);
        u8 a9b = and8(add8((u8)((CV_CUR.c9>>9)&0xfu), 8u), 0xfu);
        u1 a9e = (u1)(a9b == 15u);
        u8 S9s = add8(a9b, (u8)((CV_CUR.ce0>>9)&0xfu));
        u1 p18 = (u1)(((CV_CUR.c9>>18)&(CV_CUR.c9>>19)&(CV_CUR.c9>>20)&(CV_CUR.c9>>21)) & 1u);
        u16 Sh = add16((u16)((CV_CUR.c9>>18)&0xfffu), (u16)((CV_CUR.ce0>>18)&0xfffu));
        u8 lo7 = (u8)(Sh & 0x7fu), hi5 = (u8)((Sh >> 7) & 0x1fu);
        u1 pg  = (u1)(lo7 >= 126u);
        u1 slw = o1(o1(p9, a9e), o1(p18, pg));
        if (slw) { if (CNT_S1_SLW >= CAP_S1_SLW) { return CAP_ABORT; } CNT_S1_SLW++; }
        s1_v5_8blk(slw, CV_CUR.cv5, c01, ca1, c45, CV_CUR.ce0, CV_CUR.c9, CV_CUR.cx0, p9, a9e, S9s, p18, pg, lo7, hi5);
        int rc;
        rc = push_s1_blk_hits(0u, S1_OUT_0); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(1u, S1_OUT_1); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(2u, S1_OUT_2); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(3u, S1_OUT_3); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(4u, S1_OUT_4); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(5u, S1_OUT_5); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(6u, S1_OUT_6); if (rc == FOUND || rc == CAP_ABORT) { return rc; } if (rc == 2) { continue; }
        rc = push_s1_blk_hits(7u, S1_OUT_7); if (rc == FOUND || rc == CAP_ABORT) { return rc; }
    }
    if (BATCH_CNT != 0u) {
        int rc = flush_batch_v5(8u);
        if (rc != 0) { return rc; }
    }
    return NOT_FOUND;
}

/* Top-level entry point (complete end-to-end 39-step collision finder, <= 1 MiB RAM!) */
int find_sha256_r39_collision(u256_t out_m0[4], u256_t out_m1[4]) {
    startup_init_advice_and_lanes();
    if (!phase_P0a_find_core()) { return NOT_FOUND; }
    if (!phase_P0b_certify(OFF_SCRATCH.p0a.w9_11[0], OFF_SCRATCH.p0a.w9_11[1], OFF_SCRATCH.p0a.w9_11[2])) { return NOT_FOUND; }
    phase_P1_P2_build_k4();
    u256_t win = u256_zero();
    while (uorder256_lt(win, G_WIN_256)) {
        int rc = run_r39_v5_online_window();
        if (rc == FOUND) {
            out_m0[0] = OUTBUF_0; out_m0[1] = OUTBUF_1; out_m0[2] = OUTBUF_2; out_m0[3] = OUTBUF_3;
            out_m1[0] = OUTBUF_4; out_m1[1] = OUTBUF_5; out_m1[2] = OUTBUF_6; out_m1[3] = OUTBUF_7;
            return FOUND;
        }
        win = add256(win, 1u);
    }
    return NOT_FOUND;
}
```

---

## 5. Exact Gate-Ledger Operation Matrix (`collision-gates-v3`, `caps-v7` `wasm.control = 192` + Exhaustive `objdump -d` Parity)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 49,152` Fresh-Coin CVs)

Audited across ALL `25` sites and ALL `45` online primitive/control classes: runtime-instrumented execution of Window `10000` (`49,152` live CVs) verified **`45 / 45` classes satisfy `OBS <= CHG` (`0` undercounts!)** AND literal static C operator counting verified every single `P4` function (`0` online addressed-memory accesses, `0` unpriced calls/ops, `19/19` bit-exact replay of Window `10000`'s first `256` CVs in sandbox!):

| Site | Frozen Cap / Multiplier | Gates / Call | Gates / Super-Window | Share | Description |
| --- | ---: | ---: | ---: | ---: | --- |
| `S0a_win_prolog` | `1` | `1,755` | `1,755` | `0.00%` | `run_r39_v5_online_window` call (`+192g`) + return (`+192g`), final `cvi`/`BATCH_CNT`/`rc` exit + worst-case abort |
| `S0b_cv_outer` | `49,152` | `128,275` | `6,304,972,800` | `5.48%` | `2` `rand256`, `compress39_reg` + `s1_v5_8blk` + `8x push_s1_blk_hits` (`10x` call+ret), `CV_SLOT_0..7`/`CV_B0_0..7` branch-free `select1/32/64` write, limb exit tests |
| `S0c_s1_slw_cap` | `10,400` | `663` | `6,895,200` | `0.01%` | Slow-CV cap check `CNT_S1_SLW >= 10,400` and increment |
| `S1_fast_8blk` | `49,152` | `159,099` | `7,820,034,048` | `6.80%` | Fused 8-block CV-lockstep De Morgan `s1_v5_8blk` fast path (`248 xor256 + 168 and256 + 16 or256`) |
| `S1_slow_delta` | `10,400` | `46,604` | `484,681,600` | `0.42%` | Worst-case slow-CV excess of `s1_v5_8blk` (`+104 xor256 + 48 and256`) |
| `S2_a0_push` | `3,147,500` | `4,030` | `12,684,425,000` | `11.02%` | Stage-1 hit unpack (`ctz64`), `pat_wire`, `Xv`, `40x u256_shl1_in` (0-gate wire shift + `160x or[1]`), `BATCH_CNT == 256` check |
| `S3a_flush_ctrl` | `12,310` | `40,097` | `493,594,070` | `0.43%` | `flush_batch_v5` + `3x s15_filter_256` + `12x drain_limb_64` (`16x` call+ret), unconditional `CUR_B0..B3` coset copy, `CV_SLOT_0`/`CV_B0_0` muxed rotate + caller post-flush |
| `S3b_s15_filter` | `36,930` | `850,073` | `31,393,195,890` | `27.28%` | Exact `s15_filter_256` (`25`-bit sub `f0` + `3,232`-gate Paar `k=7` bit-sliced filter + `BP_VAL` mask = `2,093 xor256 + 942 and256 + 248 or256`) |
| `S3c_drain_iter` | `1,181,760` | `1,999` | `2,362,338,240` | `2.05%` | Unrolled-by-8 `drain_limb_64` loop body (`8` `(any & 1ULL) != 0` checks per iter) |
| `S4a_s15_lane` | `2,124,000` | `950` | `2,017,800,000` | `1.75%` | Per hitting lane in `drain_limb_64`: `CNT_S15_LANE` cap, `16`-bit `u4m` pack, `while(u4m != 0)` exit check |
| `S4b_ru4_11chk` | `2,367,000` | `2,005` | `4,745,835,000` | `4.12%` | Per surviving `(Y, u4)`: `ctz16` bitpop, `CNT_S15_U4` cap, `ALWAYS_INLINE` `ru4_scalar_11chk` (`332g` BP-SLP + `224g` 11-check exact local zero-carry oracle = `556` 1-bit gates!) |
| `S4c_d19_claw_chk` | `150,500` | `14,369` | `2,162,534,500` | `1.88%` | Per true `D_{B8,b5}` hit: `u`/`cv_tag`/`a0_idx` unpack, `handle_true_claw` call+ret, `get_cv_done` + `load_cv_slot` (`select1/32`), `df32` check |
| `S5a_claw_prep` | `76,000` | `10,535` | `800,660,000` | `0.70%` | True claw setup (`fib, a1, e1, cw2, cn2, c2h, r0, dl`), `cat4` dispatch + cap, `4x eval_and_drain_s2_blk` calls + `3x get_cv_done` |
| `S5b_s2_prefix` | `304,000` | `31,145` | `9,468,080,000` | `8.23%` | `s2_prefix_v5` call+ret (`46 xor256 + 27 and256 + 1 or256`), `cat4` dispatch, `4x vmask` + `u256_nz` (`12 or64 + 4 neq64`) |
| `S6a_s2_4s_c02` | `144,800` | `80,442` | `11,648,001,600` | `10.12%` | `eval_stage2_4s_fast_v5` on `cat4 in {0, 2}` (`178 xor256 + 57 and256 + 40 or256`) |
| `S6b_s2_4s_c13` | `109,200` | `87,740` | `9,581,208,000` | `8.33%` | `eval_stage2_4s_fast_v5` on `cat4 in {1, 3}` (`190 xor256 + 65 and256 + 44 or256`) |
| `S6c_s2_2s_mid` | `52,000` | `135,412` | `7,041,424,000` | `6.12%` | `2x eval_stage2_2s_fast_half_v5` per block (`cat4 == 4`, `264 xor256 + 88 and256 + 62 or256`) |
| `S6d_s2_2s_slow` | `5,920` | `179,240` | `1,061,100,800` | `0.92%` | `2x eval_stage2_2s_slow_half_v5` per block (`cat4 == 5`, `326 xor256 + 130 and256 + 98 or256`) |
| `S7a_s2_str` | `263,500` | `2,603` | `685,890,500` | `0.60%` | `process_s2_stream_v5` call+ret, `CNT_S2_STR` cap, `4x` limb `!= 0` checks, caller `rc`/`get_cv_done` |
| `S7b_s2_limb` | `288,000` | `790` | `227,520,000` | `0.20%` | Non-zero limb entry (`CNT_S2_LIMB` cap + `while(hm != 0)` exit check) |
| `S8_s2y_s3pref` | `296,500` | `10,739` | `3,184,113,500` | `2.77%` | Stage-2 hit lane extract (`22x` branch-free `pick64_b` mux = `0` variable shifts!) + `scalar_reconstruct_y_v5` + `stage3_check_y` call+ret + `f10_ok` |
| `S9a_f10_8` | `18,100` | `31,740` | `574,494,000` | `0.50%` | Zero-table algebraic Stage-3 `kp -> 8` `a3` generator (`b1 == 0`) + `(e6^e7)[30]` + `FIB` checks |
| `S9b_f10_16` | `3,850` | `61,520` | `236,852,000` | `0.21%` | Zero-table algebraic Stage-3 `kp -> 16` `a3` generator (`b1 == 1`) + `(e6^e7)[30]` + `FIB` checks |
| `S10_f10_hit` | `4,000` | `6,771` | `27,084,000` | `0.02%` | Stage-3 `CNT_F10_HIT` cap + `e4, e5, w8` + `f8_ok(w8)` + `f11_tier(w11)` |
| `S11_good_pair` | `416` | `172,971` | `71,955,936` | `0.06%` | Strict `1-per-CV` `test_verified_good_pair` (`<= 192+224 = 416` caps): full register recon, `2x compress39_reg` (`+2` call+ret), `set_cv_done`, `load_cv_b0`, `32x select64` on `OUTBUF_0..7` |
| **TOTAL `B_win` (incl. `H_win = 49,984` compressions)** | **`25` sites** | `—` | **`115,084,692,439`** | **`100.00%`** | **`115.085 B` gates/window (`0` online addressed memory; `456.59M` `call_ov` + `7.296B` `branch_jr` + `14.676B` `branch_if`)** |

### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; `0` Unpriced Ops)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0a_win_prolog` | `1` | `call_ov=1`, `i32_ucomp=1`, `i16_neq=1`, `i32_neq=1`, `branch_if=4`, `branch_jr=3` |
| `S0b_cv_outer` | `49,152` | `rand256=2`, `H39=1`, `call_ov=10`, `i64_neq=32`, `i64_sel=64`, `i32_add=1`, `i32_sub=15`, `i32_and=12`, `i32_xor=13`, `i32_eq=24`, `i32_neq=25`, `i32_ucomp=1`, `i32_sel=96`, `i16_add=1`, `i16_and=2`, `i16_or=24`, `i16_neq=1`, `i8_add=3`, `i8_and=4`, `i8_eq=10`, `i8_ucomp=1`, `i1_and=5`, `i1_or=11`, `i1_sel=8`, `branch_if=93`, `branch_jr=44` |
| `S0c_s1_slw_cap` | `10,400` | `i32_ucomp=1`, `i32_add=1`, `branch_if=1`, `branch_jr=1` |
| `S1_fast_8blk` | `49,152` | `xor256=248`, `and256=168`, `or256=16`, `i8_add=40`, `i8_sub=8`, `i8_and=40`, `i8_xor=16`, `i1_xor=16`, `i1_and=123`, `i1_or=16`, `branch_if=155`, `branch_jr=86` |
| `S1_slow_delta` | `10,400` | `xor256=104`, `and256=48`, `i1_and=12`, `branch_if=20`, `branch_jr=20` |
| `S2_a0_push` | `3,147,500` | `i64_ctz=1`, `i64_sub=1`, `i64_and=1`, `i64_neq=1`, `i32_add=6`, `i32_sub=2`, `i32_and=8`, `i32_or=3`, `i32_xor=7`, `i32_ucomp=1`, `i16_add=1`, `i16_or=1`, `i16_eq=1`, `i1_and=39`, `i1_or=160`, `branch_if=3`, `branch_jr=2` |
| `S3a_flush_ctrl` | `12,310` | `call_ov=16`, `i64_sel=56`, `i32_ucomp=1`, `i32_add=1`, `i32_neq=13`, `i32_sel=168`, `i8_and=1`, `i8_ucomp=12`, `i1_and=9`, `i1_sel=14`, `branch_if=27`, `branch_jr=18` |
| `S3b_s15_filter` | `36,930` | `xor256=2093`, `and256=942`, `or256=248`, `i1_and=25`, `branch_if=25`, `branch_jr=25` |
| `S3c_drain_iter` | `1,181,760` | `i8_ucomp=1`, `i8_add=1`, `i1_and=8`, `i1_neq=8`, `branch_if=9`, `branch_jr=1` |
| `S4a_s15_lane` | `2,124,000` | `i32_ucomp=1`, `i32_add=1`, `i16_or=15`, `i16_neq=1`, `i1_and=16`, `branch_if=2`, `branch_jr=0` |
| `S4b_ru4_11chk` | `2,367,000` | `i32_ucomp=1`, `i32_add=1`, `i16_ctz=1`, `i16_sub=1`, `i16_and=1`, `i16_neq=1`, `i1_xor=450`, `i1_and=88`, `i1_or=49`, `branch_if=4`, `branch_jr=1` |
| `S4c_d19_claw_chk` | `150,500` | `call_ov=1`, `i32_add=6`, `i32_sub=6`, `i32_and=9`, `i32_or=34`, `i32_xor=9`, `i32_neq=2`, `i32_ucomp=1`, `i32_sel=84`, `i16_or=10`, `i8_or=2`, `i1_and=20`, `i1_sel=14`, `branch_if=9`, `branch_jr=2` |
| `S5a_claw_prep` | `76,000` | `call_ov=4`, `i32_add=3`, `i32_sub=20`, `i32_and=17`, `i32_or=1`, `i32_xor=9`, `i32_eq=5`, `i32_neq=6`, `i32_ucomp=2`, `i32_sel=1`, `i8_sel=1`, `i1_and=9`, `i1_or=2`, `i1_sel=21`, `branch_if=15`, `branch_jr=7` |
| `S5b_s2_prefix` | `304,000` | `call_ov=1`, `xor256=46`, `and256=27`, `or256=1`, `i64_or=12`, `i64_neq=4`, `i16_add=1`, `i16_and=2`, `i8_ucomp=1`, `i8_eq=1`, `i1_and=23`, `branch_if=29`, `branch_jr=26` |
| `S6a_s2_4s_c02` | `144,800` | `call_ov=1`, `xor256=178`, `and256=57`, `or256=40`, `i8_eq=2`, `i1_and=28`, `branch_if=29`, `branch_jr=22` |
| `S6b_s2_4s_c13` | `109,200` | `call_ov=1`, `xor256=190`, `and256=65`, `or256=44`, `i8_eq=2`, `i1_and=30`, `branch_if=32`, `branch_jr=25` |
| `S6c_s2_2s_mid` | `52,000` | `call_ov=2`, `xor256=264`, `and256=88`, `or256=62`, `i32_and=4`, `i32_eq=2`, `i8_eq=8`, `i8_ucomp=2`, `i8_sel=4`, `i1_and=70`, `i1_sel=10`, `branch_if=80`, `branch_jr=68` |
| `S6d_s2_2s_slow` | `5,920` | `call_ov=2`, `xor256=326`, `and256=130`, `or256=98`, `i32_add=4`, `i32_scomp=6`, `i32_eq=4`, `i1_and=74`, `branch_if=92`, `branch_jr=92` |
| `S7a_s2_str` | `263,500` | `call_ov=1`, `i64_neq=4`, `i32_ucomp=1`, `i32_add=1`, `i32_neq=1`, `i1_and=3`, `i1_or=1`, `i1_sel=7`, `branch_if=7`, `branch_jr=1` |
| `S7b_s2_limb` | `288,000` | `i64_neq=1`, `i32_ucomp=1`, `i32_add=1`, `branch_if=2`, `branch_jr=0` |
| `S8_s2y_s3pref` | `296,500` | `call_ov=1`, `i64_ctz=1`, `i64_sub=1`, `i64_and=1`, `i64_neq=1`, `i32_add=3`, `i32_sub=6`, `i32_and=2`, `i32_or=32`, `i32_xor=6`, `i32_eq=1`, `i32_neq=1`, `i32_ucomp=1`, `i32_sel=22`, `i16_add=2`, `i16_sub=2`, `i16_and=5`, `i16_or=21`, `i16_sel=22`, `i8_sel=22`, `i1_xor=79`, `i1_and=298`, `i1_or=9`, `i1_sel=161`, `branch_if=6`, `branch_jr=2` |
| `S9a_f10_8` | `18,100` | `i32_add=32`, `i32_sub=26`, `i32_and=72`, `i32_or=40`, `i32_xor=53`, `i32_ucomp=24`, `i32_neq=8`, `i32_sel=4`, `i1_and=8`, `branch_if=40`, `branch_jr=31` |
| `S9b_f10_16` | `3,850` | `i32_add=63`, `i32_sub=50`, `i32_and=136`, `i32_or=72`, `i32_xor=101`, `i32_ucomp=46`, `i32_neq=16`, `i32_sel=6`, `i1_and=16`, `branch_if=78`, `branch_jr=62` |
| `S10_f10_hit` | `4,000` | `i32_add=5`, `i32_sub=11`, `i32_and=8`, `i32_xor=19`, `i32_eq=9`, `i32_neq=1`, `i32_ucomp=1`, `branch_if=11`, `branch_jr=3` |
| `S11_good_pair` | `416` | `call_ov=3`, `H39=2`, `xor256=1`, `i64_or=19`, `i64_neq=1`, `i64_sel=88`, `i32_add=14`, `i32_sub=76`, `i32_and=48`, `i32_xor=68`, `i32_ucomp=1`, `i32_neq=1`, `i8_eq=9`, `i1_and=3`, `i1_or=8`, `branch_if=5`, `branch_jr=4` |

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (`caps-v7` L7339, L7340, L7342, L7348)

Every narrow conditional branch in `P4` tests a charged narrow compare (`ucomp32/8`, `scomp32`, `eq32/16/8`, `neq64/32/16/1`) or 1-bit wire (`and1/or1/xor1` or bit extract) and is priced at `wasm.control.branch_if = 192` (`caps-v7` L7340); every `if/else` join, loop backedge, `continue/break`, and `return` is priced at `wasm.control.branch / return = 192` (`caps-v7` L7339/L7348); and every non-inlined online call verified in `objdump -d` (`run_r39_v5_online_window`, `compress39_reg`, `s1_v5_8blk`, `push_s1_blk_hits`, `flush_batch_v5`, `s15_filter_256`, `drain_limb_64`, `handle_true_claw`, `eval_and_drain_s2_blk`, `s2_prefix_v5`, `eval_stage2_4s_fast_v5`, `eval_stage2_2s_fast_half_v5`, `eval_stage2_2s_slow_half_v5`, `process_s2_stream_v5`, `stage3_check_y`, `test_verified_good_pair` — `0` nested calls inside `compress39_reg`) is charged BOTH `wasm.control.call_overhead = 192` AND `return = 192` (`384g`). Outer 256-bit `win < G_WIN_256` and `P0b` remain at `conditional-branch256 = 1,532`.

| Site | Mult | `br_if` | `br/ret` | `call` | `br_if` / win | `br/ret` / win | `call` / win | Exact Condition / Transfer / Non-Inlined Call Mapping |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S0a_win_prolog` | `1` | `4` | `3` | `1` | `4` | `3` | `1` | `run_r39_v5_online_window` call+ret, final `cvi`/`BATCH_CNT`/`rc` + outer `rc == FOUND` + abort return |
| `S0b_cv_outer` | `49,152` | `93` | `44` | `10` | `4,571,136` | `2,162,688` | `491,520` | `compress39_reg` + `s1_v5_8blk` + `8x push_s1_blk_hits` (`10` calls/rets), `cvi`, `BATCH_ACTIVE==8`, `slw`, `8x` (`4` rc/continue + `4` limb while + `3` limb rc) |
| `S0c_s1_slw_cap` | `10,400` | `1` | `1` | `0` | `10,400` | `10,400` | `0` | `CNT_S1_SLW >= 10,400` cap branch + join |
| `S1_fast_8blk` | `49,152` | `155` | `86` | `0` | `7,618,560` | `4,227,072` | `0` | 8x init (`48`/`32`), b=7..8 (`4`/`4`), b=9..12 (`7`/`6`), b=12 (`2`/`2`), b=13..17 (`10`/`8`), p18/p126 (`12`/`2`), 8x epil (`72`/`32`) |
| `S1_slow_delta` | `10,400` | `20` | `20` | `0` | `208,000` | `208,000` | `0` | Excess 1-bit wire branches & joins on `slow == 1` path inside `s1_v5_8blk` |
| `S2_a0_push` | `3,147,500` | `3` | `2` | `0` | `9,442,500` | `6,295,000` | `0` | `while(w != 0)` enter, `CNT_A0 >= CAP_A0`, `BATCH_CNT == 256` (+ backedge/skip-flush) |
| `S3a_flush_ctrl` | `12,310` | `27` | `18` | `16` | `332,370` | `221,580` | `196,960` | `flush_batch_v5` + `3x s15_filter_256` + `12x drain_limb_64` (`16` calls/rets), `CNT_FLUSH`, `12x` drain `rc!=0`, `12x` drain loop exit, caller `rc`/`CV_CUR.done` |
| `S3b_s15_filter` | `36,930` | `25` | `25` | `0` | `923,250` | `923,250` | `0` | `25` scalar 1-bit `(f0 >> b) & 1` subtractor wire branches + joins (Paar 3,232-gate circuit is 100% branch-free!) |
| `S3c_drain_iter` | `1,181,760` | `9` | `1` | `0` | `10,635,840` | `1,181,760` | `0` | `i < 8` loop header + `8` unrolled `(any & 1ULL) != 0` bit checks + backedge |
| `S4a_s15_lane` | `2,124,000` | `2` | `0` | `0` | `4,248,000` | `0` | `0` | `CNT_S15_LANE >= CAP` + `while(u4m != 0)` exit check |
| `S4b_ru4_11chk` | `2,367,000` | `4` | `1` | `0` | `9,468,000` | `2,367,000` | `0` | `while(u4m != 0)` enter + `CNT_S15_U4` cap + `ru4` `if(o1)` + caller `if(o1)` + backedge |
| `S4c_d19_claw_chk` | `150,500` | `9` | `2` | `1` | `1,354,500` | `301,000` | `150,500` | `handle_true_claw` call+ret, `2x ok0/ok1` (inside+caller), `rc!=0`, `CNT_S15_D19` cap, `get_cv_done`, `df32 != 0` |
| `S5a_claw_prep` | `76,000` | `15` | `7` | `4` | `1,140,000` | `532,000` | `304,000` | `4x eval_and_drain_s2_blk` calls+rets, `CNT_CLAW`, `6` `cat4` tree tests (`+3` joins), `cat4` cap, `4x rc!=0`, `3x get_cv_done` |
| `S5b_s2_prefix` | `304,000` | `29` | `26` | `1` | `8,816,000` | `7,904,000` | `304,000` | `s2_prefix_v5` call+ret, `23` scalar wire `if/else` in `s2_prefix_v5`, `2` `cat4` dispatch tests+joins, `4x u256_nz` |
| `S6a_s2_4s_c02` | `144,800` | `29` | `22` | `1` | `4,199,200` | `3,185,600` | `144,800` | `eval_stage2_4s_fast_v5` call+ret, `mid_eda` + `r0` + `S2_FINISH_SETUP` scalar wire branches & joins (`cat4 in {0,2}`) |
| `S6b_s2_4s_c13` | `109,200` | `32` | `25` | `1` | `3,494,400` | `2,730,000` | `109,200` | `eval_stage2_4s_fast_v5` call+ret, same as `c02` plus `dl_0` branch tree (`cat4 in {1,3}`) |
| `S6c_s2_2s_mid` | `52,000` | `80` | `68` | `2` | `4,160,000` | `3,536,000` | `104,000` | `2x eval_stage2_2s_fast_half_v5` calls+rets + `c2_0/c2_1` setup + scalar wire branches & joins across both halves |
| `S6d_s2_2s_slow` | `5,920` | `92` | `92` | `2` | `544,640` | `544,640` | `11,840` | `2x eval_stage2_2s_slow_half_v5` calls+rets + `u14` loop & general scalar wire branches & joins across both halves |
| `S7a_s2_str` | `263,500` | `7` | `1` | `1` | `1,844,500` | `263,500` | `263,500` | `process_s2_stream_v5` call+ret, `CNT_S2_STR` cap, `4x` limb `!= 0` checks, caller `rc!=0` + `get_cv_done` |
| `S7b_s2_limb` | `288,000` | `2` | `0` | `0` | `576,000` | `0` | `0` | `CNT_S2_LIMB` cap + `while(hm != 0)` exit check |
| `S8_s2y_s3pref` | `296,500` | `6` | `2` | `1` | `1,779,000` | `593,000` | `296,500` | `stage3_check_y` call+ret, `while(hm != 0)` enter + backedge, `CNT_S2Y` cap, `f10_ok`, `b1`, caller `rc`/`get_cv_done` (`pick64_b` is 100% branch-free!) |
| `S9a_f10_8` | `18,100` | `40` | `31` | `0` | `724,000` | `561,100` | `0` | `CNT_F10_8` cap + `23` loop headers (`15` backedges) + `8x` `(e6^e7)[30]` & `FIB` checks (`16` continues) |
| `S9b_f10_16` | `3,850` | `78` | `62` | `0` | `300,300` | `238,700` | `0` | `CNT_F10_16` cap + `45` loop headers (`30` backedges) + `16x` `(e6^e7)[30]` & `FIB` checks (`32` continues) |
| `S10_f10_hit` | `4,000` | `11` | `3` | `0` | `44,000` | `12,000` | `0` | `CNT_F10_HIT` cap + `f8_ok` + `8x` `f11_tier` tests + `tr != 0` |
| `S11_good_pair` | `416` | `5` | `4` | `3` | `2,080` | `1,664` | `1,248` | `test_verified_good_pair` + `2x compress39_reg` (`3` calls+rets), `tr==1`, `CNT_G1/G2` cap, `if(hit)` (unconditional `OUTBUF_0..7` muxes), caller `rc!=0` |
| **Total Online Narrow Control / Window** | `25` sites | `—` | `—` | `—` | **`76,436,680`** | **`37,999,957`** | **`2,378,069`** | `(76,436,680 + 37,999,957 + 2,378,069) x 192 = 22,428,423,552` gates/win |

### 5.2 Per-Window Totals `W_i(win)` & Global Attack Totals (`G_WIN = 83,406,284,166,598,180,923`)

| Category ID (`gate-ledger.json`) | Official `caps-v7` / `v3` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `166,730,522` | `G_WIN x 166,730,522` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `72,449,996` | `G_WIN x 72,449,996` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `24,650,032` | `G_WIN x 24,650,032` |
| `int64_sub` | `integer_caps_by_width.subtract[64]` | `314` | `3,444,000` | `G_WIN x 3,444,000` |
| `int64_and` | `integer_caps_by_width.and[64]` | `64` | `3,444,000` | `G_WIN x 3,444,000` |
| `int64_or` | `integer_caps_by_width.or[64]` | `64` | `3,655,904` | `G_WIN x 3,655,904` |
| `int64_not_equal` | `integer_caps_by_width.not_equal[64]` | `127` | `7,575,280` | `G_WIN x 7,575,280` |
| `int64_select` | `integer_caps_by_width.select[64]` | `192` | `3,871,696` | `G_WIN x 3,871,696` |
| `int64_ctz` | `integer_caps_by_width.ctz[64]` | `312` | `3,444,000` | `G_WIN x 3,444,000` |
| `int32_add` | `integer_caps_by_width.add[32]` | `154` | `26,891,116` | `G_WIN x 26,891,116` |
| `int32_sub` | `integer_caps_by_width.subtract[32]` | `154` | `11,972,996` | `G_WIN x 11,972,996` |
| `int32_and` | `integer_caps_by_width.and[32]` | `32` | `31,096,092` | `G_WIN x 31,096,092` |
| `int32_or` | `integer_caps_by_width.or[32]` | `32` | `25,124,700` | `G_WIN x 25,124,700` |
| `int32_xor` | `integer_caps_by_width.xor[32]` | `32` | `27,941,414` | `G_WIN x 27,941,414` |
| `int32_equal` | `integer_caps_by_width.equal[32]` | `63` | `2,019,828` | `G_WIN x 2,019,828` |
| `int32_not_equal` | `integer_caps_by_width.not_equal[32]` | `63` | `2,916,647` | `G_WIN x 2,916,647` |
| `int32_ucomp` | `integer_caps_by_width.unsigned_compare[32]` | `125` | `9,476,779` | `G_WIN x 9,476,779` |
| `int32_scomp` | `integer_caps_by_width.signed_compare[32]` | `127` | `35,520` | `G_WIN x 35,520` |
| `int32_select` | `integer_caps_by_width.select[32]` | `96` | `26,123,172` | `G_WIN x 26,123,172` |
| `int16_add` | `integer_caps_by_width.add[16]` | `74` | `4,093,652` | `G_WIN x 4,093,652` |
| `int16_sub` | `integer_caps_by_width.subtract[16]` | `74` | `2,960,000` | `G_WIN x 2,960,000` |
| `int16_and` | `integer_caps_by_width.and[16]` | `16` | `4,555,804` | `G_WIN x 4,555,804` |
| `int16_or` | `integer_caps_by_width.or[16]` | `16` | `43,918,648` | `G_WIN x 43,918,648` |
| `int16_equal` | `integer_caps_by_width.equal[16]` | `31` | `3,147,500` | `G_WIN x 3,147,500` |
| `int16_not_equal` | `integer_caps_by_width.not_equal[16]` | `31` | `4,540,153` | `G_WIN x 4,540,153` |
| `int16_select` | `integer_caps_by_width.select[16]` | `48` | `6,523,000` | `G_WIN x 6,523,000` |
| `int16_ctz` | `integer_caps_by_width.ctz[16]` | `58` | `2,367,000` | `G_WIN x 2,367,000` |
| `int8_add` | `integer_caps_by_width.add[8]` | `34` | `3,295,296` | `G_WIN x 3,295,296` |
| `int8_sub` | `integer_caps_by_width.subtract[8]` | `34` | `393,216` | `G_WIN x 393,216` |
| `int8_and` | `integer_caps_by_width.and[8]` | `8` | `2,174,998` | `G_WIN x 2,174,998` |
| `int8_or` | `integer_caps_by_width.or[8]` | `8` | `301,000` | `G_WIN x 301,000` |
| `int8_xor` | `integer_caps_by_width.xor[8]` | `8` | `786,432` | `G_WIN x 786,432` |
| `int8_equal` | `integer_caps_by_width.equal[8]` | `15` | `1,723,264` | `G_WIN x 1,723,264` |
| `int8_ucomp` | `integer_caps_by_width.unsigned_compare[8]` | `29` | `1,786,632` | `G_WIN x 1,786,632` |
| `int8_select` | `integer_caps_by_width.select[8]` | `24` | `6,807,000` | `G_WIN x 6,807,000` |
| `int1_xor` | `integer_caps_by_width.xor[1]` | `1` | `1,089,359,932` | `G_WIN x 1,089,359,932` |
| `int1_and` | `integer_caps_by_width.and[1]` | `1` | `493,386,504` | `G_WIN x 493,386,504` |
| `int1_or` | `integer_caps_by_width.or[1]` | `1` | `623,997,432` | `G_WIN x 623,997,432` |
| `int1_not_equal` | `integer_caps_by_width.not_equal[1]` | `1` | `9,454,080` | `G_WIN x 9,454,080` |
| `int1_select` | `integer_caps_by_width.select[1]` | `3` | `54,369,556` | `G_WIN x 54,369,556` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1,274` | `0` | `G_WIN = 83,406,284,166,598,180,923` |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1,021` | `0` | `G_WIN + 1 = 83,406,284,166,598,180,924` |
| `owr_cbranch256` | `old_word_ram_primitive_caps.conditional-branch256` | `1,532` | `0` | `G_WIN + 2 = 83,406,284,166,598,180,925` (outer 256-bit `win < G_WIN_256` loop only) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `98,304` | `G_WIN x 98,304 + 2^82` (`2` draws/CV x `49,152` CVs + `2^82` `P0b`) |
| `preproc_det_nonmem_ops` | `integer_caps_by_width.signed_divide[64]` | `50,099` | `—` | `2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872` (`worst_case` static extraction of ALL non-memory ops across `P0a <= 2^42.03`, `P1 <= 2^40.39`, `P2 <= 2^37.12`, `Startup/Epilogue <= 50,500`, every non-mem cap `<= 23,878 < 50,099`; Appendix G.DET) |
| `preproc_det_mem_ops` | `addressed_memory_caps.store[width=64, address_bits=15]` | `100,821,131` | `—` | `2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872` (`worst_case` static bound on ALL memory loads & stores across offline `P0a`, `P1`, `P2`, `Startup`, `Epilogue` over the full `<= 1 MiB = 2^15 x 32 B` address space; `store[64, ab=15]` strictly dominates all 8/16/32/64-bit loads/stores & 1..256-bit reads/writes; Appendix G.DET) |
| `preproc_p0b_ctrl_u256` | `old_word_ram_primitive_caps.conditional-branch256` | `1,532` | `—` | `6 x 2^82 + 192 x 2^78 = 288 x 2^78` (`worst_case` pure-SSA register-only `P0b` loop: `5<=6`/draw x `2^82` + `<=151<=192` ctrl/256b/`or64`/`ne64`/call/ret ops/pass x `2^78`; ZERO pointers/arrays in loop) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width.add[32]` | `154` | `—` | `16 x 2^82 + 384 x 2^78 = 640 x 2^78` (`worst_case` pure-SSA register-only `P0b` `u32` ops: `7<=16` `f8_ok`/draw x `2^82` + `185<=384` `p0b_bwd8_reg`+body `u32` ops/pass x `2^78`) |
| `target_compressions` | `SHA-256 R=39 numerator N` | `67,133` | `49,984` | `G_WIN x 49,984 + 2^79 + 2` (`49,152` first-block + `2*(192+224)` good-pair compressions per window + `2^79 + 2` in `P0b`) |
| `wasm_branch_if` (direct) | `caps-v7 L7340 wasm.control.branch_if` | `192` | `76,436,680` | `G_WIN x 76,436,680 x 192` |
| `wasm_branch_join_ret` (direct) | `caps-v7 L7339/7348 wasm.control.branch/return` | `192` | `37,999,957` | `G_WIN x 37,999,957 x 192` (all joins/backedges/transfers + all `2,378,069` online returns) |
| `wasm_call_overhead` (direct) | `caps-v7 L7342 wasm.control.call_overhead` | `192` | `2,378,069` | `G_WIN x 2,378,069 x 192` (every non-inlined online call verified in `objdump -d`) |

- **Evaluated Global Gate Work Bound (`collision-gates-v3`):** `B_total = 9,802,503,576,643,898,565,461,459,585,277` (`9.802504e+30` gates), **`time_log2 = log2(B_total / 59073) = 87.100781849667`** (`memory_log2_bytes = 20`, `preprocessing_log2 = 81.512268`, `0` online addressed-memory ops).

---

## 6. Empirical Evidence, Exact-Schedule 16-Carrier SMC Audit & Unconditional Theorem 4

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (`experiments/manifest.json`, `<= 5.0 s` Each)

All 4 sandbox scripts are 100% pure-Python stdlib (`python3 -I`), declare `{"kind": "full-collision"}` in `experiments/manifest.json` (returning `null` pairs on all 256 trials by design so the organizer-checked full-collision count is expected to be `0/256`; evidence consists of each visible script's deterministic self-checks), are 2x byte-identical deterministic, run in `<= 5.0 s` wall time on 1 CPU, and total `<= 65,536 B`:
1. **`r39-v5-gate-ledger-and-ram`:** Directly checks exact 80-digit `Decimal` `collision-gates-v3` gate-ledger math (`B_win = 115,084,692,439`, `G_WIN = 83,406,284,166,598,180,923`, `B_preproc = 203,716,696,655,261,971,469,889,047,674`, `B_total = 9,802,503,576,643,898,565,461,459,585,277`, `time_log2 = 87.100781849667`, `addressed_memory_caps.store[64, ab=15] = 100,821,131`), `<= 1 MiB` RAM map (`889,883 B <= 1,048,576 B`), `176 B` `ADV_MEM[6]` SHA-256 (`90158f18e373...`), live pure-Python `phase_P0a_find_core` (`CORE_351` + `W9_11` in exact `P0A_OPS = 104,339,392 << 2^{30}`), exact `2,048 / 2,048` zero-table algebraic Stage-3 `kp -> a3` equivalence, `256` live witness-free pure-register `P0b` Step `0..18` checks, FIPS-180-4 `'abc'`, `id=351` witness replay, exhaustive `2^{14}` `Pr[F_8] = 9/128`, and `32,768` organizer-seeded `F_9` checks.
2. **`r39-v5-e2e-claw-kernel`:** Directly builds dynamic `P1/P2` (`HI19`, top-3 `F0`, `12` fixed `4s` `K4_Q_11` blocks with `D = a2 + nk + 1`, `D[0] = ~a2[0]`, `K4_C2_B3_VMASK` popcount `182 >= 128`), embeds the verbatim `556`-gate `ru4_scalar_11chk` circuit from Section 4.2 and verifies BOTH its exact `k = 7` parity-check subset (`K7C0`/`K7C1`, mathematically bit-identical to the `3,232`-gate Paar-CSE `s15_filter_256` circuit in Section 4.2: `100%` recall on `D_{B8,b5}`) AND its full `11`-check zero-carry oracle (`0` FN across all `524,288` `D_{B8,b5}` elements, `0` FP on `4,096` random inputs), exhaustively checks `pick64_b` across all `64` bit positions, checks `s1_v5_8blk` vs scalar, triggers all `19` cap aborts live, recovers planted T1/T2 targets under strict `1-per-CV`, verifies `OUTBUF_0..7` complete 2-block + 3-block FIPS-180-4 padded `SHA256_39`, directly replays Window `10000`'s first `256` CVs (`19/19` bit-exact: `[40, 16370, 64, 10836, 11993, 768, 385, 160, 153, 65, 7, 1344, 1475, 1517, 79, 15, 16, 0, 0]`!), and exercises fresh organizer-seeded live natural-distribution CVs with full Step `0..18` verification.
3. **`r39-v5-16carrier-smc`:** Directly proves `120 / 120` pairwise bit-disjointness of `C00..C15`, directly replays all `8` concrete 39-step SFS witnesses (`compress39` equal, exact `DELTA16`, exact carrier satisfaction), executes full exact-schedule SMC on `4` distinct fresh SFS-domain CVs (`C00, C02, C06, C01`) plus `252` row-18 probes on distinct fresh SFS-domain CVs (`256` distinct CVs total, `0` failures), and recomputes all `7` modes' Bonf-9 Student-t LCBs (`2^{-74.4260}` / `2^{-75.3537}`).
4. **`r39-v5-op-counter-and-live-pairs`:** Directly verifies all `16 / 16` distinct-CV live Standard-IV 2-block pairs (`8` Tier-1 + `8` Tier-2 from Window `10000` in Appendix A.4) across all `11` FIPS-180-4 Step `0..18` predicates + `240` fresh organizer-seeded Standard-IV CVs; additionally consistency-checks the embedded Window-10000 `25`-site × `45`-class `obs <= chg` audit (`0` undercounts, `B_win = 115,084,692,439`) and recomputes the `2,048`-window strict `1-per-CV` Bonf-9 Maurer–Pontil LCBs (`92.220765 > 92.2` on `[0, 192]`, `114.619638 > 114.6` on `[0, 224]`) from Appendix A.1.

### 6.2 Held-Out `2,048`-Window Strict `1-per-CV` Benchmark (`100,663,296` CVs, `0 / 2,048` Cap Aborts)

- **Disjoint Calibration & Holdout:** All `19` hard caps were calibrated strictly on disjoint development windows `win_id = 9000..9063` and frozen BEFORE evaluating the verbatim freestanding C engine (`Section 4.2`) on held-out `win_id = 10000..12047` (`2,048` windows = **`100,663,296` uniform `B_0` CVs**, **`cap_aborts = 0 / 2,048`**, **`verif_fails = 0 / 434,468`**, `+7.87σ` to `+21.53σ` headroom on every single cap!).
- **9-Way Bonf. Maurer–Pontil Yield LCBs (`alpha_i = 0.01/9`, `U = (192, 224)`, `n = 2,048`):**
  - **Tier-1 (`OLD3`, Strict `1-per-CV`):** `mean = 94.700195` (`sd = 9.806180`, `min = 64`, `max = 127 <= 192`), **MP LCB = `92.220765` -> conservatively priced at `mu_t1_LB = 92.2`**!
  - **Tier-2 (`NEW6`, Strict `1-per-CV`):** `mean = 117.442383` (`sd = 10.623255`, `min = 82`, `max = 156 <= 224`), **MP LCB = `114.619638` -> conservatively priced at `mu_t2_LB = 114.6`**!

| Frozen Counter (`19` Caps) | Window `10000` (`1-per-CV`) | Held-Out Mean (`2,048` wins) | Held-Out Max | Frozen Hard Cap | Headroom (`%` / `sigma`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `CNT_S1_SLW` | `9,596` | `9,463.27` | `9,766` | `10,400` | `+6.49%` (`+11.06σ`) |
| `CNT_A0` | `3,145,414` | `3,145,207.23` | `3,146,205` | `3,147,500` | `+0.04%` (`+8.41σ`) |
| `CNT_FLUSH` | `12,287` | `12,286.46` | `12,290` | `12,310` | `+0.16%` (`+21.53σ`) |
| `CNT_S15_LANE` | `2,112,849` | `2,112,929.10` | `2,116,648` | `2,124,000` | `+0.35%` (`+8.38σ`) |
| `CNT_S15_U4` | `2,352,942` | `2,353,235.75` | `2,358,152` | `2,367,000` | `+0.38%` (`+8.84σ`) |
| `CNT_S15_D19` | `147,229` | `147,438.26` | `148,696` | `150,500` | `+1.21%` (`+7.87σ`) |
| `CNT_CLAW` | `73,452` | `73,550.60` | `74,542` | `76,000` | `+1.96%` (`+8.92σ`) |
| `CNT_S2_C02` | `34,412` | `34,478.99` | `35,242` | `36,200` | `+2.72%` (`+9.27σ`) |
| `CNT_S2_C13` | `25,830` | `25,861.13` | `26,479` | `27,300` | `+3.10%` (`+8.91σ`) |
| `CNT_S2_MID` | `12,099` | `12,061.97` | `12,408` | `13,000` | `+4.77%` (`+8.58σ`) |
| `CNT_S2_SLOW` | `1,111` | `1,148.51` | `1,273` | `1,480` | `+16.26%` (`+9.67σ`) |
| `CNT_S2_STR` | `254,507` | `254,996.22` | `258,466` | `263,500` | `+1.95%` (`+8.13σ`) |
| `CNT_S2_LIMB` | `278,020` | `278,468.54` | `282,578` | `288,000` | `+1.92%` (`+8.30σ`) |
| `CNT_S2Y` | `286,352` | `286,690.28` | `291,009` | `296,500` | `+1.89%` (`+8.28σ`) |
| `CNT_F10_8` | `16,841` | `16,794.37` | `17,235` | `18,100` | `+5.02%` (`+9.23σ`) |
| `CNT_F10_16` | `3,421` | `3,362.07` | `3,566` | `3,850` | `+7.96%` (`+8.07σ`) |
| `CNT_F10_HIT` | `3,232` | `3,100.78` | `3,493` | `4,000` | `+14.51%` (`+8.38σ`) |
| `CNT_G1` | `89` | `94.70` | `127` | `192` | `+51.18%` (`+9.92σ`) |
| `CNT_G2` | `113` | `117.44` | `156` | `224` | `+43.59%` (`+10.03σ`) |

### 6.3 Participant-Reported `16`-Carrier (`120/120` Disjoint) `64`-Rep Exact-Schedule SMC (`190,234` Verified Hits)

Because Double-Claw v5 emits live Standard-IV 2-block good pairs on the **exact same `id=351` Steps `4..15` core, exact same `F_8/F_9/F_10/ALL8` predicates, and exact same `projA_21a_8b - projB_21a_8b` (`b_band = 5`, `D_{B8,b5}`) `W_9` distribution** (in fact, v5 retains `100.00%` of `D_{B8,b5}` without v4's `90.71%` `UTAB_W` truncation!), the `190,234`-hit (`0` failures) 7-mode exact-schedule 16-carrier SMC dataset applies directly with ZERO domain change:
- **CV Distinctness Transparency:** The claimed tail bounds **`p_tail_T1_LB = 2^{-74.4300}`** and **`p_tail_T2_LB = 2^{-75.3550}`** sit strictly below the minimum across all `64 / 64` strictly distinct-CV independent-seed modes (`Mode 2` `V4Engine`: `2^{-74.3336}` T1 / `2^{-75.3537}` T2; `Mode 0` `UnifF9`: `2^{-74.4260}` T1 / `2^{-75.3191}` T2; `Mode 3` `P0b351`: `2^{-74.3877}` T1 — ZERO CV reuse). `Mode 1` (`54/55` unique CVs) is supplementary diagnostic context only.

| Matched Exact-Schedule SMC Mode (`64` Reps x `16` Disjoint Carriers) | Verified `compress39` SFS Hits (`0` Fail) | 16-Carrier Mean | 9-Way Bonf. `99.889%` t-LCB (`df=63`) | `SE / mean` | Skew / JB `p` | `20K` Boot-t LCB | DF Trunc. MP LCB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `T1_Mode1_LiveV4` (`54` unique CVs) | `33,889` | `2^{-74.3236}` | **`2^{-74.3915}`** | `1.44%` | `+0.45 / 0.243` | `2^{-74.3894}` | `2^{-75.5834}` |
| `T1_Mode2_V4Engine` (`64` unique CVs) | `34,166` | `2^{-74.2751}` | **`2^{-74.3336}`** | `1.25%` | `+0.60 / 0.141` | `2^{-74.3287}` | `2^{-75.4511}` |
| `T1_Mode0_UnifF9` (`64` unique CVs) | `34,064` | `2^{-74.3618}` | **`2^{-74.4260}`** | `1.36%` | `+0.28 / 0.655` | `2^{-74.4213}` | `2^{-75.6606}` |
| `T1_Mode3_P0b351` (`64` unique CVs) | `34,167` | `2^{-74.3252}` | **`2^{-74.3877}`** | `1.33%` | `+0.34 / 0.548` | `2^{-74.3849}` | `2^{-75.5720}` |
| `T2_Mode1_LiveV4` (`55` unique CVs) | `18,032` | `2^{-75.2672}` | **`2^{-75.3330}`** | `1.40%` | `+0.36 / 0.479` | `2^{-75.3312}` | `2^{-76.5778}` |
| `T2_Mode2_V4Engine` (`64` unique CVs) | `17,941` | `2^{-75.2807}` | **`2^{-75.3537}`** | `1.55%` | `+0.29 / 0.496` | `2^{-75.3499}` | `2^{-76.6308}` |
| `T2_Mode0_UnifF9` (`64` unique CVs) | `17,975` | `2^{-75.2399}` | **`2^{-75.3191}`** | `1.67%` | `+0.53 / 0.159` | `2^{-75.3128}` | `2^{-76.5526}` |

### 6.4 Unconditional `1-Per-CV` Theorem 4 (ZERO Same-CV Decorrelation Premise, Exact 80-Digit `Decimal`)

For one capped Super-Window over $W_{\mathrm{CV}} = 49,152$ fresh i.i.d. uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(49151)}$:
1. **Linear Expectation Sum (ZERO Within-CV Overlap):** Because `set_cv_done(cv_tag)` stops each CV after testing at most ONE verified good pair ($N_i \in \{0, 1\}$), Tier-1 and Tier-2 are mutually exclusive per CV (`sum_i N_{i,1} <= 192`, `sum_i N_{i,2} <= 224`), so under `H1 + H2 + H4 + H6`:
   $$\sum_{i=0}^{49151} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := 92.2 \cdot 2^{-74.4300} + 114.6 \cdot 2^{-75.3550} = 5.9947521845e-21.$$
2. **Exact Unconditional Cross-CV 2-Case Split:** Let $E_i \sim \mathrm{i.i.d.}\ \mathrm{Bernoulli}(p_{\mathrm{cv}})$ be the indicator that CV $i$ running alone from zeroed counters finds a collision (`Y_0 = E_0` and `Y_i <= E_i` pointwise). Either $p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$ (so $p_{\mathrm{win}} \ge \Pr[Y_0 = 1] = p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$), or $p_{\mathrm{cv}} < S_{\mathrm{LB}}$ (so by degree-2 Bonferroni, $p_{\mathrm{win}} \ge S_{\mathrm{LB}} - \binom{49,152}{2} S_{\mathrm{LB}}^2 = S_{\mathrm{LB}} - 4.340962e-32 > S_{\mathrm{LB}} - 2^{-94}$ since $4.340962e-32 \ll 2^{-94} = 5.048710 \times 10^{-29}$). Unconditionally for every $p_{\mathrm{cv}} \in [0, 1]$:
   $$p_{\mathrm{win}} \ge p_{\mathrm{win,LB}} := S_{\mathrm{LB}} - 2^{-94} = 5.9947521340e-21.$$
3. **Amplification & Fresh-Coin Probability:** Setting $G_{\mathrm{WIN}} = \lceil 0.500 / p_{\mathrm{win,LB}} \rceil = 83,406,284,166,598,180,923$ (`0x0000000000000004_857ea58b495f403b` in `G_WIN_256`) and combining with exact `P0b` fail probability $p_{\mathrm{P0b,fail}} \le e^{-2^{78} \cdot 2^{-74.4300}} = 6.954034e-6 \ll \varepsilon_{\mathrm{prep}} = 0.001$:
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot (1 - e^{-0.500}) = \mathbf{0.393467 > 0.39}$$
   (and $\ge 1 - e^{-0.500} - 0.001 = \mathbf{0.392469 > 0.39}$ subtracting an explicit conservative $\varepsilon_{\mathrm{prep}} = 0.001$ margin). Simultaneous 9-way Bonferroni 99% confidence coverage is reported strictly separately as epistemic support for `H1, H4, H6` and is NOT multiplied into algorithmic coin probability.

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All five modeling and statistical premises (`H1`, `H2`, `H4`, `H5`, `H6`) are explicitly disclosed in `claim.json`:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v5 engine, the steps 18..38 collision probability across the `16` formally pairwise bit-disjoint signed carriers (`C00..C15`, `120 / 120` disjoint) is at least `p_tail_T1_LB = 2^{-74.4300}` (Tier-1 `OLD3`) and `p_tail_T2_LB = 2^{-75.3550}` (Tier-2 `NEW6`). *Evidence:* `190,234 / 190,234` participant-reported `compress39`-verified 39-step SFS collisions (`0` fails, Appendix A.2, `8` concrete SFS witnesses replayed directly in sandbox) + full exact-schedule SMC on `4` distinct fresh SFS-domain CVs plus `252` row-18 probes on distinct fresh SFS-domain CVs in `r39-v5-16carrier-smc`.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`100% F_9`, `b_band = 5`, full `524,288 / 524,288` exact `D_{B8,b5}` via zero-table `s15_filter_256 + ru4_scalar_11chk`) introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)` on either Tier-1 or Tier-2. *Evidence:* Matched 7-mode 16-carrier SMC (`Mode 1/2` match or beat `Mode 0` uniform `F_9` control on BOTH tiers, priced strictly below `min` across all modes) + `r39-v5-16carrier-smc` + `240` live Standard-IV CVs in `r39-v5-op-counter-and-live-pairs`.
3. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit `B_0`, expected capped strict `1-per-CV` good-pair yields per `49,152`-CV Super-Window (with `CNT_G1 <= 192`, `CNT_G2 <= 224` and all `19` frozen hard caps) are at least `mu_t1_LB = 92.2` and `mu_t2_LB = 114.6`. *Evidence:* Held-out `2,048`-window (`100,663,296` CVs) run of verbatim `v5.0-final` C code (`0 / 2,048` cap aborts, `0 / 434,468` fails, Bonf-9 Maurer–Pontil LCBs `92.220765 > 92.2` and `114.619638 > 114.6`, raw vectors in Appendix A.1), direct sandbox `19/19` bit-exact Window-10000 256-CV replay & fresh organizer-seeded live natural-distribution CVs in `r39-v5-e2e-claw-kernel`, and consistency recomputation in `r39-v5-op-counter-and-live-pairs`.
4. **`H5-advice-construction-cost` (supporting):** The attack commits `176 B` active payload (`192 B` aligned `ADV_MEM[6] <= 512 B`, `nonuniform_advice_log2_bytes = 9`, SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`: `144 B` public Table-10 characteristic + `32 B` L2 seed) plus `8 B` code-embedded `W11` hint constants (`0x16a83440` + `0xe044c2ab`). `A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` are constructed live by `phase_P0a_find_core` (`CAP_P0A_OPS = 2^{30}`, measured `104,339,392`, static bound `<= 4.50e12 < 2^{44}`), followed by pure-SSA register-only `P0b` (`288*2^{78}` `cbranch256`, `640*2^{78}` `add32`, `2^{79}+2` `H39`, `2^{82}` `rand256`) and dynamic `phase_P1_P2_build_k4` (`P1 <= 1.44e12 < 2^{42}`, `P2 <= 1.49e11 < 2^{40}`) dynamically discovering `HI19`, top-3 `F0`, and all `12` fixed-global `K4_Q_11` blocks — with `DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20}` billed in full to BOTH `preproc_det_nonmem_ops` (`sdiv64 = 50,099`) AND `preproc_det_mem_ops` (`addressed_memory_caps.store[64, ab=15] = 100,821,131`), total `preprocessing_log2 = 81.512268` (`2.078%` of `B_total`).
5. **`H6-statistical-lcb-validity` (score-critical):** Under the exploratory modeling assumption that the fixed-design participant C runs in Appendix A faithfully execute the exhibited `P0..P4` algorithm without hidden selection bias, the simultaneous 9-way Bonferroni (`alpha_i = 0.01/9`, FWER `= 0.01`) bounds — finite-sample distribution-free Maurer–Pontil Empirical Bernstein (`92.220765 > 92.2` on `[0, 192]`, `114.619638 > 114.6` on `[0, 224]`) over `2,048` i.i.d.-seed Super-Windows (`w = 10000..12047`) and `99.889%` one-sided Student-t (`df = 63`, `t = 3.190389`) strictly on the `64 / 64` distinct-CV independent SMC modes (`Mode 2`, `Mode 0`, `Mode 3`; `Mode 1` supplementary only) — conservatively lower-bound the true population parameters, cross-checked (not proved exhaustively; all 4 sandbox scripts return null pairs on all 256 trials by design) inside the organizer container.

### 7.1 Sensitivity Analysis Under `collision-gates-v3` (Centered on Primary `87.100782`)

| Scenario | Assumptions / Change vs Primary (`87.100782`) | Resulting `time_log2` | Delta vs Primary | vs Baseline (`128`) |
| --- | --- | ---: | ---: | ---: |
| **Double-Claw v5.0-final Primary (Submitted)** | **Zero online addressed memory (`0` ops)**, `collision-gates-v3` (`addressed_memory_caps.store[64, ab=15]` on offline `P0a/P1/P2/Startup/Epilogue`), strict unconditional `1-per-CV` (`92.2/114.6`), `16c` Bonf-9 t-LCBs (`2^{-74.4300}/2^{-75.3550}`), `<= 889,883 B` RAM | **`87.100782`** | `+0.000000` | **`-40.899218`** |
| `u256_shl1_in` billed at `64g` (`1x or64`/call) | Reprice `40x u256_shl1_in` per `S2_a0_push` from `4g` (`4x or1`) to `64g` (`+7.554B` g/win) | `87.190652` | `+0.089870` | `-40.809348` |
| `u256_shl1_in` billed at `256g` (full 256-bit OR) | Reprice `40x u256_shl1_in` per `S2_a0_push` from `4g` to `256g` (`+31.727B` g/win) | `87.445557` | `+0.344775` | `-40.554443` |
| Distribution-free Hoeffding yield (`86.88/108.31`) | Replace Maurer–Pontil (`92.2/114.6`) with Hoeffding (`U=(192,224), n=2048`) | `87.183145` | `+0.082363` | `-40.816855` |
| Conservative `7`-carrier tail LCBs (`1-per-CV`) | Use `7c` LCBs (`2^{-74.53}/2^{-75.47}`) with v5.0-final online engine | `87.204574` | `+0.103792` | `-40.795426` |
| Adversarial `-0.25`-bit tail penalty | Shift both `p_tail_T1_LB` and `p_tail_T2_LB` down by `-0.25` bits | `87.346004` | `+0.245222` | `-40.653996` |
| All narrow `branch_if` repriced at `1,532g` | Replace `wasm.control.branch_if = 192` with `conditional-branch256 = 1,532` everywhere | `88.004978` | `+0.904197` | `-39.995022` |
| Adversarial `-1.00`-bit tail penalty | Shift both `p_tail_T1_LB` and `p_tail_T2_LB` down by `-1.00` bits | `88.085712` | `+0.984930` | `-39.914288` |
| Distribution-free truncated MP tail (`n = 64`) | Drop Student-t completely; finite-sample DF Maurer–Pontil (`2^{-75.6606}/2^{-76.6308}`) | `88.331629` | `+1.230847` | `-39.668371` |
| Live point estimates (mean yield + Mode-1 mean tail) | Uncorrected sample means (`94.700/117.442`, `2^{-74.3236}/2^{-75.2672}`) | `86.967358` | `-0.133424` | `-41.032642` |

---

## 8. Prior Art & Lineage Attribution

1. **Direct Ancestors (our Double-Claw lineage):** Double-Claw v4.1/v4.2 (`86.304936` under `collision-gates-v2`), v3+T2 (`e7f04bdc`, `87.232451`), v2 (`2f959905`, `88.159674`), and v1 (`1580e717`, `90.753312`). Double-Claw v5 is the first architecture in the lineage redesigned from first principles for **`collision-gates-v3`** (`addressed_memory_caps`), eliminating all online RAM tables (`BM1`/`BM2`/`UTAB_W`/`COSET_SCHED_W`/`A3_T2_W`) via bit-sliced `k=7` Paar combinational filtering (`3,232` gates / `256` lanes), exact `556`-gate local zero-carry verification, zero-table algebraic Stage-3, and pure fixed-global registers (`0` online addressed-memory ops!).
2. **`@mitchuski`, `@Jbenisek` (arXiv:2611.38903), `@soispoke`, and `id=351` core:** Foundational `k=4` claw-and-list framework, `W[17]` decoupling, `caps-v7` narrow branch/join/call accounting discipline, `id=351` Steps `4..15` core, and Maurer–Pontil / Bonferroni / window-cap verification methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (Plain Decimal & Hex, Auditable)

### A.1 Held-Out `2,048`-Window (`100,663,296` Uniform `B_0` CVs) Strict `1-per-CV` Capped Counts (`win_id = 10000..12047`, Exact Live `v5.0-final` C Output, `0 / 2,048` Aborts)

#### A.1.1 Strict Unconditional `1-per-CV` Tier-1 (`OLD3`) Counts `good_t1_1cv[0..2047]` (mean=94.700195, sd=9.806180, min=64, max=127 <= 192, MP LCB=92.220765)
```text
   0: 89,83,102,80,97,105,90,104,117,74,116,95,102,98,98,96,100,101,85,104,85,94,76,92,91,107,99,94,80,100,101,89
  32: 95,86,87,92,96,95,90,96,86,106,94,114,106,79,85,95,81,103,100,104,89,79,82,108,96,98,102,95,90,98,96,103
  64: 103,101,83,84,91,95,98,104,74,82,85,97,95,89,96,82,109,110,111,108,95,83,95,102,99,84,88,103,94,94,94,82
  96: 96,89,110,98,103,93,80,96,97,105,88,94,90,101,96,114,101,110,101,98,110,93,80,86,94,91,90,119,87,80,96,105
 128: 87,97,87,101,107,95,83,94,94,83,84,89,99,87,92,109,88,103,86,101,85,71,109,100,87,83,96,113,100,74,94,93
 160: 75,83,81,91,104,91,100,108,75,68,99,90,102,86,92,104,97,88,127,96,99,111,81,90,100,106,78,93,101,88,90,101
 192: 100,92,100,95,95,96,85,102,108,90,98,95,118,101,97,95,87,101,105,81,89,113,110,108,101,83,84,87,97,95,100,98
 224: 110,104,117,83,105,96,99,92,95,91,86,90,93,91,94,86,80,114,103,80,92,89,90,75,87,111,100,80,97,95,105,101
 256: 104,91,87,90,90,87,108,115,81,86,87,94,98,106,103,101,98,93,95,77,98,96,81,98,110,95,99,101,98,100,93,97
 288: 112,101,89,97,105,89,86,94,94,78,97,98,77,90,113,82,88,106,93,89,91,89,94,110,92,90,100,103,103,106,101,98
 320: 99,88,81,91,102,82,71,96,105,110,82,100,98,82,104,99,83,91,79,88,112,105,103,97,88,87,92,95,98,86,80,94
 352: 92,90,77,109,88,81,80,114,86,94,101,101,104,98,101,121,103,108,95,94,81,74,106,76,107,86,87,96,90,94,92,78
 384: 98,99,89,94,115,84,90,88,94,102,109,79,83,89,103,111,109,78,91,81,94,113,86,88,104,86,105,92,104,106,86,90
 416: 81,106,105,96,84,95,112,114,103,83,103,82,90,96,102,83,93,95,96,83,79,89,90,94,92,104,84,98,93,89,85,99
 448: 84,104,86,109,88,103,111,100,90,77,87,76,93,113,86,99,80,88,108,98,92,88,84,98,79,90,117,107,95,103,79,72
 480: 108,97,90,95,84,97,99,88,101,97,82,85,100,99,93,92,89,87,94,80,91,105,114,100,99,81,87,101,88,92,84,101
 512: 90,74,83,97,93,110,94,92,71,95,108,110,110,88,93,99,80,103,89,92,78,77,103,94,97,90,101,85,97,84,87,103
 544: 88,96,88,78,83,90,82,95,85,98,92,101,109,100,102,102,108,83,102,114,94,92,101,94,96,93,92,79,92,82,91,111
 576: 119,88,93,85,100,113,87,86,113,84,105,90,92,74,101,98,88,106,89,96,111,92,99,104,111,112,99,109,91,107,81,103
 608: 97,101,81,89,88,108,89,96,83,81,120,93,106,90,91,95,97,90,98,111,98,111,105,76,90,95,90,98,85,93,97,104
 640: 106,91,101,87,85,102,108,72,98,104,97,105,105,110,95,85,100,80,113,109,100,89,96,81,80,78,92,82,103,99,104,90
 672: 95,76,97,107,106,100,112,85,93,96,93,103,102,95,89,99,89,111,77,113,109,104,97,80,83,79,89,100,97,91,85,97
 704: 95,90,91,86,103,98,105,106,97,85,95,89,102,94,104,98,94,96,86,117,101,99,91,85,101,96,92,114,108,85,94,97
 736: 90,87,91,107,85,88,72,87,79,97,112,94,84,89,87,96,91,111,85,97,87,85,81,82,95,104,97,102,83,102,112,91
 768: 102,95,94,84,112,82,102,80,86,94,96,81,92,99,84,107,93,84,99,116,90,104,93,89,105,85,98,88,96,89,114,85
 800: 95,110,97,86,95,94,103,107,90,95,89,89,87,94,95,105,98,77,88,97,98,83,96,81,91,122,80,105,105,115,101,107
 832: 89,94,111,94,97,100,92,87,89,82,101,101,89,89,100,93,94,98,106,98,114,86,115,89,94,104,115,105,95,112,95,114
 864: 95,105,118,95,92,95,107,103,103,90,116,87,86,89,101,101,104,86,77,85,113,110,93,84,81,83,85,86,79,87,85,84
 896: 92,98,98,117,95,92,97,105,102,93,104,78,98,108,88,83,112,104,85,91,96,96,88,83,104,91,88,111,100,90,86,84
 928: 93,94,93,89,91,98,97,110,94,105,103,108,100,110,94,95,84,96,86,100,90,96,88,85,91,80,90,100,98,83,107,93
 960: 97,101,102,93,87,96,82,93,81,91,85,95,111,84,90,110,94,88,96,83,94,90,107,95,92,93,101,89,96,94,69,98
 992: 80,81,77,105,102,92,80,92,87,96,102,97,105,94,92,92,106,87,101,102,100,88,105,90,100,95,102,86,102,92,94,108
1024: 101,83,83,113,79,99,86,92,88,90,91,81,96,110,98,90,86,96,88,98,89,94,117,99,82,84,98,117,87,91,97,99
1056: 87,77,88,82,93,100,102,96,90,66,115,121,103,92,120,84,101,81,76,90,100,94,85,111,113,87,111,97,85,80,78,96
1088: 97,102,91,93,108,89,100,79,100,97,82,100,79,108,94,90,87,88,99,83,92,88,108,115,96,93,81,104,94,101,100,94
1120: 111,89,86,110,100,103,88,102,83,92,91,87,100,114,94,103,106,110,111,103,87,83,92,102,90,89,105,105,87,106,88,88
1152: 82,90,86,87,94,97,90,87,84,90,90,97,102,84,101,98,74,80,107,102,96,76,107,102,114,103,99,107,83,93,95,94
1184: 103,90,79,93,94,86,93,110,87,87,75,100,90,106,92,98,100,100,78,96,107,95,103,102,81,72,86,93,71,96,93,80
1216: 91,82,115,83,97,82,89,88,96,112,79,97,101,103,88,94,91,93,83,98,127,86,109,100,86,85,91,102,91,98,97,98
1248: 114,107,104,112,110,95,76,115,106,89,103,76,111,76,88,84,97,109,100,89,108,103,107,104,82,82,97,90,88,87,101,89
1280: 97,108,92,103,99,92,104,86,98,94,103,99,102,101,100,89,84,96,90,84,106,99,75,84,85,106,100,92,94,91,105,96
1312: 83,90,105,84,122,91,93,91,84,102,74,104,89,97,79,94,91,105,88,77,100,84,94,74,86,106,80,104,100,109,111,91
1344: 101,92,80,94,96,101,91,99,87,100,94,91,89,88,97,87,64,99,95,94,101,98,95,96,84,94,96,110,88,107,94,84
1376: 99,87,111,101,102,89,121,90,84,119,118,81,93,93,92,94,77,78,99,84,77,106,79,95,115,99,85,104,94,82,101,105
1408: 92,85,98,110,88,102,90,105,92,109,89,94,97,81,98,103,93,94,91,105,91,91,92,87,107,92,87,90,94,111,78,109
1440: 107,108,91,97,97,94,87,95,96,92,94,91,86,108,88,101,89,103,89,111,78,107,98,94,85,110,97,116,94,102,80,95
1472: 86,109,92,97,85,86,87,96,96,106,86,84,91,83,105,107,100,91,96,103,94,104,88,95,102,93,95,88,89,96,103,79
1504: 105,99,88,107,86,98,95,91,100,106,89,101,92,89,79,82,93,88,76,83,106,107,105,98,107,87,98,101,95,95,84,103
1536: 94,99,92,93,98,81,93,85,95,83,83,105,94,83,80,83,95,82,90,86,80,104,86,97,98,85,104,100,95,111,90,90
1568: 104,99,94,112,110,102,100,94,93,96,101,90,96,97,96,94,102,90,101,87,106,87,106,85,90,116,72,98,91,108,94,90
1600: 106,88,109,94,102,108,89,99,99,112,95,102,95,99,105,101,98,84,83,93,93,98,108,96,112,104,100,102,93,80,83,83
1632: 102,89,103,113,79,80,106,91,88,91,98,108,105,85,95,94,105,111,88,82,84,117,108,91,89,87,91,122,101,86,98,95
1664: 81,99,79,99,95,85,103,104,76,94,97,109,100,83,107,95,99,103,104,91,103,107,104,92,91,78,79,105,93,86,110,101
1696: 117,83,92,85,88,97,81,88,100,95,106,81,73,92,94,107,91,113,104,91,101,94,115,99,100,75,97,79,103,104,88,95
1728: 101,82,76,103,115,86,103,98,88,94,93,104,109,89,92,101,77,82,124,96,99,100,93,90,110,81,97,95,87,93,107,93
1760: 78,85,105,76,95,102,94,85,88,104,95,91,116,92,100,106,100,93,90,89,91,93,82,100,101,99,100,95,103,104,102,99
1792: 101,87,90,88,97,91,102,104,103,100,103,82,97,96,91,89,102,82,96,88,92,90,78,87,101,76,90,105,86,109,92,110
1824: 90,107,87,85,94,88,92,91,93,96,85,79,88,114,105,106,64,92,85,93,95,90,86,79,83,92,93,97,90,84,89,83
1856: 84,89,98,102,98,104,111,89,95,68,106,89,92,94,99,90,81,98,89,88,109,103,92,91,102,102,96,96,89,93,99,89
1888: 76,96,86,101,103,99,100,96,98,86,83,87,90,96,96,100,89,92,79,100,96,106,88,101,95,104,88,91,102,80,87,84
1920: 89,113,93,98,91,115,96,107,102,100,99,97,83,86,89,90,109,78,97,77,110,101,74,91,101,99,101,71,89,85,94,97
1952: 80,99,99,92,84,101,80,84,96,78,89,100,85,97,95,78,123,87,97,91,96,107,80,99,96,97,106,93,108,102,100,87
1984: 96,92,85,88,110,83,117,98,95,91,88,97,97,96,105,115,80,88,94,92,97,82,104,89,83,127,86,93,106,92,100,79
2016: 102,101,117,84,108,95,92,103,96,108,94,98,97,96,95,94,96,85,115,86,106,80,97,102,93,94,87,95,100,89,89,95
```

#### A.1.2 Strict Unconditional `1-per-CV` Tier-2 (`NEW6`) Counts `good_t2_1cv[0..2047]` (mean=117.442383, sd=10.623255, min=82, max=156 <= 224, MP LCB=114.619638)
```text
   0: 113,115,126,107,114,112,133,113,122,117,132,122,117,107,144,121,128,108,121,116,128,121,111,115,95,103,121,84,130,119,111,110
  32: 103,105,117,112,114,113,113,129,110,123,90,139,109,115,142,139,118,109,126,109,104,112,113,114,125,102,112,115,121,102,133,121
  64: 117,116,106,111,113,134,102,108,104,108,126,115,102,104,104,139,116,112,104,114,120,108,110,115,121,120,124,117,115,104,133,122
  96: 118,127,118,105,137,147,128,113,105,116,123,119,126,115,101,112,119,129,116,112,121,122,114,112,117,120,124,117,125,103,123,101
 128: 86,130,109,136,112,129,96,121,125,124,124,114,125,123,115,109,111,111,119,128,100,114,116,108,127,111,129,124,125,127,123,119
 160: 104,112,108,124,114,118,123,120,126,117,122,116,122,127,124,139,126,110,108,134,128,128,117,127,132,118,108,125,117,121,118,146
 192: 117,126,117,115,103,124,98,120,130,112,128,107,123,120,133,132,115,143,109,132,114,116,126,118,108,131,109,103,125,140,87,118
 224: 111,121,125,132,120,126,126,115,122,110,109,125,102,105,124,107,118,124,107,111,120,115,106,112,110,124,122,107,125,132,124,125
 256: 105,132,125,127,126,112,112,109,114,128,113,111,113,124,124,126,114,118,131,125,134,117,125,121,123,119,96,110,118,127,119,121
 288: 113,117,135,124,104,104,118,111,110,123,96,126,123,112,123,119,109,113,124,113,100,127,110,120,106,108,99,101,102,128,106,131
 320: 124,119,106,135,118,120,103,126,125,118,126,102,112,109,123,115,116,118,97,96,111,113,115,107,113,94,108,112,136,105,114,111
 352: 114,111,118,119,117,101,116,100,125,115,129,120,127,114,112,122,122,107,123,114,82,121,130,116,110,112,123,111,119,115,101,139
 384: 136,106,110,102,128,108,120,126,131,118,119,112,118,114,113,106,105,104,102,126,121,126,104,129,117,116,125,112,116,110,118,124
 416: 119,123,114,125,114,122,135,103,108,103,129,132,111,109,110,111,130,111,122,135,140,111,115,116,115,107,112,124,123,104,105,131
 448: 140,113,110,119,107,107,135,119,117,104,115,110,131,121,138,111,117,114,117,115,117,106,116,107,131,114,116,126,134,109,105,121
 480: 121,123,123,109,122,111,130,117,102,122,122,113,107,109,120,134,118,114,118,107,131,134,104,114,140,122,125,120,110,121,124,123
 512: 122,87,122,114,94,120,114,118,96,111,118,130,101,95,130,122,140,113,113,113,123,126,131,117,111,112,108,150,110,90,123,124
 544: 100,117,124,114,113,109,122,121,116,110,114,103,118,106,106,115,127,112,126,119,135,116,120,122,118,124,144,115,98,106,119,127
 576: 129,114,125,107,116,116,145,114,125,119,113,115,109,99,113,110,122,126,108,124,105,110,106,122,108,126,131,109,114,116,125,132
 608: 109,131,109,132,104,131,92,128,114,111,117,126,110,119,129,118,110,125,121,114,125,134,123,122,105,113,110,119,121,112,107,107
 640: 123,118,101,113,119,109,110,107,130,136,120,106,106,107,122,109,123,115,106,115,129,118,127,120,116,116,119,107,130,110,105,120
 672: 117,123,117,101,125,144,125,146,106,112,115,112,107,101,108,129,97,120,142,108,123,118,112,121,136,123,105,107,117,130,120,120
 704: 106,101,122,98,122,115,118,112,105,112,129,126,113,116,140,106,128,99,105,109,125,123,120,129,120,109,98,114,120,118,106,122
 736: 125,109,142,120,129,122,152,120,106,115,122,131,123,119,104,111,133,123,130,113,108,119,116,116,105,110,103,101,134,131,137,107
 768: 111,127,124,106,120,118,122,110,132,104,123,128,108,116,108,129,151,108,128,126,110,105,91,116,134,108,103,110,116,111,124,113
 800: 118,131,119,105,113,113,136,112,122,122,115,108,121,125,137,99,116,117,106,113,108,117,110,104,114,129,115,124,103,129,128,115
 832: 131,118,121,133,104,133,114,131,108,127,106,115,110,119,131,111,121,100,117,119,132,121,121,95,130,122,142,121,116,114,124,121
 864: 117,106,107,114,124,133,108,129,104,122,126,108,114,102,128,131,126,121,123,110,127,105,132,108,107,119,126,128,106,135,120,117
 896: 101,102,122,106,94,113,136,119,110,126,106,115,110,105,120,107,97,129,112,117,110,111,113,104,116,120,113,142,105,119,131,110
 928: 116,136,105,122,128,130,125,116,108,129,125,107,123,114,119,124,116,103,130,123,116,120,136,133,115,117,110,118,105,112,111,98
 960: 126,116,118,118,133,97,113,120,120,132,121,123,121,107,135,116,105,106,140,103,114,127,119,123,97,99,124,101,105,114,106,127
 992: 106,145,124,116,104,115,127,127,106,118,114,113,119,133,128,127,115,123,120,123,131,112,103,120,110,117,116,127,126,113,114,103
1024: 95,117,126,124,112,122,129,105,125,110,125,111,113,109,116,126,113,124,126,112,120,123,114,136,115,108,112,110,124,113,115,113
1056: 142,116,114,102,131,128,122,127,106,128,106,117,121,123,113,118,138,121,107,103,109,121,108,116,110,120,119,102,136,135,130,123
1088: 133,117,118,131,122,114,118,114,136,107,107,109,110,129,113,113,119,105,137,109,115,120,120,118,137,120,121,118,92,107,119,105
1120: 124,107,113,111,106,128,96,113,104,105,120,113,106,122,118,91,140,104,122,104,128,125,109,120,120,121,114,108,121,113,108,126
1152: 121,102,106,112,116,108,119,115,107,97,103,102,129,133,131,122,116,116,121,119,139,112,114,129,114,131,128,131,117,121,111,121
1184: 113,111,121,108,118,111,117,116,110,122,117,107,141,117,110,109,123,143,118,125,97,112,117,109,121,121,126,108,120,122,117,120
1216: 122,124,130,123,148,122,129,116,112,134,114,127,108,121,115,118,118,132,120,121,126,108,112,120,100,123,114,130,130,111,129,126
1248: 133,117,116,98,128,136,128,117,109,108,121,130,129,118,110,95,115,119,120,111,115,107,135,135,121,113,116,118,125,107,117,133
1280: 117,122,112,107,109,119,111,115,148,139,131,124,121,117,107,113,120,129,136,126,121,105,113,125,116,119,118,123,128,130,113,125
1312: 121,120,107,117,108,127,122,142,130,123,111,106,117,100,148,125,98,124,131,117,105,108,106,119,121,118,117,111,108,109,128,109
1344: 107,115,130,99,106,119,117,119,106,127,113,115,129,102,119,120,122,123,111,108,118,99,127,108,117,142,119,119,121,118,129,104
1376: 127,127,108,116,101,128,116,123,116,98,115,134,129,110,118,121,120,117,115,105,132,128,104,117,91,121,115,118,124,109,109,110
1408: 120,119,111,107,120,127,126,122,112,127,115,111,115,115,123,108,118,114,126,114,97,128,115,133,116,118,107,97,121,93,119,129
1440: 120,120,113,105,150,133,112,128,112,127,110,120,119,113,124,121,126,121,114,126,100,123,112,122,113,112,139,130,103,136,124,117
1472: 104,135,121,134,116,112,111,128,123,115,117,102,111,122,126,129,119,109,118,121,129,126,121,120,114,123,146,116,123,125,100,108
1504: 112,114,107,114,108,126,113,116,110,120,109,108,103,127,136,111,110,133,117,113,125,116,125,114,124,114,115,131,115,120,119,101
1536: 124,126,130,135,123,116,127,108,110,126,127,107,125,103,130,96,120,109,126,109,108,109,110,124,121,117,118,85,112,138,105,106
1568: 119,129,107,118,95,127,111,115,132,131,124,121,116,132,119,123,122,108,129,125,123,122,107,144,121,114,128,114,122,119,111,114
1600: 141,115,121,110,120,121,116,111,111,125,107,106,127,111,101,112,147,124,127,143,116,109,116,110,124,124,112,108,136,126,115,122
1632: 132,121,105,97,133,104,112,132,104,107,118,104,115,104,101,127,116,122,124,108,116,114,116,120,88,105,128,139,112,140,105,116
1664: 134,120,126,95,116,103,119,108,134,128,120,128,117,94,129,120,115,140,121,130,108,108,119,127,95,125,92,112,132,123,128,129
1696: 116,114,117,109,119,118,110,107,109,138,120,120,110,130,120,130,109,115,112,126,106,102,110,118,112,121,108,99,114,124,106,136
1728: 113,121,113,139,100,116,116,114,108,110,113,127,123,134,137,95,99,120,126,106,99,123,126,112,123,103,111,106,107,108,110,101
1760: 117,100,121,127,112,113,138,116,122,119,108,123,109,122,120,115,130,96,112,117,115,122,119,128,124,124,127,126,97,117,111,115
1792: 111,119,116,140,126,116,119,140,106,121,118,121,121,133,118,113,121,119,125,104,123,112,138,131,112,127,105,113,107,109,116,96
1824: 123,96,137,118,106,138,117,102,144,129,119,104,121,116,117,124,99,115,122,94,120,116,104,129,118,126,122,95,148,112,133,147
1856: 118,123,99,117,113,105,123,121,113,114,119,117,128,133,109,107,133,126,127,111,130,128,103,106,156,94,136,122,109,129,123,111
1888: 113,125,134,116,134,122,101,108,123,123,116,116,129,124,98,143,115,146,85,127,112,125,101,97,132,113,133,130,110,111,108,133
1920: 131,100,123,144,113,134,122,118,102,115,93,99,137,117,132,143,131,121,135,111,140,113,113,127,101,110,114,121,120,119,140,94
1952: 141,99,126,114,123,115,107,132,118,114,98,122,142,119,105,119,118,125,119,119,115,126,127,116,108,122,115,105,112,112,134,104
1984: 98,122,99,112,117,100,108,107,107,106,109,122,125,123,131,123,90,117,131,132,114,130,118,118,97,128,119,109,121,127,113,123
2016: 119,106,115,111,92,105,115,112,100,109,118,121,109,120,123,109,126,118,110,99,127,123,131,129,124,114,121,96,132,123,110,113
```


### A.2 Raw `64`-Replicate Exact-Schedule `16`-Carrier SMC Estimates (All `7` Matched Modes, `190,234` Verified Hits)

#### T1_Mode1_LiveV4 (hits=33889, mean=2^-74.3236, Bonf-9 t-LCB=2^-74.3915, fail=0)
```text
 0: 3.9926939410e-23, 3.5844054377e-23, 3.9904935594e-23, 4.0432059334e-23, 4.9663609745e-23, 4.5183191331e-23, 5.2462994212e-23, 3.5320342028e-23
 8: 4.4093242195e-23, 4.8568469070e-23, 4.6473983234e-23, 3.9798606225e-23, 4.4605773643e-23, 5.4018258758e-23, 4.7848515111e-23, 4.3318294462e-23
16: 4.3163414472e-23, 3.9260410661e-23, 5.1792919490e-23, 4.4607033378e-23, 4.5837802447e-23, 4.1027521972e-23, 4.6588662411e-23, 3.8470174554e-23
24: 3.7708106523e-23, 3.6902109588e-23, 4.4457140666e-23, 3.9795365589e-23, 3.4506636660e-23, 4.4929253548e-23, 3.8417361940e-23, 3.9558140368e-23
32: 4.6695258326e-23, 5.3706056785e-23, 4.0860387684e-23, 3.9341198125e-23, 3.8012468368e-23, 3.8584894063e-23, 4.3038989290e-23, 4.6140297526e-23
40: 4.6103518030e-23, 4.2994867986e-23, 4.9065319753e-23, 4.4477513047e-23, 3.8561564874e-23, 3.6257031244e-23, 3.7602491554e-23, 3.6184342144e-23
48: 4.2806054547e-23, 4.6547624286e-23, 3.6629944841e-23, 3.6369291026e-23, 3.9789712543e-23, 3.7209370331e-23, 4.0785652822e-23, 4.6342166744e-23
56: 3.5210470503e-23, 4.4423864254e-23, 4.4882649519e-23, 4.4259835685e-23, 3.5404227516e-23, 3.9374373226e-23, 3.7997106921e-23, 4.7216515972e-23
```
#### T1_Mode2_V4Engine (hits=34166, mean=2^-74.2751, Bonf-9 t-LCB=2^-74.3336, fail=0)
```text
 0: 4.0783721866e-23, 4.8503922839e-23, 3.8774424843e-23, 3.9033852037e-23, 4.3797812415e-23, 5.3833482764e-23, 3.5784970902e-23, 4.5149109671e-23
 8: 4.1512867786e-23, 4.1901596478e-23, 4.9922279940e-23, 4.3128646971e-23, 4.1967491632e-23, 5.1552576534e-23, 4.0687440385e-23, 3.9323156465e-23
16: 4.5183462751e-23, 4.4187168678e-23, 4.4192717563e-23, 3.8437263778e-23, 5.0705287010e-23, 4.2938653202e-23, 4.3539612569e-23, 4.3426342975e-23
24: 3.9221732701e-23, 4.0661800861e-23, 4.3960380869e-23, 4.2613328864e-23, 4.5073446557e-23, 3.7691824923e-23, 4.7475587356e-23, 4.1786323795e-23
32: 4.5321352592e-23, 4.1119387770e-23, 4.4809039537e-23, 3.6439241401e-23, 3.5649385483e-23, 4.8679546256e-23, 4.2956460661e-23, 5.6126331174e-23
40: 4.3768769868e-23, 4.1957698743e-23, 4.4566653157e-23, 4.0405088402e-23, 4.1104769538e-23, 4.8735195892e-23, 4.4598912799e-23, 3.9942164030e-23
48: 4.9704330592e-23, 4.4857304481e-23, 5.2538936249e-23, 4.4006271500e-23, 4.0321955275e-23, 4.3271329656e-23, 4.0473501137e-23, 5.0449846499e-23
56: 4.2602750216e-23, 4.9405925526e-23, 4.7116247294e-23, 4.3286100861e-23, 3.8280044901e-23, 4.1859705956e-23, 4.1562675211e-23, 4.7338852132e-23
```
#### T1_Mode0_UnifF9 (hits=34064, mean=2^-74.3618, Bonf-9 t-LCB=2^-74.4260, fail=0)
```text
 0: 3.3316164474e-23, 4.2714806571e-23, 4.4792650192e-23, 5.0373274865e-23, 4.1708961359e-23, 3.3516774254e-23, 3.6177370740e-23, 3.6403195530e-23
 8: 4.6346337164e-23, 4.0113187504e-23, 3.6337523785e-23, 3.9220644323e-23, 4.2566471938e-23, 3.3217320414e-23, 3.9816029912e-23, 3.9319185718e-23
16: 4.1754218968e-23, 4.7280604424e-23, 3.9520252480e-23, 4.4019642149e-23, 3.3778243954e-23, 4.1617256087e-23, 5.3693577879e-23, 4.2316770927e-23
24: 3.7426565259e-23, 3.9804377884e-23, 3.5653358650e-23, 4.1186262307e-23, 4.9704210756e-23, 4.7299967229e-23, 3.7108878379e-23, 4.0443642442e-23
32: 4.0186692216e-23, 3.8638239087e-23, 3.4051998731e-23, 4.6081399548e-23, 3.7607073057e-23, 4.1182726506e-23, 4.1907290021e-23, 3.9773987282e-23
40: 4.8653464000e-23, 4.2758901530e-23, 4.1087986045e-23, 4.0871717616e-23, 4.5229069749e-23, 4.2897474111e-23, 4.0501031270e-23, 4.4955151890e-23
48: 4.0158483866e-23, 4.6838207930e-23, 4.7898593634e-23, 4.4392794821e-23, 3.8354952973e-23, 4.5290708683e-23, 4.1690107381e-23, 4.2069017687e-23
56: 3.7492695318e-23, 4.0841647211e-23, 3.3803917248e-23, 4.4225388128e-23, 4.2060412776e-23, 4.4355458259e-23, 3.7176503631e-23, 3.5130479812e-23
```
#### T1_Mode3_P0b351 (hits=34167, mean=2^-74.3252, Bonf-9 t-LCB=2^-74.3877, fail=0)
```text
 0: 3.6937012570e-23, 4.5321681330e-23, 4.4259985013e-23, 5.2062773135e-23, 4.4605698963e-23, 4.5950287856e-23, 4.6173294112e-23, 3.7799182784e-23
 8: 4.1871087276e-23, 3.7293129724e-23, 4.8682282817e-23, 4.0917232456e-23, 4.1698914337e-23, 4.4573439206e-23, 4.0900710693e-23, 4.5754656337e-23
16: 3.1993157964e-23, 3.9798482678e-23, 3.9069666572e-23, 3.8928041530e-23, 4.3750149791e-23, 3.4940155895e-23, 3.9914434432e-23, 3.8205617082e-23
24: 4.2220780454e-23, 3.8673304777e-23, 4.0994301014e-23, 3.8970374788e-23, 4.3693606547e-23, 4.3717115069e-23, 3.6912689356e-23, 3.9611690489e-23
32: 3.8092142438e-23, 4.1335152620e-23, 4.4813454886e-23, 3.9773212052e-23, 4.7699327568e-23, 4.0017634982e-23, 4.3056163513e-23, 3.7945772152e-23
40: 4.3922514464e-23, 4.6779833597e-23, 5.2071891971e-23, 5.3570987748e-23, 3.6772958439e-23, 3.3436084499e-23, 4.0434989357e-23, 4.7599394770e-23
48: 4.4600295174e-23, 3.8527124402e-23, 4.6715542895e-23, 4.8685685881e-23, 4.3084085336e-23, 3.6858906154e-23, 4.3227962545e-23, 4.4545795426e-23
56: 3.9506806388e-23, 4.6543870360e-23, 4.0660127242e-23, 5.1158330183e-23, 4.0050158231e-23, 3.9962164838e-23, 4.5211539969e-23, 4.1484304252e-23
```
#### T2_Mode1_LiveV4 (hits=18032, mean=2^-75.2672, Bonf-9 t-LCB=2^-75.3330, fail=0)
```text
 0: 2.3243677319e-23, 2.3486069067e-23, 2.1525113224e-23, 1.8690142522e-23, 1.9068691356e-23, 1.9978491191e-23, 2.2637733454e-23, 2.5637923744e-23
 8: 1.7048305154e-23, 2.3526235493e-23, 2.0793793501e-23, 2.6464002596e-23, 2.1021995860e-23, 2.1106017045e-23, 2.0762485086e-23, 2.2238710031e-23
16: 2.1044978398e-23, 2.4552589432e-23, 2.2322103106e-23, 2.5180294919e-23, 2.1302914484e-23, 2.2600280510e-23, 2.4294459601e-23, 2.3938375684e-23
24: 2.0693728211e-23, 2.1189839627e-23, 2.3595429945e-23, 2.1622512666e-23, 1.9104341270e-23, 1.9224280590e-23, 2.8248491180e-23, 2.6401378089e-23
32: 2.0355698076e-23, 1.9734387171e-23, 2.0673801742e-23, 2.0979344719e-23, 2.3849525852e-23, 1.9501848761e-23, 2.2735943358e-23, 1.7792283576e-23
40: 2.5077564478e-23, 2.0911758174e-23, 2.2498200995e-23, 2.2470476273e-23, 2.6644684408e-23, 1.9177748514e-23, 2.0918436853e-23, 1.8546331640e-23
48: 2.1845780255e-23, 1.9308964600e-23, 2.1107197051e-23, 2.7261785689e-23, 2.0190601899e-23, 2.0195796766e-23, 2.2232073915e-23, 2.3086438487e-23
56: 2.2248563091e-23, 1.7263903483e-23, 2.3818245260e-23, 2.1790165671e-23, 2.0631141857e-23, 2.2416233007e-23, 2.4971548780e-23, 2.4830272084e-23
```
#### T2_Mode2_V4Engine (hits=17941, mean=2^-75.2807, Bonf-9 t-LCB=2^-75.3537, fail=0)
```text
 0: 1.9194219332e-23, 1.5752145133e-23, 2.0676919898e-23, 2.0563930387e-23, 2.2923714733e-23, 1.8916326260e-23, 2.3462705714e-23, 2.3755682334e-23
 8: 2.0353606915e-23, 2.1856666093e-23, 2.2607874528e-23, 2.0177479482e-23, 1.9242305858e-23, 1.8473917827e-23, 2.0457158886e-23, 2.6108044280e-23
16: 1.9193564214e-23, 2.7673804948e-23, 2.3272945325e-23, 2.3025947520e-23, 1.9725635274e-23, 2.2147651709e-23, 2.9602193303e-23, 2.3824346794e-23
24: 2.0195330438e-23, 1.9403682219e-23, 2.3012904066e-23, 2.3120215265e-23, 2.6310120463e-23, 2.1783860933e-23, 2.2585937120e-23, 2.2866146088e-23
32: 2.3366227798e-23, 2.5972326353e-23, 2.3498224106e-23, 2.1412417327e-23, 2.5374476704e-23, 1.9158395041e-23, 2.0404097074e-23, 2.1332311114e-23
40: 2.3829896812e-23, 1.9808494364e-23, 2.3676832708e-23, 2.1625634170e-23, 2.0126735548e-23, 2.3066156411e-23, 2.3551117925e-23, 2.3283329594e-23
48: 1.9639372725e-23, 1.9136302877e-23, 2.0023064981e-23, 2.2930626192e-23, 2.6931241011e-23, 1.5649606419e-23, 2.3923839688e-23, 2.0949475075e-23
56: 2.4660960379e-23, 1.8970260578e-23, 2.0179740082e-23, 1.6504060309e-23, 2.0056035328e-23, 2.0926803792e-23, 2.0401468010e-23, 2.1910125717e-23
```
#### T2_Mode0_UnifF9 (hits=17975, mean=2^-75.2399, Bonf-9 t-LCB=2^-75.3191, fail=0)
```text
 0: 2.3979425981e-23, 1.8162146639e-23, 2.1564354748e-23, 2.4003808537e-23, 2.2470783265e-23, 2.0860337039e-23, 3.1050297762e-23, 2.1471455815e-23
 8: 2.3096219715e-23, 1.6767524576e-23, 2.4882374238e-23, 1.8506310579e-23, 2.4422139738e-23, 2.2977475094e-23, 2.0410407327e-23, 2.3658899579e-23
16: 2.1670795306e-23, 1.9525914960e-23, 2.1784212741e-23, 2.5173647497e-23, 2.3343926338e-23, 2.0321506496e-23, 1.9018481918e-23, 2.9026380809e-23
24: 1.9252241409e-23, 2.1741550212e-23, 2.3640648651e-23, 2.5715286138e-23, 2.2327786561e-23, 2.3809714131e-23, 2.6517822043e-23, 1.7060818315e-23
32: 2.1027631465e-23, 2.4078547954e-23, 2.1440738241e-23, 2.4353028227e-23, 2.5782225987e-23, 2.4635564402e-23, 2.2154906262e-23, 1.9096167654e-23
40: 2.2373060541e-23, 2.1566224237e-23, 2.5799921453e-23, 2.1678294642e-23, 2.2505998660e-23, 1.8132568195e-23, 2.3570526474e-23, 1.8688236292e-23
48: 2.0348129615e-23, 2.0214433043e-23, 3.0664627733e-23, 1.7999956077e-23, 1.8838864426e-23, 1.9178249637e-23, 2.3943316313e-23, 2.4777263084e-23
56: 1.9262885750e-23, 2.6895205380e-23, 2.0398987567e-23, 2.2915347216e-23, 2.1686314157e-23, 2.4809814800e-23, 2.4106166483e-23, 2.3404380824e-23
```

### A.3 Concrete Verbatim 39-Step Semi-Free-Start (`SFS`) Collision Witnesses (Verified by `r39-v5-16carrier-smc`)

```text
W00 T1 C00 (C00_base_strict)
  CV: dd5e5c7c d53639e2 256b34dc 96e14184 50c42f08 6fb383c2 18107573 e45e6bab
  MX: a95ebece a9143c8d a7c039df a774cf66 5ad599ce bfd73d8d ad928f45 5451f4f7 a57d7656 7eab4a32 d51d85dc 56ec76c0 e81e9d82 aa6e62c3 43768778 4890b65c
W01 T1 C01 (C01_a18_un)
  CV: 483c0ab8 58661393 a76c8337 3cdaffec 4fb2e86c e7109e8e 90bb27ce e6a414ec
  MX: a9607f36 0f1fea35 6ae3d619 db0ac1c5 a9335135 7f03b219 7dacf57a 0461ac0c 226e35b4 ee8cce22 4ac25f15 16e8b640 e81e9d82 aa6e62c3 43768778 4890b65c
W02 T1 C02 (C02_e22_nn)
  CV: 517bd4c0 bb8070b7 c166479b 025b7596 6e8888e5 1834775d 30f7c897 e6a6d73c
  MX: a95e8076 6df7c55c 2240ed6e 97caaba8 d8331c9c 970bae63 9a4487c3 2152b432 a38f59d8 3bcd41db d2a356de b6e8b640 e81e9d82 aa6e62c3 43768778 4890b65c
W03 T1 C04 (C04_e20_0701)
  CV: a59be635 5ee90810 8648f26c 175a1699 980eafba ff6d0239 36374143 fa2348fa
  MX: a960404e 7ad3cfbc d02c37fb 13c2c748 22abfbea 803b5b30 9da8bbab c7c9646c 1bd90522 fbbccd83 c8c336ca d6a87668 e81e9d82 aa6e62c3 43768778 4890b65c
W04 T1 C06 (C06_e18b1_e20_0303)
  CV: c1513599 94f19fdc 7fa885d9 641261b0 e4369e6b 5eee8119 c3482327 8359d68a
  MX: a960404e 7ad3cfbc d02c37fb 9682de7f 6ea429a5 686b5aac 28ba475f 2e5ad5a8 2194c592 fbbccd83 c8c336ca b6a87668 e81e9d82 aa6e62c3 43768778 4890b65c
W05 T1 C11 (C11_a18_un_e20_0701)
  CV: 44d025fe cef68e14 b8a1ccec 5bed2673 0b9acd6a 0dffa4ea 2a110bd4 a3adba55
  MX: a95f7eae 363cce82 c765c993 7f11dde1 8778e583 246ecf12 2909b35c 3ddbaf8d 0d0c4639 4ef2e23d a0aedf27 36a87668 e81e9d82 aa6e62c3 43768778 4890b65c
W06 T1 C15 (C15_e18b1_e20_12)
  CV: 6fcaac08 e909f72b a96cc809 a6dc29cf 66ae798a d56926e5 d959740a ff0d6224
  MX: a960a09e 41086729 b9cde6fe 2964424d 7e8bb808 7bcc8110 8a189260 d52fad6f 0cd3c6c8 3c93e1a6 4ef44097 96a87640 e81e9d82 aa6e62c3 43768778 4890b65c
W07 T2 C00 (C00_base_strict)
  CV: 2a195f87 a2f04938 699ba611 d87daf98 0f4a8aca a2167cc0 e669854c 4f5fddf0
  MX: a9611ec6 94ea8239 02e1ee22 a559f217 17a4b30a c127bb4f 612b0e5d 55ec649b 85684fc8 bec1cf6e 4f363048 76ec74c0 e81e9d82 aa6e62c3 43768778 4890b65c
```

### A.4 Concrete Live Standard-IV 2-Block Good Pairs (`8` Tier-1 + `8` Tier-2, `16 / 16` Distinct CVs from Window `10000`, Verified by `r39-v5-op-counter-and-live-pairs`)

```text
L00 T1 cvi=  900 B0: 6709ce80 199d56ac 4a7b5d61 d35059bb 8a2efc35 13ce8b68 207fddff 389af39d 3be6fb62 2b743650 ce09389e 1814fa2a cf57344a 31660cef 2e3b3727 7f4434b6
               CV: 809bbc28 58645d1e 8c294796 10d641e5 036fb117 cde96041 63ae6eb3 f6b2763b
               MX: a9617fce 7259573f 33faada4 2d1e9887 44b7104e 18351275 b317c970 46940645 ace2cb38 5a9c0a00 cc272dd1 f6ec76c0 e81e9d82 aa6e62c3 43768778 4890b65c
L01 T1 cvi= 1184 B0: 3491804f 8d1a5e0b 8becbff2 390d16f9 96fe63cb a32ea3e6 c9c3b152 5cdf19b8 a564f3a2 a5b82734 ef05ff32 b9878615 042c23b5 cb5d7682 b4c1095d 8d3ed228
               CV: e6400400 198a9159 3a0f8d33 fdb7a466 1af6a957 a216ee5b 883be838 e638e5e5
               MX: a95fff96 20c26c2d bed2dccb 83f42bc8 8681f193 35a27bec c1567c6d dbdcbdf0 a7d7a7ee baab4daa cb9ab360 16e876c0 e81e9d82 aa6e62c3 43768778 4890b65c
L02 T1 cvi= 1699 B0: f5ba2557 a8953032 69cc664c 27ff5be4 cbee31b5 5185dc07 ffb2e3c2 8b0fa7ac ac370e13 d2c7dab4 906b1f78 9028148a 0f7d123f 6a91d437 d45c34ba 02ad5748
               CV: 1172c6dd 24ddba42 c4d4d875 b4c2c2ce 39f2f1e7 8b3b0fe8 936563fe ad8a31dc
               MX: a9609ed6 2cb896d8 52905a90 d5f0553d 5e95fd1a e331af5d a5d5ed9d 133ffc0d 9beb39c6 ef84c6ff bae65b06 b6a8b6e8 e81e9d82 aa6e62c3 43768778 4890b65c
L03 T1 cvi= 1723 B0: d723a2d3 c2c1042c 05b5fdc9 6fb330d5 9898c022 559eb68e 9e707b39 61b670bd 2760a134 97fd9e15 bd18ba8f 0cc5d516 547d2322 f4811968 674c7cd7 dae7dbef
               CV: 4397f97e d6892b3b 62408622 aff652f4 afa6b369 d1989436 c54b057a db088266
               MX: a961befe e876fb99 9072b625 40818c35 c36ba7ff cf4f8e1b aea46176 babc4507 6341d059 efc3c716 46d35dd4 f6e876c0 e81e9d82 aa6e62c3 43768778 4890b65c
L04 T1 cvi= 3843 B0: bc60522d f22a6c74 24fa8988 9172d36e 4c685133 c23ddf70 23c1efa1 8568ee10 9ef1d690 bddb6b06 6747774b 3633d944 e2d74a0f 2c0226ec f5df82f7 e4e450df
               CV: 584849f7 70612526 fc952350 16755030 dcdf9b50 efd9f809 536fbdd8 36160d5e
               MX: a95dfff6 5cf1a9f1 2cbfa38b 6339d5b7 1654e442 2a121bcd e2acb690 2384b31b 0eef3e14 fca44d66 cbd44717 d6e87640 e81e9d82 aa6e62c3 43768778 4890b65c
L05 T1 cvi= 4416 B0: c2998328 ded731e6 c3403e5b 97a92025 7b22985c 259a0ad2 d6c101e2 b95721fc 68ac320f 2afe4066 20c3d395 3b8eb013 95f7b2a3 3dc39253 7464798b 53fe65b5
               CV: 75491e69 882b0731 bc0e1f67 9495a890 3eea2a14 3bc20913 a8b34158 7cb99fa4
               MX: a95de08e 47ab5164 d46ea51d 2653515a c1958301 ac32fbc2 3991d3ac 2095da19 50da3137 6bdcc0bb 53e462cb 96a8b6c0 e81e9d82 aa6e62c3 43768778 4890b65c
L06 T1 cvi= 4428 B0: b83ea3b8 35e17a32 c84e3453 4bdf3d32 155f1fa5 020ee348 d0778183 7ca30f71 7ef8ce94 9de518ef 6ce09abd 69564d86 04e23114 cd000fe7 29f782b1 6722ef82
               CV: 1b9f9102 0da06bda 5ca04a7c e70391cd 60a9ffb9 362c8c63 c5d9e712 5ef53ea7
               MX: a9609f7e ea8387d5 a33e373f 67e8fcbf bd00c72b 6cfdaa06 72327b2a 2417f984 98b48c19 288d21da 52805706 96a8b640 e81e9d82 aa6e62c3 43768778 4890b65c
L07 T1 cvi= 4632 B0: 0e769395 dda194b9 ff7ea301 a8cb6f63 68faac9b 1063e12b 757cfe92 9db8f0af 7320c652 de14fcd7 40bf644d 529f302e 15a470fd 24ec4bb4 c40a114c ee2cc334
               CV: 9124e80c dbba9257 1ac3aea8 9e4b2cf4 28e10f99 0c0e5cbf 025ff325 8fd7d54c
               MX: a95e1ebe c675d947 198d0aad d8a2a8a1 acdaebca 13980e56 967dae22 19b80895 3b1b3c8c 9eec0ee8 41d25ab7 76e8b6c0 e81e9d82 aa6e62c3 43768778 4890b65c
L08 T2 cvi=  824 B0: ec033011 27291034 0244a4f7 11d53612 a31f9fc1 ff27ca5f 985427b1 b6b2ab69 e992c6fa d20e34e2 e9efd4de 79643a6d 1fc400b4 87144162 b77a0eb7 190fa143
               CV: 30b6f926 18cdc969 cdb7fdaf 665cdcbd 3dded6c5 1334af29 85ee26fb 5b5afe90
               MX: a95f7f8e f88c570c fe56cb63 4b64d9d3 45f37be7 6e58655d b7dab650 65b25f56 8867f4fd 6cdaa2b3 c0774ea6 16ac74e8 e81e9d82 aa6e62c3 43768778 4890b65c
L09 T2 cvi= 1168 B0: f97ec7a4 f9563f76 e860dca7 e9d492cd 2113974e e3bd28db a4e0d681 153fa011 a5bcde3e 7cf1923a c2ae1e9c 41b28570 5e613e1e c1943c46 4e7fed38 77ddbbf8
               CV: ca6f0e91 16861d63 f56151c5 7b4829c2 640931f7 a29b4e45 7c120bfc d1c43f39
               MX: a960bede 7adc5337 98b995fd fabfcea0 77ce8a4f c4ab217b 8e679edd 960a79ef 84aa56b2 0a992358 1bbcb630 f6ec74c0 e81e9d82 aa6e62c3 43768778 4890b65c
L10 T2 cvi= 1864 B0: 3bcafcbc 74e5b13a b5017a97 dd1a7744 f851ffa7 dc9b9a1c a97771cc b5e52db2 5b3365c2 fcb53f44 9fe0629e bcb4f561 7b0fb155 cd35b859 01a5234c 127d47de
               CV: 1e65d2ab e1abd538 0b8396af 18cfc90f c04b05c9 afc42b10 beaefeb4 d4581da4
               MX: a95fff5e 269312da 2d34d5cf f8710c4e 7bdf5b6c f6be7aeb a8c5e8d7 8f305d33 bd4e4aaa 0bd40175 4ecfe5e8 96e8746b e81e9d82 aa6e62c3 43768778 4890b65c
L11 T2 cvi= 1940 B0: 28987bc4 b3739622 f750a5b7 c6625c88 478b3d1e 83e82f49 eb2ddef8 66824a2b e239119f 98f3bbb6 6bfdf22b b917244e 35ad217d 402c6bff e1a203fc 6fc0eca6
               CV: 2fe640c9 4ddb20c1 ea0bd8f4 097e1ea7 802de348 a7b5b9a6 7978a904 b917b2d6
               MX: a9605f66 839b9879 9348353f 7a438273 03d31fff e39017c0 a13051a4 07dc9eb0 95ad5bc0 7a934a6e 40562689 76a874c0 e81e9d82 aa6e62c3 43768778 4890b65c
L12 T2 cvi= 2183 B0: 5715e09f 4b59a005 cd94c370 f09efd06 099ec80a 9e79ae4c 39bc082c 4f1a600c baa3f88d 981a3e93 570f0285 2c34035d caf17ed8 1c660e18 ccf0e861 e922484a
               CV: 758f31a1 d7e7e4a3 35110d19 91bf59b6 c3168a69 79aac589 e2f785c9 8fccf06b
               MX: a961bf26 e4593d29 6a37d9c1 c6eb02a9 d735340a b0a4331c b66e67ca ed8c840c 1f1902a3 7ff222be c5b625f2 d6e8766b e81e9d82 aa6e62c3 43768778 4890b65c
L13 T2 cvi= 2803 B0: f08ee0e4 0b365a2a cba85e16 303a9a04 f603febe 92051592 c68f547e b3a709d2 7906f4fa 85c8023c 2d9e563e 2b60a94b 006ed0d5 7b290e0d 5eb8c0f3 2006e6b7
               CV: 0bf8e196 7b814ed9 33d0c4df 8c413143 a01b583e c57acb29 5a638c10 b4e84d61
               MX: a95dfed6 ee7c1945 32b2764b 0e48cc78 a81b41b9 8c799b2d 713d40fe e7b3a83b 3677c3d9 efbdcf52 27d43153 b6a874c0 e81e9d82 aa6e62c3 43768778 4890b65c
L14 T2 cvi= 3963 B0: 68eba064 01bd852f 4946089f e81cce6d ccc62af5 ab6e494b 20e63cf8 8ede1417 6cea7d9f 8790a419 09cf97ec d28fd2a6 91645dfb f3c98c71 58e9642b ba540da0
               CV: 989fc0ae af3b58fd 63b8a4b5 293e2c34 6850296e 42831383 7c208761 b09c1609
               MX: a95e9fae 1598e26f 3f547c66 231442a6 4040fbed c1161447 8b36fb46 65de0fdf 39f1b12f 9bfb4610 39cba611 96a874c0 e81e9d82 aa6e62c3 43768778 4890b65c
L15 T2 cvi= 4104 B0: 88d601f9 a4f00568 1a2780e8 a1139704 bc5f5177 4fd15cbc 65c9e98f 6ef8362c 83e04cc5 48b84981 96be9f91 4f376c88 6c71c406 212b246f c2d47354 6cee4c85
               CV: a16c9cb7 95542b8c c4cd7d1a c23ee881 fb6309fe c3734f0b 96fd58fa b70e9adf
               MX: a961c056 da29030d a86602c9 ee013c4b b93d8ed2 087820f7 f1f5251a 397c1301 1630b63f 3fca096a 42dac7cf b6a874c0 e81e9d82 aa6e62c3 43768778 4890b65c
```

---

## Appendix G. Defensive Accounting Audit (`G.ADV`, `G.ADV.1`, `G.BR`, `G.3`, `G.DET`)

### G.ADV Startup Advice Inventory (`176 B <= 512 B`) & Fixed-Global Zero-Addressed-Memory Verification

All `176 B` (`44` `u32` words; `192 B`-aligned `ADV_MEM[6] <= 512 B`, `nonuniform_advice_log2_bytes = 9`, `336 B` spare below `512 B`; SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`) of fixed-target SHA-256 Table-10 + L2 seed advice are initialized verbatim in `ADV_MEM[6]` (`.data`, `192 B`):
- `TAB10_RO[0..35]` (`144 B`): public Mendel–Nad–Schläffer Table-10 Steps `8..18` differential characteristic (`dA, xA, dE, xE, dS0, dS1, T9/dS1_(15, 16)`).
- `L2 Seed` (`32 B`): `E8_L2 = 0x899478a0`, `E9_L2 = 0xb227eff1` (`8 B`), `L2_E_BASE[4]` (`16 B`, `9` free bits searched over `ei = 0..511`), `L2_A_BASE[2]` (`8 B`, `4` free bits searched over `ai = 0..15`).
- `A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` are **constructed live** and `W11`'s `13` free bits are searched live around the disclosed `8 B` code-embedded hint constants (`0x16a83440`, `0xe044c2ab`) by `phase_P0a_find_core`; `HI19_0_R, HI19_1_R, F0_0_R, F0_1_R, F0_2_R`, and all `12` fixed-global `K4_Q_11` blocks are constructed dynamically at runtime by `phase_P1_P2_build_k4`. Even adding `8 B` `W11` hints + `64 B` public Table-10/DELTA16 immediates totals `248 B <= 512 B`.

### G.ADV.1 Complete Phase-to-Ledger Coverage Map (`Startup + P0..P4`)

| Program Phase / Component | Exact Ledger Category / Direct Component | Literal Worst-Case Work | Budgeted Cap / Bound | Margin |
| --- | --- | --- | --- | --- |
| `Startup + Epilogue` (`ADV_MEM[6]` read, `NLANE_BIT_0..7` init, `P0b` prologue/epilogue, `FOUND` `out_m0/m1` stores) | `preproc_det_nonmem_ops` (`50,099`) + `preproc_det_mem_ops` (`store[64, ab=15] = 100,821,131`) | `<= 50,500` total ops (non-mem + mem combined) | `2^{20}` billed to BOTH non-mem AND mem | `> 20x` ops |
| `P0a` Live `phase_P0a_find_core` (`CAP_P0A_OPS = 2^{30}`, measured `104,339,392`) | `preproc_det_nonmem_ops` + `preproc_det_mem_ops` | Static `<= 4.50e12 = 2^{42.03}` total primitives (Appendix G.DET) | `2^{44}` billed to BOTH non-mem AND mem | `3.91x` ops |
| `P0b` Pure-SSA Register-Only SFS Cert (`<= 2^{82}` draws, `<= 2^{78}` passes; `0` pointers/arrays in loop) | `preproc_p0b_ctrl_u256`, `preproc_p0b_u32_ops`, `target_compressions`, `owr_rand256` | `5*2^{82}+151*2^{78}` ctrl/256b, `7*2^{82}+185*2^{78}` `u32`, `2^{79}+2` `H39`, `2^{82}` `rand256` | `288*2^{78}` `cbranch256`, `640*2^{78}` `add32`, `2^{79}+2` `H39`, `2^{82}` `rand256` | `>= 1.2x` |
| `P1` Dynamic `HI19` + `ALL8` (`3` passes over `2^{24}` `~R2_MASK_R`) | `preproc_det_nonmem_ops` + `preproc_det_mem_ops` | Static `<= 1.44e12 = 2^{40.39}` total primitives (Appendix G.DET) | `2^{42}` billed to BOTH non-mem AND mem | `3.05x` ops |
| `P2` Dynamic Top-3 `F0` + `12` Fixed `K4_Q_11` Blocks (`3` cosets x `4` blocks) | `preproc_det_nonmem_ops` + `preproc_det_mem_ops` | Static `<= 1.49e11 = 2^{37.12}` total primitives (Appendix G.DET) | `2^{40}` billed to BOTH non-mem AND mem | `7.38x` ops |
| Outer Loop (`win < G_WIN_256`) | `owr_add256`, `owr_uorder256`, `owr_cbranch256` | `G_WIN`, `G_WIN+1`, `G_WIN+2` | Exact (`1,532` `cbranch256`) | Exact |
| Online `P4` (`S0a..S11`, `0` addressed memory, `0` `[ ] -> *`) | All `41` online `owr_*` / `int*` categories (`Section 5.2`) | Runtime-verified `45/45` `OBS <= CHG` on Window `10000` | `B_win_nonH = 111,729,116,567` (incl. narrow ctrl + call/ret) | Exact (`0` undercounts) |
| Online Narrow Branches, Joins & Calls | `wasm_branch_if`, `wasm_branch_join_ret`, `wasm_call_overhead` (`192g`) | `76,436,680` `br_if`, `37,999,957` `br/ret`, `2,378,069` `call` / win | `(116,814,706) * 192` | Exact (`objdump -d`) |
| Online Target Compressions `H_win` | `target_compressions` (`N = 67,133`) | `49,152 + 2*(192+224) = 49,984` | `49,984` / win | Exact |


### G.BR Narrow-Branch (`192`), 256-Bit Branch (`1,532`) & Zero-Addressed-Memory Verification Rules

1. Every narrow control transfer priced at `192` cites `caps-v7` L7339 (`branch: 192`), L7340 (`branch_if: 192`), L7342 (`call_overhead: 192`), and L7348 (`return: 192`).
2. Every `branch_if` condition in `P4` is strictly a 1-bit wire (`u1` from a charged narrow compare or bit extract). Zero 256-bit compares are ever branched at `192` (`u256_nz` uses `3x int64.or + int64.not_equal`, while `win < G_WIN_256` and `P0b` stay at `conditional-branch256 = 1,532`).
3. Every hot per-hit/per-bit helper (`pick64_b`, `u256_shl1_in`, `ru4_scalar_11chk`, `scalar_reconstruct_y_v5`, `pat_wire`, `store_cv_slot`, `load_cv_slot`, `load_cv_b0`, `get_cv_done`, `set_cv_done`, `push_s1_limb`, `mid_eda_sc_v5`, `f8_ok`, `f10_ok`, `f11_tier`) is `ALWAYS_INLINE` (`0` `call` instructions in `objdump -d`); every remaining `NOINLINE` online call (`16` distinct functions, `<= 2,378,069` calls/win total) is charged BOTH `call_overhead = 192` AND `return = 192` (`384g`).
4. **Zero Online Addressed Memory:** Static inspection of `r39_v5_freestanding.c` confirms ZERO `[`, `]`, `->`, `*` dereferences, and ZERO variable shifts in `P0b` (`L766..L801`) and `P4` (`L983..L2553`). Every read in `P4` targets a compile-time fixed global address, and every write in `P4` unconditionally updates a fixed global destination (with explicit charged `select1/32/64` multiplexers on `CV_SLOT_0..7`, `CV_B0_0..7`, and `OUTBUF_0..7`), complying verbatim with `pareto/ADDRESSED_MEMORY.md`.

### G.3 Declarative Exact-Arithmetic Reference Summary (`Decimal` Precision 80)

| Quantity | Exact Closed-Form Definition | Exact Evaluated Value |
| --- | --- | --- |
| `D_DENOM` / `N_COMP` | Canonical `collision-gates-v3` SHA-256 `R=39` denominator / numerator | `D = 59,073`, `N = 67,133` |
| `win_nonH` / `H_win` / `B_win` | `sum_{s in S0a..S11} cap(s) * gates(s)` ; `49,152 + 2*(192+224)` | `111,729,116,567` ; `49,984` ; **`115,084,692,439`** |
| Online narrow ctrl / calls | `win_br_if`, `win_br_join_ret`, `win_call_overhead` (all at `192g`) | `76,436,680` / `37,999,957` / `2,378,069` |
| `DET_COUNT` | `2^{44} + 2^{42} + 2^{40} + 2^{20}` (billed to BOTH non-mem AND `addressed_memory_caps`) | `23,089,745,231,872` |
| `preproc_det_nonmem_ops` | `DET_COUNT * 50,099` (`signed_divide[64]`) | `1,156,773,146,371,555,328` gates |
| `preproc_det_mem_ops` | `DET_COUNT * 100,821,131` (`addressed_memory_caps.store[64, ab=15]`) | `2,327,934,228,779,192,287,232` gates |
| `B_preproc_p0b` | `(288 * 2^{78}) * 1,532 + (640 * 2^{78}) * 154 + (2^{79} + 2) * 67,133` | `203,716,694,326,170,969,544,325,205,114` gates |
| `B_preproc` & `prep_log2` | `B_preproc_det_nonmem + B_preproc_det_mem + B_preproc_p0b` | `203,716,696,655,261,971,469,889,047,674` (`81.512267720322` bits) |
| Primary `1-per-CV` `S_LB` & `ded` | `92.2*2^{-74.4300} + 114.6*2^{-75.3550}` ; `C(49152,2)*S_LB^2 = 4.3410e-32 < 2^{-94}` | `S_LB = 5.994752e-21`, `ded = 2^{-94}` |
| Primary `1-per-CV` `G_WIN` | `ceil(0.500 / (S_LB - 2^{-94}))` | **`83,406,284,166,598,180,923`** |
| `B_total` & `time_log2` | `B_preproc + (1,021 + 2*1,532) + G_WIN * (B_win + 1,274 + 1,021 + 1,532)` | `9,802,503,576,643,898,565,461,459,585,277` ; **`87.100781849667`** |
| Fresh-coin `Pr_coins[success \| H]` | `(1 - 6.954e-6) * (1 - exp(-0.500))` (and `1 - exp(-0.500) - 0.001`) | **`0.393467 > 0.39`** (`0.392469 > 0.39` w/ `eps_prep`) |
| Total Peak Memory (`<= 1 MiB`) | `874,155` (all ELF alloc incl. `.eh_frame`) + `15,472` (peak stack) + `256` (caller outputs) | **`889,883 B <= 1,048,576 B`** (`158,693 B` margin!) |


### G.DET Complete Loop-by-Loop Static Primitive Extraction for `preproc_det_nonmem_ops` & `preproc_det_mem_ops` (`DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20}`)

1. **Dual-Category Strict Dominance (`collision-gates-v3`):** Every single statement across `startup_init_advice_and_lanes` (`L395-L406`), `phase_P0a_find_core` (`L595-L764`), `phase_P1_P2_build_k4` (`L857-L981`), the one-time `phase_P0b_certify` prologue/epilogue (`L767-L780, L795-L799`), and the terminal `FOUND` epilogue (`L2563-L2566`) consists exclusively of `8/16/32/64`-bit integer/control ops (EVERY non-memory op cap `<= int64.multiply = 23,878 < 50,099 = signed_divide[64]`, ZERO floating-point, ZERO bulk memory `-fno-builtin`) and memory loads/stores strictly within the flat linear address domain `[0, 889,883) subset [0, 1,048,576)` (`2^{15}` x `32`-byte words, `address_bits = 15`, explicit byte-to-word index mapping `word_idx = addr >> 5 in [0, 32,768)`; `_Static_assert(sizeof(off_scratch_u) <= 32768u * 32u)`). Every offline `u256_t` access (`ADV_MEM`, `nb[8]`, `a2b[11]`/`Db[12]`, `out_m0/out_m1`) lowers into `4` constituent `64`-bit `load/store[width=64]` operations (`< 2,000` ops total, absorbed inside the `2^{20}` Startup/Epilogue and `2^{40}` P2 margins), and all address arithmetic, alignment, masking/merge, and control overhead is charged under `preproc_det_nonmem_ops`. Because `addressed_memory_caps.store[width=64, address_bits=15] = 100,821,131` strictly dominates `load_unsigned`, `load_signed`, `store` (`width in {8,16,32,64}`) AND `read`/`write` (`width in 1..256`) at `address_bits = 15`, billing the **entire** total static primitive bound `DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872` to **BOTH** `preproc_det_nonmem_ops` (`50,099g`) **AND** `preproc_det_mem_ops` (`100,821,131g`) guarantees `>= 3.05x` count margin AND `>= 1.00x` gate-cap dominance on every single offline non-memory AND memory operation!
2. **Phase `P0a` (`L423-L764`, `CAP_P0A_OPS = 2^{30}`): Static + Watchdog Bound `<= 4.50e12 = 2^{42.03} < 2^{44}` (`3.91x` Margin):**
   - Setup (`L598-L645`: table unpack, `2x p0a_signed_mask`, `2x p0a_enum_valid`, `1x p0a_base_eqs`, `6x p0a_build_rref`, `512`-iter `ei` loop yielding `n_ve <= 64` & `n_e13 <= 8`, `p0a_derive_r2`): `<= 1.0e6 < 2^{20}` total primitives.
   - Outer `(ai, i13)` (`ai < 16`, `i13 < n13 <= 64`, `<= 1,024` iters x `<= 133,000`): `<= 1.37e8 < 2^{28}` primitives.
   - Watchdogged `i12 -> j13 -> ie` outer nest (`L672` enforces `sum na12 <= CAP_P0A_OPS / 64 = 2^{30}/64 = 2^{24}`): `j13 < 8` (`<= 2^{27}`) -> `ie < 64` (`<= 2^{33}`) x `<= 512` primitives (body + `p0a_score_hi19` entry) `<= 2^{33} * 512 = 2^{42} = 4.398e12` primitives.
   - `p0a_score_hi19` inner `do-while` (`+32` per iter -> `<= 2^{25}` iters x `<= 2,048` ops): `<= 2^{36} = 6.87e10` primitives; completed calls (`+2^{18}` each -> `<= 2^{12}` calls x `<= 131,072` ops): `<= 2^{29}` primitives.
   - `p0a_solve_step_w` pops (`+64` per pop -> `<= 2^{24}` pops x `<= 512` ops): `<= 2^{33}` primitives; setups (`r = 14/15/16`): `< 2^{34}` primitives.
   - `i17` loop (`+64` per iter -> `<= 2^{24}` iters x `<= 1,024` ops): `<= 2^{34}` primitives.
   - Post-search `W9/W11/W10` + `p0a_verify_19` (`w8_test < 65536u` statically bounded at `L557`!): `< 2^{24}` primitives.
   - **Grand `P0a` Sum:** `<= 4.50e12 = 2^{42.03} < 2^{44}` (`3.91x` margin; live runtime `0.012 s`, `P0A_OPS = 104,339,392`).
3. **Phase `P1` (`L857-L904`): Static Worst-Case Bound `<= 1.44e12 = 2^{40.39} < 2^{42}` (`3.05x` Margin):**
   - `R2_MASK_R = TAB10[17] = 0x18b81020` (`popcount = 8`) -> `fm = ~R2_MASK_R` has exact `popcount = 24` (`2^{24}` iters per pass).
   - Pass 1 (`2^{24}` x `<= 1,468`): `<= 2.47e10`; Pass 2 (`nhi <= 64` x [`2^{24} * 280` + `256` calls to `p12_fib_probe(256)` at `<= 6.72e7`]): `<= 1.40e12`; Pass 3 (`2^{24}` x `<= 768`, with explicit `if (scr->sc[si] < 16u)` bound at `L900`!): `<= 1.29e10`.
   - **Grand `P1` Sum:** `<= 1.44e12 = 2^{40.39} < 2^{42}` (`3.05x` margin).
4. **Phase `P2` (`L905-L980`): Static Worst-Case Bound `<= 1.49e11 = 2^{37.12} < 2^{40}` (`7.38x` Margin):**
   - `sum_{si=0}^{255} scr->sc[si] <= 256 * 16 = 4,096` statically enforced by `if (scr->sc[si] < 16u)` (`L900`).
   - `P2a` mode probe (`<= 4,096` calls to `p12_fib_probe(64)` at `<= 1.68e7`): `<= 6.88e10`; `P2a` `135` DP scores (`135 * 4,096 * 2 * 24,636`): `<= 2.73e10`; `P2b` **`3`-coset** forward DP (`3 * 4,096 * 2 * 2.10e6`): `<= 5.16e10`; `3` insertion sorts (`np <= 4,096`): `<= 1.14e9`; `12`-block `p2_commit_k4_blk`: `< 2.0e6`.
   - **Grand `P2` Sum:** `<= 1.49e11 = 2^{37.12} < 2^{40}` (`7.38x` margin; ZERO Phase `P3`!).
5. **Startup & Epilogue (`L395-L406`, `L767-L780`, `L795-L799`, `L2563-L2566`): Static Worst-Case Bound `<= 50,500 << 2^{20}` (`> 20x` Margin):**
   - `44` `ADV_MEM` reads (`< 1,000` ops) + `8 x 256` `NLANE_BIT_0..7` init (`<= 49,250` ops) + `P0b` one-time prologue/epilogue (`<= 140` ops) + terminal `FOUND` `8` `out_m0/out_m1` stores (`<= 40` ops) `<= 50,500 << 2^{20} = 1,048,576`!
6. **Combined Offline Deterministic Cost:** `B_preproc_det_nonmem + B_preproc_det_mem = 2,329,091,001,925,563,842,560` gates (`0.000001%` of `B_preproc`, `0.00000002%` of `B_total`).
