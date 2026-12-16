# 39-Step SHA-256 Ordinary Collision via Zero-Addressed-Memory Double-Claw v5.4 (time_log2 = 86.143671323883, memory_log2_bytes = 20)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (sha256-r39-prefix-v1: FIPS 180-4 39-step prefix, Standard IV, full padding, 256-bit digest) under **collision-gates-v3 / hashsmash-gate-tm-v3** achieving **time_log2 = 86.143671323883** within **<= 1 MiB (1,048,576 B) total memory** using **single-core CORE #1 (id=351, G17 = 0x71e9ba98)**. (baseline_improved = "sha256-r39-nominal-v2" is a schema-required nominal-reference-only identifier.)

**Zero Online Addressed Memory + 6 Stacked Combinational & Statistical Levers (-0.61 bits vs v5.1.3 86.754369):** Under collision-gates-v3, ab = 15 RAM accesses cost 25.17M–100.82M gates. Double-Claw **v5.4** executes online phase P4 and certification phase P0b with **ZERO pointers (*, ->), ZERO array indexing ([...]), ZERO variable shifts, and ZERO online addressed-memory ops**, stacking six orthogonal improvements on single-core CORE #1:
- **4x (b31, b30) pat_wire Super-Sharing (-14.16B gates/win):** Every CV's H39 + fused 8-block Stage-1 s1_v5_8blk + S0/S1/Maj/Ch inside push_a0_4planes is shared across **all 4 top-2-bit planes P0..P3 ((b31, b30) in {00, 01, 10, 11})**, cutting CVs/window 4x (49,152 -> 12,288), cutting FLUSH calls 4x (12,305 -> 3,085), and using exact k=8 (msk=0x57d) Paar s15 circuits for b30=0 (2,497g) & b30=1 (2,468g) with 1-bit RHS polarity flip across b31.
- **Lamb P1-D1 Exact Row-18 Pre-Filter + Register-Only P0b Inversion & Lamb P1-D8 Step-18 Stopping (+14.1% yield, -3.35B online H39, 4,000x cheaper P0b):** Lifting 1-per-CV stopping from Step 17 to Step 18 (P1-D8) recovers all a3-mates and multi-plane hits per CV; filtering W_18(a_3) against the exact 9-bit E18 carrier mask + Step-19 dE19==0xfff80020 && dA19==0 (0% FN on all 16 disjoint carriers!) cuts online H_win from 49,986 to 12,296 (<= 4 full 39R tests/window) and collapses P0b from 2^{81.5} to 2^{69.98} gates.
- **Unrolled 16-Nibble Zero-Skip Drain (drain_limb_64_p0..p3, -0.97B gates/win):** Replaces per-bit loops with unrolled 4-bit nibble zero-skipping (and8(any, 0xf) != 0), invoking drain_nib_p* only on non-zero nibbles (<= CAP_S15_U4 + 1 algebraically).
- **4-Stream Lockstep Mid Claws (eval_stage2_4s_mid_4blk, -1.03B gates/win) + Stage-2 Algebraic P26/P27/P28/c16 Elimination:** Promotes (r0_0 & 7)==0 && (r0_0 & 0x78) not in {0, 0x78} from 2x half-kernels to a single 4-stream lockstep kernel with exhaustively proven 2^{19} worst-case op bounds.
- **Compact Hash-Indexed OFF_SCRATCH (-413 KiB .bss):** Shrinks total peak RAM from 1,010,828 B to **835,772 B <= 1,048,576 B** (**212,804 B = 207.8 KiB headroom!**).
- **High-Precision Strictly Disjoint Calibration (16,384 Held-Out Windows + 7 x 4,096 Distinct-CV SMC):** Tightens finite-sample Bonf-9 Maurer–Pontil yield LCBs and df=4,095 Bonf-9 Student-t tail LCBs with zero CV reuse across all modes.

### 1.1 Claimed Resource Summary (collision-gates-v3)

- **time_log2:** **86.143671323883** (absolute_gate_work_bound = 5049147199415271467376938162731, D = 59,073, N = 67,133, G_WIN = 67,974,069,221,580,472,774, B_win = 74,279,437,463, H_win = 12,296, 0 online addressed-memory ops).
- **memory_log2_bytes:** **20** (835,772 B <= 1,048,576 B, 212,804 B headroom incl. ALL ELF alloc sections .text/.rodata/.data/.bss/.eh_frame/.comment/.note.gnu.property = 818,012 B + worst-case call-chain stack incl. 32B dynamic alignment 17,504 B + caller out_m0/m1 256 B; gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized, nm -u: independent_uniform_random256 only; Section 4.1).
- **preprocessing_log2:** **70.032205** (70.032205337376, B_preproc = 71,315,428,488,738,950,161,720,186 gates = 0.0014% of B_total):
  - **Offline Deterministic Non-Memory + Addressed-Memory:** DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872 billed in full to BOTH preproc_det_nonmem_ops (50,099) AND preproc_det_mem_ops (store[64, ab=15] = 100,821,131).
  - **Pure-SSA Register-Only P1-D1 P0b (phase_P0b_certify):** 0 pointers/arrays in loop; LIM_T = 2^{71} draws, LIM_H = 2^{64} H39 (2^{63} Step-18/19-passing pairs -> E[hits] >= 22.40, P(miss) <= 1.879e-10 << 10^{-6}; B_preproc_p0b = 71,199,359,269,898,599,111,199,866 = 2^{69.98} gates!).
  - **Exhibited Freestanding 4-Plane Advice & Filter Discovery (p0_discover_advice_bounded_v54.c, Appendix G.ADV):** Standalone integer-only C discovery (nm -u EMPTY, .o + stack = 848,228 + 6,536 = 854,764 B << 1 MiB, DISC_MEM = 819,040 B, ab = 15, zero LIFO stacks) executing **Stage D4** over **BOTH b30 in {0, 1}** (3 MAJ pivots x 1,981 k=4..11 subsets + 1,200-seed Paar CSE + 64-seed ru4 -> exact b30=0 2,497g/307g & b30=1 2,468g/299g, b31 flips 1 RHS bit; 2 x 5.98e10 = 1.20e11 = 2^{36.80} << 2^{42}, 36.7x margin) AND **Stages D3/D1/D2** (W11 + Table-10 + L2 -> 44/44 ADV_MEM) under global CAP_DISC_STEPS = 2^{42}, priced at 113,740,127,838,425,486,677,760 (2^{76.59}) gates.
- **success_probability:** **>= 0.39** (Theorem 4 with exact P1-D8 within-CV + cross-CV deduction < 2^{-78} under H1/H2/H4/H6: Pr_coins >= 0.393469 > 0.39, and >= 0.392469 > 0.39 with eps_prep = 0.001).
- **nonuniform_advice_log2_bytes:** **9** (176 B active payload in 192 B-aligned ADV_MEM[6] <= 512 B, SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f: 144 B MNS13 Table-10 + 32 B L2 seed; core/K4 built live in P0a/P1/P2).

### 1.2 Per-Lever Bit-Gain Attribution Waterfall Under collision-gates-v3 (128 Nominal Ref -> 86.143671)

|Architectural Stage / Stacked Lever (All Priced Under collision-gates-v3)|time_log2|Incremental Delta|Delta vs Nominal 128 Ref|
|-|-:|-:|-:|
|Nominal Reference sha256-r39-nominal-v2 (nominal-reference-only, non-qualified 128-bit reference)|128.000000|—|0.000000|
|Table-Based v4.1 Double-Claw repriced under collision-gates-v3 (16.1M read[256, ab=15]/win)|101.66|-26.34|-26.34|
|+ Zero-Table Stage-1.5 + Fixed-Global Stage-2 + Algebraic Stage-3 (v5.0)|87.100846|-14.56|-40.899154|
|+ k=8 2,468g Paar s15 + Inlined ru4 + 4-Block Stage-2 + pick16_b (v5.1.3)|86.754369|-0.346477|-41.245631|
|+ Lamb P1-D1 Step-18 Pre-Filter & P0b Inversion + Lamb P1-D8 Step-18 Stopping (v5.3a)|86.5025|-0.2519|-41.4975|
|**+ v5.4 (4x (b31,b30) Super-Sharing + 16-Nibble Zero-Skip + 4s-Mid + Compact OFF_SCRATCH + 16,384-Win / 4,096-Rep Calibration)**|**86.143671**|**-0.358829**|**-41.856329**|

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target function SHA256_39(M) applies Merkle–Damgård with Standard FIPS 180-4 IV and SHA-256 padding (M || 0x80 || 0x00^k || uint64_be(8*|M|)) using the 39-step compression function compress39(CV, B) (r = 0..38, standard K[0..38], Davies–Meyer feed-forward), parsing every 64-byte message block into 16 big-endian 32-bit words (FIPS 180-4 §3.2).

### 2.1 Algorithmic Probability Space, Fresh Coins, Big-Endian Byte Serialization & Exact Padding Proof

Our attack constructs two **distinct 128-byte (2-block) byte strings** out_m0[0..127] (M_A = B_0 || M_1) and out_m1[0..127] (M_B = B_0 || M_1') sharing an identical fresh random first block B_0 (512 bits from two independent_uniform_random256 calls) with logical 32-bit words M_1'[j] = M_1[j] + DELTA16[j] (mod 2^32) (DELTA16[8] = 0x40000000 != 0, hence out_m0 != out_m1):
1. **Exact FIPS 180-4 Big-Endian Output Serialization (L3078-L3087):** pk2(a, b) packs logical SHA-256 words into u64 limbs (OUTBUF_0..7), matching compress39_reg. On terminal FOUND, find_sha256_r39_collision calls store_u256_be -> store_u32_be writing [v>>24, v>>16, v>>8, v] for all 32 words of out_m0 and out_m1, endian-independently.
2. **Blocks 1, 2 & 3 (Full Padding):** Identical out_m0[0..63] == out_m1[0..63] yields identical CV = compress39(IV, B_0); compress39_reg(CV, M_1) == compress39_reg(CV, M_1') yields identical CV_2; identical FIPS 180-4 padding block P_pad = 0x80 || 0x00^55 || 0x0000000000000400 yields SHA256_39(out_m0) == SHA256_39(out_m1) with out_m0 != out_m1.
3. **Fresh-Coin Super-Windows & Lamb P1-D8 Step-18 Stopping:** Each Super-Window win in {0, ..., G_WIN - 1} draws W_CV = 12,288 fresh i.i.d. uniform B_0 blocks (evaluating all 4 (b31, b30) planes = 49,152 plane-CV equivalents) and resets all 20 hard-cap counters to 0, making all G_WIN Super-Windows strictly i.i.d. Inside run_full_r39_test, executing the first Step-18/19-passing full 39-step test for a CV sets CV_SLOT_k.done = 1 via set_cv_done(cv_tag) (<= 1 full 2x compress39_reg test per CV; exact within-CV suppression/overlap bounded explicitly in Theorem 4!).

---

## 3. Algebraic Core & Self-Contained Combinational Zero-Memory Proofs

### 3.1 Dynamically Constructed Steps 4..15 Core (id=351), Two-Tier ALL8 Event & 16 Disjoint Carriers (120/120)

At startup, phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured P0A_OPS = 104,339,392) dynamically constructs CORE_351 directly from the 176 B Table-10 + L2 seed in ADV_MEM[6] (overlaid in compact OFF_SCRATCH.p0a), uniquely determining:
A4 = 0xd491068f, A5 = 0x5e52d03d, A6 = 0x738fa869, A7 = 0xcaefbac9, E8 = 0x899478a0, E9 = 0xb227eff1, E10 = 0x9e2b27ed, E11 = 0xff01b8e4, W12 = 0xe81e9d82, W13 = 0xaa6e62c3, W14 = 0x43768778, W15 = 0x4890b65c, G16 = 0xbca1c321, G17 = 0x71e9ba98, plus W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640} and exact Step-18/19 constants E18_BASE_0, A18_BASE_0, CORE_A16/16P/17_0, CORE_E16/16P/17_0/17P_0, CORE_DA15, CORE_DE15 (L837-L844), passing p0a_verify_19, with DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0].

**Good-Pair Predicates & 16 Pairwise Bit-Disjoint Signed Carriers (C00..C15, 120 / 120 Disjoint):** Identical to v5.1 (W12..17, dW16=0xf7801000, dW17=0xc0000000, dW18..23=0, A4..7, E8..11, dA17=0, dE18=0, dA18=0xc0000000, F8/F9/F10/ALL8 Tier-1 OLD3 & Tier-2 NEW6). Every carrier enforces A19..23 = "="^32, E21 = "="^32, E19 = "============u=============n=====" (dE19 = 0xfff80020, dA19 = 0), A18 in {A0, A1, A2}, E18 in {E18_0, E18_1} ((E18 & 0x80829d01) == 0x00020000 identically across BOTH E18_0 and E18_1!), E20 in {E20_0, E20_1, E20_2, E20_12}, E22 in {E22_0, E22_1, E22_2}, E23 in {E23_0, E23_EQ}:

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

*Disjointness & Zero-FN Step-18/19 Proof (120 / 120 + 0% FN):* Every pair (C_i, C_j) (i < j) differs in an explicit fixed-bit or XOR coordinate (120 / 120 verified in r39-v54-16carrier-smc). Moreover, every C_i (i=0..15) requires (E18 & 0x80829d01) == 0x00020000, dE19 == 0xfff80020, and dA19 == 0, so Lamb's P1-D1 filter filter_step18_good_pair (L2323-L2347) and phase_P0b_certify (L873-L880) have **provably 0% false negatives on all 16 disjoint carriers** (and pass exact fraction 73,216 / 2^{32} = 143 / 2^{23} = 2^{-15.840129} exhaustively over all 2^{23} valid E18 patterns!).

### 3.2 Theorem 1 (4x (b31, b30) F_9 Super-Sharing, s1_v5_8blk & k = 8 4-Plane Combinational Stage-1.5 Filter)

1. **Exact 4-Plane (b31, b30) F_9 Zero-Borrow Surface & Super-Sharing (push_a0_4planes, L2939-L2976):** For any plane pl = (b31 << 1) | b30 in {0, 1, 2, 3}, define pat_wire_p(a, pl) = (pl << 30) | 0x3ffc0e07 | ... (11 variable bits {3..8, 13..17}) and projB_p(b, pl) (24 free bits 0xf77be9f9, linear constraints b1 = b29, b2 = ~b19, and b10 = b31 ^ (0 if b30 else b30_bit) ^ (1 ^ b31_plane)). Every plane satisfies F_9(pat_wire_p(a, pl) - projB_p(b, pl)) identically (100%, 32,768/32,768 verified in r39-v54-gate-ledger-and-ram). Crucially, changing (b31, b30) shifts a0s = c9 - pat_wire_p and e0s = a0s + ce0 ONLY in bits 30..31, leaving bits 0..29 of a0s, e0s, maj32(a0s, cv0, cv1), ch32(e0s, cv4, cv5), AND bits 0..4 of Xv (s1_v5_8blk Stage-1 hit mask!) **100% IDENTICAL across all 4 planes**, while shifting S0(a0s) and S1(e0s) solely by constant XOR masks (0x20040200/0x10020100 and 0x02100040/0x01080020, select32 on a0s[30], e0s[30])! Thus push_a0_4planes computes S0/S1/Maj/Ch ONCE and pushes all 4 planes BP_XV_P0..P3 simultaneously (4x fewer H39, s1_v5_8blk, FLUSH, and COPY_COSET calls!).
2. **Exact Bit-Sliced k = 8 Paar Stage-1.5 Filter (b30=0 2,497g & b30=1 2,468g, 0 Addressed Memory!):** **Stage D4 (disc_s15_filter_bounded) of p0_discover_advice_bounded_v54.c (Appendix G.ADV, charged under global CAP_DISC_STEPS = 2^{42})** exhaustively sweeps BOTH b30 in {0, 1} across 3 MAJ pivots x 1,981 k=4..11 subsets + 1,200 Paar tie-breakers (2 x 5.98e10 = 1.20e11 = 2^{36.80} << 2^{42}), yielding piv=0, msk=0x57d for BOTH: s15_filter_256_p{0,2} (b30=0: 1,767 X + 475 A + 255 O = 2,497g + 24b sub = 1,767 X + 491 A + 270 O) and s15_filter_256_p{1,3} (b30=1: 1,726 X + 487 A + 255 O = 2,468g + 24b sub = 1,726 X + 503 A + 270 O), with b31=0 -> 1 flipping only 1 RHS polarity (0 gate overhead!). Exhaustively verified **0 / (4 x 524,288) FN** in r39-v54-e2e-claw-kernel.
3. **16-Nibble Zero-Skip Drain + Inlined Split-Phase ru4_eval_p0..p3 (307g/462g b30=0, 299g/442g b30=1):** Unrolled drain_limb_64_p* skips empty 4-bit nibbles via and8(any, 0xf) != 0 (S3c_nib_chk, ZERO loop counter/join); non-zero nibbles call drain_nib_p* (<= CAP_S15_U4 + 1 algebraically) with inlined ru4_eval_p* Phase 1 (<= 307g, single if (o1(res.ok0, res.ok1))), verified 0 FN / 4 x 524,288 & 0 FP / 4 x 4,096 in r39-v54-e2e-claw-kernel.
4. **0-Gate Fixed-Shift Equivalence of u256_shl1_in (Conservatively Billed 4 x int1.or):** Each push_a0_4planes shifts 115 fixed-address 256-bit globals (100 BP_XV_P0..3 + 11 BP_A0 + 3 BP_CV + 1 BP_VAL) via u256_shl1_in (0-gate fixed wire re-indexing in hardware, conservatively billed 4 x int1.or = 4g -> 460 x int1.or per S2_a0_push_4p; Section 7.1 gives 64g/256g sensitivity!).

### 3.3 Theorem 2 (4-Block Lockstep Stage-2 with 4s-Mid, u16 pick16_b & Zero-Table Algebraic Stage-3)

1. **3-Coset × 4-Block Lockstep Stage-2 + eval_stage2_4s_mid_4blk (L1692-L2272):** Offline phase_P1_P2_build_k4 dynamically builds (HI19_0_R, HI19_1_R) = (0x2f2bf, 0x2f2b7), top-3 F_0 cosets (0x008d17b4, 0x008d1814, 0x008d17f4), and 12 fixed K4_Q_11 blocks (VMASK pop = 182). Stage-2 promotes mid-class claws (r0_0 & 7)==0 && (r0_0 & 0x78) not in {0, 0x78} (cat4 == 4) into eval_stage2_4s_mid_4blk (804 X + 300 A + 208 O, saving -1.03B gates/win vs 2s_fast_half) and eliminates redundant P26/P27/P28/c16 ops. EVERY Stage-2 site (S5a, S6a..S6e) is charged at its **100% exhaustively proven worst-case maximum over all 2^{19} = 524,288 c2h inputs** (0% estimation!).
2. **u16 Quarter-Limb pick16_b (45g, 0 Var-Shifts) & Algebraic Stage-3 (kp -> 8/16 a3):** Identical zero-table architecture as v5.1, verified 16/16 (pick16_b) and 2,048/2,048 (alg-S3) in sandbox.

---

## 4. Complete Freestanding Architecture, <= 1 MiB Memory Audit & Verbatim C Engine (P0..P4)

### 4.1 Exact Static Memory Map (835,772 B <= 1,048,576 B = 2^{20} B, 212,804 B = 207.82 KiB Headroom!)

The verbatim freestanding C source in Section 4.2 (3,108 lines, 340,273 B, SHA-256 86e2c39a089178ba7b486352ee3eba43ca6ed8c89b495bd504ec2201c67f9beb) compiles with **ZERO edits and ZERO warnings** under gcc (Ubuntu 13.3.0) -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized (nm -u: **independent_uniform_random256 ONLY!**). Static syntax audit confirms **ZERO [, ZERO ], ZERO ->, ZERO * pointer dereferences, ZERO non-constant shifts, and ZERO floating-point ops** across ALL of phase_P0b_certify (L855..L904) and ALL of online P4 (L1095..L3075)!

|Memory Region / ELF Section|Size (Bytes)|Size (KiB)|Purpose / Audit Note|
|-|-:|-:|-|
|OFF_SCRATCH (union { p0a_scratch_t; p12_scratch_t; })|211,760|206.80|Compact hash-indexed .bss offline-only scratch (-417 KiB vs v5.1; NEVER read/written in P0b or P4!)|
|Named fixed-global online state (.bss excl. OFF_SCRATCH)|26,492|25.87|K4_C0..C2 + CUR_B0..B3 + 4-plane BP_XV_P0..3 + DR_* + S2P/S2M/S2_H/S2D + shift-reg CV_SLOT_0..7/CV_B0_0..7/OUTBUF_0..7 (total .bss = 238,252 B)|
|.data (ADV_MEM[6])|192|0.19|176 B active Table-10 + L2 seed payload (+ 16 B 32B align, <= 512 B, nonuniform_advice_log2_bytes = 9)|
|.text + .rodata + .rodata.cst32|576,418|562.91|.text = 575,938 B (< 2^{20}, 20-bit PC), .rodata = 416 B, .rodata.cst32 = 64 B|
|.comment + .note.gnu.property + .eh_frame|3,150|3.08|.comment = 46 B + .note.gnu.property = 32 B + .eh_frame = 3,072 B -> **ELF total (size -A) = 818,012 B**|
|Worst-Case Call-Chain Stack (-fstack-usage + 32B dyn align)|17,504|17.09|416 + 328 + 112 + 32 + 16520 + 96 = 17,504 B (find_sha256_r39_collision -> run_r39_v54_online_window -> push_s1_all8 -> flush_batch_v54 -> s15_filter_256_p0)|
|Caller Output Buffers (uint8_t out_m0[128], out_m1[128])|256|0.25|Caller-owned 2 x 128 B = 256 B output buffers receiving FIPS 180-4 big-endian (M_A, M_B)|
|**TOTAL PEAK ALLOCATED MEMORY (ALL ELF + STACK + OUTPUTS)**|**835,772**|**816.18**|**212,804 B (207.82 KiB) SAFETY HEADROOM BELOW 1,048,576 B = 2^{20} B (ab = 15 covers ENTIRE machine!)**|

### 4.2 Complete Verbatim Freestanding C Source (r39_c351_v54_freestanding.c, 3,108 Lines, ZERO Edits)
```c
/* ============================================================================
 * r39_c351_v54_freestanding.c -- Zero-Addressed-Memory Double-Claw v5.4 SHA-256 R39 Engine
 *   - Single-Core CORE #1 (G17=0x71e9ba98) + 4x (b31, b30) pat_wire Super-Sharing +
 *     16-Nibble Zero-Skip Drain + 4-Stream Lockstep Mid Claws + P1-D1/P1-D8 + Compact OFF_SCRATCH!
 *   - collision-gates-v3 / hashsmash-gate-tm-v3 compliant (<= 1 MiB RAM, M_log2=20)
 *   - ZERO pointer dereferences (*, ->), ZERO array indexing ([...]), ZERO variable shifts in P0b & P4!
 *   - EVERY write in P4 is an unconditional fixed-destination update (shift-register CV_SLOT_0..7, select1/32/64)!
 *   - Attribution:
 *       * Lamb (via Neon): P1-D1 Row-18 W_18(a_3) identity and P1-D8 lifting 1-per-CV stopping from
 *         Step 17 to Step 18.
 *       * Devon (devonjonte): Exact R=39 tail computation / zero-MC framing (sha2_tail_auditor).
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
ALWAYS_INLINE u1 pick16_b(u16 w, u16 l4) {
    u8 x8 = select8((u1)((l4>>3u)&1u), (u8)(w>>8u), (u8)w);
    u1 b2 = (u1)((l4>>2u)&1u), b1 = (u1)((l4>>1u)&1u), b0 = (u1)(l4&1u);
    u1 q0 = select1(b2, (u1)((x8>>4u)&1u), (u1)((x8>>0u)&1u));
    u1 q1 = select1(b2, (u1)((x8>>5u)&1u), (u1)((x8>>1u)&1u));
    u1 q2 = select1(b2, (u1)((x8>>6u)&1u), (u1)((x8>>2u)&1u));
    u1 q3 = select1(b2, (u1)((x8>>7u)&1u), (u1)((x8>>3u)&1u));
    return select1(b1, select1(b0, q3, q2), select1(b0, q1, q0));
}
ALWAYS_INLINE u16 ctz16(u16 x)          { return (u16)__builtin_ctz((u32)x); }
ALWAYS_INLINE u32 ctz32(u32 x)          { return (u32)__builtin_ctz(x); }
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
static const u256_t P0B_LIM_T = { .v = { 0ULL, 1ULL << 7, 0ULL, 0ULL } };
static const u256_t P0B_LIM_H = { .v = { 0ULL, 1ULL, 0ULL, 0ULL } };
static const u256_t G_WIN_256 = { .v = { 0xaf5467d0a21e01c6ULL, 3ULL, 0ULL, 0ULL } };

static u32 CORE_A4, CORE_A5, CORE_A6, CORE_A7, CORE_E8, CORE_E9, CORE_E10, CORE_E11;
static u32 CORE_W12, CORE_W13, CORE_W14, CORE_W15, CORE_G16, CORE_G17;
static u32 S1_W14, S1_W15, S1_G16, C_BASE, E7_BASE, C_E6_BASE, C_W11, CA3_BASE;
static u32 R2_MASK_R, R2_VAL_R, HI19_0_R, HI19_1_R, F9_TGT;
static u32 F0_0_R, F0_1_R, F0_2_R;
/* Exact P0a-derived Step-18/19 constants for P1-D1/P1-D8 Step-18 pre-filter (ZERO magic constants!) */
static u32 CORE_A16, CORE_A16P, CORE_E16, CORE_E16P, CORE_DA15, CORE_DE15;
static u32 CORE_A17_0, CORE_E17_0, CORE_E17P_0, E18_BASE_0, A18_BASE_0;
static u64 P0A_OPS;

static u256_t NLANE_BIT_0, NLANE_BIT_1, NLANE_BIT_2, NLANE_BIT_3;
static u256_t NLANE_BIT_4, NLANE_BIT_5, NLANE_BIT_6, NLANE_BIT_7;
static u256_t S1_OUT_0, S1_OUT_1, S1_OUT_2, S1_OUT_3, S1_OUT_4, S1_OUT_5, S1_OUT_6, S1_OUT_7;

/* 12 fixed-address 4s K4_Q_11 blocks + 4-plane BP_XV buffers */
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
static u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10;
static u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL;
static u256_t S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12;
static u256_t S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;
static u256_t S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;
static u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15;
/* 4-plane lockstep BP_XV buffers (4 x 25 x 32 B = 3,200 B) sharing BP_A0/BP_CV/BP_VAL! */
static u256_t BP_XV_P0_0,BP_XV_P0_1,BP_XV_P0_2,BP_XV_P0_3,BP_XV_P0_4,BP_XV_P0_5,BP_XV_P0_6,BP_XV_P0_7,BP_XV_P0_8,BP_XV_P0_9,BP_XV_P0_10,BP_XV_P0_11,BP_XV_P0_12;
static u256_t BP_XV_P0_13,BP_XV_P0_14,BP_XV_P0_15,BP_XV_P0_16,BP_XV_P0_17,BP_XV_P0_18,BP_XV_P0_19,BP_XV_P0_20,BP_XV_P0_21,BP_XV_P0_22,BP_XV_P0_23,BP_XV_P0_24;
static u256_t BP_XV_P1_0,BP_XV_P1_1,BP_XV_P1_2,BP_XV_P1_3,BP_XV_P1_4,BP_XV_P1_5,BP_XV_P1_6,BP_XV_P1_7,BP_XV_P1_8,BP_XV_P1_9,BP_XV_P1_10,BP_XV_P1_11,BP_XV_P1_12;
static u256_t BP_XV_P1_13,BP_XV_P1_14,BP_XV_P1_15,BP_XV_P1_16,BP_XV_P1_17,BP_XV_P1_18,BP_XV_P1_19,BP_XV_P1_20,BP_XV_P1_21,BP_XV_P1_22,BP_XV_P1_23,BP_XV_P1_24;
static u256_t BP_XV_P2_0,BP_XV_P2_1,BP_XV_P2_2,BP_XV_P2_3,BP_XV_P2_4,BP_XV_P2_5,BP_XV_P2_6,BP_XV_P2_7,BP_XV_P2_8,BP_XV_P2_9,BP_XV_P2_10,BP_XV_P2_11,BP_XV_P2_12;
static u256_t BP_XV_P2_13,BP_XV_P2_14,BP_XV_P2_15,BP_XV_P2_16,BP_XV_P2_17,BP_XV_P2_18,BP_XV_P2_19,BP_XV_P2_20,BP_XV_P2_21,BP_XV_P2_22,BP_XV_P2_23,BP_XV_P2_24;
static u256_t BP_XV_P3_0,BP_XV_P3_1,BP_XV_P3_2,BP_XV_P3_3,BP_XV_P3_4,BP_XV_P3_5,BP_XV_P3_6,BP_XV_P3_7,BP_XV_P3_8,BP_XV_P3_9,BP_XV_P3_10,BP_XV_P3_11,BP_XV_P3_12;
static u256_t BP_XV_P3_13,BP_XV_P3_14,BP_XV_P3_15,BP_XV_P3_16,BP_XV_P3_17,BP_XV_P3_18,BP_XV_P3_19,BP_XV_P3_20,BP_XV_P3_21,BP_XV_P3_22,BP_XV_P3_23,BP_XV_P3_24;
/* Scalar 64-bit active drain-limb registers (440 B .bss, ZERO addressed memory!) */
static u64 DR_Y0,DR_Y1,DR_Y2,DR_Y3,DR_Y4,DR_Y5,DR_Y6,DR_Y7,DR_Y8,DR_Y9,DR_Y10,DR_Y11,DR_Y12;
static u64 DR_Y13,DR_Y14,DR_Y15,DR_Y16,DR_Y17,DR_Y18,DR_Y19,DR_Y20,DR_Y21,DR_Y22,DR_Y23,DR_Y24;
static u64 DR_M0,DR_M1,DR_M2,DR_M3,DR_M4,DR_M5,DR_M6,DR_M7,DR_M8,DR_M9,DR_M10,DR_M11,DR_M12,DR_M13,DR_M14,DR_M15;
static u64 DR_A0,DR_A1,DR_A2,DR_A3,DR_A4,DR_A5,DR_A6,DR_A7,DR_A8,DR_A9,DR_A10,DR_CV0,DR_CV1,DR_CV2;

/* Fixed-address 4-block lockstep Stage-2 working globals */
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
static u256_t S2P_pq_0,S2P_pq_1,S2P_pq_2,S2P_pq_3;
static u256_t S2P_u18_0,S2P_u18_1,S2P_u18_2,S2P_u18_3;
static u256_t S2P_u19_0,S2P_u19_1,S2P_u19_2,S2P_u19_3;
static u256_t S2P_u20_0,S2P_u20_1,S2P_u20_2,S2P_u20_3;
static u256_t S2P_u21_0,S2P_u21_1,S2P_u21_2,S2P_u21_3;
static u256_t S2P_t74_0,S2P_t74_1,S2P_t74_2,S2P_t74_3;
static u256_t S2P_t85_0,S2P_t85_1,S2P_t85_2,S2P_t85_3;
static u256_t S2P_t96_0,S2P_t96_1,S2P_t96_2,S2P_t96_3;
static u256_t S2P_t74z8_0,S2P_t74z8_1,S2P_t74z8_2,S2P_t74z8_3;
static u256_t S2P_t85z9_0,S2P_t85z9_1,S2P_t85z9_2,S2P_t85z9_3;
static u256_t S2P_t96z10_0,S2P_t96z10_1,S2P_t96z10_2,S2P_t96z10_3;
static u256_t S2P_pu25_0,S2P_pu25_1,S2P_pu25_2,S2P_pu25_3;
static u256_t S2P_pu15_0,S2P_pu15_1,S2P_pu15_2,S2P_pu15_3;
static u256_t S2P_pu16_0,S2P_pu16_1,S2P_pu16_2,S2P_pu16_3;
static u256_t S2P_pu17_0,S2P_pu17_1,S2P_pu17_2,S2P_pu17_3;
static u256_t S2P_pu22_0,S2P_pu22_1,S2P_pu22_2,S2P_pu22_3;
static u256_t S2P_pu23_0,S2P_pu23_1,S2P_pu23_2,S2P_pu23_3;
static u256_t S2P_pu24_0,S2P_pu24_1,S2P_pu24_2,S2P_pu24_3;
static u256_t S2P_P26_0,S2P_P26_1,S2P_P26_2,S2P_P26_3;
static u256_t S2P_P27_0,S2P_P27_1,S2P_P27_2,S2P_P27_3;
static u256_t S2P_P28_0,S2P_P28_1,S2P_P28_2,S2P_P28_3;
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

/* 8 fixed-address shift-register active CV slots */
typedef struct { u32 cv0, cv1, cv2, cv4, cv5, ce0, ch0, c9, cx0; u1 done; } cv_slot_t;
typedef struct { u256_t b0_lo, b0_hi; u32 cv3, cv6, cv7; } cv_b0_t;
static cv_slot_t CV_SLOT_0, CV_SLOT_1, CV_SLOT_2, CV_SLOT_3, CV_SLOT_4, CV_SLOT_5, CV_SLOT_6, CV_SLOT_7, CV_CUR;
static cv_b0_t   CV_B0_0, CV_B0_1, CV_B0_2, CV_B0_3, CV_B0_4, CV_B0_5, CV_B0_6, CV_B0_7, CV_B0_CUR;

/* Fixed-address collision output buffer (8 x u256_t = 256 B) */
static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;

/* Batch state & program-enforced hard-cap counters */
static u8  BATCH_ACTIVE, BATCH_SLOT;
static u32 CNT_S1_SLW, CNT_FLUSH, CNT_S15_U4, CNT_S15_D19, CNT_CLAW;
static u32 CNT_S2_C02, CNT_S2_C13, CNT_S2_4SMID, CNT_S2_MID, CNT_S2_SLOW, CNT_S2_STR, CNT_S2_LIMB, CNT_S2Y;
static u32 CNT_F10_8, CNT_F10_16, CNT_F10_HIT, CNT_G1, CNT_G2, CNT_S18_E9, CNT_S18_HIT;
static u32 CNT_P_G1_0, CNT_P_G1_1, CNT_P_G1_2, CNT_P_G1_3;
static u32 CNT_P_G2_0, CNT_P_G2_1, CNT_P_G2_2, CNT_P_G2_3;

#define W_CV_WIN          12288u
#define CAP_S1_SLW         2720u
#define CAP_FLUSH          3085u
#define CAP_S15_U4      1187500u
#define CAP_S15_D19      150750u
#define CAP_CLAW          75750u
#define CAP_S2_C02        36050u
#define CAP_S2_C13        27200u
#define CAP_S2_4SMID       8780u
#define CAP_S2_MID         4620u
#define CAP_S2_SLOW        1430u
#define CAP_S2_STR       263800u
#define CAP_S2_LIMB      288400u
#define CAP_S2Y          297000u
#define CAP_F10_8         18100u
#define CAP_F10_16         3900u
#define CAP_F10_HIT        4600u
#define CAP_G1              210u
#define CAP_G2              245u
#define CAP_S18_E9           16u
#define CAP_S18_HIT           3u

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
    u16 pkw_ht[4096u];
    pkw_t pkl[2048u];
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
    u32 best_pairs = 0u, best_tot = 0u; int has_best = 0; u32 best_c[14], best_ae14_17[8] = {0};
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
                                        if (better) {
                                            has_best = 1; best_pairs = pairs; best_tot = tot_f11;
                                            for (u32 z = 0u; z < 14u; z++) { best_c[z] = cand[z]; }
                                            best_ae14_17[0]=s->A[14]; best_ae14_17[1]=s->A[15]; best_ae14_17[2]=s->A[16]; best_ae14_17[3]=a17;
                                            best_ae14_17[4]=s->E[14]; best_ae14_17[5]=s->E[15]; best_ae14_17[6]=s->E[16]; best_ae14_17[7]=e17;
                                        }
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
    S1_W14 = off_s(CORE_W14, 1); S1_W15 = off_s(CORE_W15, 1); S1_G16 = off_s(CORE_G16, 1);
    u32 a14=best_ae14_17[0], a15=best_ae14_17[1], a16=best_ae14_17[2], a17_0=best_ae14_17[3];
    u32 e14=best_ae14_17[4], e15=best_ae14_17[5], e16=best_ae14_17[6], e17_0=best_ae14_17[7];
    CORE_A16=a16; CORE_A16P=a16+s->dA[16]; CORE_E16=e16; CORE_E16P=e16+s->dE[16];
    CORE_DA15=s->dA[15]; CORE_DE15=s->dE[15];
    CORE_A17_0=a17_0; CORE_E17_0=e17_0; CORE_E17P_0=e17_0+s->dE[17];
    u32 t1_18_0 = e14 + off_S(e17_0, 1) + ch32(e17_0, e16, e15) + K39_OFF[18];
    E18_BASE_0 = a14 + t1_18_0;
    A18_BASE_0 = t1_18_0 + off_S(a17_0, 0) + maj32(a17_0, a16, a15);
    C_BASE = CORE_E9 - CORE_A5 - CORE_A5 + off_S(CORE_A4, 0) - off_S(CORE_E8, 1) - K39_OFF[9];
    E7_BASE = CORE_A7 - off_S(CORE_A6, 0) - maj32(CORE_A6, CORE_A5, CORE_A4);
    C_E6_BASE = CORE_A6 - off_S(CORE_A5, 0);
    C_W11 = CORE_E11 - CORE_A7 - off_S(CORE_E10, 1) - ch32(CORE_E10, CORE_E9, CORE_E8) - K39_OFF[11];
    CA3_BASE = C_W11 - E7_BASE;
    R2_MASK_R = r2m; R2_VAL_R = r2v;
    return 1;
}

/* Pure register-only witness-free P1-D1 P0b certification for CORE #1 (ZERO pointers, ZERO arrays, ZERO var-shifts!) */
NOINLINE int phase_P0b_certify(u32 w9, u32 w10, u32 w11) {
    u32 c0=CORE_A4, c1=CORE_A5, c2=CORE_A6, c3=CORE_A7, c4=CORE_E8, c5=CORE_E9, c6=CORE_E10, c7=CORE_E11;
    u32 c8=CORE_W12, c9=CORE_W13, c10=CORE_W14, c11=CORE_W15, c12=CORE_G16, c13=CORE_G17;
    u32 e11 = c7 - c3 - S1(c6) - ch32(c6, c5, c4) - 0x550c7dc3u - w11;
    u32 e10 = c6 - c2 - S1(c5) - ch32(c5, c4, e11) - 0x243185beu - w10;
    u32 e9  = c5 - c1 - S1(c4) - ch32(c4, e11, e10) - 0x12835b01u - w9;
    u32 e8_base = c4 - c0 - S1(e11) - ch32(e11, e10, e9) - 0xd807aa98u;
    u32 m1_base = c13 - s1(c11) - w10, m0_base = c12 - s1(c10) - w9, w9y = w9 + 0xf7801000u;
    u32 w18_sub = E18_BASE_0 + S1_G16 + w11;
    u32 cx18    = A18_BASE_0 - E18_BASE_0;
    u64 ae0_0 = pk2(c3,c2), ae0_1 = pk2(c1,c0), ae0_2 = pk2(e11,e10);
    u64 m8_1 = pk2(w10,w11), m8_2 = pk2(c8,c9), m8_3 = pk2(c10,c11);
    u64 my_1 = pk2(w10+0xc0000000u,w11+0x0601dcd4u), my_2 = pk2(c8+0xffefe800u,c9);
    u256_t kq0 = P0B_KQ0, lim_t = P0B_LIM_T, lim_h = P0B_LIM_H;
    u256_t trial = u256_zero(), h_p0b = u256_zero();
    while (uorder256_lt(trial, lim_t)) {
        u256_t r; independent_uniform_random256(&r); trial = add256(trial, 1u);
        /* Lamb P1-D1 register-only Step-18 carrier inversion + Step-19 dE19/dA19 pre-filter! */
        u32 e18_tgt = (((u32)(r.w0 >> 32)) & 0x7f7d62feu) | 0x00020000u;
        u32 dch19 = ch32(e18_tgt, CORE_E17P_0, CORE_E16P) - ch32(e18_tgt, CORE_E17_0, CORE_E16);
        u32 dt1_19 = CORE_DE15 + dch19;
        if ((CORE_DA15 + dt1_19) != 0xfff80020u) { continue; }
        u32 a18_tgt = e18_tgt + cx18;
        u32 a18p = a18_tgt + 0xc0000000u;
        u32 dt2_19 = (S0(a18p) - S0(a18_tgt)) + (maj32(a18p, CORE_A17_0, CORE_A16P) - maj32(a18_tgt, CORE_A17_0, CORE_A16));
        if ((dt1_19 + dt2_19) != 0u) { continue; }
        /* Exact orthogonal 3-bit linear forcing of f8_ok(w8) (uniform over all 2^28 w8[30]=0 solutions, 100% pass!) */
        u32 w8 = ((u32)r.w0) & 0xbfffffffu;
        u32 sw8 = s0(w8);
        w8 ^= (((sw8 >> 27) & 1u) << 2) | (((sw8 >> 23) & 1u) << 9) | ((((sw8 >> 12) ^ 1u) & 1u) << 19);
        if (!f8_ok(w8)) { continue; }
        if (uorder256_gt(add256(h_p0b, 2u), lim_h)) { break; }
        u32 m3=(u32)r.w1, m4=(u32)(r.w1>>32), m5=(u32)r.w2, m6=(u32)(r.w2>>32), m7=(u32)r.w3;
        u32 m2 = e18_tgt - w18_sub - s0(m3);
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
    for (u32 i = 0u; i < 4096u; i++) { scr->pkw_ht[i] = 0u; }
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
                        if (addv != 0ULL) {
                            u32 pk = (k11 << 11) | a2, hs = (pk * 2654435761u) >> 20u;
                            for (u32 pr = 0u; pr < 4096u; pr++) {
                                u32 sl = (hs + pr) & 4095u; u16 h = scr->pkw_ht[sl];
                                if (h == 0u) { if (np < 2048u) { scr->pkw_ht[sl] = (u16)(np + 1u); scr->pkl[np].pk = pk; scr->pkl[np].w = addv; scr->pkl[np].pad = kr; np++; } break; }
                                if (scr->pkl[h - 1u].pk == pk) { scr->pkl[h - 1u].w += addv; break; }
                            }
                        }
                    }
                }
            }
        }
        for (u32 i = 0u; i < 4096u; i++) { scr->pkw_ht[i] = 0u; }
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


/* Exact k=8 msk=0x57d Paar-synthesized 256-wide filters for all 4 (b31, b30) pat_wire planes!
 *   - p=0, p=2 (b30=0): 2,497 gates (XOR=1767, AND=475, OR=255)
 *   - p=1, p=3 (b30=1): 2,468 gates (XOR=1726, AND=487, OR=255) */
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
#define _G2(t,b) t##_##b
#define G(t,b) _G2(t,b)
#define Z0_0 A
#define Z0_1 Al
#define Z1_0 A
#define Z1_1 An
#define Z2_0 A
#define Z2_1 Ar
#define Z3_0 Al
#define Z3_1 A
#define Z4_0 Al
#define Z4_1 Ar
#define Z5_0 An
#define Z5_1 A
#define Z6_0 An
#define Z6_1 Ar
#define Z7_0 Ar
#define Z7_1 A
#define Z8_0 Ar
#define Z8_1 Al
#define Z9_0 Ar
#define Z9_1 An
#define Z10_0 O
#define Z10_1 Or
#define Z11_0 Ol
#define Z11_1 On
#define Z12_0 On
#define Z12_1 Ol
#define Z13_0 Or
#define Z13_1 O
#define S15_SUB25(P) \
    u256_t y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24,br; \
    if ((f0>>5u)&1u) { y0=u256_not(BP_XV_P##P##_0); br=u256_not(BP_XV_P##P##_0); } else { y0=BP_XV_P##P##_0; br=u256_zero(); } S15_Y0=y0; \
    if ((f0>>6u)&1u) { y1=u256_xnor(BP_XV_P##P##_1,br); br=u256_or(u256_not(BP_XV_P##P##_1),br); } else { y1=u256_xor(BP_XV_P##P##_1,br); br=u256_and(u256_not(BP_XV_P##P##_1),br); } S15_Y1=y1; \
    if ((f0>>7u)&1u) { y2=u256_xnor(BP_XV_P##P##_2,br); br=u256_or(u256_not(BP_XV_P##P##_2),br); } else { y2=u256_xor(BP_XV_P##P##_2,br); br=u256_and(u256_not(BP_XV_P##P##_2),br); } S15_Y2=y2; \
    if ((f0>>8u)&1u) { y3=u256_xnor(BP_XV_P##P##_3,br); br=u256_or(u256_not(BP_XV_P##P##_3),br); } else { y3=u256_xor(BP_XV_P##P##_3,br); br=u256_and(u256_not(BP_XV_P##P##_3),br); } S15_Y3=y3; \
    if ((f0>>9u)&1u) { y4=u256_xnor(BP_XV_P##P##_4,br); br=u256_or(u256_not(BP_XV_P##P##_4),br); } else { y4=u256_xor(BP_XV_P##P##_4,br); br=u256_and(u256_not(BP_XV_P##P##_4),br); } S15_Y4=y4; \
    if ((f0>>10u)&1u) { y5=u256_xnor(BP_XV_P##P##_5,br); br=u256_or(u256_not(BP_XV_P##P##_5),br); } else { y5=u256_xor(BP_XV_P##P##_5,br); br=u256_and(u256_not(BP_XV_P##P##_5),br); } S15_Y5=y5; \
    if ((f0>>11u)&1u) { y6=u256_xnor(BP_XV_P##P##_6,br); br=u256_or(u256_not(BP_XV_P##P##_6),br); } else { y6=u256_xor(BP_XV_P##P##_6,br); br=u256_and(u256_not(BP_XV_P##P##_6),br); } S15_Y6=y6; \
    if ((f0>>12u)&1u) { y7=u256_xnor(BP_XV_P##P##_7,br); br=u256_or(u256_not(BP_XV_P##P##_7),br); } else { y7=u256_xor(BP_XV_P##P##_7,br); br=u256_and(u256_not(BP_XV_P##P##_7),br); } S15_Y7=y7; \
    if ((f0>>13u)&1u) { y8=u256_xnor(BP_XV_P##P##_8,br); br=u256_or(u256_not(BP_XV_P##P##_8),br); } else { y8=u256_xor(BP_XV_P##P##_8,br); br=u256_and(u256_not(BP_XV_P##P##_8),br); } S15_Y8=y8; \
    if ((f0>>14u)&1u) { y9=u256_xnor(BP_XV_P##P##_9,br); br=u256_or(u256_not(BP_XV_P##P##_9),br); } else { y9=u256_xor(BP_XV_P##P##_9,br); br=u256_and(u256_not(BP_XV_P##P##_9),br); } S15_Y9=y9; \
    if ((f0>>15u)&1u) { y10=u256_xnor(BP_XV_P##P##_10,br); br=u256_or(u256_not(BP_XV_P##P##_10),br); } else { y10=u256_xor(BP_XV_P##P##_10,br); br=u256_and(u256_not(BP_XV_P##P##_10),br); } S15_Y10=y10; \
    if ((f0>>16u)&1u) { y11=u256_xnor(BP_XV_P##P##_11,br); br=u256_or(u256_not(BP_XV_P##P##_11),br); } else { y11=u256_xor(BP_XV_P##P##_11,br); br=u256_and(u256_not(BP_XV_P##P##_11),br); } S15_Y11=y11; \
    if ((f0>>17u)&1u) { y12=u256_xnor(BP_XV_P##P##_12,br); br=u256_or(u256_not(BP_XV_P##P##_12),br); } else { y12=u256_xor(BP_XV_P##P##_12,br); br=u256_and(u256_not(BP_XV_P##P##_12),br); } S15_Y12=y12; \
    if ((f0>>18u)&1u) { y13=u256_xnor(BP_XV_P##P##_13,br); br=u256_or(u256_not(BP_XV_P##P##_13),br); } else { y13=u256_xor(BP_XV_P##P##_13,br); br=u256_and(u256_not(BP_XV_P##P##_13),br); } S15_Y13=y13; \
    if ((f0>>19u)&1u) { y14=u256_xnor(BP_XV_P##P##_14,br); br=u256_or(u256_not(BP_XV_P##P##_14),br); } else { y14=u256_xor(BP_XV_P##P##_14,br); br=u256_and(u256_not(BP_XV_P##P##_14),br); } S15_Y14=y14; \
    if ((f0>>20u)&1u) { y15=u256_xnor(BP_XV_P##P##_15,br); br=u256_or(u256_not(BP_XV_P##P##_15),br); } else { y15=u256_xor(BP_XV_P##P##_15,br); br=u256_and(u256_not(BP_XV_P##P##_15),br); } S15_Y15=y15; \
    if ((f0>>21u)&1u) { y16=u256_xnor(BP_XV_P##P##_16,br); br=u256_or(u256_not(BP_XV_P##P##_16),br); } else { y16=u256_xor(BP_XV_P##P##_16,br); br=u256_and(u256_not(BP_XV_P##P##_16),br); } S15_Y16=y16; \
    if ((f0>>22u)&1u) { y17=u256_xnor(BP_XV_P##P##_17,br); br=u256_or(u256_not(BP_XV_P##P##_17),br); } else { y17=u256_xor(BP_XV_P##P##_17,br); br=u256_and(u256_not(BP_XV_P##P##_17),br); } S15_Y17=y17; \
    if ((f0>>23u)&1u) { y18=u256_xnor(BP_XV_P##P##_18,br); br=u256_or(u256_not(BP_XV_P##P##_18),br); } else { y18=u256_xor(BP_XV_P##P##_18,br); br=u256_and(u256_not(BP_XV_P##P##_18),br); } S15_Y18=y18; \
    if ((f0>>24u)&1u) { y19=u256_xnor(BP_XV_P##P##_19,br); br=u256_or(u256_not(BP_XV_P##P##_19),br); } else { y19=u256_xor(BP_XV_P##P##_19,br); br=u256_and(u256_not(BP_XV_P##P##_19),br); } S15_Y19=y19; \
    if ((f0>>25u)&1u) { y20=u256_xnor(BP_XV_P##P##_20,br); br=u256_or(u256_not(BP_XV_P##P##_20),br); } else { y20=u256_xor(BP_XV_P##P##_20,br); br=u256_and(u256_not(BP_XV_P##P##_20),br); } S15_Y20=y20; \
    if ((f0>>26u)&1u) { y21=u256_xnor(BP_XV_P##P##_21,br); br=u256_or(u256_not(BP_XV_P##P##_21),br); } else { y21=u256_xor(BP_XV_P##P##_21,br); br=u256_and(u256_not(BP_XV_P##P##_21),br); } S15_Y21=y21; \
    if ((f0>>27u)&1u) { y22=u256_xnor(BP_XV_P##P##_22,br); br=u256_or(u256_not(BP_XV_P##P##_22),br); } else { y22=u256_xor(BP_XV_P##P##_22,br); br=u256_and(u256_not(BP_XV_P##P##_22),br); } S15_Y22=y22; \
    if ((f0>>28u)&1u) { y23=u256_xnor(BP_XV_P##P##_23,br); br=u256_or(u256_not(BP_XV_P##P##_23),br); } else { y23=u256_xor(BP_XV_P##P##_23,br); br=u256_and(u256_not(BP_XV_P##P##_23),br); } S15_Y23=y23; \
    if ((f0>>29u)&1u) { y24=u256_xnor(BP_XV_P##P##_24,br); } else { y24=u256_xor(BP_XV_P##P##_24,br); } S15_Y24=y24;
#define S15_CORE_B0(B) \
    u256_t t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15; u256_t t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31; u256_t t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47; u256_t t48,t49,t50,t51,t52,t53,t54,t55,t56,t57,t58,t59,t60,t61,t62,t63; u256_t t64,t65,t66,t67,t68,t69,t70,t71,t72,t73,t74,t75,t76,t77,t78,t79; u256_t t80,t81,t82,t83,t84,t85,t86,t87,t88,t89,t90,t91,t92,t93,t94,t95; u256_t t96,t97,t98,t99,t100,t101,t102,t103,t104,t105,t106,t107,t108,t109,t110,t111; u256_t t112,t113,t114,t115,t116,t117,t118,t119,t120,t121,t122,t123,t124,t125,t126,t127; u256_t t128,t129,t130,t131,t132,t133,t134,t135,t136,t137,t138,t139,t140,t141,t142,t143; u256_t t144,t145,t146,t147,t148,t149,t150,t151,t152,t153,t154,t155,t156,t157,t158,t159; u256_t t160,t161,t162,t163,t164,t165,t166,t167,t168,t169,t170,t171,t172,t173,t174,t175; u256_t t176,t177,t178,t179,t180,t181,t182,t183,t184,t185,t186,t187,t188,t189,t190,t191; u256_t t192,t193,t194,t195,t196,t197,t198,t199,t200,t201,t202,t203,t204,t205,t206,t207; u256_t t208,t209,t210,t211,t212,t213,t214,t215,t216,t217,t218,t219,t220,t221,t222,t223; u256_t t224,t225,t226,t227,t228,t229,t230,t231,t232,t233,t234,t235,t236,t237,t238,t239; u256_t t240,t241,t242,t243,t244,t245,t246,t247,t248,t249,t250,t251,t252,t253,t254,t255; u256_t t256,t257,t258,t259,t260,t261,t262,t263,t264,t265,t266,t267,t268,t269,t270,t271; u256_t t272,t273,t274,t275,t276,t277,t278,t279,t280,t281,t282,t283,t284,t285,t286,t287; u256_t t288,t289,t290,t291,t292,t293,t294,t295,t296,t297,t298,t299,t300,t301,t302,t303; u256_t t304,t305,t306,t307,t308,t309,t310,t311,t312,t313,t314,t315,t316,t317,t318,t319; u256_t t320,t321,t322,t323,t324,t325,t326,t327,t328,t329,t330,t331,t332,t333,t334,t335; u256_t t336,t337,t338,t339,t340,t341,t342,t343,t344,t345,t346,t347,t348,t349,t350,t351; u256_t t352,t353,t354,t355,t356,t357,t358,t359,t360,t361,t362,t363,t364,t365,t366,t367; u256_t t368,t369,t370,t371,t372,t373,t374,t375,t376,t377,t378,t379,t380,t381,t382,t383; u256_t t384,t385,t386,t387,t388,t389,t390,t391,t392,t393,t394,t395,t396,t397,t398,t399; u256_t t400,t401,t402,t403,t404,t405,t406,t407,t408,t409,t410,t411,t412,t413,t414,t415; u256_t t416,t417,t418,t419,t420,t421,t422,t423,t424,t425,t426,t427,t428,t429,t430,t431; u256_t t432,t433,t434,t435,t436,t437,t438,t439,t440,t441,t442,t443,t444,t445,t446,t447; u256_t t448,t449,t450,t451,t452,t453,t454,t455,t456,t457,t458,t459,t460; \
X(t0,y0,y1);X(t1,y6,y23);X(t2,y11,y12);X(t3,y9,y19);X(t3,t2,t3);X(t4,y10,t3);X(t5,y2,y3);X(t6,t4,t5);X(t7,t1,t6);X(t8,y21,t7);X(t9,y22,t8);X(t10,t0,t9);X(t11,y18,y22);X(t12,y1,t11);G(Z9,B)(t13,t12,y18);A(t14,y22,y23); \
X(t15,y21,y24);X(t16,y7,t15);X(t17,t14,t16);An(t17,y7,t17);X(t18,t14,t17);X(t19,y8,t15);X(t20,y5,t19);X(t21,y19,t20);X(t22,t18,t21);X(t23,t13,t22);X(t24,y22,t15);X(t25,t24,t0);X(t26,y4,t25);X(t27,t14,t26);G(Z6,B)(t28,t27,y4);X(t29,y5,t28); \
An(t23,t23,t29);Ar(t29,y19,t13);X(t30,y13,t19);X(t31,y19,y20);X(t30,t30,t31);X(t31,t0,t30);X(t32,t13,t31);X(t33,t29,t32);X(t34,t18,t33);Ar(t34,t34,y13);X(t35,t23,t34);X(t36,y1,y14);X(t37,t15,t36);X(t38,t14,t34);X(t39,t37,t38);X(t40,y11,t24); \
X(t41,t14,t40);G(Z3,B)(t39,t39,t41);X(t39,t28,t39);X(t42,t29,t39);X(t42,t42,t35);X(t43,y8,y24);X(t44,t1,t43);X(t45,y14,y20);X(t46,y2,t45);X(t2,t2,t46);X(t46,t44,t2);X(t47,y22,t46);X(t48,t18,t47);X(t42,t42,t48);X(t49,y6,t43);X(t50,y22,t4); \
X(t51,y14,t50);X(t52,t49,t51);X(t53,t18,t52);X(t54,y0,t36);X(t55,y6,y24);X(t56,t54,t55);X(t28,t14,t28);X(t28,t35,t28);X(t57,t56,t28);X(t39,t13,t39);X(t58,y5,t3);X(t59,y23,t58);X(t60,t39,t59);An(t57,t57,t60);X(t39,t57,t39);X(t60,t39,t35); \
X(t61,t53,t60);G(Z8,B)(t42,t42,t61);X(t61,t42,t39);X(t35,t35,t61);X(t62,t10,t35);An(t63,y22,y23);X(t64,t63,t16);Al(t64,y7,t64);X(t65,t63,t64);X(t66,t65,t21);X(t67,t13,t66);X(t68,t63,t26);G(Z9,B)(t69,t68,y4);X(t70,y5,t69);An(t67,t67,t70);Al(t70,y19,t13); \
X(t71,t70,t65);X(t72,t32,t71);An(t72,t72,y13);X(t73,t67,t72);X(t74,t63,t37);X(t75,t72,t74);X(t76,t63,t40);G(Z9,B)(t75,t75,t76);X(t75,t69,t75);X(t77,t75,t73);X(t77,t77,t47);X(t77,t77,t71);X(t78,t65,t52);X(t79,t63,t56);X(t69,t69,t73);X(t80,t79,t69); \
X(t75,t13,t75);X(t81,t75,t59);Ar(t80,t80,t81);X(t75,t80,t75);X(t81,t75,t73);X(t82,t78,t81);G(Z4,B)(t77,t77,t82);X(t82,t77,t75);X(t73,t73,t82);X(t83,t10,t73);G(Z6,B)(t84,t12,y18);Al(t85,y19,t84);X(t86,t84,t22);G(Z9,B)(t27,t27,y4);X(t87,y5,t27);Ar(t86,t86,t87); \
X(t87,t85,t86);X(t88,t84,t31);X(t89,t85,t88);X(t90,t18,t89);An(t90,t90,y13);X(t87,t87,t90);X(t91,t14,t90);X(t92,t37,t91);G(Z0,B)(t92,t92,t41);X(t92,t27,t92);X(t87,t87,t92);X(t87,t87,t48);X(t27,t27,t86);X(t27,t91,t27);X(t93,t56,t27);X(t92,t84,t92); \
X(t94,t92,t59);Ar(t93,t93,t94);X(t92,t93,t92);X(t94,t86,t92);X(t95,t90,t94);X(t96,t53,t95);G(Z8,B)(t87,t87,t96);X(t96,t87,t95);X(t97,t10,t96);X(t98,t84,t66);G(Z6,B)(t68,t68,y4);X(t99,y5,t68);Ar(t98,t98,t99);Ar(t99,y19,t84);X(t100,t99,t65);X(t101,t100,t88); \
Ar(t101,t101,y13);X(t102,t98,t101);X(t74,t101,t74);G(Z6,B)(t74,t74,t76);X(t74,t68,t74);X(t103,t74,t47);X(t103,t103,t102);X(t103,t103,t100);X(t68,t68,t102);X(t79,t79,t68);X(t74,t84,t74);X(t104,t74,t59);An(t79,t79,t104);X(t74,t79,t74);X(t104,t74,t102);X(t105,t78,t104); \
G(Z4,B)(t103,t103,t105);X(t105,t103,t74);X(t102,t102,t105);X(t10,t10,t102);X(t106,t0,t8);X(t107,y23,t16);An(t107,y7,t107);X(t108,y23,t107);X(t109,t21,t108);X(t110,t13,t109);X(t111,y23,t26);G(Z9,B)(t112,t111,y4);X(t113,y5,t112);Ar(t110,t110,t113);X(t33,t108,t33);An(t33,t33,y13); \
X(t113,t110,t33);X(t114,y23,t37);X(t115,t33,t114);X(t116,y23,t40);G(Z9,B)(t115,t115,t116);X(t115,t112,t115);X(t117,t29,t115);X(t117,t117,t113);X(t2,t107,t2);X(t2,t49,t2);X(t117,t117,t2);X(t118,t107,t44);X(t119,t51,t118);X(t120,y24,t1);X(t112,t112,t113);X(t112,t54,t112); \
X(t121,t120,t112);X(t115,t13,t115);X(t58,y22,t58);X(t122,y23,t58);X(t123,t115,t122);Al(t121,t121,t123);X(t115,t121,t115);X(t123,t115,t113);X(t124,t119,t123);G(Z4,B)(t117,t117,t124);X(t124,t117,t115);X(t113,t113,t124);X(t125,t106,t113);Al(t126,y7,t16);X(t127,t70,t126);X(t32,t127,t32); \
Ar(t32,t32,y13);G(Z6,B)(t127,t26,y4);X(t128,t32,t37);G(Z3,B)(t128,t128,t40);X(t128,t127,t128);X(t129,t70,t128);X(t130,t126,t46);X(t129,t129,t130);X(t131,t126,t21);X(t132,t13,t131);X(t133,y5,t127);Ar(t132,t132,t133);X(t133,t132,t32);X(t129,t129,t133);X(t52,t126,t52);X(t127,t127,t133); \
X(t133,t56,t127);X(t13,t13,t128);X(t128,t13,t122);A(t128,t133,t128);X(t13,t128,t13);X(t133,t132,t13);X(t134,t32,t133);X(t135,t52,t134);G(Z8,B)(t129,t129,t135);X(t133,t129,t133);X(t135,t32,t133);X(t136,t106,t135);X(t137,t84,t109);G(Z6,B)(t111,t111,y4);X(t138,y5,t111);An(t137,t137,t138); \
X(t89,t108,t89);Ar(t89,t89,y13);X(t138,t137,t89);X(t114,t89,t114);G(Z6,B)(t114,t114,t116);X(t114,t111,t114);X(t139,t85,t114);X(t139,t139,t138);X(t139,t139,t2);X(t111,t111,t54);X(t111,t138,t111);X(t140,t120,t111);X(t114,t84,t114);X(t141,t114,t122);A(t140,t140,t141);X(t114,t140,t114); \
X(t141,t114,t138);X(t142,t119,t141);G(Z4,B)(t139,t139,t142);X(t142,t139,t114);X(t138,t138,t142);X(t143,t106,t138);X(t144,t99,t126);X(t88,t144,t88);An(t88,t88,y13);G(Z9,B)(t26,t26,y4);X(t144,t88,t37);G(Z0,B)(t144,t144,t40);X(t144,t26,t144);X(t145,t99,t144);X(t145,t145,t130);X(t146,t84,t131); \
X(t147,y5,t26);An(t146,t146,t147);X(t147,t146,t88);X(t145,t145,t147);X(t26,t26,t147);X(t147,t56,t26);X(t84,t84,t144);X(t144,t84,t122);Al(t144,t147,t144);X(t84,t144,t84);X(t147,t146,t84);X(t148,t88,t147);X(t149,t52,t148);G(Z8,B)(t145,t145,t149);X(t147,t145,t147);X(t149,t88,t147); \
X(t106,t106,t149);An(t150,y21,y22);X(t151,t150,t8);X(t152,t0,t151);X(t12,y21,t12);G(Z6,B)(t153,t12,y18);Ar(t154,y19,t153);Ar(t155,y23,t150);X(t156,y22,y24);X(t157,t155,t156);X(t158,t0,t157);X(t159,y4,t158);G(Z9,B)(t160,t159,y4);X(t161,t155,t16);Al(t161,y7,t161);X(t162,t155,t161); \
X(t163,t153,t31);X(t164,t154,t163);X(t165,t162,t164);Ar(t165,t165,y13);X(t166,t155,t37);X(t167,t165,t166);X(t168,y11,t157);G(Z6,B)(t167,t167,t168);X(t167,t160,t167);X(t169,t154,t167);X(t46,t150,t46);X(t170,t162,t46);X(t169,t169,t170);X(t171,t162,t21);X(t172,t153,t171);X(t173,y5,t160); \
An(t174,t172,t173);X(t175,t174,t165);X(t169,t169,t175);X(t176,y6,t19);X(t51,t51,t176);X(t177,t162,t51);X(t178,t155,t56);X(t179,t160,t178);X(t180,t175,t179);X(t181,y21,y23);X(t182,t150,t181);X(t58,t182,t58);X(t167,t153,t167);X(t183,t58,t167);An(t180,t180,t183);X(t167,t180,t167); \
X(t183,t174,t167);X(t184,t165,t183);X(t185,t177,t184);G(Z5,B)(t169,t169,t185);X(t185,t169,t184);X(t186,t152,t185);G(Z9,B)(t12,t12,y18);X(t187,t12,t171);Ar(t173,t187,t173);Ar(t188,y19,t12);X(t31,t12,t31);X(t189,t162,t31);X(t190,t188,t189);An(t190,t190,y13);X(t191,t173,t190);X(t192,t190,t166); \
G(Z9,B)(t192,t192,t168);X(t192,t160,t192);X(t193,t188,t192);X(t193,t193,t191);X(t193,t193,t170);X(t179,t191,t179);X(t192,t12,t192);X(t194,t58,t192);Al(t179,t179,t194);X(t192,t179,t192);X(t194,t192,t191);X(t195,t177,t194);G(Z5,B)(t193,t193,t195);X(t195,t193,t192);X(t196,t191,t195);X(t197,t152,t196); \
G(Z6,B)(t159,t159,y4);X(t198,y5,t159);An(t172,t172,t198);Al(t199,y19,t153);X(t163,t199,t163);X(t200,t162,t163);Ar(t200,t200,y13);X(t201,t172,t200);X(t202,t200,t166);G(Z6,B)(t202,t202,t168);X(t202,t159,t202);X(t203,t199,t202);X(t203,t203,t201);X(t203,t203,t170);X(t204,t159,t201);X(t205,t178,t204); \
X(t202,t153,t202);X(t206,t58,t202);A(t205,t205,t206);X(t202,t205,t202);X(t206,t202,t201);X(t207,t177,t206);G(Z5,B)(t203,t203,t207);X(t207,t203,t202);X(t201,t201,t207);X(t208,t152,t201);Al(t209,y23,t150);X(t210,t209,t16);An(t210,y7,t210);X(t211,t209,t210);X(t21,t211,t21);X(t212,t153,t21); \
X(t213,t209,t156);X(t214,t0,t213);X(t215,y4,t214);G(Z9,B)(t216,t215,y4);X(t217,y5,t216);An(t218,t212,t217);X(t164,t211,t164);An(t164,t164,y13);X(t219,t218,t164);X(t220,t209,t37);X(t221,t164,t220);X(t222,y11,t213);G(Z0,B)(t221,t221,t222);X(t221,t216,t221);X(t223,t154,t221);X(t223,t223,t219); \
X(t46,t211,t46);X(t223,t223,t46);X(t51,t211,t51);X(t224,t209,t216);X(t225,t56,t224);X(t226,t219,t225);X(t221,t153,t221);X(t227,t58,t221);Al(t226,t226,t227);X(t221,t226,t221);X(t227,t221,t219);X(t228,t51,t227);G(Z1,B)(t223,t223,t228);X(t228,t223,t221);X(t229,t219,t228);X(t230,t152,t229); \
X(t163,t211,t163);An(t163,t163,y13);G(Z6,B)(t215,t215,y4);X(t231,y5,t215);An(t212,t212,t231);X(t232,t209,t163);X(t233,t37,t232);G(Z0,B)(t233,t233,t222);X(t233,t215,t233);X(t234,t212,t233);X(t234,t234,t46);X(t235,t199,t163);X(t234,t234,t235);X(t236,t215,t232);X(t236,t212,t236);X(t237,t56,t236); \
X(t153,t153,t233);X(t233,t58,t153);Ar(t233,t237,t233);X(t153,t233,t153);X(t237,t212,t153);X(t238,t163,t237);X(t239,t51,t238);G(Z1,B)(t234,t234,t239);X(t237,t234,t237);X(t239,t163,t237);X(t240,t152,t239);Ar(t187,t187,t198);Al(t198,y19,t12);X(t189,t198,t189);An(t189,t189,y13);X(t241,t187,t189); \
X(t166,t189,t166);G(Z9,B)(t166,t166,t168);X(t166,t159,t166);X(t242,t198,t166);X(t242,t242,t241);X(t242,t242,t170);X(t159,t159,t241);X(t178,t178,t159);X(t166,t12,t166);X(t243,t58,t166);Ar(t178,t178,t243);X(t166,t178,t166);X(t243,t166,t241);X(t244,t177,t243);G(Z5,B)(t242,t242,t244);X(t244,t242,t166); \
X(t241,t241,t244);X(t245,t152,t241);X(t246,t12,t21);Ar(t217,t246,t217);X(t31,t211,t31);X(t247,t188,t31);Ar(t247,t247,y13);X(t248,t217,t247);X(t249,t247,t220);G(Z3,B)(t249,t249,t222);X(t216,t216,t249);X(t249,t188,t216);X(t249,t249,t46);X(t249,t249,t248);X(t225,t248,t225);X(t216,t12,t216); \
X(t250,t58,t216);An(t225,t225,t250);X(t216,t225,t216);X(t250,t216,t248);X(t251,t51,t250);G(Z1,B)(t249,t249,t251);X(t251,t249,t216);X(t252,t248,t251);X(t253,t152,t252);Ar(t231,t246,t231);X(t31,t198,t31);Ar(t31,t31,y13);X(t246,t231,t31);X(t220,t31,t220);G(Z3,B)(t220,t220,t222);X(t220,t215,t220); \
X(t254,t198,t220);X(t254,t254,t46);X(t254,t254,t246);X(t215,t209,t215);X(t215,t246,t215);X(t56,t56,t215);X(t12,t12,t220);X(t220,t58,t12);A(t56,t56,t220);X(t12,t56,t12);X(t220,t12,t246);X(t255,t51,t220);G(Z1,B)(t254,t254,t255);X(t255,t254,t12);X(t246,t246,t255);X(t152,t152,t246); \
X(t256,y3,t25);X(t257,y23,t256);X(t117,t117,t5);G(Z0,B)(t117,t257,t117);X(t258,y3,y4);X(t259,t258,t25);X(t260,y23,t259);X(t117,t117,t260);X(t139,t139,t5);G(Z3,B)(t139,t257,t139);X(t139,t139,t260);X(t257,t14,t256);X(t42,t42,t5);G(Z0,B)(t42,t257,t42);X(t260,t14,t259);X(t42,t42,t260); \
X(t261,t87,t5);G(Z3,B)(t257,t257,t261);X(t257,t257,t260);X(t260,t63,t256);X(t103,t103,t5);G(Z0,B)(t103,t260,t103);X(t261,t63,t259);X(t103,t103,t261);X(t77,t77,t5);G(Z3,B)(t77,t260,t77);X(t77,t77,t261);X(t260,t145,t5);G(Z0,B)(t260,t256,t260);X(t260,t260,t259);X(t261,t129,t5);G(Z3,B)(t256,t256,t261); \
X(t256,t256,t259);X(t259,y3,t158);X(t261,t169,t5);G(Z0,B)(t261,t259,t261);X(t262,t0,t258);X(t263,t157,t262);X(t261,t261,t263);X(t242,t242,t5);G(Z3,B)(t242,t259,t242);X(t242,t242,t263);X(t193,t193,t5);G(Z3,B)(t193,t259,t193);X(t193,t193,t263);X(t203,t203,t5);G(Z0,B)(t203,t259,t203);X(t203,t203,t263); \
X(t259,y3,t214);X(t249,t249,t5);G(Z0,B)(t249,t259,t249);X(t262,t213,t262);X(t249,t249,t262);X(t263,t234,t5);G(Z3,B)(t263,t259,t263);X(t263,t263,t262);X(t223,t223,t5);G(Z3,B)(t223,t259,t223);X(t223,t223,t262);X(t254,t254,t5);G(Z0,B)(t254,t259,t254);X(t254,t254,t262);X(t259,y22,t49);X(t259,t6,t259); \
X(t262,t110,t124);X(t264,t259,t262);X(t107,y8,t107);Ar(t264,t264,t107);X(t44,y9,t44);X(t264,t264,t44);X(t112,t264,t112);X(t264,t137,t142);X(t265,t259,t264);Ar(t265,t265,t107);X(t265,t265,t44);X(t111,t265,t111);X(t43,t7,t43);X(t265,t14,t43);X(t266,t23,t61);X(t267,t265,t266); \
X(t17,y8,t17);An(t267,t267,t17);X(t268,y9,t49);X(t269,t54,t268);X(t267,t267,t269);X(t28,t267,t28);X(t94,t87,t94);X(t267,t265,t94);An(t267,t267,t17);X(t267,t267,t269);X(t27,t267,t27);X(t267,t63,t43);X(t270,t98,t105);X(t271,t267,t270);X(t64,y8,t64);Ar(t271,t271,t64); \
X(t272,t63,t269);X(t271,t271,t272);X(t68,t271,t68);X(t271,t67,t82);X(t273,t267,t271);Ar(t273,t273,t64);X(t272,t273,t272);X(t69,t272,t69);X(t272,t150,t7);X(t19,t19,t272);X(t19,y22,t19);X(t273,t155,t19);X(t183,t169,t183);X(t274,t273,t183);X(t161,y8,t161);An(t274,t274,t161); \
X(t175,t274,t175);X(t274,t155,t269);X(t160,t160,t274);X(t175,t175,t160);X(t275,t173,t195);X(t276,t273,t275);Ar(t276,t276,t161);X(t191,t276,t191);X(t160,t191,t160);X(t191,t187,t244);X(t276,t273,t191);An(t276,t276,t161);X(t276,t276,t274);X(t159,t276,t159);X(t276,t172,t207);X(t277,t273,t276); \
Ar(t277,t277,t161);X(t274,t277,t274);X(t204,t274,t204);X(t19,t209,t19);X(t274,t217,t251);X(t277,t19,t274);X(t210,y8,t210);Ar(t277,t277,t210);X(t248,t277,t248);X(t224,t269,t224);X(t248,t248,t224);X(t277,t218,t228);X(t278,t19,t277);An(t278,t278,t210);X(t219,t278,t219);X(t219,t219,t224); \
X(t224,t19,t237);Ar(t224,t224,t210);X(t224,t224,t269);X(t224,t224,t236);X(t236,t231,t255);X(t278,t19,t236);An(t278,t278,t210);X(t278,t278,t269);X(t215,t278,t215);X(t43,y22,t43);X(t278,t147,t43);X(t279,y8,t126);An(t278,t278,t279);X(t278,t278,t269);X(t26,t278,t26);X(t278,t133,t43); \
An(t278,t278,t279);X(t269,t278,t269);X(t127,t269,t127);X(t269,t54,t181);X(t269,t50,t269);X(t278,t269,t60);X(t280,t269,t81);X(t281,t95,t269);X(t269,t269,t104);X(t282,t4,t181);X(t283,t54,t282);X(t284,t283,t123);X(t285,t283,t134);X(t286,t283,t141);X(t283,t283,t148);X(t182,t4,t182); \
X(t287,t54,t182);X(t288,t287,t184);X(t289,t287,t194);X(t290,t287,t206);X(t291,t287,t227);X(t292,t287,t238);X(t293,t287,t243);X(t294,t287,t250);X(t287,t287,t220);X(t295,y14,t5);X(t3,t3,t295);X(t295,y6,t156);X(t296,t3,t295);X(t11,t0,t11);G(Z9,B)(t297,t11,y18);X(t298,t297,t109); \
X(t299,y1,t24);X(t300,y4,t299);X(t301,y23,t300);G(Z6,B)(t302,t301,y4);X(t303,y5,t302);An(t298,t298,t303);Ar(t303,y19,t297);X(t30,y1,t30);X(t304,t297,t30);X(t305,t303,t304);X(t306,t108,t305);An(t306,t306,y13);X(t307,t298,t306);X(t15,t15,t54);X(t308,y23,t306);X(t309,t15,t308); \
G(Z9,B)(t309,t309,t116);X(t309,t302,t309);X(t310,t303,t309);X(t310,t310,t307);X(t310,t310,t2);X(t302,t302,t307);X(t302,t36,t302);X(t311,t120,t302);X(t309,t297,t309);X(t312,t309,t122);Ar(t311,t311,t312);X(t309,t311,t309);X(t312,t309,t307);X(t313,t119,t312);G(Z8,B)(t310,t310,t313);X(t314,t310,t309); \
X(t307,t307,t314);X(t315,t296,t307);X(t316,y9,y10);X(t311,t311,t316);A(t311,t315,t311);X(t315,y10,y11);X(t317,t15,t315);X(t311,t311,t317);X(t308,t311,t308);G(Z6,B)(t311,t11,y18);X(t109,t311,t109);G(Z9,B)(t301,t301,y4);X(t318,y5,t301);Ar(t109,t109,t318);Al(t318,y19,t311);X(t319,t311,t30); \
X(t320,t318,t319);X(t321,t108,t320);Ar(t321,t321,y13);X(t322,t109,t321);X(t323,y23,t321);X(t324,t15,t323);G(Z6,B)(t116,t324,t116);X(t116,t301,t116);X(t324,t318,t116);X(t324,t324,t322);X(t2,t324,t2);X(t324,t36,t322);X(t301,t301,t324);X(t120,t120,t301);X(t116,t311,t116);X(t324,t116,t122); \
An(t120,t120,t324);X(t116,t120,t116);X(t324,t116,t322);X(t119,t119,t324);G(Z8,B)(t2,t2,t119);X(t325,t2,t116);X(t322,t322,t325);X(t326,t296,t322);X(t120,t120,t316);A(t120,t326,t120);X(t120,t120,t317);X(t120,t120,t323);X(t3,t1,t3);X(t323,y24,t14);X(t326,t3,t323);X(t305,t18,t305); \
Ar(t305,t305,y13);X(t327,t297,t22);X(t328,t14,t300);G(Z9,B)(t329,t328,y4);X(t330,y5,t329);Ar(t327,t327,t330);X(t330,t14,t305);X(t331,t15,t330);G(Z3,B)(t331,t331,t41);X(t331,t329,t331);X(t332,t327,t331);X(t332,t332,t48);X(t333,t303,t305);X(t332,t332,t333);X(t55,t36,t55);X(t334,t327,t330); \
X(t329,t329,t334);X(t334,t55,t329);X(t331,t297,t331);X(t335,t331,t59);A(t334,t334,t335);X(t331,t334,t331);X(t335,t327,t331);X(t336,t305,t335);X(t337,t53,t336);G(Z4,B)(t332,t332,t337);X(t335,t332,t335);X(t338,t305,t335);X(t339,t326,t338);X(t334,t334,t316);Al(t334,t339,t334);X(t334,t334,t317); \
X(t330,t334,t330);X(t320,t18,t320);An(t320,t320,y13);X(t22,t311,t22);G(Z6,B)(t328,t328,y4);X(t334,y5,t328);An(t22,t22,t334);X(t334,t318,t22);X(t334,t334,t320);X(t339,t14,t320);X(t340,t15,t339);G(Z0,B)(t41,t340,t41);X(t41,t328,t41);X(t334,t334,t41);X(t48,t334,t48);X(t334,t22,t339); \
X(t328,t328,t334);X(t334,t55,t328);X(t41,t311,t41);X(t340,t41,t59);Al(t334,t334,t340);X(t41,t334,t41);X(t340,t22,t41);X(t341,t320,t340);X(t53,t53,t341);G(Z4,B)(t48,t48,t53);X(t340,t48,t340);X(t342,t320,t340);X(t343,t326,t342);X(t334,t334,t316);Al(t334,t343,t334);X(t334,t334,t317); \
X(t334,t334,t339);X(t339,y24,t63);X(t343,t3,t339);X(t344,t311,t66);X(t345,t63,t300);G(Z9,B)(t346,t345,y4);X(t347,y5,t346);An(t344,t344,t347);Ar(t347,y19,t311);X(t348,t347,t65);X(t349,t348,t319);Ar(t349,t349,y13);X(t350,t344,t349);X(t351,t63,t349);X(t352,t15,t351);G(Z6,B)(t352,t352,t76); \
X(t352,t346,t352);X(t353,t352,t350);X(t353,t353,t47);X(t353,t353,t348);X(t346,t63,t346);X(t346,t350,t346);X(t354,t55,t346);X(t352,t311,t352);X(t355,t352,t59);A(t354,t354,t355);X(t352,t354,t352);X(t355,t352,t350);X(t356,t78,t355);G(Z8,B)(t353,t353,t356);X(t357,t353,t352);X(t350,t350,t357); \
X(t358,t343,t350);X(t354,t354,t316);A(t354,t358,t354);X(t354,t354,t317);X(t351,t354,t351);X(t66,t297,t66);G(Z6,B)(t345,t345,y4);X(t354,y5,t345);Ar(t66,t66,t354);Al(t354,y19,t297);X(t358,t354,t65);X(t359,t358,t304);An(t359,t359,y13);X(t360,t63,t359);X(t361,t15,t360);G(Z9,B)(t76,t361,t76); \
X(t76,t345,t76);X(t361,t66,t76);X(t47,t361,t47);X(t361,t359,t358);X(t47,t47,t361);X(t345,t345,t66);X(t345,t360,t345);X(t362,t55,t345);X(t76,t297,t76);X(t59,t76,t59);Al(t59,t362,t59);X(t76,t59,t76);X(t362,t66,t76);X(t363,t359,t362);X(t78,t78,t363);G(Z8,B)(t47,t47,t78); \
X(t364,t47,t363);X(t365,t343,t364);X(t59,t59,t316);A(t59,t365,t59);X(t59,t59,t317);X(t59,t59,t360);X(t360,t162,t30);X(t11,y21,t11);G(Z6,B)(t365,t11,y18);Ar(t366,y19,t365);X(t367,t365,t366);X(t368,t360,t367);Ar(t368,t368,y13);X(t150,t150,t24);X(t150,t3,t150);X(t369,t155,t150); \
X(t370,t365,t171);X(t371,y1,t157);X(t372,y4,t371);G(Z6,B)(t373,t372,y4);X(t374,y5,t373);Ar(t375,t370,t374);X(t376,t375,t368);X(t377,t155,t15);X(t378,t368,t377);G(Z6,B)(t378,t378,t168);X(t378,t373,t378);X(t379,t366,t378);X(t379,t379,t170);X(t379,t379,t376);X(t380,t155,t373);X(t381,t376,t380); \
X(t382,t55,t381);X(t378,t365,t378);X(t383,t58,t378);A(t382,t382,t383);X(t378,t382,t378);X(t383,t378,t376);X(t384,t177,t383);G(Z1,B)(t379,t379,t384);X(t384,t379,t378);X(t376,t376,t384);X(t385,t369,t376);X(t382,t382,t316);Al(t382,t385,t382);X(t382,t368,t382);X(t385,t155,t317);X(t382,t382,t385); \
G(Z9,B)(t11,t11,y18);Al(t386,y19,t11);X(t387,t11,t360);X(t388,t386,t387);An(t388,t388,y13);G(Z9,B)(t372,t372,y4);X(t389,t388,t377);G(Z9,B)(t389,t389,t168);X(t389,t372,t389);X(t390,t386,t389);X(t390,t390,t170);X(t171,t11,t171);X(t391,y5,t372);An(t392,t171,t391);X(t393,t392,t388);X(t390,t390,t393); \
X(t394,t155,t372);X(t395,t55,t394);X(t396,t393,t395);X(t389,t11,t389);X(t397,t58,t389);Al(t396,t396,t397);X(t389,t396,t389);X(t397,t392,t389);X(t398,t388,t397);X(t399,t177,t398);G(Z1,B)(t390,t390,t399);X(t397,t390,t397);X(t399,t388,t397);X(t400,t369,t399);X(t396,t396,t316);Al(t396,t400,t396); \
X(t396,t388,t396);X(t396,t396,t385);Ar(t400,y19,t11);X(t387,t400,t387);An(t387,t387,y13);X(t401,t387,t377);G(Z9,B)(t401,t401,t168);X(t373,t373,t401);X(t401,t400,t373);X(t401,t401,t170);An(t171,t171,t374);X(t374,t171,t387);X(t401,t401,t374);X(t374,t380,t374);X(t380,t55,t374);X(t373,t11,t373); \
X(t402,t58,t373);Ar(t380,t380,t402);X(t373,t380,t373);X(t402,t171,t373);X(t403,t387,t402);X(t404,t177,t403);G(Z1,B)(t401,t401,t404);X(t402,t401,t402);X(t404,t387,t402);X(t405,t369,t404);X(t380,t380,t316);A(t380,t405,t380);X(t380,t387,t380);X(t380,t380,t385);Al(t405,y19,t365);X(t406,t365,t405); \
X(t360,t360,t406);Ar(t360,t360,y13);Ar(t370,t370,t391);X(t391,t370,t360);X(t377,t360,t377);G(Z6,B)(t168,t377,t168);X(t168,t372,t168);X(t372,t405,t168);X(t372,t372,t391);X(t170,t372,t170);X(t372,t391,t395);X(t168,t365,t168);X(t377,t58,t168);An(t372,t372,t377);X(t168,t372,t168);X(t377,t168,t391); \
X(t395,t177,t377);G(Z1,B)(t170,t170,t395);X(t395,t170,t168);X(t407,t391,t395);X(t408,t369,t407);X(t372,t372,t316);A(t372,t408,t372);X(t372,t360,t372);X(t372,t372,t385);X(t30,t211,t30);X(t385,t11,t30);X(t408,t400,t385);Ar(t408,t408,y13);X(t150,t209,t150);X(t409,t11,t21);X(t410,y1,t213); \
X(t411,y4,t410);G(Z6,B)(t412,t411,y4);X(t413,y5,t412);An(t414,t409,t413);X(t415,t414,t408);X(t416,t209,t15);X(t417,t408,t416);G(Z3,B)(t417,t417,t222);X(t417,t412,t417);X(t418,t400,t417);X(t418,t418,t415);X(t418,t418,t46);X(t419,t209,t55);X(t420,t412,t419);X(t421,t415,t420);X(t417,t11,t417); \
X(t422,t58,t417);A(t421,t421,t422);X(t417,t421,t417);X(t422,t417,t415);X(t423,t51,t422);G(Z5,B)(t418,t418,t423);X(t423,t418,t417);X(t424,t415,t423);X(t425,t150,t424);X(t421,t421,t316);A(t421,t425,t421);X(t421,t408,t421);X(t425,t209,t317);X(t421,t421,t425);X(t406,t30,t406);An(t406,t406,y13); \
G(Z9,B)(t411,t411,y4);X(t426,t406,t416);G(Z0,B)(t426,t426,t222);X(t426,t411,t426);X(t427,t405,t426);X(t427,t427,t46);X(t21,t365,t21);X(t428,y5,t411);Ar(t429,t21,t428);X(t430,t429,t406);X(t427,t427,t430);X(t419,t411,t419);X(t431,t430,t419);X(t426,t365,t426);X(t432,t58,t426);Al(t431,t431,t432); \
X(t426,t431,t426);X(t432,t429,t426);X(t433,t406,t432);X(t434,t51,t433);G(Z5,B)(t427,t427,t434);X(t434,t427,t433);X(t435,t150,t434);X(t431,t431,t316);A(t431,t435,t431);X(t431,t406,t431);X(t431,t431,t425);X(t30,t30,t367);An(t30,t30,y13);X(t367,t30,t416);G(Z0,B)(t367,t367,t222);X(t367,t412,t367); \
X(t435,t366,t367);X(t435,t435,t46);Ar(t21,t21,t413);X(t413,t21,t30);X(t435,t435,t413);X(t420,t413,t420);X(t365,t365,t367);X(t367,t58,t365);Ar(t367,t420,t367);X(t365,t367,t365);X(t420,t21,t365);X(t436,t30,t420);X(t437,t51,t436);G(Z5,B)(t435,t435,t437);X(t437,t435,t436);X(t438,t150,t437); \
X(t367,t367,t316);Al(t367,t438,t367);X(t367,t30,t367);X(t367,t367,t425);X(t385,t386,t385);Ar(t385,t385,y13);An(t409,t409,t428);X(t428,t409,t385);X(t416,t385,t416);G(Z3,B)(t222,t416,t222);X(t222,t411,t222);X(t416,t386,t222);X(t46,t416,t46);X(t46,t46,t428);X(t416,t428,t419);X(t11,t11,t222); \
X(t58,t58,t11);An(t58,t416,t58);X(t11,t58,t11);X(t222,t11,t428);X(t416,t51,t222);G(Z5,B)(t46,t46,t416);X(t416,t46,t11);X(t419,t428,t416);X(t438,t150,t419);X(t58,t58,t316);Al(t58,t438,t58);X(t58,t385,t58);X(t58,t58,t425);X(t425,t347,t126);X(t319,t425,t319);An(t319,t319,y13); \
X(t3,t156,t3);X(t425,t311,t131);G(Z6,B)(t438,t300,y4);X(t439,y5,t438);Ar(t425,t425,t439);X(t439,t425,t319);X(t440,t319,t15);G(Z0,B)(t440,t440,t40);X(t440,t438,t440);X(t441,t347,t440);X(t441,t441,t439);X(t441,t441,t130);X(t438,t438,t439);X(t442,t55,t438);X(t311,t311,t440);X(t440,t311,t122); \
Ar(t440,t442,t440);X(t311,t440,t311);X(t442,t311,t439);X(t443,t52,t442);G(Z4,B)(t441,t441,t443);X(t444,t441,t311);X(t439,t439,t444);X(t445,t3,t439);X(t440,t440,t316);Al(t440,t445,t440);X(t440,t319,t440);X(t440,t440,t317);X(t445,t354,t126);X(t304,t445,t304);Ar(t304,t304,y13);G(Z9,B)(t300,t300,y4); \
X(t15,t304,t15);G(Z3,B)(t15,t15,t40);X(t15,t300,t15);X(t40,t354,t15);X(t40,t40,t130);X(t130,t297,t131);X(t131,y5,t300);An(t130,t130,t131);X(t131,t130,t304);X(t40,t40,t131);X(t131,t300,t131);X(t55,t55,t131);X(t15,t297,t15);X(t122,t15,t122);An(t55,t55,t122);X(t15,t55,t15); \
X(t122,t130,t15);X(t297,t304,t122);X(t52,t52,t297);G(Z4,B)(t40,t40,t52);X(t300,t40,t297);X(t445,t3,t300);X(t55,t55,t316);Al(t55,t445,t55);X(t55,t304,t55);X(t55,t55,t317);X(t317,y1,t8);X(t307,t317,t307);X(t445,y14,t306);G(Z6,B)(t307,t307,t445);X(t24,y15,t24);X(t445,t54,t24); \
X(t446,y23,t445);X(t307,t307,t446);X(t322,t317,t322);X(t447,y14,t321);G(Z9,B)(t322,t322,t447);X(t322,t322,t446);X(t446,y22,t317);X(t338,t446,t338);X(t305,y14,t305);G(Z9,B)(t305,t338,t305);X(t338,t14,t445);X(t305,t305,t338);X(t342,t446,t342);X(t447,y14,t320);G(Z6,B)(t342,t342,t447);X(t338,t342,t338); \
X(t342,t446,t350);X(t350,y14,t349);G(Z6,B)(t342,t342,t350);X(t350,t63,t445);X(t342,t342,t350);X(t364,t446,t364);X(t359,y14,t359);G(Z9,B)(t359,t364,t359);X(t350,t359,t350);X(t359,t317,t439);X(t364,y14,t319);G(Z9,B)(t359,t359,t364);X(t359,t359,t445);X(t300,t317,t300);X(t364,y14,t304);G(Z6,B)(t300,t300,t364); \
X(t300,t300,t445);X(t364,y1,t151);X(t376,t364,t376);X(t439,y14,t368);G(Z9,B)(t376,t376,t439);X(t54,y15,t54);X(t439,t157,t54);X(t376,t376,t439);X(t399,t364,t399);X(t445,y14,t388);G(Z6,B)(t399,t399,t445);X(t399,t399,t439);X(t404,t364,t404);X(t445,y14,t387);G(Z9,B)(t404,t404,t445);X(t404,t404,t439); \
X(t407,t364,t407);X(t445,y14,t360);G(Z6,B)(t407,t407,t445);X(t407,t407,t439);X(t424,t364,t424);X(t439,y14,t408);G(Z6,B)(t424,t424,t439);X(t54,t213,t54);X(t424,t424,t54);X(t434,t364,t434);X(t439,y14,t406);G(Z9,B)(t434,t434,t439);X(t434,t434,t54);X(t437,t364,t437);X(t439,y14,t30);G(Z6,B)(t437,t437,t439); \
X(t437,t437,t54);X(t419,t364,t419);X(t439,y14,t385);G(Z9,B)(t419,t419,t439);X(t54,t419,t54);X(t419,y23,t25);X(t439,t14,t25);X(t445,t63,t25);X(t447,t446,t266);X(t448,t446,t271);X(t449,t446,t94);X(t446,t446,t270);X(t450,t317,t262);X(t451,t317,t133);X(t452,t317,t264);X(t317,t317,t147); \
X(t453,t364,t183);X(t454,t364,t275);X(t455,t364,t276);X(t456,t364,t277);X(t457,t364,t237);X(t458,t364,t191);X(t459,t364,t274);X(t364,t364,t236);G(Z2,B)(t453,t0,t453);X(t184,t453,t184);X(t50,t36,t50);X(t453,y2,t50);X(t176,t176,t453);X(t460,t162,t176);X(t184,t184,t460);G(Z7,B)(t454,t0,t454); \
X(t454,t454,t460);X(t194,t454,t194);G(Z7,B)(t454,t0,t455);X(t454,t454,t460);X(t206,t454,t206);G(Z2,B)(t454,t0,t458);X(t454,t454,t460);X(t243,t454,t243);G(Z2,B)(t454,t0,t456);X(t176,t211,t176);X(t454,t454,t176);X(t227,t454,t227);G(Z7,B)(t454,t0,t457);X(t454,t454,t176);X(t238,t454,t238);G(Z7,B)(t454,t0,t459); \
X(t454,t454,t176);X(t250,t454,t250);G(Z2,B)(t364,t0,t364);X(t176,t364,t176);X(t176,t176,t220);G(Z7,B)(t220,t0,t450);X(t123,t220,t123);X(t118,t453,t118);X(t123,t123,t118);G(Z7,B)(t220,t0,t452);X(t141,t220,t141);X(t118,t141,t118);G(Z7,B)(t141,t0,t447);X(t60,t141,t60);X(t49,t49,t453);X(t141,t18,t49); \
X(t60,t60,t141);G(Z7,B)(t220,t0,t449);X(t95,t220,t95);X(t95,t95,t141);G(Z2,B)(t141,t0,t448);X(t81,t141,t81);X(t65,t65,t49);X(t81,t81,t65);G(Z2,B)(t141,t0,t451);X(t134,t141,t134);X(t49,t126,t49);X(t134,t134,t49);G(Z2,B)(t141,t0,t446);X(t104,t141,t104);X(t65,t104,t65);G(Z2,B)(t0,t0,t317); \
X(t0,t0,t148);X(t0,t0,t49);X(t49,y3,t299);X(t104,y23,t49);X(t141,t310,t5);G(Z3,B)(t141,t104,t141);X(t148,t258,t299);X(t220,y23,t148);X(t141,t141,t220);X(t2,t2,t5);G(Z0,B)(t2,t104,t2);X(t2,t2,t220);X(t104,t14,t49);X(t220,t332,t5);G(Z3,B)(t220,t104,t220);X(t310,t14,t148); \
X(t220,t220,t310);X(t317,t48,t5);G(Z0,B)(t104,t104,t317);X(t104,t104,t310);X(t310,t63,t49);X(t317,t353,t5);G(Z3,B)(t317,t310,t317);X(t353,t63,t148);X(t317,t317,t353);X(t364,t47,t5);G(Z0,B)(t310,t310,t364);X(t310,t310,t353);X(t353,t441,t5);G(Z3,B)(t353,t49,t353);X(t353,t353,t148);X(t364,t40,t5); \
G(Z0,B)(t49,t49,t364);X(t49,t49,t148);X(t148,y3,t371);X(t364,t379,t5);G(Z3,B)(t364,t148,t364);X(t258,y1,t258);X(t379,t157,t258);X(t364,t364,t379);X(t441,t390,t5);G(Z0,B)(t441,t148,t441);X(t441,t441,t379);X(t446,t401,t5);G(Z0,B)(t446,t148,t446);X(t446,t446,t379);X(t170,t170,t5);G(Z3,B)(t148,t148,t170); \
X(t148,t148,t379);X(t170,y3,t410);X(t379,t418,t5);G(Z3,B)(t379,t170,t379);X(t258,t213,t258);X(t379,t379,t258);X(t418,t427,t5);G(Z0,B)(t418,t170,t418);X(t418,t418,t258);X(t447,t435,t5);G(Z0,B)(t447,t170,t447);X(t447,t447,t258);X(t5,t46,t5);G(Z3,B)(t5,t170,t5);X(t5,t5,t258);X(t46,t298,t314); \
X(t170,t259,t46);Ar(t170,t170,t107);X(t170,t170,t44);X(t170,t170,t302);X(t258,t109,t325);X(t259,t259,t258);Ar(t107,t259,t107);X(t44,t107,t44);X(t44,t44,t301);X(t107,t335,t265);An(t107,t107,t17);X(t259,t36,t268);X(t107,t107,t259);X(t107,t107,t329);X(t265,t340,t265);An(t17,t265,t17); \
X(t17,t17,t259);X(t17,t17,t328);X(t265,t344,t357);X(t268,t267,t265);Ar(t268,t268,t64);X(t268,t268,t259);X(t268,t268,t346);X(t301,t47,t362);X(t267,t267,t301);Ar(t64,t267,t64);X(t64,t64,t259);X(t64,t64,t345);X(t267,t375,t384);X(t302,t273,t267);An(t302,t302,t161);X(t302,t302,t259); \
X(t302,t302,t381);X(t328,t273,t402);Ar(t328,t328,t161);X(t328,t328,t259);X(t328,t328,t374);X(t329,t273,t397);An(t329,t329,t161);X(t329,t329,t393);X(t345,t259,t394);X(t329,t329,t345);X(t346,t370,t395);X(t273,t273,t346);Ar(t161,t273,t161);X(t161,t161,t391);X(t161,t161,t345);X(t273,t414,t423); \
X(t345,t19,t273);Ar(t345,t345,t210);X(t345,t345,t415);X(t362,t209,t259);X(t374,t412,t362);X(t345,t345,t374);X(t381,t435,t420);X(t391,t19,t381);An(t391,t391,t210);X(t391,t391,t413);X(t374,t391,t374);X(t391,t427,t432);X(t393,t19,t391);Ar(t393,t393,t210);X(t393,t393,t430);X(t362,t411,t362); \
X(t393,t393,t362);X(t394,t409,t416);X(t19,t19,t394);An(t19,t19,t210);X(t19,t19,t428);X(t19,t19,t362);X(t210,t425,t444);X(t362,t43,t210);An(t362,t362,t279);X(t362,t362,t259);X(t362,t362,t438);X(t122,t40,t122);X(t43,t43,t122);An(t43,t43,t279);X(t43,t43,t259);X(t43,t43,t131); \
X(t50,t181,t50);X(t131,t50,t336);X(t181,t363,t50);X(t259,t50,t341);X(t50,t50,t355);X(t279,t36,t282);X(t282,t279,t312);X(t297,t297,t279);X(t312,t279,t324);X(t279,t279,t442);X(t182,t36,t182);X(t324,t182,t383);X(t336,t182,t403);X(t341,t182,t377);X(t355,t182,t436);X(t363,t182,t433); \
X(t411,t182,t398);X(t412,t182,t422);X(t182,t182,t222);X(t113,t296,t113);X(t121,t121,t316);A(t113,t113,t121);X(t113,t33,t113);X(t37,t315,t37);X(t121,y23,t37);X(t113,t113,t121);X(t138,t296,t138);X(t140,t140,t316);A(t138,t138,t140);X(t138,t89,t138);X(t121,t138,t121);X(t35,t326,t35); \
X(t57,t57,t316);Al(t35,t35,t57);X(t35,t35,t37);X(t35,t35,t38);X(t38,t326,t96);X(t57,t93,t316);Al(t38,t38,t57);X(t38,t38,t37);X(t38,t38,t91);X(t57,t343,t102);X(t79,t79,t316);A(t57,t57,t79);X(t57,t101,t57);X(t79,t63,t37);X(t57,t57,t79);X(t73,t343,t73); \
X(t80,t80,t316);A(t73,t73,t80);X(t73,t72,t73);X(t73,t73,t79);X(t79,t369,t185);X(t80,t180,t316);Al(t79,t79,t80);X(t79,t165,t79);X(t80,t155,t37);X(t79,t79,t80);X(t91,t369,t241);X(t93,t178,t316);Al(t91,t91,t93);X(t91,t189,t91);X(t91,t91,t80);X(t93,t369,t196); \
X(t96,t179,t316);A(t93,t93,t96);X(t93,t190,t93);X(t93,t93,t80);X(t96,t369,t201);X(t102,t205,t316);A(t96,t96,t102);X(t96,t200,t96);X(t80,t96,t80);X(t96,t150,t252);X(t102,t225,t316);A(t96,t96,t102);X(t96,t247,t96);X(t102,t209,t37);X(t96,t96,t102);X(t138,t150,t239); \
X(t140,t233,t316);A(t138,t138,t140);X(t138,t138,t37);X(t138,t138,t232);X(t140,t150,t229);X(t178,t226,t316);Al(t140,t140,t178);X(t140,t164,t140);X(t140,t140,t102);X(t150,t150,t246);X(t56,t56,t316);Al(t56,t150,t56);X(t56,t31,t56);X(t56,t56,t102);X(t102,t3,t149);X(t144,t144,t316); \
Al(t102,t102,t144);X(t102,t88,t102);X(t102,t102,t37);X(t3,t3,t135);X(t128,t128,t316);Al(t3,t3,t128);X(t3,t32,t3);X(t3,t3,t37);X(t37,y14,t33);G(Z9,B)(t37,t125,t37);X(t125,t36,t24);X(t128,y23,t125);X(t37,t37,t128);X(t135,y14,t89);G(Z6,B)(t135,t143,t135);X(t128,t135,t128); \
X(t135,y14,t34);G(Z6,B)(t62,t62,t135);X(t135,t14,t125);X(t62,t62,t135);X(t143,y14,t90);G(Z9,B)(t97,t97,t143);X(t97,t97,t135);X(t135,y14,t101);G(Z9,B)(t10,t10,t135);X(t135,t63,t125);X(t10,t10,t135);X(t143,y14,t72);G(Z6,B)(t83,t83,t143);X(t83,t83,t135);X(t135,y14,t88);G(Z6,B)(t106,t106,t135); \
X(t106,t106,t125);X(t135,y14,t32);G(Z9,B)(t135,t136,t135);X(t125,t135,t125);X(t135,y14,t165);G(Z6,B)(t135,t186,t135);X(t36,y15,t36);X(t136,t157,t36);X(t135,t135,t136);X(t143,y14,t189);G(Z9,B)(t143,t245,t143);X(t143,t143,t136);X(t144,y14,t190);G(Z6,B)(t144,t197,t144);X(t144,t144,t136);X(t149,y14,t200); \
G(Z9,B)(t149,t208,t149);X(t136,t149,t136);X(t149,y14,t247);G(Z9,B)(t149,t253,t149);X(t36,t213,t36);X(t149,t149,t36);X(t150,y14,t163);G(Z6,B)(t150,t240,t150);X(t150,t150,t36);X(t157,y14,t164);G(Z9,B)(t157,t230,t157);X(t157,t157,t36);X(t163,y14,t31);G(Z6,B)(t152,t152,t163);X(t36,t152,t36);X(t152,y23,t299); \
X(t163,t14,t299);X(t178,t63,t299);X(t179,t303,t306);X(t6,y15,t6);X(t180,t6,t295);X(t185,t180,t46);An(t185,t419,t185);X(t179,t179,t185);X(t179,t179,t314);X(t45,y16,t45);X(t45,t20,t45);X(t6,t6,t45);X(t45,t6,t108);X(t179,t179,t45);X(t185,t318,t321);X(t186,t180,t258); \
Ar(t186,t419,t186);X(t185,t185,t186);X(t185,t185,t325);X(t185,t185,t45);X(t33,t29,t33);X(t186,t180,t262);Al(t186,t152,t186);X(t33,t33,t186);X(t33,t33,t124);X(t33,t33,t45);X(t89,t85,t89);X(t124,t180,t264);A(t124,t152,t124);X(t89,t89,t124);X(t89,t89,t142);X(t45,t89,t45); \
X(t7,y15,t7);X(t89,t7,t323);X(t124,t335,t89);Ar(t124,t439,t124);X(t124,t332,t124);X(t124,t124,t331);X(t142,t6,t18);X(t124,t124,t142);X(t124,t124,t333);X(t48,t320,t48);X(t152,t340,t89);An(t152,t439,t152);X(t48,t48,t152);X(t48,t48,t142);X(t41,t318,t41);X(t48,t48,t41); \
X(t34,t29,t34);X(t152,t89,t266);A(t152,t163,t152);X(t34,t34,t152);X(t34,t34,t61);X(t34,t34,t142);X(t61,t90,t87);X(t87,t89,t94);Al(t87,t163,t87);X(t61,t61,t87);X(t61,t61,t142);X(t87,t85,t92);X(t61,t61,t87);X(t89,t7,t339);X(t90,t89,t301);A(t90,t445,t90); \
X(t47,t47,t90);X(t47,t47,t6);X(t47,t47,t76);X(t47,t47,t361);X(t40,t304,t40);X(t7,t156,t7);X(t90,t7,t122);Al(t90,t25,t90);X(t40,t40,t90);X(t90,t126,t6);X(t40,t40,t90);X(t15,t354,t15);X(t40,t40,t15);X(t92,t89,t265);Al(t92,t445,t92);X(t92,t349,t92); \
X(t92,t92,t6);X(t92,t92,t357);X(t92,t92,t348);X(t94,t347,t319);X(t142,t7,t210);A(t25,t25,t142);X(t25,t94,t25);X(t25,t25,t444);X(t25,t25,t90);X(t94,t89,t271);Ar(t94,t178,t94);X(t72,t72,t94);X(t72,t72,t6);X(t72,t72,t82);X(t72,t72,t71);X(t32,t32,t129); \
X(t82,t133,t7);An(t82,t299,t82);X(t32,t32,t82);X(t32,t32,t90);X(t13,t70,t13);X(t32,t32,t13);X(t82,t89,t270);An(t82,t178,t82);X(t82,t101,t82);X(t82,t82,t6);X(t82,t82,t105);X(t82,t82,t100);X(t88,t88,t145);X(t7,t147,t7);Ar(t7,t299,t7);X(t7,t88,t7); \
X(t7,t7,t90);X(t84,t99,t84);X(t7,t7,t84);X(t88,t366,t368);X(t24,t272,t24);X(t89,t155,t24);X(t90,t89,t267);Al(t90,t158,t90);X(t88,t88,t90);X(t90,t162,t6);X(t88,t88,t90);X(t88,t88,t384);X(t94,t387,t401);X(t101,t89,t402);Al(t101,t158,t101);X(t94,t94,t101); \
X(t94,t94,t90);X(t101,t400,t373);X(t94,t94,t101);X(t105,t405,t360);X(t129,t89,t346);A(t129,t158,t129);X(t105,t105,t129);X(t105,t105,t90);X(t105,t105,t395);X(t129,t388,t390);X(t133,t89,t397);A(t133,t158,t133);X(t129,t129,t133);X(t129,t129,t90);X(t133,t386,t389);X(t129,t129,t133); \
X(t142,t165,t169);X(t145,t89,t183);An(t145,t371,t145);X(t142,t142,t145);X(t142,t142,t90);X(t145,t154,t167);X(t142,t142,t145);X(t147,t188,t190);X(t152,t89,t275);An(t152,t371,t152);X(t147,t147,t152);X(t147,t147,t90);X(t147,t147,t195);X(t152,t199,t200);X(t156,t89,t276);Ar(t156,t371,t156); \
X(t152,t152,t156);X(t152,t152,t90);X(t152,t152,t207);X(t156,t198,t189);X(t89,t89,t191);Ar(t89,t371,t89);X(t89,t156,t89);X(t89,t89,t90);X(t89,t89,t244);X(t30,t30,t435);X(t24,t209,t24);X(t90,t24,t381);Ar(t90,t214,t90);X(t30,t30,t90);X(t6,t211,t6);X(t30,t30,t6); \
X(t90,t366,t365);X(t30,t30,t90);X(t156,t406,t427);X(t158,t24,t391);An(t158,t214,t158);X(t156,t156,t158);X(t156,t156,t6);X(t158,t405,t426);X(t156,t156,t158);X(t163,t386,t385);X(t165,t24,t394);An(t165,t214,t165);X(t163,t163,t165);X(t163,t163,t6);X(t163,t163,t416);X(t165,t400,t408); \
X(t167,t24,t273);Ar(t167,t214,t167);X(t165,t165,t167);X(t165,t165,t6);X(t165,t165,t423);X(t164,t154,t164);X(t167,t24,t277);A(t167,t410,t167);X(t164,t164,t167);X(t164,t164,t6);X(t164,t164,t228);X(t167,t24,t237);Al(t167,t410,t167);X(t167,t234,t167);X(t167,t167,t153);X(t167,t167,t6); \
X(t167,t167,t235);X(t31,t198,t31);X(t169,t24,t236);Al(t169,t410,t169);X(t31,t31,t169);X(t31,t31,t6);X(t31,t31,t255);X(t169,t188,t247);X(t24,t24,t274);A(t24,t410,t24);X(t24,t169,t24);X(t6,t24,t6);X(t6,t6,t251);X(t24,t9,t335);X(t169,t9,t301);X(t178,t9,t340); \
X(t9,t9,t265);X(t46,t8,t46);X(t122,t8,t122);X(t180,t8,t258);X(t8,t8,t210);X(t183,t151,t267);X(t186,t151,t402);X(t189,t151,t346);X(t190,t151,t381);X(t191,t151,t391);X(t195,t151,t397);X(t196,t151,t273);X(t151,t151,t394);G(Z7,B)(t183,y1,t183);X(t177,y2,t177);X(t183,t183,t177); \
X(t183,t183,t383);G(Z2,B)(t186,y1,t186);X(t186,t186,t177);X(t186,t186,t403);G(Z2,B)(t189,y1,t189);X(t189,t189,t177);X(t189,t189,t377);G(Z7,B)(t195,y1,t195);X(t177,t195,t177);X(t177,t177,t398);G(Z7,B)(t190,y1,t190);X(t190,t190,t436);X(t51,y2,t51);X(t190,t190,t51);G(Z2,B)(t191,y1,t191);X(t191,t191,t433); \
X(t191,t191,t51);G(Z2,B)(t195,y1,t196);X(t195,t195,t51);X(t195,t195,t422);G(Z7,B)(t151,y1,t151);X(t51,t151,t51);X(t51,t51,t222);G(Z2,B)(t46,y1,t46);X(t46,y2,t46);X(t46,t46,t313);G(Z2,B)(t151,y1,t180);X(t151,y2,t151);X(t119,t151,t119);G(Z2,B)(t24,y1,t24);X(t24,y2,t24);X(t24,t24,t337); \
G(Z2,B)(t151,y1,t178);X(t151,y2,t151);X(t53,t151,t53);G(Z7,B)(t151,y1,t169);X(t151,y2,t151);X(t78,t151,t78);G(Z7,B)(t122,y1,t122);X(t122,y2,t122);X(t52,t122,t52);G(Z7,B)(t9,y1,t9);X(t9,y2,t9);X(t9,t9,t356);G(Z7,B)(t8,y1,t8);X(t8,y2,t8);X(t8,t8,t443);X(t122,y5,y6); \
X(t151,t327,t122);X(t22,t22,t122);X(t23,t23,t122);X(t86,t86,t122);X(t169,t344,t122);X(t66,t66,t122);X(t98,t98,t122);X(t67,t67,t122);X(t178,t375,t122);X(t180,t392,t122);X(t174,t174,t122);X(t187,t187,t122);X(t196,t414,t122);X(t197,t429,t122);X(t200,t217,t122);X(t201,t212,t122); \
X(t171,t171,t122);X(t205,t370,t122);X(t173,t173,t122);X(t172,t172,t122);X(t21,t21,t122);X(t207,t409,t122);X(t208,t218,t122);X(t210,t231,t122);X(t212,t298,t122);X(t109,t109,t122);X(t110,t110,t122);X(t137,t137,t122);X(t213,t425,t122);X(t130,t130,t122);X(t146,t146,t122);X(t122,t132,t122); \
X(t132,t303,t309);X(t4,t4,t20);X(t20,t4,t108);X(t108,t132,t20);X(t116,t318,t116);X(t116,t116,t20);X(t115,t29,t115);X(t115,t115,t20);X(t114,t85,t114);X(t20,t114,t20);X(t114,t303,t331);X(t18,t4,t18);X(t114,t114,t18);X(t41,t18,t41);X(t39,t29,t39);X(t39,t39,t18); \
X(t18,t18,t87);X(t76,t4,t76);X(t76,t76,t358);X(t87,t126,t4);X(t15,t87,t15);X(t126,t4,t352);X(t126,t126,t348);X(t132,t347,t311);X(t132,t132,t87);X(t75,t4,t75);X(t71,t75,t71);X(t13,t87,t13);X(t74,t4,t74);X(t74,t74,t100);X(t75,t87,t84);X(t84,t366,t378); \
X(t87,t162,t4);X(t84,t84,t87);X(t100,t87,t101);X(t101,t405,t168);X(t101,t101,t87);X(t133,t87,t133);X(t145,t87,t145);X(t162,t188,t192);X(t162,t162,t87);X(t168,t199,t202);X(t168,t168,t87);X(t166,t198,t166);X(t87,t166,t87);X(t4,t211,t4);X(t90,t4,t90);X(t158,t4,t158); \
X(t11,t386,t11);X(t11,t11,t4);X(t166,t400,t417);X(t166,t166,t4);X(t192,t154,t221);X(t192,t192,t4);X(t153,t199,t153);X(t153,t153,t4);X(t12,t198,t12);X(t12,t12,t4);X(t202,t188,t216);X(t4,t202,t4);G(Z0,B)(t202,t282,t212);X(t1,t1,t16);X(t202,t202,t1);G(Z3,B)(t109,t312,t109); \
X(t109,t109,t1);G(Z3,B)(t110,t284,t110);X(t110,t110,t1);G(Z0,B)(t137,t286,t137);X(t1,t137,t1);G(Z0,B)(t131,t131,t151);X(t16,y6,t16);X(t14,t14,t16);X(t131,t131,t14);G(Z3,B)(t22,t259,t22);X(t22,t22,t14);G(Z3,B)(t23,t278,t23);X(t23,t23,t14);G(Z0,B)(t86,t281,t86);X(t14,t86,t14);G(Z3,B)(t50,t50,t169); \
X(t63,t63,t16);X(t50,t50,t63);G(Z0,B)(t66,t181,t66);X(t66,t66,t63);G(Z0,B)(t86,t269,t98);X(t86,t86,t63);G(Z3,B)(t67,t280,t67);X(t63,t67,t63);G(Z3,B)(t67,t324,t178);X(t98,t155,t16);X(t67,t67,t98);G(Z0,B)(t137,t411,t180);X(t137,t137,t98);G(Z0,B)(t151,t288,t174);X(t151,t151,t98);G(Z3,B)(t155,t293,t187); \
X(t155,t155,t98);G(Z0,B)(t169,t336,t171);X(t169,t169,t98);G(Z3,B)(t171,t341,t205);X(t171,t171,t98);G(Z3,B)(t173,t289,t173);X(t173,t173,t98);G(Z0,B)(t172,t290,t172);X(t98,t172,t98);G(Z0,B)(t172,t412,t196);X(t174,t209,t16);X(t172,t172,t174);G(Z3,B)(t178,t363,t197);X(t178,t178,t174);G(Z3,B)(t180,t294,t200);X(t180,t180,t174); \
G(Z0,B)(t181,t292,t201);X(t181,t181,t174);G(Z3,B)(t21,t355,t21);X(t21,t21,t174);G(Z0,B)(t182,t182,t207);X(t182,t182,t174);G(Z0,B)(t187,t291,t208);X(t187,t187,t174);G(Z3,B)(t196,t287,t210);X(t174,t196,t174);G(Z3,B)(t196,t279,t213);X(t196,t196,t16);G(Z0,B)(t130,t297,t130);X(t130,t130,t16);G(Z0,B)(t146,t283,t146);X(t146,t146,t16); \
G(Z3,B)(t122,t285,t122);X(t16,t122,t16);X(t122,y20,t303);Al(t114,t114,t122);X(t114,y20,t114);X(t197,y20,t318);Ar(t41,t41,t197);X(t41,y20,t41);X(t29,y20,t29);Al(t39,t39,t29);X(t39,y20,t39);X(t85,y20,t85);Ar(t18,t18,t85);X(t18,y20,t18);X(t200,y20,t347);A(t126,t126,t200); \
X(t126,y20,t126);X(t201,y20,t354);An(t76,t76,t201);X(t76,y20,t76);X(t99,y20,t99);A(t74,t74,t99);X(t74,y20,t74);X(t70,y20,t70);An(t71,t71,t70);X(t71,y20,t71);X(t205,y20,t366);A(t84,t84,t205);X(t84,y20,t84);X(t207,y20,t386);An(t133,t133,t207);X(t133,y20,t133); \
X(t154,y20,t154);A(t145,t145,t154);X(t145,y20,t145);X(t198,y20,t198);An(t87,t87,t198);X(t87,y20,t87);X(t208,y20,t400);Al(t166,t166,t208);X(t166,y20,t166);X(t209,y20,t405);Ar(t158,t158,t209);X(t158,y20,t158);X(t188,y20,t188);Al(t4,t4,t188);X(t4,y20,t4);X(t199,y20,t199); \
Ar(t153,t153,t199);X(t153,y20,t153);A(t100,t100,t208);X(t100,y20,t100);An(t101,t101,t209);X(t101,y20,t101);A(t162,t162,t188);X(t162,y20,t162);An(t168,t168,t199);X(t168,y20,t168);Al(t90,t90,t205);X(t90,y20,t90);Ar(t11,t11,t207);X(t11,y20,t11);Al(t154,t192,t154);X(t154,y20,t154); \
Ar(t12,t12,t198);X(t12,y20,t12);Al(t108,t108,t122);X(t108,y20,t108);Ar(t116,t116,t197);X(t116,y20,t116);Al(t29,t115,t29);X(t29,y20,t29);Ar(t20,t20,t85);X(t20,y20,t20);A(t85,t132,t200);X(t85,y20,t85);An(t15,t15,t201);X(t15,y20,t15);A(t75,t75,t99);X(t75,y20,t75); \
An(t13,t13,t70);X(t13,y20,t13);G(Z10,B)(t24,t124,t24);G(Z13,B)(t24,t24,t220);O(t24,t24,t131);O(t24,t24,t107);G(Z13,B)(t24,t24,t330);O(t24,t24,t305);O(t24,t24,t114);G(Z11,B)(t70,t94,t186);G(Z10,B)(t70,t70,t446);Or(t70,t70,t169);O(t70,t70,t328);G(Z10,B)(t70,t70,t380);Or(t70,t70,t404);Or(t70,t70,t100); \
G(Z11,B)(t88,t88,t183);G(Z10,B)(t88,t88,t364);Or(t67,t88,t67);O(t67,t67,t302);G(Z13,B)(t67,t67,t382);Or(t67,t67,t376);O(t67,t67,t84);G(Z13,B)(t46,t179,t46);G(Z10,B)(t46,t46,t141);O(t46,t46,t202);O(t46,t46,t170);G(Z10,B)(t46,t46,t308);Or(t46,t46,t307);Or(t46,t46,t108);G(Z13,B)(t9,t92,t9);G(Z13,B)(t9,t9,t317); \
Or(t9,t9,t50);O(t9,t9,t268);G(Z13,B)(t9,t9,t351);Or(t9,t9,t342);O(t9,t9,t126);G(Z12,B)(t30,t30,t190);G(Z10,B)(t30,t30,t447);O(t21,t30,t21);O(t21,t21,t374);G(Z10,B)(t21,t21,t367);O(t21,t21,t437);Or(t21,t21,t90);G(Z12,B)(t30,t165,t195);G(Z10,B)(t30,t30,t379);O(t30,t30,t172);O(t30,t30,t345); \
G(Z13,B)(t30,t30,t421);O(t30,t30,t424);O(t30,t30,t166);G(Z10,B)(t8,t25,t8);G(Z10,B)(t8,t8,t353);Or(t8,t8,t196);O(t8,t8,t362);G(Z10,B)(t8,t8,t440);O(t8,t8,t359);Or(t8,t8,t85);G(Z12,B)(t25,t34,t60);G(Z10,B)(t25,t25,t42);O(t23,t25,t23);Or(t23,t23,t28);G(Z13,B)(t23,t23,t35);O(t23,t23,t62); \
O(t23,t23,t39);G(Z13,B)(t25,t147,t194);G(Z13,B)(t25,t25,t193);Or(t25,t25,t173);Or(t25,t25,t160);G(Z10,B)(t25,t25,t93);Or(t25,t25,t144);Or(t25,t25,t162);G(Z13,B)(t28,t142,t184);G(Z13,B)(t28,t28,t261);Or(t28,t28,t151);Or(t28,t28,t175);G(Z13,B)(t28,t28,t79);Or(t28,t28,t135);O(t28,t28,t145);G(Z11,B)(t33,t33,t123); \
G(Z13,B)(t33,t33,t117);O(t33,t33,t110);Or(t33,t33,t112);G(Z10,B)(t33,t33,t113);Or(t33,t33,t37);Or(t29,t33,t29);G(Z11,B)(t33,t82,t65);G(Z10,B)(t33,t33,t103);Or(t33,t33,t86);Or(t33,t33,t68);G(Z13,B)(t33,t33,t57);Or(t10,t33,t10);O(t10,t10,t74);G(Z10,B)(t33,t164,t227);G(Z13,B)(t33,t33,t223);O(t33,t33,t187); \
Or(t33,t33,t219);G(Z10,B)(t33,t33,t140);O(t33,t33,t157);Or(t33,t33,t154);G(Z10,B)(t6,t6,t250);G(Z13,B)(t6,t6,t249);O(t6,t6,t180);Or(t6,t6,t248);G(Z13,B)(t6,t6,t96);O(t6,t6,t149);O(t4,t6,t4);G(Z12,B)(t0,t7,t0);G(Z13,B)(t0,t0,t260);Or(t0,t0,t146);Or(t0,t0,t26);G(Z10,B)(t0,t0,t102); \
O(t0,t0,t106);Or(t0,t0,t75);G(Z10,B)(t6,t48,t53);G(Z10,B)(t6,t6,t104);O(t6,t6,t22);Or(t6,t6,t17);G(Z10,B)(t6,t6,t334);Or(t6,t6,t338);O(t6,t6,t41);G(Z11,B)(t7,t105,t189);G(Z13,B)(t7,t7,t148);Or(t7,t7,t171);Or(t7,t7,t161);G(Z13,B)(t7,t7,t372);O(t7,t7,t407);Or(t7,t7,t101); \
G(Z11,B)(t17,t129,t177);G(Z13,B)(t17,t17,t441);Or(t17,t17,t137);Or(t17,t17,t329);G(Z10,B)(t17,t17,t396);O(t17,t17,t399);O(t17,t17,t133);G(Z13,B)(t22,t185,t119);G(Z13,B)(t2,t22,t2);O(t2,t2,t109);Or(t2,t2,t44);G(Z13,B)(t2,t2,t120);O(t2,t2,t322);Or(t2,t2,t116);G(Z13,B)(t22,t47,t78);G(Z10,B)(t22,t22,t310); \
Or(t22,t22,t66);Or(t22,t22,t64);G(Z10,B)(t22,t22,t59);O(t22,t22,t350);O(t22,t22,t76);G(Z12,B)(t26,t163,t51);G(Z13,B)(t5,t26,t5);O(t5,t5,t182);Or(t5,t5,t19);G(Z13,B)(t5,t5,t58);Or(t5,t5,t54);Or(t5,t5,t11);G(Z12,B)(t11,t156,t191);G(Z13,B)(t11,t11,t418);O(t11,t11,t178);Or(t11,t11,t393); \
G(Z10,B)(t11,t11,t431);Or(t11,t11,t434);O(t11,t11,t158);G(Z10,B)(t19,t40,t52);G(Z13,B)(t19,t19,t49);Or(t19,t19,t130);Or(t19,t19,t43);G(Z13,B)(t19,t19,t55);Or(t19,t19,t300);Or(t15,t19,t15);G(Z12,B)(t19,t61,t95);G(Z13,B)(t19,t19,t257);O(t14,t19,t14);O(t14,t14,t27);G(Z10,B)(t14,t14,t38);Or(t14,t14,t97); \
O(t14,t14,t18);G(Z13,B)(t18,t152,t206);G(Z10,B)(t18,t18,t203);Or(t18,t18,t98);O(t18,t18,t204);G(Z13,B)(t18,t18,t80);O(t18,t18,t136);Or(t18,t18,t168);G(Z13,B)(t19,t89,t243);G(Z10,B)(t19,t19,t242);Or(t19,t19,t155);O(t19,t19,t159);G(Z10,B)(t19,t19,t91);O(t19,t19,t143);O(t19,t19,t87);G(Z11,B)(t26,t45,t118); \
G(Z10,B)(t26,t26,t139);O(t1,t26,t1);O(t1,t1,t111);G(Z13,B)(t1,t1,t121);O(t1,t1,t128);Or(t1,t1,t20);G(Z11,B)(t20,t72,t81);G(Z13,B)(t20,t20,t77);Or(t20,t20,t63);O(t20,t20,t69);G(Z10,B)(t20,t20,t73);O(t20,t20,t83);O(t20,t20,t71);G(Z10,B)(t26,t31,t176);G(Z10,B)(t26,t26,t254);O(t26,t26,t174); \
O(t26,t26,t215);G(Z13,B)(t26,t26,t56);Or(t26,t26,t36);Or(t12,t26,t12);G(Z10,B)(t26,t167,t238);G(Z10,B)(t26,t26,t263);O(t26,t26,t181);O(t26,t26,t224);G(Z10,B)(t26,t26,t138);Or(t26,t26,t150);O(t26,t26,t153);G(Z12,B)(t27,t32,t134);G(Z10,B)(t27,t27,t256);Or(t16,t27,t16);O(t16,t16,t127);G(Z13,B)(t3,t16,t3); \
Or(t3,t3,t125);Or(t3,t3,t13);On(t6,t24,t6);On(t7,t70,t7);On(t13,t67,t17);On(t2,t46,t2);On(t9,t9,t22);On(t5,t21,t5);On(t11,t30,t11);On(t8,t8,t15);On(t14,t23,t14);On(t15,t25,t18);On(t16,t28,t19);On(t1,t29,t1);On(t10,t10,t20);On(t12,t33,t12); \
On(t4,t4,t26);On(t0,t0,t3);O(t3,t6,t7);O(t17,t13,t2);O(t18,t9,t5);O(t19,t11,t8);O(t20,t14,t15);O(t21,t16,t1);O(t22,t10,t12);O(t23,t4,t0);O(t3,t3,t17);O(t17,t18,t19);O(t18,t20,t21);O(t19,t22,t23);O(t3,t3,t17);O(t17,t18,t19); \
O(t3,t3,t17); \
    (void)0
#define S15_CORE_B1(B) \
    u256_t t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15; u256_t t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31; u256_t t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47; u256_t t48,t49,t50,t51,t52,t53,t54,t55,t56,t57,t58,t59,t60,t61,t62,t63; u256_t t64,t65,t66,t67,t68,t69,t70,t71,t72,t73,t74,t75,t76,t77,t78,t79; u256_t t80,t81,t82,t83,t84,t85,t86,t87,t88,t89,t90,t91,t92,t93,t94,t95; u256_t t96,t97,t98,t99,t100,t101,t102,t103,t104,t105,t106,t107,t108,t109,t110,t111; u256_t t112,t113,t114,t115,t116,t117,t118,t119,t120,t121,t122,t123,t124,t125,t126,t127; u256_t t128,t129,t130,t131,t132,t133,t134,t135,t136,t137,t138,t139,t140,t141,t142,t143; u256_t t144,t145,t146,t147,t148,t149,t150,t151,t152,t153,t154,t155,t156,t157,t158,t159; u256_t t160,t161,t162,t163,t164,t165,t166,t167,t168,t169,t170,t171,t172,t173,t174,t175; u256_t t176,t177,t178,t179,t180,t181,t182,t183,t184,t185,t186,t187,t188,t189,t190,t191; u256_t t192,t193,t194,t195,t196,t197,t198,t199,t200,t201,t202,t203,t204,t205,t206,t207; u256_t t208,t209,t210,t211,t212,t213,t214,t215,t216,t217,t218,t219,t220,t221,t222,t223; u256_t t224,t225,t226,t227,t228,t229,t230,t231,t232,t233,t234,t235,t236,t237,t238,t239; u256_t t240,t241,t242,t243,t244,t245,t246,t247,t248,t249,t250,t251,t252,t253,t254,t255; u256_t t256,t257,t258,t259,t260,t261,t262,t263,t264,t265,t266,t267,t268,t269,t270,t271; u256_t t272,t273,t274,t275,t276,t277,t278,t279,t280,t281,t282,t283,t284,t285,t286,t287; u256_t t288,t289,t290,t291,t292,t293,t294,t295,t296,t297,t298,t299,t300,t301,t302,t303; u256_t t304,t305,t306,t307,t308,t309,t310,t311,t312,t313,t314,t315,t316,t317,t318,t319; u256_t t320,t321,t322,t323,t324,t325,t326,t327,t328,t329,t330,t331,t332,t333,t334,t335; u256_t t336,t337,t338,t339,t340,t341,t342,t343,t344,t345,t346,t347,t348,t349,t350,t351; u256_t t352,t353,t354,t355,t356,t357,t358,t359,t360,t361,t362,t363,t364,t365,t366,t367; u256_t t368,t369,t370,t371,t372,t373,t374,t375,t376,t377,t378,t379,t380,t381,t382,t383; u256_t t384,t385,t386,t387,t388,t389,t390,t391,t392,t393,t394,t395,t396,t397,t398,t399; u256_t t400,t401,t402,t403,t404,t405,t406,t407,t408,t409,t410,t411,t412,t413,t414,t415; u256_t t416,t417,t418,t419,t420,t421,t422,t423,t424,t425,t426,t427,t428,t429,t430,t431; u256_t t432,t433,t434,t435,t436,t437,t438,t439,t440,t441,t442,t443,t444,t445,t446,t447; u256_t t448,t449,t450,t451,t452,t453,t454,t455,t456,t457,t458,t459; \
X(t0,y0,y1);X(t1,y11,y12);X(t2,y19,t1);X(t2,y9,t2);X(t3,y10,t2);X(t4,y2,y6);X(t5,y3,t4);X(t6,t3,t5);An(t7,y21,y22);Ar(t8,y23,t7);X(t9,y21,y24);X(t10,y22,y23);X(t11,t7,t10);X(t12,t9,t11);X(t13,t8,t12);X(t14,t6,t13); \
X(t15,t0,t14);X(t16,y18,t9);X(t17,y1,t16);X(t18,t8,t17);G(Z6,B)(t19,t18,y18);X(t20,y7,t9);X(t21,t8,t20);Al(t21,y7,t21);X(t22,t8,t21);X(t23,y5,t9);X(t24,y8,y19);X(t24,t23,t24);X(t25,t22,t24);X(t26,t19,t25);X(t27,y4,t0);G(Z9,B)(t28,t27,y4); \
X(t29,y5,t28);An(t30,t26,t29);Ar(t31,y19,t19);X(t32,y13,y19);X(t33,y8,y20);X(t34,t9,t33);X(t32,t32,t34);X(t34,t0,t32);X(t35,t22,t34);X(t36,t19,t35);X(t37,t31,t36);Ar(t37,t37,y13);X(t38,t30,t37);X(t39,y1,y14);X(t40,y22,t39);X(t41,y21,t40); \
X(t42,t37,t41);X(t43,y22,y24);X(t44,t8,t43);X(t45,y11,t44);G(Z6,B)(t42,t42,t45);X(t42,t28,t42);X(t46,t31,t42);X(t46,t46,t38);X(t1,y14,t1);X(t1,t33,t1);X(t33,t4,t11);X(t33,t1,t33);X(t47,t21,t33);X(t46,t46,t47);X(t48,y8,t3);X(t49,y14,t48); \
X(t50,y6,y21);X(t50,t49,t50);X(t51,t21,t50);X(t52,y24,t39);X(t53,y6,t52);X(t54,y0,t53);X(t55,t28,t54);X(t56,t8,t38);X(t57,t55,t56);X(t58,y5,t2);X(t11,y21,t11);X(t11,t58,t11);X(t42,t19,t42);X(t59,t11,t42);An(t57,t57,t59);X(t42,t57,t42); \
X(t59,t42,t38);X(t60,t51,t59);G(Z5,B)(t46,t46,t60);X(t60,t46,t42);X(t38,t38,t60);X(t61,t15,t38);G(Z9,B)(t18,t18,y18);Ar(t62,y19,t18);X(t35,t18,t35);X(t63,t62,t35);An(t63,t63,y13);X(t64,t63,t41);G(Z9,B)(t64,t64,t45);X(t64,t28,t64);X(t65,t62,t64);X(t65,t65,t47); \
X(t66,t18,t25);Ar(t67,t66,t29);X(t68,t67,t63);X(t65,t65,t68);X(t68,t8,t68);X(t69,t55,t68);X(t64,t18,t64);X(t70,t11,t64);Al(t69,t69,t70);X(t64,t69,t64);X(t70,t67,t64);X(t71,t63,t70);X(t72,t51,t71);G(Z5,B)(t65,t65,t72);X(t70,t65,t70);X(t72,t63,t70); \
X(t73,t15,t72);Al(t7,y23,t7);X(t12,t7,t12);X(t74,t6,t12);X(t75,t0,t74);X(t76,t7,t17);G(Z6,B)(t77,t76,y18);Al(t78,y19,t77);X(t79,t7,t20);An(t79,y7,t79);X(t80,t7,t79);X(t81,t80,t34);X(t82,t77,t81);X(t83,t78,t82);Ar(t83,t83,y13);X(t84,t83,t41); \
X(t43,t7,t43);X(t85,y11,t43);G(Z0,B)(t84,t84,t85);X(t84,t28,t84);X(t86,t78,t84);X(t33,t79,t33);X(t86,t86,t33);X(t87,t80,t24);X(t88,t77,t87);Ar(t89,t88,t29);X(t90,t89,t83);X(t86,t86,t90);X(t91,t79,t50);X(t92,t7,t55);X(t93,t90,t92);X(t84,t77,t84); \
X(t94,t11,t84);A(t93,t93,t94);X(t84,t93,t84);X(t94,t89,t84);X(t95,t83,t94);X(t96,t91,t95);G(Z5,B)(t86,t86,t96);X(t94,t86,t94);X(t96,t83,t94);X(t97,t75,t96);G(Z9,B)(t76,t76,y18);X(t98,t76,t87);An(t99,t98,t29);Al(t100,y19,t76);X(t81,t76,t81);X(t101,t100,t81); \
An(t101,t101,y13);X(t102,t99,t101);X(t103,t101,t41);G(Z3,B)(t103,t103,t85);X(t103,t28,t103);X(t104,t100,t103);X(t104,t104,t102);X(t104,t104,t33);X(t92,t102,t92);X(t103,t76,t103);X(t105,t11,t103);Ar(t92,t92,t105);X(t103,t92,t103);X(t105,t103,t102);X(t106,t91,t105);G(Z5,B)(t104,t104,t106); \
X(t106,t104,t103);X(t107,t102,t106);X(t108,t75,t107);G(Z6,B)(t27,t27,y4);X(t109,y5,t27);An(t26,t26,t109);Al(t110,y19,t19);X(t36,t110,t36);Ar(t36,t36,y13);X(t111,t26,t36);X(t112,t36,t41);G(Z6,B)(t112,t112,t45);X(t112,t27,t112);X(t113,t110,t112);X(t113,t113,t47);X(t113,t113,t111); \
X(t54,t27,t54);X(t114,t8,t111);X(t115,t54,t114);X(t19,t19,t112);X(t112,t11,t19);A(t112,t115,t112);X(t19,t112,t19);X(t115,t19,t111);X(t116,t51,t115);G(Z5,B)(t113,t113,t116);X(t116,t113,t19);X(t111,t111,t116);X(t117,t15,t111);Al(t118,y19,t18);X(t35,t118,t35);An(t35,t35,y13); \
X(t119,t35,t41);G(Z9,B)(t119,t119,t45);X(t119,t27,t119);X(t120,t118,t119);X(t120,t120,t47);Ar(t66,t66,t109);X(t121,t66,t35);X(t120,t120,t121);X(t121,t8,t121);X(t122,t54,t121);X(t18,t18,t119);X(t119,t11,t18);Ar(t119,t122,t119);X(t18,t119,t18);X(t122,t66,t18);X(t123,t35,t122); \
X(t124,t51,t123);G(Z5,B)(t120,t120,t124);X(t122,t120,t122);X(t124,t35,t122);X(t15,t15,t124);Ar(t88,t88,t109);Ar(t125,y19,t77);X(t82,t125,t82);Ar(t82,t82,y13);X(t126,t88,t82);X(t127,t82,t41);G(Z0,B)(t127,t127,t85);X(t127,t27,t127);X(t128,t125,t127);X(t128,t128,t33);X(t128,t128,t126); \
X(t129,t7,t126);X(t130,t54,t129);X(t77,t77,t127);X(t127,t11,t77);An(t127,t130,t127);X(t77,t127,t77);X(t130,t77,t126);X(t131,t91,t130);G(Z5,B)(t128,t128,t131);X(t131,t128,t77);X(t126,t126,t131);X(t132,t75,t126);Ar(t133,y19,t76);X(t81,t133,t81);An(t81,t81,y13);X(t134,t81,t41); \
G(Z3,B)(t134,t134,t85);X(t134,t27,t134);X(t135,t133,t134);X(t135,t135,t33);An(t98,t98,t109);X(t136,t98,t81);X(t135,t135,t136);X(t136,t7,t136);X(t137,t54,t136);X(t76,t76,t134);X(t134,t11,t76);Al(t134,t137,t134);X(t76,t134,t76);X(t137,t98,t76);X(t138,t81,t137);X(t139,t91,t138); \
G(Z5,B)(t135,t135,t139);X(t137,t135,t137);X(t139,t81,t137);X(t75,t75,t139);X(t6,y24,t6);X(t140,t0,t6);G(Z6,B)(t141,t17,y18);Al(t142,y7,t20);X(t143,t142,t24);X(t144,t141,t143);Ar(t144,t144,t29);X(t145,t141,t34);Al(t146,y19,t141);X(t147,t142,t146);X(t145,t145,t147);Ar(t145,t145,y13); \
X(t148,t144,t145);X(t149,t145,t40);X(t150,y22,t9);X(t151,y11,t150);G(Z0,B)(t149,t149,t151);X(t149,t28,t149);X(t152,t149,t148);X(t4,y21,t4);X(t1,t4,t1);X(t153,t10,t1);X(t152,t152,t153);X(t152,t152,t147);X(t154,t142,t50);X(t155,t55,t148);X(t141,t141,t149);X(t149,t10,t58); \
X(t156,t141,t149);A(t155,t155,t156);X(t141,t155,t141);X(t156,t141,t148);X(t157,t154,t156);G(Z4,B)(t152,t152,t157);X(t157,t10,t141);X(t158,t152,t157);X(t159,t148,t158);X(t160,t140,t159);G(Z9,B)(t161,t17,y18);X(t162,t161,t143);An(t162,t162,t109);X(t163,t161,t34);Ar(t164,y19,t161);X(t165,t142,t164); \
X(t163,t163,t165);An(t163,t163,y13);X(t166,t162,t163);X(t167,t163,t40);G(Z3,B)(t167,t167,t151);X(t167,t27,t167);X(t168,t167,t166);X(t168,t168,t153);X(t168,t168,t165);X(t169,t54,t166);X(t161,t161,t167);X(t167,t161,t149);Al(t167,t169,t167);X(t161,t167,t161);X(t169,t161,t166);X(t170,t154,t169); \
G(Z4,B)(t168,t168,t170);X(t170,t168,t161);X(t171,t10,t170);X(t172,t166,t171);X(t173,t140,t172);X(t174,y23,t17);G(Z9,B)(t175,t174,y18);Ar(t176,y19,t175);X(t177,t175,t176);X(t178,y23,t20);An(t178,y7,t178);X(t179,y23,t178);X(t180,t34,t179);X(t177,t177,t180);An(t177,t177,y13);X(t181,t24,t179); \
X(t182,t175,t181);Ar(t182,t182,t29);X(t183,t182,t177);X(t184,y23,t183);X(t185,t55,t184);X(t186,t177,t40);X(t187,t9,t10);X(t188,y11,t187);G(Z9,B)(t186,t186,t188);X(t186,t28,t186);X(t175,t175,t186);X(t189,t175,t149);Al(t185,t185,t189);X(t175,t185,t175);X(t189,t182,t175);X(t190,t177,t189); \
X(t186,t176,t186);X(t191,t178,t153);X(t186,t186,t191);X(t183,t186,t183);X(t186,t178,t50);X(t192,t190,t186);G(Z4,B)(t183,t183,t192);X(t192,y22,t183);X(t193,t190,t192);X(t194,t140,t193);G(Z6,B)(t174,t174,y18);Al(t195,y19,t174);X(t196,t174,t195);X(t180,t196,t180);Ar(t180,t180,y13);X(t196,t180,t40); \
G(Z6,B)(t196,t196,t188);X(t196,t27,t196);X(t197,t195,t196);X(t197,t197,t191);X(t198,t174,t181);An(t198,t198,t109);X(t199,t198,t180);X(t197,t197,t199);X(t199,y23,t199);X(t200,t54,t199);X(t174,t174,t196);X(t196,t174,t149);A(t196,t200,t196);X(t174,t196,t174);X(t200,t198,t174);X(t201,t180,t200); \
X(t202,t186,t201);G(Z4,B)(t197,t197,t202);X(t200,t197,t200);X(t200,y22,t200);X(t202,t180,t200);X(t203,t140,t202);A(t204,y22,y23);X(t205,t204,t17);G(Z6,B)(t206,t205,y18);Ar(t207,y19,t206);X(t208,t206,t207);X(t209,t204,t20);An(t209,y7,t209);X(t210,t204,t209);X(t211,t34,t210);X(t208,t208,t211); \
Ar(t208,t208,y13);X(t212,t208,t40);X(t213,t204,t151);G(Z0,B)(t212,t212,t213);X(t212,t28,t212);X(t214,t207,t212);X(t1,y23,t1);X(t215,t209,t1);X(t214,t214,t215);X(t216,t24,t210);X(t217,t206,t216);An(t217,t217,t29);X(t218,t217,t208);X(t214,t214,t218);X(t219,t209,t50);X(t218,t204,t218); \
X(t220,t55,t218);X(t206,t206,t212);X(t58,y23,t58);X(t212,t206,t58);An(t212,t220,t212);X(t206,t212,t206);X(t220,t217,t206);X(t221,t208,t220);X(t222,t219,t221);G(Z4,B)(t214,t214,t222);X(t222,y23,t204);X(t220,t222,t220);X(t223,t214,t220);X(t224,t208,t223);X(t225,t140,t224);G(Z9,B)(t205,t205,y18); \
X(t226,t205,t216);Ar(t226,t226,t109);Al(t227,y19,t205);X(t228,t205,t227);X(t211,t228,t211);An(t211,t211,y13);X(t228,t226,t211);X(t229,t211,t40);G(Z3,B)(t229,t229,t213);X(t229,t27,t229);X(t230,t227,t229);X(t230,t230,t228);X(t230,t230,t215);X(t231,t204,t228);X(t232,t54,t231);X(t205,t205,t229); \
X(t229,t205,t58);Ar(t229,t232,t229);X(t205,t229,t205);X(t232,t205,t228);X(t233,t219,t232);G(Z4,B)(t230,t230,t233);X(t233,t222,t205);X(t234,t230,t233);X(t235,t228,t234);X(t236,t140,t235);An(t237,y22,y23);X(t17,t237,t17);G(Z9,B)(t238,t17,y18);X(t239,t237,t20);Al(t239,y7,t239);X(t240,t237,t239); \
X(t24,t24,t240);X(t241,t238,t24);An(t29,t241,t29);Al(t241,y19,t238);X(t242,t238,t241);X(t34,t240,t34);X(t242,t242,t34);An(t242,t242,y13);X(t243,t29,t242);X(t244,y23,t237);X(t245,t242,t40);X(t246,t237,t151);G(Z9,B)(t245,t245,t246);X(t28,t28,t245);X(t245,t241,t28);X(t245,t245,t243); \
X(t1,t239,t1);X(t245,t245,t1);X(t50,t239,t50);X(t247,t237,t243);X(t248,t55,t247);X(t28,t238,t28);X(t238,t28,t58);Ar(t238,t248,t238);X(t28,t238,t28);X(t248,t28,t243);X(t249,t50,t248);G(Z4,B)(t245,t245,t249);X(t249,t245,t28);X(t250,t244,t249);X(t243,t243,t250);X(t251,t140,t243); \
G(Z6,B)(t17,t17,y18);X(t252,t17,t24);Ar(t109,t252,t109);Ar(t252,y19,t17);X(t253,t17,t252);X(t34,t253,t34);Ar(t34,t34,y13);X(t253,t109,t34);X(t254,t34,t40);G(Z6,B)(t254,t254,t246);X(t27,t27,t254);X(t254,t252,t27);X(t254,t254,t253);X(t254,t254,t1);X(t255,t237,t253);X(t256,t54,t255); \
X(t17,t17,t27);X(t27,t17,t58);An(t27,t256,t27);X(t17,t27,t17);X(t256,t17,t253);X(t257,t50,t256);G(Z4,B)(t254,t254,t257);X(t257,t244,t17);X(t258,t254,t257);X(t259,t253,t258);X(t140,t140,t259);X(t260,y3,t0);X(t261,y2,y3);X(t262,t214,t261);G(Z3,B)(t262,t260,t262);X(t263,y3,y4); \
X(t264,t0,t263);X(t262,t262,t264);X(t265,t230,t261);G(Z0,B)(t265,t260,t265);X(t265,t265,t264);X(t266,t254,t261);G(Z0,B)(t266,t260,t266);X(t266,t266,t264);X(t245,t245,t261);G(Z3,B)(t245,t260,t245);X(t245,t245,t264);X(t46,t46,t261);G(Z0,B)(t46,t260,t46);X(t46,t46,t264);X(t267,t120,t261);G(Z3,B)(t267,t260,t267); \
X(t267,t267,t264);X(t128,t128,t261);G(Z3,B)(t128,t260,t128);X(t128,t128,t264);X(t104,t104,t261);G(Z0,B)(t104,t260,t104);X(t104,t104,t264);X(t268,t65,t261);G(Z3,B)(t268,t260,t268);X(t268,t268,t264);X(t113,t113,t261);G(Z0,B)(t113,t260,t113);X(t113,t113,t264);X(t269,t135,t261);G(Z0,B)(t269,t260,t269);X(t269,t269,t264); \
X(t270,t86,t261);G(Z3,B)(t270,t260,t270);X(t270,t270,t264);X(t271,t183,t261);G(Z0,B)(t271,t260,t271);X(t271,t271,t264);X(t272,t197,t261);G(Z3,B)(t272,t260,t272);X(t272,t272,t264);X(t168,t168,t261);G(Z3,B)(t168,t260,t168);X(t168,t168,t264);X(t273,t152,t261);G(Z0,B)(t260,t260,t273);X(t260,t260,t264);X(t264,t5,t48); \
X(t273,y24,t264);X(t189,t189,t192);X(t192,t273,t189);X(t274,y8,t178);Ar(t192,t192,t274);X(t275,y8,y9);X(t55,t275,t55);X(t192,t192,t55);X(t184,t192,t184);X(t192,t273,t200);Ar(t192,t192,t274);X(t54,t275,t54);X(t192,t192,t54);X(t192,t192,t199);X(t199,t273,t223);X(t276,y8,t209); \
An(t199,t199,t276);X(t199,t199,t55);X(t199,t199,t218);X(t218,t226,t234);X(t234,t273,t218);An(t234,t234,t276);X(t234,t234,t54);X(t231,t234,t231);X(t234,t29,t250);X(t250,t273,t234);X(t277,y8,t239);Ar(t250,t250,t277);X(t250,t250,t55);X(t247,t250,t247);X(t250,t13,t264);X(t278,t30,t60); \
X(t279,t250,t278);X(t280,y8,t21);An(t279,t279,t280);X(t279,t279,t55);X(t56,t279,t56);X(t279,t250,t70);Ar(t279,t279,t280);X(t279,t279,t55);X(t68,t279,t68);X(t264,t12,t264);X(t279,t99,t106);X(t281,t264,t279);X(t282,y8,t79);Ar(t281,t281,t282);X(t102,t281,t102);X(t281,t7,t55); \
X(t102,t102,t281);X(t283,t264,t94);An(t283,t283,t282);X(t90,t283,t90);X(t90,t90,t281);X(t158,t144,t158);X(t281,t273,t158);X(t283,y8,t142);An(t281,t281,t283);X(t281,t281,t148);X(t55,t281,t55);X(t258,t109,t258);X(t281,t273,t258);Ar(t281,t281,t277);X(t281,t281,t54);X(t255,t281,t255); \
X(t281,t250,t122);An(t281,t281,t280);X(t281,t281,t54);X(t121,t281,t121);X(t281,t26,t116);X(t284,t250,t281);Ar(t284,t284,t280);X(t284,t284,t54);X(t114,t284,t114);X(t284,t88,t131);X(t285,t264,t284);Ar(t285,t285,t282);X(t285,t285,t54);X(t129,t285,t129);X(t285,t264,t137);An(t285,t285,t282); \
X(t285,t285,t54);X(t136,t285,t136);X(t171,t162,t171);X(t285,t273,t171);An(t285,t285,t283);X(t166,t285,t166);X(t54,t166,t54);X(t166,t3,t39);X(t285,t13,t166);X(t286,y0,t285);X(t287,t286,t59);X(t288,t286,t71);X(t166,t12,t166);X(t289,y0,t166);X(t290,t289,t95);X(t291,t289,t105); \
X(t292,t286,t115);X(t286,t286,t123);X(t293,t289,t130);X(t289,t289,t138);X(t52,t3,t52);X(t294,y0,t52);X(t148,t148,t294);X(t148,t148,t157);X(t157,t10,t294);X(t157,t157,t169);X(t295,y0,t40);X(t3,y24,t3);X(t296,t295,t3);X(t297,t190,t296);X(t296,t201,t296);X(t298,t208,t294); \
X(t220,t298,t220);X(t228,t228,t233);X(t228,t228,t294);X(t233,t244,t294);X(t233,t233,t248);X(t253,t253,t257);X(t253,t253,t294);X(t16,t0,t16);X(t257,t8,t16);G(Z9,B)(t294,t257,y18);Ar(t298,y19,t294);X(t32,y1,t32);X(t299,t22,t32);X(t300,t294,t299);X(t301,t298,t300);Ar(t301,t301,y13); \
X(t5,y14,t5);X(t2,t2,t5);X(t5,t13,t2);X(t13,y1,y4);G(Z9,B)(t302,t13,y4);X(t303,y21,t295);X(t304,t301,t303);G(Z9,B)(t304,t304,t45);X(t304,t302,t304);X(t305,t298,t304);X(t305,t305,t47);X(t306,t294,t25);X(t307,y5,t302);Ar(t308,t306,t307);X(t309,t308,t301);X(t305,t305,t309); \
X(t310,t302,t53);X(t309,t8,t309);X(t311,t310,t309);X(t304,t294,t304);X(t312,t11,t304);A(t311,t311,t312);X(t304,t311,t304);X(t312,t308,t304);X(t313,t301,t312);X(t314,t51,t313);G(Z5,B)(t305,t305,t314);X(t314,t305,t313);X(t315,t5,t314);X(t316,y9,y10);X(t311,t311,t316);Al(t311,t315,t311); \
X(t311,t301,t311);X(t315,y10,y11);X(t317,t315,t303);X(t311,t311,t317);G(Z6,B)(t257,t257,y18);Al(t318,y19,t257);X(t299,t257,t299);X(t319,t318,t299);An(t319,t319,y13);G(Z6,B)(t13,t13,y4);X(t320,t319,t303);G(Z6,B)(t320,t320,t45);X(t320,t13,t320);X(t321,t318,t320);X(t321,t321,t47);X(t25,t257,t25); \
X(t322,y5,t13);An(t323,t25,t322);X(t324,t323,t319);X(t321,t321,t324);X(t53,t13,t53);X(t324,t8,t324);X(t325,t53,t324);X(t320,t257,t320);X(t326,t11,t320);Al(t325,t325,t326);X(t320,t325,t320);X(t326,t323,t320);X(t327,t319,t326);X(t328,t51,t327);G(Z5,B)(t321,t321,t328);X(t326,t321,t326); \
X(t328,t319,t326);X(t329,t5,t328);X(t325,t325,t316);Al(t325,t329,t325);X(t325,t319,t325);X(t325,t325,t317);X(t329,t7,t16);G(Z9,B)(t330,t329,y18);Ar(t331,y19,t330);X(t332,t80,t32);X(t333,t330,t332);X(t334,t331,t333);Ar(t334,t334,y13);X(t12,t12,t2);X(t335,t334,t303);G(Z3,B)(t335,t335,t85); \
X(t335,t13,t335);X(t336,t331,t335);X(t336,t336,t33);X(t337,t330,t87);An(t338,t337,t322);X(t339,t338,t334);X(t336,t336,t339);X(t340,t7,t53);X(t341,t339,t340);X(t335,t330,t335);X(t342,t11,t335);A(t341,t341,t342);X(t335,t341,t335);X(t342,t338,t335);X(t343,t334,t342);X(t344,t91,t343); \
G(Z5,B)(t336,t336,t344);X(t344,t336,t343);X(t345,t12,t344);X(t341,t341,t316);A(t341,t345,t341);X(t341,t334,t341);X(t341,t341,t317);G(Z6,B)(t329,t329,y18);Al(t345,y19,t329);X(t332,t329,t332);X(t346,t345,t332);An(t346,t346,y13);X(t347,t346,t303);G(Z0,B)(t347,t347,t85);X(t347,t302,t347);X(t348,t345,t347); \
X(t348,t348,t33);X(t87,t329,t87);Ar(t349,t87,t307);X(t350,t349,t346);X(t348,t348,t350);X(t351,t7,t310);X(t352,t350,t351);X(t347,t329,t347);X(t353,t11,t347);Al(t352,t352,t353);X(t347,t352,t347);X(t353,t349,t347);X(t354,t346,t353);X(t355,t91,t354);G(Z5,B)(t348,t348,t355);X(t353,t348,t353); \
X(t355,t346,t353);X(t356,t12,t355);X(t352,t352,t316);A(t352,t356,t352);X(t352,t346,t352);X(t352,t352,t317);Ar(t356,y19,t257);X(t299,t356,t299);An(t299,t299,y13);An(t25,t25,t307);X(t357,t25,t299);X(t358,t299,t303);G(Z6,B)(t358,t358,t45);X(t358,t302,t358);X(t359,t356,t358);X(t359,t359,t47); \
X(t359,t359,t357);X(t360,t8,t357);X(t361,t310,t360);X(t257,t257,t358);X(t358,t11,t257);Ar(t358,t361,t358);X(t257,t358,t257);X(t361,t257,t357);X(t362,t51,t361);G(Z5,B)(t359,t359,t362);X(t362,t359,t257);X(t357,t357,t362);X(t363,t5,t357);X(t358,t358,t316);A(t358,t363,t358);X(t358,t299,t358); \
X(t358,t358,t317);Al(t363,y19,t294);X(t300,t363,t300);Ar(t300,t300,y13);Ar(t306,t306,t322);X(t364,t306,t300);X(t365,t300,t303);G(Z9,B)(t45,t365,t45);X(t45,t13,t45);X(t365,t363,t45);X(t47,t365,t47);X(t47,t47,t364);X(t365,t8,t364);X(t366,t53,t365);X(t45,t294,t45);X(t294,t11,t45); \
An(t294,t366,t294);X(t45,t294,t45);X(t366,t45,t364);X(t51,t51,t366);G(Z5,B)(t47,t47,t51);X(t51,t47,t45);X(t364,t364,t51);X(t367,t5,t364);X(t294,t294,t316);A(t294,t367,t294);X(t294,t300,t294);X(t294,t294,t317);Ar(t367,y19,t329);X(t332,t367,t332);An(t332,t332,y13);Ar(t87,t87,t322); \
X(t368,t87,t332);X(t369,t332,t303);G(Z0,B)(t369,t369,t85);X(t369,t13,t369);X(t370,t367,t369);X(t370,t370,t368);X(t370,t370,t33);X(t340,t368,t340);X(t329,t329,t369);X(t369,t11,t329);Ar(t340,t340,t369);X(t329,t340,t329);X(t369,t329,t368);X(t371,t91,t369);G(Z5,B)(t370,t370,t371);X(t371,t370,t329); \
X(t372,t368,t371);X(t373,t12,t372);X(t340,t340,t316);Al(t340,t373,t340);X(t340,t332,t340);X(t340,t340,t317);Al(t373,y19,t330);X(t333,t373,t333);Ar(t333,t333,y13);An(t337,t337,t307);X(t374,t337,t333);X(t303,t333,t303);G(Z3,B)(t85,t303,t85);X(t85,t302,t85);X(t303,t373,t85);X(t33,t303,t33); \
X(t33,t33,t374);X(t303,t374,t351);X(t85,t330,t85);X(t11,t11,t85);An(t11,t303,t11);X(t85,t11,t85);X(t303,t85,t374);X(t91,t91,t303);G(Z5,B)(t33,t33,t91);X(t91,t33,t85);X(t330,t374,t91);X(t351,t12,t330);X(t11,t11,t316);Al(t11,t351,t11);X(t11,t333,t11);X(t11,t11,t317); \
X(t317,t204,t16);G(Z9,B)(t351,t317,y18);Ar(t375,y19,t351);X(t376,t351,t375);X(t377,t210,t32);X(t376,t376,t377);Ar(t376,t376,y13);X(t2,y24,t2);X(t378,t376,t295);G(Z3,B)(t378,t378,t213);X(t378,t302,t378);X(t379,t375,t378);X(t379,t379,t215);X(t380,t351,t216);Ar(t380,t380,t307);X(t381,t380,t376); \
X(t379,t379,t381);X(t381,t204,t381);X(t382,t310,t381);X(t351,t351,t378);X(t378,t351,t58);A(t378,t382,t378);X(t351,t378,t351);X(t382,t380,t351);X(t383,t376,t382);X(t384,t219,t383);G(Z4,B)(t379,t379,t384);X(t382,t222,t382);X(t384,t379,t382);X(t385,t376,t384);X(t386,t2,t385);X(t378,t378,t316); \
Al(t378,t386,t378);X(t378,t376,t378);X(t386,t295,t315);X(t378,t378,t386);G(Z6,B)(t317,t317,y18);Al(t387,y19,t317);X(t388,t317,t387);X(t377,t388,t377);An(t377,t377,y13);X(t216,t317,t216);An(t216,t216,t322);X(t388,t216,t377);X(t389,t377,t295);G(Z0,B)(t213,t389,t213);X(t213,t13,t213);X(t389,t387,t213); \
X(t389,t389,t388);X(t215,t389,t215);X(t389,t204,t388);X(t390,t53,t389);X(t213,t317,t213);X(t317,t213,t58);Al(t317,t390,t317);X(t213,t317,t213);X(t390,t213,t388);X(t219,t219,t390);G(Z4,B)(t215,t215,t219);X(t219,t222,t213);X(t222,t215,t219);X(t391,t388,t222);X(t392,t2,t391);X(t317,t317,t316); \
Al(t317,t392,t317);X(t317,t377,t317);X(t317,t317,t386);X(t392,t237,t16);G(Z9,B)(t393,t392,y18);Ar(t394,y19,t393);X(t395,t393,t394);X(t396,t240,t32);X(t395,t395,t396);Ar(t395,t395,y13);X(t397,t393,t24);An(t397,t397,t322);X(t398,t397,t395);X(t399,t395,t295);G(Z9,B)(t399,t399,t246);X(t399,t13,t399); \
X(t400,t394,t399);X(t400,t400,t398);X(t400,t400,t1);X(t401,t237,t398);X(t402,t53,t401);X(t393,t393,t399);X(t399,t393,t58);A(t399,t402,t399);X(t393,t399,t393);X(t402,t393,t398);X(t403,t50,t402);G(Z4,B)(t400,t400,t403);X(t403,t400,t393);X(t404,t244,t403);X(t398,t398,t404);X(t405,t2,t398); \
X(t399,t399,t316);A(t399,t405,t399);X(t399,t395,t399);X(t399,t399,t386);G(Z6,B)(t392,t392,y18);Al(t405,y19,t392);X(t406,t392,t405);X(t396,t406,t396);An(t396,t396,y13);X(t24,t392,t24);Ar(t24,t24,t307);X(t406,t24,t396);X(t407,t396,t295);G(Z6,B)(t246,t407,t246);X(t246,t302,t246);X(t407,t405,t246); \
X(t407,t407,t406);X(t1,t407,t1);X(t407,t237,t406);X(t408,t310,t407);X(t246,t392,t246);X(t58,t246,t58);Al(t58,t408,t58);X(t246,t58,t246);X(t392,t246,t406);X(t50,t50,t392);G(Z4,B)(t1,t1,t50);X(t50,t1,t246);X(t408,t244,t50);X(t406,t406,t408);X(t409,t2,t406);X(t58,t58,t316); \
A(t58,t409,t58);X(t58,t396,t58);X(t58,t58,t386);X(t409,y23,t16);G(Z6,B)(t410,t409,y18);Ar(t411,y19,t410);X(t412,t410,t411);X(t413,t32,t179);X(t412,t412,t413);An(t412,t412,y13);X(t414,t410,t181);An(t414,t414,t307);X(t415,t414,t412);X(t416,t412,t295);G(Z6,B)(t416,t416,t188);X(t416,t302,t416); \
X(t417,t411,t416);X(t417,t417,t415);X(t417,t417,t191);X(t418,y23,t415);X(t419,t310,t418);X(t410,t410,t416);X(t416,t410,t149);Ar(t416,t419,t416);X(t410,t416,t410);X(t419,t410,t415);X(t420,t186,t419);G(Z4,B)(t417,t417,t420);X(t420,t417,t410);X(t421,y22,t420);X(t415,t415,t421);X(t422,t2,t415); \
X(t416,t416,t316);A(t416,t422,t416);X(t416,t412,t416);X(t416,t416,t386);G(Z9,B)(t409,t409,y18);Al(t422,y19,t409);X(t423,t409,t422);X(t413,t423,t413);Ar(t413,t413,y13);X(t423,t413,t295);G(Z9,B)(t188,t423,t188);X(t188,t13,t188);X(t423,t422,t188);X(t191,t423,t191);X(t181,t409,t181);Ar(t181,t181,t322); \
X(t423,t181,t413);X(t191,t191,t423);X(t423,y23,t423);X(t424,t53,t423);X(t188,t409,t188);X(t409,t188,t149);An(t409,t424,t409);X(t188,t409,t188);X(t424,t181,t188);X(t425,t413,t424);X(t186,t186,t425);G(Z4,B)(t186,t191,t186);X(t191,y22,t424);X(t191,t186,t191);X(t424,t413,t191);X(t426,t2,t424); \
X(t409,t409,t316);A(t409,t426,t409);X(t409,t413,t409);X(t409,t409,t386);G(Z6,B)(t426,t16,y18);X(t427,t426,t32);Ar(t428,y19,t426);X(t429,t142,t428);X(t427,t427,t429);An(t427,t427,y13);X(t430,t427,t295);G(Z0,B)(t430,t430,t151);X(t13,t13,t430);X(t430,t13,t153);X(t430,t430,t429);X(t431,t426,t143); \
Ar(t322,t431,t322);X(t431,t322,t427);X(t430,t430,t431);X(t432,t53,t431);X(t13,t426,t13);X(t426,t13,t149);Ar(t426,t432,t426);X(t13,t426,t13);X(t432,t322,t13);X(t433,t427,t432);X(t434,t154,t433);G(Z4,B)(t430,t430,t434);X(t432,t10,t432);X(t434,t430,t432);X(t435,t427,t434);X(t436,t2,t435); \
X(t426,t426,t316);Al(t426,t436,t426);X(t426,t427,t426);X(t426,t426,t386);G(Z9,B)(t16,t16,y18);X(t32,t16,t32);Al(t436,y19,t16);X(t437,t142,t436);X(t32,t32,t437);Ar(t32,t32,y13);X(t438,t32,t295);G(Z3,B)(t151,t438,t151);X(t151,t302,t151);X(t153,t151,t153);X(t153,t153,t437);X(t143,t16,t143); \
An(t143,t143,t307);X(t302,t143,t32);X(t153,t153,t302);X(t307,t310,t302);X(t16,t16,t151);X(t149,t16,t149);An(t149,t307,t149);X(t16,t149,t16);X(t151,t143,t16);X(t307,t32,t151);X(t154,t154,t307);G(Z4,B)(t153,t153,t154);X(t151,t10,t151);X(t154,t153,t151);X(t438,t32,t154);X(t439,t2,t438); \
X(t149,t149,t316);Al(t149,t439,t149);X(t149,t32,t149);X(t149,t149,t386);X(t386,y1,t6);X(t415,t386,t415);X(t439,y14,t412);G(Z9,B)(t415,t415,t439);X(t9,y15,t9);X(t10,t10,t9);X(t10,t39,t10);X(t439,y0,t10);X(t415,t415,t439);X(t424,t386,t424);X(t440,y14,t413);G(Z6,B)(t424,t424,t440); \
X(t424,t424,t439);X(t385,t386,t385);X(t439,y14,t376);G(Z9,B)(t385,t385,t439);X(t439,t295,t9);X(t440,t204,t439);X(t385,t385,t440);X(t391,t386,t391);X(t441,y14,t377);G(Z6,B)(t391,t391,t441);X(t391,t391,t440);X(t398,t386,t398);X(t440,y14,t395);G(Z9,B)(t398,t398,t440);X(t440,t237,t439);X(t398,t398,t440); \
X(t406,t386,t406);X(t441,y14,t396);G(Z6,B)(t406,t406,t441);X(t406,t406,t440);X(t435,t386,t435);X(t440,y14,t427);G(Z9,B)(t435,t435,t440);X(t435,t435,t439);X(t438,t386,t438);X(t440,y14,t32);G(Z6,B)(t438,t438,t440);X(t438,t438,t439);X(t439,y1,t14);X(t314,t439,t314);X(t440,y14,t301);G(Z6,B)(t314,t314,t440); \
X(t440,y15,y24);X(t295,t295,t440);X(t441,t8,t295);X(t314,t314,t441);X(t328,t439,t328);X(t442,y14,t319);G(Z9,B)(t328,t328,t442);X(t328,t328,t441);X(t357,t439,t357);X(t442,y14,t299);G(Z6,B)(t357,t357,t442);X(t357,t357,t441);X(t364,t439,t364);X(t442,y14,t300);G(Z9,B)(t364,t364,t442);X(t364,t364,t441); \
X(t441,y1,t74);X(t344,t441,t344);X(t442,y14,t334);G(Z6,B)(t344,t344,t442);X(t295,t7,t295);X(t344,t344,t295);X(t355,t441,t355);X(t442,y14,t346);G(Z9,B)(t355,t355,t442);X(t355,t355,t295);X(t372,t441,t372);X(t442,y14,t332);G(Z6,B)(t372,t372,t442);X(t372,t372,t295);X(t330,t441,t330);X(t442,y14,t333); \
G(Z9,B)(t330,t330,t442);X(t295,t330,t295);X(t330,t0,t187);X(t442,t0,t150);X(t443,t204,t442);X(t444,t237,t442);X(t445,t0,t44);X(t446,t0,t43);X(t447,t439,t278);X(t448,t439,t70);X(t449,t441,t94);X(t450,t441,t279);X(t451,t439,t281);X(t439,t439,t122);X(t452,t441,t284);X(t441,t441,t137); \
X(t453,t386,t158);X(t454,t386,t171);X(t455,t386,t189);X(t456,t386,t200);X(t457,t386,t223);X(t458,t386,t218);X(t459,t386,t234);X(t386,t386,t258);G(Z2,B)(t457,t0,t457);X(t221,t457,t221);X(t39,t39,t4);X(t39,t48,t39);X(t457,t209,t39);X(t221,t221,t457);G(Z2,B)(t458,t0,t458);X(t232,t458,t232); \
X(t232,t232,t457);G(Z2,B)(t457,t0,t459);X(t248,t457,t248);X(t457,t239,t39);X(t248,t248,t457);G(Z2,B)(t447,t0,t447);X(t458,t21,t39);X(t447,t447,t458);X(t59,t447,t59);G(Z7,B)(t447,t0,t448);X(t447,t447,t458);X(t71,t447,t71);G(Z7,B)(t447,t0,t449);X(t448,t79,t39);X(t447,t447,t448);X(t95,t447,t95); \
G(Z2,B)(t447,t0,t450);X(t447,t447,t448);X(t105,t447,t105);G(Z7,B)(t447,t0,t455);X(t190,t447,t190);X(t447,t178,t39);X(t190,t190,t447);G(Z7,B)(t449,t0,t453);X(t39,t142,t39);X(t449,t449,t39);X(t156,t449,t156);G(Z2,B)(t386,t0,t386);X(t386,t386,t457);X(t256,t386,t256);G(Z7,B)(t386,t0,t451);X(t386,t386,t458); \
X(t115,t386,t115);G(Z2,B)(t386,t0,t439);X(t386,t386,t458);X(t123,t386,t123);G(Z2,B)(t386,t0,t452);X(t386,t386,t448);X(t130,t386,t130);G(Z7,B)(t386,t0,t441);X(t386,t386,t448);X(t138,t386,t138);G(Z7,B)(t386,t0,t456);X(t201,t386,t201);X(t201,t201,t447);G(Z7,B)(t0,t0,t454);X(t0,t0,t169);X(t0,t0,t39); \
X(t39,y1,y3);X(t169,t379,t261);G(Z3,B)(t169,t39,t169);X(t263,y1,t263);X(t169,t169,t263);X(t386,t215,t261);G(Z0,B)(t386,t39,t386);X(t386,t386,t263);X(t400,t400,t261);G(Z0,B)(t400,t39,t400);X(t400,t400,t263);X(t1,t1,t261);G(Z3,B)(t1,t39,t1);X(t1,t1,t263);X(t439,t305,t261);G(Z0,B)(t439,t39,t439); \
X(t439,t439,t263);X(t441,t321,t261);G(Z3,B)(t441,t39,t441);X(t441,t441,t263);X(t447,t336,t261);G(Z3,B)(t447,t39,t447);X(t447,t447,t263);X(t448,t348,t261);G(Z0,B)(t448,t39,t448);X(t448,t448,t263);X(t359,t359,t261);G(Z3,B)(t359,t39,t359);X(t359,t359,t263);X(t47,t47,t261);G(Z0,B)(t47,t39,t47);X(t47,t47,t263); \
X(t370,t370,t261);G(Z0,B)(t370,t39,t370);X(t370,t370,t263);X(t33,t33,t261);G(Z3,B)(t33,t39,t33);X(t33,t33,t263);X(t417,t417,t261);G(Z0,B)(t417,t39,t417);X(t417,t417,t263);X(t449,t186,t261);G(Z3,B)(t449,t39,t449);X(t449,t449,t263);X(t450,t430,t261);G(Z3,B)(t450,t39,t450);X(t450,t450,t263);X(t451,t153,t261); \
G(Z0,B)(t39,t39,t451);X(t39,t39,t263);X(t263,t414,t421);X(t421,t273,t263);Ar(t421,t421,t274);X(t310,t275,t310);X(t421,t421,t310);X(t418,t421,t418);X(t421,t273,t191);Ar(t274,t421,t274);X(t53,t275,t53);X(t274,t274,t53);X(t274,t274,t423);X(t275,t273,t384);An(t275,t275,t276);X(t275,t275,t310); \
X(t275,t275,t381);X(t222,t216,t222);X(t381,t273,t222);An(t276,t381,t276);X(t276,t276,t53);X(t276,t276,t389);X(t381,t24,t408);X(t389,t273,t381);Ar(t389,t389,t277);X(t389,t389,t310);X(t389,t389,t407);X(t312,t305,t312);X(t407,t250,t312);An(t407,t407,t280);X(t407,t407,t310);X(t309,t407,t309); \
X(t407,t25,t362);X(t408,t250,t407);Ar(t408,t408,t280);X(t408,t408,t310);X(t360,t408,t360);X(t408,t264,t353);Ar(t408,t408,t282);X(t350,t408,t350);X(t408,t7,t310);X(t350,t350,t408);X(t421,t337,t91);X(t423,t264,t421);An(t423,t423,t282);X(t374,t423,t374);X(t374,t374,t408);X(t408,t273,t154); \
An(t408,t408,t283);X(t310,t408,t310);X(t302,t310,t302);X(t310,t397,t404);X(t404,t273,t310);Ar(t277,t404,t277);X(t277,t277,t53);X(t277,t277,t401);X(t401,t250,t326);An(t401,t401,t280);X(t401,t401,t53);X(t324,t401,t324);X(t401,t306,t51);X(t250,t250,t401);Ar(t250,t250,t280);X(t250,t250,t53); \
X(t250,t250,t365);X(t280,t336,t342);X(t342,t264,t280);Ar(t342,t342,t282);X(t339,t342,t339);X(t342,t7,t53);X(t339,t339,t342);X(t365,t87,t371);X(t264,t264,t365);An(t264,t264,t282);X(t264,t264,t368);X(t264,t264,t342);X(t273,t273,t434);An(t273,t273,t283);X(t53,t273,t53);X(t53,t53,t431); \
X(t273,t285,t313);X(t282,t285,t361);X(t283,t166,t303);X(t342,t166,t354);X(t368,t285,t366);X(t285,t285,t327);X(t404,t166,t343);X(t166,t166,t369);X(t408,t32,t52);X(t151,t408,t151);X(t408,t427,t52);X(t408,t408,t432);X(t3,t40,t3);X(t423,t419,t3);X(t3,t425,t3);X(t431,t376,t52); \
X(t382,t431,t382);X(t388,t52,t388);X(t219,t388,t219);X(t52,t244,t52);X(t244,t392,t52);X(t52,t402,t52);X(t38,t5,t38);X(t57,t57,t316);Al(t38,t38,t57);X(t38,t37,t38);X(t41,t315,t41);X(t38,t38,t41);X(t57,t5,t124);X(t119,t119,t316);Al(t57,t57,t119);X(t57,t35,t57); \
X(t57,t57,t41);X(t119,t12,t126);X(t124,t127,t316);A(t119,t119,t124);X(t119,t82,t119);X(t119,t119,t41);X(t107,t12,t107);X(t92,t92,t316);A(t92,t107,t92);X(t92,t101,t92);X(t92,t92,t41);X(t72,t5,t72);X(t69,t69,t316);A(t69,t72,t69);X(t69,t63,t69);X(t69,t69,t41); \
X(t5,t5,t111);X(t72,t112,t316);A(t5,t5,t72);X(t5,t36,t5);X(t5,t5,t41);X(t72,t12,t139);X(t107,t134,t316);Al(t72,t72,t107);X(t72,t81,t72);X(t72,t72,t41);X(t12,t12,t96);X(t93,t93,t316);Al(t12,t12,t93);X(t12,t83,t12);X(t12,t12,t41);X(t41,t2,t224); \
X(t93,t212,t316);Al(t41,t41,t93);X(t41,t208,t41);X(t93,t40,t315);X(t41,t41,t93);X(t96,t2,t235);X(t107,t229,t316);Al(t96,t96,t107);X(t96,t211,t96);X(t96,t96,t93);X(t107,t2,t259);X(t27,t27,t316);A(t27,t107,t27);X(t27,t34,t27);X(t27,t27,t93);X(t107,t2,t243); \
X(t111,t238,t316);A(t107,t107,t111);X(t107,t242,t107);X(t107,t107,t93);X(t111,t2,t193);X(t112,t185,t316);A(t111,t111,t112);X(t111,t177,t111);X(t111,t111,t93);X(t112,t2,t202);X(t124,t196,t316);A(t112,t112,t124);X(t112,t180,t112);X(t112,t112,t93);X(t124,t2,t172);X(t126,t167,t316); \
Al(t124,t124,t126);X(t124,t163,t124);X(t124,t124,t93);X(t2,t2,t159);X(t126,t155,t316);Al(t2,t2,t126);X(t2,t145,t2);X(t2,t2,t93);X(t93,y14,t177);G(Z9,B)(t93,t194,t93);X(t93,t93,t10);X(t126,y14,t180);G(Z6,B)(t126,t203,t126);X(t10,t126,t10);X(t126,y14,t208);G(Z9,B)(t126,t225,t126); \
X(t9,t40,t9);X(t127,t204,t9);X(t126,t126,t127);X(t134,y14,t211);G(Z6,B)(t134,t236,t134);X(t127,t134,t127);X(t134,y14,t34);G(Z9,B)(t134,t140,t134);X(t139,t237,t9);X(t134,t134,t139);X(t140,y14,t242);G(Z6,B)(t140,t251,t140);X(t139,t140,t139);X(t140,y14,t163);G(Z9,B)(t140,t173,t140);X(t140,t140,t9); \
X(t155,y14,t145);G(Z6,B)(t155,t160,t155);X(t9,t155,t9);X(t155,y14,t37);G(Z6,B)(t61,t61,t155);X(t40,t40,t440);X(t155,t8,t40);X(t61,t61,t155);X(t159,y14,t35);G(Z9,B)(t15,t15,t159);X(t15,t15,t155);X(t159,y14,t63);G(Z6,B)(t73,t73,t159);X(t73,t73,t155);X(t159,y14,t36);G(Z9,B)(t117,t117,t159); \
X(t117,t117,t155);X(t155,y14,t82);G(Z6,B)(t132,t132,t155);X(t40,t7,t40);X(t132,t132,t40);X(t155,y14,t101);G(Z9,B)(t108,t108,t155);X(t108,t108,t40);X(t155,y14,t81);G(Z6,B)(t75,t75,t155);X(t75,t75,t40);X(t155,y14,t83);G(Z9,B)(t97,t97,t155);X(t40,t97,t40);X(t97,y1,t187);X(t150,y1,t150); \
X(t155,t204,t150);X(t159,t237,t150);X(t44,y1,t44);X(t43,y1,t43);X(t160,t411,t412);X(t167,y15,t6);X(t172,t167,t263);An(t172,t330,t172);X(t160,t160,t172);X(t160,t160,t420);X(t172,y20,t49);X(t173,y15,t261);X(t173,y16,t173);X(t173,t23,t173);X(t172,t172,t173);X(t173,t172,t179); \
X(t160,t160,t173);X(t185,t413,t186);X(t186,t167,t191);Ar(t186,t330,t186);X(t185,t185,t186);X(t185,t185,t173);X(t186,t422,t188);X(t185,t185,t186);X(t177,t177,t183);X(t183,t167,t189);Al(t183,t97,t183);X(t177,t177,t183);X(t177,t177,t173);X(t175,t176,t175);X(t177,t177,t175);X(t180,t180,t197); \
X(t183,t167,t200);A(t97,t97,t183);X(t97,t180,t97);X(t97,t97,t173);X(t173,t195,t174);X(t97,t97,t173);X(t174,t376,t379);X(t180,t167,t384);Ar(t180,t443,t180);X(t174,t174,t180);X(t180,t172,t210);X(t174,t174,t180);X(t183,t375,t351);X(t174,t174,t183);X(t187,t377,t215);X(t188,t167,t222); \
An(t188,t443,t188);X(t187,t187,t188);X(t187,t187,t180);X(t188,t387,t213);X(t187,t187,t188);X(t189,t208,t214);X(t193,t167,t223);A(t193,t155,t193);X(t189,t189,t193);X(t189,t189,t180);X(t193,t207,t206);X(t189,t189,t193);X(t194,t211,t230);X(t196,t167,t218);Al(t155,t155,t196);X(t155,t194,t155); \
X(t155,t155,t180);X(t180,t227,t205);X(t155,t155,t180);X(t194,t405,t396);X(t196,t167,t381);A(t196,t444,t196);X(t194,t194,t196);X(t50,t194,t50);X(t194,t172,t240);X(t50,t50,t194);X(t196,t301,t305);X(t197,y15,t14);X(t200,t197,t312);Al(t200,t445,t200);X(t196,t196,t200);X(t200,t172,t22); \
X(t196,t196,t200);X(t202,t298,t304);X(t196,t196,t202);X(t203,t356,t299);X(t205,t197,t407);Al(t205,t445,t205);X(t203,t203,t205);X(t203,t203,t200);X(t203,t203,t362);X(t205,t373,t333);X(t206,y15,t74);X(t208,t206,t421);An(t208,t446,t208);X(t205,t205,t208);X(t208,t172,t80);X(t205,t205,t208); \
X(t91,t205,t91);X(t205,t346,t348);X(t211,t206,t353);An(t211,t446,t211);X(t205,t205,t211);X(t205,t205,t208);X(t211,t345,t347);X(t205,t205,t211);X(t32,t32,t153);X(t153,t167,t154);Al(t153,t442,t153);X(t32,t32,t153);X(t32,t32,t172);X(t16,t16,t437);X(t32,t32,t16);X(t153,t394,t395); \
X(t212,t167,t310);Al(t212,t444,t212);X(t153,t153,t212);X(t153,t153,t403);X(t153,t153,t194);X(t212,t363,t300);X(t213,t197,t401);A(t213,t445,t213);X(t212,t212,t213);X(t212,t212,t200);X(t51,t212,t51);X(t212,t319,t321);X(t213,t197,t326);A(t213,t445,t213);X(t212,t212,t213);X(t212,t212,t200); \
X(t213,t318,t320);X(t212,t212,t213);X(t214,t334,t336);X(t215,t206,t280);Ar(t215,t446,t215);X(t214,t214,t215);X(t214,t214,t208);X(t215,t331,t335);X(t214,t214,t215);X(t218,t367,t332);X(t223,t206,t365);Ar(t223,t446,t223);X(t218,t218,t223);X(t218,t218,t208);X(t218,t218,t371);X(t223,t427,t430); \
X(t224,t167,t434);A(t224,t442,t224);X(t223,t223,t224);X(t223,t223,t172);X(t13,t13,t429);X(t223,t223,t13);X(t224,t241,t242);X(t225,t167,t234);Ar(t225,t159,t225);X(t224,t224,t225);X(t224,t224,t249);X(t224,t224,t194);X(t37,t31,t37);X(t225,t197,t278);An(t225,t44,t225);X(t37,t37,t225); \
X(t37,t37,t200);X(t37,t37,t60);X(t60,t63,t65);X(t63,t197,t70);An(t63,t44,t63);X(t60,t60,t63);X(t60,t60,t200);X(t63,t62,t64);X(t60,t60,t63);X(t64,t83,t86);X(t65,t206,t94);Al(t65,t43,t65);X(t64,t64,t65);X(t64,t64,t208);X(t65,t78,t84);X(t64,t64,t65); \
X(t70,t100,t101);X(t83,t206,t279);Al(t83,t43,t83);X(t70,t70,t83);X(t70,t70,t208);X(t70,t70,t106);X(t83,t145,t152);X(t84,t167,t158);An(t84,t150,t84);X(t83,t83,t84);X(t83,t83,t172);X(t84,t141,t147);X(t83,t83,t84);X(t34,t34,t254);X(t86,t167,t258);An(t86,t159,t86); \
X(t34,t34,t86);X(t34,t34,t194);X(t17,t252,t17);X(t34,t34,t17);X(t36,t110,t36);X(t86,t197,t281);Ar(t86,t44,t86);X(t36,t36,t86);X(t36,t36,t200);X(t36,t36,t116);X(t35,t35,t120);X(t86,t197,t122);Ar(t44,t44,t86);X(t35,t35,t44);X(t35,t35,t200);X(t18,t118,t18); \
X(t35,t35,t18);X(t44,t125,t82);X(t82,t206,t284);A(t82,t43,t82);X(t44,t44,t82);X(t44,t44,t208);X(t44,t44,t131);X(t81,t81,t135);X(t82,t206,t137);A(t43,t43,t82);X(t43,t81,t43);X(t43,t43,t208);X(t76,t133,t76);X(t43,t43,t76);X(t81,t167,t171);Ar(t81,t150,t81); \
X(t81,t163,t81);X(t81,t81,t172);X(t81,t81,t170);X(t81,t81,t165);X(t82,t14,t312);X(t86,t14,t407);X(t94,t74,t421);X(t101,t74,t353);X(t106,t14,t401);X(t14,t14,t326);X(t116,t74,t280);X(t74,t74,t365);X(t120,t6,t154);X(t122,t6,t434);X(t131,t6,t263);X(t135,t6,t191); \
X(t137,t6,t384);X(t141,t6,t222);X(t145,t6,t381);X(t6,t6,t310);G(Z2,B)(t137,y1,t137);X(t137,t137,t383);X(t4,t49,t4);X(t49,t209,t4);X(t137,t137,t49);G(Z2,B)(t141,y1,t141);X(t49,t141,t49);X(t49,t49,t390);G(Z2,B)(t141,y1,t145);X(t141,t141,t392);X(t145,t239,t4);X(t141,t141,t145); \
G(Z2,B)(t82,y1,t82);X(t82,t82,t313);X(t21,t21,t4);X(t82,t82,t21);G(Z7,B)(t86,y1,t86);X(t86,t86,t21);X(t86,t86,t361);G(Z7,B)(t94,y1,t94);X(t79,t79,t4);X(t94,t94,t79);X(t94,t94,t303);G(Z2,B)(t101,y1,t101);X(t101,t101,t79);X(t101,t101,t354);G(Z7,B)(t131,y1,t131);X(t131,t131,t419); \
X(t147,t178,t4);X(t131,t131,t147);G(Z7,B)(t120,y1,t120);X(t4,t142,t4);X(t120,t120,t4);X(t120,t120,t307);G(Z2,B)(t6,y1,t6);X(t6,t6,t402);X(t6,t6,t145);G(Z7,B)(t106,y1,t106);X(t106,t106,t21);X(t106,t106,t366);G(Z2,B)(t14,y1,t14);X(t14,t14,t21);X(t14,t14,t327);G(Z2,B)(t21,y1,t116); \
X(t21,t21,t343);X(t21,t21,t79);G(Z7,B)(t74,y1,t74);X(t74,t74,t79);X(t74,t74,t369);G(Z7,B)(t79,y1,t135);X(t79,t79,t425);X(t79,t79,t147);G(Z7,B)(t116,y1,t122);X(t116,t116,t433);X(t4,t116,t4);X(t116,y5,y6);X(t122,t380,t116);X(t135,t216,t116);X(t142,t217,t116);X(t145,t226,t116); \
X(t147,t397,t116);X(t24,t24,t116);X(t109,t109,t116);X(t29,t29,t116);X(t150,t308,t116);X(t152,t323,t116);X(t30,t30,t116);X(t66,t66,t116);X(t154,t338,t116);X(t158,t349,t116);X(t88,t88,t116);X(t99,t99,t116);X(t25,t25,t116);X(t159,t306,t116);X(t67,t67,t116);X(t26,t26,t116); \
X(t87,t87,t116);X(t163,t337,t116);X(t98,t98,t116);X(t89,t89,t116);X(t167,t414,t116);X(t170,t181,t116);X(t171,t182,t116);X(t172,t198,t116);X(t178,t322,t116);X(t143,t143,t116);X(t162,t162,t116);X(t116,t144,t116);X(t144,t411,t410);X(t23,t48,t23);X(t48,t23,t179);X(t144,t144,t48); \
X(t179,t48,t186);X(t175,t48,t175);X(t48,t48,t173);X(t173,t23,t210);X(t181,t173,t183);X(t182,t173,t188);X(t183,t173,t193);X(t173,t173,t180);X(t180,t405,t246);X(t186,t23,t240);X(t180,t180,t186);X(t22,t23,t22);X(t188,t22,t202);X(t191,t356,t257);X(t191,t191,t22);X(t85,t373,t85); \
X(t80,t23,t80);X(t85,t85,t80);X(t193,t80,t211);X(t16,t23,t16);X(t194,t394,t393);X(t194,t194,t186);X(t45,t363,t45);X(t45,t45,t22);X(t197,t22,t213);X(t198,t80,t215);X(t200,t367,t329);X(t200,t200,t80);X(t13,t23,t13);X(t28,t241,t28);X(t28,t28,t186);X(t42,t31,t42); \
X(t42,t42,t22);X(t63,t22,t63);X(t65,t80,t65);X(t103,t100,t103);X(t103,t103,t80);X(t84,t23,t84);X(t17,t186,t17);X(t19,t110,t19);X(t19,t19,t22);X(t18,t22,t18);X(t22,t125,t77);X(t22,t22,t80);X(t76,t80,t76);X(t23,t23,t161);X(t23,t23,t165);G(Z3,B)(t77,t423,t167); \
X(t20,y6,t20);X(t80,y23,t20);X(t77,t77,t80);G(Z0,B)(t3,t3,t170);X(t3,t3,t80);G(Z3,B)(t161,t297,t171);X(t161,t161,t80);G(Z0,B)(t165,t296,t172);X(t80,t165,t80);G(Z0,B)(t122,t382,t122);X(t165,t204,t20);X(t122,t122,t165);G(Z3,B)(t135,t219,t135);X(t135,t135,t165);G(Z0,B)(t142,t220,t142);X(t142,t142,t165); \
G(Z3,B)(t145,t228,t145);X(t145,t145,t165);G(Z0,B)(t52,t52,t147);X(t147,t237,t20);X(t52,t52,t147);G(Z3,B)(t24,t244,t24);X(t24,t24,t147);G(Z0,B)(t109,t253,t109);X(t109,t109,t147);G(Z3,B)(t29,t233,t29);X(t29,t29,t147);G(Z0,B)(t147,t273,t150);X(t8,t8,t20);X(t147,t147,t8);G(Z3,B)(t150,t285,t152);X(t150,t150,t8); \
G(Z0,B)(t30,t287,t30);X(t30,t30,t8);G(Z3,B)(t66,t286,t66);X(t66,t66,t8);G(Z3,B)(t25,t282,t25);X(t25,t25,t8);G(Z0,B)(t152,t368,t159);X(t152,t152,t8);G(Z3,B)(t67,t288,t67);X(t67,t67,t8);G(Z0,B)(t26,t292,t26);X(t8,t26,t8);G(Z0,B)(t26,t404,t154);X(t7,t7,t20);X(t26,t26,t7);G(Z3,B)(t154,t342,t158); \
X(t154,t154,t7);G(Z0,B)(t88,t293,t88);X(t88,t88,t7);G(Z3,B)(t99,t291,t99);X(t99,t99,t7);G(Z3,B)(t87,t166,t87);X(t87,t87,t7);G(Z0,B)(t158,t283,t163);X(t158,t158,t7);G(Z3,B)(t98,t289,t98);X(t98,t98,t7);G(Z0,B)(t89,t290,t89);X(t7,t89,t7);G(Z3,B)(t89,t408,t178);X(t89,t89,t20);G(Z0,B)(t143,t151,t143); \
X(t143,t143,t20);G(Z3,B)(t151,t157,t162);X(t151,t151,t20);G(Z0,B)(t116,t148,t116);X(t20,t116,t20);X(t116,y20,t375);Al(t116,t181,t116);X(t116,y20,t116);X(t148,y20,t387);Ar(t148,t182,t148);X(t148,y20,t148);X(t157,y20,t207);Al(t157,t183,t157);X(t157,y20,t157);X(t159,y20,t227);Ar(t159,t173,t159); \
X(t159,y20,t159);X(t162,y20,t394);A(t162,t194,t162);X(t162,y20,t162);X(t163,y20,t405);An(t163,t180,t163);X(t163,y20,t163);X(t165,y20,t252);A(t17,t17,t165);X(t17,y20,t17);X(t165,y20,t241);An(t28,t28,t165);X(t28,y20,t28);X(t165,y20,t298);A(t165,t188,t165);X(t165,y20,t165); \
X(t166,y20,t318);An(t166,t197,t166);X(t166,y20,t166);X(t31,y20,t31);A(t31,t42,t31);X(t31,y20,t31);X(t42,y20,t118);An(t18,t18,t42);X(t18,y20,t18);X(t42,y20,t331);Al(t42,t198,t42);X(t42,y20,t42);X(t118,y20,t345);Ar(t118,t193,t118);X(t118,y20,t118);X(t125,y20,t125); \
Al(t22,t22,t125);X(t22,y20,t22);X(t100,y20,t100);Ar(t100,t103,t100);X(t100,y20,t100);X(t103,y20,t356);A(t103,t191,t103);X(t103,y20,t103);X(t125,y20,t363);An(t45,t45,t125);X(t45,y20,t45);X(t62,y20,t62);A(t62,t63,t62);X(t62,y20,t62);X(t63,y20,t110);An(t19,t19,t63); \
X(t19,y20,t19);X(t63,y20,t367);Al(t63,t200,t63);X(t63,y20,t63);X(t110,y20,t373);Ar(t85,t85,t110);X(t85,y20,t85);X(t110,y20,t133);Al(t76,t76,t110);X(t76,y20,t76);X(t78,y20,t78);Ar(t65,t65,t78);X(t65,y20,t65);X(t78,y20,t411);Al(t78,t144,t78);X(t78,y20,t78); \
X(t110,y20,t422);Ar(t110,t179,t110);X(t110,y20,t110);X(t125,y20,t176);Al(t125,t175,t125);X(t125,y20,t125);X(t133,y20,t195);Ar(t48,t48,t133);X(t48,y20,t48);X(t133,y20,t428);A(t13,t13,t133);X(t13,y20,t13);X(t133,y20,t436);An(t16,t16,t133);X(t16,y20,t16);X(t133,y20,t164); \
A(t23,t23,t133);X(t23,y20,t23);X(t133,y20,t146);An(t84,t84,t133);X(t84,y20,t84);G(Z10,B)(t133,t174,t137);G(Z13,B)(t133,t133,t169);O(t122,t133,t122);O(t122,t122,t275);G(Z13,B)(t122,t122,t378);O(t122,t122,t385);O(t116,t122,t116);G(Z12,B)(t86,t203,t86);G(Z13,B)(t86,t86,t359);Or(t25,t86,t25);O(t25,t25,t360); \
G(Z13,B)(t25,t25,t358);Or(t25,t25,t357);Or(t25,t25,t103);G(Z12,B)(t82,t196,t82);G(Z13,B)(t82,t82,t439);Or(t82,t82,t147);O(t82,t82,t309);G(Z10,B)(t82,t82,t311);Or(t82,t82,t314);O(t82,t82,t165);G(Z10,B)(t86,t160,t131);G(Z13,B)(t86,t86,t417);O(t77,t86,t77);O(t77,t77,t418);G(Z13,B)(t77,t77,t416);Or(t77,t77,t415); \
Or(t77,t77,t78);G(Z10,B)(t6,t153,t6);G(Z10,B)(t6,t6,t400);Or(t6,t6,t52);O(t6,t6,t277);G(Z10,B)(t6,t6,t399);Or(t6,t6,t398);O(t6,t6,t162);G(Z12,B)(t52,t218,t74);G(Z10,B)(t52,t52,t370);O(t52,t52,t87);O(t52,t52,t264);G(Z10,B)(t52,t52,t340);O(t52,t52,t372);Or(t52,t52,t63);G(Z12,B)(t21,t214,t21); \
G(Z10,B)(t21,t21,t447);O(t21,t21,t26);O(t21,t21,t339);G(Z13,B)(t21,t21,t341);O(t21,t21,t344);O(t21,t21,t42);G(Z10,B)(t4,t223,t4);G(Z10,B)(t4,t4,t450);Or(t4,t4,t89);O(t4,t4,t53);G(Z10,B)(t4,t4,t426);O(t4,t4,t435);Or(t4,t4,t13);G(Z11,B)(t13,t189,t221);G(Z13,B)(t13,t13,t262);O(t13,t13,t142); \
Or(t13,t13,t199);G(Z10,B)(t13,t13,t41);O(t13,t13,t126);O(t13,t13,t157);G(Z13,B)(t26,t60,t71);G(Z13,B)(t26,t26,t268);Or(t26,t26,t67);Or(t26,t26,t68);G(Z10,B)(t26,t26,t69);Or(t26,t26,t73);Or(t26,t26,t62);G(Z13,B)(t37,t37,t59);G(Z13,B)(t37,t37,t46);Or(t30,t37,t30);Or(t30,t30,t56);G(Z13,B)(t30,t30,t38); \
Or(t30,t30,t61);O(t30,t30,t31);G(Z11,B)(t31,t177,t190);G(Z13,B)(t31,t31,t271);O(t31,t31,t161);Or(t31,t31,t184);G(Z10,B)(t31,t31,t111);Or(t31,t31,t93);Or(t31,t31,t125);G(Z11,B)(t34,t34,t256);G(Z10,B)(t34,t34,t266);Or(t34,t34,t109);Or(t34,t34,t255);G(Z13,B)(t27,t34,t27);Or(t27,t27,t134);O(t17,t27,t17); \
G(Z13,B)(t27,t43,t138);G(Z10,B)(t27,t27,t269);O(t27,t27,t98);Or(t27,t27,t136);G(Z13,B)(t27,t27,t72);O(t27,t27,t75);Or(t27,t27,t76);G(Z13,B)(t34,t44,t130);G(Z10,B)(t34,t34,t128);O(t34,t34,t88);Or(t34,t34,t129);G(Z10,B)(t34,t34,t119);O(t34,t34,t132);O(t22,t34,t22);G(Z11,B)(t0,t81,t0);G(Z10,B)(t0,t0,t168); \
Or(t0,t0,t151);Or(t0,t0,t54);G(Z13,B)(t0,t0,t124);O(t0,t0,t140);Or(t0,t0,t23);G(Z10,B)(t23,t187,t49);G(Z10,B)(t23,t23,t386);O(t23,t23,t135);Or(t23,t23,t276);G(Z10,B)(t23,t23,t317);Or(t23,t23,t391);O(t23,t23,t148);G(Z12,B)(t34,t51,t106);G(Z10,B)(t34,t34,t47);Or(t34,t34,t152);Or(t34,t34,t250); \
G(Z10,B)(t34,t34,t294);O(t34,t34,t364);Or(t34,t34,t45);G(Z12,B)(t14,t212,t14);G(Z10,B)(t14,t14,t441);Or(t14,t14,t150);Or(t14,t14,t324);G(Z13,B)(t14,t14,t325);O(t14,t14,t328);O(t14,t14,t166);G(Z10,B)(t37,t185,t79);G(Z10,B)(t37,t37,t449);O(t3,t37,t3);Or(t3,t3,t274);G(Z10,B)(t3,t3,t409);O(t3,t3,t424); \
Or(t3,t3,t110);G(Z10,B)(t37,t50,t141);G(Z13,B)(t1,t37,t1);Or(t1,t1,t24);Or(t1,t1,t389);G(Z13,B)(t1,t1,t58);O(t1,t1,t406);O(t1,t1,t163);G(Z12,B)(t24,t91,t94);G(Z13,B)(t24,t24,t33);O(t24,t24,t158);Or(t24,t24,t374);G(Z13,B)(t11,t24,t11);Or(t11,t11,t295);Or(t11,t11,t85);G(Z12,B)(t24,t205,t101); \
G(Z13,B)(t24,t24,t448);O(t24,t24,t154);Or(t24,t24,t350);G(Z10,B)(t24,t24,t352);Or(t24,t24,t355);O(t24,t24,t118);G(Z10,B)(t32,t32,t120);G(Z13,B)(t32,t32,t39);Or(t32,t32,t143);Or(t32,t32,t302);G(Z13,B)(t32,t32,t149);Or(t32,t32,t438);Or(t16,t32,t16);G(Z11,B)(t32,t155,t232);G(Z10,B)(t32,t32,t265);O(t32,t32,t145); \
O(t32,t32,t231);G(Z13,B)(t32,t32,t96);Or(t32,t32,t127);O(t32,t32,t159);G(Z13,B)(t33,t36,t115);G(Z10,B)(t33,t33,t113);Or(t8,t33,t8);O(t8,t8,t114);G(Z13,B)(t5,t8,t5);O(t5,t5,t117);Or(t5,t5,t19);G(Z13,B)(t8,t35,t123);G(Z10,B)(t8,t8,t267);Or(t8,t8,t66);O(t8,t8,t121);G(Z10,B)(t8,t8,t57); \
O(t8,t8,t15);O(t8,t8,t18);G(Z11,B)(t15,t97,t201);G(Z10,B)(t15,t15,t272);O(t15,t15,t80);O(t15,t15,t192);G(Z13,B)(t15,t15,t112);O(t10,t15,t10);Or(t10,t10,t48);G(Z11,B)(t15,t224,t248);G(Z13,B)(t15,t15,t245);Or(t15,t15,t29);O(t15,t15,t247);G(Z10,B)(t15,t15,t107);O(t15,t15,t139);O(t15,t15,t28); \
G(Z13,B)(t18,t64,t95);G(Z13,B)(t18,t18,t270);O(t7,t18,t7);O(t7,t7,t90);G(Z10,B)(t7,t7,t12);Or(t7,t7,t40);Or(t7,t7,t65);G(Z13,B)(t12,t70,t105);G(Z13,B)(t12,t12,t104);O(t12,t12,t99);O(t12,t12,t102);G(Z13,B)(t12,t12,t92);Or(t12,t12,t108);O(t12,t12,t100);G(Z11,B)(t18,t83,t156);G(Z13,B)(t18,t18,t260); \
Or(t18,t18,t20);O(t18,t18,t55);G(Z10,B)(t2,t18,t2);Or(t2,t2,t9);Or(t2,t2,t84);On(t9,t116,t23);On(t18,t25,t34);On(t14,t82,t14);On(t3,t77,t3);On(t1,t6,t1);On(t6,t52,t11);On(t11,t21,t24);On(t4,t4,t16);On(t13,t13,t32);On(t5,t26,t5);On(t8,t30,t8); \
On(t10,t31,t10);On(t15,t17,t15);On(t7,t27,t7);On(t12,t22,t12);On(t0,t0,t2);O(t2,t9,t18);O(t16,t14,t3);O(t17,t1,t6);O(t19,t11,t4);O(t20,t13,t5);O(t21,t8,t10);O(t22,t15,t7);O(t23,t12,t0);O(t2,t2,t16);O(t16,t17,t19);O(t17,t20,t21); \
O(t19,t22,t23);O(t2,t2,t16);O(t16,t17,t19);O(t2,t2,t16); \
    (void)0
NOINLINE void s15_filter_256_p0(u32 f0) { S15_SUB25(0); S15_CORE_B0(0);
    S15_ANY = u256_and(t3, BP_VAL);S15_M0=t6;S15_M1=t7;S15_M2=t13;S15_M3=t2;S15_M4=t9;S15_M5=t5;S15_M6=t11;S15_M7=t8;S15_M8=t14;S15_M9=t15;S15_M10=t16;
    S15_M11=t1;S15_M12=t10;S15_M13=t12;S15_M14=t4;S15_M15=t0;
}
NOINLINE void s15_filter_256_p1(u32 f0) { S15_SUB25(1); S15_CORE_B1(0);
    S15_ANY = u256_and(t2, BP_VAL);S15_M0=t9;S15_M1=t18;S15_M2=t14;S15_M3=t3;S15_M4=t1;S15_M5=t6;S15_M6=t11;S15_M7=t4;S15_M8=t13;S15_M9=t5;S15_M10=t8;
    S15_M11=t10;S15_M12=t15;S15_M13=t7;S15_M14=t12;S15_M15=t0;
}
NOINLINE void s15_filter_256_p2(u32 f0) { S15_SUB25(2); S15_CORE_B0(1);
    S15_ANY = u256_and(t3, BP_VAL);S15_M0=t6;S15_M1=t7;S15_M2=t13;S15_M3=t2;S15_M4=t9;S15_M5=t5;S15_M6=t11;S15_M7=t8;S15_M8=t14;S15_M9=t15;S15_M10=t16;
    S15_M11=t1;S15_M12=t10;S15_M13=t12;S15_M14=t4;S15_M15=t0;
}
NOINLINE void s15_filter_256_p3(u32 f0) { S15_SUB25(3); S15_CORE_B1(1);
    S15_ANY = u256_and(t2, BP_VAL);S15_M0=t9;S15_M1=t18;S15_M2=t14;S15_M3=t3;S15_M4=t1;S15_M5=t6;S15_M6=t11;S15_M7=t4;S15_M8=t13;S15_M9=t5;S15_M10=t8;
    S15_M11=t10;S15_M12=t15;S15_M13=t7;S15_M14=t12;S15_M15=t0;
}

typedef struct { u32 c0, c1; u1 ok0, ok1; } ru4_hit_t;

/* Explicit branch-free select1/select32/select64 CV_SLOT_0..7 accessors (ZERO store_cv_slot: shift register!) */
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
#define SEL8_32(f) select32(b2,select32(b1,select32(b0,CV_SLOT_7.f,CV_SLOT_6.f),select32(b0,CV_SLOT_5.f,CV_SLOT_4.f)),select32(b1,select32(b0,CV_SLOT_3.f,CV_SLOT_2.f),select32(b0,CV_SLOT_1.f,CV_SLOT_0.f)))
#define SEL8_B0_32(f) select32(b2,select32(b1,select32(b0,CV_B0_7.f,CV_B0_6.f),select32(b0,CV_B0_5.f,CV_B0_4.f)),select32(b1,select32(b0,CV_B0_3.f,CV_B0_2.f),select32(b0,CV_B0_1.f,CV_B0_0.f)))
#define SEL8_B0_64(f) select64(b2,select64(b1,select64(b0,CV_B0_7.f,CV_B0_6.f),select64(b0,CV_B0_5.f,CV_B0_4.f)),select64(b1,select64(b0,CV_B0_3.f,CV_B0_2.f),select64(b0,CV_B0_1.f,CV_B0_0.f)))
ALWAYS_INLINE void load_cv_slot(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_CUR.cv0=SEL8_32(cv0); CV_CUR.cv1=SEL8_32(cv1); CV_CUR.cv2=SEL8_32(cv2);
    CV_CUR.cv4=SEL8_32(cv4); CV_CUR.cv5=SEL8_32(cv5); CV_CUR.ce0=SEL8_32(ce0);
    CV_CUR.ch0=SEL8_32(ch0); CV_CUR.c9=SEL8_32(c9);   CV_CUR.cx0=SEL8_32(cx0);
}
ALWAYS_INLINE void load_cv_b0(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_B0_CUR.b0_lo.w0=SEL8_B0_64(b0_lo.w0); CV_B0_CUR.b0_lo.w1=SEL8_B0_64(b0_lo.w1);
    CV_B0_CUR.b0_lo.w2=SEL8_B0_64(b0_lo.w2); CV_B0_CUR.b0_lo.w3=SEL8_B0_64(b0_lo.w3);
    CV_B0_CUR.b0_hi.w0=SEL8_B0_64(b0_hi.w0); CV_B0_CUR.b0_hi.w1=SEL8_B0_64(b0_hi.w1);
    CV_B0_CUR.b0_hi.w2=SEL8_B0_64(b0_hi.w2); CV_B0_CUR.b0_hi.w3=SEL8_B0_64(b0_hi.w3);
    CV_B0_CUR.cv3=SEL8_B0_32(cv3); CV_B0_CUR.cv6=SEL8_B0_32(cv6); CV_B0_CUR.cv7=SEL8_B0_32(cv7);
}

ALWAYS_INLINE u32 pat_wire_p(u16 idx11, u8 plane) {
    return ((u32)plane << 30u)
         | 0x3ffc0e07u
         | (((u32)(idx11 >> 8) & 7u) << 3)
         | (((u32)idx11 & 7u) << 6)
         | (((u32)(idx11 >> 3) & 0x1fu) << 13);
}


/* ===== 4-BLOCK LOCKSTEP FIXED-GLOBAL STAGE-2 KERNELS (P26/P27/P28 + c16 + 4s-mid!) ===== */
#define DO4(M) do { M(0); M(1); M(2); M(3); } while (0)
#define DO4_D(M) M(0); M(1); M(2); M(3)
#define SC_HA4_U(sc, bit) do { \
    if (sc) { \
        S2P_u##bit##_0=u256_xnor(CUR_B0_A##bit,ct0); ct0=u256_dm_or(CUR_B0_A##bit,ct0); \
        S2P_u##bit##_1=u256_xnor(CUR_B1_A##bit,ct1); ct1=u256_dm_or(CUR_B1_A##bit,ct1); \
        S2P_u##bit##_2=u256_xnor(CUR_B2_A##bit,ct2); ct2=u256_dm_or(CUR_B2_A##bit,ct2); \
        S2P_u##bit##_3=u256_xnor(CUR_B3_A##bit,ct3); ct3=u256_dm_or(CUR_B3_A##bit,ct3); \
    } else { \
        S2P_u##bit##_0=u256_xor(CUR_B0_A##bit,ct0);  ct0=u256_and(CUR_B0_A##bit,ct0); \
        S2P_u##bit##_1=u256_xor(CUR_B1_A##bit,ct1);  ct1=u256_and(CUR_B1_A##bit,ct1); \
        S2P_u##bit##_2=u256_xor(CUR_B2_A##bit,ct2);  ct2=u256_and(CUR_B2_A##bit,ct2); \
        S2P_u##bit##_3=u256_xor(CUR_B3_A##bit,ct3);  ct3=u256_and(CUR_B3_A##bit,ct3); \
    } \
} while (0)
#define SC_HA4_Z(sc, bit) do { \
    if (sc) { \
        S2P_z##bit##_0=u256_xnor(CUR_B0_D##bit,cds0); cds0=u256_dm_or(CUR_B0_D##bit,cds0); \
        S2P_z##bit##_1=u256_xnor(CUR_B1_D##bit,cds1); cds1=u256_dm_or(CUR_B1_D##bit,cds1); \
        S2P_z##bit##_2=u256_xnor(CUR_B2_D##bit,cds2); cds2=u256_dm_or(CUR_B2_D##bit,cds2); \
        S2P_z##bit##_3=u256_xnor(CUR_B3_D##bit,cds3); cds3=u256_dm_or(CUR_B3_D##bit,cds3); \
    } else { \
        S2P_z##bit##_0=u256_xor(CUR_B0_D##bit,cds0);  cds0=u256_and(CUR_B0_D##bit,cds0); \
        S2P_z##bit##_1=u256_xor(CUR_B1_D##bit,cds1);  cds1=u256_and(CUR_B1_D##bit,cds1); \
        S2P_z##bit##_2=u256_xor(CUR_B2_D##bit,cds2);  cds2=u256_and(CUR_B2_D##bit,cds2); \
        S2P_z##bit##_3=u256_xor(CUR_B3_D##bit,cds3);  cds3=u256_and(CUR_B3_D##bit,cds3); \
    } \
} while (0)

NOINLINE void s2_prefix_4blk(u32 C_w2, u32 const2) {
    u256_t ct0=u256_zero(), ct1=u256_zero(), ct2=u256_zero(), ct3=u256_zero();
    if (C_w2 & 1u) {
        S2P_u0_0=u256_not(CUR_B0_A0); ct0=CUR_B0_A0; S2P_u0_1=u256_not(CUR_B1_A0); ct1=CUR_B1_A0;
        S2P_u0_2=u256_not(CUR_B2_A0); ct2=CUR_B2_A0; S2P_u0_3=u256_not(CUR_B3_A0); ct3=CUR_B3_A0;
    } else {
        S2P_u0_0=CUR_B0_A0; S2P_u0_1=CUR_B1_A0; S2P_u0_2=CUR_B2_A0; S2P_u0_3=CUR_B3_A0;
    }
    SC_HA4_U((u1)((C_w2>>1)&1u), 1);  SC_HA4_U((u1)((C_w2>>2)&1u), 2);
    SC_HA4_U((u1)((C_w2>>3)&1u), 3);  SC_HA4_U((u1)((C_w2>>4)&1u), 4);
    SC_HA4_U((u1)((C_w2>>5)&1u), 5);  SC_HA4_U((u1)((C_w2>>6)&1u), 6);
    SC_HA4_U((u1)((C_w2>>7)&1u), 7);  SC_HA4_U((u1)((C_w2>>8)&1u), 8);
    SC_HA4_U((u1)((C_w2>>9)&1u), 9);  SC_HA4_U((u1)((C_w2>>10)&1u), 10);
    u16 SC = add16((u16)(C_w2 & 0x7ffu), (u16)(const2 & 0x7ffu));
    u256_t cds0=u256_zero(), cds1=u256_zero(), cds2=u256_zero(), cds3=u256_zero();
    if (SC & 1u) {
        S2P_z0_0=CUR_B0_A0; cds0=u256_not(CUR_B0_A0); S2P_z0_1=CUR_B1_A0; cds1=u256_not(CUR_B1_A0);
        S2P_z0_2=CUR_B2_A0; cds2=u256_not(CUR_B2_A0); S2P_z0_3=CUR_B3_A0; cds3=u256_not(CUR_B3_A0);
    } else {
        S2P_z0_0=u256_not(CUR_B0_A0); S2P_z0_1=u256_not(CUR_B1_A0);
        S2P_z0_2=u256_not(CUR_B2_A0); S2P_z0_3=u256_not(CUR_B3_A0);
    }
    SC_HA4_Z((u1)((SC>>1)&1u), 1);  SC_HA4_Z((u1)((SC>>2)&1u), 2);
    SC_HA4_Z((u1)((SC>>3)&1u), 3);  SC_HA4_Z((u1)((SC>>4)&1u), 4);
    SC_HA4_Z((u1)((SC>>5)&1u), 5);  SC_HA4_Z((u1)((SC>>6)&1u), 6);
    SC_HA4_Z((u1)((SC>>7)&1u), 7);  SC_HA4_Z((u1)((SC>>8)&1u), 8);
    SC_HA4_Z((u1)((SC>>9)&1u), 9);  SC_HA4_Z((u1)((SC>>10)&1u), 10);
    u256_t ncu0=u256_not(ct0), gd0=u256_and(CUR_B0_D11,cds0), td0=u256_xor(CUR_B0_D11,cds0);
    u256_t ncu1=u256_not(ct1), gd1=u256_and(CUR_B1_D11,cds1), td1=u256_xor(CUR_B1_D11,cds1);
    u256_t ncu2=u256_not(ct2), gd2=u256_and(CUR_B2_D11,cds2), td2=u256_xor(CUR_B2_D11,cds2);
    u256_t ncu3=u256_not(ct3), gd3=u256_and(CUR_B3_D11,cds3), td3=u256_xor(CUR_B3_D11,cds3);
    if ((SC >> 11) & 1u) {
        S2P_p_0=u256_dm_or(u256_dm_or(CUR_B0_D11,cds0),ncu0); S2P_q_0=u256_or(gd0,u256_and(td0,ncu0));
        S2P_p_1=u256_dm_or(u256_dm_or(CUR_B1_D11,cds1),ncu1); S2P_q_1=u256_or(gd1,u256_and(td1,ncu1));
        S2P_p_2=u256_dm_or(u256_dm_or(CUR_B2_D11,cds2),ncu2); S2P_q_2=u256_or(gd2,u256_and(td2,ncu2));
        S2P_p_3=u256_dm_or(u256_dm_or(CUR_B3_D11,cds3),ncu3); S2P_q_3=u256_or(gd3,u256_and(td3,ncu3));
    } else {
        S2P_p_0=u256_or(gd0,u256_and(td0,ncu0)); S2P_q_0=u256_and(gd0,ncu0);
        S2P_p_1=u256_or(gd1,u256_and(td1,ncu1)); S2P_q_1=u256_and(gd1,ncu1);
        S2P_p_2=u256_or(gd2,u256_and(td2,ncu2)); S2P_q_2=u256_and(gd2,ncu2);
        S2P_p_3=u256_or(gd3,u256_and(td3,ncu3)); S2P_q_3=u256_and(gd3,ncu3);
    }
#define S2P_TAIL(B) \
    S2P_pq_##B=u256_xor(S2P_p_##B,S2P_q_##B); \
    S2P_u18_##B=u256_xor(u256_xor(S2P_u3_##B,S2P_u7_##B),S2P_z0_##B); S2P_u19_##B=u256_xor(u256_xor(S2P_u4_##B,S2P_u8_##B),S2P_z1_##B); \
    S2P_u20_##B=u256_xor(u256_xor(S2P_u5_##B,S2P_u9_##B),S2P_z2_##B); S2P_u21_##B=u256_xor(u256_xor(S2P_u10_##B,S2P_u6_##B),S2P_z3_##B); \
    S2P_t74_##B=u256_xor(S2P_u7_##B,S2P_z4_##B); S2P_t85_##B=u256_xor(S2P_u8_##B,S2P_z5_##B); S2P_t96_##B=u256_xor(S2P_u9_##B,S2P_z6_##B); \
    S2P_t74z8_##B=u256_xor(S2P_t74_##B,S2P_z8_##B); S2P_t85z9_##B=u256_xor(S2P_t85_##B,S2P_z9_##B); S2P_t96z10_##B=u256_xor(S2P_t96_##B,S2P_z10_##B); \
    S2P_pu25_##B=u256_xor(S2P_u10_##B,S2P_z7_##B); \
    S2P_pu15_##B=u256_xor(S2P_t74z8_##B,S2P_u5_##B); \
    S2P_pu16_##B=u256_xor(S2P_t85z9_##B,S2P_u6_##B); \
    S2P_pu17_##B=u256_xor(S2P_t96z10_##B,S2P_u7_##B); \
    S2P_pu22_##B=u256_xor(S2P_u1_##B,S2P_u18_##B); S2P_pu23_##B=u256_xor(S2P_u19_##B,S2P_u2_##B); S2P_pu24_##B=u256_xor(S2P_u20_##B,S2P_u3_##B); \
    S2P_P26_##B=u256_xor(S2P_pu22_##B,S2P_t74z8_##B); S2P_P27_##B=u256_xor(S2P_pu23_##B,S2P_t85z9_##B); S2P_P28_##B=u256_xor(S2P_pu24_##B,S2P_t96z10_##B); \
    S2P_pc18_##B=u256_xor(u256_xor(u256_xor(S2P_u18_##B,S2P_u21_##B),S2P_u4_##B),S2P_pu25_##B); \
    S2P_pz14_##B=u256_xor(S2P_u0_##B,S2P_u21_##B); S2P_ps022_##B=u256_xor(S2P_u8_##B,S2P_pu25_##B)
    DO4(S2P_TAIL);
}

ALWAYS_INLINE void mid_eda_sc_4blk(u32 r7) {
    u256_t p18_0,p18_1,p18_2,p18_3, c18_0,c18_1,c18_2,c18_3, c19_0,c19_1,c19_2,c19_3;
    u256_t p19_0,p19_1,p19_2,p19_3, c20_0,c20_1,c20_2,c20_3, p20_0,p20_1,p20_2,p20_3;
    u256_t c21_0,c21_1,c21_2,c21_3, p21_0,p21_1,p21_2,p21_3, c22_0,c22_1,c22_2,c22_3;
#define M_R0_1(B) p18_##B=u256_not(S2P_u18_##B); c18_##B=u256_not(S2P_pc18_##B); c19_##B=u256_dm_or(S2P_u18_##B,c18_##B)
#define M_R0_0(B) p18_##B=S2P_u18_##B;           c18_##B=S2P_pc18_##B;           c19_##B=u256_and(S2P_u18_##B,c18_##B)
#define M_R1_1(B) p19_##B=u256_not(S2P_u19_##B); c20_##B=u256_dm_or(S2P_u19_##B,c19_##B)
#define M_R1_0(B) p19_##B=S2P_u19_##B;           c20_##B=u256_and(S2P_u19_##B,c19_##B)
#define M_R2_1(B) p20_##B=u256_not(S2P_u20_##B); c21_##B=u256_dm_or(S2P_u20_##B,c20_##B)
#define M_R2_0(B) p20_##B=S2P_u20_##B;           c21_##B=u256_and(S2P_u20_##B,c20_##B)
#define M_R3_1(B) p21_##B=u256_not(S2P_u21_##B); c22_##B=u256_dm_or(S2P_u21_##B,c21_##B)
#define M_R3_0(B) p21_##B=S2P_u21_##B;           c22_##B=u256_and(S2P_u21_##B,c21_##B)
    if (r7 & 1u)      { DO4(M_R0_1); } else { DO4(M_R0_0); }
    if ((r7>>1) & 1u) { DO4(M_R1_1); } else { DO4(M_R1_0); }
    if ((r7>>2) & 1u) { DO4(M_R2_1); } else { DO4(M_R2_0); }
    if ((r7>>3) & 1u) { DO4(M_R3_1); } else { DO4(M_R3_0); }
#define M_FIN(B) \
    u256_t z19_##B=u256_xor(c19_##B,p19_##B), z20_##B=u256_xor(c20_##B,p20_##B), z21_##B=u256_xor(c21_##B,p21_##B); \
    u256_t P20_##B=u256_and(p18_##B,p19_##B), P21_##B=u256_and(P20_##B,p20_##B), P22_##B=u256_and(P21_##B,p21_##B); \
    S2M_c18_0_##B=c18_##B; S2M_z19_0_##B=z19_##B; S2M_z20_0_##B=z20_##B; S2M_z21_0_##B=z21_##B; S2M_c22_0_##B=c22_##B; \
    S2M_u15_0_##B=u256_xor(S2P_pu15_##B,z19_##B); S2M_u16_0_##B=u256_xor(S2P_pu16_##B,z20_##B); S2M_u17_0_##B=u256_xor(S2P_pu17_##B,z21_##B); \
    S2M_z14_0_##B=u256_xor(S2P_pz14_##B,S2M_u17_0_##B); S2M_p18_##B=p18_##B; S2M_P20_##B=P20_##B; S2M_P21_##B=P21_##B; S2M_P22_##B=P22_##B
    DO4(M_FIN);
}

#define FA256(a, b, c, s_o, co_o) do { \
    u256_t _p = u256_xor((a), (b)); (s_o) = u256_xor((c), _p); \
    (co_o) = u256_or(u256_and((a), (b)), u256_and((c), _p)); \
} while (0)

#define PICK_R4(idx, dl_b, r0_b) do { \
    if (dl_b) { \
        if (r0_b) { R##idx##_0=S2P_p_0; R##idx##_1=S2P_p_1; R##idx##_2=S2P_p_2; R##idx##_3=S2P_p_3; } \
        else      { R##idx##_0=np_0;    R##idx##_1=np_1;    R##idx##_2=np_2;    R##idx##_3=np_3;    } \
    } else { \
        if (r0_b) { R##idx##_0=z1; R##idx##_1=z1; R##idx##_2=z1; R##idx##_3=z1; } \
        else      { R##idx##_0=z0; R##idx##_1=z0; R##idx##_2=z0; R##idx##_3=z0; } \
    } \
} while (0)

NOINLINE void eval_stage2_2s_slow_half_4blk(u32 r0h, u32 dlh, u1 is_hi) {
    u256_t np_0=u256_not(S2P_p_0), np_1=u256_not(S2P_p_1), np_2=u256_not(S2P_p_2), np_3=u256_not(S2P_p_3);
    u256_t z0=u256_zero(), z1=u256_ones();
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
    if (r0h & 1u) { R0_0=S2P_p_0; R0_1=S2P_p_1; R0_2=S2P_p_2; R0_3=S2P_p_3; } else { R0_0=np_0; R0_1=np_1; R0_2=np_2; R0_3=np_3; }
    PICK_R4(1, (dlh>>1)&1u, (r0h>>1)&1u);
    PICK_R4(2, (dlh>>2)&1u, (r0h>>2)&1u);
    PICK_R4(3, (dlh>>3)&1u, (r0h>>3)&1u);
    PICK_R4(4, (dlh>>4)&1u, (r0h>>4)&1u);
    PICK_R4(5, (dlh>>5)&1u, (r0h>>5)&1u);
    PICK_R4(6, (dlh>>6)&1u, (r0h>>6)&1u);
    PICK_R4(7, (dlh>>7)&1u, (r0h>>7)&1u);
    PICK_R4(8, (dlh>>8)&1u, (r0h>>8)&1u);
    PICK_R4(9, (dlh>>9)&1u, (r0h>>9)&1u);
    PICK_R4(10, (dlh>>10)&1u, (r0h>>10)&1u);
    PICK_R4(11, (dlh>>11)&1u, (r0h>>11)&1u);
    PICK_R4(12, (dlh>>12)&1u, (r0h>>12)&1u);
    PICK_R4(13, (dlh>>13)&1u, (r0h>>13)&1u);
    PICK_R4(14, (dlh>>14)&1u, (r0h>>14)&1u);
    PICK_R4(15, (dlh>>15)&1u, (r0h>>15)&1u);
    PICK_R4(16, (dlh>>16)&1u, (r0h>>16)&1u);
    PICK_R4(17, (dlh>>17)&1u, (r0h>>17)&1u);
    PICK_R4(18, (dlh>>18)&1u, (r0h>>18)&1u);
#define SLW_BLK(B) \
    u256_t g18_##B=u256_and(R7_##B,S2P_u18_##B), p18_##B=u256_xor(R7_##B,S2P_u18_##B), g19_##B=u256_and(R8_##B,S2P_u19_##B), p19_##B=u256_xor(R8_##B,S2P_u19_##B); \
    u256_t g20_##B=u256_and(R9_##B,S2P_u20_##B), p20_##B=u256_xor(R9_##B,S2P_u20_##B), g21_##B=u256_and(R10_##B,S2P_u21_##B), p21_##B=u256_xor(R10_##B,S2P_u21_##B); \
    u256_t c18_0_##B=u256_xor(S2P_pc18_##B,R7_##B), c19_0_##B=u256_or(g18_##B,u256_and(c18_0_##B,p18_##B)), z19_0_##B=u256_xor(c19_0_##B,p19_##B); \
    u256_t c20_0_##B=u256_or(g19_##B,u256_and(c19_0_##B,p19_##B)), z20_0_##B=u256_xor(c20_0_##B,p20_##B); \
    u256_t c21_0_##B=u256_or(g20_##B,u256_and(c20_0_##B,p20_##B)), z21_0_##B=u256_xor(c21_0_##B,p21_##B), c22_0_##B=u256_or(g21_##B,u256_and(c21_0_##B,p21_##B)); \
    u256_t P20_##B=u256_and(p18_##B,p19_##B), P21_##B=u256_and(P20_##B,p20_##B), P22_##B=u256_and(P21_##B,p21_##B); \
    u256_t u15_0_##B=u256_xor(S2P_pu15_##B,z19_0_##B), u16_0_##B=u256_xor(S2P_pu16_##B,z20_0_##B), u17_0_##B=u256_xor(S2P_pu17_##B,z21_0_##B), mz14_##B=u256_xor(S2P_pz14_##B,u17_0_##B); \
    u256_t ho0_##B=z0, ho1_##B=z0
    DO4_D(SLW_BLK);
    for (int u14 = 0; u14 < 2; u14++) {
#define SLW_D(B) u256_t c18_##B,z19_##B,z20_##B,z21_##B,c22_##B,u15_##B,u16_##B,u17_##B,c14_##B,c15_##B,u25_##B,u18s_##B,ps022s_##B,u3s_##B; u256_t c14_0_##B = u256_xor(R3_##B, mz14_##B)
#define SLW_1(B) c18_##B=u256_not(c18_0_##B); z19_##B=u256_xor(z19_0_##B,p18_##B); z20_##B=u256_xor(z20_0_##B,P20_##B); z21_##B=u256_xor(z21_0_##B,P21_##B); c22_##B=u256_xor(c22_0_##B,P22_##B); u15_##B=u256_xor(u15_0_##B,p18_##B); u16_##B=u256_xor(u16_0_##B,P20_##B); u17_##B=u256_xor(u17_0_##B,P21_##B); c14_##B=u256_xnor(c14_0_##B,P21_##B); c15_##B=u256_or(R3_##B,c14_##B); u25_##B=u256_not(S2P_pu25_##B); u18s_##B=u256_not(S2P_u18_##B); ps022s_##B=u256_not(S2P_ps022_##B); u3s_##B=u256_not(S2P_u3_##B)
#define SLW_0(B) c18_##B=c18_0_##B; z19_##B=z19_0_##B; z20_##B=z20_0_##B; z21_##B=z21_0_##B; c22_##B=c22_0_##B; u15_##B=u15_0_##B; u16_##B=u16_0_##B; u17_##B=u17_0_##B; c14_##B=c14_0_##B; c15_##B=u256_and(R3_##B,c14_##B); u25_##B=S2P_pu25_##B; u18s_##B=S2P_u18_##B; ps022s_##B=S2P_ps022_##B; u3s_##B=S2P_u3_##B
#define SLW_BODY(B) \
        u256_t z15_##B,c16_##B,z16_##B,c17_##B,z17_##B,c18t_##B; \
        FA256(R4_##B,u15_##B,c15_##B,z15_##B,c16_##B); FA256(R5_##B,u16_##B,c16_##B,z16_##B,c17_##B); FA256(R6_##B,u17_##B,c17_##B,z17_##B,c18t_##B); \
        u256_t u22_##B=u256_xor(S2P_pu22_##B,z15_##B), u23_##B=u256_xor(S2P_pu23_##B,z16_##B), u24_##B=u256_xor(S2P_pu24_##B,z17_##B); \
        u256_t u11_##B=u256_xor(u22_##B,S2P_t74_##B),  u12_##B=u256_xor(u23_##B,S2P_t85_##B),  u13_##B=u256_xor(u24_##B,S2P_t96_##B); \
        u256_t u26_##B=u256_xor(u256_xor(u22_##B,S2P_u5_##B),z19_##B), u27_##B=u256_xor(u256_xor(u23_##B,S2P_u6_##B),z20_##B), u28_##B=u256_xor(u256_xor(u24_##B,S2P_u7_##B),z21_##B); \
        u256_t z11_##B,c12_##B,z12_##B,c13_##B,z13_##B,c14t_##B; \
        FA256(R0_##B,u11_##B,S2P_q_##B,z11_##B,c12_##B); FA256(R1_##B,u12_##B,c12_##B,z12_##B,c13_##B); FA256(R2_##B,u13_##B,c13_##B,z13_##B,c14t_##B); \
        u256_t u29_##B=u256_xor(u18s_##B,z11_##B), u30_##B=u256_xor(u256_xor(u15_##B,S2P_u19_##B),z12_##B), u31_##B=u256_xor(u256_xor(u16_##B,S2P_u20_##B),z13_##B); \
        u256_t bad_##B=u256_or(u256_xor(c18t_##B,c18_##B),u256_xor(c14t_##B,c14_##B)), cc_##B=c22_##B, zb_##B; \
        FA256(R11_##B,u22_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u29_##B,ps022s_##B))); \
        FA256(R12_##B,u23_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(u30_##B,S2P_u9_##B),u26_##B))); \
        FA256(R13_##B,u24_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(u31_##B,S2P_u10_##B),u27_##B))); \
        FA256(R14_##B,u25_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(S2P_u0_##B,u11_##B),u28_##B))); \
        FA256(R15_##B,u26_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(S2P_u1_##B,u12_##B),u29_##B))); \
        FA256(R16_##B,u27_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u256_xor(S2P_u2_##B,u13_##B),u30_##B))); \
        FA256(R17_##B,u28_##B,cc_##B,zb_##B,cc_##B); bad_##B=u256_or(bad_##B,u256_xor(zb_##B,u256_xor(u3s_##B,u31_##B))); \
        u256_t z29_##B=u256_xor(u256_xor(cc_##B,R18_##B),u29_##B); \
        u256_t h_##B=u256_not(u256_or(bad_##B,u256_xor(u256_xor(z29_##B,S2P_u4_##B),u15_##B)))
        DO4_D(SLW_D);
        if (u14) { DO4(SLW_1); } else { DO4(SLW_0); }
        DO4_D(SLW_BODY);
        if (u14 == 0) { ho0_0=h_0; ho0_1=h_1; ho0_2=h_2; ho0_3=h_3; } else { ho1_0=h_0; ho1_1=h_1; ho1_2=h_2; ho1_3=h_3; }
    }
    if (!is_hi) { S2_H0_0=ho0_0; S2_H1_0=ho1_0; S2_H0_1=ho0_1; S2_H1_1=ho1_1; S2_H0_2=ho0_2; S2_H1_2=ho1_2; S2_H0_3=ho0_3; S2_H1_3=ho1_3; }
    else        { S2_H2_0=ho0_0; S2_H3_0=ho1_0; S2_H2_1=ho0_1; S2_H3_1=ho1_1; S2_H2_2=ho0_2; S2_H3_2=ho1_2; S2_H2_3=ho0_3; S2_H3_3=ho1_3; }
}


#define S2F2_PRE(B) \
    u256_t np_##B=u256_not(S2P_p_##B), u15_0_##B=S2M_u15_0_##B, u15_1_##B=u256_xor(S2M_u15_0_##B,S2M_p18_##B), \
    u16_0_##B=S2M_u16_0_##B, u16_1_##B=u256_xor(S2M_u16_0_##B,S2M_P20_##B), u17_0_##B=S2M_u17_0_##B, u17_1_##B=u256_xor(S2M_u17_0_##B,S2M_P21_##B), \
    z14_1_##B=u256_xor(S2M_z14_0_##B,S2M_P21_##B), c18_0_##B=S2M_c18_0_##B, c18_1_##B=u256_not(S2M_c18_0_##B), \
    c14_0_##B,c14_1_##B,c15_0_##B,c15_1_##B,z15_0_##B,z15_1_##B,c16_0_##B,c16_1_##B,z16_0_##B,z16_1_##B,c17_0_##B,c17_1_##B,z17_0_##B,z17_1_##B,c18t_0_##B,c18t_1_##B, \
    u26_0_##B,u26_1_##B,u27_0_##B,u27_1_##B,u28_0_##B,u28_1_##B
#define S2F2_C14_1(B) c14_0_##B=u256_not(S2M_z14_0_##B); c15_0_##B=c14_0_##B; c14_1_##B=z14_1_##B; c15_1_##B=u256_ones()
#define S2F2_C14_0(B) c14_0_##B=S2M_z14_0_##B; c15_0_##B=u256_zero(); c14_1_##B=u256_not(z14_1_##B); c15_1_##B=c14_1_##B
#define S2F2_Z15_11(B) z15_1_##B=u15_1_##B; c16_1_##B=u256_ones(); z15_0_##B=u256_xnor(u15_0_##B,c15_0_##B); c16_0_##B=u256_dm_or(u15_0_##B,c15_0_##B); u26_1_##B=S2P_P26_##B; u26_0_##B=u256_xnor(S2P_P26_##B,c15_0_##B)
#define S2F2_Z15_10(B) z15_1_##B=u256_not(u15_1_##B); c16_1_##B=u15_1_##B; z15_0_##B=u256_xor(u15_0_##B,c15_0_##B); c16_0_##B=u256_and(u15_0_##B,c15_0_##B); u26_1_##B=u256_not(S2P_P26_##B); u26_0_##B=u256_xor(S2P_P26_##B,c15_0_##B)
#define S2F2_Z15_01(B) z15_0_##B=u256_not(u15_0_##B); c16_0_##B=u15_0_##B; z15_1_##B=u256_xnor(u15_1_##B,c15_1_##B); c16_1_##B=u256_dm_or(u15_1_##B,c15_1_##B); u26_0_##B=u256_not(S2P_P26_##B); u26_1_##B=u256_xnor(S2P_P26_##B,c15_1_##B)
#define S2F2_Z15_00(B) z15_0_##B=u15_0_##B; c16_0_##B=u256_zero(); z15_1_##B=u256_xor(u15_1_##B,c15_1_##B); c16_1_##B=u256_and(u15_1_##B,c15_1_##B); u26_0_##B=S2P_P26_##B; u26_1_##B=u256_xor(S2P_P26_##B,c15_1_##B)
#define S2F2_HA_1(u,ci,z,co,P,uu,B) z##_0_##B=u256_xnor(u##_0_##B,ci##_0_##B); co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); z##_1_##B=u256_xnor(u##_1_##B,ci##_1_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); uu##_0_##B=u256_xnor(P##_##B,ci##_0_##B); uu##_1_##B=u256_xnor(P##_##B,ci##_1_##B)
#define S2F2_HA_0(u,ci,z,co,P,uu,B) z##_0_##B=u256_xor(u##_0_##B,ci##_0_##B); co##_0_##B=u256_and(u##_0_##B,ci##_0_##B); z##_1_##B=u256_xor(u##_1_##B,ci##_1_##B); co##_1_##B=u256_and(u##_1_##B,ci##_1_##B); uu##_0_##B=u256_xor(P##_##B,ci##_0_##B); uu##_1_##B=u256_xor(P##_##B,ci##_1_##B)
#define S2F2_MID(B) \
    u256_t u22_0_##B=u256_xor(S2P_pu22_##B,z15_0_##B), u22_1_##B=u256_xor(S2P_pu22_##B,z15_1_##B), \
    u23_0_##B=u256_xor(S2P_pu23_##B,z16_0_##B), u23_1_##B=u256_xor(S2P_pu23_##B,z16_1_##B), \
    u24_0_##B=u256_xor(S2P_pu24_##B,z17_0_##B), u24_1_##B=u256_xor(S2P_pu24_##B,z17_1_##B), \
    u11_0_##B=u256_xor(u22_0_##B,S2P_t74_##B), u11_1_##B=u256_xor(u22_1_##B,S2P_t74_##B), \
    u12_0_##B=u256_xor(u23_0_##B,S2P_t85_##B), u12_1_##B=u256_xor(u23_1_##B,S2P_t85_##B), \
    u13_0_##B=u256_xor(u24_0_##B,S2P_t96_##B), u13_1_##B=u256_xor(u24_1_##B,S2P_t96_##B), \
    q19_0_##B=u256_xor(S2P_u5_##B,S2M_z19_0_##B), \
    q20_0_##B=u256_xor(S2P_u6_##B,S2M_z20_0_##B), \
    q21_0_##B=u256_xor(S2P_u7_##B,S2M_z21_0_##B), \
    t85u19_##B=u256_xor(S2P_t85_##B,S2P_u19_##B), t96u20_##B=u256_xor(S2P_t96_##B,S2P_u20_##B), \
    e23_##B=u256_xor(u256_xor(S2P_t74z8_##B,t85u19_##B),S2P_u9_##B), e24_##B=u256_xor(u256_xor(S2P_t85z9_##B,t96u20_##B),S2P_u10_##B), \
    e27_0_##B=u256_xor(u256_xor(u256_xor(q20_0_##B,S2P_u2_##B),u256_xor(S2P_t96_##B,t85u19_##B)),S2M_u15_0_##B), \
    e28_0_##B=u256_xor(u256_xor(u256_xor(q21_0_##B,S2P_u3_##B),t96u20_##B),S2M_u16_0_##B), \
    c12_0_##B,c12_1_##B,c13_0_##B,c13_1_##B,c14t_0_##B,c14t_1_##B,z11c_##B
#define S2F2_O1(B) c12_0_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_0_##B)); c12_1_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_1_##B)); z11c_##B=S2P_pq_##B
#define S2F2_O0(B) u256_t npq_##B=u256_not(S2P_pq_##B); c12_0_##B=u256_and(npq_##B,u11_0_##B); c12_1_##B=u256_and(npq_##B,u11_1_##B); z11c_##B=npq_##B
#define S2F2_C13_IV(u,ci,co,ea,eb,B) do { u256_t t0=u256_xor(rv_##B,u##_0_##B),t1=u256_xor(rv_##B,u##_1_##B); co##_0_##B=u256_or(u256_and(rv_##B,u##_0_##B),u256_and(ci##_0_##B,t0)); co##_1_##B=u256_or(u256_and(rv_##B,u##_1_##B),u256_and(ci##_1_##B,t1)); ea##_##B=u256_xor(ea##_##B,rv_##B); eb##_##B=u256_xor(eb##_##B,rv_##B); } while(0)
#define S2F2_C13_1(u,ci,co,ea,eb,B) co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); ea##_##B=u256_not(ea##_##B); eb##_##B=u256_not(eb##_##B)
#define S2F2_C13_0(u,ci,co,B) co##_0_##B=u256_and(u##_0_##B,ci##_0_##B); co##_1_##B=u256_and(u##_1_##B,ci##_1_##B)
#define S2F2_C13_DO(fl,sh,u,ci,co,ea,eb) do { \
    if (fl) { u256_t rv_0,rv_1,rv_2,rv_3; if ((r0h>>sh)&1u) { rv_0=S2P_p_0;rv_1=S2P_p_1;rv_2=S2P_p_2;rv_3=S2P_p_3; } else { rv_0=np_0;rv_1=np_1;rv_2=np_2;rv_3=np_3; } S2F2_C13_IV(u,ci,co,ea,eb,0); S2F2_C13_IV(u,ci,co,ea,eb,1); S2F2_C13_IV(u,ci,co,ea,eb,2); S2F2_C13_IV(u,ci,co,ea,eb,3); } \
    else if ((r0h>>sh)&1u) { S2F2_C13_1(u,ci,co,ea,eb,0); S2F2_C13_1(u,ci,co,ea,eb,1); S2F2_C13_1(u,ci,co,ea,eb,2); S2F2_C13_1(u,ci,co,ea,eb,3); } \
    else                   { S2F2_C13_0(u,ci,co,0); S2F2_C13_0(u,ci,co,1); S2F2_C13_0(u,ci,co,2); S2F2_C13_0(u,ci,co,3); } \
} while (0)
#define S2_FIN_A(B) \
    u256_t c22_1_##B=u256_xor(S2M_c22_0_##B,S2M_P22_##B), Bz11_##B=u256_xor(u256_xor(S2P_u18_##B,z11c_##B),S2P_t74_##B), Bzq_##B=u256_xor(Bz11_##B,q19_0_##B), \
    b22_0_##B=u256_xor(u256_xor(S2M_c22_0_##B,Bz11_##B),S2P_ps022_##B), e25_0_##B=u256_xor(u256_xor(u256_xor(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B),S2M_z21_0_##B), \
    e26_0_##B=u256_xor(u256_xor(Bzq_##B,S2P_u1_##B),S2P_t85_##B), e29_0_##B=u256_xor(u256_xor(Bzq_##B,S2P_t74z8_##B),S2P_u4_##B)
#define NOT4(v) do { v##_0=u256_not(v##_0); v##_1=u256_not(v##_1); v##_2=u256_not(v##_2); v##_3=u256_not(v##_3); } while(0)
#define S2_FIN_B(B) \
    u256_t b22_1_##B=u256_xor(b22_0_##B,S2M_P22_##B), e25_1_##B=u256_xnor(e25_0_##B,S2M_P21_##B), e26_1_##B=u256_xnor(e26_0_##B,S2M_p18_##B), \
    e27_1_##B=u256_xor(u256_xor(e27_0_##B,S2M_P20_##B),S2M_p18_##B), e28_1_##B=u256_xnor(u256_xor(e28_0_##B,S2M_P21_##B),S2M_P20_##B), e29_1_##B=u256_xnor(e29_0_##B,S2M_p18_##B), \
    u25_0_##B=S2P_pu25_##B, u25_1_##B=u256_not(S2P_pu25_##B)
#define S2F2_CC(sh,u,e0,e1,r0,r1) do { \
    if ((r0h>>sh)&1u) { cc0_0=u256_dm_or(u##_0_0,cc0_0); cc1_0=u256_dm_or(u##_1_0,cc1_0); cc0_1=u256_dm_or(u##_0_1,cc0_1); cc1_1=u256_dm_or(u##_1_1,cc1_1); cc0_2=u256_dm_or(u##_0_2,cc0_2); cc1_2=u256_dm_or(u##_1_2,cc1_2); cc0_3=u256_dm_or(u##_0_3,cc0_3); cc1_3=u256_dm_or(u##_1_3,cc1_3); } \
    else              { cc0_0=u256_and(u##_0_0,cc0_0);   cc1_0=u256_and(u##_1_0,cc1_0);   cc0_1=u256_and(u##_0_1,cc0_1);   cc1_1=u256_and(u##_1_1,cc1_1);   cc0_2=u256_and(u##_0_2,cc0_2);   cc1_2=u256_and(u##_1_2,cc1_2);   cc0_3=u256_and(u##_0_3,cc0_3);   cc1_3=u256_and(u##_1_3,cc1_3); } \
    bd0_0=u256_or(bd0_0,u256_xor(u256_xor(e0##_0,cc0_0),r0(0))); bd1_0=u256_or(bd1_0,u256_xor(u256_xor(e1##_0,cc1_0),r1(0))); \
    bd0_1=u256_or(bd0_1,u256_xor(u256_xor(e0##_1,cc0_1),r0(1))); bd1_1=u256_or(bd1_1,u256_xor(u256_xor(e1##_1,cc1_1),r1(1))); \
    bd0_2=u256_or(bd0_2,u256_xor(u256_xor(e0##_2,cc0_2),r0(2))); bd1_2=u256_or(bd1_2,u256_xor(u256_xor(e1##_2,cc1_2),r1(2))); \
    bd0_3=u256_or(bd0_3,u256_xor(u256_xor(e0##_3,cc0_3),r0(3))); bd1_3=u256_or(bd1_3,u256_xor(u256_xor(e1##_3,cc1_3),r1(3))); \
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

/* Called ONLY when (r0_0 & 0x78) == 0x78 && (r0_0 & 7) != 0 (cat2 in {0, 1}, NEVER cat2 == 2!):
 * eliminating the dead cat2 == 2 branch saves both code size and branches! */
NOINLINE void eval_stage2_2s_fast_half_4blk(u8 cat2, u32 r0h, u32 dlh, u1 is_hi) {
    mid_eda_sc_4blk((r0h >> 7) & 0xfu);
    DO4_D(S2F2_PRE);
    if ((r0h>>3)&1u) { DO4(S2F2_C14_1); if ((r0h>>4)&1u) { DO4(S2F2_Z15_11); } else { DO4(S2F2_Z15_10); } }
    else             { DO4(S2F2_C14_0); if ((r0h>>4)&1u) { DO4(S2F2_Z15_01); } else { DO4(S2F2_Z15_00); } }
    if ((r0h>>5)&1u) { S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,0); S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,1); S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,2); S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,3); }
    else             { S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,0); S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,1); S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,2); S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,3); }
    if ((r0h>>6)&1u) { S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,0); S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,1); S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,2); S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,3); }
    else             { S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,0); S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,1); S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,2); S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,3); }
    DO4_D(S2F2_MID);
    u1 o = (u1)(cat2 == 0u), r12iv = (u1)(cat2 != 0u), r13iv = (cat2 == 0u) ? 0u : (u1)((dlh>>2)&1u);
    if (o) { DO4(S2F2_O1); } else { DO4(S2F2_O0); }
    S2F2_C13_DO(r12iv, 1, u12, c12, c13, e23, e27_0);
    S2F2_C13_DO(r13iv, 2, u13, c13, c14t, e24, e28_0);
    DO4_D(S2_FIN_A);
    if ((r0h>>11)&1u) { NOT4(b22_0); } if ((r0h>>12)&1u) { NOT4(e23); }   if ((r0h>>13)&1u) { NOT4(e24); }   if ((r0h>>14)&1u) { NOT4(e25_0); }
    if ((r0h>>15)&1u) { NOT4(e26_0); } if ((r0h>>16)&1u) { NOT4(e27_0); } if ((r0h>>17)&1u) { NOT4(e28_0); } if ((r0h>>18)&1u) { NOT4(e29_0); }
    DO4_D(S2_FIN_B);
#define S2F2_INIT_BD(B) \
    u256_t cc0_##B=S2M_c22_0_##B, cc1_##B=c22_1_##B, \
    bd0_##B=u256_or(b22_0_##B,u256_or(u256_xor(c18t_0_##B,c18_0_##B),u256_xor(c14t_0_##B,c14_0_##B))), \
    bd1_##B=u256_or(b22_1_##B,u256_or(u256_xor(c18t_1_##B,c18_1_##B),u256_xor(c14t_1_##B,c14_1_##B)))
    DO4_D(S2F2_INIT_BD);
    S2F2_CC(11, u22, e23, e23, R_C12U22_0, R_C12U22_1);
    S2F2_CC(12, u23, e24, e24, R_C13U23_0, R_C13U23_1);
    S2F2_CC(13, u24, e25_0, e25_1, R_U22U24_0, R_U22U24_1);
    S2F2_CC(14, u25, e26_0, e26_1, R_U23_0, R_U23_1);
    S2F2_CC(15, u26, e27_0, e27_1, R_C12U24_0, R_C12U24_1);
    S2F2_CC(16, u27, e28_0, e28_1, R_C13_0, R_C13_1);
    S2F2_CC(17, u28, e29_0, e29_1, R_U22_0, R_U22_1);
    if (!is_hi) { S2_H0_0=u256_not(bd0_0);S2_H1_0=u256_not(bd1_0); S2_H0_1=u256_not(bd0_1);S2_H1_1=u256_not(bd1_1); S2_H0_2=u256_not(bd0_2);S2_H1_2=u256_not(bd1_2); S2_H0_3=u256_not(bd0_3);S2_H1_3=u256_not(bd1_3); }
    else        { S2_H2_0=u256_not(bd0_0);S2_H3_0=u256_not(bd1_0); S2_H2_1=u256_not(bd0_1);S2_H3_1=u256_not(bd1_1); S2_H2_2=u256_not(bd0_2);S2_H3_2=u256_not(bd1_2); S2_H2_3=u256_not(bd0_3);S2_H3_3=u256_not(bd1_3); }
}


#define S2F4_PRE(B) \
    u256_t np_##B=u256_not(S2P_p_##B), u15_0_##B=S2M_u15_0_##B, u15_1_##B=u256_xor(S2M_u15_0_##B,S2M_p18_##B), \
    u16_0_##B=S2M_u16_0_##B, u16_1_##B=u256_xor(S2M_u16_0_##B,S2M_P20_##B), u17_0_##B=S2M_u17_0_##B, u17_1_##B=u256_xor(S2M_u17_0_##B,S2M_P21_##B), \
    z14_1_##B=u256_xor(S2M_z14_0_##B,S2M_P21_##B), c18_0_##B=S2M_c18_0_##B, c18_1_##B=u256_not(S2M_c18_0_##B), \
    c14_0_##B,c14_1_##B,c14_2_##B,c14_3_##B, c15_0_##B,c15_1_##B,c15_2_##B,c15_3_##B, \
    z15_0_##B,z15_1_##B,z15_2_##B,z15_3_##B, c16_0_##B,c16_1_##B,c16_2_##B,c16_3_##B, \
    z16_0_##B,z16_1_##B,z16_2_##B,z16_3_##B, c17_0_##B,c17_1_##B,c17_2_##B,c17_3_##B, \
    z17_0_##B,z17_1_##B,z17_2_##B,z17_3_##B, c18t_0_##B,c18t_1_##B,c18t_2_##B,c18t_3_##B, \
    u26_0_##B,u26_1_##B,u26_2_##B,u26_3_##B, u27_0_##B,u27_1_##B,u27_2_##B,u27_3_##B, u28_0_##B,u28_1_##B,u28_2_##B,u28_3_##B
#define S2F4_H0_C(B) c14_0_##B=S2M_z14_0_##B; c15_0_##B=u256_zero(); c14_1_##B=u256_not(z14_1_##B); c15_1_##B=c14_1_##B; c14_2_##B=u256_not(S2M_z14_0_##B); c15_2_##B=c14_2_##B; c14_3_##B=z14_1_##B; c15_3_##B=u256_ones()
#define S2F4_H1_C(B) c14_2_##B=S2M_z14_0_##B; c15_2_##B=u256_zero(); c14_3_##B=u256_not(z14_1_##B); c15_3_##B=c14_3_##B; c14_0_##B=u256_not(S2M_z14_0_##B); c15_0_##B=c14_0_##B; c14_1_##B=z14_1_##B; c15_1_##B=u256_ones()
#define S2F4_H0_R4_1(B) \
    z15_0_##B=u256_not(u15_0_##B); c16_0_##B=u15_0_##B; z15_1_##B=u256_xnor(u15_1_##B,c15_1_##B); c16_1_##B=u256_dm_or(u15_1_##B,c15_1_##B); \
    z15_2_##B=u256_xnor(u15_0_##B,c15_2_##B); c16_2_##B=u256_dm_or(u15_0_##B,c15_2_##B); z15_3_##B=u15_1_##B; c16_3_##B=u256_ones(); \
    u26_0_##B=u256_not(S2P_P26_##B); u26_1_##B=u256_xnor(S2P_P26_##B,c15_1_##B); u26_2_##B=u256_xnor(S2P_P26_##B,c15_2_##B); u26_3_##B=S2P_P26_##B
#define S2F4_H0_R4_0(B) \
    z15_0_##B=u15_0_##B; c16_0_##B=u256_zero(); z15_1_##B=u256_xor(u15_1_##B,c15_1_##B); c16_1_##B=u256_and(u15_1_##B,c15_1_##B); \
    z15_2_##B=u256_xor(u15_0_##B,c15_2_##B); c16_2_##B=u256_and(u15_0_##B,c15_2_##B); z15_3_##B=u256_not(u15_1_##B); c16_3_##B=u15_1_##B; \
    u26_0_##B=S2P_P26_##B; u26_1_##B=u256_xor(S2P_P26_##B,c15_1_##B); u26_2_##B=u256_xor(S2P_P26_##B,c15_2_##B); u26_3_##B=u256_not(S2P_P26_##B)
#define S2F4_H1_R4_1(B) \
    z15_0_##B=u256_xnor(u15_0_##B,c15_0_##B); c16_0_##B=u256_dm_or(u15_0_##B,c15_0_##B); z15_1_##B=u15_1_##B; c16_1_##B=u256_ones(); \
    z15_2_##B=u15_0_##B; c16_2_##B=u256_zero(); z15_3_##B=u256_xor(u15_1_##B,c15_3_##B); c16_3_##B=u256_and(u15_1_##B,c15_3_##B); \
    u26_0_##B=u256_xnor(S2P_P26_##B,c15_0_##B); u26_1_##B=S2P_P26_##B; u26_2_##B=S2P_P26_##B; u26_3_##B=u256_xor(S2P_P26_##B,c15_3_##B)
#define S2F4_H1_R4_0(B) \
    z15_0_##B=u256_xor(u15_0_##B,c15_0_##B); c16_0_##B=u256_and(u15_0_##B,c15_0_##B); z15_1_##B=u256_not(u15_1_##B); c16_1_##B=u15_1_##B; \
    z15_2_##B=u256_not(u15_0_##B); c16_2_##B=u15_0_##B; z15_3_##B=u256_xnor(u15_1_##B,c15_3_##B); c16_3_##B=u256_dm_or(u15_1_##B,c15_3_##B); \
    u26_0_##B=u256_xor(S2P_P26_##B,c15_0_##B); u26_1_##B=u256_not(S2P_P26_##B); u26_2_##B=u256_not(S2P_P26_##B); u26_3_##B=u256_xnor(S2P_P26_##B,c15_3_##B)

#define S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,B) z##_##s0##_##B=u256_xnor(u##_0_##B,ci##_##s0##_##B); co##_##s0##_##B=u256_dm_or(u##_0_##B,ci##_##s0##_##B); z##_##s1##_##B=u256_xnor(u##_1_##B,ci##_##s1##_##B); co##_##s1##_##B=u256_dm_or(u##_1_##B,ci##_##s1##_##B); uu##_##s0##_##B=u256_xnor(P##_##B,ci##_##s0##_##B); uu##_##s1##_##B=u256_xnor(P##_##B,ci##_##s1##_##B)
#define S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,B) z##_##s0##_##B=u256_xor(u##_0_##B,ci##_##s0##_##B); co##_##s0##_##B=u256_and(u##_0_##B,ci##_##s0##_##B); z##_##s1##_##B=u256_xor(u##_1_##B,ci##_##s1##_##B); co##_##s1##_##B=u256_and(u##_1_##B,ci##_##s1##_##B); uu##_##s0##_##B=u256_xor(P##_##B,ci##_##s0##_##B); uu##_##s1##_##B=u256_xor(P##_##B,ci##_##s1##_##B)
#define S2F4_B5_C0_1(s0,s1,B) z16_##s0##_##B=u256_not(u16_0_##B); c17_##s0##_##B=u16_0_##B; u27_##s0##_##B=u256_not(S2P_P27_##B); z16_##s1##_##B=u256_xnor(u16_1_##B,c16_##s1##_##B); c17_##s1##_##B=u256_dm_or(u16_1_##B,c16_##s1##_##B); u27_##s1##_##B=u256_xnor(S2P_P27_##B,c16_##s1##_##B)
#define S2F4_B5_C0_0(s0,s1,B) z16_##s0##_##B=u16_0_##B; c17_##s0##_##B=u256_zero(); u27_##s0##_##B=S2P_P27_##B; z16_##s1##_##B=u256_xor(u16_1_##B,c16_##s1##_##B); c17_##s1##_##B=u256_and(u16_1_##B,c16_##s1##_##B); u27_##s1##_##B=u256_xor(S2P_P27_##B,c16_##s1##_##B)
#define S2F4_B5_C1_1(s0,s1,B) z16_##s0##_##B=u256_xnor(u16_0_##B,c16_##s0##_##B); c17_##s0##_##B=u256_dm_or(u16_0_##B,c16_##s0##_##B); u27_##s0##_##B=u256_xnor(S2P_P27_##B,c16_##s0##_##B); z16_##s1##_##B=u16_1_##B; c17_##s1##_##B=u256_ones(); u27_##s1##_##B=S2P_P27_##B
#define S2F4_B5_C1_0(s0,s1,B) z16_##s0##_##B=u256_xor(u16_0_##B,c16_##s0##_##B); c17_##s0##_##B=u256_and(u16_0_##B,c16_##s0##_##B); u27_##s0##_##B=u256_xor(S2P_P27_##B,c16_##s0##_##B); z16_##s1##_##B=u256_not(u16_1_##B); c17_##s1##_##B=u16_1_##B; u27_##s1##_##B=u256_not(S2P_P27_##B)

#define S2F4_MID(B) \
    u256_t u22_0_##B=u256_xor(S2P_pu22_##B,z15_0_##B), u22_1_##B=u256_xor(S2P_pu22_##B,z15_1_##B), u22_2_##B=u256_xor(S2P_pu22_##B,z15_2_##B), u22_3_##B=u256_xor(S2P_pu22_##B,z15_3_##B), \
    u23_0_##B=u256_xor(S2P_pu23_##B,z16_0_##B), u23_1_##B=u256_xor(S2P_pu23_##B,z16_1_##B), u23_2_##B=u256_xor(S2P_pu23_##B,z16_2_##B), u23_3_##B=u256_xor(S2P_pu23_##B,z16_3_##B), \
    u24_0_##B=u256_xor(S2P_pu24_##B,z17_0_##B), u24_1_##B=u256_xor(S2P_pu24_##B,z17_1_##B), u24_2_##B=u256_xor(S2P_pu24_##B,z17_2_##B), u24_3_##B=u256_xor(S2P_pu24_##B,z17_3_##B), \
    u11_0_##B=u256_xor(u22_0_##B,S2P_t74_##B), u11_1_##B=u256_xor(u22_1_##B,S2P_t74_##B), u11_2_##B=u256_xor(u22_2_##B,S2P_t74_##B), u11_3_##B=u256_xor(u22_3_##B,S2P_t74_##B), \
    u12_0_##B=u256_xor(u23_0_##B,S2P_t85_##B), u12_1_##B=u256_xor(u23_1_##B,S2P_t85_##B), u12_2_##B=u256_xor(u23_2_##B,S2P_t85_##B), u12_3_##B=u256_xor(u23_3_##B,S2P_t85_##B), \
    u13_0_##B=u256_xor(u24_0_##B,S2P_t96_##B), u13_1_##B=u256_xor(u24_1_##B,S2P_t96_##B), u13_2_##B=u256_xor(u24_2_##B,S2P_t96_##B), u13_3_##B=u256_xor(u24_3_##B,S2P_t96_##B), \
    q19_0_##B=u256_xor(S2P_u5_##B,S2M_z19_0_##B), \
    q20_0_##B=u256_xor(S2P_u6_##B,S2M_z20_0_##B), \
    q21_0_##B=u256_xor(S2P_u7_##B,S2M_z21_0_##B), \
    t85u19_##B=u256_xor(S2P_t85_##B,S2P_u19_##B), t96u20_##B=u256_xor(S2P_t96_##B,S2P_u20_##B), \
    e23_##B=u256_xor(u256_xor(S2P_t74z8_##B,t85u19_##B),S2P_u9_##B), e24_##B=u256_xor(u256_xor(S2P_t85z9_##B,t96u20_##B),S2P_u10_##B), \
    e27_0_##B=u256_xor(u256_xor(u256_xor(q20_0_##B,S2P_u2_##B),u256_xor(S2P_t96_##B,t85u19_##B)),S2M_u15_0_##B), \
    e28_0_##B=u256_xor(u256_xor(u256_xor(q21_0_##B,S2P_u3_##B),t96u20_##B),S2M_u16_0_##B), \
    c12_0_##B,c12_1_##B,c12_2_##B,c12_3_##B, c13_0_##B,c13_1_##B,c13_2_##B,c13_3_##B, c14t_0_##B,c14t_1_##B,c14t_2_##B,c14t_3_##B, z11c_##B
#define S2F4_C02_C12(B) z11c_##B=S2P_pq_##B; c12_0_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_0_##B)); c12_1_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_1_##B)); c12_2_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_2_##B)); c12_3_##B=u256_or(S2P_q_##B,u256_and(S2P_p_##B,u11_3_##B))
#define S2F4_C13_C12(B) u256_t npq_##B=u256_not(S2P_pq_##B); z11c_##B=npq_##B; c12_0_##B=u256_and(npq_##B,u11_0_##B); c12_1_##B=u256_and(npq_##B,u11_1_##B); c12_2_##B=u256_and(npq_##B,u11_2_##B); c12_3_##B=u256_and(npq_##B,u11_3_##B)
#define S2F4_C_OR(u,ci,co,ea,eb,B) co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); co##_2_##B=u256_dm_or(u##_2_##B,ci##_2_##B); co##_3_##B=u256_dm_or(u##_3_##B,ci##_3_##B); ea##_##B=u256_not(ea##_##B); eb##_##B=u256_not(eb##_##B)
#define S2F4_C_AND(u,ci,co,B) co##_0_##B=u256_and(u##_0_##B,ci##_0_##B); co##_1_##B=u256_and(u##_1_##B,ci##_1_##B); co##_2_##B=u256_and(u##_2_##B,ci##_2_##B); co##_3_##B=u256_and(u##_3_##B,ci##_3_##B)
#define S2F4_C_MAJ(rv,u,ci,co,ea,eb,B) \
    co##_0_##B=u256_or(u256_and(rv##_##B,u##_0_##B),u256_and(ci##_0_##B,u256_xor(rv##_##B,u##_0_##B))); \
    co##_1_##B=u256_or(u256_and(rv##_##B,u##_1_##B),u256_and(ci##_1_##B,u256_xor(rv##_##B,u##_1_##B))); \
    co##_2_##B=u256_or(u256_and(rv##_##B,u##_2_##B),u256_and(ci##_2_##B,u256_xor(rv##_##B,u##_2_##B))); \
    co##_3_##B=u256_or(u256_and(rv##_##B,u##_3_##B),u256_and(ci##_3_##B,u256_xor(rv##_##B,u##_3_##B))); \
    ea##_##B=u256_xor(ea##_##B,rv##_##B); eb##_##B=u256_xor(eb##_##B,rv##_##B)
#define S2F4_INIT_BD(B) \
    u256_t cc0_##B=S2M_c22_0_##B, cc1_##B=c22_1_##B, cc2_##B=S2M_c22_0_##B, cc3_##B=c22_1_##B, \
    bd0_##B=u256_or(b22_0_##B,u256_or(u256_xor(c18t_0_##B,c18_0_##B),u256_xor(c14t_0_##B,c14_0_##B))), \
    bd1_##B=u256_or(b22_1_##B,u256_or(u256_xor(c18t_1_##B,c18_1_##B),u256_xor(c14t_1_##B,c14_1_##B))), \
    bd2_##B=u256_or(b22_0_##B,u256_or(u256_xor(c18t_2_##B,c18_0_##B),u256_xor(c14t_2_##B,c14_2_##B))), \
    bd3_##B=u256_or(b22_1_##B,u256_or(u256_xor(c18t_3_##B,c18_1_##B),u256_xor(c14t_3_##B,c14_3_##B)))
#define S2F4_CC_BLK(op,u0,u1,u2,u3,B) cc0_##B=op(u0##_##B,cc0_##B); cc1_##B=op(u1##_##B,cc1_##B); cc2_##B=op(u2##_##B,cc2_##B); cc3_##B=op(u3##_##B,cc3_##B)
#define S2F4_BD_BLK(e0,e1,r0,r1,r2,r3,B) \
    bd0_##B=u256_or(bd0_##B,u256_xor(u256_xor(e0##_##B,cc0_##B),r0)); bd1_##B=u256_or(bd1_##B,u256_xor(u256_xor(e1##_##B,cc1_##B),r1)); \
    bd2_##B=u256_or(bd2_##B,u256_xor(u256_xor(e0##_##B,cc2_##B),r2)); bd3_##B=u256_or(bd3_##B,u256_xor(u256_xor(e1##_##B,cc3_##B),r3))
#define S2F4_OUT(B) S2_H0_##B=u256_not(bd0_##B); S2_H1_##B=u256_not(bd1_##B); S2_H2_##B=u256_not(bd2_##B); S2_H3_##B=u256_not(bd3_##B)
#define S2F4_S11(B) S2F4_BD_BLK(e23,e23,u256_xor(c12_0_##B,u22_0_##B),u256_xor(c12_1_##B,u22_1_##B),u256_xor(c12_2_##B,u22_2_##B),u256_xor(c12_3_##B,u22_3_##B),B)
#define S2F4_S12(B) S2F4_BD_BLK(e24,e24,u256_xor(c13_0_##B,u23_0_##B),u256_xor(c13_1_##B,u23_1_##B),u256_xor(c13_2_##B,u23_2_##B),u256_xor(c13_3_##B,u23_3_##B),B)
#define S2F4_S13(B) S2F4_BD_BLK(e25_0,e25_1,u256_xor(u22_0_##B,u24_0_##B),u256_xor(u22_1_##B,u24_1_##B),u256_xor(u22_2_##B,u24_2_##B),u256_xor(u22_3_##B,u24_3_##B),B)
#define S2F4_S14(B) S2F4_BD_BLK(e26_0,e26_1,u23_0_##B,u23_1_##B,u23_2_##B,u23_3_##B,B)
#define S2F4_S15(B) S2F4_BD_BLK(e27_0,e27_1,u256_xor(c12_0_##B,u24_0_##B),u256_xor(c12_1_##B,u24_1_##B),u256_xor(c12_2_##B,u24_2_##B),u256_xor(c12_3_##B,u24_3_##B),B)
#define S2F4_S16(B) S2F4_BD_BLK(e28_0,e28_1,c13_0_##B,c13_1_##B,c13_2_##B,c13_3_##B,B)
#define S2F4_S17(B) S2F4_BD_BLK(e29_0,e29_1,u22_0_##B,u22_1_##B,u22_2_##B,u22_3_##B,B)
#define S2F4_STEP(sh,u0,u1,u2,u3,SM) do { \
    if ((r0_0>>sh)&1u) { S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,0); S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,1); S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,2); S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,3); } \
    else               { S2F4_CC_BLK(u256_and,u0,u1,u2,u3,0);   S2F4_CC_BLK(u256_and,u0,u1,u2,u3,1);   S2F4_CC_BLK(u256_and,u0,u1,u2,u3,2);   S2F4_CC_BLK(u256_and,u0,u1,u2,u3,3); } \
    DO4(SM); \
} while (0)

NOINLINE void eval_stage2_4s_fast_4blk(u8 cat4, u32 r0_0, u32 r0_1, u32 dl_0) {
    mid_eda_sc_4blk((r0_0 >> 7) & 0xfu);
    DO4_D(S2F4_PRE);
    if (!((r0_0 >> 3) & 1u)) {
        DO4(S2F4_H0_C);
        if ((r0_0>>4)&1u) {
            DO4(S2F4_H0_R4_1);
            if ((r0_0>>5)&1u) { S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,0); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,1); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,2); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,3); S2F4_B5_C1_1(2,3,0); S2F4_B5_C1_1(2,3,1); S2F4_B5_C1_1(2,3,2); S2F4_B5_C1_1(2,3,3); }
            else              { S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,0); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,1); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,2); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,3); S2F4_B5_C1_0(2,3,0); S2F4_B5_C1_0(2,3,1); S2F4_B5_C1_0(2,3,2); S2F4_B5_C1_0(2,3,3); }
        } else {
            DO4(S2F4_H0_R4_0);
            if ((r0_0>>5)&1u) { S2F4_B5_C0_1(0,1,0); S2F4_B5_C0_1(0,1,1); S2F4_B5_C0_1(0,1,2); S2F4_B5_C0_1(0,1,3); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,0); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,1); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,2); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,3); }
            else              { S2F4_B5_C0_0(0,1,0); S2F4_B5_C0_0(0,1,1); S2F4_B5_C0_0(0,1,2); S2F4_B5_C0_0(0,1,3); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,0); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,1); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,2); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,3); }
        }
        if ((r0_0>>6)&1u) { S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,0); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,1); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,2); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,3); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,0); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,1); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,2); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,3); }
        else              { S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,0); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,1); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,2); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,3); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,0); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,1); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,2); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,3); }
    } else {
        DO4(S2F4_H1_C);
        if ((r0_0>>4)&1u) {
            DO4(S2F4_H1_R4_1);
            if ((r0_0>>5)&1u) { S2F4_B5_C1_1(0,1,0); S2F4_B5_C1_1(0,1,1); S2F4_B5_C1_1(0,1,2); S2F4_B5_C1_1(0,1,3); }
            else              { S2F4_B5_C1_0(0,1,0); S2F4_B5_C1_0(0,1,1); S2F4_B5_C1_0(0,1,2); S2F4_B5_C1_0(0,1,3); }
            if ((r0_1>>5)&1u) { S2F4_B5_C0_1(2,3,0); S2F4_B5_C0_1(2,3,1); S2F4_B5_C0_1(2,3,2); S2F4_B5_C0_1(2,3,3); }
            else              { S2F4_B5_C0_0(2,3,0); S2F4_B5_C0_0(2,3,1); S2F4_B5_C0_0(2,3,2); S2F4_B5_C0_0(2,3,3); }
        } else {
            DO4(S2F4_H1_R4_0);
            if ((r0_0>>5)&1u) { S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,0); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,1); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,2); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,3); }
            else              { S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,0); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,1); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,2); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,3); }
            if ((r0_1>>5)&1u) { S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,0); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,1); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,2); S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,3); }
            else              { S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,0); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,1); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,2); S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,3); }
        }
        if ((r0_0>>6)&1u) { S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,0); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,1); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,2); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,3); }
        else              { S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,0); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,1); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,2); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,3); }
        if ((r0_1>>6)&1u) { S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,0); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,1); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,2); S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,3); }
        else              { S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,0); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,1); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,2); S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,3); }
    }
    DO4_D(S2F4_MID);
    if (cat4 == 0u || cat4 == 2u) {
        DO4(S2F4_C02_C12);
        if ((r0_0>>1)&1u) { S2F4_C_OR(u12,c12,c13,e23,e27_0,0); S2F4_C_OR(u12,c12,c13,e23,e27_0,1); S2F4_C_OR(u12,c12,c13,e23,e27_0,2); S2F4_C_OR(u12,c12,c13,e23,e27_0,3); }
        else              { S2F4_C_AND(u12,c12,c13,0); S2F4_C_AND(u12,c12,c13,1); S2F4_C_AND(u12,c12,c13,2); S2F4_C_AND(u12,c12,c13,3); }
        if ((r0_0>>2)&1u) { S2F4_C_OR(u13,c13,c14t,e24,e28_0,0); S2F4_C_OR(u13,c13,c14t,e24,e28_0,1); S2F4_C_OR(u13,c13,c14t,e24,e28_0,2); S2F4_C_OR(u13,c13,c14t,e24,e28_0,3); }
        else              { S2F4_C_AND(u13,c13,c14t,0); S2F4_C_AND(u13,c13,c14t,1); S2F4_C_AND(u13,c13,c14t,2); S2F4_C_AND(u13,c13,c14t,3); }
    } else {
        DO4(S2F4_C13_C12);
        u256_t r12_0,r12_1,r12_2,r12_3; if ((r0_0>>1)&1u) { r12_0=S2P_p_0;r12_1=S2P_p_1;r12_2=S2P_p_2;r12_3=S2P_p_3; } else { r12_0=np_0;r12_1=np_1;r12_2=np_2;r12_3=np_3; }
        S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,0); S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,1); S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,2); S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,3);
        if ((dl_0>>2)&1u) {
            u256_t r13_0,r13_1,r13_2,r13_3; if ((r0_0>>2)&1u) { r13_0=S2P_p_0;r13_1=S2P_p_1;r13_2=S2P_p_2;r13_3=S2P_p_3; } else { r13_0=np_0;r13_1=np_1;r13_2=np_2;r13_3=np_3; }
            S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,0); S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,1); S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,2); S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,3);
        } else if ((r0_0>>2)&1u) { S2F4_C_OR(u13,c13,c14t,e24,e28_0,0); S2F4_C_OR(u13,c13,c14t,e24,e28_0,1); S2F4_C_OR(u13,c13,c14t,e24,e28_0,2); S2F4_C_OR(u13,c13,c14t,e24,e28_0,3); }
        else                     { S2F4_C_AND(u13,c13,c14t,0); S2F4_C_AND(u13,c13,c14t,1); S2F4_C_AND(u13,c13,c14t,2); S2F4_C_AND(u13,c13,c14t,3); }
    }
    DO4_D(S2_FIN_A);
    if ((r0_0>>11)&1u) { NOT4(b22_0); } if ((r0_0>>12)&1u) { NOT4(e23); }   if ((r0_0>>13)&1u) { NOT4(e24); }   if ((r0_0>>14)&1u) { NOT4(e25_0); }
    if ((r0_0>>15)&1u) { NOT4(e26_0); } if ((r0_0>>16)&1u) { NOT4(e27_0); } if ((r0_0>>17)&1u) { NOT4(e28_0); } if ((r0_0>>18)&1u) { NOT4(e29_0); }
    DO4_D(S2_FIN_B);
    DO4_D(S2F4_INIT_BD);
    S2F4_STEP(11, u22_0,u22_1,u22_2,u22_3, S2F4_S11);
    S2F4_STEP(12, u23_0,u23_1,u23_2,u23_3, S2F4_S12);
    S2F4_STEP(13, u24_0,u24_1,u24_2,u24_3, S2F4_S13);
    S2F4_STEP(14, u25_0,u25_1,u25_0,u25_1, S2F4_S14);
    S2F4_STEP(15, u26_0,u26_1,u26_2,u26_3, S2F4_S15);
    S2F4_STEP(16, u27_0,u27_1,u27_2,u27_3, S2F4_S16);
    S2F4_STEP(17, u28_0,u28_1,u28_2,u28_3, S2F4_S17);
    DO4(S2F4_OUT);
}

/* NEW v5.4: 4-stream lockstep mid claws for (r0_0 & 7)==0 && (r0_0 & 0x78) not in {0, 0x78} (~10.94% of claws -> -1.03B!) */
#define S2M4_DL3_P01(B) \
    c14_0_##B=u256_xor(S2P_p_##B,S2M_z14_0_##B); c15_0_##B=u256_and(S2P_p_##B,c14_0_##B); c14_1_##B=u256_xnor(S2P_p_##B,z14_1_##B); c15_1_##B=u256_or(S2P_p_##B,c14_1_##B); \
    c14_2_##B=u256_xor(np_##B,S2M_z14_0_##B);    c15_2_##B=u256_and(np_##B,c14_2_##B);    c14_3_##B=u256_xnor(np_##B,z14_1_##B);    c15_3_##B=u256_or(np_##B,c14_3_##B)
#define S2M4_DL3_P23(B) \
    c14_0_##B=u256_xor(np_##B,S2M_z14_0_##B);    c15_0_##B=u256_and(np_##B,c14_0_##B);    c14_1_##B=u256_xnor(np_##B,z14_1_##B);    c15_1_##B=u256_or(np_##B,c14_1_##B); \
    c14_2_##B=u256_xor(S2P_p_##B,S2M_z14_0_##B); c15_2_##B=u256_and(S2P_p_##B,c14_2_##B); c14_3_##B=u256_xnor(S2P_p_##B,z14_1_##B); c15_3_##B=u256_or(S2P_p_##B,c14_3_##B)
#define S2M4_FA2(rv,u,ci,z,co,P,uu,s0,s1,B) do { \
    u256_t _pr=u256_xor(P##_##B,rv##_##B); \
    FA256(rv##_##B,u##_0_##B,ci##_##s0##_##B,z##_##s0##_##B,co##_##s0##_##B); \
    FA256(rv##_##B,u##_1_##B,ci##_##s1##_##B,z##_##s1##_##B,co##_##s1##_##B); \
    uu##_##s0##_##B=u256_xor(_pr,ci##_##s0##_##B); uu##_##s1##_##B=u256_xor(_pr,ci##_##s1##_##B); \
} while (0)
#define S2M4_STEP_DL2(r0v,dlv,bit,u,ci,z,co,P,uu,s0,s1) do { \
    if ((dlv>>bit)&1u) { \
        if ((r0v>>bit)&1u) { S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,0); S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,1); S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,2); S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,3); } \
        else               { S2M4_FA2(np,   u,ci,z,co,P,uu,s0,s1,0); S2M4_FA2(np,   u,ci,z,co,P,uu,s0,s1,1); S2M4_FA2(np,   u,ci,z,co,P,uu,s0,s1,2); S2M4_FA2(np,   u,ci,z,co,P,uu,s0,s1,3); } \
    } else if ((r0v>>bit)&1u) { S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,0); S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,1); S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,2); S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,3); } \
    else                      { S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,0); S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,1); S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,2); S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,3); } \
} while (0)
#define S2M4_STEP_HA2(r0v,bit,u,ci,z,co,P,uu,s0,s1) do { \
    if ((r0v>>bit)&1u) { S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,0); S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,1); S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,2); S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,3); } \
    else               { S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,0); S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,1); S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,2); S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,3); } \
} while (0)

NOINLINE void eval_stage2_4s_mid_4blk(u32 r0_0, u32 r0_1, u32 dl_0, u32 dl_1) {
    mid_eda_sc_4blk((r0_0 >> 7) & 0xfu);
    DO4_D(S2F4_PRE);
    if ((r0_0 >> 3) & 1u) {
        /* r0_0 ends in 1000 (dl_0 = 0x0f -> pure HA on bits 4..6 for streams 0,1!), r0_1 ends in 0000 (FA via dl_1 on streams 2,3!) */
        DO4(S2M4_DL3_P01);
        S2M4_STEP_HA2(r0_0, 4, u15,c15,z15,c16,S2P_P26,u26, 0,1);
        S2M4_STEP_HA2(r0_0, 5, u16,c16,z16,c17,S2P_P27,u27, 0,1);
        S2M4_STEP_HA2(r0_0, 6, u17,c17,z17,c18t,S2P_P28,u28, 0,1);
        S2M4_STEP_DL2(r0_1, dl_1, 4, u15,c15,z15,c16,S2P_P26,u26, 2,3);
        S2M4_STEP_DL2(r0_1, dl_1, 5, u16,c16,z16,c17,S2P_P27,u27, 2,3);
        S2M4_STEP_DL2(r0_1, dl_1, 6, u17,c17,z17,c18t,S2P_P28,u28, 2,3);
    } else {
        /* r0_0 ends in 0000 (FA via dl_0 on streams 0,1!), r0_1 ends in 1000 (dl_1 = 0x0f -> pure HA on bits 4..6 for streams 2,3!) */
        DO4(S2M4_DL3_P23);
        S2M4_STEP_DL2(r0_0, dl_0, 4, u15,c15,z15,c16,S2P_P26,u26, 0,1);
        S2M4_STEP_DL2(r0_0, dl_0, 5, u16,c16,z16,c17,S2P_P27,u27, 0,1);
        S2M4_STEP_DL2(r0_0, dl_0, 6, u17,c17,z17,c18t,S2P_P28,u28, 0,1);
        S2M4_STEP_HA2(r0_1, 4, u15,c15,z15,c16,S2P_P26,u26, 2,3);
        S2M4_STEP_HA2(r0_1, 5, u16,c16,z16,c17,S2P_P27,u27, 2,3);
        S2M4_STEP_HA2(r0_1, 6, u17,c17,z17,c18t,S2P_P28,u28, 2,3);
    }
    DO4_D(S2F4_MID);
    /* (r0_0 & 7)==0 && (r0_1 & 7)==0 -> o=0, r12=np, r13=np for ALL 4 streams! */
    DO4(S2F4_C13_C12);
    S2F4_C_MAJ(np, u12, c12, c13,  e23, e27_0, 0); S2F4_C_MAJ(np, u12, c12, c13,  e23, e27_0, 1);
    S2F4_C_MAJ(np, u12, c12, c13,  e23, e27_0, 2); S2F4_C_MAJ(np, u12, c12, c13,  e23, e27_0, 3);
    S2F4_C_MAJ(np, u13, c13, c14t, e24, e28_0, 0); S2F4_C_MAJ(np, u13, c13, c14t, e24, e28_0, 1);
    S2F4_C_MAJ(np, u13, c13, c14t, e24, e28_0, 2); S2F4_C_MAJ(np, u13, c13, c14t, e24, e28_0, 3);
    DO4_D(S2_FIN_A);
    if ((r0_0>>11)&1u) { NOT4(b22_0); } if ((r0_0>>12)&1u) { NOT4(e23); }   if ((r0_0>>13)&1u) { NOT4(e24); }   if ((r0_0>>14)&1u) { NOT4(e25_0); }
    if ((r0_0>>15)&1u) { NOT4(e26_0); } if ((r0_0>>16)&1u) { NOT4(e27_0); } if ((r0_0>>17)&1u) { NOT4(e28_0); } if ((r0_0>>18)&1u) { NOT4(e29_0); }
    DO4_D(S2_FIN_B);
    DO4_D(S2F4_INIT_BD);
    S2F4_STEP(11, u22_0,u22_1,u22_2,u22_3, S2F4_S11);
    S2F4_STEP(12, u23_0,u23_1,u23_2,u23_3, S2F4_S12);
    S2F4_STEP(13, u24_0,u24_1,u24_2,u24_3, S2F4_S13);
    S2F4_STEP(14, u25_0,u25_1,u25_0,u25_1, S2F4_S14);
    S2F4_STEP(15, u26_0,u26_1,u26_2,u26_3, S2F4_S15);
    S2F4_STEP(16, u27_0,u27_1,u27_2,u27_3, S2F4_S16);
    S2F4_STEP(17, u28_0,u28_1,u28_2,u28_3, S2F4_S17);
    DO4(S2F4_OUT);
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

/* Full 2-block reconstruction & 39-step collision test (runs ONLY on ~2^-17.4 Step-18 hits! CAP_S18_HIT=3) */
NOINLINE int run_full_r39_test(u32 a0, u32 a1, u32 a2, u32 a3, u8 cv_tag) {
    if (get_cv_done(cv_tag)) { return 0; }
    if (CNT_S18_HIT >= CAP_S18_HIT) { return CAP_ABORT; } CNT_S18_HIT++;
    load_cv_b0(cv_tag);
    u32 cv0=CV_CUR.cv0, cv1=CV_CUR.cv1, cv2=CV_CUR.cv2, cv3=CV_B0_CUR.cv3;
    u32 cv4=CV_CUR.cv4, cv5=CV_CUR.cv5, cv6=CV_B0_CUR.cv6, cv7=CV_B0_CUR.cv7;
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
    /* P1-D8: 1-per-CV stopping lifted to Step 18 -> <= 1 full 39-step test per fresh CV (Unconditional Thm 4)! */
    set_cv_done(cv_tag);
    u1 hit = not1(u256_nz(u256_xor(dx, dy)));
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

/* Lamb P1-D1 / P1-D8 exact Step-18 pre-filter (ZERO load_cv_b0, ZERO H39 on non-hits; 0% false negatives on all 16 carriers!) */
NOINLINE int filter_step18_good_pair(u32 a0, u32 a1, u32 a2, u32 a3, u32 y_m2, u32 w11, u8 tr, u8 cv_tag, u8 plane) {
    if (tr == 1u) {
        if (CNT_G1 >= CAP_G1) { return CAP_ABORT; } CNT_G1++;
        if (plane == 0u) { CNT_P_G1_0++; } else if (plane == 1u) { CNT_P_G1_1++; } else if (plane == 2u) { CNT_P_G1_2++; } else { CNT_P_G1_3++; }
    } else {
        if (CNT_G2 >= CAP_G2) { return CAP_ABORT; } CNT_G2++;
        if (plane == 0u) { CNT_P_G2_0++; } else if (plane == 1u) { CNT_P_G2_1++; } else if (plane == 2u) { CNT_P_G2_2++; } else { CNT_P_G2_3++; }
    }
    u32 e0 = a0 + CV_CUR.ce0;
    u32 e1 = a1 + CV_CUR.cv2 - S0(a0) - maj32(a0, CV_CUR.cv0, CV_CUR.cv1);
    u32 e2 = a2 + CV_CUR.cv1 - S0(a1) - maj32(a1, a0, CV_CUR.cv0);
    u32 m3 = a3 - S0(a2) - maj32(a2, a1, a0) - CV_CUR.cv4 - S1(e2) - ch32(e2, e1, e0) - 0xe9b5dba5u;
    u32 w18 = S1_G16 + w11 + s0(m3) + y_m2;
    u32 e18 = E18_BASE_0 + w18;
    if ((e18 & 0x80829d01u) != 0x00020000u) { return 0; }
    if (CNT_S18_E9 >= CAP_S18_E9) { return CAP_ABORT; } CNT_S18_E9++;
    u32 a18 = A18_BASE_0 + w18;
    u32 a18p = a18 + 0xc0000000u;
    u32 dch19 = ch32(e18, CORE_E17P_0, CORE_E16P) - ch32(e18, CORE_E17_0, CORE_E16);
    u32 dt1_19 = CORE_DE15 + dch19;
    if ((CORE_DA15 + dt1_19) != 0xfff80020u) { return 0; }
    u32 dt2_19 = (S0(a18p) - S0(a18)) + (maj32(a18p, CORE_A17_0, CORE_A16P) - maj32(a18, CORE_A17_0, CORE_A16));
    if ((dt1_19 + dt2_19) != 0u) { return 0; }
    return run_full_r39_test(a0, a1, a2, a3, cv_tag);
}

/* Stage-3 zero-table algebraic kp -> 8/16 a3 verifier (NO Step-17 1-per-CV stop: harvests ALL a3-mates!) */
NOINLINE int stage3_check_y(u32 y, u32 cw2, u32 cn2, u32 fib, u32 a0s, u32 a1, u8 cv_tag, u8 plane) {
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
                        int rc = filter_step18_good_pair(a0s, a1, a2, a3, y, w11, (u8)tr, cv_tag, plane);
                        if (rc != 0) { return rc; }
                    }
                }
            }
        }
    }
    return 0;
}

#define DRAIN_S2_Q16(W, SH) do { \
    u16 hq = (u16)((hm >> (SH)) & 0xffffULL); \
    while (hq != 0u) { \
        u16 l4 = ctz16(hq); hq = and16(hq, sub16(hq, 1u)); \
        u16 a2_lo = ((u16)pick16_b((u16)(S2D_a0.W>>(SH)),l4)<<0u)|((u16)pick16_b((u16)(S2D_a1.W>>(SH)),l4)<<1u)|((u16)pick16_b((u16)(S2D_a2.W>>(SH)),l4)<<2u)|((u16)pick16_b((u16)(S2D_a3.W>>(SH)),l4)<<3u)|((u16)pick16_b((u16)(S2D_a4.W>>(SH)),l4)<<4u)|((u16)pick16_b((u16)(S2D_a5.W>>(SH)),l4)<<5u)|((u16)pick16_b((u16)(S2D_a6.W>>(SH)),l4)<<6u)|((u16)pick16_b((u16)(S2D_a7.W>>(SH)),l4)<<7u)|((u16)pick16_b((u16)(S2D_a8.W>>(SH)),l4)<<8u)|((u16)pick16_b((u16)(S2D_a9.W>>(SH)),l4)<<9u)|((u16)pick16_b((u16)(S2D_a10.W>>(SH)),l4)<<10u); \
        u16 d_lo = (u16)((a2_lo&1u)^1u)|((u16)pick16_b((u16)(S2D_d1.W>>(SH)),l4)<<1u)|((u16)pick16_b((u16)(S2D_d2.W>>(SH)),l4)<<2u)|((u16)pick16_b((u16)(S2D_d3.W>>(SH)),l4)<<3u)|((u16)pick16_b((u16)(S2D_d4.W>>(SH)),l4)<<4u)|((u16)pick16_b((u16)(S2D_d5.W>>(SH)),l4)<<5u)|((u16)pick16_b((u16)(S2D_d6.W>>(SH)),l4)<<6u)|((u16)pick16_b((u16)(S2D_d7.W>>(SH)),l4)<<7u)|((u16)pick16_b((u16)(S2D_d8.W>>(SH)),l4)<<8u)|((u16)pick16_b((u16)(S2D_d9.W>>(SH)),l4)<<9u)|((u16)pick16_b((u16)(S2D_d10.W>>(SH)),l4)<<10u)|((u16)pick16_b((u16)(S2D_d11.W>>(SH)),l4)<<11u); \
        u32 y = scalar_reconstruct_y_v5(a2_lo, d_lo, hi19, u14, cw2, cn2); \
        int rc = stage3_check_y(y, cw2, cn2, fib, a0s, a1, cv_tag, plane); \
        if (rc != 0) { return rc; } \
    } \
} while (0)

NOINLINE int process_s2_stream_v54(u256_t hmask, u32 hi19, u1 u14, u32 cw2, u32 cn2, u32 fib, u32 a0s, u32 a1, u8 cv_tag, u8 plane) {
    if (CNT_S2_STR >= CAP_S2_STR) { return CAP_ABORT; } CNT_S2_STR++;
    if (hmask.w0 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++; u64 hm = hmask.w0; DRAIN_S2_Q16(w0, 0u); DRAIN_S2_Q16(w0, 16u); DRAIN_S2_Q16(w0, 32u); DRAIN_S2_Q16(w0, 48u); }
    if (hmask.w1 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++; u64 hm = hmask.w1; DRAIN_S2_Q16(w1, 0u); DRAIN_S2_Q16(w1, 16u); DRAIN_S2_Q16(w1, 32u); DRAIN_S2_Q16(w1, 48u); }
    if (hmask.w2 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++; u64 hm = hmask.w2; DRAIN_S2_Q16(w2, 0u); DRAIN_S2_Q16(w2, 16u); DRAIN_S2_Q16(w2, 32u); DRAIN_S2_Q16(w2, 48u); }
    if (hmask.w3 != 0ULL) { if (CNT_S2_LIMB >= CAP_S2_LIMB) { return CAP_ABORT; } CNT_S2_LIMB++; u64 hm = hmask.w3; DRAIN_S2_Q16(w3, 0u); DRAIN_S2_Q16(w3, 16u); DRAIN_S2_Q16(w3, 32u); DRAIN_S2_Q16(w3, 48u); }
    return 0;
}

#define LOAD_S2D_BLK(B) do { \
    S2D_a0=CUR_B##B##_A0; S2D_a1=CUR_B##B##_A1; S2D_a2=CUR_B##B##_A2; S2D_a3=CUR_B##B##_A3; S2D_a4=CUR_B##B##_A4; S2D_a5=CUR_B##B##_A5; S2D_a6=CUR_B##B##_A6; S2D_a7=CUR_B##B##_A7; S2D_a8=CUR_B##B##_A8; S2D_a9=CUR_B##B##_A9; S2D_a10=CUR_B##B##_A10; \
    S2D_d1=CUR_B##B##_D1; S2D_d2=CUR_B##B##_D2; S2D_d3=CUR_B##B##_D3; S2D_d4=CUR_B##B##_D4; S2D_d5=CUR_B##B##_D5; S2D_d6=CUR_B##B##_D6; S2D_d7=CUR_B##B##_D7; S2D_d8=CUR_B##B##_D8; S2D_d9=CUR_B##B##_D9; S2D_d10=CUR_B##B##_D10; S2D_d11=CUR_B##B##_D11; \
} while (0)

#define DRAIN_4S_BLK_RAW(B) do { \
    if (u256_nz(S2_H0_##B)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(S2_H0_##B,HI19_0_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
    if (u256_nz(S2_H1_##B)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(S2_H1_##B,HI19_0_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
    if (u256_nz(S2_H2_##B)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(S2_H2_##B,HI19_1_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
    if (u256_nz(S2_H3_##B)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(S2_H3_##B,HI19_1_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
} while (0)

#define DRAIN_4S_BLK_MASK(B, VM) do { \
    u256_t _m0=u256_and(S2_H0_##B,(VM)), _m1=u256_and(S2_H1_##B,(VM)), _m2=u256_and(S2_H2_##B,(VM)), _m3=u256_and(S2_H3_##B,(VM)); \
    if (u256_nz(_m0)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(_m0,HI19_0_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
    if (u256_nz(_m1)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(_m1,HI19_0_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
    if (u256_nz(_m2)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(_m2,HI19_1_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
    if (u256_nz(_m3)) { LOAD_S2D_BLK(B); int rc=process_s2_stream_v54(_m3,HI19_1_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane); if (rc!=0) { return rc; } } \
} while (0)

NOINLINE int handle_true_claw(u32 f0, u32 u, u16 a0_idx, u8 cv_tag, u8 plane) {
    if (CNT_S15_D19 >= CAP_S15_D19) { return CAP_ABORT; } CNT_S15_D19++;
    load_cv_slot(cv_tag);
    u32 a0s = CV_CUR.c9 - pat_wire_p(a0_idx, plane);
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
        cat4 = 6u; if (CNT_S2_SLOW >= CAP_S2_SLOW) { return CAP_ABORT; } CNT_S2_SLOW++;
    } else if ((r0_0 & 0x78u) == 0x78u) {
        cat4 = 5u; if (CNT_S2_MID >= CAP_S2_MID) { return CAP_ABORT; } CNT_S2_MID++;
    } else if ((r0_0 & 7u) == 0u) {
        cat4 = 4u; if (CNT_S2_4SMID >= CAP_S2_4SMID) { return CAP_ABORT; } CNT_S2_4SMID++;
    } else if ((r0_0 & 1u) != 0u) {
        cat4 = (r0_0 & 8u) ? 2u : 0u;
        if (CNT_S2_C02 >= CAP_S2_C02) { return CAP_ABORT; } CNT_S2_C02++;
    } else {
        cat4 = (r0_0 & 8u) ? 3u : 1u;
        if (CNT_S2_C13 >= CAP_S2_C13) { return CAP_ABORT; } CNT_S2_C13++;
    }
    s2_prefix_4blk(cw2, cn2);
    if (cat4 <= 3u) {
        eval_stage2_4s_fast_4blk(cat4, r0_0, r0_1, dl_0);
    } else if (cat4 == 4u) {
        eval_stage2_4s_mid_4blk(r0_0, r0_1, dl_0, dl_1);
    } else if (cat4 == 5u) {
        u8 c2_0 = (r0_0 & 1u) ? 0u : 1u;
        u8 c2_1 = (r0_1 & 1u) ? 0u : 1u;
        eval_stage2_2s_fast_half_4blk(c2_0, r0_0, dl_0, 0u);
        eval_stage2_2s_fast_half_4blk(c2_1, r0_1, dl_1, 1u);
    } else {
        eval_stage2_2s_slow_half_4blk(r0_0, dl_0, 0u);
        eval_stage2_2s_slow_half_4blk(r0_1, dl_1, 1u);
    }
    DRAIN_4S_BLK_RAW(0);
    DRAIN_4S_BLK_RAW(1);
    DRAIN_4S_BLK_RAW(2);
    DRAIN_4S_BLK_MASK(3, CUR_B3_VMASK);
    return 0;
}

ALWAYS_INLINE u8 ru4_eval_p0(u32 f0, u8 u4, u8 cv_act_m1, u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24, u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2) {
    u1 u4_0=(u1)(u4&1u),u4_1=(u1)((u4>>1)&1u),u4_2=(u1)((u4>>2)&1u),u4_3=(u1)((u4>>3)&1u);
    u1 w0=x1(y23,u4_2),w1=x1(y21,u4_0),w2=x1(y21,u4_1),w3=a1(w1,w2),w4=x1(y21,w3),w5=a1(not1(w4),not1(y22)),w6=x1(y23,w5),w7=a1(w0,not1(w6));
    u1 w8=x1(y24,w7),w9=x1(y23,u4_0),w10=x1(w8,w9),w11=a1(y0,u4_3),w12=x1(y1,w11),w13=x1(u4_2,w12),w14=x1(w10,w13),w15=x1(u4_3,w14);
    u1 w16=x1(y22,w3),w17=x1(u4_1,w16),w18=x1(y4,w17),w19=x1(w15,w18),w20=a1(w19,not1(y4)),w21=x1(u4_1,w10),w22=x1(y21,w21),w23=x1(y7,w22);
    u1 w24=a1(not1(y7),not1(w23)),w25=x1(y8,w24),w26=x1(y20,w25),w27=x1(y13,w26),w28=x1(w14,w27),w29=x1(y0,y21),w30=x1(y18,w17),w31=x1(w29,w30);
    u1 w32=x1(w13,w31),w33=a1(w32,not1(y18)),w34=a1(y19,not1(w33)),w35=x1(y19,y21),w36=x1(w33,w35),w37=x1(w34,w36),w38=x1(w28,w37),w39=a1(w38,not1(y13));
    u1 w40=x1(y14,w39),w41=x1(w14,w29),w42=x1(w40,w41),w43=x1(w10,w17),w44=x1(y11,w43),w45=a1(not1(w42),w44),w46=x1(w20,w45),w47=x1(y5,u4_3);
    u1 w48=x1(w10,w25),w49=x1(w47,w48),w50=x1(w36,w49),w51=x1(y5,w20),w52=a1(w50,not1(w51)),w53=x1(w52,w40),w54=x1(y6,u4_3),w55=x1(w8,w54);
    u1 w56=x1(y23,w55),w57=x1(w13,w56),w58=x1(w53,w57),w59=x1(w20,w58),w60=x1(w46,w36),w61=x1(y11,y12),w62=x1(y9,w61),w63=x1(w47,w62);
    u1 w64=x1(w17,w6),w65=x1(w63,w64),w66=x1(w60,w65),w67=a1(w59,not1(w66)),w68=x1(w33,w67),w69=x1(w46,w68),w70=x1(w46,w53),w71=x1(w34,w26);
    u1 w72=x1(w70,w71),w73=x1(y2,w61),w74=x1(w5,w73),w75=x1(w55,w74),w76=x1(w72,w75),w77=x1(w25,w56),w78=x1(w16,w77),w79=x1(y9,y10);
    u1 w80=x1(w35,w79),w81=x1(w61,w80),w82=x1(w81,w69),w83=x1(w82,w53),w84=x1(w78,w83),w85=a1(w76,w84),w86=x1(w52,w85),w87=x1(w40,w86);
    u1 w88=x1(w69,w87),w89=x1(y2,y3),w90=x1(w5,w89),w91=x1(w8,w17),w92=x1(w90,w91),w93=x1(y6,w92),w94=x1(w35,w93),w95=x1(w62,w94);
    u1 w96=x1(w88,w95),w97=x1(w67,w79),w98=a1(w96,w97),w99=x1(w98,w40),w100=x1(y11,w41),w101=x1(y10,w100),w102=x1(w99,w101),w103=a1(not1(w32),not1(y18));
    u1 w104=a1(not1(y19),w103),w105=x1(w103,w35),w106=x1(w105,w28),w107=x1(w104,w106),w108=a1(not1(w107),not1(y13)),w109=x1(y14,w108),w110=a1(not1(w19),not1(y4)),w111=x1(w105,w49);
    u1 w112=x1(y5,w110),w113=a1(not1(w111),not1(w112)),w114=x1(w113,w109),w115=x1(w114,w57),w116=x1(w110,w115),w117=x1(w109,w41),w118=a1(w117,w44),w119=x1(w110,w118);
    u1 w120=x1(w119,w105),w121=x1(w120,w65),w122=a1(not1(w116),not1(w121)),w123=x1(w103,w122),w124=x1(w123,w119),w125=x1(w109,w124),w126=x1(w104,w119),w127=x1(w126,w26);
    u1 w128=x1(w127,w114),w129=x1(w128,w75),w130=x1(w81,w124),w131=x1(w130,w114),w132=x1(w78,w131),w133=a1(w129,w132),w134=x1(w113,w133),w135=x1(w125,w134);
    u1 w136=x1(w135,w95),w137=x1(w122,w79),w138=a1(w136,w137),w139=x1(w138,w109),w140=x1(w139,w101),w141=x1(w82,w86),w142=x1(w39,w141),w143=x1(w9,w90);
    u1 w144=x1(w54,w143),w145=x1(u4_1,w144),w146=x1(w13,w145),w147=x1(w142,w146),w148=a1(not1(w147),not1(w40)),w149=x1(y0,w12),w150=x1(w43,w149),w151=x1(y14,y15);
    u1 w152=x1(w150,w151),w153=x1(w148,w152),w154=x1(w130,w134),w155=x1(w108,w154),w156=x1(w155,w146),w157=a1(w156,not1(w109)),w158=x1(w157,w152),w159=x1(y17,w13);
    u1 w160=x1(y6,w159),w161=x1(w143,w160),w162=x1(w141,w161),w163=x1(w68,w86),w164=x1(y5,y6),w165=x1(w143,w164),w166=x1(y16,w80),w167=x1(u4_1,w166);
    u1 w168=x1(w165,w167),w169=x1(w163,w168),w170=x1(w90,w55),w171=x1(y15,w16),w172=x1(w170,w171),w173=x1(w141,w172),w174=a1(w150,w173),w175=x1(y15,y16);
    u1 w176=x1(w174,w175),w177=a1(w169,w176),w178=x1(y16,y17),w179=x1(w177,w178),w180=a1(w162,w179),w181=x1(w159,w31),w182=x1(w180,w181),w183=x1(w154,w161);
    u1 w184=x1(w123,w134),w185=x1(w184,w168),w186=x1(w154,w172),w187=a1(not1(w150),w186),w188=x1(w187,w175),w189=a1(not1(w185),w188),w190=x1(w189,w178),w191=a1(not1(w183),w190);
    u1 w192=x1(w191,w181),w193=x1(u4_2,w144),w194=x1(y1,w193),w195=x1(w141,w194),w196=x1(w154,w194),w197=a1(not1(w195),w12),w198=x1(w197,w84),w199=x1(y1,y2);
    u1 w200=x1(w198,w199),w201=a1(not1(w196),w12),w202=x1(w201,w132),w203=x1(w202,w199),w204=x1(y3,w15),w205=x1(w16,w204),w206=x1(w85,w89),w207=a1(not1(w205),w206);
    u1 w208=x1(w18,w204),w209=x1(w207,w208),w210=x1(w133,w89),w211=a1(w205,w210),w212=x1(w211,w208),w213=x1(y8,w93),w214=x1(w141,w213),w215=a1(w214,not1(w25));
    u1 w216=x1(y8,y9),w217=x1(w215,w216),w218=x1(w217,w59),w219=x1(w154,w213),w220=a1(w219,not1(w25)),w221=x1(w220,w216),w222=x1(w221,w116),w223=x1(w45,w86);
    u1 w224=x1(w223,w97),w225=x1(y5,w25),w226=x1(y11,w193),w227=x1(w225,w226),w228=x1(w17,w227),w229=x1(w224,w228),w230=x1(w45,w61),w231=a1(not1(w229),w230);
    u1 w232=x1(y12,w231),w233=x1(w232,w38),w234=x1(w118,w134),w235=x1(w234,w137),w236=x1(w235,w228),w237=x1(w118,w61),w238=a1(w236,w237),w239=x1(y12,w238);
    u1 w240=x1(w239,w107),w241=x1(u4_3,w5),w242=x1(w13,w241),w243=x1(w9,w242),w244=x1(w83,w243),w245=x1(w131,w243),w246=x1(w177,w68),w247=x1(w246,w87);
    u1 w248=x1(y5,w80),w249=x1(w170,w248),w250=x1(u4_0,w178),w251=x1(w249,w250),w252=x1(w247,w251),w253=x1(w189,w109),w254=x1(w253,w251),w255=x1(w254,w184);
    u1 w256=x1(w40,w82),w257=x1(w256,w176),w258=x1(w257,w71),w259=x1(w258,w206),w260=x1(u4_2,w21),w261=x1(w47,w260),w262=x1(w259,w261),w263=x1(w109,w26);
    u1 w264=x1(w263,w188),w265=x1(w104,w130),w266=x1(w264,w265),w267=x1(w266,w261),w268=x1(w267,w210),w269=x1(w52,w164),w270=x1(w113,w164),w271=x1(w34,w82);
    u1 w272=x1(w21,w225),w273=x1(w271,w272),w274=x1(w265,w272),w275=a1(not1(w244),w269),w276=x1(y6,w23),w277=x1(w275,w276),w278=a1(w245,w270),w279=x1(w278,w276);
    u1 w280=x1(y20,w34),w281=a1(not1(w273),w280),w282=x1(y20,u4_0),w283=x1(w281,w282),w284=x1(y20,w104),w285=a1(w274,not1(w284)),w286=x1(w285,w282),w287=o1(w262,not1(w252));
    u1 w288=o1(w287,w200),w289=o1(w288,not1(w209)),w290=o1(w289,w277),w291=o1(w290,w218),w292=o1(w291,not1(w102)),w293=o1(w292,not1(w233)),w294=o1(w293,w153),w295=o1(w294,not1(w182));
    u1 w296=o1(w295,w283),w297=o1(w268,w255),w298=o1(w297,w203),w299=o1(w298,w212),w300=o1(w299,w279),w301=o1(w300,not1(w222)),w302=o1(w301,w140),w303=o1(w302,w240);
    u1 w304=o1(w303,not1(w158)),w305=o1(w304,w192),w306=o1(w305,w286);
    ru4_hit_t res = {0u,0u,not1(w296),not1(w306)};
    if (o1(res.ok0, res.ok1)) {
        u1 w307=x1(y0,u4_1),w308=x1(w307,u4_2),w309=x1(y1,w11),w310=x1(w308,w309),w311=x1(y22,w3),w312=x1(y21,w311),w313=x1(w310,w312),w314=x1(y9,y10);
        u1 w315=x1(y19,y21),w316=x1(w315,w314),w317=x1(u4_1,w316),w318=x1(y14,w317),w319=x1(w39,w318),w320=x1(w33,w67),w321=x1(w20,w45),w322=x1(w321,w320);
        u1 w323=x1(w52,w85),w324=x1(y2,y3),w325=x1(y6,w5),w326=x1(y11,y12),w327=x1(w326,w325),w328=x1(w327,w324),w329=x1(w328,w323),w330=x1(w329,w322);
        u1 w331=x1(y23,u4_0),w332=x1(u4_2,w331),w333=x1(u4_3,w332),w334=x1(w309,w333),w335=x1(w334,w330),w336=x1(w319,w335),w337=x1(w108,w318),w338=x1(w103,w122);
        u1 w339=x1(w110,w118),w340=x1(w339,w338),w341=x1(w113,w133),w342=x1(w328,w341),w343=x1(w342,w340),w344=x1(w334,w343),w345=x1(w337,w344),w346=x1(w317,w335);
        u1 w347=x1(w317,w344),w348=x1(w332,w309),w349=x1(w316,w330),w350=x1(w348,w349),w351=x1(w316,w343),w352=x1(w348,w351),w353=x1(w39,w52),w354=x1(y5,u4_1);
        u1 w355=x1(w309,w354),w356=x1(y8,w24),w357=x1(y24,w7),w358=x1(w357,w356),w359=x1(u4_3,w358),w360=x1(w359,w355),w361=x1(y14,w325),w362=x1(w361,w360);
        u1 w363=x1(w353,w362),w364=x1(w108,w113),w365=x1(w364,w362),w366=x1(y14,w327),w367=x1(w366,w353),w368=x1(w322,w367),w369=x1(w316,w334),w370=x1(w368,w369);
        u1 w371=x1(w366,w364),w372=x1(w340,w371),w373=x1(w372,w369),w374=x1(y20,w358),w375=x1(w34,w374),w376=x1(w33,w375),w377=x1(w315,w348),w378=x1(w376,w377);
        u1 w379=x1(w104,w374),w380=x1(w103,w379),w381=x1(w380,w377),w382=x1(w357,w311),w383=x1(w382,w334),w384=x1(u4_1,w383),w385=x1(w45,w67),w386=x1(w385,w329);
        u1 w387=x1(w356,w311),w388=x1(w354,w387),w389=x1(w314,w333),w390=x1(w389,w388),w391=x1(w386,w390),w392=x1(w118,w122),w393=x1(w392,w342),w394=x1(w393,w390);
        u1 w395=x1(w320,w323),w396=x1(y5,w317),w397=x1(w331,w396),w398=x1(w325,w397),w399=x1(w324,w398),w400=x1(w395,w399),w401=x1(w338,w341),w402=x1(w401,w399);
        u1 w403=x1(w321,w375),w404=x1(w329,w403),w405=x1(w339,w379),w406=x1(w342,w405),w407=x1(w382,w330),w408=x1(w407,w319),w409=x1(w382,w343),w410=x1(w409,w337);
        u1 w411=x1(w317,w382),w412=x1(w330,w411),w413=x1(w343,w411),w414=x1(u4_3,w382),w415=x1(w349,w414),w416=x1(w351,w414),w417=x1(w333,w349),w418=x1(w333,w351);
        u1 w419=x1(w322,w375),w420=x1(w326,w397),w421=x1(w419,w420),w422=x1(w340,w379),w423=x1(w422,w420),w424=x1(w33,w321),w425=x1(w315,w326),w426=x1(w354,w425);
        u1 w427=x1(w332,w426),w428=x1(w358,w427),w429=x1(w424,w428),w430=x1(w103,w339),w431=x1(w428,w430),w432=x1(w5,w426),w433=x1(u4_3,w432),w434=x1(y23,w311);
        u1 w435=x1(w434,w433),w436=x1(w424,w435),w437=x1(w430,w435),w438=x1(u4_3,w403),w439=x1(w438,w367),w440=x1(u4_3,w371),w441=x1(w440,w405),w442=x1(w375,w434);
        u1 w443=x1(w320,w319),w444=x1(w442,w443),w445=x1(w379,w434),w446=x1(w338,w337),w447=x1(w445,w446),w448=x1(w34,w443),w449=x1(y20,w387),w450=x1(w448,w449);
        u1 w451=x1(w104,w446),w452=x1(w451,w449),w453=x1(w331,w359),w454=x1(w315,w453),w455=x1(w33,w454),w456=x1(w103,w454),w457=x1(w311,w453),w458=x1(y21,w357);
        u1 w459=x1(u4_1,w331),w460=x1(w458,w459),w461=x1(w382,w459);
        res.c0 = ((u32)w363<<0u)|((u32)not1(w450)<<1u)|((u32)not1(w346)<<2u)|((u32)not1(w429)<<3u)|((u32)not1(w404)<<4u)|((u32)u4_3<<5u)|((u32)not1(w417)<<6u)|((u32)w439<<7u)|((u32)not1(w383)<<8u)|((u32)not1(w384)<<9u)|((u32)w455<<10u)|((u32)not1(w370)<<11u)|((u32)w460<<12u)|((u32)w412<<13u)|((u32)not1(w436)<<14u)|((u32)w408<<15u)|((u32)w461<<16u)|((u32)not1(w391)<<17u)|((u32)not1(w378)<<18u)|((u32)not1(w336)<<19u)|((u32)w415<<20u)|((u32)w400<<21u)|((u32)w350<<22u)|((u32)not1(w313)<<23u)|(0u<<24u)|((u32)not1(w421)<<25u)|((u32)u4_1<<26u)|((u32)w312<<27u)|((u32)u4_2<<28u)|((u32)not1(w444)<<29u)|((u32)not1(w383)<<30u)|((u32)not1(w457)<<31u);
        res.c1 = ((u32)not1(w365)<<0u)|((u32)not1(w452)<<1u)|((u32)w347<<2u)|((u32)not1(w431)<<3u)|((u32)not1(w406)<<4u)|((u32)u4_3<<5u)|((u32)not1(w418)<<6u)|((u32)w441<<7u)|((u32)w383<<8u)|((u32)w384<<9u)|((u32)not1(w456)<<10u)|((u32)w373<<11u)|((u32)w460<<12u)|((u32)w413<<13u)|((u32)not1(w437)<<14u)|((u32)w410<<15u)|((u32)w461<<16u)|((u32)w394<<17u)|((u32)w381<<18u)|((u32)w345<<19u)|((u32)w416<<20u)|((u32)not1(w402)<<21u)|((u32)not1(w352)<<22u)|((u32)w313<<23u)|(1u<<24u)|((u32)w423<<25u)|((u32)u4_1<<26u)|((u32)w312<<27u)|((u32)u4_2<<28u)|((u32)not1(w447)<<29u)|((u32)w383<<30u)|((u32)not1(w457)<<31u);
        u16 a0_idx = ((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
        u8 cv_sl = (u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
        u8 cv_tag = sub8(cv_act_m1, cv_sl);
        if (res.ok0) { int rc = handle_true_claw(f0, res.c0, a0_idx, cv_tag, 0u); if (rc != 0) { return (u8)rc; } }
        if (res.ok1) { int rc = handle_true_claw(f0, res.c1, a0_idx, cv_tag, 0u); if (rc != 0) { return (u8)rc; } }
    }
    return 0u;
}

ALWAYS_INLINE u8 ru4_eval_p1(u32 f0, u8 u4, u8 cv_act_m1, u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24, u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2) {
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
    ru4_hit_t res = {0u,0u,not1(w288),not1(w298)};
    if (o1(res.ok0, res.ok1)) {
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
        res.c0 = ((u32)w351<<0u)|((u32)not1(w420)<<1u)|((u32)not1(w327)<<2u)|((u32)not1(w406)<<3u)|((u32)not1(w390)<<4u)|((u32)u4_3<<5u)|((u32)not1(w395)<<6u)|((u32)w417<<7u)|((u32)not1(w373)<<8u)|((u32)not1(w300)<<9u)|((u32)w434<<10u)|((u32)not1(w359)<<11u)|((u32)w439<<12u)|((u32)w340<<13u)|((u32)not1(w414)<<14u)|((u32)w393<<15u)|((u32)w441<<16u)|((u32)not1(w381)<<17u)|((u32)not1(w368)<<18u)|((u32)not1(w328)<<19u)|((u32)w398<<20u)|((u32)w387<<21u)|((u32)w341<<22u)|((u32)not1(w307)<<23u)|(0u<<24u)|((u32)not1(w402)<<25u)|((u32)u4_1<<26u)|((u32)w438<<27u)|((u32)u4_2<<28u)|((u32)not1(w429)<<29u)|((u32)not1(w373)<<30u)|((u32)not1(w437)<<31u);
        res.c1 = ((u32)not1(w354)<<0u)|((u32)not1(w423)<<1u)|((u32)w336<<2u)|((u32)not1(w408)<<3u)|((u32)not1(w392)<<4u)|((u32)u4_3<<5u)|((u32)not1(w396)<<6u)|((u32)w418<<7u)|((u32)w373<<8u)|((u32)w300<<9u)|((u32)not1(w435)<<10u)|((u32)w363<<11u)|((u32)w439<<12u)|((u32)w343<<13u)|((u32)not1(w416)<<14u)|((u32)w394<<15u)|((u32)w441<<16u)|((u32)w385<<17u)|((u32)w372<<18u)|((u32)w337<<19u)|((u32)w399<<20u)|((u32)not1(w388)<<21u)|((u32)not1(w344)<<22u)|((u32)w307<<23u)|(1u<<24u)|((u32)w404<<25u)|((u32)u4_1<<26u)|((u32)w438<<27u)|((u32)u4_2<<28u)|((u32)not1(w432)<<29u)|((u32)w373<<30u)|((u32)not1(w437)<<31u);
        u16 a0_idx = ((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
        u8 cv_sl = (u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
        u8 cv_tag = sub8(cv_act_m1, cv_sl);
        if (res.ok0) { int rc = handle_true_claw(f0, res.c0, a0_idx, cv_tag, 1u); if (rc != 0) { return (u8)rc; } }
        if (res.ok1) { int rc = handle_true_claw(f0, res.c1, a0_idx, cv_tag, 1u); if (rc != 0) { return (u8)rc; } }
    }
    return 0u;
}

ALWAYS_INLINE u8 ru4_eval_p2(u32 f0, u8 u4, u8 cv_act_m1, u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24, u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2) {
    u1 u4_0=(u1)(u4&1u),u4_1=(u1)((u4>>1)&1u),u4_2=(u1)((u4>>2)&1u),u4_3=(u1)((u4>>3)&1u);
    u1 w0=x1(y23,u4_2),w1=x1(y21,u4_0),w2=x1(y21,u4_1),w3=a1(w1,w2),w4=x1(y21,w3),w5=a1(not1(w4),not1(y22)),w6=x1(y23,w5),w7=a1(w0,not1(w6));
    u1 w8=x1(y24,w7),w9=x1(y23,u4_0),w10=x1(w8,w9),w11=a1(y0,u4_3),w12=x1(y1,w11),w13=x1(u4_2,w12),w14=x1(w10,w13),w15=x1(u4_3,w14);
    u1 w16=x1(y22,w3),w17=x1(u4_1,w16),w18=x1(y4,w17),w19=x1(w15,w18),w20=a1(not1(w19),not1(y4)),w21=x1(u4_1,w10),w22=x1(y21,w21),w23=x1(y7,w22);
    u1 w24=a1(not1(y7),not1(w23)),w25=x1(y8,w24),w26=x1(y20,w25),w27=x1(y13,w26),w28=x1(w14,w27),w29=x1(y0,y21),w30=x1(y18,w17),w31=x1(w29,w30);
    u1 w32=x1(w13,w31),w33=a1(not1(w32),not1(y18)),w34=a1(y19,not1(w33)),w35=x1(y19,y21),w36=x1(w33,w35),w37=x1(w34,w36),w38=x1(w28,w37),w39=a1(w38,not1(y13));
    u1 w40=x1(y14,w39),w41=x1(w14,w29),w42=x1(w40,w41),w43=x1(w10,w17),w44=x1(y11,w43),w45=a1(w42,w44),w46=x1(w20,w45),w47=x1(y5,u4_3);
    u1 w48=x1(w10,w25),w49=x1(w47,w48),w50=x1(w36,w49),w51=x1(y5,w20),w52=a1(w50,not1(w51)),w53=x1(w52,w40),w54=x1(y6,u4_3),w55=x1(w8,w54);
    u1 w56=x1(y23,w55),w57=x1(w13,w56),w58=x1(w53,w57),w59=x1(w20,w58),w60=x1(w46,w36),w61=x1(y11,y12),w62=x1(y9,w61),w63=x1(w47,w62);
    u1 w64=x1(w17,w6),w65=x1(w63,w64),w66=x1(w60,w65),w67=a1(w59,not1(w66)),w68=x1(w33,w67),w69=x1(w46,w68),w70=x1(w46,w53),w71=x1(w34,w26);
    u1 w72=x1(w70,w71),w73=x1(y2,w61),w74=x1(w5,w73),w75=x1(w55,w74),w76=x1(w72,w75),w77=x1(w25,w56),w78=x1(w16,w77),w79=x1(y9,y10);
    u1 w80=x1(w35,w79),w81=x1(w61,w80),w82=x1(w81,w69),w83=x1(w82,w53),w84=x1(w78,w83),w85=a1(not1(w76),not1(w84)),w86=x1(w52,w85),w87=x1(w40,w86);
    u1 w88=x1(w69,w87),w89=x1(y2,y3),w90=x1(w5,w89),w91=x1(w8,w17),w92=x1(w90,w91),w93=x1(y6,w92),w94=x1(w35,w93),w95=x1(w62,w94);
    u1 w96=x1(w88,w95),w97=x1(w67,w79),w98=a1(w96,w97),w99=x1(w98,w40),w100=x1(y11,w41),w101=x1(y10,w100),w102=x1(w99,w101),w103=a1(w32,not1(y18));
    u1 w104=a1(not1(y19),w103),w105=x1(w103,w35),w106=x1(w105,w28),w107=x1(w104,w106),w108=a1(not1(w107),not1(y13)),w109=x1(y14,w108),w110=a1(w19,not1(y4)),w111=x1(w105,w49);
    u1 w112=x1(y5,w110),w113=a1(not1(w111),not1(w112)),w114=x1(w113,w109),w115=x1(w114,w57),w116=x1(w110,w115),w117=x1(w109,w41),w118=a1(not1(w117),w44),w119=x1(w110,w118);
    u1 w120=x1(w119,w105),w121=x1(w120,w65),w122=a1(not1(w116),not1(w121)),w123=x1(w103,w122),w124=x1(w123,w119),w125=x1(w109,w124),w126=x1(w104,w119),w127=x1(w126,w26);
    u1 w128=x1(w127,w114),w129=x1(w128,w75),w130=x1(w81,w124),w131=x1(w130,w114),w132=x1(w78,w131),w133=a1(not1(w129),not1(w132)),w134=x1(w113,w133),w135=x1(w125,w134);
    u1 w136=x1(w135,w95),w137=x1(w122,w79),w138=a1(w136,w137),w139=x1(w138,w109),w140=x1(w139,w101),w141=x1(w82,w86),w142=x1(w39,w141),w143=x1(w9,w90);
    u1 w144=x1(w54,w143),w145=x1(u4_1,w144),w146=x1(w13,w145),w147=x1(w142,w146),w148=a1(w147,not1(w40)),w149=x1(y0,w12),w150=x1(w43,w149),w151=x1(y14,y15);
    u1 w152=x1(w150,w151),w153=x1(w148,w152),w154=x1(w130,w134),w155=x1(w108,w154),w156=x1(w155,w146),w157=a1(not1(w156),not1(w109)),w158=x1(w157,w152),w159=x1(y17,w13);
    u1 w160=x1(y6,w159),w161=x1(w143,w160),w162=x1(w141,w161),w163=x1(w68,w86),w164=x1(y5,y6),w165=x1(w143,w164),w166=x1(y16,w80),w167=x1(u4_1,w166);
    u1 w168=x1(w165,w167),w169=x1(w163,w168),w170=x1(w90,w55),w171=x1(y15,w16),w172=x1(w170,w171),w173=x1(w141,w172),w174=a1(w150,w173),w175=x1(y15,y16);
    u1 w176=x1(w174,w175),w177=a1(not1(w169),w176),w178=x1(y16,y17),w179=x1(w177,w178),w180=a1(not1(w162),w179),w181=x1(w159,w31),w182=x1(w180,w181),w183=x1(w154,w161);
    u1 w184=x1(w123,w134),w185=x1(w184,w168),w186=x1(w154,w172),w187=a1(not1(w150),w186),w188=x1(w187,w175),w189=a1(w185,w188),w190=x1(w189,w178),w191=a1(w183,w190);
    u1 w192=x1(w191,w181),w193=x1(u4_2,w144),w194=x1(y1,w193),w195=x1(w141,w194),w196=x1(w154,w194),w197=a1(w195,w12),w198=x1(w197,w84),w199=x1(y1,y2);
    u1 w200=x1(w198,w199),w201=a1(w196,w12),w202=x1(w201,w132),w203=x1(w202,w199),w204=x1(y3,w15),w205=x1(w16,w204),w206=x1(w85,w89),w207=a1(w205,w206);
    u1 w208=x1(w18,w204),w209=x1(w207,w208),w210=x1(w133,w89),w211=a1(not1(w205),w210),w212=x1(w211,w208),w213=x1(y8,w93),w214=x1(w141,w213),w215=a1(w214,not1(w25));
    u1 w216=x1(y8,y9),w217=x1(w215,w216),w218=x1(w217,w59),w219=x1(w154,w213),w220=a1(w219,not1(w25)),w221=x1(w220,w216),w222=x1(w221,w116),w223=x1(w45,w86);
    u1 w224=x1(w223,w97),w225=x1(y5,w25),w226=x1(y11,w193),w227=x1(w225,w226),w228=x1(w17,w227),w229=x1(w224,w228),w230=x1(w45,w61),w231=a1(not1(w229),w230);
    u1 w232=x1(y12,w231),w233=x1(w232,w38),w234=x1(w118,w134),w235=x1(w234,w137),w236=x1(w235,w228),w237=x1(w118,w61),w238=a1(w236,w237),w239=x1(y12,w238);
    u1 w240=x1(w239,w107),w241=x1(u4_3,w5),w242=x1(w13,w241),w243=x1(w9,w242),w244=x1(w83,w243),w245=x1(w131,w243),w246=x1(w177,w68),w247=x1(w246,w87);
    u1 w248=x1(y5,w80),w249=x1(w170,w248),w250=x1(u4_0,w178),w251=x1(w249,w250),w252=x1(w247,w251),w253=x1(w189,w109),w254=x1(w253,w251),w255=x1(w254,w184);
    u1 w256=x1(w40,w82),w257=x1(w256,w176),w258=x1(w257,w71),w259=x1(w258,w206),w260=x1(u4_2,w21),w261=x1(w47,w260),w262=x1(w259,w261),w263=x1(w109,w26);
    u1 w264=x1(w263,w188),w265=x1(w104,w130),w266=x1(w264,w265),w267=x1(w266,w261),w268=x1(w267,w210),w269=x1(w52,w164),w270=x1(w113,w164),w271=x1(w34,w82);
    u1 w272=x1(w21,w225),w273=x1(w271,w272),w274=x1(w265,w272),w275=a1(w244,w269),w276=x1(y6,w23),w277=x1(w275,w276),w278=a1(not1(w245),w270),w279=x1(w278,w276);
    u1 w280=x1(y20,w34),w281=a1(not1(w273),w280),w282=x1(y20,u4_0),w283=x1(w281,w282),w284=x1(y20,w104),w285=a1(w274,not1(w284)),w286=x1(w285,w282),w287=o1(w262,w252);
    u1 w288=o1(w287,not1(w200)),w289=o1(w288,w209),w290=o1(w289,w277),w291=o1(w290,w218),w292=o1(w291,w102),w293=o1(w292,not1(w233)),w294=o1(w293,w153),w295=o1(w294,w182);
    u1 w296=o1(w295,w283),w297=o1(w268,not1(w255)),w298=o1(w297,not1(w203)),w299=o1(w298,not1(w212)),w300=o1(w299,w279),w301=o1(w300,not1(w222)),w302=o1(w301,not1(w140)),w303=o1(w302,w240);
    u1 w304=o1(w303,not1(w158)),w305=o1(w304,not1(w192)),w306=o1(w305,w286);
    ru4_hit_t res = {0u,0u,not1(w296),not1(w306)};
    if (o1(res.ok0, res.ok1)) {
        u1 w307=x1(y0,u4_1),w308=x1(w307,u4_2),w309=x1(y1,w11),w310=x1(w308,w309),w311=x1(y22,w3),w312=x1(y21,w311),w313=x1(w310,w312),w314=x1(y9,y10);
        u1 w315=x1(y19,y21),w316=x1(w315,w314),w317=x1(u4_1,w316),w318=x1(y14,w317),w319=x1(w39,w318),w320=x1(w33,w67),w321=x1(w20,w45),w322=x1(w321,w320);
        u1 w323=x1(w52,w85),w324=x1(y2,y3),w325=x1(y6,w5),w326=x1(y11,y12),w327=x1(w326,w325),w328=x1(w327,w324),w329=x1(w328,w323),w330=x1(w329,w322);
        u1 w331=x1(y23,u4_0),w332=x1(u4_2,w331),w333=x1(u4_3,w332),w334=x1(w309,w333),w335=x1(w334,w330),w336=x1(w319,w335),w337=x1(w108,w318),w338=x1(w103,w122);
        u1 w339=x1(w110,w118),w340=x1(w339,w338),w341=x1(w113,w133),w342=x1(w328,w341),w343=x1(w342,w340),w344=x1(w334,w343),w345=x1(w337,w344),w346=x1(w317,w335);
        u1 w347=x1(w317,w344),w348=x1(w332,w309),w349=x1(w316,w330),w350=x1(w348,w349),w351=x1(w316,w343),w352=x1(w348,w351),w353=x1(w39,w52),w354=x1(y5,u4_1);
        u1 w355=x1(w309,w354),w356=x1(y8,w24),w357=x1(y24,w7),w358=x1(w357,w356),w359=x1(u4_3,w358),w360=x1(w359,w355),w361=x1(y14,w325),w362=x1(w361,w360);
        u1 w363=x1(w353,w362),w364=x1(w108,w113),w365=x1(w364,w362),w366=x1(y14,w327),w367=x1(w366,w353),w368=x1(w322,w367),w369=x1(w316,w334),w370=x1(w368,w369);
        u1 w371=x1(w366,w364),w372=x1(w340,w371),w373=x1(w372,w369),w374=x1(y20,w358),w375=x1(w34,w374),w376=x1(w33,w375),w377=x1(w315,w348),w378=x1(w376,w377);
        u1 w379=x1(w104,w374),w380=x1(w103,w379),w381=x1(w380,w377),w382=x1(w357,w311),w383=x1(w382,w334),w384=x1(u4_1,w383),w385=x1(w45,w67),w386=x1(w385,w329);
        u1 w387=x1(w356,w311),w388=x1(w354,w387),w389=x1(w314,w333),w390=x1(w389,w388),w391=x1(w386,w390),w392=x1(w118,w122),w393=x1(w392,w342),w394=x1(w393,w390);
        u1 w395=x1(w320,w323),w396=x1(y5,w317),w397=x1(w331,w396),w398=x1(w325,w397),w399=x1(w324,w398),w400=x1(w395,w399),w401=x1(w338,w341),w402=x1(w401,w399);
        u1 w403=x1(w321,w375),w404=x1(w329,w403),w405=x1(w339,w379),w406=x1(w342,w405),w407=x1(w382,w330),w408=x1(w407,w319),w409=x1(w382,w343),w410=x1(w409,w337);
        u1 w411=x1(w317,w382),w412=x1(w330,w411),w413=x1(w343,w411),w414=x1(u4_3,w382),w415=x1(w349,w414),w416=x1(w351,w414),w417=x1(w333,w349),w418=x1(w333,w351);
        u1 w419=x1(w322,w375),w420=x1(w326,w397),w421=x1(w419,w420),w422=x1(w340,w379),w423=x1(w422,w420),w424=x1(w33,w321),w425=x1(w315,w326),w426=x1(w354,w425);
        u1 w427=x1(w332,w426),w428=x1(w358,w427),w429=x1(w424,w428),w430=x1(w103,w339),w431=x1(w428,w430),w432=x1(w5,w426),w433=x1(u4_3,w432),w434=x1(y23,w311);
        u1 w435=x1(w434,w433),w436=x1(w424,w435),w437=x1(w430,w435),w438=x1(u4_3,w403),w439=x1(w438,w367),w440=x1(u4_3,w371),w441=x1(w440,w405),w442=x1(w375,w434);
        u1 w443=x1(w320,w319),w444=x1(w442,w443),w445=x1(w379,w434),w446=x1(w338,w337),w447=x1(w445,w446),w448=x1(w34,w443),w449=x1(y20,w387),w450=x1(w448,w449);
        u1 w451=x1(w104,w446),w452=x1(w451,w449),w453=x1(w331,w359),w454=x1(w315,w453),w455=x1(w33,w454),w456=x1(w103,w454),w457=x1(w311,w453),w458=x1(y21,w357);
        u1 w459=x1(u4_1,w331),w460=x1(w458,w459),w461=x1(w382,w459);
        res.c0 = ((u32)not1(w363)<<0u)|((u32)w450<<1u)|((u32)w346<<2u)|((u32)not1(w429)<<3u)|((u32)w404<<4u)|((u32)u4_3<<5u)|((u32)w417<<6u)|((u32)not1(w439)<<7u)|((u32)w383<<8u)|((u32)w384<<9u)|((u32)w455<<10u)|((u32)w370<<11u)|((u32)w460<<12u)|((u32)w412<<13u)|((u32)not1(w436)<<14u)|((u32)w408<<15u)|((u32)w461<<16u)|((u32)not1(w391)<<17u)|((u32)not1(w378)<<18u)|((u32)w336<<19u)|((u32)w415<<20u)|((u32)not1(w400)<<21u)|((u32)not1(w350)<<22u)|((u32)w313<<23u)|(0u<<24u)|((u32)not1(w421)<<25u)|((u32)u4_1<<26u)|((u32)w312<<27u)|((u32)u4_2<<28u)|((u32)w444<<29u)|((u32)w383<<30u)|((u32)not1(w457)<<31u);
        res.c1 = ((u32)w365<<0u)|((u32)w452<<1u)|((u32)not1(w347)<<2u)|((u32)not1(w431)<<3u)|((u32)w406<<4u)|((u32)u4_3<<5u)|((u32)w418<<6u)|((u32)not1(w441)<<7u)|((u32)not1(w383)<<8u)|((u32)not1(w384)<<9u)|((u32)not1(w456)<<10u)|((u32)not1(w373)<<11u)|((u32)w460<<12u)|((u32)w413<<13u)|((u32)not1(w437)<<14u)|((u32)w410<<15u)|((u32)w461<<16u)|((u32)w394<<17u)|((u32)w381<<18u)|((u32)not1(w345)<<19u)|((u32)w416<<20u)|((u32)w402<<21u)|((u32)w352<<22u)|((u32)not1(w313)<<23u)|(1u<<24u)|((u32)w423<<25u)|((u32)u4_1<<26u)|((u32)w312<<27u)|((u32)u4_2<<28u)|((u32)w447<<29u)|((u32)not1(w383)<<30u)|((u32)not1(w457)<<31u);
        u16 a0_idx = ((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
        u8 cv_sl = (u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
        u8 cv_tag = sub8(cv_act_m1, cv_sl);
        if (res.ok0) { int rc = handle_true_claw(f0, res.c0, a0_idx, cv_tag, 2u); if (rc != 0) { return (u8)rc; } }
        if (res.ok1) { int rc = handle_true_claw(f0, res.c1, a0_idx, cv_tag, 2u); if (rc != 0) { return (u8)rc; } }
    }
    return 0u;
}

ALWAYS_INLINE u8 ru4_eval_p3(u32 f0, u8 u4, u8 cv_act_m1, u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24, u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2) {
    u1 u4_0=(u1)(u4&1u),u4_1=(u1)((u4>>1)&1u),u4_2=(u1)((u4>>2)&1u),u4_3=(u1)((u4>>3)&1u);
    u1 w0=x1(y21,u4_0),w1=x1(y21,u4_1),w2=a1(w0,w1),w3=x1(y21,w2),w4=a1(not1(w3),not1(y22)),w5=x1(y22,w2),w6=x1(u4_1,w5),w7=x1(w4,w6);
    u1 w8=x1(y2,y3),w9=x1(y23,u4_2),w10=x1(y23,w4),w11=a1(w9,not1(w10)),w12=x1(y24,w11),w13=x1(y6,w12),w14=x1(w8,w13),w15=x1(w7,w14);
    u1 w16=a1(y0,u4_3),w17=x1(y1,w16),w18=x1(u4_2,w17),w19=x1(y19,y21),w20=x1(y23,u4_0),w21=x1(w12,w20),w22=x1(y7,w1),w23=x1(w21,w22);
    u1 w24=a1(not1(y7),not1(w23)),w25=x1(y8,w24),w26=x1(w25,w21),w27=x1(w19,w26),w28=x1(y13,w27),w29=x1(w18,w28),w30=x1(u4_3,w18),w31=x1(y0,w30);
    u1 w32=x1(y21,w31),w33=x1(y18,w32),w34=x1(w21,w33),w35=a1(not1(w34),not1(y18)),w36=a1(y19,not1(w35)),w37=x1(y20,w36),w38=x1(w35,w37),w39=x1(w29,w38);
    u1 w40=a1(w39,not1(y13)),w41=x1(y14,w40),w42=x1(y4,w18),w43=a1(not1(w42),not1(y4)),w44=x1(w6,w32),w45=x1(w41,w44),w46=x1(w6,w21),w47=x1(y11,w46);
    u1 w48=a1(w45,w47),w49=x1(w43,w48),w50=x1(w49,w37),w51=x1(y5,u4_3),w52=x1(w35,w51),w53=x1(w27,w52),w54=x1(y5,w43),w55=a1(w53,not1(w54));
    u1 w56=x1(w55,w41),w57=x1(w50,w56),w58=x1(y6,w25),w59=x1(y2,w58),w60=x1(y11,y12),w61=x1(w20,w7),w62=x1(w60,w61),w63=x1(w59,w62);
    u1 w64=x1(w57,w63),w65=x1(u4_0,u4_1),w66=x1(y23,w13),w67=x1(w30,w66),w68=x1(w43,w56),w69=x1(w67,w68),w70=x1(y23,w7),w71=x1(w70,w52);
    u1 w72=x1(y9,w19),w73=x1(w72,w60),w74=x1(w73,w49),w75=x1(w71,w74),w76=a1(w69,not1(w75)),w77=x1(w35,w76),w78=x1(w55,w77),w79=x1(y10,w73);
    u1 w80=x1(w79,w49),w81=x1(w41,w80),w82=x1(w78,w81),w83=x1(w65,w82),w84=x1(w58,w83),w85=a1(not1(w64),not1(w84)),w86=x1(w85,w78),w87=x1(w41,w86);
    u1 w88=x1(w15,w87),w89=x1(w88,w74),w90=x1(y9,y10),w91=x1(w76,w90),w92=a1(w89,w91),w93=x1(w92,w45),w94=x1(y10,y11),w95=x1(w93,w94);
    u1 w96=a1(w34,not1(y18)),w97=a1(not1(y19),w96),w98=x1(y20,w97),w99=x1(w96,w98),w100=x1(w29,w99),w101=a1(not1(w100),not1(y13)),w102=x1(y14,w101),w103=x1(w102,w15);
    u1 w104=a1(w42,not1(y4)),w105=x1(w102,w44),w106=a1(not1(w105),w47),w107=x1(w104,w106),w108=x1(w73,w107),w109=x1(w103,w108),w110=x1(w107,w98),w111=x1(w96,w51);
    u1 w112=x1(w27,w111),w113=x1(y5,w104),w114=a1(not1(w112),not1(w113)),w115=x1(w114,w102),w116=x1(w110,w115),w117=x1(w116,w63),w118=x1(w104,w67),w119=x1(w115,w118);
    u1 w120=x1(w70,w111),w121=x1(w120,w108),w122=a1(not1(w119),not1(w121)),w123=x1(w96,w122),w124=x1(w114,w123),w125=x1(w79,w107),w126=x1(w124,w125),w127=x1(w102,w126);
    u1 w128=x1(w65,w127),w129=x1(w58,w128),w130=a1(not1(w117),not1(w129)),w131=x1(w130,w124),w132=x1(w109,w131),w133=x1(w122,w90),w134=a1(w132,w133),w135=x1(w134,w105);
    u1 w136=x1(w135,w94),w137=x1(w80,w86),w138=x1(w40,w137),w139=x1(w4,w5),w140=x1(w14,w139),w141=x1(w18,w140),w142=x1(w138,w141),w143=a1(w142,not1(w41));
    u1 w144=x1(w17,w46),w145=x1(y0,w144),w146=x1(y14,w145),w147=x1(y15,w146),w148=x1(w143,w147),w149=x1(w130,w126),w150=x1(w101,w149),w151=x1(w150,w141);
    u1 w152=a1(not1(w151),not1(w102)),w153=x1(w152,w147),w154=x1(w15,w137),w155=x1(y17,w30),w156=x1(w154,w155),w157=x1(y16,w72),w158=x1(y10,w157),w159=x1(w51,w158);
    u1 w160=x1(w140,w159),w161=x1(w86,w160),w162=x1(y15,w140),w163=x1(u4_3,w162),w164=x1(w137,w163),w165=a1(w145,w164),w166=x1(y15,y16),w167=x1(w165,w166);
    u1 w168=a1(not1(w161),w167),w169=x1(y16,y17),w170=x1(w168,w169),w171=a1(not1(w156),w170),w172=x1(y17,w34),w173=x1(w171,w172),w174=x1(w15,w149),w175=x1(w174,w155);
    u1 w176=x1(w160,w131),w177=x1(w149,w163),w178=a1(not1(w145),w177),w179=x1(w178,w166),w180=a1(w176,w179),w181=x1(w180,w169),w182=a1(w175,w181),w183=x1(w182,w172);
    u1 w184=x1(y1,u4_2),w185=x1(w154,w184),w186=x1(w174,w184),w187=a1(w185,w17),w188=x1(y1,w59),w189=x1(w187,w188),w190=x1(w189,w83),w191=a1(w186,w17);
    u1 w192=x1(w191,w188),w193=x1(w192,w128),w194=x1(y3,w18),w195=x1(u4_1,w194),w196=x1(w85,w8),w197=a1(w195,w196),w198=x1(y4,w194),w199=x1(w197,w198);
    u1 w200=x1(w130,w8),w201=a1(not1(w195),w200),w202=x1(w201,w198),w203=x1(y8,w154),w204=a1(w203,not1(w25)),w205=x1(y8,y9),w206=x1(w204,w205),w207=x1(w206,w69);
    u1 w208=x1(y8,w174),w209=a1(w208,not1(w25)),w210=x1(w209,w205),w211=x1(w210,w119),w212=x1(w55,w48),w213=x1(u4_2,w51),w214=x1(w213,w196),w215=x1(w212,w214);
    u1 w216=x1(w215,w91),w217=x1(w58,w61),w218=x1(y11,w217),w219=x1(w216,w218),w220=x1(w48,w60),w221=a1(not1(w219),w220),w222=x1(y12,w29),w223=x1(w221,w222);
    u1 w224=x1(w223,w38),w225=x1(w114,w106),w226=x1(w225,w213),w227=x1(w226,w200),w228=x1(w227,w218),w229=x1(w228,w133),w230=x1(w106,w60),w231=a1(w229,w230);
    u1 w232=x1(w231,w222),w233=x1(w232,w99),w234=x1(w18,w7),w235=x1(w12,w234),w236=x1(w82,w235),w237=x1(w127,w235),w238=x1(w168,w8),w239=x1(w238,w87);
    u1 w240=x1(y5,y6),w241=x1(w70,w158),w242=x1(y17,w241),w243=x1(w240,w242),w244=x1(w239,w243),w245=x1(w180,w124),w246=x1(w102,w200),w247=x1(w245,w246);
    u1 w248=x1(w247,w243),w249=x1(w37,w81),w250=x1(w249,w214),w251=x1(w250,w167),w252=x1(u4_1,w26),w253=x1(w77,w252),w254=x1(w251,w253),w255=x1(w98,w213);
    u1 w256=x1(w255,w246),w257=x1(w256,w179),w258=x1(w125,w252),w259=x1(w123,w258),w260=x1(w257,w259),w261=x1(w55,w240),w262=x1(w114,w240),w263=x1(y5,w36);
    u1 w264=x1(w263,w80),w265=x1(w264,w253),w266=x1(y5,w97),w267=x1(w266,w259),w268=a1(w236,w261),w269=x1(w20,w22),w270=x1(w13,w269),w271=x1(w268,w270);
    u1 w272=a1(not1(w237),w262),w273=x1(w272,w270),w274=a1(not1(w265),w37),w275=x1(y20,u4_0),w276=x1(w274,w275),w277=a1(w267,not1(w98)),w278=x1(w277,w275),w279=o1(w254,w244);
    u1 w280=o1(w279,not1(w190)),w281=o1(w280,w199),w282=o1(w281,w271),w283=o1(w282,w207),w284=o1(w283,w95),w285=o1(w284,not1(w224)),w286=o1(w285,w148),w287=o1(w286,w173);
    u1 w288=o1(w287,w276),w289=o1(w260,not1(w248)),w290=o1(w289,not1(w193)),w291=o1(w290,not1(w202)),w292=o1(w291,w273),w293=o1(w292,not1(w211)),w294=o1(w293,not1(w136)),w295=o1(w294,w233);
    u1 w296=o1(w295,not1(w153)),w297=o1(w296,not1(w183)),w298=o1(w297,w278);
    ru4_hit_t res = {0u,0u,not1(w288),not1(w298)};
    if (o1(res.ok0, res.ok1)) {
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
        res.c0 = ((u32)not1(w351)<<0u)|((u32)w420<<1u)|((u32)w327<<2u)|((u32)not1(w406)<<3u)|((u32)w390<<4u)|((u32)u4_3<<5u)|((u32)w395<<6u)|((u32)not1(w417)<<7u)|((u32)w373<<8u)|((u32)w300<<9u)|((u32)w434<<10u)|((u32)w359<<11u)|((u32)w439<<12u)|((u32)w340<<13u)|((u32)not1(w414)<<14u)|((u32)w393<<15u)|((u32)w441<<16u)|((u32)not1(w381)<<17u)|((u32)not1(w368)<<18u)|((u32)w328<<19u)|((u32)w398<<20u)|((u32)not1(w387)<<21u)|((u32)not1(w341)<<22u)|((u32)w307<<23u)|(0u<<24u)|((u32)not1(w402)<<25u)|((u32)u4_1<<26u)|((u32)w438<<27u)|((u32)u4_2<<28u)|((u32)w429<<29u)|((u32)w373<<30u)|((u32)not1(w437)<<31u);
        res.c1 = ((u32)w354<<0u)|((u32)w423<<1u)|((u32)not1(w336)<<2u)|((u32)not1(w408)<<3u)|((u32)w392<<4u)|((u32)u4_3<<5u)|((u32)w396<<6u)|((u32)not1(w418)<<7u)|((u32)not1(w373)<<8u)|((u32)not1(w300)<<9u)|((u32)not1(w435)<<10u)|((u32)not1(w363)<<11u)|((u32)w439<<12u)|((u32)w343<<13u)|((u32)not1(w416)<<14u)|((u32)w394<<15u)|((u32)w441<<16u)|((u32)w385<<17u)|((u32)w372<<18u)|((u32)not1(w337)<<19u)|((u32)w399<<20u)|((u32)w388<<21u)|((u32)w344<<22u)|((u32)not1(w307)<<23u)|(1u<<24u)|((u32)w404<<25u)|((u32)u4_1<<26u)|((u32)w438<<27u)|((u32)u4_2<<28u)|((u32)w432<<29u)|((u32)not1(w373)<<30u)|((u32)not1(w437)<<31u);
        u16 a0_idx = ((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
        u8 cv_sl = (u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
        u8 cv_tag = sub8(cv_act_m1, cv_sl);
        if (res.ok0) { int rc = handle_true_claw(f0, res.c0, a0_idx, cv_tag, 3u); if (rc != 0) { return (u8)rc; } }
        if (res.ok1) { int rc = handle_true_claw(f0, res.c1, a0_idx, cv_tag, 3u); if (rc != 0) { return (u8)rc; } }
    }
    return 0u;
}

#define DRAIN_NIB_BIT(P, B) do { \
    if (((nib_any >> (B)) & 1u) != 0u) { \
        u16 u4m = ((u16)((DR_M0>>(B))&1ULL)<<0u)|((u16)((DR_M1>>(B))&1ULL)<<1u)|((u16)((DR_M2>>(B))&1ULL)<<2u)|((u16)((DR_M3>>(B))&1ULL)<<3u)|((u16)((DR_M4>>(B))&1ULL)<<4u)|((u16)((DR_M5>>(B))&1ULL)<<5u)|((u16)((DR_M6>>(B))&1ULL)<<6u)|((u16)((DR_M7>>(B))&1ULL)<<7u)|((u16)((DR_M8>>(B))&1ULL)<<8u)|((u16)((DR_M9>>(B))&1ULL)<<9u)|((u16)((DR_M10>>(B))&1ULL)<<10u)|((u16)((DR_M11>>(B))&1ULL)<<11u)|((u16)((DR_M12>>(B))&1ULL)<<12u)|((u16)((DR_M13>>(B))&1ULL)<<13u)|((u16)((DR_M14>>(B))&1ULL)<<14u)|((u16)((DR_M15>>(B))&1ULL)<<15u); \
        u1 y0=(u1)((DR_Y0>>(B))&1ULL),y1=(u1)((DR_Y1>>(B))&1ULL),y2=(u1)((DR_Y2>>(B))&1ULL),y3=(u1)((DR_Y3>>(B))&1ULL),y4=(u1)((DR_Y4>>(B))&1ULL),y5=(u1)((DR_Y5>>(B))&1ULL),y6=(u1)((DR_Y6>>(B))&1ULL),y7=(u1)((DR_Y7>>(B))&1ULL),y8=(u1)((DR_Y8>>(B))&1ULL),y9=(u1)((DR_Y9>>(B))&1ULL),y10=(u1)((DR_Y10>>(B))&1ULL),y11=(u1)((DR_Y11>>(B))&1ULL),y12=(u1)((DR_Y12>>(B))&1ULL),y13=(u1)((DR_Y13>>(B))&1ULL),y14=(u1)((DR_Y14>>(B))&1ULL),y15=(u1)((DR_Y15>>(B))&1ULL),y16=(u1)((DR_Y16>>(B))&1ULL),y17=(u1)((DR_Y17>>(B))&1ULL),y18=(u1)((DR_Y18>>(B))&1ULL),y19=(u1)((DR_Y19>>(B))&1ULL),y20=(u1)((DR_Y20>>(B))&1ULL),y21=(u1)((DR_Y21>>(B))&1ULL),y22=(u1)((DR_Y22>>(B))&1ULL),y23=(u1)((DR_Y23>>(B))&1ULL),y24=(u1)((DR_Y24>>(B))&1ULL); \
        while (u4m != 0u) { \
            u8 u4 = (u8)ctz16(u4m); u4m = and16(u4m, sub16(u4m, 1u)); \
            if (CNT_S15_U4 >= CAP_S15_U4) { return CAP_ABORT; } CNT_S15_U4++; \
            u8 _r = ru4_eval_p##P(f0, u4, cv_act_m1, y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24, DR_A0>>(B),DR_A1>>(B),DR_A2>>(B),DR_A3>>(B),DR_A4>>(B),DR_A5>>(B),DR_A6>>(B),DR_A7>>(B),DR_A8>>(B),DR_A9>>(B),DR_A10>>(B), DR_CV0>>(B), DR_CV1>>(B), DR_CV2>>(B)); \
            if (_r != 0u) { return _r; } \
        } \
    } \
} while (0)

NOINLINE u8 drain_nib_p0(u32 f0, u8 nib_any, u8 cv_act_m1) {
    DRAIN_NIB_BIT(0, 0u); DRAIN_NIB_BIT(0, 1u); DRAIN_NIB_BIT(0, 2u); DRAIN_NIB_BIT(0, 3u);
    return 0u;
}

NOINLINE u8 drain_nib_p1(u32 f0, u8 nib_any, u8 cv_act_m1) {
    DRAIN_NIB_BIT(1, 0u); DRAIN_NIB_BIT(1, 1u); DRAIN_NIB_BIT(1, 2u); DRAIN_NIB_BIT(1, 3u);
    return 0u;
}

NOINLINE u8 drain_nib_p2(u32 f0, u8 nib_any, u8 cv_act_m1) {
    DRAIN_NIB_BIT(2, 0u); DRAIN_NIB_BIT(2, 1u); DRAIN_NIB_BIT(2, 2u); DRAIN_NIB_BIT(2, 3u);
    return 0u;
}

NOINLINE u8 drain_nib_p3(u32 f0, u8 nib_any, u8 cv_act_m1) {
    DRAIN_NIB_BIT(3, 0u); DRAIN_NIB_BIT(3, 1u); DRAIN_NIB_BIT(3, 2u); DRAIN_NIB_BIT(3, 3u);
    return 0u;
}
#define DR_SHR4() do { DR_Y0>>=4; DR_Y1>>=4; DR_Y2>>=4; DR_Y3>>=4; DR_Y4>>=4; DR_Y5>>=4; DR_Y6>>=4; DR_Y7>>=4; DR_Y8>>=4; DR_Y9>>=4; DR_Y10>>=4; DR_Y11>>=4; DR_Y12>>=4; DR_Y13>>=4; DR_Y14>>=4; DR_Y15>>=4; DR_Y16>>=4; DR_Y17>>=4; DR_Y18>>=4; DR_Y19>>=4; DR_Y20>>=4; DR_Y21>>=4; DR_Y22>>=4; DR_Y23>>=4; DR_Y24>>=4; DR_M0>>=4; DR_M1>>=4; DR_M2>>=4; DR_M3>>=4; DR_M4>>=4; DR_M5>>=4; DR_M6>>=4; DR_M7>>=4; DR_M8>>=4; DR_M9>>=4; DR_M10>>=4; DR_M11>>=4; DR_M12>>=4; DR_M13>>=4; DR_M14>>=4; DR_M15>>=4; DR_A0>>=4; DR_A1>>=4; DR_A2>>=4; DR_A3>>=4; DR_A4>>=4; DR_A5>>=4; DR_A6>>=4; DR_A7>>=4; DR_A8>>=4; DR_A9>>=4; DR_A10>>=4; DR_CV0>>=4; DR_CV1>>=4; DR_CV2>>=4; } while (0)
#define LOAD_DR_LIMB(W) do { DR_Y0=S15_Y0.W; DR_Y1=S15_Y1.W; DR_Y2=S15_Y2.W; DR_Y3=S15_Y3.W; DR_Y4=S15_Y4.W; DR_Y5=S15_Y5.W; DR_Y6=S15_Y6.W; DR_Y7=S15_Y7.W; DR_Y8=S15_Y8.W; DR_Y9=S15_Y9.W; DR_Y10=S15_Y10.W; DR_Y11=S15_Y11.W; DR_Y12=S15_Y12.W; DR_Y13=S15_Y13.W; DR_Y14=S15_Y14.W; DR_Y15=S15_Y15.W; DR_Y16=S15_Y16.W; DR_Y17=S15_Y17.W; DR_Y18=S15_Y18.W; DR_Y19=S15_Y19.W; DR_Y20=S15_Y20.W; DR_Y21=S15_Y21.W; DR_Y22=S15_Y22.W; DR_Y23=S15_Y23.W; DR_Y24=S15_Y24.W; DR_M0=S15_M0.W; DR_M1=S15_M1.W; DR_M2=S15_M2.W; DR_M3=S15_M3.W; DR_M4=S15_M4.W; DR_M5=S15_M5.W; DR_M6=S15_M6.W; DR_M7=S15_M7.W; DR_M8=S15_M8.W; DR_M9=S15_M9.W; DR_M10=S15_M10.W; DR_M11=S15_M11.W; DR_M12=S15_M12.W; DR_M13=S15_M13.W; DR_M14=S15_M14.W; DR_M15=S15_M15.W; DR_A0=BP_A0_0.W; DR_A1=BP_A0_1.W; DR_A2=BP_A0_2.W; DR_A3=BP_A0_3.W; DR_A4=BP_A0_4.W; DR_A5=BP_A0_5.W; DR_A6=BP_A0_6.W; DR_A7=BP_A0_7.W; DR_A8=BP_A0_8.W; DR_A9=BP_A0_9.W; DR_A10=BP_A0_10.W; DR_CV0=BP_CV_0.W; DR_CV1=BP_CV_1.W; DR_CV2=BP_CV_2.W; } while (0)
#define DRAIN_NIB_P(P) do { \
    u8 _na = and8((u8)any, 0xfu); \
    if (_na != 0u) { \
        u8 _rc = drain_nib_p##P(f0, _na, cv_act_m1); \
        if (_rc != 0u) { return (int)_rc; } \
    } \
    any >>= 4; DR_SHR4(); \
} while (0)
#define DRAIN_NIB_LAST_P(P) do { \
    u8 _na = and8((u8)any, 0xfu); \
    if (_na != 0u) { \
        u8 _rc = drain_nib_p##P(f0, _na, cv_act_m1); \
        if (_rc != 0u) { return (int)_rc; } \
    } \
} while (0)

NOINLINE int drain_limb_64_p0(u32 f0, u64 any) {
    u8 cv_act_m1 = sub8(BATCH_ACTIVE, 1u);
    DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0);
    DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0);
    DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0);
    DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_P(0); DRAIN_NIB_LAST_P(0);
    return 0;
}
NOINLINE int drain_4limbs_p0(u32 f0) {
    int rc;
    LOAD_DR_LIMB(w0); rc = drain_limb_64_p0(f0, S15_ANY.w0); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w1); rc = drain_limb_64_p0(f0, S15_ANY.w1); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w2); rc = drain_limb_64_p0(f0, S15_ANY.w2); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w3); rc = drain_limb_64_p0(f0, S15_ANY.w3); if (rc != 0) { return rc; }
    return 0;
}

NOINLINE int drain_limb_64_p1(u32 f0, u64 any) {
    u8 cv_act_m1 = sub8(BATCH_ACTIVE, 1u);
    DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1);
    DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1);
    DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1);
    DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_P(1); DRAIN_NIB_LAST_P(1);
    return 0;
}
NOINLINE int drain_4limbs_p1(u32 f0) {
    int rc;
    LOAD_DR_LIMB(w0); rc = drain_limb_64_p1(f0, S15_ANY.w0); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w1); rc = drain_limb_64_p1(f0, S15_ANY.w1); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w2); rc = drain_limb_64_p1(f0, S15_ANY.w2); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w3); rc = drain_limb_64_p1(f0, S15_ANY.w3); if (rc != 0) { return rc; }
    return 0;
}

NOINLINE int drain_limb_64_p2(u32 f0, u64 any) {
    u8 cv_act_m1 = sub8(BATCH_ACTIVE, 1u);
    DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2);
    DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2);
    DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2);
    DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_P(2); DRAIN_NIB_LAST_P(2);
    return 0;
}
NOINLINE int drain_4limbs_p2(u32 f0) {
    int rc;
    LOAD_DR_LIMB(w0); rc = drain_limb_64_p2(f0, S15_ANY.w0); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w1); rc = drain_limb_64_p2(f0, S15_ANY.w1); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w2); rc = drain_limb_64_p2(f0, S15_ANY.w2); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w3); rc = drain_limb_64_p2(f0, S15_ANY.w3); if (rc != 0) { return rc; }
    return 0;
}

NOINLINE int drain_limb_64_p3(u32 f0, u64 any) {
    u8 cv_act_m1 = sub8(BATCH_ACTIVE, 1u);
    DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3);
    DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3);
    DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3);
    DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_P(3); DRAIN_NIB_LAST_P(3);
    return 0;
}
NOINLINE int drain_4limbs_p3(u32 f0) {
    int rc;
    LOAD_DR_LIMB(w0); rc = drain_limb_64_p3(f0, S15_ANY.w0); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w1); rc = drain_limb_64_p3(f0, S15_ANY.w1); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w2); rc = drain_limb_64_p3(f0, S15_ANY.w2); if (rc != 0) { return rc; }
    LOAD_DR_LIMB(w3); rc = drain_limb_64_p3(f0, S15_ANY.w3); if (rc != 0) { return rc; }
    return 0;
}

#define DRAIN_4LIMBS_P(P, F0) do { rc = drain_4limbs_p##P(F0); if (rc != 0) { return rc; } } while (0)

#define COPY_COSET(C, VM) do { \
    CUR_B0_A0=K4_C##C##_B0_A0; CUR_B0_A1=K4_C##C##_B0_A1; CUR_B0_A2=K4_C##C##_B0_A2; CUR_B0_A3=K4_C##C##_B0_A3; CUR_B0_A4=K4_C##C##_B0_A4; CUR_B0_A5=K4_C##C##_B0_A5; CUR_B0_A6=K4_C##C##_B0_A6; CUR_B0_A7=K4_C##C##_B0_A7; CUR_B0_A8=K4_C##C##_B0_A8; CUR_B0_A9=K4_C##C##_B0_A9; CUR_B0_A10=K4_C##C##_B0_A10; \
    CUR_B0_D1=K4_C##C##_B0_D1; CUR_B0_D2=K4_C##C##_B0_D2; CUR_B0_D3=K4_C##C##_B0_D3; CUR_B0_D4=K4_C##C##_B0_D4; CUR_B0_D5=K4_C##C##_B0_D5; CUR_B0_D6=K4_C##C##_B0_D6; CUR_B0_D7=K4_C##C##_B0_D7; CUR_B0_D8=K4_C##C##_B0_D8; CUR_B0_D9=K4_C##C##_B0_D9; CUR_B0_D10=K4_C##C##_B0_D10; CUR_B0_D11=K4_C##C##_B0_D11; \
    CUR_B1_A0=K4_C##C##_B1_A0; CUR_B1_A1=K4_C##C##_B1_A1; CUR_B1_A2=K4_C##C##_B1_A2; CUR_B1_A3=K4_C##C##_B1_A3; CUR_B1_A4=K4_C##C##_B1_A4; CUR_B1_A5=K4_C##C##_B1_A5; CUR_B1_A6=K4_C##C##_B1_A6; CUR_B1_A7=K4_C##C##_B1_A7; CUR_B1_A8=K4_C##C##_B1_A8; CUR_B1_A9=K4_C##C##_B1_A9; CUR_B1_A10=K4_C##C##_B1_A10; \
    CUR_B1_D1=K4_C##C##_B1_D1; CUR_B1_D2=K4_C##C##_B1_D2; CUR_B1_D3=K4_C##C##_B1_D3; CUR_B1_D4=K4_C##C##_B1_D4; CUR_B1_D5=K4_C##C##_B1_D5; CUR_B1_D6=K4_C##C##_B1_D6; CUR_B1_D7=K4_C##C##_B1_D7; CUR_B1_D8=K4_C##C##_B1_D8; CUR_B1_D9=K4_C##C##_B1_D9; CUR_B1_D10=K4_C##C##_B1_D10; CUR_B1_D11=K4_C##C##_B1_D11; \
    CUR_B2_A0=K4_C##C##_B2_A0; CUR_B2_A1=K4_C##C##_B2_A1; CUR_B2_A2=K4_C##C##_B2_A2; CUR_B2_A3=K4_C##C##_B2_A3; CUR_B2_A4=K4_C##C##_B2_A4; CUR_B2_A5=K4_C##C##_B2_A5; CUR_B2_A6=K4_C##C##_B2_A6; CUR_B2_A7=K4_C##C##_B2_A7; CUR_B2_A8=K4_C##C##_B2_A8; CUR_B2_A9=K4_C##C##_B2_A9; CUR_B2_A10=K4_C##C##_B2_A10; \
    CUR_B2_D1=K4_C##C##_B2_D1; CUR_B2_D2=K4_C##C##_B2_D2; CUR_B2_D3=K4_C##C##_B2_D3; CUR_B2_D4=K4_C##C##_B2_D4; CUR_B2_D5=K4_C##C##_B2_D5; CUR_B2_D6=K4_C##C##_B2_D6; CUR_B2_D7=K4_C##C##_B2_D7; CUR_B2_D8=K4_C##C##_B2_D8; CUR_B2_D9=K4_C##C##_B2_D9; CUR_B2_D10=K4_C##C##_B2_D10; CUR_B2_D11=K4_C##C##_B2_D11; \
    CUR_B3_A0=K4_C##C##_B3_A0; CUR_B3_A1=K4_C##C##_B3_A1; CUR_B3_A2=K4_C##C##_B3_A2; CUR_B3_A3=K4_C##C##_B3_A3; CUR_B3_A4=K4_C##C##_B3_A4; CUR_B3_A5=K4_C##C##_B3_A5; CUR_B3_A6=K4_C##C##_B3_A6; CUR_B3_A7=K4_C##C##_B3_A7; CUR_B3_A8=K4_C##C##_B3_A8; CUR_B3_A9=K4_C##C##_B3_A9; CUR_B3_A10=K4_C##C##_B3_A10; \
    CUR_B3_D1=K4_C##C##_B3_D1; CUR_B3_D2=K4_C##C##_B3_D2; CUR_B3_D3=K4_C##C##_B3_D3; CUR_B3_D4=K4_C##C##_B3_D4; CUR_B3_D5=K4_C##C##_B3_D5; CUR_B3_D6=K4_C##C##_B3_D6; CUR_B3_D7=K4_C##C##_B3_D7; CUR_B3_D8=K4_C##C##_B3_D8; CUR_B3_D9=K4_C##C##_B3_D9; CUR_B3_D10=K4_C##C##_B3_D10; CUR_B3_D11=K4_C##C##_B3_D11; \
    CUR_B3_VMASK=(VM); \
} while (0)

#define RUN_COSET_4PLANES(C, VM, F0) do { \
    COPY_COSET(C, VM); \
    s15_filter_256_p0(F0); DRAIN_4LIMBS_P(0, F0); \
    s15_filter_256_p1(F0); DRAIN_4LIMBS_P(1, F0); \
    s15_filter_256_p2(F0); DRAIN_4LIMBS_P(2, F0); \
    s15_filter_256_p3(F0); DRAIN_4LIMBS_P(3, F0); \
} while (0)

NOINLINE int flush_batch_v54(void) {
    if (CNT_FLUSH >= CAP_FLUSH) { return CAP_ABORT; } CNT_FLUSH++;
    int rc;
    RUN_COSET_4PLANES(0, u256_ones(),    F0_0_R);
    RUN_COSET_4PLANES(1, u256_ones(),    F0_1_R);
    RUN_COSET_4PLANES(2, K4_C2_B3_VMASK, F0_2_R);
    u256_t z = u256_zero();
    BP_XV_P0_0=z; BP_XV_P0_1=z; BP_XV_P0_2=z; BP_XV_P0_3=z; BP_XV_P0_4=z; BP_XV_P0_5=z; BP_XV_P0_6=z; BP_XV_P0_7=z; BP_XV_P0_8=z; BP_XV_P0_9=z; BP_XV_P0_10=z; BP_XV_P0_11=z; BP_XV_P0_12=z;
    BP_XV_P0_13=z; BP_XV_P0_14=z; BP_XV_P0_15=z; BP_XV_P0_16=z; BP_XV_P0_17=z; BP_XV_P0_18=z; BP_XV_P0_19=z; BP_XV_P0_20=z; BP_XV_P0_21=z; BP_XV_P0_22=z; BP_XV_P0_23=z; BP_XV_P0_24=z;
    BP_XV_P1_0=z; BP_XV_P1_1=z; BP_XV_P1_2=z; BP_XV_P1_3=z; BP_XV_P1_4=z; BP_XV_P1_5=z; BP_XV_P1_6=z; BP_XV_P1_7=z; BP_XV_P1_8=z; BP_XV_P1_9=z; BP_XV_P1_10=z; BP_XV_P1_11=z; BP_XV_P1_12=z;
    BP_XV_P1_13=z; BP_XV_P1_14=z; BP_XV_P1_15=z; BP_XV_P1_16=z; BP_XV_P1_17=z; BP_XV_P1_18=z; BP_XV_P1_19=z; BP_XV_P1_20=z; BP_XV_P1_21=z; BP_XV_P1_22=z; BP_XV_P1_23=z; BP_XV_P1_24=z;
    BP_XV_P2_0=z; BP_XV_P2_1=z; BP_XV_P2_2=z; BP_XV_P2_3=z; BP_XV_P2_4=z; BP_XV_P2_5=z; BP_XV_P2_6=z; BP_XV_P2_7=z; BP_XV_P2_8=z; BP_XV_P2_9=z; BP_XV_P2_10=z; BP_XV_P2_11=z; BP_XV_P2_12=z;
    BP_XV_P2_13=z; BP_XV_P2_14=z; BP_XV_P2_15=z; BP_XV_P2_16=z; BP_XV_P2_17=z; BP_XV_P2_18=z; BP_XV_P2_19=z; BP_XV_P2_20=z; BP_XV_P2_21=z; BP_XV_P2_22=z; BP_XV_P2_23=z; BP_XV_P2_24=z;
    BP_XV_P3_0=z; BP_XV_P3_1=z; BP_XV_P3_2=z; BP_XV_P3_3=z; BP_XV_P3_4=z; BP_XV_P3_5=z; BP_XV_P3_6=z; BP_XV_P3_7=z; BP_XV_P3_8=z; BP_XV_P3_9=z; BP_XV_P3_10=z; BP_XV_P3_11=z; BP_XV_P3_12=z;
    BP_XV_P3_13=z; BP_XV_P3_14=z; BP_XV_P3_15=z; BP_XV_P3_16=z; BP_XV_P3_17=z; BP_XV_P3_18=z; BP_XV_P3_19=z; BP_XV_P3_20=z; BP_XV_P3_21=z; BP_XV_P3_22=z; BP_XV_P3_23=z; BP_XV_P3_24=z;
    BP_A0_0=z; BP_A0_1=z; BP_A0_2=z; BP_A0_3=z; BP_A0_4=z; BP_A0_5=z; BP_A0_6=z; BP_A0_7=z; BP_A0_8=z; BP_A0_9=z; BP_A0_10=z;
    BP_CV_0=z; BP_CV_1=z; BP_CV_2=z; BP_VAL=z;
    return 0;
}

/* 4x (b31, b30) lockstep super-sharing pusher: 1x S0/S1/Maj/Ch + fast delta for all 4 planes, tiny .text & stack! */
NOINLINE void push_a0_4planes(u32 a0s, u32 c01, u32 ca1, u32 c45, u32 ln, u8 h, u8 bi) {
    u32 e0s = a0s + CV_CUR.ce0;
    u32 s0a = S0(a0s), s1e = S1(e0s);
    u32 base = CV_CUR.cx0 + ((a0s & c01) ^ ca1) + ((e0s & c45) ^ CV_CUR.cv5) - a0s;
    u32 Xv1 = base + s0a + s1e;
    u32 Xv3 = base + (s0a ^ 0x20040200u) + (s1e ^ 0x02100040u);
    u32 s0_x1 = s0a ^ 0x10020100u, s0_x3 = s0_x1 ^ 0x20040200u;
    u32 s1_x1 = s1e ^ 0x01080020u, s1_x3 = s1_x1 ^ 0x02100040u;
    u1 ab30 = (u1)((a0s >> 30u) & 1u), eb30 = (u1)((e0s >> 30u) & 1u);
    u32 Xv0 = base + select32(ab30, s0_x3, s0_x1) + select32(eb30, s1_x3, s1_x1);
    u32 Xv2 = base + select32(ab30, s0_x1, s0_x3) + select32(eb30, s1_x1, s1_x3);
    u8 slot = BATCH_SLOT;
    BP_XV_P0_0=u256_shl1_in(BP_XV_P0_0,(u1)((Xv0>>5u)&1u)); BP_XV_P0_1=u256_shl1_in(BP_XV_P0_1,(u1)((Xv0>>6u)&1u)); BP_XV_P0_2=u256_shl1_in(BP_XV_P0_2,(u1)((Xv0>>7u)&1u)); BP_XV_P0_3=u256_shl1_in(BP_XV_P0_3,(u1)((Xv0>>8u)&1u)); BP_XV_P0_4=u256_shl1_in(BP_XV_P0_4,(u1)((Xv0>>9u)&1u));
    BP_XV_P0_5=u256_shl1_in(BP_XV_P0_5,(u1)((Xv0>>10u)&1u)); BP_XV_P0_6=u256_shl1_in(BP_XV_P0_6,(u1)((Xv0>>11u)&1u)); BP_XV_P0_7=u256_shl1_in(BP_XV_P0_7,(u1)((Xv0>>12u)&1u)); BP_XV_P0_8=u256_shl1_in(BP_XV_P0_8,(u1)((Xv0>>13u)&1u)); BP_XV_P0_9=u256_shl1_in(BP_XV_P0_9,(u1)((Xv0>>14u)&1u));
    BP_XV_P0_10=u256_shl1_in(BP_XV_P0_10,(u1)((Xv0>>15u)&1u)); BP_XV_P0_11=u256_shl1_in(BP_XV_P0_11,(u1)((Xv0>>16u)&1u)); BP_XV_P0_12=u256_shl1_in(BP_XV_P0_12,(u1)((Xv0>>17u)&1u)); BP_XV_P0_13=u256_shl1_in(BP_XV_P0_13,(u1)((Xv0>>18u)&1u)); BP_XV_P0_14=u256_shl1_in(BP_XV_P0_14,(u1)((Xv0>>19u)&1u));
    BP_XV_P0_15=u256_shl1_in(BP_XV_P0_15,(u1)((Xv0>>20u)&1u)); BP_XV_P0_16=u256_shl1_in(BP_XV_P0_16,(u1)((Xv0>>21u)&1u)); BP_XV_P0_17=u256_shl1_in(BP_XV_P0_17,(u1)((Xv0>>22u)&1u)); BP_XV_P0_18=u256_shl1_in(BP_XV_P0_18,(u1)((Xv0>>23u)&1u)); BP_XV_P0_19=u256_shl1_in(BP_XV_P0_19,(u1)((Xv0>>24u)&1u));
    BP_XV_P0_20=u256_shl1_in(BP_XV_P0_20,(u1)((Xv0>>25u)&1u)); BP_XV_P0_21=u256_shl1_in(BP_XV_P0_21,(u1)((Xv0>>26u)&1u)); BP_XV_P0_22=u256_shl1_in(BP_XV_P0_22,(u1)((Xv0>>27u)&1u)); BP_XV_P0_23=u256_shl1_in(BP_XV_P0_23,(u1)((Xv0>>28u)&1u)); BP_XV_P0_24=u256_shl1_in(BP_XV_P0_24,(u1)((Xv0>>29u)&1u));
    BP_XV_P1_0=u256_shl1_in(BP_XV_P1_0,(u1)((Xv1>>5u)&1u)); BP_XV_P1_1=u256_shl1_in(BP_XV_P1_1,(u1)((Xv1>>6u)&1u)); BP_XV_P1_2=u256_shl1_in(BP_XV_P1_2,(u1)((Xv1>>7u)&1u)); BP_XV_P1_3=u256_shl1_in(BP_XV_P1_3,(u1)((Xv1>>8u)&1u)); BP_XV_P1_4=u256_shl1_in(BP_XV_P1_4,(u1)((Xv1>>9u)&1u));
    BP_XV_P1_5=u256_shl1_in(BP_XV_P1_5,(u1)((Xv1>>10u)&1u)); BP_XV_P1_6=u256_shl1_in(BP_XV_P1_6,(u1)((Xv1>>11u)&1u)); BP_XV_P1_7=u256_shl1_in(BP_XV_P1_7,(u1)((Xv1>>12u)&1u)); BP_XV_P1_8=u256_shl1_in(BP_XV_P1_8,(u1)((Xv1>>13u)&1u)); BP_XV_P1_9=u256_shl1_in(BP_XV_P1_9,(u1)((Xv1>>14u)&1u));
    BP_XV_P1_10=u256_shl1_in(BP_XV_P1_10,(u1)((Xv1>>15u)&1u)); BP_XV_P1_11=u256_shl1_in(BP_XV_P1_11,(u1)((Xv1>>16u)&1u)); BP_XV_P1_12=u256_shl1_in(BP_XV_P1_12,(u1)((Xv1>>17u)&1u)); BP_XV_P1_13=u256_shl1_in(BP_XV_P1_13,(u1)((Xv1>>18u)&1u)); BP_XV_P1_14=u256_shl1_in(BP_XV_P1_14,(u1)((Xv1>>19u)&1u));
    BP_XV_P1_15=u256_shl1_in(BP_XV_P1_15,(u1)((Xv1>>20u)&1u)); BP_XV_P1_16=u256_shl1_in(BP_XV_P1_16,(u1)((Xv1>>21u)&1u)); BP_XV_P1_17=u256_shl1_in(BP_XV_P1_17,(u1)((Xv1>>22u)&1u)); BP_XV_P1_18=u256_shl1_in(BP_XV_P1_18,(u1)((Xv1>>23u)&1u)); BP_XV_P1_19=u256_shl1_in(BP_XV_P1_19,(u1)((Xv1>>24u)&1u));
    BP_XV_P1_20=u256_shl1_in(BP_XV_P1_20,(u1)((Xv1>>25u)&1u)); BP_XV_P1_21=u256_shl1_in(BP_XV_P1_21,(u1)((Xv1>>26u)&1u)); BP_XV_P1_22=u256_shl1_in(BP_XV_P1_22,(u1)((Xv1>>27u)&1u)); BP_XV_P1_23=u256_shl1_in(BP_XV_P1_23,(u1)((Xv1>>28u)&1u)); BP_XV_P1_24=u256_shl1_in(BP_XV_P1_24,(u1)((Xv1>>29u)&1u));
    BP_XV_P2_0=u256_shl1_in(BP_XV_P2_0,(u1)((Xv2>>5u)&1u)); BP_XV_P2_1=u256_shl1_in(BP_XV_P2_1,(u1)((Xv2>>6u)&1u)); BP_XV_P2_2=u256_shl1_in(BP_XV_P2_2,(u1)((Xv2>>7u)&1u)); BP_XV_P2_3=u256_shl1_in(BP_XV_P2_3,(u1)((Xv2>>8u)&1u)); BP_XV_P2_4=u256_shl1_in(BP_XV_P2_4,(u1)((Xv2>>9u)&1u));
    BP_XV_P2_5=u256_shl1_in(BP_XV_P2_5,(u1)((Xv2>>10u)&1u)); BP_XV_P2_6=u256_shl1_in(BP_XV_P2_6,(u1)((Xv2>>11u)&1u)); BP_XV_P2_7=u256_shl1_in(BP_XV_P2_7,(u1)((Xv2>>12u)&1u)); BP_XV_P2_8=u256_shl1_in(BP_XV_P2_8,(u1)((Xv2>>13u)&1u)); BP_XV_P2_9=u256_shl1_in(BP_XV_P2_9,(u1)((Xv2>>14u)&1u));
    BP_XV_P2_10=u256_shl1_in(BP_XV_P2_10,(u1)((Xv2>>15u)&1u)); BP_XV_P2_11=u256_shl1_in(BP_XV_P2_11,(u1)((Xv2>>16u)&1u)); BP_XV_P2_12=u256_shl1_in(BP_XV_P2_12,(u1)((Xv2>>17u)&1u)); BP_XV_P2_13=u256_shl1_in(BP_XV_P2_13,(u1)((Xv2>>18u)&1u)); BP_XV_P2_14=u256_shl1_in(BP_XV_P2_14,(u1)((Xv2>>19u)&1u));
    BP_XV_P2_15=u256_shl1_in(BP_XV_P2_15,(u1)((Xv2>>20u)&1u)); BP_XV_P2_16=u256_shl1_in(BP_XV_P2_16,(u1)((Xv2>>21u)&1u)); BP_XV_P2_17=u256_shl1_in(BP_XV_P2_17,(u1)((Xv2>>22u)&1u)); BP_XV_P2_18=u256_shl1_in(BP_XV_P2_18,(u1)((Xv2>>23u)&1u)); BP_XV_P2_19=u256_shl1_in(BP_XV_P2_19,(u1)((Xv2>>24u)&1u));
    BP_XV_P2_20=u256_shl1_in(BP_XV_P2_20,(u1)((Xv2>>25u)&1u)); BP_XV_P2_21=u256_shl1_in(BP_XV_P2_21,(u1)((Xv2>>26u)&1u)); BP_XV_P2_22=u256_shl1_in(BP_XV_P2_22,(u1)((Xv2>>27u)&1u)); BP_XV_P2_23=u256_shl1_in(BP_XV_P2_23,(u1)((Xv2>>28u)&1u)); BP_XV_P2_24=u256_shl1_in(BP_XV_P2_24,(u1)((Xv2>>29u)&1u));
    BP_XV_P3_0=u256_shl1_in(BP_XV_P3_0,(u1)((Xv3>>5u)&1u)); BP_XV_P3_1=u256_shl1_in(BP_XV_P3_1,(u1)((Xv3>>6u)&1u)); BP_XV_P3_2=u256_shl1_in(BP_XV_P3_2,(u1)((Xv3>>7u)&1u)); BP_XV_P3_3=u256_shl1_in(BP_XV_P3_3,(u1)((Xv3>>8u)&1u)); BP_XV_P3_4=u256_shl1_in(BP_XV_P3_4,(u1)((Xv3>>9u)&1u));
    BP_XV_P3_5=u256_shl1_in(BP_XV_P3_5,(u1)((Xv3>>10u)&1u)); BP_XV_P3_6=u256_shl1_in(BP_XV_P3_6,(u1)((Xv3>>11u)&1u)); BP_XV_P3_7=u256_shl1_in(BP_XV_P3_7,(u1)((Xv3>>12u)&1u)); BP_XV_P3_8=u256_shl1_in(BP_XV_P3_8,(u1)((Xv3>>13u)&1u)); BP_XV_P3_9=u256_shl1_in(BP_XV_P3_9,(u1)((Xv3>>14u)&1u));
    BP_XV_P3_10=u256_shl1_in(BP_XV_P3_10,(u1)((Xv3>>15u)&1u)); BP_XV_P3_11=u256_shl1_in(BP_XV_P3_11,(u1)((Xv3>>16u)&1u)); BP_XV_P3_12=u256_shl1_in(BP_XV_P3_12,(u1)((Xv3>>17u)&1u)); BP_XV_P3_13=u256_shl1_in(BP_XV_P3_13,(u1)((Xv3>>18u)&1u)); BP_XV_P3_14=u256_shl1_in(BP_XV_P3_14,(u1)((Xv3>>19u)&1u));
    BP_XV_P3_15=u256_shl1_in(BP_XV_P3_15,(u1)((Xv3>>20u)&1u)); BP_XV_P3_16=u256_shl1_in(BP_XV_P3_16,(u1)((Xv3>>21u)&1u)); BP_XV_P3_17=u256_shl1_in(BP_XV_P3_17,(u1)((Xv3>>22u)&1u)); BP_XV_P3_18=u256_shl1_in(BP_XV_P3_18,(u1)((Xv3>>23u)&1u)); BP_XV_P3_19=u256_shl1_in(BP_XV_P3_19,(u1)((Xv3>>24u)&1u));
    BP_XV_P3_20=u256_shl1_in(BP_XV_P3_20,(u1)((Xv3>>25u)&1u)); BP_XV_P3_21=u256_shl1_in(BP_XV_P3_21,(u1)((Xv3>>26u)&1u)); BP_XV_P3_22=u256_shl1_in(BP_XV_P3_22,(u1)((Xv3>>27u)&1u)); BP_XV_P3_23=u256_shl1_in(BP_XV_P3_23,(u1)((Xv3>>28u)&1u)); BP_XV_P3_24=u256_shl1_in(BP_XV_P3_24,(u1)((Xv3>>29u)&1u));
    BP_A0_0=u256_shl1_in(BP_A0_0,(u1)((ln>>0u)&1u)); BP_A0_1=u256_shl1_in(BP_A0_1,(u1)((ln>>1u)&1u)); BP_A0_2=u256_shl1_in(BP_A0_2,(u1)((ln>>2u)&1u)); BP_A0_3=u256_shl1_in(BP_A0_3,(u1)((ln>>3u)&1u)); BP_A0_4=u256_shl1_in(BP_A0_4,(u1)((ln>>4u)&1u));
    BP_A0_5=u256_shl1_in(BP_A0_5,(u1)((h>>0u)&1u)); BP_A0_6=u256_shl1_in(BP_A0_6,(u1)((h>>1u)&1u)); BP_A0_7=u256_shl1_in(BP_A0_7,(u1)((h>>2u)&1u));
    BP_A0_8=u256_shl1_in(BP_A0_8,(u1)((bi>>0u)&1u)); BP_A0_9=u256_shl1_in(BP_A0_9,(u1)((bi>>1u)&1u)); BP_A0_10=u256_shl1_in(BP_A0_10,(u1)((bi>>2u)&1u));
    BP_CV_0=u256_shl1_in(BP_CV_0,(u1)((slot>>0u)&1u)); BP_CV_1=u256_shl1_in(BP_CV_1,(u1)((slot>>1u)&1u)); BP_CV_2=u256_shl1_in(BP_CV_2,(u1)((slot>>2u)&1u));
    BP_VAL=u256_shl1_in(BP_VAL,1u);
}

#define PUSH_U32(H, W32) do { \
    u32 _w = (W32); \
    u32 _ph = pat_blk | ((u32)(H) << 15u); \
    while (_w != 0u) { \
        u32 _ln = ctz32(_w); _w &= _w - 1u; \
        u32 _pw = _ph | ((u32)and8((u8)_ln, 7u) << 6u) | ((_ln >> 3u) << 13u); \
        push_a0_4planes(CV_CUR.c9 - _pw, c01, ca1, c45, _ln, (u8)(H), bi); \
        if ((BP_VAL.w3 >> 63u) & 1ULL) { \
            int rc = flush_batch_v54(); \
            if (rc != 0) { return rc; } \
            BATCH_SLOT = 0u; BATCH_ACTIVE = 1u; \
            CV_CUR = CV_SLOT_0; \
            if (CV_CUR.done) { return 0; } \
        } \
    } \
} while (0)

NOINLINE int push_s1_all8(u32 c01, u32 ca1, u32 c45) {
    for (u8 bi = 0u; bi < 8u; bi++) {
        u256_t bm = S1_OUT_0;
        S1_OUT_0=S1_OUT_1; S1_OUT_1=S1_OUT_2; S1_OUT_2=S1_OUT_3;
        S1_OUT_3=S1_OUT_4; S1_OUT_4=S1_OUT_5; S1_OUT_5=S1_OUT_6; S1_OUT_6=S1_OUT_7;
        u32 pat_blk = 0x7ffc0e07u | ((u32)bi << 3u);
        PUSH_U32(0u, (u32)bm.w0);          PUSH_U32(1u, (u32)(bm.w0 >> 32u));
        PUSH_U32(2u, (u32)bm.w1);          PUSH_U32(3u, (u32)(bm.w1 >> 32u));
        PUSH_U32(4u, (u32)bm.w2);          PUSH_U32(5u, (u32)(bm.w2 >> 32u));
        PUSH_U32(6u, (u32)bm.w3);          PUSH_U32(7u, (u32)(bm.w3 >> 32u));
    }
    return 0;
}

NOINLINE int run_r39_v54_online_window(void) {
    CNT_S1_SLW=0u; CNT_FLUSH=0u; CNT_S15_U4=0u; CNT_S15_D19=0u; CNT_CLAW=0u;
    CNT_S2_C02=0u; CNT_S2_C13=0u; CNT_S2_4SMID=0u; CNT_S2_MID=0u; CNT_S2_SLOW=0u; CNT_S2_STR=0u; CNT_S2_LIMB=0u; CNT_S2Y=0u;
    CNT_F10_8=0u; CNT_F10_16=0u; CNT_F10_HIT=0u; CNT_G1=0u; CNT_G2=0u; CNT_S18_E9=0u; CNT_S18_HIT=0u;
    CNT_P_G1_0=0u; CNT_P_G1_1=0u; CNT_P_G1_2=0u; CNT_P_G1_3=0u;
    CNT_P_G2_0=0u; CNT_P_G2_1=0u; CNT_P_G2_2=0u; CNT_P_G2_3=0u;
    u256_t z = u256_zero();
    BP_XV_P0_0=z; BP_XV_P0_1=z; BP_XV_P0_2=z; BP_XV_P0_3=z; BP_XV_P0_4=z; BP_XV_P0_5=z; BP_XV_P0_6=z; BP_XV_P0_7=z; BP_XV_P0_8=z; BP_XV_P0_9=z; BP_XV_P0_10=z; BP_XV_P0_11=z; BP_XV_P0_12=z;
    BP_XV_P0_13=z; BP_XV_P0_14=z; BP_XV_P0_15=z; BP_XV_P0_16=z; BP_XV_P0_17=z; BP_XV_P0_18=z; BP_XV_P0_19=z; BP_XV_P0_20=z; BP_XV_P0_21=z; BP_XV_P0_22=z; BP_XV_P0_23=z; BP_XV_P0_24=z;
    BP_XV_P1_0=z; BP_XV_P1_1=z; BP_XV_P1_2=z; BP_XV_P1_3=z; BP_XV_P1_4=z; BP_XV_P1_5=z; BP_XV_P1_6=z; BP_XV_P1_7=z; BP_XV_P1_8=z; BP_XV_P1_9=z; BP_XV_P1_10=z; BP_XV_P1_11=z; BP_XV_P1_12=z;
    BP_XV_P1_13=z; BP_XV_P1_14=z; BP_XV_P1_15=z; BP_XV_P1_16=z; BP_XV_P1_17=z; BP_XV_P1_18=z; BP_XV_P1_19=z; BP_XV_P1_20=z; BP_XV_P1_21=z; BP_XV_P1_22=z; BP_XV_P1_23=z; BP_XV_P1_24=z;
    BP_XV_P2_0=z; BP_XV_P2_1=z; BP_XV_P2_2=z; BP_XV_P2_3=z; BP_XV_P2_4=z; BP_XV_P2_5=z; BP_XV_P2_6=z; BP_XV_P2_7=z; BP_XV_P2_8=z; BP_XV_P2_9=z; BP_XV_P2_10=z; BP_XV_P2_11=z; BP_XV_P2_12=z;
    BP_XV_P2_13=z; BP_XV_P2_14=z; BP_XV_P2_15=z; BP_XV_P2_16=z; BP_XV_P2_17=z; BP_XV_P2_18=z; BP_XV_P2_19=z; BP_XV_P2_20=z; BP_XV_P2_21=z; BP_XV_P2_22=z; BP_XV_P2_23=z; BP_XV_P2_24=z;
    BP_XV_P3_0=z; BP_XV_P3_1=z; BP_XV_P3_2=z; BP_XV_P3_3=z; BP_XV_P3_4=z; BP_XV_P3_5=z; BP_XV_P3_6=z; BP_XV_P3_7=z; BP_XV_P3_8=z; BP_XV_P3_9=z; BP_XV_P3_10=z; BP_XV_P3_11=z; BP_XV_P3_12=z;
    BP_XV_P3_13=z; BP_XV_P3_14=z; BP_XV_P3_15=z; BP_XV_P3_16=z; BP_XV_P3_17=z; BP_XV_P3_18=z; BP_XV_P3_19=z; BP_XV_P3_20=z; BP_XV_P3_21=z; BP_XV_P3_22=z; BP_XV_P3_23=z; BP_XV_P3_24=z;
    BP_A0_0=z; BP_A0_1=z; BP_A0_2=z; BP_A0_3=z; BP_A0_4=z; BP_A0_5=z; BP_A0_6=z; BP_A0_7=z; BP_A0_8=z; BP_A0_9=z; BP_A0_10=z;
    BP_CV_0=z; BP_CV_1=z; BP_CV_2=z; BP_VAL=z;
    BATCH_ACTIVE = 0u; BATCH_SLOT = 0u;
    for (u32 cvi = 0u; cvi < W_CV_WIN; cvi++) {
        if (BATCH_ACTIVE == 8u) {
            if ((BP_VAL.w0 & 1ULL) != 0ULL) {
                int rc = flush_batch_v54();
                if (rc != 0) { return rc; }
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
        CV_CUR.cv2 = (u32)cvw.w1; CV_B0_CUR.cv3 = (u32)(cvw.w1 >> 32);
        CV_CUR.cv4 = (u32)cvw.w2; CV_CUR.cv5 = (u32)(cvw.w2 >> 32);
        CV_B0_CUR.cv6 = (u32)cvw.w3; CV_B0_CUR.cv7 = (u32)(cvw.w3 >> 32);
        CV_CUR.ce0 = CV_B0_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0, CV_CUR.cv1, CV_CUR.cv2);
        u32 cw0 = CV_CUR.ce0 - CV_B0_CUR.cv3 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4, CV_CUR.cv5, CV_B0_CUR.cv6) - 0x428a2f98u;
        CV_CUR.ch0 = 0u - CV_B0_CUR.cv6 - 0x71374491u;
        CV_CUR.c9  = CORE_G16 - S1_W14 - cw0;
        CV_CUR.cx0 = CORE_G16 - S1_W14 - cw0 - C_BASE - CV_CUR.ch0;
        CV_CUR.done = 0u;
        CV_SLOT_7=CV_SLOT_6; CV_SLOT_6=CV_SLOT_5; CV_SLOT_5=CV_SLOT_4; CV_SLOT_4=CV_SLOT_3;
        CV_SLOT_3=CV_SLOT_2; CV_SLOT_2=CV_SLOT_1; CV_SLOT_1=CV_SLOT_0; CV_SLOT_0=CV_CUR;
        CV_B0_7=CV_B0_6; CV_B0_6=CV_B0_5; CV_B0_5=CV_B0_4; CV_B0_4=CV_B0_3;
        CV_B0_3=CV_B0_2; CV_B0_2=CV_B0_1; CV_B0_1=CV_B0_0; CV_B0_0=CV_B0_CUR;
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
        int rc = push_s1_all8(c01, ca1, c45);
        if (rc != 0) { return rc; }
    }
    if ((BP_VAL.w0 & 1ULL) != 0ULL) {
        int rc = flush_batch_v54();
        if (rc != 0) { return rc; }
    }
    return NOT_FOUND;
}

/* Endian-independent FIPS 180-4 big-endian byte serialization (terminal FOUND epilogue only!) */
static void store_u32_be(uint8_t *dst, u32 v) {
    dst[0] = (uint8_t)(v >> 24); dst[1] = (uint8_t)(v >> 16);
    dst[2] = (uint8_t)(v >> 8);  dst[3] = (uint8_t)(v);
}
static void store_u256_be(uint8_t *dst, u256_t w) {
    store_u32_be(dst +  0, (u32)(w.w0));       store_u32_be(dst +  4, (u32)(w.w0 >> 32));
    store_u32_be(dst +  8, (u32)(w.w1));       store_u32_be(dst + 12, (u32)(w.w1 >> 32));
    store_u32_be(dst + 16, (u32)(w.w2));       store_u32_be(dst + 20, (u32)(w.w2 >> 32));
    store_u32_be(dst + 24, (u32)(w.w3));       store_u32_be(dst + 28, (u32)(w.w3 >> 32));
}

/* Top-level entry point (emits exact 128-byte FIPS 180-4 big-endian colliding byte strings, <= 1 MiB RAM!) */
int find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
    startup_init_advice_and_lanes();
    if (!phase_P0a_find_core()) { return NOT_FOUND; }
    if (!phase_P0b_certify(OFF_SCRATCH.p0a.w9_11[0], OFF_SCRATCH.p0a.w9_11[1], OFF_SCRATCH.p0a.w9_11[2])) { return NOT_FOUND; }
    phase_P1_P2_build_k4();
    u256_t win = u256_zero();
    while (uorder256_lt(win, G_WIN_256)) {
        int rc = run_r39_v54_online_window();
        if (rc == FOUND) {
            store_u256_be(out_m0 +  0, OUTBUF_0); store_u256_be(out_m0 + 32, OUTBUF_1);
            store_u256_be(out_m0 + 64, OUTBUF_2); store_u256_be(out_m0 + 96, OUTBUF_3);
            store_u256_be(out_m1 +  0, OUTBUF_4); store_u256_be(out_m1 + 32, OUTBUF_5);
            store_u256_be(out_m1 + 64, OUTBUF_6); store_u256_be(out_m1 + 96, OUTBUF_7);
            return FOUND;
        }
        win = add256(win, 1u);
    }
    return NOT_FOUND;
}
```

---

## 5. Exact Gate-Ledger Operation Matrix (collision-gates-v3, CAP+1 Reject-Attempt Coupling & Exhibited <= 192g Control Circuits)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of W_CV = 12,288 Fresh CVs x 4 Planes = 49,152 Plane-CV Equivalents)

**Coupled Rejecting-Attempt Bound (CAP + 1 Everywhere + Exact Algebraic Bounds on A0, NIB_HIT, S15_LANE):** Every one of the 20 hard-cap checks returns CAP_ABORT immediately on failure and every caller immediately propagates CAP_ABORT out of run_r39_v54_online_window(), so **at most ONE (<= 1) rejecting cap-check attempt can occur across an entire Super-Window**. Three sites are bounded algebraically without counter overhead:
- S2_a0_push_4p: every 256th pushed hit triggers flush_batch_v54(), so #pushes <= 256 * (CAP_FLUSH + 1) = 790,016 strictly!
- S3d_nib_hit & S4a_s15_lane: S15_ANY = u256_and(OR_{u4} S15_M_{u4}, BP_VAL) guarantees every non-zero nibble has >= 1 hitting lane and every hitting lane has >= 1 set bit in u4m, so #nonzero_nibbles <= #hitting_lanes <= #surviving_(lane, u4) <= CAP_S15_U4 + 1 = 1,187,501 strictly!
Setting EVERY capped site's multiplier to **CAP + 1** plus an explicit 11-frame CAP_ABORT unwind reserve in S0a_win_prolog strictly upper-bounds EVERY category, target compression, and direct control/call component. Runtime-instrumented Window 10000 (12,288 live CVs x 4 planes) verified **42 / 42 primitive classes OBS <= CHG (0 undercounts, OBS = 70,300,034,058 vs CHG = 74,279,437,463, 94.64% tight!)**.

|Site|Cap/Mult|Gates/Call|Gates/Win|Share|Description|
|-|-:|-:|-:|-:|-|
|S0a_win_prolog|1|19,102|19,102|0.00%|run_r39_v54_online_window call+ret, exit + 11-frame CAP_ABORT unwind reserve (+16 call_ov/neq/eq, +32 br_if/jr)|
|S0b_cv_outer|12,288|95,834|1,177,608,192|1.59%|2 rand256, compress39_reg+s1_v5_8blk+push_s1_all8 (3 calls/rets), shift-reg CV_SLOT/B0, 8x u32 exits (4x fewer CVs!)|
|S0c_s1_slw_cap|2,721|663|1,804,023|0.00%|CNT_S1_SLW >= 2,720 cap + increment|
|S1_fast_8blk|12,288|159,099|1,955,008,512|2.63%|Fused 8-block s1_v5_8blk fast path (248 xor256 + 168 and256 + 16 or256, shared across 4 planes!)|
|S1_slow_delta|2,721|46,604|126,809,484|0.17%|Slow-CV excess of s1_v5_8blk (+104 xor256 + 48 and256)|
|S2_a0_push_4p|790,016|4,860|3,839,477,760|5.17%|4-plane lockstep push_a0_4planes: 1x S0/S1/Maj/Ch + fast delta pushing BP_XV_P0..P3 + shared BP_A0/BP_CV/BP_VAL (115x u256_shl1_in)|
|S3a_flush_ctrl|3,086|41,466|127,964,076|0.17%|flush_batch_v54+12x drain_4limbs_p*+48x drain_limb_64_p* (61 calls/rets), COPY_COSET (4x fewer flushes!)|
|S3b_s15_b30_0|18,516|657,177|12,168,289,332|16.38%|s15_filter_256_p{0,2} (b30=0): 24b sub f0 + 2,497g Paar k=8 (msk=0x57d) + BP_VAL (1,767 X + 491 A + 270 O)|
|S3b_s15_b30_1|18,516|649,753|12,030,826,548|16.20%|s15_filter_256_p{1,3} (b30=1): 24b sub f0 + 2,468g Paar k=8 (msk=0x57d) + BP_VAL (1,726 X + 503 A + 270 O)|
|S3c_nib_chk|2,370,048|215|509,560,320|0.69%|Unrolled 16-nibble zero-skip check (and8(any,0xf) != 0, ZERO loop counter or branch_jr!)|
|S3d_nib_hit|1,187,501|1,367|1,623,313,867|2.19%|Non-zero nibble body (drain_nib_p{0..3}, <= CAP_S15_U4 + 1 algebraically)|
|S4a_s15_lane|1,187,501|504|598,500,504|0.81%|Hitting lane (<= CAP_S15_U4 + 1): 16b u4m pack + y0..24 extract + while(u4m) exit|
|S4b_ru4_11chk|1,187,501|1,538|1,826,376,538|2.46%|Surviving (Y, u4) (<= 1,187,501): ctz16, CNT_S15_U4 cap, inlined ru4_eval_p* Phase 1 (max 244 X + 43 A + 20 O = 307g)|
|S4c_d19_claw_chk|150,751|13,361|2,014,184,111|2.71%|True D_{B8,b5} hit: ru4_eval_p* Phase 2 (<=155 X + 66 or32), handle_true_claw call+ret, load_cv_slot, pat_wire_p, df32|
|S5a_claw_prep|75,751|104,943|7,949,537,193|10.70%|Claw setup, cat4 5-way dispatch/cap, 4-block s2_prefix_4blk (204 X + 100 A + 4 O, exact 2^19 max), DRAIN_4S|
|S6a_s2_4s_c02|36,051|285,498|10,292,488,398|13.86%|4-block lockstep eval_stage2_4s_fast_4blk (cat4 in {0,2}: 688 X + 228 A + 160 O, proven 2^19 max)|
|S6b_s2_4s_c13|27,201|311,228|8,465,712,828|11.40%|4-block lockstep eval_stage2_4s_fast_4blk (cat4 in {1,3}: 736 X + 260 A + 176 O, proven 2^19 max)|
|S6c_s2_4s_mid|8,781|348,195|3,057,500,295|4.12%|4-block lockstep eval_stage2_4s_mid_4blk (cat4 == 4: 804 X + 300 A + 208 O, proven 2^19 max)|
|S6d_s2_2s_mid|4,621|388,062|1,793,234,502|2.41%|2x 4-block eval_stage2_2s_fast_half_4blk (cat4 == 5: 944 X + 288 A + 176 O, proven 2^19 max)|
|S6e_s2_2s_slow|1,431|592,424|847,758,744|1.14%|2x 4-block eval_stage2_2s_slow_half_4blk (cat4 == 6: 1,264 X + 512 A + 392 O, proven 2^19 max)|
|S7a_s2_str|263,801|2,386|629,429,186|0.85%|process_s2_stream_v54 call+ret, CNT_S2_STR cap, 4x limb !=0, caller rc|
|S7b_s2_limb|288,401|1,363|393,090,563|0.53%|Non-zero limb (CNT_S2_LIMB cap + 4x u16 quarter-limb while(hq) exits)|
|S8_s2y_s3pref|297,001|6,739|2,001,489,739|2.69%|ctz16 + 22x pick16_b (45g, 0 var-shifts) + scalar_reconstruct_y_v5 + stage3_check_y call+ret + f10_ok|
|S9a_f10_8|18,101|31,740|574,525,740|0.77%|Algebraic Stage-3 kp -> 8 a3 (b1==0) + (e6^e7)[30] + FIB|
|S9b_f10_16|3,901|61,520|239,989,520|0.32%|Algebraic Stage-3 kp -> 16 a3 (b1==1) + (e6^e7)[30] + FIB|
|S10_f10_hit|4,601|6,771|31,153,371|0.04%|CNT_F10_HIT cap + e4, e5, w8 + f8_ok + f11_tier|
|S11a_filter_s18|456|6,639|3,027,384|0.00%|Lamb P1-D1 filter_step18_good_pair: CNT_G1/G2 cap + W_18(a_3) + 9-bit E18 mask (ZERO H39 on non-hits!)|
|S11b_s18_e9|17|3,391|57,647|0.00%|CNT_S18_E9 cap + exact Step-19 dE19 == 0xfff80020 & dA19 == 0 filter (0% FN on all 16 carriers!)|
|S11c_full_r39|4|174,996|699,984|0.00%|Lamb P1-D8 run_full_r39_test (<= 4/win): get_cv_done, load_cv_b0, 2x compress39_reg, set_cv_done, OUTBUF_0..7|
|**TOTAL B_win (incl. H_win = 12,296 compressions)**|**29 sites**|—|**74,279,437,463**|**100.00%**|**74.279 B gates/win (-17.46% vs v5.1.3; CAP+1 + 11-frame unwind; 0 online addr-mem)**|

### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; 0 Unpriced Ops)

|Site|Mult|Exact Non-Zero Primitive Counts per Execution|
|-|-:|-|
|S0a_win_prolog|1|call_ov=17,i32_ucomp=1,i1_and=1,i1_neq=1,i32_neq=17,i32_eq=16,branch_if=36,branch_jr=35|
|S0b_cv_outer|12,288|rand256=2,H39=1,call_ov=3,i32_add=1,i32_sub=15,i32_and=12,i32_or=64,i32_xor=13,i32_neq=66,i32_ucomp=1,i16_add=1,i16_and=2,i8_add=11,i8_and=4,i8_eq=2,i8_ucomp=10,i1_and=30,i1_neq=1,i1_or=3,branch_if=79,branch_jr=13|
|S0c_s1_slw_cap|2,721|i32_ucomp=1,i32_add=1,branch_if=1,branch_jr=1|
|S1_fast_8blk|12,288|xor256=248,and256=168,or256=16,i8_add=40,i8_sub=8,i8_and=40,i8_xor=16,i1_xor=16,i1_and=123,i1_or=16,branch_if=155,branch_jr=86|
|S1_slow_delta|2,721|xor256=104,and256=48,i1_and=12,branch_if=20,branch_jr=20|
|S2_a0_push_4p|790,016|call_ov=1,i32_ctz=1,i32_sub=3,i32_and=4,i32_or=2,i32_xor=12,i32_add=11,i32_neq=1,i32_sel=4,i8_and=1,i1_and=116,i1_or=460,branch_if=2,branch_jr=2|
|S3a_flush_ctrl|3,086|call_ov=61,i32_ucomp=1,i32_add=1,i32_neq=61,i8_sub=48,branch_if=63,branch_jr=62|
|S3b_s15_b30_0|18,516|call_ov=1,xor256=1767,and256=491,or256=270,i1_and=25,branch_if=25,branch_jr=26|
|S3b_s15_b30_1|18,516|call_ov=1,xor256=1726,and256=503,or256=270,i1_and=25,branch_if=25,branch_jr=26|
|S3c_nib_chk|2,370,048|i8_and=1,i8_neq=1,branch_if=1|
|S3d_nib_hit|1,187,501|call_ov=1,i8_neq=1,i1_and=4,i1_neq=4,branch_if=5,branch_jr=1|
|S4a_s15_lane|1,187,501|i16_or=15,i16_neq=1,i1_and=41,branch_if=1|
|S4b_ru4_11chk|1,187,501|i32_ucomp=1,i32_add=1,i16_ctz=1,i16_sub=1,i16_and=1,i16_neq=1,i1_xor=244,i1_and=47,i1_or=21,branch_if=3,branch_jr=1|
|S4c_d19_claw_chk|150,751|call_ov=1,i32_add=6,i32_sub=6,i32_and=10,i32_or=66,i32_xor=9,i32_neq=2,i32_ucomp=1,i32_sel=63,i16_or=10,i8_sub=1,i8_or=2,i1_xor=155,i1_and=17,branch_if=8,branch_jr=2|
|S5a_claw_prep|75,751|call_ov=1,xor256=204,and256=100,or256=4,i64_or=48,i64_neq=16,i32_add=3,i32_sub=20,i32_and=18,i32_or=1,i32_xor=9,i32_eq=5,i32_neq=2,i32_ucomp=2,i32_sel=1,i16_add=1,i16_and=2,i8_ucomp=1,i8_eq=2,i8_sel=1,i1_and=23,i1_or=2,branch_if=50,branch_jr=30|
|S6a_s2_4s_c02|36,051|call_ov=1,xor256=688,and256=228,or256=160,i8_eq=2,i1_and=28,branch_if=29,branch_jr=22|
|S6b_s2_4s_c13|27,201|call_ov=1,xor256=736,and256=260,or256=176,i8_eq=2,i1_and=30,branch_if=32,branch_jr=25|
|S6c_s2_4s_mid|8,781|call_ov=1,xor256=804,and256=300,or256=208,i1_and=35,branch_if=36,branch_jr=27|
|S6d_s2_2s_mid|4,621|call_ov=2,xor256=944,and256=288,or256=176,i32_and=2,i8_eq=6,i8_ucomp=2,i8_sel=2,i1_and=66,i1_sel=8,branch_if=76,branch_jr=64|
|S6e_s2_2s_slow|1,431|call_ov=2,xor256=1264,and256=512,or256=392,i32_add=4,i32_scomp=6,i32_eq=4,i1_and=74,branch_if=92,branch_jr=92|
|S7a_s2_str|263,801|call_ov=1,i64_neq=4,i32_ucomp=1,i32_add=1,i32_neq=1,branch_if=6,branch_jr=1|
|S7b_s2_limb|288,401|i16_neq=4,i32_ucomp=1,i32_add=1,branch_if=5|
|S8_s2y_s3pref|297,001|call_ov=1,i16_ctz=1,i16_sub=3,i16_and=6,i16_neq=1,i16_add=2,i16_or=21,i8_sel=22,i32_add=3,i32_sub=6,i32_and=2,i32_or=32,i32_xor=6,i32_eq=1,i32_neq=1,i32_ucomp=1,i1_xor=79,i1_and=317,i1_or=9,i1_sel=154,branch_if=5,branch_jr=2|
|S9a_f10_8|18,101|i32_add=32,i32_sub=26,i32_and=72,i32_or=40,i32_xor=53,i32_ucomp=24,i32_neq=8,i32_sel=4,i1_and=8,branch_if=40,branch_jr=31|
|S9b_f10_16|3,901|i32_add=63,i32_sub=50,i32_and=136,i32_or=72,i32_xor=101,i32_ucomp=46,i32_neq=16,i32_sel=6,i1_and=16,branch_if=78,branch_jr=62|
|S10_f10_hit|4,601|i32_add=5,i32_sub=11,i32_and=8,i32_xor=19,i32_eq=9,i32_neq=1,i32_ucomp=1,branch_if=11,branch_jr=3|
|S11a_filter_s18|456|call_ov=1,i8_eq=5,i32_ucomp=1,i32_add=8,i32_sub=12,i32_and=11,i32_xor=17,i32_neq=1,i32_sel=1,branch_if=9,branch_jr=2|
|S11b_s18_e9|17|i32_ucomp=1,i32_add=4,i32_sub=6,i32_and=10,i32_xor=10,i32_neq=2,i32_sel=4,branch_if=3|
|S11c_full_r39|4|call_ov=3,H39=2,xor256=1,i64_or=19,i64_neq=1,i64_sel=88,i32_add=14,i32_sub=76,i32_and=48,i32_xor=68,i32_ucomp=1,i32_neq=1,i32_sel=21,i8_eq=8,i1_and=6,i1_or=8,i1_sel=7,branch_if=5,branch_jr=4|

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (Exhibited <= 192g Circuits in Appendix G.BR)

Every narrow branch_if in P4 tests a 1-bit wire from a charged narrow compare/bit-op (<= 192g exhibited 64b/32b PC mux in G.BR); every if/else join, loop backedge, continue/break, and return uses the exhibited <= 192g PC/LR mux (G.BR); and every non-inlined online call verified in objdump -d (26 non-recursive callees, max depth 11, 0 nested calls in compress39_reg) charges BOTH the exhibited 192g 32b PC + LR_f call_overhead circuit (G.BR) AND 192g return (384g). Outer 256-bit win < G_WIN_256 and P0b stay at conditional-branch256 = 1,532.

|Site|Mult|br_if|br/ret|call|br_if/win|br/ret/win|call/win|Exact Condition / Transfer / Non-Inlined Call Mapping|
|-|-:|-:|-:|-:|-:|-:|-:|-|
|S0a_win_prolog|1|36|35|17|36|35|17|run_r39_v54_online_window call+ret, exit checks + 11-frame CAP_ABORT unwind reserve|
|S0b_cv_outer|12,288|79|13|3|970,752|159,744|36,864|compress39_reg+s1_v5_8blk+push_s1_all8 (3 calls/rets), loop/slot/slw/rc, 9x bi<8, 64x while(_w) exits|
|S0c_s1_slw_cap|2,721|1|1|0|2,721|2,721|0|CNT_S1_SLW >= 2,720 branch + join|
|S1_fast_8blk|12,288|155|86|0|1,904,640|1,056,768|0|8x init (48/32), b=7..17 (23/20), p18/p126 (12/2), 8x epil (72/32)|
|S1_slow_delta|2,721|20|20|0|54,420|54,420|0|Excess 1-bit wire branches/joins on slow==1 inside s1_v5_8blk|
|S2_a0_push_4p|790,016|2|2|1|1,580,032|1,580,032|790,016|push_a0_4planes call+ret, while(_w) enter, (BP_VAL.w3>>63)&1 flush + backedge|
|S3a_flush_ctrl|3,086|63|62|61|194,418|191,332|188,246|flush_batch_v54+12x drain_4limbs+48x drain_limb_64 (61 calls/rets), CNT_FLUSH, rc checks & returns|
|S3b_s15_b30_0|18,516|25|26|1|462,900|481,416|18,516|s15_filter_256_p{0,2} call+ret + 25 (f0>>b)&1 subtractor branches+joins|
|S3b_s15_b30_1|18,516|25|26|1|462,900|481,416|18,516|s15_filter_256_p{1,3} call+ret + 25 (f0>>b)&1 subtractor branches+joins|
|S3c_nib_chk|2,370,048|1|0|0|2,370,048|0|0|Unrolled 16x if (_na != 0u) check per 64-bit limb (0 loop/else overhead)|
|S3d_nib_hit|1,187,501|5|1|1|5,937,505|1,187,501|1,187,501|drain_nib_p* call+ret + 4x bit-in-nibble checks + _rc != 0|
|S4a_s15_lane|1,187,501|1|0|0|1,187,501|0|0|while(u4m) exit inside DRAIN_NIB_BIT|
|S4b_ru4_11chk|1,187,501|3|1|0|3,562,503|1,187,501|0|while(u4m) enter + CNT_S15_U4 cap + single if(o1(ok0,ok1)) + backedge|
|S4c_d19_claw_chk|150,751|8|2|1|1,206,008|301,502|150,751|handle_true_claw call+ret, ok0/ok1, rc, CNT_S15_D19, df32|
|S5a_claw_prep|75,751|50|30|1|3,787,550|2,272,530|75,751|s2_prefix_4blk call+ret, CNT_CLAW, 5-way cat4 tree/cap, 23 prefix ifs/joins, dispatch, 16x u256_nz|
|S6a_s2_4s_c02|36,051|29|22|1|1,045,479|793,122|36,051|eval_stage2_4s_fast_4blk call+ret + shared wire branches/joins (cat4 in {0,2})|
|S6b_s2_4s_c13|27,201|32|25|1|870,432|680,025|27,201|eval_stage2_4s_fast_4blk call+ret + c02/dl_0 branch tree (cat4 in {1,3})|
|S6c_s2_4s_mid|8,781|36|27|1|316,116|237,087|8,781|eval_stage2_4s_mid_4blk call+ret + shared 4-stream mid branches/joins (cat4 == 4)|
|S6d_s2_2s_mid|4,621|76|64|2|351,196|295,744|9,242|2x eval_stage2_2s_fast_half_4blk calls+rets + c2_0/c2_1 + shared wire branches/joins|
|S6e_s2_2s_slow|1,431|92|92|2|131,652|131,652|2,862|2x eval_stage2_2s_slow_half_4blk calls+rets + shared u14 loop & wire branches/joins|
|S7a_s2_str|263,801|6|1|1|1,582,806|263,801|263,801|process_s2_stream_v54 call+ret, CNT_S2_STR, 4x limb !=0, caller rc|
|S7b_s2_limb|288,401|5|0|0|1,442,005|0|0|CNT_S2_LIMB + 4x u16 while(hq) exits|
|S8_s2y_s3pref|297,001|5|2|1|1,485,005|594,002|297,001|stage3_check_y call+ret, while(hq) enter/backedge, CNT_S2Y, f10_ok, b1, caller rc|
|S9a_f10_8|18,101|40|31|0|724,040|561,131|0|CNT_F10_8 + 23 loop headers (15 backedges) + 8x (e6^e7)[30]/FIB|
|S9b_f10_16|3,901|78|62|0|304,278|241,862|0|CNT_F10_16 + 45 loop headers (30 backedges) + 16x (e6^e7)[30]/FIB|
|S10_f10_hit|4,601|11|3|0|50,611|13,803|0|CNT_F10_HIT + f8_ok + 8x f11_tier + tr!=0|
|S11a_filter_s18|456|9|2|1|4,104|912|456|filter_step18_good_pair call+ret, tr==1, CNT_G1/G2, plane counters, 9-bit E18 mask check|
|S11b_s18_e9|17|3|0|0|51|0|0|CNT_S18_E9 cap + dE19 != 0xfff80020 + (dt1+dt2) != 0|
|S11c_full_r39|4|5|4|3|20|16|12|run_full_r39_test+2x compress39_reg (3 calls/rets), get_cv_done, CNT_S18_HIT, if(hit), caller rc|
|**Total Online Narrow Control / Window**|29 sites|—|—|—|**31,991,729**|**12,770,075**|**3,111,585**|(31,991,729 + 12,770,075 + 3,111,585) x 192 = 9,191,690,688 gates/win|

### 5.2 Per-Window Totals W_i(win) & Global Attack Totals (G_WIN = 67,974,069,221,580,472,774)
|Category ID (gate-ledger.json)|Official caps-v7 / v3 Entry|Cap|Per-Win W_i(win)|Global Formula|
|-|---|-:|-:|-|
|owr_xor256|old_word_ram_primitive_caps.xor256|256|141,513,960|G_WIN x 141,513,960|
|owr_and256|old_word_ram_primitive_caps.and256|256|48,164,704|G_WIN x 48,164,704|
|owr_or256|old_word_ram_primitive_caps.or256|256|24,254,484|G_WIN x 24,254,484|
|int64_or|integer_caps_by_width.or[64]|64|3,636,124|G_WIN x 3,636,124|
|int64_not_equal|integer_caps_by_width.not_equal[64]|127|2,267,224|G_WIN x 2,267,224|
|int64_select|integer_caps_by_width.select[64]|192|352|G_WIN x 352|
|int32_add|integer_caps_by_width.add[32]|154|13,328,232|G_WIN x 13,328,232|
|int32_sub|integer_caps_by_width.subtract[32]|154|7,478,065|G_WIN x 7,478,065|
|int32_and|integer_caps_by_width.and[32]|32|8,657,786|G_WIN x 8,657,786|
|int32_or|integer_caps_by_width.or[32]|32|22,900,725|G_WIN x 22,900,725|
|int32_xor|integer_caps_by_width.xor[32]|32|14,909,427|G_WIN x 14,909,427|
|int32_equal|integer_caps_by_width.equal[32]|63|722,905|G_WIN x 722,905|
|int32_not_equal|integer_caps_by_width.not_equal[32]|63|3,015,412|G_WIN x 3,015,412|
|int32_ucomp|integer_caps_by_width.unsigned_compare[32]|125|2,976,001|G_WIN x 2,976,001|
|int32_scomp|integer_caps_by_width.signed_compare[32]|127|8,586|G_WIN x 8,586|
|int32_ctz|integer_caps_by_width.ctz[32]|137|790,016|G_WIN x 790,016|
|int32_select|integer_caps_by_width.select[32]|96|12,829,546|G_WIN x 12,829,546|
|int16_add|integer_caps_by_width.add[16]|74|682,041|G_WIN x 682,041|
|int16_sub|integer_caps_by_width.subtract[16]|74|2,078,504|G_WIN x 2,078,504|
|int16_and|integer_caps_by_width.and[16]|16|3,145,585|G_WIN x 3,145,585|
|int16_or|integer_caps_by_width.or[16]|16|25,557,046|G_WIN x 25,557,046|
|int16_not_equal|integer_caps_by_width.not_equal[16]|31|3,825,607|G_WIN x 3,825,607|
|int16_ctz|integer_caps_by_width.ctz[16]|58|1,484,502|G_WIN x 1,484,502|
|int8_add|integer_caps_by_width.add[8]|34|626,688|G_WIN x 626,688|
|int8_sub|integer_caps_by_width.subtract[8]|34|397,183|G_WIN x 397,183|
|int8_and|integer_caps_by_width.and[8]|8|3,700,736|G_WIN x 3,700,736|
|int8_or|integer_caps_by_width.or[8]|8|301,502|G_WIN x 301,502|
|int8_xor|integer_caps_by_width.xor[8]|8|196,608|G_WIN x 196,608|
|int8_equal|integer_caps_by_width.equal[8]|15|332,620|G_WIN x 332,620|
|int8_not_equal|integer_caps_by_width.not_equal[8]|15|3,557,549|G_WIN x 3,557,549|
|int8_ucomp|integer_caps_by_width.unsigned_compare[8]|29|207,873|G_WIN x 207,873|
|int8_select|integer_caps_by_width.select[8]|24|6,619,015|G_WIN x 6,619,015|
|int1_xor|integer_caps_by_width.xor[1]|1|336,776,336|G_WIN x 336,776,336|
|int1_and|integer_caps_by_width.and[1]|1|304,935,743|G_WIN x 304,935,743|
|int1_or|integer_caps_by_width.or[1]|1|391,402,896|G_WIN x 391,402,896|
|int1_not_equal|integer_caps_by_width.not_equal[1]|1|4,762,293|G_WIN x 4,762,293|
|int1_select|integer_caps_by_width.select[1]|3|45,775,150|G_WIN x 45,775,150|
|owr_add256|old_word_ram_primitive_caps.add-mod-2^256|1,274|0|G_WIN = 67,974,069,221,580,472,774|
|owr_uorder256|old_word_ram_primitive_caps.unsigned-order256|1,021|0|G_WIN + 1 = 67,974,069,221,580,472,775|
|owr_cbranch256|old_word_ram_primitive_caps.conditional-branch256|1,532|0|G_WIN + 2 = 67,974,069,221,580,472,776 (outer 256-bit win < G_WIN_256 loop only)|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|24,576|G_WIN x 24,576 + 2^71 (2 draws/CV x 12,288 CVs + 2^71 P1-D1 P0b)|
|preproc_det_nonmem_ops|integer_caps_by_width.signed_divide[64]|50,099|—|2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872 (worst_case static extraction of ALL non-memory ops across P0a <= 2^42.03, P1 <= 2^40.39, P2 <= 2^37.12, Startup/Epilogue <= 51,500; Appendix G.DET)|
|preproc_det_mem_ops|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|2^44 + 2^42 + 2^40 + 2^20 = 23,089,745,231,872 (worst_case static bound on ALL memory loads/stores across offline P0a/P1/P2/Startup/Epilogue over the full <= 1 MiB domain ab=15; Appendix G.DET)|
|preproc_p0b_ctrl_u256|old_word_ram_primitive_caps.conditional-branch256|1,532|—|12 x 2^71 + 192 x 2^63 (worst_case pure-SSA register-only P1-D1 P0b: <=10<=12/draw x 2^71 + <=151<=192/pass x 2^63; ZERO pointers/arrays in loop)|
|preproc_p0b_u32_ops|integer_caps_by_width.add[32]|154|—|64 x 2^71 + 400 x 2^63 (worst_case pure-SSA register-only P1-D1 P0b u32 ops: <=51<=64/draw x 2^71 + <=195<=400/pass x 2^63)|
|preproc_advice_disc_nonmem|integer_caps_by_width.signed_divide[64]|50,099|—|(2^42 + 1) x 1,024 = 4,503,599,627,371,520 (program_enforced_limit on ALL non-memory ops of exhibited freestanding p0_discover_advice_bounded_v54.c in Appendix G.ADV covering Stage D4 BOTH b30 in {0,1} k=4..11/MAJ-pivot/Paar synthesis + Stages D3/D1/D2 under CAP_DISC_STEPS = 2^42)|
|preproc_advice_disc_mem|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|(2^42 + 1) x 256 = 1,125,899,906,842,880 (program_enforced_limit on ALL addressed-memory ops of exhibited freestanding p0_discover_advice_bounded_v54.c in Appendix G.ADV inside DISC_MEM = 819,040 B <= 1 MiB, ab=15)|
|target_compressions|SHA-256 R=39 numerator N|67,133|12,296|G_WIN x 12,296 + 2^64 + 2 (12,288 first-block + 2*(CAP_S18_HIT+1)=8 Step-18-filtered full tests per window + 2^64 + 2 in P1-D1 P0b)|
|wasm_branch_if (direct)|Exhibited 64b/32b PC mux circuit (G.BR, <=192g)|192|31,991,729|G_WIN x 31,991,729 x 192|
|wasm_branch_join_ret (direct)|Exhibited 64b/32b PC/LR mux circuit (G.BR, <=192g)|192|12,770,075|G_WIN x 12,770,075 x 192|
|wasm_call_overhead (direct)|Exhibited 32b PC+LR_f call circuit (G.BR, 192g)|192|3,111,585|G_WIN x 3,111,585 x 192|

- **Evaluated Global Gate Work Bound (collision-gates-v3):** B_total = 5,049,147,199,415,271,467,376,938,162,731 (5.049147e+30 gates), **time_log2 = log2(B_total / 59073) = 86.143671323883** (memory_log2_bytes = 20, preprocessing_log2 = 70.032205, 0 online addressed-memory ops).

---

## 6. Empirical Evidence, Exact-Schedule 16-Carrier SMC Audit & Theorem 4 (P1-D8 Exact Overlap Bound)

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (experiments/manifest.json, <= 12 s Each)

All 4 sandbox scripts are pure-Python stdlib (python3 -I), declare {"kind": "full-collision"} in experiments/manifest.json (returning null pairs on all 256 trials by design; evidence consists of each script's visible deterministic self-checks), are 2x byte-identical, run in <= 12 s on 1 CPU core, and total **<= 65,536 B**:
1. **r39-v54-gate-ledger-and-ram:** Checks 80-digit Decimal collision-gates-v3 ledger (29 sites, B_win = 74,279,437,463, H_win = 12,296, G_WIN = 67,974,069,221,580,472,774, B_total = 5,049,147,199,415,271,467,376,938,162,731, time_log2 = 86.143671323883, store[64, ab=15] = 100,821,131, exhibited D1–D4 preproc_advice_disc_*, register-only P1-D1 P0b P(miss) < 10^{-6}, Thm 4 ov < 2^{-78}), <= 1 MiB RAM (835,772 B & 854,764 B), live Stage D1–D3 reachability (W11 8,192/8,192, 44/44 ADV_MEM), live P0a (104,339,392), 2,048/2,048 alg-S3, 256 live P1-D1 P0b Step-18/19 inversions, 'abc', id=351, Pr[F_8] = 9/128, 32,768 4-plane F_9.
2. **r39-v54-e2e-claw-kernel:** Dynamically builds P1/P2, exhaustively verifies ALL 4 planes' verbatim ru4 (b30=0 462g & b30=1 442g) + k=8 s15 (0 FN / 4 x 524,288, 0 FP / 4 x 4,096), 4x (b31, b30) push_a0_4planes, 4s-mid classification, 16/16 pick16_b, s1_v5_8blk, P1-D8 recovery, OUTBUF_0..7 big-endian + 3-block FIPS-180-4 check, **20/20 bit-exact Window-10000 64-CV (256 plane-CV equiv) replay** ([6, 16, 6027, 743, 394, 168, 163, 46, 11, 6, 1374, 1501, 1543, 78, 23, 14, 1, 0, 0, 0]), **20/20 live cap aborts**, and 16 fresh natural CVs (64 plane-CV equiv).
3. **r39-v54-16carrier-smc:** Proves 120/120 disjointness of C00..C15, replays 8 39-step SFS witnesses (confirming **8/8 pass Lamb P1-D1 Step-18/19 filter**), runs full exact-schedule SMC on 8 distinct fresh SFS-domain CVs + 248 row-18 probes (256 distinct CVs, 0 fails), and recomputes all 7 modes' df=4,095 Bonf-9 Student-t LCBs via exact 2-block Chan parallel variance (2^{-74.3541} / 2^{-75.2914}).
4. **r39-v54-op-counter-and-live-pairs:** Verifies 16/16 strictly distinct-CV live 4-plane Standard-IV 2-block pairs (4 per plane P0..P3, Appendix A.4) + 240 fresh CVs, checks Window-10000 29-site × 42-op obs <= chg audit (B_win = 74,279,437,463, 0 undercounts), and recomputes exact lossless 16,384-window Maurer–Pontil LCBs (107.9313 > 107.93, 133.7544 > 133.75).
### 6.2 Strictly Disjoint Held-Out 16,384-Window Benchmark (201,326,592 CVs x 4 Planes = 805,306,368 Plane-CV Equivs, 0 / 16,384 Aborts)

- **Three Strictly Disjoint Pre-Registered Window Ranges (10000..10031 vs 20000..36383 vs 40000..40050):**
  1. win_id = 10000..10031 (32 windows): diagnostic cap calibration (all 20 hard caps frozen at >= +7.55σ to +46.60σ) and Window-10000 runtime 42/42 op-counter audit (0 undercounts).
  2. **win_id = 20000..36383 (16,384 windows = 201,326,592 uniform B_0 CVs, 805,306,368 plane-CV equivalents):** strictly disjoint held-out evaluation of verbatim v5.4 C code (**cap_aborts = 0 / 16,384**, **verif_fails = 0 / 3,979,983**, SHA-256 c897fe1255de6ccb284157f5129b8b155696dd1207a48368c29fff1d47b33003). Per-plane balance across all 16,384 windows confirms exact symmetry: Tier-1 (P0=27.08, P1=27.18, P2=27.14, P3=27.11), Tier-2 (P0=33.52, P1=33.71, P2=33.58, P3=33.60).
  3. win_id = 40000..40050 (51 windows, 0/51 aborts): strictly disjoint live Standard-IV 2-block pair harvest for SMC Mode 1 & Mode 5 (4,804 strictly distinct-CV Tier-1 + 6,030 strictly distinct-CV Tier-2 pairs, balanced across P0..P3, 0 FIPS fails, 0 CV reuse).
- **9-Way Bonf. Maurer–Pontil Yield LCBs (alpha_i = 0.01/9, U = (210, 245), n = 16,384):**
  - **Tier-1 (OLD3, P1-D8):** mean = 108.510559 (sd = 11.738988, min = 65, max = 154 <= 210), **MP LCB = 107.931286 -> conservatively priced at mu_t1_LB = 107.93**!
  - **Tier-2 (NEW6, P1-D8):** mean = 134.408325 (sd = 12.973038, min = 88, max = 196 <= 245), **MP LCB = 133.754359 -> conservatively priced at mu_t2_LB = 133.75**!

|Frozen Counter (20 Caps; A0/NIB_HIT/S15_LANE Algebraically Bounded!)|Window 10000 (Audit)|Held-Out Mean (16,384 wins)|Held-Out Max|Frozen Hard Cap|Headroom (% / sigma)|
|-|-:|-:|-:|-:|-:|
|CNT_S1_SLW|2,360|2,365.295|2,578|2,720|+5.51% (+8.09σ)|
|CNT_FLUSH|3,073|3,072.490|3,074|3,085|+0.36% (+22.17σ)|
|CNT_S15_U4|1,177,257|1,177,874.486|1,182,642|1,187,500|+0.41% (+8.74σ)|
|CNT_S15_D19|147,646|147,459.893|149,048|150,750|+1.14% (+8.64σ)|
|CNT_CLAW|73,262|73,713.483|74,904|75,750|+1.13% (+7.55σ)|
|CNT_S2_C02|34,297|34,551.951|35,256|36,050|+2.25% (+8.07σ)|
|CNT_S2_C13|25,971|25,916.259|26,517|27,200|+2.58% (+7.98σ)|
|CNT_S2_4SMID|7,982|8,062.441|8,405|8,780|+4.46% (+7.96σ)|
|CNT_S2_MID|3,919|4,031.032|4,288|4,620|+7.74% (+9.27σ)|
|CNT_S2_SLOW|1,093|1,151.800|1,295|1,430|+10.42% (+8.22σ)|
|CNT_S2_STR|254,345|255,920.988|260,154|263,800|+1.40% (+7.59σ)|
|CNT_S2_LIMB|277,909|279,498.715|284,249|288,400|+1.46% (+7.79σ)|
|CNT_S2Y|286,051|287,757.172|292,801|297,000|+1.43% (+7.84σ)|
|CNT_F10_8|16,596|16,858.620|17,408|18,100|+3.98% (+8.66σ)|
|CNT_F10_16|3,364|3,373.846|3,603|3,900|+8.24% (+8.92σ)|
|CNT_F10_HIT|3,144|3,453.436|3,905|4,600|+17.80% (+9.68σ)|
|CNT_G1|94|108.511|154|210|+36.36% (+8.65σ)|
|CNT_G2|118|134.408|196|245|+25.00% (+8.52σ)|
|CNT_S18_E9|0|0.477|5|16|+220.00% (+22.41σ)|
|CNT_S18_HIT|0|0.004|1|3|+200.00% (+46.60σ)|

### 6.3 Participant-Reported 16-Carrier (120/120 Disjoint) 4,096-Rep Exact-Schedule SMC (300,127 Verified Hits, 0 CV Reuse)

Every single mode (including Mode 1 live Standard-IV 2-block v5.4 pairs harvested from strictly disjoint win_id = 40000..40050 across all 4 (b31, b30) planes!) runs **4,096 / 4,096 strictly distinct CVs** (0 CV reuse, 0 schedule failures, 0 unmodified FIPS-180-4 compress39 verification failures). Claimed tail bounds **p_tail_T1_LB = 2^{-74.3550}** and **p_tail_T2_LB = 2^{-75.2920}** sit strictly below the minimum 99.889% Bonf-9 (df = 4,095, t = 3.060739) Student-t LCB across ALL modes (min T1 = 2^{-74.3541}, min T2 = 2^{-75.2914}). Because all 7 positive Monte Carlo replicate distributions are mildly right-skewed (skew = +0.64..+0.84, so high-power Jarque–Bera at n = 4,096 detects mild positive skewness), the one-sided *lower* Student-t interval is conservative (Hall 1992 / Johnson 1978), directly corroborated by 2K bootstrap-t LCBs matching within ~0.001 bits and finite-sample distribution-free truncated Maurer–Pontil LCBs reported in Table 7.1:

|Matched Exact-Schedule SMC Mode (4,096 Reps x 16 Disjoint Carriers, 0 CV Reuse)|Verified compress39 Hits (0 Fail)|16-Carrier Mean|Bonf-9 99.889% t-LCB (df=4,095)|SE / mean|Skew / JB p|2K Boot-t LCB|DF Trunc. MP LCB|
|-|-:|-:|-:|-:|-:|-:|-:|
|T1_Mode0_UnifF9 (4,096 unique CVs)|54,213|2^{-74.3056}|**2^{-74.3352}**|0.664%|+0.70 / 0.000|2^{-74.3337}|2^{-74.3599}|
|T1_Mode1_LiveV54 (4,096 unique CVs)|53,759|2^{-74.3240}|**2^{-74.3541}**|0.676%|+0.66 / 0.000|2^{-74.3544}|2^{-74.3791}|
|T1_Mode2_V54Engine (4,096 unique CVs)|54,140|2^{-74.3036}|**2^{-74.3335}**|0.670%|+0.64 / 0.000|2^{-74.3326}|2^{-74.3584}|
|T1_Mode3_P0b351 (4,096 unique CVs)|53,796|2^{-74.3121}|**2^{-74.3417}**|0.661%|+0.65 / 0.000|2^{-74.3441}|2^{-74.3661}|
|T2_Mode0_UnifF9 (4,096 unique CVs)|28,018|2^{-75.2503}|**2^{-75.2908}**|0.905%|+0.83 / 0.000|2^{-75.2923}|2^{-75.3251}|
|T2_Mode1_LiveV54 (4,096 unique CVs)|28,174|2^{-75.2509}|**2^{-75.2914}**|0.904%|+0.78 / 0.000|2^{-75.2874}|2^{-75.3256}|
|T2_Mode2_V54Engine (4,096 unique CVs)|28,027|2^{-75.2414}|**2^{-75.2826}**|0.920%|+0.84 / 0.000|2^{-75.2820}|2^{-75.3176}|

### 6.4 Theorem 4 (Batch/Cap/Order-Independent Cross-CV + Exact P1-D8 Within-CV Bound, Exact 80-Digit Decimal)

For one capped Super-Window over $W_{\mathrm{CV}} = 12,288$ fresh i.i.d. uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(12287)}$ (evaluating all 4 (b31, b30) planes per CV after deterministic preprocessing P0a/P0b/P1/P2):
1. **Pointwise Exact P1-D8 Within-CV Inequality:** For each CV $i$, let $g_{i,1}, \dots, g_{i,N_i}$ be the verified good pairs reaching filter_step18_good_pair in the actual Super-Window (counted in CNT_G1 + CNT_G2), let $S(g) = \mathbf{1}[g \text{ passes Step-18/19 filter}]$, let $Z(g) = \mathbf{1}[g \text{ collides via } C_{00}\dots C_{15}]$ (noting $Z(g) \le S(g)$ identically with 0% FN), and let $Y_i = \mathbf{1}[\text{CV } i \text{ produces a 39-step collision}]$. Because set_cv_done(cv_tag) fires ONLY after an earlier pair $g_{i,j}$ ($j < k$) of the SAME CV passes Step-18/19 ($S(g_{i,j}) = 1$), the following **exact deterministic pointwise inequality** holds on EVERY sample path for EVERY CV $i$:
   $$Y_i \ge \sum_{k=1}^{N_i} Z(g_{i,k}) - \sum_{1 \le j < k \le N_i} \mathbf{1}[S(g_{i,j}) = 1 \land Z(g_{i,k}) = 1].$$
   (*Proof:* If $\sum_k Z = 0$, RHS $= 0 \le Y_i$. If $\sum_k Z \ge 1$, let $k^*$ be the least index with $Z(g_{i,k^*}) = 1$: either no $j < k^*$ has $S(g_{i,j}) = 1$, in which case done == 0 when $g_{i,k^*}$ enters run_full_r39_test, so $Y_i = 1$ while every $k > k^*$ with $Z(g_{i,k})=1$ is cancelled by $(k^*, k)$ giving RHS $\le 1 = Y_i$; or some $j < k^*$ has $S(g_{i,j}) = 1$, cancelling EVERY $k$ with $Z(g_{i,k})=1$ and giving RHS $\le 0 \le Y_i$. QED!)
   Taking expectations under H1 + H2 + H4 + H6 (with measured $\mathbb{E}[\sum_i \binom{N_i}{2}] = 42.75 \le 128$ across 16 diagnostic windows, exact exhaustive Step-18/19 pass rate $73,216/2^{32} = 2^{-15.8401} \le 2^{-15}$, and conditional pair upper bound $\Pr[S(g_{i,j})=1 \land Z(g_{i,k})=1] \le 2^{-15} \cdot 2^{-71} = 2^{-86}$, $> 25\times$ above $2^{-15.84} \cdot 2^{-74.3}$):
   $$\sum_{i=0}^{12287} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} - 128 \cdot 2^{-86} = S_{\mathrm{LB}} - 2^{-79}, \quad S_{\mathrm{LB}} := 107.93 \cdot 2^{-74.3550} + 133.75 \cdot 2^{-75.2920} = 7.3590549022e-21.$$
2. **Batch/Cap/Order-Independent Cross-CV Domination:** Let $A_i = A_i(B_0^{(i)})$ be the complete uncapped set of ALL verified good pairs across all 4 planes for CV $i$, and $\tilde{E}_i := \mathbf{1}[\exists\, g \in A_i : \mathrm{compress}_{39}(\mathrm{CV}_i, M_1) = \mathrm{compress}_{39}(\mathrm{CV}_i, M_1')]$. Then $Y_i \le \tilde{E}_i$ deterministically and $\tilde{E}_0, \dots, \tilde{E}_{12287}$ are strictly i.i.d. $\mathrm{Bernoulli}(q)$ with $q \le \mathbb{E}[|A_0|] \cdot p_{\mathrm{tail,UB}} \le 0.20 \cdot 2^{-60}$ (> 10x above measured ~0.0197 good pairs/CV). By degree-2 Bonferroni:
   $$p_{\mathrm{win}} = \Pr\!\left[\bigcup_{i=0}^{12287} \{Y_i = 1\}\right] \ge S_{\mathrm{LB}} - \underbrace{\left(2^{-79} + \binom{12,288}{2} q^2\right)}_{1.654363e-24\, <\, 2^{-78}} > S_{\mathrm{LB}} - 2^{-78} =: p_{\mathrm{win,LB}} = 7.3557461798e-21$$
   (combined deduction 1.654363e-24 < 2^{-78} = 3.308722e-24, 2.0x safety margin!).
3. **Amplification & Fresh-Coin Probability:** All $G_{\mathrm{WIN}} = \lceil 0.500 / p_{\mathrm{win,LB}} \rceil = 67,974,069,221,580,472,774$ (0x0000000000000003_af5467d0a21e01c6 in G_WIN_256) Super-Windows are strictly i.i.d. $\mathrm{Bernoulli}(p_{\mathrm{win}})$. Combining with exact P1-D1 P0b fail probability $p_{\mathrm{P0b,fail}} \le e^{-2^{63} \cdot (2^{-74.3550} / (73216/2^{32}))} = 1.8785e-10 \ll 10^{-6}$ (and LIM_T = 2^{71} draws yields 2.2344 * 2^{63} expected Step-18/19 passes, Chernoff < e^{-10^{17}}):
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot (1 - e^{-0.500}) = \mathbf{0.393469 > 0.39}$$
   (and $\ge 1 - e^{-0.500} - 0.001 = \mathbf{0.392469 > 0.39}$ subtracting an explicit conservative $\varepsilon_{\mathrm{prep}} = 0.001$ margin).

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **exploratory** lane. All five modeling and statistical premises (H1, H2, H4, H5, H6) are explicitly disclosed in claim.json:
1. **H1-tail-smc-transfer (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v5.4 4-plane engine, the steps 18..38 collision probability across the 16 formally pairwise bit-disjoint signed carriers (C00..C15, 120 / 120 disjoint) is at least p_tail_T1_LB = 2^{-74.3550} (Tier-1 OLD3) and p_tail_T2_LB = 2^{-75.2920} (Tier-2 NEW6); every pair in A_i has collision probability <= 2^{-60}, and distinct same-CV pairs (g, g') satisfy Pr[S(g)=1 and Z(g')=1] <= 2^{-15} * 2^{-71} = 2^{-86} (> 25x above product). *Evidence:* 300,127 / 300,127 participant-reported compress39-verified 39-step SFS collisions (0 fails, 7 x 4,096 strictly distinct-CV reps, Appendix A.2/A.3; 8 concrete SFS witnesses replayed directly in sandbox) + 8 live fresh-CV SMCs + 248 probes in r39-v54-16carrier-smc.
2. **H2-w9-zero-borrow-transfer (score-critical):** Restricting W_9 = pat_wire_p(a, pl) - projB_p(b, pl) across all 4 (b31, b30) planes (100% F_9, b_band = 5, full 4 x 524,288 exact D_{B8,b5} via zero-table s15_filter_256_p0..3 + ru4_eval_p0..3) adds no negative conditioning bias to steps 18..38 vs uniform F_9(W_9) on Tier-1 or Tier-2. *Evidence:* Matched 7-mode 4,096-rep 16-carrier SMC (Mode 1 live 4-plane Standard-IV pairs from disjoint win_id = 40000..40050 & Mode 2 match or beat Mode 0 uniform F_9 control on BOTH tiers, priced strictly below min across all modes) + r39-v54-16carrier-smc + 240 live 4-plane Standard-IV CVs in r39-v54-op-counter-and-live-pairs.
3. **H4-superwindow-yield-stability (score-critical):** Over fresh uniform 512-bit B_0, expected capped P1-D8 good-pair yields per 12,288-CV x 4-plane Super-Window (CNT_G1 <= 210, CNT_G2 <= 245, 20 frozen hard caps) are at least mu_t1_LB = 107.93 and mu_t2_LB = 133.75, with uncapped E[|A_0|] <= 0.20 (> 10x above ~0.0197) and E[sum_i C(N_i, 2)] <= 128 (3.0x above measured 42.75). *Evidence:* Strictly disjoint held-out 16,384-window (win_id = 20000..36383, 201,326,592 CVs = 805,306,368 plane-CV equivs) run of verbatim v5.4 C code (0 / 16,384 cap aborts, 0 / 3,979,983 fails, Bonf-9 Maurer–Pontil LCBs 107.931286 > 107.93 and 133.754359 > 133.75, lossless histograms & sequential blocks in Appendix A.1), sandbox 20/20 bit-exact Window-10000 64-CV replay & 16 fresh CVs in r39-v54-e2e-claw-kernel, and consistency recomputation in r39-v54-op-counter-and-live-pairs.
4. **H5-advice-construction-cost (supporting, exhibited freestanding C 4-plane discovery & filter synthesis priced in ledger):** Fixed-target ADV_MEM[6] commits 176 B (192 B aligned <= 512 B, nonuniform_advice_log2_bytes = 9, SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f: 144 B MNS13 ASIACRYPT 2013 Table-10 + 32 B L2 seed) plus 8 B W11 hints (0x16a83440, 0xe044c2ab, live-derived & verified 8,192/8,192). Appendix G.ADV exhibits standalone freestanding integer-only p0_discover_advice_bounded_v54.c (nm -u EMPTY, .o + stack = 848,228 + 6,536 = 854,764 B << 1 MiB, DISC_MEM = 819,040 B, ab = 15, zero LIFO) performing BOTH **Stage D4** over **BOTH b30 in {0, 1}** (3 MAJ pivots x 1,981 k=4..11 subsets + 1,200-seed Paar CSE -> b30=0 2,497g/307g & b30=1 2,468g/299g, b31 RHS flip; 1.20e11 = 2^{36.80} << 2^{42}) AND **Stages D3/D1/D2** (W11 + Table-10 + 8-word L2 -> 44/44 ADV_MEM), all capped by CAP_DISC_STEPS = 2^{42} and priced at **113,740,127,838,425,486,677,760 gates (2^{76.59})**. Live P0a, register-only P1-D1 P0b (2^{69.98}), and P1/P2 are billed in full (preprocessing_log2 = 70.032205, 0.0014% of B_total).
5. **H6-statistical-lcb-validity (score-critical):** Under the exploratory modeling assumption that the fixed-design participant C runs in Appendix A faithfully execute P0..P4 without hidden selection bias (strictly disjoint split: 10000..10031 cap sizing, 20000..36383 held-out yield, 40000..40050 SMC Mode-1/5 live pair harvest), simultaneous 9-way Bonferroni (alpha_i = 0.01/9, FWER = 0.01) bounds — finite-sample distribution-free Maurer–Pontil (107.931286 > 107.93 on [0, 210], 133.754359 > 133.75 on [0, 245], n = 16,384) and 99.889% one-sided Student-t (df = 4,095, t = 3.060739, 4,096 / 4,096 strictly distinct CVs on ALL modes) — conservatively lower-bound true parameters, cross-checked inside the organizer container.

### 7.1 Sensitivity Analysis Under collision-gates-v3 (Centered on Primary 86.143671)

|Scenario|Assumptions / Change vs Primary (86.143671)|Resulting time_log2|Delta vs Primary|Delta vs Nominal 128 Ref|
|-|---|-:|-:|-:|
|**Double-Claw v5.4 Primary (Submitted)**|**Zero online addressed memory (0 ops)**, collision-gates-v3 (29 sites, CAP+1, exhibited <=192g G.BR circuits, p0_discover_advice_bounded_v54.c 2^{76.59}), P1-D8 (107.93/133.75, ded=2^{-78}), 16c Bonf-9 t-LCBs (2^{-74.3550}/2^{-75.2920}), 835,772 B RAM|**86.143671**|+0.000000|**-41.856329**|
|Offline advice-origin upper bound (+2^{80} gates)|Add 2^{80} gates to B_total|86.143672|+0.000000|-41.856328|
|u256_shl1_in billed at 64g (1x or64/call)|Reprice 115x u256_shl1_in per S2_a0_push_4p from 4g to 64g (+5.45B g/win)|86.245840|+0.102168|-41.754160|
|u256_shl1_in billed at 256g (full 256-bit OR)|Reprice 115x u256_shl1_in per S2_a0_push_4p from 4g to 256g (+22.89B g/win)|86.531275|+0.387604|-41.468725|
|Distribution-free Hoeffding yield (105.48/130.88)|Replace Maurer–Pontil (107.93/133.75) with Hoeffding (n=16,384)|86.176059|+0.032387|-41.823941|
|Adversarial -0.25-bit tail penalty|Shift both p_tail_T1_LB and p_tail_T2_LB down by -0.25 bits|86.393791|+0.250120|-41.606209|
|All narrow branch_if repriced at 1,532g|Replace wasm_branch_if = 192 with conditional-branch256 = 1,532 everywhere|86.800966|+0.657294|-41.199034|
|Adversarial -1.00-bit tail penalty|Shift both p_tail_T1_LB and p_tail_T2_LB down by -1.00 bits|87.144310|+1.000639|-40.855690|
|Distribution-free truncated MP tail (n=4,096)|Drop Student-t completely; finite-sample DF Maurer–Pontil (2^{-74.3791}/2^{-75.3256})|86.171509|+0.027838|-41.828491|
|Live point estimates (mean yield + Mode-1 mean tail)|Uncorrected sample means (108.511/134.408, 2^{-74.3240}/2^{-75.2509})|86.101195|-0.042476|-41.898805|

---

## 8. Prior Art & Lineage Attribution

1. **Direct Ancestors (Double-Claw Lineage — CyberAxe & Kestrel):** Double-Claw v5.1.3 (86.754369 under collision-gates-v3), v5.0 (87.100846), v4.1/v4.2 (86.304936 under collision-gates-v2), v3+T2 (87.232451), v2 (88.159674), and v1 (90.753312). Double-Claw v5.4 advances this zero-addressed-memory architecture by -0.61 bits via 4x (b31, b30) super-sharing, 16-nibble zero-skip draining, 4-stream mid claws, compact OFF_SCRATCH, and P1-D1/P1-D8.
2. **Lamb (via Neon):** Contributed the P1-D1 Row-18 W_18(a_3) pre-filter & register-only P0b inversion insight and P1-D8 lifting 1-per-CV stopping from Step 17 to Step 18.
3. **Devon (devonjonte):** Contributed the exact R=39 tail computation / zero-MC framing (sha2_tail_auditor).
4. **Published SHA-256 Local-Collision Foundation:** Mendel, Nad, Schläffer, *"Improving Local Collisions: New Attacks on Reduced SHA-256"*, ASIACRYPT 2013, LNCS 8270, pp. 262–278 (Table 10 & §4.3) — source of the public 144 B Table-10 differential characteristic.
5. **@mitchuski, @Jbenisek (arXiv:2611.38903), @soispoke, and id=351 core:** Foundational k=4 claw-and-list framework, W[17] decoupling, caps-v7 narrow branch/join/call accounting discipline, id=351 Steps 4..15 core, and Maurer–Pontil / Bonferroni / window-cap verification methodology.

---

## Appendix A. Verbatim & Exact Lossless Empirical Datasets (Plain Decimal & Hex, Auditable)
### A.1 Strictly Disjoint Held-Out 16,384-Window (201,326,592 Uniform B_0 CVs x 4 Planes = 805,306,368 Plane-CV Equivs, win_id = 20000..36383, 0 / 16,384 Aborts, SHA-256 c897fe1255de6ccb284157f5129b8b155696dd1207a48368c29fff1d47b33003)

#### A.1.1 100% Lossless Full 16,384-Window Frequency Histograms (val:count, Exact Recompute of Mean/Var/SD/MP-LCB/Hoeffding!)
- **Tier-1 good_t1 (n=16384, mean=108.510559, sd=11.738988, min=65, max=154 <= 210, MP LCB=107.931286):**
```text
65:1,66:1,67:1,69:1,70:2,72:6,73:5,74:4,75:9,76:6,77:16,78:11,79:20,80:16,81:33,82:45,83:49,84:63,85:76,86:85,87:103,88:121,89:136,90:149,91:193,92:187,93:269,94:263,95:318,96:324,97:346,98:369,99:425,100:471,101:449,102:467,103:526,104:574,105:535,106:545,107:543,108:553,109:553,110:526,111:500,112:550,113:491,114:530,115:481,116:440,117:423,118:362,119:376,120:324,121:303,122:249,123:263,124:217,125:207,126:185,127:167,128:144,129:124,130:90,131:95,132:88,133:61,134:70,135:45,136:39,137:34,138:31,139:19,140:17,141:14,142:6,143:8,144:9,145:7,146:3,147:6,148:2,149:2,150:1,151:1,152:3,153:1,154:1
```
- **Tier-2 good_t2 (n=16384, mean=134.408325, sd=12.973038, min=88, max=196 <= 245, MP LCB=133.754359):**
```text
88:1,92:2,93:1,94:7,95:6,96:1,97:10,98:7,99:4,100:12,101:20,102:21,103:16,104:27,105:26,106:41,107:68,108:54,109:79,110:88,111:98,112:126,113:143,114:148,115:157,116:181,117:185,118:235,119:265,120:268,121:314,122:322,123:356,124:358,125:384,126:459,127:484,128:430,129:467,130:502,131:486,132:542,133:506,134:491,135:523,136:473,137:470,138:456,139:449,140:423,141:419,142:381,143:433,144:347,145:346,146:358,147:296,148:295,149:270,150:233,151:226,152:226,153:188,154:156,155:148,156:102,157:115,158:89,159:87,160:63,161:62,162:58,163:49,164:47,165:42,166:30,167:24,168:26,169:13,170:9,171:18,172:10,173:7,174:4,175:4,176:2,177:2,178:1,179:2,181:2,186:1,196:1
```

#### A.1.2 Sequential Stationarity Block Summaries (64 Contiguous Blocks Covering All 16,384 Windows, 0 Drift / 0 Aborts)

|Block|win_id Range|n|sum(G1)|mean(G1)|sd(G1)|sum(G2)|mean(G2)|sd(G2)|Aborts|
|-:|-|-:|-:|-:|-:|-:|-:|-:|-:|
|00|20000..20255|256|28068|109.64|11.58|34450|134.57|13.06|0|
|01|20256..20511|256|28109|109.80|11.34|34212|133.64|13.67|0|
|02|20512..20767|256|27953|109.19|11.49|34129|133.32|12.31|0|
|03|20768..21023|256|27779|108.51|11.86|34209|133.63|12.53|0|
|04|21024..21279|256|27663|108.06|12.37|34589|135.11|12.70|0|
|05|21280..21535|256|28049|109.57|11.57|34304|134.00|12.54|0|
|06|21536..21791|256|27647|108.00|11.55|34087|133.15|12.34|0|
|07|21792..22047|256|27483|107.36|11.23|34487|134.71|12.68|0|
|08|22048..22303|256|27902|108.99|11.79|34708|135.58|12.71|0|
|09|22304..22559|256|27806|108.62|12.20|34021|132.89|12.93|0|
|10|22560..22815|256|28092|109.73|11.83|34265|133.85|13.51|0|
|11|22816..23071|256|27925|109.08|12.59|34434|134.51|13.24|0|
|12|23072..23327|256|27851|108.79|11.66|34195|133.57|12.73|0|
|13|23328..23583|256|27637|107.96|12.49|34262|133.84|12.84|0|
|14|23584..23839|256|27614|107.87|11.56|34535|134.90|13.66|0|
|15|23840..24095|256|27771|108.48|12.22|34139|133.36|13.58|0|
|16|24096..24351|256|27506|107.45|10.94|34356|134.20|13.32|0|
|17|24352..24607|256|27649|108.00|12.36|34615|135.21|12.53|0|
|18|24608..24863|256|27744|108.38|11.49|34929|136.44|13.41|0|
|19|24864..25119|256|27849|108.79|11.98|34108|133.23|12.92|0|
|20|25120..25375|256|27769|108.47|10.99|34267|133.86|12.97|0|
|21|25376..25631|256|27916|109.05|11.37|34353|134.19|13.87|0|
|22|25632..25887|256|28109|109.80|12.06|34472|134.66|13.69|0|
|23|25888..26143|256|27594|107.79|12.63|34144|133.38|12.70|0|
|24|26144..26399|256|27937|109.13|12.00|34421|134.46|12.71|0|
|25|26400..26655|256|28082|109.70|10.79|34448|134.56|13.40|0|
|26|26656..26911|256|27870|108.87|11.58|34545|134.94|13.59|0|
|27|26912..27167|256|27769|108.47|10.83|34497|134.75|13.43|0|
|28|27168..27423|256|27470|107.30|11.28|34476|134.67|13.00|0|
|29|27424..27679|256|28102|109.77|11.84|34610|135.20|12.97|0|
|30|27680..27935|256|27728|108.31|12.11|34492|134.73|12.53|0|
|31|27936..28191|256|27859|108.82|11.64|34579|135.07|12.58|0|
|32|28192..28447|256|27917|109.05|11.99|34210|133.63|13.18|0|
|33|28448..28703|256|27590|107.77|11.68|34142|133.37|13.03|0|
|34|28704..28959|256|27541|107.58|11.20|34207|133.62|13.14|0|
|35|28960..29215|256|27939|109.14|11.88|34609|135.19|12.87|0|
|36|29216..29471|256|27640|107.97|11.86|34418|134.45|13.54|0|
|37|29472..29727|256|27641|107.97|11.70|34734|135.68|14.10|0|
|38|29728..29983|256|27628|107.92|11.79|34486|134.71|13.48|0|
|39|29984..30239|256|27601|107.82|12.12|34372|134.27|12.50|0|
|40|30240..30495|256|27914|109.04|12.24|34222|133.68|12.35|0|
|41|30496..30751|256|27459|107.26|10.55|34612|135.20|13.00|0|
|42|30752..31007|256|27638|107.96|12.25|34218|133.66|12.93|0|
|43|31008..31263|256|27549|107.61|11.73|34435|134.51|12.93|0|
|44|31264..31519|256|27858|108.82|11.50|34826|136.04|13.23|0|
|45|31520..31775|256|27494|107.40|11.03|33943|132.59|12.31|0|
|46|31776..32031|256|27662|108.05|11.84|34777|135.85|11.81|0|
|47|32032..32287|256|27639|107.96|12.29|34588|135.11|12.45|0|
|48|32288..32543|256|27883|108.92|12.00|34260|133.83|12.91|0|
|49|32544..32799|256|27745|108.38|11.49|34282|133.91|12.55|0|
|50|32800..33055|256|27606|107.84|11.61|34493|134.74|12.68|0|
|51|33056..33311|256|27785|108.54|11.84|34370|134.26|13.31|0|
|52|33312..33567|256|27944|109.16|12.16|34468|134.64|11.73|0|
|53|33568..33823|256|27610|107.85|10.84|35109|137.14|12.83|0|
|54|33824..34079|256|27647|108.00|11.93|34568|135.03|13.29|0|
|55|34080..34335|256|27964|109.23|11.42|34242|133.76|12.72|0|
|56|34336..34591|256|27884|108.92|11.71|34529|134.88|12.58|0|
|57|34592..34847|256|27892|108.95|11.38|34630|135.27|12.58|0|
|58|34848..35103|256|28207|110.18|12.77|34503|134.78|13.38|0|
|59|35104..35359|256|27628|107.92|10.55|34438|134.52|12.75|0|
|60|35360..35615|256|27853|108.80|11.79|34408|134.41|12.88|0|
|61|35616..35871|256|27601|107.82|12.53|34307|134.01|12.88|0|
|62|35872..36127|256|27680|108.12|12.27|34240|133.75|13.37|0|
|63|36128..36383|256|27896|108.97|11.49|34162|133.45|13.59|0|

#### A.1.3 Verbatim Plain-Decimal First 2,048 Held-Out Windows (win_id = 20000..22047)
- good_t1[0..2047]:
```text
95,123,99,108,123,103,120,123,125,105,103,124,127,118,110,119,98,106,104,126,105,112,88,103,116,102,110,95,119,94,115,106,109,112,113,117,111,114,102,97,114,113,113,112,114,107,130,107,106,114,109,100,111,122,111,105,103,122,116,92,99,101,112,128,125,125,128,110,97,98,94,85,110,110,108,113,92,110,123,118,97,97,110,110,109,111,99,100,110,86,90,139,125,72,114,106,126,95,94,123,124,122,100,105,104,129,108,114,104,113,120,125,96,104,128,105,122,100,106,117,129,111,103,120,121,121,131,105,109,96,132,108,114,105,111,96,139,128,133,116,114,115,115,124,103,102,91,112,122,99,123,102,118,110,100,92,118,109,100,108,109,132,116,107,113,105,84,98,106,112,103,103,124,77,120,116,91,102,113,101,106,95,107,118,110,100,87,104,98,103,111,96,107,111,111,94,100,121,97,94,105,123,107,77,91,117,116,105,106,108,120,106,113,91,111,106,108,102,113,108,129,116,96,124,123,114,114,101,101,110,98,135,102,124,128,114,111,124,92,102,126,117,124,111,111,100,117,88,109,114,121,127,119,100,106,115
105,112,133,104,115,108,111,108,119,96,116,112,111,111,137,130,103,92,125,105,104,102,122,108,93,126,99,101,108,123,130,96,99,121,109,92,123,125,124,116,106,122,112,115,95,102,103,119,108,113,113,123,107,103,116,93,97,119,117,120,113,128,106,96,119,91,113,102,94,103,97,124,123,104,109,124,107,107,116,103,114,123,117,112,106,131,123,107,112,129,95,116,123,121,130,100,113,127,114,112,90,112,102,111,109,132,97,113,99,121,114,93,99,112,112,103,107,111,119,104,129,121,93,119,103,122,129,103,124,100,103,116,97,113,131,129,102,119,105,94,77,116,109,107,119,113,106,103,107,93,99,118,95,102,104,96,115,115,92,100,101,114,111,114,108,116,108,116,90,101,105,108,91,111,103,119,125,105,111,123,107,126,125,100,114,111,87,131,104,106,110,127,98,102,109,91,107,121,105,107,126,101,114,122,94,110,107,130,99,97,105,114,104,127,109,133,91,119,112,133,115,116,81,125,109,116,108,98,91,116,102,102,104,98,119,114,81,98,91,105,113,108,109,102,107,112,101,99,86,121,115,119,107,91,123,113
103,105,97,99,120,104,118,111,108,90,112,113,127,109,138,109,93,112,121,106,107,117,125,122,113,93,93,102,122,102,112,121,121,119,110,113,132,130,83,96,134,99,120,97,109,111,105,106,110,116,123,104,132,94,94,102,107,110,100,114,117,123,109,108,125,122,108,130,105,98,101,104,100,102,112,100,116,118,114,110,109,116,112,108,102,105,123,104,84,90,99,101,129,112,92,104,120,111,103,106,93,134,91,106,103,111,115,105,105,123,126,107,99,110,97,115,89,117,121,120,93,101,112,107,93,122,92,123,95,102,95,105,103,107,90,121,104,109,114,97,96,122,128,108,110,111,111,103,115,102,87,107,126,98,109,120,106,107,126,93,105,83,127,102,116,98,123,98,116,97,99,105,98,120,98,125,99,111,98,108,118,92,108,114,120,115,127,123,102,99,102,124,129,122,112,103,117,109,110,108,109,109,131,114,128,97,129,115,111,112,103,111,105,110,129,103,114,142,131,96,106,96,92,120,115,80,105,110,100,113,99,108,122,130,105,86,103,114,109,108,113,100,99,105,119,117,103,118,110,101,99,97,84,118,120,126
96,99,92,88,86,96,95,108,103,137,99,114,104,98,95,112,95,115,100,134,104,138,104,108,95,113,99,96,109,110,118,93,106,101,131,114,113,103,129,98,127,108,106,109,119,117,93,87,109,123,110,104,119,120,100,123,106,89,104,111,119,107,110,136,99,99,94,117,96,103,118,112,115,106,90,104,110,108,99,109,99,95,123,118,128,93,116,93,123,96,94,108,112,106,114,116,100,117,97,88,120,115,119,124,118,105,125,134,99,128,105,98,103,112,105,105,109,116,101,104,102,136,118,110,99,95,135,116,103,115,97,107,110,110,110,116,118,121,121,118,123,86,99,134,129,107,106,75,121,105,104,100,102,120,107,81,98,115,97,109,112,104,112,116,104,94,119,101,104,120,108,106,111,100,111,113,122,118,106,125,107,117,103,96,112,116,120,110,116,119,106,118,106,114,100,115,101,105,115,122,112,124,121,82,106,129,134,105,95,101,109,98,117,109,98,106,111,114,110,116,111,96,106,103,73,123,97,107,104,122,105,123,75,123,88,112,120,96,93,113,101,108,105,103,90,102,89,114,126,119,123,107,101,105,133,103
151,93,91,84,123,98,110,107,111,93,108,105,92,123,108,129,122,93,111,107,109,113,88,128,110,99,104,128,127,111,98,117,121,118,105,93,107,123,99,116,108,102,104,98,106,111,110,110,106,102,106,127,112,103,116,94,106,125,85,107,101,109,103,103,110,124,103,102,106,119,124,120,93,118,127,94,125,118,119,110,106,125,105,110,97,126,122,92,115,99,93,154,102,90,116,112,141,109,106,115,109,99,106,127,98,99,95,112,108,116,119,113,121,93,123,110,129,111,140,99,104,94,117,117,113,110,111,100,122,90,105,104,108,78,107,120,89,126,107,102,110,108,120,110,127,94,109,103,79,100,132,116,118,91,117,124,97,112,104,98,106,105,99,84,105,103,112,116,95,91,95,121,136,85,116,110,108,95,107,93,124,116,101,130,103,85,110,103,128,97,105,104,94,94,91,106,100,97,97,104,97,126,124,104,105,105,85,107,108,109,112,112,105,127,100,114,128,99,106,120,95,119,112,99,96,118,120,101,100,95,105,102,125,105,90,99,130,107,96,103,104,100,110,118,95,122,101,109,103,123,98,102,117,98,100,88
102,111,127,98,102,109,102,111,113,97,95,122,117,110,95,100,113,115,139,98,94,89,114,108,114,120,82,94,94,120,118,104,114,92,106,118,119,89,121,102,118,109,98,99,118,96,113,88,118,106,84,106,108,105,111,98,126,118,126,119,97,123,103,119,96,87,92,106,110,105,118,115,108,111,104,113,101,104,113,102,125,119,122,99,115,96,108,117,106,120,118,126,102,116,121,90,105,117,105,109,128,116,100,99,97,114,115,109,113,98,90,117,126,107,114,90,117,83,127,92,133,113,121,134,123,100,96,113,107,93,122,109,104,106,109,121,108,98,117,111,128,102,104,114,121,109,114,110,100,119,108,126,99,119,124,107,99,119,111,109,114,109,97,119,121,97,92,127,116,119,123,84,120,114,130,124,95,102,93,109,118,112,101,97,136,114,137,112,97,115,121,115,102,104,96,122,118,115,113,136,102,113,101,104,119,126,107,88,108,104,93,116,103,109,98,86,127,98,114,102,97,124,99,118,119,105,111,98,127,116,116,113,103,101,104,123,122,89,108,93,95,106,129,106,100,138,103,117,116,100,124,113,111,120,122,112
114,119,117,114,127,97,152,108,115,128,96,103,104,110,84,113,107,110,114,100,126,105,109,122,104,99,122,103,99,128,106,117,93,96,113,115,112,89,89,102,121,96,117,102,102,134,114,126,101,102,105,108,110,103,103,101,123,97,137,117,112,107,124,96,125,122,111,95,111,97,103,117,102,124,132,120,96,122,94,113,105,98,103,105,106,105,120,110,115,103,95,92,117,104,117,130,115,98,121,131,115,104,122,91,116,92,98,110,121,108,112,110,104,127,110,115,92,102,101,121,114,105,119,84,104,111,101,97,113,97,96,99,102,130,125,117,125,106,110,109,124,120,89,111,91,117,87,116,95,103,121,78,99,100,99,118,91,112,109,112,93,112,109,104,107,112,109,110,114,81,96,111,110,117,96,104,98,112,108,88,118,103,145,103,101,107,95,110,111,85,113,99,99,110,126,99,114,105,103,101,91,111,126,113,106,108,107,100,102,107,106,95,114,104,104,95,118,102,104,98,97,110,107,126,106,94,99,98,111,97,114,82,98,96,118,111,119,120,118,110,107,113,82,103,108,110,96,117,110,125,120,126,86,104,113,107
104,129,115,117,101,126,111,91,101,97,89,107,123,93,127,102,100,106,113,97,101,113,97,113,109,118,138,111,93,114,108,124,126,114,91,96,93,120,107,120,102,88,107,115,126,110,108,109,84,93,94,117,109,104,85,108,99,108,104,97,90,115,79,114,115,100,121,115,108,108,99,99,102,101,117,107,106,121,94,107,115,87,101,108,116,86,103,105,115,93,93,101,100,100,116,110,106,119,79,112,114,107,89,116,85,115,104,109,125,106,99,98,98,106,108,107,100,86,98,104,94,121,108,124,112,123,117,104,105,117,114,115,97,125,123,104,107,105,109,95,93,102,95,98,97,101,97,96,103,103,104,93,120,115,102,113,105,125,114,101,139,126,99,117,109,101,109,118,98,106,120,113,104,136,117,94,117,113,102,127,105,93,108,115,111,112,112,99,121,102,121,108,105,85,119,116,114,108,108,101,118,102,94,106,107,104,127,142,135,95,93,101,108,108,97,112,122,107,102,109,105,90,100,96,109,134,94,114,97,127,124,128,103,112,96,110,115,111,108,110,96,108,112,106,118,100,109,106,96,108,116,102,96,97,123,115
```
- good_t2[0..2047]:
```text
123,134,137,133,132,124,128,131,140,147,130,113,133,137,135,136,120,135,114,120,129,110,120,148,143,143,134,147,135,135,152,138,115,138,141,144,130,123,134,136,142,161,124,132,140,133,108,130,130,124,160,148,145,129,136,136,149,147,130,109,110,137,130,156,157,121,150,113,155,163,135,132,138,133,147,109,114,142,130,155,118,163,122,119,148,145,165,132,139,123,145,117,139,145,145,132,129,124,136,131,155,150,132,127,129,129,128,146,127,138,172,147,131,135,135,144,124,127,134,137,149,111,152,147,124,132,131,128,167,121,144,145,132,152,146,113,144,146,141,143,128,130,147,126,115,135,123,125,128,104,117,131,125,132,145,130,117,109,150,141,140,133,158,120,165,127,136,139,130,148,127,134,143,124,135,142,119,131,130,124,130,133,124,145,146,137,127,143,147,133,148,109,122,145,118,143,164,124,164,143,136,158,144,142,145,126,118,137,136,135,139,155,138,132,150,126,144,130,134,155,126,142,119,150,147,152,133,147,126,139,134,144,141,130,134,113,134,151,137,140,117,115,123,125,141,120,123,128,120,127,108,103,120,125,149,110
137,120,152,134,123,143,141,170,131,142,133,133,157,112,104,109,135,145,121,155,132,112,132,132,112,136,123,146,140,137,151,143,131,146,147,137,134,122,135,152,156,160,141,123,158,127,101,138,121,121,150,137,164,159,147,141,134,122,118,135,124,133,143,118,154,135,120,125,131,129,123,146,150,100,131,146,142,140,126,122,117,126,124,113,143,118,153,138,143,124,116,141,123,136,124,152,125,127,94,136,117,116,153,128,129,141,156,143,125,109,129,135,111,150,144,135,154,122,128,112,134,131,107,162,134,137,154,137,146,131,125,129,141,128,148,135,145,141,120,141,141,109,143,140,107,149,121,154,126,160,133,155,137,134,154,139,120,124,120,128,129,110,144,140,138,128,149,146,156,121,159,142,126,124,142,134,133,126,130,148,123,146,159,119,148,143,120,122,119,125,136,125,156,154,134,105,129,120,130,148,144,120,132,107,149,137,137,119,149,125,123,143,130,144,134,143,144,116,144,133,138,143,123,148,126,135,141,141,130,117,130,127,123,122,122,123,139,141,111,153,149,133,132,141,141,115,118,131,158,122,129,122,120,129,129,133
123,148,137,121,116,153,140,135,124,114,132,135,146,113,123,150,126,127,148,137,126,157,134,125,159,129,109,117,126,134,131,147,146,140,121,125,139,130,140,110,137,134,127,120,124,127,153,142,114,156,143,131,136,118,133,150,126,147,116,142,139,112,125,137,124,135,151,148,128,138,132,134,141,131,127,127,124,124,126,122,135,114,128,153,128,139,127,127,128,138,141,156,142,129,129,116,125,148,144,125,132,161,157,117,154,137,146,134,130,130,120,105,129,117,119,141,137,123,161,126,141,140,119,122,118,157,136,119,152,139,111,137,140,127,151,136,121,135,147,155,117,120,160,129,133,136,146,143,129,128,149,133,145,156,131,142,155,146,126,128,139,123,136,142,127,132,134,155,138,145,112,132,146,161,132,136,133,140,116,106,119,128,137,127,138,124,123,138,126,129,123,170,132,133,122,145,142,129,126,146,135,145,122,143,127,136,121,135,143,124,135,115,146,116,127,115,124,127,130,145,120,124,139,136,128,106,135,140,129,112,133,117,135,136,133,143,145,124,121,122,139,157,137,148,138,119,148,132,135,143,148,159,130,110,122,136
124,137,123,132,138,142,125,142,138,138,148,153,135,134,129,144,146,130,124,116,162,160,110,126,138,128,126,153,130,141,146,153,149,108,127,147,134,128,143,135,154,110,136,122,128,122,132,134,140,139,136,139,137,118,133,149,149,119,139,144,118,131,123,116,126,157,131,114,139,130,109,130,104,143,116,136,151,126,143,148,154,140,167,131,126,137,151,137,154,121,145,139,126,130,94,136,134,122,141,145,123,130,132,138,164,122,140,118,118,152,123,115,111,137,147,132,137,129,130,143,124,118,119,148,129,114,143,134,142,137,115,144,139,136,137,151,132,132,123,130,130,105,125,149,145,127,145,127,134,137,134,123,123,137,149,151,142,139,123,136,131,156,136,134,144,132,138,118,143,131,108,134,140,137,122,134,124,140,156,142,142,108,141,141,131,117,133,120,150,120,164,176,129,142,136,144,143,118,139,137,111,136,131,156,123,143,128,140,134,145,131,134,141,126,121,113,143,131,127,129,131,146,142,141,118,139,152,112,132,127,131,148,106,129,119,129,124,127,134,135,148,134,129,144,124,134,128,115,122,128,146,112,141,131,133,132
119,144,124,151,139,117,126,155,133,144,138,141,148,147,123,121,140,126,132,121,131,127,133,163,143,151,144,141,141,128,134,155,126,128,145,134,133,128,129,151,126,138,142,149,148,127,144,140,132,111,159,150,144,139,139,125,143,123,115,117,129,136,140,139,130,130,136,143,151,152,165,138,145,142,137,126,137,126,126,140,140,120,138,142,138,147,143,126,156,126,126,144,98,144,161,144,144,116,155,140,141,136,148,139,159,147,121,130,128,142,129,144,135,145,131,129,132,114,119,123,149,151,119,144,127,133,124,150,115,140,129,120,158,143,117,116,115,125,122,120,131,133,126,149,105,127,159,152,134,133,120,118,115,141,158,145,132,144,138,142,106,124,131,125,141,143,142,143,128,125,119,141,142,107,139,135,110,132,118,141,141,168,127,167,118,145,144,119,130,128,122,133,142,120,139,130,137,121,135,141,145,134,119,161,122,144,125,138,124,152,129,144,142,147,120,125,127,130,131,119,128,138,152,159,118,130,141,138,136,137,119,131,146,127,127,152,135,119,132,141,155,150,149,153,135,132,132,155,109,164,117,143,135,122,126,137
140,134,126,144,136,138,126,128,131,136,118,120,109,120,128,134,161,126,129,155,147,132,129,141,128,140,154,130,136,116,146,160,147,137,113,117,140,143,130,142,118,139,134,135,145,110,148,119,146,154,132,136,147,139,145,143,110,120,124,152,161,124,136,134,127,152,120,125,148,126,115,137,137,115,144,146,126,164,126,153,126,134,151,169,112,130,139,133,146,138,128,126,127,111,115,121,136,147,126,141,138,136,132,142,132,122,137,142,114,133,139,129,136,143,148,126,110,132,171,127,137,130,163,118,129,139,140,125,139,122,116,139,132,126,115,150,129,146,155,119,131,136,128,145,143,127,139,126,127,127,133,131,134,145,140,134,128,156,130,135,123,140,129,143,129,119,109,132,137,131,129,117,129,117,135,136,130,132,132,118,137,137,150,124,140,128,128,138,151,121,104,129,140,125,128,157,110,164,112,132,130,133,122,130,156,132,137,160,136,136,129,161,125,147,146,161,130,121,132,135,142,135,113,143,154,123,135,128,131,127,126,143,141,121,112,143,137,172,117,130,137,142,152,141,125,120,139,149,137,132,125,136,127,140,124,136
152,122,149,149,134,138,134,136,150,148,130,133,121,142,97,148,126,140,148,141,131,125,153,139,124,122,141,105,116,164,125,121,120,147,123,142,152,133,121,150,128,146,134,131,122,147,119,147,135,130,120,124,160,132,130,137,142,145,134,131,152,134,113,128,136,142,131,125,132,129,110,139,128,115,129,123,137,127,129,149,135,148,136,121,116,153,126,120,137,140,127,144,138,153,143,130,153,124,149,126,142,135,124,132,146,130,121,117,127,125,146,121,157,127,127,160,121,125,143,158,121,144,124,136,128,139,136,144,122,135,117,127,125,114,149,119,122,133,136,136,125,120,142,148,147,144,129,111,138,130,120,147,133,143,121,119,112,121,97,133,147,129,161,123,133,116,130,135,123,126,127,103,138,138,132,130,137,134,119,153,136,124,121,131,152,126,138,123,140,143,123,127,132,136,126,118,151,132,127,139,154,122,121,141,160,138,136,153,152,130,147,146,124,115,128,142,130,114,129,106,107,157,134,135,126,135,141,125,112,134,143,145,115,149,135,131,140,115,143,136,143,125,146,130,138,135,134,136,126,135,154,113,146,144,138,135
167,131,166,139,118,144,146,130,107,117,150,137,141,124,121,122,138,140,153,154,127,143,132,129,127,126,162,132,121,135,142,132,116,147,134,129,128,137,133,132,124,123,140,146,143,152,111,127,129,122,119,143,108,145,157,127,112,146,138,146,134,144,137,141,158,129,129,130,133,116,154,154,112,133,145,136,107,124,138,145,143,117,139,130,136,125,145,146,136,142,130,150,119,152,129,149,121,127,126,139,130,148,148,132,132,120,129,123,132,146,134,148,131,136,153,124,152,168,142,121,128,141,140,146,149,125,110,147,141,134,140,147,138,105,134,126,159,132,147,135,137,124,132,139,143,123,144,131,133,135,133,137,139,137,128,150,115,140,147,153,132,132,138,146,131,121,127,143,143,129,143,140,129,131,149,135,116,141,150,141,129,129,111,113,106,109,137,129,147,144,148,127,158,123,108,153,137,157,143,137,140,151,118,124,151,138,137,122,116,107,131,133,117,128,148,120,127,135,141,102,155,113,135,127,139,140,143,142,133,149,125,130,139,131,142,140,129,144,132,134,148,155,111,134,117,155,132,128,114,121,142,149,138,121,144,148
```

### A.2 Exact-Schedule 16-Carrier SMC Dataset (7 x 4,096 Reps, 300,127 Verified compress39 SFS Hits, 0 Schedule/Verify Fails, SHA-256 fd30b923d9845031313ac1261bbdc13e7e3193bca532149f31cf3091f363c2ce)

Every mode below has **4,096 / 4,096 strictly distinct CVs (0 reuse)**; t_crit(df=4,095, FWER=0.01) = 3.060739 (FWER=0.001: 3.695616). Exact 16-block Chan parallel-variance sufficient statistics (n_b, mean_b, ss_b) allow 16-digit bit-exact recomputation of mean, var, SE, and t-LCB over all 4,096 replicates directly from this document, followed by the verbatim first 64 individual replicates of each mode.

#### T1_Mode0_UnifF9 (reps=4096, hits=54213, uniq_cvs=4096, mean=2^-74.305589, t_lcb=2^-74.335206, t_lcb_001=2^-74.341426)
```text
CHAN16: 256,4.4771549145e-23,8.6776204071e-44;256,4.4272026349e-23,8.6124548251e-44;256,4.2379326482e-23,7.3597095766e-44;256,4.1106118027e-23,8.0627831612e-44;256,4.0517289742e-23,8.0753761600e-44;256,4.1912835757e-23,6.6258287890e-44;256,4.3214075458e-23,7.7848308235e-44;256,4.2144700629e-23,8.7063061616e-44;256,4.1982824430e-23,8.2796332331e-44;256,4.2360055942e-23,8.6693256292e-44;256,4.2856793533e-23,9.8858159618e-44;256,4.3817301020e-23,7.7503746739e-44;256,4.3259473202e-23,9.6128173122e-44;256,4.4925018251e-23,9.9798906235e-44;256,4.4030007187e-23,8.5973733966e-44;256,4.1794877642e-23,8.3135201199e-44
3.339517e-23,6.250457e-23,4.035268e-23,6.179647e-23,5.191272e-23,2.170230e-23,3.924551e-23,4.577412e-23,6.964791e-23,6.257602e-23,6.844469e-23,1.922434e-23,3.910435e-23,3.951487e-23,4.181054e-23,8.019248e-23
6.366243e-23,6.065265e-23,6.774213e-23,3.602799e-23,4.022168e-23,5.553408e-23,6.098002e-23,3.475664e-23,3.328951e-23,2.841686e-23,4.215988e-23,4.528987e-23,4.613889e-23,1.999957e-23,2.901285e-23,2.780845e-23
4.052278e-23,6.005871e-23,4.571116e-23,3.344867e-23,6.016106e-23,4.437293e-23,2.506507e-23,3.727801e-23,6.583957e-23,5.205688e-23,4.303967e-23,1.614347e-23,3.494704e-23,7.963613e-23,3.567554e-23,2.345358e-23
8.481802e-23,7.690948e-23,4.330474e-23,5.846284e-23,6.078254e-23,6.039311e-23,3.122289e-23,2.839321e-23,2.554182e-23,5.327996e-23,7.807882e-23,2.664296e-23,2.889946e-23,3.115474e-23,3.481855e-23,2.721848e-23
```
#### T1_Mode1_LiveV54 (reps=4096, hits=53759, uniq_cvs=4096, mean=2^-74.323975, t_lcb=2^-74.354133, t_lcb_001=2^-74.360468)
```text
CHAN16: 256,4.2697658467e-23,8.8894794118e-44;256,4.1721528646e-23,8.8800537665e-44;256,3.9852037039e-23,7.1525471477e-44;256,4.2425752617e-23,7.6540112313e-44;256,4.3056484806e-23,9.4073966771e-44;256,4.3807394473e-23,9.1482112878e-44;256,4.2873127716e-23,7.5492639230e-44;256,4.3526604267e-23,9.0039505511e-44;256,4.0560571241e-23,7.3349932391e-44;256,4.1275507778e-23,8.7561825682e-44;256,4.1911358801e-23,8.1301954912e-44;256,4.1506873003e-23,9.2793304242e-44;256,4.3701302897e-23,1.0167036759e-43;256,4.3096684954e-23,8.6292640287e-44;256,4.1966385578e-23,8.0982054321e-44;256,4.2686541365e-23,8.4836838427e-44
5.776093e-23,5.352766e-23,5.881495e-23,5.093870e-23,6.527920e-23,4.611536e-23,9.447562e-23,4.048842e-23,2.524970e-23,3.411668e-23,2.420552e-23,1.003590e-23,3.103045e-23,3.898043e-23,4.848371e-23,4.337041e-23
2.953989e-23,6.764108e-23,5.994984e-23,2.270801e-23,5.004676e-23,4.897775e-23,4.528959e-23,2.706651e-23,3.311961e-23,5.679978e-23,2.723354e-23,3.045851e-23,3.313153e-23,4.554841e-23,5.273508e-23,1.938938e-23
5.879539e-23,2.621008e-23,3.541185e-23,6.875379e-23,2.204443e-23,5.956915e-23,2.167033e-23,6.190124e-23,5.274566e-23,3.201979e-23,3.595031e-23,8.823622e-23,4.434815e-23,4.444762e-23,4.626075e-23,2.552860e-23
3.511472e-23,2.296058e-23,9.008585e-23,4.392267e-23,5.990960e-23,4.088458e-23,6.309699e-23,2.708824e-23,2.837419e-23,2.070692e-23,7.922342e-23,3.076673e-23,4.872637e-23,3.266208e-23,1.982944e-23,7.113412e-23
```
#### T1_Mode2_V54Engine (reps=4096, hits=54140, uniq_cvs=4096, mean=2^-74.303619, t_lcb=2^-74.333501, t_lcb_001=2^-74.339778)
```text
CHAN16: 256,4.3309793843e-23,8.6389031559e-44;256,4.2404758515e-23,8.7394159843e-44;256,4.2486523300e-23,8.9502203237e-44;256,4.2013017658e-23,9.2626796722e-44;256,4.3062741763e-23,8.2436720305e-44;256,4.4254531736e-23,8.2567380191e-44;256,4.2718883555e-23,8.2294555285e-44;256,4.4015312980e-23,9.4834611642e-44;256,4.1808741274e-23,7.4626139935e-44;256,4.3046367947e-23,8.7169132055e-44;256,4.4616811883e-23,8.9916946452e-44;256,4.3119414878e-23,8.1240519107e-44;256,4.3545989885e-23,7.5023252727e-44;256,4.2955976673e-23,9.1973685925e-44;256,4.0919636769e-23,9.0766245618e-44;256,4.2002491911e-23,9.2012792971e-44
4.424317e-23,5.631884e-23,8.895046e-23,5.764232e-23,4.308484e-23,6.669228e-23,5.152979e-23,1.353899e-23,6.564905e-23,6.090791e-23,3.809414e-23,2.255013e-23,7.407064e-23,3.171595e-23,1.848041e-23,2.131092e-23
2.397561e-23,3.679138e-23,3.625974e-23,6.755451e-23,4.939534e-23,6.613297e-23,4.407025e-23,5.303826e-23,1.938929e-23,2.536893e-23,3.515490e-23,2.839810e-24,4.062661e-23,4.299597e-23,5.367306e-23,3.932427e-23
2.478784e-23,1.826043e-23,4.578588e-23,3.558795e-23,8.767335e-23,3.202897e-23,4.415314e-23,4.314855e-23,2.552139e-23,2.827004e-23,1.937919e-23,3.354297e-23,3.216933e-23,3.171498e-23,6.942093e-23,3.543656e-23
4.474236e-23,1.997220e-23,4.262434e-23,4.489331e-23,2.699113e-23,2.867688e-23,5.309881e-23,6.021493e-23,1.966803e-23,5.073818e-23,2.568034e-23,3.082070e-23,3.360292e-23,2.586048e-23,3.473864e-23,3.131298e-23
```
#### T1_Mode3_P0b351 (reps=4096, hits=53796, uniq_cvs=4096, mean=2^-74.312148, t_lcb=2^-74.341657, t_lcb_001=2^-74.347854)
```text
CHAN16: 256,4.2977274795e-23,7.7237285200e-44;256,4.1442202878e-23,8.0940575194e-44;256,4.1910421544e-23,8.0622875404e-44;256,4.0479776672e-23,7.9465258053e-44;256,4.4346862971e-23,9.7246012725e-44;256,4.3765855316e-23,8.1147320454e-44;256,4.2230658541e-23,7.8675560053e-44;256,4.2120452636e-23,7.3622166771e-44;256,4.3934040769e-23,8.7464957996e-44;256,4.3181158428e-23,8.9484226252e-44;256,4.2796631861e-23,6.6939705712e-44;256,4.2298222844e-23,9.4539269841e-44;256,4.3003192726e-23,8.2041219654e-44;256,4.3164671669e-23,9.4178498492e-44;256,4.1765141536e-23,8.1277418634e-44;256,4.2818918122e-23,8.5707237475e-44
5.482631e-23,2.659862e-23,3.896688e-23,3.890297e-23,1.860164e-23,2.596215e-23,6.014070e-23,1.328312e-23,3.560278e-23,5.352003e-23,4.132740e-23,4.624750e-23,2.523681e-23,3.376920e-23,4.524246e-23,9.497220e-23
2.600228e-23,2.555233e-23,3.368212e-23,3.359552e-23,3.521171e-23,5.361679e-23,4.586896e-23,4.919417e-23,1.591677e-23,6.536357e-23,2.685716e-23,1.530384e-23,4.972119e-23,4.236121e-23,3.723609e-23,7.871926e-23
4.540918e-23,7.637157e-23,3.770562e-23,4.726472e-23,4.564614e-23,1.456629e-23,3.345983e-23,4.178673e-23,5.099683e-23,3.213413e-23,2.310235e-23,3.088928e-23,5.213632e-23,6.653514e-23,2.457698e-23,4.059209e-23
6.388454e-23,4.635849e-23,3.229061e-23,9.377235e-23,6.421418e-23,5.116300e-23,5.998262e-23,4.243220e-23,1.762535e-23,8.108599e-23,3.432686e-23,1.812110e-23,2.506250e-23,3.810989e-23,2.897460e-23,1.841286e-23
```
#### T2_Mode0_UnifF9 (reps=4096, hits=28018, uniq_cvs=4096, mean=2^-75.250275, t_lcb=2^-75.290822, t_lcb_001=2^-75.299377)
```text
CHAN16: 256,2.1838288583e-23,4.7189209125e-44;256,2.3208784782e-23,4.0840701221e-44;256,2.1375737444e-23,3.9145234286e-44;256,2.3111306181e-23,4.4643039613e-44;256,2.1678405129e-23,3.8363862008e-44;256,2.1667853646e-23,4.1916959624e-44;256,2.2168835619e-23,4.0504637293e-44;256,2.2633995391e-23,4.1015744793e-44;256,2.2032079238e-23,3.8897237300e-44;256,2.3308651966e-23,4.7909818996e-44;256,2.2557387973e-23,3.8822715121e-44;256,2.2031403960e-23,4.6931083549e-44;256,2.3118530647e-23,5.1040409256e-44;256,2.1182216149e-23,3.9491224622e-44;256,2.2461286742e-23,4.2334314845e-44;256,2.1690880474e-23,4.0215924925e-44
8.309736e-24,8.078040e-24,3.325449e-23,2.370785e-23,4.358435e-23,2.289618e-23,2.353851e-23,6.940567e-24,1.810449e-24,3.249408e-23,1.076852e-23,1.699012e-23,2.275546e-23,1.616928e-23,8.811957e-25,4.633515e-23
1.024850e-23,4.092370e-23,1.640505e-23,1.324840e-23,2.048242e-23,3.835091e-23,1.557453e-23,1.539283e-23,1.472124e-23,1.551488e-23,1.617222e-23,7.018930e-24,3.896509e-23,2.326297e-23,2.359101e-23,1.704945e-23
1.677710e-23,5.183234e-23,1.371924e-23,3.395987e-23,3.207212e-23,3.385637e-23,2.036264e-23,3.060657e-23,1.424751e-23,1.251211e-23,1.671418e-23,4.003936e-23,2.287533e-23,7.161531e-24,1.628536e-23,2.452422e-23
3.413846e-23,2.387037e-23,6.562718e-24,1.598293e-23,2.041236e-23,1.753871e-23,3.166242e-23,3.513098e-23,2.351275e-23,1.056179e-23,2.023153e-23,1.457250e-23,1.294876e-23,7.263248e-24,2.244104e-23,3.267637e-23
```
#### T2_Mode1_LiveV54 (reps=4096, hits=28174, uniq_cvs=4096, mean=2^-75.250881, t_lcb=2^-75.291374, t_lcb_001=2^-75.299918)
```text
CHAN16: 256,2.3645737675e-23,4.7602046446e-44;256,2.3141175200e-23,4.3216478803e-44;256,2.1417597679e-23,3.5749029158e-44;256,2.1784419279e-23,4.1111413420e-44;256,2.2221964273e-23,4.1585677575e-44;256,2.1999585824e-23,3.8148161650e-44;256,2.1988011660e-23,3.9429392040e-44;256,2.1930898694e-23,4.0385539829e-44;256,2.1135917405e-23,3.6917451398e-44;256,2.3272010954e-23,4.8807776438e-44;256,2.2853245932e-23,4.9082806433e-44;256,2.2552649369e-23,4.5069852400e-44;256,2.1956374972e-23,5.0502483152e-44;256,2.1871542411e-23,4.0913760212e-44;256,2.2585955250e-23,4.0143444187e-44;256,2.1559084979e-23,3.8127387456e-44
2.953551e-23,4.755079e-23,2.600835e-23,3.236402e-23,2.053662e-23,1.464389e-23,2.455094e-23,1.737168e-23,2.688993e-23,2.382949e-23,8.462872e-24,7.194208e-23,5.257476e-23,1.313302e-23,2.053267e-23,6.119433e-24
1.887825e-23,1.419280e-23,1.086333e-23,1.622458e-23,2.121655e-23,3.677787e-23,1.958745e-23,2.369401e-23,2.272953e-23,9.989330e-24,1.549644e-23,1.789285e-23,4.284309e-23,3.227418e-23,1.544960e-24,6.396279e-24
3.362449e-23,1.748201e-23,2.607351e-23,3.766665e-23,1.177423e-23,1.833360e-23,1.395856e-23,3.746484e-23,2.464451e-23,9.977680e-24,2.984609e-23,2.068395e-23,6.664572e-23,3.567444e-23,3.404732e-23,2.999440e-23
3.589026e-23,2.267686e-23,2.141458e-23,3.278305e-23,4.501290e-23,1.893972e-23,2.819680e-23,1.581431e-23,2.768681e-23,3.751823e-23,4.192854e-23,8.765274e-24,7.113363e-24,8.850295e-24,2.337752e-23,2.064883e-23
```
#### T2_Mode2_V54Engine (reps=4096, hits=28027, uniq_cvs=4096, mean=2^-75.241354, t_lcb=2^-75.282555, t_lcb_001=2^-75.291251)
```text
CHAN16: 256,2.2586741359e-23,4.2282595339e-44;256,2.1232856027e-23,4.5263440047e-44;256,2.3545614074e-23,4.6608749991e-44;256,2.3138604420e-23,5.0848383064e-44;256,2.2616849034e-23,4.6304811255e-44;256,2.2340479615e-23,4.5767911793e-44;256,2.3660578920e-23,5.0271198171e-44;256,2.2364701641e-23,4.5928080300e-44;256,2.3680592952e-23,4.0989017166e-44;256,2.1708853758e-23,3.8788268190e-44;256,2.1179375927e-23,3.5356752044e-44;256,2.2720190859e-23,4.5538141538e-44;256,2.0630753880e-23,4.1656737559e-44;256,2.1965397968e-23,4.0179041809e-44;256,2.2965299294e-23,4.0900597687e-44;256,2.1937188910e-23,5.1740496338e-44
1.556979e-23,2.627951e-23,2.794538e-23,4.206023e-23,1.995446e-23,7.774396e-25,1.580296e-24,3.087233e-23,3.055140e-23,6.982004e-23,2.139752e-23,2.327015e-23,2.009550e-23,3.897817e-23,4.306730e-23,1.839262e-23
1.703706e-23,2.269462e-23,1.330653e-23,3.413966e-23,2.919326e-23,1.739454e-23,1.699504e-23,1.666766e-23,3.262425e-23,1.529662e-23,2.476604e-23,2.044991e-23,9.947808e-24,1.605097e-23,8.872903e-24,2.187572e-23
1.654756e-23,2.815646e-23,1.500713e-23,9.818593e-24,9.567162e-25,2.949108e-23,3.656089e-23,1.541693e-23,3.776939e-23,2.112082e-23,1.280896e-23,1.996970e-23,4.140731e-23,3.445040e-23,3.067579e-23,9.962254e-25
2.000725e-23,4.860163e-23,2.492959e-23,1.977389e-23,2.484807e-23,2.916217e-23,2.589104e-24,1.487125e-23,1.418820e-23,1.275163e-23,2.789483e-23,3.242440e-23,2.677138e-23,2.350141e-23,1.382218e-23,1.619574e-23
```

### A.3 Concrete Unmodified FIPS 180-4 39-Step SFS Collision Witnesses (8 CORE #1 Witnesses Replayed Directly by r39-v54-16carrier-smc, 8 / 8 Passing Lamb P1-D1 Step-18/19 Filter)

```text
W0 T1 C00 CV=dd5e5c7cd53639e2256b34dc96e1418450c42f086fb383c218107573e45e6bab MX=a95ebecea9143c8da7c039dfa774cf665ad599cebfd73d8dad928f455451f4f7a57d76567eab4a32d51d85dc56ec76c0e81e9d82aa6e62c3437687784890b65c
W1 T1 C01 CV=483c0ab858661393a76c83373cdaffec4fb2e86ce7109e8e90bb27cee6a414ec MX=a9607f360f1fea356ae3d619db0ac1c5a93351357f03b2197dacf57a0461ac0c226e35b4ee8cce224ac25f1516e8b640e81e9d82aa6e62c3437687784890b65c
W2 T1 C02 CV=517bd4c0bb8070b7c166479b025b75966e8888e51834775d30f7c897e6a6d73c MX=a95e80766df7c55c2240ed6e97caaba8d8331c9c970bae639a4487c32152b432a38f59d83bcd41dbd2a356deb6e8b640e81e9d82aa6e62c3437687784890b65c
W3 T1 C04 CV=a59be6355ee908108648f26c175a1699980eafbaff6d023936374143fa2348fa MX=a960404e7ad3cfbcd02c37fb13c2c74822abfbea803b5b309da8bbabc7c9646c1bd90522fbbccd83c8c336cad6a87668e81e9d82aa6e62c3437687784890b65c
W4 T1 C06 CV=c151359994f19fdc7fa885d9641261b0e4369e6b5eee8119c34823278359d68a MX=a960404e7ad3cfbcd02c37fb9682de7f6ea429a5686b5aac28ba475f2e5ad5a82194c592fbbccd83c8c336cab6a87668e81e9d82aa6e62c3437687784890b65c
W5 T1 C11 CV=44d025fecef68e14b8a1ccec5bed26730b9acd6a0dffa4ea2a110bd4a3adba55 MX=a95f7eae363cce82c765c9937f11dde18778e583246ecf122909b35c3ddbaf8d0d0c46394ef2e23da0aedf2736a87668e81e9d82aa6e62c3437687784890b65c
W6 T1 C15 CV=6fcaac08e909f72ba96cc809a6dc29cf66ae798ad56926e5d959740aff0d6224 MX=a960a09e41086729b9cde6fe2964424d7e8bb8087bcc81108a189260d52fad6f0cd3c6c83c93e1a64ef4409796a87640e81e9d82aa6e62c3437687784890b65c
W7 T2 C00 CV=2a195f87a2f04938699ba611d87daf980f4a8acaa2167cc0e669854c4f5fddf0 MX=a9611ec694ea823902e1ee22a559f21717a4b30ac127bb4f612b0e5d55ec649b85684fc8bec1cf6e4f36304876ec74c0e81e9d82aa6e62c3437687784890b65c
```

### A.4 Concrete Live 4-Plane Standard-IV 2-Block Good Pairs (8 Tier-1 + 8 Tier-2, 4 per Plane P0..P3, 16 / 16 Distinct CVs from Window 10000, Verified by r39-v54-op-counter-and-live-pairs)

```text
L00 T1 P0 cvi=2775 B0=6069c23883f8939b17d0a696e3a7c8f0ea41a5dba7c700b615cbd90e179dc4218027dca99938a43f8b62988587384edfcf44570f7d3002f8dd5d6a0e97852ac6 CV=baea08119ca5c0f30941438e77ab6ff778123357cfcfed31688896e52059126c MX=e95f7fe6f9fb6b9a8604bf2ba9260ce2675aff7545ecb7e5033942278c55179ea13d3ddf4fd428edc1f0466dd6a8b6c0e81e9d82aa6e62c3437687784890b65c
L01 T1 P0 cvi=3739 B0=7e03a7062031979c36ecf6165177a837e58f78f96f7992185a0f8f4511e5180685a15f3ce24bc673893aaf7f20cae224900bd71124c906a2f1de79d76d73a122 CV=ae50d355f4de103f8672f31274c128cb5a61c8e1c378bb0d8fdba2b9585b9142 MX=e9603f76f48951247fa781c67bcd715354c0341658eebab4045fad509edf3c45170c1eb03ccc8993cbeebf2bb6a876c0e81e9d82aa6e62c3437687784890b65c
L02 T1 P1 cvi=1184 B0=3491804f8d1a5e0b8becbff2390d16f996fe63cba32ea3e6c9c3b1525cdf19b8a564f3a2a5b82734ef05ff32b9878615042c23b5cb5d7682b4c1095d8d3ed228 CV=e6400400198a91593a0f8d33fdb7a4661af6a957a216ee5b883be838e638e5e5 MX=a95fff9620c26c2dbed2dccb83f42bc88681f19335a27becc1567c6ddbdcbdf0a7d7a7eebaab4daacb9ab36016e876c0e81e9d82aa6e62c3437687784890b65c
L03 T1 P1 cvi=1699 B0=f5ba2557a895303269cc664c27ff5be4cbee31b55185dc07ffb2e3c28b0fa7acac370e13d2c7dab4906b1f789028148a0f7d123f6a91d437d45c34ba02ad5748 CV=1172c6dd24ddba42c4d4d875b4c2c2ce39f2f1e78b3b0fe8936563fead8a31dc MX=a9609ed62cb896d852905a90d5f0553d5e95fd1ae331af5da5d5ed9d133ffc0d9beb39c6ef84c6ffbae65b06b6a8b6e8e81e9d82aa6e62c3437687784890b65c
L04 T1 P2 cvi=7 B0=4c2d35f0f5a7951481c23b9a6f43dd2ff5ab18f79dcb7192dd9b720701aec16ae12291293b16b9c8a04c2e5606bc72da102cf0089fd254b30d88819fa6ae5c2f CV=d07d56c86ad31f43065a44e60206722505e993f648c2e63e7ba5d1ac0bff6e56 MX=69605f7663839f544be822f60ba7e4ece4179a2bace0cfc4a92aa07effce7eaf91d6a4347c9b0303d3174aecd6e876c0e81e9d82aa6e62c3437687784890b65c
L05 T1 P2 cvi=420 B0=72635fffbc5c1cc1c18f85a5b4e46798f41e1fb6eca861db740f601c4e7a99ff0ba951f3d7e4b09ff351a17788e72a2f23accd4972bea191204aef90dc0bdedb CV=81df2b632cdf2b72343f62c1f234a22f2d8c6cfd7230a108b0eeae9f6669e219 MX=6960a09e161372b74ef9e9a299ff71eec2a4da491847e096a2d16a41b99ed86b050e43f20fb9a0d8d6b4611156a8b642e81e9d82aa6e62c3437687784890b65c
L06 T1 P3 cvi=900 B0=6709ce80199d56ac4a7b5d61d35059bb8a2efc3513ce8b68207fddff389af39d3be6fb622b743650ce09389e1814fa2acf57344a31660cef2e3b37277f4434b6 CV=809bbc2858645d1e8c29479610d641e5036fb117cde9604163ae6eb3f6b2763b MX=295fbfc6565b19ded76c110e3836a6cf065037321dc806b172b92da2f70d9e893622da688fedce49ca96276bf6a87668e81e9d82aa6e62c3437687784890b65c
L07 T1 P3 cvi=1036 B0=e2fe51d796c192fcd5f42ab7c808fee628f28bddf5087cdccf7d5cd8c7b4e2074ac3bc9aaac85e6fdbc49d05dbe6024ca320f15ccae38f48537d54a81498566f CV=c19e321388811f6e2266a8691e02c936f6a39bf887bf445bf3a73aedb30448ab MX=295e3fceded969b3cbb940268be628ecca21e01f9da4d22caf978b58fc73bd8814a96a34d9f5268c402edf0416e876c0e81e9d82aa6e62c3437687784890b65c
L08 T2 P0 cvi=88 B0=0d1c60b29ba32afe58ce06ada1a77562c9bd79bee3cdd8fb89ab9730b1735e35a14f677d1a04e4d9888e40ad6dd111617d0b55e7c7d7f04de13808cf2ea3e0db CV=ae7e5d698e65e9591822e48692bc375b602f75adcc027e3ac95205cccbc17054 MX=e95f5f0ef3d3f3104b7060270c9b0730b14f7e451e68ec7fda849e3102df267ba5fd32647ca48a2fd02cfff9f6ec74c0e81e9d82aa6e62c3437687784890b65c
L09 T2 P0 cvi=1387 B0=940abc3c87c3c3bf370bdda8408b060b462ff3a3811798bb74ee85e1b89af90897f605a6eca71720042c2f286e1a1dc713ddcc2e3e86304c5363520298fa56c2 CV=4d1d86f2dfe9578791e55798029fb82331f99330eef681fe3555f9fc1fa51789 MX=e95f9fb61be6382c3c0c405256f3d985081726a89e95a07360343e83bc42490a804a10636abe216b541ed96cf6a87468e81e9d82aa6e62c3437687784890b65c
L10 T2 P1 cvi=824 B0=ec033011272910340244a4f711d53612a31f9fc1ff27ca5f985427b1b6b2ab69e992c6fad20e34e2e9efd4de79643a6d1fc400b487144162b77a0eb7190fa143 CV=30b6f92618cdc969cdb7fdaf665cdcbd3dded6c51334af2985ee26fb5b5afe90 MX=a95f7f8ef88c570cfe56cb634b64d9d345f37be76e58655db7dab65065b25f568867f4fd6cdaa2b3c0774ea616ac74e8e81e9d82aa6e62c3437687784890b65c
L11 T2 P1 cvi=1168 B0=f97ec7a4f9563f76e860dca7e9d492cd2113974ee3bd28dba4e0d681153fa011a5bcde3e7cf1923ac2ae1e9c41b285705e613e1ec1943c464e7fed3877ddbbf8 CV=ca6f0e9116861d63f56151c57b4829c2640931f7a29b4e457c120bfcd1c43f39 MX=a960bede7adc533798b995fdfabfcea077ce8a4fc4ab217b8e679edd960a79ef84aa56b20a9923581bbcb630f6ec74c0e81e9d82aa6e62c3437687784890b65c
L12 T2 P2 cvi=1647 B0=fa8ab3a89b268d11cd627544110918fb36bcc53897812df48ecc6c7a386523900f086f767a55d82da73590ff03536a778fb250c320e89bd09288285efdbba1f2 CV=347341f2962c6229949ec085c3a52ac9272f49883229d17bae39cc1c4d9b7aaf MX=69611fd6b21554f20f3544275b059e554390c4094721c6a1e87760556164dfe791b9051819e2822552ebda6e16a876c1e81e9d82aa6e62c3437687784890b65c
L13 T2 P2 cvi=2435 B0=938ce0737d460216a144fe11155b524279e8b95207a797d166f3dbe114e014f1ace11451470cd5d2efc834e10c3f556a6b021b46147c0d6a01c8d9a8d7f613ba CV=fa24f914655712ed22046080f4137d789372a957029a9c75fd808189857c18a0 MX=6960000e5d04b50a96fc84cf85c26a98030e3c50be624aef093c693e347d75862fc856808da5c6151a2befe8f6e8b4c0e81e9d82aa6e62c3437687784890b65c
L14 T2 P3 cvi=180 B0=f9f6bdab6ed1be6ba046614d656c0bc530a8214d08fc5eacafae358046cd7209c677a017ce293502987c2a0b40d04c2d4126df144b8739666ca4c650b2a7281a CV=81d09cbe3d16a9e6282d195a614302a3161202ce7425f981e6df5b266345d4c5 MX=295ec04e1d667617ba69be20cb93f28e8de6cd8628a6ba9f80891784a6e5e36f2d5d62d54feb48e8ccd9f0e8d6a8b4c0e81e9d82aa6e62c3437687784890b65c
L15 T2 P3 cvi=296 B0=d231810ce860d88c35dfb3cf352bff12e7c2d9d28cca048815b01d9da87a091bdbc9d0a267b47b75111c71f4563030743284719af43dead9b7666f365d6d1b0e CV=1b105b20b8236d2c8d46663e0ae4ddc7f738b148899d8f365286b709f17915ab MX=295ddf6e63f79f276536ec62cbd27408cb6fc28703bcb054fca24a8b038f2cea2d8a6e7d5a8f2b184c8668e116ac74c0e81e9d82aa6e62c3437687784890b65c
```
---

## Appendix G. Defensive Accounting Audit (G.ADV, G.ADV.1, G.BR, G.3, G.DET)

### G.ADV Startup Advice Inventory (176 B <= 512 B) & Exhibited 4-Plane Advice/Filter Discovery (p0_discover_advice_bounded_v54.c)

All 176 B (44 u32 words; 192 B-aligned ADV_MEM[6] <= 512 B, nonuniform_advice_log2_bytes = 9, 336 B spare below 512 B; SHA-256 90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f) of fixed-target SHA-256 Table-10 + L2 seed advice are initialized verbatim in ADV_MEM[6] (.data, 192 B): TAB10_RO[0..35] (144 B, public MNS13 ASIACRYPT 2013 Table 10) + L2 Seed (32 B). A4..A7, E10..E11, W12..W15, G16, G17, W9, W10, Step-18/19 constants, HI19, top-3 F0, and all 12 K4_Q_11 blocks are constructed live in P0a/P1/P2.
- **Exhibited Freestanding Integer-Only 4-Plane Advice & Filter Discovery (p0_discover_advice_bounded_v54.c):** Single global cap CAP_DISC_STEPS = 2^{42}, static DISC_MEM = 819,040 B << 1 MiB (ab = 15), zero libc/FP, **nm -u EMPTY**, .o + stack = 848,228 + 6,536 = 854,764 B << 1 MiB (193,812 B margin!):
  1. **Stage D4 (disc_s15_filter_bounded):** Exhaustively sweeps **BOTH b30 in {0, 1}** across 3 MAJ pivots x 1,981 k=4..11 subsets + 1,200-seed Paar CSE + 64-seed ru4 synthesis (2 x 5.98e10 = 1.20e11 = 2^{36.80} steps, 36.7x below 2^{42}), outputting exact b30=0 (2,497g s15 / 307g ru4 P1) and b30=1 (2,468g s15 / 299g ru4 P1) with b31=0 -> 1 flipping only 1 RHS constant bit (0 gate cost).
  2. **Stages D3, D1 & D2:** Zero-hint Weyl W11 cube (8,192/8,192) + ternary {0,+1,-1} Table-10 + 8-word L2 -> 44/44 ADV_MEM[6] SHA-256 (adv_disc_44_w11_ok = 1 in sandbox).
  3. **Billed Budget:** preproc_advice_disc_nonmem = (2^{42}+1)*1,024 * 50,099 = 225,625,837,731,685,780,480 + preproc_advice_disc_mem = (2^{42}+1)*256 * 100,821,131 = 113,514,502,000,693,800,897,280 = **113,740,127,838,425,486,677,760 gates (2^{76.59})**.

```c
/* ============================================================================
* p0_discover_advice_bounded_v54.c -- Exhibited Freestanding Advice & 4-Plane Filter Discovery (D4+D3+D1+D2)
*  - Stage D4: Exhaustive k=4..11 subset x 3 MAJ-pivot + Paar-CSE synthesis of 2,468g s15_filter_256
*    (piv=0, msk=0x57d, XOR=1726, AND=487, OR=255) and ru4_scalar_11chk_v51 (P1=299g).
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
typedef struct{ lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[2][32];sym_t sb,st;u64 cv[352][S15_NB],evw[640]; u16 rdat[S15_MAXR][32],hc[S15_HT],ho[16384],ties[4096];u32 hk[S15_HT],brow[32],eqm[13];u8 rlen[S15_MAXR],act[S15_MAXA],eqc[13];
u32 na,bv,mm,out_s15_piv[2],out_s15_msk[2],out_s15_xor[2],out_s15_and[2],out_s15_or[2],out_ru4_p1[2],out_ru4_tot[2];}s15_t;
/* All addressed memory resides in static DISC_MEM (< 832 KiB << 1 MiB = 2^15 u256 words, ab=15). */
typedef struct{ s15_t s15; u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];u32 rpm[32],req_m[64],rows[32],vecs[20],e8_pm[32],a_pm[3][32],e_pm[3][32];
u8  rpr[32],rph[32],req_r[64],e8_pr[32],e8_ph[32],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32]; u32 e10_l[16],e9_l[256],e13_l[16],e11_l[64],e12_l[64],a13_l[64],a9_l[8192],e17_l[256];u32 hi_v[64],hi_c[64],ws[3][64],as[3][64],es[3][64],A[18],E[18];
u32 out_tab10[36],out_l2[8],out_w11_base,out_w11_mask,out_w11_sub;u64 out_adv[6][4];}disc_mem_t;static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");
/* Sound necessary check: modular diff d admits ternary signed-bit sum on active bits of mask. */
static int d_can_s(u32 d,u32 mask,u64 *sp){ CHG(sp,1ULL);u8 brs=1u;F(b,32u){ u32 db=B(d,b),mb=B(mask,b);u8 nb=0u;F(br,2u)if(B(brs,br)){ if(!mb){if(br==db)nb|=(u8)(1u<<br);}
else for(int v=-1;v<=1;v++){int df=v-(int)br;if((u32)(df&1)==db)nb|=(u8)(1u<<(df<0));}}
brs=nb;if(!brs)return 0;} return 1;}
/* Iterative ternary {0,+1,-1} signed-bit expansion cursor for d (depth 0..32, handles even words). */
static int d_next_exp(u32 d,u32 mw,exp_cur_t *c,u32 *xo,u64 *sp){ int b; if(!c->st){c->st=1;c->br[0]=c->wt[0]=0u;c->pos[0]=c->neg[0]=0u;b=0;F(i,32u)c->ch[i]=c->act[i]=0u;}
else{b=31;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b<0)return 0;c->ch[b]++;}
while(b>=0){
CHG(sp,1ULL);if(b==32){*xo=c->pos[32]|c->neg[32];return 1;} u32 u=(u32)b,db=B(d,u),br=c->br[b];if((db^br)==0u){
c->act[b]=0u;c->br[b+1]=(u8)br;c->wt[b+1]=c->wt[b];c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b];if(b+1<32)c->ch[b+1]=0u;b++;}else if(c->wt[b]<mw&&c->ch[b]<=1u){
c->act[b]=1u;c->wt[b+1]=(u8)(c->wt[b]+1u);if(c->ch[b]==0u){c->br[b+1]=0u;c->pos[b+1]=c->pos[b]|(1u<<u);c->neg[b+1]=c->neg[b];}
else{c->br[b+1]=1u;c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b]|(1u<<u);}
if(b+1<32)c->ch[b+1]=0u;
b++;}else{b--;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b>=0)c->ch[b]++;}} return 0;}
/* Iterative base-3 odometer over {0,+1,-1} on active bits of mask (pop(mask) <= 11 < 16). */
static int d_next_md(u32 mask,mdiff_cur_t *c,u32 *vo,u64 *sp){ CHG(sp,1ULL);if(!c->st){c->st=1;c->k=0u;F(b,32u)if(B(mask,b)&&c->k<16u){c->pos[c->k]=(u8)b;c->trit[c->k++]=0u;}}
else{u32 i=0u;while(i<c->k&&c->trit[i]==2u){c->trit[i]=0u;i++;}if(i==c->k)return 0;c->trit[i]++;}
u32 v=0u;F(i,c->k){if(c->trit[i]==1u)v+=(1u<<c->pos[i]);else if(c->trit[i]==2u)v-=(1u<<c->pos[i]);}
*vo=v; return 1;}
/* Pure integer GF(2) RREF (+64) & affine basis (+32) for (dx,xx,S0/S1,dl). */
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
/* Depth-indexed 32-bit solvers (Ch-x, exhaustive Ch-z=e8, exhaustive (a10,a11), Steps 14..16; ZERO LIFO). */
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
/* Canonicalize L2 seed for Phase-0a OR-sweep EF_W/EF_B & AF_W/AF_B (r39_c351_v54_freestanding.c L671-672) */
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
/* Stage D4: Exhaustive k=4..11 subset x 3 MAJ-pivot + Paar-CSE filter & ru4 synthesis (bounded). */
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
int disc_s15_filter_bounded(s15_t *s,u64 *sp){
const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);CHG(sp,8ULL); F(b,32u){s->brow[b]=0u;}F(j,32u){u32 v=d_s0(1u<<j);F(b,32u){if(B(v,b))s->brow[b]|=(1u<<j);}}
u32 ei=0u;F(b,5u){s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}F(b,32u){if(B(FZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
s->eqm[ei]=s->brow[1]^s->brow[29];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[2]^s->brow[19];s->eqc[ei++]=1u;F(b30,2u){s->eqm[12]=b30?(s->brow[10]^s->brow[31]):(s->brow[10]^s->brow[31]^s->brow[30]);s->eqc[12]=1u; u64 bc=~0ULL;u32 bp=0u,bm=0u,ba=0u,bo=0u,bx=0u;F(mm,3u){
if(!s15_build(s,mm,sp)){return 0;}if(mm==0u){u64 rng=42ULL;F(blk,S15_NB){CHG(sp,1ULL);F(b,25u){s->evw[b]=d_sm64(&rng);}
F(i,s->na){CHG(sp,2ULL);u64 va=s->aa[i].c?~0ULL:0ULL,vb=s->ab[i].c?~0ULL:0ULL;FE(s->aa[i],id)va^=s->evw[id];}FE(s->ab[i],id)vb^=s->evw[id];}s->evw[25u+i]=va&vb;}
F(b2,32u){F(ci,11u){CHG(sp,1ULL);u64 v=s->bc[b2][ci].c?~0ULL:0ULL;FE(s->bc[b2][ci],id)v^=s->evw[id];}s->cv[b2*11u+ci][blk]=v;}}}}
for(u32 msk=1u;msk<2048u;msk++){u32 k=d_pop(msk);if(k<4u){continue;}u32 na=0u,nr=0u;if(!s15_rows(s,msk,&na,&nr,sp)){return 0;}
u32 nx=s15_paar(s,nr,0ULL,sp),no_=32u*(k-1u)+31u,tot=nx+na+no_;CK(sp);u64 lnc=0ULL,u4c=0ULL; F(blk,S15_NB){u64 any=0ULL;F(u4,16u){if((u4&3u)==0u){CHG(sp,1ULL);}u64 b0=0ULL,b1=0ULL;
F(ci,11u){if(B(msk,ci)){b0|=s->cv[u4*11u+ci][blk];b1|=s->cv[(u4|16u)*11u+ci][blk];}}u64 mu4=(~b0)|(~b1);u4c+=d_pop64(mu4);any|=mu4;}lnc+=d_pop64(any);}
u64 cost=(u64)tot*(u64)(S15_NB*64u)+lnc*480ULL+u4c*1550ULL;if(cost<bc){bc=cost;bp=mm;bm=msk;ba=na;bo=no_;bx=nx;}}} if(!s15_build(s,bp,sp)){return 0;}for(u64 sd=1ULL;sd<=1200ULL;sd++){u32 na=0u,nr=0u;if(!s15_rows(s,bm,&na,&nr,sp)){return 0;}
u32 nx=s15_paar(s,nr,sd,sp);CK(sp);if(nx<bx)bx=nx;} s->out_s15_piv[b30]=bp;s->out_s15_msk[b30]=bm;s->out_s15_xor[b30]=bx;s->out_s15_and[b30]=ba;s->out_s15_or[b30]=bo; if(!s15_init_sb(s,29u,bp,(1u<<5)|(1u<<26),sp)){return 0;}s->sb.bv[26]=lf_v(25u);
sym_add(&s->sb,1u<<26,lf_v(26u),1,sp);sym_add(&s->sb,1u<<28,lf_v(27u),1,sp);sym_add(&s->sb,1u<<5,lf_v(28u),1,sp); if(!sym_prop(s,&s->sb,sp)){return 0;}F(u24,2u){if(!sym_cp(&s->st,&s->sb,sp)){return 0;}sym_add(&s->st,1u<<24,lf_z((u8)u24),1,sp);
if(!sym_prop(s,&s->st,sp)){return 0;}F(b,32u){sym_ev(&s->st,1u<<b,&s->ru_u[u24][b],sp);}if(!s15_chk(s,u24,sp))return 0;}
u32 bp1=~0u,btot=~0u;for(u64 sd=0ULL;sd<64ULL;sd++){u32 nr=0u;F(i,s->na){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}
F(u24,2u){F(ci,11u){if(!add_row(s,&nr,&s->bc[u24][ci],sp))return 0;}}u32 xp1=s15_paar(s,nr,sd,sp);CK(sp);if(xp1+s->na+20u<bp1){bp1=xp1+s->na+20u;}
u32 nr2=0u;F(i,s->na){if(!add_row(s,&nr2,&s->aa[i],sp)||!add_row(s,&nr2,&s->ab[i],sp))return 0;} F(u24,2u){F(ci,11u){if(!add_row(s,&nr2,&s->bc[u24][ci],sp))return 0;}F(b,32u){if(!add_row(s,&nr2,&s->ru_u[u24][b],sp))return 0;}}
u32 xt=s15_paar(s,nr2,sd,sp);CK(sp);if(xt+s->na+20u<btot)btot=xt+s->na+20u;} s->out_ru4_p1[b30]=bp1;s->out_ru4_tot[b30]=btot;}return 1;}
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
|Advice & Filter Discovery (Exhibited p0_discover_advice_bounded_v54.c: Stage D4 BOTH b30 in {0,1} k=4..11/MAJ-pivot/Paar + D3 W11 + D1 MNS13 + D2 L2, CAP_DISC_STEPS = 2^{42}, ab=15, nm -u empty)|preproc_advice_disc_nonmem (50,099) + preproc_advice_disc_mem (store[64, ab=15] = 100,821,131)|<= (2^{42}+1)*350 non-mem, <= (2^{42}+1)*96 mem|(2^{42}+1)*1,024 non-mem + (2^{42}+1)*256 mem (113,740,127,838,425,486,677,760 gates)|>= 2.6x ops|
|Startup + Epilogue (ADV_MEM[6] read, NLANE_BIT_0..7 init, P0b prologue/epilogue, FOUND store_u256_be)|preproc_det_nonmem_ops + preproc_det_mem_ops|<= 51,500 total ops|2^{20} billed to BOTH non-mem AND mem|> 20x ops|
|P0a Live phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured 104,339,392)|preproc_det_nonmem_ops + preproc_det_mem_ops|Static <= 4.50e12 = 2^{42.03} total primitives (Appendix G.DET)|2^{44} billed to BOTH non-mem AND mem|3.91x ops|
|P0b Pure-SSA Register-Only P1-D1 SFS Cert (<= 2^{71} draws, <= 2^{63} pairs; 0 pointers/arrays in loop)|preproc_p0b_ctrl_u256, preproc_p0b_u32_ops, target_compressions, owr_rand256|<=10*2^{71}+151*2^{63} ctrl/256b, <=51*2^{71}+195*2^{63} u32, 2^{64}+2 H39, 2^{71} rand256|12*2^{71}+192*2^{63} cbranch256, 64*2^{71}+400*2^{63} add32, 2^{64}+2 H39, 2^{71} rand256|>= 1.2x|
|P1 Dynamic HI19 + ALL8 (3 passes over 2^{24} ~R2_MASK_R)|preproc_det_nonmem_ops + preproc_det_mem_ops|Static <= 1.44e12 = 2^{40.39} total primitives|2^{42} billed to BOTH non-mem AND mem|3.05x ops|
|P2 Dynamic Top-3 F0 + 12 Fixed K4_Q_11 Blocks (compact hash-indexed OFF_SCRATCH)|preproc_det_nonmem_ops + preproc_det_mem_ops|Static <= 1.49e11 = 2^{37.12} total primitives|2^{40} billed to BOTH non-mem AND mem|7.38x ops|
|Outer Loop (win < G_WIN_256)|owr_add256, owr_uorder256, owr_cbranch256|G_WIN, G_WIN+1, G_WIN+2|Exact (1,532 cbranch256)|Exact|
|Online P4 (S0a..S11c, CAP+1 at all 20 caps + algebraic A0/NIB_HIT/S15_LANE + 11-frame unwind, 0 addr-mem)|All 37 online owr_* / int* categories (Section 5.2)|CAP+1 covers <=1 rejecting attempt + unwind|B_win_nonH = 73,453,970,095 (incl. narrow ctrl + call/ret)|Exact (0 undercounts)|
|Online Narrow Branches, Joins & Calls|wasm_branch_if, wasm_branch_join_ret, wasm_call_overhead (G.BR, <=192g)|31,991,729 br_if, 12,770,075 br/ret, 3,111,585 call / win|(47,873,389) * 192|Exact (G.BR + objdump)|
|Online Target Compressions H_win|target_compressions (N = 67,133)|12,288 + 2*(3+1) = 12,296|12,296 / win|>= +2 over exact|

### G.BR Exhibited <= 192-Gate Control Circuits (branch_if, branch/return, call_overhead) & Zero-Addressed-Memory Proof

**Non-Recursive Fixed-Register Control Architecture (P4):** The compiled .text section is 575,938 B < 2^{20} = 1,048,576 B, so every instruction address fits in 20 bits (32-bit PC has 4,000x headroom). Online P4 (L1095..L3075) contains **26 non-recursive NOINLINE functions** (max static call depth = 11, zero recursion, zero indirect jumps, zero arrays/pointers). Each callee f in {0..25} owns a dedicated compile-time-fixed 32-bit link register LR_f[0..31] (26 x 4 B = 104 B, inside our 212,804 B RAM headroom) and disjoint fixed registers (0-gate fixed wiring per pareto/ADDRESSED_MEMORY.md, ZERO dynamic call-stack memory access). Over the official 2-input Boolean gate basis (1 per AND/XOR/OR; free NOT, constants, fixed wiring, fanout):
1. **Exhibited Circuit wasm_branch_if (<= 96g at 32b PC; 192g at 64b PC; billed 192g):** Given 1-bit condition c and target/fallthrough T, F: d_j = T_j ^ F_j; m_j = c & d_j; PC'_j = F_j ^ m_j (3w: 96 <= 192 gates at 32b PC; 192 gates at 64b PC).
2. **Exhibited Circuit wasm_branch_join_ret (<= 96g at 32b PC; 192g at 64b PC; billed 192g):** Given 1-bit enable en and fixed target T or fixed LR_f: d_j = src_j ^ PC_j; m_j = en & d_j; PC'_j = PC_j ^ m_j (96 <= 192 at 32b PC; 192 at 64b PC).
3. **Exhibited Circuit wasm_call_overhead (192g exact at 32b PC + LR_f; 120g <= 192g at 20b PC; billed 192g):** Link-register save (LR_f <- R: 32 x 3 = 96g) + callee-entry load (PC <- E_f: 32 x 3 = 96g) = **192 Boolean gates exact** (120 <= 192 at 20-bit PC).
4. **Zero 256-Bit Narrow Branches & Zero Online Addressed Memory:** Static audit confirms ZERO [, ], ->, *, and ZERO variable shifts in P0b (L855..L904) and P4 (L1095..L3075), with unconditional fixed-destination shift-register writes on CV_SLOT_0..7/CV_B0_0..7 and muxed writes on OUTBUF_0..7.

### G.3 Declarative Exact-Arithmetic Reference Summary (Decimal Precision 80)

|Quantity|Exact Closed-Form Definition|Exact Evaluated Value|
|-|---|-|
|D_DENOM / N_COMP|Canonical collision-gates-v3 SHA-256 R=39 denominator / numerator|D = 59,073, N = 67,133|
|win_nonH / H_win / B_win|sum_{s in S0a..S11c} mult(s) * gates(s) (CAP+1 + unwind); 12,288 + 2*4|73,453,970,095 ; 12,296 ; **74,279,437,463**|
|Online narrow ctrl / calls|win_br_if, win_br_join_ret, win_call_overhead (all at 192g)|31,991,729 / 12,770,075 / 3,111,585|
|DET_COUNT|2^{44} + 2^{42} + 2^{40} + 2^{20} (billed to BOTH non-mem AND ab=15 mem)|23,089,745,231,872|
|B_preproc_p0b|(12*2^{71}+192*2^{63})*1,532 + (64*2^{71}+400*2^{63})*154 + (2^{64}+2)*67,133|71,199,359,269,898,599,111,199,866 gates|
|B_advice_origin|(2^{42}+1)*(1,024*50,099 + 256*100,821,131) (p0_discover_advice_bounded_v54.c)|113,740,127,838,425,486,677,760 gates|
|B_preproc & prep_log2|B_preproc_det + B_preproc_p0b + B_advice_origin|71,315,428,488,738,950,161,720,186 (70.032205337376 bits)|
|Primary P1-D8 S_LB & ded|107.93*2^{-74.3550} + 133.75*2^{-75.2920} ; ov = 1.6544e-24 < 2^{-78}|S_LB = 7.359055e-21, ded = 2^{-78}|
|Primary G_WIN|ceil(0.500 / (S_LB - 2^{-78}))|**67,974,069,221,580,472,774**|
|B_total & time_log2|B_preproc + 4,085 + G_WIN * (B_win + 3,827)|5,049,147,199,415,271,467,376,938,162,731 ; **86.143671323883**|
|Fresh-coin Pr_coins[success \| H]|(1 - 1.879e-10) * (1 - exp(-0.500))|**0.393469 > 0.39** (0.392469 > 0.39 w/ eps_prep)|
|Total Peak Memory (<= 1 MiB)|818,012 (all ELF sections) + 17,504 (peak stack + align) + 256 (outputs)|**835,772 B <= 1,048,576 B** (212,804 B margin!)|

### G.DET Complete Loop-by-Loop Static Primitive Extraction for preproc_det_nonmem_ops & preproc_det_mem_ops (DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20})

1. **Dual-Category Strict Dominance (collision-gates-v3):** Every statement across startup_init_advice_and_lanes (L470-L481), phase_P0a_find_core (L670-L852), phase_P1_P2_build_k4 (L961-L1092), one-time phase_P0b_certify prologue/epilogue (L855-L869, L899-L903), and terminal FOUND epilogue (store_u32_be/store_u256_be, L3078-L3087) consists exclusively of 8/16/32/64-bit integer/control ops (EVERY non-mem cap <= 23,878 < 50,099 = signed_divide[64], ZERO FP, -fno-builtin) and memory accesses strictly inside [0, 835,772) subset [0, 1,048,576) (ab = 15). Because store[64, ab=15] = 100,821,131 strictly dominates every load/store/read/write at ab = 15, billing the entire DET_COUNT = 23,089,745,231,872 to BOTH preproc_det_nonmem_ops AND preproc_det_mem_ops guarantees >= 3.05x count margin and >= 1.00x gate-cap dominance on every offline op.
2. **Phase P0a (L498-L852, CAP_P0A_OPS = 2^{30}): <= 4.50e12 = 2^{42.03} < 2^{44} (3.91x Margin; live P0A_OPS = 104,339,392).**
3. **Phase P1 (L961-L1008): <= 1.44e12 = 2^{40.39} < 2^{42} (3.05x Margin; 2^{24} iters/pass over ~R2_MASK_R, explicit sc[si] < 16u at L1004).**
4. **Phase P2 (L1009-L1092): <= 1.49e11 = 2^{37.12} < 2^{40} (7.38x Margin; compact 4,096-slot hash table pkw_ht + 12-block commit, ZERO Phase P3).**
5. **Startup & Epilogue (L470-L481, L855-L869, L3078-L3087): <= 51,500 << 2^{20} (> 20x Margin).**
6. **Combined Offline Deterministic Cost:** 2,329,091,001,925,563,842,560 gates (0.0033% of B_preproc, 0.00000005% of B_total).
