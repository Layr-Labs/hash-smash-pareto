# 39-Step SHA-256 Ordinary Collision via Exact-Tail 36-Carrier Double-Claw v5.1 (time_log2 = 86.317779415990, memory_log2_bytes = 20)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (sha256-r39-prefix-v1: FIPS 180-4 39-step prefix, Standard IV, full padding, 256-bit digest) under **collision-gates-v3 / hashsmash-gate-tm-v3** (credited derivative of `ef0e26f8-c821-488c-9326-8eaf0b223028` (dariolina, `86.364073748940`) and of `04032871-a42c-4cac-b946-b920e9bb4140` (Jbenisek, `86.475593079514`), both credited derivatives of `466b7295-d73d-4256-96bd-3e348bacdb01` (Jbenisek, `86.484827878175`); it keeps `ef0e26f8`'s incorporation of the exact rational tail framework of Devon Jonte (`devonjonte/bench-hashes#4`, `devonjonte/bench-hashes:data @ 24019ad72`, Dec 2026) generalized from single carrier $K_P$ (`C00`) to all **36 pairwise bit-disjoint carriers** (`C00..C35`, `630/630` disjoint, zero Monte Carlo, zero Student-t) together with exact 3-tier `ALL8` sub-tier resolution (`OLD3` `1/256`, `NEW6a` `8,913,152/2^32`, `NEW6b` `1/512`) and a single-scalar distribution-free Maurer–Pontil bound on exact-tail-weighted window yield $Z_w$; it takes from `04032871` the Double-Claw v5.1 engine with its per-window gate cuts (`S8` 1-hot `u8` extract + `u8` `f10/f8` + 2s-comp `SRY_K11`, `S5a` CSE/shift-OR/`u8` cat4, `S2F4` bit3 collapse, & `S9`/`S0b` `u8 eq` loops); and it lowers the offline P0b certification caps to `9*2^78` draws / `9*2^74` passes and reprices the yield bound from a 32,768-window audit of the combined engine, and prices `ctz16` at the 32-bit `ctz` cap) achieving **time_log2 = 86.317779415990** within **<= 1 MiB (1,048,576 B) total memory**. (baseline_improved = "sha256-r39-nominal-v2" is a schema-required nominal-reference-only identifier; deltas vs 128 in Tables 1.2 & 7.1 are strictly reference distance from 2^{128}.)

**Provenance of this filing.** The exact closed-form 36-carrier tail, the exact 3-tier `ALL8` split and the single-scalar Maurer-Pontil bound on $Z_w$ are the work of dariolina (`ef0e26f8`), building on Devon Jonte's exact rational solution (`devonjonte/bench-hashes#4`) and on Porechna et al. (`arXiv:2611.38903`); the Double-Claw v5.1 engine, its gate ledger and its per-window gate cuts are the work of Jbenisek (`04032871` and its ancestor `466b7295`), building on `8a8dcba6` (0xplemonade) and on Mendel, Nad, Schlaeffer (ASIACRYPT 2013). Their text is kept as written, numbers recomputed where the combination changes them, their runs attributed to them. This filing makes four changes, each a separate row of the Section 1 waterfall: (A) it combines `04032871`'s gate cuts with `ef0e26f8`'s exact tail; (C) it lowers the offline P0b certification caps to `9*2^78` draws / `9*2^74` passes / `9*2^75+2` hashes (failure bound `<= 7.30e-4 <= eps_prep`, Section 6.4), recomputing every dependent ledger term; (B) it reprices the yield bound from its own 32,768-window audit (Appendix A.5, `Z_LB = 312.15` vs `ef0e26f8`'s `307.78`); and (D) it prices every online `ctz16` call at `ctz[32] = 137` where both parents use `ctz[16] = 58`, because `ctz16` (source L57) is `(u16)__builtin_ctz((u32)x)` (a cost increase). A, C and B are reported at the parents' 16-bit `ctz` pricing; `time_log2 = 86.317779415990` includes D.

**Zero Online Addressed Memory + 5-Lever Combinational Optimization (-23.88% / -0.3465 bits vs v5.0):** Under collision-gates-v3, ab = 15 RAM accesses cost 25.17M (read[256])–100.82M (store[64]) gates. Double-Claw **v5.1** eliminates ALL dynamic online tables (BM1/BM2/UTAB_W/COSET_SCHED_W/A3_T2_W, Phase P3), using a pure combinational + fixed-register online engine (P4) with **ZERO pointers (*, ->), ZERO array indexing ([...]), ZERO variable shifts, and ZERO online addressed-memory ops**:
- **k = 8 Paar+LNS Stage-1.5 Filter (s15_filter_256, 2,434g / 256 = 9.51g/cand):** Optimal msk = 0x57d (1,692 xor256 + 487 and256 + 255 or256, -24.7% vs k=7) cuts surviving (Y, u4) by 50.0% (2.35M -> 1.18M, 0 / 524,288 FN).
- **Inlined Split-Phase 299g / 442g Local Oracle (ru4_scalar_11chk_v51):** Phase 1 (236 xor1 + 43 and1 + 20 or1 = 299g, inlined inside drain_limb_64, zero call/ret) checks all 11 D_{B8,b5} constraints (0 FN / 524,288, 0 FP); Phase 2 (+143 Paar XORs + unpack) runs only on hits; CNT_S15_LANE eliminated algebraically (<= CAP_S15_U4 + 1).
- **4-Block Lockstep Stage-2 (s2_prefix_4blk, eval_stage2_*_4blk):** Shares every scalar branch/join/call once across CUR_B0..B3 with DRAIN_4S_BLK_RAW(0..2) eliminating no-op masks.
- **Unrolled u32 push_s1_all8 + 0-Gate Shift-Register CV_SLOT_0..7 + pick16_b (45g) + Algebraic Stage-3 + store_u256_be:** Hoisted pat_blk/pat_h, precomputed c01/ca1/c45, algebraic CNT_A0/BATCH_CNT, 9-word load_cv_slot, quarter-limb ctz16/pick16_b, pure-scalar kp -> 8/16 a3, endian-independent store_u256_be (L2453-L2461).

### 1.1 Claimed Resource Summary (collision-gates-v3)

- **time_log2:** **86.317779415990** (absolute_gate_work_bound = 5696784488174952703749679129274, D = 59,073, N = 67,133, G_WIN = 74,799,761,907,615,814,849, B_win = 74,524,937,951, H_win = 49,986, 0 online addressed-memory ops).
- **memory_log2_bytes:** **20** (1,028,547 B <= 1,048,576 B, 20,029 B headroom incl. ALL ELF alloc sections .text/.rodata/.data/.bss/.eh_frame/.comment/.note.gnu.property = 1,025,403 B + worst-case call-chain stack incl. 32B dynamic alignment 2,888 B + caller out_m0/m1 256 B; gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized, nm -u: independent_uniform_random256 only; Section 4.1).
- **preprocessing_log2:** **80.776562800265** (80.776562800265, B_preproc = 122,336,873,260,310,707,781,649,690,790 = 2.147% of B_total):
  - **Offline Deterministic Non-Memory + Addressed-Memory:** DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872 (P0a < 2^{44}, P1 < 2^{42}, P2 < 2^{40}, Startup+Epilogue << 2^{20}, Appendix G.DET) billed in full to BOTH preproc_det_nonmem_ops (signed_divide[64] = 50,099) AND preproc_det_mem_ops (addressed_memory_caps.store[64, ab=15] = 100,821,131, full 1 MiB domain)., plus `DET_COUNT x 288` in `preproc_wasm_ctrl_call_ret` (G.BR) covering all offline calls, returns, and narrow PC muxes.
  - **Pure-SSA Register-Only P0b (phase_P0b_certify):** 0 pointers/arrays in loop; coupled worst case over <= 9*2^{78} draws + <= 9*2^{74} passes (288*9*2^{74} cbranch256, 640*9*2^{74} add32, 9*2^{75}+2 H39, 9*2^{78} rand256), plus `(1 + 9*2^{78} + 3*9*2^{74}) x 288` in `preproc_wasm_ctrl_call_ret` (G.BR) covering entry and NOINLINE P0b calls/returns. Plus offline shared-callee output-pointer muxes (`(9*2^{75}+2)*1,542 + 9*2^{78}*2,313 = 6,815,848,213,123,553,372,670,004,236` gates in `wasm_sret_outptr_mux`, G.STK).
  - **Exhibited Freestanding Advice & Filter-Synthesis Discovery (p0_discover_advice_bounded.c, Appendix G.ADV):** Standalone integer-only C discovery (nm -u EMPTY, .o + stack = 988,410 + 2,640 = 991,050 B << 1 MiB, DISC_MEM = 952,768 B, ab = 15, zero LIFO stacks) executing **Stage D4** (disc_s15_filter_bounded: exhaustive 3 MAJ pivots x 1,981 k=4..11 subsets + 1,200-seed Paar CSE + zero-hint 15k-iter LNS on Paar basins <= pbx+2 -> exact piv=0, msk=0x57d, XOR=1,692, AND=487, OR=255, TOT=2,434 + ru4 P1=299, live-verified in 66,790,680,048 = 2^{35.96} steps, 65.8x below 2^{42}) AND **Stages D3/D1/D2** (zero-hint W11 cube + ternary {0,+1,-1} Table-10 + 8-word L2 -> 44/44 ADV_MEM) under global CAP_DISC_STEPS = 2^{42}, priced in preproc_advice_disc_nonmem ((2^{42}+1)*1024 * 50,099) + preproc_advice_disc_mem ((2^{42}+1)*256 * 100,821,131) = 113,740,127,838,425,486,677,760 (2^{76.59}) gates, plus `((2^{42}+1)*1,024) x 288` in `preproc_wasm_ctrl_call_ret` (G.BR).
- **success_probability:** **>= 0.39** (unconditional 1-per-CV Theorem 4 over fresh coins, under H1/H2/H4/H6: Pr_coins >= 0.390753 > 0.39, and >= 0.390038 > 0.39 (Lambda_target = 0.4960) with eps_prep = 0.001).
- **nonuniform_advice_log2_bytes:** **9** (176 B active payload in 192 B-aligned ADV_MEM[6] <= 512 B, SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f: 144 B MNS13 Table-10 + 32 B L2 seed; core/K4 built live in P0a/P1/P2).

### 1.2 Per-Lever Bit-Gain Attribution Waterfall Under collision-gates-v3 (128 Nominal Ref -> 86.317779)

|Architectural Stage / Stacked Lever (All Priced Under collision-gates-v3)|time_log2|Incremental Delta|Delta vs Nominal 128 Ref|
|-|-:|-:|-:|
|Nominal Reference sha256-r39-nominal-v2 (nominal-reference-only, non-qualified 128-bit reference)|128.000000|—|0.000000|
|Table-Based v4.1 Double-Claw repriced under collision-gates-v3 (16.1M read[256, ab=15]/win)|101.66|-26.34|-26.34|
|+ Zero-Table Stage-1.5 (k=7 3,232-gate Paar Filter + 556-gate Exact Local Oracle, 0 BM1/BM2/UTAB_W)|88.95|-12.71|-39.05|
|+ Fixed-Global 3-Coset × 4-Block Stage-2 (CUR_B0..B3) + Zero-Table Algebraic Stage-3 + 16-Carrier SMC (v5.0)|87.100846|-1.85|-40.899154|
|+ v5.1 G.BR/Lam0.496/OutMux + LNS-1692, G.STK.3 (`push=1`), S1 TSC6/6g, 3-Coset & `S3_KP` Hoist, 2xS2 Inline & `PUSH_U16` (`466b729`)|86.484828|-0.616018|-41.515172|
|+ Exact 36-Carrier Closed-Form Rational Tail (`devonjonte/bench-hashes#4`), 3-Tier `NEW6a/b` Split & 1-Var MP `Z_w` (Zero Student-t) (`ef0e26f8`)|86.364074|-0.120754|-41.635926|
|+ Per-window gate cuts of `04032871` (`B_win_41` 74,028,286,267 -> 73,535,033,420)|86.354867|-0.009206|-41.645133|
|+ P0b certification caps `9*2^78` draws / `9*2^74` passes / `9*2^75+2` hashes (`p_P0b,fail <= 7.30e-4 <= eps_prep = 0.001`)|86.331189|-0.023678|-41.668811|
|+ 32,768-window yield audit of the combined engine (`Z_LB` 307.78 -> 312.15, Appendix A.5)|86.311285|-0.019904|-41.688715|
|**+ `ctz16` priced at `ctz[32] = 137` instead of the parents' `ctz[16] = 58` (`B_win_41` -> 73,877,114,796; cost increase)**|**86.317779**|**+0.006495**|**-41.682221**|

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target function SHA256_39(M) applies Merkle–Damgård with Standard FIPS 180-4 IV and SHA-256 padding (M || 0x80 || 0x00^k || uint64_be(8*|M|)) using the 39-step compression function compress39(CV, B) (r = 0..38, standard K[0..38], Davies–Meyer feed-forward), parsing every 64-byte message block into 16 big-endian 32-bit words (FIPS 180-4 §3.2).

### 2.1 Algorithmic Probability Space, Fresh Coins, Big-Endian Byte Serialization & Exact Padding Proof

Our attack constructs two **distinct 128-byte (2-block) byte strings** out_m0[0..127] (M_A = B_0 || M_1) and out_m1[0..127] (M_B = B_0 || M_1') sharing an identical fresh random first block B_0 (512 bits from two independent_uniform_random256 calls) with logical 32-bit words M_1'[j] = M_1[j] + DELTA16[j] (mod 2^32) (DELTA16[8] = 0x40000000 != 0, hence out_m0 != out_m1):
1. **Exact FIPS 180-4 Big-Endian Output Serialization (L2453-L2461):** Internally, pk2(a, b) = (u64)a | ((u64)b << 32) packs logical SHA-256 words (W[2k], W[2k+1]) into native u64 limbs (OUTBUF_0..1 = B_0[0..15], OUTBUF_2..3 = M_1[0..15], OUTBUF_4..5 = B_0[0..15], OUTBUF_6..7 = M_1'[0..15]), and compress39_reg reads the exact same logical 32-bit words (u32)w, (u32)(w >> 32). On terminal FOUND, find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) invokes store_u256_be -> store_u32_be(dst, v) writing [v>>24, v>>16, v>>8, v] for every word 0..31 of out_m0 and out_m1. Thus parsing out_m0[0..127] and out_m1[0..127] as FIPS 180-4 big-endian 32-bit words recovers (B_0, M_1) and (B_0, M_1') identically on every host endianness.
2. **Block 1 (B_0):** Both 128-byte messages share identical first 64 bytes out_m0[0..63] == out_m1[0..63], producing identical chaining value CV = compress39(IV, B_0).
3. **Block 2 (M_1 vs M_1'):** Whenever compress39_reg(CV, M_1) == compress39_reg(CV, M_1'), both reach identical CV_2.
4. **Block 3 (Full FIPS 180-4 Padding):** Both 128-byte messages append identical padding block P_pad = 0x80 || 0x00^55 || 0x0000000000000400, producing identical 256-bit digests SHA256_39(out_m0) == SHA256_39(out_m1) with out_m0 != out_m1.
5. **Fresh-Coin Super-Windows & Strict 1-Per-CV Termination:** Each Super-Window win in {0, ..., G_WIN - 1} draws W_CV = 49,152 fresh independent uniform B_0 blocks and resets all 17 cap counters to 0, making all G_WIN Super-Windows strictly i.i.d. Inside test_verified_good_pair, testing the **first** verified good pair for a CV unconditionally sets CV_SLOT_k.done = 1 via set_cv_done(cv_tag); every subsequent candidate for that CV immediately short-circuits on get_cv_done(cv_tag) (handle_true_claw, DRAIN_4S_BLK_*, process_s2_stream_v51, push_s1_all8), proving unconditionally that **every CV tests <= 1 verified good pair** (N_i in {0, 1}, ZERO same-CV pair-decorrelation assumption!).

---

## 3. Algebraic Core & Self-Contained Combinational Zero-Memory Proofs

### 3.1 Dynamically Constructed Steps 4..15 Core (id=351), Exact 3-Tier ALL8 Partition & 36 Disjoint Carriers (630/630)

At startup, phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured P0A_OPS = 104,339,392, 0.012 s C) dynamically constructs the exact 14-word (56 B) Steps 4..15 core CORE_351 directly from the 176 B Table-10 + L2 seed in ADV_MEM[6] (overlaid in OFF_SCRATCH.p0a), uniquely determining:
A4 = 0xd491068f, A5 = 0x5e52d03d, A6 = 0x738fa869, A7 = 0xcaefbac9,
E8 = 0x899478a0, E9 = 0xb227eff1, E10 = 0x9e2b27ed, E11 = 0xff01b8e4,
W12 = 0xe81e9d82, W13 = 0xaa6e62c3, W14 = 0x43768778, W15 = 0x4890b65c,
G16 = 0xbca1c321, G17 = 0x71e9ba98,
which produces bit-for-bit identical Steps 14..17 states to arXiv:2611.38903 / `devonjonte/bench-hashes#4` (`A14..A17 = 0xbd4f5653, 0x269f8f4f, 0xcc8fd4cb, 0xce7b54b4`, `B14..B16 = 0xfd4b5673, 0x36998e6f, 0xc98ed4cb`, `E15..E17 = 0xd2c3ec33, 0x9776869e, 0x771adf7e`, `F15..F17 = 0xc2c3ec33, 0x9776879e, 0xf798437f`), plus valid transfer words W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640} passing full forward Steps 0..18 self-verification (p0a_verify_19), with DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0].

**Good-Pair Predicates & Exact 3-Tier `ALL8` Classification (`devonjonte/bench-hashes#4`):** A 2-block pair (CV, M_1, M_1' = M_1 + DELTA16) is a verified good pair iff: (1) W12..15 match CORE_351, W16 = G16, W17 = G17; (2) dW16 = 0xf7801000, dW17 = 0xc0000000, dW18..23 = 0; (3) A4..A7, E8..E11 match CORE_351; (4) dA17 = 0, dE18 = 0, dA18 = 0xc0000000; (5) F_8(W_8): s0(W_8 + 0x40000000) - s0(W_8) == 0x087ff000; (6) F_9(W_9): s0(W_9 + 0xf7801000) - s0(W_9) == 0x03010000; (7) F_10(W_10): s0(W_10 + 0xc0000000) - s0(W_10) == 0x087ff000; (8) F_11(W_11) in `ALL8`, where exact GF(2)-coset enumeration over all $2^{32}$ words $W_{24}$ partitions `ALL8` into **three exact Row-26 probability tiers** (with exhaustive scan of all $2^{24}$ `E_7` values confirming `ALL8` captures 100% of all `W_11` classes with `Pr[R26] >= 1/512` landing in `HI19 in {0x2f2b7, 0x2f2bf}`):
- **Tier 1 (`OLD3`, `CNT_G1 <= 192`, `2` classes):** `{0x2000be60, 0xe000be60}` -> exact `Pr[R26] = 16,777,216 / 2^{32} = 1/256 = 2^{-8.000000}` (globally optimal over all $2^{32}$ modular targets $T$!).
- **Tier 2a (`NEW6a`, observational sub-tier of `CNT_G2 <= 224`, `4` classes):** `{0x2000bde0, 0xe000bde0, 0x20013de0, 0xe0013de0}` -> exact `Pr[R26] = 8,913,152 / 2^{32} = 34,817 / 2^{24} = 2^{-8.912496}` (ratio $w_{2a} = \frac{34,817}{32,768} = 1.062530517578125$ vs `NEW6b`; accounts for 85.5% of live Tier-2 hits!).
- **Tier 2b (`NEW6b`, observational sub-tier of `CNT_G2 <= 224`, `2` classes):** `{0x20013e60, 0xe0013e60}` -> exact `Pr[R26] = 8,388,608 / 2^{32} = 1/512 = 2^{-9.000000}` (weight $1$).

**36 Formally Pairwise Bit-Disjoint Signed Carriers (`C00..C35`, `630 / 630` Disjoint):**
Every carrier enforces exact bit-level signed conditions (`=` equal, `0`/`1` both-0/both-1, `u` `(1,0)` in `(x,y)` giving `-2^b`, `n` `(0,1)` giving `+2^b`) on `(A18, E18, E19, E20, E22, E23, E24)` with `A19..A23 = "="^32`, `E21 = "="^32`, `E19 = (19:u, 5:n)` (`dE19 = 0xfff80020`), and identical modular end-state `(dE20 = -0x03010000, dE22 = -2^{30}, dA23 = dE23 = dA24 = dE24 = dA25 = dE25 = 0)` entering Row 26:
- **Factor 1 — `A18` (`3` pairwise disjoint patterns exhausting all signed expansions of `dA18 = -2^{30}`):** `A0 = (30:u)`, `A1 = (31:u, 30:n)`, `A2 = (31:n, 30:n)`.
- **Factor 2 — `(E18, E20)` (`4` pairwise disjoint patterns matching `E18[16]` and `E20[26,25,17,16]`):**
  - `Z0 = (E18_0, E20_0)`: `E18[16]=0`, `E20 = (25:u, 24:u, 16:u)` (`XOR = 0x03010000`)
  - `Z1 = (E18_0, E20_1)`: `E18[16]=0`, `E20 = (26:u, 25:n, 24:u, 16:u)` (`XOR = 0x07010000`)
  - `Z2 = (E18_1, E20_2)`: `E18[16]=1`, `E20 = (25:u, 24:u, 17:u, 16:n)` (`XOR = 0x03030000`)
  - `Z3 = (E18_1, E20_12)`: `E18[16]=1`, `E20 = (26:u, 25:n, 24:u, 17:u, 16:n)` (`XOR = 0x07030000`)
- **Factor 3 — `E22` (`3` pairwise disjoint patterns exhausting all signed expansions of `dE22 = -2^{30}`):** `E22_0 = (30:u)` (`E23[30]=0, E24[30]=1`), `E22_1 = (31:n, 30:n)` (`E23[31,30]=00, E24[31,30]=11`), `E22_2 = (31:u, 30:n)` (`E23[31,30]=00, E24[31,30]=11`).

The full Cartesian product `C00..C35 = {A0,A1,A2} x {Z0,Z1,Z2,Z3} x {E22_0,E22_1,E22_2}` contains **36** carriers — strictly containing Devon Jonte's $K_P$ (`C00 = (A0, Z0, E22_0)`) and all 16 carriers `C00..C15` of `466b729` — with every distinct pair differing in at least one fixed-bit or XOR-difference coordinate (`630 / 630` formally pairwise bit-disjoint, verified in `r39-v51-36carrier-exact-tail`).

### 3.2 Theorem 1 (F_9 Zero-Borrow Surface, s1_v5_8blk & Optimal k = 8 Combinational Stage-1.5 Filter)

1. **Exact 100% F_9 Zero-Borrow Surface & D_{B8,b5}:** projA_21a_8b(a) (11 variable bits {3..8, 13..17}, fixed bits 0x7ffc0e07) and projB_21a_8b(b) (24 free bits 0xf77be9f9, linear constraints b1 = b29, b2 = ~b19, b10 = ~b31) guarantee F_9(W_9) identically (100%) for every W_9 = projA_21a_8b(a) - projB_21a_8b(b). Let D_{B8,b5} denote the set of |D_{B8,b5}| = 524,288 valid u = s0^{-1}(B_8) with B_8 in im(projB_21a_8b) and (s0(u) - u) & 0x1f == 0.
2. **Exact Bit-Sliced k = 8 Paar+LNS Stage-1.5 Filter (s15_filter_256, 2,434 Gates, 0 Addressed Memory!):** For any 25-bit candidate Y = (X_val - f0) >> 5 and any u4 = (br26, u[26], u[28], u[5]) in 0..15, the exact local inversion maps (Y, u4) to a candidate pair (c0, c1) (u[24] in {0, 1}) whose B_8 = s0(u) must satisfy the **11 linear parity constraints of projB_21a_8b**. **Stage D4 (disc_s15_filter_bounded) of p0_discover_advice_bounded.c (Appendix G.ADV)** exhaustively sweeps all 3 MAJ pivots x 1,981 C(11, k) subsets (k = 4..11), 1,200 Paar seeds, and zero-hint 15,000-iter LNS across Paar basins <= pbx+2 (+ 64-seed ru4 synthesis), live-terminating in 66,790,680,048 steps (2^{35.96}, 65.8x below 2^{42}) and outputting the exact winner **piv = 0 (y ^ ((y ^ u) & (y ^ c))), k = 8 subset msk = 0x57d** ([0,2,3,4,5,6,8,10]), **2,434 gates (1,692 xor256 + 487 and256 + 255 or256)** computing S15_M0..15 and S15_ANY across **256 Stage-1 hits in parallel** (9.51 gates/cand; plus 24-borrow bit-0 subtractor = 1,717 xor256 + 488 and256 + 279 or256), and **ru4_scalar_11chk_v51 Phase 1 = 299 gates exact**!
   - **Exactness (0 False Negatives):** Every true u in D_{B8,b5} satisfies ALL 11 checks, hence satisfies the 8 subset checks identically (100.00% recall, 0 / 524,288 misses!).
   - **Selectivity (98.45% Rejection):** For uniform non-matching Y, each u4 passes with probability ~2^{-8}, yielding ~16 * 2^{-8} = 0.0625 surviving (Y, u4) pairs per candidate (plus true D_{B8,b5} rate -> 0.124 total, matching observed 1,176,254 CNT_S15_U4 across 9,436,242 (hit, coset) checks — **exact -50.0% reduction vs v5.0!**).
3. **Split-Phase 299g / 442g Local Zero-Carry Oracle (ru4_scalar_11chk_v51, INLINED!):** On each surviving (Y, u4) (<= 1,190,001/win), the inlined Phase 1 of ru4_scalar_11chk_v51 executes ONLY **299 1-bit gates (236 xor1 + 43 and1 + 20 or1)** to evaluate all 11 exact constraints on (c0, c1) (0 FN / 524,288, 0 FP / 4,096, verified in r39-v51-e2e-claw-kernel!). Only when o1(res.ok0, res.ok1) == 1 (<= 150,501 true D_{B8,b5} hits/win) does Phase 2 execute +143 Paar xor1s to reconstruct (res.c0, res.c1) and unpack a0_idx/cv_sl/cv_tag!
4. **0-Gate Fixed-Shift Equivalence of u256_shl1_in (Conservatively Billed 4 x int1.or):** In push_s1_all8, each Stage-1 hit pushes 40 scalar 1-bit values into the 40 fixed-address 256-bit shift-register globals (BP_XV_0..24, BP_A0_0..10, BP_CV_0..2, BP_VAL) via u256_shl1_in(v, bit):
   r.w3 = (v.w3 << 1) | (v.w2 >> 63); r.w2 = (v.w2 << 1) | (v.w1 >> 63); r.w1 = (v.w1 << 1) | (v.w0 >> 63); r.w0 = (v.w0 << 1) | (u64)bit;
   Because v.w_j << 1 clears bit 0 identically (bit 0 == 0) and v.w_{j-1} >> 63 (or (u64)bit) is non-zero **only** in bit 0, in hardware u256_shl1_in is **pure 0-gate fixed wire re-indexing** (caps-v7 fixed_shift = 0). Conservatively billing **4 x int1.or (4g) per u256_shl1_in** (160 x int1.or per S2_a0_push) still prices the 4 | tokens explicitly, and Section 7.1 reports sensitivity at 64g (+0.14 bits) and 256g (+0.51 bits).

### 3.3 Theorem 2 (4-Block Lockstep Stage-2, u16 pick16_b (45g) & Zero-Table Algebraic Stage-3)

1. **3-Coset × 4-Block Lockstep Stage-2 (s2_prefix_4blk + eval_stage2_*_4blk):** Offline phase_P1_P2_build_k4 dynamically constructs (HI19_0_R, HI19_1_R) = (0x2f2bf, 0x2f2b7), top 3 F_0 cosets (0x008d17b4, 0x008d1814, 0x008d17f4), and 12 aligned 256-lane K4_Q_11 blocks (K4_C2_B3_VMASK popcount 182), copied unconditionally per coset into CUR_B0..B3. Because all 4 blocks share identical claw scalars (cw2, cn2, cat4, r0_0, r0_1, dl_0, dl_1), v5.1 evaluates all 4 blocks in lockstep inside s2_prefix_4blk and eval_stage2_*_4blk, cutting Stage-2 scalar branches, joins, and call overhead by 4x, while DRAIN_4S_BLK_RAW(0..2) skips no-op u256_ones() masks on Blocks 0..2.
2. **Hardware-Exact u16 Quarter-Limb pick16_b (45g, 0 Variable Shifts!):** process_s2_stream_v51 splits each non-zero 64-bit hit limb into four 16-bit quarter-limbs (hq = (u16)((hm >> SH) & 0xffff)), extracts hit positions via ctz16 (priced here at `ctz[32]` = 137g; vs ctz64 312g), and extracts the 22 block bits (a2b[0..10], D[1..11]) via branch-free pick16_b(w16, l4) (1x select8 + 7x select1 = 24 + 21 = 45g vs pick64_b 189g, **ZERO variable shifts, ZERO conditional branches!**), verified 16/16 in r39-v51-e2e-claw-kernel.
3. **Zero-Table Algebraic Stage-3 (kp -> 8/16 a3):** Expresses W_11's 13 free bits directly as affine/carry functions of kp's fixed low bits and 3/4 free loop bits to generate the exact set of 8 (b1 == 0) or 16 (b1 == 1) ALL8 a_3 values in scalar registers (no A3_T2_W table!), verified **2,048 / 2,048 exact set equality** in r39-v51-gate-ledger-and-ram.

---

## 4. Complete Freestanding Architecture, <= 1 MiB Memory Audit & Verbatim C Engine (P0..P4)

### 4.1 Exact Static Memory Map (1,028,547 B <= 1,048,576 B = 2^{20} B, 20,029 B = 19.56 KiB Headroom!)

The verbatim freestanding C source in Section 4.2 (2,483 lines, 209,208 B, SHA-256 f706660865f1977f3c80a683c73df24d0f046dac72ca7939a5299363328a7f55 (identical to `04032871`'s `2ab08391...` except three constant definitions: `G_WIN_256.v[0..1]` from `0x7c3c18f4ab16cf14ULL,4ULL` to `0x0e0e23261b3c54c1ULL,4ULL`, `P0B_LIM_T` from `1ULL << 18` to `9ULL << 14` in limb 1 (`2^82` -> `9*2^78` draws) and `P0B_LIM_H` from `1ULL << 15` to `9ULL << 11` in limb 1 (`2^79` -> `9*2^75` hashes); the compiler, warning, `nm -u`, section-size, stack and `objdump` facts in this proof are those reported by `04032871` for its gcc-13 build of its source; G.STK states what was re-derived for this source)); `04032871` reports that its source compiles with **ZERO edits and ZERO warnings** under gcc (Ubuntu 13.4.0-10ubuntu1.1) 13.4.0 using -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized (nm -u: **independent_uniform_random256 ONLY!**). Static syntax audit confirms **ZERO [, ZERO ], ZERO ->, ZERO * pointer dereferences, ZERO non-constant shifts, and ZERO floating-point ops** across ALL of phase_P0b_certify (L827..L860) and ALL of online P4 (L1042..L2452)!

|Memory Region / ELF Section|Size (Bytes)|Size (KiB)|Purpose / Audit Note|
|-|-:|-:|-|
|OFF_SCRATCH (union { p0a_scratch_t; p12_scratch_t; })|628,976|614.23|.bss offline-only scratch (_Static_assert(sizeof <= 2^{15} * 32 B)); NEVER read or written in P0b or P4!|
|Named fixed-global online state (.bss excl. OFF_SCRATCH)|33,964|33.17|K4_C0..C2 (8,480 B) + CUR_B0..B3 (2,848 B) + BP_*/S15_* + 4-block S2P_*/S2M_*/S2_H*/S2D_* + shift-reg CV_SLOT_0..7/CV_B0_0..7/OUTBUF_0..7 + S1_OUT_0..7/NLANE_BIT_0..7/P0B_H_OUT (total .bss = 662,940 B)|
|.data (ADV_MEM[6])|192|0.19|176 B active Table-10 + L2 seed payload (+ 16 B 32B alignment, <= 512 B, nonuniform_advice_log2_bytes = 9)|
|.text + .rodata + .rodata.cst32|360,598|352.15|.text = 360,182 B (< 2^{19}, 19-bit PC, void fixed-global compress39_cv/ver_reg + unrolled s15_filter_256 + drain_limb_64)|
|.comment + .note.gnu.property + .eh_frame|1,673|1.63|.comment = 41 B + .note.gnu.property = 32 B + .eh_frame = 1,600 B -> **ELF total = 1,025,403 B**|
|Online/Offline Stack (Call-Graph Peak)|2,888|2.82|find_sha256_r39_collision(416) + phase_P0a_find_core(1472) + p0a_enum_valid(368) + p0a_build_rref(360) + p0a_base_eqs(168) + off_S(8) + 32B/align+dyn = 2,888 B (verified over full objdump -d call graph; online chain = 624 B)|
|Caller Output Buffers (uint8_t out_m0[128], out_m1[128])|256|0.25|Explicitly billed caller-owned 2 x 128 B = 256 B output buffers receiving FIPS 180-4 big-endian (M_A = B_0\|\|M_1, M_B = B_0\|\|M_1')|
|**TOTAL PEAK ALLOCATED MEMORY (ALL ELF + STACK + OUTPUTS)**|**1,028,547**|**1004.44**|**20,029 B (19.56 KiB) SAFETY HEADROOM BELOW 2^{20} B (memory_log2_bytes = 20)!**|

### 4.2 Complete Verbatim Freestanding C Source (r39_v51_freestanding.c, 2,483 Lines; `04032871`'s Source with Three Constant Lines Changed)
```c
/* ============================================================================
* r39_v51_freestanding.c -- Zero-Addressed-Memory Double-Claw v5.1 SHA-256 R39 Engine
*   - collision-gates-v3 / hashsmash-gate-tm-v3 compliant (<= 1 MiB RAM,M_log2=20)
*   - ZERO pointer dereferences (*,->),ZERO array indexing ([...]),ZERO variable shifts in P0b & P4!
*   - EVERY write in P4 is an unconditional fixed-destination update (shift-register CV_SLOT_0..7,select1/32/64)!
*   - 2,434-gate k=8 s15_filter_256 + 299g/442g ru4_v51 + 4-block lockstep Stage-2 + u16 pick16_b!
*   - Compiles cleanly with:
*       gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c
* ============================================================================ */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;


typedef uint64_t u256_v __attribute__((vector_size(32)));
typedef union { u256_v v;struct { u64 w0,w1,w2,w3;};} u256_t;
typedef struct { u64 w;u32 pk;u32 pad;} pkw_t;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE      static __attribute__((noinline))
#define FOUND         1
#define NOT_FOUND     0
#define CAP_ABORT     3


ALWAYS_INLINE u1  not1(u1 a)            { return (u1)(a ^ 1u);}
ALWAYS_INLINE u1  x1(u1 a,u1 b)        { return (u1)((a ^ b) & 1u);}
ALWAYS_INLINE u1  a1(u1 a,u1 b)        { return (u1)((a & b) & 1u);}
ALWAYS_INLINE u1  o1(u1 a,u1 b)        { return (u1)((a | b) & 1u);}
ALWAYS_INLINE u1  eq1(u1 a,u1 b)       { return (u1)(((a ^ b) & 1u) ^ 1u);}
ALWAYS_INLINE u1  select1(u1 s,u1 a,u1 b)   { return s ? a : b;}
ALWAYS_INLINE u8  add8(u8 a,u8 b)      { return (u8)(a + b);}
ALWAYS_INLINE u8  sub8(u8 a,u8 b)      { return (u8)(a - b);}
ALWAYS_INLINE u8  and8(u8 a,u8 b)      { return (u8)(a & b);}
ALWAYS_INLINE u8  xor8(u8 a,u8 b)      { return (u8)(a ^ b);} ALWAYS_INLINE u8 or8(u8 a,u8 b) { return (u8)(a | b);}
ALWAYS_INLINE u16 add16(u16 a,u16 b)   { return (u16)(a + b);}
ALWAYS_INLINE u16 sub16(u16 a,u16 b)   { return (u16)(a - b);}
ALWAYS_INLINE u16 and16(u16 a,u16 b)   { return (u16)(a & b);} ALWAYS_INLINE u16 or16(u16 a,u16 b) { return (u16)(a | b);}
ALWAYS_INLINE u8  select8(u1 s,u8 a,u8 b)   { return s ? a : b;}
ALWAYS_INLINE u16 select16(u1 s,u16 a,u16 b) { return s ? a : b;}
ALWAYS_INLINE u32 select32(u1 s,u32 a,u32 b) { return s ? a : b;}
ALWAYS_INLINE u64 select64(u1 s,u64 a,u64 b) { return s ? a : b;}

ALWAYS_INLINE u1 pick16_b(u16 w,u1 b0,u1 b1,u1 b2,u1 b3) {
u8 x8=select8(b3,(u8)(w>>8u),(u8)w);
/* hoisted b0..b2 */
u1 q0=select1(b2,(u1)((x8>>4u)&1u),(u1)((x8>>0u)&1u));
u1 q1=select1(b2,(u1)((x8>>5u)&1u),(u1)((x8>>1u)&1u));
u1 q2=select1(b2,(u1)((x8>>6u)&1u),(u1)((x8>>2u)&1u));
u1 q3=select1(b2,(u1)((x8>>7u)&1u),(u1)((x8>>3u)&1u));
return select1(b1,select1(b0,q3,q2),select1(b0,q1,q0));
}
ALWAYS_INLINE u16 ctz16(u16 x)          { return (u16)__builtin_ctz((u32)x);}
ALWAYS_INLINE u32 ctz32(u32 x)          { return (u32)__builtin_ctz(x);}
ALWAYS_INLINE u64 or64(u64 a,u64 b)    { return a | b;}
ALWAYS_INLINE u64 pk2(u32 lo,u32 hi)   { return (u64)lo | ((u64)hi << 32);}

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


ALWAYS_INLINE u256_t u256_shl1_in(u256_t v, u1 bit) {
u256_t r;
r.w3=(v.w3 << 1) | (v.w2 >> 63);
r.w2=(v.w2 << 1) | (v.w1 >> 63);
r.w1=(v.w1 << 1) | (v.w0 >> 63);
r.w0=(v.w0 << 1) | (u64)bit;
return r;
}
ALWAYS_INLINE u256_t u256_shr32(u256_t v) {
return u256_mk4((v.w0>>32)|(v.w1<<32),(v.w1>>32)|(v.w2<<32),(v.w2>>32)|(v.w3<<32),v.w3>>32);
}
ALWAYS_INLINE u256_t add256(u256_t a,u64 imm) {
u64 s0=a.w0 + imm,c0=(s0 < a.w0) ? 1ULL : 0ULL;
u64 s1=a.w1 + c0,c1=(s1 < a.w1) ? 1ULL : 0ULL;
u64 s2=a.w2 + c1,c2=(s2 < a.w2) ? 1ULL : 0ULL;
u64 s3=a.w3 + c2;
return u256_mk4(s0,s1,s2,s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a,u256_t b) {
if (a.w3 != b.w3) { return (a.w3 < b.w3) ? 1u : 0u;}
if (a.w2 != b.w2) { return (a.w2 < b.w2) ? 1u : 0u;}
if (a.w1 != b.w1) { return (a.w1 < b.w1) ? 1u : 0u;}
return (a.w0 < b.w0) ? 1u : 0u;
}
ALWAYS_INLINE u1 uorder256_gt(u256_t a,u256_t b) { return uorder256_lt(b,a);}

ALWAYS_INLINE u32 rotr32(u32 x,u32 n) { return (x >> n) | (x << (32u - n));}
ALWAYS_INLINE u32 S0(u32 x) { return rotr32(x,2) ^ rotr32(x,13) ^ rotr32(x,22);}
ALWAYS_INLINE u32 S1(u32 x) { return rotr32(x,6) ^ rotr32(x,11) ^ rotr32(x,25);}
ALWAYS_INLINE u32 s0(u32 x) { return rotr32(x,7) ^ rotr32(x,18) ^ (x >> 3);}
ALWAYS_INLINE u32 s1(u32 x) { return rotr32(x,17) ^ rotr32(x,19) ^ (x >> 10);}
ALWAYS_INLINE u32 ch32(u32 x,u32 y,u32 z)  { return (x & y) ^ ((~x) & z);}
ALWAYS_INLINE u32 maj32(u32 x,u32 y,u32 z) { return (x & y) ^ (x & z) ^ (y & z);}
ALWAYS_INLINE u1 f8_ok(u32 w)  { return (u1)((s0(w + 0x40000000u) - s0(w)) == 0x087ff000u);}
ALWAYS_INLINE u1 f8_ok_p4(u32 w) {
u32 y=s0(w);
u8 b=or8(or8(and8((u8)(y>>12u),3u),and8((u8)(y>>21u),0x0cu)),and8((u8)(y>>23u),0x30u));
u1 b30=(u1)((w>>30u)&1u);
return (u1)(and8(b,select8(b30,0x3fu,0x15u)) == select8(b30,0x16u,0x01u));
}
ALWAYS_INLINE u1 f10_ok(u32 w) {
u32 y=s0(w);
u8 b=or8(or8(and8((u8)(y>>12u),3u),and8((u8)(y>>21u),0x0cu)),and8((u8)(y>>23u),0x30u));
u1 b30=(u1)((w>>30u)&1u);
return (u1)(and8(b,select8(b30,0x15u,0x3fu)) == select8(b30,0x01u,0x16u));
}
ALWAYS_INLINE int f11_tier(u32 w) {
u32 d=s0(w + 0x0601dcd4u) - s0(w);
if (d == 0x2000be60u || d == 0xe000be60u) { return 1;}
if (d == 0x2000bde0u || d == 0xe000bde0u || d == 0x20013e60u || d == 0xe0013e60u || d == 0x20013de0u || d == 0xe0013de0u) { return 2;}
return 0;
}

extern void independent_uniform_random256(u256_t *out);


u256_t ADV_MEM[6]={
{ .v={ 0x04c00000087a0ee0ULL,0x3ffc0020d6b97c05ULL,0xfcff00000ff9ff20ULL,0x2949840b088a1120ULL } },
{ .v={ 0x1006012040040020ULL,0xf8780fe005010000ULL,0xb8080100a0dfb11aULL,0xd9c368f83c3e0000ULL } },
{ .v={ 0x18b81020807d6401ULL,0x48080100a121feeaULL,0x2a3c9b0844c20000ULL,0x5f263fe680829c01ULL } },
{ .v={ 0x3bfb001900f021edULL,0x0b027fd800fd7f18ULL,0xc857a13a054017e4ULL,0x1ad6a0e05b1eaa6cULL } },
{ .v={ 0xa95fcee6dfe78f9eULL,0x03010060c083f6e1ULL,0xb227eff1899478a0ULL,0xef0198e09e2a27e9ULL } },
{ .v={ 0xa87db919bc4a3990ULL,0xca0accd224b92002ULL,0x0000000000000000ULL,0x0000000000000000ULL } }
};


static const u256_t IV_256={ .v={ 0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL } };
static const u256_t P0B_KQ0={ .v={ 0x923f82a4ab1c5ed5ULL,0x3956c25b59f111f1ULL,0xb5c0fbcfe9b5dba5ULL,0x428a2f9871374491ULL } };
static const u256_t P0B_LIM_T={ .v={ 0ULL,9ULL << 14,0ULL,0ULL } };
static const u256_t P0B_LIM_H={ .v={ 0ULL,9ULL << 11,0ULL,0ULL } };
static const u256_t G_WIN_256={ .v={ 0x0e0e23261b3c54c1ULL,4ULL,0ULL,0ULL } };

static volatile u32 CORE_A4,CORE_A5,CORE_A6,CORE_A7,CORE_E8,CORE_E9,CORE_E10,CORE_E11;
static volatile u32 CORE_W12,CORE_W13,CORE_W14,CORE_W15,CORE_G16,CORE_G17;
static volatile u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE;
static volatile u32 R2_MASK_R,R2_VAL_R,HI19_0_R,HI19_1_R,F9_TGT;
static u32 F0_0_R,F0_1_R,F0_2_R;
static u64 P0A_OPS;

static u256_t NLANE_BIT_0,NLANE_BIT_1,NLANE_BIT_2,NLANE_BIT_3;
static u256_t NLANE_BIT_4,NLANE_BIT_5,NLANE_BIT_6,NLANE_BIT_7;
static u256_t S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;


static volatile u256_t K4_C0_B0_A0,K4_C0_B0_A1,K4_C0_B0_A2,K4_C0_B0_A3,K4_C0_B0_A4,K4_C0_B0_A5,K4_C0_B0_A6,K4_C0_B0_A7,K4_C0_B0_A8,K4_C0_B0_A9,K4_C0_B0_A10;
static volatile u256_t K4_C0_B0_D1,K4_C0_B0_D2,K4_C0_B0_D3,K4_C0_B0_D4,K4_C0_B0_D5,K4_C0_B0_D6,K4_C0_B0_D7,K4_C0_B0_D8,K4_C0_B0_D9,K4_C0_B0_D10,K4_C0_B0_D11;
static volatile u256_t K4_C0_B1_A0,K4_C0_B1_A1,K4_C0_B1_A2,K4_C0_B1_A3,K4_C0_B1_A4,K4_C0_B1_A5,K4_C0_B1_A6,K4_C0_B1_A7,K4_C0_B1_A8,K4_C0_B1_A9,K4_C0_B1_A10;
static volatile u256_t K4_C0_B1_D1,K4_C0_B1_D2,K4_C0_B1_D3,K4_C0_B1_D4,K4_C0_B1_D5,K4_C0_B1_D6,K4_C0_B1_D7,K4_C0_B1_D8,K4_C0_B1_D9,K4_C0_B1_D10,K4_C0_B1_D11;
static volatile u256_t K4_C0_B2_A0,K4_C0_B2_A1,K4_C0_B2_A2,K4_C0_B2_A3,K4_C0_B2_A4,K4_C0_B2_A5,K4_C0_B2_A6,K4_C0_B2_A7,K4_C0_B2_A8,K4_C0_B2_A9,K4_C0_B2_A10;
static volatile u256_t K4_C0_B2_D1,K4_C0_B2_D2,K4_C0_B2_D3,K4_C0_B2_D4,K4_C0_B2_D5,K4_C0_B2_D6,K4_C0_B2_D7,K4_C0_B2_D8,K4_C0_B2_D9,K4_C0_B2_D10,K4_C0_B2_D11;
static volatile u256_t K4_C0_B3_A0,K4_C0_B3_A1,K4_C0_B3_A2,K4_C0_B3_A3,K4_C0_B3_A4,K4_C0_B3_A5,K4_C0_B3_A6,K4_C0_B3_A7,K4_C0_B3_A8,K4_C0_B3_A9,K4_C0_B3_A10;
static volatile u256_t K4_C0_B3_D1,K4_C0_B3_D2,K4_C0_B3_D3,K4_C0_B3_D4,K4_C0_B3_D5,K4_C0_B3_D6,K4_C0_B3_D7,K4_C0_B3_D8,K4_C0_B3_D9,K4_C0_B3_D10,K4_C0_B3_D11;
static volatile u256_t K4_C1_B0_A0,K4_C1_B0_A1,K4_C1_B0_A2,K4_C1_B0_A3,K4_C1_B0_A4,K4_C1_B0_A5,K4_C1_B0_A6,K4_C1_B0_A7,K4_C1_B0_A8,K4_C1_B0_A9,K4_C1_B0_A10;
static volatile u256_t K4_C1_B0_D1,K4_C1_B0_D2,K4_C1_B0_D3,K4_C1_B0_D4,K4_C1_B0_D5,K4_C1_B0_D6,K4_C1_B0_D7,K4_C1_B0_D8,K4_C1_B0_D9,K4_C1_B0_D10,K4_C1_B0_D11;
static volatile u256_t K4_C1_B1_A0,K4_C1_B1_A1,K4_C1_B1_A2,K4_C1_B1_A3,K4_C1_B1_A4,K4_C1_B1_A5,K4_C1_B1_A6,K4_C1_B1_A7,K4_C1_B1_A8,K4_C1_B1_A9,K4_C1_B1_A10;
static volatile u256_t K4_C1_B1_D1,K4_C1_B1_D2,K4_C1_B1_D3,K4_C1_B1_D4,K4_C1_B1_D5,K4_C1_B1_D6,K4_C1_B1_D7,K4_C1_B1_D8,K4_C1_B1_D9,K4_C1_B1_D10,K4_C1_B1_D11;
static volatile u256_t K4_C1_B2_A0,K4_C1_B2_A1,K4_C1_B2_A2,K4_C1_B2_A3,K4_C1_B2_A4,K4_C1_B2_A5,K4_C1_B2_A6,K4_C1_B2_A7,K4_C1_B2_A8,K4_C1_B2_A9,K4_C1_B2_A10;
static volatile u256_t K4_C1_B2_D1,K4_C1_B2_D2,K4_C1_B2_D3,K4_C1_B2_D4,K4_C1_B2_D5,K4_C1_B2_D6,K4_C1_B2_D7,K4_C1_B2_D8,K4_C1_B2_D9,K4_C1_B2_D10,K4_C1_B2_D11;
static volatile u256_t K4_C1_B3_A0,K4_C1_B3_A1,K4_C1_B3_A2,K4_C1_B3_A3,K4_C1_B3_A4,K4_C1_B3_A5,K4_C1_B3_A6,K4_C1_B3_A7,K4_C1_B3_A8,K4_C1_B3_A9,K4_C1_B3_A10;
static volatile u256_t K4_C1_B3_D1,K4_C1_B3_D2,K4_C1_B3_D3,K4_C1_B3_D4,K4_C1_B3_D5,K4_C1_B3_D6,K4_C1_B3_D7,K4_C1_B3_D8,K4_C1_B3_D9,K4_C1_B3_D10,K4_C1_B3_D11;
static volatile u256_t K4_C2_B0_A0,K4_C2_B0_A1,K4_C2_B0_A2,K4_C2_B0_A3,K4_C2_B0_A4,K4_C2_B0_A5,K4_C2_B0_A6,K4_C2_B0_A7,K4_C2_B0_A8,K4_C2_B0_A9,K4_C2_B0_A10;
static volatile u256_t K4_C2_B0_D1,K4_C2_B0_D2,K4_C2_B0_D3,K4_C2_B0_D4,K4_C2_B0_D5,K4_C2_B0_D6,K4_C2_B0_D7,K4_C2_B0_D8,K4_C2_B0_D9,K4_C2_B0_D10,K4_C2_B0_D11;
static volatile u256_t K4_C2_B1_A0,K4_C2_B1_A1,K4_C2_B1_A2,K4_C2_B1_A3,K4_C2_B1_A4,K4_C2_B1_A5,K4_C2_B1_A6,K4_C2_B1_A7,K4_C2_B1_A8,K4_C2_B1_A9,K4_C2_B1_A10;
static volatile u256_t K4_C2_B1_D1,K4_C2_B1_D2,K4_C2_B1_D3,K4_C2_B1_D4,K4_C2_B1_D5,K4_C2_B1_D6,K4_C2_B1_D7,K4_C2_B1_D8,K4_C2_B1_D9,K4_C2_B1_D10,K4_C2_B1_D11;
static volatile u256_t K4_C2_B2_A0,K4_C2_B2_A1,K4_C2_B2_A2,K4_C2_B2_A3,K4_C2_B2_A4,K4_C2_B2_A5,K4_C2_B2_A6,K4_C2_B2_A7,K4_C2_B2_A8,K4_C2_B2_A9,K4_C2_B2_A10;
static volatile u256_t K4_C2_B2_D1,K4_C2_B2_D2,K4_C2_B2_D3,K4_C2_B2_D4,K4_C2_B2_D5,K4_C2_B2_D6,K4_C2_B2_D7,K4_C2_B2_D8,K4_C2_B2_D9,K4_C2_B2_D10,K4_C2_B2_D11;
static volatile u256_t K4_C2_B3_A0,K4_C2_B3_A1,K4_C2_B3_A2,K4_C2_B3_A3,K4_C2_B3_A4,K4_C2_B3_A5,K4_C2_B3_A6,K4_C2_B3_A7,K4_C2_B3_A8,K4_C2_B3_A9,K4_C2_B3_A10;
static volatile u256_t K4_C2_B3_D1,K4_C2_B3_D2,K4_C2_B3_D3,K4_C2_B3_D4,K4_C2_B3_D5,K4_C2_B3_D6,K4_C2_B3_D7,K4_C2_B3_D8,K4_C2_B3_D9,K4_C2_B3_D10,K4_C2_B3_D11;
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


static u256_t BP_XV_0,BP_XV_1,BP_XV_2,BP_XV_3,BP_XV_4,BP_XV_5,BP_XV_6,BP_XV_7,BP_XV_8,BP_XV_9,BP_XV_10,BP_XV_11,BP_XV_12;
static u256_t BP_XV_13,BP_XV_14,BP_XV_15,BP_XV_16,BP_XV_17,BP_XV_18,BP_XV_19,BP_XV_20,BP_XV_21,BP_XV_22,BP_XV_23,BP_XV_24;
static volatile u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10;
static volatile u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL;
static volatile u256_t S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12;
static volatile u256_t S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;
static u256_t S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;
static u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15;



static volatile u256_v S2P_u0_0,S2P_u0_1,S2P_u0_2,S2P_u0_3;
static volatile u256_v S2P_u1_0,S2P_u1_1,S2P_u1_2,S2P_u1_3;
static volatile u256_v S2P_u2_0,S2P_u2_1,S2P_u2_2,S2P_u2_3;
static volatile u256_v S2P_u3_0,S2P_u3_1,S2P_u3_2,S2P_u3_3;
static volatile u256_v S2P_u4_0,S2P_u4_1,S2P_u4_2,S2P_u4_3;
static volatile u256_v S2P_u5_0,S2P_u5_1,S2P_u5_2,S2P_u5_3;
static volatile u256_v S2P_u6_0,S2P_u6_1,S2P_u6_2,S2P_u6_3;
static volatile u256_v S2P_u7_0,S2P_u7_1,S2P_u7_2,S2P_u7_3;
static volatile u256_v S2P_u8_0,S2P_u8_1,S2P_u8_2,S2P_u8_3;
static volatile u256_v S2P_u9_0,S2P_u9_1,S2P_u9_2,S2P_u9_3;
static volatile u256_v S2P_u10_0,S2P_u10_1,S2P_u10_2,S2P_u10_3;
static volatile u256_v S2P_z0_0,S2P_z0_1,S2P_z0_2,S2P_z0_3;
static volatile u256_v S2P_z1_0,S2P_z1_1,S2P_z1_2,S2P_z1_3;
static volatile u256_v S2P_z2_0,S2P_z2_1,S2P_z2_2,S2P_z2_3;
static volatile u256_v S2P_z3_0,S2P_z3_1,S2P_z3_2,S2P_z3_3;
static volatile u256_v S2P_z4_0,S2P_z4_1,S2P_z4_2,S2P_z4_3;
static volatile u256_v S2P_z5_0,S2P_z5_1,S2P_z5_2,S2P_z5_3;
static volatile u256_v S2P_z6_0,S2P_z6_1,S2P_z6_2,S2P_z6_3;
static volatile u256_v S2P_z7_0,S2P_z7_1,S2P_z7_2,S2P_z7_3;
static volatile u256_v S2P_z8_0,S2P_z8_1,S2P_z8_2,S2P_z8_3;
static volatile u256_v S2P_z9_0,S2P_z9_1,S2P_z9_2,S2P_z9_3;
static volatile u256_v S2P_z10_0,S2P_z10_1,S2P_z10_2,S2P_z10_3;
static volatile u256_v S2P_p_0,S2P_p_1,S2P_p_2,S2P_p_3;
static volatile u256_v S2P_q_0,S2P_q_1,S2P_q_2,S2P_q_3;
static volatile u256_v S2P_pq_0,S2P_pq_1,S2P_pq_2,S2P_pq_3,S2P_t74z8_0,S2P_t74z8_1,S2P_t74z8_2,S2P_t74z8_3,S2P_t85z9_0,S2P_t85z9_1,S2P_t85z9_2,S2P_t85z9_3,S2P_t85u19_0,S2P_t85u19_1,S2P_t85u19_2,S2P_t85u19_3,S2P_t96u20_0,S2P_t96u20_1,S2P_t96u20_2,S2P_t96u20_3,S2P_e23_0,S2P_e23_1,S2P_e23_2,S2P_e23_3,S2P_e24_0,S2P_e24_1,S2P_e24_2,S2P_e24_3,S2P_pe27_0,S2P_pe27_1,S2P_pe27_2,S2P_pe27_3,S2P_pe28_0,S2P_pe28_1,S2P_pe28_2,S2P_pe28_3,S2P_Bz11_0,S2P_Bz11_1,S2P_Bz11_2,S2P_Bz11_3,S2P_pb22_0,S2P_pb22_1,S2P_pb22_2,S2P_pb22_3,S2P_pe25_0,S2P_pe25_1,S2P_pe25_2,S2P_pe25_3,S2P_u1t85_0,S2P_u1t85_1,S2P_u1t85_2,S2P_u1t85_3,S2P_t74z8u4_0,S2P_t74z8u4_1,S2P_t74z8u4_2,S2P_t74z8u4_3;
static volatile u256_v S2P_u18_0,S2P_u18_1,S2P_u18_2,S2P_u18_3;
static volatile u256_v S2P_u19_0,S2P_u19_1,S2P_u19_2,S2P_u19_3;
static volatile u256_v S2P_u20_0,S2P_u20_1,S2P_u20_2,S2P_u20_3;
static volatile u256_v S2P_u21_0,S2P_u21_1,S2P_u21_2,S2P_u21_3;
static volatile u256_v S2P_t74_0,S2P_t74_1,S2P_t74_2,S2P_t74_3;
static volatile u256_v S2P_t85_0,S2P_t85_1,S2P_t85_2,S2P_t85_3;
static volatile u256_v S2P_t96_0,S2P_t96_1,S2P_t96_2,S2P_t96_3;
static volatile u256_v S2P_pu25_0,S2P_pu25_1,S2P_pu25_2,S2P_pu25_3;
static volatile u256_v S2P_pu15_0,S2P_pu15_1,S2P_pu15_2,S2P_pu15_3;
static volatile u256_v S2P_pu16_0,S2P_pu16_1,S2P_pu16_2,S2P_pu16_3;
static volatile u256_v S2P_pu17_0,S2P_pu17_1,S2P_pu17_2,S2P_pu17_3;
static volatile u256_v S2P_pu22_0,S2P_pu22_1,S2P_pu22_2,S2P_pu22_3;
static volatile u256_v S2P_pu23_0,S2P_pu23_1,S2P_pu23_2,S2P_pu23_3;
static volatile u256_v S2P_pu24_0,S2P_pu24_1,S2P_pu24_2,S2P_pu24_3;
static volatile u256_v S2P_pc18_0,S2P_pc18_1,S2P_pc18_2,S2P_pc18_3;
static volatile u256_v S2P_pz14_0,S2P_pz14_1,S2P_pz14_2,S2P_pz14_3;
static volatile u256_v S2P_ps022_0,S2P_ps022_1,S2P_ps022_2,S2P_ps022_3;
static volatile u256_v S2M_c18_0_0,S2M_c18_0_1,S2M_c18_0_2,S2M_c18_0_3;
static volatile u256_v S2M_z19_0_0,S2M_z19_0_1,S2M_z19_0_2,S2M_z19_0_3;
static volatile u256_v S2M_z20_0_0,S2M_z20_0_1,S2M_z20_0_2,S2M_z20_0_3;
static volatile u256_v S2M_z21_0_0,S2M_z21_0_1,S2M_z21_0_2,S2M_z21_0_3;
static volatile u256_v S2M_c22_0_0,S2M_c22_0_1,S2M_c22_0_2,S2M_c22_0_3;
static volatile u256_v S2M_u15_0_0,S2M_u15_0_1,S2M_u15_0_2,S2M_u15_0_3;
static volatile u256_v S2M_u16_0_0,S2M_u16_0_1,S2M_u16_0_2,S2M_u16_0_3;
static volatile u256_v S2M_u17_0_0,S2M_u17_0_1,S2M_u17_0_2,S2M_u17_0_3;
static volatile u256_v S2M_z14_0_0,S2M_z14_0_1,S2M_z14_0_2,S2M_z14_0_3;
static volatile u256_v S2M_p18_0,S2M_p18_1,S2M_p18_2,S2M_p18_3;
static volatile u256_v S2M_P20_0,S2M_P20_1,S2M_P20_2,S2M_P20_3;
static volatile u256_v S2M_P21_0,S2M_P21_1,S2M_P21_2,S2M_P21_3;
static volatile u256_v S2M_P22_0,S2M_P22_1,S2M_P22_2,S2M_P22_3;
static u256_t S2_H0_0,S2_H0_1,S2_H0_2,S2_H0_3;
static u256_t S2_H1_0,S2_H1_1,S2_H1_2,S2_H1_3;
static u256_t S2_H2_0,S2_H2_1,S2_H2_2,S2_H2_3;
static u256_t S2_H3_0,S2_H3_1,S2_H3_2,S2_H3_3;
static u256_t S2D_a0,S2D_a1,S2D_a2,S2D_a3,S2D_a4,S2D_a5,S2D_a6,S2D_a7,S2D_a8,S2D_a9,S2D_a10;
static u256_t S2D_d1,S2D_d2,S2D_d3,S2D_d4,S2D_d5,S2D_d6,S2D_d7,S2D_d8,S2D_d9,S2D_d10,S2D_d11;

static u256_t P0B_H_OUT;
typedef struct { u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9,cx0;u1 done;} cv_slot_t;
typedef struct { u256_t b0_lo,b0_hi;u32 cv3,cv6,cv7;} cv_b0_t;
static cv_slot_t CV_SLOT_0,CV_SLOT_1,CV_SLOT_2,CV_SLOT_3,CV_SLOT_4,CV_SLOT_5,CV_SLOT_6,CV_SLOT_7,CV_CUR;
static cv_b0_t   CV_B0_0,CV_B0_1,CV_B0_2,CV_B0_3,CV_B0_4,CV_B0_5,CV_B0_6,CV_B0_7,CV_B0_CUR;

static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;

static u8  BATCH_ACTIVE,BATCH_SLOT;
static u32 CNT_S1_SLW,CNT_FLUSH,CNT_S15_U4,CNT_S15_D19,CNT_CLAW;
static u32 CNT_S2_C02,CNT_S2_C13,CNT_S2_MID,CNT_S2_SLOW,CNT_S2_STR,CNT_S2_LIMB,CNT_S2Y;
static u32 CNT_F10_8,CNT_F10_16,CNT_F10_HIT,CNT_G1,CNT_G2;


#define W_CV_WIN          49152u
#define CAP_S1_SLW        9887u
#define CAP_FLUSH         12292u
#define CAP_S15_U4      1183135u
#define CAP_S15_D19      149384u
#define CAP_CLAW          74924u
#define CAP_S2_C02        35408u
#define CAP_S2_C13        26669u
#define CAP_S2_MID        12609u
#define CAP_S2_SLOW        1320u
#define CAP_S2_STR       260227u
#define CAP_S2_LIMB      284211u
#define CAP_S2Y          292615u
#define CAP_F10_8         17502u
#define CAP_F10_16         3665u
#define CAP_F10_HIT        3638u
#define CAP_G1              192u
#define CAP_G2              224u


#define C39_STEP(k, wv) do { \
u32 _t1=h + S1(e) + ch32(e,f,g) + (k) + (wv);\
u32 _t2=S0(a) + maj32(a,b,c);\
h=g;g=f;f=e;e=d + _t1;d=c;c=b;b=a;a=_t1 + _t2;\
} while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
(w0=s1(w14) + w9 + s0(w1) + w0)

ALWAYS_INLINE u256_t compress39_body(u256_t cvw,u256_t m07,u256_t m815) {
u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32);
u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32);
u32 w0=(u32)m07.w0,w1=(u32)(m07.w0>>32),w2=(u32)m07.w1,w3=(u32)(m07.w1>>32);
u32 w4=(u32)m07.w2,w5=(u32)(m07.w2>>32),w6=(u32)m07.w3,w7=(u32)(m07.w3>>32);
u32 w8=(u32)m815.w0,w9=(u32)(m815.w0>>32),w10=(u32)m815.w1,w11=(u32)(m815.w1>>32);
u32 w12=(u32)m815.w2,w13=(u32)(m815.w2>>32),w14=(u32)m815.w3,w15=(u32)(m815.w3>>32);
C39_STEP(0x428a2f98u,w0);C39_STEP(0x71374491u,w1);C39_STEP(0xb5c0fbcfu,w2);C39_STEP(0xe9b5dba5u,w3);
C39_STEP(0x3956c25bu,w4);C39_STEP(0x59f111f1u,w5);C39_STEP(0x923f82a4u,w6);C39_STEP(0xab1c5ed5u,w7);
C39_STEP(0xd807aa98u,w8);C39_STEP(0x12835b01u,w9);C39_STEP(0x243185beu,w10);C39_STEP(0x550c7dc3u,w11);
C39_STEP(0x72be5d74u,w12);C39_STEP(0x80deb1feu,w13);C39_STEP(0x9bdc06a7u,w14);C39_STEP(0xc19bf174u,w15);
C39_STEP(0xe49b69c1u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
C39_STEP(0xefbe4786u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
C39_STEP(0x0fc19dc6u,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
C39_STEP(0x240ca1ccu,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
C39_STEP(0x2de92c6fu,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
C39_STEP(0x4a7484aau,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
C39_STEP(0x5cb0a9dcu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
C39_STEP(0x76f988dau,C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
C39_STEP(0x983e5152u,C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));
C39_STEP(0xa831c66du,C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
C39_STEP(0xb00327c8u,C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));
C39_STEP(0xbf597fc7u,C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
C39_STEP(0xc6e00bf3u,C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));
C39_STEP(0xd5a79147u,C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
C39_STEP(0x06ca6351u,C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));
C39_STEP(0x14292967u,C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
C39_STEP(0x27b70a85u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
C39_STEP(0x2e1b2138u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
C39_STEP(0x4d2c6dfcu,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
C39_STEP(0x53380d13u,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
C39_STEP(0x650a7354u,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
C39_STEP(0x766a0abbu,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
C39_STEP(0x81c2c92eu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
return u256_mk4(
pk2((u32)cvw.w0 + a,(u32)(cvw.w0>>32) + b),
pk2((u32)cvw.w1 + c,(u32)(cvw.w1>>32) + d),
pk2((u32)cvw.w2 + e,(u32)(cvw.w2>>32) + f),
pk2((u32)cvw.w3 + g,(u32)(cvw.w3>>32) + h)
);
}
NOINLINE void compress39_reg(u256_t cvw,u256_t m07,u256_t m815) { P0B_H_OUT=compress39_body(cvw,m07,m815);}
ALWAYS_INLINE void compress39_cv_reg(void);
NOINLINE void compress39_ver_reg(void);

NOINLINE u256_t p0b_bwd8_reg(u256_t ae_init,u256_t kq,u256_t mq) {
u32 a4=(u32)ae_init.w0,a3=(u32)(ae_init.w0>>32),a2=(u32)ae_init.w1,a1=(u32)(ae_init.w1>>32);
u32 e4=(u32)ae_init.w2,e3=(u32)(ae_init.w2>>32),e2=(u32)ae_init.w3,e1=(u32)(ae_init.w3>>32);
for (int step=0;step < 8;step++) {
u32 t2=S0(a3) + maj32(a3,a2,a1),t1=a4 - t2;
u32 na=e4 - t1,ne=t1 - S1(e3) - ch32(e3,e2,e1) - (u32)kq.w0 - (u32)mq.w0;
a4=a3;a3=a2;a2=a1;a1=na;e4=e3;e3=e2;e2=e1;e1=ne;
kq=u256_shr32(kq);mq=u256_shr32(mq);
}
return u256_mk4(pk2(a4,a3),pk2(a2,a1),pk2(e4,e3),pk2(e2,e1));
}

/* ============================================================================
* OFFLINE PREPROCESSING (P0a,P0b,P1,P2)
*   - All P0a/P1/P2 scratch overlaid in static OFF_SCRATCH (<= 2^15 u256 words!)
*   - Every memory op in P0a/P1/P2/Startup/Epilogue billed at addressed_memory_caps.store[64] (address_bits=15)!
*   - ZERO calls to libc/memcpy/memset/sorting;every helper fully exhibited!
* ============================================================================ */
static const u32 K39_OFF[39]={
0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu
};
static const u32 DELTA16_OFF[16]={
0u,0u,0u,0u,0u,0u,0u,0u,0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u
};

typedef struct { u32 wl;u8 b,ca,ce,cch,cmj,pad[3];} p0a_fr_t;
typedef struct {
u32 adv[44],w9_11[3],cert_cv[8],cert_mx[16];
u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];
u32 A[18],E[18],e13_vals[8],hi_v[64],hi_c[64];
u32 a_pm[3][32],e_pm[3][32];
u8  a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];
u32 eq12_m[64];u8 eq12_r[64];
u32 A13_list[64],E17_list[256],valid_E[64][4];
u32 ws[3][64],as[3][64],es[3][64];
p0a_fr_t stk[4096];
} p0a_scratch_t;

typedef struct {
u64 pkw[24u * 2048u];
pkw_t pkl[4096u];
u32 fwd[2048u][4u],nfwd[2048u][4u];
u64 tmp[256u][16u];
u32 sc[256],span_kap[256],k11_vals[24],fib_key[8192],fib_wt[8192],hi_v[64],hi_c[64];
u8  span_tier[256],k11_rank[256];
u64 dp[33][4],w135[135];
u32 f135[135],ord[135];
} p12_scratch_t;

typedef union {
p0a_scratch_t p0a;
p12_scratch_t p12;
} off_scratch_u;
static off_scratch_u OFF_SCRATCH;
_Static_assert(sizeof(off_scratch_u) <= 32768u * 32u, "OFF_SCRATCH <= 2^15 u256 words (address_bits=15)");

ALWAYS_INLINE u32 off_u256_get32(u256_t w,u32 lane) {
if (lane == 0u) { return (u32)w.w0;}
if (lane == 1u) { return (u32)(w.w0 >> 32);}
if (lane == 2u) { return (u32)w.w1;}
if (lane == 3u) { return (u32)(w.w1 >> 32);}
if (lane == 4u) { return (u32)w.w2;}
if (lane == 5u) { return (u32)(w.w2 >> 32);}
if (lane == 6u) { return (u32)w.w3;}
return (u32)(w.w3 >> 32);
}
ALWAYS_INLINE void off_u256_setbit(u256_t *v,u32 bit) {
u64 m=1ULL << (bit & 63u);
u32 q=bit >> 6;
if (q == 0u) { v->w0 |= m;}
else if (q == 1u) { v->w1 |= m;}
else if (q == 2u) { v->w2 |= m;}
else { v->w3 |= m;}
}
ALWAYS_INLINE u32 parity32(u32 x) { x ^= x >> 16;x ^= x >> 8;x ^= x >> 4;return (0x6996u >> (x & 15u)) & 1u;}
ALWAYS_INLINE u32 msb32(u32 x) { return 31u - (u32)__builtin_clz(x);}
NOINLINE u32 off_S(u32 x,int is_s1) { return is_s1 ? S1(x) : S0(x);}
NOINLINE u32 off_s(u32 x,int is_s1) { return is_s1 ? s1(x) : s0(x);}
NOINLINE int off_chk_diff(u32 x,u32 d,u32 xv,u32 ds,int is_s1) { u32 xp=x + d;return (x ^ xp) == xv && (off_S(xp,is_s1) - off_S(x,is_s1)) == ds;}
NOINLINE u32 off_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz) { return ch32(x + dx,y + dy,z + dz) - ch32(x,y,z);}
NOINLINE u32 off_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz) { return maj32(x + dx,y + dy,z + dz) - maj32(x,y,z);}
NOINLINE u32 off_prev_a(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3) { return ev - (ap - S0(a1) - maj32(a1,a2,a3));}
NOINLINE int off_f11(u32 w) { return f11_tier(w);}
ALWAYS_INLINE u1 f9_ok_off(u32 w) { return (u1)((s0(w + 0xf7801000u) - s0(w)) == F9_TGT);}
ALWAYS_INLINE u32 kap_to_t2_idx_off(u32 k) {
u32 b1=(k >> 1) & 1u;
return (((k>>30)&3u)<<6)|(((k>>14)&1u)<<5)|(b1<<4)|(((k>>9)&1u)<<3)|(((k>>7)&1u)<<2)|(((k>>3)&1u)<<1)|a1((u1)((k>>2)&1u),(u1)(b1^1u));
}

static u32 p0a_signed_mask(u32 x,u32 sm) {
u32 val=0u,k=0u;
for (u32 b=0u;b < 32u;b++) {
if ((x >> b) & 1u) { val=((sm >> k) & 1u) ? (val - (1u << b)) : (val + (1u << b));k++;}
}
return val;
}

static void startup_init_advice_and_lanes(void) {
p0a_scratch_t *s=&OFF_SCRATCH.p0a;
for (u32 i=0u;i < 44u;i++) { s->adv[i]=off_u256_get32(ADV_MEM[i >> 3],i & 7u);}
F9_TGT=s->adv[35] & 0xffff0000u;
u256_t nb[8];
for (u32 k=0u;k < 8u;k++) {
nb[k]=u256_zero();
for (u32 ln=0u;ln < 256u;ln++) { if (!((ln >> k) & 1u)) { off_u256_setbit(&nb[k],ln);} }
}
NLANE_BIT_0=nb[0];NLANE_BIT_1=nb[1];NLANE_BIT_2=nb[2];NLANE_BIT_3=nb[3];
NLANE_BIT_4=nb[4];NLANE_BIT_5=nb[5];NLANE_BIT_6=nb[6];NLANE_BIT_7=nb[7];
}

static u32 p0a_derive_r2(const u32 *tab10,u32 e8_v,u32 e9_v) {
u32 xE9=tab10[17],e9p=e9_v + tab10[11],dCh10=tab10[12] - DELTA16_OFF[10] - tab10[29];
u32 r2v=0u,br=0u;
for (u32 b=0u;b < 32u;b++) {
if ((xE9 >> b) & 1u) {
u32 c0_0=(e9_v >> b) & 1u,c1_0=(e9p >> b) & 1u,e8b=(e8_v >> b) & 1u,tb=(dCh10 >> b) & 1u;
for (u32 e7b=0u;e7b < 2u;e7b++) {
int diff=(int)(c1_0 ? e8b : e7b) - (int)(c0_0 ? e8b : e7b) - (int)br;
if ((u32)(diff & 1) == tb) { if (e7b) { r2v |= (1u << b);} br=(diff < 0) ? 1u : 0u;break;}
}
} else { br=(-(int)br < 0) ? 1u : 0u;}
}
return r2v;
}

static u32 p0a_base_eqs(u32 dx,u32 xx,int is_s1,u32 dlin,u32 eq_m[64],u8 eq_r[64]) {
u32 n=0u,c=xx ^ dx;
for (u32 b=0u;b < 31u;b++) {
if (((dx >> b) & 1u) != ((c >> b) & 1u)) { eq_m[n]=(1u << b);eq_r[n++]=(u8)((c >> (b + 1u)) & 1u);}
}
u32 xy=off_S(xx,is_s1),cy=xy ^ dlin,rows[32];
for (u32 b=0u;b < 32u;b++) { rows[b]=0u;}
for (u32 j=0u;j < 32u;j++) {
u32 v=off_S(1u << j,is_s1);
for (u32 b=0u;b < 32u;b++) { if ((v >> b) & 1u) { rows[b] |= (1u << j);} }
}
for (u32 b=0u;b < 31u;b++) {
if (((dlin >> b) & 1u) != ((cy >> b) & 1u)) { eq_m[n]=rows[b];eq_r[n++]=(u8)((cy >> (b + 1u)) & 1u);}
}
return n;
}
NOINLINE int p0a_rref(u32 n,const u32 eq_m[],const u8 eq_r[],u32 pm[32],u8 pr[32],u8 ph[32]) {
for (u32 b=0u;b < 32u;b++) { pm[b]=0u;pr[b]=0u;ph[b]=0u;}
for (u32 i=0u;i < n;i++) {
u32 m=eq_m[i];u8 r=eq_r[i];
while (m != 0u) {
u32 hi=msb32(m);
if (ph[hi]) { m ^= pm[hi];r ^= pr[hi];}
else { pm[hi]=m;pr[hi]=r;ph[hi]=1u;break;}
}
if (m == 0u && r != 0u) { return 0;}
}
return 1;
}
NOINLINE u32 p0a_rref_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *base_out,u32 vecs[20]) {
for (u32 hi=0u;hi < 32u;hi++) {
if (!ph[hi]) { continue;}
for (u32 h2=0u;h2 < 32u;h2++) {
if (h2 != hi && ph[h2] && ((pm[h2] >> hi) & 1u)) { pm[h2] ^= pm[hi];pr[h2] ^= pr[hi];}
}
}
u32 base=0u,nf=0u;
for (u32 hi=0u;hi < 32u;hi++) { if (ph[hi] && pr[hi]) { base |= (1u << hi);} }
for (u32 fb=0u;fb < 32u;fb++) {
if (ph[fb]) { continue;}
u32 v=(1u << fb);
for (u32 hi=0u;hi < 32u;hi++) { if (ph[hi] && ((pm[hi] >> fb) & 1u)) { v |= (1u << hi);} }
if (nf < 20u) { vecs[nf++]=v;}
}
*base_out=base;return nf;
}
static u32 p0a_enum_rref(u32 pm[32],u8 pr[32],const u8 ph[32],u32 out[],u32 max_out) {
u32 base=0u,vecs[20],nf=p0a_rref_basis(pm,pr,ph,&base,vecs),n=1u;
out[0]=base;
for (u32 k=0u;k < nf;k++) {
if (n * 2u > max_out) { return 0u;}
for (u32 i=0u;i < n;i++) { out[n + i]=out[i] ^ vecs[k];}
n <<= 1;
}
return n;
}
NOINLINE int p0a_build_rref(u32 dx,u32 xx,int is_s1,u32 dlin,u32 pm[32],u8 pr[32],u8 ph[32]) {
u32 eq_m[64];u8 eq_r[64];
return p0a_rref(p0a_base_eqs(dx,xx,is_s1,dlin,eq_m,eq_r),eq_m,eq_r,pm,pr,ph);
}
NOINLINE u32 p0a_enum_valid(u32 dx,u32 xx,int is_s1,u32 dlin,u32 out[],u32 max_out) {
u32 pm[32];u8 pr[32],ph[32];
if (!p0a_build_rref(dx,xx,is_s1,dlin,pm,pr,ph)) { return 0u;}
u32 raw=p0a_enum_rref(pm,pr,ph,out,max_out),n=0u;
for (u32 i=0u;i < raw;i++) { if (off_chk_diff(out[i],dx,xx,dlin,is_s1)) { out[n++]=out[i];} }
return n;
}

#define CAP_P0A_OPS (1ULL << 30)

NOINLINE u32 p0a_solve_step_w(p0a_scratch_t *s,u32 r) {
u32 A1=s->A[r-1u],A2=s->A[r-2u],A3=s->A[r-3u],E1=s->E[r-1u],E2=s->E[r-2u],E3=s->E[r-3u];
u32 t1_0=s->E[r-4u] + off_S(E1,1) + ch32(E1,E2,E3) + K39_OFF[r];
u32 ba=t1_0 + off_S(A1,0) + maj32(A1,A2,A3),be=s->A[r-4u] + t1_0;
if (off_dch(E1,s->dE[r-1u],E2,s->dE[r-2u],E3,s->dE[r-3u]) != s->dCh[r]) { return 0u;}
if (off_dmaj(A1,s->dA[r-1u],A2,s->dA[r-2u],A3,s->dA[r-3u]) != s->dMaj[r]) { return 0u;}
u32 Ap1=A1 + s->dA[r-1u],Ap2=A2 + s->dA[r-2u],Ep1=E1 + s->dE[r-1u],Ep2=E2 + s->dE[r-2u];
u32 idx=r - 14u,sp=0u,nsol=0u,xAr=s->xA[r],xEr=s->xE[r],dC1=s->dCh[r+1u],dM1=s->dMaj[r+1u];
s->stk[sp++]=(p0a_fr_t){0u,0u,0u,0u,0u,0u,{0u,0u,0u}};
while (sp > 0u) {
if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0u;} P0A_OPS += 64ULL;
p0a_fr_t fr=s->stk[--sp];
if (fr.b == 32u) {
u32 wl=fr.wl,ar=ba + wl,er=be + wl;
if (!off_chk_diff(ar,s->dA[r],xAr,s->dS0[r],0) || !off_chk_diff(er,s->dE[r],xEr,s->dS1[r],1)) { continue;}
if (r == 16u && (off_s(wl + 0xf7801000u,1) - off_s(wl,1)) != (0u - 0x0601dcd4u)) { continue;}
if (nsol < 64u) { s->ws[idx][nsol]=wl;s->as[idx][nsol]=ar;s->es[idx][nsol]=er;nsol++;}
continue;
}
u32 b=fr.b;
for (int wbi=1;wbi >= 0;wbi--) {
u32 wb=(u32)wbi,sa=((ba >> b) & 1u) + wb + fr.ca,se=((be >> b) & 1u) + wb + fr.ce;
u32 nwl=fr.wl | (wb << b);
if (s->a_ph[idx][b] && parity32((ba + nwl) & s->a_pm[idx][b]) != s->a_pr[idx][b]) { continue;}
if (s->e_ph[idx][b] && parity32((be + nwl) & s->e_pm[idx][b]) != s->e_pr[idx][b]) { continue;}
u32 eb=se & 1u,ab=sa & 1u,ebp=eb ^ ((xEr >> b) & 1u),abp=ab ^ ((xAr >> b) & 1u);
int dfc=(int)(((ebp ? Ep1 : Ep2) >> b) & 1u) - (int)(((eb ? E1 : E2) >> b) & 1u) - (int)fr.cch;
if ((u32)(dfc & 1) != ((dC1 >> b) & 1u)) { continue;}
int dfm=(int)(((abp ? (Ap1 | Ap2) : (Ap1 & Ap2)) >> b) & 1u) - (int)(((ab ? (A1 | A2) : (A1 & A2)) >> b) & 1u) - (int)fr.cmj;
if ((u32)(dfm & 1) != ((dM1 >> b) & 1u)) { continue;}
if (sp < 4096u) { s->stk[sp++]=(p0a_fr_t){nwl,(u8)(b + 1u),(u8)(sa >> 1),(u8)(se >> 1),(u8)(dfc < 0),(u8)(dfm < 0),{0u,0u,0u}};}
}
}
return nsol;
}

static u32 p0a_score_hi19(p0a_scratch_t *s,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,
u32 r2m,u32 r2v,u32 *tot_out) {
u32 e7b=a7 - off_S(a6,0) - maj32(a6,a5,a4),c6b=a6 - off_S(a5,0),s1e9=off_S(e9,1);
u32 cw11=e11 - a7 - off_S(e10,1) - ch32(e10,e9,e8) - K39_OFF[11],nhi=0u,tot=0u,fm=0xe044c2abu,sub=0u;
do {
if (P0A_OPS + 32ULL > CAP_P0A_OPS) { *tot_out=0u;return 0u;} P0A_OPS += 32ULL;
u32 w11=0x16a83440u | sub,e7=cw11 - w11;
if ((e7 & r2m) == r2v && off_f11(w11) > 0) {
u32 a3=e7 - e7b,c6=c6b - maj32(a5,a4,a3);
u32 hi19=((e10 - a6 - c6 - s1e9 - ch32(e9,e8,e7) - K39_OFF[10]) >> 11) & 0x7ffffu;
u32 k=0u;while (k < nhi && s->hi_v[k] != hi19) { k++;}
if (k == nhi && nhi < 64u) { s->hi_v[nhi]=hi19;s->hi_c[nhi]=0u;nhi++;}
if (k < nhi) { s->hi_c[k]++;}
tot++;
}
sub=(sub - fm) & fm;
} while (sub != 0u);
u32 pairs=0u;
for (u32 i=0u;i < nhi;i++) {
if (((s->hi_v[i] >> 3) & 1u) && s->hi_c[i] == 1024u) {
for (u32 j=0u;j < nhi;j++) { if (s->hi_v[j] == (s->hi_v[i] ^ 8u) && s->hi_c[j] == 1024u) { pairs++;break;} }
}
}
*tot_out=tot;return pairs;
}

static int p0a_verify_19(const p0a_scratch_t *s,const u32 core[14],const u32 w9_11[3]) {
u32 cv[8],w[2][24],st[2][8],w8_test=0u;
while (w8_test < 65536u && !f8_ok(w8_test)) { w8_test++;}
if (!f8_ok(w8_test)) { return 0;}
for (u32 i=2u;i < 8u;i++) { w[0][i]=0u;}
w[0][8]=w8_test;for (u32 i=0u;i < 3u;i++) { w[0][9u + i]=w9_11[i];}
for (u32 i=0u;i < 4u;i++) { w[0][12u + i]=core[8u + i];}
w[0][1]=core[13] - off_s(core[11],1) - w9_11[1];
w[0][0]=core[12] - off_s(core[10],1) - w9_11[0] - off_s(w[0][1],0);
u32 e7=core[7] - core[3] - off_S(core[6],1) - ch32(core[6],core[5],core[4]) - K39_OFF[11] - w9_11[2];
u32 e6=core[6] - core[2] - off_S(core[5],1) - ch32(core[5],core[4],e7) - K39_OFF[10] - w9_11[1];
u32 e5=core[5] - core[1] - off_S(core[4],1) - ch32(core[4],e7,e6) - K39_OFF[9] - w9_11[0];
u32 e4=core[4] - core[0] - off_S(e7,1) - ch32(e7,e6,e5) - K39_OFF[8] - w8_test;
u256_t cvw=p0b_bwd8_reg(u256_mk4(pk2(core[3],core[2]),pk2(core[1],core[0]),pk2(e7,e6),pk2(e5,e4)),
P0B_KQ0,u256_mk4(0ULL,0ULL,0ULL,pk2(w[0][1],w[0][0])));
for (u32 i=0u;i < 8u;i++) { cv[i]=off_u256_get32(cvw,i);}
for (u32 i=0u;i < 16u;i++) { w[1][i]=w[0][i] + DELTA16_OFF[i];}
for (u32 p=0u;p < 2u;p++) {
for (u32 i=0u;i < 8u;i++) { st[p][i]=cv[i];}
for (u32 i=16u;i < 24u;i++) { w[p][i]=off_s(w[p][i-2u],1) + w[p][i-7u] + off_s(w[p][i-15u],0) + w[p][i-16u];}
}
if (w[0][16] != core[12] || w[0][17] != core[13]) { return 0;}
if ((w[1][16] - w[0][16]) != 0xf7801000u || (w[1][17] - w[0][17]) != 0xc0000000u) { return 0;}
for (u32 i=18u;i < 24u;i++) { if (w[0][i] != w[1][i]) { return 0;} }
for (u32 r=0u;r < 19u;r++) {
for (u32 p=0u;p < 2u;p++) {
u32 *sp2=st[p],t1=sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39_OFF[r]+w[p][r],t2=off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
sp2[7]=sp2[6];sp2[6]=sp2[5];sp2[5]=sp2[4];sp2[4]=sp2[3]+t1;sp2[3]=sp2[2];sp2[2]=sp2[1];sp2[1]=sp2[0];sp2[0]=t1+t2;
}
if (r < 8u && (st[0][0] != st[1][0] || st[0][4] != st[1][4])) { return 0;}
if (r >= 4u && r <= 7u && st[0][0] != core[r - 4u]) { return 0;}
if (r >= 8u && r <= 11u && st[0][4] != core[r - 4u]) { return 0;}
if (r >= 8u) {
if ((st[1][0] - st[0][0]) != s->dA[r] || (st[1][4] - st[0][4]) != s->dE[r]) { return 0;}
if (r < 18u && (!off_chk_diff(st[0][0],s->dA[r],s->xA[r],s->dS0[r],0) || !off_chk_diff(st[0][4],s->dE[r],s->xE[r],s->dS1[r],1))) { return 0;}
}
}
return 1;
}

NOINLINE int phase_P0a_find_core(void) {
static const u8 EF_W[9]={0u,0u,1u,1u,1u,1u,2u,2u,3u},EF_B[9]={2u,16u,2u,4u,13u,28u,0u,2u,10u};
static const u8 AF_W[4]={0u,0u,1u,1u},AF_B[4]={3u,15u,2u,13u};
P0A_OPS=64ULL;
p0a_scratch_t *s=&OFF_SCRATCH.p0a;
u32 *TAB10=s->adv,E8_L2=s->adv[36],E9_L2=s->adv[37];
for (u32 i=0u;i < 19u;i++) { s->dA[i]=s->xA[i]=s->dE[i]=s->xE[i]=s->dS0[i]=s->dS1[i]=s->dCh[i]=s->dMaj[i]=0u;}
s->dA[8]=s->xA[8]=s->dE[8]=s->xE[8]=0x40000000u;s->dA[9]=TAB10[0];s->xA[9]=TAB10[6];
s->dA[12]=s->xA[12]=TAB10[1];s->dA[18]=0xc0000000u;
for (u32 k=0u;k < 4u;k++) { s->dA[13u+k]=TAB10[2u+k];s->xA[13u+k]=TAB10[7u+k];}
s->dE[15]=0xf0000000u;s->xE[15]=0x10000000u;s->dE[16]=s->xE[16]=0x100u;
for (u32 k=0u;k < 5u;k++) { s->dE[9u+k]=TAB10[11u+k];s->xE[9u+k]=TAB10[17u+k];}
s->dE[17]=TAB10[16];s->xE[17]=TAB10[22];
s->dS0[8]=s->dA[9]-s->dE[9];s->dS0[9]=TAB10[23];for (u32 k=0u;k<5u;k++) { s->dS0[12u+k]=TAB10[24u+k];}
s->dS1[8]=s->dE[9]-DELTA16_OFF[9];for (u32 k=0u;k<5u;k++) { s->dS1[9u+k]=TAB10[29u+k];}
s->dS1[15]=p0a_signed_mask(off_S(0x10000000u,1),(TAB10[35]>>4)&7u);
s->dS1[16]=p0a_signed_mask(off_S(0x100u,1),TAB10[35]&7u);s->dS1[17]=TAB10[34];
for (u32 r=9u;r < 19u;r++) {
u32 dWr=(r < 16u) ? DELTA16_OFF[r] : ((r == 16u) ? 0xf7801000u : ((r == 17u) ? 0xc0000000u : 0u));
u32 dT1=s->dE[r] - s->dA[r-4u];
s->dMaj[r]=s->dA[r] - dT1 - s->dS0[r-1u];
if (r >= 11u) { s->dCh[r]=dT1 - s->dE[r-4u] - s->dS1[r-1u] - dWr;}
}
u32 n13=p0a_enum_valid(s->dA[13],s->xA[13],0,s->dS0[13],s->A13_list,64u);
u32 n17=p0a_enum_valid(s->dE[17],s->xE[17],1,s->dS1[17],s->E17_list,256u);
if (!n13 || !n17) { return 0;}
u32 n_eq12=p0a_base_eqs(s->dA[12],s->xA[12],0,s->dS0[12],s->eq12_m,s->eq12_r);
for (u32 idx=0u;idx < 3u;idx++) {
u32 r=14u + idx;
if (!p0a_build_rref(s->dA[r],s->xA[r],0,s->dS0[r],s->a_pm[idx],s->a_pr[idx],s->a_ph[idx])) { return 0;}
if (!p0a_build_rref(s->dE[r],s->xE[r],1,s->dS1[r],s->e_pm[idx],s->e_pr[idx],s->e_ph[idx])) { return 0;}
}
u32 n_ve=0u,n_e13=0u;
for (u32 ei=0u;ei < 512u;ei++) {
if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0;} P0A_OPS += 64ULL;
u32 ev[6]={ E8_L2,E9_L2,s->adv[38],s->adv[39],s->adv[40],s->adv[41] };
for (u32 k=0u;k < 9u;k++) { if ((ei >> k) & 1u) { ev[2u + EF_W[k]] |= (1u << EF_B[k]);} }
int ok=1;
for (u32 r=10u;ok && r < 14u;r++) { if (!off_chk_diff(ev[r-8u],s->dE[r],s->xE[r],s->dS1[r],1)) { ok=0;} }
for (u32 r=11u;ok && r < 15u;r++) { if (off_dch(ev[r-9u],s->dE[r-1u],ev[r-10u],s->dE[r-2u],ev[r-11u],s->dE[r-3u]) != s->dCh[r]) { ok=0;} }
if (ok && n_ve < 64u) {
for (u32 j=0u;j < 4u;j++) { s->valid_E[n_ve][j]=ev[2u + j];} n_ve++;
u32 e13=ev[5],fd=0u;
for (u32 j=0u;j < n_e13;j++) { if (s->e13_vals[j] == e13) { fd=1u;break;} }
if (!fd && n_e13 < 8u) { s->e13_vals[n_e13++]=e13;}
}
}
u32 r2m=TAB10[17],r2v=p0a_derive_r2(TAB10,E8_L2,E9_L2),pm[32],eq_m[64];
u8 pr[32],ph[32],eq_r[64];
u32 best_pairs=0u,best_tot=0u;int has_best=0;u32 best_c[14];
for (u32 z=0u;z < 14u;z++) { best_c[z]=0u;}
for (u32 ai=0u;ai < 16u;ai++) {
u32 av[2]={ s->adv[42],s->adv[43] };
for (u32 k=0u;k < 4u;k++) { if ((ai >> k) & 1u) { av[AF_W[k]] |= (1u << AF_B[k]);} }
u32 a10=av[0],a11=av[1];
if (off_dmaj(0u,s->xA[12],a11,0u,a10,0u) != s->dMaj[13]) { continue;}
for (u32 i13=0u;i13 < n13;i13++) {
u32 a13=s->A13_list[i13],a13p=a13 + s->dA[13],ne=n_eq12;
for (u32 j=0u;j < ne;j++) { eq_m[j]=s->eq12_m[j];eq_r[j]=s->eq12_r[j];}
int br=0,ok=1;
for (u32 b=0u;b < 32u;b++) {
u32 b13=(a13 >> b) & 1u,b13p=(a13p >> b) & 1u,b11=(a11 >> b) & 1u,dm=(s->dMaj[14] >> b) & 1u;
if ((s->xA[12] >> b) & 1u) {
int d=(int)((b13p | b11) - (b13 & b11)) - br;
if ((u32)(d & 1) != dm) { ok=0;break;} br=(d < 0);
} else if (b13 != b13p) {
int deq=-br,dne=(int)b13p - (int)b13 - br;
eq_m[ne]=(1u << b);
if ((u32)(deq & 1) == dm) { eq_r[ne++]=(u8)b11;br=(deq < 0);}
else { eq_r[ne++]=(u8)(b11 ^ 1u);br=(dne < 0);}
} else {
int d=-br;if ((u32)(d & 1) != dm) { ok=0;break;} br=(d < 0);
}
}
if (!ok || !p0a_rref(ne,eq_m,eq_r,pm,pr,ph)) { continue;}
u32 base12=0u,vec12[20],nf12=p0a_rref_basis(pm,pr,ph,&base12,vec12);
u32 na12=(nf12 <= 18u) ? (1u << nf12) : 0u,a12=base12;
if (P0A_OPS + 64ULL * (u64)na12 > CAP_P0A_OPS) { return 0;} P0A_OPS += 64ULL * (u64)na12;
for (u32 i12=0u;i12 < na12;i12++) {
if (i12 != 0u) { a12 ^= vec12[ctz32(i12)];}
u32 t_a9=a13 - off_S(a12,0) - maj32(a12,a11,a10);
for (u32 j13=0u;j13 < n_e13;j13++) {
u32 e13=s->e13_vals[j13],a9=e13 - t_a9;
if (!off_chk_diff(a9,s->dA[9],s->xA[9],s->dS0[9],0) || off_dmaj(a11,0u,a10,0u,a9,s->dA[9]) != s->dMaj[12]) { continue;}
for (u32 ie=0u;ie < n_ve;ie++) {
if (s->valid_E[ie][3] != e13) { continue;}
u32 e10=s->valid_E[ie][0],e11=s->valid_E[ie][1],e12=s->valid_E[ie][2];
u32 a8=off_prev_a(e12,a12,a11,a10,a9);
if (!off_chk_diff(a8,s->dA[8],s->xA[8],s->dS0[8],0) || off_dmaj(a10,0u,a9,s->dA[9],a8,s->dA[8]) != s->dMaj[11]) { continue;}
u32 a7=off_prev_a(e11,a11,a10,a9,a8);
if (off_dmaj(a9,s->dA[9],a8,s->dA[8],a7,0u) != s->dMaj[10]) { continue;}
u32 a6=off_prev_a(e10,a10,a9,a8,a7);
if (((a7 ^ a6) >> 30) & 1u) { continue;}
u32 a5=off_prev_a(E9_L2,a9,a8,a7,a6),a4=off_prev_a(E8_L2,a8,a7,a6,a5);
u32 tot_f11=0u,pairs=p0a_score_hi19(s,a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,r2m,r2v,&tot_f11);
if (pairs == 0u) { continue;}
u32 w12=e12 - a8 - E8_L2 - off_S(e11,1) - ch32(e11,e10,E9_L2) - K39_OFF[12];
u32 w13=e13 - a9 - E9_L2 - off_S(e12,1) - ch32(e12,e11,e10) - K39_OFF[13];
s->A[8]=a8;s->A[9]=a9;s->A[10]=a10;s->A[11]=a11;s->A[12]=a12;s->A[13]=a13;
s->E[8]=E8_L2;s->E[9]=E9_L2;s->E[10]=e10;s->E[11]=e11;s->E[12]=e12;s->E[13]=e13;
u32 n14=p0a_solve_step_w(s,14u);
for (u32 i14=0u;i14 < n14;i14++) {
s->A[14]=s->as[0][i14];s->E[14]=s->es[0][i14];
u32 n15=p0a_solve_step_w(s,15u);
for (u32 i15=0u;i15 < n15;i15++) {
s->A[15]=s->as[1][i15];s->E[15]=s->es[1][i15];
u32 n16=p0a_solve_step_w(s,16u);
for (u32 i16=0u;i16 < n16;i16++) {
s->A[16]=s->as[2][i16];s->E[16]=s->es[2][i16];
u32 t1_17=s->E[13] + off_S(s->E[16],1) + ch32(s->E[16],s->E[15],s->E[14]) + K39_OFF[17];
u32 ba17=t1_17 + off_S(s->A[16],0) + maj32(s->A[16],s->A[15],s->A[14]),be17=s->A[13] + t1_17;
for (u32 i17=0u;i17 < n17;i17++) {
if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0;} P0A_OPS += 64ULL;
u32 e17=s->E17_list[i17],w17=e17 - be17;
if ((off_s(w17 + 0xc0000000u,1) - off_s(w17,1)) != (0u - 0xffefe800u)) { continue;}
u32 a17=ba17 + w17;
if (off_dch(e17,s->dE[17],s->E[16],s->dE[16],s->E[15],s->dE[15]) != s->dCh[18]) { continue;}
if (off_dmaj(a17,0u,s->A[16],s->dA[16],s->A[15],s->dA[15]) != s->dMaj[18]) { continue;}
u32 cand[14]={ a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,w12,w13,s->ws[0][i14],s->ws[1][i15],s->ws[2][i16],w17 };
int better=!has_best || (pairs > best_pairs) || (pairs == best_pairs && tot_f11 > best_tot);
if (!better && pairs == best_pairs && tot_f11 == best_tot) {
for (u32 z=0u;z < 14u;z++) { if (cand[z] != best_c[z]) { better=(cand[z] < best_c[z]);break;} }
}
if (better) { has_best=1;best_pairs=pairs;best_tot=tot_f11;for (u32 z=0u;z < 14u;z++) { best_c[z]=cand[z];} }
}
}
}
}
}
}
}
}
}
if (!has_best) { return 0;}
u32 w9=0u,w10=0u,w11=0u;int ok9=0,ok10=0,ok11=0;
for (u32 t=0u;t < 65536u;t++) { u32 tw9=t * 0x9e3779b9u;if (f9_ok_off(tw9)) { w9=tw9;ok9=1;break;} }
if (!ok9) { return 0;}
u32 cw11=best_c[7] - best_c[3] - off_S(best_c[6],1) - ch32(best_c[6],best_c[5],best_c[4]) - K39_OFF[11];
u32 fm=0xe044c2abu,sub=0u;
do {
u32 tw11=0x16a83440u | sub,e7=cw11 - tw11;
if ((e7 & r2m) == r2v && off_f11(tw11) == 1) { w11=tw11;ok11=1;break;}
sub=(sub - fm) & fm;
} while (sub != 0u);
if (!ok11) { return 0;}
u32 e7=cw11 - w11;
for (u32 t=0u;t < 65536u;t++) {
u32 tw10=t * 0x9e3779b9u;
if (f10_ok(tw10)) {
u32 e6=best_c[6] - best_c[2] - off_S(best_c[5],1) - ch32(best_c[5],best_c[4],e7) - K39_OFF[10] - tw10;
if ((((e6 ^ e7) >> 30) & 1u) == 0u) { w10=tw10;ok10=1;break;}
}
}
if (!ok10) { return 0;}
u32 w9_11[3]={ w9,w10,w11 };
if (!p0a_verify_19(s,best_c,w9_11)) { return 0;}
CORE_A4=best_c[0];CORE_A5=best_c[1];CORE_A6=best_c[2];CORE_A7=best_c[3];
CORE_E8=best_c[4];CORE_E9=best_c[5];CORE_E10=best_c[6];CORE_E11=best_c[7];
CORE_W12=best_c[8];CORE_W13=best_c[9];CORE_W14=best_c[10];CORE_W15=best_c[11];
CORE_G16=best_c[12];CORE_G17=best_c[13];
s->w9_11[0]=w9;s->w9_11[1]=w10;s->w9_11[2]=w11;
S1_W14=off_s(CORE_W14,1);S1_W15=off_s(CORE_W15,1);
C_BASE=CORE_E9 - CORE_A5 - CORE_A5 + off_S(CORE_A4,0) - off_S(CORE_E8,1) - K39_OFF[9];
E7_BASE=CORE_A7 - off_S(CORE_A6,0) - maj32(CORE_A6,CORE_A5,CORE_A4);
C_E6_BASE=CORE_A6 - off_S(CORE_A5,0);
C_W11=CORE_E11 - CORE_A7 - off_S(CORE_E10,1) - ch32(CORE_E10,CORE_E9,CORE_E8) - K39_OFF[11];
CA3_BASE=C_W11 - E7_BASE;
R2_MASK_R=r2m;R2_VAL_R=r2v;
return 1;
}


NOINLINE int phase_P0b_certify(u32 w9,u32 w10,u32 w11) {
u32 c0=CORE_A4,c1=CORE_A5,c2=CORE_A6,c3=CORE_A7,c4=CORE_E8,c5=CORE_E9,c6=CORE_E10,c7=CORE_E11;
u32 c8=CORE_W12,c9=CORE_W13,c10=CORE_W14,c11=CORE_W15,c12=CORE_G16,c13=CORE_G17;
u32 e11=c7 - c3 - S1(c6) - ch32(c6,c5,c4) - 0x550c7dc3u - w11;
u32 e10=c6 - c2 - S1(c5) - ch32(c5,c4,e11) - 0x243185beu - w10;
u32 e9 =c5 - c1 - S1(c4) - ch32(c4,e11,e10) - 0x12835b01u - w9;
u32 e8_base=c4 - c0 - S1(e11) - ch32(e11,e10,e9) - 0xd807aa98u;
u32 m1_base=c13 - s1(c11) - w10,m0_base=c12 - s1(c10) - w9,w9y=w9 + 0xf7801000u;
u64 ae0_0=pk2(c3,c2),ae0_1=pk2(c1,c0),ae0_2=pk2(e11,e10);
u64 m8_1=pk2(w10,w11),m8_2=pk2(c8,c9),m8_3=pk2(c10,c11);
u64 my_1=pk2(w10+0xc0000000u,w11+0x0601dcd4u),my_2=pk2(c8+0xffefe800u,c9);
u256_t kq0=P0B_KQ0,lim_t=P0B_LIM_T,lim_h=P0B_LIM_H;
u256_t trial=u256_zero(),h_p0b=u256_zero();
while (uorder256_lt(trial,lim_t)) {
u256_t r;independent_uniform_random256(&r);trial=add256(trial,1u);u32 w8=(u32)r.w0;
if (!f8_ok(w8)) { continue;}
if (uorder256_gt(add256(h_p0b,2u),lim_h)) { break;}
u32 m2=(u32)(r.w3>>32),m3=(u32)r.w1,m4=(u32)(r.w1>>32),m5=(u32)r.w2,m6=(u32)(r.w2>>32),m7=(u32)r.w3;
u32 m1=m1_base - s0(m2),m0=m0_base - s0(m1),e8=e8_base - w8;
u256_t ae =u256_mk4(ae0_0,ae0_1,ae0_2,pk2(e9,e8));
u256_t mq =u256_mk4(pk2(m7,m6),pk2(m5,m4),pk2(m3,m2),pk2(m1,m0));
u256_t cvw=p0b_bwd8_reg(ae,kq0,mq);
u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
u256_t mx8=u256_mk4(pk2(w8,w9),m8_1,m8_2,m8_3);
u256_t my8=u256_mk4(pk2(w8 + 0x40000000u,w9y),my_1,my_2,m8_3);
compress39_reg(cvw,m07,mx8);u256_t dx=P0B_H_OUT;compress39_reg(cvw,m07,my8);u256_t dy=P0B_H_OUT;
h_p0b=add256(h_p0b,2u);
if (!u256_nz(u256_xor(dx,dy))) {
OUTBUF_0=cvw;OUTBUF_1=m07;OUTBUF_2=mx8;
return 1;
}
}
return 0;
}


NOINLINE int p1_eval_e7(u32 e7,u32 s1e9,u32 *a3o,u32 *c6o,u32 *kapo) {
int tr=off_f11(C_W11 - e7);
if (tr > 0) {
u32 a3=e7 - E7_BASE,c6=C_E6_BASE - maj32(CORE_A5,CORE_A4,a3);
*a3o=a3;*c6o=c6;*kapo=CORE_E10 - CORE_A6 - c6 - s1e9 - ch32(CORE_E9,CORE_E8,e7) - K39_OFF[10];
}
return tr;
}
NOINLINE u64 p2_dp33(u32 a4,u32 a3,u32 c6,u32 e8,u32 e7,u32 fib,u64 dp[33][4]) {
u32 e7b30=(e7 >> 30) & 1u;
dp[32][0]=dp[32][1]=dp[32][2]=dp[32][3]=1ULL;
for (int b=31;b >= 0;b--) {
int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
for (int ce=0;ce < 2;ce++) { for (int br=0;br < 2;br++) {
u64 t=0ULL;
for (int v=0;v < 2;v++) { int s6=v + bc6 + ce;if (b == 30 && (s6 & 1) != (int)e7b30) { continue;} int d=(v?m1:m0)-(be8?be7:(s6&1))-br;if ((d&1)==bf) { t += dp[b+1][((s6>>1)<<1)|(d<0)];} }
dp[b][(ce<<1)|br]=t;
} }
}
return dp[0][0];
}
NOINLINE void p12_fib_probe(p12_scratch_t *scr,u32 a4,u32 a3,u32 e8,u32 e7,u32 c6,u32 wm,u32 n_t,u32 *best_w,u32 *best_f) {
u32 e7b30=(e7 >> 30) & 1u;
for (u32 t=0u;t < n_t;t++) {
u32 a2=t * 0x9e3779b9u,e6=a2 + c6;
if (((e6 >> 30) & 1u) != e7b30) { continue;}
u32 f0=(maj32(a4,a3,a2) - ch32(e8,e7,e6)) & 0x3fffffffu;
if ((f0 & 0x1fu) != 0x14u) { continue;}
u32 hs=(f0 * 2654435761u) >> 19;
for (u32 p=0u;p < 8192u;p++) {
u32 sl=(hs + p) & 8191u;
if (scr->fib_key[sl] == 0xffffffffu) { scr->fib_key[sl]=f0;scr->fib_wt[sl]=wm;if (wm > *best_w) { *best_w=wm;*best_f=f0;} break;}
if (scr->fib_key[sl] == f0) { scr->fib_wt[sl] += wm;if (scr->fib_wt[sl] > *best_w) { *best_w=scr->fib_wt[sl];*best_f=f0;} break;}
}
}
}
static void p2_commit_k4_blk(u32 idx,const u256_t a2b[11],const u256_t Db[12]) {
switch (idx) {
case 0: K4_C0_B0_A0=a2b[0];K4_C0_B0_A1=a2b[1];K4_C0_B0_A2=a2b[2];K4_C0_B0_A3=a2b[3];K4_C0_B0_A4=a2b[4];K4_C0_B0_A5=a2b[5];K4_C0_B0_A6=a2b[6];K4_C0_B0_A7=a2b[7];K4_C0_B0_A8=a2b[8];K4_C0_B0_A9=a2b[9];K4_C0_B0_A10=a2b[10];K4_C0_B0_D1=Db[1];K4_C0_B0_D2=Db[2];K4_C0_B0_D3=Db[3];K4_C0_B0_D4=Db[4];K4_C0_B0_D5=Db[5];K4_C0_B0_D6=Db[6];K4_C0_B0_D7=Db[7];K4_C0_B0_D8=Db[8];K4_C0_B0_D9=Db[9];K4_C0_B0_D10=Db[10];K4_C0_B0_D11=Db[11];break;
case 1: K4_C0_B1_A0=a2b[0];K4_C0_B1_A1=a2b[1];K4_C0_B1_A2=a2b[2];K4_C0_B1_A3=a2b[3];K4_C0_B1_A4=a2b[4];K4_C0_B1_A5=a2b[5];K4_C0_B1_A6=a2b[6];K4_C0_B1_A7=a2b[7];K4_C0_B1_A8=a2b[8];K4_C0_B1_A9=a2b[9];K4_C0_B1_A10=a2b[10];K4_C0_B1_D1=Db[1];K4_C0_B1_D2=Db[2];K4_C0_B1_D3=Db[3];K4_C0_B1_D4=Db[4];K4_C0_B1_D5=Db[5];K4_C0_B1_D6=Db[6];K4_C0_B1_D7=Db[7];K4_C0_B1_D8=Db[8];K4_C0_B1_D9=Db[9];K4_C0_B1_D10=Db[10];K4_C0_B1_D11=Db[11];break;
case 2: K4_C0_B2_A0=a2b[0];K4_C0_B2_A1=a2b[1];K4_C0_B2_A2=a2b[2];K4_C0_B2_A3=a2b[3];K4_C0_B2_A4=a2b[4];K4_C0_B2_A5=a2b[5];K4_C0_B2_A6=a2b[6];K4_C0_B2_A7=a2b[7];K4_C0_B2_A8=a2b[8];K4_C0_B2_A9=a2b[9];K4_C0_B2_A10=a2b[10];K4_C0_B2_D1=Db[1];K4_C0_B2_D2=Db[2];K4_C0_B2_D3=Db[3];K4_C0_B2_D4=Db[4];K4_C0_B2_D5=Db[5];K4_C0_B2_D6=Db[6];K4_C0_B2_D7=Db[7];K4_C0_B2_D8=Db[8];K4_C0_B2_D9=Db[9];K4_C0_B2_D10=Db[10];K4_C0_B2_D11=Db[11];break;
case 3: K4_C0_B3_A0=a2b[0];K4_C0_B3_A1=a2b[1];K4_C0_B3_A2=a2b[2];K4_C0_B3_A3=a2b[3];K4_C0_B3_A4=a2b[4];K4_C0_B3_A5=a2b[5];K4_C0_B3_A6=a2b[6];K4_C0_B3_A7=a2b[7];K4_C0_B3_A8=a2b[8];K4_C0_B3_A9=a2b[9];K4_C0_B3_A10=a2b[10];K4_C0_B3_D1=Db[1];K4_C0_B3_D2=Db[2];K4_C0_B3_D3=Db[3];K4_C0_B3_D4=Db[4];K4_C0_B3_D5=Db[5];K4_C0_B3_D6=Db[6];K4_C0_B3_D7=Db[7];K4_C0_B3_D8=Db[8];K4_C0_B3_D9=Db[9];K4_C0_B3_D10=Db[10];K4_C0_B3_D11=Db[11];break;
case 4: K4_C1_B0_A0=a2b[0];K4_C1_B0_A1=a2b[1];K4_C1_B0_A2=a2b[2];K4_C1_B0_A3=a2b[3];K4_C1_B0_A4=a2b[4];K4_C1_B0_A5=a2b[5];K4_C1_B0_A6=a2b[6];K4_C1_B0_A7=a2b[7];K4_C1_B0_A8=a2b[8];K4_C1_B0_A9=a2b[9];K4_C1_B0_A10=a2b[10];K4_C1_B0_D1=Db[1];K4_C1_B0_D2=Db[2];K4_C1_B0_D3=Db[3];K4_C1_B0_D4=Db[4];K4_C1_B0_D5=Db[5];K4_C1_B0_D6=Db[6];K4_C1_B0_D7=Db[7];K4_C1_B0_D8=Db[8];K4_C1_B0_D9=Db[9];K4_C1_B0_D10=Db[10];K4_C1_B0_D11=Db[11];break;
case 5: K4_C1_B1_A0=a2b[0];K4_C1_B1_A1=a2b[1];K4_C1_B1_A2=a2b[2];K4_C1_B1_A3=a2b[3];K4_C1_B1_A4=a2b[4];K4_C1_B1_A5=a2b[5];K4_C1_B1_A6=a2b[6];K4_C1_B1_A7=a2b[7];K4_C1_B1_A8=a2b[8];K4_C1_B1_A9=a2b[9];K4_C1_B1_A10=a2b[10];K4_C1_B1_D1=Db[1];K4_C1_B1_D2=Db[2];K4_C1_B1_D3=Db[3];K4_C1_B1_D4=Db[4];K4_C1_B1_D5=Db[5];K4_C1_B1_D6=Db[6];K4_C1_B1_D7=Db[7];K4_C1_B1_D8=Db[8];K4_C1_B1_D9=Db[9];K4_C1_B1_D10=Db[10];K4_C1_B1_D11=Db[11];break;
case 6: K4_C1_B2_A0=a2b[0];K4_C1_B2_A1=a2b[1];K4_C1_B2_A2=a2b[2];K4_C1_B2_A3=a2b[3];K4_C1_B2_A4=a2b[4];K4_C1_B2_A5=a2b[5];K4_C1_B2_A6=a2b[6];K4_C1_B2_A7=a2b[7];K4_C1_B2_A8=a2b[8];K4_C1_B2_A9=a2b[9];K4_C1_B2_A10=a2b[10];K4_C1_B2_D1=Db[1];K4_C1_B2_D2=Db[2];K4_C1_B2_D3=Db[3];K4_C1_B2_D4=Db[4];K4_C1_B2_D5=Db[5];K4_C1_B2_D6=Db[6];K4_C1_B2_D7=Db[7];K4_C1_B2_D8=Db[8];K4_C1_B2_D9=Db[9];K4_C1_B2_D10=Db[10];K4_C1_B2_D11=Db[11];break;
case 7: K4_C1_B3_A0=a2b[0];K4_C1_B3_A1=a2b[1];K4_C1_B3_A2=a2b[2];K4_C1_B3_A3=a2b[3];K4_C1_B3_A4=a2b[4];K4_C1_B3_A5=a2b[5];K4_C1_B3_A6=a2b[6];K4_C1_B3_A7=a2b[7];K4_C1_B3_A8=a2b[8];K4_C1_B3_A9=a2b[9];K4_C1_B3_A10=a2b[10];K4_C1_B3_D1=Db[1];K4_C1_B3_D2=Db[2];K4_C1_B3_D3=Db[3];K4_C1_B3_D4=Db[4];K4_C1_B3_D5=Db[5];K4_C1_B3_D6=Db[6];K4_C1_B3_D7=Db[7];K4_C1_B3_D8=Db[8];K4_C1_B3_D9=Db[9];K4_C1_B3_D10=Db[10];K4_C1_B3_D11=Db[11];break;
case 8: K4_C2_B0_A0=a2b[0];K4_C2_B0_A1=a2b[1];K4_C2_B0_A2=a2b[2];K4_C2_B0_A3=a2b[3];K4_C2_B0_A4=a2b[4];K4_C2_B0_A5=a2b[5];K4_C2_B0_A6=a2b[6];K4_C2_B0_A7=a2b[7];K4_C2_B0_A8=a2b[8];K4_C2_B0_A9=a2b[9];K4_C2_B0_A10=a2b[10];K4_C2_B0_D1=Db[1];K4_C2_B0_D2=Db[2];K4_C2_B0_D3=Db[3];K4_C2_B0_D4=Db[4];K4_C2_B0_D5=Db[5];K4_C2_B0_D6=Db[6];K4_C2_B0_D7=Db[7];K4_C2_B0_D8=Db[8];K4_C2_B0_D9=Db[9];K4_C2_B0_D10=Db[10];K4_C2_B0_D11=Db[11];break;
case 9: K4_C2_B1_A0=a2b[0];K4_C2_B1_A1=a2b[1];K4_C2_B1_A2=a2b[2];K4_C2_B1_A3=a2b[3];K4_C2_B1_A4=a2b[4];K4_C2_B1_A5=a2b[5];K4_C2_B1_A6=a2b[6];K4_C2_B1_A7=a2b[7];K4_C2_B1_A8=a2b[8];K4_C2_B1_A9=a2b[9];K4_C2_B1_A10=a2b[10];K4_C2_B1_D1=Db[1];K4_C2_B1_D2=Db[2];K4_C2_B1_D3=Db[3];K4_C2_B1_D4=Db[4];K4_C2_B1_D5=Db[5];K4_C2_B1_D6=Db[6];K4_C2_B1_D7=Db[7];K4_C2_B1_D8=Db[8];K4_C2_B1_D9=Db[9];K4_C2_B1_D10=Db[10];K4_C2_B1_D11=Db[11];break;
case 10: K4_C2_B2_A0=a2b[0];K4_C2_B2_A1=a2b[1];K4_C2_B2_A2=a2b[2];K4_C2_B2_A3=a2b[3];K4_C2_B2_A4=a2b[4];K4_C2_B2_A5=a2b[5];K4_C2_B2_A6=a2b[6];K4_C2_B2_A7=a2b[7];K4_C2_B2_A8=a2b[8];K4_C2_B2_A9=a2b[9];K4_C2_B2_A10=a2b[10];K4_C2_B2_D1=Db[1];K4_C2_B2_D2=Db[2];K4_C2_B2_D3=Db[3];K4_C2_B2_D4=Db[4];K4_C2_B2_D5=Db[5];K4_C2_B2_D6=Db[6];K4_C2_B2_D7=Db[7];K4_C2_B2_D8=Db[8];K4_C2_B2_D9=Db[9];K4_C2_B2_D10=Db[10];K4_C2_B2_D11=Db[11];break;
case 11: K4_C2_B3_A0=a2b[0];K4_C2_B3_A1=a2b[1];K4_C2_B3_A2=a2b[2];K4_C2_B3_A3=a2b[3];K4_C2_B3_A4=a2b[4];K4_C2_B3_A5=a2b[5];K4_C2_B3_A6=a2b[6];K4_C2_B3_A7=a2b[7];K4_C2_B3_A8=a2b[8];K4_C2_B3_A9=a2b[9];K4_C2_B3_A10=a2b[10];K4_C2_B3_D1=Db[1];K4_C2_B3_D2=Db[2];K4_C2_B3_D3=Db[3];K4_C2_B3_D4=Db[4];K4_C2_B3_D5=Db[5];K4_C2_B3_D6=Db[6];K4_C2_B3_D7=Db[7];K4_C2_B3_D8=Db[8];K4_C2_B3_D9=Db[9];K4_C2_B3_D10=Db[10];K4_C2_B3_D11=Db[11];break;
default: break;
}
}

NOINLINE void phase_P1_P2_build_k4(void) {
p12_scratch_t *scr=&OFF_SCRATCH.p12;
u32 a4=CORE_A4,a5=CORE_A5,e8=CORE_E8,e7b=E7_BASE,c6b=C_E6_BASE,s1e9=off_S(CORE_E9,1);
for (u32 i=0u;i < 24u * 2048u;i++) { scr->pkw[i]=0ULL;}
for (u32 i=0u;i < 256u;i++) { scr->sc[i]=0u;scr->span_kap[i]=0u;scr->span_tier[i]=0u;scr->k11_rank[i]=0u;}
u32 fm=~R2_MASK_R,sub=0u,nhi=0u,nk11=0u,a3,c6,kap;
do {
if (p1_eval_e7(R2_VAL_R | sub,s1e9,&a3,&c6,&kap) > 0) {
u32 hi19=(kap >> 11) & 0x7ffffu,k=0u;
while (k < nhi && scr->hi_v[k] != hi19) { k++;}
if (k == nhi && nhi < 64u) { scr->hi_v[nhi]=hi19;scr->hi_c[nhi]=0u;nhi++;}
if (k < nhi) { scr->hi_c[k]++;}
}
sub=(sub - fm) & fm;
} while (sub != 0u);
u32 best_pair_w=0u;HI19_0_R=0u;HI19_1_R=0u;
for (u32 i=0u;i < nhi;i++) {
u32 h0=scr->hi_v[i];if (!((h0 >> 3) & 1u) || scr->hi_c[i] != 1024u) { continue;}
u32 h1=h0 ^ 8u,has1=0u;
for (u32 j=0u;j < nhi;j++) { if (scr->hi_v[j] == h1 && scr->hi_c[j] == 1024u) { has1=1u;break;} }
if (!has1) { continue;}
for (u32 k=0u;k < 8192u;k++) { scr->fib_key[k]=0xffffffffu;scr->fib_wt[k]=0u;}
u32 mw=0u,mf=0u,nseen=0u;sub=0u;
do {
u32 e7=R2_VAL_R | sub;int tr=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);
if (tr > 0) {
u32 hi19=(kap >> 11) & 0x7ffffu;
if ((hi19 == h0 || hi19 == h1) && ((nseen++ & 7u) == 0u)) { p12_fib_probe(scr,a4,a3,e8,e7,c6,(tr == 1) ? 2u : 1u,256u,&mw,&mf);}
}
sub=(sub - fm) & fm;
} while (sub != 0u);
if (mw > best_pair_w) { best_pair_w=mw;HI19_0_R=h0;HI19_1_R=h1;}
}
sub=0u;
do {
u32 e7=R2_VAL_R | sub;int tier=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);
if (tier > 0) {
u32 hi19=(kap >> 11) & 0x7ffffu;
if (hi19 == HI19_0_R || hi19 == HI19_1_R) {
u32 si=kap_to_t2_idx_off(kap),k11=kap & 0x7ffu,kr=0u;
while (kr < nk11 && scr->k11_vals[kr] != k11) { kr++;}
if (kr == nk11 && nk11 < 24u) { scr->k11_vals[nk11++]=k11;}
scr->span_kap[si]=kap;scr->span_tier[si]=(u8)tier;scr->k11_rank[si]=(u8)kr;
if (scr->sc[si] < 16u) { scr->tmp[si][scr->sc[si]++]=((u64)e7 << 32) | (u64)a3;}
}
}
sub=(sub - fm) & fm;
} while (sub != 0u);

for (u32 i=0u;i < 8192u;i++) { scr->fib_key[i]=0xffffffffu;scr->fib_wt[i]=0u;}
u32 best_mode=0u,best_mw=0u;
for (u32 si=0u;si < 256u;si++) {
u32 c=scr->sc[si],wm=(scr->span_tier[si] == 1u) ? 2u : 1u;
for (u32 q=0u;q < c;q++) {
a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
p12_fib_probe(scr,a4,a3,e8,e7,c6,wm,64u,&best_mw,&best_mode);
}
}
for (u32 k=0u;k < 135u;k++) {
u32 fib0=(best_mode + (k - 67u) * 32u) & 0x3fffffffu;u64 wtot=0ULL;
for (u32 si=0u;si < 256u;si++) {
u32 c=scr->sc[si];if (c == 0u) { continue;} u64 wm=(scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
for (u32 q=0u;q < c;q++) {
a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
wtot += (p2_dp33(a4,a3,c6,e8,e7,fib0,scr->dp) + p2_dp33(a4,a3,c6,e8,e7,fib0 | 0xc0000000u,scr->dp)) * wm;
}
}
scr->f135[k]=fib0;scr->w135[k]=wtot;scr->ord[k]=k;
}
for (u32 i=1u;i < 135u;i++) {
u32 ki=scr->ord[i],j=i;u64 kw=scr->w135[ki];
while (j > 0u && (scr->w135[scr->ord[j-1u]] < kw || (scr->w135[scr->ord[j-1u]] == kw && scr->f135[scr->ord[j-1u]] > scr->f135[ki]))) { scr->ord[j]=scr->ord[j-1u];j--;}
scr->ord[j]=ki;
}
u32 top3[3]={ scr->f135[scr->ord[0]],scr->f135[scr->ord[1]],scr->f135[scr->ord[2]] };
F0_0_R=top3[0];F0_1_R=top3[1];F0_2_R=top3[2];

K4_C2_B3_VMASK=u256_zero();
for (u32 ci=0u;ci < 3u;ci++) {
u32 fib0=top3[ci],np=0u;
for (u32 si=0u;si < 256u;si++) {
u32 c=scr->sc[si];if (c == 0u) { continue;}
u32 k11=scr->span_kap[si] & 0x7ffu,kr=scr->k11_rank[si];u64 wm=(scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
for (u32 q=0u;q < c;q++) {
a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
for (u32 fi=0u;fi < 2u;fi++) {
u32 fib=fib0 | (fi ? 0xc0000000u : 0u);
if (p2_dp33(a4,a3,c6,e8,e7,fib,scr->dp) == 0ULL) { continue;}
u32 (*cf)[4]=scr->fwd,(*nf)[4]=scr->nfwd;
for (int i=0;i < 4;i++) { cf[0][i]=0u;} cf[0][0]=1u;
for (int b=0;b < 11;b++) {
int lim=1 << b;
for (int a2=0;a2 < lim * 2;a2++) { for (int st=0;st < 4;st++) { nf[a2][st]=0u;} }
int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
for (int a2=0;a2 < lim;a2++) { for (int st=0;st < 4;st++) {
u32 cvv=cf[a2][st];if (cvv == 0u) { continue;}
for (int v=0;v < 2;v++) { int s6=v + bc6 + (st>>1),d=(v?m1:m0)-(be8?be7:(s6&1))-(st&1);if ((d&1)==bf) { nf[a2|(v<<b)][((s6>>1)<<1)|(d<0)] += cvv;} }
} }
u32 (*swp)[4]=cf;cf=nf;nf=swp;
}
for (u32 a2=0u;a2 < 2048u;a2++) {
u64 addv=0ULL;for (int st=0;st < 4;st++) { if (cf[a2][st] && scr->dp[11][st]) { addv += (u64)cf[a2][st] * scr->dp[11][st] * wm;} }
if (addv != 0ULL) { u32 idx=(kr << 11) | a2,pk=(k11 << 11) | a2;if (scr->pkw[idx] == 0ULL && np < 4096u) { scr->pkl[np].pk=pk;scr->pkl[np].pad=idx;np++;} scr->pkw[idx] += addv;}
}
}
}
}
for (u32 i=0u;i < np;i++) { scr->pkl[i].w=scr->pkw[scr->pkl[i].pad];scr->pkw[scr->pkl[i].pad]=0ULL;}
for (u32 i=1u;i < np;i++) { pkw_t key=scr->pkl[i];u32 j=i;while (j > 0u && (scr->pkl[j-1u].w < key.w || (scr->pkl[j-1u].w == key.w && scr->pkl[j-1u].pk > key.pk))) { scr->pkl[j]=scr->pkl[j-1u];j--;} scr->pkl[j]=key;}
for (u32 bi=0u;bi < 4u;bi++) {
u32 st=bi * 256u,en=(st + 256u < np) ? (st + 256u) : np;
u256_t a2b[11],Db[12];
for (u32 b=0u;b < 11u;b++) { a2b[b]=u256_zero();}
for (u32 b=0u;b < 12u;b++) { Db[b]=u256_zero();}
for (u32 ln=0u;ln < 256u;ln++) {
u32 src=(st + ln < en) ? (st + ln) : st;
u32 pk=scr->pkl[src].pk,a2=pk & 0x7ffu,k11=pk >> 11,nk=(~k11) & 0x7ffu,D=a2 + nk + 1u;
for (u32 b=0u;b < 11u;b++) { if ((a2 >> b) & 1u) { off_u256_setbit(&a2b[b],ln);} }
for (u32 b=1u;b < 12u;b++) { if ((D >> b) & 1u)  { off_u256_setbit(&Db[b],ln);} }
if (ci == 2u && bi == 3u && st + ln < en) { off_u256_setbit(&K4_C2_B3_VMASK,ln);}
}
p2_commit_k4_blk(ci * 4u + bi,a2b,Db);
}
}
}
/* ============================================================================
* ONLINE ENGINE (P4) — 100% ZERO POINTERS,ZERO ARRAYS,0-STACK-SPILL/0-PUSH FIXED .BSS!
* ============================================================================ */
static const u256_t VZ_C={ .v={ 0ULL,0ULL,0ULL,0ULL } },VO_C={ .v={ ~0ULL,~0ULL,~0ULL,~0ULL } };
#define VZ VZ_C.v
#define VO VO_C.v
ALWAYS_INLINE u256_v vn(u256_v a) { return ~a;}
ALWAYS_INLINE u256_v vx(u256_v a,u256_v b) { return a ^ b;}
ALWAYS_INLINE u256_v vxn(u256_v a,u256_v b) { return ~(a ^ b);}
ALWAYS_INLINE u256_v va(u256_v a,u256_v b) { return a & b;}
ALWAYS_INLINE u256_v vo(u256_v a,u256_v b) { return a | b;}
ALWAYS_INLINE u256_v vd(u256_v a,u256_v b) { return ~((~a) & (~b));}
static volatile u256_v V_FA_A,V_FA_P,V_CT0,V_CT1,V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29,V30,V31,V32,V33,V34,V35,V36,V37,V38,V39,V40,V41,V42,V43,V44,V45,V46,V47,V48,V49,V50,V51,V52,V53,V54,V55,V56,V57,V58,V59,V60,V61,V62,V63,V64,V65,V66,V67,V68,V69,V70,V71,V72,V73,V74,V75,V76,V77,V78,V79,V80,V81,V82,V83,V84,V85,V86,V87,V88,V89,V90,V91,V92,V93,V94,V95,V96,V97,V98,V99,V100,V101,V102,V103,V104,V105,V106,V107,V108,V109,V110,V111,V112,V113,V114,V115,V116,V117,V118,V119,V120,V121,V122,V123,V124,V125,V126,V127,V128,V129,V130,V131,V132,V133,V134,V135,V136,V137,V138,V139,V140,V141,V142,V143,V144,V145,V146,V147,V148,V149,V150,V151,V152,V153,V154,V155,V156,V157,V158,V159,V160,V161,V162,V163,V164,V165,V166,V167,V168,V169,V170,V171,V172;
static volatile u1 B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,B10,B11,B12,B13,B14,B15,B16,B17,B18,B19,B20,B21,B22,B23,B24,B25,B26,B27,B28,B29,B30,B31,B32,B33,B34,B35,B36,B37,B38,B39,B40,B41,B42,B43,B44,B45,B46,B47,B48,B49,B50,B51,B52,B53,B54,B55,B56,B57,B58,B59,B60,B61,B62,B63,B64,B65,B66,B67,B68,B69,B70,B71,B72,B73,B74,B75,B76,B77,B78,B79,B80,SRY_B0,SRY_B1,SRY_B2,SRY_B3,SRY_B4,SRY_B5,SRY_B6,SRY_B7,SRY_B8,SRY_B9,SRY_B10,SRY_B11,SRY_B12,SRY_B13,SRY_B14,SRY_B15,SRY_B16,SRY_B17,SRY_B18,SRY_B19,SRY_B20,SRY_B21,SRY_B22,SRY_B23,SRY_B24,SRY_B25,SRY_B26,SRY_B27,SRY_B28,SRY_B29,SRY_B30,SRY_B31,SRY_B32,SRY_B33,SRY_B34,Y0,Y1,Y2,Y3,Y4,Y5,Y6,Y7,Y8,Y9,Y10,Y11,Y12,Y13,Y14,Y15,Y16,Y17,Y18,Y19,Y20,Y21,Y22,Y23,Y24;
static u256_t C39_CV_IN0,C39_CV_IN1,C39_CV_OUT,C39_VER_CVW,C39_VER_M07,C39_VER_M815,C39_VER_OUT,S2S_HMASK,TV_CVW,TV_M07,TV_MX8,TV_MY8,TV_DX,TV_DY,HTC_M0,HTC_M1,HTC_M2,HTC_M3;
static volatile u32 C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15;
static volatile u64 S1_BM0,S1_BM1,S1_BM2,S1_BM3;
static volatile u32 S1_C9A,S1_NC01,S1_CX0CA1,S1_C45_ARG,S1_W,S0_REM,S0_CW0,S0_C01,S0_CA1,S0_C45,DL_F0,S0_G16_W14,S0_G17_W15;
static volatile u32 TV_A0,TV_A1,TV_A2,TV_A3,TV_CV0,TV_CV1,TV_CV2,TV_CV3,TV_CV4,TV_CV5,TV_CV6,TV_CV7;
static volatile u32 TV_E0,TV_E1,TV_E2,TV_E3,TV_E4,TV_E5,TV_E6,TV_E7,TV_M0,TV_M1,TV_M2,TV_M3,TV_M4,TV_M5,TV_M6,TV_M7,TV_M8,TV_M9,TV_M10,TV_M11;
static volatile u8 PK_Y0,PK_Y1,PK_Y2,PK_Y3;
static volatile u16 PK_H0,PK_H1;
#define PACK8_SEQ(DST,B0,B1,B2,B3,B4,B5,B6,B7) do { \
DST=(u8)(B0);DST=or8(DST,(u8)((u8)(B1)<<1u));DST=or8(DST,(u8)((u8)(B2)<<2u));DST=or8(DST,(u8)((u8)(B3)<<3u));\
DST=or8(DST,(u8)((u8)(B4)<<4u));DST=or8(DST,(u8)((u8)(B5)<<5u));DST=or8(DST,(u8)((u8)(B6)<<6u));DST=or8(DST,(u8)((u8)(B7)<<7u));\
} while (0)
static volatile u32 S3_Y,S3_CN2CW2,S3_S0Y,S3_A2E6,S3_CW2,S3_CN2,S3_FIB,S3_A0S,S3_A1,S3_A2,S3_KP,S3_B1,S3_B2,S3_B5,S3_B7,S3_B9,S3_B14,S3_W7B,S3_W9B,S3_WBASE,S3_T0,S3_T1,S3_TV,S3_W11,S3_A3,S3_E7,S3_E6,S3_E4,S3_E5,S3_W8,S3_W1M,S3_WTM,S3_W18;
static volatile u32 S2S_HI19,S2S_CW2,S2S_CN2,S2S_FIB,S2S_A0S,S2S_A1,HTC_F0,HTC_U,HTC_A0S,HTC_E0S,HTC_S0A,HTC_MJA,HTC_S1E,HTC_CHE,HTC_XV,HTC_X32,HTC_DF32,HTC_A1,HTC_E1,HTC_FIB,HTC_CW2,HTC_CN2,HTC_C2H,HTC_R0_0,HTC_R0_1,HTC_DL_0,HTC_DL_1;
static volatile u32 S2P_CW2,S2P_CN2,EV2_R7,EV2_R0_0,EV2_R0_1,EV2_DL_0,S15_F0,RU4_C0,RU4_C1;
static volatile u32 S1P_CV5,S1P_C0X1,S1P_C0A1,S1P_C4X5,S1P_CE0,S1P_C9,S1P_CX0,EV2S_u14,EV2S_o,EV2S_r12iv,EV2S_r13iv,EV2S_SC,SRY_K11,SRY_R,SRY_OUT;
static volatile int S0_RC,S1_RC,FL_RC,DL_RC,S2S_RC,HTC_RC,S3_TR,S3_RC;
static volatile u64 DL_ANY,DL_Y0,DL_Y1,DL_Y2,DL_Y3,DL_Y4,DL_Y5,DL_Y6,DL_Y7,DL_Y8,DL_Y9,DL_Y10,DL_Y11,DL_Y12,DL_Y13,DL_Y14,DL_Y15,DL_Y16,DL_Y17,DL_Y18,DL_Y19,DL_Y20,DL_Y21,DL_Y22,DL_Y23,DL_Y24;
static volatile u64 DL_M0,DL_M1,DL_M2,DL_M3,DL_M4,DL_M5,DL_M6,DL_M7,DL_M8,DL_M9,DL_M10,DL_M11,DL_M12,DL_M13,DL_M14,DL_M15;
static volatile u64 DL_A0,DL_A1,DL_A2,DL_A3,DL_A4,DL_A5,DL_A6,DL_A7,DL_A8,DL_A9,DL_A10,DL_C0,DL_C1,DL_C2,S2S_HM;
static volatile u16 S2S_NQ,DL_U4M,DL_A0IDX,HTC_A0IDX,S2S_HQ,S2S_L4,S2S_A2LO,S2S_DLO,S0_SH,SRY_NK,SRY_ULO,SRY_ZF,SRY_ZLO,S2S_QA0,S2S_QA1,S2S_QA2,S2S_QA3,S2S_QA4,S2S_QA5,S2S_QA6,S2S_QA7,S2S_QA8,S2S_QA9,S2S_QA10,S2S_QD1,S2S_QD2,S2S_QD3,S2S_QD4,S2S_QD5,S2S_QD6,S2S_QD7,S2S_QD8,S2S_QD9,S2S_QD10,S2S_QD11;
static volatile u8 S2S_L8M,S2S_BA0,S2S_BA1,S2S_BA2,S2S_BA3,S2S_BA4,S2S_BA5,S2S_BA6,S2S_BA7,S2S_BA8,S2S_BA9,S2S_BA10,S2S_BD1,S2S_BD2,S2S_BD3,S2S_BD4,S2S_BD5,S2S_BD6,S2S_BD7,S2S_BD8,S2S_BD9,S2S_BD10,S2S_BD11,S1P_S9S,S1P_LO7,S1P_HI5,S1_C9LO6,S1_CE0LO6,S1_AF,S1_EF,S1_A0L0,S1_A0L1,S1_A0L2,S1_A0L3,S1_A0L4,S1_A0L5,S1_A0L6,S1_A0L7;
static volatile u8 S1_E0L0,S1_E0L1,S1_E0L2,S1_E0L3,S1_E0L4,S1_E0L5,S1_E0L6,S1_E0L7,S1_X5,S1_A5,S1_45,S1_V5,S1_K20,S1_SL2,S1_BI,S0_A9B,S1_TSC0,S1_TSC1,S1_TSC2,S1_TSC3;
static volatile u8 S3_W1_LO,S3_W1_HI,S3_W1I,S3_TI,S3_I18,S3_I22,DL_I,DL_CVACTM1,DL_U4,DL_CVSL,DL_CVTAG,HTC_CVTAG,HTC_CAT4,HTC_C2_1,S2S_CVTAG,S3_CVTAG,TV_TR,TV_CVTAG,EV2_CAT;
static volatile u1 BP_SL0,BP_SL1,BP_SL2,S1P_SLW,S1P_P9,S1P_A9E,S1P_P18,S1P_PG,S1_C9B6,S1_CE0B6,S1_C6,S1_E6,S1_TC0,S1_TE0,S1_TC1,S1_TE1,S1_TC2,S1_TE2,S1_TC3,S1_TE3,S1_TC4,S1_TE4,S1_TC5,S1_TE5,S1_TC6,S1_TE6,S1_TC7,S1_TE7,S1_HI,RU4_T0,RU4_T1,S1_LASTCV,S1_BI0,S1_BI1,S1_BI2,RU4_OK0,RU4_OK1,HTC_WHICH,TV_HIT,EV2_ISHI,S2S_U14,SRY_C11,S2S_L4B0,S2S_L4B1,S2S_L4B2,S2S_L4B3;
ALWAYS_INLINE u256_t compress39_online_body(u256_t cvw,u256_t m07,u256_t m815) {
u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32);
u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32);
C39_W0=(u32)m07.w0;C39_W1=(u32)(m07.w0>>32);C39_W2=(u32)m07.w1;C39_W3=(u32)(m07.w1>>32);
C39_W4=(u32)m07.w2;C39_W5=(u32)(m07.w2>>32);C39_W6=(u32)m07.w3;C39_W7=(u32)(m07.w3>>32);
C39_W8=(u32)m815.w0;C39_W9=(u32)(m815.w0>>32);C39_W10=(u32)m815.w1;C39_W11=(u32)(m815.w1>>32);
C39_W12=(u32)m815.w2;C39_W13=(u32)(m815.w2>>32);C39_W14=(u32)m815.w3;C39_W15=(u32)(m815.w3>>32);
C39_STEP(0x428a2f98u,C39_W0);C39_STEP(0x71374491u,C39_W1);C39_STEP(0xb5c0fbcfu,C39_W2);C39_STEP(0xe9b5dba5u,C39_W3);
C39_STEP(0x3956c25bu,C39_W4);C39_STEP(0x59f111f1u,C39_W5);C39_STEP(0x923f82a4u,C39_W6);C39_STEP(0xab1c5ed5u,C39_W7);
C39_STEP(0xd807aa98u,C39_W8);C39_STEP(0x12835b01u,C39_W9);C39_STEP(0x243185beu,C39_W10);C39_STEP(0x550c7dc3u,C39_W11);
C39_STEP(0x72be5d74u,C39_W12);C39_STEP(0x80deb1feu,C39_W13);C39_STEP(0x9bdc06a7u,C39_W14);C39_STEP(0xc19bf174u,C39_W15);
C39_STEP(0xe49b69c1u,C39_ADV(C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15));
C39_STEP(0xefbe4786u,C39_ADV(C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0));
C39_STEP(0x0fc19dc6u,C39_ADV(C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1));
C39_STEP(0x240ca1ccu,C39_ADV(C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2));
C39_STEP(0x2de92c6fu,C39_ADV(C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3));
C39_STEP(0x4a7484aau,C39_ADV(C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4));
C39_STEP(0x5cb0a9dcu,C39_ADV(C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5));
C39_STEP(0x76f988dau,C39_ADV(C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6));
C39_STEP(0x983e5152u,C39_ADV(C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7));
C39_STEP(0xa831c66du,C39_ADV(C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8));
C39_STEP(0xb00327c8u,C39_ADV(C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9));
C39_STEP(0xbf597fc7u,C39_ADV(C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10));
C39_STEP(0xc6e00bf3u,C39_ADV(C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11));
C39_STEP(0xd5a79147u,C39_ADV(C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12));
C39_STEP(0x06ca6351u,C39_ADV(C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13));
C39_STEP(0x14292967u,C39_ADV(C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14));
C39_STEP(0x27b70a85u,C39_ADV(C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15));
C39_STEP(0x2e1b2138u,C39_ADV(C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0));
C39_STEP(0x4d2c6dfcu,C39_ADV(C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1));
C39_STEP(0x53380d13u,C39_ADV(C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2));
C39_STEP(0x650a7354u,C39_ADV(C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3));
C39_STEP(0x766a0abbu,C39_ADV(C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4));
C39_STEP(0x81c2c92eu,C39_ADV(C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5));
return u256_mk4(
pk2((u32)cvw.w0 + a,(u32)(cvw.w0>>32) + b),
pk2((u32)cvw.w1 + c,(u32)(cvw.w1>>32) + d),
pk2((u32)cvw.w2 + e,(u32)(cvw.w2>>32) + f),
pk2((u32)cvw.w3 + g,(u32)(cvw.w3>>32) + h)
);
}
ALWAYS_INLINE void compress39_cv_reg(void) { C39_CV_OUT=compress39_online_body(IV_256,C39_CV_IN0,C39_CV_IN1);}
NOINLINE void compress39_ver_reg(void) { C39_VER_OUT=compress39_online_body(C39_VER_CVW,C39_VER_M07,C39_VER_M815);}
ALWAYS_INLINE u256_v s1_epil_1blk(u8 a0_lo,u8 T_sc,u256_v ab3,u256_v s1e3,u256_v x4,u256_v q01,u256_v e2,u256_v e3_0,u256_v e3_1) {
u256_v q,e3,c4,eq4;
if ((a0_lo>>4)&1u) { q=va(q01,vn(e2));e3=e3_1;} else { q=va(q01,e2);e3=e3_0;}
if ((a0_lo>>5)&1u) { if ((T_sc>>3)&1u) { q=va(q,vn(e3));c4=va(vn(ab3),s1e3);} else { q=va(q,e3);c4=vd(vn(ab3),s1e3);} }
else { if ((T_sc>>3)&1u) { q=va(q,e3);c4=va(ab3,s1e3);} else { q=va(q,vn(e3));c4=vd(ab3,s1e3);} }
if ((T_sc>>4)&1u) { eq4=vx(x4,c4);} else { eq4=vxn(x4,c4);}
return va(q,eq4);
}
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
NOINLINE void s1_v5_8blk(void) {
u256_v R4,R5,R6;
S1_C9LO6=(u8)(S1P_C9&0x3fu);S1_CE0LO6=(u8)(S1P_CE0&0x3fu);S1_C9B6=(u1)((S1P_C9>>6)&1u);S1_CE0B6=(u1)((S1P_CE0>>6)&1u);
V128=S1_CE0B6 ? VO : VZ;
if (S1_C9B6) {
V112=vn(NLANE_BIT_0.v);V114=NLANE_BIT_0.v;
if ((u1)((S1P_C9>>7)&1u)) { V116=vxn(NLANE_BIT_1.v,NLANE_BIT_0.v);V113=vd(NLANE_BIT_1.v,NLANE_BIT_0.v);V117=NLANE_BIT_1.v;V115=VO; }
else { V116=vx(NLANE_BIT_1.v,NLANE_BIT_0.v);V113=va(NLANE_BIT_1.v,NLANE_BIT_0.v);V117=vn(NLANE_BIT_1.v);V115=NLANE_BIT_1.v; }
} else {
V112=NLANE_BIT_0.v;V114=vn(NLANE_BIT_0.v);
if ((u1)((S1P_C9>>7)&1u)) { V116=vn(NLANE_BIT_1.v);V113=NLANE_BIT_1.v;V117=vxn(NLANE_BIT_1.v,NLANE_BIT_0.v);V115=vd(NLANE_BIT_1.v,NLANE_BIT_0.v); }
else { V116=NLANE_BIT_1.v;V113=VZ;V117=vx(NLANE_BIT_1.v,NLANE_BIT_0.v);V115=va(NLANE_BIT_1.v,NLANE_BIT_0.v); }
}
if ((u1)((S1P_C9>>8)&1u)) {
V118=vxn(NLANE_BIT_2.v,V113);V113=vd(NLANE_BIT_2.v,V113);V119=vxn(NLANE_BIT_2.v,V115);V115=vd(NLANE_BIT_2.v,V115);
} else {
V118=vx(NLANE_BIT_2.v,V113);V113=va(NLANE_BIT_2.v,V113);V119=vx(NLANE_BIT_2.v,V115);V115=va(NLANE_BIT_2.v,V115);
}
S1_HI=(u1)(add8(S1_C9LO6,S1_CE0LO6)>>6);
S1_AF=add8(S1_C9LO6,(0x39u));S1_A0L0=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L0,S1_CE0LO6);S1_E0L0=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC0=S1_C6;S1_TE0=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x31u));S1_A0L1=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L1,S1_CE0LO6);S1_E0L1=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC1=S1_C6;S1_TE1=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x29u));S1_A0L2=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L2,S1_CE0LO6);S1_E0L2=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC2=S1_C6;S1_TE2=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x21u));S1_A0L3=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L3,S1_CE0LO6);S1_E0L3=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC3=S1_C6;S1_TE3=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x19u));S1_A0L4=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L4,S1_CE0LO6);S1_E0L4=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC4=S1_C6;S1_TE4=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x11u));S1_A0L5=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L5,S1_CE0LO6);S1_E0L5=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC5=S1_C6;S1_TE5=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x09u));S1_A0L6=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L6,S1_CE0LO6);S1_E0L6=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC6=S1_C6;S1_TE6=x1(S1_C6,S1_E6);
S1_AF=add8(S1_C9LO6,(0x01u));S1_A0L7=and8(S1_AF,0x3fu);S1_C6=(u1)(S1_AF>>6);S1_EF=add8(S1_A0L7,S1_CE0LO6);S1_E0L7=and8(S1_EF,0x3fu);S1_E6=(u1)(S1_EF>>6);S1_TC7=S1_C6;S1_TE7=x1(S1_C6,S1_E6);
V1=V113;V5=V115;
if (S1_HI) { V20=V114;V127=V114;V29=V115;V23=V117;V24=V119; } else { V20=V112;V127=V112;V29=V113;V23=V116;V24=V118; }
if (x1(S1_CE0B6,S1_HI)) { V20=vn(V20);V21=V127; } else { V21=V128; }
V50=V113;V44=V116;V45=V118;
if (not1(S1_CE0B6)) { V41=V114;V42=V112; } else { V41=V112;V42=V128; }
V71=V115;V65=V117;V66=V119;
if (S1_CE0B6) { V62=V112;V63=V114; } else { V62=V114;V63=V128; }
if ((u1)((S1P_CE0>>7)&1u)) {
V25=vxn(V23,V21);V21=vd(V23,V21);V46=vxn(V44,V42);V42=vd(V44,V42);V67=vxn(V65,V63);V63=vd(V65,V63);
} else {
V25=vx(V23,V21);V21=va(V23,V21);V46=vx(V44,V42);V42=va(V44,V42);V67=vx(V65,V63);V63=va(V65,V63);
}
if ((u1)((S1P_CE0>>8)&1u)) {
V26=vxn(V24,V21);V21=vd(V24,V21);V47=vxn(V45,V42);V42=vd(V45,V42);V68=vxn(V66,V63);V63=vd(V66,V63);
} else {
V26=vx(V24,V21);V21=va(V24,V21);V47=vx(V45,V42);V42=va(V45,V42);V68=vx(V66,V63);V63=va(V66,V63);
}
if (!S1P_SLW || !S1P_A9E) {
S1_SL2=and8(S1P_S9S,3u);
if (S1_SL2 & 2u) { if (S1_SL2 & 1u) {
R4=vd(V29,V21);R5=vx(V29,V21);V27=vn(R5);V28=vn(R4);V22=R4;R4=vd(V50,V42);R5=vx(V50,V42);V48=vn(R5);V49=vn(R4);V43=R4;R4=vd(V71,V63);R5=vx(V71,V63);V69=vn(R5);V70=vn(R4);V64=R4;
} else {
R6=va(V29,V21);R5=vx(V29,V21);V27=R5;V28=vn(R6);V22=R6;R6=va(V50,V42);R5=vx(V50,V42);V48=R5;V49=vn(R6);V43=R6;R6=va(V71,V63);R5=vx(V71,V63);V69=R5;V70=vn(R6);V64=R6;
} } else { if (S1_SL2 & 1u) {
R4=vd(V29,V21);R5=vx(V29,V21);V27=vn(R5);V28=R4;V22=VZ;R4=vd(V50,V42);R5=vx(V50,V42);V48=vn(R5);V49=R4;V43=VZ;R4=vd(V71,V63);R5=vx(V71,V63);V69=vn(R5);V70=R4;V64=VZ;
} else {
R6=va(V29,V21);R5=vx(V29,V21);V27=R5;V28=R6;V22=VZ;R6=va(V50,V42);R5=vx(V50,V42);V48=R5;V49=R6;V43=VZ;R6=va(V71,V63);R5=vx(V71,V63);V69=R5;V70=R6;V64=VZ;
} }
if ((S1P_S9S>>2)&1u) { V20=vxn(V20,V22);V41=vxn(V41,V43);V62=vxn(V62,V64); }
else { V20=vx(V20,V22);V22=VZ;V41=vx(V41,V43);V43=VZ;V62=vx(V62,V64);V64=VZ; }
if ((S1P_S9S>>3)&1u) { V25=vxn(V25,V22);V46=vxn(V46,V43);V67=vxn(V67,V64); }
else { V25=vx(V25,V22);V22=VZ;V46=vx(V46,V43);V43=VZ;V67=vx(V67,V64);V64=VZ; }
if ((S1P_S9S>>4)&1u) { V21=VO;V42=VO;V63=VO; }
else { V21=V22;V42=V43;V63=V64; }
} else {
V4=vn(V1);V11=vn(V5);
if (S1_HI) { V23=V11; } else { V23=V4; }
V44=V4;V65=V11;
if ((u1)((S1P_CE0>>9)&1u)) { V27=vxn(V23,V21);V21=vd(V23,V21);V48=vxn(V44,V42);V42=vd(V44,V42);V69=vxn(V65,V63);V63=vd(V65,V63); }
else { V27=vx(V23,V21);V21=va(V23,V21);V48=vx(V44,V42);V42=va(V44,V42);V69=vx(V65,V63);V63=va(V65,V63); }
if ((u1)((S1P_CE0>>10)&1u)) { V28=vxn(V23,V21);V21=vd(V23,V21);V49=vxn(V44,V42);V42=vd(V44,V42);V70=vxn(V65,V63);V63=vd(V65,V63); }
else { V28=vx(V23,V21);V21=va(V23,V21);V49=vx(V44,V42);V42=va(V44,V42);V70=vx(V65,V63);V63=va(V65,V63); }
if ((u1)((S1P_CE0>>11)&1u)) { V22=vxn(V23,V21);V21=vd(V23,V21);V43=vxn(V44,V42);V42=vd(V44,V42);V64=vxn(V65,V63);V63=vd(V65,V63); }
else { V22=vx(V23,V21);V21=va(V23,V21);V43=vx(V44,V42);V42=va(V44,V42);V64=vx(V65,V63);V63=va(V65,V63); }
V20=vx(V20,V22);V41=vx(V41,V43);V62=vx(V62,V64);
if ((u1)((S1P_CE0>>12)&1u)) { V22=vxn(V23,V21);V21=vd(V23,V21);V43=vxn(V44,V42);V42=vd(V44,V42);V64=vxn(V65,V63);V63=vd(V65,V63); }
else { V22=vx(V23,V21);V21=va(V23,V21);V43=vx(V44,V42);V42=va(V44,V42);V64=vx(V65,V63);V63=va(V65,V63); }
V25=vx(V25,V22);V46=vx(V46,V43);V67=vx(V67,V64);
}
if (!S1P_SLW || !S1P_P9 || ((S1P_C9>>12)&1u)) {
if ((S1P_C9>>12)&1u) { if ((u1)((S1P_C9>>13)&1u)) { R4=NLANE_BIT_3.v;R5=VO; } else { R4=vn(NLANE_BIT_3.v);R5=NLANE_BIT_3.v; } }
else { if ((u1)((S1P_C9>>13)&1u)) { R4=vn(NLANE_BIT_3.v);R5=NLANE_BIT_3.v; } else { R4=NLANE_BIT_3.v;R5=VZ; } }
V6=R4;V12=R4;
if ((u1)((S1P_C9>>14)&1u)) { R4=vxn(NLANE_BIT_4.v,R5);R5=vd(NLANE_BIT_4.v,R5); } else { R4=vx(NLANE_BIT_4.v,R5);R5=va(NLANE_BIT_4.v,R5); }
V7=R4;V13=R4;
if ((u1)((S1P_C9>>15)&1u)) { R4=vxn(NLANE_BIT_5.v,R5);R5=vd(NLANE_BIT_5.v,R5); } else { R4=vx(NLANE_BIT_5.v,R5);R5=va(NLANE_BIT_5.v,R5); }
V8=R4;V14=R4;
if ((u1)((S1P_C9>>16)&1u)) { R4=vxn(NLANE_BIT_6.v,R5);R5=vd(NLANE_BIT_6.v,R5); } else { R4=vx(NLANE_BIT_6.v,R5);R5=va(NLANE_BIT_6.v,R5); }
V9=R4;V15=R4;
if ((u1)((S1P_C9>>17)&1u)) { R4=vxn(NLANE_BIT_7.v,R5);if (S1P_SLW) { R5=vd(NLANE_BIT_7.v,R5);} }
else { R4=vx(NLANE_BIT_7.v,R5);if (S1P_SLW) { R5=va(NLANE_BIT_7.v,R5);} }
V10=R4;V16=R4;if (S1P_SLW) { V1=R5;V5=R5; }
} else {
if ((u1)((S1P_C9>>13)&1u)) {
V6=vxn((NLANE_BIT_3.v),V1);V1=vd((NLANE_BIT_3.v),V1);V12=vxn((NLANE_BIT_3.v),V5);V5=vd((NLANE_BIT_3.v),V5);
} else {
V6=vx((NLANE_BIT_3.v),V1);V1=va((NLANE_BIT_3.v),V1);V12=vx((NLANE_BIT_3.v),V5);V5=va((NLANE_BIT_3.v),V5);
}
if ((u1)((S1P_C9>>14)&1u)) {
V7=vxn((NLANE_BIT_4.v),V1);V1=vd((NLANE_BIT_4.v),V1);V13=vxn((NLANE_BIT_4.v),V5);V5=vd((NLANE_BIT_4.v),V5);
} else {
V7=vx((NLANE_BIT_4.v),V1);V1=va((NLANE_BIT_4.v),V1);V13=vx((NLANE_BIT_4.v),V5);V5=va((NLANE_BIT_4.v),V5);
}
if ((u1)((S1P_C9>>15)&1u)) {
V8=vxn((NLANE_BIT_5.v),V1);V1=vd((NLANE_BIT_5.v),V1);V14=vxn((NLANE_BIT_5.v),V5);V5=vd((NLANE_BIT_5.v),V5);
} else {
V8=vx((NLANE_BIT_5.v),V1);V1=va((NLANE_BIT_5.v),V1);V14=vx((NLANE_BIT_5.v),V5);V5=va((NLANE_BIT_5.v),V5);
}
if ((u1)((S1P_C9>>16)&1u)) {
V9=vxn((NLANE_BIT_6.v),V1);V1=vd((NLANE_BIT_6.v),V1);V15=vxn((NLANE_BIT_6.v),V5);V5=vd((NLANE_BIT_6.v),V5);
} else {
V9=vx((NLANE_BIT_6.v),V1);V1=va((NLANE_BIT_6.v),V1);V15=vx((NLANE_BIT_6.v),V5);V5=va((NLANE_BIT_6.v),V5);
}
if ((u1)((S1P_C9>>17)&1u)) {
V10=vxn((NLANE_BIT_7.v),V1);V1=vd((NLANE_BIT_7.v),V1);V16=vxn((NLANE_BIT_7.v),V5);V5=vd((NLANE_BIT_7.v),V5);
} else {
V10=vx((NLANE_BIT_7.v),V1);V1=va((NLANE_BIT_7.v),V1);V16=vx((NLANE_BIT_7.v),V5);V5=va((NLANE_BIT_7.v),V5);
}
}
if (S1_HI) { V36=V12;V37=V13;V38=V14;V39=V15;V40=V16;V29=V5; } else { V36=V6;V37=V7;V38=V8;V39=V9;V40=V10;V29=V1; }
V57=V6;V58=V7;V59=V8;V60=V9;V61=V10;V50=V1;
V78=V12;V79=V13;V80=V14;V81=V15;V82=V16;V71=V5;
if ((u1)((S1P_CE0>>13)&1u)) {
V22=vxn(V36,V21);V21=vd(V36,V21);V43=vxn(V57,V42);V42=vd(V57,V42);V64=vxn(V78,V63);V63=vd(V78,V63);
} else {
V22=vx(V36,V21);V21=va(V36,V21);V43=vx(V57,V42);V42=va(V57,V42);V64=vx(V78,V63);V63=va(V78,V63);
}
V26=vx(V26,V22);V47=vx(V47,V43);V68=vx(V68,V64);
if ((u1)((S1P_CE0>>14)&1u)) {
V22=vxn(V37,V21);V21=vd(V37,V21);V43=vxn(V58,V42);V42=vd(V58,V42);V64=vxn(V79,V63);V63=vd(V79,V63);
} else {
V22=vx(V37,V21);V21=va(V37,V21);V43=vx(V58,V42);V42=va(V58,V42);V64=vx(V79,V63);V63=va(V79,V63);
}
V27=vx(V27,V22);V48=vx(V48,V43);V69=vx(V69,V64);
if ((u1)((S1P_CE0>>15)&1u)) {
V22=vxn(V38,V21);V21=vd(V38,V21);V43=vxn(V59,V42);V42=vd(V59,V42);V64=vxn(V80,V63);V63=vd(V80,V63);
} else {
V22=vx(V38,V21);V21=va(V38,V21);V43=vx(V59,V42);V42=va(V59,V42);V64=vx(V80,V63);V63=va(V80,V63);
}
V28=vx(V28,V22);V49=vx(V49,V43);V70=vx(V70,V64);
if (S1P_SLW && S1P_PG) {
if ((u1)((S1P_CE0>>16)&1u)) { V21=vd(V39,V21);V42=vd(V60,V42);V63=vd(V81,V63); }
else { V21=va(V39,V21);V42=va(V60,V42);V63=va(V81,V63); }
}
if (S1P_SLW && S1P_PG) {
if ((u1)((S1P_CE0>>17)&1u)) { V21=vd(V40,V21);V42=vd(V61,V42);V63=vd(V82,V63); }
else { V21=va(V40,V21);V42=va(V61,V42);V63=va(V82,V63); }
}
if (!S1P_SLW || !S1P_P9 || ((S1P_C9>>12)&1u)) {
V10=vx(V112,V10);V16=vn(V10);
} else {
V10=vx(V112,V10);V16=vx(V114,V16);
}
if (S1P_SLW && S1P_P18) {
if ((S1P_C9>>22)&1u) { V6=vxn(V6,V1);V12=vxn(V12,V5); }
else { V6=vx(V6,V1);V1=VZ;V12=vx(V12,V5);V5=VZ; }
if ((S1P_C9>>23)&1u) { V7=vxn(V7,V1);V13=vxn(V13,V5); }
else { V7=vx(V7,V1);V1=VZ;V13=vx(V13,V5);V5=VZ; }
if ((S1P_C9>>24)&1u) { V8=vxn(V8,V1);V14=vxn(V14,V5); }
else { V8=vx(V8,V1);V1=VZ;V14=vx(V14,V5);V5=VZ; }
if ((S1P_C9>>25)&1u) { V9=vxn(V9,V1);V15=vxn(V15,V5); }
else { V9=vx(V9,V1);V1=VZ;V15=vx(V15,V5);V5=VZ; }
if ((S1P_C9>>26)&1u) { V10=vxn(V10,V1);V16=vxn(V16,V5); }
else { V10=vx(V10,V1);V16=vx(V16,V5); }
} else {
if ((S1P_C9>>22)&1u) { V6=vn(V6);V12=vn(V12); }
if ((S1P_C9>>23)&1u) { V7=vn(V7);V13=vn(V13); }
if ((S1P_C9>>24)&1u) { V8=vn(V8);V14=vn(V14); }
if ((S1P_C9>>25)&1u) { V9=vn(V9);V15=vn(V15); }
if ((S1P_C9>>26)&1u) { V10=vn(V10);V16=vn(V16); }
}
if (S1P_SLW && S1P_PG) {
if ((u1)(S1P_LO7&1u)) { V22=vd(V29,V21);V43=vd(V50,V42);V64=vd(V71,V63); } else { V22=va(V29,V21);V43=va(V50,V42);V64=va(V71,V63); }
if ((S1P_HI5>>0)&1u) { V20=vxn(V20,V22);V41=vxn(V41,V43);V62=vxn(V62,V64); }
else { V20=vx(V20,V22);V22=VZ;V41=vx(V41,V43);V43=VZ;V62=vx(V62,V64);V64=VZ; }
if ((S1P_HI5>>1)&1u) { V25=vxn(V25,V22);V46=vxn(V46,V43);V67=vxn(V67,V64); }
else { V25=vx(V25,V22);V22=VZ;V46=vx(V46,V43);V43=VZ;V67=vx(V67,V64);V64=VZ; }
if ((S1P_HI5>>2)&1u) { V26=vxn(V26,V22);V47=vxn(V47,V43);V68=vxn(V68,V64); }
else { V26=vx(V26,V22);V22=VZ;V47=vx(V47,V43);V43=VZ;V68=vx(V68,V64);V64=VZ; }
if ((S1P_HI5>>3)&1u) { V27=vxn(V27,V22);V48=vxn(V48,V43);V69=vxn(V69,V64); }
else { V27=vx(V27,V22);V22=VZ;V48=vx(V48,V43);V43=VZ;V69=vx(V69,V64);V64=VZ; }
if ((S1P_HI5>>4)&1u) { V28=vxn(V28,V22);V49=vxn(V49,V43);V70=vxn(V70,V64); } else { V28=vx(V28,V22);V49=vx(V49,V43);V70=vx(V70,V64); }
} else {
if ((S1P_HI5>>0)&1u) { V20=vn(V20);V41=vn(V41);V62=vn(V62); }
if ((S1P_HI5>>1)&1u) { V25=vn(V25);V46=vn(V46);V67=vn(V67); }
if ((S1P_HI5>>2)&1u) { V26=vn(V26);V47=vn(V47);V68=vn(V68); }
if ((S1P_HI5>>3)&1u) { V27=vn(V27);V48=vn(V48);V69=vn(V69); }
if ((S1P_HI5>>4)&1u) { V28=vn(V28);V49=vn(V49);V70=vn(V70); }
}
if ((S1_A0L0>>2)&1u) { V6=vn(V6);V12=vn(V12); }
if (S1_HI) { V36=V12;V37=V13;V38=V14;V39=V15;V40=V16; } else { V36=V6;V37=V7;V38=V8;V39=V9;V40=V10; }
V57=V6;V58=V7;V59=V8;V60=V9;V61=V10;
V78=V12;V79=V13;V80=V14;V81=V15;V82=V16;
S1_X5=(u8)(S1P_C0X1&31u);S1_A5=(u8)(S1P_C0A1&31u);S1_45=(u8)(S1P_C4X5&31u);S1_V5=(u8)(S1P_CV5&31u);S1_K20=sub8(20u,(u8)(S1P_CX0&31u));
S1_TSC0=and8(sub8(add8(S1_K20,S1_A0L0),add8(xor8(S1_A5,and8(S1_A0L0,S1_X5)),xor8(S1_V5,and8(S1_E0L0,S1_45)))),31u);
S1_TSC1=and8(sub8(add8(S1_K20,S1_A0L1),add8(xor8(S1_A5,and8(S1_A0L1,S1_X5)),xor8(S1_V5,and8(S1_E0L1,S1_45)))),31u);
S1_TSC2=and8(sub8(add8(S1_K20,S1_A0L2),add8(xor8(S1_A5,and8(S1_A0L2,S1_X5)),xor8(S1_V5,and8(S1_E0L2,S1_45)))),31u);
S1_TSC3=and8(sub8(add8(S1_K20,S1_A0L3),add8(xor8(S1_A5,and8(S1_A0L3,S1_X5)),xor8(S1_V5,and8(S1_E0L3,S1_45)))),31u);
V30=vx(V36,V20);V32=vx(V37,V25);
V51=vx(V57,V41);V53=vx(V58,V46);
V72=vx(V78,V62);V74=vx(V79,V67);
if (S1_TSC0 & 1u) {
if ((S1_TSC0>>1)&1u) { /* keep EQ1 */ } else { V32=vn(V32);V53=vn(V53);V74=vn(V74); }
} else {
V30=vn(V30);V51=vn(V51);V72=vn(V72);
if ((S1_TSC0>>1)&1u) { V32=vx(V32,V36);V53=vx(V53,V57);V74=vx(V74,V78); } else { V32=vxn(V32,V36);V53=vxn(V53,V57);V74=vxn(V74,V78); }
}
V33=vx(V38,V26);V34=vx(V39,V27);V35=vx(V40,V28);
V54=vx(V59,V47);V55=vx(V60,V48);V56=vx(V61,V49);
V75=vx(V80,V68);V76=vx(V81,V69);V77=vx(V82,V70);
V83=va(V30,V32);V84=va(V30,vn(V32));V91=va(V51,V53);V92=va(V51,vn(V53));V99=va(V72,V74);V100=va(V72,vn(V74));
if ((S1_TSC0>>1)&1u) { V0=va(V37,V25);V2=va(vn(V37),V25);V19=va(V58,V46);V20=va(vn(V58),V46);V107=va(V79,V67);V108=va(vn(V79),V67); } else { V0=vd(V37,V25);V2=vd(vn(V37),V25);V19=vd(V58,V46);V20=vd(vn(V58),V46);V107=vd(V79,V67);V108=vd(vn(V79),V67); }
if ((S1_TSC0>>2)&1u) { V85=vx(V33,V0);V86=vx(V33,V2);V3=va(V38,V26);V4=va(vn(V38),V26);V93=vx(V54,V19);V94=vx(V54,V20);V21=va(V59,V47);V22=va(vn(V59),V47);V101=vx(V75,V107);V102=vx(V75,V108);V109=va(V80,V68);V110=va(vn(V80),V68); } else { V85=vxn(V33,V0);V86=vxn(V33,V2);V3=vd(V38,V26);V4=vd(vn(V38),V26);V93=vxn(V54,V19);V94=vxn(V54,V20);V21=vd(V59,V47);V22=vd(vn(V59),V47);V101=vxn(V75,V107);V102=vxn(V75,V108);V109=vd(V80,V68);V110=vd(vn(V80),V68); }
V87=vx(V34,V3);V88=vx(V34,V4);V95=vx(V55,V21);V96=vx(V55,V22);V103=vx(V76,V109);V104=vx(V76,V110);
if ((S1_A0L0>>3)&1u) { V113=V83;V83=V84;V84=V113;V113=V85;V85=V86;V86=V113;V113=V91;V91=V92;V92=V113;V113=V93;V93=V94;V94=V113;V113=V99;V99=V100;V100=V113;V113=V101;V101=V102;V102=V113; }
if (!S1_TE0) { V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88; } else { if (S1_TC0) { V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96; } }
S1_OUT_0.v=s1_epil_1blk(S1_A0L0,S1_TSC0,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE1) { V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88; } else { if (S1_TC1) { V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96; } }
S1_OUT_1.v=s1_epil_1blk(S1_A0L1,S1_TSC1,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE2) { V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88; } else { if (S1_TC2) { V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96; } }
S1_OUT_2.v=s1_epil_1blk(S1_A0L2,S1_TSC2,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE3) { V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88; } else { if (S1_TC3) { V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96; } }
S1_OUT_3.v=s1_epil_1blk(S1_A0L3,S1_TSC3,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE4) { V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88; } else { if (S1_TC4) { V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96; } }
S1_OUT_4.v=s1_epil_1blk(S1_A0L4,S1_TSC0,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE5) { V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88; } else { if (S1_TC5) { V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96; } }
S1_OUT_5.v=s1_epil_1blk(S1_A0L5,S1_TSC1,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE6) { V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88; } else { if (S1_TC6) { V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96; } }
S1_OUT_6.v=s1_epil_1blk(S1_A0L6,S1_TSC2,V89,V90,V111,V0,V2,V3,V4);
if (!S1_TE7) { V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88; } else { if (S1_TC7) { V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104; } else { V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96; } }
S1_OUT_7.v=s1_epil_1blk(S1_A0L7,S1_TSC3,V89,V90,V111,V0,V2,V3,V4);
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
/* v51_pad */
}
#define X(d,a,b) d=vx(a,b)
#define Xn(d,a,b) d=vxn(a,b)
#define A(d,a,b) d=va(a,b)
#define Al(d,a,b) d=va(vn(a),b)
#define Ar(d,a,b) d=va(a,vn(b))
#define An(d,a,b) d=va(vn(a),vn(b))
#define O(d,a,b) d=vo(a,b)
#define Ol(d,a,b) d=vo(vn(a),b)
#define Or(d,a,b) d=vo(a,vn(b))
#define On(d,a,b) d=vo(vn(a),vn(b))
ALWAYS_INLINE void s15_sub_f0_256(void) {
V0=BP_XV_0.v;if ((S15_F0>>5u)&1u) { V0=vn(V0);V25=V0;} else { V25=VZ;} S15_Y0.v=V0;
V1=BP_XV_1.v;if ((S15_F0>>6u)&1u) { V1=vxn(V1,V25);V25=vn(va(BP_XV_1.v,vn(V25)));} else { V1=vx(V1,V25);V25=va(vn(BP_XV_1.v),V25);} S15_Y1.v=V1;
V2=BP_XV_2.v;if ((S15_F0>>7u)&1u) { V2=vxn(V2,V25);V25=vn(va(BP_XV_2.v,vn(V25)));} else { V2=vx(V2,V25);V25=va(vn(BP_XV_2.v),V25);} S15_Y2.v=V2;
V3=BP_XV_3.v;if ((S15_F0>>8u)&1u) { V3=vxn(V3,V25);V25=vn(va(BP_XV_3.v,vn(V25)));} else { V3=vx(V3,V25);V25=va(vn(BP_XV_3.v),V25);} S15_Y3.v=V3;
V4=BP_XV_4.v;if ((S15_F0>>9u)&1u) { V4=vxn(V4,V25);V25=vn(va(BP_XV_4.v,vn(V25)));} else { V4=vx(V4,V25);V25=va(vn(BP_XV_4.v),V25);} S15_Y4.v=V4;
V5=BP_XV_5.v;if ((S15_F0>>10u)&1u) { V5=vxn(V5,V25);V25=vn(va(BP_XV_5.v,vn(V25)));} else { V5=vx(V5,V25);V25=va(vn(BP_XV_5.v),V25);} S15_Y5.v=V5;
V6=BP_XV_6.v;if ((S15_F0>>11u)&1u) { V6=vxn(V6,V25);V25=vn(va(BP_XV_6.v,vn(V25)));} else { V6=vx(V6,V25);V25=va(vn(BP_XV_6.v),V25);} S15_Y6.v=V6;
V7=BP_XV_7.v;if ((S15_F0>>12u)&1u) { V7=vxn(V7,V25);V25=vn(va(BP_XV_7.v,vn(V25)));} else { V7=vx(V7,V25);V25=va(vn(BP_XV_7.v),V25);} S15_Y7.v=V7;
V8=BP_XV_8.v;if ((S15_F0>>13u)&1u) { V8=vxn(V8,V25);V25=vn(va(BP_XV_8.v,vn(V25)));} else { V8=vx(V8,V25);V25=va(vn(BP_XV_8.v),V25);} S15_Y8.v=V8;
V9=BP_XV_9.v;if ((S15_F0>>14u)&1u) { V9=vxn(V9,V25);V25=vn(va(BP_XV_9.v,vn(V25)));} else { V9=vx(V9,V25);V25=va(vn(BP_XV_9.v),V25);} S15_Y9.v=V9;
V10=BP_XV_10.v;if ((S15_F0>>15u)&1u) { V10=vxn(V10,V25);V25=vn(va(BP_XV_10.v,vn(V25)));} else { V10=vx(V10,V25);V25=va(vn(BP_XV_10.v),V25);} S15_Y10.v=V10;
V11=BP_XV_11.v;if ((S15_F0>>16u)&1u) { V11=vxn(V11,V25);V25=vn(va(BP_XV_11.v,vn(V25)));} else { V11=vx(V11,V25);V25=va(vn(BP_XV_11.v),V25);} S15_Y11.v=V11;
V12=BP_XV_12.v;if ((S15_F0>>17u)&1u) { V12=vxn(V12,V25);V25=vn(va(BP_XV_12.v,vn(V25)));} else { V12=vx(V12,V25);V25=va(vn(BP_XV_12.v),V25);} S15_Y12.v=V12;
V13=BP_XV_13.v;if ((S15_F0>>18u)&1u) { V13=vxn(V13,V25);V25=vn(va(BP_XV_13.v,vn(V25)));} else { V13=vx(V13,V25);V25=va(vn(BP_XV_13.v),V25);} S15_Y13.v=V13;
V14=BP_XV_14.v;if ((S15_F0>>19u)&1u) { V14=vxn(V14,V25);V25=vn(va(BP_XV_14.v,vn(V25)));} else { V14=vx(V14,V25);V25=va(vn(BP_XV_14.v),V25);} S15_Y14.v=V14;
V15=BP_XV_15.v;if ((S15_F0>>20u)&1u) { V15=vxn(V15,V25);V25=vn(va(BP_XV_15.v,vn(V25)));} else { V15=vx(V15,V25);V25=va(vn(BP_XV_15.v),V25);} S15_Y15.v=V15;
V16=BP_XV_16.v;if ((S15_F0>>21u)&1u) { V16=vxn(V16,V25);V25=vn(va(BP_XV_16.v,vn(V25)));} else { V16=vx(V16,V25);V25=va(vn(BP_XV_16.v),V25);} S15_Y16.v=V16;
V17=BP_XV_17.v;if ((S15_F0>>22u)&1u) { V17=vxn(V17,V25);V25=vn(va(BP_XV_17.v,vn(V25)));} else { V17=vx(V17,V25);V25=va(vn(BP_XV_17.v),V25);} S15_Y17.v=V17;
V18=BP_XV_18.v;if ((S15_F0>>23u)&1u) { V18=vxn(V18,V25);V25=vn(va(BP_XV_18.v,vn(V25)));} else { V18=vx(V18,V25);V25=va(vn(BP_XV_18.v),V25);} S15_Y18.v=V18;
V19=BP_XV_19.v;if ((S15_F0>>24u)&1u) { V19=vxn(V19,V25);V25=vn(va(BP_XV_19.v,vn(V25)));} else { V19=vx(V19,V25);V25=va(vn(BP_XV_19.v),V25);} S15_Y19.v=V19;
V20=BP_XV_20.v;if ((S15_F0>>25u)&1u) { V20=vxn(V20,V25);V25=vn(va(BP_XV_20.v,vn(V25)));} else { V20=vx(V20,V25);V25=va(vn(BP_XV_20.v),V25);} S15_Y20.v=V20;
V21=BP_XV_21.v;if ((S15_F0>>26u)&1u) { V21=vxn(V21,V25);V25=vn(va(BP_XV_21.v,vn(V25)));} else { V21=vx(V21,V25);V25=va(vn(BP_XV_21.v),V25);} S15_Y21.v=V21;
V22=BP_XV_22.v;if ((S15_F0>>27u)&1u) { V22=vxn(V22,V25);V25=vn(va(BP_XV_22.v,vn(V25)));} else { V22=vx(V22,V25);V25=va(vn(BP_XV_22.v),V25);} S15_Y22.v=V22;
V23=BP_XV_23.v;if ((S15_F0>>28u)&1u) { V23=vxn(V23,V25);V25=vn(va(BP_XV_23.v,vn(V25)));} else { V23=vx(V23,V25);V25=va(vn(BP_XV_23.v),V25);} S15_Y23.v=V23;
if ((S15_F0>>29u)&1u) { V24=vxn(BP_XV_24.v,V25);} else { V24=vx(BP_XV_24.v,V25);} S15_Y24.v=V24;
}
ALWAYS_INLINE void s15_sub_m3_256(void) {
V25=vn(S15_Y0.v);S15_Y0.v=V25;
V1=vxn(S15_Y1.v,V25);V25=vn(va(S15_Y1.v,vn(V25)));S15_Y1.v=V1;
V2=vx(S15_Y2.v,V25);V25=va(vn(S15_Y2.v),V25);S15_Y2.v=V2;
V3=vx(S15_Y3.v,V25);V25=va(vn(S15_Y3.v),V25);S15_Y3.v=V3;
V4=vx(S15_Y4.v,V25);V25=va(vn(S15_Y4.v),V25);S15_Y4.v=V4;
V5=vx(S15_Y5.v,V25);V25=va(vn(S15_Y5.v),V25);S15_Y5.v=V5;
V6=vx(S15_Y6.v,V25);V25=va(vn(S15_Y6.v),V25);S15_Y6.v=V6;
V7=vx(S15_Y7.v,V25);V25=va(vn(S15_Y7.v),V25);S15_Y7.v=V7;
V8=vx(S15_Y8.v,V25);V25=va(vn(S15_Y8.v),V25);S15_Y8.v=V8;
V9=vx(S15_Y9.v,V25);V25=va(vn(S15_Y9.v),V25);S15_Y9.v=V9;
V10=vx(S15_Y10.v,V25);V25=va(vn(S15_Y10.v),V25);S15_Y10.v=V10;
V11=vx(S15_Y11.v,V25);V25=va(vn(S15_Y11.v),V25);S15_Y11.v=V11;
V12=vx(S15_Y12.v,V25);V25=va(vn(S15_Y12.v),V25);S15_Y12.v=V12;
V13=vx(S15_Y13.v,V25);V25=va(vn(S15_Y13.v),V25);S15_Y13.v=V13;
V14=vx(S15_Y14.v,V25);V25=va(vn(S15_Y14.v),V25);S15_Y14.v=V14;
V15=vx(S15_Y15.v,V25);V25=va(vn(S15_Y15.v),V25);S15_Y15.v=V15;
V16=vx(S15_Y16.v,V25);V25=va(vn(S15_Y16.v),V25);S15_Y16.v=V16;
V17=vx(S15_Y17.v,V25);V25=va(vn(S15_Y17.v),V25);S15_Y17.v=V17;
V18=vx(S15_Y18.v,V25);V25=va(vn(S15_Y18.v),V25);S15_Y18.v=V18;
V19=vx(S15_Y19.v,V25);V25=va(vn(S15_Y19.v),V25);S15_Y19.v=V19;
V20=vx(S15_Y20.v,V25);V25=va(vn(S15_Y20.v),V25);S15_Y20.v=V20;
V21=vx(S15_Y21.v,V25);V25=va(vn(S15_Y21.v),V25);S15_Y21.v=V21;
V22=vx(S15_Y22.v,V25);V25=va(vn(S15_Y22.v),V25);S15_Y22.v=V22;
V23=vx(S15_Y23.v,V25);V25=va(vn(S15_Y23.v),V25);S15_Y23.v=V23;
V24=vx(S15_Y24.v,V25);S15_Y24.v=V24;
}
ALWAYS_INLINE void s15_add_p1_256(void) {
V25=S15_Y0.v;S15_Y0.v=vn(V25);
V1=vx(S15_Y1.v,V25);V25=va(S15_Y1.v,V25);S15_Y1.v=V1;
V2=vx(S15_Y2.v,V25);V25=va(S15_Y2.v,V25);S15_Y2.v=V2;
V3=vx(S15_Y3.v,V25);V25=va(S15_Y3.v,V25);S15_Y3.v=V3;
V4=vx(S15_Y4.v,V25);V25=va(S15_Y4.v,V25);S15_Y4.v=V4;
V5=vx(S15_Y5.v,V25);V25=va(S15_Y5.v,V25);S15_Y5.v=V5;
V6=vx(S15_Y6.v,V25);V25=va(S15_Y6.v,V25);S15_Y6.v=V6;
V7=vx(S15_Y7.v,V25);V25=va(S15_Y7.v,V25);S15_Y7.v=V7;
V8=vx(S15_Y8.v,V25);V25=va(S15_Y8.v,V25);S15_Y8.v=V8;
V9=vx(S15_Y9.v,V25);V25=va(S15_Y9.v,V25);S15_Y9.v=V9;
V10=vx(S15_Y10.v,V25);V25=va(S15_Y10.v,V25);S15_Y10.v=V10;
V11=vx(S15_Y11.v,V25);V25=va(S15_Y11.v,V25);S15_Y11.v=V11;
V12=vx(S15_Y12.v,V25);V25=va(S15_Y12.v,V25);S15_Y12.v=V12;
V13=vx(S15_Y13.v,V25);V25=va(S15_Y13.v,V25);S15_Y13.v=V13;
V14=vx(S15_Y14.v,V25);V25=va(S15_Y14.v,V25);S15_Y14.v=V14;
V15=vx(S15_Y15.v,V25);V25=va(S15_Y15.v,V25);S15_Y15.v=V15;
V16=vx(S15_Y16.v,V25);V25=va(S15_Y16.v,V25);S15_Y16.v=V16;
V17=vx(S15_Y17.v,V25);V25=va(S15_Y17.v,V25);S15_Y17.v=V17;
V18=vx(S15_Y18.v,V25);V25=va(S15_Y18.v,V25);S15_Y18.v=V18;
V19=vx(S15_Y19.v,V25);V25=va(S15_Y19.v,V25);S15_Y19.v=V19;
V20=vx(S15_Y20.v,V25);V25=va(S15_Y20.v,V25);S15_Y20.v=V20;
V21=vx(S15_Y21.v,V25);V25=va(S15_Y21.v,V25);S15_Y21.v=V21;
V22=vx(S15_Y22.v,V25);V25=va(S15_Y22.v,V25);S15_Y22.v=V22;
V23=vx(S15_Y23.v,V25);V25=va(S15_Y23.v,V25);S15_Y23.v=V23;
V24=vx(S15_Y24.v,V25);S15_Y24.v=V24;
}
NOINLINE void s15_filter_256(void) {
V0=S15_Y0.v;
V1=S15_Y1.v;
V2=S15_Y2.v;
V3=S15_Y3.v;
V4=S15_Y4.v;
V5=S15_Y5.v;
V6=S15_Y6.v;
V7=S15_Y7.v;
V8=S15_Y8.v;
V9=S15_Y9.v;
V10=S15_Y10.v;
V11=S15_Y11.v;
V12=S15_Y12.v;
V13=S15_Y13.v;
V14=S15_Y14.v;
V15=S15_Y15.v;
V16=S15_Y16.v;
V17=S15_Y17.v;
V18=S15_Y18.v;
V19=S15_Y19.v;
V20=S15_Y20.v;
V21=S15_Y21.v;
V22=S15_Y22.v;
V23=S15_Y23.v;
V24=S15_Y24.v;
{
u256_v R0,R1;
X(V26,V21,V24);X(R0,V18,V26);X(V27,V1,R0);X(V28,V0,V27);An(V29,V28,V18);Ar(V30,V19,V29);X(V31,V7,V26);Al(V32,V7,V31);X(V33,V32,V30);X(R1,V29,V33);X(V34,V8,V20);X(R0,V26,V34);X(V35,V13,V19);X(V36,V35,R0);X(V35,V1,V36);X(R0,V35,R1);An(V37,R0,V13);X(V38,V1,V14);X(V39,V22,V38);X(V40,V0,V39);X(R1,V37,V40);X(V41,V22,V26);X(V42,V11,V41);A(R0,R1,V42);X(V43,V1,V4);An(V44,V43,V4);X(V45,V44,R0);X(V46,V29,V45);
X(V47,V11,V12);X(R1,V19,V47);X(V48,V9,R1);X(V49,V5,V48);X(V50,V22,V23);X(V51,V50,V49);X(V52,V51,V46);X(V53,V5,V26);X(R0,V8,V19);X(V54,V53,R0);X(V55,V32,V54);X(R1,V29,V55);X(V29,V5,V44);Ar(V56,R1,V29);X(V57,V37,V56);X(V58,V24,V38);X(V59,V6,V58);X(V60,V44,V59);X(V61,V60,V57);Ar(V62,V61,V52);X(V52,V62,V46);X(V46,V56,V52);X(V63,V37,V46);X(V64,V10,V48);X(V65,V8,V64);X(V66,V14,V65);X(R0,V6,V21);X(V67,V66,R0);
X(V68,V32,V67);X(V69,V68,V63);X(V70,V33,V57);X(R1,V14,V47);X(V47,V34,R1);X(V34,V2,V6);X(R0,V21,V34);X(V57,R0,V47);X(V71,V50,V57);X(R1,V71,V70);X(R0,V45,R1);Al(V45,R0,V69);X(V70,V45,V50);X(V72,V3,V34);X(V73,V64,V72);X(V74,V24,V73);X(R1,V74,V70);X(V75,V46,R1);X(R0,V15,V75);X(V46,V1,V41);X(V41,V0,V46);A(R1,V41,R0);X(V76,V33,V52);X(R0,V37,V76);X(V33,R1,R0);X(R1,V20,V66);X(V52,V2,V3);X(R0,V15,V52);
X(V66,V16,R0);X(R0,V53,V66);X(V77,R1,R0);X(R1,V45,V77);X(R0,R1,V33);Ar(R1,V1,V75);X(V33,R1,V69);X(R1,V2,V33);O(V33,R0,R1);X(R0,V45,V52);X(V45,V1,V3);Al(R1,V45,R0);X(V69,V3,V4);X(V78,V1,V69);X(R0,R1,V78);O(V79,V33,R0);X(V33,V24,V64);X(V80,V39,V33);X(V81,V23,V80);X(R1,V63,V81);X(V82,V5,V6);X(R0,V56,V82);Al(V56,R1,R0);X(V83,V6,V31);X(R1,V56,V83);Or(V56,V79,R1);X(R0,V8,V75);X(V75,V8,V32);
An(R1,R0,V75);X(V79,V8,V9);X(R0,V79,V61);X(V61,R1,R0);O(V84,V56,V61);X(V56,V63,V70);X(R1,V14,V72);X(V61,V48,R1);X(V48,V24,V61);X(R0,V48,V56);X(V63,V9,V10);X(R1,V62,V63);Al(V62,R0,R1);X(R0,V37,V62);X(V62,V10,V11);X(V70,V40,V62);X(R1,V70,R0);O(V85,V84,R1);X(V84,V1,V74);X(R0,V84,V56);X(R1,V14,V37);Ar(V37,R0,R1);X(V56,V15,V26);X(V86,V40,V56);X(R0,V37,V86);O(R1,V85,R0);X(V37,V65,V53);X(R0,V37,V76);
X(V53,V20,V30);A(V30,R0,V53);X(R0,V20,V30);Or(V30,R1,R0);Ar(V53,V28,V18);X(R1,V53,V35);Al(V28,V19,V53);X(V76,V32,V28);X(R0,V76,R1);Ar(V85,R0,V13);X(R1,V85,V40);Al(R0,R1,V42);Ar(V87,V43,V4);X(V43,V87,R0);X(V88,V53,V43);X(V89,V51,V88);X(R1,V53,V55);X(V53,V5,V87);An(V90,R1,V53);X(V91,V85,V90);X(V92,V87,V59);X(V93,V92,V91);An(V94,V93,V89);X(V89,V94,V88);X(V88,V90,V89);X(V95,V85,V88);X(V96,V68,V95);X(R0,V71,V43);
X(R1,V76,V91);X(V43,R1,R0);Al(V91,V43,V96);X(V43,V91,V50);X(R0,V88,V43);X(V88,V74,R0);X(R1,V15,V88);Al(R0,V41,R1);X(R1,V85,R0);X(R0,V91,R1);X(V97,V76,V89);X(R1,V97,R0);X(R0,V77,R1);Ar(R1,V1,V88);X(V76,V2,R1);X(R1,V96,V76);O(V76,R0,R1);X(R0,V91,V52);A(R1,V45,R0);X(R0,R1,V78);Or(R1,V76,R0);X(R0,V95,V81);X(V76,V90,V82);A(V81,R0,V76);X(R0,V81,V83);Or(V76,R1,R0);X(R1,V8,V88);An(R0,R1,V75);
X(R1,V79,V93);X(V81,R0,R1);Or(V88,V76,V81);X(V76,V95,V43);X(R0,V48,V76);X(R1,V94,V63);Al(V43,R0,R1);X(R0,V85,V43);X(R1,V70,R0);Or(R0,V88,R1);X(R1,V84,V76);X(V43,V14,V85);An(V76,R1,V43);X(R1,V76,V86);Or(V43,R0,R1);X(R0,V37,V97);X(R1,V20,V28);An(V28,R0,R1);X(R0,V20,V28);Or(R1,V43,R0);On(V28,V30,R1);X(V30,V0,V1);X(V43,V30,V36);Ar(V36,V27,V18);X(R0,V36,V43);Ar(V76,V19,V36);X(V81,V32,V76);X(R1,V81,R0);
An(V85,R1,V13);X(R0,V85,V39);Al(R1,R0,V42);X(V88,V4,V30);An(V89,V88,V4);X(V90,V89,R1);X(V91,V36,V90);X(V93,V51,V91);X(R0,V36,V55);X(V36,V5,V89);An(V94,R0,V36);X(V95,V94,V85);X(V96,V0,V59);X(V59,V89,V96);X(V97,V59,V95);Al(V98,V97,V93);X(V93,V98,V91);X(V91,V95,V93);X(V99,V68,V91);X(R1,V71,V90);X(R0,V81,V95);X(V90,R1,R0);Al(V95,V90,V99);X(R1,V95,V93);X(R0,V50,R1);X(V90,V94,R0);X(V100,V15,V74);X(R1,V90,V100);
Ar(R0,V46,R1);X(R1,V85,R0);X(R0,V95,V77);X(V101,V81,V93);X(V81,V101,R0);X(R0,V81,R1);X(R1,V90,V84);Ar(V81,V30,R1);X(V93,V1,V2);X(R1,V81,V93);X(V81,V99,R1);Ol(R1,R0,V81);X(R0,V95,V52);X(V81,V3,V30);Al(V95,V81,R0);X(V99,V30,V69);X(R0,V95,V99);O(V69,R1,R0);X(V95,V40,V33);X(V33,V23,V95);X(R1,V91,V33);X(R0,V94,V82);Al(V91,R1,R0);X(R1,V91,V83);Or(V91,V69,R1);X(V69,V72,V65);X(V65,V24,V69);X(R0,V65,V90);
An(R1,R0,V75);X(R0,R1,V97);X(R1,V79,R0);Or(V72,V91,R1);X(V91,V85,V90);X(R0,V48,V91);X(R1,V98,V63);Al(V90,R0,R1);X(V94,V39,V62);X(R0,V85,V94);X(R1,V90,R0);Or(V90,V72,R1);X(V72,V30,V74);X(R0,V72,V91);X(R1,V14,V85);Ar(V85,R0,R1);X(V91,V39,V56);X(R0,V85,V91);O(R1,V90,R0);X(R0,V37,V101);X(V56,V20,V76);A(V76,R0,V56);X(R0,V20,V76);Or(V56,R1,R0);An(V76,V27,V18);Al(V85,V19,V76);X(V90,V32,V85);X(R1,V43,V90);
X(R0,V76,R1);Ar(V32,R0,V13);X(R1,V32,V39);A(R0,R1,V42);Ar(V97,V88,V4);X(V88,V97,R0);X(V98,V76,V88);X(V101,V98,V51);X(R1,V76,V55);X(V55,V5,V97);Ar(V76,R1,V55);X(V102,V76,V32);X(V103,V97,V96);X(V96,V103,V102);A(V104,V96,V101);X(V101,V104,V98);X(V98,V102,V101);X(V105,V68,V98);X(R0,V102,V88);X(R1,V71,R0);X(R0,V90,R1);Al(V68,R0,V105);X(R1,V50,V101);X(R0,V68,R1);X(V88,V76,R0);X(R1,V88,V100);An(R0,V46,R1);X(V102,V90,V101);
X(R1,V68,V102);X(V90,V77,R1);X(R1,V32,V90);X(V90,R0,R1);X(R0,V88,V84);Ar(R1,V30,R0);X(R0,V105,V93);X(V101,R1,R0);Ol(R1,V90,V101);X(R0,V68,V52);A(V68,V81,R0);X(R0,V68,V99);Or(V68,R1,R0);X(R1,V98,V33);X(R0,V76,V82);A(V33,R1,R0);X(R1,V33,V83);Or(R0,V68,R1);X(R1,V65,V88);An(V33,R1,V75);X(R1,V33,V96);X(V33,V79,R1);O(V68,R0,V33);X(V33,V32,V88);X(R1,V48,V33);X(R0,V104,V63);Al(V75,R1,R0);X(R1,V75,V94);
X(R0,V32,R1);O(R1,V68,R0);X(R0,V72,V33);X(V33,V14,V32);An(V32,R0,V33);X(R0,V32,V91);Or(V32,R1,R0);X(R1,V37,V102);X(R0,V20,V85);An(V33,R1,R0);X(R1,V20,V33);Or(R0,V32,R1);On(V32,V56,R0);A(V33,V22,V23);X(R1,V33,V31);An(V56,V7,R1);X(V68,V33,V56);X(V75,V68,V35);X(V76,V33,V27);X(V85,V0,V76);Ar(V88,V85,V18);Ar(V90,V19,V88);X(R0,V90,V75);X(R1,V88,R0);Ar(V96,R1,V13);X(R0,V96,V40);X(V98,V33,V42);Al(R1,R0,V98);
X(V101,V87,R1);X(V102,V88,V101);X(V104,V23,V49);X(V105,V104,V102);X(V106,V54,V68);X(R0,V88,V106);Ar(V88,R0,V53);X(V107,V96,V88);X(R1,V92,V107);X(V108,V33,R1);A(V109,V108,V105);X(V105,V109,V102);X(V102,V88,V105);X(V110,V96,V102);X(V111,V56,V67);X(V112,V111,V110);X(V113,V23,V57);X(V57,V56,V113);X(R0,V57,V101);X(R1,V90,V107);X(V101,R0,R1);Al(V107,V101,V112);X(V101,V23,V33);X(R0,V107,V101);X(V114,V102,R0);X(V102,V74,V114);X(R1,V15,V102);X(V115,V33,V41);
Ar(R0,V115,R1);X(R1,V90,V105);X(V105,V37,V68);X(V68,V105,R1);X(V116,V14,V96);X(R1,V116,V68);X(V117,R0,R1);X(V118,V20,V66);X(R0,V118,V117);X(R1,V107,R0);A(R0,V1,V102);X(V66,V2,R0);X(R0,V112,V66);O(V66,R1,R0);X(R1,V107,V52);Al(R0,V45,R1);X(R1,R0,V78);Or(V107,V66,R1);X(V66,V64,V58);X(V58,V101,V66);X(R0,V58,V110);X(R1,V88,V82);A(V88,R0,R1);X(V110,V33,V83);X(R0,V88,V110);O(R1,V107,R0);X(R0,V8,V102);X(V88,V8,V56);
An(V56,R0,V88);X(R0,V56,V108);X(V56,V79,R0);O(V102,R1,V56);X(V56,V96,V114);X(R0,V48,V56);X(R1,V109,V63);Al(V107,R0,R1);X(R0,V96,V70);X(R1,V107,R0);Or(R0,V102,R1);X(R1,V84,V56);Ar(V56,R1,V116);X(V96,V33,V86);X(R1,V56,V96);O(V56,R0,R1);X(R0,V20,V90);Al(R1,V68,R0);X(R0,V20,R1);O(V68,V56,R0);An(V56,V85,V18);Al(V85,V19,V56);X(R1,V56,V85);X(R0,V75,R1);An(V90,R0,V13);X(R1,V90,V40);A(R0,R1,V98);X(V102,V44,R0);
X(V107,V56,V102);X(R1,V104,V107);X(R0,V56,V106);An(V56,R0,V29);X(V108,V90,V56);X(R0,V33,V60);X(V109,V108,R0);Al(V112,V109,R1);X(V114,V112,V107);X(V107,V56,V114);X(V116,V90,V107);X(V117,V111,V116);X(R0,V85,V57);X(R1,V108,R0);X(R0,V102,R1);Al(V102,R0,V117);X(R1,V102,V101);X(V108,R1,V107);X(V107,V74,V108);X(R0,V15,V107);An(V119,V115,R0);X(R1,V102,V118);X(R0,V114,V105);X(V114,V85,R0);X(V115,V14,V90);X(R0,V115,V114);X(V120,R0,R1);X(R1,V119,V120);
A(R0,V1,V107);X(V119,V2,V117);X(V117,R0,V119);O(R0,R1,V117);X(R1,V102,V52);A(V102,V45,R1);X(R1,V102,V78);O(V102,R0,R1);X(R0,V58,V116);X(R1,V56,V82);Al(V56,R0,R1);X(R0,V56,V110);O(R1,V102,R0);X(R0,V8,V107);An(V56,R0,V88);X(R0,V56,V109);X(V56,V79,R0);Or(V102,R1,V56);X(V56,V90,V108);X(R0,V48,V56);X(R1,V112,V63);Al(V107,R0,R1);X(R0,V107,V70);X(R1,V90,R0);O(R0,V102,R1);X(R1,V84,V56);An(V56,R1,V115);X(R1,V56,V96);
Or(V56,R0,R1);X(R0,V20,V85);Ar(R1,V114,R0);X(R0,V20,R1);O(R1,V56,R0);On(V56,V68,R1);X(R0,V23,V31);An(V68,V7,R0);X(V85,V23,V68);X(V90,V35,V85);X(V96,V23,V27);X(V102,V0,V96);An(V107,V102,V18);Ar(V108,V19,V107);X(R1,V107,V108);X(R0,V90,R1);An(V109,R0,V13);X(R1,V109,V40);X(V112,V23,V42);An(R0,R1,V112);X(V114,V87,R0);X(V115,V107,V114);X(V116,V51,V115);X(V117,V54,V85);X(R1,V107,V117);An(V107,R1,V53);X(V119,V109,V107);X(R0,V92,V119);
X(V120,V23,R0);Ar(V121,V120,V116);X(V116,V121,V115);X(V115,V116,V119);X(V122,V68,V67);X(V123,V122,V115);X(V124,V68,V71);X(R1,V108,V124);X(R0,V119,R1);X(R1,V114,R0);Al(V71,R1,V123);X(V114,V71,V116);X(R0,V22,V114);X(V119,V107,R0);X(V125,V74,V119);X(R1,V15,V125);X(V126,V23,V41);An(R0,V126,R1);X(R1,R0,V114);X(V114,V77,V85);X(R0,V114,R1);X(R1,V108,R0);X(R0,V109,R1);Ar(R1,V1,V125);X(V127,V2,V123);X(V123,R1,V127);O(R1,R0,V123);X(R0,V71,V52);
A(V71,V45,R0);X(R0,V71,V78);Or(V71,R1,R0);X(R1,V80,V115);X(R0,V107,V82);Al(V107,R1,R0);X(V115,V23,V83);X(R1,V107,V115);O(R0,V71,R1);X(R1,V8,V125);X(V71,V8,V68);Ar(V68,R1,V71);X(R1,V68,V79);X(V68,V120,R1);O(V107,R0,V68);X(V68,V109,V119);X(R1,V48,V68);X(R0,V121,V63);A(V119,R1,R0);X(R1,V119,V70);X(R0,V109,R1);Or(R1,V107,R0);X(R0,V84,V68);X(V68,V14,V109);Ar(V107,R0,V68);X(V68,V23,V86);X(R0,V107,V68);Or(V107,R1,R0);
X(R1,V108,V116);X(V109,V37,V85);X(R0,V109,R1);X(R1,V20,V108);Al(V85,R0,R1);X(R0,V20,V85);Or(V85,V107,R0);Ar(V107,V102,V18);Al(V102,V19,V107);X(R1,V102,V90);X(R0,V107,R1);Ar(V108,R0,V13);X(R1,V108,V40);Ar(R0,R1,V112);X(V116,V44,R0);X(V119,V107,V116);X(R1,V51,V119);X(R0,V107,V117);Ar(V107,R0,V29);X(V120,V108,V107);X(R0,V23,V120);X(V121,V60,R0);An(V123,V121,R1);X(V125,V123,V119);X(V119,V107,V125);X(V127,V108,V119);X(V128,V122,V127);X(R0,V102,V120);
X(R1,V124,R0);X(R0,V116,R1);Al(V116,R0,V128);X(V120,V22,V116);X(R1,V74,V120);X(V129,V119,R1);X(R0,V15,V129);Ar(R1,V126,R0);X(R0,V108,V116);X(V119,V102,V125);X(V125,V119,R0);X(R0,R1,V125);X(R1,V114,R0);Ar(R0,V1,V129);X(V125,R0,V128);X(R0,V2,V125);O(V125,R1,R0);X(R1,V116,V52);Al(R0,V45,R1);X(R1,R0,V78);O(R0,V125,R1);X(R1,V80,V127);X(V80,V107,V82);A(V107,R1,V80);X(R1,V107,V115);O(V80,R0,R1);X(R0,V8,V129);Ar(R1,R0,V71);
X(R0,R1,V121);X(R1,V79,R0);Or(V107,V80,R1);X(V80,V127,V120);X(R0,V48,V80);X(R1,V123,V63);A(V116,R0,R1);X(R0,V108,V70);X(R1,V116,R0);O(R0,V107,R1);X(R1,V84,V80);X(V80,V14,V108);An(V107,R1,V80);X(R1,V107,V68);O(V68,R0,R1);X(R0,V109,V119);X(R1,V20,V102);Ar(V80,R0,R1);X(R0,V20,V80);Or(R1,V68,R0);On(V68,V85,R1);An(V80,V21,V22);Ar(V85,V23,V80);X(R0,V85,V31);Al(V102,V7,R0);X(V107,V85,V102);X(V108,V107,V35);X(V116,V85,V27);
X(V119,V0,V116);Ar(V120,V119,V18);X(V121,V120,V108);Ar(V123,V19,V120);X(R1,V123,V121);Ar(V125,R1,V13);X(V126,V21,V40);X(R0,V125,V126);X(V127,V22,V24);X(V128,V85,V127);X(V129,V11,V128);Ar(R1,R0,V129);X(V130,V87,R1);X(V131,V120,V130);X(V132,V80,V50);X(R0,V21,V132);X(V50,V49,R0);X(V49,V50,V131);X(V133,V107,V54);X(V134,V120,V133);Ar(V135,V134,V53);X(V136,V125,V135);X(V137,V85,V92);X(V138,V136,V137);A(V139,V138,V49);X(V49,V139,V131);X(V131,V135,V49);X(V140,V125,V131);
X(V141,V102,V67);X(V142,V141,V140);X(R1,V130,V136);X(R0,V123,R1);X(R1,V34,V132);X(V34,V47,R1);X(V47,V102,V34);X(R1,V47,R0);An(V130,R1,V142);X(R0,V130,V131);X(V131,V26,V132);X(V26,V85,V131);X(V132,V73,V26);X(V136,V132,R0);X(R1,V15,V136);X(V143,V1,V128);X(V128,V0,V143);Al(R0,V128,R1);X(R1,V125,V130);X(V144,V123,V49);X(V49,V144,R1);X(R1,R0,V49);X(V49,V77,V107);X(R0,V49,R1);A(R1,V1,V136);X(V145,V2,R1);X(R1,V142,V145);On(V142,R0,R1);
X(R0,V130,V52);A(R1,V45,R0);X(R0,R1,V78);Or(V145,V142,R0);X(V142,V64,V38);X(V38,V26,V142);X(R1,V38,V140);X(R0,V135,V82);A(V64,R1,R0);X(V135,V85,V83);X(R1,V64,V135);Or(R0,V145,R1);X(R1,V8,V136);X(V64,V8,V102);An(V102,R1,V64);X(R1,V102,V138);X(V102,V79,R1);O(V136,R0,V102);X(V102,V130,V140);X(V130,V26,V61);X(R1,V130,V102);X(R0,V139,V63);Al(V138,R1,R0);X(V139,V62,V126);X(R1,V125,V139);X(R0,V138,R1);O(V138,V136,R0);X(V136,V1,V132);
X(R1,V136,V102);X(R0,V14,V125);An(V102,R1,R0);X(V125,V15,V24);X(V140,V40,V125);X(V145,V85,V140);X(R1,V102,V145);Or(R0,V138,R1);X(V102,V37,V107);X(R1,V102,V144);X(V138,V20,V123);A(V123,R1,V138);X(R1,V20,V123);O(V123,R0,R1);An(V138,V119,V18);X(V119,V138,V108);Al(V108,V19,V138);X(R0,V108,V119);An(V144,R0,V13);X(R1,V144,V126);An(R0,R1,V129);X(V146,V44,R0);X(V147,V138,V146);X(R1,V50,V147);X(V148,V138,V133);An(V149,V148,V29);X(V150,V144,V149);X(V151,V85,V60);
X(V152,V150,V151);Al(V153,V152,R1);X(V154,V153,V147);X(V147,V149,V154);X(V155,V144,V147);X(V156,V141,V155);X(R0,V146,V150);X(R1,V108,V47);X(V146,R1,R0);An(V150,V146,V156);X(V146,V150,V147);X(V147,V132,V146);X(R0,V15,V147);A(R1,V128,R0);X(R0,V144,V150);X(V157,V108,V154);X(V154,V49,V157);X(V158,V154,R0);X(R0,R1,V158);A(R1,V1,V147);X(V154,V2,R1);X(R1,V156,V154);On(V154,R0,R1);X(R0,V150,V52);Al(R1,V45,R0);X(R0,R1,V78);O(R1,V154,R0);X(R0,V38,V155);
X(V150,V149,V82);Al(V149,R0,V150);X(R0,V149,V135);Or(V149,R1,R0);X(R1,V8,V147);An(R0,R1,V64);X(R1,R0,V152);X(R0,V79,R1);Or(V147,V149,R0);X(V149,V144,V146);X(R1,V130,V149);X(R0,V153,V63);Al(V146,R1,R0);X(R1,V146,V139);X(R0,V144,R1);Or(R1,V147,R0);X(R0,V149,V136);X(V146,V14,V144);Ar(V144,R0,V146);X(R0,V144,V145);O(V144,R1,R0);X(R1,V102,V157);X(R0,V20,V108);An(V108,R1,R0);X(R1,V20,V108);O(R0,V144,R1);On(V108,V123,R0);An(V123,V22,V23);
X(R1,V123,V31);Al(V144,V7,R1);X(V146,V123,V144);X(V147,V146,V35);X(V149,V123,V27);X(V150,V0,V149);Ar(V152,V150,V18);Ar(V153,V19,V152);X(R0,V152,V153);X(R1,V147,R0);Ar(V154,R1,V13);X(R0,V154,V40);X(V155,V123,V42);Ar(R1,R0,V155);X(V42,V44,R1);X(V156,V152,V42);X(V157,V104,V156);X(V158,V54,V146);X(R0,V152,V158);An(V152,R0,V29);X(V159,V152,V154);X(R1,V60,V159);X(V160,V123,R1);A(V161,V160,V157);X(V157,V161,V156);X(V156,V159,V157);X(V162,V144,V67);X(V163,V162,V156);
X(V164,V144,V113);X(R0,V164,V42);X(R1,V153,R0);X(R0,V159,R1);Al(V42,R0,V163);X(V113,V42,V157);X(V159,V23,V123);X(R1,V159,V113);X(V165,V152,R1);X(V166,V74,V165);X(R0,V15,V166);X(V167,V123,V41);Al(R1,V167,R0);X(R0,V154,R1);X(R1,V153,R0);X(V41,V77,V146);X(R0,V113,V41);X(V113,R0,R1);A(R1,V1,V166);X(R0,R1,V163);X(R1,V2,R0);O(R0,V113,R1);X(R1,V42,V52);A(V42,V45,R1);X(R1,V42,V78);O(V42,R0,R1);X(V113,V159,V66);X(R0,V113,V156);
X(R1,V152,V82);A(V66,R0,R1);X(V152,V123,V83);X(R0,V66,V152);Or(R1,V42,R0);X(R0,V65,V165);X(V42,V8,V144);Ar(V66,R0,V42);X(R0,V66,V79);X(V66,V160,R0);O(V144,R1,V66);X(V66,V154,V165);X(R0,V48,V66);X(R1,V161,V63);A(V156,R0,R1);X(R0,V154,V156);X(R1,V70,R0);O(R0,V144,R1);X(R1,V84,V66);X(V66,V14,V154);Ar(V144,R1,V66);X(V66,V123,V86);X(R1,V144,V66);Or(V86,R0,R1);X(V144,V37,V146);X(R0,V157,V144);X(R1,V153,R0);X(R0,V20,V153);
A(V146,R1,R0);X(R1,V20,V146);O(V146,V86,R1);An(V86,V150,V18);Al(V150,V19,V86);X(R0,V86,V150);X(R1,V147,R0);An(V153,R1,V13);X(R0,V153,V40);An(R1,R0,V155);X(V40,V87,R1);X(V154,V86,V40);X(R0,V104,V154);X(R1,V86,V158);Ar(V86,R1,V53);X(V156,V86,V153);X(R1,V92,V156);X(V157,V123,R1);Al(V160,V157,R0);X(V161,V160,V154);X(V154,V156,V161);X(V163,V162,V154);X(R1,V156,V40);X(R0,V150,V164);X(V40,R1,R0);Al(V165,V40,V163);X(V40,V165,V161);X(V166,V159,V40);
X(R1,V86,V74);X(V74,V166,R1);X(R0,V15,V74);A(R1,V167,R0);X(R0,R1,V41);X(R1,V153,V40);X(V40,V150,R1);X(R1,V40,R0);A(R0,V1,V74);X(V40,V2,R0);X(R0,V163,V40);O(V40,R1,R0);X(R1,V165,V52);Al(R0,V45,R1);X(R1,R0,V78);Or(R0,V40,R1);X(R1,V113,V154);X(V40,V86,V82);Al(V86,R1,V40);X(R1,V86,V152);Or(V40,R0,R1);X(R0,V8,V74);Ar(R1,R0,V42);X(R0,V79,V157);X(V74,R1,R0);Or(V86,V40,V74);X(V40,V156,V166);X(R1,V48,V40);
X(R0,V160,V63);A(V74,R1,R0);X(R1,V153,V70);X(R0,V74,R1);Or(R1,V86,R0);X(R0,V40,V84);X(V40,V14,V153);An(V70,R0,V40);X(R0,V70,V66);O(V40,R1,R0);X(R1,V150,V161);X(R0,V144,R1);X(R1,V20,V150);An(V66,R0,R1);X(R0,V20,V66);O(R1,V40,R0);On(V40,V146,R1);Al(V66,V23,V80);X(R0,V66,V31);An(V31,V7,R0);X(V70,V66,V31);X(V74,V70,V35);X(V35,V66,V27);X(V27,V0,V35);An(V80,V27,V18);X(V86,V80,V74);Ar(V146,V19,V80);X(R1,V146,V86);
An(V150,R1,V13);X(R0,V150,V126);X(V153,V66,V127);X(V127,V11,V153);A(R1,R0,V127);X(V154,V44,R1);X(V156,V80,V154);X(V157,V50,V156);X(V160,V70,V54);X(V54,V80,V160);Ar(V161,V54,V29);X(V163,V161,V150);X(V165,V66,V60);X(V60,V163,V165);Ar(V166,V60,V157);X(V157,V166,V156);X(V156,V157,V163);X(V167,V31,V67);X(V67,V167,V156);X(V168,V31,V34);X(R0,V168,V154);X(R1,V146,V163);X(V34,R1,R0);An(V154,V34,V67);X(R0,V154,V157);X(V34,V66,V131);X(V131,V73,V34);X(R1,V161,V131);
X(V73,R1,R0);X(R0,V15,V73);X(V163,V1,V153);X(V153,V0,V163);Ar(R1,V153,R0);X(V169,V77,V70);X(R0,V154,V169);X(V77,R1,R0);X(V170,V146,V157);X(R1,V150,V170);X(R0,R1,V77);Ar(R1,V1,V73);X(V77,R1,V67);X(R1,V2,V77);On(V67,R0,R1);X(R0,V154,V52);A(R1,V45,R0);X(R0,R1,V78);O(V77,V67,R0);X(V67,V34,V142);X(R1,V67,V156);X(R0,V161,V82);Al(V142,R1,R0);X(V157,V66,V83);X(R1,V142,V157);O(R0,V77,R1);X(R1,V8,V73);X(V73,V8,V31);
An(V31,R1,V73);X(R1,V79,V60);X(V60,V31,R1);O(V31,R0,V60);X(V60,V154,V156);X(V77,V34,V61);X(R1,V77,V60);X(R0,V166,V63);Al(V61,R1,R0);X(R1,V150,V61);X(R0,V139,R1);O(V61,V31,R0);X(V31,V1,V131);X(R1,V31,V60);X(R0,V14,V150);An(V60,R1,R0);X(V83,V66,V140);X(R1,V60,V83);O(R0,V61,R1);X(V60,V37,V70);X(R1,V60,V170);X(V37,V20,V146);Al(V61,R1,V37);X(R1,V20,V61);Or(V37,R0,R1);Ar(V61,V27,V18);X(V27,V61,V74);Al(V74,V19,V61);
X(R0,V74,V27);Ar(V140,R0,V13);X(R1,V140,V126);Al(R0,R1,V127);X(V142,V87,R0);X(V146,V61,V142);X(R1,V50,V146);X(V150,V61,V160);An(V154,V150,V53);X(V156,V154,V140);X(V161,V66,V92);X(V92,V156,V161);An(V166,V92,R1);X(V170,V166,V146);X(V146,V170,V156);X(V171,V167,V146);X(R0,V156,V142);X(R1,V74,R0);X(R0,V168,R1);An(V142,R0,V171);X(R1,V142,V170);X(R0,V154,V131);X(V156,R1,R0);X(R1,V15,V156);An(R0,V153,R1);X(R1,V142,R0);X(V172,V74,V170);X(R0,V169,V172);
X(V170,R0,R1);X(R1,V140,V170);Ar(R0,V1,V156);X(V170,V2,R0);X(R0,V171,V170);On(V170,R1,R0);X(R1,V142,V52);Al(R0,V45,R1);X(R1,R0,V78);Or(R0,V170,R1);X(R1,V67,V146);X(V170,V154,V82);A(V154,R1,V170);X(R1,V154,V157);O(V154,R0,R1);X(R0,V8,V156);An(R1,R0,V73);X(R0,R1,V79);X(R1,V92,R0);Or(V92,V154,R1);X(V154,V142,V146);X(R0,V77,V154);X(R1,V166,V63);Al(V142,R0,R1);X(R0,V140,V139);X(R1,V142,R0);Or(R0,V92,R1);X(R1,V31,V154);
X(V92,V14,V140);Ar(V140,R1,V92);X(R1,V140,V83);Or(V92,R0,R1);X(R0,V60,V172);X(R1,V20,V74);Ar(V74,R0,R1);X(R0,V20,V74);Or(R1,V92,R0);On(V74,V37,R1);Ar(V37,V19,V61);X(R0,V37,V27);Ar(V27,R0,V13);X(R1,V27,V126);Al(R0,R1,V127);X(V92,V44,R0);X(R1,V61,V92);X(R0,V50,R1);An(V61,V150,V29);X(V140,V27,V61);X(V142,V140,V165);A(V146,V142,R0);X(V150,V146,R1);X(V154,V61,V150);X(V156,V27,V154);X(V165,V167,V156);X(R0,V168,V140);X(R1,V92,R0);
X(R0,V37,R1);An(V92,R0,V165);X(R1,V92,V154);X(V140,V131,R1);X(R0,V15,V140);Ar(R1,V153,R0);X(R0,R1,V169);X(R1,V27,R0);X(R0,V92,R1);X(V154,V37,V150);X(R1,V154,R0);A(R0,V1,V140);X(V150,V2,R0);X(R0,V165,V150);On(V150,R1,R0);X(R1,V92,V52);Al(R0,V45,R1);X(R1,R0,V78);O(R0,V150,R1);X(R1,V67,V156);X(V150,V61,V82);A(V61,R1,V150);X(R1,V61,V157);O(V61,R0,R1);X(R0,V8,V140);Ar(R1,R0,V73);X(R0,V79,V142);X(V140,R1,R0);
O(V142,V61,V140);X(V61,V92,V156);X(R1,V77,V61);X(R0,V146,V63);A(V92,R1,R0);X(R1,V27,V92);X(R0,V139,R1);Or(R1,V142,R0);X(R0,V31,V61);X(V61,V14,V27);An(V27,R0,V61);X(R0,V27,V83);O(V27,R1,R0);X(R1,V60,V154);X(R0,V20,V37);Al(V37,R1,R0);X(R1,V20,V37);O(V37,V27,R1);Al(V27,V19,V80);X(R0,V27,V86);An(V61,R0,V13);X(R1,V61,V126);A(R0,R1,V127);X(V86,V87,R0);X(R1,V80,V86);X(R0,V50,R1);Ar(V80,V54,V53);X(V54,V61,V80);
X(V92,V161,V54);Al(V140,V92,R0);X(V142,V140,R1);X(V146,V80,V142);X(V150,V61,V146);X(V154,V167,V150);X(R0,V168,V54);X(R1,V86,R0);X(R0,V27,R1);An(V54,R0,V154);X(R1,V131,V146);X(V86,V54,R1);X(R0,V15,V86);An(R1,V153,R0);X(R0,V61,R1);X(V146,V27,V142);X(R1,V54,V146);X(V142,R1,R0);X(R0,V169,V142);A(R1,V1,V86);X(V142,R1,V154);X(R1,V2,V142);On(V142,R0,R1);X(R0,V54,V52);A(R1,V45,R0);X(R0,R1,V78);Or(R1,V142,R0);X(R0,V67,V150);
X(V142,V80,V82);Al(V80,R0,V142);X(R0,V80,V157);O(V80,R1,R0);X(R1,V8,V86);Ar(R0,R1,V73);X(R1,R0,V79);X(R0,V92,R1);Or(V86,V80,R0);X(V80,V54,V150);X(R1,V77,V80);X(R0,V140,V63);A(V54,R1,R0);X(R1,V61,V54);X(R0,V139,R1);O(R1,V86,R0);X(R0,V31,V80);X(V54,V14,V61);Ar(V61,R0,V54);X(R0,V61,V83);Or(V54,R1,R0);X(R1,V60,V146);X(R0,V20,V27);Ar(V27,R1,R0);X(R1,V20,V27);O(R0,V54,R1);On(V27,V37,R0);Al(V37,V19,V120);
X(R1,V37,V121);Ar(V54,R1,V13);X(R0,V54,V126);Ar(R1,R0,V129);X(V61,V44,R1);X(R0,V120,V61);X(R1,V50,R0);Ar(V44,V134,V29);X(V29,V44,V54);X(V80,V29,V151);An(V83,V80,R1);X(V86,V83,R0);X(V92,V29,V86);X(V120,V141,V92);X(R1,V29,V61);X(R0,V37,V47);X(V29,R0,R1);An(V61,V29,V120);X(R1,V44,V61);X(V29,V86,R1);X(V121,V15,V132);X(R0,V121,V29);A(R1,V128,R0);X(V134,V37,V86);X(R0,V61,V134);X(V86,R1,R0);X(R1,V54,V86);X(R0,V49,R1);
X(V86,V132,V29);Ar(R1,V1,V86);X(V29,V2,V120);X(V120,R1,V29);On(R1,R0,V120);X(R0,V61,V52);A(V29,V45,R0);X(R0,V29,V78);O(V29,R1,R0);X(R1,V38,V92);X(R0,V44,V82);A(V44,R1,R0);X(R1,V44,V135);Or(R0,V29,R1);X(R1,V8,V86);Ar(V29,R1,V64);X(R1,V29,V80);X(V29,V79,R1);Or(V44,R0,V29);X(V29,V61,V92);X(R1,V130,V29);X(R0,V83,V63);A(V61,R1,R0);X(R1,V54,V139);X(R0,V61,R1);O(R1,V44,R0);X(R0,V136,V29);X(V29,V14,V54);
Ar(V44,R0,V29);X(R0,V44,V145);O(V29,R1,R0);X(R1,V102,V134);X(R0,V20,V37);An(V37,R1,R0);X(R1,V20,V37);Or(V37,V29,R1);Ar(V29,V19,V138);X(R0,V29,V119);An(V44,R0,V13);X(R1,V44,V126);An(R0,R1,V129);X(V54,V87,R0);X(R1,V138,V54);X(R0,V50,R1);An(V61,V148,V53);X(V53,V61,V44);X(V80,V53,V137);Ar(V83,V80,R0);X(V86,V83,R1);X(V87,V53,V86);X(V92,V141,V87);X(R0,V47,V53);X(R1,V29,V54);X(V53,R0,R1);An(V54,V53,V92);X(R0,V54,V86);
X(R1,V61,R0);X(V53,V132,R1);X(R1,V15,V53);Al(V119,V128,R1);X(R1,V119,R0);X(R0,V44,V49);X(V119,V29,R0);X(R0,R1,V119);Ar(R1,V1,V53);X(V119,V2,V92);X(V92,R1,V119);On(R1,R0,V92);X(R0,V54,V52);Al(V92,V45,R0);X(R0,V92,V78);Or(V45,R1,R0);X(R1,V38,V87);X(R0,V61,V82);Al(V61,R1,R0);X(R1,V61,V135);Or(R0,V45,R1);X(R1,V8,V53);Ar(V45,R1,V64);X(R1,V45,V80);X(V45,V79,R1);O(V53,R0,V45);X(V45,V54,V87);X(R1,V130,V45);
X(R0,V83,V63);A(V54,R1,R0);X(R1,V44,V54);X(R0,V139,R1);Or(R1,V53,R0);X(R0,V136,V45);X(V45,V14,V44);An(V44,R0,V45);X(R0,V44,V145);Or(V44,R1,R0);X(R1,V29,V102);X(R0,V86,R1);X(R1,V20,V29);A(V29,R0,R1);X(R0,V20,V29);Or(R1,V44,R0);On(V29,R1,V37);X(V37,V0,V75);An(V44,V76,V18);X(R0,V44,V37);Ar(V45,V19,V44);X(R1,V45,R0);Ar(V53,R1,V13);X(R0,V44,V106);An(V54,R0,V55);X(V61,V53,V54);X(R1,V103,V61);X(V75,V33,R1);
X(R0,V53,V39);A(R1,R0,V98);X(V78,V97,R1);X(R0,V44,V78);X(R1,R0,V104);An(V44,V75,R1);X(V80,V44,R0);X(V83,V54,V80);X(V86,V53,V83);X(V87,V111,V86);X(R1,V57,V61);X(R0,V45,V78);X(V61,R0,R1);Al(V78,V61,V87);X(R1,V101,V83);X(V61,V78,R1);X(R0,V61,V100);X(V83,V33,V46);A(R1,V83,R0);X(R0,V78,R1);X(R1,V45,V105);X(V92,V80,R1);X(V80,V14,V53);X(R1,V80,V118);X(V119,V92,R1);X(R1,R0,V119);X(R0,V61,V84);A(V119,V30,R0);
X(R0,V119,V87);X(V87,V93,R0);Ol(R0,R1,V87);X(R1,V78,V52);Al(V78,V81,R1);X(R1,V78,V99);Or(V78,R0,R1);X(V87,V0,V58);X(R0,V86,V87);X(R1,V54,V82);A(V54,R0,R1);X(R0,V54,V110);O(R1,V78,R0);X(R0,V61,V65);An(V54,R0,V88);X(R0,V54,V79);X(V54,V75,R0);Or(V58,R1,V54);X(V54,V53,V61);X(R0,V48,V54);X(R1,V44,V63);Al(V44,R0,R1);X(R0,V44,V94);X(R1,V53,R0);O(R0,V58,R1);X(R1,V72,V54);Ar(V44,R1,V80);X(V53,V33,V91);
X(R1,V44,V53);O(V44,R0,R1);X(R0,V20,V45);Al(R1,V92,R0);X(R0,V20,R1);O(V45,V44,R0);Ar(V44,V76,V18);Al(V54,V19,V44);X(R1,V44,V54);X(R0,V37,R1);An(V37,R0,V13);X(R1,V44,V106);Ar(V58,R1,V36);X(V61,V58,V37);X(R0,V33,V59);X(V33,V61,R0);X(R1,V37,V39);Al(R0,R1,V98);X(V75,V89,R0);X(R1,V44,V75);X(R0,V104,R1);Ar(V44,V33,R0);X(V76,V44,R1);X(V78,V61,V76);X(V80,V111,V78);X(R0,V57,V61);X(R1,V54,R0);X(R0,V75,R1);
Al(V57,R0,V80);X(R1,V101,V76);X(R0,V57,R1);X(V61,V58,R0);X(R1,V61,V100);Al(R0,V83,R1);X(R1,R0,V118);X(R0,V57,R1);X(R1,V54,V105);X(V75,V76,R1);X(V76,V14,V37);X(R1,V76,V75);X(V83,R1,R0);X(R0,V61,V84);A(R1,V30,R0);X(R0,R1,V93);X(R1,V80,R0);Ol(R0,V83,R1);X(R1,V57,V52);A(V57,V81,R1);X(R1,V57,V99);O(V57,R0,R1);X(R0,V87,V78);X(R1,V58,V82);Al(V58,R0,R1);X(R0,V58,V110);O(R1,V57,R0);X(R0,V65,V61);
An(V57,R0,V88);X(R0,V57,V79);X(V57,V33,R0);O(V33,R1,V57);X(V57,V37,V61);X(R0,V48,V57);X(R1,V44,V63);Al(V44,R0,R1);X(R0,V37,V44);X(R1,V94,R0);Or(R0,V33,R1);X(R1,V72,V57);An(V33,R1,V76);X(R1,V33,V53);Or(V33,R0,R1);X(R0,V20,V54);Ar(R1,V75,R0);X(R0,V20,R1);O(R1,V33,R0);On(V33,V45,R1);X(V37,V0,V90);Ar(V44,V96,V18);X(R0,V44,V37);Ar(V45,V19,V44);X(R1,V45,R0);An(V53,R1,V13);X(R0,V53,V39);Ar(R1,R0,V112);
X(V54,V97,R1);X(V57,V44,V54);X(R0,V51,V57);X(R1,V44,V117);Ar(V44,R1,V55);X(V58,V53,V44);X(R1,V103,V58);X(V61,V23,R1);Al(V75,V61,R0);X(V76,V75,V57);X(V57,V44,V76);X(V78,V53,V57);X(V80,V122,V78);X(R1,V54,V58);X(R0,V124,R1);X(R1,V45,R0);Al(V54,R1,V80);X(R0,V22,V54);X(V58,V57,R0);X(R1,V58,V100);X(V57,V23,V46);Al(R0,V57,R1);X(R1,V54,R0);X(R0,V53,V114);X(V83,R1,R0);X(V86,V45,V76);X(R1,V86,V83);X(R0,V58,V84);
Ar(V76,V30,R0);X(R0,V80,V93);X(V80,V76,R0);Ol(R0,R1,V80);X(R1,V54,V52);A(V54,V81,R1);X(R1,V54,V99);Or(V54,R0,R1);X(R0,V95,V78);X(R1,V44,V82);Al(V44,R0,R1);X(R0,V44,V115);O(R1,V54,R0);X(R0,V65,V58);Ar(V44,R0,V71);X(R0,V61,V79);X(V54,V44,R0);Or(V44,R1,V54);X(V54,V53,V58);X(R0,V48,V54);X(R1,V75,V63);A(V58,R0,R1);X(R0,V53,V94);X(R1,V58,R0);O(R0,V44,R1);X(R1,V72,V54);X(V44,V14,V53);Ar(V53,R1,V44);
X(V44,V23,V91);X(R1,V53,V44);Or(V53,R0,R1);X(R0,V109,V86);X(R1,V20,V45);Al(V45,R0,R1);X(R0,V20,V45);Or(V45,V53,R0);An(V53,V96,V18);Al(V54,V19,V53);X(R1,V53,V54);X(R0,V37,R1);Ar(V37,R0,V13);X(R1,V37,V39);An(R0,R1,V112);X(V58,V89,R0);X(V61,V53,V58);X(R1,V51,V61);X(R0,V53,V117);An(V51,R0,V36);X(V53,V37,V51);X(R0,V23,V59);X(V75,V53,R0);A(V76,V75,R1);X(V78,V76,V61);X(V61,V51,V78);X(V80,V37,V61);X(V83,V122,V80);
X(R0,V54,V53);X(R1,V124,R0);X(R0,V58,R1);Al(V53,R0,V83);X(R1,V53,V114);X(V58,V54,V78);X(R0,V37,V58);X(V78,R0,R1);X(R1,V53,V61);X(V61,V22,R1);X(R0,V61,V100);A(R1,V57,R0);X(R0,R1,V78);X(R1,V61,V84);Ar(V57,V30,R1);X(R1,V57,V83);X(V57,V93,R1);Ol(R1,R0,V57);X(R0,V53,V52);Al(V53,V81,R0);X(R0,V53,V99);O(V53,R1,R0);X(R1,V95,V80);X(R0,V51,V82);A(V51,R1,R0);X(R1,V51,V115);O(R0,V53,R1);X(R1,V61,V65);
Ar(V51,R1,V71);X(R1,V75,V79);X(V53,V51,R1);O(V51,R0,V53);X(V53,V37,V61);X(R1,V48,V53);X(R0,V76,V63);A(V57,R1,R0);X(R1,V57,V94);X(R0,V37,R1);Or(R1,V51,R0);X(R0,V72,V53);X(V51,V14,V37);An(V37,R0,V51);X(R0,V37,V44);O(V37,R1,R0);X(R1,V109,V58);X(R0,V20,V54);Ar(V44,R1,R0);X(R1,V20,V44);Or(R0,V37,R1);On(V37,V45,R0);X(V44,V0,V147);An(V45,V149,V18);Ar(V51,V19,V45);X(R1,V51,V44);X(R0,V45,R1);Ar(V53,R0,V13);
X(R1,V45,V158);Ar(V54,R1,V36);X(V57,V54,V53);X(R0,V59,V57);X(V58,V123,R0);X(R1,V53,V39);An(R0,R1,V155);X(V61,V89,R0);X(R1,V45,V61);X(R0,V104,R1);An(V45,V58,R0);X(V71,V45,R1);X(V75,V57,V71);X(V76,V162,V75);X(R0,V164,V57);X(R1,V61,R0);X(R0,V51,R1);Al(V57,R0,V76);X(R1,V159,V71);X(R0,V57,R1);X(V61,V54,R0);X(R1,V100,V61);X(V78,V123,V46);An(R0,V78,R1);X(V46,V51,V71);X(R1,R0,V46);X(R0,V57,R1);X(R1,V53,V41);
X(V71,R1,R0);X(R0,V84,V61);A(R1,V30,R0);X(R0,R1,V93);X(R1,V76,R0);Ol(R0,V71,R1);X(R1,V57,V52);A(V57,V81,R1);X(R1,V57,V99);O(V57,R0,R1);X(V71,V0,V113);X(R0,V75,V71);X(R1,V54,V82);A(V54,R0,R1);X(R0,V54,V152);Or(R1,V57,R0);X(R0,V65,V61);Ar(V54,R0,V42);X(R0,V54,V79);X(V54,V58,R0);Or(V57,R1,V54);X(V54,V53,V61);X(R0,V48,V54);X(R1,V45,V63);A(V45,R0,R1);X(R0,V53,V94);X(R1,V45,R0);Or(R0,V57,R1);
X(R1,V72,V54);X(V45,V14,V53);Ar(V53,R1,V45);X(V45,V123,V91);X(R1,V53,V45);Or(V53,R0,R1);X(R0,V144,V46);X(R1,V20,V51);A(V46,R0,R1);X(R0,V20,V46);O(V46,V53,R0);Ar(V51,V149,V18);Al(V53,V19,V51);X(R1,V53,V44);X(R0,V51,R1);An(V44,R0,V13);X(R1,V51,V158);An(V54,R1,V55);X(V57,V54,V44);X(R0,V123,V57);X(V58,V103,R0);X(R1,V44,V39);Ar(R0,R1,V155);X(V61,V97,R0);X(R1,V51,V61);X(R0,V104,R1);Ar(V51,V58,R0);X(V75,V51,R1);
X(V76,V57,V75);X(V80,V162,V76);X(R0,V57,V164);X(R1,V53,V61);X(V57,R1,R0);Al(V61,V57,V80);X(R0,V61,V75);X(R1,V159,R0);X(V57,V54,R1);X(R1,V57,V100);Ar(V83,V78,R1);X(R1,V53,R0);X(R0,V83,R1);X(R1,V44,V41);X(V41,R0,R1);X(R0,V57,V84);A(R1,V30,R0);X(R0,R1,V93);X(R1,V80,R0);Ol(R0,V41,R1);X(R1,V61,V52);Al(V41,V81,R1);X(R1,V41,V99);Or(V41,R0,R1);X(R0,V71,V76);X(R1,V54,V82);Al(V54,R0,R1);X(R0,V54,V152);
Or(R1,V41,R0);X(R0,V65,V57);Ar(V41,R0,V42);X(R0,V58,V79);X(V42,V41,R0);O(V41,R1,V42);X(V42,V44,V57);X(R0,V48,V42);X(R1,V51,V63);A(V48,R0,R1);X(R0,V44,V48);X(R1,V94,R0);O(R0,V41,R1);X(R1,V72,V42);X(V41,V14,V44);An(V42,R1,V41);X(R1,V42,V45);O(V41,R0,R1);X(R0,V75,V144);X(R1,V53,R0);X(R0,V20,V53);An(V42,R1,R0);X(R1,V20,V42);O(R0,V41,R1);On(V41,V46,R0);X(V42,V107,V43);Ar(V44,V116,V18);X(V45,V44,V42);
Ar(V46,V19,V44);X(R1,V46,V45);An(V48,R1,V13);X(V51,V21,V39);X(R0,V48,V51);Ar(R1,R0,V129);X(V53,V97,R1);X(V54,V44,V53);X(R0,V50,V54);X(V57,V44,V133);Ar(V58,V57,V55);X(V61,V48,V58);X(V65,V85,V103);X(V71,V61,V65);Al(V72,V71,R0);X(V75,V72,V54);X(V54,V58,V75);X(V76,V48,V54);X(V78,V141,V76);X(R1,V47,V61);X(R0,V46,R1);X(R1,V53,R0);An(V53,R1,V78);X(V61,V53,V54);X(R0,V61,V121);An(R1,V143,R0);X(V54,V46,V75);X(R0,R1,V54);
X(R1,V48,R0);X(R0,V49,R1);X(R1,V53,R0);X(R0,V61,V136);Ar(V75,V30,R0);X(R0,V75,V78);X(V75,V93,R0);Or(R0,R1,V75);X(R1,V53,V52);Al(V75,V81,R1);X(R1,V75,V99);Or(V75,R0,R1);X(V78,V0,V38);X(R0,V76,V78);X(R1,V58,V82);Al(V38,R0,R1);X(R0,V38,V135);Or(R1,V75,R0);X(V38,V26,V69);X(R0,V61,V38);Ar(V26,R0,V64);X(R0,V26,V71);X(V26,V79,R0);Or(V58,R1,V26);X(V26,V53,V76);X(R0,V130,V26);X(R1,V72,V63);A(V53,R0,R1);
X(V61,V62,V51);X(R0,V53,V61);X(R1,V48,R0);O(V53,V58,R1);X(V58,V30,V132);X(R0,V58,V26);X(R1,V14,V48);An(V26,R0,R1);X(V48,V39,V125);X(V39,V85,V48);X(R0,V26,V39);Or(R1,V53,R0);X(R0,V102,V54);X(V26,V20,V46);A(V46,R0,V26);X(R0,V20,V46);Or(V26,R1,R0);An(V46,V116,V18);X(V53,V46,V42);Al(V42,V19,V46);X(R1,V42,V53);Ar(V54,R1,V13);X(R0,V54,V51);An(R1,R0,V129);X(V62,V89,R1);X(V71,V46,V62);X(R0,V50,V71);X(V72,V46,V133);
An(V75,V72,V36);X(V76,V75,V54);X(V80,V85,V59);X(V83,V76,V80);A(V84,V83,R0);X(V85,V84,V71);X(V71,V85,V76);X(V86,V141,V71);X(R1,V42,V47);X(R0,V62,R1);X(R1,V76,R0);An(V62,R1,V86);X(R0,V62,V85);X(V76,V75,R0);X(R1,V121,V76);Ar(V87,V143,R1);X(R1,V42,V87);X(V87,V49,R1);X(R1,V54,R0);X(R0,R1,V87);X(R1,V136,V76);Ar(V87,V30,R1);X(R1,V86,V93);X(V86,V87,R1);Or(R1,R0,V86);X(R0,V62,V52);A(V86,V81,R0);X(R0,V86,V99);
O(V86,R1,R0);X(R1,V71,V78);X(R0,V75,V82);A(V75,R1,R0);X(R1,V75,V135);Or(R0,V86,R1);X(R1,V38,V76);Ar(V75,R1,V64);X(R1,V75,V79);X(V75,V83,R1);O(V76,R0,V75);X(V75,V62,V71);X(R1,V130,V75);X(R0,V84,V63);A(V62,R1,R0);X(R1,V54,V61);X(R0,V62,R1);Or(R1,V76,R0);X(R0,V58,V75);X(V62,V14,V54);Ar(V54,R0,V62);X(R0,V54,V39);O(V54,R1,R0);X(R1,V42,V85);X(R0,V102,R1);X(R1,V20,V42);An(V42,R0,R1);X(R0,V20,V42);
Or(R1,V54,R0);On(V42,V26,R1);Ar(V26,V19,V46);X(R0,V26,V53);Ar(V53,R0,V13);X(R1,V53,V51);An(R0,R1,V129);X(V54,V97,R0);X(R1,V46,V54);X(R0,V50,R1);An(V46,V72,V55);X(V62,V46,V53);X(V71,V62,V65);An(V65,V71,R0);X(V72,V65,R1);X(V75,V62,V72);X(V76,V141,V75);X(R0,V62,V54);X(R1,V26,V47);X(V54,R0,R1);An(V62,V54,V76);X(V54,V62,V72);X(V83,V46,V54);X(R0,V83,V121);An(R1,V143,R0);X(R0,V26,V49);X(V84,V53,R0);X(R0,R1,V84);
X(R1,V54,R0);X(R0,V83,V136);A(V54,V30,R0);X(R0,V54,V76);X(V54,V93,R0);Or(R0,R1,V54);X(R1,V62,V52);A(V54,V81,R1);X(R1,V54,V99);Or(V54,R0,R1);X(R0,V78,V75);X(R1,V46,V82);A(V46,R0,R1);X(R0,V46,V135);Or(R1,V54,R0);X(R0,V38,V83);An(V46,R0,V64);X(R0,V46,V71);X(V46,V79,R0);Or(V54,R1,V46);X(V46,V53,V83);X(R0,V130,V46);X(R1,V65,V63);Al(V62,R0,R1);X(R0,V53,V61);X(R1,V62,R0);Or(R0,V54,R1);X(R1,V58,V46);
X(V46,V14,V53);An(V53,R1,V46);X(R1,V53,V39);Or(V46,R0,R1);X(R0,V72,V102);X(R1,V26,R0);X(R0,V20,V26);A(V26,R1,R0);X(R1,V20,V26);O(V26,V46,R1);Al(V46,V19,V44);X(R0,V46,V45);An(V45,R0,V13);X(R1,V45,V51);Ar(R0,R1,V129);X(V53,V89,R0);X(R1,V44,V53);X(R0,V50,R1);Ar(V44,V57,V36);X(V54,V45,V44);X(V57,V80,V54);Ar(V62,V57,R0);X(V65,V62,R1);X(V71,V44,V65);X(V72,V45,V71);X(V75,V141,V72);X(R0,V53,V54);X(R1,V47,R0);
X(R0,V46,R1);An(V47,R0,V75);X(V53,V47,V71);X(R1,V53,V121);Ar(R0,V143,R1);X(R1,R0,V49);X(V49,V46,V65);X(R0,V45,V49);X(V54,R0,R1);X(R1,V47,V54);X(R0,V53,V136);A(V54,V30,R0);X(R0,V54,V93);X(V54,V75,R0);Or(R0,R1,V54);X(R1,V47,V52);Al(V47,V81,R1);X(R1,V47,V99);O(V47,R0,R1);X(R0,V78,V72);X(R1,V44,V82);Al(V44,R0,R1);X(R0,V44,V135);Or(R1,V47,R0);X(R0,V53,V38);An(V38,R0,V64);X(R0,V57,V79);X(V44,V38,R0);
O(V38,R1,V44);X(V44,V45,V53);X(R0,V44,V130);X(R1,V62,V63);Al(V47,R0,R1);X(R0,V47,V61);X(R1,V45,R0);O(R0,V38,R1);X(R1,V58,V44);X(V38,V14,V45);Ar(V44,R1,V38);X(R1,V44,V39);O(V38,R0,R1);X(R0,V102,V49);X(R1,V20,V46);An(V39,R0,R1);X(R0,V20,V39);O(R1,V38,R0);On(V38,V26,R1);X(V26,V70,V43);Ar(V39,V35,V18);X(V43,V39,V26);Ar(V44,V19,V39);X(R0,V44,V43);An(V45,R0,V13);X(R1,V45,V51);Al(R0,R1,V127);X(V46,V89,R0);
X(V47,V39,V46);X(R1,V50,V47);X(V49,V39,V160);An(V53,V49,V36);X(V54,V45,V53);X(V57,V66,V59);X(V58,V54,V57);Al(V59,V58,R1);X(V62,V59,V47);X(V47,V53,V62);X(V64,V45,V47);X(V65,V167,V64);X(R0,V44,V54);X(R1,V168,R0);X(R0,V46,R1);An(V46,R0,V65);X(V54,V46,V47);X(V47,V15,V131);X(R1,V47,V54);A(R0,V163,R1);X(R1,V45,R0);X(V70,V44,V62);X(R0,V169,V70);X(V62,R0,R1);X(R1,V46,V62);X(R0,V31,V54);Ar(V62,V30,R0);X(R0,V62,V93);
X(V62,V65,R0);Or(R0,R1,V62);X(R1,V46,V52);A(V62,V81,R1);X(R1,V62,V99);O(V62,R0,R1);X(V65,V0,V67);X(R0,V64,V65);X(R1,V53,V82);Al(V53,R0,R1);X(R0,V53,V157);O(R1,V62,R0);X(V53,V34,V69);X(R0,V53,V54);An(V34,R0,V73);X(R0,V58,V79);X(V54,V34,R0);Or(V34,R1,V54);X(V54,V46,V64);X(R0,V77,V54);X(R1,V59,V63);Al(V46,R0,R1);X(R0,V45,V61);X(R1,V46,R0);Or(V46,V34,R1);X(V34,V0,V31);X(R0,V34,V54);X(R1,V14,V45);
An(V45,R0,R1);X(V54,V66,V48);X(R0,V45,V54);O(R1,V46,R0);X(R0,V60,V70);X(V45,V20,V44);Al(V44,R0,V45);X(R0,V20,V44);Or(V44,R1,R0);An(V45,V35,V18);X(V35,V45,V26);Al(V26,V19,V45);X(R1,V26,V35);Ar(V46,R1,V13);X(R0,V46,V51);A(R1,R0,V127);X(V48,V97,R1);X(V58,V45,V48);X(R0,V50,V58);X(V59,V45,V160);Ar(V62,V59,V55);X(V64,V46,V62);X(V67,V66,V103);X(V66,V67,V64);A(V69,V66,R0);X(V70,V69,V58);X(V58,V62,V70);X(V71,V46,V58);
X(V72,V167,V71);X(R1,V168,V64);X(R0,V26,V48);X(V48,R1,R0);An(V64,V48,V72);X(V48,V64,V58);X(R1,V48,V47);Al(R0,V163,R1);X(R1,V64,R0);X(R0,V169,R1);X(R1,V46,R0);X(V58,V26,V70);X(R0,V58,R1);X(R1,V48,V31);Ar(V70,V30,R1);X(R1,V72,V93);X(V72,V70,R1);Or(R1,R0,V72);X(R0,V64,V52);Al(V70,V81,R0);X(R0,V70,V99);Or(V70,R1,R0);X(R1,V71,V65);X(R0,V62,V82);A(V62,R1,R0);X(R1,V62,V157);O(R0,V70,R1);X(R1,V48,V53);
An(V48,R1,V73);X(R1,V66,V79);X(V62,V48,R1);O(V48,R0,V62);X(V62,V64,V71);X(R1,V77,V62);X(R0,V69,V63);Al(V64,R1,R0);X(R1,V64,V61);X(R0,V46,R1);O(R1,V48,R0);X(R0,V34,V62);X(V48,V14,V46);Ar(V46,R0,V48);X(R0,V46,V54);Or(V46,R1,R0);X(R1,V60,V58);X(R0,V20,V26);Ar(V26,R1,R0);X(R1,V20,V26);Or(R0,V46,R1);On(V26,V44,R0);Ar(V44,V19,V45);X(R1,V44,V35);Ar(V35,R1,V13);X(R0,V35,V51);A(R1,R0,V127);X(V46,V89,R1);
X(R0,V45,V46);X(R1,V50,R0);Ar(V45,V59,V36);X(V36,V45,V35);X(V48,V36,V57);An(V57,V48,R1);X(V58,V57,R0);X(V59,V58,V36);X(V62,V167,V59);X(R1,V44,V46);X(R0,V36,R1);X(R1,V168,R0);An(V36,R1,V62);X(V46,V36,V58);X(V64,V45,V46);X(R0,V47,V64);A(R1,V163,R0);X(R0,V35,R1);X(R1,V44,V169);X(V66,R0,R1);X(R0,V46,V66);X(R1,V31,V64);A(V46,V30,R1);X(R1,V46,V62);X(V46,V93,R1);Or(R1,R0,V46);X(R0,V36,V52);Al(V46,V81,R0);
X(R0,V46,V99);O(V46,R1,R0);X(R1,V59,V65);X(R0,V45,V82);A(V45,R1,R0);X(R1,V45,V157);O(R0,V46,R1);X(R1,V53,V64);Ar(V45,R1,V73);X(R1,V45,V79);X(V45,V48,R1);Or(V46,R0,V45);X(V45,V36,V59);X(R1,V77,V45);X(R0,V57,V63);A(V36,R1,R0);X(R1,V35,V36);X(R0,V61,R1);O(R1,V46,R0);X(R0,V34,V45);X(V36,V14,V35);An(V35,R0,V36);X(R0,V35,V54);O(V35,R1,R0);X(R1,V44,V60);X(R0,V58,R1);X(R1,V20,V44);Al(V36,R0,R1);
X(R0,V20,V36);O(V36,V35,R0);Al(V35,V19,V39);X(R1,V35,V43);An(V43,R1,V13);X(R0,V43,V51);Al(R1,R0,V127);X(V44,V97,R1);X(R0,V39,V44);X(R1,V50,R0);An(V39,V49,V55);X(V45,V39,V43);X(V46,V45,V67);Ar(V48,V46,R1);X(V49,V48,R0);X(V50,V49,V45);X(V51,V167,V50);X(R1,V168,V45);X(R0,V35,R1);X(R1,V44,R0);An(V44,R1,V51);X(R0,V44,V49);X(V45,V39,R0);X(R1,V45,V47);Al(V47,V163,R1);X(R1,V35,R0);X(R0,V47,R1);X(R1,V43,R0);
X(R0,V169,R1);X(R1,V45,V31);A(V31,V30,R1);X(R1,V31,V93);X(V30,V51,R1);Or(R1,R0,V30);X(R0,V44,V52);A(V30,V81,R0);X(R0,V30,V99);Or(V30,R1,R0);X(R1,V50,V65);X(R0,V39,V82);Al(V31,R1,R0);X(R1,V31,V157);O(R0,V30,R1);X(R1,V53,V45);Ar(V30,R1,V73);X(R1,V30,V79);X(V30,V46,R1);O(V31,R0,V30);X(V30,V44,V50);X(R1,V77,V30);X(R0,V48,V63);A(V39,R1,R0);X(R1,V39,V61);X(R0,V43,R1);Or(R1,V31,R0);X(R0,V34,V30);
X(V30,V14,V43);Ar(V31,R0,V30);X(R0,V31,V54);Or(V30,R1,R0);X(R1,V35,V49);X(R0,V60,R1);X(R1,V20,V35);Ar(V31,R0,R1);X(R0,V20,V31);O(R1,V30,R0);On(V30,V36,R1);O(R0,V33,V42);O(R1,V38,V37);O(V31,R0,R1);O(R0,V41,V26);O(R1,V30,V32);O(V34,R0,R1);O(V35,V31,V34);O(R0,V56,V29);O(R1,V108,V68);O(V31,R0,R1);O(R0,V40,V74);O(R1,V27,V28);O(V34,R0,R1);O(R0,V31,V34);O(R1,R0,V35);
S15_ANY.v=va(R1,BP_VAL.v);
S15_M0.v=V56;S15_M1.v=V29;S15_M2.v=V108;S15_M3.v=V68;S15_M4.v=V40;S15_M5.v=V74;S15_M6.v=V27;S15_M7.v=V28;S15_M8.v=V33;S15_M9.v=V42;S15_M10.v=V38;S15_M11.v=V37;S15_M12.v=V41;S15_M13.v=V26;S15_M14.v=V30;S15_M15.v=V32;
}
}
#undef X
#undef Xn
#undef A
#undef Al
#undef Ar
#undef An
#undef O
#undef Ol
#undef Or
#undef On
ALWAYS_INLINE void ru4_scalar_11chk_v51(void) {
u1 r0=0u,r1=0u;
r0=x1(Y21,((u1)(DL_U4&1u)));B6=x1(Y21,((u1)((DL_U4>>1)&1u)));B0=a1(r0,B6);r0=x1(Y21,B0);B1=a1(not1(r0),not1(Y22));B2=x1(Y22,B0);B5=x1(((u1)((DL_U4>>1)&1u)),B2);B3=x1(B1,B5);B4=x1(Y2,Y3);r0=x1(Y23,((u1)((DL_U4>>2)&1u)));r1=x1(Y23,B1);B7=a1(r0,not1(r1));B9=x1(Y24,B7);B8=x1(Y6,B9);B15=x1(B4,B8);B13=x1(B3,B15);B10=a1(Y0,((u1)((DL_U4>>3)&1u)));B11=x1(Y1,B10);B12=x1(((u1)((DL_U4>>2)&1u)),B11);B17=x1(Y19,Y21);B14=x1(Y23,((u1)(DL_U4&1u)));B23=x1(B9,B14);
B16=x1(Y7,B6);r0=x1(B23,B16);B6=a1(not1(Y7),not1(r0));B19=x1(Y8,B6);B18=x1(B19,B23);B20=x1(B17,B18);r0=x1(Y13,B20);B21=x1(B12,r0);B22=x1(((u1)((DL_U4>>3)&1u)),B12);r0=x1(Y0,B22);r1=x1(Y21,r0);r0=x1(Y18,r1);B24=x1(B23,r0);B25=a1(B24,not1(Y18));B26=a1(Y19,not1(B25));B27=x1(Y20,B26);B28=x1(B25,B27);r0=x1(B21,B28);B29=a1(r0,not1(Y13));B30=x1(Y14,B29);B34=x1(Y4,B12);B31=a1(B34,not1(Y4));
B32=x1(B5,r1);B35=x1(B30,B32);B33=x1(B5,B23);B5=x1(Y11,B33);B23=a1(not1(B35),B5);B37=x1(B31,B23);B39=x1(B37,B27);B36=x1(Y5,((u1)((DL_U4>>3)&1u)));B38=x1(B25,B36);r0=x1(B20,B38);r1=x1(Y5,B31);B40=a1(r0,not1(r1));B44=x1(B40,B30);r1=x1(B39,B44);B39=x1(Y6,B19);B41=x1(Y2,B39);B42=x1(Y11,Y12);B43=x1(B14,B3);r0=x1(B42,B43);B45=x1(B41,r0);B50=x1(r1,B45);B46=x1(((u1)(DL_U4&1u)),((u1)((DL_U4>>1)&1u)));
r1=x1(Y23,B8);B47=x1(B22,r1);r1=x1(B31,B44);B44=x1(B47,r1);B48=x1(Y23,B3);r1=x1(B48,B38);B38=x1(Y9,B17);B17=x1(B38,B42);B49=x1(B17,B37);r0=x1(r1,B49);B51=a1(B44,not1(r0));B52=x1(B25,B51);r1=x1(B40,B52);B56=x1(Y10,B17);B53=x1(B56,B37);B37=x1(B30,B53);B54=x1(r1,B37);B55=x1(B46,B54);r0=x1(B39,B55);B57=a1(B50,r0);B58=x1(B57,r1);B50=x1(B30,B58);
r1=x1(B13,B50);r0=x1(r1,B49);B59=x1(Y9,Y10);B49=x1(B51,B59);r1=a1(r0,B49);r0=x1(r1,B35);B67=x1(Y10,Y11);B35=x1(r0,B67);B60=a1(not1(B24),not1(Y18));B61=a1(not1(Y19),B60);B62=x1(Y20,B61);B63=x1(B60,B62);r0=x1(B21,B63);B64=a1(not1(r0),not1(Y13));B65=x1(Y14,B64);r0=x1(B65,B13);B66=a1(not1(B34),not1(Y4));B34=x1(B65,B32);B32=a1(B34,B5);B5=x1(B66,B32);B68=x1(B17,B5);B17=x1(r0,B68);
B70=x1(B5,B62);B69=x1(B60,B36);r1=x1(B20,B69);r0=x1(Y5,B66);B20=a1(not1(r1),not1(r0));r0=x1(B20,B65);r1=x1(B70,r0);B70=x1(r1,B45);r1=x1(B66,B47);B45=x1(r0,r1);r0=x1(B48,B69);r1=x1(r0,B68);B47=a1(not1(B45),not1(r1));B68=x1(B60,B47);B71=x1(B20,B68);B69=x1(B56,B5);B72=x1(B71,B69);B5=x1(B65,B72);B56=x1(B46,B5);r1=x1(B39,B56);B46=a1(B70,r1);B70=x1(B46,B71);
r1=x1(B17,B70);B17=x1(B47,B59);r0=a1(r1,B17);r1=x1(r0,B34);B34=x1(r1,B67);B59=x1(B53,B58);r0=x1(B29,B59);r1=x1(B1,B2);B2=x1(B15,r1);B15=x1(B12,B2);r1=x1(r0,B15);r0=a1(not1(r1),not1(B30));r1=x1(B11,B33);B30=x1(Y0,r1);r1=x1(Y14,B30);B33=x1(Y15,r1);B67=x1(r0,B33);B73=x1(B46,B72);r1=x1(B64,B73);r0=x1(r1,B15);r1=a1(r0,not1(B65));B15=x1(r1,B33);
B33=x1(B13,B59);B72=x1(Y17,B22);B74=x1(B33,B72);r0=x1(Y16,B38);B22=x1(Y10,r0);r0=x1(B36,B22);B38=x1(B2,r0);B75=x1(B58,B38);r1=x1(Y15,B2);B2=x1(((u1)((DL_U4>>3)&1u)),r1);r1=x1(B59,B2);r0=a1(B30,r1);B76=x1(Y15,Y16);B58=x1(r0,B76);B59=a1(B75,B58);B75=x1(Y16,Y17);r0=x1(B59,B75);r1=a1(B74,r0);B77=x1(Y17,B24);B24=x1(r1,B77);B74=x1(B13,B73);B13=x1(B74,B72);
B72=x1(B38,B70);r1=x1(B73,B2);r0=a1(not1(B30),r1);B2=x1(r0,B76);B30=a1(not1(B72),B2);r1=x1(B30,B75);r0=a1(not1(B13),r1);B13=x1(r0,B77);r0=x1(Y1,((u1)((DL_U4>>2)&1u)));r1=x1(B33,r0);B38=x1(B74,r0);r0=a1(not1(r1),B11);B70=x1(Y1,B41);r1=x1(r0,B70);B41=x1(r1,B55);r1=a1(not1(B38),B11);r0=x1(r1,B70);B11=x1(r0,B56);r0=x1(Y3,B12);B55=x1(((u1)((DL_U4>>1)&1u)),r0);B38=x1(B57,B4);r1=a1(not1(B55),B38);
B56=x1(Y4,r0);B70=x1(r1,B56);B72=x1(B46,B4);r0=a1(B55,B72);B55=x1(r0,B56);r0=x1(Y8,B33);r1=a1(r0,not1(B19));B33=x1(Y8,Y9);r0=x1(r1,B33);B56=x1(r0,B44);r0=x1(Y8,B74);r1=a1(r0,not1(B19));r0=x1(r1,B33);B19=x1(r0,B45);r0=x1(B40,B23);B33=x1(((u1)((DL_U4>>2)&1u)),B36);B36=x1(B33,B38);r1=x1(r0,B36);r0=x1(r1,B49);r1=x1(B39,B43);B38=x1(Y11,r1);r1=x1(r0,B38);
r0=x1(B23,B42);B39=a1(not1(r1),r0);B43=x1(Y12,B21);r1=x1(B39,B43);B21=x1(r1,B28);r1=x1(B20,B32);r0=x1(r1,B33);r1=x1(r0,B72);r0=x1(r1,B38);r1=x1(r0,B17);r0=x1(B32,B42);B17=a1(r1,r0);r0=x1(B17,B43);B17=x1(r0,B63);r0=x1(B12,B3);r1=x1(B9,r0);B9=x1(B54,r1);B3=x1(B5,r1);r1=x1(B59,B4);B5=x1(r1,B50);B4=x1(Y5,Y6);r1=x1(B48,B22);
r0=x1(Y17,r1);r1=x1(B4,r0);B12=x1(B5,r1);r0=x1(B30,B71);B5=x1(B65,B72);B22=x1(r0,B5);B28=x1(B22,r1);r1=x1(B27,B37);r0=x1(r1,B36);r1=x1(r0,B58);B30=x1(((u1)((DL_U4>>1)&1u)),B18);B18=x1(B52,B30);B22=x1(r1,B18);r1=x1(B62,B33);r0=x1(r1,B5);r1=x1(r0,B2);r0=x1(B69,B30);B2=x1(B68,r0);B5=x1(r1,B2);B33=x1(B40,B4);B30=x1(B20,B4);r0=x1(Y5,B26);
r1=x1(r0,B53);B36=x1(r1,B18);r1=x1(Y5,B61);B4=x1(r1,B2);r1=a1(not1(B9),B33);r0=x1(B14,B16);B2=x1(B8,r0);B8=x1(r1,B2);r1=a1(B3,B30);B3=x1(r1,B2);r1=a1(not1(B36),B27);r0=x1(Y20,((u1)(DL_U4&1u)));B2=x1(r1,r0);r1=a1(B4,not1(B62));B4=x1(r1,r0);RU4_T0=o1(o1(B22,not1(B12)),o1(B41,not1(B70)));RU4_T0=o1(RU4_T0,o1(o1(B8,B56),o1(not1(B35),not1(B21))));B8=o1(RU4_T0,o1(o1(B67,not1(B24)),B2));
RU4_T1=o1(o1(B5,B28),o1(B11,B55));RU4_T1=o1(RU4_T1,o1(o1(B3,not1(B19)),o1(B34,B17)));B2=o1(RU4_T1,o1(o1(not1(B15),B13),B4));
RU4_OK0=not1(B8);RU4_OK1=not1(B2);
}
ALWAYS_INLINE u1 get_cv_done(u8 tag) {
u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);
return select1(b2,select1(b1,select1(b0,CV_SLOT_7.done,CV_SLOT_6.done),select1(b0,CV_SLOT_5.done,CV_SLOT_4.done)),select1(b1,select1(b0,CV_SLOT_3.done,CV_SLOT_2.done),select1(b0,CV_SLOT_1.done,CV_SLOT_0.done)));
}
ALWAYS_INLINE void set_cv_done(u8 tag) {
CV_SLOT_0.done=o1(CV_SLOT_0.done,(u1)(tag==0u));CV_SLOT_1.done=o1(CV_SLOT_1.done,(u1)(tag==1u));
CV_SLOT_2.done=o1(CV_SLOT_2.done,(u1)(tag==2u));CV_SLOT_3.done=o1(CV_SLOT_3.done,(u1)(tag==3u));
CV_SLOT_4.done=o1(CV_SLOT_4.done,(u1)(tag==4u));CV_SLOT_5.done=o1(CV_SLOT_5.done,(u1)(tag==5u));
CV_SLOT_6.done=o1(CV_SLOT_6.done,(u1)(tag==6u));CV_SLOT_7.done=o1(CV_SLOT_7.done,(u1)(tag==7u));
}
#define SEL8_B0_32(f) select32(b2,select32(b1,select32(b0,CV_B0_7.f,CV_B0_6.f),select32(b0,CV_B0_5.f,CV_B0_4.f)),select32(b1,select32(b0,CV_B0_3.f,CV_B0_2.f),select32(b0,CV_B0_1.f,CV_B0_0.f)))
#define SEL8_B0_64(f) select64(b2,select64(b1,select64(b0,CV_B0_7.f,CV_B0_6.f),select64(b0,CV_B0_5.f,CV_B0_4.f)),select64(b1,select64(b0,CV_B0_3.f,CV_B0_2.f),select64(b0,CV_B0_1.f,CV_B0_0.f)))
ALWAYS_INLINE void load_cv_slot(u8 tag) {
if ((u1)((tag>>2u)&1u)) {
if ((u1)((tag>>1u)&1u)) { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_7;} else { CV_CUR=CV_SLOT_6;} }
else                    { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_5;} else { CV_CUR=CV_SLOT_4;} }
} else {
if ((u1)((tag>>1u)&1u)) { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_3;} else { CV_CUR=CV_SLOT_2;} }
else                    { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_1;} else { CV_CUR=CV_SLOT_0;} }
}
}
ALWAYS_INLINE void load_cv_b0(u8 tag) {
u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);
CV_B0_CUR.b0_lo.w0=SEL8_B0_64(b0_lo.w0);CV_B0_CUR.b0_lo.w1=SEL8_B0_64(b0_lo.w1);
CV_B0_CUR.b0_lo.w2=SEL8_B0_64(b0_lo.w2);CV_B0_CUR.b0_lo.w3=SEL8_B0_64(b0_lo.w3);
CV_B0_CUR.b0_hi.w0=SEL8_B0_64(b0_hi.w0);CV_B0_CUR.b0_hi.w1=SEL8_B0_64(b0_hi.w1);
CV_B0_CUR.b0_hi.w2=SEL8_B0_64(b0_hi.w2);CV_B0_CUR.b0_hi.w3=SEL8_B0_64(b0_hi.w3);
CV_B0_CUR.cv3=SEL8_B0_32(cv3);CV_B0_CUR.cv6=SEL8_B0_32(cv6);CV_B0_CUR.cv7=SEL8_B0_32(cv7);
}
ALWAYS_INLINE u32 pat_wire(u16 idx11) {
return 0x7ffc0e07u
| (((u32)(idx11 >> 8) & 7u) << 3)
| (((u32)idx11 & 7u) << 6)
| (((u32)(idx11 >> 3) & 0x1fu) << 13);
}
#define DO4(M) do { M(0); M(1); M(2); M(3); } while (0)
#define DO4_D(M) M(0); M(1); M(2); M(3)
#define SC_HA4(sc, a_pre, a_suf, c_pre, s_pre, s_suf) do { \
if (sc) { \
s_pre##0##s_suf=u256_xnor(a_pre##0##a_suf,c_pre##0);c_pre##0=u256_dm_or(a_pre##0##a_suf,c_pre##0);\
s_pre##1##s_suf=u256_xnor(a_pre##1##a_suf,c_pre##1);c_pre##1=u256_dm_or(a_pre##1##a_suf,c_pre##1);\
s_pre##2##s_suf=u256_xnor(a_pre##2##a_suf,c_pre##2);c_pre##2=u256_dm_or(a_pre##2##a_suf,c_pre##2);\
s_pre##3##s_suf=u256_xnor(a_pre##3##a_suf,c_pre##3);c_pre##3=u256_dm_or(a_pre##3##a_suf,c_pre##3);\
} else { \
s_pre##0##s_suf=u256_xor(a_pre##0##a_suf,c_pre##0);c_pre##0=u256_and(a_pre##0##a_suf,c_pre##0);\
s_pre##1##s_suf=u256_xor(a_pre##1##a_suf,c_pre##1);c_pre##1=u256_and(a_pre##1##a_suf,c_pre##1);\
s_pre##2##s_suf=u256_xor(a_pre##2##a_suf,c_pre##2);c_pre##2=u256_and(a_pre##2##a_suf,c_pre##2);\
s_pre##3##s_suf=u256_xor(a_pre##3##a_suf,c_pre##3);c_pre##3=u256_and(a_pre##3##a_suf,c_pre##3);\
} \
} while (0)
ALWAYS_INLINE void s2_prefix_4blk(void) {
EV2S_SC=add16((u16)(S2P_CW2 & 0x7ffu),(u16)(S2P_CN2 & 0x7ffu));
#define S2P_1BLK(B) do { \
V0=VZ;if (S2P_CW2 & 1u) {S2P_u0_##B=vn(CUR_B##B##_A0.v);V0=CUR_B##B##_A0.v;} else {S2P_u0_##B=CUR_B##B##_A0.v;}if ((u1)((S2P_CW2>>1)&1u)) {S2P_u1_##B=vxn(CUR_B##B##_A1.v,V0);V0=vd(CUR_B##B##_A1.v,V0);} else {S2P_u1_##B=vx(CUR_B##B##_A1.v,V0);V0=va(CUR_B##B##_A1.v,V0);}if ((u1)((S2P_CW2>>2)&1u)) {S2P_u2_##B=vxn(CUR_B##B##_A2.v,V0);V0=vd(CUR_B##B##_A2.v,V0);} else {S2P_u2_##B=vx(CUR_B##B##_A2.v,V0);V0=va(CUR_B##B##_A2.v,V0);}if ((u1)((S2P_CW2>>3)&1u)) {S2P_u3_##B=vxn(CUR_B##B##_A3.v,V0);V0=vd(CUR_B##B##_A3.v,V0);} else {S2P_u3_##B=vx(CUR_B##B##_A3.v,V0);V0=va(CUR_B##B##_A3.v,V0);}if ((u1)((S2P_CW2>>4)&1u)) {S2P_u4_##B=vxn(CUR_B##B##_A4.v,V0);V0=vd(CUR_B##B##_A4.v,V0);} else {S2P_u4_##B=vx(CUR_B##B##_A4.v,V0);V0=va(CUR_B##B##_A4.v,V0);}if ((u1)((S2P_CW2>>5)&1u)) {S2P_u5_##B=vxn(CUR_B##B##_A5.v,V0);V0=vd(CUR_B##B##_A5.v,V0);} else {S2P_u5_##B=vx(CUR_B##B##_A5.v,V0); \
V0=va(CUR_B##B##_A5.v,V0);}if ((u1)((S2P_CW2>>6)&1u)) {S2P_u6_##B=vxn(CUR_B##B##_A6.v,V0);V0=vd(CUR_B##B##_A6.v,V0);} else {S2P_u6_##B=vx(CUR_B##B##_A6.v,V0);V0=va(CUR_B##B##_A6.v,V0);}if ((u1)((S2P_CW2>>7)&1u)) {S2P_u7_##B=vxn(CUR_B##B##_A7.v,V0);V0=vd(CUR_B##B##_A7.v,V0);} else {S2P_u7_##B=vx(CUR_B##B##_A7.v,V0);V0=va(CUR_B##B##_A7.v,V0);}if ((u1)((S2P_CW2>>8)&1u)) {S2P_u8_##B=vxn(CUR_B##B##_A8.v,V0);V0=vd(CUR_B##B##_A8.v,V0);} else {S2P_u8_##B=vx(CUR_B##B##_A8.v,V0);V0=va(CUR_B##B##_A8.v,V0);}if ((u1)((S2P_CW2>>9)&1u)) {S2P_u9_##B=vxn(CUR_B##B##_A9.v,V0);V0=vd(CUR_B##B##_A9.v,V0);} else {S2P_u9_##B=vx(CUR_B##B##_A9.v,V0);V0=va(CUR_B##B##_A9.v,V0);}if ((u1)((S2P_CW2>>10)&1u)) {S2P_u10_##B=vxn(CUR_B##B##_A10.v,V0);V0=vd(CUR_B##B##_A10.v,V0);} else {S2P_u10_##B=vx(CUR_B##B##_A10.v,V0);V0=va(CUR_B##B##_A10.v,V0);}V1=VZ;if (EV2S_SC & 1u) {S2P_z0_##B=CUR_B##B##_A0.v;V1=vn(CUR_B##B##_A0.v); \
} else {S2P_z0_##B=vn(CUR_B##B##_A0.v);}if ((u1)((EV2S_SC>>1)&1u)) {S2P_z1_##B=vxn(CUR_B##B##_D1.v,V1);V1=vd(CUR_B##B##_D1.v,V1);} else {S2P_z1_##B=vx(CUR_B##B##_D1.v,V1);V1=va(CUR_B##B##_D1.v,V1);}if ((u1)((EV2S_SC>>2)&1u)) {S2P_z2_##B=vxn(CUR_B##B##_D2.v,V1);V1=vd(CUR_B##B##_D2.v,V1);} else {S2P_z2_##B=vx(CUR_B##B##_D2.v,V1);V1=va(CUR_B##B##_D2.v,V1);}if ((u1)((EV2S_SC>>3)&1u)) {S2P_z3_##B=vxn(CUR_B##B##_D3.v,V1);V1=vd(CUR_B##B##_D3.v,V1);} else {S2P_z3_##B=vx(CUR_B##B##_D3.v,V1);V1=va(CUR_B##B##_D3.v,V1);}if ((u1)((EV2S_SC>>4)&1u)) {S2P_z4_##B=vxn(CUR_B##B##_D4.v,V1);V1=vd(CUR_B##B##_D4.v,V1);} else {S2P_z4_##B=vx(CUR_B##B##_D4.v,V1);V1=va(CUR_B##B##_D4.v,V1);}if ((u1)((EV2S_SC>>5)&1u)) {S2P_z5_##B=vxn(CUR_B##B##_D5.v,V1);V1=vd(CUR_B##B##_D5.v,V1);} else {S2P_z5_##B=vx(CUR_B##B##_D5.v,V1);V1=va(CUR_B##B##_D5.v,V1);}if ((u1)((EV2S_SC>>6)&1u)) {S2P_z6_##B=vxn(CUR_B##B##_D6.v,V1); \
V1=vd(CUR_B##B##_D6.v,V1);} else {S2P_z6_##B=vx(CUR_B##B##_D6.v,V1);V1=va(CUR_B##B##_D6.v,V1);}if ((u1)((EV2S_SC>>7)&1u)) {S2P_z7_##B=vxn(CUR_B##B##_D7.v,V1);V1=vd(CUR_B##B##_D7.v,V1);} else {S2P_z7_##B=vx(CUR_B##B##_D7.v,V1);V1=va(CUR_B##B##_D7.v,V1);}if ((u1)((EV2S_SC>>8)&1u)) {S2P_z8_##B=vxn(CUR_B##B##_D8.v,V1);V1=vd(CUR_B##B##_D8.v,V1);} else {S2P_z8_##B=vx(CUR_B##B##_D8.v,V1);V1=va(CUR_B##B##_D8.v,V1);}if ((u1)((EV2S_SC>>9)&1u)) {S2P_z9_##B=vxn(CUR_B##B##_D9.v,V1);V1=vd(CUR_B##B##_D9.v,V1);} else {S2P_z9_##B=vx(CUR_B##B##_D9.v,V1);V1=va(CUR_B##B##_D9.v,V1);}if ((u1)((EV2S_SC>>10)&1u)) {S2P_z10_##B=vxn(CUR_B##B##_D10.v,V1);V1=vd(CUR_B##B##_D10.v,V1);} else {S2P_z10_##B=vx(CUR_B##B##_D10.v,V1);V1=va(CUR_B##B##_D10.v,V1);}V2=vn(V0);V3=va(CUR_B##B##_D11.v,V1);V4=vx(CUR_B##B##_D11.v,V1);if ((EV2S_SC >> 11) & 1u) {S2P_p_##B=vd(vd(CUR_B##B##_D11.v,V1),V2);S2P_q_##B=vo(V3,va(V4,V2)); \
} else {S2P_p_##B=vo(V3,va(V4,V2));S2P_q_##B=va(V3,V2);}S2P_pq_##B=vx(S2P_p_##B,S2P_q_##B);S2P_u18_##B=vx(vx(S2P_u3_##B,S2P_u7_##B),S2P_z0_##B);S2P_u19_##B=vx(vx(S2P_u4_##B,S2P_u8_##B),S2P_z1_##B);S2P_u20_##B=vx(vx(S2P_u5_##B,S2P_u9_##B),S2P_z2_##B);S2P_u21_##B=vx(vx(S2P_u10_##B,S2P_u6_##B),S2P_z3_##B);S2P_t74_##B=vx(S2P_u7_##B,S2P_z4_##B);S2P_t85_##B=vx(S2P_u8_##B,S2P_z5_##B);S2P_t96_##B=vx(S2P_u9_##B,S2P_z6_##B);S2P_pu25_##B=vx(S2P_u10_##B,S2P_z7_##B);S2P_t74z8_##B=vx(S2P_t74_##B,S2P_z8_##B);S2P_pu15_##B=vx(S2P_t74z8_##B,S2P_u5_##B);S2P_t85z9_##B=vx(S2P_t85_##B,S2P_z9_##B);S2P_pu16_##B=vx(S2P_t85z9_##B,S2P_u6_##B);S2P_pu17_##B=vx(vx(S2P_t96_##B,S2P_u7_##B),S2P_z10_##B);S2P_pu22_##B=vx(S2P_u1_##B,S2P_u18_##B);S2P_pu23_##B=vx(S2P_u19_##B,S2P_u2_##B);S2P_pu24_##B=vx(S2P_u20_##B,S2P_u3_##B);S2P_pc18_##B=vx(vx(vx(S2P_u18_##B,S2P_u21_##B),S2P_u4_##B),S2P_pu25_##B); \
S2P_pe25_##B=vx(vx(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B);S2P_pz14_##B=vx(S2P_u0_##B,S2P_u21_##B);S2P_ps022_##B=vx(S2P_u8_##B,S2P_pu25_##B);S2P_t85u19_##B=vx(S2P_t85_##B,S2P_u19_##B);S2P_t96u20_##B=vx(S2P_t96_##B,S2P_u20_##B);S2P_e23_##B=vx(vx(S2P_t74z8_##B,S2P_t85u19_##B),S2P_u9_##B);S2P_e24_##B=vx(vx(S2P_t85z9_##B,S2P_t96u20_##B),S2P_u10_##B);S2P_pe27_##B=vx(vx(S2P_u2_##B,S2P_t96_##B),S2P_t85u19_##B);S2P_pe28_##B=vx(S2P_u3_##B,S2P_t96u20_##B);S2P_Bz11_##B=vx(vx(S2P_u18_##B,S2P_pq_##B),S2P_t74_##B);S2P_pb22_##B=vx(S2P_Bz11_##B,S2P_ps022_##B);S2P_u1t85_##B=vx(S2P_u1_##B,S2P_t85_##B);S2P_t74z8u4_##B=vx(S2P_t74z8_##B,S2P_u4_##B); \
} while (0)
S2P_1BLK(0);S2P_1BLK(1);S2P_1BLK(2);S2P_1BLK(3);
#undef S2P_1BLK
}
ALWAYS_INLINE void mid_eda_sc_4blk(void) {
u256_v R0,R1,R2,R3,R4,R5;
#define MID_1BLK(B) do { \
if (EV2_R7 & 1u) {V0=vn(S2P_u18_##B);V1=vn(S2P_pc18_##B);V2=vd(S2P_u18_##B,V1);} else {V0=S2P_u18_##B;V1=S2P_pc18_##B;V2=va(S2P_u18_##B,V1);}if ((EV2_R7>>1) & 1u) {V3=vn(S2P_u19_##B);V4=vd(S2P_u19_##B,V2);} else {V3=S2P_u19_##B;V4=va(S2P_u19_##B,V2);}if ((EV2_R7>>2) & 1u) {V5=vn(S2P_u20_##B);V6=vd(S2P_u20_##B,V4);} else {V5=S2P_u20_##B;V6=va(S2P_u20_##B,V4);}if ((EV2_R7>>3) & 1u) {V7=vn(S2P_u21_##B);V8=vd(S2P_u21_##B,V6);} else {V7=S2P_u21_##B;V8=va(S2P_u21_##B,V6);}R0=vx(V2,V3);R1=vx(V4,V5);R2=vx(V6,V7);R3=va(V0,V3);R4=va(R3,V5);R5=va(R4,V7);S2M_c18_0_##B=V1;S2M_z19_0_##B=R0;S2M_z20_0_##B=R1;S2M_z21_0_##B=R2;S2M_c22_0_##B=V8;S2M_u15_0_##B=vx(S2P_pu15_##B,R0);S2M_u16_0_##B=vx(S2P_pu16_##B,R1);S2M_u17_0_##B=vx(S2P_pu17_##B,R2);S2M_z14_0_##B=vx(S2P_pz14_##B,S2M_u17_0_##B);S2M_p18_##B=V0;S2M_P20_##B=R3;S2M_P21_##B=R4;S2M_P22_##B=R5; \
} while (0)
MID_1BLK(0);MID_1BLK(1);MID_1BLK(2);MID_1BLK(3);
#undef MID_1BLK
}
NOINLINE void eval_stage2_2s_slow_half_4blk(void) {
u256_v R0,R1,R2,R3,R4,R5,R6;
#define SLW_1BLK(B) do { \
V0=vn(S2P_p_##B);if (EV2_R0_0 & 1u) {V1=S2P_p_##B;} else {V1=V0;}if ((EV2_DL_0>>1)&1u) {if ((EV2_R0_0>>1)&1u) {V2=S2P_p_##B;} else {V2=V0;}} else {if ((EV2_R0_0>>1)&1u) {V2=VO;} else {V2=VZ;}}if ((EV2_DL_0>>2)&1u) {if ((EV2_R0_0>>2)&1u) {V3=S2P_p_##B;} else {V3=V0;}} else {if ((EV2_R0_0>>2)&1u) {V3=VO;} else {V3=VZ;}}if ((EV2_DL_0>>3)&1u) {if ((EV2_R0_0>>3)&1u) {V4=S2P_p_##B;} else {V4=V0;}} else {if ((EV2_R0_0>>3)&1u) {V4=VO;} else {V4=VZ;}}if ((EV2_DL_0>>4)&1u) {if ((EV2_R0_0>>4)&1u) {V5=S2P_p_##B;} else {V5=V0;}} else {if ((EV2_R0_0>>4)&1u) {V5=VO;} else {V5=VZ;}}if ((EV2_DL_0>>5)&1u) {if ((EV2_R0_0>>5)&1u) {V6=S2P_p_##B;} else {V6=V0;}} else {if ((EV2_R0_0>>5)&1u) {V6=VO;} else {V6=VZ;}}if ((EV2_DL_0>>6)&1u) {if ((EV2_R0_0>>6)&1u) {V7=S2P_p_##B;} else {V7=V0;}} else {if ((EV2_R0_0>>6)&1u) {V7=VO;} else {V7=VZ;}}if ((EV2_DL_0>>7)&1u) {if ((EV2_R0_0>>7)&1u) {V8=S2P_p_##B;} else { \
V8=V0;}} else {if ((EV2_R0_0>>7)&1u) {V8=VO;} else {V8=VZ;}}if ((EV2_DL_0>>8)&1u) {if ((EV2_R0_0>>8)&1u) {V9=S2P_p_##B;} else {V9=V0;}} else {if ((EV2_R0_0>>8)&1u) {V9=VO;} else {V9=VZ;}}if ((EV2_DL_0>>9)&1u) {if ((EV2_R0_0>>9)&1u) {V10=S2P_p_##B;} else {V10=V0;}} else {if ((EV2_R0_0>>9)&1u) {V10=VO;} else {V10=VZ;}}if ((EV2_DL_0>>10)&1u) {if ((EV2_R0_0>>10)&1u) {V11=S2P_p_##B;} else {V11=V0;}} else {if ((EV2_R0_0>>10)&1u) {V11=VO;} else {V11=VZ;}}if ((EV2_DL_0>>11)&1u) {if ((EV2_R0_0>>11)&1u) {V12=S2P_p_##B;} else {V12=V0;}} else {if ((EV2_R0_0>>11)&1u) {V12=VO;} else {V12=VZ;}}if ((EV2_DL_0>>12)&1u) {if ((EV2_R0_0>>12)&1u) {V13=S2P_p_##B;} else {V13=V0;}} else {if ((EV2_R0_0>>12)&1u) {V13=VO;} else {V13=VZ;}}if ((EV2_DL_0>>13)&1u) {if ((EV2_R0_0>>13)&1u) {V14=S2P_p_##B;} else {V14=V0;}} else {if ((EV2_R0_0>>13)&1u) {V14=VO;} else {V14=VZ;}}if ((EV2_DL_0>>14)&1u) { \
if ((EV2_R0_0>>14)&1u) {V15=S2P_p_##B;} else {V15=V0;}} else {if ((EV2_R0_0>>14)&1u) {V15=VO;} else {V15=VZ;}}if ((EV2_DL_0>>15)&1u) {if ((EV2_R0_0>>15)&1u) {V16=S2P_p_##B;} else {V16=V0;}} else {if ((EV2_R0_0>>15)&1u) {V16=VO;} else {V16=VZ;}}if ((EV2_DL_0>>16)&1u) {if ((EV2_R0_0>>16)&1u) {V17=S2P_p_##B;} else {V17=V0;}} else {if ((EV2_R0_0>>16)&1u) {V17=VO;} else {V17=VZ;}}if ((EV2_DL_0>>17)&1u) {if ((EV2_R0_0>>17)&1u) {V18=S2P_p_##B;} else {V18=V0;}} else {if ((EV2_R0_0>>17)&1u) {V18=VO;} else {V18=VZ;}}if ((EV2_DL_0>>18)&1u) {if ((EV2_R0_0>>18)&1u) {V19=S2P_p_##B;} else {V19=V0;}} else {if ((EV2_R0_0>>18)&1u) {V19=VO;} else {V19=VZ;}}R0=va(V8,S2P_u18_##B);V20=vx(V8,S2P_u18_##B);R1=va(V9,S2P_u19_##B);R2=vx(V9,S2P_u19_##B);R3=va(V10,S2P_u20_##B);R4=vx(V10,S2P_u20_##B);R5=va(V11,S2P_u21_##B);V54=vx(V11,S2P_u21_##B);V21=vx(S2P_pc18_##B,V8);R6=vo(R0,va(V21,V20));V22=vx(R6,R2); \
R0=vo(R1,va(R6,R2));V23=vx(R0,R4);R1=vo(R3,va(R0,R4));V24=vx(R1,V54);V25=vo(R5,va(R1,V54));V26=va(V20,R2);V27=va(V26,R4);V28=va(V27,V54);V29=vx(S2P_pu15_##B,V22);V30=vx(S2P_pu16_##B,V23);V31=vx(S2P_pu17_##B,V24);V32=vx(S2P_pz14_##B,V31);V35=vx(V4,V32);V33=VZ;V34=VZ;for (EV2S_u14=0;EV2S_u14 < 2;EV2S_u14++) {if (EV2S_u14) {V36=vn(V21);V37=vx(V22,V20);V38=vx(V23,V26);V39=vx(V24,V27);V40=vx(V25,V28);V41=vx(V29,V20);V42=vx(V30,V26);V43=vx(V31,V27);V44=vxn(V35,V27);V45=vo(V4,V44);V46=vn(S2P_pu25_##B);V47=vn(S2P_u18_##B);V48=vn(S2P_ps022_##B);V49=vn(S2P_u3_##B);} else {V36=V21;V37=V22;V38=V23;V39=V24;V40=V25;V41=V29;V42=V30;V43=V31;V44=V35;V45=va(V4,V44);V46=S2P_pu25_##B;V47=S2P_u18_##B;V48=S2P_ps022_##B;V49=S2P_u3_##B;}V_FA_A=(V5);V_FA_P=vx(V_FA_A,(V41));R0=vx((V45),V_FA_P);R1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V45))));V_FA_A=(V6);V_FA_P=vx(V_FA_A,(V42));R2=vx((R1),V_FA_P); \
R3=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R1))));V_FA_A=(V7);V_FA_P=vx(V_FA_A,(V43));R1=vx((R3),V_FA_P);R4=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R3))));R3=vx(S2P_pu22_##B,R0);V61=vx(S2P_pu23_##B,R2);V60=vx(S2P_pu24_##B,R1);V59=vx(R3,S2P_t74_##B);V57=vx(V61,S2P_t85_##B);V54=vx(V60,S2P_t96_##B);V58=vx(vx(R3,S2P_u5_##B),V37);V55=vx(vx(V61,S2P_u6_##B),V38);V56=vx(vx(V60,S2P_u7_##B),V39);V_FA_A=(V1);V_FA_P=vx(V_FA_A,(V59));R5=vx((S2P_q_##B),V_FA_P);R6=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(S2P_q_##B))));V_FA_A=(V2);V_FA_P=vx(V_FA_A,(V57));R1=vx((R6),V_FA_P);R2=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R6))));V_FA_A=(V3);V_FA_P=vx(V_FA_A,(V54));R6=vx((R2),V_FA_P);R0=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R2))));R2=vx(V47,R5);R5=vx(vx(V41,S2P_u19_##B),R1);R1=vx(vx(V42,S2P_u20_##B),R6);V50=vo(vx(R4,V36),vx(R0,V44));V51=V40;V_FA_A=(V12);V_FA_P=vx(V_FA_A,(R3));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51)))); \
V50=vo(V50,vx(V52,vx(R2,V48)));V_FA_A=(V13);V_FA_P=vx(V_FA_A,(V61));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51))));V50=vo(V50,vx(V52,vx(vx(R5,S2P_u9_##B),V58)));V_FA_A=(V14);V_FA_P=vx(V_FA_A,(V60));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51))));V50=vo(V50,vx(V52,vx(vx(R1,S2P_u10_##B),V55)));V_FA_A=(V15);V_FA_P=vx(V_FA_A,(V46));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51))));V50=vo(V50,vx(V52,vx(vx(S2P_u0_##B,V59),V56)));V_FA_A=(V16);V_FA_P=vx(V_FA_A,(V58));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51))));V50=vo(V50,vx(V52,vx(vx(S2P_u1_##B,V57),R2)));V_FA_A=(V17);V_FA_P=vx(V_FA_A,(V55));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51))));V50=vo(V50,vx(V52,vx(vx(S2P_u2_##B,V54),R5)));V_FA_A=(V18);V_FA_P=vx(V_FA_A,(V56));V52=vx((V51),V_FA_P);V51=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V51)))); \
V50=vo(V50,vx(V52,vx(V49,R1)));R0=vx(vx(V51,V19),R2);V53=vn(vo(V50,vx(vx(R0,S2P_u4_##B),V41)));if (EV2S_u14 == 0) {V33=V53;} else {V34=V53;}}if (!EV2_ISHI) {S2_H0_##B.v=V33;S2_H1_##B.v=V34;} else {S2_H2_##B.v=V33;S2_H3_##B.v=V34;} \
} while (0)
SLW_1BLK(0);SLW_1BLK(1);SLW_1BLK(2);SLW_1BLK(3);
#undef SLW_1BLK
}
NOINLINE void eval_stage2_2s_fast_half_4blk(void) {
u256_v R0;
EV2_R7=(EV2_R0_0 >> 7) & 0xfu;mid_eda_sc_4blk();
EV2S_o=(EV2_CAT==0u)?1u:(EV2_CAT==1u)?0u:(u1)(EV2_R0_0&1u);EV2S_r12iv=(EV2_CAT==0u)?0u:(EV2_CAT==1u)?1u:(u1)((EV2_DL_0>>1)&1u);EV2S_r13iv=(EV2_CAT==0u)?0u:(u1)((EV2_DL_0>>2)&1u);
#define S2F2_1BLK(B) do { \
V0=vn(S2P_p_##B);V1=S2M_u15_0_##B;V2=vx(S2M_u15_0_##B,S2M_p18_##B);V3=S2M_u16_0_##B;V4=vx(S2M_u16_0_##B,S2M_P20_##B);V5=S2M_u17_0_##B;V6=vx(S2M_u17_0_##B,S2M_P21_##B);V7=vx(S2M_z14_0_##B,S2M_P21_##B);V8=S2M_c18_0_##B;V9=vn(S2M_c18_0_##B);if (EV2_CAT <= 1u) {if ((EV2_R0_0>>3)&1u) {V10=vn(S2M_z14_0_##B);V11=V10;V12=V7;V13=VO;if ((EV2_R0_0>>4)&1u) {V14=V2;V15=VO;V16=vxn(V1,V11);V17=vd(V1,V11);} else {V14=vn(V2);V15=V2;V16=vx(V1,V11);V17=va(V1,V11);}} else {V10=S2M_z14_0_##B;V11=VZ;V12=vn(V7);V13=V12;if ((EV2_R0_0>>4)&1u) {V16=vn(V1);V17=V1;V14=vxn(V2,V13);V15=vd(V2,V13);} else {V16=V1;V17=VZ;V14=vx(V2,V13);V15=va(V2,V13);}}if ((EV2_R0_0>>5)&1u) {V18=vxn(V3,V17);V19=vd(V3,V17);V20=vxn(V4,V15);V21=vd(V4,V15);} else {V18=vx(V3,V17);V19=va(V3,V17);V20=vx(V4,V15);V21=va(V4,V15);}if ((EV2_R0_0>>6)&1u) {V22=vxn(V5,V19);V23=vd(V5,V19);V24=vxn(V6,V21);V25=vd(V6,V21);} else {V22=vx(V5,V19); \
V23=va(V5,V19);V24=vx(V6,V21);V25=va(V6,V21);}} else {if ((EV2_DL_0>>3)&1u) {if ((EV2_R0_0>>3)&1u) {V26=S2P_p_##B;} else {V26=V0;}V10=vx(V26,S2M_z14_0_##B);V11=va(V26,V10);V12=vxn(V26,V7);V13=vo(V26,V12);} else if ((EV2_R0_0>>3)&1u) {V10=vn(S2M_z14_0_##B);V11=V10;V12=V7;V13=VO;} else {V10=S2M_z14_0_##B;V11=VZ;V12=vn(V7);V13=V12;}if ((EV2_DL_0>>4)&1u) {if ((EV2_R0_0>>4)&1u) {V26=S2P_p_##B;} else {V26=V0;}V_FA_A=(V26);V_FA_P=vx(V_FA_A,(V1));V16=vx((V11),V_FA_P);V17=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V11))));V_FA_A=(V26);V_FA_P=vx(V_FA_A,(V2));V14=vx((V13),V_FA_P);V15=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V13))));} else if ((EV2_R0_0>>4)&1u) {V16=vxn(V1,V11);V17=vd(V1,V11);V14=vxn(V2,V13);V15=vd(V2,V13);} else {V16=vx(V1,V11);V17=va(V1,V11);V14=vx(V2,V13);V15=va(V2,V13);}if ((EV2_DL_0>>5)&1u) {if ((EV2_R0_0>>5)&1u) {V26=S2P_p_##B;} else {V26=V0;}V_FA_A=(V26);V_FA_P=vx(V_FA_A,(V3)); \
V18=vx((V17),V_FA_P);V19=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V17))));V_FA_A=(V26);V_FA_P=vx(V_FA_A,(V4));V20=vx((V15),V_FA_P);V21=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V15))));} else if ((EV2_R0_0>>5)&1u) {V18=vxn(V3,V17);V19=vd(V3,V17);V20=vxn(V4,V15);V21=vd(V4,V15);} else {V18=vx(V3,V17);V19=va(V3,V17);V20=vx(V4,V15);V21=va(V4,V15);}if ((EV2_DL_0>>6)&1u) {if ((EV2_R0_0>>6)&1u) {V26=S2P_p_##B;} else {V26=V0;}V_FA_A=(V26);V_FA_P=vx(V_FA_A,(V5));V22=vx((V19),V_FA_P);V23=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V19))));V_FA_A=(V26);V_FA_P=vx(V_FA_A,(V6));V24=vx((V21),V_FA_P);V25=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V21))));} else if ((EV2_R0_0>>6)&1u) {V22=vxn(V5,V19);V23=vd(V5,V19);V24=vxn(V6,V21);V25=vd(V6,V21);} else {V22=vx(V5,V19);V23=va(V5,V19);V24=vx(V6,V21);V25=va(V6,V21);}}V27=vx(S2P_pu22_##B,V16);V28=vx(S2P_pu22_##B,V14);V29=vx(S2P_pu23_##B,V18);V30=vx(S2P_pu23_##B,V20);V31=vx(S2P_pu24_##B,V22); \
V32=vx(S2P_pu24_##B,V24);V33=vx(V27,S2P_t74_##B);V34=vx(V28,S2P_t74_##B);V35=vx(V29,S2P_t85_##B);V36=vx(V30,S2P_t85_##B);V37=vx(V31,S2P_t96_##B);V38=vx(V32,S2P_t96_##B);V39=vx(S2P_u5_##B,S2M_z19_0_##B);V40=vx(V39,S2M_p18_##B);V41=vx(S2P_u6_##B,S2M_z20_0_##B);V42=vx(V41,S2M_P20_##B);V43=vx(S2P_u7_##B,S2M_z21_0_##B);V44=vx(V43,S2M_P21_##B);V45=S2P_e23_##B;V46=S2P_e24_##B;V47=vx(vx(V41,S2P_pe27_##B),S2M_u15_0_##B);V48=vx(vx(V43,S2P_pe28_##B),S2M_u16_0_##B);if (EV2S_o) {V49=vo(S2P_q_##B,va(S2P_p_##B,V33));V50=vo(S2P_q_##B,va(S2P_p_##B,V34));V51=S2P_Bz11_##B;V52=S2P_pb22_##B;} else {R0=vn(S2P_pq_##B);V49=va(R0,V33);V50=va(R0,V34);V51=vn(S2P_Bz11_##B);V52=vn(S2P_pb22_##B);}if (EV2S_r12iv) {if ((EV2_R0_0>>1)&1u) {V26=S2P_p_##B;} else {V26=V0;}V_CT0=vx(V26,V35);V_CT1=vx(V26,V36);V53=vo(va(V26,V35),va(V49,V_CT0));V54=vo(va(V26,V36),va(V50,V_CT1));V45=vx(V45,V26);V47=vx(V47,V26); \
} else if ((EV2_R0_0>>1)&1u) {V53=vd(V35,V49);V54=vd(V36,V50);V45=vn(V45);V47=vn(V47);} else {V53=va(V35,V49);V54=va(V36,V50);}if (EV2S_r13iv) {if ((EV2_R0_0>>2)&1u) {V26=S2P_p_##B;} else {V26=V0;}V_CT0=vx(V26,V37);V_CT1=vx(V26,V38);V55=vo(va(V26,V37),va(V53,V_CT0));V56=vo(va(V26,V38),va(V54,V_CT1));V46=vx(V46,V26);V48=vx(V48,V26);} else if ((EV2_R0_0>>2)&1u) {V55=vd(V37,V53);V56=vd(V38,V54);V46=vn(V46);V48=vn(V48);} else {V55=va(V37,V53);V56=va(V38,V54);}V57=vx(S2M_c22_0_##B,S2M_P22_##B);R0=vx(V51,V39);V58=vx(S2M_c22_0_##B,V52);V59=vx(S2P_pe25_##B,S2M_z21_0_##B);V60=vx(R0,S2P_u1t85_##B);V61=vx(R0,S2P_t74z8u4_##B);if ((EV2_R0_0>>11)&1u) {V58=vn(V58);}if ((EV2_R0_0>>12)&1u) {V45=vn(V45);}if ((EV2_R0_0>>13)&1u) {V46=vn(V46);}if ((EV2_R0_0>>14)&1u) {V59=vn(V59);}if ((EV2_R0_0>>15)&1u) {V60=vn(V60);}if ((EV2_R0_0>>16)&1u) {V47=vn(V47);}if ((EV2_R0_0>>17)&1u) {V48=vn(V48);} \
if ((EV2_R0_0>>18)&1u) {V61=vn(V61);}R0=vx(V58,S2M_P22_##B);V62=vxn(V59,S2M_P21_##B);V63=vxn(V60,S2M_p18_##B);V64=vx(vx(V47,S2M_P20_##B),S2M_p18_##B);V65=vxn(vx(V48,S2M_P21_##B),S2M_P20_##B);V66=vxn(V61,S2M_p18_##B);V67=S2P_pu25_##B;V68=vn(S2P_pu25_##B);V69=vx(V27,V39);V70=vx(V28,V40);V71=vx(V29,V41);V72=vx(V30,V42);V73=vx(V31,V43);V74=vx(V32,V44);V75=S2M_c22_0_##B;V76=V57;V77=vo(V58,vo(vx(V23,V8),vx(V55,V10)));V78=vo(R0,vo(vx(V25,V9),vx(V56,V12)));if ((EV2_R0_0>>11)&1u) {V75=vd(V27,V75);V76=vd(V28,V76);} else {V75=va(V27,V75);V76=va(V28,V76);}V77=vo(V77,vx(vx(V45,V75),vx(V49,V27)));V78=vo(V78,vx(vx(V45,V76),vx(V50,V28)));if ((EV2_R0_0>>12)&1u) {V75=vd(V29,V75);V76=vd(V30,V76);} else {V75=va(V29,V75);V76=va(V30,V76);}V77=vo(V77,vx(vx(V46,V75),vx(V53,V29)));V78=vo(V78,vx(vx(V46,V76),vx(V54,V30)));if ((EV2_R0_0>>13)&1u) {V75=vd(V31,V75);V76=vd(V32,V76);} else {V75=va(V31,V75); \
V76=va(V32,V76);}V77=vo(V77,vx(vx(V59,V75),vx(V27,V31)));V78=vo(V78,vx(vx(V62,V76),vx(V28,V32)));if ((EV2_R0_0>>14)&1u) {V75=vd(V67,V75);V76=vd(V68,V76);} else {V75=va(V67,V75);V76=va(V68,V76);}V77=vo(V77,vx(vx(V60,V75),V29));V78=vo(V78,vx(vx(V63,V76),V30));if ((EV2_R0_0>>15)&1u) {V75=vd(V69,V75);V76=vd(V70,V76);} else {V75=va(V69,V75);V76=va(V70,V76);}V77=vo(V77,vx(vx(V47,V75),vx(V49,V31)));V78=vo(V78,vx(vx(V64,V76),vx(V50,V32)));if ((EV2_R0_0>>16)&1u) {V75=vd(V71,V75);V76=vd(V72,V76);} else {V75=va(V71,V75);V76=va(V72,V76);}V77=vo(V77,vx(vx(V48,V75),V53));V78=vo(V78,vx(vx(V65,V76),V54));if ((EV2_R0_0>>17)&1u) {V75=vd(V73,V75);V76=vd(V74,V76);} else {V75=va(V73,V75);V76=va(V74,V76);}V77=vo(V77,vx(vx(V61,V75),V27));V78=vo(V78,vx(vx(V66,V76),V28));if (!EV2_ISHI) {S2_H0_##B.v=vn(V77);S2_H1_##B.v=vn(V78);} else {S2_H2_##B.v=vn(V77);S2_H3_##B.v=vn(V78);} \
} while (0)
S2F2_1BLK(0);S2F2_1BLK(1);S2F2_1BLK(2);S2F2_1BLK(3);
#undef S2F2_1BLK
}
ALWAYS_INLINE void eval_stage2_4s_fast_4blk(void) {
u256_v R0;
EV2_R7=(EV2_R0_0 >> 7) & 0xfu;mid_eda_sc_4blk();
#define S2F4_1BLK(B) do { \
V0=vn(S2P_p_##B);V1=S2M_u15_0_##B;V2=vx(S2M_u15_0_##B,S2M_p18_##B);V3=S2M_u16_0_##B;V4=vx(S2M_u16_0_##B,S2M_P20_##B);V5=S2M_u17_0_##B;V6=vx(S2M_u17_0_##B,S2M_P21_##B);V7=vx(S2M_z14_0_##B,S2M_P21_##B);V8=S2M_c18_0_##B;V9=vn(S2M_c18_0_##B);V66=vx(S2P_u5_##B,S2M_z19_0_##B);V67=vx(V66,S2M_p18_##B);if (!((EV2_R0_0 >> 3) & 1u)) {V10=S2M_z14_0_##B;V11=VZ;V12=vn(V7);V13=V12;V14=vn(S2M_z14_0_##B);V15=V14;V16=V7;V17=VO;if ((EV2_R0_0>>4)&1u) {V18=vn(V1);V19=V1;V20=vxn(V2,V13);V21=vd(V2,V13);V22=vxn(V1,V15);V23=vd(V1,V15);V24=V2;V25=VO;if ((EV2_R0_0>>5)&1u) {V26=vxn(V3,V19);V27=vd(V3,V19);V28=vxn(V4,V21);V29=vd(V4,V21);V30=vxn(V3,V23);V31=vd(V3,V23);V32=V4;V33=VO;}else {V26=vx(V3,V19);V27=va(V3,V19);V28=vx(V4,V21);V29=va(V4,V21);V30=vx(V3,V23);V31=va(V3,V23);V32=vn(V4);V33=V4;}} else {V18=V1;V19=VZ;V20=vx(V2,V13);V21=va(V2,V13);V22=vx(V1,V15);V23=va(V1,V15);V24=vn(V2);V25=V2;if ((EV2_R0_0>>5)&1u) {V26=vn(V3);V27=V3;V28=vxn(V4,V21);V29=vd(V4,V21);V30=vxn(V3,V23);V31=vd(V3,V23);V32=vxn(V4,V25);V33=vd(V4,V25);}else {V26=V3;V27=VZ;V28=vx(V4,V21);V29=va(V4,V21);V30=vx(V3,V23);V31=va(V3,V23);V32=vx(V4,V25);V33=va(V4,V25);}}if ((EV2_R0_0>>6)&1u) {V34=vxn(V5,V27);V35=vd(V5,V27);V36=vxn(V6,V29);V37=vd(V6,V29);V38=vxn(V5,V31);V39=vd(V5,V31);V40=vxn(V6,V33);V41=vd(V6,V33);}else {V34=vx(V5,V27);V35=va(V5,V27);V36=vx(V6,V29);V37=va(V6,V29);V38=vx(V5,V31);V39=va(V5,V31);V40=vx(V6,V33);V41=va(V6,V33);}V42=vx(S2P_pu22_##B,V18);V43=vx(S2P_pu22_##B,V20);V44=vx(S2P_pu22_##B,V22);V45=vx(S2P_pu22_##B,V24);V104=vx(V42,V66);V105=vx(V43,V67);V106=vx(V44,V66);V107=vn(V104);} else {V14=S2M_z14_0_##B;V15=VZ;V16=vn(V7);V17=V16;V10=vn(S2M_z14_0_##B);V11=V10;V12=V7;V13=VO;if ((EV2_R0_0>>4)&1u) {V18=vxn(V1,V11);V19=vd(V1,V11);V20=V2;V21=VO;V22=V1;V23=VZ;V24=vx(V2,V17);V25=va(V2,V17);if ((EV2_R0_0>>5)&1u) {V26=vxn(V3,V19);V27=vd(V3,V19);V28=V4;V29=VO;} else {V26=vx(V3,V19);V27=va(V3,V19);V28=vn(V4);V29=V4;}if ((EV2_R0_1>>5)&1u) {V30=vn(V3);V31=V3;V32=vxn(V4,V25);V33=vd(V4,V25);} else {V30=V3;V31=VZ;V32=vx(V4,V25);V33=va(V4,V25);}} else {V18=vx(V1,V11);V19=va(V1,V11);V20=vn(V2);V21=V2;V22=vn(V1);V23=V1;V24=vxn(V2,V17);V25=vd(V2,V17);if ((EV2_R0_0>>5)&1u) {V26=vxn(V3,V19);V27=vd(V3,V19);V28=vxn(V4,V21);V29=vd(V4,V21);}else {V26=vx(V3,V19);V27=va(V3,V19);V28=vx(V4,V21);V29=va(V4,V21);}if ((EV2_R0_1>>5)&1u) {V30=vxn(V3,V23);V31=vd(V3,V23);V32=vxn(V4,V25);V33=vd(V4,V25);}else {V30=vx(V3,V23);V31=va(V3,V23);V32=vx(V4,V25);V33=va(V4,V25);}}if ((EV2_R0_0>>6)&1u) {V34=vxn(V5,V27);V35=vd(V5,V27);V36=vxn(V6,V29);V37=vd(V6,V29);} else {V34=vx(V5,V27);V35=va(V5,V27);V36=vx(V6,V29);V37=va(V6,V29);}if ((EV2_R0_1>>6)&1u) {V38=vxn(V5,V31);V39=vd(V5,V31);V40=vxn(V6,V33);V41=vd(V6,V33);} else {V38=vx(V5,V31);V39=va(V5,V31);V40=vx(V6,V33);V41=va(V6,V33);}V42=vx(S2P_pu22_##B,V18);V43=vx(S2P_pu22_##B,V20);V44=vx(S2P_pu22_##B,V22);V45=vx(S2P_pu22_##B,V24);V104=vx(V42,V66);V105=vx(V43,V67);V106=V105;V107=vx(V45,V67);}V46=vx(S2P_pu23_##B,V26);V47=vx(S2P_pu23_##B,V28);V48=vx(S2P_pu23_##B,V30);V49=vx(S2P_pu23_##B,V32);V50=vx(S2P_pu24_##B,V34); \
V51=vx(S2P_pu24_##B,V36);V52=vx(S2P_pu24_##B,V38);V53=vx(S2P_pu24_##B,V40);V54=vx(V42,S2P_t74_##B);V55=vx(V43,S2P_t74_##B);V56=vx(V44,S2P_t74_##B);V57=vx(V45,S2P_t74_##B);V58=vx(V46,S2P_t85_##B);V59=vx(V47,S2P_t85_##B);V60=vx(V48,S2P_t85_##B);V61=vx(V49,S2P_t85_##B);V62=vx(V50,S2P_t96_##B);V63=vx(V51,S2P_t96_##B);V64=vx(V52,S2P_t96_##B);V65=vx(V53,S2P_t96_##B);V68=vx(S2P_u6_##B,S2M_z20_0_##B);V69=vx(V68,S2M_P20_##B);V70=vx(S2P_u7_##B,S2M_z21_0_##B);V71=vx(V70,S2M_P21_##B);V72=S2P_e23_##B;V73=S2P_e24_##B;V74=vx(vx(V68,S2P_pe27_##B),S2M_u15_0_##B);V75=vx(vx(V70,S2P_pe28_##B),S2M_u16_0_##B);if (EV2_CAT == 0u || EV2_CAT == 2u) {V76=S2P_Bz11_##B;V77=S2P_pb22_##B;V78=vo(S2P_q_##B,va(S2P_p_##B,V54));V79=vo(S2P_q_##B,va(S2P_p_##B,V55));V80=vo(S2P_q_##B,va(S2P_p_##B,V56));V81=vo(S2P_q_##B,va(S2P_p_##B,V57));if ((EV2_R0_0>>1)&1u) { \
V82=vd(V58,V78);V83=vd(V59,V79);V84=vd(V60,V80);V85=vd(V61,V81);V72=vn(V72);V74=vn(V74);} else {V82=va(V58,V78);V83=va(V59,V79);V84=va(V60,V80);V85=va(V61,V81);}if ((EV2_R0_0>>2)&1u) {V86=vd(V62,V82);V87=vd(V63,V83);V88=vd(V64,V84);V89=vd(V65,V85);V73=vn(V73);V75=vn(V75);} else {V86=va(V62,V82);V87=va(V63,V83);V88=va(V64,V84);V89=va(V65,V85);}} else {R0=vn(S2P_pq_##B);V76=vn(S2P_Bz11_##B);V77=vn(S2P_pb22_##B);V78=va(R0,V54);V79=va(R0,V55);V80=va(R0,V56);V81=va(R0,V57);if ((EV2_R0_0>>1)&1u) {V90=S2P_p_##B;} else {V90=V0;}V82=vo(va(V90,V58),va(V78,vx(V90,V58)));V83=vo(va(V90,V59),va(V79,vx(V90,V59)));V84=vo(va(V90,V60),va(V80,vx(V90,V60)));V85=vo(va(V90,V61),va(V81,vx(V90,V61)));V72=vx(V72,V90);V74=vx(V74,V90);if ((EV2_DL_0>>2)&1u) {if ((EV2_R0_0>>2)&1u) {V91=S2P_p_##B;} else {V91=V0;}V86=vo(va(V91,V62),va(V82,vx(V91,V62)));V87=vo(va(V91,V63),va(V83,vx(V91,V63))); \
V88=vo(va(V91,V64),va(V84,vx(V91,V64)));V89=vo(va(V91,V65),va(V85,vx(V91,V65)));V73=vx(V73,V91);V75=vx(V75,V91);} else if ((EV2_R0_0>>2)&1u) {V86=vd(V62,V82);V87=vd(V63,V83);V88=vd(V64,V84);V89=vd(V65,V85);V73=vn(V73);V75=vn(V75);} else {V86=va(V62,V82);V87=va(V63,V83);V88=va(V64,V84);V89=va(V65,V85);}}V92=vx(S2M_c22_0_##B,S2M_P22_##B);R0=vx(V76,V66);V93=vx(S2M_c22_0_##B,V77);V94=vx(S2P_pe25_##B,S2M_z21_0_##B);V95=vx(R0,S2P_u1t85_##B);V96=vx(R0,S2P_t74z8u4_##B);if ((EV2_R0_0>>11)&1u) {V93=vn(V93);}if ((EV2_R0_0>>12)&1u) {V72=vn(V72);}if ((EV2_R0_0>>13)&1u) {V73=vn(V73);}if ((EV2_R0_0>>14)&1u) {V94=vn(V94);}if ((EV2_R0_0>>15)&1u) {V95=vn(V95);}if ((EV2_R0_0>>16)&1u) {V74=vn(V74);}if ((EV2_R0_0>>17)&1u) {V75=vn(V75);}if ((EV2_R0_0>>18)&1u) {V96=vn(V96);}R0=vx(V93,S2M_P22_##B);V97=vxn(V94,S2M_P21_##B);V98=vxn(V95,S2M_p18_##B);V99=vx(vx(V74,S2M_P20_##B),S2M_p18_##B); \
V100=vxn(vx(V75,S2M_P21_##B),S2M_P20_##B);V101=vxn(V96,S2M_p18_##B);V102=S2P_pu25_##B;V103=vn(S2P_pu25_##B);V108=vx(V46,V68);V109=vx(V47,V69);V110=vx(V48,V68);V111=vx(V49,V69);V112=vx(V50,V70);V113=vx(V51,V71);V114=vx(V52,V70);V115=vx(V53,V71);V116=S2M_c22_0_##B;V117=V92;V118=S2M_c22_0_##B;V119=V92;V120=vo(V93,vo(vx(V35,V8),vx(V86,V10)));V121=vo(R0,vo(vx(V37,V9),vx(V87,V12)));V122=vo(V93,vo(vx(V39,V8),vx(V88,V14)));V123=vo(R0,vo(vx(V41,V9),vx(V89,V16)));if ((EV2_R0_0>>11)&1u) {V116=vd(V42,V116);V117=vd(V43,V117);V118=vd(V44,V118);V119=vd(V45,V119);} else {V116=va(V42,V116);V117=va(V43,V117);V118=va(V44,V118);V119=va(V45,V119);}V120=vo(V120,vx(vx(V72,V116),vx(V78,V42)));V121=vo(V121,vx(vx(V72,V117),vx(V79,V43)));V122=vo(V122,vx(vx(V72,V118),vx(V80,V44)));V123=vo(V123,vx(vx(V72,V119),vx(V81,V45)));if ((EV2_R0_0>>12)&1u) { \
V116=vd(V46,V116);V117=vd(V47,V117);V118=vd(V48,V118);V119=vd(V49,V119);} else {V116=va(V46,V116);V117=va(V47,V117);V118=va(V48,V118);V119=va(V49,V119);}V120=vo(V120,vx(vx(V73,V116),vx(V82,V46)));V121=vo(V121,vx(vx(V73,V117),vx(V83,V47)));V122=vo(V122,vx(vx(V73,V118),vx(V84,V48)));V123=vo(V123,vx(vx(V73,V119),vx(V85,V49)));if ((EV2_R0_0>>13)&1u) {V116=vd(V50,V116);V117=vd(V51,V117);V118=vd(V52,V118);V119=vd(V53,V119);} else {V116=va(V50,V116);V117=va(V51,V117);V118=va(V52,V118);V119=va(V53,V119);}V120=vo(V120,vx(vx(V94,V116),vx(V42,V50)));V121=vo(V121,vx(vx(V97,V117),vx(V43,V51)));V122=vo(V122,vx(vx(V94,V118),vx(V44,V52)));V123=vo(V123,vx(vx(V97,V119),vx(V45,V53)));if ((EV2_R0_0>>14)&1u) {V116=vd(V102,V116);V117=vd(V103,V117);V118=vd(V102,V118);V119=vd(V103,V119);} else {V116=va(V102,V116);V117=va(V103,V117);V118=va(V102,V118);V119=va(V103,V119);}V120=vo(V120,vx(vx(V95,V116),V46)); \
V121=vo(V121,vx(vx(V98,V117),V47));V122=vo(V122,vx(vx(V95,V118),V48));V123=vo(V123,vx(vx(V98,V119),V49));if ((EV2_R0_0>>15)&1u) {V116=vd(V104,V116);V117=vd(V105,V117);V118=vd(V106,V118);V119=vd(V107,V119);} else {V116=va(V104,V116);V117=va(V105,V117);V118=va(V106,V118);V119=va(V107,V119);}V120=vo(V120,vx(vx(V74,V116),vx(V78,V50)));V121=vo(V121,vx(vx(V99,V117),vx(V79,V51)));V122=vo(V122,vx(vx(V74,V118),vx(V80,V52)));V123=vo(V123,vx(vx(V99,V119),vx(V81,V53)));if ((EV2_R0_0>>16)&1u) {V116=vd(V108,V116);V117=vd(V109,V117);V118=vd(V110,V118);V119=vd(V111,V119);} else {V116=va(V108,V116);V117=va(V109,V117);V118=va(V110,V118);V119=va(V111,V119);}V120=vo(V120,vx(vx(V75,V116),V82));V121=vo(V121,vx(vx(V100,V117),V83));V122=vo(V122,vx(vx(V75,V118),V84));V123=vo(V123,vx(vx(V100,V119),V85));if ((EV2_R0_0>>17)&1u) {V116=vd(V112,V116);V117=vd(V113,V117);V118=vd(V114,V118);V119=vd(V115,V119);} else { \
V116=va(V112,V116);V117=va(V113,V117);V118=va(V114,V118);V119=va(V115,V119);}V120=vo(V120,vx(vx(V96,V116),V42));V121=vo(V121,vx(vx(V101,V117),V43));V122=vo(V122,vx(vx(V96,V118),V44));V123=vo(V123,vx(vx(V101,V119),V45));S2_H0_##B.v=vn(V120);S2_H1_##B.v=vn(V121);S2_H2_##B.v=vn(V122);S2_H3_##B.v=vn(V123); \
} while (0)
S2F4_1BLK(0);S2F4_1BLK(1);S2F4_1BLK(2);S2F4_1BLK(3);
#undef S2F4_1BLK
}
ALWAYS_INLINE u32 scalar_reconstruct_y_v5(u16 a2_lo,u16 d_lo,u32 hi19,u1 u14,u32 C_w2,u32 const2) {
SRY_K11=(u32)and16(sub16(a2_lo,d_lo),0x7ffu);
SRY_ULO=and16(add16(a2_lo,(u16)(C_w2 & 0x7ffu)),0x7ffu);
SRY_R=(const2 - ((hi19 << 11) | SRY_K11)) & 0x3fffffffu;
SRY_ZF=add16(SRY_ULO,(u16)(SRY_R & 0x7ffu));SRY_ZLO=and16(SRY_ZF,0x7ffu);SRY_C11=(u1)((SRY_ZF >> 11) & 1u);
SRY_B0=(u1)(SRY_ULO&1u);SRY_B1=(u1)((SRY_ULO>>1)&1u);SRY_B2=(u1)((SRY_ULO>>2)&1u);SRY_B3=(u1)((SRY_ULO>>3)&1u);SRY_B4=(u1)((SRY_ULO>>4)&1u);SRY_B5=(u1)((SRY_ULO>>5)&1u);SRY_B6=(u1)((SRY_ULO>>6)&1u);SRY_B7=(u1)((SRY_ULO>>7)&1u);
SRY_B8=(u1)((SRY_ULO>>8)&1u);SRY_B9=(u1)((SRY_ULO>>9)&1u);SRY_B10=(u1)((SRY_ULO>>10)&1u);SRY_B11=(u1)(SRY_ZLO&1u);SRY_B12=(u1)((SRY_ZLO>>1)&1u);SRY_B13=(u1)((SRY_ZLO>>2)&1u);SRY_B14=(u1)((SRY_ZLO>>3)&1u);SRY_B15=(u1)((SRY_ZLO>>4)&1u);
SRY_B16=(u1)((SRY_ZLO>>5)&1u);SRY_B17=(u1)((SRY_ZLO>>6)&1u);SRY_B18=(u1)((SRY_ZLO>>7)&1u);SRY_B19=(u1)((SRY_ZLO>>8)&1u);SRY_B20=(u1)((SRY_ZLO>>9)&1u);SRY_B21=(u1)((SRY_ZLO>>10)&1u);SRY_B22=x1(x1(SRY_B3,SRY_B7),SRY_B11);SRY_B11=x1(x1(SRY_B4,SRY_B8),SRY_B12);
SRY_B12=x1(x1(SRY_B5,SRY_B9),SRY_B13);SRY_B13=x1(x1(SRY_B10,SRY_B6),SRY_B14);SRY_B14=x1(x1(SRY_B10,SRY_B18),u14);SRY_B18=(u1)((SRY_R>>18)&1u);SRY_B23=(u1)((SRY_R>>19)&1u);SRY_B24=(u1)((SRY_R>>20)&1u);SRY_B25=(u1)((SRY_R>>21)&1u);SRY_B26=x1(x1(x1(SRY_B22,SRY_B13),x1(SRY_B4,SRY_B14)),SRY_B18);
SRY_B27=x1(SRY_B18,SRY_B22);SRY_B28=o1(a1(SRY_B18,SRY_B22),a1(SRY_B27,SRY_B26));SRY_B18=x1(SRY_B23,SRY_B11);SRY_B26=x1(SRY_B18,SRY_B28);SRY_B27=o1(a1(SRY_B23,SRY_B11),a1(SRY_B18,SRY_B28));SRY_B18=x1(SRY_B24,SRY_B12);SRY_B23=x1(SRY_B18,SRY_B27);SRY_B28=o1(a1(SRY_B24,SRY_B12),a1(SRY_B18,SRY_B27));
SRY_B18=x1(SRY_B25,SRY_B13);SRY_B24=x1(SRY_B18,SRY_B28);SRY_B18=x1(x1(x1(SRY_B7,SRY_B15),x1(SRY_B5,SRY_B19)),SRY_B26);SRY_B19=x1(x1(x1(SRY_B8,SRY_B16),x1(SRY_B6,SRY_B20)),SRY_B23);SRY_B20=x1(x1(x1(SRY_B9,SRY_B17),x1(SRY_B7,SRY_B21)),SRY_B24);SRY_B21=(u1)((SRY_R>>14)&1u);SRY_B25=(u1)((SRY_R>>15)&1u);SRY_B27=(u1)((SRY_R>>16)&1u);
SRY_B28=(u1)((SRY_R>>17)&1u);SRY_B29=x1(x1(x1(SRY_B0,SRY_B13),SRY_B20),x1(SRY_B21,u14));SRY_B30=x1(SRY_B21,u14);SRY_B31=o1(a1(SRY_B21,u14),a1(SRY_B30,SRY_B29));SRY_B21=x1(SRY_B25,SRY_B18);SRY_B29=x1(SRY_B21,SRY_B31);SRY_B30=o1(a1(SRY_B25,SRY_B18),a1(SRY_B21,SRY_B31));SRY_B21=x1(SRY_B27,SRY_B19);
SRY_B25=x1(SRY_B21,SRY_B30);SRY_B31=o1(a1(SRY_B27,SRY_B19),a1(SRY_B21,SRY_B30));SRY_B21=x1(x1(SRY_B28,SRY_B20),SRY_B31);SRY_B27=x1(x1(SRY_B1,SRY_B22),SRY_B29);SRY_B28=x1(x1(SRY_B2,SRY_B11),SRY_B25);SRY_B25=x1(x1(SRY_B3,SRY_B12),SRY_B21);SRY_B21=x1(x1(SRY_B27,SRY_B7),SRY_B15);SRY_B15=x1(x1(SRY_B28,SRY_B8),SRY_B16);
SRY_B16=x1(x1(SRY_B25,SRY_B9),SRY_B17);SRY_B17=(u1)((SRY_R>>11)&1u);SRY_B29=(u1)((SRY_R>>12)&1u);SRY_B30=(u1)((SRY_R>>13)&1u);SRY_B31=x1(SRY_B17,SRY_B21);SRY_B32=x1(SRY_B31,SRY_C11);SRY_B33=o1(a1(SRY_B17,SRY_B21),a1(SRY_B31,SRY_C11));SRY_B17=x1(SRY_B29,SRY_B15);
SRY_B31=x1(SRY_B17,SRY_B33);SRY_B34=o1(a1(SRY_B29,SRY_B15),a1(SRY_B17,SRY_B33));SRY_B17=x1(x1(SRY_B30,SRY_B16),SRY_B34);SRY_B29=x1(x1(SRY_B27,SRY_B5),SRY_B26);SRY_B26=x1(x1(SRY_B28,SRY_B6),SRY_B23);SRY_B23=x1(x1(SRY_B25,SRY_B7),SRY_B24);SRY_B24=x1(x1(SRY_B22,u14),SRY_B32);SRY_B30=x1(x1(SRY_B18,SRY_B11),SRY_B31);
SRY_B31=x1(x1(SRY_B19,SRY_B12),SRY_B17);
PACK8_SEQ(PK_Y0,SRY_B0,SRY_B1,SRY_B2,SRY_B3,SRY_B4,SRY_B5,SRY_B6,SRY_B7);
PACK8_SEQ(PK_Y1,SRY_B8,SRY_B9,SRY_B10,SRY_B21,SRY_B15,SRY_B16,u14,SRY_B18);
PACK8_SEQ(PK_Y2,SRY_B19,SRY_B20,SRY_B22,SRY_B11,SRY_B12,SRY_B13,SRY_B27,SRY_B28);
PACK8_SEQ(PK_Y3,SRY_B25,SRY_B14,SRY_B29,SRY_B26,SRY_B23,SRY_B24,SRY_B30,SRY_B31);
PK_H0=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));
SRY_OUT=(u32)PK_H0 | ((u32)PK_H1<<16u);
return SRY_OUT;
}
NOINLINE int test_verified_good_pair(void) {
if (TV_TR == 1u) { if (CNT_G1 >= CAP_G1) { return CAP_ABORT;} CNT_G1++;}
else             { if (CNT_G2 >= CAP_G2) { return CAP_ABORT;} CNT_G2++;}
load_cv_b0(TV_CVTAG);
TV_CV0=CV_CUR.cv0;TV_CV1=CV_CUR.cv1;TV_CV2=CV_CUR.cv2;TV_CV3=CV_B0_CUR.cv3;
TV_CV4=CV_CUR.cv4;TV_CV5=CV_CUR.cv5;TV_CV6=CV_B0_CUR.cv6;TV_CV7=CV_B0_CUR.cv7;
TV_E0=TV_A0 + TV_CV3 - S0(TV_CV0) - maj32(TV_CV0,TV_CV1,TV_CV2);
TV_E1=TV_A1 + TV_CV2 - S0(TV_A0)  - maj32(TV_A0,TV_CV0,TV_CV1);
TV_E2=TV_A2 + TV_CV1 - S0(TV_A1)  - maj32(TV_A1,TV_A0,TV_CV0);
TV_E3=TV_A3 + TV_CV0 - S0(TV_A2)  - maj32(TV_A2,TV_A1,TV_A0);
TV_E4=CORE_A4 + TV_A0 - S0(TV_A3) - maj32(TV_A3,TV_A2,TV_A1);
TV_E5=CORE_A5 + TV_A1 - S0(CORE_A4) - maj32(CORE_A4,TV_A3,TV_A2);
TV_E6=CORE_A6 + TV_A2 - S0(CORE_A5) - maj32(CORE_A5,CORE_A4,TV_A3);
TV_E7=CORE_A7 + TV_A3 - S0(CORE_A6) - maj32(CORE_A6,CORE_A5,CORE_A4);
TV_M0 =TV_E0 - TV_CV3 - TV_CV7 - S1(TV_CV4) - ch32(TV_CV4,TV_CV5,TV_CV6) - 0x428a2f98u;
TV_M1 =TV_E1 - TV_CV2 - TV_CV6 - S1(TV_E0)  - ch32(TV_E0,TV_CV4,TV_CV5)  - 0x71374491u;
TV_M2 =TV_E2 - TV_CV1 - TV_CV5 - S1(TV_E1)  - ch32(TV_E1,TV_E0,TV_CV4)   - 0xb5c0fbcfu;
TV_M3 =TV_E3 - TV_CV0 - TV_CV4 - S1(TV_E2)  - ch32(TV_E2,TV_E1,TV_E0)    - 0xe9b5dba5u;
TV_M4 =TV_E4 - TV_A0  - TV_E0  - S1(TV_E3)  - ch32(TV_E3,TV_E2,TV_E1)    - 0x3956c25bu;
TV_M5 =TV_E5 - TV_A1  - TV_E1  - S1(TV_E4)  - ch32(TV_E4,TV_E3,TV_E2)    - 0x59f111f1u;
TV_M6 =TV_E6 - TV_A2  - TV_E2  - S1(TV_E5)  - ch32(TV_E5,TV_E4,TV_E3)    - 0x923f82a4u;
TV_M7 =TV_E7 - TV_A3  - TV_E3  - S1(TV_E6)  - ch32(TV_E6,TV_E5,TV_E4)    - 0xab1c5ed5u;
TV_M8 =CORE_E8  - CORE_A4 - TV_E4 - S1(TV_E7)      - ch32(TV_E7,TV_E6,TV_E5)           - 0xd807aa98u;
TV_M9 =CORE_E9  - CORE_A5 - TV_E5 - S1(CORE_E8)    - ch32(CORE_E8,TV_E7,TV_E6)         - 0x12835b01u;
TV_M10=CORE_E10 - CORE_A6 - TV_E6 - S1(CORE_E9)    - ch32(CORE_E9,CORE_E8,TV_E7)       - 0x243185beu;
TV_M11=CORE_E11 - CORE_A7 - TV_E7 - S1(CORE_E10)   - ch32(CORE_E10,CORE_E9,CORE_E8)    - 0x550c7dc3u;
TV_CVW=u256_mk4(pk2(TV_CV0,TV_CV1),pk2(TV_CV2,TV_CV3),pk2(TV_CV4,TV_CV5),pk2(TV_CV6,TV_CV7));
TV_M07=u256_mk4(pk2(TV_M0,TV_M1),pk2(TV_M2,TV_M3),pk2(TV_M4,TV_M5),pk2(TV_M6,TV_M7));
TV_MX8=u256_mk4(pk2(TV_M8,TV_M9),pk2(TV_M10,TV_M11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));
TV_MY8=u256_mk4(pk2(TV_M8+0x40000000u,TV_M9+0xf7801000u),pk2(TV_M10+0xc0000000u,TV_M11+0x0601dcd4u),pk2(CORE_W12+0xffefe800u,CORE_W13),pk2(CORE_W14,CORE_W15));
C39_VER_CVW=TV_CVW;C39_VER_M07=TV_M07;C39_VER_M815=TV_MX8;compress39_ver_reg();TV_DX=C39_VER_OUT;
C39_VER_CVW=TV_CVW;C39_VER_M07=TV_M07;C39_VER_M815=TV_MY8;compress39_ver_reg();TV_DY=C39_VER_OUT;
set_cv_done(TV_CVTAG);
TV_HIT=not1((u1)(or64(or64(TV_DX.w0^TV_DY.w0,TV_DX.w1^TV_DY.w1),or64(TV_DX.w2^TV_DY.w2,TV_DX.w3^TV_DY.w3))!=0ULL));
OUTBUF_0.w0=select64(TV_HIT,CV_B0_CUR.b0_lo.w0,OUTBUF_0.w0);OUTBUF_0.w1=select64(TV_HIT,CV_B0_CUR.b0_lo.w1,OUTBUF_0.w1);OUTBUF_0.w2=select64(TV_HIT,CV_B0_CUR.b0_lo.w2,OUTBUF_0.w2);OUTBUF_0.w3=select64(TV_HIT,CV_B0_CUR.b0_lo.w3,OUTBUF_0.w3);
OUTBUF_1.w0=select64(TV_HIT,CV_B0_CUR.b0_hi.w0,OUTBUF_1.w0);OUTBUF_1.w1=select64(TV_HIT,CV_B0_CUR.b0_hi.w1,OUTBUF_1.w1);OUTBUF_1.w2=select64(TV_HIT,CV_B0_CUR.b0_hi.w2,OUTBUF_1.w2);OUTBUF_1.w3=select64(TV_HIT,CV_B0_CUR.b0_hi.w3,OUTBUF_1.w3);
OUTBUF_2.w0=select64(TV_HIT,TV_M07.w0,OUTBUF_2.w0);OUTBUF_2.w1=select64(TV_HIT,TV_M07.w1,OUTBUF_2.w1);OUTBUF_2.w2=select64(TV_HIT,TV_M07.w2,OUTBUF_2.w2);OUTBUF_2.w3=select64(TV_HIT,TV_M07.w3,OUTBUF_2.w3);
OUTBUF_3.w0=select64(TV_HIT,TV_MX8.w0,OUTBUF_3.w0);OUTBUF_3.w1=select64(TV_HIT,TV_MX8.w1,OUTBUF_3.w1);OUTBUF_3.w2=select64(TV_HIT,TV_MX8.w2,OUTBUF_3.w2);OUTBUF_3.w3=select64(TV_HIT,TV_MX8.w3,OUTBUF_3.w3);
OUTBUF_4.w0=select64(TV_HIT,CV_B0_CUR.b0_lo.w0,OUTBUF_4.w0);OUTBUF_4.w1=select64(TV_HIT,CV_B0_CUR.b0_lo.w1,OUTBUF_4.w1);OUTBUF_4.w2=select64(TV_HIT,CV_B0_CUR.b0_lo.w2,OUTBUF_4.w2);OUTBUF_4.w3=select64(TV_HIT,CV_B0_CUR.b0_lo.w3,OUTBUF_4.w3);
OUTBUF_5.w0=select64(TV_HIT,CV_B0_CUR.b0_hi.w0,OUTBUF_5.w0);OUTBUF_5.w1=select64(TV_HIT,CV_B0_CUR.b0_hi.w1,OUTBUF_5.w1);OUTBUF_5.w2=select64(TV_HIT,CV_B0_CUR.b0_hi.w2,OUTBUF_5.w2);OUTBUF_5.w3=select64(TV_HIT,CV_B0_CUR.b0_hi.w3,OUTBUF_5.w3);
OUTBUF_6.w0=select64(TV_HIT,TV_M07.w0,OUTBUF_6.w0);OUTBUF_6.w1=select64(TV_HIT,TV_M07.w1,OUTBUF_6.w1);OUTBUF_6.w2=select64(TV_HIT,TV_M07.w2,OUTBUF_6.w2);OUTBUF_6.w3=select64(TV_HIT,TV_M07.w3,OUTBUF_6.w3);
OUTBUF_7.w0=select64(TV_HIT,TV_MY8.w0,OUTBUF_7.w0);OUTBUF_7.w1=select64(TV_HIT,TV_MY8.w1,OUTBUF_7.w1);OUTBUF_7.w2=select64(TV_HIT,TV_MY8.w2,OUTBUF_7.w2);OUTBUF_7.w3=select64(TV_HIT,TV_MY8.w3,OUTBUF_7.w3);
if (TV_HIT) { return FOUND;}
return 0;
}
NOINLINE int stage3_check_y(void) {
S2S_NQ=and16(S2S_HQ,sub16(S2S_HQ,1u));
if ((u8)S2S_HQ == 0u) {
S2S_L8M=xor8((u8)(S2S_HQ>>8u),(u8)(S2S_NQ>>8u));
S2S_BA0=(u8)(S2S_QA0>>8u);S2S_BA1=(u8)(S2S_QA1>>8u);S2S_BA2=(u8)(S2S_QA2>>8u);S2S_BA3=(u8)(S2S_QA3>>8u);
S2S_BA4=(u8)(S2S_QA4>>8u);S2S_BA5=(u8)(S2S_QA5>>8u);S2S_BA6=(u8)(S2S_QA6>>8u);S2S_BA7=(u8)(S2S_QA7>>8u);
S2S_BA8=(u8)(S2S_QA8>>8u);S2S_BA9=(u8)(S2S_QA9>>8u);S2S_BA10=(u8)(S2S_QA10>>8u);
S2S_BD1=(u8)(S2S_QD1>>8u);S2S_BD2=(u8)(S2S_QD2>>8u);S2S_BD3=(u8)(S2S_QD3>>8u);S2S_BD4=(u8)(S2S_QD4>>8u);
S2S_BD5=(u8)(S2S_QD5>>8u);S2S_BD6=(u8)(S2S_QD6>>8u);S2S_BD7=(u8)(S2S_QD7>>8u);S2S_BD8=(u8)(S2S_QD8>>8u);
S2S_BD9=(u8)(S2S_QD9>>8u);S2S_BD10=(u8)(S2S_QD10>>8u);S2S_BD11=(u8)(S2S_QD11>>8u);
} else {
S2S_L8M=xor8((u8)S2S_HQ,(u8)S2S_NQ);
S2S_BA0=(u8)S2S_QA0;S2S_BA1=(u8)S2S_QA1;S2S_BA2=(u8)S2S_QA2;S2S_BA3=(u8)S2S_QA3;
S2S_BA4=(u8)S2S_QA4;S2S_BA5=(u8)S2S_QA5;S2S_BA6=(u8)S2S_QA6;S2S_BA7=(u8)S2S_QA7;
S2S_BA8=(u8)S2S_QA8;S2S_BA9=(u8)S2S_QA9;S2S_BA10=(u8)S2S_QA10;
S2S_BD1=(u8)S2S_QD1;S2S_BD2=(u8)S2S_QD2;S2S_BD3=(u8)S2S_QD3;S2S_BD4=(u8)S2S_QD4;
S2S_BD5=(u8)S2S_QD5;S2S_BD6=(u8)S2S_QD6;S2S_BD7=(u8)S2S_QD7;S2S_BD8=(u8)S2S_QD8;
S2S_BD9=(u8)S2S_QD9;S2S_BD10=(u8)S2S_QD10;S2S_BD11=(u8)S2S_QD11;
} S2S_HQ=S2S_NQ;
PACK8_SEQ(PK_Y0,(u1)(and8(S2S_BA0,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA1,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA2,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA3,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA4,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA5,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA6,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA7,S2S_L8M)==S2S_L8M));
PK_Y1=(u8)(u1)(and8(S2S_BA8,S2S_L8M)==S2S_L8M);PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BA9,S2S_L8M)==S2S_L8M)<<1u));PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BA10,S2S_L8M)==S2S_L8M)<<2u));
S2S_A2LO=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));
PACK8_SEQ(PK_Y0,(u1)((S2S_A2LO&1u)^1u),(u1)(and8(S2S_BD1,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD2,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD3,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD4,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD5,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD6,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD7,S2S_L8M)==S2S_L8M));
PK_Y1=(u8)(u1)(and8(S2S_BD8,S2S_L8M)==S2S_L8M);PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BD9,S2S_L8M)==S2S_L8M)<<1u));PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BD10,S2S_L8M)==S2S_L8M)<<2u));PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BD11,S2S_L8M)==S2S_L8M)<<3u));
S2S_DLO=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));
S3_Y=scalar_reconstruct_y_v5(S2S_A2LO,S2S_DLO,S2S_HI19,S2S_U14,S3_CW2,S3_CN2);
if (CNT_S2Y >= CAP_S2Y) { return CAP_ABORT;} CNT_S2Y++;
S3_S0Y=s0(S3_Y);S3_KP=S3_CN2CW2 - S3_S0Y;
if (!f10_ok(S3_KP)) { return 0;}
S3_A2=S3_Y - S3_CW2;S3_KP=S3_KP + S3_A2;
S3_A2E6=S3_A2 + C_E6_BASE;
S3_B1=(S3_KP >> 1) & 1u;S3_B2=(S3_KP >> 2) & 1u;
S3_B5=(S3_KP >> 5) & 1u;S3_B7=(S3_KP >> 7) & 1u;S3_B9=(S3_KP >> 9) & 1u;S3_B14=(S3_KP >> 14) & 1u;
if (S3_B1) { if (CNT_F10_16 >= CAP_F10_16) { return CAP_ABORT;} CNT_F10_16++;}
else       { if (CNT_F10_8  >= CAP_F10_8)  { return CAP_ABORT;} CNT_F10_8++;}
S3_W7B=S3_B5 ^ S3_B7;S3_W9B=((S3_B5 | S3_B7) ^ S3_B9 ^ 1u);
S3_WBASE=0x16a83440u | S3_B1 | (S3_B5 << 3) | (S3_B5 << 5) | (S3_W7B << 7) | (S3_W9B << 9) | (S3_B14 << 14) | ((S3_B14 ^ 1u) << 15);
S3_T0=(0u - (S3_KP & 0xc0000000u));
S3_T1=(S3_T0 - 0x20000000u) & 0xe0000000u;
S3_W1_LO=select8((u1)(S3_B1&1u),0u,xor8((u8)S3_B2,1u));S3_W1_HI=select8((u1)(S3_B1&1u),1u,S3_W1_LO);
for (S3_W1I=S3_W1_LO;S3_W1I <= S3_W1_HI;S3_W1I=add8(S3_W1I,1u)) { S3_W1M = S3_WBASE | ((u32)S3_W1I << 1u);
for (S3_TI=0u;!(S3_TI == 2u);S3_TI=add8(S3_TI,1u)) { S3_WTM = S3_W1M | select32((u1)(S3_TI & 1u),S3_T1,S3_T0);
/* s9_hoisted_tv */
for (S3_I18=0u;!(S3_I18 == 2u);S3_I18=add8(S3_I18,1u)) { S3_W18 = S3_WTM | ((u32)S3_I18 << 18u);
for (S3_I22=0u;!(S3_I22 == 2u);S3_I22=add8(S3_I22,1u)) {
S3_W11=S3_W18 | ((u32)S3_I22 << 22u);
S3_A3=CA3_BASE - S3_W11;S3_E7=S3_A3 + E7_BASE;S3_E6=S3_A2E6 - maj32(CORE_A5,CORE_A4,S3_A3);
if (((S3_E6 ^ S3_E7) >> 30) & 1u) { continue;}
if ((maj32(CORE_A4,S3_A3,S3_A2) - ch32(CORE_E8,S3_E7,S3_E6)) != S3_FIB) { continue;}
if (CNT_F10_HIT >= CAP_F10_HIT) { return CAP_ABORT;} CNT_F10_HIT++;
S3_E4=S3_A0S + CORE_A4 - S0(S3_A3) - maj32(S3_A3,S3_A2,S3_A1);
S3_E5=S3_A1 + CORE_A5 - S0(CORE_A4) - maj32(CORE_A4,S3_A3,S3_A2);
S3_W8=CORE_E8 - CORE_A4 - S3_E4 - S1(S3_E7) - ch32(S3_E7,S3_E6,S3_E5) - 0xd807aa98u;
if (!f8_ok_p4(S3_W8)) { continue;}
S3_TR=f11_tier(S3_W11);
if (S3_TR != 0) {
TV_A0=S3_A0S;TV_A1=S3_A1;TV_A2=S3_A2;TV_A3=S3_A3;TV_TR=(u8)S3_TR;TV_CVTAG=S3_CVTAG;
S3_RC=test_verified_good_pair();
if (S3_RC != 0) { return S3_RC;}
return 0;
}
}
}
}
}
return 0;
}
#define DRAIN_S2_Q16(W, SH) do { \
S2S_HQ=(u16)((S2S_HM >> (SH)) & 0xffffULL);\
while (S2S_HQ != 0u) { \
S2S_QA0=(u16)(S2D_a0.W>>(SH));S2S_QA1=(u16)(S2D_a1.W>>(SH));S2S_QA2=(u16)(S2D_a2.W>>(SH));S2S_QA3=(u16)(S2D_a3.W>>(SH));\
S2S_QA4=(u16)(S2D_a4.W>>(SH));S2S_QA5=(u16)(S2D_a5.W>>(SH));S2S_QA6=(u16)(S2D_a6.W>>(SH));S2S_QA7=(u16)(S2D_a7.W>>(SH));\
S2S_QA8=(u16)(S2D_a8.W>>(SH));S2S_QA9=(u16)(S2D_a9.W>>(SH));S2S_QA10=(u16)(S2D_a10.W>>(SH));\
S2S_QD1=(u16)(S2D_d1.W>>(SH));S2S_QD2=(u16)(S2D_d2.W>>(SH));S2S_QD3=(u16)(S2D_d3.W>>(SH));S2S_QD4=(u16)(S2D_d4.W>>(SH));\
S2S_QD5=(u16)(S2D_d5.W>>(SH));S2S_QD6=(u16)(S2D_d6.W>>(SH));S2S_QD7=(u16)(S2D_d7.W>>(SH));S2S_QD8=(u16)(S2D_d8.W>>(SH));\
S2S_QD9=(u16)(S2D_d9.W>>(SH));S2S_QD10=(u16)(S2D_d10.W>>(SH));S2S_QD11=(u16)(S2D_d11.W>>(SH));\
S2S_RC=stage3_check_y();\
if (S2S_RC != 0) { return S2S_RC;} \
if (get_cv_done(S3_CVTAG)) { return 0;} \
} \
} while (0)
NOINLINE int process_s2_stream_v51(void) {
if (CNT_S2_STR >= CAP_S2_STR) { return CAP_ABORT;} CNT_S2_STR++;
if (S2S_HMASK.w0 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w0;DRAIN_S2_Q16(w0,0u);DRAIN_S2_Q16(w0,16u);DRAIN_S2_Q16(w0,32u);DRAIN_S2_Q16(w0,48u);}
if (S2S_HMASK.w1 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w1;DRAIN_S2_Q16(w1,0u);DRAIN_S2_Q16(w1,16u);DRAIN_S2_Q16(w1,32u);DRAIN_S2_Q16(w1,48u);}
if (S2S_HMASK.w2 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w2;DRAIN_S2_Q16(w2,0u);DRAIN_S2_Q16(w2,16u);DRAIN_S2_Q16(w2,32u);DRAIN_S2_Q16(w2,48u);}
if (S2S_HMASK.w3 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w3;DRAIN_S2_Q16(w3,0u);DRAIN_S2_Q16(w3,16u);DRAIN_S2_Q16(w3,32u);DRAIN_S2_Q16(w3,48u);}
return 0;
}
#define U256_NZ_G(G) ((u1)(or64(or64((G).w0,(G).w1),or64((G).w2,(G).w3)) != 0ULL))
#define LOAD_S2D_BLK(B) do { \
S2D_a0.v=CUR_B##B##_A0.v;S2D_a1.v=CUR_B##B##_A1.v;S2D_a2.v=CUR_B##B##_A2.v;S2D_a3.v=CUR_B##B##_A3.v;S2D_a4.v=CUR_B##B##_A4.v;S2D_a5.v=CUR_B##B##_A5.v;S2D_a6.v=CUR_B##B##_A6.v;S2D_a7.v=CUR_B##B##_A7.v;S2D_a8.v=CUR_B##B##_A8.v;S2D_a9.v=CUR_B##B##_A9.v;S2D_a10.v=CUR_B##B##_A10.v;\
S2D_d1.v=CUR_B##B##_D1.v;S2D_d2.v=CUR_B##B##_D2.v;S2D_d3.v=CUR_B##B##_D3.v;S2D_d4.v=CUR_B##B##_D4.v;S2D_d5.v=CUR_B##B##_D5.v;S2D_d6.v=CUR_B##B##_D6.v;S2D_d7.v=CUR_B##B##_D7.v;S2D_d8.v=CUR_B##B##_D8.v;S2D_d9.v=CUR_B##B##_D9.v;S2D_d10.v=CUR_B##B##_D10.v;S2D_d11.v=CUR_B##B##_D11.v;\
} while (0)
#define CALL_S2P(HM, HI, U14) do { \
S2S_HMASK.v=(HM).v;S2S_HI19=(HI);S2S_U14=(U14);\
HTC_RC=process_s2_stream_v51();if (HTC_RC!=0||get_cv_done(HTC_CVTAG)) { return HTC_RC;}\
} while (0)
#define DRAIN_4S_BLK_RAW(B) do { \
if (U256_NZ_G(S2_H0_##B)) { LOAD_S2D_BLK(B);CALL_S2P(S2_H0_##B,HI19_0_R,0u);} \
if (U256_NZ_G(S2_H1_##B)) { LOAD_S2D_BLK(B);CALL_S2P(S2_H1_##B,HI19_0_R,1u);} \
if (U256_NZ_G(S2_H2_##B)) { LOAD_S2D_BLK(B);CALL_S2P(S2_H2_##B,HI19_1_R,0u);} \
if (U256_NZ_G(S2_H3_##B)) { LOAD_S2D_BLK(B);CALL_S2P(S2_H3_##B,HI19_1_R,1u);} \
} while (0)
#define DRAIN_4S_BLK_MASK(B, VM) do { \
HTC_M0.v=va(S2_H0_##B.v,(VM).v);HTC_M1.v=va(S2_H1_##B.v,(VM).v);HTC_M2.v=va(S2_H2_##B.v,(VM).v);HTC_M3.v=va(S2_H3_##B.v,(VM).v);\
if (U256_NZ_G(HTC_M0)) { LOAD_S2D_BLK(B);CALL_S2P(HTC_M0,HI19_0_R,0u);} \
if (U256_NZ_G(HTC_M1)) { LOAD_S2D_BLK(B);CALL_S2P(HTC_M1,HI19_0_R,1u);} \
if (U256_NZ_G(HTC_M2)) { LOAD_S2D_BLK(B);CALL_S2P(HTC_M2,HI19_1_R,0u);} \
if (U256_NZ_G(HTC_M3)) { LOAD_S2D_BLK(B);CALL_S2P(HTC_M3,HI19_1_R,1u);} \
} while (0)
NOINLINE int handle_true_claw(void) {
if (CNT_S15_D19 >= CAP_S15_D19) { return CAP_ABORT;} CNT_S15_D19++;
HTC_F0=DL_F0;DL_CVSL=(u8)((DL_C0&1ULL)|((DL_C1&1ULL)<<1)|((DL_C2&1ULL)<<2));HTC_CVTAG=sub8(DL_CVACTM1,DL_CVSL);
if (get_cv_done(HTC_CVTAG)) { return 0;}
B3=x1(Y1,B10);B4=x1(((u1)((DL_U4>>2)&1u)),B3);B5=x1(((u1)((DL_U4>>3)&1u)),B4);B9=x1(Y0,B5);B11=x1(Y23,((u1)(DL_U4&1u)));B12=x1(Y24,B7);B13=x1(B12,B11);B14=x1(Y21,B13);B15=x1(B9,B14);B9=x1(Y14,B29);B16=x1(B40,B57);B17=x1(B25,B51);B18=x1(B17,B16);B19=x1(Y2,Y3);B21=x1(Y22,B0);B22=x1(B1,B21);B24=x1(Y6,B22);B27=x1(B24,B19);B19=x1(Y9,Y10);B28=x1(Y19,Y21);B30=x1(B28,B12);B33=x1(B30,B19);
B34=x1(B33,B27);B35=x1(B34,B18);B18=x1(B31,B23);B36=x1(B18,B35);B37=x1(Y11,Y12);B38=x1(B37,B4);B39=x1(B38,B36);B41=x1(B9,B39);B42=x1(Y14,B64);B43=x1(B20,B46);B44=x1(B34,B43);B34=x1(B60,B47);B45=x1(B34,B44);B44=x1(B66,B32);B48=x1(B44,B45);B49=x1(B38,B48);B38=x1(B42,B49);B50=x1(((u1)((DL_U4>>1)&1u)),B37);B52=x1(B50,B18);B18=x1(B52,B35);B53=x1(B18,B5);B54=x1(B50,B44);
B44=x1(B54,B45);B55=x1(B44,B5);B5=x1(B40,B24);B56=x1(B9,B5);B58=x1(Y8,B6);B59=x1(B11,B58);B11=x1(Y5,B59);B62=x1(B3,B11);B3=x1(B56,B62);B63=x1(B20,B24);B24=x1(B42,B63);B63=x1(B24,B62);B62=x1(B4,B52);B65=x1(B62,B5);B5=x1(B17,B9);B62=x1(B33,B5);B67=x1(B65,B62);B65=x1(B4,B54);B68=x1(B33,B34);B69=x1(B65,B68);B65=x1(B69,B24);B69=x1(Y20,B59);
B70=x1(B26,B69);B71=x1(B4,B70);B72=x1(B25,B30);B73=x1(B71,B72);B71=x1(B61,B69);B69=x1(B4,B71);B74=x1(B60,B30);B30=x1(B69,B74);B69=x1(((u1)((DL_U4>>1)&1u)),B4);B75=x1(B23,B51);B76=x1(((u1)((DL_U4>>3)&1u)),B27);B27=x1(B16,B76);B16=x1(B75,B27);B75=x1(B19,B50);B50=x1(((u1)((DL_U4>>2)&1u)),B11);B11=x1(B50,B75);B75=x1(B16,B11);B16=x1(B32,B47);B77=x1(B43,B76);B43=x1(B16,B77);B16=x1(B43,B11);B11=x1(Y5,((u1)((DL_U4>>3)&1u)));
B43=x1(B35,B11);B35=x1(B45,B11);B11=x1(B52,B70);B45=x1(B11,B27);B27=x1(B54,B71);B76=x1(B27,B77);B77=x1(B9,B18);B9=x1(B42,B44);B78=x1(((u1)((DL_U4>>2)&1u)),B18);B79=x1(((u1)((DL_U4>>2)&1u)),B44);B80=x1(((u1)((DL_U4>>3)&1u)),B37);B37=x1(B36,B80);B36=x1(B48,B80);B48=x1(Y5,B33);B33=x1(B48,B17);B17=x1(B33,B11);B33=x1(Y5,B68);B48=x1(B33,B27);B33=x1(B52,B50);B80=x1(B33,B72);B33=x1(B54,B50);B50=x1(B33,B74);
B33=x1(B25,B52);B52=x1(Y23,B22);B22=x1(((u1)((DL_U4>>3)&1u)),B28);B28=x1(B22,B52);B52=x1(Y5,B28);B28=x1(B33,B52);B33=x1(B60,B54);B54=x1(B33,B52);B33=x1(B11,B56);B11=x1(B24,B27);B24=x1(((u1)((DL_U4>>3)&1u)),B70);B27=x1(B24,B62);B24=x1(((u1)((DL_U4>>3)&1u)),B42);B52=x1(B24,B71);B24=x1(B52,B68);B52=x1(B26,B5);B5=x1(B58,B22);B22=x1(B19,B5);B5=x1(Y20,((u1)(DL_U4&1u)));B19=x1(B5,B22);B5=x1(B52,B19);B22=x1(B61,B34);
B34=x1(B22,B42);B22=x1(B34,B19);B19=x1(((u1)((DL_U4>>3)&1u)),B59);B34=x1(B19,B72);B42=x1(B74,B19);B52=x1(B12,B21);B12=x1(B52,B19);B19=x1(Y21,B21);B52=x1(((u1)((DL_U4>>1)&1u)),B14);B14=x1(((u1)((DL_U4>>1)&1u)),B21);B21=x1(B14,B13);
if (HTC_WHICH) {
PACK8_SEQ(PK_Y0,not1(B63),not1(B24),B49,not1(B50),not1(B76),(u1)((DL_U4>>3)&1u),not1(B79),B11);
PACK8_SEQ(PK_Y1,B69,B4,not1(B42),B65,B52,B44,not1(B54),B9);
PACK8_SEQ(PK_Y2,B21,B16,B30,B38,B36,not1(B35),not1(B55),B15);
PACK8_SEQ(PK_Y3,1u,B48,(u1)((DL_U4>>1)&1u),B19,(u1)((DL_U4>>2)&1u),not1(B22),B69,not1(B12));
} else {
PACK8_SEQ(PK_Y0,B3,not1(B27),not1(B39),not1(B80),not1(B45),(u1)((DL_U4>>3)&1u),not1(B78),B33);
PACK8_SEQ(PK_Y1,not1(B69),not1(B4),B34,not1(B67),B52,B18,not1(B28),B77);
PACK8_SEQ(PK_Y2,B21,not1(B75),not1(B73),not1(B41),B37,B43,B53,not1(B15));
PACK8_SEQ(PK_Y3,0u,not1(B17),(u1)((DL_U4>>1)&1u),B19,(u1)((DL_U4>>2)&1u),not1(B5),not1(B69),not1(B12));
}
PK_H0=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));
HTC_U=(u32)PK_H0 | ((u32)PK_H1<<16u);
PACK8_SEQ(PK_Y0,(u1)(DL_A0&1ULL),(u1)(DL_A1&1ULL),(u1)(DL_A2&1ULL),(u1)(DL_A3&1ULL),(u1)(DL_A4&1ULL),(u1)(DL_A5&1ULL),(u1)(DL_A6&1ULL),(u1)(DL_A7&1ULL));
PK_Y1=(u8)(DL_A8&1ULL);PK_Y1=or8(PK_Y1,(u8)((u8)(DL_A9&1ULL)<<1u));PK_Y1=or8(PK_Y1,(u8)((u8)(DL_A10&1ULL)<<2u));
HTC_A0IDX=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));
load_cv_slot(HTC_CVTAG);
HTC_A0S=CV_CUR.c9 - pat_wire(HTC_A0IDX);HTC_E0S=HTC_A0S + CV_CUR.ce0;
HTC_MJA=S0(HTC_A0S) + maj32(HTC_A0S,CV_CUR.cv0,CV_CUR.cv1);
HTC_CHE=HTC_MJA + S1(HTC_E0S) + ch32(HTC_E0S,CV_CUR.cv4,CV_CUR.cv5);
HTC_XV=CV_CUR.cx0 + HTC_CHE - HTC_A0S;
HTC_X32=HTC_XV - HTC_F0;HTC_DF32=(s0(HTC_U) - HTC_U) - HTC_X32;
if ((HTC_DF32 & 0xbfffffffu) != 0u) { return 0;}
if (CNT_CLAW >= CAP_CLAW) { return CAP_ABORT;} CNT_CLAW++;
HTC_FIB=HTC_F0 | HTC_DF32 | (HTC_DF32 << 1u);
HTC_A1=HTC_U + (HTC_CHE - CV_CUR.ch0);
HTC_E1=(CV_CUR.cv2 + HTC_A1) - HTC_MJA;
HTC_S0A=0x4a3f0431u - S0(HTC_A1) - maj32(HTC_A1,HTC_A0S,CV_CUR.cv0);HTC_CW2=HTC_S0A - CV_CUR.cv5 - S1(HTC_E1) - ch32(HTC_E1,HTC_E0S,CV_CUR.cv4);
S3_CN2CW2=S0_G17_W15 - HTC_U;HTC_CN2=S3_CN2CW2 - HTC_CW2;HTC_C2H=(HTC_CN2 >> 11) & 0x7ffffu;
HTC_R0_0=(HTC_C2H - HI19_0_R) & 0x7ffffu;HTC_R0_1=(HTC_C2H - HI19_1_R) & 0x7ffffu;
HTC_DL_0=HTC_R0_0 ^ ((HTC_R0_0 - 1u) & 0x7ffffu);
if ((and8((u8)HTC_R0_0,0x7fu) == 0u) || (and8((u8)HTC_R0_1,0x7fu) == 0u)) {
HTC_CAT4=5u;if (CNT_S2_SLOW >= CAP_S2_SLOW) { return CAP_ABORT;} CNT_S2_SLOW++;
} else if ((and8((u8)HTC_R0_0,7u) == 0u) || (and8((u8)HTC_R0_0,0x78u) == 0x78u)) {
HTC_CAT4=4u;if (CNT_S2_MID >= CAP_S2_MID) { return CAP_ABORT;} CNT_S2_MID++;
} else if ((u1)(HTC_R0_0 & 1u)) {
HTC_CAT4=select8((u1)((HTC_R0_0 >> 3u) & 1u),2u,0u);
if (CNT_S2_C02 >= CAP_S2_C02) { return CAP_ABORT;} CNT_S2_C02++;
} else {
HTC_CAT4=select8((u1)((HTC_R0_0 >> 3u) & 1u),3u,1u);
if (CNT_S2_C13 >= CAP_S2_C13) { return CAP_ABORT;} CNT_S2_C13++;
}
S2P_CW2=HTC_CW2;S2P_CN2=HTC_CN2;s2_prefix_4blk();
if (HTC_CAT4 <= 3u) {
EV2_CAT=HTC_CAT4;EV2_R0_0=HTC_R0_0;EV2_R0_1=HTC_R0_1;EV2_DL_0=HTC_DL_0;eval_stage2_4s_fast_4blk();
} else if (HTC_CAT4 == 4u) {
HTC_DL_1=HTC_R0_1 ^ ((HTC_R0_1 - 1u) & 0x7ffffu);
HTC_C2_1=select8((u1)(and8((u8)HTC_R0_1,7u) == 0u),2u,select8((u1)(HTC_R0_1 & 1u),0u,1u));
EV2_CAT=select8((u1)(and8((u8)HTC_R0_0,7u) == 0u),2u,select8((u1)(HTC_R0_0 & 1u),0u,1u));EV2_R0_0=HTC_R0_0;EV2_DL_0=HTC_DL_0;EV2_ISHI=0u;eval_stage2_2s_fast_half_4blk();
EV2_CAT=HTC_C2_1;EV2_R0_0=HTC_R0_1;EV2_DL_0=HTC_DL_1;EV2_ISHI=1u;eval_stage2_2s_fast_half_4blk();
} else {
HTC_DL_1=HTC_R0_1 ^ ((HTC_R0_1 - 1u) & 0x7ffffu);
EV2_R0_0=HTC_R0_0;EV2_DL_0=HTC_DL_0;EV2_ISHI=0u;eval_stage2_2s_slow_half_4blk();
EV2_R0_0=HTC_R0_1;EV2_DL_0=HTC_DL_1;EV2_ISHI=1u;eval_stage2_2s_slow_half_4blk();
}
S3_CW2=HTC_CW2;S3_CN2=HTC_CN2;S3_FIB=HTC_FIB;S3_A0S=HTC_A0S;S3_A1=HTC_A1;S3_CVTAG=HTC_CVTAG;
DRAIN_4S_BLK_RAW(0);
DRAIN_4S_BLK_RAW(1);
DRAIN_4S_BLK_RAW(2);
DRAIN_4S_BLK_MASK(3, CUR_B3_VMASK);
return 0;
}
#define DRAIN_1BIT do { \
if ((u1)(DL_ANY & 1ULL)) { \
Y0=(u1)(DL_Y0&1ULL);Y1=(u1)(DL_Y1&1ULL);Y2=(u1)(DL_Y2&1ULL);Y3=(u1)(DL_Y3&1ULL);Y4=(u1)(DL_Y4&1ULL);\
Y5=(u1)(DL_Y5&1ULL);Y6=(u1)(DL_Y6&1ULL);Y7=(u1)(DL_Y7&1ULL);Y8=(u1)(DL_Y8&1ULL);Y9=(u1)(DL_Y9&1ULL);\
Y10=(u1)(DL_Y10&1ULL);Y11=(u1)(DL_Y11&1ULL);Y12=(u1)(DL_Y12&1ULL);Y13=(u1)(DL_Y13&1ULL);Y14=(u1)(DL_Y14&1ULL);\
Y15=(u1)(DL_Y15&1ULL);Y16=(u1)(DL_Y16&1ULL);Y17=(u1)(DL_Y17&1ULL);Y18=(u1)(DL_Y18&1ULL);Y19=(u1)(DL_Y19&1ULL);\
Y20=(u1)(DL_Y20&1ULL);Y21=(u1)(DL_Y21&1ULL);Y22=(u1)(DL_Y22&1ULL);Y23=(u1)(DL_Y23&1ULL);Y24=(u1)(DL_Y24&1ULL);\
PACK8_SEQ(PK_Y0,(u1)(DL_M0&1ULL),(u1)(DL_M1&1ULL),(u1)(DL_M2&1ULL),(u1)(DL_M3&1ULL),(u1)(DL_M4&1ULL),(u1)(DL_M5&1ULL),(u1)(DL_M6&1ULL),(u1)(DL_M7&1ULL));\
PACK8_SEQ(PK_Y1,(u1)(DL_M8&1ULL),(u1)(DL_M9&1ULL),(u1)(DL_M10&1ULL),(u1)(DL_M11&1ULL),(u1)(DL_M12&1ULL),(u1)(DL_M13&1ULL),(u1)(DL_M14&1ULL),(u1)(DL_M15&1ULL));\
DL_U4M=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));\
/* pack8_seq_u4m */\
while (DL_U4M != 0u) { \
DL_U4=(u8)ctz16(DL_U4M);DL_U4M=and16(DL_U4M,sub16(DL_U4M,1u));\
if (CNT_S15_U4 >= CAP_S15_U4) { return CAP_ABORT;} CNT_S15_U4++;\
ru4_scalar_11chk_v51();\
if (RU4_OK0) { HTC_WHICH=0u;DL_RC=handle_true_claw();if (DL_RC != 0) { return DL_RC;} } \
if (RU4_OK1) { HTC_WHICH=1u;DL_RC=handle_true_claw();if (DL_RC != 0) { return DL_RC;} } \
} \
} \
DL_ANY >>= 1;\
DL_Y0>>=1;DL_Y1>>=1;DL_Y2>>=1;DL_Y3>>=1;DL_Y4>>=1;DL_Y5>>=1;DL_Y6>>=1;DL_Y7>>=1;DL_Y8>>=1;DL_Y9>>=1;DL_Y10>>=1;DL_Y11>>=1;DL_Y12>>=1;\
DL_Y13>>=1;DL_Y14>>=1;DL_Y15>>=1;DL_Y16>>=1;DL_Y17>>=1;DL_Y18>>=1;DL_Y19>>=1;DL_Y20>>=1;DL_Y21>>=1;DL_Y22>>=1;DL_Y23>>=1;DL_Y24>>=1;\
DL_M0>>=1;DL_M1>>=1;DL_M2>>=1;DL_M3>>=1;DL_M4>>=1;DL_M5>>=1;DL_M6>>=1;DL_M7>>=1;DL_M8>>=1;DL_M9>>=1;DL_M10>>=1;DL_M11>>=1;DL_M12>>=1;DL_M13>>=1;DL_M14>>=1;DL_M15>>=1;\
DL_A0>>=1;DL_A1>>=1;DL_A2>>=1;DL_A3>>=1;DL_A4>>=1;DL_A5>>=1;DL_A6>>=1;DL_A7>>=1;DL_A8>>=1;DL_A9>>=1;DL_A10>>=1;\
DL_C0>>=1;DL_C1>>=1;DL_C2>>=1;\
} while (0)
NOINLINE int drain_limb_64(void) {
DL_CVACTM1=sub8(BATCH_ACTIVE,1u);
for (DL_I=0u;!(DL_I == 8u);DL_I=add8(DL_I,1u)) {
DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;
}
return 0;
}
#define LOAD_DL_LIMB(W) do { \
DL_ANY=S15_ANY.W;DL_Y0=S15_Y0.W;DL_Y1=S15_Y1.W;DL_Y2=S15_Y2.W;DL_Y3=S15_Y3.W;DL_Y4=S15_Y4.W;DL_Y5=S15_Y5.W;DL_Y6=S15_Y6.W;\
DL_Y7=S15_Y7.W;DL_Y8=S15_Y8.W;DL_Y9=S15_Y9.W;DL_Y10=S15_Y10.W;DL_Y11=S15_Y11.W;DL_Y12=S15_Y12.W;DL_Y13=S15_Y13.W;DL_Y14=S15_Y14.W;\
DL_Y15=S15_Y15.W;DL_Y16=S15_Y16.W;DL_Y17=S15_Y17.W;DL_Y18=S15_Y18.W;DL_Y19=S15_Y19.W;DL_Y20=S15_Y20.W;DL_Y21=S15_Y21.W;DL_Y22=S15_Y22.W;\
DL_Y23=S15_Y23.W;DL_Y24=S15_Y24.W;DL_M0=S15_M0.W;DL_M1=S15_M1.W;DL_M2=S15_M2.W;DL_M3=S15_M3.W;DL_M4=S15_M4.W;DL_M5=S15_M5.W;\
DL_M6=S15_M6.W;DL_M7=S15_M7.W;DL_M8=S15_M8.W;DL_M9=S15_M9.W;DL_M10=S15_M10.W;DL_M11=S15_M11.W;DL_M12=S15_M12.W;DL_M13=S15_M13.W;\
DL_M14=S15_M14.W;DL_M15=S15_M15.W;DL_A0=BP_A0_0.W;DL_A1=BP_A0_1.W;DL_A2=BP_A0_2.W;DL_A3=BP_A0_3.W;DL_A4=BP_A0_4.W;DL_A5=BP_A0_5.W;\
DL_A6=BP_A0_6.W;DL_A7=BP_A0_7.W;DL_A8=BP_A0_8.W;DL_A9=BP_A0_9.W;DL_A10=BP_A0_10.W;DL_C0=BP_CV_0.W;DL_C1=BP_CV_1.W;DL_C2=BP_CV_2.W;\
} while (0)
#define DRAIN_4LIMBS(F0) do { \
DL_F0=(F0);\
LOAD_DL_LIMB(w0);FL_RC=drain_limb_64();if (FL_RC != 0) { return FL_RC;} \
LOAD_DL_LIMB(w1);FL_RC=drain_limb_64();if (FL_RC != 0) { return FL_RC;} \
LOAD_DL_LIMB(w2);FL_RC=drain_limb_64();if (FL_RC != 0) { return FL_RC;} \
LOAD_DL_LIMB(w3);FL_RC=drain_limb_64();if (FL_RC != 0) { return FL_RC;} \
} while (0)
#define COPY_COSET(C, VM) do { \
CUR_B0_A0=K4_C##C##_B0_A0;CUR_B0_A1=K4_C##C##_B0_A1;CUR_B0_A2=K4_C##C##_B0_A2;CUR_B0_A3=K4_C##C##_B0_A3;CUR_B0_A4=K4_C##C##_B0_A4;CUR_B0_A5=K4_C##C##_B0_A5;CUR_B0_A6=K4_C##C##_B0_A6;CUR_B0_A7=K4_C##C##_B0_A7;CUR_B0_A8=K4_C##C##_B0_A8;CUR_B0_A9=K4_C##C##_B0_A9;CUR_B0_A10=K4_C##C##_B0_A10;\
CUR_B0_D1=K4_C##C##_B0_D1;CUR_B0_D2=K4_C##C##_B0_D2;CUR_B0_D3=K4_C##C##_B0_D3;CUR_B0_D4=K4_C##C##_B0_D4;CUR_B0_D5=K4_C##C##_B0_D5;CUR_B0_D6=K4_C##C##_B0_D6;CUR_B0_D7=K4_C##C##_B0_D7;CUR_B0_D8=K4_C##C##_B0_D8;CUR_B0_D9=K4_C##C##_B0_D9;CUR_B0_D10=K4_C##C##_B0_D10;CUR_B0_D11=K4_C##C##_B0_D11;\
CUR_B1_A0=K4_C##C##_B1_A0;CUR_B1_A1=K4_C##C##_B1_A1;CUR_B1_A2=K4_C##C##_B1_A2;CUR_B1_A3=K4_C##C##_B1_A3;CUR_B1_A4=K4_C##C##_B1_A4;CUR_B1_A5=K4_C##C##_B1_A5;CUR_B1_A6=K4_C##C##_B1_A6;CUR_B1_A7=K4_C##C##_B1_A7;CUR_B1_A8=K4_C##C##_B1_A8;CUR_B1_A9=K4_C##C##_B1_A9;CUR_B1_A10=K4_C##C##_B1_A10;\
CUR_B1_D1=K4_C##C##_B1_D1;CUR_B1_D2=K4_C##C##_B1_D2;CUR_B1_D3=K4_C##C##_B1_D3;CUR_B1_D4=K4_C##C##_B1_D4;CUR_B1_D5=K4_C##C##_B1_D5;CUR_B1_D6=K4_C##C##_B1_D6;CUR_B1_D7=K4_C##C##_B1_D7;CUR_B1_D8=K4_C##C##_B1_D8;CUR_B1_D9=K4_C##C##_B1_D9;CUR_B1_D10=K4_C##C##_B1_D10;CUR_B1_D11=K4_C##C##_B1_D11;\
CUR_B2_A0=K4_C##C##_B2_A0;CUR_B2_A1=K4_C##C##_B2_A1;CUR_B2_A2=K4_C##C##_B2_A2;CUR_B2_A3=K4_C##C##_B2_A3;CUR_B2_A4=K4_C##C##_B2_A4;CUR_B2_A5=K4_C##C##_B2_A5;CUR_B2_A6=K4_C##C##_B2_A6;CUR_B2_A7=K4_C##C##_B2_A7;CUR_B2_A8=K4_C##C##_B2_A8;CUR_B2_A9=K4_C##C##_B2_A9;CUR_B2_A10=K4_C##C##_B2_A10;\
CUR_B2_D1=K4_C##C##_B2_D1;CUR_B2_D2=K4_C##C##_B2_D2;CUR_B2_D3=K4_C##C##_B2_D3;CUR_B2_D4=K4_C##C##_B2_D4;CUR_B2_D5=K4_C##C##_B2_D5;CUR_B2_D6=K4_C##C##_B2_D6;CUR_B2_D7=K4_C##C##_B2_D7;CUR_B2_D8=K4_C##C##_B2_D8;CUR_B2_D9=K4_C##C##_B2_D9;CUR_B2_D10=K4_C##C##_B2_D10;CUR_B2_D11=K4_C##C##_B2_D11;\
CUR_B3_A0=K4_C##C##_B3_A0;CUR_B3_A1=K4_C##C##_B3_A1;CUR_B3_A2=K4_C##C##_B3_A2;CUR_B3_A3=K4_C##C##_B3_A3;CUR_B3_A4=K4_C##C##_B3_A4;CUR_B3_A5=K4_C##C##_B3_A5;CUR_B3_A6=K4_C##C##_B3_A6;CUR_B3_A7=K4_C##C##_B3_A7;CUR_B3_A8=K4_C##C##_B3_A8;CUR_B3_A9=K4_C##C##_B3_A9;CUR_B3_A10=K4_C##C##_B3_A10;\
CUR_B3_D1=K4_C##C##_B3_D1;CUR_B3_D2=K4_C##C##_B3_D2;CUR_B3_D3=K4_C##C##_B3_D3;CUR_B3_D4=K4_C##C##_B3_D4;CUR_B3_D5=K4_C##C##_B3_D5;CUR_B3_D6=K4_C##C##_B3_D6;CUR_B3_D7=K4_C##C##_B3_D7;CUR_B3_D8=K4_C##C##_B3_D8;CUR_B3_D9=K4_C##C##_B3_D9;CUR_B3_D10=K4_C##C##_B3_D10;CUR_B3_D11=K4_C##C##_B3_D11;\
CUR_B3_VMASK.v=(VM);\
} while (0)
NOINLINE int flush_batch_v51(void) {
if (CNT_FLUSH >= CAP_FLUSH) { return CAP_ABORT;} CNT_FLUSH++;
S15_F0=F0_0_R;s15_sub_f0_256();s15_filter_256();COPY_COSET(0,VO);DRAIN_4LIMBS(F0_0_R);
S15_F0=F0_1_R;s15_sub_m3_256();s15_filter_256();COPY_COSET(1,VO);DRAIN_4LIMBS(F0_1_R);
S15_F0=F0_2_R;s15_add_p1_256();s15_filter_256();COPY_COSET(2,K4_C2_B3_VMASK.v);DRAIN_4LIMBS(F0_2_R);
BP_XV_0.v=VZ;BP_XV_1.v=VZ;BP_XV_2.v=VZ;BP_XV_3.v=VZ;BP_XV_4.v=VZ;BP_XV_5.v=VZ;BP_XV_6.v=VZ;BP_XV_7.v=VZ;BP_XV_8.v=VZ;BP_XV_9.v=VZ;BP_XV_10.v=VZ;BP_XV_11.v=VZ;BP_XV_12.v=VZ;
BP_XV_13.v=VZ;BP_XV_14.v=VZ;BP_XV_15.v=VZ;BP_XV_16.v=VZ;BP_XV_17.v=VZ;BP_XV_18.v=VZ;BP_XV_19.v=VZ;BP_XV_20.v=VZ;BP_XV_21.v=VZ;BP_XV_22.v=VZ;BP_XV_23.v=VZ;BP_XV_24.v=VZ;
BP_A0_0.v=VZ;BP_A0_1.v=VZ;BP_A0_2.v=VZ;BP_A0_3.v=VZ;BP_A0_4.v=VZ;BP_A0_5.v=VZ;BP_A0_6.v=VZ;BP_A0_7.v=VZ;BP_A0_8.v=VZ;BP_A0_9.v=VZ;BP_A0_10.v=VZ;
BP_CV_0.v=VZ;BP_CV_1.v=VZ;BP_CV_2.v=VZ;BP_VAL.v=VZ;
return 0;
}
#define RB(G) (G).w3=(G).w2;(G).w2=(G).w1;(G).w1=(G).w0;(G).w0=0ULL
NOINLINE void roll_bp_limbs(void) { RB(BP_XV_0);RB(BP_XV_1);RB(BP_XV_2);RB(BP_XV_3);RB(BP_XV_4);RB(BP_XV_5);RB(BP_XV_6);RB(BP_XV_7);RB(BP_XV_8);RB(BP_XV_9);RB(BP_XV_10);RB(BP_XV_11);RB(BP_XV_12);RB(BP_XV_13);RB(BP_XV_14);RB(BP_XV_15);RB(BP_XV_16);RB(BP_XV_17);RB(BP_XV_18);RB(BP_XV_19);RB(BP_XV_20);RB(BP_XV_21);RB(BP_XV_22);RB(BP_XV_23);RB(BP_XV_24);RB(BP_A0_0);RB(BP_A0_1);RB(BP_A0_2);RB(BP_A0_3);RB(BP_A0_4);RB(BP_A0_5);RB(BP_A0_6);RB(BP_A0_7);RB(BP_A0_8);RB(BP_A0_9);RB(BP_A0_10);RB(BP_CV_0);RB(BP_CV_1);RB(BP_CV_2);RB(BP_VAL); }
#define SHL1_IN(G, B) do { (G).w0=((G).w0<<1)|(u64)(B); } while (0)
#undef RB
#define PUSH_U16(H, W16) do { \
u16 _w=(W16);\
while (_w != 0u) { \
u16 _ln=(u16)ctz16(_w);_w=and16(_w,sub16(_w,1u));\
u8 _lo=or8(S1_BI,(u8)(and8((u8)_ln,7u) << 3u)),_hi=or8((u8)((H) << 1u),(u8)((u8)_ln >> 3u));\
u16 _d16=or16((u16)_lo,(u16)((u16)_hi << 10u));\
u32 a0s = S1_C9A - ((u32)_d16 << 3u); \
u32 e0s=a0s + CV_CUR.ce0;\
u32 Xv=S1_CX0CA1 + S0(a0s) - (a0s & S1_NC01) + S1(e0s) + ((e0s & S1_C45_ARG) ^ CV_CUR.cv5);\
SHL1_IN(BP_XV_0,(u1)((Xv>>5u)&1u));SHL1_IN(BP_XV_1,(u1)((Xv>>6u)&1u));SHL1_IN(BP_XV_2,(u1)((Xv>>7u)&1u));SHL1_IN(BP_XV_3,(u1)((Xv>>8u)&1u));SHL1_IN(BP_XV_4,(u1)((Xv>>9u)&1u));\
SHL1_IN(BP_XV_5,(u1)((Xv>>10u)&1u));SHL1_IN(BP_XV_6,(u1)((Xv>>11u)&1u));SHL1_IN(BP_XV_7,(u1)((Xv>>12u)&1u));SHL1_IN(BP_XV_8,(u1)((Xv>>13u)&1u));SHL1_IN(BP_XV_9,(u1)((Xv>>14u)&1u));\
SHL1_IN(BP_XV_10,(u1)((Xv>>15u)&1u));SHL1_IN(BP_XV_11,(u1)((Xv>>16u)&1u));SHL1_IN(BP_XV_12,(u1)((Xv>>17u)&1u));SHL1_IN(BP_XV_13,(u1)((Xv>>18u)&1u));SHL1_IN(BP_XV_14,(u1)((Xv>>19u)&1u));\
SHL1_IN(BP_XV_15,(u1)((Xv>>20u)&1u));SHL1_IN(BP_XV_16,(u1)((Xv>>21u)&1u));SHL1_IN(BP_XV_17,(u1)((Xv>>22u)&1u));SHL1_IN(BP_XV_18,(u1)((Xv>>23u)&1u));SHL1_IN(BP_XV_19,(u1)((Xv>>24u)&1u));\
SHL1_IN(BP_XV_20,(u1)((Xv>>25u)&1u));SHL1_IN(BP_XV_21,(u1)((Xv>>26u)&1u));SHL1_IN(BP_XV_22,(u1)((Xv>>27u)&1u));SHL1_IN(BP_XV_23,(u1)((Xv>>28u)&1u));SHL1_IN(BP_XV_24,(u1)((Xv>>29u)&1u));\
SHL1_IN(BP_A0_0,(u1)((_ln>>0u)&1u));SHL1_IN(BP_A0_1,(u1)((_ln>>1u)&1u));SHL1_IN(BP_A0_2,(u1)((_ln>>2u)&1u));SHL1_IN(BP_A0_3,(u1)((_ln>>3u)&1u));SHL1_IN(BP_A0_4,(u1)(((H)>>0u)&1u));\
SHL1_IN(BP_A0_5,(u1)(((H)>>1u)&1u));SHL1_IN(BP_A0_6,(u1)(((H)>>2u)&1u));SHL1_IN(BP_A0_7,(u1)(((H)>>3u)&1u));\
SHL1_IN(BP_A0_8,S1_BI0);SHL1_IN(BP_A0_9,S1_BI1);SHL1_IN(BP_A0_10,S1_BI2);\
SHL1_IN(BP_CV_0,BP_SL0);SHL1_IN(BP_CV_1,BP_SL1);SHL1_IN(BP_CV_2,BP_SL2);\
SHL1_IN(BP_VAL,1u);\
if ((BP_VAL.w0 >> 63u) & 1ULL) { \
if ((BP_VAL.w3 >> 63u) & 1ULL) { S1_RC=flush_batch_v51();\
if (S1_RC != 0) { return S1_RC;} BATCH_SLOT=0u;BP_SL0=0u;BP_SL1=0u;BP_SL2=0u;BATCH_ACTIVE=1u;CV_CUR=CV_SLOT_0;\
if (CV_CUR.done) { return 0;} \
} else { roll_bp_limbs();} \
/* w0_roll_or_flush */\
} \
} \
} while (0)
ALWAYS_INLINE int push_s1_all8(void) {
for (S1_BI=0u;!(S1_BI == 8u);S1_BI=add8(S1_BI,1u)) {
S1_BM0=S1_OUT_0.w0;S1_BM1=S1_OUT_0.w1;S1_BM2=S1_OUT_0.w2;S1_BM3=S1_OUT_0.w3;
S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;
S1_OUT_3=S1_OUT_4;S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;
S1_BI0=(u1)(S1_BI & 1u);S1_BI1=(u1)((S1_BI >> 1u) & 1u);S1_BI2=(u1)((S1_BI >> 2u) & 1u);
PUSH_U16(0u,(u16)S1_BM0);PUSH_U16(1u,(u16)(S1_BM0 >> 16u));PUSH_U16(2u,(u16)(S1_BM0 >> 32u));PUSH_U16(3u,(u16)(S1_BM0 >> 48u));
PUSH_U16(4u,(u16)S1_BM1);PUSH_U16(5u,(u16)(S1_BM1 >> 16u));PUSH_U16(6u,(u16)(S1_BM1 >> 32u));PUSH_U16(7u,(u16)(S1_BM1 >> 48u));
PUSH_U16(8u,(u16)S1_BM2);PUSH_U16(9u,(u16)(S1_BM2 >> 16u));PUSH_U16(10u,(u16)(S1_BM2 >> 32u));PUSH_U16(11u,(u16)(S1_BM2 >> 48u));
PUSH_U16(12u,(u16)S1_BM3);PUSH_U16(13u,(u16)(S1_BM3 >> 16u));PUSH_U16(14u,(u16)(S1_BM3 >> 32u));PUSH_U16(15u,(u16)(S1_BM3 >> 48u));
}
if (o1((u1)(BATCH_ACTIVE == 8u),S1_LASTCV)) {
if (((BP_VAL.w0 | BP_VAL.w1) & 1ULL) != 0ULL) {
S1_RC=flush_batch_v51();BATCH_ACTIVE=0u;
if (S1_RC != 0) { return S1_RC;}
} else { BATCH_ACTIVE=0u;}
}
return 0;
}
NOINLINE int run_r39_v51_online_window(void) {
if (((F0_1_R - F0_0_R) != 0x60u) || ((F0_1_R - F0_2_R) != 0x20u) || ((HI19_0_R ^ HI19_1_R) != 8u) || !((HI19_0_R >> 3u) & 1u)) { return CAP_ABORT; }
CNT_S1_SLW=0u;CNT_FLUSH=0u;CNT_S15_U4=0u;CNT_S15_D19=0u;CNT_CLAW=0u;
CNT_S2_C02=0u;CNT_S2_C13=0u;CNT_S2_MID=0u;CNT_S2_SLOW=0u;CNT_S2_STR=0u;CNT_S2_LIMB=0u;CNT_S2Y=0u;
CNT_F10_8=0u;CNT_F10_16=0u;CNT_F10_HIT=0u;CNT_G1=0u;CNT_G2=0u;
BP_XV_0.v=VZ;BP_XV_1.v=VZ;BP_XV_2.v=VZ;BP_XV_3.v=VZ;BP_XV_4.v=VZ;BP_XV_5.v=VZ;BP_XV_6.v=VZ;BP_XV_7.v=VZ;BP_XV_8.v=VZ;BP_XV_9.v=VZ;BP_XV_10.v=VZ;BP_XV_11.v=VZ;BP_XV_12.v=VZ;
BP_XV_13.v=VZ;BP_XV_14.v=VZ;BP_XV_15.v=VZ;BP_XV_16.v=VZ;BP_XV_17.v=VZ;BP_XV_18.v=VZ;BP_XV_19.v=VZ;BP_XV_20.v=VZ;BP_XV_21.v=VZ;BP_XV_22.v=VZ;BP_XV_23.v=VZ;BP_XV_24.v=VZ;
BP_A0_0.v=VZ;BP_A0_1.v=VZ;BP_A0_2.v=VZ;BP_A0_3.v=VZ;BP_A0_4.v=VZ;BP_A0_5.v=VZ;BP_A0_6.v=VZ;BP_A0_7.v=VZ;BP_A0_8.v=VZ;BP_A0_9.v=VZ;BP_A0_10.v=VZ;
BP_CV_0.v=VZ;BP_CV_1.v=VZ;BP_CV_2.v=VZ;BP_VAL.v=VZ;
BATCH_ACTIVE=0u;BATCH_SLOT=0u;S0_REM=W_CV_WIN;S0_G16_W14=CORE_G16 - S1_W14;S0_G17_W15=CORE_G17 - S1_W15;
do {
S0_REM--;S1_LASTCV=(u1)(S0_REM == 0u);
BATCH_SLOT=BATCH_ACTIVE;BP_SL0=(u1)(BATCH_SLOT&1u);BP_SL1=(u1)((BATCH_SLOT>>1u)&1u);BP_SL2=(u1)((BATCH_SLOT>>2u)&1u);BATCH_ACTIVE=add8(BATCH_ACTIVE,1u);
independent_uniform_random256(&C39_CV_IN0);
independent_uniform_random256(&C39_CV_IN1);
compress39_cv_reg();
CV_B0_CUR.b0_lo.v=C39_CV_IN0.v;CV_B0_CUR.b0_hi.v=C39_CV_IN1.v;
CV_CUR.cv0=(u32)C39_CV_OUT.w0;CV_CUR.cv1=(u32)(C39_CV_OUT.w0 >> 32);
CV_CUR.cv2=(u32)C39_CV_OUT.w1;CV_B0_CUR.cv3=(u32)(C39_CV_OUT.w1 >> 32);
CV_CUR.cv4=(u32)C39_CV_OUT.w2;CV_CUR.cv5=(u32)(C39_CV_OUT.w2 >> 32);
CV_B0_CUR.cv6=(u32)C39_CV_OUT.w3;CV_B0_CUR.cv7=(u32)(C39_CV_OUT.w3 >> 32);
S0_CW0=S0(CV_CUR.cv0) + maj32(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2);
CV_CUR.ce0=CV_B0_CUR.cv3 - S0_CW0;
S0_CW0=0xbd75d068u - S0_CW0 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6);
CV_CUR.ch0=0x8ec8bb6fu - CV_B0_CUR.cv6;
CV_CUR.c9 =S0_G16_W14 - S0_CW0;
CV_CUR.cx0=CV_CUR.c9 - C_BASE - CV_CUR.ch0;
CV_CUR.done=0u;
CV_SLOT_7=CV_SLOT_6;CV_SLOT_6=CV_SLOT_5;CV_SLOT_5=CV_SLOT_4;CV_SLOT_4=CV_SLOT_3;
CV_SLOT_3=CV_SLOT_2;CV_SLOT_2=CV_SLOT_1;CV_SLOT_1=CV_SLOT_0;CV_SLOT_0=CV_CUR;
CV_B0_7=CV_B0_6;CV_B0_6=CV_B0_5;CV_B0_5=CV_B0_4;CV_B0_4=CV_B0_3;
CV_B0_3=CV_B0_2;CV_B0_2=CV_B0_1;CV_B0_1=CV_B0_0;CV_B0_0=CV_B0_CUR;
S0_C01=CV_CUR.cv0 ^ CV_CUR.cv1;S0_CA1=CV_CUR.cv0 & CV_CUR.cv1;S0_C45=CV_CUR.cv4 ^ CV_CUR.cv5;
S1P_P9 =(u1)(((CV_CUR.c9>>9) & (CV_CUR.c9>>10) & (CV_CUR.c9>>11)) & 1u);
S0_A9B=xor8((u8)((CV_CUR.c9>>9)&0xfu),8u);
S1P_A9E=(u1)(S0_A9B == 15u);
S1P_S9S=add8(S0_A9B,(u8)((CV_CUR.ce0>>9)&0xfu));
S1P_P18=(u1)(((CV_CUR.c9>>18)&(CV_CUR.c9>>19)&(CV_CUR.c9>>20)&(CV_CUR.c9>>21)) & 1u);
S0_SH=add16((u16)((CV_CUR.c9>>18)&0xfffu),(u16)((CV_CUR.ce0>>18)&0xfffu));
S1P_LO7=(u8)(S0_SH & 0x7fu);S1P_HI5=(u8)((S0_SH >> 7) & 0x1fu);
S1P_PG =(u1)(S1P_LO7 >= 126u);
S1P_SLW=o1(o1(S1P_P9,S1P_A9E),o1(S1P_P18,S1P_PG));
if (S1P_SLW) { if (CNT_S1_SLW >= CAP_S1_SLW) { return CAP_ABORT;} CNT_S1_SLW++;}
S1P_CV5=CV_CUR.cv5;S1P_C0X1=S0_C01;S1P_C0A1=S0_CA1;S1P_C4X5=S0_C45;S1P_CE0=CV_CUR.ce0;S1P_C9=CV_CUR.c9;S1P_CX0=CV_CUR.cx0;
s1_v5_8blk();
S1_C9A=CV_CUR.c9 - 0x7ffc0e07u;S1_NC01=~S0_C01;S1_CX0CA1=CV_CUR.cx0 + S0_CA1;S1_C45_ARG=S0_C45;
S0_RC=push_s1_all8();
if (S0_RC != 0) { return S0_RC;}
} while (!S1_LASTCV);
return NOT_FOUND;

}
static void store_u32_be(uint8_t *dst,u32 v) {
dst[0]=(uint8_t)(v >> 24);dst[1]=(uint8_t)(v >> 16);
dst[2]=(uint8_t)(v >> 8);dst[3]=(uint8_t)(v);
}
static void store_u256_be(uint8_t *dst,u256_t w) {
store_u32_be(dst +  0,(u32)(w.w0));store_u32_be(dst +  4,(u32)(w.w0 >> 32));
store_u32_be(dst +  8,(u32)(w.w1));store_u32_be(dst + 12,(u32)(w.w1 >> 32));
store_u32_be(dst + 16,(u32)(w.w2));store_u32_be(dst + 20,(u32)(w.w2 >> 32));
store_u32_be(dst + 24,(u32)(w.w3));store_u32_be(dst + 28,(u32)(w.w3 >> 32));
}


int find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]) {
startup_init_advice_and_lanes();
if (!phase_P0a_find_core()) { return NOT_FOUND;}
if (!phase_P0b_certify(OFF_SCRATCH.p0a.w9_11[0],OFF_SCRATCH.p0a.w9_11[1],OFF_SCRATCH.p0a.w9_11[2])) { return NOT_FOUND;}
phase_P1_P2_build_k4();
u256_t win=u256_zero();
while (uorder256_lt(win,G_WIN_256)) {
int rc=run_r39_v51_online_window();
if (rc == FOUND) {
store_u256_be(out_m0 +  0,OUTBUF_0);store_u256_be(out_m0 + 32,OUTBUF_1);
store_u256_be(out_m0 + 64,OUTBUF_2);store_u256_be(out_m0 + 96,OUTBUF_3);
store_u256_be(out_m1 +  0,OUTBUF_4);store_u256_be(out_m1 + 32,OUTBUF_5);
store_u256_be(out_m1 + 64,OUTBUF_6);store_u256_be(out_m1 + 96,OUTBUF_7);
return FOUND;
}
win=add256(win,1u);
}
return NOT_FOUND;
}
```

---

## 5. Exact Gate-Ledger Operation Matrix (collision-gates-v3, CAP+1 Reject-Attempt Coupling & Exhibited <= 192g Control Circuits)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of W_CV = 49,152 Fresh-Coin CVs, Including Rejecting Cap-Abort Attempts)

**Coupled Rejecting-Attempt Bound (CAP + 1 Everywhere + Exact Algebraic Elimination of CNT_A0 & CNT_S15_LANE):** Every one of the 17 hard-cap checks returns CAP_ABORT immediately on failure and every caller immediately propagates CAP_ABORT out of run_r39_v51_online_window(), so **at most ONE (<= 1) rejecting cap-check attempt can occur across an entire Super-Window**. Two redundant counters are bounded algebraically without runtime counter overhead:
- S2_a0_push: every 256th pushed hit triggers flush_batch_v51(), so #pushes <= 256 * (CAP_FLUSH + 1) = 3,150,336 strictly!
- S4a_s15_lane: S15_ANY = u256_and(OR_{u4=0..15} S15_M_{u4}, BP_VAL) guarantees every hitting lane has >= 1 set bit in u4m, so #hitting_lanes <= #surviving_(lane, u4) <= CAP_S15_U4 + 1 = 1,183,136 strictly!
Conservatively setting EVERY capped site's multiplier to **CAP + 1** — plus an explicit 1-per-window 9-frame CAP_ABORT stack-unwind reserve in S0a_win_prolog (+16 call_ov/neq/eq, +32 branch_if/branch_jr) — strictly upper-bounds EVERY category, target compression, and direct control/call component on EVERY execution path including any rejecting cap attempt. Runtime-instrumented Window 10000 (49,152 live CVs) verified **41 / 41 primitive classes OBS <= CHG (0 undercounts)**.

|Site|Cap/Mult|Gates/Call|Gates/Win|Share|Description|
|-|-:|-:|-:|-:|-|
|S0a_win_prolog|1|13,607|13,607|0.00%|run_r39_v51_online_window call+ret, F0 & HI19^8 coset check, hoisted S0_G16_W14 & S0_G17_W15 subs + 9-frame CAP_ABORT unwind reserve|
|S0b_cv_outer|49,152|90,384|4,442,554,368|6.01%|2 rand256, H39, inlined compress39_cv_reg+s1_v5_8blk+push_s1_all8, countdown + !(S1_BI==8) eq8 loop, 1-sub ch0/S0_CW0 CSE, partial (w0|w1)&1|
|S0c_s1_slw_cap|9,888|471|4,657,248|0.01%|CNT_S1_SLW >= 9,887 cap + increment|
|S1_fast_8blk|49,152|58,034|2,852,487,168|3.86%|Fused 8-block s1_v5_8blk fast path mod-8/32 S1_TSC dedup + 3-track (c6,e6) XOR hoist (71x,42a,0o) + 8x 1-gate/4a s1_epil_1blk (8x,32a,0o) (79 xor256 + 74 and256 + 0 or256, 29 i8_add; Table 5.1b L2655)|
|S1_slow_delta|9,888|19,980|197,562,240|0.27%|Slow-CV excess of s1_v5_8blk (+41 xor256 + 22 and256 + 0 or256; Table 5.1b L2656)|
|S2_a0_push|3,147,008|1,807|5,686,643,456|7.70%|ctz16 (u16 PUSH_U16), hoisted pat_h + c9_adj-d16*8 Xv, 40x SHL1_W0 (40x or1), flush/roll check|
|S3a_flush_ctrl|12,293|51,539|633,568,927|0.86%|flush_batch_v51 + hoisted 3-coset De Morgan s15_sub_f0/m3/p1 (72 xor256 + 69 and256 + 0 or256) + 3x s15_filter + 12x eq8 drain_limb_64 + <=3x roll_bp_limbs|
|S3b_s15_filter|36,879|623,360|22,988,893,440|31.12%|v5.1 branchless s15_filter_256: 2,435g Paar+LNS k=8 (msk=0x57d) + BP_VAL (1,692 xor256 + 488 and256 + 255 or256)|
|S3c_drain_iter|1,180,128|1,017|1,200,190,176|1.62%|8x-unrolled drain_limb_64 body (!(DL_I==8u) eq8 + 8 branchless (u1)(any & 1ULL) checks)|
|S4a_s15_lane|1,183,136|296|350,208,256|0.47%|Inlined hitting lane (<= CAP_S15_U4 + 1): hierarchical PACK8_SEQ 16b u4m pack + y0..24 + while(u4m) exit|
|S4b_ru4_11chk|1,183,136|1,322|1,564,105,792|2.12%|Surviving (Y, u4) (<= 1,183,136): ctz16, CNT_S15_U4 cap, inlined ru4_v51 Phase 1 (299g subcircuit; site total 236 xor1 + 47 and1 + 22 or1; Table 5.1b L2662)|
|S4c_d19_claw_chk|149,385|5,205|777,548,925|1.05%|True D_{B8,b5} hit: ru4_v51 Phase 2 + PACK8_SEQ HTC_U/HTC_A0IDX, handle_true_claw call+ret, branch-tree load_cv_slot, df32|
|S5a_claw_prep|74,925|105,356|7,893,798,300|10.69%|Claw setup (MJA/CHE CSE, shift-OR FIB, u8 cat4 dispatch, DL_1 sunk), inlined 4-block s2_prefix_4blk (248 xor256 + 96 and256 + 4 or256), DRAIN_4S|
|S6a_s2_4s_c02|35,409|267,833|9,483,698,697|12.84%|Inlined 4-block lockstep eval_stage2_4s_fast_4blk w/ bit-3 collapse (cat4 in {0,2}: 640 xor256 + 228 and256 + 160 or256)|
|S6b_s2_4s_c13|26,670|292,987|7,813,963,290|10.58%|Inlined 4-block lockstep eval_stage2_4s_fast_4blk w/ bit-3 collapse (cat4 in {1,3}: 688 xor256 + 260 and256 + 176 or256)|
|S6c_s2_2s_mid|12,610|377,790|4,763,931,900|6.45%|2x 4-block eval_stage2_2s_fast_half_4blk + DL_1 + u8 R0_0/R0_1 (cat4 == 4: 960 xor256 + 256 and256 + 200 or256, 4-op FA256 + hoisted defs)|
|S6d_s2_2s_slow|1,321|572,930|756,840,530|1.02%|2x 4-block eval_stage2_2s_slow_half_4blk + DL_1, 8*(209x,38a,23o) (cat4 == 5: 1,672 xor256 + 304 and256 + 184 or256; Table 5.1b L2668)|
|S7a_s2_str|260,228|1,835|477,518,380|0.65%|process_s2_stream_v51 call+ret, CNT_S2_STR cap, 4x limb !=0, caller rc/get_cv_done|
|S7b_s2_limb|284,212|883|250,959,196|0.34%|Non-zero limb (CNT_S2_LIMB cap + 4x u16 quarter-limb while(hq) exits)|
|S8_s2y_s3pref|292,616|4,028|1,178,657,248|1.60%|stage3_check_y 1-hot u8 S2S_L8M byte-mask + PACK8_SEQ + 2s-comp SRY_K11 scalar_reconstruct_y_v5 + u8 f10_ok(S3_CN2CW2 - S3_S0Y)|
|S9a_f10_8|17,503|19,140|335,007,420|0.45%|Algebraic Stage-3 kp -> 8 a3 (b1==0, u8 eq loops) + S3_A2/S3_KP/S3_A2E6 + S3_W11 OR-tree + (e6^e7)[30] + FIB|
|S9b_f10_16|3,666|36,314|133,127,124|0.18%|Algebraic Stage-3 kp -> 16 a3 (b1==1, u8 eq loops) + S3_A2/S3_KP/S3_A2E6 + S3_W11 OR-tree + (e6^e7)[30] + FIB|
|S10_f10_hit|3,639|5,103|18,569,817|0.03%|CNT_F10_HIT cap + e4, e5, w8 + u8 f8_ok_p4 + f11_tier|
|S11_good_pair|417|174,123|72,609,291|0.10%|1-per-CV test_verified_good_pair (<= 417): load_cv_b0, 2x compress39_ver_reg, set_cv_done, 32x sel64 on OUTBUF_0..7|
|**TOTAL B_win (incl. H_win = 49,986 compressions)**|**24 sites**|—|**73,877,114,796**|**100.00%**|**73.877 B gates/win site subtotal (+ 227,377,152g `wasm_sret_outptr_mux` + 420,442,176g `am_online_stack_fixed` = 74,524,937,951; CAP+1 + abort unwind)**|

### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; 0 Unpriced Ops)

|Site|Mult|Exact Non-Zero Primitive Counts per Execution|
|-|-:|-|
|S0a_win_prolog|1|call_ov=17,i32_sub=4,i32_xor=1,i32_eq=16,i32_neq=20,i32_ucomp=1,i1_and=2,i1_or=3,i1_neq=1,branch_if=40,branch_jr=36|
|S0b_cv_outer|49,152|call_ov=3,H39=1,rand256=2,i32_add=2,i32_sub=11,i32_and=12,i32_xor=14,i32_eq=1,i32_neq=2,i16_add=1,i16_and=2,i16_neq=128,i8_add=10,i8_and=3,i8_xor=1,i8_eq=11,i8_ucomp=1,i1_and=30,i1_or=5,i1_neq=1,branch_if=143,branch_jr=13|
|S0c_s1_slw_cap|9,888|i32_ucomp=1,i32_add=1,branch_if=1,branch_jr=1|
|S1_fast_8blk|49,152|xor256=79,and256=74,or256=0,i8_add=29,i8_sub=1,i8_and=28,i8_xor=8,i1_xor=9,i1_and=75,i1_or=2,branch_if=99,branch_jr=83|
|S1_slow_delta|9,888|xor256=41,and256=22,i1_and=12,branch_if=20,branch_jr=20|
|S2_a0_push|3,147,008|i32_add=4,i32_sub=2,i32_and=2,i32_xor=5,i16_sub=1,i16_and=1,i16_or=1,i16_neq=1,i32_ctz=1,i8_and=1,i8_or=2,i1_and=33,i1_or=40,branch_if=2,branch_jr=1|
|S3a_flush_ctrl|12,293|call_ov=19,xor256=72,and256=69,or256=0,i32_add=1,i32_neq=13,i32_ucomp=1,i8_sub=12,i8_eq=12,i1_and=29,branch_if=56,branch_jr=49|
|S3b_s15_filter|36,879|xor256=1692,and256=488,or256=255|
|S3c_drain_iter|1,180,128|i8_add=1,i8_eq=1,i1_and=8,branch_if=9,branch_jr=1|
|S4a_s15_lane|1,183,136|i16_or=1,i8_or=14,i16_neq=1,i1_and=41,branch_if=1,branch_jr=0|
|S4b_ru4_11chk|1,183,136|i32_ucomp=1,i32_add=1,i32_ctz=1,i16_sub=1,i16_and=1,i16_neq=1,i1_xor=236,i1_and=47,i1_or=22,branch_if=4,branch_jr=1|
|S4c_d19_claw_chk|149,385|call_ov=1,i32_add=6,i32_sub=6,i32_and=9,i32_or=4,i32_xor=9,i32_neq=2,i32_ucomp=1,i16_or=3,i8_sub=1,i8_or=39,i1_xor=143,i1_and=20,i1_sel=7,branch_if=12,branch_jr=5|
|S5a_claw_prep|74,925|xor256=248,and256=96,or256=4,i64_or=48,i64_neq=16,i32_add=4,i32_sub=12,i32_and=12,i32_or=2,i32_xor=8,i32_eq=1,i32_ucomp=2,i16_add=1,i16_and=2,i8_and=4,i8_eq=5,i8_ucomp=1,i8_sel=1,i1_and=23,i1_or=2,branch_if=49,branch_jr=28|
|S6a_s2_4s_c02|35,409|xor256=640,and256=228,or256=160,i8_eq=2,i1_and=27,branch_if=28,branch_jr=20|
|S6b_s2_4s_c13|26,670|xor256=688,and256=260,or256=176,i8_eq=2,i1_and=29,branch_if=31,branch_jr=23|
|S6c_s2_2s_mid|12,610|call_ov=2,xor256=960,and256=256,or256=200,i32_sub=1,i32_and=3,i32_xor=1,i8_and=2,i8_eq=10,i8_ucomp=2,i8_sel=4,i1_and=70,i1_sel=10,branch_if=80,branch_jr=68|
|S6d_s2_2s_slow|1,321|call_ov=2,xor256=1672,and256=304,or256=184,i32_add=4,i32_sub=1,i32_and=1,i32_xor=1,i32_eq=4,i32_scomp=6,i1_and=74,branch_if=92,branch_jr=92|
|S7a_s2_str|260,228|call_ov=1,i64_neq=4,i32_ucomp=1,i32_add=1,i32_neq=1,i1_and=3,i1_or=1,i1_sel=7,branch_if=7,branch_jr=1|
|S7b_s2_limb|284,212|i16_neq=4,i32_ucomp=1,i32_add=1,branch_if=5,branch_jr=0|
|S8_s2y_s3pref|292,616|call_ov=1,i32_add=2,i32_sub=2,i32_and=1,i32_or=2,i32_xor=4,i32_neq=1,i32_ucomp=1,i16_add=2,i16_sub=2,i16_and=6,i16_or=4,i16_neq=1,i8_and=26,i8_or=49,i8_xor=1,i8_eq=24,i8_sel=2,i1_xor=79,i1_and=236,i1_or=9,i1_sel=7,branch_if=7,branch_jr=3|
|S9a_f10_8|17,503|i32_add=11,i32_sub=27,i32_and=72,i32_or=23,i32_xor=52,i32_neq=8,i32_ucomp=1,i32_sel=2,i8_add=15,i8_xor=1,i8_eq=21,i8_ucomp=2,i8_sel=2,i1_and=8,branch_if=40,branch_jr=31|
|S9b_f10_16|3,666|i32_add=19,i32_sub=51,i32_and=136,i32_or=38,i32_xor=100,i32_neq=16,i32_ucomp=1,i32_sel=4,i8_add=30,i8_xor=1,i8_eq=42,i8_ucomp=3,i8_sel=2,i1_and=16,branch_if=78,branch_jr=62|
|S10_f10_hit|3,639|i32_add=4,i32_sub=10,i32_and=8,i32_xor=17,i32_eq=8,i32_neq=1,i32_ucomp=1,i8_and=4,i8_or=2,i8_eq=1,i8_sel=2,branch_if=11,branch_jr=3|
|S11_good_pair|417|call_ov=3,H39=2,xor256=1,i64_or=19,i64_neq=1,i64_sel=88,i32_add=14,i32_sub=76,i32_and=48,i32_xor=68,i32_ucomp=1,i32_neq=1,i32_sel=21,i8_eq=9,i1_and=3,i1_or=8,branch_if=5,branch_jr=4|

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (Exhibited <= 192g Circuits in Appendix G.BR)

Every narrow branch_if in P4 tests a 1-bit wire from a charged narrow compare/bit-op (exhibited 96g 32-bit PC mux `3w=96g` in G.BR); every join/backedge/return uses 96g PC/LR mux (G.BR); and every non-inlined online call (13 non-recursive NOINLINE functions, depth <=9) charges BOTH 192g call_overhead AND 96g return (288g). All CAP + 1 rejecting attempts and 9-frame CAP_ABORT unwind transfers are included. Outer 256-bit win < G_WIN_256 and P0b remain at conditional-branch256 = 1,532.

|Site|Mult|br_if|br/ret|call|br_if/win|br/ret/win|call/win|Exact Condition / Transfer / Non-Inlined Call Mapping|
|-|-:|-:|-:|-:|-:|-:|-:|-|
|S0a_win_prolog|1|40|36|17|40|36|17|run_r39_v51_online_window call+ret, F0 & HI19^8 coset check + S0_G16/17 subs + 9-frame CAP_ABORT unwind reserve|
|S0b_cv_outer|49,152|143|13|3|7,028,736|638,976|147,456|s1_v5_8blk + 2x rand256 (3 calls/rets; compress39_cv_reg & push_s1_all8 inlined), loop/slot/slw/rc, 9x bi<8, 128x while(_w) exits|
|S0c_s1_slw_cap|9,888|1|1|0|9,888|9,888|0|CNT_S1_SLW >= 9,887 branch + join|
|S1_fast_8blk|49,152|99|83|0|4,866,048|4,079,616|0|2-track C6 + 3-track (c6,e6) + mod-8/32 S1_TSC dedup + 8x 1-gate/4a epil (99 br_if / 83 br_jr)|
|S1_slow_delta|9,888|20|20|0|197,760|197,760|0|Excess 1-bit wire branches/joins on slow==1 inside s1_v5_8blk|
|S2_a0_push|3,147,008|2|1|0|6,294,016|3,147,008|0|while(_w) enter, (BP_VAL.w3>>63)&1 flush + backedge|
|S3a_flush_ctrl|12,293|56|49|19|688,408|602,357|233,567|flush_batch_v51 + hoisted s15_sub_f0/m3/p1 (25 f0 brs)+3x s15+12x eq8 drain+<=3x roll_bp_limbs (<=19 calls/rets)|
|S3b_s15_filter|36,879|0|0|0|0|0|0|Branchless s15_filter_256 (Paar+LNS 2,435g circuit, 0 branches)|
|S3c_drain_iter|1,180,128|9|1|0|10,621,152|1,180,128|0|!(DL_I==8u) eq8 header + 8 (any&1)!=0 checks + backedge|
|S4a_s15_lane|1,183,136|1|0|0|1,183,136|0|0|while(u4m) exit (inlined in DRAIN_1BIT, 0 call/ret)|
|S4b_ru4_11chk|1,183,136|4|1|0|4,732,544|1,183,136|0|while(u4m) enter + CNT_S15_U4 cap + ru4 o1 + caller o1 + backedge|
|S4c_d19_claw_chk|149,385|12|5|1|1,792,620|746,925|149,385|handle_true_claw call+ret, ok0/ok1, rc, CNT_S15_D19, get_cv_done, 3-level tree load_cv_slot, df32|
|S5a_claw_prep|74,925|49|28|0|3,671,325|2,097,900|0|s2_prefix_4blk (inlined), CNT_CLAW, cat4 tree/cap, 23 shared prefix ifs/joins, 2 dispatch, 16x u256_nz|
|S6a_s2_4s_c02|35,409|28|20|0|991,452|708,180|0|eval_stage2_4s_fast_4blk (inlined), bit-3 collapsed mid_eda/r0/S2_FINISH branches/joins (cat4 in {0,2})|
|S6b_s2_4s_c13|26,670|31|23|0|826,770|613,410|0|eval_stage2_4s_fast_4blk (inlined), bit-3 collapsed c02 + dl_0 branch tree (cat4 in {1,3})|
|S6c_s2_2s_mid|12,610|80|68|2|1,008,800|857,480|25,220|2x eval_stage2_2s_fast_half_4blk calls+rets + c2_0/c2_1 + shared wire branches/joins|
|S6d_s2_2s_slow|1,321|92|92|2|121,532|121,532|2,642|2x eval_stage2_2s_slow_half_4blk calls+rets + shared u14 loop & wire branches/joins|
|S7a_s2_str|260,228|7|1|1|1,821,596|260,228|260,228|process_s2_stream_v51 call+ret, CNT_S2_STR, 4x limb !=0, caller rc/get_cv_done|
|S7b_s2_limb|284,212|5|0|0|1,421,060|0|0|CNT_S2_LIMB + 4x u16 while(hq) exits|
|S8_s2y_s3pref|292,616|7|3|1|2,048,312|877,848|292,616|stage3_check_y call+ret, while(hq) enter/backedge, 1-hot u8 S2S_L8M if/else, CNT_S2Y, u8 f10_ok, b1, caller rc/done|
|S9a_f10_8|17,503|40|31|0|700,120|542,593|0|CNT_F10_8 + 23 loop headers (15 backedges) + 8x (e6^e7)[30]/FIB (16 continues)|
|S9b_f10_16|3,666|78|62|0|285,948|227,292|0|CNT_F10_16 + 45 loop headers (30 backedges) + 16x (e6^e7)[30]/FIB (32 continues)|
|S10_f10_hit|3,639|11|3|0|40,029|10,917|0|CNT_F10_HIT + f8_ok + 8x f11_tier + tr!=0|
|S11_good_pair|417|5|4|3|2,085|1,668|1,251|test_verified_good_pair+2x compress39_ver_reg (3 calls/rets), tr==1, CNT_G1/G2, if(hit), caller rc|
|**Total Online Narrow Control / Window**|24 sites|—|—|—|**50,353,377**|**18,104,878**|**1,112,382**|(50,353,377 + 18,104,878) x 96 + 1,112,382 x 192 = 6,785,569,824 gates/win|

### 5.2 Per-Window Totals W_i(win) & Global Attack Totals (G_WIN = 74,799,761,907,615,814,849)
|Category ID (gate-ledger.json)|Official caps-v7 / v3 Entry|Cap|Per-Win W_i(win)|Global Formula|
|-|---|-:|-:|-|
|owr_xor256|old_word_ram_primitive_caps.xor256|256|141,479,629|G_WIN x 141,479,629|
|owr_and256|old_word_ram_primitive_caps.and256|256|48,529,949|G_WIN x 48,529,949|
|owr_or256|old_word_ram_primitive_caps.or256|256|22,828,269|G_WIN x 22,828,269|
|int64_or|integer_caps_by_width.or[64]|64|3,604,323|G_WIN x 3,604,323|
|int64_not_equal|integer_caps_by_width.not_equal[64]|127|2,240,129|G_WIN x 2,240,129|
|int64_select|integer_caps_by_width.select[64]|192|36,696|G_WIN x 36,696|
|int32_add|integer_caps_by_width.add[32]|154|16,505,200|G_WIN x 16,505,200|
|int32_sub|integer_caps_by_width.subtract[32]|154|9,956,894|G_WIN x 9,956,894|
|int32_and|integer_caps_by_width.and[32]|32|11,267,092|G_WIN x 11,267,092|
|int32_or|integer_caps_by_width.or[32]|32|1,874,499|G_WIN x 1,874,499|
|int32_xor|integer_caps_by_width.xor[32]|32|20,918,404|G_WIN x 20,918,404|
|int32_equal|integer_caps_by_width.equal[32]|63|158,489|G_WIN x 158,489|
|int32_not_equal|integer_caps_by_width.not_equal[32]|63|1,312,483|G_WIN x 1,312,483|
|int32_ucomp|integer_caps_by_width.unsigned_compare[32]|125|2,366,834|G_WIN x 2,366,834|
|int32_scomp|integer_caps_by_width.signed_compare[32]|127|7,926|G_WIN x 7,926|
|int32_ctz|integer_caps_by_width.ctz[32]|137|4,330,144|G_WIN x 4,330,144 (every `ctz16` call: `(u16)__builtin_ctz((u32)x)`, source L57)|
|int32_select|integer_caps_by_width.select[32]|96|58,427|G_WIN x 58,427|
|int16_add|integer_caps_by_width.add[16]|74|709,309|G_WIN x 709,309|
|int16_sub|integer_caps_by_width.subtract[16]|74|4,915,376|G_WIN x 4,915,376|
|int16_and|integer_caps_by_width.and[16]|16|6,333,994|G_WIN x 6,333,994|
|int16_or|integer_caps_by_width.or[16]|16|5,948,763|G_WIN x 5,948,763|
|int16_not_equal|integer_caps_by_width.not_equal[16]|31|13,234,200|G_WIN x 13,234,200|
|int16_ctz|integer_caps_by_width.ctz[16]|58|0|G_WIN x 0 (priced in int32_ctz)|
|int8_add|integer_caps_by_width.add[8]|34|3,469,581|G_WIN x 3,469,581|
|int8_sub|integer_caps_by_width.subtract[8]|34|346,053|G_WIN x 346,053|
|int8_and|integer_caps_by_width.and[8]|8|12,618,212|G_WIN x 12,618,212|
|int8_or|integer_caps_by_width.or[8]|8|43,029,397|G_WIN x 43,029,397|
|int8_xor|integer_caps_by_width.xor[8]|8|756,153|G_WIN x 756,153|
|int8_equal|integer_caps_by_width.equal[8]|15|10,044,910|G_WIN x 10,044,910|
|int8_ucomp|integer_caps_by_width.unsigned_compare[8]|29|195,301|G_WIN x 195,301|
|int8_select|integer_caps_by_width.select[8]|24|760,213|G_WIN x 760,213|
|int1_xor|integer_caps_by_width.xor[1]|1|324,141,183|G_WIN x 324,141,183|
|int1_and|integer_caps_by_width.and[1]|1|300,503,264|G_WIN x 300,503,264|
|int1_or|integer_caps_by_width.or[1]|1|155,300,337|G_WIN x 155,300,337|
|int1_not_equal|integer_caps_by_width.not_equal[1]|1|49,153|G_WIN x 49,153|
|int1_select|integer_caps_by_width.select[1]|3|5,041,703|G_WIN x 5,041,703|
|owr_add256|old_word_ram_primitive_caps.add-mod-2^256|1,274|0|G_WIN = 74,799,761,907,615,814,849|
|owr_uorder256|old_word_ram_primitive_caps.unsigned-order256|1,021|0|G_WIN + 1 = 74,799,761,907,615,814,850|
|owr_cbranch256|old_word_ram_primitive_caps.conditional-branch256|1,532|0|G_WIN + 2 = 74,799,761,907,615,814,851 (outer 256-bit win < G_WIN_256 loop only)|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|98,304|G_WIN x 98,304 + 9*2^78 (2 draws/CV x 49,152 CVs + 9*2^78 P0b)|
|preproc_det_nonmem_ops|integer_caps_by_width.signed_divide[64]|50,099|—|2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872 (worst_case static extraction of ALL non-memory ops across P0a <= 2^42.03, P1 <= 2^40.39, P2 <= 2^37.12, Startup/Epilogue <= 51,500, every offline integer primitive cap <= 23,878 < 50,099; all offline calls, returns, and narrow PC muxes charged separately in preproc_wasm_ctrl_call_ret; Appendix G.DET)|
|preproc_det_mem_ops|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872 (worst_case static bound on ALL memory loads & stores across offline P0a, P1, P2, Startup, Epilogue over the full <= 1 MiB = 2^15 x 32 B address space; store[64, ab=15] strictly dominates all 8/16/32/64-bit loads/stores & 1..256-bit reads/writes; Appendix G.DET)|
|preproc_p0b_ctrl_u256|old_word_ram_primitive_caps.conditional-branch256|1,532|—|6 x 9*2^78 + 192 x 9*2^74 = 288 x 9*2^74 (worst_case pure-SSA register-only P0b loop: 5<=6/draw x 9*2^78 + <=151<=192 cbranch256/256b/or64/ne64 ops/pass x 9*2^74; ZERO pointers/arrays in loop; all 1+9*2^78+3*9*2^74 P0b/rand256 calls/returns charged separately in preproc_wasm_ctrl_call_ret)|
|preproc_p0b_u32_ops|integer_caps_by_width.add[32]|154|—|16 x 9*2^78 + 384 x 9*2^74 = 640 x 9*2^74 (worst_case pure-SSA register-only P0b u32 ops: 7<=16 f8_ok/draw x 9*2^78 + 185<=384 p0b_bwd8_reg+body u32 ops/pass x 9*2^74)|
|preproc_advice_disc_nonmem|integer_caps_by_width.signed_divide[64]|50,099|—|(2^42 + 1) x 1,024 = 4,503,599,627,371,520 (program_enforced_limit on ALL non-memory integer ops of exhibited freestanding p0_discover_advice_bounded.c (all discovery calls/returns/narrow PC muxes charged separately in preproc_wasm_ctrl_call_ret) in Appendix G.ADV covering Stage D4 exhaustive k=4..11 subset x 3 MAJ-pivot + Paar-CSE filter/ru4 synthesis + Stages D3/D1/D2 W11/Table-10/L2 discovery under global CAP_DISC_STEPS = 2^42, <= 350 <= 1,024 non-mem ops/step, ZERO libc/FP/external symbols)|
|preproc_advice_disc_mem|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|(2^42 + 1) x 256 = 1,125,899,906,842,880 (program_enforced_limit on ALL addressed-memory 8/16/32/64-bit loads/stores of exhibited freestanding p0_discover_advice_bounded.c in Appendix G.ADV covering Stage D4 filter/ru4 synthesis + Stages D3/D1/D2 inside DISC_MEM = 952,768 B <= 1 MiB, ab=15, <= 96 <= 256 mem ops/step)|
|target_compressions|SHA-256 R=39 numerator N|67,133|49,986|G_WIN x 49,986 + 9*2^75 + 2 (49,152 first-block + 2*(192+224+1) good-pair compressions per window + 9*2^75 + 2 in P0b)|
|wasm_branch_if (direct)|Exhibited 32-bit PC mux circuit (G.BR, 3w=96g)|96|50,353,377|G_WIN x 50,353,377 x 96 (all narrow branches incl. CAP+1 rejecting attempts & abort unwind)|
|wasm_branch_join_ret (direct)|Exhibited 32-bit PC/LR mux circuit (G.BR, 3w=96g)|96|18,104,878|G_WIN x 18,104,878 x 96 (all joins/backedges/returns incl. CAP+1 rejecting attempts & abort unwind)|
|wasm_call_overhead (direct)|Exhibited 32b PC+LR_f call circuit (G.BR, 192g)|192|1,112,382|G_WIN x 1,112,382 x 192 (every non-inlined online call incl. CAP+1 rejecting attempts & abort unwind)|
|preproc_wasm_ctrl_call_ret (direct)|Exhibited 32b PC+LR_f call+ret (G.BR, 192+96=288g)|288|—|(DET_COUNT+(2^42+1)*1024+1+9*2^78+3*9*2^74) x 288 = 930,268,419,497,143,689,246,179,616 (offline D1..D4, DET, P0b incl. 9*2^78 rand256 draws)|
|wasm_sret_outptr_mux + am_online_stack_fixed (direct)|Exhibited 256b outptr mux (k=3) + complete global-bounded CFG stack/push/call (G.STK.2/3)|0–2,313|—|G_WIN*(98,304*2,313 [k=3 rand256] = 227,377,152) + 6,815,848,213,123,553,372,670,004,236 [P0b] + G_WIN*420,442,176 [`am_online_stack_fixed`]|
- **Evaluated Global Gate Work Bound (collision-gates-v3):** B_total = 5,696,784,488,174,952,703,749,679,129,274 (5.696784e+30 gates), **time_log2 = log2(B_total / 59073) = 86.317779415990** (memory_log2_bytes = 20, preprocessing_log2 = 80.776562800265, 0 online addressed-memory ops).
---

## 6. Exact 36-Carrier Closed-Form Tail Theorem, Live 2,048-Window 3-Tier Audit & Unconditional Theorem 4

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (experiments/manifest.json, <= 5.0 s Each)

All 4 sandbox scripts are pure-Python stdlib (`python3 -I`), declare `{"kind": "full-collision"}` in `experiments/manifest.json` (returning null pairs on all 256 trials by design; evidence consists of each script's visible deterministic self-checks), are 2x byte-identical, run in `<= 5.0 s`, and total `<= 65,536 B`:
1. **`r39-v51-gate-ledger-and-ram`:** Checks 80-digit Decimal `collision-gates-v3` ledger (`B_win_41 = 73,877,114,796`, `ON_MUX = 227,377,152`, `AM_STK = 420,442,176`, `B_win_eff = 74,524,937,951`, exact 36-carrier `p_tail_T2b = 3,701,071,975,710,601,917 / 2^137`, `Z_LB = 312.15`, `G_WIN = 74,799,761,907,615,814,849`, `B_total = 5,696,784,488,174,952,703,749,679,129,274`, `time_log2 = 86.317779415990`, `p_P0b,fail <= 7.30e-4 < 0.001` at the `9*2^74`-pass cap, Thm 4 Bonferroni `< 2^-94`), exact `<= 1 MiB` RAM (`1,028,547 B` & `991,050 B`), live Stage D1–D3 reachability (`adv_disc_44_w11_ok = 1`), live `P0a` (`104,339,392`), `2,048/2,048` algebraic S3, `256` live `P0b`, `'abc'`, `id=351`, `Pr[F_8] = 9/128`, `32,768` `F_9`.
2. **`r39-v51-e2e-claw-kernel`:** Builds dynamic P1/P2, verifies embedded 442-gate `ru4_scalar_11chk_v51` + `k = 8` (`msk = 0x57d`) subset (`0 FN / 524,288`, `0 FP / 4,096`), `16/16` `pick16_b`, shift-register `CV_SLOT_0..7`, `s1_v5_8blk`, all `17/17` cap aborts, planted T1/T2 1-per-CV, exact `store_u256_be` big-endian 128-byte serialization + 3-block FIPS-padded `SHA256_39`, `17/17` bit-exact Window 10000 256-CV replay, and 64 fresh live CVs.
3. **`r39-v51-36carrier-exact-tail`:** Live-computes Devon Jonte's exact `W_24` GF(2)-coset distribution over all $2^{32}$ words (`~0.15 s`), proving the exact `8 / 16 / 16 / 16 / 72` sign-class partition, Global Optimality of `1/256` across all $2^{32}$ targets $T$, and exact `ALL8` Row-26 rates (`1/256`, `8,913,152/2^32`, `1/512`); live-computes exact Row 28 (`9/128`) over all $2^{14}$ read bits; live-computes exact Row 18 counts (`12,288 / 4,096 / 1,248 / 416 / 192 / 64`), Row 19 `Y` projections (`4` on 15 bits), and Rows 22..25 exact rational probabilities across all 12 `(E20, E22)` pairs; proves `630 / 630` pairwise bit-disjointness of `C00..C35`; verifies exact `C00`, `16c`, and `36c` rational fractions; replays all 8 real 39-step SFS witnesses; runs organizer-seeded bit-exact forward SHA-256 Step 18..25 audits (`0` mismatches) + fresh-CV exact-schedule SMC probes; and confirms statistical agreement (`0.0034` bits T1, `0.0037` bits T2) against all 7 modes of the 64-rep SMC dataset.
4. **`r39-v51-op-counter-and-live-pairs`:** Verifies `16/16` distinct-CV live Standard-IV 2-block pairs (Appendix A.4) + `240` fresh CVs, checks the Window-10000 `24-site x 41-class` `obs <= chg` audit (`B_win_41 = 73,877,114,796`), and recomputes the exact 1-way ($\alpha = 0.01$, $\ln(200)$) distribution-free Maurer–Pontil LCB on the single exact-tail-weighted per-window yield $Z_w = 2\,\text{CNT\_G1}_w + \frac{34817}{32768}\,\text{CNT\_G2a}_w + \text{CNT\_G2b}_w$ (`307.786210 > 307.78`, `max = 390.5037 <= 622.006836`) over all `2,048` live held-out windows of `ef0e26f8`, and verifies in exact rational arithmetic, from the nine moment sums of Appendix A.5, that this filing's 32,768-window Maurer–Pontil bound exceeds `Z_LB = 312.15`.

### 6.2 Held-Out 2,048-Window Strict 1-per-CV Live C Benchmark (100,663,296 CVs, 0 / 2,048 Cap Aborts, Exact 3-Tier Split)

As reported by `ef0e26f8` (dariolina) for its own run: executing the verbatim freestanding Double-Claw v5.1 C engine of `466b7295` (Section 4.2 of that entry, with read-only external observation of `d11 = s0(TV_M11 + 0x0601dcd4) - s0(TV_M11)` classifying `NEW6` into `NEW6a` vs `NEW6b` with zero change to any online instruction, cap, or control path) across all `2,048` held-out fresh-coin Super-Windows (`win_id = 10000..12047`, `100,663,296` fresh uniform `B_0` CVs, `0 / 2,048` cap aborts, `0` verification failures) yields:
- **Tier 1 (`OLD3`, `CNT_G1 <= 192`):** mean = `94.721680`, sd = `9.806205`, min = `64`, max = `127 <= 192`.
- **Tier 2a (`NEW6a = {0x2000bde0, 0xe000bde0, 0x20013de0, 0xe0013de0}`, `Pr[R26] = 8,913,152/2^32`):** mean = `100.460938`, sd = `9.836446`, min = `70`, max = `137 <= 224` (**85.53% of all Tier-2 pairs!**).
- **Tier 2b (`NEW6b = {0x20013e60, 0xe0013e60}`, `Pr[R26] = 1/512`):** mean = `17.002930`, sd = `4.084980`, min = `6`, max = `32 <= 224` (`CNT_G2 = CNT_G2a + CNT_G2b`: mean = `117.463867`, sd = `10.626706`, min = `82`, max = `156 <= 224`).
- **Single-Scalar Exact-Tail-Weighted Window Yield $Z_w$ (1-Way $\alpha = 0.01$ Distribution-Free Maurer–Pontil LCB, Zero Student-t!):**
  Define for each Super-Window $w$ the exact tail-normalized yield relative to $p_{\mathrm{tail,T2b}}^{(36)}$:
  $$Z_w := 2 \cdot \mathrm{CNT\_G1}_w + \frac{34{,}817}{32{,}768} \cdot \mathrm{CNT\_G2a}_w + 1 \cdot \mathrm{CNT\_G2b}_w \in [0,\; U_Z],$$
  where deterministically (since $\mathrm{CNT\_G1}_w \le 192$ and $\mathrm{CNT\_G2a}_w + \mathrm{CNT\_G2b}_w = \mathrm{CNT\_G2}_w \le 224$):
  $$U_Z := 2 \cdot 192 + \frac{34{,}817}{32{,}768} \cdot 224 = 622.0068359375.$$
  Because all 7 SMC tail estimates are replaced by exact closed-form rational counts (Section 6.3), $\mathbb{E}[Z_w]$ is the **only** empirical expectation entering Theorem 4. Applying the finite-sample distribution-free Maurer–Pontil Empirical Bernstein lower bound at $\alpha = 0.01$ ($\ln(2/\alpha) = \ln(200)$, $n = 2{,}048$) directly to $Z_w$ gives:
  $$\bar{Z} = 313.189101,\quad s_Z = 22.887286,\quad \max_w Z_w = 390.5037 \le 622.006836,\quad \text{MP-LCB}_{\alpha=0.01}(Z_w) = \mathbf{307.786210 > 307.78 =: Z_{\mathrm{LB}}^{(2048)}}.$$
  (For comparison, 3-way Bonferroni decomposition on $(\mathrm{CNT\_G1}, \mathrm{CNT\_G2}, \mathrm{CNT\_G2a})$ gives $Z_{\mathrm{eff}} = 306.20$ on these 2,048 windows.)
- **Second audit, this filing (Appendix A.5; $n = 32{,}768$ Super-Windows `win_id = 100000..132767`, `0 / 32,768` cap aborts):** $\bar{Z} = 312.797208$, $\text{MP-LCB}_{\alpha=0.01}(Z_w) = \mathbf{312.155956 > 312.15 =: Z_{\mathrm{LB}}}$. Theorem 4 and every total use this $Z_{\mathrm{LB}}$; `307.78` above is `ef0e26f8`'s and is not used for pricing.

|Frozen Counter (17 Caps; A0/S15_LANE Algebraically Bounded!)|Window 10000 (1-per-CV)|Held-Out Mean (2,048 wins)|Held-Out Max|Frozen Hard Cap|Headroom (% / sigma)|
|-|-:|-:|-:|-:|-:|
|CNT_S1_SLW|9,596|9,463.27|9,766|9,887|+1.24% (+5.00σ)|
|CNT_FLUSH|12,287|12,286.46|12,290|12,292|+0.02% (+5.07σ)|
|CNT_S15_U4|1,176,281|1,177,650.43|1,180,851|1,183,135|+0.19% (+5.00σ)|
|CNT_S15_D19|147,237|147,438.26|148,696|149,384|+0.46% (+5.00σ)|
|CNT_CLAW|73,469|73,550.59|74,543|74,924|+0.51% (+5.00σ)|
|CNT_S2_C02|34,413|34,478.98|35,241|35,408|+0.47% (+5.00σ)|
|CNT_S2_C13|25,830|25,861.14|26,478|26,669|+0.72% (+5.00σ)|
|CNT_S2_MID|12,099|12,061.97|12,409|12,609|+1.61% (+5.00σ)|
|CNT_S2_SLOW|1,111|1,148.50|1,273|1,320|+3.69% (+5.00σ)|
|CNT_S2_STR|254,511|254,996.21|258,468|260,227|+0.68% (+5.00σ)|
|CNT_S2_LIMB|278,024|278,468.54|282,580|284,211|+0.58% (+5.00σ)|
|CNT_S2Y|286,424|286,690.28|291,011|292,615|+0.55% (+5.00σ)|
|CNT_F10_8|16,842|16,794.38|17,235|17,502|+1.55% (+5.00σ)|
|CNT_F10_16|3,421|3,362.07|3,566|3,665|+2.78% (+5.01σ)|
|CNT_F10_HIT|3,232|3,100.78|3,493|3,638|+4.15% (+5.01σ)|
|CNT_G1 (OLD3)|89|94.72|127|192|+51.18% (+9.92σ)|
|CNT_G2 (NEW6 = 100.46 T2a + 17.00 T2b)|113|117.46|156|224|+43.59% (+10.03σ)|

### 6.3 Exact Closed-Form Rational Tail Theorem for All 36 Disjoint Carriers & All 128 $\sigma_0(W_{11})$ Sign Classes (`devonjonte/bench-hashes#4`)

Incorporating and generalizing Devon Jonte's exact rational solution to Open Problem 1 of Porechna et al. (`arXiv:2611.38903`; `devonjonte/bench-hashes#4`, `devonjonte/bench-hashes:data @ 24019ad72`, Dec 2026) — whose `CORE_351` Steps 14..17 state words match `count.cpp` bit-for-bit — `ef0e26f8` (dariolina) replaces the 64-rep SMC Student-t tail lower bounds of `466b729` with **exact closed-form rational integer counts** (zero Monte Carlo, zero Student-t, zero floating-point error) under the independent uniform tail-word model `(E_18..E_24, W_24, W_26) ~ Uniform((Z/2^32Z)^9)`:

1. **Exact Rows 18..20 Integer Enumeration (`(E_18, E_19, E_20)` across all 12 `(A18, E18, E20)` carrier classes):**
   - *Exhaustive Row 18:* Enumerating all $2^{32}$ words $E_{18}$ proves exactly `73,216` satisfy $(\Delta E_{19} = \texttt{0xfff80020}, \Delta A_{19} = 0)$, of which exactly `18,304` satisfy the Row-20-forced `relE` condition $((E_{18} \oplus E_{17}) \mathbin{\&} \texttt{0x80020} = 0)$: `(A0,E18_0): 12,288`, `(A0,E18_1): 4,096`, `(A1,E18_0): 1,248`, `(A1,E18_1): 416`, `(A2,E18_0): 192`, `(A2,E18_1): 64`.
   - *Row 19 (`E_19`):* For `Y0 = 0x00080020`, `yr = Y0 | reads(Y0) | (E17 ^ F17)` has `popcount = 15`, containing bit 31 (`E17 ^ F17 = 0x80829c01`) and NOT bit 30, with exactly `4` valid base projections. For `A0`, setting `E19[30]` uniquely enforces `A19[30] = 1`; for `A1, A2` (where `A18` differs at bits 31 and 30 and `A17[31,30] = 11`), `dMaj(A19, A18, A17) = 0` requires BOTH `A19[30] = 1` and `A19[31] = 1` (checked after bit-30 carry propagation with `E19[31]` fixed by `yr`).
   - *Row 20 (`E_20`):* For each `(E18, E20)` pattern, projecting onto `zr = Z | reads(Z) | Y0` and counting surviving `E_20` via sorted semicircle (`A20[30] = 1` mod $2^{31}$ for `A0`) or sorted quarter-circle (`A20[31,30] = 11` mod $2^{32}$ for `A1, A2`) yields the exact integer counts out of $2^{96}$ (audited bit-for-bit against forward SHA-256 `rt`/`sp` with `0/100,000` mismatches on Row 18, `0/12,000` on Row 19/20, and `0/12,000` on Row 20/21):

|(A18, E18, E20) Class|Exact `xy` Count|Exact `xyz` Count (out of $2^{96}$)|$-\log_2(\Pr[\mathrm{R18..20}])$|Note|
|-:|-:|-:|-:|-|
|`(A0, E18_0, E20_0)`|3,221,225,472|369,435,907,307,504|47.607683|Exact match to `devonjonte` `count.cpp` (`K_P`)|
|`(A1, E18_0, E20_0)`|163,454,976|8,240,833,649,788|53.094073|In `C01, C09, C10`|
|`(A2, E18_0, E20_0)`|23,592,960|1,546,188,435,700|55.508147|In `C05` + 2 new carriers|
|`(A0, E18_0, E20_1)`|3,221,225,472|13,194,138,992,458|52.415038|In `C04, C07, C08`|
|`(A1, E18_0, E20_1)`|163,454,976|334,785,083,303|57.715556|In `C11` + 2 new carriers|
|`(A2, E18_0, E20_1)`|23,592,960|48,318,128,794|60.508154|3 new carriers|
|`(A0, E18_1, E20_2)`|1,073,741,824|13,194,140,712,220|52.415037|In `C06, C12, C13`|
|`(A1, E18_1, E20_2)`|54,550,528|343,731,770,079|57.677508|In `C14` + 2 new carriers|
|`(A2, E18_1, E20_2)`|7,864,320|48,318,071,192|60.508156|3 new carriers|
|`(A0, E18_1, E20_12)`|1,073,741,824|515,396,015,600|57.093110|In `C15` + 2 new carriers|
|`(A1, E18_1, E20_12)`|54,550,528|13,963,874,002|62.299020|3 new carriers|
|`(A2, E18_1, E20_12)`|7,864,320|1,761,202,705|65.286086|3 new carriers|

2. **Exact Rows 21..25 Rational Factorization (Independent of `(E20[31], E20[30])`):**
   Exhaustive bit-projection over `U = E21`, `V = E22`, `T = E23`, and `E24` (live-verified in `r39-v51-36carrier-exact-tail`, `0/4,257` mismatches vs forward SHA-256) proves that `Pr[R21..25]` is **strictly invariant** across all 4 values of `(E20[31], E20[30])` for every `(E20, E22)` pair:
   - `E20_0`: `E22_0 -> 1/2^{15}`, `E22_1 -> 1/2^{21}`, `E22_2 -> 1/2^{21}`
   - `E20_1`: `E22_0 -> 1/2^{16}`, `E22_1 -> 3/2^{24}`, `E22_2 -> 3/2^{24}`
   - `E20_2`: `E22_0 -> 1/2^{17}`, `E22_1 -> 1/2^{23}`, `E22_2 -> 1/2^{23}`
   - `E20_12`: `E22_0 -> 1/2^{18}`, `E22_1 -> 1/2^{25}`, `E22_2 -> 1/2^{24}`
   Summing over disjoint carriers yields exact rational `Pr[R18..25]`:
   - Single carrier `C00` ($K_P$): `23,089,744,206,719 / 2^107 = 2^-62.607683`
   - 16 carriers `C00..C15`: `51,391,536,671,864,923 / 2^118 = 2^-62.450321` (`+0.157362` bits over `C00`)
   - **All 36 carriers `C00..C35`:** `411,230,219,523,400,213 / 2^121 = 2^-62.449616` (`+0.158066` bits over `C00`)

3. **Exact Rows 24..38 (`W_24` GF(2)-Coset Theorem, Row 28 `9/128`, & Full Closed-Form Tail):**
   Live-verified inside `r39-v51-36carrier-exact-tail` (`~0.15 s` pure Python):
   - Row 24 (`dE20 + dW24 = 0`): `Pr = 1`; Row 26 (`s1(W24 + 0x03010000) - s1(W24) = 2^{31} - C_11`): exact GF(2)-coset enumeration over all $2^{32}$ words `W_24` proves `Pr[R26] = 1/256` on `OLD3` (globally optimal over all $2^{32}$ targets `T`), `8,913,152 / 2^32 = 34,817 / 2^24` on `NEW6a`, and `1/512` on `NEW6b`; Row 27 (`dW27 = 0`): `Pr = 1`; Row 28 (`W_26 + 2^{30}`): exact enumeration over all $2^{14}$ read bits gives `1/16 + 1/128 = 9/128 = 2^-3.830075`; Rows 29..38: `Pr = 1`.
   - **Exact Closed-Form 36-Carrier Full Tail Probabilities (Rows 18..38, Zero Monte Carlo, Zero Student-t):**
     - **Tier 1 (`OLD3`):** $p_{\mathrm{tail,T1}}^{(36)} = \frac{3{,}701{,}071{,}975{,}710{,}601{,}917}{2^{136}} = 4.248622 \times 10^{-23} = \mathbf{2^{-74.317351}}$
     - **Tier 2a (`NEW6a`):** $p_{\mathrm{tail,T2a}}^{(36)} = \frac{128{,}860{,}222{,}978{,}316{,}026{,}944{,}189}{2^{152}} = 2.257145 \times 10^{-23} = \mathbf{2^{-75.229847}}$
     - **Tier 2b (`NEW6b`):** $p_{\mathrm{tail,T2b}}^{(36)} = \frac{3{,}701{,}071{,}975{,}710{,}601{,}917}{2^{137}} = 2.124311 \times 10^{-23} = \mathbf{2^{-75.317351}}$

4. **Independent Empirical Validation of Uniform-Tail Transfer Against Real SHA-256 Message Schedule:**
   Comparing `ef0e26f8`'s exact 16-carrier rational predictions (`T1 = 4.2476e-23 = 2^-74.3177`, `T2 4:2 mixture = 2.2123e-23 = 2^-75.2588`) against all 7 matched exact-schedule 64-rep SMC modes of `466b729` (448 independent runs, 190,234 verified 39-step SFS collisions, 0 fails, Appendix A.2) confirms **zero systematic schedule bias**:
   - **Tier 1 grand mean (256 runs across Modes 0..3):** `4.2377e-23 = 2^-74.3211` vs exact `4.2476e-23 = 2^-74.3177` (**difference `0.0034` bits / `-0.23%`**; per-mode $z \in [-2.27, +2.33]$).
   - **Tier 2 grand mean (192 runs across Modes 0..2):** `2.2066e-23 = 2^-75.2625` vs exact `2.2123e-23 = 2^-75.2588` (**difference `0.0037` bits / `-0.26%`**; per-mode $z \in [-0.99, +0.78]$).
   - **Real 39-step SHA-256 `finals()` empirical check (`devonjonte/bench-hashes#4`, 3,276,800 proposals):** 468 real 39-step collisions observed vs 450.00 predicted ($z = +0.85\sigma$); 0/468 violated `(E24[30]=1, dW26=2^30, dW28=0)`; observed carry splits matched exact predictions (`54.3%/45.7%` vs `50%/50%` on `W_24`; `89.3%/10.7%` vs `88.9%/11.1%` on `W_26`).

|Matched Exact-Schedule SMC Mode (64 Reps x 16 Disjoint Carriers, Appendix A.2)|Verified SFS Hits|16-Carrier SMC Mean|Exact 16c Rational|Diff (bits)|z-score|
|-|-:|-:|-:|-:|-:|
|T1_Mode1_LiveV4 (54 unique CVs)|33,889|2^-74.3236|2^-74.3177|-0.0059|-0.28σ|
|T1_Mode2_V4Engine (64 unique CVs)|34,166|2^-74.2751|2^-74.3177|+0.0426|+2.33σ|
|T1_Mode0_UnifF9 (64 unique CVs)|34,064|2^-74.3618|2^-74.3177|-0.0441|-2.27σ|
|T1_Mode3_P0b351 (64 unique CVs)|34,167|2^-74.3252|2^-74.3177|-0.0075|-0.39σ|
|T2_Mode1_LiveV4 (55 unique CVs)|18,032|2^-75.2672|2^-75.2588|-0.0085|-0.42σ|
|T2_Mode2_V4Engine (64 unique CVs)|17,941|2^-75.2807|2^-75.2588|-0.0219|-0.99σ|
|T2_Mode0_UnifF9 (64 unique CVs)|17,975|2^-75.2399|2^-75.2588|+0.0189|+0.78σ|

### 6.4 Unconditional 1-Per-CV Theorem 4 (Batch/Cap/Order-Independent Domination, Exact 80-Digit Decimal)

For one capped Super-Window over $W_{\mathrm{CV}} = 49{,}152$ fresh i.i.d. uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(49151)}$ (after fixed deterministic preprocessing P0a/P0b/P1/P2):
1. **Linear Expectation Sum (ZERO Within-CV Overlap, Exact 3-Tier Weighting):** Let $Y_i = \mathbf{1}[\text{CV } i \text{ produces a 39-step collision in the actual batched, LIFO-drained, capped Super-Window}]$ and let $N_{i,1}, N_{i,2a}, N_{i,2b} \in \{0, 1\}$ indicate whether CV $i$ tests a Tier-1 (`OLD3`), Tier-2a (`NEW6a`), or Tier-2b (`NEW6b`) verified good pair inside `test_verified_good_pair`. Because `set_cv_done(cv_tag)` stops CV $i$ immediately upon testing its first verified good pair, $N_{i,1} + N_{i,2a} + N_{i,2b} \le 1$ deterministically, and $\sum_i N_{i,1} = \mathrm{CNT\_G1} \le 192$, $\sum_i (N_{i,2a} + N_{i,2b}) = \mathrm{CNT\_G2} \le 224$. Hence by linearity of expectation under H1 + H2 + H4 + H6, using the exact rational tail ratios $p_{\mathrm{tail,T1}}^{(36)} / p_{\mathrm{tail,T2b}}^{(36)} = 2$ and $p_{\mathrm{tail,T2a}}^{(36)} / p_{\mathrm{tail,T2b}}^{(36)} = \frac{34{,}817}{32{,}768}$:
   $$\sum_{i=0}^{49151} \Pr[Y_i = 1] \ge \mathbb{E}[Z_w] \cdot p_{\mathrm{tail,T2b}}^{(36)} \ge S_{\mathrm{LB}} := 312.15 \cdot \frac{3{,}701{,}071{,}975{,}710{,}601{,}917}{2^{137}} = 6.6310372002 \times 10^{-21}.$$
2. **Exact Batch/Cap/Order-Independent Cross-CV Domination (ZERO Isolated-CV Coupling!):** For each CV $i$, define $A_i = A_i(B_0^{(i)})$ to be the complete uncapped set of ALL verified good pairs reachable by CV $i$, and $\tilde{E}_i := \mathbf{1}[\exists\, g \in A_i(B_0^{(i)}) : \mathrm{compress}_{39}(\mathrm{CV}_i, M_1) = \mathrm{compress}_{39}(\mathrm{CV}_i, M_1')]$. Pointwise $Y_i \le \tilde{E}_i$ holds deterministically for every $i$, and $\tilde{E}_0, \dots, \tilde{E}_{49151}$ are strictly i.i.d. $\mathrm{Bernoulli}(q)$ with $q \le \mathbb{E}[|A_0|] \cdot p_{\mathrm{tail,UB}} \le 0.05 \cdot 2^{-60} < 2^{-64.3219}$, so by degree-2 Bonferroni (valid for ANY joint dependence among $Y_0, \dots, Y_{49151}$):
   $$p_{\mathrm{win}} = \Pr\!\left[\bigcup_{i=0}^{49151} \{Y_i = 1\}\right] \ge S_{\mathrm{LB}} - \binom{49{,}152}{2} q^2 \ge S_{\mathrm{LB}} - 2.271873 \times 10^{-30} > S_{\mathrm{LB}} - 2^{-94} =: p_{\mathrm{win,LB}} = 6.6310371497 \times 10^{-21}.$$
3. **Amplification & Fresh-Coin Probability:** Because each Super-Window resets all counters and draws 49,152 fresh independent uniform $B_0$ blocks, all $G_{\mathrm{WIN}} = \lceil 0.4960 / p_{\mathrm{win,LB}} \rceil = \mathbf{74{,}799{,}761{,}907{,}615{,}814{,}849}$ (`0x0000000000000004_0e0e23261b3c54c1` in `G_WIN_256`) Super-Windows are strictly i.i.d. $\mathrm{Bernoulli}(p_{\mathrm{win}})$. Combining with the P0b fail probability bound $p_{\mathrm{P0b,fail}} \le e^{-9 \cdot 2^{74} \cdot p_{\mathrm{tail,T1}}^{(36)}} + e^{-2^{70}} \le 7.2970 \times 10^{-4} \le \varepsilon_{\mathrm{prep}} = 0.001$ (P0b fails only if `9*2^74` passes all fail, the first term under H1 (`P0B_LIM_H` allows exactly that many passes at 2 hashes each), or if the draw cap `P0B_LIM_T = 9*2^78` is reached first; a uniform draw passes `f8_ok` with probability exactly `9/128` (`f8_exact_ok`), so the passing draws are `Binomial(9*2^78, 9/128)`, mean `1.125 x 9*2^74`, and by the Chernoff bound fall short with probability `<= e^(-2^70)`):
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot (1 - e^{-0.4960}) = \mathbf{0.390753 > 0.39}$$
   (and $\ge 1 - e^{-0.4960} - 0.001 = \mathbf{0.390038 > 0.39}$ subtracting an explicit conservative $\varepsilon_{\mathrm{prep}} = 0.001$ margin). The 1-way $\alpha = 0.01$ finite-sample distribution-free Maurer–Pontil confidence coverage for $Z_w$ is reported strictly separately as epistemic support for H4/H6 and is NOT multiplied into algorithmic coin probability.

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **exploratory** lane. All five modeling and statistical premises (H1, H2, H4, H5, H6) are explicitly disclosed in `claim.json`:
1. **H1-tail-uniform-transfer (score-critical):** Under the independent uniform tail-word model (`(E_18..E_24, W_24, W_26)` uniform), the exact closed-form rational collision probability across the 36 formally pairwise bit-disjoint signed carriers (`C00..C35`, `630/630` disjoint) is proved deterministically with **zero Monte Carlo and zero Student-t** to equal $p_{\mathrm{tail,T1}}^{(36)} = 3{,}701{,}071{,}975{,}710{,}601{,}917 / 2^{136} = 2^{-74.317351}$ (`OLD3`), $p_{\mathrm{tail,T2a}}^{(36)} = 128{,}860{,}222{,}978{,}316{,}026{,}944{,}189 / 2^{152} = 2^{-75.229847}$ (`NEW6a`), and $p_{\mathrm{tail,T2b}}^{(36)} = 3{,}701{,}071{,}975{,}710{,}601{,}917 / 2^{137} = 2^{-75.317351}$ (`NEW6b`). The remaining heuristic premise is that live Standard-IV 2-block verified good pairs from Double-Claw v5.1 under the real SHA-256 message schedule experience no negative transfer bias below these exact closed-form values (and satisfy $p_{\mathrm{tail,UB}} \le 2^{-60}$ for every pair in $A_i$). *Evidence:* Live sandbox exact enumeration of Row 18/19/22..25, Row 26 ($2^{32}$ `W_24` GF(2)-cosets), and Row 28 (`9/128`), `630/630` disjointness, bit-exact forward SHA-256 audit (`0` mismatches), 8 real 39-step SFS witnesses, empirical agreement within `0.0034` bits (T1) and `0.0037` bits (T2) across 7 matched exact-schedule 64-rep SMC modes (190,234 verified 39-step SFS collisions, 0 fails), and Devon Jonte's real 39-step SHA-256 `finals()` test (`468` vs `450.00`, $z = +0.85\sigma$).
2. **H2-w9-zero-borrow-transfer (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (100% `F_9`, `b_band = 5`, full `524,288 / 524,288` exact `D_{B8,b5}`) introduces no negative conditioning bias on Steps 18..38 relative to uniform `F_9(W_9)` on Tier 1, Tier 2a, or Tier 2b. *Evidence:* Matched 7-mode 16-carrier exact-schedule SMC (Mode 1/2 match or beat Mode 0 uniform `F_9` control and agree with the exact rational calculation within `0.006` bits) + `240` live Standard-IV CVs in `r39-v51-op-counter-and-live-pairs`.
3. **H4-superwindow-yield-stability (score-critical):** Over fresh uniform 512-bit `B_0`, the expected exact-tail-weighted strict 1-per-CV good-pair yield per 49,152-CV Super-Window satisfies $\mathbb{E}[Z_w] \ge Z_{\mathrm{LB}} = 312.15$ (with `CNT_G1 <= 192`, `CNT_G2 = CNT_G2a + CNT_G2b <= 224`, and all 17 frozen hard caps), and the uncapped single-CV expected verified good-pair count satisfies $\mathbb{E}[|A_0|] \le 0.05$ (`> 10x` above measured `~0.0045` per CV). *Evidence:* This filing's 32,768-window live run of the combined engine (Appendix A.5: `0 / 32,768` cap aborts, 1-way $\alpha = 0.01$ distribution-free Maurer–Pontil LCB `312.155956 > 312.15`); `ef0e26f8`'s freshly executed 2,048-window (`100,663,296` uniform `B_0` CVs) live run of the verbatim v5.1 C engine of `466b7295` (`0 / 2,048` cap aborts, 1-way $\alpha = 0.01$ distribution-free Maurer–Pontil LCB `307.786210 > 307.78`, raw vectors in Appendix A.1), direct sandbox `17/17` bit-exact Window-10000 256-CV replay & fresh live CVs in `r39-v51-e2e-claw-kernel`, and direct recomputation in `r39-v51-op-counter-and-live-pairs`.
4. **H5-advice-construction-cost (supporting, exhibited freestanding C discovery & filter synthesis priced in ledger):** Advice and discovery budget identical to `466b729`: fixed-target `ADV_MEM[6]` commits `176 B` (`192 B` aligned `<= 512 B`, `nonuniform_advice_log2_bytes = 9`, SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`), with standalone freestanding `p0_discover_advice_bounded.c` (Appendix G.ADV, `991,050 B << 1 MiB`) covering Stages D1–D4 under `CAP_DISC_STEPS = 2^{42}` billed at `2^{76.59}` gates (`preprocessing_log2 = 80.776562800265`, `2.147%` of `B_total`).
5. **H6-statistical-lcb-validity (score-critical, ZERO Student-t!):** Under the exploratory assumption that the fixed-design live 32,768-window C run in Appendix A.5 faithfully executes the exhibited P0..P4 algorithm without hidden selection bias, the **single** 1-way ($\alpha = 0.01$, $\ln(200)$) **finite-sample distribution-free Maurer–Pontil Empirical Bernstein lower bound** (`312.155956 > 312.15` on $Z_w \in [0, 622.0068359375]$ over $n = 32{,}768$ i.i.d.-seed Super-Windows `w = 100000..132767`; `ef0e26f8`'s own audit of the `466b7295` engine gives `307.786210 > 307.78` over $n = 2{,}048$ Super-Windows `w = 10000..12047`) conservatively lower-bounds $\mathbb{E}[Z_w]$. **No Student-t or asymptotic normality assumption is used anywhere in the bound** (unlike `466b729`, whose distribution-free tail fallback incurred a `+1.2196`-bit penalty).

### 7.1 Sensitivity Analysis Under collision-gates-v3 (Centered on Primary 86.317779)

|Scenario|Assumptions / Change vs Primary (86.317779)|Resulting time_log2|Delta vs Primary|Delta vs Nominal 128 Ref|
|-|---|-:|-:|-:|
|**Exact-Tail 36-Carrier Double-Claw v5.1 Primary (Submitted)**|**Zero online addressed memory (0 ops)**, `collision-gates-v3` (CAP+1 + 9-frame abort unwind, G.BR 32b PC circuits 96g/192g/288g, G.STK.3 `am_online_stack_fixed = 420,442,176g/win`, exhibited `p0_discover_advice_bounded.c` `2^{76.59}`), **exact 36c rational tail (`2^{-74.317351} / 2^{-75.229847} / 2^{-75.317351}`, zero Monte Carlo, zero Student-t)**, 1-var DF Maurer–Pontil `Z_LB = 312.15`, `<= 1,028,547 B` RAM|86.317779|+0.000000|-41.682221|
|Offline advice-origin upper bound (`+2^{80}` gates)|Add `2^{80}` gates to `B_total`|86.317780|+0.000000|-41.682220|
|16-carrier exact (`C00..C15` only)|Restrict from 36 carriers to the 16 carriers `C00..C15` of `466b729` (`2^{-74.317695}` T1)|86.318116|+0.000336|-41.681884|
|3-way Bonf MP decomposition (`m1, m2, m2a`)|Replace 1-var `Z_w` MP with 3-way Bonf MP `(94.30, 117.03, 100.18)`|86.318936|+0.001157|-41.681064|
|2-tier worst-case `T2 = T2b` (`1/512`, no `NEW6a/b` split)|Ignore `NEW6a` sub-tier uplift (`8,913,152/2^{32} -> 1/512`); use 2-way Bonf MP `(94.31, 117.04)`|86.347447|+0.029667|-41.652553|
|Distribution-free Hoeffding yield (`Z = 307.58`)|Replace Maurer–Pontil (`312.15`) with Hoeffding (`U_Z = 622.01`, `n = 32,768`, $\alpha = 0.01$)|86.338604|+0.020824|-41.661396|
|Single carrier $K_P$ (`C00` only, `devonjonte` `count.cpp`)|Restrict from 36 carriers to single carrier $K_P$ (`2^{-74.437758}` T1) with 1-var MP `Z_LB = 312.15`|86.435703|+0.117924|-41.564297|
|SHL1_W0 billed at 64g (`1x or64`/call)|Reprice 40x SHL1_W0 per `S2_a0_push` from 1g to 64g (`+7.930B` g/win)|86.460687|+0.142908|-41.539313|
|Adversarial `-0.25`-bit tail transfer penalty|Shift exact 36c rational tail probabilities down by `-0.25` bits|86.562842|+0.245062|-41.437158|
|SHL1_W0 billed at 256g (full 256-bit OR)|Reprice 40x SHL1_W0 per `S2_a0_push` from 1g to 256g (`+32.100B` g/win)|86.825165|+0.507385|-41.174835|
|Adversarial `-1.00`-bit tail transfer penalty|Shift exact 36c rational tail probabilities down by `-1.00` bits; P0b caps doubled (`18*2^74` passes) to keep success `>= 0.39`|87.317779|+1.000000|-40.682221|
|All narrow `branch_if` repriced at 1,532g|Replace `wasm.control.branch_if = 96` with `conditional-branch256 = 1,532` everywhere|87.513615|+1.195836|-40.486385|
|Uncorrected live mean yield (`Z = 312.7972`)|Uncorrected sample mean `Z_bar = 312.797208` with exact 36c rational tail|86.314855|-0.002924|-41.685145|

`ctz` pricing (lever D): every row prices `ctz16` at `ctz[32] = 137`, not the parents' `ctz[16] = 58`; at the 16-bit pricing the primary figure would be `86.311284828663`.

P0b in the tail rows: per-pass P0b success is the row's Tier-1 tail probability. The 16-carrier, $K_P$ and `-0.25` rows keep the `9*2^74`-pass cap: P0b failure `<= 7.31e-4`, `1.31e-3`, `2.31e-3` and `(1 - p_fail)(1 - e^{-0.4960}) >= 0.390752`, `0.390529`, `0.390137` (all >= 0.39). The `-1.00` row would give `0.380475 < 0.39`, so doubles its caps. Primary margin: `p_P0b,fail <= eps_prep` holds to `0.064` bits below `p_tail,T1`, the product form to `0.284` bits; evidence: SMC row `T1_Mode3_P0b351` (Section 6.3, `-0.0075` bits).

---

## 8. Prior Art & Lineage Attribution

1. **Common Ancestor of Both Parents (`466b7295-d73d-4256-96bd-3e348bacdb01`, Jbenisek, `86.484827878175`):** Supplies the complete zero-addressed-memory Double-Claw v5.1 freestanding C engine (`B_win_41 = 74,028,286,267`, `ON_MUX = 227,377,152`, `am_online_stack_fixed = 420,442,176`, `B_win_eff = 74,676,109,422`, `B_preproc = 217,487,684,407,923,737,363,763,556,518`, `RAM = 1,023,569 B`), building on `f4a18bff` (`86.503141`), `30369f4f` (`86.632121`), `8a8dcba6` (0xplemonade, `86.754369`), and Double-Claw v1–v5.0.
2. **Parent, Exact Tail (`ef0e26f8-c821-488c-9326-8eaf0b223028`, dariolina, `86.364073748940`):** Supplies the exact closed-form rational tail over all 36 pairwise bit-disjoint carriers `C00..C35`, the exact 3-tier `ALL8` split, the single-scalar Maurer–Pontil bound on $Z_w$ with its 2,048-window audit (`Z_LB = 307.78`), the `r39-v51-36carrier-exact-tail` experiment, and the text of Sections 3.1, 6.2-6.4 and 7 and Appendices A.1-A.2 used here.
3. **Parent, Engine Gate Cuts (`04032871-a42c-4cac-b946-b920e9bb4140`, Jbenisek, `86.475593079514`):** Supplies the Section 4.2 source used here (all but three constant lines), its per-site counts and memory map (in that entry `B_win_41 = 73,535,033,420`; `RAM = 1,028,547 B`), and the object-file facts quoted in Section 4.1 and Appendix G.
4. **Exact Rational Tail Solution (`devonjonte/bench-hashes#4`, Devon Jonte, `devonjonte/bench-hashes:data @ 24019ad72`, Dec 2026):** Supplies the exact bit-support projection + sorted semicircle counting methodology (`count.cpp`) for Rows 18..23 of carrier $K_P$, the exact GF(2)-coset enumeration of all $2^{32}$ words $W_{24}$ deriving the `8 / 16 / 16 / 16 / 72` sign-class partition of $\sigma_0(W_{11})$ and Global Optimality Theorem (`1/256`), the exact Row-28 `9/128` count (`exact_r24_38_and_classes.py`), and the real 39-step SHA-256 `finals()` empirical check. `ef0e26f8` (dariolina) generalizes Devon Jonte's exact integer counter from $K_P$ (`C00`) to all 36 pairwise bit-disjoint carriers `C00..C35`, resolves `NEW6` into exact `NEW6a` (`8,913,152/2^32`) and `NEW6b` (`1/512`) sub-tiers on its live 2,048-window run, and applies a single-scalar distribution-free Maurer–Pontil bound on $Z_w$.
5. **Published SHA-256 Local-Collision & Free-State Foundations:** Mendel, Nad, Schläffer (ASIACRYPT 2013, LNCS 8270, pp. 262–278, Table 10 & §4.3); Porechna, Benisek, Travers, Carpenter, Olovsson, Kuthoore, Newman (`arXiv:2611.38903v1`, Nov 2026, *Free State Words, Claws and Lists: A Collision Attack on 39-Step SHA-256 in One MiB*); and `@mitchuski`, `@Jbenisek`, `@soispoke`, `@0xplemonade` for the `id=351` core, `k=4` claw-and-list engine, and `collision-gates-v3` accounting discipline.
6. **This filing:** (A) the combination of items 2 and 3, (C) the P0b certification caps `9*2^78` draws / `9*2^74` passes / `9*2^75+2` hashes with the recomputed preprocessing ledger, (B) the 32,768-window yield audit of the combined engine in Appendix A.5 (`Z_LB = 312.15`), and (D) the pricing of `ctz16` at `ctz[32] = 137`. It adds no cryptanalytic component of its own.

---

## Appendix A. Verbatim Raw Empirical Datasets (Plain Decimal & Hex, Auditable)
### A.1 Held-Out 2,048-Window (100,663,296 Uniform B_0 CVs) Strict 1-per-CV Exact 3-Tier Capped Counts (win_id = 10000..12047, Live v5.1 C Output, 0 / 2,048 Aborts)

The data in A.1.1-A.1.3 are `ef0e26f8`'s (dariolina's) 2,048-window audit, reproduced verbatim from that entry; the run was made with the `466b7295` engine (Section 6.2); this filing's own audit of the combined engine is in A.5.

#### A.1.1 Strict Unconditional 1-per-CV Tier-1 (`OLD3`, `Pr[R26]=1/256`) Counts `good_t1_1cv[0..2047]` (mean=94.721680, sd=9.806205, min=64, max=127 <= 192)
```text
89,83,102,80,97,105,90,104,117,74,116,95,102,98,98,96,100,101,85,104,85,94,76,92,91,107,100,94,80,100,101,89,95,86,87,92,96,95,90,96,86,107,94,114,106,79,85,95,81,103,100,104,89,79,82,108,96,98,102,95,90,98,96,103,103,101,83,84,91,95,98,104,74,82,85,97,95,89,96,82,109,110,111,108,95,83,95,102,99,84,88,103,94,94,94,82,96,89,110,98,103,93,80,96,97,105,89,94,90,101,96,114,101,110,101,98,110,93,79,86,94,91,90,119,87,80,96,105,87,97,87,101,107,95,83,94,94,83,84,89,99,87,92,109,88,103,86,101,85,71,109,100,87,83,96,113,100,74,94,93,75,83,81,91,104,91,100,108,75,68,99,90,102,86,92,104,97,88,127,96,99,111,81,90,100,106,78,93,101,88,90,101,100,92,100,95,95,96,85,102,108,90,98,95,118,101,97,95,87,101,105,81,89,113,110,108,101,83,84,87,97,95,100,98,110,104,117,83,105,96,99,92,95,91,86,90,93,91,94,86,80,114,103,80,92,89,90,75,87,111,100,80,97,95,105,101
104,91,87,90,90,87,108,115,81,86,87,94,98,106,103,101,98,93,96,77,98,96,81,98,110,95,99,101,98,100,93,97,112,101,89,97,105,89,86,94,94,78,97,97,77,90,113,81,88,106,93,89,91,89,94,110,92,90,100,103,103,106,101,98,99,88,81,91,102,82,71,96,105,110,82,100,98,82,104,99,83,91,79,88,112,105,103,97,88,87,92,95,98,86,80,94,92,90,77,109,88,81,80,114,86,94,101,101,104,98,101,121,103,108,95,94,81,74,106,76,107,86,87,96,90,94,92,78,98,99,89,94,115,84,90,88,94,102,109,79,83,89,103,111,109,78,91,81,94,113,86,88,104,86,105,92,104,106,86,90,81,106,105,96,84,95,112,114,103,83,103,82,90,96,103,83,93,95,96,83,79,89,90,94,92,104,84,100,93,89,85,99,84,104,87,109,88,103,111,100,90,77,87,76,93,113,86,99,80,88,108,98,92,88,84,98,79,90,117,107,95,103,80,72,108,97,90,95,84,97,99,88,101,97,82,85,100,99,93,92,89,87,94,80,91,105,114,101,99,81,87,101,89,92,84,101
90,74,83,97,93,110,94,92,71,95,108,110,110,88,93,99,80,103,89,92,78,77,103,94,97,90,101,85,97,84,87,103,88,96,88,78,83,90,82,95,85,98,92,101,109,100,102,102,108,83,102,114,94,92,101,94,96,93,92,79,92,82,91,111,119,88,93,85,100,113,87,86,113,84,105,90,92,74,101,98,88,106,89,96,111,92,99,104,111,112,99,109,92,107,81,103,97,101,81,89,88,108,89,96,83,81,120,93,106,90,91,95,97,90,98,111,98,111,105,76,90,95,90,98,85,93,97,104,106,91,101,87,85,102,108,72,98,104,97,105,105,110,95,85,100,80,113,109,100,89,96,81,80,78,92,82,103,99,104,90,95,76,97,107,106,100,112,85,93,96,93,104,102,95,89,99,89,111,77,113,109,104,97,80,83,79,89,100,97,91,85,97,95,90,91,86,103,98,105,106,97,85,95,89,102,94,104,98,94,96,86,117,101,99,91,85,101,96,93,114,108,85,94,97,90,87,91,107,85,88,72,88,79,97,112,94,84,89,87,96,91,111,85,97,87,85,82,82,95,104,97,102,83,102,112,91
102,95,94,84,112,82,102,80,86,94,96,81,92,99,84,107,93,84,99,116,90,104,93,89,105,85,98,88,96,89,114,85,95,110,97,86,95,94,103,107,90,95,89,89,87,94,95,105,98,77,88,97,98,83,96,81,91,122,80,105,105,115,101,107,89,94,111,94,97,100,92,87,89,82,101,101,89,89,100,93,94,98,106,98,114,86,115,89,95,104,115,105,95,112,95,114,95,105,118,95,92,95,107,103,103,90,116,87,86,89,101,101,104,86,77,85,113,110,93,84,81,83,85,86,79,87,85,84,92,98,98,117,96,92,97,105,102,93,104,78,98,108,88,83,112,104,85,91,96,96,88,83,104,91,88,111,100,90,86,84,93,94,93,89,91,98,97,110,94,105,103,108,100,110,94,95,84,96,86,100,90,96,88,85,91,80,90,100,98,83,107,93,97,101,102,93,87,96,82,93,81,91,85,95,111,84,90,110,94,88,96,83,94,90,107,95,92,93,101,89,96,94,69,98,80,81,77,105,102,92,80,92,87,96,102,97,105,94,92,92,106,87,101,102,100,88,105,90,100,96,102,86,102,92,94,108
101,83,83,113,79,99,86,92,88,90,91,81,96,110,98,90,86,96,88,98,89,94,117,99,82,84,99,117,87,91,97,99,87,77,88,82,93,100,102,96,90,66,115,121,103,92,120,84,101,81,76,90,101,94,85,111,113,87,111,97,85,80,78,96,97,102,91,93,108,89,100,79,100,97,82,100,79,108,94,90,87,88,99,83,92,88,108,115,96,93,81,104,94,101,100,94,111,89,86,110,100,103,88,102,83,92,91,87,100,114,94,103,106,110,111,103,87,83,92,102,90,89,105,105,87,106,88,88,82,90,86,87,94,97,90,87,84,90,90,97,102,84,101,98,74,80,107,102,96,76,107,102,114,103,100,107,83,93,95,94,103,90,79,93,94,86,93,110,87,87,75,100,90,106,92,98,100,100,78,96,107,95,103,102,81,72,86,93,71,96,93,80,91,82,115,83,97,82,89,88,96,112,79,97,101,103,88,94,91,93,83,98,127,86,109,100,86,85,91,102,91,98,97,98,114,107,104,112,110,96,76,115,106,89,103,76,111,76,88,84,97,109,101,89,108,103,107,104,82,82,97,90,88,87,101,89
97,108,92,103,99,92,104,86,98,94,103,99,102,101,100,89,84,96,90,84,106,99,75,84,85,106,100,92,94,91,105,96,83,90,105,84,122,91,93,91,85,102,74,104,89,97,80,94,91,105,88,77,100,84,94,74,86,106,80,104,100,109,111,91,101,92,80,94,96,101,91,99,87,100,95,91,89,88,97,87,64,99,95,94,101,99,95,96,84,94,96,110,88,107,94,84,99,87,111,101,102,89,121,90,84,119,119,81,93,93,92,94,77,78,99,84,77,106,79,95,115,99,85,104,94,82,101,105,92,85,98,110,88,102,90,105,92,109,89,94,97,81,98,103,93,94,91,105,91,91,92,87,107,92,87,90,94,111,78,109,107,108,91,97,98,94,87,95,96,92,94,91,86,108,88,101,89,103,89,112,78,107,98,94,85,110,97,116,94,102,80,95,86,109,92,97,85,86,87,96,96,106,86,84,91,84,105,107,100,91,96,103,94,104,88,95,102,93,95,88,89,96,103,79,105,99,88,107,86,98,95,91,100,106,89,101,92,89,79,82,93,88,76,83,106,107,105,98,107,87,98,101,95,95,84,103
94,99,92,93,99,81,93,85,95,83,83,105,94,83,80,83,95,82,90,86,80,104,86,97,98,85,104,100,95,111,90,90,104,99,94,112,110,102,100,94,94,96,101,90,96,97,96,94,102,90,101,87,106,87,106,85,90,116,72,98,91,108,94,90,106,88,109,94,102,108,89,99,99,112,95,102,95,99,105,101,98,84,83,93,93,98,108,96,112,104,100,102,93,80,83,83,102,89,103,113,79,81,106,91,88,91,98,108,105,85,95,94,105,111,88,82,84,117,108,91,89,87,91,122,101,86,98,95,81,99,79,99,95,85,103,104,76,94,97,109,100,84,107,95,99,103,104,91,103,107,104,92,91,78,79,105,93,86,110,101,117,83,92,85,88,97,81,88,100,95,106,81,73,92,94,107,91,113,104,92,101,94,115,99,100,75,97,79,103,104,88,95,101,82,76,103,115,86,103,98,88,94,93,104,109,89,92,101,77,82,124,96,99,100,93,90,110,81,97,95,87,93,107,93,78,85,105,76,96,102,94,85,88,104,95,91,116,92,100,106,100,93,90,89,91,93,82,100,101,99,100,95,103,104,102,99
102,87,90,88,97,91,102,104,103,100,103,82,97,96,91,89,102,82,96,88,92,90,78,87,101,76,90,105,86,109,92,110,90,107,87,85,94,88,92,92,93,96,85,79,88,114,105,106,65,92,85,93,95,90,86,79,83,92,93,97,90,84,89,83,84,89,98,102,99,104,111,89,95,68,106,89,92,94,99,90,81,98,89,88,109,103,92,91,102,102,96,96,89,93,100,89,76,96,86,101,103,99,100,96,98,86,83,87,90,96,96,101,90,92,79,100,96,106,88,101,95,104,88,91,102,80,87,84,89,113,93,98,92,115,96,107,102,100,99,97,83,86,89,90,109,78,97,77,110,101,74,91,101,99,101,71,89,85,94,97,80,99,99,92,84,101,80,84,96,78,89,100,85,97,95,78,123,87,97,91,96,107,80,99,96,97,106,93,108,102,100,87,97,92,85,88,110,83,117,98,95,91,88,97,97,96,105,115,80,88,94,92,97,82,104,89,83,127,86,93,106,92,100,79,102,101,117,84,108,95,92,103,96,108,94,98,97,96,95,94,96,85,115,86,106,80,97,102,93,94,87,95,100,89,89,95
```

#### A.1.2 Strict Unconditional 1-per-CV Tier-2a (`NEW6a`, `Pr[R26]=8,913,152/2^32`) Counts `good_t2a_1cv[0..2047]` (mean=100.460938, sd=9.836446, min=70, max=137 <= 224)
```text
101,94,107,91,101,95,106,100,103,96,118,103,102,94,123,102,111,93,108,104,108,102,98,101,76,84,107,73,108,102,99,90,90,90,94,92,94,98,91,112,102,113,75,118,95,93,123,115,98,94,104,98,85,100,94,92,106,86,98,103,105,84,117,103,97,97,95,95,98,112,90,94,92,88,104,96,85,90,82,124,99,96,83,93,99,91,95,98,101,102,102,105,95,87,111,101,95,106,97,94,113,128,111,99,89,99,104,100,106,97,88,97,102,108,94,104,106,109,97,92,100,103,105,91,105,86,109,88,71,116,102,117,94,110,86,98,102,108,107,97,107,102,102,99,95,93,102,113,89,97,95,90,115,95,116,108,110,106,109,98,92,91,88,103,91,103,109,92,112,104,109,97,103,109,109,120,112,95,92,114,112,109,99,108,120,100,90,105,99,105,96,128,103,100,101,95,91,101,81,109,114,93,105,96,106,101,118,115,102,117,92,113,92,96,95,90,87,113,92,86,112,118,75,104,95,106,102,106,104,112,111,95,102,98,92,104,87,87,105,90,107,106,84,93,102,106,88,96,99,103,113,95,115,118,110,103
86,112,104,107,109,89,89,88,97,107,95,97,94,106,107,110,96,96,112,111,112,99,108,101,107,98,84,96,97,117,105,99,99,108,113,107,87,89,96,96,102,99,83,114,107,102,99,109,95,96,98,99,83,105,96,106,87,84,85,86,82,109,91,111,102,99,89,121,104,100,84,109,102,98,113,87,98,96,105,99,98,102,85,77,86,96,97,93,98,70,93,100,119,92,98,91,103,102,104,94,98,89,102,87,103,100,112,104,113,99,94,109,113,97,102,96,71,99,116,99,99,94,115,101,107,100,79,122,111,87,97,89,111,93,98,109,109,96,100,96,105,104,96,90,91,86,89,113,104,112,84,114,103,96,106,97,100,99,98,103,106,101,100,104,96,111,121,88,94,90,106,109,98,86,94,99,109,91,108,116,118,102,102,92,94,92,95,106,111,92,90,108,122,103,99,102,92,98,119,104,103,91,100,86,99,104,114,97,96,96,100,104,102,89,98,93,114,100,101,114,109,93,94,99,102,104,105,90,98,97,110,103,87,113,99,90,95,93,105,109,103,101,97,96,110,114,84,103,123,102,105,98,100,95,110,104
105,72,108,104,82,103,94,103,85,97,97,115,81,82,116,100,124,98,102,98,102,111,113,100,90,94,95,131,98,75,105,111,82,100,104,97,92,92,103,101,100,99,104,90,103,95,91,97,100,88,107,102,115,100,104,104,106,104,126,101,85,89,101,105,112,94,108,88,102,100,124,107,105,92,99,101,95,88,96,98,103,105,91,99,82,94,88,98,95,111,112,91,97,102,106,106,91,113,101,107,86,107,74,110,90,92,95,104,100,95,116,101,88,101,102,96,108,111,105,101,89,97,93,102,106,101,93,92,103,104,90,97,88,90,97,96,112,122,99,94,87,96,108,90,97,102,88,101,107,100,112,106,98,94,111,89,115,94,93,103,101,105,105,88,109,123,107,121,96,101,92,91,90,90,91,112,81,105,122,102,105,100,93,102,112,109,93,90,101,103,101,108,86,87,105,85,101,96,102,98,94,95,114,109,99,96,117,91,107,88,91,92,99,97,100,106,104,94,81,93,101,105,95,100,106,100,123,100,116,106,131,100,96,101,106,113,101,104,88,96,112,103,119,101,92,100,102,96,91,88,85,87,114,113,111,89
94,107,111,97,100,97,103,94,113,93,105,112,97,104,99,107,127,92,107,117,91,89,76,102,117,101,87,97,103,94,99,100,104,113,104,90,91,96,110,93,107,103,97,93,100,104,121,81,100,104,97,98,93,99,92,88,98,109,96,104,89,103,106,97,116,98,107,116,89,114,96,111,82,102,89,101,94,100,104,99,101,89,107,101,118,108,104,79,110,106,126,106,98,98,100,105,96,91,93,98,109,105,86,106,84,101,110,94,97,82,113,111,107,104,104,96,107,82,117,92,94,100,108,111,89,119,109,101,78,88,105,97,79,96,114,106,96,110,90,95,95,94,98,89,82,112,100,99,96,97,91,90,98,101,94,123,84,99,111,90,102,117,85,104,112,106,97,98,93,113,102,94,107,96,97,108,102,86,117,109,94,96,115,111,97,99,98,101,87,100,94,82,111,95,110,96,113,83,96,97,105,111,98,103,103,96,112,105,87,92,123,83,100,110,98,107,81,87,105,88,88,93,89,102,93,129,107,102,94,101,105,107,91,105,100,97,101,116,109,104,102,95,102,101,112,90,81,105,94,99,95,107,109,96,101,94
78,97,104,103,100,96,115,92,108,98,114,92,99,93,101,108,95,110,108,96,100,100,100,114,96,97,93,93,112,100,104,95,117,97,99,88,111,113,101,110,88,106,89,97,102,104,96,109,115,103,95,89,94,105,86,94,91,103,101,89,109,118,99,111,120,103,106,116,104,97,102,100,120,85,94,101,93,111,95,101,103,94,118,95,104,108,102,101,108,103,105,102,73,86,107,88,111,90,95,95,89,109,84,98,93,85,106,97,90,103,99,79,127,87,108,88,109,108,93,103,99,96,102,87,101,92,102,103,100,86,91,101,98,93,95,97,90,81,87,81,108,112,107,107,102,103,108,106,117,92,94,111,94,107,107,114,106,100,95,99,94,103,103,93,95,100,104,88,97,100,98,98,123,104,93,94,100,126,99,109,82,96,98,101,105,102,107,97,108,102,101,104,99,108,115,98,129,105,111,101,89,119,94,108,91,104,93,103,99,112,102,104,106,95,102,106,81,110,98,115,117,89,108,112,114,102,97,87,111,119,112,94,91,96,104,110,113,104,102,86,97,105,104,95,95,95,119,119,102,94,101,103,112,89,94,114
103,103,94,94,95,103,94,101,123,122,107,106,104,99,91,94,106,104,116,110,99,93,95,108,102,108,107,108,114,111,100,110,100,101,94,102,96,109,106,125,115,101,86,93,93,91,124,112,83,108,112,110,87,96,95,97,104,105,96,100,83,86,111,93,94,96,109,85,93,105,96,99,89,113,92,99,111,89,110,105,106,106,92,90,98,86,108,92,102,124,102,89,110,99,109,92,103,117,98,98,85,108,98,101,106,86,96,110,114,84,102,105,98,102,106,92,118,103,91,99,81,100,92,101,106,91,96,93,103,100,96,94,102,115,108,106,92,108,100,89,96,103,100,92,104,93,110,98,87,106,103,115,101,99,91,86,106,81,101,122,113,95,93,91,128,114,101,111,93,110,89,98,100,89,105,114,116,104,96,108,85,109,97,104,103,100,116,111,91,119,105,93,88,111,103,118,103,101,93,111,102,101,100,86,94,108,109,108,104,92,102,93,108,108,105,106,95,105,128,96,106,107,89,92,100,103,94,103,90,114,88,102,98,106,90,97,88,110,117,93,97,115,96,97,104,94,106,99,108,101,96,116,99,106,104,83
110,105,121,107,103,104,103,94,101,114,112,90,110,82,115,79,105,84,110,97,92,96,92,100,109,106,100,72,98,125,96,88,102,113,88,97,84,112,98,102,104,113,106,108,103,117,101,107,109,90,111,112,113,103,87,132,102,94,103,96,106,102,96,98,121,102,104,94,101,104,99,91,90,100,87,86,107,103,92,99,127,112,111,122,99,94,98,97,106,110,95,91,116,103,97,100,111,103,92,83,115,94,94,115,91,90,104,90,102,87,93,105,97,105,100,87,99,96,104,104,74,96,108,120,99,119,93,102,117,105,106,84,101,91,99,95,115,105,103,111,94,80,110,105,99,122,108,107,93,91,101,110,88,106,80,96,111,104,107,107,91,96,104,94,104,101,95,97,91,122,102,106,98,110,101,104,99,97,91,109,85,88,102,101,93,101,92,82,97,109,83,121,100,104,89,119,86,102,100,100,92,99,95,106,107,105,115,83,90,108,109,91,87,107,101,87,110,85,96,93,90,89,93,85,101,88,104,110,92,91,118,101,106,104,88,102,100,106,108,95,107,86,97,97,98,103,107,107,107,100,104,110,81,98,101,95
98,107,103,118,111,96,104,123,91,104,99,106,103,116,102,94,107,107,105,92,104,95,116,113,97,108,93,98,99,96,97,84,108,77,111,95,82,114,99,85,123,117,99,91,98,96,102,112,82,95,107,88,95,97,84,116,101,104,106,82,127,92,117,131,106,108,88,104,96,90,114,104,99,98,106,101,107,108,91,86,104,107,105,92,114,104,89,89,137,85,119,100,96,101,110,94,88,102,119,102,118,101,84,98,102,107,102,95,109,100,82,119,91,129,71,104,92,110,90,83,115,102,114,112,97,97,93,112,113,83,99,118,95,114,107,99,87,96,81,89,118,93,117,127,107,109,117,96,112,100,100,104,82,96,97,104,103,100,119,78,121,90,108,91,102,96,85,114,105,99,87,111,125,100,95,104,105,113,95,109,102,107,114,99,94,107,97,89,93,99,115,95,79,107,89,99,99,85,91,89,86,90,84,104,98,110,120,107,76,99,118,114,94,102,94,97,79,112,102,90,110,105,102,106,107,88,103,95,78,94,101,93,83,91,102,102,92,101,105,91,111,106,89,85,107,98,112,115,95,104,104,84,120,106,86,97
```

#### A.1.3 Strict Unconditional 1-per-CV Tier-2b (`NEW6b`, `Pr[R26]=1/512`) Counts `good_t2b_1cv[0..2047]` (mean=17.002930, sd=4.084980, min=6, max=32 <= 224; `good_t2_1cv = good_t2a_1cv + good_t2b_1cv`, max=156 <= 224; 1-var `Z_w` mean=313.189101, sd=22.887286, MP LCB=307.786210 > 307.78)
```text
12,21,19,16,13,17,27,13,19,21,14,19,15,13,21,19,18,15,13,12,20,19,13,14,19,19,14,11,22,17,12,20,13,15,23,20,20,15,22,17,8,10,15,21,14,22,19,24,20,15,22,11,19,12,19,22,19,16,14,12,16,18,16,18,20,19,11,16,15,22,12,14,12,20,22,19,17,14,22,15,17,16,21,21,21,17,15,17,20,18,22,12,20,17,22,21,23,21,21,11,24,19,17,14,16,17,19,19,20,18,13,15,17,21,22,8,15,13,18,20,17,17,19,26,20,17,14,13,15,14,7,19,19,19,10,23,23,16,17,17,18,21,13,10,16,18,17,15,11,17,21,18,12,16,13,16,15,21,14,21,12,21,20,21,23,16,14,28,14,13,13,19,19,18,15,19,14,15,16,20,16,19,18,19,12,18,18,20,18,16,22,18,14,26,16,20,12,23,17,12,16,19,23,11,17,19,15,17,13,26,17,19,22,20,31,28,21,18,17,17,13,24,12,14,16,15,23,26,16,14,15,20,20,12,17,21,15,18,19,17,11,18,23,18,18,9,18,17,11,21,9,12,10,14,14,22
19,20,21,20,17,23,23,22,17,21,18,14,19,18,17,16,18,22,19,14,22,18,17,20,16,21,12,14,21,10,14,22,14,9,22,17,17,15,22,15,8,24,13,13,16,10,24,11,14,17,26,14,17,22,14,14,19,24,14,15,20,19,15,20,23,20,17,14,14,20,19,17,23,20,13,15,14,14,18,16,18,16,12,19,25,17,18,14,15,24,15,12,17,13,16,20,11,9,14,25,19,12,14,13,22,15,17,16,14,15,18,13,9,10,21,18,11,22,14,17,11,18,8,10,12,15,22,17,25,19,13,13,17,15,22,17,22,22,19,16,13,10,17,16,14,18,13,13,17,15,20,15,14,20,19,15,16,11,20,21,13,22,14,21,18,11,14,15,14,13,23,23,13,23,16,12,21,20,14,19,22,9,13,24,21,15,17,18,12,12,15,23,18,11,11,17,15,9,16,15,14,13,15,24,32,17,24,14,21,18,17,11,15,17,18,14,17,14,15,12,25,16,11,22,19,19,18,19,24,14,20,14,15,9,23,23,12,16,15,25,15,13,21,11,21,20,20,11,17,20,20,22,10,26,14,19
17,15,14,10,12,17,20,15,11,14,21,15,20,13,14,22,16,15,11,15,21,15,18,17,21,18,13,19,12,15,18,13,18,17,20,17,21,17,19,20,16,11,10,13,15,11,15,18,27,24,19,17,20,16,16,18,12,20,18,14,14,17,18,22,17,20,17,19,14,16,21,7,20,27,14,14,14,11,17,12,19,21,17,25,23,16,18,24,13,15,19,18,17,14,19,26,18,18,8,25,18,24,18,18,24,19,22,22,10,24,13,17,22,24,19,18,17,23,18,21,16,16,17,17,15,11,14,15,20,14,11,16,31,19,13,11,18,14,21,12,19,11,14,19,26,13,18,14,22,18,15,14,18,22,8,18,15,16,12,17,16,18,12,13,16,21,18,25,10,11,23,21,17,11,17,17,16,15,20,6,18,18,19,19,24,14,12,17,16,27,19,12,20,15,17,13,21,19,16,14,11,17,15,17,14,20,23,15,21,11,14,17,26,26,20,23,16,15,17,21,19,13,11,22,19,9,19,20,13,16,21,20,10,14,16,18,22,15,16,15,21,20,11,12,16,19,14,20,14,22,18,14,20,18,26,19
17,20,13,9,20,21,19,16,19,11,18,16,11,12,9,22,24,16,21,9,19,16,15,14,17,7,16,13,13,17,25,13,14,18,15,15,22,17,26,19,15,19,18,15,21,21,16,18,16,13,9,15,15,18,18,16,16,20,19,20,14,26,22,18,15,20,14,17,15,20,18,20,26,25,17,14,16,19,27,12,20,11,10,18,14,13,17,16,20,16,16,16,18,16,24,16,21,15,14,16,15,28,22,23,20,21,16,14,17,20,15,20,19,17,19,14,20,23,15,16,13,19,18,17,17,16,11,16,23,14,17,9,15,17,22,13,14,16,16,20,16,11,22,18,15,17,12,18,14,14,22,14,18,19,19,19,21,20,20,20,14,19,20,18,16,24,28,18,15,16,23,13,16,18,22,16,14,17,13,14,22,24,21,22,18,18,12,17,18,12,17,16,15,21,8,22,20,14,17,23,15,21,23,20,18,11,23,11,18,14,17,20,14,17,21,16,16,12,19,13,17,21,17,25,13,16,17,14,10,14,22,20,15,13,14,16,18,17,19,23,13,28,18,22,20,22,22,15,16,17,21,20,17,17,13,9
17,20,22,21,12,26,14,13,17,12,11,19,14,16,15,18,18,14,18,16,20,23,14,22,19,11,19,17,12,13,11,18,25,19,15,14,20,15,21,17,18,22,17,20,19,19,17,10,23,18,12,14,16,16,22,22,19,17,18,13,27,18,31,12,13,14,12,15,18,17,16,14,16,22,13,8,18,18,18,12,16,11,19,14,11,12,18,17,29,17,16,16,19,21,12,17,13,17,18,16,17,19,12,15,11,20,14,16,16,19,19,13,13,17,14,16,19,17,16,17,21,25,12,21,20,21,6,23,21,16,15,11,18,15,24,18,17,16,16,21,21,21,24,15,14,13,13,13,22,20,20,18,20,24,21,17,11,21,16,22,19,8,19,15,23,11,13,28,13,22,19,9,18,13,17,15,23,17,19,16,15,16,19,8,16,19,19,11,12,20,16,16,23,16,15,26,19,17,18,15,23,15,20,19,17,17,22,15,19,20,18,17,20,13,10,14,19,13,16,15,13,22,21,14,19,15,19,11,17,17,16,23,18,12,17,20,16,14,8,9,18,14,16,16,20,12,16,16,19,19,15,15,13,18,23,19
14,19,18,13,14,16,17,14,25,17,24,18,17,18,16,19,14,25,20,16,22,12,18,17,14,11,11,15,14,19,13,15,21,19,13,15,12,18,16,17,15,22,25,13,25,9,24,13,15,16,19,7,18,12,11,22,17,13,21,11,25,23,17,16,13,19,21,14,13,14,21,20,17,14,21,16,18,13,10,15,16,17,19,18,20,13,19,16,15,18,17,30,11,19,20,12,24,10,10,18,16,20,18,22,11,12,19,24,15,26,16,16,22,15,9,14,14,25,13,18,10,21,23,17,18,18,13,17,17,19,15,13,18,12,18,16,20,19,15,22,19,12,23,16,14,21,16,16,10,22,12,18,15,19,16,11,15,12,18,7,7,25,20,14,21,19,11,17,19,17,21,22,19,24,19,8,10,17,18,18,15,14,15,18,10,12,23,19,12,17,19,24,16,24,18,16,13,11,18,17,21,14,17,16,17,14,17,21,15,17,16,28,21,18,16,14,19,18,18,20,17,18,11,16,12,11,13,11,18,12,25,14,12,14,19,11,15,17,19,18,13,18,21,16,21,22,19,15,16,13,19,15,16,14,15,18
14,21,9,28,20,12,24,14,9,12,15,17,15,21,15,17,15,25,16,12,16,13,18,24,12,11,18,13,14,13,9,18,17,16,19,21,11,16,13,13,28,18,18,13,13,15,18,16,13,18,19,13,10,19,20,12,19,20,25,18,16,17,15,16,20,13,17,16,19,17,17,20,21,25,20,20,20,8,9,13,20,13,16,21,17,15,18,13,18,14,17,17,20,23,18,22,21,18,13,14,18,10,18,18,13,17,14,14,13,17,8,22,19,18,24,21,17,18,12,16,14,9,20,19,13,21,12,14,17,15,20,11,15,12,20,13,20,23,17,17,23,13,19,15,16,18,13,23,15,17,18,17,7,19,12,16,21,19,21,22,25,18,13,15,15,17,16,10,19,16,18,14,12,20,19,26,10,18,21,16,21,14,8,17,19,20,16,17,17,15,23,15,13,17,24,20,14,14,16,14,16,11,18,21,16,29,22,12,9,12,17,15,12,16,25,25,13,18,15,13,17,19,17,16,16,13,18,17,20,22,20,15,16,15,20,21,9,16,12,20,23,10,15,20,17,19,12,21,17,24,23,16,16,19,10,20
13,12,13,22,15,20,15,17,15,17,19,15,18,17,17,19,14,12,20,12,19,17,22,18,15,19,12,15,8,13,19,12,15,19,26,23,24,24,19,17,21,12,20,13,23,20,15,12,17,20,15,6,25,19,20,13,17,22,16,13,22,20,16,16,12,15,11,13,16,15,9,17,14,16,13,16,21,25,18,21,29,20,22,19,16,24,14,17,19,9,17,22,13,28,12,18,25,23,15,14,16,21,17,10,21,16,14,21,20,24,16,24,24,17,14,23,20,15,11,14,17,11,19,18,13,14,15,21,18,17,24,26,18,20,15,19,15,19,12,10,19,24,15,16,24,12,18,15,28,14,13,23,19,14,17,17,17,19,21,16,20,9,18,23,21,19,22,18,13,15,11,11,17,19,10,15,13,12,24,10,13,19,13,17,14,15,18,16,19,13,19,9,19,15,10,13,18,15,17,18,21,16,25,18,27,13,11,16,14,18,13,18,20,28,24,21,18,16,17,19,11,22,11,17,12,18,12,16,14,11,14,19,17,18,16,19,17,19,18,18,15,12,21,14,20,25,19,14,29,10,17,12,12,17,24,16
```

### A.2 Supplementary 64-Replicate Exact-Schedule 16-Carrier SMC Summary (448 Runs, 190,234 Verified Hits)

Because the primary tail probabilities are proved as exact closed-form rationals (Section 6.3, zero Monte Carlo, zero Student-t), the 7 matched 64-replicate exact-schedule 16-carrier SMC modes serve strictly as empirical confirmation of uniform-tail transfer (Section 6.3 Table; raw 448-float replicate arrays reside verbatim in direct ancestor `466b7295-d73d-4256-96bd-3e348bacdb01` Appendix A.2 and their exact means/SEs are cross-checked against the exact 16-carrier rational fractions inside `r39-v51-36carrier-exact-tail`: Tier-1 grand mean `2^-74.3211` vs exact `2^-74.3177`, diff `0.0034` bits; Tier-2 grand mean `2^-75.2625` vs exact `2^-75.2588`, diff `0.0037` bits).

### A.3 Concrete Verbatim 39-Step Semi-Free-Start (SFS) Collision Witnesses (Verified by r39-v51-36carrier-exact-tail)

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

### A.4 Concrete Live Standard-IV 2-Block Good Pairs (8 Tier-1 + 8 Tier-2, 16 / 16 Distinct CVs from Window 10000, Verified by r39-v51-op-counter-and-live-pairs)

```text
L00 T1 cvi=900 B0=6709ce80199d56ac4a7b5d61d35059bb8a2efc3513ce8b68207fddff389af39d3be6fb622b743650ce09389e1814fa2acf57344a31660cef2e3b37277f4434b6 CV=809bbc2858645d1e8c29479610d641e5036fb117cde9604163ae6eb3f6b2763b MX=a9617fce7259573f33faada42d1e988744b7104e18351275b317c97046940645ace2cb385a9c0a00cc272dd1f6ec76c0e81e9d82aa6e62c3437687784890b65c
L01 T1 cvi=1184 B0=3491804f8d1a5e0b8becbff2390d16f996fe63cba32ea3e6c9c3b1525cdf19b8a564f3a2a5b82734ef05ff32b9878615042c23b5cb5d7682b4c1095d8d3ed228 CV=e6400400198a91593a0f8d33fdb7a4661af6a957a216ee5b883be838e638e5e5 MX=a95fff9620c26c2dbed2dccb83f42bc88681f19335a27becc1567c6ddbdcbdf0a7d7a7eebaab4daacb9ab36016e876c0e81e9d82aa6e62c3437687784890b65c
L02 T1 cvi=1699 B0=f5ba2557a895303269cc664c27ff5be4cbee31b55185dc07ffb2e3c28b0fa7acac370e13d2c7dab4906b1f789028148a0f7d123f6a91d437d45c34ba02ad5748 CV=1172c6dd24ddba42c4d4d875b4c2c2ce39f2f1e78b3b0fe8936563fead8a31dc MX=a9609ed62cb896d852905a90d5f0553d5e95fd1ae331af5da5d5ed9d133ffc0d9beb39c6ef84c6ffbae65b06b6a8b6e8e81e9d82aa6e62c3437687784890b65c
L03 T1 cvi=1723 B0=d723a2d3c2c1042c05b5fdc96fb330d59898c022559eb68e9e707b3961b670bd2760a13497fd9e15bd18ba8f0cc5d516547d2322f4811968674c7cd7dae7dbef CV=4397f97ed6892b3b62408622aff652f4afa6b369d1989436c54b057adb088266 MX=a961befee876fb999072b62540818c35c36ba7ffcf4f8e1baea46176babc45076341d059efc3c71646d35dd4f6e876c0e81e9d82aa6e62c3437687784890b65c
L04 T1 cvi=3843 B0=bc60522df22a6c7424fa89889172d36e4c685133c23ddf7023c1efa18568ee109ef1d690bddb6b066747774b3633d944e2d74a0f2c0226ecf5df82f7e4e450df CV=584849f770612526fc95235016755030dcdf9b50efd9f809536fbdd836160d5e MX=a95dfff65cf1a9f12cbfa38b6339d5b71654e4422a121bcde2acb6902384b31b0eef3e14fca44d66cbd44717d6e87640e81e9d82aa6e62c3437687784890b65c
L05 T1 cvi=4416 B0=c2998328ded731e6c3403e5b97a920257b22985c259a0ad2d6c101e2b95721fc68ac320f2afe406620c3d3953b8eb01395f7b2a33dc392537464798b53fe65b5 CV=75491e69882b0731bc0e1f679495a8903eea2a143bc20913a8b341587cb99fa4 MX=a95de08e47ab5164d46ea51d2653515ac1958301ac32fbc23991d3ac2095da1950da31376bdcc0bb53e462cb96a8b6c0e81e9d82aa6e62c3437687784890b65c
L06 T1 cvi=4428 B0=b83ea3b835e17a32c84e34534bdf3d32155f1fa5020ee348d07781837ca30f717ef8ce949de518ef6ce09abd69564d8604e23114cd000fe729f782b16722ef82 CV=1b9f91020da06bda5ca04a7ce70391cd60a9ffb9362c8c63c5d9e7125ef53ea7 MX=a9609f7eea8387d5a33e373f67e8fcbfbd00c72b6cfdaa0672327b2a2417f98498b48c19288d21da5280570696a8b640e81e9d82aa6e62c3437687784890b65c
L07 T1 cvi=4632 B0=0e769395dda194b9ff7ea301a8cb6f6368faac9b1063e12b757cfe929db8f0af7320c652de14fcd740bf644d529f302e15a470fd24ec4bb4c40a114cee2cc334 CV=9124e80cdbba92571ac3aea89e4b2cf428e10f990c0e5cbf025ff3258fd7d54c MX=a95e1ebec675d947198d0aadd8a2a8a1acdaebca13980e56967dae2219b808953b1b3c8c9eec0ee841d25ab776e8b6c0e81e9d82aa6e62c3437687784890b65c
L08 T2 cvi=824 B0=ec033011272910340244a4f711d53612a31f9fc1ff27ca5f985427b1b6b2ab69e992c6fad20e34e2e9efd4de79643a6d1fc400b487144162b77a0eb7190fa143 CV=30b6f92618cdc969cdb7fdaf665cdcbd3dded6c51334af2985ee26fb5b5afe90 MX=a95f7f8ef88c570cfe56cb634b64d9d345f37be76e58655db7dab65065b25f568867f4fd6cdaa2b3c0774ea616ac74e8e81e9d82aa6e62c3437687784890b65c
L09 T2 cvi=1168 B0=f97ec7a4f9563f76e860dca7e9d492cd2113974ee3bd28dba4e0d681153fa011a5bcde3e7cf1923ac2ae1e9c41b285705e613e1ec1943c464e7fed3877ddbbf8 CV=ca6f0e9116861d63f56151c57b4829c2640931f7a29b4e457c120bfcd1c43f39 MX=a960bede7adc533798b995fdfabfcea077ce8a4fc4ab217b8e679edd960a79ef84aa56b20a9923581bbcb630f6ec74c0e81e9d82aa6e62c3437687784890b65c
L10 T2 cvi=1864 B0=3bcafcbc74e5b13ab5017a97dd1a7744f851ffa7dc9b9a1ca97771ccb5e52db25b3365c2fcb53f449fe0629ebcb4f5617b0fb155cd35b85901a5234c127d47de CV=1e65d2abe1abd5380b8396af18cfc90fc04b05c9afc42b10beaefeb4d4581da4 MX=a95fff5e269312da2d34d5cff8710c4e7bdf5b6cf6be7aeba8c5e8d78f305d33bd4e4aaa0bd401754ecfe5e896e8746be81e9d82aa6e62c3437687784890b65c
L11 T2 cvi=1940 B0=28987bc4b3739622f750a5b7c6625c88478b3d1e83e82f49eb2ddef866824a2be239119f98f3bbb66bfdf22bb917244e35ad217d402c6bffe1a203fc6fc0eca6 CV=2fe640c94ddb20c1ea0bd8f4097e1ea7802de348a7b5b9a67978a904b917b2d6 MX=a9605f66839b98799348353f7a43827303d31fffe39017c0a13051a407dc9eb095ad5bc07a934a6e4056268976a874c0e81e9d82aa6e62c3437687784890b65c
L12 T2 cvi=2183 B0=5715e09f4b59a005cd94c370f09efd06099ec80a9e79ae4c39bc082c4f1a600cbaa3f88d981a3e93570f02852c34035dcaf17ed81c660e18ccf0e861e922484a CV=758f31a1d7e7e4a335110d1991bf59b6c3168a6979aac589e2f785c98fccf06b MX=a961bf26e4593d296a37d9c1c6eb02a9d735340ab0a4331cb66e67caed8c840c1f1902a37ff222bec5b625f2d6e8766be81e9d82aa6e62c3437687784890b65c
L13 T2 cvi=2803 B0=f08ee0e40b365a2acba85e16303a9a04f603febe92051592c68f547eb3a709d27906f4fa85c8023c2d9e563e2b60a94b006ed0d57b290e0d5eb8c0f32006e6b7 CV=0bf8e1967b814ed933d0c4df8c413143a01b583ec57acb295a638c10b4e84d61 MX=a95dfed6ee7c194532b2764b0e48cc78a81b41b98c799b2d713d40fee7b3a83b3677c3d9efbdcf5227d43153b6a874c0e81e9d82aa6e62c3437687784890b65c
L14 T2 cvi=3963 B0=68eba06401bd852f4946089fe81cce6dccc62af5ab6e494b20e63cf88ede14176cea7d9f8790a41909cf97ecd28fd2a691645dfbf3c98c7158e9642bba540da0 CV=989fc0aeaf3b58fd63b8a4b5293e2c346850296e428313837c208761b09c1609 MX=a95e9fae1598e26f3f547c66231442a64040fbedc11614478b36fb4665de0fdf39f1b12f9bfb461039cba61196a874c0e81e9d82aa6e62c3437687784890b65c
L15 T2 cvi=4104 B0=88d601f9a4f005681a2780e8a1139704bc5f51774fd15cbc65c9e98f6ef8362c83e04cc548b8498196be9f914f376c886c71c406212b246fc2d473546cee4c85 CV=a16c9cb795542b8cc4cd7d1ac23ee881fb6309fec3734f0b96fd58fab70e9adf MX=a961c056da29030da86602c9ee013c4bb93d8ed2087820f7f1f5251a397c13011630b63f3fca096a42dac7cfb6a874c0e81e9d82aa6e62c3437687784890b65c
```
---

### A.5 Yield Audit of This Filing (32,768 Super-Windows, win_id = 100000..132767; Moment Sums)

This filing's own audit; `ef0e26f8`'s 2,048-window audit of the `466b7295` engine is Appendix A.1. Only this bound (`Z_LB = 312.15`) is used for pricing.
- **Windows:** `win_id = 100000..132767` ($n = 32{,}768$, 1,610,612,736 fresh uniform `B_0` CVs), one contiguous id range, every window kept; cap aborts `0 / 32,768`.
- **Engine source:** the Section 4.2 source except lines L142, L143, L144 (the constants `P0B_LIM_T`, `P0B_LIM_H`, `G_WIN_256`). Each is used once: the P0b caps at L838 in offline `phase_P0b_certify`, `G_WIN_256` at L2471 as the bound of the outer window loop; none is read inside a window. Audited file SHA-256 `b943bd576ef6c0425287b89a5746d9528f85fa1c9db7ee0fb3473feb98b9032f`, i.e. `04032871`'s source with `ef0e26f8`'s `G_WIN_256` value.
- **Observation hook:** one line `HOOK_PAIR(TV_TR,TV_M11)` inserted after source line L2075 (instrumented file SHA-256 `9360bee259d263c7a0f07fa4648e0d9c13668f3d228462409be72df7ab967664`); it reports the tier and `M_11` of each counted pair to the harness (which classifies `NEW6a`/`NEW6b` by `d11 = s0(M11 + 0x0601dcd4) - s0(M11)`); it writes no engine state. Harness SHA-256 `dd7238497c365defd111db642c0aed5f15a964860b072bd48b9378652d297463`.
- **Build:** gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0, `-O2 -mavx2 -fno-builtin`, hosted, WSL Ubuntu (the counts are C-level results, not the gcc-13 object facts of Appendix G).
- **Driver:** `startup_init_advice_and_lanes`, `phase_P0a_find_core`, `phase_P1_P2_build_k4` once per worker (the first seeded `0xC0FFEE`), then `run_r39_v51_online_window` per `win_id`.
- **RNG:** `independent_uniform_random256` sets limbs `w0..w3` to four successive xoshiro256** outputs; at the start of every window the state `s[0..3]` is set to four successive SplitMix64 outputs from seed `0x7239a00000000000 XOR win_id`.
- **Hook consistency:** windows where the hook tallies disagree with the engine counters (`H_T1 != CNT_G1`, `H_T2a + H_T2b != CNT_G2`, or an unclassified Tier-2 pair): `0`.
- **Run log:** SHA-256 `71540bfa8d65ba69ab85fc70cf7159f4a53778e1e00c304f0a2c1c28bd218eaf` over the per-window lines `win rc CNT_G1 CNT_G2 H_T1 H_T2a H_T2b H_T2x` (8 fields) sorted by `win_id`. The log is not in this package (evidence size limit): the sandbox program checks only the arithmetic from the nine sums below. The raw per-window log and the harness source are retained by the submitter, committed to by the SHA-256 values in this appendix and the evidence root in the submission note, available to reviewers on request.
- **Note:** The uninstrumented source gives identical per-window rc, CNT_G1 and CNT_G2 on win_id 100000..100015, and a re-run of those windows reproduces the log.
- **Note:** Size (32,768 windows), window range, statistic and bound were fixed in writing before the run; two pilot windows (win_id 0 and 1) were seen beforehand and are not included; no window was dropped.
- **Statistic:** `Z_w = 2 CNT_G1 + (34817/32768) CNT_G2a + CNT_G2b` in `[0, 622.0068359375]` (Section 6.2).
- **First and second moment sums over the windows (exact integers):**

|Sum|Value|Sum|Value|Sum|Value|
|-|-:|-|-:|-|-:|
|`S(G1)`|3,099,242|`S(G2a)`|3,292,839|`S(G2b)`|552,513|
|`S(G1^2)`|296,260,914|`S(G2a^2)`|334,168,381|`S(G2b^2)`|9,867,391|
|`S(G1*G2a)`|311,431,293|`S(G1*G2b)`|52,261,673|`S(G2a*G2b)`|55,524,941|

- **Tier means / sample sds:** `G1` 94.581360 / 9.774194, `G2a` 100.489471 / 9.993941, `G2b` 16.861359 / 4.101704; maxima `G1` 138 <= 192, `G2a` 147, `G2b` 37, `G2a + G2b` 168 <= 224, `Z_w` 401.2531 <= 622.006836.
- **Maurer–Pontil computation (1-way alpha = 0.01, ln(2/alpha) = ln 200):** with `w = 34817/32768`, `S(Z) = 2S(G1) + wS(G2a) + S(G2b) = 335863445159/32768` and `S(Z^2) = 4S(G1^2) + w^2 S(G2a^2) + S(G2b^2) + 4wS(G1 G2a) + 4S(G1 G2b) + 2wS(G2a G2b) = 3460497116844183869/1073741824`; hence `Z_bar = S(Z)/n = 312.797208`, `s_Z^2 = (S(Z^2) - n Z_bar^2)/(n-1) = 511.165516` (`s_Z = 22.608970`), deviation term `sqrt(2 s_Z^2 ln200 / n) = 0.406574`, range term `7 U_Z ln200 / (3(n-1)) = 0.234678`, and **MP-LCB = 312.797208 - 0.406574 - 0.234678 = 312.155956 > 312.15 = Z_LB**. `r39-v51-op-counter-and-live-pairs` re-derives the inequality from these nine sums in exact rational arithmetic (with the rational upper bound `ln 200 < 52983174/10^7`).
- **Per-shard means of $Z_w$** (16 consecutive shards of 2,048 windows in `win_id` order): 313.2430, 313.3881, 312.5086, 312.9124, 312.3042, 312.5974, 312.5520, 313.0466, 312.0699, 312.6645, 312.8022, 312.8109, 313.4935, 312.3478, 313.3747, 312.6395.

## Appendix G. Defensive Accounting Audit (G.ADV, G.ADV.1, G.BR, G.3, G.DET)

### G.ADV Startup Advice Inventory (176 B <= 512 B) & Fixed-Global Zero-Addressed-Memory Verification

All 176 B (44 u32 words; 192 B-aligned ADV_MEM[6] <= 512 B, nonuniform_advice_log2_bytes = 9, 336 B spare below 512 B; SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f) of fixed-target SHA-256 Table-10 + L2 seed advice are initialized verbatim in ADV_MEM[6] (.data, 192 B):
- TAB10_RO[0..35] (144 B): public **Mendel–Nad–Schläffer (ASIACRYPT 2013, LNCS 8270, pp. 262–278, Table 10 & §4.3)** Steps 8..18 differential characteristic (dA, xA, dE, xE, dS0, dS1, T9/dS1_(15, 16)).
- L2 Seed (32 B): E8_L2 = 0x899478a0, E9_L2 = 0xb227eff1 (8 B), L2_E_BASE[4] (16 B, 9 free bits searched over ei = 0..511), L2_A_BASE[2] (8 B, 4 free bits searched over ai = 0..15), satisfying all local MNS13 Steps 8..14 equations verified live in phase_P0a_find_core.
- A4..A7, E10..E11, W12..W15, G16, G17, W9, W10 are **constructed live** and W11's 13 free bits are searched live around the disclosed 8 B hint constants (0x16a83440, 0xe044c2ab, exhaustively verified 8,192 / 8,192 live in r39-v51-gate-ledger-and-ram: every single one of the 2^{13} = 8,192 words in 0x16a83440 | sub(0xe044c2ab) satisfies f11_tier(w) > 0 with 0 false positives!) by phase_P0a_find_core; HI19_0_R, HI19_1_R, F0_0_R, F0_1_R, F0_2_R, and all 12 fixed-global K4_Q_11 blocks are constructed dynamically by phase_P1_P2_build_k4. Even adding 8 B W11 hints + 64 B public Table-10/DELTA16 immediates totals 248 B <= 512 B.
- **Exhibited Freestanding Integer-Only Advice & Filter-Synthesis Discovery Program (p0_discover_advice_bounded.c, Priced in Published Capped Categories):** Per pareto/GATE_LEDGER.md, p0_discover_advice_bounded.c executes ALL offline parameter/circuit search and advice discovery under ONE global cap CAP_DISC_STEPS = 2^{42} inside static DISC_MEM <= 1 MiB (ab = 15, zero libc/FP, nm -u EMPTY, zero LIFO stacks):
  1. **Stage D4 (disc_s15_filter_bounded, Filter & ru4 Parameter/Circuit Search):** Exhaustively sweeps all 3 MAJ pivots x 1,981 C(11, k) subsets (k = 4..11) over 2,048 deterministic Y blocks (S15_NB = 32 x 64 lanes) + greedy Paar CSE, refines across 1,200 Paar seeds (`sd = 1..1,200`), runs zero-hint 15,000-iteration LNS on every Paar basin `<= pbx + 2`, and runs 64-seed Paar CSE for scalar ru4_scalar_11chk_v51. Live compiled C run completes unconditionally (ok = 1) in **66,790,680,048 steps (2^{35.96}, 65.8x below 2^{42})**, outputting exact **piv = 0, msk = 0x57d (k = 8), XOR = 1,692, AND = 487, OR = 255, TOT = 2,434** and **ru4 P1 = 299** (TOT = 355 <= 442).
  2. **Stages D3, D1 & D2 (W11 Cube + Table-10 + 8-Word L2 Seed -> 44/44 ADV_MEM[6]):** Zero-hint Weyl Stage D3 finds (0x02883440, 0xf574caab, pop=19) in 11,249 steps -> algebraic wsub == 0xe044c2ab, wbase == 0x16a83440; full ternary {0,+1,-1} depth-indexed (<= 33) cursors reach even TAB10[0]=0x087a0ee0, 12/12 TAB10, 11/11 MNS13 §4.3 identities, 7/7 d_next_md, 9/9 d_can_s, 12/12 RREFs, F9_TGT=0x03010000 at ft=45; disc_l2_seed_bounded clears the 13 Phase-0a OR-sweep bits (r39_v51_freestanding.c L644–645) into out_l2[0..7] and packs all 44/44 words into out_adv[6][4] matching ADV_MEM[6] SHA-256 bit-for-bit (adv_disc_44_w11_ok = 1 in sandbox).
  3. **Build, RAM & Per-Step Op Ceiling:** gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -c -> **nm -u EMPTY**, .o = 988,410 B (text=31,833, rodata=200, data=0, bss=952,768, comment=41, note.gnu.property=32, eh_frame=3,536) + exact objdump -dr worst-case call-chain stack 2,640 B = **991,050 B << 1 MiB** (57,526 B margin; DISC_MEM = 952,768 B <= 32,768 * 32, ab = 15). Every single step across D4+D3+D1+D2 executes <= 350 non-mem ops (charged 1,024 at 50,099, >= 2.9x margin) and <= 96 ab=15 8/16/32/64-bit mem ops (charged 256 at store[64, ab=15] = 100,821,131, >= 2.6x margin), +1 termination check step:
     preproc_advice_disc_nonmem = (2^{42}+1)*1,024 = 4,503,599,627,371,520 at 50,099 = 225,625,837,731,685,780,480 gates; preproc_advice_disc_mem = (2^{42}+1)*256 = 1,125,899,906,842,880 at 100,821,131 = 113,514,502,000,693,800,897,280 gates; combined = **113,740,127,838,425,486,677,760 gates (2^{76.59})**, plus `(2^{42}+1)*1,024*288 = 1,297,036,692,682,997,760` gates in `preproc_wasm_ctrl_call_ret` (G.BR) for all discovery helper calls, returns, and narrow PC muxes. **Address-domain map (ab = 15):** all accesses hit DISC_MEM (.bss, 952,768 B), .rodata (200 B) or the call-chain stack (2,640 B); no heap, `nm -u` EMPTY, .data = 0. Flat layout: DISC_MEM [0, 952,768), .rodata [952,768, 952,968), stack [952,968, 955,608); word_idx(a) = floor(a / 32) <= 29,862 < 2^15 = 32,768.

```c
/* ============================================================================
* p0_discover_advice_bounded.c -- Exhibited Freestanding Advice & Filter Discovery (D4+D3+D1+D2)
*  - Stage D4: Exhaustive k=4..11 subset x 3 MAJ-pivot + Paar+LNS synthesis of 2,434g s15_filter_256
*    (piv=0, msk=0x57d, XOR=1692, AND=487, OR=255) and ru4_scalar_11chk_v51 (P1=299g).
*  - Stages D3+D1+D2: Zero-hint W11 cube & ALL 44/44 words (176 B) of ADV_MEM[6] from D_DELTA16[8..12].
*  - Single global cap CAP_DISC_STEPS = 2^42; static DISC_MEM (<= 1 MiB, ab=15); nm -u EMPTY.
*  - ZERO LIFO stacks (depth-indexed cursors <= 33); full ternary {0,+1,-1} signed-bit expansion.
*  - Build: gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns \
*               -fstack-usage -Wall -Wextra -Werror -c p0_discover_advice_bounded.c
* ============================================================================ */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
#define CAP_DISC_STEPS (1ULL << 42)
#define F(i,n) for(u32 i=0u;i<(n);i++)
#define B(x,k) (((x)>>(k))&1u)
#define CHG(s,c) do{if(!d_chg((s),(c)))return 0;}while(0)
#define CHGU(s,c) do{if(!d_chg((s),(c)))return 0u;}while(0)
#define CK(s) if(*(s)>=CAP_DISC_STEPS)return 0
#define FE(f,id) F(_w,LF_W)for(u64 _v=(f).w[_w];_v;_v&=(_v-1ULL)){u32 id=(_w<<6u)+d_ctz64(_v);
#define LF_W 10u
#define S15_MAXA 600u
#define S15_MAXR 1408u
#define S15_HT 65536u
#define S15_HM (S15_HT-1u)
#define S15_NB 32u
static const u32 D_K39[18]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u, 0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu, 0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u};
/* Published MNS13 ASIACRYPT 2013 Table-10 sparse message differential (5 nonzero words W8..W12) */
static const u32 D_DELTA16[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u}; static inline int d_chg(u64 *s,u64 c){if(*s+c>CAP_DISC_STEPS){*s=CAP_DISC_STEPS;return 0;}*s+=c;return 1;}
static inline u32 d_rr(u32 x,u32 n){return (x>>n)|(x<<(32u-n));} static inline u32 d_S0(u32 x){return d_rr(x,2u)^d_rr(x,13u)^d_rr(x,22u);} static inline u32 d_S1(u32 x){return d_rr(x,6u)^d_rr(x,11u)^d_rr(x,25u);}
static inline u32 d_s0(u32 x){return d_rr(x,7u)^d_rr(x,18u)^(x>>3u);} static inline u32 d_s1(u32 x){return d_rr(x,17u)^d_rr(x,19u)^(x>>10u);} static inline u32 d_S(u32 x,int q){return q?d_S1(x):d_S0(x);}
static inline u32 d_ch(u32 x,u32 y,u32 z){return (x&y)^((~x)&z);} static inline u32 d_maj(u32 x,u32 y,u32 z){return (x&y)^(x&z)^(y&z);} static inline u32 d_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_ch(x+dx,y+dy,z+dz)-d_ch(x,y,z);}
static inline u32 d_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_maj(x+dx,y+dy,z+dz)-d_maj(x,y,z);} static inline u32 d_pa(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev-(ap-d_S0(a1)-d_maj(a1,a2,a3));}
static inline u32 d_par(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;return (0x6996u>>(x&15u))&1u;} static inline u32 d_msb(u32 x){u32 r=0u;if(x>>16u){x>>=16u;r+=16u;}if(x>>8u){x>>=8u;r+=8u;}if(x>>4u){x>>=4u;r+=4u;}if(x>>2u){x>>=2u;r+=2u;}return r+(x>>1u);}
static inline u32 d_ctz(u32 x){return d_msb(x&(0u-x));} static inline u32 d_pop(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=x>>8u;return (x+(x>>16u))&0x3fu;}
static inline u32 d_pop64(u64 x){return d_pop((u32)x)+d_pop((u32)(x>>32u));} static inline u32 d_ctz64(u64 x){u64 l=x&(0ULL-x);return (l>>32u)?(32u+d_msb((u32)(l>>32u))):d_msb((u32)l);}
static inline u64 d_sm64(u64 *st){u64 z=(*st+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}
static inline int d_chk(u32 x,u32 dx,u32 xx,u32 ds,int q){u32 p=x+dx;return (x^p)==xx&&(d_S(p,q)-d_S(x,q))==ds;} static inline u32 d_sm(u32 x,u32 sm){u32 v=0u,k=0u;F(b,32u)if(B(x,b)){v=B(sm,k)?(v-(1u<<b)):(v+(1u<<b));k++;}return v;}
static inline int d_f11(u32 w,u32 dw){ u32 d=d_s0(w+dw)-d_s0(w);if(d==0x2000be60u||d==0xe000be60u)return 1;return (d==0x2000bde0u||d==0xe000bde0u||d==0x20013e60u||d==0xe0013e60u||d==0x20013de0u||d==0xe0013de0u)?2:0;}
/* Fixed depth-indexed iterative cursors (ZERO LIFO stack; depth strictly in 0..32) */
typedef struct{u8 ch[32],br[33],wt[33],act[32];u32 pos[33],neg[33];int st;}exp_cur_t; typedef struct{u8 pos[16],trit[16],k;int st;}mdiff_cur_t; typedef struct{u32 val[33];u8 ch[32],br[33];int st;}chz_cur_t;
typedef struct{u32 a10[33],a11[33];u8 ch[32],b14[33],b13[33],b12[33];int st;}a1011_cur_t; typedef struct{exp_cur_t ec;u32 x,si;int hx;}wsig_cur_t; typedef struct{u64 w[LF_W];u8 c;}lf_t; typedef struct{u32 bm[32],bk,bu;lf_t br[32],bv[30],ck[12];u8 nc;}sym_t;
enum{LNS_W=8u,LNS_MAXN=2560u,LNS_VHT=8192u,LNS_PHT=1024u,LNS_MAXM=320u};typedef struct{u16 a[LNS_MAXN],b[LNS_MAXN],ord[LNS_MAXN],lmap[640];u8 al[LNS_MAXN],ist[LNS_MAXN];u64 vc[LNS_MAXN][LNS_W];u16 topo[LNS_MAXN],stk[LNS_MAXN],c_hd[LNS_MAXN],c_to[LNS_MAXN*2u],c_nx[LNS_MAXN*2u];u16 rep[LNS_MAXM][64],loc_id[960],loc_a[960],loc_b[960],S_arr[LNS_MAXM],bkt_h[513],bkt_s[513],bkt_n[LNS_MAXN],vht[LNS_VHT],pht[LNS_PHT],popc[LNS_MAXN],gid[LNS_MAXN];u8 inR[LNS_MAXN],inD[LNS_MAXN],ind[LNS_MAXN],rln[LNS_MAXM],pdone[LNS_MAXM];}s15_lns_t;
typedef struct{lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[2][32];sym_t sb,st;u64 evw[640];u16 hc[S15_HT],ho[16384],ties[4096];u32 hk[S15_HT],brow[32],eqm[13];u8 act[S15_MAXA],eqc[13];union{struct{u64 cv[352][S15_NB];u16 rdat[S15_MAXR][32];u8 rlen[S15_MAXR];};s15_lns_t lns;};u32 na,bv,mm,out_s15_piv,out_s15_msk,out_s15_xor,out_s15_and,out_s15_or,out_ru4_p1,out_ru4_tot;u16 p_nx[1208];}s15_t;
/* All addressed memory resides in static DISC_MEM (< 960 KiB << 1 MiB = 2^15 u256 words, ab=15). */
typedef struct{ s15_t s15; u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];u32 rpm[32],req_m[64],rows[32],vecs[20],e8_pm[32],a_pm[3][32],e_pm[3][32];
u8  rpr[32],rph[32],req_r[64],e8_pr[32],e8_ph[32],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32]; u32 e10_l[16],e9_l[256],e13_l[16],e11_l[64],e12_l[64],a13_l[64],a9_l[8192],e17_l[256];u32 hi_v[64],hi_c[64],ws[3][64],as[3][64],es[3][64],A[18],E[18];
u32 out_tab10[36],out_l2[8],out_w11_base,out_w11_mask,out_w11_sub;u64 out_adv[6][4];}disc_mem_t;static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");
static int d_can_s(u32 d,u32 mask,u64 *sp){ CHG(sp,1ULL);u8 brs=1u;F(b,32u){ u32 db=B(d,b),mb=B(mask,b);u8 nb=0u;F(br,2u)if(B(brs,br)){ if(!mb){if(br==db)nb|=(u8)(1u<<br);}
else for(int v=-1;v<=1;v++){int df=v-(int)br;if((u32)(df&1)==db)nb|=(u8)(1u<<(df<0));}}
brs=nb;if(!brs)return 0;} return 1;}
static int d_next_exp(u32 d,u32 mw,exp_cur_t *c,u32 *xo,u64 *sp){ int b; if(!c->st){c->st=1;c->br[0]=c->wt[0]=0u;c->pos[0]=c->neg[0]=0u;b=0;F(i,32u)c->ch[i]=c->act[i]=0u;}
else{b=31;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b<0)return 0;c->ch[b]++;}
while(b>=0){
CHG(sp,1ULL);if(b==32){*xo=c->pos[32]|c->neg[32];return 1;} u32 u=(u32)b,db=B(d,u),br=c->br[b];if((db^br)==0u){
c->act[b]=0u;c->br[b+1]=(u8)br;c->wt[b+1]=c->wt[b];c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b];if(b+1<32)c->ch[b+1]=0u;b++;}else if(c->wt[b]<mw&&c->ch[b]<=1u){
c->act[b]=1u;c->wt[b+1]=(u8)(c->wt[b]+1u);if(c->ch[b]==0u){c->br[b+1]=0u;c->pos[b+1]=c->pos[b]|(1u<<u);c->neg[b+1]=c->neg[b];}
else{c->br[b+1]=1u;c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b]|(1u<<u);}
if(b+1<32)c->ch[b+1]=0u;
b++;}else{b--;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b>=0)c->ch[b]++;}} return 0;}
static int d_next_md(u32 mask,mdiff_cur_t *c,u32 *vo,u64 *sp){ CHG(sp,1ULL);if(!c->st){c->st=1;c->k=0u;F(b,32u)if(B(mask,b)&&c->k<16u){c->pos[c->k]=(u8)b;c->trit[c->k++]=0u;}}
else{u32 i=0u;while(i<c->k&&c->trit[i]==2u){c->trit[i]=0u;i++;}if(i==c->k)return 0;c->trit[i]++;}
u32 v=0u;F(i,c->k){if(c->trit[i]==1u)v+=(1u<<c->pos[i]);else if(c->trit[i]==2u)v-=(1u<<c->pos[i]);}
*vo=v; return 1;}
static int d_rref(disc_mem_t *m,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],u64 *sp){ CHG(sp,64ULL);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;F(b,31u)if(B(dx,b)!=B(c,b)){m->req_m[n]=(1u<<b);m->req_r[n++]=(u8)B(c,b+1u);} F(b,32u)m->rows[b]=0u;
F(j,32u){u32 v=d_S(1u<<j,q);F(b,32u)if(B(v,b))m->rows[b]|=(1u<<j);}
F(b,31u)if(B(dl,b)!=B(cy,b)){m->req_m[n]=m->rows[b];m->req_r[n++]=(u8)B(cy,b+1u);}
F(b,32u){pm[b]=0u;pr[b]=ph[b]=0u;}
F(i,n){
u32 mv=m->req_m[i];u8 rv=m->req_r[i];while(mv){u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}} if(!mv&&rv)return 0;} return 1;}
static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[20],u64 *sp){ CHGU(sp,32ULL);F(hi,32u)if(ph[hi])F(h2,32u)if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];} u32 base=0u,nf=0u;F(hi,32u)if(ph[hi]&&pr[hi])base|=(1u<<hi);
F(fb,32u)if(!ph[fb]){u32 v=(1u<<fb);F(hi,32u)if(ph[hi]&&B(pm[hi],fb))v|=(1u<<hi);if(nf<20u)vecs[nf++]=v;}
*bo=base; return nf;}
static u32 d_enum(disc_mem_t *m,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,u64 *sp){ if(!d_rref(m,dx,xx,q,dl,m->rpm,m->rpr,m->rph,sp))return 0u; u32 base=0u,nf=d_basis(m->rpm,m->rpr,m->rph,&base,m->vecs,sp),cnt=1u;out[0]=base;
F(k,nf){if(cnt*2u>mx)return 0u;F(i,cnt){CHGU(sp,1ULL);out[cnt+i]=out[i]^m->vecs[k];}cnt<<=1;}
u32 n=0u;F(i,cnt){CHGU(sp,1ULL);if(d_chk(out[i],dx,xx,dl,q))out[n++]=out[i];} return n;} static int d_next_sig(disc_mem_t *m,u32 d,u32 x,int q,u32 *io,u32 *do_,u64 *sp){ CHG(sp,1ULL);u32 xs=d_S(x,q),k=d_pop(xs);if(k>19u)return 0;u32 lim=1u<<k;
while(*io<lim){CHG(sp,1ULL);u32 ds=d_sm(xs,(*io)++);if(d_rref(m,d,x,q,ds,m->rpm,m->rpr,m->rph,sp)){*do_=ds;return 1;}}
return 0;} static int d_next_wsig(disc_mem_t *m,u32 d,u32 mw,int q,wsig_cur_t *w,u32 *xo,u32 *dso,u64 *sp){ for(;;){ if(w->hx&&d_next_sig(m,d,w->x,q,&w->si,dso,sp)){*xo=w->x;return 1;} if(!d_next_exp(d,mw,&w->ec,&w->x,sp)){w->hx=0;return 0;}
w->hx=1;w->si=0u;}}
static u32 d_ch_x(disc_mem_t *m,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,u64 *sp){ if(!d_rref(m,dx,xx,1,dl,m->rpm,m->rpr,m->rph,sp))return 0u;
u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u)ch[i]=0u;val[0]=0u;br[0]=0u;int b=0;while(b>=0&&n<mx){
CHGU(sp,1ULL);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt)out[n++]=val[32];b--;continue;} if(ch[b]>=2u){ch[b]=0u;b--;continue;} u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);if(m->rph[b]&&d_par(nv&m->rpm[b])!=m->rpr[b])continue;
int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u))continue;val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32)ch[b+1]=0u;b++;} return n;}
static int d_next_ch_z(const disc_mem_t *m,u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t *c,u32 *zo,u64 *sp){ u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u)c->ch[i]=0u;b=0;}else b=31;while(b>=0){
CHG(sp,1ULL);if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;} if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}
u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(m->e8_ph[b]&&d_par(nv&m->e8_pm[b])!=m->e8_pr[b])continue; int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u))continue;
c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);if(b+1<32)c->ch[b+1]=0u;b++;} return 0;} static int d_next_a1011(const disc_mem_t *m,u32 a13,u32 a12,u32 a9,u32 M12,a1011_cur_t *c,u32 *a10o,u32 *a11o,u64 *sp){
u32 a13p=a13+m->dA[13],a9p=a9+m->dA[9];int b;if(!c->st){c->st=1;c->a10[0]=c->a11[0]=0u;c->b14[0]=c->b13[0]=c->b12[0]=0u;F(i,32u)c->ch[i]=0u;b=0;}else b=31;while(b>=0){
CHG(sp,1ULL);if(b==32){*a10o=c->a10[32];*a11o=c->a11[32];return 1;} if(c->ch[b]>=4u){c->ch[b]=0u;b--;continue;} u32 u=(u32)b,ab=c->ch[b]++,b10=ab&1u,b11=ab>>1u,b12=B(a12,u),b12p=b12^B(m->xA[12],u),bm=B(M12,u);if(((b12&b11)^(b12&b10)^(b11&b10))!=bm)continue;
int df13=(int)((b12p&b11)^(b12p&b10)^(b11&b10))-(int)bm-(int)c->b13[b];if((u32)(df13&1)!=B(m->dMaj[13],u))continue;u32 b13=B(a13,u),b13p=B(a13p,u),b9=B(a9,u),b9p=B(a9p,u);
int df14=(int)((b13p&b12p)^(b13p&b11)^(b12p&b11))-(int)((b13&b12)^(b13&b11)^(b12&b11))-(int)c->b14[b];if((u32)(df14&1)!=B(m->dMaj[14],u))continue;
int df12=(int)((b11&b10)^(b11&b9p)^(b10&b9p))-(int)((b11&b10)^(b11&b9)^(b10&b9))-(int)c->b12[b];if((u32)(df12&1)!=B(m->dMaj[12],u))continue;
c->a10[b+1]=c->a10[b]|(b10<<u);c->a11[b+1]=c->a11[b]|(b11<<u);c->b14[b+1]=(u8)(df14<0);c->b13[b+1]=(u8)(df13<0);c->b12[b+1]=(u8)(df12<0);if(b+1<32)c->ch[b+1]=0u;b++;} return 0;} static u32 d_derive_r2(const u32 *t,u32 e8,u32 e9){
u32 x9=t[17],e9p=e9+t[11],dc=t[12]-D_DELTA16[10]-t[29],rv=0u,br=0u;F(b,32u){ if(B(x9,b)){ u32 c0=B(e9,b),c1=B(e9p,b),e8b=B(e8,b),tb=B(dc,b);F(q,2u){int df=(int)(c1?e8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q)rv|=(1u<<b);br=(df<0);break;}}
}else br=(-(int)br<0);} return rv;} static u32 d_step_w(disc_mem_t *m,u32 r,u64 *sp){ CHGU(sp,1ULL);u32 A1=m->A[r-1u],A2=m->A[r-2u],A3=m->A[r-3u],E1=m->E[r-1u],E2=m->E[r-2u],E3=m->E[r-3u];
u32 t1=m->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r],ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=m->A[r-4u]+t1; if(d_dch(E1,m->dE[r-1u],E2,m->dE[r-2u],E3,m->dE[r-3u])!=m->dCh[r]||d_dmaj(A1,m->dA[r-1u],A2,m->dA[r-2u],A3,m->dA[r-3u])!=m->dMaj[r])return 0u;
u32 Ap1=A1+m->dA[r-1u],Ap2=A2+m->dA[r-2u],Ep1=E1+m->dE[r-1u],Ep2=E2+m->dE[r-2u],idx=r-14u,nsol=0u,wl[33]; u8 ch[32],ca[33],ce[33],cc[33],cm[33];F(i,32u)ch[i]=0u;wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;while(b>=0&&nsol<64u){ CHGU(sp,1ULL);if(b==32){
u32 wv=wl[32],ar=ba+wv,er=be+wv;if(d_chk(ar,m->dA[r],m->xA[r],m->dS0[r],0)&&d_chk(er,m->dE[r],m->xE[r],m->dS1[r],1)&&
(r!=16u||(d_s1(wv+0xf7801000u)-d_s1(wv))==(0u-0x0601dcd4u))){m->ws[idx][nsol]=wv;m->as[idx][nsol]=ar;m->es[idx][nsol]=er;nsol++;} b--;continue;} if(ch[b]>=2u){ch[b]=0u;b--;continue;}
u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);if(m->a_ph[idx][b]&&d_par((ba+nw)&m->a_pm[idx][b])!=m->a_pr[idx][b])continue; if(m->e_ph[idx][b]&&d_par((be+nw)&m->e_pm[idx][b])!=m->e_pr[idx][b])continue;
u32 eb=se&1u,ab=sa&1u,ep=eb^B(m->xE[r],u),ap=ab^B(m->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(m->dCh[r+1u],u))continue;
int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((u32)(dfm&1)!=B(m->dMaj[r+1u],u))continue; wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32)ch[b+1]=0u;b++;} return nsol;}
static int d_s14_17(disc_mem_t *m,u32 n17,u64 *sp){ u32 n14=d_step_w(m,14u,sp);F(i4,n14){ m->A[14]=m->as[0][i4];m->E[14]=m->es[0][i4];u32 n15=d_step_w(m,15u,sp);F(i5,n15){ m->A[15]=m->as[1][i5];m->E[15]=m->es[1][i5];u32 n16=d_step_w(m,16u,sp);F(i6,n16){
m->A[16]=m->as[2][i6];m->E[16]=m->es[2][i6];u32 t1=m->E[13]+d_S1(m->E[16])+d_ch(m->E[16],m->E[15],m->E[14])+D_K39[17]; u32 ba=t1+d_S0(m->A[16])+d_maj(m->A[16],m->A[15],m->A[14]),be=m->A[13]+t1;F(i7,n17){
CHG(sp,1ULL);u32 e17=m->e17_l[i7],w17=e17-be,a17=ba+w17;if((d_s1(w17+0xc0000000u)-d_s1(w17))!=(0u-0xffefe800u))continue; if(d_dch(e17,m->dE[17],m->E[16],m->dE[16],m->E[15],m->dE[15])==m->dCh[18]&&
d_dmaj(a17,0u,m->A[16],m->dA[16],m->A[15],m->dA[15])==m->dMaj[18])return 1;}}}} return 0;} static u32 d_hi19(disc_mem_t *m,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,u32 rm,u32 rv,u32 wb,u32 wm,u64 *sp){
u32 e7b=a7-d_S0(a6)-d_maj(a6,a5,a4),c6b=a6-d_S0(a5),s19=d_S1(e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],nhi=0u,sub=0u;do{ CHGU(sp,1ULL);u32 w11=wb|sub,e7=cw-w11;if((e7&rm)==rv&&d_f11(w11,D_DELTA16[11])>0){
u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3),h=((e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10])>>11u)&0x7ffffu,k=0u;while(k<nhi&&m->hi_v[k]!=h)k++; if(k==nhi&&nhi<64u){m->hi_v[nhi]=h;m->hi_c[nhi++]=0u;} if(k<nhi)m->hi_c[k]++;}
sub=(sub-wm)&wm;}while(sub);CHGU(sp,16ULL);u32 p=0u;F(i,nhi)if(B(m->hi_v[i],3u)&&m->hi_c[i]==1024u)F(j,nhi)if(m->hi_v[j]==(m->hi_v[i]^8u)&&m->hi_c[j]==1024u){p++;break;} return p;}
/* Stage D3: Zero-hint Weyl-scan + algebraic W11 cube derivation (exhaustive 8,192/8,192 check). */
int disc_w11_hint_bounded(u32 dw,u32 *bo,u32 *mo,u32 *so,u64 *sp){
for(u32 i=1u;i<(1u<<23);i++){
CHG(sp,1ULL);u32 w0=i*0x9e3779b9u;if(!d_f11(w0,dw))continue;CHG(sp,8ULL);u32 d0=d_s0(w0+dw)-d_s0(w0),dx=(w0+dw)^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=d_s0(dx),sf=0u,fm=0u; F(b,32u)if(B(sx,b)){ u32 a=B(d_s0(w0),b)?(d0+(2u<<b)):(d0-(2u<<b));
if(a!=0x2000be60u&&a!=0xe000be60u&&a!=0x2000bde0u&&a!=0xe000bde0u&&a!=0x20013e60u&&a!=0xe0013e60u&&a!=0x20013de0u&&a!=0xe0013de0u)sf|=(1u<<b);}
F(b,32u)if(!B(wf,b)&&!(d_s0(1u<<b)&sf))fm|=(1u<<b);
if(d_pop(fm)>=13u){
u32 sfm=fm,base=w0&~fm,sub=0u,ok=1u;while(d_pop(sfm)>13u)sfm&=(sfm-1u);do{CHG(sp,1ULL);if(!d_f11(base|sub,dw)){ok=0u;break;}sub=(sub-sfm)&sfm;}while(sub); if(ok){*bo=base;*mo=fm;*so=sfm;return 1;}}} return 0;}
/* Stage D2: Complete zero-hardcoded-L2 solver writing ALL 8 words out_l2[0..7] = adv[36..43]
* and packing ALL 44 u32 words (176 B active + 16 B zero pad) into out_adv[6][4]. */
int disc_l2_seed_bounded(disc_mem_t *m,u64 *sp){
F(i,19u)m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=m->dCh[i]=m->dMaj[i]=0u;
u32 *t=m->out_tab10;m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=0x40000000u;m->dA[9]=t[0];m->xA[9]=t[6];m->dA[12]=m->xA[12]=t[1];m->dA[18]=0xc0000000u; F(k,4u){m->dA[13u+k]=t[2u+k];m->xA[13u+k]=t[7u+k];}
m->dE[15]=0xf0000000u;m->xE[15]=0x10000000u;m->dE[16]=m->xE[16]=0x100u;F(k,5u){m->dE[9u+k]=t[11u+k];m->xE[9u+k]=t[17u+k];} m->dE[17]=t[16];m->xE[17]=t[22];m->dS0[8]=m->dA[9]-m->dE[9];m->dS0[9]=t[23];F(k,5u){m->dS0[12u+k]=t[24u+k];m->dS1[9u+k]=t[29u+k];}
m->dS1[8]=m->dE[9]-D_DELTA16[9];m->dS1[15]=d_sm(d_S1(0x10000000u),(t[35]>>4u)&7u);m->dS1[16]=d_sm(d_S1(0x100u),t[35]&7u);m->dS1[17]=t[34];for(u32 r=9u;r<19u;r++){
u32 dWr=(r<16u)?D_DELTA16[r]:((r==16u)?0xf7801000u:((r==17u)?0xc0000000u:0u)),dT1=m->dE[r]-m->dA[r-4u]; m->dMaj[r]=m->dA[r]-dT1-m->dS0[r-1u];if(r>=11u)m->dCh[r]=dT1-m->dE[r-4u]-m->dS1[r-1u]-dWr;} F(idx,3u){
if(!d_rref(m,m->dA[14u+idx],m->xA[14u+idx],0,m->dS0[14u+idx],m->a_pm[idx],m->a_pr[idx],m->a_ph[idx],sp))return 0;
if(!d_rref(m,m->dE[14u+idx],m->xE[14u+idx],1,m->dS1[14u+idx],m->e_pm[idx],m->e_pr[idx],m->e_ph[idx],sp))return 0;}
if(!d_rref(m,m->dE[8],m->xE[8],1,m->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp))return 0;
u32 n17=d_enum(m,m->dE[17],m->xE[17],1,m->dS1[17],m->e17_l,256u,sp),ne10=d_enum(m,m->dE[10],m->xE[10],1,m->dS1[10],m->e10_l,16u,sp);
u32 ne9=d_enum(m,m->dE[9],m->xE[9],1,m->dS1[9],m->e9_l,256u,sp),ne13=d_enum(m,m->dE[13],m->xE[13],1,m->dS1[13],m->e13_l,16u,sp); u32 na13=d_enum(m,m->dA[13],m->xA[13],0,m->dS0[13],m->a13_l,64u,sp),na9=d_enum(m,m->dA[9],m->xA[9],0,m->dS0[9],m->a9_l,8192u,sp);
if(!n17||!ne10||!ne9||!ne13||!na13||!na9)return 0;
F(i,ne9)for(u32 j=i+1u;j<ne9;j++){CHG(sp,1ULL);if(d_pop(m->e9_l[j]&0xfffff800u)>d_pop(m->e9_l[i]&0xfffff800u)){u32 z=m->e9_l[i];m->e9_l[i]=m->e9_l[j];m->e9_l[j]=z;}}
u32 pm12[32],b12=0u,v12[20];u8 pr12[32],ph12[32];if(!d_rref(m,m->dA[12],m->xA[12],0,m->dS0[12],pm12,pr12,ph12,sp))return 0; u32 nf12=d_basis(pm12,pr12,ph12,&b12,v12,sp),na12=(nf12<=20u)?(1u<<nf12):0u;F(i9,ne9){
u32 e9=m->e9_l[i9],rm=t[17],wsub=m->out_w11_mask&~(rm&~0x20u)&~0x800u&~((~e9)&0x1f000000u);if(d_pop(wsub)<13u)wsub=m->out_w11_sub;while(d_pop(wsub)>13u)wsub&=(wsub-1u); u32 cm=m->out_w11_mask&~wsub;F(i10,ne10){
u32 e10=m->e10_l[i10],ne11=d_ch_x(m,m->dE[11],m->xE[11],m->dS1[11],e10,m->dE[10],e9,m->dE[9],m->dCh[12],m->e11_l,64u,sp);F(i11,ne11){
u32 e11=m->e11_l[i11],ne12=d_ch_x(m,m->dE[12],m->xE[12],m->dS1[12],e11,m->dE[11],e10,m->dE[10],m->dCh[13],m->e12_l,64u,sp);F(i12,ne12){ u32 e12=m->e12_l[i12];F(i13,ne13){
CHG(sp,1ULL);u32 e13=m->e13_l[i13];if(d_dch(e13,m->dE[13],e12,m->dE[12],e11,m->dE[11])!=m->dCh[14])continue;F(ia3,na13){ u32 a13=m->a13_l[ia3],a13p=a13+m->dA[13],a12=b12;F(ia2,na12){ if(ia2)a12^=v12[d_ctz(ia2)];
CHG(sp,1ULL);if(!d_chk(a12,m->dA[12],m->xA[12],m->dS0[12],0))continue;u8 r14=1u;for(u32 b=0u;b<32u&&r14;b++){ u8 nr=0u;u32 b3=B(a13,b),b3p=B(a13p,b),b2=B(a12,b),b2p=b2^B(m->xA[12],b),d14=B(m->dMaj[14],b);
F(br,2u)if(B(r14,br))F(b1,2u){int df=(int)((b3p&b2p)^(b3p&b1)^(b2p&b1))-(int)((b3&b2)^(b3&b1)^(b2&b1))-(int)br;if((u32)(df&1)==d14)nr|=(u8)(1u<<(df<0));}
r14=nr;} if(!r14)continue;u32 s0_12=d_S0(a12);F(ia9,na9){ u32 a9=m->a9_l[ia9],a10=0u,a11=0u;a1011_cur_t ca;ca.st=0;while(d_next_a1011(m,a13,a12,a9,a13-s0_12-e13+a9,&ca,&a10,&a11,sp)){
u32 a8=d_pa(e12,a12,a11,a10,a9);if(!d_chk(a8,m->dA[8],m->xA[8],m->dS0[8],0)||d_dmaj(a10,0u,a9,m->dA[9],a8,m->dA[8])!=m->dMaj[11])continue;
u32 a7=d_pa(e11,a11,a10,a9,a8);if(d_dmaj(a9,m->dA[9],a8,m->dA[8],a7,0u)!=m->dMaj[10])continue;u32 a6=d_pa(e10,a10,a9,a8,a7);if(B(a7^a6,30u))continue;
m->A[8]=a8;m->A[9]=a9;m->A[10]=a10;m->A[11]=a11;m->A[12]=a12;m->A[13]=a13;m->E[9]=e9;m->E[10]=e10;m->E[11]=e11;m->E[12]=e12;m->E[13]=e13;if(!d_s14_17(m,n17,sp))continue;
chz_cur_t cz;cz.st=0;u32 e8=0u;while(d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],e10,m->dE[10],e9,m->dE[9],m->dCh[11],&cz,&e8,sp)){
u32 rv=d_derive_r2(t,e8,e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],wb=m->out_w11_base|((cw-rv)&cm);if(((cw-wb)&rm)!=rv)continue; u32 a5=d_pa(e9,a9,a8,a7,a6),a4=d_pa(e8,a8,a7,a6,a5);if(d_hi19(m,a4,a5,a6,a7,e8,e9,e10,e11,rm,rv,wb,wsub,sp)>0u){
/* Canonicalize L2 seed for Phase-0a OR-sweep EF_W/EF_B & AF_W/AF_B (r39_v51_freestanding.c L644-645) */
m->out_l2[0]=e8;m->out_l2[1]=e9;m->out_l2[2]=e10&~0x00010004u;m->out_l2[3]=e11&~0x10002014u;
m->out_l2[4]=e12&~0x00000005u;m->out_l2[5]=e13&~0x00000400u;m->out_l2[6]=a10&~0x00008008u;m->out_l2[7]=a11&~0x00002004u;m->out_w11_base=wb;m->out_w11_sub=wsub;F(q,24u){
u32 wl=(2u*q<36u)?t[2u*q]:((2u*q<44u)?m->out_l2[2u*q-36u]:0u);u32 wh=(2u*q+1u<36u)?t[2u*q+1u]:((2u*q+1u<44u)?m->out_l2[2u*q+1u-36u]:0u); m->out_adv[q>>2u][q&3u]=(u64)wl|((u64)wh<<32u);} return 1;}}}}}}}}}}} return 0;}
/* Stage D1 leaf + backward (Steps 18..13 + F9_TGT -> packs ALL 36 out_tab10[0..35] -> Stage D2). */
static int d_tab10_leaf(disc_mem_t *m,u32 d14,u32 x14,u32 s14,u32 d15,u32 x15,u32 s15,u32 d16,u32 x16,u32 s16, u32 dT17,u32 dE13,u32 xE13,u32 ds13,u32 sm15,u32 sm16,u64 *sp){
u32 dm16=d16-(0x100u-m->dA[12])-s15,dm15=d15-0xf0000000u-s14,dm13=0u;mdiff_cur_t cm13={{0},{0},0u,0};while(d_next_md(m->xA[12],&cm13,&dm13,sp)){
u32 dA13=(dE13-m->dA[9])+m->dS0[12]+dm13,xA13=0u,ds0_13=0u;wsig_cur_t wa13;wa13.ec.st=0;wa13.hx=0;while(d_next_wsig(m,dA13,11u,0,&wa13,&xA13,&ds0_13,sp)){
if(!d_can_s(dm16,x15|x14|xA13,sp)||!d_can_s(dm15,x14|xA13|m->xA[12],sp)||!d_can_s(d14-ds0_13,xA13|m->xA[12],sp))continue;
u32 dE17=dT17+dA13,xE17=0u,ds17=0u;wsig_cur_t we17;we17.ec.st=0;we17.hx=0;while(d_next_wsig(m,dE17,8u,1,&we17,&xE17,&ds17,sp)){ if(!d_can_s((0u-d14)-ds17,xE17|0x10000100u,sp))continue; for(u32 ft=1u;ft<=256u;ft++){
CHG(sp,1ULL);u32 w9=ft*0x9e3779b9u,df9=d_s0(w9+D_DELTA16[9])-d_s0(w9);if(df9&0xffffu)continue;u32 *o=m->out_tab10; o[0]=m->dA[9];o[1]=m->dA[12];o[2]=dA13;o[3]=d14;o[4]=d15;o[5]=d16;o[6]=m->xA[9];o[7]=xA13;o[8]=x14;o[9]=x15;o[10]=x16;
o[11]=m->dE[9];o[12]=m->dE[10];o[13]=m->dE[11];o[14]=m->dE[12];o[15]=dE13;o[16]=dE17;o[17]=m->xE[9];o[18]=m->xE[10];o[19]=m->xE[11];o[20]=m->xE[12];o[21]=xE13;o[22]=xE17;
o[23]=m->dS0[9];o[24]=m->dS0[12];o[25]=ds0_13;o[26]=s14;o[27]=s15;o[28]=s16;o[29]=m->dS1[9];o[30]=m->dS1[10];o[31]=m->dS1[11];o[32]=m->dS1[12];o[33]=ds13;o[34]=ds17; o[35]=(df9&0xffff0000u)|(sm15<<4u)|sm16;if(disc_l2_seed_bounded(m,sp))return 1;}}}} return 0;}
int disc_tab10_tail_bounded(disc_mem_t *m,u64 *sp){
F(sm15,8u){
u32 ds1_15=d_sm(d_S1(0x10000000u),sm15);F(sm16,8u){ u32 ds1_16=d_sm(d_S1(0x100u),sm16);F(i0,32u)for(u32 i1=i0;i1<32u;i1++)for(u32 i2=i1;i2<32u;i2++){ u32 x16=(1u<<i0)|(1u<<i1)|(1u<<i2),k16=d_pop(x16);F(s16,1u<<k16){
CHG(sp,1ULL);u32 d16=d_sm(x16,s16),si16=0u,ds0_16=0u;while(d_next_sig(m,d16,x16,0,&si16,&ds0_16,sp)){ F(b0,32u)for(u32 b1=b0;b1<32u;b1++)for(u32 b2=b1;b2<32u;b2++)for(u32 b3=b2;b3<32u;b3++)for(u32 b4=b3;b4<32u;b4++){
u32 x15=(1u<<b0)|(1u<<b1)|(1u<<b2)|(1u<<b3)|(1u<<b4),k15=d_pop(x15);F(s15,1u<<k15){ CHG(sp,1ULL);u32 d15=d_sm(x15,s15),si15=0u,ds0_15=0u;while(d_next_sig(m,d15,x15,0,&si15,&ds0_15,sp)){
mdiff_cur_t cm18={{0},{0},0u,0};u32 dm18=0u;while(d_next_md(x16|x15,&cm18,&dm18,sp)){ u32 d14=dm18-0xc0000000u,x14=0u,ds0_14=0u;wsig_cur_t wa14;wa14.ec.st=0;wa14.hx=0;while(d_next_wsig(m,d14,3u,0,&wa14,&x14,&ds0_14,sp)){
mdiff_cur_t cm17={{0},{0},0u,0};u32 dm17=0u;while(d_next_md(x16|x15|x14,&cm17,&dm17,sp)){ u32 dT17=0u-(ds0_16+dm17),dc17=0u;mdiff_cur_t cc17={{0},{0},0u,0};while(d_next_md(0x10000100u,&cc17,&dc17,sp)){
u32 dE13=dT17-ds1_16-dc17-0xc0000000u,xE13=0u,ds13=0u;u32 dc16=(0x100u-m->dA[12])-m->dE[12]-ds1_15-0xf7801000u,dc15=0xf0000000u-m->dE[11]; wsig_cur_t we13;we13.ec.st=0;we13.hx=0;while(d_next_wsig(m,dE13,13u,1,&we13,&xE13,&ds13,sp)){
if(!d_can_s(dc16,0x10000000u|xE13,sp)||!d_can_s(dc15,xE13|m->xE[12],sp))continue;
if(d_tab10_leaf(m,d14,x14,ds0_14,d15,x15,ds0_15,d16,x16,ds0_16,dT17,dE13,xE13,ds13,sm15,sm16,sp))return 1;}}}}}}}}}}}}}
return 0;}
static inline lf_t lf_z(u8 c){lf_t r;F(i,LF_W){r.w[i]=0ULL;}r.c=c&1u;return r;} static inline lf_t lf_v(u32 v){lf_t r=lf_z(0u);r.w[v>>6u]|=(1ULL<<(v&63u));return r;} static inline lf_t lf_x(lf_t a,lf_t b){F(i,LF_W){a.w[i]^=b.w[i];}a.c^=b.c;return a;}
static inline lf_t lf_fl(lf_t a){a.c^=1u;return a;} static inline int lf_iz(const lf_t *a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;}
static inline int lf_cmp(const lf_t *a,const lf_t *b){F(i,LF_W){if(a->w[i]!=b->w[i])return (a->w[i]<b->w[i])?-1:1;}return 0;} static inline void lf_cp(lf_t *d,const lf_t *a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}
static int sym_cp(sym_t *d,const sym_t *a,u64 *sp){ CHG(sp,32ULL);d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32u){d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);} F(i,30u){lf_cp(&d->bv[i],&a->bv[i]);}F(i,12u){lf_cp(&d->ck[i],&a->ck[i]);}return 1;}
static lf_t s15_and(s15_t *s,lf_t a,lf_t b,u64 *sp){ if(!d_chg(sp,1ULL)){return lf_z(0u);}if(lf_iz(&a)){return a.c?b:lf_z(0u);}if(lf_iz(&b)){return b.c?a:lf_z(0u);} int c=lf_cmp(&a,&b);if(c==0){return (a.c==b.c)?a:lf_z(0u);}if(c>0){lf_t t=a;a=b;b=t;}
F(i,s->na){if(!d_chg(sp,1ULL)){return lf_z(0u);}if(s->aa[i].c==a.c&&s->ab[i].c==b.c&&lf_cmp(&s->aa[i],&a)==0&&lf_cmp(&s->ab[i],&b)==0)return lf_v(s->bv+i);}
if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],&a);lf_cp(&s->ab[id],&b);return lf_v(s->bv+id);}return lf_z(0u);}
static inline lf_t s15_or(s15_t *s,lf_t a,lf_t b,u64 *sp){return lf_fl(s15_and(s,lf_fl(a),lf_fl(b),sp));} static lf_t s15_maj(s15_t *s,lf_t u,lf_t c,lf_t y,u64 *sp){
if(lf_iz(&u)){return u.c?s15_or(s,c,y,sp):s15_and(s,c,y,sp);}if(lf_iz(&c)){return c.c?s15_or(s,u,y,sp):s15_and(s,u,y,sp);}
if(lf_iz(&y)){return y.c?s15_or(s,u,c,sp):s15_and(s,u,c,sp);}if(s->mm==0u){return lf_x(y,s15_and(s,lf_x(y,u),lf_x(y,c),sp));}
return (s->mm==1u)?lf_x(u,s15_and(s,lf_x(u,y),lf_x(u,c),sp)):lf_x(c,s15_and(s,lf_x(c,y),lf_x(c,u),sp));} static int sym_add(sym_t *st,u32 m,lf_t r,int ec,u64 *sp){
CHG(sp,1ULL);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}} if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u){lf_cp(&st->ck[st->nc++],&r);}return 0;}
static int sym_ev(const sym_t *st,u32 m,lf_t *o,u64 *sp){ CHG(sp,1ULL);lf_t r=lf_z(0u);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else return 0;} lf_cp(o,&r);return 1;} static int sym_prop(s15_t *s,sym_t *st,u64 *sp){
const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);int ch=1;for(u32 it=0u;it<96u&&ch;it++){ ch=0;for(u32 b=5u;b<=29u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){continue;}
if(!B(st->bu,b)){st->bu|=(1u<<b);if(sym_add(st,s->brow[b]^(1u<<b),lf_x(lf_v(b-5u),st->bv[b]),1,sp))ch=1;}
if(b<29u&&!B(st->bk,b+1u)){lf_t y=lf_v(b-5u),uv;if(B(FZ,b)){st->bv[b+1u]=s15_or(s,y,st->bv[b],sp);st->bk|=(1u<<(b+1u));ch=1;}
else if(sym_ev(st,1u<<b,&uv,sp)){st->bv[b+1u]=s15_maj(s,uv,st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}
else if(sym_ev(st,s->brow[b],&uv,sp)){st->bv[b+1u]=s15_maj(s,lf_x(lf_x(uv,y),st->bv[b]),st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}}}
for(u32 b=6u;b<=29u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){lf_t l;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){st->bv[b]=lf_x(l,lf_v(b-5u));st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}}}
CK(sp);}return 1;} static int add_row(s15_t *s,u32 *nr,const lf_t *f,u64 *sp){ CHG(sp,1ULL);u16 tmp[32];u32 k=0u;FE(*f,id)if(k<32u){tmp[k++]=(u16)id;}}if(k<2u){return 1;}
F(i,*nr){if((i&15u)==0u){CHG(sp,1ULL);}if(s->rlen[i]==k){CHG(sp,1ULL);int eq=1;F(j,k){if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq)return 1;}}
if(*nr<S15_MAXR){CHG(sp,1ULL);F(j,k){s->rdat[*nr][j]=tmp[j];}s->rlen[*nr]=(u8)k;(*nr)++;}return 1;}
static inline u32 pkey(u16 a,u16 b){return (a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b);} static int ht_adj(s15_t *s,u32 k,int dv,u32 *no,u64 *sp){
u32 h=(k*2654435761u)&S15_HM;F(p,S15_HT){CHG(sp,1ULL);if(s->hk[h]==0u||s->hk[h]==k){break;}h=(h+1u)&S15_HM;} if(s->hk[h]==0u){if(dv<=0){return 1;}s->hk[h]=k;s->hc[h]=(u16)dv;if(*no<16384u)s->ho[(*no)++]=(u16)h;}
else if(s->hk[h]==k){u16 pv=s->hc[h];int nv=(int)pv+dv;s->hc[h]=(nv>0)?(u16)nv:0u;if(pv==0u&&nv>0&&*no<16384u)s->ho[(*no)++]=(u16)h;}
return 1;} static u32 s15_paar(s15_t *s,u32 nr,u64 sd,u64 *sp){ F(i,S15_HT){if((i&31u)==0u){CHGU(sp,1ULL);}s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,xors=0u;u16 nc=1024u;u64 rng=sd+1ULL;
F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];F(i,rl){for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp))return 0u;}}}
for(u32 it=0u;it<24576u&&nc<32768u;it++){u16 bc=1u;u32 nt=0u,sc=0u;
for(u32 i=0u;i<no;){if((sc++&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}
if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=sl;}i++;}
if(bc<2u){break;}u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;xors++;
F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb){continue;}
F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){return 0u;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp))return 0u;}
u32 nl=0u;F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;} F(j,nl){if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
F(r,nr){if((r&31u)==0u){CHGU(sp,1ULL);}if(s->rlen[r]>1u)xors+=(u32)(s->rlen[r]-1u);}return xors;}
static int s15_chk(s15_t *s,u32 sl,u64 *sp){ const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);u32 nc=0u;F(i,s->st.nc){if(nc<11u)lf_cp(&s->bc[sl][nc++],&s->st.ck[i]);}
for(u32 b=5u;b<=28u;b++){CHG(sp,1ULL);lf_t y=lf_v(b-5u),pr,uv;if(B(FZ,b)){pr=s15_or(s,y,s->st.bv[b],sp);}
else{sym_ev(&s->st,1u<<b,&uv,sp);pr=s15_maj(s,uv,s->st.bv[b],y,sp);}
lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u){lf_cp(&s->bc[sl][nc++],&df);}CK(sp);}return 1;} static int s15_init_sb(s15_t *s,u32 bv,u32 mm,u32 bk,u64 *sp){
s->bv=bv;s->mm=mm;s->na=0u;F(i,32u){s->sb.bm[i]=0u;}s->sb.bk=bk;s->sb.bu=0u;s->sb.nc=0u;s->sb.bv[5]=lf_z(0u); F(i,13u){sym_add(&s->sb,s->eqm[i],lf_z(s->eqc[i]),0,sp);CK(sp);}return 1;} static int s15_build(s15_t *s,u32 mm,u64 *sp){
const u8 gsw[5]={2u,0u,0u,0u,0u},gsb[5]={26u,26u,28u,5u,24u}; if(!s15_init_sb(s,25u,mm,1u<<5,sp)||!sym_prop(s,&s->sb,sp)){return 0;} F(bm,32u){if(!sym_cp(&s->st,&s->sb,sp)){return 0;}F(d,5u){u8 v=(u8)B(bm,d);
if(gsw[d]==2u){s->st.bk|=(1u<<gsb[d]);s->st.bv[gsb[d]]=lf_z(v);}else{sym_add(&s->st,1u<<gsb[d],lf_z(v),1,sp);}if(!sym_prop(s,&s->st,sp))return 0;}
if(!s15_chk(s,bm,sp))return 0;}return 1;}
static int s15_rows(s15_t *s,u32 msk,u32 *na_o,u32 *nr_o,u64 *sp){ F(i,s->na){if((i&31u)==0u){CHG(sp,1ULL);}s->act[i]=0u;} F(ci,11u){if(B(msk,ci))F(bm,32u){CHG(sp,1ULL);FE(s->bc[bm][ci],idx)if(idx>=25u)s->act[idx-25u]=1u;}}}
u32 na=0u;for(int i=(int)s->na-1;i>=0;i--){if((i&31)==0){CHG(sp,1ULL);}if(s->act[i]){na++;CHG(sp,1ULL); FE(s->aa[i],idx)if(idx>=25u)s->act[idx-25u]=1u;}FE(s->ab[i],idx)if(idx>=25u)s->act[idx-25u]=1u;}}}
u32 nr=0u;F(i,s->na){if(s->act[i]){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}} F(ci,11u){if(B(msk,ci))F(bm,32u){if(!add_row(s,&nr,&s->bc[bm][ci],sp))return 0;}}*na_o=na;*nr_o=nr;return 1;}
static u32 s15_paar_rec(s15_t *s,u32 nr,u64 sd,u32 L,u32 *nn_o,u64 *sp){s15_lns_t *ln=&s->lns;F(i,S15_HT){if((i&31u)==0u){CHGU(sp,1ULL);}s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,gx=0u;u16 nc=1024u;u64 rng=sd+1ULL;u16 *gmap=ln->ord;F(i,LNS_MAXN){gmap[i]=0u;}F(i,640u){if(ln->lmap[i]<(u16)L){gmap[i]=ln->lmap[i];}}F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];F(i,rl){for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp)){return 0u;}}}}for(u32 it=0u;it<24576u&&nc<2560u;it++){u16 bc=1u;u32 nt=0u,sc=0u;for(u32 i=0u;i<no;){if((sc++&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=sl;}i++;}if(bc<2u){break;}u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;u16 ma=gmap[pa],mb=gmap[pb],gid=(u16)(L+gx++);if(gid>=LNS_MAXN){return 0u;}ln->a[gid]=ma;ln->b[gid]=mb;ln->al[gid]=1u;ln->ist[gid]=0u;gmap[nv]=gid;F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){if(s->rdat[r][j]==pa){ha=1;}else if(s->rdat[r][j]==pb){hb=1;}}if(!ha||!hb){continue;}F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){return 0u;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){return 0u;}}u32 nl=0u;F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&x!=pb){s->rdat[r][nl++]=x;}}F(j,nl){if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp)){return 0u;}}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];u16 cur_id=gmap[s->rdat[r][0]];for(u32 j=1u;j<rl;j++){u16 rb=gmap[s->rdat[r][j]],gid=(u16)(L+gx++);if(gid>=LNS_MAXN){return 0u;}ln->a[gid]=cur_id;ln->b[gid]=rb;ln->al[gid]=1u;ln->ist[gid]=0u;cur_id=gid;}ln->ist[cur_id]=1u;}F(i,L){F(w,LNS_W){ln->vc[i][w]=0ULL;}ln->vc[i][i>>6u]|=(1ULL<<(i&63u));ln->al[i]=1u;ln->ist[i]=0u;}for(u32 g=L;g<L+gx;g++){u16 ga=ln->a[g],gb=ln->b[g];F(w,LNS_W){ln->vc[g][w]=ln->vc[ga][w]^ln->vc[gb][w];}}*nn_o=L+gx;return gx;}
static inline u32 lns_vh(const u64 v[LNS_W]){u64 h=0x9e3779b97f4a7c15ULL;F(w,LNS_W){h^=v[w]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);}return (u32)(h^(h>>32));} static inline int lns_veq(const u64 a[LNS_W],const u64 b[LNS_W]){F(w,LNS_W){if(a[w]!=b[w]){return 0;}}return 1;}
static u32 lns_compact(s15_lns_t *ln,u32 L,u32 *nn_io,u64 *sp){u32 nn=*nn_io;u16 *rmp=ln->popc;F(i,L){rmp[i]=(u16)i;}F(g,nn){ln->c_hd[g]=0xffffu;ln->ind[g]=0u;}u32 ec=0u;for(u32 g=L;g<nn;g++){CHGU(sp,1ULL);if(!ln->al[g]){continue;}u16 ga=ln->a[g],gb=ln->b[g];if(ga>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;ln->ind[g]++;}if(gb>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;ln->ind[g]++;}}u32 qh=0u,qt=0u;for(u32 g=L;g<nn;g++){if(ln->al[g]&&ln->ind[g]==0u){ln->stk[qt++]=(u16)g;}}while(qh<qt){CHGU(sp,1ULL);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){u16 v=ln->c_to[e];if(--ln->ind[v]==0u){ln->stk[qt++]=v;}}}F(k,qt){rmp[ln->topo[k]]=(u16)(L+k);}for(u32 k=0u;k<qt;k++){CHGU(sp,1ULL);u16 g=ln->topo[k];ln->gid[k]=rmp[ln->a[g]];ln->ord[k]=rmp[ln->b[g]];ln->inR[k]=ln->ist[g];}F(k,qt){u32 ng=L+k;u16 na=ln->gid[k],nb=ln->ord[k];ln->a[ng]=na;ln->b[ng]=nb;ln->al[ng]=1u;ln->ist[ng]=ln->inR[k];F(w,LNS_W){ln->vc[ng][w]=ln->vc[na][w]^ln->vc[nb][w];}}for(u32 g=L+qt;g<nn;g++){ln->al[g]=0u;ln->ist[g]=0u;}*nn_io=L+qt;return 1u;}
static u32 s15_lns(s15_t *s,u32 L,u32 nn,u32 cur,u32 tgt_xor,u32 max_it,u64 lsd,u64 *sp){s15_lns_t *ln=&s->lns;u64 rng=lsd+1ULL;for(u32 it=1u;it<=max_it&&cur>tgt_xor;it++){CK(sp);if(nn>=LNS_MAXN-340u){if(!lns_compact(ln,L,&nn,sp)){return cur;}}F(i,LNS_VHT){if((i&31u)==0u){CHGU(sp,1ULL);}ln->vht[i]=0u;}F(i,LNS_PHT){ln->pht[i]=0u;}F(g,nn){ln->c_hd[g]=0xffffu;ln->ind[g]=0u;ln->inR[g]=0u;ln->inD[g]=0u;}u32 ec=0u,nt=0u;for(u32 g=L;g<nn;g++){if(!ln->al[g]){continue;}if(ln->ist[g]){ln->gid[nt++]=(u16)g;}u16 ga=ln->a[g],gb=ln->b[g];ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;if(gb!=ga){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;}if(ga>=L){ln->ind[g]++;}if(gb>=L&&gb!=ga){ln->ind[g]++;}}u32 qh=0u,qt=0u;for(u32 g=L;g<nn;g++){if(ln->al[g]&&ln->ind[g]==0u){ln->stk[qt++]=(u16)g;}}while(qh<qt){CHGU(sp,1ULL);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){u16 v=ln->c_to[e];if(--ln->ind[v]==0u){ln->stk[qt++]=v;}}}u32 m=20u+(u32)(d_sm64(&rng)%41u);if(m>nt){m=nt;}
F(i,m){u32 j=i+(u32)(d_sm64(&rng)%(u64)(nt-i));u16 tmp=ln->gid[i];ln->gid[i]=ln->gid[j];ln->gid[j]=tmp;ln->S_arr[i]=ln->gid[i];ln->inR[ln->S_arr[i]]=1u;ln->pdone[i]=0u;}u32 rcnt=m;for(int k=(int)qt-1;k>=0;k--){CHGU(sp,1ULL);u16 u=ln->topo[k];if(ln->inR[u]||ln->ist[u]){continue;}if(ln->c_hd[u]==0xffffu){continue;}int allr=1;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){if(!ln->inR[ln->c_to[e]]){allr=0;break;}}if(allr){ln->inR[u]=1u;rcnt++;}}u32 sh=0u,st_=0u;F(i,m){u16 u=ln->S_arr[i];ln->inD[u]=1u;ln->stk[st_++]=u;}while(sh<st_){CHGU(sp,1ULL);u16 u=ln->stk[sh++];for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){u16 v=ln->c_to[e];if(!ln->inD[v]){ln->inD[v]=1u;ln->stk[st_++]=v;}}}F(b,513u){ln->bkt_h[b]=0xffffu;}u32 nb=0u;for(int u=(int)nn-1;u>=0;u--){if(((u32)u>=L&&!ln->al[u])||ln->inR[u]||ln->inD[u]){continue;}CHGU(sp,2ULL);u32 pc=0u;F(w,LNS_W){pc+=d_pop64(ln->vc[u][w]);}ln->popc[u]=(u16)pc;ln->bkt_n[u]=ln->bkt_h[pc];ln->bkt_h[pc]=(u16)u;u32 h=lns_vh(ln->vc[u])&(LNS_VHT-1u);while(ln->vht[h]!=0u){h=(h+1u)&(LNS_VHT-1u);}ln->vht[h]=(u16)(u+1u);}for(int pc=512;pc>=0;pc--){ln->bkt_s[pc]=(u16)nb;for(u16 u=ln->bkt_h[pc];u!=0xffffu;u=ln->bkt_n[u]){ln->ord[nb++]=u;}}F(si,m){u16 t=ln->S_arr[si];u32 h=lns_vh(ln->vc[t])&(LNS_PHT-1u);while(ln->pht[h]!=0u){h=(h+1u)&(LNS_PHT-1u);}ln->pht[h]=(u16)(si+1u);}
int cover_ok=1;F(si,m){u64 rem[LNS_W];u32 rpc=0u;F(w,LNS_W){rem[w]=ln->vc[ln->S_arr[si]][w];rpc+=d_pop64(rem[w]);}u32 rl=0u,bi=(rpc<=512u)?ln->bkt_s[rpc]:0u;while(rpc){int found=0;for(;bi<nb;bi++){CHGU(sp,1ULL);u16 u=ln->ord[bi];if(ln->popc[u]>rpc){continue;}int sub=1;F(w,LNS_W){if(ln->vc[u][w]&~rem[w]){sub=0;break;}}if(sub){if(rl>=64u){cover_ok=0;break;}ln->rep[si][rl++]=u;F(w,LNS_W){rem[w]^=ln->vc[u][w];}rpc-=ln->popc[u];if(bi<ln->bkt_s[rpc]){bi=ln->bkt_s[rpc];}found=1;break;}}if(!found||!cover_ok){cover_ok=0;break;}}if(!cover_ok){break;}ln->rln[si]=(u8)rl;}if(cover_ok){F(i,S15_HT){if((i&31u)==0u){CHGU(sp,1ULL);}s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,created=0u,lnew=0u;F(si,m){u32 rl=ln->rln[si];F(i,rl){for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(ln->rep[si][i],ln->rep[si][j]),1,&no,sp)){cover_ok=0;break;}}}if(!cover_ok){break;}}while(cover_ok&&created<960u){u16 bc=0u;u32 nties=0u,sc=0u;for(u32 i=0u;i<no;){if((sc++&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nties=0u;s->ties[nties++]=sl;}else if(c==bc&&nties<4096u){s->ties[nties++]=sl;}i++;}if(bc==0u){break;}u32 bp=s->hk[s->ties[(u32)(d_sm64(&rng)%(u64)nties)]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu);u64 uv[LNS_W];F(w,LNS_W){uv[w]=ln->vc[pa][w]^ln->vc[pb][w];}u32 h=lns_vh(uv)&(LNS_VHT-1u),z=0u;int inv=0;while(ln->vht[h]!=0u){u16 cand=ln->vht[h]-1u;if(lns_veq(ln->vc[cand],uv)){z=cand;inv=1;break;}h=(h+1u)&(LNS_VHT-1u);}if(!inv){u32 ph=lns_vh(uv)&(LNS_PHT-1u),pz=0u;int inp=0;while(ln->pht[ph]!=0u){u32 si2=ln->pht[ph]-1u;if(!ln->pdone[si2]&&lns_veq(ln->vc[ln->S_arr[si2]],uv)){pz=ln->S_arr[si2];ln->pdone[si2]=1u;inp=1;break;}ph=(ph+1u)&(LNS_PHT-1u);}if(inp){z=pz;}else{if(nn+lnew>=LNS_MAXN){cover_ok=0;break;}z=nn+lnew++;ln->ist[z]=0u;F(w,LNS_W){ln->vc[z][w]=uv[w];}}ln->loc_id[created]=(u16)z;ln->loc_a[created]=pa;ln->loc_b[created]=pb;created++;ln->vht[h]=(u16)(z+1u);}F(si,m){u32 rl=ln->rln[si];if(rl<2u){continue;}int ha=0,hb=0;F(j,rl){if(ln->rep[si][j]==pa){ha=1;}else if(ln->rep[si][j]==pb){hb=1;}}if(!ha||!hb){continue;}F(j,rl){u16 x=ln->rep[si][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){cover_ok=0;break;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){cover_ok=0;break;}}if(!cover_ok){break;}u32 nl=0u;F(j,rl){u16 x=ln->rep[si][j];if(x!=pa&&x!=pb){ln->rep[si][nl++]=x;}}F(j,nl){if(!ht_adj(s,pkey(ln->rep[si][j],(u16)z),1,&no,sp)){cover_ok=0;break;}}if(!cover_ok){break;}ln->rep[si][nl++]=(u16)z;ln->rln[si]=(u8)nl;}}F(i,no){u16 sl=s->ho[i];s->hk[sl]=0u;s->hc[sl]=0u;}int ok=cover_ok;if(ok){F(si,m){if(!ln->pdone[si]){ok=0;break;}}}u32 nc_x=cur-rcnt+created;if(ok&&nc_x<=cur&&nc_x>=tgt_xor){F(u,nn){if(ln->inR[u]){ln->al[u]=0u;}}F(k,created){u16 z=ln->loc_id[k];ln->a[z]=ln->loc_a[k];ln->b[z]=ln->loc_b[k];ln->al[z]=1u;}nn+=lnew;cur=nc_x;}}}return cur;}
int disc_s15_filter_bounded(s15_t *s,u64 *sp){
const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);CHG(sp,8ULL); F(b,32u){s->brow[b]=0u;}F(j,32u){u32 v=d_s0(1u<<j);F(b,32u){if(B(v,b))s->brow[b]|=(1u<<j);}}
u32 ei=0u;F(b,5u){s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}F(b,32u){if(B(FZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
s->eqm[ei]=s->brow[1]^s->brow[29];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[2]^s->brow[19];s->eqc[ei++]=1u;s->eqm[ei]=s->brow[10]^s->brow[31];s->eqc[ei++]=1u; u64 bc=~0ULL;u32 bp=0u,bm=0u,ba=0u,bo=0u,bx=0u;F(mm,3u){
if(!s15_build(s,mm,sp)){return 0;}if(mm==0u){u64 rng=42ULL;F(blk,S15_NB){CHG(sp,1ULL);F(b,25u){s->evw[b]=d_sm64(&rng);}
F(i,s->na){CHG(sp,2ULL);u64 va=s->aa[i].c?~0ULL:0ULL,vb=s->ab[i].c?~0ULL:0ULL;FE(s->aa[i],id)va^=s->evw[id];}FE(s->ab[i],id)vb^=s->evw[id];}s->evw[25u+i]=va&vb;}
F(b2,32u){F(ci,11u){CHG(sp,1ULL);u64 v=s->bc[b2][ci].c?~0ULL:0ULL;FE(s->bc[b2][ci],id)v^=s->evw[id];}s->cv[b2*11u+ci][blk]=v;}}}}
for(u32 msk=1u;msk<2048u;msk++){u32 k=d_pop(msk);if(k<4u){continue;}u32 na=0u,nr=0u;if(!s15_rows(s,msk,&na,&nr,sp)){return 0;}
u32 nx=s15_paar(s,nr,0ULL,sp),no_=32u*(k-1u)+31u,tot=nx+na+no_;CK(sp);u64 lnc=0ULL,u4c=0ULL; F(blk,S15_NB){u64 any=0ULL;F(u4,16u){if((u4&3u)==0u){CHG(sp,1ULL);}u64 b0=0ULL,b1=0ULL;
F(ci,11u){if(B(msk,ci)){b0|=s->cv[u4*11u+ci][blk];b1|=s->cv[(u4|16u)*11u+ci][blk];}}u64 mu4=(~b0)|(~b1);u4c+=d_pop64(mu4);any|=mu4;}lnc+=d_pop64(any);}
u64 cost=(u64)tot*(u64)(S15_NB*64u)+lnc*480ULL+u4c*1550ULL;if(cost<bc){bc=cost;bp=mm;bm=msk;ba=na;bo=no_;bx=nx;}}} if(!s15_build(s,bp,sp)){return 0;}for(u64 sd=1ULL;sd<=1200ULL;sd++){u32 na=0u,nr=0u;if(!s15_rows(s,bm,&na,&nr,sp)){return 0;}u32 nx=s15_paar(s,nr,sd,sp);s->p_nx[sd]=(u16)nx;CK(sp);if(nx<bx){bx=nx;}}
u32 pbx=bx;for(u64 sd=1ULL;sd<=1200ULL;sd++){if(s->p_nx[sd]<=pbx+2u){u32 na=0u,nr=0u,L=0u,nn=0u;if(!s15_rows(s,bm,&na,&nr,sp)){return 0;}F(i,640u){s->lns.lmap[i]=0xffffu;}F(r,nr){F(j,s->rlen[r]){u16 x=s->rdat[r][j];if(s->lns.lmap[x]==0xffffu){s->lns.lmap[x]=(u16)L++;}}}if(L<=LNS_W*64u){u32 rx=s15_paar_rec(s,nr,sd,L,&nn,sp);if(rx){u32 fx=s15_lns(s,L,nn,rx,0u,15000u,1ULL,sp);CK(sp);if(fx<bx){bx=fx;}}}}} s->out_s15_piv=bp;s->out_s15_msk=bm;s->out_s15_xor=bx;s->out_s15_and=ba;s->out_s15_or=bo; if(!s15_init_sb(s,29u,bp,(1u<<5)|(1u<<26),sp)){return 0;}s->sb.bv[26]=lf_v(25u);
sym_add(&s->sb,1u<<26,lf_v(26u),1,sp);sym_add(&s->sb,1u<<28,lf_v(27u),1,sp);sym_add(&s->sb,1u<<5,lf_v(28u),1,sp); if(!sym_prop(s,&s->sb,sp)){return 0;}F(u24,2u){if(!sym_cp(&s->st,&s->sb,sp)){return 0;}sym_add(&s->st,1u<<24,lf_z((u8)u24),1,sp);
if(!sym_prop(s,&s->st,sp)){return 0;}F(b,32u){sym_ev(&s->st,1u<<b,&s->ru_u[u24][b],sp);}if(!s15_chk(s,u24,sp))return 0;}
u32 bp1=~0u,btot=~0u;for(u64 sd=0ULL;sd<64ULL;sd++){u32 nr=0u;F(i,s->na){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}
F(u24,2u){F(ci,11u){if(!add_row(s,&nr,&s->bc[u24][ci],sp))return 0;}}u32 xp1=s15_paar(s,nr,sd,sp);CK(sp);if(xp1+s->na+20u<bp1){bp1=xp1+s->na+20u;}
u32 nr2=0u;F(i,s->na){if(!add_row(s,&nr2,&s->aa[i],sp)||!add_row(s,&nr2,&s->ab[i],sp))return 0;} F(u24,2u){F(ci,11u){if(!add_row(s,&nr2,&s->bc[u24][ci],sp))return 0;}F(b,32u){if(!add_row(s,&nr2,&s->ru_u[u24][b],sp))return 0;}}
u32 xt=s15_paar(s,nr2,sd,sp);CK(sp);if(xt+s->na+20u<btot)btot=xt+s->na+20u;} s->out_ru4_p1=bp1;s->out_ru4_tot=btot;return 1;}
/* Top-level Stage D4 + D3 + D1 + D2 entry point (ZERO hints; global CAP_DISC_STEPS = 2^42).
* Every step executes <= 350 non-mem ops (charged 1,024 @ 50,099) & <= 96 mem ops (charged 256 @ ab=15). */
int p0_discover_advice_bounded(void){
disc_mem_t *m=&DISC_MEM;u64 sp=1ULL; if(!disc_s15_filter_bounded(&m->s15,&sp))return 0; if(!disc_w11_hint_bounded(D_DELTA16[11],&m->out_w11_base,&m->out_w11_mask,&m->out_w11_sub,&sp))return 0; F(i,19u)m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=0u;
m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=0x40000000u;F(s1_8,8u){ m->dE[9]=D_DELTA16[9]+d_sm(d_S1(0x40000000u),s1_8);F(s0_8,8u){
m->dA[9]=m->dE[9]+d_sm(d_S0(0x40000000u),s0_8);/* s1_8=3, s0_8=1 -> even 0x087a0ee0 */
wsig_cur_t we9;we9.ec.st=0;we9.hx=0;while(d_next_wsig(m,m->dE[9],8u,1,&we9,&m->xE[9],&m->dS1[9],&sp)){ wsig_cur_t wa9;wa9.ec.st=0;wa9.hx=0;while(d_next_wsig(m,m->dA[9],7u,0,&wa9,&m->xA[9],&m->dS0[9],&sp)){
mdiff_cur_t cm10={{0},{0},0u,0};u32 dm10=0u;while(d_next_md(m->xA[9]|m->xA[8],&cm10,&dm10,&sp)){ m->dE[10]=0u-(m->dS0[9]+dm10);if(!d_can_s(m->dE[10]-m->dS1[9]-D_DELTA16[10],m->xE[9]|m->xE[8],&sp))continue;wsig_cur_t we10;we10.ec.st=0;we10.hx=0;
while(d_next_wsig(m,m->dE[10],17u,1,&we10,&m->xE[10],&m->dS1[10],&sp)){
mdiff_cur_t cm11={{0},{0},0u,0};u32 dm11=0u;while(d_next_md(m->xA[9]|m->xA[8],&cm11,&dm11,&sp)){ m->dE[11]=0u-dm11;if(!d_can_s(m->dE[11]-m->dS1[10]-D_DELTA16[11],m->xE[10]|m->xE[9]|m->xE[8],&sp))continue;wsig_cur_t we11;we11.ec.st=0;we11.hx=0;
while(d_next_wsig(m,m->dE[11],4u,1,&we11,&m->xE[11],&m->dS1[11],&sp)){
F(a0,32u)for(u32 a1=a0;a1<32u;a1++)for(u32 a2=a1;a2<32u;a2++){
CHG(&sp,1ULL);m->dA[12]=m->xA[12]=(1u<<a0)|(1u<<a1)|(1u<<a2);u32 si12=0u;while(d_next_sig(m,m->dA[12],m->xA[12],0,&si12,&m->dS0[12],&sp)){ mdiff_cur_t cm12={{0},{0},0u,0};u32 dm12=0u;while(d_next_md(m->xA[9],&cm12,&dm12,&sp)){
m->dE[12]=m->dA[8]+m->dA[12]-dm12;if(!d_can_s((m->dA[12]-dm12)-m->dE[8]-m->dS1[11]-D_DELTA16[12],m->xE[11]|m->xE[10]|m->xE[9],&sp))continue;
wsig_cur_t we12;we12.ec.st=0;we12.hx=0;while(d_next_wsig(m,m->dE[12],5u,1,&we12,&m->xE[12],&m->dS1[12],&sp))if(disc_tab10_tail_bounded(m,&sp))return 1;}}}}}}}}}}} return 0;}
```

### G.ADV.1 Complete Phase-to-Ledger Coverage Map (Advice Discovery + Startup + P0..P4)

|Program Phase / Component|Exact Ledger Category / Direct Component|Literal Worst-Case Work|Budgeted Cap / Bound|Margin|
|-|---|-|---|-|
|Advice & Filter Discovery (Exhibited p0_discover_advice_bounded.c: Stage D4 k=4..11 MAJ-pivot/Paar filter+ru4 search + D3 W11 + D1 MNS13 + D2 8-word L2, CAP_DISC_STEPS = 2^{42}, ab=15, nm -u empty)|preproc_advice_disc_nonmem (50,099) + preproc_advice_disc_mem (store[64, ab=15] = 100,821,131) + preproc_wasm_ctrl_call_ret (288g G.BR)|<= (2^{42}+1)*350 non-mem, <= (2^{42}+1)*96 mem|(2^{42}+1)*1,024 non-mem + (2^{42}+1)*256 mem (113,740,127,838,425,486,677,760 gates)|>= 2.6x ops|
|Startup + Epilogue (ADV_MEM[6] read, NLANE_BIT_0..7 init, P0b prologue/epilogue, FOUND store_u256_be out_m0/m1 stores)|preproc_det_nonmem_ops (50,099) + preproc_det_mem_ops (store[64, ab=15] = 100,821,131) + preproc_wasm_ctrl_call_ret (288g G.BR)|<= 51,500 total ops (non-mem + mem combined)|2^{20} billed to BOTH non-mem AND mem|> 20x ops|
|P0a Live phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured 104,339,392)|preproc_det_nonmem_ops + preproc_det_mem_ops + preproc_wasm_ctrl_call_ret (288g G.BR)|Static <= 4.50e12 = 2^{42.03} total primitives (Appendix G.DET)|2^{44} billed to BOTH non-mem AND mem|3.91x ops|
|P0b Pure-SSA Register-Only SFS Cert (<= 9*2^{78} draws, <= 9*2^{74} passes; 0 pointers/arrays in loop)|preproc_p0b_ctrl_u256, preproc_p0b_u32_ops, preproc_wasm_ctrl_call_ret (1+9*2^{78}+3*9*2^{74} at 288g G.BR), target_compressions, owr_rand256|5*9*2^{78}+151*9*2^{74} ctrl/256b, 7*9*2^{78}+185*9*2^{74} u32, 9*2^{75}+2 H39, 9*2^{78} rand256|288*9*2^{74} cbranch256, 640*9*2^{74} add32, 9*2^{75}+2 H39, 9*2^{78} rand256|>= 1.2x|
|P1 Dynamic HI19 + ALL8 (3 passes over 2^{24} ~R2_MASK_R)|preproc_det_nonmem_ops + preproc_det_mem_ops + preproc_wasm_ctrl_call_ret (288g G.BR)|Static <= 1.44e12 = 2^{40.39} total primitives (Appendix G.DET)|2^{42} billed to BOTH non-mem AND mem|3.05x ops|
|P2 Dynamic Top-3 F0 + 12 Fixed K4_Q_11 Blocks (3 cosets x 4 blocks)|preproc_det_nonmem_ops + preproc_det_mem_ops + preproc_wasm_ctrl_call_ret (288g G.BR)|Static <= 1.49e11 = 2^{37.12} total primitives (Appendix G.DET)|2^{40} billed to BOTH non-mem AND mem|7.38x ops|
|Outer Loop (win < G_WIN_256)|owr_add256, owr_uorder256, owr_cbranch256|G_WIN, G_WIN+1, G_WIN+2|Exact (1,532 cbranch256)|Exact|
|Online P4 (S0a..S11, CAP+1 at all 17 caps + algebraic A0/S15_LANE + abort unwind, 0 addr-mem)|All 36 online owr_* / int* categories (Section 5.2)|CAP+1 covers <=1 rejecting attempt + prefix + unwind|B_win_nonH = 70,179,323,282 (incl. narrow ctrl + call/ret)|Exact (0 undercounts)|
|Online Narrow Branches, Joins & Calls|wasm_branch_if (96g), wasm_branch_join_ret (96g), wasm_call_overhead (192g) (32b G.BR)|50,353,377 br_if, 18,104,878 br/ret, 1,112,382 call / win (incl. CAP+1 + unwind)|(50,353,377+18,104,878)*96 + 1,112,382*192|Exact (G.BR + objdump)|
|Online Target Compressions H_win|target_compressions (N = 67,133)|49,152 + 2*(192+224+1) = 49,986|49,986 / win|>= +2 over exact|

### G.BR Exhibited 32-Bit PC Control Circuits (Online 96g/192g & Offline preproc_wasm_ctrl_call_ret 288g)

**Non-Recursive Fixed-Register Control Architecture (P4):** The compiled .text section is 360,182 B < 2^{19} = 524,288 B, so every instruction address fits in 19 bits (32-bit program counter PC[0..31] has 8,000x headroom; upper 32 bits of any 64-bit address are constant 0 = 0 gates). `r39_v51_freestanding.c` (.text=360,182 B < 2^{19}, 42 non-recursive funcs: 13 P4 + 29 offline/P0b, zero indirect jumps, 172 B fixed LR_f[0..31] in 20,029 B slack) AND `p0_discover_advice_bounded.c` (.text=31,833 B < 2^{15}, 58 non-recursive funcs, zero LIFO/indirect jumps, 232 B fixed LR_f[0..31] in 57,526 B slack) use direct 32b PC calls/rets only. Each online callee owns fixed LR_f[0..31] (52 B) and disjoint fixed scalar/vector registers (argument/return register transfers use 0-gate fixed wiring per pareto/ADDRESSED_MEMORY.md, with ZERO dynamic call-stack memory access). Over the official 2-input Boolean gate basis (1 per AND/XOR/OR; free NOT, constants, fixed wiring, fanout):
1. **Exhibited Circuit wasm_branch_if (96g exact at 32b PC[0..31]; 57g at 19b PC; billed 96g):** Given 1-bit condition c (from a separately charged narrow compare/bit-op) and target/fallthrough addresses T, F: for j = 0..w-1: d_j = T_j ^ F_j; m_j = c & d_j; PC'_j = F_j ^ m_j. Exact gate count: 3w (32 x 3 = 96 <= 192 gates for 32-bit PC; 64 x 3 = 192 gates for full 64-bit PC, identical to integer_caps_by_width.select[64] = 192).
2. **Exhibited Circuit wasm_branch_join_ret (96g exact at 32b PC[0..31]; 57g at 19b PC; billed 96g):** Given 1-bit step-enable en and either fixed target T (join/backedge/continue/break) or fixed callee link register LR_f (return): for j = 0..w-1: d_j = src_j ^ PC_j; m_j = en & d_j; PC'_j = PC_j ^ m_j. Exact gate count: 3w (96 <= 192 gates for 32-bit PC; 192 gates for 64-bit PC; zero dynamic stack reads!).
3. **Exhibited Circuit wasm_call_overhead (192g exact at 32b PC + LR_f; 114g <= 192g at 19b PC; billed 192g):** Calling non-recursive callee f with compile-time fixed 32-bit return address R[0..31] and entry address E_f[0..31] (gated by en):
   - Link-register save (LR_f <- R): for j = 0..31: a_j = R_j ^ LR_{f,j}; b_j = en & a_j; LR'_{f,j} = LR_{f,j} ^ b_j = **32 x 3 = 96 Boolean gates** (57 gates at 19-bit PC!).
   - Callee-entry load (PC <- E_f): for j = 0..31: c_j = E_{f,j} ^ PC_j; d_j = en & c_j; PC'_j = PC_j ^ d_j = **32 x 3 = 96 Boolean gates** (57 gates at 19-bit PC!).
   - **Total exhibited circuit = 96 + 96 = 192 Boolean gates exact** (114 <= 192 at 19-bit PC; callee body charged separately; 0-gate fixed-register argument/return wiring).
4. **Zero 256-Bit Narrow Branches & Zero Online Addressed Memory:** Every branch_if in P4 tests a 1-bit wire (u256_nz uses 3x int64.or + int64.not_equal; win < G_WIN_256 and P0b stay at conditional-branch256 = 1,532). All hot helpers (including ru4_scalar_11chk_v51 & pick16_b) are ALWAYS_INLINE (0 call in objdump -d); all 13 NOINLINE online callees charge 192g call + 96g ret. **preproc_wasm_ctrl_call_ret** bills ALL offline calls (192g), returns (96g), and narrow PC muxes (96g <= 288g) at **288g/slot** across DET_COUNT (23,089,745,231,872), discovery ((2^{42}+1)*1024), and 1+3*9*2^{74} P0b calls+rets (`phase_P0b_certify`, `p0b_bwd8_reg`, `2x compress39_reg`; excluding the `9*2^78` rand256 draw slots that Table 5.2 adds) = **146,884,488,386,863,984,036,577,568g**. Static inspection confirms ZERO [, ], ->, *, and ZERO variable shifts in P0b (L827..L860) and P4 (L1042..L2452), with unconditional fixed-destination shift-register writes on CV_SLOT_0..7, CV_B0_0..7 and muxed writes on OUTBUF_0..7 (pareto/ADDRESSED_MEMORY.md).

### G.3 Declarative Exact-Arithmetic Reference Summary (Decimal Precision 80)

|Quantity|Exact Closed-Form Definition|Exact Evaluated Value|
|-|---|-|
|D_DENOM / N_COMP|Canonical collision-gates-v3 SHA-256 R=39 denominator / numerator|D = 59,073, N = 67,133|
|win_nonH / H_win / B_win|sum_{s in S0a..S11} mult(s) * gates(s) + on_mux; 49,152 + 2*417|70,748,781,810 ; 49,986 ; **74,524,937,951 (incl. stack 420,442,176)**|
|Online narrow ctrl / calls|win_br_if (96g), win_br_join_ret (96g), win_call_overhead (192g)|50,353,377 / 18,104,878 / 1,112,382|
|DET_COUNT|2^{44} + 2^{42} + 2^{40} + 2^{20} (billed to BOTH non-mem AND addressed_memory_caps)|23,089,745,231,872|
|preproc_det_nonmem_ops|DET_COUNT * 50,099 (signed_divide[64])|1,156,773,146,371,555,328 gates|
|preproc_det_mem_ops|DET_COUNT * 100,821,131 (addressed_memory_caps.store[64, ab=15])|2,327,934,228,779,192,287,232 gates|
|B_preproc_p0b|(288 * 9*2^{74}) * 1,532 + (640 * 9*2^{74}) * 154 + (9*2^{75} + 2) * 67,133|114,590,640,558,471,170,368,682,986,618 gates|
|preproc_advice_disc_nonmem|(2^{42} + 1) * 1,024 * 50,099 (signed_divide[64], p0_discover_advice_bounded.c, G.ADV)|225,625,837,731,685,780,480 gates|
|preproc_advice_disc_mem|(2^{42} + 1) * 256 * 100,821,131 (store[64, ab=15], p0_discover_advice_bounded.c, G.ADV)|113,514,502,000,693,800,897,280 gates|
|B_preproc & prep_log2|B_preproc_det + B_p0b + B_disc + preproc_wasm_ctrl_call_ret + off_mux|122,336,873,260,310,707,781,649,690,790 (80.776562800265 bits)|
|Primary 1-per-CV S_LB & ded|Z_LB * p_tail_T2b^(36) = 312.15 * 3,701,071,975,710,601,917 / 2^{137} ; C(49152,2)*(0.05*2^{-60})^2 = 2.2719e-30 < 2^{-94}|S_LB = 6.631037e-21, ded = 2^{-94}|
|Primary 1-per-CV G_WIN|ceil(0.4960 / (S_LB - 2^{-94}))|**74,799,761,907,615,814,849**|
|B_total & time_log2|B_preproc + (1,021 + 2*1,532) + G_WIN * (B_win_41 + on_mux(227,377,152) + stack(420,442,176) + 3,827)|5,696,784,488,174,952,703,749,679,129,274 ; **86.317779415990**|
|Fresh-coin Pr_coins[success \| H]|(1 - 7.297e-4) * (1 - exp(-0.4960)) (and 1 - exp(-0.4960) - 0.001)|**0.390753 > 0.39** (0.390038 > 0.39 w/ eps_prep)|
|Total Peak Memory (<= 1 MiB)|1,025,403 (all ELF sections incl. .eh_frame) + 2,888 (peak stack + align) + 256 (caller outputs)|**1,028,547 B (20,029 B headroom)**|

### G.DET Complete Loop-by-Loop Static Primitive Extraction for preproc_det_nonmem_ops & preproc_det_mem_ops (DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20})

1. **Dual-Category Strict Dominance (collision-gates-v3):** Every single statement across startup_init_advice_and_lanes (L443-L454), phase_P0a_find_core (L643-L812), phase_P1_P2_build_k4 (L905-L1029), the one-time phase_P0b_certify prologue/epilogue (L815-L828, L843-L847), and the terminal FOUND epilogue (store_u32_be/store_u256_be, L2453-L2461) consists exclusively of 8/16/32/64-bit integer/control ops (EVERY non-memory op cap <= int64.multiply = 23,878 < 50,099 = signed_divide[64], ZERO floating-point, ZERO bulk memory -fno-builtin) and memory loads/stores strictly within the flat linear address domain [0, 1,010,828) subset [0, 1,048,576) (2^{15} x 32-byte words, address_bits = 15, explicit byte-to-word index mapping word_idx = addr >> 5 in [0, 32,768); _Static_assert(sizeof(off_scratch_u) <= 32768u * 32u)). Every offline u256_t access (ADV_MEM, nb[8], a2b[11]/Db[12]) lowers into 4 constituent 64-bit load/store[width=64] operations (< 2,000 ops total, absorbed inside the 2^{20} Startup/Epilogue and 2^{40} P2 margins), and the 256 big-endian byte stores in store_u256_be lower to store[width=8, ab=15], while all address arithmetic, alignment, masking/merge, and control overhead is charged under preproc_det_nonmem_ops. Because addressed_memory_caps.store[width=64, address_bits=15] = 100,821,131 strictly dominates load_unsigned, load_signed, store (width in {8,16,32,64}) AND read/write (width in 1..256) at address_bits = 15, billing the **entire** total static primitive bound DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872 to **BOTH** preproc_det_nonmem_ops (50,099g) **AND** preproc_det_mem_ops (100,821,131g) guarantees >= 3.05x count and >= 1.00x cap dominance on all offline integer/mem ops; offline calls/rets/PC muxes are billed at 288g/slot in preproc_wasm_ctrl_call_ret (DET_COUNT x 288 = 6,649,846,626,779,136g, G.BR)!
2. **Phase P0a (L471-L812, CAP_P0A_OPS = 2^{30}): Static + Watchdog Bound <= 4.50e12 = 2^{42.03} < 2^{44} (3.91x Margin):**
   - Setup (L646-L693), outer (ai, i13) (<= 1.37e8), watchdogged i12 -> j13 -> ie (<= 2^{42} = 4.398e12), p0a_score_hi19 (<= 2^{36}), p0a_solve_step_w (<= 2^{34}), i17 (<= 2^{34}), post-search W9/W11/W10 + p0a_verify_19 (w8_test < 65536u statically bounded at L605): **Grand P0a Sum <= 4.50e12 = 2^{42.03} < 2^{44}** (3.91x margin; live runtime 0.012 s, P0A_OPS = 104,339,392).
3. **Phase P1 (L905-L952): Static Worst-Case Bound <= 1.44e12 = 2^{40.39} < 2^{42} (3.05x Margin):**
   - R2_MASK_R = 0x18b81020 (popcount = 8) -> fm = ~R2_MASK_R has exact popcount = 24 (2^{24} iters/pass); Pass 1 (<= 2.47e10), Pass 2 (<= 1.40e12), Pass 3 (<= 1.29e10, explicit if (scr->sc[si] < 16u) at L948). **Grand P1 Sum <= 1.44e12 < 2^{42}**.
4. **Phase P2 (L953-L1028): Static Worst-Case Bound <= 1.49e11 = 2^{37.12} < 2^{40} (7.38x Margin):**
   - sum scr->sc[si] <= 4,096 enforced at L948; P2a mode probe (<= 6.88e10) + 135 DP scores (<= 2.73e10) + 3-coset forward DP (<= 5.16e10) + 3 insertion sorts (<= 1.14e9) + 12-block commit (< 2.0e6). **Grand P2 Sum <= 1.49e11 < 2^{40}** (ZERO Phase P3!).
5. **Startup & Epilogue (L443-L454, L815-L828, L843-L847, L2453-L2461): Static Worst-Case Bound <= 51,500 << 2^{20} (> 20x Margin).**
6. **Combined Offline Deterministic Cost:** B_preproc_det_nonmem + B_preproc_det_mem (+ DET_COUNT*288 ctrl in preproc_wasm_ctrl_call_ret) = 2,335,740,848,552,342,978,560 gates (0.000001% of B_preproc, 0.00000004% of B_total).

### G.STK Path-Invariant Static Stack Remapping & Output-Pointer Muxes (gcc-13 objdump CFG Proof)
Re-derived with gcc-13 (Ubuntu 13.4.0) and `04032871`'s flags `-ffreestanding -Os -mavx2 -fno-builtin -fstack-usage`: `04032871`'s source reproduces its stated raw `.text` SHA-256 `d2f2f687191607d3ab175f556f76bc1f439acee9a4b4a4e9b9b814abc10e60ee`, and this filing's Section 4.2 source (L109) compiled the same way gives a `.text` of equal length (360,182 B), SHA-256 `14ff472092ed0559b25bd08d2c7181edf05e22294fab95f9259da7c3efcac473` that differs from it in exactly 11 bytes, all immediate operands of three instructions (two `cmpq` in `phase_P0b_certify`: `0x3ffff -> 0x23fff` and `0x8000 -> 0x4800`; one `movabs` in `find_sha256_r39_collision`: the `G_WIN` limb), with an identical instruction sequence, identical `size` (text 362,230/data 192/bss 662,940) and identical `-fstack-usage` for all 38 functions. Hence `04032871`'s stack-write, push and call inventory (G.STK, G.STK.3, `am_online_stack_fixed`) applies to this source unchanged. `04032871` audited its object over full `objdump -dr` CFG across ALL **13** NOINLINE online functions (`compress39_cv_reg`, `push_s1_all8`, `s2_prefix_4blk`, `eval_stage2_4s_fast_4blk` inlined; leaf `roll_bp_limbs`) (tracing every branch, `call`, and tail-`jmp`). **(R1) CFG-Proved Unique Path-Invariant `%rsp` & Static Bit-Wire Stack Addressing:** Online execution forms a **strict single-depth call tree** from `run_r39_v51_online_window` (`RSP_0`): `compress39_cv_reg` (`void`, inlined writes fixed global `C39_CV_OUT`), `s1_v5_8blk`, `flush_batch_v51`, leaf `roll_bp_limbs` (0 tail-jmps), `s15_filter_256` & `drain_limb_64`, `handle_true_claw`, `s2_prefix_4blk`/`eval_stage2_4s_fast_4blk` inlined + `eval_stage2_2s_*` & `process_s2_stream_v51`, `stage3_check_y`, `test_verified_good_pair`, and `compress39_ver_reg` (`void`, writes fixed global `C39_VER_OUT`; `compress39_reg` is **offline P0b only**). Every `%rsp` mutation is immediate/prologue-fixed and every function enters at **ONE path-invariant offset `Entry %rsp = RSP_0 - E_f`**, so all **63** `D(%rsp|%rbp)` operands resolve to fixed static addresses across **7** 32-B words (`0` indexed ops). Complete `from_entry_complete_global_bounded` conditional explicit writes + `push` + `call` return writes (`am_online_stack_fixed = 420,442,176`g/win) are charged in G.STK.3. **(R2)** All **33,907** `D(%rip)` ops are fixed globals. **(R3)** Only **67** computed-ptr ops exist (`sret`/`lea`/`save`). **(R4)** `0` indexed ops. **(`wasm_sret_outptr_mux`, `771*k` g/call):** `k=3` `rand256` (`2,313g` x `G_WIN*98,304+9*2^78`) + offline P0b `k=2` `compress39_reg` (`1,542g` x `9*2^75+2`) = `G_WIN*227,377,152 + 6,815,848,213,123,553,372,670,004,236` (`compress39_cv_reg` and `compress39_ver_reg` are `void` with `0` `sret` muxes).

|Online function|Frame B|Entry %rsp|Abs [RSP_0-hi..lo]|Stack ops|32-B words|rip ops|Ptr ops|
|:---|---:|---:|:---|---:|---:|---:|---:|
|s15_filter_256|8|RSP_0-144|[0..0]|0|0|4,995|0|
|eval_stage2_4s_fast_4blk (inlined)|0|RSP_0-0|[0..0]|0|0|0|0|
|eval_stage2_2s_fast_half_4blk|8|RSP_0-200|[0..0]|0|0|3,089|0|
|eval_stage2_2s_slow_half_4blk|8|RSP_0-200|[0..0]|0|0|1,878|0|
|s1_v5_8blk|8|RSP_0-104|[0..0]|0|0|1,953|0|
|s2_prefix_4blk (inlined)|0|RSP_0-0|[0..0]|0|0|0|0|
|drain_limb_64|16|RSP_0-144|[0..0]|0|0|7,008|0|
|flush_batch_v51|32|RSP_0-104|[0..0]|0|0|2,628|0|
|roll_bp_limbs|8|RSP_0-104|[0..0]|0|0|280|0|
|process_s2_stream_v51|16|RSP_0-200|[0..0]|0|0|947|0|
|handle_true_claw|32|RSP_0-160|[0..0]|0|0|7,718|0|
|stage3_check_y|16|RSP_0-216|[0..0]|0|0|744|0|
|test_verified_good_pair|192|RSP_0-232|[-416..-304]|45|4|445|0|
|compress39_ver_reg|64|RSP_0-432|[-528..-504]|17|2|186|0|
|run_r39_v51_online_window|96|RSP_0-0|[-96..-96]|1|1|2,036|67|
|compress39_cv_reg & push_s1_all8 (inlined)|0|RSP_0-0|[0..0]|0|0|0|0|
|**Total (13 NOINLINE + 4 inlined)**|--|13/13 unique|--|**63**|**7**|**33,907**|**67**|

### G.STK.2 Exhibited 771*k Destination-Selection & Enabled-Update Boolean Circuits (`wasm_sret_outptr_mux`)

All shared-callee 256-bit destination selection and update muxes operate over the official 2-input Boolean gate basis of `G.BR` (`L3339`: `1` gate per `AND`/`XOR`/`OR`; free `NOT`, constants, fixed fanout, and static bit wiring) with `0` dynamic addresses:
1. **Closed Static Destination Set Inventory (Call-Site Partition, Compiler Non-Merged):**
   - `compress39_cv_reg` (`void`, `k = 0` mux): single fixed global output `C39_CV_OUT` (`0` mux gates, called only inside `run_r39_v51_online_window`).
   - `compress39_ver_reg` (`void`, `k = 0` mux): single fixed global output `C39_VER_OUT` (`0` mux gates, called only inside `test_verified_good_pair`).
   - `compress39_reg` (`k = 2` offline P0b call sites `L852`, `9*2^{75}+2` calls): both call sites write fixed global `P0B_H_OUT` (`1` physical bank; conservatively priced at `k = 2` = `1,542`g/call).
   - `independent_uniform_random256` (`k = 3`, `G_WIN * 98,304 + 9*2^{78}` calls): `3` fixed 256-bit destinations `r` (offline P0b `L841`), `C39_CV_IN0` (fixed `.bss` global), `C39_CV_IN1` (fixed `.bss` global).
2. **Enabled 256-Bit Destination Register Update (`768` gates per destination `s in {0..k-1}`):** Given callee `f`'s 256-bit output bus `RET_{f,0..255}` and decoded 1-bit destination write-enable `en_s`, for `b = 0..255`: `d_{s,b} = RET_{f,b} ^ D_{f,s,b}`; `m_{s,b} = en_s & d_{s,b}`; `D'_{f,s,b} = D_{f,s,b} ^ m_{s,b}` (`2` XOR + `1` AND = `3` gates/bit x `256` bits = `768` Boolean gates per destination; `768 * k` gates across all `k` destinations; holds `D_{f,s}` unchanged when `en_s = 0`).
3. **Exhibited Destination-Selection Latch & Return-Decode Gate Equations (`{0, 4, 9}` ctrl gates + `768*k` update gates `<= 771*k`):** Call-entry step-enables `c_0..c_{k-1}` (mutually exclusive call sites from `G.BR`) and return step-enable `ret_f` drive selector flip-flops in the `20,029 B` hardware memory slack:
   - **`k = 0` (`compress39_cv_reg`, `compress39_ver_reg` `void`):** outputs write fixed globals `C39_CV_OUT` / `C39_VER_OUT` directly (`0` selector FFs, `0` mux gates).
   - **`k = 2` (offline P0b `compress39_reg`):** `1`-bit selector flip-flop `B_0`. Call-entry latch update: `keep_0 = (~c_0) & B_0` (`1` AND), `B'_0 = c_1 | keep_0` (`1` OR) -> `c_0=1 => 0`, `c_1=1 => 1`, `c_0=c_1=0 => B_0` (`2` gates). Return decode: `en_0 = ret_f & (~B_0)` (`1` AND), `en_1 = ret_f & B_0` (`1` AND) (`2` gates). Total: `2 + 2 + 2*768` = **`1,540 <= 1,542 = 771 * 2` Boolean gates** (`2`g slack; `1,542` exact even if `~c_0 = 1^c_0`, `~B_0 = 1^B_0` count as XORs).
   - **`k = 3` (`independent_uniform_random256`):** `2`-bit hierarchical binary-tree selector flip-flops `(B_0, B_1)` (`s=0: B_0=0`; `s=1: (1,0)`; `s=2: (1,1)`). Call-entry update: `c_{12} = c_1 | c_2` (`1` OR), `keep_0 = (~c_0) & B_0` (`1` AND), `B'_0 = c_{12} | keep_0` (`1` OR), `keep_1 = (~c_1) & B_1` (`1` AND), `B'_1 = c_2 | keep_1` (`1` OR) (`5` gates; `c_0=1` clears `B_0=0` masking `B_1`, `c_1=1 -> (1,0)`, `c_2=1 -> (1,1)`, `(0,0,0) -> hold`). Return decode: `en_0 = ret_f & (~B_0)` (`1` AND), `r_{12} = ret_f & B_0` (`1` AND), `en_1 = r_{12} & (~B_1)` (`1` AND), `en_2 = r_{12} & B_1` (`1` AND) (`4` gates). Total: `5 + 4 + 3*768` = **`2,313 <= 2,313 = 771 * 3` Boolean gates exact** (if atomic external `independent_uniform_random256` drives `en_s = c_s` directly without a return latch, `0 + 3*768 = 2,304 <= 2,313`g).

### G.STK.3 Exhibited From-Entry Complete Global-Bounded Conditional Stack-Write & Call-Frame Ledger (`am_online_stack_fixed`)

Every dynamic stack write, `push`, and `call` return-address write in the compiled `gcc-13 -ffreestanding -Os -mavx2 -fno-builtin` object (`04032871`'s `r39_v51_engine.c` `209,208` B SHA-256 `2ab08391...`, `engine_v51.o` `d62a5524...`, raw `.text` `d2f2f687...`, as stated by `04032871`; it applies to the Section 4.2 source of this filing by the re-derivation at the head of G.STK) is inventoried and priced at `3w` gates per conditional `w`-bit explicit write (`D' = D ^ (en & (D ^ val))`, matching G.STK.2), `192g` (`3*64`) per bounded `push`, and `192g` per bounded `call` return-address write (`1,112,382 * 192 = 213,577,344`g/win). Because `s1_v5_8blk`, `s15_filter_256`, `s2_prefix_4blk`, `eval_stage2_*`, `flush_batch_v51`, and leaf `roll_bp_limbs` operate via fixed `.bss` globals (`BP_*`, `S15_*`, `V*`, `B*`, `CUR_B*`, `PK_*`) instead of local `%ymm` stack spills, conditional from-entry explicit writes total `24` sites (`1728` bits = `39,911,232`g/win) (`0` `fe_bits` in `s15_filter_256`, `flush_batch_v51`, `roll_bp_limbs`, `handle_true_claw` [push `3->1` w/ inlined Stage-2 prefix/4s], `process_s2_stream_v51`, `stage3_check_y`, `drain_limb_64`, `s1_v5_8blk`, `eval_stage2_2s_*`, and `1` (`256`b) `%ymm` spill site in `run_r39_v51_online_window` priced in full). Child-function activation (`conditional_from_entry`) propagates strictly down the 13-function tree (`run_r39_v51_online_window`), and true CFG cycles (`cyclic_nodes` reachability) apply ledger caps `TRIP_CAPS` & `GLOBAL_CYCLE_CAPS` (`eval_stage2_2s_slow_half_4blk` `u14` cap `3`, `drain_limb_64` `S3c+S4b = 2,363,264`, `process_s2_stream_v51` `S7a+S8 = 552,844`, `stage3_check_y` `198,680`, `run_r39_v51_online_window` `49,153`). Total **`am_online_stack_fixed = G_WIN * 420,442,176`** (`39,911,232` explicit + `166,953,600` push + `213,577,344` call = `420,442,176`g/win).

|Online function|Calls/win|fe_sites|fe_bits|push_all|push_loop|fe_gb (g/win)|push_gb (g/win)|
|-:|-:|-:|-:|-:|-:|-:|-:|
|s15_filter_256|36,879|0|0|0|0|0|0|
|eval_stage2_4s_fast_4blk (inlined)|0|0|0|0|0|0|0|
|eval_stage2_2s_fast_half_4blk|25,220|0|0|0|0|0|0|
|eval_stage2_2s_slow_half_4blk|2,642|0|0|0|0|0|0|
|s1_v5_8blk|49,152|0|0|0|0|0|0|
|s2_prefix_4blk (inlined)|0|0|0|0|0|0|0|
|drain_limb_64|147,516|0|0|1|0|0|28,323,072|
|flush_batch_v51|12,293|0|0|1|0|0|2,360,256|
|roll_bp_limbs|36,879|0|0|0|0|0|0|
|process_s2_stream_v51|260,228|0|0|1|0|0|49,963,776|
|handle_true_claw|149,385|0|0|1|0|0|28,681,920|
|stage3_check_y|292,616|0|0|1|0|0|56,182,272|
|test_verified_good_pair|417|19|1216|6|0|1,521,216|480,384|
|compress39_ver_reg|834|4|256|6|0|640,512|960,768|
|run_r39_v51_online_window|1|1|256|6|0|37,749,504|1,152|
|compress39_cv_reg & push_s1_all8 (inlined)|0|0|0|0|0|0|0|
|**Total (`am_online_stack_fixed`, + `call_gb = 213,577,344`)**|**1,014,062**|**24**|**1728**|**23**|**0**|**39,911,232**|**166,953,600** (= **420,442,176** g/win)|
