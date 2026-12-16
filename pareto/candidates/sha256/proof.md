# 39-Step SHA-256 Ordinary Collision via Zero-Addressed-Memory Double-Claw v5.4 (time_log2 = 86.143671323883, memory_log2_bytes = 20)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (sha256-r39-prefix-v1: FIPS 180-4 39-step prefix, Standard IV, full padding, 256-bit digest) under **collision-gates-v3 / hashsmash-gate-tm-v3** achieving **time_log2 = 86.143671323883** within **<= 1 MiB (1,048,576 B) total memory** using **single-core CORE #1 (id=351, G17 = 0x71e9ba98)**. (baseline_improved = "sha256-r39-nominal-v2" is a schema-required nominal-reference-only identifier.)

**Zero Online Addressed Memory + 6 Stacked Combinational & Statistical Levers (-0.61 bits vs v5.1.3 86.754369):** Under collision-gates-v3, ab = 15 RAM accesses cost 25.17M–100.82M gates. Double-Claw **v5.4** executes online phase P4 and certification phase P0b with **ZERO pointers (*, ->), ZERO array indexing ([...]), ZERO variable shifts, and ZERO online addressed-memory ops**, stacking six orthogonal improvements on single-core CORE #1:
- **4x (b31, b30) pat_wire Super-Sharing (-14.16B gates/win):** Every CV's H39 + fused 8-block Stage-1 s1_v5_8blk + S0/S1/Maj/Ch inside push_a0_4planes is shared across **all 4 top-2-bit planes P0..P3 ((b31, b30) in {00, 01, 10, 11})**, cutting CVs/window 4x (49,152 -> 12,288), cutting FLUSH calls 4x (12,305 -> 3,085), and using exact k=8 (msk=0x57d) Paar s15 circuits for b30=0 (2,497g) & b30=1 (2,468g) with 1-bit RHS polarity flip across b31.
- **Lamb P1-D1 Exact Row-18 Pre-Filter + Register-Only P0b Inversion & Lamb P1-D8 Step-18 Stopping (+14.1% yield, -3.35B online H39, 4,000x cheaper P0b):** Lifting 1-per-CV stopping from Step 17 to Step 18 (P1-D8) recovers all a3-mates and multi-plane hits per CV; filtering W_18(a_3) against the exact 9-bit E18 carrier mask + Step-19 dE19==0xfff80020 && dA19==0 (0% FN on all 16 disjoint carriers!) cuts online H_win from 49,986 to 12,296 (<= 4 full 39R tests/window) and collapses P0b from 2^{81.5} to 2^{69.98} gates.
- **Unrolled 16-Nibble Zero-Skip Drain (drain_limb_64_p0..p3, -0.97B gates/win):** Replaces per-bit loops with unrolled 4-bit nibble zero-skipping (and8(any, 0xf) != 0), invoking drain_nib_p* only on non-zero nibbles (<= CAP_S15_U4 + 1 algebraically).
- **4-Stream Lockstep Mid Claws (eval_stage2_4s_mid_4blk, -1.03B gates/win) + Stage-2 Algebraic P26/P27/P28/c16 Elimination:** Promotes (r0_0 & 7)==0 && (r0_0 & 0x78) not in {0, 0x78} from 2x half-kernels to a single 4-stream lockstep kernel with exhaustively proven 2^{19} worst-case op bounds.
- **Compact Hash-Indexed OFF_SCRATCH (-413 KiB .bss):** Shrinks total peak RAM from 1,010,828 B to **835,771 B <= 1,048,576 B** (**212,805 B = 207.8 KiB headroom!**).
- **High-Precision Strictly Disjoint Calibration (16,384 Held-Out + 7 x 4,096 Distinct-CV SMC + 8,192-Win Same-CV Theorem 4 Cert):** Tightens Maurer–Pontil yield & df=4,095 Student-t LCBs, and closes same-CV dependence & bounded moments empirically (100.66M CVs, 288,872 siblings, ded_within = 2^{-80.2304} < 2^{-78} by 4.69x).

### 1.1 Claimed Resource Summary (collision-gates-v3)

- **time_log2:** **86.143671323883** (absolute_gate_work_bound = 5049147199415271467376938162731, D = 59,073, N = 67,133, G_WIN = 67,974,069,221,580,472,774, B_win = 74,279,437,463, H_win = 12,296, 0 online addressed-memory ops).
- **memory_log2_bytes:** **20** (835,771 B <= 1,048,576 B, 212,805 B headroom incl. ALL ELF alloc sections .text/.rodata/.data/.bss/.eh_frame/.comment/.note.gnu.property = 818,011 B + worst-case call-chain stack incl. 32B dynamic alignment 17,504 B + caller out_m0/m1 256 B; gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized, nm -u: independent_uniform_random256 only; Section 4.1).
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
1. **Exact FIPS 180-4 Big-Endian Output Serialization (L2423-L2432):** pk2(a, b) packs logical SHA-256 words into u64 limbs (OUTBUF_0..7), matching compress39_reg. On terminal FOUND, find_sha256_r39_collision calls store_u256_be -> store_u32_be writing [v>>24, v>>16, v>>8, v] for all 32 words of out_m0 and out_m1, endian-independently.
2. **Blocks 1, 2 & 3 (Full Padding):** Identical out_m0[0..63] == out_m1[0..63] yields identical CV = compress39(IV, B_0); compress39_reg(CV, M_1) == compress39_reg(CV, M_1') yields identical CV_2; identical FIPS 180-4 padding block P_pad = 0x80 || 0x00^55 || 0x0000000000000400 yields SHA256_39(out_m0) == SHA256_39(out_m1) with out_m0 != out_m1.
3. **Fresh-Coin Super-Windows & Lamb P1-D8 Step-18 Stopping:** Each Super-Window win in {0, ..., G_WIN - 1} draws W_CV = 12,288 fresh i.i.d. uniform B_0 blocks (evaluating all 4 (b31, b30) planes = 49,152 plane-CV equivalents) and resets all 20 hard-cap counters to 0, making all G_WIN Super-Windows strictly i.i.d. Inside run_full_r39_test, executing the first Step-18/19-passing full 39-step test for a CV sets CV_SLOT_k.done = 1 via set_cv_done(cv_tag) (<= 1 full 2x compress39_reg test per CV; exact within-CV suppression/overlap bounded explicitly in Theorem 4!).

---

## 3. Algebraic Core & Self-Contained Combinational Zero-Memory Proofs

### 3.1 Dynamically Constructed Steps 4..15 Core (id=351), Two-Tier ALL8 Event & 16 Disjoint Carriers (120/120)

At startup, phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured P0A_OPS = 104,339,392) dynamically constructs CORE_351 directly from the 176 B Table-10 + L2 seed in ADV_MEM[6] (overlaid in compact OFF_SCRATCH.p0a), uniquely determining:
A4 = 0xd491068f, A5 = 0x5e52d03d, A6 = 0x738fa869, A7 = 0xcaefbac9, E8 = 0x899478a0, E9 = 0xb227eff1, E10 = 0x9e2b27ed, E11 = 0xff01b8e4, W12 = 0xe81e9d82, W13 = 0xaa6e62c3, W14 = 0x43768778, W15 = 0x4890b65c, G16 = 0xbca1c321, G17 = 0x71e9ba98, plus W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640} and exact Step-18/19 constants E18_BASE_0, A18_BASE_0, CORE_A16/16P/17_0, CORE_E16/16P/17_0/17P_0, CORE_DA15, CORE_DE15 (L700-L707), passing p0a_verify_19, with DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0].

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

*Disjointness & Zero-FN Step-18/19 Proof (120 / 120 + 0% FN):* Every pair (C_i, C_j) (i < j) differs in an explicit fixed-bit or XOR coordinate (120 / 120 verified in r39-v54-16carrier-smc). Moreover, every C_i (i=0..15) requires (E18 & 0x80829d01) == 0x00020000, dE19 == 0xfff80020, and dA19 == 0, so Lamb's P1-D1 filter filter_step18_good_pair (L1876-L1900) and phase_P0b_certify (L1890-L1897) have **provably 0% false negatives on all 16 disjoint carriers** (and pass exact fraction 73,216 / 2^{32} = 143 / 2^{23} = 2^{-15.840129} exhaustively over all 2^{23} valid E18 patterns!).

### 3.2 Theorem 1 (4x (b31, b30) F_9 Super-Sharing, s1_v5_8blk & k = 8 4-Plane Combinational Stage-1.5 Filter)

1. **Exact 4-Plane (b31, b30) F_9 Zero-Borrow Surface & Super-Sharing (push_a0_4planes, L2316-L2332):** For any plane pl = (b31 << 1) | b30 in {0, 1, 2, 3}, define pat_wire_p(a, pl) = (pl << 30) | 0x3ffc0e07 | ... (11 variable bits {3..8, 13..17}) and projB_p(b, pl) (24 free bits 0xf77be9f9, linear constraints b1 = b29, b2 = ~b19, and b10 = b31 ^ (0 if b30 else b30_bit) ^ (1 ^ b31_plane)). Every plane satisfies F_9(pat_wire_p(a, pl) - projB_p(b, pl)) identically (100%, 32,768/32,768 verified in r39-v54-gate-ledger-and-ram). Crucially, changing (b31, b30) shifts a0s = c9 - pat_wire_p and e0s = a0s + ce0 ONLY in bits 30..31, leaving bits 0..29 of a0s, e0s, maj32(a0s, cv0, cv1), ch32(e0s, cv4, cv5), AND bits 0..4 of Xv (s1_v5_8blk Stage-1 hit mask!) **100% IDENTICAL across all 4 planes**, while shifting S0(a0s) and S1(e0s) solely by constant XOR masks (0x20040200/0x10020100 and 0x02100040/0x01080020, select32 on a0s[30], e0s[30])! Thus push_a0_4planes computes S0/S1/Maj/Ch ONCE and pushes all 4 planes BP_XV_P0..P3 simultaneously (4x fewer H39, s1_v5_8blk, FLUSH, and COPY_COSET calls!).
2. **Exact Bit-Sliced k = 8 Paar Stage-1.5 Filter (b30=0 2,497g & b30=1 2,468g, 0 Addressed Memory!):** **Stage D4 (disc_s15_filter_bounded) of p0_discover_advice_bounded_v54.c (Appendix G.ADV, charged under global CAP_DISC_STEPS = 2^{42})** exhaustively sweeps BOTH b30 in {0, 1} across 3 MAJ pivots x 1,981 k=4..11 subsets + 1,200 Paar tie-breakers (2 x 5.98e10 = 1.20e11 = 2^{36.80} << 2^{42}), yielding piv=0, msk=0x57d for BOTH: s15_filter_256_p{0,2} (b30=0: 1,767 X + 475 A + 255 O = 2,497g + 24b sub = 1,767 X + 491 A + 270 O) and s15_filter_256_p{1,3} (b30=1: 1,726 X + 487 A + 255 O = 2,468g + 24b sub = 1,726 X + 503 A + 270 O), with b31=0 -> 1 flipping only 1 RHS polarity (0 gate overhead!). Exhaustively verified **0 / (4 x 524,288) FN** in r39-v54-e2e-claw-kernel.
3. **16-Nibble Zero-Skip Drain + Inlined Split-Phase ru4_eval_p0..p3 (307g/462g b30=0, 299g/442g b30=1):** Unrolled drain_limb_64_p* skips empty 4-bit nibbles via and8(any, 0xf) != 0 (S3c_nib_chk, ZERO loop counter/join); non-zero nibbles call drain_nib_p* (<= CAP_S15_U4 + 1 algebraically) with inlined ru4_eval_p* Phase 1 (<= 307g, single if (o1(res.ok0, res.ok1))), verified 0 FN / 4 x 524,288 & 0 FP / 4 x 4,096 in r39-v54-e2e-claw-kernel.
4. **0-Gate Fixed-Shift Equivalence of u256_shl1_in (Conservatively Billed 4 x int1.or):** Each push_a0_4planes shifts 115 fixed-address 256-bit globals (100 BP_XV_P0..3 + 11 BP_A0 + 3 BP_CV + 1 BP_VAL) via u256_shl1_in (0-gate fixed wire re-indexing in hardware, conservatively billed 4 x int1.or = 4g -> 460 x int1.or per S2_a0_push_4p; Section 7.1 gives 64g/256g sensitivity!).

### 3.3 Theorem 2 (4-Block Lockstep Stage-2 with 4s-Mid, u16 pick16_b & Zero-Table Algebraic Stage-3)

1. **3-Coset × 4-Block Lockstep Stage-2 + eval_stage2_4s_mid_4blk (L1309-L1792):** Offline phase_P1_P2_build_k4 dynamically builds (HI19_0_R, HI19_1_R) = (0x2f2bf, 0x2f2b7), top-3 F_0 cosets (0x008d17b4, 0x008d1814, 0x008d17f4), and 12 fixed K4_Q_11 blocks (VMASK pop = 182). Stage-2 promotes mid-class claws (r0_0 & 7)==0 && (r0_0 & 0x78) not in {0, 0x78} (cat4 == 4) into eval_stage2_4s_mid_4blk (804 X + 300 A + 208 O, saving -1.03B gates/win vs 2s_fast_half) and eliminates redundant P26/P27/P28/c16 ops. EVERY Stage-2 site (S5a, S6a..S6e) is charged at its **100% exhaustively proven worst-case maximum over all 2^{19} = 524,288 c2h inputs** (0% estimation!).
2. **u16 Quarter-Limb pick16_b (45g, 0 Var-Shifts) & Algebraic Stage-3 (kp -> 8/16 a3):** Identical zero-table architecture as v5.1, verified 16/16 (pick16_b) and 2,048/2,048 (alg-S3) in sandbox.

---

## 4. Complete Freestanding Architecture, <= 1 MiB Memory Audit & Verbatim C Engine (P0..P4)

### 4.1 Exact Static Memory Map (835,771 B <= 1,048,576 B = 2^{20} B, 212,805 B = 207.82 KiB Headroom!)

The verbatim freestanding C source in Section 4.2 (2,451 lines, 233,654 B, SHA-256 67fc57367c9839a58fa707ca0fd040bd9e1d8749887634dd5428f51745432c8b) compiles with **ZERO edits and ZERO warnings** under gcc (Ubuntu 13.3.0) -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized (nm -u: **independent_uniform_random256 ONLY!**). Static syntax audit confirms **ZERO [, ZERO ], ZERO ->, ZERO * pointer dereferences, ZERO non-constant shifts, and ZERO floating-point ops** across ALL of phase_P0b_certify (L714..L761) and ALL of online P4 (L939..L2421)!

|Memory Region / ELF Section|Size (Bytes)|Size (KiB)|Purpose / Audit Note|
|-|-:|-:|-|
|OFF_SCRATCH (union { p0a_scratch_t; p12_scratch_t; })|211,760|206.80|Compact hash-indexed .bss offline-only scratch (-417 KiB vs v5.1; NEVER read/written in P0b or P4!)|
|Named fixed-global online state (.bss excl. OFF_SCRATCH)|26,492|25.87|K4_C0..C2 + CUR_B0..B3 + 4-plane BP_XV_P0..3 + DR_* + S2P/S2M/S2_H/S2D + shift-reg CV_SLOT_0..7/CV_B0_0..7/OUTBUF_0..7 (total .bss = 238,252 B)|
|.data (ADV_MEM[6])|192|0.19|176 B active Table-10 + L2 seed payload (+ 16 B 32B align, <= 512 B, nonuniform_advice_log2_bytes = 9)|
|.text + .rodata + .rodata.cst32|576,417|562.91|.text = 575,937 B (static ELF code footprint counted in memory_log2_bytes = 20; structured control is priced via published operation_gate_caps_v7.control, NOT a runtime ROM lookup — see G.BR), .rodata = 416 B, .rodata.cst32 = 64 B|
|.comment + .note.gnu.property + .eh_frame|3,150|3.08|.comment = 46 B + .note.gnu.property = 32 B + .eh_frame = 3,072 B -> **ELF total (size -A) = 818,011 B**|
|Worst-Case Call-Chain Stack (-fstack-usage + 32B dyn align)|17,504|17.09|416 + 328 + 112 + 32 + 16520 + 96 = 17,504 B (find_sha256_r39_collision -> run_r39_v54_online_window -> push_s1_all8 -> flush_batch_v54 -> s15_filter_256_p0)|
|Caller Output Buffers (uint8_t out_m0[128], out_m1[128])|256|0.25|Caller-owned 2 x 128 B = 256 B output buffers receiving FIPS 180-4 big-endian (M_A, M_B)|
|**TOTAL PEAK ALLOCATED MEMORY (ALL ELF + STACK + OUTPUTS)**|**835,771**|**816.18**|**212,805 B (207.82 KiB) SAFETY HEADROOM BELOW 1,048,576 B = 2^{20} B (ab = 15 covers ENTIRE machine!)**|

### 4.2 Complete Verbatim Freestanding C Source (r39_c351_v54_freestanding.c, 2,451 Lines, ZERO Edits)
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
typedef uint64_t u256_v __attribute__((vector_size(32)));
typedef union{u256_v v;struct{u64 w0,w1,w2,w3;};}u256_t;
typedef struct{u64 w;u32 pk;u32 pad;}pkw_t;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE      static __attribute__((noinline))
#define FOUND         1
#define NOT_FOUND     0
#define CAP_ABORT     3
ALWAYS_INLINE u1  not1(u1 a){return (u1)(a ^ 1u);}
ALWAYS_INLINE u1  x1(u1 a,u1 b){return (u1)((a ^ b) & 1u);}
ALWAYS_INLINE u1  a1(u1 a,u1 b){return (u1)((a & b) & 1u);}
ALWAYS_INLINE u1  o1(u1 a,u1 b){return (u1)((a | b) & 1u);}
ALWAYS_INLINE u1  eq1(u1 a,u1 b){return (u1)(((a ^ b) & 1u) ^ 1u);}
ALWAYS_INLINE u1  select1(u1 s,u1 a,u1 b){return s ? a : b;}
ALWAYS_INLINE u8  add8(u8 a,u8 b){return (u8)(a + b);}
ALWAYS_INLINE u8  sub8(u8 a,u8 b){return (u8)(a - b);}
ALWAYS_INLINE u8  and8(u8 a,u8 b){return (u8)(a & b);}
ALWAYS_INLINE u8  xor8(u8 a,u8 b){return (u8)(a ^ b);}
ALWAYS_INLINE u16 add16(u16 a,u16 b){return (u16)(a + b);}
ALWAYS_INLINE u16 sub16(u16 a,u16 b){return (u16)(a - b);}
ALWAYS_INLINE u16 and16(u16 a,u16 b){return (u16)(a & b);}
ALWAYS_INLINE u8  select8(u1 s,u8 a,u8 b){return s ? a : b;}
ALWAYS_INLINE u16 select16(u1 s,u16 a,u16 b){return s ? a : b;}
ALWAYS_INLINE u32 select32(u1 s,u32 a,u32 b){return s ? a : b;}
ALWAYS_INLINE u64 select64(u1 s,u64 a,u64 b){return s ? a : b;}
ALWAYS_INLINE u1 pick16_b(u16 w,u16 l4){
 u8 x8=select8((u1)((l4>>3u)&1u),(u8)(w>>8u),(u8)w);
 u1 b2=(u1)((l4>>2u)&1u),b1=(u1)((l4>>1u)&1u),b0=(u1)(l4&1u);
 u1 q0=select1(b2,(u1)((x8>>4u)&1u),(u1)((x8>>0u)&1u));
 u1 q1=select1(b2,(u1)((x8>>5u)&1u),(u1)((x8>>1u)&1u));
 u1 q2=select1(b2,(u1)((x8>>6u)&1u),(u1)((x8>>2u)&1u));
 u1 q3=select1(b2,(u1)((x8>>7u)&1u),(u1)((x8>>3u)&1u));
 return select1(b1,select1(b0,q3,q2),select1(b0,q1,q0));
}
ALWAYS_INLINE u16 ctz16(u16 x){return (u16)__builtin_ctz((u32)x);}
ALWAYS_INLINE u32 ctz32(u32 x){return (u32)__builtin_ctz(x);}
ALWAYS_INLINE u64 or64(u64 a,u64 b){return a | b;}
ALWAYS_INLINE u64 pk2(u32 lo,u32 hi){return (u64)lo | ((u64)hi << 32);}
ALWAYS_INLINE u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}
ALWAYS_INLINE u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}
ALWAYS_INLINE u256_t u256_ones(void){return u256_mk4(~0ULL,~0ULL,~0ULL,~0ULL);}
#define vx u256_xor
#define va u256_and
#define vo u256_or
#define vn u256_not
#define vxn u256_xnor
#define vz u256_zero
#define v1 u256_ones
ALWAYS_INLINE u256_t vn(u256_t a){u256_t r;r.v=~a.v;return r;}
ALWAYS_INLINE u256_t vx(u256_t a,u256_t b){u256_t r;r.v=a.v ^ b.v;return r;}
ALWAYS_INLINE u256_t vxn(u256_t a,u256_t b){u256_t r;r.v=~(a.v ^ b.v);return r;}
ALWAYS_INLINE u256_t va(u256_t a,u256_t b){u256_t r;r.v=a.v & b.v;return r;}
ALWAYS_INLINE u256_t vo(u256_t a,u256_t b){u256_t r;r.v=a.v | b.v;return r;}
ALWAYS_INLINE u256_t u256_dm_or(u256_t a,u256_t b){u256_t r;r.v=~((~a.v) & (~b.v));return r;}
ALWAYS_INLINE u1 u256_nz(u256_t v){return (u1)(or64(or64(v.w0,v.w1),or64(v.w2,v.w3)) != 0ULL);}
ALWAYS_INLINE u256_t u256_shl1_in(u256_t v,u1 bit){
 u256_t r;
 r.w3=(v.w3 << 1) | (v.w2 >> 63);
 r.w2=(v.w2 << 1) | (v.w1 >> 63);
 r.w1=(v.w1 << 1) | (v.w0 >> 63);
 r.w0=(v.w0 << 1) | (u64)bit;
 return r;
}
ALWAYS_INLINE u256_t u256_shr32(u256_t v){
 return u256_mk4((v.w0>>32)|(v.w1<<32),(v.w1>>32)|(v.w2<<32),(v.w2>>32)|(v.w3<<32),v.w3>>32);
}
ALWAYS_INLINE u256_t add256(u256_t a,u64 imm){
 u64 s0=a.w0 + imm,c0=(s0 < a.w0) ? 1ULL : 0ULL;
 u64 s1=a.w1 + c0,c1=(s1 < a.w1) ? 1ULL : 0ULL;
 u64 s2=a.w2 + c1,c2=(s2 < a.w2) ? 1ULL : 0ULL;
 u64 s3=a.w3 + c2;
 return u256_mk4(s0,s1,s2,s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a,u256_t b){
 if (a.w3 != b.w3){return (a.w3 < b.w3) ? 1u : 0u;}
 if (a.w2 != b.w2){return (a.w2 < b.w2) ? 1u : 0u;}
 if (a.w1 != b.w1){return (a.w1 < b.w1) ? 1u : 0u;}
 return (a.w0 < b.w0) ? 1u : 0u;
}
ALWAYS_INLINE u1 uorder256_gt(u256_t a,u256_t b){return uorder256_lt(b,a);}
ALWAYS_INLINE u32 rotr32(u32 x,u32 n){return (x >> n) | (x << (32u - n));}
ALWAYS_INLINE u32 S0(u32 x){return rotr32(x,2) ^ rotr32(x,13) ^ rotr32(x,22);}
ALWAYS_INLINE u32 S1(u32 x){return rotr32(x,6) ^ rotr32(x,11) ^ rotr32(x,25);}
ALWAYS_INLINE u32 s0(u32 x){return rotr32(x,7) ^ rotr32(x,18) ^ (x >> 3);}
ALWAYS_INLINE u32 s1(u32 x){return rotr32(x,17) ^ rotr32(x,19) ^ (x >> 10);}
ALWAYS_INLINE u32 ch32(u32 x,u32 y,u32 z){return (x & y) ^ ((~x) & z);}
ALWAYS_INLINE u32 maj32(u32 x,u32 y,u32 z){return (x & y) ^ (x & z) ^ (y & z);}
ALWAYS_INLINE u1 f8_ok(u32 w){return (u1)((s0(w + 0x40000000u) - s0(w)) == 0x087ff000u);}
ALWAYS_INLINE u1 f10_ok(u32 w){return (u1)((s0(w + 0xc0000000u) - s0(w)) == 0x087ff000u);}
ALWAYS_INLINE int f11_tier(u32 w){
 u32 d=s0(w + 0x0601dcd4u) - s0(w);
 if (d == 0x2000be60u || d == 0xe000be60u){return 1;}
 if (d == 0x2000bde0u || d == 0xe000bde0u || d == 0x20013e60u || d == 0xe0013e60u || d == 0x20013de0u || d == 0xe0013de0u){return 2;}
 return 0;
}
extern void independent_uniform_random256(u256_t *out);
u256_t ADV_MEM[6]={
 {.v={0x04c00000087a0ee0ULL,0x3ffc0020d6b97c05ULL,0xfcff00000ff9ff20ULL,0x2949840b088a1120ULL}},
 {.v={0x1006012040040020ULL,0xf8780fe005010000ULL,0xb8080100a0dfb11aULL,0xd9c368f83c3e0000ULL}},
 {.v={0x18b81020807d6401ULL,0x48080100a121feeaULL,0x2a3c9b0844c20000ULL,0x5f263fe680829c01ULL}},
 {.v={0x3bfb001900f021edULL,0x0b027fd800fd7f18ULL,0xc857a13a054017e4ULL,0x1ad6a0e05b1eaa6cULL}},
 {.v={0xa95fcee6dfe78f9eULL,0x03010060c083f6e1ULL,0xb227eff1899478a0ULL,0xef0198e09e2a27e9ULL}},
 {.v={0xa87db919bc4a3990ULL,0xca0accd224b92002ULL,0x0000000000000000ULL,0x0000000000000000ULL}}
};
static const u256_t IV_256={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};
static const u256_t P0B_KQ0={.v={0x923f82a4ab1c5ed5ULL,0x3956c25b59f111f1ULL,0xb5c0fbcfe9b5dba5ULL,0x428a2f9871374491ULL}};
static const u256_t P0B_LIM_T={.v={0ULL,1ULL << 7,0ULL,0ULL}};
static const u256_t P0B_LIM_H={.v={0ULL,1ULL,0ULL,0ULL}};
static const u256_t G_WIN_256 = { .v = { 0xaf5467d0a21e01c6ULL, 3ULL, 0ULL, 0ULL } };
static u32 CORE_A4,CORE_A5,CORE_A6,CORE_A7,CORE_E8,CORE_E9,CORE_E10,CORE_E11;
static u32 CORE_W12,CORE_W13,CORE_W14,CORE_W15,CORE_G16,CORE_G17;
static u32 S1_W14,S1_W15,S1_G16,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE;
static u32 R2_MASK_R,R2_VAL_R,HI19_0_R,HI19_1_R,F9_TGT;
static u32 F0_0_R,F0_1_R,F0_2_R;
static u32 CORE_A16,CORE_A16P,CORE_E16,CORE_E16P,CORE_DA15,CORE_DE15;
static u32 CORE_A17_0,CORE_E17_0,CORE_E17P_0,E18_BASE_0,A18_BASE_0;
static u64 P0A_OPS;
static u256_t NLANE_BIT_0,NLANE_BIT_1,NLANE_BIT_2,NLANE_BIT_3,NLANE_BIT_4,NLANE_BIT_5,NLANE_BIT_6,NLANE_BIT_7,S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7,K4_C0_B0_A0,K4_C0_B0_A1,K4_C0_B0_A2,K4_C0_B0_A3,K4_C0_B0_A4,K4_C0_B0_A5,K4_C0_B0_A6,K4_C0_B0_A7,K4_C0_B0_A8,K4_C0_B0_A9,K4_C0_B0_A10;
static u256_t K4_C0_B0_D1,K4_C0_B0_D2,K4_C0_B0_D3,K4_C0_B0_D4,K4_C0_B0_D5,K4_C0_B0_D6,K4_C0_B0_D7,K4_C0_B0_D8,K4_C0_B0_D9,K4_C0_B0_D10,K4_C0_B0_D11,K4_C0_B1_A0,K4_C0_B1_A1,K4_C0_B1_A2,K4_C0_B1_A3,K4_C0_B1_A4,K4_C0_B1_A5,K4_C0_B1_A6,K4_C0_B1_A7,K4_C0_B1_A8,K4_C0_B1_A9,K4_C0_B1_A10;
static u256_t K4_C0_B1_D1,K4_C0_B1_D2,K4_C0_B1_D3,K4_C0_B1_D4,K4_C0_B1_D5,K4_C0_B1_D6,K4_C0_B1_D7,K4_C0_B1_D8,K4_C0_B1_D9,K4_C0_B1_D10,K4_C0_B1_D11,K4_C0_B2_A0,K4_C0_B2_A1,K4_C0_B2_A2,K4_C0_B2_A3,K4_C0_B2_A4,K4_C0_B2_A5,K4_C0_B2_A6,K4_C0_B2_A7,K4_C0_B2_A8,K4_C0_B2_A9,K4_C0_B2_A10;
static u256_t K4_C0_B2_D1,K4_C0_B2_D2,K4_C0_B2_D3,K4_C0_B2_D4,K4_C0_B2_D5,K4_C0_B2_D6,K4_C0_B2_D7,K4_C0_B2_D8,K4_C0_B2_D9,K4_C0_B2_D10,K4_C0_B2_D11,K4_C0_B3_A0,K4_C0_B3_A1,K4_C0_B3_A2,K4_C0_B3_A3,K4_C0_B3_A4,K4_C0_B3_A5,K4_C0_B3_A6,K4_C0_B3_A7,K4_C0_B3_A8,K4_C0_B3_A9,K4_C0_B3_A10;
static u256_t K4_C0_B3_D1,K4_C0_B3_D2,K4_C0_B3_D3,K4_C0_B3_D4,K4_C0_B3_D5,K4_C0_B3_D6,K4_C0_B3_D7,K4_C0_B3_D8,K4_C0_B3_D9,K4_C0_B3_D10,K4_C0_B3_D11,K4_C1_B0_A0,K4_C1_B0_A1,K4_C1_B0_A2,K4_C1_B0_A3,K4_C1_B0_A4,K4_C1_B0_A5,K4_C1_B0_A6,K4_C1_B0_A7,K4_C1_B0_A8,K4_C1_B0_A9,K4_C1_B0_A10;
static u256_t K4_C1_B0_D1,K4_C1_B0_D2,K4_C1_B0_D3,K4_C1_B0_D4,K4_C1_B0_D5,K4_C1_B0_D6,K4_C1_B0_D7,K4_C1_B0_D8,K4_C1_B0_D9,K4_C1_B0_D10,K4_C1_B0_D11,K4_C1_B1_A0,K4_C1_B1_A1,K4_C1_B1_A2,K4_C1_B1_A3,K4_C1_B1_A4,K4_C1_B1_A5,K4_C1_B1_A6,K4_C1_B1_A7,K4_C1_B1_A8,K4_C1_B1_A9,K4_C1_B1_A10;
static u256_t K4_C1_B1_D1,K4_C1_B1_D2,K4_C1_B1_D3,K4_C1_B1_D4,K4_C1_B1_D5,K4_C1_B1_D6,K4_C1_B1_D7,K4_C1_B1_D8,K4_C1_B1_D9,K4_C1_B1_D10,K4_C1_B1_D11,K4_C1_B2_A0,K4_C1_B2_A1,K4_C1_B2_A2,K4_C1_B2_A3,K4_C1_B2_A4,K4_C1_B2_A5,K4_C1_B2_A6,K4_C1_B2_A7,K4_C1_B2_A8,K4_C1_B2_A9,K4_C1_B2_A10;
static u256_t K4_C1_B2_D1,K4_C1_B2_D2,K4_C1_B2_D3,K4_C1_B2_D4,K4_C1_B2_D5,K4_C1_B2_D6,K4_C1_B2_D7,K4_C1_B2_D8,K4_C1_B2_D9,K4_C1_B2_D10,K4_C1_B2_D11,K4_C1_B3_A0,K4_C1_B3_A1,K4_C1_B3_A2,K4_C1_B3_A3,K4_C1_B3_A4,K4_C1_B3_A5,K4_C1_B3_A6,K4_C1_B3_A7,K4_C1_B3_A8,K4_C1_B3_A9,K4_C1_B3_A10;
static u256_t K4_C1_B3_D1,K4_C1_B3_D2,K4_C1_B3_D3,K4_C1_B3_D4,K4_C1_B3_D5,K4_C1_B3_D6,K4_C1_B3_D7,K4_C1_B3_D8,K4_C1_B3_D9,K4_C1_B3_D10,K4_C1_B3_D11,K4_C2_B0_A0,K4_C2_B0_A1,K4_C2_B0_A2,K4_C2_B0_A3,K4_C2_B0_A4,K4_C2_B0_A5,K4_C2_B0_A6,K4_C2_B0_A7,K4_C2_B0_A8,K4_C2_B0_A9,K4_C2_B0_A10;
static u256_t K4_C2_B0_D1,K4_C2_B0_D2,K4_C2_B0_D3,K4_C2_B0_D4,K4_C2_B0_D5,K4_C2_B0_D6,K4_C2_B0_D7,K4_C2_B0_D8,K4_C2_B0_D9,K4_C2_B0_D10,K4_C2_B0_D11,K4_C2_B1_A0,K4_C2_B1_A1,K4_C2_B1_A2,K4_C2_B1_A3,K4_C2_B1_A4,K4_C2_B1_A5,K4_C2_B1_A6,K4_C2_B1_A7,K4_C2_B1_A8,K4_C2_B1_A9,K4_C2_B1_A10;
static u256_t K4_C2_B1_D1,K4_C2_B1_D2,K4_C2_B1_D3,K4_C2_B1_D4,K4_C2_B1_D5,K4_C2_B1_D6,K4_C2_B1_D7,K4_C2_B1_D8,K4_C2_B1_D9,K4_C2_B1_D10,K4_C2_B1_D11,K4_C2_B2_A0,K4_C2_B2_A1,K4_C2_B2_A2,K4_C2_B2_A3,K4_C2_B2_A4,K4_C2_B2_A5,K4_C2_B2_A6,K4_C2_B2_A7,K4_C2_B2_A8,K4_C2_B2_A9,K4_C2_B2_A10;
static u256_t K4_C2_B2_D1,K4_C2_B2_D2,K4_C2_B2_D3,K4_C2_B2_D4,K4_C2_B2_D5,K4_C2_B2_D6,K4_C2_B2_D7,K4_C2_B2_D8,K4_C2_B2_D9,K4_C2_B2_D10,K4_C2_B2_D11,K4_C2_B3_A0,K4_C2_B3_A1,K4_C2_B3_A2,K4_C2_B3_A3,K4_C2_B3_A4,K4_C2_B3_A5,K4_C2_B3_A6,K4_C2_B3_A7,K4_C2_B3_A8,K4_C2_B3_A9,K4_C2_B3_A10;
static u256_t K4_C2_B3_D1,K4_C2_B3_D2,K4_C2_B3_D3,K4_C2_B3_D4,K4_C2_B3_D5,K4_C2_B3_D6,K4_C2_B3_D7,K4_C2_B3_D8,K4_C2_B3_D9,K4_C2_B3_D10,K4_C2_B3_D11,K4_C2_B3_VMASK,CUR_B0_A0,CUR_B0_A1,CUR_B0_A2,CUR_B0_A3,CUR_B0_A4,CUR_B0_A5,CUR_B0_A6,CUR_B0_A7,CUR_B0_A8,CUR_B0_A9,CUR_B0_A10,CUR_B0_D1,CUR_B0_D2,CUR_B0_D3,CUR_B0_D4,CUR_B0_D5,CUR_B0_D6,CUR_B0_D7,CUR_B0_D8,CUR_B0_D9,CUR_B0_D10,CUR_B0_D11;
static u256_t CUR_B1_A0,CUR_B1_A1,CUR_B1_A2,CUR_B1_A3,CUR_B1_A4,CUR_B1_A5,CUR_B1_A6,CUR_B1_A7,CUR_B1_A8,CUR_B1_A9,CUR_B1_A10,CUR_B1_D1,CUR_B1_D2,CUR_B1_D3,CUR_B1_D4,CUR_B1_D5,CUR_B1_D6,CUR_B1_D7,CUR_B1_D8,CUR_B1_D9,CUR_B1_D10,CUR_B1_D11,CUR_B2_A0,CUR_B2_A1,CUR_B2_A2,CUR_B2_A3,CUR_B2_A4,CUR_B2_A5,CUR_B2_A6,CUR_B2_A7,CUR_B2_A8,CUR_B2_A9,CUR_B2_A10;
static u256_t CUR_B2_D1,CUR_B2_D2,CUR_B2_D3,CUR_B2_D4,CUR_B2_D5,CUR_B2_D6,CUR_B2_D7,CUR_B2_D8,CUR_B2_D9,CUR_B2_D10,CUR_B2_D11,CUR_B3_A0,CUR_B3_A1,CUR_B3_A2,CUR_B3_A3,CUR_B3_A4,CUR_B3_A5,CUR_B3_A6,CUR_B3_A7,CUR_B3_A8,CUR_B3_A9,CUR_B3_A10,CUR_B3_D1,CUR_B3_D2,CUR_B3_D3,CUR_B3_D4,CUR_B3_D5,CUR_B3_D6,CUR_B3_D7,CUR_B3_D8,CUR_B3_D9,CUR_B3_D10,CUR_B3_D11,CUR_B3_VMASK;
static u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10,BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL,S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12,S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24,S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;
static u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15,BP_XV_P0_0,BP_XV_P0_1,BP_XV_P0_2,BP_XV_P0_3,BP_XV_P0_4,BP_XV_P0_5,BP_XV_P0_6,BP_XV_P0_7,BP_XV_P0_8,BP_XV_P0_9,BP_XV_P0_10,BP_XV_P0_11,BP_XV_P0_12,BP_XV_P0_13,BP_XV_P0_14,BP_XV_P0_15,BP_XV_P0_16,BP_XV_P0_17,BP_XV_P0_18,BP_XV_P0_19,BP_XV_P0_20,BP_XV_P0_21,BP_XV_P0_22,BP_XV_P0_23,BP_XV_P0_24;
static u256_t BP_XV_P1_0,BP_XV_P1_1,BP_XV_P1_2,BP_XV_P1_3,BP_XV_P1_4,BP_XV_P1_5,BP_XV_P1_6,BP_XV_P1_7,BP_XV_P1_8,BP_XV_P1_9,BP_XV_P1_10,BP_XV_P1_11,BP_XV_P1_12,BP_XV_P1_13,BP_XV_P1_14,BP_XV_P1_15,BP_XV_P1_16,BP_XV_P1_17,BP_XV_P1_18,BP_XV_P1_19,BP_XV_P1_20,BP_XV_P1_21,BP_XV_P1_22,BP_XV_P1_23,BP_XV_P1_24;
static u256_t BP_XV_P2_0,BP_XV_P2_1,BP_XV_P2_2,BP_XV_P2_3,BP_XV_P2_4,BP_XV_P2_5,BP_XV_P2_6,BP_XV_P2_7,BP_XV_P2_8,BP_XV_P2_9,BP_XV_P2_10,BP_XV_P2_11,BP_XV_P2_12,BP_XV_P2_13,BP_XV_P2_14,BP_XV_P2_15,BP_XV_P2_16,BP_XV_P2_17,BP_XV_P2_18,BP_XV_P2_19,BP_XV_P2_20,BP_XV_P2_21,BP_XV_P2_22,BP_XV_P2_23,BP_XV_P2_24;
static u256_t BP_XV_P3_0,BP_XV_P3_1,BP_XV_P3_2,BP_XV_P3_3,BP_XV_P3_4,BP_XV_P3_5,BP_XV_P3_6,BP_XV_P3_7,BP_XV_P3_8,BP_XV_P3_9,BP_XV_P3_10,BP_XV_P3_11,BP_XV_P3_12,BP_XV_P3_13,BP_XV_P3_14,BP_XV_P3_15,BP_XV_P3_16,BP_XV_P3_17,BP_XV_P3_18,BP_XV_P3_19,BP_XV_P3_20,BP_XV_P3_21,BP_XV_P3_22,BP_XV_P3_23,BP_XV_P3_24;
static u64 DR_Y0,DR_Y1,DR_Y2,DR_Y3,DR_Y4,DR_Y5,DR_Y6,DR_Y7,DR_Y8,DR_Y9,DR_Y10,DR_Y11,DR_Y12;
static u64 DR_Y13,DR_Y14,DR_Y15,DR_Y16,DR_Y17,DR_Y18,DR_Y19,DR_Y20,DR_Y21,DR_Y22,DR_Y23,DR_Y24;
static u64 DR_M0,DR_M1,DR_M2,DR_M3,DR_M4,DR_M5,DR_M6,DR_M7,DR_M8,DR_M9,DR_M10,DR_M11,DR_M12,DR_M13,DR_M14,DR_M15;
static u64 DR_A0,DR_A1,DR_A2,DR_A3,DR_A4,DR_A5,DR_A6,DR_A7,DR_A8,DR_A9,DR_A10,DR_CV0,DR_CV1,DR_CV2;
static u256_t S2P_u0_0,S2P_u0_1,S2P_u0_2,S2P_u0_3,S2P_u1_0,S2P_u1_1,S2P_u1_2,S2P_u1_3,S2P_u2_0,S2P_u2_1,S2P_u2_2,S2P_u2_3,S2P_u3_0,S2P_u3_1,S2P_u3_2,S2P_u3_3,S2P_u4_0,S2P_u4_1,S2P_u4_2,S2P_u4_3,S2P_u5_0,S2P_u5_1,S2P_u5_2,S2P_u5_3,S2P_u6_0,S2P_u6_1,S2P_u6_2,S2P_u6_3,S2P_u7_0,S2P_u7_1,S2P_u7_2,S2P_u7_3,S2P_u8_0,S2P_u8_1,S2P_u8_2,S2P_u8_3,S2P_u9_0,S2P_u9_1,S2P_u9_2,S2P_u9_3;
static u256_t S2P_u10_0,S2P_u10_1,S2P_u10_2,S2P_u10_3,S2P_z0_0,S2P_z0_1,S2P_z0_2,S2P_z0_3,S2P_z1_0,S2P_z1_1,S2P_z1_2,S2P_z1_3,S2P_z2_0,S2P_z2_1,S2P_z2_2,S2P_z2_3,S2P_z3_0,S2P_z3_1,S2P_z3_2,S2P_z3_3,S2P_z4_0,S2P_z4_1,S2P_z4_2,S2P_z4_3,S2P_z5_0,S2P_z5_1,S2P_z5_2,S2P_z5_3,S2P_z6_0,S2P_z6_1,S2P_z6_2,S2P_z6_3,S2P_z7_0,S2P_z7_1,S2P_z7_2,S2P_z7_3,S2P_z8_0,S2P_z8_1,S2P_z8_2,S2P_z8_3;
static u256_t S2P_z9_0,S2P_z9_1,S2P_z9_2,S2P_z9_3,S2P_z10_0,S2P_z10_1,S2P_z10_2,S2P_z10_3,S2P_p_0,S2P_p_1,S2P_p_2,S2P_p_3,S2P_q_0,S2P_q_1,S2P_q_2,S2P_q_3,S2P_pq_0,S2P_pq_1,S2P_pq_2,S2P_pq_3,S2P_u18_0,S2P_u18_1,S2P_u18_2,S2P_u18_3,S2P_u19_0,S2P_u19_1,S2P_u19_2,S2P_u19_3,S2P_u20_0,S2P_u20_1,S2P_u20_2,S2P_u20_3,S2P_u21_0,S2P_u21_1,S2P_u21_2,S2P_u21_3,S2P_t74_0,S2P_t74_1,S2P_t74_2,S2P_t74_3;
static u256_t S2P_t85_0,S2P_t85_1,S2P_t85_2,S2P_t85_3,S2P_t96_0,S2P_t96_1,S2P_t96_2,S2P_t96_3,S2P_t74z8_0,S2P_t74z8_1,S2P_t74z8_2,S2P_t74z8_3,S2P_t85z9_0,S2P_t85z9_1,S2P_t85z9_2,S2P_t85z9_3,S2P_t96z10_0,S2P_t96z10_1,S2P_t96z10_2,S2P_t96z10_3,S2P_pu25_0,S2P_pu25_1,S2P_pu25_2,S2P_pu25_3,S2P_pu15_0,S2P_pu15_1,S2P_pu15_2,S2P_pu15_3,S2P_pu16_0,S2P_pu16_1,S2P_pu16_2,S2P_pu16_3;
static u256_t S2P_pu17_0,S2P_pu17_1,S2P_pu17_2,S2P_pu17_3,S2P_pu22_0,S2P_pu22_1,S2P_pu22_2,S2P_pu22_3,S2P_pu23_0,S2P_pu23_1,S2P_pu23_2,S2P_pu23_3,S2P_pu24_0,S2P_pu24_1,S2P_pu24_2,S2P_pu24_3,S2P_P26_0,S2P_P26_1,S2P_P26_2,S2P_P26_3,S2P_P27_0,S2P_P27_1,S2P_P27_2,S2P_P27_3,S2P_P28_0,S2P_P28_1,S2P_P28_2,S2P_P28_3,S2P_pc18_0,S2P_pc18_1,S2P_pc18_2,S2P_pc18_3,S2P_pz14_0,S2P_pz14_1,S2P_pz14_2,S2P_pz14_3;
static u256_t S2P_ps022_0,S2P_ps022_1,S2P_ps022_2,S2P_ps022_3,S2M_c18_0_0,S2M_c18_0_1,S2M_c18_0_2,S2M_c18_0_3,S2M_z19_0_0,S2M_z19_0_1,S2M_z19_0_2,S2M_z19_0_3,S2M_z20_0_0,S2M_z20_0_1,S2M_z20_0_2,S2M_z20_0_3,S2M_z21_0_0,S2M_z21_0_1,S2M_z21_0_2,S2M_z21_0_3,S2M_c22_0_0,S2M_c22_0_1,S2M_c22_0_2,S2M_c22_0_3,S2M_u15_0_0,S2M_u15_0_1,S2M_u15_0_2,S2M_u15_0_3,S2M_u16_0_0,S2M_u16_0_1,S2M_u16_0_2,S2M_u16_0_3;
static u256_t S2M_u17_0_0,S2M_u17_0_1,S2M_u17_0_2,S2M_u17_0_3,S2M_z14_0_0,S2M_z14_0_1,S2M_z14_0_2,S2M_z14_0_3,S2M_p18_0,S2M_p18_1,S2M_p18_2,S2M_p18_3,S2M_P20_0,S2M_P20_1,S2M_P20_2,S2M_P20_3,S2M_P21_0,S2M_P21_1,S2M_P21_2,S2M_P21_3,S2M_P22_0,S2M_P22_1,S2M_P22_2,S2M_P22_3,S2_H0_0,S2_H0_1,S2_H0_2,S2_H0_3,S2_H1_0,S2_H1_1,S2_H1_2,S2_H1_3,S2_H2_0,S2_H2_1,S2_H2_2,S2_H2_3,S2_H3_0,S2_H3_1,S2_H3_2,S2_H3_3;
static u256_t S2D_a0,S2D_a1,S2D_a2,S2D_a3,S2D_a4,S2D_a5,S2D_a6,S2D_a7,S2D_a8,S2D_a9,S2D_a10,S2D_d1,S2D_d2,S2D_d3,S2D_d4,S2D_d5,S2D_d6,S2D_d7,S2D_d8,S2D_d9,S2D_d10,S2D_d11;
typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9,cx0;u1 done;}cv_slot_t;
typedef struct{u256_t b0_lo,b0_hi;u32 cv3,cv6,cv7;}cv_b0_t;
static cv_slot_t CV_SLOT_0,CV_SLOT_1,CV_SLOT_2,CV_SLOT_3,CV_SLOT_4,CV_SLOT_5,CV_SLOT_6,CV_SLOT_7,CV_CUR;
static cv_b0_t   CV_B0_0,CV_B0_1,CV_B0_2,CV_B0_3,CV_B0_4,CV_B0_5,CV_B0_6,CV_B0_7,CV_B0_CUR;
static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;
static u8  BATCH_ACTIVE,BATCH_SLOT;
static u32 CNT_S1_SLW,CNT_FLUSH,CNT_S15_U4,CNT_S15_D19,CNT_CLAW;
static u32 CNT_S2_C02,CNT_S2_C13,CNT_S2_4SMID,CNT_S2_MID,CNT_S2_SLOW,CNT_S2_STR,CNT_S2_LIMB,CNT_S2Y;
static u32 CNT_F10_8,CNT_F10_16,CNT_F10_HIT,CNT_G1,CNT_G2,CNT_S18_E9,CNT_S18_HIT;
static u32 CNT_P_G1_0,CNT_P_G1_1,CNT_P_G1_2,CNT_P_G1_3;
static u32 CNT_P_G2_0,CNT_P_G2_1,CNT_P_G2_2,CNT_P_G2_3;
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
#define C39_STEP(k, wv) do { \
 u32 _t1=h + S1(e) + ch32(e,f,g) + (k) + (wv);\
 u32 _t2=S0(a) + maj32(a,b,c);\
 h=g;g=f;f=e;e=d + _t1;d=c;c=b;b=a;a=_t1 + _t2;\
}while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
 (w0=s1(w14) + w9 + s0(w1) + w0)
NOINLINE u256_t compress39_reg(u256_t cvw,u256_t m07,u256_t m815){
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
NOINLINE u256_t p0b_bwd8_reg(u256_t ae_init,u256_t kq,u256_t mq){
 u32 a4=(u32)ae_init.w0,a3=(u32)(ae_init.w0>>32),a2=(u32)ae_init.w1,a1=(u32)(ae_init.w1>>32);
 u32 e4=(u32)ae_init.w2,e3=(u32)(ae_init.w2>>32),e2=(u32)ae_init.w3,e1=(u32)(ae_init.w3>>32);
 for (int step=0;step < 8;step++){
 u32 t2=S0(a3) + maj32(a3,a2,a1),t1=a4 - t2;
 u32 na=e4 - t1,ne=t1 - S1(e3) - ch32(e3,e2,e1) - (u32)kq.w0 - (u32)mq.w0;
 a4=a3;a3=a2;a2=a1;a1=na;e4=e3;e3=e2;e2=e1;e1=ne;
 kq=u256_shr32(kq);mq=u256_shr32(mq);
 }
 return u256_mk4(pk2(a4,a3),pk2(a2,a1),pk2(e4,e3),pk2(e2,e1));
}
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
typedef struct{u32 wl;u8 b,ca,ce,cch,cmj,pad[3];}p0a_fr_t;
typedef struct{
 u32 adv[44],w9_11[3],cert_cv[8],cert_mx[16];
 u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];
 u32 A[18],E[18],e13_vals[8],hi_v[64],hi_c[64];
 u32 a_pm[3][32],e_pm[3][32];
 u8  a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];
 u32 eq12_m[64];u8 eq12_r[64];
 u32 A13_list[64],E17_list[256],valid_E[64][4];
 u32 ws[3][64],as[3][64],es[3][64];
 p0a_fr_t stk[4096];
}p0a_scratch_t;
typedef struct{
 u16 pkw_ht[4096u];
 pkw_t pkl[2048u];
 u32 fwd[2048u][4u],nfwd[2048u][4u];
 u64 tmp[256u][16u];
 u32 sc[256],span_kap[256],k11_vals[24],fib_key[8192],fib_wt[8192],hi_v[64],hi_c[64];
 u8  span_tier[256],k11_rank[256];
 u64 dp[33][4],w135[135];
 u32 f135[135],ord[135];
}p12_scratch_t;
typedef union{
 p0a_scratch_t p0a;
 p12_scratch_t p12;
}off_scratch_u;
static off_scratch_u OFF_SCRATCH;
_Static_assert(sizeof(off_scratch_u) <= 32768u * 32u,"OFF_SCRATCH <= 2^15 u256 words (address_bits=15)");
ALWAYS_INLINE u32 off_u256_get32(u256_t w,u32 lane){
 if (lane == 0u){return (u32)w.w0;}
 if (lane == 1u){return (u32)(w.w0 >> 32);}
 if (lane == 2u){return (u32)w.w1;}
 if (lane == 3u){return (u32)(w.w1 >> 32);}
 if (lane == 4u){return (u32)w.w2;}
 if (lane == 5u){return (u32)(w.w2 >> 32);}
 if (lane == 6u){return (u32)w.w3;}
 return (u32)(w.w3 >> 32);
}
ALWAYS_INLINE void off_u256_setbit(u256_t *v,u32 bit){
 u64 m=1ULL << (bit & 63u);
 u32 q=bit >> 6;
 if (q == 0u){v->w0 |= m;}
 else if (q == 1u){v->w1 |= m;}
 else if (q == 2u){v->w2 |= m;}
 else{v->w3 |= m;}
}
ALWAYS_INLINE u32 parity32(u32 x){x ^= x >> 16;x ^= x >> 8;x ^= x >> 4;return (0x6996u >> (x & 15u)) & 1u;}
ALWAYS_INLINE u32 msb32(u32 x){return 31u - (u32)__builtin_clz(x);}
NOINLINE u32 off_S(u32 x,int is_s1){return is_s1 ? S1(x) : S0(x);}
NOINLINE u32 off_s(u32 x,int is_s1){return is_s1 ? s1(x) : s0(x);}
NOINLINE int off_chk_diff(u32 x,u32 d,u32 xv,u32 ds,int is_s1){u32 xp=x + d;return (x ^ xp) == xv && (off_S(xp,is_s1) - off_S(x,is_s1)) == ds;}
NOINLINE u32 off_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return ch32(x + dx,y + dy,z + dz) - ch32(x,y,z);}
NOINLINE u32 off_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return maj32(x + dx,y + dy,z + dz) - maj32(x,y,z);}
NOINLINE u32 off_prev_a(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev - (ap - S0(a1) - maj32(a1,a2,a3));}
NOINLINE int off_f11(u32 w){return f11_tier(w);}
ALWAYS_INLINE u1 f9_ok_off(u32 w){return (u1)((s0(w + 0xf7801000u) - s0(w)) == F9_TGT);}
ALWAYS_INLINE u32 kap_to_t2_idx_off(u32 k){
 u32 b1=(k >> 1) & 1u;
 return (((k>>30)&3u)<<6)|(((k>>14)&1u)<<5)|(b1<<4)|(((k>>9)&1u)<<3)|(((k>>7)&1u)<<2)|(((k>>3)&1u)<<1)|a1((u1)((k>>2)&1u),(u1)(b1^1u));
}
static u32 p0a_signed_mask(u32 x,u32 sm){
 u32 val=0u,k=0u;
 for (u32 b=0u;b < 32u;b++){
 if ((x >> b) & 1u){val=((sm >> k) & 1u) ? (val - (1u << b)) : (val + (1u << b));k++;}
 }
 return val;
}
static void startup_init_advice_and_lanes(void){
 p0a_scratch_t *s=&OFF_SCRATCH.p0a;
 for (u32 i=0u;i < 44u;i++){s->adv[i]=off_u256_get32(ADV_MEM[i >> 3],i & 7u);}
 F9_TGT=s->adv[35] & 0xffff0000u;
 u256_t nb[8];
 for (u32 k=0u;k < 8u;k++){
 nb[k]=vz();
 for (u32 ln=0u;ln < 256u;ln++){if (!((ln >> k) & 1u)){off_u256_setbit(&nb[k],ln);}}
 }
 NLANE_BIT_0=nb[0];NLANE_BIT_1=nb[1];NLANE_BIT_2=nb[2];NLANE_BIT_3=nb[3];
 NLANE_BIT_4=nb[4];NLANE_BIT_5=nb[5];NLANE_BIT_6=nb[6];NLANE_BIT_7=nb[7];
}
static u32 p0a_derive_r2(const u32 *tab10,u32 e8_v,u32 e9_v){
 u32 xE9=tab10[17],e9p=e9_v + tab10[11],dCh10=tab10[12] - DELTA16_OFF[10] - tab10[29];
 u32 r2v=0u,br=0u;
 for (u32 b=0u;b < 32u;b++){
 if ((xE9 >> b) & 1u){
 u32 c0_0=(e9_v >> b) & 1u,c1_0=(e9p >> b) & 1u,e8b=(e8_v >> b) & 1u,tb=(dCh10 >> b) & 1u;
 for (u32 e7b=0u;e7b < 2u;e7b++){
 int diff=(int)(c1_0 ? e8b : e7b) - (int)(c0_0 ? e8b : e7b) - (int)br;
 if ((u32)(diff & 1) == tb){if (e7b){r2v |= (1u << b);}br=(diff < 0) ? 1u : 0u;break;}
 }
 }else{br=(-(int)br < 0) ? 1u : 0u;}
 }
 return r2v;
}
static u32 p0a_base_eqs(u32 dx,u32 xx,int is_s1,u32 dlin,u32 eq_m[64],u8 eq_r[64]){
 u32 n=0u,c=xx ^ dx;
 for (u32 b=0u;b < 31u;b++){
 if (((dx >> b) & 1u) != ((c >> b) & 1u)){eq_m[n]=(1u << b);eq_r[n++]=(u8)((c >> (b + 1u)) & 1u);}
 }
 u32 xy=off_S(xx,is_s1),cy=xy ^ dlin,rows[32];
 for (u32 b=0u;b < 32u;b++){rows[b]=0u;}
 for (u32 j=0u;j < 32u;j++){
 u32 v=off_S(1u << j,is_s1);
 for (u32 b=0u;b < 32u;b++){if ((v >> b) & 1u){rows[b] |= (1u << j);}}
 }
 for (u32 b=0u;b < 31u;b++){
 if (((dlin >> b) & 1u) != ((cy >> b) & 1u)){eq_m[n]=rows[b];eq_r[n++]=(u8)((cy >> (b + 1u)) & 1u);}
 }
 return n;
}
NOINLINE int p0a_rref(u32 n,const u32 eq_m[],const u8 eq_r[],u32 pm[32],u8 pr[32],u8 ph[32]){
 for (u32 b=0u;b < 32u;b++){pm[b]=0u;pr[b]=0u;ph[b]=0u;}
 for (u32 i=0u;i < n;i++){
 u32 m=eq_m[i];u8 r=eq_r[i];
 while (m != 0u){
 u32 hi=msb32(m);
 if (ph[hi]){m ^= pm[hi];r ^= pr[hi];}
 else{pm[hi]=m;pr[hi]=r;ph[hi]=1u;break;}
 }
 if (m == 0u && r != 0u){return 0;}
 }
 return 1;
}
NOINLINE u32 p0a_rref_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *base_out,u32 vecs[20]){
 for (u32 hi=0u;hi < 32u;hi++){
 if (!ph[hi]){continue;}
 for (u32 h2=0u;h2 < 32u;h2++){
 if (h2 != hi && ph[h2] && ((pm[h2] >> hi) & 1u)){pm[h2] ^= pm[hi];pr[h2] ^= pr[hi];}
 }
 }
 u32 base=0u,nf=0u;
 for (u32 hi=0u;hi < 32u;hi++){if (ph[hi] && pr[hi]){base |= (1u << hi);}}
 for (u32 fb=0u;fb < 32u;fb++){
 if (ph[fb]){continue;}
 u32 v=(1u << fb);
 for (u32 hi=0u;hi < 32u;hi++){if (ph[hi] && ((pm[hi] >> fb) & 1u)){v |= (1u << hi);}}
 if (nf < 20u){vecs[nf++]=v;}
 }
 *base_out=base;return nf;
}
static u32 p0a_enum_rref(u32 pm[32],u8 pr[32],const u8 ph[32],u32 out[],u32 max_out){
 u32 base=0u,vecs[20],nf=p0a_rref_basis(pm,pr,ph,&base,vecs),n=1u;
 out[0]=base;
 for (u32 k=0u;k < nf;k++){
 if (n * 2u > max_out){return 0u;}
 for (u32 i=0u;i < n;i++){out[n + i]=out[i] ^ vecs[k];}
 n <<= 1;
 }
 return n;
}
NOINLINE int p0a_build_rref(u32 dx,u32 xx,int is_s1,u32 dlin,u32 pm[32],u8 pr[32],u8 ph[32]){
 u32 eq_m[64];u8 eq_r[64];
 return p0a_rref(p0a_base_eqs(dx,xx,is_s1,dlin,eq_m,eq_r),eq_m,eq_r,pm,pr,ph);
}
NOINLINE u32 p0a_enum_valid(u32 dx,u32 xx,int is_s1,u32 dlin,u32 out[],u32 max_out){
 u32 pm[32];u8 pr[32],ph[32];
 if (!p0a_build_rref(dx,xx,is_s1,dlin,pm,pr,ph)){return 0u;}
 u32 raw=p0a_enum_rref(pm,pr,ph,out,max_out),n=0u;
 for (u32 i=0u;i < raw;i++){if (off_chk_diff(out[i],dx,xx,dlin,is_s1)){out[n++]=out[i];}}
 return n;
}
#define CAP_P0A_OPS (1ULL << 30)
NOINLINE u32 p0a_solve_step_w(p0a_scratch_t *s,u32 r){
 u32 A1=s->A[r-1u],A2=s->A[r-2u],A3=s->A[r-3u],E1=s->E[r-1u],E2=s->E[r-2u],E3=s->E[r-3u];
 u32 t1_0=s->E[r-4u] + off_S(E1,1) + ch32(E1,E2,E3) + K39_OFF[r];
 u32 ba=t1_0 + off_S(A1,0) + maj32(A1,A2,A3),be=s->A[r-4u] + t1_0;
 if (off_dch(E1,s->dE[r-1u],E2,s->dE[r-2u],E3,s->dE[r-3u]) != s->dCh[r]){return 0u;}
 if (off_dmaj(A1,s->dA[r-1u],A2,s->dA[r-2u],A3,s->dA[r-3u]) != s->dMaj[r]){return 0u;}
 u32 Ap1=A1 + s->dA[r-1u],Ap2=A2 + s->dA[r-2u],Ep1=E1 + s->dE[r-1u],Ep2=E2 + s->dE[r-2u];
 u32 idx=r - 14u,sp=0u,nsol=0u,xAr=s->xA[r],xEr=s->xE[r],dC1=s->dCh[r+1u],dM1=s->dMaj[r+1u];
 s->stk[sp++]=(p0a_fr_t){0u,0u,0u,0u,0u,0u,{0u,0u,0u}};
 while (sp > 0u){
 if (P0A_OPS + 64ULL > CAP_P0A_OPS){return 0u;}P0A_OPS += 64ULL;
 p0a_fr_t fr=s->stk[--sp];
 if (fr.b == 32u){
 u32 wl=fr.wl,ar=ba + wl,er=be + wl;
 if (!off_chk_diff(ar,s->dA[r],xAr,s->dS0[r],0) || !off_chk_diff(er,s->dE[r],xEr,s->dS1[r],1)){continue;}
 if (r == 16u && (off_s(wl + 0xf7801000u,1) - off_s(wl,1)) != (0u - 0x0601dcd4u)){continue;}
 if (nsol < 64u){s->ws[idx][nsol]=wl;s->as[idx][nsol]=ar;s->es[idx][nsol]=er;nsol++;}
 continue;
 }
 u32 b=fr.b;
 for (int wbi=1;wbi >= 0;wbi--){
 u32 wb=(u32)wbi,sa=((ba >> b) & 1u) + wb + fr.ca,se=((be >> b) & 1u) + wb + fr.ce;
 u32 nwl=fr.wl | (wb << b);
 if (s->a_ph[idx][b] && parity32((ba + nwl) & s->a_pm[idx][b]) != s->a_pr[idx][b]){continue;}
 if (s->e_ph[idx][b] && parity32((be + nwl) & s->e_pm[idx][b]) != s->e_pr[idx][b]){continue;}
 u32 eb=se & 1u,ab=sa & 1u,ebp=eb ^ ((xEr >> b) & 1u),abp=ab ^ ((xAr >> b) & 1u);
 int dfc=(int)(((ebp ? Ep1 : Ep2) >> b) & 1u) - (int)(((eb ? E1 : E2) >> b) & 1u) - (int)fr.cch;
 if ((u32)(dfc & 1) != ((dC1 >> b) & 1u)){continue;}
 int dfm=(int)(((abp ? (Ap1 | Ap2) : (Ap1 & Ap2)) >> b) & 1u) - (int)(((ab ? (A1 | A2) : (A1 & A2)) >> b) & 1u) - (int)fr.cmj;
 if ((u32)(dfm & 1) != ((dM1 >> b) & 1u)){continue;}
 if (sp < 4096u){s->stk[sp++]=(p0a_fr_t){nwl,(u8)(b + 1u),(u8)(sa >> 1),(u8)(se >> 1),(u8)(dfc < 0),(u8)(dfm < 0),{0u,0u,0u}};}
 }
 }
 return nsol;
}
static u32 p0a_score_hi19(p0a_scratch_t *s,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,
 u32 r2m,u32 r2v,u32 *tot_out){
 u32 e7b=a7 - off_S(a6,0) - maj32(a6,a5,a4),c6b=a6 - off_S(a5,0),s1e9=off_S(e9,1);
 u32 cw11=e11 - a7 - off_S(e10,1) - ch32(e10,e9,e8) - K39_OFF[11],nhi=0u,tot=0u,fm=0xe044c2abu,sub=0u;
 do{
 if (P0A_OPS + 32ULL > CAP_P0A_OPS){*tot_out=0u;return 0u;}P0A_OPS += 32ULL;
 u32 w11=0x16a83440u | sub,e7=cw11 - w11;
 if ((e7 & r2m) == r2v && off_f11(w11) > 0){
 u32 a3=e7 - e7b,c6=c6b - maj32(a5,a4,a3);
 u32 hi19=((e10 - a6 - c6 - s1e9 - ch32(e9,e8,e7) - K39_OFF[10]) >> 11) & 0x7ffffu;
 u32 k=0u;while (k < nhi && s->hi_v[k] != hi19){k++;}
 if (k == nhi && nhi < 64u){s->hi_v[nhi]=hi19;s->hi_c[nhi]=0u;nhi++;}
 if (k < nhi){s->hi_c[k]++;}
 tot++;
 }
 sub=(sub - fm) & fm;
 }while (sub != 0u);
 u32 pairs=0u;
 for (u32 i=0u;i < nhi;i++){
 if (((s->hi_v[i] >> 3) & 1u) && s->hi_c[i] == 1024u){
 for (u32 j=0u;j < nhi;j++){if (s->hi_v[j] == (s->hi_v[i] ^ 8u) && s->hi_c[j] == 1024u){pairs++;break;}}
 }
 }
 *tot_out=tot;return pairs;
}
static int p0a_verify_19(const p0a_scratch_t *s,const u32 core[14],const u32 w9_11[3]){
 u32 cv[8],w[2][24],st[2][8],w8_test=0u;
 while (w8_test < 65536u && !f8_ok(w8_test)){w8_test++;}
 if (!f8_ok(w8_test)){return 0;}
 for (u32 i=2u;i < 8u;i++){w[0][i]=0u;}
 w[0][8]=w8_test;for (u32 i=0u;i < 3u;i++){w[0][9u + i]=w9_11[i];}
 for (u32 i=0u;i < 4u;i++){w[0][12u + i]=core[8u + i];}
 w[0][1]=core[13] - off_s(core[11],1) - w9_11[1];
 w[0][0]=core[12] - off_s(core[10],1) - w9_11[0] - off_s(w[0][1],0);
 u32 e7=core[7] - core[3] - off_S(core[6],1) - ch32(core[6],core[5],core[4]) - K39_OFF[11] - w9_11[2];
 u32 e6=core[6] - core[2] - off_S(core[5],1) - ch32(core[5],core[4],e7) - K39_OFF[10] - w9_11[1];
 u32 e5=core[5] - core[1] - off_S(core[4],1) - ch32(core[4],e7,e6) - K39_OFF[9] - w9_11[0];
 u32 e4=core[4] - core[0] - off_S(e7,1) - ch32(e7,e6,e5) - K39_OFF[8] - w8_test;
 u256_t cvw=p0b_bwd8_reg(u256_mk4(pk2(core[3],core[2]),pk2(core[1],core[0]),pk2(e7,e6),pk2(e5,e4)),
 P0B_KQ0,u256_mk4(0ULL,0ULL,0ULL,pk2(w[0][1],w[0][0])));
 for (u32 i=0u;i < 8u;i++){cv[i]=off_u256_get32(cvw,i);}
 for (u32 i=0u;i < 16u;i++){w[1][i]=w[0][i] + DELTA16_OFF[i];}
 for (u32 p=0u;p < 2u;p++){
 for (u32 i=0u;i < 8u;i++){st[p][i]=cv[i];}
 for (u32 i=16u;i < 24u;i++){w[p][i]=off_s(w[p][i-2u],1) + w[p][i-7u] + off_s(w[p][i-15u],0) + w[p][i-16u];}
 }
 if (w[0][16] != core[12] || w[0][17] != core[13]){return 0;}
 if ((w[1][16] - w[0][16]) != 0xf7801000u || (w[1][17] - w[0][17]) != 0xc0000000u){return 0;}
 for (u32 i=18u;i < 24u;i++){if (w[0][i] != w[1][i]){return 0;}}
 for (u32 r=0u;r < 19u;r++){
 for (u32 p=0u;p < 2u;p++){
 u32 *sp2=st[p],t1=sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39_OFF[r]+w[p][r],t2=off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
 sp2[7]=sp2[6];sp2[6]=sp2[5];sp2[5]=sp2[4];sp2[4]=sp2[3]+t1;sp2[3]=sp2[2];sp2[2]=sp2[1];sp2[1]=sp2[0];sp2[0]=t1+t2;
 }
 if (r < 8u && (st[0][0] != st[1][0] || st[0][4] != st[1][4])){return 0;}
 if (r >= 4u && r <= 7u && st[0][0] != core[r - 4u]){return 0;}
 if (r >= 8u && r <= 11u && st[0][4] != core[r - 4u]){return 0;}
 if (r >= 8u){
 if ((st[1][0] - st[0][0]) != s->dA[r] || (st[1][4] - st[0][4]) != s->dE[r]){return 0;}
 if (r < 18u && (!off_chk_diff(st[0][0],s->dA[r],s->xA[r],s->dS0[r],0) || !off_chk_diff(st[0][4],s->dE[r],s->xE[r],s->dS1[r],1))){return 0;}
 }
 }
 return 1;
}
NOINLINE int phase_P0a_find_core(void){
 static const u8 EF_W[9]={0u,0u,1u,1u,1u,1u,2u,2u,3u},EF_B[9]={2u,16u,2u,4u,13u,28u,0u,2u,10u};
 static const u8 AF_W[4]={0u,0u,1u,1u},AF_B[4]={3u,15u,2u,13u};
 P0A_OPS=64ULL;
 p0a_scratch_t *s=&OFF_SCRATCH.p0a;
 u32 *TAB10=s->adv,E8_L2=s->adv[36],E9_L2=s->adv[37];
 for (u32 i=0u;i < 19u;i++){s->dA[i]=s->xA[i]=s->dE[i]=s->xE[i]=s->dS0[i]=s->dS1[i]=s->dCh[i]=s->dMaj[i]=0u;}
 s->dA[8]=s->xA[8]=s->dE[8]=s->xE[8]=0x40000000u;s->dA[9]=TAB10[0];s->xA[9]=TAB10[6];
 s->dA[12]=s->xA[12]=TAB10[1];s->dA[18]=0xc0000000u;
 for (u32 k=0u;k < 4u;k++){s->dA[13u+k]=TAB10[2u+k];s->xA[13u+k]=TAB10[7u+k];}
 s->dE[15]=0xf0000000u;s->xE[15]=0x10000000u;s->dE[16]=s->xE[16]=0x100u;
 for (u32 k=0u;k < 5u;k++){s->dE[9u+k]=TAB10[11u+k];s->xE[9u+k]=TAB10[17u+k];}
 s->dE[17]=TAB10[16];s->xE[17]=TAB10[22];
 s->dS0[8]=s->dA[9]-s->dE[9];s->dS0[9]=TAB10[23];for (u32 k=0u;k<5u;k++){s->dS0[12u+k]=TAB10[24u+k];}
 s->dS1[8]=s->dE[9]-DELTA16_OFF[9];for (u32 k=0u;k<5u;k++){s->dS1[9u+k]=TAB10[29u+k];}
 s->dS1[15]=p0a_signed_mask(off_S(0x10000000u,1),(TAB10[35]>>4)&7u);
 s->dS1[16]=p0a_signed_mask(off_S(0x100u,1),TAB10[35]&7u);s->dS1[17]=TAB10[34];
 for (u32 r=9u;r < 19u;r++){
 u32 dWr=(r < 16u) ? DELTA16_OFF[r] : ((r == 16u) ? 0xf7801000u : ((r == 17u) ? 0xc0000000u : 0u));
 u32 dT1=s->dE[r] - s->dA[r-4u];
 s->dMaj[r]=s->dA[r] - dT1 - s->dS0[r-1u];
 if (r >= 11u){s->dCh[r]=dT1 - s->dE[r-4u] - s->dS1[r-1u] - dWr;}
 }
 u32 n13=p0a_enum_valid(s->dA[13],s->xA[13],0,s->dS0[13],s->A13_list,64u);
 u32 n17=p0a_enum_valid(s->dE[17],s->xE[17],1,s->dS1[17],s->E17_list,256u);
 if (!n13 || !n17){return 0;}
 u32 n_eq12=p0a_base_eqs(s->dA[12],s->xA[12],0,s->dS0[12],s->eq12_m,s->eq12_r);
 for (u32 idx=0u;idx < 3u;idx++){
 u32 r=14u + idx;
 if (!p0a_build_rref(s->dA[r],s->xA[r],0,s->dS0[r],s->a_pm[idx],s->a_pr[idx],s->a_ph[idx])){return 0;}
 if (!p0a_build_rref(s->dE[r],s->xE[r],1,s->dS1[r],s->e_pm[idx],s->e_pr[idx],s->e_ph[idx])){return 0;}
 }
 u32 n_ve=0u,n_e13=0u;
 for (u32 ei=0u;ei < 512u;ei++){
 if (P0A_OPS + 64ULL > CAP_P0A_OPS){return 0;}P0A_OPS += 64ULL;
 u32 ev[6]={E8_L2,E9_L2,s->adv[38],s->adv[39],s->adv[40],s->adv[41]};
 for (u32 k=0u;k < 9u;k++){if ((ei >> k) & 1u){ev[2u + EF_W[k]] |= (1u << EF_B[k]);}}
 int ok=1;
 for (u32 r=10u;ok && r < 14u;r++){if (!off_chk_diff(ev[r-8u],s->dE[r],s->xE[r],s->dS1[r],1)){ok=0;}}
 for (u32 r=11u;ok && r < 15u;r++){if (off_dch(ev[r-9u],s->dE[r-1u],ev[r-10u],s->dE[r-2u],ev[r-11u],s->dE[r-3u]) != s->dCh[r]){ok=0;}}
 if (ok && n_ve < 64u){
 for (u32 j=0u;j < 4u;j++){s->valid_E[n_ve][j]=ev[2u + j];}n_ve++;
 u32 e13=ev[5],fd=0u;
 for (u32 j=0u;j < n_e13;j++){if (s->e13_vals[j] == e13){fd=1u;break;}}
 if (!fd && n_e13 < 8u){s->e13_vals[n_e13++]=e13;}
 }
 }
 u32 r2m=TAB10[17],r2v=p0a_derive_r2(TAB10,E8_L2,E9_L2),pm[32],eq_m[64];
 u8 pr[32],ph[32],eq_r[64];
 u32 best_pairs=0u,best_tot=0u;int has_best=0;u32 best_c[14],best_ae14_17[8]={0};
 for (u32 z=0u;z < 14u;z++){best_c[z]=0u;}
 for (u32 ai=0u;ai < 16u;ai++){
 u32 av[2]={s->adv[42],s->adv[43]};
 for (u32 k=0u;k < 4u;k++){if ((ai >> k) & 1u){av[AF_W[k]] |= (1u << AF_B[k]);}}
 u32 a10=av[0],a11=av[1];
 if (off_dmaj(0u,s->xA[12],a11,0u,a10,0u) != s->dMaj[13]){continue;}
 for (u32 i13=0u;i13 < n13;i13++){
 u32 a13=s->A13_list[i13],a13p=a13 + s->dA[13],ne=n_eq12;
 for (u32 j=0u;j < ne;j++){eq_m[j]=s->eq12_m[j];eq_r[j]=s->eq12_r[j];}
 int br=0,ok=1;
 for (u32 b=0u;b < 32u;b++){
 u32 b13=(a13 >> b) & 1u,b13p=(a13p >> b) & 1u,b11=(a11 >> b) & 1u,dm=(s->dMaj[14] >> b) & 1u;
 if ((s->xA[12] >> b) & 1u){
 int d=(int)((b13p | b11) - (b13 & b11)) - br;
 if ((u32)(d & 1) != dm){ok=0;break;}br=(d < 0);
 }else if (b13 != b13p){
 int deq=-br,dne=(int)b13p - (int)b13 - br;
 eq_m[ne]=(1u << b);
 if ((u32)(deq & 1) == dm){eq_r[ne++]=(u8)b11;br=(deq < 0);}
 else{eq_r[ne++]=(u8)(b11 ^ 1u);br=(dne < 0);}
 }else{
 int d=-br;if ((u32)(d & 1) != dm){ok=0;break;}br=(d < 0);
 }
 }
 if (!ok || !p0a_rref(ne,eq_m,eq_r,pm,pr,ph)){continue;}
 u32 base12=0u,vec12[20],nf12=p0a_rref_basis(pm,pr,ph,&base12,vec12);
 u32 na12=(nf12 <= 18u) ? (1u << nf12) : 0u,a12=base12;
 if (P0A_OPS + 64ULL * (u64)na12 > CAP_P0A_OPS){return 0;}P0A_OPS += 64ULL * (u64)na12;
 for (u32 i12=0u;i12 < na12;i12++){
 if (i12 != 0u){a12 ^= vec12[ctz32(i12)];}
 u32 t_a9=a13 - off_S(a12,0) - maj32(a12,a11,a10);
 for (u32 j13=0u;j13 < n_e13;j13++){
 u32 e13=s->e13_vals[j13],a9=e13 - t_a9;
 if (!off_chk_diff(a9,s->dA[9],s->xA[9],s->dS0[9],0) || off_dmaj(a11,0u,a10,0u,a9,s->dA[9]) != s->dMaj[12]){continue;}
 for (u32 ie=0u;ie < n_ve;ie++){
 if (s->valid_E[ie][3] != e13){continue;}
 u32 e10=s->valid_E[ie][0],e11=s->valid_E[ie][1],e12=s->valid_E[ie][2];
 u32 a8=off_prev_a(e12,a12,a11,a10,a9);
 if (!off_chk_diff(a8,s->dA[8],s->xA[8],s->dS0[8],0) || off_dmaj(a10,0u,a9,s->dA[9],a8,s->dA[8]) != s->dMaj[11]){continue;}
 u32 a7=off_prev_a(e11,a11,a10,a9,a8);
 if (off_dmaj(a9,s->dA[9],a8,s->dA[8],a7,0u) != s->dMaj[10]){continue;}
 u32 a6=off_prev_a(e10,a10,a9,a8,a7);
 if (((a7 ^ a6) >> 30) & 1u){continue;}
 u32 a5=off_prev_a(E9_L2,a9,a8,a7,a6),a4=off_prev_a(E8_L2,a8,a7,a6,a5);
 u32 tot_f11=0u,pairs=p0a_score_hi19(s,a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,r2m,r2v,&tot_f11);
 if (pairs == 0u){continue;}
 u32 w12=e12 - a8 - E8_L2 - off_S(e11,1) - ch32(e11,e10,E9_L2) - K39_OFF[12];
 u32 w13=e13 - a9 - E9_L2 - off_S(e12,1) - ch32(e12,e11,e10) - K39_OFF[13];
 s->A[8]=a8;s->A[9]=a9;s->A[10]=a10;s->A[11]=a11;s->A[12]=a12;s->A[13]=a13;
 s->E[8]=E8_L2;s->E[9]=E9_L2;s->E[10]=e10;s->E[11]=e11;s->E[12]=e12;s->E[13]=e13;
 u32 n14=p0a_solve_step_w(s,14u);
 for (u32 i14=0u;i14 < n14;i14++){
 s->A[14]=s->as[0][i14];s->E[14]=s->es[0][i14];
 u32 n15=p0a_solve_step_w(s,15u);
 for (u32 i15=0u;i15 < n15;i15++){
 s->A[15]=s->as[1][i15];s->E[15]=s->es[1][i15];
 u32 n16=p0a_solve_step_w(s,16u);
 for (u32 i16=0u;i16 < n16;i16++){
 s->A[16]=s->as[2][i16];s->E[16]=s->es[2][i16];
 u32 t1_17=s->E[13] + off_S(s->E[16],1) + ch32(s->E[16],s->E[15],s->E[14]) + K39_OFF[17];
 u32 ba17=t1_17 + off_S(s->A[16],0) + maj32(s->A[16],s->A[15],s->A[14]),be17=s->A[13] + t1_17;
 for (u32 i17=0u;i17 < n17;i17++){
 if (P0A_OPS + 64ULL > CAP_P0A_OPS){return 0;}P0A_OPS += 64ULL;
 u32 e17=s->E17_list[i17],w17=e17 - be17;
 if ((off_s(w17 + 0xc0000000u,1) - off_s(w17,1)) != (0u - 0xffefe800u)){continue;}
 u32 a17=ba17 + w17;
 if (off_dch(e17,s->dE[17],s->E[16],s->dE[16],s->E[15],s->dE[15]) != s->dCh[18]){continue;}
 if (off_dmaj(a17,0u,s->A[16],s->dA[16],s->A[15],s->dA[15]) != s->dMaj[18]){continue;}
 u32 cand[14]={a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,w12,w13,s->ws[0][i14],s->ws[1][i15],s->ws[2][i16],w17};
 int better=!has_best || (pairs > best_pairs) || (pairs == best_pairs && tot_f11 > best_tot);
 if (!better && pairs == best_pairs && tot_f11 == best_tot){
 for (u32 z=0u;z < 14u;z++){if (cand[z] != best_c[z]){better=(cand[z] < best_c[z]);break;}}
 }
 if (better){
 has_best=1;best_pairs=pairs;best_tot=tot_f11;
 for (u32 z=0u;z < 14u;z++){best_c[z]=cand[z];}
 best_ae14_17[0]=s->A[14];best_ae14_17[1]=s->A[15];best_ae14_17[2]=s->A[16];best_ae14_17[3]=a17;
 best_ae14_17[4]=s->E[14];best_ae14_17[5]=s->E[15];best_ae14_17[6]=s->E[16];best_ae14_17[7]=e17;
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
 if (!has_best){return 0;}
 u32 w9=0u,w10=0u,w11=0u;int ok9=0,ok10=0,ok11=0;
 for (u32 t=0u;t < 65536u;t++){u32 tw9=t * 0x9e3779b9u;if (f9_ok_off(tw9)){w9=tw9;ok9=1;break;}}
 if (!ok9){return 0;}
 u32 cw11=best_c[7] - best_c[3] - off_S(best_c[6],1) - ch32(best_c[6],best_c[5],best_c[4]) - K39_OFF[11];
 u32 fm=0xe044c2abu,sub=0u;
 do{
 u32 tw11=0x16a83440u | sub,e7=cw11 - tw11;
 if ((e7 & r2m) == r2v && off_f11(tw11) == 1){w11=tw11;ok11=1;break;}
 sub=(sub - fm) & fm;
 }while (sub != 0u);
 if (!ok11){return 0;}
 u32 e7=cw11 - w11;
 for (u32 t=0u;t < 65536u;t++){
 u32 tw10=t * 0x9e3779b9u;
 if (f10_ok(tw10)){
 u32 e6=best_c[6] - best_c[2] - off_S(best_c[5],1) - ch32(best_c[5],best_c[4],e7) - K39_OFF[10] - tw10;
 if ((((e6 ^ e7) >> 30) & 1u) == 0u){w10=tw10;ok10=1;break;}
 }
 }
 if (!ok10){return 0;}
 u32 w9_11[3]={w9,w10,w11};
 if (!p0a_verify_19(s,best_c,w9_11)){return 0;}
 CORE_A4=best_c[0];CORE_A5=best_c[1];CORE_A6=best_c[2];CORE_A7=best_c[3];
 CORE_E8=best_c[4];CORE_E9=best_c[5];CORE_E10=best_c[6];CORE_E11=best_c[7];
 CORE_W12=best_c[8];CORE_W13=best_c[9];CORE_W14=best_c[10];CORE_W15=best_c[11];
 CORE_G16=best_c[12];CORE_G17=best_c[13];
 s->w9_11[0]=w9;s->w9_11[1]=w10;s->w9_11[2]=w11;
 S1_W14=off_s(CORE_W14,1);S1_W15=off_s(CORE_W15,1);S1_G16=off_s(CORE_G16,1);
 u32 a14=best_ae14_17[0],a15=best_ae14_17[1],a16=best_ae14_17[2],a17_0=best_ae14_17[3];
 u32 e14=best_ae14_17[4],e15=best_ae14_17[5],e16=best_ae14_17[6],e17_0=best_ae14_17[7];
 CORE_A16=a16;CORE_A16P=a16+s->dA[16];CORE_E16=e16;CORE_E16P=e16+s->dE[16];
 CORE_DA15=s->dA[15];CORE_DE15=s->dE[15];
 CORE_A17_0=a17_0;CORE_E17_0=e17_0;CORE_E17P_0=e17_0+s->dE[17];
 u32 t1_18_0=e14 + off_S(e17_0,1) + ch32(e17_0,e16,e15) + K39_OFF[18];
 E18_BASE_0=a14 + t1_18_0;
 A18_BASE_0=t1_18_0 + off_S(a17_0,0) + maj32(a17_0,a16,a15);
 C_BASE=CORE_E9 - CORE_A5 - CORE_A5 + off_S(CORE_A4,0) - off_S(CORE_E8,1) - K39_OFF[9];
 E7_BASE=CORE_A7 - off_S(CORE_A6,0) - maj32(CORE_A6,CORE_A5,CORE_A4);
 C_E6_BASE=CORE_A6 - off_S(CORE_A5,0);
 C_W11=CORE_E11 - CORE_A7 - off_S(CORE_E10,1) - ch32(CORE_E10,CORE_E9,CORE_E8) - K39_OFF[11];
 CA3_BASE=C_W11 - E7_BASE;
 R2_MASK_R=r2m;R2_VAL_R=r2v;
 return 1;
}
NOINLINE int phase_P0b_certify(u32 w9,u32 w10,u32 w11){
 u32 c0=CORE_A4,c1=CORE_A5,c2=CORE_A6,c3=CORE_A7,c4=CORE_E8,c5=CORE_E9,c6=CORE_E10,c7=CORE_E11;
 u32 c8=CORE_W12,c9=CORE_W13,c10=CORE_W14,c11=CORE_W15,c12=CORE_G16,c13=CORE_G17;
 u32 e11=c7 - c3 - S1(c6) - ch32(c6,c5,c4) - 0x550c7dc3u - w11;
 u32 e10=c6 - c2 - S1(c5) - ch32(c5,c4,e11) - 0x243185beu - w10;
 u32 e9=c5 - c1 - S1(c4) - ch32(c4,e11,e10) - 0x12835b01u - w9;
 u32 e8_base=c4 - c0 - S1(e11) - ch32(e11,e10,e9) - 0xd807aa98u;
 u32 m1_base=c13 - s1(c11) - w10,m0_base=c12 - s1(c10) - w9,w9y=w9 + 0xf7801000u;
 u32 w18_sub=E18_BASE_0 + S1_G16 + w11;
 u32 cx18=A18_BASE_0 - E18_BASE_0;
 u64 ae0_0=pk2(c3,c2),ae0_1=pk2(c1,c0),ae0_2=pk2(e11,e10);
 u64 m8_1=pk2(w10,w11),m8_2=pk2(c8,c9),m8_3=pk2(c10,c11);
 u64 my_1=pk2(w10+0xc0000000u,w11+0x0601dcd4u),my_2=pk2(c8+0xffefe800u,c9);
 u256_t kq0=P0B_KQ0,lim_t=P0B_LIM_T,lim_h=P0B_LIM_H;
 u256_t trial=vz(),h_p0b=vz();
    while (uorder256_lt(trial, lim_t)) {
 u256_t r;independent_uniform_random256(&r);trial=add256(trial,1u);
 u32 e18_tgt=(((u32)(r.w0 >> 32)) & 0x7f7d62feu) | 0x00020000u;
 u32 dch19=ch32(e18_tgt,CORE_E17P_0,CORE_E16P) - ch32(e18_tgt,CORE_E17_0,CORE_E16);
 u32 dt1_19=CORE_DE15 + dch19;
 if ((CORE_DA15 + dt1_19) != 0xfff80020u){continue;}
 u32 a18_tgt=e18_tgt + cx18;
 u32 a18p=a18_tgt + 0xc0000000u;
 u32 dt2_19=(S0(a18p) - S0(a18_tgt)) + (maj32(a18p,CORE_A17_0,CORE_A16P) - maj32(a18_tgt,CORE_A17_0,CORE_A16));
 if ((dt1_19 + dt2_19) != 0u){continue;}
 u32 w8=((u32)r.w0) & 0xbfffffffu;
 u32 sw8=s0(w8);
 w8 ^= (((sw8 >> 27) & 1u) << 2) | (((sw8 >> 23) & 1u) << 9) | ((((sw8 >> 12) ^ 1u) & 1u) << 19);
 if (!f8_ok(w8)){continue;}
 if (uorder256_gt(add256(h_p0b,2u),lim_h)){break;}
 u32 m3=(u32)r.w1,m4=(u32)(r.w1>>32),m5=(u32)r.w2,m6=(u32)(r.w2>>32),m7=(u32)r.w3;
 u32 m2=e18_tgt - w18_sub - s0(m3);
 u32 m1=m1_base - s0(m2),m0=m0_base - s0(m1),e8=e8_base - w8;
 u256_t ae=u256_mk4(ae0_0,ae0_1,ae0_2,pk2(e9,e8));
 u256_t mq=u256_mk4(pk2(m7,m6),pk2(m5,m4),pk2(m3,m2),pk2(m1,m0));
 u256_t cvw=p0b_bwd8_reg(ae,kq0,mq);
 u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
 u256_t mx8=u256_mk4(pk2(w8,w9),m8_1,m8_2,m8_3);
 u256_t my8=u256_mk4(pk2(w8 + 0x40000000u,w9y),my_1,my_2,m8_3);
 u256_t dx=compress39_reg(cvw,m07,mx8),dy=compress39_reg(cvw,m07,my8);
 h_p0b=add256(h_p0b,2u);
 if (!u256_nz(vx(dx,dy))){
 OUTBUF_0=cvw;OUTBUF_1=m07;OUTBUF_2=mx8;
 return 1;
 }
 }
 return 0;
}
NOINLINE int p1_eval_e7(u32 e7,u32 s1e9,u32 *a3o,u32 *c6o,u32 *kapo){
 int tr=off_f11(C_W11 - e7);
 if (tr > 0){
 u32 a3=e7 - E7_BASE,c6=C_E6_BASE - maj32(CORE_A5,CORE_A4,a3);
 *a3o=a3;*c6o=c6;*kapo=CORE_E10 - CORE_A6 - c6 - s1e9 - ch32(CORE_E9,CORE_E8,e7) - K39_OFF[10];
 }
 return tr;
}
NOINLINE u64 p2_dp33(u32 a4,u32 a3,u32 c6,u32 e8,u32 e7,u32 fib,u64 dp[33][4]){
 u32 e7b30=(e7 >> 30) & 1u;
 dp[32][0]=dp[32][1]=dp[32][2]=dp[32][3]=1ULL;
 for (int b=31;b >= 0;b--){
 int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
 for (int ce=0;ce < 2;ce++){for (int br=0;br < 2;br++){
 u64 t=0ULL;
 for (int v=0;v < 2;v++){int s6=v + bc6 + ce;if (b == 30 && (s6 & 1) != (int)e7b30){continue;}int d=(v?m1:m0)-(be8?be7:(s6&1))-br;if ((d&1)==bf){t += dp[b+1][((s6>>1)<<1)|(d<0)];}}
 dp[b][(ce<<1)|br]=t;
 }}
 }
 return dp[0][0];
}
NOINLINE void p12_fib_probe(p12_scratch_t *scr,u32 a4,u32 a3,u32 e8,u32 e7,u32 c6,u32 wm,u32 n_t,u32 *best_w,u32 *best_f){
 u32 e7b30=(e7 >> 30) & 1u;
 for (u32 t=0u;t < n_t;t++){
 u32 a2=t * 0x9e3779b9u,e6=a2 + c6;
 if (((e6 >> 30) & 1u) != e7b30){continue;}
 u32 f0=(maj32(a4,a3,a2) - ch32(e8,e7,e6)) & 0x3fffffffu;
 if ((f0 & 0x1fu) != 0x14u){continue;}
 u32 hs=(f0 * 2654435761u) >> 19;
 for (u32 p=0u;p < 8192u;p++){
 u32 sl=(hs + p) & 8191u;
 if (scr->fib_key[sl] == 0xffffffffu){scr->fib_key[sl]=f0;scr->fib_wt[sl]=wm;if (wm > *best_w){*best_w=wm;*best_f=f0;}break;}
 if (scr->fib_key[sl] == f0){scr->fib_wt[sl] += wm;if (scr->fib_wt[sl] > *best_w){*best_w=scr->fib_wt[sl];*best_f=f0;}break;}
 }
 }
}
#define CMK(P) P##_A0=a2b[0];P##_A1=a2b[1];P##_A2=a2b[2];P##_A3=a2b[3];P##_A4=a2b[4];P##_A5=a2b[5];P##_A6=a2b[6];P##_A7=a2b[7];P##_A8=a2b[8];P##_A9=a2b[9];P##_A10=a2b[10];P##_D1=Db[1];P##_D2=Db[2];P##_D3=Db[3];P##_D4=Db[4];P##_D5=Db[5];P##_D6=Db[6];P##_D7=Db[7];P##_D8=Db[8];P##_D9=Db[9];P##_D10=Db[10];P##_D11=Db[11];break
static void p2_commit_k4_blk(u32 idx,const u256_t a2b[11],const u256_t Db[12]){
 switch(idx){
 case 0:CMK(K4_C0_B0);case 1:CMK(K4_C0_B1);case 2:CMK(K4_C0_B2);case 3:CMK(K4_C0_B3);
 case 4:CMK(K4_C1_B0);case 5:CMK(K4_C1_B1);case 6:CMK(K4_C1_B2);case 7:CMK(K4_C1_B3);
 case 8:CMK(K4_C2_B0);case 9:CMK(K4_C2_B1);case 10:CMK(K4_C2_B2);case 11:CMK(K4_C2_B3);
 default:break;
}
}
#undef CMK
NOINLINE void phase_P1_P2_build_k4(void){
 p12_scratch_t *scr=&OFF_SCRATCH.p12;
 u32 a4=CORE_A4,a5=CORE_A5,e8=CORE_E8,e7b=E7_BASE,c6b=C_E6_BASE,s1e9=off_S(CORE_E9,1);
 for (u32 i=0u;i < 4096u;i++){scr->pkw_ht[i]=0u;}
 for (u32 i=0u;i < 256u;i++){scr->sc[i]=0u;scr->span_kap[i]=0u;scr->span_tier[i]=0u;scr->k11_rank[i]=0u;}
 u32 fm=~R2_MASK_R,sub=0u,nhi=0u,nk11=0u,a3,c6,kap;
 do{
 if (p1_eval_e7(R2_VAL_R | sub,s1e9,&a3,&c6,&kap) > 0){
 u32 hi19=(kap >> 11) & 0x7ffffu,k=0u;
 while (k < nhi && scr->hi_v[k] != hi19){k++;}
 if (k == nhi && nhi < 64u){scr->hi_v[nhi]=hi19;scr->hi_c[nhi]=0u;nhi++;}
 if (k < nhi){scr->hi_c[k]++;}
 }
 sub=(sub - fm) & fm;
 }while (sub != 0u);
 u32 best_pair_w=0u;HI19_0_R=0u;HI19_1_R=0u;
 for (u32 i=0u;i < nhi;i++){
 u32 h0=scr->hi_v[i];if (!((h0 >> 3) & 1u) || scr->hi_c[i] != 1024u){continue;}
 u32 h1=h0 ^ 8u,has1=0u;
 for (u32 j=0u;j < nhi;j++){if (scr->hi_v[j] == h1 && scr->hi_c[j] == 1024u){has1=1u;break;}}
 if (!has1){continue;}
 for (u32 k=0u;k < 8192u;k++){scr->fib_key[k]=0xffffffffu;scr->fib_wt[k]=0u;}
 u32 mw=0u,mf=0u,nseen=0u;sub=0u;
 do{
 u32 e7=R2_VAL_R | sub;int tr=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);
 if (tr > 0){
 u32 hi19=(kap >> 11) & 0x7ffffu;
 if ((hi19 == h0 || hi19 == h1) && ((nseen++ & 7u) == 0u)){p12_fib_probe(scr,a4,a3,e8,e7,c6,(tr == 1) ? 2u : 1u,256u,&mw,&mf);}
 }
 sub=(sub - fm) & fm;
 }while (sub != 0u);
 if (mw > best_pair_w){best_pair_w=mw;HI19_0_R=h0;HI19_1_R=h1;}
 }
 sub=0u;
 do{
 u32 e7=R2_VAL_R | sub;int tier=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);
 if (tier > 0){
 u32 hi19=(kap >> 11) & 0x7ffffu;
 if (hi19 == HI19_0_R || hi19 == HI19_1_R){
 u32 si=kap_to_t2_idx_off(kap),k11=kap & 0x7ffu,kr=0u;
 while (kr < nk11 && scr->k11_vals[kr] != k11){kr++;}
 if (kr == nk11 && nk11 < 24u){scr->k11_vals[nk11++]=k11;}
 scr->span_kap[si]=kap;scr->span_tier[si]=(u8)tier;scr->k11_rank[si]=(u8)kr;
 if (scr->sc[si] < 16u){scr->tmp[si][scr->sc[si]++]=((u64)e7 << 32) | (u64)a3;}
 }
 }
 sub=(sub - fm) & fm;
 }while (sub != 0u);
 for (u32 i=0u;i < 8192u;i++){scr->fib_key[i]=0xffffffffu;scr->fib_wt[i]=0u;}
 u32 best_mode=0u,best_mw=0u;
 for (u32 si=0u;si < 256u;si++){
 u32 c=scr->sc[si],wm=(scr->span_tier[si] == 1u) ? 2u : 1u;
 for (u32 q=0u;q < c;q++){
 a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
 p12_fib_probe(scr,a4,a3,e8,e7,c6,wm,64u,&best_mw,&best_mode);
 }
 }
 for (u32 k=0u;k < 135u;k++){
 u32 fib0=(best_mode + (k - 67u) * 32u) & 0x3fffffffu;u64 wtot=0ULL;
 for (u32 si=0u;si < 256u;si++){
 u32 c=scr->sc[si];if (c == 0u){continue;}u64 wm=(scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
 for (u32 q=0u;q < c;q++){
 a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
 wtot += (p2_dp33(a4,a3,c6,e8,e7,fib0,scr->dp) + p2_dp33(a4,a3,c6,e8,e7,fib0 | 0xc0000000u,scr->dp)) * wm;
 }
 }
 scr->f135[k]=fib0;scr->w135[k]=wtot;scr->ord[k]=k;
 }
 for (u32 i=1u;i < 135u;i++){
 u32 ki=scr->ord[i],j=i;u64 kw=scr->w135[ki];
 while (j > 0u && (scr->w135[scr->ord[j-1u]] < kw || (scr->w135[scr->ord[j-1u]] == kw && scr->f135[scr->ord[j-1u]] > scr->f135[ki]))){scr->ord[j]=scr->ord[j-1u];j--;}
 scr->ord[j]=ki;
 }
 u32 top3[3]={scr->f135[scr->ord[0]],scr->f135[scr->ord[1]],scr->f135[scr->ord[2]]};
 F0_0_R=top3[0];F0_1_R=top3[1];F0_2_R=top3[2];
 K4_C2_B3_VMASK=vz();
 for (u32 ci=0u;ci < 3u;ci++){
 u32 fib0=top3[ci],np=0u;
 for (u32 si=0u;si < 256u;si++){
 u32 c=scr->sc[si];if (c == 0u){continue;}
 u32 k11=scr->span_kap[si] & 0x7ffu,kr=scr->k11_rank[si];u64 wm=(scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
 for (u32 q=0u;q < c;q++){
 a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
 for (u32 fi=0u;fi < 2u;fi++){
 u32 fib=fib0 | (fi ? 0xc0000000u : 0u);
 if (p2_dp33(a4,a3,c6,e8,e7,fib,scr->dp) == 0ULL){continue;}
 u32 (*cf)[4]=scr->fwd,(*nf)[4]=scr->nfwd;
 for (int i=0;i < 4;i++){cf[0][i]=0u;}cf[0][0]=1u;
 for (int b=0;b < 11;b++){
 int lim=1 << b;
 for (int a2=0;a2 < lim * 2;a2++){for (int st=0;st < 4;st++){nf[a2][st]=0u;}}
 int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
 for (int a2=0;a2 < lim;a2++){for (int st=0;st < 4;st++){
 u32 cvv=cf[a2][st];if (cvv == 0u){continue;}
 for (int v=0;v < 2;v++){int s6=v + bc6 + (st>>1),d=(v?m1:m0)-(be8?be7:(s6&1))-(st&1);if ((d&1)==bf){nf[a2|(v<<b)][((s6>>1)<<1)|(d<0)] += cvv;}}
 }}
 u32 (*swp)[4]=cf;cf=nf;nf=swp;
 }
 for (u32 a2=0u;a2 < 2048u;a2++){
 u64 addv=0ULL;for (int st=0;st < 4;st++){if (cf[a2][st] && scr->dp[11][st]){addv += (u64)cf[a2][st] * scr->dp[11][st] * wm;}}
 if (addv != 0ULL){
 u32 pk=(k11 << 11) | a2,hs=(pk * 2654435761u) >> 20u;
 for (u32 pr=0u;pr < 4096u;pr++){
 u32 sl=(hs + pr) & 4095u;u16 h=scr->pkw_ht[sl];
 if (h == 0u){if (np < 2048u){scr->pkw_ht[sl]=(u16)(np + 1u);scr->pkl[np].pk=pk;scr->pkl[np].w=addv;scr->pkl[np].pad=kr;np++;}break;}
 if (scr->pkl[h - 1u].pk == pk){scr->pkl[h - 1u].w += addv;break;}
 }
 }
 }
 }
 }
 }
 for (u32 i=0u;i < 4096u;i++){scr->pkw_ht[i]=0u;}
 for (u32 i=1u;i < np;i++){pkw_t key=scr->pkl[i];u32 j=i;while (j > 0u && (scr->pkl[j-1u].w < key.w || (scr->pkl[j-1u].w == key.w && scr->pkl[j-1u].pk > key.pk))){scr->pkl[j]=scr->pkl[j-1u];j--;}scr->pkl[j]=key;}
 for (u32 bi=0u;bi < 4u;bi++){
 u32 st=bi * 256u,en=(st + 256u < np) ? (st + 256u) : np;
 u256_t a2b[11],Db[12];
 for (u32 b=0u;b < 11u;b++){a2b[b]=vz();}
 for (u32 b=0u;b < 12u;b++){Db[b]=vz();}
 for (u32 ln=0u;ln < 256u;ln++){
 u32 src=(st + ln < en) ? (st + ln) : st;
 u32 pk=scr->pkl[src].pk,a2=pk & 0x7ffu,k11=pk >> 11,nk=(~k11) & 0x7ffu,D=a2 + nk + 1u;
 for (u32 b=0u;b < 11u;b++){if ((a2 >> b) & 1u){off_u256_setbit(&a2b[b],ln);}}
 for (u32 b=1u;b < 12u;b++){if ((D >> b) & 1u){off_u256_setbit(&Db[b],ln);}}
 if (ci == 2u && bi == 3u && st + ln < en){off_u256_setbit(&K4_C2_B3_VMASK,ln);}
 }
 p2_commit_k4_blk(ci * 4u + bi,a2b,Db);
 }
 }
}
/* ============================================================================
 * ONLINE ENGINE (P4) — 100% ZERO POINTERS, ZERO ARRAYS, UNCONDITIONAL FIXED WRITES!
 * ============================================================================ */
#define SC_HA(sc, a, c, s_out, c_out) do { \
 if (sc){(s_out)=vxn((a),(c));(c_out)=u256_dm_or((a),(c));}\
 else{(s_out)=vx((a),(c));(c_out)=va((a),(c));}\
}while (0)
#define SC_HAC(sc, a, c, c_out) do { \
 if (sc){(c_out)=u256_dm_or((a),(c));}\
 else{(c_out)=va((a),(c));}\
}while (0)
#define SC_HA8_SAME(sc, a, c, z, co) do { \
 if (sc){z##0=vxn((a),c##0);co##0=u256_dm_or((a),c##0);z##1=vxn((a),c##1);co##1=u256_dm_or((a),c##1);z##2=vxn((a),c##2);co##2=u256_dm_or((a),c##2);z##3=vxn((a),c##3);co##3=u256_dm_or((a),c##3);z##4=vxn((a),c##4);co##4=u256_dm_or((a),c##4);z##5=vxn((a),c##5);co##5=u256_dm_or((a),c##5);z##6=vxn((a),c##6);co##6=u256_dm_or((a),c##6);z##7=vxn((a),c##7);co##7=u256_dm_or((a),c##7);}\
 else{z##0=vx((a),c##0);co##0=va((a),c##0);z##1=vx((a),c##1);co##1=va((a),c##1);z##2=vx((a),c##2);co##2=va((a),c##2);z##3=vx((a),c##3);co##3=va((a),c##3);z##4=vx((a),c##4);co##4=va((a),c##4);z##5=vx((a),c##5);co##5=va((a),c##5);z##6=vx((a),c##6);co##6=va((a),c##6);z##7=vx((a),c##7);co##7=va((a),c##7);}\
}while (0)
#define SC_HA8(sc, a, c, z, co) do { \
 if (sc){z##0=vxn(a##0,c##0);co##0=u256_dm_or(a##0,c##0);z##1=vxn(a##1,c##1);co##1=u256_dm_or(a##1,c##1);z##2=vxn(a##2,c##2);co##2=u256_dm_or(a##2,c##2);z##3=vxn(a##3,c##3);co##3=u256_dm_or(a##3,c##3);z##4=vxn(a##4,c##4);co##4=u256_dm_or(a##4,c##4);z##5=vxn(a##5,c##5);co##5=u256_dm_or(a##5,c##5);z##6=vxn(a##6,c##6);co##6=u256_dm_or(a##6,c##6);z##7=vxn(a##7,c##7);co##7=u256_dm_or(a##7,c##7);}\
 else{z##0=vx(a##0,c##0);co##0=va(a##0,c##0);z##1=vx(a##1,c##1);co##1=va(a##1,c##1);z##2=vx(a##2,c##2);co##2=va(a##2,c##2);z##3=vx(a##3,c##3);co##3=va(a##3,c##3);z##4=vx(a##4,c##4);co##4=va(a##4,c##4);z##5=vx(a##5,c##5);co##5=va(a##5,c##5);z##6=vx(a##6,c##6);co##6=va(a##6,c##6);z##7=vx(a##7,c##7);co##7=va(a##7,c##7);}\
}while (0)
#define SC_HAC8(sc, a, c, co) do { \
 if (sc){co##0=u256_dm_or(a##0,c##0);co##1=u256_dm_or(a##1,c##1);co##2=u256_dm_or(a##2,c##2);co##3=u256_dm_or(a##3,c##3);co##4=u256_dm_or(a##4,c##4);co##5=u256_dm_or(a##5,c##5);co##6=u256_dm_or(a##6,c##6);co##7=u256_dm_or(a##7,c##7);}\
 else{co##0=va(a##0,c##0);co##1=va(a##1,c##1);co##2=va(a##2,c##2);co##3=va(a##3,c##3);co##4=va(a##4,c##4);co##5=va(a##5,c##5);co##6=va(a##6,c##6);co##7=va(a##7,c##7);}\
}while (0)
#define S1_INIT_BLK(k, inv) do { \
 u8 _af=add8(c9_lo6,(inv));a0_lo##k=and8(_af,0x3fu);u1 _c6=(u1)(_af>>6);\
 u8 _ef=add8(a0_lo##k,ce0_lo6);e0_lo##k=and8(_ef,0x3fu);u1 _e6=(u1)(_ef>>6);\
 a0_6_##k=NLANE_BIT_0;if (x1(c9b6,_c6)){a0_6_##k=vn(a0_6_##k);}\
 if (a1(c9b6,_c6)){cin##k=v1();}else if (o1(c9b6,_c6)){cin##k=NLANE_BIT_0;}else{cin##k=vz();}\
 s1e0_##k=a0_6_##k;if (x1(ce0b6,_e6)){s1e0_##k=vn(s1e0_##k);}\
 if (a1(ce0b6,_e6)){ce##k=v1();}else if (o1(ce0b6,_e6)){ce##k=a0_6_##k;}else{ce##k=vz();}\
}while (0)
#define S1_S9_3(k) do { u256_t _o=vo(cin##k,ce##k), _g=va(cin##k,ce##k), _x=vx(_o,_g); s1e3_##k=vn(_x); s1e4_##k=vn(_o); tmp##k=_o; } while (0)
#define S1_S9_2(k) do { u256_t _o=vo(cin##k,ce##k), _g=va(cin##k,ce##k), _x=vx(_o,_g); s1e3_##k=_x;           s1e4_##k=vn(_g); tmp##k=_g; } while (0)
#define S1_S9_1(k) do { u256_t _o=vo(cin##k,ce##k), _g=va(cin##k,ce##k), _x=vx(_o,_g); s1e3_##k=vn(_x); s1e4_##k=_o;           tmp##k=vz(); } while (0)
#define S1_S9_0(k) do { u256_t _o=vo(cin##k,ce##k), _g=va(cin##k,ce##k), _x=vx(_o,_g); s1e3_##k=_x;           s1e4_##k=_g;           tmp##k=vz(); } while (0)
ALWAYS_INLINE u256_t s1_epil_1blk(u8 a0_lo,u8 e0_lo,
 u256_t ab0,u256_t ab1,u256_t ab2,u256_t ab3,u256_t ab4,
 u256_t s1e0,u256_t s1e1,u256_t s1e2,u256_t s1e3,u256_t s1e4,
 u8 c0x1_5,u8 c0a1_5,u8 c4x5_5,u8 cv5_5,u8 cx0_5){
 u256_t s0a0=ab0,s0a1=ab1,s0a2=ab2,s0a3=ab3;
 if ((a0_lo>>2)&1u){s0a0=vn(ab0);}
 if ((a0_lo>>3)&1u){s0a1=vn(ab1);}
 if ((a0_lo>>4)&1u){s0a2=vn(ab2);}
 if ((a0_lo>>5)&1u){s0a3=vn(ab3);}
 u8 K_sc=sub8(add8(add8(cx0_5,xor8(c0a1_5,and8(a0_lo,c0x1_5))),xor8(cv5_5,and8(e0_lo,c4x5_5))),a0_lo);
 u256_t ls0,ls1,ls2,ls3,ls4,lc2,lc3,lc4,x1v;
 SC_HA((u1)((K_sc>>1)&1u),s0a1,s1e1,ls1,lc2);
 SC_HA((u1)((K_sc>>2)&1u),s0a2,s1e2,ls2,lc3);
 SC_HA((u1)((K_sc>>3)&1u),s0a3,s1e3,ls3,lc4);
 if (K_sc & 1u){ls0=vxn(s0a0,s1e0);x1v=vn(ls1);}
 else{ls0=vx(s0a0,s1e0);x1v=vx(ls1,s0a0);}
 ls4=vx(ab4,s1e4);if ((K_sc>>4)&1u){ls4=vn(ls4);}
 u256_t x2=vx(vx(ls2,lc2),ls1),c3=va(ls2,lc2);
 u256_t x3=vx(vx(ls3,lc3),c3),c4=vo(ls3,lc3);
 u256_t x4=vx(vx(ls4,lc4),c4);
 return va(va(va(va(vn(ls0),vn(x1v)),x2),vn(x3)),x4);
}
NOINLINE void s1_v5_8blk(u1 slow,u32 cv5,u32 c0x1,u32 c0a1,u32 c4x5,
 u32 C_e0,u32 C9_star,u32 C_X0,u1 p9_11,u1 a9_eq15,
 u8 S9_sum,u1 p18_21,u1 p_ge126,u8 lo7,u8 hi5){
 u8 c9_lo6=(u8)(C9_star&0x3fu),ce0_lo6=(u8)(C_e0&0x3fu);
 u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7,e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;
 u256_t a0_6_0,a0_6_1,a0_6_2,a0_6_3,a0_6_4,a0_6_5,a0_6_6,a0_6_7,cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7,ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7,s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7,s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7,s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7,s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;
 u256_t s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7,ab0_0,ab0_1,ab0_2,ab0_3,ab0_4,ab0_5,ab0_6,ab0_7,ab1_0,ab1_1,ab1_2,ab1_3,ab1_4,ab1_5,ab1_6,ab1_7,ab2_0,ab2_1,ab2_2,ab2_3,ab2_4,ab2_5,ab2_6,ab2_7,ab3_0,ab3_1,ab3_2,ab3_3,ab3_4,ab3_5,ab3_6,ab3_7,ab4_0,ab4_1,ab4_2,ab4_3,ab4_4,ab4_5,ab4_6,ab4_7,tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;
 u1 c9b6=(u1)((C9_star>>6)&1u),ce0b6=(u1)((C_e0>>6)&1u);
 S1_INIT_BLK(0,0x39u);S1_INIT_BLK(1,0x31u);S1_INIT_BLK(2,0x29u);S1_INIT_BLK(3,0x21u);
 S1_INIT_BLK(4,0x19u);S1_INIT_BLK(5,0x11u);S1_INIT_BLK(6,0x09u);S1_INIT_BLK(7,0x01u);
 SC_HA8_SAME((u1)((C9_star>>7)&1u),NLANE_BIT_1,cin,tmp,cin);SC_HA8((u1)((C_e0>>7)&1u),tmp,ce,s1e1_,ce);
 SC_HA8_SAME((u1)((C9_star>>8)&1u),NLANE_BIT_2,cin,tmp,cin);SC_HA8((u1)((C_e0>>8)&1u),tmp,ce,s1e2_,ce);
 if (!slow || !a9_eq15){
 u8 sl2=and8(S9_sum,3u);
 if (sl2 & 2u){
 if (sl2 & 1u){S1_S9_3(0);S1_S9_3(1);S1_S9_3(2);S1_S9_3(3);S1_S9_3(4);S1_S9_3(5);S1_S9_3(6);S1_S9_3(7);}
 else{S1_S9_2(0);S1_S9_2(1);S1_S9_2(2);S1_S9_2(3);S1_S9_2(4);S1_S9_2(5);S1_S9_2(6);S1_S9_2(7);}
 }else{
 if (sl2 & 1u){S1_S9_1(0);S1_S9_1(1);S1_S9_1(2);S1_S9_1(3);S1_S9_1(4);S1_S9_1(5);S1_S9_1(6);S1_S9_1(7);}
 else{S1_S9_0(0);S1_S9_0(1);S1_S9_0(2);S1_S9_0(3);S1_S9_0(4);S1_S9_0(5);S1_S9_0(6);S1_S9_0(7);}
 }
 if ((S9_sum>>2)&1u){s1e0_0=vxn(s1e0_0,tmp0);s1e0_1=vxn(s1e0_1,tmp1);s1e0_2=vxn(s1e0_2,tmp2);s1e0_3=vxn(s1e0_3,tmp3);s1e0_4=vxn(s1e0_4,tmp4);s1e0_5=vxn(s1e0_5,tmp5);s1e0_6=vxn(s1e0_6,tmp6);s1e0_7=vxn(s1e0_7,tmp7);}
 else{s1e0_0=vx(s1e0_0,tmp0);tmp0=vz();s1e0_1=vx(s1e0_1,tmp1);tmp1=vz();s1e0_2=vx(s1e0_2,tmp2);tmp2=vz();s1e0_3=vx(s1e0_3,tmp3);tmp3=vz();s1e0_4=vx(s1e0_4,tmp4);tmp4=vz();s1e0_5=vx(s1e0_5,tmp5);tmp5=vz();s1e0_6=vx(s1e0_6,tmp6);tmp6=vz();s1e0_7=vx(s1e0_7,tmp7);tmp7=vz();}
 if ((S9_sum>>3)&1u){s1e1_0=vxn(s1e1_0,tmp0);s1e1_1=vxn(s1e1_1,tmp1);s1e1_2=vxn(s1e1_2,tmp2);s1e1_3=vxn(s1e1_3,tmp3);s1e1_4=vxn(s1e1_4,tmp4);s1e1_5=vxn(s1e1_5,tmp5);s1e1_6=vxn(s1e1_6,tmp6);s1e1_7=vxn(s1e1_7,tmp7);}
 else{s1e1_0=vx(s1e1_0,tmp0);tmp0=vz();s1e1_1=vx(s1e1_1,tmp1);tmp1=vz();s1e1_2=vx(s1e1_2,tmp2);tmp2=vz();s1e1_3=vx(s1e1_3,tmp3);tmp3=vz();s1e1_4=vx(s1e1_4,tmp4);tmp4=vz();s1e1_5=vx(s1e1_5,tmp5);tmp5=vz();s1e1_6=vx(s1e1_6,tmp6);tmp6=vz();s1e1_7=vx(s1e1_7,tmp7);tmp7=vz();}
 if ((S9_sum>>4)&1u){ce0=v1();ce1=v1();ce2=v1();ce3=v1();ce4=v1();ce5=v1();ce6=v1();ce7=v1();}
 else{ce0=tmp0;ce1=tmp1;ce2=tmp2;ce3=tmp3;ce4=tmp4;ce5=tmp5;ce6=tmp6;ce7=tmp7;}
 }else{
 ab0_0=vn(cin0);ab0_1=vn(cin1);ab0_2=vn(cin2);ab0_3=vn(cin3);ab0_4=vn(cin4);ab0_5=vn(cin5);ab0_6=vn(cin6);ab0_7=vn(cin7);
 SC_HA8((u1)((C_e0>>9)&1u),ab0_,ce,s1e3_,ce);
 SC_HA8((u1)((C_e0>>10)&1u),ab0_,ce,s1e4_,ce);
 SC_HA8((u1)((C_e0>>11)&1u),ab0_,ce,tmp,ce);s1e0_0=vx(s1e0_0,tmp0);s1e0_1=vx(s1e0_1,tmp1);s1e0_2=vx(s1e0_2,tmp2);s1e0_3=vx(s1e0_3,tmp3);s1e0_4=vx(s1e0_4,tmp4);s1e0_5=vx(s1e0_5,tmp5);s1e0_6=vx(s1e0_6,tmp6);s1e0_7=vx(s1e0_7,tmp7);
 SC_HA8((u1)((C_e0>>12)&1u),ab0_,ce,tmp,ce);s1e1_0=vx(s1e1_0,tmp0);s1e1_1=vx(s1e1_1,tmp1);s1e1_2=vx(s1e1_2,tmp2);s1e1_3=vx(s1e1_3,tmp3);s1e1_4=vx(s1e1_4,tmp4);s1e1_5=vx(s1e1_5,tmp5);s1e1_6=vx(s1e1_6,tmp6);s1e1_7=vx(s1e1_7,tmp7);
 }
 if ((C9_star>>12)&1u){cin0=v1();cin1=v1();cin2=v1();cin3=v1();cin4=v1();cin5=v1();cin6=v1();cin7=v1();}
 else if (!slow || !p9_11){cin0=vz();cin1=vz();cin2=vz();cin3=vz();cin4=vz();cin5=vz();cin6=vz();cin7=vz();}
 SC_HA8_SAME((u1)((C9_star>>13)&1u),NLANE_BIT_3,cin,ab0_,cin);SC_HA8((u1)((C_e0>>13)&1u),ab0_,ce,tmp,ce);s1e2_0=vx(s1e2_0,tmp0);s1e2_1=vx(s1e2_1,tmp1);s1e2_2=vx(s1e2_2,tmp2);s1e2_3=vx(s1e2_3,tmp3);s1e2_4=vx(s1e2_4,tmp4);s1e2_5=vx(s1e2_5,tmp5);s1e2_6=vx(s1e2_6,tmp6);s1e2_7=vx(s1e2_7,tmp7);
 SC_HA8_SAME((u1)((C9_star>>14)&1u),NLANE_BIT_4,cin,ab1_,cin);SC_HA8((u1)((C_e0>>14)&1u),ab1_,ce,tmp,ce);s1e3_0=vx(s1e3_0,tmp0);s1e3_1=vx(s1e3_1,tmp1);s1e3_2=vx(s1e3_2,tmp2);s1e3_3=vx(s1e3_3,tmp3);s1e3_4=vx(s1e3_4,tmp4);s1e3_5=vx(s1e3_5,tmp5);s1e3_6=vx(s1e3_6,tmp6);s1e3_7=vx(s1e3_7,tmp7);
 SC_HA8_SAME((u1)((C9_star>>15)&1u),NLANE_BIT_5,cin,ab2_,cin);SC_HA8((u1)((C_e0>>15)&1u),ab2_,ce,tmp,ce);s1e4_0=vx(s1e4_0,tmp0);s1e4_1=vx(s1e4_1,tmp1);s1e4_2=vx(s1e4_2,tmp2);s1e4_3=vx(s1e4_3,tmp3);s1e4_4=vx(s1e4_4,tmp4);s1e4_5=vx(s1e4_5,tmp5);s1e4_6=vx(s1e4_6,tmp6);s1e4_7=vx(s1e4_7,tmp7);
 SC_HA8_SAME((u1)((C9_star>>16)&1u),NLANE_BIT_6,cin,ab3_,cin);if (slow && p_ge126){SC_HAC8((u1)((C_e0>>16)&1u),ab3_,ce,ce);}
 SC_HA8_SAME((u1)((C9_star>>17)&1u),NLANE_BIT_7,cin,ab4_,cin);if (slow && p_ge126){SC_HAC8((u1)((C_e0>>17)&1u),ab4_,ce,ce);}
 ab4_0=vx(a0_6_0,ab4_0);ab4_1=vx(a0_6_1,ab4_1);ab4_2=vx(a0_6_2,ab4_2);ab4_3=vx(a0_6_3,ab4_3);ab4_4=vx(a0_6_4,ab4_4);ab4_5=vx(a0_6_5,ab4_5);ab4_6=vx(a0_6_6,ab4_6);ab4_7=vx(a0_6_7,ab4_7);
 if (slow && p18_21){
 if ((C9_star>>22)&1u){ab0_0=vxn(ab0_0,cin0);ab0_1=vxn(ab0_1,cin1);ab0_2=vxn(ab0_2,cin2);ab0_3=vxn(ab0_3,cin3);ab0_4=vxn(ab0_4,cin4);ab0_5=vxn(ab0_5,cin5);ab0_6=vxn(ab0_6,cin6);ab0_7=vxn(ab0_7,cin7);}else{ab0_0=vx(ab0_0,cin0);cin0=vz();ab0_1=vx(ab0_1,cin1);cin1=vz();ab0_2=vx(ab0_2,cin2);cin2=vz();ab0_3=vx(ab0_3,cin3);cin3=vz();ab0_4=vx(ab0_4,cin4);cin4=vz();ab0_5=vx(ab0_5,cin5);cin5=vz();ab0_6=vx(ab0_6,cin6);cin6=vz();ab0_7=vx(ab0_7,cin7);cin7=vz();}
 if ((C9_star>>23)&1u){ab1_0=vxn(ab1_0,cin0);ab1_1=vxn(ab1_1,cin1);ab1_2=vxn(ab1_2,cin2);ab1_3=vxn(ab1_3,cin3);ab1_4=vxn(ab1_4,cin4);ab1_5=vxn(ab1_5,cin5);ab1_6=vxn(ab1_6,cin6);ab1_7=vxn(ab1_7,cin7);}else{ab1_0=vx(ab1_0,cin0);cin0=vz();ab1_1=vx(ab1_1,cin1);cin1=vz();ab1_2=vx(ab1_2,cin2);cin2=vz();ab1_3=vx(ab1_3,cin3);cin3=vz();ab1_4=vx(ab1_4,cin4);cin4=vz();ab1_5=vx(ab1_5,cin5);cin5=vz();ab1_6=vx(ab1_6,cin6);cin6=vz();ab1_7=vx(ab1_7,cin7);cin7=vz();}
 if ((C9_star>>24)&1u){ab2_0=vxn(ab2_0,cin0);ab2_1=vxn(ab2_1,cin1);ab2_2=vxn(ab2_2,cin2);ab2_3=vxn(ab2_3,cin3);ab2_4=vxn(ab2_4,cin4);ab2_5=vxn(ab2_5,cin5);ab2_6=vxn(ab2_6,cin6);ab2_7=vxn(ab2_7,cin7);}else{ab2_0=vx(ab2_0,cin0);cin0=vz();ab2_1=vx(ab2_1,cin1);cin1=vz();ab2_2=vx(ab2_2,cin2);cin2=vz();ab2_3=vx(ab2_3,cin3);cin3=vz();ab2_4=vx(ab2_4,cin4);cin4=vz();ab2_5=vx(ab2_5,cin5);cin5=vz();ab2_6=vx(ab2_6,cin6);cin6=vz();ab2_7=vx(ab2_7,cin7);cin7=vz();}
 if ((C9_star>>25)&1u){ab3_0=vxn(ab3_0,cin0);ab3_1=vxn(ab3_1,cin1);ab3_2=vxn(ab3_2,cin2);ab3_3=vxn(ab3_3,cin3);ab3_4=vxn(ab3_4,cin4);ab3_5=vxn(ab3_5,cin5);ab3_6=vxn(ab3_6,cin6);ab3_7=vxn(ab3_7,cin7);}else{ab3_0=vx(ab3_0,cin0);cin0=vz();ab3_1=vx(ab3_1,cin1);cin1=vz();ab3_2=vx(ab3_2,cin2);cin2=vz();ab3_3=vx(ab3_3,cin3);cin3=vz();ab3_4=vx(ab3_4,cin4);cin4=vz();ab3_5=vx(ab3_5,cin5);cin5=vz();ab3_6=vx(ab3_6,cin6);cin6=vz();ab3_7=vx(ab3_7,cin7);cin7=vz();}
 if ((C9_star>>26)&1u){ab4_0=vxn(ab4_0,cin0);ab4_1=vxn(ab4_1,cin1);ab4_2=vxn(ab4_2,cin2);ab4_3=vxn(ab4_3,cin3);ab4_4=vxn(ab4_4,cin4);ab4_5=vxn(ab4_5,cin5);ab4_6=vxn(ab4_6,cin6);ab4_7=vxn(ab4_7,cin7);}else{ab4_0=vx(ab4_0,cin0);ab4_1=vx(ab4_1,cin1);ab4_2=vx(ab4_2,cin2);ab4_3=vx(ab4_3,cin3);ab4_4=vx(ab4_4,cin4);ab4_5=vx(ab4_5,cin5);ab4_6=vx(ab4_6,cin6);ab4_7=vx(ab4_7,cin7);}
 }else{
 if ((C9_star>>22)&1u){ab0_0=vn(ab0_0);ab0_1=vn(ab0_1);ab0_2=vn(ab0_2);ab0_3=vn(ab0_3);ab0_4=vn(ab0_4);ab0_5=vn(ab0_5);ab0_6=vn(ab0_6);ab0_7=vn(ab0_7);}
 if ((C9_star>>23)&1u){ab1_0=vn(ab1_0);ab1_1=vn(ab1_1);ab1_2=vn(ab1_2);ab1_3=vn(ab1_3);ab1_4=vn(ab1_4);ab1_5=vn(ab1_5);ab1_6=vn(ab1_6);ab1_7=vn(ab1_7);}
 if ((C9_star>>24)&1u){ab2_0=vn(ab2_0);ab2_1=vn(ab2_1);ab2_2=vn(ab2_2);ab2_3=vn(ab2_3);ab2_4=vn(ab2_4);ab2_5=vn(ab2_5);ab2_6=vn(ab2_6);ab2_7=vn(ab2_7);}
 if ((C9_star>>25)&1u){ab3_0=vn(ab3_0);ab3_1=vn(ab3_1);ab3_2=vn(ab3_2);ab3_3=vn(ab3_3);ab3_4=vn(ab3_4);ab3_5=vn(ab3_5);ab3_6=vn(ab3_6);ab3_7=vn(ab3_7);}
 if ((C9_star>>26)&1u){ab4_0=vn(ab4_0);ab4_1=vn(ab4_1);ab4_2=vn(ab4_2);ab4_3=vn(ab4_3);ab4_4=vn(ab4_4);ab4_5=vn(ab4_5);ab4_6=vn(ab4_6);ab4_7=vn(ab4_7);}
 }
 if (slow && p_ge126){
 SC_HAC8((u1)(lo7&1u),cin,ce,tmp);
 if ((hi5>>0)&1u){s1e0_0=vxn(s1e0_0,tmp0);s1e0_1=vxn(s1e0_1,tmp1);s1e0_2=vxn(s1e0_2,tmp2);s1e0_3=vxn(s1e0_3,tmp3);s1e0_4=vxn(s1e0_4,tmp4);s1e0_5=vxn(s1e0_5,tmp5);s1e0_6=vxn(s1e0_6,tmp6);s1e0_7=vxn(s1e0_7,tmp7);}else{s1e0_0=vx(s1e0_0,tmp0);tmp0=vz();s1e0_1=vx(s1e0_1,tmp1);tmp1=vz();s1e0_2=vx(s1e0_2,tmp2);tmp2=vz();s1e0_3=vx(s1e0_3,tmp3);tmp3=vz();s1e0_4=vx(s1e0_4,tmp4);tmp4=vz();s1e0_5=vx(s1e0_5,tmp5);tmp5=vz();s1e0_6=vx(s1e0_6,tmp6);tmp6=vz();s1e0_7=vx(s1e0_7,tmp7);tmp7=vz();}
 if ((hi5>>1)&1u){s1e1_0=vxn(s1e1_0,tmp0);s1e1_1=vxn(s1e1_1,tmp1);s1e1_2=vxn(s1e1_2,tmp2);s1e1_3=vxn(s1e1_3,tmp3);s1e1_4=vxn(s1e1_4,tmp4);s1e1_5=vxn(s1e1_5,tmp5);s1e1_6=vxn(s1e1_6,tmp6);s1e1_7=vxn(s1e1_7,tmp7);}else{s1e1_0=vx(s1e1_0,tmp0);tmp0=vz();s1e1_1=vx(s1e1_1,tmp1);tmp1=vz();s1e1_2=vx(s1e1_2,tmp2);tmp2=vz();s1e1_3=vx(s1e1_3,tmp3);tmp3=vz();s1e1_4=vx(s1e1_4,tmp4);tmp4=vz();s1e1_5=vx(s1e1_5,tmp5);tmp5=vz();s1e1_6=vx(s1e1_6,tmp6);tmp6=vz();s1e1_7=vx(s1e1_7,tmp7);tmp7=vz();}
 if ((hi5>>2)&1u){s1e2_0=vxn(s1e2_0,tmp0);s1e2_1=vxn(s1e2_1,tmp1);s1e2_2=vxn(s1e2_2,tmp2);s1e2_3=vxn(s1e2_3,tmp3);s1e2_4=vxn(s1e2_4,tmp4);s1e2_5=vxn(s1e2_5,tmp5);s1e2_6=vxn(s1e2_6,tmp6);s1e2_7=vxn(s1e2_7,tmp7);}else{s1e2_0=vx(s1e2_0,tmp0);tmp0=vz();s1e2_1=vx(s1e2_1,tmp1);tmp1=vz();s1e2_2=vx(s1e2_2,tmp2);tmp2=vz();s1e2_3=vx(s1e2_3,tmp3);tmp3=vz();s1e2_4=vx(s1e2_4,tmp4);tmp4=vz();s1e2_5=vx(s1e2_5,tmp5);tmp5=vz();s1e2_6=vx(s1e2_6,tmp6);tmp6=vz();s1e2_7=vx(s1e2_7,tmp7);tmp7=vz();}
 if ((hi5>>3)&1u){s1e3_0=vxn(s1e3_0,tmp0);s1e3_1=vxn(s1e3_1,tmp1);s1e3_2=vxn(s1e3_2,tmp2);s1e3_3=vxn(s1e3_3,tmp3);s1e3_4=vxn(s1e3_4,tmp4);s1e3_5=vxn(s1e3_5,tmp5);s1e3_6=vxn(s1e3_6,tmp6);s1e3_7=vxn(s1e3_7,tmp7);}else{s1e3_0=vx(s1e3_0,tmp0);tmp0=vz();s1e3_1=vx(s1e3_1,tmp1);tmp1=vz();s1e3_2=vx(s1e3_2,tmp2);tmp2=vz();s1e3_3=vx(s1e3_3,tmp3);tmp3=vz();s1e3_4=vx(s1e3_4,tmp4);tmp4=vz();s1e3_5=vx(s1e3_5,tmp5);tmp5=vz();s1e3_6=vx(s1e3_6,tmp6);tmp6=vz();s1e3_7=vx(s1e3_7,tmp7);tmp7=vz();}
 if ((hi5>>4)&1u){s1e4_0=vxn(s1e4_0,tmp0);s1e4_1=vxn(s1e4_1,tmp1);s1e4_2=vxn(s1e4_2,tmp2);s1e4_3=vxn(s1e4_3,tmp3);s1e4_4=vxn(s1e4_4,tmp4);s1e4_5=vxn(s1e4_5,tmp5);s1e4_6=vxn(s1e4_6,tmp6);s1e4_7=vxn(s1e4_7,tmp7);}else{s1e4_0=vx(s1e4_0,tmp0);s1e4_1=vx(s1e4_1,tmp1);s1e4_2=vx(s1e4_2,tmp2);s1e4_3=vx(s1e4_3,tmp3);s1e4_4=vx(s1e4_4,tmp4);s1e4_5=vx(s1e4_5,tmp5);s1e4_6=vx(s1e4_6,tmp6);s1e4_7=vx(s1e4_7,tmp7);}
 }else{
 if ((hi5>>0)&1u){s1e0_0=vn(s1e0_0);s1e0_1=vn(s1e0_1);s1e0_2=vn(s1e0_2);s1e0_3=vn(s1e0_3);s1e0_4=vn(s1e0_4);s1e0_5=vn(s1e0_5);s1e0_6=vn(s1e0_6);s1e0_7=vn(s1e0_7);}
 if ((hi5>>1)&1u){s1e1_0=vn(s1e1_0);s1e1_1=vn(s1e1_1);s1e1_2=vn(s1e1_2);s1e1_3=vn(s1e1_3);s1e1_4=vn(s1e1_4);s1e1_5=vn(s1e1_5);s1e1_6=vn(s1e1_6);s1e1_7=vn(s1e1_7);}
 if ((hi5>>2)&1u){s1e2_0=vn(s1e2_0);s1e2_1=vn(s1e2_1);s1e2_2=vn(s1e2_2);s1e2_3=vn(s1e2_3);s1e2_4=vn(s1e2_4);s1e2_5=vn(s1e2_5);s1e2_6=vn(s1e2_6);s1e2_7=vn(s1e2_7);}
 if ((hi5>>3)&1u){s1e3_0=vn(s1e3_0);s1e3_1=vn(s1e3_1);s1e3_2=vn(s1e3_2);s1e3_3=vn(s1e3_3);s1e3_4=vn(s1e3_4);s1e3_5=vn(s1e3_5);s1e3_6=vn(s1e3_6);s1e3_7=vn(s1e3_7);}
 if ((hi5>>4)&1u){s1e4_0=vn(s1e4_0);s1e4_1=vn(s1e4_1);s1e4_2=vn(s1e4_2);s1e4_3=vn(s1e4_3);s1e4_4=vn(s1e4_4);s1e4_5=vn(s1e4_5);s1e4_6=vn(s1e4_6);s1e4_7=vn(s1e4_7);}
 }
 u8 c0x1_5=(u8)(c0x1&31u),c0a1_5=(u8)(c0a1&31u),c4x5_5=(u8)(c4x5&31u),cv5_5=(u8)(cv5&31u),cx0_5=(u8)(C_X0&31u);
 S1_OUT_0=s1_epil_1blk(a0_lo0,e0_lo0,ab0_0,ab1_0,ab2_0,ab3_0,ab4_0,s1e0_0,s1e1_0,s1e2_0,s1e3_0,s1e4_0,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_1=s1_epil_1blk(a0_lo1,e0_lo1,ab0_1,ab1_1,ab2_1,ab3_1,ab4_1,s1e0_1,s1e1_1,s1e2_1,s1e3_1,s1e4_1,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_2=s1_epil_1blk(a0_lo2,e0_lo2,ab0_2,ab1_2,ab2_2,ab3_2,ab4_2,s1e0_2,s1e1_2,s1e2_2,s1e3_2,s1e4_2,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_3=s1_epil_1blk(a0_lo3,e0_lo3,ab0_3,ab1_3,ab2_3,ab3_3,ab4_3,s1e0_3,s1e1_3,s1e2_3,s1e3_3,s1e4_3,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_4=s1_epil_1blk(a0_lo4,e0_lo4,ab0_4,ab1_4,ab2_4,ab3_4,ab4_4,s1e0_4,s1e1_4,s1e2_4,s1e3_4,s1e4_4,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_5=s1_epil_1blk(a0_lo5,e0_lo5,ab0_5,ab1_5,ab2_5,ab3_5,ab4_5,s1e0_5,s1e1_5,s1e2_5,s1e3_5,s1e4_5,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_6=s1_epil_1blk(a0_lo6,e0_lo6,ab0_6,ab1_6,ab2_6,ab3_6,ab4_6,s1e0_6,s1e1_6,s1e2_6,s1e3_6,s1e4_6,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
 S1_OUT_7=s1_epil_1blk(a0_lo7,e0_lo7,ab0_7,ab1_7,ab2_7,ab3_7,ab4_7,s1e0_7,s1e1_7,s1e2_7,s1e3_7,s1e4_7,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_5);
}
#define X(d,a,b) d=vx((a),(b))
#define N(d,a,b) d=vxn((a),(b))
#define A(d,a,b) d=va((a),(b))
#define L(d,a,b) d=va(vn(a),(b))
#define R(d,a,b) d=va((a),vn(b))
#define K(d,a,b) d=va(vn(a),vn(b))
#define O(d,a,b) d=vo((a),(b))
#define P(d,a,b) d=vo(vn(a),(b))
#define Q(d,a,b) d=vo((a),vn(b))
#define M(d,a,b) d=vo(vn(a),vn(b))
#define S15_SUB25(P) \
 u256_t a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z;\
 if((f0>>5u)&1u){a=vn(BP_XV_P##P##_0);z=a;}else{a=BP_XV_P##P##_0;z=vz();}S15_Y0=a;\
 if((f0>>6u)&1u){b=vxn(BP_XV_P##P##_1,z);z=vo(vn(BP_XV_P##P##_1),z);}else{b=vx(BP_XV_P##P##_1,z);z=va(vn(BP_XV_P##P##_1),z);}S15_Y1=b;\
 if((f0>>7u)&1u){c=vxn(BP_XV_P##P##_2,z);z=vo(vn(BP_XV_P##P##_2),z);}else{c=vx(BP_XV_P##P##_2,z);z=va(vn(BP_XV_P##P##_2),z);}S15_Y2=c;\
 if((f0>>8u)&1u){d=vxn(BP_XV_P##P##_3,z);z=vo(vn(BP_XV_P##P##_3),z);}else{d=vx(BP_XV_P##P##_3,z);z=va(vn(BP_XV_P##P##_3),z);}S15_Y3=d;\
 if((f0>>9u)&1u){e=vxn(BP_XV_P##P##_4,z);z=vo(vn(BP_XV_P##P##_4),z);}else{e=vx(BP_XV_P##P##_4,z);z=va(vn(BP_XV_P##P##_4),z);}S15_Y4=e;\
 if((f0>>10u)&1u){f=vxn(BP_XV_P##P##_5,z);z=vo(vn(BP_XV_P##P##_5),z);}else{f=vx(BP_XV_P##P##_5,z);z=va(vn(BP_XV_P##P##_5),z);}S15_Y5=f;\
 if((f0>>11u)&1u){g=vxn(BP_XV_P##P##_6,z);z=vo(vn(BP_XV_P##P##_6),z);}else{g=vx(BP_XV_P##P##_6,z);z=va(vn(BP_XV_P##P##_6),z);}S15_Y6=g;\
 if((f0>>12u)&1u){h=vxn(BP_XV_P##P##_7,z);z=vo(vn(BP_XV_P##P##_7),z);}else{h=vx(BP_XV_P##P##_7,z);z=va(vn(BP_XV_P##P##_7),z);}S15_Y7=h;\
 if((f0>>13u)&1u){i=vxn(BP_XV_P##P##_8,z);z=vo(vn(BP_XV_P##P##_8),z);}else{i=vx(BP_XV_P##P##_8,z);z=va(vn(BP_XV_P##P##_8),z);}S15_Y8=i;\
 if((f0>>14u)&1u){j=vxn(BP_XV_P##P##_9,z);z=vo(vn(BP_XV_P##P##_9),z);}else{j=vx(BP_XV_P##P##_9,z);z=va(vn(BP_XV_P##P##_9),z);}S15_Y9=j;\
 if((f0>>15u)&1u){k=vxn(BP_XV_P##P##_10,z);z=vo(vn(BP_XV_P##P##_10),z);}else{k=vx(BP_XV_P##P##_10,z);z=va(vn(BP_XV_P##P##_10),z);}S15_Y10=k;\
 if((f0>>16u)&1u){l=vxn(BP_XV_P##P##_11,z);z=vo(vn(BP_XV_P##P##_11),z);}else{l=vx(BP_XV_P##P##_11,z);z=va(vn(BP_XV_P##P##_11),z);}S15_Y11=l;\
 if((f0>>17u)&1u){m=vxn(BP_XV_P##P##_12,z);z=vo(vn(BP_XV_P##P##_12),z);}else{m=vx(BP_XV_P##P##_12,z);z=va(vn(BP_XV_P##P##_12),z);}S15_Y12=m;\
 if((f0>>18u)&1u){n=vxn(BP_XV_P##P##_13,z);z=vo(vn(BP_XV_P##P##_13),z);}else{n=vx(BP_XV_P##P##_13,z);z=va(vn(BP_XV_P##P##_13),z);}S15_Y13=n;\
 if((f0>>19u)&1u){o=vxn(BP_XV_P##P##_14,z);z=vo(vn(BP_XV_P##P##_14),z);}else{o=vx(BP_XV_P##P##_14,z);z=va(vn(BP_XV_P##P##_14),z);}S15_Y14=o;\
 if((f0>>20u)&1u){p=vxn(BP_XV_P##P##_15,z);z=vo(vn(BP_XV_P##P##_15),z);}else{p=vx(BP_XV_P##P##_15,z);z=va(vn(BP_XV_P##P##_15),z);}S15_Y15=p;\
 if((f0>>21u)&1u){q=vxn(BP_XV_P##P##_16,z);z=vo(vn(BP_XV_P##P##_16),z);}else{q=vx(BP_XV_P##P##_16,z);z=va(vn(BP_XV_P##P##_16),z);}S15_Y16=q;\
 if((f0>>22u)&1u){r=vxn(BP_XV_P##P##_17,z);z=vo(vn(BP_XV_P##P##_17),z);}else{r=vx(BP_XV_P##P##_17,z);z=va(vn(BP_XV_P##P##_17),z);}S15_Y17=r;\
 if((f0>>23u)&1u){s=vxn(BP_XV_P##P##_18,z);z=vo(vn(BP_XV_P##P##_18),z);}else{s=vx(BP_XV_P##P##_18,z);z=va(vn(BP_XV_P##P##_18),z);}S15_Y18=s;\
 if((f0>>24u)&1u){t=vxn(BP_XV_P##P##_19,z);z=vo(vn(BP_XV_P##P##_19),z);}else{t=vx(BP_XV_P##P##_19,z);z=va(vn(BP_XV_P##P##_19),z);}S15_Y19=t;\
 if((f0>>25u)&1u){u=vxn(BP_XV_P##P##_20,z);z=vo(vn(BP_XV_P##P##_20),z);}else{u=vx(BP_XV_P##P##_20,z);z=va(vn(BP_XV_P##P##_20),z);}S15_Y20=u;\
 if((f0>>26u)&1u){v=vxn(BP_XV_P##P##_21,z);z=vo(vn(BP_XV_P##P##_21),z);}else{v=vx(BP_XV_P##P##_21,z);z=va(vn(BP_XV_P##P##_21),z);}S15_Y21=v;\
 if((f0>>27u)&1u){w=vxn(BP_XV_P##P##_22,z);z=vo(vn(BP_XV_P##P##_22),z);}else{w=vx(BP_XV_P##P##_22,z);z=va(vn(BP_XV_P##P##_22),z);}S15_Y22=w;\
 if((f0>>28u)&1u){x=vxn(BP_XV_P##P##_23,z);z=vo(vn(BP_XV_P##P##_23),z);}else{x=vx(BP_XV_P##P##_23,z);z=va(vn(BP_XV_P##P##_23),z);}S15_Y23=x;\
 if((f0>>29u)&1u){y=vxn(BP_XV_P##P##_24,z);}else{y=vx(BP_XV_P##P##_24,z);}S15_Y24=y;
#define S15_CORE_B0 \
 u256_t aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,am,an,ao,ap,aq,ar,as,at,au,av,aw,ax,ay,az,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bm,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,by,bz,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cm,cn,co,cp,cq,cr,cs,ct,cu,cv,cw,cx,cy,cz,da,db,dc,dd,de,df,dg,dh,di,dj,dk,dl,dm,dn,dp,dq,dr,ds,dt,du,dv,dw,dx,dy,dz,ea,eb,ec,ed,ee,ef,eg,eh,ei,ej,ek,el,em,en,eo,ep,eq,er,es,et,eu,ev,ew,ex,ey,ez,fa,fb,fc,fd,fe,ff,fg,fh,fi,fj,fk,fl,fm,fn,fo,fp,fq,fr,fs,ft,fu,fv,fw,fx,fy,fz,ga,gb,gc,gd,ge,gf,gg,gh,gi,gj,gk,gl,gm,gn,go,gp,gq,gr,gs,gt,gu,gv,gw,gx,gy,gz,ha,hb,hc,hd,he,hf,hg,hh,hi,hj,hk,hl,hm,hn,ho,hp,hq,hr,hs,ht,hu,hv,hw,hx,hy,hz,ia,ib,ic,id,ie,ig,ih,ii,ij,ik,il,im,in,io,ip,iq,ir,is,it,iu,iv,iw,ix,iy,iz,ja,jb,jc,jd,je,jf,jg,jh,ji,jj,jk,jl,jm,jn,jo,jp,jq,jr,js,jt,ju,jv,jw,jx,jy,jz,ka,kb,kc,kd,ke,kf,kg,kh,ki,kj,kk,kl,km,kn,ko,kp,kq,kr,ks,kt,ku,kv,kw,kx,ky,kz,la,lb,lc,ld,le,lf,lg,lh,li,lj,lk,ll,lm,ln,lo,lp,lq,lr,ls,lt,lu,lv,lw,lx,ly,lz,ma,mb,mc,md,me,mf,mg,mh,mi,mj,mk,ml,mm,mn,mo,mp,mq,mr,ms,mt,mu,mv,mw,mx,my,mz,na,nb,nc,nd,ne,nf,ng,nh,ni,nj,nk,nl,nm,nn,no,np,nq,nr,ns,nt,nu,nv,nw,nx,ny,nz,oa,ob,oc,od,oe,of,og,oh,oi,oj,ok,ol,om,on,oo,op,oq,or,os,ot,ou,ov,ow,ox,oy,oz,pa,pb,pc,pd,pe,pf,pg,ph,pi,pj,pk,pl,pm,pn,po,pp,pq,pr,ps,pt,pu,pv,pw,px,py,pz,qa,qb,qc,qd,qe,qf,qg,qh,qi,qj,qk,ql,qm,qn,qo,qp,qq,qr,qs,qt,qu,qv,qw,qx,qy,qz,ra,rb,rc,rd,re,rf,rg,rh,ri,rj,rk,rl,rm,rn,ro,rp,rq,rr,rs,rt,ru;\
X(aa,a,b);X(ab,g,x);X(ac,l,m);X(ad,j,t);X(ad,ac,ad);X(ae,k,ad);X(af,c,d);X(ag,ae,af);X(ah,ab,ag);X(ai,v,ah);X(aj,w,ai);X(ak,aa,aj);X(al,s,w);X(am,b,al);W(an,am,s);A(ao,w,x);X(ap,v,y);X(aq,h,ap);X(ar,ao,aq);K(ar,h,ar);X(as,ao,ar);X(at,i,ap);X(au,f,at);X(av,t,au);X(aw,as,av);X(ax,an,aw);X(ay,w,ap);X(az,ay,aa);X(ba,e,az);X(bb,ao,ba);G(bc,bb,e);X(bd,f,bc);K(ax,ax,bd);R(bd,t,an);X(be,n,at);X(bf,t,u);X(be,be,bf);X(bf,aa,be);X(bg,an,bf);X(bh,bd,bg);X(bi,as,bh);R(bi,bi,n);X(bj,ax,bi);X(bk,b,o);X(bl,ap,bk);X(bm,ao,bi);X(bn,bl,bm);X(bo,l,ay);X(bp,ao,bo);H(bn,bn,bp);X(bn,bc,bn);X(bq,bd,bn);X(bq,bq,bj);X(br,i,y);X(bs,ab,br);X(bt,o,u);X(bu,c,bt);X(ac,ac,bu);X(bu,bs,ac);X(bv,w,bu);X(bw,as,bv);X(bq,bq,bw);X(bx,g,br);X(by,w,ae);\
X(bz,o,by);X(ca,bx,bz);X(cb,as,ca);X(cc,a,bk);X(cd,g,y);X(ce,cc,cd);X(bc,ao,bc);X(bc,bj,bc);X(cf,ce,bc);X(bn,an,bn);X(cg,f,ad);X(ch,x,cg);X(ci,bn,ch);K(cf,cf,ci);X(bn,cf,bn);X(ci,bn,bj);X(cj,cb,ci);Y(bq,bq,cj);X(cj,bq,bn);X(bj,bj,cj);X(ck,ak,bj);K(cl,w,x);X(cm,cl,aq);L(cm,h,cm);X(cn,cl,cm);X(co,cn,av);X(cp,an,co);X(cq,cl,ba);W(cr,cq,e);X(cs,f,cr);K(cp,cp,cs);L(cs,t,an);X(ct,cs,cn);X(cu,bg,ct);K(cu,cu,n);X(cv,cp,cu);X(cw,cl,bl);X(cx,cu,cw);X(cy,cl,bo);W(cx,cx,cy);X(cx,cr,cx);X(cz,cx,cv);X(cz,cz,bv);X(cz,cz,ct);X(da,cn,ca);X(db,cl,ce);X(cr,cr,cv);X(dc,db,cr);X(cx,an,cx);X(dd,cx,ch);R(dc,dc,dd);X(cx,dc,cx);X(dd,cx,cv);X(de,da,dd);I(cz,cz,de);X(de,cz,cx);X(cv,cv,de);X(df,ak,cv);G(dg,am,s);L(dh,t,dg);X(di,dg,aw);W(bb,bb,e);X(dj,f,bb);R(di,di,dj);\
X(dj,dh,di);X(dk,dg,bf);X(dl,dh,dk);X(dm,as,dl);K(dm,dm,n);X(dj,dj,dm);X(dn,ao,dm);X(dp,bl,dn);D(dp,dp,bp);X(dp,bb,dp);X(dj,dj,dp);X(dj,dj,bw);X(bb,bb,di);X(bb,dn,bb);X(dq,ce,bb);X(dp,dg,dp);X(dr,dp,ch);R(dq,dq,dr);X(dp,dq,dp);X(dr,di,dp);X(ds,dm,dr);X(dt,cb,ds);Y(dj,dj,dt);X(dt,dj,ds);X(du,ak,dt);X(dv,dg,co);G(cq,cq,e);X(dw,f,cq);R(dv,dv,dw);R(dw,t,dg);X(dx,dw,cn);X(dy,dx,dk);R(dy,dy,n);X(dz,dv,dy);X(cw,dy,cw);G(cw,cw,cy);X(cw,cq,cw);X(ea,cw,bv);X(ea,ea,dz);X(ea,ea,dx);X(cq,cq,dz);X(db,db,cq);X(cw,dg,cw);X(eb,cw,ch);K(db,db,eb);X(cw,db,cw);X(eb,cw,dz);X(ec,da,eb);I(ea,ea,ec);X(ec,ea,cw);X(dz,dz,ec);X(ak,ak,dz);X(ed,aa,ai);X(ee,x,aq);K(ee,h,ee);X(ef,x,ee);X(eg,av,ef);X(eh,an,eg);X(ei,x,ba);W(ej,ei,e);X(ek,f,ej);R(eh,eh,ek);X(bh,ef,bh);K(bh,bh,n);\
X(ek,eh,bh);X(el,x,bl);X(em,bh,el);X(en,x,bo);W(em,em,en);X(em,ej,em);X(eo,bd,em);X(eo,eo,ek);X(ac,ee,ac);X(ac,bx,ac);X(eo,eo,ac);X(ep,ee,bs);X(eq,bz,ep);X(er,y,ab);X(ej,ej,ek);X(ej,cc,ej);X(es,er,ej);X(em,an,em);X(cg,w,cg);X(et,x,cg);X(eu,em,et);L(es,es,eu);X(em,es,em);X(eu,em,ek);X(ev,eq,eu);I(eo,eo,ev);X(ev,eo,em);X(ek,ek,ev);X(ew,ed,ek);L(ex,h,aq);X(ey,cs,ex);X(bg,ey,bg);R(bg,bg,n);G(ey,ba,e);X(ez,bg,bl);H(ez,ez,bo);X(ez,ey,ez);X(fa,cs,ez);X(fb,ex,bu);X(fa,fa,fb);X(fc,ex,av);X(fd,an,fc);X(fe,f,ey);R(fd,fd,fe);X(fe,fd,bg);X(fa,fa,fe);X(ca,ex,ca);X(ey,ey,fe);X(fe,ce,ey);X(an,an,ez);X(ez,an,et);A(ez,fe,ez);X(an,ez,an);X(fe,fd,an);X(ff,bg,fe);X(fg,ca,ff);Y(fa,fa,fg);X(fe,fa,fe);X(fg,bg,fe);X(fh,ed,fg);X(fi,dg,eg);G(ei,ei,e);X(fj,f,ei);K(fi,fi,fj);\
X(dl,ef,dl);R(dl,dl,n);X(fj,fi,dl);X(el,dl,el);G(el,el,en);X(el,ei,el);X(fk,dh,el);X(fk,fk,fj);X(fk,fk,ac);X(ei,ei,cc);X(ei,fj,ei);X(fl,er,ei);X(el,dg,el);X(fm,el,et);A(fl,fl,fm);X(el,fl,el);X(fm,el,fj);X(fn,eq,fm);I(fk,fk,fn);X(fn,fk,el);X(fj,fj,fn);X(fo,ed,fj);X(fp,dw,ex);X(dk,fp,dk);K(dk,dk,n);W(ba,ba,e);X(fp,dk,bl);D(fp,fp,bo);X(fp,ba,fp);X(fq,dw,fp);X(fq,fq,fb);X(fr,dg,fc);X(fs,f,ba);K(fr,fr,fs);X(fs,fr,dk);X(fq,fq,fs);X(ba,ba,fs);X(fs,ce,ba);X(dg,dg,fp);X(fp,dg,et);L(fp,fs,fp);X(dg,fp,dg);X(fs,fr,dg);X(ft,dk,fs);X(fu,ca,ft);Y(fq,fq,fu);X(fs,fq,fs);X(fu,dk,fs);X(ed,ed,fu);K(fv,v,w);X(fw,fv,ai);X(fx,aa,fw);X(am,v,am);G(fy,am,s);R(fz,t,fy);R(ga,x,fv);X(gb,w,y);X(gc,ga,gb);X(gd,aa,gc);X(ge,e,gd);W(gf,ge,e);X(gg,ga,aq);L(gg,h,gg);X(gh,ga,gg);\
X(gi,fy,bf);X(gj,fz,gi);X(gk,gh,gj);R(gk,gk,n);X(gl,ga,bl);X(gm,gk,gl);X(gn,l,gc);G(gm,gm,gn);X(gm,gf,gm);X(go,fz,gm);X(bu,fv,bu);X(gp,gh,bu);X(go,go,gp);X(gq,gh,av);X(gr,fy,gq);X(gs,f,gf);K(gt,gr,gs);X(gu,gt,gk);X(go,go,gu);X(gv,g,at);X(bz,bz,gv);X(gw,gh,bz);X(gx,ga,ce);X(gy,gf,gx);X(gz,gu,gy);X(ha,v,x);X(hb,fv,ha);X(cg,hb,cg);X(gm,fy,gm);X(hc,cg,gm);K(gz,gz,hc);X(gm,gz,gm);X(hc,gt,gm);X(hd,gk,hc);X(he,gw,hd);F(go,go,he);X(he,go,hd);X(hf,fx,he);W(am,am,s);X(hg,am,gq);R(gs,hg,gs);R(hh,t,am);X(bf,am,bf);X(hi,gh,bf);X(hj,hh,hi);K(hj,hj,n);X(hk,gs,hj);X(hl,hj,gl);W(hl,hl,gn);X(hl,gf,hl);X(hm,hh,hl);X(hm,hm,hk);X(hm,hm,gp);X(gy,hk,gy);X(hl,am,hl);X(hn,cg,hl);L(gy,gy,hn);X(hl,gy,hl);X(hn,hl,hk);X(ho,gw,hn);F(hm,hm,ho);X(ho,hm,hl);X(hp,hk,ho);X(hq,fx,hp);\
G(ge,ge,e);X(hr,f,ge);K(gr,gr,hr);L(hs,t,fy);X(gi,hs,gi);X(ht,gh,gi);R(ht,ht,n);X(hu,gr,ht);X(hv,ht,gl);G(hv,hv,gn);X(hv,ge,hv);X(hw,hs,hv);X(hw,hw,hu);X(hw,hw,gp);X(hx,ge,hu);X(hy,gx,hx);X(hv,fy,hv);X(hz,cg,hv);A(hy,hy,hz);X(hv,hy,hv);X(hz,hv,hu);X(ia,gw,hz);F(hw,hw,ia);X(ia,hw,hv);X(hu,hu,ia);X(ib,fx,hu);L(ic,x,fv);X(id,ic,aq);K(id,h,id);X(ie,ic,id);X(av,ie,av);X(ig,fy,av);X(ih,ic,gb);X(ii,aa,ih);X(ij,e,ii);W(ik,ij,e);X(il,f,ik);K(im,ig,il);X(gj,ie,gj);K(gj,gj,n);X(in,im,gj);X(io,ic,bl);X(ip,gj,io);X(iq,l,ih);D(ip,ip,iq);X(ip,ik,ip);X(ir,fz,ip);X(ir,ir,in);X(bu,ie,bu);X(ir,ir,bu);X(bz,ie,bz);X(is,ic,ik);X(it,ce,is);X(iu,in,it);X(ip,fy,ip);X(iv,cg,ip);L(iu,iu,iv);X(ip,iu,ip);X(iv,ip,in);X(iw,bz,iv);C(ir,ir,iw);X(iw,ir,ip);X(ix,in,iw);X(iy,fx,ix);\
X(gi,ie,gi);K(gi,gi,n);G(ij,ij,e);X(iz,f,ij);K(ig,ig,iz);X(ja,ic,gi);X(jb,bl,ja);D(jb,jb,iq);X(jb,ij,jb);X(jc,ig,jb);X(jc,jc,bu);X(jd,hs,gi);X(jc,jc,jd);X(je,ij,ja);X(je,ig,je);X(jf,ce,je);X(fy,fy,jb);X(jb,cg,fy);R(jb,jf,jb);X(fy,jb,fy);X(jf,ig,fy);X(jg,gi,jf);X(jh,bz,jg);C(jc,jc,jh);X(jf,jc,jf);X(jh,gi,jf);X(ji,fx,jh);R(hg,hg,hr);L(hr,t,am);X(hi,hr,hi);K(hi,hi,n);X(jj,hg,hi);X(gl,hi,gl);W(gl,gl,gn);X(gl,ge,gl);X(jk,hr,gl);X(jk,jk,jj);X(jk,jk,gp);X(ge,ge,jj);X(gx,gx,ge);X(gl,am,gl);X(jl,cg,gl);R(gx,gx,jl);X(gl,gx,gl);X(jl,gl,jj);X(jm,gw,jl);F(jk,jk,jm);X(jm,jk,gl);X(jj,jj,jm);X(jn,fx,jj);X(jo,am,av);R(il,jo,il);X(bf,ie,bf);X(jp,hh,bf);R(jp,jp,n);X(jq,il,jp);X(jr,jp,io);H(jr,jr,iq);X(ik,ik,jr);X(jr,hh,ik);X(jr,jr,bu);X(jr,jr,jq);X(it,jq,it);X(ik,am,ik);\
X(js,cg,ik);K(it,it,js);X(ik,it,ik);X(js,ik,jq);X(jt,bz,js);C(jr,jr,jt);X(jt,jr,ik);X(ju,jq,jt);X(jv,fx,ju);R(iz,jo,iz);X(bf,hr,bf);R(bf,bf,n);X(jo,iz,bf);X(io,bf,io);H(io,io,iq);X(io,ij,io);X(jw,hr,io);X(jw,jw,bu);X(jw,jw,jo);X(ij,ic,ij);X(ij,jo,ij);X(ce,ce,ij);X(am,am,io);X(io,cg,am);A(ce,ce,io);X(am,ce,am);X(io,am,jo);X(jx,bz,io);C(jw,jw,jx);X(jx,jw,am);X(jo,jo,jx);X(fx,fx,jo);X(jy,d,az);X(jz,x,jy);X(eo,eo,af);D(eo,jz,eo);X(ka,d,e);X(kb,ka,az);X(kc,x,kb);X(eo,eo,kc);X(fk,fk,af);H(fk,jz,fk);X(fk,fk,kc);X(jz,ao,jy);X(bq,bq,af);D(bq,jz,bq);X(kc,ao,kb);X(bq,bq,kc);X(kd,dj,af);H(jz,jz,kd);X(jz,jz,kc);X(kc,cl,jy);X(ea,ea,af);D(ea,kc,ea);X(kd,cl,kb);X(ea,ea,kd);X(cz,cz,af);H(cz,kc,cz);X(cz,cz,kd);X(kc,fq,af);D(kc,jy,kc);X(kc,kc,kb);X(kd,fa,af);H(jy,jy,kd);\
X(jy,jy,kb);X(kb,d,gd);X(kd,go,af);D(kd,kb,kd);X(ke,aa,ka);X(kf,gc,ke);X(kd,kd,kf);X(jk,jk,af);H(jk,kb,jk);X(jk,jk,kf);X(hm,hm,af);H(hm,kb,hm);X(hm,hm,kf);X(hw,hw,af);D(hw,kb,hw);X(hw,hw,kf);X(kb,d,ii);X(jr,jr,af);D(jr,kb,jr);X(ke,ih,ke);X(jr,jr,ke);X(kf,jc,af);H(kf,kb,kf);X(kf,kf,ke);X(ir,ir,af);H(ir,kb,ir);X(ir,ir,ke);X(jw,jw,af);D(jw,kb,jw);X(jw,jw,ke);X(kb,w,bx);X(kb,ag,kb);X(ke,eh,ev);X(kg,kb,ke);X(ee,i,ee);R(kg,kg,ee);X(bs,j,bs);X(kg,kg,bs);X(ej,kg,ej);X(kg,fi,fn);X(kh,kb,kg);R(kh,kh,ee);X(kh,kh,bs);X(ei,kh,ei);X(br,ah,br);X(kh,ao,br);X(ki,ax,cj);X(kj,kh,ki);X(ar,i,ar);K(kj,kj,ar);X(kk,j,bx);X(kl,cc,kk);X(kj,kj,kl);X(bc,kj,bc);X(dr,dj,dr);X(kj,kh,dr);K(kj,kj,ar);X(kj,kj,kl);X(bb,kj,bb);X(kj,cl,br);X(km,dv,ec);X(kn,kj,km);X(cm,i,cm);R(kn,kn,cm);\
X(ko,cl,kl);X(kn,kn,ko);X(cq,kn,cq);X(kn,cp,de);X(kp,kj,kn);R(kp,kp,cm);X(ko,kp,ko);X(cr,ko,cr);X(ko,fv,ah);X(at,at,ko);X(at,w,at);X(kp,ga,at);X(hc,go,hc);X(kq,kp,hc);X(gg,i,gg);K(kq,kq,gg);X(gu,kq,gu);X(kq,ga,kl);X(gf,gf,kq);X(gu,gu,gf);X(kr,gs,ho);X(ks,kp,kr);R(ks,ks,gg);X(hk,ks,hk);X(gf,hk,gf);X(hk,hg,jm);X(ks,kp,hk);K(ks,ks,gg);X(ks,ks,kq);X(ge,ks,ge);X(ks,gr,ia);X(kt,kp,ks);R(kt,kt,gg);X(kq,kt,kq);X(hx,kq,hx);X(at,ic,at);X(kq,il,jt);X(kt,at,kq);X(id,i,id);R(kt,kt,id);X(jq,kt,jq);X(is,kl,is);X(jq,jq,is);X(kt,im,iw);X(ku,at,kt);K(ku,ku,id);X(in,ku,in);X(in,in,is);X(is,at,jf);R(is,is,id);X(is,is,kl);X(is,is,je);X(je,iz,jx);X(ku,at,je);K(ku,ku,id);X(ku,ku,kl);X(ij,ku,ij);X(br,w,br);X(ku,fs,br);X(kv,i,ex);K(ku,ku,kv);X(ku,ku,kl);X(ba,ku,ba);X(ku,fe,br);\
K(ku,ku,kv);X(kl,ku,kl);X(ey,kl,ey);X(kl,cc,ha);X(kl,by,kl);X(ku,kl,ci);X(kw,kl,dd);X(kx,ds,kl);X(kl,kl,eb);X(ky,ae,ha);X(kz,cc,ky);X(la,kz,eu);X(lb,kz,ff);X(lc,kz,fm);X(kz,kz,ft);X(hb,ae,hb);X(ld,cc,hb);X(le,ld,hd);X(lf,ld,hn);X(lg,ld,hz);X(lh,ld,iv);X(li,ld,jg);X(lj,ld,jl);X(lk,ld,js);X(ld,ld,io);X(ll,o,af);X(ad,ad,ll);X(ll,g,gb);X(lm,ad,ll);X(al,aa,al);W(ln,al,s);X(lo,ln,eg);X(lp,b,ay);X(lq,e,lp);X(lr,x,lq);G(ls,lr,e);X(lt,f,ls);K(lo,lo,lt);R(lt,t,ln);X(be,b,be);X(lu,ln,be);X(lv,lt,lu);X(lw,ef,lv);K(lw,lw,n);X(lx,lo,lw);X(ap,ap,cc);X(ly,x,lw);X(lz,ap,ly);W(lz,lz,en);X(lz,ls,lz);X(ma,lt,lz);X(ma,ma,lx);X(ma,ma,ac);X(ls,ls,lx);X(ls,bk,ls);X(mb,er,ls);X(lz,ln,lz);X(mc,lz,et);R(mb,mb,mc);X(lz,mb,lz);X(mc,lz,lx);X(md,eq,mc);Y(ma,ma,md);X(me,ma,lz);\
X(lx,lx,me);X(mf,lm,lx);X(mg,j,k);X(mb,mb,mg);A(mb,mf,mb);X(mf,k,l);X(mh,ap,mf);X(mb,mb,mh);X(ly,mb,ly);G(mb,al,s);X(eg,mb,eg);W(lr,lr,e);X(mi,f,lr);R(eg,eg,mi);L(mi,t,mb);X(mj,mb,be);X(mk,mi,mj);X(ml,ef,mk);R(ml,ml,n);X(mm,eg,ml);X(mn,x,ml);X(mo,ap,mn);G(en,mo,en);X(en,lr,en);X(mo,mi,en);X(mo,mo,mm);X(ac,mo,ac);X(mo,bk,mm);X(lr,lr,mo);X(er,er,lr);X(en,mb,en);X(mo,en,et);K(er,er,mo);X(en,er,en);X(mo,en,mm);X(eq,eq,mo);Y(ac,ac,eq);X(mp,ac,en);X(mm,mm,mp);X(mq,lm,mm);X(er,er,mg);A(er,mq,er);X(er,er,mh);X(er,er,mn);X(ad,ab,ad);X(mn,y,ao);X(mq,ad,mn);X(lv,as,lv);R(lv,lv,n);X(mr,ln,aw);X(ms,ao,lq);W(mt,ms,e);X(mu,f,mt);R(mr,mr,mu);X(mu,ao,lv);X(mv,ap,mu);H(mv,mv,bp);X(mv,mt,mv);X(mw,mr,mv);X(mw,mw,bw);X(mx,lt,lv);X(mw,mw,mx);X(cd,bk,cd);X(my,mr,mu);\
X(mt,mt,my);X(my,cd,mt);X(mv,ln,mv);X(mz,mv,ch);A(my,my,mz);X(mv,my,mv);X(mz,mr,mv);X(na,lv,mz);X(nb,cb,na);I(mw,mw,nb);X(mz,mw,mz);X(nc,lv,mz);X(nd,mq,nc);X(my,my,mg);L(my,nd,my);X(my,my,mh);X(mu,my,mu);X(mk,as,mk);K(mk,mk,n);X(aw,mb,aw);G(ms,ms,e);X(my,f,ms);K(aw,aw,my);X(my,mi,aw);X(my,my,mk);X(nd,ao,mk);X(ne,ap,nd);D(bp,ne,bp);X(bp,ms,bp);X(my,my,bp);X(bw,my,bw);X(my,aw,nd);X(ms,ms,my);X(my,cd,ms);X(bp,mb,bp);X(ne,bp,ch);L(my,my,ne);X(bp,my,bp);X(ne,aw,bp);X(nf,mk,ne);X(cb,cb,nf);I(bw,bw,cb);X(ne,bw,ne);X(ng,mk,ne);X(nh,mq,ng);X(my,my,mg);L(my,nh,my);X(my,my,mh);X(my,my,nd);X(nd,y,cl);X(nh,ad,nd);X(ni,mb,co);X(nj,cl,lq);W(nk,nj,e);X(nl,f,nk);K(ni,ni,nl);R(nl,t,mb);X(nm,nl,cn);X(nn,nm,mj);R(nn,nn,n);X(no,ni,nn);X(np,cl,nn);X(nq,ap,np);G(nq,nq,cy);\
X(nq,nk,nq);X(nr,nq,no);X(nr,nr,bv);X(nr,nr,nm);X(nk,cl,nk);X(nk,no,nk);X(ns,cd,nk);X(nq,mb,nq);X(nt,nq,ch);A(ns,ns,nt);X(nq,ns,nq);X(nt,nq,no);X(nu,da,nt);Y(nr,nr,nu);X(nv,nr,nq);X(no,no,nv);X(nw,nh,no);X(ns,ns,mg);A(ns,nw,ns);X(ns,ns,mh);X(np,ns,np);X(co,ln,co);G(nj,nj,e);X(ns,f,nj);R(co,co,ns);L(ns,t,ln);X(nw,ns,cn);X(nx,nw,lu);K(nx,nx,n);X(ny,cl,nx);X(nz,ap,ny);W(cy,nz,cy);X(cy,nj,cy);X(nz,co,cy);X(bv,nz,bv);X(nz,nx,nw);X(bv,bv,nz);X(nj,nj,co);X(nj,ny,nj);X(oa,cd,nj);X(cy,ln,cy);X(ch,cy,ch);L(ch,oa,ch);X(cy,ch,cy);X(oa,co,cy);X(ob,nx,oa);X(da,da,ob);Y(bv,bv,da);X(oc,bv,ob);X(od,nh,oc);X(ch,ch,mg);A(ch,od,ch);X(ch,ch,mh);X(ch,ch,ny);X(ny,gh,be);X(al,v,al);G(od,al,s);R(oe,t,od);X(of,od,oe);X(og,ny,of);R(og,og,n);X(fv,fv,ay);X(fv,ad,fv);X(oh,ga,fv);\
X(oi,od,gq);X(oj,b,gc);X(ok,e,oj);G(ol,ok,e);X(om,f,ol);R(on,oi,om);X(oo,on,og);X(op,ga,ap);X(oq,og,op);G(oq,oq,gn);X(oq,ol,oq);X(or,oe,oq);X(or,or,gp);X(or,or,oo);X(os,ga,ol);X(ot,oo,os);X(ou,cd,ot);X(oq,od,oq);X(ov,cg,oq);A(ou,ou,ov);X(oq,ou,oq);X(ov,oq,oo);X(ow,gw,ov);C(or,or,ow);X(ow,or,oq);X(oo,oo,ow);X(ox,oh,oo);X(ou,ou,mg);L(ou,ox,ou);X(ou,og,ou);X(ox,ga,mh);X(ou,ou,ox);W(al,al,s);L(oy,t,al);X(oz,al,ny);X(pa,oy,oz);K(pa,pa,n);W(ok,ok,e);X(pb,pa,op);W(pb,pb,gn);X(pb,ok,pb);X(pc,oy,pb);X(pc,pc,gp);X(gq,al,gq);X(pd,f,ok);K(pe,gq,pd);X(pf,pe,pa);X(pc,pc,pf);X(pg,ga,ok);X(ph,cd,pg);X(pi,pf,ph);X(pb,al,pb);X(pj,cg,pb);L(pi,pi,pj);X(pb,pi,pb);X(pj,pe,pb);X(pk,pa,pj);X(pl,gw,pk);C(pc,pc,pl);X(pj,pc,pj);X(pl,pa,pj);X(pm,oh,pl);X(pi,pi,mg);L(pi,pm,pi);\
X(pi,pa,pi);X(pi,pi,ox);R(pm,t,al);X(oz,pm,oz);K(oz,oz,n);X(pn,oz,op);W(pn,pn,gn);X(ol,ol,pn);X(pn,pm,ol);X(pn,pn,gp);K(gq,gq,om);X(om,gq,oz);X(pn,pn,om);X(om,os,om);X(os,cd,om);X(ol,al,ol);X(po,cg,ol);R(os,os,po);X(ol,os,ol);X(po,gq,ol);X(pp,oz,po);X(pq,gw,pp);C(pn,pn,pq);X(po,pn,po);X(pq,oz,po);X(pr,oh,pq);X(os,os,mg);A(os,pr,os);X(os,oz,os);X(os,os,ox);L(pr,t,od);X(ps,od,pr);X(ny,ny,ps);R(ny,ny,n);R(oi,oi,pd);X(pd,oi,ny);X(op,ny,op);G(gn,op,gn);X(gn,ok,gn);X(ok,pr,gn);X(ok,ok,pd);X(gp,ok,gp);X(ok,pd,ph);X(gn,od,gn);X(op,cg,gn);K(ok,ok,op);X(gn,ok,gn);X(op,gn,pd);X(ph,gw,op);C(gp,gp,ph);X(ph,gp,gn);X(pt,pd,ph);X(pu,oh,pt);X(ok,ok,mg);A(ok,pu,ok);X(ok,ny,ok);X(ok,ok,ox);X(be,ie,be);X(ox,al,be);X(pu,pm,ox);R(pu,pu,n);X(fv,ic,fv);X(pv,al,av);X(pw,b,ih);\
X(px,e,pw);G(py,px,e);X(pz,f,py);K(qa,pv,pz);X(qb,qa,pu);X(qc,ic,ap);X(qd,pu,qc);H(qd,qd,iq);X(qd,py,qd);X(qe,pm,qd);X(qe,qe,qb);X(qe,qe,bu);X(qf,ic,cd);X(qg,py,qf);X(qh,qb,qg);X(qd,al,qd);X(qi,cg,qd);A(qh,qh,qi);X(qd,qh,qd);X(qi,qd,qb);X(qj,bz,qi);F(qe,qe,qj);X(qj,qe,qd);X(qk,qb,qj);X(ql,fv,qk);X(qh,qh,mg);A(qh,ql,qh);X(qh,pu,qh);X(ql,ic,mh);X(qh,qh,ql);X(ps,be,ps);K(ps,ps,n);W(px,px,e);X(qm,ps,qc);D(qm,qm,iq);X(qm,px,qm);X(qn,pr,qm);X(qn,qn,bu);X(av,od,av);X(qo,f,px);R(qp,av,qo);X(qq,qp,ps);X(qn,qn,qq);X(qf,px,qf);X(qr,qq,qf);X(qm,od,qm);X(qs,cg,qm);L(qr,qr,qs);X(qm,qr,qm);X(qs,qp,qm);X(qt,ps,qs);X(qu,bz,qt);F(qn,qn,qu);X(qu,qn,qt);X(qv,fv,qu);X(qr,qr,mg);A(qr,qv,qr);X(qr,ps,qr);X(qr,qr,ql);X(be,be,of);K(be,be,n);X(of,be,qc);D(of,of,iq);X(of,py,of);\
X(qv,oe,of);X(qv,qv,bu);R(av,av,pz);X(pz,av,be);X(qv,qv,pz);X(qg,pz,qg);X(od,od,of);X(of,cg,od);R(of,qg,of);X(od,of,od);X(qg,av,od);X(qw,be,qg);X(qx,bz,qw);F(qv,qv,qx);X(qx,qv,qw);X(qy,fv,qx);X(of,of,mg);L(of,qy,of);X(of,be,of);X(of,of,ql);X(ox,oy,ox);R(ox,ox,n);K(pv,pv,qo);X(qo,pv,ox);X(qc,ox,qc);H(iq,qc,iq);X(iq,px,iq);X(qc,oy,iq);X(bu,qc,bu);X(bu,bu,qo);X(qc,qo,qf);X(al,al,iq);X(cg,cg,al);K(cg,qc,cg);X(al,cg,al);X(iq,al,qo);X(qc,bz,iq);F(bu,bu,qc);X(qc,bu,al);X(qf,qo,qc);X(qy,fv,qf);X(cg,cg,mg);L(cg,qy,cg);X(cg,ox,cg);X(cg,cg,ql);X(ql,nl,ex);X(mj,ql,mj);K(mj,mj,n);X(ad,gb,ad);X(ql,mb,fc);G(qy,lq,e);X(qz,f,qy);R(ql,ql,qz);X(qz,ql,mj);X(ra,mj,ap);D(ra,ra,bo);X(ra,qy,ra);X(rb,nl,ra);X(rb,rb,qz);X(rb,rb,fb);X(qy,qy,qz);X(rc,cd,qy);X(mb,mb,ra);X(ra,mb,et);\
R(ra,rc,ra);X(mb,ra,mb);X(rc,mb,qz);X(rd,ca,rc);I(rb,rb,rd);X(re,rb,mb);X(qz,qz,re);X(rf,ad,qz);X(ra,ra,mg);L(ra,rf,ra);X(ra,mj,ra);X(ra,ra,mh);X(rf,ns,ex);X(lu,rf,lu);R(lu,lu,n);W(lq,lq,e);X(ap,lu,ap);H(ap,ap,bo);X(ap,lq,ap);X(bo,ns,ap);X(bo,bo,fb);X(fb,ln,fc);X(fc,f,lq);K(fb,fb,fc);X(fc,fb,lu);X(bo,bo,fc);X(fc,lq,fc);X(cd,cd,fc);X(ap,ln,ap);X(et,ap,et);K(cd,cd,et);X(ap,cd,ap);X(et,fb,ap);X(ln,lu,et);X(ca,ca,ln);I(bo,bo,ca);X(lq,bo,ln);X(rf,ad,lq);X(cd,cd,mg);L(cd,rf,cd);X(cd,lu,cd);X(cd,cd,mh);X(mh,b,ai);X(lx,mh,lx);X(rf,o,lw);G(lx,lx,rf);X(ay,p,ay);X(rf,cc,ay);X(rg,x,rf);X(lx,lx,rg);X(mm,mh,mm);X(rh,o,ml);W(mm,mm,rh);X(mm,mm,rg);X(rg,w,mh);X(nc,rg,nc);X(lv,o,lv);W(lv,nc,lv);X(nc,ao,rf);X(lv,lv,nc);X(ng,rg,ng);X(rh,o,mk);G(ng,ng,rh);X(nc,ng,nc);\
X(ng,rg,no);X(no,o,nn);G(ng,ng,no);X(no,cl,rf);X(ng,ng,no);X(oc,rg,oc);X(nx,o,nx);W(nx,oc,nx);X(no,nx,no);X(nx,mh,qz);X(oc,o,mj);W(nx,nx,oc);X(nx,nx,rf);X(lq,mh,lq);X(oc,o,lu);G(lq,lq,oc);X(lq,lq,rf);X(oc,b,fw);X(oo,oc,oo);X(qz,o,og);W(oo,oo,qz);X(cc,p,cc);X(qz,gc,cc);X(oo,oo,qz);X(pl,oc,pl);X(rf,o,pa);G(pl,pl,rf);X(pl,pl,qz);X(pq,oc,pq);X(rf,o,oz);W(pq,pq,rf);X(pq,pq,qz);X(pt,oc,pt);X(rf,o,ny);G(pt,pt,rf);X(pt,pt,qz);X(qk,oc,qk);X(qz,o,pu);G(qk,qk,qz);X(cc,ih,cc);X(qk,qk,cc);X(qu,oc,qu);X(qz,o,ps);W(qu,qu,qz);X(qu,qu,cc);X(qx,oc,qx);X(qz,o,be);G(qx,qx,qz);X(qx,qx,cc);X(qf,oc,qf);X(qz,o,ox);W(qf,qf,qz);X(cc,qf,cc);X(qf,x,az);X(qz,ao,az);X(rf,cl,az);X(rh,rg,ki);X(ri,rg,kn);X(rj,rg,dr);X(rg,rg,km);X(rk,mh,ke);X(rl,mh,fe);X(rm,mh,kg);X(mh,mh,fs);\
X(rn,oc,hc);X(ro,oc,kr);X(rp,oc,ks);X(rq,oc,kt);X(rr,oc,jf);X(rs,oc,hk);X(rt,oc,kq);X(oc,oc,je);E(rn,aa,rn);X(hd,rn,hd);X(by,bk,by);X(rn,c,by);X(gv,gv,rn);X(ru,gh,gv);X(hd,hd,ru);V(ro,aa,ro);X(ro,ro,ru);X(hn,ro,hn);V(ro,aa,rp);X(ro,ro,ru);X(hz,ro,hz);E(ro,aa,rs);X(ro,ro,ru);X(jl,ro,jl);E(ro,aa,rq);X(gv,ie,gv);X(ro,ro,gv);X(iv,ro,iv);V(ro,aa,rr);X(ro,ro,gv);X(jg,ro,jg);V(ro,aa,rt);X(ro,ro,gv);X(js,ro,js);E(oc,aa,oc);X(gv,oc,gv);X(gv,gv,io);V(io,aa,rk);X(eu,io,eu);X(ep,rn,ep);X(eu,eu,ep);V(io,aa,rm);X(fm,io,fm);X(ep,fm,ep);V(fm,aa,rh);X(ci,fm,ci);X(bx,bx,rn);X(fm,as,bx);X(ci,ci,fm);V(io,aa,rj);X(ds,io,ds);X(ds,ds,fm);E(fm,aa,ri);X(dd,fm,dd);X(cn,cn,bx);X(dd,dd,cn);E(fm,aa,rl);X(ff,fm,ff);X(bx,ex,bx);X(ff,ff,bx);E(fm,aa,rg);X(eb,fm,eb);X(cn,eb,cn);E(aa,aa,mh);\
X(aa,aa,ft);X(aa,aa,bx);X(bx,d,lp);X(eb,x,bx);X(fm,ma,af);H(fm,eb,fm);X(ft,ka,lp);X(io,x,ft);X(fm,fm,io);X(ac,ac,af);D(ac,eb,ac);X(ac,ac,io);X(eb,ao,bx);X(io,mw,af);H(io,eb,io);X(ma,ao,ft);X(io,io,ma);X(mh,bw,af);D(eb,eb,mh);X(eb,eb,ma);X(ma,cl,bx);X(mh,nr,af);H(mh,ma,mh);X(nr,cl,ft);X(mh,mh,nr);X(oc,bv,af);D(ma,ma,oc);X(ma,ma,nr);X(nr,rb,af);H(nr,bx,nr);X(nr,nr,ft);X(oc,bo,af);D(bx,bx,oc);X(bx,bx,ft);X(ft,d,oj);X(oc,or,af);H(oc,ft,oc);X(ka,b,ka);X(or,gc,ka);X(oc,oc,or);X(rb,pc,af);D(rb,ft,rb);X(rb,rb,or);X(rg,pn,af);D(rg,ft,rg);X(rg,rg,or);X(gp,gp,af);H(ft,ft,gp);X(ft,ft,or);X(gp,d,pw);X(or,qe,af);H(or,gp,or);X(ka,ih,ka);X(or,or,ka);X(qe,qn,af);D(qe,gp,qe);X(qe,qe,ka);X(rh,qv,af);D(rh,gp,rh);X(rh,rh,ka);X(af,bu,af);H(af,gp,af);X(af,af,ka);X(bu,lo,me);\
X(gp,kb,bu);R(gp,gp,ee);X(gp,gp,bs);X(gp,gp,ls);X(ka,eg,mp);X(kb,kb,ka);R(ee,kb,ee);X(bs,ee,bs);X(bs,bs,lr);X(ee,mz,kh);K(ee,ee,ar);X(kb,bk,kk);X(ee,ee,kb);X(ee,ee,mt);X(kh,ne,kh);K(ar,kh,ar);X(ar,ar,kb);X(ar,ar,ms);X(kh,ni,nv);X(kk,kj,kh);R(kk,kk,cm);X(kk,kk,kb);X(kk,kk,nk);X(lr,bv,oa);X(kj,kj,lr);R(cm,kj,cm);X(cm,cm,kb);X(cm,cm,nj);X(kj,on,ow);X(ls,kp,kj);K(ls,ls,gg);X(ls,ls,kb);X(ls,ls,ot);X(ms,kp,po);R(ms,ms,gg);X(ms,ms,kb);X(ms,ms,om);X(mt,kp,pj);K(mt,mt,gg);X(mt,mt,pf);X(nj,kb,pg);X(mt,mt,nj);X(nk,oi,ph);X(kp,kp,nk);R(gg,kp,gg);X(gg,gg,pd);X(gg,gg,nj);X(kp,qa,qj);X(nj,at,kp);R(nj,nj,id);X(nj,nj,qb);X(oa,ic,kb);X(om,py,oa);X(nj,nj,om);X(ot,qv,qg);X(pd,at,ot);K(pd,pd,id);X(pd,pd,pz);X(om,pd,om);X(pd,qn,qs);X(pf,at,pd);R(pf,pf,id);X(pf,pf,qq);X(oa,px,oa);\
X(pf,pf,oa);X(pg,pv,qc);X(at,at,pg);K(at,at,id);X(at,at,qo);X(at,at,oa);X(id,ql,re);X(oa,br,id);K(oa,oa,kv);X(oa,oa,kb);X(oa,oa,qy);X(et,bo,et);X(br,br,et);K(br,br,kv);X(br,br,kb);X(br,br,fc);X(by,ha,by);X(fc,by,na);X(ha,ob,by);X(kb,by,nf);X(by,by,nt);X(kv,bk,ky);X(ky,kv,mc);X(ln,ln,kv);X(mc,kv,mo);X(kv,kv,rc);X(hb,bk,hb);X(mo,hb,ov);X(na,hb,pp);X(nf,hb,op);X(nt,hb,qw);X(ob,hb,qt);X(px,hb,pk);X(py,hb,qi);X(hb,hb,iq);X(ek,lm,ek);X(es,es,mg);A(ek,ek,es);X(ek,bh,ek);X(bl,mf,bl);X(es,x,bl);X(ek,ek,es);X(fj,lm,fj);X(fl,fl,mg);A(fj,fj,fl);X(fj,dl,fj);X(es,fj,es);X(bj,mq,bj);X(cf,cf,mg);L(bj,bj,cf);X(bj,bj,bl);X(bj,bj,bm);X(bm,mq,dt);X(cf,dq,mg);L(bm,bm,cf);X(bm,bm,bl);X(bm,bm,dn);X(cf,nh,dz);X(db,db,mg);A(cf,cf,db);X(cf,dy,cf);X(db,cl,bl);X(cf,cf,db);X(cv,nh,cv);\
X(dc,dc,mg);A(cv,cv,dc);X(cv,cu,cv);X(cv,cv,db);X(db,oh,he);X(dc,gz,mg);L(db,db,dc);X(db,gk,db);X(dc,ga,bl);X(db,db,dc);X(dn,oh,jj);X(dq,gx,mg);L(dn,dn,dq);X(dn,hi,dn);X(dn,dn,dc);X(dq,oh,hp);X(dt,gy,mg);A(dq,dq,dt);X(dq,hj,dq);X(dq,dq,dc);X(dt,oh,hu);X(dz,hy,mg);A(dt,dt,dz);X(dt,ht,dt);X(dc,dt,dc);X(dt,fv,ju);X(dz,it,mg);A(dt,dt,dz);X(dt,jp,dt);X(dz,ic,bl);X(dt,dt,dz);X(fj,fv,jh);X(fl,jb,mg);A(fj,fj,fl);X(fj,fj,bl);X(fj,fj,ja);X(fl,fv,ix);X(gx,iu,mg);L(fl,fl,gx);X(fl,gj,fl);X(fl,fl,dz);X(fv,fv,jo);X(ce,ce,mg);L(ce,fv,ce);X(ce,bf,ce);X(ce,ce,dz);X(dz,ad,fu);X(fp,fp,mg);L(dz,dz,fp);X(dz,dk,dz);X(dz,dz,bl);X(ad,ad,fg);X(ez,ez,mg);L(ad,ad,ez);X(ad,bg,ad);X(ad,ad,bl);X(bl,o,bh);W(bl,ew,bl);X(ew,bk,ay);X(ez,x,ew);X(bl,bl,ez);X(fg,o,dl);G(fg,fo,fg);X(ez,fg,ez);\
X(fg,o,bi);G(ck,ck,fg);X(fg,ao,ew);X(ck,ck,fg);X(fo,o,dm);W(du,du,fo);X(du,du,fg);X(fg,o,dy);W(ak,ak,fg);X(fg,cl,ew);X(ak,ak,fg);X(fo,o,cu);G(df,df,fo);X(df,df,fg);X(fg,o,dk);G(ed,ed,fg);X(ed,ed,ew);X(fg,o,bg);W(fg,fh,fg);X(ew,fg,ew);X(fg,o,gk);G(fg,hf,fg);X(bk,p,bk);X(fh,gc,bk);X(fg,fg,fh);X(fo,o,hi);W(fo,jn,fo);X(fo,fo,fh);X(fp,o,hj);G(fp,hq,fp);X(fp,fp,fh);X(fu,o,ht);W(fu,ib,fu);X(fh,fu,fh);X(fu,o,jp);W(fu,jv,fu);X(bk,ih,bk);X(fu,fu,bk);X(fv,o,gi);G(fv,ji,fv);X(fv,fv,bk);X(gc,o,gj);W(gc,iy,gc);X(gc,gc,bk);X(gi,o,bf);G(fx,fx,gi);X(bk,fx,bk);X(fx,x,lp);X(gi,ao,lp);X(gx,cl,lp);X(gy,lt,lw);X(ag,p,ag);X(gz,ag,ll);X(he,gz,bu);K(he,qf,he);X(gy,gy,he);X(gy,gy,me);X(bt,q,bt);X(bt,au,bt);X(ag,ag,bt);X(bt,ag,ef);X(gy,gy,bt);X(he,mi,ml);X(hf,gz,ka);\
R(hf,qf,hf);X(he,he,hf);X(he,he,mp);X(he,he,bt);X(bh,bd,bh);X(hf,gz,ke);L(hf,fx,hf);X(bh,bh,hf);X(bh,bh,ev);X(bh,bh,bt);X(dl,dh,dl);X(ev,gz,kg);A(ev,fx,ev);X(dl,dl,ev);X(dl,dl,fn);X(bt,dl,bt);X(ah,p,ah);X(dl,ah,mn);X(ev,mz,dl);R(ev,qz,ev);X(ev,mw,ev);X(ev,ev,mv);X(fn,ag,as);X(ev,ev,fn);X(ev,ev,mx);X(bw,mk,bw);X(fx,ne,dl);K(fx,qz,fx);X(bw,bw,fx);X(bw,bw,fn);X(bp,mi,bp);X(bw,bw,bp);X(bi,bd,bi);X(fx,dl,ki);A(fx,gi,fx);X(bi,bi,fx);X(bi,bi,cj);X(bi,bi,fn);X(cj,dm,dj);X(dj,dl,dr);L(dj,gi,dj);X(cj,cj,dj);X(cj,cj,fn);X(dj,dh,dp);X(cj,cj,dj);X(dl,ah,nd);X(dm,dl,lr);A(dm,rf,dm);X(bv,bv,dm);X(bv,bv,ag);X(bv,bv,cy);X(bv,bv,nz);X(bo,lu,bo);X(ah,gb,ah);X(dm,ah,et);L(dm,az,dm);X(bo,bo,dm);X(dm,ex,ag);X(bo,bo,dm);X(ap,ns,ap);X(bo,bo,ap);X(dp,dl,kh);L(dp,rf,dp);X(dp,nn,dp);\
X(dp,dp,ag);X(dp,dp,nv);X(dp,dp,nm);X(dr,nl,mj);X(fn,ah,id);A(az,az,fn);X(az,dr,az);X(az,az,re);X(az,az,dm);X(dr,dl,kn);R(dr,gx,dr);X(cu,cu,dr);X(cu,cu,ag);X(cu,cu,de);X(cu,cu,ct);X(bg,bg,fa);X(de,fe,ah);K(de,lp,de);X(bg,bg,de);X(bg,bg,dm);X(an,cs,an);X(bg,bg,an);X(de,dl,km);K(de,gx,de);X(de,dy,de);X(de,de,ag);X(de,de,ec);X(de,de,dx);X(dk,dk,fq);X(ah,fs,ah);R(ah,lp,ah);X(ah,dk,ah);X(ah,ah,dm);X(dg,dw,dg);X(ah,ah,dg);X(dk,oe,og);X(ay,ko,ay);X(dl,ga,ay);X(dm,dl,kj);L(dm,gd,dm);X(dk,dk,dm);X(dm,gh,ag);X(dk,dk,dm);X(dk,dk,ow);X(dr,oz,pn);X(dy,dl,po);L(dy,gd,dy);X(dr,dr,dy);X(dr,dr,dm);X(dy,pm,ol);X(dr,dr,dy);X(ec,pr,ny);X(fa,dl,nk);A(fa,gd,fa);X(ec,ec,fa);X(ec,ec,dm);X(ec,ec,ph);X(fa,pa,pc);X(fe,dl,pj);A(fe,gd,fe);X(fa,fa,fe);X(fa,fa,dm);X(fe,oy,pb);X(fa,fa,fe);\
X(fn,gk,go);X(fq,dl,hc);K(fq,oj,fq);X(fn,fn,fq);X(fn,fn,dm);X(fq,fz,gm);X(fn,fn,fq);X(fs,hh,hj);X(fx,dl,kr);K(fx,oj,fx);X(fs,fs,fx);X(fs,fs,dm);X(fs,fs,ho);X(fx,hs,ht);X(gb,dl,ks);R(gb,oj,gb);X(fx,fx,gb);X(fx,fx,dm);X(fx,fx,ia);X(gb,hr,hi);X(dl,dl,hk);R(dl,oj,dl);X(dl,gb,dl);X(dl,dl,dm);X(dl,dl,jm);X(be,be,qv);X(ay,ic,ay);X(dm,ay,ot);R(dm,ii,dm);X(be,be,dm);X(ag,ie,ag);X(be,be,ag);X(dm,oe,od);X(be,be,dm);X(gb,ps,qn);X(gd,ay,pd);K(gd,ii,gd);X(gb,gb,gd);X(gb,gb,ag);X(gd,pr,qm);X(gb,gb,gd);X(gi,oy,ox);X(gk,ay,pg);K(gk,ii,gk);X(gi,gi,gk);X(gi,gi,ag);X(gi,gi,qc);X(gk,pm,pu);X(gm,ay,kp);R(gm,ii,gm);X(gk,gk,gm);X(gk,gk,ag);X(gk,gk,qj);X(gj,fz,gj);X(gm,ay,kt);A(gm,pw,gm);X(gj,gj,gm);X(gj,gj,ag);X(gj,gj,iw);X(gm,ay,jf);L(gm,pw,gm);X(gm,jc,gm);X(gm,gm,fy);X(gm,gm,ag);\
X(gm,gm,jd);X(bf,hr,bf);X(go,ay,je);L(go,pw,go);X(bf,bf,go);X(bf,bf,ag);X(bf,bf,jx);X(go,hh,jp);X(ay,ay,kq);A(ay,pw,ay);X(ay,go,ay);X(ag,ay,ag);X(ag,ag,jt);X(ay,aj,mz);X(go,aj,lr);X(gx,aj,ne);X(aj,aj,kh);X(bu,ai,bu);X(et,ai,et);X(gz,ai,ka);X(ai,ai,id);X(hc,fw,kj);X(hf,fw,po);X(hi,fw,nk);X(hj,fw,ot);X(hk,fw,pd);X(ho,fw,pj);X(hp,fw,kp);X(fw,fw,pg);V(hc,b,hc);X(gw,c,gw);X(hc,hc,gw);X(hc,hc,ov);E(hf,b,hf);X(hf,hf,gw);X(hf,hf,pp);E(hi,b,hi);X(hi,hi,gw);X(hi,hi,op);V(ho,b,ho);X(gw,ho,gw);X(gw,gw,pk);V(hj,b,hj);X(hj,hj,qw);X(bz,c,bz);X(hj,hj,bz);E(hk,b,hk);X(hk,hk,qt);X(hk,hk,bz);E(ho,b,hp);X(ho,ho,bz);X(ho,ho,qi);V(fw,b,fw);X(bz,fw,bz);X(bz,bz,iq);E(bu,b,bu);X(bu,c,bu);X(bu,bu,md);E(fw,b,gz);X(fw,c,fw);X(eq,fw,eq);E(ay,b,ay);X(ay,c,ay);X(ay,ay,nb);\
E(fw,b,gx);X(fw,c,fw);X(cb,fw,cb);V(fw,b,go);X(fw,c,fw);X(da,fw,da);V(et,b,et);X(et,c,et);X(ca,et,ca);V(aj,b,aj);X(aj,c,aj);X(aj,aj,nu);V(ai,b,ai);X(ai,c,ai);X(ai,ai,rd);X(et,f,g);X(fw,mr,et);X(aw,aw,et);X(ax,ax,et);X(di,di,et);X(go,ni,et);X(co,co,et);X(dv,dv,et);X(cp,cp,et);X(gx,on,et);X(gz,pe,et);X(gt,gt,et);X(hg,hg,et);X(hp,qa,et);X(hq,qp,et);X(ht,il,et);X(hu,ig,et);X(gq,gq,et);X(hy,oi,et);X(gs,gs,et);X(gr,gr,et);X(av,av,et);X(ia,pv,et);X(ib,im,et);X(id,iz,et);X(ig,lo,et);X(eg,eg,et);X(eh,eh,et);X(fi,fi,et);X(ih,ql,et);X(fb,fb,et);X(fr,fr,et);X(et,fd,et);X(fd,lt,lz);X(ae,ae,au);X(au,ae,ef);X(ef,fd,au);X(en,mi,en);X(en,en,au);X(em,bd,em);X(em,em,au);X(el,dh,el);X(au,el,au);X(el,lt,mv);X(as,ae,as);X(el,el,as);X(bp,as,bp);X(bn,bd,bn);X(bn,bn,as);\
X(as,as,dj);X(cy,ae,cy);X(cy,cy,nw);X(dj,ex,ae);X(ap,dj,ap);X(ex,ae,nq);X(ex,ex,nm);X(fd,nl,mb);X(fd,fd,dj);X(cx,ae,cx);X(ct,cx,ct);X(an,dj,an);X(cw,ae,cw);X(cw,cw,dx);X(cx,dj,dg);X(dg,oe,oq);X(dj,gh,ae);X(dg,dg,dj);X(dx,dj,dy);X(dy,pr,gn);X(dy,dy,dj);X(fe,dj,fe);X(fq,dj,fq);X(gh,hh,hl);X(gh,gh,dj);X(gn,hs,hv);X(gn,gn,dj);X(gl,hr,gl);X(dj,gl,dj);X(ae,ie,ae);X(dm,ae,dm);X(gd,ae,gd);X(al,oy,al);X(al,al,ae);X(gl,pm,qd);X(gl,gl,ae);X(hl,fz,ip);X(hl,hl,ae);X(fy,hs,fy);X(fy,fy,ae);X(am,hr,am);X(am,am,ae);X(hv,hh,ik);X(ae,hv,ae);D(hv,ky,ig);X(ab,ab,aq);X(hv,hv,ab);H(eg,mc,eg);X(eg,eg,ab);H(eh,la,eh);X(eh,eh,ab);D(fi,lc,fi);X(ab,fi,ab);D(fc,fc,fw);X(aq,g,aq);X(ao,ao,aq);X(fc,fc,ao);H(aw,kb,aw);X(aw,aw,ao);H(ax,ku,ax);X(ax,ax,ao);D(di,kx,di);X(ao,di,ao);H(by,by,go);\
X(cl,cl,aq);X(by,by,cl);D(co,ha,co);X(co,co,cl);D(di,kl,dv);X(di,di,cl);H(cp,kw,cp);X(cl,cp,cl);H(cp,mo,gx);X(dv,ga,aq);X(cp,cp,dv);D(fi,px,gz);X(fi,fi,dv);D(fw,le,gt);X(fw,fw,dv);H(ga,lj,hg);X(ga,ga,dv);D(go,na,gq);X(go,go,dv);H(gq,nf,hy);X(gq,gq,dv);H(gs,lf,gs);X(gs,gs,dv);D(gr,lg,gr);X(dv,gr,dv);D(gr,py,hp);X(gt,ic,aq);X(gr,gr,gt);H(gx,ob,hq);X(gx,gx,gt);H(gz,lk,ht);X(gz,gz,gt);D(ha,li,hu);X(ha,ha,gt);H(av,nt,av);X(av,av,gt);D(hb,hb,ia);X(hb,hb,gt);D(hg,lh,ib);X(hg,hg,gt);H(hp,ld,id);X(gt,hp,gt);H(hp,kv,ih);X(hp,hp,aq);D(fb,ln,fb);X(fb,fb,aq);D(fr,kz,fr);X(fr,fr,aq);H(et,lb,et);X(aq,et,aq);X(et,u,lt);L(el,el,et);X(el,u,el);X(hq,u,mi);R(bp,bp,hq);X(bp,u,bp);X(bd,u,bd);L(bn,bn,bd);X(bn,u,bn);X(dh,u,dh);R(as,as,dh);X(as,u,as);X(ht,u,nl);A(ex,ex,ht);\
X(ex,u,ex);X(hu,u,ns);K(cy,cy,hu);X(cy,u,cy);X(dw,u,dw);A(cw,cw,dw);X(cw,u,cw);X(cs,u,cs);K(ct,ct,cs);X(ct,u,ct);X(hy,u,oe);A(dg,dg,hy);X(dg,u,dg);X(ia,u,oy);K(fe,fe,ia);X(fe,u,fe);X(fz,u,fz);A(fq,fq,fz);X(fq,u,fq);X(hr,u,hr);K(dj,dj,hr);X(dj,u,dj);X(ib,u,pm);L(gl,gl,ib);X(gl,u,gl);X(ic,u,pr);R(gd,gd,ic);X(gd,u,gd);X(hh,u,hh);L(ae,ae,hh);X(ae,u,ae);X(hs,u,hs);R(fy,fy,hs);X(fy,u,fy);A(dx,dx,ib);X(dx,u,dx);K(dy,dy,ic);X(dy,u,dy);A(gh,gh,hh);X(gh,u,gh);K(gn,gn,hs);X(gn,u,gn);L(dm,dm,hy);X(dm,u,dm);R(al,al,ia);X(al,u,al);L(fz,hl,fz);X(fz,u,fz);R(am,am,hr);X(am,u,am);L(ef,ef,et);X(ef,u,ef);R(en,en,hq);X(en,u,en);L(bd,em,bd);X(bd,u,bd);R(au,au,dh);X(au,u,au);A(dh,fd,ht);X(dh,u,dh);K(ap,ap,hu);X(ap,u,ap);A(cx,cx,dw);X(cx,u,cx);\
K(an,an,cs);X(an,u,an);S(ay,ev,ay);U(ay,ay,io);O(ay,ay,fc);O(ay,ay,ee);U(ay,ay,mu);O(ay,ay,lv);O(ay,ay,el);T(cs,dr,hf);S(cs,cs,rg);Q(cs,cs,go);O(cs,cs,ms);S(cs,cs,os);Q(cs,cs,pq);Q(cs,cs,dx);T(dk,dk,hc);S(dk,dk,oc);Q(cp,dk,cp);O(cp,cp,ls);U(cp,cp,ou);Q(cp,cp,oo);O(cp,cp,dg);U(bu,gy,bu);S(bu,bu,fm);O(bu,bu,hv);O(bu,bu,gp);S(bu,bu,ly);Q(bu,bu,lx);Q(bu,bu,ef);U(aj,dp,aj);U(aj,aj,mh);Q(aj,aj,by);O(aj,aj,kk);U(aj,aj,np);Q(aj,aj,ng);O(aj,aj,ex);J(be,be,hj);S(be,be,rh);O(av,be,av);O(av,av,om);S(av,av,of);O(av,av,qx);Q(av,av,dm);J(be,gk,ho);S(be,be,or);O(be,be,gr);O(be,be,nj);U(be,be,qh);O(be,be,qk);O(be,be,gl);S(ai,az,ai);S(ai,ai,nr);Q(ai,ai,hp);O(ai,ai,oa);S(ai,ai,ra);O(ai,ai,nx);Q(ai,ai,dh);J(az,bi,ci);S(az,az,bq);O(ax,az,ax);Q(ax,ax,bc);U(ax,ax,bj);O(ax,ax,ck);\
O(ax,ax,bn);U(az,fs,hn);U(az,az,hm);Q(az,az,gs);Q(az,az,gf);S(az,az,dq);Q(az,az,fp);Q(az,az,gh);U(bc,fn,hd);U(bc,bc,kd);Q(bc,bc,fw);Q(bc,bc,gu);U(bc,bc,db);Q(bc,bc,fg);O(bc,bc,fq);T(bh,bh,eu);U(bh,bh,eo);O(bh,bh,eh);Q(bh,bh,ej);S(bh,bh,ek);Q(bh,bh,bl);Q(bd,bh,bd);T(bh,de,cn);S(bh,bh,ea);Q(bh,bh,di);Q(bh,bh,cq);U(bh,bh,cf);Q(ak,bh,ak);O(ak,ak,cw);S(bh,gj,iv);U(bh,bh,ir);O(bh,bh,hg);Q(bh,bh,in);S(bh,bh,fl);O(bh,bh,gc);Q(bh,bh,fz);S(ag,ag,js);U(ag,ag,jr);O(ag,ag,gz);Q(ag,ag,jq);U(ag,ag,dt);O(ag,ag,fu);O(ae,ag,ae);J(aa,ah,aa);U(aa,aa,kc);Q(aa,aa,fr);Q(aa,aa,ba);S(aa,aa,dz);O(aa,aa,ed);Q(aa,aa,cx);S(ag,bw,cb);S(ag,ag,eb);O(ag,ag,aw);Q(ag,ag,ar);S(ag,ag,my);Q(ag,ag,nc);O(ag,ag,bp);T(ah,ec,hi);U(ah,ah,ft);Q(ah,ah,gq);Q(ah,ah,gg);U(ah,ah,ok);O(ah,ah,pt);Q(ah,ah,dy);\
T(ar,fa,gw);U(ar,ar,rb);Q(ar,ar,fi);Q(ar,ar,mt);S(ar,ar,pi);O(ar,ar,pl);O(ar,ar,fe);U(aw,he,eq);U(ac,aw,ac);O(ac,ac,eg);Q(ac,ac,bs);U(ac,ac,er);O(ac,ac,mm);Q(ac,ac,en);U(aw,bv,da);S(aw,aw,ma);Q(aw,aw,co);Q(aw,aw,cm);S(aw,aw,ch);O(aw,aw,no);O(aw,aw,cy);J(ba,gi,bz);U(af,ba,af);O(af,af,hb);Q(af,af,at);U(af,af,cg);Q(af,af,cc);Q(af,af,al);J(al,gb,hk);U(al,al,qe);O(al,al,gx);Q(al,al,pf);S(al,al,qr);Q(al,al,qu);O(al,al,gd);S(at,bo,ca);U(at,at,bx);Q(at,at,fb);Q(at,at,br);U(at,at,cd);Q(at,at,lq);Q(ap,at,ap);J(at,cj,ds);U(at,at,jz);O(ao,at,ao);O(ao,ao,bb);S(ao,ao,bm);Q(ao,ao,du);O(ao,ao,as);U(as,fx,hz);S(as,as,hw);Q(as,as,dv);O(as,as,hx);U(as,as,dc);O(as,as,fh);Q(as,as,gn);U(at,dl,jl);S(at,at,jk);Q(at,at,ga);O(at,at,ge);S(at,at,dn);O(at,at,fo);O(at,at,dj);T(ba,bt,ep);\
S(ba,ba,fk);O(ab,ba,ab);O(ab,ab,ei);U(ab,ab,es);O(ab,ab,ez);Q(ab,ab,au);T(au,cu,dd);U(au,au,cz);Q(au,au,cl);O(au,au,cr);S(au,au,cv);O(au,au,df);O(au,au,ct);S(ba,bf,gv);S(ba,ba,jw);O(ba,ba,gt);O(ba,ba,ij);U(ba,ba,ce);Q(ba,ba,bk);Q(am,ba,am);S(ba,gm,jg);S(ba,ba,kf);O(ba,ba,ha);O(ba,ba,is);S(ba,ba,fj);Q(ba,ba,fv);O(ba,ba,fy);J(bb,bg,ff);S(bb,bb,jy);Q(aq,bb,aq);O(aq,aq,ey);U(ad,aq,ad);Q(ad,ad,ew);Q(ad,ad,an);M(ag,ay,ag);M(ah,cs,ah);M(an,cp,ar);M(ac,bu,ac);M(aj,aj,aw);M(af,av,af);M(al,be,al);M(ai,ai,ap);M(ao,ax,ao);M(ap,az,as);M(aq,bc,at);M(ab,bd,ab);M(ak,ak,au);M(am,bh,am);M(ae,ae,ba);M(aa,aa,ad);O(ad,ag,ah);O(ar,an,ac);O(as,aj,af);O(at,al,ai);O(au,ao,ap);O(av,aq,ab);O(aw,ak,am);O(ax,ae,aa);O(ad,ad,ar);O(ar,as,at);O(as,au,av);O(at,aw,ax);O(ad,ad,ar);O(ar,as,at);\
O(ad,ad,ar);\
 (void)0
#define S15_CORE_B1 \
 u256_t aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,am,an,ao,ap,aq,ar,as,at,au,av,aw,ax,ay,az,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bm,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,by,bz,ca,cb,cc,cd,ce,cf,cg,ch,ci,cj,ck,cl,cm,cn,co,cp,cq,cr,cs,ct,cu,cv,cw,cx,cy,cz,da,db,dc,dd,de,df,dg,dh,di,dj,dk,dl,dm,dn,dp,dq,dr,ds,dt,du,dv,dw,dx,dy,dz,ea,eb,ec,ed,ee,ef,eg,eh,ei,ej,ek,el,em,en,eo,ep,eq,er,es,et,eu,ev,ew,ex,ey,ez,fa,fb,fc,fd,fe,ff,fg,fh,fi,fj,fk,fl,fm,fn,fo,fp,fq,fr,fs,ft,fu,fv,fw,fx,fy,fz,ga,gb,gc,gd,ge,gf,gg,gh,gi,gj,gk,gl,gm,gn,go,gp,gq,gr,gs,gt,gu,gv,gw,gx,gy,gz,ha,hb,hc,hd,he,hf,hg,hh,hi,hj,hk,hl,hm,hn,ho,hp,hq,hr,hs,ht,hu,hv,hw,hx,hy,hz,ia,ib,ic,id,ie,ig,ih,ii,ij,ik,il,im,in,io,ip,iq,ir,is,it,iu,iv,iw,ix,iy,iz,ja,jb,jc,jd,je,jf,jg,jh,ji,jj,jk,jl,jm,jn,jo,jp,jq,jr,js,jt,ju,jv,jw,jx,jy,jz,ka,kb,kc,kd,ke,kf,kg,kh,ki,kj,kk,kl,km,kn,ko,kp,kq,kr,ks,kt,ku,kv,kw,kx,ky,kz,la,lb,lc,ld,le,lf,lg,lh,li,lj,lk,ll,lm,ln,lo,lp,lq,lr,ls,lt,lu,lv,lw,lx,ly,lz,ma,mb,mc,md,me,mf,mg,mh,mi,mj,mk,ml,mm,mn,mo,mp,mq,mr,ms,mt,mu,mv,mw,mx,my,mz,na,nb,nc,nd,ne,nf,ng,nh,ni,nj,nk,nl,nm,nn,no,np,nq,nr,ns,nt,nu,nv,nw,nx,ny,nz,oa,ob,oc,od,oe,of,og,oh,oi,oj,ok,ol,om,on,oo,op,oq,or,os,ot,ou,ov,ow,ox,oy,oz,pa,pb,pc,pd,pe,pf,pg,ph,pi,pj,pk,pl,pm,pn,po,pp,pq,pr,ps,pt,pu,pv,pw,px,py,pz,qa,qb,qc,qd,qe,qf,qg,qh,qi,qj,qk,ql,qm,qn,qo,qp,qq,qr,qs,qt,qu,qv,qw,qx,qy,qz,ra,rb,rc,rd,re,rf,rg,rh,ri,rj,rk,rl,rm,rn,ro,rp,rq,rr,rs,rt;\
X(aa,a,b);X(ab,l,m);X(ac,t,ab);X(ac,j,ac);X(ad,k,ac);X(ae,c,g);X(af,d,ae);X(ag,ad,af);K(ah,v,w);R(ai,x,ah);X(aj,v,y);X(ak,w,x);X(al,ah,ak);X(am,aj,al);X(an,ai,am);X(ao,ag,an);X(ap,aa,ao);X(aq,s,aj);X(ar,b,aq);X(as,ai,ar);G(at,as,s);X(au,h,aj);X(av,ai,au);L(av,h,av);X(aw,ai,av);X(ax,f,aj);X(ay,i,t);X(ay,ax,ay);X(az,aw,ay);X(ba,at,az);X(bb,e,aa);W(bc,bb,e);X(bd,f,bc);K(be,ba,bd);R(bf,t,at);X(bg,n,t);X(bh,i,u);X(bi,aj,bh);X(bg,bg,bi);X(bi,aa,bg);X(bj,aw,bi);X(bk,at,bj);X(bl,bf,bk);R(bl,bl,n);X(bm,be,bl);X(bn,b,o);X(bo,w,bn);X(bp,v,bo);X(bq,bl,bp);X(br,w,y);X(bs,ai,br);X(bt,l,bs);G(bq,bq,bt);X(bq,bc,bq);X(bu,bf,bq);X(bu,bu,bm);X(ab,o,ab);X(ab,bh,ab);X(bh,ae,al);X(bh,ab,bh);X(bv,av,bh);X(bu,bu,bv);X(bw,i,ad);X(bx,o,bw);\
X(by,g,v);X(by,bx,by);X(bz,av,by);X(ca,y,bn);X(cb,g,ca);X(cc,a,cb);X(cd,bc,cc);X(ce,ai,bm);X(cf,cd,ce);X(cg,f,ac);X(al,v,al);X(al,cg,al);X(bq,at,bq);X(ch,al,bq);K(cf,cf,ch);X(bq,cf,bq);X(ch,bq,bm);X(ci,bz,ch);F(bu,bu,ci);X(ci,bu,bq);X(bm,bm,ci);X(cj,ap,bm);W(as,as,s);R(ck,t,as);X(bj,as,bj);X(cl,ck,bj);K(cl,cl,n);X(cm,cl,bp);W(cm,cm,bt);X(cm,bc,cm);X(cn,ck,cm);X(cn,cn,bv);X(co,as,az);R(cp,co,bd);X(cq,cp,cl);X(cn,cn,cq);X(cq,ai,cq);X(cr,cd,cq);X(cm,as,cm);X(cs,al,cm);L(cr,cr,cs);X(cm,cr,cm);X(cs,cp,cm);X(ct,cl,cs);X(cu,bz,ct);F(cn,cn,cu);X(cs,cn,cs);X(cu,cl,cs);X(cv,ap,cu);L(ah,x,ah);X(am,ah,am);X(cw,ag,am);X(cx,aa,cw);X(cy,ah,ar);G(cz,cy,s);L(da,t,cz);X(db,ah,au);K(db,h,db);X(dc,ah,db);X(dd,dc,bi);X(de,cz,dd);X(df,da,de);R(df,df,n);X(dg,df,bp);\
X(br,ah,br);X(dh,l,br);D(dg,dg,dh);X(dg,bc,dg);X(di,da,dg);X(bh,db,bh);X(di,di,bh);X(dj,dc,ay);X(dk,cz,dj);R(dl,dk,bd);X(dm,dl,df);X(di,di,dm);X(dn,db,by);X(dp,ah,cd);X(dq,dm,dp);X(dg,cz,dg);X(dr,al,dg);A(dq,dq,dr);X(dg,dq,dg);X(dr,dl,dg);X(ds,df,dr);X(dt,dn,ds);F(di,di,dt);X(dr,di,dr);X(dt,df,dr);X(du,cx,dt);W(cy,cy,s);X(dv,cy,dj);K(dw,dv,bd);L(dx,t,cy);X(dd,cy,dd);X(dy,dx,dd);K(dy,dy,n);X(dz,dw,dy);X(ea,dy,bp);H(ea,ea,dh);X(ea,bc,ea);X(eb,dx,ea);X(eb,eb,dz);X(eb,eb,bh);X(dp,dz,dp);X(ea,cy,ea);X(ec,al,ea);R(dp,dp,ec);X(ea,dp,ea);X(ec,ea,dz);X(ed,dn,ec);F(eb,eb,ed);X(ed,eb,ea);X(ee,dz,ed);X(ef,cx,ee);G(bb,bb,e);X(eg,f,bb);K(ba,ba,eg);L(eh,t,at);X(bk,eh,bk);R(bk,bk,n);X(ei,ba,bk);X(ej,bk,bp);G(ej,ej,bt);X(ej,bb,ej);X(ek,eh,ej);X(ek,ek,bv);X(ek,ek,ei);\
X(cc,bb,cc);X(el,ai,ei);X(em,cc,el);X(at,at,ej);X(ej,al,at);A(ej,em,ej);X(at,ej,at);X(em,at,ei);X(en,bz,em);F(ek,ek,en);X(en,ek,at);X(ei,ei,en);X(eo,ap,ei);L(ep,t,as);X(bj,ep,bj);K(bj,bj,n);X(eq,bj,bp);W(eq,eq,bt);X(eq,bb,eq);X(er,ep,eq);X(er,er,bv);R(co,co,eg);X(es,co,bj);X(er,er,es);X(es,ai,es);X(et,cc,es);X(as,as,eq);X(eq,al,as);R(eq,et,eq);X(as,eq,as);X(et,co,as);X(eu,bj,et);X(ev,bz,eu);F(er,er,ev);X(et,er,et);X(ev,bj,et);X(ap,ap,ev);R(dk,dk,eg);R(ew,t,cz);X(de,ew,de);R(de,de,n);X(ex,dk,de);X(ey,de,bp);D(ey,ey,dh);X(ey,bb,ey);X(ez,ew,ey);X(ez,ez,bh);X(ez,ez,ex);X(fa,ah,ex);X(fb,cc,fa);X(cz,cz,ey);X(ey,al,cz);K(ey,fb,ey);X(cz,ey,cz);X(fb,cz,ex);X(fc,dn,fb);F(ez,ez,fc);X(fc,ez,cz);X(ex,ex,fc);X(fd,cx,ex);R(fe,t,cy);X(dd,fe,dd);K(dd,dd,n);X(ff,dd,bp);\
H(ff,ff,dh);X(ff,bb,ff);X(fg,fe,ff);X(fg,fg,bh);K(dv,dv,eg);X(fh,dv,dd);X(fg,fg,fh);X(fh,ah,fh);X(fi,cc,fh);X(cy,cy,ff);X(ff,al,cy);L(ff,fi,ff);X(cy,ff,cy);X(fi,dv,cy);X(fj,dd,fi);X(fk,dn,fj);F(fg,fg,fk);X(fi,fg,fi);X(fk,dd,fi);X(cx,cx,fk);X(ag,y,ag);X(fl,aa,ag);G(fm,ar,s);L(fn,h,au);X(fo,fn,ay);X(fp,fm,fo);R(fp,fp,bd);X(fq,fm,bi);L(fr,t,fm);X(fs,fn,fr);X(fq,fq,fs);R(fq,fq,n);X(ft,fp,fq);X(fu,fq,bo);X(fv,w,aj);X(fw,l,fv);D(fu,fu,fw);X(fu,bc,fu);X(fx,fu,ft);X(ae,v,ae);X(ab,ae,ab);X(fy,ak,ab);X(fx,fx,fy);X(fx,fx,fs);X(fz,fn,by);X(ga,cd,ft);X(fm,fm,fu);X(fu,ak,cg);X(gb,fm,fu);A(ga,ga,gb);X(fm,ga,fm);X(gb,fm,ft);X(gc,fz,gb);I(fx,fx,gc);X(gc,ak,fm);X(gd,fx,gc);X(ge,ft,gd);X(gf,fl,ge);W(gg,ar,s);X(gh,gg,fo);K(gh,gh,eg);X(gi,gg,bi);R(gj,t,gg);X(gk,fn,gj);\
X(gi,gi,gk);K(gi,gi,n);X(gl,gh,gi);X(gm,gi,bo);H(gm,gm,fw);X(gm,bb,gm);X(gn,gm,gl);X(gn,gn,fy);X(gn,gn,gk);X(go,cc,gl);X(gg,gg,gm);X(gm,gg,fu);L(gm,go,gm);X(gg,gm,gg);X(go,gg,gl);X(gp,fz,go);I(gn,gn,gp);X(gp,gn,gg);X(gq,ak,gp);X(gr,gl,gq);X(gs,fl,gr);X(gt,x,ar);W(gu,gt,s);R(gv,t,gu);X(gw,gu,gv);X(gx,x,au);K(gx,h,gx);X(gy,x,gx);X(gz,bi,gy);X(gw,gw,gz);K(gw,gw,n);X(ha,ay,gy);X(hb,gu,ha);R(hb,hb,bd);X(hc,hb,gw);X(hd,x,hc);X(he,cd,hd);X(hf,gw,bo);X(hg,aj,ak);X(hh,l,hg);W(hf,hf,hh);X(hf,bc,hf);X(gu,gu,hf);X(hi,gu,fu);L(he,he,hi);X(gu,he,gu);X(hi,hb,gu);X(hj,gw,hi);X(hf,gv,hf);X(hk,gx,fy);X(hf,hf,hk);X(hc,hf,hc);X(hf,gx,by);X(hl,hj,hf);I(hc,hc,hl);X(hl,w,hc);X(hm,hj,hl);X(hn,fl,hm);G(gt,gt,s);L(ho,t,gt);X(hp,gt,ho);X(gz,hp,gz);R(gz,gz,n);X(hp,gz,bo);\
G(hp,hp,hh);X(hp,bb,hp);X(hq,ho,hp);X(hq,hq,hk);X(hr,gt,ha);K(hr,hr,eg);X(hs,hr,gz);X(hq,hq,hs);X(hs,x,hs);X(ht,cc,hs);X(gt,gt,hp);X(hp,gt,fu);A(hp,ht,hp);X(gt,hp,gt);X(ht,hr,gt);X(hu,gz,ht);X(hv,hf,hu);I(hq,hq,hv);X(ht,hq,ht);X(ht,w,ht);X(hv,gz,ht);X(hw,fl,hv);A(hx,w,x);X(hy,hx,ar);G(hz,hy,s);R(ia,t,hz);X(ib,hz,ia);X(ic,hx,au);K(ic,h,ic);X(id,hx,ic);X(ie,bi,id);X(ib,ib,ie);R(ib,ib,n);X(ig,ib,bo);X(ih,hx,fw);D(ig,ig,ih);X(ig,bc,ig);X(ii,ia,ig);X(ab,x,ab);X(ij,ic,ab);X(ii,ii,ij);X(ik,ay,id);X(il,hz,ik);K(il,il,bd);X(im,il,ib);X(ii,ii,im);X(in,ic,by);X(im,hx,im);X(io,cd,im);X(hz,hz,ig);X(cg,x,cg);X(ig,hz,cg);K(ig,io,ig);X(hz,ig,hz);X(io,il,hz);X(ip,ib,io);X(iq,in,ip);I(ii,ii,iq);X(iq,x,hx);X(io,iq,io);X(ir,ii,io);X(is,ib,ir);X(it,fl,is);W(hy,hy,s);\
X(iu,hy,ik);R(iu,iu,eg);L(iv,t,hy);X(iw,hy,iv);X(ie,iw,ie);K(ie,ie,n);X(iw,iu,ie);X(ix,ie,bo);H(ix,ix,ih);X(ix,bb,ix);X(iy,iv,ix);X(iy,iy,iw);X(iy,iy,ij);X(iz,hx,iw);X(ja,cc,iz);X(hy,hy,ix);X(ix,hy,cg);R(ix,ja,ix);X(hy,ix,hy);X(ja,hy,iw);X(jb,in,ja);I(iy,iy,jb);X(jb,iq,hy);X(jc,iy,jb);X(jd,iw,jc);X(je,fl,jd);K(jf,w,x);X(ar,jf,ar);W(jg,ar,s);X(jh,jf,au);L(jh,h,jh);X(ji,jf,jh);X(ay,ay,ji);X(jj,jg,ay);K(bd,jj,bd);L(jj,t,jg);X(jk,jg,jj);X(bi,ji,bi);X(jk,jk,bi);K(jk,jk,n);X(jl,bd,jk);X(jm,x,jf);X(jn,jk,bo);X(jo,jf,fw);W(jn,jn,jo);X(bc,bc,jn);X(jn,jj,bc);X(jn,jn,jl);X(ab,jh,ab);X(jn,jn,ab);X(by,jh,by);X(jp,jf,jl);X(jq,cd,jp);X(bc,jg,bc);X(jg,bc,cg);R(jg,jq,jg);X(bc,jg,bc);X(jq,bc,jl);X(jr,by,jq);I(jn,jn,jr);X(jr,jn,bc);X(js,jm,jr);X(jl,jl,js);X(jt,fl,jl);\
G(ar,ar,s);X(ju,ar,ay);R(eg,ju,eg);R(ju,t,ar);X(jv,ar,ju);X(bi,jv,bi);R(bi,bi,n);X(jv,eg,bi);X(jw,bi,bo);G(jw,jw,jo);X(bb,bb,jw);X(jw,ju,bb);X(jw,jw,jv);X(jw,jw,ab);X(jx,jf,jv);X(jy,cc,jx);X(ar,ar,bb);X(bb,ar,cg);K(bb,jy,bb);X(ar,bb,ar);X(jy,ar,jv);X(jz,by,jy);I(jw,jw,jz);X(jz,jm,ar);X(ka,jw,jz);X(kb,jv,ka);X(fl,fl,kb);X(kc,d,aa);X(kd,c,d);X(ke,ii,kd);H(ke,kc,ke);X(kf,d,e);X(kg,aa,kf);X(ke,ke,kg);X(kh,iy,kd);D(kh,kc,kh);X(kh,kh,kg);X(ki,jw,kd);D(ki,kc,ki);X(ki,ki,kg);X(jn,jn,kd);H(jn,kc,jn);X(jn,jn,kg);X(bu,bu,kd);D(bu,kc,bu);X(bu,bu,kg);X(kj,er,kd);H(kj,kc,kj);X(kj,kj,kg);X(ez,ez,kd);H(ez,kc,ez);X(ez,ez,kg);X(eb,eb,kd);D(eb,kc,eb);X(eb,eb,kg);X(kk,cn,kd);H(kk,kc,kk);X(kk,kk,kg);X(ek,ek,kd);D(ek,kc,ek);X(ek,ek,kg);X(kl,fg,kd);D(kl,kc,kl);X(kl,kl,kg);\
X(km,di,kd);H(km,kc,km);X(km,km,kg);X(kn,hc,kd);D(kn,kc,kn);X(kn,kn,kg);X(ko,hq,kd);H(ko,kc,ko);X(ko,ko,kg);X(gn,gn,kd);H(gn,kc,gn);X(gn,gn,kg);X(kp,fx,kd);D(kc,kc,kp);X(kc,kc,kg);X(kg,af,bw);X(kp,y,kg);X(hi,hi,hl);X(hl,kp,hi);X(kq,i,gx);R(hl,hl,kq);X(kr,i,j);X(cd,kr,cd);X(hl,hl,cd);X(hd,hl,hd);X(hl,kp,ht);R(hl,hl,kq);X(cc,kr,cc);X(hl,hl,cc);X(hl,hl,hs);X(hs,kp,ir);X(ks,i,ic);K(hs,hs,ks);X(hs,hs,cd);X(hs,hs,im);X(im,iu,jc);X(jc,kp,im);K(jc,jc,ks);X(jc,jc,cc);X(iz,jc,iz);X(jc,bd,js);X(js,kp,jc);X(kt,i,jh);R(js,js,kt);X(js,js,cd);X(jp,js,jp);X(js,an,kg);X(ku,be,ci);X(kv,js,ku);X(kw,i,av);K(kv,kv,kw);X(kv,kv,cd);X(ce,kv,ce);X(kv,js,cs);R(kv,kv,kw);X(kv,kv,cd);X(cq,kv,cq);X(kg,am,kg);X(kv,dw,ed);X(kx,kg,kv);X(ky,i,db);R(kx,kx,ky);X(dz,kx,dz);X(kx,ah,cd);\
X(dz,dz,kx);X(kz,kg,dr);K(kz,kz,ky);X(dm,kz,dm);X(dm,dm,kx);X(gd,fp,gd);X(kx,kp,gd);X(kz,i,fn);K(kx,kx,kz);X(kx,kx,ft);X(cd,kx,cd);X(ka,eg,ka);X(kx,kp,ka);R(kx,kx,kt);X(kx,kx,cc);X(jx,kx,jx);X(kx,js,et);K(kx,kx,kw);X(kx,kx,cc);X(es,kx,es);X(kx,ba,en);X(la,js,kx);R(la,la,kw);X(la,la,cc);X(el,la,el);X(la,dk,fc);X(lb,kg,la);R(lb,lb,ky);X(lb,lb,cc);X(fa,lb,fa);X(lb,kg,fi);K(lb,lb,ky);X(lb,lb,cc);X(fh,lb,fh);X(gq,gh,gq);X(lb,kp,gq);K(lb,lb,kz);X(gl,lb,gl);X(cc,gl,cc);X(gl,ad,bn);X(lb,an,gl);X(lc,a,lb);X(ld,lc,ch);X(le,lc,ct);X(gl,am,gl);X(lf,a,gl);X(lg,lf,ds);X(lh,lf,ec);X(li,lc,em);X(lc,lc,eu);X(lj,lf,fb);X(lf,lf,fj);X(ca,ad,ca);X(lk,a,ca);X(ft,ft,lk);X(ft,ft,gc);X(gc,ak,lk);X(gc,gc,go);X(ll,a,bo);X(ad,y,ad);X(lm,ll,ad);X(ln,hj,lm);X(lm,hu,lm);X(lo,ib,lk);\
X(io,lo,io);X(iw,iw,jb);X(iw,iw,lk);X(jb,jm,lk);X(jb,jb,jq);X(jv,jv,jz);X(jv,jv,lk);X(aq,aa,aq);X(jz,ai,aq);W(lk,jz,s);R(lo,t,lk);X(bg,b,bg);X(lp,aw,bg);X(lq,lk,lp);X(lr,lo,lq);R(lr,lr,n);X(af,o,af);X(ac,ac,af);X(af,an,ac);X(an,b,e);W(ls,an,e);X(lt,v,ll);X(lu,lr,lt);W(lu,lu,bt);X(lu,ls,lu);X(lv,lo,lu);X(lv,lv,bv);X(lw,lk,az);X(lx,f,ls);R(ly,lw,lx);X(lz,ly,lr);X(lv,lv,lz);X(ma,ls,cb);X(lz,ai,lz);X(mb,ma,lz);X(lu,lk,lu);X(mc,al,lu);A(mb,mb,mc);X(lu,mb,lu);X(mc,ly,lu);X(md,lr,mc);X(me,bz,md);F(lv,lv,me);X(me,lv,md);X(mf,af,me);X(mg,j,k);X(mb,mb,mg);L(mb,mf,mb);X(mb,lr,mb);X(mf,k,l);X(mh,mf,lt);X(mb,mb,mh);G(jz,jz,s);L(mi,t,jz);X(lp,jz,lp);X(mj,mi,lp);K(mj,mj,n);G(an,an,e);X(mk,mj,lt);G(mk,mk,bt);X(mk,an,mk);X(ml,mi,mk);X(ml,ml,bv);X(az,jz,az);\
X(mm,f,an);K(mn,az,mm);X(mo,mn,mj);X(ml,ml,mo);X(cb,an,cb);X(mo,ai,mo);X(mp,cb,mo);X(mk,jz,mk);X(mq,al,mk);L(mp,mp,mq);X(mk,mp,mk);X(mq,mn,mk);X(mr,mj,mq);X(ms,bz,mr);F(ml,ml,ms);X(mq,ml,mq);X(ms,mj,mq);X(mt,af,ms);X(mp,mp,mg);L(mp,mt,mp);X(mp,mj,mp);X(mp,mp,mh);X(mt,ah,aq);W(mu,mt,s);R(mv,t,mu);X(mw,dc,bg);X(mx,mu,mw);X(my,mv,mx);R(my,my,n);X(am,am,ac);X(mz,my,lt);H(mz,mz,dh);X(mz,an,mz);X(na,mv,mz);X(na,na,bh);X(nb,mu,dj);K(nc,nb,mm);X(nd,nc,my);X(na,na,nd);X(ne,ah,cb);X(nf,nd,ne);X(mz,mu,mz);X(ng,al,mz);A(nf,nf,ng);X(mz,nf,mz);X(ng,nc,mz);X(nh,my,ng);X(ni,dn,nh);F(na,na,ni);X(ni,na,nh);X(nj,am,ni);X(nf,nf,mg);A(nf,nj,nf);X(nf,my,nf);X(nf,nf,mh);G(mt,mt,s);L(nj,t,mt);X(mw,mt,mw);X(nk,nj,mw);K(nk,nk,n);X(nl,nk,lt);D(nl,nl,dh);X(nl,ls,nl);X(nm,nj,nl);\
X(nm,nm,bh);X(dj,mt,dj);R(nn,dj,lx);X(no,nn,nk);X(nm,nm,no);X(np,ah,ma);X(nq,no,np);X(nl,mt,nl);X(nr,al,nl);L(nq,nq,nr);X(nl,nq,nl);X(nr,nn,nl);X(ns,nk,nr);X(nt,dn,ns);F(nm,nm,nt);X(nr,nm,nr);X(nt,nk,nr);X(nu,am,nt);X(nq,nq,mg);A(nq,nu,nq);X(nq,nk,nq);X(nq,nq,mh);R(nu,t,jz);X(lp,nu,lp);K(lp,lp,n);K(az,az,lx);X(nv,az,lp);X(nw,lp,lt);G(nw,nw,bt);X(nw,ls,nw);X(nx,nu,nw);X(nx,nx,bv);X(nx,nx,nv);X(ny,ai,nv);X(nz,ma,ny);X(jz,jz,nw);X(nw,al,jz);R(nw,nz,nw);X(jz,nw,jz);X(nz,jz,nv);X(oa,bz,nz);F(nx,nx,oa);X(oa,nx,jz);X(nv,nv,oa);X(ob,af,nv);X(nw,nw,mg);A(nw,ob,nw);X(nw,lp,nw);X(nw,nw,mh);L(ob,t,lk);X(lq,ob,lq);R(lq,lq,n);R(lw,lw,mm);X(oc,lw,lq);X(od,lq,lt);W(bt,od,bt);X(bt,an,bt);X(od,ob,bt);X(bv,od,bv);X(bv,bv,oc);X(od,ai,oc);X(oe,cb,od);X(bt,lk,bt);X(lk,al,bt);\
K(lk,oe,lk);X(bt,lk,bt);X(oe,bt,oc);X(bz,bz,oe);F(bv,bv,bz);X(bz,bv,bt);X(oc,oc,bz);X(of,af,oc);X(lk,lk,mg);A(lk,of,lk);X(lk,lq,lk);X(lk,lk,mh);R(of,t,mt);X(mw,of,mw);K(mw,mw,n);R(dj,dj,mm);X(og,dj,mw);X(oh,mw,lt);D(oh,oh,dh);X(oh,an,oh);X(oi,of,oh);X(oi,oi,og);X(oi,oi,bh);X(ne,og,ne);X(mt,mt,oh);X(oh,al,mt);R(ne,ne,oh);X(mt,ne,mt);X(oh,mt,og);X(oj,dn,oh);F(oi,oi,oj);X(oj,oi,mt);X(ok,og,oj);X(ol,am,ok);X(ne,ne,mg);L(ne,ol,ne);X(ne,mw,ne);X(ne,ne,mh);L(ol,t,mu);X(mx,ol,mx);R(mx,mx,n);K(nb,nb,lx);X(om,nb,mx);X(lt,mx,lt);H(dh,lt,dh);X(dh,ls,dh);X(lt,ol,dh);X(bh,lt,bh);X(bh,bh,om);X(lt,om,np);X(dh,mu,dh);X(al,al,dh);K(al,lt,al);X(dh,al,dh);X(lt,dh,om);X(dn,dn,lt);F(bh,bh,dn);X(dn,bh,dh);X(mu,om,dn);X(np,am,mu);X(al,al,mg);L(al,np,al);X(al,mx,al);X(al,al,mh);\
X(mh,hx,aq);W(np,mh,s);R(on,t,np);X(oo,np,on);X(op,id,bg);X(oo,oo,op);R(oo,oo,n);X(ac,y,ac);X(oq,oo,ll);H(oq,oq,ih);X(oq,ls,oq);X(or,on,oq);X(or,or,ij);X(os,np,ik);R(os,os,lx);X(ot,os,oo);X(or,or,ot);X(ot,hx,ot);X(ou,ma,ot);X(np,np,oq);X(oq,np,cg);A(oq,ou,oq);X(np,oq,np);X(ou,os,np);X(ov,oo,ou);X(ow,in,ov);I(or,or,ow);X(ou,iq,ou);X(ow,or,ou);X(ox,oo,ow);X(oy,ac,ox);X(oq,oq,mg);L(oq,oy,oq);X(oq,oo,oq);X(oy,ll,mf);X(oq,oq,oy);G(mh,mh,s);L(oz,t,mh);X(pa,mh,oz);X(op,pa,op);K(op,op,n);X(ik,mh,ik);K(ik,ik,mm);X(pa,ik,op);X(pb,op,ll);D(ih,pb,ih);X(ih,an,ih);X(pb,oz,ih);X(pb,pb,pa);X(ij,pb,ij);X(pb,hx,pa);X(pc,cb,pb);X(ih,mh,ih);X(mh,ih,cg);L(mh,pc,mh);X(ih,mh,ih);X(pc,ih,pa);X(in,in,pc);I(ij,ij,in);X(in,iq,ih);X(iq,ij,in);X(pd,pa,iq);X(pe,ac,pd);X(mh,mh,mg);\
L(mh,pe,mh);X(mh,op,mh);X(mh,mh,oy);X(pe,jf,aq);W(pf,pe,s);R(pg,t,pf);X(ph,pf,pg);X(pi,ji,bg);X(ph,ph,pi);R(ph,ph,n);X(pj,pf,ay);K(pj,pj,mm);X(pk,pj,ph);X(pl,ph,ll);W(pl,pl,jo);X(pl,an,pl);X(pm,pg,pl);X(pm,pm,pk);X(pm,pm,ab);X(pn,jf,pk);X(po,cb,pn);X(pf,pf,pl);X(pl,pf,cg);A(pl,po,pl);X(pf,pl,pf);X(po,pf,pk);X(pp,by,po);I(pm,pm,pp);X(pp,pm,pf);X(pq,jm,pp);X(pk,pk,pq);X(pr,ac,pk);X(pl,pl,mg);A(pl,pr,pl);X(pl,ph,pl);X(pl,pl,oy);G(pe,pe,s);L(pr,t,pe);X(ps,pe,pr);X(pi,ps,pi);K(pi,pi,n);X(ay,pe,ay);R(ay,ay,lx);X(ps,ay,pi);X(pt,pi,ll);G(jo,pt,jo);X(jo,ls,jo);X(pt,pr,jo);X(pt,pt,ps);X(ab,pt,ab);X(pt,jf,ps);X(pu,ma,pt);X(jo,pe,jo);X(cg,jo,cg);L(cg,pu,cg);X(jo,cg,jo);X(pe,jo,ps);X(by,by,pe);I(ab,ab,by);X(by,ab,jo);X(pu,jm,by);X(ps,ps,pu);X(pv,ac,ps);X(cg,cg,mg);\
A(cg,pv,cg);X(cg,pi,cg);X(cg,cg,oy);X(pv,x,aq);G(pw,pv,s);R(px,t,pw);X(py,pw,px);X(pz,bg,gy);X(py,py,pz);K(py,py,n);X(qa,pw,ha);K(qa,qa,lx);X(qb,qa,py);X(qc,py,ll);G(qc,qc,hh);X(qc,ls,qc);X(qd,px,qc);X(qd,qd,qb);X(qd,qd,hk);X(qe,x,qb);X(qf,ma,qe);X(pw,pw,qc);X(qc,pw,fu);R(qc,qf,qc);X(pw,qc,pw);X(qf,pw,qb);X(qg,hf,qf);I(qd,qd,qg);X(qg,qd,pw);X(qh,w,qg);X(qb,qb,qh);X(qi,ac,qb);X(qc,qc,mg);A(qc,qi,qc);X(qc,py,qc);X(qc,qc,oy);W(pv,pv,s);L(qi,t,pv);X(qj,pv,qi);X(pz,qj,pz);R(pz,pz,n);X(qj,pz,ll);W(hh,qj,hh);X(hh,an,hh);X(qj,qi,hh);X(hk,qj,hk);X(ha,pv,ha);R(ha,ha,mm);X(qj,ha,pz);X(hk,hk,qj);X(qj,x,qj);X(qk,cb,qj);X(hh,pv,hh);X(pv,hh,fu);K(pv,qk,pv);X(hh,pv,hh);X(qk,ha,hh);X(ql,pz,qk);X(hf,hf,ql);I(hf,hk,hf);X(hk,w,qk);X(hk,hf,hk);X(qk,pz,hk);X(qm,ac,qk);\
X(pv,pv,mg);A(pv,qm,pv);X(pv,pz,pv);X(pv,pv,oy);G(qm,aq,s);X(qn,qm,bg);R(qo,t,qm);X(qp,fn,qo);X(qn,qn,qp);K(qn,qn,n);X(qq,qn,ll);D(qq,qq,fw);X(an,an,qq);X(qq,an,fy);X(qq,qq,qp);X(qr,qm,fo);R(mm,qr,mm);X(qr,mm,qn);X(qq,qq,qr);X(qs,cb,qr);X(an,qm,an);X(qm,an,fu);R(qm,qs,qm);X(an,qm,an);X(qs,mm,an);X(qt,qn,qs);X(qu,fz,qt);I(qq,qq,qu);X(qs,ak,qs);X(qu,qq,qs);X(qv,qn,qu);X(qw,ac,qv);X(qm,qm,mg);L(qm,qw,qm);X(qm,qn,qm);X(qm,qm,oy);W(aq,aq,s);X(bg,aq,bg);L(qw,t,aq);X(qx,fn,qw);X(bg,bg,qx);R(bg,bg,n);X(qy,bg,ll);H(fw,qy,fw);X(fw,ls,fw);X(fy,fw,fy);X(fy,fy,qx);X(fo,aq,fo);K(fo,fo,lx);X(ls,fo,bg);X(fy,fy,ls);X(lx,ma,ls);X(aq,aq,fw);X(fu,aq,fu);K(fu,lx,fu);X(aq,fu,aq);X(fw,fo,aq);X(lx,bg,fw);X(fz,fz,lx);I(fy,fy,fz);X(fw,ak,fw);X(fz,fy,fw);X(qy,bg,fz);X(qz,ac,qy);\
X(fu,fu,mg);L(fu,qz,fu);X(fu,bg,fu);X(fu,fu,oy);X(oy,b,ag);X(qb,oy,qb);X(qz,o,py);W(qb,qb,qz);X(aj,p,aj);X(ak,ak,aj);X(ak,bn,ak);X(qz,a,ak);X(qb,qb,qz);X(qk,oy,qk);X(ra,o,pz);G(qk,qk,ra);X(qk,qk,qz);X(ox,oy,ox);X(qz,o,oo);W(ox,ox,qz);X(qz,ll,aj);X(ra,hx,qz);X(ox,ox,ra);X(pd,oy,pd);X(rb,o,op);G(pd,pd,rb);X(pd,pd,ra);X(pk,oy,pk);X(ra,o,ph);W(pk,pk,ra);X(ra,jf,qz);X(pk,pk,ra);X(ps,oy,ps);X(rb,o,pi);G(ps,ps,rb);X(ps,ps,ra);X(qv,oy,qv);X(ra,o,qn);W(qv,qv,ra);X(qv,qv,qz);X(qy,oy,qy);X(ra,o,bg);G(qy,qy,ra);X(qy,qy,qz);X(qz,b,ao);X(me,qz,me);X(ra,o,lr);G(me,me,ra);X(ra,p,y);X(ll,ll,ra);X(rb,ai,ll);X(me,me,rb);X(ms,qz,ms);X(rc,o,mj);W(ms,ms,rc);X(ms,ms,rb);X(nv,qz,nv);X(rc,o,lp);G(nv,nv,rc);X(nv,nv,rb);X(oc,qz,oc);X(rc,o,lq);W(oc,oc,rc);X(oc,oc,rb);\
X(rb,b,cw);X(ni,rb,ni);X(rc,o,my);G(ni,ni,rc);X(ll,ah,ll);X(ni,ni,ll);X(nt,rb,nt);X(rc,o,nk);W(nt,nt,rc);X(nt,nt,ll);X(ok,rb,ok);X(rc,o,mw);G(ok,ok,rc);X(ok,ok,ll);X(mu,rb,mu);X(rc,o,mx);W(mu,mu,rc);X(ll,mu,ll);X(mu,aa,hg);X(rc,aa,fv);X(rd,hx,rc);X(re,jf,rc);X(rf,aa,bs);X(rg,aa,br);X(rh,qz,ku);X(ri,qz,cs);X(rj,rb,dr);X(rk,rb,kv);X(rl,qz,kx);X(qz,qz,et);X(rm,rb,la);X(rb,rb,fi);X(rn,oy,gd);X(ro,oy,gq);X(rp,oy,hi);X(rq,oy,ht);X(rr,oy,ir);X(rs,oy,im);X(rt,oy,jc);X(oy,oy,ka);E(rr,aa,rr);X(ip,rr,ip);X(bn,bn,ae);X(bn,bw,bn);X(rr,ic,bn);X(ip,ip,rr);E(rs,aa,rs);X(ja,rs,ja);X(ja,ja,rr);E(rr,aa,rt);X(jq,rr,jq);X(rr,jh,bn);X(jq,jq,rr);E(rh,aa,rh);X(rs,av,bn);X(rh,rh,rs);X(ch,rh,ch);V(rh,aa,ri);X(rh,rh,rs);X(ct,rh,ct);V(rh,aa,rj);X(ri,db,bn);X(rh,rh,ri);X(ds,rh,ds);\
E(rh,aa,rk);X(rh,rh,ri);X(ec,rh,ec);V(rh,aa,rp);X(hj,rh,hj);X(rh,gx,bn);X(hj,hj,rh);V(rj,aa,rn);X(bn,fn,bn);X(rj,rj,bn);X(gb,rj,gb);E(oy,aa,oy);X(oy,oy,rr);X(jy,oy,jy);V(oy,aa,rl);X(oy,oy,rs);X(em,oy,em);E(oy,aa,qz);X(oy,oy,rs);X(eu,oy,eu);E(oy,aa,rm);X(oy,oy,ri);X(fb,oy,fb);V(oy,aa,rb);X(oy,oy,ri);X(fj,oy,fj);V(oy,aa,rq);X(hu,oy,hu);X(hu,hu,rh);V(aa,aa,ro);X(aa,aa,go);X(aa,aa,bn);X(bn,b,d);X(go,or,kd);H(go,bn,go);X(kf,b,kf);X(go,go,kf);X(oy,ij,kd);D(oy,bn,oy);X(oy,oy,kf);X(pm,pm,kd);D(pm,bn,pm);X(pm,pm,kf);X(ab,ab,kd);H(ab,bn,ab);X(ab,ab,kf);X(qz,lv,kd);D(qz,bn,qz);X(qz,qz,kf);X(rb,ml,kd);H(rb,bn,rb);X(rb,rb,kf);X(rh,na,kd);H(rh,bn,rh);X(rh,rh,kf);X(ri,nm,kd);D(ri,bn,ri);X(ri,ri,kf);X(nx,nx,kd);H(nx,bn,nx);X(nx,nx,kf);X(bv,bv,kd);D(bv,bn,bv);X(bv,bv,kf);\
X(oi,oi,kd);D(oi,bn,oi);X(oi,oi,kf);X(bh,bh,kd);H(bh,bn,bh);X(bh,bh,kf);X(qd,qd,kd);D(qd,bn,qd);X(qd,qd,kf);X(rj,hf,kd);H(rj,bn,rj);X(rj,rj,kf);X(rk,qq,kd);H(rk,bn,rk);X(rk,rk,kf);X(rl,fy,kd);D(bn,bn,rl);X(bn,bn,kf);X(kf,qa,qh);X(qh,kp,kf);R(qh,qh,kq);X(ma,kr,ma);X(qh,qh,ma);X(qe,qh,qe);X(qh,kp,hk);R(kq,qh,kq);X(cb,kr,cb);X(kq,kq,cb);X(kq,kq,qj);X(kr,kp,ow);K(kr,kr,ks);X(kr,kr,ma);X(kr,kr,ot);X(iq,ik,iq);X(ot,kp,iq);K(ks,ot,ks);X(ks,ks,cb);X(ks,ks,pb);X(ot,ay,pu);X(pb,kp,ot);R(pb,pb,kt);X(pb,pb,ma);X(pb,pb,pt);X(mc,lv,mc);X(pt,js,mc);K(pt,pt,kw);X(pt,pt,ma);X(lz,pt,lz);X(pt,az,oa);X(pu,js,pt);R(pu,pu,kw);X(pu,pu,ma);X(ny,pu,ny);X(pu,kg,nr);R(pu,pu,ky);X(no,pu,no);X(pu,ah,ma);X(no,no,pu);X(qh,nb,dn);X(qj,kg,qh);K(qj,qj,ky);X(om,qj,om);X(om,om,pu);X(pu,kp,fz);\
K(pu,pu,kz);X(ma,pu,ma);X(ls,ma,ls);X(ma,pj,pq);X(pq,kp,ma);R(kt,pq,kt);X(kt,kt,cb);X(kt,kt,pn);X(pn,js,mq);K(pn,pn,kw);X(pn,pn,cb);X(mo,pn,mo);X(pn,lw,bz);X(js,js,pn);R(js,js,kw);X(js,js,cb);X(js,js,od);X(kw,na,ng);X(ng,kg,kw);R(ng,ng,ky);X(nd,ng,nd);X(ng,ah,cb);X(nd,nd,ng);X(od,dj,oj);X(kg,kg,od);K(kg,kg,ky);X(kg,kg,og);X(kg,kg,ng);X(kp,kp,qu);K(kp,kp,kz);X(cb,kp,cb);X(cb,cb,qr);X(kp,lb,md);X(ky,lb,nz);X(kz,gl,lt);X(ng,gl,ns);X(og,lb,oe);X(lb,lb,mr);X(pq,gl,nh);X(gl,gl,oh);X(pu,bg,ca);X(fw,pu,fw);X(pu,qn,ca);X(pu,pu,qs);X(ad,bo,ad);X(qj,qf,ad);X(ad,ql,ad);X(qr,oo,ca);X(ou,qr,ou);X(pa,ca,pa);X(in,pa,in);X(ca,jm,ca);X(jm,pe,ca);X(ca,po,ca);X(bm,af,bm);X(cf,cf,mg);L(bm,bm,cf);X(bm,bl,bm);X(bp,mf,bp);X(bm,bm,bp);X(cf,af,ev);X(eq,eq,mg);L(cf,cf,eq);X(cf,bj,cf);\
X(cf,cf,bp);X(eq,am,ex);X(ev,ey,mg);A(eq,eq,ev);X(eq,de,eq);X(eq,eq,bp);X(ee,am,ee);X(dp,dp,mg);A(dp,ee,dp);X(dp,dy,dp);X(dp,dp,bp);X(cu,af,cu);X(cr,cr,mg);A(cr,cu,cr);X(cr,cl,cr);X(cr,cr,bp);X(af,af,ei);X(cu,ej,mg);A(af,af,cu);X(af,bk,af);X(af,af,bp);X(cu,am,fk);X(ee,ff,mg);L(cu,cu,ee);X(cu,dd,cu);X(cu,cu,bp);X(am,am,dt);X(dq,dq,mg);L(am,am,dq);X(am,df,am);X(am,am,bp);X(bp,ac,is);X(dq,ig,mg);L(bp,bp,dq);X(bp,ib,bp);X(dq,bo,mf);X(bp,bp,dq);X(dt,ac,jd);X(ee,ix,mg);L(dt,dt,ee);X(dt,ie,dt);X(dt,dt,dq);X(ee,ac,kb);X(bb,bb,mg);A(bb,ee,bb);X(bb,bi,bb);X(bb,bb,dq);X(ee,ac,jl);X(ei,jg,mg);A(ee,ee,ei);X(ee,jk,ee);X(ee,ee,dq);X(ei,ac,hm);X(ej,he,mg);A(ei,ei,ej);X(ei,gw,ei);X(ei,ei,dq);X(ej,ac,hv);X(ev,hp,mg);A(ej,ej,ev);X(ej,gz,ej);X(ej,ej,dq);X(ev,ac,gr);X(ex,gm,mg);\
L(ev,ev,ex);X(ev,gi,ev);X(ev,ev,dq);X(ac,ac,ge);X(ex,ga,mg);L(ac,ac,ex);X(ac,fq,ac);X(ac,ac,dq);X(dq,o,gw);W(dq,hn,dq);X(dq,dq,ak);X(ex,o,gz);G(ex,hw,ex);X(ak,ex,ak);X(ex,o,ib);W(ex,it,ex);X(aj,bo,aj);X(ey,hx,aj);X(ex,ex,ey);X(ff,o,ie);G(ff,je,ff);X(ey,ff,ey);X(ff,o,bi);W(ff,fl,ff);X(fk,jf,aj);X(ff,ff,fk);X(fl,o,jk);G(fl,jt,fl);X(fk,fl,fk);X(fl,o,gi);W(fl,gs,fl);X(fl,fl,aj);X(ga,o,fq);G(ga,gf,ga);X(aj,ga,aj);X(ga,o,bl);G(cj,cj,ga);X(bo,bo,ra);X(ga,ai,bo);X(cj,cj,ga);X(ge,o,bj);W(ap,ap,ge);X(ap,ap,ga);X(ge,o,cl);G(cv,cv,ge);X(cv,cv,ga);X(ge,o,bk);W(eo,eo,ge);X(eo,eo,ga);X(ga,o,de);G(fd,fd,ga);X(bo,ah,bo);X(fd,fd,bo);X(ga,o,dy);W(ef,ef,ga);X(ef,ef,bo);X(ga,o,dd);G(cx,cx,ga);X(cx,cx,bo);X(ga,o,df);W(du,du,ga);X(bo,du,bo);X(du,b,hg);X(fv,b,fv);\
X(ga,hx,fv);X(ge,jf,fv);X(bs,b,bs);X(br,b,br);X(gf,px,py);X(gm,p,ag);X(gr,gm,kf);K(gr,mu,gr);X(gf,gf,gr);X(gf,gf,qg);X(gr,u,bx);X(gs,p,kd);X(gs,q,gs);X(gs,ax,gs);X(gr,gr,gs);X(gs,gr,gy);X(gf,gf,gs);X(he,pz,hf);X(hf,gm,hk);R(hf,mu,hf);X(he,he,hf);X(he,he,gs);X(hf,qi,hh);X(he,he,hf);X(gw,gw,hc);X(hc,gm,hi);L(hc,du,hc);X(gw,gw,hc);X(gw,gw,gs);X(gu,gv,gu);X(gw,gw,gu);X(gz,gz,hq);X(hc,gm,ht);A(du,du,hc);X(du,gz,du);X(du,du,gs);X(gs,ho,gt);X(du,du,gs);X(gt,oo,or);X(gz,gm,ow);R(gz,rd,gz);X(gt,gt,gz);X(gz,gr,id);X(gt,gt,gz);X(hc,on,np);X(gt,gt,hc);X(hg,op,ij);X(hh,gm,iq);K(hh,rd,hh);X(hg,hg,hh);X(hg,hg,gz);X(hh,oz,ih);X(hg,hg,hh);X(hi,ib,ii);X(hm,gm,ir);A(hm,ga,hm);X(hi,hi,hm);X(hi,hi,gz);X(hm,ia,hz);X(hi,hi,hm);X(hn,ie,iy);X(hp,gm,im);L(ga,ga,hp);X(ga,hn,ga);\
X(ga,ga,gz);X(gz,iv,hy);X(ga,ga,gz);X(hn,pr,pi);X(hp,gm,ot);A(hp,re,hp);X(hn,hn,hp);X(by,hn,by);X(hn,gr,ji);X(by,by,hn);X(hp,lr,lv);X(hq,p,ao);X(ht,hq,mc);L(ht,rf,ht);X(hp,hp,ht);X(ht,gr,aw);X(hp,hp,ht);X(hv,lo,lu);X(hp,hp,hv);X(hw,nu,lp);X(hy,hq,pt);L(hy,rf,hy);X(hw,hw,hy);X(hw,hw,ht);X(hw,hw,oa);X(hy,ol,mx);X(hz,p,cw);X(ib,hz,qh);K(ib,rg,ib);X(hy,hy,ib);X(ib,gr,dc);X(hy,hy,ib);X(dn,hy,dn);X(hy,nk,nm);X(ie,hz,nr);K(ie,rg,ie);X(hy,hy,ie);X(hy,hy,ib);X(ie,nj,nl);X(hy,hy,ie);X(bg,bg,fy);X(fy,gm,fz);L(fy,rc,fy);X(bg,bg,fy);X(bg,bg,gr);X(aq,aq,qx);X(bg,bg,aq);X(fy,pg,ph);X(ig,gm,ma);L(ig,re,ig);X(fy,fy,ig);X(fy,fy,pp);X(fy,fy,hn);X(ig,ob,lq);X(ih,hq,pn);A(ih,rf,ih);X(ig,ig,ih);X(ig,ig,ht);X(bz,ig,bz);X(ig,mj,ml);X(ih,hq,mq);A(ih,rf,ih);X(ig,ig,ih);X(ig,ig,ht);\
X(ih,mi,mk);X(ig,ig,ih);X(ii,my,na);X(ij,hz,kw);R(ij,rg,ij);X(ii,ii,ij);X(ii,ii,ib);X(ij,mv,mz);X(ii,ii,ij);X(im,of,mw);X(ir,hz,od);R(ir,rg,ir);X(im,im,ir);X(im,im,ib);X(im,im,oj);X(ir,qn,qq);X(is,gm,qu);A(is,rc,is);X(ir,ir,is);X(ir,ir,gr);X(an,an,qp);X(ir,ir,an);X(is,jj,jk);X(it,gm,jc);R(it,ge,it);X(is,is,it);X(is,is,jr);X(is,is,hn);X(bl,bf,bl);X(it,hq,ku);K(it,bs,it);X(bl,bl,it);X(bl,bl,ht);X(bl,bl,ci);X(ci,cl,cn);X(cl,hq,cs);K(cl,bs,cl);X(ci,ci,cl);X(ci,ci,ht);X(cl,ck,cm);X(ci,ci,cl);X(cm,df,di);X(cn,hz,dr);L(cn,br,cn);X(cm,cm,cn);X(cm,cm,ib);X(cn,da,dg);X(cm,cm,cn);X(cs,dx,dy);X(df,hz,kv);L(df,br,df);X(cs,cs,df);X(cs,cs,ib);X(cs,cs,ed);X(df,fq,fx);X(dg,gm,gd);K(dg,fv,dg);X(df,df,dg);X(df,df,gr);X(dg,fm,fs);X(df,df,dg);X(bi,bi,jw);X(di,gm,ka);K(di,ge,di);\
X(bi,bi,di);X(bi,bi,hn);X(ar,ju,ar);X(bi,bi,ar);X(bk,eh,bk);X(di,hq,kx);R(di,bs,di);X(bk,bk,di);X(bk,bk,ht);X(bk,bk,en);X(bj,bj,er);X(di,hq,et);R(bs,bs,di);X(bj,bj,bs);X(bj,bj,ht);X(as,ep,as);X(bj,bj,as);X(bs,ew,de);X(de,hz,la);A(de,br,de);X(bs,bs,de);X(bs,bs,ib);X(bs,bs,fc);X(dd,dd,fg);X(de,hz,fi);A(br,br,de);X(br,dd,br);X(br,br,ib);X(cy,fe,cy);X(br,br,cy);X(dd,gm,gq);R(dd,fv,dd);X(dd,gi,dd);X(dd,dd,gr);X(dd,dd,gp);X(dd,dd,gk);X(de,ao,mc);X(di,ao,pt);X(dr,cw,qh);X(dy,cw,nr);X(ed,ao,pn);X(ao,ao,mq);X(en,cw,kw);X(cw,cw,od);X(er,ag,fz);X(et,ag,qu);X(fc,ag,kf);X(fg,ag,hk);X(fi,ag,ow);X(fm,ag,iq);X(fq,ag,ot);X(ag,ag,ma);E(fi,b,fi);X(fi,fi,ov);X(ae,bx,ae);X(bx,ic,ae);X(fi,fi,bx);E(fm,b,fm);X(bx,fm,bx);X(bx,bx,pc);E(fm,b,fq);X(fm,fm,pe);X(fq,jh,ae);X(fm,fm,fq);\
E(de,b,de);X(de,de,md);X(av,av,ae);X(de,de,av);V(di,b,di);X(di,di,av);X(di,di,nz);V(dr,b,dr);X(db,db,ae);X(dr,dr,db);X(dr,dr,lt);E(dy,b,dy);X(dy,dy,db);X(dy,dy,ns);V(fc,b,fc);X(fc,fc,qf);X(fs,gx,ae);X(fc,fc,fs);V(er,b,er);X(ae,fn,ae);X(er,er,ae);X(er,er,lx);E(ag,b,ag);X(ag,ag,po);X(ag,ag,fq);V(ed,b,ed);X(ed,ed,av);X(ed,ed,oe);E(ao,b,ao);X(ao,ao,av);X(ao,ao,mr);E(av,b,en);X(av,av,nh);X(av,av,db);V(cw,b,cw);X(cw,cw,db);X(cw,cw,oh);V(db,b,fg);X(db,db,ql);X(db,db,fs);V(en,b,et);X(en,en,qt);X(ae,en,ae);X(en,f,g);X(et,os,en);X(fg,ik,en);X(fn,il,en);X(fq,iu,en);X(fs,pj,en);X(ay,ay,en);X(eg,eg,en);X(bd,bd,en);X(fv,ly,en);X(fx,mn,en);X(be,be,en);X(co,co,en);X(fz,nc,en);X(gd,nn,en);X(dk,dk,en);X(dw,dw,en);X(az,az,en);X(ge,lw,en);X(cp,cp,en);X(ba,ba,en);\
X(dj,dj,en);X(gi,nb,en);X(dv,dv,en);X(dl,dl,en);X(gm,qa,en);X(gp,ha,en);X(gq,hb,en);X(gr,hr,en);X(gx,mm,en);X(fo,fo,en);X(gh,gh,en);X(en,fp,en);X(fp,px,pw);X(ax,bw,ax);X(bw,ax,gy);X(fp,fp,bw);X(gy,bw,hf);X(gu,bw,gu);X(bw,bw,gs);X(gs,ax,id);X(ha,gs,hc);X(hb,gs,hh);X(hc,gs,hm);X(gs,gs,gz);X(gz,pr,jo);X(hf,ax,ji);X(gz,gz,hf);X(aw,ax,aw);X(hh,aw,hv);X(hk,nu,jz);X(hk,hk,aw);X(dh,ol,dh);X(dc,ax,dc);X(dh,dh,dc);X(hm,dc,ie);X(aq,ax,aq);X(hn,pg,pf);X(hn,hn,hf);X(bt,ob,bt);X(bt,bt,aw);X(hq,aw,ih);X(hr,dc,ij);X(ht,of,mt);X(ht,ht,dc);X(an,ax,an);X(bc,jj,bc);X(bc,bc,hf);X(bq,bf,bq);X(bq,bq,aw);X(cl,aw,cl);X(cn,dc,cn);X(ea,dx,ea);X(ea,ea,dc);X(dg,ax,dg);X(ar,hf,ar);X(at,eh,at);X(at,at,aw);X(as,aw,as);X(aw,ew,cz);X(aw,aw,dc);X(cy,dc,cy);X(ax,ax,gg);X(ax,ax,gk);H(cz,qj,gm);\
X(au,g,au);X(dc,x,au);X(cz,cz,dc);D(ad,ad,gp);X(ad,ad,dc);H(gg,ln,gq);X(gg,gg,dc);D(gk,lm,gr);X(dc,gk,dc);D(et,ou,et);X(gk,hx,au);X(et,et,gk);H(fg,in,fg);X(fg,fg,gk);D(fn,io,fn);X(fn,fn,gk);H(fq,iw,fq);X(fq,fq,gk);D(ca,ca,fs);X(fs,jf,au);X(ca,ca,fs);H(ay,jm,ay);X(ay,ay,fs);D(eg,jv,eg);X(eg,eg,fs);H(bd,jb,bd);X(bd,bd,fs);D(fs,kp,fv);X(ai,ai,au);X(fs,fs,ai);H(fv,lb,fx);X(fv,fv,ai);D(be,ld,be);X(be,be,ai);H(co,lc,co);X(co,co,ai);H(az,ky,az);X(az,az,ai);D(fx,og,ge);X(fx,fx,ai);H(cp,le,cp);X(cp,cp,ai);D(ba,li,ba);X(ai,ba,ai);D(ba,pq,fz);X(ah,ah,au);X(ba,ba,ah);H(fz,ng,gd);X(fz,fz,ah);D(dk,lj,dk);X(dk,dk,ah);H(dw,lh,dw);X(dw,dw,ah);H(dj,gl,dj);X(dj,dj,ah);D(gd,kz,gi);X(gd,gd,ah);H(dv,lf,dv);X(dv,dv,ah);D(dl,lg,dl);X(ah,dl,ah);H(dl,pu,gx);X(dl,dl,au);D(fo,fw,fo);\
X(fo,fo,au);H(fw,gc,gh);X(fw,fw,au);D(en,ft,en);X(au,en,au);X(en,u,on);L(en,ha,en);X(en,u,en);X(ft,u,oz);R(ft,hb,ft);X(ft,u,ft);X(gc,u,ia);L(gc,hc,gc);X(gc,u,gc);X(ge,u,iv);R(ge,gs,ge);X(ge,u,ge);X(gh,u,pg);A(gh,hn,gh);X(gh,u,gh);X(gi,u,pr);K(gi,gz,gi);X(gi,u,gi);X(gk,u,ju);A(ar,ar,gk);X(ar,u,ar);X(gk,u,jj);K(bc,bc,gk);X(bc,u,bc);X(gk,u,lo);A(gk,hh,gk);X(gk,u,gk);X(gl,u,mi);K(gl,hq,gl);X(gl,u,gl);X(bf,u,bf);A(bf,bq,bf);X(bf,u,bf);X(bq,u,ep);K(as,as,bq);X(as,u,as);X(bq,u,mv);L(bq,hr,bq);X(bq,u,bq);X(ep,u,nj);R(ep,hm,ep);X(ep,u,ep);X(ew,u,ew);L(aw,aw,ew);X(aw,u,aw);X(dx,u,dx);R(dx,ea,dx);X(dx,u,dx);X(ea,u,nu);A(ea,hk,ea);X(ea,u,ea);X(ew,u,ob);K(bt,bt,ew);X(bt,u,bt);X(ck,u,ck);A(ck,cl,ck);X(ck,u,ck);X(cl,u,eh);K(at,at,cl);\
X(at,u,at);X(cl,u,of);L(cl,ht,cl);X(cl,u,cl);X(eh,u,ol);R(dh,dh,eh);X(dh,u,dh);X(eh,u,fe);L(cy,cy,eh);X(cy,u,cy);X(da,u,da);R(cn,cn,da);X(cn,u,cn);X(da,u,px);L(da,fp,da);X(da,u,da);X(eh,u,qi);R(eh,gy,eh);X(eh,u,eh);X(ew,u,gv);L(ew,gu,ew);X(ew,u,ew);X(fe,u,ho);R(bw,bw,fe);X(bw,u,bw);X(fe,u,qo);A(an,an,fe);X(an,u,an);X(fe,u,qw);K(aq,aq,fe);X(aq,u,aq);X(fe,u,gj);A(ax,ax,fe);X(ax,u,ax);X(fe,u,fr);K(dg,dg,fe);X(dg,u,dg);S(fe,gt,fi);U(fe,fe,go);O(et,fe,et);O(et,et,kr);U(et,et,oq);O(et,et,ox);O(en,et,en);J(di,hw,di);U(di,di,nx);Q(az,di,az);O(az,az,ny);U(az,az,nw);Q(az,az,nv);Q(az,az,ea);J(de,hp,de);U(de,de,qz);Q(de,de,fs);O(de,de,lz);S(de,de,mb);Q(de,de,me);O(de,de,gk);S(di,gf,fc);U(di,di,qd);O(cz,di,cz);O(cz,cz,qe);U(cz,cz,qc);Q(cz,cz,qb);\
Q(cz,cz,da);S(ag,fy,ag);S(ag,ag,pm);Q(ag,ag,ca);O(ag,ag,kt);S(ag,ag,pl);Q(ag,ag,pk);O(ag,ag,gh);J(ca,im,cw);S(ca,ca,oi);O(ca,ca,dj);O(ca,ca,kg);S(ca,ca,ne);O(ca,ca,ok);Q(ca,ca,cl);J(av,ii,av);S(av,av,rh);O(av,av,ba);O(av,av,nd);U(av,av,nf);O(av,av,ni);O(av,av,bq);S(ae,ir,ae);S(ae,ae,rk);Q(ae,ae,dl);O(ae,ae,cb);S(ae,ae,qm);O(ae,ae,qv);Q(ae,ae,an);T(an,hi,ip);U(an,an,ke);O(an,an,fn);Q(an,an,hs);S(an,an,bp);O(an,an,ex);O(an,an,gc);U(ba,ci,ct);U(ba,ba,kk);Q(ba,ba,cp);Q(ba,ba,cq);S(ba,ba,cr);Q(ba,ba,cv);Q(ba,ba,ck);U(bl,bl,ch);U(bl,bl,bu);Q(be,bl,be);Q(be,be,ce);U(be,be,bm);Q(be,be,cj);O(be,be,bf);T(bf,gw,hj);U(bf,bf,kn);O(bf,bf,gg);Q(bf,bf,hd);S(bf,bf,ei);Q(bf,bf,dq);Q(bf,bf,ew);T(bi,bi,jy);S(bi,bi,ki);Q(bi,bi,eg);Q(bi,bi,jx);U(bb,bi,bb);Q(bb,bb,ff);O(ar,bb,ar);\
U(bb,br,fj);S(bb,bb,kl);O(bb,bb,dv);Q(bb,bb,fh);U(bb,bb,cu);O(bb,bb,cx);Q(bb,bb,cy);U(bi,bs,fb);S(bi,bi,ez);O(bi,bi,dk);Q(bi,bi,fa);S(bi,bi,eq);O(bi,bi,fd);O(aw,bi,aw);T(aa,dd,aa);S(aa,aa,gn);Q(aa,aa,fw);Q(aa,aa,cc);U(aa,aa,ev);O(aa,aa,fl);Q(aa,aa,ax);S(ax,hg,bx);S(ax,ax,oy);O(ax,ax,fg);Q(ax,ax,ks);S(ax,ax,mh);Q(ax,ax,pd);O(ax,ax,ft);J(bi,bz,ed);S(bi,bi,bv);Q(bi,bi,fx);Q(bi,bi,js);S(bi,bi,lk);O(bi,bi,oc);Q(bi,bi,bt);J(ao,ig,ao);S(ao,ao,rb);Q(ao,ao,fv);Q(ao,ao,mo);U(ao,ao,mp);O(ao,ao,ms);O(ao,ao,gl);S(bl,he,db);S(bl,bl,rj);O(ad,bl,ad);Q(ad,ad,kq);S(ad,ad,pv);O(ad,ad,qk);Q(ad,ad,eh);S(bl,by,fm);U(ab,bl,ab);Q(ab,ab,ay);Q(ab,ab,pb);U(ab,ab,cg);O(ab,ab,ps);O(ab,ab,gi);J(ay,dn,dr);U(ay,ay,bh);O(ay,ay,gd);Q(ay,ay,om);U(al,ay,al);Q(al,al,ll);Q(al,al,dh);J(ay,hy,dy);\
U(ay,ay,ri);O(ay,ay,fz);Q(ay,ay,no);S(ay,ay,nq);Q(ay,ay,nt);O(ay,ay,ep);S(bg,bg,er);U(bg,bg,bn);Q(bg,bg,fo);Q(bg,bg,ls);U(bg,bg,fu);Q(bg,bg,qy);Q(aq,bg,aq);T(bg,ga,ja);S(bg,bg,kh);O(bg,bg,fq);O(bg,bg,iz);U(bg,bg,dt);Q(bg,bg,ey);O(bg,bg,ge);U(bh,bk,em);S(bh,bh,ek);Q(ai,bh,ai);O(ai,ai,el);U(af,ai,af);O(af,af,eo);Q(af,af,at);U(ai,bj,eu);S(ai,ai,kj);Q(ai,ai,co);O(ai,ai,es);S(ai,ai,cf);O(ai,ai,ap);O(ai,ai,as);T(ap,du,hu);S(ap,ap,ko);O(ap,ap,dc);O(ap,ap,hl);U(ap,ap,ej);O(ak,ap,ak);Q(ak,ak,bw);T(ap,is,jq);U(ap,ap,jn);Q(ap,ap,bd);O(ap,ap,jp);S(ap,ap,ee);O(ap,ap,fk);O(ap,ap,bc);U(as,cm,ds);U(as,as,km);O(ah,as,ah);O(ah,ah,dm);S(ah,ah,am);Q(ah,ah,bo);Q(ah,ah,cn);U(am,cs,ec);U(am,am,eb);O(am,am,dw);O(am,am,dz);U(am,am,dp);Q(am,am,ef);O(am,am,dx);T(as,df,gb);U(as,as,kc);\
Q(as,as,au);O(as,as,cd);S(ac,as,ac);Q(ac,ac,aj);Q(ac,ac,dg);M(aj,en,ax);M(as,az,bi);M(ao,de,ao);M(ad,cz,ad);M(ab,ag,ab);M(ag,ca,al);M(al,av,ay);M(ae,ae,aq);M(an,an,bg);M(af,ba,af);M(ai,be,ai);M(ak,bf,ak);M(ap,ar,ap);M(ah,bb,ah);M(am,aw,am);M(aa,aa,ac);O(ac,aj,as);O(aq,ao,ad);O(ar,ab,ag);O(at,al,ae);O(au,an,af);O(av,ai,ak);O(aw,ap,ah);O(ax,am,aa);O(ac,ac,aq);O(aq,ar,at);O(ar,au,av);O(at,aw,ax);O(ac,ac,aq);O(aq,ar,at);O(ac,ac,aq);\
 (void)0
#define C A
#define D A
#define E A
#define F K
#define G K
#define H L
#define I L
#define J M
#define S O
#define T P
#define U Q
#define V R
#define W R
#define Y R
NOINLINE void s15_filter_256_p0(u32 f0){S15_SUB25(0);S15_CORE_B0;
 S15_ANY=va(ad,BP_VAL);S15_M0=ag;S15_M1=ah;S15_M2=an;S15_M3=ac;S15_M4=aj;S15_M5=af;S15_M6=al;S15_M7=ai;S15_M8=ao;S15_M9=ap;S15_M10=aq;S15_M11=ab;S15_M12=ak;S15_M13=am;S15_M14=ae;S15_M15=aa;
}
NOINLINE void s15_filter_256_p1(u32 f0){S15_SUB25(1);S15_CORE_B1;
 S15_ANY=va(ac,BP_VAL);S15_M0=aj;S15_M1=as;S15_M2=ao;S15_M3=ad;S15_M4=ab;S15_M5=ag;S15_M6=al;S15_M7=ae;S15_M8=an;S15_M9=af;S15_M10=ai;S15_M11=ak;S15_M12=ap;S15_M13=ah;S15_M14=am;S15_M15=aa;
}
#undef C
#define C K
#undef D
#define D L
#undef E
#define E R
#undef F
#define F A
#undef G
#define G R
#undef H
#define H A
#undef I
#define I R
#undef J
#define J P
#undef S
#define S Q
#undef T
#define T M
#undef U
#define U O
#undef V
#define V A
#undef W
#define W K
#undef Y
#define Y L
NOINLINE void s15_filter_256_p2(u32 f0){S15_SUB25(2);S15_CORE_B0;
 S15_ANY=va(ad,BP_VAL);S15_M0=ag;S15_M1=ah;S15_M2=an;S15_M3=ac;S15_M4=aj;S15_M5=af;S15_M6=al;S15_M7=ai;S15_M8=ao;S15_M9=ap;S15_M10=aq;S15_M11=ab;S15_M12=ak;S15_M13=am;S15_M14=ae;S15_M15=aa;
}
NOINLINE void s15_filter_256_p3(u32 f0){S15_SUB25(3);S15_CORE_B1;
 S15_ANY=va(ac,BP_VAL);S15_M0=aj;S15_M1=as;S15_M2=ao;S15_M3=ad;S15_M4=ab;S15_M5=ag;S15_M6=al;S15_M7=ae;S15_M8=an;S15_M9=af;S15_M10=ai;S15_M11=ak;S15_M12=ap;S15_M13=ah;S15_M14=am;S15_M15=aa;
}
#undef X
#undef N
#undef A
#undef L
#undef R
#undef K
#undef O
#undef P
#undef Q
#undef M
#undef C
#undef D
#undef E
#undef F
#undef G
#undef H
#undef I
#undef J
#undef S
#undef T
#undef U
#undef V
#undef W
#undef Y
typedef struct{u32 c0,c1;u1 ok0,ok1;}ru4_hit_t;
ALWAYS_INLINE u1 get_cv_done(u8 tag){
 u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);
 return select1(b2,select1(b1,select1(b0,CV_SLOT_7.done,CV_SLOT_6.done),select1(b0,CV_SLOT_5.done,CV_SLOT_4.done)),select1(b1,select1(b0,CV_SLOT_3.done,CV_SLOT_2.done),select1(b0,CV_SLOT_1.done,CV_SLOT_0.done)));
}
ALWAYS_INLINE void set_cv_done(u8 tag){
 CV_SLOT_0.done=o1(CV_SLOT_0.done,(u1)(tag==0u));CV_SLOT_1.done=o1(CV_SLOT_1.done,(u1)(tag==1u));
 CV_SLOT_2.done=o1(CV_SLOT_2.done,(u1)(tag==2u));CV_SLOT_3.done=o1(CV_SLOT_3.done,(u1)(tag==3u));
 CV_SLOT_4.done=o1(CV_SLOT_4.done,(u1)(tag==4u));CV_SLOT_5.done=o1(CV_SLOT_5.done,(u1)(tag==5u));
 CV_SLOT_6.done=o1(CV_SLOT_6.done,(u1)(tag==6u));CV_SLOT_7.done=o1(CV_SLOT_7.done,(u1)(tag==7u));
}
#define SEL8_32(f) select32(b2,select32(b1,select32(b0,CV_SLOT_7.f,CV_SLOT_6.f),select32(b0,CV_SLOT_5.f,CV_SLOT_4.f)),select32(b1,select32(b0,CV_SLOT_3.f,CV_SLOT_2.f),select32(b0,CV_SLOT_1.f,CV_SLOT_0.f)))
#define SEL8_B0_32(f) select32(b2,select32(b1,select32(b0,CV_B0_7.f,CV_B0_6.f),select32(b0,CV_B0_5.f,CV_B0_4.f)),select32(b1,select32(b0,CV_B0_3.f,CV_B0_2.f),select32(b0,CV_B0_1.f,CV_B0_0.f)))
#define SEL8_B0_64(f) select64(b2,select64(b1,select64(b0,CV_B0_7.f,CV_B0_6.f),select64(b0,CV_B0_5.f,CV_B0_4.f)),select64(b1,select64(b0,CV_B0_3.f,CV_B0_2.f),select64(b0,CV_B0_1.f,CV_B0_0.f)))
ALWAYS_INLINE void load_cv_slot(u8 tag){
 u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);
 CV_CUR.cv0=SEL8_32(cv0);CV_CUR.cv1=SEL8_32(cv1);CV_CUR.cv2=SEL8_32(cv2);
 CV_CUR.cv4=SEL8_32(cv4);CV_CUR.cv5=SEL8_32(cv5);CV_CUR.ce0=SEL8_32(ce0);
 CV_CUR.ch0=SEL8_32(ch0);CV_CUR.c9=SEL8_32(c9);CV_CUR.cx0=SEL8_32(cx0);
}
ALWAYS_INLINE void load_cv_b0(u8 tag){
 u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);
 CV_B0_CUR.b0_lo.w0=SEL8_B0_64(b0_lo.w0);CV_B0_CUR.b0_lo.w1=SEL8_B0_64(b0_lo.w1);
 CV_B0_CUR.b0_lo.w2=SEL8_B0_64(b0_lo.w2);CV_B0_CUR.b0_lo.w3=SEL8_B0_64(b0_lo.w3);
 CV_B0_CUR.b0_hi.w0=SEL8_B0_64(b0_hi.w0);CV_B0_CUR.b0_hi.w1=SEL8_B0_64(b0_hi.w1);
 CV_B0_CUR.b0_hi.w2=SEL8_B0_64(b0_hi.w2);CV_B0_CUR.b0_hi.w3=SEL8_B0_64(b0_hi.w3);
 CV_B0_CUR.cv3=SEL8_B0_32(cv3);CV_B0_CUR.cv6=SEL8_B0_32(cv6);CV_B0_CUR.cv7=SEL8_B0_32(cv7);
}
ALWAYS_INLINE u32 pat_wire_p(u16 idx11,u8 plane){
 return ((u32)plane << 30u)
 | 0x3ffc0e07u
 | (((u32)(idx11 >> 8) & 7u) << 3)
 | (((u32)idx11 & 7u) << 6)
 | (((u32)(idx11 >> 3) & 0x1fu) << 13);
}
#define DO4(M) do { M(0); M(1); M(2); M(3); } while (0)
#define DO4_D(M) M(0); M(1); M(2); M(3)
#define SC_HA4_U(sc, bit) do { \
 if (sc){\
 S2P_u##bit##_0=vxn(CUR_B0_A##bit,ct0);ct0=u256_dm_or(CUR_B0_A##bit,ct0);\
 S2P_u##bit##_1=vxn(CUR_B1_A##bit,ct1);ct1=u256_dm_or(CUR_B1_A##bit,ct1);\
 S2P_u##bit##_2=vxn(CUR_B2_A##bit,ct2);ct2=u256_dm_or(CUR_B2_A##bit,ct2);\
 S2P_u##bit##_3=vxn(CUR_B3_A##bit,ct3);ct3=u256_dm_or(CUR_B3_A##bit,ct3);\
 }else{\
 S2P_u##bit##_0=vx(CUR_B0_A##bit,ct0);ct0=va(CUR_B0_A##bit,ct0);\
 S2P_u##bit##_1=vx(CUR_B1_A##bit,ct1);ct1=va(CUR_B1_A##bit,ct1);\
 S2P_u##bit##_2=vx(CUR_B2_A##bit,ct2);ct2=va(CUR_B2_A##bit,ct2);\
 S2P_u##bit##_3=vx(CUR_B3_A##bit,ct3);ct3=va(CUR_B3_A##bit,ct3);\
 }\
}while (0)
#define SC_HA4_Z(sc, bit) do { \
 if (sc){\
 S2P_z##bit##_0=vxn(CUR_B0_D##bit,cds0);cds0=u256_dm_or(CUR_B0_D##bit,cds0);\
 S2P_z##bit##_1=vxn(CUR_B1_D##bit,cds1);cds1=u256_dm_or(CUR_B1_D##bit,cds1);\
 S2P_z##bit##_2=vxn(CUR_B2_D##bit,cds2);cds2=u256_dm_or(CUR_B2_D##bit,cds2);\
 S2P_z##bit##_3=vxn(CUR_B3_D##bit,cds3);cds3=u256_dm_or(CUR_B3_D##bit,cds3);\
 }else{\
 S2P_z##bit##_0=vx(CUR_B0_D##bit,cds0);cds0=va(CUR_B0_D##bit,cds0);\
 S2P_z##bit##_1=vx(CUR_B1_D##bit,cds1);cds1=va(CUR_B1_D##bit,cds1);\
 S2P_z##bit##_2=vx(CUR_B2_D##bit,cds2);cds2=va(CUR_B2_D##bit,cds2);\
 S2P_z##bit##_3=vx(CUR_B3_D##bit,cds3);cds3=va(CUR_B3_D##bit,cds3);\
 }\
}while (0)
NOINLINE void s2_prefix_4blk(u32 C_w2,u32 const2){
 u256_t ct0=vz(),ct1=vz(),ct2=vz(),ct3=vz();
 if (C_w2 & 1u){
 S2P_u0_0=vn(CUR_B0_A0);ct0=CUR_B0_A0;S2P_u0_1=vn(CUR_B1_A0);ct1=CUR_B1_A0;
 S2P_u0_2=vn(CUR_B2_A0);ct2=CUR_B2_A0;S2P_u0_3=vn(CUR_B3_A0);ct3=CUR_B3_A0;
 }else{
 S2P_u0_0=CUR_B0_A0;S2P_u0_1=CUR_B1_A0;S2P_u0_2=CUR_B2_A0;S2P_u0_3=CUR_B3_A0;
 }
 SC_HA4_U((u1)((C_w2>>1)&1u),1);SC_HA4_U((u1)((C_w2>>2)&1u),2);
 SC_HA4_U((u1)((C_w2>>3)&1u),3);SC_HA4_U((u1)((C_w2>>4)&1u),4);
 SC_HA4_U((u1)((C_w2>>5)&1u),5);SC_HA4_U((u1)((C_w2>>6)&1u),6);
 SC_HA4_U((u1)((C_w2>>7)&1u),7);SC_HA4_U((u1)((C_w2>>8)&1u),8);
 SC_HA4_U((u1)((C_w2>>9)&1u),9);SC_HA4_U((u1)((C_w2>>10)&1u),10);
 u16 SC=add16((u16)(C_w2 & 0x7ffu),(u16)(const2 & 0x7ffu));
 u256_t cds0=vz(),cds1=vz(),cds2=vz(),cds3=vz();
 if (SC & 1u){
 S2P_z0_0=CUR_B0_A0;cds0=vn(CUR_B0_A0);S2P_z0_1=CUR_B1_A0;cds1=vn(CUR_B1_A0);
 S2P_z0_2=CUR_B2_A0;cds2=vn(CUR_B2_A0);S2P_z0_3=CUR_B3_A0;cds3=vn(CUR_B3_A0);
 }else{
 S2P_z0_0=vn(CUR_B0_A0);S2P_z0_1=vn(CUR_B1_A0);
 S2P_z0_2=vn(CUR_B2_A0);S2P_z0_3=vn(CUR_B3_A0);
 }
 SC_HA4_Z((u1)((SC>>1)&1u),1);SC_HA4_Z((u1)((SC>>2)&1u),2);
 SC_HA4_Z((u1)((SC>>3)&1u),3);SC_HA4_Z((u1)((SC>>4)&1u),4);
 SC_HA4_Z((u1)((SC>>5)&1u),5);SC_HA4_Z((u1)((SC>>6)&1u),6);
 SC_HA4_Z((u1)((SC>>7)&1u),7);SC_HA4_Z((u1)((SC>>8)&1u),8);
 SC_HA4_Z((u1)((SC>>9)&1u),9);SC_HA4_Z((u1)((SC>>10)&1u),10);
 u256_t ncu0=vn(ct0),gd0=va(CUR_B0_D11,cds0),td0=vx(CUR_B0_D11,cds0);
 u256_t ncu1=vn(ct1),gd1=va(CUR_B1_D11,cds1),td1=vx(CUR_B1_D11,cds1);
 u256_t ncu2=vn(ct2),gd2=va(CUR_B2_D11,cds2),td2=vx(CUR_B2_D11,cds2);
 u256_t ncu3=vn(ct3),gd3=va(CUR_B3_D11,cds3),td3=vx(CUR_B3_D11,cds3);
 if ((SC >> 11) & 1u){
 S2P_p_0=u256_dm_or(u256_dm_or(CUR_B0_D11,cds0),ncu0);S2P_q_0=vo(gd0,va(td0,ncu0));
 S2P_p_1=u256_dm_or(u256_dm_or(CUR_B1_D11,cds1),ncu1);S2P_q_1=vo(gd1,va(td1,ncu1));
 S2P_p_2=u256_dm_or(u256_dm_or(CUR_B2_D11,cds2),ncu2);S2P_q_2=vo(gd2,va(td2,ncu2));
 S2P_p_3=u256_dm_or(u256_dm_or(CUR_B3_D11,cds3),ncu3);S2P_q_3=vo(gd3,va(td3,ncu3));
 }else{
 S2P_p_0=vo(gd0,va(td0,ncu0));S2P_q_0=va(gd0,ncu0);
 S2P_p_1=vo(gd1,va(td1,ncu1));S2P_q_1=va(gd1,ncu1);
 S2P_p_2=vo(gd2,va(td2,ncu2));S2P_q_2=va(gd2,ncu2);
 S2P_p_3=vo(gd3,va(td3,ncu3));S2P_q_3=va(gd3,ncu3);
 }
#define S2P_TAIL(B) \
 S2P_pq_##B=vx(S2P_p_##B,S2P_q_##B);\
 S2P_u18_##B=vx(vx(S2P_u3_##B,S2P_u7_##B),S2P_z0_##B);S2P_u19_##B=vx(vx(S2P_u4_##B,S2P_u8_##B),S2P_z1_##B);\
 S2P_u20_##B=vx(vx(S2P_u5_##B,S2P_u9_##B),S2P_z2_##B);S2P_u21_##B=vx(vx(S2P_u10_##B,S2P_u6_##B),S2P_z3_##B);\
 S2P_t74_##B=vx(S2P_u7_##B,S2P_z4_##B);S2P_t85_##B=vx(S2P_u8_##B,S2P_z5_##B);S2P_t96_##B=vx(S2P_u9_##B,S2P_z6_##B);\
 S2P_t74z8_##B=vx(S2P_t74_##B,S2P_z8_##B);S2P_t85z9_##B=vx(S2P_t85_##B,S2P_z9_##B);S2P_t96z10_##B=vx(S2P_t96_##B,S2P_z10_##B);\
 S2P_pu25_##B=vx(S2P_u10_##B,S2P_z7_##B);\
 S2P_pu15_##B=vx(S2P_t74z8_##B,S2P_u5_##B);\
 S2P_pu16_##B=vx(S2P_t85z9_##B,S2P_u6_##B);\
 S2P_pu17_##B=vx(S2P_t96z10_##B,S2P_u7_##B);\
 S2P_pu22_##B=vx(S2P_u1_##B,S2P_u18_##B);S2P_pu23_##B=vx(S2P_u19_##B,S2P_u2_##B);S2P_pu24_##B=vx(S2P_u20_##B,S2P_u3_##B);\
 S2P_P26_##B=vx(S2P_pu22_##B,S2P_t74z8_##B);S2P_P27_##B=vx(S2P_pu23_##B,S2P_t85z9_##B);S2P_P28_##B=vx(S2P_pu24_##B,S2P_t96z10_##B);\
 S2P_pc18_##B=vx(vx(vx(S2P_u18_##B,S2P_u21_##B),S2P_u4_##B),S2P_pu25_##B);\
 S2P_pz14_##B=vx(S2P_u0_##B,S2P_u21_##B);S2P_ps022_##B=vx(S2P_u8_##B,S2P_pu25_##B)
 DO4(S2P_TAIL);
}
ALWAYS_INLINE void mid_eda_sc_4blk(u32 r7){
 u256_t p18_0,p18_1,p18_2,p18_3,c18_0,c18_1,c18_2,c18_3,c19_0,c19_1,c19_2,c19_3,p19_0,p19_1,p19_2,p19_3,c20_0,c20_1,c20_2,c20_3,p20_0,p20_1,p20_2,p20_3,c21_0,c21_1,c21_2,c21_3,p21_0,p21_1,p21_2,p21_3,c22_0,c22_1,c22_2,c22_3;
#define M_R0_1(B) p18_##B=vn(S2P_u18_##B); c18_##B=vn(S2P_pc18_##B); c19_##B=u256_dm_or(S2P_u18_##B,c18_##B)
#define M_R0_0(B) p18_##B=S2P_u18_##B;           c18_##B=S2P_pc18_##B;           c19_##B=va(S2P_u18_##B,c18_##B)
#define M_R1_1(B) p19_##B=vn(S2P_u19_##B); c20_##B=u256_dm_or(S2P_u19_##B,c19_##B)
#define M_R1_0(B) p19_##B=S2P_u19_##B;           c20_##B=va(S2P_u19_##B,c19_##B)
#define M_R2_1(B) p20_##B=vn(S2P_u20_##B); c21_##B=u256_dm_or(S2P_u20_##B,c20_##B)
#define M_R2_0(B) p20_##B=S2P_u20_##B;           c21_##B=va(S2P_u20_##B,c20_##B)
#define M_R3_1(B) p21_##B=vn(S2P_u21_##B); c22_##B=u256_dm_or(S2P_u21_##B,c21_##B)
#define M_R3_0(B) p21_##B=S2P_u21_##B;           c22_##B=va(S2P_u21_##B,c21_##B)
 if (r7 & 1u){DO4(M_R0_1);}else{DO4(M_R0_0);}
 if ((r7>>1) & 1u){DO4(M_R1_1);}else{DO4(M_R1_0);}
 if ((r7>>2) & 1u){DO4(M_R2_1);}else{DO4(M_R2_0);}
 if ((r7>>3) & 1u){DO4(M_R3_1);}else{DO4(M_R3_0);}
#define M_FIN(B) \
 u256_t z19_##B=vx(c19_##B,p19_##B),z20_##B=vx(c20_##B,p20_##B),z21_##B=vx(c21_##B,p21_##B);\
 u256_t P20_##B=va(p18_##B,p19_##B),P21_##B=va(P20_##B,p20_##B),P22_##B=va(P21_##B,p21_##B);\
 S2M_c18_0_##B=c18_##B;S2M_z19_0_##B=z19_##B;S2M_z20_0_##B=z20_##B;S2M_z21_0_##B=z21_##B;S2M_c22_0_##B=c22_##B;\
 S2M_u15_0_##B=vx(S2P_pu15_##B,z19_##B);S2M_u16_0_##B=vx(S2P_pu16_##B,z20_##B);S2M_u17_0_##B=vx(S2P_pu17_##B,z21_##B);\
 S2M_z14_0_##B=vx(S2P_pz14_##B,S2M_u17_0_##B);S2M_p18_##B=p18_##B;S2M_P20_##B=P20_##B;S2M_P21_##B=P21_##B;S2M_P22_##B=P22_##B
 DO4(M_FIN);
}
#define FA256(a, b, c, s_o, co_o) do { \
 u256_t _p=vx((a),(b));(s_o)=vx((c),_p);\
 (co_o)=vo(va((a),(b)),va((c),_p));\
}while (0)
#define PICK_R4(idx, dl_b, r0_b) do { \
 if (dl_b){\
 if (r0_b){R##idx##_0=S2P_p_0;R##idx##_1=S2P_p_1;R##idx##_2=S2P_p_2;R##idx##_3=S2P_p_3;}\
 else{R##idx##_0=np_0;R##idx##_1=np_1;R##idx##_2=np_2;R##idx##_3=np_3;}\
 }else{\
 if (r0_b){R##idx##_0=z1;R##idx##_1=z1;R##idx##_2=z1;R##idx##_3=z1;}\
 else{R##idx##_0=z0;R##idx##_1=z0;R##idx##_2=z0;R##idx##_3=z0;}\
 }\
}while (0)
NOINLINE void eval_stage2_2s_slow_half_4blk(u32 r0h,u32 dlh,u1 is_hi){
 u256_t np_0=vn(S2P_p_0),np_1=vn(S2P_p_1),np_2=vn(S2P_p_2),np_3=vn(S2P_p_3);
 u256_t z0=vz(),z1=v1();
 u256_t R0_0,R0_1,R0_2,R0_3,R1_0,R1_1,R1_2,R1_3,R2_0,R2_1,R2_2,R2_3,R3_0,R3_1,R3_2,R3_3,R4_0,R4_1,R4_2,R4_3,R5_0,R5_1,R5_2,R5_3,R6_0,R6_1,R6_2,R6_3,R7_0,R7_1,R7_2,R7_3,R8_0,R8_1,R8_2,R8_3,R9_0,R9_1,R9_2,R9_3,R10_0,R10_1,R10_2,R10_3,R11_0,R11_1,R11_2,R11_3,R12_0,R12_1,R12_2,R12_3,R13_0,R13_1,R13_2,R13_3,R14_0,R14_1,R14_2,R14_3,R15_0,R15_1,R15_2,R15_3,R16_0,R16_1,R16_2,R16_3,R17_0,R17_1,R17_2,R17_3;
 u256_t R18_0,R18_1,R18_2,R18_3;
 if (r0h & 1u){R0_0=S2P_p_0;R0_1=S2P_p_1;R0_2=S2P_p_2;R0_3=S2P_p_3;}else{R0_0=np_0;R0_1=np_1;R0_2=np_2;R0_3=np_3;}
 PICK_R4(1,(dlh>>1)&1u,(r0h>>1)&1u);PICK_R4(2,(dlh>>2)&1u,(r0h>>2)&1u);PICK_R4(3,(dlh>>3)&1u,(r0h>>3)&1u);PICK_R4(4,(dlh>>4)&1u,(r0h>>4)&1u);PICK_R4(5,(dlh>>5)&1u,(r0h>>5)&1u);PICK_R4(6,(dlh>>6)&1u,(r0h>>6)&1u);PICK_R4(7,(dlh>>7)&1u,(r0h>>7)&1u);PICK_R4(8,(dlh>>8)&1u,(r0h>>8)&1u);PICK_R4(9,(dlh>>9)&1u,(r0h>>9)&1u);PICK_R4(10,(dlh>>10)&1u,(r0h>>10)&1u);
 PICK_R4(11,(dlh>>11)&1u,(r0h>>11)&1u);PICK_R4(12,(dlh>>12)&1u,(r0h>>12)&1u);PICK_R4(13,(dlh>>13)&1u,(r0h>>13)&1u);PICK_R4(14,(dlh>>14)&1u,(r0h>>14)&1u);PICK_R4(15,(dlh>>15)&1u,(r0h>>15)&1u);PICK_R4(16,(dlh>>16)&1u,(r0h>>16)&1u);PICK_R4(17,(dlh>>17)&1u,(r0h>>17)&1u);PICK_R4(18,(dlh>>18)&1u,(r0h>>18)&1u);
#define SLW_BLK(B) \
 u256_t g18_##B=va(R7_##B,S2P_u18_##B),p18_##B=vx(R7_##B,S2P_u18_##B),g19_##B=va(R8_##B,S2P_u19_##B),p19_##B=vx(R8_##B,S2P_u19_##B);\
 u256_t g20_##B=va(R9_##B,S2P_u20_##B),p20_##B=vx(R9_##B,S2P_u20_##B),g21_##B=va(R10_##B,S2P_u21_##B),p21_##B=vx(R10_##B,S2P_u21_##B);\
 u256_t c18_0_##B=vx(S2P_pc18_##B,R7_##B),c19_0_##B=vo(g18_##B,va(c18_0_##B,p18_##B)),z19_0_##B=vx(c19_0_##B,p19_##B);\
 u256_t c20_0_##B=vo(g19_##B,va(c19_0_##B,p19_##B)),z20_0_##B=vx(c20_0_##B,p20_##B);\
 u256_t c21_0_##B=vo(g20_##B,va(c20_0_##B,p20_##B)),z21_0_##B=vx(c21_0_##B,p21_##B),c22_0_##B=vo(g21_##B,va(c21_0_##B,p21_##B));\
 u256_t P20_##B=va(p18_##B,p19_##B),P21_##B=va(P20_##B,p20_##B),P22_##B=va(P21_##B,p21_##B);\
 u256_t u15_0_##B=vx(S2P_pu15_##B,z19_0_##B),u16_0_##B=vx(S2P_pu16_##B,z20_0_##B),u17_0_##B=vx(S2P_pu17_##B,z21_0_##B),mz14_##B=vx(S2P_pz14_##B,u17_0_##B);\
 u256_t ho0_##B=z0,ho1_##B=z0
 DO4_D(SLW_BLK);
 for (int u14=0;u14 < 2;u14++){
#define SLW_D(B) u256_t c18_##B,z19_##B,z20_##B,z21_##B,c22_##B,u15_##B,u16_##B,u17_##B,c14_##B,c15_##B,u25_##B,u18s_##B,ps022s_##B,u3s_##B; u256_t c14_0_##B = vx(R3_##B, mz14_##B)
#define SLW_1(B) c18_##B=vn(c18_0_##B); z19_##B=vx(z19_0_##B,p18_##B); z20_##B=vx(z20_0_##B,P20_##B); z21_##B=vx(z21_0_##B,P21_##B); c22_##B=vx(c22_0_##B,P22_##B); u15_##B=vx(u15_0_##B,p18_##B); u16_##B=vx(u16_0_##B,P20_##B); u17_##B=vx(u17_0_##B,P21_##B); c14_##B=vxn(c14_0_##B,P21_##B); c15_##B=vo(R3_##B,c14_##B); u25_##B=vn(S2P_pu25_##B); u18s_##B=vn(S2P_u18_##B); ps022s_##B=vn(S2P_ps022_##B); u3s_##B=vn(S2P_u3_##B)
#define SLW_0(B) c18_##B=c18_0_##B; z19_##B=z19_0_##B; z20_##B=z20_0_##B; z21_##B=z21_0_##B; c22_##B=c22_0_##B; u15_##B=u15_0_##B; u16_##B=u16_0_##B; u17_##B=u17_0_##B; c14_##B=c14_0_##B; c15_##B=va(R3_##B,c14_##B); u25_##B=S2P_pu25_##B; u18s_##B=S2P_u18_##B; ps022s_##B=S2P_ps022_##B; u3s_##B=S2P_u3_##B
#define SLW_BODY(B) \
 u256_t z15_##B,c16_##B,z16_##B,c17_##B,z17_##B,c18t_##B;\
 FA256(R4_##B,u15_##B,c15_##B,z15_##B,c16_##B);FA256(R5_##B,u16_##B,c16_##B,z16_##B,c17_##B);FA256(R6_##B,u17_##B,c17_##B,z17_##B,c18t_##B);\
 u256_t u22_##B=vx(S2P_pu22_##B,z15_##B),u23_##B=vx(S2P_pu23_##B,z16_##B),u24_##B=vx(S2P_pu24_##B,z17_##B);\
 u256_t u11_##B=vx(u22_##B,S2P_t74_##B),u12_##B=vx(u23_##B,S2P_t85_##B),u13_##B=vx(u24_##B,S2P_t96_##B);\
 u256_t u26_##B=vx(vx(u22_##B,S2P_u5_##B),z19_##B),u27_##B=vx(vx(u23_##B,S2P_u6_##B),z20_##B),u28_##B=vx(vx(u24_##B,S2P_u7_##B),z21_##B);\
 u256_t z11_##B,c12_##B,z12_##B,c13_##B,z13_##B,c14t_##B;\
 FA256(R0_##B,u11_##B,S2P_q_##B,z11_##B,c12_##B);FA256(R1_##B,u12_##B,c12_##B,z12_##B,c13_##B);FA256(R2_##B,u13_##B,c13_##B,z13_##B,c14t_##B);\
 u256_t u29_##B=vx(u18s_##B,z11_##B),u30_##B=vx(vx(u15_##B,S2P_u19_##B),z12_##B),u31_##B=vx(vx(u16_##B,S2P_u20_##B),z13_##B);\
 u256_t bad_##B=vo(vx(c18t_##B,c18_##B),vx(c14t_##B,c14_##B)),cc_##B=c22_##B,zb_##B;\
 FA256(R11_##B,u22_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(u29_##B,ps022s_##B)));\
 FA256(R12_##B,u23_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(vx(u30_##B,S2P_u9_##B),u26_##B)));\
 FA256(R13_##B,u24_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(vx(u31_##B,S2P_u10_##B),u27_##B)));\
 FA256(R14_##B,u25_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(vx(S2P_u0_##B,u11_##B),u28_##B)));\
 FA256(R15_##B,u26_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(vx(S2P_u1_##B,u12_##B),u29_##B)));\
 FA256(R16_##B,u27_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(vx(S2P_u2_##B,u13_##B),u30_##B)));\
 FA256(R17_##B,u28_##B,cc_##B,zb_##B,cc_##B);bad_##B=vo(bad_##B,vx(zb_##B,vx(u3s_##B,u31_##B)));\
 u256_t z29_##B=vx(vx(cc_##B,R18_##B),u29_##B);\
 u256_t h_##B=vn(vo(bad_##B,vx(vx(z29_##B,S2P_u4_##B),u15_##B)))
 DO4_D(SLW_D);
 if (u14){DO4(SLW_1);}else{DO4(SLW_0);}
 DO4_D(SLW_BODY);
 if (u14 == 0){ho0_0=h_0;ho0_1=h_1;ho0_2=h_2;ho0_3=h_3;}else{ho1_0=h_0;ho1_1=h_1;ho1_2=h_2;ho1_3=h_3;}
 }
 if (!is_hi){S2_H0_0=ho0_0;S2_H1_0=ho1_0;S2_H0_1=ho0_1;S2_H1_1=ho1_1;S2_H0_2=ho0_2;S2_H1_2=ho1_2;S2_H0_3=ho0_3;S2_H1_3=ho1_3;}
 else{S2_H2_0=ho0_0;S2_H3_0=ho1_0;S2_H2_1=ho0_1;S2_H3_1=ho1_1;S2_H2_2=ho0_2;S2_H3_2=ho1_2;S2_H2_3=ho0_3;S2_H3_3=ho1_3;}
}
#define S2F2_PRE(B) \
 u256_t np_##B=vn(S2P_p_##B),u15_0_##B=S2M_u15_0_##B,u15_1_##B=vx(S2M_u15_0_##B,S2M_p18_##B),\
 u16_0_##B=S2M_u16_0_##B,u16_1_##B=vx(S2M_u16_0_##B,S2M_P20_##B),u17_0_##B=S2M_u17_0_##B,u17_1_##B=vx(S2M_u17_0_##B,S2M_P21_##B),\
 z14_1_##B=vx(S2M_z14_0_##B,S2M_P21_##B),c18_0_##B=S2M_c18_0_##B,c18_1_##B=vn(S2M_c18_0_##B),\
 c14_0_##B,c14_1_##B,c15_0_##B,c15_1_##B,z15_0_##B,z15_1_##B,c16_0_##B,c16_1_##B,z16_0_##B,z16_1_##B,c17_0_##B,c17_1_##B,z17_0_##B,z17_1_##B,c18t_0_##B,c18t_1_##B,\
 u26_0_##B,u26_1_##B,u27_0_##B,u27_1_##B,u28_0_##B,u28_1_##B
#define S2F2_C14_1(B) c14_0_##B=vn(S2M_z14_0_##B); c15_0_##B=c14_0_##B; c14_1_##B=z14_1_##B; c15_1_##B=v1()
#define S2F2_C14_0(B) c14_0_##B=S2M_z14_0_##B; c15_0_##B=vz(); c14_1_##B=vn(z14_1_##B); c15_1_##B=c14_1_##B
#define S2F2_Z15_11(B) z15_1_##B=u15_1_##B; c16_1_##B=v1(); z15_0_##B=vxn(u15_0_##B,c15_0_##B); c16_0_##B=u256_dm_or(u15_0_##B,c15_0_##B); u26_1_##B=S2P_P26_##B; u26_0_##B=vxn(S2P_P26_##B,c15_0_##B)
#define S2F2_Z15_10(B) z15_1_##B=vn(u15_1_##B); c16_1_##B=u15_1_##B; z15_0_##B=vx(u15_0_##B,c15_0_##B); c16_0_##B=va(u15_0_##B,c15_0_##B); u26_1_##B=vn(S2P_P26_##B); u26_0_##B=vx(S2P_P26_##B,c15_0_##B)
#define S2F2_Z15_01(B) z15_0_##B=vn(u15_0_##B); c16_0_##B=u15_0_##B; z15_1_##B=vxn(u15_1_##B,c15_1_##B); c16_1_##B=u256_dm_or(u15_1_##B,c15_1_##B); u26_0_##B=vn(S2P_P26_##B); u26_1_##B=vxn(S2P_P26_##B,c15_1_##B)
#define S2F2_Z15_00(B) z15_0_##B=u15_0_##B; c16_0_##B=vz(); z15_1_##B=vx(u15_1_##B,c15_1_##B); c16_1_##B=va(u15_1_##B,c15_1_##B); u26_0_##B=S2P_P26_##B; u26_1_##B=vx(S2P_P26_##B,c15_1_##B)
#define S2F2_HA_1(u,ci,z,co,P,uu,B) z##_0_##B=vxn(u##_0_##B,ci##_0_##B); co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); z##_1_##B=vxn(u##_1_##B,ci##_1_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); uu##_0_##B=vxn(P##_##B,ci##_0_##B); uu##_1_##B=vxn(P##_##B,ci##_1_##B)
#define S2F2_HA_0(u,ci,z,co,P,uu,B) z##_0_##B=vx(u##_0_##B,ci##_0_##B); co##_0_##B=va(u##_0_##B,ci##_0_##B); z##_1_##B=vx(u##_1_##B,ci##_1_##B); co##_1_##B=va(u##_1_##B,ci##_1_##B); uu##_0_##B=vx(P##_##B,ci##_0_##B); uu##_1_##B=vx(P##_##B,ci##_1_##B)
#define S2F2_MID(B) \
 u256_t u22_0_##B=vx(S2P_pu22_##B,z15_0_##B),u22_1_##B=vx(S2P_pu22_##B,z15_1_##B),\
 u23_0_##B=vx(S2P_pu23_##B,z16_0_##B),u23_1_##B=vx(S2P_pu23_##B,z16_1_##B),\
 u24_0_##B=vx(S2P_pu24_##B,z17_0_##B),u24_1_##B=vx(S2P_pu24_##B,z17_1_##B),\
 u11_0_##B=vx(u22_0_##B,S2P_t74_##B),u11_1_##B=vx(u22_1_##B,S2P_t74_##B),\
 u12_0_##B=vx(u23_0_##B,S2P_t85_##B),u12_1_##B=vx(u23_1_##B,S2P_t85_##B),\
 u13_0_##B=vx(u24_0_##B,S2P_t96_##B),u13_1_##B=vx(u24_1_##B,S2P_t96_##B),\
 q19_0_##B=vx(S2P_u5_##B,S2M_z19_0_##B),\
 q20_0_##B=vx(S2P_u6_##B,S2M_z20_0_##B),\
 q21_0_##B=vx(S2P_u7_##B,S2M_z21_0_##B),\
 t85u19_##B=vx(S2P_t85_##B,S2P_u19_##B),t96u20_##B=vx(S2P_t96_##B,S2P_u20_##B),\
 e23_##B=vx(vx(S2P_t74z8_##B,t85u19_##B),S2P_u9_##B),e24_##B=vx(vx(S2P_t85z9_##B,t96u20_##B),S2P_u10_##B),\
 e27_0_##B=vx(vx(vx(q20_0_##B,S2P_u2_##B),vx(S2P_t96_##B,t85u19_##B)),S2M_u15_0_##B),\
 e28_0_##B=vx(vx(vx(q21_0_##B,S2P_u3_##B),t96u20_##B),S2M_u16_0_##B),\
 c12_0_##B,c12_1_##B,c13_0_##B,c13_1_##B,c14t_0_##B,c14t_1_##B,z11c_##B
#define S2F2_O1(B) c12_0_##B=vo(S2P_q_##B,va(S2P_p_##B,u11_0_##B)); c12_1_##B=vo(S2P_q_##B,va(S2P_p_##B,u11_1_##B)); z11c_##B=S2P_pq_##B
#define S2F2_O0(B) u256_t npq_##B=vn(S2P_pq_##B); c12_0_##B=va(npq_##B,u11_0_##B); c12_1_##B=va(npq_##B,u11_1_##B); z11c_##B=npq_##B
#define S2F2_C13_IV(u,ci,co,ea,eb,B) do { u256_t t0=vx(rv_##B,u##_0_##B),t1=vx(rv_##B,u##_1_##B); co##_0_##B=vo(va(rv_##B,u##_0_##B),va(ci##_0_##B,t0)); co##_1_##B=vo(va(rv_##B,u##_1_##B),va(ci##_1_##B,t1)); ea##_##B=vx(ea##_##B,rv_##B); eb##_##B=vx(eb##_##B,rv_##B); } while(0)
#define S2F2_C13_1(u,ci,co,ea,eb,B) co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); ea##_##B=vn(ea##_##B); eb##_##B=vn(eb##_##B)
#define S2F2_C13_0(u,ci,co,B) co##_0_##B=va(u##_0_##B,ci##_0_##B); co##_1_##B=va(u##_1_##B,ci##_1_##B)
#define S2F2_C13_DO(fl,sh,u,ci,co,ea,eb) do { \
 if (fl){u256_t rv_0,rv_1,rv_2,rv_3;if ((r0h>>sh)&1u){rv_0=S2P_p_0;rv_1=S2P_p_1;rv_2=S2P_p_2;rv_3=S2P_p_3;}else{rv_0=np_0;rv_1=np_1;rv_2=np_2;rv_3=np_3;}S2F2_C13_IV(u,ci,co,ea,eb,0);S2F2_C13_IV(u,ci,co,ea,eb,1);S2F2_C13_IV(u,ci,co,ea,eb,2);S2F2_C13_IV(u,ci,co,ea,eb,3);}\
 else if ((r0h>>sh)&1u){S2F2_C13_1(u,ci,co,ea,eb,0);S2F2_C13_1(u,ci,co,ea,eb,1);S2F2_C13_1(u,ci,co,ea,eb,2);S2F2_C13_1(u,ci,co,ea,eb,3);}\
 else{S2F2_C13_0(u,ci,co,0);S2F2_C13_0(u,ci,co,1);S2F2_C13_0(u,ci,co,2);S2F2_C13_0(u,ci,co,3);}\
}while (0)
#define S2_FIN_A(B) \
 u256_t c22_1_##B=vx(S2M_c22_0_##B,S2M_P22_##B),Bz11_##B=vx(vx(S2P_u18_##B,z11c_##B),S2P_t74_##B),Bzq_##B=vx(Bz11_##B,q19_0_##B),\
 b22_0_##B=vx(vx(S2M_c22_0_##B,Bz11_##B),S2P_ps022_##B),e25_0_##B=vx(vx(vx(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B),S2M_z21_0_##B),\
 e26_0_##B=vx(vx(Bzq_##B,S2P_u1_##B),S2P_t85_##B),e29_0_##B=vx(vx(Bzq_##B,S2P_t74z8_##B),S2P_u4_##B)
#define NOT4(v) do { v##_0=vn(v##_0); v##_1=vn(v##_1); v##_2=vn(v##_2); v##_3=vn(v##_3); } while(0)
#define S2_FIN_B(B) \
 u256_t b22_1_##B=vx(b22_0_##B,S2M_P22_##B),e25_1_##B=vxn(e25_0_##B,S2M_P21_##B),e26_1_##B=vxn(e26_0_##B,S2M_p18_##B),\
 e27_1_##B=vx(vx(e27_0_##B,S2M_P20_##B),S2M_p18_##B),e28_1_##B=vxn(vx(e28_0_##B,S2M_P21_##B),S2M_P20_##B),e29_1_##B=vxn(e29_0_##B,S2M_p18_##B),\
 u25_0_##B=S2P_pu25_##B,u25_1_##B=vn(S2P_pu25_##B)
#define S2F2_CC(sh,u,e0,e1,r0,r1) do { \
 if ((r0h>>sh)&1u){cc0_0=u256_dm_or(u##_0_0,cc0_0);cc1_0=u256_dm_or(u##_1_0,cc1_0);cc0_1=u256_dm_or(u##_0_1,cc0_1);cc1_1=u256_dm_or(u##_1_1,cc1_1);cc0_2=u256_dm_or(u##_0_2,cc0_2);cc1_2=u256_dm_or(u##_1_2,cc1_2);cc0_3=u256_dm_or(u##_0_3,cc0_3);cc1_3=u256_dm_or(u##_1_3,cc1_3);}\
 else{cc0_0=va(u##_0_0,cc0_0);cc1_0=va(u##_1_0,cc1_0);cc0_1=va(u##_0_1,cc0_1);cc1_1=va(u##_1_1,cc1_1);cc0_2=va(u##_0_2,cc0_2);cc1_2=va(u##_1_2,cc1_2);cc0_3=va(u##_0_3,cc0_3);cc1_3=va(u##_1_3,cc1_3);}\
 bd0_0=vo(bd0_0,vx(vx(e0##_0,cc0_0),r0(0)));bd1_0=vo(bd1_0,vx(vx(e1##_0,cc1_0),r1(0)));\
 bd0_1=vo(bd0_1,vx(vx(e0##_1,cc0_1),r0(1)));bd1_1=vo(bd1_1,vx(vx(e1##_1,cc1_1),r1(1)));\
 bd0_2=vo(bd0_2,vx(vx(e0##_2,cc0_2),r0(2)));bd1_2=vo(bd1_2,vx(vx(e1##_2,cc1_2),r1(2)));\
 bd0_3=vo(bd0_3,vx(vx(e0##_3,cc0_3),r0(3)));bd1_3=vo(bd1_3,vx(vx(e1##_3,cc1_3),r1(3)));\
}while (0)
#define R_C12U22_0(B) vx(c12_0_##B,u22_0_##B)
#define R_C12U22_1(B) vx(c12_1_##B,u22_1_##B)
#define R_C13U23_0(B) vx(c13_0_##B,u23_0_##B)
#define R_C13U23_1(B) vx(c13_1_##B,u23_1_##B)
#define R_U22U24_0(B) vx(u22_0_##B,u24_0_##B)
#define R_U22U24_1(B) vx(u22_1_##B,u24_1_##B)
#define R_U23_0(B) u23_0_##B
#define R_U23_1(B) u23_1_##B
#define R_C12U24_0(B) vx(c12_0_##B,u24_0_##B)
#define R_C12U24_1(B) vx(c12_1_##B,u24_1_##B)
#define R_C13_0(B) c13_0_##B
#define R_C13_1(B) c13_1_##B
#define R_U22_0(B) u22_0_##B
#define R_U22_1(B) u22_1_##B
NOINLINE void eval_stage2_2s_fast_half_4blk(u8 cat2,u32 r0h,u32 dlh,u1 is_hi){
 mid_eda_sc_4blk((r0h >> 7) & 0xfu);
 DO4_D(S2F2_PRE);
 if ((r0h>>3)&1u){DO4(S2F2_C14_1);if ((r0h>>4)&1u){DO4(S2F2_Z15_11);}else{DO4(S2F2_Z15_10);}}
 else{DO4(S2F2_C14_0);if ((r0h>>4)&1u){DO4(S2F2_Z15_01);}else{DO4(S2F2_Z15_00);}}
 if ((r0h>>5)&1u){S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,0);S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,1);S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,2);S2F2_HA_1(u16,c16,z16,c17,S2P_P27,u27,3);}
 else{S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,0);S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,1);S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,2);S2F2_HA_0(u16,c16,z16,c17,S2P_P27,u27,3);}
 if ((r0h>>6)&1u){S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,0);S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,1);S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,2);S2F2_HA_1(u17,c17,z17,c18t,S2P_P28,u28,3);}
 else{S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,0);S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,1);S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,2);S2F2_HA_0(u17,c17,z17,c18t,S2P_P28,u28,3);}
 DO4_D(S2F2_MID);
 u1 o=(u1)(cat2 == 0u),r12iv=(u1)(cat2 != 0u),r13iv=(cat2 == 0u) ? 0u : (u1)((dlh>>2)&1u);
 if (o){DO4(S2F2_O1);}else{DO4(S2F2_O0);}
 S2F2_C13_DO(r12iv,1,u12,c12,c13,e23,e27_0);
 S2F2_C13_DO(r13iv,2,u13,c13,c14t,e24,e28_0);
 DO4_D(S2_FIN_A);
 if ((r0h>>11)&1u){NOT4(b22_0);}if ((r0h>>12)&1u){NOT4(e23);}if ((r0h>>13)&1u){NOT4(e24);}if ((r0h>>14)&1u){NOT4(e25_0);}
 if ((r0h>>15)&1u){NOT4(e26_0);}if ((r0h>>16)&1u){NOT4(e27_0);}if ((r0h>>17)&1u){NOT4(e28_0);}if ((r0h>>18)&1u){NOT4(e29_0);}
 DO4_D(S2_FIN_B);
#define S2F2_INIT_BD(B) \
 u256_t cc0_##B=S2M_c22_0_##B,cc1_##B=c22_1_##B,\
 bd0_##B=vo(b22_0_##B,vo(vx(c18t_0_##B,c18_0_##B),vx(c14t_0_##B,c14_0_##B))),\
 bd1_##B=vo(b22_1_##B,vo(vx(c18t_1_##B,c18_1_##B),vx(c14t_1_##B,c14_1_##B)))
 DO4_D(S2F2_INIT_BD);
 S2F2_CC(11,u22,e23,e23,R_C12U22_0,R_C12U22_1);
 S2F2_CC(12,u23,e24,e24,R_C13U23_0,R_C13U23_1);
 S2F2_CC(13,u24,e25_0,e25_1,R_U22U24_0,R_U22U24_1);
 S2F2_CC(14,u25,e26_0,e26_1,R_U23_0,R_U23_1);
 S2F2_CC(15,u26,e27_0,e27_1,R_C12U24_0,R_C12U24_1);
 S2F2_CC(16,u27,e28_0,e28_1,R_C13_0,R_C13_1);
 S2F2_CC(17,u28,e29_0,e29_1,R_U22_0,R_U22_1);
 if (!is_hi){S2_H0_0=vn(bd0_0);S2_H1_0=vn(bd1_0);S2_H0_1=vn(bd0_1);S2_H1_1=vn(bd1_1);S2_H0_2=vn(bd0_2);S2_H1_2=vn(bd1_2);S2_H0_3=vn(bd0_3);S2_H1_3=vn(bd1_3);}
 else{S2_H2_0=vn(bd0_0);S2_H3_0=vn(bd1_0);S2_H2_1=vn(bd0_1);S2_H3_1=vn(bd1_1);S2_H2_2=vn(bd0_2);S2_H3_2=vn(bd1_2);S2_H2_3=vn(bd0_3);S2_H3_3=vn(bd1_3);}
}
#define S2F4_PRE(B) \
 u256_t np_##B=vn(S2P_p_##B),u15_0_##B=S2M_u15_0_##B,u15_1_##B=vx(S2M_u15_0_##B,S2M_p18_##B),\
 u16_0_##B=S2M_u16_0_##B,u16_1_##B=vx(S2M_u16_0_##B,S2M_P20_##B),u17_0_##B=S2M_u17_0_##B,u17_1_##B=vx(S2M_u17_0_##B,S2M_P21_##B),\
 z14_1_##B=vx(S2M_z14_0_##B,S2M_P21_##B),c18_0_##B=S2M_c18_0_##B,c18_1_##B=vn(S2M_c18_0_##B),\
 c14_0_##B,c14_1_##B,c14_2_##B,c14_3_##B,c15_0_##B,c15_1_##B,c15_2_##B,c15_3_##B,\
 z15_0_##B,z15_1_##B,z15_2_##B,z15_3_##B,c16_0_##B,c16_1_##B,c16_2_##B,c16_3_##B,\
 z16_0_##B,z16_1_##B,z16_2_##B,z16_3_##B,c17_0_##B,c17_1_##B,c17_2_##B,c17_3_##B,\
 z17_0_##B,z17_1_##B,z17_2_##B,z17_3_##B,c18t_0_##B,c18t_1_##B,c18t_2_##B,c18t_3_##B,\
 u26_0_##B,u26_1_##B,u26_2_##B,u26_3_##B,u27_0_##B,u27_1_##B,u27_2_##B,u27_3_##B,u28_0_##B,u28_1_##B,u28_2_##B,u28_3_##B
#define S2F4_H0_C(B) c14_0_##B=S2M_z14_0_##B; c15_0_##B=vz(); c14_1_##B=vn(z14_1_##B); c15_1_##B=c14_1_##B; c14_2_##B=vn(S2M_z14_0_##B); c15_2_##B=c14_2_##B; c14_3_##B=z14_1_##B; c15_3_##B=v1()
#define S2F4_H1_C(B) c14_2_##B=S2M_z14_0_##B; c15_2_##B=vz(); c14_3_##B=vn(z14_1_##B); c15_3_##B=c14_3_##B; c14_0_##B=vn(S2M_z14_0_##B); c15_0_##B=c14_0_##B; c14_1_##B=z14_1_##B; c15_1_##B=v1()
#define S2F4_H0_R4_1(B) \
 z15_0_##B=vn(u15_0_##B);c16_0_##B=u15_0_##B;z15_1_##B=vxn(u15_1_##B,c15_1_##B);c16_1_##B=u256_dm_or(u15_1_##B,c15_1_##B);\
 z15_2_##B=vxn(u15_0_##B,c15_2_##B);c16_2_##B=u256_dm_or(u15_0_##B,c15_2_##B);z15_3_##B=u15_1_##B;c16_3_##B=v1();\
 u26_0_##B=vn(S2P_P26_##B);u26_1_##B=vxn(S2P_P26_##B,c15_1_##B);u26_2_##B=vxn(S2P_P26_##B,c15_2_##B);u26_3_##B=S2P_P26_##B
#define S2F4_H0_R4_0(B) \
 z15_0_##B=u15_0_##B;c16_0_##B=vz();z15_1_##B=vx(u15_1_##B,c15_1_##B);c16_1_##B=va(u15_1_##B,c15_1_##B);\
 z15_2_##B=vx(u15_0_##B,c15_2_##B);c16_2_##B=va(u15_0_##B,c15_2_##B);z15_3_##B=vn(u15_1_##B);c16_3_##B=u15_1_##B;\
 u26_0_##B=S2P_P26_##B;u26_1_##B=vx(S2P_P26_##B,c15_1_##B);u26_2_##B=vx(S2P_P26_##B,c15_2_##B);u26_3_##B=vn(S2P_P26_##B)
#define S2F4_H1_R4_1(B) \
 z15_0_##B=vxn(u15_0_##B,c15_0_##B);c16_0_##B=u256_dm_or(u15_0_##B,c15_0_##B);z15_1_##B=u15_1_##B;c16_1_##B=v1();\
 z15_2_##B=u15_0_##B;c16_2_##B=vz();z15_3_##B=vx(u15_1_##B,c15_3_##B);c16_3_##B=va(u15_1_##B,c15_3_##B);\
 u26_0_##B=vxn(S2P_P26_##B,c15_0_##B);u26_1_##B=S2P_P26_##B;u26_2_##B=S2P_P26_##B;u26_3_##B=vx(S2P_P26_##B,c15_3_##B)
#define S2F4_H1_R4_0(B) \
 z15_0_##B=vx(u15_0_##B,c15_0_##B);c16_0_##B=va(u15_0_##B,c15_0_##B);z15_1_##B=vn(u15_1_##B);c16_1_##B=u15_1_##B;\
 z15_2_##B=vn(u15_0_##B);c16_2_##B=u15_0_##B;z15_3_##B=vxn(u15_1_##B,c15_3_##B);c16_3_##B=u256_dm_or(u15_1_##B,c15_3_##B);\
 u26_0_##B=vx(S2P_P26_##B,c15_0_##B);u26_1_##B=vn(S2P_P26_##B);u26_2_##B=vn(S2P_P26_##B);u26_3_##B=vxn(S2P_P26_##B,c15_3_##B)
#define S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,B) z##_##s0##_##B=vxn(u##_0_##B,ci##_##s0##_##B); co##_##s0##_##B=u256_dm_or(u##_0_##B,ci##_##s0##_##B); z##_##s1##_##B=vxn(u##_1_##B,ci##_##s1##_##B); co##_##s1##_##B=u256_dm_or(u##_1_##B,ci##_##s1##_##B); uu##_##s0##_##B=vxn(P##_##B,ci##_##s0##_##B); uu##_##s1##_##B=vxn(P##_##B,ci##_##s1##_##B)
#define S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,B) z##_##s0##_##B=vx(u##_0_##B,ci##_##s0##_##B); co##_##s0##_##B=va(u##_0_##B,ci##_##s0##_##B); z##_##s1##_##B=vx(u##_1_##B,ci##_##s1##_##B); co##_##s1##_##B=va(u##_1_##B,ci##_##s1##_##B); uu##_##s0##_##B=vx(P##_##B,ci##_##s0##_##B); uu##_##s1##_##B=vx(P##_##B,ci##_##s1##_##B)
#define S2F4_B5_C0_1(s0,s1,B) z16_##s0##_##B=vn(u16_0_##B); c17_##s0##_##B=u16_0_##B; u27_##s0##_##B=vn(S2P_P27_##B); z16_##s1##_##B=vxn(u16_1_##B,c16_##s1##_##B); c17_##s1##_##B=u256_dm_or(u16_1_##B,c16_##s1##_##B); u27_##s1##_##B=vxn(S2P_P27_##B,c16_##s1##_##B)
#define S2F4_B5_C0_0(s0,s1,B) z16_##s0##_##B=u16_0_##B; c17_##s0##_##B=vz(); u27_##s0##_##B=S2P_P27_##B; z16_##s1##_##B=vx(u16_1_##B,c16_##s1##_##B); c17_##s1##_##B=va(u16_1_##B,c16_##s1##_##B); u27_##s1##_##B=vx(S2P_P27_##B,c16_##s1##_##B)
#define S2F4_B5_C1_1(s0,s1,B) z16_##s0##_##B=vxn(u16_0_##B,c16_##s0##_##B); c17_##s0##_##B=u256_dm_or(u16_0_##B,c16_##s0##_##B); u27_##s0##_##B=vxn(S2P_P27_##B,c16_##s0##_##B); z16_##s1##_##B=u16_1_##B; c17_##s1##_##B=v1(); u27_##s1##_##B=S2P_P27_##B
#define S2F4_B5_C1_0(s0,s1,B) z16_##s0##_##B=vx(u16_0_##B,c16_##s0##_##B); c17_##s0##_##B=va(u16_0_##B,c16_##s0##_##B); u27_##s0##_##B=vx(S2P_P27_##B,c16_##s0##_##B); z16_##s1##_##B=vn(u16_1_##B); c17_##s1##_##B=u16_1_##B; u27_##s1##_##B=vn(S2P_P27_##B)
#define S2F4_MID(B) \
 u256_t u22_0_##B=vx(S2P_pu22_##B,z15_0_##B),u22_1_##B=vx(S2P_pu22_##B,z15_1_##B),u22_2_##B=vx(S2P_pu22_##B,z15_2_##B),u22_3_##B=vx(S2P_pu22_##B,z15_3_##B),\
 u23_0_##B=vx(S2P_pu23_##B,z16_0_##B),u23_1_##B=vx(S2P_pu23_##B,z16_1_##B),u23_2_##B=vx(S2P_pu23_##B,z16_2_##B),u23_3_##B=vx(S2P_pu23_##B,z16_3_##B),\
 u24_0_##B=vx(S2P_pu24_##B,z17_0_##B),u24_1_##B=vx(S2P_pu24_##B,z17_1_##B),u24_2_##B=vx(S2P_pu24_##B,z17_2_##B),u24_3_##B=vx(S2P_pu24_##B,z17_3_##B),\
 u11_0_##B=vx(u22_0_##B,S2P_t74_##B),u11_1_##B=vx(u22_1_##B,S2P_t74_##B),u11_2_##B=vx(u22_2_##B,S2P_t74_##B),u11_3_##B=vx(u22_3_##B,S2P_t74_##B),\
 u12_0_##B=vx(u23_0_##B,S2P_t85_##B),u12_1_##B=vx(u23_1_##B,S2P_t85_##B),u12_2_##B=vx(u23_2_##B,S2P_t85_##B),u12_3_##B=vx(u23_3_##B,S2P_t85_##B),\
 u13_0_##B=vx(u24_0_##B,S2P_t96_##B),u13_1_##B=vx(u24_1_##B,S2P_t96_##B),u13_2_##B=vx(u24_2_##B,S2P_t96_##B),u13_3_##B=vx(u24_3_##B,S2P_t96_##B),\
 q19_0_##B=vx(S2P_u5_##B,S2M_z19_0_##B),\
 q20_0_##B=vx(S2P_u6_##B,S2M_z20_0_##B),\
 q21_0_##B=vx(S2P_u7_##B,S2M_z21_0_##B),\
 t85u19_##B=vx(S2P_t85_##B,S2P_u19_##B),t96u20_##B=vx(S2P_t96_##B,S2P_u20_##B),\
 e23_##B=vx(vx(S2P_t74z8_##B,t85u19_##B),S2P_u9_##B),e24_##B=vx(vx(S2P_t85z9_##B,t96u20_##B),S2P_u10_##B),\
 e27_0_##B=vx(vx(vx(q20_0_##B,S2P_u2_##B),vx(S2P_t96_##B,t85u19_##B)),S2M_u15_0_##B),\
 e28_0_##B=vx(vx(vx(q21_0_##B,S2P_u3_##B),t96u20_##B),S2M_u16_0_##B),\
 c12_0_##B,c12_1_##B,c12_2_##B,c12_3_##B,c13_0_##B,c13_1_##B,c13_2_##B,c13_3_##B,c14t_0_##B,c14t_1_##B,c14t_2_##B,c14t_3_##B,z11c_##B
#define S2F4_C02_C12(B) z11c_##B=S2P_pq_##B; c12_0_##B=vo(S2P_q_##B,va(S2P_p_##B,u11_0_##B)); c12_1_##B=vo(S2P_q_##B,va(S2P_p_##B,u11_1_##B)); c12_2_##B=vo(S2P_q_##B,va(S2P_p_##B,u11_2_##B)); c12_3_##B=vo(S2P_q_##B,va(S2P_p_##B,u11_3_##B))
#define S2F4_C13_C12(B) u256_t npq_##B=vn(S2P_pq_##B); z11c_##B=npq_##B; c12_0_##B=va(npq_##B,u11_0_##B); c12_1_##B=va(npq_##B,u11_1_##B); c12_2_##B=va(npq_##B,u11_2_##B); c12_3_##B=va(npq_##B,u11_3_##B)
#define S2F4_C_OR(u,ci,co,ea,eb,B) co##_0_##B=u256_dm_or(u##_0_##B,ci##_0_##B); co##_1_##B=u256_dm_or(u##_1_##B,ci##_1_##B); co##_2_##B=u256_dm_or(u##_2_##B,ci##_2_##B); co##_3_##B=u256_dm_or(u##_3_##B,ci##_3_##B); ea##_##B=vn(ea##_##B); eb##_##B=vn(eb##_##B)
#define S2F4_C_AND(u,ci,co,B) co##_0_##B=va(u##_0_##B,ci##_0_##B); co##_1_##B=va(u##_1_##B,ci##_1_##B); co##_2_##B=va(u##_2_##B,ci##_2_##B); co##_3_##B=va(u##_3_##B,ci##_3_##B)
#define S2F4_C_MAJ(rv,u,ci,co,ea,eb,B) \
 co##_0_##B=vo(va(rv##_##B,u##_0_##B),va(ci##_0_##B,vx(rv##_##B,u##_0_##B)));\
 co##_1_##B=vo(va(rv##_##B,u##_1_##B),va(ci##_1_##B,vx(rv##_##B,u##_1_##B)));\
 co##_2_##B=vo(va(rv##_##B,u##_2_##B),va(ci##_2_##B,vx(rv##_##B,u##_2_##B)));\
 co##_3_##B=vo(va(rv##_##B,u##_3_##B),va(ci##_3_##B,vx(rv##_##B,u##_3_##B)));\
 ea##_##B=vx(ea##_##B,rv##_##B);eb##_##B=vx(eb##_##B,rv##_##B)
#define S2F4_INIT_BD(B) \
 u256_t cc0_##B=S2M_c22_0_##B,cc1_##B=c22_1_##B,cc2_##B=S2M_c22_0_##B,cc3_##B=c22_1_##B,\
 bd0_##B=vo(b22_0_##B,vo(vx(c18t_0_##B,c18_0_##B),vx(c14t_0_##B,c14_0_##B))),\
 bd1_##B=vo(b22_1_##B,vo(vx(c18t_1_##B,c18_1_##B),vx(c14t_1_##B,c14_1_##B))),\
 bd2_##B=vo(b22_0_##B,vo(vx(c18t_2_##B,c18_0_##B),vx(c14t_2_##B,c14_2_##B))),\
 bd3_##B=vo(b22_1_##B,vo(vx(c18t_3_##B,c18_1_##B),vx(c14t_3_##B,c14_3_##B)))
#define S2F4_CC_BLK(op,u0,u1,u2,u3,B) cc0_##B=op(u0##_##B,cc0_##B); cc1_##B=op(u1##_##B,cc1_##B); cc2_##B=op(u2##_##B,cc2_##B); cc3_##B=op(u3##_##B,cc3_##B)
#define S2F4_BD_BLK(e0,e1,r0,r1,r2,r3,B) \
 bd0_##B=vo(bd0_##B,vx(vx(e0##_##B,cc0_##B),r0));bd1_##B=vo(bd1_##B,vx(vx(e1##_##B,cc1_##B),r1));\
 bd2_##B=vo(bd2_##B,vx(vx(e0##_##B,cc2_##B),r2));bd3_##B=vo(bd3_##B,vx(vx(e1##_##B,cc3_##B),r3))
#define S2F4_OUT(B) S2_H0_##B=vn(bd0_##B); S2_H1_##B=vn(bd1_##B); S2_H2_##B=vn(bd2_##B); S2_H3_##B=vn(bd3_##B)
#define S2F4_S11(B) S2F4_BD_BLK(e23,e23,vx(c12_0_##B,u22_0_##B),vx(c12_1_##B,u22_1_##B),vx(c12_2_##B,u22_2_##B),vx(c12_3_##B,u22_3_##B),B)
#define S2F4_S12(B) S2F4_BD_BLK(e24,e24,vx(c13_0_##B,u23_0_##B),vx(c13_1_##B,u23_1_##B),vx(c13_2_##B,u23_2_##B),vx(c13_3_##B,u23_3_##B),B)
#define S2F4_S13(B) S2F4_BD_BLK(e25_0,e25_1,vx(u22_0_##B,u24_0_##B),vx(u22_1_##B,u24_1_##B),vx(u22_2_##B,u24_2_##B),vx(u22_3_##B,u24_3_##B),B)
#define S2F4_S14(B) S2F4_BD_BLK(e26_0,e26_1,u23_0_##B,u23_1_##B,u23_2_##B,u23_3_##B,B)
#define S2F4_S15(B) S2F4_BD_BLK(e27_0,e27_1,vx(c12_0_##B,u24_0_##B),vx(c12_1_##B,u24_1_##B),vx(c12_2_##B,u24_2_##B),vx(c12_3_##B,u24_3_##B),B)
#define S2F4_S16(B) S2F4_BD_BLK(e28_0,e28_1,c13_0_##B,c13_1_##B,c13_2_##B,c13_3_##B,B)
#define S2F4_S17(B) S2F4_BD_BLK(e29_0,e29_1,u22_0_##B,u22_1_##B,u22_2_##B,u22_3_##B,B)
#define S2F4_STEP(sh,u0,u1,u2,u3,SM) do { \
 if ((r0_0>>sh)&1u){S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,0);S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,1);S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,2);S2F4_CC_BLK(u256_dm_or,u0,u1,u2,u3,3);}\
 else{S2F4_CC_BLK(va,u0,u1,u2,u3,0);S2F4_CC_BLK(va,u0,u1,u2,u3,1);S2F4_CC_BLK(va,u0,u1,u2,u3,2);S2F4_CC_BLK(va,u0,u1,u2,u3,3);}\
 DO4(SM);\
}while (0)
NOINLINE void eval_stage2_4s_fast_4blk(u8 cat4,u32 r0_0,u32 r0_1,u32 dl_0){
 mid_eda_sc_4blk((r0_0 >> 7) & 0xfu);
 DO4_D(S2F4_PRE);
 if (!((r0_0 >> 3) & 1u)){
 DO4(S2F4_H0_C);
 if ((r0_0>>4)&1u){
 DO4(S2F4_H0_R4_1);
 if ((r0_0>>5)&1u){S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,0);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,1);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,2);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,3);S2F4_B5_C1_1(2,3,0);S2F4_B5_C1_1(2,3,1);S2F4_B5_C1_1(2,3,2);S2F4_B5_C1_1(2,3,3);}
 else{S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,0);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,1);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,2);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,3);S2F4_B5_C1_0(2,3,0);S2F4_B5_C1_0(2,3,1);S2F4_B5_C1_0(2,3,2);S2F4_B5_C1_0(2,3,3);}
 }else{
 DO4(S2F4_H0_R4_0);
 if ((r0_0>>5)&1u){S2F4_B5_C0_1(0,1,0);S2F4_B5_C0_1(0,1,1);S2F4_B5_C0_1(0,1,2);S2F4_B5_C0_1(0,1,3);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,0);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,1);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,2);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,3);}
 else{S2F4_B5_C0_0(0,1,0);S2F4_B5_C0_0(0,1,1);S2F4_B5_C0_0(0,1,2);S2F4_B5_C0_0(0,1,3);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,0);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,1);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,2);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,3);}
 }
 if ((r0_0>>6)&1u){S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,0);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,1);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,2);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,3);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,0);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,1);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,2);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,3);}
 else{S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,0);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,1);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,2);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,3);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,0);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,1);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,2);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,3);}
 }else{
 DO4(S2F4_H1_C);
 if ((r0_0>>4)&1u){
 DO4(S2F4_H1_R4_1);
 if ((r0_0>>5)&1u){S2F4_B5_C1_1(0,1,0);S2F4_B5_C1_1(0,1,1);S2F4_B5_C1_1(0,1,2);S2F4_B5_C1_1(0,1,3);}
 else{S2F4_B5_C1_0(0,1,0);S2F4_B5_C1_0(0,1,1);S2F4_B5_C1_0(0,1,2);S2F4_B5_C1_0(0,1,3);}
 if ((r0_1>>5)&1u){S2F4_B5_C0_1(2,3,0);S2F4_B5_C0_1(2,3,1);S2F4_B5_C0_1(2,3,2);S2F4_B5_C0_1(2,3,3);}
 else{S2F4_B5_C0_0(2,3,0);S2F4_B5_C0_0(2,3,1);S2F4_B5_C0_0(2,3,2);S2F4_B5_C0_0(2,3,3);}
 }else{
 DO4(S2F4_H1_R4_0);
 if ((r0_0>>5)&1u){S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,0);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,1);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,2);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,0,1,3);}
 else{S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,0);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,1);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,2);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,0,1,3);}
 if ((r0_1>>5)&1u){S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,0);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,1);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,2);S2F4_HA2_1(u16,c16,z16,c17,S2P_P27,u27,2,3,3);}
 else{S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,0);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,1);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,2);S2F4_HA2_0(u16,c16,z16,c17,S2P_P27,u27,2,3,3);}
 }
 if ((r0_0>>6)&1u){S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,0);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,1);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,2);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,0,1,3);}
 else{S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,0);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,1);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,2);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,0,1,3);}
 if ((r0_1>>6)&1u){S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,0);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,1);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,2);S2F4_HA2_1(u17,c17,z17,c18t,S2P_P28,u28,2,3,3);}
 else{S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,0);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,1);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,2);S2F4_HA2_0(u17,c17,z17,c18t,S2P_P28,u28,2,3,3);}
 }
 DO4_D(S2F4_MID);
 if (cat4 == 0u || cat4 == 2u){
 DO4(S2F4_C02_C12);
 if ((r0_0>>1)&1u){S2F4_C_OR(u12,c12,c13,e23,e27_0,0);S2F4_C_OR(u12,c12,c13,e23,e27_0,1);S2F4_C_OR(u12,c12,c13,e23,e27_0,2);S2F4_C_OR(u12,c12,c13,e23,e27_0,3);}
 else{S2F4_C_AND(u12,c12,c13,0);S2F4_C_AND(u12,c12,c13,1);S2F4_C_AND(u12,c12,c13,2);S2F4_C_AND(u12,c12,c13,3);}
 if ((r0_0>>2)&1u){S2F4_C_OR(u13,c13,c14t,e24,e28_0,0);S2F4_C_OR(u13,c13,c14t,e24,e28_0,1);S2F4_C_OR(u13,c13,c14t,e24,e28_0,2);S2F4_C_OR(u13,c13,c14t,e24,e28_0,3);}
 else{S2F4_C_AND(u13,c13,c14t,0);S2F4_C_AND(u13,c13,c14t,1);S2F4_C_AND(u13,c13,c14t,2);S2F4_C_AND(u13,c13,c14t,3);}
 }else{
 DO4(S2F4_C13_C12);
 u256_t r12_0,r12_1,r12_2,r12_3;if ((r0_0>>1)&1u){r12_0=S2P_p_0;r12_1=S2P_p_1;r12_2=S2P_p_2;r12_3=S2P_p_3;}else{r12_0=np_0;r12_1=np_1;r12_2=np_2;r12_3=np_3;}
 S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,0);S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,1);S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,2);S2F4_C_MAJ(r12,u12,c12,c13,e23,e27_0,3);
 if ((dl_0>>2)&1u){
 u256_t r13_0,r13_1,r13_2,r13_3;if ((r0_0>>2)&1u){r13_0=S2P_p_0;r13_1=S2P_p_1;r13_2=S2P_p_2;r13_3=S2P_p_3;}else{r13_0=np_0;r13_1=np_1;r13_2=np_2;r13_3=np_3;}
 S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,0);S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,1);S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,2);S2F4_C_MAJ(r13,u13,c13,c14t,e24,e28_0,3);
 }else if ((r0_0>>2)&1u){S2F4_C_OR(u13,c13,c14t,e24,e28_0,0);S2F4_C_OR(u13,c13,c14t,e24,e28_0,1);S2F4_C_OR(u13,c13,c14t,e24,e28_0,2);S2F4_C_OR(u13,c13,c14t,e24,e28_0,3);}
 else{S2F4_C_AND(u13,c13,c14t,0);S2F4_C_AND(u13,c13,c14t,1);S2F4_C_AND(u13,c13,c14t,2);S2F4_C_AND(u13,c13,c14t,3);}
 }
 DO4_D(S2_FIN_A);
 if ((r0_0>>11)&1u){NOT4(b22_0);}if ((r0_0>>12)&1u){NOT4(e23);}if ((r0_0>>13)&1u){NOT4(e24);}if ((r0_0>>14)&1u){NOT4(e25_0);}
 if ((r0_0>>15)&1u){NOT4(e26_0);}if ((r0_0>>16)&1u){NOT4(e27_0);}if ((r0_0>>17)&1u){NOT4(e28_0);}if ((r0_0>>18)&1u){NOT4(e29_0);}
 DO4_D(S2_FIN_B);
 DO4_D(S2F4_INIT_BD);
 S2F4_STEP(11,u22_0,u22_1,u22_2,u22_3,S2F4_S11);
 S2F4_STEP(12,u23_0,u23_1,u23_2,u23_3,S2F4_S12);
 S2F4_STEP(13,u24_0,u24_1,u24_2,u24_3,S2F4_S13);
 S2F4_STEP(14,u25_0,u25_1,u25_0,u25_1,S2F4_S14);
 S2F4_STEP(15,u26_0,u26_1,u26_2,u26_3,S2F4_S15);
 S2F4_STEP(16,u27_0,u27_1,u27_2,u27_3,S2F4_S16);
 S2F4_STEP(17,u28_0,u28_1,u28_2,u28_3,S2F4_S17);
 DO4(S2F4_OUT);
}
#define S2M4_DL3_P01(B) \
 c14_0_##B=vx(S2P_p_##B,S2M_z14_0_##B);c15_0_##B=va(S2P_p_##B,c14_0_##B);c14_1_##B=vxn(S2P_p_##B,z14_1_##B);c15_1_##B=vo(S2P_p_##B,c14_1_##B);\
 c14_2_##B=vx(np_##B,S2M_z14_0_##B);c15_2_##B=va(np_##B,c14_2_##B);c14_3_##B=vxn(np_##B,z14_1_##B);c15_3_##B=vo(np_##B,c14_3_##B)
#define S2M4_DL3_P23(B) \
 c14_0_##B=vx(np_##B,S2M_z14_0_##B);c15_0_##B=va(np_##B,c14_0_##B);c14_1_##B=vxn(np_##B,z14_1_##B);c15_1_##B=vo(np_##B,c14_1_##B);\
 c14_2_##B=vx(S2P_p_##B,S2M_z14_0_##B);c15_2_##B=va(S2P_p_##B,c14_2_##B);c14_3_##B=vxn(S2P_p_##B,z14_1_##B);c15_3_##B=vo(S2P_p_##B,c14_3_##B)
#define S2M4_FA2(rv,u,ci,z,co,P,uu,s0,s1,B) do { \
 u256_t _pr=vx(P##_##B,rv##_##B);\
 FA256(rv##_##B,u##_0_##B,ci##_##s0##_##B,z##_##s0##_##B,co##_##s0##_##B);\
 FA256(rv##_##B,u##_1_##B,ci##_##s1##_##B,z##_##s1##_##B,co##_##s1##_##B);\
 uu##_##s0##_##B=vx(_pr,ci##_##s0##_##B);uu##_##s1##_##B=vx(_pr,ci##_##s1##_##B);\
}while (0)
#define S2M4_STEP_DL2(r0v,dlv,bit,u,ci,z,co,P,uu,s0,s1) do { \
 if ((dlv>>bit)&1u){\
 if ((r0v>>bit)&1u){S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,0);S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,1);S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,2);S2M4_FA2(S2P_p,u,ci,z,co,P,uu,s0,s1,3);}\
 else{S2M4_FA2(np,u,ci,z,co,P,uu,s0,s1,0);S2M4_FA2(np,u,ci,z,co,P,uu,s0,s1,1);S2M4_FA2(np,u,ci,z,co,P,uu,s0,s1,2);S2M4_FA2(np,u,ci,z,co,P,uu,s0,s1,3);}\
 }else if ((r0v>>bit)&1u){S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,0);S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,1);S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,2);S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,3);}\
 else{S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,0);S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,1);S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,2);S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,3);}\
}while (0)
#define S2M4_STEP_HA2(r0v,bit,u,ci,z,co,P,uu,s0,s1) do { \
 if ((r0v>>bit)&1u){S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,0);S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,1);S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,2);S2F4_HA2_1(u,ci,z,co,P,uu,s0,s1,3);}\
 else{S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,0);S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,1);S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,2);S2F4_HA2_0(u,ci,z,co,P,uu,s0,s1,3);}\
}while (0)
NOINLINE void eval_stage2_4s_mid_4blk(u32 r0_0,u32 r0_1,u32 dl_0,u32 dl_1){
 mid_eda_sc_4blk((r0_0 >> 7) & 0xfu);
 DO4_D(S2F4_PRE);
 if ((r0_0 >> 3) & 1u){
 DO4(S2M4_DL3_P01);
 S2M4_STEP_HA2(r0_0,4,u15,c15,z15,c16,S2P_P26,u26,0,1);
 S2M4_STEP_HA2(r0_0,5,u16,c16,z16,c17,S2P_P27,u27,0,1);
 S2M4_STEP_HA2(r0_0,6,u17,c17,z17,c18t,S2P_P28,u28,0,1);
 S2M4_STEP_DL2(r0_1,dl_1,4,u15,c15,z15,c16,S2P_P26,u26,2,3);
 S2M4_STEP_DL2(r0_1,dl_1,5,u16,c16,z16,c17,S2P_P27,u27,2,3);
 S2M4_STEP_DL2(r0_1,dl_1,6,u17,c17,z17,c18t,S2P_P28,u28,2,3);
 }else{
 DO4(S2M4_DL3_P23);
 S2M4_STEP_DL2(r0_0,dl_0,4,u15,c15,z15,c16,S2P_P26,u26,0,1);
 S2M4_STEP_DL2(r0_0,dl_0,5,u16,c16,z16,c17,S2P_P27,u27,0,1);
 S2M4_STEP_DL2(r0_0,dl_0,6,u17,c17,z17,c18t,S2P_P28,u28,0,1);
 S2M4_STEP_HA2(r0_1,4,u15,c15,z15,c16,S2P_P26,u26,2,3);
 S2M4_STEP_HA2(r0_1,5,u16,c16,z16,c17,S2P_P27,u27,2,3);
 S2M4_STEP_HA2(r0_1,6,u17,c17,z17,c18t,S2P_P28,u28,2,3);
 }
 DO4_D(S2F4_MID);
 DO4(S2F4_C13_C12);
 S2F4_C_MAJ(np,u12,c12,c13,e23,e27_0,0);S2F4_C_MAJ(np,u12,c12,c13,e23,e27_0,1);
 S2F4_C_MAJ(np,u12,c12,c13,e23,e27_0,2);S2F4_C_MAJ(np,u12,c12,c13,e23,e27_0,3);
 S2F4_C_MAJ(np,u13,c13,c14t,e24,e28_0,0);S2F4_C_MAJ(np,u13,c13,c14t,e24,e28_0,1);
 S2F4_C_MAJ(np,u13,c13,c14t,e24,e28_0,2);S2F4_C_MAJ(np,u13,c13,c14t,e24,e28_0,3);
 DO4_D(S2_FIN_A);
 if ((r0_0>>11)&1u){NOT4(b22_0);}if ((r0_0>>12)&1u){NOT4(e23);}if ((r0_0>>13)&1u){NOT4(e24);}if ((r0_0>>14)&1u){NOT4(e25_0);}
 if ((r0_0>>15)&1u){NOT4(e26_0);}if ((r0_0>>16)&1u){NOT4(e27_0);}if ((r0_0>>17)&1u){NOT4(e28_0);}if ((r0_0>>18)&1u){NOT4(e29_0);}
 DO4_D(S2_FIN_B);
 DO4_D(S2F4_INIT_BD);
 S2F4_STEP(11,u22_0,u22_1,u22_2,u22_3,S2F4_S11);
 S2F4_STEP(12,u23_0,u23_1,u23_2,u23_3,S2F4_S12);
 S2F4_STEP(13,u24_0,u24_1,u24_2,u24_3,S2F4_S13);
 S2F4_STEP(14,u25_0,u25_1,u25_0,u25_1,S2F4_S14);
 S2F4_STEP(15,u26_0,u26_1,u26_2,u26_3,S2F4_S15);
 S2F4_STEP(16,u27_0,u27_1,u27_2,u27_3,S2F4_S16);
 S2F4_STEP(17,u28_0,u28_1,u28_2,u28_3,S2F4_S17);
 DO4(S2F4_OUT);
}
ALWAYS_INLINE u32 scalar_reconstruct_y_v5(u16 a2_lo,u16 d_lo,u32 hi19,u1 u14,u32 C_w2,u32 const2){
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
NOINLINE int run_full_r39_test(u32 a0,u32 a1,u32 a2,u32 a3,u8 cv_tag){
 if (get_cv_done(cv_tag)){return 0;}
 if (CNT_S18_HIT >= CAP_S18_HIT){return CAP_ABORT;}CNT_S18_HIT++;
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
 u32 m0=e0 - cv3 - cv7 - S1(cv4) - ch32(cv4,cv5,cv6) - 0x428a2f98u;
 u32 m1=e1 - cv2 - cv6 - S1(e0)  - ch32(e0,cv4,cv5)  - 0x71374491u;
 u32 m2=e2 - cv1 - cv5 - S1(e1)  - ch32(e1,e0,cv4)   - 0xb5c0fbcfu;
 u32 m3=e3 - cv0 - cv4 - S1(e2)  - ch32(e2,e1,e0)    - 0xe9b5dba5u;
 u32 m4=e4 - a0  - e0  - S1(e3)  - ch32(e3,e2,e1)    - 0x3956c25bu;
 u32 m5=e5 - a1  - e1  - S1(e4)  - ch32(e4,e3,e2)    - 0x59f111f1u;
 u32 m6=e6 - a2  - e2  - S1(e5)  - ch32(e5,e4,e3)    - 0x923f82a4u;
 u32 m7=e7 - a3  - e3  - S1(e6)  - ch32(e6,e5,e4)    - 0xab1c5ed5u;
 u32 m8=CORE_E8  - CORE_A4 - e4 - S1(e7)       - ch32(e7,e6,e5)           - 0xd807aa98u;
 u32 m9=CORE_E9  - CORE_A5 - e5 - S1(CORE_E8)  - ch32(CORE_E8,e7,e6)      - 0x12835b01u;
 u32 m10=CORE_E10 - CORE_A6 - e6 - S1(CORE_E9)  - ch32(CORE_E9,CORE_E8,e7) - 0x243185beu;
 u32 m11=CORE_E11 - CORE_A7 - e7 - S1(CORE_E10) - ch32(CORE_E10,CORE_E9,CORE_E8) - 0x550c7dc3u;
 u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));
 u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
 u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));
 u256_t my8=u256_mk4(pk2(m8+0x40000000u,m9+0xf7801000u),pk2(m10+0xc0000000u,m11+0x0601dcd4u),
 pk2(CORE_W12+0xffefe800u,CORE_W13),pk2(CORE_W14,CORE_W15));
 u256_t dx=compress39_reg(cvw,m07,mx8),dy=compress39_reg(cvw,m07,my8);
 set_cv_done(cv_tag);
 u1 hit=not1(u256_nz(vx(dx,dy)));
 OUTBUF_0.w0=select64(hit,CV_B0_CUR.b0_lo.w0,OUTBUF_0.w0);OUTBUF_0.w1=select64(hit,CV_B0_CUR.b0_lo.w1,OUTBUF_0.w1);OUTBUF_0.w2=select64(hit,CV_B0_CUR.b0_lo.w2,OUTBUF_0.w2);OUTBUF_0.w3=select64(hit,CV_B0_CUR.b0_lo.w3,OUTBUF_0.w3);
 OUTBUF_1.w0=select64(hit,CV_B0_CUR.b0_hi.w0,OUTBUF_1.w0);OUTBUF_1.w1=select64(hit,CV_B0_CUR.b0_hi.w1,OUTBUF_1.w1);OUTBUF_1.w2=select64(hit,CV_B0_CUR.b0_hi.w2,OUTBUF_1.w2);OUTBUF_1.w3=select64(hit,CV_B0_CUR.b0_hi.w3,OUTBUF_1.w3);
 OUTBUF_2.w0=select64(hit,m07.w0,OUTBUF_2.w0);OUTBUF_2.w1=select64(hit,m07.w1,OUTBUF_2.w1);OUTBUF_2.w2=select64(hit,m07.w2,OUTBUF_2.w2);OUTBUF_2.w3=select64(hit,m07.w3,OUTBUF_2.w3);
 OUTBUF_3.w0=select64(hit,mx8.w0,OUTBUF_3.w0);OUTBUF_3.w1=select64(hit,mx8.w1,OUTBUF_3.w1);OUTBUF_3.w2=select64(hit,mx8.w2,OUTBUF_3.w2);OUTBUF_3.w3=select64(hit,mx8.w3,OUTBUF_3.w3);
 OUTBUF_4.w0=select64(hit,CV_B0_CUR.b0_lo.w0,OUTBUF_4.w0);OUTBUF_4.w1=select64(hit,CV_B0_CUR.b0_lo.w1,OUTBUF_4.w1);OUTBUF_4.w2=select64(hit,CV_B0_CUR.b0_lo.w2,OUTBUF_4.w2);OUTBUF_4.w3=select64(hit,CV_B0_CUR.b0_lo.w3,OUTBUF_4.w3);
 OUTBUF_5.w0=select64(hit,CV_B0_CUR.b0_hi.w0,OUTBUF_5.w0);OUTBUF_5.w1=select64(hit,CV_B0_CUR.b0_hi.w1,OUTBUF_5.w1);OUTBUF_5.w2=select64(hit,CV_B0_CUR.b0_hi.w2,OUTBUF_5.w2);OUTBUF_5.w3=select64(hit,CV_B0_CUR.b0_hi.w3,OUTBUF_5.w3);
 OUTBUF_6.w0=select64(hit,m07.w0,OUTBUF_6.w0);OUTBUF_6.w1=select64(hit,m07.w1,OUTBUF_6.w1);OUTBUF_6.w2=select64(hit,m07.w2,OUTBUF_6.w2);OUTBUF_6.w3=select64(hit,m07.w3,OUTBUF_6.w3);
 OUTBUF_7.w0=select64(hit,my8.w0,OUTBUF_7.w0);OUTBUF_7.w1=select64(hit,my8.w1,OUTBUF_7.w1);OUTBUF_7.w2=select64(hit,my8.w2,OUTBUF_7.w2);OUTBUF_7.w3=select64(hit,my8.w3,OUTBUF_7.w3);
 if (hit){return FOUND;}
 return 0;
}
NOINLINE int filter_step18_good_pair(u32 a0,u32 a1,u32 a2,u32 a3,u32 y_m2,u32 w11,u8 tr,u8 cv_tag,u8 plane){
 if (tr == 1u){
 if (CNT_G1 >= CAP_G1){return CAP_ABORT;}CNT_G1++;
 if (plane == 0u){CNT_P_G1_0++;}else if (plane == 1u){CNT_P_G1_1++;}else if (plane == 2u){CNT_P_G1_2++;}else{CNT_P_G1_3++;}
 }else{
 if (CNT_G2 >= CAP_G2){return CAP_ABORT;}CNT_G2++;
 if (plane == 0u){CNT_P_G2_0++;}else if (plane == 1u){CNT_P_G2_1++;}else if (plane == 2u){CNT_P_G2_2++;}else{CNT_P_G2_3++;}
 }
 u32 e0=a0 + CV_CUR.ce0;
 u32 e1=a1 + CV_CUR.cv2 - S0(a0) - maj32(a0,CV_CUR.cv0,CV_CUR.cv1);
 u32 e2=a2 + CV_CUR.cv1 - S0(a1) - maj32(a1,a0,CV_CUR.cv0);
 u32 m3=a3 - S0(a2) - maj32(a2,a1,a0) - CV_CUR.cv4 - S1(e2) - ch32(e2,e1,e0) - 0xe9b5dba5u;
 u32 w18=S1_G16 + w11 + s0(m3) + y_m2;
 u32 e18=E18_BASE_0 + w18;
 if ((e18 & 0x80829d01u) != 0x00020000u){return 0;}
 if (CNT_S18_E9 >= CAP_S18_E9){return CAP_ABORT;}CNT_S18_E9++;
 u32 a18=A18_BASE_0 + w18;
 u32 a18p=a18 + 0xc0000000u;
 u32 dch19=ch32(e18,CORE_E17P_0,CORE_E16P) - ch32(e18,CORE_E17_0,CORE_E16);
 u32 dt1_19=CORE_DE15 + dch19;
 if ((CORE_DA15 + dt1_19) != 0xfff80020u){return 0;}
 u32 dt2_19=(S0(a18p) - S0(a18)) + (maj32(a18p,CORE_A17_0,CORE_A16P) - maj32(a18,CORE_A17_0,CORE_A16));
 if ((dt1_19 + dt2_19) != 0u){return 0;}
 return run_full_r39_test(a0,a1,a2,a3,cv_tag);
}
NOINLINE int stage3_check_y(u32 y,u32 cw2,u32 cn2,u32 fib,u32 a0s,u32 a1,u8 cv_tag,u8 plane){
 if (CNT_S2Y >= CAP_S2Y){return CAP_ABORT;}CNT_S2Y++;
 u32 a2=y - cw2;
 u32 kp=cn2 - (s0(y) - y);
 if (!f10_ok(kp - a2)){return 0;}
 u32 b1=(kp >> 1) & 1u,b2=(kp >> 2) & 1u;
 u32 b5=(kp >> 5) & 1u,b7=(kp >> 7) & 1u,b9=(kp >> 9) & 1u,b14=(kp >> 14) & 1u;
 if (b1){if (CNT_F10_16 >= CAP_F10_16){return CAP_ABORT;}CNT_F10_16++;}
 else{if (CNT_F10_8  >= CAP_F10_8){return CAP_ABORT;}CNT_F10_8++;}
 u32 w7b=b5 ^ b7,w9b=((b5 | b7) ^ b9 ^ 1u);
 u32 wbase=0x16a83440u | b1 | (b5 << 3) | (b5 << 5) | (w7b << 7) | (w9b << 9) | (b14 << 14) | ((b14 ^ 1u) << 15);
 u32 t0=(0u - (kp & 0xc0000000u));
 u32 t1=(t0 - 0x20000000u) & 0xe0000000u;
 u32 w1_lo=b1 ? 0u : (b2 ^ 1u),w1_hi=b1 ? 1u : w1_lo;
 for (u32 w1i=w1_lo;w1i <= w1_hi;w1i++){
 for (u32 ti=0u;ti < 2u;ti++){
 u32 tv=ti ? t1 : t0;
 for (u32 i18=0u;i18 < 2u;i18++){
 for (u32 i22=0u;i22 < 2u;i22++){
 u32 w11=wbase | (w1i << 1) | tv | (i18 << 18) | (i22 << 22);
 u32 a3=CA3_BASE - w11;
 u32 e7=a3 + E7_BASE;
 u32 e6=a2 + C_E6_BASE - maj32(CORE_A5,CORE_A4,a3);
 if (((e6 ^ e7) >> 30) & 1u){continue;}
 if ((maj32(CORE_A4,a3,a2) - ch32(CORE_E8,e7,e6)) != fib){continue;}
 if (CNT_F10_HIT >= CAP_F10_HIT){return CAP_ABORT;}CNT_F10_HIT++;
 u32 e4=a0s + CORE_A4 - S0(a3) - maj32(a3,a2,a1);
 u32 e5=a1 + CORE_A5 - S0(CORE_A4) - maj32(CORE_A4,a3,a2);
 u32 w8=CORE_E8 - CORE_A4 - e4 - S1(e7) - ch32(e7,e6,e5) - 0xd807aa98u;
 if (!f8_ok(w8)){continue;}
 int tr=f11_tier(w11);
 if (tr != 0){
 int rc=filter_step18_good_pair(a0s,a1,a2,a3,y,w11,(u8)tr,cv_tag,plane);
 if (rc != 0){return rc;}
 }
 }
 }
 }
 }
 return 0;
}
#define DRAIN_S2_Q16(W, SH) do { \
 u16 hq=(u16)((hm >> (SH)) & 0xffffULL);\
 while (hq != 0u){\
 u16 l4=ctz16(hq);hq=and16(hq,sub16(hq,1u));\
 u16 a2_lo=((u16)pick16_b((u16)(S2D_a0.W>>(SH)),l4)<<0u)|((u16)pick16_b((u16)(S2D_a1.W>>(SH)),l4)<<1u)|((u16)pick16_b((u16)(S2D_a2.W>>(SH)),l4)<<2u)|((u16)pick16_b((u16)(S2D_a3.W>>(SH)),l4)<<3u)|((u16)pick16_b((u16)(S2D_a4.W>>(SH)),l4)<<4u)|((u16)pick16_b((u16)(S2D_a5.W>>(SH)),l4)<<5u)|((u16)pick16_b((u16)(S2D_a6.W>>(SH)),l4)<<6u)|((u16)pick16_b((u16)(S2D_a7.W>>(SH)),l4)<<7u)|((u16)pick16_b((u16)(S2D_a8.W>>(SH)),l4)<<8u)|((u16)pick16_b((u16)(S2D_a9.W>>(SH)),l4)<<9u)|((u16)pick16_b((u16)(S2D_a10.W>>(SH)),l4)<<10u);\
 u16 d_lo=(u16)((a2_lo&1u)^1u)|((u16)pick16_b((u16)(S2D_d1.W>>(SH)),l4)<<1u)|((u16)pick16_b((u16)(S2D_d2.W>>(SH)),l4)<<2u)|((u16)pick16_b((u16)(S2D_d3.W>>(SH)),l4)<<3u)|((u16)pick16_b((u16)(S2D_d4.W>>(SH)),l4)<<4u)|((u16)pick16_b((u16)(S2D_d5.W>>(SH)),l4)<<5u)|((u16)pick16_b((u16)(S2D_d6.W>>(SH)),l4)<<6u)|((u16)pick16_b((u16)(S2D_d7.W>>(SH)),l4)<<7u)|((u16)pick16_b((u16)(S2D_d8.W>>(SH)),l4)<<8u)|((u16)pick16_b((u16)(S2D_d9.W>>(SH)),l4)<<9u)|((u16)pick16_b((u16)(S2D_d10.W>>(SH)),l4)<<10u)|((u16)pick16_b((u16)(S2D_d11.W>>(SH)),l4)<<11u);\
 u32 y=scalar_reconstruct_y_v5(a2_lo,d_lo,hi19,u14,cw2,cn2);\
 int rc=stage3_check_y(y,cw2,cn2,fib,a0s,a1,cv_tag,plane);\
 if (rc != 0){return rc;}\
 }\
}while (0)
NOINLINE int process_s2_stream_v54(u256_t hmask,u32 hi19,u1 u14,u32 cw2,u32 cn2,u32 fib,u32 a0s,u32 a1,u8 cv_tag,u8 plane){
 if (CNT_S2_STR >= CAP_S2_STR){return CAP_ABORT;}CNT_S2_STR++;
 if (hmask.w0 != 0ULL){if (CNT_S2_LIMB >= CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;u64 hm=hmask.w0;DRAIN_S2_Q16(w0,0u);DRAIN_S2_Q16(w0,16u);DRAIN_S2_Q16(w0,32u);DRAIN_S2_Q16(w0,48u);}
 if (hmask.w1 != 0ULL){if (CNT_S2_LIMB >= CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;u64 hm=hmask.w1;DRAIN_S2_Q16(w1,0u);DRAIN_S2_Q16(w1,16u);DRAIN_S2_Q16(w1,32u);DRAIN_S2_Q16(w1,48u);}
 if (hmask.w2 != 0ULL){if (CNT_S2_LIMB >= CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;u64 hm=hmask.w2;DRAIN_S2_Q16(w2,0u);DRAIN_S2_Q16(w2,16u);DRAIN_S2_Q16(w2,32u);DRAIN_S2_Q16(w2,48u);}
 if (hmask.w3 != 0ULL){if (CNT_S2_LIMB >= CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;u64 hm=hmask.w3;DRAIN_S2_Q16(w3,0u);DRAIN_S2_Q16(w3,16u);DRAIN_S2_Q16(w3,32u);DRAIN_S2_Q16(w3,48u);}
 return 0;
}
#define LOAD_S2D_BLK(B) do { \
 S2D_a0=CUR_B##B##_A0;S2D_a1=CUR_B##B##_A1;S2D_a2=CUR_B##B##_A2;S2D_a3=CUR_B##B##_A3;S2D_a4=CUR_B##B##_A4;S2D_a5=CUR_B##B##_A5;S2D_a6=CUR_B##B##_A6;S2D_a7=CUR_B##B##_A7;S2D_a8=CUR_B##B##_A8;S2D_a9=CUR_B##B##_A9;S2D_a10=CUR_B##B##_A10;\
 S2D_d1=CUR_B##B##_D1;S2D_d2=CUR_B##B##_D2;S2D_d3=CUR_B##B##_D3;S2D_d4=CUR_B##B##_D4;S2D_d5=CUR_B##B##_D5;S2D_d6=CUR_B##B##_D6;S2D_d7=CUR_B##B##_D7;S2D_d8=CUR_B##B##_D8;S2D_d9=CUR_B##B##_D9;S2D_d10=CUR_B##B##_D10;S2D_d11=CUR_B##B##_D11;\
}while (0)
#define DRAIN_4S_BLK_RAW(B) do { \
 if (u256_nz(S2_H0_##B)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(S2_H0_##B,HI19_0_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
 if (u256_nz(S2_H1_##B)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(S2_H1_##B,HI19_0_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
 if (u256_nz(S2_H2_##B)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(S2_H2_##B,HI19_1_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
 if (u256_nz(S2_H3_##B)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(S2_H3_##B,HI19_1_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
}while (0)
#define DRAIN_4S_BLK_MASK(B, VM) do { \
 u256_t _m0=va(S2_H0_##B,(VM)),_m1=va(S2_H1_##B,(VM)),_m2=va(S2_H2_##B,(VM)),_m3=va(S2_H3_##B,(VM));\
 if (u256_nz(_m0)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(_m0,HI19_0_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
 if (u256_nz(_m1)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(_m1,HI19_0_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
 if (u256_nz(_m2)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(_m2,HI19_1_R,0u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
 if (u256_nz(_m3)){LOAD_S2D_BLK(B);int rc=process_s2_stream_v54(_m3,HI19_1_R,1u,cw2,cn2,fib,a0s,a1,cv_tag,plane);if (rc!=0){return rc;}}\
}while (0)
NOINLINE int handle_true_claw(u32 f0,u32 u,u16 a0_idx,u8 cv_tag,u8 plane){
 if (CNT_S15_D19 >= CAP_S15_D19){return CAP_ABORT;}CNT_S15_D19++;
 load_cv_slot(cv_tag);
 u32 a0s=CV_CUR.c9 - pat_wire_p(a0_idx,plane);
 u32 e0s=a0s + CV_CUR.ce0;
 u32 s0a=S0(a0s),mja=maj32(a0s,CV_CUR.cv0,CV_CUR.cv1);
 u32 s1e=S1(e0s),che=ch32(e0s,CV_CUR.cv4,CV_CUR.cv5);
 u32 Xv=CV_CUR.cx0 + s0a + mja + s1e + che - a0s;
 u32 x32=Xv - f0;
 u32 df32=(s0(u) - u) - x32;
 if ((df32 & 0xbfffffffu) != 0u){return 0;}
 if (CNT_CLAW >= CAP_CLAW){return CAP_ABORT;}CNT_CLAW++;
 u32 fib=f0 | ((df32 >> 30) ? 0xc0000000u : 0u);
 u32 a1=u - (CV_CUR.ch0 - s0a - mja - s1e - che);
 u32 e1=CV_CUR.cv2 + a1 - s0a - mja;
 u32 cw2=0u - S0(a1) - maj32(a1,a0s,CV_CUR.cv0) - CV_CUR.cv5 - S1(e1) - ch32(e1,e0s,CV_CUR.cv4) - 0xb5c0fbcfu;
 u32 cn2=CORE_G17 - S1_W15 - u - cw2;
 u32 c2h=(cn2 >> 11) & 0x7ffffu;
 u32 r0_0=(c2h - HI19_0_R) & 0x7ffffu,r0_1=(c2h - HI19_1_R) & 0x7ffffu;
 u32 dl_0=r0_0 ^ ((r0_0 - 1u) & 0x7ffffu),dl_1=r0_1 ^ ((r0_1 - 1u) & 0x7ffffu);
 u8 cat4;
 if ((r0_0 & 0x7fu) == 0u || (r0_1 & 0x7fu) == 0u){
 cat4=6u;if (CNT_S2_SLOW >= CAP_S2_SLOW){return CAP_ABORT;}CNT_S2_SLOW++;
 }else if ((r0_0 & 0x78u) == 0x78u){
 cat4=5u;if (CNT_S2_MID >= CAP_S2_MID){return CAP_ABORT;}CNT_S2_MID++;
 }else if ((r0_0 & 7u) == 0u){
 cat4=4u;if (CNT_S2_4SMID >= CAP_S2_4SMID){return CAP_ABORT;}CNT_S2_4SMID++;
 }else if ((r0_0 & 1u) != 0u){
 cat4=(r0_0 & 8u) ? 2u : 0u;
 if (CNT_S2_C02 >= CAP_S2_C02){return CAP_ABORT;}CNT_S2_C02++;
 }else{
 cat4=(r0_0 & 8u) ? 3u : 1u;
 if (CNT_S2_C13 >= CAP_S2_C13){return CAP_ABORT;}CNT_S2_C13++;
 }
 s2_prefix_4blk(cw2,cn2);
 if (cat4 <= 3u){
 eval_stage2_4s_fast_4blk(cat4,r0_0,r0_1,dl_0);
 }else if (cat4 == 4u){
 eval_stage2_4s_mid_4blk(r0_0,r0_1,dl_0,dl_1);
 }else if (cat4 == 5u){
 u8 c2_0=(r0_0 & 1u) ? 0u : 1u;
 u8 c2_1=(r0_1 & 1u) ? 0u : 1u;
 eval_stage2_2s_fast_half_4blk(c2_0,r0_0,dl_0,0u);
 eval_stage2_2s_fast_half_4blk(c2_1,r0_1,dl_1,1u);
 }else{
 eval_stage2_2s_slow_half_4blk(r0_0,dl_0,0u);
 eval_stage2_2s_slow_half_4blk(r0_1,dl_1,1u);
 }
 DRAIN_4S_BLK_RAW(0);
 DRAIN_4S_BLK_RAW(1);
 DRAIN_4S_BLK_RAW(2);
 DRAIN_4S_BLK_MASK(3,CUR_B3_VMASK);
 return 0;
}
#define X(a,b) x1((a),(b))
#define A(a,b) a1((a),(b))
#define L(a,b) a1(not1(a),(b))
#define R(a,b) a1((a),not1(b))
#define K(a,b) a1(not1(a),not1(b))
#define O(a,b) o1((a),(b))
#define P(a,b) o1(not1(a),(b))
#define Q(a,b) o1((a),not1(b))
#define M(a,b) o1(not1(a),not1(b))
#define B0(v,SH) ((u32)(v)<<(SH))
#define B1(v,SH) ((u32)not1(v)<<(SH))
#define RU4_P1_B0 \
 u1 aa=X(x,q2),ab=X(v,q0),ac=X(v,q1),ad=A(ab,ac),ae=X(v,ad),af=K(ae,w),ag=X(x,af),ah=R(aa,ag),ai=X(y,ah),aj=X(x,q0),ak=X(ai,aj),al=A(a,q3),am=X(b,al),an=X(q2,am),ao=X(ak,an),ap=X(q3,ao),aq=X(w,ad),ar=X(q1,aq),as=X(e,ar),at=X(ap,as),au=C(at,e),av=X(q1,ak),aw=X(v,av),ax=X(h,aw),ay=K(h,ax),az=X(i,ay),ba=X(u,az),bb=X(n,ba),bc=X(ao,bb),bd=X(a,v),be=X(s,ar),bf=X(bd,be);\
 u1 bg=X(an,bf),bh=C(bg,s),bi=R(t,bh),bj=X(t,v),bk=X(bh,bj),bl=X(bi,bk),bm=X(bc,bl),bn=R(bm,n),bo=X(o,bn),bp=X(ao,bd),bq=X(bo,bp),br=X(ak,ar),bs=X(l,br),bt=D(bq,bs),bu=X(au,bt),bv=X(f,q3),bw=X(ak,az),bx=X(bv,bw),by=X(bk,bx),bz=X(f,au),ca=R(by,bz),cb=X(ca,bo),cc=X(g,q3),cd=X(ai,cc),ce=X(x,cd),cf=X(an,ce),cg=X(cb,cf),ch=X(au,cg),ci=X(bu,bk),cj=X(l,m),ck=X(j,cj),cl=X(bv,ck);\
 u1 cm=X(ar,ag),cn=X(cl,cm),co=X(ci,cn),cp=R(ch,co),cq=X(bh,cp),cr=X(bu,cq),cs=X(bu,cb),ct=X(bi,ba),cu=X(cs,ct),cv=X(c,cj),cw=X(af,cv),cx=X(cd,cw),cy=X(cu,cx),cz=X(az,ce),da=X(aq,cz),db=X(j,k),dc=X(bj,db),dd=X(cj,dc),de=X(dd,cr),df=X(de,cb),dg=X(da,df),dh=E(cy,dg),di=X(ca,dh),dj=X(bo,di),dk=X(cr,dj),dl=X(c,d),dm=X(af,dl),dn=X(ai,ar),dp=X(dm,dn),dq=X(g,dp),dr=X(bj,dq),ds=X(ck,dr);\
 u1 dt=X(dk,ds),du=X(cp,db),dv=A(dt,du),dw=X(dv,bo),dx=X(l,bp),dy=X(k,dx),dz=X(dw,dy),ea=F(bg,s),eb=L(t,ea),ec=X(ea,bj),ed=X(ec,bc),ee=X(eb,ed),ef=K(ee,n),eg=X(o,ef),eh=F(at,e),ei=X(ec,bx),ej=X(f,eh),ek=K(ei,ej),el=X(ek,eg),em=X(el,cf),en=X(eh,em),eo=X(eg,bp),ep=G(eo,bs),eq=X(eh,ep),er=X(eq,ec),es=X(er,cn),et=K(en,es),eu=X(ea,et),ev=X(eu,eq),ew=X(eg,ev),ex=X(eb,eq),ey=X(ex,ba);\
 u1 ez=X(ey,el),fa=X(ez,cx),fb=X(dd,ev),fc=X(fb,el),fd=X(da,fc),fe=E(fa,fd),ff=X(ek,fe),fg=X(ew,ff),fh=X(fg,ds),fi=X(et,db),fj=A(fh,fi),fk=X(fj,eg),fl=X(fk,dy),fm=X(de,di),fn=X(bn,fm),fo=X(aj,dm),fp=X(cc,fo),fq=X(q1,fp),fr=X(an,fq),fs=X(fn,fr),ft=F(fs,bo),fu=X(a,am),fv=X(br,fu),fw=X(o,p),fx=X(fv,fw),fy=X(ft,fx),fz=X(fb,ff),ga=X(ef,fz),gb=X(ga,fr),gc=C(gb,eg),gd=X(gc,fx),ge=X(r,an);\
 u1 gf=X(g,ge),gg=X(fo,gf),gh=X(fm,gg),gi=X(cq,di),gj=X(f,g),gk=X(fo,gj),gl=X(q,dc),gm=X(q1,gl),gn=X(gk,gm),go=X(gi,gn),gp=X(dm,cd),gq=X(p,aq),gr=X(gp,gq),gs=X(fm,gr),gt=A(fv,gs),gu=X(p,q),gv=X(gt,gu),gw=G(go,gv),gx=X(q,r),gy=X(gw,gx),gz=G(gh,gy),ha=X(ge,bf),hb=X(gz,ha),hc=X(fz,gg),hd=X(eu,ff),he=X(hd,gn),hf=X(fz,gr),hg=L(fv,hf),hh=X(hg,gu),hi=D(he,hh),hj=X(hi,gx),hk=D(hc,hj);\
 u1 hl=X(hk,ha),hm=X(q2,fp),hn=X(b,hm),ho=X(fm,hn),hp=X(fz,hn),hq=D(ho,am),hr=X(hq,dg),hs=X(b,c),ht=X(hr,hs),hu=D(hp,am),hv=X(hu,fd),hw=X(hv,hs),hx=X(d,ap),hy=X(aq,hx),hz=X(dh,dl),ia=D(hy,hz),ib=X(as,hx),ic=X(ia,ib),id=X(fe,dl),ie=G(hy,id),ig=X(ie,ib),ih=X(i,dq),ii=X(fm,ih),ij=R(ii,az),ik=X(i,j),il=X(ij,ik),im=X(il,ch),in=X(fz,ih),io=R(in,az),ip=X(io,ik),iq=X(ip,en),ir=X(bt,di);\
 u1 is=X(ir,du),it=X(f,az),iu=X(l,hm),iv=X(it,iu),iw=X(ar,iv),ix=X(is,iw),iy=X(bt,cj),iz=L(ix,iy),ja=X(m,iz),jb=X(ja,bm),jc=X(ep,ff),jd=X(jc,fi),je=X(jd,iw),jf=X(ep,cj),jg=A(je,jf),jh=X(m,jg),ji=X(jh,ee),jj=X(q3,af),jk=X(an,jj),jl=X(aj,jk),jm=X(df,jl),jn=X(fc,jl),jo=X(gw,cq),jp=X(jo,dj),jq=X(f,dc),jr=X(gp,jq),js=X(q0,gx),jt=X(jr,js),ju=X(jp,jt),jv=X(hi,eg),jw=X(jv,jt),jx=X(jw,hd);\
 u1 jy=X(bo,de),jz=X(jy,gv),ka=X(jz,ct),kb=X(ka,hz),kc=X(q2,av),kd=X(bv,kc),ke=X(kb,kd),kf=X(eg,ba),kg=X(kf,hh),kh=X(eb,fb),ki=X(kg,kh),kj=X(ki,kd),kk=X(kj,id),kl=X(ca,gj),km=X(ek,gj),kn=X(bi,de),ko=X(av,it),kp=X(kn,ko),kq=X(kh,ko),kr=D(jm,kl),ks=X(g,ax),kt=X(kr,ks),ku=G(jn,km),kv=X(ku,ks),kw=X(u,bi),kx=L(kp,kw),ky=X(u,q0),kz=X(kx,ky),la=X(u,eb),lb=R(kq,la),lc=X(lb,ky),ld=H(ke,ju);\
 u1 le=I(ld,ht),lf=H(le,ic),lg=O(lf,kt),lh=O(lg,im),li=H(lh,dz),lj=Q(li,jb),lk=O(lj,fy),ll=H(lk,hb),lm=O(ll,kz),ln=I(kk,jx),lo=I(ln,hw),lp=I(lo,ig),lq=O(lp,kv),lr=Q(lq,iq),ls=I(lr,fl),lt=O(ls,ji),lu=Q(lt,gd),lv=I(lu,hl),lw=O(lv,lc);\
 ru4_hit_t res={0u,0u,not1(lm),not1(lw)};
#define RU4_P2_B0 \
 u1 lx=X(a,q1),ly=X(lx,q2),lz=X(b,al),ma=X(ly,lz),mb=X(w,ad),mc=X(v,mb),md=X(ma,mc),me=X(j,k),mf=X(t,v),mg=X(mf,me),mh=X(q1,mg),mi=X(o,mh),mj=X(bn,mi),mk=X(bh,cp),ml=X(au,bt),mm=X(ml,mk),mn=X(ca,dh),mo=X(c,d),mp=X(g,af),mq=X(l,m),mr=X(mq,mp),ms=X(mr,mo),mt=X(ms,mn),mu=X(mt,mm),mv=X(x,q0),mw=X(q2,mv),mx=X(q3,mw),my=X(lz,mx),mz=X(my,mu),na=X(mj,mz),nb=X(ef,mi),nc=X(ea,et);\
 u1 nd=X(eh,ep),ne=X(nd,nc),nf=X(ek,fe),ng=X(ms,nf),nh=X(ng,ne),ni=X(my,nh),nj=X(nb,ni),nk=X(mh,mz),nl=X(mh,ni),nm=X(mw,lz),nn=X(mg,mu),no=X(nm,nn),np=X(mg,nh),nq=X(nm,np),nr=X(bn,ca),ns=X(f,q1),nt=X(lz,ns),nu=X(i,ay),nv=X(y,ah),nw=X(nv,nu),nx=X(q3,nw),ny=X(nx,nt),nz=X(o,mp),oa=X(nz,ny),ob=X(nr,oa),oc=X(ef,ek),od=X(oc,oa),oe=X(o,mr),of=X(oe,nr),og=X(mm,of),oh=X(mg,my),oi=X(og,oh);\
 u1 oj=X(oe,oc),ok=X(ne,oj),ol=X(ok,oh),om=X(u,nw),on=X(bi,om),oo=X(bh,on),op=X(mf,nm),oq=X(oo,op),or=X(eb,om),os=X(ea,or),ot=X(os,op),ou=X(nv,mb),ov=X(ou,my),ow=X(q1,ov),ox=X(bt,cp),oy=X(ox,mt),oz=X(nu,mb),pa=X(ns,oz),pb=X(me,mx),pc=X(pb,pa),pd=X(oy,pc),pe=X(ep,et),pf=X(pe,ng),pg=X(pf,pc),ph=X(mk,mn),pi=X(f,mh),pj=X(mv,pi),pk=X(mp,pj),pl=X(mo,pk),pm=X(ph,pl),pn=X(nc,nf),po=X(pn,pl);\
 u1 pp=X(ml,on),pq=X(mt,pp),pr=X(nd,or),ps=X(ng,pr),pt=X(ou,mu),pu=X(pt,mj),pv=X(ou,nh),pw=X(pv,nb),px=X(mh,ou),py=X(mu,px),pz=X(nh,px),qa=X(q3,ou),qb=X(nn,qa),qc=X(np,qa),qd=X(mx,nn),qe=X(mx,np),qf=X(mm,on),qg=X(mq,pj),qh=X(qf,qg),qi=X(ne,or),qj=X(qi,qg),qk=X(bh,ml),ql=X(mf,mq),qm=X(ns,ql),qn=X(mw,qm),qo=X(nw,qn),qp=X(qk,qo),qq=X(ea,nd),qr=X(qo,qq),qs=X(af,qm),qt=X(q3,qs),qu=X(x,mb);\
 u1 qv=X(qu,qt),qw=X(qk,qv),qx=X(qq,qv),qy=X(q3,pp),qz=X(qy,of),ra=X(q3,oj),rb=X(ra,pr),rc=X(on,qu),rd=X(mk,mj),re=X(rc,rd),rf=X(or,qu),rg=X(nc,nb),rh=X(rf,rg),ri=X(bi,rd),rj=X(u,oz),rk=X(ri,rj),rl=X(eb,rg),rm=X(rl,rj),rn=X(mv,nx),ro=X(mf,rn),rp=X(bh,ro),rq=X(ea,ro),rr=X(mb,rn),rs=X(v,nv),rt=X(q1,mv),ru=X(rs,rt),rv=X(ou,rt);\
 res.c0=F0(ob,0)|F1(rk,1)|F1(nk,2)|B1(qp,3)|F1(pq,4)|B0(q3,5)|F1(qd,6)|F0(qz,7)|F1(ov,8)|F1(ow,9)|B0(rp,10)|F1(oi,11)|B0(ru,12)|B0(py,13)|B1(qw,14)|B0(pu,15)|B0(rv,16)|B1(pd,17)|B1(oq,18)|F1(na,19)|B0(qb,20)|F0(pm,21)|F0(no,22)|F1(md,23)|B1(qh,25)|B0(q1,26)|B0(mc,27)|B0(q2,28)|F1(re,29)|F1(ov,30)|B1(rr,31);\
 res.c1=F1(od,0)|F1(rm,1)|F0(nl,2)|B1(qr,3)|F1(ps,4)|B0(q3,5)|F1(qe,6)|F0(rb,7)|F0(ov,8)|F0(ow,9)|B1(rq,10)|F0(ol,11)|B0(ru,12)|B0(pz,13)|B1(qx,14)|B0(pw,15)|B0(rv,16)|B0(pg,17)|B0(ot,18)|F0(nj,19)|B0(qc,20)|F1(po,21)|F1(nq,22)|F0(md,23)|(1u<<24u)|B0(qj,25)|B0(q1,26)|B0(mc,27)|B0(q2,28)|F1(rh,29)|F0(ov,30)|B1(rr,31);
#define RU4_P1_B1 \
 u1 aa=X(v,q0),ab=X(v,q1),ac=A(aa,ab),ad=X(v,ac),ae=K(ad,w),af=X(w,ac),ag=X(q1,af),ah=X(ae,ag),ai=X(c,d),aj=X(x,q2),ak=X(x,ae),al=R(aj,ak),am=X(y,al),an=X(g,am),ao=X(ai,an),ap=X(ah,ao),aq=A(a,q3),ar=X(b,aq),as=X(q2,ar),at=X(t,v),au=X(x,q0),av=X(am,au),aw=X(h,ab),ax=X(av,aw),ay=K(h,ax),az=X(i,ay),ba=X(az,av),bb=X(at,ba),bc=X(n,bb),bd=X(as,bc),be=X(q3,as),bf=X(a,be);\
 u1 bg=X(v,bf),bh=X(s,bg),bi=X(av,bh),bj=C(bi,s),bk=R(t,bj),bl=X(u,bk),bm=X(bj,bl),bn=X(bd,bm),bo=R(bn,n),bp=X(o,bo),bq=X(e,as),br=C(bq,e),bs=X(ag,bg),bt=X(bp,bs),bu=X(ag,av),bv=X(l,bu),bw=D(bt,bv),bx=X(br,bw),by=X(bx,bl),bz=X(f,q3),ca=X(bj,bz),cb=X(bb,ca),cc=X(f,br),cd=R(cb,cc),ce=X(cd,bp),cf=X(by,ce),cg=X(g,az),ch=X(c,cg),ci=X(l,m),cj=X(au,ah),ck=X(ci,cj),cl=X(ch,ck);\
 u1 cm=X(cf,cl),cn=X(q0,q1),co=X(x,an),cp=X(be,co),cq=X(br,ce),cr=X(cp,cq),cs=X(x,ah),ct=X(cs,ca),cu=X(j,at),cv=X(cu,ci),cw=X(cv,bx),cx=X(ct,cw),cy=R(cr,cx),cz=X(bj,cy),da=X(cd,cz),db=X(k,cv),dc=X(db,bx),dd=X(bp,dc),de=X(da,dd),df=X(cn,de),dg=X(cg,df),dh=E(cm,dg),di=X(dh,da),dj=X(bp,di),dk=X(ap,dj),dl=X(dk,cw),dm=X(j,k),dn=X(cy,dm),dp=A(dl,dn),dq=X(dp,bt),dr=X(k,l),ds=X(dq,dr);\
 u1 dt=F(bi,s),du=L(t,dt),dv=X(u,du),dw=X(dt,dv),dx=X(bd,dw),dy=K(dx,n),dz=X(o,dy),ea=X(dz,ap),eb=F(bq,e),ec=X(dz,bs),ed=G(ec,bv),ee=X(eb,ed),ef=X(cv,ee),eg=X(ea,ef),eh=X(ee,dv),ei=X(dt,bz),ej=X(bb,ei),ek=X(f,eb),el=K(ej,ek),em=X(el,dz),en=X(eh,em),eo=X(en,cl),ep=X(eb,cp),eq=X(em,ep),er=X(cs,ei),es=X(er,ef),et=K(eq,es),eu=X(dt,et),ev=X(el,eu),ew=X(db,ee),ex=X(ev,ew),ey=X(dz,ex);\
 u1 ez=X(cn,ey),fa=X(cg,ez),fb=E(eo,fa),fc=X(fb,ev),fd=X(eg,fc),fe=X(et,dm),ff=A(fd,fe),fg=X(ff,ec),fh=X(fg,dr),fi=X(dc,di),fj=X(bo,fi),fk=X(ae,af),fl=X(ao,fk),fm=X(as,fl),fn=X(fj,fm),fo=F(fn,bp),fp=X(ar,bu),fq=X(a,fp),fr=X(o,fq),fs=X(p,fr),ft=X(fo,fs),fu=X(fb,ex),fv=X(dy,fu),fw=X(fv,fm),fx=C(fw,dz),fy=X(fx,fs),fz=X(ap,fi),ga=X(r,be),gb=X(fz,ga),gc=X(q,cu),gd=X(k,gc),ge=X(bz,gd);\
 u1 gf=X(fl,ge),gg=X(di,gf),gh=X(p,fl),gi=X(q3,gh),gj=X(fi,gi),gk=A(fq,gj),gl=X(p,q),gm=X(gk,gl),gn=G(gg,gm),go=X(q,r),gp=X(gn,go),gq=G(gb,gp),gr=X(r,bi),gs=X(gq,gr),gt=X(ap,fu),gu=X(gt,ga),gv=X(gf,fc),gw=X(fu,gi),gx=L(fq,gw),gy=X(gx,gl),gz=D(gv,gy),ha=X(gz,go),hb=D(gu,ha),hc=X(hb,gr),hd=X(b,q2),he=X(fz,hd),hf=X(gt,hd),hg=D(he,ar),hh=X(b,ch),hi=X(hg,hh),hj=X(hi,df),hk=D(hf,ar);\
 u1 hl=X(hk,hh),hm=X(hl,ez),hn=X(d,as),ho=X(q1,hn),hp=X(dh,ai),hq=D(ho,hp),hr=X(e,hn),hs=X(hq,hr),ht=X(fb,ai),hu=G(ho,ht),hv=X(hu,hr),hw=X(i,fz),hx=R(hw,az),hy=X(i,j),hz=X(hx,hy),ia=X(hz,cr),ib=X(i,gt),ic=R(ib,az),id=X(ic,hy),ie=X(id,eq),ig=X(cd,bw),ih=X(q2,bz),ii=X(ih,hp),ij=X(ig,ii),ik=X(ij,dn),il=X(cg,cj),im=X(l,il),in=X(ik,im),io=X(bw,ci),ip=L(in,io),iq=X(m,bd),ir=X(ip,iq);\
 u1 is=X(ir,bm),it=X(el,ed),iu=X(it,ih),iv=X(iu,ht),iw=X(iv,im),ix=X(iw,fe),iy=X(ed,ci),iz=A(ix,iy),ja=X(iz,iq),jb=X(ja,dw),jc=X(as,ah),jd=X(am,jc),je=X(de,jd),jf=X(ey,jd),jg=X(gn,ai),jh=X(jg,dj),ji=X(f,g),jj=X(cs,gd),jk=X(r,jj),jl=X(ji,jk),jm=X(jh,jl),jn=X(gz,ev),jo=X(dz,ht),jp=X(jn,jo),jq=X(jp,jl),jr=X(bl,dd),js=X(jr,ii),jt=X(js,gm),ju=X(q1,ba),jv=X(cz,ju),jw=X(jt,jv),jx=X(dv,ih);\
 u1 jy=X(jx,jo),jz=X(jy,gy),ka=X(ew,ju),kb=X(eu,ka),kc=X(jz,kb),kd=X(cd,ji),ke=X(el,ji),kf=X(f,bk),kg=X(kf,dc),kh=X(kg,jv),ki=X(f,du),kj=X(ki,kb),kk=D(je,kd),kl=X(au,aw),km=X(an,kl),kn=X(kk,km),ko=G(jf,ke),kp=X(ko,km),kq=L(kh,bl),kr=X(u,q0),ks=X(kq,kr),kt=R(kj,dv),ku=X(kt,kr),kv=H(jw,jm),kw=I(kv,hj),kx=H(kw,hs),ky=O(kx,kn),kz=O(ky,ia),la=H(kz,ds),lb=Q(la,is),lc=O(lb,ft),ld=H(lc,gs);\
 u1 le=O(ld,ks),lf=I(kc,jq),lg=I(lf,hm),lh=I(lg,hv),li=O(lh,kp),lj=Q(li,ie),lk=I(lj,fh),ll=O(lk,jb),lm=Q(ll,fy),ln=I(lm,hc),lo=O(ln,ku);\
 ru4_hit_t res={0u,0u,not1(le),not1(lo)};
#define RU4_P2_B1 \
 u1 lp=X(b,aq),lq=X(q2,lp),lr=X(q3,lq),ls=X(a,lr),lt=X(x,q0),lu=X(y,al),lv=X(lu,lt),lw=X(v,lv),lx=X(ls,lw),ly=X(o,bo),lz=X(cd,dh),ma=X(bj,cy),mb=X(ma,lz),mc=X(c,d),md=X(w,ac),me=X(ae,md),mf=X(g,me),mg=X(mf,mc),mh=X(j,k),mi=X(t,v),mj=X(mi,lu),mk=X(mj,mh),ml=X(mk,mg),mm=X(ml,mb),mn=X(br,bw),mo=X(mn,mm),mp=X(l,m),mq=X(mp,lq),mr=X(mq,mo),ms=X(ly,mr),mt=X(o,dy),mu=X(el,fb);\
 u1 mv=X(ml,mu),mw=X(dt,et),mx=X(mw,mv),my=X(eb,ed),mz=X(my,mx),na=X(mq,mz),nb=X(mt,na),nc=X(q1,mp),nd=X(nc,mn),ne=X(nd,mm),nf=X(ne,lr),ng=X(nc,my),nh=X(ng,mx),ni=X(nh,lr),nj=X(cd,mf),nk=X(ly,nj),nl=X(i,ay),nm=X(lt,nl),nn=X(f,nm),no=X(lp,nn),np=X(nk,no),nq=X(el,mf),nr=X(mt,nq),ns=X(nr,no),nt=X(lq,nd),nu=X(nt,nj),nv=X(ma,ly),nw=X(mk,nv),nx=X(nu,nw),ny=X(lq,ng),nz=X(mk,mw),oa=X(ny,nz);\
 u1 ob=X(oa,nr),oc=X(u,nm),od=X(bk,oc),oe=X(lq,od),of=X(bj,mj),og=X(oe,of),oh=X(du,oc),oi=X(lq,oh),oj=X(dt,mj),ok=X(oi,oj),ol=X(q1,lq),om=X(bw,cy),on=X(q3,mg),oo=X(lz,on),op=X(om,oo),oq=X(mh,nc),or=X(q2,nn),os=X(or,oq),ot=X(op,os),ou=X(ed,et),ov=X(mu,on),ow=X(ou,ov),ox=X(ow,os),oy=X(f,q3),oz=X(mm,oy),pa=X(mx,oy),pb=X(nd,od),pc=X(pb,oo),pd=X(ng,oh),pe=X(pd,ov),pf=X(ly,ne),pg=X(mt,nh);\
 u1 ph=X(q2,ne),pi=X(q2,nh),pj=X(q3,mp),pk=X(mo,pj),pl=X(mz,pj),pm=X(f,mk),pn=X(pm,ma),po=X(pn,pb),pp=X(f,nz),pq=X(pp,pd),pr=X(nd,or),ps=X(pr,of),pt=X(ng,or),pu=X(pt,oj),pv=X(bj,nd),pw=X(x,me),px=X(q3,mi),py=X(px,pw),pz=X(f,py),qa=X(pv,pz),qb=X(dt,ng),qc=X(qb,pz),qd=X(pb,nk),qe=X(nr,pd),qf=X(q3,od),qg=X(qf,nw),qh=X(q3,mt),qi=X(qh,oh),qj=X(qi,nz),qk=X(bk,nv),ql=X(nl,px),qm=X(mh,ql);\
 u1 qn=X(u,q0),qo=X(qn,qm),qp=X(qk,qo),qq=X(du,mw),qr=X(qq,mt),qs=X(qr,qo),qt=X(q3,nm),qu=X(qt,of),qv=X(oj,qt),qw=X(lu,md),qx=X(qw,qt),qy=X(v,md),qz=X(q1,lw),ra=X(q1,md),rb=X(ra,lv);\
 res.c0=F0(np,0)|F1(qg,1)|F1(mr,2)|B1(ps,3)|F1(pc,4)|B0(q3,5)|F1(ph,6)|F0(qd,7)|F1(ol,8)|F1(lq,9)|B0(qu,10)|F1(nx,11)|B0(qz,12)|B0(ne,13)|B1(qa,14)|B0(pf,15)|B0(rb,16)|B1(ot,17)|B1(og,18)|F1(ms,19)|B0(pk,20)|F0(oz,21)|F0(nf,22)|F1(lx,23)|B1(po,25)|B0(q1,26)|B0(qy,27)|B0(q2,28)|F1(qp,29)|F1(ol,30)|B1(qx,31);\
 res.c1=F1(ns,0)|F1(qj,1)|F0(na,2)|B1(pu,3)|F1(pe,4)|B0(q3,5)|F1(pi,6)|F0(qe,7)|F0(ol,8)|F0(lq,9)|B1(qv,10)|F0(ob,11)|B0(qz,12)|B0(nh,13)|B1(qc,14)|B0(pg,15)|B0(rb,16)|B0(ox,17)|B0(ok,18)|F0(nb,19)|B0(pl,20)|F1(pa,21)|F1(ni,22)|F0(lx,23)|(1u<<24u)|B0(pq,25)|B0(q1,26)|B0(qy,27)|B0(q2,28)|F1(qs,29)|F0(ol,30)|B1(qx,31);
#define C R
#define D L
#define E A
#define F K
#define G A
#define H Q
#define I O
#define F0 B0
#define F1 B1
ALWAYS_INLINE u8 ru4_eval_p0(u32 f0,u8 u4,u8 cv_act_m1,u1 a,u1 b,u1 c,u1 d,u1 e,u1 f,u1 g,u1 h,u1 i,u1 j,u1 k,u1 l,u1 m,u1 n,u1 o,u1 p,u1 q,u1 r,u1 s,u1 t,u1 u,u1 v,u1 w,u1 x,u1 y,u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2){
 u1 q0=(u1)(u4&1u),q1=(u1)((u4>>1)&1u),q2=(u1)((u4>>2)&1u),q3=(u1)((u4>>3)&1u);
 RU4_P1_B0
 if (o1(res.ok0,res.ok1)){
 RU4_P2_B0
 u16 a0_idx=((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
 u8 cv_sl=(u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
 u8 cv_tag=sub8(cv_act_m1,cv_sl);
 if (res.ok0){int rc=handle_true_claw(f0,res.c0,a0_idx,cv_tag,0u);if (rc != 0){return (u8)rc;}}
 if (res.ok1){int rc=handle_true_claw(f0,res.c1,a0_idx,cv_tag,0u);if (rc != 0){return (u8)rc;}}
 }
 return 0u;
}
ALWAYS_INLINE u8 ru4_eval_p1(u32 f0,u8 u4,u8 cv_act_m1,u1 a,u1 b,u1 c,u1 d,u1 e,u1 f,u1 g,u1 h,u1 i,u1 j,u1 k,u1 l,u1 m,u1 n,u1 o,u1 p,u1 q,u1 r,u1 s,u1 t,u1 u,u1 v,u1 w,u1 x,u1 y,u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2){
 u1 q0=(u1)(u4&1u),q1=(u1)((u4>>1)&1u),q2=(u1)((u4>>2)&1u),q3=(u1)((u4>>3)&1u);
 RU4_P1_B1
 if (o1(res.ok0,res.ok1)){
 RU4_P2_B1
 u16 a0_idx=((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
 u8 cv_sl=(u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
 u8 cv_tag=sub8(cv_act_m1,cv_sl);
 if (res.ok0){int rc=handle_true_claw(f0,res.c0,a0_idx,cv_tag,1u);if (rc != 0){return (u8)rc;}}
 if (res.ok1){int rc=handle_true_claw(f0,res.c1,a0_idx,cv_tag,1u);if (rc != 0){return (u8)rc;}}
 }
 return 0u;
}
#undef C
#define C K
#undef D
#define D A
#undef E
#define E K
#undef F
#define F R
#undef G
#define G L
#undef H
#define H O
#undef I
#define I Q
#undef F0
#define F0 B1
#undef F1
#define F1 B0
ALWAYS_INLINE u8 ru4_eval_p2(u32 f0,u8 u4,u8 cv_act_m1,u1 a,u1 b,u1 c,u1 d,u1 e,u1 f,u1 g,u1 h,u1 i,u1 j,u1 k,u1 l,u1 m,u1 n,u1 o,u1 p,u1 q,u1 r,u1 s,u1 t,u1 u,u1 v,u1 w,u1 x,u1 y,u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2){
 u1 q0=(u1)(u4&1u),q1=(u1)((u4>>1)&1u),q2=(u1)((u4>>2)&1u),q3=(u1)((u4>>3)&1u);
 RU4_P1_B0
 if (o1(res.ok0,res.ok1)){
 RU4_P2_B0
 u16 a0_idx=((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
 u8 cv_sl=(u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
 u8 cv_tag=sub8(cv_act_m1,cv_sl);
 if (res.ok0){int rc=handle_true_claw(f0,res.c0,a0_idx,cv_tag,2u);if (rc != 0){return (u8)rc;}}
 if (res.ok1){int rc=handle_true_claw(f0,res.c1,a0_idx,cv_tag,2u);if (rc != 0){return (u8)rc;}}
 }
 return 0u;
}
ALWAYS_INLINE u8 ru4_eval_p3(u32 f0,u8 u4,u8 cv_act_m1,u1 a,u1 b,u1 c,u1 d,u1 e,u1 f,u1 g,u1 h,u1 i,u1 j,u1 k,u1 l,u1 m,u1 n,u1 o,u1 p,u1 q,u1 r,u1 s,u1 t,u1 u,u1 v,u1 w,u1 x,u1 y,u64 aw0,u64 aw1,u64 aw2,u64 aw3,u64 aw4,u64 aw5,u64 aw6,u64 aw7,u64 aw8,u64 aw9,u64 aw10,u64 cw0,u64 cw1,u64 cw2){
 u1 q0=(u1)(u4&1u),q1=(u1)((u4>>1)&1u),q2=(u1)((u4>>2)&1u),q3=(u1)((u4>>3)&1u);
 RU4_P1_B1
 if (o1(res.ok0,res.ok1)){
 RU4_P2_B1
 u16 a0_idx=((u16)(aw0&1ULL)<<0u)|((u16)(aw1&1ULL)<<1u)|((u16)(aw2&1ULL)<<2u)|((u16)(aw3&1ULL)<<3u)|((u16)(aw4&1ULL)<<4u)|((u16)(aw5&1ULL)<<5u)|((u16)(aw6&1ULL)<<6u)|((u16)(aw7&1ULL)<<7u)|((u16)(aw8&1ULL)<<8u)|((u16)(aw9&1ULL)<<9u)|((u16)(aw10&1ULL)<<10u);
 u8 cv_sl=(u8)((cw0&1ULL)|((cw1&1ULL)<<1)|((cw2&1ULL)<<2));
 u8 cv_tag=sub8(cv_act_m1,cv_sl);
 if (res.ok0){int rc=handle_true_claw(f0,res.c0,a0_idx,cv_tag,3u);if (rc != 0){return (u8)rc;}}
 if (res.ok1){int rc=handle_true_claw(f0,res.c1,a0_idx,cv_tag,3u);if (rc != 0){return (u8)rc;}}
 }
 return 0u;
}
#undef X
#undef A
#undef L
#undef R
#undef K
#undef O
#undef P
#undef Q
#undef M
#undef C
#undef D
#undef E
#undef F
#undef G
#undef H
#undef I
#undef B0
#undef B1
#undef F0
#undef F1
#define DRAIN_NIB_BIT(P, B) do { \
 if (((nib_any >> (B)) & 1u) != 0u){\
 u16 u4m=((u16)((DR_M0>>(B))&1ULL)<<0u)|((u16)((DR_M1>>(B))&1ULL)<<1u)|((u16)((DR_M2>>(B))&1ULL)<<2u)|((u16)((DR_M3>>(B))&1ULL)<<3u)|((u16)((DR_M4>>(B))&1ULL)<<4u)|((u16)((DR_M5>>(B))&1ULL)<<5u)|((u16)((DR_M6>>(B))&1ULL)<<6u)|((u16)((DR_M7>>(B))&1ULL)<<7u)|((u16)((DR_M8>>(B))&1ULL)<<8u)|((u16)((DR_M9>>(B))&1ULL)<<9u)|((u16)((DR_M10>>(B))&1ULL)<<10u)|((u16)((DR_M11>>(B))&1ULL)<<11u)|((u16)((DR_M12>>(B))&1ULL)<<12u)|((u16)((DR_M13>>(B))&1ULL)<<13u)|((u16)((DR_M14>>(B))&1ULL)<<14u)|((u16)((DR_M15>>(B))&1ULL)<<15u);\
 u1 y0=(u1)((DR_Y0>>(B))&1ULL),y1=(u1)((DR_Y1>>(B))&1ULL),y2=(u1)((DR_Y2>>(B))&1ULL),y3=(u1)((DR_Y3>>(B))&1ULL),y4=(u1)((DR_Y4>>(B))&1ULL),y5=(u1)((DR_Y5>>(B))&1ULL),y6=(u1)((DR_Y6>>(B))&1ULL),y7=(u1)((DR_Y7>>(B))&1ULL),y8=(u1)((DR_Y8>>(B))&1ULL),y9=(u1)((DR_Y9>>(B))&1ULL),y10=(u1)((DR_Y10>>(B))&1ULL),y11=(u1)((DR_Y11>>(B))&1ULL),y12=(u1)((DR_Y12>>(B))&1ULL),y13=(u1)((DR_Y13>>(B))&1ULL),y14=(u1)((DR_Y14>>(B))&1ULL),y15=(u1)((DR_Y15>>(B))&1ULL),y16=(u1)((DR_Y16>>(B))&1ULL),y17=(u1)((DR_Y17>>(B))&1ULL),y18=(u1)((DR_Y18>>(B))&1ULL),y19=(u1)((DR_Y19>>(B))&1ULL),y20=(u1)((DR_Y20>>(B))&1ULL),y21=(u1)((DR_Y21>>(B))&1ULL),y22=(u1)((DR_Y22>>(B))&1ULL),y23=(u1)((DR_Y23>>(B))&1ULL),y24=(u1)((DR_Y24>>(B))&1ULL);\
 while (u4m != 0u){\
 u8 u4=(u8)ctz16(u4m);u4m=and16(u4m,sub16(u4m,1u));\
 if (CNT_S15_U4 >= CAP_S15_U4){return CAP_ABORT;}CNT_S15_U4++;\
 u8 _r=ru4_eval_p##P(f0,u4,cv_act_m1,y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24,DR_A0>>(B),DR_A1>>(B),DR_A2>>(B),DR_A3>>(B),DR_A4>>(B),DR_A5>>(B),DR_A6>>(B),DR_A7>>(B),DR_A8>>(B),DR_A9>>(B),DR_A10>>(B),DR_CV0>>(B),DR_CV1>>(B),DR_CV2>>(B));\
 if (_r != 0u){return _r;}\
 }\
 }\
}while (0)
NOINLINE u8 drain_nib_p0(u32 f0,u8 nib_any,u8 cv_act_m1){
 DRAIN_NIB_BIT(0,0u);DRAIN_NIB_BIT(0,1u);DRAIN_NIB_BIT(0,2u);DRAIN_NIB_BIT(0,3u);
 return 0u;
}
NOINLINE u8 drain_nib_p1(u32 f0,u8 nib_any,u8 cv_act_m1){
 DRAIN_NIB_BIT(1,0u);DRAIN_NIB_BIT(1,1u);DRAIN_NIB_BIT(1,2u);DRAIN_NIB_BIT(1,3u);
 return 0u;
}
NOINLINE u8 drain_nib_p2(u32 f0,u8 nib_any,u8 cv_act_m1){
 DRAIN_NIB_BIT(2,0u);DRAIN_NIB_BIT(2,1u);DRAIN_NIB_BIT(2,2u);DRAIN_NIB_BIT(2,3u);
 return 0u;
}
NOINLINE u8 drain_nib_p3(u32 f0,u8 nib_any,u8 cv_act_m1){
 DRAIN_NIB_BIT(3,0u);DRAIN_NIB_BIT(3,1u);DRAIN_NIB_BIT(3,2u);DRAIN_NIB_BIT(3,3u);
 return 0u;
}
#define DR_SHR4() do { DR_Y0>>=4; DR_Y1>>=4; DR_Y2>>=4; DR_Y3>>=4; DR_Y4>>=4; DR_Y5>>=4; DR_Y6>>=4; DR_Y7>>=4; DR_Y8>>=4; DR_Y9>>=4; DR_Y10>>=4; DR_Y11>>=4; DR_Y12>>=4; DR_Y13>>=4; DR_Y14>>=4; DR_Y15>>=4; DR_Y16>>=4; DR_Y17>>=4; DR_Y18>>=4; DR_Y19>>=4; DR_Y20>>=4; DR_Y21>>=4; DR_Y22>>=4; DR_Y23>>=4; DR_Y24>>=4; DR_M0>>=4; DR_M1>>=4; DR_M2>>=4; DR_M3>>=4; DR_M4>>=4; DR_M5>>=4; DR_M6>>=4; DR_M7>>=4; DR_M8>>=4; DR_M9>>=4; DR_M10>>=4; DR_M11>>=4; DR_M12>>=4; DR_M13>>=4; DR_M14>>=4; DR_M15>>=4; DR_A0>>=4; DR_A1>>=4; DR_A2>>=4; DR_A3>>=4; DR_A4>>=4; DR_A5>>=4; DR_A6>>=4; DR_A7>>=4; DR_A8>>=4; DR_A9>>=4; DR_A10>>=4; DR_CV0>>=4; DR_CV1>>=4; DR_CV2>>=4; } while (0)
#define LOAD_DR_LIMB(W) do { DR_Y0=S15_Y0.W; DR_Y1=S15_Y1.W; DR_Y2=S15_Y2.W; DR_Y3=S15_Y3.W; DR_Y4=S15_Y4.W; DR_Y5=S15_Y5.W; DR_Y6=S15_Y6.W; DR_Y7=S15_Y7.W; DR_Y8=S15_Y8.W; DR_Y9=S15_Y9.W; DR_Y10=S15_Y10.W; DR_Y11=S15_Y11.W; DR_Y12=S15_Y12.W; DR_Y13=S15_Y13.W; DR_Y14=S15_Y14.W; DR_Y15=S15_Y15.W; DR_Y16=S15_Y16.W; DR_Y17=S15_Y17.W; DR_Y18=S15_Y18.W; DR_Y19=S15_Y19.W; DR_Y20=S15_Y20.W; DR_Y21=S15_Y21.W; DR_Y22=S15_Y22.W; DR_Y23=S15_Y23.W; DR_Y24=S15_Y24.W; DR_M0=S15_M0.W; DR_M1=S15_M1.W; DR_M2=S15_M2.W; DR_M3=S15_M3.W; DR_M4=S15_M4.W; DR_M5=S15_M5.W; DR_M6=S15_M6.W; DR_M7=S15_M7.W; DR_M8=S15_M8.W; DR_M9=S15_M9.W; DR_M10=S15_M10.W; DR_M11=S15_M11.W; DR_M12=S15_M12.W; DR_M13=S15_M13.W; DR_M14=S15_M14.W; DR_M15=S15_M15.W; DR_A0=BP_A0_0.W; DR_A1=BP_A0_1.W; DR_A2=BP_A0_2.W; DR_A3=BP_A0_3.W; DR_A4=BP_A0_4.W; DR_A5=BP_A0_5.W; DR_A6=BP_A0_6.W; DR_A7=BP_A0_7.W; DR_A8=BP_A0_8.W; DR_A9=BP_A0_9.W; DR_A10=BP_A0_10.W; DR_CV0=BP_CV_0.W; DR_CV1=BP_CV_1.W; DR_CV2=BP_CV_2.W; } while (0)
#define DRAIN_NIB_P(P) do { \
 u8 _na=and8((u8)any,0xfu);\
 if (_na != 0u){\
 u8 _rc=drain_nib_p##P(f0,_na,cv_act_m1);\
 if (_rc != 0u){return (int)_rc;}\
 }\
 any >>= 4;DR_SHR4();\
}while (0)
#define DRAIN_NIB_LAST_P(P) do { \
 u8 _na=and8((u8)any,0xfu);\
 if (_na != 0u){\
 u8 _rc=drain_nib_p##P(f0,_na,cv_act_m1);\
 if (_rc != 0u){return (int)_rc;}\
 }\
}while (0)
NOINLINE int drain_limb_64_p0(u32 f0,u64 any){
 u8 cv_act_m1=sub8(BATCH_ACTIVE,1u);
 DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);
 DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);
 DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);
 DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_P(0);DRAIN_NIB_LAST_P(0);
 return 0;
}
NOINLINE int drain_4limbs_p0(u32 f0){
 int rc;
 LOAD_DR_LIMB(w0);rc=drain_limb_64_p0(f0,S15_ANY.w0);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w1);rc=drain_limb_64_p0(f0,S15_ANY.w1);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w2);rc=drain_limb_64_p0(f0,S15_ANY.w2);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w3);rc=drain_limb_64_p0(f0,S15_ANY.w3);if (rc != 0){return rc;}
 return 0;
}
NOINLINE int drain_limb_64_p1(u32 f0,u64 any){
 u8 cv_act_m1=sub8(BATCH_ACTIVE,1u);
 DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);
 DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);
 DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);
 DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_P(1);DRAIN_NIB_LAST_P(1);
 return 0;
}
NOINLINE int drain_4limbs_p1(u32 f0){
 int rc;
 LOAD_DR_LIMB(w0);rc=drain_limb_64_p1(f0,S15_ANY.w0);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w1);rc=drain_limb_64_p1(f0,S15_ANY.w1);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w2);rc=drain_limb_64_p1(f0,S15_ANY.w2);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w3);rc=drain_limb_64_p1(f0,S15_ANY.w3);if (rc != 0){return rc;}
 return 0;
}
NOINLINE int drain_limb_64_p2(u32 f0,u64 any){
 u8 cv_act_m1=sub8(BATCH_ACTIVE,1u);
 DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);
 DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);
 DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);
 DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_P(2);DRAIN_NIB_LAST_P(2);
 return 0;
}
NOINLINE int drain_4limbs_p2(u32 f0){
 int rc;
 LOAD_DR_LIMB(w0);rc=drain_limb_64_p2(f0,S15_ANY.w0);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w1);rc=drain_limb_64_p2(f0,S15_ANY.w1);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w2);rc=drain_limb_64_p2(f0,S15_ANY.w2);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w3);rc=drain_limb_64_p2(f0,S15_ANY.w3);if (rc != 0){return rc;}
 return 0;
}
NOINLINE int drain_limb_64_p3(u32 f0,u64 any){
 u8 cv_act_m1=sub8(BATCH_ACTIVE,1u);
 DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);
 DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);
 DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);
 DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_P(3);DRAIN_NIB_LAST_P(3);
 return 0;
}
NOINLINE int drain_4limbs_p3(u32 f0){
 int rc;
 LOAD_DR_LIMB(w0);rc=drain_limb_64_p3(f0,S15_ANY.w0);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w1);rc=drain_limb_64_p3(f0,S15_ANY.w1);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w2);rc=drain_limb_64_p3(f0,S15_ANY.w2);if (rc != 0){return rc;}
 LOAD_DR_LIMB(w3);rc=drain_limb_64_p3(f0,S15_ANY.w3);if (rc != 0){return rc;}
 return 0;
}
#define DRAIN_4LIMBS_P(P, F0) do { rc = drain_4limbs_p##P(F0); if (rc != 0) { return rc; } } while (0)
#define CPYB(C,B) CUR_B##B##_A0=K4_C##C##_B##B##_A0;CUR_B##B##_A1=K4_C##C##_B##B##_A1;CUR_B##B##_A2=K4_C##C##_B##B##_A2;CUR_B##B##_A3=K4_C##C##_B##B##_A3;CUR_B##B##_A4=K4_C##C##_B##B##_A4;CUR_B##B##_A5=K4_C##C##_B##B##_A5;CUR_B##B##_A6=K4_C##C##_B##B##_A6;CUR_B##B##_A7=K4_C##C##_B##B##_A7;CUR_B##B##_A8=K4_C##C##_B##B##_A8;CUR_B##B##_A9=K4_C##C##_B##B##_A9;CUR_B##B##_A10=K4_C##C##_B##B##_A10;CUR_B##B##_D1=K4_C##C##_B##B##_D1;CUR_B##B##_D2=K4_C##C##_B##B##_D2;CUR_B##B##_D3=K4_C##C##_B##B##_D3;CUR_B##B##_D4=K4_C##C##_B##B##_D4;CUR_B##B##_D5=K4_C##C##_B##B##_D5;CUR_B##B##_D6=K4_C##C##_B##B##_D6;CUR_B##B##_D7=K4_C##C##_B##B##_D7;CUR_B##B##_D8=K4_C##C##_B##B##_D8;CUR_B##B##_D9=K4_C##C##_B##B##_D9;CUR_B##B##_D10=K4_C##C##_B##B##_D10;CUR_B##B##_D11=K4_C##C##_B##B##_D11
#define COPY_COSET(C,VM) do{CPYB(C,0);CPYB(C,1);CPYB(C,2);CPYB(C,3);CUR_B3_VMASK=(VM);}while(0)
#define CLRP(P) BP_XV_P##P##_0=z;BP_XV_P##P##_1=z;BP_XV_P##P##_2=z;BP_XV_P##P##_3=z;BP_XV_P##P##_4=z;BP_XV_P##P##_5=z;BP_XV_P##P##_6=z;BP_XV_P##P##_7=z;BP_XV_P##P##_8=z;BP_XV_P##P##_9=z;BP_XV_P##P##_10=z;BP_XV_P##P##_11=z;BP_XV_P##P##_12=z;BP_XV_P##P##_13=z;BP_XV_P##P##_14=z;BP_XV_P##P##_15=z;BP_XV_P##P##_16=z;BP_XV_P##P##_17=z;BP_XV_P##P##_18=z;BP_XV_P##P##_19=z;BP_XV_P##P##_20=z;BP_XV_P##P##_21=z;BP_XV_P##P##_22=z;BP_XV_P##P##_23=z;BP_XV_P##P##_24=z
#define SH1(v,b) v=u256_shl1_in(v,(u1)(b))
#define SHP(P,V) SH1(BP_XV_P##P##_0,((V)>>5u)&1u);SH1(BP_XV_P##P##_1,((V)>>6u)&1u);SH1(BP_XV_P##P##_2,((V)>>7u)&1u);SH1(BP_XV_P##P##_3,((V)>>8u)&1u);SH1(BP_XV_P##P##_4,((V)>>9u)&1u);SH1(BP_XV_P##P##_5,((V)>>10u)&1u);SH1(BP_XV_P##P##_6,((V)>>11u)&1u);SH1(BP_XV_P##P##_7,((V)>>12u)&1u);SH1(BP_XV_P##P##_8,((V)>>13u)&1u);SH1(BP_XV_P##P##_9,((V)>>14u)&1u);SH1(BP_XV_P##P##_10,((V)>>15u)&1u);SH1(BP_XV_P##P##_11,((V)>>16u)&1u);SH1(BP_XV_P##P##_12,((V)>>17u)&1u);SH1(BP_XV_P##P##_13,((V)>>18u)&1u);SH1(BP_XV_P##P##_14,((V)>>19u)&1u);SH1(BP_XV_P##P##_15,((V)>>20u)&1u);SH1(BP_XV_P##P##_16,((V)>>21u)&1u);SH1(BP_XV_P##P##_17,((V)>>22u)&1u);SH1(BP_XV_P##P##_18,((V)>>23u)&1u);SH1(BP_XV_P##P##_19,((V)>>24u)&1u);SH1(BP_XV_P##P##_20,((V)>>25u)&1u);SH1(BP_XV_P##P##_21,((V)>>26u)&1u);SH1(BP_XV_P##P##_22,((V)>>27u)&1u);SH1(BP_XV_P##P##_23,((V)>>28u)&1u);SH1(BP_XV_P##P##_24,((V)>>29u)&1u)
#define RUN_COSET_4PLANES(C, VM, F0) do { \
 COPY_COSET(C,VM);\
 s15_filter_256_p0(F0);DRAIN_4LIMBS_P(0,F0);\
 s15_filter_256_p1(F0);DRAIN_4LIMBS_P(1,F0);\
 s15_filter_256_p2(F0);DRAIN_4LIMBS_P(2,F0);\
 s15_filter_256_p3(F0);DRAIN_4LIMBS_P(3,F0);\
}while (0)
NOINLINE int flush_batch_v54(void){
 if (CNT_FLUSH >= CAP_FLUSH){return CAP_ABORT;}CNT_FLUSH++;
 int rc;
 RUN_COSET_4PLANES(0,v1(),F0_0_R);
 RUN_COSET_4PLANES(1,v1(),F0_1_R);
 RUN_COSET_4PLANES(2,K4_C2_B3_VMASK,F0_2_R);
 u256_t z=vz();
 CLRP(0);CLRP(1);CLRP(2);CLRP(3);
 BP_A0_0=z;BP_A0_1=z;BP_A0_2=z;BP_A0_3=z;BP_A0_4=z;BP_A0_5=z;BP_A0_6=z;BP_A0_7=z;BP_A0_8=z;BP_A0_9=z;BP_A0_10=z;
 BP_CV_0=z;BP_CV_1=z;BP_CV_2=z;BP_VAL=z;
 return 0;
}
NOINLINE void push_a0_4planes(u32 a0s,u32 c01,u32 ca1,u32 c45,u32 ln,u8 h,u8 bi){
 u32 e0s=a0s + CV_CUR.ce0;
 u32 s0a=S0(a0s),s1e=S1(e0s);
 u32 base=CV_CUR.cx0 + ((a0s & c01) ^ ca1) + ((e0s & c45) ^ CV_CUR.cv5) - a0s;
 u32 Xv1=base + s0a + s1e;
 u32 Xv3=base + (s0a ^ 0x20040200u) + (s1e ^ 0x02100040u);
 u32 s0_x1=s0a ^ 0x10020100u,s0_x3=s0_x1 ^ 0x20040200u;
 u32 s1_x1=s1e ^ 0x01080020u,s1_x3=s1_x1 ^ 0x02100040u;
 u1 ab30=(u1)((a0s >> 30u) & 1u),eb30=(u1)((e0s >> 30u) & 1u);
 u32 Xv0=base + select32(ab30,s0_x3,s0_x1) + select32(eb30,s1_x3,s1_x1);
 u32 Xv2=base + select32(ab30,s0_x1,s0_x3) + select32(eb30,s1_x1,s1_x3);
 u8 slot=BATCH_SLOT;
 SHP(0,Xv0);SHP(1,Xv1);SHP(2,Xv2);SHP(3,Xv3);
 SH1(BP_A0_0,(ln>>0u)&1u);SH1(BP_A0_1,(ln>>1u)&1u);SH1(BP_A0_2,(ln>>2u)&1u);SH1(BP_A0_3,(ln>>3u)&1u);SH1(BP_A0_4,(ln>>4u)&1u);
 SH1(BP_A0_5,(h>>0u)&1u);SH1(BP_A0_6,(h>>1u)&1u);SH1(BP_A0_7,(h>>2u)&1u);SH1(BP_A0_8,(bi>>0u)&1u);SH1(BP_A0_9,(bi>>1u)&1u);SH1(BP_A0_10,(bi>>2u)&1u);
 SH1(BP_CV_0,(slot>>0u)&1u);SH1(BP_CV_1,(slot>>1u)&1u);SH1(BP_CV_2,(slot>>2u)&1u);SH1(BP_VAL,1u);
}
#define PUSH_U32(H, W32) do { \
 u32 _w=(W32);\
 u32 _ph=pat_blk | ((u32)(H) << 15u);\
 while (_w != 0u){\
 u32 _ln=ctz32(_w);_w &= _w - 1u;\
 u32 _pw=_ph | ((u32)and8((u8)_ln,7u) << 6u) | ((_ln >> 3u) << 13u);\
 push_a0_4planes(CV_CUR.c9 - _pw,c01,ca1,c45,_ln,(u8)(H),bi);\
 if ((BP_VAL.w3 >> 63u) & 1ULL){\
 int rc=flush_batch_v54();\
 if (rc != 0){return rc;}\
 BATCH_SLOT=0u;BATCH_ACTIVE=1u;\
 CV_CUR=CV_SLOT_0;\
 if (CV_CUR.done){return 0;}\
 }\
 }\
}while (0)
NOINLINE int push_s1_all8(u32 c01,u32 ca1,u32 c45){
 for (u8 bi=0u;bi < 8u;bi++){
 u256_t bm=S1_OUT_0;
 S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;
 S1_OUT_3=S1_OUT_4;S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;
 u32 pat_blk=0x7ffc0e07u | ((u32)bi << 3u);
 PUSH_U32(0u,(u32)bm.w0);PUSH_U32(1u,(u32)(bm.w0 >> 32u));
 PUSH_U32(2u,(u32)bm.w1);PUSH_U32(3u,(u32)(bm.w1 >> 32u));
 PUSH_U32(4u,(u32)bm.w2);PUSH_U32(5u,(u32)(bm.w2 >> 32u));
 PUSH_U32(6u,(u32)bm.w3);PUSH_U32(7u,(u32)(bm.w3 >> 32u));
 }
 return 0;
}
NOINLINE int run_r39_v54_online_window(void){
 CNT_S1_SLW=0u;CNT_FLUSH=0u;CNT_S15_U4=0u;CNT_S15_D19=0u;CNT_CLAW=0u;
 CNT_S2_C02=0u;CNT_S2_C13=0u;CNT_S2_4SMID=0u;CNT_S2_MID=0u;CNT_S2_SLOW=0u;CNT_S2_STR=0u;CNT_S2_LIMB=0u;CNT_S2Y=0u;
 CNT_F10_8=0u;CNT_F10_16=0u;CNT_F10_HIT=0u;CNT_G1=0u;CNT_G2=0u;CNT_S18_E9=0u;CNT_S18_HIT=0u;
 CNT_P_G1_0=0u;CNT_P_G1_1=0u;CNT_P_G1_2=0u;CNT_P_G1_3=0u;
 CNT_P_G2_0=0u;CNT_P_G2_1=0u;CNT_P_G2_2=0u;CNT_P_G2_3=0u;
 u256_t z=vz();
 CLRP(0);CLRP(1);CLRP(2);CLRP(3);
 BP_A0_0=z;BP_A0_1=z;BP_A0_2=z;BP_A0_3=z;BP_A0_4=z;BP_A0_5=z;BP_A0_6=z;BP_A0_7=z;BP_A0_8=z;BP_A0_9=z;BP_A0_10=z;
 BP_CV_0=z;BP_CV_1=z;BP_CV_2=z;BP_VAL=z;
 BATCH_ACTIVE=0u;BATCH_SLOT=0u;
 for (u32 cvi=0u;cvi < W_CV_WIN;cvi++){
 if (BATCH_ACTIVE == 8u){
 if ((BP_VAL.w0 & 1ULL) != 0ULL){
 int rc=flush_batch_v54();
 if (rc != 0){return rc;}
 }
 BATCH_ACTIVE=0u;
 }
 BATCH_SLOT=BATCH_ACTIVE;BATCH_ACTIVE=add8(BATCH_ACTIVE,1u);
 u256_t b0_lo,b0_hi;
 independent_uniform_random256(&b0_lo);
 independent_uniform_random256(&b0_hi);
 u256_t cvw=compress39_reg(IV_256,b0_lo,b0_hi);
 CV_B0_CUR.b0_lo=b0_lo;CV_B0_CUR.b0_hi=b0_hi;
 CV_CUR.cv0=(u32)cvw.w0;CV_CUR.cv1=(u32)(cvw.w0 >> 32);
 CV_CUR.cv2=(u32)cvw.w1;CV_B0_CUR.cv3=(u32)(cvw.w1 >> 32);
 CV_CUR.cv4=(u32)cvw.w2;CV_CUR.cv5=(u32)(cvw.w2 >> 32);
 CV_B0_CUR.cv6=(u32)cvw.w3;CV_B0_CUR.cv7=(u32)(cvw.w3 >> 32);
 CV_CUR.ce0=CV_B0_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2);
 u32 cw0=CV_CUR.ce0 - CV_B0_CUR.cv3 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6) - 0x428a2f98u;
 CV_CUR.ch0=0u - CV_B0_CUR.cv6 - 0x71374491u;
 CV_CUR.c9=CORE_G16 - S1_W14 - cw0;
 CV_CUR.cx0=CORE_G16 - S1_W14 - cw0 - C_BASE - CV_CUR.ch0;
 CV_CUR.done=0u;
 CV_SLOT_7=CV_SLOT_6;CV_SLOT_6=CV_SLOT_5;CV_SLOT_5=CV_SLOT_4;CV_SLOT_4=CV_SLOT_3;
 CV_SLOT_3=CV_SLOT_2;CV_SLOT_2=CV_SLOT_1;CV_SLOT_1=CV_SLOT_0;CV_SLOT_0=CV_CUR;
 CV_B0_7=CV_B0_6;CV_B0_6=CV_B0_5;CV_B0_5=CV_B0_4;CV_B0_4=CV_B0_3;
 CV_B0_3=CV_B0_2;CV_B0_2=CV_B0_1;CV_B0_1=CV_B0_0;CV_B0_0=CV_B0_CUR;
 u32 c01=CV_CUR.cv0 ^ CV_CUR.cv1,ca1=CV_CUR.cv0 & CV_CUR.cv1,c45=CV_CUR.cv4 ^ CV_CUR.cv5;
 u1 p9=(u1)(((CV_CUR.c9>>9) & (CV_CUR.c9>>10) & (CV_CUR.c9>>11)) & 1u);
 u8 a9b=and8(add8((u8)((CV_CUR.c9>>9)&0xfu),8u),0xfu);
 u1 a9e=(u1)(a9b == 15u);
 u8 S9s=add8(a9b,(u8)((CV_CUR.ce0>>9)&0xfu));
 u1 p18=(u1)(((CV_CUR.c9>>18)&(CV_CUR.c9>>19)&(CV_CUR.c9>>20)&(CV_CUR.c9>>21)) & 1u);
 u16 Sh=add16((u16)((CV_CUR.c9>>18)&0xfffu),(u16)((CV_CUR.ce0>>18)&0xfffu));
 u8 lo7=(u8)(Sh & 0x7fu),hi5=(u8)((Sh >> 7) & 0x1fu);
 u1 pg=(u1)(lo7 >= 126u);
 u1 slw=o1(o1(p9,a9e),o1(p18,pg));
 if (slw){if (CNT_S1_SLW >= CAP_S1_SLW){return CAP_ABORT;}CNT_S1_SLW++;}
 s1_v5_8blk(slw,CV_CUR.cv5,c01,ca1,c45,CV_CUR.ce0,CV_CUR.c9,CV_CUR.cx0,p9,a9e,S9s,p18,pg,lo7,hi5);
 int rc=push_s1_all8(c01,ca1,c45);
 if (rc != 0){return rc;}
 }
 if ((BP_VAL.w0 & 1ULL) != 0ULL){
 int rc=flush_batch_v54();
 if (rc != 0){return rc;}
 }
 return NOT_FOUND;
}
/* Endian-independent FIPS 180-4 big-endian byte serialization (terminal FOUND epilogue only!) */
static void store_u32_be(uint8_t *dst,u32 v){
 dst[0]=(uint8_t)(v >> 24);dst[1]=(uint8_t)(v >> 16);
 dst[2]=(uint8_t)(v >> 8);dst[3]=(uint8_t)(v);
}
static void store_u256_be(uint8_t *dst,u256_t w){
 store_u32_be(dst +  0,(u32)(w.w0));store_u32_be(dst +  4,(u32)(w.w0 >> 32));
 store_u32_be(dst +  8,(u32)(w.w1));store_u32_be(dst + 12,(u32)(w.w1 >> 32));
 store_u32_be(dst + 16,(u32)(w.w2));store_u32_be(dst + 20,(u32)(w.w2 >> 32));
 store_u32_be(dst + 24,(u32)(w.w3));store_u32_be(dst + 28,(u32)(w.w3 >> 32));
}
int find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){
 startup_init_advice_and_lanes();
 if (!phase_P0a_find_core()){return NOT_FOUND;}
 if (!phase_P0b_certify(OFF_SCRATCH.p0a.w9_11[0],OFF_SCRATCH.p0a.w9_11[1],OFF_SCRATCH.p0a.w9_11[2])){return NOT_FOUND;}
 phase_P1_P2_build_k4();
 u256_t win=vz();
 while (uorder256_lt(win,G_WIN_256)){
 int rc=run_r39_v54_online_window();
 if (rc == FOUND){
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

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (Published operation_gate_caps_v7.control = 192g in Appendix G.BR)

Every narrow branch_if in P4 tests a 1-bit wire from a charged narrow compare/bit-op (operation_gate_caps_v7.control.branch_if = integer_caps_by_width[64].select = 192g, Appendix G.BR); every if/else join, loop backedge, continue/break, and return uses the published operation_gate_caps_v7.control.branch / control.return = 192g cap (G.BR); and every non-inlined online call verified in objdump -d (26 non-recursive callees, max depth 11, 0 indirect calls, 0 nested calls in compress39_reg) charges BOTH operation_gate_caps_v7.control.call_overhead = 192g AND control.return = 192g (384g), with every callee body charged separately in full across S0a..S11c. Outer 256-bit win < G_WIN_256 and P0b stay at conditional-branch256 = 1,532.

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
|wasm_branch_if|integer_caps_by_width.select[64] (= operation_gate_caps_v7.control.branch_if)|192|31,991,729|G_WIN x 31,991,729|
|wasm_branch_join_ret|integer_caps_by_width.select[64] (= operation_gate_caps_v7.control.branch/return)|192|12,770,075|G_WIN x 12,770,075|
|wasm_call_overhead|integer_caps_by_width.select[64] (= operation_gate_caps_v7.control.call_overhead)|192|3,111,585|G_WIN x 3,111,585|

- **Evaluated Global Gate Work Bound (collision-gates-v3):** B_total = 5,049,147,199,415,271,467,376,938,162,731 (5.049147e+30 gates), **time_log2 = log2(B_total / 59073) = 86.143671323883** (memory_log2_bytes = 20, preprocessing_log2 = 70.032205, 0 online addressed-memory ops).

---

## 6. Empirical Evidence, Exact-Schedule 16-Carrier SMC Audit & Theorem 4 (P1-D8 Exact Overlap Bound)

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (experiments/manifest.json, <= 12 s Each)

All 4 sandbox scripts are pure-Python stdlib (python3 -I), declare {"kind": "full-collision"} in experiments/manifest.json (returning null pairs on all 256 trials by design; evidence consists of each script's visible deterministic self-checks), are 2x byte-identical, run in <= 12 s on 1 CPU core, and total **<= 65,536 B**:
1. **r39-v54-gate-ledger-and-ram:** Checks 80-digit Decimal collision-gates-v3 ledger (29 sites, B_win = 74,279,437,463, H_win = 12,296, G_WIN = 67,974,069,221,580,472,774, B_total = 5,049,147,199,415,271,467,376,938,162,731, time_log2 = 86.143671323883, store[64, ab=15] = 100,821,131, exhibited D1–D4 preproc_advice_disc_*, register-only P1-D1 P0b P(miss) < 10^{-6}, Same-CV Thm 4 ov & ovd < 2^{-78}), <= 1 MiB RAM (835,771 B & 854,764 B), live Stage D1–D3 (W11 8,192/8,192, 44/44 ADV_MEM), live P0a (104,339,392), 2,048/2,048 alg-S3, 256 live P1-D1 P0b, 'abc', id=351, Pr[F_8] = 9/128, 32,768 4-plane F_9.
2. **r39-v54-e2e-claw-kernel:** Dynamically builds P1/P2, exhaustively verifies ALL 4 planes' verbatim ru4 (b30=0 462g & b30=1 442g) + k=8 s15 (0 FN / 4 x 524,288, 0 FP / 4 x 4,096), 4x (b31, b30) push_a0_4planes, 4s-mid classification, 16/16 pick16_b, s1_v5_8blk, P1-D8 recovery, OUTBUF_0..7 big-endian + 3-block FIPS-180-4 check, **20/20 bit-exact Window-10000 64-CV (256 plane-CV equiv) replay** ([6, 16, 6027, 743, 394, 168, 163, 46, 11, 6, 1374, 1501, 1543, 78, 23, 14, 1, 0, 0, 0]), **20/20 live cap aborts**, and 16 fresh natural CVs (64 plane-CV equiv).
3. **r39-v54-16carrier-smc:** Proves 120/120 disjointness of C00..C15, replays 8 39-step SFS witnesses (+ 2 live Same-CV sibling 39R SFS witnesses from fx[152]), runs full exact-schedule SMC on 2 distinct CVs + 2 paired Same-CV sibling pairs (g,g') + 252 row-18 probes (256 distinct CVs, 0 fails), and recomputes all 7 modes' Bonf-9 Student-t LCBs + Same-CV Mode7/Mode8 Bonf-14 Chan UCBs & ded_within = 2^{-80.2304} < 2^{-78} (4.69x).
4. **r39-v54-op-counter-and-live-pairs:** Verifies 16/16 distinct-CV live 4-plane Standard-IV 2-block pairs + 4 live Same-CV sibling pairs (g,g', Appendix A.5) + 236 fresh CVs, checks Window-10000 29-site × 42-op obs <= chg audit (B_win = 74,279,437,463, 0 undercounts), 16,384-window Maurer–Pontil LCBs (107.9313 > 107.93, 133.7544 > 133.75), and 8,192-win Same-CV bounded MP/CP UCBs (S_sib <= 269.1282, |A_0^{(455)}| <= 0.019915, Pr[S=1] <= 2^{-13.7022}).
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

### 6.4 Theorem 4 (Bounded Sample-Path Cross-CV + Empirical Same-CV P1-D8 Within-CV Bound, Exact 80-Digit Decimal)

For one capped Super-Window over $W_{\mathrm{CV}} = 12,288$ fresh i.i.d. uniform 512-bit blocks $B_0^{(0)}, \dots, B_0^{(12287)}$ (all 4 planes):
1. **Pointwise Exact P1-D8 Within-CV Inequality:** For each CV $i$, let $g_{i,1}, \dots, g_{i,N_i}$ be the verified good pairs reaching filter_step18_good_pair, $S(g) = \mathbf{1}[g \text{ passes Step-18/19 filter}]$, $Z(g) = \mathbf{1}[g \text{ collides via } C_{00}\dots C_{15}] \le S(g)$, and $Y_i = \mathbf{1}[\text{CV } i \text{ collides}]$. Because set_cv_done fires ONLY after an earlier $S(g_{i,j}) = 1$ ($j < k$):
   $$Y_i \ge \sum_{k=1}^{N_i} Z(g_{i,k}) - \sum_{1 \le j < k \le N_i} \mathbf{1}[S(g_{i,j}) = 1 \land Z(g_{i,k}) = 1], \qquad S_{\mathrm{sib}} := \sum_{i=0}^{12287} \binom{N_i}{2} \in [0, 103,285].$$
   By the deterministic per-CV cap ($N_i \le 455$ before CAP_ABORT), **BOTH $S_{\mathrm{sib}} \le 103,285$ and the cross-CV bound below are strictly bounded (ZERO uncapped moments)**. Across **8,192 strictly disjoint windows (win_id = 50000..58191, 100,663,296 CVs, 288,872 live same-CV sibling pairs, aborts = 0, vfail = 0) + 25,968 fresh verified 39R SFS hits (sfail = 0, vfail = 0, Appendix A.5):**
   - **Bounded $S_{\mathrm{sib}}$ (n = 8,192):** mean = 35.2627, sd = 7.4836, max = 70 <= 103,285 -> **Bonf-14 DF MP UCB $= 269.1282$**.
   - **Step-18/19 Sibling Census (288,872 live pairs):** w18_eq = 0/288,872 (mean HD 9.705 bits), e18m_both = 0, s18_both = 0, s18_g = 8 -> **Bonf-14 Clopper–Pearson UCB $\Pr[S(g)=1] \le 2^{-13.7022}$**.
   - **Honest Same-CV Paired & Conditioned SMC (25,968 verified SFS collisions):** On Mode7_SameCV_Paired (1,024 paired CVs), we find modest positive correlation **rho = +0.2740 (99.9% CI [0.176, 0.366])**, shifting $\mathbb{E}[p(g)p(g')]$ by only +0.13 bits to 2^{-149.4071} (UCB 2^{-149.2742}). Directly conditioning on live E18_mask(g)=1 siblings in Mode8_SameCV_E18Mask1 (n = 631) gives mean = 2^{-74.7064}, **Bonf-14 t-UCB = 2^{-74.6004}** (and **100% DF-MP UCB $= 2^{-74.4493}$**; 8/8 S(g)=1 siblings in [2^-76.045, 2^-73.582]). Thus:
   $$\mathrm{ded}_{\mathrm{within}} \le 269.1282 \cdot 2^{-13.7022} \cdot 2^{-74.6004} = 7.050641e-25 = 2^{-80.2304} \quad (\text{and } 7.828981e-25 = 2^{-80.0794} \text{ via DF-MP}).$$
2. **Deterministic Bounded Cross-CV Domination (Zero Uncapped Moments):** Define the deterministic prefix $A_i^{(455)}$ taking up to 210 Tier-1 and 245 Tier-2 verified good pairs for CV $i$ ($|A_i^{(455)}| \le 455$ identically!) and $\tilde{E}_i^{(455)} := \mathbf{1}[\exists\, g \in A_i^{(455)} : \text{CV}_i \text{ collides}]$. Then $Y_i \le \tilde{E}_i^{(455)}$ on EVERY sample path (since caps abort before index 455 can be exceeded), and $\tilde{E}_i^{(455)}$ are strictly i.i.d. $\mathrm{Bernoulli}(q)$ with $q \le \mathbb{E}[|A_0^{(455)}|] \cdot 2^{-60}$. Across n = 100,663,296 CVs (max = 7 <= 455, mean = 0.019769), **Bonf-14 DF MP UCB $\mathbb{E}[|A_0^{(455)}|] \le 0.019915 \le 0.025$**, giving:
   $$p_{\mathrm{win}} \ge S_{\mathrm{LB}} - \underbrace{\left(\mathrm{ded}_{\mathrm{within}} + \binom{12,288}{2} (0.019915 \cdot 2^{-60})^2\right)}_{7.050641e-25\, <\, 2^{-78}} > S_{\mathrm{LB}} - 2^{-78} =: p_{\mathrm{win,LB}} = 7.3557461798e-21$$
   (**4.69x margin** below 2^-78 via t-UCB, **4.23x margin** via DF-MP UCB, combined union FWER <= 0.0136; Table 7.1 gives All-14 FWER=0.01 = +0.001060 bits!).
3. **Amplification & Fresh-Coin Probability:** All $G_{\mathrm{WIN}} = \lceil 0.500 / p_{\mathrm{win,LB}} \rceil = 67,974,069,221,580,472,774$ Super-Windows are strictly i.i.d. Combining with P1-D1 P0b fail probability $p_{\mathrm{P0b,fail}} \le 1.8785e-10 \ll 10^{-6}$ gives $\Pr_{\mathrm{coins}}[\text{success} \mid H] \ge \mathbf{0.393469 > 0.39}$ (0.392469 > 0.39 with $\varepsilon_{\mathrm{prep}} = 0.001$).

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
|**Double-Claw v5.4 Primary (Submitted)**|**Zero online addressed memory (0 ops)**, collision-gates-v3 (29 sites, CAP+1, exhibited <=192g G.BR circuits, p0_discover_advice_bounded_v54.c 2^{76.59}), P1-D8 (107.93/133.75, ded=2^{-78}), 16c Bonf-9 t-LCBs (2^{-74.3550}/2^{-75.2920}), 835,771 B RAM|**86.143671**|+0.000000|**-41.856329**|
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

#### A.1.3 Verbatim Plain-Decimal First 256 Held-Out Windows (win_id = 20000..20255)
- good_t1[0..255]:
```text
95,123,99,108,123,103,120,123,125,105,103,124,127,118,110,119,98,106,104,126,105,112,88,103,116,102,110,95,119,94,115,106,109,112,113,117,111,114,102,97,114,113,113,112,114,107,130,107,106,114,109,100,111,122,111,105,103,122,116,92,99,101,112,128,125,125,128,110,97,98,94,85,110,110,108,113,92,110,123,118,97,97,110,110,109,111,99,100,110,86,90,139,125,72,114,106,126,95,94,123,124,122,100,105,104,129,108,114,104,113,120,125,96,104,128,105,122,100,106,117,129,111,103,120,121,121,131,105,109,96,132,108,114,105,111,96,139,128,133,116,114,115,115,124,103,102,91,112,122,99,123,102,118,110,100,92,118,109,100,108,109,132,116,107,113,105,84,98,106,112,103,103,124,77,120,116,91,102,113,101,106,95,107,118,110,100,87,104,98,103,111,96,107,111,111,94,100,121,97,94,105,123,107,77,91,117,116,105,106,108,120,106,113,91,111,106,108,102,113,108,129,116,96,124,123,114,114,101,101,110,98,135,102,124,128,114,111,124,92,102,126,117,124,111,111,100,117,88,109,114,121,127,119,100,106,115
```
- good_t2[0..255]:
```text
123,134,137,133,132,124,128,131,140,147,130,113,133,137,135,136,120,135,114,120,129,110,120,148,143,143,134,147,135,135,152,138,115,138,141,144,130,123,134,136,142,161,124,132,140,133,108,130,130,124,160,148,145,129,136,136,149,147,130,109,110,137,130,156,157,121,150,113,155,163,135,132,138,133,147,109,114,142,130,155,118,163,122,119,148,145,165,132,139,123,145,117,139,145,145,132,129,124,136,131,155,150,132,127,129,129,128,146,127,138,172,147,131,135,135,144,124,127,134,137,149,111,152,147,124,132,131,128,167,121,144,145,132,152,146,113,144,146,141,143,128,130,147,126,115,135,123,125,128,104,117,131,125,132,145,130,117,109,150,141,140,133,158,120,165,127,136,139,130,148,127,134,143,124,135,142,119,131,130,124,130,133,124,145,146,137,127,143,147,133,148,109,122,145,118,143,164,124,164,143,136,158,144,142,145,126,118,137,136,135,139,155,138,132,150,126,144,130,134,155,126,142,119,150,147,152,133,147,126,139,134,144,141,130,134,113,134,151,137,140,117,115,123,125,141,120,123,128,120,127,108,103,120,125,149,110
```

### A.2 Exact-Schedule 16-Carrier SMC Dataset (7 x 4,096 Reps, 300,127 Verified compress39 SFS Hits, 0 Schedule/Verify Fails, SHA-256 fd30b923d9845031313ac1261bbdc13e7e3193bca532149f31cf3091f363c2ce)

Every mode below has **4,096 / 4,096 strictly distinct CVs (0 reuse)**; t_crit(df=4,095, FWER=0.01) = 3.060739 (FWER=0.001: 3.695616). Exact 16-block Chan parallel-variance sufficient statistics (n_b, mean_b, ss_b) allow 16-digit bit-exact recomputation of mean, var, SE, and t-LCB over all 4,096 replicates directly from this document, followed by the verbatim first 16 individual replicates of each mode.

#### T1_Mode0_UnifF9 (reps=4096, hits=54213, uniq_cvs=4096, mean=2^-74.305589, t_lcb=2^-74.335206, t_lcb_001=2^-74.341426)
```text
CHAN16: 256,4.4771549145e-23,8.6776204071e-44;256,4.4272026349e-23,8.6124548251e-44;256,4.2379326482e-23,7.3597095766e-44;256,4.1106118027e-23,8.0627831612e-44;256,4.0517289742e-23,8.0753761600e-44;256,4.1912835757e-23,6.6258287890e-44;256,4.3214075458e-23,7.7848308235e-44;256,4.2144700629e-23,8.7063061616e-44;256,4.1982824430e-23,8.2796332331e-44;256,4.2360055942e-23,8.6693256292e-44;256,4.2856793533e-23,9.8858159618e-44;256,4.3817301020e-23,7.7503746739e-44;256,4.3259473202e-23,9.6128173122e-44;256,4.4925018251e-23,9.9798906235e-44;256,4.4030007187e-23,8.5973733966e-44;256,4.1794877642e-23,8.3135201199e-44
3.339517e-23,6.250457e-23,4.035268e-23,6.179647e-23,5.191272e-23,2.170230e-23,3.924551e-23,4.577412e-23,6.964791e-23,6.257602e-23,6.844469e-23,1.922434e-23,3.910435e-23,3.951487e-23,4.181054e-23,8.019248e-23
```
#### T1_Mode1_LiveV54 (reps=4096, hits=53759, uniq_cvs=4096, mean=2^-74.323975, t_lcb=2^-74.354133, t_lcb_001=2^-74.360468)
```text
CHAN16: 256,4.2697658467e-23,8.8894794118e-44;256,4.1721528646e-23,8.8800537665e-44;256,3.9852037039e-23,7.1525471477e-44;256,4.2425752617e-23,7.6540112313e-44;256,4.3056484806e-23,9.4073966771e-44;256,4.3807394473e-23,9.1482112878e-44;256,4.2873127716e-23,7.5492639230e-44;256,4.3526604267e-23,9.0039505511e-44;256,4.0560571241e-23,7.3349932391e-44;256,4.1275507778e-23,8.7561825682e-44;256,4.1911358801e-23,8.1301954912e-44;256,4.1506873003e-23,9.2793304242e-44;256,4.3701302897e-23,1.0167036759e-43;256,4.3096684954e-23,8.6292640287e-44;256,4.1966385578e-23,8.0982054321e-44;256,4.2686541365e-23,8.4836838427e-44
5.776093e-23,5.352766e-23,5.881495e-23,5.093870e-23,6.527920e-23,4.611536e-23,9.447562e-23,4.048842e-23,2.524970e-23,3.411668e-23,2.420552e-23,1.003590e-23,3.103045e-23,3.898043e-23,4.848371e-23,4.337041e-23
```
#### T1_Mode2_V54Engine (reps=4096, hits=54140, uniq_cvs=4096, mean=2^-74.303619, t_lcb=2^-74.333501, t_lcb_001=2^-74.339778)
```text
CHAN16: 256,4.3309793843e-23,8.6389031559e-44;256,4.2404758515e-23,8.7394159843e-44;256,4.2486523300e-23,8.9502203237e-44;256,4.2013017658e-23,9.2626796722e-44;256,4.3062741763e-23,8.2436720305e-44;256,4.4254531736e-23,8.2567380191e-44;256,4.2718883555e-23,8.2294555285e-44;256,4.4015312980e-23,9.4834611642e-44;256,4.1808741274e-23,7.4626139935e-44;256,4.3046367947e-23,8.7169132055e-44;256,4.4616811883e-23,8.9916946452e-44;256,4.3119414878e-23,8.1240519107e-44;256,4.3545989885e-23,7.5023252727e-44;256,4.2955976673e-23,9.1973685925e-44;256,4.0919636769e-23,9.0766245618e-44;256,4.2002491911e-23,9.2012792971e-44
4.424317e-23,5.631884e-23,8.895046e-23,5.764232e-23,4.308484e-23,6.669228e-23,5.152979e-23,1.353899e-23,6.564905e-23,6.090791e-23,3.809414e-23,2.255013e-23,7.407064e-23,3.171595e-23,1.848041e-23,2.131092e-23
```
#### T1_Mode3_P0b351 (reps=4096, hits=53796, uniq_cvs=4096, mean=2^-74.312148, t_lcb=2^-74.341657, t_lcb_001=2^-74.347854)
```text
CHAN16: 256,4.2977274795e-23,7.7237285200e-44;256,4.1442202878e-23,8.0940575194e-44;256,4.1910421544e-23,8.0622875404e-44;256,4.0479776672e-23,7.9465258053e-44;256,4.4346862971e-23,9.7246012725e-44;256,4.3765855316e-23,8.1147320454e-44;256,4.2230658541e-23,7.8675560053e-44;256,4.2120452636e-23,7.3622166771e-44;256,4.3934040769e-23,8.7464957996e-44;256,4.3181158428e-23,8.9484226252e-44;256,4.2796631861e-23,6.6939705712e-44;256,4.2298222844e-23,9.4539269841e-44;256,4.3003192726e-23,8.2041219654e-44;256,4.3164671669e-23,9.4178498492e-44;256,4.1765141536e-23,8.1277418634e-44;256,4.2818918122e-23,8.5707237475e-44
5.482631e-23,2.659862e-23,3.896688e-23,3.890297e-23,1.860164e-23,2.596215e-23,6.014070e-23,1.328312e-23,3.560278e-23,5.352003e-23,4.132740e-23,4.624750e-23,2.523681e-23,3.376920e-23,4.524246e-23,9.497220e-23
```
#### T2_Mode0_UnifF9 (reps=4096, hits=28018, uniq_cvs=4096, mean=2^-75.250275, t_lcb=2^-75.290822, t_lcb_001=2^-75.299377)
```text
CHAN16: 256,2.1838288583e-23,4.7189209125e-44;256,2.3208784782e-23,4.0840701221e-44;256,2.1375737444e-23,3.9145234286e-44;256,2.3111306181e-23,4.4643039613e-44;256,2.1678405129e-23,3.8363862008e-44;256,2.1667853646e-23,4.1916959624e-44;256,2.2168835619e-23,4.0504637293e-44;256,2.2633995391e-23,4.1015744793e-44;256,2.2032079238e-23,3.8897237300e-44;256,2.3308651966e-23,4.7909818996e-44;256,2.2557387973e-23,3.8822715121e-44;256,2.2031403960e-23,4.6931083549e-44;256,2.3118530647e-23,5.1040409256e-44;256,2.1182216149e-23,3.9491224622e-44;256,2.2461286742e-23,4.2334314845e-44;256,2.1690880474e-23,4.0215924925e-44
8.309736e-24,8.078040e-24,3.325449e-23,2.370785e-23,4.358435e-23,2.289618e-23,2.353851e-23,6.940567e-24,1.810449e-24,3.249408e-23,1.076852e-23,1.699012e-23,2.275546e-23,1.616928e-23,8.811957e-25,4.633515e-23
```
#### T2_Mode1_LiveV54 (reps=4096, hits=28174, uniq_cvs=4096, mean=2^-75.250881, t_lcb=2^-75.291374, t_lcb_001=2^-75.299918)
```text
CHAN16: 256,2.3645737675e-23,4.7602046446e-44;256,2.3141175200e-23,4.3216478803e-44;256,2.1417597679e-23,3.5749029158e-44;256,2.1784419279e-23,4.1111413420e-44;256,2.2221964273e-23,4.1585677575e-44;256,2.1999585824e-23,3.8148161650e-44;256,2.1988011660e-23,3.9429392040e-44;256,2.1930898694e-23,4.0385539829e-44;256,2.1135917405e-23,3.6917451398e-44;256,2.3272010954e-23,4.8807776438e-44;256,2.2853245932e-23,4.9082806433e-44;256,2.2552649369e-23,4.5069852400e-44;256,2.1956374972e-23,5.0502483152e-44;256,2.1871542411e-23,4.0913760212e-44;256,2.2585955250e-23,4.0143444187e-44;256,2.1559084979e-23,3.8127387456e-44
2.953551e-23,4.755079e-23,2.600835e-23,3.236402e-23,2.053662e-23,1.464389e-23,2.455094e-23,1.737168e-23,2.688993e-23,2.382949e-23,8.462872e-24,7.194208e-23,5.257476e-23,1.313302e-23,2.053267e-23,6.119433e-24
```
#### T2_Mode2_V54Engine (reps=4096, hits=28027, uniq_cvs=4096, mean=2^-75.241354, t_lcb=2^-75.282555, t_lcb_001=2^-75.291251)
```text
CHAN16: 256,2.2586741359e-23,4.2282595339e-44;256,2.1232856027e-23,4.5263440047e-44;256,2.3545614074e-23,4.6608749991e-44;256,2.3138604420e-23,5.0848383064e-44;256,2.2616849034e-23,4.6304811255e-44;256,2.2340479615e-23,4.5767911793e-44;256,2.3660578920e-23,5.0271198171e-44;256,2.2364701641e-23,4.5928080300e-44;256,2.3680592952e-23,4.0989017166e-44;256,2.1708853758e-23,3.8788268190e-44;256,2.1179375927e-23,3.5356752044e-44;256,2.2720190859e-23,4.5538141538e-44;256,2.0630753880e-23,4.1656737559e-44;256,2.1965397968e-23,4.0179041809e-44;256,2.2965299294e-23,4.0900597687e-44;256,2.1937188910e-23,5.1740496338e-44
1.556979e-23,2.627951e-23,2.794538e-23,4.206023e-23,1.995446e-23,7.774396e-25,1.580296e-24,3.087233e-23,3.055140e-23,6.982004e-23,2.139752e-23,2.327015e-23,2.009550e-23,3.897817e-23,4.306730e-23,1.839262e-23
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
static const u32 D_K39[18]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u};
static const u32 D_DELTA16[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u};static inline int d_chg(u64 *s,u64 c){if(*s+c>CAP_DISC_STEPS){*s=CAP_DISC_STEPS;return 0;}*s+=c;return 1;}
static inline u32 d_rr(u32 x,u32 n){return (x>>n)|(x<<(32u-n));}static inline u32 d_S0(u32 x){return d_rr(x,2u)^d_rr(x,13u)^d_rr(x,22u);}static inline u32 d_S1(u32 x){return d_rr(x,6u)^d_rr(x,11u)^d_rr(x,25u);}
static inline u32 d_s0(u32 x){return d_rr(x,7u)^d_rr(x,18u)^(x>>3u);}static inline u32 d_s1(u32 x){return d_rr(x,17u)^d_rr(x,19u)^(x>>10u);}static inline u32 d_S(u32 x,int q){return q?d_S1(x):d_S0(x);}
static inline u32 d_ch(u32 x,u32 y,u32 z){return (x&y)^((~x)&z);}static inline u32 d_maj(u32 x,u32 y,u32 z){return (x&y)^(x&z)^(y&z);}static inline u32 d_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_ch(x+dx,y+dy,z+dz)-d_ch(x,y,z);}
static inline u32 d_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_maj(x+dx,y+dy,z+dz)-d_maj(x,y,z);}static inline u32 d_pa(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev-(ap-d_S0(a1)-d_maj(a1,a2,a3));}
static inline u32 d_par(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;return (0x6996u>>(x&15u))&1u;}static inline u32 d_msb(u32 x){u32 r=0u;if(x>>16u){x>>=16u;r+=16u;}if(x>>8u){x>>=8u;r+=8u;}if(x>>4u){x>>=4u;r+=4u;}if(x>>2u){x>>=2u;r+=2u;}return r+(x>>1u);}
static inline u32 d_ctz(u32 x){return d_msb(x&(0u-x));}static inline u32 d_pop(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=x>>8u;return (x+(x>>16u))&0x3fu;}
static inline u32 d_pop64(u64 x){return d_pop((u32)x)+d_pop((u32)(x>>32u));}static inline u32 d_ctz64(u64 x){u64 l=x&(0ULL-x);return (l>>32u)?(32u+d_msb((u32)(l>>32u))):d_msb((u32)l);}
static inline u64 d_sm64(u64 *st){u64 z=(*st+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}
static inline int d_chk(u32 x,u32 dx,u32 xx,u32 ds,int q){u32 p=x+dx;return (x^p)==xx&&(d_S(p,q)-d_S(x,q))==ds;}static inline u32 d_sm(u32 x,u32 sm){u32 v=0u,k=0u;F(b,32u)if(B(x,b)){v=B(sm,k)?(v-(1u<<b)):(v+(1u<<b));k++;}return v;}
static inline int d_f11(u32 w,u32 dw){u32 d=d_s0(w+dw)-d_s0(w);if(d==0x2000be60u||d==0xe000be60u)return 1;return (d==0x2000bde0u||d==0xe000bde0u||d==0x20013e60u||d==0xe0013e60u||d==0x20013de0u||d==0xe0013de0u)?2:0;}
typedef struct{u8 ch[32],br[33],wt[33],act[32];u32 pos[33],neg[33];int st;}exp_cur_t;typedef struct{u8 pos[16],trit[16],k;int st;}mdiff_cur_t;typedef struct{u32 val[33];u8 ch[32],br[33];int st;}chz_cur_t;
typedef struct{u32 a10[33],a11[33];u8 ch[32],b14[33],b13[33],b12[33];int st;}a1011_cur_t;typedef struct{exp_cur_t ec;u32 x,si;int hx;}wsig_cur_t;typedef struct{u64 w[LF_W];u8 c;}lf_t;typedef struct{u32 bm[32],bk,bu;lf_t br[32],bv[30],ck[12];u8 nc;}sym_t;
typedef struct{lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[2][32];sym_t sb,st;u64 cv[352][S15_NB],evw[640];u16 rdat[S15_MAXR][32],hc[S15_HT],ho[16384],ties[4096];u32 hk[S15_HT],brow[32],eqm[13];u8 rlen[S15_MAXR],act[S15_MAXA],eqc[13];
u32 na,bv,mm,out_s15_piv[2],out_s15_msk[2],out_s15_xor[2],out_s15_and[2],out_s15_or[2],out_ru4_p1[2],out_ru4_tot[2];}s15_t;
typedef struct{s15_t s15;u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];u32 rpm[32],req_m[64],rows[32],vecs[20],e8_pm[32],a_pm[3][32],e_pm[3][32];
u8  rpr[32],rph[32],req_r[64],e8_pr[32],e8_ph[32],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];u32 e10_l[16],e9_l[256],e13_l[16],e11_l[64],e12_l[64],a13_l[64],a9_l[8192],e17_l[256];u32 hi_v[64],hi_c[64],ws[3][64],as[3][64],es[3][64],A[18],E[18];
u32 out_tab10[36],out_l2[8],out_w11_base,out_w11_mask,out_w11_sub;u64 out_adv[6][4];}disc_mem_t;static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");
static int d_can_s(u32 d,u32 mask,u64 *sp){CHG(sp,1ULL);u8 brs=1u;F(b,32u){u32 db=B(d,b),mb=B(mask,b);u8 nb=0u;F(br,2u)if(B(brs,br)){if(!mb){if(br==db)nb|=(u8)(1u<<br);}
else for(int v=-1;v<=1;v++){int df=v-(int)br;if((u32)(df&1)==db)nb|=(u8)(1u<<(df<0));}}
brs=nb;if(!brs)return 0;}return 1;}
static int d_next_exp(u32 d,u32 mw,exp_cur_t *c,u32 *xo,u64 *sp){int b;if(!c->st){c->st=1;c->br[0]=c->wt[0]=0u;c->pos[0]=c->neg[0]=0u;b=0;F(i,32u)c->ch[i]=c->act[i]=0u;}
else{b=31;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b<0)return 0;c->ch[b]++;}
while(b>=0){
CHG(sp,1ULL);if(b==32){*xo=c->pos[32]|c->neg[32];return 1;}u32 u=(u32)b,db=B(d,u),br=c->br[b];if((db^br)==0u){
c->act[b]=0u;c->br[b+1]=(u8)br;c->wt[b+1]=c->wt[b];c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b];if(b+1<32)c->ch[b+1]=0u;b++;}else if(c->wt[b]<mw&&c->ch[b]<=1u){
c->act[b]=1u;c->wt[b+1]=(u8)(c->wt[b]+1u);if(c->ch[b]==0u){c->br[b+1]=0u;c->pos[b+1]=c->pos[b]|(1u<<u);c->neg[b+1]=c->neg[b];}
else{c->br[b+1]=1u;c->pos[b+1]=c->pos[b];c->neg[b+1]=c->neg[b]|(1u<<u);}
if(b+1<32)c->ch[b+1]=0u;
b++;}else{b--;while(b>=0&&(!c->act[b]||c->ch[b]>=1u))b--;if(b>=0)c->ch[b]++;}}return 0;}
static int d_next_md(u32 mask,mdiff_cur_t *c,u32 *vo,u64 *sp){CHG(sp,1ULL);if(!c->st){c->st=1;c->k=0u;F(b,32u)if(B(mask,b)&&c->k<16u){c->pos[c->k]=(u8)b;c->trit[c->k++]=0u;}}
else{u32 i=0u;while(i<c->k&&c->trit[i]==2u){c->trit[i]=0u;i++;}if(i==c->k)return 0;c->trit[i]++;}
u32 v=0u;F(i,c->k){if(c->trit[i]==1u)v+=(1u<<c->pos[i]);else if(c->trit[i]==2u)v-=(1u<<c->pos[i]);}
*vo=v;return 1;}
static int d_rref(disc_mem_t *m,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],u64 *sp){CHG(sp,64ULL);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;F(b,31u)if(B(dx,b)!=B(c,b)){m->req_m[n]=(1u<<b);m->req_r[n++]=(u8)B(c,b+1u);}F(b,32u)m->rows[b]=0u;
F(j,32u){u32 v=d_S(1u<<j,q);F(b,32u)if(B(v,b))m->rows[b]|=(1u<<j);}
F(b,31u)if(B(dl,b)!=B(cy,b)){m->req_m[n]=m->rows[b];m->req_r[n++]=(u8)B(cy,b+1u);}
F(b,32u){pm[b]=0u;pr[b]=ph[b]=0u;}
F(i,n){
u32 mv=m->req_m[i];u8 rv=m->req_r[i];while(mv){u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}}if(!mv&&rv)return 0;}return 1;}
static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[20],u64 *sp){CHGU(sp,32ULL);F(hi,32u)if(ph[hi])F(h2,32u)if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}u32 base=0u,nf=0u;F(hi,32u)if(ph[hi]&&pr[hi])base|=(1u<<hi);
F(fb,32u)if(!ph[fb]){u32 v=(1u<<fb);F(hi,32u)if(ph[hi]&&B(pm[hi],fb))v|=(1u<<hi);if(nf<20u)vecs[nf++]=v;}
*bo=base;return nf;}
static u32 d_enum(disc_mem_t *m,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,u64 *sp){if(!d_rref(m,dx,xx,q,dl,m->rpm,m->rpr,m->rph,sp))return 0u;u32 base=0u,nf=d_basis(m->rpm,m->rpr,m->rph,&base,m->vecs,sp),cnt=1u;out[0]=base;
F(k,nf){if(cnt*2u>mx)return 0u;F(i,cnt){CHGU(sp,1ULL);out[cnt+i]=out[i]^m->vecs[k];}cnt<<=1;}
u32 n=0u;F(i,cnt){CHGU(sp,1ULL);if(d_chk(out[i],dx,xx,dl,q))out[n++]=out[i];}return n;}static int d_next_sig(disc_mem_t *m,u32 d,u32 x,int q,u32 *io,u32 *do_,u64 *sp){CHG(sp,1ULL);u32 xs=d_S(x,q),k=d_pop(xs);if(k>19u)return 0;u32 lim=1u<<k;
while(*io<lim){CHG(sp,1ULL);u32 ds=d_sm(xs,(*io)++);if(d_rref(m,d,x,q,ds,m->rpm,m->rpr,m->rph,sp)){*do_=ds;return 1;}}
return 0;}static int d_next_wsig(disc_mem_t *m,u32 d,u32 mw,int q,wsig_cur_t *w,u32 *xo,u32 *dso,u64 *sp){for(;;){if(w->hx&&d_next_sig(m,d,w->x,q,&w->si,dso,sp)){*xo=w->x;return 1;}if(!d_next_exp(d,mw,&w->ec,&w->x,sp)){w->hx=0;return 0;}
w->hx=1;w->si=0u;}}
static u32 d_ch_x(disc_mem_t *m,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,u64 *sp){if(!d_rref(m,dx,xx,1,dl,m->rpm,m->rpr,m->rph,sp))return 0u;
u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u)ch[i]=0u;val[0]=0u;br[0]=0u;int b=0;while(b>=0&&n<mx){
CHGU(sp,1ULL);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt)out[n++]=val[32];b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);if(m->rph[b]&&d_par(nv&m->rpm[b])!=m->rpr[b])continue;
int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u))continue;val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32)ch[b+1]=0u;b++;}return n;}
static int d_next_ch_z(const disc_mem_t *m,u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t *c,u32 *zo,u64 *sp){u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u)c->ch[i]=0u;b=0;}else b=31;while(b>=0){
CHG(sp,1ULL);if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;}if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}
u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(m->e8_ph[b]&&d_par(nv&m->e8_pm[b])!=m->e8_pr[b])continue;int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u))continue;
c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);if(b+1<32)c->ch[b+1]=0u;b++;}return 0;}static int d_next_a1011(const disc_mem_t *m,u32 a13,u32 a12,u32 a9,u32 M12,a1011_cur_t *c,u32 *a10o,u32 *a11o,u64 *sp){
u32 a13p=a13+m->dA[13],a9p=a9+m->dA[9];int b;if(!c->st){c->st=1;c->a10[0]=c->a11[0]=0u;c->b14[0]=c->b13[0]=c->b12[0]=0u;F(i,32u)c->ch[i]=0u;b=0;}else b=31;while(b>=0){
CHG(sp,1ULL);if(b==32){*a10o=c->a10[32];*a11o=c->a11[32];return 1;}if(c->ch[b]>=4u){c->ch[b]=0u;b--;continue;}u32 u=(u32)b,ab=c->ch[b]++,b10=ab&1u,b11=ab>>1u,b12=B(a12,u),b12p=b12^B(m->xA[12],u),bm=B(M12,u);if(((b12&b11)^(b12&b10)^(b11&b10))!=bm)continue;
int df13=(int)((b12p&b11)^(b12p&b10)^(b11&b10))-(int)bm-(int)c->b13[b];if((u32)(df13&1)!=B(m->dMaj[13],u))continue;u32 b13=B(a13,u),b13p=B(a13p,u),b9=B(a9,u),b9p=B(a9p,u);
int df14=(int)((b13p&b12p)^(b13p&b11)^(b12p&b11))-(int)((b13&b12)^(b13&b11)^(b12&b11))-(int)c->b14[b];if((u32)(df14&1)!=B(m->dMaj[14],u))continue;
int df12=(int)((b11&b10)^(b11&b9p)^(b10&b9p))-(int)((b11&b10)^(b11&b9)^(b10&b9))-(int)c->b12[b];if((u32)(df12&1)!=B(m->dMaj[12],u))continue;
c->a10[b+1]=c->a10[b]|(b10<<u);c->a11[b+1]=c->a11[b]|(b11<<u);c->b14[b+1]=(u8)(df14<0);c->b13[b+1]=(u8)(df13<0);c->b12[b+1]=(u8)(df12<0);if(b+1<32)c->ch[b+1]=0u;b++;}return 0;}static u32 d_derive_r2(const u32 *t,u32 e8,u32 e9){
u32 x9=t[17],e9p=e9+t[11],dc=t[12]-D_DELTA16[10]-t[29],rv=0u,br=0u;F(b,32u){if(B(x9,b)){u32 c0=B(e9,b),c1=B(e9p,b),e8b=B(e8,b),tb=B(dc,b);F(q,2u){int df=(int)(c1?e8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q)rv|=(1u<<b);br=(df<0);break;}}
}else br=(-(int)br<0);}return rv;}static u32 d_step_w(disc_mem_t *m,u32 r,u64 *sp){CHGU(sp,1ULL);u32 A1=m->A[r-1u],A2=m->A[r-2u],A3=m->A[r-3u],E1=m->E[r-1u],E2=m->E[r-2u],E3=m->E[r-3u];
u32 t1=m->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r],ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=m->A[r-4u]+t1;if(d_dch(E1,m->dE[r-1u],E2,m->dE[r-2u],E3,m->dE[r-3u])!=m->dCh[r]||d_dmaj(A1,m->dA[r-1u],A2,m->dA[r-2u],A3,m->dA[r-3u])!=m->dMaj[r])return 0u;
u32 Ap1=A1+m->dA[r-1u],Ap2=A2+m->dA[r-2u],Ep1=E1+m->dE[r-1u],Ep2=E2+m->dE[r-2u],idx=r-14u,nsol=0u,wl[33];u8 ch[32],ca[33],ce[33],cc[33],cm[33];F(i,32u)ch[i]=0u;wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;while(b>=0&&nsol<64u){CHGU(sp,1ULL);if(b==32){
u32 wv=wl[32],ar=ba+wv,er=be+wv;if(d_chk(ar,m->dA[r],m->xA[r],m->dS0[r],0)&&d_chk(er,m->dE[r],m->xE[r],m->dS1[r],1)&&
(r!=16u||(d_s1(wv+0xf7801000u)-d_s1(wv))==(0u-0x0601dcd4u))){m->ws[idx][nsol]=wv;m->as[idx][nsol]=ar;m->es[idx][nsol]=er;nsol++;}b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}
u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);if(m->a_ph[idx][b]&&d_par((ba+nw)&m->a_pm[idx][b])!=m->a_pr[idx][b])continue;if(m->e_ph[idx][b]&&d_par((be+nw)&m->e_pm[idx][b])!=m->e_pr[idx][b])continue;
u32 eb=se&1u,ab=sa&1u,ep=eb^B(m->xE[r],u),ap=ab^B(m->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(m->dCh[r+1u],u))continue;
int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((u32)(dfm&1)!=B(m->dMaj[r+1u],u))continue;wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32)ch[b+1]=0u;b++;}return nsol;}
static int d_s14_17(disc_mem_t *m,u32 n17,u64 *sp){u32 n14=d_step_w(m,14u,sp);F(i4,n14){m->A[14]=m->as[0][i4];m->E[14]=m->es[0][i4];u32 n15=d_step_w(m,15u,sp);F(i5,n15){m->A[15]=m->as[1][i5];m->E[15]=m->es[1][i5];u32 n16=d_step_w(m,16u,sp);F(i6,n16){
m->A[16]=m->as[2][i6];m->E[16]=m->es[2][i6];u32 t1=m->E[13]+d_S1(m->E[16])+d_ch(m->E[16],m->E[15],m->E[14])+D_K39[17];u32 ba=t1+d_S0(m->A[16])+d_maj(m->A[16],m->A[15],m->A[14]),be=m->A[13]+t1;F(i7,n17){
CHG(sp,1ULL);u32 e17=m->e17_l[i7],w17=e17-be,a17=ba+w17;if((d_s1(w17+0xc0000000u)-d_s1(w17))!=(0u-0xffefe800u))continue;if(d_dch(e17,m->dE[17],m->E[16],m->dE[16],m->E[15],m->dE[15])==m->dCh[18]&&
d_dmaj(a17,0u,m->A[16],m->dA[16],m->A[15],m->dA[15])==m->dMaj[18])return 1;}}}}return 0;}static u32 d_hi19(disc_mem_t *m,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,u32 rm,u32 rv,u32 wb,u32 wm,u64 *sp){
u32 e7b=a7-d_S0(a6)-d_maj(a6,a5,a4),c6b=a6-d_S0(a5),s19=d_S1(e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],nhi=0u,sub=0u;do{CHGU(sp,1ULL);u32 w11=wb|sub,e7=cw-w11;if((e7&rm)==rv&&d_f11(w11,D_DELTA16[11])>0){
u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3),h=((e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10])>>11u)&0x7ffffu,k=0u;while(k<nhi&&m->hi_v[k]!=h)k++;if(k==nhi&&nhi<64u){m->hi_v[nhi]=h;m->hi_c[nhi++]=0u;}if(k<nhi)m->hi_c[k]++;}
sub=(sub-wm)&wm;}while(sub);CHGU(sp,16ULL);u32 p=0u;F(i,nhi)if(B(m->hi_v[i],3u)&&m->hi_c[i]==1024u)F(j,nhi)if(m->hi_v[j]==(m->hi_v[i]^8u)&&m->hi_c[j]==1024u){p++;break;}return p;}
int disc_w11_hint_bounded(u32 dw,u32 *bo,u32 *mo,u32 *so,u64 *sp){
for(u32 i=1u;i<(1u<<23);i++){
CHG(sp,1ULL);u32 w0=i*0x9e3779b9u;if(!d_f11(w0,dw))continue;CHG(sp,8ULL);u32 d0=d_s0(w0+dw)-d_s0(w0),dx=(w0+dw)^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=d_s0(dx),sf=0u,fm=0u;F(b,32u)if(B(sx,b)){u32 a=B(d_s0(w0),b)?(d0+(2u<<b)):(d0-(2u<<b));
if(a!=0x2000be60u&&a!=0xe000be60u&&a!=0x2000bde0u&&a!=0xe000bde0u&&a!=0x20013e60u&&a!=0xe0013e60u&&a!=0x20013de0u&&a!=0xe0013de0u)sf|=(1u<<b);}
F(b,32u)if(!B(wf,b)&&!(d_s0(1u<<b)&sf))fm|=(1u<<b);
if(d_pop(fm)>=13u){
u32 sfm=fm,base=w0&~fm,sub=0u,ok=1u;while(d_pop(sfm)>13u)sfm&=(sfm-1u);do{CHG(sp,1ULL);if(!d_f11(base|sub,dw)){ok=0u;break;}sub=(sub-sfm)&sfm;}while(sub);if(ok){*bo=base;*mo=fm;*so=sfm;return 1;}}}return 0;}
int disc_l2_seed_bounded(disc_mem_t *m,u64 *sp){
F(i,19u)m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=m->dCh[i]=m->dMaj[i]=0u;
u32 *t=m->out_tab10;m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=0x40000000u;m->dA[9]=t[0];m->xA[9]=t[6];m->dA[12]=m->xA[12]=t[1];m->dA[18]=0xc0000000u;F(k,4u){m->dA[13u+k]=t[2u+k];m->xA[13u+k]=t[7u+k];}
m->dE[15]=0xf0000000u;m->xE[15]=0x10000000u;m->dE[16]=m->xE[16]=0x100u;F(k,5u){m->dE[9u+k]=t[11u+k];m->xE[9u+k]=t[17u+k];}m->dE[17]=t[16];m->xE[17]=t[22];m->dS0[8]=m->dA[9]-m->dE[9];m->dS0[9]=t[23];F(k,5u){m->dS0[12u+k]=t[24u+k];m->dS1[9u+k]=t[29u+k];}
m->dS1[8]=m->dE[9]-D_DELTA16[9];m->dS1[15]=d_sm(d_S1(0x10000000u),(t[35]>>4u)&7u);m->dS1[16]=d_sm(d_S1(0x100u),t[35]&7u);m->dS1[17]=t[34];for(u32 r=9u;r<19u;r++){
u32 dWr=(r<16u)?D_DELTA16[r]:((r==16u)?0xf7801000u:((r==17u)?0xc0000000u:0u)),dT1=m->dE[r]-m->dA[r-4u];m->dMaj[r]=m->dA[r]-dT1-m->dS0[r-1u];if(r>=11u)m->dCh[r]=dT1-m->dE[r-4u]-m->dS1[r-1u]-dWr;}F(idx,3u){
if(!d_rref(m,m->dA[14u+idx],m->xA[14u+idx],0,m->dS0[14u+idx],m->a_pm[idx],m->a_pr[idx],m->a_ph[idx],sp))return 0;
if(!d_rref(m,m->dE[14u+idx],m->xE[14u+idx],1,m->dS1[14u+idx],m->e_pm[idx],m->e_pr[idx],m->e_ph[idx],sp))return 0;}
if(!d_rref(m,m->dE[8],m->xE[8],1,m->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp))return 0;
u32 n17=d_enum(m,m->dE[17],m->xE[17],1,m->dS1[17],m->e17_l,256u,sp),ne10=d_enum(m,m->dE[10],m->xE[10],1,m->dS1[10],m->e10_l,16u,sp);
u32 ne9=d_enum(m,m->dE[9],m->xE[9],1,m->dS1[9],m->e9_l,256u,sp),ne13=d_enum(m,m->dE[13],m->xE[13],1,m->dS1[13],m->e13_l,16u,sp);u32 na13=d_enum(m,m->dA[13],m->xA[13],0,m->dS0[13],m->a13_l,64u,sp),na9=d_enum(m,m->dA[9],m->xA[9],0,m->dS0[9],m->a9_l,8192u,sp);
if(!n17||!ne10||!ne9||!ne13||!na13||!na9)return 0;
F(i,ne9)for(u32 j=i+1u;j<ne9;j++){CHG(sp,1ULL);if(d_pop(m->e9_l[j]&0xfffff800u)>d_pop(m->e9_l[i]&0xfffff800u)){u32 z=m->e9_l[i];m->e9_l[i]=m->e9_l[j];m->e9_l[j]=z;}}
u32 pm12[32],b12=0u,v12[20];u8 pr12[32],ph12[32];if(!d_rref(m,m->dA[12],m->xA[12],0,m->dS0[12],pm12,pr12,ph12,sp))return 0;u32 nf12=d_basis(pm12,pr12,ph12,&b12,v12,sp),na12=(nf12<=20u)?(1u<<nf12):0u;F(i9,ne9){
u32 e9=m->e9_l[i9],rm=t[17],wsub=m->out_w11_mask&~(rm&~0x20u)&~0x800u&~((~e9)&0x1f000000u);if(d_pop(wsub)<13u)wsub=m->out_w11_sub;while(d_pop(wsub)>13u)wsub&=(wsub-1u);u32 cm=m->out_w11_mask&~wsub;F(i10,ne10){
u32 e10=m->e10_l[i10],ne11=d_ch_x(m,m->dE[11],m->xE[11],m->dS1[11],e10,m->dE[10],e9,m->dE[9],m->dCh[12],m->e11_l,64u,sp);F(i11,ne11){
u32 e11=m->e11_l[i11],ne12=d_ch_x(m,m->dE[12],m->xE[12],m->dS1[12],e11,m->dE[11],e10,m->dE[10],m->dCh[13],m->e12_l,64u,sp);F(i12,ne12){u32 e12=m->e12_l[i12];F(i13,ne13){
CHG(sp,1ULL);u32 e13=m->e13_l[i13];if(d_dch(e13,m->dE[13],e12,m->dE[12],e11,m->dE[11])!=m->dCh[14])continue;F(ia3,na13){u32 a13=m->a13_l[ia3],a13p=a13+m->dA[13],a12=b12;F(ia2,na12){if(ia2)a12^=v12[d_ctz(ia2)];
CHG(sp,1ULL);if(!d_chk(a12,m->dA[12],m->xA[12],m->dS0[12],0))continue;u8 r14=1u;for(u32 b=0u;b<32u&&r14;b++){u8 nr=0u;u32 b3=B(a13,b),b3p=B(a13p,b),b2=B(a12,b),b2p=b2^B(m->xA[12],b),d14=B(m->dMaj[14],b);
F(br,2u)if(B(r14,br))F(b1,2u){int df=(int)((b3p&b2p)^(b3p&b1)^(b2p&b1))-(int)((b3&b2)^(b3&b1)^(b2&b1))-(int)br;if((u32)(df&1)==d14)nr|=(u8)(1u<<(df<0));}
r14=nr;}if(!r14)continue;u32 s0_12=d_S0(a12);F(ia9,na9){u32 a9=m->a9_l[ia9],a10=0u,a11=0u;a1011_cur_t ca;ca.st=0;while(d_next_a1011(m,a13,a12,a9,a13-s0_12-e13+a9,&ca,&a10,&a11,sp)){
u32 a8=d_pa(e12,a12,a11,a10,a9);if(!d_chk(a8,m->dA[8],m->xA[8],m->dS0[8],0)||d_dmaj(a10,0u,a9,m->dA[9],a8,m->dA[8])!=m->dMaj[11])continue;
u32 a7=d_pa(e11,a11,a10,a9,a8);if(d_dmaj(a9,m->dA[9],a8,m->dA[8],a7,0u)!=m->dMaj[10])continue;u32 a6=d_pa(e10,a10,a9,a8,a7);if(B(a7^a6,30u))continue;
m->A[8]=a8;m->A[9]=a9;m->A[10]=a10;m->A[11]=a11;m->A[12]=a12;m->A[13]=a13;m->E[9]=e9;m->E[10]=e10;m->E[11]=e11;m->E[12]=e12;m->E[13]=e13;if(!d_s14_17(m,n17,sp))continue;
chz_cur_t cz;cz.st=0;u32 e8=0u;while(d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],e10,m->dE[10],e9,m->dE[9],m->dCh[11],&cz,&e8,sp)){
u32 rv=d_derive_r2(t,e8,e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],wb=m->out_w11_base|((cw-rv)&cm);if(((cw-wb)&rm)!=rv)continue;u32 a5=d_pa(e9,a9,a8,a7,a6),a4=d_pa(e8,a8,a7,a6,a5);if(d_hi19(m,a4,a5,a6,a7,e8,e9,e10,e11,rm,rv,wb,wsub,sp)>0u){
m->out_l2[0]=e8;m->out_l2[1]=e9;m->out_l2[2]=e10&~0x00010004u;m->out_l2[3]=e11&~0x10002014u;
m->out_l2[4]=e12&~0x00000005u;m->out_l2[5]=e13&~0x00000400u;m->out_l2[6]=a10&~0x00008008u;m->out_l2[7]=a11&~0x00002004u;m->out_w11_base=wb;m->out_w11_sub=wsub;F(q,24u){
u32 wl=(2u*q<36u)?t[2u*q]:((2u*q<44u)?m->out_l2[2u*q-36u]:0u);u32 wh=(2u*q+1u<36u)?t[2u*q+1u]:((2u*q+1u<44u)?m->out_l2[2u*q+1u-36u]:0u);m->out_adv[q>>2u][q&3u]=(u64)wl|((u64)wh<<32u);}return 1;}}}}}}}}}}}return 0;}
static int d_tab10_leaf(disc_mem_t *m,u32 d14,u32 x14,u32 s14,u32 d15,u32 x15,u32 s15,u32 d16,u32 x16,u32 s16,u32 dT17,u32 dE13,u32 xE13,u32 ds13,u32 sm15,u32 sm16,u64 *sp){
u32 dm16=d16-(0x100u-m->dA[12])-s15,dm15=d15-0xf0000000u-s14,dm13=0u;mdiff_cur_t cm13={{0},{0},0u,0};while(d_next_md(m->xA[12],&cm13,&dm13,sp)){
u32 dA13=(dE13-m->dA[9])+m->dS0[12]+dm13,xA13=0u,ds0_13=0u;wsig_cur_t wa13;wa13.ec.st=0;wa13.hx=0;while(d_next_wsig(m,dA13,11u,0,&wa13,&xA13,&ds0_13,sp)){
if(!d_can_s(dm16,x15|x14|xA13,sp)||!d_can_s(dm15,x14|xA13|m->xA[12],sp)||!d_can_s(d14-ds0_13,xA13|m->xA[12],sp))continue;
u32 dE17=dT17+dA13,xE17=0u,ds17=0u;wsig_cur_t we17;we17.ec.st=0;we17.hx=0;while(d_next_wsig(m,dE17,8u,1,&we17,&xE17,&ds17,sp)){if(!d_can_s((0u-d14)-ds17,xE17|0x10000100u,sp))continue;for(u32 ft=1u;ft<=256u;ft++){
CHG(sp,1ULL);u32 w9=ft*0x9e3779b9u,df9=d_s0(w9+D_DELTA16[9])-d_s0(w9);if(df9&0xffffu)continue;u32 *o=m->out_tab10;o[0]=m->dA[9];o[1]=m->dA[12];o[2]=dA13;o[3]=d14;o[4]=d15;o[5]=d16;o[6]=m->xA[9];o[7]=xA13;o[8]=x14;o[9]=x15;o[10]=x16;
o[11]=m->dE[9];o[12]=m->dE[10];o[13]=m->dE[11];o[14]=m->dE[12];o[15]=dE13;o[16]=dE17;o[17]=m->xE[9];o[18]=m->xE[10];o[19]=m->xE[11];o[20]=m->xE[12];o[21]=xE13;o[22]=xE17;
o[23]=m->dS0[9];o[24]=m->dS0[12];o[25]=ds0_13;o[26]=s14;o[27]=s15;o[28]=s16;o[29]=m->dS1[9];o[30]=m->dS1[10];o[31]=m->dS1[11];o[32]=m->dS1[12];o[33]=ds13;o[34]=ds17;o[35]=(df9&0xffff0000u)|(sm15<<4u)|sm16;if(disc_l2_seed_bounded(m,sp))return 1;}}}}return 0;}
int disc_tab10_tail_bounded(disc_mem_t *m,u64 *sp){
F(sm15,8u){
u32 ds1_15=d_sm(d_S1(0x10000000u),sm15);F(sm16,8u){u32 ds1_16=d_sm(d_S1(0x100u),sm16);F(i0,32u)for(u32 i1=i0;i1<32u;i1++)for(u32 i2=i1;i2<32u;i2++){u32 x16=(1u<<i0)|(1u<<i1)|(1u<<i2),k16=d_pop(x16);F(s16,1u<<k16){
CHG(sp,1ULL);u32 d16=d_sm(x16,s16),si16=0u,ds0_16=0u;while(d_next_sig(m,d16,x16,0,&si16,&ds0_16,sp)){F(b0,32u)for(u32 b1=b0;b1<32u;b1++)for(u32 b2=b1;b2<32u;b2++)for(u32 b3=b2;b3<32u;b3++)for(u32 b4=b3;b4<32u;b4++){
u32 x15=(1u<<b0)|(1u<<b1)|(1u<<b2)|(1u<<b3)|(1u<<b4),k15=d_pop(x15);F(s15,1u<<k15){CHG(sp,1ULL);u32 d15=d_sm(x15,s15),si15=0u,ds0_15=0u;while(d_next_sig(m,d15,x15,0,&si15,&ds0_15,sp)){
mdiff_cur_t cm18={{0},{0},0u,0};u32 dm18=0u;while(d_next_md(x16|x15,&cm18,&dm18,sp)){u32 d14=dm18-0xc0000000u,x14=0u,ds0_14=0u;wsig_cur_t wa14;wa14.ec.st=0;wa14.hx=0;while(d_next_wsig(m,d14,3u,0,&wa14,&x14,&ds0_14,sp)){
mdiff_cur_t cm17={{0},{0},0u,0};u32 dm17=0u;while(d_next_md(x16|x15|x14,&cm17,&dm17,sp)){u32 dT17=0u-(ds0_16+dm17),dc17=0u;mdiff_cur_t cc17={{0},{0},0u,0};while(d_next_md(0x10000100u,&cc17,&dc17,sp)){
u32 dE13=dT17-ds1_16-dc17-0xc0000000u,xE13=0u,ds13=0u;u32 dc16=(0x100u-m->dA[12])-m->dE[12]-ds1_15-0xf7801000u,dc15=0xf0000000u-m->dE[11];wsig_cur_t we13;we13.ec.st=0;we13.hx=0;while(d_next_wsig(m,dE13,13u,1,&we13,&xE13,&ds13,sp)){
if(!d_can_s(dc16,0x10000000u|xE13,sp)||!d_can_s(dc15,xE13|m->xE[12],sp))continue;
if(d_tab10_leaf(m,d14,x14,ds0_14,d15,x15,ds0_15,d16,x16,ds0_16,dT17,dE13,xE13,ds13,sm15,sm16,sp))return 1;}}}}}}}}}}}}}
return 0;}
static inline lf_t lf_z(u8 c){lf_t r;F(i,LF_W){r.w[i]=0ULL;}r.c=c&1u;return r;}static inline lf_t lf_v(u32 v){lf_t r=lf_z(0u);r.w[v>>6u]|=(1ULL<<(v&63u));return r;}static inline lf_t lf_x(lf_t a,lf_t b){F(i,LF_W){a.w[i]^=b.w[i];}a.c^=b.c;return a;}
static inline lf_t lf_fl(lf_t a){a.c^=1u;return a;}static inline int lf_iz(const lf_t *a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;}
static inline int lf_cmp(const lf_t *a,const lf_t *b){F(i,LF_W){if(a->w[i]!=b->w[i])return (a->w[i]<b->w[i])?-1:1;}return 0;}static inline void lf_cp(lf_t *d,const lf_t *a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}
static int sym_cp(sym_t *d,const sym_t *a,u64 *sp){CHG(sp,32ULL);d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;F(i,32u){d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);}F(i,30u){lf_cp(&d->bv[i],&a->bv[i]);}F(i,12u){lf_cp(&d->ck[i],&a->ck[i]);}return 1;}
static lf_t s15_and(s15_t *s,lf_t a,lf_t b,u64 *sp){if(!d_chg(sp,1ULL)){return lf_z(0u);}if(lf_iz(&a)){return a.c?b:lf_z(0u);}if(lf_iz(&b)){return b.c?a:lf_z(0u);}int c=lf_cmp(&a,&b);if(c==0){return (a.c==b.c)?a:lf_z(0u);}if(c>0){lf_t t=a;a=b;b=t;}
F(i,s->na){if(!d_chg(sp,1ULL)){return lf_z(0u);}if(s->aa[i].c==a.c&&s->ab[i].c==b.c&&lf_cmp(&s->aa[i],&a)==0&&lf_cmp(&s->ab[i],&b)==0)return lf_v(s->bv+i);}
if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],&a);lf_cp(&s->ab[id],&b);return lf_v(s->bv+id);}return lf_z(0u);}
static inline lf_t s15_or(s15_t *s,lf_t a,lf_t b,u64 *sp){return lf_fl(s15_and(s,lf_fl(a),lf_fl(b),sp));}static lf_t s15_maj(s15_t *s,lf_t u,lf_t c,lf_t y,u64 *sp){
if(lf_iz(&u)){return u.c?s15_or(s,c,y,sp):s15_and(s,c,y,sp);}if(lf_iz(&c)){return c.c?s15_or(s,u,y,sp):s15_and(s,u,y,sp);}
if(lf_iz(&y)){return y.c?s15_or(s,u,c,sp):s15_and(s,u,c,sp);}if(s->mm==0u){return lf_x(y,s15_and(s,lf_x(y,u),lf_x(y,c),sp));}
return (s->mm==1u)?lf_x(u,s15_and(s,lf_x(u,y),lf_x(u,c),sp)):lf_x(c,s15_and(s,lf_x(c,y),lf_x(c,u),sp));}static int sym_add(sym_t *st,u32 m,lf_t r,int ec,u64 *sp){
CHG(sp,1ULL);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}}if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u){lf_cp(&st->ck[st->nc++],&r);}return 0;}
static int sym_ev(const sym_t *st,u32 m,lf_t *o,u64 *sp){CHG(sp,1ULL);lf_t r=lf_z(0u);while(m){CHG(sp,1ULL);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else return 0;}lf_cp(o,&r);return 1;}static int sym_prop(s15_t *s,sym_t *st,u64 *sp){
const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);int ch=1;for(u32 it=0u;it<96u&&ch;it++){ch=0;for(u32 b=5u;b<=29u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){continue;}
if(!B(st->bu,b)){st->bu|=(1u<<b);if(sym_add(st,s->brow[b]^(1u<<b),lf_x(lf_v(b-5u),st->bv[b]),1,sp))ch=1;}
if(b<29u&&!B(st->bk,b+1u)){lf_t y=lf_v(b-5u),uv;if(B(FZ,b)){st->bv[b+1u]=s15_or(s,y,st->bv[b],sp);st->bk|=(1u<<(b+1u));ch=1;}
else if(sym_ev(st,1u<<b,&uv,sp)){st->bv[b+1u]=s15_maj(s,uv,st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}
else if(sym_ev(st,s->brow[b],&uv,sp)){st->bv[b+1u]=s15_maj(s,lf_x(lf_x(uv,y),st->bv[b]),st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}}}
for(u32 b=6u;b<=29u;b++){CHG(sp,1ULL);if(!B(st->bk,b)){lf_t l;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){st->bv[b]=lf_x(l,lf_v(b-5u));st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}}}
CK(sp);}return 1;}static int add_row(s15_t *s,u32 *nr,const lf_t *f,u64 *sp){CHG(sp,1ULL);u16 tmp[32];u32 k=0u;FE(*f,id)if(k<32u){tmp[k++]=(u16)id;}}if(k<2u){return 1;}
F(i,*nr){if((i&15u)==0u){CHG(sp,1ULL);}if(s->rlen[i]==k){CHG(sp,1ULL);int eq=1;F(j,k){if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq)return 1;}}
if(*nr<S15_MAXR){CHG(sp,1ULL);F(j,k){s->rdat[*nr][j]=tmp[j];}s->rlen[*nr]=(u8)k;(*nr)++;}return 1;}
static inline u32 pkey(u16 a,u16 b){return (a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b);}static int ht_adj(s15_t *s,u32 k,int dv,u32 *no,u64 *sp){
u32 h=(k*2654435761u)&S15_HM;F(p,S15_HT){CHG(sp,1ULL);if(s->hk[h]==0u||s->hk[h]==k){break;}h=(h+1u)&S15_HM;}if(s->hk[h]==0u){if(dv<=0){return 1;}s->hk[h]=k;s->hc[h]=(u16)dv;if(*no<16384u)s->ho[(*no)++]=(u16)h;}
else if(s->hk[h]==k){u16 pv=s->hc[h];int nv=(int)pv+dv;s->hc[h]=(nv>0)?(u16)nv:0u;if(pv==0u&&nv>0&&*no<16384u)s->ho[(*no)++]=(u16)h;}
return 1;}static u32 s15_paar(s15_t *s,u32 nr,u64 sd,u64 *sp){F(i,S15_HT){if((i&31u)==0u){CHGU(sp,1ULL);}s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,xors=0u;u16 nc=1024u;u64 rng=sd+1ULL;
F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];F(i,rl){for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp))return 0u;}}}
for(u32 it=0u;it<24576u&&nc<32768u;it++){u16 bc=1u;u32 nt=0u,sc=0u;
for(u32 i=0u;i<no;){if((sc++&15u)==0u){CHGU(sp,1ULL);}u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}
if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=sl;}i++;}
if(bc<2u){break;}u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;xors++;
F(r,nr){CHGU(sp,1ULL);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb){continue;}
F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){return 0u;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp))return 0u;}
u32 nl=0u;F(j,rl){u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}F(j,nl){if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
F(r,nr){if((r&31u)==0u){CHGU(sp,1ULL);}if(s->rlen[r]>1u)xors+=(u32)(s->rlen[r]-1u);}return xors;}
static int s15_chk(s15_t *s,u32 sl,u64 *sp){const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);u32 nc=0u;F(i,s->st.nc){if(nc<11u)lf_cp(&s->bc[sl][nc++],&s->st.ck[i]);}
for(u32 b=5u;b<=28u;b++){CHG(sp,1ULL);lf_t y=lf_v(b-5u),pr,uv;if(B(FZ,b)){pr=s15_or(s,y,s->st.bv[b],sp);}
else{sym_ev(&s->st,1u<<b,&uv,sp);pr=s15_maj(s,uv,s->st.bv[b],y,sp);}
lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u){lf_cp(&s->bc[sl][nc++],&df);}CK(sp);}return 1;}static int s15_init_sb(s15_t *s,u32 bv,u32 mm,u32 bk,u64 *sp){
s->bv=bv;s->mm=mm;s->na=0u;F(i,32u){s->sb.bm[i]=0u;}s->sb.bk=bk;s->sb.bu=0u;s->sb.nc=0u;s->sb.bv[5]=lf_z(0u);F(i,13u){sym_add(&s->sb,s->eqm[i],lf_z(s->eqc[i]),0,sp);CK(sp);}return 1;}static int s15_build(s15_t *s,u32 mm,u64 *sp){
const u8 gsw[5]={2u,0u,0u,0u,0u},gsb[5]={26u,26u,28u,5u,24u};if(!s15_init_sb(s,25u,mm,1u<<5,sp)||!sym_prop(s,&s->sb,sp)){return 0;}F(bm,32u){if(!sym_cp(&s->st,&s->sb,sp)){return 0;}F(d,5u){u8 v=(u8)B(bm,d);
if(gsw[d]==2u){s->st.bk|=(1u<<gsb[d]);s->st.bv[gsb[d]]=lf_z(v);}else{sym_add(&s->st,1u<<gsb[d],lf_z(v),1,sp);}if(!sym_prop(s,&s->st,sp))return 0;}
if(!s15_chk(s,bm,sp))return 0;}return 1;}
static int s15_rows(s15_t *s,u32 msk,u32 *na_o,u32 *nr_o,u64 *sp){F(i,s->na){if((i&31u)==0u){CHG(sp,1ULL);}s->act[i]=0u;}F(ci,11u){if(B(msk,ci))F(bm,32u){CHG(sp,1ULL);FE(s->bc[bm][ci],idx)if(idx>=25u)s->act[idx-25u]=1u;}}}
u32 na=0u;for(int i=(int)s->na-1;i>=0;i--){if((i&31)==0){CHG(sp,1ULL);}if(s->act[i]){na++;CHG(sp,1ULL);FE(s->aa[i],idx)if(idx>=25u)s->act[idx-25u]=1u;}FE(s->ab[i],idx)if(idx>=25u)s->act[idx-25u]=1u;}}}
u32 nr=0u;F(i,s->na){if(s->act[i]){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}}F(ci,11u){if(B(msk,ci))F(bm,32u){if(!add_row(s,&nr,&s->bc[bm][ci],sp))return 0;}}*na_o=na;*nr_o=nr;return 1;}
int disc_s15_filter_bounded(s15_t *s,u64 *sp){
const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);CHG(sp,8ULL);F(b,32u){s->brow[b]=0u;}F(j,32u){u32 v=d_s0(1u<<j);F(b,32u){if(B(v,b))s->brow[b]|=(1u<<j);}}
u32 ei=0u;F(b,5u){s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}F(b,32u){if(B(FZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
s->eqm[ei]=s->brow[1]^s->brow[29];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[2]^s->brow[19];s->eqc[ei++]=1u;F(b30,2u){s->eqm[12]=b30?(s->brow[10]^s->brow[31]):(s->brow[10]^s->brow[31]^s->brow[30]);s->eqc[12]=1u;u64 bc=~0ULL;u32 bp=0u,bm=0u,ba=0u,bo=0u,bx=0u;F(mm,3u){
if(!s15_build(s,mm,sp)){return 0;}if(mm==0u){u64 rng=42ULL;F(blk,S15_NB){CHG(sp,1ULL);F(b,25u){s->evw[b]=d_sm64(&rng);}
F(i,s->na){CHG(sp,2ULL);u64 va=s->aa[i].c?~0ULL:0ULL,vb=s->ab[i].c?~0ULL:0ULL;FE(s->aa[i],id)va^=s->evw[id];}FE(s->ab[i],id)vb^=s->evw[id];}s->evw[25u+i]=va&vb;}
F(b2,32u){F(ci,11u){CHG(sp,1ULL);u64 v=s->bc[b2][ci].c?~0ULL:0ULL;FE(s->bc[b2][ci],id)v^=s->evw[id];}s->cv[b2*11u+ci][blk]=v;}}}}
for(u32 msk=1u;msk<2048u;msk++){u32 k=d_pop(msk);if(k<4u){continue;}u32 na=0u,nr=0u;if(!s15_rows(s,msk,&na,&nr,sp)){return 0;}
u32 nx=s15_paar(s,nr,0ULL,sp),no_=32u*(k-1u)+31u,tot=nx+na+no_;CK(sp);u64 lnc=0ULL,u4c=0ULL;F(blk,S15_NB){u64 any=0ULL;F(u4,16u){if((u4&3u)==0u){CHG(sp,1ULL);}u64 b0=0ULL,b1=0ULL;
F(ci,11u){if(B(msk,ci)){b0|=s->cv[u4*11u+ci][blk];b1|=s->cv[(u4|16u)*11u+ci][blk];}}u64 mu4=(~b0)|(~b1);u4c+=d_pop64(mu4);any|=mu4;}lnc+=d_pop64(any);}
u64 cost=(u64)tot*(u64)(S15_NB*64u)+lnc*480ULL+u4c*1550ULL;if(cost<bc){bc=cost;bp=mm;bm=msk;ba=na;bo=no_;bx=nx;}}}if(!s15_build(s,bp,sp)){return 0;}for(u64 sd=1ULL;sd<=1200ULL;sd++){u32 na=0u,nr=0u;if(!s15_rows(s,bm,&na,&nr,sp)){return 0;}
u32 nx=s15_paar(s,nr,sd,sp);CK(sp);if(nx<bx)bx=nx;}s->out_s15_piv[b30]=bp;s->out_s15_msk[b30]=bm;s->out_s15_xor[b30]=bx;s->out_s15_and[b30]=ba;s->out_s15_or[b30]=bo;if(!s15_init_sb(s,29u,bp,(1u<<5)|(1u<<26),sp)){return 0;}s->sb.bv[26]=lf_v(25u);
sym_add(&s->sb,1u<<26,lf_v(26u),1,sp);sym_add(&s->sb,1u<<28,lf_v(27u),1,sp);sym_add(&s->sb,1u<<5,lf_v(28u),1,sp);if(!sym_prop(s,&s->sb,sp)){return 0;}F(u24,2u){if(!sym_cp(&s->st,&s->sb,sp)){return 0;}sym_add(&s->st,1u<<24,lf_z((u8)u24),1,sp);
if(!sym_prop(s,&s->st,sp)){return 0;}F(b,32u){sym_ev(&s->st,1u<<b,&s->ru_u[u24][b],sp);}if(!s15_chk(s,u24,sp))return 0;}
u32 bp1=~0u,btot=~0u;for(u64 sd=0ULL;sd<64ULL;sd++){u32 nr=0u;F(i,s->na){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}
F(u24,2u){F(ci,11u){if(!add_row(s,&nr,&s->bc[u24][ci],sp))return 0;}}u32 xp1=s15_paar(s,nr,sd,sp);CK(sp);if(xp1+s->na+20u<bp1){bp1=xp1+s->na+20u;}
u32 nr2=0u;F(i,s->na){if(!add_row(s,&nr2,&s->aa[i],sp)||!add_row(s,&nr2,&s->ab[i],sp))return 0;}F(u24,2u){F(ci,11u){if(!add_row(s,&nr2,&s->bc[u24][ci],sp))return 0;}F(b,32u){if(!add_row(s,&nr2,&s->ru_u[u24][b],sp))return 0;}}
u32 xt=s15_paar(s,nr2,sd,sp);CK(sp);if(xt+s->na+20u<btot)btot=xt+s->na+20u;}s->out_ru4_p1[b30]=bp1;s->out_ru4_tot[b30]=btot;}return 1;}
int p0_discover_advice_bounded(void){
disc_mem_t *m=&DISC_MEM;u64 sp=1ULL; if(!disc_s15_filter_bounded(&m->s15,&sp))return 0; if(!disc_w11_hint_bounded(D_DELTA16[11],&m->out_w11_base,&m->out_w11_mask,&m->out_w11_sub,&sp))return 0; F(i,19u)m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=0u;
m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=0x40000000u;F(s1_8,8u){m->dE[9]=D_DELTA16[9]+d_sm(d_S1(0x40000000u),s1_8);F(s0_8,8u){
m->dA[9]=m->dE[9]+d_sm(d_S0(0x40000000u),s0_8);
wsig_cur_t we9;we9.ec.st=0;we9.hx=0;while(d_next_wsig(m,m->dE[9],8u,1,&we9,&m->xE[9],&m->dS1[9],&sp)){wsig_cur_t wa9;wa9.ec.st=0;wa9.hx=0;while(d_next_wsig(m,m->dA[9],7u,0,&wa9,&m->xA[9],&m->dS0[9],&sp)){
mdiff_cur_t cm10={{0},{0},0u,0};u32 dm10=0u;while(d_next_md(m->xA[9]|m->xA[8],&cm10,&dm10,&sp)){m->dE[10]=0u-(m->dS0[9]+dm10);if(!d_can_s(m->dE[10]-m->dS1[9]-D_DELTA16[10],m->xE[9]|m->xE[8],&sp))continue;wsig_cur_t we10;we10.ec.st=0;we10.hx=0;
while(d_next_wsig(m,m->dE[10],17u,1,&we10,&m->xE[10],&m->dS1[10],&sp)){
mdiff_cur_t cm11={{0},{0},0u,0};u32 dm11=0u;while(d_next_md(m->xA[9]|m->xA[8],&cm11,&dm11,&sp)){m->dE[11]=0u-dm11;if(!d_can_s(m->dE[11]-m->dS1[10]-D_DELTA16[11],m->xE[10]|m->xE[9]|m->xE[8],&sp))continue;wsig_cur_t we11;we11.ec.st=0;we11.hx=0;
while(d_next_wsig(m,m->dE[11],4u,1,&we11,&m->xE[11],&m->dS1[11],&sp)){
F(a0,32u)for(u32 a1=a0;a1<32u;a1++)for(u32 a2=a1;a2<32u;a2++){
CHG(&sp,1ULL);m->dA[12]=m->xA[12]=(1u<<a0)|(1u<<a1)|(1u<<a2);u32 si12=0u;while(d_next_sig(m,m->dA[12],m->xA[12],0,&si12,&m->dS0[12],&sp)){mdiff_cur_t cm12={{0},{0},0u,0};u32 dm12=0u;while(d_next_md(m->xA[9],&cm12,&dm12,&sp)){
m->dE[12]=m->dA[8]+m->dA[12]-dm12;if(!d_can_s((m->dA[12]-dm12)-m->dE[8]-m->dS1[11]-D_DELTA16[12],m->xE[11]|m->xE[10]|m->xE[9],&sp))continue;
wsig_cur_t we12;we12.ec.st=0;we12.hx=0;while(d_next_wsig(m,m->dE[12],5u,1,&we12,&m->xE[12],&m->dS1[12],&sp))if(disc_tab10_tail_bounded(m,&sp))return 1;}}}}}}}}}}}return 0;}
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
|Online Narrow Branches, Joins & Calls|wasm_branch_if, wasm_branch_join_ret, wasm_call_overhead (integer_caps_by_width.select[64] = operation_gate_caps_v7.control, 192g)|31,991,729 br_if, 12,770,075 br/ret, 3,111,585 call / win|(47,873,389) * 192|Exact (G.BR + objdump)|
|Online Target Compressions H_win|target_compressions (N = 67,133)|12,288 + 2*(3+1) = 12,296|12,296 / win|>= +2 over exact|

### G.BR Published operation_gate_caps_v7.control Billing (branch_if, branch/return, call_overhead = 192g) & Zero-Addressed-Memory Proof

**Structured Non-Recursive Control Accounting (P4, Zero Direct Components, Zero Runtime Instruction-ROM Fetch):** Under collision-gates-v3, accounting_policy.cap_tables.operation_gate_caps_v7.control publishes exact per-transfer gate caps for structured Wasm/C control flow (control.branch_if = 192, control.branch = 192, control.return = 192, control.call_overhead = 192, each identically defined as integer_caps_by_width["64"]["select"] = 192, with control.callee_bodies = "charged separately" and nop/block/loop/end/drop = 0). Online P4 (L939..L2421) uses strictly structured non-recursive control (26 static non-recursive NOINLINE callees, max static call depth = 11, zero recursion, zero call_indirect, zero function pointers, zero computed jumps, zero arrays/pointers, zero dynamic call-stack memory access). Every call target and branch target is compile-time fixed: there is **no mutable runtime PC / data-dependent instruction-ROM fetch** (the static .text footprint 575,937 B in Section 4.1 is reported solely to certify total memory 835,771 B <= 1 MiB under memory_log2_bytes = 20, not as a runtime addressed ROM). Because all three control classes share the exact published cap 192 = integer_caps_by_width["64"]["select"], gate-ledger.json records them directly as standard categories under integer_caps_by_width.select[64] (direct_gate_components = [], zero uncertified direct components):
1. **Published Control Cap wasm_branch_if (192g):** All narrow 1-bit conditional branches (br_if) across S0a..S11c (31,991,729/window including CAP+1 rejecting attempts and 11-frame unwind), priced at operation_gate_caps_v7.control.branch_if = integer_caps_by_width["64"]["select"] = 192 gates.
2. **Published Control Cap wasm_branch_join_ret (192g):** All structured if/else joins, loop backedges, continue/break exits (br), and all 3,111,585 non-inlined function returns (return) across S0a..S11c (12,770,075/window), priced at operation_gate_caps_v7.control.branch = control.return = integer_caps_by_width["64"]["select"] = 192 gates.
3. **Published Control Cap wasm_call_overhead (192g):** Every non-inlined static direct function call (call, zero call_indirect) verified in freestanding objdump -d across S0a..S11c (3,111,585/window), priced at operation_gate_caps_v7.control.call_overhead = integer_caps_by_width["64"]["select"] = 192 gates, with 100% of every callee body charged separately across S0a..S11c.
4. **Zero 256-Bit Narrow Branches & Zero Online Addressed Memory:** Static audit confirms ZERO [, ], ->, *, and ZERO variable shifts in P0b (L714..L761) and P4 (L939..L2421), with unconditional fixed-destination shift-register writes on CV_SLOT_0..7/CV_B0_0..7 and muxed writes on OUTBUF_0..7.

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
|Primary P1-D8 S_LB & ded|107.93*2^{-74.3550} + 133.75*2^{-75.2920} ; ov = 7.0506e-25 < 2^{-78}|S_LB = 7.359055e-21, ded = 2^{-78}|
|Primary G_WIN|ceil(0.500 / (S_LB - 2^{-78}))|**67,974,069,221,580,472,774**|
|B_total & time_log2|B_preproc + 4,085 + G_WIN * (B_win + 3,827)|5,049,147,199,415,271,467,376,938,162,731 ; **86.143671323883**|
|Fresh-coin Pr_coins[success \| H]|(1 - 1.879e-10) * (1 - exp(-0.500))|**0.393469 > 0.39** (0.392469 > 0.39 w/ eps_prep)|
|Total Peak Memory (<= 1 MiB)|818,011 (all ELF sections) + 17,504 (peak stack + align) + 256 (outputs)|**835,771 B <= 1,048,576 B** (212,805 B margin!)|

### G.DET Complete Loop-by-Loop Static Primitive Extraction for preproc_det_nonmem_ops & preproc_det_mem_ops (DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20})

1. **Dual-Category Strict Dominance (collision-gates-v3):** Every statement across startup_init_advice_and_lanes (L338-L349), phase_P0a_find_core (L531-L713), phase_P1_P2_build_k4 (L808-L937), one-time phase_P0b_certify prologue/epilogue (L714-L728, L757-L761), and terminal FOUND epilogue (store_u32_be/store_u256_be, L3078-L3087) consists exclusively of 8/16/32/64-bit integer/control ops (EVERY non-mem cap <= 23,878 < 50,099 = signed_divide[64], ZERO FP, -fno-builtin) and memory accesses strictly inside [0, 835,771) subset [0, 1,048,576) (ab = 15). Because store[64, ab=15] = 100,821,131 strictly dominates every load/store/read/write at ab = 15, billing the entire DET_COUNT = 23,089,745,231,872 to BOTH preproc_det_nonmem_ops AND preproc_det_mem_ops guarantees >= 3.05x count margin and >= 1.00x gate-cap dominance on every offline op.
2. **Phase P0a (L410-L713, CAP_P0A_OPS = 2^{30}): <= 4.50e12 = 2^{42.03} < 2^{44} (3.91x Margin; live P0A_OPS = 104,339,392).**
3. **Phase P1 (L808-L855): <= 1.44e12 = 2^{40.39} < 2^{42} (3.05x Margin; 2^{24} iters/pass over ~R2_MASK_R, explicit sc[si] < 16u at L851).**
4. **Phase P2 (L856-L937): <= 1.49e11 = 2^{37.12} < 2^{40} (7.38x Margin; compact 4,096-slot hash table pkw_ht + 12-block commit, ZERO Phase P3).**
5. **Startup & Epilogue (L338-L349, L714-L728, L2423-L2432): <= 51,500 << 2^{20} (> 20x Margin).**
6. **Combined Offline Deterministic Cost:** 2,329,091,001,925,563,842,560 gates (0.0033% of B_preproc, 0.00000005% of B_total).
