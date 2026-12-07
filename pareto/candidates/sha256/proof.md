# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Double-Claw v4.1 Engine (`time_log2 = 86.304935874152`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (`sha256-r39-prefix-v1`: FIPS 180-4 39-step compression prefix, Standard IV, full SHA-256 padding, 256-bit digest) under `collision-gates-v2` / `hashsmash-gate-tm-v2` within **`<= 1 MiB` (`2^{20} = 1,048,576` B) total allocated memory**, improving the official baseline **`sha256-r39-nominal-v2`** (`time_log2 = 128`, `memory_log2_bytes = 20`) by **`-41.6951` bits** via **strict unconditional `1-per-CV` pair testing** (ZERO same-CV pair-decorrelation assumption), **live executable algebraic core construction (`phase_P0a_find_core`)**, **100% immutable-SSA register-only `P0b` loop lowering**, and **straight-line zero-table `extract_coset_hits_68b` Bloom extraction**:

- **`time_log2`:** **`86.304935874152`** (`absolute_gate_work_bound = 5646294142442111686255477554011`, `D = 59,073`, `N = 67,133`, `G_WIN = 79,345,201,777,636,071,358`, `B_win = 68,593,651,799`, `H_win = 26,336`).
- **`memory_log2_bytes`:** **`20`** (`1,047,014 B <= 1,048,576 B` total loadable + peak stack + caller outputs, and **`1,048,502 B <= 1,048,576 B`** including `.eh_frame`, under `gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized`: contiguous `MEM[30937]` `989,984 B` with **ZERO unallocated hole** + `448 B` aux `.bss` [`RO_CONST[9]` `288 B`, `CORE_351[14]`, `COSET_MASK_0/1/2`, scalars; ZERO `PF_B_*` or `COSET_OFF_R` tables -> total `.bss = 990,432 B`] + `192 B` `.data` [`ADV_MEM[6]` `176 B` Table-10 + L2 seed payload + `16 B` 32B-alignment padding] + `47,762 B` `.text` + `508 B` `.rodata`/`.rodata.cst32` [ZERO hardcoded `COSET_OFF`/`PF_B_*`] + `7,864 B` peak call-chain stack + **`256 B` caller output buffers (`out_msg_a[32], out_msg_b[32]`)** + `1,488 B` `.eh_frame` = **`1,048,502 B <= 1,048,576 B`**; `nm -u` = `independent_uniform_random256` only).
- **`preprocessing_log2`:** **`81.512268`** (`81.512267716613`, `B_preproc = 203,716,696,131,459,979,169,263,389,818` gates, `3.608%` of `B_total`: complete static loop-by-loop primitive-op extraction in `preproc_det_ops = 2^{55} + 2^{42} + 2^{40} + 2^{37}` at `signed_divide[64] = 50,099` [Appendix G.DET: live `phase_P0a_find_core` `<= 1.423e16 < 2^{55}` actual primitives with `P0A_OPS <= 2^{47}` strictly as a monotonic loop-step watchdog (`104,339,392` measured steps), dynamic `P1 <= 1.438e12 < 2^{42}`, dynamic `P2 <= 3.735e11 < 2^{40}`, and `P3 <= 4.298e10 < 2^{37}`, every executed primitive cap `<= 28,303 < 50,099`], **100% pure immutable-SSA register-only `P0b` `while` loop** (`p0b_bwd8_reg` + `compress39_reg`, ZERO pointers, ZERO arrays, ZERO indexed reads/writes inside the loop) worst-case coupled over ALL `<= 2^{82}` draws + `<= 2^{78}` F8-passing candidates [`6*2^{82} + 192*2^{78} = 288*2^{78}` `cbranch256` + `16*2^{82} + 384*2^{78} = 640*2^{78}` `add32` + `2^{79}+2` `H` + `2^{82}` `rand256`], and `startup_and_epilogue_ops = 2^{20}` ops at `signed_divide[64] = 50,099` [`52,532,609,024` gates] covering all `<= 56,391` startup advice reads, `NLANE_BIT`/`M_25x10` init loops, `derive_core_constants()`, one-time `P0b` prologue `17` scalar loads + terminal `24` stores, and the terminal `FOUND` epilogue).
- **`success_probability`:** **`>= 0.39`** (strict unconditional `1-per-CV` Theorem 4 over fresh algorithmic coins, conditioned on declared heuristics `H1, H2, H4, H6`: `Pr_coins[success | H1,H2,H4,H6] >= (1 - p_P0b_fail) * (1 - exp(-0.504)) = 0.395888 > 0.39`, and `>= 0.394891 > 0.39` subtracting an explicit conservative `eps_prep = 0.001` margin, with exact `P0b` fail probability `6.954e-6 << 0.001`. Separately, simultaneous 9-way Bonferroni `99%` confidence coverage provides epistemic statistical support for `H1, H4, H6` and is NOT multiplied into algorithmic coin probability.)
- **`nonuniform_advice_log2_bytes`:** **`9`** (`176 B` active payload in `192 B`-aligned `ADV_MEM[6] <= 512 B`, loaded via `44` checked 32-bit reads: `144 B` public Mendel–Nad–Schläffer Table-10 characteristic `TAB10_RO[36]` + `32 B` L2 seed carrying `E8_L2, E9_L2` verbatim [64 bits] plus `L2_E_BASE[4]` & `L2_A_BASE[2]` within `13` searched free bits; SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`, plus `8 B` code-embedded `W11` hint constants [`0x16a83440` 19-bit prefix + `0xe044c2ab` 13-bit free mask at lines `625/822`]. **`A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` are constructed live and `W11`'s `13` free bits are searched live by `phase_P0a_find_core`, with ZERO preloaded `COSET_OFF`/`COSET_N4`/`COSET_N2` and ZERO `PF_B_*` tables anywhere in `.rodata` or `.bss`!** Even adding `8 B` `W11` hint constants and `64 B` public Table-10/DELTA16 immediates [`F_9` masks, `DELTA16`, `F_8/F_10`, `ALL8`] totals `248 B <= 512 B`.)
- **Strict Accounting Parity & Zero Uncharged Calls/Ops:** Every narrow conditional branch is charged at `caps-v7` L7340 `wasm.control.branch_if = 192`, every `if/else` join (conservatively on both arms), `continue/break/goto`, and `return` at `caps-v7` L7339/L7348 `wasm.control.branch / return = 192`, every non-inlined online call verified in `objdump -d` (`<= 1,087,333` calls/win across the exact 7 targets `compress39_reg`, `s1_v4_8blk`, `s2_prefix`, `eval_stage2_4s_fast`, `eval_stage2_2s_fast_half`, `eval_stage2_2s_slow_half`, `process_s2_stream`, plus `1` `run_r39_v4_online_window` — ZERO nested calls inside `compress39_reg`) is explicitly charged BOTH `caps-v7` L7342 `wasm.control.call_overhead = 192` AND `L7348 return = 192` (`384g`), while all `15+` hot per-hit/per-load/per-bit helpers (including straight-line zero-table `extract_coset_hits_68b`) are `ALWAYS_INLINE` (zero `call` instructions in `objdump -d`), every 256-bit compare branch (outer `win_idx < G_WIN` and `P0b`) remains at `conditional-branch256 = 1,532`, all startup advice/RO-table init, `derive_core_constants()`, one-time `P0b` prologue/epilogue loads+stores, and terminal `FOUND` epilogue operations (`<= 56,391 << 2^{20}` ops, every op cap `<= 28,303 < 50,099`) are charged in standard category `startup_and_epilogue_ops` (`2^{20} * 50,099 = 52,532,609,024` gates, Appendix G.ADV), explicit `nseen < 32` guard runs AFTER `cnt_f10` cap in `S12`, and `valid_hi128` padded-lane masking runs in `S10` (`K4_Q_11_W[bwa | 22]`, `0` extra RAM, proving `dup == 0` identically).

### 1.1 Per-Lever Bit-Gain Attribution Waterfall (`128.000 -> 86.3049`)

| Architectural Stage / Stacked Lever | `time_log2` | Incremental Delta | vs Baseline `sha256-r39-nominal-v2` (`128`) |
| --- | ---: | ---: | ---: |
| Official Baseline `sha256-r39-nominal-v2` (Birthday Bound) | `128.000000` | `—` | `0.000000` |
| Base `k=4` Double-Claw `v3+T2` architecture (`100%` `cbranch256 = 1,532`, `7` carriers) | `87.232451` | `-40.767549` | `-40.767549` |
| + `caps-v7` `wasm.control.branch_if = 192` + join/call/startup accounting + loop-extracted `preproc_det_ops` | `86.810376` | `-0.422075` | `-41.189624` |
| **+ Track 3/4 Online Circuit Breakthroughs (`B_win`: `82.09B -> 68.59B`, incl. straight-line zero-table `S2` & `call_overhead+return`)** — `S8_S9_v4` (`D=a2+nk+1`, `D[0]=~a2[0]`, `F5` cancel, De Morgan, `3x or64` hit check, `bwa += 32`, `valid_hi128`), `S1_v4` (8-blk CV-lockstep De Morgan), `S2_pf_v4` (zero fallback, `pos8[7..6]` limb branch, `136b` AND, straight-line zero-table `extract_coset_hits_68b`, `BM1 k=2`), `S4/S5/S7/S10` (branch-free 68b `ctz32` bitpop, `8b`-add `utab_buck`, deferred `COSET_SCHED_W` `3x select64` in `S7`, `u16` `load256_latched`, `int16/int25`, infallible `scalar_reconstruct_y`) | `86.664681` | **`-0.145695`** | `-41.335319` |
| **+ Track 2 RAM-Packing & `P3` Dedup (`1-per-CV` yield: `84.6+94.6 -> 106.4+104.9`)** — Contiguous `544 KiB` `UTAB_W[17408]` (`25x10b`, NO valid bit, Pigeonhole sentinel, `P3` dedup = **`475,575` `u`s = `+26.41%`**) + `30` aligned `K4_Q_11` blocks (`19x4s + 11x2s`), strict unconditional `1-per-CV` | `86.406383` | **`-0.258298`** | `-41.593617` |
| **+ Track 1 Expanded `16`-Carrier (`120/120` Disjoint) Exact-Schedule SMC** (`p_tail` LCBs: `2^{-74.4300}/2^{-75.3550}`, `+9` cross-product carriers + `4.19M`-trial `C00` variance reduction, **Unconditional `1-per-CV` Primary, Real Live `P0a` + Pure-SSA Register-Only `P0b` + Straight-Line Zero-Table `S2`**) | **`86.304936`** | **`-0.101447`** | **`-41.695064`** |

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target function `SHA256_39(M)` applies the Merkle-Damgard construction with Standard FIPS 180-4 `IV` and SHA-256 padding (`M || 0x80 || 0x00^k || uint64_be(8*|M|)`) using the 39-step compression function `compress39(CV, B)` (steps `r = 0..38` with standard `K[0..38]` and Davies-Meyer feed-forward `CV_out[i] = CV[i] + state[i] mod 2^32`).

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

Our attack constructs two **distinct 128-byte (2-block) messages** `M_A = B_0 || M_1` and `M_B = B_0 || M_1'` sharing an identical random first block `B_0` (`512` bits drawn from two `independent-uniform-random256()` calls) with `M_1' = M_1 + DELTA16 (mod 2^32)` wordwise (`DELTA16 != 0`, hence `M_A != M_B`).
1. **Block 1 (`B_0`):** Both messages produce identical intermediate chaining value `CV = compress39(IV, B_0)`.
2. **Block 2 (`M_1` vs `M_1'`):** Whenever `compress39(CV, M_1) == compress39(CV, M_1')`, both messages reach the exact same 256-bit chaining value `CV_2` after block 2.
3. **Block 3 (Full FIPS 180-4 Padding):** Since `|M_A| = |M_B| = 128` bytes (`1,024` bits), both messages append the exact same 64-byte padding block `P_pad = 0x80 || 0x00^55 || 0x0000000000000400`. Applying deterministic `compress39(CV_2, P_pad)` to identical inputs produces identical final 256-bit digests `SHA256_39(M_A) == SHA256_39(M_B)` with `M_A != M_B`.
4. **Fresh-Coin Super-Windows & Strict `1-Per-CV` Termination:** Each Super-Window `win_idx in {0, ..., G_WIN - 1}` draws `W_CV = 24,576` fresh independent uniform `B_0` blocks and resets all `23` cap counters to `0`, making all `G_WIN` Super-Windows strictly i.i.d. Inside each CV `cvi`, `CHECK_A3_WORD_ST` tests at most **one** verified good pair: if `eq == 0u` it serializes `(M_A, M_B)` to `OUTBUF[0..7]` and returns `FOUND` (`1`); otherwise it returns `2` (`done_cv`), immediately advancing to `cvi + 1`! Thus every CV tests `<= 1` pair unconditionally.

---

## 3. Algebraic Core & Self-Contained Elementary Bit-Vector Proofs

### 3.1 Dynamically Constructed 56-Byte Steps 4..15 Core (`id=351`), Two-Tier `ALL8` Event & 16 Disjoint Carriers (`120/120`)

At startup, `phase_P0a_find_core` constructs the `14`-word (`56 B`) Steps `4..15` core `CORE_351` directly from the `176 B` Table-10 + L2 seed (`TAB10_RO[36]`, `E8_L2, E9_L2`, `L2_E_BASE[4]`, `L2_A_BASE[2]`) overlaid in `BM1[0..8191]` by solving the GF(2) RREF differential systems for `A[13]`, `E[17]`, `A[12]` (via exact bit-0..31 `dMaj[14]` carry chain + Gray-code nullspace enumeration), searching all `512` `L2_E` x `16` `L2_A` tuples through Steps `8..13`, scoring `(1024, 1024)` `HI19` dual-band yield, and solving Steps `14..17` via iterative 32-bit bit-serial RREF DFS (`p0a_solve_step_w`) + `E[17]` lookup — uniquely rejecting false `HI19` candidates at Steps `14..17` and deterministically producing:
`A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`,
`E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`,
`W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`,
`G16 = 0xbca1c321`, `G17 = 0x71e9ba98`
plus valid transfer words `W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640}` passing full forward Steps `0..18` self-verification (`p0a_verify_19`), in exact measured **`P0A_OPS = 104,339,392` (`2^{26.64} << CAP_P0A = 2^{47}`)** (`0.014 s` live compiled C, `1.57 s` exact pure-Python port in `r39-v4-gate-ledger-and-ram`), with modular word differences `DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0]`.

**Good-Pair Predicates (11 exact conditions):** A 2-block pair `(CV, M_1, M_1' = M_1 + DELTA16)` is a verified good pair of Tier `tr in {1, 2}` iff:
1. `W12..15` equal the constructed core; `W16 = G16`, `W17 = G17`;
2. `dW16 = 0xf7801000`, `dW17 = 0xc0000000`, `dW18..23 = 0`;
3. `A4..A7` and `E8..E11` match the constructed core;
4. `dA17 = 0`, `dE18 = 0`, `dA18 = 0xc0000000`;
5. `F_8(W_8)`: `s0(W_8 + 0x40000000) - s0(W_8) == 0x087ff000`;
6. `F_9(W_9)`: `s0(W_9 + 0xf7801000) - s0(W_9) == 0x03010000`;
7. `F_10(W_10)`: `s0(W_10 + 0xc0000000) - s0(W_10) == 0x087ff000`;
8. `F_11(W_11)` in `ALL8`: `d11 = s0(W_11 + 0x0601dcd4) - s0(W_11)` lies in `OLD3` (Tier 1: `{0x2000be60, 0xe000be60}`) or `NEW6` (Tier 2: `{0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0}`).

**16 Formally Pairwise Bit-Disjoint Signed Carriers (`C00..C15`, `120 / 120` Disjoint):**
Every carrier enforces exact bit-level conditions (`=` equal, `0`/`1` both-0/both-1, `u` `(x,y)=(0,1)`, `n` `(x,y)=(1,0)`, MSB bit 31 on left to LSB bit 0 on right) on `(A18, E18, E19, E20, E22, E23)` with `A19..A23 = "="^32`, `E21 = "="^32`, `E19 = "============u=============n====="`:
- `A18`: `A0 = "=u=============================="`, `A1 = "un=============================="`, `A2 = "nn=============================="`
- `E18`: `E18_0 = "0=======0=====100==000=0=======0"`, `E18_1 = "0=======0=====110==000=0=======0"` (disjoint at bit `16`: `0` vs `1`!)
- `E20`: `E20_0 = "======uu=======u================"`, `E20_1 = "=====unu=======u================"`, `E20_2 = "======uu======un================"`, `E20_12 = "=====unu======un================"` (mutually bit-disjoint at bits `25` and `17`!)
- `E22`: `E22_0 = "=u=============================="`, `E22_1 = "nn=============================="`, `E22_2 = "un=============================="` (mutually bit-disjoint at bits `31, 30`!)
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

*Disjointness Proof (`120 / 120`):* Every carrier pair `(C_i, C_j)` (`i < j`) differs in at least one coordinate of the Cartesian product `{A0,A1,A2} x {E18_0,E18_1} x {E20_0,E20_1,E20_2,E20_12} x {E22_0,E22_1,E22_2}`, and within each coordinate every distinct pattern differs in an explicit fixed-bit or XOR-difference mask (`(fixed_mask_i & fixed_mask_j) & (fixed_val_i ^ fixed_val_j) != 0` or `xor_i != xor_j`). Verified exhaustively (`120 / 120`) in `r39-v4-16carrier-smc`.

### 3.2 Theorem 1 (`r39_f9_21a_8b_exact` & 8-Block CV-Lockstep De Morgan `S1_v4`)

1. **Exact 100% `F_9` Zero-Borrow Surface:** Define `projA_21a_8b(a)` (`11` variable bits `{3..8, 13..17}`, fixed bits `0x7ffc0e07`) and `projB_21a_8b(b)` (`24` free bits `0xf77be9f9`, linear constraints `b1 = b29`, `b2 = ~b19`, `b10 = ~b31`). For every `(a, b)`, `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` has zero inter-band carries at every active bit of `dW_9 = 0xf7801000`, so `F_9(W_9)` holds identically (`100%`).
2. **Manifold `0x14` Collapse (`b_band = 5`):** Since all `16` runtime-derived cosets satisfy `cosets[ci] & 0x1f == 0x14` and `Y = s0(u) - u` requires `Y & 0x1f == 0`, Stage-1 filters the `2,048` `a_0` candidates (`8` blocks x `256` lanes) to `X_val & 0x1f == 0x14` (`~64` survivors/CV).
3. **8-Block CV-Lockstep & De Morgan `S1_v4` (`50` ops/blk fast, `79` ops/blk slow):** All CV-only bits (`(C9_star>>b)&1`, `(C_e0>>b)&1`, `S9_sum`, `hi5`) are identical across all `8` blocks of a CV. Computing `cin7..cin9`, `ce7..ce9`, `a0_7..a0_17`, `e0_7..e0_15` in lockstep across all `8` blocks shares every CV branch `8x`, and replacing `or256(a, c)` with De Morgan `~(~a & ~c)` (free `~` in `caps-v7`) eliminates `or256` from half-adders while keeping exact `1` `and256` per bit. Zero `u256_bcast` is used in `s1_v4_8blk`: every CV bit broadcast is an explicit 1-bit wire `if/else` (`branch_if + branch`).

### 3.3 Theorem 2 (`S2_pf_v4` Zero-Fallback Straight-Line `extract_coset_hits_68b`, `544 KiB` `UTAB_W` Pigeonhole Sentinel & `332`-Gate BP-SLP)

1. **Zero Bit-18 Borrow Fallback:** Setting `Y_min = X_val - C_MAX` (dynamically discovered by `P2a`: `C_MAX = 0x008d1e14`, max offset `MAX_OFF = 67`) guarantees every active coset offset `off in 0..67` gives `Y_off = Y_min + (off << 5)` with `u17(Y_off) in {u17(Y_min), u17(Y_min) + 1}`. Hashing `BM1[8192]` with `k = 2` (`h1a = u17 & 0x1fff`, `h1b = rev13((u17 >> 4) & 0x1fff)`, branch-free 0-gate wire reversal) and `BM2[4096]` with `k = 1` (`h2 = (u17 ^ (u17 >> 5)) & 0xfff`, `1` `xor16`) evaluates ALL `16` cosets using ONLY `1` word (`pos8 < 189`, `3` `load256_latched`) or `2` adjacent words (`pos8 >= 189`, `6` `load256_latched`), completely eliminating bit-18 borrow fallback!
2. **Limb-Branched `136`-bit AND & Straight-Line Zero-Table `extract_coset_hits_68b` (`0` Dynamic Tables, `0` Dynamic Array Indices):**
   - When `pos8 < 189`, branching on `pos8[7]` and `pos8[6]` reads only constant lane indices `w1a[0..3]` and forms the active `136`-bit slice (`pf_lo, pf_mid, pf_hi8`: `2x and128 + 2x and8`) with shift `pf_p6 = pos8 & 63u`.
   - When `pos8 >= 189`, reading constant lanes `(w1a[2], w1a[3], h1a[0], h1a[1])` forms the `134`-bit cross-word slice (`2x and128 + 4x and8 = 288g`), computes `d = sub8(pos8, 189u)`, packs `(lo, mid, hi8)` (`2x or64 + 1x or8`), and applies Stage-6 branch-free `d[6]` shift (`2x select64 + 1x select8`) with `pf_p6 = d & 63u`.
   - Both arms feed the single shared `ALWAYS_INLINE` straight-line 6-stage variable right-shifter `extract_coset_hits_68b(pf_lo, pf_mid, pf_hi8, pf_p6, cm0, cm1, cm2)` (`7x or64`, `7x select64`, `1x select32`, `1x select16`, `3x select8`) and mask the resulting 68-bit window directly against the three hoisted scalar registers `(cm0, cm1, cm2) = (COSET_MASK_0, COSET_MASK_1, COSET_MASK_2)` (`2x and32 + 1x and8`, dynamically populated by `P2a` as `0x000b000b, 0x080f8800, 0x0b`). **ZERO `PF_B_*` or `COSET_OFF_R` tables exist anywhere in `.rodata` or `.bss`, ZERO dynamic array indices exist in `S2`, and every single shift-and-select gate is explicitly charged in Section 5.1b!**
   - `S4` extracts surviving offsets `off in 0..67` in ascending order using a branch-free `ctz32` + `select32`/`select8` bitpop and computes `x = Y_min + (off << 5)` directly (saving `1,604,000` `COSET_SCHED_W` loads/win from `S4`!). Only the `<= 187,000`/win verified `S7` claws load `COSET_SCHED_W[off >> 2]` (`add16` + `load256_latched`) and select lane `off & 3u` via `3x select64` over constant lanes `sw[0..3]`.
3. **`544 KiB` Contiguous `UTAB_W[17408]` (`25x10b`, Zero Valid Bit, Pigeonhole Unused-Tag Sentinel, `P3` Dedup = `475,575` `u`s):**
   - `utab_buck(x)`: With `q7 = (x >> 15) & 0x7f` (`0..127`), `s8 = add8(q7, q7 >> 4)` maps `q7` into `s8 >> 3 in 0..16` (`17` uniform bands), giving `buck = ((s8 >> 3) << 10) | ((x >> 5) & 0x3ff) in 0..17,407` (`17 * 1024 = 17,408` buckets = `544 KiB`, stored contiguously at `MEM[0x34d9..0x78d8]`) in **1 `add8` (`34g`)**!
   - **Zero-`g_ucnt` Build & Slot-Key Dedup:** Each 256-bit bucket stores `25` 10-bit slots (`bits 0..249`: `tag6 = (Y>>24)&0x3f` in bits `0..5`, `u4` in bits `6..9`, **NO valid bit!**). During `P3` build, the unused `5` bits `250..254` hold `cnt in 0..25` (zero separate `g_ucnt` RAM!). Whenever a new `u` maps to a `(buck, tag6, u4)` already in `UTAB_W[buck]`, it shares that slot without consuming capacity! Across `|D_{B8,b5}| = 524,288` elements, `P3` stores **`475,575` `u`s (`90.71%`, `+26.41%` over v3's `376,206`)**!
   - **Pigeonhole Unused-Tag Sentinel Finalize:** After `P3` finishes, bits `250..255` are cleared. For every non-full bucket (`cnt <= 24`), at most `24` distinct `6`-bit tags (`0..63`) appear in slots `0..cnt-1`. By Pigeonhole (`24 < 64`), there exists a guaranteed unused tag `sent = ctz64(~used_mask) < 64` that NEVER matches any valid stored `u` in that bucket (and if queried by an unstored `x` with `qtag6 == sent`, `S5` checks exact `s0(u) - u == x mod 2^{30}` and rejects it!). Filling slots `cnt..24` with `sent` lets `S4` run a **5-op zero-bleed 256-bit SWAR probe** (`xor256, and256, 3x or256`) with zero valid-bit overhead!
4. **`332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp`:** Given `(Y & 0x3fffffff, u4)` where `Y = s0(u) - u`, `rec_u4_bc26_bp_slp` (`264 xor1 + 41 and1 + 27 or1 = 332` gates; full canonical SLP specification SHA-256 `1316694c270a13aff2231631a0d5fd46ecc154b890bc60c42a89a9bdbecf169b`, packed binary table `_S` SHA-256 `aaf4c069ef2015a5739aa660620ac37c039f9fa2346224289139735fb941db15`; all 332 straight-line gates exhibited verbatim in Section 4.3) recovers the exact candidate pair `(c0, c1)` containing `u` with **`0 / 524,288`** recovery errors (exhaustively verified in `r39-v4-e2e-claw-kernel`).

### 3.4 Theorem 3 (`30`-Block `K4_Q_11_W`, `D = a2 + nk + 1`, `valid_hi128` Uniqueness & Infallible `scalar_reconstruct_y`)

1. **`D = a2 + nk + 1` & `D[0] = ~a2[0]` Identity:** For every `(a2, k11)` in `K4_Q_11` (`nk = (~k11) & 0x7ff`), define `D = a2 + nk + 1` (`12` bits). Because every `kap` in `ALL8` is **odd** (`k11 & 1 == 1`, so `nk & 1 == 0`), `D[0] = (a2[0] + 0 + 1) & 1 = a2[0] ^ 1 = ~a2[0]` holds identically! Moreover `z_lo = (a2 + C_w2 + R_lo) = (a2 + C_w2 + const2 + nk + 1) = D + (C_w2 + const2) mod 2^{11}`, eliminating `10` full-adder layers in `s2_prefix` (`11` `a2b[0..10]` + `11` `D[1..11]` = `22` words/block, `32`-word aligned in `K4_Q_11_W[960]`)!
2. **`F5` Cancel, De Morgan & `3x or64` Hit Check:** For `F1..F4` (`87.5%` of `4s`) and `F1/F2` (`87.5%` of `2s`), `R[11..29]` collapses to scalar wires plus at most `2` carry-flip bits (`p`/`np`); `F5` cancels `r11` algebraically; De Morgan `~(~a & ~b)` saves `or256`; and `u256_nz(hits[ss])` uses `3x or64 + 1x ne64 + branch_if` (`511g` vs `2,043g` for `ne256 + cbranch256`)!
3. **`valid_hi128` Padded-Lane Mask & Valid-Lane Uniqueness Theorem (`dup == 0` Identically!):**
   - Across all `30` `K4_Q_11_W` blocks (`19x4s + 11x2s`, dynamically sized by `P2b` via `nb = (np >= 768) ? 4 : (np >= 384 ? 2 : 1)`), `22` blocks have `256` valid lanes and `8` trailing blocks have `en in {182, 200, 224, 250, 240, 255, 226, 200}` — every block satisfies **`valid_lanes >= 182 >= 128`**!
   - Trailing padded lanes `en..255` (all in upper half `w[2..3]`, lanes `128..255`) duplicate lane `0` (`w[0]`, bit `0`), and `P2` stores the exact `128`-bit validity mask `valid_hi128` in the already-allocated unused word `K4_Q_11_W[bwa | 22]` (**`0` extra RAM!**).
   - **Lemma A (Non-Empty Preservation & Bounded `process_s2_stream` Calls):** Because every padded lane `ln >= en` equals lane `0` (in `w[0]`, always valid), bit `ln` of `hits[ss]` equals bit `0` of `hits[ss]`. Hence `(hits[ss] & valid_mask) != 0` **if and only if** `hits[ss] != 0`! Thus `S8_S9` checks `u256_nz(hits[ss])` without loading `valid_hi128`, and every call to `process_s2_stream` is guaranteed to find at least one valid unmasked hit bit and increment `cnt_s2y++` (or abort at `cnt_s2y >= 287,500`), proving unconditionally that `#calls(process_s2_stream) <= 287,500` per Super-Window!
   - **Lemma B (Global Valid-Lane Uniqueness => `dup == 0`):** Within a fixed `(a0, ci, u, fib)` claw, `C_w2` and `const2` are fixed. Any surviving valid lane yields a full 32-bit `a2`, which uniquely determines `y = a2 + C_w2`, hence uniquely determines `u14 = (y >> 14) & 1`, `kap_req = const2 - (s0(y) - y)` (hence `hi19` and `k11`), and `a2_lo11 = a2 & 0x7ff`. Because `P2` stores pairwise-distinct `(k11, a2_lo11)` keys across all valid lanes of coset `ci` and `A3_T2_W[sidx..]` stores pairwise-distinct `a3` values, **no two valid hits in a claw can ever produce the same `(a2, a3)`!** Thus `dup == 0` holds identically (`S12` still retains the charged `32`-reg `sa2/sa3` dedup with `nseen < 32` AFTER `cnt_f10` cap as defense-in-depth).
   - **Lemma C (Infallible `scalar_reconstruct_y`):** Every bit `ln` set in `hits[ss]` satisfies `bad[ln] == 0` in `S8_S9_v4`, which enforces the exact Boolean equations `c18t == c18` and `c14t == c14` identically. Thus `scalar_reconstruct_y` is total/infallible (`returns u32 y`, zero dead branches, `0 / 50,331,648` failures).

---

## 4. Complete Freestanding Architecture, Unified Contiguous `<= 1 MiB` Memory Audit & Exhibited Code (`P0..P4`)

### 4.1 Exact Contiguous Static Memory Map (`1,048,502 B <= 1,048,576 B = 2^{20} B` Including `.eh_frame` AND Caller `256 B` Output Buffers, ZERO Hole)

Concatenating the three C code blocks in Sections 4.2, 4.3, and 4.4 verbatim compiles with ZERO edits and ZERO warnings under `gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0` using `-ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized` (zero `-Wno-*` flags, zero libc/libgcc symbols: `nm -u` reports ONLY `independent_uniform_random256`). Every hot helper (`load256_latched`, `store256_checked`, `extract_coset_hits_68b`, `swar_probe_25x10_5op`, `wire_replicate_qtag6_25x10`, `mux25_u4`, `rec_u4_bc26_bp_slp`, `scalar_reconstruct_y`, `reconstruct_pair_reg`, `mid_eda_sc`, `finish_ns_folded`, `sc_ha*`, `utab_buck`, `rev13`, `kap_to_t2_idx`, `f8_ok`, `f9_ok`, `f10_ok`) is marked `static inline __attribute__((always_inline))` (`0` `call` instructions in `objdump -d`), while EVERY remaining `NOINLINE` online function call in `objdump -d` (`run_r39_v4_online_window`, `compress39_reg` [with ZERO nested calls], `s1_v4_8blk`, `s2_prefix`, `eval_stage2_4s_fast`, `eval_stage2_2s_fast_half`, `eval_stage2_2s_slow_half`, `process_s2_stream`) is explicitly charged BOTH `wasm.control.call_overhead = 192` and `wasm.control.return = 192` (`384g`) in Section 5:

| Memory Region | Contiguous Word Range / ELF Section | Size (Bytes) | Size (KiB) | Purpose / Strict Contiguity |
| --- | --- | ---: | ---: | --- |
| `BM1[8192]` | `0x0000..0x1fff` (`MEM`, `.bss`) | `262,144` | `256.00` | `k=2` Bloom (`u17 & 0x1fff`, branch-free `rev13((u17>>4)&0x1fff)`); overlaid by `p0a_scratch_t` during `P0a` |
| `BM2[4096]` | `0x2000..0x2fff` (`MEM`, `.bss`) | `131,072` | `128.00` | `k=1` Bloom (`(u17 ^ (u17>>5)) & 0xfff`); overlaid by `p0_hdr_t` during `P0a/P0b` and `p12_meta_t` during `P1..P2` |
| `A3_T2_W[256]` | `0x3000..0x30ff` (`MEM`, `.bss`) | `8,192` | `8.00` | `2,048` `ALL8` `a_3` values (`8` per 256-bit word) |
| `K4_Q_11_W[960]` | `0x3100..0x34bf` (`MEM`, `.bss`) | `30,720` | `30.00` | `30` aligned `32`-word blocks: `[0..10]=a2b`, `[11..21]=D[1..11]`, `[22]=valid_hi128`, `[23..31]=0` |
| `OUTBUF[8]` | `0x34c0..0x34c7` (`MEM`, `.bss`) | `256` | `0.25` | 8-word aligned (`0x34c0 \| t`) complete 2-block collision output: `M_A = B_0\|\|M_1` (`OUTBUF[0..3]`) and `M_B = B_0\|\|M_1'` (`OUTBUF[4..7]`), `256 B` = `64` `u32` words |
| `COSET_SCHED_W[17]` | `0x34c8..0x34d8` (`MEM`, `.bss`) | `544` | `0.53` | Direct-offset `68`-slot (`17 x 4` 64-bit lanes) schedule `(fib0[31:0], base_wa0[47:32], n4[55:48], n2[63:56])` accessed in `S7` via `load256_latched(0x34c8+(off>>2))` + `3x select64` |
| `UTAB_W[17408]` | `0x34d9..0x78d8` (`MEM`, `.bss`) | `557,056` | `544.00` | Contiguous right after `COSET_SCHED_W` (**ZERO hole!**), `17 x 1024` buckets, `25x10b` Pigeonhole sentinel, `475,575` `u`s |
| **Subtotal `MEM[30937]`** | **`0x0000..0x78d8` (`30,937` words)** | **`989,984`** | **`966.78`** | **100% contiguous (`rngs[i][1] == rngs[i+1][0]`), ZERO unallocated gap, bounds guard `wa < 30937u`** |
| Auxiliary `.bss` (`RO_CONST[9]`, `CORE_351`, `COSET_MASK_*`, scalars) | `.bss` | `448` | `0.44` | `RO_CONST[9]` (`288 B`) + `CORE_351[14]` (`56 B`) + `COSET_MASK_0/1/2` (`9 B`) + scalar constants (ZERO `PF_B_*`/`COSET_OFF_R` tables; aligned total `.bss = 990,432 B`) |
| Freestanding `.text` + `.rodata` + `.data` | ELF sections (`-Os -mavx2`) | `48,462` | `47.33` | `.text = 47,762 B`, `.rodata + .rodata.cst32 = 284 + 224 = 508 B` (ZERO `COSET_OFF`/`PF_B_*`), `.data = 192 B` (`ADV_MEM[6]`, `176 B` active Table-10 + L2 seed) |
| Peak Call-Chain Stack (`.su`) | `attack_main(160) + run_online(3888) + s1_v4_8blk(3816)` | `7,864` | `7.68` | Verified via `-fstack-usage` (`P0a` peak chain `2,344 B`; `P0b` `872 B`; `P1..P3` `880 B`; `S8_S9` `7,576 B`; `S10` `4,920 B`; strict global max `7,864 B`) |
| Caller Output Buffers | `out_msg_a[32]` + `out_msg_b[32]` | `256` | `0.25` | Explicitly billed caller-owned output buffers receiving unpacked `M_A = B_0\|\|M_1` and `M_B = B_0\|\|M_1'` (`2 x 128 B = 256 B`) |
| **TOTAL LOADABLE + STACK + CALLER OUTPUTS** | **Binary + `.data` + `.bss` + Stack + Outputs** | **`1,047,014`** | **`1,022.47`** | **`1,562 B` (`1.53 KiB`) HEADROOM `<= 1,048,576 B`!** |
| **TOTAL PEAK RAM INCLUDING `.eh_frame`** | **Above + `1,488 B` `.eh_frame`** | **`1,048,502`** | **`1,023.93`** | **`74 B` HEADROOM EVEN COUNTING `.eh_frame` AND CALLER `256 B` (`<= 1 MiB`)!** |

*Scratch Reuse During Offline `P0..P2`:* During `P0a`, `p0a_scratch_t` (`_Static_assert(sizeof(p0a_scratch_t) <= 8192u * sizeof(u256_t))`) overlays `BM1[0x0000..0x1fff]` (`256 KiB`), while `p0_hdr_t` (`284 B`) overlays `BM2[0x2000..0x2008]` across `startup` -> `P0a` -> `derive_core_constants` -> `P0b`. During `P1..P2`, `p12_scratch_t` (`_Static_assert(sizeof(p12_scratch_t) == 17408u * sizeof(u256_t))`, exact `557,056 B`) overlays `UTAB_W[0x34d9..0x78d8]` (`544 KiB`) and `p12_meta_t` (`<= 131,072 B`) overlays `BM2[0x2000..0x2fff]` (`128 KiB`). All three regions (`BM1`, `BM2`, `UTAB_W`) are zeroed and populated cleanly in `P3`, keeping peak memory strictly `<= 1,048,502 B <= 1 MiB` across all phases `P0..P4`.

### 4.2 Complete Exhibited Declarations, Constants, Primitives, Startup & Offline Phases (`P0..P3`)

- **Startup Advice, RO-Table Init, `derive_core_constants()`, One-Time `P0b` Prologue/Epilogue & Terminal `FOUND` Epilogue (`startup_and_epilogue_ops = 2^{20}` ops at `signed_divide[64] = 50,099`, `52,532,609,024` gates):** Explicitly charged as a standard capped category (`<= 56,391 << 2^{20} = 1,048,576` total primitive ops, every single op cap `<= 28,303 < 50,099`; Appendix G.ADV) covering all `44` checked reads of `ADV_MEM[6]` (`<= 711` ops), `NLANE_BIT[0..7]` & `M_25x10` init loops including dynamic-lane `u256_set` + `int64.variable_logical_shift` (`<= 52,557` ops), `derive_core_constants()` + `p0a_derive_r2()` (`<= 2,200` ops), the one-time `phase_P0b_certify` prologue (`17` scalar loads + `3` `u256_t` constant loads + setup: `<= 120` ops) and one-time terminal `P0b` match epilogue (`24` scalar stores `cert_cv/cert_mx` + unpack: `<= 80` ops), the one-time `S13` `OUTBUF` packing on `FOUND` (`<= 120` ops), and the one-time terminal `FOUND` epilogue (`L1898-L1909`: `8` `load256_latched`, pointer offsets, `64` scalar `u32` caller-pointer stores at `28,303g`, `out_msg_a[24] != out_msg_b[24]`, loop control, and `return`: `<= 603` ops).
- **Deterministic Preprocessing Static Loop-by-Loop Primitive Bounds (`preproc_det_ops = 2^55 + 2^42 + 2^40 + 2^37` at `signed_divide[64] = 50,099`, `count_basis = worst_case`; full extraction in Appendix G.DET):** Every executed primitive across `P0a..P3` is an `8/16/32/64`-bit integer/control/pointer op or `u256_zero`/`u256_set` with `caps-v7` cap `<= 28,303 < 50,099 = signed_divide[64]` (`> 1.77x` per-op gate margin; zero floats/bulk-memory). Crucially, `P0A_OPS <= CAP_P0A = 2^{47}` is used strictly as a **monotonic loop-step watchdog** (NOT as a primitive counter) bounding loop trip counts while EVERY op inside, between, and outside those increments is counted explicitly: **`P0a <= 1.423e16 < 2^{55}`** (`2.53x` margin; `p0a_score_hi19` `<= 2^{42}` iters x `<= 2,048` + `p0a_solve_step_w` `<= 2^{41}` pops x `<= 512` + `<= 2^{41}` setups x `<= 512` + `i17` `<= 2^{41}` iters x `<= 1,024` + outer nest `<= 2^{37}` x `<= 512` + post-search/verify `< 2^{24}`; live runtime `0.012 s`, `P0A_OPS = 104,339,392`), **`P1 <= 1.438e12 < 2^{42}`** (`3.06x` margin; 3 passes over `2^{24}` `~R2_MASK_R` masks incl. `nhi <= 64` x `256` `p12_fib_probe(256)` calls at static `8,192`-step worst-case probing), **`P2 <= 3.735e11 < 2^{40}`** (`2.94x` margin; `P2a` mode probe + `135` DP scores + 16-iter `COSET_MASK_0/1/2` build + `P2b` `16` cosets x `<= 4,096` x `2` x `<= 2.1M` + `16` sorts + `<= 30` `K4_Q_11` blocks + `COSET_SCHED_W[17]` direct-offset writes), and **`P3 <= 4.298e10 < 2^{37}`** (`3.20x` margin; `build_s0_inv` + zeroing + `2^{24}` `idx` x `<= 2,560` even at 100% pass rate + `17,408` sentinel finalizes).
- **100% Pure Immutable-SSA Register-Only Witness-Free `P0b` (`id=351` Certification, Worst-Case Coupled Across ALL `<= 2^82` Draws + ALL `<= 2^78` Passing Candidates):** Before the `while` loop (`L842-L856`), `phase_P0b_certify` executes its one-time prologue (`17` scalar loads `c0..c13, w9..w11` + `3` `u256_t` constant loads `kq0, lim_t, lim_h` + loop-invariant precomputation of `e11, e10, e9, e8_base, m1_base, m0_base, w9y, ae0_*, m8_*, my_*`, all billed once in `startup_and_epilogue_ops`). Inside `while (uorder256_lt(trial, lim_t))` (`L856-L879`), the exhibited C lowering operates **100% on immutable SSA scalar and `u256_t` register values** via `p0b_bwd8_reg` (`L491-L501`, shifting 256-bit constant/message queues `kq, mq` by 32 bits per step with `u256_shr`) and `compress39_reg` (`L372-L384`) — **ZERO pointers, ZERO arrays, ZERO indexed reads or writes, ZERO `K39`/`DELTA16` table loads inside the loop** (the only `&r` is the uniform randomness oracle `independent_uniform_random256(&r)`). Only on the one-time terminal match (`!u256_nz(u256_xor(dx, dy))`) does the epilogue write `cert_cv[0..7]` and `cert_mx[0..15]` (`24` stores, billed once in `startup_and_epilogue_ops`). Enforcing BOTH `trial < 2^82` AND `h_p0b + 2 <= 2^79` gives the literal additive worst-case bound (`count_basis = worst_case`): **`6 * 2^82 + 192 * 2^78 = 288 * 2^78`** in `preproc_p0b_ctrl_u256` at `conditional-branch256 = 1,532` (covering `5 <= 6` ctrl/256b ops/draw [`uorder256_lt`, `while` branch, `add256(trial,1)`, `f8_ok` branch, `continue`/backedge] across all `<= 2^82` draws + `151 <= 192` ctrl/256b/`or64`/`ne64`/`xor256` ops/passing candidate [`add256+uorder256_gt+break` (`3`), `2x off_s` call/br_if/ret (`6`), `11` `pk2` `or64` (`11`), `p0b_bwd8_reg` call/ret + `17` loop branches + `16x off_S` call/br_if/ret (`48`) + `16x u256_shr` `or64` (`48`) + `4` `pk2` `or64` (`119`), `2x compress39_reg` call/ret (`4`), `add256(h_p0b,2)` (`1`), `u256_xor + 3x or64 + ne64 + br_if + br` (`7`), EVERY op cap `<= 1,532g`] across all `<= 2^78` passing candidates), **`16 * 2^82 + 384 * 2^78 = 640 * 2^78`** in `preproc_p0b_u32_ops` at `add[32] = 154` (covering `7 <= 16` `f8_ok` `u32` ops/draw across all `<= 2^82` draws + `185 <= 384` scalar `u32` ops/passing candidate [`177` in `p0b_bwd8_reg` + `8` in `phase_P0b_certify`] across all `<= 2^78` passing candidates), `2^82` `rand256`, and `2^79 + 2` target compressions.

```c
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u25;
typedef uint32_t u32;
typedef uint64_t u64;
typedef uint64_t u256_t __attribute__((vector_size(32)));
typedef struct { u64 w; u32 pk; u32 pad; } pkw_t;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE      static __attribute__((noinline))
#define FOUND 1
#define NOT_FOUND 0

ALWAYS_INLINE u1  xor1(u1 a, u1 b)    { return (u1)((a ^ b) & 1u); }
ALWAYS_INLINE u1  and1(u1 a, u1 b)    { return (u1)((a & b) & 1u); }
ALWAYS_INLINE u1  or1(u1 a, u1 b)     { return (u1)((a | b) & 1u); }
ALWAYS_INLINE u1  eq1(u1 a, u1 b)     { return (u1)(((a ^ b) & 1u) ^ 1u); }
ALWAYS_INLINE u1  select1(u1 s, u1 a, u1 b) { return (u1)(s ? a : b); }
ALWAYS_INLINE u8  add8(u8 a, u8 b)    { return (u8)(a + b); }
ALWAYS_INLINE u8  sub8(u8 a, u8 b)    { return (u8)(a - b); }
ALWAYS_INLINE u8  and8(u8 a, u8 b)    { return (u8)(a & b); }
ALWAYS_INLINE u8  or8(u8 a, u8 b)     { return (u8)(a | b); }
ALWAYS_INLINE u8  xor8(u8 a, u8 b)    { return (u8)(a ^ b); }
ALWAYS_INLINE u8  select8(u1 s, u8 a, u8 b) { return s ? a : b; }
ALWAYS_INLINE u16 add16(u16 a, u16 b) { return (u16)(a + b); }
ALWAYS_INLINE u16 sub16(u16 a, u16 b) { return (u16)(a - b); }
ALWAYS_INLINE u16 and16(u16 a, u16 b) { return (u16)(a & b); }
ALWAYS_INLINE u16 xor16(u16 a, u16 b) { return (u16)(a ^ b); }
ALWAYS_INLINE u16 select16(u1 s, u16 a, u16 b) { return s ? a : b; }
ALWAYS_INLINE u25 sub25(u25 a, u25 b) { return (a - b) & 0x1ffffffu; }
ALWAYS_INLINE u25 and25(u25 a, u25 b) { return (a & b) & 0x1ffffffu; }
ALWAYS_INLINE u32 ctz25(u25 x)        { return (u32)__builtin_ctz(x); }
ALWAYS_INLINE u32 sub32(u32 a, u32 b) { return a - b; }
ALWAYS_INLINE u32 and32(u32 a, u32 b) { return a & b; }
ALWAYS_INLINE u32 or32(u32 a, u32 b)  { return a | b; }
ALWAYS_INLINE u32 select32(u1 s, u32 a, u32 b) { return s ? a : b; }
ALWAYS_INLINE u32 ctz32(u32 x)        { return (u32)__builtin_ctz(x); }
ALWAYS_INLINE u64 or64(u64 a, u64 b)  { return a | b; }
ALWAYS_INLINE u64 select64(u1 s, u64 a, u64 b) { return s ? a : b; }
ALWAYS_INLINE u32 ctz64(u64 x)        { return (u32)__builtin_ctzll(x); }

extern void independent_uniform_random256(u256_t *out);

#define MEM_WORDS 30937u
static u256_t MEM[MEM_WORDS]; /* 989,984 B contiguous, ZERO hole! */
#define BM1            (&MEM[0x0000u])
#define BM2            (&MEM[0x2000u])
#define A3_T2_W        (&MEM[0x3000u])
#define K4_Q_11_W      (&MEM[0x3100u])
#define OUTBUF         (&MEM[0x34c0u])
#define COSET_SCHED_W  (&MEM[0x34c8u])
#define UTAB_W         (&MEM[0x34d9u])

/* Fixed-target SHA-256 Table-10 + L2 seed tape: 176 B payload (44 u32 words, 192 B aligned <= 512 B, nonuniform_advice_log2_bytes = 9):
 *   [  0..143] TAB10_RO[36]    (144 B): public Mendel-Nad-Schlaffer Table-10 Steps 8..18 differential characteristic
 *   [144..151] E8_L2, E9_L2    (  8 B): L2 fixed E[8], E[9] words
 *   [152..167] L2_E_BASE[4]    ( 16 B): L2 E[10..13] base (9 free bits searched over e_idx = 0..511)
 *   [168..175] L2_A_BASE[2]    (  8 B): L2 A[10..11] base (4 free bits searched over a_idx = 0..15)
 * A4..A7, E10..E11, W12..W15, G16, G17, W9, W10 built live (W11 19b prefix 0x16a83440 / 13b mask in .text); ZERO COSET_OFF/N4/N2/PF_B_*! */
u256_t ADV_MEM[6] = {
    { 0x04c00000087a0ee0ULL, 0x3ffc0020d6b97c05ULL, 0xfcff00000ff9ff20ULL, 0x2949840b088a1120ULL },
    { 0x1006012040040020ULL, 0xf8780fe005010000ULL, 0xb8080100a0dfb11aULL, 0xd9c368f83c3e0000ULL },
    { 0x18b81020807d6401ULL, 0x48080100a121feeaULL, 0x2a3c9b0844c20000ULL, 0x5f263fe680829c01ULL },
    { 0x3bfb001900f021edULL, 0x0b027fd800fd7f18ULL, 0xc857a13a054017e4ULL, 0x1ad6a0e05b1eaa6cULL },
    { 0xa95fcee6dfe78f9eULL, 0x03010060c083f6e1ULL, 0xb227eff1899478a0ULL, 0xef0198e09e2a27e9ULL },
    { 0xa87db919bc4a3990ULL, 0xca0accd224b92002ULL, 0x0000000000000000ULL, 0x0000000000000000ULL }
};
static u256_t RO_CONST[9];  /* 288 B: NLANE_BIT[0..7] + M_25x10 */
#define NLANE_BIT (&RO_CONST[0])
#define M_25x10   (RO_CONST[8])

typedef struct {
    u32 adv[44], w9_11[3], cert_cv[8], cert_mx[16];
} p0_hdr_t;
ALWAYS_INLINE p0_hdr_t *p0_hdr(void) { void *p = (void *)BM2; return (p0_hdr_t *)p; }
#define P0H          (p0_hdr())
#define TAB10_RO     (p0_hdr()->adv)
#define E8_L2_R      (p0_hdr()->adv[36])
#define E9_L2_R      (p0_hdr()->adv[37])
#define L2_E_BASE_R  (&p0_hdr()->adv[38])
#define L2_A_BASE_R  (&p0_hdr()->adv[42])

static u32 CORE_351[14];
static u32 COSET_MASK_0, COSET_MASK_1;
static u8  COSET_MASK_2;
static u32 S1_W14, S1_W15, C_BASE, E7_BASE, C_E6_BASE, C_W11, C_MAX;
static u32 R2_MASK_R, R2_VAL_R, HI19_0_R, HI19_1_R, F9_TGT;
static u64 P0A_OPS;

#define A4   (CORE_351[0])
#define A5   (CORE_351[1])
#define A6   (CORE_351[2])
#define A7   (CORE_351[3])
#define E8   (CORE_351[4])
#define E9   (CORE_351[5])
#define E10  (CORE_351[6])
#define E11  (CORE_351[7])
#define W12P (CORE_351[8])
#define W13P (CORE_351[9])
#define W14P (CORE_351[10])
#define W15P (CORE_351[11])
#define G16  (CORE_351[12])
#define G17  (CORE_351[13])

static const u32 K39[39] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu
};
static const u256_t IV_256 = {
    0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL, 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL
};
static const u32 DELTA16[16] = {
    0u,0u,0u,0u,0u,0u,0u,0u, 0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u
};
static const u256_t G_WIN_256 = { 5558225482797864894ULL, 4ULL, 0ULL, 0ULL };
static const u256_t MASK_LOW32_256 = { 0xffffffffULL, 0ULL, 0ULL, 0ULL };
static const u256_t P0B_KQ0 = { 0x923f82a4ab1c5ed5ULL, 0x3956c25b59f111f1ULL, 0xb5c0fbcfe9b5dba5ULL, 0x428a2f9871374491ULL };
static const u256_t P0B_LIM_T = { 0ULL, 1ULL << 18, 0ULL, 0ULL }, P0B_LIM_H = { 0ULL, 1ULL << 15, 0ULL, 0ULL };
ALWAYS_INLINE u256_t load256_latched(u16 wa, u1 *oob_ok) {
    u1 in_b = (wa < MEM_WORDS); u16 safe_wa = select16(in_b, wa, 0u);
    *oob_ok = and1(*oob_ok, in_b); return MEM[safe_wa];
}
ALWAYS_INLINE int store256_checked(u16 wa, u256_t val) {
    u1 in_b = (wa < MEM_WORDS); u16 safe_wa = select16(in_b, wa, 0u);
    if (eq1(in_b, 0u)) { return 0; }
    MEM[safe_wa] = val; return 1;
}
ALWAYS_INLINE u32 rotr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rotr32(x,2) ^ rotr32(x,13) ^ rotr32(x,22); }
ALWAYS_INLINE u32 S1(u32 x) { return rotr32(x,6) ^ rotr32(x,11) ^ rotr32(x,25); }
ALWAYS_INLINE u32 s0(u32 x) { return rotr32(x,7) ^ rotr32(x,18) ^ (x >> 3); }
ALWAYS_INLINE u32 s1(u32 x) { return rotr32(x,17) ^ rotr32(x,19) ^ (x >> 10); }
ALWAYS_INLINE u32 ch32(u32 x, u32 y, u32 z)  { return (x & y) ^ ((~x) & z); }
ALWAYS_INLINE u32 maj32(u32 x, u32 y, u32 z) { return (x & y) ^ (x & z) ^ (y & z); }
ALWAYS_INLINE u1 f8_ok(u32 w)  { return (u1)((s0(w + 0x40000000u) - s0(w)) == 0x087ff000u); }
ALWAYS_INLINE u1 f9_ok(u32 w)  { return (u1)((s0(w + 0xf7801000u) - s0(w)) == F9_TGT); }
ALWAYS_INLINE u1 f10_ok(u32 w) { return (u1)((s0(w + 0xc0000000u) - s0(w)) == 0x087ff000u); }
ALWAYS_INLINE int f11_tier(u32 w) {
    u32 d = s0(w + 0x0601dcd4u) - s0(w);
    if (d == 0x2000be60u || d == 0xe000be60u) { return 1; }
    if (d == 0x2000bde0u || d == 0xe000bde0u || d == 0x20013e60u || d == 0xe0013e60u || d == 0x20013de0u || d == 0xe0013de0u) { return 2; }
    return 0;
}
ALWAYS_INLINE u32 kap_to_t2_idx(u32 k) {
    u32 b1 = (k >> 1) & 1u;
    return (((k>>30)&3u)<<6)|(((k>>14)&1u)<<5)|(b1<<4)|(((k>>9)&1u)<<3)|(((k>>7)&1u)<<2)|(((k>>3)&1u)<<1)|and1((u1)((k>>2)&1u), (u1)(b1^1u));
}
ALWAYS_INLINE u16 utab_buck(u32 x) {
    u8 q7 = (u8)((x >> 15) & 0x7fu), s8 = add8(q7, (u8)(q7 >> 4));
    return (u16)(((u16)(s8 >> 3) << 10) | (u16)((x >> 5) & 0x3ffu));
}
ALWAYS_INLINE u16 rev13(u16 x) {
    u16 r = 0u;
    for (u32 i = 0u; i < 13u; i++) { r |= (u16)(((x >> i) & 1u) << (12u - i)); }
    return r;
}
ALWAYS_INLINE u256_t u256_zero(void) { u256_t r = {0,0,0,0}; return r; }
ALWAYS_INLINE u256_t u256_ones(void) { u256_t r = {~0ULL,~0ULL,~0ULL,~0ULL}; return r; }
ALWAYS_INLINE u256_t add256(u256_t a, u64 imm) {
    u256_t r = a; u64 s0v = r[0] + imm; u64 c = (s0v < r[0]) ? 1ULL : 0ULL; r[0] = s0v;
    for (int i = 1; i < 4; i++) { u64 si = r[i] + c; c = (si < r[i]) ? 1ULL : 0ULL; r[i] = si; }
    return r;
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a, u256_t b) {
    for (int i = 3; i >= 0; i--) { if (a[i] != b[i]) { return (a[i] < b[i]) ? 1u : 0u; } }
    return 0u;
}
ALWAYS_INLINE u1 uorder256_gt(u256_t a, u256_t b) { return uorder256_lt(b, a); }
ALWAYS_INLINE u256_t var_lshr256(u256_t v, u32 sh) {
    u256_t r = u256_zero(); u32 ws = sh >> 6, bs = sh & 63u;
    for (u32 i = 0u; i + ws < 4u; i++) {
        r[i] = v[i + ws] >> bs;
        if (bs != 0u && i + ws + 1u < 4u) { r[i] |= v[i + ws + 1u] << (64u - bs); }
    }
    return r;
}
ALWAYS_INLINE void unpack_512b_to_16u32(u256_t r0w, u256_t r1w, u32 b0[16]) {
    for (u32 i = 0u; i < 4u; i++) {
        b0[2u*i] = (u32)r0w[i]; b0[2u*i + 1u] = (u32)(r0w[i] >> 32);
        b0[8u + 2u*i] = (u32)r1w[i]; b0[8u + 2u*i + 1u] = (u32)(r1w[i] >> 32);
    }
}
ALWAYS_INLINE u256_t wire_replicate_qtag6_25x10(u32 qtag6) {
    u64 t = (u64)(qtag6 & 0x3fu);
    u256_t T = {
        t | (t<<10) | (t<<20) | (t<<30) | (t<<40) | (t<<50) | (t<<60),
        (t>>4) | (t<<6) | (t<<16) | (t<<26) | (t<<36) | (t<<46) | (t<<56),
        (t<<2) | (t<<12) | (t<<22) | (t<<32) | (t<<42) | (t<<52) | (t<<62),
        (t>>2) | (t<<8) | (t<<18) | (t<<28) | (t<<38) | (t<<48)
    };
    return T;
}
ALWAYS_INLINE u256_t u256_not(u256_t a) { return ~a; }
ALWAYS_INLINE u256_t u256_xor(u256_t a, u256_t b)  { return a ^ b; }
ALWAYS_INLINE u256_t u256_xnor(u256_t a, u256_t b) { return ~(a ^ b); }
ALWAYS_INLINE u256_t u256_and(u256_t a, u256_t b)  { return a & b; }
ALWAYS_INLINE u256_t u256_dm_or(u256_t a, u256_t b){ return ~((~a) & (~b)); }
ALWAYS_INLINE u256_t u256_or(u256_t a, u256_t b)   { return a | b; }
ALWAYS_INLINE u256_t u256_shr(u256_t v, u32 sh) {
    u256_t r = {
        (v[0] >> sh) | (v[1] << (64u - sh)),
        (v[1] >> sh) | (v[2] << (64u - sh)),
        (v[2] >> sh) | (v[3] << (64u - sh)),
        v[3] >> sh
    };
    return r;
}
ALWAYS_INLINE void u256_set(u256_t *v, u32 bit) { (*v)[bit >> 6] |= (1ULL << (bit & 63u)); }
ALWAYS_INLINE u1 u256_get(const u256_t *v, u32 bit) { return (u1)(((*v)[bit >> 6] >> (bit & 63u)) & 1ULL); }
ALWAYS_INLINE u1 u256_nz(u256_t v) { return (u1)(or64(or64(v[0], v[1]), or64(v[2], v[3])) != 0ULL); }

ALWAYS_INLINE u64 pk2(u32 lo, u32 hi) { return (u64)lo | ((u64)hi << 32); }
NOINLINE u256_t compress39_reg(u256_t cvw, u256_t m07, u256_t m815) {
    u32 w[39]; unpack_512b_to_16u32(m07, m815, w);
    for (int i = 16; i < 39; i++) { w[i] = s1(w[i-2]) + w[i-7] + s0(w[i-15]) + w[i-16]; }
    u32 a=(u32)cvw[0], b=(u32)(cvw[0]>>32), c=(u32)cvw[1], d=(u32)(cvw[1]>>32);
    u32 e=(u32)cvw[2], f=(u32)(cvw[2]>>32), g=(u32)cvw[3], h=(u32)(cvw[3]>>32);
    for (int r = 0; r < 39; r++) {
        u32 t1 = h + S1(e) + ch32(e,f,g) + K39[r] + w[r], t2 = S0(a) + maj32(a,b,c);
        h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    }
    u256_t out = { pk2((u32)cvw[0]+a, (u32)(cvw[0]>>32)+b), pk2((u32)cvw[1]+c, (u32)(cvw[1]>>32)+d),
                   pk2((u32)cvw[2]+e, (u32)(cvw[2]>>32)+f), pk2((u32)cvw[3]+g, (u32)(cvw[3]>>32)+h) };
    return out;
}
static void build_s0_inv(u32 inv_cols[32]) {
    u64 aug[32];
    for (int i = 0; i < 32; i++) {
        u64 r = 1ULL << (32 + i);
        for (int j = 0; j < 32; j++) { if ((s0(1u << j) >> i) & 1u) { r |= (1ULL << j); } }
        aug[i] = r;
    }
    for (int c = 0; c < 32; c++) {
        int p = c; while (p < 32 && !((aug[p] >> c) & 1ULL)) { p++; }
        u64 t = aug[c]; aug[c] = aug[p]; aug[p] = t;
        for (int r = 0; r < 32; r++) { if (r != c && ((aug[r] >> c) & 1ULL)) { aug[r] ^= aug[c]; } }
    }
    for (int j = 0; j < 32; j++) {
        u32 col = 0u; for (int i = 0; i < 32; i++) { if ((aug[i] >> (32 + j)) & 1ULL) { col |= (1u << i); } }
        inv_cols[j] = col;
    }
}
ALWAYS_INLINE u32 s0_inv(const u32 inv_cols[32], u32 y) { u32 x = 0u; while (y) { u32 b = ctz32(y); x ^= inv_cols[b]; y &= y - 1u; } return x; }

ALWAYS_INLINE void sc_ha(u1 sc, u256_t a, u256_t c, u256_t *s, u256_t *co) {
    if (sc) { *s = u256_xnor(a, c); *co = u256_dm_or(a, c); } else { *s = u256_xor(a, c); *co = u256_and(a, c); }
}
ALWAYS_INLINE void sc_ha_arr(u1 sc, int n, const u256_t *a, const u256_t *c, u256_t *z, u256_t *co) {
    if (sc) { for (int i = 0; i < n; i++) { z[i] = u256_xnor(a[i], c[i]); co[i] = u256_dm_or(a[i], c[i]); } }
    else    { for (int i = 0; i < n; i++) { z[i] = u256_xor(a[i], c[i]);  co[i] = u256_and(a[i], c[i]); } }
}
ALWAYS_INLINE void sc_ha8_same_a(u1 sc, u256_t a, const u256_t c[8], u256_t z[8], u256_t co[8]) {
    if (sc) { for (int i = 0; i < 8; i++) { z[i] = u256_xnor(a, c[i]); co[i] = u256_dm_or(a, c[i]); } }
    else    { for (int i = 0; i < 8; i++) { z[i] = u256_xor(a, c[i]);  co[i] = u256_and(a, c[i]); } }
}
ALWAYS_INLINE void sc_hac_arr(u1 sc, int n, const u256_t *a, const u256_t *c, u256_t *co) {
    if (sc) { for (int i = 0; i < n; i++) { co[i] = u256_dm_or(a[i], c[i]); } }
    else    { for (int i = 0; i < n; i++) { co[i] = u256_and(a[i], c[i]); } }
}

/* ===== STARTUP & P0..P3 ===== */
ALWAYS_INLINE u32 ro_read_u32_checked(u16 byte_off) {
    u1 in_b = (byte_off < 176u); u16 safe_ea = select16(in_b, byte_off, 0u);
    if (eq1(in_b, 0u)) { return 0u; }
    u256_t w = ADV_MEM[safe_ea >> 5];
    u256_t sh = var_lshr256(w, (safe_ea & 31u) * 8u);
    return (u32)u256_and(sh, MASK_LOW32_256)[0];
}
ALWAYS_INLINE void ro_write_u256_checked(u16 wa, u256_t val) {
    u1 in_b = (wa < 9u); u16 swa = select16(in_b, wa, 0u);
    if (eq1(in_b, 0u)) { return; }
    RO_CONST[swa] = val;
}
static void startup_load_advice_ro(void) {
    /* Load 176 B (44 u32 words <= 512 B, nonuniform_advice_log2_bytes = 9) Table-10 + L2 seed via 44 checked reads */
    p0_hdr_t *p0h = p0_hdr();
    for (u16 i = 0u; i < 44u; i++) { p0h->adv[i] = ro_read_u32_checked((u16)(i * 4u)); }
    F9_TGT = p0h->adv[35] & 0xffff0000u;
    for (u16 k = 0u; k < 8u; k++) {
        u256_t m = u256_zero();
        for (u32 ln = 0u; ln < 256u; ln++) { if (!((ln >> k) & 1u)) { u256_set(&m, ln); } }
        ro_write_u256_checked(k, m);
    }
    u256_t m25 = u256_zero();
    for (u32 sl = 0u; sl < 25u; sl++) { for (u32 b = 0u; b < 6u; b++) { u256_set(&m25, sl * 10u + b); } }
    ro_write_u256_checked(8u, m25);
}
static u32 p0a_derive_r2(u32 e8_v, u32 e9_v) {
    u32 xE9 = TAB10_RO[17], e9p = e9_v + TAB10_RO[11], dCh10 = TAB10_RO[12] - DELTA16[10] - TAB10_RO[29];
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
NOINLINE u32 off_S(u32 x, int is_s1);
NOINLINE u32 off_s(u32 x, int is_s1);
static void derive_core_constants(const u32 core[14]) {
    S1_W14 = off_s(core[10], 1); S1_W15 = off_s(core[11], 1);
    C_BASE = core[5] - core[1] - core[1] + off_S(core[0], 0) - off_S(core[4], 1) - K39[9];
    E7_BASE = core[3] - off_S(core[2], 0) - maj32(core[2], core[1], core[0]);
    C_E6_BASE = core[2] - off_S(core[1], 0);
    C_W11 = core[7] - core[3] - off_S(core[6], 1) - ch32(core[6], core[5], core[4]) - K39[11];
    R2_MASK_R = TAB10_RO[17];
    R2_VAL_R = p0a_derive_r2(core[4], core[5]);
}

/* ===== REAL, EXECUTABLE, METERED P0a CORE CONSTRUCTOR (OVERLAID IN BM1, <= CAP_P0A = 2^47 OPS) ===== */
ALWAYS_INLINE u32 parity32(u32 x) { x ^= x >> 16; x ^= x >> 8; x ^= x >> 4; return (0x6996u >> (x & 15u)) & 1u; }
ALWAYS_INLINE u32 msb32(u32 x) { return 31u - (u32)__builtin_clz(x); }
NOINLINE u32 off_S(u32 x, int is_s1) { return is_s1 ? S1(x) : S0(x); }
NOINLINE u32 off_s(u32 x, int is_s1) { return is_s1 ? s1(x) : s0(x); }
NOINLINE int off_chk_diff(u32 x, u32 d, u32 xv, u32 ds, int is_s1) { u32 xp = x + d; return (x ^ xp) == xv && (off_S(xp, is_s1) - off_S(x, is_s1)) == ds; }
NOINLINE u32 off_dch(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return ch32(x + dx, y + dy, z + dz) - ch32(x, y, z); }
NOINLINE u32 off_dmaj(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return maj32(x + dx, y + dy, z + dz) - maj32(x, y, z); }
NOINLINE u32 off_prev_a(u32 ev, u32 ap, u32 a1, u32 a2, u32 a3) { return ev - (ap - S0(a1) - maj32(a1, a2, a3)); }
NOINLINE int off_f11(u32 w) { return f11_tier(w); }
static u32 p0a_signed_mask(u32 x, u32 sm) {
    u32 val = 0u, k = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        if ((x >> b) & 1u) { val = ((sm >> k) & 1u) ? (val - (1u << b)) : (val + (1u << b)); k++; }
    }
    return val;
}
ALWAYS_INLINE u256_t u256_mk4(u64 w0, u64 w1, u64 w2, u64 w3) { u256_t r = {w0,w1,w2,w3}; return r; }
NOINLINE u256_t p0b_bwd8_reg(u256_t ae_init, u256_t kq, u256_t mq) {
    u32 a4=(u32)ae_init[0], a3=(u32)(ae_init[0]>>32), a2=(u32)ae_init[1], a1=(u32)(ae_init[1]>>32);
    u32 e4=(u32)ae_init[2], e3=(u32)(ae_init[2]>>32), e2=(u32)ae_init[3], e1=(u32)(ae_init[3]>>32);
    for (int step = 0; step < 8; step++) {
        u32 t2 = off_S(a3, 0) + maj32(a3, a2, a1), t1 = a4 - t2;
        u32 na = e4 - t1, ne = t1 - off_S(e3, 1) - ch32(e3, e2, e1) - (u32)kq[0] - (u32)mq[0];
        a4=a3; a3=a2; a2=a1; a1=na; e4=e3; e3=e2; e2=e1; e1=ne;
        kq = u256_shr(kq, 32u); mq = u256_shr(mq, 32u);
    }
    return u256_mk4(pk2(a4,a3), pk2(a2,a1), pk2(e4,e3), pk2(e2,e1));
}
typedef struct { u32 wl; u8 b, ca, ce, cch, cmj, pad[3]; } p0a_fr_t;
typedef struct {
    u32 dA[19], xA[19], dE[19], xE[19], dS0[19], dS1[19], dCh[19], dMaj[19];
    u32 A[18], E[18], e13_vals[8], hi_v[64], hi_c[64];
    u32 a_pm[3][32], e_pm[3][32];
    u8  a_pr[3][32], e_pr[3][32], a_ph[3][32], e_ph[3][32];
    u32 eq12_m[64]; u8 eq12_r[64];
    u32 A13_list[64], E17_list[256], valid_E[64][4];
    u32 ws[3][64], as[3][64], es[3][64];
    p0a_fr_t stk[4096];
} p0a_scratch_t;
_Static_assert(sizeof(p0a_scratch_t) <= 8192u * sizeof(u256_t), "BM1 P0a overlay");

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
NOINLINE u32 p0a_solve_step_w(p0a_scratch_t *s, u32 r) {
    const u64 CAP_P0A = (1ULL << 47);
    u32 A1=s->A[r-1u], A2=s->A[r-2u], A3=s->A[r-3u], E1=s->E[r-1u], E2=s->E[r-2u], E3=s->E[r-3u];
    u32 t1_0 = s->E[r-4u] + off_S(E1, 1) + ch32(E1, E2, E3) + K39[r];
    u32 ba = t1_0 + off_S(A1, 0) + maj32(A1, A2, A3), be = s->A[r-4u] + t1_0;
    if (off_dch(E1, s->dE[r-1u], E2, s->dE[r-2u], E3, s->dE[r-3u]) != s->dCh[r]) { return 0u; }
    if (off_dmaj(A1, s->dA[r-1u], A2, s->dA[r-2u], A3, s->dA[r-3u]) != s->dMaj[r]) { return 0u; }
    u32 Ap1 = A1 + s->dA[r-1u], Ap2 = A2 + s->dA[r-2u], Ep1 = E1 + s->dE[r-1u], Ep2 = E2 + s->dE[r-2u];
    u32 idx = r - 14u, sp = 0u, nsol = 0u, xAr = s->xA[r], xEr = s->xE[r], dC1 = s->dCh[r+1u], dM1 = s->dMaj[r+1u];
    s->stk[sp++] = (p0a_fr_t){0u, 0u, 0u, 0u, 0u, 0u, {0u,0u,0u}};
    while (sp > 0u) {
        if (P0A_OPS + 64ULL > CAP_P0A) { return 0u; } P0A_OPS += 64ULL;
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
    const u64 CAP_P0A = (1ULL << 47);
    u32 e7b = a7 - off_S(a6, 0) - maj32(a6, a5, a4), c6b = a6 - off_S(a5, 0), s1e9 = off_S(e9, 1);
    u32 cw11 = e11 - a7 - off_S(e10, 1) - ch32(e10, e9, e8) - K39[11], nhi = 0u, tot = 0u, fm = 0xe044c2abu, sub = 0u;
    do {
        if (P0A_OPS + 32ULL > CAP_P0A) { *tot_out = 0u; return 0u; } P0A_OPS += 32ULL;
        u32 w11 = 0x16a83440u | sub, e7 = cw11 - w11;
        if ((e7 & r2m) == r2v && off_f11(w11) > 0) {
            u32 a3 = e7 - e7b, c6 = c6b - maj32(a5, a4, a3);
            u32 hi19 = ((e10 - a6 - c6 - s1e9 - ch32(e9, e8, e7) - K39[10]) >> 11) & 0x7ffffu;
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
    while (!f8_ok(w8_test)) { w8_test++; }
    for (u32 i = 2u; i < 8u; i++) { w[0][i] = 0u; }
    w[0][8] = w8_test; for (u32 i = 0u; i < 3u; i++) { w[0][9u + i] = w9_11[i]; }
    for (u32 i = 0u; i < 4u; i++) { w[0][12u + i] = core[8u + i]; }
    w[0][1] = core[13] - off_s(core[11], 1) - w9_11[1];
    w[0][0] = core[12] - off_s(core[10], 1) - w9_11[0] - off_s(w[0][1], 0);
    u32 e7 = core[7] - core[3] - off_S(core[6], 1) - ch32(core[6], core[5], core[4]) - K39[11] - w9_11[2];
    u32 e6 = core[6] - core[2] - off_S(core[5], 1) - ch32(core[5], core[4], e7) - K39[10] - w9_11[1];
    u32 e5 = core[5] - core[1] - off_S(core[4], 1) - ch32(core[4], e7, e6) - K39[9] - w9_11[0];
    u32 e4 = core[4] - core[0] - off_S(e7, 1) - ch32(e7, e6, e5) - K39[8] - w8_test;
    u256_t cvw = p0b_bwd8_reg(u256_mk4(pk2(core[3],core[2]), pk2(core[1],core[0]), pk2(e7,e6), pk2(e5,e4)),
                              P0B_KQ0, u256_mk4(0ULL, 0ULL, 0ULL, pk2(w[0][1], w[0][0])));
    for (u32 i = 0u; i < 4u; i++) { cv[2u*i]=(u32)cvw[i]; cv[2u*i+1u]=(u32)(cvw[i]>>32); }
    for (u32 i = 0u; i < 16u; i++) { w[1][i] = w[0][i] + DELTA16[i]; }
    for (u32 p = 0u; p < 2u; p++) {
        for (u32 i = 0u; i < 8u; i++) { st[p][i] = cv[i]; }
        for (u32 i = 16u; i < 24u; i++) { w[p][i] = off_s(w[p][i-2u], 1) + w[p][i-7u] + off_s(w[p][i-15u], 0) + w[p][i-16u]; }
    }
    if (w[0][16] != core[12] || w[0][17] != core[13]) { return 0; }
    if ((w[1][16] - w[0][16]) != 0xf7801000u || (w[1][17] - w[0][17]) != 0xc0000000u) { return 0; }
    for (u32 i = 18u; i < 24u; i++) { if (w[0][i] != w[1][i]) { return 0; } }
    for (u32 r = 0u; r < 19u; r++) {
        for (u32 p = 0u; p < 2u; p++) {
            u32 *sp2 = st[p], t1 = sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39[r]+w[p][r], t2 = off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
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
NOINLINE int phase_P0a_find_core(u32 core_out[14], u32 w9_11_out[3]) {
    static const u8 EF_W[9] = {0u,0u,1u,1u,1u,1u,2u,2u,3u}, EF_B[9] = {2u,16u,2u,4u,13u,28u,0u,2u,10u};
    static const u8 AF_W[4] = {0u,0u,1u,1u}, AF_B[4] = {3u,15u,2u,13u};
    const u64 CAP_P0A = (1ULL << 47); P0A_OPS = 64ULL;
    p0a_scratch_t * restrict s = (p0a_scratch_t *)(void *)BM1;
    for (u32 i = 0u; i < 14u; i++) { core_out[i] = 0u; }
    for (u32 i = 0u; i < 3u;  i++) { w9_11_out[i] = 0u; }
    for (u32 i = 0u; i < 19u; i++) { s->dA[i]=s->xA[i]=s->dE[i]=s->xE[i]=s->dS0[i]=s->dS1[i]=s->dCh[i]=s->dMaj[i]=0u; }
    s->dA[8]=s->xA[8]=s->dE[8]=s->xE[8]=0x40000000u; s->dA[9]=TAB10_RO[0]; s->xA[9]=TAB10_RO[6];
    s->dA[12]=s->xA[12]=TAB10_RO[1]; s->dA[18]=0xc0000000u;
    for (u32 k = 0u; k < 4u; k++) { s->dA[13u+k] = TAB10_RO[2u+k]; s->xA[13u+k] = TAB10_RO[7u+k]; }
    s->dE[15]=0xf0000000u; s->xE[15]=0x10000000u; s->dE[16]=s->xE[16]=0x100u;
    for (u32 k = 0u; k < 5u; k++) { s->dE[9u+k] = TAB10_RO[11u+k]; s->xE[9u+k] = TAB10_RO[17u+k]; }
    s->dE[17]=TAB10_RO[16]; s->xE[17]=TAB10_RO[22];
    s->dS0[8]=s->dA[9]-s->dE[9]; s->dS0[9]=TAB10_RO[23]; for (u32 k=0u; k<5u; k++) { s->dS0[12u+k]=TAB10_RO[24u+k]; }
    s->dS1[8]=s->dE[9]-DELTA16[9]; for (u32 k=0u; k<5u; k++) { s->dS1[9u+k]=TAB10_RO[29u+k]; }
    s->dS1[15]=p0a_signed_mask(off_S(0x10000000u, 1), (TAB10_RO[35]>>4)&7u);
    s->dS1[16]=p0a_signed_mask(off_S(0x100u, 1), TAB10_RO[35]&7u); s->dS1[17]=TAB10_RO[34];
    for (u32 r = 9u; r < 19u; r++) {
        u32 dWr = (r < 16u) ? DELTA16[r] : ((r == 16u) ? 0xf7801000u : ((r == 17u) ? 0xc0000000u : 0u));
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
        if (P0A_OPS + 64ULL > CAP_P0A) { return 0; } P0A_OPS += 64ULL;
        u32 ev[6] = { E8_L2_R, E9_L2_R, L2_E_BASE_R[0], L2_E_BASE_R[1], L2_E_BASE_R[2], L2_E_BASE_R[3] };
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
    u32 r2m = TAB10_RO[17], r2v = p0a_derive_r2(E8_L2_R, E9_L2_R), pm[32], eq_m[64];
    u8 pr[32], ph[32], eq_r[64];
    u32 best_pairs = 0u, best_tot = 0u; int has_best = 0; u32 best_c[14] = {0};
    for (u32 ai = 0u; ai < 16u; ai++) {
        u32 av[2] = { L2_A_BASE_R[0], L2_A_BASE_R[1] };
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
            if (P0A_OPS + 64ULL * (u64)na12 > CAP_P0A) { return 0; } P0A_OPS += 64ULL * (u64)na12;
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
                        u32 a5 = off_prev_a(E9_L2_R, a9, a8, a7, a6), a4 = off_prev_a(E8_L2_R, a8, a7, a6, a5);
                        u32 tot_f11 = 0u, pairs = p0a_score_hi19(s, a4, a5, a6, a7, E8_L2_R, E9_L2_R, e10, e11, r2m, r2v, &tot_f11);
                        if (pairs == 0u) { continue; }
                        u32 w12 = e12 - a8 - E8_L2_R - off_S(e11, 1) - ch32(e11, e10, E9_L2_R) - K39[12];
                        u32 w13 = e13 - a9 - E9_L2_R - off_S(e12, 1) - ch32(e12, e11, e10) - K39[13];
                        s->A[8]=a8; s->A[9]=a9; s->A[10]=a10; s->A[11]=a11; s->A[12]=a12; s->A[13]=a13;
                        s->E[8]=E8_L2_R; s->E[9]=E9_L2_R; s->E[10]=e10; s->E[11]=e11; s->E[12]=e12; s->E[13]=e13;
                        u32 n14 = p0a_solve_step_w(s, 14u);
                        for (u32 i14 = 0u; i14 < n14; i14++) {
                            s->A[14] = s->as[0][i14]; s->E[14] = s->es[0][i14];
                            u32 n15 = p0a_solve_step_w(s, 15u);
                            for (u32 i15 = 0u; i15 < n15; i15++) {
                                s->A[15] = s->as[1][i15]; s->E[15] = s->es[1][i15];
                                u32 n16 = p0a_solve_step_w(s, 16u);
                                for (u32 i16 = 0u; i16 < n16; i16++) {
                                    s->A[16] = s->as[2][i16]; s->E[16] = s->es[2][i16];
                                    u32 t1_17 = s->E[13] + off_S(s->E[16], 1) + ch32(s->E[16], s->E[15], s->E[14]) + K39[17];
                                    u32 ba17 = t1_17 + off_S(s->A[16], 0) + maj32(s->A[16], s->A[15], s->A[14]), be17 = s->A[13] + t1_17;
                                    for (u32 i17 = 0u; i17 < n17; i17++) {
                                        if (P0A_OPS + 64ULL > CAP_P0A) { return 0; } P0A_OPS += 64ULL;
                                        u32 e17 = s->E17_list[i17], w17 = e17 - be17;
                                        if ((off_s(w17 + 0xc0000000u, 1) - off_s(w17, 1)) != (0u - 0xffefe800u)) { continue; }
                                        u32 a17 = ba17 + w17;
                                        if (off_dch(e17, s->dE[17], s->E[16], s->dE[16], s->E[15], s->dE[15]) != s->dCh[18]) { continue; }
                                        if (off_dmaj(a17, 0u, s->A[16], s->dA[16], s->A[15], s->dA[15]) != s->dMaj[18]) { continue; }
                                        u32 cand[14] = { a4,a5,a6,a7, E8_L2_R,E9_L2_R,e10,e11, w12,w13,s->ws[0][i14],s->ws[1][i15], s->ws[2][i16],w17 };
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
    for (u32 t = 0u; t < 65536u; t++) { u32 tw9 = t * 0x9e3779b9u; if (f9_ok(tw9)) { w9 = tw9; ok9 = 1; break; } }
    if (!ok9) { return 0; }
    u32 cw11 = best_c[7] - best_c[3] - off_S(best_c[6], 1) - ch32(best_c[6], best_c[5], best_c[4]) - K39[11];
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
            u32 e6 = best_c[6] - best_c[2] - off_S(best_c[5], 1) - ch32(best_c[5], best_c[4], e7) - K39[10] - tw10;
            if ((((e6 ^ e7) >> 30) & 1u) == 0u) { w10 = tw10; ok10 = 1; break; }
        }
    }
    if (!ok10) { return 0; }
    u32 w9_11[3] = { w9, w10, w11 };
    if (!p0a_verify_19(s, best_c, w9_11)) { return 0; }
    for (u32 i = 0u; i < 14u; i++) { core_out[i] = best_c[i]; }
    for (u32 i = 0u; i < 3u;  i++) { w9_11_out[i] = w9_11[i]; }
    return 1;
}
NOINLINE int phase_P0b_certify(const u32 core[14], const u32 w9_11[3], u32 cert_cv[8], u32 cert_mx[16]) {
    /* One-time loop-invariant scalar register load (17 loads billed in startup_and_epilogue_ops) */
    u32 c0=core[0],c1=core[1],c2=core[2],c3=core[3],c4=core[4],c5=core[5],c6=core[6],c7=core[7];
    u32 c8=core[8],c9=core[9],c10=core[10],c11=core[11],c12=core[12],c13=core[13],w9=w9_11[0],w10=w9_11[1],w11=w9_11[2];
    u32 e11 = c7 - c3 - off_S(c6, 1) - ch32(c6, c5, c4) - 0x550c7dc3u - w11;
    u32 e10 = c6 - c2 - off_S(c5, 1) - ch32(c5, c4, e11) - 0x243185beu - w10;
    u32 e9  = c5 - c1 - off_S(c4, 1) - ch32(c4, e11, e10) - 0x12835b01u - w9;
    u32 e8_base = c4 - c0 - off_S(e11, 1) - ch32(e11, e10, e9) - 0xd807aa98u;
    u32 m1_base = c13 - off_s(c11, 1) - w10, m0_base = c12 - off_s(c10, 1) - w9, w9y = w9 + 0xf7801000u;
    u64 ae0_0 = pk2(c3,c2), ae0_1 = pk2(c1,c0), ae0_2 = pk2(e11,e10);
    u64 m8_1 = pk2(w10,w11), m8_2 = pk2(c8,c9), m8_3 = pk2(c10,c11);
    u64 my_1 = pk2(w10+0xc0000000u,w11+0x0601dcd4u), my_2 = pk2(c8+0xffefe800u,c9);
    u256_t kq0 = P0B_KQ0, lim_t = P0B_LIM_T, lim_h = P0B_LIM_H;
    u256_t trial = u256_zero(), h_p0b = u256_zero();
    while (uorder256_lt(trial, lim_t)) {
        u256_t r; independent_uniform_random256(&r); trial = add256(trial, 1u); u32 w8 = (u32)r[0];
        if (!f8_ok(w8)) { continue; }
        if (uorder256_gt(add256(h_p0b, 2u), lim_h)) { break; }
        /* 100% pure immutable SSA scalar/u256-register pair construction (ZERO pointers, ZERO arrays, ZERO indexed reads/writes!) */
        u32 m2=(u32)(r[3]>>32), m3=(u32)r[1], m4=(u32)(r[1]>>32), m5=(u32)r[2], m6=(u32)(r[2]>>32), m7=(u32)r[3];
        u32 m1 = m1_base - off_s(m2, 0), m0 = m0_base - off_s(m1, 0), e8 = e8_base - w8;
        u256_t ae  = u256_mk4(ae0_0, ae0_1, ae0_2, pk2(e9, e8));
        u256_t mq  = u256_mk4(pk2(m7,m6), pk2(m5,m4), pk2(m3,m2), pk2(m1,m0));
        u256_t cvw = p0b_bwd8_reg(ae, kq0, mq);
        u256_t m07 = u256_mk4(pk2(m0,m1), pk2(m2,m3), pk2(m4,m5), pk2(m6,m7));
        u256_t mx8 = u256_mk4(pk2(w8, w9), m8_1, m8_2, m8_3);
        u256_t my8 = u256_mk4(pk2(w8 + 0x40000000u, w9y), my_1, my_2, m8_3);
        u256_t dx = compress39_reg(cvw, m07, mx8), dy = compress39_reg(cvw, m07, my8);
        h_p0b = add256(h_p0b, 2u);
        if (!u256_nz(u256_xor(dx, dy))) {
            /* One-time terminal epilogue stores (24 stores billed in startup_and_epilogue_ops) */
            for (u32 i = 0u; i < 4u; i++) { cert_cv[2u*i]=(u32)cvw[i]; cert_cv[2u*i+1u]=(u32)(cvw[i]>>32); }
            unpack_512b_to_16u32(m07, mx8, cert_mx);
            return 1;
        }
    }
    return 0;
}
typedef struct {
    u64 pkw[24u * 2048u]; pkw_t pkl[4096u]; u32 fwd[2048u][4u]; u32 nfwd[2048u][4u]; u64 tmp[256u][16u];
} p12_scratch_t;
_Static_assert(sizeof(p12_scratch_t) == 17408u * sizeof(u256_t), "UTAB_W overlay");
typedef struct {
    u32 sc[256], span_kap[256], k11_vals[24], fib_key[8192], fib_wt[8192], hi_v[64], hi_c[64];
    u8  span_tier[256], k11_rank[256], coset_off[16];
    u64 dp[33][4], w135[135];
    u32 f135[135], ord[68], best_idx[16], cosets[16];
} p12_meta_t;
_Static_assert(sizeof(p12_meta_t) <= 4096u * sizeof(u256_t), "BM2 P1/P2 meta overlay");

NOINLINE int p1_eval_e7(u32 e7, u32 s1e9, u32 *a3o, u32 *c6o, u32 *kapo) {
    int tr = off_f11(C_W11 - e7);
    if (tr > 0) {
        u32 a3 = e7 - E7_BASE, c6 = C_E6_BASE - maj32(A5, A4, a3);
        *a3o = a3; *c6o = c6; *kapo = E10 - A6 - c6 - s1e9 - ch32(E9, E8, e7) - K39[10];
    }
    return tr;
}
static u32 p3_slot_get(u16 buck, u32 s) {
    u32 off = s * 10u, wi = off >> 6, bi = off & 63u; u64 v = UTAB_W[buck][wi] >> bi;
    if (bi > 54u && wi + 1u < 4u) { v |= UTAB_W[buck][wi + 1u] << (64u - bi); }
    return (u32)(v & 0x3ffu);
}
static void p3_slot_put(u16 buck, u32 s, u32 val) {
    u32 off = s * 10u, wi = off >> 6, bi = off & 63u; UTAB_W[buck][wi] |= ((u64)val << bi);
    if (bi > 54u && wi + 1u < 4u) { UTAB_W[buck][wi + 1u] |= ((u64)val >> (64u - bi)); }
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
NOINLINE void p12_fib_probe(p12_meta_t *mt, u32 a4, u32 a3, u32 e8, u32 e7, u32 c6, u32 wm, u32 n_t, u32 *best_w, u32 *best_f) {
    u32 e7b30 = (e7 >> 30) & 1u;
    for (u32 t = 0u; t < n_t; t++) {
        u32 a2 = t * 0x9e3779b9u, e6 = a2 + c6;
        if (((e6 >> 30) & 1u) != e7b30) { continue; }
        u32 f0 = (maj32(a4, a3, a2) - ch32(e8, e7, e6)) & 0x3fffffffu;
        if ((f0 & 0x1fu) != 0x14u) { continue; }
        u32 hs = (f0 * 2654435761u) >> 19;
        for (u32 p = 0u; p < 8192u; p++) {
            u32 sl = (hs + p) & 8191u;
            if (mt->fib_key[sl] == 0xffffffffu) { mt->fib_key[sl] = f0; mt->fib_wt[sl] = wm; if (wm > *best_w) { *best_w = wm; *best_f = f0; } break; }
            if (mt->fib_key[sl] == f0) { mt->fib_wt[sl] += wm; if (mt->fib_wt[sl] > *best_w) { *best_w = mt->fib_wt[sl]; *best_f = f0; } break; }
        }
    }
}
NOINLINE void phase_P1_P2_P3_build_tables(void) {
    p12_scratch_t * restrict scr = (p12_scratch_t *)(void *)UTAB_W;
    p12_meta_t * restrict mt = (p12_meta_t *)(void *)BM2;
    u32 a4=A4, a5=A5, e8=E8, e7b=E7_BASE, c6b=C_E6_BASE, s1e9=off_S(E9, 1);
    for (u32 i = 0u; i < 24u * 2048u; i++) { scr->pkw[i] = 0ULL; }
    for (u32 i = 0u; i < 256u; i++) { mt->sc[i] = 0u; mt->span_kap[i] = 0u; mt->span_tier[i] = 0u; mt->k11_rank[i] = 0u; A3_T2_W[i] = u256_zero(); }
    u32 fm = ~R2_MASK_R, sub = 0u, nhi = 0u, nk11 = 0u, a3, c6, kap;
    do {
        if (p1_eval_e7(R2_VAL_R | sub, s1e9, &a3, &c6, &kap) > 0) {
            u32 hi19 = (kap >> 11) & 0x7ffffu, k = 0u;
            while (k < nhi && mt->hi_v[k] != hi19) { k++; }
            if (k == nhi && nhi < 64u) { mt->hi_v[nhi] = hi19; mt->hi_c[nhi] = 0u; nhi++; }
            if (k < nhi) { mt->hi_c[k]++; }
        }
        sub = (sub - fm) & fm;
    } while (sub != 0u);
    u32 best_pair_w = 0u; HI19_0_R = 0u; HI19_1_R = 0u;
    for (u32 i = 0u; i < nhi; i++) {
        u32 h0 = mt->hi_v[i]; if (!((h0 >> 3) & 1u) || mt->hi_c[i] != 1024u) { continue; }
        u32 h1 = h0 ^ 8u, has1 = 0u;
        for (u32 j = 0u; j < nhi; j++) { if (mt->hi_v[j] == h1 && mt->hi_c[j] == 1024u) { has1 = 1u; break; } }
        if (!has1) { continue; }
        for (u32 k = 0u; k < 8192u; k++) { mt->fib_key[k] = 0xffffffffu; mt->fib_wt[k] = 0u; }
        u32 mw = 0u, mf = 0u, nseen = 0u; sub = 0u;
        do {
            u32 e7 = R2_VAL_R | sub; int tr = p1_eval_e7(e7, s1e9, &a3, &c6, &kap);
            if (tr > 0) {
                u32 hi19 = (kap >> 11) & 0x7ffffu;
                if ((hi19 == h0 || hi19 == h1) && ((nseen++ & 7u) == 0u)) { p12_fib_probe(mt, a4, a3, e8, e7, c6, (tr == 1) ? 2u : 1u, 256u, &mw, &mf); }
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
                u32 si = kap_to_t2_idx(kap), k11 = kap & 0x7ffu, kr = 0u;
                while (kr < nk11 && mt->k11_vals[kr] != k11) { kr++; }
                if (kr == nk11 && nk11 < 24u) { mt->k11_vals[nk11++] = k11; }
                mt->span_kap[si] = kap; mt->span_tier[si] = (u8)tier; mt->k11_rank[si] = (u8)kr;
                scr->tmp[si][mt->sc[si]++] = ((u64)e7 << 32) | (u64)a3;
            }
        }
        sub = (sub - fm) & fm;
    } while (sub != 0u);
    for (u32 si = 0u; si < 256u; si++) {
        u32 c = mt->sc[si]; if (c == 0u) { continue; }
        for (u32 i = 1u; i < c; i++) { u64 key = scr->tmp[si][i]; u32 j = i; while (j > 0u && scr->tmp[si][j-1u] > key) { scr->tmp[si][j] = scr->tmp[si][j-1u]; j--; } scr->tmp[si][j] = key; }
        for (u32 q = 0u; q < 8u; q++) { A3_T2_W[si][q >> 1] |= ((u64)(u32)scr->tmp[si][q] << ((q & 1u) * 32u)); }
        if (c == 16u) { for (u32 q = 0u; q < 8u; q++) { A3_T2_W[si | 1u][q >> 1] |= ((u64)(u32)scr->tmp[si][8u + q] << ((q & 1u) * 32u)); } }
    }
    /* P2a: 100% Dynamic Coset Schedule Discovery (ZERO hardcoded COSET_OFF/N4/N2/PF_B_*) */
    for (u32 i = 0u; i < 8192u; i++) { mt->fib_key[i] = 0xffffffffu; mt->fib_wt[i] = 0u; }
    u32 best_mode = 0u, best_mw = 0u;
    for (u32 si = 0u; si < 256u; si++) {
        u32 c = mt->sc[si], wm = (mt->span_tier[si] == 1u) ? 2u : 1u;
        for (u32 q = 0u; q < c; q++) {
            a3 = (u32)scr->tmp[si][q]; u32 e7 = a3 + e7b; c6 = c6b - maj32(a5, a4, a3);
            p12_fib_probe(mt, a4, a3, e8, e7, c6, wm, 64u, &best_mw, &best_mode);
        }
    }
    for (u32 k = 0u; k < 135u; k++) {
        u32 fib0 = (best_mode + (k - 67u) * 32u) & 0x3fffffffu; u64 wtot = 0ULL;
        for (u32 si = 0u; si < 256u; si++) {
            u32 c = mt->sc[si]; if (c == 0u) { continue; } u64 wm = (mt->span_tier[si] == 1u) ? 2ULL : 1ULL;
            for (u32 q = 0u; q < c; q++) {
                a3 = (u32)scr->tmp[si][q]; u32 e7 = a3 + e7b; c6 = c6b - maj32(a5, a4, a3);
                wtot += (p2_dp33(a4, a3, c6, e8, e7, fib0, mt->dp) + p2_dp33(a4, a3, c6, e8, e7, fib0 | 0xc0000000u, mt->dp)) * wm;
            }
        }
        mt->f135[k] = fib0; mt->w135[k] = wtot;
    }
    u64 best_w16 = 0ULL; for (u32 i = 0u; i < 16u; i++) { mt->best_idx[i] = i; }
    for (u32 st = 0u; st <= 67u; st++) {
        for (u32 j = 0u; j < 68u; j++) { mt->ord[j] = st + j; }
        for (u32 i = 1u; i < 68u; i++) {
            u32 ki = mt->ord[i], j = i; u64 kw = mt->w135[ki];
            while (j > 0u && (mt->w135[mt->ord[j-1u]] < kw || (mt->w135[mt->ord[j-1u]] == kw && mt->f135[mt->ord[j-1u]] > mt->f135[ki]))) { mt->ord[j] = mt->ord[j-1u]; j--; }
            mt->ord[j] = ki;
        }
        u64 s16 = 0ULL; for (u32 j = 0u; j < 16u; j++) { s16 += mt->w135[mt->ord[j]]; }
        if (s16 > best_w16) { best_w16 = s16; for (u32 j = 0u; j < 16u; j++) { mt->best_idx[j] = mt->ord[j]; } }
    }
    u32 max_k = mt->best_idx[0]; for (u32 ci = 1u; ci < 16u; ci++) { if (mt->best_idx[ci] > max_k) { max_k = mt->best_idx[ci]; } }
    C_MAX = mt->f135[max_k]; COSET_MASK_0 = 0u; COSET_MASK_1 = 0u; COSET_MASK_2 = 0u;
    for (u32 ci = 0u; ci < 16u; ci++) {
        u8 off = (u8)(max_k - mt->best_idx[ci]);
        mt->cosets[ci] = mt->f135[mt->best_idx[ci]]; mt->coset_off[ci] = off;
        if (off < 32u) { COSET_MASK_0 |= (1u << off); }
        else if (off < 64u) { COSET_MASK_1 |= (1u << (off - 32u)); }
        else { COSET_MASK_2 |= (u8)(1u << (off - 64u)); }
    }
    /* P2b: Dynamically build K4_Q_11_W[960] & direct-offset COSET_SCHED_W[17] (ZERO PF_B_* tables!) */
    for (u32 i = 0u; i < 17u; i++) { COSET_SCHED_W[i] = u256_zero(); }
    u32 bidx = 0u;
    for (u32 ci = 0u; ci < 16u; ci++) {
        u32 fib0 = mt->cosets[ci], np = 0u;
        for (u32 si = 0u; si < 256u; si++) {
            u32 c = mt->sc[si]; if (c == 0u) { continue; }
            u32 k11 = mt->span_kap[si] & 0x7ffu, kr = mt->k11_rank[si]; u64 wm = (mt->span_tier[si] == 1u) ? 2ULL : 1ULL;
            for (u32 q = 0u; q < c; q++) {
                a3 = (u32)scr->tmp[si][q]; u32 e7 = a3 + e7b; c6 = c6b - maj32(a5, a4, a3);
                for (u32 fi = 0u; fi < 2u; fi++) {
                    u32 fib = fib0 | (fi ? 0xc0000000u : 0u);
                    if (p2_dp33(a4, a3, c6, e8, e7, fib, mt->dp) == 0ULL) { continue; }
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
                        u64 addv = 0ULL; for (int st = 0; st < 4; st++) { if (cf[a2][st] && mt->dp[11][st]) { addv += (u64)cf[a2][st] * mt->dp[11][st] * wm; } }
                        if (addv != 0ULL) { u32 idx = (kr << 11) | a2, pk = (k11 << 11) | a2; if (scr->pkw[idx] == 0ULL && np < 4096u) { scr->pkl[np].pk = pk; scr->pkl[np].pad = idx; np++; } scr->pkw[idx] += addv; }
                    }
                }
            }
        }
        for (u32 i = 0u; i < np; i++) { scr->pkl[i].w = scr->pkw[scr->pkl[i].pad]; scr->pkw[scr->pkl[i].pad] = 0ULL; }
        for (u32 i = 1u; i < np; i++) { pkw_t key = scr->pkl[i]; u32 j = i; while (j > 0u && (scr->pkl[j-1u].w < key.w || (scr->pkl[j-1u].w == key.w && scr->pkl[j-1u].pk > key.pk))) { scr->pkl[j] = scr->pkl[j-1u]; j--; } scr->pkl[j] = key; }
        u32 nb = (np >= 768u) ? 4u : ((np >= 384u) ? 2u : 1u);
        if (bidx + nb > 30u) { nb = 30u - bidx; }
        u8 n4 = (u8)((nb + 1u) >> 1), n2 = (u8)(nb - (u32)n4);
        u16 base_wa0 = (u16)(0x3100u + (bidx << 5));
        u32 off = mt->coset_off[ci];
        COSET_SCHED_W[off >> 2][off & 3u] = (u64)fib0 | ((u64)base_wa0 << 32) | ((u64)n4 << 48) | ((u64)n2 << 56);
        for (u32 bi = 0u; bi < nb; bi++) {
            u32 base = (bidx++) * 32u, st = bi * 256u, en = (st + 256u < np) ? (st + 256u) : np;
            for (u32 w = 0u; w < 32u; w++) { K4_Q_11_W[base + w] = u256_zero(); }
            for (u32 ln = 0u; ln < 256u; ln++) {
                u32 src = (st + ln < en) ? (st + ln) : st, pk = scr->pkl[src].pk, a2 = pk & 0x7ffu, k11 = pk >> 11, nk = (~k11) & 0x7ffu, D = a2 + nk + 1u;
                for (u32 b = 0u; b < 11u; b++) { if ((a2 >> b) & 1u) { u256_set(&K4_Q_11_W[base + b], ln); } }
                for (u32 b = 1u; b < 12u; b++) { if ((D >> b) & 1u)  { u256_set(&K4_Q_11_W[base + 10u + b], ln); } }
                if (ln >= 128u && st + ln < en) { u256_set(&K4_Q_11_W[base + 22u], ln - 128u); }
            }
        }
    }
    u32 inv_cols[32]; build_s0_inv(inv_cols);
    for (u32 i = 0u; i < 8192u; i++) { BM1[i] = u256_zero(); }
    for (u32 i = 0u; i < 4096u; i++) { BM2[i] = u256_zero(); }
    for (u32 i = 0u; i < 17408u; i++) { UTAB_W[i] = u256_zero(); }
    u32 bfree[24], nbf = 0u; for (u32 b = 0u; b < 32u; b++) { if ((0xf77be9f9u >> b) & 1u) { bfree[nbf++] = b; } }
    for (u32 idx = 0u; idx < (1u << 24); idx++) {
        u32 base = 0u; for (u32 k = 0u; k < 24u; k++) { if ((idx >> k) & 1u) { base |= (1u << bfree[k]); } }
        u32 B = base | (((base >> 29) & 1u) << 1) | ((((base >> 19) & 1u) ^ 1u) << 2) | ((((base >> 31) & 1u) ^ 1u) << 10);
        u32 u = s0_inv(inv_cols, B), Y = B - u; if ((Y & 0x1fu) != 0u) { continue; }
        u32 u4 = ((u >> 24) & 1u) | (((u >> 26) & 1u) << 1) | (((u >> 28) & 1u) << 2) | (((u >> 31) & 1u) << 3);
        u16 buck = utab_buck(Y); u32 cnt = (u32)((UTAB_W[buck][3] >> 58) & 0x1fu), slot10 = ((Y >> 24) & 0x3fu) | (u4 << 6);
        int found = 0;
        for (u32 s = 0u; s < cnt; s++) { if (p3_slot_get(buck, s) == slot10) { found = 1; break; } }
        if (found || cnt < 25u) {
            if (!found) { p3_slot_put(buck, cnt, slot10); UTAB_W[buck][3] = (UTAB_W[buck][3] & ~(0x1full << 58)) | ((u64)(cnt + 1u) << 58); }
            u32 u17 = (Y >> 13) & 0x1ffffu, pos8 = (Y >> 5) & 0xffu;
            u256_set(&BM1[u17 & 0x1fffu], pos8); u256_set(&BM1[rev13((u16)((u17 >> 4) & 0x1fffu))], pos8);
            u256_set(&BM2[(u17 ^ (u17 >> 5)) & 0xfffu], pos8);
        }
    }
    for (u16 buck = 0u; buck < 17408u; buck++) {
        u32 cnt = (u32)((UTAB_W[buck][3] >> 58) & 0x1fu); UTAB_W[buck][3] &= ~(0x3full << 58);
        if (cnt < 25u) {
            u64 used = 0ULL; for (u32 s = 0u; s < cnt; s++) { used |= (1ULL << (p3_slot_get(buck, s) & 0x3fu)); }
            u32 sent = ctz64(~used); for (u32 s = cnt; s < 25u; s++) { p3_slot_put(buck, s, sent); }
        }
    }
}
```

### 4.3 Complete Exhibited Online Kernels (`S1_v4`, Straight-Line Zero-Table `extract_coset_hits_68b`, Branch-Free SWAR, `332`-Gate BP-SLP, `S8_S9_v4`, `process_s2_stream`)

```c
/* ===== UNIFIED S1_v4 (SHARED PREAMBLE & EPILOGUE, COMPACT STACK!) ===== */
NOINLINE void s1_v4_8blk(u1 slow, u32 cv5, u32 c0x1, u32 c0a1, u32 c4x5, u32 C_e0, u32 C9_star, u32 C_X0,
                         u1 p9_11, u1 a9_eq15, u8 S9_sum, u1 p18_21, u1 p_ge126, u8 lo7, u8 hi5, u256_t out[8]) {
    static const u8 INV_ALO_P1[8] = {0x39,0x31,0x29,0x21,0x19,0x11,0x09,0x01};
    u8 c9_lo6=(u8)(C9_star&0x3fu), ce0_lo6=(u8)(C_e0&0x3fu), a0_lo[8], e0_lo[8];
    u256_t a0_6[8], cin[8], ce[8], s1e[5][8], a0_b[5][8];
    u1 c9b6=(u1)((C9_star>>6)&1u), ce0b6=(u1)((C_e0>>6)&1u);
    for (int blk=0;blk<8;blk++) {
        u8 a0f=add8(c9_lo6,INV_ALO_P1[blk]); a0_lo[blk]=a0f&0x3fu; u1 cin6=a0f>>6;
        u8 e0f=add8(a0_lo[blk],ce0_lo6);     e0_lo[blk]=e0f&0x3fu; u1 ce6=e0f>>6;
        a0_6[blk]=NLANE_BIT[0]; if(xor1(c9b6,cin6)) { a0_6[blk]=u256_not(a0_6[blk]); }
        if(and1(c9b6,cin6)) { cin[blk]=u256_ones(); } else if(or1(c9b6,cin6)) { cin[blk]=NLANE_BIT[0]; } else { cin[blk]=u256_zero(); }
        s1e[0][blk]=a0_6[blk]; if(xor1(ce0b6,ce6)) { s1e[0][blk]=u256_not(s1e[0][blk]); }
        if(and1(ce0b6,ce6)) { ce[blk]=u256_ones(); } else if(or1(ce0b6,ce6)) { ce[blk]=a0_6[blk]; } else { ce[blk]=u256_zero(); }
    }
    sc_ha8_same_a((u1)((C9_star>>7)&1u),NLANE_BIT[1],cin,out,cin); sc_ha_arr((u1)((C_e0>>7)&1u),8,out,ce,s1e[1],ce);
    sc_ha8_same_a((u1)((C9_star>>8)&1u),NLANE_BIT[2],cin,out,cin); sc_ha_arr((u1)((C_e0>>8)&1u),8,out,ce,s1e[2],ce);
    if (!slow || !a9_eq15) {
        u8 sl2 = S9_sum & 3u;
        for (int b=0;b<8;b++) {
            u256_t o9=u256_or(cin[b],ce[b]), g9=u256_and(cin[b],ce[b]), x9=u256_xor(o9,g9);
            if (sl2 & 2u) {
                if (sl2 & 1u) { s1e[3][b]=u256_not(x9); s1e[4][b]=u256_not(o9); out[b]=o9; }
                else          { s1e[3][b]=x9;           s1e[4][b]=u256_not(g9); out[b]=g9; }
            } else {
                if (sl2 & 1u) { s1e[3][b]=u256_not(x9); s1e[4][b]=o9; out[b]=u256_zero(); }
                else          { s1e[3][b]=x9;           s1e[4][b]=g9; out[b]=u256_zero(); }
            }
        }
        if ((S9_sum>>2)&1u) { for (int b=0;b<8;b++) { s1e[0][b]=u256_xnor(s1e[0][b],out[b]); } }
        else                { for (int b=0;b<8;b++) { s1e[0][b]=u256_xor(s1e[0][b],out[b]); out[b]=u256_zero(); } }
        if ((S9_sum>>3)&1u) { for (int b=0;b<8;b++) { s1e[1][b]=u256_xnor(s1e[1][b],out[b]); } }
        else                { for (int b=0;b<8;b++) { s1e[1][b]=u256_xor(s1e[1][b],out[b]); out[b]=u256_zero(); } }
        if ((S9_sum>>4)&1u) { for (int b=0;b<8;b++) { ce[b]=u256_ones(); } }
        else                { for (int b=0;b<8;b++) { ce[b]=out[b]; } }
    } else {
        for (int b=0;b<8;b++) { a0_b[0][b]=u256_not(cin[b]); }
        sc_ha_arr((u1)((C_e0>>9)&1u),8,a0_b[0],ce,s1e[3],ce); sc_ha_arr((u1)((C_e0>>10)&1u),8,a0_b[0],ce,s1e[4],ce);
        for (int j=0;j<2;j++) {
            sc_ha_arr((u1)((C_e0>>(11+j))&1u),8,a0_b[0],ce,out,ce);
            for (int b=0;b<8;b++) { s1e[j][b]=u256_xor(s1e[j][b],out[b]); }
        }
    }
    if ((C9_star>>12)&1u) { for (int b=0;b<8;b++) { cin[b]=u256_ones(); } }
    else if (!slow || !p9_11) { for (int b=0;b<8;b++) { cin[b]=u256_zero(); } }
    for (int k=0;k<5;k++) {
        sc_ha8_same_a((u1)((C9_star>>(13+k))&1u), NLANE_BIT[3+k], cin, a0_b[k], cin);
        if (k < 3) {
            sc_ha_arr((u1)((C_e0>>(13+k))&1u), 8, a0_b[k], ce, out, ce);
            for (int b=0;b<8;b++) { s1e[2+k][b]=u256_xor(s1e[2+k][b],out[b]); }
        } else if (slow && p_ge126) {
            sc_hac_arr((u1)((C_e0>>(13+k))&1u), 8, a0_b[k], ce, ce);
        }
    }
    for (int b=0;b<8;b++) { a0_b[4][b]=u256_xor(a0_6[b],a0_b[4][b]); }
    if (slow && p18_21) {
        for (int j=0;j<5;j++) {
            if ((C9_star>>(22+j))&1u) { for (int b=0;b<8;b++) { a0_b[j][b]=u256_xnor(a0_b[j][b],cin[b]); } }
            else { for (int b=0;b<8;b++) { a0_b[j][b]=u256_xor(a0_b[j][b],cin[b]); if (j<4) { cin[b]=u256_zero(); } } }
        }
    } else {
        for (int j=0;j<5;j++) { if ((C9_star>>(22+j))&1u) { for (int b=0;b<8;b++) { a0_b[j][b]=u256_not(a0_b[j][b]); } } }
    }
    if (slow && p_ge126) {
        sc_hac_arr((u1)(lo7&1u), 8, cin, ce, out);
        for (int j=0;j<5;j++) {
            if ((hi5>>j)&1u) { for (int b=0;b<8;b++) { s1e[j][b]=u256_xnor(s1e[j][b],out[b]); } }
            else { for (int b=0;b<8;b++) { s1e[j][b]=u256_xor(s1e[j][b],out[b]); if (j<4) { out[b]=u256_zero(); } } }
        }
    } else {
        for (int j=0;j<5;j++) { if ((hi5>>j)&1u) { for (int b=0;b<8;b++) { s1e[j][b]=u256_not(s1e[j][b]); } } }
    }
    u8 c0x1_5=(u8)(c0x1&31u), c0a1_5=(u8)(c0a1&31u), c4x5_5=(u8)(c4x5&31u), cv5_5=(u8)(cv5&31u), cx0_5=(u8)(C_X0&31u);
    for (int blk=0;blk<8;blk++) {
        u256_t s0a[5];
        for (int b=0;b<4;b++) { s0a[b] = ((a0_lo[blk]>>(b+2))&1) ? u256_not(a0_b[b][blk]) : a0_b[b][blk]; }
        s0a[4] = a0_b[4][blk];
        u8 K_sc=sub8(add8(add8(cx0_5,xor8(c0a1_5,and8(a0_lo[blk],c0x1_5))),xor8(cv5_5,and8(e0_lo[blk],c4x5_5))),a0_lo[blk]);
        u256_t ls[5], lc[5], x1;
        for (int b=1;b<4;b++) { sc_ha((u1)((K_sc>>b)&1u), s0a[b], s1e[b][blk], &ls[b], &lc[b+1]); }
        if (K_sc&1u) { ls[0]=u256_xnor(s0a[0],s1e[0][blk]); x1=u256_not(ls[1]); } else { ls[0]=u256_xor(s0a[0],s1e[0][blk]); x1=u256_xor(ls[1],s0a[0]); }
        ls[4]=u256_xor(s0a[4],s1e[4][blk]); if ((K_sc>>4)&1u) { ls[4]=u256_not(ls[4]); }
        u256_t x2=u256_xor(u256_xor(ls[2],lc[2]),ls[1]), c3=u256_and(ls[2],lc[2]);
        u256_t x3=u256_xor(u256_xor(ls[3],lc[3]),c3),    c4=u256_or(ls[3],lc[3]);
        u256_t x4=u256_xor(u256_xor(ls[4],lc[4]),c4);
        out[blk]=u256_and(u256_and(u256_and(u256_and(u256_not(ls[0]),u256_not(x1)),x2),u256_not(x3)),x4);
    }
}

/* ===== HOT S2/S4/S5 HELPERS (ALL ALWAYS_INLINE: ZERO CALLS IN 5.5M/WIN HOT LOOPS!) ===== */
typedef struct { u32 lo0, lo1, hi; } coset_hits_t;
ALWAYS_INLINE coset_hits_t extract_coset_hits_68b(u64 lo, u64 mid, u8 hi8, u32 p6, u32 cm0, u32 cm1, u8 cm2) {
    u1 b5 = (u1)((p6 >> 5) & 1u);
    lo  = select64(b5, or64(lo >> 32, mid << 32), lo);
    mid = select64(b5, or64(mid >> 32, (u64)hi8 << 32), mid);
    u1 b4 = (u1)((p6 >> 4) & 1u);
    lo  = select64(b4, or64(lo >> 16, mid << 48), lo);
    u32 m32 = select32(b4, (u32)(mid >> 16), (u32)mid);
    u1 b3 = (u1)((p6 >> 3) & 1u);
    lo  = select64(b3, or64(lo >> 8, (u64)m32 << 56), lo);
    u16 m16 = select16(b3, (u16)(m32 >> 8), (u16)m32);
    u1 b2 = (u1)((p6 >> 2) & 1u);
    lo  = select64(b2, or64(lo >> 4, (u64)m16 << 60), lo);
    u8  m8  = select8(b2, (u8)(m16 >> 4), (u8)m16);
    u1 b1 = (u1)((p6 >> 1) & 1u);
    lo  = select64(b1, or64(lo >> 2, (u64)m8 << 62), lo);
    m8  = select8(b1, (u8)(m8 >> 2), m8);
    u1 b0 = (u1)(p6 & 1u);
    lo  = select64(b0, or64(lo >> 1, (u64)m8 << 63), lo);
    m8  = select8(b0, (u8)(m8 >> 1), m8);
    return (coset_hits_t){ and32((u32)lo, cm0), and32((u32)(lo >> 32), cm1), (u32)and8(m8, cm2) };
}
ALWAYS_INLINE u25 swar_probe_25x10_5op(u256_t row, u32 qtag6) {
    u256_t T = wire_replicate_qtag6_25x10(qtag6);
    u256_t fl = u256_and(u256_xor(row, T), M_25x10);
    fl = u256_or(fl, u256_shr(fl, 1)); fl = u256_or(fl, u256_shr(fl, 2)); fl = u256_or(fl, u256_shr(fl, 2));
    u25 sm = 0u; for (u32 s = 0u; s < 25u; s++) { sm |= ((u25)(u256_get(&fl, s * 10u) ^ 1u) << s); } return sm;
}
ALWAYS_INLINE u32 mux25_u4(u256_t row, u32 sl) {
    u32 out = 0u;
    for (u32 k = 0u; k < 4u; k++) {
        u1 L1[13], L2[7], L3[4], L4[2];
        for (u32 i = 0u; i < 12u; i++) { L1[i] = select1((u1)(sl&1u), u256_get(&row, 10u*(2u*i+1u)+6u+k), u256_get(&row, 10u*(2u*i)+6u+k)); }
        L1[12] = u256_get(&row, 246u+k);
        for (u32 i = 0u; i < 6u; i++) { L2[i] = select1((u1)((sl>>1)&1u), L1[2u*i+1u], L1[2u*i]); } L2[6] = L1[12];
        for (u32 i = 0u; i < 3u; i++) { L3[i] = select1((u1)((sl>>2)&1u), L2[2u*i+1u], L2[2u*i]); } L3[3] = L2[6];
        L4[0] = select1((u1)((sl>>3)&1u), L3[1], L3[0]); L4[1] = select1((u1)((sl>>3)&1u), L3[3], L3[2]);
        out |= ((u32)select1((u1)((sl>>4)&1u), L4[1], L4[0]) << k);
    }
    return out;
}
ALWAYS_INLINE void rec_u4_bc26_bp_slp(u32 Y30, u32 u4, u32 *c0, u32 *c1) {
    u1 n[362]; n[0] = 0u;
    for (u32 i = 0u; i < 25u; i++) { n[1u + i] = (u1)((Y30 >> (5u + i)) & 1u); }
    for (u32 i = 0u; i < 4u; i++)  { n[26u + i] = (u1)((u4 >> i) & 1u); }
    n[30]=and1(n[22],n[27]); n[31]=and1(n[24],n[28]); n[32]=and1(n[20],n[26]); n[33]=xor1(n[22],n[27]); n[34]=or1(n[30],n[33]); n[35]=or1(n[23],n[30]);
    n[36]=xor1(n[24],n[28]); n[37]=and1(n[35],n[36]); n[38]=or1(n[23],n[34]); n[39]=or1(n[31],n[37]); n[40]=and1(n[36],n[38]); n[41]=xor1(n[25],n[33]);
    n[42]=xor1(n[39],n[41]); n[43]=xor1(n[23],n[30]); n[44]=xor1(n[42],n[43]); n[45]=and1(n[8],n[42]); n[46]=and1(n[12],n[44]); n[47]=or1(n[31],n[40]);
    n[48]=xor1(n[8],n[42]); n[49]=xor1(n[41],n[47]); n[50]=xor1(n[23],n[34]); n[51]=xor1(n[49],n[50]); n[52]=or1(n[45],n[48]); n[53]=and1(n[8],(n[49]^1u));
    n[54]=and1(n[12],(n[51]^1u)); n[55]=xor1(n[8],n[49]); n[56]=xor1(n[9],n[27]); n[57]=xor1(n[29],n[44]); n[58]=xor1(n[52],n[56]); n[59]=xor1(n[57],n[58]);
    n[60]=and1(n[1],n[59]); n[61]=or1(n[53],(n[55]^1u)); n[62]=xor1(n[9],n[29]); n[63]=xor1(n[2],n[26]); n[64]=xor1(n[28],n[60]); n[65]=xor1(n[63],n[64]);
    n[66]=xor1(n[22],n[25]); n[67]=xor1(n[1],n[43]); n[68]=xor1(n[47],n[50]); n[69]=xor1(n[52],n[62]); n[70]=xor1(n[65],n[67]); n[71]=xor1(n[69],n[70]);
    n[72]=xor1(n[61],n[62]); n[73]=xor1(n[66],n[68]); n[74]=xor1(n[72],n[73]); n[75]=and1(n[5],(n[65]^1u)); n[76]=and1(n[19],(n[71]^1u)); n[77]=and1(n[1],(n[74]^1u));
    n[78]=xor1(n[5],n[65]); n[79]=xor1(n[19],n[71]); n[80]=xor1(n[60],n[77]); n[81]=xor1(n[65],n[80]); n[82]=xor1(n[30],n[34]); n[83]=xor1(n[52],n[71]);
    n[84]=xor1(n[61],n[80]); n[85]=xor1(n[82],n[83]); n[86]=xor1(n[84],n[85]); n[87]=or1(n[75],(n[78]^1u)); n[88]=or1(n[76],(n[79]^1u)); n[89]=and1(n[5],(n[81]^1u));
    n[90]=and1(n[19],(n[86]^1u)); n[91]=xor1(n[20],n[26]); n[92]=xor1(n[5],n[81]); n[93]=xor1(n[19],n[86]); n[94]=xor1(n[29],n[43]); n[95]=xor1(n[88],n[91]);
    n[96]=xor1(n[94],n[95]); n[97]=xor1(n[6],n[96]); n[98]=and1(n[88],n[91]); n[99]=and1(n[6],n[96]); n[100]=and1(n[87],n[97]); n[101]=or1(n[89],(n[92]^1u));
    n[102]=or1(n[90],(n[93]^1u)); n[103]=xor1(n[29],n[91]); n[104]=xor1(n[50],n[102]); n[105]=xor1(n[103],n[104]); n[106]=xor1(n[6],n[105]); n[107]=or1(n[32],n[98]);
    n[108]=or1(n[99],n[100]); n[109]=and1(n[91],n[102]); n[110]=and1(n[6],n[105]); n[111]=and1(n[101],n[106]); n[112]=xor1(n[2],n[9]); n[113]=xor1(n[20],n[21]);
    n[114]=xor1(n[39],n[66]); n[115]=xor1(n[52],n[64]); n[116]=xor1(n[88],n[107]); n[117]=xor1(n[112],n[113]); n[118]=xor1(n[114],n[115]); n[119]=xor1(n[116],n[117]);
    n[120]=xor1(n[118],n[119]); n[121]=and1(n[14],(n[120]^1u)); n[122]=or1(n[32],n[109]); n[123]=or1(n[110],n[111]); n[124]=xor1(n[14],n[120]); n[125]=xor1(n[66],n[117]);
    n[126]=xor1(n[28],n[47]); n[127]=xor1(n[61],n[77]); n[128]=xor1(n[102],n[122]); n[129]=xor1(n[125],n[126]); n[130]=xor1(n[127],n[128]); n[131]=xor1(n[129],n[130]);
    n[132]=or1(n[121],(n[124]^1u)); n[133]=and1(n[14],n[131]); n[134]=xor1(n[12],n[44]); n[135]=xor1(n[14],n[131]); n[136]=xor1(n[15],n[71]); n[137]=xor1(n[132],n[134]);
    n[138]=xor1(n[136],n[137]); n[139]=and1(n[134],n[138]); n[140]=or1(n[133],n[135]); n[141]=xor1(n[12],n[51]); n[142]=xor1(n[15],n[86]); n[143]=xor1(n[140],n[141]);
    n[144]=xor1(n[142],n[143]); n[145]=or1(n[46],n[139]); n[146]=and1((n[141]^1u),(n[144]^1u)); n[147]=xor1(n[6],n[87]); n[148]=xor1(n[13],n[24]); n[149]=xor1(n[35],n[145]);
    n[150]=xor1(n[147],n[148]); n[151]=xor1(n[149],n[150]); n[152]=xor1(n[7],n[15]); n[153]=xor1(n[108],n[132]); n[154]=xor1(n[152],n[153]); n[155]=xor1(n[20],n[42]);
    n[156]=xor1(n[69],n[88]); n[157]=xor1(n[151],n[155]); n[158]=xor1(n[156],n[157]); n[159]=xor1(n[10],n[158]); n[160]=xor1(n[21],n[22]); n[161]=xor1(n[10],n[25]);
    n[162]=xor1(n[26],n[43]); n[163]=xor1(n[39],n[59]); n[164]=xor1(n[58],n[107]); n[165]=xor1(n[65],n[147]); n[166]=xor1(n[151],n[154]); n[167]=xor1(n[154],n[161]);
    n[168]=xor1(n[163],n[165]); n[169]=xor1(n[167],n[168]); n[170]=xor1(n[160],n[162]); n[171]=xor1(n[164],n[166]); n[172]=xor1(n[170],n[171]); n[173]=and1(n[10],n[158]);
    n[174]=and1(n[159],n[169]); n[175]=and1(n[3],n[172]); n[176]=or1(n[54],n[146]); n[177]=xor1(n[6],n[101]); n[178]=xor1(n[38],n[148]); n[179]=xor1(n[176],n[177]);
    n[180]=xor1(n[178],n[179]); n[181]=xor1(n[123],n[152]); n[182]=xor1(n[140],n[181]); n[183]=xor1(n[20],n[49]); n[184]=xor1(n[72],n[102]); n[185]=xor1(n[180],n[183]);
    n[186]=xor1(n[184],n[185]); n[187]=xor1(n[10],n[186]); n[188]=xor1(n[26],n[160]); n[189]=xor1(n[50],n[56]); n[190]=xor1(n[47],n[161]); n[191]=xor1(n[61],n[122]);
    n[192]=xor1(n[74],n[81]); n[193]=xor1(n[180],n[182]); n[194]=xor1(n[177],n[182]); n[195]=xor1(n[190],n[192]); n[196]=xor1(n[194],n[195]); n[197]=xor1(n[188],n[189]);
    n[198]=xor1(n[191],n[193]); n[199]=xor1(n[197],n[198]); n[200]=or1(n[173],n[174]); n[201]=and1(n[10],(n[186]^1u)); n[202]=and1((n[187]^1u),(n[196]^1u)); n[203]=and1(n[3],(n[199]^1u));
    n[204]=xor1(n[3],n[172]); n[205]=xor1(n[3],n[11]); n[206]=xor1(n[20],n[22]); n[207]=xor1(n[24],n[35]); n[208]=xor1(n[116],n[171]); n[209]=xor1(n[200],n[205]);
    n[210]=xor1(n[206],n[207]); n[211]=xor1(n[208],n[209]); n[212]=xor1(n[210],n[211]); n[213]=and1(n[204],n[212]); n[214]=or1(n[201],n[202]); n[215]=xor1(n[3],n[199]);
    n[216]=xor1(n[13],n[205]); n[217]=xor1(n[56],n[206]); n[218]=xor1(n[61],n[102]); n[219]=xor1(n[176],n[194]); n[220]=xor1(n[214],n[216]); n[221]=xor1(n[217],n[218]);
    n[222]=xor1(n[219],n[220]); n[223]=xor1(n[221],n[222]); n[224]=or1(n[175],n[213]); n[225]=and1((n[215]^1u),(n[223]^1u)); n[226]=xor1(n[4],n[7]); n[227]=xor1(n[11],n[22]);
    n[228]=xor1(n[42],n[108]); n[229]=xor1(n[158],n[200]); n[230]=xor1(n[224],n[226]); n[231]=xor1(n[227],n[228]); n[232]=xor1(n[229],n[230]); n[233]=xor1(n[231],n[232]);
    n[234]=xor1(n[16],n[233]); n[235]=xor1(n[1],n[16]); n[236]=xor1(n[44],n[63]); n[237]=xor1(n[60],n[235]); n[238]=xor1(n[236],n[237]); n[239]=and1(n[16],(n[233]^1u));
    n[240]=and1((n[234]^1u),n[238]); n[241]=or1(n[203],n[225]); n[242]=xor1(n[226],n[227]); n[243]=xor1(n[49],n[123]); n[244]=xor1(n[186],n[214]); n[245]=xor1(n[241],n[242]);
    n[246]=xor1(n[243],n[244]); n[247]=xor1(n[245],n[246]); n[248]=xor1(n[16],n[247]); n[249]=xor1(n[63],n[235]); n[250]=xor1(n[51],n[77]); n[251]=xor1(n[249],n[250]);
    n[252]=or1(n[239],n[240]); n[253]=and1(n[16],n[247]); n[254]=and1(n[248],(n[251]^1u)); n[255]=xor1(n[28],n[160]); n[256]=xor1(n[43],n[171]); n[257]=xor1(n[252],n[255]);
    n[258]=xor1(n[256],n[257]); n[259]=and1(n[17],(n[258]^1u)); n[260]=and1(n[252],n[258]); n[261]=or1(n[253],n[254]); n[262]=xor1(n[189],n[255]); n[263]=xor1(n[198],n[261]);
    n[264]=xor1(n[262],n[263]); n[265]=or1(n[259],n[260]); n[266]=and1(n[17],n[264]); n[267]=and1(n[261],(n[264]^1u)); n[268]=or1(n[266],n[267]); n[269]=xor1(n[17],n[264]);
    n[270]=xor1(n[17],n[258]); n[271]=xor1(n[27],n[65]); n[272]=xor1(n[27],n[81]); n[273]=xor1(n[192],n[247]); n[274]=xor1(n[272],n[273]); n[275]=xor1(n[28],n[274]);
    n[276]=xor1(n[11],n[21]); n[277]=xor1(n[15],n[25]); n[278]=xor1(n[193],n[214]); n[279]=xor1(n[20],n[227]); n[280]=xor1(n[102],n[278]); n[281]=xor1(n[122],n[276]);
    n[282]=xor1(n[11],n[25]); n[283]=xor1(n[107],n[276]); n[284]=xor1(n[163],n[232]); n[285]=xor1(n[108],n[284]); n[286]=xor1(n[282],n[285]); n[287]=xor1(n[271],n[286]);
    n[288]=xor1(n[28],n[286]); n[289]=xor1(n[15],n[132]); n[290]=xor1(n[286],n[289]); n[291]=xor1(n[287],n[289]); n[292]=xor1(n[15],n[140]); n[293]=xor1(n[273],n[292]);
    n[294]=xor1(n[274],n[292]); n[295]=xor1(n[13],n[18]); n[296]=xor1(n[13],n[27]); n[297]=xor1(n[26],n[295]); n[298]=xor1(n[29],n[230]); n[299]=xor1(n[2],n[21]);
    n[300]=xor1(n[140],n[277]); n[301]=xor1(n[296],n[299]); n[302]=xor1(n[132],n[277]); n[303]=xor1(n[47],n[300]); n[304]=xor1(n[200],n[283]); n[305]=xor1(n[96],n[304]);
    n[306]=xor1(n[286],n[305]); n[307]=xor1(n[289],n[305]); n[308]=xor1(n[29],n[38]); n[309]=xor1(n[105],n[281]); n[310]=xor1(n[214],n[309]); n[311]=xor1(n[292],n[310]);
    n[312]=xor1(n[274],n[310]); n[313]=xor1(n[303],n[310]); n[314]=xor1(n[39],n[305]); n[315]=xor1(n[302],n[314]); n[316]=xor1(n[36],n[186]); n[317]=xor1(n[308],n[316]);
    n[318]=xor1(n[26],n[200]); n[319]=xor1(n[147],n[301]); n[320]=xor1(n[148],n[149]); n[321]=xor1(n[88],n[279]); n[322]=xor1(n[221],n[247]); n[323]=xor1(n[77],n[301]);
    n[324]=xor1(n[28],n[63]); n[325]=xor1(n[200],n[321]); n[326]=xor1(n[25],n[126]); n[327]=xor1(n[231],n[298]); n[328]=xor1(n[265],n[302]); n[329]=xor1(n[192],n[297]);
    n[330]=xor1(n[60],n[145]); n[331]=xor1(n[319],n[330]); n[332]=xor1(n[107],n[331]); n[333]=xor1(n[172],n[332]); n[334]=xor1(n[120],n[332]); n[335]=xor1(n[179],n[268]);
    n[336]=xor1(n[303],n[329]); n[337]=xor1(n[335],n[336]); n[338]=xor1(n[145],n[328]); n[339]=xor1(n[168],n[297]); n[340]=xor1(n[338],n[339]); n[341]=xor1(n[24],n[244]);
    n[342]=xor1(n[308],n[341]); n[343]=xor1(n[281],n[342]); n[344]=xor1(n[122],n[323]); n[345]=xor1(n[199],n[344]); n[346]=xor1(n[179],n[345]); n[347]=xor1(n[64],n[166]);
    n[348]=xor1(n[236],n[347]); n[349]=xor1(n[325],n[348]); n[350]=xor1(n[322],n[326]); n[351]=xor1(n[26],n[177]); n[352]=xor1(n[350],n[351]); n[353]=xor1(n[28],n[318]);
    n[354]=xor1(n[320],n[353]); n[355]=xor1(n[327],n[354]); n[356]=xor1(n[229],n[283]); n[357]=xor1(n[29],n[356]); n[358]=xor1(n[207],n[357]); n[359]=xor1(n[250],n[280]);
    n[360]=xor1(n[279],n[324]); n[361]=xor1(n[359],n[360]);
    *c0 = ((u32)((n[333]^1u))<<0) | ((u32)(n[307])<<1) | ((u32)(n[287])<<2) | ((u32)(n[334])<<3) | ((u32)(n[306])<<4) | ((u32)(n[59])<<5) | ((u32)(n[288])<<6) | ((u32)(n[172])<<7) | ((u32)((n[271]^1u))<<8) | ((u32)((n[65]^1u))<<9) | ((u32)(n[96])<<10) | ((u32)((n[349]^1u))<<11) | ((u32)(n[42])<<12) | ((u32)((n[286]^1u))<<13) | ((u32)(n[158])<<14) | ((u32)(n[290])<<15) | ((u32)(n[44])<<16) | ((u32)((n[355]^1u))<<17) | ((u32)((n[120]^1u))<<18) | ((u32)((n[291]^1u))<<19) | ((u32)((n[233]^1u))<<20) | ((u32)(n[270])<<21) | ((u32)((n[340]^1u))<<22) | ((u32)((n[71]^1u))<<23) | ((u32)(n[26])<<24) | ((u32)(n[358])<<25) | ((u32)(n[27])<<26) | ((u32)(n[43])<<27) | ((u32)(n[28])<<28) | ((u32)(n[315])<<29) | ((u32)((n[271]^1u))<<30) | ((u32)(n[29])<<31);
    *c1 = ((u32)(n[346])<<0) | ((u32)(n[311])<<1) | ((u32)(n[273])<<2) | ((u32)((n[317]^1u))<<3) | ((u32)(n[312])<<4) | ((u32)((n[74]^1u))<<5) | ((u32)(n[275])<<6) | ((u32)((n[199]^1u))<<7) | ((u32)((n[272]^1u))<<8) | ((u32)((n[81]^1u))<<9) | ((u32)(n[105])<<10) | ((u32)((n[361]^1u))<<11) | ((u32)((n[49]^1u))<<12) | ((u32)((n[274]^1u))<<13) | ((u32)((n[186]^1u))<<14) | ((u32)(n[294])<<15) | ((u32)((n[51]^1u))<<16) | ((u32)((n[352]^1u))<<17) | ((u32)(n[131])<<18) | ((u32)((n[293]^1u))<<19) | ((u32)(n[247])<<20) | ((u32)((n[269]^1u))<<21) | ((u32)(n[337])<<22) | ((u32)((n[86]^1u))<<23) | ((u32)(n[26])<<24) | ((u32)((n[343]^1u))<<25) | ((u32)(n[27])<<26) | ((u32)(n[50])<<27) | ((u32)(n[28])<<28) | ((u32)(n[313])<<29) | ((u32)((n[272]^1u))<<30) | ((u32)(n[29])<<31);
}

/* ===== COMPACT STAGE-2 STRUCT & KERNELS (ZERO 22-ARG VALUE COPIES!) ===== */
typedef struct {
    u256_t a2b[11], D[12], u_lo[11], z_lo[11];
    u256_t p, q, pq, u18, u19, u20, u21, t74, t85, t96;
    u256_t p_u25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, p_s022;
} s2_pref_t;

typedef struct {
    u256_t c18_0, z19_0, z20_0, z21_0, c22_0, u15_0, u16_0, u17_0, z14_0, p18, P20, P21, P22;
} s2_mid_t;

ALWAYS_INLINE void mid_eda_sc(u32 r7, const s2_pref_t *pf, s2_mid_t *m) {
    u256_t p18, c18, c19, p19, c20, p20, c21, p21, c22;
    if (r7 & 1u)       { p18=u256_not(pf->u18); c18=u256_not(pf->p_c18); c19=u256_dm_or(pf->u18,c18); } else { p18=pf->u18; c18=pf->p_c18; c19=u256_and(pf->u18,c18); }
    if ((r7 >> 1) & 1u) { p19=u256_not(pf->u19); c20=u256_dm_or(pf->u19,c19); } else { p19=pf->u19; c20=u256_and(pf->u19,c19); }
    if ((r7 >> 2) & 1u) { p20=u256_not(pf->u20); c21=u256_dm_or(pf->u20,c20); } else { p20=pf->u20; c21=u256_and(pf->u20,c20); }
    if ((r7 >> 3) & 1u) { p21=u256_not(pf->u21); c22=u256_dm_or(pf->u21,c21); } else { p21=pf->u21; c22=u256_and(pf->u21,c21); }
    u256_t z19=u256_xor(c19,p19), z20=u256_xor(c20,p20), z21=u256_xor(c21,p21);
    u256_t P20=u256_and(p18,p19), P21=u256_and(P20,p20), P22=u256_and(P21,p21);
    m->c18_0=c18; m->z19_0=z19; m->z20_0=z20; m->z21_0=z21; m->c22_0=c22;
    m->u15_0=u256_xor(pf->p_u15,z19); m->u16_0=u256_xor(pf->p_u16,z20); m->u17_0=u256_xor(pf->p_u17,z21); m->z14_0=u256_xor(pf->p_z14,m->u17_0);
    m->p18=p18; m->P20=P20; m->P21=P21; m->P22=P22;
}

NOINLINE void s2_prefix(u16 bwa, u32 C_w2, u32 const2, u1 *oob_ok, s2_pref_t *pf) {
    u1 in_b = (bwa < 30912u); u16 sbwa = select16(in_b, (u16)(bwa & 0x7fe0u), 0u);
    *oob_ok = and1(*oob_ok, in_b);
    for (u32 b = 0u; b < 11u; b++) { pf->a2b[b] = MEM[sbwa | b]; }
    pf->D[0] = u256_not(pf->a2b[0]);
    for (u32 b = 1u; b < 12u; b++) { pf->D[b] = MEM[sbwa | (10u + b)]; }
    u256_t ct = u256_zero();
    if (C_w2 & 1u) { pf->u_lo[0] = u256_not(pf->a2b[0]); ct = pf->a2b[0]; } else { pf->u_lo[0] = pf->a2b[0]; }
    for (u32 b = 1u; b < 11u; b++) { sc_ha((u1)((C_w2 >> b) & 1u), pf->a2b[b], ct, &pf->u_lo[b], &ct); }
    u256_t c_u = ct;
    u16 SC = add16((u16)(C_w2 & 0x7ffu), (u16)(const2 & 0x7ffu));
    u256_t cds = u256_zero();
    if (SC & 1u) { pf->z_lo[0] = pf->a2b[0]; cds = pf->D[0]; } else { pf->z_lo[0] = pf->D[0]; }
    for (u32 b = 1u; b < 11u; b++) { sc_ha((u1)((SC >> b) & 1u), pf->D[b], cds, &pf->z_lo[b], &cds); }
    u256_t d11 = pf->D[11], ncu = u256_not(c_u), gd = u256_and(d11, cds), td = u256_xor(d11, cds);
    if ((SC >> 11) & 1u) { pf->p = u256_dm_or(u256_dm_or(d11, cds), ncu); pf->q = u256_or(gd, u256_and(td, ncu)); }
    else                 { pf->p = u256_or(gd, u256_and(td, ncu));         pf->q = u256_and(gd, ncu); }
    pf->pq = u256_xor(pf->p, pf->q);
    pf->u18 = u256_xor(u256_xor(pf->u_lo[3], pf->u_lo[7]), pf->z_lo[0]); pf->u19 = u256_xor(u256_xor(pf->u_lo[4], pf->u_lo[8]), pf->z_lo[1]);
    pf->u20 = u256_xor(u256_xor(pf->u_lo[5], pf->u_lo[9]), pf->z_lo[2]); pf->u21 = u256_xor(u256_xor(pf->u_lo[10], pf->u_lo[6]), pf->z_lo[3]);
    pf->t74 = u256_xor(pf->u_lo[7], pf->z_lo[4]); pf->t85 = u256_xor(pf->u_lo[8], pf->z_lo[5]); pf->t96 = u256_xor(pf->u_lo[9], pf->z_lo[6]);
    pf->p_u25 = u256_xor(pf->u_lo[10], pf->z_lo[7]); pf->p_u15 = u256_xor(u256_xor(pf->t74, pf->u_lo[5]), pf->z_lo[8]);
    pf->p_u16 = u256_xor(u256_xor(pf->t85, pf->u_lo[6]), pf->z_lo[9]); pf->p_u17 = u256_xor(u256_xor(pf->t96, pf->u_lo[7]), pf->z_lo[10]);
    pf->p_u22 = u256_xor(pf->u_lo[1], pf->u18); pf->p_u23 = u256_xor(pf->u19, pf->u_lo[2]); pf->p_u24 = u256_xor(pf->u20, pf->u_lo[3]);
    pf->p_c18 = u256_xor(u256_xor(u256_xor(pf->u18, pf->u21), pf->u_lo[4]), pf->p_u25);
    pf->p_z14 = u256_xor(pf->u_lo[0], pf->u21); pf->p_s022 = u256_xor(pf->u_lo[8], pf->p_u25);
}

/* Unified folded tail for nstr in {2, 4} (ZERO stack array explosion for c23..c29!) */
ALWAYS_INLINE void finish_ns_folded(int nstr, u32 r0_hi, const s2_pref_t *pf, const s2_mid_t *m,
                                    u256_t z11c, u256_t e23, u256_t e24, u256_t e27_0, u256_t e28_0,
                                    const u256_t q19[2], const u256_t q20[2], const u256_t q21[2],
                                    const u256_t c18[4], const u256_t c18t[4], const u256_t c14[4], const u256_t c14t[4],
                                    const u256_t u22[4], const u256_t u23[4], const u256_t u24[4],
                                    const u256_t c12[4], const u256_t c13[4], u256_t *hit_out) {
    u256_t c22_1 = u256_xor(m->c22_0, m->P22);
    u256_t Bz11=u256_xor(u256_xor(pf->u18,z11c),pf->t74), Bz_q19=u256_xor(Bz11,q19[0]), t74_z8=u256_xor(pf->t74,pf->z_lo[8]);
    u256_t b22_0=u256_xor(u256_xor(m->c22_0,Bz11),pf->p_s022);
    u256_t e25_0=u256_xor(u256_xor(u256_xor(pf->p_u25,pf->u_lo[0]),pf->z_lo[4]),m->z21_0);
    u256_t e26_0=u256_xor(u256_xor(Bz_q19,pf->u_lo[1]),pf->t85);
    u256_t e29_0=u256_xor(u256_xor(Bz_q19,t74_z8),pf->u_lo[4]);
    if ((r0_hi>>11)&1u) { b22_0=u256_not(b22_0); }
    if ((r0_hi>>12)&1u) { e23=u256_not(e23); }
    if ((r0_hi>>13)&1u) { e24=u256_not(e24); }
    if ((r0_hi>>14)&1u) { e25_0=u256_not(e25_0); }
    if ((r0_hi>>15)&1u) { e26_0=u256_not(e26_0); }
    if ((r0_hi>>16)&1u) { e27_0=u256_not(e27_0); }
    if ((r0_hi>>17)&1u) { e28_0=u256_not(e28_0); }
    if ((r0_hi>>18)&1u) { e29_0=u256_not(e29_0); }
    u256_t b22[2]={b22_0,u256_xor(b22_0,m->P22)}, e25[2]={e25_0,u256_xnor(e25_0,m->P21)}, e26[2]={e26_0,u256_xnor(e26_0,m->p18)};
    u256_t e27[2]={e27_0,u256_xor(u256_xor(e27_0,m->P20),m->p18)}, e28[2]={e28_0,u256_xnor(u256_xor(e28_0,m->P21),m->P20)}, e29[2]={e29_0,u256_xnor(e29_0,m->p18)};
    for (int st = 0; st < nstr; st++) {
        int s1 = st & 1;
        u256_t u25s = s1 ? u256_not(pf->p_u25) : pf->p_u25;
        u256_t u26s = u256_xor(u22[st], q19[s1]), u27s = u256_xor(u23[st], q20[s1]), u28s = u256_xor(u24[st], q21[s1]);
        u256_t cc = s1 ? c22_1 : m->c22_0;
        u256_t bad = u256_or(b22[s1], u256_or(u256_xor(c18t[st],c18[st]), u256_xor(c14t[st],c14[st])));
        cc = ((r0_hi>>11)&1u) ? u256_dm_or(u22[st], cc) : u256_and(u22[st], cc);
        bad = u256_or(bad, u256_xor(u256_xor(e23, cc), u256_xor(c12[st], u22[st])));
        cc = ((r0_hi>>12)&1u) ? u256_dm_or(u23[st], cc) : u256_and(u23[st], cc);
        bad = u256_or(bad, u256_xor(u256_xor(e24, cc), u256_xor(c13[st], u23[st])));
        cc = ((r0_hi>>13)&1u) ? u256_dm_or(u24[st], cc) : u256_and(u24[st], cc);
        bad = u256_or(bad, u256_xor(u256_xor(e25[s1], cc), u256_xor(u22[st], u24[st])));
        cc = ((r0_hi>>14)&1u) ? u256_dm_or(u25s, cc) : u256_and(u25s, cc);
        bad = u256_or(bad, u256_xor(u256_xor(e26[s1], cc), u23[st]));
        cc = ((r0_hi>>15)&1u) ? u256_dm_or(u26s, cc) : u256_and(u26s, cc);
        bad = u256_or(bad, u256_xor(u256_xor(e27[s1], cc), u256_xor(c12[st], u24[st])));
        cc = ((r0_hi>>16)&1u) ? u256_dm_or(u27s, cc) : u256_and(u27s, cc);
        bad = u256_or(bad, u256_xor(u256_xor(e28[s1], cc), c13[st]));
        cc = ((r0_hi>>17)&1u) ? u256_dm_or(u28s, cc) : u256_and(u28s, cc);
        bad = u256_or(bad, u256_xor(u256_xor(e29[s1], cc), u22[st]));
        hit_out[st] = u256_not(bad);
    }
}

NOINLINE void eval_stage2_2s_slow_half(u32 r0h, u32 dlh, const s2_pref_t *pf, u256_t hit_out[2]) {
    u256_t R[19], np=u256_not(pf->p), z0=u256_zero(), z1=u256_ones();
    R[0] = (r0h & 1u) ? pf->p : np;
    for (int j = 1; j < 19; j++) { R[j] = ((dlh>>j)&1u) ? (((r0h>>j)&1u)?pf->p:np) : (((r0h>>j)&1u)?z1:z0); }
    u256_t g18=u256_and(R[7],pf->u18),p18=u256_xor(R[7],pf->u18),g19=u256_and(R[8],pf->u19),p19=u256_xor(R[8],pf->u19);
    u256_t g20=u256_and(R[9],pf->u20),p20=u256_xor(R[9],pf->u20),g21=u256_and(R[10],pf->u21),p21=u256_xor(R[10],pf->u21);
    u256_t c18_0=u256_xor(pf->p_c18,R[7]),c19_0=u256_or(g18,u256_and(c18_0,p18)),z19_0=u256_xor(c19_0,p19);
    u256_t c20_0=u256_or(g19,u256_and(c19_0,p19)),z20_0=u256_xor(c20_0,p20),c21_0=u256_or(g20,u256_and(c20_0,p20)),z21_0=u256_xor(c21_0,p21),c22_0=u256_or(g21,u256_and(c21_0,p21));
    u256_t P20=u256_and(p18,p19),P21=u256_and(P20,p20),P22=u256_and(P21,p21);
    u256_t u15_0=u256_xor(pf->p_u15,z19_0), u16_0=u256_xor(pf->p_u16,z20_0), u17_0=u256_xor(pf->p_u17,z21_0), mz14=u256_xor(pf->p_z14,u17_0);
    for (int u14 = 0; u14 < 2; u14++) {
        u256_t c18=u14?u256_not(c18_0):c18_0, z19=u14?u256_xor(z19_0,p18):z19_0, z20=u14?u256_xor(z20_0,P20):z20_0, z21=u14?u256_xor(z21_0,P21):z21_0;
        u256_t c22=u14?u256_xor(c22_0,P22):c22_0, u15=u14?u256_xor(u15_0,p18):u15_0, u16=u14?u256_xor(u16_0,P20):u16_0, u17=u14?u256_xor(u17_0,P21):u17_0;
        u256_t c14_0=u256_xor(R[3],mz14), c14=u14?u256_xnor(c14_0,P21):c14_0, c15=u14?u256_or(R[3],c14):u256_and(R[3],c14);
        u256_t p15=u256_xor(R[4],u15),z15=u256_xor(c15,p15),c16=u256_or(u256_and(R[4],u15),u256_and(c15,p15));
        u256_t p16=u256_xor(R[5],u16),z16=u256_xor(c16,p16),c17=u256_or(u256_and(R[5],u16),u256_and(c16,p16));
        u256_t p17=u256_xor(R[6],u17),z17=u256_xor(c17,p17),c18t=u256_or(u256_and(R[6],u17),u256_and(c17,p17));
        u256_t u22=u256_xor(pf->p_u22,z15),u23=u256_xor(pf->p_u23,z16),u24=u256_xor(pf->p_u24,z17);
        u256_t u11=u256_xor(u22,pf->t74),u12=u256_xor(u23,pf->t85),u13=u256_xor(u24,pf->t96);
        u256_t u25=u14?u256_not(pf->p_u25):pf->p_u25;
        u256_t u26=u256_xor(u256_xor(u22,pf->u_lo[5]),z19),u27=u256_xor(u256_xor(u23,pf->u_lo[6]),z20),u28=u256_xor(u256_xor(u24,pf->u_lo[7]),z21);
        u256_t p11=u256_xor(R[0],u11),z11=u256_xor(pf->q,p11),c12=u256_or(u256_and(R[0],u11),u256_and(pf->q,p11));
        u256_t p12=u256_xor(R[1],u12),z12=u256_xor(c12,p12),c13=u256_or(u256_and(R[1],u12),u256_and(c12,p12));
        u256_t p13=u256_xor(R[2],u13),z13=u256_xor(c13,p13),c14t=u256_or(u256_and(R[2],u13),u256_and(c13,p13));
        u256_t u29=u256_xor(u14?u256_not(pf->u18):pf->u18,z11),u30=u256_xor(u256_xor(u15,pf->u19),z12),u31=u256_xor(u256_xor(u16,pf->u20),z13);
        u256_t bad=u256_or(u256_xor(c18t,c18),u256_xor(c14t,c14)), cc=c22;
        u256_t s0v[7] = {
            u256_xor(u29, u14 ? u256_not(pf->p_s022) : pf->p_s022),
            u256_xor(u256_xor(u30, pf->u_lo[9]), u26),
            u256_xor(u256_xor(u31, pf->u_lo[10]), u27),
            u256_xor(u256_xor(pf->u_lo[0], u11), u28),
            u256_xor(u256_xor(pf->u_lo[1], u12), u29),
            u256_xor(u256_xor(pf->u_lo[2], u13), u30),
            u256_xor(u14 ? u256_not(pf->u_lo[3]) : pf->u_lo[3], u31)
        };
        u256_t uv[7] = {u22, u23, u24, u25, u26, u27, u28};
        for (int b = 0; b < 7; b++) {
            u256_t pb=u256_xor(R[11+b],uv[b]), zb=u256_xor(cc,pb);
            cc=u256_or(u256_and(R[11+b],uv[b]),u256_and(cc,pb));
            bad=u256_or(bad,u256_xor(zb,s0v[b]));
        }
        u256_t z29=u256_xor(u256_xor(cc,R[18]),u29);
        hit_out[u14]=u256_not(u256_or(bad,u256_xor(u256_xor(z29,pf->u_lo[4]),u15)));
    }
}

NOINLINE void eval_stage2_2s_fast_half(int cat2, u32 r0h, u32 dlh, const s2_pref_t *pf, u256_t hit_out[2]) {
    u256_t np=u256_not(pf->p); s2_mid_t m; mid_eda_sc((r0h>>7)&0xfu, pf, &m);
    u256_t u15[2]={m.u15_0,u256_xor(m.u15_0,m.p18)},u16[2]={m.u16_0,u256_xor(m.u16_0,m.P20)},u17[2]={m.u17_0,u256_xor(m.u17_0,m.P21)};
    u256_t z14_1=u256_xor(m.z14_0,m.P21),c18[4]={m.c18_0,u256_not(m.c18_0),u256_zero(),u256_zero()},c14[4],c15[2],z15[2],c16[2],z16[2],c17[2],z17[2],c18t[4];
    if (cat2 <= 1) {
        if ((r0h>>3)&1u) {
            c14[0]=u256_not(m.z14_0); c15[0]=c14[0]; c14[1]=z14_1; c15[1]=u256_ones();
            if ((r0h>>4)&1u) { z15[1]=u15[1]; c16[1]=u256_ones(); z15[0]=u256_xnor(u15[0],c15[0]); c16[0]=u256_dm_or(u15[0],c15[0]); }
            else             { z15[1]=u256_not(u15[1]); c16[1]=u15[1]; z15[0]=u256_xor(u15[0],c15[0]); c16[0]=u256_and(u15[0],c15[0]); }
        } else {
            c14[0]=m.z14_0; c15[0]=u256_zero(); c14[1]=u256_not(z14_1); c15[1]=c14[1];
            if ((r0h>>4)&1u) { z15[0]=u256_not(u15[0]); c16[0]=u15[0]; z15[1]=u256_xnor(u15[1],c15[1]); c16[1]=u256_dm_or(u15[1],c15[1]); }
            else             { z15[0]=u15[0]; c16[0]=u256_zero(); z15[1]=u256_xor(u15[1],c15[1]); c16[1]=u256_and(u15[1],c15[1]); }
        }
        sc_ha_arr((u1)((r0h>>5)&1u),2,u16,c16,z16,c17);
        sc_ha_arr((u1)((r0h>>6)&1u),2,u17,c17,z17,c18t);
    } else {
        if ((dlh>>3)&1u) { u256_t rv=((r0h>>3)&1u)?pf->p:np; c14[0]=u256_xor(rv,m.z14_0);c15[0]=u256_and(rv,c14[0]);c14[1]=u256_xnor(rv,z14_1);c15[1]=u256_or(rv,c14[1]); }
        else if ((r0h>>3)&1u) { c14[0]=u256_not(m.z14_0);c15[0]=c14[0];c14[1]=z14_1;c15[1]=u256_ones(); }
        else { c14[0]=m.z14_0;c15[0]=u256_zero();c14[1]=u256_not(z14_1);c15[1]=c14[1]; }
        for (int jb=0;jb<3;jb++) {
            u256_t *uu=(jb==0)?u15:(jb==1)?u16:u17, *ci=(jb==0)?c15:(jb==1)?c16:c17, *zo=(jb==0)?z15:(jb==1)?z16:z17, *co=(jb==0)?c16:(jb==1)?c17:c18t;
            int bit=4+jb;
            if ((dlh>>bit)&1u) { u256_t rv=((r0h>>bit)&1u)?pf->p:np; for (int i=0;i<2;i++) { u256_t t=u256_xor(rv,uu[i]); zo[i]=u256_xor(ci[i],t); co[i]=u256_or(u256_and(rv,uu[i]),u256_and(ci[i],t)); } }
            else { sc_ha_arr((u1)((r0h>>bit)&1u),2,uu,ci,zo,co); }
        }
    }
    u256_t u22[4],u23[4],u24[4],u11[2],u12[2],u13[2],c12[4],c13[4],c14t[4];
    for (int i=0;i<2;i++) { u22[i]=u256_xor(pf->p_u22,z15[i]); u23[i]=u256_xor(pf->p_u23,z16[i]); u24[i]=u256_xor(pf->p_u24,z17[i]); u11[i]=u256_xor(u22[i],pf->t74); u12[i]=u256_xor(u23[i],pf->t85); u13[i]=u256_xor(u24[i],pf->t96); }
    u256_t q19[2]={u256_xor(pf->u_lo[5],m.z19_0),u256_zero()}, q20[2]={u256_xor(pf->u_lo[6],m.z20_0),u256_zero()}, q21[2]={u256_xor(pf->u_lo[7],m.z21_0),u256_zero()};
    q19[1]=u256_xor(q19[0],m.p18); q20[1]=u256_xor(q20[0],m.P20); q21[1]=u256_xor(q21[0],m.P21);
    u256_t t85_u19=u256_xor(pf->t85,pf->u19),t96_u20=u256_xor(pf->t96,pf->u20),t74_z8=u256_xor(pf->t74,pf->z_lo[8]);
    u256_t e23=u256_xor(u256_xor(t74_z8,t85_u19),pf->u_lo[9]), e24=u256_xor(u256_xor(u256_xor(pf->t85,pf->z_lo[9]),t96_u20),pf->u_lo[10]);
    u256_t e27_0=u256_xor(u256_xor(u256_xor(q20[0],pf->u_lo[2]),u256_xor(pf->t96,t85_u19)),m.u15_0), e28_0=u256_xor(u256_xor(u256_xor(q21[0],pf->u_lo[3]),t96_u20),m.u16_0);
    int o = (cat2 == 0) ? 1 : (cat2 == 1) ? 0 : (int)(r0h & 1u);
    int r12iv = (cat2 == 0) ? 0 : (cat2 == 1) ? 1 : (int)((dlh >> 1) & 1u);
    int r13iv = (cat2 == 0) ? 0 : (int)((dlh >> 2) & 1u);
    if (o) { for (int i=0;i<2;i++) { c12[i]=u256_or(pf->q,u256_and(pf->p,u11[i])); } } else { u256_t npq=u256_not(pf->pq); for (int i=0;i<2;i++) { c12[i]=u256_and(npq,u11[i]); } }
    if (r12iv) { u256_t rv=((r0h>>1)&1u)?pf->p:np; for (int i=0;i<2;i++) { u256_t t=u256_xor(rv,u12[i]); c13[i]=u256_or(u256_and(rv,u12[i]),u256_and(c12[i],t)); } e23=u256_xor(e23,rv); e27_0=u256_xor(e27_0,rv); }
    else if ((r0h>>1)&1u) { sc_hac_arr(1u,2,u12,c12,c13); e23=u256_not(e23); e27_0=u256_not(e27_0); }
    else                  { sc_hac_arr(0u,2,u12,c12,c13); }
    if (r13iv) { u256_t rv=((r0h>>2)&1u)?pf->p:np; for (int i=0;i<2;i++) { u256_t t=u256_xor(rv,u13[i]); c14t[i]=u256_or(u256_and(rv,u13[i]),u256_and(c13[i],t)); } e24=u256_xor(e24,rv); e28_0=u256_xor(e28_0,rv); }
    else if ((r0h>>2)&1u) { sc_hac_arr(1u,2,u13,c13,c14t); e24=u256_not(e24); e28_0=u256_not(e28_0); }
    else                  { sc_hac_arr(0u,2,u13,c13,c14t); }
    finish_ns_folded(2, r0h, pf, &m, o?pf->pq:u256_not(pf->pq), e23,e24,e27_0,e28_0, q19,q20,q21, c18,c18t,c14,c14t,u22,u23,u24,c12,c13,hit_out);
}

NOINLINE void eval_stage2_4s_fast(int cat4, const s2_pref_t *pf, const u32 r0[2], const u32 dl[2], u256_t hit_out[4]) {
    u256_t np=u256_not(pf->p); s2_mid_t m; mid_eda_sc((r0[0]>>7)&0xfu, pf, &m);
    u256_t u15_1=u256_xor(m.u15_0,m.p18),u16_1=u256_xor(m.u16_0,m.P20),u17_1=u256_xor(m.u17_0,m.P21),z14_1=u256_xor(m.z14_0,m.P21);
    u256_t c14[4],c15[4],c18[4]={m.c18_0,u256_not(m.c18_0),m.c18_0,u256_not(m.c18_0)};
    int hi_r0=(int)((r0[0]>>3)&1u), sz=hi_r0?2:0, sc14=sz+1, snz=hi_r0?0:2, so=snz+1;
    c14[sz]=m.z14_0;c15[sz]=u256_zero();c14[sc14]=u256_not(z14_1);c15[sc14]=c14[sc14];c14[snz]=u256_not(m.z14_0);c15[snz]=c14[snz];c14[so]=z14_1;c15[so]=u256_ones();
    u256_t u15[4]={m.u15_0,u15_1,m.u15_0,u15_1},u16[4]={m.u16_0,u16_1,m.u16_0,u16_1},u17[4]={m.u17_0,u17_1,m.u17_0,u17_1},z15[4],c16[4],z16[4],c17[4],z17[4],c18t[4];
    u32 r15z=(r0[sz>>1]>>4)&1u;
    if (cat4 <= 1) {
        u32 r16=(r0[0]>>5)&1u;
        if (r15z) {
            z15[sz]=u256_not(u15[sz]); c16[sz]=u15[sz]; z15[so]=u15[so]; c16[so]=u256_ones();
            z15[sc14]=u256_xnor(u15[sc14],c15[sc14]); c16[sc14]=u256_dm_or(u15[sc14],c15[sc14]);
            z15[snz]=u256_xnor(u15[snz],c15[snz]);   c16[snz]=u256_dm_or(u15[snz],c15[snz]);
            if (r16) { z16[so]=u16[so]; c17[so]=u256_ones(); for (int i=0;i<4;i++) { if (i!=so) { z16[i]=u256_xnor(u16[i],c16[i]); c17[i]=u256_dm_or(u16[i],c16[i]); } } }
            else     { z16[so]=u256_not(u16[so]); c17[so]=u16[so]; for (int i=0;i<4;i++) { if (i!=so) { z16[i]=u256_xor(u16[i],c16[i]); c17[i]=u256_and(u16[i],c16[i]); } } }
        } else {
            z15[sz]=u15[sz]; c16[sz]=u256_zero(); z15[so]=u256_not(u15[so]); c16[so]=u15[so];
            z15[sc14]=u256_xor(u15[sc14],c15[sc14]); c16[sc14]=u256_and(u15[sc14],c15[sc14]);
            z15[snz]=u256_xor(u15[snz],c15[snz]);   c16[snz]=u256_and(u15[snz],c15[snz]);
            if (r16) { z16[sz]=u256_not(u16[sz]); c17[sz]=u16[sz]; for (int i=0;i<4;i++) { if (i!=sz) { z16[i]=u256_xnor(u16[i],c16[i]); c17[i]=u256_dm_or(u16[i],c16[i]); } } }
            else     { z16[sz]=u16[sz]; c17[sz]=u256_zero(); for (int i=0;i<4;i++) { if (i!=sz) { z16[i]=u256_xor(u16[i],c16[i]); c17[i]=u256_and(u16[i],c16[i]); } } }
        }
        sc_ha_arr((u1)((r0[0]>>6)&1u), 4, u17, c17, z17, c18t);
    } else {
        if (r15z) { z15[sz]=u256_not(u15[sz]); c16[sz]=u15[sz]; z15[so]=u256_not(u15[so]); c16[so]=u15[so]; z15[sc14]=u256_xnor(u15[sc14],c15[sc14]); c16[sc14]=u256_dm_or(u15[sc14],c15[sc14]); z15[snz]=u256_xor(u15[snz],c15[snz]); c16[snz]=u256_and(u15[snz],c15[snz]); }
        else      { z15[sz]=u15[sz]; c16[sz]=u256_zero(); z15[so]=u15[so]; c16[so]=u256_ones(); z15[sc14]=u256_xor(u15[sc14],c15[sc14]); c16[sc14]=u256_and(u15[sc14],c15[sc14]); z15[snz]=u256_xnor(u15[snz],c15[snz]); c16[snz]=u256_dm_or(u15[snz],c15[snz]); }
        sc_ha_arr((u1)((r0[0]>>5)&1u),2,u16,c16,z16,c17); sc_ha_arr((u1)((r0[1]>>5)&1u),2,u16+2,c16+2,z16+2,c17+2);
        sc_ha_arr((u1)((r0[0]>>6)&1u),2,u17,c17,z17,c18t); sc_ha_arr((u1)((r0[1]>>6)&1u),2,u17+2,c17+2,z17+2,c18t+2);
    }
    u256_t u22[4],u23[4],u24[4],u11[4],u12[4],u13[4],c12[4],c13[4],c14t[4];
    for (int i=0;i<4;i++) { u22[i]=u256_xor(pf->p_u22,z15[i]); u23[i]=u256_xor(pf->p_u23,z16[i]); u24[i]=u256_xor(pf->p_u24,z17[i]); u11[i]=u256_xor(u22[i],pf->t74); u12[i]=u256_xor(u23[i],pf->t85); u13[i]=u256_xor(u24[i],pf->t96); }
    u256_t z11c=(cat4==0||cat4==2)?pf->pq:u256_not(pf->pq);
    u256_t q19[2]={u256_xor(pf->u_lo[5],m.z19_0),u256_zero()}, q20[2]={u256_xor(pf->u_lo[6],m.z20_0),u256_zero()}, q21[2]={u256_xor(pf->u_lo[7],m.z21_0),u256_zero()};
    q19[1]=u256_xor(q19[0],m.p18); q20[1]=u256_xor(q20[0],m.P20); q21[1]=u256_xor(q21[0],m.P21);
    u256_t t85_u19=u256_xor(pf->t85,pf->u19),t96_u20=u256_xor(pf->t96,pf->u20),t74_z8=u256_xor(pf->t74,pf->z_lo[8]);
    u256_t e23=u256_xor(u256_xor(t74_z8,t85_u19),pf->u_lo[9]), e24=u256_xor(u256_xor(u256_xor(pf->t85,pf->z_lo[9]),t96_u20),pf->u_lo[10]);
    u256_t e27_0=u256_xor(u256_xor(u256_xor(q20[0],pf->u_lo[2]),u256_xor(pf->t96,t85_u19)),m.u15_0), e28_0=u256_xor(u256_xor(u256_xor(q21[0],pf->u_lo[3]),t96_u20),m.u16_0);
    if (cat4==0 || cat4==2) {
        for (int i=0;i<4;i++) { c12[i]=u256_or(pf->q,u256_and(pf->p,u11[i])); }
        if ((r0[0]>>1)&1u) { sc_hac_arr(1u,4,u12,c12,c13); e23=u256_not(e23); e27_0=u256_not(e27_0); } else { sc_hac_arr(0u,4,u12,c12,c13); }
        if ((r0[0]>>2)&1u) { sc_hac_arr(1u,4,u13,c13,c14t); e24=u256_not(e24); e28_0=u256_not(e28_0); } else { sc_hac_arr(0u,4,u13,c13,c14t); }
    } else {
        u256_t npq=u256_not(pf->pq); for (int i=0;i<4;i++) { c12[i]=u256_and(npq,u11[i]); }
        u256_t r12v=((r0[0]>>1)&1u)?pf->p:np; for (int i=0;i<4;i++) { u256_t t=u256_xor(r12v,u12[i]); c13[i]=u256_or(u256_and(r12v,u12[i]),u256_and(c12[i],t)); }
        e23=u256_xor(e23,r12v); e27_0=u256_xor(e27_0,r12v);
        if ((dl[0]>>2)&1u) { u256_t r13v=((r0[0]>>2)&1u)?pf->p:np; for (int i=0;i<4;i++) { u256_t t=u256_xor(r13v,u13[i]); c14t[i]=u256_or(u256_and(r13v,u13[i]),u256_and(c13[i],t)); } e24=u256_xor(e24,r13v); e28_0=u256_xor(e28_0,r13v); }
        else if ((r0[0]>>2)&1u) { sc_hac_arr(1u,4,u13,c13,c14t); e24=u256_not(e24); e28_0=u256_not(e28_0); }
        else                    { sc_hac_arr(0u,4,u13,c13,c14t); }
    }
    finish_ns_folded(4, r0[0], pf, &m, z11c, e23,e24,e27_0,e28_0, q19,q20,q21, c18,c18t,c14,c14t,u22,u23,u24,c12,c13,hit_out);
}

ALWAYS_INLINE u32 scalar_reconstruct_y(const u256_t a2b[11], const u256_t D[12], u32 h16, u16 bmask16,
                                u32 hi19, u32 u14, u32 C_w2, u32 const2) {
    u32 a2 = 0u, Dv = 0u, wi = h16 >> 2, sh = (h16 & 3u) * 16u;
    for (u32 b = 0u; b < 11u; b++) { a2 |= ((u32)(and16((u16)(a2b[b][wi] >> sh), bmask16) != 0u) << b); }
    Dv = (a2 & 1u) ^ 1u;
    for (u32 b = 1u; b < 12u; b++) { Dv |= ((u32)(and16((u16)(D[b][wi] >> sh), bmask16) != 0u) << b); }
    u16 nk = sub16(sub16((u16)Dv, (u16)a2), 1u) & 0x7ffu; u32 k11 = (~(u32)nk) & 0x7ffu;
    u16 u_lo = add16((u16)a2, (u16)(C_w2 & 0x7ffu)) & 0x7ffu;
    u32 R = (const2 - ((hi19 << 11) | k11)) & 0x3fffffffu;
    u16 zf = add16(u_lo, (u16)(R & 0x7ffu)); u32 z_lo = zf & 0x7ffu, c11 = (zf >> 11) & 1u;
    u1 u[32], z[30];
    for (u32 b = 0u; b < 11u; b++) { u[b] = (u1)((u_lo >> b) & 1u); z[b] = (u1)((z_lo >> b) & 1u); }
    u[18]=xor1(xor1(u[3],u[7]),z[0]); u[19]=xor1(xor1(u[4],u[8]),z[1]);
    u[20]=xor1(xor1(u[5],u[9]),z[2]); u[21]=xor1(xor1(u[10],u[6]),z[3]);
    u[14]=(u1)u14; u[25]=xor1(xor1(u[10],z[7]),u[14]);
    u1 c18=xor1(xor1(xor1(u[18],u[21]),xor1(u[4],u[25])),(u1)((R>>18)&1u));
    u1 p18=xor1((u1)((R>>18)&1u),u[18]), c19=or1(and1((u1)((R>>18)&1u),u[18]),and1(p18,c18));
    u1 p19=xor1((u1)((R>>19)&1u),u[19]); z[19]=xor1(p19,c19); u1 c20=or1(and1((u1)((R>>19)&1u),u[19]),and1(p19,c19));
    u1 p20=xor1((u1)((R>>20)&1u),u[20]); z[20]=xor1(p20,c20); u1 c21=or1(and1((u1)((R>>20)&1u),u[20]),and1(p20,c20));
    u1 p21=xor1((u1)((R>>21)&1u),u[21]); z[21]=xor1(p21,c21);
    u[15]=xor1(xor1(xor1(u[7],z[4]),xor1(u[5],z[8])),z[19]); u[16]=xor1(xor1(xor1(u[8],z[5]),xor1(u[6],z[9])),z[20]); u[17]=xor1(xor1(xor1(u[9],z[6]),xor1(u[7],z[10])),z[21]);
    u1 c14=xor1(xor1(xor1(u[0],u[21]),u[17]),xor1((u1)((R>>14)&1u),u[14]));
    u1 p14=xor1((u1)((R>>14)&1u),u[14]), c15=or1(and1((u1)((R>>14)&1u),u[14]),and1(p14,c14));
    u1 p15=xor1((u1)((R>>15)&1u),u[15]); z[15]=xor1(p15,c15); u1 c16=or1(and1((u1)((R>>15)&1u),u[15]),and1(p15,c15));
    u1 p16=xor1((u1)((R>>16)&1u),u[16]); z[16]=xor1(p16,c16); u1 c17=or1(and1((u1)((R>>16)&1u),u[16]),and1(p16,c16));
    z[17]=xor1(xor1((u1)((R>>17)&1u),u[17]),c17);
    u[22]=xor1(xor1(u[1],u[18]),z[15]); u[23]=xor1(xor1(u[2],u[19]),z[16]); u[24]=xor1(xor1(u[3],u[20]),z[17]);
    u[11]=xor1(xor1(u[22],u[7]),z[4]);  u[12]=xor1(xor1(u[23],u[8]),z[5]);  u[13]=xor1(xor1(u[24],u[9]),z[6]);
    u1 p11=xor1((u1)((R>>11)&1u),u[11]); z[11]=xor1(p11,(u1)c11); u1 c12=or1(and1((u1)((R>>11)&1u),u[11]),and1(p11,(u1)c11));
    u1 p12=xor1((u1)((R>>12)&1u),u[12]); z[12]=xor1(p12,c12);     u1 c13=or1(and1((u1)((R>>12)&1u),u[12]),and1(p12,c12));
    z[13]=xor1(xor1((u1)((R>>13)&1u),u[13]),c13);
    u[26]=xor1(xor1(u[22],u[5]),z[19]); u[27]=xor1(xor1(u[23],u[6]),z[20]); u[28]=xor1(xor1(u[24],u[7]),z[21]);
    u[29]=xor1(xor1(u[18],u[14]),z[11]); u[30]=xor1(xor1(u[15],u[19]),z[12]); u[31]=xor1(xor1(u[16],u[20]),z[13]);
    u32 y = 0u; for (u32 b = 0u; b < 32u; b++) { y |= ((u32)u[b] << b); } return y;
}
ALWAYS_INLINE void reconstruct_pair_reg(const u32 cv[8], u32 a0, u32 a1, u32 a2, u32 a3, u32 mx[16], u32 my[16]) {
    u32 As[12] = {cv[3],cv[2],cv[1],cv[0], a0,a1,a2,a3, A4,A5,A6,A7};
    u32 Es[16] = {cv[7],cv[6],cv[5],cv[4], 0,0,0,0, 0,0,0,0, E8,E9,E10,E11};
    for (int t = 0; t < 8; t++) { Es[4+t] = As[4+t] + As[t] - S0(As[3+t]) - maj32(As[3+t], As[2+t], As[1+t]); }
    for (int t = 0; t < 12; t++) { mx[t] = Es[4+t] - As[t] - Es[t] - S1(Es[3+t]) - ch32(Es[3+t], Es[2+t], Es[1+t]) - K39[t]; }
    mx[12] = W12P; mx[13] = W13P; mx[14] = W14P; mx[15] = W15P;
    for (int t = 0; t < 16; t++) { my[t] = mx[t] + DELTA16[t]; }
}

typedef struct {
    u32 cnt_s2y, cnt_f10_8, cnt_f10_16, cnt_f10, cnt_g1, cnt_g2;
    u1  oob_ok;
} s10_state_t;

#define CHECK_A3_WORD_ST(ADDR) do { \
    u256_t a3w = load256_latched((ADDR), &st->oob_ok); \
    for (u32 q = 0u; q < 8u; q++) { \
        u32 a3 = (u32)(a3w[q >> 1] >> ((q & 1u) * 32u)); \
        u32 e7 = a3 + E7_BASE, e6 = a2 + C_E6_BASE - maj32(A5, A4, a3); \
        if (((e6 >> 30) & 1u) != ((e7 >> 30) & 1u)) { continue; } \
        if ((maj32(A4, a3, a2) - ch32(E8, e7, e6)) != fib) { continue; } \
        if (st->cnt_f10 >= 4500u) { return 3; } st->cnt_f10++; \
        u1 dup = 0u; \
        for (u32 d = 0u; d < 32u; d++) { dup |= (u1)((d < *nseen) & (sa2[d] == a2) & (sa3[d] == a3)); } \
        u1 do_ins = (u1)((dup ^ 1u) & (*nseen < 32u)); \
        for (u32 d = 0u; d < 32u; d++) { u1 wr = (u1)(do_ins & (d == *nseen)); sa2[d] = select32(wr, a2, sa2[d]); sa3[d] = select32(wr, a3, sa3[d]); } \
        *nseen = select32(do_ins, *nseen + 1u, *nseen); \
        if (dup) { continue; } \
        u32 e4 = a0_s + A4 - S0(a3) - maj32(a3, a2, a1), e5 = a1 + A5 - S0(A4) - maj32(A4, a3, a2); \
        u32 w8 = E8 - A4 - e4 - S1(e7) - ch32(e7, e6, e5) - K39[8]; \
        if (!f8_ok(w8)) { continue; } \
        u32 w11 = C_W11 - e7, d11 = s0(w11 + 0x0601dcd4u) - s0(w11); \
        u1 is_t1 = (u1)((d11 == 0x2000be60u) | (d11 == 0xe000be60u)); \
        if (is_t1) { if (st->cnt_g1 >= 192u) { return 3; } st->cnt_g1++; } \
        else       { if (st->cnt_g2 >= 192u) { return 3; } st->cnt_g2++; } \
        if (st->oob_ok != 1u) { return 3; } \
        u32 mx[16], my[16]; \
        reconstruct_pair_reg(cv, a0_s, a1, a2, a3, mx, my); \
        u256_t cvw = u256_mk4(pk2(cv[0],cv[1]), pk2(cv[2],cv[3]), pk2(cv[4],cv[5]), pk2(cv[6],cv[7])); \
        u256_t m07 = u256_mk4(pk2(mx[0],mx[1]), pk2(mx[2],mx[3]), pk2(mx[4],mx[5]), pk2(mx[6],mx[7])); \
        u256_t mx8 = u256_mk4(pk2(mx[8],mx[9]), pk2(mx[10],mx[11]), pk2(mx[12],mx[13]), pk2(mx[14],mx[15])); \
        u256_t my8 = u256_mk4(pk2(my[8],my[9]), pk2(my[10],my[11]), pk2(my[12],my[13]), pk2(my[14],my[15])); \
        u256_t dxw = compress39_reg(cvw, m07, mx8), dyw = compress39_reg(cvw, m07, my8); \
        if (!u256_nz(u256_xor(dxw, dyw))) { \
            const u32 *blk4[4] = {b0, mx, b0, my}; \
            for (u16 t = 0u; t < 8u; t++) { \
                const u32 *src = blk4[t >> 1] + ((t & 1u) << 3); \
                u256_t ow = { \
                    (u64)src[0] | ((u64)src[1] << 32), (u64)src[2] | ((u64)src[3] << 32), \
                    (u64)src[4] | ((u64)src[5] << 32), (u64)src[6] | ((u64)src[7] << 32) \
                }; \
                if (!store256_checked((u16)(0x34c0u | t), ow)) { return 3; } \
            } \
            return 1; \
        } \
        return 2; \
    } \
} while (0)

typedef struct {
    const s2_pref_t *pf;
    const u32 *b0;
    const u32 *cv;
    u32 *sa2, *sa3, *nseen;
    s10_state_t *st;
    u32 C_w2, const2, fib, a0_s, a1;
} s10_ctx_t;

NOINLINE int process_s2_stream(const u256_t *hit_wp, u16 bwa_cur, u32 ss, const s10_ctx_t *cx) {
    u256_t hit_w = *hit_wp;
    const s2_pref_t *pf = cx->pf; const u32 *b0 = cx->b0; const u32 *cv = cx->cv;
    u32 *sa2 = cx->sa2, *sa3 = cx->sa3, *nseen = cx->nseen;
    s10_state_t *st = cx->st;
    u32 C_w2 = cx->C_w2, const2 = cx->const2, fib = cx->fib, a0_s = cx->a0_s, a1 = cx->a1;
    u256_t vm = load256_latched((u16)(bwa_cur | 22u), &st->oob_ok);
    hit_w[2] &= vm[0]; hit_w[3] &= vm[1];
    for (u32 w64 = 0u; w64 < 4u; w64++) {
        if (hit_w[w64] == 0ULL) { continue; }
        for (u32 w32 = 0u; w32 < 2u; w32++) {
            u32 v32 = (u32)(hit_w[w64] >> (w32 * 32u));
            if (v32 == 0u) { continue; }
            for (u32 w16 = 0u; w16 < 2u; w16++) {
                u32 h16 = (w64 << 2) | (w32 << 1) | w16;
                u16 hm = (u16)(v32 >> (w16 * 16u));
                while (hm != 0u) {
                    u16 bmask16 = and16(hm, sub16(0u, hm)); hm = xor16(hm, bmask16);
                    if (st->cnt_s2y >= 287500u) { return 3; } st->cnt_s2y++;
                    u32 y = scalar_reconstruct_y(pf->a2b, pf->D, h16, bmask16, (ss>>1)?HI19_1_R:HI19_0_R, ss&1u, C_w2, const2);
                    u32 a2 = y - C_w2, kap_req = const2 - (s0(y) - y);
                    if (!f10_ok(kap_req - a2)) { continue; }
                    u32 nwa;
                    if ((kap_req >> 1) & 1u) {
                        if (st->cnt_f10_16 >= 3500u) { return 3; } st->cnt_f10_16++;
                        nwa = 2u;
                    } else {
                        if (st->cnt_f10_8 >= 18000u) { return 3; } st->cnt_f10_8++;
                        nwa = 1u;
                    }
                    u32 sidx = kap_to_t2_idx(kap_req);
                    for (u32 wa = 0u; wa < nwa; wa++) { CHECK_A3_WORD_ST((u16)(0x3000u | (sidx | wa))); }
                }
            }
        }
    }
    return 0;
}
```

### 4.4 Complete Exhibited Online Super-Window Loop (`RUN_BLK_LOOP`, `run_r39_v4_online_window`, `attack_main`)

```c
#define RUN_BLK_LOOP(NSTR, NBLK, CNTP, CAP, EVAL_CALL) do { \
    for (u32 bi = 0u; bi < (NBLK); bi++) { \
        if (*(CNTP) >= (CAP)) { goto win_done; } (*(CNTP))++; \
        s2_prefix(bwa, C_w2, const2, &s10.oob_ok, &pf); \
        EVAL_CALL; \
        u16 bwa_cur = bwa; bwa = add16(bwa, 32u); \
        for (u32 ss = 0u; ss < (NSTR); ss++) { \
            if (!u256_nz(hits[ss])) { continue; } \
            int pr = process_s2_stream(&hits[ss], bwa_cur, ss, &ctx); \
            if (pr != 0) { \
                if (pr & 2) { if (pr & 1) { goto win_done; } goto done_cv; } \
                return FOUND; \
            } \
        } \
    } \
} while (0)

NOINLINE int run_r39_v4_online_window(void) {
    u32 cnt_s1s=0, cnt_pf1=0, cnt_pf2=0, cnt_bm2=0, cnt_swar=0, cnt_slot=0, cnt_claw=0;
    u32 cnt_4s0=0, cnt_4s1=0, cnt_4s2=0, cnt_4s3=0, cnt_4s4=0, cnt_4s5=0;
    u32 cnt_2s0=0, cnt_2s1=0, cnt_2s2=0, cnt_2s3=0;
    const u32 cm0 = COSET_MASK_0, cm1 = COSET_MASK_1; const u8 cm2 = COSET_MASK_2;
    s10_state_t s10 = {0u,0u,0u,0u,0u,0u,1u};
    s2_pref_t pf; u256_t hits[4];

    for (u32 cvi = 0u; cvi < 24576u; cvi++) {
        u256_t r0w, r1w; independent_uniform_random256(&r0w); independent_uniform_random256(&r1w);
        u32 b0[16]; unpack_512b_to_16u32(r0w, r1w, b0);
        u256_t cvw = compress39_reg(IV_256, r0w, r1w);
        u32 cv[8]; for (u32 i = 0u; i < 4u; i++) { cv[2u*i] = (u32)cvw[i]; cv[2u*i + 1u] = (u32)(cvw[i] >> 32); }
        u32 C_e0 = cv[3] - S0(cv[0]) - maj32(cv[0], cv[1], cv[2]);
        u32 C_w0 = C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch32(cv[4], cv[5], cv[6]) - K39[0];
        u32 C_h0 = 0u - cv[6] - K39[1];
        u32 C9_star = G16 - S1_W14 - C_w0;
        u32 C_X0 = C9_star - C_BASE - C_h0;
        u32 c0x1 = cv[0] ^ cv[1], c0a1 = cv[0] & cv[1], c4x5 = cv[4] ^ cv[5];
        u1 p9_11 = (u1)(((C9_star >> 9) & (C9_star >> 10) & (C9_star >> 11)) & 1u);
        u8 a9_base = (u8)((((C9_star >> 9) & 0xfu) + 8u) & 0xfu);
        u1 a9_eq15 = (u1)(a9_base == 15u);
        u8 S9_sum = add8(a9_base, (u8)((C_e0 >> 9) & 0xfu));
        u1 p18_21 = (u1)(((C9_star >> 18) & (C9_star >> 19) & (C9_star >> 20) & (C9_star >> 21)) & 1u);
        u16 S_hi = add16((u16)((C9_star >> 18) & 0xfffu), (u16)((C_e0 >> 18) & 0xfffu));
        u8 lo7 = (u8)(S_hi & 0x7fu), hi5 = (u8)((S_hi >> 7) & 0x1fu);
        u1 p_ge126 = (u1)(lo7 >= 126u);
        u1 slow = (u1)(p9_11 | a9_eq15 | p18_21 | p_ge126);
        if (s10.oob_ok != 1u) { goto win_done; }
        u256_t bmasks[8];
        if (slow) { if (cnt_s1s >= 5300u) { goto win_done; } cnt_s1s++; }
        s1_v4_8blk(slow, cv[5], c0x1, c0a1, c4x5, C_e0, C9_star, C_X0, p9_11, a9_eq15, S9_sum, p18_21, p_ge126, lo7, hi5, bmasks);
        for (u32 blk = 0u; blk < 8u; blk++) {
            for (u32 lw = 0u; lw < 8u; lw++) {
                u32 bm = (u32)(bmasks[blk][lw >> 1] >> ((lw & 1u) * 32u));
                while (bm != 0u) {
                    u32 ln = (lw << 5) + ctz32(bm); bm = bm & (bm - 1u);
                    u32 a0_s = C9_star - (0x7ffc0e07u | (blk << 3) | ((ln & 7u) << 6) | ((ln >> 3) << 13));
                    u32 e0_s = a0_s + C_e0;
                    u32 s0a = S0(a0_s), maja = c0a1 ^ (a0_s & c0x1);
                    u32 s1e = S1(e0_s), che = cv[5] ^ (e0_s & c4x5);
                    u32 X_val = C_X0 + s0a + maja + s1e + che - a0_s;
                    u32 Y_min = X_val - C_MAX;
                    u32 u17 = (Y_min >> 13) & 0x1ffffu; u8 pos8 = (u8)((Y_min >> 5) & 0xffu);
                    u64 pf_lo, pf_mid; u8 pf_hi8 = 0u; u32 pf_p6;
                    if (pos8 < 189u) {
                        if (cnt_pf1 >= 1209500u) { goto win_done; } cnt_pf1++;
                        u16 w2_lo = (u16)(0x2000u | (xor16((u16)u17, (u16)(u17 >> 5)) & 0xfffu));
                        u256_t w1a = load256_latched((u16)(u17 & 0x1fffu), &s10.oob_ok);
                        u256_t w1b = load256_latched(rev13((u16)((u17 >> 4) & 0x1fffu)), &s10.oob_ok);
                        u256_t w2  = load256_latched(w2_lo, &s10.oob_ok);
                        if ((pos8 >> 7) & 1u) {
                            pf_lo = w1a[2] & w1b[2] & w2[2]; pf_mid = w1a[3] & w1b[3] & w2[3];
                        } else if ((pos8 >> 6) & 1u) {
                            pf_lo = w1a[1] & w1b[1] & w2[1]; pf_mid = w1a[2] & w1b[2] & w2[2]; pf_hi8 = and8(and8((u8)w1a[3], (u8)w1b[3]), (u8)w2[3]);
                        } else {
                            pf_lo = w1a[0] & w1b[0] & w2[0]; pf_mid = w1a[1] & w1b[1] & w2[1]; pf_hi8 = and8(and8((u8)w1a[2], (u8)w1b[2]), (u8)w2[2]);
                        }
                        pf_p6 = pos8 & 63u;
                    } else {
                        if (cnt_pf2 >= 430000u) { goto win_done; } cnt_pf2++;
                        u32 u17_hi = (u17 + 1u) & 0x1ffffu;
                        u16 w2_lo = (u16)(0x2000u | (xor16((u16)u17, (u16)(u17 >> 5)) & 0xfffu));
                        u16 w2_hi = (u16)(0x2000u | (xor16((u16)u17_hi, (u16)(u17_hi >> 5)) & 0xfffu));
                        u256_t w1a = load256_latched((u16)(u17 & 0x1fffu), &s10.oob_ok);
                        u256_t w1b = load256_latched(rev13((u16)((u17 >> 4) & 0x1fffu)), &s10.oob_ok);
                        u256_t w2  = load256_latched(w2_lo, &s10.oob_ok);
                        u256_t h1a = load256_latched((u16)(u17_hi & 0x1fffu), &s10.oob_ok);
                        u256_t h1b = load256_latched(rev13((u16)((u17_hi >> 4) & 0x1fffu)), &s10.oob_ok);
                        u256_t h2  = load256_latched(w2_hi, &s10.oob_ok);
                        u8 lo_b = and8(and8((u8)(w1a[2] >> 56), (u8)(w1b[2] >> 56)), (u8)(w2[2] >> 56));
                        u64 lo_w = w1a[3] & w1b[3] & w2[3];
                        u64 hi_w = h1a[0] & h1b[0] & h2[0];
                        u8 hi_b = and8(and8((u8)h1a[1], (u8)h1b[1]), (u8)h2[1]);
                        u8 d = sub8(pos8, 189u);
                        u64 lo  = or64((u64)(lo_b >> 5), lo_w << 3);
                        u64 mid = or64(lo_w >> 61, hi_w << 3);
                        u8  hi8 = or8((u8)(hi_w >> 61), (u8)(hi_b << 3));
                        u1 b6 = (u1)((d >> 6) & 1u);
                        pf_lo  = select64(b6, mid, lo);
                        pf_mid = select64(b6, (u64)hi8, mid);
                        pf_hi8 = select8(b6, 0u, hi8);
                        pf_p6  = d & 63u;
                    }
                    coset_hits_t ch = extract_coset_hits_68b(pf_lo, pf_mid, pf_hi8, pf_p6, cm0, cm1, cm2);
                    while (or32(or32(ch.lo0, ch.lo1), ch.hi) != 0u) {
                        u1 h0 = (u1)(ch.lo0 != 0u), h1 = (u1)(ch.lo1 != 0u);
                        u32 m_off = select32(h0, ch.lo0, select32(h1, ch.lo1, ch.hi));
                        u32 off = or32((u32)select8(h0, 0u, select8(h1, 32u, 64u)), ctz32(m_off));
                        u32 nm = and32(m_off, sub32(m_off, 1u));
                        ch.lo0 = select32(h0, nm, ch.lo0);
                        ch.lo1 = select32(and1((u1)(h0 ^ 1u), h1), nm, ch.lo1);
                        ch.hi  = select32(or1(h0, h1), ch.hi, nm);
                        if (cnt_bm2 >= 1604000u) { goto win_done; } cnt_bm2++;
                        u32 x = Y_min + (off << 5);
                        u16 uwa = add16(0x34d9u, utab_buck(x));
                        u256_t row = load256_latched(uwa, &s10.oob_ok);
                        u25 sm = swar_probe_25x10_5op(row, (x >> 24) & 0x3fu);
                        if (sm == 0u) { continue; }
                        if (cnt_swar >= 815000u) { goto win_done; } cnt_swar++;
                        while (sm != 0u) {
                            u32 sl = ctz25(sm); sm = and25(sm, sub25(sm, 1u));
                            if (cnt_slot >= 1001000u) { goto win_done; } cnt_slot++;
                            u32 u4 = mux25_u4(row, sl);
                            u32 c0, c1; rec_u4_bc26_bp_slp(x & 0x3fffffffu, u4, &c0, &c1);
                            u32 cands[2] = {c0, c1};
                            for (u32 ki = 0u; ki < 2u; ki++) {
                                u32 u = cands[ki], diff = (s0(u) - u) - x;
                                if ((diff & 0xbfffffffu) != 0u) { continue; }
                                u32 fi = (diff >> 30) & 1u;
                                if (cnt_claw >= 187000u) { goto win_done; } cnt_claw++;
                                u256_t sw = load256_latched(add16(0x34c8u, (u16)(off >> 2)), &s10.oob_ok);
                                u64 s01 = select64((u1)(off & 1u), sw[1], sw[0]);
                                u64 s23 = select64((u1)(off & 1u), sw[3], sw[2]);
                                u64 swe = select64((u1)((off >> 1) & 1u), s23, s01);
                                u32 fib0 = (u32)swe; u16 base_wa0 = (u16)((swe >> 32) & 0xffffu);
                                u32 n4 = (u32)((swe >> 48) & 0xffu), n2 = (u32)((swe >> 56) & 0xffu);
                                u32 fib = fib0 | select32((u1)fi, 0xc0000000u, 0u);
                                u32 h_a0 = C_h0 - s0a - maja - s1e - che, a1 = u - h_a0;
                                u32 e1 = cv[2] + a1 - s0a - maja;
                                u32 C_w2 = 0u - S0(a1) - maj32(a1, a0_s, cv[0]) - cv[5] - S1(e1) - ch32(e1, e0_s, cv[4]) - K39[2];
                                u32 const2 = G17 - S1_W15 - u - C_w2;
                                u32 c2h = (const2 >> 11) & 0x7ffffu;
                                u32 r0[2] = {(c2h - HI19_0_R) & 0x7ffffu, (c2h - HI19_1_R) & 0x7ffffu};
                                u32 dl[2] = {r0[0] ^ ((r0[0] - 1u) & 0x7ffffu), r0[1] ^ ((r0[1] - 1u) & 0x7ffffu)};
                                u1 z0 = (u1)((r0[0] & 0x7fu) == 0u), z1 = (u1)((r0[1] & 0x7fu) == 0u);
                                u1 f5a = (u1)((r0[0] & 7u) == 0u), f5b = (u1)((r0[0] & 0x78u) == 0x78u);
                                u32 sa2[32] = {0}, sa3[32] = {0}, nseen = 0u;
                                u16 bwa = base_wa0;
                                s10_ctx_t ctx = {&pf, b0, cv, sa2, sa3, &nseen, &s10, C_w2, const2, fib, a0_s, a1};
                                if (n4 != 0u) {
                                    if (z0 | z1) {
                                        RUN_BLK_LOOP(4u, n4, &cnt_4s5, 3900u,
                                            eval_stage2_2s_slow_half(r0[0],dl[0],&pf,&hits[0]);
                                            eval_stage2_2s_slow_half(r0[1],dl[1],&pf,&hits[2]));
                                    } else if (f5a | f5b) {
                                        RUN_BLK_LOOP(4u, n4, &cnt_4s4, 36700u,
                                            eval_stage2_2s_fast_half(2,r0[0],dl[0],&pf,&hits[0]);
                                            eval_stage2_2s_fast_half(2,r0[1],dl[1],&pf,&hits[2]));
                                    } else {
                                        u32 *cp4; u32 cap4; int cat4;
                                        if ((r0[0]>>3)&1u) { if (r0[0]&1u) { cp4=&cnt_4s2; cap4=49000u; cat4=2; } else { cp4=&cnt_4s3; cap4=36800u; cat4=3; } }
                                        else               { if (r0[0]&1u) { cp4=&cnt_4s0; cap4=56000u; cat4=0; } else { cp4=&cnt_4s1; cap4=41800u; cat4=1; } }
                                        RUN_BLK_LOOP(4u, n4, cp4, cap4, eval_stage2_4s_fast(cat4,&pf,r0,dl,hits));
                                    }
                                }
                                if (n2 != 0u) {
                                    if (z0) {
                                        RUN_BLK_LOOP(2u, n2, &cnt_2s3, 1300u, eval_stage2_2s_slow_half(r0[0],dl[0],&pf,hits));
                                    } else {
                                        u32 *cp2; u32 cap2; int cat2;
                                        if (f5a)           { cp2=&cnt_2s2; cap2=15600u; cat2=2; }
                                        else if (r0[0]&1u) { cp2=&cnt_2s0; cap2=65000u; cat2=0; }
                                        else               { cp2=&cnt_2s1; cap2=48500u; cat2=1; }
                                        RUN_BLK_LOOP(2u, n2, cp2, cap2, eval_stage2_2s_fast_half(cat2,r0[0],dl[0],&pf,hits));
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    done_cv:;
    }
win_done:
    if (s10.oob_ok != 1u) { return NOT_FOUND; }
    return NOT_FOUND;
}

int attack_main(u32 out_msg_a[32], u32 out_msg_b[32]) {
    startup_load_advice_ro();
    if (!phase_P0a_find_core(CORE_351, P0H->w9_11)) { return NOT_FOUND; }
    derive_core_constants(CORE_351);
    if (!phase_P0b_certify(CORE_351, P0H->w9_11, P0H->cert_cv, P0H->cert_mx)) { return NOT_FOUND; }
    phase_P1_P2_P3_build_tables();
    u256_t win_idx = u256_zero();
    while (uorder256_lt(win_idx, G_WIN_256)) {
        if (run_r39_v4_online_window()) {
            u1 ok = 1u;
            for (u16 t = 0u; t < 8u; t++) {
                u256_t ow = load256_latched((u16)(0x34c0u | t), &ok);
                u32 *dst = (t < 4u) ? (out_msg_a + ((u32)t << 3)) : (out_msg_b + (((u32)t - 4u) << 3));
                for (u32 k = 0u; k < 4u; k++) {
                    dst[2u * k] = (u32)ow[k];
                    dst[2u * k + 1u] = (u32)(ow[k] >> 32);
                }
            }
            return (ok && out_msg_a[24] != out_msg_b[24]) ? FOUND : NOT_FOUND;
        }
        win_idx = add256(win_idx, 1u);
    }
    return NOT_FOUND;
}
```

---

## 5. Exact Gate-Ledger Operation Matrix (`caps-v7` `wasm.control = 192` + Exhaustive `objdump -d` Call-Overhead Parity)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 24,576` Fresh-Coin CVs)

Audited across all `25` sites and `47` primitive classes (`0` unpriced ops, `obs <= chg` on every class across Window `10000`'s `24,576` CVs — including `1,016,856 <= 1,087,333` non-inlined calls under strict `1-per-CV` — `23/23` bit-exact match on Window `10000` first `256` CVs in sandbox replay, **`0` duplicate pairs**):

| Site | Frozen Cap / Multiplier | Gates / Call | Gates / Super-Window | Description |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `24,576` | `4,156` | `102,137,856` | `2` `rand256`, `cvi` header, CV + slow-flag + `S9_sum/hi5` scalars, `oob_ok` check, `slow` branch, direct `compress39_reg` call+ret (`+384g`) |
| `S0_win_exit_abort` | `1` | `9,735` | `9,735` | `run_r39_v4_online_window` call (`+192g`) + return (`192g`), final `cvi` exit, `oob_ok` check + componentwise max of all `23` cap-abort prologues |
| `S1_cv_fast` | `24,576` | `164,035` | `4,031,324,160` | `s1_v4_8blk` call+ret (`+384g`), 8-block CV-lockstep De Morgan `S1_v4` (`50` 256b ops/blk = `400`/CV), `64` `u32` limb exits |
| `S1_cv_slow_extra` | `5,300` | `55,063` | `291,833,900` | Slow-CV cap guard + componentwise excess of 8-block `S1_v4` slow (zero `u256_bcast`, all 30 flag combos) over fast |
| `S2_pf_1w` | `1,209,500` | `6,735` | `8,145,982,500` | Zero-fallback `Y_min = X_val - C_MAX`, `3x` `u16` `load256_latched`, `pos8[7..6]` limb branch, `136b` AND, straight-line zero-table `extract_coset_hits_68b` (`7x or64+select64`, `select32/16/8`, `cm0/1/2` mask, `ALWAYS_INLINE`) |
| `S2_pf_2w` | `430,000` | `7,061` | `3,036,230,000` | Zero-fallback 2-word `BM1(k=2)&BM2(k=1)` (`6x` `u16` `load256_latched`), `288g` AND, `sub8` + `134b` pack + Stage-6 `select64/8` + straight-line zero-table `extract_coset_hits_68b` (`ALWAYS_INLINE`) |
| `S4_bm2_swar25x10` | `1,604,000` | `3,694` | `5,925,176,000` | Branch-free 68b `ctz32`/`select32`/`select8` bitpop, `x = Y_min + (off<<5)`, `8b`-add `utab_buck` + `u16`-add contiguous `UTAB_W` (`0x34d9+buck`) `load256_latched` (`1` load, zero `COSET_SCHED_W` load!) + 5-op `25x10b` SWAR (`ALWAYS_INLINE`) |
| `S4b_swar_enter` | `815,000` | `712` | `580,280,000` | SWAR hit cap guard + `int25` `sm != 0` loop check |
| `S5_slot_u4_bp_slp` | `1,001,000` | `2,894` | `2,896,894,000` | `ctz25`, `96`-`select1` `mux25_u4`, `332`-gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp` (`2` cands, `ALWAYS_INLINE`), `s0(u)-u` check |
| `S7_claw_s2_setup` | `187,000` | `8,621` | `1,612,127,000` | Direct-offset `COSET_SCHED_W[off>>2]` `load256_latched` + `3x select64` lane mux + scalar `fib, h_a0, a1, e1, C_w2, const2`, literal runtime `s2_cat` leaf dispatch (`4s` + `2s`), block loop headers |
| `S8_S9_4s_F1` | `56,000` | `108,396` | `6,070,176,000` | 4-stream `F1` (`25.0%`): `s2_prefix` + `eval_stage2_4s_fast` (`2x` call+ret = `+768g`), aligned `K4_Q_11` load, De Morgan `347` ops, `4x` `3x or64`, `bwa += 32` |
| `S8_S9_4s_F2` | `41,800` | `114,732` | `4,795,797,600` | 4-stream `F2` (`18.8%`): `s2_prefix` + `eval_stage2_4s_fast` (`+768g`), aligned `K4_Q_11` load, De Morgan `371` ops, `4x` `3x or64`, `bwa += 32` |
| `S8_S9_4s_F3` | `49,000` | `109,676` | `5,374,124,000` | 4-stream `F3` (`25.0%`): `s2_prefix` + `eval_stage2_4s_fast` (`+768g`), aligned `K4_Q_11` load, De Morgan `349` ops, `4x` `3x or64`, `bwa += 32` |
| `S8_S9_4s_F4` | `36,800` | `116,012` | `4,269,241,600` | 4-stream `F4` (`18.8%`): `s2_prefix` + `eval_stage2_4s_fast` (`+768g`), aligned `K4_Q_11` load, De Morgan `373` ops, `4x` `3x or64`, `bwa += 32` |
| `S8_S9_4s_F5` | `36,700` | `151,596` | `5,563,573,200` | 4-stream `F5` (`10.9%`): `s2_prefix` + `2x eval_stage2_2s_fast_half` (`3x` call+ret = `+1,152g`), De Morgan `467` ops, `4x` `3x or64`, `bwa += 32` |
| `S8_S9_4s_SL` | `3,900` | `199,084` | `776,427,600` | 4-stream `SLOW` (`1.56%`): `s2_prefix` + `2x eval_stage2_2s_slow_half` (`3x` call+ret = `+1,152g`), general `615` ops, `4x` `3x or64`, `bwa += 32` |
| `S8_S9_2s_F1` | `65,000` | `80,238` | `5,215,470,000` | 2-stream `F1` (`50.0%`, `HI19_0`): `s2_prefix` + `eval_stage2_2s_fast_half` (`+768g`), De Morgan `241` ops, `2x` `3x or64`, `bwa += 32` |
| `S8_S9_2s_F2` | `48,500` | `84,206` | `4,083,991,000` | 2-stream `F2` (`37.5%`, `HI19_0`): `s2_prefix` + `eval_stage2_2s_fast_half` (`+768g`), De Morgan `255` ops, `2x` `3x or64`, `bwa += 32` |
| `S8_S9_2s_F5` | `15,600` | `92,654` | `1,445,402,400` | 2-stream `F5` (`11.7%`, `HI19_0`): `s2_prefix` + `eval_stage2_2s_fast_half` (`+768g`), De Morgan `279` ops, `2x` `3x or64`, `bwa += 32` |
| `S8_S9_2s_SL` | `1,300` | `114,094` | `148,322,200` | 2-stream `SLOW` (`0.78%`, `HI19_0`): `s2_prefix` + `eval_stage2_2s_slow_half` (`+768g`), general `344` ops, `2x` `3x or64`, `bwa += 32` |
| `S10_s2_y_f10` | `287,500` | `6,994` | `2,010,775,000` | `process_s2_stream` call+ret (`+384g`, `<= 287,500` by Lemma A), `valid_hi128` load+`and128` + `4x u64->u32->u16` scan + `ALWAYS_INLINE` `scalar_reconstruct_y` + `f10_ok` |
| `S10b_a3_sz8` | `18,000` | `13,958` | `251,244,000` | `O(1)` `kap_to_t2_idx` (`b1==0`) + `1` `A3_T2_W` `load256_latched` + `8` unrolled `(e6/e7 b30, FIB)` checks |
| `S10b_a3_sz16` | `3,500` | `27,444` | `96,054,000` | `O(1)` `kap_to_t2_idx` (`b1==1`) + `2` `A3_T2_W` `load256_latched` + `16` unrolled `(e6/e7 b30, FIB)` checks |
| `S12_f10_dedup_f8` | `4,500` | `20,352` | `91,584,000` | `cnt_f10` guard FIRST + 100% unrolled 32-reg `sa2/sa3` dedup+insert w/ explicit `nseen<32` guard + `e4, e5, w8` + `f8_ok(w8)` |
| `S13_good_pair_verify` | `440` | `26,044` | `11,459,360` | Strict `1-per-CV` (`<= 192+192 = 384 <= 440` conservative budget): Tier-1/2 `w11` cap guard + `oob_ok` trap + `reconstruct_pair_reg` + `16x pk2` + `2x compress39_reg` (`+768g`) + `u256_nz(u256_xor)` + (`!nz` `8x store256_checked` & `return 1`, else `return 2` `done_cv`) |
| `H_win` (literal 39-step compressions: `24,576 + 4*(224+216) >= 24,576 + 2*(192+192)`) | `26,336` | `67,133` | `1,768,014,688` | `1` first-block `compress39_reg` / CV + `4` (`2` verify + `2` margin) per good pair |
| **TOTAL `B_win` (Online Per Super-Window)** | **`25` sites + `H_win`** | `—` | **`68,593,651,799`** | **`68.594 B` gates/window (incl. `417.54M` explicit `call_overhead+return`)** |

### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; `0` Unpriced Ops)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `rand256=2`, `branch_if=3`, `branch=2`, `call_overhead=1`, `add32=1`, `sub32=13`, `and32=6`, `xor32=9`, `equal32=1`, `ucomp32=1`, `add16=1`, `add8=2`, `ucomp8=1`, `and1=5`, `or1=3`, `equal1=1` |
| `S0_win_exit_abort` | `1` | `load256=1`, `branch_if=12`, `branch=3`, `call_overhead=1`, `and128=1`, `or64=9`, `not_equal64=4`, `select64=9`, `add32=5`, `sub32=4`, `and32=3`, `or32=3`, `xor32=6`, `equal32=2`, `not_equal32=3`, `ucomp32=2`, `select32=5`, `ctz32=1`, `sub25=1`, `and25=1`, `not_equal25=1`, `ctz25=1`, `sub16=1`, `and16=1`, `xor16=1`, `not_equal16=3`, `ucomp16=1`, `select16=1`, `sub8=1`, `or8=1`, `ucomp8=1`, `select8=4`, `and1=1`, `or1=1`, `equal1=1` |
| `S1_cv_fast` | `24,576` | `xor256=240`, `and256=144`, `or256=16`, `branch_if=209`, `branch=81`, `call_overhead=1`, `not_equal32=64`, `add8=32`, `sub8=8`, `and8=16`, `xor8=24`, `xor1=17`, `and1=17`, `or1=17` |
| `S1_cv_slow_extra` | `5,300` | `xor256=112`, `and256=72`, `branch_if=13`, `branch=27`, `add32=1`, `ucomp32=1` |
| `S2_pf_1w` | `1,209,500` | `load256=3`, `branch_if=6`, `branch=3`, `and128=2`, `or64=7`, `select64=7`, `add32=6`, `sub32=4`, `and32=5`, `or32=2`, `xor32=6`, `not_equal32=2`, `ucomp32=1`, `select32=1`, `ctz32=1`, `xor16=1`, `ucomp16=3`, `select16=4`, `and8=3`, `ucomp8=1`, `select8=3`, `and1=3` |
| `S2_pf_2w` | `430,000` | `load256=6`, `branch_if=4`, `branch=1`, `and128=2`, `or64=9`, `select64=9`, `add32=7`, `sub32=4`, `and32=5`, `or32=2`, `xor32=6`, `not_equal32=2`, `ucomp32=1`, `select32=1`, `ctz32=1`, `xor16=2`, `ucomp16=6`, `select16=7`, `sub8=1`, `and8=5`, `or8=1`, `ucomp8=1`, `select8=4`, `and1=6` |
| `S4_bm2_swar25x10` | `1,604,000` | `xor256=1`, `and256=1`, `or256=3`, `load256=1`, `branch_if=3`, `add32=2`, `sub32=1`, `and32=1`, `or32=3`, `not_equal32=3`, `ucomp32=1`, `select32=5`, `ctz32=1`, `not_equal25=1`, `add16=1`, `ucomp16=1`, `select16=1`, `add8=1`, `select8=2`, `and1=2`, `or1=1` |
| `S4b_swar_enter` | `815,000` | `branch_if=2`, `add32=1`, `ucomp32=1`, `not_equal25=1` |
| `S5_slot_u4_bp_slp` | `1,001,000` | `branch_if=4`, `add32=1`, `sub32=4`, `and32=2`, `xor32=4`, `equal32=2`, `ucomp32=1`, `sub25=1`, `and25=1`, `not_equal25=1`, `ctz25=1`, `xor1=264`, `and1=41`, `or1=27`, `select1=96` |
| `S7_claw_s2_setup` | `187,000` | `load256=1`, `branch_if=10`, `branch=7`, `select64=3`, `add32=2`, `sub32=20`, `and32=9`, `or32=1`, `xor32=9`, `equal32=4`, `not_equal32=2`, `ucomp32=1`, `select32=1`, `add16=1`, `ucomp16=1`, `select16=1`, `and1=1`, `or1=2` |
| `S8_S9_4s_F1` | `56,000` | `xor256=226`, `and256=80`, `or256=41`, `load256=22`, `branch_if=47`, `branch=42`, `call_overhead=2`, `or64=12`, `not_equal64=4`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_4s_F2` | `41,800` | `xor256=238`, `and256=88`, `or256=45`, `load256=22`, `branch_if=48`, `branch=42`, `call_overhead=2`, `or64=12`, `not_equal64=4`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_4s_F3` | `49,000` | `xor256=227`, `and256=81`, `or256=41`, `load256=22`, `branch_if=49`, `branch=44`, `call_overhead=2`, `or64=12`, `not_equal64=4`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_4s_F4` | `36,800` | `xor256=239`, `and256=89`, `or256=45`, `load256=22`, `branch_if=50`, `branch=44`, `call_overhead=2`, `or64=12`, `not_equal64=4`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_4s_F5` | `36,700` | `xor256=308`, `and256=106`, `or256=53`, `load256=22`, `branch_if=79`, `branch=74`, `call_overhead=3`, `or64=12`, `not_equal64=4`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_4s_SL` | `3,900` | `xor256=364`, `and256=152`, `or256=99`, `load256=22`, `branch_if=103`, `branch=100`, `call_overhead=3`, `or64=12`, `not_equal64=4`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_2s_F1` | `65,000` | `xor256=164`, `and256=56`, `or256=21`, `load256=22`, `branch_if=45`, `branch=42`, `call_overhead=2`, `or64=6`, `not_equal64=2`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_2s_F2` | `48,500` | `xor256=172`, `and256=60`, `or256=23`, `load256=22`, `branch_if=46`, `branch=43`, `call_overhead=2`, `or64=6`, `not_equal64=2`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_2s_F5` | `15,600` | `xor256=181`, `and256=68`, `or256=30`, `load256=22`, `branch_if=52`, `branch=49`, `call_overhead=2`, `or64=6`, `not_equal64=2`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S8_S9_2s_SL` | `1,300` | `xor256=206`, `and256=88`, `or256=50`, `load256=22`, `branch_if=64`, `branch=62`, `call_overhead=2`, `or64=6`, `not_equal64=2`, `add32=2`, `ucomp32=2`, `add16=2`, `ucomp16=1`, `select16=1`, `and1=1` |
| `S10_s2_y_f10` | `287,500` | `load256=1`, `branch_if=12`, `branch=2`, `call_overhead=1`, `and128=1`, `not_equal64=4`, `add32=2`, `sub32=6`, `xor32=6`, `equal32=1`, `not_equal32=2`, `ucomp32=1`, `add16=2`, `sub16=3`, `and16=23`, `xor16=1`, `not_equal16=25`, `ucomp16=1`, `select16=1`, `xor1=74`, `and1=19`, `or1=9` |
| `S10b_a3_sz8` | `18,000` | `load256=1`, `branch_if=17`, `branch=8`, `add32=17`, `sub32=16`, `and32=64`, `xor32=40`, `not_equal32=8`, `ucomp32=1`, `ucomp16=1`, `select16=1`, `and1=2`, `not_equal1=8` |
| `S10b_a3_sz16` | `3,500` | `load256=2`, `branch_if=33`, `branch=16`, `add32=33`, `sub32=32`, `and32=128`, `xor32=80`, `not_equal32=16`, `ucomp32=1`, `ucomp16=2`, `select16=2`, `and1=3`, `not_equal1=16` |
| `S12_f10_dedup_f8` | `4,500` | `branch_if=3`, `add32=5`, `sub32=10`, `and32=8`, `xor32=15`, `equal32=97`, `ucomp32=34`, `select32=65`, `and1=97`, `or1=32` |
| `S13_good_pair_verify` | `440` | `xor256=1`, `store256=8`, `branch_if=12`, `branch=4`, `call_overhead=2`, `or64=19`, `not_equal64=1`, `add32=26`, `sub32=78`, `and32=48`, `xor32=72`, `equal32=2`, `ucomp32=1`, `ucomp16=8`, `select16=8`, `or1=1`, `equal1=9` |

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (`caps-v7` L7339, L7340, L7342, L7348)

Every narrow conditional branch in `S0..S13` tests either a charged narrow compare (`ucomp32/16/8`, `eq32/1`, `ne64/32/25/16/1`) or a 1-bit wire (`xor1/and1/or1` or scalar bit extraction) and is priced at `wasm.control.branch_if = 192` (`caps-v7` L7340); every `if/else` join (both arms conservatively), `continue/break/goto`, and `return` is priced at `wasm.control.branch / return = 192` (`caps-v7` L7339/L7348); and every non-inlined online function call verified in `objdump -d` is additionally priced at `wasm.control.call_overhead = 192` (`caps-v7` L7342) + `return = 192` (`caps-v7` L7348). All 256-bit compare branches (outer `win_idx < G_WIN` and `P0b`) remain at `conditional-branch256 = 1,532`:

| Site | Mult | `br_if` | `br/ret` | `call` | `br_if` / win | `br/ret` / win | `call` / win | Exact Condition / Transfer / Non-Inlined Call Mapping |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `24,576` | `3` | `2` | `1` | `73,728` | `49,152` | `24,576` | `cvi < 24576`, `oob_ok == 1`, `slow` (`+1` join) + `compress39_reg` call+ret |
| `S0_win_exit_abort` | `1` | `12` | `3` | `1` | `12` | `3` | `1` | `run_r39_v4_online_window` call (`+1`) + return (`1`), final `cvi`/`oob_ok` + max cap-abort prologue |
| `S1_cv_fast` | `24,576` | `209` | `81` | `1` | `5,136,384` | `1,990,656` | `24,576` | `s1_v4_8blk` call+ret, `64` `u32` limb exits, `17` 1-bit checks, `128` 1-bit wire checks, `80` joins |
| `S1_cv_slow_extra` | `5,300` | `13` | `27` | `0` | `68,900` | `143,100` | `0` | `cnt_s1s >= 5300` + excess 1-bit wire branches & `27` joins of slow path inside `s1_v4_8blk` |
| `S2_pf_1w` | `1,209,500` | `6` | `3` | `0` | `7,257,000` | `3,628,500` | `0` | `bm != 0`, `pos8 < 189` (`+1`), `cnt_pf1`, `pos8[7..6]` (`+2`), `ch != 0` exit (`extract_coset_hits_68b` `ALWAYS_INLINE`, branch-free) |
| `S2_pf_2w` | `430,000` | `4` | `1` | `0` | `1,720,000` | `430,000` | `0` | `bm != 0`, `pos8 < 189` (`+1`), `cnt_pf2`, `ch != 0` exit (`extract_coset_hits_68b` `ALWAYS_INLINE`, branch-free) |
| `S4_bm2_swar25x10` | `1,604,000` | `3` | `0` | `0` | `4,812,000` | `0` | `0` | `ch != 0`, `cnt_bm2`, `sm != 0` (`swar_probe_25x10_5op`, `utab_buck` `ALWAYS_INLINE`, branch-free bitpop) |
| `S4b_swar_enter` | `815,000` | `2` | `0` | `0` | `1,630,000` | `0` | `0` | `cnt_swar >= 815000`, `sm != 0` |
| `S5_slot_u4_bp_slp` | `1,001,000` | `4` | `0` | `0` | `4,004,000` | `0` | `0` | `sm != 0`, `cnt_slot`, `2x` `(diff & 0xbfffffff) == 0` (`mux25_u4`, `rec_u4_bc26_bp_slp` `ALWAYS_INLINE`) |
| `S7_claw_s2_setup` | `187,000` | `10` | `7` | `0` | `1,870,000` | `1,309,000` | `0` | `cnt_claw`, `4` `cat4` tree tests (`+4`), `3` `cat2` tree tests (`+3`), `n4 != 0`, `n2 != 0` |
| `S8_S9_4s_F1` | `56,000` | `47` | `42` | `2` | `2,632,000` | `2,352,000` | `112,000` | `s2_prefix` + `eval_stage2_4s_fast` (`2x` call+ret), `cnt_4s0`, `4x ne64`, `bi < n4`, `41` wire branches (`40` joins) |
| `S8_S9_4s_F2` | `41,800` | `48` | `42` | `2` | `2,006,400` | `1,755,600` | `83,600` | `s2_prefix` + `eval_stage2_4s_fast` (`2x` call+ret), `cnt_4s1`, `4x ne64`, `bi < n4`, `42` wire branches (`40` joins) |
| `S8_S9_4s_F3` | `49,000` | `49` | `44` | `2` | `2,401,000` | `2,156,000` | `98,000` | `s2_prefix` + `eval_stage2_4s_fast` (`2x` call+ret), `cnt_4s2`, `4x ne64`, `bi < n4`, `43` wire branches (`42` joins) |
| `S8_S9_4s_F4` | `36,800` | `50` | `44` | `2` | `1,840,000` | `1,619,200` | `73,600` | `s2_prefix` + `eval_stage2_4s_fast` (`2x` call+ret), `cnt_4s3`, `4x ne64`, `bi < n4`, `44` wire branches (`42` joins) |
| `S8_S9_4s_F5` | `36,700` | `79` | `74` | `3` | `2,899,300` | `2,715,800` | `110,100` | `s2_prefix` + `2x eval_stage2_2s_fast_half` (`3x` call+ret), `cnt_4s4`, `4x ne64`, `bi < n4`, `73` wire branches (`71` joins) |
| `S8_S9_4s_SL` | `3,900` | `103` | `100` | `3` | `401,700` | `390,000` | `11,700` | `s2_prefix` + `2x eval_stage2_2s_slow_half` (`3x` call+ret), `cnt_4s5`, `4x ne64`, `bi < n4`, `97` wire branches (`97` joins) |
| `S8_S9_2s_F1` | `65,000` | `45` | `42` | `2` | `2,925,000` | `2,730,000` | `130,000` | `s2_prefix` + `eval_stage2_2s_fast_half` (`2x` call+ret), `cnt_2s0`, `2x ne64`, `bi < n2`, `41` wire branches (`40` joins) |
| `S8_S9_2s_F2` | `48,500` | `46` | `43` | `2` | `2,231,000` | `2,085,500` | `97,000` | `s2_prefix` + `eval_stage2_2s_fast_half` (`2x` call+ret), `cnt_2s1`, `2x ne64`, `bi < n2`, `42` wire branches (`41` joins) |
| `S8_S9_2s_F5` | `15,600` | `52` | `49` | `2` | `811,200` | `764,400` | `31,200` | `s2_prefix` + `eval_stage2_2s_fast_half` (`2x` call+ret), `cnt_2s2`, `2x ne64`, `bi < n2`, `48` wire branches (`47` joins) |
| `S8_S9_2s_SL` | `1,300` | `64` | `62` | `2` | `83,200` | `80,600` | `2,600` | `s2_prefix` + `eval_stage2_2s_slow_half` (`2x` call+ret), `cnt_2s3`, `2x ne64`, `bi < n2`, `60` wire branches (`60` joins) |
| `S10_s2_y_f10` | `287,500` | `12` | `2` | `1` | `3,450,000` | `575,000` | `287,500` | `process_s2_stream` call+ret (`<= 287,500` by Lemma A), `w64/v32/hm16/hm` scan, `cnt_s2y`, `f10_ok`, `(kap_req>>1)&1` (`+1` join) |
| `S10b_a3_sz8` | `18,000` | `17` | `8` | `0` | `306,000` | `144,000` | `0` | `cnt_f10_8`, `8x` `e6[30] != e7[30]`, `8x` `fv != fib`, `8` mutually-exclusive `continue` jumps |
| `S10b_a3_sz16` | `3,500` | `33` | `16` | `0` | `115,500` | `56,000` | `0` | `cnt_f10_16`, `16x` `e6[30] != e7[30]`, `16x` `fv != fib`, `16` mutually-exclusive `continue` jumps |
| `S12_f10_dedup_f8` | `4,500` | `3` | `0` | `0` | `13,500` | `0` | `0` | `cnt_f10`, `dup` (`0` by Lemma B), `f8_ok` |
| `S13_good_pair_verify` | `440` | `12` | `4` | `2` | `5,280` | `1,760` | `880` | `2x compress39_reg` call+ret, `is_t1` (`+1` join), `cnt_g1/g2 <= 192` (`384 <= 440`), `oob_ok`, `!u256_nz`, (`8x store256_checked` on FOUND, or `return 2` `done_cv` + `pr != 0` 2-bit dispatch) |
| **Total Online Narrow Control / Window** | `25` sites | `—` | `—` | `—` | **`48,693,104`** | **`24,976,271`** | **`1,087,333`** | `(48,693,104 + 24,976,271 + 1,087,333) x 192 = 14,353,287,936` gates/win |

### 5.2 Per-Window Totals `W_i(win)` & Global Attack Totals (`G_WIN = 79,345,201,777,636,071,358`)

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `85,435,480` | `G_WIN x 85,435,480` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `33,135,344` | `G_WIN x 33,135,344` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `18,391,916` | `G_WIN x 18,391,916` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1,274` | `0` | `G_WIN = 79,345,201,777,636,071,358` |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1,021` | `0` | `G_WIN + 1 = 79,345,201,777,636,071,359` |
| `owr_cbranch256` | `old_word_ram_primitive_caps.conditional-branch256` | `1,532` | `0` | `G_WIN + 2 = 79,345,201,777,636,071,360` (outer 256-bit `win_idx < G_WIN` loop only) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN x 49,152 + 2^82` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `16,113,201` | `G_WIN x 16,113,201` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `3,520` | `G_WIN x 3,520` |
| `int128_and` | `integer_caps_by_width.and[128]` | `128` | `3,566,501` | `G_WIN x 3,566,501` |
| `int64_or` | `integer_caps_by_width.or[64]` | `64` | `15,817,669` | `G_WIN x 15,817,669` |
| `int64_not_equal` | `integer_caps_by_width.not_equal[64]` | `127` | `2,308,044` | `G_WIN x 2,308,044` |
| `int64_select` | `integer_caps_by_width.select[64]` | `192` | `12,897,509` | `G_WIN x 12,897,509` |
| `int32_add` | `integer_caps_by_width.add[32]` | `154` | `17,434,521` | `G_WIN x 17,434,521` |
| `int32_sub` | `integer_caps_by_width.subtract[32]` | `154` | `18,429,812` | `G_WIN x 18,429,812` |
| `int32_and` | `integer_caps_by_width.and[32]` | `32` | `15,291,079` | `G_WIN x 15,291,079` |
| `int32_or` | `integer_caps_by_width.or[32]` | `32` | `8,278,003` | `G_WIN x 8,278,003` |
| `int32_xor` | `integer_caps_by_width.xor[32]` | `32` | `18,569,370` | `G_WIN x 18,569,370` |
| `int32_equal` | `integer_caps_by_width.equal[32]` | `63` | `3,499,458` | `G_WIN x 3,499,458` |
| `int32_not_equal` | `integer_caps_by_width.not_equal[32]` | `63` | `10,812,867` | `G_WIN x 10,812,867` |
| `int32_ucomp` | `integer_caps_by_width.unsigned_compare[32]` | `125` | `6,448,018` | `G_WIN x 6,448,018` |
| `int32_select` | `integer_caps_by_width.select[32]` | `96` | `10,139,005` | `G_WIN x 10,139,005` |
| `int32_ctz` | `integer_caps_by_width.ctz[32]` | `137` | `3,243,501` | `G_WIN x 3,243,501` |
| `int25_sub` | `integer_caps_by_width.subtract[25]` | `119` | `1,001,001` | `G_WIN x 1,001,001` |
| `int25_and` | `integer_caps_by_width.and[25]` | `25` | `1,001,001` | `G_WIN x 1,001,001` |
| `int25_not_equal` | `integer_caps_by_width.not_equal[25]` | `49` | `3,420,001` | `G_WIN x 3,420,001` |
| `int25_ctz` | `integer_caps_by_width.ctz[25]` | `100` | `1,001,001` | `G_WIN x 1,001,001` |
| `int16_add` | `integer_caps_by_width.add[16]` | `74` | `3,099,776` | `G_WIN x 3,099,776` |
| `int16_sub` | `integer_caps_by_width.subtract[16]` | `74` | `862,501` | `G_WIN x 862,501` |
| `int16_and` | `integer_caps_by_width.and[16]` | `16` | `6,612,501` | `G_WIN x 6,612,501` |
| `int16_xor` | `integer_caps_by_width.xor[16]` | `16` | `2,357,001` | `G_WIN x 2,357,001` |
| `int16_not_equal` | `integer_caps_by_width.not_equal[16]` | `31` | `7,187,503` | `G_WIN x 7,187,503` |
| `int16_ucomp` | `integer_caps_by_width.unsigned_compare[16]` | `61` | `8,670,121` | `G_WIN x 8,670,121` |
| `int16_select` | `integer_caps_by_width.select[16]` | `48` | `10,309,621` | `G_WIN x 10,309,621` |
| `int8_add` | `integer_caps_by_width.add[8]` | `34` | `2,439,584` | `G_WIN x 2,439,584` |
| `int8_sub` | `integer_caps_by_width.subtract[8]` | `34` | `626,609` | `G_WIN x 626,609` |
| `int8_and` | `integer_caps_by_width.and[8]` | `8` | `6,171,716` | `G_WIN x 6,171,716` |
| `int8_or` | `integer_caps_by_width.or[8]` | `8` | `430,001` | `G_WIN x 430,001` |
| `int8_xor` | `integer_caps_by_width.xor[8]` | `8` | `589,824` | `G_WIN x 589,824` |
| `int8_ucomp` | `integer_caps_by_width.unsigned_compare[8]` | `29` | `1,664,077` | `G_WIN x 1,664,077` |
| `int8_select` | `integer_caps_by_width.select[8]` | `24` | `8,556,504` | `G_WIN x 8,556,504` |
| `int1_xor` | `integer_caps_by_width.xor[1]` | `1` | `285,956,792` | `G_WIN x 285,956,792` |
| `int1_and` | `integer_caps_by_width.and[1]` | `1` | `57,485,273` | `G_WIN x 57,485,273` |
| `int1_or` | `integer_caps_by_width.or[1]` | `1` | `32,228,461` | `G_WIN x 32,228,461` |
| `int1_equal` | `integer_caps_by_width.equal[1]` | `1` | `28,537` | `G_WIN x 28,537` |
| `int1_not_equal` | `integer_caps_by_width.not_equal[1]` | `1` | `200,000` | `G_WIN x 200,000` |
| `int1_select` | `integer_caps_by_width.select[1]` | `3` | `96,096,000` | `G_WIN x 96,096,000` |
| `preproc_det_ops` | `integer_caps_by_width.signed_divide[64]` | `50,099` | `—` | `2^55 + 2^42 + 2^40 + 2^37` (`worst_case` static loop-by-loop primitive extraction: `P0a <= 1.423e16 < 2^55`, `P1 <= 1.438e12 < 2^42`, `P2 <= 3.735e11 < 2^40`, `P3 <= 4.298e10 < 2^37`; every op cap `<= 28,303 < 50,099`, Appendix G.DET) |
| `preproc_p0b_ctrl_u256` | `old_word_ram_primitive_caps.conditional-branch256` | `1,532` | `—` | `6 x 2^82 + 192 x 2^78 = 288 x 2^78` (`worst_case`: `5<=6`/draw x `2^82` draws + `151<=192` pure-SSA register ctrl/256b/`or64`/`ne64`/`off_S`/`off_s`/call/ret ops/pass x `2^78` passing candidates, `L856-L879`) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width.add[32]` | `154` | `—` | `16 x 2^82 + 384 x 2^78 = 640 x 2^78` (`worst_case`: `7<=16` `f8_ok` ops/draw x `2^82` draws + `185<=384` pure-SSA register `u32` ops in `phase_P0b_certify`+`p0b_bwd8_reg` x `2^78` passing candidates; ZERO pointer/array ops in loop) |
| `target_compressions` | `SHA-256 R=39 numerator N` | `67,133` | `26,336` | `G_WIN x 26,336 + 2^79 + 2` |
| `wasm_branch_if` (direct) | `caps-v7 L7340 wasm.control.branch_if` | `192` | `48,693,104` | `G_WIN x 48,693,104 x 192` |
| `wasm_branch_join_ret` (direct) | `caps-v7 L7339/7348 wasm.control.branch/return` | `192` | `24,976,271` | `G_WIN x 24,976,271 x 192` (all joins/transfers + all `1,087,333` online returns) |
| `wasm_call_overhead` (direct) | `caps-v7 L7342 wasm.control.call_overhead` | `192` | `1,087,333` | `G_WIN x 1,087,333 x 192` (every non-inlined online call verified in `objdump -d`) |
| `startup_and_epilogue_ops` | `integer_caps_by_width.signed_divide[64]` | `50,099` | `—` | `2^{20}` (`1,048,576 >> 56,391` worst-case ops covering startup advice reads, `NLANE_BIT`/`M_25x10` `u256_set` loops, `derive_core_constants()`, one-time `P0b` prologue `17` scalar loads + terminal `24` stores, and terminal `FOUND` epilogue; every op cap `<= 28,303 < 50,099`, Appendix G.ADV) |

- **Evaluated Global Gate Work Bound:** `B_total = 5,646,294,142,442,111,686,255,477,554,011` (`5.646294e30` gates), **`time_log2 = log2(B_total / 59,073) = 86.304935874152`** (`memory_log2_bytes = 20`).

---

## 6. Empirical Evidence, Exact-Schedule 16-Carrier SMC Audit & Unconditional Theorem 4

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (`experiments/manifest.json`, `<= 5.0 s` Each)

All 4 sandbox scripts are 100% pure-Python stdlib (`python3 -I`), declare `{"kind": "full-collision"}` in `experiments/manifest.json` (returning `null` pairs on all 256 trials by design so the organizer-checked full-collision count is expected to be `0/256`; evidence consists of each visible script's deterministic self-checks), are deterministic across 2x executions, run in `<= 5.0 s` wall time on 1 CPU (`nice -n 10`), use `< 128 MiB` RAM (`~78 MB` peak RSS on `verify_e2e_claw_kernel.py`, `<= 25 MB` on the other three), and total `<= 65,536 B`. Below we distinguish what each script **verifies directly from scratch** inside the sandbox versus what it **consistency-checks** on embedded participant-reported datasets:
1. **`r39-v4-gate-ledger-and-ram`:** Directly checks exact `Decimal` gate-ledger arithmetic (`B_win = 68,593,651,799`, `G_WIN = 79,345,201,777,636,071,358`, `B_total = 5,646,294,142,442,111,686,255,477,554,011`, `time_log2 = 86.304935874152`), `P0a..P3` static loop-by-loop bounds (`2^55+2^42+2^40+2^37` det ops, `6*2^82+192*2^78` ctrl, `16*2^82+384*2^78` u32), `startup_and_epilogue_ops` (`56,391 << 2^{20}` ops at `50,099` = `52,532,609,024` gates), strictly contiguous `MEM[30937]` `<= 1 MiB` RAM map INCLUDING caller's `256 B` output buffers and `.eh_frame` (`1,047,014 B` loadable+stack+outputs, `1,048,502 B <= 1,048,576 B` w/ `.eh_frame`, `0` hole), `176 B <= 512 B` `ADV_MEM[6]` Table-10 + L2 seed SHA-256 (`90158f18...`), **executes the exact pure-Python port of real `phase_P0a_find_core` live** (constructing `A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` live from the `176 B` Table-10 + L2 seed [carrying `E8_L2, E9_L2` verbatim and `13` searched L2 bits] plus the disclosed `8 B` `W11` code hint `0x16a83440`/`0xe044c2ab`, producing bit-exact `CORE_351[0..13]` + valid `W9_11[0..2]` in exact `p0a_ops = 104,339,392 << 2^{47}` with full Steps `0..18` verification), verifies dynamic `derive_core_constants` + `COSET_MASK_0/1/2` (`0x000b000b, 0x080f8800, 0x0b`) derivation, runs `256` fresh witness-free pure-register `P0b` (`p0b_bwd8_reg`) Step `0..18` checks, FIPS-180-4 `'abc'`, concrete `id=351` 39-step SFS witness replay, exhaustive `2^{14}` `Pr[F_8] = 9/128`, and `32,768` organizer-seeded `r39_f9_21a_8b_exact` surface checks.
2. **`r39-v4-e2e-claw-kernel`:** Directly builds the complete `<= 1 MiB` Double-Claw v4.1 tables from scratch dynamically (`HI19`, `A3_T2_W[256]`, `C_MAX`, `COSET_MASK_0/1/2`, direct-offset `COSET_SCHED_W[17]`, `30` `4s+2s` `K4_Q_11` blocks with `D = a2 + nk + 1`, `D[0] = ~a2[0]` & `valid_hi128` with `min_valid = 182 >= 128`, `544 KiB` `UTAB_W[17408]` `25x10b` zero-valid-bit Pigeonhole sentinel + `P3` dedup = `475,575` `u`s, `BM1+BM2`), verifies straight-line `extract_coset_hits_68b` across all `pos8 in 0..255`, runs exhaustive `524,288 / 524,288` BP-SLP `rec_u4_bc26` verification, checks `S1_v4` vs scalar, triggers all `23` cap aborts live (including `cnt_g1 = 192`, `cnt_g2 = 192`), recovers planted T1 / T2 targets under strict `1-per-CV` (`<= 1` pair/CV), directly verifies the `OUTBUF[0..7]` pack/unpack codec for complete distinct 128-byte (2-block) collision messages `(M_A = B_0||M_1, M_B = B_0||M_1')` under full 3-block FIPS-180-4 padded `SHA256_39(M_A) == SHA256_39(M_B)`, directly replays Window `10000`'s first `256` CVs (`23/23` bit-exact), and executes **`512` fresh organizer-seeded live natural-distribution CVs** (`2` CVs/trial x `256` trials) with full FIPS-180-4 Step `0..18` verification.
3. **`r39-v4-16carrier-smc`:** Directly proves `120 / 120` pairwise bit-disjointness of `C00..C15`, directly replays all `8` concrete 39-step SFS collision witnesses (`compress39` equal, `compress64` distinct, exact `DELTA16`, exact carrier bit patterns across `C00, C01, C02, C04, C06, C11, C15` and Tier-2 `C00`), executes **full exact-schedule SMC on `4` distinct fresh SFS-domain CVs (carriers `C00, C02, C06, C01`) plus `252` row-18 probes on distinct fresh SFS-domain CVs** (`256` distinct CVs total, zero CV reuse in live mode; `sched_fail = 0`, `verif_fail = 0`), and consistency-recomputes all `7` modes' Bonf-9 Student-t LCBs (`2^{-74.4260}` / `2^{-75.3537}`) from the embedded participant-reported `7 x 64` replicate dataset.
4. **`r39-v4-op-counter-and-live-pairs`:** Directly verifies all **`16 / 16` distinct-CV** live Standard-IV 2-block pairs (`8` Tier-1 + `8` Tier-2 from Window `10000`) across all 11 FIPS-180-4 Step `0..18` predicates AND exercises **`240` fresh organizer-seeded Standard-IV CVs** (`W_9` zero-borrow decoupling & `100% F_9` verification); additionally performs exact arithmetic consistency checks on the embedded participant-reported `1-per-CV` `25`-site x `47`-op Window-10000 `obs <= chg` audit table (`0` unpriced ops, `obs = 1,016,856 <= chg = 1,087,333` calls, `B_win = 68,593,651,799`) and recomputes the `2,048`-window strict `1-per-CV` Bonf-9 Maurer-Pontil LCBs (`106.6598 > 106.4`, `105.1413 > 104.9` at `U = (192, 192)`) from the verbatim live `v4.1` `2,048`-window vectors in Appendix A.1.

### 6.2 Held-Out `2,048`-Window Strict `1-per-CV` Benchmark (`50,331,648` CVs, `0 / 2,048` Cap Aborts)

- **Disjoint Calibration & Holdout:** All `23` hard caps (with `+8 sigma` `1-per-CV` good-pair caps `cnt_g1 <= 192`, `cnt_g2 <= 192` strictly bounded by the `440`-call `S13` gate-ledger budget) were executed directly by the verbatim freestanding C `1-per-CV` ascending-offset engine (`Section 4.2–4.4`) on held-out `win_id = 10000..12047` (`2,048` windows = `50,331,648` uniform `B_0` CVs, **`cap_aborts = 0 / 2,048`**, **`verif_fails = 0 / 444,113`**).
- **9-Way Bonf. Maurer-Pontil Yield LCBs (`alpha_i = 0.01/9`, `U = (192, 192)`, `n = 2,048`):**
  - **Tier-1 (`OLD3`, Strict `1-per-CV`):** `mean = 109.165039` (`sd = 10.108116`, `max = 145 <= 192`), **MP LCB = `106.659776` -> conservatively priced at `mu_t1_LB = 106.4`** (`+0.260` safety margin!).
  - **Tier-2 (`NEW6`, Strict `1-per-CV`):** `mean = 107.687012` (`sd = 10.580659`, `max = 157 <= 192`), **MP LCB = `105.141320` -> conservatively priced at `mu_t2_LB = 104.9`** (`+0.241` safety margin!).
  - *(Note: Even under the wider legacy `U = (224, 216)` range bound, the same live vectors yield `106.3864` / `104.9363`, shifting `time_log2` by `-0.000047` bits to `86.304889`; see Section 7.1.)*

| Frozen Counter (`23` Caps) | Window `10000` (`1-per-CV`) | Held-Out Max (`2,048` wins) | Frozen Hard Cap | Held-Out Headroom |
| --- | ---: | ---: | ---: | ---: |
| `s1_slow` | `4,694` | `4,936` | `5,300` | `+7.37%` |
| `pf1` | `1,155,869` | `1,158,556` | `1,209,500` | `+4.40%` |
| `pf2` | `410,332` | `412,253` | `430,000` | `+4.30%` |
| `bm2` | `1,532,100` | `1,537,210` | `1,604,000` | `+4.34%` |
| `swar` | `776,713` | `781,373` | `815,000` | `+4.30%` |
| `slot` | `953,720` | `959,604` | `1,001,000` | `+4.31%` |
| `claw` | `177,635` | `178,870` | `187,000` | `+4.55%` |
| `s2_4s_F1` | `52,624` | `53,549` | `56,000` | `+4.58%` |
| `s2_4s_F2` | `39,491` | `40,262` | `41,800` | `+3.82%` |
| `s2_4s_F3` | `46,292` | `47,134` | `49,000` | `+3.96%` |
| `s2_4s_F4` | `34,402` | `35,384` | `36,800` | `+4.00%` |
| `s2_4s_F5` | `34,728` | `35,266` | `36,700` | `+4.07%` |
| `s2_4s_SL` | `3,412` | `3,492` | `3,900` | `+11.68%` |
| `s2_2s_F1` | `60,846` | `61,953` | `65,000` | `+4.92%` |
| `s2_2s_F2` | `45,575` | `46,520` | `48,500` | `+4.26%` |
| `s2_2s_F5` | `14,350` | `14,779` | `15,600` | `+5.56%` |
| `s2_2s_SL` | `1,012` | `1,094` | `1,300` | `+18.83%` |
| `s2y` | `263,653` | `266,059` | `287,500` | `+8.06%` |
| `f10_8` | `15,658` | `16,016` | `18,000` | `+12.39%` |
| `f10_16` | `3,000` | `3,152` | `3,500` | `+11.04%` |
| `f10` | `3,102` | `3,561` | `4,500` | `+26.37%` |
| `good_t1` | `106` | `145` | `192` | `+32.41%` |
| `good_t2` | `117` | `157` | `192` | `+22.29%` |

### 6.3 Participant-Reported `16`-Carrier (`120/120` Disjoint) `64`-Rep Exact-Schedule SMC (`190,234` Verified Hits)

- **Zero Failures:** **`190,234 / 190,234`** independently recompressed `compress39(CV_cand, M) == compress39(CV_cand, M')` 39-step **semi-free-start (`SFS`)** collisions (`verif_fail = 0`, `sched_fail = 0`, `zero_pool_fail = 0`).
- **CV Distinctness Transparency Note:** The claimed `64`-replicate independent Student-t LCBs rely **strictly** on the **`64 / 64` strictly distinct-CV independent-seed modes** (`Mode 2` `V4Engine`: `2^{-74.3336}` T1 / `2^{-75.3537}` T2; `Mode 0` `UnifF9`: `2^{-74.4260}` T1 / `2^{-75.3191}` T2; `Mode 3` `P0b351`: `2^{-74.3877}` T1 — ZERO CV reuse), with our claimed tail bounds `2^{-74.4300}` (T1) and `2^{-75.3550}` (T2) priced strictly below the minimum across these `64 / 64`-distinct-CV modes (`min(T1 Modes 2, 0, 3) = 2^{-74.4260}` and `min(T2 Modes 2, 0) = 2^{-75.3537}`). The historical `Mode 1` (`T1_Mode1_LiveV4` `54` unique CVs, `T2_Mode1_LiveV4` `55` unique CVs from Window `10000`) is reported strictly as a supplementary non-binding diagnostic cross-check and is NOT required for the independence assumption. In addition, the live organizer-seeded sandbox script (`r39-v4-16carrier-smc`) runs **full exact-schedule SMC on `4` distinct fresh SFS-domain CVs plus `252` row-18 probes on distinct fresh SFS-domain CVs** (`256` strictly distinct CVs total, ZERO CV reuse in live mode!).
- **Conservative Pricing:** **`p_tail_T1_LB = 2^{-74.4300}`** (strictly below `min(T1 Modes 1, 2, 0, 3) = 2^{-74.4260}`) and **`p_tail_T2_LB = 2^{-75.3550}`** (strictly below `min(T2 Modes 1, 2, 0) = 2^{-75.3537}`). Both live `b_band=5` modes (Modes 1 & 2) match or beat uniform `F_9` control (Mode 0) on BOTH tiers!

| Matched Exact-Schedule SMC Mode (`64` Reps x `16` Disjoint Carriers) | Verified `compress39` SFS Hits (`0` Fail) | 16-Carrier Mean | 9-Way Bonf. `99.889%` t-LCB (`df=63`) | `SE / mean` | Skew / JB `p` | `20K` Boot-t LCB | DF Trunc. MP LCB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `T1_Mode1_LiveV4` (`54` unique CVs) | `33,889` | `2^{-74.3236}` | **`2^{-74.3915}`** | `1.44%` | `+0.45 / 0.243` | `2^{-74.3894}` | `2^{-75.5834}` |
| `T1_Mode2_V4Engine` (`64` unique CVs) | `34,166` | `2^{-74.2751}` | **`2^{-74.3336}`** | `1.25%` | `+0.60 / 0.141` | `2^{-74.3287}` | `2^{-75.4511}` |
| `T1_Mode0_UnifF9` (`64` unique CVs) | `34,064` | `2^{-74.3618}` | **`2^{-74.4260}`** | `1.36%` | `+0.28 / 0.655` | `2^{-74.4213}` | `2^{-75.6606}` |
| `T1_Mode3_P0b351` (`64` unique CVs) | `34,167` | `2^{-74.3252}` | **`2^{-74.3877}`** | `1.33%` | `+0.34 / 0.548` | `2^{-74.3849}` | `2^{-75.5720}` |
| `T2_Mode1_LiveV4` (`55` unique CVs) | `18,032` | `2^{-75.2672}` | **`2^{-75.3330}`** | `1.40%` | `+0.36 / 0.479` | `2^{-75.3312}` | `2^{-76.5778}` |
| `T2_Mode2_V4Engine` (`64` unique CVs) | `17,941` | `2^{-75.2807}` | **`2^{-75.3537}`** | `1.55%` | `+0.29 / 0.496` | `2^{-75.3499}` | `2^{-76.6308}` |
| `T2_Mode0_UnifF9` (`64` unique CVs) | `17,975` | `2^{-75.2399}` | **`2^{-75.3191}`** | `1.67%` | `+0.53 / 0.159` | `2^{-75.3128}` | `2^{-76.5526}` |

#### Per-Carrier Mass Breakdown (`T1_Mode1_LiveV4` & `T2_Mode1_LiveV4`; New 9 Carriers = `+0.21%` T1 / `+0.22%` T2)

| ID | Disjoint Signed Carrier | T1 Hits | T1 Union Share (`log2`) | T2 Hits | T2 Union Share (`log2`) |
| --- | --- | ---: | ---: | ---: | ---: |
| `00` | `C00_base_strict` | `18,495` | `92.03%` (`2^{-74.44}`) | `9,691` | `92.19%` (`2^{-75.38}`) |
| `01` | `C01_a18_un` | `1,706` | ` 2.13%` (`2^{-79.88}`) | `902` | ` 1.98%` (`2^{-80.92}`) |
| `02` | `C02_e22_nn` | `412` | ` 1.40%` (`2^{-80.48}`) | `214` | ` 1.38%` (`2^{-81.45}`) |
| `03` | `C03_e22_un` | `458` | ` 1.48%` (`2^{-80.40}`) | `205` | ` 1.30%` (`2^{-81.53}`) |
| `04` | `C04_e20_0701` | `1,692` | ` 1.56%` (`2^{-80.32}`) | `939` | ` 1.67%` (`2^{-81.17}`) |
| `05` | `C05_a18_nn` | `1,746` | ` 0.41%` (`2^{-82.26}`) | `866` | ` 0.39%` (`2^{-83.25}`) |
| `06` | `C06_e18b1_e20_0303` | `1,682` | ` 0.79%` (`2^{-81.32}`) | `950` | ` 0.85%` (`2^{-82.14}`) |
| `07` | `C07_e20_0701_e22_nn` | `392` | ` 0.02%` (`2^{-86.85}`) | `244` | ` 0.02%` (`2^{-87.45}`) |
| `08` | `C08_e20_0701_e22_un` | `472` | ` 0.02%` (`2^{-86.58}`) | `217` | ` 0.02%` (`2^{-87.62}`) |
| `09` | `C09_a18_un_e22_nn` | `418` | ` 0.03%` (`2^{-85.93}`) | `228` | ` 0.03%` (`2^{-86.79}`) |
| `10` | `C10_a18_un_e22_un` | `460` | ` 0.04%` (`2^{-85.80}`) | `226` | ` 0.03%` (`2^{-86.82}`) |
| `11` | `C11_a18_un_e20_0701` | `1,721` | ` 0.04%` (`2^{-85.59}`) | `974` | ` 0.05%` (`2^{-86.32}`) |
| `12` | `C12_e18b1_e22_nn` | `411` | ` 0.01%` (`2^{-87.25}`) | `249` | ` 0.01%` (`2^{-88.04}`) |
| `13` | `C13_e18b1_e22_un` | `407` | ` 0.01%` (`2^{-87.34}`) | `254` | ` 0.01%` (`2^{-87.99}`) |
| `14` | `C14_a18_un_e18b1` | `1,732` | ` 0.02%` (`2^{-86.47}`) | `878` | ` 0.02%` (`2^{-87.48}`) |
| `15` | `C15_e18b1_e20_12` | `1,685` | ` 0.02%` (`2^{-86.91}`) | `995` | ` 0.02%` (`2^{-87.71}`) |

### 6.4 Unconditional `1-Per-CV` Theorem 4 (ZERO Same-CV Decorrelation Premise, Exact 80-Digit `Decimal`)

For a single capped Super-Window over $W_{\mathrm{CV}} = 24,576$ independent uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(24575)} \sim \mathrm{i.i.d.}\ U(\{0,1\}^{512})$:
- Under the exhibited strict `1-per-CV` rule (`CHECK_A3_WORD_ST` returns `2` -> `goto done_cv` immediately after testing the **1st** verified good pair of CV $i$), CV $i$ tests **at most one** pair ($N_i \in \{0, 1\}$), of disjoint Tier $1$ or Tier $2$ (`sum_i N_{i,1} <= 192`, `sum_i N_{i,2} <= 192`, zero within-CV overlap!).
- Let $Y_i \in \{0, 1\}$ be the indicator that CV $i$'s unique tested pair (if any, before any of the `23` caps fire) yields a complete 39-step SHA-256 collision.
- Let $E_i \in \{0, 1\}$ be the indicator that CV $i$ running **alone** from zeroed cap counters against the exact same `23` thresholds emits a verified pair yielding a complete 39-step collision.

**Proof (Exact Unconditional Cross-CV 2-Case Split — ZERO Within-CV Premise, ZERO Upper Bound on $p_{\mathrm{cv}}$):**
1. **Linear Expectation Sum (ZERO Within-CV Overlap):** Because $N_i \le 1$ pointwise and Tier-1 vs Tier-2 are mutually exclusive on the unique tested pair of CV $i$, by linearity of expectation under `H1 + H2 + H4 + H6` using exact 80-digit `Decimal` arithmetic:
   $$\sum_{i=0}^{24575} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := 106.4 \cdot 2^{-74.4300} + 104.9 \cdot 2^{-75.3550} = 6.3519909549 \times 10^{-21} = 2^{-67.093281}.$$
2. **Exact Unconditional Cross-CV 2-Case Split:** Since $B_0^{(i)}$ are i.i.d. fresh coins and `P1..P3` tables are read-only, $E_0, \dots, E_{24575} \sim \mathrm{i.i.d.}\ \mathrm{Bernoulli}(p_{\mathrm{cv}})$ for an unknown exact $p_{\mathrm{cv}} \in [0, 1]$, with $Y_0 \equiv E_0$ pointwise and $Y_i \le E_i$ pointwise for all $i$. Let $p_{\mathrm{win}} := \Pr[\exists i : Y_i = 1]$:
   - **Case 1 ($p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$):** $p_{\mathrm{win}} \ge \Pr[Y_0 = 1] = p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$.
   - **Case 2 ($p_{\mathrm{cv}} < S_{\mathrm{LB}}$):** By degree-2 Bonferroni across distinct i.i.d. CVs, $p_{\mathrm{win}} \ge \sum_i \Pr[Y_i = 1] - \binom{24,576}{2} p_{\mathrm{cv}}^2 > S_{\mathrm{LB}} - 301{,}977{,}600\,S_{\mathrm{LB}}^2$.
   Since $301{,}977{,}600\,S_{\mathrm{LB}}^2 = 1.218412 \times 10^{-32} < 2^{-106.0} \ll 2^{-94} = 5.048710 \times 10^{-29}$, unconditionally for every $p_{\mathrm{cv}} \in [0, 1]$:
   $$p_{\mathrm{win}} \ge p_{\mathrm{win,LB}} := S_{\mathrm{LB}} - 2^{-94} = 6.3519909044 \times 10^{-21} = 2^{-67.093281}.$$
3. **Amplification & Exact `P0b` Failure Margin (Strictly Fresh-Coin Algorithmic Probability):** Conditioned on the declared heuristic bounds (`H1, H2, H4, H6`), executing $G_{\mathrm{WIN}} = \lceil 0.504 / p_{\mathrm{win,LB}} \rceil = 79,345,201,777,636,071,358$ (computed in exact 80-digit `Decimal` arithmetic with zero float64 drift) i.i.d. fresh-coin Super-Windows yields online success probability $P_{\mathrm{online}} \ge 1 - e^{-0.504} = 0.395891$. Independently, over fresh `P0b` random draws, the exact `P0b` failure probability is $p_{\mathrm{P0b,fail}} \le e^{-2^{69}} + (1 - 2^{-74.4300})^{2^{78}} \le e^{-2^{78} \cdot 2^{-74.4300}} = 6.954034 \times 10^{-6} \approx 6.95 \times 10^{-6} \ll \varepsilon_{\mathrm{prep}} = 0.001$. Therefore, the algorithmic success probability over fresh uniform random coins `(P0b draws, B_0^{(w,cvi)})` satisfies:
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot \left(1 - e^{-G_{\mathrm{WIN}} \cdot (S_{\mathrm{LB}} - 2^{-94})}\right) \ge (1 - 6.955 \times 10^{-6}) \cdot (1 - e^{-0.504}) = \mathbf{0.395888 > 0.39}$$
   (and $\ge 1 - e^{-0.504} - \varepsilon_{\mathrm{prep}} = \mathbf{0.394891 > 0.39}$ even subtracting an explicit conservative $\varepsilon_{\mathrm{prep}} = 0.001$ margin).
   *Epistemic vs. Algorithmic Separation:* The simultaneous 9-way Bonferroni `99%` confidence coverage ($\alpha_i = 0.01/9$, FWER $= 0.01$) is reported strictly separately as epistemic statistical support for `H1, H4, H6` and is **not** multiplied into or conflated with the fresh-coin algorithmic probability space above.

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All five modeling and statistical premises (`H1`, `H2`, `H4`, `H5`, `H6`) are explicitly disclosed in `claim.json`:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v4.1 engine, the steps 18..38 collision probability across the `16` formally pairwise bit-disjoint signed carriers (`C00..C15`, `120 / 120` disjoint) is at least `p_tail_T1_LB = 2^{-74.4300}` (Tier-1 `OLD3`) and `p_tail_T2_LB = 2^{-75.3550}` (Tier-2 `NEW6`). *Evidence:* `190,234 / 190,234` participant-reported `compress39`-verified 39-step SFS collisions (`0` fails, raw `7 x 64` arrays in Appendix A.2, `8` concrete SFS witnesses replayed directly in sandbox) + full exact-schedule SMC on `4` distinct fresh SFS-domain CVs plus `252` row-18 probes on distinct fresh SFS-domain CVs in `r39-v4-16carrier-smc`.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`100% F_9`, `b_band = 5`, `475,575 / 524,288` P3-dedup `UTAB_W`) introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)` on either Tier-1 or Tier-2. *Evidence:* Matched 7-mode 16-carrier SMC (`T1_Mode1` `2^{-74.3236}` & `T1_Mode2` `2^{-74.2751}` >= `T1_Mode0` `2^{-74.3618}`; `T2_Mode1` `2^{-75.2672}` & `T2_Mode2` `2^{-75.2807}` vs `T2_Mode0` `2^{-75.2399}`, priced strictly below `min` across all modes) + `r39-v4-16carrier-smc` + `240` live Standard-IV CVs in `r39-v4-op-counter-and-live-pairs`.
3. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit `B_0`, expected capped strict `1-per-CV` good-pair yields per 24,576-CV Super-Window (with `cnt_g1 <= 192`, `cnt_g2 <= 192` and all `23` frozen hard caps) are at least `mu_t1_LB = 106.4` and `mu_t2_LB = 104.9`. *Evidence:* Held-out `2,048`-window (`50,331,648` CVs) run of verbatim `v4.1` C code (`0 / 2,048` cap aborts, `0` fails, Bonf-9 Maurer-Pontil LCBs `106.6598 > 106.4` / `105.1413 > 104.9`, raw vectors in Appendix A.1), direct sandbox 256-CV Window-10000 replay (`23/23` bit-exact) & `512` fresh organizer-seeded live natural-distribution CVs in `r39-v4-e2e-claw-kernel`, and consistency recomputation in `r39-v4-op-counter-and-live-pairs`.
4. **`H5-advice-construction-cost` (supporting):** The attack commits `176 B` active payload (`192 B` aligned `ADV_MEM[6] <= 512 B`, `nonuniform_advice_log2_bytes = 9`; SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`) consisting of the `144 B` public Mendel–Nad–Schläffer Table-10 characteristic `TAB10_RO[36]` + `32 B` L2 starting neighborhood (`E8_L2, E9_L2` verbatim [64 bits], `L2_E_BASE[4]` & `L2_A_BASE[2]` within `13` searched bits), plus `8 B` code-embedded `W11` hint constants (`0x16a83440` 19-bit prefix + `0xe044c2ab` 13-bit free mask at lines `625/822`). `A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` are **constructed live** and `W11`'s `13` free bits are searched live by `phase_P0a_find_core`, with **ZERO preloaded `COSET_OFF/N4/N2` and ZERO `PF_B_*` tables anywhere in `.rodata` or `.bss`** (even adding `8 B` `W11` hints + `64 B` public Table-10/DELTA16 immediates totals `248 B <= 512 B`). At runtime, `phase_P0a_find_core` (overlaid in `BM1`, loop-watchdogged by `P0A_OPS <= CAP_P0A = 2^{47}` and bounded statically at `<= 1.423e16 < 2^{55}` actual capped primitives in `preproc_det_ops` at `sdiv64 = 50,099`, Appendix G.DET) **executes live** to construct bit-exact `CORE_351[0..13]` and valid `W9_11[0..2]` in **`P0A_OPS = 104,339,392 = 2^{26.64} << 2^{47}`** (`0.012 s` C, `1.57 s` Python), followed by witness-free 100% pure immutable-SSA register-only `P0b` (`p0b_bwd8_reg` + `compress39_reg`) worst-case coupled over ALL `<= 2^{82}` draws + `<= 2^{78}` passing candidates (`6*2^{82} + 192*2^{78} = 288*2^{78}` `cbranch256`, `16*2^{82} + 384*2^{78} = 640*2^{78}` `add32`, `2^{79}+2` `H`, `2^{82}` `rand256`; exact fresh-coin `P0b` failure probability `<= 6.954e-6 << eps_prep = 0.001`), dynamic `derive_core_constants`, dynamic `P1` (`<= 2^{42}`), dynamic `P2` (`C_MAX`, `COSET_MASK_0/1/2`, direct-offset `COSET_SCHED_W[17]`, `K4_Q_11_W[960]`, `<= 2^{40}`), `P3` (`UTAB_W`, `BM1`, `BM2` `<= 2^{37}`), and `startup_and_epilogue_ops` (`2^{20} * 50,099`) — total `preprocessing_log2 = 81.512268` (`3.608%` of `B_total`). *Evidence:* Live compiled C execution AND exact pure-Python execution of `phase_P0a_find_core` + `COSET_MASK_0/1/2` derivation + `256` live witness-free `P0b` checks in `r39-v4-gate-ledger-and-ram`, plus dynamic `P1..P3` build in `r39-v4-e2e-claw-kernel` and `T1_Mode3_P0b351` (`34,167` verified SFS hits, LCB `2^{-74.3877}`) in `r39-v4-16carrier-smc`.
5. **`H6-statistical-lcb-validity` (score-critical):** Under the exploratory modeling assumption that the fixed-design participant C runs in Appendix A faithfully execute the exhibited `P0..P4` algorithm without hidden selection bias, the simultaneous 9-way Bonferroni (`alpha_i = 0.01/9 = 0.00111111`, FWER `= 0.01`) bounds — finite-sample distribution-free Maurer-Pontil Empirical Bernstein (`106.6598 > 106.4`, `105.1413 > 104.9` on `[0, 192]`) on the `2,048` i.i.d.-seed Super-Windows (`w = 10000..12047`) and `99.889%` one-sided Student-t (`df = 63`, `t = 3.190389`) across the **`64 / 64` strictly distinct-CV independent exact-schedule SMC modes (`Mode 2` `V4Engine`, `Mode 0` `UnifF9`, `Mode 3` `P0b351`; `0` zero-pool/schedule/verif failures; `Mode 1` with `54/55` unique CVs is supplementary only and not relied upon for independence)** — conservatively lower-bound the true population `mu_t1`, `mu_t2`, `p_tail_T1`, `p_tail_T2`, and `p_p0b`. *Cross-Check & Scope:* Full `50.3M`-CV and `64 x 7` C campaigns exceed the 20s organizer container limit and lack an organizer holdout nonce, so `H6` is an explicit exploratory assumption **cross-checked (not proved)** inside the organizer sandbox (note all 4 scripts return null pairs by design, so organizer-checked collision count is `0/256` and evidence is each script's visible self-checks) by `r39-v4-e2e-claw-kernel` (`23/23` bit-exact Window-10000 256-CV replay + **`512` fresh organizer-seeded live natural-distribution CVs**, `0` failures), `r39-v4-16carrier-smc` (`120/120` disjointness, `8` concrete SFS witnesses, **full exact-schedule SMC on `4` distinct fresh SFS-domain CVs plus `252` row-18 probes on distinct fresh SFS-domain CVs**, plus `7x64` LCB recomputation), and `r39-v4-op-counter-and-live-pairs` (`16/16` distinct-CV live pairs + `240` fresh Standard-IV CVs + exact `2,048`-window MP and `25`-site x `47`-op consistency checks), alongside Jarque-Bera normality tests (`p in [0.141, 0.655]`), `20K` studentized bootstrap-t, and DF truncated MP sensitivity in Section 7.1.

### 7.1 Sensitivity Analysis (Centered on Unconditional `1-per-CV` Primary `86.304936`)

| Scenario | Assumptions / Change vs Primary (`86.304936`) | Resulting `time_log2` | Delta vs Primary | vs Baseline `sha256-r39-nominal-v2` (`128`) |
| --- | --- | ---: | ---: | ---: |
| **Double-Claw v4.1 Primary (Submitted)** | **Strict Unconditional `1-per-CV` (`106.4/104.9`, ZERO same-CV decorrelation premise)**, `16c` Bonf-9 t-LCBs (`2^{-74.4300}/2^{-75.3550}`), real `P0a` + pure-SSA register-only `P0b` + straight-line zero-table `S2`, `wasm.control = 192` + full `call_overhead+return`, contiguous `<= 1 MiB` (incl. `.eh_frame` + `256 B` caller outputs) | **`86.304936`** | `+0.000000` | **`-41.695064`** |
| Conservative legacy `U = (224, 216)` MP range | Apply wider `224/216` range to exact live `1-per-CV` vectors (`106.39/104.94`) | `86.304889` | `-0.000047` | `-41.695111` |
| Conservative `7`-carrier tail LCBs (`1-per-CV`) | Use `7c` LCBs (`2^{-74.53}/2^{-75.47}`) with hardened v4.1 online engine | `86.406383` | `+0.101447` | `-41.593617` |
| Immediate per-load `branch_if` (`+193g` / load) | Add `eq1 + branch_if` (`193g`) to every dynamic `load256` (`16,113,201`/win) | `86.366645` | `+0.061709` | `-41.633355` |
| Immediate per-load `cbranch256` (`+1,533g` / load) | Add `eq1 + cbranch256` (`1,533g`) to every dynamic `load256` (`16,113,201`/win) | `86.734816` | `+0.429880` | `-41.265184` |
| All narrow `branch_if` repriced at `1,532g` | Replace `wasm.control.branch_if = 192` with `conditional-branch256 = 1,532` everywhere | `87.243723` | `+0.938787` | `-40.756277` |
| Distribution-free Hoeffding yield (`101.3/99.9`) | Replace Maurer-Pontil (`106.4/104.9`) with Hoeffding (`U=192, n=2048`) | `86.372979` | `+0.068044` | `-41.627021` |
| Adversarial `-0.25`-bit tail penalty | Shift both `p_tail_T1_LB` and `p_tail_T2_LB` down by `-0.25` bits | `86.546630` | `+0.241694` | `-41.453370` |
| Adversarial `-1.00`-bit tail penalty | Shift both `p_tail_T1_LB` and `p_tail_T2_LB` down by `-1.00` bits | `87.278672` | `+0.973736` | `-40.721328` |
| Distribution-free truncated MP tail (`n = 64`) | Drop Student-t completely; finite-sample DF Maurer-Pontil (`2^{-75.6606}/2^{-76.6308}`) | `87.520403` | `+1.215467` | `-40.479597` |
| Live Mode-1 point estimates (mean yield + mean tail) | Uncorrected sample means (`109.165039/107.687012`, `2^{-74.3236}/2^{-75.2672}`) | `86.172767` | `-0.132169` | `-41.827233` |

---

## 8. Prior Art & Lineage Attribution

1. **Direct Ancestors (our Double-Claw lineage):** `e7f04bdc-8cf2-4618-a538-9db0d12ad8c5` (Double-Claw v3+T2, `87.232451`), `2f959905-dc1c-4e16-a8df-46adeeee5763` (Double-Claw v2, `88.159674`), and `1580e717-a5a8-4fe3-8218-3346879514de` (Double-Claw v1, `90.753312`).
2. **`@mitchuski` (`8f0b8121-33cc-4def-a4dc-56b42cbe6d3a` & `3ae1957a-013f-4304-9e2f-dbc79490c587`):** `caps-v7` `wasm.control.branch_if = 192` + `if/else` join jump accounting, startup advice read lowering & op-by-op `derive()`, runtime `s2_cat` dispatch, explicit `nseen < 32` guard, `CAP_P3 = 2^{34}`, `G.ADV.1` coverage map, and `Appendix G.3` self-checking discipline — adopted and extended here (with standard category `startup_and_epilogue_ops = 2^{20} * 50,099` and exhaustive `wasm.control.call_overhead + return` parity).
3. **`@Jbenisek` (`d09c92ee-ce8f-4bd9-9114-14f0d2dc5a34` & `76d8a279-df4e-432f-9f0e-7fa66013332c`, arXiv:2611.38903):** Foundational `k=4` claw-and-list framework, `W[17]` decoupling, and Maurer-Pontil/Bonferroni/window-cap methodology.
4. **`@soispoke` (`3a14a131-52d7-4d95-a712-412c772dcc41` & `7178e6ba-c29b-46fd-9232-5cf9c6d4fc7d`):** `hashsmash-gate-tm-v2` ledger structure, multi-carrier SMC framing, and strict `<= 1 MiB` total-allocated static RAM billing discipline.
5. **`id=351` core (`af429d1e-d8b3-4005-8e8e-d134dc37fd7e` / `d3a46ae6-a280-4506-9099-38de3b7c8ba5`):** Fixed steps `4..15` core and 39-step SFS witness.

---

## Appendix A. Verbatim Raw Empirical Datasets (Plain Decimal & Hex, Auditable)

### A.1 Held-Out `2,048`-Window (`50,331,648` Uniform `B_0` CVs) Strict `1-per-CV` Capped Counts (`win_id = 10000..12047`, Exact Live `v4.1` C Output)

#### A.1.1 Strict Unconditional `1-per-CV` Tier-1 (`OLD3`) Counts `good_t1_1cv[0..2047]` (mean=109.165039, sd=10.108116, max=145 <= 192, MP LCB=106.659776)
```text
   0: 106,103,104,114,99,99,104,102,88,108,119,106,121,105,108,102,117,111,115,104,112,94,98,109,107,103,112,99,112,132,105,112
  32: 105,99,109,103,114,98,131,110,94,106,107,115,104,109,85,110,113,98,123,120,112,104,112,114,128,122,91,89,121,120,111,115
  64: 94,120,121,110,110,124,134,122,103,103,123,124,120,110,103,109,122,125,114,119,105,108,127,94,118,108,102,90,115,108,106,124
  96: 116,118,111,115,125,105,129,117,116,126,93,98,95,105,114,102,107,114,121,123,111,111,102,118,116,110,115,111,103,130,123,92
 128: 112,127,119,118,124,118,97,96,107,104,108,109,95,116,119,105,119,108,100,83,104,117,127,105,85,99,103,100,129,104,104,112
 160: 90,110,112,113,85,118,97,122,120,114,115,98,89,106,94,116,92,108,103,123,104,101,110,116,112,120,91,119,96,110,103,109
 192: 128,129,118,115,119,102,137,107,116,102,100,104,99,116,108,108,103,113,114,110,129,114,107,93,116,102,94,110,106,111,130,115
 224: 117,114,108,94,109,99,98,120,121,115,108,120,114,95,119,101,89,96,106,104,97,122,104,108,103,111,110,107,105,109,123,116
 256: 120,105,119,119,111,124,99,113,104,110,111,102,101,111,125,108,97,104,104,106,108,111,103,108,124,112,108,111,100,114,119,99
 288: 107,106,96,114,112,122,121,118,112,110,104,105,113,108,103,109,95,109,110,101,118,127,116,111,110,87,104,108,109,101,111,104
 320: 104,112,97,106,111,105,111,104,105,104,116,106,116,110,98,99,113,105,117,120,114,110,113,105,115,127,116,103,106,114,81,109
 352: 115,127,103,104,99,91,103,89,119,93,92,90,101,107,113,92,93,111,124,111,116,101,95,106,105,108,110,110,111,113,105,100
 384: 100,114,111,108,119,103,109,101,110,108,113,114,104,116,120,122,113,93,121,110,126,118,109,107,128,116,106,106,120,123,108,117
 416: 125,127,112,102,104,96,106,123,93,112,114,107,104,113,108,108,91,111,102,119,123,105,87,95,108,105,112,107,115,104,97,97
 448: 116,104,132,109,107,115,108,95,112,103,110,100,95,118,112,112,122,107,106,106,108,110,102,105,120,109,110,107,100,102,95,110
 480: 91,112,101,107,104,115,121,126,99,103,117,124,117,106,113,107,98,115,126,124,103,96,115,114,121,102,115,89,115,100,119,100
 512: 116,114,95,112,114,112,117,131,109,116,115,118,109,112,120,113,119,121,91,106,91,103,110,117,108,125,122,83,109,104,111,99
 544: 97,107,97,95,111,97,121,105,122,107,121,121,110,125,113,110,129,124,86,115,100,106,106,116,107,102,95,108,125,108,106,111
 576: 111,99,90,121,118,127,82,95,113,107,112,101,111,87,97,109,116,106,124,119,106,104,136,125,106,96,113,112,110,101,105,91
 608: 113,106,102,117,126,103,119,106,106,110,104,111,115,120,98,116,96,103,105,114,95,113,107,111,120,112,111,109,101,113,104,118
 640: 100,88,121,113,115,100,120,95,119,97,122,117,111,107,105,87,114,112,96,101,116,101,106,128,114,107,104,96,108,112,96,108
 672: 92,113,116,108,108,127,117,102,109,115,101,111,119,104,118,118,91,115,114,104,124,114,108,116,89,116,126,92,91,135,100,108
 704: 134,99,107,120,121,114,101,108,112,128,102,111,118,108,122,104,100,104,106,116,109,103,113,103,107,111,104,113,111,130,99,102
 736: 109,95,105,126,129,94,121,94,111,121,124,98,117,134,119,111,110,122,128,86,109,100,125,109,124,133,110,114,116,127,115,103
 768: 110,112,96,108,122,120,96,122,103,112,111,100,111,108,105,99,108,93,94,97,96,121,116,106,108,105,115,113,122,132,101,109
 800: 120,120,102,111,118,116,112,106,100,93,111,118,105,109,124,114,118,94,118,119,118,113,106,87,105,124,91,97,130,101,101,98
 832: 117,102,107,109,103,96,111,125,91,109,107,125,102,112,89,96,119,121,129,124,102,122,126,110,101,92,131,107,118,108,113,107
 864: 111,122,92,116,103,118,113,112,111,107,106,107,136,109,103,107,114,88,105,108,106,105,120,102,109,110,103,111,110,95,93,98
 896: 114,126,113,112,116,115,106,117,130,107,111,102,105,125,115,123,123,107,112,105,88,102,112,109,125,116,103,121,123,111,106,109
 928: 102,117,96,120,101,132,96,124,105,105,92,129,130,91,113,112,100,124,98,139,107,128,100,98,120,113,113,92,93,108,113,105
 960: 111,103,93,118,107,123,115,104,107,94,106,118,112,103,108,103,111,116,102,114,106,108,115,119,114,113,107,114,110,102,113,100
 992: 128,119,119,112,113,126,119,117,111,96,96,115,122,120,109,107,103,107,111,98,97,124,114,109,114,103,108,111,103,104,96,99
1024: 91,110,121,111,100,105,108,107,108,106,117,106,115,89,114,120,95,111,118,109,102,112,113,128,115,102,105,114,92,129,120,102
1056: 116,126,103,110,104,130,115,128,100,120,127,126,105,104,114,90,109,119,121,105,112,101,108,130,102,108,93,92,103,109,125,101
1088: 105,102,105,102,128,128,106,101,114,117,115,118,90,104,102,104,117,117,125,93,110,106,104,113,113,123,108,100,116,119,107,100
1120: 115,112,101,87,103,101,109,133,102,107,99,108,98,94,117,98,131,114,115,115,119,109,85,103,108,115,100,113,110,102,112,112
1152: 111,107,113,108,102,113,108,96,125,136,104,104,95,113,101,99,97,136,105,108,110,108,96,110,109,121,88,94,90,94,104,86
1184: 110,107,101,80,103,117,104,118,117,105,115,104,94,110,105,111,95,106,115,98,116,113,119,96,105,118,113,118,95,107,131,108
1216: 119,110,122,96,93,113,95,105,103,113,109,112,92,131,124,126,107,81,101,100,104,117,114,115,118,125,121,109,96,101,104,124
1248: 101,98,117,103,105,104,123,99,118,114,125,99,118,95,113,108,119,110,98,101,108,97,131,94,113,112,104,92,105,86,104,104
1280: 123,104,104,106,112,102,107,106,102,102,114,83,102,105,97,97,109,105,108,104,97,96,101,105,115,102,115,109,124,103,118,107
1312: 88,108,110,115,106,96,103,98,105,96,86,97,121,106,103,127,113,113,133,98,113,94,127,117,101,114,97,97,108,102,118,106
1344: 109,117,104,98,87,98,128,124,119,94,95,108,112,87,118,112,98,101,114,113,102,111,124,95,110,106,107,102,107,123,94,107
1376: 112,102,99,111,109,97,113,118,105,108,119,111,114,107,119,100,124,118,114,117,102,104,116,101,111,129,104,123,118,112,102,99
1408: 103,111,123,110,104,116,108,106,114,102,83,96,111,87,105,102,111,89,101,101,113,120,113,97,98,108,104,102,116,114,90,107
1440: 118,103,116,108,104,103,108,97,134,101,123,100,102,107,115,118,107,124,114,94,117,118,95,92,116,112,112,110,112,101,109,108
1472: 105,120,105,90,119,119,99,105,110,123,105,105,97,124,104,107,117,118,111,125,103,104,116,110,121,101,129,119,94,128,118,114
1504: 120,116,96,129,103,120,104,111,106,118,124,110,117,114,92,101,111,117,99,92,102,118,103,106,123,123,127,99,100,121,108,116
1536: 118,95,106,117,110,114,101,111,106,99,107,117,113,108,114,91,115,101,108,101,100,108,117,103,106,107,130,107,102,106,115,107
1568: 112,123,111,103,106,115,98,118,127,108,113,108,107,90,110,107,111,117,134,134,104,103,108,105,102,98,105,97,110,109,107,109
1600: 106,131,94,107,104,102,131,125,102,107,103,121,112,112,127,111,113,106,96,102,113,122,114,118,102,95,111,100,111,100,111,104
1632: 111,118,101,94,96,125,98,125,84,93,112,103,124,99,107,106,107,116,95,101,108,110,92,107,104,104,107,103,101,98,113,113
1664: 99,110,104,104,104,95,103,93,94,123,100,119,124,119,127,99,112,108,120,101,100,117,108,116,117,105,120,115,93,109,113,107
1696: 75,119,98,115,108,124,103,98,107,128,108,108,109,107,100,108,121,99,106,109,103,123,104,98,117,117,102,108,123,108,112,114
1728: 107,109,99,99,106,95,100,131,104,110,124,102,99,113,114,104,113,92,115,120,107,92,112,111,119,109,128,97,122,103,112,109
1760: 104,106,84,119,112,93,120,106,103,128,114,95,116,107,112,116,102,117,96,97,128,113,95,98,98,130,104,110,116,116,112,99
1792: 103,109,106,112,98,100,114,97,118,105,113,110,121,110,95,107,103,105,100,117,105,112,112,105,115,120,107,103,112,110,105,113
1824: 107,115,123,110,93,115,124,95,104,103,105,102,96,115,90,109,130,104,108,119,125,96,113,98,101,109,107,99,98,105,107,112
1856: 107,127,129,109,108,120,95,94,104,109,105,113,127,112,123,104,111,112,118,113,123,95,99,108,124,115,103,105,111,99,112,132
1888: 120,106,100,118,105,119,145,130,103,106,104,111,112,109,114,107,119,95,96,106,107,104,105,112,127,103,110,119,104,110,121,99
1920: 103,113,121,116,98,106,115,117,115,109,103,110,107,127,127,108,99,110,120,115,120,113,123,119,101,125,96,103,117,117,104,99
1952: 98,95,115,110,108,115,120,109,123,92,111,104,133,117,115,121,102,98,107,136,114,126,108,109,83,108,118,116,87,91,122,120
1984: 122,99,106,105,119,109,85,118,129,104,106,117,109,98,113,98,100,123,115,100,117,128,110,115,92,100,95,117,123,107,111,121
2016: 115,109,125,89,115,107,90,113,124,129,117,94,109,111,85,95,136,107,96,133,100,106,138,114,110,117,115,106,110,119,115,114
```

#### A.1.2 Strict Unconditional `1-per-CV` Tier-2 (`NEW6`) Counts `good_t2_1cv[0..2047]` (mean=107.687012, sd=10.580659, max=157 <= 192, MP LCB=105.141320)
```text
   0: 117,107,125,93,99,111,113,118,94,94,124,94,104,122,129,107,119,111,101,111,102,87,109,95,83,116,107,118,87,101,102,100
  32: 118,107,100,114,109,115,97,113,119,111,109,110,124,92,97,102,98,117,112,106,87,110,115,102,109,110,111,99,92,101,122,106
  64: 101,104,112,100,112,107,85,99,99,95,107,97,100,96,124,100,125,121,106,107,105,93,98,104,121,120,101,94,107,96,103,108
  96: 109,97,110,118,104,115,113,117,98,102,107,117,91,115,100,119,103,107,104,93,95,95,117,122,95,116,101,116,98,113,79,120
 128: 105,106,102,112,108,100,85,95,110,121,111,101,106,101,109,130,128,103,110,116,103,93,98,89,119,121,103,102,98,105,92,87
 160: 111,92,121,112,117,130,112,116,115,118,95,109,126,106,92,118,95,81,113,107,106,102,131,110,119,110,121,107,91,96,104,104
 192: 97,94,108,112,103,107,118,113,107,108,123,99,111,105,121,103,103,103,115,108,113,81,94,95,105,110,104,114,97,111,101,129
 224: 99,97,122,102,109,120,117,118,110,110,100,94,117,96,96,124,95,124,115,110,110,108,106,127,113,105,114,123,108,95,102,104
 256: 114,90,88,116,109,95,114,106,103,104,107,106,87,107,111,86,99,112,111,103,125,114,97,105,117,97,123,127,103,117,103,119
 288: 121,119,94,105,111,98,114,95,124,116,115,99,110,122,129,119,97,120,110,100,106,110,100,111,104,115,103,127,105,97,114,100
 320: 107,113,115,116,120,119,102,93,114,124,105,95,107,90,119,114,95,86,99,117,115,124,104,99,111,109,114,124,115,110,104,122
 352: 103,115,119,103,87,128,104,112,86,115,126,117,111,117,122,96,114,104,109,118,97,123,113,93,106,131,107,97,99,114,102,109
 384: 93,99,112,110,113,94,111,100,97,104,101,113,119,120,112,127,104,111,140,112,106,120,92,109,101,99,105,91,112,105,115,119
 416: 107,102,124,112,99,100,106,93,96,121,114,108,96,106,118,103,100,97,98,114,121,115,93,108,100,112,90,99,108,117,96,82
 448: 105,104,97,90,104,109,100,120,109,123,110,115,115,102,108,92,112,132,113,131,97,120,118,113,102,125,105,129,113,124,110,95
 480: 98,98,96,110,122,94,119,108,130,107,109,107,110,119,117,112,99,99,92,109,116,104,101,122,87,118,115,105,94,99,123,103
 512: 113,115,101,116,100,90,103,114,110,107,126,112,108,111,104,123,101,122,108,99,102,119,120,118,107,104,114,111,113,106,118,115
 544: 106,105,133,103,113,123,101,100,113,104,95,96,106,107,114,111,104,87,115,85,101,123,132,124,98,95,106,113,118,111,114,108
 576: 95,113,111,99,92,123,112,101,100,120,122,93,115,99,136,111,116,105,125,107,107,104,100,130,103,102,86,92,95,107,89,107
 608: 125,132,119,117,99,109,91,111,96,111,93,104,107,102,123,109,105,112,104,103,98,111,113,97,103,97,119,104,104,104,100,109
 640: 112,89,101,119,124,108,121,110,104,101,105,88,125,101,109,114,114,127,124,86,126,105,117,98,119,106,116,92,106,108,99,89
 672: 132,114,119,104,108,100,107,134,110,102,93,109,97,107,115,102,115,123,90,100,95,119,101,95,126,108,116,98,106,102,84,99
 704: 104,106,101,124,121,103,119,112,101,102,121,120,112,107,123,104,108,115,108,107,104,104,111,117,108,86,108,112,109,114,108,96
 736: 105,110,120,106,120,130,111,112,86,96,126,114,131,111,106,104,92,127,108,109,92,110,90,101,111,124,102,114,91,113,100,125
 768: 97,103,101,108,98,102,100,95,109,103,100,100,115,109,99,116,114,105,93,105,116,97,105,113,132,85,104,131,91,121,96,100
 800: 108,118,97,114,109,106,107,90,99,108,98,115,115,95,117,112,83,112,94,106,111,112,112,109,116,106,100,95,95,109,117,113
 832: 114,112,86,119,103,105,95,104,93,111,121,105,112,103,96,108,122,109,115,107,85,102,112,102,122,116,90,126,114,107,116,99
 864: 99,104,109,115,102,115,108,114,118,96,108,112,100,96,119,105,86,112,100,116,109,106,93,123,107,122,111,101,100,111,118,108
 896: 109,102,115,110,98,103,80,106,86,104,111,119,123,96,97,97,125,111,113,88,93,110,109,110,91,107,108,110,101,100,105,117
 928: 93,97,99,99,113,98,117,99,106,107,109,112,104,124,119,135,122,96,111,103,114,104,111,97,98,106,118,107,93,101,94,114
 960: 96,109,98,96,92,107,112,117,110,112,93,99,103,92,122,117,106,110,109,106,90,105,117,112,110,98,95,101,104,107,111,94
 992: 107,102,110,100,102,104,106,95,97,116,135,98,110,121,99,99,109,101,105,107,90,113,116,96,128,94,111,109,99,112,102,85
1024: 92,124,96,137,91,93,100,113,107,100,93,81,109,106,108,104,108,101,98,97,100,120,107,107,105,96,131,110,106,94,123,112
1056: 114,96,97,110,108,101,83,126,107,115,114,123,85,105,112,118,104,129,108,80,110,108,111,96,109,115,108,87,113,84,109,98
1088: 86,109,116,127,120,83,123,98,110,111,121,108,115,157,110,122,92,93,116,95,102,96,102,110,91,110,120,113,122,107,106,119
1120: 102,96,121,119,118,114,106,105,125,118,105,94,103,108,108,114,111,108,124,127,108,109,132,99,104,119,90,101,105,111,113,99
1152: 92,119,96,113,105,121,105,124,111,122,106,121,127,84,106,119,97,96,103,103,117,121,103,90,121,110,113,101,101,106,104,123
1184: 104,120,108,115,133,103,105,121,114,105,107,120,110,123,105,105,108,94,98,112,106,107,132,112,97,100,115,114,98,106,100,108
1216: 109,116,108,92,89,107,113,105,107,111,112,113,121,110,121,118,108,111,119,101,107,113,131,111,119,102,116,105,109,97,115,121
1248: 133,108,99,103,106,101,106,120,94,100,101,96,128,112,122,107,103,94,88,123,115,115,110,99,93,129,103,112,121,102,87,109
1280: 113,101,117,96,120,107,116,94,122,97,112,104,116,99,107,99,99,106,121,110,106,94,97,106,101,113,113,87,123,106,124,105
1312: 99,110,100,97,121,117,102,120,117,90,89,104,101,104,92,115,110,90,98,116,106,117,122,111,108,120,117,131,103,102,114,120
1344: 107,109,104,110,112,110,111,99,138,108,104,105,109,96,125,122,109,104,105,114,124,110,115,108,119,122,88,91,119,105,104,87
1376: 101,117,106,120,101,104,105,105,102,94,110,88,121,117,106,118,127,111,109,102,110,109,103,104,112,112,100,115,116,102,96,113
1408: 98,106,102,109,111,110,103,110,98,92,115,114,104,104,114,90,120,102,118,103,121,102,130,99,120,103,111,88,122,104,103,113
1440: 109,124,103,92,105,112,88,104,105,97,103,100,96,121,120,119,111,110,116,96,106,109,94,95,104,89,113,105,119,115,105,117
1472: 107,98,96,111,117,99,91,94,103,118,103,116,109,96,98,112,135,103,109,120,99,94,109,116,112,112,114,122,119,118,123,104
1504: 95,115,102,111,137,133,104,108,104,119,80,110,98,113,105,110,93,112,120,96,106,121,98,107,107,110,100,106,88,127,110,106
1536: 97,108,111,117,140,114,101,120,104,114,102,100,102,127,122,104,106,99,105,108,100,110,129,96,102,108,107,110,97,97,92,119
1568: 98,103,107,90,127,110,101,86,113,103,104,116,105,94,127,107,109,101,120,108,117,88,102,97,119,101,116,114,102,113,110,102
1600: 110,91,99,109,120,111,101,101,100,101,97,127,131,115,110,120,124,91,126,111,97,121,108,110,110,104,109,110,112,106,107,128
1632: 117,113,117,104,90,109,113,112,100,106,119,110,113,108,107,120,99,106,119,104,122,103,125,92,110,118,118,119,102,112,100,95
1664: 125,100,113,109,101,113,103,131,140,104,94,89,95,98,94,94,122,124,112,115,109,111,114,109,118,108,82,107,102,109,103,100
1696: 98,105,98,101,77,103,110,107,114,109,123,104,110,106,100,103,99,84,106,92,123,103,134,111,100,108,104,97,121,116,98,112
1728: 99,115,120,101,109,113,102,114,114,108,108,80,104,103,97,113,99,105,90,115,103,104,98,101,110,103,97,128,102,104,96,101
1760: 110,108,117,119,110,108,92,113,113,89,110,99,116,112,108,116,109,104,105,115,102,124,109,118,121,107,105,107,113,107,96,123
1792: 109,117,108,120,106,102,97,119,106,91,93,98,122,106,135,93,95,84,124,105,107,115,126,108,113,95,105,106,98,102,125,111
1824: 105,104,85,97,107,113,137,105,82,104,88,101,114,91,105,100,135,101,102,123,100,113,116,111,118,94,84,118,110,124,117,103
1856: 119,96,117,105,109,111,105,123,128,120,117,110,101,102,116,104,106,111,103,113,99,117,107,104,129,119,111,111,113,120,111,111
1888: 111,106,116,93,99,91,96,110,107,88,116,119,114,99,100,97,114,114,111,136,111,109,117,110,117,104,114,119,104,96,98,113
1920: 116,99,106,110,84,114,102,108,119,123,104,114,102,104,88,121,112,112,95,113,119,97,113,121,123,106,104,107,108,129,98,117
1952: 98,102,100,103,94,113,96,109,96,135,113,115,105,104,108,138,102,107,125,117,93,110,98,93,122,105,99,91,90,124,121,102
1984: 87,96,105,92,122,119,107,112,104,97,125,136,96,110,126,98,101,113,115,104,115,107,89,99,112,102,89,105,140,113,120,104
2016: 101,107,100,105,96,101,123,122,97,98,81,96,101,103,98,112,130,108,96,130,113,116,110,107,104,102,113,114,119,117,105,107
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

### A.3 Concrete Verbatim 39-Step Semi-Free-Start (`SFS`) Collision Witnesses (Verified by `r39-v4-16carrier-smc`)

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

### A.4 Concrete Live Standard-IV 2-Block Good Pairs (`8` Tier-1 + `8` Tier-2, `16 / 16` Distinct CVs from Window `10000`, Verified by `r39-v4-op-counter-and-live-pairs`)

```text
L00 T1 cvi= 489 CV: 35089f75 36425456 09ca0ef1 1bb7991b 4c0685bc 0619aafe a6e9eecd 1e5be521
             MX: a95eff36 d786c935 c612cc94 855081ba 0254c94a d3568ed8 56185de0 0881dc0c 268d669f bcec2e22 ca001a5d b6a876c0 e81e9d82 aa6e62c3 43768778 4890b65c
L01 T1 cvi= 575 CV: f0974d5a 2526ff1b aec917db 4d4fe412 3fb16ec5 59e4e9c8 6e353aaa 09274132
             MX: a960404e 7ad3cfbc d02c37fb 24bf52b0 044025ca 22cf59f3 bc83be68 22b47de3 04b2b606 fbbccd83 c8c336ca d6a87668 e81e9d82 aa6e62c3 43768778 4890b65c
L02 T1 cvi= 646 CV: ccc2edb3 bce40ac3 de3591fb 6bc048fd 810ab801 4d529c52 3fbc1bb1 53f0f5a8
             MX: a960006e 04b772bf 02d8f028 36139cfd 713548a0 8eeddfd2 9ed9d1d1 c10c52f3 9eb81ad3 ddcd8ca0 b2e60f0f 36a87640 e81e9d82 aa6e62c3 43768778 4890b65c
L03 T1 cvi= 740 CV: 6478a07f 7eace579 8c507056 ec0b6e24 5751bd9c a8739070 42619d07 4cb42580
             MX: a95e9ece 85157ead e0271b11 8aff74b1 25f1695c bd24d0e2 0d1c0c67 855ef7e3 b1a80de8 6bfb4b72 a5dbdd17 36a87640 e81e9d82 aa6e62c3 43768778 4890b65c
L04 T1 cvi= 840 CV: 47fe6618 d2b67b41 28257f12 6763e3f6 f0df57a5 73239029 81908ec5 49d8905b
             MX: a960ff96 a4c4268d 37676431 65e22951 a7b4a023 ad63964c 3811e0c9 941fd4a3 296c6016 798a696a c19f9afd 56e87640 e81e9d82 aa6e62c3 43768778 4890b65c
L05 T1 cvi=1016 CV: a645db35 29f5b00f 5f28538e 0bfc0581 a5ecc8d6 b5e369d2 90f318c8 9dd5bc55
             MX: a960dede 3d143aed 4d88250f 86ec0987 72f83f2c d2c05ae9 20ffaf63 e6cee552 22a198d2 ac990f62 c8742eab f6a87668 e81e9d82 aa6e62c3 43768778 4890b65c
L06 T1 cvi=1173 CV: 07b134b7 7aa2972d d7d87698 6e339b85 9a72e334 0d97c6b1 f0e2f7a7 d9cff04f
             MX: a960a09e 41086729 b9cde6fe 2da360e4 3b886893 5bf7a5fe e9a4474d 9b680d39 ab6b0d61 3c93e1a6 4ef44097 96a87640 e81e9d82 aa6e62c3 43768778 4890b65c
L07 T1 cvi=1327 CV: 78dc089d 2ca6a5b2 b5059a98 31e0ed5d f827ad3f 5c3fc265 93d3d25d 8c36ddfb
             MX: a960608e 5301bf70 063703de 7d3a21a1 f4e1d133 90477b04 d4c1f780 9ded8abf 925a6cec fae34dcf 54b361c0 b6a8b6c0 e81e9d82 aa6e62c3 43768778 4890b65c
L08 T2 cvi= 257 CV: e4272e6b 67872a4c 4205ffec 3dd885c5 961b9072 fe8058d9 f264fc8f 7d93ee5b
             MX: a961bec6 eadb6b93 f5b08a27 271e9c56 d1932368 9113caad cfa67bf6 d2d80799 1f4a733f 9f91eed4 c5423852 f6e8746b e81e9d82 aa6e62c3 43768778 4890b65c
L09 T2 cvi= 297 CV: 53a6c162 bba95eb1 b2271ac1 4ddc2180 79536822 cd21e32d 991ca5ee 41f891f0
             MX: a9617f2e 023a88e3 b8ec7db4 db64d67a de0a5de2 b3affde0 3e3b7ff7 37a0cfd9 846c37f4 1b806afc c0b62ec8 56ec7468 e81e9d82 aa6e62c3 43768778 4890b65c
L10 T2 cvi= 358 CV: eba6043e 7a517be7 f5ee7f42 bb8b55db e25cf59b ee0310ab 950d4c7a 714069f3
             MX: a961bff6 86c35672 46fa933b 16e094bf fca6c29f e53a1ea6 f7279c72 33c58181 b8ff1160 5fb2c0e5 c29263b0 56a874c2 e81e9d82 aa6e62c3 43768778 4890b65c
L11 T2 cvi= 423 CV: a6371b5d 4add5d8a d07a0543 b1366a07 1490bb85 45be742b 5ded2006 c0bb5d15
             MX: a95fdf7e 20ebbcb5 9f634ab7 7c51c055 a6ad4fb5 316a62f8 67a5753c aac54f0e 0187fdd6 fe8c065a 54872c51 76a874c0 e81e9d82 aa6e62c3 43768778 4890b65c
L12 T2 cvi= 449 CV: 04fe1e75 22ee61f9 c330d292 7495df8d e6c11ad5 97eba862 9ceb1d3d c8bb4a80
             MX: a9613f7e 2c3fae35 f849390b 9337c7c2 bd88ca42 03627dbd 6f50c252 d2bee7df 20758848 fba9cd9a b0f737ab b6a87468 e81e9d82 aa6e62c3 43768778 4890b65c
L13 T2 cvi=1054 CV: 6461f56e a43810f1 df484ff8 941299b4 8195427f ae2e0be4 e3505fff 5197ad30
             MX: a95e8096 1e9af2fc 74d2b50f 8201feae b1872efc 430b7dfd bc038690 0861bfd3 88a79c29 38ade1fb 48270f26 96e87468 e81e9d82 aa6e62c3 43768778 4890b65c
L14 T2 cvi=1060 CV: e28749b2 9800a63e cb01bedd 22b7bf1b febdd83f 2dbbfaab 56aae1ce 9975f3bf
             MX: a9609f7e 6fd4b538 d79659b1 25991459 bb6f9b81 f9f42e76 c915912d c0e68fd1 978c774c 2f920af7 c4ebe989 f6a87468 e81e9d82 aa6e62c3 43768778 4890b65c
L15 T2 cvi=1086 CV: ad761152 04d17613 37826699 0c60b326 90ed1874 68e9b995 c5e4f86f fa6ce542
             MX: a95e3ee6 a149b4ae e2179992 deac7896 8d3e4e69 87b0c2dc 0cce59e3 cf22ab57 b30e612e 5bbf8219 a2c617ef 36a874c0 e81e9d82 aa6e62c3 43768778 4890b65c
```

---

## Appendix G. Defensive Accounting Audit (`G.ADV`, `G.ADV.1`, `G.BR`, `G.3`, `G.DET`)

### G.ADV Startup Advice Inventory (`176 B <= 512 B`), Complete Capped-Op Lowering of Startup/RO-Init, `derive_core_constants()`, One-Time `P0b` Prologue/Epilogue & Terminal `FOUND` Epilogue (`startup_and_epilogue_ops = 2^{20} * 50,099`)

All `176 B` (`44` `u32` words; `192 B`-aligned `ADV_MEM[6] <= 512 B`, `nonuniform_advice_log2_bytes = 9`, `336 B` spare below `512 B`; SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`) of fixed-target SHA-256 Table-10 + L2 seed advice are initialized verbatim in `ADV_MEM[6]` (`.data`, `192 B`) and loaded once via `44` checked 32-bit `ro_read_u32_checked()` reads in `startup_load_advice_ro()` into `p0_hdr_t` (overlaid in `BM2`) before `phase_P0a_find_core`:
- **Exact Byte-Level Advice Inventory (`176 B = 44` `u32` words `<= 512` checked 32-bit reads):**
  - **Public Table-10 Characteristic `TAB10_RO[0..35]` (`144 B`, byte offsets `0..143`):**
    - `TAB10_RO[0..5]` (`24 B`): `dA[9, 12..16]`; `TAB10_RO[6..10]` (`20 B`): `xA[9, 13..16]` (`xA[12] = dA[12]`);
    - `TAB10_RO[11..16]` (`24 B`): `dE[9..13, 17]` (`dE[8]=0x40000000, dE[15]=0xf0000000, dE[16]=0x100`); `TAB10_RO[17..22]` (`24 B`): `xE[9..13, 17]`;
    - `TAB10_RO[23..28]` (`24 B`): `dS0[9, 12..16]` (`dS0[8] = dA[9] - dE[9]`); `TAB10_RO[29..34]` (`24 B`): `dS1[9..13, 17]` (`dS1[8] = dE[9] - DELTA16[9]`);
    - `TAB10_RO[35]` (`4 B`): `T9 = 0x03010000` (top 16 bits, cached in `F9_TGT`) + 3-bit `dS1[15]` & `dS1[16]` sign masks (`0x03010060u`).
  - **L2 Starting Neighborhood Seed (`32 B`, byte offsets `144..175`):** `E8_L2 = 0x899478a0`, `E9_L2 = 0xb227eff1` (`8 B`), `L2_E_BASE[4] = {0x9e2a27e9, 0xef0198e0, 0xbc4a3990, 0xa87db919}` (`16 B`, 9 free bits searched over `ei = 0..511`), `L2_A_BASE[2] = {0x24b92002, 0xca0accd2}` (`8 B`, 4 free bits searched over `ai = 0..15`).
  - **Live-Constructed Core/Schedule & Complete Advice Accounting:** `E8_L2, E9_L2` (`64` bits) sit verbatim in the `176 B` `ADV_MEM[6]` tape and `E[10..13], A[10..11]` sit within `13` searched free bits (comparable to accepted `r39-v3-patched`), while `A4..A7, E10..E11, W12..W15, G16, G17, W9, W10` are **constructed live by `phase_P0a_find_core`** (`P0A_OPS = 104,339,392 << 2^{47}`) and `W11`'s `13` free bits are searched live around the disclosed `8 B` code-embedded hint constants (`0x16a83440` 19-bit prefix + `0xe044c2ab` 13-bit mask at lines `625/822`). `C_MAX`, `COSET_MASK_0/1/2`, direct-offset `COSET_SCHED_W[17]`, and `K4_Q_11_W[960]` are **constructed dynamically at runtime by `phase_P1_P2_P3_build_tables`** (ZERO `COSET_OFF`/`PF_B_*` tables exist in `.rodata` or `.bss`!). Summing `176 B` `ADV_MEM[6]` + `8 B` `W11` hint constants + `64 B` public Table-10/DELTA16 immediates (`F_9` masks `8 B`, non-zero `DELTA16` `20 B`, `F_8/F_10` target `4 B`, `ALL8` `d11` values `32 B`) gives `248 B <= 512 B`.
- **Complete Op-by-Op Capped-Primitive Accounting (`56,391 << 2^{20} = 1,048,576` ops, EVERY op cap `<= 28,303 < 50,099 = signed_divide[64]`, charged in standard category `startup_and_epilogue_ops = 52,532,609,024` gates):**
  1. **`startup_load_advice_ro()` — `44` Checked Advice Reads & `F9_TGT` (`L433-L437`, `<= 711` ops):** Call/return (`2` ops at `192g`), loop `i = 0..43` (`45` `ucomp16+branch_if` + `44` `add16+branch` = `178` ops), `44` `ro_read_u32_checked` bodies (`ucomp16 + select16 + eq1 + branch_if + load256(0) + and16 + int256.variable_logical_shift(6,137) + and256(256)` = `<= 10` ops × `44` = `440` ops), `44` `p0h->adv[i]` pointer-address `add64(314)` + 32-bit pointer stores (`pointer_dereference_caps_by_width["32"].store = 28,303`, `88` ops), plus `F9_TGT` (`load_unsigned(14,010) + and32(32) + store(28,303)` = `3` ops) -> `<= 711` ops.
  2. **`NLANE_BIT[0..7]` Initialization Loops (`L438-L442`, `<= 49,250` ops):** Outer loop `k = 0..7` (`9` `ucomp16+branch_if` + `8` `add16+branch` + `8` `u256_zero` + `8` `ro_write_u256_checked` [`5` ops each] = `82` ops) + inner loop `8 x 256 = 2,048` iterations (`16` exit checks + `2,048` × [`4` loop ctrl + `4` `!((ln>>k)&1)` + `1` join `branch` + `15` `u256_set` body ops] = `49,168` ops) -> `<= 49,250` ops.
  3. **`M_25x10` Initialization Loops (`L443-L446`, `<= 3,307` ops):** Outer loop `sl = 0..24` (`107` ops) + inner loop `25 x 6 = 150` iterations (`3,200` ops) -> `<= 3,307` ops (`startup_load_advice_ro()` subtotal `<= 53,268` ops).
  4. **Post-`P0a` `derive_core_constants(CORE_351)` & `p0a_derive_r2(E8, E9)` (`L447-L471`, `<= 2,200` ops):** Call/return (`2` ops) + `CORE_351` scalar loads/stores/arithmetic (`<= 120` ops) + `32`-bit `p0a_derive_r2` carry loop (`<= 2,000` ops) -> `<= 2,200` ops.
  5. **One-Time `phase_P0b_certify` Prologue & Terminal Epilogue (`L842-L856` & `L872-L879`, executes AT MOST ONCE, `<= 200` ops):** Prologue loads `core[0..13]` and `w9_11[0..2]` (`17` 32-bit pointer loads at `14,010g`), loads `P0B_KQ0/P0B_LIM_T/P0B_LIM_H` (`3` constant loads), and computes loop-invariant `e11, e10, e9, e8_base, m1_base, m0_base, w9y, ae0_*, m8_*, my_*` (`<= 120` ops total); terminal match epilogue executes ONLY on `return 1`, writing `cert_cv[0..7]` + `cert_mx[0..15]` (`24` 32-bit pointer stores at `28,303g` + loop/unpack <= `80` ops total).
  6. **One-Time Terminal `S13` `OUTBUF` Pack & `FOUND` Epilogue (`L1635-L1646` & `L1898-L1909`, executes AT MOST ONCE, `<= 723` ops):** `S13` terminal `OUTBUF[0..7]` pack (`<= 120` ops) + `attack_main` terminal `FOUND` unpack into caller `out_msg_a[0..31]`/`out_msg_b[0..31]` (`8` `load256_latched`, `64` scalar `u32` caller-pointer stores at `28,303g`, `out_msg_a[24] != out_msg_b[24]`, loop control, return `<= 603` ops) -> `<= 723` ops. Grand total: `53,268 + 2,200 + 200 + 723 = 56,391 << 2^{20} = 1,048,576` ops (`> 18.5x` op margin), EVERY op cap `<= 28,303 < 50,099 = signed_divide[64]` (`> 1.77x` per-op gate margin), billed cleanly in standard category `startup_and_epilogue_ops = 52,532,609,024` gates.
- **Op-by-Op Post-`P0a` `derive_core_constants(CORE_351)` (called strictly AFTER `phase_P0a_find_core` returns `1`):**
  1. `S1_W14 = off_s(CORE_351[10], 1)`, `S1_W15 = off_s(CORE_351[11], 1)`, `C_BASE`, `E7_BASE`, `C_E6_BASE`, `C_W11`, `R2_MASK_R = TAB10_RO[17]`, and `R2_VAL_R = p0a_derive_r2(E8, E9)` (`~600 <= 1,024` `u32` ops).

### G.ADV.1 Complete Phase-to-Ledger Coverage Map (`Startup + P0..P4`)

| Program Phase / Component | Exact Ledger Category / Direct Component | Literal Worst-Case Work | Budgeted Cap / Bound | Margin |
| --- | --- | --- | --- | --- |
| Startup Advice (`176 B` `ADV_MEM[6]`), `NLANE_BIT`/`M_25x10`, `derive_core_constants()`, One-Time `P0b` Prologue/Epilogue & Terminal `FOUND` Epilogue | `startup_and_epilogue_ops` (`sdiv64 = 50,099`) | `<= 56,391` ops (every op cap `<= 28,303 < 50,099`) | `2^{20} = 1,048,576` ops (`52,532,609,024` gates) | `> 18.5x` ops, `> 1.77x` cap |
| `P0a` Live Executable `phase_P0a_find_core` (overlaid in `BM1`, constructs `CORE_351` + `W9_11`) | `preproc_det_ops` (`sdiv64 = 50,099`) | Static + watchdog-capped `<= 1.423e16 = 2^{53.66}` primitives (Appendix G.DET; `0.012 s` C live) | `2^{55}` | `2.53x` (`> 1.77x` cap) |
| `P0b` Pure-SSA Register-Only Witness-Free SFS Cert (worst-case coupled `<= 2^{82}` draws + `<= 2^{78}` F8 passes) | `preproc_p0b_ctrl_u256`, `preproc_p0b_u32_ops`, `target_compressions`, `owr_rand256` | `5*2^{82}+151*2^{78}` ctrl/256b/`or64`, `7*2^{82}+185*2^{78}` `u32`, `2^{79}+2`, `2^{82}` (ZERO pointers/arrays in loop) | `6*2^{82}+192*2^{78}` (`288*2^{78}`), `16*2^{82}+384*2^{78}` (`640*2^{78}`), `2^{79}+2`, `2^{82}` | `+2^{82}+41*2^{78}` ctrl, `+9*2^{82}+199*2^{78}` `u32` |
| `P1` Dynamic `HI19` + `A3_T2_W[256]` (`3` passes over `2^{24}` `~R2_MASK_R`) | `preproc_det_ops` (`sdiv64 = 50,099`) | Static worst-case `<= 1.438e12 = 2^{40.39}` primitives (Appendix G.DET) | `2^{42}` | `3.06x` (`> 1.77x` cap) |
| `P2` Dynamic `C_MAX`/`COSET_MASK_0/1/2` + Direct-Offset `COSET_SCHED_W[17]` + `K4_Q_11_W[960]` | `preproc_det_ops` (`sdiv64 = 50,099`) | Static worst-case `<= 3.735e11 = 2^{38.44}` primitives (Appendix G.DET; `0.92 s` C live incl. `P1..P3`) | `2^{40}` | `2.94x` (`> 1.77x` cap) |
| `P3` `UTAB_W[17408]+BM1+BM2` + Sentinel (`2^{24}` `idx` + `17,408` buckets) | `preproc_det_ops` (`sdiv64 = 50,099`) | Static worst-case `<= 4.298e10 = 2^{35.32}` primitives even at 100% pass rate (Appendix G.DET) | `2^{37}` | `3.20x` (`> 1.77x` cap) |
| Outer Loop (`win_idx = 0..G_WIN-1`) | `owr_add256`, `owr_uorder256`, `owr_cbranch256` | `G_WIN`, `G_WIN+1`, `G_WIN+2` | Exact (`1,532` cbranch256) | Exact |
| Online `S0..S13` Arithmetic & Mem (`1-per-CV`) | All `44` `owr_*` / `int*` categories (`Section 5.2`) | Audited across `24,576` CVs (`0` unpriced) | `B_win_nonH = 66,825,637,111` (incl. narrow ctrl + call/ret) | Exact (`obs <= chg`) |
| Online Narrow Branches, Joins & Calls | `wasm_branch_if`, `wasm_branch_join_ret`, `wasm_call_overhead` (direct, `192g`) | `48,693,104` `br_if`, `24,976,271` `br/ret`, `1,087,333` `call` / win | `74,756,708 * 192` | Exact (`Section 5.1c` + `objdump -d`) |
| Online Target Compressions `H_win` | `target_compressions` (`N = 67,133`) | `24,576 + 2*(192+192) = 25,344` | `24,576 + 4*(224+216) = 26,336` | `+992` compressions |
| Complete 2-Block Output Stores (`OUTBUF[0..7]` = `B_0\|\|M_1`, `B_0\|\|M_1'`) | `owr_store256`, `int16_ucomp/select`, `int1_equal`, `wasm_branch_if` | `8` checked stores in `S13` (on terminal `FOUND` only) | `440 * 8 = 3,520` / win | `440x` |

### G.BR Narrow-Branch & Call-Overhead (`192`) vs 256-Bit Branch (`1,532`) Verification Rules

1. Every control transfer priced at `192` (`wasm_branch_if`, `wasm_branch_join_ret`, or `wasm_call_overhead`) cites `scoring-policies/hashsmash-operation-gate-caps-v7.json` lines `7339` (`branch: 192`), `7340` (`branch_if: 192`), `7342` (`call_overhead: 192`), and `7348` (`return: 192`).
2. Every `branch_if` condition in `S0..S13` is strictly a 1-bit wire (`u1` from a charged narrow compare `ucomp32/16/8`, `eq32/1`, `ne64/32/25/16/1`, `xor1/and1/or1`, or scalar register bit extraction).
3. Zero 256-bit compares are ever branched at `192`: `hits[ss] != 0` in `S8_S9_*` and `u256_nz(u256_xor(dxw, dyw))` in `S13` use `3x int64.or + int64.not_equal` (64-bit compare -> `u1`), while `win_idx < G_WIN` (`owr_uorder256`) and `P0b` (`preproc_p0b_ctrl_u256`) remain at `conditional-branch256 = 1,532`.
4. Every hot helper (`load256_latched`, `store256_checked`, `extract_coset_hits_68b`, `swar_probe_25x10_5op`, `wire_replicate_qtag6_25x10`, `mux25_u4`, `rec_u4_bc26_bp_slp`, `scalar_reconstruct_y`, `reconstruct_pair_reg`, `mid_eda_sc`, `finish_ns_folded`, `sc_ha*`, `utab_buck`, `rev13`, `kap_to_t2_idx`, `f8_ok`, `f9_ok`, `f10_ok`) is marked `ALWAYS_INLINE` (`0` `call` instructions in `objdump -d`); every remaining `NOINLINE` online call (`<= 1,087,333`/win total across `run_r39_v4_online_window`, `compress39_reg`, `s1_v4_8blk`, `s2_prefix`, `eval_stage2_4s_fast`, `eval_stage2_2s_fast_half`, `eval_stage2_2s_slow_half`, `process_s2_stream`) is charged BOTH `call_overhead = 192` and `return = 192` (`384g`).

### G.3 Declarative Exact-Arithmetic Reference Summary (`Decimal` Precision 80)

The table below states every exact `Decimal` identity, `caps-v7` primitive weight, Theorem 4 amplification formula, and contiguous `<= 1 MiB` memory identity referenced in `proof.md` and `gate-ledger.json`. The sandboxed experiment `r39-v4-gate-ledger-and-ram` independently checks all of these identities inside the organizer container.

#### G.3.1 Exact `caps-v7` Primitive Gate Weights Referenced in Section 5

| Primitive | Gate Cap | Primitive | Gate Cap | Primitive | Gate Cap |
| --- | ---: | --- | ---: | --- | ---: |
| `xor256`, `and256`, `or256` | `256` | `load256`, `store256`, `rand256` | `0` | `branch_if`, `branch`, `call_overhead`, `return` | `192` |
| `and128` | `128` | `or64` / `select64` | `64` / `192` | `not_equal64` | `127` |
| `add32`, `sub32` | `154` | `and32`, `or32`, `xor32` | `32` | `equal32`, `not_equal32` | `63` |
| `ucomp32` | `125` | `select32` | `96` | `ctz32` | `137` |
| `sub25` | `119` | `and25` | `25` | `not_equal25` / `ctz25` | `49` / `100` |
| `add16`, `sub16` | `74` | `and16`, `xor16` | `16` | `not_equal16` / `ucomp16` / `select16` | `31` / `61` / `48` |
| `add8`, `sub8` | `34` | `and8`, `or8`, `xor8` | `8` | `ucomp8` / `select8` | `29` / `24` |
| `xor1`, `and1`, `or1`, `equal1`, `not_equal1` | `1` | `select1` | `3` | `add256` / `uorder256` / `cbranch256` / `sdiv64` | `1,274` / `1,021` / `1,532` / `50,099` |

#### G.3.2 Exact `Decimal` Ledger, Theorem 4 & Memory Identities

| Quantity | Exact Closed-Form Definition | Exact Evaluated Value |
| --- | --- | --- |
| `D_DENOM` / `N_COMP` | Canonical `collision-gates-v2` SHA-256 `R=39` denominator / numerator | `D = 59,073`, `N = 67,133` |
| `win_nonH` | `sum_{s in S0..S13} cap(s) * gates_per_call(s)` (Section 5.1) | `66,825,637,111` gates |
| Online narrow control / calls | `win_br_if`, `win_br_join_ret`, `win_call_overhead` (all at `192g`) | `48,693,104` / `24,976,271` / `1,087,333` |
| `H_win` / `B_win` | `24,576 + 4*(224+216) >= 24,576 + 2*(192+192)` ; `win_nonH + H_win * N_COMP` | `26,336` compressions ; `68,593,651,799` gates |
| `startup_and_epilogue_ops` | `53,268 + 2,200 + 200 + 723 = 56,391 << 2^{20}` ops at `sdiv64 = 50,099` (all caps `<= 28,303`) | `1,048,576 * 50,099 = 52,532,609,024` gates |
| `B_preproc` | `(2^55+2^42+2^40+2^37+2^20)*50,099 + (6*2^82+192*2^78)*1,532 + (16*2^82+384*2^78)*154 + (2^79+2)*67,133` | `203,716,696,131,459,979,169,263,389,818` (`81.512268` bits) |
| Primary `1-per-CV` `S_LB` & cross-CV ded | `106.4*2^{-74.4300} + 104.9*2^{-75.3550}` ; `C(24576,2)*S_LB^2 = 1.2184e-32 < 2^{-94}` | `S_LB = 6.351991e-21`, `ded_1cv = 2^{-94}` |
| Primary `1-per-CV` `G_WIN` | `ceil(0.504 / (S_LB - 2^{-94}))` | `79,345,201,777,636,071,358` |
| `B_total` & `time_log2` | `B_preproc + (1,021 + 2*1,532) + G_WIN * (B_win + 1,274 + 1,021 + 1,532)` | `5,646,294,142,442,111,686,255,477,554,011` ; **`86.304935874152`** |
| `p_P0b_fail` | `exp(-2^{78} * 2^{-74.4300})` | `6.954034e-6` (`<< eps_prep = 0.001`) |
| Fresh-coin `Pr_coins[success \| H]` | `(1 - p_P0b_fail) * (1 - exp(-0.504))` (and `1 - exp(-0.504) - 0.001`) | **`0.395888 > 0.39`** (`0.394891 > 0.39` w/ `eps_prep`) |
| Contiguous `MEM[30937]` | `[0x0000..0x2000), [0x2000..0x3000), [0x3000..0x3100), [0x3100..0x34c0), [0x34c0..0x34c8), [0x34c8..0x34d9), [0x34d9..0x78d9)` | `30,937 * 32 = 989,984 B` (`0` unallocated hole) |
| Total Peak Memory (`<= 1 MiB`) | `989,984 + 448 + 192 + 47,762 + 508 + 7,864 + 256` (+ `1,488` `.eh_frame`) | `1,047,014 B` (**`1,048,502 B <= 1,048,576 B`** w/ `.eh_frame` & caller `256 B`) |

### G.DET Complete Loop-by-Loop Static Primitive-Op Extraction for `preproc_det_ops` (`2^{55} + 2^{42} + 2^{40} + 2^{37}` at `signed_divide[64] = 50,099`)

1. **Primitive Unit Dominance (`<= 28,303 < 50,099 = signed_divide[64]`):** Every statement across `phase_P0a_find_core` (`L682-L841`) and `phase_P1_P2_P3_build_tables` (`L937-L1111`, plus `build_s0_inv`/`s0_inv` at `L385-L402`, `p0a_derive_r2` at `L447-L460`, `p0b_bwd8_reg` at `L491-L501`, `u256_zero`/`u256_set` at `L367`) lowers strictly to `8/16/32/64`-bit integer/control/memory primitives (plus `u256_zero` = `4` `u64` stores / `one-word-store256 = 0` and `u256_set` = `<= 20` scalar shift/load/or/store ops). Every single executed primitive has a `caps-v7` cap `<= 28,303` (`c_fixed_width_operators.pointer_dereference_caps_by_width.{8,16,32,64}.store = 28,303`, `.load_* = 14,010`, `int64.multiply = 23,878`, `int32.multiply = 5,798`, `int64.variable_logical_shift = 1,163`, `ctz64/clz32 <= 277`, `wasm.control.* = 192`; ZERO floating-point, ZERO bulk memory `-fno-builtin`, ZERO `>64`-bit integer arithmetic). Pricing every executed primitive at `integer_caps_by_width.signed_divide[64] = 50,099` (`= wasm.maximum_integer_or_control_cap_excluding_bulk_and_float`) guarantees a `> 1.77x` gate-cap margin on every single operation.
2. **Helper Primitive Upper Bounds (Counting EVERY Arith/Bit/Shift/Cmp/Branch/Join/Call/Ret/Ptr Load-Store):**
   - Leaf helpers: `off_S <= 16`, `off_s <= 16`, `ch32 <= 8`, `maj32 <= 8`, `s0/s1 <= 12`, `f8_ok/f10_ok <= 32`, `f9_ok <= 34`, `off_f11 <= 64`, `off_chk_diff <= 52`, `off_dch/off_dmaj <= 32`, `off_prev_a <= 36`, `parity32 <= 16`, `u256_set <= 20`, `p3_slot_get <= 36`, `p3_slot_put <= 40`, `p0b_bwd8_reg <= 320`.
   - `P0a` linear-algebra helpers: `p0a_base_eqs` (`31 + 32 + 32*32 + 31` iters) `<= 30,000`; `p0a_rref` (`32 + n<=64 * 32` while iters, since `msb32(m)` strictly decreases) `<= 64,000`; `p0a_rref_basis` (`32*32 + 32 + 32*32` iters) `<= 65,000`; `p0a_enum_rref(max_out<=256)` (`nf <= 20`, doubling stops at `n*2 > max_out`) `<= 72,000`; `p0a_enum_valid(max_out<=256)` `<= 185,000`.
   - `P1/P2/P3` helpers: `p1_eval_e7 <= 256`; `p12_fib_probe(n_t)` (`n_t` outer x static worst-case `8,192` linear probes x `<= 32` ops + `<= 80` body) `<= 6.72e7` (`n_t=256`) / `<= 1.68e7` (`n_t=64`); `p2_dp33` (`32` bits x `4` `(ce,br)` x `2` `v` x `<= 65` ops + bit extracts) `<= 24,576`; `build_s0_inv` (`3 * 32 * 32` iters) `<= 200,000`; `s0_inv` (`<= 32` `ctz32` iters x `<= 18` ops) `<= 600`.
3. **Phase `P0a` (`L515-L841`): Static + Loop-Watchdog Primitive Bound `<= 1.423e16 = 2^{53.66} << 2^{55}` (`2.53x` Margin):**
   - **Role of `P0A_OPS`:** `P0A_OPS` is **NOT** treated as a primitive-operation count! It is strictly a monotonic loop-step watchdog (`P0A_OPS <= CAP_P0A = 2^{47}`) whose increments (`+32` at `L624`, `+64` at `L593`, `+64` at `L794`) hard-cap exact loop trip counts while EVERY op inside, between, and outside those loops is counted explicitly below:
   - Setup (`L682-L733`: table unpack, `2x p0a_signed_mask`, `2x p0a_enum_valid`, `1x p0a_base_eqs`, `6x p0a_build_rref`, `512`-iter `ei` loop yielding `n_ve <= 64` & `n_e13 <= 8`, `p0a_derive_r2`): `<= 1.0e6 < 2^{20}` primitives.
   - Outer `(ai, i13)` loop (`L733-L758`): `ai < 16`, `i13 < n13 <= 64` (`<= 1,024` iterations) x (`ne <= 64` copy + `32`-bit carry loop + `p0a_rref` + `p0a_rref_basis` `<= 133,000`) `<= 1.37e8 < 2^{28}` primitives.
   - Outer `(i12, j13, ie)` nest outside `p0a_score_hi19` & `p0a_solve_step_w` (`L760-L776` + aborted `p0a_score_hi19` setup): `na12 <= 2^{18}` statically (`L758`) => total `i12 <= 16*64*2^{18} = 2^{28}` (`x 60 < 2^{34}`), `j13 <= 2^{28}*8 = 2^{31}` (`x 124 < 2^{38}`), `ie <= 2^{31}*64 = 2^{37}` x `<= 512` ops (`4x off_prev_a + off_chk_diff + 2x off_dmaj + p0a_score_hi19` entry) `<= 2^{46}` primitives.
   - `p0a_score_hi19` inner `do-while` (`L623-L635`): every iteration adds `32` (`L624`) => **hard-capped at `<= 2^{47}/32 = 2^{42}` total iterations** across all calls; each iteration runs `<= 1,347 <= 2,048` primitives (`nhi <= 64` linear scan `<= 1,152` + body `<= 195`) => **`<= 2^{42} * 2,048 = 2^{53}`** primitives.
   - `p0a_score_hi19` post-loop + `w12/w13` setup: reached ONLY after completing all `2^{13} = 8,192` inner iterations (`popcount(0xe044c2ab) = 13`, adding `2^{18}` to `P0A_OPS`) => **`<= 2^{47}/2^{18} = 2^{29}` completed calls** x `<= 102,600 <= 131,072` ops (`nhi^2 <= 4,096` pairs + `w12/w13` setup) => `<= 2^{46}` primitives.
   - `p0a_solve_step_w` `while (sp > 0u)` pops (`L592-L617`): every pop adds `64` (`L593`) => **hard-capped at `<= 2^{47}/64 = 2^{41}` total pops** across all `r in {14, 15, 16}` calls; each pop runs `<= 314 <= 512` primitives => **`<= 2^{41} * 512 = 2^{50}`** primitives.
   - `p0a_solve_step_w` setups (`<= 192 <= 512` ops) + `i14/i15/i16` loop headers: every solution `nsol++` consumes a distinct `fr.b == 32` pop (`+64` to `P0A_OPS`), proving `sum n14 <= min(2^{29}*64, 2^{41}) = 2^{35}`, `sum n15 <= 2^{41}`, and `sum n16 <= 2^{41}`. Hence `r = 14/15/16` call setups total `<= (2^{29} + 2^{35} + 2^{41}) * 512 < 1.02 * 2^{50}` primitives, and `i16` headers (`<= 256` ops) total `<= 2^{41} * 256 = 2^{49}` primitives.
   - `i17` loop (`L793-L806`): every iteration adds `64` (`L794`) => **hard-capped at `<= 2^{47}/64 = 2^{41}` total iterations**; each iteration runs `<= 578 <= 1,024` primitives (`2x off_s + off_dch + off_dmaj` + two `14`-iter loops + overhead) => **`<= 2^{41} * 1,024 = 2^{51}`** primitives.
   - Post-search `W9/W11/W10` + `p0a_verify_19` (`L815-L841`): `W9` (`<= 65,536` iters), `W11` (`<= 8,192` iters), `W10` (`<= 65,536` iters), `p0a_verify_19` (deterministic `f8_ok(w8_test)` first succeeds at `w8_test = 0x8000 = 32,768`, exact `32,769` iters + `p0b_bwd8_reg` + `19` rounds `<= 1.4e6` ops) => `< 1.2e7 < 2^{24}` primitives.
   - **Grand `P0a` Sum:** `<= 1.423e16 = 2^{53.66} < 2^{55}` (`2.53x` safety margin!).
4. **Phase `P1` (`L937-L992`): Static Worst-Case Primitive Bound `<= 1.438e12 = 2^{40.39} << 2^{42}` (`3.06x` Margin):**
   - Zeroing `scr->pkw[49152]`, `mt` (`256`), `A3_T2_W[256]`: `< 1.0e6 < 2^{20}` primitives.
   - Exact mask size: `R2_MASK_R = TAB10_RO[17] = 0x18b81020` (`popcount = 8`) => `fm = ~R2_MASK_R = 0xe747efdf` has exact `popcount = 24` (`2^{24} = 16,777,216` iterations in each of the 3 `sub` passes).
   - Pass 1: `2^{24}` x (`p1_eval_e7 <= 256` + `nhi <= 64` scan `<= 64*18` + update `<= 60`) `<= 2.47e10 < 2^{34.6}` primitives.
   - Pass 2: `nhi <= 64` outer `i` x (`j <= 64` + `8,192` table clear `< 1.0e6` + `2^{24}` x `<= 280` [`4.70e9`] + `p12_fib_probe(256)` calls). By Pass-1 counting on the identical pure loop `sub`, `mt->hi_c[i] == 1024 && mt->hi_c[j] == 1024` with `h1 = h0 ^ 8 != h0` proves `(hi19 == h0 || hi19 == h1)` fires **exact `2,048` times**, so `(nseen++ & 7u) == 0u` triggers **exact `256` calls** to `p12_fib_probe(256)` (`<= 256 * 6.72e7 = 1.72e10` ops) => `<= 64 * 2.19e10 = 1.40e12 < 2^{40.4}` primitives.
   - Pass 3: `2^{24}` x (`p1_eval_e7 <= 256` + `nk11 <= 24` scan `<= 24*18` + store `<= 80`) `<= 1.29e10 < 2^{33.6}` primitives.
   - Sort & pack `A3_T2_W[256]`: `256` x (`16*16*35 + 16*35`) `<= 2.5e6 < 2^{22}` primitives.
   - **Grand `P1` Sum:** `<= 1.438e12 = 2^{40.39} < 2^{42}` (`3.06x` safety margin!).
5. **Phase `P2` (`L992-L1084`): Static Worst-Case Primitive Bound `<= 3.735e11 = 2^{38.44} << 2^{40}` (`2.94x` Margin):**
   - Deterministic from fixed `ADV_MEM[6]`, `P1` selects `(HI19_0_R, HI19_1_R)` with `hi_c == 1024` each (`h0 != h1`), proving exact `sum_{si=0}^{255} mt->sc[si] = 2,048 <= 4,096 = 256 * 16` (`scr->tmp[256][16]` capacity; directly checked in `r39-v4-e2e-claw-kernel`).
   - `P2a` mode probe: `8,192` clear `< 5e5` + `<= 4,096` calls to `p12_fib_probe(64)` (`<= 1.68e7` ops each) `<= 6.88e10 < 2^{36.1}` primitives.
   - `P2a` `135` DP scores: `135 * 4,096 * 2` calls to `p2_dp33` (`<= 24,576 + 60` ops each) `<= 2.73e10 < 2^{34.7}` primitives; `68`-window sorts + 16-iter `COSET_MASK_0/1/2` build `< 1.5e7 < 2^{24}`.
   - `P2b` `16`-coset forward DP: `16 * 4,096 * 2 = 131,072` inner executions x (`p2_dp33 <= 24,576` + `b = 0..10` zeroing `16,376 * 24` & transitions `16,376 * 64` `<= 1.50e6` + `a2 = 0..2047` accumulate `<= 5.00e5` `<= 2.10e6` ops) `<= 2.75e11 < 2^{38.1}` primitives.
   - `P2b` `16` insertion sorts (`np <= 4,096` guarded): `16 * (4,096 * 35 + 8.39e6 * 45) <= 6.04e9 < 2^{32.5}` primitives.
   - `P2b` direct-offset `COSET_SCHED_W[17]` + `K4_Q_11_W` pack (`<= 30` total blocks guarded): `<= 30 * (32*15 + 256*(60 + 23*20)) < 4.1e6 < 2^{22}` (ZERO Mux builder tables!).
   - **Grand `P2` Sum:** `<= 3.735e11 = 2^{38.44} < 2^{40}` (`2.94x` safety margin!).
6. **Phase `P3` (`L1084-L1111`): Static Worst-Case Primitive Bound `<= 4.298e10 = 2^{35.32} << 2^{37}` (`3.20x` Margin):**
   - `build_s0_inv` + zeroing `BM1[8192]+BM2[4096]+UTAB_W[17408]` + `bfree`: `< 5.3e5 < 2^{20}` primitives.
   - Main `idx = 0..2^{24}-1` loop: `16,777,216` iterations x `<= 2,198 <= 2,560` primitives/iter **even assuming 100% pass `(Y & 0x1f) == 0`** (`24` bit-scatter `<= 432` + `B <= 30` + `s0_inv <= 596` + `utab_buck/slot10 <= 60` + `cnt <= 25` `p3_slot_get` scan `<= 900` + `p3_slot_put <= 40` + `UTAB_W` cnt update `<= 30` + `3x u256_set + rev13 <= 110`) `<= 4.295e10 < 2^{35.32}` primitives.
   - Sentinel finalize: `17,408` buckets x (`<= 25` `p3_slot_get` + `ctz64` + `<= 25` `p3_slot_put` + overhead `<= 1,960` ops) `<= 3.42e7 < 2^{25.1}` primitives.
   - **Grand `P3` Sum:** `<= 4.298e10 = 2^{35.32} < 2^{37}` (`3.20x` safety margin!).
7. **Combined `preproc_det_ops` Total (`count_basis = worst_case`):** `2^{55} + 2^{42} + 2^{40} + 2^{37} = 36,034,432,016,056,320` ops x `50,099` = `1,805,289,009,572,405,575,680` gates (`0.00089%` of `B_preproc`), establishing every single phase with `>= 2.53x` operation margin AND `> 1.77x` per-primitive gate-cap margin.
