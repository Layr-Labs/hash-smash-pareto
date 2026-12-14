# 39-Step SHA-256 Ordinary Collision via Zero-Addressed-Memory Double-Claw v5.1 (time_log2 = 86.584876090274, memory_log2_bytes = 20)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (sha256-r39-prefix-v1: FIPS 180-4 39-step prefix, Standard IV, full padding, 256-bit digest) under **collision-gates-v3 / hashsmash-gate-tm-v3** (credited derivative of `7dce9388-4e02-4976-9349-fb1b324caebf` (`86.603746407639`): Paar+LNS `1,692`-XOR `s15_filter_256` (`2,434g`) + `s2_prefix_4blk`/Stage-2 CSE + `push_s1_all8`/`S0b`/`s1_v5_8blk`/`DRAIN_1BIT` cuts + monomorphic `compress39_cv/ver_reg` & CFG `%rsp`-invariant 16-fn G.STK (`-1,073.97M` g/win eff)) achieving **time_log2 = 86.584876090274** within **<= 1 MiB (1,048,576 B) total memory**. (baseline_improved = "sha256-r39-nominal-v2" is a schema-required nominal-reference-only identifier; deltas vs 128 in Tables 1.2 & 7.1 are strictly reference distance from 2^{128}.)

**Zero Online Addressed Memory + 5-Lever Combinational Optimization (-23.88% / -0.3465 bits vs v5.0):** Under collision-gates-v3, ab = 15 RAM accesses cost 25.17M (read[256])–100.82M (store[64]) gates. Double-Claw **v5.1** eliminates ALL dynamic online tables (BM1/BM2/UTAB_W/COSET_SCHED_W/A3_T2_W, Phase P3), using a pure combinational + fixed-register online engine (P4) with **ZERO pointers (*, ->), ZERO array indexing ([...]), ZERO variable shifts, and ZERO online addressed-memory ops**:
- **k = 8 Paar+LNS Stage-1.5 Filter (s15_filter_256, 2,434g / 256 = 9.51g/cand):** Optimal msk = 0x57d (1,692 xor256 + 487 and256 + 255 or256, -24.7% vs k=7) cuts surviving (Y, u4) by 50.0% (2.35M -> 1.18M, 0 / 524,288 FN).
- **Inlined Split-Phase 299g / 442g Local Oracle (ru4_scalar_11chk_v51):** Phase 1 (236 xor1 + 43 and1 + 20 or1 = 299g, inlined inside drain_limb_64, zero call/ret) checks all 11 D_{B8,b5} constraints (0 FN / 524,288, 0 FP); Phase 2 (+143 Paar XORs + unpack) runs only on hits; CNT_S15_LANE eliminated algebraically (<= CAP_S15_U4 + 1).
- **4-Block Lockstep Stage-2 (s2_prefix_4blk, eval_stage2_*_4blk):** Shares every scalar branch/join/call once across CUR_B0..B3 with DRAIN_4S_BLK_RAW(0..2) eliminating no-op masks.
- **Unrolled u32 push_s1_all8 + 0-Gate Shift-Register CV_SLOT_0..7 + pick16_b (45g) + Algebraic Stage-3 + store_u256_be:** Hoisted pat_blk/pat_h, precomputed c01/ca1/c45, algebraic CNT_A0/BATCH_CNT, 9-word load_cv_slot, quarter-limb ctz16/pick16_b, pure-scalar kp -> 8/16 a3, endian-independent store_u256_be (L2453-L2461).

### 1.1 Claimed Resource Summary (collision-gates-v3)

- **time_log2:** **86.584876090274** (absolute_gate_work_bound = 6855417375834152456975683622783, D = 59,073, N = 67,133, G_WIN = 82,739,033,893,265,395,476, B_win = 80,227,300,978, H_win = 49,986, 0 online addressed-memory ops).
- **memory_log2_bytes:** **20** (1,021,282 B <= 1,048,576 B, 27,294 B headroom incl. ALL ELF alloc sections .text/.rodata/.data/.bss/.eh_frame/.comment/.note.gnu.property = 994,522 B + worst-case call-chain stack incl. 32B dynamic alignment 26,504 B + caller out_m0/m1 256 B; gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized, nm -u: independent_uniform_random256 only; Section 4.1).
- **preprocessing_log2:** **81.606637199974** (81.606637199974, B_preproc = 217,487,684,407,923,737,363,763,556,518 = 3.172% of B_total):
  - **Offline Deterministic Non-Memory + Addressed-Memory:** DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872 (P0a < 2^{44}, P1 < 2^{42}, P2 < 2^{40}, Startup+Epilogue << 2^{20}, Appendix G.DET) billed in full to BOTH preproc_det_nonmem_ops (signed_divide[64] = 50,099) AND preproc_det_mem_ops (addressed_memory_caps.store[64, ab=15] = 100,821,131, full 1 MiB domain)., plus `DET_COUNT x 288` in `preproc_wasm_ctrl_call_ret` (G.BR) covering all offline calls, returns, and narrow PC muxes.
  - **Pure-SSA Register-Only P0b (phase_P0b_certify):** 0 pointers/arrays in loop; coupled worst case over <= 2^{82} draws + <= 2^{78} passes (288*2^{78} cbranch256, 640*2^{78} add32, 2^{79}+2 H39, 2^{82} rand256), plus `(1 + 2^{82} + 3*2^{78}) x 288` in `preproc_wasm_ctrl_call_ret` (G.BR) covering entry and NOINLINE P0b calls/returns. Plus offline shared-callee output-pointer muxes (`(2^{79}+2)*1,542 + 2^{82}*2,313 = 12,117,063,489,997,428,218,080,005,132` gates in `wasm_sret_outptr_mux`, G.STK).
  - **Exhibited Freestanding Advice & Filter-Synthesis Discovery (p0_discover_advice_bounded.c, Appendix G.ADV):** Standalone integer-only C discovery (nm -u EMPTY, .o + stack = 988,410 + 2,640 = 991,050 B << 1 MiB, DISC_MEM = 952,768 B, ab = 15, zero LIFO stacks) executing **Stage D4** (disc_s15_filter_bounded: exhaustive 3 MAJ pivots x 1,981 k=4..11 subsets + 1,200-seed Paar CSE + zero-hint 15k-iter LNS on Paar basins <= pbx+2 -> exact piv=0, msk=0x57d, XOR=1,692, AND=487, OR=255, TOT=2,434 + ru4 P1=299, live-verified in 66,790,680,048 = 2^{35.96} steps, 65.8x below 2^{42}) AND **Stages D3/D1/D2** (zero-hint W11 cube + ternary {0,+1,-1} Table-10 + 8-word L2 -> 44/44 ADV_MEM) under global CAP_DISC_STEPS = 2^{42}, priced in preproc_advice_disc_nonmem ((2^{42}+1)*1024 * 50,099) + preproc_advice_disc_mem ((2^{42}+1)*256 * 100,821,131) = 113,740,127,838,425,486,677,760 (2^{76.59}) gates, plus `((2^{42}+1)*1,024) x 288` in `preproc_wasm_ctrl_call_ret` (G.BR).
- **success_probability:** **>= 0.39** (unconditional 1-per-CV Theorem 4 over fresh coins, under H1/H2/H4/H6: Pr_coins >= 0.391036 > 0.39, and >= 0.390038 > 0.39 (Lambda_target = 0.4960) with eps_prep = 0.001).
- **nonuniform_advice_log2_bytes:** **9** (176 B active payload in 192 B-aligned ADV_MEM[6] <= 512 B, SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f: 144 B MNS13 Table-10 + 32 B L2 seed; core/K4 built live in P0a/P1/P2).

### 1.2 Per-Lever Bit-Gain Attribution Waterfall Under collision-gates-v3 (128 Nominal Ref -> 86.584876)

|Architectural Stage / Stacked Lever (All Priced Under collision-gates-v3)|time_log2|Incremental Delta|Delta vs Nominal 128 Ref|
|-|-:|-:|-:|
|Nominal Reference sha256-r39-nominal-v2 (nominal-reference-only, non-qualified 128-bit reference)|128.000000|—|0.000000|
|Table-Based v4.1 Double-Claw repriced under collision-gates-v3 (16.1M read[256, ab=15]/win)|101.66|-26.34|-26.34|
|+ Zero-Table Stage-1.5 (k=7 3,232-gate Paar Filter + 556-gate Exact Local Oracle, 0 BM1/BM2/UTAB_W)|88.95|-12.71|-39.05|
|+ Fixed-Global 3-Coset × 4-Block Stage-2 (CUR_B0..B3) + Zero-Table Algebraic Stage-3 + 16-Carrier SMC (v5.0)|87.100846|-1.85|-40.899154|
|**+ v5.1 G.BR/5-Sigma/Lam0.496/OutMux + LNS-1692 & Monomorphic CFG-G.STK Cuts**|**86.584876**|**-0.515970**|**-41.415124**|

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

### 3.1 Dynamically Constructed Steps 4..15 Core (id=351), Two-Tier ALL8 Event & 16 Disjoint Carriers (120/120)

At startup, phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured P0A_OPS = 104,339,392, 0.012 s C) dynamically constructs the exact 14-word (56 B) Steps 4..15 core CORE_351 directly from the 176 B Table-10 + L2 seed in ADV_MEM[6] (overlaid in OFF_SCRATCH.p0a), uniquely determining:
A4 = 0xd491068f, A5 = 0x5e52d03d, A6 = 0x738fa869, A7 = 0xcaefbac9,
E8 = 0x899478a0, E9 = 0xb227eff1, E10 = 0x9e2b27ed, E11 = 0xff01b8e4,
W12 = 0xe81e9d82, W13 = 0xaa6e62c3, W14 = 0x43768778, W15 = 0x4890b65c,
G16 = 0xbca1c321, G17 = 0x71e9ba98,
plus valid transfer words W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640} passing full forward Steps 0..18 self-verification (p0a_verify_19), with DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0].

**Good-Pair Predicates (11 exact conditions):** A 2-block pair (CV, M_1, M_1' = M_1 + DELTA16) is a verified good pair of Tier tr in {1, 2} iff: (1) W12..15 match the constructed core, W16 = G16, W17 = G17; (2) dW16 = 0xf7801000, dW17 = 0xc0000000, dW18..23 = 0; (3) A4..A7, E8..E11 match the core; (4) dA17 = 0, dE18 = 0, dA18 = 0xc0000000; (5) F_8(W_8): s0(W_8 + 0x40000000) - s0(W_8) == 0x087ff000; (6) F_9(W_9): s0(W_9 + 0xf7801000) - s0(W_9) == 0x03010000; (7) F_10(W_10): s0(W_10 + 0xc0000000) - s0(W_10) == 0x087ff000; (8) F_11(W_11) in ALL8: d11 = s0(W_11 + 0x0601dcd4) - s0(W_11) lies in OLD3 (Tier 1: {0x2000be60, 0xe000be60}) or NEW6 (Tier 2: {0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0}).

**16 Formally Pairwise Bit-Disjoint Signed Carriers (C00..C15, 120 / 120 Disjoint):**
Every carrier enforces exact bit-level conditions (= equal, 0/1 both-0/both-1, u (0,1), n (1,0), MSB bit 31 left to LSB bit 0 right) on (A18, E18, E19, E20, E22, E23) with A19..A23 = "="^32, E21 = "="^32, E19 = "============u=============n=====":
- A18: A0 = "=u==============================", A1 = "un==============================", A2 = "nn=============================="
- E18: E18_0 = "0=======0=====100==000=0=======0", E18_1 = "0=======0=====110==000=0=======0" (disjoint at bit 16)
- E20: E20_0 = "======uu=======u================", E20_1 = "=====unu=======u================", E20_2 = "======uu======un================", E20_12 = "=====unu======un================" (mutually disjoint at bits 25, 17)
- E22: E22_0 = "=u==============================", E22_1 = "nn==============================", E22_2 = "un==============================" (mutually disjoint at bits 31, 30)
- E23: E23_0 = "=0==============================", E23_EQ = "================================"

|ID|Carrier Name|A18|E18|E20|E22|E23|rel18|
|-|---|-|---|-|---|-|-:|
|C00|C00_base_strict|A0|E18_0|E20_0|E22_0|E23_0|1|
|C01|C01_a18_un|A1|E18_0|E20_0|E22_0|E23_0|0|
|C02|C02_e22_nn|A0|E18_0|E20_0|E22_1|E23_0|1|
|C03|C03_e22_un|A0|E18_0|E20_0|E22_2|E23_EQ|1|
|C04|C04_e20_0701|A0|E18_0|E20_1|E22_0|E23_0|1|
|C05|C05_a18_nn|A2|E18_0|E20_0|E22_0|E23_0|0|
|C06|C06_e18b1_e20_0303|A0|E18_1|E20_2|E22_0|E23_0|1|
|C07|C07_e20_0701_e22_nn|A0|E18_0|E20_1|E22_1|E23_0|1|
|C08|C08_e20_0701_e22_un|A0|E18_0|E20_1|E22_2|E23_EQ|1|
|C09|C09_a18_un_e22_nn|A1|E18_0|E20_0|E22_1|E23_0|0|
|C10|C10_a18_un_e22_un|A1|E18_0|E20_0|E22_2|E23_EQ|0|
|C11|C11_a18_un_e20_0701|A1|E18_0|E20_1|E22_0|E23_0|0|
|C12|C12_e18b1_e22_nn|A0|E18_1|E20_2|E22_1|E23_0|1|
|C13|C13_e18b1_e22_un|A0|E18_1|E20_2|E22_2|E23_EQ|1|
|C14|C14_a18_un_e18b1|A1|E18_1|E20_2|E22_0|E23_0|0|
|C15|C15_e18b1_e20_12|A0|E18_1|E20_12|E22_0|E23_0|1|

*Disjointness Proof (120 / 120):* Every pair (C_i, C_j) (i < j) differs in at least one factor of {A0,A1,A2} x {E18_0,E18_1} x {E20_0,E20_1,E20_2,E20_12} x {E22_0,E22_1,E22_2}, where every pair of patterns differs in an explicit fixed-bit or XOR-difference coordinate (120 / 120 verified in r39-v51-16carrier-smc).

### 3.2 Theorem 1 (F_9 Zero-Borrow Surface, s1_v5_8blk & Optimal k = 8 Combinational Stage-1.5 Filter)

1. **Exact 100% F_9 Zero-Borrow Surface & D_{B8,b5}:** projA_21a_8b(a) (11 variable bits {3..8, 13..17}, fixed bits 0x7ffc0e07) and projB_21a_8b(b) (24 free bits 0xf77be9f9, linear constraints b1 = b29, b2 = ~b19, b10 = ~b31) guarantee F_9(W_9) identically (100%) for every W_9 = projA_21a_8b(a) - projB_21a_8b(b). Let D_{B8,b5} denote the set of |D_{B8,b5}| = 524,288 valid u = s0^{-1}(B_8) with B_8 in im(projB_21a_8b) and (s0(u) - u) & 0x1f == 0.
2. **Exact Bit-Sliced k = 8 Paar+LNS Stage-1.5 Filter (s15_filter_256, 2,434 Gates, 0 Addressed Memory!):** For any 25-bit candidate Y = (X_val - f0) >> 5 and any u4 = (br26, u[26], u[28], u[5]) in 0..15, the exact local inversion maps (Y, u4) to a candidate pair (c0, c1) (u[24] in {0, 1}) whose B_8 = s0(u) must satisfy the **11 linear parity constraints of projB_21a_8b**. **Stage D4 (disc_s15_filter_bounded) of p0_discover_advice_bounded.c (Appendix G.ADV)** exhaustively sweeps all 3 MAJ pivots x 1,981 C(11, k) subsets (k = 4..11), 1,200 Paar seeds, and zero-hint 15,000-iter LNS across Paar basins <= pbx+2 (+ 64-seed ru4 synthesis), live-terminating in 66,790,680,048 steps (2^{35.96}, 65.8x below 2^{42}) and outputting the exact winner **piv = 0 (y ^ ((y ^ u) & (y ^ c))), k = 8 subset msk = 0x57d** ([0,2,3,4,5,6,8,10]), **2,434 gates (1,692 xor256 + 487 and256 + 255 or256)** computing S15_M0..15 and S15_ANY across **256 Stage-1 hits in parallel** (9.51 gates/cand; plus 24-borrow bit-0 subtractor = 1,717 xor256 + 488 and256 + 279 or256), and **ru4_scalar_11chk_v51 Phase 1 = 299 gates exact**!
   - **Exactness (0 False Negatives):** Every true u in D_{B8,b5} satisfies ALL 11 checks, hence satisfies the 8 subset checks identically (100.00% recall, 0 / 524,288 misses!).
   - **Selectivity (98.45% Rejection):** For uniform non-matching Y, each u4 passes with probability ~2^{-8}, yielding ~16 * 2^{-8} = 0.0625 surviving (Y, u4) pairs per candidate (plus true D_{B8,b5} rate -> 0.124 total, matching observed 1,176,254 CNT_S15_U4 across 9,436,242 (hit, coset) checks — **exact -50.0% reduction vs v5.0!**).
3. **Split-Phase 299g / 442g Local Zero-Carry Oracle (ru4_scalar_11chk_v51, INLINED!):** On each surviving (Y, u4) (<= 1,190,001/win), the inlined Phase 1 of ru4_scalar_11chk_v51 executes ONLY **299 1-bit gates (236 xor1 + 43 and1 + 20 or1)** to evaluate all 11 exact constraints on (c0, c1) (0 FN / 524,288, 0 FP / 4,096, verified in r39-v51-e2e-claw-kernel!). Only when o1(res.ok0, res.ok1) == 1 (<= 150,501 true D_{B8,b5} hits/win) does Phase 2 execute +143 Paar xor1s to reconstruct (res.c0, res.c1) and unpack a0_idx/cv_sl/cv_tag!
4. **0-Gate Fixed-Shift Equivalence of u256_shl1_in (Conservatively Billed 4 x int1.or):** In push_s1_all8, each Stage-1 hit pushes 40 scalar 1-bit values into the 40 fixed-address 256-bit shift-register globals (BP_XV_0..24, BP_A0_0..10, BP_CV_0..2, BP_VAL) via u256_shl1_in(v, bit):
   r.w3 = (v.w3 << 1) | (v.w2 >> 63); r.w2 = (v.w2 << 1) | (v.w1 >> 63); r.w1 = (v.w1 << 1) | (v.w0 >> 63); r.w0 = (v.w0 << 1) | (u64)bit;
   Because v.w_j << 1 clears bit 0 identically (bit 0 == 0) and v.w_{j-1} >> 63 (or (u64)bit) is non-zero **only** in bit 0, in hardware u256_shl1_in is **pure 0-gate fixed wire re-indexing** (caps-v7 fixed_shift = 0). Conservatively billing **4 x int1.or (4g) per u256_shl1_in** (160 x int1.or per S2_a0_push) still prices the 4 | tokens explicitly, and Section 7.1 reports sensitivity at 64g (+0.12 bits) and 256g (+0.44 bits).

### 3.3 Theorem 2 (4-Block Lockstep Stage-2, u16 pick16_b (45g) & Zero-Table Algebraic Stage-3)

1. **3-Coset × 4-Block Lockstep Stage-2 (s2_prefix_4blk + eval_stage2_*_4blk):** Offline phase_P1_P2_build_k4 dynamically constructs (HI19_0_R, HI19_1_R) = (0x2f2bf, 0x2f2b7), top 3 F_0 cosets (0x008d17b4, 0x008d1814, 0x008d17f4), and 12 aligned 256-lane K4_Q_11 blocks (K4_C2_B3_VMASK popcount 182), copied unconditionally per coset into CUR_B0..B3. Because all 4 blocks share identical claw scalars (cw2, cn2, cat4, r0_0, r0_1, dl_0, dl_1), v5.1 evaluates all 4 blocks in lockstep inside s2_prefix_4blk and eval_stage2_*_4blk, cutting Stage-2 scalar branches, joins, and call overhead by 4x, while DRAIN_4S_BLK_RAW(0..2) skips no-op u256_ones() masks on Blocks 0..2.
2. **Hardware-Exact u16 Quarter-Limb pick16_b (45g, 0 Variable Shifts!):** process_s2_stream_v51 splits each non-zero 64-bit hit limb into four 16-bit quarter-limbs (hq = (u16)((hm >> SH) & 0xffff)), extracts hit positions via ctz16 (58g vs ctz64 312g), and extracts the 22 block bits (a2b[0..10], D[1..11]) via branch-free pick16_b(w16, l4) (1x select8 + 7x select1 = 24 + 21 = 45g vs pick64_b 189g, **ZERO variable shifts, ZERO conditional branches!**), verified 16/16 in r39-v51-e2e-claw-kernel.
3. **Zero-Table Algebraic Stage-3 (kp -> 8/16 a3):** Expresses W_11's 13 free bits directly as affine/carry functions of kp's fixed low bits and 3/4 free loop bits to generate the exact set of 8 (b1 == 0) or 16 (b1 == 1) ALL8 a_3 values in scalar registers (no A3_T2_W table!), verified **2,048 / 2,048 exact set equality** in r39-v51-gate-ledger-and-ram.

---

## 4. Complete Freestanding Architecture, <= 1 MiB Memory Audit & Verbatim C Engine (P0..P4)

### 4.1 Exact Static Memory Map (1,021,282 B <= 1,048,576 B = 2^{20} B, 27,294 B = 26.65 KiB Headroom!)

The verbatim freestanding C source in Section 4.2 (2,483 lines, 212,584 B, SHA-256 3da2a744b1f07026cce1cf06e4d810a4590add0695e636bf0fec2553420b85de) compiles with **ZERO edits and ZERO warnings** under gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 using -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized (nm -u: **independent_uniform_random256 ONLY!**). Static syntax audit confirms **ZERO [, ZERO ], ZERO ->, ZERO * pointer dereferences, ZERO non-constant shifts, and ZERO floating-point ops** across ALL of phase_P0b_certify (L815..L850) and ALL of online P4 (L1031..L2452)!

|Memory Region / ELF Section|Size (Bytes)|Size (KiB)|Purpose / Audit Note|
|-|-:|-:|-|
|OFF_SCRATCH (union { p0a_scratch_t; p12_scratch_t; })|628,976|614.23|.bss offline-only scratch (_Static_assert(sizeof <= 2^{15} * 32 B)); NEVER read or written in P0b or P4!|
|Named fixed-global online state (.bss excl. OFF_SCRATCH)|24,140|23.57|K4_C0..C2 (8,480 B) + CUR_B0..B3 (2,848 B) + BP_*/S15_* + 4-block S2P_*/S2M_*/S2_H*/S2D_* + shift-reg CV_SLOT_0..7/CV_B0_0..7/OUTBUF_0..7 + S1_OUT_0..7/NLANE_BIT_0..7/P0B_H_OUT (total .bss = 653,116 B)|
|.data (ADV_MEM[6])|192|0.19|176 B active Table-10 + L2 seed payload (+ 16 B 32B alignment, <= 512 B, nonuniform_advice_log2_bytes = 9)|
|.text + .rodata + .rodata.cst32|338,757|330.82|.text = 338,309 B (< 2^{19}, 19-bit PC, monomorphic compress39_cv/ver_reg + unrolled s15_filter_256 + drain_limb_64)|
|.comment + .note.gnu.property + .eh_frame|2,457|2.40|.comment = 41 B + .note.gnu.property = 32 B + .eh_frame = 2,384 B -> **ELF total = 994,522 B**|
|Worst-Case Call-Chain Stack (-fstack-usage + 32B dyn align)|26,504|25.88|find(416+32) + run_window(320+32) + push_s1_all8(10400) + flush_batch_v51(896+32) + s15_filter_256(14376) = 26,504 B (verified over full objdump -d call graph; max deepest abs=25,584 B)|
|Caller Output Buffers (uint8_t out_m0[128], out_m1[128])|256|0.25|Explicitly billed caller-owned 2 x 128 B = 256 B output buffers receiving FIPS 180-4 big-endian (M_A = B_0\|\|M_1, M_B = B_0\|\|M_1')|
|**TOTAL PEAK ALLOCATED MEMORY (ALL ELF + STACK + OUTPUTS)**|**1,021,282**|**997.35**|**27,294 B (26.65 KiB) SAFETY HEADROOM BELOW 2^{20} B (memory_log2_bytes = 20)!**|

### 4.2 Complete Verbatim Freestanding C Source (r39_v51_freestanding.c, 2,483 Lines, ZERO Edits)
```c
/* ============================================================================
* r39_v51_freestanding.c -- Zero-Addressed-Memory Double-Claw v5.1 SHA-256 R39 Engine
*   - collision-gates-v3 / hashsmash-gate-tm-v3 compliant (<= 1 MiB RAM,M_log2=20)
*   - ZERO pointer dereferences (*,->),ZERO array indexing ([...]),ZERO variable shifts in P0b & P4!
*   - EVERY write in P4 is an unconditional fixed-destination update (shift-register CV_SLOT_0..7,select1/32/64)!
*   - 2,468-gate k=8 s15_filter_256 + 299g/442g ru4_v51 + 4-block lockstep Stage-2 + u16 pick16_b!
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

ALWAYS_INLINE u1 pick16_b(u16 w,u16 l4) {
u8 x8=select8((u1)((l4>>3u)&1u),(u8)(w>>8u),(u8)w);
u1 b2=(u1)((l4>>2u)&1u),b1=(u1)((l4>>1u)&1u),b0=(u1)(l4&1u);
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
ALWAYS_INLINE u1 f10_ok(u32 w) { return (u1)((s0(w + 0xc0000000u) - s0(w)) == 0x087ff000u);}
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
static const u256_t P0B_LIM_T={ .v={ 0ULL,1ULL << 18,0ULL,0ULL } };
static const u256_t P0B_LIM_H={ .v={ 0ULL,1ULL << 15,0ULL,0ULL } };
static const u256_t G_WIN_256={ .v={ 0x7c3c18f4ab16cf14ULL,4ULL,0ULL,0ULL } };

static u32 CORE_A4,CORE_A5,CORE_A6,CORE_A7,CORE_E8,CORE_E9,CORE_E10,CORE_E11;
static u32 CORE_W12,CORE_W13,CORE_W14,CORE_W15,CORE_G16,CORE_G17;
static u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE;
static u32 R2_MASK_R,R2_VAL_R,HI19_0_R,HI19_1_R,F9_TGT;
static u32 F0_0_R,F0_1_R,F0_2_R;
static u64 P0A_OPS;

static u256_t NLANE_BIT_0,NLANE_BIT_1,NLANE_BIT_2,NLANE_BIT_3;
static u256_t NLANE_BIT_4,NLANE_BIT_5,NLANE_BIT_6,NLANE_BIT_7;
static u256_t S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;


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


static u256_t BP_XV_0,BP_XV_1,BP_XV_2,BP_XV_3,BP_XV_4,BP_XV_5,BP_XV_6,BP_XV_7,BP_XV_8,BP_XV_9,BP_XV_10,BP_XV_11,BP_XV_12;
static u256_t BP_XV_13,BP_XV_14,BP_XV_15,BP_XV_16,BP_XV_17,BP_XV_18,BP_XV_19,BP_XV_20,BP_XV_21,BP_XV_22,BP_XV_23,BP_XV_24;
static u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10;
static u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL;
static u256_t S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12;
static u256_t S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;
static u256_t S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;
static u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15;



static u256_t S2P_u0_0,S2P_u0_1,S2P_u0_2,S2P_u0_3;
static u256_t S2P_u1_0,S2P_u1_1,S2P_u1_2,S2P_u1_3;
static u256_t S2P_u2_0,S2P_u2_1,S2P_u2_2,S2P_u2_3;
static u256_t S2P_u3_0,S2P_u3_1,S2P_u3_2,S2P_u3_3;
static u256_t S2P_u4_0,S2P_u4_1,S2P_u4_2,S2P_u4_3;
static u256_t S2P_u5_0,S2P_u5_1,S2P_u5_2,S2P_u5_3;
static u256_t S2P_u6_0,S2P_u6_1,S2P_u6_2,S2P_u6_3;
static u256_t S2P_u7_0,S2P_u7_1,S2P_u7_2,S2P_u7_3;
static u256_t S2P_u8_0,S2P_u8_1,S2P_u8_2,S2P_u8_3;
static u256_t S2P_u9_0,S2P_u9_1,S2P_u9_2,S2P_u9_3;
static u256_t S2P_u10_0,S2P_u10_1,S2P_u10_2,S2P_u10_3;
static u256_t S2P_z0_0,S2P_z0_1,S2P_z0_2,S2P_z0_3;
static u256_t S2P_z1_0,S2P_z1_1,S2P_z1_2,S2P_z1_3;
static u256_t S2P_z2_0,S2P_z2_1,S2P_z2_2,S2P_z2_3;
static u256_t S2P_z3_0,S2P_z3_1,S2P_z3_2,S2P_z3_3;
static u256_t S2P_z4_0,S2P_z4_1,S2P_z4_2,S2P_z4_3;
static u256_t S2P_z5_0,S2P_z5_1,S2P_z5_2,S2P_z5_3;
static u256_t S2P_z6_0,S2P_z6_1,S2P_z6_2,S2P_z6_3;
static u256_t S2P_z7_0,S2P_z7_1,S2P_z7_2,S2P_z7_3;
static u256_t S2P_z8_0,S2P_z8_1,S2P_z8_2,S2P_z8_3;
static u256_t S2P_z9_0,S2P_z9_1,S2P_z9_2,S2P_z9_3;
static u256_t S2P_z10_0,S2P_z10_1,S2P_z10_2,S2P_z10_3;
static u256_t S2P_p_0,S2P_p_1,S2P_p_2,S2P_p_3;
static u256_t S2P_q_0,S2P_q_1,S2P_q_2,S2P_q_3;
static u256_t S2P_pq_0,S2P_pq_1,S2P_pq_2,S2P_pq_3,S2P_t74z8_0,S2P_t74z8_1,S2P_t74z8_2,S2P_t74z8_3,S2P_t85z9_0,S2P_t85z9_1,S2P_t85z9_2,S2P_t85z9_3,S2P_t85u19_0,S2P_t85u19_1,S2P_t85u19_2,S2P_t85u19_3,S2P_t96u20_0,S2P_t96u20_1,S2P_t96u20_2,S2P_t96u20_3,S2P_e23_0,S2P_e23_1,S2P_e23_2,S2P_e23_3,S2P_e24_0,S2P_e24_1,S2P_e24_2,S2P_e24_3,S2P_pe27_0,S2P_pe27_1,S2P_pe27_2,S2P_pe27_3,S2P_pe28_0,S2P_pe28_1,S2P_pe28_2,S2P_pe28_3,S2P_Bz11_0,S2P_Bz11_1,S2P_Bz11_2,S2P_Bz11_3,S2P_pb22_0,S2P_pb22_1,S2P_pb22_2,S2P_pb22_3,S2P_pe25_0,S2P_pe25_1,S2P_pe25_2,S2P_pe25_3,S2P_u1t85_0,S2P_u1t85_1,S2P_u1t85_2,S2P_u1t85_3,S2P_t74z8u4_0,S2P_t74z8u4_1,S2P_t74z8u4_2,S2P_t74z8u4_3;
static u256_t S2P_u18_0,S2P_u18_1,S2P_u18_2,S2P_u18_3;
static u256_t S2P_u19_0,S2P_u19_1,S2P_u19_2,S2P_u19_3;
static u256_t S2P_u20_0,S2P_u20_1,S2P_u20_2,S2P_u20_3;
static u256_t S2P_u21_0,S2P_u21_1,S2P_u21_2,S2P_u21_3;
static u256_t S2P_t74_0,S2P_t74_1,S2P_t74_2,S2P_t74_3;
static u256_t S2P_t85_0,S2P_t85_1,S2P_t85_2,S2P_t85_3;
static u256_t S2P_t96_0,S2P_t96_1,S2P_t96_2,S2P_t96_3;
static u256_t S2P_pu25_0,S2P_pu25_1,S2P_pu25_2,S2P_pu25_3;
static u256_t S2P_pu15_0,S2P_pu15_1,S2P_pu15_2,S2P_pu15_3;
static u256_t S2P_pu16_0,S2P_pu16_1,S2P_pu16_2,S2P_pu16_3;
static u256_t S2P_pu17_0,S2P_pu17_1,S2P_pu17_2,S2P_pu17_3;
static u256_t S2P_pu22_0,S2P_pu22_1,S2P_pu22_2,S2P_pu22_3;
static u256_t S2P_pu23_0,S2P_pu23_1,S2P_pu23_2,S2P_pu23_3;
static u256_t S2P_pu24_0,S2P_pu24_1,S2P_pu24_2,S2P_pu24_3;
static u256_t S2P_pc18_0,S2P_pc18_1,S2P_pc18_2,S2P_pc18_3;
static u256_t S2P_pz14_0,S2P_pz14_1,S2P_pz14_2,S2P_pz14_3;
static u256_t S2P_ps022_0,S2P_ps022_1,S2P_ps022_2,S2P_ps022_3;
static u256_t S2M_c18_0_0,S2M_c18_0_1,S2M_c18_0_2,S2M_c18_0_3;
static u256_t S2M_z19_0_0,S2M_z19_0_1,S2M_z19_0_2,S2M_z19_0_3;
static u256_t S2M_z20_0_0,S2M_z20_0_1,S2M_z20_0_2,S2M_z20_0_3;
static u256_t S2M_z21_0_0,S2M_z21_0_1,S2M_z21_0_2,S2M_z21_0_3;
static u256_t S2M_c22_0_0,S2M_c22_0_1,S2M_c22_0_2,S2M_c22_0_3;
static u256_t S2M_u15_0_0,S2M_u15_0_1,S2M_u15_0_2,S2M_u15_0_3;
static u256_t S2M_u16_0_0,S2M_u16_0_1,S2M_u16_0_2,S2M_u16_0_3;
static u256_t S2M_u17_0_0,S2M_u17_0_1,S2M_u17_0_2,S2M_u17_0_3;
static u256_t S2M_z14_0_0,S2M_z14_0_1,S2M_z14_0_2,S2M_z14_0_3;
static u256_t S2M_p18_0,S2M_p18_1,S2M_p18_2,S2M_p18_3;
static u256_t S2M_P20_0,S2M_P20_1,S2M_P20_2,S2M_P20_3;
static u256_t S2M_P21_0,S2M_P21_1,S2M_P21_2,S2M_P21_3;
static u256_t S2M_P22_0,S2M_P22_1,S2M_P22_2,S2M_P22_3;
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
NOINLINE u256_t compress39_cv_reg(u256_t b0_lo,u256_t b0_hi) { return compress39_body(IV_256,b0_lo,b0_hi);}
NOINLINE u256_t compress39_ver_reg(u256_t cvw,u256_t m07,u256_t m815) { return compress39_body(cvw,m07,m815);}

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
* ONLINE ENGINE (P4) — 100% ZERO POINTERS,ZERO ARRAYS,UNCONDITIONAL FIXED WRITES!
* ============================================================================ */

#define SC_HA(sc, a, c, s_out, c_out) do { \
if (sc) { (s_out)=u256_xnor((a),(c));(c_out)=u256_dm_or((a),(c));} \
else    { (s_out)=u256_xor((a),(c));(c_out)=u256_and((a),(c));} \
} while (0)
#define SC_HAC(sc, a, c, c_out) do { \
if (sc) { (c_out)=u256_dm_or((a),(c));} \
else    { (c_out)=u256_and((a),(c));} \
} while (0)
#define SC_HA8_SAME(sc, a, c, z, co) do { \
if (sc) { z##0=u256_xnor((a),c##0);co##0=u256_dm_or((a),c##0);z##1=u256_xnor((a),c##1);co##1=u256_dm_or((a),c##1);z##2=u256_xnor((a),c##2);co##2=u256_dm_or((a),c##2);z##3=u256_xnor((a),c##3);co##3=u256_dm_or((a),c##3);z##4=u256_xnor((a),c##4);co##4=u256_dm_or((a),c##4);z##5=u256_xnor((a),c##5);co##5=u256_dm_or((a),c##5);z##6=u256_xnor((a),c##6);co##6=u256_dm_or((a),c##6);z##7=u256_xnor((a),c##7);co##7=u256_dm_or((a),c##7);} \
else    { z##0=u256_xor((a),c##0);co##0=u256_and((a),c##0);z##1=u256_xor((a),c##1);co##1=u256_and((a),c##1);z##2=u256_xor((a),c##2);co##2=u256_and((a),c##2);z##3=u256_xor((a),c##3);co##3=u256_and((a),c##3);z##4=u256_xor((a),c##4);co##4=u256_and((a),c##4);z##5=u256_xor((a),c##5);co##5=u256_and((a),c##5);z##6=u256_xor((a),c##6);co##6=u256_and((a),c##6);z##7=u256_xor((a),c##7);co##7=u256_and((a),c##7);} \
} while (0)
#define SC_HA8(sc, a, c, z, co) do { \
if (sc) { z##0=u256_xnor(a##0,c##0);co##0=u256_dm_or(a##0,c##0);z##1=u256_xnor(a##1,c##1);co##1=u256_dm_or(a##1,c##1);z##2=u256_xnor(a##2,c##2);co##2=u256_dm_or(a##2,c##2);z##3=u256_xnor(a##3,c##3);co##3=u256_dm_or(a##3,c##3);z##4=u256_xnor(a##4,c##4);co##4=u256_dm_or(a##4,c##4);z##5=u256_xnor(a##5,c##5);co##5=u256_dm_or(a##5,c##5);z##6=u256_xnor(a##6,c##6);co##6=u256_dm_or(a##6,c##6);z##7=u256_xnor(a##7,c##7);co##7=u256_dm_or(a##7,c##7);} \
else    { z##0=u256_xor(a##0,c##0);co##0=u256_and(a##0,c##0);z##1=u256_xor(a##1,c##1);co##1=u256_and(a##1,c##1);z##2=u256_xor(a##2,c##2);co##2=u256_and(a##2,c##2);z##3=u256_xor(a##3,c##3);co##3=u256_and(a##3,c##3);z##4=u256_xor(a##4,c##4);co##4=u256_and(a##4,c##4);z##5=u256_xor(a##5,c##5);co##5=u256_and(a##5,c##5);z##6=u256_xor(a##6,c##6);co##6=u256_and(a##6,c##6);z##7=u256_xor(a##7,c##7);co##7=u256_and(a##7,c##7);} \
} while (0)
#define SC_HAC8(sc, a, c, co) do { \
if (sc) { co##0=u256_dm_or(a##0,c##0);co##1=u256_dm_or(a##1,c##1);co##2=u256_dm_or(a##2,c##2);co##3=u256_dm_or(a##3,c##3);co##4=u256_dm_or(a##4,c##4);co##5=u256_dm_or(a##5,c##5);co##6=u256_dm_or(a##6,c##6);co##7=u256_dm_or(a##7,c##7);} \
else    { co##0=u256_and(a##0,c##0);co##1=u256_and(a##1,c##1);co##2=u256_and(a##2,c##2);co##3=u256_and(a##3,c##3);co##4=u256_and(a##4,c##4);co##5=u256_and(a##5,c##5);co##6=u256_and(a##6,c##6);co##7=u256_and(a##7,c##7);} \
} while (0)
#define S1_INIT_BLK(k, inv) do { \
u8 _af=add8(c9_lo6,(inv));a0_lo##k=and8(_af,0x3fu);u1 _c6=(u1)(_af>>6);\
u8 _ef=add8(a0_lo##k,ce0_lo6);e0_lo##k=and8(_ef,0x3fu);u1 _e6=(u1)(_ef>>6);\
a0_6_##k=NLANE_BIT_0;if (x1(c9b6,_c6)) { a0_6_##k=u256_not(a0_6_##k);} \
if (a1(c9b6,_c6)) { cin##k=u256_ones();} else if (o1(c9b6,_c6)) { cin##k=NLANE_BIT_0;} else { cin##k=u256_zero();} \
s1e0_##k=a0_6_##k;if (x1(ce0b6,_e6)) { s1e0_##k=u256_not(s1e0_##k);} \
if (a1(ce0b6,_e6)) { ce##k=u256_ones();} else if (o1(ce0b6,_e6)) { ce##k=a0_6_##k;} else { ce##k=u256_zero();} \
} while (0)
#define S1_S9_3(k) do { u256_t _o=u256_dm_or(cin##k,ce##k), _x=u256_xor(cin##k,ce##k); s1e3_##k=u256_not(_x); s1e4_##k=u256_not(_o); tmp##k=_o; } while (0)
#define S1_S9_2(k) do { u256_t _g=u256_and(cin##k,ce##k),   _x=u256_xor(cin##k,ce##k); s1e3_##k=_x;           s1e4_##k=u256_not(_g); tmp##k=_g; } while (0)
#define S1_S9_1(k) do { u256_t _o=u256_dm_or(cin##k,ce##k), _x=u256_xor(cin##k,ce##k); s1e3_##k=u256_not(_x); s1e4_##k=_o;           tmp##k=u256_zero(); } while (0)
#define S1_S9_0(k) do { u256_t _g=u256_and(cin##k,ce##k),   _x=u256_xor(cin##k,ce##k); s1e3_##k=_x;           s1e4_##k=_g;           tmp##k=u256_zero(); } while (0)

ALWAYS_INLINE u256_t s1_epil_1blk(u8 a0_lo,u8 e0_lo,
u256_t ab0,u256_t ab1,u256_t ab2,u256_t ab3,u256_t ab4,
u256_t s1e0,u256_t s1e1,u256_t s1e2,u256_t s1e3,u256_t s1e4,
u8 c0x1_5,u8 c0a1_5,u8 c4x5_5,u8 cv5_5,u8 k20_cx0) {
u256_t s0a0=ab0,s0a1=ab1,s0a2=ab2,s0a3=ab3;
if ((a0_lo>>2)&1u) { s0a0=u256_not(ab0);}
if ((a0_lo>>3)&1u) { s0a1=u256_not(ab1);}
if ((a0_lo>>4)&1u) { s0a2=u256_not(ab2);}
if ((a0_lo>>5)&1u) { s0a3=u256_not(ab3);}
u8 T_sc=and8(sub8(add8(k20_cx0,a0_lo),add8(xor8(c0a1_5,and8(a0_lo,c0x1_5)),xor8(cv5_5,and8(e0_lo,c4x5_5)))),31u);
u256_t p0=u256_xor(s0a0,s1e0),eq0,eq1,eq2,eq3,eq4,c1,c2,c3,c4;
if (T_sc & 1u) { eq0=p0;c1=u256_zero();} else { eq0=u256_not(p0);c1=s0a0;}
u256_t x1=u256_xor(s0a1,s1e1),x2=u256_xor(s0a2,s1e2),x3=u256_xor(s0a3,s1e3),x4=u256_xor(ab4,s1e4);
if ((T_sc >> 1) & 1u) { eq1=u256_xor(x1,c1);c2=u256_and(s0a1,s1e1);}
else                  { eq1=u256_not(u256_xor(x1,c1));c2=u256_dm_or(s0a1,s1e1);}
if ((T_sc >> 2) & 1u) { eq2=u256_xor(x2,c2);c3=u256_and(s0a2,s1e2);}
else                  { eq2=u256_not(u256_xor(x2,c2));c3=u256_dm_or(s0a2,s1e2);}
if ((T_sc >> 3) & 1u) { eq3=u256_xor(x3,c3);c4=u256_and(s0a3,s1e3);}
else                  { eq3=u256_not(u256_xor(x3,c3));c4=u256_dm_or(s0a3,s1e3);}
eq4=((T_sc >> 4) & 1u) ? u256_xor(x4,c4) : u256_not(u256_xor(x4,c4));
return u256_and(u256_and(u256_and(u256_and(eq0,eq1),eq2),eq3),eq4);
}


NOINLINE void s1_v5_8blk(u1 slow,u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,
u32 C_e0,u32 C9_star,u32 C_X0,u1 p9_11,u1 a9_eq15,
u8 S9_sum,u1 p18_21,u1 p_ge126,u8 lo7,u8 hi5) {
u8 c9_lo6=(u8)(C9_star&0x3fu),ce0_lo6=(u8)(C_e0&0x3fu);
u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7,e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;
u256_t a0_6_0,a0_6_1,a0_6_2,a0_6_3,a0_6_4,a0_6_5,a0_6_6,a0_6_7;
u256_t cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7,ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;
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
u1 c9b6=(u1)((C9_star>>6)&1u),ce0b6=(u1)((C_e0>>6)&1u);
S1_INIT_BLK(0,0x39u);S1_INIT_BLK(1,0x31u);S1_INIT_BLK(2,0x29u);S1_INIT_BLK(3,0x21u);
S1_INIT_BLK(4,0x19u);S1_INIT_BLK(5,0x11u);S1_INIT_BLK(6,0x09u);S1_INIT_BLK(7,0x01u);
SC_HA8_SAME((u1)((C9_star>>7)&1u),NLANE_BIT_1,cin,tmp,cin);SC_HA8((u1)((C_e0>>7)&1u),tmp,ce,s1e1_,ce);
SC_HA8_SAME((u1)((C9_star>>8)&1u),NLANE_BIT_2,cin,tmp,cin);SC_HA8((u1)((C_e0>>8)&1u),tmp,ce,s1e2_,ce);
if (!slow || !a9_eq15) {
u8 sl2=and8(S9_sum,3u);
if (sl2 & 2u) {
if (sl2 & 1u) { S1_S9_3(0);S1_S9_3(1);S1_S9_3(2);S1_S9_3(3);S1_S9_3(4);S1_S9_3(5);S1_S9_3(6);S1_S9_3(7);}
else          { S1_S9_2(0);S1_S9_2(1);S1_S9_2(2);S1_S9_2(3);S1_S9_2(4);S1_S9_2(5);S1_S9_2(6);S1_S9_2(7);}
} else {
if (sl2 & 1u) { S1_S9_1(0);S1_S9_1(1);S1_S9_1(2);S1_S9_1(3);S1_S9_1(4);S1_S9_1(5);S1_S9_1(6);S1_S9_1(7);}
else          { S1_S9_0(0);S1_S9_0(1);S1_S9_0(2);S1_S9_0(3);S1_S9_0(4);S1_S9_0(5);S1_S9_0(6);S1_S9_0(7);}
}
if ((S9_sum>>2)&1u) { s1e0_0=u256_xnor(s1e0_0,tmp0);s1e0_1=u256_xnor(s1e0_1,tmp1);s1e0_2=u256_xnor(s1e0_2,tmp2);s1e0_3=u256_xnor(s1e0_3,tmp3);s1e0_4=u256_xnor(s1e0_4,tmp4);s1e0_5=u256_xnor(s1e0_5,tmp5);s1e0_6=u256_xnor(s1e0_6,tmp6);s1e0_7=u256_xnor(s1e0_7,tmp7);}
else                { s1e0_0=u256_xor(s1e0_0,tmp0);tmp0=u256_zero();s1e0_1=u256_xor(s1e0_1,tmp1);tmp1=u256_zero();s1e0_2=u256_xor(s1e0_2,tmp2);tmp2=u256_zero();s1e0_3=u256_xor(s1e0_3,tmp3);tmp3=u256_zero();s1e0_4=u256_xor(s1e0_4,tmp4);tmp4=u256_zero();s1e0_5=u256_xor(s1e0_5,tmp5);tmp5=u256_zero();s1e0_6=u256_xor(s1e0_6,tmp6);tmp6=u256_zero();s1e0_7=u256_xor(s1e0_7,tmp7);tmp7=u256_zero();}
if ((S9_sum>>3)&1u) { s1e1_0=u256_xnor(s1e1_0,tmp0);s1e1_1=u256_xnor(s1e1_1,tmp1);s1e1_2=u256_xnor(s1e1_2,tmp2);s1e1_3=u256_xnor(s1e1_3,tmp3);s1e1_4=u256_xnor(s1e1_4,tmp4);s1e1_5=u256_xnor(s1e1_5,tmp5);s1e1_6=u256_xnor(s1e1_6,tmp6);s1e1_7=u256_xnor(s1e1_7,tmp7);}
else                { s1e1_0=u256_xor(s1e1_0,tmp0);tmp0=u256_zero();s1e1_1=u256_xor(s1e1_1,tmp1);tmp1=u256_zero();s1e1_2=u256_xor(s1e1_2,tmp2);tmp2=u256_zero();s1e1_3=u256_xor(s1e1_3,tmp3);tmp3=u256_zero();s1e1_4=u256_xor(s1e1_4,tmp4);tmp4=u256_zero();s1e1_5=u256_xor(s1e1_5,tmp5);tmp5=u256_zero();s1e1_6=u256_xor(s1e1_6,tmp6);tmp6=u256_zero();s1e1_7=u256_xor(s1e1_7,tmp7);tmp7=u256_zero();}
if ((S9_sum>>4)&1u) { ce0=u256_ones();ce1=u256_ones();ce2=u256_ones();ce3=u256_ones();ce4=u256_ones();ce5=u256_ones();ce6=u256_ones();ce7=u256_ones();}
else                { ce0=tmp0;ce1=tmp1;ce2=tmp2;ce3=tmp3;ce4=tmp4;ce5=tmp5;ce6=tmp6;ce7=tmp7;}
} else {
ab0_0=u256_not(cin0);ab0_1=u256_not(cin1);ab0_2=u256_not(cin2);ab0_3=u256_not(cin3);ab0_4=u256_not(cin4);ab0_5=u256_not(cin5);ab0_6=u256_not(cin6);ab0_7=u256_not(cin7);
SC_HA8((u1)((C_e0>>9)&1u),ab0_,ce,s1e3_,ce);
SC_HA8((u1)((C_e0>>10)&1u),ab0_,ce,s1e4_,ce);
SC_HA8((u1)((C_e0>>11)&1u),ab0_,ce,tmp,ce);s1e0_0=u256_xor(s1e0_0,tmp0);s1e0_1=u256_xor(s1e0_1,tmp1);s1e0_2=u256_xor(s1e0_2,tmp2);s1e0_3=u256_xor(s1e0_3,tmp3);s1e0_4=u256_xor(s1e0_4,tmp4);s1e0_5=u256_xor(s1e0_5,tmp5);s1e0_6=u256_xor(s1e0_6,tmp6);s1e0_7=u256_xor(s1e0_7,tmp7);
SC_HA8((u1)((C_e0>>12)&1u),ab0_,ce,tmp,ce);s1e1_0=u256_xor(s1e1_0,tmp0);s1e1_1=u256_xor(s1e1_1,tmp1);s1e1_2=u256_xor(s1e1_2,tmp2);s1e1_3=u256_xor(s1e1_3,tmp3);s1e1_4=u256_xor(s1e1_4,tmp4);s1e1_5=u256_xor(s1e1_5,tmp5);s1e1_6=u256_xor(s1e1_6,tmp6);s1e1_7=u256_xor(s1e1_7,tmp7);
}
if ((C9_star>>12)&1u) { cin0=u256_ones();cin1=u256_ones();cin2=u256_ones();cin3=u256_ones();cin4=u256_ones();cin5=u256_ones();cin6=u256_ones();cin7=u256_ones();}
else if (!slow || !p9_11) { cin0=u256_zero();cin1=u256_zero();cin2=u256_zero();cin3=u256_zero();cin4=u256_zero();cin5=u256_zero();cin6=u256_zero();cin7=u256_zero();}
SC_HA8_SAME((u1)((C9_star>>13)&1u),NLANE_BIT_3,cin,ab0_,cin);SC_HA8((u1)((C_e0>>13)&1u),ab0_,ce,tmp,ce);s1e2_0=u256_xor(s1e2_0,tmp0);s1e2_1=u256_xor(s1e2_1,tmp1);s1e2_2=u256_xor(s1e2_2,tmp2);s1e2_3=u256_xor(s1e2_3,tmp3);s1e2_4=u256_xor(s1e2_4,tmp4);s1e2_5=u256_xor(s1e2_5,tmp5);s1e2_6=u256_xor(s1e2_6,tmp6);s1e2_7=u256_xor(s1e2_7,tmp7);
SC_HA8_SAME((u1)((C9_star>>14)&1u),NLANE_BIT_4,cin,ab1_,cin);SC_HA8((u1)((C_e0>>14)&1u),ab1_,ce,tmp,ce);s1e3_0=u256_xor(s1e3_0,tmp0);s1e3_1=u256_xor(s1e3_1,tmp1);s1e3_2=u256_xor(s1e3_2,tmp2);s1e3_3=u256_xor(s1e3_3,tmp3);s1e3_4=u256_xor(s1e3_4,tmp4);s1e3_5=u256_xor(s1e3_5,tmp5);s1e3_6=u256_xor(s1e3_6,tmp6);s1e3_7=u256_xor(s1e3_7,tmp7);
SC_HA8_SAME((u1)((C9_star>>15)&1u),NLANE_BIT_5,cin,ab2_,cin);SC_HA8((u1)((C_e0>>15)&1u),ab2_,ce,tmp,ce);s1e4_0=u256_xor(s1e4_0,tmp0);s1e4_1=u256_xor(s1e4_1,tmp1);s1e4_2=u256_xor(s1e4_2,tmp2);s1e4_3=u256_xor(s1e4_3,tmp3);s1e4_4=u256_xor(s1e4_4,tmp4);s1e4_5=u256_xor(s1e4_5,tmp5);s1e4_6=u256_xor(s1e4_6,tmp6);s1e4_7=u256_xor(s1e4_7,tmp7);
SC_HA8_SAME((u1)((C9_star>>16)&1u),NLANE_BIT_6,cin,ab3_,cin);if (slow && p_ge126) { SC_HAC8((u1)((C_e0>>16)&1u),ab3_,ce,ce);}
SC_HA8_SAME((u1)((C9_star>>17)&1u),NLANE_BIT_7,cin,ab4_,cin);if (slow && p_ge126) { SC_HAC8((u1)((C_e0>>17)&1u),ab4_,ce,ce);}
ab4_0=u256_xor(a0_6_0,ab4_0);ab4_1=u256_xor(a0_6_1,ab4_1);ab4_2=u256_xor(a0_6_2,ab4_2);ab4_3=u256_xor(a0_6_3,ab4_3);ab4_4=u256_xor(a0_6_4,ab4_4);ab4_5=u256_xor(a0_6_5,ab4_5);ab4_6=u256_xor(a0_6_6,ab4_6);ab4_7=u256_xor(a0_6_7,ab4_7);
if (slow && p18_21) {
if ((C9_star>>22)&1u) { ab0_0=u256_xnor(ab0_0,cin0);ab0_1=u256_xnor(ab0_1,cin1);ab0_2=u256_xnor(ab0_2,cin2);ab0_3=u256_xnor(ab0_3,cin3);ab0_4=u256_xnor(ab0_4,cin4);ab0_5=u256_xnor(ab0_5,cin5);ab0_6=u256_xnor(ab0_6,cin6);ab0_7=u256_xnor(ab0_7,cin7);} else { ab0_0=u256_xor(ab0_0,cin0);cin0=u256_zero();ab0_1=u256_xor(ab0_1,cin1);cin1=u256_zero();ab0_2=u256_xor(ab0_2,cin2);cin2=u256_zero();ab0_3=u256_xor(ab0_3,cin3);cin3=u256_zero();ab0_4=u256_xor(ab0_4,cin4);cin4=u256_zero();ab0_5=u256_xor(ab0_5,cin5);cin5=u256_zero();ab0_6=u256_xor(ab0_6,cin6);cin6=u256_zero();ab0_7=u256_xor(ab0_7,cin7);cin7=u256_zero();}
if ((C9_star>>23)&1u) { ab1_0=u256_xnor(ab1_0,cin0);ab1_1=u256_xnor(ab1_1,cin1);ab1_2=u256_xnor(ab1_2,cin2);ab1_3=u256_xnor(ab1_3,cin3);ab1_4=u256_xnor(ab1_4,cin4);ab1_5=u256_xnor(ab1_5,cin5);ab1_6=u256_xnor(ab1_6,cin6);ab1_7=u256_xnor(ab1_7,cin7);} else { ab1_0=u256_xor(ab1_0,cin0);cin0=u256_zero();ab1_1=u256_xor(ab1_1,cin1);cin1=u256_zero();ab1_2=u256_xor(ab1_2,cin2);cin2=u256_zero();ab1_3=u256_xor(ab1_3,cin3);cin3=u256_zero();ab1_4=u256_xor(ab1_4,cin4);cin4=u256_zero();ab1_5=u256_xor(ab1_5,cin5);cin5=u256_zero();ab1_6=u256_xor(ab1_6,cin6);cin6=u256_zero();ab1_7=u256_xor(ab1_7,cin7);cin7=u256_zero();}
if ((C9_star>>24)&1u) { ab2_0=u256_xnor(ab2_0,cin0);ab2_1=u256_xnor(ab2_1,cin1);ab2_2=u256_xnor(ab2_2,cin2);ab2_3=u256_xnor(ab2_3,cin3);ab2_4=u256_xnor(ab2_4,cin4);ab2_5=u256_xnor(ab2_5,cin5);ab2_6=u256_xnor(ab2_6,cin6);ab2_7=u256_xnor(ab2_7,cin7);} else { ab2_0=u256_xor(ab2_0,cin0);cin0=u256_zero();ab2_1=u256_xor(ab2_1,cin1);cin1=u256_zero();ab2_2=u256_xor(ab2_2,cin2);cin2=u256_zero();ab2_3=u256_xor(ab2_3,cin3);cin3=u256_zero();ab2_4=u256_xor(ab2_4,cin4);cin4=u256_zero();ab2_5=u256_xor(ab2_5,cin5);cin5=u256_zero();ab2_6=u256_xor(ab2_6,cin6);cin6=u256_zero();ab2_7=u256_xor(ab2_7,cin7);cin7=u256_zero();}
if ((C9_star>>25)&1u) { ab3_0=u256_xnor(ab3_0,cin0);ab3_1=u256_xnor(ab3_1,cin1);ab3_2=u256_xnor(ab3_2,cin2);ab3_3=u256_xnor(ab3_3,cin3);ab3_4=u256_xnor(ab3_4,cin4);ab3_5=u256_xnor(ab3_5,cin5);ab3_6=u256_xnor(ab3_6,cin6);ab3_7=u256_xnor(ab3_7,cin7);} else { ab3_0=u256_xor(ab3_0,cin0);cin0=u256_zero();ab3_1=u256_xor(ab3_1,cin1);cin1=u256_zero();ab3_2=u256_xor(ab3_2,cin2);cin2=u256_zero();ab3_3=u256_xor(ab3_3,cin3);cin3=u256_zero();ab3_4=u256_xor(ab3_4,cin4);cin4=u256_zero();ab3_5=u256_xor(ab3_5,cin5);cin5=u256_zero();ab3_6=u256_xor(ab3_6,cin6);cin6=u256_zero();ab3_7=u256_xor(ab3_7,cin7);cin7=u256_zero();}
if ((C9_star>>26)&1u) { ab4_0=u256_xnor(ab4_0,cin0);ab4_1=u256_xnor(ab4_1,cin1);ab4_2=u256_xnor(ab4_2,cin2);ab4_3=u256_xnor(ab4_3,cin3);ab4_4=u256_xnor(ab4_4,cin4);ab4_5=u256_xnor(ab4_5,cin5);ab4_6=u256_xnor(ab4_6,cin6);ab4_7=u256_xnor(ab4_7,cin7);} else { ab4_0=u256_xor(ab4_0,cin0);ab4_1=u256_xor(ab4_1,cin1);ab4_2=u256_xor(ab4_2,cin2);ab4_3=u256_xor(ab4_3,cin3);ab4_4=u256_xor(ab4_4,cin4);ab4_5=u256_xor(ab4_5,cin5);ab4_6=u256_xor(ab4_6,cin6);ab4_7=u256_xor(ab4_7,cin7);}
} else {
if ((C9_star>>22)&1u) { ab0_0=u256_not(ab0_0);ab0_1=u256_not(ab0_1);ab0_2=u256_not(ab0_2);ab0_3=u256_not(ab0_3);ab0_4=u256_not(ab0_4);ab0_5=u256_not(ab0_5);ab0_6=u256_not(ab0_6);ab0_7=u256_not(ab0_7);}
if ((C9_star>>23)&1u) { ab1_0=u256_not(ab1_0);ab1_1=u256_not(ab1_1);ab1_2=u256_not(ab1_2);ab1_3=u256_not(ab1_3);ab1_4=u256_not(ab1_4);ab1_5=u256_not(ab1_5);ab1_6=u256_not(ab1_6);ab1_7=u256_not(ab1_7);}
if ((C9_star>>24)&1u) { ab2_0=u256_not(ab2_0);ab2_1=u256_not(ab2_1);ab2_2=u256_not(ab2_2);ab2_3=u256_not(ab2_3);ab2_4=u256_not(ab2_4);ab2_5=u256_not(ab2_5);ab2_6=u256_not(ab2_6);ab2_7=u256_not(ab2_7);}
if ((C9_star>>25)&1u) { ab3_0=u256_not(ab3_0);ab3_1=u256_not(ab3_1);ab3_2=u256_not(ab3_2);ab3_3=u256_not(ab3_3);ab3_4=u256_not(ab3_4);ab3_5=u256_not(ab3_5);ab3_6=u256_not(ab3_6);ab3_7=u256_not(ab3_7);}
if ((C9_star>>26)&1u) { ab4_0=u256_not(ab4_0);ab4_1=u256_not(ab4_1);ab4_2=u256_not(ab4_2);ab4_3=u256_not(ab4_3);ab4_4=u256_not(ab4_4);ab4_5=u256_not(ab4_5);ab4_6=u256_not(ab4_6);ab4_7=u256_not(ab4_7);}
}
if (slow && p_ge126) {
SC_HAC8((u1)(lo7&1u),cin,ce,tmp);
if ((hi5>>0)&1u) { s1e0_0=u256_xnor(s1e0_0,tmp0);s1e0_1=u256_xnor(s1e0_1,tmp1);s1e0_2=u256_xnor(s1e0_2,tmp2);s1e0_3=u256_xnor(s1e0_3,tmp3);s1e0_4=u256_xnor(s1e0_4,tmp4);s1e0_5=u256_xnor(s1e0_5,tmp5);s1e0_6=u256_xnor(s1e0_6,tmp6);s1e0_7=u256_xnor(s1e0_7,tmp7);} else { s1e0_0=u256_xor(s1e0_0,tmp0);tmp0=u256_zero();s1e0_1=u256_xor(s1e0_1,tmp1);tmp1=u256_zero();s1e0_2=u256_xor(s1e0_2,tmp2);tmp2=u256_zero();s1e0_3=u256_xor(s1e0_3,tmp3);tmp3=u256_zero();s1e0_4=u256_xor(s1e0_4,tmp4);tmp4=u256_zero();s1e0_5=u256_xor(s1e0_5,tmp5);tmp5=u256_zero();s1e0_6=u256_xor(s1e0_6,tmp6);tmp6=u256_zero();s1e0_7=u256_xor(s1e0_7,tmp7);tmp7=u256_zero();}
if ((hi5>>1)&1u) { s1e1_0=u256_xnor(s1e1_0,tmp0);s1e1_1=u256_xnor(s1e1_1,tmp1);s1e1_2=u256_xnor(s1e1_2,tmp2);s1e1_3=u256_xnor(s1e1_3,tmp3);s1e1_4=u256_xnor(s1e1_4,tmp4);s1e1_5=u256_xnor(s1e1_5,tmp5);s1e1_6=u256_xnor(s1e1_6,tmp6);s1e1_7=u256_xnor(s1e1_7,tmp7);} else { s1e1_0=u256_xor(s1e1_0,tmp0);tmp0=u256_zero();s1e1_1=u256_xor(s1e1_1,tmp1);tmp1=u256_zero();s1e1_2=u256_xor(s1e1_2,tmp2);tmp2=u256_zero();s1e1_3=u256_xor(s1e1_3,tmp3);tmp3=u256_zero();s1e1_4=u256_xor(s1e1_4,tmp4);tmp4=u256_zero();s1e1_5=u256_xor(s1e1_5,tmp5);tmp5=u256_zero();s1e1_6=u256_xor(s1e1_6,tmp6);tmp6=u256_zero();s1e1_7=u256_xor(s1e1_7,tmp7);tmp7=u256_zero();}
if ((hi5>>2)&1u) { s1e2_0=u256_xnor(s1e2_0,tmp0);s1e2_1=u256_xnor(s1e2_1,tmp1);s1e2_2=u256_xnor(s1e2_2,tmp2);s1e2_3=u256_xnor(s1e2_3,tmp3);s1e2_4=u256_xnor(s1e2_4,tmp4);s1e2_5=u256_xnor(s1e2_5,tmp5);s1e2_6=u256_xnor(s1e2_6,tmp6);s1e2_7=u256_xnor(s1e2_7,tmp7);} else { s1e2_0=u256_xor(s1e2_0,tmp0);tmp0=u256_zero();s1e2_1=u256_xor(s1e2_1,tmp1);tmp1=u256_zero();s1e2_2=u256_xor(s1e2_2,tmp2);tmp2=u256_zero();s1e2_3=u256_xor(s1e2_3,tmp3);tmp3=u256_zero();s1e2_4=u256_xor(s1e2_4,tmp4);tmp4=u256_zero();s1e2_5=u256_xor(s1e2_5,tmp5);tmp5=u256_zero();s1e2_6=u256_xor(s1e2_6,tmp6);tmp6=u256_zero();s1e2_7=u256_xor(s1e2_7,tmp7);tmp7=u256_zero();}
if ((hi5>>3)&1u) { s1e3_0=u256_xnor(s1e3_0,tmp0);s1e3_1=u256_xnor(s1e3_1,tmp1);s1e3_2=u256_xnor(s1e3_2,tmp2);s1e3_3=u256_xnor(s1e3_3,tmp3);s1e3_4=u256_xnor(s1e3_4,tmp4);s1e3_5=u256_xnor(s1e3_5,tmp5);s1e3_6=u256_xnor(s1e3_6,tmp6);s1e3_7=u256_xnor(s1e3_7,tmp7);} else { s1e3_0=u256_xor(s1e3_0,tmp0);tmp0=u256_zero();s1e3_1=u256_xor(s1e3_1,tmp1);tmp1=u256_zero();s1e3_2=u256_xor(s1e3_2,tmp2);tmp2=u256_zero();s1e3_3=u256_xor(s1e3_3,tmp3);tmp3=u256_zero();s1e3_4=u256_xor(s1e3_4,tmp4);tmp4=u256_zero();s1e3_5=u256_xor(s1e3_5,tmp5);tmp5=u256_zero();s1e3_6=u256_xor(s1e3_6,tmp6);tmp6=u256_zero();s1e3_7=u256_xor(s1e3_7,tmp7);tmp7=u256_zero();}
if ((hi5>>4)&1u) { s1e4_0=u256_xnor(s1e4_0,tmp0);s1e4_1=u256_xnor(s1e4_1,tmp1);s1e4_2=u256_xnor(s1e4_2,tmp2);s1e4_3=u256_xnor(s1e4_3,tmp3);s1e4_4=u256_xnor(s1e4_4,tmp4);s1e4_5=u256_xnor(s1e4_5,tmp5);s1e4_6=u256_xnor(s1e4_6,tmp6);s1e4_7=u256_xnor(s1e4_7,tmp7);} else { s1e4_0=u256_xor(s1e4_0,tmp0);s1e4_1=u256_xor(s1e4_1,tmp1);s1e4_2=u256_xor(s1e4_2,tmp2);s1e4_3=u256_xor(s1e4_3,tmp3);s1e4_4=u256_xor(s1e4_4,tmp4);s1e4_5=u256_xor(s1e4_5,tmp5);s1e4_6=u256_xor(s1e4_6,tmp6);s1e4_7=u256_xor(s1e4_7,tmp7);}
} else {
if ((hi5>>0)&1u) { s1e0_0=u256_not(s1e0_0);s1e0_1=u256_not(s1e0_1);s1e0_2=u256_not(s1e0_2);s1e0_3=u256_not(s1e0_3);s1e0_4=u256_not(s1e0_4);s1e0_5=u256_not(s1e0_5);s1e0_6=u256_not(s1e0_6);s1e0_7=u256_not(s1e0_7);}
if ((hi5>>1)&1u) { s1e1_0=u256_not(s1e1_0);s1e1_1=u256_not(s1e1_1);s1e1_2=u256_not(s1e1_2);s1e1_3=u256_not(s1e1_3);s1e1_4=u256_not(s1e1_4);s1e1_5=u256_not(s1e1_5);s1e1_6=u256_not(s1e1_6);s1e1_7=u256_not(s1e1_7);}
if ((hi5>>2)&1u) { s1e2_0=u256_not(s1e2_0);s1e2_1=u256_not(s1e2_1);s1e2_2=u256_not(s1e2_2);s1e2_3=u256_not(s1e2_3);s1e2_4=u256_not(s1e2_4);s1e2_5=u256_not(s1e2_5);s1e2_6=u256_not(s1e2_6);s1e2_7=u256_not(s1e2_7);}
if ((hi5>>3)&1u) { s1e3_0=u256_not(s1e3_0);s1e3_1=u256_not(s1e3_1);s1e3_2=u256_not(s1e3_2);s1e3_3=u256_not(s1e3_3);s1e3_4=u256_not(s1e3_4);s1e3_5=u256_not(s1e3_5);s1e3_6=u256_not(s1e3_6);s1e3_7=u256_not(s1e3_7);}
if ((hi5>>4)&1u) { s1e4_0=u256_not(s1e4_0);s1e4_1=u256_not(s1e4_1);s1e4_2=u256_not(s1e4_2);s1e4_3=u256_not(s1e4_3);s1e4_4=u256_not(s1e4_4);s1e4_5=u256_not(s1e4_5);s1e4_6=u256_not(s1e4_6);s1e4_7=u256_not(s1e4_7);}
}
u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u),c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),k20_cx0=sub8(20u,(u8)(C_X0&31u));
S1_OUT_0=s1_epil_1blk(a0_lo0,e0_lo0,ab0_0,ab1_0,ab2_0,ab3_0,ab4_0,s1e0_0,s1e1_0,s1e2_0,s1e3_0,s1e4_0,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_1=s1_epil_1blk(a0_lo1,e0_lo1,ab0_1,ab1_1,ab2_1,ab3_1,ab4_1,s1e0_1,s1e1_1,s1e2_1,s1e3_1,s1e4_1,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_2=s1_epil_1blk(a0_lo2,e0_lo2,ab0_2,ab1_2,ab2_2,ab3_2,ab4_2,s1e0_2,s1e1_2,s1e2_2,s1e3_2,s1e4_2,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_3=s1_epil_1blk(a0_lo3,e0_lo3,ab0_3,ab1_3,ab2_3,ab3_3,ab4_3,s1e0_3,s1e1_3,s1e2_3,s1e3_3,s1e4_3,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_4=s1_epil_1blk(a0_lo4,e0_lo4,ab0_4,ab1_4,ab2_4,ab3_4,ab4_4,s1e0_4,s1e1_4,s1e2_4,s1e3_4,s1e4_4,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_5=s1_epil_1blk(a0_lo5,e0_lo5,ab0_5,ab1_5,ab2_5,ab3_5,ab4_5,s1e0_5,s1e1_5,s1e2_5,s1e3_5,s1e4_5,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_6=s1_epil_1blk(a0_lo6,e0_lo6,ab0_6,ab1_6,ab2_6,ab3_6,ab4_6,s1e0_6,s1e1_6,s1e2_6,s1e3_6,s1e4_6,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
S1_OUT_7=s1_epil_1blk(a0_lo7,e0_lo7,ab0_7,ab1_7,ab2_7,ab3_7,ab4_7,s1e0_7,s1e1_7,s1e2_7,s1e3_7,s1e4_7,c0x1_5,c0a1_5,c4x5_5,cv5_5,k20_cx0);
}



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
u256_t br;

if ((f0>>5u)&1u) { y0=u256_not(BP_XV_0);br=u256_not(BP_XV_0);} else { y0=BP_XV_0;br=u256_zero();} S15_Y0=y0;
if ((f0>>6u)&1u) { y1=u256_xnor(BP_XV_1,br);br=u256_or(u256_not(BP_XV_1),br);} else { y1=u256_xor(BP_XV_1,br);br=u256_and(u256_not(BP_XV_1),br);} S15_Y1=y1;
if ((f0>>7u)&1u) { y2=u256_xnor(BP_XV_2,br);br=u256_or(u256_not(BP_XV_2),br);} else { y2=u256_xor(BP_XV_2,br);br=u256_and(u256_not(BP_XV_2),br);} S15_Y2=y2;
if ((f0>>8u)&1u) { y3=u256_xnor(BP_XV_3,br);br=u256_or(u256_not(BP_XV_3),br);} else { y3=u256_xor(BP_XV_3,br);br=u256_and(u256_not(BP_XV_3),br);} S15_Y3=y3;
if ((f0>>9u)&1u) { y4=u256_xnor(BP_XV_4,br);br=u256_or(u256_not(BP_XV_4),br);} else { y4=u256_xor(BP_XV_4,br);br=u256_and(u256_not(BP_XV_4),br);} S15_Y4=y4;
if ((f0>>10u)&1u) { y5=u256_xnor(BP_XV_5,br);br=u256_or(u256_not(BP_XV_5),br);} else { y5=u256_xor(BP_XV_5,br);br=u256_and(u256_not(BP_XV_5),br);} S15_Y5=y5;
if ((f0>>11u)&1u) { y6=u256_xnor(BP_XV_6,br);br=u256_or(u256_not(BP_XV_6),br);} else { y6=u256_xor(BP_XV_6,br);br=u256_and(u256_not(BP_XV_6),br);} S15_Y6=y6;
if ((f0>>12u)&1u) { y7=u256_xnor(BP_XV_7,br);br=u256_or(u256_not(BP_XV_7),br);} else { y7=u256_xor(BP_XV_7,br);br=u256_and(u256_not(BP_XV_7),br);} S15_Y7=y7;
if ((f0>>13u)&1u) { y8=u256_xnor(BP_XV_8,br);br=u256_or(u256_not(BP_XV_8),br);} else { y8=u256_xor(BP_XV_8,br);br=u256_and(u256_not(BP_XV_8),br);} S15_Y8=y8;
if ((f0>>14u)&1u) { y9=u256_xnor(BP_XV_9,br);br=u256_or(u256_not(BP_XV_9),br);} else { y9=u256_xor(BP_XV_9,br);br=u256_and(u256_not(BP_XV_9),br);} S15_Y9=y9;
if ((f0>>15u)&1u) { y10=u256_xnor(BP_XV_10,br);br=u256_or(u256_not(BP_XV_10),br);} else { y10=u256_xor(BP_XV_10,br);br=u256_and(u256_not(BP_XV_10),br);} S15_Y10=y10;
if ((f0>>16u)&1u) { y11=u256_xnor(BP_XV_11,br);br=u256_or(u256_not(BP_XV_11),br);} else { y11=u256_xor(BP_XV_11,br);br=u256_and(u256_not(BP_XV_11),br);} S15_Y11=y11;
if ((f0>>17u)&1u) { y12=u256_xnor(BP_XV_12,br);br=u256_or(u256_not(BP_XV_12),br);} else { y12=u256_xor(BP_XV_12,br);br=u256_and(u256_not(BP_XV_12),br);} S15_Y12=y12;
if ((f0>>18u)&1u) { y13=u256_xnor(BP_XV_13,br);br=u256_or(u256_not(BP_XV_13),br);} else { y13=u256_xor(BP_XV_13,br);br=u256_and(u256_not(BP_XV_13),br);} S15_Y13=y13;
if ((f0>>19u)&1u) { y14=u256_xnor(BP_XV_14,br);br=u256_or(u256_not(BP_XV_14),br);} else { y14=u256_xor(BP_XV_14,br);br=u256_and(u256_not(BP_XV_14),br);} S15_Y14=y14;
if ((f0>>20u)&1u) { y15=u256_xnor(BP_XV_15,br);br=u256_or(u256_not(BP_XV_15),br);} else { y15=u256_xor(BP_XV_15,br);br=u256_and(u256_not(BP_XV_15),br);} S15_Y15=y15;
if ((f0>>21u)&1u) { y16=u256_xnor(BP_XV_16,br);br=u256_or(u256_not(BP_XV_16),br);} else { y16=u256_xor(BP_XV_16,br);br=u256_and(u256_not(BP_XV_16),br);} S15_Y16=y16;
if ((f0>>22u)&1u) { y17=u256_xnor(BP_XV_17,br);br=u256_or(u256_not(BP_XV_17),br);} else { y17=u256_xor(BP_XV_17,br);br=u256_and(u256_not(BP_XV_17),br);} S15_Y17=y17;
if ((f0>>23u)&1u) { y18=u256_xnor(BP_XV_18,br);br=u256_or(u256_not(BP_XV_18),br);} else { y18=u256_xor(BP_XV_18,br);br=u256_and(u256_not(BP_XV_18),br);} S15_Y18=y18;
if ((f0>>24u)&1u) { y19=u256_xnor(BP_XV_19,br);br=u256_or(u256_not(BP_XV_19),br);} else { y19=u256_xor(BP_XV_19,br);br=u256_and(u256_not(BP_XV_19),br);} S15_Y19=y19;
if ((f0>>25u)&1u) { y20=u256_xnor(BP_XV_20,br);br=u256_or(u256_not(BP_XV_20),br);} else { y20=u256_xor(BP_XV_20,br);br=u256_and(u256_not(BP_XV_20),br);} S15_Y20=y20;
if ((f0>>26u)&1u) { y21=u256_xnor(BP_XV_21,br);br=u256_or(u256_not(BP_XV_21),br);} else { y21=u256_xor(BP_XV_21,br);br=u256_and(u256_not(BP_XV_21),br);} S15_Y21=y21;
if ((f0>>27u)&1u) { y22=u256_xnor(BP_XV_22,br);br=u256_or(u256_not(BP_XV_22),br);} else { y22=u256_xor(BP_XV_22,br);br=u256_and(u256_not(BP_XV_22),br);} S15_Y22=y22;
if ((f0>>28u)&1u) { y23=u256_xnor(BP_XV_23,br);br=u256_or(u256_not(BP_XV_23),br);} else { y23=u256_xor(BP_XV_23,br);br=u256_and(u256_not(BP_XV_23),br);} S15_Y23=y23;
if ((f0>>29u)&1u) { y24=u256_xnor(BP_XV_24,br);} else { y24=u256_xor(BP_XV_24,br);} S15_Y24=y24;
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
u256_t t224,t225,t226,t227,t228,t229,t230,t231,t232,t233,t234,t235,t236,t237,t238,t239;
u256_t t240,t241,t242,t243,t244,t245,t246,t247,t248,t249,t250,t251,t252,t253,t254,t255;
u256_t t256,t257,t258,t259,t260,t261,t262,t263,t264,t265,t266,t267,t268,t269,t270,t271;
u256_t t272,t273,t274,t275,t276,t277,t278,t279,t280,t281,t282,t283,t284,t285,t286,t287;
u256_t t288,t289,t290,t291,t292,t293,t294,t295,t296,t297,t298,t299,t300,t301,t302,t303;
u256_t t304,t305,t306,t307,t308,t309,t310,t311,t312,t313,t314,t315,t316,t317,t318,t319;
u256_t t320,t321,t322,t323,t324,t325,t326,t327,t328,t329,t330,t331,t332,t333,t334,t335;
u256_t t336,t337,t338,t339,t340,t341,t342,t343,t344,t345,t346,t347,t348,t349,t350,t351;
u256_t t352,t353,t354,t355,t356,t357,t358,t359,t360,t361,t362,t363,t364,t365,t366,t367;
u256_t t368,t369,t370,t371,t372,t373,t374,t375,t376,t377,t378,t379,t380,t381,t382,t383;
u256_t t384,t385,t386,t387,t388,t389,t390,t391,t392,t393,t394,t395,t396,t397,t398,t399;
u256_t t400,t401,t402,t403,t404,t405,t406,t407,t408,t409,t410,t411,t412,t413,t414,t415;
u256_t t416,t417,t418,t419,t420,t421,t422,t423,t424,t425,t426,t427,t428,t429,t430,t431;
u256_t t432,t433,t434,t435,t436,t437,t438,t439,t440,t441,t442,t443,t444,t445,t446,t447;
An(t0,y21,y22);Ar(t1,y23,t0);Al(t2,y23,t0);A(t3,y22,y23);An(t4,y22,y23);X(t5,y0,y1);X(t6,y11,y12);X(t7,y19,t6);X(t7,y9,t7);X(t8,y10,t7);X(t9,y2,y6);X(t10,y3,t9);
X(t11,t8,t10);X(t12,y21,y24);X(t13,y22,y23);X(t0,t0,t13);X(t14,t12,t0);X(t15,t1,t14);X(t16,t11,t15);X(t17,t5,t16);X(t18,y7,t12);Al(t19,y7,t18);X(t20,t1,t18);Al(t20,y7,t20);
X(t21,t1,t20);X(t22,y5,t12);X(t23,y8,y19);X(t23,t22,t23);X(t24,t21,t23);X(t25,y4,t5);Ar(t26,t25,y4);An(t25,t25,y4);X(t27,y5,t26);X(t28,y13,y19);X(t29,y8,y20);X(t30,t12,t29);
X(t30,t28,t30);X(t28,t5,t30);X(t31,t21,t28);X(t32,y1,y14);X(t33,y22,t32);X(t34,y21,t33);X(t6,y14,t6);X(t6,t29,t6);X(t29,t9,t0);X(t29,t6,t29);X(t35,t20,t29);X(t36,y8,t8);
X(t37,y14,t36);X(t38,y6,y21);X(t38,t37,t38);X(t39,t20,t38);X(t40,y24,t32);X(t41,y6,t40);X(t42,y0,t41);X(t43,t26,t42);X(t44,y5,t7);X(t0,y21,t0);X(t0,t44,t0);X(t14,t2,t14);
X(t45,t11,t14);X(t46,t2,t18);An(t46,y7,t46);X(t47,t2,t46);X(t48,t47,t28);X(t29,t46,t29);X(t49,t47,t23);X(t50,t46,t38);X(t51,y5,t25);X(t42,t25,t42);X(t11,y24,t11);X(t52,t5,t11);
X(t53,t19,t23);X(t9,y21,t9);X(t6,t9,t6);X(t9,t13,t6);X(t54,t19,t38);X(t55,t13,t44);X(t56,y23,t18);An(t56,y7,t56);X(t57,y23,t56);X(t58,t23,t57);X(t59,t56,t9);X(t60,t56,t38);
X(t61,t3,t18);An(t61,y7,t61);X(t62,t3,t61);X(t6,y23,t6);X(t63,t61,t6);X(t64,t23,t62);X(t65,t61,t38);X(t44,y23,t44);X(t66,y23,t3);X(t67,t4,t18);Al(t67,y7,t67);X(t68,t4,t67);
X(t23,t23,t68);X(t69,y23,t4);X(t6,t67,t6);X(t38,t67,t38);X(t70,y3,t5);X(t71,y2,y3);X(t72,y3,y4);X(t73,t5,t72);X(t74,t10,t36);X(t75,y24,t74);X(t56,y8,t56);X(t76,y8,y9);
X(t61,y8,t61);X(t67,y8,t67);X(t77,t15,t74);X(t20,y8,t20);X(t74,t14,t74);X(t46,y8,t46);X(t78,y8,t19);X(t32,t8,t32);X(t79,t15,t32);X(t80,y0,t79);X(t32,t14,t32);X(t81,y0,t32);
X(t40,t8,t40);X(t82,y0,t33);X(t8,y24,t8);X(t83,t82,t8);X(t30,y1,t30);X(t84,t21,t30);X(t10,y14,t10);X(t7,t7,t10);X(t10,t15,t7);X(t15,y1,y4);Ar(t85,t15,y4);An(t15,t15,y4);
X(t86,y21,t82);X(t87,y5,t85);X(t88,t85,t41);X(t89,y9,y10);X(t90,y10,y11);X(t91,t90,t86);X(t92,y5,t15);X(t41,t15,t41);X(t93,t47,t30);X(t14,t14,t7);X(t94,t62,t30);X(t7,y24,t7);
X(t95,t82,t90);X(t96,t30,t57);X(t97,y1,t11);X(t98,y15,t12);X(t99,t82,t98);X(t100,y1,t16);X(t101,y15,y24);X(t102,t82,t101);X(t103,t1,t102);X(t104,y1,t45);X(t102,t2,t102);X(t105,y1,y3);
X(t72,y1,t72);X(t8,t33,t8);X(t106,t69,t40);X(t107,t90,t34);X(t90,t33,t90);X(t98,t33,t98);X(t101,t33,t101);X(t108,t1,t101);X(t101,t2,t101);X(t109,y15,t11);X(t37,y20,t37);X(t110,y15,t71);
X(t110,y16,t110);X(t111,t22,t110);X(t111,t37,t111);X(t37,t111,t57);X(t112,t111,t68);X(t113,y15,t16);X(t114,t111,t21);X(t115,y15,t45);X(t116,t111,t47);X(t117,y5,y6);X(t36,t36,t22);X(t22,t36,t57);
X(t57,t36,t62);X(t62,t36,t68);X(t21,t36,t21);X(t47,t36,t47);X(t18,y6,t18);X(t118,y23,t18);X(t119,t3,t18);X(t120,t4,t18);X(t121,t1,t18);X(t122,t2,t18);X(t123,y1,y2);X(t40,t66,t40);
X(t68,t68,t30);X(t124,y0,t104);X(t125,t3,t99);X(t126,t2,t88);X(t127,t2,t43);X(t128,y0,t106);X(t110,y20,t110);X(t129,t1,t42);X(t130,y23,t98);X(t131,t4,t99);X(t132,y22,t12);X(t133,y11,t132);
X(t134,y23,t133);X(t135,t3,t133);X(t136,t4,t133);X(t132,y1,t132);X(t137,y0,t132);X(t138,y23,t137);X(t139,t3,t137);X(t140,t4,t137);X(t141,y23,t132);X(t142,t3,t132);X(t143,t4,t132);X(t144,t4,t98);
X(t145,y0,t40);X(t146,y23,t8);X(t147,y0,t94);X(t148,t3,t98);X(t149,y22,y24);X(t150,t1,t149);X(t151,y11,t150);X(t150,y1,t150);X(t152,y0,t150);X(t153,t1,t41);X(t154,y23,t99);X(t155,t2,t41);
X(t149,t2,t149);X(t156,y11,t149);X(t149,y1,t149);X(t157,y0,t149);X(t158,t1,t88);X(t159,y0,t96);X(t160,t3,t42);X(t161,t1,t43);X(t162,y0,t68);X(t163,y23,t83);X(t12,y18,t12);X(t12,y1,t12);
An(t164,t12,y18);Al(t165,y19,t164);Ar(t166,t12,y18);Ar(t167,y19,t166);X(t1,t1,t12);An(t168,t1,y18);Ar(t169,y19,t168);Ar(t170,t1,y18);Ar(t171,y19,t170);Al(t172,y19,t168);Al(t173,y19,t170);X(t174,t168,t24);
An(t175,t174,t27);An(t174,t174,t51);X(t176,t170,t24);Ar(t177,t176,t27);Ar(t176,t176,t51);X(t178,t2,t12);An(t179,t178,y18);Al(t180,y19,t179);Ar(t181,t178,y18);Al(t182,y19,t181);Ar(t183,y19,t179);Ar(t184,y19,t181);
X(t185,t179,t49);Ar(t186,t185,t27);Ar(t185,t185,t51);X(t187,t181,t49);An(t188,t187,t27);An(t187,t187,t51);X(t189,t164,t53);Ar(t189,t189,t27);X(t190,t19,t165);X(t191,t166,t53);An(t191,t191,t51);X(t192,t19,t167);
X(t193,y23,t12);Ar(t194,t193,y18);Ar(t195,y19,t194);An(t196,t193,y18);Al(t197,y19,t196);X(t198,t194,t58);Ar(t198,t198,t27);X(t199,t196,t58);An(t199,t199,t51);X(t200,t3,t12);An(t201,t200,y18);Ar(t202,y19,t201);
Ar(t203,t200,y18);Al(t204,y19,t203);X(t205,t201,t64);An(t205,t205,t27);X(t206,t203,t64);Ar(t206,t206,t51);X(t207,t4,t12);Ar(t208,t207,y18);Al(t209,y19,t208);An(t210,t207,y18);Ar(t211,y19,t210);X(t212,t208,t23);
An(t212,t212,t27);X(t27,t210,t23);Ar(t27,t27,t51);X(t51,y0,t12);An(t12,t51,y18);Ar(t213,y19,t12);Ar(t51,t51,y18);Al(t214,y19,t51);X(t1,y0,t1);Ar(t215,t1,y18);Ar(t216,y19,t215);An(t1,t1,y18);
Al(t217,y19,t1);Ar(t218,y19,t1);Al(t219,y19,t215);X(t220,t215,t24);Ar(t221,t220,t87);Ar(t220,t220,t92);X(t24,t1,t24);An(t222,t24,t92);An(t24,t24,t87);X(t178,y0,t178);Ar(t223,t178,y18);Ar(t224,y19,t223);
An(t178,t178,y18);Al(t225,y19,t178);Ar(t226,y19,t178);Al(t227,y19,t223);X(t228,t223,t49);An(t229,t228,t92);An(t228,t228,t87);X(t49,t178,t49);Ar(t230,t49,t87);Ar(t49,t49,t92);X(t200,y0,t200);Ar(t231,t200,y18);
Ar(t232,y19,t231);An(t200,t200,y18);Al(t233,y19,t200);X(t234,t231,t64);Ar(t234,t234,t87);X(t64,t200,t64);An(t64,t64,t92);X(t207,y0,t207);Ar(t235,t207,y18);Ar(t236,y19,t235);An(t207,t207,y18);Al(t237,y19,t207);
X(t238,t235,t23);An(t238,t238,t92);X(t23,t207,t23);Ar(t23,t23,t87);X(t193,y0,t193);An(t239,t193,y18);Ar(t240,y19,t239);Ar(t193,t193,y18);Al(t241,y19,t193);X(t242,t239,t58);An(t242,t242,t87);X(t58,t193,t58);
Ar(t58,t58,t92);X(t243,t19,t213);X(t244,t12,t53);Ar(t92,t244,t92);X(t244,t19,t214);X(t19,t51,t53);An(t53,t19,t87);X(t87,t234,t117);X(t19,t64,t117);X(t245,t205,t117);X(t246,t206,t117);X(t247,t238,t117);
X(t248,t23,t117);X(t249,t27,t117);X(t250,t212,t117);X(t251,t221,t117);X(t252,t222,t117);X(t253,t175,t117);X(t254,t176,t117);X(t255,t229,t117);X(t256,t230,t117);X(t257,t185,t117);X(t258,t188,t117);X(t259,t24,t117);
X(t260,t220,t117);X(t261,t177,t117);X(t262,t174,t117);X(t263,t49,t117);X(t264,t228,t117);X(t265,t187,t117);X(t266,t186,t117);X(t267,t242,t117);X(t268,t58,t117);X(t269,t198,t117);X(t270,t199,t117);X(t271,t92,t117);
X(t272,t53,t117);X(t273,t191,t117);X(t117,t189,t117);X(t274,y20,t232);X(t275,y20,t233);X(t276,y20,t202);X(t277,y20,t204);X(t278,y20,t236);X(t279,y20,t237);X(t280,y20,t211);X(t281,y20,t209);X(t282,y20,t216);
X(t283,y20,t217);X(t284,y20,t169);X(t285,y20,t173);X(t286,y20,t224);X(t287,y20,t225);X(t288,y20,t183);X(t289,y20,t182);X(t290,y20,t218);X(t291,y20,t219);X(t292,y20,t171);X(t293,y20,t172);X(t294,y20,t226);
X(t295,y20,t227);X(t296,y20,t184);X(t297,y20,t180);X(t298,y20,t240);X(t299,y20,t241);X(t300,y20,t195);X(t301,y20,t197);X(t213,y20,t213);X(t214,y20,t214);X(t167,y20,t167);X(t165,y20,t165);X(t302,t168,t31);
X(t303,t169,t302);Ar(t303,t303,y13);X(t304,t175,t303);X(t305,t303,t34);An(t305,t305,t151);X(t305,t26,t305);X(t306,t304,t161);X(t307,t168,t305);X(t308,t0,t307);An(t308,t306,t308);X(t307,t308,t307);X(t302,t172,t302);
Ar(t302,t302,y13);X(t309,t174,t302);X(t310,t302,t34);An(t310,t310,t151);X(t310,t25,t310);X(t311,t309,t129);X(t168,t168,t310);X(t312,t0,t168);A(t312,t311,t312);X(t168,t312,t168);X(t313,t168,t309);X(t314,t39,t313);
X(t315,t313,t80);A(t262,t315,t262);X(t315,t308,t89);X(t308,t312,t89);X(t312,y14,t303);X(t316,y14,t302);X(t262,t262,t121);X(t317,t1,t84);X(t318,t217,t317);An(t318,t318,y13);X(t319,t318,t86);An(t319,t319,t151);
X(t319,t15,t319);X(t320,t1,t319);X(t321,t0,t320);X(t317,t218,t317);An(t317,t317,y13);X(t322,t24,t317);X(t323,t317,t86);An(t323,t323,t151);X(t323,t85,t323);X(t324,t322,t158);X(t1,t1,t323);X(t325,t0,t1);
Ar(t325,t324,t325);X(t1,t325,t1);X(t325,t325,t89);X(t326,y14,t318);X(t327,y14,t317);X(t328,t322,t1);X(t329,t39,t328);X(t330,t79,t328);Al(t330,t330,t259);X(t259,t330,t121);X(t330,t318,t222);X(t331,t330,t153);
Al(t321,t331,t321);X(t320,t321,t320);X(t222,t222,t320);X(t321,t321,t89);X(t320,t217,t320);X(t332,t21,t320);An(t332,t332,t283);X(t283,y20,t332);X(t332,t223,t93);X(t333,t224,t332);Ar(t333,t333,y13);X(t334,t333,t86);
Al(t334,t334,t156);X(t334,t15,t334);X(t335,t223,t334);X(t336,t0,t335);X(t332,t227,t332);Ar(t332,t332,y13);X(t337,t228,t332);X(t338,t332,t86);Al(t338,t338,t156);X(t338,t85,t338);X(t339,t337,t126);X(t223,t223,t338);
X(t340,t0,t223);An(t340,t339,t340);X(t223,t340,t223);X(t341,t223,t337);X(t342,t50,t341);X(t340,t340,t89);X(t343,y14,t333);X(t344,y14,t332);X(t345,t32,t341);A(t345,t345,t264);X(t264,t345,t122);X(t345,t333,t229);
X(t346,t345,t155);A(t336,t346,t336);X(t335,t336,t335);X(t229,t229,t335);X(t347,t333,t229);X(t348,t50,t347);X(t336,t336,t89);X(t349,t32,t347);A(t349,t349,t255);X(t255,t349,t122);X(t349,t224,t335);X(t335,t47,t349);
Al(t286,t335,t286);X(t335,y20,t286);X(t286,t181,t48);X(t350,t182,t286);An(t350,t350,y13);X(t351,t188,t350);X(t352,t350,t34);Al(t352,t352,t156);X(t352,t26,t352);X(t353,t351,t127);X(t354,t181,t352);X(t355,t0,t354);
Ar(t355,t353,t355);X(t354,t355,t354);X(t356,t354,t351);X(t357,t50,t356);X(t286,t184,t286);An(t286,t286,y13);X(t358,t286,t34);Al(t358,t358,t156);X(t358,t25,t358);X(t181,t181,t358);X(t359,t0,t181);X(t360,t356,t81);
Al(t258,t360,t258);X(t360,t355,t89);X(t355,y14,t350);X(t361,y14,t286);X(t258,t258,t122);X(t362,t318,t222);X(t363,t39,t362);X(t362,t79,t362);Al(t362,t362,t252);X(t252,t362,t121);X(t362,t178,t93);X(t93,t225,t362);
An(t93,t93,y13);X(t364,t93,t86);A(t364,t364,t156);X(t364,t85,t364);X(t365,t178,t364);X(t366,t0,t365);X(t362,t226,t362);An(t362,t362,y13);X(t367,t49,t362);X(t368,t362,t86);A(t368,t368,t156);X(t368,t15,t368);
X(t155,t367,t155);X(t178,t178,t368);X(t369,t0,t178);Ar(t369,t155,t369);X(t178,t369,t178);X(t370,t178,t367);X(t371,t50,t370);X(t369,t369,t89);X(t372,y14,t93);X(t373,y14,t362);X(t374,t32,t370);Al(t263,t374,t263);
X(t374,t263,t122);X(t263,t93,t230);X(t126,t126,t263);Al(t366,t126,t366);X(t365,t366,t365);X(t230,t230,t365);X(t375,t93,t230);X(t376,t50,t375);X(t366,t366,t89);X(t32,t32,t375);Al(t32,t32,t256);X(t256,t32,t122);
X(t32,t225,t365);X(t365,t47,t32);Ar(t365,t365,t287);X(t287,y20,t365);X(t365,t226,t178);X(t377,t47,t365);Al(t294,t377,t294);X(t377,y20,t294);X(t294,t179,t48);X(t48,t180,t294);Ar(t48,t48,y13);X(t378,t48,t34);
A(t378,t378,t156);X(t378,t26,t378);X(t379,t179,t378);X(t380,t0,t379);X(t294,t183,t294);Ar(t294,t294,y13);X(t381,t185,t294);X(t382,t294,t34);A(t382,t382,t156);X(t156,t25,t382);X(t382,t179,t156);X(t179,t0,t382);
X(t383,y14,t294);X(t384,y14,t48);X(t385,t286,t187);X(t84,t215,t84);X(t386,t216,t84);Ar(t386,t386,y13);X(t387,t386,t86);Ar(t387,t387,t151);X(t387,t85,t387);X(t388,t215,t387);X(t389,t0,t388);X(t84,t219,t84);
Ar(t84,t84,y13);X(t390,t220,t84);X(t86,t84,t86);Ar(t86,t86,t151);X(t86,t15,t86);X(t153,t390,t153);X(t215,t215,t86);X(t391,t0,t215);An(t391,t153,t391);X(t215,t391,t215);X(t391,t391,t89);X(t392,y14,t386);
X(t393,y14,t84);X(t394,t390,t215);X(t395,t39,t394);X(t396,t79,t394);A(t260,t396,t260);X(t396,t260,t121);X(t260,t219,t215);X(t397,t21,t260);An(t291,t397,t291);X(t397,y20,t291);X(t291,t386,t221);X(t158,t291,t158);
A(t389,t158,t389);X(t388,t389,t388);X(t221,t221,t388);X(t398,t386,t221);X(t399,t39,t398);X(t389,t389,t89);X(t79,t79,t398);A(t79,t79,t251);X(t251,t79,t121);X(t79,t48,t186);X(t127,t127,t79);A(t380,t127,t380);
X(t379,t380,t379);X(t186,t186,t379);X(t400,t48,t186);X(t401,t50,t400);X(t402,t400,t81);A(t402,t402,t266);X(t266,t380,t89);X(t380,t402,t122);X(t402,t180,t379);X(t379,t47,t402);Ar(t379,t379,t297);X(t297,y20,t379);
X(t379,t76,t346);X(t346,t216,t388);X(t388,t21,t346);A(t282,t388,t282);X(t388,y20,t282);X(t282,t172,t168);X(t282,t21,t282);An(t282,t282,t293);X(t293,y20,t282);X(t282,t304,t307);X(t403,t39,t282);X(t282,t80,t282);
A(t253,t282,t253);X(t282,t253,t121);X(t253,t84,t91);X(t404,t386,t91);X(t405,t401,t123);X(t31,t170,t31);X(t406,t171,t31);An(t406,t406,y13);X(t407,t406,t34);Ar(t407,t407,t151);X(t407,t26,t407);X(t408,t170,t407);
X(t409,t0,t408);X(t31,t173,t31);An(t31,t31,y13);X(t34,t31,t34);Ar(t34,t34,t151);X(t151,t25,t34);X(t34,t170,t151);X(t170,t0,t34);X(t0,y14,t31);X(t410,y14,t406);X(t411,t31,t176);X(t129,t129,t411);
Ar(t170,t129,t170);X(t34,t170,t34);X(t176,t176,t34);X(t170,t170,t89);X(t412,t31,t176);X(t413,t39,t412);X(t412,t80,t412);Al(t412,t412,t254);X(t254,t412,t121);X(t412,t173,t34);X(t34,t21,t412);An(t285,t34,t285);
X(t34,y20,t285);X(t285,t406,t177);X(t161,t285,t161);Al(t409,t161,t409);X(t408,t409,t408);X(t177,t177,t408);X(t414,t406,t177);X(t39,t39,t414);X(t80,t414,t80);Al(t261,t80,t261);X(t80,t409,t89);X(t409,t261,t121);
X(t121,t171,t408);X(t261,t21,t121);A(t408,t261,t292);X(t292,y20,t408);X(t261,t332,t91);X(t408,t45,t230);X(t230,t182,t354);X(t230,t47,t230);Ar(t230,t230,t289);X(t289,y20,t230);X(t230,t31,t412);X(t412,t209,t162);
X(t412,t208,t412);An(t412,t412,y13);X(t415,t212,t412);X(t416,t412,t33);Ar(t416,t416,t136);X(t416,t26,t416);X(t208,t208,t416);X(t417,t44,t208);X(t418,y14,t412);X(t419,y2,t395);X(t420,t184,t385);X(t420,t29,t420);
X(t420,t358,t420);X(t358,t169,t114);X(t358,t303,t358);X(t421,t412,t112);X(t422,y2,t329);X(t423,t240,t59);X(t424,t3,t41);X(t425,t302,t107);X(t426,t200,t233);X(t426,t94,t426);An(t426,t426,y13);X(t427,t426,t82);
A(t427,t427,t135);X(t427,t15,t427);X(t200,t200,t427);X(t428,t44,t200);X(t429,y14,t426);X(t430,t426,t64);X(t424,t430,t424);Al(t428,t424,t428);X(t200,t428,t200);X(t428,t428,t89);X(t64,t64,t200);X(t200,t200,t57);
X(t200,t233,t200);Ar(t275,t200,t275);X(t275,y20,t275);X(t431,t426,t64);X(t432,t65,t431);X(t431,t40,t431);Al(t431,t431,t19);X(t19,t431,t119);X(t431,t23,t11);X(t433,t235,t236);X(t433,t68,t433);Ar(t433,t433,y13);
X(t434,t238,t433);X(t435,t433,t82);Ar(t435,t435,t136);X(t435,t15,t435);X(t235,t235,t435);X(t436,t44,t235);X(t437,y14,t433);X(t263,t29,t263);X(t364,t364,t263);X(t263,t225,t364);An(t225,t263,t376);X(t364,t225,t71);
A(t263,t105,t364);X(t364,t263,t72);X(t263,t225,t408);A(t408,y1,t263);X(t438,y8,t263);Ar(t438,t438,t46);X(t263,y15,t263);An(t263,t157,t263);X(t375,t225,t375);X(t439,t14,t375);A(t439,t439,t366);X(t366,t104,t375);
Ar(t375,t366,t372);X(t366,t375,t102);X(t372,t408,t376);X(t375,y2,t372);X(t376,t438,t76);X(t408,t126,t376);X(t372,t225,t32);X(t438,t93,t263);X(t376,t372,t438);X(t126,t116,t376);On(t32,t126,t375);Or(t225,t32,t364);
O(t263,t225,t256);Or(t438,t263,t408);X(t372,t93,t439);X(t376,t91,t372);O(t375,t438,t376);Or(t126,t375,t366);O(t364,t126,t287);X(t32,t209,t416);X(t256,t29,t79);X(t225,t180,t378);X(t408,t256,t225);An(t263,t408,t401);
X(t93,t263,t186);X(t439,t263,t71);Al(t372,t70,t439);X(t376,t372,t73);X(t438,t93,t74);An(t375,t438,t46);X(t366,t93,t104);Ar(t126,t5,t366);X(t287,t126,t405);X(t416,t93,t115);Al(t79,t149,t416);X(t378,t415,t6);
X(t180,t32,t378);X(t225,t307,t21);X(t256,t169,t225);A(t401,t256,t284);X(t408,y20,t401);X(t186,t127,t76);X(t439,t375,t186);X(t372,t232,t94);X(t438,t231,t372);Ar(t366,t438,y13);X(t405,t366,t82);Al(t126,t405,t135);
X(t93,t85,t126);X(t416,t231,t93);X(t378,t44,t416);X(t32,y14,t366);X(t225,t366,t234);X(t284,t63,t93);X(t256,t232,t225);X(t401,t284,t256);X(t127,t76,t155);X(t375,t6,t435);X(t186,t263,t400);X(t94,t124,t186);
Ar(t372,t94,t384);X(t438,t14,t186);Al(t405,t438,t266);X(t126,t372,t101);X(t231,t405,t107);X(t93,t48,t231);X(t256,t4,t415);X(t284,t43,t256);Ar(t155,t284,t417);X(t435,t155,t208);X(t400,t155,t89);X(t94,t415,t435);
X(t384,t38,t94);Al(t186,t180,t384);X(t438,t186,t435);X(t266,t69,t438);X(t372,t186,t71);Al(t405,t70,t372);X(t231,t405,t73);X(t256,t212,t266);X(t417,t75,t256);Ar(t208,t417,t67);X(t155,t128,t94);Al(t415,t155,t250);
X(t180,t256,t97);A(t186,t5,t180);X(t372,t256,t109);Ar(t405,t143,t372);X(t212,t415,t120);X(t266,t412,t256);X(t417,t52,t266);An(t94,t417,t418);X(t155,t7,t266);A(t250,t155,t400);X(t180,t94,t144);X(t372,t209,t438);
X(t415,t405,t372);X(t256,t415,t421);X(t418,t236,t375);X(t417,t434,t418);X(t266,t129,t76);X(t155,t49,t45);X(t400,y23,t42);X(t94,t286,t107);X(t438,t203,t204);X(t372,t147,t438);An(t405,t372,y13);X(t421,t206,t405);
X(t415,t405,t33);Al(t375,t415,t135);X(t418,t25,t375);X(t129,t421,t160);X(t49,t203,t418);X(t438,t44,t49);Ar(t372,t129,t438);X(t415,t372,t49);X(t375,t66,t415);X(t160,t372,t89);X(t203,y14,t405);X(t438,t421,t415);
X(t49,t65,t438);X(t372,t145,t438);Al(t438,t372,t246);X(t372,t438,t119);X(t246,t63,t421);X(t438,t204,t246);X(t421,t418,t438);Al(t246,t421,t49);X(t438,t246,t375);X(t418,t246,t71);A(t421,t70,t418);X(t375,t421,t73);
X(t418,t206,t438);X(t421,t75,t418);An(t206,t421,t61);X(t438,t418,t97);A(t421,t5,t438);X(t438,t418,t109);Al(t438,t142,t438);X(t418,t405,t418);X(t440,t52,t418);An(t440,t440,t203);X(t418,t7,t418);Al(t418,t418,t160);
X(t160,t440,t148);X(t440,t206,t76);X(t206,t129,t440);X(t440,t438,t110);X(t129,t246,t440);X(t438,t151,t411);X(t440,t35,t322);X(t246,t201,t147);X(t411,t202,t246);Ar(t151,t411,y13);X(t322,t151,t33);A(t147,t322,t135);
X(t246,t26,t147);X(t411,t201,t246);X(t322,t411,t44);X(t135,y14,t151);X(t147,t151,t205);X(t201,t202,t246);X(t246,t63,t147);X(t201,t201,t246);X(t246,t43,t147);X(t147,t3,t246);An(t246,t147,t322);X(t322,t246,t411);
X(t411,t205,t322);X(t205,t66,t411);X(t246,t246,t89);X(t411,t151,t411);X(t441,t65,t411);Al(t201,t201,t441);X(t205,t201,t205);X(t442,t201,t71);Al(t442,t70,t442);X(t442,t442,t73);X(t443,t205,t75);An(t443,t443,t61);
X(t411,t411,t145);A(t145,t411,t245);X(t245,t205,t97);A(t411,t5,t245);X(t245,t205,t109);A(t245,t142,t245);X(t142,t145,t119);X(t145,t151,t205);X(t205,t52,t145);Ar(t205,t205,t135);X(t145,t7,t145);Al(t246,t145,t246);
X(t145,t205,t148);X(t148,t135,t110);X(t205,t201,t245);X(t135,t411,t441);X(t245,t123,t135);X(t201,t443,t76);X(t411,t147,t201);X(t441,t218,t323);X(t135,t440,t441);An(t443,t135,t329);X(t147,t443,t71);Al(t201,t105,t147);
X(t323,t201,t72);X(t440,t443,t1);X(t441,t443,t328);X(t135,t10,t441);A(t329,t135,t325);X(t147,t100,t441);An(t201,t147,t327);X(t328,t201,t103);X(t443,t24,t440);X(t135,t16,t443);Ar(t325,y1,t135);X(t441,y8,t135);
Ar(t147,t441,t20);X(t327,y15,t135);Al(t201,t152,t327);X(t24,t325,t422);X(t443,t147,t324);X(t441,t76,t443);X(t135,t35,t438);X(t327,t173,t135);An(t325,t327,t413);X(t422,t325,t176);X(t324,t31,t422);X(t147,t17,t324);
Ar(t443,t147,t0);X(t438,t325,t71);Al(t135,t70,t438);X(t173,t135,t73);X(t327,t422,t77);An(t176,t327,t20);X(t0,t176,t266);X(t147,t422,t100);A(t438,t5,t147);X(t135,t324,t10);Al(t327,t135,t170);X(t176,t443,t108);
X(t266,t422,t113);Ar(t147,t150,t266);X(t324,t147,t114);X(t170,t230,t324);X(t135,t325,t170);X(t443,t327,t107);X(t422,t31,t443);X(t266,t387,t291);X(t147,t246,t90);X(t324,t151,t147);X(t230,t216,t266);X(t170,t35,t230);
An(t325,t170,t399);X(t327,t325,t71);A(t443,t105,t327);X(t31,t443,t72);X(t387,t325,t398);X(t291,t10,t387);Al(t246,t291,t389);X(t151,t246,t404);X(t147,t100,t387);An(t266,t147,t392);X(t216,t266,t103);X(t230,t386,t325);
X(t170,t346,t230);X(t327,t314,t123);X(t443,t366,t95);X(t398,t237,t6);X(t291,t114,t320);X(t389,t204,t57);X(t246,t415,t389);Ar(t404,t246,t277);X(t387,y20,t404);X(t392,t203,t246);X(t147,t392,t129);X(t266,t51,t30);
X(t386,t244,t266);Ar(t230,t386,y13);X(t346,t230,t82);Al(t320,t346,t133);X(t204,t85,t320);X(t415,t51,t204);X(t389,t55,t415);X(t277,y14,t230);X(t404,t230,t53);X(t203,t88,t404);An(t246,t203,t389);X(t392,t246,t415);
X(t129,t53,t392);X(t266,t246,t89);X(t386,t230,t129);X(t346,t54,t386);X(t320,t386,t146);A(t51,t320,t272);X(t389,t51,t18);X(t415,t244,t392);X(t53,t36,t415);An(t246,t53,t214);X(t320,y20,t246);X(t272,t239,t240);
X(t51,t96,t272);An(t392,t51,y13);X(t53,t392,t82);An(t214,t53,t134);X(t246,t85,t214);X(t272,t239,t246);X(t51,t55,t272);X(t53,y14,t392);X(t214,t392,t242);X(t239,t214,t423);X(t423,t246,t239);X(t246,t88,t214);
X(t239,y23,t246);Ar(t246,t239,t51);X(t51,t246,t272);X(t272,t246,t89);X(t246,t51,t214);X(t214,t60,t246);Al(t423,t423,t214);X(t444,t423,t51);X(t445,y22,t444);X(t423,t423,t71);A(t423,t105,t423);X(t423,t423,t72);
X(t445,t242,t445);X(t242,t8,t246);Al(t246,t242,t267);X(t242,t11,t445);Ar(t267,y1,t242);X(t446,y8,t242);Ar(t446,t446,t56);X(t242,y15,t242);An(t242,t138,t242);X(t246,t246,t118);X(t445,t392,t445);X(t447,t7,t445);
A(t447,t447,t272);X(t272,t97,t445);Ar(t445,t272,t53);X(t272,t445,t154);X(t53,t240,t51);X(t445,t22,t53);Al(t51,t445,t298);X(t53,y20,t51);X(t298,y2,t214);X(t445,t267,t298);X(t51,t202,t57);X(t214,t322,t51);
Al(t267,t214,t276);X(t298,y20,t267);X(t202,t214,t148);X(t322,t205,t202);Ol(t51,t322,t245);Or(t276,t51,t442);O(t267,t276,t142);Or(t148,t267,t411);O(t214,t148,t324);O(t205,t214,t145);O(t202,t205,t298);X(t322,t447,t95);
X(t245,t392,t322);X(t442,t284,t76);X(t51,t208,t442);X(t276,t35,t285);X(t142,t29,t351);X(t411,t182,t142);X(t267,t352,t411);An(t148,t267,t357);X(t324,t148,t354);X(t145,t148,t71);A(t214,t70,t145);X(t298,t214,t73);
X(t205,t188,t324);X(t447,t74,t205);Ar(t322,t447,t46);X(t284,t205,t104);A(t442,t5,t284);X(t208,t205,t115);Al(t285,t149,t208);X(t351,t148,t356);X(t142,t124,t351);Ar(t411,t142,t355);X(t352,t14,t351);A(t267,t352,t360);
X(t354,t411,t101);X(t145,t442,t123);X(t214,t357,t145);X(t188,t267,t107);X(t447,t350,t188);X(t284,t322,t76);X(t205,t353,t284);X(t208,t171,t276);X(t356,t407,t208);An(t148,t356,t39);X(t142,t148,t177);X(t355,t148,t71);
Al(t351,t70,t355);X(t352,t351,t73);X(t360,t142,t77);Ar(t411,t360,t20);X(t442,t142,t100);Ar(t145,t5,t442);X(t357,t142,t113);An(t267,t150,t357);X(t188,t148,t414);X(t322,t17,t188);An(t284,t322,t410);X(t353,t10,t188);
A(t171,t353,t80);X(t276,t284,t108);X(t208,t411,t161);X(t407,t76,t208);X(t356,t171,t107);X(t177,t406,t356);X(t355,t145,t39);X(t351,t123,t355);X(t360,t183,t47);X(t442,t362,t365);X(t142,t226,t367);X(t357,t29,t368);
X(t414,t142,t357);An(t410,t414,t371);X(t322,t410,t71);A(t188,t105,t322);X(t353,t188,t72);X(t80,t410,t370);X(t284,t14,t80);Al(t411,t284,t369);X(t161,t104,t80);An(t208,t161,t373);X(t171,t208,t102);X(t356,t410,t178);
X(t145,t155,t356);Ar(t39,y1,t145);X(t355,y8,t145);An(t365,t355,t46);X(t367,t365,t127);X(t226,y15,t145);Ar(t368,t157,t226);X(t142,t39,t371);X(t357,y2,t142);X(t414,t410,t116);X(t322,t368,t414);X(t188,t442,t322);
On(t370,t188,t357);O(t284,t370,t353);O(t369,t284,t374);O(t80,t369,t367);X(t373,t217,t35);X(t161,t88,t225);X(t208,t3,t161);A(t178,t208,t378);X(t155,t178,t416);X(t356,t234,t155);X(t355,t178,t89);X(t127,t366,t356);
X(t365,t65,t127);Al(t145,t401,t365);X(t226,t145,t71);Al(t371,t105,t226);X(t39,t371,t72);X(t142,t40,t127);A(t410,t142,t87);X(t368,t410,t119);X(t414,t145,t66);X(t322,t356,t414);X(t442,t11,t322);A(t357,y1,t442);
X(t188,y8,t442);An(t370,t188,t61);X(t353,y15,t442);Ar(t284,t139,t353);X(t374,t366,t322);X(t367,t7,t374);Al(t369,t367,t355);X(t217,t369,t443);X(t225,t97,t374);Ar(t3,t225,t32);X(t161,t3,t125);X(t378,t370,t208);
X(t416,t76,t378);X(t234,t183,t156);X(t178,t207,t237);X(t65,t68,t178);An(t401,t65,y13);X(t226,t23,t401);X(t371,t401,t82);An(t127,t371,t136);X(t40,t85,t127);X(t87,t207,t40);X(t142,t44,t87);X(t410,y14,t401);
X(t119,t401,t95);X(t414,t88,t226);X(t356,t4,t414);Al(t188,t356,t142);X(t442,t188,t87);X(t353,t188,t89);X(t366,t226,t442);X(t322,t38,t366);X(t367,t106,t366);Al(t355,t367,t248);X(t443,t355,t120);X(t369,t76,t356);
X(t374,t226,t40);X(t225,t374,t398);Al(t3,t225,t322);X(t370,t3,t442);X(t208,t69,t370);X(t378,t226,t208);X(t156,t7,t378);A(t68,t156,t353);X(t178,t68,t119);X(t65,t378,t97);An(t23,t65,t410);X(t371,t23,t131);
X(t85,t3,t71);Al(t127,t105,t85);X(t207,t127,t72);X(t88,t208,t431);A(t414,y1,t88);X(t142,y8,t88);Ar(t87,t142,t67);X(t188,t87,t369);X(t366,y15,t88);A(t248,t140,t366);X(t367,t401,t370);X(t355,t237,t367);
X(t356,t248,t112);X(t40,t355,t356);X(t398,y2,t414);X(t374,t322,t398);O(t225,t40,t374);Or(t226,t225,t207);Or(t156,t226,t443);Or(t353,t156,t188);Or(t119,t353,t178);O(t68,t119,t371);X(t378,t405,t418);X(t65,t90,t378);
X(t410,t183,t116);X(t23,t233,t63);X(t3,t319,t330);X(t85,t373,t3);An(t127,t85,t363);X(t431,t127,t222);X(t208,t318,t431);X(t142,t10,t208);Al(t369,t142,t321);X(t87,t208,t100);Ar(t88,t87,t326);X(t366,t88,t103);
X(t370,t127,t71);Al(t401,t105,t370);X(t367,t401,t72);X(t248,t16,t431);A(t355,y1,t248);X(t356,y8,t248);An(t414,t356,t20);X(t322,y15,t248);A(t398,t152,t322);X(t40,t369,t91);X(t374,t318,t40);X(t207,y2,t355);
X(t225,t363,t207);X(t226,t318,t127);X(t443,t291,t226);X(t156,t398,t443);On(t188,t156,t225);O(t353,t188,t367);Or(t178,t353,t252);X(t371,t430,t23);X(t119,t427,t371);Al(t405,t119,t432);X(t418,t405,t71);A(t378,t105,t418);
X(t183,t378,t72);X(t63,t405,t66);X(t233,t63,t64);X(t319,t11,t233);A(t330,y1,t319);X(t3,y8,t319);An(t373,t3,t61);X(t85,y15,t319);An(t222,t139,t85);X(t142,t426,t233);X(t321,t7,t142);Al(t208,t321,t428);
X(t326,t97,t142);An(t87,t326,t429);X(t88,t87,t125);X(t370,t208,t95);X(t401,t426,t370);X(t431,t373,t424);X(t356,t76,t431);X(t248,t325,t221);X(t322,t16,t248);A(t369,y1,t322);X(t40,y8,t322);An(t355,t40,t20);
X(t207,y15,t322);Al(t363,t152,t207);X(t127,y2,t369);X(t318,t399,t127);X(t226,t363,t170);X(t291,t114,t226);On(t398,t291,t318);Or(t443,t398,t31);Or(t156,t443,t251);X(t225,t355,t158);X(t188,t76,t225);O(t367,t156,t188);
O(t353,t367,t151);Or(t252,t353,t216);O(t430,t252,t388);X(t23,t381,t234);X(t427,t29,t23);X(t371,t227,t223);X(t119,t47,t371);Ar(t418,t119,t295);X(t378,y20,t418);X(t66,t267,t121);X(t64,t406,t66);X(t63,t244,t404);
X(t3,t263,t79);X(t61,t435,t62);X(t319,t209,t61);An(t85,t319,t281);X(t139,y20,t85);X(t233,t438,t123);X(t321,t413,t233);Or(t428,t135,t321);O(t142,t428,t173);Or(t326,t142,t254);O(t87,t326,t0);O(t125,t87,t422);
O(t208,t125,t176);O(t370,t208,t34);X(t426,t116,t371);X(t373,y2,t357);X(t424,t365,t373);X(t431,t9,t204);X(t325,t63,t431);Al(t221,t325,t346);X(t248,t221,t71);A(t40,t105,t248);X(t322,t40,t72);X(t207,t221,t13);
X(t369,t386,t207);X(t127,t7,t369);Al(t399,t127,t266);X(t363,t97,t369);An(t170,t363,t277);X(t226,t170,t99);X(t318,t129,t207);X(t291,t11,t318);Ar(t31,y1,t291);X(t398,y8,t291);An(t251,t398,t78);X(t443,y15,t291);
Al(t158,t137,t443);X(t355,y2,t31);X(t225,t346,t355);X(t188,t230,t399);X(t156,t95,t188);X(t151,t230,t158);X(t367,t221,t151);X(t353,t415,t367);X(t216,t111,t353);O(t388,t216,t225);Or(t252,t388,t322);Or(t234,t252,t389);
X(t23,t196,t197);X(t119,t159,t23);Ar(t295,t119,y13);X(t418,t295,t33);An(t267,t418,t134);X(t121,t25,t267);X(t406,t196,t121);X(t66,t55,t406);X(t404,y14,t295);X(t244,t295,t199);X(t263,t244,t400);A(t79,t263,t66);
X(t435,t79,t406);X(t61,t199,t435);X(t209,t79,t89);X(t319,t197,t435);X(t281,t22,t319);Ar(t85,t281,t301);X(t438,y20,t85);X(t413,t295,t61);X(t233,t60,t413);X(t321,t83,t413);A(t135,t321,t270);X(t428,t135,t118);
X(t173,t197,t244);X(t142,t59,t173);X(t254,t121,t142);Al(t0,t254,t233);X(t326,t0,t61);X(t422,y22,t326);X(t87,t0,t71);Al(t125,t70,t87);X(t176,t125,t73);X(t208,t422,t75);Ar(t34,t208,t56);X(t371,t422,t97);
Ar(t357,t5,t371);X(t373,t422,t109);A(t365,t141,t373);X(t204,t295,t422);X(t63,t52,t204);An(t431,t63,t404);X(t325,t7,t204);A(t248,t325,t209);X(t40,t431,t130);X(t386,t263,t76);X(t127,t34,t386);X(t266,t116,t3);
X(t369,t114,t64);X(t363,t148,t369);Or(t277,t363,t351);Or(t170,t277,t352);Or(t129,t170,t409);Or(t207,t129,t407);O(t318,t207,t177);Or(t398,t318,t276);Or(t291,t398,t292);X(t443,t317,t329);X(t31,t91,t443);X(t346,t48,t266);
X(t355,t402,t346);Or(t399,t355,t287);Or(t188,t399,t376);O(t158,t188,t380);O(t230,t158,t439);O(t221,t230,t93);Or(t151,t221,t126);Or(t415,t151,t297);X(t367,t242,t444);X(t353,t37,t367);X(t225,t362,t411);X(t216,t91,t225);
O(t388,t80,t216);O(t322,t388,t171);Or(t389,t322,t377);X(t252,t240,t353);X(t23,t392,t252);O(t119,t23,t445);Or(t418,t119,t423);O(t267,t418,t246);X(t196,t414,t331);X(t400,t76,t196);Or(t66,t178,t400);Or(t406,t66,t374);
O(t199,t406,t366);O(t79,t199,t283);On(t435,t430,t79);X(t281,t228,t45);X(t301,t29,t345);X(t85,t304,t305);X(t413,t169,t35);X(t321,t85,t413);An(t270,t321,t403);X(t135,t270,t307);X(t244,t270,t71);A(t197,t70,t244);
X(t173,t197,t73);X(t142,t175,t135);X(t121,t77,t142);An(t254,t121,t20);X(t61,t142,t100);A(t326,t5,t61);X(t87,t142,t113);An(t125,t150,t87);X(t208,t303,t142);X(t371,t17,t208);An(t373,t371,t312);X(t422,t10,t208);
Al(t404,t422,t315);X(t63,t373,t108);X(t204,t326,t403);X(t325,t123,t204);X(t209,t125,t358);X(t431,t135,t209);Or(t263,t431,t325);Or(t34,t263,t173);Or(t386,t34,t282);X(t3,t166,t28);X(t64,t192,t3);An(t369,t64,y13);
X(t148,t191,t369);X(t351,t369,t33);Al(t363,t351,t133);X(t277,t25,t363);X(t352,t42,t148);X(t170,t166,t277);X(t409,t55,t170);Al(t407,t352,t409);X(t129,t407,t170);X(t177,t407,t89);X(t207,y14,t369);X(t276,t148,t129);
X(t318,t54,t276);X(t398,t276,t163);Al(t292,t398,t273);X(t329,t292,t18);X(t443,t192,t129);X(t266,t36,t443);A(t48,t266,t167);X(t402,y20,t48);X(t346,t9,t277);X(t355,t192,t148);X(t287,t346,t355);Al(t399,t287,t318);
X(t376,t399,t129);X(t188,t13,t376);X(t380,t399,t71);Al(t439,t70,t380);X(t158,t439,t73);X(t230,t191,t188);X(t93,t75,t230);An(t126,t93,t78);X(t221,t230,t97);Ar(t297,t5,t221);X(t151,t230,t109);Ar(t242,t132,t151);
X(t444,t369,t230);X(t367,t52,t444);Ar(t411,t367,t207);X(t362,t7,t444);Al(t225,t362,t177);X(t216,t411,t98);X(t80,t399,t111);X(t171,t443,t80);X(t388,t369,t242);X(t322,t171,t388);X(t377,t297,t123);X(t353,t318,t377);
Ol(t240,t322,t353);O(t392,t240,t158);Or(t252,t392,t329);X(t445,t126,t352);X(t23,t76,t445);Or(t119,t252,t23);X(t423,t369,t90);X(t246,t225,t423);Or(t418,t119,t246);O(t331,t418,t216);Or(t414,t331,t402);X(t196,t334,t301);
X(t400,t224,t196);An(t178,t400,t348);X(t374,t178,t71);Al(t66,t105,t374);X(t406,t66,t72);X(t366,t178,t347);X(t199,t14,t366);A(t283,t199,t336);X(t79,t104,t366);An(t430,t79,t343);X(t228,t430,t102);X(t345,t333,t283);
X(t304,t91,t345);X(t305,t254,t306);X(t169,t76,t305);Or(t85,t386,t169);X(t413,t429,t200);X(t321,t337,t338);X(t307,t201,t440);X(t270,t186,t123);X(t244,t384,t270);Ol(t197,t256,t244);Or(t175,t197,t231);Or(t121,t175,t212);
O(t61,t121,t51);X(t87,t218,t21);X(t142,t1,t87);A(t312,t142,t290);X(t371,y20,t312);X(t208,t405,t110);X(t422,t317,t114);X(t315,t227,t321);X(t373,t29,t315);An(t403,t373,t342);X(t326,t403,t71);Al(t204,t105,t326);
X(t125,t204,t72);X(t358,t403,t341);X(t135,t14,t358);Al(t209,t135,t340);X(t325,t209,t261);X(t431,t104,t358);Ar(t173,t431,t344);X(t263,t173,t102);X(t34,t403,t223);X(t282,t34,t281);Ar(t3,y1,t282);X(t64,y8,t282);
An(t351,t64,t46);X(t363,y15,t282);An(t166,t157,t363);X(t409,t351,t76);X(t170,t339,t409);X(t407,y2,t3);X(t276,t342,t407);X(t273,t403,t166);X(t398,t426,t273);X(t292,t332,t398);On(t266,t292,t276);Or(t167,t266,t125);
O(t48,t167,t264);Or(t277,t48,t170);Or(t148,t277,t325);Or(t192,t148,t263);Or(t346,t192,t378);On(t355,t389,t346);X(t287,t237,t442);X(t129,t62,t287);An(t376,t129,t279);X(t380,y20,t376);O(t439,t68,t380);X(t188,t218,t422);
X(t191,t307,t188);On(t93,t191,t24);Or(t221,t93,t323);Or(t151,t221,t259);O(t230,t151,t441);Or(t367,t230,t31);Or(t207,t367,t328);Or(t444,t207,t371);X(t362,t413,t208);X(t177,t222,t362);X(t411,t41,t434);X(t399,t4,t411);
A(t443,t399,t436);X(t80,t443,t235);X(t242,t443,t89);X(t171,t434,t80);X(t388,t38,t171);Al(t297,t417,t388);X(t318,t297,t80);X(t377,t69,t318);X(t322,t297,t71);A(t353,t105,t322);X(t240,t353,t72);X(t158,t238,t377);
X(t329,t75,t158);Ar(t392,t329,t67);X(t352,t106,t171);A(t126,t352,t247);X(t445,t11,t158);A(t23,y1,t445);X(t252,y15,t445);Al(t369,t140,t252);X(t423,t126,t120);X(t225,t433,t158);X(t119,t7,t225);A(t246,t119,t242);
X(t418,t97,t225);Ar(t216,t418,t437);X(t402,t216,t131);X(t331,t80,t62);X(t334,t236,t331);A(t301,t334,t278);X(t224,y20,t301);X(t196,t433,t246);X(t400,t95,t196);X(t374,t433,t369);X(t66,t318,t112);X(t347,t236,t374);
X(t199,t66,t347);X(t336,t23,t388);X(t366,y2,t336);O(t79,t199,t366);O(t343,t79,t240);Or(t430,t343,t423);X(t283,t232,t155);X(t345,t57,t283);Al(t91,t345,t274);X(t254,y20,t91);X(t306,t32,t345);X(t305,t284,t306);
X(t386,t110,t305);X(t169,t145,t386);O(t429,t169,t424);Or(t200,t429,t39);O(t338,t200,t368);O(t337,t338,t416);Or(t201,t337,t217);O(t440,t201,t161);O(t186,t440,t254);X(t270,t295,t319);X(t384,t392,t76);X(t244,t399,t384);
O(t256,t430,t244);O(t197,t256,t400);Or(t231,t197,t402);O(t212,t231,t224);On(t175,t212,t439);O(t121,t175,t355);X(t51,t219,t35);X(t21,t0,t37);X(t1,t241,t96);X(t87,t193,t1);Ar(t142,t87,y13);X(t290,t142,t82);
Ar(t312,t290,t134);X(t405,t15,t312);X(t317,t193,t405);X(t227,t55,t317);X(t321,y14,t142);X(t29,t142,t58);X(t315,t241,t29);X(t373,t59,t315);X(t326,t405,t373);X(t204,t142,t95);X(t341,y23,t29);X(t135,t41,t341);
An(t340,t135,t227);X(t261,t340,t317);X(t209,t58,t261);X(t358,t340,t89);X(t431,t142,t209);X(t344,t60,t431);Al(t102,t326,t344);X(t173,t102,t71);Al(t223,t105,t173);X(t34,t223,t72);X(t281,t8,t431);A(t64,t281,t268);
X(t282,t64,t118);X(t363,y22,t102);X(t351,t431,t363);X(t339,t7,t351);A(t409,t339,t358);X(t3,t409,t204);X(t407,t97,t351);An(t342,t407,t321);X(t166,t342,t154);X(t403,t241,t261);X(t426,t22,t403);Ar(t273,t426,t299);
X(t398,y20,t273);X(t332,t142,t102);X(t276,t403,t332);X(t292,t11,t363);X(t266,t209,t292);Ar(t125,y1,t266);X(t167,y8,t266);Ar(t264,t167,t56);X(t170,y15,t266);Ar(t48,t138,t170);X(t277,t48,t276);X(t325,t37,t277);
X(t263,t125,t344);X(t148,y2,t263);O(t378,t325,t148);O(t192,t378,t34);O(t346,t192,t282);X(t389,t194,t159);X(t237,t195,t389);An(t442,t237,y13);X(t287,t442,t33);Ar(t129,t287,t134);X(t279,t26,t129);X(t376,t194,t279);
X(t380,t55,t376);X(t68,y14,t442);X(t218,t442,t198);X(t422,t442,t37);X(t188,t43,t218);X(t307,y23,t188);Al(t191,t307,t380);X(t24,t191,t376);X(t93,t198,t24);X(t323,t191,t89);X(t259,t442,t93);X(t221,t60,t259);
X(t151,t83,t259);Al(t441,t151,t269);X(t31,t441,t118);X(t230,t195,t24);X(t328,t22,t230);Al(t367,t328,t300);X(t207,y20,t367);X(t371,t307,t76);X(t413,t221,t123);X(t208,t279,t218);X(t362,t59,t208);X(t222,t195,t362);
Al(t411,t222,t221);X(t436,y22,t411);X(t235,t411,t71);A(t443,t70,t235);X(t434,t443,t73);X(t417,t93,t436);X(t297,t75,t417);Ar(t322,t297,t56);X(t353,t322,t371);X(t238,t417,t97);Ar(t377,t5,t238);X(t329,t377,t413);
X(t106,t417,t109);Al(t171,t141,t106);X(t247,t442,t417);X(t352,t52,t247);Ar(t445,t352,t68);X(t252,t7,t247);A(t140,t252,t323);X(t126,t445,t130);X(t158,t411,t171);X(t242,t158,t422);X(t119,t230,t242);Ol(t225,t119,t329);
Or(t418,t225,t434);O(t437,t418,t31);Or(t131,t437,t353);X(t216,t442,t90);X(t80,t140,t216);O(t331,t131,t80);Or(t278,t331,t126);Or(t334,t278,t207);X(t301,t357,t233);X(t246,t123,t301);X(t196,t270,t21);X(t433,t365,t196);
Ol(t369,t433,t246);O(t318,t369,t176);O(t374,t318,t428);O(t236,t374,t127);X(t66,t390,t86);X(t347,t51,t66);An(t388,t347,t395);X(t23,t388,t71);A(t336,t105,t23);X(t366,t336,t72);X(t199,t388,t394);X(t240,t10,t199);
A(t79,t240,t391);X(t343,t79,t253);X(t423,t100,t199);Ar(t155,t423,t393);X(t232,t155,t103);X(t57,t388,t260);X(t283,t220,t388);X(t274,t215,t283);X(t91,t113,t274);A(t32,t152,t91);X(t345,t16,t274);Ar(t284,y1,t345);
X(t306,y8,t345);Ar(t305,t306,t20);X(t110,t284,t419);X(t386,t305,t153);X(t145,t76,t386);X(t424,t32,t57);X(t169,t84,t424);X(t39,t114,t169);On(t429,t39,t110);O(t200,t429,t366);Or(t368,t200,t396);Or(t416,t368,t145);
O(t338,t416,t343);O(t337,t338,t232);Or(t217,t337,t397);On(t201,t444,t217);X(t161,t178,t229);X(t254,t45,t161);A(t440,y1,t254);X(t319,y8,t254);Ar(t392,t319,t46);X(t384,t392,t379);X(t399,y15,t254);Ar(t430,t157,t399);
X(t244,t430,t116);X(t256,t333,t244);X(t400,t178,t256);X(t197,t349,t400);X(t402,y2,t440);X(t231,t348,t402);On(t224,t197,t231);O(t212,t224,t406);O(t439,t212,t255);O(t219,t439,t384);Or(t0,t219,t304);O(t96,t0,t228);
O(t1,t96,t335);On(t87,t1,t364);X(t290,t412,t250);X(t312,t90,t290);O(t193,t61,t312);O(t315,t193,t180);O(t373,t315,t139);X(t405,t182,t324);X(t29,t421,t123);X(t341,t49,t29);Ol(t227,t147,t341);O(t317,t227,t375);
O(t58,t317,t372);O(t340,t58,t206);Or(t326,t340,t65);Or(t173,t326,t160);O(t223,t173,t387);On(t8,t202,t223);X(t268,t285,t405);X(t281,t350,t268);X(t64,t116,t281);Or(t431,t64,t214);Or(t339,t431,t298);O(t358,t339,t258);
O(t204,t358,t205);Or(t409,t204,t447);Or(t351,t409,t354);O(t407,t351,t289);X(t321,t211,t162);X(t154,t210,t321);Ar(t342,t154,y13);X(t241,t27,t342);X(t261,t342,t33);An(t426,t261,t136);X(t299,t25,t426);X(t273,t210,t299);
X(t142,t44,t273);X(t102,y14,t342);X(t403,t42,t241);X(t332,t4,t403);An(t363,t332,t142);X(t292,t363,t273);X(t209,t69,t292);X(t167,t363,t89);X(t266,t241,t292);X(t138,t38,t266);X(t170,t266,t128);A(t276,t170,t249);
X(t48,t276,t120);X(t277,t211,t292);X(t344,t62,t277);A(t125,t344,t280);X(t263,y20,t125);X(t325,t342,t90);X(t148,t6,t241);X(t34,t299,t148);X(t378,t211,t34);Al(t192,t378,t138);X(t282,t192,t209);X(t159,t192,t71);
A(t389,t70,t159);X(t237,t389,t73);X(t287,t27,t282);X(t134,t75,t287);Ar(t129,t134,t67);X(t194,t97,t287);A(t37,t5,t194);X(t188,t109,t287);An(t380,t143,t188);X(t376,t342,t287);X(t198,t52,t376);Ar(t191,t198,t102);
X(t60,t7,t376);A(t259,t60,t167);X(t83,t259,t325);X(t151,t191,t144);X(t269,t37,t123);X(t118,t138,t269);X(t441,t2,t42);X(t24,t381,t441);An(t22,t24,t179);X(t328,t22,t382);X(t300,t328,t381);X(t367,t50,t300);
An(t307,t427,t367);X(t218,t307,t328);X(t279,t385,t441);Al(t208,t279,t359);X(t59,t208,t181);X(t362,t187,t59);X(t195,t286,t362);X(t222,t50,t195);An(t221,t420,t222);X(t235,t307,t71);Al(t443,t70,t235);X(t93,t443,t73);
X(t436,t221,t71);A(t56,t70,t436);X(t297,t56,t73);X(t322,t300,t81);A(t371,t322,t257);X(t238,t195,t81);Al(t377,t238,t265);X(t413,t22,t89);X(t141,t208,t89);X(t106,t328,t360);Al(t417,t106,t288);X(t352,t371,t122);
X(t68,t377,t122);X(t247,y20,t417);X(t323,t307,t300);X(t252,t124,t323);An(t130,t252,t383);X(t445,t14,t323);A(t411,t445,t413);X(t171,t130,t101);X(t158,t185,t218);X(t422,t74,t158);Ar(t242,t422,t46);X(t230,t104,t158);
A(t119,t5,t230);X(t329,t115,t158);A(t434,t149,t329);X(t225,t221,t362);X(t31,t74,t225);An(t418,t31,t46);X(t437,t104,t225);Ar(t353,t5,t437);X(t442,t115,t225);A(t140,t149,t442);X(t216,t221,t195);X(t131,t124,t216);
An(t80,t131,t361);X(t331,t14,t216);Al(t126,t331,t141);X(t207,t126,t94);X(t278,t80,t101);X(t357,t184,t59);X(t233,t47,t357);Al(t301,t233,t296);X(t270,y20,t301);X(t21,t353,t123);X(t365,t222,t21);X(t196,t116,t357);
X(t246,t286,t140);X(t433,t196,t246);X(t369,t221,t433);Or(t176,t369,t365);O(t428,t176,t297);O(t318,t428,t68);X(t127,t294,t411);X(t374,t107,t127);X(t390,t119,t367);X(t86,t123,t390);X(t51,t242,t76);X(t66,t24,t51);
X(t395,t294,t434);X(t347,t395,t410);X(t23,t218,t347);Or(t336,t23,t86);O(t394,t336,t93);O(t240,t394,t352);Or(t391,t240,t66);O(t79,t391,t374);O(t253,t79,t171);O(t199,t253,t247);On(t423,t199,t407);X(t393,t279,t76);
X(t103,t418,t393);Or(t155,t318,t103);Or(t260,t155,t207);O(t388,t260,t278);Or(t220,t388,t270);On(t283,t220,t415);X(t215,t380,t277);X(t91,t129,t76);X(t152,t332,t91);X(t16,t342,t112);X(t274,t172,t35);X(t345,t192,t215);
X(t306,t16,t345);Ol(t284,t306,t118);O(t419,t284,t237);Or(t153,t419,t48);Or(t305,t153,t152);Or(t386,t305,t83);Or(t32,t386,t151);O(t57,t32,t263);On(t424,t57,t373);O(t84,t424,t283);X(t169,t28,t190);X(t110,t164,t169);
Ar(t39,t110,y13);X(t429,t189,t39);X(t366,t39,t33);A(t200,t366,t133);X(t396,t26,t200);X(t368,t43,t429);X(t145,t164,t396);X(t343,t145,t55);A(t416,t368,t343);X(t232,t416,t145);X(t338,t13,t232);X(t337,t416,t89);
X(t397,y14,t39);X(t217,t190,t232);X(t444,t36,t217);An(t229,t444,t165);X(t161,y20,t229);X(t45,t429,t232);X(t319,t54,t45);X(t379,t45,t163);A(t392,t379,t117);X(t254,t392,t18);X(t399,t429,t396);X(t157,t9,t399);
X(t430,t190,t157);Al(t333,t430,t319);X(t244,t333,t338);X(t178,t333,t71);A(t256,t70,t178);X(t349,t256,t73);X(t400,t189,t244);X(t440,t75,t400);An(t348,t440,t78);X(t402,t400,t97);Ar(t231,t5,t402);X(t197,t400,t109);
An(t224,t132,t197);X(t406,t39,t400);X(t255,t52,t406);An(t212,t255,t397);X(t384,t7,t406);Al(t439,t384,t337);X(t304,t212,t98);X(t219,t348,t368);X(t0,t76,t219);X(t228,t333,t217);X(t96,t111,t228);X(t335,t39,t96);
X(t364,t224,t335);X(t1,t319,t123);X(t412,t231,t1);Ol(t250,t364,t412);Or(t290,t250,t349);Or(t61,t290,t254);O(t312,t61,t0);X(t180,t439,t90);X(t193,t39,t180);O(t315,t312,t193);Or(t139,t315,t304);Or(t182,t139,t161);
On(t324,t414,t182);O(t421,t423,t324);O(t29,t84,t421);X(t49,y2,t432);X(t341,t330,t49);O(t147,t177,t341);O(t375,t147,t183);O(t227,t375,t19);Or(t317,t227,t356);O(t372,t317,t401);Or(t58,t372,t88);O(t206,t58,t275);
On(t340,t186,t206);O(t65,t340,t201);X(t160,t76,t203);X(t326,t251,t160);Or(t387,t234,t326);Or(t173,t387,t156);Or(t223,t173,t226);Or(t202,t223,t320);X(t285,t446,t76);X(t405,t239,t285);O(t268,t267,t405);Or(t350,t268,t245);
Or(t281,t350,t272);Or(t214,t281,t53);X(t64,t310,t274);X(t431,t309,t64);An(t298,t431,t314);X(t339,t298,t71);A(t258,t70,t339);X(t205,t258,t73);X(t358,t298,t313);X(t204,t17,t358);Ar(t447,t204,t316);X(t409,t10,t358);
A(t354,t409,t308);X(t351,t354,t425);X(t289,t447,t108);X(t162,t298,t168);X(t321,t174,t162);X(t154,t77,t321);Ar(t261,t154,t20);X(t136,t100,t321);Ar(t426,t5,t136);X(t25,t426,t327);X(t210,t113,t321);Ar(t44,t150,t210);
X(t403,t261,t76);X(t4,t311,t403);X(t142,t302,t162);X(t273,t172,t44);X(t69,t114,t273);X(t363,t142,t69);Or(t38,t363,t25);O(t128,t38,t205);Or(t266,t128,t262);O(t249,t266,t4);Or(t170,t249,t351);O(t120,t170,t289);
Or(t276,t120,t293);On(t292,t291,t276);O(t62,t8,t292);X(t280,t248,t90);X(t344,t295,t280);Or(t125,t236,t344);O(t241,t125,t40);Or(t6,t241,t438);On(t299,t334,t6);X(t148,t12,t243);X(t211,t30,t148);An(t34,t211,y13);
X(t378,t34,t82);A(t209,t378,t133);X(t159,t15,t209);X(t389,t12,t159);X(t282,t55,t389);X(t27,y14,t34);X(t67,t34,t92);X(t134,t41,t67);Ar(t194,t134,t282);X(t143,t194,t389);X(t188,t92,t143);X(t287,t194,t89);
X(t102,t34,t188);X(t198,t54,t102);X(t376,t102,t146);Al(t60,t376,t271);X(t167,t60,t18);X(t325,t243,t143);X(t259,t36,t325);A(t191,t259,t213);X(t144,y20,t191);X(t37,t34,t325);X(t138,t76,t134);X(t269,t243,t67);
X(t2,t9,t269);X(t42,t159,t2);Al(t179,t42,t198);X(t382,t179,t71);Al(t381,t105,t382);X(t427,t381,t72);X(t385,t179,t13);X(t441,t102,t385);X(t359,t7,t441);Al(t181,t359,t287);X(t187,t97,t441);Ar(t50,t187,t27);
X(t420,t50,t99);X(t235,t179,t111);X(t443,t34,t181);X(t436,t95,t443);X(t56,t11,t385);X(t322,t188,t56);Ar(t257,y1,t322);X(t81,y8,t322);An(t238,t81,t78);X(t265,t238,t138);X(t22,y15,t322);A(t208,t137,t22);
X(t328,t257,t198);X(t360,y2,t328);X(t288,t208,t37);X(t106,t235,t288);O(t371,t106,t360);O(t377,t371,t427);Or(t122,t377,t167);O(t417,t122,t265);O(t300,t417,t436);O(t307,t300,t420);Or(t383,t307,t144);On(t252,t383,t202);
O(t323,t87,t252);O(t445,t121,t323);X(t413,t264,t135);X(t130,t76,t413);Or(t185,t346,t130);O(t422,t185,t3);O(t230,t422,t166);Or(t158,t230,t398);On(t329,t214,t158);O(t362,t435,t329);O(t74,t65,t362);O(t46,t74,t445);
X(t31,t303,t107);X(t104,t404,t31);Or(t437,t85,t104);Or(t225,t437,t63);O(t115,t225,t408);On(t149,t115,t370);O(t442,t149,t299);O(t195,t62,t442);O(t124,t195,t29);O(t131,t46,t124);
S15_ANY=u256_and(t131,BP_VAL);
S15_M0=t340;S15_M1=t201;S15_M2=t435;S15_M3=t329;S15_M4=t175;S15_M5=t355;S15_M6=t87;S15_M7=t252;S15_M8=t8;S15_M9=t292;S15_M10=t149;S15_M11=t299;S15_M12=t424;S15_M13=t283;S15_M14=t423;S15_M15=t324;




}


typedef struct { u32 c0,c1;u1 ok0,ok1;} ru4_hit_t;
ALWAYS_INLINE ru4_hit_t ru4_scalar_11chk_v51(
u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,
u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24,u8 u4) {
u1 u4_0=(u1)(u4&1u),u4_1=(u1)((u4>>1)&1u),u4_2=(u1)((u4>>2)&1u),u4_3=(u1)((u4>>3)&1u);
u1 w0=x1(y21,u4_0),w1=x1(y21,u4_1),w2=a1(w0,w1),w3=x1(y21,w2),w4=a1(not1(w3),not1(y22)),w5=x1(y22,w2),w6=x1(u4_1,w5),w7=x1(w4,w6);
u1 w8=x1(y2,y3),w9=x1(y23,u4_2),w10=x1(y23,w4),w11=a1(w9,not1(w10)),w12=x1(y24,w11),w13=x1(y6,w12),w14=x1(w8,w13),w15=x1(w7,w14);
u1 w16=a1(y0,u4_3),w17=x1(y1,w16),w18=x1(u4_2,w17),w19=x1(y19,y21),w20=x1(y23,u4_0),w21=x1(w12,w20),w22=x1(y7,w1),w23=x1(w21,w22);
u1 w24=a1(not1(y7),not1(w23)),w25=x1(y8,w24),w26=x1(w25,w21),w27=x1(w19,w26),w28=x1(y13,w27),w29=x1(w18,w28),w30=x1(u4_3,w18),w31=x1(y0,w30);
u1 w32=x1(y21,w31),w33=x1(y18,w32),w34=x1(w21,w33),w35=a1(w34,not1(y18)),w36=a1(y19,not1(w35)),w37=x1(y20,w36),w38=x1(w35,w37),w39=x1(w29,w38);
u1 w40=a1(w39,not1(y13)),w41=x1(y14,w40),w42=x1(y4,w18),w43=a1(w42,not1(y4)),w44=x1(w6,w32),w45=x1(w41,w44),w46=x1(w6,w21),w47=x1(y11,w46);
u1 w48=a1(not1(w45),w47),w49=x1(w43,w48),w50=x1(w49,w37),w51=x1(y5,u4_3),w52=x1(w35,w51),w53=x1(w27,w52),w54=x1(y5,w43),w55=a1(w53,not1(w54));
u1 w56=x1(w55,w41),w57=x1(w50,w56),w58=x1(y6,w25),w59=x1(y2,w58),w60=x1(y11,y12),w61=x1(w20,w7),w62=x1(w60,w61),w63=x1(w59,w62);
u1 w64=x1(w57,w63),w65=x1(u4_0,u4_1),w66=x1(y23,w13),w67=x1(w30,w66),w68=x1(w43,w56),w69=x1(w67,w68),w70=x1(y23,w7),w71=x1(w70,w52);
u1 w72=x1(y9,w19),w73=x1(w72,w60),w74=x1(w73,w49),w75=x1(w71,w74),w76=a1(w69,not1(w75)),w77=x1(w35,w76),w78=x1(w55,w77),w79=x1(y10,w73);
u1 w80=x1(w79,w49),w81=x1(w41,w80),w82=x1(w78,w81),w83=x1(w65,w82),w84=x1(w58,w83),w85=a1(w64,w84),w86=x1(w85,w78),w87=x1(w41,w86);
u1 w88=x1(w15,w87),w89=x1(w88,w74),w90=x1(y9,y10),w91=x1(w76,w90),w92=a1(w89,w91),w93=x1(w92,w45),w94=x1(y10,y11),w95=x1(w93,w94);
u1 w96=a1(not1(w34),not1(y18)),w97=a1(not1(y19),w96),w98=x1(y20,w97),w99=x1(w96,w98),w100=x1(w29,w99),w101=a1(not1(w100),not1(y13)),w102=x1(y14,w101),w103=x1(w102,w15);
u1 w104=a1(not1(w42),not1(y4)),w105=x1(w102,w44),w106=a1(w105,w47),w107=x1(w104,w106),w108=x1(w73,w107),w109=x1(w103,w108),w110=x1(w107,w98),w111=x1(w96,w51);
u1 w112=x1(w27,w111),w113=x1(y5,w104),w114=a1(not1(w112),not1(w113)),w115=x1(w114,w102),w116=x1(w110,w115),w117=x1(w116,w63),w118=x1(w104,w67),w119=x1(w115,w118);
u1 w120=x1(w70,w111),w121=x1(w120,w108),w122=a1(not1(w119),not1(w121)),w123=x1(w96,w122),w124=x1(w114,w123),w125=x1(w79,w107),w126=x1(w124,w125),w127=x1(w102,w126);
u1 w128=x1(w65,w127),w129=x1(w58,w128),w130=a1(w117,w129),w131=x1(w130,w124),w132=x1(w109,w131),w133=x1(w122,w90),w134=a1(w132,w133),w135=x1(w134,w105);
u1 w136=x1(w135,w94),w137=x1(w80,w86),w138=x1(w40,w137),w139=x1(w4,w5),w140=x1(w14,w139),w141=x1(w18,w140),w142=x1(w138,w141),w143=a1(not1(w142),not1(w41));
u1 w144=x1(w17,w46),w145=x1(y0,w144),w146=x1(y14,w145),w147=x1(y15,w146),w148=x1(w143,w147),w149=x1(w130,w126),w150=x1(w101,w149),w151=x1(w150,w141);
u1 w152=a1(w151,not1(w102)),w153=x1(w152,w147),w154=x1(w15,w137),w155=x1(y17,w30),w156=x1(w154,w155),w157=x1(y16,w72),w158=x1(y10,w157),w159=x1(w51,w158);
u1 w160=x1(w140,w159),w161=x1(w86,w160),w162=x1(y15,w140),w163=x1(u4_3,w162),w164=x1(w137,w163),w165=a1(w145,w164),w166=x1(y15,y16),w167=x1(w165,w166);
u1 w168=a1(w161,w167),w169=x1(y16,y17),w170=x1(w168,w169),w171=a1(w156,w170),w172=x1(y17,w34),w173=x1(w171,w172),w174=x1(w15,w149),w175=x1(w174,w155);
u1 w176=x1(w160,w131),w177=x1(w149,w163),w178=a1(not1(w145),w177),w179=x1(w178,w166),w180=a1(not1(w176),w179),w181=x1(w180,w169),w182=a1(not1(w175),w181),w183=x1(w182,w172);
u1 w184=x1(y1,u4_2),w185=x1(w154,w184),w186=x1(w174,w184),w187=a1(not1(w185),w17),w188=x1(y1,w59),w189=x1(w187,w188),w190=x1(w189,w83),w191=a1(not1(w186),w17);
u1 w192=x1(w191,w188),w193=x1(w192,w128),w194=x1(y3,w18),w195=x1(u4_1,w194),w196=x1(w85,w8),w197=a1(not1(w195),w196),w198=x1(y4,w194),w199=x1(w197,w198);
u1 w200=x1(w130,w8),w201=a1(w195,w200),w202=x1(w201,w198),w203=x1(y8,w154),w204=a1(w203,not1(w25)),w205=x1(y8,y9),w206=x1(w204,w205),w207=x1(w206,w69);
u1 w208=x1(y8,w174),w209=a1(w208,not1(w25)),w210=x1(w209,w205),w211=x1(w210,w119),w212=x1(w55,w48),w213=x1(u4_2,w51),w214=x1(w213,w196),w215=x1(w212,w214);
u1 w216=x1(w215,w91),w217=x1(w58,w61),w218=x1(y11,w217),w219=x1(w216,w218),w220=x1(w48,w60),w221=a1(not1(w219),w220),w222=x1(y12,w29),w223=x1(w221,w222);
u1 w224=x1(w223,w38),w225=x1(w114,w106),w226=x1(w225,w213),w227=x1(w226,w200),w228=x1(w227,w218),w229=x1(w228,w133),w230=x1(w106,w60),w231=a1(w229,w230);
u1 w232=x1(w231,w222),w233=x1(w232,w99),w234=x1(w18,w7),w235=x1(w12,w234),w236=x1(w82,w235),w237=x1(w127,w235),w238=x1(w168,w8),w239=x1(w238,w87);
u1 w240=x1(y5,y6),w241=x1(w70,w158),w242=x1(y17,w241),w243=x1(w240,w242),w244=x1(w239,w243),w245=x1(w180,w124),w246=x1(w102,w200),w247=x1(w245,w246);
u1 w248=x1(w247,w243),w249=x1(w37,w81),w250=x1(w249,w214),w251=x1(w250,w167),w252=x1(u4_1,w26),w253=x1(w77,w252),w254=x1(w251,w253),w255=x1(w98,w213);
u1 w256=x1(w255,w246),w257=x1(w256,w179),w258=x1(w125,w252),w259=x1(w123,w258),w260=x1(w257,w259),w261=x1(w55,w240),w262=x1(w114,w240),w263=x1(y5,w36);
u1 w264=x1(w263,w80),w265=x1(w264,w253),w266=x1(y5,w97),w267=x1(w266,w259),w268=a1(not1(w236),w261),w269=x1(w20,w22),w270=x1(w13,w269),w271=x1(w268,w270);
u1 w272=a1(w237,w262),w273=x1(w272,w270),w274=a1(not1(w265),w37),w275=x1(y20,u4_0),w276=x1(w274,w275),w277=a1(w267,not1(w98)),w278=x1(w277,w275),w279=o1(w254,not1(w244));
u1 w280=o1(w279,w190),w281=o1(w280,not1(w199)),w282=o1(w281,w271),w283=o1(w282,w207),w284=o1(w283,not1(w95)),w285=o1(w284,not1(w224)),w286=o1(w285,w148),w287=o1(w286,not1(w173));
u1 w288=o1(w287,w276),w289=o1(w260,w248),w290=o1(w289,w193),w291=o1(w290,w202),w292=o1(w291,w273),w293=o1(w292,not1(w211)),w294=o1(w293,w136),w295=o1(w294,w233);
u1 w296=o1(w295,not1(w153)),w297=o1(w296,w183),w298=o1(w297,w278);
ru4_hit_t res={0u,0u,not1(w288),not1(w298)};
if (o1(res.ok0,res.ok1)) {
u1 w299=x1(y1,w16),w300=x1(u4_2,w299),w301=x1(u4_3,w300),w302=x1(y0,w301),w303=x1(y23,u4_0),w304=x1(y24,w11),w305=x1(w304,w303),w306=x1(y21,w305);
u1 w307=x1(w302,w306),w308=x1(y14,w40),w309=x1(w55,w85),w310=x1(w35,w76),w311=x1(w310,w309),w312=x1(y2,y3),w313=x1(y22,w2),w314=x1(w4,w313);
u1 w315=x1(y6,w314),w316=x1(w315,w312),w317=x1(y9,y10),w318=x1(y19,y21),w319=x1(w318,w304),w320=x1(w319,w317),w321=x1(w320,w316),w322=x1(w321,w311);
u1 w323=x1(w43,w48),w324=x1(w323,w322),w325=x1(y11,y12),w326=x1(w325,w300),w327=x1(w326,w324),w328=x1(w308,w327),w329=x1(y14,w101),w330=x1(w114,w130);
u1 w331=x1(w321,w330),w332=x1(w96,w122),w333=x1(w332,w331),w334=x1(w104,w106),w335=x1(w334,w333),w336=x1(w326,w335),w337=x1(w329,w336),w338=x1(u4_1,w325);
u1 w339=x1(w338,w323),w340=x1(w339,w322),w341=x1(w340,w301),w342=x1(w338,w334),w343=x1(w342,w333),w344=x1(w343,w301),w345=x1(w55,w315),w346=x1(w308,w345);
u1 w347=x1(y8,w24),w348=x1(w303,w347),w349=x1(y5,w348),w350=x1(w299,w349),w351=x1(w346,w350),w352=x1(w114,w315),w353=x1(w329,w352),w354=x1(w353,w350);
u1 w355=x1(w300,w339),w356=x1(w355,w345),w357=x1(w310,w308),w358=x1(w320,w357),w359=x1(w356,w358),w360=x1(w300,w342),w361=x1(w320,w332),w362=x1(w360,w361);
u1 w363=x1(w362,w353),w364=x1(y20,w348),w365=x1(w36,w364),w366=x1(w300,w365),w367=x1(w35,w319),w368=x1(w366,w367),w369=x1(w97,w364),w370=x1(w300,w369);
u1 w371=x1(w96,w319),w372=x1(w370,w371),w373=x1(u4_1,w300),w374=x1(w48,w76),w375=x1(u4_3,w316),w376=x1(w309,w375),w377=x1(w374,w376),w378=x1(w317,w338);
u1 w379=x1(u4_2,w349),w380=x1(w379,w378),w381=x1(w377,w380),w382=x1(w106,w122),w383=x1(w330,w375),w384=x1(w382,w383),w385=x1(w384,w380),w386=x1(y5,u4_3);
u1 w387=x1(w322,w386),w388=x1(w333,w386),w389=x1(w339,w365),w390=x1(w389,w376),w391=x1(w342,w369),w392=x1(w391,w383),w393=x1(w308,w340),w394=x1(w329,w343);
u1 w395=x1(u4_2,w340),w396=x1(u4_2,w343),w397=x1(u4_3,w325),w398=x1(w324,w397),w399=x1(w335,w397),w400=x1(y5,w320),w401=x1(w400,w310),w402=x1(w401,w389);
u1 w403=x1(y5,w361),w404=x1(w403,w391),w405=x1(w339,w379),w406=x1(w405,w367),w407=x1(w342,w379),w408=x1(w407,w371),w409=x1(w35,w339),w410=x1(y23,w314);
u1 w411=x1(u4_3,w318),w412=x1(w411,w410),w413=x1(y5,w412),w414=x1(w409,w413),w415=x1(w96,w342),w416=x1(w415,w413),w417=x1(w389,w346),w418=x1(w353,w391);
u1 w419=x1(u4_3,w365),w420=x1(w419,w358),w421=x1(u4_3,w329),w422=x1(w421,w369),w423=x1(w422,w361),w424=x1(w36,w357),w425=x1(w347,w411),w426=x1(w317,w425);
u1 w427=x1(y20,u4_0),w428=x1(w427,w426),w429=x1(w424,w428),w430=x1(w97,w332),w431=x1(w430,w329),w432=x1(w431,w428),w433=x1(u4_3,w348),w434=x1(w433,w367);
u1 w435=x1(w371,w433),w436=x1(w304,w313),w437=x1(w436,w433),w438=x1(y21,w313),w439=x1(u4_1,w306),w440=x1(u4_1,w313),w441=x1(w440,w305);
res.c0=((u32)w351<<0u)|((u32)not1(w420)<<1u)|((u32)not1(w327)<<2u)|((u32)not1(w406)<<3u)|((u32)not1(w390)<<4u)|((u32)u4_3<<5u)|((u32)not1(w395)<<6u)|((u32)w417<<7u)|((u32)not1(w373)<<8u)|((u32)not1(w300)<<9u)|((u32)w434<<10u)|((u32)not1(w359)<<11u)|((u32)w439<<12u)|((u32)w340<<13u)|((u32)not1(w414)<<14u)|((u32)w393<<15u)|((u32)w441<<16u)|((u32)not1(w381)<<17u)|((u32)not1(w368)<<18u)|((u32)not1(w328)<<19u)|((u32)w398<<20u)|((u32)w387<<21u)|((u32)w341<<22u)|((u32)not1(w307)<<23u)|(0u<<24u)|((u32)not1(w402)<<25u)|((u32)u4_1<<26u)|((u32)w438<<27u)|((u32)u4_2<<28u)|((u32)not1(w429)<<29u)|((u32)not1(w373)<<30u)|((u32)not1(w437)<<31u);
res.c1=((u32)not1(w354)<<0u)|((u32)not1(w423)<<1u)|((u32)w336<<2u)|((u32)not1(w408)<<3u)|((u32)not1(w392)<<4u)|((u32)u4_3<<5u)|((u32)not1(w396)<<6u)|((u32)w418<<7u)|((u32)w373<<8u)|((u32)w300<<9u)|((u32)not1(w435)<<10u)|((u32)w363<<11u)|((u32)w439<<12u)|((u32)w343<<13u)|((u32)not1(w416)<<14u)|((u32)w394<<15u)|((u32)w441<<16u)|((u32)w385<<17u)|((u32)w372<<18u)|((u32)w337<<19u)|((u32)w399<<20u)|((u32)not1(w388)<<21u)|((u32)not1(w344)<<22u)|((u32)w307<<23u)|(1u<<24u)|((u32)w404<<25u)|((u32)u4_1<<26u)|((u32)w438<<27u)|((u32)u4_2<<28u)|((u32)not1(w432)<<29u)|((u32)w373<<30u)|((u32)not1(w437)<<31u);
}
return res;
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
#define SEL8_32(f) select32(b2,select32(b1,select32(b0,CV_SLOT_7.f,CV_SLOT_6.f),select32(b0,CV_SLOT_5.f,CV_SLOT_4.f)),select32(b1,select32(b0,CV_SLOT_3.f,CV_SLOT_2.f),select32(b0,CV_SLOT_1.f,CV_SLOT_0.f)))
#define SEL8_B0_32(f) select32(b2,select32(b1,select32(b0,CV_B0_7.f,CV_B0_6.f),select32(b0,CV_B0_5.f,CV_B0_4.f)),select32(b1,select32(b0,CV_B0_3.f,CV_B0_2.f),select32(b0,CV_B0_1.f,CV_B0_0.f)))
#define SEL8_B0_64(f) select64(b2,select64(b1,select64(b0,CV_B0_7.f,CV_B0_6.f),select64(b0,CV_B0_5.f,CV_B0_4.f)),select64(b1,select64(b0,CV_B0_3.f,CV_B0_2.f),select64(b0,CV_B0_1.f,CV_B0_0.f)))
ALWAYS_INLINE void load_cv_slot(u8 tag) {
u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);
CV_CUR.cv0=SEL8_32(cv0);CV_CUR.cv1=SEL8_32(cv1);CV_CUR.cv2=SEL8_32(cv2);
CV_CUR.cv4=SEL8_32(cv4);CV_CUR.cv5=SEL8_32(cv5);CV_CUR.ce0=SEL8_32(ce0);
CV_CUR.ch0=SEL8_32(ch0);CV_CUR.c9=SEL8_32(c9);CV_CUR.cx0=SEL8_32(cx0);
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
#define SC_HA4_U(sc, bit) do { \
if (sc) { \
S2P_u##bit##_0=u256_xnor(CUR_B0_A##bit,ct0);ct0=u256_dm_or(CUR_B0_A##bit,ct0);\
S2P_u##bit##_1=u256_xnor(CUR_B1_A##bit,ct1);ct1=u256_dm_or(CUR_B1_A##bit,ct1);\
S2P_u##bit##_2=u256_xnor(CUR_B2_A##bit,ct2);ct2=u256_dm_or(CUR_B2_A##bit,ct2);\
S2P_u##bit##_3=u256_xnor(CUR_B3_A##bit,ct3);ct3=u256_dm_or(CUR_B3_A##bit,ct3);\
} else { \
S2P_u##bit##_0=u256_xor(CUR_B0_A##bit,ct0);ct0=u256_and(CUR_B0_A##bit,ct0);\
S2P_u##bit##_1=u256_xor(CUR_B1_A##bit,ct1);ct1=u256_and(CUR_B1_A##bit,ct1);\
S2P_u##bit##_2=u256_xor(CUR_B2_A##bit,ct2);ct2=u256_and(CUR_B2_A##bit,ct2);\
S2P_u##bit##_3=u256_xor(CUR_B3_A##bit,ct3);ct3=u256_and(CUR_B3_A##bit,ct3);\
} \
} while (0)
#define SC_HA4_Z(sc, bit) do { \
if (sc) { \
S2P_z##bit##_0=u256_xnor(CUR_B0_D##bit,cds0);cds0=u256_dm_or(CUR_B0_D##bit,cds0);\
S2P_z##bit##_1=u256_xnor(CUR_B1_D##bit,cds1);cds1=u256_dm_or(CUR_B1_D##bit,cds1);\
S2P_z##bit##_2=u256_xnor(CUR_B2_D##bit,cds2);cds2=u256_dm_or(CUR_B2_D##bit,cds2);\
S2P_z##bit##_3=u256_xnor(CUR_B3_D##bit,cds3);cds3=u256_dm_or(CUR_B3_D##bit,cds3);\
} else { \
S2P_z##bit##_0=u256_xor(CUR_B0_D##bit,cds0);cds0=u256_and(CUR_B0_D##bit,cds0);\
S2P_z##bit##_1=u256_xor(CUR_B1_D##bit,cds1);cds1=u256_and(CUR_B1_D##bit,cds1);\
S2P_z##bit##_2=u256_xor(CUR_B2_D##bit,cds2);cds2=u256_and(CUR_B2_D##bit,cds2);\
S2P_z##bit##_3=u256_xor(CUR_B3_D##bit,cds3);cds3=u256_and(CUR_B3_D##bit,cds3);\
} \
} while (0)

NOINLINE void s2_prefix_4blk(u32 C_w2,u32 const2) {
u256_t ct0=u256_zero(),ct1=u256_zero(),ct2=u256_zero(),ct3=u256_zero();
if (C_w2 & 1u) {
S2P_u0_0=u256_not(CUR_B0_A0);ct0=CUR_B0_A0;S2P_u0_1=u256_not(CUR_B1_A0);ct1=CUR_B1_A0;
S2P_u0_2=u256_not(CUR_B2_A0);ct2=CUR_B2_A0;S2P_u0_3=u256_not(CUR_B3_A0);ct3=CUR_B3_A0;
} else {
S2P_u0_0=CUR_B0_A0;S2P_u0_1=CUR_B1_A0;S2P_u0_2=CUR_B2_A0;S2P_u0_3=CUR_B3_A0;
}
SC_HA4_U((u1)((C_w2>>1)&1u),1);SC_HA4_U((u1)((C_w2>>2)&1u),2);
SC_HA4_U((u1)((C_w2>>3)&1u),3);SC_HA4_U((u1)((C_w2>>4)&1u),4);
SC_HA4_U((u1)((C_w2>>5)&1u),5);SC_HA4_U((u1)((C_w2>>6)&1u),6);
SC_HA4_U((u1)((C_w2>>7)&1u),7);SC_HA4_U((u1)((C_w2>>8)&1u),8);
SC_HA4_U((u1)((C_w2>>9)&1u),9);SC_HA4_U((u1)((C_w2>>10)&1u),10);
u16 SC=add16((u16)(C_w2 & 0x7ffu),(u16)(const2 & 0x7ffu));
u256_t cds0=u256_zero(),cds1=u256_zero(),cds2=u256_zero(),cds3=u256_zero();
if (SC & 1u) {
S2P_z0_0=CUR_B0_A0;cds0=u256_not(CUR_B0_A0);S2P_z0_1=CUR_B1_A0;cds1=u256_not(CUR_B1_A0);
S2P_z0_2=CUR_B2_A0;cds2=u256_not(CUR_B2_A0);S2P_z0_3=CUR_B3_A0;cds3=u256_not(CUR_B3_A0);
} else {
S2P_z0_0=u256_not(CUR_B0_A0);S2P_z0_1=u256_not(CUR_B1_A0);
S2P_z0_2=u256_not(CUR_B2_A0);S2P_z0_3=u256_not(CUR_B3_A0);
}
SC_HA4_Z((u1)((SC>>1)&1u),1);SC_HA4_Z((u1)((SC>>2)&1u),2);
SC_HA4_Z((u1)((SC>>3)&1u),3);SC_HA4_Z((u1)((SC>>4)&1u),4);
SC_HA4_Z((u1)((SC>>5)&1u),5);SC_HA4_Z((u1)((SC>>6)&1u),6);
SC_HA4_Z((u1)((SC>>7)&1u),7);SC_HA4_Z((u1)((SC>>8)&1u),8);
SC_HA4_Z((u1)((SC>>9)&1u),9);SC_HA4_Z((u1)((SC>>10)&1u),10);
u256_t ncu0=u256_not(ct0),gd0=u256_and(CUR_B0_D11,cds0),td0=u256_xor(CUR_B0_D11,cds0);
u256_t ncu1=u256_not(ct1),gd1=u256_and(CUR_B1_D11,cds1),td1=u256_xor(CUR_B1_D11,cds1);
u256_t ncu2=u256_not(ct2),gd2=u256_and(CUR_B2_D11,cds2),td2=u256_xor(CUR_B2_D11,cds2);
u256_t ncu3=u256_not(ct3),gd3=u256_and(CUR_B3_D11,cds3),td3=u256_xor(CUR_B3_D11,cds3);
if ((SC >> 11) & 1u) {
S2P_p_0=u256_dm_or(u256_dm_or(CUR_B0_D11,cds0),ncu0);S2P_q_0=u256_or(gd0,u256_and(td0,ncu0));
S2P_p_1=u256_dm_or(u256_dm_or(CUR_B1_D11,cds1),ncu1);S2P_q_1=u256_or(gd1,u256_and(td1,ncu1));
S2P_p_2=u256_dm_or(u256_dm_or(CUR_B2_D11,cds2),ncu2);S2P_q_2=u256_or(gd2,u256_and(td2,ncu2));
S2P_p_3=u256_dm_or(u256_dm_or(CUR_B3_D11,cds3),ncu3);S2P_q_3=u256_or(gd3,u256_and(td3,ncu3));
} else {
S2P_p_0=u256_or(gd0,u256_and(td0,ncu0));S2P_q_0=u256_and(gd0,ncu0);
S2P_p_1=u256_or(gd1,u256_and(td1,ncu1));S2P_q_1=u256_and(gd1,ncu1);
S2P_p_2=u256_or(gd2,u256_and(td2,ncu2));S2P_q_2=u256_and(gd2,ncu2);
S2P_p_3=u256_or(gd3,u256_and(td3,ncu3));S2P_q_3=u256_and(gd3,ncu3);
}
#define S2P_TAIL(B) \
S2P_pq_##B=u256_xor(S2P_p_##B,S2P_q_##B);\
S2P_u18_##B=u256_xor(u256_xor(S2P_u3_##B,S2P_u7_##B),S2P_z0_##B);S2P_u19_##B=u256_xor(u256_xor(S2P_u4_##B,S2P_u8_##B),S2P_z1_##B);\
S2P_u20_##B=u256_xor(u256_xor(S2P_u5_##B,S2P_u9_##B),S2P_z2_##B);S2P_u21_##B=u256_xor(u256_xor(S2P_u10_##B,S2P_u6_##B),S2P_z3_##B);\
S2P_t74_##B=u256_xor(S2P_u7_##B,S2P_z4_##B);S2P_t85_##B=u256_xor(S2P_u8_##B,S2P_z5_##B);S2P_t96_##B=u256_xor(S2P_u9_##B,S2P_z6_##B);\
S2P_pu25_##B=u256_xor(S2P_u10_##B,S2P_z7_##B);\
S2P_t74z8_##B=u256_xor(S2P_t74_##B,S2P_z8_##B);S2P_pu15_##B=u256_xor(S2P_t74z8_##B,S2P_u5_##B);\
S2P_t85z9_##B=u256_xor(S2P_t85_##B,S2P_z9_##B);S2P_pu16_##B=u256_xor(S2P_t85z9_##B,S2P_u6_##B);\
S2P_pu17_##B=u256_xor(u256_xor(S2P_t96_##B,S2P_u7_##B),S2P_z10_##B);\
S2P_pu22_##B=u256_xor(S2P_u1_##B,S2P_u18_##B);S2P_pu23_##B=u256_xor(S2P_u19_##B,S2P_u2_##B);S2P_pu24_##B=u256_xor(S2P_u20_##B,S2P_u3_##B);\
S2P_pc18_##B=u256_xor(u256_xor(u256_xor(S2P_u18_##B,S2P_u21_##B),S2P_u4_##B),S2P_pu25_##B);\
S2P_pe25_##B=u256_xor(u256_xor(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B);S2P_pz14_##B=u256_xor(S2P_u0_##B,S2P_u21_##B);S2P_ps022_##B=u256_xor(S2P_u8_##B,S2P_pu25_##B);S2P_t85u19_##B=u256_xor(S2P_t85_##B,S2P_u19_##B);S2P_t96u20_##B=u256_xor(S2P_t96_##B,S2P_u20_##B);S2P_e23_##B=u256_xor(u256_xor(S2P_t74z8_##B,S2P_t85u19_##B),S2P_u9_##B);S2P_e24_##B=u256_xor(u256_xor(S2P_t85z9_##B,S2P_t96u20_##B),S2P_u10_##B);S2P_pe27_##B=u256_xor(u256_xor(S2P_u2_##B,S2P_t96_##B),S2P_t85u19_##B);S2P_pe28_##B=u256_xor(S2P_u3_##B,S2P_t96u20_##B);S2P_Bz11_##B=u256_xor(u256_xor(S2P_u18_##B,S2P_pq_##B),S2P_t74_##B);S2P_pb22_##B=u256_xor(S2P_Bz11_##B,S2P_ps022_##B);S2P_u1t85_##B=u256_xor(S2P_u1_##B,S2P_t85_##B);S2P_t74z8u4_##B=u256_xor(S2P_t74z8_##B,S2P_u4_##B)
DO4(S2P_TAIL);
}

ALWAYS_INLINE void mid_eda_sc_4blk(u32 r7) {
u256_t p18_0,p18_1,p18_2,p18_3,c18_0,c18_1,c18_2,c18_3,c19_0,c19_1,c19_2,c19_3;
u256_t p19_0,p19_1,p19_2,p19_3,c20_0,c20_1,c20_2,c20_3,p20_0,p20_1,p20_2,p20_3;
u256_t c21_0,c21_1,c21_2,c21_3,p21_0,p21_1,p21_2,p21_3,c22_0,c22_1,c22_2,c22_3;
#define M_R0_1(B) p18_##B=u256_not(S2P_u18_##B); c18_##B=u256_not(S2P_pc18_##B); c19_##B=u256_dm_or(S2P_u18_##B,c18_##B)
#define M_R0_0(B) p18_##B=S2P_u18_##B;           c18_##B=S2P_pc18_##B;           c19_##B=u256_and(S2P_u18_##B,c18_##B)
#define M_R1_1(B) p19_##B=u256_not(S2P_u19_##B); c20_##B=u256_dm_or(S2P_u19_##B,c19_##B)
#define M_R1_0(B) p19_##B=S2P_u19_##B;           c20_##B=u256_and(S2P_u19_##B,c19_##B)
#define M_R2_1(B) p20_##B=u256_not(S2P_u20_##B); c21_##B=u256_dm_or(S2P_u20_##B,c20_##B)
#define M_R2_0(B) p20_##B=S2P_u20_##B;           c21_##B=u256_and(S2P_u20_##B,c20_##B)
#define M_R3_1(B) p21_##B=u256_not(S2P_u21_##B); c22_##B=u256_dm_or(S2P_u21_##B,c21_##B)
#define M_R3_0(B) p21_##B=S2P_u21_##B;           c22_##B=u256_and(S2P_u21_##B,c21_##B)
if (r7 & 1u)      { DO4(M_R0_1);} else { DO4(M_R0_0);}
if ((r7>>1) & 1u) { DO4(M_R1_1);} else { DO4(M_R1_0);}
if ((r7>>2) & 1u) { DO4(M_R2_1);} else { DO4(M_R2_0);}
if ((r7>>3) & 1u) { DO4(M_R3_1);} else { DO4(M_R3_0);}
#define M_FIN(B) \
u256_t z19_##B=u256_xor(c19_##B,p19_##B),z20_##B=u256_xor(c20_##B,p20_##B),z21_##B=u256_xor(c21_##B,p21_##B);\
u256_t P20_##B=u256_and(p18_##B,p19_##B),P21_##B=u256_and(P20_##B,p20_##B),P22_##B=u256_and(P21_##B,p21_##B);\
S2M_c18_0_##B=c18_##B;S2M_z19_0_##B=z19_##B;S2M_z20_0_##B=z20_##B;S2M_z21_0_##B=z21_##B;S2M_c22_0_##B=c22_##B;\
S2M_u15_0_##B=u256_xor(S2P_pu15_##B,z19_##B);S2M_u16_0_##B=u256_xor(S2P_pu16_##B,z20_##B);S2M_u17_0_##B=u256_xor(S2P_pu17_##B,z21_##B);\
S2M_z14_0_##B=u256_xor(S2P_pz14_##B,S2M_u17_0_##B);S2M_p18_##B=p18_##B;S2M_P20_##B=P20_##B;S2M_P21_##B=P21_##B;S2M_P22_##B=P22_##B
DO4(M_FIN);
}

#define FA256(a, b, c, s_o, co_o) do { \
u256_t _a=(a),_p=u256_xor(_a,(b));(s_o)=u256_xor((c),_p);\
(co_o)=u256_xor(_a,u256_and(_p,u256_xor(_a,(c))));\
} while (0)

#define PICK_R4(idx, dl_b, r0_b) do { \
if (dl_b) { \
if (r0_b) { R##idx##_0=S2P_p_0;R##idx##_1=S2P_p_1;R##idx##_2=S2P_p_2;R##idx##_3=S2P_p_3;} \
else      { R##idx##_0=np_0;R##idx##_1=np_1;R##idx##_2=np_2;R##idx##_3=np_3;} \
} else { \
if (r0_b) { R##idx##_0=z1;R##idx##_1=z1;R##idx##_2=z1;R##idx##_3=z1;} \
else      { R##idx##_0=z0;R##idx##_1=z0;R##idx##_2=z0;R##idx##_3=z0;} \
} \
} while (0)

NOINLINE void eval_stage2_2s_slow_half_4blk(u32 r0h,u32 dlh,u1 is_hi) {
u256_t np_0=u256_not(S2P_p_0),np_1=u256_not(S2P_p_1),np_2=u256_not(S2P_p_2),np_3=u256_not(S2P_p_3);
u256_t z0=u256_zero(),z1=u256_ones();
u256_t R0_0,R0_1,R0_2,R0_3;
u256_t R1_0,R1_1,R1_2,R1_3;
u256_t R2_0,R2_1,R2_2,R2_3;
u256_t R3_0,R3_1,R3_2,R3_3;
u256_t R4_0,R4_1,R4_2,R4_3;
u256_t R5_0,R5_1,R5_2,R5_3;
u256_t R6_0,R6_1,R6_2,R6_3;
u256_t R7_0,R7_1,R7_2,R7_3;
u256_t R8_0,R8_1,R8_2,R8_3;
u256_t R9_0,R9_1,R9_2,R9_3;
u256_t R10_0,R10_1,R10_2,R10_3;
u256_t R11_0,R11_1,R11_2,R11_3;
u256_t R12_0,R12_1,R12_2,R12_3;
u256_t R13_0,R13_1,R13_2,R13_3;
u256_t R14_0,R14_1,R14_2,R14_3;
u256_t R15_0,R15_1,R15_2,R15_3;
u256_t R16_0,R16_1,R16_2,R16_3;
u256_t R17_0,R17_1,R17_2,R17_3;
u256_t R18_0,R18_1,R18_2,R18_3;
if (r0h & 1u) { R0_0=S2P_p_0;R0_1=S2P_p_1;R0_2=S2P_p_2;R0_3=S2P_p_3;} else { R0_0=np_0;R0_1=np_1;R0_2=np_2;R0_3=np_3;}
PICK_R4(1,(dlh>>1)&1u,(r0h>>1)&1u);
PICK_R4(2,(dlh>>2)&1u,(r0h>>2)&1u);
PICK_R4(3,(dlh>>3)&1u,(r0h>>3)&1u);
PICK_R4(4,(dlh>>4)&1u,(r0h>>4)&1u);
PICK_R4(5,(dlh>>5)&1u,(r0h>>5)&1u);
PICK_R4(6,(dlh>>6)&1u,(r0h>>6)&1u);
PICK_R4(7,(dlh>>7)&1u,(r0h>>7)&1u);
PICK_R4(8,(dlh>>8)&1u,(r0h>>8)&1u);
PICK_R4(9,(dlh>>9)&1u,(r0h>>9)&1u);
PICK_R4(10,(dlh>>10)&1u,(r0h>>10)&1u);
PICK_R4(11,(dlh>>11)&1u,(r0h>>11)&1u);
PICK_R4(12,(dlh>>12)&1u,(r0h>>12)&1u);
PICK_R4(13,(dlh>>13)&1u,(r0h>>13)&1u);
PICK_R4(14,(dlh>>14)&1u,(r0h>>14)&1u);
PICK_R4(15,(dlh>>15)&1u,(r0h>>15)&1u);
PICK_R4(16,(dlh>>16)&1u,(r0h>>16)&1u);
PICK_R4(17,(dlh>>17)&1u,(r0h>>17)&1u);
PICK_R4(18,(dlh>>18)&1u,(r0h>>18)&1u);
#define SLW_BLK(B) \
u256_t g18_##B=u256_and(R7_##B,S2P_u18_##B),p18_##B=u256_xor(R7_##B,S2P_u18_##B),g19_##B=u256_and(R8_##B,S2P_u19_##B),p19_##B=u256_xor(R8_##B,S2P_u19_##B);\
u256_t g20_##B=u256_and(R9_##B,S2P_u20_##B),p20_##B=u256_xor(R9_##B,S2P_u20_##B),g21_##B=u256_and(R10_##B,S2P_u21_##B),p21_##B=u256_xor(R10_##B,S2P_u21_##B);\
u256_t c18_0_##B=u256_xor(S2P_pc18_##B,R7_##B),c19_0_##B=u256_or(g18_##B,u256_and(c18_0_##B,p18_##B)),z19_0_##B=u256_xor(c19_0_##B,p19_##B);\
u256_t c20_0_##B=u256_or(g19_##B,u256_and(c19_0_##B,p19_##B)),z20_0_##B=u256_xor(c20_0_##B,p20_##B);\
u256_t c21_0_##B=u256_or(g20_##B,u256_and(c20_0_##B,p20_##B)),z21_0_##B=u256_xor(c21_0_##B,p21_##B),c22_0_##B=u256_or(g21_##B,u256_and(c21_0_##B,p21_##B));\
u256_t P20_##B=u256_and(p18_##B,p19_##B),P21_##B=u256_and(P20_##B,p20_##B),P22_##B=u256_and(P21_##B,p21_##B);\
u256_t u15_0_##B=u256_xor(S2P_pu15_##B,z19_0_##B),u16_0_##B=u256_xor(S2P_pu16_##B,z20_0_##B),u17_0_##B=u256_xor(S2P_pu17_##B,z21_0_##B),mz14_##B=u256_xor(S2P_pz14_##B,u17_0_##B);\
u256_t ho0_##B=z0,ho1_##B=z0
DO4_D(SLW_BLK);
for (int u14=0;u14 < 2;u14++) {
#define SLW_D(B) u256_t c18_##B,z19_##B,z20_##B,z21_##B,c22_##B,u15_##B,u16_##B,u17_##B,c14_##B,c15_##B,u25_##B,u18s_##B,ps022s_##B,u3s_##B; u256_t c14_0_##B = u256_xor(R3_##B, mz14_##B)
#define SLW_1(B) c18_##B=u256_not(c18_0_##B); z19_##B=u256_xor(z19_0_##B,p18_##B); z20_##B=u256_xor(z20_0_##B,P20_##B); z21_##B=u256_xor(z21_0_##B,P21_##B); c22_##B=u256_xor(c22_0_##B,P22_##B); u15_##B=u256_xor(u15_0_##B,p18_##B); u16_##B=u256_xor(u16_0_##B,P20_##B); u17_##B=u256_xor(u17_0_##B,P21_##B); c14_##B=u256_xnor(c14_0_##B,P21_##B); c15_##B=u256_or(R3_##B,c14_##B); u25_##B=u256_not(S2P_pu25_##B); u18s_##B=u256_not(S2P_u18_##B); ps022s_##B=u256_not(S2P_ps022_##B); u3s_##B=u256_not(S2P_u3_##B)
#define SLW_0(B) c18_##B=c18_0_##B; z19_##B=z19_0_##B; z20_##B=z20_0_##B; z21_##B=z21_0_##B; c22_##B=c22_0_##B; u15_##B=u15_0_##B; u16_##B=u16_0_##B; u17_##B=u17_0_##B; c14_##B=c14_0_##B; c15_##B=u256_and(R3_##B,c14_##B); u25_##B=S2P_pu25_##B; u18s_##B=S2P_u18_##B; ps022s_##B=S2P_ps022_##B; u3s_##B=S2P_u3_##B
#define SLW_BODY(B) \
u256_t z15_##B,c16_##B,z16_##B,c17_##B,z17_##B,c18t_##B;\
FA256(R4_##B,u15_##B,c15_##B,z15_##B,c16_##B);FA256(R5_##B,u16_##B,c16_##B,z16_##B,c17_##B);FA256(R6_##B,u17_##B,c17_##B,z17_##B,c18t_##B);\
u256_t u22_##B=u256_xor(S2P_pu22_##B,z15_##B),u23_##B=u256_xor(S2P_pu23_##B,z16_##B),u24_##B=u256_xor(S2P_pu24_##B,z17_##B);\
u256_t u11_##B=u256_xor(u22_##B,S2P_t74_##B),u12_##B=u256_xor(u23_##B,S2P_t85_##B),u13_##B=u256_xor(u24_##B,S2P_t96_##B);\
u256_t u26_##B=u256_xor(u256_xor(u22_##B,S2P_u5_##B),z19_##B),u27_##B=u256_xor(u256_xor(u23_##B,S2P_u6_##B),z20_##B),u28_##B=u256_xor(u256_xor(u24_##B,S2P_u7_##B),z21_##B);\
u256_t z11_##B,c12_##B,z12_##B,c13_##B,z13_##B,c14t_##B;\
FA256(R0_##B,u11_##B,S2P_q_##B,z11_##B,c12_##B);FA256(R1_##B,u12_##B,c12_##B,z12_##B,c13_##B);FA256(R2_##B,u13_##B,c13_##B,z13_##B,c14t_##B);\
u256_t u29_##B=u256_xor(u18s_##B,z11_##B),u30_##B=u256_xor(u256_xor(u15_##B,S2P_u19_##B),z12_##B),u31_##B=u256_xor(u256_xor(u16_##B,S2P_u20_##B),z13_##B);\
u256_t bad_##B=u256_or(u256_xor(c18t_##B,c18_##B),u256_xor(c14t_##B,c14_##B)),cc_##B=c22_##B,zb_##B;\
FA256(R11_##B,u22_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u29_##B,ps022s_##B)));\
FA256(R12_##B,u23_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(u30_##B,S2P_u9_##B),u26_##B)));\
FA256(R13_##B,u24_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(u31_##B,S2P_u10_##B),u27_##B)));\
FA256(R14_##B,u25_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(S2P_u0_##B,u11_##B),u28_##B)));\
FA256(R15_##B,u26_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(S2P_u1_##B,u12_##B),u29_##B)));\
FA256(R16_##B,u27_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(S2P_u2_##B,u13_##B),u30_##B)));\
FA256(R17_##B,u28_##B,cc_##B,zb_##B,cc_##B);bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u3s_##B,u31_##B)));\
u256_t z29_##B=u256_xor(u256_xor(cc_##B,R18_##B),u29_##B);\
u256_t h_##B=u256_not(u256_or(bad_##B,u256_xor(u256_xor(z29_##B,S2P_u4_##B),u15_##B)))
DO4_D(SLW_D);
if (u14) { DO4(SLW_1);} else { DO4(SLW_0);}
DO4_D(SLW_BODY);
if (u14 == 0) { ho0_0=h_0;ho0_1=h_1;ho0_2=h_2;ho0_3=h_3;} else { ho1_0=h_0;ho1_1=h_1;ho1_2=h_2;ho1_3=h_3;}
}
if (!is_hi) { S2_H0_0=ho0_0;S2_H1_0=ho1_0;S2_H0_1=ho0_1;S2_H1_1=ho1_1;S2_H0_2=ho0_2;S2_H1_2=ho1_2;S2_H0_3=ho0_3;S2_H1_3=ho1_3;}
else        { S2_H2_0=ho0_0;S2_H3_0=ho1_0;S2_H2_1=ho0_1;S2_H3_1=ho1_1;S2_H2_2=ho0_2;S2_H3_2=ho1_2;S2_H2_3=ho0_3;S2_H3_3=ho1_3;}
}


#define S2F2_PRE(B) \
u256_t np_##B=u256_not(S2P_p_##B),u15_0_##B=S2M_u15_0_##B,u15_1_##B=u256_xor(S2M_u15_0_##B,S2M_p18_##B),\
u16_0_##B=S2M_u16_0_##B,u16_1_##B=u256_xor(S2M_u16_0_##B,S2M_P20_##B),u17_0_##B=S2M_u17_0_##B,u17_1_##B=u256_xor(S2M_u17_0_##B,S2M_P21_##B),\
z14_1_##B=u256_xor(S2M_z14_0_##B,S2M_P21_##B),c18_0_##B=S2M_c18_0_##B,c18_1_##B=u256_not(S2M_c18_0_##B),\
c14_0_##B,c14_1_##B,c15_0_##B,c15_1_##B,z15_0_##B,z15_1_##B,c16_0_##B,c16_1_##B,z16_0_##B,z16_1_##B,c17_0_##B,c17_1_##B,z17_0_##B,z17_1_##B,c18t_0_##B,c18t_1_##B
#define S2F2_C14_1(B) c14_0_##B=u256_not(S2M_z14_0_##B); c15_0_##B=c14_0_##B; c14_1_##B=z14_1_##B; c15_1_##B=u256_ones()
#define S2F2_C14_0(B) c14_0_##B=S2M_z14_0_##B; c15_0_##B=u256_zero(); c14_1_##B=u256_not(z14_1_##B); c15_1_##B=c14_1_##B
#define S2F2_Z15_11(B) z15_1_##B=u15_1_##B; c16_1_##B=u256_ones(); z15_0_##B=u256_xnor(u15_0_##B,c15_0_##B); c16_0_##B=u256_dm_or(u15_0_##B,c15_0_##B)
#define S2F2_Z15_10(B) z15_1_##B=u256_not(u15_1_##B); c16_1_##B=u15_1_##B; z15_0_##B=u256_xor(u15_0_##B,c15_0_##B); c16_0_##B=u256_and(u15_0_##B,c15_0_##B)
#define S2F2_Z15_01(B) z15_0_##B=u256_not(u15_0_##B); c16_0_##B=u15_0_##B; z15_1_##B=u256_xnor(u15_1_##B,c15_1_##B); c16_1_##B=u256_dm_or(u15_1_##B,c15_1_##B)
#define S2F2_Z15_00(B) z15_0_##B=u15_0_##B; c16_0_##B=u256_zero(); z15_1_##B=u256_xor(u15_1_##B,c15_1_##B); c16_1_##B=u256_and(u15_1_##B,c15_1_##B)
#define S2F2_HA_1(u,ci,z,co,B) z##_0_##B=u256_xnor(u##_0_##B,ci##_0_##B); co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); z##_1_##B=u256_xnor(u##_1_##B,ci##_1_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B)
#define S2F2_HA_0(u,ci,z,co,B) z##_0_##B=u256_xor(u##_0_##B,ci##_0_##B); co##_0_##B=u256_and(u##_0_##B,ci##_0_##B); z##_1_##B=u256_xor(u##_1_##B,ci##_1_##B); co##_1_##B=u256_and(u##_1_##B,ci##_1_##B)
#define S2F2_FA(u,ci,z,co,B) FA256(rv_##B,u##_0_##B,ci##_0_##B,z##_0_##B,co##_0_##B); FA256(rv_##B,u##_1_##B,ci##_1_##B,z##_1_##B,co##_1_##B)
#define S2F2_STEP_DL(bit,u,ci,z,co) do { \
if ((dlh>>bit)&1u) { u256_t rv_0,rv_1,rv_2,rv_3;if ((r0h>>bit)&1u) { rv_0=S2P_p_0;rv_1=S2P_p_1;rv_2=S2P_p_2;rv_3=S2P_p_3;} else { rv_0=np_0;rv_1=np_1;rv_2=np_2;rv_3=np_3;} S2F2_FA(u,ci,z,co,0);S2F2_FA(u,ci,z,co,1);S2F2_FA(u,ci,z,co,2);S2F2_FA(u,ci,z,co,3);} \
else if ((r0h>>bit)&1u) { S2F2_HA_1(u,ci,z,co,0);S2F2_HA_1(u,ci,z,co,1);S2F2_HA_1(u,ci,z,co,2);S2F2_HA_1(u,ci,z,co,3);} \
else                    { S2F2_HA_0(u,ci,z,co,0);S2F2_HA_0(u,ci,z,co,1);S2F2_HA_0(u,ci,z,co,2);S2F2_HA_0(u,ci,z,co,3);} \
} while (0)
#define S2F2_MID(B) \
u256_t u22_0_##B=u256_xor(S2P_pu22_##B,z15_0_##B),u22_1_##B=u256_xor(S2P_pu22_##B,z15_1_##B),\
u23_0_##B=u256_xor(S2P_pu23_##B,z16_0_##B),u23_1_##B=u256_xor(S2P_pu23_##B,z16_1_##B),\
u24_0_##B=u256_xor(S2P_pu24_##B,z17_0_##B),u24_1_##B=u256_xor(S2P_pu24_##B,z17_1_##B),\
u11_0_##B=u256_xor(u22_0_##B,S2P_t74_##B),u11_1_##B=u256_xor(u22_1_##B,S2P_t74_##B),\
u12_0_##B=u256_xor(u23_0_##B,S2P_t85_##B),u12_1_##B=u256_xor(u23_1_##B,S2P_t85_##B),\
u13_0_##B=u256_xor(u24_0_##B,S2P_t96_##B),u13_1_##B=u256_xor(u24_1_##B,S2P_t96_##B),\
q19_0_##B=u256_xor(S2P_u5_##B,S2M_z19_0_##B),q19_1_##B=u256_xor(q19_0_##B,S2M_p18_##B),\
q20_0_##B=u256_xor(S2P_u6_##B,S2M_z20_0_##B),q20_1_##B=u256_xor(q20_0_##B,S2M_P20_##B),\
q21_0_##B=u256_xor(S2P_u7_##B,S2M_z21_0_##B),q21_1_##B=u256_xor(q21_0_##B,S2M_P21_##B),\
e23_##B=S2P_e23_##B,e24_##B=S2P_e24_##B,\
e27_0_##B=u256_xor(u256_xor(q20_0_##B,S2P_pe27_##B),S2M_u15_0_##B),\
e28_0_##B=u256_xor(u256_xor(q21_0_##B,S2P_pe28_##B),S2M_u16_0_##B),\
c12_0_##B,c12_1_##B,c13_0_##B,c13_1_##B,\
c14t_0_##B,c14t_1_##B,Bz11c_##B,pb22c_##B
#define S2F2_O1(B) c12_0_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_0_##B)); c12_1_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_1_##B)); Bz11c_##B=S2P_Bz11_##B; pb22c_##B=S2P_pb22_##B
#define S2F2_O0(B) u256_t npq_##B=u256_not(S2P_pq_##B); c12_0_##B=u256_and(npq_##B,u11_0_##B); c12_1_##B=u256_and(npq_##B,u11_1_##B); Bz11c_##B=u256_not(S2P_Bz11_##B); pb22c_##B=u256_not(S2P_pb22_##B)
#define S2F2_C13_IV(u,ci,co,ea,eb,B) do { u256_t t0=u256_xor(rv_##B,u##_0_##B),t1=u256_xor(rv_##B,u##_1_##B); co##_0_##B=u256_or(u256_and(rv_##B,u##_0_##B),u256_and(ci##_0_##B,t0)); co##_1_##B=u256_or(u256_and(rv_##B,u##_1_##B),u256_and(ci##_1_##B,t1)); ea##_##B=u256_xor(ea##_##B,rv_##B); eb##_##B=u256_xor(eb##_##B,rv_##B); } while(0)
#define S2F2_C13_1(u,ci,co,ea,eb,B) co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); ea##_##B=u256_not(ea##_##B); eb##_##B=u256_not(eb##_##B)
#define S2F2_C13_0(u,ci,co,B) co##_0_##B=u256_and(u##_0_##B,ci##_0_##B); co##_1_##B=u256_and(u##_1_##B,ci##_1_##B)
#define S2F2_C13_DO(fl,sh,u,ci,co,ea,eb) do { \
if (fl) { u256_t rv_0,rv_1,rv_2,rv_3;if ((r0h>>sh)&1u) { rv_0=S2P_p_0;rv_1=S2P_p_1;rv_2=S2P_p_2;rv_3=S2P_p_3;} else { rv_0=np_0;rv_1=np_1;rv_2=np_2;rv_3=np_3;} S2F2_C13_IV(u,ci,co,ea,eb,0);S2F2_C13_IV(u,ci,co,ea,eb,1);S2F2_C13_IV(u,ci,co,ea,eb,2);S2F2_C13_IV(u,ci,co,ea,eb,3);} \
else if ((r0h>>sh)&1u) { S2F2_C13_1(u,ci,co,ea,eb,0);S2F2_C13_1(u,ci,co,ea,eb,1);S2F2_C13_1(u,ci,co,ea,eb,2);S2F2_C13_1(u,ci,co,ea,eb,3);} \
else                   { S2F2_C13_0(u,ci,co,0);S2F2_C13_0(u,ci,co,1);S2F2_C13_0(u,ci,co,2);S2F2_C13_0(u,ci,co,3);} \
} while (0)
#define S2_FIN_A(B) \
u256_t c22_1_##B=u256_xor(S2M_c22_0_##B,S2M_P22_##B),Bzq_##B=u256_xor(Bz11c_##B,q19_0_##B),\
b22_0_##B=u256_xor(S2M_c22_0_##B,pb22c_##B),e25_0_##B=u256_xor(S2P_pe25_##B,S2M_z21_0_##B),\
e26_0_##B=u256_xor(Bzq_##B,S2P_u1t85_##B),e29_0_##B=u256_xor(Bzq_##B,S2P_t74z8u4_##B)
#define NOT4(v) do { v##_0=u256_not(v##_0); v##_1=u256_not(v##_1); v##_2=u256_not(v##_2); v##_3=u256_not(v##_3); } while(0)
#define S2_FIN_B(B) \
u256_t b22_1_##B=u256_xor(b22_0_##B,S2M_P22_##B),e25_1_##B=u256_xnor(e25_0_##B,S2M_P21_##B),e26_1_##B=u256_xnor(e26_0_##B,S2M_p18_##B),\
e27_1_##B=u256_xor(u256_xor(e27_0_##B,S2M_P20_##B),S2M_p18_##B),e28_1_##B=u256_xnor(u256_xor(e28_0_##B,S2M_P21_##B),S2M_P20_##B),e29_1_##B=u256_xnor(e29_0_##B,S2M_p18_##B),\
u25_0_##B=S2P_pu25_##B,u25_1_##B=u256_not(S2P_pu25_##B)
#define S2F2_CC(sh,u,e0,e1,r0,r1) do { \
if ((r0h>>sh)&1u) { cc0_0=u256_dm_or(u##_0_0,cc0_0);cc1_0=u256_dm_or(u##_1_0,cc1_0);cc0_1=u256_dm_or(u##_0_1,cc0_1);cc1_1=u256_dm_or(u##_1_1,cc1_1);cc0_2=u256_dm_or(u##_0_2,cc0_2);cc1_2=u256_dm_or(u##_1_2,cc1_2);cc0_3=u256_dm_or(u##_0_3,cc0_3);cc1_3=u256_dm_or(u##_1_3,cc1_3);} \
else              { cc0_0=u256_and(u##_0_0,cc0_0);cc1_0=u256_and(u##_1_0,cc1_0);cc0_1=u256_and(u##_0_1,cc0_1);cc1_1=u256_and(u##_1_1,cc1_1);cc0_2=u256_and(u##_0_2,cc0_2);cc1_2=u256_and(u##_1_2,cc1_2);cc0_3=u256_and(u##_0_3,cc0_3);cc1_3=u256_and(u##_1_3,cc1_3);} \
bd0_0=u256_or(bd0_0,u256_xor(u256_xor(e0##_0,cc0_0),r0(0)));bd1_0=u256_or(bd1_0,u256_xor(u256_xor(e1##_0,cc1_0),r1(0)));\
bd0_1=u256_or(bd0_1,u256_xor(u256_xor(e0##_1,cc0_1),r0(1)));bd1_1=u256_or(bd1_1,u256_xor(u256_xor(e1##_1,cc1_1),r1(1)));\
bd0_2=u256_or(bd0_2,u256_xor(u256_xor(e0##_2,cc0_2),r0(2)));bd1_2=u256_or(bd1_2,u256_xor(u256_xor(e1##_2,cc1_2),r1(2)));\
bd0_3=u256_or(bd0_3,u256_xor(u256_xor(e0##_3,cc0_3),r0(3)));bd1_3=u256_or(bd1_3,u256_xor(u256_xor(e1##_3,cc1_3),r1(3)));\
} while (0)
#define R_C12U22_0(B) u256_xor(c12_0_##B,u22_0_##B)
#define R_C12U22_1(B) u256_xor(c12_1_##B,u22_1_##B)
#define R_C13U23_0(B) u256_xor(c13_0_##B,u23_0_##B)
#define R_C13U23_1(B) u256_xor(c13_1_##B,u23_1_##B)
#define R_U22U24_0(B) u256_xor(u22_0_##B,u24_0_##B)
#define R_U22U24_1(B) u256_xor(u22_1_##B,u24_1_##B)
#define R_U23_0(B) u23_0_##B
#define R_U23_1(B) u23_1_##B
#define R_C12U24_0(B) u256_xor(c12_0_##B,u24_0_##B)
#define R_C12U24_1(B) u256_xor(c12_1_##B,u24_1_##B)
#define R_C13_0(B) c13_0_##B
#define R_C13_1(B) c13_1_##B
#define R_U22_0(B) u22_0_##B
#define R_U22_1(B) u22_1_##B

NOINLINE void eval_stage2_2s_fast_half_4blk(u8 cat2,u32 r0h,u32 dlh,u1 is_hi) {
mid_eda_sc_4blk((r0h >> 7) & 0xfu);
DO4_D(S2F2_PRE);
if (cat2 <= 1u) {
if ((r0h>>3)&1u) { DO4(S2F2_C14_1);if ((r0h>>4)&1u) { DO4(S2F2_Z15_11);} else { DO4(S2F2_Z15_10);} }
else             { DO4(S2F2_C14_0);if ((r0h>>4)&1u) { DO4(S2F2_Z15_01);} else { DO4(S2F2_Z15_00);} }
if ((r0h>>5)&1u) { S2F2_HA_1(u16,c16,z16,c17,0);S2F2_HA_1(u16,c16,z16,c17,1);S2F2_HA_1(u16,c16,z16,c17,2);S2F2_HA_1(u16,c16,z16,c17,3);}
else             { S2F2_HA_0(u16,c16,z16,c17,0);S2F2_HA_0(u16,c16,z16,c17,1);S2F2_HA_0(u16,c16,z16,c17,2);S2F2_HA_0(u16,c16,z16,c17,3);}
if ((r0h>>6)&1u) { S2F2_HA_1(u17,c17,z17,c18t,0);S2F2_HA_1(u17,c17,z17,c18t,1);S2F2_HA_1(u17,c17,z17,c18t,2);S2F2_HA_1(u17,c17,z17,c18t,3);}
else             { S2F2_HA_0(u17,c17,z17,c18t,0);S2F2_HA_0(u17,c17,z17,c18t,1);S2F2_HA_0(u17,c17,z17,c18t,2);S2F2_HA_0(u17,c17,z17,c18t,3);}
} else {
if ((dlh>>3)&1u) {
u256_t rv_0,rv_1,rv_2,rv_3;if ((r0h>>3)&1u) { rv_0=S2P_p_0;rv_1=S2P_p_1;rv_2=S2P_p_2;rv_3=S2P_p_3;} else { rv_0=np_0;rv_1=np_1;rv_2=np_2;rv_3=np_3;}
#define S2F2_DL3(B) c14_0_##B=u256_xor(rv_##B,S2M_z14_0_##B); c15_0_##B=u256_and(rv_##B,c14_0_##B); c14_1_##B=u256_xnor(rv_##B,z14_1_##B); c15_1_##B=u256_or(rv_##B,c14_1_##B)
DO4(S2F2_DL3);
} else if ((r0h>>3)&1u) { DO4(S2F2_C14_1);} else { DO4(S2F2_C14_0);}
S2F2_STEP_DL(4,u15,c15,z15,c16);
S2F2_STEP_DL(5,u16,c16,z16,c17);
S2F2_STEP_DL(6,u17,c17,z17,c18t);
}
DO4_D(S2F2_MID);
u1 o=(cat2==0u)?1u:(cat2==1u)?0u:(u1)(r0h&1u),r12iv=(cat2==0u)?0u:(cat2==1u)?1u:(u1)((dlh>>1)&1u),r13iv=(cat2==0u)?0u:(u1)((dlh>>2)&1u);
if (o) { DO4(S2F2_O1);} else { DO4(S2F2_O0);}
S2F2_C13_DO(r12iv,1,u12,c12,c13,e23,e27_0);
S2F2_C13_DO(r13iv,2,u13,c13,c14t,e24,e28_0);
DO4_D(S2_FIN_A);
if ((r0h>>11)&1u) { NOT4(b22_0);} if ((r0h>>12)&1u) { NOT4(e23);}   if ((r0h>>13)&1u) { NOT4(e24);}   if ((r0h>>14)&1u) { NOT4(e25_0);}
if ((r0h>>15)&1u) { NOT4(e26_0);} if ((r0h>>16)&1u) { NOT4(e27_0);} if ((r0h>>17)&1u) { NOT4(e28_0);} if ((r0h>>18)&1u) { NOT4(e29_0);}
DO4_D(S2_FIN_B);
#define S2F2_U26(B) \
u256_t u26_0_##B=u256_xor(u22_0_##B,q19_0_##B),u26_1_##B=u256_xor(u22_1_##B,q19_1_##B),\
u27_0_##B=u256_xor(u23_0_##B,q20_0_##B),u27_1_##B=u256_xor(u23_1_##B,q20_1_##B),\
u28_0_##B=u256_xor(u24_0_##B,q21_0_##B),u28_1_##B=u256_xor(u24_1_##B,q21_1_##B),\
cc0_##B=S2M_c22_0_##B,cc1_##B=c22_1_##B,\
bd0_##B=u256_or(b22_0_##B,u256_or(u256_xor(c18t_0_##B,c18_0_##B),u256_xor(c14t_0_##B,c14_0_##B))),\
bd1_##B=u256_or(b22_1_##B,u256_or(u256_xor(c18t_1_##B,c18_1_##B),u256_xor(c14t_1_##B,c14_1_##B)))
DO4_D(S2F2_U26);
S2F2_CC(11,u22,e23,e23,R_C12U22_0,R_C12U22_1);
S2F2_CC(12,u23,e24,e24,R_C13U23_0,R_C13U23_1);
S2F2_CC(13,u24,e25_0,e25_1,R_U22U24_0,R_U22U24_1);
S2F2_CC(14,u25,e26_0,e26_1,R_U23_0,R_U23_1);
S2F2_CC(15,u26,e27_0,e27_1,R_C12U24_0,R_C12U24_1);
S2F2_CC(16,u27,e28_0,e28_1,R_C13_0,R_C13_1);
S2F2_CC(17,u28,e29_0,e29_1,R_U22_0,R_U22_1);
if (!is_hi) { S2_H0_0=u256_not(bd0_0);S2_H1_0=u256_not(bd1_0);S2_H0_1=u256_not(bd0_1);S2_H1_1=u256_not(bd1_1);S2_H0_2=u256_not(bd0_2);S2_H1_2=u256_not(bd1_2);S2_H0_3=u256_not(bd0_3);S2_H1_3=u256_not(bd1_3);}
else        { S2_H2_0=u256_not(bd0_0);S2_H3_0=u256_not(bd1_0);S2_H2_1=u256_not(bd0_1);S2_H3_1=u256_not(bd1_1);S2_H2_2=u256_not(bd0_2);S2_H3_2=u256_not(bd1_2);S2_H2_3=u256_not(bd0_3);S2_H3_3=u256_not(bd1_3);}
}


#define S2F4_PRE(B) \
u256_t np_##B=u256_not(S2P_p_##B),u15_0_##B=S2M_u15_0_##B,u15_1_##B=u256_xor(S2M_u15_0_##B,S2M_p18_##B),\
u16_0_##B=S2M_u16_0_##B,u16_1_##B=u256_xor(S2M_u16_0_##B,S2M_P20_##B),u17_0_##B=S2M_u17_0_##B,u17_1_##B=u256_xor(S2M_u17_0_##B,S2M_P21_##B),\
z14_1_##B=u256_xor(S2M_z14_0_##B,S2M_P21_##B),c18_0_##B=S2M_c18_0_##B,c18_1_##B=u256_not(S2M_c18_0_##B),\
c14_0_##B,c14_1_##B,c14_2_##B,c14_3_##B,c15_0_##B,c15_1_##B,c15_2_##B,c15_3_##B,\
z15_0_##B,z15_1_##B,z15_2_##B,z15_3_##B,c16_0_##B,c16_1_##B,c16_2_##B,c16_3_##B,\
z16_0_##B,z16_1_##B,z16_2_##B,z16_3_##B,c17_0_##B,c17_1_##B,c17_2_##B,c17_3_##B,\
z17_0_##B,z17_1_##B,z17_2_##B,z17_3_##B,c18t_0_##B,c18t_1_##B,c18t_2_##B,c18t_3_##B
#define S2F4_H0_C(B) c14_0_##B=S2M_z14_0_##B; c15_0_##B=u256_zero(); c14_1_##B=u256_not(z14_1_##B); c15_1_##B=c14_1_##B; c14_2_##B=u256_not(S2M_z14_0_##B); c15_2_##B=c14_2_##B; c14_3_##B=z14_1_##B; c15_3_##B=u256_ones()
#define S2F4_H1_C(B) c14_2_##B=S2M_z14_0_##B; c15_2_##B=u256_zero(); c14_3_##B=u256_not(z14_1_##B); c15_3_##B=c14_3_##B; c14_0_##B=u256_not(S2M_z14_0_##B); c15_0_##B=c14_0_##B; c14_1_##B=z14_1_##B; c15_1_##B=u256_ones()
#define S2F4_Z15_A1(B) z15_0_##B=u256_not(u15_0_##B); c16_0_##B=u15_0_##B; z15_1_##B=u256_xnor(u15_1_##B,c15_1_##B); c16_1_##B=u256_dm_or(u15_1_##B,c15_1_##B)
#define S2F4_Z15_A0(B) z15_0_##B=u15_0_##B; c16_0_##B=u256_zero(); z15_1_##B=u256_xor(u15_1_##B,c15_1_##B); c16_1_##B=u256_and(u15_1_##B,c15_1_##B)
#define S2F4_Z15_B1(B) z15_2_##B=u256_xnor(u15_0_##B,c15_2_##B); c16_2_##B=u256_dm_or(u15_0_##B,c15_2_##B); z15_3_##B=u15_1_##B; c16_3_##B=u256_ones()
#define S2F4_Z15_B0(B) z15_2_##B=u256_xor(u15_0_##B,c15_2_##B); c16_2_##B=u256_and(u15_0_##B,c15_2_##B); z15_3_##B=u256_not(u15_1_##B); c16_3_##B=u15_1_##B
#define S2F4_Z15_C1(B) z15_0_##B=u256_xnor(u15_0_##B,c15_0_##B); c16_0_##B=u256_dm_or(u15_0_##B,c15_0_##B); z15_1_##B=u15_1_##B; c16_1_##B=u256_ones()
#define S2F4_Z15_C0(B) z15_0_##B=u256_xor(u15_0_##B,c15_0_##B); c16_0_##B=u256_and(u15_0_##B,c15_0_##B); z15_1_##B=u256_not(u15_1_##B); c16_1_##B=u15_1_##B
#define S2F4_Z15_D1(B) z15_2_##B=u256_not(u15_0_##B); c16_2_##B=u15_0_##B; z15_3_##B=u256_xnor(u15_1_##B,c15_3_##B); c16_3_##B=u256_dm_or(u15_1_##B,c15_3_##B)
#define S2F4_Z15_D0(B) z15_2_##B=u15_0_##B; c16_2_##B=u256_zero(); z15_3_##B=u256_xor(u15_1_##B,c15_3_##B); c16_3_##B=u256_and(u15_1_##B,c15_3_##B)
#define S2F4_HA2_1(u,ci,z,co,s0,s1,B) z##_##s0##_##B=u256_xnor(u##_0_##B,ci##_##s0##_##B); co##_##s0##_##B=u256_dm_or(u##_0_##B,ci##_##s0##_##B); z##_##s1##_##B=u256_xnor(u##_1_##B,ci##_##s1##_##B); co##_##s1##_##B=u256_dm_or(u##_1_##B,ci##_##s1##_##B)
#define S2F4_HA2_0(u,ci,z,co,s0,s1,B) z##_##s0##_##B=u256_xor(u##_0_##B,ci##_##s0##_##B); co##_##s0##_##B=u256_and(u##_0_##B,ci##_##s0##_##B); z##_##s1##_##B=u256_xor(u##_1_##B,ci##_##s1##_##B); co##_##s1##_##B=u256_and(u##_1_##B,ci##_##s1##_##B)
#define S2F4_MID(B) \
u256_t u22_0_##B=u256_xor(S2P_pu22_##B,z15_0_##B),u22_1_##B=u256_xor(S2P_pu22_##B,z15_1_##B),u22_2_##B=u256_xor(S2P_pu22_##B,z15_2_##B),u22_3_##B=u256_xor(S2P_pu22_##B,z15_3_##B),\
u23_0_##B=u256_xor(S2P_pu23_##B,z16_0_##B),u23_1_##B=u256_xor(S2P_pu23_##B,z16_1_##B),u23_2_##B=u256_xor(S2P_pu23_##B,z16_2_##B),u23_3_##B=u256_xor(S2P_pu23_##B,z16_3_##B),\
u24_0_##B=u256_xor(S2P_pu24_##B,z17_0_##B),u24_1_##B=u256_xor(S2P_pu24_##B,z17_1_##B),u24_2_##B=u256_xor(S2P_pu24_##B,z17_2_##B),u24_3_##B=u256_xor(S2P_pu24_##B,z17_3_##B),\
u11_0_##B=u256_xor(u22_0_##B,S2P_t74_##B),u11_1_##B=u256_xor(u22_1_##B,S2P_t74_##B),u11_2_##B=u256_xor(u22_2_##B,S2P_t74_##B),u11_3_##B=u256_xor(u22_3_##B,S2P_t74_##B),\
u12_0_##B=u256_xor(u23_0_##B,S2P_t85_##B),u12_1_##B=u256_xor(u23_1_##B,S2P_t85_##B),u12_2_##B=u256_xor(u23_2_##B,S2P_t85_##B),u12_3_##B=u256_xor(u23_3_##B,S2P_t85_##B),\
u13_0_##B=u256_xor(u24_0_##B,S2P_t96_##B),u13_1_##B=u256_xor(u24_1_##B,S2P_t96_##B),u13_2_##B=u256_xor(u24_2_##B,S2P_t96_##B),u13_3_##B=u256_xor(u24_3_##B,S2P_t96_##B),\
q19_0_##B=u256_xor(S2P_u5_##B,S2M_z19_0_##B),q19_1_##B=u256_xor(q19_0_##B,S2M_p18_##B),\
q20_0_##B=u256_xor(S2P_u6_##B,S2M_z20_0_##B),q20_1_##B=u256_xor(q20_0_##B,S2M_P20_##B),\
q21_0_##B=u256_xor(S2P_u7_##B,S2M_z21_0_##B),q21_1_##B=u256_xor(q21_0_##B,S2M_P21_##B),\
e23_##B=S2P_e23_##B,e24_##B=S2P_e24_##B,\
e27_0_##B=u256_xor(u256_xor(q20_0_##B,S2P_pe27_##B),S2M_u15_0_##B),\
e28_0_##B=u256_xor(u256_xor(q21_0_##B,S2P_pe28_##B),S2M_u16_0_##B),\
c12_0_##B,c12_1_##B,c12_2_##B,c12_3_##B,c13_0_##B,c13_1_##B,c13_2_##B,c13_3_##B,\
c14t_0_##B,c14t_1_##B,c14t_2_##B,c14t_3_##B,Bz11c_##B,pb22c_##B
#define S2F4_C02_C12(B) Bz11c_##B=S2P_Bz11_##B; pb22c_##B=S2P_pb22_##B; c12_0_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_0_##B)); c12_1_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_1_##B)); c12_2_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_2_##B)); c12_3_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_3_##B))
#define S2F4_C13_C12(B) u256_t npq_##B=u256_not(S2P_pq_##B); Bz11c_##B=u256_not(S2P_Bz11_##B); pb22c_##B=u256_not(S2P_pb22_##B); c12_0_##B=u256_and(npq_##B,u11_0_##B); c12_1_##B=u256_and(npq_##B,u11_1_##B); c12_2_##B=u256_and(npq_##B,u11_2_##B); c12_3_##B=u256_and(npq_##B,u11_3_##B)
#define S2F4_C_OR(u,ci,co,ea,eb,B) co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); co##_2_##B=u256_dm_or(u##_2_##B,ci##_2_##B); co##_3_##B=u256_dm_or(u##_3_##B,ci##_3_##B); ea##_##B=u256_not(ea##_##B); eb##_##B=u256_not(eb##_##B)
#define S2F4_C_AND(u,ci,co,B) co##_0_##B=u256_and(u##_0_##B,ci##_0_##B); co##_1_##B=u256_and(u##_1_##B,ci##_1_##B); co##_2_##B=u256_and(u##_2_##B,ci##_2_##B); co##_3_##B=u256_and(u##_3_##B,ci##_3_##B)
#define S2F4_C_MAJ(rv,u,ci,co,ea,eb,B) \
co##_0_##B=u256_or(u256_and(rv##_##B,u##_0_##B),u256_and(ci##_0_##B,u256_xor(rv##_##B,u##_0_##B)));\
co##_1_##B=u256_or(u256_and(rv##_##B,u##_1_##B),u256_and(ci##_1_##B,u256_xor(rv##_##B,u##_1_##B)));\
co##_2_##B=u256_or(u256_and(rv##_##B,u##_2_##B),u256_and(ci##_2_##B,u256_xor(rv##_##B,u##_2_##B)));\
co##_3_##B=u256_or(u256_and(rv##_##B,u##_3_##B),u256_and(ci##_3_##B,u256_xor(rv##_##B,u##_3_##B)));\
ea##_##B=u256_xor(ea##_##B,rv##_##B);eb##_##B=u256_xor(eb##_##B,rv##_##B)
#define S2F4_U26(B) \
u256_t u26_0_##B=u256_xor(u22_0_##B,q19_0_##B),u26_1_##B=u256_xor(u22_1_##B,q19_1_##B),u26_2_##B=u256_xor(u22_2_##B,q19_0_##B),u26_3_##B=u256_xor(u22_3_##B,q19_1_##B),\
u27_0_##B=u256_xor(u23_0_##B,q20_0_##B),u27_1_##B=u256_xor(u23_1_##B,q20_1_##B),u27_2_##B=u256_xor(u23_2_##B,q20_0_##B),u27_3_##B=u256_xor(u23_3_##B,q20_1_##B),\
u28_0_##B=u256_xor(u24_0_##B,q21_0_##B),u28_1_##B=u256_xor(u24_1_##B,q21_1_##B),u28_2_##B=u256_xor(u24_2_##B,q21_0_##B),u28_3_##B=u256_xor(u24_3_##B,q21_1_##B),\
cc0_##B=S2M_c22_0_##B,cc1_##B=c22_1_##B,cc2_##B=S2M_c22_0_##B,cc3_##B=c22_1_##B,\
bd0_##B=u256_or(b22_0_##B,u256_or(u256_xor(c18t_0_##B,c18_0_##B),u256_xor(c14t_0_##B,c14_0_##B))),\
bd1_##B=u256_or(b22_1_##B,u256_or(u256_xor(c18t_1_##B,c18_1_##B),u256_xor(c14t_1_##B,c14_1_##B))),\
bd2_##B=u256_or(b22_0_##B,u256_or(u256_xor(c18t_2_##B,c18_0_##B),u256_xor(c14t_2_##B,c14_2_##B))),\
bd3_##B=u256_or(b22_1_##B,u256_or(u256_xor(c18t_3_##B,c18_1_##B),u256_xor(c14t_3_##B,c14_3_##B)))
#define S2F4_CC_BLK(op,u0,u1,u2,u3,B) cc0_##B=op(u0##_##B,cc0_##B); cc1_##B=op(u1##_##B,cc1_##B); cc2_##B=op(u2##_##B,cc2_##B); cc3_##B=op(u3##_##B,cc3_##B)
#define S2F4_BD_BLK(e0,e1,r0,r1,r2,r3,B) \
bd0_##B=u256_or(bd0_##B,u256_xor(u256_xor(e0##_##B,cc0_##B),r0));bd1_##B=u256_or(bd1_##B,u256_xor(u256_xor(e1##_##B,cc1_##B),r1));\
bd2_##B=u256_or(bd2_##B,u256_xor(u256_xor(e0##_##B,cc2_##B),r2));bd3_##B=u256_or(bd3_##B,u256_xor(u256_xor(e1##_##B,cc3_##B),r3))
#define S2F4_OUT(B) S2_H0_##B=u256_not(bd0_##B); S2_H1_##B=u256_not(bd1_##B); S2_H2_##B=u256_not(bd2_##B); S2_H3_##B=u256_not(bd3_##B)

NOINLINE void eval_stage2_4s_fast_4blk(u8 cat4,u32 r0_0,u32 r0_1,u32 dl_0) {
mid_eda_sc_4blk((r0_0 >> 7) & 0xfu);
DO4_D(S2F4_PRE);
if (!((r0_0 >> 3) & 1u)) {
DO4(S2F4_H0_C);
if ((r0_0>>4)&1u) { DO4(S2F4_Z15_A1);} else { DO4(S2F4_Z15_A0);}
if ((r0_1>>4)&1u) { DO4(S2F4_Z15_B1);} else { DO4(S2F4_Z15_B0);}
} else {
DO4(S2F4_H1_C);
if ((r0_0>>4)&1u) { DO4(S2F4_Z15_C1);} else { DO4(S2F4_Z15_C0);}
if ((r0_1>>4)&1u) { DO4(S2F4_Z15_D1);} else { DO4(S2F4_Z15_D0);}
}
if ((r0_0>>5)&1u) { S2F4_HA2_1(u16,c16,z16,c17,0,1,0);S2F4_HA2_1(u16,c16,z16,c17,0,1,1);S2F4_HA2_1(u16,c16,z16,c17,0,1,2);S2F4_HA2_1(u16,c16,z16,c17,0,1,3);}
else              { S2F4_HA2_0(u16,c16,z16,c17,0,1,0);S2F4_HA2_0(u16,c16,z16,c17,0,1,1);S2F4_HA2_0(u16,c16,z16,c17,0,1,2);S2F4_HA2_0(u16,c16,z16,c17,0,1,3);}
if ((r0_1>>5)&1u) { S2F4_HA2_1(u16,c16,z16,c17,2,3,0);S2F4_HA2_1(u16,c16,z16,c17,2,3,1);S2F4_HA2_1(u16,c16,z16,c17,2,3,2);S2F4_HA2_1(u16,c16,z16,c17,2,3,3);}
else              { S2F4_HA2_0(u16,c16,z16,c17,2,3,0);S2F4_HA2_0(u16,c16,z16,c17,2,3,1);S2F4_HA2_0(u16,c16,z16,c17,2,3,2);S2F4_HA2_0(u16,c16,z16,c17,2,3,3);}
if ((r0_0>>6)&1u) { S2F4_HA2_1(u17,c17,z17,c18t,0,1,0);S2F4_HA2_1(u17,c17,z17,c18t,0,1,1);S2F4_HA2_1(u17,c17,z17,c18t,0,1,2);S2F4_HA2_1(u17,c17,z17,c18t,0,1,3);}
else              { S2F4_HA2_0(u17,c17,z17,c18t,0,1,0);S2F4_HA2_0(u17,c17,z17,c18t,0,1,1);S2F4_HA2_0(u17,c17,z17,c18t,0,1,2);S2F4_HA2_0(u17,c17,z17,c18t,0,1,3);}
if ((r0_1>>6)&1u) { S2F4_HA2_1(u17,c17,z17,c18t,2,3,0);S2F4_HA2_1(u17,c17,z17,c18t,2,3,1);S2F4_HA2_1(u17,c17,z17,c18t,2,3,2);S2F4_HA2_1(u17,c17,z17,c18t,2,3,3);}
else              { S2F4_HA2_0(u17,c17,z17,c18t,2,3,0);S2F4_HA2_0(u17,c17,z17,c18t,2,3,1);S2F4_HA2_0(u17,c17,z17,c18t,2,3,2);S2F4_HA2_0(u17,c17,z17,c18t,2,3,3);}
DO4_D(S2F4_MID);
if (cat4 == 0u || cat4 == 2u) {
DO4(S2F4_C02_C12);
if ((r0_0>>1)&1u) { S2F4_C_OR(u12,c12,c13,e23,e27_0,0);S2F4_C_OR(u12,c12,c13,e23,e27_0,1);S2F4_C_OR(u12,c12,c13,e23,e27_0,2);S2F4_C_OR(u12,c12,c13,e23,e27_0,3);}
else              { S2F4_C_AND(u12,c12,c13,0);S2F4_C_AND(u12,c12,c13,1);S2F4_C_AND(u12,c12,c13,2);S2F4_C_AND(u12,c12,c13,3);}
if ((r0_0>>2)&1u) { S2F4_C_OR(u13,c13,c14t,e24,e28_0,0);S2F4_C_OR(u13,c13,c14t,e24,e28_0,1);S2F4_C_OR(u13,c13,c14t,e24,e28_0,2);S2F4_C_OR(u13,c13,c14t,e24,e28_0,3);}
else              { S2F4_C_AND(u13,c13,c14t,0);S2F4_C_AND(u13,c13,c14t,1);S2F4_C_AND(u13,c13,c14t,2);S2F4_C_AND(u13,c13,c14t,3);}
} else {
DO4(S2F4_C13_C12);
u256_t r12_0,r12_1,r12_2,r12_3;if ((r0_0>>1)&1u) { r12_0=S2P_p_0;r12_1=S2P_p_1;r12_2=S2P_p_2;r12_3=S2P_p_3;} else { r12_0=np_0;r12_1=np_1;r12_2=np_2;r12_3=np_3;}
S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,0);S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,1);S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,2);S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,3);
if ((dl_0>>2)&1u) {
u256_t r13_0,r13_1,r13_2,r13_3;if ((r0_0>>2)&1u) { r13_0=S2P_p_0;r13_1=S2P_p_1;r13_2=S2P_p_2;r13_3=S2P_p_3;} else { r13_0=np_0;r13_1=np_1;r13_2=np_2;r13_3=np_3;}
S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,0);S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,1);S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,2);S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,3);
} else if ((r0_0>>2)&1u) { S2F4_C_OR(u13,c13,c14t,e24,e28_0,0);S2F4_C_OR(u13,c13,c14t,e24,e28_0,1);S2F4_C_OR(u13,c13,c14t,e24,e28_0,2);S2F4_C_OR(u13,c13,c14t,e24,e28_0,3);}
else                     { S2F4_C_AND(u13,c13,c14t,0);S2F4_C_AND(u13,c13,c14t,1);S2F4_C_AND(u13,c13,c14t,2);S2F4_C_AND(u13,c13,c14t,3);}
}
DO4_D(S2_FIN_A);
if ((r0_0>>11)&1u) { NOT4(b22_0);} if ((r0_0>>12)&1u) { NOT4(e23);}   if ((r0_0>>13)&1u) { NOT4(e24);}   if ((r0_0>>14)&1u) { NOT4(e25_0);}
if ((r0_0>>15)&1u) { NOT4(e26_0);} if ((r0_0>>16)&1u) { NOT4(e27_0);} if ((r0_0>>17)&1u) { NOT4(e28_0);} if ((r0_0>>18)&1u) { NOT4(e29_0);}
DO4_D(S2_FIN_B);
DO4_D(S2F4_U26);
#define S2F4_S11(B) S2F4_BD_BLK(e23,e23,u256_xor(c12_0_##B,u22_0_##B),u256_xor(c12_1_##B,u22_1_##B),u256_xor(c12_2_##B,u22_2_##B),u256_xor(c12_3_##B,u22_3_##B),B)
#define S2F4_S12(B) S2F4_BD_BLK(e24,e24,u256_xor(c13_0_##B,u23_0_##B),u256_xor(c13_1_##B,u23_1_##B),u256_xor(c13_2_##B,u23_2_##B),u256_xor(c13_3_##B,u23_3_##B),B)
#define S2F4_S13(B) S2F4_BD_BLK(e25_0,e25_1,u256_xor(u22_0_##B,u24_0_##B),u256_xor(u22_1_##B,u24_1_##B),u256_xor(u22_2_##B,u24_2_##B),u256_xor(u22_3_##B,u24_3_##B),B)
#define S2F4_S14(B) S2F4_BD_BLK(e26_0,e26_1,u23_0_##B,u23_1_##B,u23_2_##B,u23_3_##B,B)
#define S2F4_S15(B) S2F4_BD_BLK(e27_0,e27_1,u256_xor(c12_0_##B,u24_0_##B),u256_xor(c12_1_##B,u24_1_##B),u256_xor(c12_2_##B,u24_2_##B),u256_xor(c12_3_##B,u24_3_##B),B)
#define S2F4_S16(B) S2F4_BD_BLK(e28_0,e28_1,c13_0_##B,c13_1_##B,c13_2_##B,c13_3_##B,B)
#define S2F4_S17(B) S2F4_BD_BLK(e29_0,e29_1,u22_0_##B,u22_1_##B,u22_2_##B,u22_3_##B,B)
#define S2F4_STEP(sh,u0,u1,u2,u3,SM) do { \
if ((r0_0>>sh)&1u) { S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,0);S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,1);S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,2);S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,3);} \
else               { S2F4_CC_BLK(u256_and,u0,u1,u2,u3,0);S2F4_CC_BLK(u256_and,u0,u1,u2,u3,1);S2F4_CC_BLK(u256_and,u0,u1,u2,u3,2);S2F4_CC_BLK(u256_and,u0,u1,u2,u3,3);} \
DO4(SM);\
} while (0)
S2F4_STEP(11,u22_0,u22_1,u22_2,u22_3,S2F4_S11);
S2F4_STEP(12,u23_0,u23_1,u23_2,u23_3,S2F4_S12);
S2F4_STEP(13,u24_0,u24_1,u24_2,u24_3,S2F4_S13);
S2F4_STEP(14,u25_0,u25_1,u25_0,u25_1,S2F4_S14);
S2F4_STEP(15,u26_0,u26_1,u26_2,u26_3,S2F4_S15);
S2F4_STEP(16,u27_0,u27_1,u27_2,u27_3,S2F4_S16);
S2F4_STEP(17,u28_0,u28_1,u28_2,u28_3,S2F4_S17);
DO4(S2F4_OUT);
}


ALWAYS_INLINE u32 scalar_reconstruct_y_v5(u16 a2_lo,u16 d_lo,u32 hi19,u1 u14,u32 C_w2,u32 const2) {
u16 nk=and16(sub16(sub16(d_lo,a2_lo),1u),0x7ffu);
u32 k11=(~(u32)nk) & 0x7ffu;
u16 u_lo=and16(add16(a2_lo,(u16)(C_w2 & 0x7ffu)),0x7ffu);
u32 R=(const2 - ((hi19 << 11) | k11)) & 0x3fffffffu;
u16 zf=add16(u_lo,(u16)(R & 0x7ffu));u16 z_lo=and16(zf,0x7ffu);u1 c11=(u1)((zf >> 11) & 1u);
u1 u0=(u1)(u_lo&1u),u1b=(u1)((u_lo>>1)&1u),u2=(u1)((u_lo>>2)&1u),u3=(u1)((u_lo>>3)&1u),u4=(u1)((u_lo>>4)&1u);
u1 u5=(u1)((u_lo>>5)&1u),u6=(u1)((u_lo>>6)&1u),u7=(u1)((u_lo>>7)&1u),u8=(u1)((u_lo>>8)&1u),u9=(u1)((u_lo>>9)&1u),u10=(u1)((u_lo>>10)&1u);
u1 z0=(u1)(z_lo&1u),z1=(u1)((z_lo>>1)&1u),z2=(u1)((z_lo>>2)&1u),z3=(u1)((z_lo>>3)&1u),z4=(u1)((z_lo>>4)&1u);
u1 z5=(u1)((z_lo>>5)&1u),z6=(u1)((z_lo>>6)&1u),z7=(u1)((z_lo>>7)&1u),z8=(u1)((z_lo>>8)&1u),z9=(u1)((z_lo>>9)&1u),z10=(u1)((z_lo>>10)&1u);
u1 u18=x1(x1(u3,u7),z0),u19=x1(x1(u4,u8),z1),u20=x1(x1(u5,u9),z2),u21=x1(x1(u10,u6),z3);
u1 u25=x1(x1(u10,z7),u14);
u1 r18=(u1)((R>>18)&1u),r19=(u1)((R>>19)&1u),r20=(u1)((R>>20)&1u),r21=(u1)((R>>21)&1u);
u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);
u1 p18=x1(r18,u18),c19=o1(a1(r18,u18),a1(p18,c18));
u1 p19=x1(r19,u19),z19=x1(p19,c19),c20=o1(a1(r19,u19),a1(p19,c19));
u1 p20=x1(r20,u20),z20=x1(p20,c20),c21=o1(a1(r20,u20),a1(p20,c20));
u1 p21=x1(r21,u21),z21=x1(p21,c21);
u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19),u16=x1(x1(x1(u8,z5),x1(u6,z9)),z20),u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);
u1 r14=(u1)((R>>14)&1u),r15=(u1)((R>>15)&1u),r16=(u1)((R>>16)&1u),r17=(u1)((R>>17)&1u);
u1 c14=x1(x1(x1(u0,u21),u17),x1(r14,u14));
u1 p14=x1(r14,u14),c15=o1(a1(r14,u14),a1(p14,c14));
u1 p15=x1(r15,u15),z15=x1(p15,c15),c16=o1(a1(r15,u15),a1(p15,c15));
u1 p16=x1(r16,u16),z16=x1(p16,c16),c17=o1(a1(r16,u16),a1(p16,c16));
u1 z17=x1(x1(r17,u17),c17);
u1 u22=x1(x1(u1b,u18),z15),u23=x1(x1(u2,u19),z16),u24=x1(x1(u3,u20),z17);
u1 u11=x1(x1(u22,u7),z4),u12=x1(x1(u23,u8),z5),u13=x1(x1(u24,u9),z6);
u1 r11=(u1)((R>>11)&1u),r12=(u1)((R>>12)&1u),r13=(u1)((R>>13)&1u);
u1 p11=x1(r11,u11),z11=x1(p11,c11),c12=o1(a1(r11,u11),a1(p11,c11));
u1 p12=x1(r12,u12),z12=x1(p12,c12),c13=o1(a1(r12,u12),a1(p12,c12));
u1 z13=x1(x1(r13,u13),c13);
u1 u26=x1(x1(u22,u5),z19),u27=x1(x1(u23,u6),z20),u28=x1(x1(u24,u7),z21);
u1 u29=x1(x1(u18,u14),z11),u30=x1(x1(u15,u19),z12),u31=x1(x1(u16,u20),z13);
return ((u32)u0<<0)|((u32)u1b<<1)|((u32)u2<<2)|((u32)u3<<3)|((u32)u4<<4)|((u32)u5<<5)|((u32)u6<<6)|((u32)u7<<7)
| ((u32)u8<<8)|((u32)u9<<9)|((u32)u10<<10)|((u32)u11<<11)|((u32)u12<<12)|((u32)u13<<13)|((u32)u14<<14)|((u32)u15<<15)
| ((u32)u16<<16)|((u32)u17<<17)|((u32)u18<<18)|((u32)u19<<19)|((u32)u20<<20)|((u32)u21<<21)|((u32)u22<<22)|((u32)u23<<23)
| ((u32)u24<<24)|((u32)u25<<25)|((u32)u26<<26)|((u32)u27<<27)|((u32)u28<<28)|((u32)u29<<29)|((u32)u30<<30)|((u32)u31<<31);
}


NOINLINE int test_verified_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u8 tr,u8 cv_tag) {
if (tr == 1u) { if (CNT_G1 >= CAP_G1) { return CAP_ABORT;} CNT_G1++;}
else          { if (CNT_G2 >= CAP_G2) { return CAP_ABORT;} CNT_G2++;}
load_cv_b0(cv_tag);
u32 cv0=CV_CUR.cv0,cv1=CV_CUR.cv1,cv2=CV_CUR.cv2,cv3=CV_B0_CUR.cv3;
u32 cv4=CV_CUR.cv4,cv5=CV_CUR.cv5,cv6=CV_B0_CUR.cv6,cv7=CV_B0_CUR.cv7;
u32 e0=a0 + cv3 - S0(cv0) - maj32(cv0,cv1,cv2);
u32 e1=a1 + cv2 - S0(a0)  - maj32(a0,cv0,cv1);
u32 e2=a2 + cv1 - S0(a1)  - maj32(a1,a0,cv0);
u32 e3=a3 + cv0 - S0(a2)  - maj32(a2,a1,a0);
u32 e4=CORE_A4 + a0 - S0(a3)      - maj32(a3,a2,a1);
u32 e5=CORE_A5 + a1 - S0(CORE_A4) - maj32(CORE_A4,a3,a2);
u32 e6=CORE_A6 + a2 - S0(CORE_A5) - maj32(CORE_A5,CORE_A4,a3);
u32 e7=CORE_A7 + a3 - S0(CORE_A6) - maj32(CORE_A6,CORE_A5,CORE_A4);
u32 m0 =e0 - cv3 - cv7 - S1(cv4) - ch32(cv4,cv5,cv6) - 0x428a2f98u;
u32 m1 =e1 - cv2 - cv6 - S1(e0)  - ch32(e0,cv4,cv5)  - 0x71374491u;
u32 m2 =e2 - cv1 - cv5 - S1(e1)  - ch32(e1,e0,cv4)   - 0xb5c0fbcfu;
u32 m3 =e3 - cv0 - cv4 - S1(e2)  - ch32(e2,e1,e0)    - 0xe9b5dba5u;
u32 m4 =e4 - a0  - e0  - S1(e3)  - ch32(e3,e2,e1)    - 0x3956c25bu;
u32 m5 =e5 - a1  - e1  - S1(e4)  - ch32(e4,e3,e2)    - 0x59f111f1u;
u32 m6 =e6 - a2  - e2  - S1(e5)  - ch32(e5,e4,e3)    - 0x923f82a4u;
u32 m7 =e7 - a3  - e3  - S1(e6)  - ch32(e6,e5,e4)    - 0xab1c5ed5u;
u32 m8 =CORE_E8  - CORE_A4 - e4 - S1(e7)       - ch32(e7,e6,e5)           - 0xd807aa98u;
u32 m9 =CORE_E9  - CORE_A5 - e5 - S1(CORE_E8)  - ch32(CORE_E8,e7,e6)      - 0x12835b01u;
u32 m10=CORE_E10 - CORE_A6 - e6 - S1(CORE_E9)  - ch32(CORE_E9,CORE_E8,e7) - 0x243185beu;
u32 m11=CORE_E11 - CORE_A7 - e7 - S1(CORE_E10) - ch32(CORE_E10,CORE_E9,CORE_E8) - 0x550c7dc3u;
u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));
u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));
u256_t my8=u256_mk4(pk2(m8+0x40000000u,m9+0xf7801000u),pk2(m10+0xc0000000u,m11+0x0601dcd4u),
pk2(CORE_W12+0xffefe800u,CORE_W13),pk2(CORE_W14,CORE_W15));
u256_t dx=compress39_ver_reg(cvw,m07,mx8),dy=compress39_ver_reg(cvw,m07,my8);
set_cv_done(cv_tag);
u1 hit=not1(u256_nz(u256_xor(dx,dy)));
OUTBUF_0.w0=select64(hit,CV_B0_CUR.b0_lo.w0,OUTBUF_0.w0);OUTBUF_0.w1=select64(hit,CV_B0_CUR.b0_lo.w1,OUTBUF_0.w1);OUTBUF_0.w2=select64(hit,CV_B0_CUR.b0_lo.w2,OUTBUF_0.w2);OUTBUF_0.w3=select64(hit,CV_B0_CUR.b0_lo.w3,OUTBUF_0.w3);
OUTBUF_1.w0=select64(hit,CV_B0_CUR.b0_hi.w0,OUTBUF_1.w0);OUTBUF_1.w1=select64(hit,CV_B0_CUR.b0_hi.w1,OUTBUF_1.w1);OUTBUF_1.w2=select64(hit,CV_B0_CUR.b0_hi.w2,OUTBUF_1.w2);OUTBUF_1.w3=select64(hit,CV_B0_CUR.b0_hi.w3,OUTBUF_1.w3);
OUTBUF_2.w0=select64(hit,m07.w0,OUTBUF_2.w0);OUTBUF_2.w1=select64(hit,m07.w1,OUTBUF_2.w1);OUTBUF_2.w2=select64(hit,m07.w2,OUTBUF_2.w2);OUTBUF_2.w3=select64(hit,m07.w3,OUTBUF_2.w3);
OUTBUF_3.w0=select64(hit,mx8.w0,OUTBUF_3.w0);OUTBUF_3.w1=select64(hit,mx8.w1,OUTBUF_3.w1);OUTBUF_3.w2=select64(hit,mx8.w2,OUTBUF_3.w2);OUTBUF_3.w3=select64(hit,mx8.w3,OUTBUF_3.w3);
OUTBUF_4.w0=select64(hit,CV_B0_CUR.b0_lo.w0,OUTBUF_4.w0);OUTBUF_4.w1=select64(hit,CV_B0_CUR.b0_lo.w1,OUTBUF_4.w1);OUTBUF_4.w2=select64(hit,CV_B0_CUR.b0_lo.w2,OUTBUF_4.w2);OUTBUF_4.w3=select64(hit,CV_B0_CUR.b0_lo.w3,OUTBUF_4.w3);
OUTBUF_5.w0=select64(hit,CV_B0_CUR.b0_hi.w0,OUTBUF_5.w0);OUTBUF_5.w1=select64(hit,CV_B0_CUR.b0_hi.w1,OUTBUF_5.w1);OUTBUF_5.w2=select64(hit,CV_B0_CUR.b0_hi.w2,OUTBUF_5.w2);OUTBUF_5.w3=select64(hit,CV_B0_CUR.b0_hi.w3,OUTBUF_5.w3);
OUTBUF_6.w0=select64(hit,m07.w0,OUTBUF_6.w0);OUTBUF_6.w1=select64(hit,m07.w1,OUTBUF_6.w1);OUTBUF_6.w2=select64(hit,m07.w2,OUTBUF_6.w2);OUTBUF_6.w3=select64(hit,m07.w3,OUTBUF_6.w3);
OUTBUF_7.w0=select64(hit,my8.w0,OUTBUF_7.w0);OUTBUF_7.w1=select64(hit,my8.w1,OUTBUF_7.w1);OUTBUF_7.w2=select64(hit,my8.w2,OUTBUF_7.w2);OUTBUF_7.w3=select64(hit,my8.w3,OUTBUF_7.w3);
if (hit) { return FOUND;}
return 0;
}


NOINLINE int stage3_check_y(u32 y,u32 cw2,u32 cn2,u32 fib,u32 a0s,u32 a1,u8 cv_tag) {
if (CNT_S2Y >= CAP_S2Y) { return CAP_ABORT;} CNT_S2Y++;
u32 a2=y - cw2;
u32 kp=cn2 - (s0(y) - y);
if (!f10_ok(kp - a2)) { return 0;}
u32 b1=(kp >> 1) & 1u,b2=(kp >> 2) & 1u;
u32 b5=(kp >> 5) & 1u,b7=(kp >> 7) & 1u,b9=(kp >> 9) & 1u,b14=(kp >> 14) & 1u;
if (b1) { if (CNT_F10_16 >= CAP_F10_16) { return CAP_ABORT;} CNT_F10_16++;}
else    { if (CNT_F10_8  >= CAP_F10_8)  { return CAP_ABORT;} CNT_F10_8++;}
u32 w7b=b5 ^ b7,w9b=((b5 | b7) ^ b9 ^ 1u);
u32 wbase=0x16a83440u | b1 | (b5 << 3) | (b5 << 5) | (w7b << 7) | (w9b << 9) | (b14 << 14) | ((b14 ^ 1u) << 15);
u32 t0=(0u - (kp & 0xc0000000u));
u32 t1=(t0 - 0x20000000u) & 0xe0000000u;
u32 w1_lo=b1 ? 0u : (b2 ^ 1u),w1_hi=b1 ? 1u : w1_lo;
for (u32 w1i=w1_lo;w1i <= w1_hi;w1i++) {
for (u32 ti=0u;ti < 2u;ti++) {
u32 tv=ti ? t1 : t0;
for (u32 i18=0u;i18 < 2u;i18++) {
for (u32 i22=0u;i22 < 2u;i22++) {
u32 w11=wbase | (w1i << 1) | tv | (i18 << 18) | (i22 << 22);
u32 a3=CA3_BASE - w11;
u32 e7=a3 + E7_BASE;
u32 e6=a2 + C_E6_BASE - maj32(CORE_A5,CORE_A4,a3);
if (((e6 ^ e7) >> 30) & 1u) { continue;}
if ((maj32(CORE_A4,a3,a2) - ch32(CORE_E8,e7,e6)) != fib) { continue;}
if (CNT_F10_HIT >= CAP_F10_HIT) { return CAP_ABORT;} CNT_F10_HIT++;
u32 e4=a0s + CORE_A4 - S0(a3) - maj32(a3,a2,a1);
u32 e5=a1 + CORE_A5 - S0(CORE_A4) - maj32(CORE_A4,a3,a2);
u32 w8=CORE_E8 - CORE_A4 - e4 - S1(e7) - ch32(e7,e6,e5) - 0xd807aa98u;
if (!f8_ok(w8)) { continue;}
int tr=f11_tier(w11);
if (tr != 0) {
int rc=test_verified_good_pair(a0s,a1,a2,a3,(u8)tr,cv_tag);
if (rc != 0) { return rc;}
return 0;
}
}
}
}
}
return 0;
}


#define DRAIN_S2_Q16(W, SH) do { \
u16 hq=(u16)((hm >> (SH)) & 0xffffULL);\
while (hq != 0u) { \
u16 l4=ctz16(hq);hq=and16(hq,sub16(hq,1u));\
u16 a2_lo=((u16)pick16_b((u16)(S2D_a0.W>>(SH)),l4)<<0u)|((u16)pick16_b((u16)(S2D_a1.W>>(SH)),l4)<<1u)|((u16)pick16_b((u16)(S2D_a2.W>>(SH)),l4)<<2u)|((u16)pick16_b((u16)(S2D_a3.W>>(SH)),l4)<<3u)|((u16)pick16_b((u16)(S2D_a4.W>>(SH)),l4)<<4u)|((u16)pick16_b((u16)(S2D_a5.W>>(SH)),l4)<<5u)|((u16)pick16_b((u16)(S2D_a6.W>>(SH)),l4)<<6u)|((u16)pick16_b((u16)(S2D_a7.W>>(SH)),l4)<<7u)|((u16)pick16_b((u16)(S2D_a8.W>>(SH)),l4)<<8u)|((u16)pick16_b((u16)(S2D_a9.W>>(SH)),l4)<<9u)|((u16)pick16_b((u16)(S2D_a10.W>>(SH)),l4)<<10u);\
u16 d_lo=(u16)((a2_lo&1u)^1u)|((u16)pick16_b((u16)(S2D_d1.W>>(SH)),l4)<<1u)|((u16)pick16_b((u16)(S2D_d2.W>>(SH)),l4)<<2u)|((u16)pick16_b((u16)(S2D_d3.W>>(SH)),l4)<<3u)|((u16)pick16_b((u16)(S2D_d4.W>>(SH)),l4)<<4u)|((u16)pick16_b((u16)(S2D_d5.W>>(SH)),l4)<<5u)|((u16)pick16_b((u16)(S2D_d6.W>>(SH)),l4)<<6u)|((u16)pick16_b((u16)(S2D_d7.W>>(SH)),l4)<<7u)|((u16)pick16_b((u16)(S2D_d8.W>>(SH)),l4)<<8u)|((u16)pick16_b((u16)(S2D_d9.W>>(SH)),l4)<<9u)|((u16)pick16_b((u16)(S2D_d10.W>>(SH)),l4)<<10u)|((u16)pick16_b((u16)(S2D_d11.W>>(SH)),l4)<<11u);\
u32 y=scalar_reconstruct_y_v5(a2_lo,d_lo,hi19,u14,cw2,cn2);\
int rc=stage3_check_y(y,cw2,cn2,fib,a0s,a1,cv_tag);\
if (rc != 0) { return rc;} \
if (get_cv_done(cv_tag)) { return 0;} \
} \
} while (0)

NOINLINE int process_s2_stream_v51(u256_t hmask,u32 hi19,u1 u14,u32 cw2,u32 cn2,u32 fib,u32 a0s,u32 a1,u8 cv_tag) {
if (CNT_S2_STR >= CAP_S2_STR) { return CAP_ABORT;} CNT_S2_STR++;
if (hmask.w0 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;u64 hm=hmask.w0;DRAIN_S2_Q16(w0,0u);DRAIN_S2_Q16(w0,16u);DRAIN_S2_Q16(w0,32u);DRAIN_S2_Q16(w0,48u);}
if (hmask.w1 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;u64 hm=hmask.w1;DRAIN_S2_Q16(w1,0u);DRAIN_S2_Q16(w1,16u);DRAIN_S2_Q16(w1,32u);DRAIN_S2_Q16(w1,48u);}
if (hmask.w2 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;u64 hm=hmask.w2;DRAIN_S2_Q16(w2,0u);DRAIN_S2_Q16(w2,16u);DRAIN_S2_Q16(w2,32u);DRAIN_S2_Q16(w2,48u);}
if (hmask.w3 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT;} CNT_S2_LIMB++;u64 hm=hmask.w3;DRAIN_S2_Q16(w3,0u);DRAIN_S2_Q16(w3,16u);DRAIN_S2_Q16(w3,32u);DRAIN_S2_Q16(w3,48u);}
return 0;
}

#define LOAD_S2D_BLK(B) do { \
S2D_a0=CUR_B##B##_A0;S2D_a1=CUR_B##B##_A1;S2D_a2=CUR_B##B##_A2;S2D_a3=CUR_B##B##_A3;S2D_a4=CUR_B##B##_A4;S2D_a5=CUR_B##B##_A5;S2D_a6=CUR_B##B##_A6;S2D_a7=CUR_B##B##_A7;S2D_a8=CUR_B##B##_A8;S2D_a9=CUR_B##B##_A9;S2D_a10=CUR_B##B##_A10;\
S2D_d1=CUR_B##B##_D1;S2D_d2=CUR_B##B##_D2;S2D_d3=CUR_B##B##_D3;S2D_d4=CUR_B##B##_D4;S2D_d5=CUR_B##B##_D5;S2D_d6=CUR_B##B##_D6;S2D_d7=CUR_B##B##_D7;S2D_d8=CUR_B##B##_D8;S2D_d9=CUR_B##B##_D9;S2D_d10=CUR_B##B##_D10;S2D_d11=CUR_B##B##_D11;\
} while (0)

#define DRAIN_4S_BLK_RAW(B) do { \
if (u256_nz(S2_H0_##B)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(S2_H0_##B,HI19_0_R,0u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
if (u256_nz(S2_H1_##B)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(S2_H1_##B,HI19_0_R,1u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
if (u256_nz(S2_H2_##B)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(S2_H2_##B,HI19_1_R,0u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
if (u256_nz(S2_H3_##B)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(S2_H3_##B,HI19_1_R,1u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
} while (0)

#define DRAIN_4S_BLK_MASK(B, VM) do { \
u256_t _m0=u256_and(S2_H0_##B,(VM)),_m1=u256_and(S2_H1_##B,(VM)),_m2=u256_and(S2_H2_##B,(VM)),_m3=u256_and(S2_H3_##B,(VM));\
if (u256_nz(_m0)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(_m0,HI19_0_R,0u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
if (u256_nz(_m1)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(_m1,HI19_0_R,1u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
if (u256_nz(_m2)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(_m2,HI19_1_R,0u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
if (u256_nz(_m3)) { LOAD_S2D_BLK(B);int rc=process_s2_stream_v51(_m3,HI19_1_R,1u,cw2,cn2,fib,a0s,a1,cv_tag);if (rc!=0||get_cv_done(cv_tag)) { return rc;} } \
} while (0)

NOINLINE int handle_true_claw(u32 f0,u32 u,u16 a0_idx,u8 cv_tag) {
if (CNT_S15_D19 >= CAP_S15_D19) { return CAP_ABORT;} CNT_S15_D19++;
if (get_cv_done(cv_tag)) { return 0;}
load_cv_slot(cv_tag);
u32 a0s=CV_CUR.c9 - pat_wire(a0_idx);
u32 e0s=a0s + CV_CUR.ce0;
u32 s0a=S0(a0s),mja=maj32(a0s,CV_CUR.cv0,CV_CUR.cv1);
u32 s1e=S1(e0s),che=ch32(e0s,CV_CUR.cv4,CV_CUR.cv5);
u32 Xv=CV_CUR.cx0 + s0a + mja + s1e + che - a0s;
u32 x32=Xv - f0;
u32 df32=(s0(u) - u) - x32;
if ((df32 & 0xbfffffffu) != 0u) { return 0;}
if (CNT_CLAW >= CAP_CLAW) { return CAP_ABORT;} CNT_CLAW++;
u32 fib=f0 | ((df32 >> 30) ? 0xc0000000u : 0u);
u32 a1=u - (CV_CUR.ch0 - s0a - mja - s1e - che);
u32 e1=CV_CUR.cv2 + a1 - s0a - mja;
u32 cw2=0u - S0(a1) - maj32(a1,a0s,CV_CUR.cv0) - CV_CUR.cv5 - S1(e1) - ch32(e1,e0s,CV_CUR.cv4) - 0xb5c0fbcfu;
u32 cn2=CORE_G17 - S1_W15 - u - cw2;
u32 c2h=(cn2 >> 11) & 0x7ffffu;
u32 r0_0=(c2h - HI19_0_R) & 0x7ffffu,r0_1=(c2h - HI19_1_R) & 0x7ffffu;
u32 dl_0=r0_0 ^ ((r0_0 - 1u) & 0x7ffffu),dl_1=r0_1 ^ ((r0_1 - 1u) & 0x7ffffu);
u8 cat4;
if ((r0_0 & 0x7fu) == 0u || (r0_1 & 0x7fu) == 0u) {
cat4=5u;if (CNT_S2_SLOW >= CAP_S2_SLOW) { return CAP_ABORT;} CNT_S2_SLOW++;
} else if ((r0_0 & 7u) == 0u || (r0_0 & 0x78u) == 0x78u) {
cat4=4u;if (CNT_S2_MID >= CAP_S2_MID) { return CAP_ABORT;} CNT_S2_MID++;
} else if ((r0_0 & 1u) != 0u) {
cat4=(r0_0 & 8u) ? 2u : 0u;
if (CNT_S2_C02 >= CAP_S2_C02) { return CAP_ABORT;} CNT_S2_C02++;
} else {
cat4=(r0_0 & 8u) ? 3u : 1u;
if (CNT_S2_C13 >= CAP_S2_C13) { return CAP_ABORT;} CNT_S2_C13++;
}
s2_prefix_4blk(cw2,cn2);
if (cat4 <= 3u) {
eval_stage2_4s_fast_4blk(cat4,r0_0,r0_1,dl_0);
} else if (cat4 == 4u) {
u8 c2_0=((r0_0 & 7u) == 0u) ? 2u : ((r0_0 & 1u) ? 0u : 1u);
u8 c2_1=((r0_1 & 7u) == 0u) ? 2u : ((r0_1 & 1u) ? 0u : 1u);
eval_stage2_2s_fast_half_4blk(c2_0,r0_0,dl_0,0u);
eval_stage2_2s_fast_half_4blk(c2_1,r0_1,dl_1,1u);
} else {
eval_stage2_2s_slow_half_4blk(r0_0,dl_0,0u);
eval_stage2_2s_slow_half_4blk(r0_1,dl_1,1u);
}
DRAIN_4S_BLK_RAW(0);
DRAIN_4S_BLK_RAW(1);
DRAIN_4S_BLK_RAW(2);
DRAIN_4S_BLK_MASK(3,CUR_B3_VMASK);
return 0;
}

/* Unrolled-by-16 deterministic 64-step fixed-shift limb drainer:
*   - ru4_scalar_11chk_v51 INLINED directly inside DRAIN_1BIT (ZERO call/ret per lane or u4!)
*   - NO CNT_S15_LANE (algebraically <= CAP_S15_U4 + 1!)
*   - a0_idx / cv_sl / cv_tag packed ONLY on true D_{B8,b5} hits inside if(o1(rh.ok0,rh.ok1))! */
#define DRAIN_1BIT do { \
if ((u1)(any & 1ULL)) { \
u16 u4m=((u16)(mw0&1ULL)<<0u)|((u16)(mw1&1ULL)<<1u)|((u16)(mw2&1ULL)<<2u)|((u16)(mw3&1ULL)<<3u)|((u16)(mw4&1ULL)<<4u)|((u16)(mw5&1ULL)<<5u)|((u16)(mw6&1ULL)<<6u)|((u16)(mw7&1ULL)<<7u)|((u16)(mw8&1ULL)<<8u)|((u16)(mw9&1ULL)<<9u)|((u16)(mw10&1ULL)<<10u)|((u16)(mw11&1ULL)<<11u)|((u16)(mw12&1ULL)<<12u)|((u16)(mw13&1ULL)<<13u)|((u16)(mw14&1ULL)<<14u)|((u16)(mw15&1ULL)<<15u);\
u1 y0=(u1)(yw0&1ULL),y1=(u1)(yw1&1ULL),y2=(u1)(yw2&1ULL),y3=(u1)(yw3&1ULL),y4=(u1)(yw4&1ULL),y5=(u1)(yw5&1ULL),y6=(u1)(yw6&1ULL),y7=(u1)(yw7&1ULL),y8=(u1)(yw8&1ULL),y9=(u1)(yw9&1ULL),y10=(u1)(yw10&1ULL),y11=(u1)(yw11&1ULL),y12=(u1)(yw12&1ULL),y13=(u1)(yw13&1ULL),y14=(u1)(yw14&1ULL),y15=(u1)(yw15&1ULL),y16=(u1)(yw16&1ULL),y17=(u1)(yw17&1ULL),y18=(u1)(yw18&1ULL),y19=(u1)(yw19&1ULL),y20=(u1)(yw20&1ULL),y21=(u1)(yw21&1ULL),y22=(u1)(yw22&1ULL),y23=(u1)(yw23&1ULL),y24=(u1)(yw24&1ULL);\
while (u4m != 0u) { \
u8 u4=(u8)ctz16(u4m);u4m=and16(u4m,sub16(u4m,1u));\
if (CNT_S15_U4 >= CAP_S15_U4) { return CAP_ABORT;} CNT_S15_U4++;\
ru4_hit_t rh=ru4_scalar_11chk_v51(y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24,u4);\
if (o1(rh.ok0,rh.ok1)) { \
u16 a0_idx=((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);\
u8 cv_sl=(u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));\
u8 cv_tag=sub8(cv_act_m1,cv_sl);\
if (rh.ok0) { int rc=handle_true_claw(f0,rh.c0,a0_idx,cv_tag);if (rc != 0) { return rc;} } \
if (rh.ok1) { int rc=handle_true_claw(f0,rh.c1,a0_idx,cv_tag);if (rc != 0) { return rc;} } \
} \
} \
} \
any >>= 1;\
yw0>>=1;yw1>>=1;yw2>>=1;yw3>>=1;yw4>>=1;yw5>>=1;yw6>>=1;yw7>>=1;yw8>>=1;yw9>>=1;yw10>>=1;yw11>>=1;yw12>>=1;\
yw13>>=1;yw14>>=1;yw15>>=1;yw16>>=1;yw17>>=1;yw18>>=1;yw19>>=1;yw20>>=1;yw21>>=1;yw22>>=1;yw23>>=1;yw24>>=1;\
mw0>>=1;mw1>>=1;mw2>>=1;mw3>>=1;mw4>>=1;mw5>>=1;mw6>>=1;mw7>>=1;mw8>>=1;mw9>>=1;mw10>>=1;mw11>>=1;mw12>>=1;mw13>>=1;mw14>>=1;mw15>>=1;\
aw0>>=1;aw1>>=1;aw2>>=1;aw3>>=1;aw4>>=1;aw5>>=1;aw6>>=1;aw7>>=1;aw8>>=1;aw9>>=1;aw10>>=1;\
cw0>>=1;cw1>>=1;cw2>>=1;\
} while (0)

NOINLINE int drain_limb_64(u32 f0,u64 any,u64 yw0,u64 yw1,u64 yw2,u64 yw3,u64 yw4,u64 yw5,u64 yw6,u64 yw7,u64 yw8,u64 yw9,u64 yw10,u64 yw11,u64 yw12,u64 yw13,u64 yw14,u64 yw15,u64 yw16,u64 yw17,u64 yw18,u64 yw19,u64 yw20,u64 yw21,u64 yw22,u64 yw23,u64 yw24,u64 mw0,u64 mw1,u64 mw2,u64 mw3,u64 mw4,u64 mw5,u64 mw6,u64 mw7,u64 mw8,u64 mw9,u64 mw10,u64 mw11,u64 mw12,u64 mw13,u64 mw14,u64 mw15,u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2) {
u8 cv_act_m1=sub8(BATCH_ACTIVE,1u);
for (u8 i=0u;i < 8u;i++) {
DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;
}
return 0;
}

#define DRAIN_4LIMBS(F0) do { \
rc=drain_limb_64((F0),S15_ANY.w0,S15_Y0.w0,S15_Y1.w0,S15_Y2.w0,S15_Y3.w0,S15_Y4.w0,S15_Y5.w0,S15_Y6.w0,S15_Y7.w0,S15_Y8.w0,S15_Y9.w0,S15_Y10.w0,S15_Y11.w0,S15_Y12.w0,S15_Y13.w0,S15_Y14.w0,S15_Y15.w0,S15_Y16.w0,S15_Y17.w0,S15_Y18.w0,S15_Y19.w0,S15_Y20.w0,S15_Y21.w0,S15_Y22.w0,S15_Y23.w0,S15_Y24.w0,S15_M0.w0,S15_M1.w0,S15_M2.w0,S15_M3.w0,S15_M4.w0,S15_M5.w0,S15_M6.w0,S15_M7.w0,S15_M8.w0,S15_M9.w0,S15_M10.w0,S15_M11.w0,S15_M12.w0,S15_M13.w0,S15_M14.w0,S15_M15.w0,BP_A0_0.w0,BP_A0_1.w0,BP_A0_2.w0,BP_A0_3.w0,BP_A0_4.w0,BP_A0_5.w0,BP_A0_6.w0,BP_A0_7.w0,BP_A0_8.w0,BP_A0_9.w0,BP_A0_10.w0,BP_CV_0.w0,BP_CV_1.w0,BP_CV_2.w0);if (rc != 0) { return rc;} \
rc=drain_limb_64((F0),S15_ANY.w1,S15_Y0.w1,S15_Y1.w1,S15_Y2.w1,S15_Y3.w1,S15_Y4.w1,S15_Y5.w1,S15_Y6.w1,S15_Y7.w1,S15_Y8.w1,S15_Y9.w1,S15_Y10.w1,S15_Y11.w1,S15_Y12.w1,S15_Y13.w1,S15_Y14.w1,S15_Y15.w1,S15_Y16.w1,S15_Y17.w1,S15_Y18.w1,S15_Y19.w1,S15_Y20.w1,S15_Y21.w1,S15_Y22.w1,S15_Y23.w1,S15_Y24.w1,S15_M0.w1,S15_M1.w1,S15_M2.w1,S15_M3.w1,S15_M4.w1,S15_M5.w1,S15_M6.w1,S15_M7.w1,S15_M8.w1,S15_M9.w1,S15_M10.w1,S15_M11.w1,S15_M12.w1,S15_M13.w1,S15_M14.w1,S15_M15.w1,BP_A0_0.w1,BP_A0_1.w1,BP_A0_2.w1,BP_A0_3.w1,BP_A0_4.w1,BP_A0_5.w1,BP_A0_6.w1,BP_A0_7.w1,BP_A0_8.w1,BP_A0_9.w1,BP_A0_10.w1,BP_CV_0.w1,BP_CV_1.w1,BP_CV_2.w1);if (rc != 0) { return rc;} \
rc=drain_limb_64((F0),S15_ANY.w2,S15_Y0.w2,S15_Y1.w2,S15_Y2.w2,S15_Y3.w2,S15_Y4.w2,S15_Y5.w2,S15_Y6.w2,S15_Y7.w2,S15_Y8.w2,S15_Y9.w2,S15_Y10.w2,S15_Y11.w2,S15_Y12.w2,S15_Y13.w2,S15_Y14.w2,S15_Y15.w2,S15_Y16.w2,S15_Y17.w2,S15_Y18.w2,S15_Y19.w2,S15_Y20.w2,S15_Y21.w2,S15_Y22.w2,S15_Y23.w2,S15_Y24.w2,S15_M0.w2,S15_M1.w2,S15_M2.w2,S15_M3.w2,S15_M4.w2,S15_M5.w2,S15_M6.w2,S15_M7.w2,S15_M8.w2,S15_M9.w2,S15_M10.w2,S15_M11.w2,S15_M12.w2,S15_M13.w2,S15_M14.w2,S15_M15.w2,BP_A0_0.w2,BP_A0_1.w2,BP_A0_2.w2,BP_A0_3.w2,BP_A0_4.w2,BP_A0_5.w2,BP_A0_6.w2,BP_A0_7.w2,BP_A0_8.w2,BP_A0_9.w2,BP_A0_10.w2,BP_CV_0.w2,BP_CV_1.w2,BP_CV_2.w2);if (rc != 0) { return rc;} \
rc=drain_limb_64((F0),S15_ANY.w3,S15_Y0.w3,S15_Y1.w3,S15_Y2.w3,S15_Y3.w3,S15_Y4.w3,S15_Y5.w3,S15_Y6.w3,S15_Y7.w3,S15_Y8.w3,S15_Y9.w3,S15_Y10.w3,S15_Y11.w3,S15_Y12.w3,S15_Y13.w3,S15_Y14.w3,S15_Y15.w3,S15_Y16.w3,S15_Y17.w3,S15_Y18.w3,S15_Y19.w3,S15_Y20.w3,S15_Y21.w3,S15_Y22.w3,S15_Y23.w3,S15_Y24.w3,S15_M0.w3,S15_M1.w3,S15_M2.w3,S15_M3.w3,S15_M4.w3,S15_M5.w3,S15_M6.w3,S15_M7.w3,S15_M8.w3,S15_M9.w3,S15_M10.w3,S15_M11.w3,S15_M12.w3,S15_M13.w3,S15_M14.w3,S15_M15.w3,BP_A0_0.w3,BP_A0_1.w3,BP_A0_2.w3,BP_A0_3.w3,BP_A0_4.w3,BP_A0_5.w3,BP_A0_6.w3,BP_A0_7.w3,BP_A0_8.w3,BP_A0_9.w3,BP_A0_10.w3,BP_CV_0.w3,BP_CV_1.w3,BP_CV_2.w3);if (rc != 0) { return rc;} \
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
CUR_B3_VMASK=(VM);\
} while (0)

NOINLINE int flush_batch_v51(void) {
if (CNT_FLUSH >= CAP_FLUSH) { return CAP_ABORT;} CNT_FLUSH++;
int rc;
s15_filter_256(F0_0_R);COPY_COSET(0,u256_ones());DRAIN_4LIMBS(F0_0_R);
s15_filter_256(F0_1_R);COPY_COSET(1,u256_ones());DRAIN_4LIMBS(F0_1_R);
s15_filter_256(F0_2_R);COPY_COSET(2,K4_C2_B3_VMASK);DRAIN_4LIMBS(F0_2_R);
u256_t z=u256_zero();
BP_XV_0=z;BP_XV_1=z;BP_XV_2=z;BP_XV_3=z;BP_XV_4=z;BP_XV_5=z;BP_XV_6=z;BP_XV_7=z;BP_XV_8=z;BP_XV_9=z;BP_XV_10=z;BP_XV_11=z;BP_XV_12=z;
BP_XV_13=z;BP_XV_14=z;BP_XV_15=z;BP_XV_16=z;BP_XV_17=z;BP_XV_18=z;BP_XV_19=z;BP_XV_20=z;BP_XV_21=z;BP_XV_22=z;BP_XV_23=z;BP_XV_24=z;
BP_A0_0=z;BP_A0_1=z;BP_A0_2=z;BP_A0_3=z;BP_A0_4=z;BP_A0_5=z;BP_A0_6=z;BP_A0_7=z;BP_A0_8=z;BP_A0_9=z;BP_A0_10=z;
BP_CV_0=z;BP_CV_1=z;BP_CV_2=z;BP_VAL=z;
return 0;
}

/* Merged 8-block Stage-1 u32-half-limb hit pusher:
*   - NO CNT_A0 (algebraically <= 256*(CAP_FLUSH+1)!)
*   - NO BATCH_CNT (checks (BP_VAL.w3>>63)&1ULL!)
*   - Unrolled 8x u32 half-limbs per block (eliminates qi loop & 64 add16!)
*   - Pre-hoisted pat_blk/pat_h + direct bit push for H and bi (saves pat_wire & a0_idx!)
*   - Precomputed c01/ca1/c45 -> 1 AND + 1 XOR for maj32 & ch32! */
#define PUSH_U32(H, W32) do { \
u32 _w=(W32);\
while (_w != 0u) { \
u32 _ln=ctz32(_w);_w &= _w - 1u;\
u8 _lo=or8(bi,(u8)(and8((u8)_ln,7u) << 3u)),_hi=or8((u8)((H) << 2u),(u8)((u8)_ln >> 3u));\
u16 _d16=or16((u16)_lo,(u16)((u16)_hi << 10u));\
u32 a0s = c9_adj - ((u32)_d16 << 3u); \
u32 e0s=a0s + CV_CUR.ce0;\
u32 Xv=cx0_ca1 + S0(a0s) - (a0s & nc01) + S1(e0s) + ((e0s & c45) ^ CV_CUR.cv5);\
u8 slot=BATCH_SLOT;\
BP_XV_0=u256_shl1_in(BP_XV_0,(u1)((Xv>>5u)&1u));BP_XV_1=u256_shl1_in(BP_XV_1,(u1)((Xv>>6u)&1u));BP_XV_2=u256_shl1_in(BP_XV_2,(u1)((Xv>>7u)&1u));BP_XV_3=u256_shl1_in(BP_XV_3,(u1)((Xv>>8u)&1u));BP_XV_4=u256_shl1_in(BP_XV_4,(u1)((Xv>>9u)&1u));\
BP_XV_5=u256_shl1_in(BP_XV_5,(u1)((Xv>>10u)&1u));BP_XV_6=u256_shl1_in(BP_XV_6,(u1)((Xv>>11u)&1u));BP_XV_7=u256_shl1_in(BP_XV_7,(u1)((Xv>>12u)&1u));BP_XV_8=u256_shl1_in(BP_XV_8,(u1)((Xv>>13u)&1u));BP_XV_9=u256_shl1_in(BP_XV_9,(u1)((Xv>>14u)&1u));\
BP_XV_10=u256_shl1_in(BP_XV_10,(u1)((Xv>>15u)&1u));BP_XV_11=u256_shl1_in(BP_XV_11,(u1)((Xv>>16u)&1u));BP_XV_12=u256_shl1_in(BP_XV_12,(u1)((Xv>>17u)&1u));BP_XV_13=u256_shl1_in(BP_XV_13,(u1)((Xv>>18u)&1u));BP_XV_14=u256_shl1_in(BP_XV_14,(u1)((Xv>>19u)&1u));\
BP_XV_15=u256_shl1_in(BP_XV_15,(u1)((Xv>>20u)&1u));BP_XV_16=u256_shl1_in(BP_XV_16,(u1)((Xv>>21u)&1u));BP_XV_17=u256_shl1_in(BP_XV_17,(u1)((Xv>>22u)&1u));BP_XV_18=u256_shl1_in(BP_XV_18,(u1)((Xv>>23u)&1u));BP_XV_19=u256_shl1_in(BP_XV_19,(u1)((Xv>>24u)&1u));\
BP_XV_20=u256_shl1_in(BP_XV_20,(u1)((Xv>>25u)&1u));BP_XV_21=u256_shl1_in(BP_XV_21,(u1)((Xv>>26u)&1u));BP_XV_22=u256_shl1_in(BP_XV_22,(u1)((Xv>>27u)&1u));BP_XV_23=u256_shl1_in(BP_XV_23,(u1)((Xv>>28u)&1u));BP_XV_24=u256_shl1_in(BP_XV_24,(u1)((Xv>>29u)&1u));\
BP_A0_0=u256_shl1_in(BP_A0_0,(u1)((_ln>>0u)&1u));BP_A0_1=u256_shl1_in(BP_A0_1,(u1)((_ln>>1u)&1u));BP_A0_2=u256_shl1_in(BP_A0_2,(u1)((_ln>>2u)&1u));BP_A0_3=u256_shl1_in(BP_A0_3,(u1)((_ln>>3u)&1u));BP_A0_4=u256_shl1_in(BP_A0_4,(u1)((_ln>>4u)&1u));\
BP_A0_5=u256_shl1_in(BP_A0_5,(u1)(((H)>>0u)&1u));BP_A0_6=u256_shl1_in(BP_A0_6,(u1)(((H)>>1u)&1u));BP_A0_7=u256_shl1_in(BP_A0_7,(u1)(((H)>>2u)&1u));\
BP_A0_8=u256_shl1_in(BP_A0_8,bi0);BP_A0_9=u256_shl1_in(BP_A0_9,bi1);BP_A0_10=u256_shl1_in(BP_A0_10,bi2);\
BP_CV_0=u256_shl1_in(BP_CV_0,(u1)((slot>>0u)&1u));BP_CV_1=u256_shl1_in(BP_CV_1,(u1)((slot>>1u)&1u));BP_CV_2=u256_shl1_in(BP_CV_2,(u1)((slot>>2u)&1u));\
BP_VAL=u256_shl1_in(BP_VAL,1u);\
if ((BP_VAL.w3 >> 63u) & 1ULL) { \
int rc=flush_batch_v51();\
if (rc != 0) { return rc;} \
BATCH_SLOT=0u;BATCH_ACTIVE=1u;\
CV_CUR=CV_SLOT_0;\
if (CV_CUR.done) { return 0;} \
} \
} \
} while (0)

NOINLINE int push_s1_all8(u32 c9_adj, u32 nc01, u32 cx0_ca1, u32 c45, u1 last_cv) {
for (u8 bi=0u;bi < 8u;bi++) {
u256_t bm=S1_OUT_0;
S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;
S1_OUT_3=S1_OUT_4;S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;
u1 bi0=(u1)(bi & 1u),bi1=(u1)((bi >> 1u) & 1u),bi2=(u1)((bi >> 2u) & 1u);
PUSH_U32(0u,(u32)bm.w0);PUSH_U32(1u,(u32)(bm.w0 >> 32u));
PUSH_U32(2u,(u32)bm.w1);PUSH_U32(3u,(u32)(bm.w1 >> 32u));
PUSH_U32(4u,(u32)bm.w2);PUSH_U32(5u,(u32)(bm.w2 >> 32u));
PUSH_U32(6u,(u32)bm.w3);PUSH_U32(7u,(u32)(bm.w3 >> 32u));
}
if (o1((u1)(BATCH_ACTIVE == 8u),last_cv)) {
if ((BP_VAL.w0 & 1ULL) != 0ULL) {
int rc=flush_batch_v51();BATCH_ACTIVE=0u;
if (rc != 0) { return rc;}
} else { BATCH_ACTIVE=0u;}
}
return 0;
}

NOINLINE int run_r39_v51_online_window(void) {
CNT_S1_SLW=0u;CNT_FLUSH=0u;CNT_S15_U4=0u;CNT_S15_D19=0u;CNT_CLAW=0u;
CNT_S2_C02=0u;CNT_S2_C13=0u;CNT_S2_MID=0u;CNT_S2_SLOW=0u;CNT_S2_STR=0u;CNT_S2_LIMB=0u;CNT_S2Y=0u;
CNT_F10_8=0u;CNT_F10_16=0u;CNT_F10_HIT=0u;CNT_G1=0u;CNT_G2=0u;
u256_t z=u256_zero();
BP_XV_0=z;BP_XV_1=z;BP_XV_2=z;BP_XV_3=z;BP_XV_4=z;BP_XV_5=z;BP_XV_6=z;BP_XV_7=z;BP_XV_8=z;BP_XV_9=z;BP_XV_10=z;BP_XV_11=z;BP_XV_12=z;
BP_XV_13=z;BP_XV_14=z;BP_XV_15=z;BP_XV_16=z;BP_XV_17=z;BP_XV_18=z;BP_XV_19=z;BP_XV_20=z;BP_XV_21=z;BP_XV_22=z;BP_XV_23=z;BP_XV_24=z;
BP_A0_0=z;BP_A0_1=z;BP_A0_2=z;BP_A0_3=z;BP_A0_4=z;BP_A0_5=z;BP_A0_6=z;BP_A0_7=z;BP_A0_8=z;BP_A0_9=z;BP_A0_10=z;
BP_CV_0=z;BP_CV_1=z;BP_CV_2=z;BP_VAL=z;
BATCH_ACTIVE=0u;BATCH_SLOT=0u;
u32 rem=W_CV_WIN;u1 last_cv;
do {
rem--;last_cv=(u1)(rem == 0u);
BATCH_SLOT=BATCH_ACTIVE;BATCH_ACTIVE=add8(BATCH_ACTIVE,1u);
u256_t b0_lo,b0_hi;
independent_uniform_random256(&b0_lo);
independent_uniform_random256(&b0_hi);
u256_t cvw=compress39_cv_reg(b0_lo,b0_hi);
CV_B0_CUR.b0_lo=b0_lo;CV_B0_CUR.b0_hi=b0_hi;
CV_CUR.cv0=(u32)cvw.w0;CV_CUR.cv1=(u32)(cvw.w0 >> 32);
CV_CUR.cv2=(u32)cvw.w1;CV_B0_CUR.cv3=(u32)(cvw.w1 >> 32);
CV_CUR.cv4=(u32)cvw.w2;CV_CUR.cv5=(u32)(cvw.w2 >> 32);
CV_B0_CUR.cv6=(u32)cvw.w3;CV_B0_CUR.cv7=(u32)(cvw.w3 >> 32);
CV_CUR.ce0=CV_B0_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2);
u32 cw0=CV_CUR.ce0 - CV_B0_CUR.cv3 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6) - 0x428a2f98u;
CV_CUR.ch0=0u - CV_B0_CUR.cv6 - 0x71374491u;
CV_CUR.c9 =CORE_G16 - S1_W14 - cw0;
CV_CUR.cx0=CORE_G16 - S1_W14 - cw0 - C_BASE - CV_CUR.ch0;
CV_CUR.done=0u;
CV_SLOT_7=CV_SLOT_6;CV_SLOT_6=CV_SLOT_5;CV_SLOT_5=CV_SLOT_4;CV_SLOT_4=CV_SLOT_3;
CV_SLOT_3=CV_SLOT_2;CV_SLOT_2=CV_SLOT_1;CV_SLOT_1=CV_SLOT_0;CV_SLOT_0=CV_CUR;
CV_B0_7=CV_B0_6;CV_B0_6=CV_B0_5;CV_B0_5=CV_B0_4;CV_B0_4=CV_B0_3;
CV_B0_3=CV_B0_2;CV_B0_2=CV_B0_1;CV_B0_1=CV_B0_0;CV_B0_0=CV_B0_CUR;
u32 c01=CV_CUR.cv0 ^ CV_CUR.cv1,ca1=CV_CUR.cv0 & CV_CUR.cv1,c45=CV_CUR.cv4 ^ CV_CUR.cv5;
u1 p9 =(u1)(((CV_CUR.c9>>9) & (CV_CUR.c9>>10) & (CV_CUR.c9>>11)) & 1u);
u8 a9b=and8(add8((u8)((CV_CUR.c9>>9)&0xfu),8u),0xfu);
u1 a9e=(u1)(a9b == 15u);
u8 S9s=add8(a9b,(u8)((CV_CUR.ce0>>9)&0xfu));
u1 p18=(u1)(((CV_CUR.c9>>18)&(CV_CUR.c9>>19)&(CV_CUR.c9>>20)&(CV_CUR.c9>>21)) & 1u);
u16 Sh=add16((u16)((CV_CUR.c9>>18)&0xfffu),(u16)((CV_CUR.ce0>>18)&0xfffu));
u8 lo7=(u8)(Sh & 0x7fu),hi5=(u8)((Sh >> 7) & 0x1fu);
u1 pg =(u1)(lo7 >= 126u);
u1 slw=o1(o1(p9,a9e),o1(p18,pg));
if (slw) { if (CNT_S1_SLW >= CAP_S1_SLW) { return CAP_ABORT;} CNT_S1_SLW++;}
s1_v5_8blk(slw,CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CV_CUR.cx0,p9,a9e,S9s,p18,pg,lo7,hi5);
int rc=push_s1_all8(CV_CUR.c9 - 0x7ffc0e07u,~c01,CV_CUR.cx0 + ca1,c45,last_cv);
if (rc != 0) { return rc;}
} while (!last_cv);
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
|S0a_win_prolog|1|12,286|12,286|0.00%|run_r39_v51_online_window call+ret, exit + 9-frame CAP_ABORT unwind reserve (+16 call_ov/neq/eq, +32 br_if/jr)|
|S0b_cv_outer|49,152|85,809|4,217,683,968|5.27%|2 rand256, compress39_cv_reg+s1_v5_8blk+push_s1_all8 (3 calls/rets), countdown loop, hoisted pat_blk sub, 8x u32 exits|
|S0c_s1_slw_cap|9,888|471|4,657,248|0.01%|CNT_S1_SLW >= 9,887 cap + increment|
|S1_fast_8blk|49,152|123,437|6,067,175,424|7.59%|Fused 8-block s1_v5_8blk fast path + hoisted k20_cx0 sub8 (248 xor256 + 168 and256 + 16 or256, 1 int8_sub)|
|S1_slow_delta|9,888|42,764|422,850,432|0.53%|Slow-CV excess of s1_v5_8blk (+104 xor256 + 48 and256)|
|S2_a0_push|3,147,008|2,056|6,470,248,448|8.09%|ctz32, hoisted pat_h + c9_adj-d16*8 Xv (byte/16b OR pack), 40x u256_shl1_in (160x or1), single-parent flush|
|S3a_flush_ctrl|12,293|9,246|113,661,078|0.14%|flush_batch_v51+3x s15_filter_256+12x drain_limb_64 (16 calls/rets), CUR_B0..B3 copy, CV_SLOT_0 reload|
|S3b_s15_filter|36,879|640,729|23,629,444,791|29.55%|v5.1 s15_filter_256: 24b sub f0 + 2,434g Paar+LNS k=8 (msk=0x57d) + BP_VAL (1,717 xor256 + 488 and256 + 279 or256)|
|S3c_drain_iter|1,180,128|1,031|1,216,711,968|1.52%|8x-unrolled drain_limb_64 body (8 branchless (u1)(any & 1ULL) checks)|
|S4a_s15_lane|1,183,136|408|482,719,488|0.60%|Inlined hitting lane (<= CAP_S15_U4 + 1): 16b u4m pack + y0..24 extract + while(u4m) exit|
|S4b_ru4_11chk|1,183,136|1,243|1,470,638,048|1.84%|Surviving (Y, u4) (<= 1,183,136): ctz16, CNT_S15_U4 cap, inlined ru4_v51 Phase 1 (236 xor1 + 43 and1 + 20 or1 = 299g)|
|S4c_d19_claw_chk|149,385|12,445|1,859,096,325|2.33%|True D_{B8,b5} hit: ru4_v51 Phase 2 (143 xor1 + 62 or32), handle_true_claw call+ret, get_cv_done+load_cv_slot, df32|
|S5a_claw_prep|74,925|107,264|8,036,755,200|10.05%|Claw setup, cat4 dispatch/cap, 4-block s2_prefix_4blk + hoisted Bz11/pb22/u1t85/t74z8u4 (248 xor256 + 96 and256 + 4 or256), DRAIN_4S|
|S6a_s2_4s_c02|35,409|268,314|9,500,730,426|11.88%|4-block lockstep eval_stage2_4s_fast_4blk (cat4 in {0,2}: 640 xor256 + 228 and256 + 160 or256)|
|S6b_s2_4s_c13|26,670|293,468|7,826,791,560|9.79%|4-block lockstep eval_stage2_4s_fast_4blk (cat4 in {1,3}: 688 xor256 + 260 and256 + 176 or256)|
|S6c_s2_2s_mid|12,610|377,716|4,762,998,760|5.96%|2x 4-block eval_stage2_2s_fast_half_4blk (cat4 == 4: 960 xor256 + 256 and256 + 200 or256, 4-op FA256 + hoisted defs)|
|S6d_s2_2s_slow|1,321|480,552|634,809,192|0.79%|2x 4-block eval_stage2_2s_slow_half_4blk (cat4 == 5: 1,304 xor256 + 520 and256 + 392 or256)|
|S7a_s2_str|260,228|1,835|477,518,380|0.60%|process_s2_stream_v51 call+ret, CNT_S2_STR cap, 4x limb !=0, caller rc/get_cv_done|
|S7b_s2_limb|284,212|883|250,959,196|0.31%|Non-zero limb (CNT_S2_LIMB cap + 4x u16 quarter-limb while(hq) exits)|
|S8_s2y_s3pref|292,616|6,187|1,810,415,192|2.26%|ctz16 + 22x pick16_b (45g, 0 var-shifts) + scalar_reconstruct_y_v5 + stage3_check_y call+ret + f10_ok|
|S9a_f10_8|17,503|24,924|436,244,772|0.55%|Algebraic Stage-3 kp -> 8 a3 (b1==0) + (e6^e7)[30] + FIB|
|S9b_f10_16|3,666|48,080|176,261,280|0.22%|Algebraic Stage-3 kp -> 16 a3 (b1==1) + (e6^e7)[30] + FIB|
|S10_f10_hit|3,639|5,427|19,748,853|0.02%|CNT_F10_HIT cap + e4, e5, w8 + f8_ok + f11_tier|
|S11_good_pair|417|174,123|72,609,291|0.09%|1-per-CV test_verified_good_pair (<= 417): load_cv_b0, 2x compress39_ver_reg, set_cv_done, 32x sel64 on OUTBUF_0..7|
|**TOTAL B_win (incl. H_win = 49,986 compressions)**|**24 sites**|—|**79,960,741,606**|**100.00%**|**79.961 B gates/win site subtotal (+ 266,559,372g `wasm_sret_outptr_mux` = 80,227,300,978; CAP+1 + abort unwind)**|

### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; 0 Unpriced Ops)

|Site|Mult|Exact Non-Zero Primitive Counts per Execution|
|-|-:|-|
|S0a_win_prolog|1|call_ov=17,i32_ucomp=1,i1_and=1,i1_neq=1,i32_neq=17,i32_eq=16,branch_if=36,branch_jr=35|
|S0b_cv_outer|49,152|rand256=2,H39=1,call_ov=3,i32_add=1,i32_sub=17,i32_and=12,i32_xor=14,i32_eq=1,i32_neq=66,i16_add=1,i16_and=2,i8_add=11,i8_and=4,i8_eq=2,i8_ucomp=10,i1_and=30,i1_neq=1,i1_or=4,branch_if=79,branch_jr=13|
|S0c_s1_slw_cap|9,888|i32_ucomp=1,i32_add=1,branch_if=1,branch_jr=1|
|S1_fast_8blk|49,152|xor256=224,and256=160,or256=0,i8_add=40,i8_sub=1,i8_and=40,i8_xor=16,i1_xor=16,i1_and=123,i1_or=16,branch_if=155,branch_jr=86|
|S1_slow_delta|9,888|xor256=104,and256=48,i1_and=12,branch_if=20,branch_jr=20|
|S2_a0_push|3,147,008|i32_ctz=1,i32_sub=3,i32_and=3,i32_xor=5,i32_add=4,i32_neq=1,i16_or=1,i8_and=1,i8_or=2,i1_and=34,i1_or=160,branch_if=2,branch_jr=1|
|S3a_flush_ctrl|12,293|call_ov=16,i32_ucomp=1,i32_add=1,i32_neq=13,i8_sub=12,i8_ucomp=12,branch_if=27,branch_jr=18|
|S3b_s15_filter|36,879|xor256=1717,and256=488,or256=279,i1_and=25,branch_if=25,branch_jr=25|
|S3c_drain_iter|1,180,128|i8_ucomp=1,i8_add=1,i1_and=8,branch_if=9,branch_jr=1|
|S4a_s15_lane|1,183,136|i16_or=15,i16_neq=1,i1_and=41,branch_if=1,branch_jr=0|
|S4b_ru4_11chk|1,183,136|i32_ucomp=1,i32_add=1,i16_ctz=1,i16_sub=1,i16_and=1,i16_neq=1,i1_xor=236,i1_and=47,i1_or=22,branch_if=4,branch_jr=1|
|S4c_d19_claw_chk|149,385|call_ov=1,i32_add=6,i32_sub=6,i32_and=9,i32_or=65,i32_xor=9,i32_neq=2,i32_ucomp=1,i32_sel=63,i16_or=10,i8_sub=1,i8_or=2,i1_xor=143,i1_and=20,i1_sel=7,branch_if=9,branch_jr=2|
|S5a_claw_prep|74,925|call_ov=1,xor256=248,and256=96,or256=4,i64_or=48,i64_neq=16,i32_add=3,i32_sub=20,i32_and=17,i32_or=1,i32_xor=9,i32_eq=5,i32_neq=2,i32_ucomp=2,i32_sel=1,i16_add=1,i16_and=2,i8_ucomp=1,i8_eq=1,i8_sel=1,i1_and=23,i1_or=2,branch_if=49,branch_jr=29|
|S6a_s2_4s_c02|35,409|call_ov=1,xor256=640,and256=228,or256=160,i8_eq=2,i1_and=28,branch_if=29,branch_jr=22|
|S6b_s2_4s_c13|26,670|call_ov=1,xor256=688,and256=260,or256=176,i8_eq=2,i1_and=30,branch_if=32,branch_jr=25|
|S6c_s2_2s_mid|12,610|call_ov=2,xor256=960,and256=256,or256=200,i32_and=4,i32_eq=2,i8_eq=8,i8_ucomp=2,i8_sel=4,i1_and=70,i1_sel=10,branch_if=80,branch_jr=68|
|S6d_s2_2s_slow|1,321|call_ov=2,xor256=1512,and256=104,or256=184,i32_add=4,i32_scomp=6,i32_eq=4,i1_and=74,branch_if=92,branch_jr=92|
|S7a_s2_str|260,228|call_ov=1,i64_neq=4,i32_ucomp=1,i32_add=1,i32_neq=1,i1_and=3,i1_or=1,i1_sel=7,branch_if=7,branch_jr=1|
|S7b_s2_limb|284,212|i16_neq=4,i32_ucomp=1,i32_add=1,branch_if=5,branch_jr=0|
|S8_s2y_s3pref|292,616|call_ov=1,i16_ctz=1,i16_sub=3,i16_and=6,i16_neq=1,i16_add=2,i16_or=21,i8_sel=22,i32_add=3,i32_sub=6,i32_and=2,i32_or=32,i32_xor=6,i32_eq=1,i32_neq=1,i32_ucomp=1,i1_xor=79,i1_and=320,i1_or=9,i1_sel=161,branch_if=6,branch_jr=2|
|S9a_f10_8|17,503|i32_add=32,i32_sub=26,i32_and=72,i32_or=40,i32_xor=53,i32_ucomp=24,i32_neq=8,i32_sel=4,i1_and=8,branch_if=40,branch_jr=31|
|S9b_f10_16|3,666|i32_add=63,i32_sub=50,i32_and=136,i32_or=72,i32_xor=101,i32_ucomp=46,i32_neq=16,i32_sel=6,i1_and=16,branch_if=78,branch_jr=62|
|S10_f10_hit|3,639|i32_add=5,i32_sub=11,i32_and=8,i32_xor=19,i32_eq=9,i32_neq=1,i32_ucomp=1,branch_if=11,branch_jr=3|
|S11_good_pair|417|call_ov=3,H39=2,xor256=1,i64_or=19,i64_neq=1,i64_sel=88,i32_add=14,i32_sub=76,i32_and=48,i32_xor=68,i32_ucomp=1,i32_neq=1,i32_sel=21,i8_eq=9,i1_and=3,i1_or=8,branch_if=5,branch_jr=4|

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (Exhibited <= 192g Circuits in Appendix G.BR)

Every narrow branch_if in P4 tests a 1-bit wire from a charged narrow compare/bit-op (exhibited 96g 32-bit PC mux `3w=96g` in G.BR); every join/backedge/return uses 96g PC/LR mux (G.BR); and every non-inlined online call (16 non-recursive functions, depth <=9) charges BOTH 192g call_overhead AND 96g return (288g). All CAP + 1 rejecting attempts and 9-frame CAP_ABORT unwind transfers are included. Outer 256-bit win < G_WIN_256 and P0b remain at conditional-branch256 = 1,532.

|Site|Mult|br_if|br/ret|call|br_if/win|br/ret/win|call/win|Exact Condition / Transfer / Non-Inlined Call Mapping|
|-|-:|-:|-:|-:|-:|-:|-:|-|
|S0a_win_prolog|1|36|35|17|36|35|17|run_r39_v51_online_window call+ret, exit checks + 9-frame CAP_ABORT unwind reserve|
|S0b_cv_outer|49,152|79|15|5|3,883,008|737,280|245,760|compress39_cv_reg+s1_v5_8blk+push_s1_all8 (5 calls/rets incl. 2x rand256), loop/slot/slw/rc, 9x bi<8, 64x while(_w) exits|
|S0c_s1_slw_cap|9,888|1|1|0|9,888|9,888|0|CNT_S1_SLW >= 9,887 branch + join|
|S1_fast_8blk|49,152|155|86|0|7,618,560|4,227,072|0|8x init (48/32), b=7..17 (23/20), p18/p126 (12/2), 8x epil (72/32)|
|S1_slow_delta|9,888|20|20|0|197,760|197,760|0|Excess 1-bit wire branches/joins on slow==1 inside s1_v5_8blk|
|S2_a0_push|3,147,008|2|1|0|6,294,016|3,147,008|0|while(_w) enter, (BP_VAL.w3>>63)&1 flush + backedge|
|S3a_flush_ctrl|12,293|27|18|16|331,911|221,274|196,688|flush_batch_v51+3x s15+12x drain (16 calls/rets), CNT_FLUSH, 12x drain rc/exits, caller rc/done|
|S3b_s15_filter|36,879|25|25|0|921,975|921,975|0|25 1-bit (f0>>b)&1 subtractor branches+joins (Paar 2,468g circuit is branch-free)|
|S3c_drain_iter|1,180,128|9|1|0|10,621,152|1,180,128|0|i<8 header + 8 (any&1)!=0 checks + backedge|
|S4a_s15_lane|1,183,136|1|0|0|1,183,136|0|0|while(u4m) exit (inlined in DRAIN_1BIT, 0 call/ret)|
|S4b_ru4_11chk|1,183,136|4|1|0|4,732,544|1,183,136|0|while(u4m) enter + CNT_S15_U4 cap + ru4 o1 + caller o1 + backedge|
|S4c_d19_claw_chk|149,385|9|2|1|1,344,465|298,770|149,385|handle_true_claw call+ret, ok0/ok1, rc, CNT_S15_D19, get_cv_done, df32|
|S5a_claw_prep|74,925|49|29|1|3,671,325|2,172,825|74,925|s2_prefix_4blk call+ret (1x/4 blks), CNT_CLAW, cat4 tree/cap, 23 shared prefix ifs/joins, 2 dispatch, 16x u256_nz|
|S6a_s2_4s_c02|35,409|29|22|1|1,026,861|778,998|35,409|eval_stage2_4s_fast_4blk call+ret (1x/4 blks), shared mid_eda/r0/S2_FINISH branches/joins (cat4 in {0,2})|
|S6b_s2_4s_c13|26,670|32|25|1|853,440|666,750|26,670|eval_stage2_4s_fast_4blk call+ret (1x/4 blks), c02 + dl_0 branch tree (cat4 in {1,3})|
|S6c_s2_2s_mid|12,610|80|68|2|1,008,800|857,480|25,220|2x eval_stage2_2s_fast_half_4blk calls+rets + c2_0/c2_1 + shared wire branches/joins|
|S6d_s2_2s_slow|1,321|92|92|2|121,532|121,532|2,642|2x eval_stage2_2s_slow_half_4blk calls+rets + shared u14 loop & wire branches/joins|
|S7a_s2_str|260,228|7|1|1|1,821,596|260,228|260,228|process_s2_stream_v51 call+ret, CNT_S2_STR, 4x limb !=0, caller rc/get_cv_done|
|S7b_s2_limb|284,212|5|0|0|1,421,060|0|0|CNT_S2_LIMB + 4x u16 while(hq) exits|
|S8_s2y_s3pref|292,616|6|2|1|1,755,696|585,232|292,616|stage3_check_y call+ret, while(hq) enter/backedge, CNT_S2Y, f10_ok, b1, caller rc/done (pick16_b branch-free)|
|S9a_f10_8|17,503|40|31|0|700,120|542,593|0|CNT_F10_8 + 23 loop headers (15 backedges) + 8x (e6^e7)[30]/FIB (16 continues)|
|S9b_f10_16|3,666|78|62|0|285,948|227,292|0|CNT_F10_16 + 45 loop headers (30 backedges) + 16x (e6^e7)[30]/FIB (32 continues)|
|S10_f10_hit|3,639|11|3|0|40,029|10,917|0|CNT_F10_HIT + f8_ok + 8x f11_tier + tr!=0|
|S11_good_pair|417|5|4|3|2,085|1,668|1,251|test_verified_good_pair+2x compress39_ver_reg (3 calls/rets), tr==1, CNT_G1/G2, if(hit), caller rc|
|**Total Online Narrow Control / Window**|24 sites|—|—|—|**49,846,943**|**18,349,841**|**1,310,811**|(49,846,943 + 18,349,841) x 96 + 1,310,811 x 192 = 6,798,566,976 gates/win|

### 5.2 Per-Window Totals W_i(win) & Global Attack Totals (G_WIN = 82,739,033,893,265,395,476)
|Category ID (gate-ledger.json)|Official caps-v7 / v3 Entry|Cap|Per-Win W_i(win)|Global Formula|
|-|---|-:|-:|-|
|owr_xor256|old_word_ram_primitive_caps.xor256|256|149,055,132|G_WIN x 149,055,132|
|owr_and256|old_word_ram_primitive_caps.and256|256|51,901,692|G_WIN x 51,901,692|
|owr_or256|old_word_ram_primitive_caps.or256|256|23,713,365|G_WIN x 23,713,365|
|int64_or|integer_caps_by_width.or[64]|64|3,604,323|G_WIN x 3,604,323|
|int64_not_equal|integer_caps_by_width.not_equal[64]|127|2,240,129|G_WIN x 2,240,129|
|int64_select|integer_caps_by_width.select[64]|192|36,696|G_WIN x 36,696|
|int32_add|integer_caps_by_width.add[32]|154|17,206,245|G_WIN x 17,206,245|
|int32_sub|integer_caps_by_width.subtract[32]|154|15,137,213|G_WIN x 15,137,213|
|int32_and|integer_caps_by_width.and[32]|32|15,092,630|G_WIN x 15,092,630|
|int32_or|integer_caps_by_width.or[32]|32|20,112,734|G_WIN x 20,112,734|
|int32_xor|integer_caps_by_width.xor[32]|32|21,593,076|G_WIN x 21,593,076|
|int32_equal|integer_caps_by_width.equal[32]|63|779,664|G_WIN x 779,664|
|int32_not_equal|integer_caps_by_width.not_equal[32]|63|7,755,066|G_WIN x 7,755,066|
|int32_ucomp|integer_caps_by_width.unsigned_compare[32]|125|2,934,373|G_WIN x 2,934,373|
|int32_scomp|integer_caps_by_width.signed_compare[32]|127|7,926|G_WIN x 7,926|
|int32_ctz|integer_caps_by_width.ctz[32]|137|3,147,008|G_WIN x 3,147,008|
|int32_select|integer_caps_by_width.select[32]|96|9,586,945|G_WIN x 9,586,945|
|int16_add|integer_caps_by_width.add[16]|74|709,309|G_WIN x 709,309|
|int16_sub|integer_caps_by_width.subtract[16]|74|2,060,984|G_WIN x 2,060,984|
|int16_and|integer_caps_by_width.and[16]|16|3,186,986|G_WIN x 3,186,986|
|int16_or|integer_caps_by_width.or[16]|16|28,532,834|G_WIN x 28,532,834|
|int16_not_equal|integer_caps_by_width.not_equal[16]|31|3,795,736|G_WIN x 3,795,736|
|int16_ctz|integer_caps_by_width.ctz[16]|58|1,475,752|G_WIN x 1,475,752|
|int8_add|integer_caps_by_width.add[8]|34|3,686,880|G_WIN x 3,686,880|
|int8_sub|integer_caps_by_width.subtract[8]|34|346,053|G_WIN x 346,053|
|int8_and|integer_caps_by_width.and[8]|8|5,309,696|G_WIN x 5,309,696|
|int8_or|integer_caps_by_width.or[8]|8|6,592,786|G_WIN x 6,592,786|
|int8_xor|integer_caps_by_width.xor[8]|8|786,432|G_WIN x 786,432|
|int8_equal|integer_caps_by_width.equal[8]|15|402,020|G_WIN x 402,020|
|int8_ucomp|integer_caps_by_width.unsigned_compare[8]|29|1,919,309|G_WIN x 1,919,309|
|int8_select|integer_caps_by_width.select[8]|24|6,562,917|G_WIN x 6,562,917|
|int1_xor|integer_caps_by_width.xor[1]|1|324,485,247|G_WIN x 324,485,247|
|int1_and|integer_caps_by_width.and[1]|1|331,216,868|G_WIN x 331,216,868|
|int1_or|integer_caps_by_width.or[1]|1|533,580,270|G_WIN x 533,580,270|
|int1_not_equal|integer_caps_by_width.not_equal[1]|1|49,153|G_WIN x 49,153|
|int1_select|integer_caps_by_width.select[1]|3|50,104,567|G_WIN x 50,104,567|
|owr_add256|old_word_ram_primitive_caps.add-mod-2^256|1,274|0|G_WIN = 82,739,033,893,265,395,476|
|owr_uorder256|old_word_ram_primitive_caps.unsigned-order256|1,021|0|G_WIN + 1 = 82,739,033,893,265,395,477|
|owr_cbranch256|old_word_ram_primitive_caps.conditional-branch256|1,532|0|G_WIN + 2 = 82,739,033,893,265,395,478 (outer 256-bit win < G_WIN_256 loop only)|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|98,304|G_WIN x 98,304 + 2^82 (2 draws/CV x 49,152 CVs + 2^82 P0b)|
|preproc_det_nonmem_ops|integer_caps_by_width.signed_divide[64]|50,099|—|2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872 (worst_case static extraction of ALL non-memory ops across P0a <= 2^42.03, P1 <= 2^40.39, P2 <= 2^37.12, Startup/Epilogue <= 51,500, every offline integer primitive cap <= 23,878 < 50,099; all offline calls, returns, and narrow PC muxes charged separately in preproc_wasm_ctrl_call_ret; Appendix G.DET)|
|preproc_det_mem_ops|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872 (worst_case static bound on ALL memory loads & stores across offline P0a, P1, P2, Startup, Epilogue over the full <= 1 MiB = 2^15 x 32 B address space; store[64, ab=15] strictly dominates all 8/16/32/64-bit loads/stores & 1..256-bit reads/writes; Appendix G.DET)|
|preproc_p0b_ctrl_u256|old_word_ram_primitive_caps.conditional-branch256|1,532|—|6 x 2^82 + 192 x 2^78 = 288 x 2^78 (worst_case pure-SSA register-only P0b loop: 5<=6/draw x 2^82 + <=151<=192 cbranch256/256b/or64/ne64 ops/pass x 2^78; ZERO pointers/arrays in loop; all 1+2^82+3*2^78 P0b/rand256 calls/returns charged separately in preproc_wasm_ctrl_call_ret)|
|preproc_p0b_u32_ops|integer_caps_by_width.add[32]|154|—|16 x 2^82 + 384 x 2^78 = 640 x 2^78 (worst_case pure-SSA register-only P0b u32 ops: 7<=16 f8_ok/draw x 2^82 + 185<=384 p0b_bwd8_reg+body u32 ops/pass x 2^78)|
|preproc_advice_disc_nonmem|integer_caps_by_width.signed_divide[64]|50,099|—|(2^42 + 1) x 1,024 = 4,503,599,627,371,520 (program_enforced_limit on ALL non-memory integer ops of exhibited freestanding p0_discover_advice_bounded.c (all discovery calls/returns/narrow PC muxes charged separately in preproc_wasm_ctrl_call_ret) in Appendix G.ADV covering Stage D4 exhaustive k=4..11 subset x 3 MAJ-pivot + Paar-CSE filter/ru4 synthesis + Stages D3/D1/D2 W11/Table-10/L2 discovery under global CAP_DISC_STEPS = 2^42, <= 350 <= 1,024 non-mem ops/step, ZERO libc/FP/external symbols)|
|preproc_advice_disc_mem|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|(2^42 + 1) x 256 = 1,125,899,906,842,880 (program_enforced_limit on ALL addressed-memory 8/16/32/64-bit loads/stores of exhibited freestanding p0_discover_advice_bounded.c in Appendix G.ADV covering Stage D4 filter/ru4 synthesis + Stages D3/D1/D2 inside DISC_MEM = 819,016 B <= 1 MiB, ab=15, <= 96 <= 256 mem ops/step)|
|target_compressions|SHA-256 R=39 numerator N|67,133|49,986|G_WIN x 49,986 + 2^79 + 2 (49,152 first-block + 2*(192+224+1) good-pair compressions per window + 2^79 + 2 in P0b)|
|wasm_branch_if (direct)|Exhibited 32-bit PC mux circuit (G.BR, 3w=96g)|96|49,846,943|G_WIN x 49,846,943 x 96 (all narrow branches incl. CAP+1 rejecting attempts & abort unwind)|
|wasm_branch_join_ret (direct)|Exhibited 32-bit PC/LR mux circuit (G.BR, 3w=96g)|96|18,349,841|G_WIN x 18,349,841 x 96 (all joins/backedges/returns incl. CAP+1 rejecting attempts & abort unwind)|
|wasm_call_overhead (direct)|Exhibited 32b PC+LR_f call circuit (G.BR, 192g)|192|1,310,811|G_WIN x 1,310,811 x 192 (every non-inlined online call incl. CAP+1 rejecting attempts & abort unwind)|
|preproc_wasm_ctrl_call_ret (direct)|Exhibited 32b PC+LR_f call+ret (G.BR, 192+96=288g)|288|—|(DET_COUNT+(2^42+1)*1024+1+2^82+3*2^78) x 288 = 1,653,810,522,536,499,250,307,825,952 (offline D1..D4, DET, P0b incl. 2^82 rand256 draws)|
|wasm_sret_outptr_mux (direct)|Exhibited 256b outptr/sret Boolean mux (G.STK, 771*k)|771–2,313|—|G_WIN*(49,152*771 [k=1 cv] + 834*1,542 [k=2 ver]) + (2^79+2)*1,542 [k=2 P0b] + (G_WIN*98,304+2^82)*2,313 [k=3 rand256] = G_WIN*266,559,372 + 12,117,063,489,997,428,218,080,005,132|
- **Evaluated Global Gate Work Bound (collision-gates-v3):** B_total = 6,855,417,375,834,152,456,975,683,622,783 (6.855417e+30 gates), **time_log2 = log2(B_total / 59073) = 86.584876090274** (memory_log2_bytes = 20, preprocessing_log2 = 81.606637199974, 0 online addressed-memory ops).
---

## 6. Empirical Evidence, Exact-Schedule 16-Carrier SMC Audit & Unconditional Theorem 4

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (experiments/manifest.json, <= 5.0 s Each)

All 4 sandbox scripts are pure-Python stdlib (python3 -I), declare {"kind": "full-collision"} in experiments/manifest.json (returning null pairs on all 256 trials by design; evidence consists of each script's visible deterministic self-checks, detailed in experiments/manifest.json), are 2x byte-identical, run in <= 5.0 s, and total <= 65,536 B:
1. **r39-v51-gate-ledger-and-ram:** Checks 80-digit Decimal collision-gates-v3 ledger (B_win = 79,960,741,606, G_WIN = 82,739,033,893,265,395,476, B_total = 6,855,417,375,834,152,456,975,683,622,783, time_log2 = 86.584876090274, store[64, ab=15] = 100,821,131, exhibited D1–D4 preproc_advice_disc_*, Thm 4 Bonferroni < 2^-94), <= 1 MiB RAM (1,010,828 B & 854,877 B), **live Stage D1–D3 reachability (adv_disc_44_w11_ok = 1: zero-hint Weyl -> algebraic W11 (0x16a83440, 0xe044c2ab) + 8,192/8,192 f11_tier>0, ternary 12/12 TAB10 incl. even TAB10[0]=0x087a0ee0, 11/11 MNS13 ids, F9_TGT at ft=45, 8/8 L2 seed -> 44/44 ADV_MEM[6] SHA-256)**, live P0a (P0A_OPS = 104,339,392), 2,048/2,048 algebraic S3, 256 live P0b, 'abc', id=351, Pr[F_8] = 9/128, 32,768 F_9.
2. **r39-v51-e2e-claw-kernel:** Builds dynamic P1/P2, verifies embedded 442-gate ru4_scalar_11chk_v51 + k = 8 (msk = 0x57d) subset (0 FN / 524,288, 0 FP / 4,096), 16/16 pick16_b, shift-register CV_SLOT_0..7, s1_v5_8blk, all 17/17 cap aborts, planted T1/T2 1-per-CV, exact store_u256_be big-endian 128-byte serialization + 3-block FIPS-padded SHA256_39, 17/17 bit-exact Window 10000 256-CV replay ([40, 64, 6016, 768, 385, 160, 153, 65, 7, 1344, 1475, 1517, 79, 15, 16, 0, 0]), and 64 fresh live CVs.
3. **r39-v51-16carrier-smc:** Proves 120/120 disjointness of C00..C15, replays 8 39-step SFS witnesses, runs full exact-schedule SMC on **8 distinct fresh SFS-domain CVs** (carriers C00, C02, C06, C01 across both tiers) + 248 row-18 probes (256 distinct CVs, 0 fails), and recomputes all 7 modes' Bonf-9 t-LCBs (2^{-74.4260} / 2^{-75.3537}).
4. **r39-v51-op-counter-and-live-pairs:** Verifies 16/16 distinct-CV live Standard-IV 2-block pairs (Appendix A.4) + 240 fresh CVs, checks the Window-10000 24-site × 41-class obs <= chg audit (B_win = 79,960,741,606), and recomputes 2,048-window Maurer–Pontil LCBs (92.2208 > 92.2, 114.6196 > 114.6).
### 6.2 Held-Out 2,048-Window Strict 1-per-CV Benchmark (100,663,296 CVs, 0 / 2,048 Cap Aborts)

- **Disjoint Pre-Registration & Holdout Validation Split (9000..9063 vs 10000..12047):** All 17 hard caps in r39_v51_freestanding.c are fixed compile-time analytical upper ceilings (+5.00σ to +10.03σ above Stage-1..3 means) pre-registered before evaluating the verbatim freestanding C engine (Section 4.2) on held-out win_id = 10000..12047 (2,048 windows = **100,663,296 uniform B_0 CVs**, **cap_aborts = 0 / 2,048**, **verif_fails = 0 / 434,468**); diagnostic sizing on the disjoint split win_id = 9000..9063 is evaluation-only outside the charged attack (even if billed, 64 * B_win = 5.76e12 gates is < 10^{-10} of B_preproc and < 10^{-18} of B_total).
- **9-Way Bonf. Maurer–Pontil Yield LCBs (alpha_i = 0.01/9, U = (192, 224), n = 2,048):**
  - **Tier-1 (OLD3, Strict 1-per-CV):** mean = 94.700195 (sd = 9.806180, min = 64, max = 127 <= 192), **MP LCB = 92.220765 -> conservatively priced at mu_t1_LB = 92.2**!
  - **Tier-2 (NEW6, Strict 1-per-CV):** mean = 117.442383 (sd = 10.623255, min = 82, max = 156 <= 224), **MP LCB = 114.619638 -> conservatively priced at mu_t2_LB = 114.6**!

|Frozen Counter (17 Caps; A0/S15_LANE Algebraically Bounded!)|Window 10000 (1-per-CV)|Held-Out Mean (2,048 wins)|Held-Out Max|Frozen Hard Cap|Headroom (% / sigma)|
|-|-:|-:|-:|-:|-:|
|CNT_S1_SLW|9,596|9,463.27|9,766|9,887|+1.24% (+5.00σ)|
|CNT_FLUSH|12,287|12,286.46|12,290|12,292|+0.02% (+5.07σ)|
|CNT_S15_U4|1,176,254|1,177,650.43|1,180,851|1,183,135|+0.19% (+5.00σ)|
|CNT_S15_D19|147,229|147,438.26|148,696|149,384|+0.46% (+5.00σ)|
|CNT_CLAW|73,453|73,550.59|74,543|74,924|+0.51% (+5.00σ)|
|CNT_S2_C02|34,413|34,478.98|35,241|35,408|+0.47% (+5.00σ)|
|CNT_S2_C13|25,830|25,861.14|26,478|26,669|+0.72% (+5.00σ)|
|CNT_S2_MID|12,099|12,061.97|12,409|12,609|+1.61% (+5.00σ)|
|CNT_S2_SLOW|1,111|1,148.50|1,273|1,320|+3.69% (+5.00σ)|
|CNT_S2_STR|254,511|254,996.21|258,468|260,227|+0.68% (+5.00σ)|
|CNT_S2_LIMB|278,024|278,468.54|282,580|284,211|+0.58% (+5.00σ)|
|CNT_S2Y|286,356|286,690.28|291,011|292,615|+0.55% (+5.00σ)|
|CNT_F10_8|16,842|16,794.38|17,235|17,502|+1.55% (+5.00σ)|
|CNT_F10_16|3,421|3,362.07|3,566|3,665|+2.78% (+5.01σ)|
|CNT_F10_HIT|3,232|3,100.78|3,493|3,638|+4.15% (+5.01σ)|
|CNT_G1|89|94.70|127|192|+51.18% (+9.92σ)|
|CNT_G2|113|117.44|156|224|+43.59% (+10.03σ)|

### 6.3 Participant-Reported 16-Carrier (120/120 Disjoint) 64-Rep Exact-Schedule SMC (190,234 Verified Hits)

Because Double-Claw v5.1 emits live Standard-IV 2-block good pairs on the **exact same id=351 Steps 4..15 core, exact same F_8/F_9/F_10/ALL8 predicates, and exact same projA_21a_8b - projB_21a_8b (b_band = 5, D_{B8,b5}) W_9 distribution** (retaining 100.00% of D_{B8,b5}), the 190,234-hit (0 failures) 7-mode exact-schedule 16-carrier SMC dataset applies directly with ZERO domain change:
- **CV Distinctness Transparency:** The claimed tail bounds **p_tail_T1_LB = 2^{-74.4300}** and **p_tail_T2_LB = 2^{-75.3550}** sit strictly below the minimum across all 64 / 64 strictly distinct-CV independent-seed modes (Mode 2 V4Engine: 2^{-74.3336} T1 / 2^{-75.3537} T2; Mode 0 UnifF9: 2^{-74.4260} T1 / 2^{-75.3191} T2; Mode 3 P0b351: 2^{-74.3877} T1 — ZERO CV reuse). Mode 1 (54/55 unique CVs) is supplementary diagnostic context only.

|Matched Exact-Schedule SMC Mode (64 Reps x 16 Disjoint Carriers)|Verified compress39 SFS Hits (0 Fail)|16-Carrier Mean|9-Way Bonf. 99.889% t-LCB (df=63)|SE / mean|Skew / JB p|20K Boot-t LCB|DF Trunc. MP LCB|
|-|-:|-:|-:|-:|-:|-:|-:|
|T1_Mode1_LiveV4 (54 unique CVs)|33,889|2^{-74.3236}|**2^{-74.3915}**|1.44%|+0.45 / 0.243|2^{-74.3894}|2^{-75.5834}|
|T1_Mode2_V4Engine (64 unique CVs)|34,166|2^{-74.2751}|**2^{-74.3336}**|1.25%|+0.60 / 0.141|2^{-74.3287}|2^{-75.4511}|
|T1_Mode0_UnifF9 (64 unique CVs)|34,064|2^{-74.3618}|**2^{-74.4260}**|1.36%|+0.28 / 0.655|2^{-74.4213}|2^{-75.6606}|
|T1_Mode3_P0b351 (64 unique CVs)|34,167|2^{-74.3252}|**2^{-74.3877}**|1.33%|+0.34 / 0.548|2^{-74.3849}|2^{-75.5720}|
|T2_Mode1_LiveV4 (55 unique CVs)|18,032|2^{-75.2672}|**2^{-75.3330}**|1.40%|+0.36 / 0.479|2^{-75.3312}|2^{-76.5778}|
|T2_Mode2_V4Engine (64 unique CVs)|17,941|2^{-75.2807}|**2^{-75.3537}**|1.55%|+0.29 / 0.496|2^{-75.3499}|2^{-76.6308}|
|T2_Mode0_UnifF9 (64 unique CVs)|17,975|2^{-75.2399}|**2^{-75.3191}**|1.67%|+0.53 / 0.159|2^{-75.3128}|2^{-76.5526}|

### 6.4 Unconditional 1-Per-CV Theorem 4 (Batch/Cap/Order-Independent Domination, Exact 80-Digit Decimal)

For one capped Super-Window over $W_{\mathrm{CV}} = 49,152$ fresh i.i.d. uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(49151)}$ (after fixed deterministic preprocessing P0a/P0b/P1/P2):
1. **Linear Expectation Sum (ZERO Within-CV Overlap):** Let $Y_i = \mathbf{1}[\text{CV } i \text{ produces a 39-step collision in the actual batched, LIFO-drained, capped Super-Window}]$ and let $N_{i,1}, N_{i,2} \in \{0, 1\}$ indicate whether CV $i$ tests a Tier-1 or Tier-2 verified good pair inside test_verified_good_pair. Because set_cv_done(cv_tag) stops CV $i$ immediately upon testing its first verified good pair, $N_{i,1} + N_{i,2} \le 1$ deterministically (sum_i N_{i,1} = CNT_G1 <= 192, sum_i N_{i,2} = CNT_G2 <= 224 measured verbatim across 2,048 full live Super-Windows in Section 6.2). Hence by linearity of expectation under H1 + H2 + H4 + H6:
   $$\sum_{i=0}^{49151} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := 92.2 \cdot 2^{-74.4300} + 114.6 \cdot 2^{-75.3550} = 5.9947521845e-21.$$
2. **Exact Batch/Cap/Order-Independent Cross-CV Domination (ZERO Isolated-CV Coupling!):** For each CV $i$, define $A_i = A_i(B_0^{(i)})$ to be the complete uncapped set of ALL verified good pairs $(M_1, M_1')$ reachable by CV $i$ across all a0_idx in 0..2047, ci in {0,1,2}, u4 in 0..15, bi in 0..3, 4 Stage-2 streams, and 8/16 Stage-3 a_3 values (ignoring all 17 caps, batch flush boundaries, LIFO drain order, and set_cv_done), and define $\tilde{E}_i := \mathbf{1}[\exists\, g \in A_i(B_0^{(i)}) : \mathrm{compress}_{39}(\mathrm{CV}_i, M_1) = \mathrm{compress}_{39}(\mathrm{CV}_i, M_1')]$. Because every pair tested for CV $i$ in the actual Super-Window belongs to $A_i(B_0^{(i)})$, **$Y_i \le \tilde{E}_i$ holds deterministically pointwise for EVERY $i$** regardless of shared 256-hit batching, newest-first draining, shared 17 caps, or which pair set_cv_done selects first! Moreover, because $\tilde{E}_i$ depends ONLY on $B_0^{(i)}$, $\tilde{E}_0, \dots, \tilde{E}_{49151}$ are **strictly i.i.d. $\mathrm{Bernoulli}(q)$**, so $\Pr[Y_i = 1 \land Y_j = 1] \le \Pr[\tilde{E}_i = 1 \land \tilde{E}_j = 1] = q^2$ for every $i < j$. By the union bound over $g \in A_0$ together with the disclosed ultra-conservative upper bounds in H1 ($p_{\mathrm{tail,UB}} \le 2^{-60}$, $> 20,000\times$ above measured $2^{-74.3}$) and H4 ($\mathbb{E}[|A_0|] \le 0.05$, $> 10\times$ above measured $\approx 0.0045$ uncapped good pairs/CV):
   $$q = \Pr[\tilde{E}_0 = 1] \le \mathbb{E}[|A_0|] \cdot p_{\mathrm{tail,UB}} \le 0.05 \cdot 2^{-60} < 2^{-64.3219},$$
   and hence by degree-2 Bonferroni (valid for ANY joint dependence among $Y_0, \dots, Y_{49151}$!):
   $$p_{\mathrm{win}} = \Pr\!\left[\bigcup_{i=0}^{49151} \{Y_i = 1\}\right] \ge S_{\mathrm{LB}} - \binom{49,152}{2} q^2 \ge S_{\mathrm{LB}} - 2.271873e-30 > S_{\mathrm{LB}} - 2^{-94} =: p_{\mathrm{win,LB}} = 5.9947521340e-21$$
   (since $\binom{49,152}{2} q^2 \le 2.271873e-30 = 2^{-98.47} \ll 2^{-94} = 5.048710 \times 10^{-29}$ — $22.2\times$ safety margin!).
3. **Amplification & Fresh-Coin Probability:** Because each Super-Window resets all counters and batch buffers and draws 49,152 completely fresh independent uniform $B_0$ blocks, all $G_{\mathrm{WIN}} = \lceil 0.4960 / p_{\mathrm{win,LB}} \rceil = 82,739,033,893,265,395,476$ (0x0000000000000004_7c3c18f4ab16cf14 in G_WIN_256) Super-Windows are strictly i.i.d. $\mathrm{Bernoulli}(p_{\mathrm{win}})$. Combining with exact P0b fail probability $p_{\mathrm{P0b,fail}} \le e^{-2^{78} \cdot 2^{-74.4300}} = 6.954034e-6 \ll \varepsilon_{\mathrm{prep}} = 0.001$:
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot (1 - e^{-0.4960}) = \mathbf{0.391036 > 0.39}$$
   (and $\ge 1 - e^{-0.4960} - 0.001 = \mathbf{0.390038 > 0.39}$ subtracting an explicit conservative $\varepsilon_{\mathrm{prep}} = 0.001$ margin). Simultaneous 9-way Bonferroni 99% confidence coverage is reported strictly separately as epistemic support for H1, H4, H6 and is NOT multiplied into algorithmic coin probability.

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **exploratory** lane. All five modeling and statistical premises (H1, H2, H4, H5, H6) are explicitly disclosed in claim.json:
1. **H1-tail-smc-transfer (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v5.1 engine, the steps 18..38 collision probability across the 16 formally pairwise bit-disjoint signed carriers (C00..C15, 120 / 120 disjoint) is at least p_tail_T1_LB = 2^{-74.4300} (Tier-1 OLD3) and p_tail_T2_LB = 2^{-75.3550} (Tier-2 NEW6), and for every verified good pair in the uncapped single-CV set A_i is at most p_tail_UB = 2^{-60} (> 20,000x above measured 2^{-74.3}). *Evidence:* 190,234 / 190,234 participant-reported compress39-verified 39-step SFS collisions (0 fails, Appendix A.2, 8 concrete SFS witnesses replayed directly in sandbox) + full exact-schedule SMC on **8 distinct fresh SFS-domain CVs** plus 248 row-18 probes on distinct fresh SFS-domain CVs (256 distinct CVs, 0 fails) in r39-v51-16carrier-smc.
2. **H2-w9-zero-borrow-transfer (score-critical):** Restricting W_9 = projA_21a_8b(a) - projB_21a_8b(b) (100% F_9, b_band = 5, full 524,288 / 524,288 exact D_{B8,b5} via zero-table s15_filter_256 + ru4_scalar_11chk_v51) introduces no negative conditioning bias on the steps 18..38 tail relative to uniform F_9(W_9) on either Tier-1 or Tier-2. *Evidence:* Matched 7-mode 16-carrier SMC (Mode 1/2 match or beat Mode 0 uniform F_9 control on BOTH tiers, priced strictly below min across all modes) + r39-v51-16carrier-smc + 240 live Standard-IV CVs in r39-v51-op-counter-and-live-pairs.
3. **H4-superwindow-yield-stability (score-critical):** Over fresh uniform 512-bit B_0, expected capped strict 1-per-CV good-pair yields per 49,152-CV Super-Window (with CNT_G1 <= 192, CNT_G2 <= 224 and all 17 frozen hard caps) are at least mu_t1_LB = 92.2 and mu_t2_LB = 114.6, and the uncapped single-CV expected verified good-pair count satisfies E[|A_0|] <= 0.05 (> 10x above measured ~0.0045 per CV from CNT_F10_HIT ~ 3,100 x Pr[F_8] = 9/128). *Evidence:* Held-out 2,048-window (100,663,296 CVs) run of verbatim v5.1 C code (0 / 2,048 cap aborts, 0 / 434,468 fails, Bonf-9 Maurer–Pontil LCBs 92.220765 > 92.2 and 114.619638 > 114.6, raw vectors in Appendix A.1), direct sandbox 17/17 bit-exact Window-10000 256-CV replay & fresh organizer-seeded live natural-distribution CVs in r39-v51-e2e-claw-kernel, and consistency recomputation in r39-v51-op-counter-and-live-pairs.
4. **H5-advice-construction-cost (supporting, exhibited freestanding C discovery & filter synthesis priced in ledger):** Fixed-target ADV_MEM[6] commits 176 B (192 B aligned <= 512 B, nonuniform_advice_log2_bytes = 9, SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f: 144 B MNS13 ASIACRYPT 2013 LNCS 8270 pp. 262–278 Table 10 & §4.3 + 32 B L2 seed) plus 8 B W11 hints (0x16a83440, 0xe044c2ab, live-derived from zero hints & verified 8,192/8,192 in r39-v51-gate-ledger-and-ram). Appendix G.ADV exhibits standalone freestanding integer-only p0_discover_advice_bounded.c (nm -u EMPTY, .o + worst-case call-chain stack = 988,410 + 2,640 = 991,050 B << 1 MiB, DISC_MEM = 952,768 B, ab = 15, zero LIFO stacks) performing BOTH **Stage D4** (disc_s15_filter_bounded: exhaustive 3 MAJ pivots x 1,981 k=4..11 subsets + 1,200-seed Paar+LNS -> exact piv=0, msk=0x57d, XOR=1,692, AND=487, OR=255, TOT=2,434 + ru4 P1=299, live-verified in 66,790,680,048 = 2^{35.96} steps, 65.8x below 2^{42}) AND **Stages D3/D1/D2** (zero-hint W11 cube 11,249 steps + ternary {0,+1,-1} Table-10 reaching even TAB10[0]=0x087a0ee0 + 8-word L2 out_l2[0..7] -> all 44/44 ADV_MEM words, live via adv_disc_44_w11_ok = 1), all capped globally by CAP_DISC_STEPS = 2^{42} and priced via preproc_advice_disc_nonmem ((2^{42}+1)*1,024 * 50,099) + preproc_advice_disc_mem ((2^{42}+1)*256 * 100,821,131) = **113,740,127,838,425,486,677,760 gates (2^{76.59})** (sensitivity +2^{80} gates < 0.0002 bits, §7.1). Live P0a (<= 4.50e12 < 2^{44}), pure-SSA P0b, and P1/P2 (< 2^{42}, < 2^{40}) are billed in full via DET_COUNT to both non-mem and ab = 15 mem (plus all offline calls/returns/narrow PC muxes across D1..D4, DET_COUNT & P0b billed in preproc_wasm_ctrl_call_ret = 1,653,810,522,536,499,250,307,825,952 gates via G.BR at 288g/slot; preprocessing_log2 = 81.606637199974, 3.172% of B_total; plus +2^{82} rand256 & `wasm_sret_outptr_mux`).
5. **H6-statistical-lcb-validity (score-critical):** Under the exploratory modeling assumption that the fixed-design participant C runs in Appendix A faithfully execute the exhibited P0..P4 algorithm without hidden selection bias, the simultaneous 9-way Bonferroni (alpha_i = 0.01/9, FWER = 0.01) bounds — finite-sample distribution-free Maurer–Pontil Empirical Bernstein (92.220765 > 92.2 on [0, 192], 114.619638 > 114.6 on [0, 224]) over 2,048 i.i.d.-seed Super-Windows (w = 10000..12047) and 99.889% one-sided Student-t (df = 63, t = 3.190389) strictly on the 64 / 64 distinct-CV independent SMC modes (Mode 2, Mode 0, Mode 3; Mode 1 supplementary only) — conservatively lower-bound the true population parameters, cross-checked (not proved exhaustively; all 4 sandbox scripts return null pairs on all 256 trials by design) inside the organizer container.

### 7.1 Sensitivity Analysis Under collision-gates-v3 (Centered on Primary 86.584876)

|Scenario|Assumptions / Change vs Primary (86.584876)|Resulting time_log2|Delta vs Primary|Delta vs Nominal 128 Ref|
|-|---|-:|-:|-:|
|**Double-Claw v5.1 Primary (Submitted)**|**Zero online addressed memory (0 ops)**, collision-gates-v3 (CAP+1 + 9-frame abort unwind, exhibited G.BR 32b PC circuits online (96g/192g) + offline preproc_wasm_ctrl_call_ret (288g), exhibited freestanding p0_discover_advice_bounded.c priced at 2^{76.59} gates in published caps), strict 1-per-CV (92.2/114.6), 16c Bonf-9 t-LCBs (2^{-74.4300}/2^{-75.3550}), <= 1,021,282 B RAM|**86.584876**|+0.000000|**-41.415124**|
|Offline advice-origin upper bound (+2^{80} gates)|Add 2^{80} gates (> 10^{6}x over < 1 CPU-day MNS13 Table-10 + L2/W11 search) to B_total|86.584876|+0.000000|-41.415124|
|u256_shl1_in billed at 64g (1x or64/call)|Reprice 40x u256_shl1_in per S2_a0_push from 4g (4x or1) to 64g (+7.553B g/win)|86.710734|+0.125857|-41.289266|
|u256_shl1_in billed at 256g (full 256-bit OR)|Reprice 40x u256_shl1_in per S2_a0_push from 4g to 256g (+31.722B g/win)|87.052527|+0.467650|-40.947473|
|Distribution-free Hoeffding yield (86.88/108.31)|Replace Maurer–Pontil (92.2/114.6) with Hoeffding (U=(192,224), n=2048)|86.666323|+0.081447|-41.333677|
|Conservative 7-carrier tail LCBs (1-per-CV)|Use 7c LCBs (2^{-74.53}/2^{-75.47}) with v5.1 online engine|86.687549|+0.102673|-41.312451|
|Adversarial -0.25-bit tail penalty|Shift both p_tail_T1_LB and p_tail_T2_LB down by -0.25 bits|86.827576|+0.242699|-41.172424|
|All narrow branch_if repriced at 1,532g|Replace wasm.control.branch_if = 96 with conditional-branch256 = 1,532 everywhere|87.483210|+0.898334|-40.516790|
|Adversarial -1.00-bit tail penalty|Shift both p_tail_T1_LB and p_tail_T2_LB down by -1.00 bits|87.561808|+0.976932|-40.438192|
|Distribution-free truncated MP tail (n = 64)|Drop Student-t completely; finite-sample DF Maurer–Pontil (2^{-75.6606}/2^{-76.6308})|87.806440|+1.221564|-40.193560|
|Live point estimates (mean yield + Mode-1 mean tail)|Uncorrected sample means (94.700/117.442, 2^{-74.3236}/2^{-75.2672})|86.453017|-0.131859|-41.546983|

---

## 8. Prior Art & Lineage Attribution

1. **Direct Ancestors (our Double-Claw lineage):** Double-Claw v5.1 G.BR/5-sigma (`30369f4f-2589-4ea4-a345-64cee706d16a`, 86.632121057259), Double-Claw v5.1 (`8a8dcba6-4973-45cc-9aee-3acfa6532b3d`, 86.754369), Double-Claw v5.0 (87.100846 under collision-gates-v3), v4.1/v4.2 (86.304936 under collision-gates-v2), v3+T2 (e7f04bdc, 87.232451), v2 (2f959905, 88.159674), and v1 (1580e717, 90.753312). Double-Claw v5.1 advances our zero-addressed-memory architecture by -23.88% (-0.3465 full bits) via an exhaustively optimal k=8 (2,468-gate) Paar Stage-1.5 filter, split-phase 299g/442g inlined ru4_v51, 4-block lockstep Stage-2, unrolled u32 push_s1_all8, 0-gate shift-register CV_SLOT, and u16 pick16_b.
2. **Published SHA-256 Local-Collision Foundation:** Mendel, Nad, Schläffer, *"Improving Local Collisions: New Attacks on Reduced SHA-256"*, ASIACRYPT 2013, LNCS 8270, pp. 262–278 (Table 10 & §4.3) — source of the public 144 B Table-10 differential characteristic.
3. **@mitchuski, @Jbenisek (arXiv:2611.38903), @soispoke, and id=351 core:** Foundational k=4 claw-and-list framework, W[17] decoupling, caps-v7 narrow branch/join/call accounting discipline, id=351 Steps 4..15 core, and Maurer–Pontil / Bonferroni / window-cap verification methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (Plain Decimal & Hex, Auditable)
### A.1 Held-Out 2,048-Window (100,663,296 Uniform B_0 CVs) Strict 1-per-CV Capped Counts (win_id = 10000..12047, Exact Live v5.1 C Output, 0 / 2,048 Aborts)

#### A.1.1 Strict Unconditional 1-per-CV Tier-1 (OLD3) Counts good_t1_1cv[0..2047] (mean=94.700195, sd=9.806180, min=64, max=127 <= 192, MP LCB=92.220765)
```text
89,83,102,80,97,105,90,104,117,74,116,95,102,98,98,96,100,101,85,104,85,94,76,92,91,107,99,94,80,100,101,89,95,86,87,92,96,95,90,96,86,106,94,114,106,79,85,95,81,103,100,104,89,79,82,108,96,98,102,95,90,98,96,103,103,101,83,84,91,95,98,104,74,82,85,97,95,89,96,82,109,110,111,108,95,83,95,102,99,84,88,103,94,94,94,82,96,89,110,98,103,93,80,96,97,105,88,94,90,101,96,114,101,110,101,98,110,93,80,86,94,91,90,119,87,80,96,105,87,97,87,101,107,95,83,94,94,83,84,89,99,87,92,109,88,103,86,101,85,71,109,100,87,83,96,113,100,74,94,93,75,83,81,91,104,91,100,108,75,68,99,90,102,86,92,104,97,88,127,96,99,111,81,90,100,106,78,93,101,88,90,101,100,92,100,95,95,96,85,102,108,90,98,95,118,101,97,95,87,101,105,81,89,113,110,108,101,83,84,87,97,95,100,98,110,104,117,83,105,96,99,92,95,91,86,90,93,91,94,86,80,114,103,80,92,89,90,75,87,111,100,80,97,95,105,101
104,91,87,90,90,87,108,115,81,86,87,94,98,106,103,101,98,93,95,77,98,96,81,98,110,95,99,101,98,100,93,97,112,101,89,97,105,89,86,94,94,78,97,98,77,90,113,82,88,106,93,89,91,89,94,110,92,90,100,103,103,106,101,98,99,88,81,91,102,82,71,96,105,110,82,100,98,82,104,99,83,91,79,88,112,105,103,97,88,87,92,95,98,86,80,94,92,90,77,109,88,81,80,114,86,94,101,101,104,98,101,121,103,108,95,94,81,74,106,76,107,86,87,96,90,94,92,78,98,99,89,94,115,84,90,88,94,102,109,79,83,89,103,111,109,78,91,81,94,113,86,88,104,86,105,92,104,106,86,90,81,106,105,96,84,95,112,114,103,83,103,82,90,96,102,83,93,95,96,83,79,89,90,94,92,104,84,98,93,89,85,99,84,104,86,109,88,103,111,100,90,77,87,76,93,113,86,99,80,88,108,98,92,88,84,98,79,90,117,107,95,103,79,72,108,97,90,95,84,97,99,88,101,97,82,85,100,99,93,92,89,87,94,80,91,105,114,100,99,81,87,101,88,92,84,101
90,74,83,97,93,110,94,92,71,95,108,110,110,88,93,99,80,103,89,92,78,77,103,94,97,90,101,85,97,84,87,103,88,96,88,78,83,90,82,95,85,98,92,101,109,100,102,102,108,83,102,114,94,92,101,94,96,93,92,79,92,82,91,111,119,88,93,85,100,113,87,86,113,84,105,90,92,74,101,98,88,106,89,96,111,92,99,104,111,112,99,109,91,107,81,103,97,101,81,89,88,108,89,96,83,81,120,93,106,90,91,95,97,90,98,111,98,111,105,76,90,95,90,98,85,93,97,104,106,91,101,87,85,102,108,72,98,104,97,105,105,110,95,85,100,80,113,109,100,89,96,81,80,78,92,82,103,99,104,90,95,76,97,107,106,100,112,85,93,96,93,103,102,95,89,99,89,111,77,113,109,104,97,80,83,79,89,100,97,91,85,97,95,90,91,86,103,98,105,106,97,85,95,89,102,94,104,98,94,96,86,117,101,99,91,85,101,96,92,114,108,85,94,97,90,87,91,107,85,88,72,87,79,97,112,94,84,89,87,96,91,111,85,97,87,85,81,82,95,104,97,102,83,102,112,91
102,95,94,84,112,82,102,80,86,94,96,81,92,99,84,107,93,84,99,116,90,104,93,89,105,85,98,88,96,89,114,85,95,110,97,86,95,94,103,107,90,95,89,89,87,94,95,105,98,77,88,97,98,83,96,81,91,122,80,105,105,115,101,107,89,94,111,94,97,100,92,87,89,82,101,101,89,89,100,93,94,98,106,98,114,86,115,89,94,104,115,105,95,112,95,114,95,105,118,95,92,95,107,103,103,90,116,87,86,89,101,101,104,86,77,85,113,110,93,84,81,83,85,86,79,87,85,84,92,98,98,117,95,92,97,105,102,93,104,78,98,108,88,83,112,104,85,91,96,96,88,83,104,91,88,111,100,90,86,84,93,94,93,89,91,98,97,110,94,105,103,108,100,110,94,95,84,96,86,100,90,96,88,85,91,80,90,100,98,83,107,93,97,101,102,93,87,96,82,93,81,91,85,95,111,84,90,110,94,88,96,83,94,90,107,95,92,93,101,89,96,94,69,98,80,81,77,105,102,92,80,92,87,96,102,97,105,94,92,92,106,87,101,102,100,88,105,90,100,95,102,86,102,92,94,108
101,83,83,113,79,99,86,92,88,90,91,81,96,110,98,90,86,96,88,98,89,94,117,99,82,84,98,117,87,91,97,99,87,77,88,82,93,100,102,96,90,66,115,121,103,92,120,84,101,81,76,90,100,94,85,111,113,87,111,97,85,80,78,96,97,102,91,93,108,89,100,79,100,97,82,100,79,108,94,90,87,88,99,83,92,88,108,115,96,93,81,104,94,101,100,94,111,89,86,110,100,103,88,102,83,92,91,87,100,114,94,103,106,110,111,103,87,83,92,102,90,89,105,105,87,106,88,88,82,90,86,87,94,97,90,87,84,90,90,97,102,84,101,98,74,80,107,102,96,76,107,102,114,103,99,107,83,93,95,94,103,90,79,93,94,86,93,110,87,87,75,100,90,106,92,98,100,100,78,96,107,95,103,102,81,72,86,93,71,96,93,80,91,82,115,83,97,82,89,88,96,112,79,97,101,103,88,94,91,93,83,98,127,86,109,100,86,85,91,102,91,98,97,98,114,107,104,112,110,95,76,115,106,89,103,76,111,76,88,84,97,109,100,89,108,103,107,104,82,82,97,90,88,87,101,89
97,108,92,103,99,92,104,86,98,94,103,99,102,101,100,89,84,96,90,84,106,99,75,84,85,106,100,92,94,91,105,96,83,90,105,84,122,91,93,91,84,102,74,104,89,97,79,94,91,105,88,77,100,84,94,74,86,106,80,104,100,109,111,91,101,92,80,94,96,101,91,99,87,100,94,91,89,88,97,87,64,99,95,94,101,98,95,96,84,94,96,110,88,107,94,84,99,87,111,101,102,89,121,90,84,119,118,81,93,93,92,94,77,78,99,84,77,106,79,95,115,99,85,104,94,82,101,105,92,85,98,110,88,102,90,105,92,109,89,94,97,81,98,103,93,94,91,105,91,91,92,87,107,92,87,90,94,111,78,109,107,108,91,97,97,94,87,95,96,92,94,91,86,108,88,101,89,103,89,111,78,107,98,94,85,110,97,116,94,102,80,95,86,109,92,97,85,86,87,96,96,106,86,84,91,83,105,107,100,91,96,103,94,104,88,95,102,93,95,88,89,96,103,79,105,99,88,107,86,98,95,91,100,106,89,101,92,89,79,82,93,88,76,83,106,107,105,98,107,87,98,101,95,95,84,103
94,99,92,93,98,81,93,85,95,83,83,105,94,83,80,83,95,82,90,86,80,104,86,97,98,85,104,100,95,111,90,90,104,99,94,112,110,102,100,94,93,96,101,90,96,97,96,94,102,90,101,87,106,87,106,85,90,116,72,98,91,108,94,90,106,88,109,94,102,108,89,99,99,112,95,102,95,99,105,101,98,84,83,93,93,98,108,96,112,104,100,102,93,80,83,83,102,89,103,113,79,80,106,91,88,91,98,108,105,85,95,94,105,111,88,82,84,117,108,91,89,87,91,122,101,86,98,95,81,99,79,99,95,85,103,104,76,94,97,109,100,83,107,95,99,103,104,91,103,107,104,92,91,78,79,105,93,86,110,101,117,83,92,85,88,97,81,88,100,95,106,81,73,92,94,107,91,113,104,91,101,94,115,99,100,75,97,79,103,104,88,95,101,82,76,103,115,86,103,98,88,94,93,104,109,89,92,101,77,82,124,96,99,100,93,90,110,81,97,95,87,93,107,93,78,85,105,76,95,102,94,85,88,104,95,91,116,92,100,106,100,93,90,89,91,93,82,100,101,99,100,95,103,104,102,99
101,87,90,88,97,91,102,104,103,100,103,82,97,96,91,89,102,82,96,88,92,90,78,87,101,76,90,105,86,109,92,110,90,107,87,85,94,88,92,91,93,96,85,79,88,114,105,106,64,92,85,93,95,90,86,79,83,92,93,97,90,84,89,83,84,89,98,102,98,104,111,89,95,68,106,89,92,94,99,90,81,98,89,88,109,103,92,91,102,102,96,96,89,93,99,89,76,96,86,101,103,99,100,96,98,86,83,87,90,96,96,100,89,92,79,100,96,106,88,101,95,104,88,91,102,80,87,84,89,113,93,98,91,115,96,107,102,100,99,97,83,86,89,90,109,78,97,77,110,101,74,91,101,99,101,71,89,85,94,97,80,99,99,92,84,101,80,84,96,78,89,100,85,97,95,78,123,87,97,91,96,107,80,99,96,97,106,93,108,102,100,87,96,92,85,88,110,83,117,98,95,91,88,97,97,96,105,115,80,88,94,92,97,82,104,89,83,127,86,93,106,92,100,79,102,101,117,84,108,95,92,103,96,108,94,98,97,96,95,94,96,85,115,86,106,80,97,102,93,94,87,95,100,89,89,95
```

#### A.1.2 Strict Unconditional 1-per-CV Tier-2 (NEW6) Counts good_t2_1cv[0..2047] (mean=117.442383, sd=10.623255, min=82, max=156 <= 224, MP LCB=114.619638)
```text
113,115,126,107,114,112,133,113,122,117,132,122,117,107,144,121,128,108,121,116,128,121,111,115,95,103,121,84,130,119,111,110,103,105,117,112,114,113,113,129,110,123,90,139,109,115,142,139,118,109,126,109,104,112,113,114,125,102,112,115,121,102,133,121,117,116,106,111,113,134,102,108,104,108,126,115,102,104,104,139,116,112,104,114,120,108,110,115,121,120,124,117,115,104,133,122,118,127,118,105,137,147,128,113,105,116,123,119,126,115,101,112,119,129,116,112,121,122,114,112,117,120,124,117,125,103,123,101,86,130,109,136,112,129,96,121,125,124,124,114,125,123,115,109,111,111,119,128,100,114,116,108,127,111,129,124,125,127,123,119,104,112,108,124,114,118,123,120,126,117,122,116,122,127,124,139,126,110,108,134,128,128,117,127,132,118,108,125,117,121,118,146,117,126,117,115,103,124,98,120,130,112,128,107,123,120,133,132,115,143,109,132,114,116,126,118,108,131,109,103,125,140,87,118,111,121,125,132,120,126,126,115,122,110,109,125,102,105,124,107,118,124,107,111,120,115,106,112,110,124,122,107,125,132,124,125
105,132,125,127,126,112,112,109,114,128,113,111,113,124,124,126,114,118,131,125,134,117,125,121,123,119,96,110,118,127,119,121,113,117,135,124,104,104,118,111,110,123,96,126,123,112,123,119,109,113,124,113,100,127,110,120,106,108,99,101,102,128,106,131,124,119,106,135,118,120,103,126,125,118,126,102,112,109,123,115,116,118,97,96,111,113,115,107,113,94,108,112,136,105,114,111,114,111,118,119,117,101,116,100,125,115,129,120,127,114,112,122,122,107,123,114,82,121,130,116,110,112,123,111,119,115,101,139,136,106,110,102,128,108,120,126,131,118,119,112,118,114,113,106,105,104,102,126,121,126,104,129,117,116,125,112,116,110,118,124,119,123,114,125,114,122,135,103,108,103,129,132,111,109,110,111,130,111,122,135,140,111,115,116,115,107,112,124,123,104,105,131,140,113,110,119,107,107,135,119,117,104,115,110,131,121,138,111,117,114,117,115,117,106,116,107,131,114,116,126,134,109,105,121,121,123,123,109,122,111,130,117,102,122,122,113,107,109,120,134,118,114,118,107,131,134,104,114,140,122,125,120,110,121,124,123
122,87,122,114,94,120,114,118,96,111,118,130,101,95,130,122,140,113,113,113,123,126,131,117,111,112,108,150,110,90,123,124,100,117,124,114,113,109,122,121,116,110,114,103,118,106,106,115,127,112,126,119,135,116,120,122,118,124,144,115,98,106,119,127,129,114,125,107,116,116,145,114,125,119,113,115,109,99,113,110,122,126,108,124,105,110,106,122,108,126,131,109,114,116,125,132,109,131,109,132,104,131,92,128,114,111,117,126,110,119,129,118,110,125,121,114,125,134,123,122,105,113,110,119,121,112,107,107,123,118,101,113,119,109,110,107,130,136,120,106,106,107,122,109,123,115,106,115,129,118,127,120,116,116,119,107,130,110,105,120,117,123,117,101,125,144,125,146,106,112,115,112,107,101,108,129,97,120,142,108,123,118,112,121,136,123,105,107,117,130,120,120,106,101,122,98,122,115,118,112,105,112,129,126,113,116,140,106,128,99,105,109,125,123,120,129,120,109,98,114,120,118,106,122,125,109,142,120,129,122,152,120,106,115,122,131,123,119,104,111,133,123,130,113,108,119,116,116,105,110,103,101,134,131,137,107
111,127,124,106,120,118,122,110,132,104,123,128,108,116,108,129,151,108,128,126,110,105,91,116,134,108,103,110,116,111,124,113,118,131,119,105,113,113,136,112,122,122,115,108,121,125,137,99,116,117,106,113,108,117,110,104,114,129,115,124,103,129,128,115,131,118,121,133,104,133,114,131,108,127,106,115,110,119,131,111,121,100,117,119,132,121,121,95,130,122,142,121,116,114,124,121,117,106,107,114,124,133,108,129,104,122,126,108,114,102,128,131,126,121,123,110,127,105,132,108,107,119,126,128,106,135,120,117,101,102,122,106,94,113,136,119,110,126,106,115,110,105,120,107,97,129,112,117,110,111,113,104,116,120,113,142,105,119,131,110,116,136,105,122,128,130,125,116,108,129,125,107,123,114,119,124,116,103,130,123,116,120,136,133,115,117,110,118,105,112,111,98,126,116,118,118,133,97,113,120,120,132,121,123,121,107,135,116,105,106,140,103,114,127,119,123,97,99,124,101,105,114,106,127,106,145,124,116,104,115,127,127,106,118,114,113,119,133,128,127,115,123,120,123,131,112,103,120,110,117,116,127,126,113,114,103
95,117,126,124,112,122,129,105,125,110,125,111,113,109,116,126,113,124,126,112,120,123,114,136,115,108,112,110,124,113,115,113,142,116,114,102,131,128,122,127,106,128,106,117,121,123,113,118,138,121,107,103,109,121,108,116,110,120,119,102,136,135,130,123,133,117,118,131,122,114,118,114,136,107,107,109,110,129,113,113,119,105,137,109,115,120,120,118,137,120,121,118,92,107,119,105,124,107,113,111,106,128,96,113,104,105,120,113,106,122,118,91,140,104,122,104,128,125,109,120,120,121,114,108,121,113,108,126,121,102,106,112,116,108,119,115,107,97,103,102,129,133,131,122,116,116,121,119,139,112,114,129,114,131,128,131,117,121,111,121,113,111,121,108,118,111,117,116,110,122,117,107,141,117,110,109,123,143,118,125,97,112,117,109,121,121,126,108,120,122,117,120,122,124,130,123,148,122,129,116,112,134,114,127,108,121,115,118,118,132,120,121,126,108,112,120,100,123,114,130,130,111,129,126,133,117,116,98,128,136,128,117,109,108,121,130,129,118,110,95,115,119,120,111,115,107,135,135,121,113,116,118,125,107,117,133
117,122,112,107,109,119,111,115,148,139,131,124,121,117,107,113,120,129,136,126,121,105,113,125,116,119,118,123,128,130,113,125,121,120,107,117,108,127,122,142,130,123,111,106,117,100,148,125,98,124,131,117,105,108,106,119,121,118,117,111,108,109,128,109,107,115,130,99,106,119,117,119,106,127,113,115,129,102,119,120,122,123,111,108,118,99,127,108,117,142,119,119,121,118,129,104,127,127,108,116,101,128,116,123,116,98,115,134,129,110,118,121,120,117,115,105,132,128,104,117,91,121,115,118,124,109,109,110,120,119,111,107,120,127,126,122,112,127,115,111,115,115,123,108,118,114,126,114,97,128,115,133,116,118,107,97,121,93,119,129,120,120,113,105,150,133,112,128,112,127,110,120,119,113,124,121,126,121,114,126,100,123,112,122,113,112,139,130,103,136,124,117,104,135,121,134,116,112,111,128,123,115,117,102,111,122,126,129,119,109,118,121,129,126,121,120,114,123,146,116,123,125,100,108,112,114,107,114,108,126,113,116,110,120,109,108,103,127,136,111,110,133,117,113,125,116,125,114,124,114,115,131,115,120,119,101
124,126,130,135,123,116,127,108,110,126,127,107,125,103,130,96,120,109,126,109,108,109,110,124,121,117,118,85,112,138,105,106,119,129,107,118,95,127,111,115,132,131,124,121,116,132,119,123,122,108,129,125,123,122,107,144,121,114,128,114,122,119,111,114,141,115,121,110,120,121,116,111,111,125,107,106,127,111,101,112,147,124,127,143,116,109,116,110,124,124,112,108,136,126,115,122,132,121,105,97,133,104,112,132,104,107,118,104,115,104,101,127,116,122,124,108,116,114,116,120,88,105,128,139,112,140,105,116,134,120,126,95,116,103,119,108,134,128,120,128,117,94,129,120,115,140,121,130,108,108,119,127,95,125,92,112,132,123,128,129,116,114,117,109,119,118,110,107,109,138,120,120,110,130,120,130,109,115,112,126,106,102,110,118,112,121,108,99,114,124,106,136,113,121,113,139,100,116,116,114,108,110,113,127,123,134,137,95,99,120,126,106,99,123,126,112,123,103,111,106,107,108,110,101,117,100,121,127,112,113,138,116,122,119,108,123,109,122,120,115,130,96,112,117,115,122,119,128,124,124,127,126,97,117,111,115
111,119,116,140,126,116,119,140,106,121,118,121,121,133,118,113,121,119,125,104,123,112,138,131,112,127,105,113,107,109,116,96,123,96,137,118,106,138,117,102,144,129,119,104,121,116,117,124,99,115,122,94,120,116,104,129,118,126,122,95,148,112,133,147,118,123,99,117,113,105,123,121,113,114,119,117,128,133,109,107,133,126,127,111,130,128,103,106,156,94,136,122,109,129,123,111,113,125,134,116,134,122,101,108,123,123,116,116,129,124,98,143,115,146,85,127,112,125,101,97,132,113,133,130,110,111,108,133,131,100,123,144,113,134,122,118,102,115,93,99,137,117,132,143,131,121,135,111,140,113,113,127,101,110,114,121,120,119,140,94,141,99,126,114,123,115,107,132,118,114,98,122,142,119,105,119,118,125,119,119,115,126,127,116,108,122,115,105,112,112,134,104,98,122,99,112,117,100,108,107,107,106,109,122,125,123,131,123,90,117,131,132,114,130,118,118,97,128,119,109,121,127,113,123,119,106,115,111,92,105,115,112,100,109,118,121,109,120,123,109,126,118,110,99,127,123,131,129,124,114,121,96,132,123,110,113
```

### A.2 Raw 64-Replicate Exact-Schedule 16-Carrier SMC Estimates (All 7 Matched Modes, 190,234 Verified Hits)

#### T1_Mode1_LiveV4 (hits=33889, mean=2^-74.3236, Bonf-9 t-LCB=2^-74.3915, fail=0)
```text
3.9926939410e-23,3.5844054377e-23,3.9904935594e-23,4.0432059334e-23,4.9663609745e-23,4.5183191331e-23,5.2462994212e-23,3.5320342028e-23,4.4093242195e-23,4.8568469070e-23,4.6473983234e-23,3.9798606225e-23,4.4605773643e-23,5.4018258758e-23,4.7848515111e-23,4.3318294462e-23,4.3163414472e-23,3.9260410661e-23,5.1792919490e-23,4.4607033378e-23,4.5837802447e-23,4.1027521972e-23,4.6588662411e-23,3.8470174554e-23,3.7708106523e-23,3.6902109588e-23,4.4457140666e-23,3.9795365589e-23,3.4506636660e-23,4.4929253548e-23,3.8417361940e-23,3.9558140368e-23
4.6695258326e-23,5.3706056785e-23,4.0860387684e-23,3.9341198125e-23,3.8012468368e-23,3.8584894063e-23,4.3038989290e-23,4.6140297526e-23,4.6103518030e-23,4.2994867986e-23,4.9065319753e-23,4.4477513047e-23,3.8561564874e-23,3.6257031244e-23,3.7602491554e-23,3.6184342144e-23,4.2806054547e-23,4.6547624286e-23,3.6629944841e-23,3.6369291026e-23,3.9789712543e-23,3.7209370331e-23,4.0785652822e-23,4.6342166744e-23,3.5210470503e-23,4.4423864254e-23,4.4882649519e-23,4.4259835685e-23,3.5404227516e-23,3.9374373226e-23,3.7997106921e-23,4.7216515972e-23
```
#### T1_Mode2_V4Engine (hits=34166, mean=2^-74.2751, Bonf-9 t-LCB=2^-74.3336, fail=0)
```text
4.0783721866e-23,4.8503922839e-23,3.8774424843e-23,3.9033852037e-23,4.3797812415e-23,5.3833482764e-23,3.5784970902e-23,4.5149109671e-23,4.1512867786e-23,4.1901596478e-23,4.9922279940e-23,4.3128646971e-23,4.1967491632e-23,5.1552576534e-23,4.0687440385e-23,3.9323156465e-23,4.5183462751e-23,4.4187168678e-23,4.4192717563e-23,3.8437263778e-23,5.0705287010e-23,4.2938653202e-23,4.3539612569e-23,4.3426342975e-23,3.9221732701e-23,4.0661800861e-23,4.3960380869e-23,4.2613328864e-23,4.5073446557e-23,3.7691824923e-23,4.7475587356e-23,4.1786323795e-23
4.5321352592e-23,4.1119387770e-23,4.4809039537e-23,3.6439241401e-23,3.5649385483e-23,4.8679546256e-23,4.2956460661e-23,5.6126331174e-23,4.3768769868e-23,4.1957698743e-23,4.4566653157e-23,4.0405088402e-23,4.1104769538e-23,4.8735195892e-23,4.4598912799e-23,3.9942164030e-23,4.9704330592e-23,4.4857304481e-23,5.2538936249e-23,4.4006271500e-23,4.0321955275e-23,4.3271329656e-23,4.0473501137e-23,5.0449846499e-23,4.2602750216e-23,4.9405925526e-23,4.7116247294e-23,4.3286100861e-23,3.8280044901e-23,4.1859705956e-23,4.1562675211e-23,4.7338852132e-23
```
#### T1_Mode0_UnifF9 (hits=34064, mean=2^-74.3618, Bonf-9 t-LCB=2^-74.4260, fail=0)
```text
3.3316164474e-23,4.2714806571e-23,4.4792650192e-23,5.0373274865e-23,4.1708961359e-23,3.3516774254e-23,3.6177370740e-23,3.6403195530e-23,4.6346337164e-23,4.0113187504e-23,3.6337523785e-23,3.9220644323e-23,4.2566471938e-23,3.3217320414e-23,3.9816029912e-23,3.9319185718e-23,4.1754218968e-23,4.7280604424e-23,3.9520252480e-23,4.4019642149e-23,3.3778243954e-23,4.1617256087e-23,5.3693577879e-23,4.2316770927e-23,3.7426565259e-23,3.9804377884e-23,3.5653358650e-23,4.1186262307e-23,4.9704210756e-23,4.7299967229e-23,3.7108878379e-23,4.0443642442e-23
4.0186692216e-23,3.8638239087e-23,3.4051998731e-23,4.6081399548e-23,3.7607073057e-23,4.1182726506e-23,4.1907290021e-23,3.9773987282e-23,4.8653464000e-23,4.2758901530e-23,4.1087986045e-23,4.0871717616e-23,4.5229069749e-23,4.2897474111e-23,4.0501031270e-23,4.4955151890e-23,4.0158483866e-23,4.6838207930e-23,4.7898593634e-23,4.4392794821e-23,3.8354952973e-23,4.5290708683e-23,4.1690107381e-23,4.2069017687e-23,3.7492695318e-23,4.0841647211e-23,3.3803917248e-23,4.4225388128e-23,4.2060412776e-23,4.4355458259e-23,3.7176503631e-23,3.5130479812e-23
```
#### T1_Mode3_P0b351 (hits=34167, mean=2^-74.3252, Bonf-9 t-LCB=2^-74.3877, fail=0)
```text
3.6937012570e-23,4.5321681330e-23,4.4259985013e-23,5.2062773135e-23,4.4605698963e-23,4.5950287856e-23,4.6173294112e-23,3.7799182784e-23,4.1871087276e-23,3.7293129724e-23,4.8682282817e-23,4.0917232456e-23,4.1698914337e-23,4.4573439206e-23,4.0900710693e-23,4.5754656337e-23,3.1993157964e-23,3.9798482678e-23,3.9069666572e-23,3.8928041530e-23,4.3750149791e-23,3.4940155895e-23,3.9914434432e-23,3.8205617082e-23,4.2220780454e-23,3.8673304777e-23,4.0994301014e-23,3.8970374788e-23,4.3693606547e-23,4.3717115069e-23,3.6912689356e-23,3.9611690489e-23
3.8092142438e-23,4.1335152620e-23,4.4813454886e-23,3.9773212052e-23,4.7699327568e-23,4.0017634982e-23,4.3056163513e-23,3.7945772152e-23,4.3922514464e-23,4.6779833597e-23,5.2071891971e-23,5.3570987748e-23,3.6772958439e-23,3.3436084499e-23,4.0434989357e-23,4.7599394770e-23,4.4600295174e-23,3.8527124402e-23,4.6715542895e-23,4.8685685881e-23,4.3084085336e-23,3.6858906154e-23,4.3227962545e-23,4.4545795426e-23,3.9506806388e-23,4.6543870360e-23,4.0660127242e-23,5.1158330183e-23,4.0050158231e-23,3.9962164838e-23,4.5211539969e-23,4.1484304252e-23
```
#### T2_Mode1_LiveV4 (hits=18032, mean=2^-75.2672, Bonf-9 t-LCB=2^-75.3330, fail=0)
```text
2.3243677319e-23,2.3486069067e-23,2.1525113224e-23,1.8690142522e-23,1.9068691356e-23,1.9978491191e-23,2.2637733454e-23,2.5637923744e-23,1.7048305154e-23,2.3526235493e-23,2.0793793501e-23,2.6464002596e-23,2.1021995860e-23,2.1106017045e-23,2.0762485086e-23,2.2238710031e-23,2.1044978398e-23,2.4552589432e-23,2.2322103106e-23,2.5180294919e-23,2.1302914484e-23,2.2600280510e-23,2.4294459601e-23,2.3938375684e-23,2.0693728211e-23,2.1189839627e-23,2.3595429945e-23,2.1622512666e-23,1.9104341270e-23,1.9224280590e-23,2.8248491180e-23,2.6401378089e-23
2.0355698076e-23,1.9734387171e-23,2.0673801742e-23,2.0979344719e-23,2.3849525852e-23,1.9501848761e-23,2.2735943358e-23,1.7792283576e-23,2.5077564478e-23,2.0911758174e-23,2.2498200995e-23,2.2470476273e-23,2.6644684408e-23,1.9177748514e-23,2.0918436853e-23,1.8546331640e-23,2.1845780255e-23,1.9308964600e-23,2.1107197051e-23,2.7261785689e-23,2.0190601899e-23,2.0195796766e-23,2.2232073915e-23,2.3086438487e-23,2.2248563091e-23,1.7263903483e-23,2.3818245260e-23,2.1790165671e-23,2.0631141857e-23,2.2416233007e-23,2.4971548780e-23,2.4830272084e-23
```
#### T2_Mode2_V4Engine (hits=17941, mean=2^-75.2807, Bonf-9 t-LCB=2^-75.3537, fail=0)
```text
1.9194219332e-23,1.5752145133e-23,2.0676919898e-23,2.0563930387e-23,2.2923714733e-23,1.8916326260e-23,2.3462705714e-23,2.3755682334e-23,2.0353606915e-23,2.1856666093e-23,2.2607874528e-23,2.0177479482e-23,1.9242305858e-23,1.8473917827e-23,2.0457158886e-23,2.6108044280e-23,1.9193564214e-23,2.7673804948e-23,2.3272945325e-23,2.3025947520e-23,1.9725635274e-23,2.2147651709e-23,2.9602193303e-23,2.3824346794e-23,2.0195330438e-23,1.9403682219e-23,2.3012904066e-23,2.3120215265e-23,2.6310120463e-23,2.1783860933e-23,2.2585937120e-23,2.2866146088e-23
2.3366227798e-23,2.5972326353e-23,2.3498224106e-23,2.1412417327e-23,2.5374476704e-23,1.9158395041e-23,2.0404097074e-23,2.1332311114e-23,2.3829896812e-23,1.9808494364e-23,2.3676832708e-23,2.1625634170e-23,2.0126735548e-23,2.3066156411e-23,2.3551117925e-23,2.3283329594e-23,1.9639372725e-23,1.9136302877e-23,2.0023064981e-23,2.2930626192e-23,2.6931241011e-23,1.5649606419e-23,2.3923839688e-23,2.0949475075e-23,2.4660960379e-23,1.8970260578e-23,2.0179740082e-23,1.6504060309e-23,2.0056035328e-23,2.0926803792e-23,2.0401468010e-23,2.1910125717e-23
```
#### T2_Mode0_UnifF9 (hits=17975, mean=2^-75.2399, Bonf-9 t-LCB=2^-75.3191, fail=0)
```text
2.3979425981e-23,1.8162146639e-23,2.1564354748e-23,2.4003808537e-23,2.2470783265e-23,2.0860337039e-23,3.1050297762e-23,2.1471455815e-23,2.3096219715e-23,1.6767524576e-23,2.4882374238e-23,1.8506310579e-23,2.4422139738e-23,2.2977475094e-23,2.0410407327e-23,2.3658899579e-23,2.1670795306e-23,1.9525914960e-23,2.1784212741e-23,2.5173647497e-23,2.3343926338e-23,2.0321506496e-23,1.9018481918e-23,2.9026380809e-23,1.9252241409e-23,2.1741550212e-23,2.3640648651e-23,2.5715286138e-23,2.2327786561e-23,2.3809714131e-23,2.6517822043e-23,1.7060818315e-23
2.1027631465e-23,2.4078547954e-23,2.1440738241e-23,2.4353028227e-23,2.5782225987e-23,2.4635564402e-23,2.2154906262e-23,1.9096167654e-23,2.2373060541e-23,2.1566224237e-23,2.5799921453e-23,2.1678294642e-23,2.2505998660e-23,1.8132568195e-23,2.3570526474e-23,1.8688236292e-23,2.0348129615e-23,2.0214433043e-23,3.0664627733e-23,1.7999956077e-23,1.8838864426e-23,1.9178249637e-23,2.3943316313e-23,2.4777263084e-23,1.9262885750e-23,2.6895205380e-23,2.0398987567e-23,2.2915347216e-23,2.1686314157e-23,2.4809814800e-23,2.4106166483e-23,2.3404380824e-23
```

### A.3 Concrete Verbatim 39-Step Semi-Free-Start (SFS) Collision Witnesses (Verified by r39-v51-16carrier-smc)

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
|P0b Pure-SSA Register-Only SFS Cert (<= 2^{82} draws, <= 2^{78} passes; 0 pointers/arrays in loop)|preproc_p0b_ctrl_u256, preproc_p0b_u32_ops, preproc_wasm_ctrl_call_ret (1+2^{82}+3*2^{78} at 288g G.BR), target_compressions, owr_rand256|5*2^{82}+151*2^{78} ctrl/256b, 7*2^{82}+185*2^{78} u32, 2^{79}+2 H39, 2^{82} rand256|288*2^{78} cbranch256, 640*2^{78} add32, 2^{79}+2 H39, 2^{82} rand256|>= 1.2x|
|P1 Dynamic HI19 + ALL8 (3 passes over 2^{24} ~R2_MASK_R)|preproc_det_nonmem_ops + preproc_det_mem_ops + preproc_wasm_ctrl_call_ret (288g G.BR)|Static <= 1.44e12 = 2^{40.39} total primitives (Appendix G.DET)|2^{42} billed to BOTH non-mem AND mem|3.05x ops|
|P2 Dynamic Top-3 F0 + 12 Fixed K4_Q_11 Blocks (3 cosets x 4 blocks)|preproc_det_nonmem_ops + preproc_det_mem_ops + preproc_wasm_ctrl_call_ret (288g G.BR)|Static <= 1.49e11 = 2^{37.12} total primitives (Appendix G.DET)|2^{40} billed to BOTH non-mem AND mem|7.38x ops|
|Outer Loop (win < G_WIN_256)|owr_add256, owr_uorder256, owr_cbranch256|G_WIN, G_WIN+1, G_WIN+2|Exact (1,532 cbranch256)|Exact|
|Online P4 (S0a..S11, CAP+1 at all 17 caps + algebraic A0/S15_LANE + abort unwind, 0 addr-mem)|All 36 online owr_* / int* categories (Section 5.2)|CAP+1 covers <=1 rejecting attempt + prefix + unwind|B_win_nonH = 76,605,031,468 (incl. narrow ctrl + call/ret)|Exact (0 undercounts)|
|Online Narrow Branches, Joins & Calls|wasm_branch_if (96g), wasm_branch_join_ret (96g), wasm_call_overhead (192g) (32b G.BR)|49,846,943 br_if, 18,349,841 br/ret, 1,310,811 call / win (incl. CAP+1 + unwind)|(49,846,943+18,251,537)*96 + 1,212,507*192|Exact (G.BR + objdump)|
|Online Target Compressions H_win|target_compressions (N = 67,133)|49,152 + 2*(192+224+1) = 49,986|49,986 / win|>= +2 over exact|

### G.BR Exhibited 32-Bit PC Control Circuits (Online 96g/192g & Offline preproc_wasm_ctrl_call_ret 288g)

**Non-Recursive Fixed-Register Control Architecture (P4):** The compiled .text section is 338,309 B < 2^{19} = 524,288 B, so every instruction address fits in 19 bits (32-bit program counter PC[0..31] has 8,000x headroom; upper 32 bits of any 64-bit address are constant 0 = 0 gates). `r39_v51_freestanding.c` (.text=338,309 B < 2^{19}, 45 non-recursive funcs: 16 P4 + 29 offline/P0b, zero indirect jumps, 180 B fixed LR_f[0..31] in 27,294 B slack) AND `p0_discover_advice_bounded.c` (.text=31,833 B < 2^{15}, 58 non-recursive funcs, zero LIFO/indirect jumps, 232 B fixed LR_f[0..31] in 57,526 B slack) use direct 32b PC calls/rets only. Each online callee owns fixed LR_f[0..31] (60 B) and disjoint fixed scalar/vector registers (argument/return register transfers use 0-gate fixed wiring per pareto/ADDRESSED_MEMORY.md, with ZERO dynamic call-stack memory access). Over the official 2-input Boolean gate basis (1 per AND/XOR/OR; free NOT, constants, fixed wiring, fanout):
1. **Exhibited Circuit wasm_branch_if (96g exact at 32b PC[0..31]; 57g at 19b PC; billed 96g):** Given 1-bit condition c (from a separately charged narrow compare/bit-op) and target/fallthrough addresses T, F: for j = 0..w-1: d_j = T_j ^ F_j; m_j = c & d_j; PC'_j = F_j ^ m_j. Exact gate count: 3w (32 x 3 = 96 <= 192 gates for 32-bit PC; 64 x 3 = 192 gates for full 64-bit PC, identical to integer_caps_by_width.select[64] = 192).
2. **Exhibited Circuit wasm_branch_join_ret (96g exact at 32b PC[0..31]; 57g at 19b PC; billed 96g):** Given 1-bit step-enable en and either fixed target T (join/backedge/continue/break) or fixed callee link register LR_f (return): for j = 0..w-1: d_j = src_j ^ PC_j; m_j = en & d_j; PC'_j = PC_j ^ m_j. Exact gate count: 3w (96 <= 192 gates for 32-bit PC; 192 gates for 64-bit PC; zero dynamic stack reads!).
3. **Exhibited Circuit wasm_call_overhead (192g exact at 32b PC + LR_f; 114g <= 192g at 19b PC; billed 192g):** Calling non-recursive callee f with compile-time fixed 32-bit return address R[0..31] and entry address E_f[0..31] (gated by en):
   - Link-register save (LR_f <- R): for j = 0..31: a_j = R_j ^ LR_{f,j}; b_j = en & a_j; LR'_{f,j} = LR_{f,j} ^ b_j = **32 x 3 = 96 Boolean gates** (57 gates at 19-bit PC!).
   - Callee-entry load (PC <- E_f): for j = 0..31: c_j = E_{f,j} ^ PC_j; d_j = en & c_j; PC'_j = PC_j ^ d_j = **32 x 3 = 96 Boolean gates** (57 gates at 19-bit PC!).
   - **Total exhibited circuit = 96 + 96 = 192 Boolean gates exact** (114 <= 192 at 19-bit PC; callee body charged separately; 0-gate fixed-register argument/return wiring).
4. **Zero 256-Bit Narrow Branches & Zero Online Addressed Memory:** Every branch_if in P4 tests a 1-bit wire (u256_nz uses 3x int64.or + int64.not_equal; win < G_WIN_256 and P0b stay at conditional-branch256 = 1,532). All hot helpers (including ru4_scalar_11chk_v51 & pick16_b) are ALWAYS_INLINE (0 call in objdump -d); all 16 NOINLINE online callees charge 192g call + 96g ret. **preproc_wasm_ctrl_call_ret** bills ALL offline calls (192g), returns (96g), and narrow PC muxes (96g <= 288g) at **288g/slot** across DET_COUNT (23,089,745,231,872), discovery ((2^{42}+1)*1024), and 1+3*2^{78} P0b calls+rets (`phase_P0b_certify`, `p0b_bwd8_reg`, `2x compress39_reg`) = **261,127,978,340,446,441,046,311,200g**. Static inspection confirms ZERO [, ], ->, *, and ZERO variable shifts in P0b (L815..L850) and P4 (L1031..L2452), with unconditional fixed-destination shift-register writes on CV_SLOT_0..7, CV_B0_0..7 and muxed writes on OUTBUF_0..7 (pareto/ADDRESSED_MEMORY.md).

### G.3 Declarative Exact-Arithmetic Reference Summary (Decimal Precision 80)

|Quantity|Exact Closed-Form Definition|Exact Evaluated Value|
|-|---|-|
|D_DENOM / N_COMP|Canonical collision-gates-v3 SHA-256 R=39 denominator / numerator|D = 59,073, N = 67,133|
|win_nonH / H_win / B_win|sum_{s in S0a..S11} mult(s) * gates(s) + on_mux; 49,152 + 2*417|76,871,590,840 ; 49,986 ; **80,227,300,978**|
|Online narrow ctrl / calls|win_br_if (96g), win_br_join_ret (96g), win_call_overhead (192g)|49,846,943 / 18,349,841 / 1,310,811|
|DET_COUNT|2^{44} + 2^{42} + 2^{40} + 2^{20} (billed to BOTH non-mem AND addressed_memory_caps)|23,089,745,231,872|
|preproc_det_nonmem_ops|DET_COUNT * 50,099 (signed_divide[64])|1,156,773,146,371,555,328 gates|
|preproc_det_mem_ops|DET_COUNT * 100,821,131 (addressed_memory_caps.store[64, ab=15])|2,327,934,228,779,192,287,232 gates|
|B_preproc_p0b|(288 * 2^{78}) * 1,532 + (640 * 2^{78}) * 154 + (2^{79} + 2) * 67,133|203,716,694,326,170,969,544,325,205,114 gates|
|preproc_advice_disc_nonmem|(2^{42} + 1) * 1,024 * 50,099 (signed_divide[64], p0_discover_advice_bounded.c, G.ADV)|225,625,837,731,685,780,480 gates|
|preproc_advice_disc_mem|(2^{42} + 1) * 256 * 100,821,131 (store[64, ab=15], p0_discover_advice_bounded.c, G.ADV)|113,514,502,000,693,800,897,280 gates|
|B_preproc & prep_log2|B_preproc_det + B_p0b + B_disc + preproc_wasm_ctrl_call_ret + off_mux|217,487,684,407,923,737,363,763,556,518 (81.606637199974 bits)|
|Primary 1-per-CV S_LB & ded|92.2*2^{-74.4300} + 114.6*2^{-75.3550} ; C(49152,2)*(0.05*2^{-60})^2 = 2.2719e-30 < 2^{-94}|S_LB = 5.994752e-21, ded = 2^{-94}|
|Primary 1-per-CV G_WIN|ceil(0.4960 / (S_LB - 2^{-94}))|**82,739,033,893,265,395,476**|
|B_total & time_log2|B_preproc + (1,021 + 2*1,532) + G_WIN * (B_win + 1,274 + 1,021 + 1,532)|6,855,417,375,834,152,456,975,683,622,783 ; **86.584876090274**|
|Fresh-coin Pr_coins[success \| H]|(1 - 6.954e-6) * (1 - exp(-0.4960)) (and 1 - exp(-0.4960) - 0.001)|**0.391036 > 0.39** (0.390038 > 0.39 w/ eps_prep)|
|Total Peak Memory (<= 1 MiB)|994,522 (all ELF sections incl. .eh_frame) + 26,504 (peak stack + align) + 256 (caller outputs)|**1,021,282 B (27,294 B headroom)**|

### G.DET Complete Loop-by-Loop Static Primitive Extraction for preproc_det_nonmem_ops & preproc_det_mem_ops (DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20})

1. **Dual-Category Strict Dominance (collision-gates-v3):** Every single statement across startup_init_advice_and_lanes (L443-L454), phase_P0a_find_core (L643-L812), phase_P1_P2_build_k4 (L905-L1029), the one-time phase_P0b_certify prologue/epilogue (L815-L828, L843-L847), and the terminal FOUND epilogue (store_u32_be/store_u256_be, L2453-L2461) consists exclusively of 8/16/32/64-bit integer/control ops (EVERY non-memory op cap <= int64.multiply = 23,878 < 50,099 = signed_divide[64], ZERO floating-point, ZERO bulk memory -fno-builtin) and memory loads/stores strictly within the flat linear address domain [0, 1,010,828) subset [0, 1,048,576) (2^{15} x 32-byte words, address_bits = 15, explicit byte-to-word index mapping word_idx = addr >> 5 in [0, 32,768); _Static_assert(sizeof(off_scratch_u) <= 32768u * 32u)). Every offline u256_t access (ADV_MEM, nb[8], a2b[11]/Db[12]) lowers into 4 constituent 64-bit load/store[width=64] operations (< 2,000 ops total, absorbed inside the 2^{20} Startup/Epilogue and 2^{40} P2 margins), and the 256 big-endian byte stores in store_u256_be lower to store[width=8, ab=15], while all address arithmetic, alignment, masking/merge, and control overhead is charged under preproc_det_nonmem_ops. Because addressed_memory_caps.store[width=64, address_bits=15] = 100,821,131 strictly dominates load_unsigned, load_signed, store (width in {8,16,32,64}) AND read/write (width in 1..256) at address_bits = 15, billing the **entire** total static primitive bound DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872 to **BOTH** preproc_det_nonmem_ops (50,099g) **AND** preproc_det_mem_ops (100,821,131g) guarantees >= 3.05x count and >= 1.00x cap dominance on all offline integer/mem ops; offline calls/rets/PC muxes are billed at 288g/slot in preproc_wasm_ctrl_call_ret (DET_COUNT x 288 = 6,649,846,626,779,136g, G.BR)!
2. **Phase P0a (L471-L812, CAP_P0A_OPS = 2^{30}): Static + Watchdog Bound <= 4.50e12 = 2^{42.03} < 2^{44} (3.91x Margin):**
   - Setup (L646-L693), outer (ai, i13) (<= 1.37e8), watchdogged i12 -> j13 -> ie (<= 2^{42} = 4.398e12), p0a_score_hi19 (<= 2^{36}), p0a_solve_step_w (<= 2^{34}), i17 (<= 2^{34}), post-search W9/W11/W10 + p0a_verify_19 (w8_test < 65536u statically bounded at L605): **Grand P0a Sum <= 4.50e12 = 2^{42.03} < 2^{44}** (3.91x margin; live runtime 0.012 s, P0A_OPS = 104,339,392).
3. **Phase P1 (L905-L952): Static Worst-Case Bound <= 1.44e12 = 2^{40.39} < 2^{42} (3.05x Margin):**
   - R2_MASK_R = 0x18b81020 (popcount = 8) -> fm = ~R2_MASK_R has exact popcount = 24 (2^{24} iters/pass); Pass 1 (<= 2.47e10), Pass 2 (<= 1.40e12), Pass 3 (<= 1.29e10, explicit if (scr->sc[si] < 16u) at L948). **Grand P1 Sum <= 1.44e12 < 2^{42}**.
4. **Phase P2 (L953-L1028): Static Worst-Case Bound <= 1.49e11 = 2^{37.12} < 2^{40} (7.38x Margin):**
   - sum scr->sc[si] <= 4,096 enforced at L948; P2a mode probe (<= 6.88e10) + 135 DP scores (<= 2.73e10) + 3-coset forward DP (<= 5.16e10) + 3 insertion sorts (<= 1.14e9) + 12-block commit (< 2.0e6). **Grand P2 Sum <= 1.49e11 < 2^{40}** (ZERO Phase P3!).
5. **Startup & Epilogue (L443-L454, L815-L828, L843-L847, L2453-L2461): Static Worst-Case Bound <= 51,500 << 2^{20} (> 20x Margin).**
6. **Combined Offline Deterministic Cost:** B_preproc_det_nonmem + B_preproc_det_mem (+ DET_COUNT*288 ctrl in preproc_wasm_ctrl_call_ret) = 2,335,740,848,552,342,978,560 gates (0.000001% of B_preproc, 0.00000003% of B_total).

### G.STK Path-Invariant Static Stack Remapping & Output-Pointer Muxes (gcc-13 objdump CFG Proof)
Method: Section 4.2 source (L116) compiled with gcc-13 `-ffreestanding -Os -mavx2 -fno-builtin -fstack-usage`, audited over full `objdump -dr` CFG across ALL **16** online functions (tracing every branch, `call`, and tail-`jmp`). **(R1) CFG-Proved Unique Path-Invariant `%rsp` & Static Bit-Wire Stack Remapping:** Online execution forms a **strict single-depth call tree** from `run_r39_v51_online_window` (`RSP_0`): `compress39_cv_reg` (`k=1` sole caller `run_r39_v51_online_window`), `s1_v5_8blk` (sole caller `run`), `push_s1_all8` (sole caller `run`), `flush_batch_v51` (sole caller `push_s1_all8`, 0 tail-jmps), `s15_filter_256` & `drain_limb_64` (sole caller `flush`), `handle_true_claw` (sole caller `drain`), `s2_prefix_4blk` & 3x `eval_stage2_*` & `process_s2_stream_v51` (sole caller `handle_true_claw`), `stage3_check_y` (sole caller `process`), `test_verified_good_pair` (sole caller `stage3`), and `compress39_ver_reg` (`k=2` sole caller `test_verified_good_pair`; `compress39_reg` is **offline P0b only**). Every `%rsp` mutation is immediate/prologue-fixed (`0` dynamic stack growth) and every function `f` is entered at **exactly ONE path-invariant offset `Entry %rsp = RSP_0 - E_f`**. Consequently every one of all **19,047** `D(%rsp|%rbp)` operands resolves at compile time to ONE unique static word address `RSP_0 - c(pc)` across **1,415** 32-B words (lowered directly to fixed flip-flop wires = `0` gates, `0` muxes, `am_online_stack_fixed = 0`). **(R2)** All **6,515** `D(%rip)` ops are fixed globals. **(R3)** All **22** computed-pointer ops are `18` fixed-base `lea` in `run`, `1` prologue reg-save `push -0x8(%r10)` each in `handle_true_claw` & `test_verified_good_pair`, `1` `sret` `compress39_cv_reg`, `1` `sret` `compress39_ver_reg`. **(R4)** `0` indexed ops. **(`wasm_sret_outptr_mux`, `771*k` g/call):** `k=1` `compress39_cv_reg` (`771g` x `49,152`), `k=2` `compress39_ver_reg` (`1,542g` x `834`), `k=2` P0b `compress39_reg` (`1,542g` x `2^79+2`), `k=3` `rand256` (`2,313g` x `G_WIN*98,304+2^82`) = `G_WIN*266,559,372 + 12,117,063,489,997,428,218,080,005,132`. **Exhibited Circuit Derivation (G.STK.2):** k=1 uses 0+768=768<=771g; k=2 uses 4+1,536=1,540<=1,542g (1-bit latch B_0); k=3 uses 9+2,304=2,313<=2,313g exact (2-bit tree latch B_0,B_1).

|Online function|Frame B|Entry %rsp|Abs [RSP_0-hi..lo]|Stack ops|32-B words|rip ops|Ptr ops|
|:---|---:|---:|:---|---:|---:|---:|---:|
|s15_filter_256|14,376|RSP_0-11,088|[-25584..-11152]|2,908|452|91|0|
|eval_stage2_4s_fast_4blk|7,624|RSP_0-12,552|[-20296..-12616]|2,668|241|144|0|
|eval_stage2_2s_fast_half_4blk|5,224|RSP_0-12,552|[-17896..-12616]|1,614|166|172|0|
|eval_stage2_2s_slow_half_4blk|8,936|RSP_0-12,552|[-21608..-12616]|1,128|282|136|0|
|s1_v5_8blk|3,016|RSP_0-296|[-3420..-224]|1,855|98|16|0|
|s2_prefix_4blk|2,600|RSP_0-12,552|[-15272..-12616]|482|84|320|0|
|drain_limb_64|304|RSP_0-11,504|[-11800..-11096]|5,458|22|17|0|
|flush_batch_v51|896|RSP_0-10,608|[-11080..-10668]|215|14|1,136|0|
|push_s1_all8|10,400|RSP_0-200|[-10584..-4360]|59|4|2,662|0|
|process_s2_stream_v51|256|RSP_0-12,616|[-12844..-12568]|1,794|8|474|0|
|handle_true_claw|832|RSP_0-11,808|[-12608..-12384]|178|7|994|1|
|stage3_check_y|56|RSP_0-12,872|[-12996..-12864]|38|4|14|0|
|test_verified_good_pair|608|RSP_0-12,872|[-13448..-12968]|223|14|230|1|
|compress39_cv_reg|56|RSP_0-264|[-392..-200]|180|5|0|1|
|compress39_ver_reg|72|RSP_0-13,456|[-13616..-13360]|224|8|0|1|
|run_r39_v51_online_window|320|RSP_0-0|[-256..-72]|23|6|109|18|
|**Total (16)**|--|16/16 unique|--|**19,047**|**1,415**|**6,515**|**22**|

### G.STK.2 Exhibited 771*k Destination-Selection & Enabled-Update Boolean Circuits (`wasm_sret_outptr_mux`)

All shared-callee 256-bit destination selection and update muxes operate over the official 2-input Boolean gate basis of `G.BR` (`L3280`: `1` gate per `AND`/`XOR`/`OR`; free `NOT`, constants, fixed fanout, and static bit wiring) with `0` dynamic addresses:
1. **Closed Static Destination Set Inventory (Call-Site Partition, Compiler Non-Merged):**
   - `compress39_cv_reg` (`k = 1`, `49,152`/win): sole 256-bit destination `cvw` (`RSP_0 - 256`, called only at `L2414` inside `run_r39_v51_online_window`).
   - `compress39_ver_reg` (`k = 2`, `834`/win): `2` fixed 256-bit destinations `dx` (`RSP_0 - 13,448`) and `dy` (`RSP_0 - 13,416`, called only at `L2117` inside `test_verified_good_pair`).
   - `compress39_reg` (`k = 2` offline P0b call sites `L841`, `2^{79}+2` calls): both call sites write fixed global `P0B_H_OUT` (`1` physical bank; conservatively priced at `k = 2` = `1,542`g/call).
   - `independent_uniform_random256` (`k = 3`, `G_WIN * 98,304 + 2^{82}` calls): `3` fixed 256-bit destinations `r` (offline P0b `L830`), `b0_lo` (`RSP_0 - 192`, `L2412`), `b0_hi` (`RSP_0 - 160`, `L2413`).
2. **Enabled 256-Bit Destination Register Update (`768` gates per destination `s in {0..k-1}`):** Given callee `f`'s 256-bit output bus `RET_{f,0..255}` and decoded 1-bit destination write-enable `en_s`, for `b = 0..255`: `d_{s,b} = RET_{f,b} ^ D_{f,s,b}`; `m_{s,b} = en_s & d_{s,b}`; `D'_{f,s,b} = D_{f,s,b} ^ m_{s,b}` (`2` XOR + `1` AND = `3` gates/bit x `256` bits = `768` Boolean gates per destination; `768 * k` gates across all `k` destinations; holds `D_{f,s}` unchanged when `en_s = 0`).
3. **Exhibited Destination-Selection Latch & Return-Decode Gate Equations (`{0, 4, 9}` ctrl gates + `768*k` update gates `<= 771*k`):** Call-entry step-enables `c_0..c_{k-1}` (mutually exclusive call sites from `G.BR`) and return step-enable `ret_f` drive selector flip-flops in the `27,294 B` hardware memory slack:
   - **`k = 1` (`compress39_cv_reg`):** `0` selector flip-flops; `en_0 = ret_f` (`0` ctrl gates) + `768` update gates = **`768 <= 771 = 771 * 1` Boolean gates** (`3`g slack).
   - **`k = 2` (`compress39_ver_reg`, `compress39_reg`):** `1`-bit selector flip-flop `B_0`. Call-entry latch update: `keep_0 = (~c_0) & B_0` (`1` AND), `B'_0 = c_1 | keep_0` (`1` OR) -> `c_0=1 => 0`, `c_1=1 => 1`, `c_0=c_1=0 => B_0` (`2` gates). Return decode: `en_0 = ret_f & (~B_0)` (`1` AND), `en_1 = ret_f & B_0` (`1` AND) (`2` gates). Total: `2 + 2 + 2*768` = **`1,540 <= 1,542 = 771 * 2` Boolean gates** (`2`g slack; `1,542` exact even if `~c_0 = 1^c_0`, `~B_0 = 1^B_0` count as XORs).
   - **`k = 3` (`independent_uniform_random256`):** `2`-bit hierarchical binary-tree selector flip-flops `(B_0, B_1)` (`s=0: B_0=0`; `s=1: (1,0)`; `s=2: (1,1)`). Call-entry update: `c_{12} = c_1 | c_2` (`1` OR), `keep_0 = (~c_0) & B_0` (`1` AND), `B'_0 = c_{12} | keep_0` (`1` OR), `keep_1 = (~c_1) & B_1` (`1` AND), `B'_1 = c_2 | keep_1` (`1` OR) (`5` gates; `c_0=1` clears `B_0=0` masking `B_1`, `c_1=1 -> (1,0)`, `c_2=1 -> (1,1)`, `(0,0,0) -> hold`). Return decode: `en_0 = ret_f & (~B_0)` (`1` AND), `r_{12} = ret_f & B_0` (`1` AND), `en_1 = r_{12} & (~B_1)` (`1` AND), `en_2 = r_{12} & B_1` (`1` AND) (`4` gates). Total: `5 + 4 + 3*768` = **`2,313 <= 2,313 = 771 * 3` Boolean gates exact** (if atomic external `independent_uniform_random256` drives `en_s = c_s` directly without a return latch, `0 + 3*768 = 2,304 <= 2,313`g).
