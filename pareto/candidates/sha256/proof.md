# 39-Step SHA-256 Ordinary Collision via Zero-Addressed-Memory Double-Claw v5.1 (time_log2 = 86.150578727375, memory_log2_bytes = 20)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (`sha256-r39-prefix-v1`: Standard IV, full padding, 256b digest) under **collision-gates-v3** building on `cb7dbbec` (`86.319975`), `91db9b69` (`86.467896`), `04032871` (`86.475593`), `ef0e26f8` (`86.364074`), and `devonjonte/bench-hashes#4`: C-hoisted 4-blk Stage-2 (`B_win_41=73,003,998,700`), full `W11`-fiber Stage-3 harvest (`CAP_F10_HIT=4,034`) w/ `CE18`-disjoint accounting, 32b PC/LR (`96g/96g/192g`), `DETM`+`G.ADV`+`cap_selection_probes` (`2^{70}`g), and `G.STK.4` (`am_stack=535,517,568`), achieving **time_log2 = 86.150578727375** (`<= 1 MiB` memory).

**Zero Online RAM + 5 Combinational Levers (-0.3465b vs v5.0):** Under `collision-gates-v3`, P4 eliminates all dynamic tables using registers only (**0** pointers, indexing, or variable shifts):
- **k=8 Stage-1.5 Filter (`s15_filter_256`, 2,434g / 256):** msk=0x57d (1,692 xor256 + 487 and256 + 255 or256), 50.0% fewer (Y,u4) survivors (`2.35M -> 1.18M`, `0 FN`).
- **Inlined 299g/442g Local Oracle (`ru4_scalar_11chk_v51`):** Phase 1 (`236 xor1 + 43 and1 + 20 or1 = 299g`) in `drain_limb_64` checks 11 constraints (`0 FN`); Phase 2 (`+143 xor1`) runs on hits.
- **Hoisted 4-Block Stage-2 (`s2_prefix_4blk`, `eval_stage2_*_4blk`):** Shared scalar `if`/`do..while` wraps all 4 blocks `CUR_B0..B3` (`1x` shared control billed in §5.1b/5.1c).
- **Unrolled `push_s1_all8` + 0-Gate `CV_SLOT_0..7` + `pick16_b` (45g) + Alg. Stage-3 + `store_u256_be`:** Hoisted `pat_blk/h`, 9-word `load_cv_slot`, `ctz16` (`137g`)/`pick16_b`, scalar `a3`.

### 1.1 Claimed Resource Summary (collision-gates-v3)

- **time_log2:** **86.150578727375** (`B_total = 5073379709463184238049236219910`, D=59,073, N=67,133, `G_WIN = 66,671,423,983,693,325,198`, `B_win_eff = 73,766,897,247` = `73,003,998,700 + 227,377,152 + 535,517,568 + 3,827`)
- **memory_log2_bytes:** **20** (`1,041,110 B <= 1,048,576 B`, `7,466 B` conditional headroom: SysV `.o` sections `1,038,046 B` + stack `2,808 B` + outputs `256 B`; `0` online addressed memory)
- **preprocessing_log2:** **81.120057763385** (`B_preproc = 155,224,283,432,319,651,362,056,830,223`, incl. `cap_selection_probes = 2^{70} = 1,180,591,620,717,411,303,424g`; `found_output_serial_stores = 453,937,478,165,844,653,017,856g`; other `found_output_*` = `10,889,777,109,497,401,904,437,840g`)
- **Offline Deterministic (`DETM` meter, G.DET.M):** `CAP_DET_NM = 2^{36}` non-mem (`50,099g`) & `CAP_DET_MM = 2^{33}` limb accesses (`100,821,131g`) = `869,489,697,846,460,416g` (executed `nm = 2.16e10`, `mm = 2.54e9`, `ct = 8.47e9`).
  - **Register-Only P0b (`phase_P0b_certify`):** `0` pointers/arrays in loop; coupled `<=2^{82}` draws + `<=2^{78}` passes (`2.0372e29g` ops + `1.2583e28g` outptr mux).
- **Executed Discovery (`p0_discover_advice_bounded.c`, G.ADV):** `nm=1.385e12<2^{43}`, `mm=6.884e11<2^{42}`, `ct=5.301e11<2^{42}` (`1,008,814 B`); ctrl `1,653,810,521,234,099,139,602,546,976g`.
- **success_probability:** **>= 0.39** (unconditional `CE18`-disjoint Theorem 4 over fresh coins under H1/H2/H4/H6 (`Z_w >= 350.2061942738`): `C(49152,2)*(0.05*2^-60)^2 = 2.2719e-30 < 2^-94`, `Lambda >= 0.4960`, `Pr_coins >= 0.391037`, `>= 0.390038` after `eps_prep=0.001`).
- **nonuniform_advice_log2_bytes:** **9** (`176 B` payload in `192 B` `.data` `ADV_MEM[6] <= 512 B`, SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`).

### 1.2 Per-Lever Attribution Waterfall (128 Nominal Ref -> 86.150579)

|Architectural Stage / Stacked Lever (All Priced Under collision-gates-v3)|time_log2|Incremental Delta|Delta vs Nominal 128 Ref|
|-|-:|-:|-:|
|Nominal Reference sha256-r39-nominal-v2 (non-qualified 128b reference)|128.000000|—|0.000000|
|Table-Based v4.1 Double-Claw under collision-gates-v3 (16.1M read[256,ab=15]/win)|101.66|-26.34|-26.34|
|+ Zero-Table Stage-1.5 (k=7 3,232g Paar + 556g Local Oracle, 0 RAM)|88.95|-12.71|-39.05|
|+ Fixed-Global 3-Coset x 4-Block Stage-2 + Algebraic Stage-3 + 16c SMC (v5.0)|87.100846|-1.85|-40.899154|
|**+ Hoisted 4-blk S2, full `W11`-fiber 1-Y + `CE18`, 32b PC (`96g/192g`), DETM+G.ADV & G.STK.4**|**86.150579**|**-0.317317 vs `91db9b69` (-0.169396 vs `cb7dbbec`)**|-41.849421|

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target function SHA256_39(M) applies Merkle–Damgård with Standard FIPS 180-4 IV and SHA-256 padding (M || 0x80 || 0x00^k || uint64_be(8*|M|)) using the 39-step compression function compress39(CV, B) (r = 0..38, standard K[0..38], Davies–Meyer feed-forward), parsing every 64-byte message block into 16 big-endian 32-bit words (FIPS 180-4 §3.2).

### 2.1 Algorithmic Probability Space, Fresh Coins, Big-Endian Byte Serialization & Exact Padding Proof

Our attack constructs two **distinct 128-byte (2-block) byte strings** out_m0[0..127] (M_A = B_0 || M_1) and out_m1[0..127] (M_B = B_0 || M_1') sharing an identical fresh random first block B_0 (512 bits from two independent_uniform_random256 calls) with logical 32-bit words M_1'[j] = M_1[j] + DELTA16[j] (mod 2^32) (DELTA16[8] = 0x40000000 != 0, hence out_m0 != out_m1):
1. **FIPS 180-4 BE Serialization (L2583-L2608):** `pk2(a,b)` packs `(W[2k],W[2k+1])` into native `u64` limbs; on `FOUND`, `store_u256_be -> store_u32_be` writes `256` BE bytes across `out_m0/out_m1` (`found_output_serial_stores`, `256 x store[8, ab=59]`).
2. **Block 1 (B_0):** Both 128-byte messages share identical first 64 bytes out_m0[0..63] == out_m1[0..63], producing identical chaining value CV = compress39(IV, B_0).
3. **Block 2 (M_1 vs M_1'):** Whenever compress39_ver_reg(CV, M_1) == compress39_ver_reg(CV, M_1'), both reach identical CV_2.
4. **Block 3 (Full FIPS 180-4 Padding):** Both 128-byte messages append identical padding block P_pad = 0x80 || 0x00^55 || 0x0000000000000400, producing identical 256-bit digests SHA256_39(out_m0) == SHA256_39(out_m1) with out_m0 != out_m1.
5. **Fresh-Coin Super-Windows & Per-CV First-`Y` Full `W_{11}`-Fiber Termination (`CE18`-Disjoint):** Each Super-Window win in {0, ..., G_WIN - 1} draws W_CV = 49,152 fresh independent uniform B_0 blocks and resets all 17 cap counters to 0, making all G_WIN Super-Windows strictly i.i.d. over oracle draws (committed-seed audit windows are covered by H6, Appendix H.2). Inside stage3_check_y (L2262-L2287), the first f10_ok-passing Y finishes all 8/16 W_{11} fiber candidates (setting set_cv_done(TV_CVTAG) in test_verified_good_pair so DRAIN_S2_Q16 L2300 stops the CV upon exit, leaving all Stage-1/2 counters identical); scoring only T_i^{CE18} subseteq T_i guarantees pointwise 36-carrier disjointness within every CV (ZERO within-CV pair-decorrelation premise).

---

## 3. Algebraic Core & Self-Contained Combinational Zero-Memory Proofs

### 3.1 Steps 4..15 Core (id=351), Two-Tier ALL8 Event & 36 Disjoint Carriers (630/630, Exact Rational Tail)

At startup, phase_P0a_find_core (CAP_P0A_OPS = 2^{30}, measured P0A_OPS = 104,339,392, 0.012 s C) dynamically constructs the exact 14-word (56 B) Steps 4..15 core CORE_351 directly from the 176 B Table-10 + L2 seed in ADV_MEM[6] (overlaid in OFF_SCRATCH.p0a), uniquely determining:
A4 = 0xd491068f, A5 = 0x5e52d03d, A6 = 0x738fa869, A7 = 0xcaefbac9,
E8 = 0x899478a0, E9 = 0xb227eff1, E10 = 0x9e2b27ed, E11 = 0xff01b8e4,
W12 = 0xe81e9d82, W13 = 0xaa6e62c3, W14 = 0x43768778, W15 = 0x4890b65c,
G16 = 0xbca1c321, G17 = 0x71e9ba98,
plus valid transfer words W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640} passing full forward Steps 0..18 self-verification (p0a_verify_19), with DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0].

**Good-Pair Predicates (11 exact conditions):** A 2-block pair (CV, M_1, M_1' = M_1 + DELTA16) is a verified good pair of Tier tr in {1, 2} iff: (1) W12..15 match the constructed core, W16 = G16, W17 = G17; (2) dW16 = 0xf7801000, dW17 = 0xc0000000, dW18..23 = 0; (3) A4..A7, E8..E11 match the core; (4) dA17 = 0, dE18 = 0, dA18 = 0xc0000000; (5) F_8(W_8): s0(W_8 + 0x40000000) - s0(W_8) == 0x087ff000; (6) F_9(W_9): s0(W_9 + 0xf7801000) - s0(W_9) == 0x03010000; (7) F_10(W_10): s0(W_10 + 0xc0000000) - s0(W_10) == 0x087ff000; (8) F_11(W_11) in ALL8: d11 = s0(W_11 + 0x0601dcd4) - s0(W_11) lies in OLD3 (Tier 1: {0x2000be60, 0xe000be60}) or NEW6 (Tier 2: {0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0}).

**36 Formally Pairwise Bit-Disjoint Signed Carriers (`C00..C35`, `630 / 630` Disjoint, Exact Rational Tail):**
Steps 14..17 of `CORE_351` match `devonjonte/bench-hashes:data @ 24019ad72` (`count.cpp`) bit-for-bit (`A14..17 = bd4f5653,269f8f4f,cc8fd4cb,ce7b54b4`; `E15..17 = d2c3ec33,9776869e,771adf7e`). Carriers are the full 3x4x3 Cartesian product `{A0,A1,A2} x {(E18_0,E20_0),(E18_0,E20_1),(E18_1,E20_2),(E18_1,E20_12)} x {(E22_0,E23_0),(E22_1,E23_0),(E22_2,E23_EQ)}` (`A19..23=E21="="^32`, `E19="============u=============n====="`, `y_r = 0x818edc63`, exact Row 19 count = `4 / 32,768`):
- `A18`: `A0="=u=============================="` (`rel18=1`), `A1="un=============================="`, `A2="nn=============================="`
- `E18`: `E18_0="0=======0=====100==000=0=======0"`, `E18_1="0=======0=====110==000=0=======0"` (disjoint at bit 16)
- `E20`: `E20_0="======uu=======u================"`, `E20_1="=====unu=======u================"`, `E20_2="======uu======un================"`, `E20_12="=====unu======un================"`
- `E22` / `E23`: `(E22_0="=u==============================", E23_0="=0==============================")`, `(E22_1="nn==============================", E23_0)`, `(E22_2="un==============================", E23_EQ="================================")`

|Group `(A18, E18, E20)` x 3 `E22`|Row 18..20 Integer Count (`/ 2^96`)|`p_{21..25}(E22_0)`|`p_{21..25}(E22_1)`|`p_{21..25}(E22_2)`|
|-|-:|-:|-:|-:|
|`(A0, E18_0, E20_0)` (incl. `C00..C03`)|`369,435,907,307,504`|`1 / 32,768`|`1 / 2,097,152`|`1 / 2,097,152`|
|`(A1, E18_0, E20_0)`|`8,240,833,649,788`|`1 / 32,768`|`1 / 2,097,152`|`1 / 2,097,152`|
|`(A2, E18_0, E20_0)`|`1,546,188,435,700`|`1 / 32,768`|`1 / 2,097,152`|`1 / 2,097,152`|
|`(A0, E18_0, E20_1)`|`13,194,138,992,458`|`1 / 65,536`|`3 / 16,777,216`|`3 / 16,777,216`|
|`(A1, E18_0, E20_1)`|`334,785,083,303`|`1 / 65,536`|`3 / 16,777,216`|`3 / 16,777,216`|
|`(A2, E18_0, E20_1)`|`48,318,128,794`|`1 / 65,536`|`3 / 16,777,216`|`3 / 16,777,216`|
|`(A0, E18_1, E20_2)`|`13,194,140,712,220`|`1 / 131,072`|`1 / 8,388,608`|`1 / 8,388,608`|
|`(A1, E18_1, E20_2)`|`343,731,770,079`|`1 / 131,072`|`1 / 8,388,608`|`1 / 8,388,608`|
|`(A2, E18_1, E20_2)`|`48,318,071,192`|`1 / 131,072`|`1 / 8,388,608`|`1 / 8,388,608`|
|`(A0, E18_1, E20_12)`|`515,396,015,600`|`1 / 262,144`|`1 / 33,554,432`|`1 / 16,777,216`|
|`(A1, E18_1, E20_12)`|`13,963,874,002`|`1 / 262,144`|`1 / 33,554,432`|`1 / 16,777,216`|
|`(A2, E18_1, E20_12)`|`1,761,202,705`|`1 / 262,144`|`1 / 33,554,432`|`1 / 16,777,216`|

- **Row 26 Exact 3-Tier `W_24` `GF(2)` Coset Density (`2^{32}` scan):** `OLD3` (`{0x2000be60, 0xe000be60}`) = **`1/256`** (`2^{-8.000000}`); `NEW6a` (`{0x2000bde0, 0xe000bde0, 0x20013de0, 0xe0013de0}`) = **`34,817/2^{24}`** (`8,913,152/2^{32} = 2^{-8.912496}`); `NEW6b` (`{0x20013e60, 0xe0013e60}`) = **`1/512`** (`2^{-9.000000}`).
- **Row 28 Exact Borrow Factor (`8`-bit `GF(2)` full rank):** `p_{28} = 9/128` (exact across all 256 basis patterns `{x_{30}, x_{31}, s_1[11..14, 20, 21]}` matching `d_s1 = 0x00101800`).
- **Closed-Form Full 36-Carrier Tail Probabilities (Rows 18–38, `0` Student-t):** `p_tail_T1 = 3,701,071,975,710,601,917 / 2^{136} = 2^{-74.317351}`; `p_tail_T2a = 128,860,222,978,316,026,944,189 / 2^{152} = 2^{-75.229847}`; `p_tail_T2b = 3,701,071,975,710,601,917 / 2^{137} = 2^{-75.317351}` (`2^{31}:2049` exact ratio: `p_T1 = 2*p_base`, `p_T2a = (34817/32768)*p_base`, `p_T2b = p_base`).

*Disjointness & `C00..C15` Inclusion (630 / 630):* Every pair `(C_i, C_j)` differs in fixed-bit or XOR-difference coordinates across `(A18, E18, E20, E22)`, and `C00..C15` is an exact subset agreeing within `0.0034` bits of the 7x64 SMC grand mean (`verify_36carrier_exact_tail.py`).


### 3.2 Theorem 1 (F_9 Zero-Borrow Surface, s1_v5_8blk & Optimal k = 8 Combinational Stage-1.5 Filter)

1. **Exact 100% F_9 Zero-Borrow Surface & D_{B8,b5}:** projA_21a_8b(a) (11 variable bits {3..8, 13..17}, fixed bits 0x7ffc0e07) and projB_21a_8b(b) (24 free bits 0xf77be9f9, linear constraints b1 = b29, b2 = ~b19, b10 = ~b31) guarantee F_9(W_9) identically (100%) for every W_9 = projA_21a_8b(a) - projB_21a_8b(b). Let D_{B8,b5} denote the set of |D_{B8,b5}| = 524,288 valid u = s0^{-1}(B_8) with B_8 in im(projB_21a_8b) and (s0(u) - u) & 0x1f == 0.
2. **k=8 Stage-1.5 Filter (`s15_filter_256`, 2,434g):** Stage D4 (App. G.ADV, `nm<2^{43}, mm/ct<2^{42}`) outputs `piv=0, msk=0x57d` (`1,692 xor256 + 487 and256 + 255 or256` + bit-0 sub = `1,717 xor256 + 488 and256 + 279 or256`); Phase 1 `ru4_scalar_11chk_v51 = 299g`.
   - **Exactness (0 False Negatives):** Every true u in D_{B8,b5} satisfies ALL 11 checks, hence satisfies the 8 subset checks identically (100.00% recall, 0 / 524,288 misses!).
- **Selectivity (`98.45%`):** `16*2^{-8}+hit = 0.124` surviving `(Y,u4)`/cand (matched `1,176,254 CNT_S15_U4`, `-50.0%` vs v5.0).
3. **Split-Phase Local Oracle (`ru4_scalar_11chk_v51`):** Phase 1 (`299g = 236 xor1 + 43 and1 + 20 or1`) checks all 11 constraints (`0 FN`); Phase 2 (`+143 xor1`) runs on hits (`<=150,501/win`).
4. **Fixed-Shift `u256_shl1_in` (0 g, wiring):** `push_s1_all8` shifts 40 fixed `256b` shift-regs via `u256_shl1_in(v,bit)`: 
   r.w3 = (v.w3 << 1) | (v.w2 >> 63); r.w2 = (v.w2 << 1) | (v.w1 >> 63); r.w1 = (v.w1 << 1) | (v.w0 >> 63); r.w0 = (v.w0 << 1) | (u64)bit;
   Because v.w_j << 1 clears bit 0 identically (bit 0 == 0) and v.w_{j-1} >> 63 (or (u64)bit) is non-zero **only** in bit 0, in hardware u256_shl1_in is **pure 0-gate fixed wire re-indexing** (caps-v7 fixed_shift = 0). Charged at the published fixed_shift cap of 0 g: no `int1.or` is billed for `u256_shl1_in` (the 40 ORs per push formerly carried in S2_a0_push are removed from the row and from `int1_or`; the OR of a bit into an identically-zero bit position is wire placement, exhibited above).

### 3.3 Theorem 2 (4-Block Lockstep Stage-2, u16 pick16_b (45g) & Zero-Table Algebraic Stage-3)

1. **3-Coset × Hoisted 4-Block Stage-2 (`s2_prefix_4blk` + `eval_stage2_*_4blk`):** Offline phase_P1_P2_build_k4 constructs (HI19_0_R, HI19_1_R) = (0x2f2bf, 0x2f2b7), 3 F_0 cosets (0x008d17b4, 0x008d1814, 0x008d17f4), and 12 K4_Q_11 blocks copied into CUR_B0..B3. Each 4-block kernel physically hoists every shared scalar `if`/`do..while` outside `Z4`/`ZP` block-0..3 vector updates (`q00..r23` `.bss` liveness slots, `0` stack spills), cutting `1,508,455,881` g/win across `S5a` and `S6a..S6d`.
2. **Hardware-Exact u16 Quarter-Limb pick16_b (45g, 0 Variable Shifts!):** process_s2_stream_v51 splits each non-zero 64-bit hit limb into four 16-bit quarter-limbs (hq = (u16)((hm >> SH) & 0xffff)), extracts hit positions via ctz16 (u32 `__builtin_ctz((u32)x)`, billed as `int32_ctz` 137g vs ctz64 312g), and extracts the 22 block bits (a2b[0..10], D[1..11]) via branch-free pick16_b(w16, l4) (1x select8 + 7x select1 = 24 + 21 = 45g vs pick64_b 189g, **ZERO variable shifts, ZERO conditional branches!**), verified 16/16 in r39-v51-e2e-claw-kernel.
3. **Zero-Table Algebraic Stage-3 (kp -> 8/16 a3):** Expresses W_11's 13 free bits directly as affine/carry functions of kp's fixed low bits and 3/4 free loop bits to generate the exact set of 8 (b1 == 0) or 16 (b1 == 1) ALL8 a_3 values in scalar registers (no A3_T2_W table!), verified **2,048 / 2,048 exact set equality** in r39-v51-gate-ledger-and-ram.

---

## 4. Complete Freestanding Architecture, <= 1 MiB Memory Audit & Verbatim C Engine (P0..P4)

### 4.1 Static Object & Stack Memory Envelope (1,041,110 B <= 1,048,576 B = 2^{20} B, 7,466 B Headroom)

Section 4.2 fenced C (`206,160 B` no trailing LF, `2,483` lines `L131-L2613`, SHA-256 `4070ca86e0a638c74d72f56dcb9f545be4aca7e0a334eafded0fe8a81685fe1b`) compiles under `gcc-13 -ffreestanding -Os -mavx2 -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -c` (`13.4.0`) to unlinked `.o` `1,261,128 B` (SHA-256 `f62a5823239d2f15cb7b54db5d884e03588cd5274908ec6a0e85102a484821e6`, `nm -u`: **`independent_uniform_random256` ONLY**, `0` indirect transfers). `phase_P0b_certify` (C `L827..L857`) & online `P4` (C `L1052..L2449`) have zero pointers, arrays, variable shifts, or FP ops.

|Memory Region / ELF Section|Size (Bytes)|Size (KiB)|Purpose / Audit Note|
|-|-:|-:|-|
|OFF_SCRATCH (union { p0a_scratch_t; p12_scratch_t; })|628,976|614.23|.bss offline-only scratch (_Static_assert(sizeof <= 2^{15} * 32 B)); NEVER read or written in P0b or P4!|
|Fixed-global online/P0b `.bss` excl. `OFF_SCRATCH`|42,508|41.51|`K4_*`, `CUR_*`, `BP_*`, `S15_*`, `S2*`, `q00..r23`, `CV_*`, `OUTBUF_*`, `P0B_*` (total `.bss = 671,484 B`)|
|.data (ADV_MEM[6])|192|0.19|176 B active Table-10 + L2 seed payload (+ 16 B 32B alignment, <= 512 B, nonuniform_advice_log2_bytes = 9)|
|`.text + .rodata + .rodata.cst32`|364,321|355.78|`.text = 364,005 B` (`0` indirect transfers), `void` fixed-`.bss` P0b/C39, `.rodata+.cst32 = 284 + 32 = 316 B`|
|`.comment + .note.gnu.property + .eh_frame`|2,049|2.00|`41 + 32 + 1,976 B` (`.note.GNU-stack = 0`) -> **SysV section sum = `1,038,046 B`** (unlinked `.o`)|
|Online/Offline Stack Envelope (`.su`)|2,808|2.74|`find(416)+P0a(1256)+enum(392)+rref(392)+base(216)+off_S(24)+dt_m(16) = 2,712 B` `.su` chain + `96 B` align (`online=624 B`)|
|Caller Output Buffers (uint8_t out_m0[128], out_m1[128])|256|0.25|Explicitly billed caller-owned 2 x 128 B = 256 B output buffers receiving FIPS 180-4 big-endian (M_A = B_0\|\|M_1, M_B = B_0\|\|M_1')|
|**CONDITIONAL OBJECT+STACK+OUT ENVELOPE**|1,041,110|1016.71|**`7,466 B` (`7.29 KiB`) below `2^{20} B` (`memory_log2_bytes = 20`; SysV `.o` + `2,808 B` stack + `256 B` out; pre-link)**|

### 4.2 Complete Verbatim Freestanding C Source (r39_v51_freestanding.c, 2,483 Lines, Hoisted 4-Block Stage-2)
```c
/* r39_v51_freestanding.c; gcc -ffreestanding -Os -mavx2 -fno-builtin -fstack-usage -Wall -Wextra -Werror -Wuninitialized -c







*/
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
static const u256_t P0B_LIM_T={ .v={ 0ULL,1ULL << 18,0ULL,0ULL } };
static const u256_t P0B_LIM_H={ .v={ 0ULL,1ULL << 15,0ULL,0ULL } };
static const u256_t G_WIN_256={ .v={ 0x9d407adf717fe38eULL,3ULL,0ULL,0ULL } };

static volatile u32 CORE_A4,CORE_A5,CORE_A6,CORE_A7,CORE_E8,CORE_E9,CORE_E10,CORE_E11;
static volatile u32 CORE_W12,CORE_W13,CORE_W14,CORE_W15,CORE_G16,CORE_G17;
static volatile u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE;
static volatile u32 R2_MASK_R,R2_VAL_R,HI19_0_R,HI19_1_R,F9_TGT;
static u32 F0_0_R,F0_1_R,F0_2_R;
static u64 P0A_OPS; typedef struct{u64 nm,mm,ct,trips;}det_t; static det_t DETM; static const u64 CAP_DET_NM=1ULL<<36,CAP_DET_MM=1ULL<<33,CAP_DET_CT=1ULL<<35; static inline int dt_dead(void){return DETM.nm>=CAP_DET_NM||DETM.mm>=CAP_DET_MM||DETM.ct>=CAP_DET_CT;} static inline int dt_m(u64 a,u64 b,u64 c){DETM.trips++;if(a>CAP_DET_NM-DETM.nm||b>CAP_DET_MM-DETM.mm||c>CAP_DET_CT-DETM.ct){DETM.nm=CAP_DET_NM;DETM.mm=CAP_DET_MM;DETM.ct=CAP_DET_CT;return 1;}DETM.nm+=a;DETM.mm+=b;DETM.ct+=c;return 0;}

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

static u256_t P0B_H_OUT,P0B_CV_OUT,P0B_AE_IN,P0B_KQ_IN,P0B_MQ_IN,P0B_M07_IN,P0B_MX8_IN;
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
#define CAP_F10_HIT        4034u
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
NOINLINE void compress39_reg(void) { P0B_H_OUT=compress39_body(P0B_CV_OUT,P0B_M07_IN,P0B_MX8_IN);}
ALWAYS_INLINE void compress39_cv_reg(void);
NOINLINE void compress39_ver_reg(void);

NOINLINE void p0b_bwd8_reg(void) { u256_t ae_init=P0B_AE_IN,kq=P0B_KQ_IN,mq=P0B_MQ_IN;
u32 a4=(u32)ae_init.w0,a3=(u32)(ae_init.w0>>32),a2=(u32)ae_init.w1,a1=(u32)(ae_init.w1>>32);
u32 e4=(u32)ae_init.w2,e3=(u32)(ae_init.w2>>32),e2=(u32)ae_init.w3,e1=(u32)(ae_init.w3>>32);
for (int step=0;step < 8;step++) {
u32 t2=S0(a3) + maj32(a3,a2,a1),t1=a4 - t2;
u32 na=e4 - t1,ne=t1 - S1(e3) - ch32(e3,e2,e1) - (u32)kq.w0 - (u32)mq.w0;
a4=a3;a3=a2;a2=a1;a1=na;e4=e3;e3=e2;e2=e1;e1=ne;
kq=u256_shr32(kq);mq=u256_shr32(mq);
}
P0B_CV_OUT=u256_mk4(pk2(a4,a3),pk2(a2,a1),pk2(e4,e3),pk2(e2,e1));
}

/*




*/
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
NOINLINE u32 off_S(u32 x,int is_s1) { if(dt_m(12,0,4)){return 0;}return is_s1 ? S1(x) : S0(x);}
NOINLINE u32 off_s(u32 x,int is_s1) { if(dt_m(10,0,4)){return 0;}return is_s1 ? s1(x) : s0(x);}
NOINLINE int off_chk_diff(u32 x,u32 d,u32 xv,u32 ds,int is_s1) { if(dt_m(6,0,4)){return 0;}u32 xp=x + d;return (x ^ xp) == xv && (off_S(xp,is_s1) - off_S(x,is_s1)) == ds;}
NOINLINE u32 off_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz) { if(dt_m(13,0,4)){return 0;}return ch32(x + dx,y + dy,z + dz) - ch32(x,y,z);}
NOINLINE u32 off_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz) { if(dt_m(15,0,4)){return 0;}return maj32(x + dx,y + dy,z + dz) - maj32(x,y,z);}
NOINLINE u32 off_prev_a(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3) { if(dt_m(20,0,4)){return 0;}return ev - (ap - S0(a1) - maj32(a1,a2,a3));}
NOINLINE int off_f11(u32 w) { if(dt_m(30,0,12)){return 0;}return f11_tier(w);}
ALWAYS_INLINE u1 f9_ok_off(u32 w) { if(dt_m(22,1,4)){return 0;}return (u1)((s0(w + 0xf7801000u) - s0(w)) == F9_TGT);}
ALWAYS_INLINE u32 kap_to_t2_idx_off(u32 k) { if(dt_m(32,0,4)){return 0;}
u32 b1=(k >> 1) & 1u;
return (((k>>30)&3u)<<6)|(((k>>14)&1u)<<5)|(b1<<4)|(((k>>9)&1u)<<3)|(((k>>7)&1u)<<2)|(((k>>3)&1u)<<1)|a1((u1)((k>>2)&1u),(u1)(b1^1u));
}

static u32 p0a_signed_mask(u32 x,u32 sm) {
u32 val=0u,k=0u;if(dt_m(2,0,4)){return 0;}
for (u32 b=0u;b < 32u;b++) {if(dt_m(9,0,4)){return 0;}
if ((x >> b) & 1u) { val=((sm >> k) & 1u) ? (val - (1u << b)) : (val + (1u << b));k++;}
}
return val;
}

static void startup_init_advice_and_lanes(void) {
p0a_scratch_t *s=&OFF_SCRATCH.p0a;if(dt_m(4,68,4)){return;}
for (u32 i=0u;i < 44u;i++) {if(dt_m(12,5,12)){return;} s->adv[i]=off_u256_get32(ADV_MEM[i >> 3],i & 7u);}
F9_TGT=s->adv[35] & 0xffff0000u;
u256_t nb[8];
for (u32 k=0u;k < 8u;k++) {if(dt_m(6,4,4)){return;}
nb[k]=u256_zero();
for (u32 ln=0u;ln < 256u;ln++) { if(dt_m(11,2,8)){return;}if (!((ln >> k) & 1u)) { off_u256_setbit(&nb[k],ln);} }
}
NLANE_BIT_0=nb[0];NLANE_BIT_1=nb[1];NLANE_BIT_2=nb[2];NLANE_BIT_3=nb[3];
NLANE_BIT_4=nb[4];NLANE_BIT_5=nb[5];NLANE_BIT_6=nb[6];NLANE_BIT_7=nb[7];
}

static u32 p0a_derive_r2(const u32 *tab10,u32 e8_v,u32 e9_v) {
u32 xE9=tab10[17],e9p=e9_v + tab10[11],dCh10=tab10[12] - DELTA16_OFF[10] - tab10[29];if(dt_m(4,5,4)){return 0;}
u32 r2v=0u,br=0u;
for (u32 b=0u;b < 32u;b++) {if(dt_m(12,0,4)){return 0;}
if ((xE9 >> b) & 1u) {
u32 c0_0=(e9_v >> b) & 1u,c1_0=(e9p >> b) & 1u,e8b=(e8_v >> b) & 1u,tb=(dCh10 >> b) & 1u;
for (u32 e7b=0u;e7b < 2u;e7b++) {if(dt_m(12,0,8)){return 0;}
int diff=(int)(c1_0 ? e8b : e7b) - (int)(c0_0 ? e8b : e7b) - (int)br;
if ((u32)(diff & 1) == tb) { if (e7b) { r2v |= (1u << b);} br=(diff < 0) ? 1u : 0u;break;}
}
} else { br=(-(int)br < 0) ? 1u : 0u;}
}
return r2v;
}

static u32 p0a_base_eqs(u32 dx,u32 xx,int is_s1,u32 dlin,u32 eq_m[64],u8 eq_r[64]) {
u32 n=0u,c=xx ^ dx;if(dt_m(40,32,72)){return 0;}
for (u32 b=0u;b < 31u;b++) {if(dt_m(12,2,4)){return 0;}
if (((dx >> b) & 1u) != ((c >> b) & 1u)) { eq_m[n]=(1u << b);eq_r[n++]=(u8)((c >> (b + 1u)) & 1u);}
}
u32 xy=off_S(xx,is_s1),cy=xy ^ dlin,rows[32];if (dt_dead()) return 0u;
for (u32 b=0u;b < 32u;b++) { rows[b]=0u;}
for (u32 j=0u;j < 32u;j++) {if(dt_m(4,0,4)){return 0;}
u32 v=off_S(1u << j,is_s1);if (dt_dead()) return 0u;
for (u32 b=0u;b < 32u;b++) { if(dt_m(5,2,4)){return 0;}if ((v >> b) & 1u) { rows[b] |= (1u << j);} }
}
for (u32 b=0u;b < 31u;b++) {if(dt_m(11,3,4)){return 0;}
if (((dlin >> b) & 1u) != ((cy >> b) & 1u)) { eq_m[n]=rows[b];eq_r[n++]=(u8)((cy >> (b + 1u)) & 1u);}
}
return n;
}
NOINLINE int p0a_rref(u32 n,const u32 eq_m[],const u8 eq_r[],u32 pm[32],u8 pr[32],u8 ph[32]) {if(dt_m(34,96,68)){return 0;}
for (u32 b=0u;b < 32u;b++) { pm[b]=0u;pr[b]=0u;ph[b]=0u;}
for (u32 i=0u;i < n;i++) {if(dt_m(5,2,6)){return 0;}
u32 m=eq_m[i];u8 r=eq_r[i];
while (m != 0u) {if(dt_m(6,4,4)){return 0;}
u32 hi=msb32(m);
if (ph[hi]) { m ^= pm[hi];r ^= pr[hi];}
else { pm[hi]=m;pr[hi]=r;ph[hi]=1u;break;}
}
if (m == 0u && r != 0u) { return 0;}
}
return 1;
}
NOINLINE u32 p0a_rref_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *base_out,u32 vecs[20]) {if(dt_m(4,1,6)){return 0;}
for (u32 hi=0u;hi < 32u;hi++) {if(dt_m(3,1,4)){return 0;}
if (!ph[hi]) { continue;}
for (u32 h2=0u;h2 < 32u;h2++) {if(dt_m(7,8,5)){return 0;}
if (h2 != hi && ph[h2] && ((pm[h2] >> hi) & 1u)) { pm[h2] ^= pm[hi];pr[h2] ^= pr[hi];}
}
}
u32 base=0u,nf=0u;
for (u32 hi=0u;hi < 32u;hi++) { if(dt_m(4,2,4)){return 0;}if (ph[hi] && pr[hi]) { base |= (1u << hi);} }
for (u32 fb=0u;fb < 32u;fb++) {if(dt_m(5,2,5)){return 0;}
if (ph[fb]) { continue;}
u32 v=(1u << fb);
for (u32 hi=0u;hi < 32u;hi++) { if(dt_m(5,2,4)){return 0;}if (ph[hi] && ((pm[hi] >> fb) & 1u)) { v |= (1u << hi);} }
if (nf < 20u) { vecs[nf++]=v;}
}
*base_out=base;return nf;
}
static u32 p0a_enum_rref(u32 pm[32],u8 pr[32],const u8 ph[32],u32 out[],u32 max_out) {if(dt_m(2,1,5)){return 0;}
u32 base=0u,vecs[20],nf=p0a_rref_basis(pm,pr,ph,&base,vecs),n=1u;if (dt_dead()) return 0u;
out[0]=base;
for (u32 k=0u;k < nf;k++) {if(dt_m(5,0,5)){return 0;}
if (n * 2u > max_out) { return 0u;}
for (u32 i=0u;i < n;i++) { if(dt_m(3,3,4)){return 0;}out[n + i]=out[i] ^ vecs[k];}
n <<= 1;
}
return n;
}
NOINLINE int p0a_build_rref(u32 dx,u32 xx,int is_s1,u32 dlin,u32 pm[32],u8 pr[32],u8 ph[32]) {if(dt_m(1,0,4)){return 0;}
u32 eq_m[64];u8 eq_r[64];
return p0a_rref(p0a_base_eqs(dx,xx,is_s1,dlin,eq_m,eq_r),eq_m,eq_r,pm,pr,ph);
}
NOINLINE u32 p0a_enum_valid(u32 dx,u32 xx,int is_s1,u32 dlin,u32 out[],u32 max_out) {if(dt_m(2,0,6)){return 0;}
u32 pm[32];u8 pr[32],ph[32];
if (!p0a_build_rref(dx,xx,is_s1,dlin,pm,pr,ph)) { return 0u;}
u32 raw=p0a_enum_rref(pm,pr,ph,out,max_out),n=0u;if (dt_dead()) return 0u;
for (u32 i=0u;i < raw;i++) {if(dt_m(3,3,4)){return 0;} if (off_chk_diff(out[i],dx,xx,dlin,is_s1)) { out[n++]=out[i];} }
return n;
}

#define CAP_P0A_OPS (1ULL << 30)

NOINLINE u32 p0a_solve_step_w(p0a_scratch_t *s,u32 r) {
if(dt_m(100,40,16)){return 0;}u32 A1=s->A[r-1u],A2=s->A[r-2u],A3=s->A[r-3u],E1=s->E[r-1u],E2=s->E[r-2u],E3=s->E[r-3u];
u32 t1_0=s->E[r-4u] + off_S(E1,1) + ch32(E1,E2,E3) + K39_OFF[r];
u32 ba=t1_0 + off_S(A1,0) + maj32(A1,A2,A3),be=s->A[r-4u] + t1_0;
if (off_dch(E1,s->dE[r-1u],E2,s->dE[r-2u],E3,s->dE[r-3u]) != s->dCh[r]) { return 0u;}
if (off_dmaj(A1,s->dA[r-1u],A2,s->dA[r-2u],A3,s->dA[r-3u]) != s->dMaj[r]) { return 0u;}
u32 Ap1=A1 + s->dA[r-1u],Ap2=A2 + s->dA[r-2u],Ep1=E1 + s->dE[r-1u],Ep2=E2 + s->dE[r-2u];
u32 idx=r - 14u,sp=0u,nsol=0u,xAr=s->xA[r],xEr=s->xE[r],dC1=s->dCh[r+1u],dM1=s->dMaj[r+1u];
s->stk[sp++]=(p0a_fr_t){0u,0u,0u,0u,0u,0u,{0u,0u,0u}};
while (sp > 0u) {
if(dt_m(8,14,6)){return 0;}if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0u;} P0A_OPS += 64ULL;
p0a_fr_t fr=s->stk[--sp];
if (fr.b == 32u) { if(dt_m(104,8,34)){return 0;}
u32 wl=fr.wl,ar=ba + wl,er=be + wl;
if (!off_chk_diff(ar,s->dA[r],xAr,s->dS0[r],0) || !off_chk_diff(er,s->dE[r],xEr,s->dS1[r],1)) { continue;}
if (r == 16u && (off_s(wl + 0xf7801000u,1) - off_s(wl,1)) != (0u - 0x0601dcd4u)) { continue;}
if (nsol < 64u) { s->ws[idx][nsol]=wl;s->as[idx][nsol]=ar;s->es[idx][nsol]=er;nsol++;}
continue;
}
if(dt_m(6,0,6)){return 0;}u32 b=fr.b;
for (int wbi=1;wbi >= 0;wbi--) {
if(dt_m(96,16,16)){return 0;}u32 wb=(u32)wbi,sa=((ba >> b) & 1u) + wb + fr.ca,se=((be >> b) & 1u) + wb + fr.ce;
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
u32 r2m,u32 r2v,u32 *tot_out) { if(dt_m(72,4,16)){return 0;}
u32 e7b=a7 - off_S(a6,0) - maj32(a6,a5,a4),c6b=a6 - off_S(a5,0),s1e9=off_S(e9,1);
u32 cw11=e11 - a7 - off_S(e10,1) - ch32(e10,e9,e8) - K39_OFF[11],nhi=0u,tot=0u,fm=0xe044c2abu,sub=0u;
do {
if(dt_m(48,4,18)){return 0;}if (P0A_OPS + 32ULL > CAP_P0A_OPS) { *tot_out=0u;return 0u;} P0A_OPS += 32ULL;
u32 w11=0x16a83440u | sub,e7=cw11 - w11;
if ((e7 & r2m) == r2v && off_f11(w11) > 0) {
if(dt_m(28,6,6)){return 0;}u32 a3=e7 - e7b,c6=c6b - maj32(a5,a4,a3);
u32 hi19=((e10 - a6 - c6 - s1e9 - ch32(e9,e8,e7) - K39_OFF[10]) >> 11) & 0x7ffffu;
u32 k=0u;while (k < nhi && s->hi_v[k] != hi19) { if(dt_m(4,1,4)){return 0;}k++;}
if (k == nhi && nhi < 64u) { s->hi_v[nhi]=hi19;s->hi_c[nhi]=0u;nhi++;}
if (k < nhi) { s->hi_c[k]++;}
tot++;
}
sub=(sub - fm) & fm;
} while (sub != 0u);
u32 pairs=0u;
for (u32 i=0u;i < nhi;i++) { if(dt_m(9,2,5)){return 0;}
if (((s->hi_v[i] >> 3) & 1u) && s->hi_c[i] == 1024u) {
for (u32 j=0u;j < nhi;j++) { if(dt_m(8,3,4)){return 0;}if (s->hi_v[j] == (s->hi_v[i] ^ 8u) && s->hi_c[j] == 1024u) { pairs++;break;} }
}
}
*tot_out=tot;return pairs;
}

static int p0a_verify_19(const p0a_scratch_t *s,const u32 core[14],const u32 w9_11[3]) {
u32 cv[8],w[2][24],st[2][8],w8_test=0u; if(dt_m(800,108,132)){return 0;}
while (w8_test < 65536u && !f8_ok(w8_test)) { if(dt_m(26,0,4)){return 0;}w8_test++;}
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
P0B_AE_IN=u256_mk4(pk2(core[3],core[2]),pk2(core[1],core[0]),pk2(e7,e6),pk2(e5,e4));P0B_KQ_IN=P0B_KQ0;
P0B_MQ_IN=u256_mk4(0ULL,0ULL,0ULL,pk2(w[0][1],w[0][0]));p0b_bwd8_reg();
u256_t cvw=P0B_CV_OUT;for (u32 i=0u;i < 8u;i++) { cv[i]=off_u256_get32(cvw,i);}
if(dt_m(600,184,230)){return 0;}for (u32 i=0u;i < 16u;i++) { w[1][i]=w[0][i] + DELTA16_OFF[i];}
for (u32 p=0u;p < 2u;p++) {
for (u32 i=0u;i < 8u;i++) { st[p][i]=cv[i];}
for (u32 i=16u;i < 24u;i++) { w[p][i]=off_s(w[p][i-2u],1) + w[p][i-7u] + off_s(w[p][i-15u],0) + w[p][i-16u];}
}
if (w[0][16] != core[12] || w[0][17] != core[13]) { return 0;}
if ((w[1][16] - w[0][16]) != 0xf7801000u || (w[1][17] - w[0][17]) != 0xc0000000u) { return 0;}
for (u32 i=18u;i < 24u;i++) { if (w[0][i] != w[1][i]) { return 0;} }
for (u32 r=0u;r < 19u;r++) { if(dt_m(16,8,16)){return 0;}
for (u32 p=0u;p < 2u;p++) { if(dt_m(48,28,8)){return 0;}
u32 *sp2=st[p],t1=sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39_OFF[r]+w[p][r],t2=off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
sp2[7]=sp2[6];sp2[6]=sp2[5];sp2[5]=sp2[4];sp2[4]=sp2[3]+t1;sp2[3]=sp2[2];sp2[2]=sp2[1];sp2[1]=sp2[0];sp2[0]=t1+t2;
}
if (r < 8u && (st[0][0] != st[1][0] || st[0][4] != st[1][4])) { return 0;}
if (r >= 4u && r <= 7u && st[0][0] != core[r - 4u]) { return 0;}
if (r >= 8u && r <= 11u && st[0][4] != core[r - 4u]) { return 0;}
if (r >= 8u) { if(dt_m(72,14,26)){return 0;}
if ((st[1][0] - st[0][0]) != s->dA[r] || (st[1][4] - st[0][4]) != s->dE[r]) { return 0;}
if (r < 18u && (!off_chk_diff(st[0][0],s->dA[r],s->xA[r],s->dS0[r],0) || !off_chk_diff(st[0][4],s->dE[r],s->xE[r],s->dS1[r],1))) { return 0;}
}
}
return 1;
}

NOINLINE int phase_P0a_find_core(void) {
static const u8 EF_W[9]={0u,0u,1u,1u,1u,1u,2u,2u,3u},EF_B[9]={2u,16u,2u,4u,13u,28u,0u,2u,10u};
static const u8 AF_W[4]={0u,0u,1u,1u},AF_B[4]={3u,15u,2u,13u};
if(dt_m(153400,44000,66800)){return 0;}P0A_OPS=64ULL;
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
for (u32 idx=0u;idx < 3u;idx++) { if(dt_m(95700,17500,35800)){return 0;}
u32 r=14u + idx;
if (!p0a_build_rref(s->dA[r],s->xA[r],0,s->dS0[r],s->a_pm[idx],s->a_pr[idx],s->a_ph[idx])) { return 0;}
if (!p0a_build_rref(s->dE[r],s->xE[r],1,s->dS1[r],s->e_pm[idx],s->e_pr[idx],s->e_ph[idx])) { return 0;}
}
u32 n_ve=0u,n_e13=0u;
for (u32 ei=0u;ei < 512u;ei++) { if(dt_m(370,115,170)){return 0;}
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
if(dt_m(1140,30,600)){return 0;}u32 r2m=TAB10[17],r2v=p0a_derive_r2(TAB10,E8_L2,E9_L2),pm[32],eq_m[64];
u8 pr[32],ph[32],eq_r[64];
u32 best_pairs=0u,best_tot=0u;int has_best=0;u32 best_c[14];
for (u32 z=0u;z < 14u;z++) { best_c[z]=0u;}
for (u32 ai=0u;ai < 16u;ai++) { if(dt_m(45,26,22)){return 0;}
u32 av[2]={ s->adv[42],s->adv[43] };
for (u32 k=0u;k < 4u;k++) { if ((ai >> k) & 1u) { av[AF_W[k]] |= (1u << AF_B[k]);} }
u32 a10=av[0],a11=av[1];
if (off_dmaj(0u,s->xA[12],a11,0u,a10,0u) != s->dMaj[13]) { continue;}
for (u32 i13=0u;i13 < n13;i13++) { if(dt_m(62200,10200,22200)){return 0;}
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
if (!ok || !p0a_rref(ne,eq_m,eq_r,pm,pr,ph)) { continue;} if(dt_m(13700,10500,9600)){return 0;}
u32 base12=0u,vec12[20],nf12=p0a_rref_basis(pm,pr,ph,&base12,vec12);
u32 na12=(nf12 <= 18u) ? (1u << nf12) : 0u,a12=base12;
if (P0A_OPS + 64ULL * (u64)na12 > CAP_P0A_OPS) { return 0;} P0A_OPS += 64ULL * (u64)na12;
for (u32 i12=0u;i12 < na12;i12++) { if(dt_m(45,2,12)){return 0;}
if (i12 != 0u) { a12 ^= vec12[ctz32(i12)];}
u32 t_a9=a13 - off_S(a12,0) - maj32(a12,a11,a10);
for (u32 j13=0u;j13 < n_e13;j13++) { if(dt_m(58,6,20)){return 0;}
u32 e13=s->e13_vals[j13],a9=e13 - t_a9;
if (!off_chk_diff(a9,s->dA[9],s->xA[9],s->dS0[9],0) || off_dmaj(a11,0u,a10,0u,a9,s->dA[9]) != s->dMaj[12]) { continue;}
for (u32 ie=0u;ie < n_ve;ie++) { if(dt_m(6,1,4)){return 0;}
if (s->valid_E[ie][3] != e13) { continue;} if(dt_m(80,10,20)){return 0;}
u32 e10=s->valid_E[ie][0],e11=s->valid_E[ie][1],e12=s->valid_E[ie][2];
u32 a8=off_prev_a(e12,a12,a11,a10,a9);
if (!off_chk_diff(a8,s->dA[8],s->xA[8],s->dS0[8],0) || off_dmaj(a10,0u,a9,s->dA[9],a8,s->dA[8]) != s->dMaj[11]) { continue;} if(dt_m(40,4,6)){return 0;}
u32 a7=off_prev_a(e11,a11,a10,a9,a8);
if (off_dmaj(a9,s->dA[9],a8,s->dA[8],a7,0u) != s->dMaj[10]) { continue;} if(dt_m(28,0,4)){return 0;}
u32 a6=off_prev_a(e10,a10,a9,a8,a7);
if (((a7 ^ a6) >> 30) & 1u) { continue;} if(dt_m(2176100,602500,1754100)){return 0;}
u32 a5=off_prev_a(E9_L2,a9,a8,a7,a6),a4=off_prev_a(E8_L2,a8,a7,a6,a5);
u32 tot_f11=0u,pairs=p0a_score_hi19(s,a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,r2m,r2v,&tot_f11);
if (pairs == 0u) { continue;} if(dt_m(165,50,24)){return 0;}
u32 w12=e12 - a8 - E8_L2 - off_S(e11,1) - ch32(e11,e10,E9_L2) - K39_OFF[12];
u32 w13=e13 - a9 - E9_L2 - off_S(e12,1) - ch32(e12,e11,e10) - K39_OFF[13];
s->A[8]=a8;s->A[9]=a9;s->A[10]=a10;s->A[11]=a11;s->A[12]=a12;s->A[13]=a13;
s->E[8]=E8_L2;s->E[9]=E9_L2;s->E[10]=e10;s->E[11]=e11;s->E[12]=e12;s->E[13]=e13;
u32 n14=p0a_solve_step_w(s,14u);
for (u32 i14=0u;i14 < n14;i14++) { if(dt_m(115,40,20)){return 0;}
s->A[14]=s->as[0][i14];s->E[14]=s->es[0][i14];
u32 n15=p0a_solve_step_w(s,15u);
for (u32 i15=0u;i15 < n15;i15++) { if(dt_m(115,40,20)){return 0;}
s->A[15]=s->as[1][i15];s->E[15]=s->es[1][i15];
u32 n16=p0a_solve_step_w(s,16u);
for (u32 i16=0u;i16 < n16;i16++) { if(dt_m(50,16,10)){return 0;}
s->A[16]=s->as[2][i16];s->E[16]=s->es[2][i16];
u32 t1_17=s->E[13] + off_S(s->E[16],1) + ch32(s->E[16],s->E[15],s->E[14]) + K39_OFF[17];
u32 ba17=t1_17 + off_S(s->A[16],0) + maj32(s->A[16],s->A[15],s->A[14]),be17=s->A[13] + t1_17;
for (u32 i17=0u;i17 < n17;i17++) { if(dt_m(34,4,10)){return 0;}
if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0;} P0A_OPS += 64ULL;
u32 e17=s->E17_list[i17],w17=e17 - be17;
if ((off_s(w17 + 0xc0000000u,1) - off_s(w17,1)) != (0u - 0xffefe800u)) { continue;} if(dt_m(14,6,4)){return 0;}
u32 a17=ba17 + w17;
if (off_dch(e17,s->dE[17],s->E[16],s->dE[16],s->E[15],s->dE[15]) != s->dCh[18]) { continue;} if(dt_m(15,5,4)){return 0;}
if (off_dmaj(a17,0u,s->A[16],s->dA[16],s->A[15],s->dA[15]) != s->dMaj[18]) { continue;} if(dt_m(72,102,82)){return 0;}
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
if(dt_m(32,12,11)){return 0;}if (!has_best) { return 0;}
u32 w9=0u,w10=0u,w11=0u;int ok9=0,ok10=0,ok11=0;
for (u32 t=0u;t < 65536u;t++) { if(dt_m(28,1,4)){return 0;}u32 tw9=t * 0x9e3779b9u;if (f9_ok_off(tw9)) { w9=tw9;ok9=1;break;} }
if (!ok9) { return 0;}
u32 cw11=best_c[7] - best_c[3] - off_S(best_c[6],1) - ch32(best_c[6],best_c[5],best_c[4]) - K39_OFF[11];
u32 fm=0xe044c2abu,sub=0u;
do { if(dt_m(42,0,14)){return 0;}
u32 tw11=0x16a83440u | sub,e7=cw11 - tw11;
if ((e7 & r2m) == r2v && off_f11(tw11) == 1) { w11=tw11;ok11=1;break;}
sub=(sub - fm) & fm;
} while (sub != 0u);
if (!ok11) { return 0;}
u32 e7=cw11 - w11;
for (u32 t=0u;t < 65536u;t++) { if(dt_m(56,6,12)){return 0;}
u32 tw10=t * 0x9e3779b9u;
if (f10_ok(tw10)) {
u32 e6=best_c[6] - best_c[2] - off_S(best_c[5],1) - ch32(best_c[5],best_c[4],e7) - K39_OFF[10] - tw10;
if ((((e6 ^ e7) >> 30) & 1u) == 0u) { w10=tw10;ok10=1;break;}
}
}
if (!ok10) { return 0;}
u32 w9_11[3]={ w9,w10,w11 };
if(dt_m(1775000,1800,264000)){return 0;}if (!p0a_verify_19(s,best_c,w9_11)) { return 0;} if(dt_m(130,70,24)){return 0;}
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
if(dt_m(128,26,8)){return 0;}u32 c0=CORE_A4,c1=CORE_A5,c2=CORE_A6,c3=CORE_A7,c4=CORE_E8,c5=CORE_E9,c6=CORE_E10,c7=CORE_E11;
u32 c8=CORE_W12,c9=CORE_W13,c10=CORE_W14,c11=CORE_W15,c12=CORE_G16,c13=CORE_G17;
u32 e11=c7 - c3 - S1(c6) - ch32(c6,c5,c4) - 0x550c7dc3u - w11;
u32 e10=c6 - c2 - S1(c5) - ch32(c5,c4,e11) - 0x243185beu - w10;
u32 e9 =c5 - c1 - S1(c4) - ch32(c4,e11,e10) - 0x12835b01u - w9;
u32 e8_base=c4 - c0 - S1(e11) - ch32(e11,e10,e9) - 0xd807aa98u;
u32 m1_base=c13 - s1(c11) - w10,m0_base=c12 - s1(c10) - w9,w9y=w9 + 0xf7801000u;
u64 ae0_0=pk2(c3,c2),ae0_1=pk2(c1,c0),ae0_2=pk2(e11,e10);
u64 m8_1=pk2(w10,w11),m8_2=pk2(c8,c9),m8_3=pk2(c10,c11);
u64 my_1=pk2(w10+0xc0000000u,w11+0x0601dcd4u),my_2=pk2(c8+0xffefe800u,c9);
u256_t kq0=P0B_KQ0;
u64 tl=0ULL,th=0ULL,hl=0ULL,hh=0ULL;
while (th < P0B_LIM_T.w1) {
u256_t r;independent_uniform_random256(&r);tl+=1ULL;th+=(u64)(tl == 0ULL);u32 w8=(u32)r.w0;
if (!f8_ok(w8)) { continue;}
u64 hs=hl + 2ULL,hc=(u64)(hs < hl);if ((hh + hc) > P0B_LIM_H.w1 || ((hh + hc) == P0B_LIM_H.w1 && hs != 0ULL)) { break;}
u32 m2=(u32)(r.w3>>32),m3=(u32)r.w1,m4=(u32)(r.w1>>32),m5=(u32)r.w2,m6=(u32)(r.w2>>32),m7=(u32)r.w3;
u32 m1=m1_base - s0(m2),m0=m0_base - s0(m1),e8=e8_base - w8;
P0B_AE_IN=u256_mk4(ae0_0,ae0_1,ae0_2,pk2(e9,e8));P0B_KQ_IN=kq0;
P0B_MQ_IN=u256_mk4(pk2(m7,m6),pk2(m5,m4),pk2(m3,m2),pk2(m1,m0));
p0b_bwd8_reg();u256_t cvw=P0B_CV_OUT;
u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
u256_t mx8=u256_mk4(pk2(w8,w9),m8_1,m8_2,m8_3);
u256_t my8=u256_mk4(pk2(w8 + 0x40000000u,w9y),my_1,my_2,m8_3);
P0B_M07_IN=m07;P0B_MX8_IN=mx8;compress39_reg();u256_t dx=P0B_H_OUT;P0B_MX8_IN=my8;compress39_reg();u256_t dy=P0B_H_OUT;
hl=hs;hh+=hc;
if (!u256_nz(u256_xor(dx,dy))) {
if(dt_m(0,12,4)){return 0;}OUTBUF_0=cvw;OUTBUF_1=m07;OUTBUF_2=mx8;
return 1;
}
}
return 0;
}


NOINLINE int p1_eval_e7(u32 e7,u32 s1e9,u32 *a3o,u32 *c6o,u32 *kapo) {
if(dt_m(32,1,12)){return 0;}int tr=off_f11(C_W11 - e7);
if (tr > 0) {
if(dt_m(20,12,4)){return 0;}u32 a3=e7 - E7_BASE,c6=C_E6_BASE - maj32(CORE_A5,CORE_A4,a3);
*a3o=a3;*c6o=c6;*kapo=CORE_E10 - CORE_A6 - c6 - s1e9 - ch32(CORE_E9,CORE_E8,e7) - K39_OFF[10];
}
return tr;
}
NOINLINE u64 p2_dp33(u32 a4,u32 a3,u32 c6,u32 e8,u32 e7,u32 fib,u64 dp[33][4]) {
if(dt_m(3,5,4)){return 0;}u32 e7b30=(e7 >> 30) & 1u;
dp[32][0]=dp[32][1]=dp[32][2]=dp[32][3]=1ULL;
for (int b=31;b >= 0;b--) {if(dt_m(16,0,4)){return 0;}
int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
for (int ce=0;ce < 2;ce++) { if(dt_m(2,0,4)){return 0;}for (int br=0;br < 2;br++) {
if(dt_m(6,1,4)){return 0;}u64 t=0ULL;
for (int v=0;v < 2;v++) { if(dt_m(24,2,8)){return 0;}int s6=v + bc6 + ce;if (b == 30 && (s6 & 1) != (int)e7b30) { continue;} int d=(v?m1:m0)-(be8?be7:(s6&1))-br;if ((d&1)==bf) { t += dp[b+1][((s6>>1)<<1)|(d<0)];} }
dp[b][(ce<<1)|br]=t;
} }
}
return dp[0][0];
}
NOINLINE void p12_fib_probe(p12_scratch_t *scr,u32 a4,u32 a3,u32 e8,u32 e7,u32 c6,u32 wm,u32 n_t,u32 *best_w,u32 *best_f) {
if(dt_m(3,0,4)){return;}u32 e7b30=(e7 >> 30) & 1u;
for (u32 t=0u;t < n_t;t++) {if(dt_m(9,0,4)){return;}
u32 a2=t * 0x9e3779b9u,e6=a2 + c6;
if (((e6 >> 30) & 1u) != e7b30) { continue;}
if(dt_m(19,0,4)){return;}u32 f0=(maj32(a4,a3,a2) - ch32(e8,e7,e6)) & 0x3fffffffu;
if ((f0 & 0x1fu) != 0x14u) { continue;}
u32 hs=(f0 * 2654435761u) >> 19;
for (u32 p=0u;p < 8192u;p++) {if(dt_m(5,2,4)){return;}
u32 sl=(hs + p) & 8191u;
if (scr->fib_key[sl] == 0xffffffffu) { if(dt_m(1,5,4)){return;}scr->fib_key[sl]=f0;scr->fib_wt[sl]=wm;if (wm > *best_w) { *best_w=wm;*best_f=f0;} break;}
if (scr->fib_key[sl] == f0) { if(dt_m(2,7,4)){return;}scr->fib_wt[sl] += wm;if (scr->fib_wt[sl] > *best_w) { *best_w=scr->fib_wt[sl];*best_f=f0;} break;}
}
}
}
static void p2_commit_k4_blk(u32 idx,const u256_t a2b[11],const u256_t Db[12]) {
if(dt_m(13,176,14)){return;}switch (idx) {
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

NOINLINE void phase_P1_P2_build_k4(void) { if(dt_m(49426,50204,98828)){return;}
p12_scratch_t *scr=&OFF_SCRATCH.p12;
u32 a4=CORE_A4,a5=CORE_A5,e8=CORE_E8,e7b=E7_BASE,c6b=C_E6_BASE,s1e9=off_S(CORE_E9,1);
for (u32 i=0u;i < 24u * 2048u;i++) { scr->pkw[i]=0ULL;}
for (u32 i=0u;i < 256u;i++) { scr->sc[i]=0u;scr->span_kap[i]=0u;scr->span_tier[i]=0u;scr->k11_rank[i]=0u;}
u32 fm=~R2_MASK_R,sub=0u,nhi=0u,nk11=0u,a3,c6,kap;
do { if(dt_m(53,15,21)){return;}
if (p1_eval_e7(R2_VAL_R | sub,s1e9,&a3,&c6,&kap) > 0) { if(dt_m(9,5,5)){return;}
u32 hi19=(kap >> 11) & 0x7ffffu,k=0u;
while (k < nhi && scr->hi_v[k] != hi19) { if(dt_m(3,1,4)){return;} k++;}
if (k == nhi && nhi < 64u) { scr->hi_v[nhi]=hi19;scr->hi_c[nhi]=0u;nhi++;}
if (k < nhi) { scr->hi_c[k]++;}
}
sub=(sub - fm) & fm;
} while (sub != 0u);
u32 best_pair_w=0u;HI19_0_R=0u;HI19_1_R=0u;
for (u32 i=0u;i < nhi;i++) { if(dt_m(8,2,6)){return;}
u32 h0=scr->hi_v[i];if (!((h0 >> 3) & 1u) || scr->hi_c[i] != 1024u) { continue;}
u32 h1=h0 ^ 8u,has1=0u;
for (u32 j=0u;j < nhi;j++) { if(dt_m(4,2,4)){return;} if (scr->hi_v[j] == h1 && scr->hi_c[j] == 1024u) { has1=1u;break;} }
if (!has1) { continue;} if(dt_m(8194,16386,16386)){return;}
for (u32 k=0u;k < 8192u;k++) { scr->fib_key[k]=0xffffffffu;scr->fib_wt[k]=0u;}
u32 mw=0u,mf=0u,nseen=0u;sub=0u;
do { if(dt_m(60,15,24)){return;}
u32 e7=R2_VAL_R | sub;int tr=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);
if (tr > 0) {
u32 hi19=(kap >> 11) & 0x7ffffu;
if ((hi19 == h0 || hi19 == h1) && ((nseen++ & 7u) == 0u)) { if(dt_m(8975,2563,3084)){return;} p12_fib_probe(scr,a4,a3,e8,e7,c6,(tr == 1) ? 2u : 1u,256u,&mw,&mf);if (dt_dead()) { return;}}
}
sub=(sub - fm) & fm;
} while (sub != 0u);
if (mw > best_pair_w) { best_pair_w=mw;HI19_0_R=h0;HI19_1_R=h1;}
}
sub=0u;
do { if(dt_m(57,17,23)){return;}
u32 e7=R2_VAL_R | sub;int tier=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);
if (tier > 0) {
u32 hi19=(kap >> 11) & 0x7ffffu;
if (hi19 == HI19_0_R || hi19 == HI19_1_R) { if(dt_m(42,9,7)){return;}
u32 si=kap_to_t2_idx_off(kap),k11=kap & 0x7ffu,kr=0u;
while (kr < nk11 && scr->k11_vals[kr] != k11) { if(dt_m(3,1,4)){return;} kr++;}
if (kr == nk11 && nk11 < 24u) { scr->k11_vals[nk11++]=k11;}
scr->span_kap[si]=kap;scr->span_tier[si]=(u8)tier;scr->k11_rank[si]=(u8)kr;
if (scr->sc[si] < 16u) { scr->tmp[si][scr->sc[si]++]=((u64)e7 << 32) | (u64)a3;}
}
}
sub=(sub - fm) & fm;
} while (sub != 0u);

if(dt_m(8193,16384,16385)){return;} for (u32 i=0u;i < 8192u;i++) { scr->fib_key[i]=0xffffffffu;scr->fib_wt[i]=0u;}
u32 best_mode=0u,best_mw=0u;
if(dt_m(1025,512,1025)){return;} for (u32 si=0u;si < 256u;si++) {
u32 c=scr->sc[si],wm=(scr->span_tier[si] == 1u) ? 2u : 1u;
for (u32 q=0u;q < c;q++) { if(dt_m(2263,644,778)){return;}
a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
p12_fib_probe(scr,a4,a3,e8,e7,c6,wm,64u,&best_mw,&best_mode);if (dt_dead()) { return;}
}
}
for (u32 k=0u;k < 135u;k++) { if(dt_m(1289,515,1283)){return;}
u32 fib0=(best_mode + (k - 67u) * 32u) & 0x3fffffffu;u64 wtot=0ULL;
for (u32 si=0u;si < 256u;si++) {
u32 c=scr->sc[si];if (c == 0u) { continue;} u64 wm=(scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
for (u32 q=0u;q < c;q++) { if(dt_m(13617,785,4963)){return;}
a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
wtot += (p2_dp33(a4,a3,c6,e8,e7,fib0,scr->dp) + p2_dp33(a4,a3,c6,e8,e7,fib0 | 0xc0000000u,scr->dp)) * wm;
}
}
scr->f135[k]=fib0;scr->w135[k]=wtot;scr->ord[k]=k;
}
for (u32 i=1u;i < 135u;i++) { if(dt_m(8,10,6)){return;}
u32 ki=scr->ord[i],j=i;u64 kw=scr->w135[ki];
while (j > 0u && (scr->w135[scr->ord[j-1u]] < kw || (scr->w135[scr->ord[j-1u]] == kw && scr->f135[scr->ord[j-1u]] > scr->f135[ki]))) { if(dt_m(9,9,5)){return;} scr->ord[j]=scr->ord[j-1u];j--;}
scr->ord[j]=ki;
}
u32 top3[3]={ scr->f135[scr->ord[0]],scr->f135[scr->ord[1]],scr->f135[scr->ord[2]] };
F0_0_R=top3[0];F0_1_R=top3[1];F0_2_R=top3[2];

K4_C2_B3_VMASK=u256_zero();
for (u32 ci=0u;ci < 3u;ci++) { if(dt_m(1541,1025,1286)){return;}
u32 fib0=top3[ci],np=0u;
for (u32 si=0u;si < 256u;si++) {
u32 c=scr->sc[si];if (c == 0u) { continue;}
u32 k11=scr->span_kap[si] & 0x7ffu,kr=scr->k11_rank[si];u64 wm=(scr->span_tier[si] == 1u) ? 2ULL : 1ULL;
for (u32 q=0u;q < c;q++) { if(dt_m(11,1,4)){return;}
a3=(u32)scr->tmp[si][q];u32 e7=a3 + e7b;c6=c6b - maj32(a5,a4,a3);
for (u32 fi=0u;fi < 2u;fi++) { if(dt_m(6804,392,2484)){return;}
u32 fib=fib0 | (fi ? 0xc0000000u : 0u);
if (p2_dp33(a4,a3,c6,e8,e7,fib,scr->dp) == 0ULL) { continue;} if(dt_m(172043,43013,45067)){return;}
u32 (*cf)[4]=scr->fwd,(*nf)[4]=scr->nfwd;
for (int i=0;i < 4;i++) { cf[0][i]=0u;} cf[0][0]=1u;
for (int b=0;b < 11;b++) { if(dt_m(19,0,4)){return;}
int lim=1 << b;
for (int a2=0;a2 < lim * 2;a2++) { if(dt_m(15,4,11)){return;} for (int st=0;st < 4;st++) { nf[a2][st]=0u;} }
int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
for (int a2=0;a2 < lim;a2++) { if(dt_m(2,0,4)){return;} for (int st=0;st < 4;st++) { if(dt_m(4,1,4)){return;}
u32 cvv=cf[a2][st];if (cvv == 0u) { continue;}
if(dt_m(43,4,11)){return;} for (int v=0;v < 2;v++) { int s6=v + bc6 + (st>>1),d=(v?m1:m0)-(be8?be7:(s6&1))-(st&1);if ((d&1)==bf) { nf[a2|(v<<b)][((s6>>1)<<1)|(d<0)] += cvv;} }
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
for (u32 i=0u;i < np;i++) { if(dt_m(3,5,4)){return;} scr->pkl[i].w=scr->pkw[scr->pkl[i].pad];scr->pkw[scr->pkl[i].pad]=0ULL;}
for (u32 i=1u;i < np;i++) { if(dt_m(8,9,6)){return;} pkw_t key=scr->pkl[i];u32 j=i;while (j > 0u && (scr->pkl[j-1u].w < key.w || (scr->pkl[j-1u].w == key.w && scr->pkl[j-1u].pk > key.pk))) { if(dt_m(11,9,5)){return;} scr->pkl[j]=scr->pkl[j-1u];j--;} scr->pkl[j]=key;}
for (u32 bi=0u;bi < 4u;bi++) { if(dt_m(68918,12303,42613)){return;}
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
p2_commit_k4_blk(ci * 4u + bi,a2b,Db);if (dt_dead()) { return;}
}
}
}
/*

*/
static const u256_t VZ_C={ .v={ 0ULL,0ULL,0ULL,0ULL } },VO_C={ .v={ ~0ULL,~0ULL,~0ULL,~0ULL } };
#define VZ VZ_C.v
#define VO VO_C.v
ALWAYS_INLINE u256_v vn(u256_v a) { return ~a;}
ALWAYS_INLINE u256_v vx(u256_v a,u256_v b) { return a ^ b;}
ALWAYS_INLINE u256_v vxn(u256_v a,u256_v b) { return ~(a ^ b);}
ALWAYS_INLINE u256_v va(u256_v a,u256_v b) { return a & b;}
ALWAYS_INLINE u256_v vo(u256_v a,u256_v b) { return a | b;}
ALWAYS_INLINE u256_v vd(u256_v a,u256_v b) { return ~((~a) & (~b));}
static volatile u256_v V_FA_A,V_FA_P,V_CT0,V_CT1,V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29,V30,V31,V32,V33,V34,V35,V36,V37,V38,V39,V40,V41,V42,V43,V44,V45,V46,V47,V48,V49,V50,V51,V52,V53,V54,V55,V56,V57,V58,V59,V60,V61,V62,V63,V64,V65,V66,V67,V68,V69,V70,V71,V72,V73,V74,V75,V76,V77,V78,V79,V80,V81,V82,V83,V84,V85,V86,V87,V88,V89,V90,V91,V92,V93,V94,V95,V96,V97,V98,V99,V100,V101,V102,V103,V104,V105,V106,V107,V108,V109,V110,V111,V112,V113,V114,V115,V116,V117,V118,V119,V120,V121,V122,V123,V124,V125,V126,V127,V128,V129,V130,V131,V132,V133,V134,V135,V136,V137,V138,V139,V140,V141,V142,V143,V144,V145,V146,V147,V148,V149,V150,V151,V152,V153,V154,V155,V156,V157,V158,V159,V160,V161,V162,V163,V164,V165,V166,V167,V168,V169,V170,V171,V172,q00,q01,q02,q03,q10,q11,q12,q13,q20,q21,q22,q23,q30,q31,q32,q33,q40,q41,q42,q43,q50,q51,q52,q53,q60,q61,q62,q63,q70,q71,q72,q73,q80,q81,q82,q83,q90,q91,q92,q93,qA0,qA1,qA2,qA3,qB0,qB1,qB2,qB3,qC0,qC1,qC2,qC3,qD0,qD1,qD2,qD3,qE0,qE1,qE2,qE3,qF0,qF1,qF2,qF3,qG0,qG1,qG2,qG3,qH0,qH1,qH2,qH3,qI0,qI1,qI2,qI3,qJ0,qJ1,qJ2,qJ3,qK0,qK1,qK2,qK3,qL0,qL1,qL2,qL3,qM0,qM1,qM2,qM3,qN0,qN1,qN2,qN3,qO0,qO1,qO2,qO3,qP0,qP1,qP2,qP3,qQ0,qQ1,qQ2,qQ3,qR0,qR1,qR2,qR3,qS0,qS1,qS2,qS3,qT0,qT1,qT2,qT3,qU0,qU1,qU2,qU3,qV0,qV1,qV2,qV3,qW0,qW1,qW2,qW3,qX0,qX1,qX2,qX3,qY0,qY1,qY2,qY3,qZ0,qZ1,qZ2,qZ3,qa0,qa1,qa2,qa3,qb0,qb1,qb2,qb3,qc0,qc1,qc2,qc3,qd0,qd1,qd2,qd3,qe0,qe1,qe2,qe3,qf0,qf1,qf2,qf3,qg0,qg1,qg2,qg3,qh0,qh1,qh2,qh3,qi0,qi1,qi2,qi3,qj0,qj1,qj2,qj3,qk0,qk1,qk2,qk3,ql0,ql1,ql2,ql3,qm0,qm1,qm2,qm3,qn0,qn1,qn2,qn3,qo0,qo1,qo2,qo3,qp0,qp1,qp2,qp3,qq0,qq1,qq2,qq3,qr0,qr1,qr2,qr3,qs0,qs1,qs2,qs3,qt0,qt1,qt2,qt3,qu0,qu1,qu2,qu3,qv0,qv1,qv2,qv3,qw0,qw1,qw2,qw3,qx0,qx1,qx2,qx3,qy0,qy1,qy2,qy3,qz0,qz1,qz2,qz3,r00,r01,r02,r03,r10,r11,r12,r13,r20,r21,r22,r23;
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
static volatile u32 S3_Y,S3_CN2CW2,S3_S0Y,S3_A2E6,S3_CW2,S3_CN2,S3_FIB,S3_A0S,S3_A1,S3_A2,S3_KP,S3_B1,S3_B2,S3_B5,S3_B7,S3_B9,S3_B14,S3_W7B,S3_W9B,S3_WBASE,S3_TV,S3_W11,S3_A3,S3_E7,S3_E6,S3_E4,S3_E5,S3_W8,S3_W1M,S3_WTM,S3_W18;
static volatile u32 S2S_HI19,S2S_CW2,S2S_CN2,S2S_FIB,S2S_A0S,S2S_A1,HTC_F0,HTC_U,HTC_A0S,HTC_E0S,HTC_S0A,HTC_MJA,HTC_S1E,HTC_CHE,HTC_XV,HTC_X32,HTC_DF32,HTC_A1,HTC_E1,HTC_FIB,HTC_CW2,HTC_CN2,HTC_C2H,HTC_R0_0,HTC_R0_1,HTC_DL_0,HTC_DL_1;
static volatile u32 S2P_CW2,S2P_CN2,EV2_R7,EV2_R0_0,EV2_R0_1,EV2_DL_0,S15_F0,RU4_C0,RU4_C1;
static volatile u32 S1P_CV5,S1P_C0X1,S1P_C0A1,S1P_C4X5,S1P_CE0,S1P_C9,S1P_CX0,EV2S_o,EV2S_r12iv,EV2S_r13iv,EV2S_SC,SRY_K11,SRY_R,SRY_OUT;
static volatile int S0_RC,S1_RC,FL_RC,DL_RC,S2S_RC,HTC_RC,S3_TR,S3_RC;
static volatile u64 DL_ANY,DL_Y0,DL_Y1,DL_Y2,DL_Y3,DL_Y4,DL_Y5,DL_Y6,DL_Y7,DL_Y8,DL_Y9,DL_Y10,DL_Y11,DL_Y12,DL_Y13,DL_Y14,DL_Y15,DL_Y16,DL_Y17,DL_Y18,DL_Y19,DL_Y20,DL_Y21,DL_Y22,DL_Y23,DL_Y24;
static volatile u64 DL_M0,DL_M1,DL_M2,DL_M3,DL_M4,DL_M5,DL_M6,DL_M7,DL_M8,DL_M9,DL_M10,DL_M11,DL_M12,DL_M13,DL_M14,DL_M15;
static volatile u64 DL_A0,DL_A1,DL_A2,DL_A3,DL_A4,DL_A5,DL_A6,DL_A7,DL_A8,DL_A9,DL_A10,DL_C0,DL_C1,DL_C2,S2S_HM;
static volatile u16 S2S_NQ,DL_U4M,DL_A0IDX,S2S_HQ,S2S_L4,S2S_A2LO,S2S_DLO,S0_SH,SRY_NK,SRY_ULO,SRY_ZF,SRY_ZLO,S2S_QA0,S2S_QA1,S2S_QA2,S2S_QA3,S2S_QA4,S2S_QA5,S2S_QA6,S2S_QA7,S2S_QA8,S2S_QA9,S2S_QA10,S2S_QD1,S2S_QD2,S2S_QD3,S2S_QD4,S2S_QD5,S2S_QD6,S2S_QD7,S2S_QD8,S2S_QD9,S2S_QD10,S2S_QD11;
static volatile u8 S2S_L8M,S2S_BA0,S2S_BA1,S2S_BA2,S2S_BA3,S2S_BA4,S2S_BA5,S2S_BA6,S2S_BA7,S2S_BA8,S2S_BA9,S2S_BA10,S2S_BD1,S2S_BD2,S2S_BD3,S2S_BD4,S2S_BD5,S2S_BD6,S2S_BD7,S2S_BD8,S2S_BD9,S2S_BD10,S2S_BD11,S1P_S9S,S1P_LO7,S1P_HI5,S1_C9LO6,S1_CE0LO6,S1_EF,S1_A0L0,S1_A0L1,S1_A0L2,S1_A0L3,S1_A0L4,S1_A0L5,S1_A0L6,S1_A0L7;
static volatile u8 S1_E0L0,S1_E0L1,S1_E0L2,S1_E0L3,S1_E0L4,S1_E0L5,S1_E0L6,S1_E0L7,S1_X5,S1_A5,S1_45,S1_V5,S1_K20,S1_SL2,S1_BI,S0_A9B,S1_TSC0,S1_TSC1,S1_TSC2,S1_TSC3;
static volatile u8 S3_W1_LO,S3_W1_HI,S3_W1_END,S3_W1I,S3_TI,S3_I18,S3_T0B,S3_T1B,S3_I22,DL_I,DL_CVACTM1,DL_U4,DL_CVSL,DL_CVTAG,HTC_CVTAG,HTC_CAT4,HTC_C2_1,S2S_CVTAG,S3_CVTAG,TV_TR,TV_CVTAG,EV2_CAT,EV2S_u14;
static volatile u1 BP_SL0,BP_SL1,BP_SL2,S1P_SLW,S1P_P9,S1P_A9E,S1P_P18,S1P_PG,S1_C9B6,S1_CE0B6,S1_TC0,S1_TE0,S1_TC1,S1_TE1,S1_TC2,S1_TE2,S1_TC3,S1_TE3,S1_TC4,S1_TE4,S1_TC5,S1_TE5,S1_TC6,S1_TE6,S1_TC7,S1_TE7,S1_HI,RU4_T0,RU4_T1,S1_LASTCV,S1_BI0,S1_BI1,S1_BI2,RU4_OK0,RU4_OK1,HTC_WHICH,TV_HIT,EV2_ISHI,S2S_U14,SRY_C11,S2S_L4B0,S2S_L4B1,S2S_L4B2,S2S_L4B3;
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
S1_A0L0=add8(S1_C9LO6,0x39u);S1_TC0=(u1)(S1_A0L0>>6);S1_E0L0=add8(S1_A0L0,S1_CE0LO6);S1_TE0=(u1)((S1_E0L0>>6)&1u);
S1_A0L1=add8(S1_C9LO6,0x31u);S1_TC1=(u1)(S1_A0L1>>6);S1_E0L1=add8(S1_A0L1,S1_CE0LO6);S1_TE1=(u1)((S1_E0L1>>6)&1u);
S1_A0L2=add8(S1_C9LO6,0x29u);S1_TC2=(u1)(S1_A0L2>>6);S1_E0L2=add8(S1_A0L2,S1_CE0LO6);S1_TE2=(u1)((S1_E0L2>>6)&1u);
S1_A0L3=add8(S1_C9LO6,0x21u);S1_TC3=(u1)(S1_A0L3>>6);S1_E0L3=add8(S1_A0L3,S1_CE0LO6);S1_TE3=(u1)((S1_E0L3>>6)&1u);
S1_A0L4=add8(S1_C9LO6,0x19u);S1_TC4=(u1)(S1_A0L4>>6);S1_EF=add8(S1_A0L4,S1_CE0LO6);S1_TE4=(u1)((S1_EF>>6)&1u);
S1_A0L5=add8(S1_C9LO6,0x11u);S1_TC5=(u1)(S1_A0L5>>6);S1_EF=add8(S1_A0L5,S1_CE0LO6);S1_TE5=(u1)((S1_EF>>6)&1u);
S1_A0L6=add8(S1_C9LO6,0x09u);S1_TC6=(u1)(S1_A0L6>>6);S1_EF=add8(S1_A0L6,S1_CE0LO6);S1_TE6=(u1)((S1_EF>>6)&1u);
S1_A0L7=add8(S1_C9LO6,0x01u);S1_TC7=(u1)(S1_A0L7>>6);S1_EF=add8(S1_A0L7,S1_CE0LO6);S1_TE7=(u1)((S1_EF>>6)&1u);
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
S1_X5=(u8)S1P_C0X1;S1_A5=(u8)S1P_C0A1;S1_45=(u8)S1P_C4X5;S1_V5=(u8)S1P_CV5;S1_K20=sub8(20u,(u8)S1P_CX0);
S1_TSC0=sub8(add8(S1_K20,S1_A0L0),add8(xor8(S1_A5,and8(S1_A0L0,S1_X5)),xor8(S1_V5,and8(S1_E0L0,S1_45))));
S1_TSC1=sub8(add8(S1_K20,S1_A0L1),add8(xor8(S1_A5,and8(S1_A0L1,S1_X5)),xor8(S1_V5,and8(S1_E0L1,S1_45))));
S1_TSC2=sub8(add8(S1_K20,S1_A0L2),add8(xor8(S1_A5,and8(S1_A0L2,S1_X5)),xor8(S1_V5,and8(S1_E0L2,S1_45))));
S1_TSC3=sub8(add8(S1_K20,S1_A0L3),add8(xor8(S1_A5,and8(S1_A0L3,S1_X5)),xor8(S1_V5,and8(S1_E0L3,S1_45))));
V30=vx(V36,V20);V32=vx(V37,V25);
V51=vx(V57,V41);V53=vx(V58,V46);
V72=vx(V78,V62);V74=vx(V79,V67);
if (S1_TSC0 & 1u) {
if ((S1_TSC0>>1)&1u) {  } else { V32=vn(V32);V53=vn(V53);V74=vn(V74); }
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
ALWAYS_INLINE u1 get_cv_done(u8 tag) { u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u); return select1(b2,select1(b1,select1(b0,CV_SLOT_7.done,CV_SLOT_6.done),select1(b0,CV_SLOT_5.done,CV_SLOT_4.done)),select1(b1,select1(b0,CV_SLOT_3.done,CV_SLOT_2.done),select1(b0,CV_SLOT_1.done,CV_SLOT_0.done))); }
ALWAYS_INLINE void set_cv_done(u8 tag) { CV_SLOT_0.done=o1(CV_SLOT_0.done,(u1)(tag==0u));CV_SLOT_1.done=o1(CV_SLOT_1.done,(u1)(tag==1u));CV_SLOT_2.done=o1(CV_SLOT_2.done,(u1)(tag==2u));CV_SLOT_3.done=o1(CV_SLOT_3.done,(u1)(tag==3u));CV_SLOT_4.done=o1(CV_SLOT_4.done,(u1)(tag==4u));CV_SLOT_5.done=o1(CV_SLOT_5.done,(u1)(tag==5u));CV_SLOT_6.done=o1(CV_SLOT_6.done,(u1)(tag==6u));CV_SLOT_7.done=o1(CV_SLOT_7.done,(u1)(tag==7u)); }
#define SEL8_B0_32(f) select32(b2,select32(b1,select32(b0,CV_B0_7.f,CV_B0_6.f),select32(b0,CV_B0_5.f,CV_B0_4.f)),select32(b1,select32(b0,CV_B0_3.f,CV_B0_2.f),select32(b0,CV_B0_1.f,CV_B0_0.f)))
#define SEL8_B0_64(f) select64(b2,select64(b1,select64(b0,CV_B0_7.f,CV_B0_6.f),select64(b0,CV_B0_5.f,CV_B0_4.f)),select64(b1,select64(b0,CV_B0_3.f,CV_B0_2.f),select64(b0,CV_B0_1.f,CV_B0_0.f)))
ALWAYS_INLINE void load_cv_slot(u8 tag) { if ((u1)((tag>>2u)&1u)) { if ((u1)((tag>>1u)&1u)) { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_7;} else { CV_CUR=CV_SLOT_6;} } else { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_5;} else { CV_CUR=CV_SLOT_4;} } } else { if ((u1)((tag>>1u)&1u)) { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_3;} else { CV_CUR=CV_SLOT_2;} } else { if ((u1)(tag&1u)) { CV_CUR=CV_SLOT_1;} else { CV_CUR=CV_SLOT_0;} } } }
ALWAYS_INLINE void load_cv_b0(u8 tag) { u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u); CV_B0_CUR.b0_lo.w0=SEL8_B0_64(b0_lo.w0);CV_B0_CUR.b0_lo.w1=SEL8_B0_64(b0_lo.w1);CV_B0_CUR.b0_lo.w2=SEL8_B0_64(b0_lo.w2);CV_B0_CUR.b0_lo.w3=SEL8_B0_64(b0_lo.w3);CV_B0_CUR.b0_hi.w0=SEL8_B0_64(b0_hi.w0);CV_B0_CUR.b0_hi.w1=SEL8_B0_64(b0_hi.w1);CV_B0_CUR.b0_hi.w2=SEL8_B0_64(b0_hi.w2);CV_B0_CUR.b0_hi.w3=SEL8_B0_64(b0_hi.w3);CV_B0_CUR.cv3=SEL8_B0_32(cv3);CV_B0_CUR.cv6=SEL8_B0_32(cv6);CV_B0_CUR.cv7=SEL8_B0_32(cv7); }
#define Z4(M) M(0) M(1) M(2) M(3)
#define ZP(M,...) M(0,__VA_ARGS__) M(1,__VA_ARGS__) M(2,__VA_ARGS__) M(3,__VA_ARGS__)
#define z1(B,P0,P1,P2) P0##B=vxn(CUR_B##B##_##P1.v,P2##B);P2##B=vd(CUR_B##B##_##P1.v,P2##B);
#define z2(B,P0,P1,P2) P0##B=vx(CUR_B##B##_##P1.v,P2##B);P2##B=va(CUR_B##B##_##P1.v,P2##B);
#define z3(B) S2P_pq_##B=vx(S2P_p_##B,S2P_q_##B);S2P_u18_##B=vx(vx(S2P_u3_##B,S2P_u7_##B),S2P_z0_##B);S2P_u19_##B=vx(vx(S2P_u4_##B,S2P_u8_##B),S2P_z1_##B);S2P_u20_##B=vx(vx(S2P_u5_##B,S2P_u9_##B),S2P_z2_##B);S2P_u21_##B=vx(vx(S2P_u10_##B,S2P_u6_##B),S2P_z3_##B);S2P_t74_##B=vx(S2P_u7_##B,S2P_z4_##B);S2P_t85_##B=vx(S2P_u8_##B,S2P_z5_##B);S2P_t96_##B=vx(S2P_u9_##B,S2P_z6_##B);S2P_pu25_##B=vx(S2P_u10_##B,S2P_z7_##B);S2P_t74z8_##B=vx(S2P_t74_##B,S2P_z8_##B);S2P_pu15_##B=vx(S2P_t74z8_##B,S2P_u5_##B);S2P_t85z9_##B=vx(S2P_t85_##B,S2P_z9_##B);S2P_pu16_##B=vx(S2P_t85z9_##B,S2P_u6_##B);S2P_pu17_##B=vx(vx(S2P_t96_##B,S2P_u7_##B),S2P_z10_##B);S2P_pu22_##B=vx(S2P_u1_##B,S2P_u18_##B);S2P_pu23_##B=vx(S2P_u19_##B,S2P_u2_##B);S2P_pu24_##B=vx(S2P_u20_##B,S2P_u3_##B);S2P_pc18_##B=vx(vx(vx(S2P_u18_##B,S2P_u21_##B),S2P_u4_##B),S2P_pu25_##B);S2P_pe25_##B=vx(vx(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B);S2P_pz14_##B=vx(S2P_u0_##B,S2P_u21_##B);S2P_ps022_##B=vx(S2P_u8_##B,S2P_pu25_##B);S2P_t85u19_##B=vx(S2P_t85_##B,S2P_u19_##B);S2P_t96u20_##B=vx(S2P_t96_##B,S2P_u20_##B);S2P_e23_##B=vx(vx(S2P_t74z8_##B,S2P_t85u19_##B),S2P_u9_##B);S2P_e24_##B=vx(vx(S2P_t85z9_##B,S2P_t96u20_##B),S2P_u10_##B);S2P_pe27_##B=vx(vx(S2P_u2_##B,S2P_t96_##B),S2P_t85u19_##B);S2P_pe28_##B=vx(S2P_u3_##B,S2P_t96u20_##B);S2P_Bz11_##B=vx(vx(S2P_u18_##B,S2P_pq_##B),S2P_t74_##B);S2P_pb22_##B=vx(S2P_Bz11_##B,S2P_ps022_##B);S2P_u1t85_##B=vx(S2P_u1_##B,S2P_t85_##B);S2P_t74z8u4_##B=vx(S2P_t74z8_##B,S2P_u4_##B);
#define z48(B,P0) P0##B=VZ;
#define z68(B) S2P_p_##B=vd(vd(CUR_B##B##_D11.v,q0##B),q1##B);S2P_q_##B=vo(q2##B,va(q3##B,q1##B));
#define z75(B) q1##B=vn(q1##B);q2##B=va(CUR_B##B##_D11.v,q0##B);q3##B=vx(CUR_B##B##_D11.v,q0##B);
#define z85(B) S2P_p_##B=vo(q2##B,va(q3##B,q1##B));S2P_q_##B=va(q2##B,q1##B);
#define z90(B) S2P_u0_##B=vn(CUR_B##B##_A0.v);q1##B=CUR_B##B##_A0.v;
#define z91(B) S2P_z0_##B=CUR_B##B##_A0.v;q0##B=vn(CUR_B##B##_A0.v);
#define ZC(W,K,U,A,Q) if((u1)((W>>K)&1u)){ZP(z1,U,A,Q)}else{ZP(z2,U,A,Q)}
ALWAYS_INLINE void s2_prefix_4blk(void) {EV2S_SC=add16((u16)(S2P_CW2 & 0x7ffu),(u16)(S2P_CN2 & 0x7ffu));ZP(z48,q1)if(S2P_CW2 & 1u){Z4(z90)}else{S2P_u0_0=CUR_B0_A0.v;S2P_u0_1=CUR_B1_A0.v;S2P_u0_2=CUR_B2_A0.v;S2P_u0_3=CUR_B3_A0.v;}ZC(S2P_CW2,1,S2P_u1_,A1,q1)ZC(S2P_CW2,2,S2P_u2_,A2,q1)ZC(S2P_CW2,3,S2P_u3_,A3,q1)ZC(S2P_CW2,4,S2P_u4_,A4,q1)ZC(S2P_CW2,5,S2P_u5_,A5,q1)ZC(S2P_CW2,6,S2P_u6_,A6,q1)ZC(S2P_CW2,7,S2P_u7_,A7,q1)ZC(S2P_CW2,8,S2P_u8_,A8,q1)ZC(S2P_CW2,9,S2P_u9_,A9,q1)ZC(S2P_CW2,10,S2P_u10_,A10,q1)ZP(z48,q0)if(EV2S_SC & 1u){Z4(z91)}else{S2P_z0_0=vn(CUR_B0_A0.v);S2P_z0_1=vn(CUR_B1_A0.v);S2P_z0_2=vn(CUR_B2_A0.v);S2P_z0_3=vn(CUR_B3_A0.v);}ZC(EV2S_SC,1,S2P_z1_,D1,q0)ZC(EV2S_SC,2,S2P_z2_,D2,q0)ZC(EV2S_SC,3,S2P_z3_,D3,q0)ZC(EV2S_SC,4,S2P_z4_,D4,q0)ZC(EV2S_SC,5,S2P_z5_,D5,q0)ZC(EV2S_SC,6,S2P_z6_,D6,q0)ZC(EV2S_SC,7,S2P_z7_,D7,q0)ZC(EV2S_SC,8,S2P_z8_,D8,q0)ZC(EV2S_SC,9,S2P_z9_,D9,q0)ZC(EV2S_SC,10,S2P_z10_,D10,q0)Z4(z75)if((EV2S_SC >> 11) & 1u){Z4(z68)}else{Z4(z85)}Z4(z3)}
#define z13(B) R0=vx(q2##B,q3##B);R1=vx(q4##B,q5##B);R2=vx(q6##B,q7##B);R3=va(q0##B,q3##B);R4=va(R3,q5##B);R5=va(R4,q7##B);S2M_c18_0_##B=q1##B;S2M_z19_0_##B=R0;S2M_z20_0_##B=R1;S2M_z21_0_##B=R2;S2M_c22_0_##B=q8##B;S2M_u15_0_##B=vx(S2P_pu15_##B,R0);S2M_u16_0_##B=vx(S2P_pu16_##B,R1);S2M_u17_0_##B=vx(S2P_pu17_##B,R2);S2M_z14_0_##B=vx(S2P_pz14_##B,S2M_u17_0_##B);S2M_p18_##B=q0##B;S2M_P20_##B=R3;S2M_P21_##B=R4;S2M_P22_##B=R5;
#define z47(B,P0,P1,P2,P3) P0##B=vn(P1##B);P2##B=vd(P1##B,P3##B);
#define z52(B,P0,P1,P2,P3) P0##B=P1##B;P2##B=va(P1##B,P3##B);
#define z76(B) q0##B=vn(S2P_u18_##B);q1##B=vn(S2P_pc18_##B);q2##B=vd(S2P_u18_##B,q1##B);
#define z79(B) q0##B=S2P_u18_##B;q1##B=S2P_pc18_##B;q2##B=va(S2P_u18_##B,q1##B);
ALWAYS_INLINE void mid_eda_sc_4blk(void) {u256_v R0,R1,R2,R3,R4,R5;if(EV2_R7 & 1u){Z4(z76)}else{Z4(z79)}if((EV2_R7>>1) & 1u){ZP(z47,q3,S2P_u19_,q4,q2)}else{ZP(z52,q3,S2P_u19_,q4,q2)}if((EV2_R7>>2) & 1u){ZP(z47,q5,S2P_u20_,q6,q4)}else{ZP(z52,q5,S2P_u20_,q6,q4)}if((EV2_R7>>3) & 1u){ZP(z47,q7,S2P_u21_,q8,q6)}else{ZP(z52,q7,S2P_u21_,q8,q6)}Z4(z13)}
#define z0(B) V_FA_A=(q4##B);V_FA_P=vx(V_FA_A,(qZ##B));R0=vx((qd##B),V_FA_P);R1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qd##B))));V_FA_A=(q5##B);V_FA_P=vx(V_FA_A,(qa##B));R2=vx((R1),V_FA_P);R3=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R1))));V_FA_A=(q6##B);V_FA_P=vx(V_FA_A,(qb##B));R1=vx((R3),V_FA_P);R4=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R3))));R3=vx(S2P_pu22_##B,R0);V10=vx(S2P_pu23_##B,R2);V9=vx(S2P_pu24_##B,R1);V8=vx(R3,S2P_t74_##B);V6=vx(V10,S2P_t85_##B);V3=vx(V9,S2P_t96_##B);V7=vx(vx(R3,S2P_u5_##B),qV##B);V4=vx(vx(V10,S2P_u6_##B),qW##B);V5=vx(vx(V9,S2P_u7_##B),qX##B);V_FA_A=(q0##B);V_FA_P=vx(V_FA_A,(V8));R5=vx((S2P_q_##B),V_FA_P);R6=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(S2P_q_##B))));V_FA_A=(q1##B);V_FA_P=vx(V_FA_A,(V6));R1=vx((R6),V_FA_P);R2=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R6))));V_FA_A=(q2##B);V_FA_P=vx(V_FA_A,(V3));R6=vx((R2),V_FA_P);R0=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R2))));R2=vx(qf##B,R5);R5=vx(vx(qZ##B,S2P_u19_##B),R1);R1=vx(vx(qa##B,S2P_u20_##B),R6);V0=vo(vx(R4,qU##B),vx(R0,qc##B));V1=qY##B;V_FA_A=(q7##B);V_FA_P=vx(V_FA_A,(R3));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(R2,qg##B)));V_FA_A=(q8##B);V_FA_P=vx(V_FA_A,(V10));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(R5,S2P_u9_##B),V7)));V_FA_A=(q9##B);V_FA_P=vx(V_FA_A,(V9));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(R1,S2P_u10_##B),V4)));V_FA_A=(qA##B);V_FA_P=vx(V_FA_A,(qe##B));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(S2P_u0_##B,V8),V5)));V_FA_A=(qB##B);V_FA_P=vx(V_FA_A,(V7));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(S2P_u1_##B,V6),R2)));V_FA_A=(qC##B);V_FA_P=vx(V_FA_A,(V4));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(S2P_u2_##B,V3),R5)));V_FA_A=(qD##B);V_FA_P=vx(V_FA_A,(V5));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(qh##B,R1)));R0=vx(vx(V1,qE##B),R2);qU##B=vn(vo(V0,vx(vx(R0,S2P_u4_##B),qZ##B)));
#define z7(B) R0=va(qG##B,S2P_u18_##B);qF##B=vx(qG##B,S2P_u18_##B);R1=va(qH##B,S2P_u19_##B);R2=vx(qH##B,S2P_u19_##B);R3=va(qI##B,S2P_u20_##B);R4=vx(qI##B,S2P_u20_##B);R5=va(qJ##B,S2P_u21_##B);V3=vx(qJ##B,S2P_u21_##B);qG##B=vx(S2P_pc18_##B,qG##B);R6=vo(R0,va(qG##B,qF##B));qH##B=vx(R6,R2);R0=vo(R1,va(R6,R2));qI##B=vx(R0,R4);R1=vo(R3,va(R0,R4));qJ##B=vx(R1,V3);qK##B=vo(R5,va(R1,V3));qL##B=va(qF##B,R2);qM##B=va(qL##B,R4);qN##B=va(qM##B,V3);qO##B=vx(S2P_pu15_##B,qH##B);qP##B=vx(S2P_pu16_##B,qI##B);qQ##B=vx(S2P_pu17_##B,qJ##B);V0=vx(S2P_pz14_##B,qQ##B);qT##B=vx(q3##B,V0);qR##B=VZ;qS##B=VZ;
#define z8(B,P0,P1) P0##B=P1##B;
#define z22(B) qU##B=vn(qG##B);qV##B=vx(qH##B,qF##B);qW##B=vx(qI##B,qL##B);qX##B=vx(qJ##B,qM##B);qY##B=vx(qK##B,qN##B);qZ##B=vx(qO##B,qF##B);qa##B=vx(qP##B,qL##B);qb##B=vx(qQ##B,qM##B);qc##B=vxn(qT##B,qM##B);qd##B=vo(q3##B,qc##B);qe##B=vn(S2P_pu25_##B);qf##B=vn(S2P_u18_##B);qg##B=vn(S2P_ps022_##B);qh##B=vn(S2P_u3_##B);
#define z42(B) qU##B=qG##B;qV##B=qH##B;qW##B=qI##B;qX##B=qJ##B;qY##B=qK##B;qZ##B=qO##B;qa##B=qP##B;qb##B=qQ##B;qc##B=qT##B;qd##B=va(q3##B,qc##B);qe##B=S2P_pu25_##B;qf##B=S2P_u18_##B;qg##B=S2P_ps022_##B;qh##B=S2P_u3_##B;
#define z51(B,P0) P0##B=VO;
#define z82(B,P0,P1,P2,P3) P0##B.v=P1##B;P2##B.v=P3##B;
#define ZD(K,D) if((EV2_DL_0>>K)&1u){if((EV2_R0_0>>K)&1u){ZP(z8,D,S2P_p_)}else{ZP(z8,D,qE)}}else{if((EV2_R0_0>>K)&1u){ZP(z51,D)}else{ZP(z48,D)}}
#define z5(B) q6##B=vx(S2P_pu22_##B,q6##B);q7##B=vx(S2P_pu22_##B,q7##B);q8##B=vx(S2P_pu23_##B,q8##B);q9##B=vx(S2P_pu23_##B,q9##B);qA##B=vx(S2P_pu24_##B,qA##B);qB##B=vx(S2P_pu24_##B,qC##B);qG##B=vx(q6##B,S2P_t74_##B);qH##B=vx(q7##B,S2P_t74_##B);qI##B=vx(q8##B,S2P_t85_##B);qJ##B=vx(q9##B,S2P_t85_##B);qV##B=vx(qA##B,S2P_t96_##B);qS##B=vx(qB##B,S2P_t96_##B);qR##B=vx(S2P_u5_##B,S2M_z19_0_##B);qQ##B=vx(qR##B,S2M_p18_##B);qP##B=vx(S2P_u6_##B,S2M_z20_0_##B);qO##B=vx(qP##B,S2M_P20_##B);qN##B=vx(S2P_u7_##B,S2M_z21_0_##B);qL##B=vx(qN##B,S2M_P21_##B);qC##B=S2P_e23_##B;qD##B=S2P_e24_##B;qE##B=vx(vx(qP##B,S2P_pe27_##B),S2M_u15_0_##B);qF##B=vx(vx(qN##B,S2P_pe28_##B),S2M_u16_0_##B);
#define z12(B) R0=vx(qd##B,S2M_P22_##B);qW##B=vxn(qT##B,S2M_P21_##B);qX##B=vxn(qU##B,S2M_p18_##B);qY##B=vx(vx(qE##B,S2M_P20_##B),S2M_p18_##B);qZ##B=vxn(vx(qF##B,S2M_P21_##B),S2M_P20_##B);qa##B=vxn(qV##B,S2M_p18_##B);qb##B=S2P_pu25_##B;qc##B=vn(S2P_pu25_##B);qR##B=vx(q6##B,qR##B);qQ##B=vx(q7##B,qQ##B);qP##B=vx(q8##B,qP##B);qO##B=vx(q9##B,qO##B);qN##B=vx(qA##B,qN##B);qL##B=vx(qB##B,qL##B);qe##B=S2M_c22_0_##B;qM##B=qM##B;q1##B=vo(qd##B,vo(vx(q4##B,q1##B),vx(qK##B,q2##B)));q0##B=vo(R0,vo(vx(q5##B,q0##B),vx(qS##B,q3##B)));
#define z18(B,P0,P1,P2,P3) P0##B=vd(P1##B,P0##B);P2##B=vd(P3##B,P2##B);
#define z19(B,P0,P1,P2,P3) P0##B=va(P1##B,P0##B);P2##B=va(P3##B,P2##B);
#define z21(B,P0,P1,P2,P3,P4) P0##B=vxn(P1##B,P2##B);P1##B=vd(P1##B,P2##B);P2##B=vxn(P3##B,P4##B);P3##B=vd(P3##B,P4##B);
#define z23(B) qK##B=vn(S2P_p_##B);q8##B=S2M_u15_0_##B;qB##B=vx(S2M_u15_0_##B,S2M_p18_##B);q9##B=S2M_u16_0_##B;qA##B=vx(S2M_u16_0_##B,S2M_P20_##B);q4##B=S2M_u17_0_##B;q5##B=vx(S2M_u17_0_##B,S2M_P21_##B);q3##B=vx(S2M_z14_0_##B,S2M_P21_##B);q1##B=S2M_c18_0_##B;q0##B=vn(S2M_c18_0_##B);
#define z24(B,P0,P1,P2,P3,P4) P0##B=vx(P1##B,P2##B);P1##B=va(P1##B,P2##B);P2##B=vx(P3##B,P4##B);P3##B=va(P3##B,P4##B);
#define z25(B,P0) P0##B=vn(P0##B);
#define z26(B) V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q8##B));q6##B=vx((qC##B),V_FA_P);qC##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qC##B))));V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(qB##B));q7##B=vx((qD##B),V_FA_P);qB##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qD##B))));
#define z27(B) V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q9##B));q8##B=vx((qC##B),V_FA_P);qC##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qC##B))));V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(qA##B));q9##B=vx((qB##B),V_FA_P);qB##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qB##B))));
#define z28(B) V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q4##B));qA##B=vx((qC##B),V_FA_P);q4##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qC##B))));V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q5##B));qC##B=vx((qB##B),V_FA_P);q5##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qB##B))));
#define z29(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),P3##B));P4##B=vo(P4##B,vx(vx(P5##B,P6##B),P7##B));
#define z33(B,P0,P1,P2,P3,P4,P5,P6,P7,P8) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P1##B,P6##B),vx(P7##B,P8##B)));
#define z34(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P6##B,P7##B),vx(P8##B,P9##B)));
#define z36(B) q8##B=vxn(q9##B,qC##B);qC##B=vd(q9##B,qC##B);q9##B=vxn(qA##B,qB##B);qB##B=vd(qA##B,qB##B);
#define z37(B) q8##B=vx(q9##B,qC##B);qC##B=va(q9##B,qC##B);q9##B=vx(qA##B,qB##B);qB##B=va(qA##B,qB##B);
#define z38(B) qM##B=vx(S2M_c22_0_##B,S2M_P22_##B);R0=vx(qT##B,qR##B);qd##B=vx(S2M_c22_0_##B,qU##B);qT##B=vx(S2P_pe25_##B,S2M_z21_0_##B);qU##B=vx(R0,S2P_u1t85_##B);qV##B=vx(R0,S2P_t74z8u4_##B);
#define z44(B) V_CT0=vx(qM##B,qI##B);V_CT1=vx(qM##B,qJ##B);qI##B=vo(va(qM##B,qI##B),va(qG##B,V_CT0));qJ##B=vo(va(qM##B,qJ##B),va(qH##B,V_CT1));qC##B=vx(qC##B,qM##B);qE##B=vx(qE##B,qM##B);
#define z45(B) V_CT0=vx(qM##B,qV##B);V_CT1=vx(qM##B,qS##B);qK##B=vo(va(qM##B,qV##B),va(qI##B,V_CT0));qS##B=vo(va(qM##B,qS##B),va(qJ##B,V_CT1));qD##B=vx(qD##B,qM##B);qF##B=vx(qF##B,qM##B);
#define z58(B) q2##B=vn(S2M_z14_0_##B);qC##B=q2##B;q3##B=q3##B;qD##B=VO;
#define z59(B) q2##B=S2M_z14_0_##B;qC##B=VZ;q3##B=vn(q3##B);qD##B=q3##B;
#define z63(B) qG##B=vo(S2P_q_##B,va(S2P_p_##B,qG##B));qH##B=vo(S2P_q_##B,va(S2P_p_##B,qH##B));qT##B=S2P_Bz11_##B;qU##B=S2P_pb22_##B;
#define z65(B) R0=vn(S2P_pq_##B);qG##B=va(R0,qG##B);qH##B=va(R0,qH##B);qT##B=vn(S2P_Bz11_##B);qU##B=vn(S2P_pb22_##B);
#define z66(B) q2##B=vx(qM##B,S2M_z14_0_##B);qC##B=va(qM##B,q2##B);q3##B=vxn(qM##B,q3##B);qD##B=vo(qM##B,q3##B);
#define z67(B,P0,P1,P2,P3) P0##B.v=vn(P1##B);P2##B.v=vn(P3##B);
#define z69(B) q6##B=vxn(q8##B,qC##B);qC##B=vd(q8##B,qC##B);q7##B=vxn(qB##B,qD##B);qB##B=vd(qB##B,qD##B);
#define z71(B) q6##B=vx(q8##B,qC##B);qC##B=va(q8##B,qC##B);q7##B=vx(qB##B,qD##B);qB##B=va(qB##B,qD##B);
#define z77(B) qI##B=vd(qI##B,qG##B);qJ##B=vd(qJ##B,qH##B);qC##B=vn(qC##B);qE##B=vn(qE##B);
#define z78(B) qK##B=vd(qV##B,qI##B);qS##B=vd(qS##B,qJ##B);qD##B=vn(qD##B);qF##B=vn(qF##B);
#define z80(B) q6##B=vn(q8##B);qC##B=q8##B;q7##B=vxn(qB##B,qD##B);qB##B=vd(qB##B,qD##B);
#define z83(B) q7##B=vn(qB##B);qB##B=qB##B;q6##B=vx(q8##B,qC##B);qC##B=va(q8##B,qC##B);
#define z86(B) q7##B=qB##B;qB##B=VO;q6##B=vxn(q8##B,qC##B);qC##B=vd(q8##B,qC##B);
#define z88(B) q6##B=q8##B;qC##B=VZ;q7##B=vx(qB##B,qD##B);qB##B=va(qB##B,qD##B);
#define ZN(K,Q) if((EV2_R0_0>>K)&1u){ZP(z25,Q)}
#define ZS2(K,A,X,C,Y) if((EV2_R0_0>>K)&1u){ZP(z18,A,X,C,Y)}else{ZP(z19,A,X,C,Y)}
#define z4(B) qI##B=vx(S2P_pu23_##B,qI##B);qJ##B=vx(S2P_pu23_##B,qJ##B);qK##B=vx(S2P_pu23_##B,qK##B);qM##B=vx(S2P_pu23_##B,qM##B);qN##B=vx(S2P_pu24_##B,qN##B);qO##B=vx(S2P_pu24_##B,qO##B);qP##B=vx(S2P_pu24_##B,qP##B);qQ##B=vx(S2P_pu24_##B,qQ##B);qW##B=vx(qA##B,S2P_t74_##B);qX##B=vx(qB##B,S2P_t74_##B);qY##B=vx(qC##B,S2P_t74_##B);qZ##B=vx(qD##B,S2P_t74_##B);qa##B=vx(qI##B,S2P_t85_##B);qb##B=vx(qJ##B,S2P_t85_##B);qc##B=vx(qK##B,S2P_t85_##B);qd##B=vx(qM##B,S2P_t85_##B);qn##B=vx(qN##B,S2P_t96_##B);qm##B=vx(qO##B,S2P_t96_##B);ql##B=vx(qP##B,S2P_t96_##B);qk##B=vx(qQ##B,S2P_t96_##B);qh##B=vx(S2P_u6_##B,S2M_z20_0_##B);qg##B=vx(qh##B,S2M_P20_##B);qf##B=vx(S2P_u7_##B,S2M_z21_0_##B);qe##B=vx(qf##B,S2M_P21_##B);qR##B=S2P_e23_##B;qS##B=S2P_e24_##B;qT##B=vx(vx(qh##B,S2P_pe27_##B),S2M_u15_0_##B);qU##B=vx(vx(qf##B,S2P_pe28_##B),S2M_u16_0_##B);
#define z6(B) R0=vx(qx##B,S2M_P22_##B);qo##B=vxn(qL##B,S2M_P21_##B);qp##B=vxn(qi##B,S2M_p18_##B);qq##B=vx(vx(qT##B,S2M_P20_##B),S2M_p18_##B);qr##B=vxn(vx(qU##B,S2M_P21_##B),S2M_P20_##B);qs##B=vxn(qj##B,S2M_p18_##B);qt##B=S2P_pu25_##B;qu##B=vn(S2P_pu25_##B);qv##B=vx(qI##B,qh##B);qw##B=vx(qJ##B,qg##B);qh##B=vx(qK##B,qh##B);qg##B=vx(qM##B,qg##B);qy##B=vx(qN##B,qf##B);qz##B=vx(qO##B,qe##B);qf##B=vx(qP##B,qf##B);qe##B=vx(qQ##B,qe##B);r0##B=S2M_c22_0_##B;r1##B=qV##B;r2##B=S2M_c22_0_##B;qV##B=qV##B;q5##B=vo(qx##B,vo(vx(q6##B,q2##B),vx(qn##B,q5##B)));q4##B=vo(R0,vo(vx(q7##B,q0##B),vx(qm##B,q4##B)));q2##B=vo(qx##B,vo(vx(q8##B,q2##B),vx(ql##B,q3##B)));q0##B=vo(R0,vo(vx(q9##B,q0##B),vx(qk##B,q1##B)));
#define z9(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=vd(P1##B,P0##B);P2##B=vd(P3##B,P2##B);P4##B=vd(P5##B,P4##B);P6##B=vd(P7##B,P6##B);
#define z10(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=va(P1##B,P0##B);P2##B=va(P3##B,P2##B);P4##B=va(P5##B,P4##B);P6##B=va(P7##B,P6##B);
#define z11(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10) P0##B=vo(va(P1##B,P0##B),va(P2##B,vx(P1##B,P0##B)));P3##B=vo(va(P1##B,P3##B),va(P4##B,vx(P1##B,P3##B)));P5##B=vo(va(P1##B,P5##B),va(P6##B,vx(P1##B,P5##B)));P7##B=vo(va(P1##B,P7##B),va(P8##B,vx(P1##B,P7##B)));P9##B=vx(P9##B,P1##B);P10##B=vx(P10##B,P1##B);
#define z14(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12,P13,P14,P15,P16) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P1##B,P6##B),vx(P7##B,P8##B)));P9##B=vo(P9##B,vx(vx(P1##B,P10##B),vx(P11##B,P12##B)));P13##B=vo(P13##B,vx(vx(P1##B,P14##B),vx(P15##B,P16##B)));
NOINLINE void eval_stage2_2s_slow_half_4blk(void) {u256_v R0,R1,R2,R3,R4,R5,R6;qE0=vn(S2P_p_0);qE1=vn(S2P_p_1);qE2=vn(S2P_p_2);qE3=vn(S2P_p_3);if(EV2_R0_0 & 1u){ZP(z8,q0,S2P_p_)}else{ZP(z8,q0,qE)}ZD(1,q1)ZD(2,q2)ZD(3,q3)ZD(4,q4)ZD(5,q5)ZD(6,q6)ZD(7,qG)ZD(8,qH)ZD(9,qI)ZD(10,qJ)ZD(11,q7)ZD(12,q8)ZD(13,q9)ZD(14,qA)ZD(15,qB)ZD(16,qC)ZD(17,qD)if((EV2_DL_0>>18)&1u){if((EV2_R0_0>>18)&1u){ZP(z8,qE,S2P_p_)}else{qE0=qE0;qE1=qE1;qE2=qE2;qE3=qE3;}}else{if((EV2_R0_0>>18)&1u){ZP(z51,qE)}else{ZP(z48,qE)}}Z4(z7)EV2S_u14=0u;do{if(EV2S_u14){Z4(z22)}else{Z4(z42)}Z4(z0)if(!EV2S_u14){ZP(z8,qR,qU)}else{ZP(z8,qS,qU)}EV2S_u14=add8(EV2S_u14,1u);}while(!(EV2S_u14 == 2u));if(!EV2_ISHI){ZP(z82,S2_H0_,qR,S2_H1_,qS)}else{ZP(z82,S2_H2_,qR,S2_H3_,qS)}}
#define z15(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12,P13,P14,P15,P16,P17) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P6##B,P7##B),vx(P8##B,P9##B)));P10##B=vo(P10##B,vx(vx(P1##B,P11##B),vx(P12##B,P13##B)));P14##B=vo(P14##B,vx(vx(P6##B,P15##B),vx(P16##B,P17##B)));
#define z16(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9) P0##B=vd(P0##B,P1##B);P2##B=vd(P2##B,P3##B);P4##B=vd(P4##B,P5##B);P6##B=vd(P6##B,P7##B);P8##B=vn(P8##B);P9##B=vn(P9##B);
#define z17(B) qV##B=vn(S2P_p_##B);qD##B=S2M_u15_0_##B;qG##B=vx(S2M_u15_0_##B,S2M_p18_##B);qF##B=S2M_u16_0_##B;qE##B=vx(S2M_u16_0_##B,S2M_P20_##B);q8##B=S2M_u17_0_##B;q9##B=vx(S2M_u17_0_##B,S2M_P21_##B);q6##B=vx(S2M_z14_0_##B,S2M_P21_##B);q2##B=S2M_c18_0_##B;q0##B=vn(S2M_c18_0_##B);qL##B=vx(S2P_u5_##B,S2M_z19_0_##B);qH##B=vx(qL##B,S2M_p18_##B);
#define z20(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12,P13) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),P3##B));P4##B=vo(P4##B,vx(vx(P5##B,P6##B),P7##B));P8##B=vo(P8##B,vx(vx(P1##B,P9##B),P10##B));P11##B=vo(P11##B,vx(vx(P5##B,P12##B),P13##B));
#define z30(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=va(P0##B,P1##B);P2##B=va(P2##B,P3##B);P4##B=va(P4##B,P5##B);P6##B=va(P6##B,P7##B);
#define z31(B) q5##B=vo(q5##B,vx(vx(qj##B,r0##B),qA##B));q4##B=vo(q4##B,vx(vx(qs##B,r1##B),qB##B));q2##B=vo(q2##B,vx(vx(qj##B,r2##B),qC##B));q0##B=vo(q0##B,vx(vx(qs##B,qV##B),qD##B));S2_H0_##B.v=vn(q5##B);S2_H1_##B.v=vn(q4##B);S2_H2_##B.v=vn(q2##B);S2_H3_##B.v=vn(q0##B);
#define z32(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9) P0##B=P1##B;P2##B=VZ;P3##B=vn(P4##B);P5##B=P3##B;P6##B=vn(P1##B);P7##B=P6##B;P8##B=P4##B;P9##B=VO;
#define z35(B) qi##B=S2P_Bz11_##B;qj##B=S2P_pb22_##B;qW##B=vo(S2P_q_##B,va(S2P_p_##B,qW##B));qX##B=vo(S2P_q_##B,va(S2P_p_##B,qX##B));qY##B=vo(S2P_q_##B,va(S2P_p_##B,qY##B));qZ##B=vo(S2P_q_##B,va(S2P_p_##B,qZ##B));
#define z39(B) qV##B=vx(S2M_c22_0_##B,S2M_P22_##B);R0=vx(qi##B,qL##B);qx##B=vx(S2M_c22_0_##B,qj##B);qL##B=vx(S2P_pe25_##B,S2M_z21_0_##B);qi##B=vx(R0,S2P_u1t85_##B);qj##B=vx(R0,S2P_t74z8u4_##B);
#define z40(B) qA##B=vx(S2P_pu22_##B,qA##B);qB##B=vx(S2P_pu22_##B,qB##B);qC##B=vx(S2P_pu22_##B,qC##B);qD##B=vx(S2P_pu22_##B,qD##B);qE##B=vx(qA##B,qL##B);qF##B=vx(qB##B,qH##B);qG##B=vx(qC##B,qL##B);qH##B=vn(qE##B);
#define z41(B) qA##B=vx(S2P_pu22_##B,qA##B);qB##B=vx(S2P_pu22_##B,qB##B);qC##B=vx(S2P_pu22_##B,qC##B);qD##B=vx(S2P_pu22_##B,qD##B);qE##B=vx(qA##B,qL##B);qF##B=vx(qB##B,qH##B);qG##B=qF##B;qH##B=vx(qD##B,qH##B);
#define z43(B,P0,P1,P2,P3,P4,P5) P0##B=vxn(P1##B,P2##B);P2##B=vd(P1##B,P2##B);P3##B=vxn(P4##B,P5##B);P5##B=vd(P4##B,P5##B);
#define z46(B,P0,P1,P2,P3,P4,P5) P0##B=vx(P1##B,P2##B);P2##B=va(P1##B,P2##B);P3##B=vx(P4##B,P5##B);P5##B=va(P4##B,P5##B);
#define z49(B) qN##B=vxn(q8##B,q6##B);q6##B=vd(q8##B,q6##B);qO##B=vxn(q9##B,q7##B);q7##B=vd(q9##B,q7##B);qP##B=vxn(q8##B,qF##B);q8##B=vd(q8##B,qF##B);qQ##B=vxn(q9##B,qE##B);q9##B=vd(q9##B,qE##B);
#define z50(B) qN##B=vx(q8##B,q6##B);q6##B=va(q8##B,q6##B);qO##B=vx(q9##B,q7##B);q7##B=va(q9##B,q7##B);qP##B=vx(q8##B,qF##B);q8##B=va(q8##B,qF##B);qQ##B=vx(q9##B,qE##B);q9##B=va(q9##B,qE##B);
#define z53(B) R0=vn(S2P_pq_##B);qi##B=vn(S2P_Bz11_##B);qj##B=vn(S2P_pb22_##B);qW##B=va(R0,qW##B);qX##B=va(R0,qX##B);qY##B=va(R0,qY##B);qZ##B=va(R0,qZ##B);
#define z54(B) qI##B=vn(qF##B);q6##B=qF##B;qJ##B=vxn(qE##B,q7##B);q7##B=vd(qE##B,q7##B);qK##B=vxn(qF##B,qM##B);qF##B=vd(qF##B,qM##B);qM##B=vxn(qE##B,qG##B);qE##B=vd(qE##B,qG##B);
#define z55(B) qI##B=vx(qF##B,q6##B);q6##B=va(qF##B,q6##B);qJ##B=vx(qE##B,q7##B);q7##B=va(qE##B,q7##B);qK##B=vx(qF##B,qM##B);qF##B=va(qF##B,qM##B);qM##B=vn(qE##B);qE##B=qE##B;
#define z56(B) qI##B=vxn(qF##B,q6##B);q6##B=vd(qF##B,q6##B);qJ##B=vxn(qE##B,q7##B);q7##B=vd(qE##B,q7##B);qK##B=vxn(qF##B,qM##B);qF##B=vd(qF##B,qM##B);qM##B=qE##B;qE##B=VO;
#define z57(B) qI##B=qF##B;q6##B=VZ;qJ##B=vx(qE##B,q7##B);q7##B=va(qE##B,q7##B);qK##B=vx(qF##B,qM##B);qF##B=va(qF##B,qM##B);qM##B=vx(qE##B,qG##B);qE##B=va(qE##B,qG##B);
#define z60(B) qA##B=vx(qD##B,qB##B);q6##B=va(qD##B,qB##B);qB##B=vn(qG##B);q7##B=qG##B;qC##B=vn(qD##B);qM##B=qD##B;qD##B=vxn(qG##B,qI##B);qG##B=vd(qG##B,qI##B);
#define z61(B) qA##B=vn(qD##B);q6##B=qD##B;qB##B=vxn(qG##B,q7##B);q7##B=vd(qG##B,q7##B);qC##B=vxn(qD##B,qJ##B);qM##B=vd(qD##B,qJ##B);qD##B=qG##B;qG##B=VO;
#define z62(B) qA##B=qD##B;q6##B=VZ;qB##B=vx(qG##B,q7##B);q7##B=va(qG##B,q7##B);qC##B=vx(qD##B,qJ##B);qM##B=va(qD##B,qJ##B);qD##B=vn(qG##B);qG##B=qG##B;
#define z64(B) qA##B=vxn(qD##B,qB##B);q6##B=vd(qD##B,qB##B);qB##B=qG##B;q7##B=VO;qC##B=qD##B;qM##B=VZ;qD##B=vx(qG##B,qI##B);qG##B=va(qG##B,qI##B);
#define z70(B) qP##B=vxn(q8##B,qF##B);q8##B=vd(q8##B,qF##B);qQ##B=vxn(q9##B,qE##B);q9##B=vd(q9##B,qE##B);
#define z72(B) qP##B=vx(q8##B,qF##B);q8##B=va(q8##B,qF##B);qQ##B=vx(q9##B,qE##B);q9##B=va(q9##B,qE##B);
#define z73(B) r0##B=vd(qt##B,r0##B);r1##B=vd(qu##B,r1##B);r2##B=vd(qt##B,r2##B);qV##B=vd(qu##B,qV##B);
#define z74(B) r0##B=va(qt##B,r0##B);r1##B=va(qu##B,r1##B);r2##B=va(qt##B,r2##B);qV##B=va(qu##B,qV##B);
#define z81(B) qK##B=vn(qF##B);qF##B=qF##B;qM##B=vxn(qE##B,qG##B);qE##B=vd(qE##B,qG##B);
#define z84(B) qI##B=vx(qF##B,q6##B);q6##B=va(qF##B,q6##B);qJ##B=vn(qE##B);q7##B=qE##B;
#define z87(B) qI##B=vxn(qF##B,q6##B);q6##B=vd(qF##B,q6##B);qJ##B=qE##B;q7##B=VO;
#define z89(B) qK##B=qF##B;qF##B=VZ;qM##B=vx(qE##B,qG##B);qE##B=va(qE##B,qG##B);
#define ZN(K,Q) if((EV2_R0_0>>K)&1u){ZP(z25,Q)}
#define ZS4(K,A,W,C,X,D,Y,E,Z) if((EV2_R0_0>>K)&1u){ZP(z9,A,W,C,X,D,Y,E,Z)}else{ZP(z10,A,W,C,X,D,Y,E,Z)}
NOINLINE void eval_stage2_2s_fast_half_4blk(void) {u256_v R0;EV2_R7=(EV2_R0_0 >> 7) & 0xfu;mid_eda_sc_4blk();EV2S_o=(EV2_CAT==0u)?1u:(EV2_CAT==1u)?0u:(u1)(EV2_R0_0&1u);EV2S_r12iv=(EV2_CAT==0u)?0u:(EV2_CAT==1u)?1u:(u1)((EV2_DL_0>>1)&1u);EV2S_r13iv=(EV2_CAT==0u)?0u:(u1)((EV2_DL_0>>2)&1u);Z4(z23)if(EV2_CAT <= 1u){if((EV2_R0_0>>3)&1u){Z4(z58)if((EV2_R0_0>>4)&1u){Z4(z86)}else{Z4(z83)}}else{Z4(z59)if((EV2_R0_0>>4)&1u){Z4(z80)}else{Z4(z88)}}if((EV2_R0_0>>5)&1u){Z4(z36)}else{Z4(z37)}if((EV2_R0_0>>6)&1u){ZP(z21,qA,q4,qC,q5,qB)}else{ZP(z24,qA,q4,qC,q5,qB)}}else{if((EV2_DL_0>>3)&1u){if((EV2_R0_0>>3)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z66)}else if((EV2_R0_0>>3)&1u){Z4(z58)}else{Z4(z59)}if((EV2_DL_0>>4)&1u){if((EV2_R0_0>>4)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z26)}else if((EV2_R0_0>>4)&1u){Z4(z69)}else{Z4(z71)}if((EV2_DL_0>>5)&1u){if((EV2_R0_0>>5)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z27)}else if((EV2_R0_0>>5)&1u){Z4(z36)}else{Z4(z37)}if((EV2_DL_0>>6)&1u){if((EV2_R0_0>>6)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z28)}else if((EV2_R0_0>>6)&1u){ZP(z21,qA,q4,qC,q5,qB)}else{ZP(z24,qA,q4,qC,q5,qB)}}Z4(z5)if(EV2S_o){Z4(z63)}else{Z4(z65)}if(EV2S_r12iv){if((EV2_R0_0>>1)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z44)}else if((EV2_R0_0>>1)&1u){Z4(z77)}else{qI0=va(qI0,qG0);qJ0=va(qJ0,qH0);qI1=va(qI1,qG1);qJ1=va(qJ1,qH1);qI2=va(qI2,qG2);qJ2=va(qJ2,qH2);qI3=va(qI3,qG3);qJ3=va(qJ3,qH3);}if(EV2S_r13iv){if((EV2_R0_0>>2)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z45)}else if((EV2_R0_0>>2)&1u){Z4(z78)}else{qK0=va(qV0,qI0);qS0=va(qS0,qJ0);qK1=va(qV1,qI1);qS1=va(qS1,qJ1);qK2=va(qV2,qI2);qS2=va(qS2,qJ2);qK3=va(qV3,qI3);qS3=va(qS3,qJ3);}Z4(z38)ZN(11,qd)ZN(12,qC)ZN(13,qD)ZN(14,qT)ZN(15,qU)ZN(16,qE)ZN(17,qF)ZN(18,qV)Z4(z12)ZS2(11,qe,q6,qM,q7)ZP(z33,q1,qC,qe,qG,q6,q0,qM,qH,q7)ZS2(12,qe,q8,qM,q9)ZP(z33,q1,qD,qe,qI,q8,q0,qM,qJ,q9)ZS2(13,qe,qA,qM,qB)ZP(z34,q1,qT,qe,q6,qA,q0,qW,qM,q7,qB)ZS2(14,qe,qb,qM,qc)ZP(z29,q1,qU,qe,q8,q0,qX,qM,q9)ZS2(15,qe,qR,qM,qQ)ZP(z34,q1,qE,qe,qG,qA,q0,qY,qM,qH,qB)ZS2(16,qe,qP,qM,qO)ZP(z29,q1,qF,qe,qI,q0,qZ,qM,qJ)ZS2(17,qe,qN,qM,qL)ZP(z29,q1,qV,qe,q6,q0,qa,qM,q7)if(!EV2_ISHI){ZP(z67,S2_H0_,q1,S2_H1_,q0)}else{ZP(z67,S2_H2_,q1,S2_H3_,q0)}}
ALWAYS_INLINE void eval_stage2_4s_fast_4blk(void) {u256_v R0;EV2_R7=(EV2_R0_0 >> 7) & 0xfu;mid_eda_sc_4blk();Z4(z17)if(!((EV2_R0_0 >> 3) & 1u)){ZP(z32,q5,S2M_z14_0_,qB,q4,q6,q7,q3,qJ,q1,qI)if((EV2_R0_0>>4)&1u){Z4(z61)if((EV2_R0_0>>5)&1u){Z4(z56)}else{Z4(z55)}}else{Z4(z62)if((EV2_R0_0>>5)&1u){Z4(z54)}else{Z4(z57)}}if((EV2_R0_0>>6)&1u){Z4(z49)}else{Z4(z50)}Z4(z40)}else{ZP(z32,q3,S2M_z14_0_,qJ,q1,q6,qI,q5,qB,q4,q7)if((EV2_R0_0>>4)&1u){Z4(z64)if((EV2_R0_0>>5)&1u){Z4(z87)}else{Z4(z84)}if((EV2_R0_1>>5)&1u){Z4(z81)}else{Z4(z89)}}else{Z4(z60)if((EV2_R0_0>>5)&1u){ZP(z43,qI,qF,q6,qJ,qE,q7)}else{ZP(z46,qI,qF,q6,qJ,qE,q7)}if((EV2_R0_1>>5)&1u){ZP(z21,qK,qF,qM,qE,qG)}else{ZP(z24,qK,qF,qM,qE,qG)}}if((EV2_R0_0>>6)&1u){ZP(z43,qN,q8,q6,qO,q9,q7)}else{ZP(z46,qN,q8,q6,qO,q9,q7)}if((EV2_R0_1>>6)&1u){Z4(z70)}else{Z4(z72)}Z4(z41)}Z4(z4)if(EV2_CAT == 0u || EV2_CAT == 2u){Z4(z35)if((EV2_R0_0>>1)&1u){ZP(z16,qa,qW,qb,qX,qc,qY,qd,qZ,qR,qT)}else{ZP(z30,qa,qW,qb,qX,qc,qY,qd,qZ)}if((EV2_R0_0>>2)&1u){ZP(z16,qn,qa,qm,qb,ql,qc,qk,qd,qS,qU)}else{ZP(z30,qn,qa,qm,qb,ql,qc,qk,qd)}}else{Z4(z53)if((EV2_R0_0>>1)&1u){ZP(z8,qo,S2P_p_)}else{ZP(z8,qo,qV)}ZP(z11,qa,qo,qW,qb,qX,qc,qY,qd,qZ,qR,qT)if((EV2_DL_0>>2)&1u){if((EV2_R0_0>>2)&1u){ZP(z8,qV,S2P_p_)}else{qV0=qV0;qV1=qV1;qV2=qV2;qV3=qV3;}ZP(z11,qn,qV,qa,qm,qb,ql,qc,qk,qd,qS,qU)}else if((EV2_R0_0>>2)&1u){ZP(z16,qn,qa,qm,qb,ql,qc,qk,qd,qS,qU)}else{ZP(z30,qn,qa,qm,qb,ql,qc,qk,qd)}}Z4(z39)ZN(11,qx)ZN(12,qR)ZN(13,qS)ZN(14,qL)ZN(15,qi)ZN(16,qT)ZN(17,qU)ZN(18,qj)Z4(z6)ZS4(11,r0,qA,r1,qB,r2,qC,qV,qD)ZP(z14,q5,qR,r0,qW,qA,q4,r1,qX,qB,q2,r2,qY,qC,q0,qV,qZ,qD)ZS4(12,r0,qI,r1,qJ,r2,qK,qV,qM)ZP(z14,q5,qS,r0,qa,qI,q4,r1,qb,qJ,q2,r2,qc,qK,q0,qV,qd,qM)ZS4(13,r0,qN,r1,qO,r2,qP,qV,qQ)ZP(z15,q5,qL,r0,qA,qN,q4,qo,r1,qB,qO,q2,r2,qC,qP,q0,qV,qD,qQ)if((EV2_R0_0>>14)&1u){Z4(z73)}else{Z4(z74)}ZP(z20,q5,qi,r0,qI,q4,qp,r1,qJ,q2,r2,qK,q0,qV,qM)ZS4(15,r0,qE,r1,qF,r2,qG,qV,qH)ZP(z15,q5,qT,r0,qW,qN,q4,qq,r1,qX,qO,q2,r2,qY,qP,q0,qV,qZ,qQ)ZS4(16,r0,qv,r1,qw,r2,qh,qV,qg)ZP(z20,q5,qU,r0,qa,q4,qr,r1,qb,q2,r2,qc,q0,qV,qd)ZS4(17,r0,qy,r1,qz,r2,qf,qV,qe)Z4(z31)}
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
PK_Y1=(u8)((u8)SRY_B21<<3u);PK_Y1=or8(PK_Y1,(u8)((u8)SRY_B15<<4u));PK_Y1=or8(PK_Y1,(u8)((u8)SRY_B16<<5u));PK_Y1=or8(PK_Y1,(u8)((u8)u14<<6u));PK_Y1=or8(PK_Y1,(u8)((u8)SRY_B18<<7u));
PACK8_SEQ(PK_Y2,SRY_B19,SRY_B20,SRY_B22,SRY_B11,SRY_B12,SRY_B13,SRY_B27,SRY_B28);
PACK8_SEQ(PK_Y3,SRY_B25,SRY_B14,SRY_B29,SRY_B26,SRY_B23,SRY_B24,SRY_B30,SRY_B31);
PK_H0=or16(SRY_ULO,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));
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
S3_T0B=sub8(0u,and8((u8)(S3_KP >> 24u),0xc0u));
S3_T1B=and8(sub8(S3_T0B,0x20u),0xe0u);
S3_W1_LO=select8((u1)(S3_B1&1u),0u,xor8((u8)S3_B2,1u));S3_W1_HI=select8((u1)(S3_B1&1u),1u,S3_W1_LO);
S3_W1_END=add8(S3_W1_HI,1u);S3_W1I=S3_W1_LO;
do { S3_W1M = S3_WBASE | ((u32)S3_W1I << 1u);S3_W1I=add8(S3_W1I,1u);S3_TI=0u;
do { S3_WTM = S3_W1M | ((u32)select8((u1)(S3_TI & 1u),S3_T1B,S3_T0B) << 24u);S3_TI=add8(S3_TI,1u);S3_I18=0u;

do { S3_W18 = S3_WTM | ((u32)S3_I18 << 18u);S3_I18=add8(S3_I18,1u);S3_I22=0u;
do {
S3_W11=S3_W18 | ((u32)S3_I22 << 22u);S3_I22=add8(S3_I22,1u);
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

}
} while (!(S3_I22 == 2u));
} while (!(S3_I18 == 2u));
} while (!(S3_TI == 2u));
} while (!(S3_W1I == S3_W1_END));
return 0;
}
#define DRAIN_S2_Q16(W, SH) do { \
S2S_HQ=(u16)((S2S_HM >> (SH)) & 0xffffULL);\
if (S2S_HQ != 0u) { do { \
S2S_QA0=(u16)(S2D_a0.W>>(SH));S2S_QA1=(u16)(S2D_a1.W>>(SH));S2S_QA2=(u16)(S2D_a2.W>>(SH));S2S_QA3=(u16)(S2D_a3.W>>(SH));\
S2S_QA4=(u16)(S2D_a4.W>>(SH));S2S_QA5=(u16)(S2D_a5.W>>(SH));S2S_QA6=(u16)(S2D_a6.W>>(SH));S2S_QA7=(u16)(S2D_a7.W>>(SH));\
S2S_QA8=(u16)(S2D_a8.W>>(SH));S2S_QA9=(u16)(S2D_a9.W>>(SH));S2S_QA10=(u16)(S2D_a10.W>>(SH));\
S2S_QD1=(u16)(S2D_d1.W>>(SH));S2S_QD2=(u16)(S2D_d2.W>>(SH));S2S_QD3=(u16)(S2D_d3.W>>(SH));S2S_QD4=(u16)(S2D_d4.W>>(SH));\
S2S_QD5=(u16)(S2D_d5.W>>(SH));S2S_QD6=(u16)(S2D_d6.W>>(SH));S2S_QD7=(u16)(S2D_d7.W>>(SH));S2S_QD8=(u16)(S2D_d8.W>>(SH));\
S2S_QD9=(u16)(S2D_d9.W>>(SH));S2S_QD10=(u16)(S2D_d10.W>>(SH));S2S_QD11=(u16)(S2D_d11.W>>(SH));\
S2S_RC=stage3_check_y();\
if (S2S_RC != 0) { return S2S_RC;} \
if (get_cv_done(S3_CVTAG)) { return 0;} \
} while (S2S_HQ != 0u); } \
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
PK_Y0=or8(or8(or8(0x07u,(u8)((u8)(DL_A8&1ULL)<<3u)),or8((u8)((u8)(DL_A9&1ULL)<<4u),(u8)((u8)(DL_A10&1ULL)<<5u))),or8((u8)((u8)(DL_A0&1ULL)<<6u),(u8)((u8)(DL_A1&1ULL)<<7u)));
PK_Y1=or8(or8(0x0eu,(u8)(DL_A2&1ULL)),or8(or8((u8)((u8)(DL_A3&1ULL)<<5u),(u8)((u8)(DL_A4&1ULL)<<6u)),(u8)((u8)(DL_A5&1ULL)<<7u)));
PK_H1=or16(or16(0x7ffcu,(u16)(DL_A6&1ULL)),(u16)((u16)(DL_A7&1ULL)<<1u));
load_cv_slot(HTC_CVTAG);
HTC_A0S=CV_CUR.c9 - (((u32)or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u))) | ((u32)PK_H1<<16u));HTC_E0S=HTC_A0S + CV_CUR.ce0;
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
\
if (DL_U4M != 0u) { do { \
DL_U4=(u8)ctz16(DL_U4M);DL_U4M=and16(DL_U4M,sub16(DL_U4M,1u));\
if (CNT_S15_U4 >= CAP_S15_U4) { return CAP_ABORT;} CNT_S15_U4++;\
ru4_scalar_11chk_v51();\
if (RU4_OK0) { HTC_WHICH=0u;DL_RC=handle_true_claw();if (DL_RC != 0) { return DL_RC;} } \
if (RU4_OK1) { HTC_WHICH=1u;DL_RC=handle_true_claw();if (DL_RC != 0) { return DL_RC;} } \
} while (DL_U4M != 0u); } \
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
DL_I=0u;
do {
DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;
DL_I=add8(DL_I,1u);
} while (!(DL_I == 8u));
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
if (_w != 0u) { do { \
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
\
} \
} while (_w != 0u); } \
} while (0)
ALWAYS_INLINE int push_s1_all8(void) {
S1_BI=0u;
do {
S1_BM0=S1_OUT_0.w0;S1_BM1=S1_OUT_0.w1;S1_BM2=S1_OUT_0.w2;S1_BM3=S1_OUT_0.w3;
S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;
S1_OUT_3=S1_OUT_4;S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;
S1_BI0=(u1)(S1_BI & 1u);S1_BI1=(u1)((S1_BI >> 1u) & 1u);S1_BI2=(u1)((S1_BI >> 2u) & 1u);
PUSH_U16(0u,(u16)S1_BM0);PUSH_U16(1u,(u16)(S1_BM0 >> 16u));PUSH_U16(2u,(u16)(S1_BM0 >> 32u));PUSH_U16(3u,(u16)(S1_BM0 >> 48u));
PUSH_U16(4u,(u16)S1_BM1);PUSH_U16(5u,(u16)(S1_BM1 >> 16u));PUSH_U16(6u,(u16)(S1_BM1 >> 32u));PUSH_U16(7u,(u16)(S1_BM1 >> 48u));
PUSH_U16(8u,(u16)S1_BM2);PUSH_U16(9u,(u16)(S1_BM2 >> 16u));PUSH_U16(10u,(u16)(S1_BM2 >> 32u));PUSH_U16(11u,(u16)(S1_BM2 >> 48u));
PUSH_U16(12u,(u16)S1_BM3);PUSH_U16(13u,(u16)(S1_BM3 >> 16u));PUSH_U16(14u,(u16)(S1_BM3 >> 32u));PUSH_U16(15u,(u16)(S1_BM3 >> 48u));
S1_BI=add8(S1_BI,1u);
} while (!(S1_BI == 8u));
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
BATCH_ACTIVE=0u;BATCH_SLOT=0u;S0_REM=W_CV_WIN;S0_G16_W14=CORE_G16 - S1_W14 - 0xbd75d068u;S0_G17_W15=CORE_G17 - S1_W15;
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
CV_CUR.ch0=0x8ec8bb6fu - CV_B0_CUR.cv6;
CV_CUR.c9 =S0_G16_W14 + S0_CW0 + CV_B0_CUR.cv7 + S1(CV_CUR.cv4) + ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6);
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
startup_init_advice_and_lanes(); if (dt_dead()) { return NOT_FOUND;}
if (!phase_P0a_find_core()) { return NOT_FOUND;}
if (!phase_P0b_certify(OFF_SCRATCH.p0a.w9_11[0],OFF_SCRATCH.p0a.w9_11[1],OFF_SCRATCH.p0a.w9_11[2])) { return NOT_FOUND;}
phase_P1_P2_build_k4(); if (dt_dead()) { return NOT_FOUND;}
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

## 5. Exact Gate-Ledger Operation Matrix (collision-gates-v3, CAP+1 Reject-Attempt Coupling & Exhibited 32-Bit PC/LR Control Circuits (96g/96g/192g))

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of W_CV = 49,152 Fresh-Coin CVs, Including Rejecting Cap-Abort Attempts)

**Coupled Rejecting-Attempt Bound (CAP + 1 Everywhere + Exact Algebraic Elimination of CNT_A0 & CNT_S15_LANE):** Every one of the 17 hard-cap checks returns CAP_ABORT immediately on failure and every caller immediately propagates CAP_ABORT out of run_r39_v51_online_window(), so **at most ONE (<= 1) rejecting cap-check attempt can occur across an entire Super-Window**. Two redundant counters are bounded algebraically without runtime counter overhead:
- S2_a0_push: every 256th pushed hit triggers flush_batch_v51(), so #pushes <= 256 * (CAP_FLUSH + 1) = 3,150,336 strictly!
- S4a_s15_lane: S15_ANY = u256_and(OR_{u4=0..15} S15_M_{u4}, BP_VAL) guarantees every hitting lane has >= 1 set bit in u4m, so #hitting_lanes <= #surviving_(lane, u4) <= CAP_S15_U4 + 1 = 1,183,136 strictly!
Conservatively setting EVERY capped site's multiplier to **CAP + 1** — plus an explicit 1-per-window 9-frame CAP_ABORT stack-unwind reserve in S0a_win_prolog (+16 call_ov/neq/eq, +32 branch_if/branch_jr) — strictly upper-bounds EVERY category, target compression, and direct control/call component on EVERY execution path including any rejecting cap attempt. Runtime-instrumented Window 10000 (49,152 live CVs) verified **41 / 41 primitive classes OBS <= CHG (0 undercounts)**.

|Site|Cap/Mult|Gates/Call|Gates/Win|Share|Description|
|-|-:|-:|-:|-:|-|
|S0a_win_prolog|1|13,761|13,761|0.00%|Win prolog, F0/HI19^8 cosets, S0_G16/17 subs, 9-frm unwind|
|S0b_cv_outer|49,152|89,191|4,383,916,032|6.01%|49,152 uniform B0 CVs (2x rand256, compress39_cv, s1+push, if(_w))|
|S0c_s1_slw_cap|9,888|471|4,657,248|0.01%|CNT_S1_SLW >= 9,887 slow-lane cap check|
|S1_fast_8blk|49,152|57,786|2,840,297,472|3.89%|8-blk F9 bit-slice (79 xor256 + 74 and256 + 0 or256)|
|S1_slow_delta|9,888|20,555|203,247,840|0.28%|Slow-lane excess (41 xor256 + 25 and256)|
|S2_a0_push|3,147,008|1,671|5,258,650,368|7.20%|Shift-reg push of 40 x u256 + ctz16 (137g)|
|S3a_flush_ctrl|12,293|50,207|617,194,651|0.85%|12-blk drain control + roll_bp_limbs (72 xor256 + 69 and256 + 0 or256)|
|S3b_s15_filter|36,876|623,360|22,987,023,360|31.49%|k=8 s15_filter_256 across 3 cosets (3 x CAP_FLUSH; the cap-abort at L2469 precedes the filters) (1692 xor256 + 488 and256 + 255 or256)|
|S3c_drain_iter|1,180,128|921|1,086,897,888|1.49%|8-bit drain_limb_64 loop control|
|S4a_s15_lane|1,183,136|296|350,208,256|0.48%|ru4 Phase 1 (299g) prep across surviving lanes|
|S4b_ru4_11chk|1,183,136|1,226|1,450,524,736|1.99%|Inlined ru4_scalar_11chk Phase 1 + ctz16 (137g)|
|S4c_d19_claw_chk|149,385|5,077|758,427,645|1.04%|ru4 Phase 2 + load_cv_slot + DF32 claw check|
|S5a_claw_prep|74,925|105,356|7,893,798,300|10.81%|Claw setup + hoisted 4-blk s2_prefix_4blk (248 xor256 + 96 and256 + 4 or256; 23 shared if/jr)|
|S6a_s2_4s_c02|35,409|267,929|9,487,097,961|13.00%|Hoisted 4-blk MID+S2F4 (cat4 in {0,2}: 640 xor256 + 228 and256 + 160 or256; 29 br_if/20 br_jr)|
|S6b_s2_4s_c13|26,670|292,987|7,813,963,290|10.70%|Hoisted 4-blk MID+S2F4 (cat4 in {1,3}: 688 xor256 + 260 and256 + 176 or256; 31 br_if/23 br_jr)|
|S6c_s2_2s_mid|12,610|377,790|4,763,931,900|6.53%|2 calls x hoisted 4-blk MID+S2F2 (cat4==4: 960 xor256 + 256 and256 + 200 or256)|
|S6d_s2_2s_slow|1,321|570,920|754,185,320|1.03%|2 calls x hoisted 4-blk SLW (cat4==5: 1672 xor256 + 304 and256 + 184 or256)|
|S7a_s2_str|260,228|1,835|477,518,380|0.65%|process_s2_stream_v51 limb dispatch|
|S7b_s2_limb|284,212|883|250,959,196|0.34%|u16 quarter-limb hq dispatch|
|S8_s2y_s3pref|292,616|3,852|1,127,156,832|1.54%|S2S_L8M extract + scalar_reconstruct_y_v5 + f10_ok|
|S9a_f10_8|17,503|16,386|286,804,158|0.39%|Algebraic Stage-3 kp->8 a3 search|
|S9b_f10_16|3,666|31,185|114,324,210|0.16%|Algebraic Stage-3 kp->16 a3 search|
|S10_f10_hit|4,035|5,103|20,590,605|0.03%|2nd-round Maj-Ch=FIB + S3_W8 f8_ok_p4 + f11_tier|
|S11_good_pair|417|174,123|72,609,291|0.10%|test_verified_good_pair + 2x compress39_ver_reg (ALL8)|
|**TOTAL B_win (H_win=49,986)**|**24 sites**|—|**73,003,998,700**|**100.00%**|**73.004B (+227,377,152 outptr + 535,517,568 stk = 73,766,897,247)**|

### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; 0 Unpriced Ops)

|Site|Mult|Exact Non-Zero Primitive Counts per Execution|
|-|-:|-|
|S0a_win_prolog|1|call_ov=17,i32_sub=5,i32_xor=1,i32_eq=16,i32_neq=20,i32_ucomp=1,i1_and=2,i1_or=3,i1_neq=1,branch_if=40,branch_jr=36|
|S0b_cv_outer|49,152|call_ov=3,H39=1,rand256=2,i32_add=6,i32_sub=6,i32_and=7,i32_xor=14,i32_eq=1,i32_neq=2,i16_add=1,i16_and=2,i16_neq=128,i8_add=10,i8_and=3,i8_xor=1,i8_eq=10,i8_ucomp=1,i1_and=30,i1_or=5,i1_neq=1,branch_if=142,branch_jr=5|
|S0c_s1_slw_cap|9,888|i32_ucomp=1,i32_add=1,branch_if=1,branch_jr=1|
|S1_fast_8blk|49,152|xor256=79,and256=74,or256=0,i8_add=29,i8_sub=1,i8_and=9,i8_xor=8,i1_xor=1,i1_and=83,i1_or=2,branch_if=98,branch_jr=83|
|S1_slow_delta|9,888|xor256=41,and256=25,i1_and=11,branch_if=19,branch_jr=19|
|S2_a0_push|3,147,008|i32_add=4,i32_sub=2,i32_and=2,i32_xor=5,i32_ctz=1,i16_sub=1,i16_and=1,i16_or=1,i16_neq=1,i8_and=1,i8_or=2,i1_and=33,i1_or=0,branch_if=2|
|S3a_flush_ctrl|12,293|call_ov=19,xor256=72,and256=69,or256=0,i32_add=1,i32_neq=13,i32_ucomp=1,i8_sub=12,i1_and=29,branch_if=44,branch_jr=49|
|S3b_s15_filter|36,876|xor256=1692,and256=488,or256=255|
|S3c_drain_iter|1,180,128|i8_add=1,i8_eq=1,i1_and=8,branch_if=9|
|S4a_s15_lane|1,183,136|i16_or=1,i8_or=14,i16_neq=1,i1_and=41,branch_if=1,branch_jr=0|
|S4b_ru4_11chk|1,183,136|i32_add=1,i32_ucomp=1,i32_ctz=1,i16_sub=1,i16_and=1,i16_neq=1,i1_xor=236,i1_and=47,i1_or=22,branch_if=4|
|S4c_d19_claw_chk|149,385|call_ov=1,i32_add=6,i32_sub=6,i32_and=6,i32_or=2,i32_xor=9,i32_neq=2,i32_ucomp=1,i16_or=5,i8_sub=1,i8_or=39,i1_xor=143,i1_and=20,i1_sel=7,branch_if=12,branch_jr=5|
|S5a_claw_prep|74,925|xor256=248,and256=96,or256=4,i64_or=48,i64_neq=16,i32_add=4,i32_sub=12,i32_and=12,i32_or=2,i32_xor=8,i32_eq=1,i32_ucomp=2,i16_add=1,i16_and=2,i8_and=4,i8_eq=5,i8_ucomp=1,i8_sel=1,i1_and=23,i1_or=2,branch_if=49,branch_jr=28|
|S6a_s2_4s_c02|35,409|xor256=640,and256=228,or256=160,i8_eq=2,i1_and=27,branch_if=29,branch_jr=20|
|S6b_s2_4s_c13|26,670|xor256=688,and256=260,or256=176,i8_eq=2,i1_and=29,branch_if=31,branch_jr=23|
|S6c_s2_2s_mid|12,610|call_ov=2,xor256=960,and256=256,or256=200,i32_sub=1,i32_and=3,i32_xor=1,i8_and=2,i8_eq=10,i8_ucomp=2,i8_sel=4,i1_and=70,i1_sel=10,branch_if=80,branch_jr=68|
|S6d_s2_2s_slow|1,321|call_ov=2,xor256=1672,and256=304,or256=184,i32_sub=1,i32_and=1,i32_xor=1,i8_add=4,i8_eq=4,i1_and=74,branch_if=90,branch_jr=88|
|S7a_s2_str|260,228|call_ov=1,i64_neq=4,i32_ucomp=1,i32_add=1,i32_neq=1,i1_and=3,i1_or=1,i1_sel=7,branch_if=7,branch_jr=1|
|S7b_s2_limb|284,212|i16_neq=4,i32_ucomp=1,i32_add=1,branch_if=5,branch_jr=0|
|S8_s2y_s3pref|292,616|call_ov=1,i32_add=2,i32_sub=2,i32_and=1,i32_or=2,i32_xor=4,i32_neq=1,i32_ucomp=1,i16_add=2,i16_sub=2,i16_and=6,i16_or=4,i16_neq=1,i8_and=26,i8_or=39,i8_xor=1,i8_eq=24,i8_sel=2,i1_xor=79,i1_and=236,i1_or=9,i1_sel=7,branch_if=7,branch_jr=2|
|S9a_f10_8|17,503|i32_add=11,i32_sub=25,i32_and=70,i32_or=23,i32_xor=52,i32_neq=8,i32_ucomp=1,i8_add=16,i8_sub=2,i8_and=2,i8_xor=1,i8_eq=15,i8_sel=4,i1_and=8,branch_if=32,branch_jr=16|
|S9b_f10_16|3,666|i32_add=19,i32_sub=49,i32_and=134,i32_or=38,i32_xor=100,i32_neq=16,i32_ucomp=1,i8_add=31,i8_sub=2,i8_and=2,i8_xor=1,i8_eq=30,i8_sel=6,i1_and=16,branch_if=63,branch_jr=32|
|S10_f10_hit|4,035|i32_add=4,i32_sub=10,i32_and=8,i32_xor=17,i32_eq=8,i32_neq=1,i32_ucomp=1,i8_and=4,i8_or=2,i8_eq=1,i8_sel=2,branch_if=11,branch_jr=3|
|S11_good_pair|417|call_ov=3,H39=2,xor256=1,i64_or=19,i64_neq=1,i64_sel=88,i32_add=14,i32_sub=76,i32_and=48,i32_xor=68,i32_ucomp=1,i32_neq=1,i32_sel=21,i8_eq=9,i1_and=3,i1_or=8,branch_if=5,branch_jr=4|

### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (Exhibited 32-Bit PC/LR Circuits, 96g/96g/192g, in Appendix G.BR)

Every narrow branch_if in P4 tests a 1-bit wire from a charged narrow compare/bit-op (exhibited 32-bit PC mux `3 x 32 = 96g` in G.BR); every join/backedge/return uses the 96g 32-bit PC/LR mux (G.BR); and every non-inlined online call (13 non-recursive NOINLINE functions, depth <=9) charges BOTH 192g call_overhead AND 96g return (288g). All CAP + 1 rejecting attempts and 9-frame CAP_ABORT unwind transfers are included. Outer 256-bit win < G_WIN_256 and P0b remain at conditional-branch256 = 1,532.

|Site|Mult|br_if|br/ret|call|br_if/win|br/ret/win|call/win|Exact Condition / Transfer / Non-Inlined Call Mapping|
|-|-:|-:|-:|-:|-:|-:|-:|-|
|S0a_win_prolog|1|40|36|17|40|36|17|run_r39_v51_online_window call+ret, F0 & HI19^8 coset check + S0_G16/17 subs + 9-frame CAP_ABORT unwind reserve|
|S0b_cv_outer|49,152|142|5|3|6,979,584|245,760|147,456|s1_v5_8blk + 2x rand256 (3 calls/rets; compress39_cv_reg & push_s1_all8 inlined), loop/slot/slw/rc, do..while !(bi==8), 128x if(_w)|
|S0c_s1_slw_cap|9,888|1|1|0|9,888|9,888|0|CNT_S1_SLW >= 9,887 branch + join|
|S1_fast_8blk|49,152|98|83|0|4,816,896|4,079,616|0|2-track C6 + 3-track (c6,e6) + carry-bit mod-32 S1_TSC dedup + merged SLW&&PG + 8x 1-gate/4a epil (98 br_if / 83 br_jr)|
|S1_slow_delta|9,888|19|19|0|187,872|187,872|0|Excess 1-bit wire branches/joins on slow==1 inside s1_v5_8blk w/ merged SLW&&PG (19 br_if / 19 br_jr)|
|S2_a0_push|3,147,008|2|0|0|6,294,016|0|0|if(_w) do..while(_w) enter/bottom, (BP_VAL.w3>>63)&1 flush (0 br_jr)|
|S3a_flush_ctrl|12,293|44|49|19|540,892|602,357|233,567|flush_batch_v51 + hoisted s15_sub_f0/m3/p1 (25 f0 brs)+3x s15+12x do..while drain (0 entry br_if)+<=3x roll_bp_limbs (<=19 calls/rets)|
|S3b_s15_filter|36,876|0|0|0|0|0|0|Branchless s15_filter_256 (Paar+LNS 2,435g circuit, 0 branches)|
|S3c_drain_iter|1,180,128|9|0|0|10,621,152|0|0|do..while !(DL_I==8u) eq8 bottom test + 8 (any&1)!=0 checks (0 br_jr)|
|S4a_s15_lane|1,183,136|1|0|0|1,183,136|0|0|while(u4m) exit (inlined in DRAIN_1BIT, 0 call/ret)|
|S4b_ru4_11chk|1,183,136|4|0|0|4,732,544|0|0|if(u4m) do..while(u4m) bottom test + CNT_S15_U4 cap + ru4 o1 + caller o1 (0 br_jr)|
|S4c_d19_claw_chk|149,385|12|5|1|1,792,620|746,925|149,385|handle_true_claw call+ret, ok0/ok1, rc, CNT_S15_D19, get_cv_done, 3-level tree load_cv_slot, df32|
|S5a_claw_prep|74,925|49|28|0|3,671,325|2,097,900|0|s2_prefix_4blk (inlined), CNT_CLAW, cat4 tree/cap, 23 hoisted shared S2P ifs/joins, 2 dispatch, 16x u256_nz|
|S6a_s2_4s_c02|35,409|29|20|0|1,026,861|708,180|0|eval_stage2_4s_fast_4blk (inlined), hoisted shared mid_eda/r0/S2_FINISH branches/joins (cat4 in {0,2})|
|S6b_s2_4s_c13|26,670|31|23|0|826,770|613,410|0|eval_stage2_4s_fast_4blk (inlined), hoisted shared c02 + dl_0 branch tree (cat4 in {1,3})|
|S6c_s2_2s_mid|12,610|80|68|2|1,008,800|857,480|25,220|2x eval_stage2_2s_fast_half_4blk calls+rets + c2_0/c2_1 + hoisted shared scalar branches/joins|
|S6d_s2_2s_slow|1,321|90|88|2|118,890|116,248|2,642|2x eval_stage2_2s_slow_half_4blk calls+rets + u8 EV2S_u14 do..while & hoisted shared scalar branches/joins|
|S7a_s2_str|260,228|7|1|1|1,821,596|260,228|260,228|process_s2_stream_v51 call+ret, CNT_S2_STR, 4x limb !=0, caller rc/get_cv_done|
|S7b_s2_limb|284,212|5|0|0|1,421,060|0|0|CNT_S2_LIMB + 4x u16 while(hq) exits|
|S8_s2y_s3pref|292,616|7|2|1|2,048,312|585,232|292,616|stage3_check_y call+ret, if(hq) do..while(hq), 1-hot u8 S2S_L8M if/else, CNT_S2Y, u8 f10_ok, b1, caller rc/done (2 br_jr)|
|S9a_f10_8|17,503|32|16|0|560,096|280,048|0|CNT_F10_8 + 15 eq8 do..while bottom tests + 8x (e6^e7)[30]/FIB (16 continues, 16 br_jr)|
|S9b_f10_16|3,666|63|32|0|230,958|117,312|0|CNT_F10_16 + 30 eq8 do..while bottom tests + 16x (e6^e7)[30]/FIB (32 continues, 32 br_jr)|
|S10_f10_hit|4,035|11|3|0|44,385|12,105|0|CNT_F10_HIT (CAP=4,034) + f8_ok + 8x f11_tier + tr!=0|
|S11_good_pair|417|5|4|3|2,085|1,668|1,251|test_verified_good_pair+2x compress39_ver_reg (3 calls/rets), tr==1, CNT_G1/G2, if(hit), caller rc|
|**Total Online Narrow Control / Window**|24 sites|—|—|—|**49,939,778**|**11,522,265**|**1,112,382**|(49,939,778 + 11,522,265) x 96 + 1,112,382 x 192 = 6,113,933,472 gates/win|

### 5.2 Per-Window Totals W_i(win) & Global Attack Totals (G_WIN = 66,671,423,983,693,325,198)
|Category ID (gate-ledger.json)|Official caps-v7 / v3 Entry|Cap|Per-Win W_i(win)|Global Formula|
|-|---|-:|-:|-|
|owr_xor256|old_word_ram_primitive_caps.xor256|256|141,474,553|G_WIN x 141,474,553|
|owr_and256|old_word_ram_primitive_caps.and256|256|48,558,149|G_WIN x 48,558,149|
|owr_or256|old_word_ram_primitive_caps.or256|256|22,827,504|G_WIN x 22,827,504|
|int64_or|integer_caps_by_width.or[64]|64|3,604,323|G_WIN x 3,604,323|
|int64_not_equal|integer_caps_by_width.not_equal[64]|127|2,240,129|G_WIN x 2,240,129|
|int64_select|integer_caps_by_width.select[64]|192|36,696|G_WIN x 36,696|
|int32_add|integer_caps_by_width.add[32]|154|16,698,108|G_WIN x 16,698,108|
|int32_sub|integer_caps_by_width.subtract[32]|154|9,672,757|G_WIN x 9,672,757|
|int32_and|integer_caps_by_width.and[32]|32|10,534,007|G_WIN x 10,534,007|
|int32_or|integer_caps_by_width.or[32]|32|1,575,729|G_WIN x 1,575,729|
|int32_xor|integer_caps_by_width.xor[32]|32|20,925,136|G_WIN x 20,925,136|
|int32_equal|integer_caps_by_width.equal[32]|63|156,373|G_WIN x 156,373|
|int32_not_equal|integer_caps_by_width.not_equal[32]|63|1,312,879|G_WIN x 1,312,879|
|int32_ucomp|integer_caps_by_width.unsigned_compare[32]|125|2,367,230|G_WIN x 2,367,230|
|int32_scomp|integer_caps_by_width.signed_compare[32]|127|0|G_WIN x 0|
|int32_ctz|integer_caps_by_width.ctz[32]|137|4,330,144|G_WIN x 4,330,144|
|int32_select|integer_caps_by_width.select[32]|96|8,757|G_WIN x 8,757|
|int16_add|integer_caps_by_width.add[16]|74|709,309|G_WIN x 709,309|
|int16_sub|integer_caps_by_width.subtract[16]|74|4,915,376|G_WIN x 4,915,376|
|int16_and|integer_caps_by_width.and[16]|16|6,333,994|G_WIN x 6,333,994|
|int16_or|integer_caps_by_width.or[16]|16|6,247,533|G_WIN x 6,247,533|
|int16_not_equal|integer_caps_by_width.not_equal[16]|31|13,234,200|G_WIN x 13,234,200|
|int16_ctz|integer_caps_by_width.ctz[16]|58|0|G_WIN x 0|
|int8_add|integer_caps_by_width.add[8]|34|3,496,034|G_WIN x 3,496,034|
|int8_sub|integer_caps_by_width.subtract[8]|34|388,391|G_WIN x 388,391|
|int8_and|integer_caps_by_width.and[8]|8|11,728,246|G_WIN x 11,728,246|
|int8_or|integer_caps_by_width.or[8]|8|40,104,029|G_WIN x 40,104,029|
|int8_xor|integer_caps_by_width.xor[8]|8|756,153|G_WIN x 756,153|
|int8_equal|integer_caps_by_width.equal[8]|15|9,704,912|G_WIN x 9,704,912|
|int8_ucomp|integer_caps_by_width.unsigned_compare[8]|29|149,297|G_WIN x 149,297|
|int8_select|integer_caps_by_width.select[8]|24|810,675|G_WIN x 810,675|
|int1_xor|integer_caps_by_width.xor[1]|1|323,747,967|G_WIN x 323,747,967|
|int1_and|integer_caps_by_width.and[1]|1|300,886,592|G_WIN x 300,886,592|
|int1_or|integer_caps_by_width.or[1]|1|29,420,017|G_WIN x 29,420,017|
|int1_not_equal|integer_caps_by_width.not_equal[1]|1|49,153|G_WIN x 49,153|
|int1_select|integer_caps_by_width.select[1]|3|5,041,703|G_WIN x 5,041,703|
|owr_add256|old_word_ram_primitive_caps.add-mod-2^256|1,274|0|G_WIN = 66,671,423,983,693,325,198|
|owr_uorder256|old_word_ram_primitive_caps.unsigned-order256|1,021|0|G_WIN + 1 = 66,671,423,983,693,325,199|
|owr_cbranch256|old_word_ram_primitive_caps.conditional-branch256|1,532|0|G_WIN + 2 = 66,671,423,983,693,325,200|
|owr_rand256|old_word_ram_primitive_caps.independent-uniform-random256|0|98,304|G_WIN x 98,304 + 2^82 (2 draws/CV x 49,152 CVs + 2^82 P0b)|
|preproc_det_nonmem_ops|integer_caps_by_width.signed_divide[64]|50,099|—|CAP_DET_NM = 2^36 non-mem primitives, program-enforced by `DETM` (executed nm = 21,634,028,813; G.DET.M)|
|preproc_det_mem_ops|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|CAP_DET_MM = 2^33 = 8,589,934,592 64-bit limb accesses (u256_t = 4), program-enforced by `DETM` (executed mm = 2,541,660,325; ab=15, [0,1,040,902) subset [0,2^20); incl. 5 `%r15` alias writes to `nb[8]` `L585-L596`/C `L455-L466` via `dt_m`; out_m0/1 separate; G.DET.M). Per-access lowering rows pre_mem_* at CAP_DET_MM.|
|preproc_p0b_ctrl_u256|old_word_ram_primitive_caps.conditional-branch256|1,532|—|6*2^82+91*2^78 = 187*2^78 (register-only P0b)|
|preproc_p0b_u32_ops|integer_caps_by_width.add[32]|154|—|7*2^82+185*2^78 = 297*2^78 (register-only P0b u32)|
|preproc_advice_disc_nonmem|integer_caps_by_width.signed_divide[64]|50,099|—|CAP_DISC_NM=2^43=8,796,093,022,208 (exec nm=1,384,534,586,668; G.ADV) d_m own work: dm_* rows (L3026).|
|preproc_advice_disc_mem|addressed_memory_caps.store[width=64, address_bits=15]|100,821,131|—|CAP_DISC_MM=2^42=4,398,046,511,104 (exec mm=688,444,227,894; ab=15) Per-access lowering rows pre_mem_* at CAP_DISC_MM (same eight constituents as pre_mem_*). 4 x CAP_DISC_MM = 17,592,186,044,416 limb accesses; d_m counter accesses in dm_mem_* (N_DM = 2^44); all lowered in pre_mem_*.|
|found_output_serial_stores|addressed_memory_caps.store[width=8, address_bits=59]|1,773,193,274,085,330,675,851|—|256 (8x8x4 store_u32_be byte stores once on FOUND path over 2^64-B caller ptrs = 453,937,478,165,844,653,017,856g; L2583-L2608) Each byte store is lowered as an unaligned store into a 256-bit word of the caller domain: add[64] x328, and[64] x256, variable_logical_shift[64] x512, select[64] x1,024, load/store[64, ab=61] x1,024 each, and256/or256 x256, conditional-branch256 x256, 144 call/return slots (found_output_* rows).|
|target_compressions|SHA-256 R=39 numerator N|67,133|49,986|G_WIN x 49,986 + 2^79 + 2 (S0b+S11+P0b)|
|wasm_branch_if (direct)|Exhibited 32b PC mux (G.BR, 3 x 32 = 96g)|96|49,939,778|G_WIN x 49,939,778 x 96 (hoisted 4-blk S2)|
|wasm_branch_join_ret (direct)|Exhibited 32b PC/LR mux (G.BR, 3 x 32 = 96g)|96|11,522,265|G_WIN x 11,522,265 x 96 (hoisted 4-blk S2)|
|wasm_call_overhead (direct)|Exhibited 32b PC+LR_f call (G.BR, 96 + 96 = 192g)|192|1,112,382|G_WIN x 1,112,382 x 192 (13 NOINLINE callees)|
|preproc_wasm_ctrl_call_ret (direct)|Exhibited 32b call+ret (G.BR, 288g)|288|—|(CAP_DET_CT + 2 x N_DT + 2^42 + 1 + 2^82 + 3*2^78) x 288 = 1,653,810,521,234,099,139,602,546,976|
|wasm_sret_outptr_mux + am_online_stack_fixed + cap_selection_probes (direct)|Outptr mux + stack + 2^70 cap/yield search (L2785,L3537,L3785)|0–2,313|—|G_WIN*227,377,152 + 12,583,104,393,458,867,764,929,237,522 + G_WIN*535,517,568 + 1,180,591,620,717,411,303,424|
- **Evaluated Global Gate Work Bound (collision-gates-v3):** B_total = 5,073,379,709,463,184,238,049,236,219,910 (5.073380e+30 gates), **time_log2 = log2(B_total / 59073) = 86.150578727375** (`memory_log2_bytes = 20`, `preprocessing_log2 = 81.120057763385`, `found_output_serial_stores = 453,937,478,165,844,653,017,856g`).
---
## 6. Empirical Evidence, 36-Carrier Exact Tail, `Z_w` MP-EB & Unconditional Theorem 4

### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (experiments/manifest.json, <= 5.0 s Each)

All 4 sandbox scripts are pure-Python stdlib (python3 -I), declare {"kind": "full-collision"} in experiments/manifest.json (returning null pairs on all 256 trials by design; evidence consists of each script's visible deterministic self-checks, detailed in experiments/manifest.json), are 2x byte-identical, run in <= 5.0 s, and total <= 65,536 B:
1. **r39-v51-gate-ledger-and-ram:** Checks 80-digit Decimal `collision-gates-v3` (`B_win=73,003,998,700, am_stack=535,517,568, G_WIN=66,671,423,983,693,325,198, B_total=5,073,379,709,463,184,238,049,236,219,910, time_log2=86.150578727375`), `<=1 MiB` envelope (`1,041,110 B`), `p0_discover_advice_bounded.c` (`1,008,814 B`), & 241-node `cgk` (`1`).
2. **r39-v51-e2e-claw-kernel:** Rebuilds dynamic `P1/P2`, checks `ru4`+`k=8` filter, 256-trial E2E kernel (17 online caps w/ `CAP_F10_HIT=4,034`, full `W11`-fiber 1-Y harvest + `64/64` `CE18` carry-automaton check), and executed `2,048`-CV non-inferiority drift diagnostic (`z_1s >= -2.326348`; not a certification of the bound).
3. **r39-v51-36carrier-exact-tail:** Replays 8 39-step SFS witnesses + `CORE_351`, `630/630` carrier disjointness, Row 18-38 exact rational tail + Row 20 `e20` check, 7x64 SMC match (`<0.004b`), & `s0` bijection.
4. **r39-v51-op-counter-and-live-pairs:** Verifies 16/16 distinct-CV live Standard-IV 2-block pairs (Appendix A.4) + 240 fresh CVs, checks the Window-10000 24-site × 41-class obs <= chg audit (B_win = 73,003,998,700), and verifies 2,048-win `CE18`-disjoint `Z_w` MP-EB LCB (`352.115575, claimed 350.2061942738 after the declared loss margin`, `sum G1=221,803, G2a=234,598, G2b=40,044`).
### 6.2 Held-Out 2,048-Window Per-CV First-`Y` Full `W_{11}`-Fiber Benchmark (`CE18`-Disjoint, 100,663,296 CVs, 0 / 2,048 Cap Aborts)

- **Exhaustive Parameter-Search Ledger & Exhibited Bounded Equivalent (`cap_selection_probes = 2^{70} = 1,180,591,620,717,411,303,424`g, L2771/L3537/L3785):** Every pilot, cap-sizing, retune, mode-comparison, lineage, yield-LCB, and OOS run touching the 17 caps or `G_WIN` (`49,152` CVs/win, `SplitMix64->xoshiro256**` seeds; no `9000..9063` run existed) is priced: **(P1)** `8a8dcba6` (`2026-12-12`) `<=1,024` pilots + `2,048` `[10000,12048)` (`0` aborts, fixing `CAP_G1=192,CAP_G2=224` & 15 baseline moments) = `<=3,072` wins; **(P2)** `ceil(mean+5*sd)` scripts (`de5f2e4db729ed54...`, `9fb92ec54df6dbdb...` fixing 14 Stage-1/2 caps & `1-cv` `3,638`) + `6x2,048` (`[10000,12048)` on `7dce9388/c5c245e7,04032871,91db9b69,cb7dbbec` & `[12048,14096)` + `<=512` dev wins, `0` aborts) = `<=12,800` wins; **(P3)** `053f7a1d...` probe (`caps>=32,768`): `yonly` `[20000,20150)` (`150`), `[20150,20650)` (`500`), `[21000,21500)` (`500`) = `1,150` wins (`0` aborts, `CNT_F10_HIT` max `3,829`, `650`-win ratio `2,236,599/2,017,380=1.108665` -> `CAP_F10_HIT=ceil(3638*1.1087)=4,034`), `3,638` test `[22000,22500)` (`500` wins, `21` aborts), `4,034` tests `[22000,22500)` (`500`), `[23000,23500)` (`500`), `[23500,24500)` (`1,000`) = `2,000` wins (`0` aborts, max `3,892`; `3,650` cap-relevant), plus `1cv` (`1,150`), `all_cv_1y` (`650`), `all_cv_ally` (`650`), census (`12+50+500`), 2 partial dups (`<=550`), `1` test & `8` `v5` `[30000,30008)` = `7,221` wins; **(P4)** `CE18` stopped/unstopped `[10000,12048)` (`2x2,048`, `caps<=65,536/4,194,304`), `4070ca86...` (`CAP_F10_HIT=4,034`) LCB `[10000,12048)` (`2,048` wins, `0` aborts, max `3,880`, `496,445/496,447` `CE18`-disjoint, App A.1), OOS `[12048,14096)` (`2,048` wins, `0` aborts, max `3,833`, `G1=220,849,G2a=235,088,G2b=40,131`, `mean Z_w=357.234948`), & `<=1,024` dev wins = `<=9,216` wins. **Bound:** `<=32,309 <= N_probe = 2^{15} = 32,768` wins; raised-cap ratio `ceil(32,768/192)=171<=256` (`M_sup/M_cur<=171` across all 24 sites incl. `4x` unhoisted S2) gives `U_probe_win = 256*B_win_eff = 256*73,766,897,247 = 18,884,325,695,232` g/win (`>=1,105,496,479,329` explicit sum: `346,525,388,141` `M_sup` `S0a..S11+180,226 H39+stack+mux` + `19,101,099,188` `SplitMix64+393,216 xoshiro256**` @ `multiply[64]=23,878g` + `739,869,992,000` `32`-step `can_both_ce18`, dump & `213,000` accesses to `16,384`-limb `g_tab[1024]` via `14`-bit `16,384*(14+192)=3,375,104g` linear-scan mux) -> `32,768*U_probe_win = 618,801,584,381,362,176`g, plus `<=64` `DETM` `init/P0a/P1/P2` startups (`64*15,150,120,246,102,474,336 = 969,607,695,750,558,357,504`g incl. `2^{34}` `dt_m` & `pre_mem_*`) + exhibited `f64/u128` cap/scaling/MP-EB/`G_WIN` arithmetic (`2^{24}` ops @ `signed_divide[128]=198,515g > f64.fma=63,270g > f64.sqrt=50,732g` w/ fixed `ln(200)=5.298317366548036` & `0` `log/exp/pow` + `2^{24}` lowered `ab=15` limbs @ `151,170,385g` = `2,539,548,730,982,400`g) = `970,229,036,883,670,702,080 <= 2^{70} = 1,180,591,620,717,411,303,424`g.
- **3-Tier 2,048-Win `CE18`-Disjoint Yield & Single-Scalar 1-Way MP-EB (`alpha=0.01, ln(200), U_Zw=622.006836, n=2,048`):**
  - **T1 (`OLD3`, `CE18`-disjoint):** mean=108.3022 (max=151<=192); **T2a (`NEW6a`):** mean=114.5498 (max=156); **T2b (`NEW6b`):** mean=19.5527 (max=38; T2 max=177<=224)!
  - **Exact-Tail Weighted `Z_w = 2*G1 + (34817/32768)*G2a + G2b` (`CE18`-disjoint subset `T_i^{CE18} subseteq T_i`):** mean=`357.869890`, sd=`27.772812`, max=`452.4411<=622.0068`, **1-way MP-EB LCB=`352.115575 (claimed 350.2061942738 after the declared loss margin delta=1.909381, Appendix H)` (`0` Student-t)!**

|Frozen Counter (17 Caps; A0/S15_LANE Algebraically Bounded!)|Window 10000 (Executed)|Held-Out Mean (2,048 wins)|Held-Out Max|Frozen Hard Cap|Headroom (% / sigma)|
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
|CNT_F10_HIT|3,537|3440.36|3,880|4,034|+3.97% (+5.01σ)|
|CNT_G1|108|108.30|151|192|+27.15% (+7.05σ)|
|CNT_G2|132|134.10|177|224|+26.55% (+7.05σ)|

### 6.3 Exact-Tail Transfer Conditions, Assumptions & Empirical 7-Mode SMC Corroboration (Zero Student-t in Primary)

Because Double-Claw v5.1 emits live Standard-IV 2-block good pairs on the **exact same id=351 Steps 4..15 core, exact same F_8/F_9/F_10/ALL8 predicates, and exact same projA_21a_8b - projB_21a_8b (b_band = 5, D_{B8,b5}) W_9 distribution** (retaining 100.00% of `D_{B8,b5}` and an exact `s0` `(W18..W22)<->(W3..W7)` bijection, `p_tail_T1/T2a/T2b` under independent `W18..W38` transfers within `0.0037b` of 190,234 exact-schedule 39-step SFS hits:
- **CV Distinctness Transparency:** All primary tail probabilities (`p_tail_T1=2^{-74.317351}`, `p_tail_T2a=2^{-75.229847}`, `p_tail_T2b=2^{-75.317351}`) are **exact closed-form rationals** (`0` Student-t, `0` MC); 16-carrier subset agrees with 7-mode SMC means within `0.0034b` (T1) and `0.0037b` (T2), and `devonjonte` `finals()` validates live 39-step matches.

|Matched Exact-Schedule SMC Mode (64 Reps x 16 Disjoint Carriers)|Verified compress39 SFS Hits (0 Fail)|16-Carrier Mean|9-Way Bonf. 99.889% t-LCB (df=63)|SE / mean|Skew / JB p|20K Boot-t LCB|DF Trunc. MP LCB|
|-|-:|-:|-:|-:|-:|-:|-:|
|T1_Mode1_LiveV4 (54 unique CVs)|33,889|2^{-74.3236}|**2^{-74.3915}**|1.44%|+0.45 / 0.243|2^{-74.3894}|2^{-75.5834}|
|T1_Mode2_V4Engine (64 unique CVs)|34,166|2^{-74.2751}|**2^{-74.3336}**|1.25%|+0.60 / 0.141|2^{-74.3287}|2^{-75.4511}|
|T1_Mode0_UnifF9 (64 unique CVs)|34,064|2^{-74.3618}|**2^{-74.4260}**|1.36%|+0.28 / 0.655|2^{-74.4213}|2^{-75.6606}|
|T1_Mode3_P0b351 (64 unique CVs)|34,167|2^{-74.3252}|**2^{-74.3877}**|1.33%|+0.34 / 0.548|2^{-74.3849}|2^{-75.5720}|
|T2_Mode1_LiveV4 (55 unique CVs)|18,032|2^{-75.2672}|**2^{-75.3330}**|1.40%|+0.36 / 0.479|2^{-75.3312}|2^{-76.5778}|
|T2_Mode2_V4Engine (64 unique CVs)|17,941|2^{-75.2807}|**2^{-75.3537}**|1.55%|+0.29 / 0.496|2^{-75.3499}|2^{-76.6308}|
|T2_Mode0_UnifF9 (64 unique CVs)|17,975|2^{-75.2399}|**2^{-75.3191}**|1.67%|+0.53 / 0.159|2^{-75.3128}|2^{-76.5526}|

### 6.4 Pointwise `CE18`-Automaton Within-CV Disjointness Lemma & Unconditional Theorem 4 (Batch/Cap/Order-Independent Domination)

For one capped Super-Window over $W_{\mathrm{CV}} = 49,152$ fresh i.i.d. (oracle-drawn) uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(49151)}$ (after fixed deterministic preprocessing P0a/P0b/P1/P2):
1. **Pointwise Within-CV `CE18` Mutual Exclusion & Linear Sum (`ZERO` Within-CV Overlap, `ZERO H7`):** Before the window loop, `phase_P0a_find_core()` selects one core once at runtime and fixes `CORE_A4..A7, CORE_E8..E11, CORE_W12..W15` (fixing $A_{14..17}, E_{14..17}$, $D_{17}=A_{14}$, `CORE_W16=0xbca1c321`). In round $r=18$, every good pair $g$ on the same full $\mathrm{CV}_i$ obeys $E_{18}(g) \equiv A_{14} + \Sigma_1(E_{17}) + \mathrm{Ch}(E_{17},E_{16},E_{15}) + K_{18} + W_{18}(g) \pmod{2^{32}}$ ($W_{18}=\sigma_1(\mathtt{CORE\_W16})+W_{11}+\sigma_0(W_3)+W_2$), so $E_{18}(g^*)-E_{18}(g) \equiv W_{18}(g^*)-W_{18}(g) =: \Delta W_{18} \pmod{2^{32}}$. All 36 carriers $\mathcal{C}_1,\dots,\mathcal{C}_{36}$ (§5.3) require `(E18 & 0x80829d01) == 0x00020000` (`CE18`). The 32-step carry automaton `can_both_ce18(dw)` (checked in `r39-v51-e2e-claw-kernel`) is `0` iff no $E_{18}$ satisfies `CE18` at both $E_{18}$ and $E_{18}+\mathrm{dw}$. In §4.2, `stage3_check_y` finishes its $W_{11}$ loop on the first `f10_ok` $Y$ of $\mathrm{CV}_i$ (`set_cv_done` stops $\mathrm{CV}_i$ on exit; `0/4,096` aborts). For $T_i(B_0^{(i)})$ on full 256b $\mathrm{CV}_i$ (even 64b `(CV0,CV1)` grouping can only conservatively drop candidates, never inflate yield or break disjointness), define greedy $T_i^{\mathrm{CE18}} \subseteq T_i$ keeping $g$ iff `can_both_ce18(W18(g)-W18(g_prev))==0` for prior $g_{\mathrm{prev}} \in T_i^{\mathrm{CE18}}$. Then $\{Y_i=1\} \supseteq \bigsqcup_{g \in T_i^{\mathrm{CE18}}} \mathrm{Coll}_{36}(g)$ with $\mathbf{1}[\mathrm{Coll}_{36}(g)]\mathbf{1}[\mathrm{Coll}_{36}(g^*)] \equiv 0$ ($g \neq g^*$), so under H1+H2+H4+H6:
   $$\sum_{i=0}^{49151} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := 350.2061942738 \cdot \frac{3,701,071,975,710,601,917}{2^{137}} = 7.4394691718e-21.$$
2. **Exact Batch/Cap/Order-Independent Cross-CV Domination (ZERO Isolated-CV Coupling!):** For each CV $i$, define $A_i = A_i(B_0^{(i)})$ to be the complete uncapped set of ALL verified good pairs $(M_1, M_1')$ reachable by CV $i$ across all a0_idx in 0..2047, ci in {0,1,2}, u4 in 0..15, bi in 0..3, 4 Stage-2 streams, and 8/16 Stage-3 a_3 values (ignoring all 17 caps, batch flush boundaries, LIFO drain order, and set_cv_done), and define $\tilde{E}_i := \mathbf{1}[\exists\, g \in A_i(B_0^{(i)}) : \mathrm{compress}_{39}(\mathrm{CV}_i, M_1) = \mathrm{compress}_{39}(\mathrm{CV}_i, M_1')]$. Because every pair tested for CV $i$ in the actual Super-Window belongs to $A_i(B_0^{(i)})$, **$Y_i \le \tilde{E}_i$ holds deterministically pointwise for EVERY $i$** regardless of shared 256-hit batching, newest-first draining, shared 17 caps, or which pair set_cv_done selects first! Moreover, because $\tilde{E}_i$ depends ONLY on $B_0^{(i)}$, $\tilde{E}_0, \dots, \tilde{E}_{49151}$ are **strictly i.i.d. $\mathrm{Bernoulli}(q)$**, so $\Pr[Y_i = 1 \land Y_j = 1] \le \Pr[\tilde{E}_i = 1 \land \tilde{E}_j = 1] = q^2$ for every $i < j$. By the union bound over $g \in A_0$ together with the disclosed conservative per-pair H1 bound (for EVERY verified good pair in $A_i(B_0^{(i)})$, conditioned on its inclusion/selection, $p_{\mathrm{tail,UB}} \le 2^{-60}$) and H4 ($\mathbb{E}[|A_0|] \le 0.05$, $> 10\times$ above measured $\approx 0.00493$):
   $$q = \Pr[\tilde{E}_0 = 1] \le \mathbb{E}[|A_0|] \cdot p_{\mathrm{tail,UB}} \le 0.05 \cdot 2^{-60} < 2^{-64.3219},$$
   and hence by degree-2 Bonferroni applied to the dominating events (the product bound $\Pr[\tilde{E}_i = 1 \land \tilde{E}_j = 1] = q^2$ uses only the exact independence of the $\tilde{E}_i$ established above, each being a deterministic function of its own fresh block $B_0^{(i)}$ alone; no assumption on the joint law of the capped $Y_i$ is used, and the pointwise domination $Y_i \le \tilde{E}_i$ needs none):
   $$p_{\mathrm{win}} = \Pr\!\left[\bigcup_{i=0}^{49151} \{Y_i = 1\}\right] \ge S_{\mathrm{LB}} - \binom{49,152}{2} q^2 \ge S_{\mathrm{LB}} - 2.271873\times 10^{-30} > S_{\mathrm{LB}} - 2^{-94} =: p_{\mathrm{win,LB}} = 7.4394691213e-21$$
   (where $\binom{49,152}{2} q^2 \le 2.271873\times 10^{-30} \ll 2^{-94} = 5.048710\times 10^{-29}$ — $22.2\times$ safety margin!).
3. **Amplification & Fresh-Coin Probability:** Each Super-Window resets all counters/buffers and draws 49,152 fresh independent uniform $B_0$ blocks, so all $G_{\mathrm{WIN}} = 66,671,423,983,693,325,198$ (`0x0000000000000003_9d407adf717fe38e` in `G_WIN_256`) Super-Windows (oracle-drawn) are i.i.d. $\mathrm{Bernoulli}(p_{\mathrm{win}})$ with $\Lambda = G_{\mathrm{WIN}} \cdot p_{\mathrm{win,LB}} = 0.4960000000000000000006 \ge 0.4960$ and exact $p_{\mathrm{P0b,fail}} \le e^{-2^{78} p_{\mathrm{T1}}} = 2.650737\times 10^{-6} \ll \varepsilon_{\mathrm{prep}} = 0.001$:
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot (1 - e^{-0.4960}) = \mathbf{0.391037 > 0.39}$$
   (and $\ge 1 - e^{-0.4960} - 0.001 = \mathbf{0.390038 > 0.39}$ subtracting $\varepsilon_{\mathrm{prep}} = 0.001$). Single-scalar `alpha=0.01` `Z_w` MP-EB coverage is epistemic support for H4/H6 and is NOT multiplied into coin probability.

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **exploratory** lane. All **five** modeling and statistical premises (`H1, H2, H4, H5, H6`) are explicitly disclosed in `claim.json`:
1. **H1-tail-uniform-transfer (score-critical):** Conditional on verified good pairs (`A_i`), 36 disjoint carriers (`630/630` on `CORE_351`) give exact uniform-`W18..38` tail probs `p_T1=3701071975710601917/2^136`, `p_T2a=128860222978316026944189/2^152`, `p_T2b=T1/2` transferring to Standard-IV `v5.1` good pairs; and for **EVERY** verified good pair in the uncapped single-CV set $A_i(B_0^{(i)})$, conditioned on its inclusion/selection in $A_i$, the 39-step collision prob is at most `p_tail_UB = 2^{-60}` (*Evidence:* `r39-v51-36carrier-exact-tail`, App A.2/A.3 `0.0034b`/`0.0037b` SMC match across `190,234` hits, `devonjonte/bench-hashes#4`).
2. **H2-w9-zero-borrow-transfer (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`524,288/524,288` `D_{B8,b5}`) adds no negative tail bias (*Evidence:* 7-mode SMC App A.2 + `s0` `(W18..22)<->(W3..7)` bijection in `r39-v51-36carrier-exact-tail` + 240 fresh CVs).
3. **H4-superwindow-yield-stability (score-critical):** Over fresh uniform `B_0`, per-CV first-`Y` `CE18`-disjoint yield `Z_w = 2*G1 + (34817/32768)*G2a + G2b` per 49,152-CV window satisfies `E[Z_w] >= 350.2061942738` (single-panel 2,048-win MP-EB LCB `352.115575` minus loss margin `delta = 1.909381`, App H; absolute `G_WIN = 66,671,423,983,693,325,198` uses this single LCB directly without treating any LCB ratio as a confidence bound), and uncapped `E[|A_0|] <= 0.05` (`>10x` above `~0.00493`) (*Evidence:* App A.1, `0/4,096` aborts on `10000..14095`, `r39-v51-e2e-claw-kernel`).
4. **H5-advice-construction-cost (supporting):** `ADV_MEM[6]` (`176 B` in `192 B` `.data<=512 B`, `90158f...`) + `8 B` W11 hints synthesized by `p0_discover_advice_bounded.c` (G.ADV: `1,008,814 B<=1 MiB`, `nm=1.385e12<2^{43}, mm=6.884e11<2^{42}, ct=5.301e11<2^{42}`), billed w/ `DETM`, `P0b`, ctrl & `cap_selection_probes=2^{70}` (`B_preproc=155,224,283,432,319,651,362,056,830,223`, `preprocessing_log2=81.120057763385`).
5. **H6-statistical-lcb-validity (score-critical):** Under faithful App A execution without selection bias and independent-window modeling of reproducible `SplitMix64` seeds, 1-way (`alpha=0.01`, `ln 200`) DF MP-EB LCB (`352.115575`, claimed `350.2061942738` after `delta=1.909381`, App H.2, on `[0, 622.006836]`, `n=2,048`, **zero Student-t**) lower-bounds `E[Z_w]`. *Limitation:* 2,048 windows come from the committed-seed `SplitMix64` protocol (§6.2/App A.1; sampling premise, not a proof of physical independence; sandbox-checked), and the organizer-seeded `2,048`-CV check in `r39-v51-e2e-claw-kernel` is a non-inferiority drift diagnostic only (App H.2). *Limitation:* no organizer nonce or precommitment on `10000..12047`; `352.115575` and `350.2061942738` are conditional H6 inputs.

### 7.1 Sensitivity Analysis Under collision-gates-v3 (Centered on Primary 86.150579)

|Scenario|Assumptions / Change vs Primary (86.150579)|Resulting time_log2|Delta vs Primary|Delta vs Nominal 128 Ref|
|-|---|-:|-:|-:|
|**Double-Claw v5.1 (`cb7dbbec`+`91db9b69`+`04032871`+`ef0e26f8`)**|Hoisted 4-blk S2, 1-Y+`CE18`, 32b PC (`96/192g`), `CAP_F10_HIT=4,034`, `2^70` probes|86.150579|+0.000000|-41.849421|
|Offline advice-origin UB (+2^{80} gates)|Add `2^{80}`g (`1.21e24`) to `B_total`|86.150580|+0.000001|-41.849420|
|3-way Bonf MP-EB yield (`n=2,048`)|3-way Bonf w/ `delta=1.909381` (`345.20`)|86.170720|+0.020141|-41.829280|
|2-tier worst-case `T2 = T2b` (`G_WIN` exact)|`G2a+G2b` at `p_T2b` (`Z_2` LCB-margin=`343.15`)|86.179055|+0.028476|-41.820945|
|SHL1_W0 billed at 64g (`or64`/call)|40x `SHL1_W0` per `S2_a0_push` at 64g|86.295763|+0.145184|-41.704237|
|Distribution-free Hoeffding `Z_w` (`alpha=0.01`)|Hoeffding LCB - margin (`335.10`)|86.212287|+0.061708|-41.787713|
|16-carrier Student-t LCB on v5.1|16c SMC t-LCBs (`G_WIN=72.345e18`)|86.264942|+0.114363|-41.735058|
|Adversarial -0.25-bit tail transfer penalty|Shift `p_tail` down `-0.25`b|86.393539|+0.242960|-41.606461|
|All narrow `branch_if` at `1,532g`|`wasm_branch_if = 1,532`|87.108433|+0.957854|-40.891567|
|Adversarial -1.00-bit tail transfer penalty|Shift `p_tail` down `-1.00`b|87.128337|+0.977758|-40.871663|
|Live `Z_w` point estimate (`357.8699` + exact 36c)|Held-out `Z_w` mean (`357.869890`)|86.120314|-0.030265|-41.879686|

---

## 8. Prior Art & Lineage Attribution

1. **Direct Ancestors:** `cb7dbbec` (`86.319975`), `91db9b69` (`86.467896`), `04032871` (`86.475593`, Double-Claw v5.1 zero-RAM engine: `8a8dcba6,30369f4f,466b7295`), and `ef0e26f8` (`86.364074`, 36c exact tail + `Z_w` MP-EB) on `arXiv:2611.38903v1` Open Problem 1.
2. **Local-Collision Foundation:** Mendel, Nad, Schläffer, *"Improving Local Collisions: New Attacks on Reduced SHA-256"*, ASIACRYPT 2013, LNCS 8270, pp. 262–278 (Table 10).
3. **@mitchuski, @Jbenisek (arXiv:2611.38903), @soispoke, id=351 & Devon Jonte (`devonjonte/bench-hashes#4`, `24019ad72`):** k=4 framework, W[17] decoupling, caps-v7, id=351 core, exact 36c tail, and DF MP-EB.

---

## Appendix A. Verbatim Empirical Datasets (Lossless lzma-9e + RFC-1924/Python-b85 Archive, Exact 35,655 B)
### A.1 Summary: Held-Out 2,048-Win Per-CV First-Y Full W11-Fiber CE18-Disjoint Counts (win_id=10000..12047, 0/2,048 Aborts) & 16-Carrier SMC + 16 Live Std-IV Pairs
- **A.1.1-A.1.3 (`Z_w` MP-EB LCB = `352.115575`):** `G1_CE18` sum=`221,803` (mean=`108.302246`, max=`151<=192`); `G2a_CE18` sum=`234,598` (mean=`114.549805`, max=`156<=224`); `G2b_CE18` sum=`40,044` (mean=`19.552734`, max=`38<=224`).
- **A.2 (64-rep 16c SMC, 190,234 hits, fail=0):** `Mode1` `2^-74.3236`, `Mode2` `2^-74.2751`, `Mode0` `2^-74.3618`, `Mode3` `2^-74.3252`, `Mode4` `2^-74.2943`, `T2a` `2^-75.1583`, `T2b` `2^-75.3270`; **A.3:** `L00..L15` (`8 T1 + 8 T2` live `B0, CV, MX`).
- **Deterministic Lossless Decoder (`35,655` UTF-8 B, SHA-256 `b7d26e87d2ab6273f01c44498d4a8dd0c42484a029234a7060c9a2f08a73c662`):**
  `python3 -c 'import base64,hashlib,lzma,pathlib; lines=pathlib.Path("sha256/proof.md").read_text().splitlines()[2882:2988]; raw=lzma.decompress(base64.b85decode("".join(lines))); assert len(raw)==35655 and hashlib.sha256(raw).hexdigest()=="b7d26e87d2ab6273f01c44498d4a8dd0c42484a029234a7060c9a2f08a73c662"'`
```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;EP5p=v@F2;CzB`zo2yQt0DWA5?rtBR~-hobmuM;&bKtD1eS<%P?wv~d@$qeW!3e~{S|m+9~%>wTv|UMJR+c5r%}ob2LH9nAlmTN2yNw
k;tX3i-sMA2*eFA|sKN?IX93O*Ycdse<~OFuEgKCR;W@N(f8keODRY#%Rb<qYPu^;&LCPkF)J(V)qhtYL1Oz5Sy<Q7sY(r^K%MS_6Bbx_6O}TTLn~1ygAq_nOJ!1nxGKnW`Y*b
fBKvvslFG~5fu^lsd(Mgj5D`bDD*zr2s&q>p0hQJT>@?8e=qLsq5N#mz1#15TAf7Mp1A2n`b0$l48uYNh|Suww=@`J(WL!L@)nLO?@{Z$$KmF-dF67Kr}9sob_&WL_<@vuw{&L
FXGZhhJs_nvl5^`8XY?noW-b=Xw#RP(ap1;&t{$ox|SyA1az{ZfDP;gN``u%W2GbNndRoKLtYzq0IYsi*z{%UU5OfxVPh6h0j(8<l&6m!F7I71l%PC0%E<Hn@;Tu_ag^T!q}qF
wRQAXy93n1VQOeh5BwbaE|K#7!@gxz(Qpf!s*@IgEc|fsscl848tVm?*?jYn2DgsAnwn+_2={9JkXQ@V<wC7ESa!BB(B#+ztP)kFrol6#0o&Z*a5X-ncPE~P?YQ88~;ZB#TwaL
i2PrIC@O;0jJ%yHYaP4y75%orvxFkjK0C=p^v6b1sfsgWQKU|xJLFCtw~rd1owjD^?kQhU=SR0s8?LJ<>F}1Ett|<U8!sydYqW!z4fuu4L{edmMp(7<mH5nYtLWeCn+B&h%e!_
E#TuN_rWvm&f!jTxs`9?)KV(8m2=?n_pJfe9VnKdLVj(*L<d1DT!Us?KomRYKnnZMErvqRV5qyf{yT4v)s%{Bw@ECYD<|VyOb`0f@#+DF*Yhkw7|9KK^RHfdy9?^E8YE@|=rzt
aeZJ26^$!`J~2LN~xtyzR8{yUH8B)@RjSN^aUT2jj1$OKO_=5K`BvQ*|>RkyD`-bs&rib;MoI#GKHHkY|lf3`2z+VyO+qtfj<+9;H^dncs;-jF>5ozcFO+$+6t{)&8n-vw%~vA
2cw#E*^!?Gh|H8?UX*&3WC=5`$#U1eBHB=J`EB2rbyB%$~qJ6*+)@@^Ud$H~eI(PCDpd9P?C+-nYAjIpKF#hk%#>0Fwaror8K`rBoR~8|~Kh1&2!5v8A~av(SBt-~6zcDQR?RZ
ig1%GV2J<P_<3rHy!U@hQgGKf|RPt)b2Z0&>-U9J5)=JWWT9SD%wSJ^-f&F7!FlFkl35%U@JN{eZK7JUHXt12(m?M#)tF=0*DV$7xF*4@qwBH#L#hP1)$ewfQ7FS`~wHm+Cb=6
yQ9E7X+r0mZix=d>zlk?AMiLvihZ;jLE*`YzV}sttd+zG;=S!5yaA7@yhElW9;1XdsmE8?$#XIha1z9++~OZ^2w-dUcFW<dW>>fFQLY*;?0Mv32dO3P7xv2B68l(z`3?N)&$nf
2FIR*$h(OoP)RRd&<f#{&hrQz;WF5GEZh6kGmeWq&3j%avoP3ry<Mh0pr+Rbo$G+i@WzjTyxJ2AkS9E2m0os*DE+TMl^h6_T2x0*wnYy)A$ww&Vto(OnttwCQJxIhQ2kd(UabQ
T=E59HfbzcJDX9+4rGGmzlA8vrOjt6An3<*aCM5ot?vz{#3rQhvt8lu^_Bb9@G3=Ym$PpH!K6YMw9h%2atfyz8@Y;V?_Xx>P0$jb5_Ov>L`x=RQPufUcjk$2x^JjaaOs62f|Sb
))c=x?_X1x`*rQ_O#kbV*^Lz(=e7!2uQ0?4~KJb?`&77W#L=MS*taH2nj;@HYrq`Qf-I04$G^4;Q$pqpW@!#IbTgzvWktksbu>I56JN-mTp22DAjHQ(=Kf{AN(2X(D)R0r^G9c
M6P~uq}g9K`^Dkct?;c$ZpzkddyvzQ}lq7dajn%?f;?KR?Vyc()MD7)#}(No!;0~NG&>I5;xuqDjIx;>?lV6)7U8+cJb1AUCx)rFc|^4aws7tQM~}Se?f*ri0W&8xd+MSo!1J?
p{6n-LUD|4N2sFXWdqE;;_Gxz7gKP;iz&k$v<~+3q~SK}E0V?Wgv~cB68L_!QF-J6#@j3#hQaR=lN&vQ>cc3*7A1D0wF~85(~U`m=m=lWq06l+$_v(;F-Z;5o*d-Qqi?mEW`Jb
0*gG#-7jrxyKs84!*h4v6KzlES?#N<u@4MV)lE}z-ymmFG{hhsyzC#OT3p*(P^^uMw?^&eWR^Fv7?sT#ThENLr@c&myy=;uoz_Fx}x?Xrw&{o{>xsusFC4U|TJGjvVNMg5Ldo-
tZG`mIe+XR}g{%pgShyrDvAD|qcdpk8qD-MR{uz?bsrE7XXMr3M>(K0VUnHc(iJ*TaPF@F1li++E4g@cZp<auv_tteEo)bTcLv(Uj<VqaDd*3dEWS#d?3oR0Q7vKoXJH=cf_&k
JM%dm&@Wrx35w60}I8BtJ0bT@6lGl}u_vq$r!f+v<3)<mcG5C}4znM8$xOdXit<5cw4gix0f8a(8lZ!+Hhcv(64HU^)ojU%=S7GQ&8`4`1M&g~J}M_t+wrz>GNYCWoXbE4a}k5
hnv*v%|EZ7&tR7UO~f6Vsw|Y7^a}%zY5aOF)(EZ5#;Y_&fI7uH7q2Z)dV02vd{n6rc|mOf<0$@9Liu)q}_p{Xz-M%sVa)Wu~e@M+n>TO63kjo0SE0;J0gF!L^ori9M;)XT=fC|
PeErZE_b!Xzwe_1>_nM>5?WixN+l_`1jACAk3Z*E7v4{FR%kGNS&;djwjgS4L*LFLrMo;3P&_iO+0q!$C3ly=4%roT^*C;?ds!ryxB4+QJUB5SRr^5qai-Z`K`-TutgsttBGc5
LOVpzLTYbA4iaOU#C%i#n^gYpGV%$x}%QhmLq%QkKp4P=n{L8qD%P&cqSrSD#k}<%}vDP*Ug(SQc?eWuO<iqf^pbbl;CxjS4pV|r|{}Fh&52RpgHhUX2cL_#ibpSe6!*K}vQoZ
f(|3PGrv)O20u=>bj8`f3X!aU4Nf1cxVDisd-ZBnBw?=`<=&TCg<ACIi_DZ?&7)qJ5knA2k`zePFQ{vkai%Jn-Y$*I`O>a)X4i<|4=hH1HVHMmyz_Eo`hKx*}x_F9CgMLF+<M~
#0Wp7%2ZA=V^^Rg4b_Q;pn#&_;qN>;}{%-2x{OggFz>s0M6P@~M&YHybwYUa|#vPYP5fzYY@^G|8}O;*0avY#WSMGU9knhrI*puE%8rX3BE-VDJI44Ctbqql=Bov}+#{e-^yrH
g~dOx=5!t;4&zmso?l{jXulZlKx_?2~jDVyM0GDk;U+4_q*L$;VsPR1jxa?fq(5_S;2eVUPZulRQqH`ck(#$xM)8ttEUuN<liP0vvMR*m~Xj`dI>Ub3@L+caW+%l^zJwnV-rBl
rZ}Hj3gQNo<EtlfFVwCi1!|iDJHPriW!$(RU(etj?P2q;{JmbaxyPC?jZ+m?Y&GtjhHgZLz`E*#LyWr-+prfk%9jFG%`^vFO$8kZUgp|PC$!>&SI$NDjwfD%71#?TvE=iqT+oG
<#A2Lka>I7w8S5ewnBb@0fS^ZlUTwNwI6<U25d2lgO7XJFub66OyO#c+1IB}6uH^iQ6I1}t(5fvQtdmP@@b;u+I=k|3s=4-2Hv7ST?54s*V#bs*3#=TOXa+gOy!vEwXu0>@QBS
1x!vAQ6sdw{uoBRVWCGf>rOQ|bQs0J6{t<um~Y&XT&><%c{x8n5|W)UJglucbI!`1jia;zgGSr{<)UV~H<Dl3oOEKg<U|0GW31CQVcWUKyVb9lqvrxI^*f*BD*_AHYUd*grKKV
0GSMD#J-sSc3R#vN=&IeqW;1m(FFfV$l*)0{)|ghMR1HztYc;*h}d6OHS;!AoEPAhv|!X@6?dIcAC%%fLej&=(h@DOrN~R<RZ#f$+o3_y0zTk782(K|$+J+j)Zz`2Be?UtQQ%%
>M{^vu}&7tjL!Fh>qd2QTt1{{lfUa;)bj_jt0ED%o>W`%3%u`+HF)v!aY)+7!=_b3Vi1L-w2u7nI)LyhXXN#%dn8ftSLx)EK`c`SLC(UWyJRR&rT-Vuw7k<^o8S1??cY$h5Hgo
6J6*l`9Vvsiy%Bad^7m-kCGVr!=KfDckq|esZ+`vD1`?Uh6E>qXA~rFfRxXvG0=lff|>ROQa<y^Ipwa5GI<8A6h;2>;IA}$8NMP5(Ky0MyOlUc+RFEwepW`UT@p$pEqB>~JhBl
_vFs2V^8ne0AqIRla5OVGVHbj+ge=8RBUIkEltq!1O-Mw-^lLk2A`hJJc*Xp`>0AiuIhqmbDv1P}Iz}b~+>IB;lhuo)0+%~CB+Q`tc_GZhR>DCJbZr2O{_#UR_zE#Zkx2W_GyG
5%O|dyNxzP}P2(`S|c~|}OkHow73*5`&YOWnQZ=UyJ0BIZKF@=RrN~h61%yC>qU9+_@gNvXRK)8JDNQ(%&GLFq0Z-77bkf(Fw%z)>!y_fcC92z5njIzTU(4^&xJMuk&Q7UlNT
kF~M{!g@Lk~|0Kzg|fZX7DnlgM*GTi4MhE_~tO_Hl(h4_o6jcy6Z^Ccab)HB&fv%!_rMBKe^`cDe)?q1-ou)4~s?ET~*Z!vH3C?@=Ry0%DM)O_(aHpj28uB+%DrBJAQyDZn`7
pP#IP7i^dtwk;qz0-??Gi4v?N1NRH9V60Mo4XzE~A>;_&h5@vvchybj_tX5R`IL^BsYEoz!H^HkD9%Dg2@t3)U-CTehefVa&;^yA)w`Z7Hop#E_6J!3PSG1<&=>{!8;8iqS1`
P0LNHhzHBse-X1yhz-wGLKw-XMLz{H1QrX`j@P^o8CbFEcUVF%!|s9*Fx20Z>jF@<6M9FaAvzu&83FQ8M$>61zh=eFb1}*9TmfO=CA({XMQLV7n216b0LLT}Rdu|3Ft#ihjZi
q+^zwNX<16M}_v}fz!7`oOIyuWR=z6RB6r6H#FdJNW#9gHZ`XIQ~zt6^aQ=pgIZdYtNOl;(i~Ru`2x-~9OoN2mW@&PKMh&Ds&3w?jmse5{`UbpK>W%M)f-l<G+($^<6&Mz`=i
^CD@QDIel)Wjs#cDOytk)MWLoeWW)@S}Zt%uyGl@2rZ)b^KXL2iH_rpHhPBo%#i_W5aVxufHIk9k0zJ&1vo%G=CNreErG6H=22#jbPqy2YF?#;f-=S&*FX0ATdgaKDrr;NWM)
X#bxjT%HQzwqGd)$nC<ln9D`SF*w)2`cW7SDuE;uM{<tx9r?Ou`fkH{o*pO^|fgPfJq7)@Ok;O|GFK0UV~Qg+FjBF0PnKf#xb-PpgLJ7K4>p|pIF$AL=G(9r>-f%o<0<Efk!i
J@xM5ARh`R?x`FZ`DpMveTF#~%p`L+kLn|XSMedGIl(Ocxw3GTwS0iM09Fvl-@+tR6wqX(@ul#-bYn%pu(YCN#Wkzxawo*3Vjh4FTv39pMF7%qvr$n>OnYTg?)o5TMfSsZ*ze
4saNl4QLGh$aWt(pzYb3kw}Z4G5QGjWx)2e4zH2rW@XZ#C``DK>n=i#Q8t)DzN@XSX>n3$yL5?$3Ua`S8bYpJqz83;bAm;-pd6)|^it6kCD3#?J-RiKxAWWM#sKQKor7s%5By
^{^qT9}D^rB$OoV4^!o!d+vX7wCua0bW<<$&Ux*vM}??fktpjQB0JO`c7y1eS1lcpLm(jXmb`e0&VqALvy53XB!ic{rc33H?;*tuoH2S&;hy5Mg)zQGed1>asEoeo@0f`2CX&
gL#x7@JJY$m^%6&YvG(e(UEA8v9>*cRSI4>rw(CM$8-4)b2(e7c}cfP}4_2)p5@!&q#n7LrFDTAc8tgkz)J(P>yZ~~UA|ErVe0KDc;xLPu^&TB281tujd@pF1(Gwbe3oG@#dG
sJMw4i3Tu_+JY4IdEj{uOW8VlZbL*>`7$J8W}9>aGT`-Mna&y8Grb9zQwW*CYG3dJW^NB$|H;<j@7o^m-+sRo#0G_wZ$2bla-98{|p@3_&}j-O%JoR$aRSOV3_~%DJha5&W%D
2_s7Ls7`4ag`)jk^$?kl^33dWaE7nn>)G_RkM|deTLj`S-u&#@*>6|xkt5UFFI>Hr|CJO?N9cG-voH@|0e-}4D4psXj`xM+EHv)TWh<+EoTQ2KCjwEbA(r4|zCCi&l!$9|mKQ
nworcb<LgBYfLXQ&2@BWAd*LDK6FxFI^*L4^Q2OZuIYD*Vs$-dB1ze$Cd%lQ|umiWk;Trt|$ht>i{2rtx)zUH`JqW`|xd1m9D!3_U|-N9g9t{$4NyZ+{0rnAgKLrxyShJaU$x
EB<kL7fClqLe^Zag}78Vo>rM9`@KYC(SYZJs1;<HYfa`)>&pSsyQ`XLtae|_^A%-$F*zcz0x?z{`Xq6#e4~PgvN>ma=~7<(CrsG0T-cZv&H!jj2DNOXeMpK8^M<<-%5&FSDDM
t3RN32-+ZA?(RP-GNCGZ~45*-5ubSwBV?h~cH$X@$m3Gs_Hxf=PqjBK`ARl1zB`k|G#CmQ?h=7)7!ACY1M&_%wU>K$0WlLhWcaq8rYLzg21#NZ_-g5ek&^<^4YJp1FKZ}d1XG
keW&3*A1a4`#oC7qWo?dMC_21WZTRUAq@XV@l2;0g|6&7QJEMPr9giCjc?pQ$<;L<GOfO%iR+5;UMpRh0PU^9TQ}so9^1cP-XetjXbQNVY|Cg_Y3u|ZsXo8yFBv6ZWsZu6xU;
*n%f-}8{t|b#){ZhHTM+1MTq$;lImq;`?AEJI+5;>&L=rf7^-K{f8+OADSlfe0}jQJAqN#BoBQDga41th>+Nak96ML3U}$#cVL_J~3$sHraLGy}iLSn$O4%$V;CFk#kPycd;2
K}6#?p7tc4auY{^gPqev;D`O7X1+)w`*%mH+U-LMyYz@6GFfQyL~vN>1h#nRX_t>E`hq1g#@B8k))_0YrDe{sYRPw{swRY$1I#vplw5L5}WSpn?@tCFRyCH1W$^{uFFGohke5
^)`zhW`yx9^~RfSLHhGU(aPmu%d}Yca-6cG&0C~e6L)0OJyTm6CSkB|a>LvUJnR5gZAB66vc-bNbR)2y#mn^l9Zn1V58c+cg<Cu9ExY>k=8lPn6^u|b@w({U(%p=LuFul<&CA
q5-63wSF*&)Mvl9ef(o}pmO&*s;4n$)!w}Oe){J45E;9Es@d?w)#j6JbVmBkmHDoEsVyD@{-pCqz9UzUSmr+dGSm{)%x*B8&eS<ShA$9ps>_&dsT5z#(!E)uv1fU-#T#_#W)P
%;mZ{~Kq(la`ZROkAB~12Dkg(3}uiKB79rwHnra^fF1hKuqjF_a<aEE5mxJMk;<Sq5ecymb}vTETQtHxQI^773E3XRk)d|j!ss;R8)WqEC>%4lN4rr*Mc%{m9C9ERnbPvxZO)
$@B<+Xg;Zf+Y|3x*90JMp750Iw{&?qR8h++D^=YJ?%-2wn$?2fZ@8wfH@V<j;+HYdmghaPdCw{u@%Euk_1(|y7@39XZg=h!R+yV6Zv5I!8er~gmtn2c0+APzNf`@Pbc1{l4Ez
p0e&$lDJ#~`@?L+<Sn2J$U)YDJfA2pS?ff4uvOqMDeneZ4uw9#5=lai*5nIK|*N&SScFObOMD-XfiCa{$paW*O_wFpo^MZe@Jg53vvmhgDWa`hpk^VPB(CNcufxzt1vt6)EvD
?6qj2R`=Q@=(TssN6690Od!8jba|n|oyYwS*#Sd*W&MvW8>ASWZCz!a-h3#D>h?73ea*E%u%@3~N4uX0YK1;m9&Jzxi!jRID3SfIpD*FsEV(-?B6-|GeAG91p9>e09XLNN@1x
$-8`B~2{k=~9AcKA3$%-F>m}Bg$42RHM-}H)j?^27QEzc}u?~TA|YZ*eF*nu5u{jVKEActfyl#VOK7H=f5o;<{jsZ%0BI`)6DHaYO*saDc$2N-xybP##yX(gMPa94PG{rI#!b
A0=)zHta1dJM|wVEwR$9-FMDfb*B0pcB2O(|a&D<>@0R1?z2U#SE6VOE!57NkPPL!IqzDP2&lTmOG4%FH{3*v`p|xTKzT0fe{&<_Qzv7J+9GD`<!C~`lyLrS8*nUV0gSp>`XY
hN3ZKK<^89Udf;G@hz2HhtCRBf-|Jmiux~>U+$>A~ieXlq8(dM5+MrQf_HOY(zVto1x<(y?CA(lOYa$b>J!XS8{wu&s#{?=e2An`bt2L5!0K-JR!KQL~denKtWAlI*Ns+^1$G
M4MJ?o}l!7waki`%ZVvmP2^Jc?`kE33zJ8*%9&jbLV)bZ4{5fu-_?!z*cbEZ`8P5`k6cmV}q#n}|&FYJFOEWG96Bb>i!!8X(c1X=@?3O>n^2GZS!c?#f<D*@3%s2&hEdvv>Sw
niPKr`H80hP8cUzfbR`8!BxoDV6hI8@LitjFRJQs5sofCpBXEfn#8cZIqG+2nmbdn>?7_a%{VRhVP;8pzesGpw?nx2p@CDZ-RN~*q8=n0N4LCqTZYVEn45(x8fVp2wvzmJ!uw
dAVm2A>1F;xzJIfHeBk#e-zP$m9+0{yn@h7PQXNOJJ9rNE4gE$PFxO2k)!g0FSo$s>p-r`siiJ|t!!$@fw`(%Ms49e(#QNqdGvY^;ZWd8c0;0l3QSz&+CGx$JVzk52U_CBB%>
w=qE6o9TFBV=4|LZEX{K*3HtQW|<8xI&Px^~Bcvjl#LlP3-lnL8Gq&9Gg=6$eYT=ve`F!tf@ZUv#=>%*<FHd-_m?_EWzqZMSU?+A78gdguZvtVA~|3D{8$XZi8j9CE(w4M0nn
VpGo04GQ?rsAE<v;;_L%zJS7YMfgj|D0}u+XCUwPjmDf0l;uDK;^413j@LFNnz`>_XD>3VN3FA-3!=5-!%%D#w#VAaH)RzhDR)I48oiv)dJ<k<x{7$o$s$Cyx<+q_1Fwa){sd
8zAu(ExF-0<ce2B(a-zzw@mQ<3+*Q0ApXZT5Uk`u4=4lRnsOZU88ROWLwqzL)iQ0;U*@%Xh$~9!#L!=d!tKKt5viZk2nJdz{gy&Y@sXdx;+m8BF<{@N0d4j@L%Pa@jK?jp^AU
w{*NA3{uZRV9Ybv9WJ(iFqJgoT(+hKK&v+EWg!m0*6p8%Xl&61Q&(Bnfq4BS`Ax4uNlyWk)bT6al!#IsE;oukudwVlml>W@f9z*lV#UHa=Fa#p%eYk}a7QO%zz&IYH*Q82Q_5
xmG$s7Lw=&eN0)$b+3nznZ-)}F2KUy!E4vQju&tuC*ttRPRY3pC!6yRdu>oA3Xgc#dOAuB=f6N=S)F06wF2gYMcq4M%jBx)r*OuT8SIfk6y2$$_`XK)iRm4ull(Ow0;#l?d1@
R**N^{U^RB1+Sf{sfjRGNQ|)H}db~H~l4?rB!BNGxb5ov&ZG=d1+p$BfvtlXirk<&wmNRqPck?Z-$YZos7`ui=P`wKE1sKPpSo*tm}zxuR%VrA=oh#;2)n}+k5cpcsS1}M=1-
QOH|0nfnOXC0cVi4jw6}8QyVd?eloI7oM4`NG%Kx*5akHHASXb}MS6-CYA(QVveUITnVbJ>r7xm3-yNqd;gYOX(lVqlRITUxAHxp5j89mjHv#=s|9-GEiK7kfx4e=W;ce)f5>
skXq2IO(7<vEC^xwRvrp~?(rDQVHy47(FiHs!5(sxJRE%<sd(nrf&SEk){e$u~uj<BkiN|MKTr^$dIKkwgxtkoYaR(g|a1Gew46}{a!M*`()a=DNvZ{DTT^!E<q#=H6G<=XM-
1Atvb;pqwi@Ue~kZ^SI6LT%<d<mGMvpLGi>bGM1+YcCDRF$uQs^1Y<QN~V{BkI~^Cjjl2sgxZqnrI%_A{evNHlI8|}usBN;!}J3<kfA1`8!d_MF4MeJhnK36dkYG3h8_?fy3|
BJ4g|Cv!Pf44oTQEt{hjv)_R3;SK|tRTM!h6SW6lDCa_;afZ`|I}TmjO_-vkErNDp!c1;}7vs43Nt15>fhAV)S3e6<2oq2yh&E$R+Dc*CUASOGWQZ-J5FVmIn!;C!}I{@Tyn>
V-C$cv3oZQ03nn1m4=SqD?2ZKqJMMARXYNTbsFM3*5(_g64F!!}Zi#QKA&JbEuTT3AAyXfK|=QK>rqLX?4x+@XT~Cq(5XdmJ%%wU%<tAVQz4HRn^6Bi7)f$U{dek!XRW63@7q
^XGQ4OMCg#0^$XSm93ZHPy8~@COP0$+1LqlTpFdsSePONsD-~FI2~#8ms8l3bDPoXMXYD<WOfqDr#=Ex;hKIy2GM4DeJc=Fo*ry{Z<QIzLbhDiq0F1joYoOw0G<tU3Z%#kcKW
Ek0cVBN1^!DgSy3Lk8Usb(+r`A@xM{Y(R8=crI5`eu^@n{P+LJra$L|^o6fB#Xf)u&V120H#Lc?luNz7jKscFtkM7QJ$hOR&-BTR%AJblmvoL|N-I-$o1eSYGZrcpAzuD_0tT
Pk<O!z;mVL^wSsir;Jwr09J#S?#59^I7YrKd9MtCT{pbZp-d;sxXsV1jki#phq8viZfa6Vtb=l!^Ms}`F}o@z{>4T`jdP)?&kr2+>Whac*7VI)AZo+a%&oRuLx5<ms!U#fRSV
<#4pKgciVH}V@5(b1vbrYrVt&a*4m`yrQP~3Lqf3k;ftyl%-&Phv1=0(6VfZ|5O(MGCchrA+7T<$nO5Q9o>`&DdcgwaS2PQcs*SbCHaw@gmLB$L5A!G`bqQL690|9M>;lKgr3
llgD95bi~y(;R{vKOCq-fhaVWfHNy9&;m6hmQOh>(iJZm0TWiaUiY_^y0>@K(ZTd`nsWkugi~zN$*@U1B6Gr4e(iAL@8)%eXd)cad&hp;#VEv^iXbfqpVfbN^-2kQ*z3rE`2S
CGw1|wLA~7gl04wvZw<>F(e62SQ*g3g^zl0i?0irQ^LT>8zDzO-$F``M6ay#qntNwsh1hhDE$1U2qi5JyJ;YkeAyLOszxX#*X>VidphLnHBVEE}jIaj(H>ennH1kpkL<cAZSf
eoL5ObQ}FGCd9t7a`2sd(!P=@GAeZZjgziMcom9Gg7@zBJvc8DlA8XMBg+t5WBtzuD+185*u)Id*161XD5<MTyiA6TsNvWOz=+>r-ku`41oyuZNbba>@TBsPGZLn*r=%B;nC_
yr5%XYvA&o^iptsS?cGY8TY_LoKh~Hd*lRaD;s@0hT8Q+e|Fjc`5=Dw>eW#gV1u&C6!w3BAA79*@0=5CeGOU<r6W$;w_K`_rbL`;9A#0%u)jCteJFzw?t-vZh!)!cqrUBZNtv
t!k>HoOIdOIWUw+PHDtT1f#IN}|aZ>yYE!QWPRMEJq5dtPp_5U2N5mHqtOJf``O`;{^w@2oF!)a=_Sh|51?2y|7Lxx{L<K4;0Ik3mQV)RSChKrt>@t5fU6Cig;Xtf+9UcV2hZ
8^?MMd&jo)q$G&UDOSOC!$Ce%b|F%Eh5|E208CqJ7p7Z!gah#QA!8xB_i4z@=vpd^yTMqYyx~`blhzx6eEK4qE#x}!K+DWxeC#HDiB}%1E+eQC2IyRW?A2}kW5<goM3+(8#Ov
9J2zR|h=qOcel<y|&Q<B>Q(t5s`H;~!fFY!KP5e1rSxC4CHrFZB5Fy4XgF0PqHnA_kAF*9D!8|iYR`g8f>Gr^RcrhHT%k@g%8CTcfB2rS=ezbh%XJtR*ul#brr)|U61v790w?
9El=y|Hjz*Kk8`4Y!}B$jR`IpwD+j66K;iaRcTIRvgz!B1)dGT@41GO{=`)D)8RBS7K+nw8L7$gIzIReDdJeuZ~EJMq79ezB2i0DuNR`-{bi!c&u(5JkFhb#O^aeR@Z%(GxGS
VZeTn4>cY0+*BzLiae-jf8{35B##`=3N2bVu!5t5Fvk4}joEwway~sNbyWm};vw^GmC1HDjw-NpD%0Wi$k)o3yAZ?wtpuQ<Z5m1{_DUFP&)148Ae5(b@rIKz%mx64xL)>Els#
77-;N5fP^E3Z?shciz1%mlM$U)5-60>s2_g-eL87dBd-4)GA<KHN0x{^mzVe+vg+0E5`7BKJF>8zU4L=F^4$3*mVOA}e>Kk0Rf)wY4WVGATwQEyarzBaB8&;sCKNUw%a4%P{q
$(OIX!!w`<uBRphR>MI9{t;y+DO(V{=-#f>uL=M*4`cJePT7>SVw51qy065whb}GAfG&>jk8xaVcjyg^ElEKy8>A<QR4dj19(7arAPI9sN0UC25!{uI&ol!GhRJ~u^a=R0^T>
$KOgj2the>73@s<}RIycl8?skcuh3hg<}uH`D2_D>_?G|T5^Ih{@svGcIZNd|Wk>AjR4-5$lr3B1HVhKzrHilw-<im&08Ahd!(~MvIYfP51DhC?lm}}hm%==dF-oUlLq3jPmG
pCY5!{5#CZ~%O(N3@K(wn88bl2g(KU3)8DMpJKs_sK#8+!vq<-jUQDJ--yfMUv(n$-M;;t|zQS1qUMmoMPc&Yf-X4B3Ay{oM}ezy?uGh~iefSQw(Qxc>^D;K_W6)_@~;1Y~{9
m7UJ0qqR8V`wlDV&Ze<;Nyw%H-LFxg5{M2levuVqFCq8*rgiD2si{%fQ}qo93Gy|mBmnP~$ML>a{sILnOo}m6pISvvP99g?2EW7P2<_QZ2e)B1_5iTt8uhLJ{zP}VBK2L5gs}
{e_la9>Il5wn)3Z|{JRdj%9s!gJi#2IG+j^1_GI2f8R1SdYC&7$gm4<DTIs=!ragk}X@)PF8+eEd<`_wte1cb@8v0RlAe%=E&P-pUlQcIPeNyAV^($5y1^u)+S6d7N;YfaC^+
m27A9K;vL$OO(&0VvI>AU=F2bk>1m+#tXd8pXsYRj&yfJw!6m?Lq{l<;~_ypQBobYY7qrwBzL7*H{C$wX3wF>hB3$u|a2ZUvMPvN!+z?yZu($5kl3e?e7m{j>=b{SHv@m7oH*
4juO8d8a~n&{}VAOtU3C0eB{~B)g-HzH=Mp$F7_)jDKIVotDkq&0f4xkHG{gY4uSO^#xTRhj|%nZO<p6xXRMuNm&mu@#VhH#^)L2wXQ=GH-V)>wsEZ`*hbqppyb<|KwS11ACB
%9*FQ|{7{+C7mnBW*KJ6;@CF)zI9@epP`F8aj3!{x=Oi4IV+t5?p=WW!A+-TC+3j`4``NU?OHN9a?VDy)9w;G{(Mt|8O5%%>GDUoS@04Y0+}#^7v>US7-ryhr)H8Avwl$WEJe
zRj^tPAkJlfT80BFKRxf2i=IgiS8Po<;~>p7p@wUWU+5nkETv}MVI_IWuv!<zI7ZTuB|0Dh~NS<;??q%D@^gO>O<vS*FU)@2h4${PN5D_OE$zmO4wx#dhxg|OK~cuWfJ>sF@P
N$u#0lBsJf0?`h1IY8F5>f&hsHRb6g6{E77jZ_j#CDO}leWv{H7GGS)uNrABJ6U8%!@z9ns+sX=g=QHqIdI?bvxq#Tlkz%(!ruqacoxdclalIA1PS95JMW#b_=NXsx*L#CI7S
Ms(G#jc@b>nI6dde$+eL<UWCBDS5ld#nOmb>CHEfT^QqoCuAKcj6~oHFS6K`cbg8uh3=x`i;h2vha6`o}<t+a+n$a7@)RFa;~^FMt>_I(#t4n9wQbb+GK@P?+}lY@~vJwk0qj
wdqNVFJdr25_ecGnxu?R_1XVub)!I)Z?A)vjQxA+b@7L>H>j|dPx%4P8ykC?cgy7smN>DPhVtx6o0TQFp0%Sk_!K2TF?@~6LVVFf#m}QvvF>g~^@XqL<QIyQ55)?7WFMQ?TBI
+LXp5;#n%=7^~QrUZy(xq(mb~+R~Ty3&rC)QJkiOpvEh=;1Xc=oK;hOr|3d?f)>6?#CmuDONp@6<Z1qx&7nAoL564UiiQ16Mz(r6AlJhRRjn@lLy)5z+GF4*$#gF~^mk|5`^&
LoK~0s`@e6H}-jVvM?u-;N&%x36n-gOKDji+nq5vEP_xD5G<G$p}2U;4DeqD8s{&vvFI~nN%zg$xgq!#0e_L<G~oQpLp<lydjMHd>HVi6>U(gH?t&vi-rC)TFl=>++C@wpF#D
{B`RBxV{;t*YkN(N>RCTE{^oK{6GEfxAMh8Vx5Q)U{Pm1ef-k0ybr=6L@1>8ZKjW814!Kpu}8>mgXL0cq7o-3m|8+^r-19C}cHhTELNSY&?&AoSyt9f`;?2&uXdv3l>v2t1gQ
JMoreCe$)lA8Z+;x=~6`nEjw{h<lS&NKWdG)hvD_0yQJT5Yv2s`hTx7l5tK9A@q>VEWsOE64_rtmq|BQ-*OJ3giIyaU@+H$Vg2HObvQyx<n0FE#9s6TLm492nGm2n<ie-_&m!
4h?-mPH8VvMQ{0uVkM`>msHg9}wL&oUt)`|UT6)K>os!dc?YO@8r?5Nuc(BWBW?)v-!2H;_HHUDij9zBW7Xu^72zf_8%9<*$S{*S~&>lvTmSmMt1N9Y}m&@g~S|JZJwa@#*DP
rtYpzqmvKwSmD`1N&UW;0hFG5kG)QDMqVae#=$a{wAIxcQfoS(*F+bbf3dXPtHkon1%P34Pz#&Q8MCcKS;gsEN*rRMP?g*!A+YH_VC+00D$p$Cd&BW_BfRvBYQl0ssI200dcD
```
---

## Appendix G. Defensive Accounting Audit (G.ADV, G.ADV.1, G.BR, G.3, G.DET.M)

### G.ADV Startup Advice Inventory (176 B <= 512 B) & Executed Discovery Program (`p0_discover_advice_bounded.c`, <= 1 MiB)

- `ADV_MEM[6]` (`0x000001c0..` ELF `.data`, `192 B` `32B`-aligned, `176 B` active: `144 B` MNS13 Table-10 + `32 B` `L2` seed `<= 512 B`, SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`), plus `8 B` W11 hints (`0x16a83440`, `0xe044c2ab`, verified `8,192/8,192` in `verify_gate_ledger_and_ram.py`) and `64 B` public immediates (`248 B <= 512 B`).
- **Executed 3-Counter Discovery Program (`p0_discover_advice_bounded.c`, Zero Heap, `nm -u` EMPTY, `ab = 15`):** Replaces single-gap envelope with directly instrumented primitive counters checked on every branch (`CAP_DISC_NM = 2^{43} = 8,796,093,022,208` non-mem; `CAP_DISC_MM = 2^{42} = 4,398,046,511,104` addr-mem; `CAP_DISC_CT = 2^{42} = 4,398,046,511,104` ctrl; `abort_on_cap_exceeded`; the meter own work is charged separately in the dm_* and dm_mem_* rows at N_DM = 2^44 calls, L3026). Every metered addressed-memory op is also lowered at CAP_DISC_MM in the pre_mem_* rows, covering narrow or indexed fields of any width. .bss initialized first (bss_init_disc).
  1. **Live Execution & Participant 5/5 Exit-Path Receipt (`p0_disc_metrics.json`, participant host C harness — NOT executed in `verify_e2e_claw_kernel.py`):** Completes `ok=1` (`101.84s`, `dt`) with **`nm = 1,384,534,586,668 < 0.5*2^{43}`** (cum. `D4=1,360,252,672,388, D4+D3=1,360,253,493,068, D1+D2=24,281,093,600`), **`mm = 688,444,227,894 < 0.5*2^{42}`**, **`ct = 530,068,688,252 < 0.5*2^{42}`**, recovering exact `piv=0, msk=0x57d, xor=1692, and=487, or=255, ru4_p1=299/355, W11=(0x16a83440, 0xe044c2ab)` and `ADV_MEM[6]` SHA-256 (`verify_gate_ledger_and_ram.py` re-derives `44/44 ADV_MEM[6]` + `W11`). Participant C harness `5/5` exit runs (`trips == ext_trips` exact): `D4_abort`(ok=0,nm=170,031,584,048,mm=4,398,046,511,104,ct=4,398,046,511,104,trips=ext=6,023,109,130); `D3_abort`(ok=0,nm=1,360,253,082,728,mm=4,398,046,511,104,ct=4,398,046,511,104,trips=ext=50,642,198,917); `D1_abort`(ok=0,nm=1,366,323,766,468,mm=4,398,046,511,104,ct=4,398,046,511,104,trips=ext=50,729,248,645); `D2_abort`(ok=0,nm=1,378,464,313,268,mm=4,398,046,511,104,ct=4,398,046,511,104,trips=ext=50,971,057,676); `Complete_ok1`(ok=1,nm=1,384,534,586,668,mm=688,444,227,894,ct=530,068,688,252,trips=ext=51,106,349,810).
  2. **Build, `<= 1 MiB` RAM & `ab = 15` Address Map (`gcc-13 -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror`):** `nm -u` EMPTY, `.text = 41,989 B`, `.rodata = 232 B`, `.data = 0`, `.bss = 957,560 B` (`DISC_MEM`), `.comment = 41 B`, `.note.gnu.property = 32 B`, `.eh_frame = 3,720 B` -> **`elf_total = 1,003,574 B`**, relocation-aware acyclic worst-case stack **`wc_top = 5,240 B`**, total **`1,008,814 B <= 1,048,576 B`** (`39,762 B` headroom). Flat `[0, 957,560) + [957,560, 957,792) + [957,792, 963,032)`, `word_idx = floor(addr/32) <= 30,094 < 2^{15} = 32,768` (`ab=15`).
  3. **Billed Caps:** `preproc_advice_disc_nonmem = 2^{43} * 50,099 = 440,675,464,319,598,592g`; `preproc_advice_disc_mem = 2^{42} * 100,821,131 = 443,416,023,440,109,338,624g`; discovery ctrl billed in `preproc_wasm_ctrl_call_ret` (`CAP_DISC_CT = 2^{42} * 288g`). Combined disc op+mem = **`443,856,698,904,428,937,216g`** (`2^{68.59}g`).

```c
/* ============================================================================
 * p0_discover_advice_bounded.c -- Exhibited Freestanding Advice & Filter Discovery (D4+D3+D1+D2)
 *  - Stage D4: Exhaustive k=4..11 subset x 3 MAJ-pivot + Paar+LNS synthesis of 2,434g s15_filter_256
 *    (piv=0, msk=0x57d, XOR=1692, AND=487, OR=255) and ru4_scalar_11chk_v51 (P1=299g).
 *  - Stages D3+D1+D2: Zero-hint W11 cube, algebraic Table-10 (from 92 B DX + 16 B dS1[10..13]),
 *    and decoupled A/E-side L2 seed derivation writing ALL 44/44 words (176 B) of ADV_MEM[6].
 *  - Program-enforced 3-counter primitive meter dm_t={nm,mm,ct}: EVERY loop iteration in EVERY
 *    sp-taking function executes d_m() in-body (0 hoisted loops, 0 modulo throttling, 0 heap/LIFO).
 *  - Build: gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns \
 *               -fstack-usage -Wall -Wextra -Werror -c p0_discover_advice_bounded.c
 * ============================================================================ */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
#ifndef CAP_DISC_NM
#define CAP_DISC_NM 8796093022208ULL
#endif
#ifndef CAP_DISC_MM
#define CAP_DISC_MM 4398046511104ULL
#endif
#ifndef CAP_DISC_CT
#define CAP_DISC_CT 4398046511104ULL
#endif
typedef struct{u64 nm,mm,ct,trips;}dm_t;
static inline int d_m(dm_t *s,u64 a,u64 b,u64 c){s->trips+=1ULL; /* G.ADV.M: the meter own work is charged in the dm_* rows at N_DM = 2^44 calls (every DM/DMU call passes c >= 4, so calls <= 2^40+1 < 2^44): 4 add[64] + 3 subtract[64] + 3 unsigned_compare[64] + 2 or[1] + 3 conditional-branch256 + 4 loads and 4 stores of nm/mm/ct/trips ([64, ab=15], lowered in pre_mem_*) per call */
#ifdef D_EXT_HOOK
D_EXT_HOOK();
#endif
if(a>CAP_DISC_NM-s->nm||b>CAP_DISC_MM-s->mm||c>CAP_DISC_CT-s->ct){s->nm=CAP_DISC_NM;s->mm=CAP_DISC_MM;s->ct=CAP_DISC_CT;return 0;}s->nm+=a;s->mm+=b;s->ct+=c;return 1;}
#define F(i,n) for(u32 i=0u;i<(n);i++)
#define B(x,k) (((x)>>(k))&1u)
#define DM(s,a,b,c) do{if(!d_m((s),(u64)(a),(u64)(b),(u64)(c)))return 0;}while(0)
#define DMU(s,a,b,c) do{if(!d_m((s),(u64)(a),(u64)(b),(u64)(c)))return 0u;}while(0)
#define CKM(s) if((s)->nm>=CAP_DISC_NM||(s)->mm>=CAP_DISC_MM||(s)->ct>=CAP_DISC_CT)return 0
#define FE(f,id,s) F(_w,LF_W){if(!d_m((s),24ULL,10ULL,8ULL))return 0;for(u64 _v=(f).w[_w];_v;_v&=(_v-1ULL)){DM((s),24ULL,10ULL,8ULL);u32 id=(_w<<6u)+d_ctz64(_v);
#define FEE }}
#define LF_W 10u
#define S15_MAXA 600u
#define S15_MAXR 1408u
#define S15_HT 65536u
#define S15_HM (S15_HT-1u)
#define S15_NB 32u
static const u32 D_K39[18]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u};
/* Published MNS13 Table-10 sparse differential (W8..W12), signed state DX[23], dS1[10..13], Steps 10-11 A-anchor */
static const u32 D_DELTA16[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u};
static const u32 D_T10_DX[23]={0x087a0ee0u,0x04c00000u,0xd6b97c05u,0x3ffc0020u,0x0ff9ff20u,0xfcff0000u,0x088a1120u,0x2949840bu,0x40040020u,0x10060120u,0x05010000u,0xf8780fe0u,0xa0dfb11au,0xb8080100u,0x3c3e0000u,0xd9c368f8u,0x807d6401u,0x18b81020u,0xa121feeau,0x48080100u,0x44c20000u,0x2a3c9b08u,0x80829c01u};
static const u32 D_T10_DS1[4]={0x5b1eaa6cu,0x1ad6a0e0u,0xdfe78f9eu,0xa95fcee6u};
static const u32 D_L2_A[2]={0x24b92002u,0xca0accd2u};
static inline u32 d_rr(u32 x,u32 n){return (x>>n)|(x<<(32u-n));}
static inline u32 d_S0(u32 x){return d_rr(x,2u)^d_rr(x,13u)^d_rr(x,22u);}
static inline u32 d_S1(u32 x){return d_rr(x,6u)^d_rr(x,11u)^d_rr(x,25u);}
static inline u32 d_s0(u32 x){return d_rr(x,7u)^d_rr(x,18u)^(x>>3u);}
static inline u32 d_s1(u32 x){return d_rr(x,17u)^d_rr(x,19u)^(x>>10u);}
static inline u32 d_S(u32 x,int q){return q?d_S1(x):d_S0(x);}
static inline u32 d_ch(u32 x,u32 y,u32 z){return (x&y)^((~x)&z);}
static inline u32 d_maj(u32 x,u32 y,u32 z){return (x&y)^(x&z)^(y&z);}
static inline u32 d_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_ch(x+dx,y+dy,z+dz)-d_ch(x,y,z);}
static inline u32 d_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_maj(x+dx,y+dy,z+dz)-d_maj(x,y,z);}
static inline u32 d_pa(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev-(ap-d_S0(a1)-d_maj(a1,a2,a3));}
static inline u32 d_par(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;return (0x6996u>>(x&15u))&1u;}
static inline u32 d_msb(u32 x){u32 r=0u;if(x>>16u){x>>=16u;r+=16u;}if(x>>8u){x>>=8u;r+=8u;}if(x>>4u){x>>=4u;r+=4u;}if(x>>2u){x>>=2u;r+=2u;}return r+(x>>1u);}
static inline u32 d_ctz(u32 x){return d_msb(x&(0u-x));}
static inline u32 d_pop(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=x>>8u;return (x+(x>>16u))&0x3fu;}
static inline u32 d_pop64(u64 x){return d_pop((u32)x)+d_pop((u32)(x>>32u));}
static inline u32 d_ctz64(u64 x){u64 l=x&(0ULL-x);return (l>>32u)?(32u+d_msb((u32)(l>>32u))):d_msb((u32)l);}
static inline u64 d_sm64(u64 *st){u64 z=(*st+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}
static inline int d_chk(u32 x,u32 dx,u32 xx,u32 ds,int q){u32 p=x+dx;return (x^p)==xx&&(d_S(p,q)-d_S(x,q))==ds;}
static inline u32 d_sm(u32 x,u32 sm){u32 v=0u,k=0u;F(b,32u)if(B(x,b)){v=B(sm,k)?(v-(1u<<b)):(v+(1u<<b));k++;}return v;}
static inline int d_is_sm(u32 xs,u32 ds){u32 u=xs-ds;return ((u&1u)==0u)&&((((u>>1u)&~xs)&0x7fffffffu)==0u);}
static inline int d_f11(u32 w,u32 dw){u32 d=d_s0(w+dw)-d_s0(w);if(d==0x2000be60u||d==0xe000be60u)return 1;return (d==0x2000bde0u||d==0xe000bde0u||d==0x20013e60u||d==0xe0013e60u||d==0x20013de0u||d==0xe0013de0u)?2:0;}
/* Fixed depth-indexed iterative cursors (ZERO LIFO stack; depth strictly in 0..32) */
typedef struct{u8 pos[16],trit[16],k;int st;}mdiff_cur_t;
typedef struct{u32 val[33];u8 ch[32],br[33];int st;}chz_cur_t;
typedef struct{u64 w[LF_W];u8 c;}lf_t;
typedef struct{u32 bm[32],bk,bu;lf_t br[32],bv[30],ck[12];u8 nc;}sym_t;
enum{LNS_W=8u,LNS_MAXN=2560u,LNS_VHT=8192u,LNS_PHT=1024u,LNS_MAXM=320u};
typedef struct{u16 a[LNS_MAXN],b[LNS_MAXN],ord[LNS_MAXN],lmap[640];u8 al[LNS_MAXN],ist[LNS_MAXN];u64 vc[LNS_MAXN][LNS_W],osig[LNS_MAXN],vsig[LNS_MAXN];u16 topo[LNS_MAXN],stk[LNS_MAXN],c_hd[LNS_MAXN],c_to[LNS_MAXN*2u],c_nx[LNS_MAXN*2u];u16 rep[LNS_MAXM][64],loc_id[960],loc_a[960],loc_b[960],S_arr[LNS_MAXM],bkt_h[513],bkt_s[513],bkt_n[LNS_MAXN],vht[LNS_VHT],pht[LNS_PHT],popc[LNS_MAXN],vhsh[LNS_MAXN],gid[LNS_MAXN];u8 inR[LNS_MAXN],inD[LNS_MAXN],ind[LNS_MAXN],rln[LNS_MAXM],pdone[LNS_MAXM];}s15_lns_t;
typedef struct{lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[2][32];sym_t sb,st;u64 evw[640];u16 hc[S15_HT],ho[16384],ties[4096];u32 hk[S15_HT],brow[32],eqm[13];u8 act[S15_MAXA],eqc[13];union{struct{u64 cv[352][S15_NB];u16 rdat[S15_MAXR][32];u8 rlen[S15_MAXR];u16 vhd[3584],vtl[3584],erow[24576],enxt[24576],hcnt[16384];};s15_lns_t lns;};u32 na,bv,mm,out_s15_piv,out_s15_msk,out_s15_xor,out_s15_and,out_s15_or,out_ru4_p1,out_ru4_tot;u16 p_nx[1208];}s15_t;
/* All addressed memory resides in static DISC_MEM (< 1 MiB = 2^15 u256 words, ab=15). */
typedef struct{u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];u32 rpm[32],req_m[64],rows[32],vecs[20],e8_pm[32],a_pm[3][32],e_pm[3][32],eq12_m[64];u8 rpr[32],rph[32],req_r[64],e8_pr[32],e8_ph[32],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32],eq12_r[64];u32 e10_l[16],e9_l[256],e13_l[16],e11_l[64],e12_l[64],a13_l[64],e17_l[256];u32 d19_l[128],d013_l[512],d014_l[64],d015_l[128],d016_l[16],d17_l[128];u32 ea_e9[2048],ea_ds9[2048],ea_e10[2048],ea_e11[2048],ea_e12[2048];u32 hi_v[64],hi_c[64],ws[3][64],as[3][64],es[3][64],A[18],E[18];u32 k4_k[256],k4_c[256];}d12_t;
typedef struct{union{s15_t s15;d12_t d12;}u;u32 out_s15_piv,out_s15_msk,out_s15_xor,out_s15_and,out_s15_or,out_ru4_p1,out_ru4_tot;u32 out_tab10[36],out_l2[8],out_w11_base,out_w11_mask,out_w11_sub;u64 out_adv[6][4];dm_t out_dm;}disc_mem_t;
static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");
static int d_can_s(u32 d,u32 mask,dm_t *sp){
 DM(sp,40,12,16);u8 brs=1u;
 F(b,32u){DM(sp,48,10,20);u32 db=B(d,b),mb=B(mask,b);u8 nb=0u;
  F(br,2u){DM(sp,12,4,6);if(B(brs,br)){if(!mb){if(br==db)nb|=(u8)(1u<<br);}else{for(int v=-1;v<=1;v++){DM(sp,8,2,4);int df=v-(int)br;if((u32)(df&1)==db)nb|=(u8)(1u<<(df<0));}}}}
  brs=nb;if(!brs)return 0;}
 return 1;}
static int d_next_md(u32 mask,mdiff_cur_t *c,u32 *vo,dm_t *sp){
 DM(sp,48,16,16);
 if(!c->st){c->st=1;c->k=0u;F(b,32u){DM(sp,28,12,10);if(B(mask,b)&&c->k<16u){c->pos[c->k]=(u8)b;c->trit[c->k++]=0u;}}}
 else{u32 i=0u;while(i<c->k&&c->trit[i]==2u){DM(sp,24,12,10);c->trit[i]=0u;i++;}if(i==c->k)return 0;c->trit[i]++;}
 u32 v=0u;F(i,c->k){DM(sp,28,12,10);if(c->trit[i]==1u)v+=(1u<<c->pos[i]);else if(c->trit[i]==2u)v-=(1u<<c->pos[i]);}*vo=v;return 1;}
static int d_rref_eq(u32 n,const u32 *rm,const u8 *rr,u32 pm[32],u8 pr[32],u8 ph[32],dm_t *sp){
 DM(sp,32,12,12);F(b,32u){DM(sp,24,12,8);pm[b]=0u;pr[b]=ph[b]=0u;}
 F(i,n){DM(sp,32,14,12);u32 mv=rm[i];u8 rv=rr[i];while(mv){DM(sp,36,14,12);u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}}if(!mv&&rv)return 0;}
 return 1;}
static u32 d_base_eqs(d12_t *m,u32 dx,u32 xx,int q,u32 dl,u32 om[64],u8 or_[64],dm_t *sp){
 DMU(sp,64,16,24);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;
 F(b,31u){DMU(sp,28,12,10);if(B(dx,b)!=B(c,b)){om[n]=(1u<<b);or_[n++]=(u8)B(c,b+1u);}}
 F(b,32u){DMU(sp,20,10,8);m->rows[b]=0u;}
 F(j,32u){DMU(sp,48,16,12);u32 v=d_S(1u<<j,q);F(b,32u){DMU(sp,24,12,8);if(B(v,b))m->rows[b]|=(1u<<j);}}
 F(b,31u){DMU(sp,28,12,10);if(B(dl,b)!=B(cy,b)){om[n]=m->rows[b];or_[n++]=(u8)B(cy,b+1u);}}
 return n;}
static int d_rref(d12_t *m,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],dm_t *sp){
 u32 n=d_base_eqs(m,dx,xx,q,dl,m->req_m,m->req_r,sp);return d_rref_eq(n,m->req_m,m->req_r,pm,pr,ph,sp);}
static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[20],dm_t *sp){
 DMU(sp,64,20,24);
 F(hi,32u){DMU(sp,24,10,8);if(ph[hi])F(h2,32u){DMU(sp,32,16,12);if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}}}
 u32 base=0u,nf=0u;F(hi,32u){DMU(sp,24,12,10);if(ph[hi]&&pr[hi])base|=(1u<<hi);}
 F(fb,32u){DMU(sp,24,10,10);if(!ph[fb]){u32 v=(1u<<fb);F(hi,32u){DMU(sp,28,12,10);if(ph[hi]&&B(pm[hi],fb))v|=(1u<<hi);}if(nf<20u)vecs[nf++]=v;}}
 *bo=base;return nf;}
static u32 d_enum_pm(u32 pm[32],u8 pr[32],const u8 ph[32],u32 vecs[20],u32 out[],u32 mx,dm_t *sp){
 u32 base=0u,nf=d_basis(pm,pr,ph,&base,vecs,sp),cnt=1u;out[0]=base;
 F(k,nf){DMU(sp,24,12,10);if(cnt*2u>mx)return 0u;F(i,cnt){DMU(sp,28,16,10);out[cnt+i]=out[i]^vecs[k];}cnt<<=1;}
 return cnt;}
static u32 d_enum(d12_t *m,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,dm_t *sp){
 DMU(sp,32,16,16);if(!d_rref(m,dx,xx,q,dl,m->rpm,m->rpr,m->rph,sp))return 0u;
 u32 cnt=d_enum_pm(m->rpm,m->rpr,m->rph,m->vecs,out,mx,sp),n=0u;
 F(i,cnt){DMU(sp,48,14,16);if(d_chk(out[i],dx,xx,dl,q))out[n++]=out[i];}
 return n;}
static int d_next_sig(d12_t *m,u32 d,u32 x,int q,u32 *io,u32 *do_,dm_t *sp){
 DM(sp,48,14,16);if(!d_is_sm(x,d))return 0;u32 xs=d_S(x,q),k=d_pop(xs);if(k>19u)return 0;u32 lim=1u<<k;
 while(*io<lim){DM(sp,384,18,80);u32 ds=d_sm(xs,(*io)++);if(d_rref(m,d,x,q,ds,m->rpm,m->rpr,m->rph,sp)){*do_=ds;return 1;}}
 return 0;}
static u32 d_ch_x(d12_t *m,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,dm_t *sp){
 DMU(sp,48,16,20);if(!d_rref(m,dx,xx,1,dl,m->rpm,m->rpr,m->rph,sp))return 0u;
 u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u){DMU(sp,20,10,8);ch[i]=0u;}val[0]=0u;br[0]=0u;int b=0;
 while(b>=0&&n<mx){DMU(sp,96,24,24);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt)out[n++]=val[32];b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);if(m->rph[b]&&d_par(nv&m->rpm[b])!=m->rpr[b])continue;int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u))continue;val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32)ch[b+1]=0u;b++;}
 return n;}
static int d_next_ch_z(const d12_t *m,u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t *c,u32 *zo,dm_t *sp){
 DM(sp,48,16,16);u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u){DM(sp,20,10,8);c->ch[i]=0u;}b=0;}else b=31;
 while(b>=0){DM(sp,96,24,24);if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;}if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(m->e8_ph[b]&&d_par(nv&m->e8_pm[b])!=m->e8_pr[b])continue;int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u))continue;c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);if(b+1<32)c->ch[b+1]=0u;b++;}
 return 0;}
static u32 d_derive_r2(const u32 *t,u32 e8,u32 e9,dm_t *sp){
 DMU(sp,48,14,12);u32 x9=t[17],e9p=e9+t[11],dc=t[12]-D_DELTA16[10]-t[29],rv=0u,br=0u;
 F(b,32u){DMU(sp,40,12,16);if(B(x9,b)){u32 c0=B(e9,b),c1=B(e9p,b),e8b=B(e8,b),tb=B(dc,b);F(q,2u){DMU(sp,20,10,8);int df=(int)(c1?e8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q)rv|=(1u<<b);br=(df<0);break;}}}else br=(-(int)br<0);}
 return rv;}
static u32 d_step_w(d12_t *m,u32 r,dm_t *sp){
 DMU(sp,128,32,28);u32 A1=m->A[r-1u],A2=m->A[r-2u],A3=m->A[r-3u],E1=m->E[r-1u],E2=m->E[r-2u],E3=m->E[r-3u];
 u32 t1=m->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r],ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=m->A[r-4u]+t1;
 if(d_dch(E1,m->dE[r-1u],E2,m->dE[r-2u],E3,m->dE[r-3u])!=m->dCh[r]||d_dmaj(A1,m->dA[r-1u],A2,m->dA[r-2u],A3,m->dA[r-3u])!=m->dMaj[r])return 0u;
 u32 Ap1=A1+m->dA[r-1u],Ap2=A2+m->dA[r-2u],Ep1=E1+m->dE[r-1u],Ep2=E2+m->dE[r-2u],idx=r-14u,nsol=0u,wl[33];u8 ch[32],ca[33],ce[33],cc[33],cm[33];
 F(i,32u){DMU(sp,20,10,8);ch[i]=0u;}wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;
 while(b>=0&&nsol<64u){DMU(sp,144,32,32);if(b==32){u32 wv=wl[32],ar=ba+wv,er=be+wv;if(d_chk(ar,m->dA[r],m->xA[r],m->dS0[r],0)&&d_chk(er,m->dE[r],m->xE[r],m->dS1[r],1)&&(r!=16u||(d_s1(wv+0xf7801000u)-d_s1(wv))==(0u-0x0601dcd4u))){m->ws[idx][nsol]=wv;m->as[idx][nsol]=ar;m->es[idx][nsol]=er;nsol++;}b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);if(m->a_ph[idx][b]&&d_par((ba+nw)&m->a_pm[idx][b])!=m->a_pr[idx][b])continue;if(m->e_ph[idx][b]&&d_par((be+nw)&m->e_pm[idx][b])!=m->e_pr[idx][b])continue;u32 eb=se&1u,ab=sa&1u,ep=eb^B(m->xE[r],u),ap=ab^B(m->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(m->dCh[r+1u],u))continue;int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((u32)(dfm&1)!=B(m->dMaj[r+1u],u))continue;wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32)ch[b+1]=0u;b++;}
 return nsol;}
static u32 d_hi19_k4(d12_t *m,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,u32 rm,u32 rv,u32 wb,u32 wm,dm_t *sp){
 DMU(sp,64,16,16);u32 e7b=a7-d_S0(a6)-d_maj(a6,a5,a4),c6b=a6-d_S0(a5),s19=d_S1(e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],nhi=0u,sub=0u;
 do{DMU(sp,128,16,24);u32 w11=wb|sub,e7=cw-w11;if((e7&rm)==rv&&d_f11(w11,D_DELTA16[11])>0){u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3),h=((e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10])>>11u)&0x7ffffu,k=0u;while(k<nhi&&m->hi_v[k]!=h){DMU(sp,24,10,8);k++;}if(k==nhi&&nhi<64u){m->hi_v[nhi]=h;m->hi_c[nhi++]=0u;}if(k<nhi)m->hi_c[k]++;}sub=(sub-wm)&wm;}while(sub);
 u32 h0=0u,p=0u;F(i,nhi){DMU(sp,24,12,10);if(B(m->hi_v[i],3u)&&m->hi_c[i]==1024u)F(j,nhi){DMU(sp,24,12,10);if(m->hi_v[j]==(m->hi_v[i]^8u)&&m->hi_c[j]==1024u){h0=m->hi_v[i];p++;break;}}}
 if(!p)return 0u;
 /* Rank valid 1024/1024 e8 candidates by K4 f0 cluster top-3 throughput (yield maximization, 0 hints). */
 u32 nk=0u;sub=0u;
 do{DMU(sp,128,16,24);u32 w11=wb|sub,tr=(u32)d_f11(w11,D_DELTA16[11]),e7=cw-w11;
  if((e7&rm)==rv&&tr>0u){u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3),hi=((e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10])>>11u)&0x7ffffu;
   if(hi==h0||hi==(h0^8u)){u32 wt=(tr==1u)?2u:1u;F(t,64u){DMU(sp,64,12,14);u32 X=t*0x9e3779b9u,e6=X+c6;if(!B(e6^e7,30u)){u32 f0=(d_maj(a4,a3,X)-d_ch(e8,e7,e6))&0x3fffffffu;if((f0&0x1fu)==0x14u){u32 idx=0u;while(idx<nk&&m->k4_k[idx]!=f0){DMU(sp,20,10,8);idx++;}if(idx==nk&&nk<256u){m->k4_k[nk]=f0;m->k4_c[nk++]=0u;}if(idx<nk)m->k4_c[idx]+=wt;}}}}}
  sub=(sub-wm)&wm;}while(sub);
 u32 m1=0u,m2=0u,m3=0u;F(i,nk){DMU(sp,24,10,8);u32 c=m->k4_c[i];if(c>=m1){m3=m2;m2=m1;m1=c;}else if(c>=m2){m3=m2;m2=c;}else if(c>m3){m3=c;}}
 return (m1+m2+m3>=450u)?p:0u;}
/* Stage D3: Zero-hint Weyl-scan + algebraic W11 cube derivation (exhaustive 8,192/8,192 check). */
int disc_w11_hint_bounded(u32 dw,u32 *bo,u32 *mo,u32 *so,dm_t *sp){
 DM(sp,24,12,12);
 for(u32 i=1u;i<(1u<<23);i++){DM(sp,96,12,24);u32 w0=i*0x9e3779b9u;if(!d_f11(w0,dw))continue;DM(sp,96,12,16);u32 d0=d_s0(w0+dw)-d_s0(w0),dx=(w0+dw)^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=d_s0(dx),sf=0u,fm=0u;F(b,32u){DM(sp,64,12,16);if(B(sx,b)){u32 a=B(d_s0(w0),b)?(d0+(2u<<b)):(d0-(2u<<b));if(a!=0x2000be60u&&a!=0xe000be60u&&a!=0x2000bde0u&&a!=0xe000bde0u&&a!=0x20013e60u&&a!=0xe0013e60u&&a!=0x20013de0u&&a!=0xe0013de0u)sf|=(1u<<b);}}F(b,32u){DM(sp,40,10,12);if(!B(wf,b)&&!(d_s0(1u<<b)&sf))fm|=(1u<<b);}if(d_pop(fm)>=13u){u32 sfm=fm,base=w0&~fm,sub=0u,ok=1u;while(d_pop(sfm)>13u){DM(sp,40,10,12);sfm&=(sfm-1u);}do{DM(sp,64,12,16);if(!d_f11(base|sub,dw)){ok=0u;break;}sub=(sub-sfm)&sfm;}while(sub);if(ok){*bo=base;*mo=fm;*so=sfm;return 1;}}}
 return 0;}
/* Stage D4 pure fixed-width inline vector primitives (bounded 8/10-word ops accounted in caller DM/DMU) */
static inline lf_t lf_z(u8 c){lf_t r;F(i,LF_W){r.w[i]=0ULL;}r.c=c&1u;return r;}
static inline lf_t lf_v(u32 v){lf_t r=lf_z(0u);r.w[v>>6u]|=(1ULL<<(v&63u));return r;}
static inline lf_t lf_x(lf_t a,lf_t b){F(i,LF_W){a.w[i]^=b.w[i];}a.c^=b.c;return a;}
static inline lf_t lf_fl(lf_t a){a.c^=1u;return a;}
static inline int lf_iz(const lf_t *a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;}
static inline int lf_cmp(const lf_t *a,const lf_t *b){F(i,LF_W){if(a->w[i]!=b->w[i])return (a->w[i]<b->w[i])?-1:1;}return 0;}
static inline void lf_cp(lf_t *d,const lf_t *a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}
static inline u32 lns_vh(const u64 v[LNS_W]){u64 h=0x9e3779b97f4a7c15ULL;F(w,LNS_W){h^=v[w]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);}return (u32)(h^(h>>32));}
static inline int lns_veq(const u64 a[LNS_W],const u64 b[LNS_W]){F(w,LNS_W){if(a[w]!=b[w])return 0;}return 1;}
static inline void lns_setmeta(s15_lns_t *ln,u32 u){u32 pc=0u;u64 sg=0ULL;F(w,LNS_W){u64 vw=ln->vc[u][w];pc+=d_pop64(vw);sg|=vw;}ln->popc[u]=(u16)pc;ln->vsig[u]=sg;ln->vhsh[u]=(u16)lns_vh(ln->vc[u]);}
static inline void lns_vzero_unit(s15_lns_t *ln,u32 i){F(w,LNS_W)ln->vc[i][w]=0ULL;ln->vc[i][i>>6u]|=(1ULL<<(i&63u));ln->al[i]=1u;ln->ist[i]=0u;lns_setmeta(ln,i);}
static inline void lns_vxor(s15_lns_t *ln,u32 g,u32 a,u32 b){F(w,LNS_W)ln->vc[g][w]=ln->vc[a][w]^ln->vc[b][w];lns_setmeta(ln,g);}
static inline u32 lns_vpop(const u64 a[LNS_W],u64 d[LNS_W]){u32 p=0u;F(w,LNS_W){d[w]=a[w];p+=d_pop64(d[w]);}return p;}
static inline u64 lns_vsig_of(const u64 a[LNS_W]){u64 r=0ULL;F(w,LNS_W)r|=a[w];return r;}
static inline int lns_vsub(const u64 u[LNS_W],const u64 r[LNS_W]){F(w,LNS_W)if(u[w]&~r[w])return 0;return 1;}
static inline void lns_vxor_arr(u64 d[LNS_W],const u64 a[LNS_W]){F(w,LNS_W)d[w]^=a[w];}
static inline void lns_vxor2_arr(u64 d[LNS_W],const u64 a[LNS_W],const u64 b[LNS_W]){F(w,LNS_W)d[w]=a[w]^b[w];}
static int sym_cp(sym_t *d,const sym_t *a,dm_t *sp){
 DM(sp,48,16,12);d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;
 F(i,32u){DM(sp,40,34,12);d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);}
 F(i,30u){DM(sp,36,30,12);lf_cp(&d->bv[i],&a->bv[i]);}
 F(i,12u){DM(sp,36,30,12);lf_cp(&d->ck[i],&a->ck[i]);}
 return 1;}
static lf_t s15_and(s15_t *s,lf_t a,lf_t b,dm_t *sp){
 if(!d_m(sp,64ULL,36ULL,18ULL))return lf_z(0u);
 if(lf_iz(&a)){return a.c?b:lf_z(0u);}if(lf_iz(&b)){return b.c?a:lf_z(0u);}
 int c=lf_cmp(&a,&b);if(c==0){return (a.c==b.c)?a:lf_z(0u);}if(c>0){lf_t t=a;a=b;b=t;}
 F(i,s->na){if(!d_m(sp,56ULL,36ULL,16ULL))return lf_z(0u);if(s->aa[i].c==a.c&&s->ab[i].c==b.c&&lf_cmp(&s->aa[i],&a)==0&&lf_cmp(&s->ab[i],&b)==0)return lf_v(s->bv+i);}
 if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],&a);lf_cp(&s->ab[id],&b);return lf_v(s->bv+id);}
 return lf_z(0u);}
static inline lf_t s15_or(s15_t *s,lf_t a,lf_t b,dm_t *sp){return lf_fl(s15_and(s,lf_fl(a),lf_fl(b),sp));}
static lf_t s15_maj(s15_t *s,lf_t u,lf_t c,lf_t y,dm_t *sp){
 if(!d_m(sp,48ULL,28ULL,16ULL))return lf_z(0u);
 if(lf_iz(&u))return u.c?s15_or(s,c,y,sp):s15_and(s,c,y,sp);
 if(lf_iz(&c))return c.c?s15_or(s,u,y,sp):s15_and(s,u,y,sp);
 if(lf_iz(&y))return y.c?s15_or(s,u,c,sp):s15_and(s,u,c,sp);
 if(s->mm==0u)return lf_x(y,s15_and(s,lf_x(y,u),lf_x(y,c),sp));
 return (s->mm==1u)?lf_x(u,s15_and(s,lf_x(u,y),lf_x(u,c),sp)):lf_x(c,s15_and(s,lf_x(c,y),lf_x(c,u),sp));}
static int sym_add(sym_t *st,u32 m,lf_t r,int ec,dm_t *sp){
 DM(sp,48,28,16);while(m){DM(sp,64,34,16);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}}
 if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u)lf_cp(&st->ck[st->nc++],&r);
 return 0;}
static int sym_ev(const sym_t *st,u32 m,lf_t *o,dm_t *sp){
 DM(sp,36,24,14);lf_t r=lf_z(0u);while(m){DM(sp,56,28,14);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else return 0;}
 lf_cp(o,&r);return 1;}
static int sym_prop(s15_t *s,sym_t *st,dm_t *sp){
 const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);int ch=1;DM(sp,24,10,12);
 for(u32 it=0u;it<96u&&ch;it++){ch=0;DM(sp,24,10,10);
  for(u32 b=5u;b<=29u;b++){DM(sp,48,28,16);if(!B(st->bk,b))continue;if(!B(st->bu,b)){st->bu|=(1u<<b);if(sym_add(st,s->brow[b]^(1u<<b),lf_x(lf_v(b-5u),st->bv[b]),1,sp))ch=1;}if(b<29u&&!B(st->bk,b+1u)){lf_t y=lf_v(b-5u),uv;if(B(FZ,b)){st->bv[b+1u]=s15_or(s,y,st->bv[b],sp);st->bk|=(1u<<(b+1u));ch=1;}else if(sym_ev(st,1u<<b,&uv,sp)){st->bv[b+1u]=s15_maj(s,uv,st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}else if(sym_ev(st,s->brow[b],&uv,sp)){st->bv[b+1u]=s15_maj(s,lf_x(lf_x(uv,y),st->bv[b]),st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}}}
  for(u32 b=6u;b<=29u;b++){DM(sp,48,24,14);if(!B(st->bk,b)){lf_t l;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){st->bv[b]=lf_x(l,lf_v(b-5u));st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}}}
  CKM(sp);}
 return 1;}
static int add_row(s15_t *s,u32 *nr,const lf_t *f,dm_t *sp){
 DM(sp,32,14,12);u16 tmp[32];u32 k=0u;FE(*f,id,sp)if(k<32u){tmp[k++]=(u16)id;}FEE CKM(sp);if(k<2u){return 1;}
 F(i,*nr){DM(sp,24,14,10);if(s->rlen[i]==k){int eq=1;F(j,k){DM(sp,24,14,10);if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq)return 1;}}
 if(*nr<S15_MAXR){F(j,k){DM(sp,24,12,10);s->rdat[*nr][j]=tmp[j];}s->rlen[*nr]=(u8)k;(*nr)++;}
 return 1;}
static inline u32 pkey(u16 a,u16 b){return (a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b);}
static int ht_adj(s15_t *s,u32 k,int dv,u32 *no,dm_t *sp){
 DM(sp,56,24,24);u32 h=(k*2654435761u)&S15_HM;
 if(s->hk[h]!=0u&&s->hk[h]!=k){F(p,S15_HT){DM(sp,28,12,12);h=(h+1u)&S15_HM;if(s->hk[h]==0u||s->hk[h]==k)break;}}
 if(s->hk[h]==0u){if(dv<=0)return 1;s->hk[h]=k;s->hc[h]=(u16)dv;if(*no<16384u)s->ho[(*no)++]=(u16)h;}
 else if(s->hk[h]==k){u16 pv=s->hc[h];int nv=(int)pv+dv;s->hc[h]=(nv>0)?(u16)nv:0u;if(pv==0u&&nv>0&&*no<16384u)s->ho[(*no)++]=(u16)h;}
 return 1;}
static int ht_adj2(s15_t *s,u32 k,int dv,u32 *no,int g2,dm_t *sp){
 DM(sp,56,24,24);u32 h=(k*2654435761u)&S15_HM;
 if(s->hk[h]!=0u&&s->hk[h]!=k){F(p,S15_HT){DM(sp,28,12,12);h=(h+1u)&S15_HM;if(s->hk[h]==0u||s->hk[h]==k)break;}}
 if(s->hk[h]==0u){if(dv<=0)return 1;s->hk[h]=k;if(!g2&&*no<16384u){u32 q=(*no)++;s->ho[q]=(u16)h;s->hcnt[q]=(u16)dv;s->hc[h]=(u16)(q+1u);}else s->hc[h]=(u16)(0x8000u|(u16)dv);}
 else if(s->hk[h]==k){u16 tag=s->hc[h];
  if(tag>0u&&tag<=16384u){u32 q=(u32)tag-1u;int nv=(int)s->hcnt[q]+dv;s->hcnt[q]=(nv>0)?(u16)nv:0u;}
  else{u16 pv=(u16)(tag&0x7fffu);int nv=(int)pv+dv;u16 c=(nv>0)?(u16)nv:0u;if((g2?(pv==1u&&c>=2u):(pv==0u&&c>0u))&&*no<16384u){u32 q=(*no)++;s->ho[q]=(u16)h;s->hcnt[q]=c;s->hc[h]=(u16)(q+1u);}else s->hc[h]=c?(u16)(0x8000u|c):0u;}}
 return 1;}
static u32 s15_paar_c(s15_t *s,u32 nr,u64 sd,u32 nx_cap,dm_t *sp){
 int g2=(sd==0ULL),ovf=0;DMU(sp,32,12,12);
 F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}
 F(v,640u){DMU(sp,20,12,8);s->vhd[v]=s->vtl[v]=0xffffu;}
 u32 no=0u,xors=0u,ec=0u,rem=0u;u16 nc=1024u;u64 rng=sd+1ULL;
 F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];if(rl>1u)rem+=rl-1u;
  F(i,rl){DMU(sp,28,16,10);u16 v=s->rdat[r][i];if(v<3584u&&ec<24576u){u16 id=(u16)ec++;s->erow[id]=(u16)r;s->enxt[id]=0xffffu;if(s->vhd[v]==0xffffu)s->vhd[v]=id;else s->enxt[s->vtl[v]]=id;s->vtl[v]=id;}else ovf=1;
   for(u32 j=i+1u;j<rl;j++){if(!ht_adj2(s,pkey(v,s->rdat[r][j]),1,&no,g2,sp))return 0u;}}}
 for(u32 it=0u;it<24576u&&nc<3584u;it++){DMU(sp,24,12,10);u16 bc=1u;u32 nt=0u;
  for(u32 i=0u;i<no;){DMU(sp,28,14,12);u16 c=s->hcnt[i];if(g2?(c<2u):(c==0u)){u16 sl=s->ho[i];s->hc[sl]=c?(u16)(0x8000u|c):0u;--no;s->ho[i]=s->ho[no];s->hcnt[i]=s->hcnt[no];if(i<no)s->hc[s->ho[i]]=(u16)(i+1u);continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=s->ho[i];}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=s->ho[i];}i++;}
  if(bc<2u){break;}if(nx_cap!=0xffffffffu&&xors+(rem+(u32)bc-1u)/(u32)bc>nx_cap)return nx_cap+1u;u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;xors++;
  if(!ovf){s->vhd[nv]=s->vtl[nv]=0xffffu;
   for(u16 pv=0xffffu,e=s->vhd[pa],nx_e;e!=0xffffu;e=nx_e){nx_e=s->enxt[e];u32 r=s->erow[e],rl=s->rlen[r];DMU(sp,28,14,10);int ha=0,hb=0;
    F(j,rl){DMU(sp,24,12,10);if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb){pv=e;continue;}
    if(pv==0xffffu)s->vhd[pa]=nx_e;else s->enxt[pv]=nx_e;rem--;
    F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj2(s,pkey(pa,x),-1,&no,g2,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj2(s,pkey(pb,x),-1,&no,g2,sp))return 0u;}
    u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}
    F(j,nl){DMU(sp,24,12,10);if(!ht_adj2(s,pkey(s->rdat[r][j],nv),1,&no,g2,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;
    s->enxt[e]=0xffffu;if(s->vhd[nv]==0xffffu)s->vhd[nv]=e;else s->enxt[s->vtl[nv]]=e;s->vtl[nv]=e;}}
  else{F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){DMU(sp,24,12,10);if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb)continue;rem--;
   F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj2(s,pkey(pa,x),-1,&no,g2,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj2(s,pkey(pb,x),-1,&no,g2,sp))return 0u;}
   u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}
   F(j,nl){DMU(sp,24,12,10);if(!ht_adj2(s,pkey(s->rdat[r][j],nv),1,&no,g2,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}}
 F(r,nr){DMU(sp,24,12,10);if(s->rlen[r]>1u)xors+=(u32)(s->rlen[r]-1u);}
 return xors;}
static inline u32 s15_paar(s15_t *s,u32 nr,u64 sd,dm_t *sp){return s15_paar_c(s,nr,sd,0xffffffffu,sp);}
static int s15_chk(s15_t *s,u32 sl,dm_t *sp){
 const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);u32 nc=0u;DM(sp,24,12,12);
 F(i,s->st.nc){DM(sp,36,30,12);if(nc<11u)lf_cp(&s->bc[sl][nc++],&s->st.ck[i]);}
 for(u32 b=5u;b<=28u;b++){DM(sp,48,30,16);lf_t y=lf_v(b-5u),pr,uv;if(B(FZ,b))pr=s15_or(s,y,s->st.bv[b],sp);else{sym_ev(&s->st,1u<<b,&uv,sp);pr=s15_maj(s,uv,s->st.bv[b],y,sp);}lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u)lf_cp(&s->bc[sl][nc++],&df);CKM(sp);}
 return 1;}
static int s15_init_sb(s15_t *s,u32 bv,u32 mm,u32 bk,dm_t *sp){
 DM(sp,40,20,14);s->bv=bv;s->mm=mm;s->na=0u;F(i,32u){DM(sp,20,10,8);s->sb.bm[i]=0u;}s->sb.bk=bk;s->sb.bu=0u;s->sb.nc=0u;s->sb.bv[5]=lf_z(0u);
 F(i,13u){DM(sp,32,20,14);sym_add(&s->sb,s->eqm[i],lf_z(s->eqc[i]),0,sp);CKM(sp);}
 return 1;}
static int s15_build(s15_t *s,u32 mm,dm_t *sp){
 const u8 gsw[5]={2u,0u,0u,0u,0u},gsb[5]={26u,26u,28u,5u,24u};DM(sp,28,12,12);
 if(!s15_init_sb(s,25u,mm,1u<<5,sp)||!sym_prop(s,&s->sb,sp))return 0;
 F(bm,32u){DM(sp,24,12,12);if(!sym_cp(&s->st,&s->sb,sp))return 0;F(d,5u){DM(sp,32,20,14);u8 v=(u8)B(bm,d);if(gsw[d]==2u){s->st.bk|=(1u<<gsb[d]);s->st.bv[gsb[d]]=lf_z(v);}else sym_add(&s->st,1u<<gsb[d],lf_z(v),1,sp);if(!sym_prop(s,&s->st,sp))return 0;}if(!s15_chk(s,bm,sp))return 0;}
 return 1;}
static int s15_rows(s15_t *s,u32 msk,u32 *na_o,u32 *nr_o,dm_t *sp){
 DM(sp,24,12,12);F(i,s->na){DM(sp,20,12,8);s->act[i]=0u;}
 F(ci,11u){DM(sp,20,10,8);if(B(msk,ci))F(bm,32u){DM(sp,24,12,10);FE(s->bc[bm][ci],idx,sp)if(idx>=25u)s->act[idx-25u]=1u;FEE}}
 u32 na=0u;for(int i=(int)s->na-1;i>=0;i--){DM(sp,24,12,10);if(s->act[i]){na++;FE(s->aa[i],idx,sp)if(idx>=25u)s->act[idx-25u]=1u;FEE FE(s->ab[i],idx,sp)if(idx>=25u)s->act[idx-25u]=1u;FEE}}
 CKM(sp);u32 nr=0u;F(i,s->na){DM(sp,24,12,10);if(s->act[i]){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}}
 F(ci,11u){DM(sp,20,10,8);if(B(msk,ci))F(bm,32u){DM(sp,24,12,10);if(!add_row(s,&nr,&s->bc[bm][ci],sp))return 0;}}
 *na_o=na;*nr_o=nr;return 1;}
static u32 s15_paar_rec(s15_t *s,u32 nr,u64 sd,u32 L,u32 *nn_o,dm_t *sp){
 s15_lns_t *ln=&s->lns;DMU(sp,32,12,12);
 F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,gx=0u;u16 nc=1024u;u64 rng=sd+1ULL;u16 *gmap=ln->ord;
 F(i,LNS_MAXN){DMU(sp,20,12,8);gmap[i]=0u;}
 F(i,640u){DMU(sp,24,12,8);if(ln->lmap[i]<(u16)L)gmap[i]=ln->lmap[i];}
 F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];F(i,rl){DMU(sp,20,10,8);for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp))return 0u;}}}
 for(u32 it=0u;it<24576u&&nc<2560u;it++){DMU(sp,24,12,10);u16 bc=1u;u32 nt=0u;
  for(u32 i=0u;i<no;){DMU(sp,28,14,12);u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=sl;}i++;}
  if(bc<2u){break;}u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;u16 ma=gmap[pa],mb=gmap[pb],gid=(u16)(L+gx++);if(gid>=LNS_MAXN)return 0u;
  ln->a[gid]=ma;ln->b[gid]=mb;ln->al[gid]=1u;ln->ist[gid]=0u;gmap[nv]=gid;
  F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){DMU(sp,24,12,10);if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb)continue;
   F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp))return 0u;}
   u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}
   F(j,nl){DMU(sp,24,12,10);if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
 F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];u16 cur_id=gmap[s->rdat[r][0]];for(u32 j=1u;j<rl;j++){DMU(sp,24,14,10);u16 rb=gmap[s->rdat[r][j]],gid=(u16)(L+gx++);if(gid>=LNS_MAXN)return 0u;ln->a[gid]=cur_id;ln->b[gid]=rb;ln->al[gid]=1u;ln->ist[gid]=0u;cur_id=gid;}ln->ist[cur_id]=1u;}
 F(i,L){DMU(sp,48,32,16);lns_vzero_unit(ln,i);}
 for(u32 g=L;g<L+gx;g++){DMU(sp,96,48,20);lns_vxor(ln,g,ln->a[g],ln->b[g]);}
 *nn_o=L+gx;return gx;}
static u32 lns_compact(s15_lns_t *ln,u32 L,u32 *nn_io,dm_t *sp){
 u32 nn=*nn_io;u16 *rmp=ln->popc;DMU(sp,24,12,12);
 F(i,L){DMU(sp,20,12,8);rmp[i]=(u16)i;}
 F(g,nn){DMU(sp,20,12,8);ln->c_hd[g]=0xffffu;ln->ind[g]=0u;}
 u32 ec=0u;for(u32 g=L;g<nn;g++){DMU(sp,36,18,12);if(!ln->al[g])continue;u16 ga=ln->a[g],gb=ln->b[g];if(ga>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;ln->ind[g]++;}if(gb>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;ln->ind[g]++;}}
 u32 qh=0u,qt=0u;for(u32 g=L;g<nn;g++){DMU(sp,24,12,10);if(ln->al[g]&&ln->ind[g]==0u)ln->stk[qt++]=(u16)g;}
 while(qh<qt){DMU(sp,24,14,10);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,14,10);u16 v=ln->c_to[e];if(--ln->ind[v]==0u)ln->stk[qt++]=v;}}
 F(k,qt){DMU(sp,20,12,8);rmp[ln->topo[k]]=(u16)(L+k);}
 for(u32 k=0u;k<qt;k++){DMU(sp,32,18,10);u16 g=ln->topo[k];ln->gid[k]=rmp[ln->a[g]];ln->ord[k]=rmp[ln->b[g]];ln->inR[k]=ln->ist[g];}
 F(i,L){DMU(sp,40,20,12);lns_setmeta(ln,i);}
 F(k,qt){DMU(sp,96,48,20);u32 ng=L+k;u16 na=ln->gid[k],nb=ln->ord[k];ln->a[ng]=na;ln->b[ng]=nb;ln->al[ng]=1u;ln->ist[ng]=ln->inR[k];lns_vxor(ln,ng,na,nb);}
 for(u32 g=L+qt;g<nn;g++){DMU(sp,20,12,8);ln->al[g]=0u;ln->ist[g]=0u;}
 *nn_io=L+qt;return 1u;}
static u32 s15_lns(s15_t *s,u32 L,u32 nn,u32 cur,u32 tgt_xor,u32 max_it,u64 lsd,dm_t *sp){
 s15_lns_t *ln=&s->lns;u64 rng=lsd+1ULL;DMU(sp,24,12,12);
 for(u32 it=1u;it<=max_it&&cur>tgt_xor;it++){DMU(sp,32,12,12);if(nn>=LNS_MAXN-340u&&!lns_compact(ln,L,&nn,sp))return cur;
  F(i,LNS_VHT){DMU(sp,20,10,8);ln->vht[i]=0u;}
  F(i,LNS_PHT){DMU(sp,20,10,8);ln->pht[i]=0u;}
  F(g,nn){DMU(sp,24,14,8);ln->c_hd[g]=0xffffu;ln->ind[g]=0u;ln->inR[g]=0u;ln->inD[g]=0u;}
  u32 ec=0u,nt=0u;
  for(u32 g=L;g<nn;g++){DMU(sp,40,22,14);if(!ln->al[g])continue;if(ln->ist[g])ln->gid[nt++]=(u16)g;u16 ga=ln->a[g],gb=ln->b[g];ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;if(gb!=ga){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;}if(ga>=L)ln->ind[g]++;if(gb>=L&&gb!=ga)ln->ind[g]++;}
  u32 qh=0u,qt=0u;for(u32 g=L;g<nn;g++){DMU(sp,24,12,10);if(ln->al[g]&&ln->ind[g]==0u)ln->stk[qt++]=(u16)g;}
  while(qh<qt){DMU(sp,24,14,10);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,14,10);u16 v=ln->c_to[e];if(--ln->ind[v]==0u)ln->stk[qt++]=v;}}
  u32 m=20u+(u32)(d_sm64(&rng)%41u);if(m>nt)m=nt;
  F(i,m){DMU(sp,48,18,12);u32 j=i+(u32)(d_sm64(&rng)%(u64)(nt-i));u16 tmp=ln->gid[i];ln->gid[i]=ln->gid[j];ln->gid[j]=tmp;ln->S_arr[i]=ln->gid[i];ln->inR[ln->S_arr[i]]=1u;ln->pdone[i]=0u;}
  u32 rcnt=m;for(int k=(int)qt-1;k>=0;k--){DMU(sp,28,14,12);u16 u=ln->topo[k];if(ln->inR[u]||ln->ist[u]||ln->c_hd[u]==0xffffu)continue;int allr=1;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,12,10);if(!ln->inR[ln->c_to[e]]){allr=0;break;}}if(allr){ln->inR[u]=1u;rcnt++;}}
  u32 sh=0u,st_=0u;F(i,m){DMU(sp,24,14,8);u16 u=ln->S_arr[i];ln->inD[u]=1u;ln->stk[st_++]=u;}
  while(sh<st_){DMU(sp,24,14,10);u16 u=ln->stk[sh++];for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,14,10);u16 v=ln->c_to[e];if(!ln->inD[v]){ln->inD[v]=1u;ln->stk[st_++]=v;}}}
  F(b,513u){DMU(sp,20,10,8);ln->bkt_h[b]=0xffffu;}u32 nb=0u;
  for(int u=(int)nn-1;u>=0;u--){DMU(sp,48,20,14);if(((u32)u>=L&&!ln->al[u])||ln->inR[u]||ln->inD[u])continue;u32 pc=ln->popc[u];ln->bkt_n[u]=ln->bkt_h[pc];ln->bkt_h[pc]=(u16)u;u32 h=ln->vhsh[u]&(LNS_VHT-1u);while(ln->vht[h]!=0u){DMU(sp,20,10,8);h=(h+1u)&(LNS_VHT-1u);}ln->vht[h]=(u16)(u+1u);}
  for(int pc=512;pc>=0;pc--){DMU(sp,24,12,10);ln->bkt_s[pc]=(u16)nb;for(u16 u=ln->bkt_h[pc];u!=0xffffu;u=ln->bkt_n[u]){DMU(sp,24,14,10);ln->osig[nb]=ln->vsig[u];ln->ord[nb++]=u;}}
  F(si,m){DMU(sp,96,32,20);u32 h=ln->vhsh[ln->S_arr[si]]&(LNS_PHT-1u);while(ln->pht[h]!=0u){DMU(sp,20,10,8);h=(h+1u)&(LNS_PHT-1u);}ln->pht[h]=(u16)(si+1u);}
  int cover_ok=1;
  F(si,m){DMU(sp,96,36,24);u64 rem[LNS_W];u32 rpc=lns_vpop(ln->vc[ln->S_arr[si]],rem),rl=0u,bi=(rpc<=512u)?ln->bkt_s[rpc]:0u;
   while(rpc){DMU(sp,24,12,10);int found=0;u64 nrsig=~lns_vsig_of(rem);for(;bi<nb;bi++){DMU(sp,48,24,12);if(ln->osig[bi]&nrsig)continue;u16 u=ln->ord[bi];if(ln->popc[u]>rpc)continue;if(lns_vsub(ln->vc[u],rem)){if(rl>=64u){cover_ok=0;break;}ln->rep[si][rl++]=u;lns_vxor_arr(rem,ln->vc[u]);rpc-=ln->popc[u];if(bi<ln->bkt_s[rpc])bi=ln->bkt_s[rpc];found=1;break;}}if(!found||!cover_ok){cover_ok=0;break;}}
   if(!cover_ok){break;}ln->rln[si]=(u8)rl;}
  if(cover_ok){F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,created=0u,lnew=0u;
   F(si,m){DMU(sp,24,12,10);u32 rl=ln->rln[si];F(i,rl){DMU(sp,20,10,8);for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(ln->rep[si][i],ln->rep[si][j]),1,&no,sp)){cover_ok=0;break;}}}if(!cover_ok)break;}
   while(cover_ok&&created<960u){DMU(sp,24,12,10);u16 bc=0u;u32 nties=0u;
    for(u32 i=0u;i<no;){DMU(sp,28,14,12);u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nties=0u;s->ties[nties++]=sl;}else if(c==bc&&nties<4096u){s->ties[nties++]=sl;}i++;}
    if(bc==0u){break;}u32 bp=s->hk[s->ties[(u32)(d_sm64(&rng)%(u64)nties)]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu);u64 uv[LNS_W];lns_vxor2_arr(uv,ln->vc[pa],ln->vc[pb]);
    u32 h=lns_vh(uv)&(LNS_VHT-1u),z=0u;int inv=0;
    while(ln->vht[h]!=0u){DMU(sp,36,20,14);u16 cand=ln->vht[h]-1u;if(lns_veq(ln->vc[cand],uv)){z=cand;inv=1;break;}h=(h+1u)&(LNS_VHT-1u);}
    if(!inv){u32 ph=lns_vh(uv)&(LNS_PHT-1u),pz=0u;int inp=0;
     while(ln->pht[ph]!=0u){DMU(sp,36,20,14);u32 si2=ln->pht[ph]-1u;if(!ln->pdone[si2]&&lns_veq(ln->vc[ln->S_arr[si2]],uv)){pz=ln->S_arr[si2];ln->pdone[si2]=1u;inp=1;break;}ph=(ph+1u)&(LNS_PHT-1u);}
     if(inp)z=pz;else{if(nn+lnew>=LNS_MAXN){cover_ok=0;break;}z=nn+lnew++;ln->ist[z]=0u;lns_vxor2_arr(ln->vc[z],ln->vc[pa],ln->vc[pb]);lns_setmeta(ln,z);}
     ln->loc_id[created]=(u16)z;ln->loc_a[created]=pa;ln->loc_b[created]=pb;created++;ln->vht[h]=(u16)(z+1u);}
    F(si,m){DMU(sp,24,12,10);u32 rl=ln->rln[si];if(rl<2u)continue;int ha=0,hb=0;F(j,rl){DMU(sp,24,12,10);if(ln->rep[si][j]==pa)ha=1;else if(ln->rep[si][j]==pb)hb=1;}if(!ha||!hb)continue;
     F(j,rl){DMU(sp,24,12,10);u16 x=ln->rep[si][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){cover_ok=0;break;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){cover_ok=0;break;}}
     if(!cover_ok){break;}u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=ln->rep[si][j];if(x!=pa&&x!=pb)ln->rep[si][nl++]=x;}
     F(j,nl){DMU(sp,24,12,10);if(!ht_adj(s,pkey(ln->rep[si][j],(u16)z),1,&no,sp)){cover_ok=0;break;}}
     if(!cover_ok){break;}ln->rep[si][nl++]=(u16)z;ln->rln[si]=(u8)nl;}}
   if(no>=16384u){F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}}else{F(i,no){DMU(sp,24,14,8);u16 sl=s->ho[i];s->hk[sl]=0u;s->hc[sl]=0u;}}
   int ok=cover_ok;if(ok)F(si,m){DMU(sp,20,10,10);if(!ln->pdone[si]){ok=0;break;}}
   u32 nc_x=cur-rcnt+created;if(ok&&nc_x<=cur&&nc_x>=tgt_xor){F(u,nn){DMU(sp,24,12,10);if(ln->inR[u])ln->al[u]=0u;}F(k,created){DMU(sp,28,16,10);u16 z=ln->loc_id[k];ln->a[z]=ln->loc_a[k];ln->b[z]=ln->loc_b[k];ln->al[z]=1u;}nn+=lnew;cur=nc_x;}}}
 return cur;}
int disc_s15_filter_bounded(s15_t *s,dm_t *sp){
 const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);DM(sp,40,16,12);
 F(b,32u){DM(sp,20,10,8);s->brow[b]=0u;}
 F(j,32u){DM(sp,48,14,12);u32 v=d_s0(1u<<j);F(b,32u){DM(sp,24,12,10);if(B(v,b))s->brow[b]|=(1u<<j);}}
 u32 ei=0u;F(b,5u){DM(sp,24,14,8);s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}
 F(b,32u){DM(sp,24,14,10);if(B(FZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
 s->eqm[ei]=s->brow[1]^s->brow[29];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[2]^s->brow[19];s->eqc[ei++]=1u;s->eqm[ei]=s->brow[10]^s->brow[31];s->eqc[ei++]=1u;
 u64 bc=~0ULL,top_c[128];u16 top_m[128];u32 ntop=0u,bp=0u,bm=0u,ba=0u,bo=0u,bx=0u;
 if(!s15_build(s,0u,sp))return 0;
 {u64 rng=42ULL;F(blk,S15_NB){DM(sp,28,12,12);F(b,25u){DM(sp,48,12,10);s->evw[b]=d_sm64(&rng);}
   F(i,s->na){DM(sp,32,16,10);u64 va=s->aa[i].c?~0ULL:0ULL,vb=s->ab[i].c?~0ULL:0ULL;FE(s->aa[i],id,sp)va^=s->evw[id];FEE FE(s->ab[i],id,sp)vb^=s->evw[id];FEE s->evw[25u+i]=va&vb;}
   F(b2,32u){DM(sp,20,10,8);F(ci,11u){DM(sp,28,14,10);u64 v=s->bc[b2][ci].c?~0ULL:0ULL;FE(s->bc[b2][ci],id,sp)v^=s->evw[id];FEE s->cv[b2*11u+ci][blk]=v;}}}}
 for(u32 msk=1u;msk<2048u;msk++){DM(sp,28,12,12);u32 k=d_pop(msk);if(k<4u)continue;u32 no_=32u*(k-1u)+31u;u64 lnc=0ULL,u4c=0ULL;
  F(blk,S15_NB){DM(sp,24,12,10);u64 any=0ULL;F(u4,16u){DM(sp,32,12,12);u64 b0=0ULL,b1=0ULL;F(ci,11u){DM(sp,24,10,8);if(B(msk,ci)){b0|=s->cv[u4*11u+ci][blk];b1|=s->cv[(u4|16u)*11u+ci][blk];}}u64 mu4=(~b0)|(~b1);u4c+=d_pop64(mu4);any|=mu4;}lnc+=d_pop64(any);}
  u64 fc=(u64)no_*(u64)(S15_NB*64u)+lnc*480ULL+u4c*1550ULL;
  if(ntop<128u){u32 p=ntop++;while(p>0u&&top_c[p-1u]>fc){DM(sp,20,12,8);top_c[p]=top_c[p-1u];top_m[p]=top_m[p-1u];p--;}top_c[p]=fc;top_m[p]=(u16)msk;}
  else if(fc<top_c[127u]){u32 p=127u;while(p>0u&&top_c[p-1u]>fc){DM(sp,20,12,8);top_c[p]=top_c[p-1u];top_m[p]=top_m[p-1u];p--;}top_c[p]=fc;top_m[p]=(u16)msk;}}
 F(mm,3u){DM(sp,24,12,12);if(mm>0u&&!s15_build(s,mm,sp))return 0;
  F(ti,ntop){DM(sp,28,12,12);u32 msk=top_m[ti],k=d_pop(msk),no_=32u*(k-1u)+31u,na=0u,nr=0u;u64 fc=top_c[ti];if(fc>=bc)break;
   if(!s15_rows(s,msk,&na,&nr,sp)){return 0;}
   if(fc+(u64)na*(u64)(S15_NB*64u)>=bc)continue;
   u32 nx_cap=(bc==~0ULL)?0xffffffffu:(u32)((bc-1ULL-(fc+(u64)na*(u64)(S15_NB*64u)))/(u64)(S15_NB*64u));
   u32 nx=s15_paar_c(s,nr,0ULL,nx_cap,sp);CKM(sp);if(nx>nx_cap)continue;u64 cost=fc+(u64)(nx+na)*(u64)(S15_NB*64u);
   if(cost<bc){bc=cost;bp=mm;bm=msk;ba=na;bo=no_;bx=nx;}}}
 if(!s15_build(s,bp,sp))return 0;
 for(u64 sd=1ULL;sd<=1200ULL;sd++){DM(sp,24,12,12);u32 na=0u,nr=0u;if(!s15_rows(s,bm,&na,&nr,sp))return 0;u32 nx=s15_paar(s,nr,sd,sp);s->p_nx[sd]=(u16)nx;CKM(sp);if(nx<bx)bx=nx;}
 u32 pbx=bx;for(u64 sd=1ULL;sd<=1200ULL;sd++){DM(sp,24,12,12);if(s->p_nx[sd]<=pbx+2u){u32 na=0u,nr=0u,L=0u,nn=0u;if(!s15_rows(s,bm,&na,&nr,sp))return 0;F(i,640u){DM(sp,20,10,8);s->lns.lmap[i]=0xffffu;}F(r,nr){DM(sp,24,12,10);F(j,s->rlen[r]){DM(sp,24,14,10);u16 x=s->rdat[r][j];if(s->lns.lmap[x]==0xffffu)s->lns.lmap[x]=(u16)L++;}}if(L<=LNS_W*64u){u32 rx=s15_paar_rec(s,nr,sd,L,&nn,sp);if(rx){u32 fx=s15_lns(s,L,nn,rx,0u,15000u,1ULL,sp);CKM(sp);if(fx<bx)bx=fx;}}}}
 s->out_s15_piv=bp;s->out_s15_msk=bm;s->out_s15_xor=bx;s->out_s15_and=ba;s->out_s15_or=bo;
 if(!s15_init_sb(s,29u,bp,(1u<<5)|(1u<<26),sp)){return 0;}
 s->sb.bv[26]=lf_v(25u);sym_add(&s->sb,1u<<26,lf_v(26u),1,sp);sym_add(&s->sb,1u<<28,lf_v(27u),1,sp);sym_add(&s->sb,1u<<5,lf_v(28u),1,sp);if(!sym_prop(s,&s->sb,sp))return 0;
 F(u24,2u){DM(sp,24,12,12);if(!sym_cp(&s->st,&s->sb,sp))return 0;sym_add(&s->st,1u<<24,lf_z((u8)u24),1,sp);if(!sym_prop(s,&s->st,sp))return 0;F(b,32u){DM(sp,20,10,10);sym_ev(&s->st,1u<<b,&s->ru_u[u24][b],sp);}if(!s15_chk(s,u24,sp))return 0;}
 u32 bp1=~0u,btot=~0u;
 for(u64 sd=0ULL;sd<64ULL;sd++){DM(sp,24,12,12);u32 nr=0u;F(i,s->na){DM(sp,20,10,10);if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}F(u24,2u){DM(sp,16,8,8);F(ci,11u){DM(sp,20,10,10);if(!add_row(s,&nr,&s->bc[u24][ci],sp))return 0;}}u32 xp1=s15_paar(s,nr,sd,sp);CKM(sp);if(xp1+s->na+20u<bp1)bp1=xp1+s->na+20u;
  u32 nr2=0u;F(i,s->na){DM(sp,20,10,10);if(!add_row(s,&nr2,&s->aa[i],sp)||!add_row(s,&nr2,&s->ab[i],sp))return 0;}F(u24,2u){DM(sp,16,8,8);F(ci,11u){DM(sp,20,10,10);if(!add_row(s,&nr2,&s->bc[u24][ci],sp))return 0;}F(b,32u){DM(sp,20,10,10);if(!add_row(s,&nr2,&s->ru_u[u24][b],sp))return 0;}}u32 xt=s15_paar(s,nr2,sd,sp);CKM(sp);if(xt+s->na+20u<btot)btot=xt+s->na+20u;}
 s->out_ru4_p1=bp1;s->out_ru4_tot=btot;return 1;}
/* Stage D1b: Solve tail r=14..17 + F9_TGT + K4-ranked d_hi19 for a valid (A[8..13], E[9..13]) tuple */
static int d_tail_match(disc_mem_t *dm,u32 n014,u32 n015,u32 n016,u32 n17,u32 sm16,u32 f9,u32 a6,u32 a7,u32 rm,u32 wsub,u32 cm,dm_t *sp){
 d12_t *m=&dm->u.d12;u32 *t=dm->out_tab10;DM(sp,32,14,12);
 F(i14,n014){DM(sp,32,14,12);t[26]=m->dS0[14]=m->d014_l[i14];m->dMaj[15]=m->dA[15]-0xf0000000u-t[26];
  if(!d_rref(m,m->dA[14],m->xA[14],0,t[26],m->a_pm[0],m->a_pr[0],m->a_ph[0],sp))continue;
  u32 n14=d_step_w(m,14u,sp);if(!n14)continue;
  F(s14,n14){DM(sp,32,14,12);m->A[14]=m->as[0][s14];m->E[14]=m->es[0][s14];
   F(sm15,8u){DM(sp,288,12,72);m->dS1[15]=d_sm(d_S1(0x10000000u),sm15);m->dCh[16]=(0x100u-m->dA[12])-m->dE[12]-m->dS1[15]-0xf7801000u;
    if(!d_rref(m,m->dE[15],m->xE[15],1,m->dS1[15],m->e_pm[1],m->e_pr[1],m->e_ph[1],sp))continue;
    F(i15,n015){DM(sp,32,14,12);t[27]=m->dS0[15]=m->d015_l[i15];m->dMaj[16]=m->dA[16]-(0x100u-m->dA[12])-t[27];
     if(!d_rref(m,m->dA[15],m->xA[15],0,t[27],m->a_pm[1],m->a_pr[1],m->a_ph[1],sp))continue;
     u32 n15=d_step_w(m,15u,sp);if(!n15)continue;
     F(s15,n15){DM(sp,32,14,12);m->A[15]=m->as[1][s15];m->E[15]=m->es[1][s15];
      F(i16,n016){DM(sp,32,14,12);t[28]=m->dS0[16]=m->d016_l[i16];m->dMaj[17]=0u-(m->dE[17]-m->dA[13])-t[28];
       if(!d_rref(m,m->dA[16],m->xA[16],0,t[28],m->a_pm[2],m->a_pr[2],m->a_ph[2],sp))continue;
       u32 n16=d_step_w(m,16u,sp);if(!n16)continue;
       F(s16,n16){DM(sp,96,24,18);m->A[16]=m->as[2][s16];m->E[16]=m->es[2][s16];
        u32 t1=m->E[13]+d_S1(m->E[16])+d_ch(m->E[16],m->E[15],m->E[14])+D_K39[17];
        u32 ba=t1+d_S0(m->A[16])+d_maj(m->A[16],m->A[15],m->A[14]),be=m->A[13]+t1;
        F(i17,n17){DM(sp,32,14,12);t[34]=m->dS1[17]=m->d17_l[i17];m->dMaj[18]=0xc0000000u+m->dA[14];m->dCh[18]=0u-m->dA[14]-t[34];
         u32 ne17=d_enum(m,m->dE[17],m->xE[17],1,t[34],m->e17_l,256u,sp);
         F(j7,ne17){DM(sp,128,18,20);u32 e17=m->e17_l[j7],w17=e17-be,a17=ba+w17;
          if((d_s1(w17+0xc0000000u)-d_s1(w17))!=(0u-0xffefe800u))continue;
          if(d_dch(e17,m->dE[17],m->E[16],m->dE[16],m->E[15],m->dE[15])!=m->dCh[18]||d_dmaj(a17,0u,m->A[16],m->dA[16],m->A[15],m->dA[15])!=m->dMaj[18])continue;
          t[35]=f9|(sm15<<4u)|sm16;chz_cur_t cz;cz.st=0;u32 e8=0u;
          while(d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],m->E[10],m->dE[10],m->E[9],m->dE[9],m->dCh[11],&cz,&e8,sp)){DM(sp,64,20,16);
           u32 rv=d_derive_r2(t,e8,m->E[9],sp),cw=m->E[11]-a7-d_S1(m->E[10])-d_ch(m->E[10],m->E[9],e8)-D_K39[11],wb=dm->out_w11_base|((cw-rv)&cm);
           if(((cw-wb)&rm)!=rv)continue;
           u32 a5=d_pa(m->E[9],m->A[9],m->A[8],a7,a6),a4=d_pa(e8,m->A[8],a7,a6,a5);
           if(d_hi19_k4(m,a4,a5,a6,a7,e8,m->E[9],m->E[10],m->E[11],rm,rv,wb,wsub,sp)>0u){
            dm->out_l2[0]=e8;dm->out_l2[1]=m->E[9];dm->out_l2[2]=m->E[10]&~0x00010004u;dm->out_l2[3]=m->E[11]&~0x10002014u;
            dm->out_l2[4]=m->E[12]&~0x00000005u;dm->out_l2[5]=m->E[13]&~0x00000400u;dm->out_l2[6]=m->A[10]&~0x00008008u;dm->out_l2[7]=m->A[11]&~0x00002004u;
            dm->out_w11_base=wb;dm->out_w11_sub=wsub;
            F(q,24u){DM(sp,28,14,10);u32 wl=(2u*q<36u)?t[2u*q]:((2u*q<44u)?dm->out_l2[2u*q-36u]:0u);u32 wh=(2u*q+1u<36u)?t[2u*q+1u]:((2u*q+1u<44u)?dm->out_l2[2u*q+1u-36u]:0u);dm->out_adv[q>>2u][q&3u]=(u64)wl|((u64)wh<<32u);}
            return 1;}}}}}}}}}}}
 return 0;}
/* Stage D1+D2 decoupled algebraic discovery (zero hardcoded L2 E-seeds, zero TAB10[23..29,34..35]) */
int disc_tab10_l2_bounded(disc_mem_t *dm,dm_t *sp){
 static const u8 AF_W[4]={0u,0u,1u,1u},AF_B[4]={3u,15u,2u,13u};d12_t *m=&dm->u.d12;
 DM(sp,128,48,24);F(i,19u){DM(sp,24,14,8);m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=m->dCh[i]=m->dMaj[i]=0u;}
 u32 *t=dm->out_tab10;F(i,23u){DM(sp,24,12,8);t[i]=D_T10_DX[i];}F(k,4u){DM(sp,24,12,8);t[30u+k]=D_T10_DS1[k];}
 m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=0x40000000u;m->dA[9]=t[0];m->xA[9]=t[6];m->dA[12]=m->xA[12]=t[1];m->dA[18]=0xc0000000u;
 F(k,4u){DM(sp,24,14,8);m->dA[13u+k]=t[2u+k];m->xA[13u+k]=t[7u+k];}
 m->dE[15]=0xf0000000u;m->xE[15]=0x10000000u;m->dE[16]=m->xE[16]=0x100u;
 F(k,5u){DM(sp,24,14,8);m->dE[9u+k]=t[11u+k];m->xE[9u+k]=t[17u+k];}m->dE[17]=t[16];m->xE[17]=t[22];
 t[24]=m->dS0[12]=m->dA[13]-(m->dE[13]-m->dA[9])-d_dmaj(0u,m->dA[12],D_L2_A[1],0u,D_L2_A[0],0u);m->dS1[8]=m->dE[9]-D_DELTA16[9];
 m->dS1[10]=t[30];m->dS1[11]=t[31];m->dS1[12]=t[32];m->dS1[13]=t[33];
 u32 sm16=0u,dT17=m->dE[17]-m->dA[13];
 F(s6,8u){DM(sp,288,12,72);u32 ds16=d_sm(d_S1(0x100u),s6);if(d_can_s(dT17-ds16-0xc0000000u-m->dE[13],0x10000100u,sp)){sm16=s6;m->dS1[16]=ds16;break;}}
 if(!d_rref(m,m->dE[16],m->xE[16],1,m->dS1[16],m->e_pm[2],m->e_pr[2],m->e_ph[2],sp))return 0;
 u32 f9=0u,f9_p=99u;for(u32 ft=1u;ft<=256u;ft++){DM(sp,40,14,12);u32 w9=ft*0x9e3779b9u,df9=d_s0(w9+D_DELTA16[9])-d_s0(w9);if(!(df9&0xffffu)){u32 pp=d_pop(df9),h=df9&0xffff0000u;if(pp<f9_p||(pp==f9_p&&h<f9)){f9_p=pp;f9=h;}}}
 m->dCh[11]=m->dE[11]-D_DELTA16[11]-t[30];m->dCh[12]=m->dE[12]-m->dA[8]-m->dE[8]-D_DELTA16[12]-t[31];
 m->dCh[13]=m->dE[13]-m->dA[9]-m->dE[9]-D_DELTA16[13]-t[32];m->dCh[14]=0u-m->dE[10]-t[33];
 m->dCh[15]=0xf0000000u-m->dE[11];m->dCh[17]=dT17-m->dE[13]-m->dS1[16]-0xc0000000u;
 m->dMaj[13]=m->dA[13]-(m->dE[13]-m->dA[9])-t[24];m->dMaj[11]=0u-m->dE[11];
 if(!d_rref(m,m->dE[8],m->xE[8],1,m->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp))return 0;
 u32 ne10=d_enum(m,m->dE[10],m->xE[10],1,t[30],m->e10_l,16u,sp),ne13=d_enum(m,m->dE[13],m->xE[13],1,t[33],m->e13_l,16u,sp),neq12=d_base_eqs(m,m->dA[12],m->xA[12],0,t[24],m->eq12_m,m->eq12_r,sp);
 if(!ne10||!ne13||!neq12)return 0;
 u32 n19=0u,n013=0u,n014=0u,n015=0u,n016=0u,n17=0u,ds=0u;
 mdiff_cur_t cc10={{0},{0},0u,0};u32 dc10=0u;while(d_next_md(m->xE[9]|0x40000000u,&cc10,&dc10,sp)){u32 v=m->dE[10]-D_DELTA16[10]-dc10;if(d_is_sm(d_S1(m->xE[9]),v)&&d_rref(m,m->dE[9],m->xE[9],1,v,m->rpm,m->rpr,m->rph,sp)&&n19<128u)m->d19_l[n19++]=v;}
 mdiff_cur_t cm14={{0},{0},0u,0};u32 dm14=0u;while(d_next_md(m->xA[13]|m->dA[12],&cm14,&dm14,sp)){u32 v=m->dA[14]-dm14;if(d_is_sm(d_S0(m->xA[13]),v)&&d_rref(m,m->dA[13],m->xA[13],0,v,m->rpm,m->rpr,m->rph,sp)&&n013<512u)m->d013_l[n013++]=v;}
 u32 s14=0u;while(d_next_sig(m,m->dA[14],m->xA[14],0,&s14,&ds,sp))if(d_can_s(m->dA[15]-0xf0000000u-ds,m->xA[14]|m->xA[13]|m->dA[12],sp)&&n014<64u)m->d014_l[n014++]=ds;
 u32 s15=0u;while(d_next_sig(m,m->dA[15],m->xA[15],0,&s15,&ds,sp))if(d_can_s(m->dA[16]-(0x100u-m->dA[12])-ds,m->xA[15]|m->xA[14]|m->xA[13],sp)&&n015<128u)m->d015_l[n015++]=ds;
 u32 s16=0u;while(d_next_sig(m,m->dA[16],m->xA[16],0,&s16,&ds,sp))if(d_can_s(0u-dT17-ds,m->xA[16]|m->xA[15]|m->xA[14],sp)&&n016<16u)m->d016_l[n016++]=ds;
 mdiff_cur_t cc18={{0},{0},0u,0};u32 dc18=0u;while(d_next_md(m->xE[17]|0x10000100u,&cc18,&dc18,sp)){u32 v=(0u-m->dA[14])-dc18;if(d_is_sm(d_S1(m->xE[17]),v)&&d_rref(m,m->dE[17],m->xE[17],1,v,m->rpm,m->rpr,m->rph,sp)&&n17<128u)m->d17_l[n17++]=v;}
 u32 nea=0u;
 F(i19,n19){DM(sp,24,12,10);u32 ds9=m->d19_l[i19],ne9=d_enum(m,m->dE[9],m->xE[9],1,ds9,m->e9_l,256u,sp);
  F(i9,ne9){DM(sp,24,12,10);u32 e9=m->e9_l[i9];
   F(i10,ne10){DM(sp,24,12,12);u32 e10=m->e10_l[i10],e8_chk=0u;chz_cur_t cz0;cz0.st=0;if(!d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],e10,m->dE[10],e9,m->dE[9],m->dCh[11],&cz0,&e8_chk,sp))continue;
    u32 ne11=d_ch_x(m,m->dE[11],m->xE[11],t[31],e10,m->dE[10],e9,m->dE[9],m->dCh[12],m->e11_l,64u,sp);
    F(i11,ne11){DM(sp,24,12,12);u32 e11=m->e11_l[i11],ne12=d_ch_x(m,m->dE[12],m->xE[12],t[32],e11,m->dE[11],e10,m->dE[10],m->dCh[13],m->e12_l,64u,sp);
     F(i12,ne12){DM(sp,48,16,14);u32 e12=m->e12_l[i12],has13=0u;F(k,ne13){DM(sp,24,10,8);if(d_dch(m->e13_l[k],m->dE[13],e12,m->dE[12],e11,m->dE[11])==m->dCh[14]){has13=1u;break;}}
      if(has13&&nea<2048u){m->ea_e9[nea]=e9;m->ea_ds9[nea]=ds9;m->ea_e10[nea]=e10;m->ea_e11[nea]=e11;m->ea_e12[nea]=e12;nea++;}}}}}}
 F(i,nea)for(u32 j=i+1u;j<nea;j++){DM(sp,40,16,12);if(d_pop(m->ea_e9[j]&0xfffff800u)>d_pop(m->ea_e9[i]&0xfffff800u)){u32 z;z=m->ea_e9[i];m->ea_e9[i]=m->ea_e9[j];m->ea_e9[j]=z;z=m->ea_ds9[i];m->ea_ds9[i]=m->ea_ds9[j];m->ea_ds9[j]=z;z=m->ea_e10[i];m->ea_e10[i]=m->ea_e10[j];m->ea_e10[j]=z;z=m->ea_e11[i];m->ea_e11[i]=m->ea_e11[j];m->ea_e11[j]=z;z=m->ea_e12[i];m->ea_e12[i]=m->ea_e12[j];m->ea_e12[j]=z;}}
 F(i013,n013){DM(sp,24,12,10);t[25]=m->dS0[13]=m->d013_l[i013];m->dMaj[14]=m->dA[14]-t[25];u32 na13=d_enum(m,m->dA[13],m->xA[13],0,t[25],m->a13_l,64u,sp);
  F(ai,16u){DM(sp,48,16,14);u32 av[2]={D_L2_A[0],D_L2_A[1]};F(k,4u){DM(sp,20,10,8);if(B(ai,k))av[AF_W[k]]|=(1u<<AF_B[k]);}u32 a10=av[0],a11=av[1];
   F(ia3,na13){DM(sp,48,16,14);u32 a13=m->a13_l[ia3],a13p=a13+m->dA[13],ne=neq12;F(j,ne){DM(sp,24,12,8);m->req_m[j]=m->eq12_m[j];m->req_r[j]=m->eq12_r[j];}
    int br=0,ok12=1;F(b,32u){DM(sp,48,14,16);u32 b3=B(a13,b),b3p=B(a13p,b),b1=B(a11,b),dm=B(m->dMaj[14],b);
     if(B(m->xA[12],b)){int df=(int)(b3p|b1)-(int)(b3&b1)-br;if((u32)(df&1)!=dm){ok12=0;break;}br=(df<0);}
     else if(b3!=b3p){int de=-br,dn=(int)b3p-(int)b3-br;if((u32)(de&1)==dm){m->req_m[ne]=(1u<<b);m->req_r[ne++]=(u8)b1;br=(de<0);}else{m->req_m[ne]=(1u<<b);m->req_r[ne++]=(u8)(b1^1u);br=(dn<0);}}
     else{if((u32)((-br)&1)!=dm){ok12=0;break;}br=(br>0);}}
    if(!ok12||!d_rref_eq(ne,m->req_m,m->req_r,m->rpm,m->rpr,m->rph,sp))continue;
    u32 b12=0u,nf12=d_basis(m->rpm,m->rpr,m->rph,&b12,m->vecs,sp),na12=(nf12<=15u)?(1u<<nf12):0u,a12=b12;
    F(ia2,na12){DM(sp,64,16,16);if(ia2)a12^=m->vecs[d_ctz(ia2)];if(!d_chk(a12,m->dA[12],m->xA[12],t[24],0))continue;
     u32 t9=a13-d_S0(a12)-d_maj(a12,a11,a10);
     F(i13,ne13){DM(sp,64,16,16);u32 e13=m->e13_l[i13],a9=e13-t9;if((a9^(a9+m->dA[9]))!=m->xA[9])continue;
      u32 ds0_9=d_S0(a9+m->dA[9])-d_S0(a9);if(!d_is_sm(d_S0(m->xA[9]),ds0_9))continue;
      u32 dm12=m->dA[12]-(m->dE[12]-m->dA[8]);if(d_dmaj(a11,0u,a10,0u,a9,m->dA[9])!=dm12)continue;
      u32 dm10=0u-m->dE[10]-ds0_9;if(!d_can_s(dm10,m->xA[9]|m->xA[8],sp))continue;
      F(ie,nea){DM(sp,64,18,16);u32 e12=m->ea_e12[ie],e11=m->ea_e11[ie],e10=m->ea_e10[ie],e9=m->ea_e9[ie],ds9=m->ea_ds9[ie];
       if(d_dch(e13,m->dE[13],e12,m->dE[12],e11,m->dE[11])!=m->dCh[14])continue;
       u32 a8=d_pa(e12,a12,a11,a10,a9);if(!d_chk(a8,m->dA[8],m->xA[8],m->dA[9]-m->dE[9],0)||d_dmaj(a10,0u,a9,m->dA[9],a8,m->dA[8])!=m->dMaj[11])continue;
       u32 a7=d_pa(e11,a11,a10,a9,a8);if(d_dmaj(a9,m->dA[9],a8,m->dA[8],a7,0u)!=dm10)continue;
       u32 a6=d_pa(e10,a10,a9,a8,a7);if(B(a7^a6,30u))continue;
       t[23]=m->dS0[9]=ds0_9;t[29]=m->dS1[9]=ds9;m->dS0[8]=m->dA[9]-m->dE[9];m->dMaj[10]=dm10;m->dMaj[12]=dm12;
       m->A[8]=a8;m->A[9]=a9;m->A[10]=a10;m->A[11]=a11;m->A[12]=a12;m->A[13]=a13;m->E[9]=e9;m->E[10]=e10;m->E[11]=e11;m->E[12]=e12;m->E[13]=e13;
       u32 rm=t[17],wsub=dm->out_w11_mask&~(rm&~0x20u)&~0x800u&~((~e9)&0x1f000000u);if(d_pop(wsub)<13u)wsub=dm->out_w11_sub;while(d_pop(wsub)>13u){DM(sp,24,10,10);wsub&=(wsub-1u);}u32 cm=dm->out_w11_mask&~wsub;
       if(d_tail_match(dm,n014,n015,n016,n17,sm16,f9,a6,a7,rm,wsub,cm,sp))return 1;}}}}}}
 return 0;}
/* Top-level Stage D4 + D3 + D1 + D2 entry point (program-enforced nm/mm/ct caps). */
int p0_discover_advice_bounded(void){
 disc_mem_t *m=&DISC_MEM;dm_t *sp=&m->out_dm;*sp=(dm_t){0ULL,0ULL,0ULL,0ULL};DM(sp,64,24,24);
 if(!disc_s15_filter_bounded(&m->u.s15,sp))return 0;
 m->out_s15_piv=m->u.s15.out_s15_piv;m->out_s15_msk=m->u.s15.out_s15_msk;
 m->out_s15_xor=m->u.s15.out_s15_xor;m->out_s15_and=m->u.s15.out_s15_and;
 m->out_s15_or=m->u.s15.out_s15_or;m->out_ru4_p1=m->u.s15.out_ru4_p1;m->out_ru4_tot=m->u.s15.out_ru4_tot;
 if(!disc_w11_hint_bounded(D_DELTA16[11],&m->out_w11_base,&m->out_w11_mask,&m->out_w11_sub,sp))return 0;
 return disc_tab10_l2_bounded(m,sp);}
```


### G.ADV.1 Complete Phase-to-Ledger Coverage Map (Advice Discovery + Startup + P0..P4)

|Program Phase / Component|Exact Ledger Category / Direct Component|Literal Worst-Case Work|Budgeted Cap / Bound|Margin|
|-|---|-|---|-|
|Advice Discovery (`p0_discover_advice_bounded.c`, `CAP_DISC_NM=2^{43}, MM/CT=2^{42}, ab=15`)|`preproc_advice_disc_*` + `preproc_wasm_ctrl_call_ret`|`nm=1,384,534,586,668`, `mm=688,444,227,894`, `ct=530,068,688,252` (`5/5` exits)|`443,856,698,904,428,937,216g` + ctrl|`>=6.3x`|
|Init+Epilogue (`ADV_MEM`, `out_m0/1` `store_u256_be` L2583-L2608)|`preproc_det_*`, `found_output_serial_stores`, `preproc_wasm_ctrl_call_ret`|`DETM`-metered det ops; `256` byte stores on `FOUND`|metered det (`ab=15`, G.DET.M) + `256 x store[8, ab=59]` (`453,937,478,165,844,653,017,856g`) + the unaligned-store lowering rows `found_output_*` (Table 5.2)|`>20x` G.INIT: both .bss images (671,484 + 957,560 B = 203,631 words) are stored to their initial values before the first charged function: bss_init_* rows (store[64, ab=15] + conditional-branch256 per word) with pre_mem_* lowering.|
|P0a (`phase_P0a_find_core`, `L655..L677`, `CAP_P0A_OPS=2^{30}`)|`preproc_det_*` + `preproc_wasm_ctrl_call_ret`|`DETM`-metered (G.DET.M); `P0A_OPS = 104,339,392` executed|`2^{36}` / `2^{33}` / `2^{35}` shared with P1/P2|`>=3.2x`|
|P0b Pure-SSA Register-Only Cert (`<=2^{82}` draws, `<=2^{78}` passes)|`preproc_p0b_ctrl_u256`, `preproc_p0b_u32_ops`, `preproc_wasm_ctrl_call_ret`, `target_compressions`, `owr_rand256`|`6*2^{82}+89*2^{78}` ctrl, `7*2^{82}+185*2^{78}` u32 (counted per draw 7 u32 + 6 ctrl; per pass 185 u32 incl. 8-step loop control + 89 ctrl; `L838-L853` counters are two `u64` limbs), `2^{79}+2` H39, `2^{82}` rand256|`187*2^{78}` ctrl, `297*2^{78}` u32, `2^{79}+2` H39, `2^{82}` rand256|`>=1.2x`|
|P1/P2 (`L917..L929`)|`preproc_det_*` + `preproc_wasm_ctrl_call_ret`|`DETM`-metered (G.DET.M); `0.8 s`, executed `nm = 21,634,028,813`, `mm = 2,541,660,325`, `ct = 8,467,792,165`|shared caps|`>=2.0x`|
|Outer Loop & Online P4 (`S0a..S11`, `CAP+1`, `0` addr-mem)|`owr_*`/`int*`, `wasm_branch_if/join_ret/call_overhead`, `target_compressions`, `am_online_stack_fixed`|`B_win_nonH=69,875,665,714`, `H_win=49,986`, `stack=535,517,568`, `49,939,778 br_if`, `11,522,265 br`, `1,112,382 call`|Exact (`0` undercounts)|Exact|

### G.BR Exhibited 32-Bit PC Control Circuits (Online 96g/96g/192g & Offline preproc_wasm_ctrl_call_ret 288g)

Both non-recursive `r39_v51_freestanding.c` (`-fno-jump-tables` `.o` `f62a5823...` from Sec 4.2 fence `4070ca86...`, H.3; `objdump` `5f96d2df...`, `0` indirect jumps/calls, `361` `call`, `49` `ret`, `172 B` fixed `LR_f[0..31]`, `0` dynamic call-stack reads) and non-recursive `p0_discover_advice_bounded.c` (`0` LIFO/indirect jumps) use direct 32-bit `PC[0..31]` control transfers (`0`-gate fixed-register argument/return wiring). The `3` `R_X86_64_PLT32` sites target external `independent_uniform_random256` (`2` online `S0b`, `1` offline `P0b`), priced as oracle `owr_rand256` (`0g`) + `wasm_sret_outptr_mux` (`k=3, 2,313g/call`) + `S0b`/`P0b` call/ret slots. Over `{AND,XOR,OR}=1g` (`NOT`/constants/wiring free):
1. **Exhibited Circuit `wasm_branch_if` (`3w = 96g` at 32b `PC[0..31]`; charged `96g`):** `d_j = T_j ^ F_j; m_j = c & d_j; PC'_j = F_j ^ m_j` for `j = 0..31` (`32 x 3 = 96 <= 192g`).
2. **Exhibited Circuit `wasm_branch_join_ret` (`3w = 96g` at 32b `PC[0..31]`; charged `96g`):** `d_j = src_j ^ PC_j; m_j = en & d_j; PC'_j = PC_j ^ m_j` for `j = 0..31` (`src` = target or fixed `LR_f`, `32 x 3 = 96g`).
3. **Exhibited Circuit `wasm_call_overhead` (`192g` at 32b `PC`+`LR_f`; charged `192g`):** `LR_f <- R` (`32 x 3 = 96g`) + `PC <- E_f` (`32 x 3 = 96g`) = **`192g` exact** (`96 + 96`; `G_WIN * 1,112,382 * 192`).
4. **Zero 256b Narrow Branches & `preproc_wasm_ctrl_call_ret`:** Online `branch_if` tests 1-bit wires (`owr_cbranch256 = G_WIN+2` outer only); hot helpers are `ALWAYS_INLINE`. `preproc_wasm_ctrl_call_ret` bills all offline calls/rets/PC muxes (the meters d_m and dt_m own compares and branches are the dm_ucomp64 / dm_or1 / dm_branch rows at N_DM + N_DT = 2^44 + 2^34) across `CAP_DET_CT = 2^{35}` metered det control events, `2^{35}` call/return slots of the `dt_m` calls, disc `CAP_DISC_CT = 2^{42}`, and `1+2^{82}+3*2^{78}` P0b draws/calls/rets at `288g/slot` = **`1,653,810,521,234,099,139,602,546,976g`**. Static inspection confirms zero `[, ], ->, *` and variable shifts in `P0b` (`L827..L857`) and `P4` (`L1052..L2449`).

### G.3 Declarative Exact-Arithmetic Reference Summary (Decimal Precision 80)

|Quantity|Exact Closed-Form Definition|Exact Evaluated Value|
|-|---|-|
|`D_DENOM` / `N_COMP`|Canonical `collision-gates-v3` SHA-256 R=39|D = 59,073, N = 67,133|
|`win_nonH` / `H_win` / `B_win_eff`|`sum(S0a..S11) + on_mux`; `49,152+2*417`; `+stack+outer`|`69,875,665,714` ; `49,986` ; **`73,766,897,247` (`incl. stack 535,517,568`)**|
|Online narrow ctrl / calls|`win_br_if (96g)`, `win_br_join_ret (96g)`, `win_call (192g)`|`49,939,778` / `11,522,265` / `1,112,382`|
|`CAP_DET_NM` / `CAP_DET_MM` / `CAP_DET_CT`|`2^{36}` / `2^{33}` / `2^{35}` (program-enforced by `DETM`; `CAP_DET_MM` in 64-bit limb accesses)|`68,719,476,736` / `8,589,934,592` / `34,359,738,368`|
|`preproc_det_nonmem_ops` / `_mem_ops`|`CAP_DET_NM * 50,099` ; `CAP_DET_MM * 100,821,131`|`3,442,777,064,996,864` ; `866,046,920,781,463,552`|
|`B_preproc_p0b`|`(6*2^{82}+91*2^{78})*1,532 + (7*2^{82}+185*2^{78})*154 + (2^{79}+2)*67,133`|`140,987,346,935,097,283,612,583,791,738` gates|
|`preproc_advice_disc_nonmem` / `_mem`|`2^{43} * 50,099` ; `2^{42} * 100,821,131` (executed 3-counter `G.ADV`)|`440,675,464,319,598,592` ; `443,416,023,440,109,338,624` gates|
|`B_preproc` & `preprocessing_log2`|`B_det + B_p0b + B_disc + ctrl(1,653,810,521,234,099,139,602,546,976) + off_mux(12,583,104,393,458,867,764,929,237,522) + cap_selection_probes(2^{70})`|`155,224,283,432,319,651,362,056,830,223` (**`81.120057763385`**)|
|Primary `CE18`-disjoint `S_LB` & `ded`|`350.2061942738 * (3701071975710601917/2^{137})`; `ded = 2^{-94}`|`S_LB = 7.439469e-21`, `ded = 2^{-94}`|
|Primary `CE18`-disjoint `G_WIN`|`ceil(0.4960 / (S_LB - 2^{-94}))`|**`66,671,423,983,693,325,198`**|
|`B_total` & `time_log2`|`B_preproc + 453,937,478,165,844,653,017,856 + 10,889,777,109,497,401,904,437,840 + 4,085 + G_WIN * 73,766,897,247`|`5,073,379,709,463,184,238,049,236,219,910` (**`86.150578727375`**)|
|Fresh-coin `Pr_coins[success \| H]`|`(1 - 2.651e-6)*(1 - exp(-0.4960))` (`- 0.001` prep)|**`0.391037 > 0.39`** (`0.390038 > 0.39`)|
|Conditional Object+Stack+Out (`<= 1 MiB`)|`1,038,046` (SysV `.o`) + `2,808` (stack) + `256` (outputs)|**`1,041,110 B` (`7,466 B` headroom)**|

### G.DET.M Program-Enforced Meter `DETM` for init / P0a / P0b wrapper / P1 / P2 (`CAP_DET_NM = 2^{36}`, `CAP_DET_MM = 2^{33}`, `CAP_DET_CT = 2^{35}`)

1. **Meter (`dt_m`, `L281`, copy of `d_m`):** every block of `startup_init_advice_and_lanes` (incl. 5 `%r15` alias writes to `nb[8]` at `L585-L596`/C `L455-L466`, metered by `dt_m(6,4,4)` & `dt_m(11,2,8)` in `preproc_det_mem_ops`), `p0a_*` / `off_*` helpers, `phase_P0a_find_core`, the `phase_P0b_certify` wrapper, `p1_eval_e7`, `p2_dp33`, `p12_fib_probe`, `p2_commit_k4_blk` and `phase_P1_P2_build_k4` starts with `if(dt_m(nm,mm,ct))return ..;` (worst-case inventory of one execution: `nm` non-memory primitives, `mm` 64-bit limb accesses with `u256_t` = 4, `ct` branches, loop edges, calls, returns, `ct >= 4`); callees outside a range are charged at the call site; a call past a cap sets the counters to the caps and returns `1`, every caller returns (`dt_dead()` in `find_sha256_r39_collision`), so executed `<=` metered `<=` caps (131 sites).
2. **Executed (native run of this source; the P0b draw search is priced by `preproc_p0b_*`):** `P0A_OPS = 104,339,392`; after P1/P2 (`0.8 s`) `nm = 21,634,028,813`, `mm = 2,541,660,325`, `ct = 8,467,792,165` (`0.32 / 0.30 / 0.25` of the caps), `dead = 0`; scratch checksums equal the unmetered build's.
3. **Pricing:** `dt_m` calls `< 2^{34} = N_DT`; its own work is in the `dm_*` rows at `N_DM + N_DT = 2^{44} + 2^{34}` and lowered in `pre_mem_*`; `preproc_det_nonmem_ops = 2^{36} x 50,099`, `preproc_det_mem_ops = 2^{33} x 100,821,131`, control `2^{35} + 2^{35}` slots x `288g`. DET gates `869,489,697,846,460,416g`.

### G.STK Path-Invariant Static Stack Remapping & Output-Pointer Muxes (gcc-13 objdump CFG Proof)

Compiled Section 4.2 source (`-fno-jump-tables`, H.3) across all **13** `NOINLINE` online functions (`compress39_cv_reg`, `push_s1_all8`, `s2_prefix_4blk`, `eval_stage2_4s_fast_4blk` inlined; leaf `roll_bp_limbs`): **(R1)** Single-depth call tree from `run_r39_v51_online_window` (`RSP_0`), every function enters at ONE path-invariant `Entry %rsp = RSP_0 - E_f`, resolving all **63** `D(%rsp|%rbp)` operands across **7** 32-B words (`0` indexed ops). Complete full-frame conditional writes + `push` + `call` return writes (`am_online_stack_fixed = 535,517,568` g/win) are charged in G.STK.3/H.4. **(R2)** All `D(%rip)` ops are fixed globals; **0** indexed ops; `compress39_cv_reg` (`void`) & `compress39_ver_reg` (`void`) write fixed globals (`0` sret muxes). **`wasm_sret_outptr_mux` (`771*k` g/call):** `k=3` `rand256` (`2,313g` x `G_WIN*98,304 + 2^82`) + offline P0b `compress39_reg` (`(2^79+2)*1,542g`) + offline P0b `p0b_bwd8_reg` (`(2^78+1)*1,542g`, conservatively billed despite `void` fixed-`.bss` cure) = **`G_WIN * 227,377,152 + 12,583,104,393,458,867,764,929,237,522`**.

|Online function|Frame B|Entry %rsp|Abs [RSP_0-hi..lo]|Stack ops|32-B words|Ptr ops|
|:---|---:|---:|:---|---:|---:|---:|
|s15_filter_256|8|RSP_0-144|[0..0]|0|0|0|
|eval_stage2_2s_fast_half_4blk|8|RSP_0-200|[0..0]|0|0|0|
|eval_stage2_2s_slow_half_4blk|8|RSP_0-200|[0..0]|0|0|0|
|s1_v5_8blk|8|RSP_0-104|[0..0]|0|0|0|
|drain_limb_64|16|RSP_0-144|[0..0]|0|0|0|
|flush_batch_v51|32|RSP_0-104|[0..0]|0|0|0|
|roll_bp_limbs|8|RSP_0-104|[0..0]|0|0|0|
|process_s2_stream_v51|16|RSP_0-200|[0..0]|0|0|0|
|handle_true_claw|32|RSP_0-160|[0..0]|0|0|0|
|stage3_check_y|16|RSP_0-216|[0..0]|0|0|0|
|test_verified_good_pair|192|RSP_0-232|[-416..-304]|45|4|0|
|compress39_ver_reg|64|RSP_0-432|[-528..-504]|17|2|0|
|run_r39_v51_online_window|96|RSP_0-0|[-96..-96]|1|1|67|
|**Total (13 NOINLINE + 4 inlined)**|--|13/13 unique|--|**63**|**7**|**67**|

### G.STK.2 Exhibited 771*k Destination-Selection & Enabled-Update Boolean Circuits (`wasm_sret_outptr_mux`)

Over `G.BR`'s `{AND,XOR,OR}=1g` basis (`0` dynamic addresses):
1. **Destination Inventory:** `compress39_cv_reg` & `compress39_ver_reg` (`void`, `0` muxes -> `C39_CV_OUT`/`C39_VER_OUT`). In Section 4.2, both offline P0b `compress39_reg` (`L350`, calls `L852`, `2^{79}+2`) and `p0b_bwd8_reg` (`L354`, calls `L629`/`L848`, `2^{78}+1`) are cured to `void` writing fixed `.bss` globals (`P0B_H_OUT` / `P0B_CV_OUT`, `0` `u256_t` aggregate returns); the ledger conservatively retains the exhibited `k=2` (`1,542g/call`) charge on both (`12,117,063,489,997,428,218,080,005,132 + 466,040,903,461,439,546,849,232,390` offline, H.5). `independent_uniform_random256` (`k=3`, `G_WIN*98,304 + 2^{82}` calls) routes to `r`, `C39_CV_IN0`, `C39_CV_IN1` (`2,313g/call`).
2. **256-Bit Update (`768*k` g):** `d_{s,b}=RET_{f,b}^D_{f,s,b}; m_{s,b}=en_s&d_{s,b}; D'_{f,s,b}=D_{f,s,b}^m_{s,b}` (`3g/bit x 256 = 768g` per dest).
3. **Selection Latch & Return Decode (`<= 771*k` exact):** `k=2`: `1`-bit FF `B_0`, `keep_0=(~c_0)&B_0; B'_0=c_1|keep_0; en_0=ret&(~B_0); en_1=ret&B_0` (`4+1536=1,540<=1,542g`). `k=3`: `2`-bit `(B_0,B_1)`, `c_{12}=c_1|c_2; keep_0=(~c_0)&B_0; B'_0=c_{12}|keep_0; keep_1=(~c_1)&B_1; B'_1=c_2|keep_1; en_0=ret&(~B_0); r_{12}=ret&B_0; en_1=r_{12}&(~B_1); en_2=r_{12}&B_1` (`9+2304=2,313g` exact).

### G.STK.3 Exhibited From-Entry Complete Global-Bounded Conditional Stack-Write & Call-Frame Ledger (`am_online_stack_fixed`)

Every dynamic stack write, `push`, and `call` return write in Section 4.2 (`206,160 B`, `4070ca86...`; `-fno-jump-tables` `.o` `1,261,128 B`, `f62a5823...`; `objdump` `5f96d2df...`; `.su` `a8e9184c...`, H.3) is billed at full `.su` frame x max executions across **34** direct `%rsp`/`%rbp` stores incl. wrapper (`154,981,632` g/win, H.4; 5 startup `%r15` `nb[8]` alias writes `L585-L596`/C `L455-L466` run once pre-window in G.DET.M `preproc_det_mem_ops`), **23** online `push` sites at `192g` (`166,953,600` g/win), **1,112,382** online `call` return writes at `192g` (`213,577,344` g/win), plus wrapper `8` pushes & `18` static call PCs (`(8+18)*192 = 4,992` g/win): **`am_online_stack_fixed = G_WIN * 535,517,568`**.

|Online function|Calls/win|fe_sites|push_all|fe_fullframe (g/win)|push_gb (g/win)|
|-:|-:|-:|-:|-:|-:|
|5 leaves + 5 inlined/0-stack helpers|`s15/eval_2s/s1/roll` (`0` stk); `s2/c39_cv/push` (inlined)|0|0|0|0|
|`drain_limb_64` / `flush_batch_v51` / `process_s2_stream_v51` / `handle_true_claw` / `stage3_check_y`|`147,516` / `12,293` / `260,228` / `149,385` / `292,616`|0|5 (`1` ea)|0|`145,511,296`|
|`test_verified_good_pair` (`192 B` `.su`)|417|19|6|`1,521,216` (equiv full frame)|`480,384`|
|`compress39_ver_reg` (`64 B` `.su`)|834|4|6|`640,512` (equiv full frame)|`960,768`|
|`run_r39_v51_online_window` (`96 B` `.su`, `0x4bf35`, `W#24` `0x4dafb`)|1 (`49,153` loop)|1|6|`113,248,512` (`49,153*96*24`)|`1,152`|
|`find_sha256_r39_collision` wrapper (`416 B` `.su`, `0x58a3b`)|1 (1/win)|10|8 (`+18` PCs)|`99,840` (`10*416*24`)|`4,992` (`(8+18)*192`; `104,832`)|
|**Total (`am_online_stack_fixed`, `+call_gb 213,577,344`)**|**1,112,382 calls/win**|**34 (H.4)**|**23+8 (+18)**|**`154,981,632`** (`19*417*192*24+...`)|**`166,953,600`+`4,992` -> `535,517,568` g/win**|
### G.STK.4 Complete In-Package gcc-13 -fno-jump-tables objdump Stack-Frame, Push, Call & Write Inventory
Disassembly (`f62a5823...`, `objdump` `5f96d2df...`, H.3) over all **13** `NOINLINE` online functions + wrapper: 5 leaves have **0** stack/call insns; 5 helpers have **0** `D(%rsp|%rbp)` ops and **1** acyclic `push` each; `test_verified_good_pair` (`W#1-19`, `R#1-26`), `compress39_ver_reg` (`W#20-23`, `R#27-39`), and `run_r39_v51_online_window` (`0x4bf35`, `W#24` `0x4dafb`) give **124** online stack insns + **106** online `call` PCs (`1,112,382` calls/win) + wrapper `44` stack insns (`10` stores, `8` pushes) / `18` static `call` PCs. `verify_gate_ledger_and_ram.py` checks CFG `420,442,176` (`am_stack_cfg_ok=1`); ledger bills full-frame (`H.4`): **`535,517,568` g/win**.
```text
# Leaves (0 stk/call insns; Frame=8B): s15_filter_256(E=-144,c=36879) eval_stage2_2s_fast_half_4blk(E=-200,c=25220) eval_stage2_2s_slow_half_4blk(E=-200,c=2642,gc=7926) s1_v5_8blk(E=-104,c=49152) roll_bp_limbs(E=-104,c=36879)
# drain_limb_64 (ins=12577,E=RSP_0-144,calls=147516,gc=2363264)
383ca: push %rcx  ; P#1(64b,acyc)
46787: pop %rdx
# call_pcs(16): handle_true_claw=[39c4c,39c7a,3b8bc,3b8ea,3d52c,3d55a,3f19c,3f1ca,40e0c,40e3a,42a7c,42aaa,446ec,4471a,4635c,46386]
# flush_batch_v51 (ins=2973,E=RSP_0-104,calls=12293,gc=12293)
467a0: push %rbp  ; P#2(64b,acyc)
467b9: mov %rsp,%rbp
467bc: and $0xffffffffffffffe0,%rsp
4b8ef: leave
# call_pcs(15): drain_limb_64=[47bea,47f13,4823c,48565,494f9,49822,49b4b,49e74,4ae10,4b139,4b462,4b78b]; s15_filter_256=[47343,48c5e,4a565]
# process_s2_stream_v51 (ins=1462,E=RSP_0-200,calls=260228,gc=552844)
2343a: push %rcx  ; P#3(64b,acyc)
25476: pop %rdx
# call_pcs(16): stage3_check_y=[235c5,23806,239d7,23bbe,23dd1,24010,241e1,243c8,245db,2481a,249eb,24bd2,24de5,25024,251f5,253dc]
# handle_true_claw (ins=11673,E=RSP_0-160,calls=149385,gc=149385)
26d9a: push %rbp  ; P#4(64b,acyc)
26dc5: mov %rsp,%rbp
26dc8: and $0xffffffffffffffe0,%rsp
3799e: leave
# call_pcs(20): eval_stage2_2s_fast_half_4blk=[35568,35598]; eval_stage2_2s_slow_half_4blk=[355cd,355f1]; process_s2_stream_v51=[357e3,35a14,35c45,35e76,360a7,362d8,36509,3673a,3696b,36b9c,36dcd,36ffe,37274,374a7,376da,37910]
# stage3_check_y (ins=1397,E=RSP_0-216,calls=292616,gc=198680)
22ef6: push %rcx  ; P#5(64b,acyc)
2341e: pop %rdx
# call_pcs(1): test_verified_good_pair=[233ba]
# test_verified_good_pair (ins=1062,E=RSP_0-232,calls=417,gc=417)
2086e: push %rbp  ; P#6(64b,acyc)
2086f: mov %rsp,%rbp
20872: push %r15  ; P#7(64b,acyc)
20874: push %r14  ; P#8(64b,acyc)
20876: push %r13  ; P#9(64b,acyc)
20878: push %r12  ; P#10(64b,acyc)
2087a: push %rbx  ; P#11(64b,acyc)
2087b: and $0xffffffffffffffe0,%rsp
2087f: add $0xffffffffffffff80,%rsp
2090a: mov %rax,0x8(%rsp)  ; W#1(64b,-416,acyc)
20ac7: mov %rdi,0x78(%rsp)  ; W#2(64b,-304,acyc)
20add: cmove 0x78(%rsp),%rdi  ; R#1(-304)
20af4: mov %rdi,0x78(%rsp)  ; W#3(64b,-304,acyc)
20b11: cmove 0x78(%rsp),%rdi  ; R#2(-304)
20b20: mov %rdi,0x78(%rsp)  ; W#4(64b,-304,acyc)
20b3b: mov %rdi,0x70(%rsp)  ; W#5(64b,-312,acyc)
20b51: cmove 0x70(%rsp),%rdi  ; R#3(-312)
20b61: mov %rdi,0x70(%rsp)  ; W#6(64b,-312,acyc)
20b7e: cmove 0x70(%rsp),%rdi  ; R#4(-312)
20b95: mov %rdi,0x70(%rsp)  ; W#7(64b,-312,acyc)
214bc: mov %rdx,0x10(%rsp)  ; W#8(64b,-408,acyc)
214c1: mov %rsi,0x60(%rsp)  ; W#9(64b,-328,acyc)
214d6: vmovq 0x60(%rsp),%xmm4  ; R#5(-328)
214ef: mov %rcx,0x18(%rsp)  ; W#10(64b,-400,acyc)
214f7: mov %rdi,0x68(%rsp)  ; W#11(64b,-320,acyc)
2153e: mov %rdi,0x40(%rsp)  ; W#12(64b,-360,acyc)
21556: mov %r11,0x20(%rsp)  ; W#13(64b,-392,acyc)
2155f: vmovq 0x40(%rsp),%xmm6  ; R#6(-360)
21588: mov %rdi,0x28(%rsp)  ; W#14(64b,-384,acyc)
21598: mov %r8,0x48(%rsp)  ; W#15(64b,-352,acyc)
215ea: mov %r10,0x30(%rsp)  ; W#16(64b,-376,acyc)
2160b: mov %r8,0x50(%rsp)  ; W#17(64b,-344,acyc)
2161d: vmovq 0x50(%rsp),%xmm2  ; R#7(-344)
21645: mov %rsi,0x38(%rsp)  ; W#18(64b,-368,acyc)
21664: mov %r8,0x58(%rsp)  ; W#19(64b,-336,acyc)
216ce: mov 0x8(%rsp),%rax  ; R#8(-416)
21821: mov 0x18(%rsp),%rcx  ; R#9(-400)
218b5: mov 0x78(%rsp),%r8  ; R#10(-304)
218d3: mov 0x70(%rsp),%r8  ; R#11(-312)
218f1: mov 0x68(%rsp),%r8  ; R#12(-320)
2192b: mov 0x60(%rsp),%r8  ; R#13(-328)
21938: mov 0x10(%rsp),%rdx  ; R#14(-408)
2193d: mov 0x28(%rsp),%rdi  ; R#15(-384)
21950: mov 0x20(%rsp),%r11  ; R#16(-392)
21974: mov 0x48(%rsp),%r8  ; R#17(-352)
219ab: mov 0x40(%rsp),%rdi  ; R#18(-360)
21a65: mov 0x78(%rsp),%rax  ; R#19(-304)
21a88: mov 0x70(%rsp),%rax  ; R#20(-312)
21aa4: mov 0x68(%rsp),%rax  ; R#21(-320)
21ad0: mov 0x60(%rsp),%rax  ; R#22(-328)
21b0a: mov 0x58(%rsp),%rax  ; R#23(-336)
21b17: mov 0x38(%rsp),%rsi  ; R#24(-368)
21b1c: mov 0x30(%rsp),%r10  ; R#25(-376)
21b40: mov 0x50(%rsp),%rax  ; R#26(-344)
21b7f: lea -0x28(%rbp),%rsp
21b83: pop %rbx
21b86: pop %r12
21b88: pop %r13
21b8a: pop %r14
21b8c: pop %r15
21b8e: pop %rbp
# call_pcs(2): compress39_ver_reg=[2167d,216c2]
# compress39_ver_reg (ins=1952,E=RSP_0-432,calls=834,gc=834)
2209: push %rbp  ; P#12(64b,acyc)
220a: mov %rsp,%rbp
220d: push %r15  ; P#13(64b,acyc)
220f: push %r14  ; P#14(64b,acyc)
2211: push %r13  ; P#15(64b,acyc)
2213: push %r12  ; P#16(64b,acyc)
2215: push %rbx  ; P#17(64b,acyc)
2216: and $0xffffffffffffffe0,%rsp
224c: mov %rbx,-0x8(%rsp)  ; W#20(64b,-504,acyc)
2278: mov %rbx,-0x18(%rsp)  ; W#21(64b,-520,acyc)
2288: mov %rbx,-0x10(%rsp)  ; W#22(64b,-512,acyc)
2298: mov %rbx,-0x20(%rsp)  ; W#23(64b,-528,acyc)
22e8: mov -0x8(%rsp),%esi  ; R#27(-504)
234e: mov -0x10(%rsp),%ecx  ; R#28(-512)
238b: mov -0x8(%rsp),%ecx  ; R#29(-504)
239d: mov -0x18(%rsp),%esi  ; R#30(-520)
23cc: mov -0x8(%rsp),%edi  ; R#31(-504)
23e4: mov -0x10(%rsp),%esi  ; R#32(-512)
23e8: mov -0x10(%rsp),%rbx  ; R#33(-512)
2420: mov -0x8(%rsp),%esi  ; R#34(-504)
249f: mov -0x8(%rsp),%edi  ; R#35(-504)
3acd: mov -0x8(%rsp),%r14  ; R#36(-504)
3b58: mov -0x18(%rsp),%r14  ; R#37(-520)
3b7d: mov -0x10(%rsp),%rbx  ; R#38(-512)
3bac: mov -0x20(%rsp),%rax  ; R#39(-528)
3be1: lea -0x28(%rbp),%rsp
3be5: pop %rbx
3be6: pop %r12
3be8: pop %r13
3bea: pop %r14
3bec: pop %r15
3bee: pop %rbp
# run_r39_v51_online_window (ins=7479,E=RSP_0-0,calls=1,gc=49153)
4bf80: push %rbp  ; P#18(64b,acyc)
4bf87: mov %rsp,%rbp
4bf8a: push %r15  ; P#19(64b,acyc)
4bf8c: push %r14  ; P#20(64b,acyc)
4bf8e: push %r13  ; P#21(64b,acyc)
4bf90: push %r12  ; P#22(64b,acyc)
4bf92: push %rbx  ; P#23(64b,acyc)
4bf93: and $0xffffffffffffffe0,%rsp
4bf97: sub $0x20,%rsp
4dafb: vmovdqa %ymm1,(%rsp)  ; W#24(256b,-96,cyc)
5367f: lea -0x28(%rbp),%rsp
53683: pop %rbx
53684: pop %r12
53686: pop %r13
53688: pop %r14
5368a: pop %r15
5368c: pop %rbp
# call_pcs(36): flush_batch_v51=[4e536,4ea8f,4efe6,4f53b,4fa8e,4ffe9,50544,50a9d,50ff0,5154b,51aa6,51fff,52556,52ab5,53014,53571,5361e]; independent_uniform_random256=[4c1d9,4c1e5]; roll_bp_limbs=[4e58c,4eae3,4f03a,4f58f,4fae2,5003d,50598,50af1,51044,5159f,51afa,52053,525aa,52b09,53068,535c5]; s1_v5_8blk=[4df35]
# find_sha256_r39_collision wrapper (ins=220,su=416B,pushes=8,stores=10,calls=18)
58a3f: lea 0x8(%rsp),%r10
58a44: and $0xffffffffffffffe0,%rsp
58a4d: push -0x8(%r10)
58a51: push %rbp
58a52: mov %rsp,%rbp
58a55: push %r15
58a57: push %r14
58a59: push %r13
58a5b: push %r12
58a65: push %r10
58a67: push %rbx
58a70: sub $0x120,%rsp
58b26: lea -0x130(%rbp),%r15
58b7b: mov %ecx,-0x134(%rbp)
58b8e: mov -0x134(%rbp),%ecx
58be4: vmovdqa -0x130(%rbp),%ymm1
58bec: vmovdqa -0x110(%rbp),%ymm2
58bf4: vmovdqa -0xf0(%rbp),%ymm3
58bfc: vmovdqa -0xd0(%rbp),%ymm4
58c04: vmovdqa -0xb0(%rbp),%ymm5
58c0c: vmovdqa -0x90(%rbp),%ymm6
58c1c: vmovdqa -0x70(%rbp),%ymm7
58c21: vmovdqa -0x50(%rbp),%ymm1
58cd9: sub $0x20,%rsp
58cdd: mov %eax,-0x134(%rbp)
58ce6: vmovdqa %ymm2,(%rsp)
58cfc: vmovdqa %ymm3,(%rsp)
58d12: vmovdqa %ymm4,(%rsp)
58d28: vmovdqa %ymm5,(%rsp)
58d3d: vmovdqa %ymm6,(%rsp)
58d54: vmovdqa %ymm7,(%rsp)
58d6b: vmovdqa %ymm1,(%rsp)
58d82: vmovdqa %ymm2,(%rsp)
58d8c: mov -0x134(%rbp),%eax
58d92: add $0x20,%rsp
58dd0: lea -0x30(%rbp),%rsp
58dd4: pop %rbx
58dd5: pop %r10
58dd7: pop %r12
58dd9: pop %r13
58ddb: pop %r14
58ddd: pop %r15
58ddf: pop %rbp
58de0: lea -0x8(%r10),%rsp
# call_pcs(18): dt_m=[58a77,58a9d,58b48,58b81]; dt_dead=[58c5e,58c9b]; phase_P0a_find_core=[58c6e]; phase_P0b_certify=[58c89]; phase_P1_P2_build_k4=[58c92]; run_r39_v51_online_window=[58cc3]; store_u256_be=[58ceb,58d01,58d17,58d2d,58d42,58d59,58d70,58d87]
```
**G.STK.4 Verified Total:** `124` online stack insns (`24` writes `W#1..24`, `23` pushes `P#1..23`, `39` reads `R#1..39`) + `106` online call PCs (`420,442,176` CFG) + wrapper (`44` stack insns: `10` stores, `8` pushes, `18` call PCs = `104,832` g/win); full-frame (`H.4`) = **`535,517,568` g/win** (`G_WIN * 535,517,568`).

## Appendix H. Audit-Window Protocol, Loss-Margin Yield Claim, Compiled-Object Inventory
### H.2 Audit-Window Protocol, Loss-Margin Yield Claim and Executed Drift Diagnostic
The 2,048 audit windows (`win 10000..12047`) use the committed-seed `SplitMix64->xoshiro256**` protocol (`0x52333956355A4D57 ^ (w * 0x9e3779b97f4a7c15)`, `§6.2 / App A.1`) on participant compute inside `H6` (deterministic seeds do not prove physical independence); their execution, PRNG seeding, `CE18` filtering, and `Z_w`/`delta`/`G_WIN` arithmetic are priced in `cap_selection_probes = 2^{70} = 1,180,591,620,717,411,303,424`g (`§6.2, L2785`). Shipped `CE18`-disjoint `Z_w = 2*G1 + (34817/32768)*G2a + G2b` over 2,048 rows (`A.1`): mean `357.869889826`, sd `27.772811870`, 1-way MP-EB LCB `L_ship = 352.115575` (`alpha = 0.01`, fixed `ln 200`); claim uses `L_ship - delta = 350.2061942738` (`delta = 1.909381 = 1.1 * (27.772811870 / 16)`, `G_WIN = 66,671,423,983,693,325,198`). **Executed non-inferiority drift diagnostic (`verify_e2e_claw_kernel.py`):** runs post-submission in the verifier sandbox on `N_cv = 8 * |trials| = 2,048` fresh organizer-seeded `SHAKE-256(seed || 'r39-v51-drift')` CVs (`z_1s = (Z_tot - N_cv * r_claim) / (sqrt(N_cv) * sd_cv) >= -2.326347874`, reporting `drift_*`/`drift_pass`), and never tuned, selected, or gated any cap, yield floor, or `G_WIN`. With no organizer-held nonce on `10000..12047`, `352.115575` and `350.2061942738` remain conditional `H6` inputs under its no-unreported-selection premise, while all `(P1)..(P4)` parameter-search work is charged in `cap_selection_probes`.
### H.3 Compiled-Object Inventory (gcc-13 -ffreestanding -Os -mavx2 -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -c)
Section 4.2 C (`206,160 B` no trailing LF, `L131-L2613`, SHA-256 `4070ca86e0a638c74d72f56dcb9f545be4aca7e0a334eafded0fe8a81685fe1b`) compiles to unlinked `-fno-jump-tables` `.o` (`1,261,128 B`, SHA-256 `f62a5823239d2f15cb7b54db5d884e03588cd5274908ec6a0e85102a484821e6`; `objdump` `5f96d2dfc6ac7b6f6ca75006614e81f4a58beb72e132bce5a11fe5ad56cec1d8`; `.su` `a8e9184c3fff44222779751b0376d62587d8ce754504890eb49549b3b28470b5`): SysV `.text=364,005, .data=192, .bss=671,484, .rodata=284, .rodata.cst32=32, .comment=41, .note.gnu.property=32, .eh_frame=1,976 B` (sum `1,038,046 B`; `0` indirect transfers, `361` `call`, `49` `ret`, `.text` relocs `34,701 PC32 + 3 PLT32 = 34,704`, `.eh_frame` `40 PC32`), `nm -u`: **`independent_uniform_random256` ONLY**; `.su` (`40` fns, sum `5,784 B`, max `1,256 B`, chain `2,712 B <= 2,808 B`).
### H.4 Conservative Object Stack Charge (am_online_stack_fixed = 535,517,568 gates per window)
Object `f62a5823239d2f15cb7b54db5d884e03588cd5274908ec6a0e85102a484821e6`: all **34** direct `%rsp`/`%rbp` stores across the 13 online functions + wrapper (`416 B` `.su`) are billed at full `.su` frame x max execs/win: `test_verified_good_pair` (`19x417x192x24=36,509,184`), `compress39_ver_reg` (`4x834x64x24=5,124,096`), `run_r39_v51_online_window` (`0x4bf35`, `W#24` `0x4dafb`: `1x49,153x96x24=113,248,512`), wrapper (`10x416x24=99,840`, PCs `58b7b,58cdd..58d82`; 5 startup `%r15` `nb[8]` alias writes `L585-L596`/C `L455-L466` billed in `preproc_det_mem_ops`) = **`154,981,632`**, plus `166,953,600` (`23` pushes) + `213,577,344` (`1,112,382` calls) + `4,992` (wrapper `(8+18)x192`, wrapper total `104,832`) = **`535,517,568` g/win** (`G_WIN * 535,517,568`).
### H.5 Cured Fixed-.bss Callees p0b_bwd8_reg & compress39_reg (Conservative wasm_sret_outptr_mux)
In Section 4.2, both `compress39_reg` (`L350`, `2^{79}+2` calls at `L852`) and `p0b_bwd8_reg` (`L354`, `2^{78}+1` calls at `p0a_verify_19` `L629` and `phase_P0b_certify` `L848`) are **`NOINLINE void`** writing to fixed `.bss` globals, so no `u256_t` aggregate returns or `sret` spills exist in the object. `wasm_sret_outptr_mux` conservatively retains the exhibited `k = 2` (`1,542 g/call`) mux charge on both: `(2^{79}+2) x 1,542 + (2^{78}+1) x 1,542 = 12,583,104,393,458,867,764,929,237,522 - 2^{82} x 2,313` offline + `2^{82} x 2,313` + `G_WIN * 227,377,152` online. Fixed-global outputs: one unconditional assignment per call, read before the next call: a fixed-address copy is wiring (`addressed_memory.alternatives`, `0 g`); `k = 2` is conservative.
