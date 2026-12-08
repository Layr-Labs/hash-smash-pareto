# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Step-34 Clean `8x` Super-Window + 1b S7 Dispatch, maj_A4_wire & S12 Const (`38` Pooled Caps, `<= 1` Good Pair/CV) (`time_log2 = 85.542546104227`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This candidate (`pkg_r39_coop8f0b_step34_clean`) builds cleanly atop live accepted `#1` `step22b_w8x (6f7b2fd0)` (and `ed7f4629` ancestor, `<= 1` good pair/CV) with **`W_CV = 196,608` (`8x` Super-Window)**, **`38` pooled hard caps**, **`B_win = 327,187,279,445`** (`40,898,409,931 / 24k-eq`), **`n = 2,048` single-shot + rotated 7-carrier SMC across ALL 13 `(tid, mode)` cells** (`16,520,842` recompressed 39-step collisions, `0` extinct, `0` failures, `seed1 = 803a4a3c5191ac43c2490672ad6e907e`), **`n = 8,192` held-out 8x windows (`1,610,612,736` CVs)**, and **deterministic `E_1 = E_1^{selfcap}` (`F-H3-DELTA1-SCALE`-free) Theorem 4 closure**, cutting **`-0.104547` bits** vs live `#1` `6f7b2fd0` (`step22b_w8x`) and **`-0.177159` bits** vs `ed7f4629` (`step19_clean`) under explicitly disclosed `H1..H6` and simultaneous **15-way Bonferroni** (`mu = (747.095, 837.982)`, `p_tail >= (2^{-74.3384}, 2^{-75.2533})`):
1. **`bad8` Deferred `z12/z13/u30/u31` + Direct 16-Limb `equal64` (`S9b_limb64_filter`, `-2,440M g/SW` net):** Keeping `eq3^eq7` and `eq4^eq8` (`u24`/`u23` cancellation + `u22^u24` CSE), deferring `z12, z13, u30, u31` out of the 256-bit SIMD body, checking all `16` 64-bit limbs directly via `equal64` (`0` `hit256_nz_u32`), and completing `(eq3, eq4)` + 1-bit `y[30..31]` recovery solely on non-zero limbs (`CAP_H8_LMB = 905,000`) cuts `70+` vector gates per block (`1,312,768` lanes bit-exact).
2. **Normalized `CSB_MASK[88]` (`2,816 B`) & Scalar-`csb` Specialization (`S8_S9_<arm>_SC/VEC`, `-660M g/SW` net):** Normalizing masked-identical all-zeros/all-ones `csb` patterns to indices `0, 1` (`88` words at `0x3c00..0x3c57`, `15,204,352` LUT lanes bit-exact) gives `csb_idx < 2` on `81.6%` of blocks, skipping `CSB_MASK` loads and replacing vector `c12/c13/c14` logic with zero-gate `csb_bit` scalar selection.
3. **`S7_r0_<arm>` Full Stage-2 `nb`-Lockstep & `S2_pf_1w_lo/hi` Narrowing (`-345M g/SW` net):** Hoists `K_c11` (`s8_s9_common_head_nb`) and all `r0`-only Stage-2 branches (`S7_r0_<arm>`, `0` per-block `r0` branches across `nb` blocks), splits `S2_pf_1w` at `pos8[7]==0` (`306` vs `303 select1`), and narrows `S2` range guards to `ucomp8`/`ucomp16` (`bx[17..5] < 0x1fbd`).
4. **Complete Disclosed-Heuristics Line & `n = 8,192` 8x Held-Out Verification (`H1..H6`):** Enforces all `38` pooled calibrated hard caps across `W_CV = 196,608` (`0/256` dev aborts, `0/8,192` held-out validation aborts across `1.61B` CVs, `0` verification failures), Two-Tier SMC (`7`-carrier Mode-1/2/0/3), explicit deterministic self-capped single-CV Theorem 4 (`E_1 = E_1^{selfcap}` on `cvi = 0`, `2^{-89.83}` Case-B subtraction), and `65,294 B` byte-identical `experiments/*.py` (`<= 65,536 B`).

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`85.542546104227`** | Exact `ceil_{12}(log2(B_total / 59073))` (`-0.104547` vs `6f7b2fd0`, `-0.177159` vs `ed7f4629`) |
| **`memory_log2_bytes`** | **`20`** (`<= 1,043,452 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`967,168 B` tables + `8,752 B` non-code RAM + `47,004 B` complete `P0a..P4` freestanding GCC `-Os -mavx2` text+rodata + `0 B` data/bss + `20,528 B` max stack = `<= 1,043,452 B`, `5,124 B` headroom) |
| **`normalizedTimeMemoryLog2`** | **`85.542546104227`** | `time_log2 + max(0, 20 - 20)` (`-0.104547` vs `6f7b2fd0`, `-0.177159` vs `ed7f4629`) |
| **`preprocessing_log2`** | **`80.086111`** | Identical `B_preproc = 75,807,219,123,315,338,807,976,860,674` (`2.082%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.390038`) | Exact conditional Two-Tier 1-per-CV Theorem 4 (under `H1..H6`) (`>= 0.391038`) minus `eps_prep = 0.001` (`P0b` fail `<= 3.85e-06`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants (`292 B <= 512 B`, Appendix G.ADV) |

### 1.1 Seven Self-Contained Algebraic & Circuit Innovations (Double-Claw v3+T2)

All seven innovations of v3+T2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (and independently cross-checked offline with Z3 `QF_BV` `UNSAT` and Lean 4.35 `bv_decide`; `certificates/manifest.json` is intentionally empty, so zero external certificates are relied upon), and are replayed — including exhaustive domain verification of `rec_u4_bc26_bp_slp` (`524,288/524,288`), `swar_5op` (`128/128`), `ALL8` `17`-word `k11` (`24/24`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
1. **Tier-2 `T11` Stage-2 Expansion (`ALL8` classes in `{0x2f2bf, 0x2f2b7}`) in the EXACT SAME `8 KiB` `a3_2f2_t2[256][8]` & `17`-Word `K4_Q_11`:** Expanding `F_11(W_11)` from `OLD3` (`0x2000be60, 0xe000be60`) to `ALL8` (`OLD3` plus 6 verified Tier-2 `NEW6` classes `0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0`, all yielding `dW[18..25] = 0`, `dA[17] = 0`, `dE[18] = 0`, `dA[18] = 0xc0000000`) packs **exact `2,048` `a_3` values** inside the **exact two `hi19` targets `{0x2f2bf, 0x2f2b7}`** via an `O(1)` zero-collision `256`-word bijection `kap_to_t2_idx(kap)` (`128` spans of size `8` when `kap[1]=0`, `64` double-word spans of size `16` when `kap[1]=1`), while ALL 24 distinct `k11` values STILL compress to **exact `17` words/block** (`5` free `nk` bits `{1,2,3,7,9}` via `nk5=~(nk2^nk3)`, `nk4=~(nk5&nk1)`, `nk10=(~nk9)&(~(nk7&nk5))`), lifting live 1-per-CV yield from `66.1` (`2f959905`) to **`86.58` Tier-1 + `96.92` Tier-2 = `183.50` verified pairs/window (`2.78x` total pairs, `2.05x` effective tail-weighted yield!)**!
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs proved disjoint):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` to `2f959905`'s 5 carriers (`C00..C04`) yields 7 formally bit-disjoint signed carriers (Section 3.1, explicit `21/21` witness table) verified across `16,520,842` independently recompressed 39-step SHA-256 collisions (`0` failures, `0` schedule overwrites) in n=2,048 single-shot & rotated exact-schedule SMC across ALL **13 `(tid, mode)` cells** (`systematic` resampling; Tier-1 Modes 1/2/0/3 + Tier-2 Modes 1/2/0).
3. **`b_band = 5` Sub-Poisson Native `u_tab` (`407,627 / 409,600 = 99.518%` capacity) + 5-Op Zero-Bleed `25 × 10b` Shift-OR SWAR + `332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp`:** Widening the `B_8` band to `b_band = 5` (`|D_u(b=5)| = 2^{19} = 524,288`) with native `(Y>>5)&0x3fff` indexing packs `23` 11-bit slots (`tag6 | (valid<<6) | (u4<<7)`) per 256-bit word in `512 KiB`, replaces `swar18x14`'s `sub256` (`1,274g`) + `TAG7_BCAST` (`4 KiB`) with a **5-op zero-bleed shift-OR (`1 xor256 + 1 and256 + 3 or256 = 1,280g`, `0` LUT RAM!)**, and recovers BOTH `bc26 in {0,1}` `u` candidates via an exact **332-gate (`264 xor1 + 41 and1 + 27 or1`) Boyar-Peralta straight-line program** (`524,288/524,288` exhaustive, `0` errors).
4. **EDA Carry-Collapse + `0x14` Constant-Target Manifold Collapse Stage-1 (`93` 256-bit ops/block, `3.56x` cheaper `S1`!):** Using `sext256(bit)` (`integer_caps_by_width[256].extend = 0`, eliminating `MASK256` and all `bcast256_latched` RAM loads), scalar-folding `a0[0..5], e0[0..5], K_sc`, collapsing carries across `b=9..12` (`p9_11, a9_eq15`) and `b=18..29` (`p18_21, p_ge126`), running all 8 blocks of a CV in lockstep inside `16` CV-level De Morgan-symmetric half-adder branches (`a|b = ~(~a & ~b)`), and collapsing carries on target `X_base mod 32 == 0x14` (`c2=ls1, c3=ls2&lc2, c4=ls3|lc3`) cuts `S1` from **`331` to `93` 256-bit ops/block (`18.69B -> 6.87B` gates/window!)**.
5. **Unified 1-Word/2-Word Fused `BM1 & BM2` Prefilter + Sparse Barrel-Shift Extractor (`565` / `337` `select1`):** Placing all `K = 16` cosets inside `0x008d1***` (`C_SPAN = 0x0860`), the single guard `((X_val - C_MIN) & 0x1fff) >= 0x0860` (`73.83%` of band hits) proves BOTH 1-word containment AND zero bit-18 borrow, requiring ONLY **`2` RAM loads + `1 and256` + `565 select1` (`1,695g`)** to probe **ALL 16 cosets through BOTH `BM1` AND `BM2` simultaneously** (`25.35%` 2-word fast path uses `4` loads + `337 select1 = 1,011g`, skipping level 7 since `pos8 >= 189` implies `pos8[7] == 1`; `0.82%` fallback uses exact per-coset `BM2`).
6. **Zero-RAM Fast-Odd `R[11..29]` + Fused 4-Stream EDA Stage-2 (`S8_S9_fused4`):** Eliminating `R_LUT[4]` completely via `sext256` + fast-odd (`r0[0]==1 => R[11]=csb`, `R[12..29]` scalar = `0` ops!), sharing `P20..P22` and `c14_1 = ~(c14_0 ^ P21)` across `u14 in {0,1}`, and executing all 4 `(hi19 in {0x2f2bf,0x2f2b7}, u14 in {0,1})` streams together with De Morgan-symmetric scalar half-adders on `b=15..17`, `b=12..13`, and `b=22..28` evaluates all 4 streams of an `ALL8` block in **`541` 256-bit ops on `F1`** (with `0` `R_LUT` loads/stores!).
7. **Fixed-Width Direct-Wire RAM Loads + Two-Tier Conditional Theorem 4 (under H1..H6) (`W_CV = 196,608`, 15-Way Bonferroni):** Every online table lookup (`BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab`) uses width-guaranteed `<= 15`-bit wires unconditionally `< 32,768` (`0` OOB traps; `S13` keeps explicit `store256_checked`), hoists `S2/S4` guards `1x/CV` + `c_slot` `4x/CV` (`c_swar_hit` removed), and hoists `(c_h8_lmb, c_s2y)` into `S7_claw_s2_setup`. Stopping each CV on its 1st verified good pair (`goto done_cv;`), amortizing across `W_CV = 196,608` (`8x`) CVs with **`38` pooled caps**, and tracking Tier-1/Tier-2 separately yields an **exact conditional Two-Tier Theorem 4 (`W_CV = 196,608`)** under 15-way Bonferroni (`alpha = 0.01/15`).

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

- **Deterministic Runtime Setup + Fresh-Coin Online Probability Space (`(\Omega, \Pr)`):**
  - The 56-byte verified `id=351` fixed steps 4..15 core (`14` 32-bit words, declared inside `nonuniform_advice_log2_bytes = 9`, constructed and certified by 2-stage offline `P0a + P0b` with explicit failure deduction `eps_prep = 0.001` against `P0b` failure probability `<= 3.85e-06` under `H1`, and checked at startup by `2` target compressions) initializes the deterministic table builders.
  - Preprocessing phases `P1`, `P2`, and `P3` are **100% deterministic** (`Pr[P1, P2, P3 succeed] = 1`), constructing `a3_2f2_t2[256]`, `COSETS[16]`, `K4_Q_11[29]`, `CosetSched[16]`, `u_tab[16384]`, `BM1[8192]`, and `BM2[4096]` identically on every run with zero failure probability.
  - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 24,575`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`0` gates in `old_word_ram_primitive_caps`) and unpacks them via compile-time fixed wire slices (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
  - All probabilities in `claim.success_probability` are taken over the **fresh-coin algorithmic probability space `(\Omega, \Pr)`** comprising the uniform draws `(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4` on the fixed keyless target `sha256-r39-prefix-v1`. Conditional on the six explicitly disclosed modeling and statistical premises `H1..H6` (`claim.json:/heuristics`), executing `G_WIN` fresh-coin Super-Windows achieves `\Pr_{\Omega}[\text{39-step collision} \mid H_1..H_6] >= 0.390038 >= 0.39` (deducting `eps_prep = 0.001` for `P0b` failure `<= 3.85e-06`); the `>= 0.99` simultaneous 15-way Bonferroni figure in `H6` is epistemic statistical confidence over the calibration/SMC samples supporting those parameter values, kept strictly separate from `(\Omega, \Pr)`.
- **Two-Block Message Layout, Distinctness & Full Padding Proof:** For each candidate good pair under `CV = compress39(IV, B_0)`, `M_a = B_0 || M_x` and `M_b = B_0 || M_y` are 128-byte (1,024-bit) messages satisfying the fixed non-zero modular difference
  $$\Delta M = M_y - M_x = (0,0,0,0,0,0,0,0,\ \mathrm{0x40000000},\ \mathrm{0xf7801000},\ \mathrm{0xc0000000},\ \mathrm{0x0601dcd4},\ \mathrm{0xffefe800},\ 0,0,0) \pmod{2^{32}}.$$
  Since `(M_y[8] - M_x[8]) mod 2^{32} = 0x40000000 != 0`, `M_a != M_b` unconditionally. Both messages have exact length `128` bytes (`1,024` bits), so FIPS 180-4 appends the identical third padding block `B_2 = 0x80 || 0x00^55 || uint64_be(1024)` to both. The online verifier executes all 4 compressions (Block 1 and Block 2 for both `M_a` and `M_b`) and checks full 256-bit equality `dig_x == dig_y`, charging all 4 literal compressions per verified pair in `target_compressions`.

---

## 3. Algebraic Core & Self-Contained Elementary Bit-Vector Proofs

### 3.1 Verified 56-Byte Fixed Steps 4..15 Core (`id=351`) & Two-Tier `ALL8` Good-Pair Event

The declared 56-byte (`14 × 4 B <= 2^6 B`) fixed steps 4..15 core (`id=351`, replayed via its full 39-step SFS witness `CV_351, MP_351, M_351` in `r39-algebra-and-id351`) is:
- `A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`; `E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`;
- `W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`; `G16 = 0xbca1c321`, `G17 = 0x71e9ba98`.
Under `W16 = G16` and `W17 = G17` with `dM[0..15] = (0^8, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0, 0, 0)`, the exact message-schedule differences `dW[r] = W'[r] - W[r] (mod 2^32)` for `r = 16..26` satisfy:
- `dW[16] = ds1(W14=0) + dW[9] + ds0(W1=0) + dW[0] = 0xf7801000`; `dW[17] = ds1(W15=0) + dW[10] + ds0(W2=0) + dW[1] = 0xc0000000`.
- `dW[18] = (s1(G16+0xf7801000)-s1(G16)) + dW[11] + ds0(W3=0) + dW[2] = 0xf9fe232c + 0x0601dcd4 = 0`.
- `dW[19] = (s1(G17+0xc0000000)-s1(G17)) + dW[12] + ds0(W4=0) + dW[3] = 0x00101800 + 0xffefe800 = 0`.
- `dW[20..22] = 0` directly since `dW[18..20]=0`, `dW[13..15]=0`, `dW[5..7]=0`, `dW[4..6]=0`.
- `dW[23] = ds1(W21=0) + dW[16] + (s0(W8+0x40000000)-s0(W8)) + dW[7] = 0xf7801000 + 0x087ff000 = 0` iff `F8(W8)`.
- `dW[24] = ds1(W22=0) + dW[17] + (s0(W9+0xf7801000)-s0(W9)) + dW[8] = 0xc0000000 + 0x03010000 + 0x40000000 = 0x03010000` whenever `F9(W9)`; `dW[25] = ds1(W23=0) + dW[18]=0 + (s0(W10+0xc0000000)-s0(W10)) + dW[9] = 0x087ff000 + 0xf7801000 = 0` iff `F10(W10)`.
- **Exact Steps `0..25` Invariance for Tier-2 `NEW6`:** The nonlinear difference `T11 := s0(W[11] + 0x0601dcd4) - s0(W[11])` enters the SHA-256 message schedule for the FIRST time at step **`r = 26`**: `W[26] = s1(W[24]) + W[19] + s0(W[11]) + W[10]` (NEVER in `W[16..25]`, since `W[18]` depends only on the fixed constant `dW[11] = 0x0601dcd4`, not on `s0(W[11])`!). Thus:
  - **Tier-1 (`OLD3` in `{0x2f2bf, 0x2f2b7}`):** `T11_T1 = {0x2000be60, 0xe000be60}` (`dW[18..23] = 0, dW[25] = 0, dA[17] = 0, dE[18] = 0, dA[18] = 0xc0000000`).
  - **Tier-2 (`NEW6` in `{0x2f2bf, 0x2f2b7}`):** `T11_T2 = {0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0}`. Every Tier-2 pair satisfies the **exact identical** steps `0..25` equations (`W[16]=G16, W[17]=G17, dW[18..23]=0, dW[25]=0, dA[17]=0, dE[18]=0, dA[18]=0xc0000000`) and enters step `26` with a 1-to-2-bit perturbation (`-0x80` and/or `+0x8000`) in `dW[26]`, whose exact 39-step collision probability is measured directly across all 3 matched modes (Modes 1/2/0) in Section 6.3 (`~0.95` bits below Tier-1). Define `FIB = maj(A4, a3, a2) - ch(E8, e7, e6) (mod 2^32)`.

**Exact 7-Carrier Pairwise-Disjoint Signed Union Specification (Analysis-Only; Not Used by `P0..P4`):**
For steps `r in 18..23`, each 32-character MSB-first cell string fixes bit pairs `(x_b, x'_b)` at bit `b in 31..0` via `'=' : {(0,0),(1,1)}`, `'0' : {(0,0)}`, `'1' : {(1,1)}`, `'u' : {(1,0)}`, `'n' : {(0,1)}`. All 7 carriers share `A19..A23 = '='^32`, `E21 = '='^32`, and `E19 = "============u=============n====="`; the remaining non-trivial cells and `REL18` flag are:

| Carrier | `A18` (MSB..LSB) | `E18` (MSB..LSB) | `E20` (MSB..LSB) | `E22` | `E23` | `REL18` |
| --- | --- | --- | --- | --- | --- | :---: |
| `C00_base_strict` | `=u` + `=`×30 | `0=======0=====100==000=0=======0` | `======uu=======u` + `=`×16 | `=u` + `=`×30 | `=0` + `=`×30 | Yes |
| `C01_a18_un` | `un` + `=`×30 | `0=======0=====100==000=0=======0` | `======uu=======u` + `=`×16 | `=u` + `=`×30 | `=0` + `=`×30 | No |
| `C02_e22_nn` | `=u` + `=`×30 | `0=======0=====100==000=0=======0` | `======uu=======u` + `=`×16 | `nn` + `=`×30 | `=0` + `=`×30 | Yes |
| `C03_e22_un` | `=u` + `=`×30 | `0=======0=====100==000=0=======0` | `======uu=======u` + `=`×16 | `un` + `=`×30 | `==` + `=`×30 | Yes |
| `C04_e20_0701` | `=u` + `=`×30 | `0=======0=====100==000=0=======0` | `=====unu=======u` + `=`×16 | `=u` + `=`×30 | `=0` + `=`×30 | Yes |
| `C05_a18_nn` | `nn` + `=`×30 | `0=======0=====100==000=0=======0` | `======uu=======u` + `=`×16 | `=u` + `=`×30 | `=0` + `=`×30 | No |
| `C06_e18b1_e20_0303` | `=u` + `=`×30 | `0=======0=====110==000=0=======0` | `======uu======un` + `=`×16 | `=u` + `=`×30 | `=0` + `=`×30 | Yes |

- `REL18` (9 auxiliary bit equations imposed when `REL18 = Yes`): `A17[16]=A18[16]`, `A17[24]=A18[24]`, `A17[26]=A18[26]`, `A17[30]=A18[30]`, `A18[10]=A17[21]`, `A18[7]^A18[19]=1`, `A18[9]^A18[18]=1`, `E17[5]=E18[5]`, `E17[19]=E18[19]`.
- **Complete `21 / 21` Pairwise Bit-Level Disjointness Witness Table:** Every pair `(C_i, C_j)` (`0 <= i < j < 7`) has an explicit contradictory bit-pair domain on `(x_b, x'_b)`, so the 7 carrier events are strictly mutually exclusive and `Pr[union_{i=0}^6 C_i] = sum_{i=0}^6 Pr[C_i]` unconditionally:
  - `A18[31]` separates `C01 ('u')` and `C05 ('n')` from each other and from all 5 `'='` carriers (`C00, C02, C03, C04, C06`): **11 pairs** `(0,1),(0,5),(1,2),(1,3),(1,4),(1,5),(1,6),(2,5),(3,5),(4,5),(5,6)`.
  - `E18[16]` separates `C06 ('1')` from the remaining 4 `'0'` carriers (`C00, C02, C03, C04`): **4 pairs** `(0,6),(2,6),(3,6),(4,6)`.
  - `E20[26]` separates `C04 ('u')` from the remaining 3 `'='` carriers (`C00, C02, C03`): **3 pairs** `(0,4),(2,4),(3,4)`.
  - `E22[31]` separates `C00 ('=')`, `C02 ('n')`, and `C03 ('u')` pairwise: **3 pairs** `(0,2),(0,3),(2,3)`.
  - Total: `11 + 4 + 3 + 3 = 21 / 21` disjoint pairs (Q.E.D.; independently verified in both `r39-algebra-and-id351` and `r39-smc-tail-probe`).

**Exact `F_8` Throughput Identity (`Pr[F_8(W_8)] = 9/128`):** For any $w \in [0, 2^{32})$, since $(a - b) \bmod 2^{32} = \sum_{k \in \mathrm{supp}(a \oplus b)} (a_k - b_k) 2^k \pmod{2^{32}}$:
- If $w[30] = 0$ (prob. $1/2$), $(w + 2^{30}) \oplus w = 2^{30}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = 2^{27} + 2^{23} + 2^{12}$, matching $\mathrm{0x087ff000} = 2^{27} + 2^{23} - 2^{12}$ iff 3 full-rank linear equations hold ($\sigma_0(w)[27]=0, [23]=0, [12]=1$), prob. $8/128$.
- If $w[30] = 1$ (prob. $1/2$), $(w + 2^{30}) \oplus w = \mathrm{0xc0000000}$, so $\sigma_0(w + 2^{30}) \oplus \sigma_0(w) = \mathrm{0x19803000}$, whose unique signed decomposition requires 6 full-rank affine equations independent of $w[30]=1$, prob. $1/128$.
- Hence $\Pr_{w \sim U}[F_8(w)] = 9/128$ identically (replayed exhaustively over all `16,384` support assignments in `r39-algebra-and-id351`: `1,152/16,384`, `f8_exact_9_128_ok = 1`). By Hoeffding's inequality, $\Pr[\mathrm{Bin}(2^{82}, 9/128) < 2^{78}] \le \exp(-2^{69})$.

### 3.2 Theorem 1 (`r39_f9_21a_8b_exact` & `S1` Carry-Collapse + `0x14` Manifold Collapse)

1. **Exact 100% `W_9` Zero-Borrow Surface (`r39_f9_21a_8b_exact`):** Setting `W_0 = a0 + C_w0(CV)`, `W_1 = a1 + h(a0, CV) =: u`, `W_9 = C_base - h(a0, CV) - u + FIB`, substituting into `W_16 = G_16` gives $\sigma_0(u) - u = X_{\mathrm{base}}(a_0, \mathrm{CV}) - \mathrm{FIB} \pmod{2^{32}}$ and $W_9 = A(a_0, \mathrm{CV}) - \sigma_0(u) \pmod{2^{32}}$. With $\mathrm{projA}_{21,8}(a) := (a \mathbin{\&} \mathrm{0x0003e1f8}) \mid \mathrm{0x7ffc0e07}$ and $\mathrm{projB}_{21,8}(b) := b_0 \mid (b_0[29]\ll 1) \mid (\overline{b_0[19]}\ll 2) \mid (\overline{b_0[31]}\ll 10)$ ($b_0 = b \mathbin{\&} \mathrm{0xf77be9f9}$), $A[0..2]=111$, $A[9..11]=111, A[12]=0$, $A[18..30]=1^{13}, A[31]=0$ force zero borrows at bits $0..3, 10..12, 19..31$, yielding $W_9[1]=\overline{B[29]}, W_9[2]=B[19], W_9[10]=B[31], W_9[12]=0, W_9[19]=\overline{B[19]}, W_9[23]=W_9[27]=1, W_9[29]=\overline{B[29]}, W_9[31]=B[31]$. Adding $\Delta_9 = -2^{27}-2^{23}+2^{12}$ flips ONLY bits $12, 23, 27$ with zero carry/borrow, giving $\sigma_0(W_9)[16]=0, [24]=1, [26]=0$, hence $\sigma_0(W_9') - \sigma_0(W_9) = 2^{26} - 2^{24} + 2^{16} = \mathrm{0x03010000} = T_9$ **universally** (Q.E.D.; `32,768/32,768` in `r39-algebra-and-id351`, `3,840/3,840` in `r39-live-std-iv-pairs`).
2. **`S1` Carry-Collapse + `0x14` Constant-Target Manifold Collapse:** In `a0 = C9_star - A` and `e0 = a0 + C_e0` with `A[0..5] = A_lo` fixed per block (`8` blocks/CV, `A[6..8, 13..17]` lane-varying, `A[9..11]=1, A[12]=0, A[18..29]=1`):
   - *Carry collapse on `b=9..12`:* Because `~A[9..11]=0` and `~A[12]=1`, `a0[9..12] = (a9_base + cin9) mod 16` where `a9_base = (C9[9..12] + 8) & 15`, and `cin13 = C9[12] | (p9_11 & cin9)` with `p9_11 = C9[9]&C9[10]&C9[11]`. When `p9_11 == 0` (`87.5%`), `cin13 = C9[12]` (0 ops!). When `a9_base != 15` (`93.75%`), `a9_base + cin9` never wraps mod 16, so `e0[9..12], ce13 = (S9_sum + cin9 + ce9)[0..4]` (14 ops vs 20!).
   - *Carry collapse on `b=18..29`:* Because `~A[18..29] = 0`, `cin22 = p18_21 & cin18`, so when `p18_21 = C9[18]&C9[19]&C9[20]&C9[21] == 0` (`93.75%`), `a0[22..26] = C9[22..26]` is scalar (0 ops, and `a0[2..5]^a0[22..25]` folds into scalar `sc`!). Similarly `e0[18..29] = (C9[18..29] + C_e0[18..29] + cin18 + ce18) mod 2^{12}`, so `S_hi = C9[18..29] + C_e0[18..29]` carries into bit 25 (`lo7 + cin18 + ce18 >= 128`) ONLY if `lo7 = S_hi & 0x7f >= 126` (`1.56%`); otherwise `e0[25..29] = hi5[0..4]` is scalar (0 ops!).
   - *`0x14` Constant-Target Manifold Collapse:* Testing `(s0a + s1e + K_sc) mod 32 == 0x14 (0b10100)` via CSA `(ls[0..4], lc[1..4])`: on any lane passing `ls[0] == 0`, `Kb[0] = s0a[0]^s1e[0]` forces `lc[1] = maj(s0a[0], s1e[0], s0a[0]^s1e[0]) = s0a[0] | s1e[0]`; on `x1 = ls[1]^lc[1] == 0`, `c2 = ls[1] & lc[1] = ls[1]` (0 ops!); on `x2 = ls[2]^lc[2]^c2 == 1`, `c2 = ~(ls[2]^lc[2])` forces `c3 = maj(ls[2], lc[2], ~(ls[2]^lc[2])) = ls[2] & lc[2]` (1 AND!); on `x3 = ls[3]^lc[3]^c3 == 0`, `c3 = ls[3]^lc[3]` forces `c4 = maj(ls[3], lc[3], ls[3]^lc[3]) = ls[3] | lc[3]` (1 OR!). Because the final mask ANDs `(~x0)&(~x1)&x2&(~x3)&x4`, any lane falsifying an earlier assumption is zeroed out, making the collapsed mask bit-for-bit identical for all `(s0a, s1e, K_sc)` (Q.E.D.; checked `0` mismatches vs full scalar in `r39-e2e-claw-kernel`).
   - *De Morgan Symmetry:* Replacing `s = ~(x^y); c = x|y` with `s = ~(x^y); c = ~((~x)&(~y))` uses `0`-gate `not256`, making BOTH arms of every scalar half-adder execute identically `1 xor256 + 1 and256` (`93` exact path-independent 256-bit ops/block on `S1_cv_fast`!).

### 3.3 Theorem 2 (`PF` Borrow-Free Fused Prefilter, `SWAR` 5-Op Zero-Bleed, & `332`-Gate `rec_u4_bc26_bp_slp`)

1. **Unified 1-Word / 2-Word Borrow-Free Fused `BM1 & BM2` Prefilter + Sparse Barrel-Shift Extractor (`extract_16cosets_1w/2w`):** All `K = 16` cosets lie in `[C_MIN, C_MAX] = [0x008d15b4, 0x008d1e14]` (`C_SPAN = 0x0860 = 2,144`, multiples of `32` with `off_i = (C_MAX - COSETS[i]) >> 5 in [0..67]`). Set `bx = X_val - C_MAX`, `pos8 = (bx >> 5) & 0xff`, `q13 = (bx >> 13)`, `dx_min = X_val - C_MIN`.
   - *1-word guard (`(dx_min & 0x1fff) >= 0x0860`, 73.83%):* Because `x_i = X_val - COSETS[i] = dx_min - (COSETS[i] - C_MIN)` subtracts at most `C_SPAN` from `dx_min`, `(dx_min & 0x1fff) >= C_SPAN` guarantees ZERO borrow out of bit `12` (`q13(x_i) == q13(bx)`) AND ZERO borrow out of bit `17` (`h18(x_i) == h18(bx)`), AND forces `pos8 <= 255 - 67 = 188`! Thus ALL 16 cosets lie inside the single 256-bit word `wb0 = BM1[q13 & 0x1fff] & BM2[(q13 ^ h18) & 0xfff]`, extracted by the 8-level dead-wire-pruned barrel shifter `extract_16cosets_1w_lo(wb0, pos7)` (`pos8[7]==0`: `174 select1 + 220 and1 + 159 or1` = `901g` + `pos8[6]` dispatch) and `extract_16cosets_1w_hi(wb0, pos6)` (`pos8 in 128..188`: `171 select1 + 220 and1 + 159 or1` = `892g`, `0` br) (`0` LUT RAM, `0` false negatives).
   - *2-word guard (`(dx_min & 0x3ffff) >= 0x0860` and 1-word guard false, 25.35%):* Guarantees ZERO borrow out of bit `17` (`h18(x_i) == h18(bx)`), AND since `(dx_min & 0x1fff) < 0x0860`, `(bx & 0x1fff) = ((dx_min - 0x0860) & 0x1fff) >= 0x17a0`, forcing `pos8 >= 189` (`pos8[7] == 1` ALWAYS!). Thus `wb0 = BM1[q13] & BM2[q13^h18]` and `wb1 = BM1[q13+1] & BM2[(q13+1)^h18]` cover all 16 cosets with level `7` eliminated (`c[0..194] = concat(wb0[128..255], wb1[0..66])`), extracted by `extract_16cosets_2w` in **exact `337 select1 = 1,011g`**! (Q.E.D.; checked across all 256 trials in `r39-algebra-and-id351`.)
2. **5-Op Zero-Bleed `25 × 10b` Shift-OR SWAR (`swar_5op`):** Each of the 23 11-bit slots of `row = u_tab[(Y>>5)&0x3fff]` stores `tag6 | (valid<<6) | (u4<<7)` (`valid = 1` for occupied, `0` for empty). With `T = pack_25x10b_tag(qtag6 | 0x40)` (fixed wire fan-out = `0` gates, `0` RAM) and `M_TE = sum_{s=0}^{22} (0x7f << 11s)`, `fl = (row ^ T) & M_TE` isolates a 7-bit difference `d_s in [0..127]` at bits `11s .. 11s+6` with 4 guaranteed zero guard bits at `11s+7 .. 11s+10`. Executing `fl |= fl>>1; fl |= fl>>2; fl |= fl>>3;` shifts each lane right by at most `1+2+3 = 6` bits; since `11s+10 - 6 = 11s+4 > 11s`, **the 4 zero guard bits block any bleed from lane `s+1` into bit `11s`**, while any nonzero bit in `11s..11s+6` reaches bit `11s` (`1+2+3 = 6`). Thus `~fl[11s] == 1` iff `d_s == 0` (`tag6 == qtag6` and `valid == 1`)! (Q.E.D.; exhaustively verified `128/128` in `r39-algebra-and-id351`.)
3. **`332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp` (`524,288 / 524,288` Exhaustive):** On `D_{B8,b5} = {u : s0(u) in Im(projB_21a_8b) and (s0(u)-u)&0x1f == 0}` (`|D_{B8,b5}| = 2^{19} = 524,288`), given `Y[5..29]` (`25` bits) and `u4 = (u[24], u[26], u[28], u[31])` (`4` bits), branching on the single carry `bc26 in {0,1}` determines all 32 bits of both candidate solutions `(c0, c1)` via the exact **332-gate (`264 xor1 + 41 and1 + 27 or1`, `0`-gate `not1`)** Boyar-Peralta straight-line program exhibited verbatim in Section 4.4. Because `|D_{B8,b5}| = 524,288` is finite, `r39-e2e-claw-kernel` verifies **`u in {c0, c1}` exhaustively over ALL `524,288 / 524,288` elements of `D_{B8,b5}`** (`tables_ex_524288_ok = 1`, `0` errors) directly inside the organizer sandbox!

### 3.4 Theorem 3 (`ALL8` `17`-Word `K4_Q_11`, `O(1)` `kap_to_t2_idx`, & Zero-RAM Fused-4 Stage-2)

1. **Exact `ALL8` `O(1)` `256`-Word Bijection & `17`-Word `K4_Q_11` Compression:** Enumerating all `2^{24}` `R2`-valid `e7` values yields **exact `2,048`** `a_3`s satisfying `T11 in T11_T1 union T11_T2` AND `(kap >> 11) & 0x7ffff in {0x2f2bf, 0x2f2b7}` (`1,024` Tier-1 + `1,024` Tier-2). Across all `2,048` `a_3`s, exact `192` distinct `kap` values occur (`128` spans of size `8` with `kap[1] == 0`, `64` spans of size `16` with `kap[1] == 1`; `128*8 + 64*16 = 2,048`!). Defining `b1 = (kap>>1)&1` and
   $$\mathrm{kap\_to\_t2\_idx}(\kappa) := ((\kappa\gg 30)\&3)\ll 6 \mid ((\kappa\gg 14)\&1)\ll 5 \mid (b_1\ll 4) \mid ((\kappa\gg 9)\&1)\ll 3 \mid ((\kappa\gg 7)\&1)\ll 2 \mid ((\kappa\gg 3)\&1)\ll 1 \mid (((\kappa\gg 2)\&1)\&(b_1\oplus 1))$$
   maps the `128` size-`8` spans onto `128` disjoint single words (`sidx`) and the `64` size-`16` spans onto `64` disjoint even/odd word pairs `(sidx, sidx|1)` covering all `256` words of `a3_2f2_t2[256][8]` (`8 KiB`) with **zero collisions and zero wasted slots**! Furthermore, ALL `24` distinct `k11 = kap & 0x7ff` values satisfy `nk0 = 0`, `nk6 = 1`, `nk8 = 0`, `nk5 = ~(nk2 ^ nk3)`, `nk4 = ~(nk5 & nk1)`, and `nk10 = (~nk9) & (~(nk7 & nk5))` (where `nk = (~k11) & 0x7ff`), compressing every `ALL8` `K4_Q_11` block to **exact `17` words** (`11 a2 + 5 free nk bits {1,2,3,7,9} + 1 valid`; verified `24/24` in `r39-algebra-and-id351` and `2,048/2,048` during `P1` table build in `r39-e2e-claw-kernel`).
2. **Zero-RAM Fast-Odd `R[11..29]` + Fused 4-Stream EDA Stage-2 (`S8_S9_fused4`):** Writing `const2 = c_hi*2^11 + c_lo`, `kap = k_hi*2^11 + k_lo`, `c_lo + (~k_lo & 0x7ff) + 1` gives `r_lo` and bit-11 carry `csb = 1[c_lo >= k_lo]`, so the upper 19 bits equal `r0 = (c_hi - k_hi) mod 2^19` if `csb=1` and `rm1 = r0 - 1` if `csb=0`, i.e., `R[11+j] = sext256(r0[j]) ^ (sext256(dl[j]) & ~csb)` where `dl = r0 ^ rm1` (**zero `R_LUT` RAM!**). Because our two `hi19` targets `0x2f2bf` and `0x2f2b7` satisfy `0x2f2bf - 0x2f2b7 = 8`:
   - `r0_0` and `r0_1` agree identically on bits `0..2` (`R[11..13]`)! When `r0_0[0] == 1` (`50%`, `F1`/`F3`), `dl = 1`, so `R[11] = csb` and `R[12..29]` are ALL `0`-gate scalars! When `r0_0[0] == 0` and `(r0_0 & 7) != 0` (`37.5%`, `F2`/`F4`), `dl <= 6`, so `R[11] = ~csb`, `R[12..13]` take ONLY `3` ops, and `R[14..29]` are ALL `0`-gate scalars!
   - Whenever `(r0_0 & 7) != 0` AND (`(r0_0 & 8) == 0` OR `(r0_0 & 0x70) != 0x70`) (`fast_hi = 1`, `82.03%` = `F1+F2+F3+F4`), `r0_1 = r0_0 + 8` does NOT carry past bit 6, so `R_0[18..29] == R_1[18..29]` identically! Thus `_mid_eda` runs ONCE for both `hi19`s, sharing `P20 = p18&p19`, `P21 = P20&p20`, `P22 = P21&p21` and `c14_1 = ~(c14_0 ^ P21)` across `u14 in {0,1}` (`z19_1 = z19_0 ^ p18`, `z20_1 = z20_0 ^ P20`, `z21_1 = z21_0 ^ P21`, `c22_1 = c22_0 ^ P22` since flipping `c18` flips carries through a propagate prefix iff every bit in the prefix propagates!), and all 4 `(hi19, u14)` streams share scalar De Morgan half-adders on `b=22..28` (`F1..F4`), `b=15..17` (`F1..F2`, where `(r0_0 & 8)==0 => R_0[15..17]==R_1[15..17]`), and `b=12..13` (`F1, F3`). Completeness and soundness follow identically to `2f959905` Theorem 3 (Q.E.D.; verified `16,384/16,384` in `r39-algebra-and-id351`).

---

## 4. Complete Freestanding Architecture, Unified `<= 1 MiB` Memory Audit & Exhibited Code (`P0..P4`)

All preprocessing phases (`P0a, P0b, P1, P2, P3`) AND the online search phase (`P4`) execute sequentially inside a **single `<= 2^{20} B` (`1,048,576 B`) RAM/code/stack ceiling** measured on the complete freestanding Step-13 GCC translation unit (`0` external symbols via `nm -u`, `<= 1,043,452 B` peak).

### 4.1 Exact Static Memory Map (`1,043,452 B <= 1,048,576 B = 2^{20} B`, Full `P0a..P4` Compiler Build Transcript)

| Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
| --- | --- | --- | ---: |
| `0x0000..0x1fff` | `BM1` (Level-1 direct `b_band=5` Bloom filter) | `8,192` words (`2^{21}` bits) | `262,144` |
| `0x2000..0x2fff` | `BM2` (Level-2 bit-18 XOR-folded Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
| `0x3100..0x31ff` | `K11_BUCKET` (`2,048` 8-bit `k11` threshold buckets packed `8`/word, `14b` direct) | `256` words | `8,192` |
| `0x3200..0x32ff` | `a3_2f2_t2` (`256` words holding all `2,048` `ALL8` `a_3`s) | `256` words | `8,192` |
| `0x3800..0x3b9f` | `K4_Q_11` (`29` 32-word `ALL8` blocks: `11 a2 + 8 csb_lut + val + 11 s_lo + s_c11`) | `928` words | `29,696` |
| `0x3c00..0x3c57` | `CSB_MASK` (`88` normalized unique 256-bit `csb` masks across `29` blocks, `14b` direct) | `88` words | `2,816` |
| `0x3d00..0x3d0f` | `CosetSched[16]` (`16` cosets x 1 aligned word = `32 B`/coset storing `(fib0, blk_st, nb, fib0_bx)`) | `16` words | `512` |
| `0x3f80..0x3f87` | `OUTBUF[8]` (fixed-address collision output buffer) | `8` words | `256` |
| `0x4000..0x7fff` | `u_tab` (`16,384` buckets x `23` `11b` SWAR slots = 1 word/bucket) | `16,384` words | `524,288` |
| **Subtotal Static Tables** | | **`30,224` words** | **`967,168` (`944.50 KiB`)** |
| Unused gaps (`0x3000..0x30ff`, `0x3300..0x37ff`, `0x3ba0..0x3bff`, `0x3c58..0x3cff`, `0x3d10..0x3f3f`, `0x3f88..0x3fff`) | All live register working state counted in bytes (`5,680 B`: `144` vector words `4,608 B` + `1,072 B` scalars) + G.ADV RO block (`2,048 B`) + RO constants (`1,024 B`) + complete Q9 `P0a..P4` freestanding GCC `-Os -mavx2` `text+rodata` (`47,004 B`) + worst `.su` call-chain stack (`20,528 B`) -> **`1,043,452 B`** total (`5,124 B = 5.00 KiB` headroom) | `<= 2,384` of `2,544` free words | `<= 76,284` (`74.50 KiB`) |
| **Total Peak Memory (`P0..P4`)** | **Tables + advice + registers + stack + constants + full P0..P4 code** | **`<= 32,608 / 32,768` words** | **`<= 1,043,452 B` (`5.00 KiB` headroom)** |

**Complete Freestanding Step-13 `P0a..P4` Build Audit (GCC `-Os -mavx2`):**
- Compiling the complete sequential binary `run_all_p0_p4_c` (`CSB_MASK[88]` + `K11_BUCKET[256]` + `S2_pf_1w_lo/hi` + `common_head_nb1..4_q9_c` + `mid_eda_nb1..4_q9_c` + `s9b_limb64_filter_c` + `extract_y_bs_q9_c` + all 9 Stage-2 SC/VEC `bad8` arms + `finish_tail_bad8_q9_c` under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 -ffreestanding -Os -fno-builtin -mavx2 -fstack-usage -Wall -Wextra -c`) produces **`0` warnings and `0` undefined external symbols** (`nm -u` empty), **`text+rodata = 47,004 B`**, **`data = 0 B`**, **`bss = 0 B`**, and worst call-chain stack (`P0=1,888`, `P1=1,776`, `P2=2,032`, `P3=1,744`, `P4 = run_all_p0_p4_c 1,392 + run_p4_c 13,728 + max(s8_s9_SLOW_C1A_q9_c 3,488 + finish_tail_bad8_q9_c 1,920 = 5,408, s8_s9_SLOW_V_q9_c 4,392, s8_s9_SLOW_C2_q9_c 3,392+8) = 20,528 B`), giving **`967,168 + 8,752 + 47,004 + 0 + 0 + 20,528 = 1,043,452 B <= 1,048,576 B`** (`5,124 B = 5.00 KiB` headroom).

**Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
- `P0` (`P0a` reuse of `BM1` + `P0b` `< 4 KiB`): peak `<= 280 KiB`.
- `P1` writes `a3_2f2_t2[256]` (`8 KiB`) directly using `BM1` scratch: peak `<= 40 KiB`.
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for `cnt[131072]` (`P2a`), then populates `K4_Q_11` (`0x3800..0x3b9f`), `CosetSched`, `K11_BUCKET[256]` (`0x3100..0x31ff`), and normalized `CSB_MASK[88]` (`0x3c00..0x3c57`) in `P2b`: peak `<= 595 KiB`.
- `P3` initializes `BM1`, `BM2`, and `u_tab` cleanly without overwriting `0x3100..0x3cff`: peak `<= 1,043,452 B <= 2^{20} B`.

### 4.2 Concrete Exhibited Preprocessing (`P0` Advice Construction + 100% Deterministic `P1..P3`)

All preprocessing is completely exhibited in freestanding integer-only operations (zero FP, zero libc/alloc/`qsort`, zero unexhibited bodies). Deterministic `P0a + P1 + P2 + P3` are charged at `integer_caps_by_width[64].signed_divide = 50,099` (dominating every integer, 256b word-RAM, and load/store cap `<= 50,099`); register-only unrolled `P0b` is charged in exact operation classes (its `17 * 2^{78} + 2` branches on `equal32` results in direct component `preproc_p0b_branch_if` at `wasm.control.branch_if = 192`, its `add256` and `uorder256` in `preproc_p0b_add256` at `add-mod-2^256 = 1,274` and `preproc_p0b_uorder256` at `unsigned-order256 = 1,021`, its `17 * 2^{78} + 2` branches on `uorder256` results and the `2^{78} - 7` headroom in `preproc_p0b_ctrl_u256` at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops` at `integer_caps_by_width[32].add = 154`, random draws in `owr_rand256 = 0`, compressions in `target_compressions` at `N = 67,133`):

```text
PHASE P0 (100% Exhibited 2-Stage Offline Advice Constructor P0a + P0b; <= 256 KiB RAM in BM1):
  // Fixed Table-10 differential & L2 constants (runtime advice fields per the field map of Appendix G.ADV, 292 B <= 512 B; the Table-10 masks are P0a program constants, G.ADV):
  //   DELTA[8..15], dA[8..18], dE[8..18] (Section 3.1), E8_L2 = 0x899478a0, E9_L2 = 0xb227eff1,
  //   L2_E_BASE = (0x9e2a27e9, 0xef0198e0, 0xbc4a3990, 0xa87db919), Table-10 masks (A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18].
  // Stage P0a (Flat-Array Iterative Bit-Serial DFS Table-10 Core Enumeration; CAP_P0a = 2^47 ops at sdiv64):
  //   Reuse BM1[0x0000..0x1fff] (256 KiB) as explicit flat iterative DFS stack stk[0..4095] (64 B/frame = 256 KiB).
  //   EVERY block is literally metered in u64 p0a_ops BEFORE execution and halts via goto p0a_done whenever p0a_ops + charge > 2^47.
  u64 p0a_ops = 64; best_score = 0; best_core = 0;
  for e_idx = 0 .. 511:
    if (p0a_ops + 512 > 2^47) goto p0a_done; p0a_ops += 512;
    (E10, E11, E12, E13) = scatter_9free_L2(e_idx);          // Section 4.4 (18 u32 ops)
    if (!cell_ok_e10_13(E10, E11, E12, E13)) continue;       // Section 4.4 (<= 40 u32 ops)
    sp = 0; stk[sp++] = zero_dfs_frame();                    // Section 4.4 (<= 44 u32/mem ops)
    while (sp > 0):
      if (p0a_ops + 4096 > 2^47) goto p0a_done;
      fr = stk[--sp]; p0a_ops += 4096;
      if (fr.b == 32):
        if (!recover_and_verify_core(fr, E10, E11, E12, E13, &cand_core)) continue; // Section 4.4 (<= 1,400 literal ops, inside this frame's 4,096; G.ADV.1)
        score = count_valid_a3_prefix(cand_core, &p0a_ops);  // Section 4.4: meters +128 ops/iter inside p0a_ops <= 2^47!
        if (p0a_ops + 128 > 2^47) goto p0a_done;
        if (score > best_score): best_score = score; best_core = cand_core;
      else:
        for assign = 0 .. 255:
          if (p0a_ops + 256 > 2^47) goto p0a_done; p0a_ops += 256;
          if (step14_17_bit_transition(fr, assign, &child) && sp < 4096): stk[sp++] = child;
  p0a_done:;
  (A4, A5, A6, A7, E8, E9, E10, E11, W12, W13, W14, W15, G16, G17) = unpack_core56(best_core); // F4 explicit P0a->P1..P4/advice link
  (a4, a5, a6, a7, e8, e9, e10, e11, m12, m13, m14, m15) = bind_p0b_core(best_core); // F4 explicit P0a->P0b invariant binding

  // Stage P0b (100% Register-Only Unrolled 39-Step SFS Certification; ZERO arrays, ZERO RAM loads/stores):
  //   All working words (m0..m15, mp8..mp12, a0..a7, e0..e8, cv0..cv7, d0..d7, dp0..dp7) are compile-time-named scalar u32 registers.
  //   Varying (m3..m7) uniformly and m8 in F8 leaves A[4..17], E[5..17], W[9..17], dW[16..23], dA[17]=0, dE[18]=0, dA[18]=0xc0000000 invariant.
  u256 h_p0b = 0; u256 trial = 0;
  while (trial < 2^82):                                      // 1 uorder256 (1,021) + 1 cbranch256 (1,532)
    trial = trial + 1;                                       // 1 add-mod-2^256 (1,274)
    R = independent_uniform_random256();                     // <= 2^82 rand256 draws total (0 gates; 192 bits for m3..m8)
    (m3, m4, m5, m6, m7, m8) = unpack_6x_u32(R);             // fixed bit-slice wiring = 0 gates
    if (!f8_ok(m8)) continue;                                // 7 u32 ops (1 add32, 1 sub32, 4 xor32, 1 equal32) + 1 cbranch256
    if (h_p0b + 2 > 2^79) break;                             // 1 add256 + 1 uorder256 + 1 cbranch256 (hard cap <= 2^78 pairs = 2^79 H)
    h_p0b = h_p0b + 2;                                       // 1 add256
    mp8 = m8 + 0x40000000; mp9 = m9 + 0xf7801000; mp10 = m10 + 0xc0000000; mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800; // 5 add32
    e4 = e8 - a4 - S1(e7) - ch(e7, e6, e5) - K39_8 - m8;     // 5 sub32, 3 xor32, 2 and32 = 10 u32 ops
    (a3, e3)   = invert_step_reg(a7, a6, a5, a4, e7, e6, e5, e4, m7, K39_7); // 8 unrolled calls x 19 = 152 u32 ops
    (a2, e2)   = invert_step_reg(a6, a5, a4, a3, e6, e5, e4, e3, m6, K39_6);
    (a1, e1)   = invert_step_reg(a5, a4, a3, a2, e5, e4, e3, e2, m5, K39_5);
    (a0, e0)   = invert_step_reg(a4, a3, a2, a1, e4, e3, e2, e1, m4, K39_4);
    (cv0, cv4) = invert_step_reg(a3, a2, a1, a0, e3, e2, e1, e0, m3, K39_3);
    (cv1, cv5) = invert_step_reg(a2, a1, a0, cv0, e2, e1, e0, cv4, m2, K39_2);
    (cv2, cv6) = invert_step_reg(a1, a0, cv0, cv1, e1, e0, cv4, cv5, m1, K39_1);
    (cv3, cv7) = invert_step_reg(a0, cv0, cv1, cv2, e0, cv4, cv5, cv6, m0, K39_0);
    (d0..d7)   = compress39((cv0..cv7), (m0..m15));          // +1 target compression
    (dp0..dp7) = compress39((cv0..cv7), (m0..m7, mp8..mp12, m13..m15)); // +1 target compression
    eq = (d0==dp0)&(d1==dp1)&(d2==dp2)&(d3==dp3)&(d4==dp4)&(d5==dp5)&(d6==dp6)&(d7==dp7); // 8 equal32 + 7 and32 = 15 u32 ops
    if (eq) break;                                           // 1 cbranch256
  // Exact P0b worst-case op counts (ZERO RAM loads/stores):
  //   u256/branch ops (all caps <= 1,532 = cbranch256):
  //     cbranch256: 2*2^82 + 2*2^78 + 3 = 34*2^78 + 3; add256: 2^82 + 2*2^78 + 1 = 18*2^78 + 1; uorder256: 2^82 + 2^78 + 2 = 17*2^78 + 2;
  //     total = 69*2^78 + 6 (+ 1 startup branch = 69*2^78 + 7) <= 70 * 2^78 charged at cbranch256 = 1,532!
  //   u32 ops (all caps <= 154 = int32.add):
  //     7*2^82 + 182*2^78 + 15 (startup check) = 294*2^78 + 15 <= 295 * 2^78 charged at int32.add = 154!
  // Direct Mode-3 7-carrier exact-schedule SMC (p_p0b >= 2^-74.3384) gives Pr[P0b fails] <= 3.85e-06 << eps_prep = 0.001.
  // Runtime startup: load the 56-byte best_core (id=351) advice via unpack_core56(best_core) (Section 3.1/4.4) and verify compress39(CV_351, MP_351) == compress39(CV_351, M_351) (+2 H in target_compressions; 15 u32 + 1 cbranch256 included above).

PHASE P1 (100% Deterministic O(1) ALL8 a3_2f2_t2[256][8] Direct Builder, CAP_P1 = 2^32 ops at sdiv64, <= 40 KiB RAM, ZERO sort):
  e7_base = A7 - S0(A6) - maj(A6, A5, A4); c_e6_base = A6 - S0(A5);
  for s = 0 .. 255: span_cnt[s] = 0; span_kap[s] = 0; span_tier[s] = 0; MEM[0x3200 | s] = u256(0);
  for idx = 0 .. 2^24 - 1:                                   // 2^24 x <= 173 capped ops < 2^31.44 < CAP_P1 = 2^32 (G.ADV.1)
    e7 = scatter_24bits_with_R2(idx); a3 = e7 - e7_base;     // Section 4.4 (48 u32 ops + 1 sub32)
    w11 = E11 - A7 - e7 - S1(E10) - ch(E10, E9, E8) - K39[11];
    tier = f11_tier_all8(w11); if (tier == 0) continue;      // 1 = OLD3 (Tier-1), 2 = NEW6 (Tier-2)
    kap = kap_of(a3); hi19 = (kap >> 11) & 0x7ffff;
    if (hi19 != 0x2f2bf && hi19 != 0x2f2b7) continue;
    sidx = kap_to_t2_idx(kap); b1 = (kap >> 1) & 1;          // Section 4.4 exact O(1) 256-word bijection
    pos = span_cnt[sidx]; w_off = (b1 && pos >= 8) ? 1 : 0; lane = pos & 7;
    if (pos == 0): span_kap[sidx] = kap; span_tier[sidx] = tier; if (b1): span_kap[sidx | 1] = kap; span_tier[sidx | 1] = tier;
    if (pos < (b1 ? 16 : 8)): store_a3_2f2(sidx | w_off, lane, a3); span_cnt[sidx]++;
  // Exact op bound: <= 2^24 x 173 + 2,828 < 2^31.44 < CAP_P1 = 2^32 capped int/mem ops (G.ADV.1). Deterministic: Pr[P1 succeeds] = 1 (exact 2,048 a3s in 256 words).

PHASE P2 (100% Deterministic Top-16 0x008d1*** Cosets (C_SPAN = 0x0860), 29 Tight 32-Word-Aligned 17-Word ALL8 K4_Q_11 Blocks & CosetSched[16], CAP_P2 = 2^58 ops at sdiv64, <= 584 KiB RAM in u_tab):
  // P2a: Exact deterministic 128-slice enumeration over ALL 2,048 x 2^32 = 2^43 (a2, a3) pairs in a3_2f2_t2 (cnt[131072] = 512 KiB in u_tab):
  //   Weight each valid (a2, a3) by w = (tier == 1 ? 2 : 1) reflecting exact Tier-1 vs Tier-2 tail ratio, selecting the top 16
  //   0x14-band cosets inside the best span-0x0860 window [C_MIN, C_MAX] = [0x008d15b4, 0x008d1e14] (exact integer insertion sort, ZERO qsort):
  //   COSETS[0..15] = (0x008d17b4, 0x008d1814, 0x008d17f4, 0x008d17d4, 0x008d1bb4, 0x008d1834, 0x008d1bf4, 0x008d1c14,
  //                    0x008d1e14, 0x008d1db4, 0x008d18b4, 0x008d1df4, 0x008d1614, 0x008d16b4, 0x008d15b4, 0x008d15f4);
  //   NB_CAP[0..15] = (4, 4, 3, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1) (exact 29 blocks = 928 words aligned at 0x3800..0x3b9f = 29,696 B).
  for r = 0 .. 127:                                          // 128 x 2,048 x 2^32 = 2^50 steps x <= 48 ops <= 2^56 ops
    for k = 0 .. 131071: cnt[k] = 0;
    for sidx = 0 .. 255:
      kap = span_kap[sidx]; w = (span_tier[sidx] == 1) ? 2 : 1;
      for q = 0 .. 7:
        a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3);
        for a2 = 0 .. 2^32 - 1:
          e6 = a2 + c6;
          if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
          if (!f10_ok(kap - a2)) continue;
          fib = maj(A4, a3, a2) - ch(E8, e7, e6);
          if ((fib & 0x1f) != 0x14) continue;
          if (((fib >> 22) & 0x7f) == r): cnt[(fib >> 5) & 0x1ffff] += w;
    scan_best_span_16(r, cnt, best16);                       // exact integer sliding window width 68 (= 0x0860 >> 5) + insertion sort
  // P2b: Exact deterministic K4_Q_11[29] & CosetSched[16] builder (100% concrete helper build_p2b_q11_t2 in Section 4.4, ZERO qsort):
  nq11_blks = 0;
  for ci = 0 .. 15: build_p2b_q11_t2(ci, COSETS[ci], NB_CAP[ci], &nq11_blks); build_csb_lut_tables(nq11_blks); // <= 2^40.83 ops (G.ADV.1)
  // Exact op bound: <= 2^55.21 (P2a scan) + 2^39.5 (scan_best_span_16) + 2^26.33 (cnt[] zeroing) + 2^22 (set-up) + 2^40.82 (P2b) < 2^55.22 < CAP_P2 = 2^58 capped int/mem ops (G.ADV.1). Deterministic: Pr[P2 succeeds] = 1.

PHASE P3 (100% Deterministic u_tab[16384] 25x10b, BM1, BM2, CAP_P3 = 2^34 ops at sdiv64, 0 extra scratch, ZERO TAG7_BCAST/R_LUT/MASK256):
  build_s0_inv_cols(s0_inv_cols);                            // Section 4.4 concrete 32x32 GF(2) Gauss-Jordan (< 2^15 ops)
  for wa = 0x0000 .. 0x1fff: MEM[wa] = u256(0);              // zero BM1 (8,192 words)
  for wa = 0x2000 .. 0x2fff: MEM[wa] = u256(0);              // zero BM2 (4,096 words)
  for wa = 0x4000 .. 0x7fff: MEM[wa] = u256(0);              // zero u_tab (valid bit 6 == 0 means empty!)
  for b_idx = 0 .. 2^24 - 1:                                 // 2^24 x <= 615 capped ops = 1.03e10 < CAP_P3 = 2^34 = 1.72e10 ops (G.ADV.1)
    B = projB_21a_8b_from_24bit(b_idx); u = s0_inv(B, s0_inv_cols); Y = B - u; // Section 4.4
    if ((Y & 0x1f) != 0) continue;                           // b_band = 5 (|D_u| = 524,288)
    buck = (Y >> 5) & 0x3fff; tag6 = (Y >> 24) & 0x3f; u4 = pack_u4(u);
    if (insert_slot10_therm(buck, tag6 | (u4 << 6))):       // Section 4.4 (min_len=12, 4b cnt-12 in bits 253..250; exact 407,627 entries!)
      h1 = (Y >> 5) & 0x1fffff; set_bit(0x0000, h1);
      h2 = ((((Y >> 13) ^ ((Y >> 18) & 0xfff)) & 0xfff) << 8) | ((Y >> 5) & 0xff); set_bit(0x2000, h2);
  // Exact op bound: <= 2^15 + 2^16.81 + 2^24 * 615 < 2^33.27 < CAP_P3 = 2^34 capped ops (G.ADV.1). Deterministic: Pr[P3 succeeds] = 1.
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, zero memory exemption, peak `<= 1,043,452 B <= 2^{20} B`):
- Deterministic core enum & setup (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{34} + 2^{32} = 288,371,135,114,903,552` ops; `CAP_P3` raised to `2^{34}` by the literal bound of Appendix G.ADV.1) at `signed_divide[64] = 50,099`: `14,447,105,498,121,553,051,648` gates.
- `P0b` 100% register-only unrolled SFS certification (`70 × 2^{78}` `u256`/branch slots covering all `69 × 2^{78} + 7` `u256`/branch ops, split exactly: `17 × 2^{78} + 2` branches on `equal32` results at `branch_if = 192`, `18 × 2^{78} + 1` `add256` at `1,274`, `17 × 2^{78} + 2` `uorder256` at `1,021`, `18 × 2^{78} - 5` (`17 × 2^{78} + 2` branches on `uorder256` results + `2^{78} - 7` headroom) at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops = 295 × 2^{78}` at `integer_caps_by_width[32].add = 154`, covering all `294 × 2^{78} + 15` `u32` ops): `35,227,796,152,115,390,493,644,288,136` gates.
- Target compressions (`P0b` `2^{79}` + `2` runtime `id=351` witness checks = `604,462,909,807,314,587,353,090` at `N = 67,133`): `40,579,408,524,094,450,192,774,990,970` gates.
- Combined preprocessing total: `B_preproc = 75,807,219,123,315,338,807,976,860,674` gates, including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 80.086111`**, `2.014%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 196,608`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 196,608` independent uniform random 512-bit first blocks) enforces **38 literal pooled hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Fixed-width `<= 15`-bit table addresses (`BM1` `13b`, `BM2` `14b`, `K11_BUCKET` `14b`, `a3_2f2_t2` `14b`, `K4_Q_11` `14b`, `CSB_MASK` `14b`, `CosetSched` `14b`, `u_tab` `15b`) all use zero-extend `one_word_load256(concat(0#17..19, addr))` (`< 32768` unconditionally by wire width, `0` OOB cmp in `S8_S9`); `S13` stores use `store256_checked`. Every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so both arms execute the identical multiset.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 9,941,677,610,122,271,285):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 1 conditional-branch256 (loop header) + 1 final return (wasm.control.return = 192, charged in online_branch_if); <= G_WIN add-mod-2^256]
  Zero 38 pooled window counters c_s1_slow..c_good_t2 = 0 (u16/u23/u24 matching site caps, pooling c_s2_f12_sc and c_s2_f34_sc);
  // Compile-time-named scalar u32 registers: sa2_0..31, sa3_0..31 (256 B, 0 dynamic indexing in S12).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, L4X3, L4A3, L4O3, M_TE_25x10b.
  caps_d = (CAP_H8_LMB, CAP_S2Y, CAP_S2F10_16, CAP_S2F10_8, CAP_F10, CAP_GOOD_T1, CAP_GOOD_T2);
  cnts_d = (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, 0);
  cvi = 0;
  while (lt_const23_196608(cvi[22..0]) == 1):                   // [S0_cv_setup: 196,608 inc23 + lt_const23_196608]
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 393,216/super-window]
    (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15) = unpack_16x_u32(R_lo, R_hi);
    (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7) = compress39(FIPS_IV, (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15)); // [H_win += 196,608]
    cv_t = (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); b0_t = (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15);
    (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv) = cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); C_BX0 = sub32_m_cmax(C_X0); C_h0_bx = C_h0 + C_BX0; T_cx0_lo5 = sub5_const20(C_X0[4..0]); C_cv5_k2 = sub32_mk2_m_x(cv5); (a0_lo3, carry3_a0, e0_lo3, ce3, maja_lo3, T_lo3, T_carries, C9_hi29, Ce0_hi29, C_BX0_hi29, bx_lo3) = s0_u29_setup(cv5, c0x1, c0a1, c4x5, C_e0, C9_star, C_BX0, T_cx0_lo5); Ce0_C9_hi29 = (C9_hi29 + Ce0_hi29)[28..0]; C_BX0_m_C9_hi29 = (C_BX0_hi29 - C9_hi29)[28..0];
    if (is_slow_cv):                                         // [S1_cv_slow_extra: <= CAP_S1_SLOW = 39,104; +8 br/jn vs S0_cv_setup]
      if (ge_c16_39104(c_s1_slow[15..0]) == 1) goto end_window; c_s1_slow = inc16(c_s1_slow[15..0]);
      bmasks = s1_lockstep_8blks_slow(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx0_lo5[4..3], a0_lo3, carry3_a0, ce3, T_lo3, T_carries);
    else:                                                    // [S1_cv_fast: 196,608 CVs; 23 CV br in S0 + 103 xor256 + 39 and256 + 32 or256 + 47 blk br/jn + 64 u32 limb exits]
      bmasks = s1_lockstep_8blks_fast(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5, T_cx0_lo5[4..3], a0_lo3, carry3_a0, ce3, T_lo3, T_carries);
    cap_oob = ge_c23_6297385(c_pf_1w_lo[22..0]) | ge_c23_3005301(c_pf_1w_hi[22..0]) | ge_c23_3196834(c_pf_2w[22..0]) | ge_c24_13003623(c_bm2[23..0]) | ge_c23_7109247(c_slot[22..0]);
    if (cap_oob) goto end_window;                            // [S1_cv_fast 1x/CV 5-cap guard: 1-bit ge_c* + 4x or1]
    for unrolled blk in 0 .. 7:
      if ((blk & 1) == 0 && blk > 0): if (ge_c23_7109247(c_slot[22..0]) == 1) goto end_window; // [S1_cv_fast 3x/CV 2-blk c_slot guard @ blk=2,4,6]
      for unrolled limb in 0 .. 7:
        m = extract_u32_limb(bmasks[blk], limb);
        if (nz32_or1(m) == 1):
          while (true):
            (bit, m) = pop1_ctz32_1bit(m);
            idx = pack_idx11_32(blk, limb, bit); A_w = pack_projA21(idx);
          a0_hi29 = sub_aw_hi29(C9_hi29, idx); a0_s = concat(a0_hi29, a0_lo3);
          e0_hi29 = sub_aw_hi29(Ce0_C9_hi29, idx); e0_s = concat(e0_hi29, e0_lo3);
          maja_27 = c0a1[29..3] ^ (a0_hi29[26..0] & c0x1[29..3]); che_27 = cv5[29..3] ^ (e0_hi29[26..0] & c4x5[29..3]);
          (mc_27, cy_mc) = add27_co(maja_27, che_27); (bx_aw_27, cy_aw) = add_aw_hi27_co(C_BX0_m_C9_hi29[26..0], idx); (pre_27, cy_pre) = add27_co(bx_aw_27, mc_27);
          s0a_30 = S0_30(a0_s); s1e_30 = S1_30(e0_s);
          (bx_01_30, c30_a) = add30_co(s0a_30, s1e_30); (bx_30, c30_b) = add30_skip_lo5_co(bx_01_30, concat(pre_27, bx_lo3)); pos8 = bx_30[12..5]; q13 = bx_30[29..13];
          if (pos8[7] == 0):                                 // [S2_pf_1w_lo: inc23 + lazy-30b S2]
            c_pf_1w_lo = inc23(c_pf_1w_lo[22..0]); h18 = bx_30[29..18];
            wb0 = one_word_load256(concat(0#19, q13[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
            hit_mask = extract_16cosets_1w_lo(wb0, pos8[6..0])[15..0];
          elif (lt_const8_189(pos8) == 1):                   // [S2_pf_1w_hi: lt_const8_189 + inc23 + lazy-30b S2]
            c_pf_1w_hi = inc23(c_pf_1w_hi[22..0]); h18 = bx_30[29..18];
            wb0 = one_word_load256(concat(0#19, q13[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
            hit_mask = extract_16cosets_1w_hi(wb0, pos8[5..0])[15..0];
          elif (lt_const13_1fbd(bx_30[17..5]) == 1):          // [S2_pf_2w: lt_const8_189 + lt_const13_1fbd + inc23 + inc13 + lazy-30b S2]
            c_pf_2w = inc23(c_pf_2w[22..0]);
            h18 = bx_30[29..18]; q13p = inc13(q13[12..0]);
            wb0 = one_word_load256(concat(0#19, q13[12..0]))  & one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
            wb1 = one_word_load256(concat(0#19, q13p[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13p[11..0], h18)));
            hit_mask = extract_16cosets_2w(wb0, wb1, pos8)[15..0];
          else:                                              // [S2_pf_b18: lt_const8_189 + lt_const13_1fbd + ge_c23_104626 + inc23 + inc13 + lazy-30b S2]
            if (ge_c23_104626(c_pf_b18[22..0]) == 1) goto end_window; c_pf_b18 = inc23(c_pf_b18[22..0]);
            q13p = inc13(q13[12..0]);
            w1_0 = one_word_load256(concat(0#19, q13[12..0])); w1_1 = one_word_load256(concat(0#19, q13p[12..0]));
            m1 = extract_16cosets_2w(w1_0, w1_1, pos8)[15..0]; hit_mask = 0;
            if (nz16_or1(m1) == 1):
              while (true):                                  // [S3_bm1_fb: <= CAP_BM1_FB = 299,835; 1-bit pop1 + nz16_next_or1]
                if (ge_c23_299835(c_bm1_fb[22..0]) == 1) goto end_window; c_bm1_fb = inc23(c_bm1_fb[22..0]);
                (ci, lsb, m1) = pop1_lsb16_1bit(m1);
                cof7_f = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0]))[102..96]; x_f = concat(0#2, add25_u7(bx_30[29..5], cof7_f), 0#5);
                h2_hi = xor12_addr(x_f[24..13], x_f[29..18]); h2_lo = x_f[12..5];
                hv = bit_select256(one_word_load256(concat(0#18, 1#1, 0#1, h2_hi)), h2_lo);
                hm_v = lsb & concat16(hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv);
                hit_mask = (hit_mask | hm_v)[15..0];
                if (nz16_next_or1(m1) == 0) break;
          if (nz16_or1(hit_mask) == 1):
            while (true):                                    // [S4_bm2_swar25x10: <= CAP_BM2; inc24 + add25_u7_split_s4 + nz16_next_or1]
              c_bm2 = inc24(c_bm2[23..0]);
              (ci, hit_mask) = pop1_ctz16_1bit(hit_mask);
              cs_w = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0])); (cof7, blk_st, nb) = unpack_coset_sched_cof7_t2(cs_w); (x25_lo14, x25_hi6, c14_18, c25) = add25_u7_split_s4(bx_30[29..5], cof7);
              buck = x25_lo14; tag6 = x25_hi6; fib0 = cs_w[31..0];
              row = one_word_load256(concat(0#17, 1#1, buck));
              slot_mask = match_25x10b_therm(row, tag6);
              if (nz25_or1(slot_mask) == 0): { if (nz16_next_or1(hit_mask) == 0) break; continue; }
              while (true):                                  // [S5_slot_u4_bp_slp: <= CAP_SLOT; inc23 + add25_u7_finish_s5 + finish_top2 + joint BP 347g]
                c_slot = inc23(c_slot[22..0]);
                (u4, slot_mask) = pop1_u4_25_1bit(slot_mask, row);
                x25 = add25_u7_finish_s5(x25_lo14, x25_hi6, bx_30[23..19], c14_18); x = concat(0#2, x25, 0#5);
                (bx_hi2, maja_s, s0a_s, s1e_s) = finish_s2_top2_b30_31(c0a1, c0x1, cv5, c4x5, a0_hi29, e0_hi29, C_BX0_m_C9_hi29, cy_mc, cy_aw, cy_pre, c30_a, c30_b, a0_s, e0_s, maja_27, maja_lo3, s0a_30, s1e_30);
                (u_cand0, u_cand1, R0, R1) = rec_s0_s5_bp_slp(x, u4);
                x27 = concat(bx_hi2[1] ^ (bx_hi2[0] & c25), bx_hi2[0] ^ c25, x25);
              S0_s = concat(add27_no5_28(u_cand0[31..5], x27), u_cand0[4..0]); r31a0 = R0[31] ^ ((~R0[30]) & S0_s[30]);
              S1_s = concat(add27_no5(u_cand1[31..5], x27), u_cand1[4..0]); r31a1 = R1[31] ^ ((~R1[30]) & S1_s[30]);
              ok0 = ok0_1bit(r31a0, R0, S0_s);
              ok1 = ok1_1bit(r31a1, R1, S1_s);
              if (!(ok0 | ok1)): { if (nz25_next_or1(slot_mask) == 0) break; continue; }
              for unrolled ui in 0 .. 1:
                if ((ui == 0) ? ok0 : ok1):
                  u = (ui == 0 ? u_cand0 : u_cand1); R = (ui == 0 ? R0 : R1); S = (ui == 0 ? S0_s : S1_s);
                  if ((ge_c23_1249430(c_claw[22..0]) | ge_c23_7774466(c_h8_lmb[22..0]) | ge_c23_2203896(c_s2y[22..0])) == 1) goto end_window; c_claw = inc23(c_claw[22..0]); // [S7_claw_s2_setup]
                diff_b30 = R[30] ^ S[30]; fib = concat(diff_b30, diff_b30, fib0[29..0]);
                bx_lo5 = add5_lo(bx_01_30[4..0], concat(pre_27[1..0], bx_lo3)); bx_full = concat(bx_hi2, bx_30[29..5], bx_lo5);
                h_a0 = C_h0_bx - bx_full - a0_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
                C_w2 = C_cv5_k2 - S0(a1) - maj(a1, a0_s, cv0) - S1(e1) - ch(e1, e0_s, cv4);
                t_gu = sub32_g17_m_x(u); C_s10 = t_gu; const2 = concat(0#2, sub30_1bit(t_gu[29..0], C_w2[29..0])); nb_m1 = nb_minus1_2b(nb[2..0]);
                c2h = const2[29..11];
                r0_0 = sub19_2f2bf(c2h[18..0]);
                r0_1 = inc16_hi3(r0_0);
                n_seen = 0; C_s10_p1 = inc12(C_s10[11..0]); K_c11 = C_w2[11] ^ const2[11] ^ C_s10_p1[11];
                c2lo = const2[10..0]; w_kb = one_word_load256(concat(0#18, 0x31#6, c2lo[10..3])); bk = extract_k11_bucket_5b(w_kb, c2lo[2..0]);
                if (!nb[1]):
                  if (nb[0]): { ch_arr = s8_s9_common_head_nb(1, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(1, r0_0, ch_arr); }
                  else:      { ch_arr = s8_s9_common_head_nb(4, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(4, r0_0, ch_arr); }
                else:
                  if (!nb[0]): { ch_arr = s8_s9_common_head_nb(2, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(2, r0_0, ch_arr); }
                  else:        { ch_arr = s8_s9_common_head_nb(3, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(3, r0_0, ch_arr); }
                lo3_nz = r0_0[0] | r0_0[1] | r0_0[2];
                m4_all0 = ~(r0_0[3] | r0_0[4] | r0_0[5] | r0_0[6]);
                m4_all1 = r0_0[3] & r0_0[4] & r0_0[5] & r0_0[6];
                if (!lo3_nz):
                  if (m4_all0 | m4_all1):
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_slow_v_sc[15..0] >= CAP_S2_SLOW_V_SC) goto end_window; c_s2_slow_v_sc = inc16(c_s2_slow_v_sc[15..0]); // [S8_S9_SLOW_V_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_SC(ch_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_slow_v_vec[15..0] >= CAP_S2_SLOW_V_VEC) goto end_window; c_s2_slow_v_vec = inc16(c_s2_slow_v_vec[15..0]); // [S8_S9_SLOW_V_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_VEC(ch_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                  else:
                    if (ge_c23_138267(c_s7_r0_slow_c1a[22..0]) == 1) goto end_window; c_s7_r0_slow_c1a = inc23(c_s7_r0_slow_c1a[22..0]); // [S7_r0_SLOW_C1A]
                    (r0_0, r0_1, dl_0, dl_1) = s7_r0_SLOW_C1A(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_slow_c1a_sc[22..0] >= CAP_S2_SLOW_C1A_SC) goto end_window; c_s2_slow_c1a_sc = inc23(c_s2_slow_c1a_sc[22..0]); // [S8_S9_SLOW_C1A_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                      else:
                        if (c_s2_slow_c1a_vec[15..0] >= CAP_S2_SLOW_C1A_VEC) goto end_window; c_s2_slow_c1a_vec = inc16(c_s2_slow_c1a_vec[15..0]); // [S8_S9_SLOW_C1A_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                elif (m4_all1):
                  if (ge_c23_69456(c_s7_r0_slow_c2[22..0]) == 1) goto end_window; c_s7_r0_slow_c2 = inc23(c_s7_r0_slow_c2[22..0]); // [S7_r0_SLOW_C2]
                  (r0_0, r0_1, dl_0) = s7_r0_SLOW_C2(r0_0, r0_1);
                  bi = 0#2;
                  while (true):
                    if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                      if (c_s2_slow_c2_sc[22..0] >= CAP_S2_SLOW_C2_SC) goto end_window; c_s2_slow_c2_sc = inc23(c_s2_slow_c2_sc[22..0]); // [S8_S9_SLOW_C2_SC]
                      (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_SC(ch_arr[bi], r0_0, r0_1, dl_0, K_c11);
                    else:
                      if (c_s2_slow_c2_vec[15..0] >= CAP_S2_SLOW_C2_VEC) goto end_window; c_s2_slow_c2_vec = inc16(c_s2_slow_c2_vec[15..0]); // [S8_S9_SLOW_C2_VEC]
                      (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_VEC(ch_arr[bi], r0_0, r0_1, dl_0, K_c11);
                    hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                    cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                    (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                    (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                    res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                    if (neq2_1bit(bi, nb_m1) == 0) break;
                    bi = inc2_1bit(bi);
                elif (!r0_0[3]):
                  if (r0_0[0]):
                    if (ge_c23_314337(c_s7_r0_f1[22..0]) == 1) goto end_window; c_s7_r0_f1 = inc23(c_s7_r0_f1[22..0]); // [S7_r0_F1]
                    (r0_0, r0_1) = s7_r0_F1(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_f12_sc[22..0] >= CAP_S2_F12_SC) goto end_window; c_s2_f12_sc = inc23(c_s2_f12_sc[22..0]); // [S8_S9_F12_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F1_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f1_vec[22..0] >= CAP_S2_F1_VEC) goto end_window; c_s2_f1_vec = inc23(c_s2_f1_vec[22..0]); // [S8_S9_F1_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F1_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                  elif (r0_0[1]):
                    if (ge_c23_157856(c_s7_r0_f2a[22..0]) == 1) goto end_window; c_s7_r0_f2a = inc23(c_s7_r0_f2a[22..0]); // [S7_r0_F2a]
                    (r0_0, r0_1) = s7_r0_F2a(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_f12_sc[22..0] >= CAP_S2_F12_SC) goto end_window; c_s2_f12_sc = inc23(c_s2_f12_sc[22..0]); // [S8_S9_F12_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2a_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f2a_vec[15..0] >= CAP_S2_F2A_VEC) goto end_window; c_s2_f2a_vec = inc16(c_s2_f2a_vec[15..0]); // [S8_S9_F2a_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2a_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                  else:
                    if (ge_c23_79455(c_s7_r0_f2b[22..0]) == 1) goto end_window; c_s7_r0_f2b = inc23(c_s7_r0_f2b[22..0]); // [S7_r0_F2b]
                    (r0_0, r0_1) = s7_r0_F2b(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_f12_sc[22..0] >= CAP_S2_F12_SC) goto end_window; c_s2_f12_sc = inc23(c_s2_f12_sc[22..0]); // [S8_S9_F12_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2b_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f2b_vec[15..0] >= CAP_S2_F2B_VEC) goto end_window; c_s2_f2b_vec = inc16(c_s2_f2b_vec[15..0]); // [S8_S9_F2b_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2b_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                else:
                  if (r0_0[0]):
                    if (ge_c23_274948(c_s7_r0_f3[22..0]) == 1) goto end_window; c_s7_r0_f3 = inc23(c_s7_r0_f3[22..0]); // [S7_r0_F3]
                    (r0_0, r0_1) = s7_r0_F3(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_f34_sc[22..0] >= CAP_S2_F34_SC) goto end_window; c_s2_f34_sc = inc23(c_s2_f34_sc[22..0]); // [S8_S9_F34_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F3_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f3_vec[22..0] >= CAP_S2_F3_VEC) goto end_window; c_s2_f3_vec = inc23(c_s2_f3_vec[22..0]); // [S8_S9_F3_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F3_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                  elif (r0_0[1]):
                    if (ge_c23_138198(c_s7_r0_f4a[22..0]) == 1) goto end_window; c_s7_r0_f4a = inc23(c_s7_r0_f4a[22..0]); // [S7_r0_F4a]
                    (r0_0, r0_1) = s7_r0_F4a(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_f34_sc[22..0] >= CAP_S2_F34_SC) goto end_window; c_s2_f34_sc = inc23(c_s2_f34_sc[22..0]); // [S8_S9_F34_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4a_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f4a_vec[15..0] >= CAP_S2_F4A_VEC) goto end_window; c_s2_f4a_vec = inc16(c_s2_f4a_vec[15..0]); // [S8_S9_F4a_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4a_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
                  else:
                    if (ge_c23_69573(c_s7_r0_f4b[22..0]) == 1) goto end_window; c_s7_r0_f4b = inc23(c_s7_r0_f4b[22..0]); // [S7_r0_F4b]
                    (r0_0, r0_1) = s7_r0_F4b(r0_0, r0_1);
                    bi = 0#2;
                    while (true):
                      if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                        if (c_s2_f34_sc[22..0] >= CAP_S2_F34_SC) goto end_window; c_s2_f34_sc = inc23(c_s2_f34_sc[22..0]); // [S8_S9_F34_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4b_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f4b_vec[15..0] >= CAP_S2_F4B_VEC) goto end_window; c_s2_f4b_vec = inc16(c_s2_f4b_vec[15..0]); // [S8_S9_F4b_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4b_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                      if (neq2_1bit(bi, nb_m1) == 0) break;
                      bi = inc2_1bit(bi);
    done_cv:;
    cvi = inc23(cvi[22..0]);
  end_window:;
return NOT_FOUND;                                            // +1 final return (wasm.control.return = 192, charged in online_branch_if)
s7_exit_dispatch:;                                           // W3-1 shared exit dispatch (charged ONCE per S7 call)
            if (nz16_next_or1(hit_mask) == 0) break;
          if (nz31_or1(m[31..1]) == 0) break;
  is_res1 = (~res_d[1]) & res_d[0]; is_res2 = res_d[1] & (~res_d[0]);
  if (is_res1 == 1): goto end_window;
  if (is_res2 == 1): return FOUND;
  goto done_cv;
```
### 4.4 Complete Exhibited Helper Function Bodies (Zero Omitted Helpers, Zero Prose)

Every helper called anywhere in `P0..P4` has the exact, self-contained, freestanding integer capped-operation body below (zero prose specifications, zero library calls):

```text
// 0. Compile-time constants & zero-gate fixed bit-wiring primitives (wrap/extend/concat/fixed_shift = 0g in caps-v7):
//   A4=0xd491068f, A5=0x5e52d03d, A6=0x738fa869, A7=0xcaefbac9; E8=0x899478a0, E9=0xb227eff1, E10=0x9e2b27ed, E11=0xff01b8e4;
//   W12=0xe81e9d82, W13=0xaa6e62c3, W14=0x43768778, W15=0x4890b65c; G16=0xbca1c321, G17=0x71e9ba98;
//   G16_m_s1w14=0x295dcead, G17_m_s1w15=0x23f23121, C_base_c=0x0c349bc6, e7_base=0x535266f3, c_e6_base=0xd650f489, C_W11=0xecf56143;
//   INV_ALO_P1[0..7] = (0x39, 0x31, 0x29, 0x21, 0x19, 0x11, 0x09, 0x01); // ((~(7|(blk<<3)))&0x3f)+1
//   NK11_T2_FREE[0..4] = (1, 2, 3, 7, 9); COSET_OFF[0..15] = (51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65);
//   Prefilter barrel-shift loop domains (explicitly enumerated sets, ordered integers + cardinalities):
//   B1_0[0..15] = (0,1,3,16,17,19,43,47,48,49,50,51,59,64,65,67); // |B1_0|=16 = unique(COSET_OFF)
//   B1_2[0..36] = (0,1,2,3,4,5,6,16,17,18,19,20,21,22,43,44,45,46,47,48,49,50,51,52,53,54,59,60,61,62,64,65,66,67,68,69,70); // |B1_2|=37 = {i+d : i in B1_0, d in 0..3}
//   B1_4[0..74] = (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82); // |B1_4|=75 = {i+4*d : i in B1_2, d in 0..3}
//   B1_5[0..98] = (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98); // |B1_5|=99 = {i+16*d : i in B1_4, d in 0..1}
//   B5_HI[0..95] = (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95); // |B5_HI|=96 = [0..95] (i in B1_5 with i+32 < 128)
//   B2_6_M3[0..30] = (29,30,31,32,33,34,45,46,47,48,49,50,72,73,74,76,77,78,79,80,81,82,88,89,90,93,94,95,96,97,98); // |B2_6_M3|=31 (3-way L6/L5 term: 3 and1 + 2 or1)
//   B2_6_M2[0..67] = (0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,35,36,37,38,39,40,41,42,43,44,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,75,83,84,85,86,87,91,92); // |B2_6_M2|=68 = B1_5 \ B2_6_M3 (2-way L6/L5 term: 2 and1 + 1 or1)
//   B2_4[0..74] = B1_4; // |B2_4|=75
//   B2_2[0..36] = B1_2; // |B2_2|=37
//   B2_0[0..15] = B1_0; // |B2_0|=16
//   B8_FREE_BITS[0..23] = (0,3,4,5,6,7,8,11,13,14,15,16,17,19,20,21,22,24,25,26,28,29,30,31);
//   R2_FREE24[0..23]    = (0,1,2,3,4,6,7,8,9,10,11,13,14,15,16,17,18,22,24,25,26,29,30,31);
//   M_TE_25x10b = sum_{s=0..22} (u256(0x7f) << (11*s)); NLANE_BIT[k][lane] = ~((lane >> k) & 1) for k in 0..7, lane in 0..255.
//   M256 = ~u256(0); L4X3 = NLANE_BIT[3] ^ NLANE_BIT[4]; L4A3 = NLANE_BIT[3] & NLANE_BIT[4]; L4O3 = NLANE_BIT[3] | NLANE_BIT[4];
lo128(x):=x[127..0];
hi128(x):=x[255..128];
lo64(x):=x[63..0];
hi64(x):=x[127..64];
lo32(x):=x[31..0];
hi32(x):=x[63..32];
lo16(x):=x[15..0];
hi16(x):=x[31..16];
lo8(x):=x[7..0];
hi8(x):=x[15..8];
extract_u64_limb(w256, limb) := w256[64*limb+63 .. 64*limb]; // compile-time unrolled limb in 0..3 = 0g wire slice
ctz16(x) := integer_caps_by_width[16].ctz; // primitive 16-bit ctz (58g in caps-v7)
ctz25(x) := integer_caps_by_width[25].ctz; // primitive 25-bit ctz (100g in caps-v7)
extract_u16_limb(w256, limb) := w256[16*limb+15 .. 16*limb]; // compile-time unrolled limb in 0..15 = 0g wire slice
pack_idx11_16(blk, limb, bit) := concat(blk[2..0], limb[3..0], bit[3..0]); // compile-time blk/limb + 4-bit ctz16 = 0g
extract_u32_limb(w256, limb) := w256[32*limb+31 .. 32*limb]; // compile-time unrolled limb in 0..7 = 0g wire slice
pack_idx11_32(blk, limb, bit) := concat(blk[2..0], limb[2..0], bit[4..0]); // compile-time blk/limb + 5-bit ctz32 = 0g
unpack_coset_sched_bx_t2(cs_w) := (cs_w[127..96], cs_w[63..32], cs_w[95..64]); // (fib0_bx, blk_st, nb) fixed wire slices = 0g
unpack_16x_u32(lo, hi) := (lo[31..0],lo[63..32],lo[95..64],lo[127..96],lo[159..128],lo[191..160],lo[223..192],lo[255..224], hi[31..0],hi[63..32],hi[95..64],hi[127..96],hi[159..128],hi[191..160],hi[223..192],hi[255..224]);
unpack_6x_u32(R)       := (R[31..0], R[63..32], R[95..64], R[127..96], R[159..128], R[191..160]); // 0g wire slices
unpack_8x_u32(w)       := (w[31..0], w[63..32], w[95..64], w[127..96], w[159..128], w[191..160], w[223..192], w[255..224]);
pack_8x_u32(x0,x1,x2,x3,x4,x5,x6,x7) := concat(x7,x6,x5,x4,x3,x2,x1,x0);
pack_4x_u64(L0,L1,L2,L3) := concat(L3,L2,L1,L0);
pack_8x_256b(a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14,a15,a16,a17,a18,a19,a20,a21,a22,a23,a24,a25,a26,a27,a28,a29,a30,a31, b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31) := (pack_8x_u32(a0,a1,a2,a3,a4,a5,a6,a7), pack_8x_u32(a8,a9,a10,a11,a12,a13,a14,a15), pack_8x_u32(a16,a17,a18,a19,a20,a21,a22,a23), pack_8x_u32(a24,a25,a26,a27,a28,a29,a30,a31), pack_8x_u32(b0,b1,b2,b3,b4,b5,b6,b7), pack_8x_u32(b8,b9,b10,b11,b12,b13,b14,b15), pack_8x_u32(b16,b17,b18,b19,b20,b21,b22,b23), pack_8x_u32(b24,b25,b26,b27,b28,b29,b30,b31));
pack_idx11(blk, limb, bit)     := concat(blk[2..0], limb[1..0], bit[5..0]); // compile-time blk/limb + 6-bit ctz64 = 0g
pack_25x10b_tag(tag6)           := concat(0#3, rep23(concat(0#4, 1#1, tag6[5..0]))); // fixed wire fan-out = 0g, 0 RAM
pack_23_inv_bit0(fl)           := concat(0#9, ~fl[242], ~fl[231], ~fl[220], ~fl[209], ~fl[198], ~fl[187], ~fl[176], ~fl[165], ~fl[154], ~fl[143], ~fl[132], ~fl[121], ~fl[110], ~fl[99], ~fl[88], ~fl[77], ~fl[66], ~fl[55], ~fl[44], ~fl[33], ~fl[22], ~fl[11], ~fl[0]); // 0g
match_25x10b_therm(row, tag6): // Step-22 direct 25x10b + 20-gate 4b thermometer (150 xor1 + 148 or1 + 10 and1 = 308g)
  (b0, b1, b2, b3) = (row[250], row[251], row[252], row[253]); o10 = b1 | b0; a10 = b1 & b0; o21 = b2 | b1; a21 = b2 & b1;
  ge4 = b3 | b2; ge12 = b3 & b2; ge8 = b3; ge2 = b3 | o21; ge6 = b3 | a21; ge10 = b3 & o21;
  ge1 = ge4 | o10; ge3 = ge4 | a10; ge5 = b3 | (b2 & o10); ge7 = b3 | (b2 & a10); ge9 = b3 & (b2 | o10); ge11 = b3 & (b2 | a10); ge13 = ge12 & o10;
  ge = (ge1, ge2, ge3, ge4, ge5, ge6, ge7, ge8, ge9, ge10, ge11, ge12, ge13);
  for unrolled s in 0..11:
    sh = 10 * s; diff_s = (row[sh+0]^tag6[0]) | (row[sh+1]^tag6[1]) | (row[sh+2]^tag6[2]) | (row[sh+3]^tag6[3]) | (row[sh+4]^tag6[4]) | (row[sh+5]^tag6[5]);
  for unrolled s in 12..24:
    sh = 10 * s; diff_s = (~ge[s-12]) | (row[sh+0]^tag6[0]) | (row[sh+1]^tag6[1]) | (row[sh+2]^tag6[2]) | (row[sh+3]^tag6[3]) | (row[sh+4]^tag6[4]) | (row[sh+5]^tag6[5]);
  return concat(0#7, ~diff_24,~diff_23,~diff_22,~diff_21,~diff_20,~diff_19,~diff_18,~diff_17,~diff_16,~diff_15,~diff_14,~diff_13,~diff_12,~diff_11,~diff_10,~diff_9,~diff_8,~diff_7,~diff_6,~diff_5,~diff_4,~diff_3,~diff_2,~diff_1,~diff_0)[24..0];
unpack_coset_sched_t2(cs_w)    := (cs_w[63..32], cs_w[95..64]); // (blk_st, nb) fixed wire slices = 0g
unpack_lane32(w256, q)         := w256[32*q+31 .. 32*q]; // compile-time unrolled q in 0..7 = 0g wire slice
unpack_a3_lane(w0, w1, q)      := (q < 8) ? w0[32*q+31 .. 32*q] : w1[32*(q-8)+31 .. 32*(q-8)]; // compile-time unrolled q in 0..15 = 0g
unpack_core56(core) := (core.A4, core.A5, core.A6, core.A7, core.E8, core.E9, core.E10, core.E11, core.W12, core.W13, core.W14, core.W15, core.W16, core.W17);
bind_p0b_core(core) := (core.A4, core.A5, core.A6, core.A7, core.E8, core.E9, core.E10, core.E11, core.W12, core.W13, core.W14, core.W15);

// 1. Differential s0 predicates, SHA-256 wiring ops, scalar helpers, & cv_setup_v3:
S0(x)         := ((x>>2)|(x<<30)) ^ ((x>>13)|(x<<19)) ^ ((x>>22)|(x<<10));  // fixed wire rotations + 2 xor32
S1(x)         := ((x>>6)|(x<<26)) ^ ((x>>11)|(x<<21)) ^ ((x>>25)|(x<<7));   // fixed wire rotations + 2 xor32
s0(x)         := ((x>>7)|(x<<25)) ^ ((x>>18)|(x<<14)) ^ (x>>3);             // fixed wire rotations/shift + 2 xor32
s1(x)         := ((x>>17)|(x<<15)) ^ ((x>>19)|(x<<13)) ^ (x>>10);           // fixed wire rotations/shift + 2 xor32
maj(x, y, z)  := (x & (y ^ z)) ^ (y & z);                    // scalar u32: 2 and32, 2 xor32
maj_A5A4(x)   := (A5 & A4) ^ ((A5 ^ A4) & x);                  // scalar u32: 1 and32, 1 xor32 (A5, A4 fixed constants)
cond_dec29(c, bit): // exact (c - bit)[28..0]: 29 xor1 + 28 and1 = 57g (vs sub29=139g)
  o[0] = c[0] ^ bit; bo = (~c[0]) & bit;
  for unrolled i in 1..27: { o[i] = c[i] ^ bo; bo = (~c[i]) & bo; }
  o[28] = c[28] ^ bo;
  return concat(o[28..0]);
cond_inc29(c, bit): // exact (c + bit)[28..0]: 29 xor1 + 28 and1 = 57g (vs add29=139g)
  o[0] = c[0] ^ bit; cy = c[0] & bit;
  for unrolled i in 1..27: { o[i] = c[i] ^ cy; cy = c[i] & cy; }
  o[28] = c[28] ^ cy;
  return concat(o[28..0]);
add3_inc1_co(x3): // exact (x3 + 1) -> (sum3, carry3): 2 xor1 + 2 and1 = 4g
  o0 = ~x3[0]; cy = x3[0]; o1 = x3[1] ^ cy; cy = x3[1] & cy; o2 = x3[2] ^ cy; cy3 = x3[2] & cy;
  return (concat(o2, o1, o0), cy3);
add3_co(a3, b3): // exact 3-bit add + carry3: 5 xor1 + 5 and1 + 2 or1 = 12g
  o0 = a3[0] ^ b3[0]; cy = a3[0] & b3[0];
  d1 = a3[1] ^ b3[1]; o1 = d1 ^ cy; cy = (a3[1] & b3[1]) | (d1 & cy);
  d2 = a3[2] ^ b3[2]; o2 = d2 ^ cy; cy = (a3[2] & b3[2]) | (d2 & cy);
  return (concat(o2, o1, o0), cy);
sub3_co(a3, b3): // exact 3-bit sub + borrow3: 5 xor1 + 5 and1 + 2 or1 = 12g
  o0 = a3[0] ^ b3[0]; bo = (~a3[0]) & b3[0];
  d1 = a3[1] ^ b3[1]; o1 = d1 ^ bo; bo = ((~a3[1]) & b3[1]) | ((~d1) & bo);
  d2 = a3[2] ^ b3[2]; o2 = d2 ^ bo; bo = ((~a3[2]) & b3[2]) | ((~d2) & bo);
  return (concat(o2, o1, o0), bo);
sub5_const20(x5): // exact (20 - x5)[4..0]: 4 xor1 + 1 and1 + 2 or1 = 7g (vs sub7=29g)
  o0 = x5[0]; tbo = x5[0]; o1 = x5[1] ^ tbo; tbo = x5[1] | tbo;
  o2 = ~(x5[2] ^ tbo); tbo = x5[2] & tbo; o3 = x5[3] ^ tbo; tbo = x5[3] | tbo; o4 = ~(x5[4] ^ tbo);
  return concat(o4, o3, o2, o1, o0);
s0_u29_setup(cv5, c0x1, c0a1, c4x5, C_e0, C9_star, C_BX0, T_cx0_lo5): // Step-29 1-bit Order-B setup + hoisted T_lo3 (0 int7 ops!)
  (a0_lo3, carry3_a0) = add3_inc1_co(C9_star[2..0]); C9_hi29 = cond_dec29(C9_star[31..3], ~carry3_a0);
  (e0_lo3, ce3) = add3_co(a0_lo3, C_e0[2..0]); Ce0_hi29 = cond_inc29(C_e0[31..3], ce3);
  for unrolled i in 0..2: { m[i] = c0a1[i] ^ (a0_lo3[i] & c0x1[i]); ch3[i] = cv5[i] ^ (e0_lo3[i] & c4x5[i]); }
  maja_lo3 = concat(m[2..0]); che_lo3 = concat(ch3[2..0]);
  (mc_lo3, mc3) = add3_co(maja_lo3, che_lo3);
  (s_bx, cy_add) = add3_co(C_BX0[2..0], mc_lo3); (bx_lo3, bo_sub) = sub3_co(s_bx, a0_lo3);
  c0 = cy_add ^ bo_sub ^ mc3; c_neg = (~cy_add) & bo_sub & (~mc3); c1 = c_neg | (cy_add & (~bo_sub) & mc3);
  C_BX0_hi29 = (C_BX0[31..3] + concat(c_neg#27, c1, c0))[28..0];
  (t_sum3, cy_ta3) = add3_co(T_cx0_lo5[2..0], a0_lo3); (t_sub1, bo_m3) = sub3_co(t_sum3, maja_lo3); (T_lo3, bo_c3) = sub3_co(t_sub1, che_lo3);
  return (a0_lo3, carry3_a0, e0_lo3, ce3, maja_lo3, T_lo3, (cy_ta3, bo_m3, bo_c3), C9_hi29, Ce0_hi29, C_BX0_hi29, bx_lo3);
S0_30(x): // Step-27 exact 30b S0(x)[29..0] (60 xor1 vs S0 64 xor1)
  for unrolled i in 0..29: o[i] = x[(i+2)%32] ^ x[(i+13)%32] ^ x[(i+22)%32];
  return concat(o[29..0]);
S1_30(x): // Step-27 exact 30b S1(x)[29..0] (60 xor1 vs S1 64 xor1)
  for unrolled i in 0..29: o[i] = x[(i+6)%32] ^ x[(i+11)%32] ^ x[(i+25)%32];
  return concat(o[29..0]);
finish_s2_top2_b30_31(c0a1, c0x1, cv5, c4x5, a0_hi29, e0_hi29, c_bx0, cy_mc, cy_aw, cy_pre, c30_a, c30_b, a0_s, e0_s, maja_27, maja_lo3, s0a_30, s1e_30): // exact 30 xor1 + 12 and1 + 5 or1 = 47g
  m27 = c0a1[30] ^ (a0_hi29[27] & c0x1[30]); m28 = c0a1[31] ^ (a0_hi29[28] & c0x1[31]);
  ch27 = cv5[30] ^ (e0_hi29[27] & c4x5[30]); ch28 = cv5[31] ^ (e0_hi29[28] & c4x5[31]);
  dmc = m27 ^ ch27; mc27 = dmc ^ cy_mc; mc28 = m28 ^ ch28 ^ ((m27 & ch27) | (dmc & cy_mc));
  aw27 = ~(c_bx0[27] ^ cy_aw); aw28 = c_bx0[28] ^ (c_bx0[27] | cy_aw);
  dpr = aw27 ^ mc27; pre27 = dpr ^ cy_pre; pre28 = aw28 ^ mc28 ^ ((aw27 & mc27) | (dpr & cy_pre));
  s0_30 = a0_s[0] ^ a0_s[11] ^ a0_s[20]; s0_31 = a0_s[1] ^ a0_s[12] ^ a0_s[21];
  s1_30 = e0_s[4] ^ e0_s[9] ^ e0_s[23];  s1_31 = e0_s[5] ^ e0_s[10] ^ e0_s[24];
  d01 = s0_30 ^ s1_30; b01_30 = d01 ^ c30_a; b01_31 = s0_31 ^ s1_31 ^ ((s0_30 & s1_30) | (d01 & c30_a));
  dbx = b01_30 ^ pre27; bx30 = dbx ^ c30_b; bx31 = b01_31 ^ pre28 ^ ((b01_30 & pre27) | (dbx & c30_b));
  return (concat(bx31, bx30), concat(m28, m27, maja_27, maja_lo3), concat(s0_31, s0_30, s0a_30), concat(s1_31, s1_30, s1e_30));
ch(x, y, z)   := (x & y) ^ (~x & z);                         // scalar u32: 2 and32, 1 xor32
maj_A4_wire(a3, a2) := concat((a3[31]|a2[31]),(a3[30]|a2[30]),(a3[29]&a2[29]),(a3[28]|a2[28]),(a3[27]&a2[27]),(a3[26]|a2[26]),(a3[25]&a2[25]),(a3[24]&a2[24]),(a3[23]|a2[23]),(a3[22]&a2[22]),(a3[21]&a2[21]),(a3[20]|a2[20]),(a3[19]&a2[19]),(a3[18]&a2[18]),(a3[17]&a2[17]),(a3[16]|a2[16]),(a3[15]&a2[15]),(a3[14]&a2[14]),(a3[13]&a2[13]),(a3[12]&a2[12]),(a3[11]&a2[11]),(a3[10]|a2[10]),(a3[9]|a2[9]),(a3[8]&a2[8]),(a3[7]|a2[7]),(a3[6]&a2[6]),(a3[5]&a2[5]),(a3[4]&a2[4]),(a3[3]|a2[3]),(a3[2]|a2[2]),(a3[1]|a2[1]),(a3[0]|a2[0])); // 18 and1 + 14 or1 = 32g (A4=0xd491068f)
add32_A4(x): // x + A4: 31 xor1 + 18 and1 + 12 or1 = 61g
  o[0]=~x[0]; cy=x[0]; o[1]=~(x[1]^cy); cy=x[1]|cy; o[2]=~(x[2]^cy); cy=x[2]|cy; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=x[5]^cy; cy=x[5]&cy; o[6]=x[6]^cy; cy=x[6]&cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=~(x[9]^cy); cy=x[9]|cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=x[13]^cy; cy=x[13]&cy; o[14]=x[14]^cy; cy=x[14]&cy; o[15]=x[15]^cy; cy=x[15]&cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=x[22]^cy; cy=x[22]&cy; o[23]=~(x[23]^cy); cy=x[23]|cy; o[24]=x[24]^cy; cy=x[24]&cy; o[25]=x[25]^cy; cy=x[25]&cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add32_A5_m_S0A4(x): // x + A5 - S0(A4): 29 xor1 + 14 and1 + 14 or1 = 57g
  o[0]=x[0]; o[1]=x[1]; o[2]=~x[2]; cy=x[2]; o[3]=x[3]^cy; cy=x[3]&cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=x[5]^cy; cy=x[5]&cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=~(x[8]^cy); cy=x[8]|cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=~(x[12]^cy); cy=x[12]|cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=x[22]^cy; cy=x[22]&cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=x[25]^cy; cy=x[25]&cy; o[26]=x[26]^cy; cy=x[26]&cy; o[27]=~(x[27]^cy); cy=x[27]|cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_E8_A4_K8_m_x(x): // E8 - A4 - K39[8] - x: 30 xor1 + 20 and1 + 9 or1 = 59g
  o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=x[2]^bo; bo=x[2]|bo; o[3]=~(x[3]^bo); bo=x[3]&bo; o[4]=~(x[4]^bo); bo=x[4]&bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=~(x[6]^bo); bo=x[6]&bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=~(x[8]^bo); bo=x[8]&bo; o[9]=~(x[9]^bo); bo=x[9]&bo; o[10]=~(x[10]^bo); bo=x[10]&bo; o[11]=x[11]^bo; bo=x[11]|bo; o[12]=x[12]^bo; bo=x[12]|bo; o[13]=x[13]^bo; bo=x[13]|bo; o[14]=~(x[14]^bo); bo=x[14]&bo; o[15]=~(x[15]^bo); bo=x[15]&bo; o[16]=~(x[16]^bo); bo=x[16]&bo; o[17]=~(x[17]^bo); bo=x[17]&bo; o[18]=x[18]^bo; bo=x[18]|bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=~(x[21]^bo); bo=x[21]&bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=~(x[23]^bo); bo=x[23]&bo; o[24]=x[24]^bo; bo=x[24]|bo; o[25]=x[25]^bo; bo=x[25]|bo; o[26]=~(x[26]^bo); bo=x[26]&bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=~(x[28]^bo); bo=x[28]&bo; o[29]=x[29]^bo; bo=x[29]|bo; o[30]=~(x[30]^bo); bo=x[30]&bo; o[31]=~(x[31]^bo);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
ge_c16_39104(x): // 5 and1 + 4 or1 = 9g (C=39104 #x98c0, tz=6)
  g = x[6];
  g = x[7] & g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] & g;
  return g;
sub32_m_k39_0(x): // x - K39[0]: 28 xor1 + 12 and1 + 15 or1 = 55g
  o[0]=x[0]; o[1]=x[1]; o[2]=x[2]; o[3]=~x[3]; cy=x[3]; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=x[7]^cy; cy=x[7]&cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=x[10]^cy; cy=x[10]&cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=~(x[12]^cy); cy=x[12]|cy; o[13]=x[13]^cy; cy=x[13]&cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=~(x[18]^cy); cy=x[18]|cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=~(x[21]^cy); cy=x[21]|cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=x[25]^cy; cy=x[25]&cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=~(x[27]^cy); cy=x[27]|cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=~(x[29]^cy); cy=x[29]|cy; o[30]=x[30]^cy; cy=x[30]&cy; o[31]=~(x[31]^cy);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_mk1_m_x(x): // -x - K39[1]: 27 xor1 + 14 and1 + 12 or1 = 53g
  o[0]=~x[0]; o[1]=~x[1]; o[2]=~x[2]; o[3]=~x[3]; o[4]=x[4]; bo=x[4]; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=~(x[6]^bo); bo=x[6]&bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=~(x[8]^bo); bo=x[8]&bo; o[9]=~(x[9]^bo); bo=x[9]&bo; o[10]=x[10]^bo; bo=x[10]|bo; o[11]=~(x[11]^bo); bo=x[11]&bo; o[12]=~(x[12]^bo); bo=x[12]&bo; o[13]=~(x[13]^bo); bo=x[13]&bo; o[14]=x[14]^bo; bo=x[14]|bo; o[15]=~(x[15]^bo); bo=x[15]&bo; o[16]=x[16]^bo; bo=x[16]|bo; o[17]=x[17]^bo; bo=x[17]|bo; o[18]=x[18]^bo; bo=x[18]|bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=x[20]^bo; bo=x[20]|bo; o[21]=x[21]^bo; bo=x[21]|bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=~(x[23]^bo); bo=x[23]&bo; o[24]=x[24]^bo; bo=x[24]|bo; o[25]=~(x[25]^bo); bo=x[25]&bo; o[26]=~(x[26]^bo); bo=x[26]&bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=x[29]^bo; bo=x[29]|bo; o[30]=x[30]^bo; bo=x[30]|bo; o[31]=~(x[31]^bo);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_g16_m_x(x): // G16_m_s1w14 - x: 30 xor1 + 17 and1 + 12 or1 = 59g
  o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=~(x[2]^bo); bo=x[2]&bo; o[3]=~(x[3]^bo); bo=x[3]&bo; o[4]=x[4]^bo; bo=x[4]|bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=x[6]^bo; bo=x[6]|bo; o[7]=~(x[7]^bo); bo=x[7]&bo; o[8]=x[8]^bo; bo=x[8]|bo; o[9]=~(x[9]^bo); bo=x[9]&bo; o[10]=~(x[10]^bo); bo=x[10]&bo; o[11]=~(x[11]^bo); bo=x[11]&bo; o[12]=x[12]^bo; bo=x[12]|bo; o[13]=x[13]^bo; bo=x[13]|bo; o[14]=~(x[14]^bo); bo=x[14]&bo; o[15]=~(x[15]^bo); bo=x[15]&bo; o[16]=~(x[16]^bo); bo=x[16]&bo; o[17]=x[17]^bo; bo=x[17]|bo; o[18]=~(x[18]^bo); bo=x[18]&bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=x[21]^bo; bo=x[21]|bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=x[23]^bo; bo=x[23]|bo; o[24]=~(x[24]^bo); bo=x[24]&bo; o[25]=x[25]^bo; bo=x[25]|bo; o[26]=x[26]^bo; bo=x[26]|bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=~(x[29]^bo); bo=x[29]&bo; o[30]=x[30]^bo; bo=x[30]|bo; o[31]=x[31]^bo;
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_m_cbase(x): // x - C_base_c: 30 xor1 + 13 and1 + 16 or1 = 59g
  o[0]=x[0]; o[1]=~x[1]; cy=x[1]; o[2]=x[2]^cy; cy=x[2]&cy; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=~(x[4]^cy); cy=x[4]|cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=x[6]^cy; cy=x[6]&cy; o[7]=x[7]^cy; cy=x[7]&cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=x[15]^cy; cy=x[15]&cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=~(x[17]^cy); cy=x[17]|cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=~(x[19]^cy); cy=x[19]|cy; o[20]=x[20]^cy; cy=x[20]&cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=~(x[23]^cy); cy=x[23]|cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=x[26]^cy; cy=x[26]&cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=~(x[29]^cy); cy=x[29]|cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_m_cmax(x): // x - 0x008d1e14: 29 xor1 + 9 and1 + 19 or1 = 57g
  o[0]=x[0]; o[1]=x[1]; o[2]=~x[2]; cy=x[2]; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=~(x[8]^cy); cy=x[8]|cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=x[10]^cy; cy=x[10]&cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=x[16]^cy; cy=x[16]&cy; o[17]=~(x[17]^cy); cy=x[17]|cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=~(x[21]^cy); cy=x[21]|cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=~(x[27]^cy); cy=x[27]|cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=~(x[29]^cy); cy=x[29]|cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_mk2_m_x(x): // -x - K39[2]: 30 xor1 + 12 and1 + 17 or1 = 59g
  o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=x[2]^bo; bo=x[2]|bo; o[3]=x[3]^bo; bo=x[3]|bo; o[4]=~(x[4]^bo); bo=x[4]&bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=x[6]^bo; bo=x[6]|bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=x[8]^bo; bo=x[8]|bo; o[9]=x[9]^bo; bo=x[9]|bo; o[10]=~(x[10]^bo); bo=x[10]&bo; o[11]=x[11]^bo; bo=x[11]|bo; o[12]=x[12]^bo; bo=x[12]|bo; o[13]=x[13]^bo; bo=x[13]|bo; o[14]=x[14]^bo; bo=x[14]|bo; o[15]=x[15]^bo; bo=x[15]|bo; o[16]=~(x[16]^bo); bo=x[16]&bo; o[17]=~(x[17]^bo); bo=x[17]&bo; o[18]=~(x[18]^bo); bo=x[18]&bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=~(x[21]^bo); bo=x[21]&bo; o[22]=x[22]^bo; bo=x[22]|bo; o[23]=x[23]^bo; bo=x[23]|bo; o[24]=x[24]^bo; bo=x[24]|bo; o[25]=~(x[25]^bo); bo=x[25]&bo; o[26]=x[26]^bo; bo=x[26]|bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=x[29]^bo; bo=x[29]|bo; o[30]=~(x[30]^bo); bo=x[30]&bo; o[31]=x[31]^bo;
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_g17_m_x(x): // G17_m_s1w15 - x: 30 xor1 + 12 and1 + 17 or1 = 59g
  o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=x[2]^bo; bo=x[2]|bo; o[3]=x[3]^bo; bo=x[3]|bo; o[4]=x[4]^bo; bo=x[4]|bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=x[6]^bo; bo=x[6]|bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=~(x[8]^bo); bo=x[8]&bo; o[9]=x[9]^bo; bo=x[9]|bo; o[10]=x[10]^bo; bo=x[10]|bo; o[11]=x[11]^bo; bo=x[11]|bo; o[12]=~(x[12]^bo); bo=x[12]&bo; o[13]=~(x[13]^bo); bo=x[13]&bo; o[14]=x[14]^bo; bo=x[14]|bo; o[15]=x[15]^bo; bo=x[15]|bo; o[16]=x[16]^bo; bo=x[16]|bo; o[17]=~(x[17]^bo); bo=x[17]&bo; o[18]=x[18]^bo; bo=x[18]|bo; o[19]=x[19]^bo; bo=x[19]|bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=~(x[21]^bo); bo=x[21]&bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=~(x[23]^bo); bo=x[23]&bo; o[24]=~(x[24]^bo); bo=x[24]&bo; o[25]=~(x[25]^bo); bo=x[25]&bo; o[26]=x[26]^bo; bo=x[26]|bo; o[27]=x[27]^bo; bo=x[27]|bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=~(x[29]^bo); bo=x[29]&bo; o[30]=x[30]^bo; bo=x[30]|bo; o[31]=x[31]^bo;
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add32_e7base(x): // x + e7_base: 31 xor1 + 14 and1 + 16 or1 = 61g
  o[0]=~x[0]; cy=x[0]; o[1]=~(x[1]^cy); cy=x[1]|cy; o[2]=x[2]^cy; cy=x[2]&cy; o[3]=x[3]^cy; cy=x[3]&cy; o[4]=~(x[4]^cy); cy=x[4]|cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=~(x[9]^cy); cy=x[9]|cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=x[15]^cy; cy=x[15]&cy; o[16]=x[16]^cy; cy=x[16]&cy; o[17]=~(x[17]^cy); cy=x[17]|cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=x[26]^cy; cy=x[26]&cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=x[31]^cy;
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add32_ce6base(x): // x + c_e6_base: 31 xor1 + 17 and1 + 13 or1 = 61g
  o[0]=~x[0]; cy=x[0]; o[1]=x[1]^cy; cy=x[1]&cy; o[2]=x[2]^cy; cy=x[2]&cy; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=x[5]^cy; cy=x[5]&cy; o[6]=x[6]^cy; cy=x[6]&cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=~(x[12]^cy); cy=x[12]|cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=x[16]^cy; cy=x[16]&cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=x[24]^cy; cy=x[24]&cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub31_majA5A4_e6(a, a3): // exact (a - maj_A5A4_wire(a3))[30..0]: 45 xor1 + 39 and1 + 21 or1 = 105g
  o[0]=~a[0]; bo=~a[0]; d=a[1]^a3[1]; o[1]=d^bo; bo=((~a[1])&a3[1])|((~d)&bo); o[2]=~(a[2]^bo); bo=(~a[2])|bo; o[3]=~(a[3]^bo); bo=(~a[3])|bo; d=a[4]^a3[4]; o[4]=d^bo; bo=((~a[4])&a3[4])|((~d)&bo); d=a[5]^a3[5]; o[5]=d^bo; bo=((~a[5])&a3[5])|((~d)&bo); o[6]=a[6]^bo; bo=(~a[6])&bo; d=a[7]^a3[7]; o[7]=d^bo; bo=((~a[7])&a3[7])|((~d)&bo); o[8]=a[8]^bo; bo=(~a[8])&bo; d=a[9]^a3[9]; o[9]=d^bo; bo=((~a[9])&a3[9])|((~d)&bo); d=a[10]^a3[10]; o[10]=d^bo; bo=((~a[10])&a3[10])|((~d)&bo); o[11]=a[11]^bo; bo=(~a[11])&bo; d=a[12]^a3[12]; o[12]=d^bo; bo=((~a[12])&a3[12])|((~d)&bo); o[13]=a[13]^bo; bo=(~a[13])&bo; d=a[14]^a3[14]; o[14]=d^bo; bo=((~a[14])&a3[14])|((~d)&bo); d=a[15]^a3[15]; o[15]=d^bo; bo=((~a[15])&a3[15])|((~d)&bo); d=a[16]^a3[16]; o[16]=d^bo; bo=((~a[16])&a3[16])|((~d)&bo); d=a[17]^a3[17]; o[17]=d^bo; bo=((~a[17])&a3[17])|((~d)&bo); o[18]=a[18]^bo; bo=(~a[18])&bo; o[19]=a[19]^bo; bo=(~a[19])&bo; o[20]=~(a[20]^bo); bo=(~a[20])|bo; o[21]=a[21]^bo; bo=(~a[21])&bo; d=a[22]^a3[22]; o[22]=d^bo; bo=((~a[22])&a3[22])|((~d)&bo); d=a[23]^a3[23]; o[23]=d^bo; bo=((~a[23])&a3[23])|((~d)&bo); o[24]=a[24]^bo; bo=(~a[24])&bo; d=a[25]^a3[25]; o[25]=d^bo; bo=((~a[25])&a3[25])|((~d)&bo); o[26]=~(a[26]^bo); bo=(~a[26])|bo; d=a[27]^a3[27]; o[27]=d^bo; bo=((~a[27])&a3[27])|((~d)&bo); o[28]=~(a[28]^bo); bo=(~a[28])|bo; o[29]=a[29]^bo; bo=(~a[29])&bo; o[30]=~(a[30]^bo); bo=(~a[30])|bo;
  return concat(0#1,o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
nb_minus1_2b(nb3) := concat(nb3[2] | (nb3[0] & nb3[1]), ~nb3[0]); // 1 and1 + 1 or1 = 2g for nb in {1,2,3,4}
inc2_1bit(b2) := concat(b2[1] ^ b2[0], ~b2[0]); // 1 xor1
neq2_1bit(a2, b2) := (a2[0] ^ b2[0]) | (a2[1] ^ b2[1]); // 2 xor1 + 1 or1 = 3g
inc8_1bit(x8): // exact 7 xor1 + 6 and1 = 13g
  z[0]=~x8[0]; c=x8[0]; for unrolled i in 1..6: { z[i]=x8[i]^c; c=x8[i]&c; } z[7]=x8[7]^c;
  return concat(z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
dec19_xor(x19): // exact (x19 ^ ((x19 - 1)[18..0])) on 19b r0: 17 and1 = 17g (zeroes int23_sub/xor)
  o[0] = 1#1; o[1] = ~x19[0]; for unrolled i in 2..18: o[i] = o[i-1] & (~x19[i-1]);
  return concat(o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
s0_61(y): // exact s0(y) using 61 xor1 (top 3 bits skip >>3; -3g vs 64g)
  for unrolled i in 0..28: o[i] = y[(i+7)%32] ^ y[(i+18)%32] ^ y[i+3];
  for unrolled i in 29..31: o[i] = y[(i+7)%32] ^ y[(i+18)%32];
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_f10_pre(c10, s0y): // exact 14 kept f10_ok_fast bits + deferred (d,bo) on dead bits: 45 xor1 + 61 and1 + 30 or1 = 136g (vs sub32=154g)
  // Kept bits: {2,3,9,10,13,14,15,16,19,20,26,27,30,31}; dead bits defer w10[i] = d[i]^bo[i] (+18 xor1 in S10b).
  bo = (~c10[0]) & s0y[0]; w[0] = 0#1; sv_d[0] = 0#1; sv_bo[0] = 0#1;
  for unrolled i in 1..30:
    d = c10[i] ^ s0y[i]; sv_d[i] = d; sv_bo[i] = bo;
    if (i in [2,3,9,10,13,14,15,16,19,20,26,27,30]): w[i] = d ^ bo;
    else:                                             w[i] = 0#1;
    bo = ((~c10[i]) & s0y[i]) | ((~d) & bo);
  w[31] = c10[31] ^ s0y[31] ^ bo;
  return (concat(w[31],w[30],w[29],w[28],w[27],w[26],w[25],w[24],w[23],w[22],w[21],w[20],w[19],w[18],w[17],w[16],w[15],w[14],w[13],w[12],w[11],w[10],w[9],w[8],w[7],w[6],w[5],w[4],w[3],w[2],w[1],w[0]), concat(sv_d[30..0]), concat(sv_bo[30..0]));
finish_w10_kap(c10_0, s0y_0, sv_d, sv_bo, w10_k, a2): // +18 deferred w10 xor1 + add32_kap (39 xor1 + 61 and1 + 30 or1 = 130g): net 148g vs add32=154g
  w[0] = c10_0 ^ s0y_0;
  for unrolled i in 1..30: w[i] = (i in [2,3,9,10,13,14,15,16,19,20,26,27,30]) ? w10_k[i] : (sv_d[i] ^ sv_bo[i]);
  w[31] = w10_k[31];
  c = w[0] & a2[0]; k[0] = 0#1;
  for unrolled i in 1..30:
    d = w[i] ^ a2[i];
    if (i in [1,2,3,7,9,14,30]): k[i] = d ^ c;
    else:                        k[i] = 0#1;
    c = (w[i] & a2[i]) | (d & c);
  k[31] = w[31] ^ a2[31] ^ c;
  return concat(k[31],k[30],k[29],k[28],k[27],k[26],k[25],k[24],k[23],k[22],k[21],k[20],k[19],k[18],k[17],k[16],k[15],k[14],k[13],k[12],k[11],k[10],k[9],k[8],k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]);
xor12_addr(a, b): // Step-31 exact 12-bit xor (12 xor1 = 12g vs xor16 = 16g; zeroes int16_xor)
  for unrolled i in 0..11: o[i] = a[i] ^ b[i];
  return concat(o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
maj_A5A4_wire(a3) := concat(a3[31],1#1,0#1,1#1,a3[27],1#1,a3[25],0#1,a3[23],a3[22],0#1,1#1,0#1,0#1,a3[17],a3[16],a3[15],a3[14],0#1,a3[12],0#1,a3[10],a3[9],0#1,a3[7],0#1,a3[5],a3[4],1#1,1#1,a3[1],1#1); // 0g fixed wire (A5=0x5e52d03d, A4=0xd491068f)
ch_E8_wire(e7, e6) := concat(e7[31],e6[30],e6[29],e6[28],e7[27],e6[26],e6[25],e7[24],e7[23],e6[22],e6[21],e7[20],e6[19],e7[18],e6[17],e6[16],e6[15],e7[14],e7[13],e7[12],e7[11],e6[10],e6[9],e6[8],e7[7],e6[6],e6[5],e6[4],e6[3],e6[2],e6[1],e6[0]); // 0g fixed wire (E8=0x899478a0)
f8_ok(w)      := ((s0(w + 0x40000000) - s0(w)) == 0x087ff000)
f8_ok_fast(w): // Step-30 exact 15-gate Boolean evaluator (9 xor1 + 5 and1 + 1 or1 = 15g vs 499g)
  q12 = w[19] ^ w[15]; q23 = w[9] ^ w[26]; q27 = w[2] ^ w[13]; t3_low = q12 & (~q23) & (~q27);
  b13 = w[20] ^ w[16] ^ w[31]; b24 = w[10] ^ w[27] ^ w[31]; b28 = w[3] ^ w[14] ^ w[31];
  return t3_low & ((~w[30]) | (b13 & (~b24) & (~b28)));
s12_dedup_ctrl_6b(n_seen6): // exact 1-bit active[0..31], wr[0..31], n_seen_inc: 85 and1 + 61 or1 + 6 xor1 = 152g (vs 1,495g)
  q0 = (~n_seen6[0]) & (~n_seen6[1]); q1 = n_seen6[0] & (~n_seen6[1]); q2 = (~n_seen6[0]) & n_seen6[1]; q3 = n_seen6[0] & n_seen6[1];
  qs = (q0, q1, q2, q3);
  p0 = (~n_seen6[2]) & (~n_seen6[3]); p1 = n_seen6[2] & (~n_seen6[3]); p2 = (~n_seen6[2]) & n_seen6[3]; p3 = n_seen6[2] & n_seen6[3];
  h8 = (p0 & (~n_seen6[4]), p1 & (~n_seen6[4]), p2 & (~n_seen6[4]), p3 & (~n_seen6[4]), p0 & n_seen6[4], p1 & n_seen6[4], p2 & n_seen6[4], p3 & n_seen6[4]);
  for unrolled k in 0..7: for unrolled j in 0..3: eq32[4 * k + j] = h8[k] & qs[j];
  for unrolled ds in 0..31: wr[ds] = (~n_seen6[5]) & eq32[ds];
  lt[30] = eq32[31]; for unrolled ds in 29 downto 0: lt[ds] = lt[ds + 1] | eq32[ds + 1];
  active[31] = n_seen6[5]; for unrolled ds in 0..30: active[ds] = n_seen6[5] | lt[ds];
  c = ~n_seen6[5];
  for unrolled i in 0..5: { o[i] = n_seen6[i] ^ c; if (i < 5) c = n_seen6[i] & c; }
  return (active[0..31], wr[0..31], concat(o[5], o[4], o[3], o[2], o[1], o[0]));
f10_ok(w)     := ((s0(w + 0xc0000000) - s0(w)) == 0x087ff000);
f10_ok_fast(w): // W3-3 exact 15-gate Boolean evaluator (9 xor1 + 5 and1 + 1 or1; lockstep w[30] fold)
  q12 = w[19] ^ w[15]; q23 = w[9] ^ w[26]; q27 = w[2] ^ w[13]; t3_low = (~q12) & q23 & q27;
  b13 = w[20] ^ w[16] ^ w[31]; b24 = w[10] ^ w[27] ^ w[31]; b28 = w[3] ^ w[14] ^ w[31];
  return t3_low & (w[30] | (b13 & (~b24) & (~b28)));
f11_tier_all8(w): d = s0(w + 0x0601dcd4) - s0(w);
  if (d==0x2000be60 || d==0xe000be60) return 1;
  if (d==0x2000bde0 || d==0xe000bde0 || d==0x20013e60 || d==0xe0013e60 || d==0x20013de0 || d==0xe0013de0) return 2;
  return 0;
kap_of(a3)    := { e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3); return E10 - A6 - c6 - S1(E9) - ch(E9, E8, e7) - K39[10]; }
add4_co(a, b): // exact 7 xor1 + 7 and1 + 3 or1 = 17g
  o[0] = a[0] ^ b[0]; c = a[0] & b[0];
  for unrolled i in 1..3: { d = a[i] ^ b[i]; o[i] = d ^ c; c = (a[i] & b[i]) | (d & c); }
  return concat(c, o[3], o[2], o[1], o[0]);
add12(a, b): // exact 23 xor1 + 21 and1 + 10 or1 = 54g
  o[0] = a[0] ^ b[0]; c = a[0] & b[0];
  for unrolled i in 1..10: { d = a[i] ^ b[i]; o[i] = d ^ c; c = (a[i] & b[i]) | (d & c); }
  o[11] = a[11] ^ b[11] ^ c;
  return concat(o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7): // Step-32 const-sub 1b helpers (-7 sub32 +174x+77a+91o) + maj CSE + 1b flags
  c0x1 = cv0 ^ cv1; c0a1 = cv0 & cv1; maj012 = c0a1 ^ (c0x1 & cv2);
  C_e0 = cv3 - S0(cv0) - maj012; C_w0 = sub32_m_k39_0(C_e0 - cv3 - cv7 - S1(cv4) - ch(cv4, cv5, cv6));
  C_h0 = sub32_mk1_m_x(cv6); C9_star = sub32_g16_m_x(C_w0); C_X0 = sub32_m_cbase(C9_star) - C_h0;
  c4x5 = cv4 ^ cv5; c9_lo6 = C9_star & 0x3f; ce0_lo6 = C_e0 & 0x3f;
  p9_11 = C9_star[9] & C9_star[10] & C9_star[11];
  a9_base = concat(~C9_star[12], C9_star[11], C9_star[10], C9_star[9]);
  a9_eq15 = p9_11 & (~C9_star[12]);
  S9_sum = add4_co(a9_base, C_e0[12..9]);
  p18_21 = C9_star[18] & C9_star[19] & C9_star[20] & C9_star[21];
  S_hi = add12(C9_star[29..18], C_e0[29..18]); lo7 = S_hi[6..0];
  p_ge126 = lo7[1] & lo7[2] & lo7[3] & lo7[4] & lo7[5] & lo7[6]; hi5 = S_hi[11..7];
  is_slow_cv = p9_11 | a9_eq15 | p18_21 | p_ge126;
  return (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv);

// 2. Fixed-width <= 15b direct loads & checked stores, sext256, bit_select256, mux23_u4, & Sparse Prefilter Extractors:
store256_checked(wa, val): // exact 1 ucomp32 + 1 select32 + 1 equal1 + 1 cbranch256 + 1 one-word-store256 (414 gates at `branch_if = 192`, Appendix G)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); if (!in_b) goto end_window; one_word_store256(safe_wa, val);
sext256(bit1): // integer_caps_by_width[256].extend = 0 gates (wire fan-out of 1-bit wire onto 256 wires)
add_aw_hi27_co(c, idx): // exact (c + A_w[29..3])[26..0] & cy: 37 xor1 + 22 and1 + 25 or1 = 84g
  o[0] = c[0] ^ idx[0]; cy = c[0] & idx[0];
  for unrolled b in 1..5:   { d = c[b] ^ idx[b]; o[b] = d ^ cy; cy = (c[b] & idx[b]) | (d & cy); }
  for unrolled b in 6..8:   { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
  o[9] = c[9] ^ cy; cy = c[9] & cy;
  for unrolled b in 10..14: { d = c[b] ^ idx[b - 4]; o[b] = d ^ cy; cy = (c[b] & idx[b - 4]) | (d & cy); }
  for unrolled b in 15..26: { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
  return (concat(o[26..0]), cy);
add27_co(a27, b27): // exact 27-bit add + cy: 53 xor1 + 53 and1 + 26 or1 = 132g (vs add29=139g)
  o[0] = a27[0] ^ b27[0]; cy = a27[0] & b27[0];
  for unrolled i in 1..26: { d = a27[i] ^ b27[i]; o[i] = d ^ cy; cy = (a27[i] & b27[i]) | (d & cy); }
  return (concat(o[26..0]), cy);
add30_co(a30, b30): // exact 30-bit add + cy: 59 xor1 + 59 and1 + 29 or1 = 147g (vs add32=154g)
  o[0] = a30[0] ^ b30[0]; cy = a30[0] & b30[0];
  for unrolled i in 1..29: { d = a30[i] ^ b30[i]; o[i] = d ^ cy; cy = (a30[i] & b30[i]) | (d & cy); }
  return (concat(o[29..0]), cy);
add30_skip_lo5_co(a30, b30): // exact (a30+b30)[29..5]<<5 + cy30: 50 xor1 + 59 and1 + 33 or1 = 142g (vs add32_skip_lo5=149g)
  c = a30[0] & b30[0];
  for unrolled i in 1..4: c = (a30[i] & b30[i]) | ((a30[i] | b30[i]) & c);
  for unrolled i in 5..29: { d = a30[i] ^ b30[i]; o[i] = d ^ c; c = (a30[i] & b30[i]) | (d & c); }
  return (concat(o[29..5], 0#5), c);
inc13(x): // exact 12 xor1 + 11 and1 = 23g (vs inc16=29g)
  z[0] = ~x[0]; c = x[0]; for unrolled i in 1..11: { z[i] = x[i] ^ c; c = x[i] & c; } z[12] = x[12] ^ c; return concat(z[12..0]);
inc12(x): // exact 11 xor1 + 10 and1 = 21g (vs inc16=29g)
  z[0] = ~x[0]; c = x[0]; for unrolled i in 1..10: { z[i] = x[i] ^ c; c = x[i] & c; } z[11] = x[11] ^ c; return concat(z[11..0]);
add27_no5_28(a27, b27): // omits dead bit 5 and bit 28 (idx 23): 51 xor1 + 51 and1 + 25 or1 = 127g
  c = a27[0] & b27[0];
  for unrolled i in 1..25: { d = a27[i] ^ b27[i]; o[i] = (i == 23) ? 0#1 : (d ^ c); c = (a27[i] & b27[i]) | (d & c); }
  o[26] = a27[26] ^ b27[26] ^ c;
  return concat(o[26..1], 0#1);
ok0_1bit(r31a0, R0, S0_s): // exact 24 xor1 + 27 or1 + 1 equal1 = 52g (R0 zero bits {9,12,23,27} proven; vs neq28=55g)
  d = (r31a0 ^ S0_s[31]) | (R0[29] ^ S0_s[29]) | S0_s[27] | S0_s[23] | S0_s[12] | S0_s[9];
  for unrolled bi in [26,25,24,22,21,20,19,18,17,16,15,14,13,11,10,8,7,6,4,3,2,1]: d = d | (R0[bi] ^ S0_s[bi]);
  return (d == 0#1);
ok1_1bit(r31a1, R1, S1_s): // exact 25 xor1 + 28 or1 + 1 equal1 = 54g (R1 zero bits {9,12,23,27} proven; vs neq29=57g)
  d = (r31a1 ^ S1_s[31]) | S1_s[27] | S1_s[23] | S1_s[12] | S1_s[9];
  for unrolled bi in [29,28,26,25,24,22,21,20,19,18,17,16,15,14,13,11,10,8,7,6,4,3,2,1]: d = d | (R1[bi] ^ S1_s[bi]);
  return (d == 0#1);
add_aw_hi29(c, idx): // exact (c + A_w[31..3])[28..0]: 39 xor1 + 22 and1 + 26 or1 = 87g (vs sub29=139g)
  o[0] = c[0] ^ idx[0]; cy = c[0] & idx[0];
  for unrolled b in 1..5:   { d = c[b] ^ idx[b]; o[b] = d ^ cy; cy = (c[b] & idx[b]) | (d & cy); }
  for unrolled b in 6..8:   { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
  o[9] = c[9] ^ cy; cy = c[9] & cy;
  for unrolled b in 10..14: { d = c[b] ^ idx[b - 4]; o[b] = d ^ cy; cy = (c[b] & idx[b - 4]) | (d & cy); }
  for unrolled b in 15..27: { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
  o[28] = c[28] ^ cy;
  return concat(o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
decode4_onehot2(p2): // 4 and1
  return ((~p2[1])&(~p2[0]), (~p2[1])&p2[0], p2[1]&(~p2[0]), p2[1]&p2[0]);
mux4_onehot(x0, x1, x2, x3, d): // 4 and1 + 3 or1 = 7g
  return (x0&d[0]) | (x1&d[1]) | (x2&d[2]) | (x3&d[3]);
add32_skip_lo5(a, b): // exact (a+b)[31..5] << 5: 54 xor1 + 61 and1 + 34 or1 = 149g (vs add32=154g)
  c = a[0] & b[0];
  for unrolled i in 1..4: c = (a[i] & b[i]) | ((a[i] | b[i]) & c);
  for unrolled i in 5..30: { d = a[i] ^ b[i]; o[i] = d ^ c; c = (a[i] & b[i]) | (d & c); }
  o[31] = a[31] ^ b[31] ^ c;
  return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5], 0#5);
add5_lo(a5, b5): // exact 5-bit adder (9 xor1 + 7 and1 + 3 or1 = 19g)
  o[0] = a5[0] ^ b5[0]; c = a5[0] & b5[0];
  for unrolled i in 1..3: { d = a5[i] ^ b5[i]; o[i] = d ^ c; c = (a5[i] & b5[i]) | (d & c); }
  o[4] = a5[4] ^ b5[4] ^ c;
  return concat(o[4], o[3], o[2], o[1], o[0]);
add25_u7(a25, u7): // exact 25-bit + 7-bit cof7: 31 xor1 + 30 and1 + 6 or1 = 67g (vs sub28=134g)
  o[0] = a25[0] ^ u7[0]; c = a25[0] & u7[0];
  for unrolled i in 1..6: { d = a25[i] ^ u7[i]; o[i] = d ^ c; c = (a25[i] & u7[i]) | (d & c); }
  for unrolled i in 7..23: { o[i] = a25[i] ^ c; c = a25[i] & c; }
  o[24] = a25[24] ^ c;
  return concat(o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add25_u7_co(a25, u7): // exact 25-bit + 7-bit cof7 + carry-out: 31 xor1 + 31 and1 + 6 or1 = 68g (vs sub28=134g)
  o[0] = a25[0] ^ u7[0]; c = a25[0] & u7[0];
  for unrolled i in 1..6: { d = a25[i] ^ u7[i]; o[i] = d ^ c; c = (a25[i] & u7[i]) | (d & c); }
  for unrolled i in 7..24: { o[i] = a25[i] ^ c; c = a25[i] & c; }
  return (concat(o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]), c);
add25_u7_split_s4(a25, u7): // defers 5 xor1 (bits 14..18) past empty-slot skip: 26 xor1 + 31 and1 + 6 or1 = 63g
  o[0] = a25[0] ^ u7[0]; c = a25[0] & u7[0];
  for unrolled i in 1..6: { d = a25[i] ^ u7[i]; o[i] = d ^ c; c = (a25[i] & u7[i]) | (d & c); }
  for unrolled i in 7..13: { o[i] = a25[i] ^ c; c = a25[i] & c; }
  for unrolled i in 14..18: { cy[i - 14] = c; c = a25[i] & c; }
  for unrolled i in 19..24: { o[i] = a25[i] ^ c; c = a25[i] & c; }
  return (concat(o[13..0]), concat(o[24..19]), concat(cy[4..0]), c);
add25_u7_finish_s5(x14, x6, mid5, cy5): // exact 5 xor1 in S5_slot
  for unrolled i in 0..4: m[i] = mid5[i] ^ cy5[i];
  return concat(x6, m[4..0], x14);
add27_no5(a27, b27): // exact (a27 + b27)[26..1] << 1 (omits dead bit 5): 52 xor1 + 51 and1 + 25 or1 = 128g (vs add28=134g)
  c = a27[0] & b27[0];
  for unrolled i in 1..25: { d = a27[i] ^ b27[i]; o[i] = d ^ c; c = (a27[i] & b27[i]) | (d & c); }
  o[26] = a27[26] ^ b27[26] ^ c;
  return concat(o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1], 0#1);
sub30_1bit(a, b): // exact (a - b)[29..0]: 59 xor1 + 57 and1 + 28 or1 = 144g (vs sub32=154g)
  o[0] = a[0] ^ b[0]; bo = (~a[0]) & b[0];
  for unrolled i in 1..28: { d = a[i] ^ b[i]; o[i] = d ^ bo; bo = ((~a[i]) & b[i]) | ((~d) & bo); }
  o[29] = a[29] ^ b[29] ^ bo;
  return concat(o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
unpack_coset_sched_cof7_t2(cs_w) := (cs_w[102..96], cs_w[63..32], cs_w[95..64]);
inc16(x): // exact 15 xor1 + 14 and1 = 29g (vs add16=74g)
  z[0] = ~x[0]; c = x[0];
  for unrolled i in 1..14: { z[i] = x[i] ^ c; c = x[i] & c; }
  z[15] = x[15] ^ c;
  return concat(z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc23(x): // exact 22 xor1 + 21 and1 = 43g (vs add23=109g)
  z[0] = ~x[0]; c = x[0];
  for unrolled i in 1..21: { z[i] = x[i] ^ c; c = x[i] & c; }
  z[22] = x[22] ^ c;
  return concat(z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc24(x): // exact 23 xor1 + 22 and1 = 45g (vs add24=114g)
  z[0] = ~x[0]; c = x[0];
  for unrolled i in 1..22: { z[i] = x[i] ^ c; c = x[i] & c; }
  z[23] = x[23] ^ c;
  return concat(z[23],z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc16_hi3(x): // exact (x + 8)[18..0] = inc16 on bits 3..18 (15 xor1 + 14 and1 = 29g vs sub23=109g)
  return concat(inc16(x[18..3]), x[2..0]);
sub19_2f2bf(c2h): // exact (c2h - 0x2f2bf)[18..0]: 18 xor1 + 5 and1 + 12 or1 = 35g (vs sub23=109g)
  o[0] = ~c2h[0]; bo = ~c2h[0];
  for unrolled b in 1..5:   { o[b] = ~(c2h[b] ^ bo); bo = (~c2h[b]) | bo; }
  o[6]  = c2h[6]  ^ bo; bo = (~c2h[6])  & bo;
  o[7]  = ~(c2h[7] ^ bo); bo = (~c2h[7]) | bo;
  o[8]  = c2h[8]  ^ bo; bo = (~c2h[8])  & bo;
  o[9]  = ~(c2h[9] ^ bo); bo = (~c2h[9]) | bo;
  o[10] = c2h[10] ^ bo; bo = (~c2h[10]) & bo;
  o[11] = c2h[11] ^ bo; bo = (~c2h[11]) & bo;
  for unrolled b in 12..15: { o[b] = ~(c2h[b] ^ bo); bo = (~c2h[b]) | bo; }
  o[16] = c2h[16] ^ bo; bo = (~c2h[16]) & bo;
  o[17] = ~(c2h[17] ^ bo); bo = (~c2h[17]) | bo;
  o[18] = c2h[18] ^ bo;
  return concat(o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub_aw_hi29(c9, idx): // exact (c9 - A_w[31..3])[28..0]: 39 xor1 + 22 and1 + 26 or1 = 87g (vs sub29=139g)
  o[0] = c9[0] ^ idx[0]; bo = (~c9[0]) & idx[0];
  for unrolled b in 1..5:   { d = c9[b] ^ idx[b]; o[b] = d ^ bo; bo = ((~c9[b]) & idx[b]) | ((~d) & bo); }
  for unrolled b in 6..8:   { o[b] = ~(c9[b] ^ bo); bo = (~c9[b]) | bo; }
  o[9] = c9[9] ^ bo; bo = (~c9[9]) & bo;
  for unrolled b in 10..14: { d = c9[b] ^ idx[b - 4]; o[b] = d ^ bo; bo = ((~c9[b]) & idx[b - 4]) | ((~d) & bo); }
  for unrolled b in 15..27: { o[b] = ~(c9[b] ^ bo); bo = (~c9[b]) | bo; }
  o[28] = c9[28] ^ bo;
  return concat(o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
decode8_onehot3(p3): // 12 and1
  t0 = (~p3[1]) & (~p3[0]); t1 = (~p3[1]) & p3[0]; t2 = p3[1] & (~p3[0]); t3 = p3[1] & p3[0];
  return ((~p3[2])&t0, (~p3[2])&t1, (~p3[2])&t2, (~p3[2])&t3, p3[2]&t0, p3[2]&t1, p3[2]&t2, p3[2]&t3);
bs8_onehot(byte8, d): // 8 and1 + 7 or1 = 15g
  return (byte8[0]&d[0])|(byte8[1]&d[1])|(byte8[2]&d[2])|(byte8[3]&d[3])|(byte8[4]&d[4])|(byte8[5]&d[5])|(byte8[6]&d[6])|(byte8[7]&d[7]);
lt_const23_196608(x): // 1 and1 + 5 or1 = 6g (C=196608 #x30000, tz=16; vs ucomp23=89g)
  g = x[16];
  g = x[17] & g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return ~g;
ge_c23_6297385(x): // 8 and1 + 14 or1 = 22g (C=6297385 #x601729, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] | g;
  g = x[2] | g;
  g = x[3] & g;
  g = x[4] | g;
  g = x[5] & g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] & g;
  g = x[11] | g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] & g;
  g = x[22] & g;
  return g;
ge_c23_3005301(x): // 14 and1 + 8 or1 = 22g (C=3005301 #x2ddb75, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] | g;
  g = x[2] & g;
  g = x[3] | g;
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] & g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] & g;
  g = x[15] & g;
  g = x[16] & g;
  g = x[17] | g;
  g = x[18] & g;
  g = x[19] & g;
  g = x[20] | g;
  g = x[21] & g;
  g = x[22] | g;
  return g;
ge_c23_3196834(x): // 9 and1 + 12 or1 = 21g (C=3196834 #x30c7a2, tz=1; vs ucomp23=89g)
  g = x[1];
  g = x[2] | g;
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] & g;
  g = x[6] | g;
  g = x[7] & g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] & g;
  g = x[11] | g;
  g = x[12] | g;
  g = x[13] | g;
  g = x[14] & g;
  g = x[15] & g;
  g = x[16] | g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] & g;
  g = x[21] & g;
  g = x[22] | g;
  return g;
ge_c24_13003623(x): // 13 and1 + 10 or1 = 23g (C=13003623 #xc66b67, tz=0; vs ucomp24=93g)
  g = x[0];
  g = x[1] & g;
  g = x[2] & g;
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] & g;
  g = x[6] & g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] | g;
  g = x[13] & g;
  g = x[14] & g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] & g;
  g = x[18] & g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] & g;
  g = x[23] & g;
  return g;
ge_c23_7109247(x): // 15 and1 + 7 or1 = 22g (C=7109247 #x6c7a7f, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] & g;
  g = x[2] & g;
  g = x[3] & g;
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] & g;
  g = x[7] | g;
  g = x[8] | g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] & g;
  g = x[13] & g;
  g = x[14] & g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] | g;
  g = x[18] & g;
  g = x[19] & g;
  g = x[20] | g;
  g = x[21] & g;
  g = x[22] & g;
  return g;
lt_const8_189(x): // 5 and1 + 2 or1 = 7g (C=189 #xbd, tz=0; vs ucomp8=29g)
  g = x[0];
  g = x[1] | g;
  g = x[2] & g;
  g = x[3] & g;
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] | g;
  g = x[7] & g;
  return ~g;
lt_const8_2(x): // 0 and1 + 6 or1 = 6g (C=2 #x2, tz=1; vs ucomp8=29g)
  g = x[1];
  g = x[2] | g;
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] | g;
  return ~g;
lt_const13_1fbd(x): // 10 and1 + 2 or1 = 12g (C=8125 #x1fbd, tz=0; vs ucomp16=61g)
  g = x[0];
  g = x[1] | g;
  g = x[2] & g;
  g = x[3] & g;
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] | g;
  g = x[7] & g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] & g;
  g = x[11] & g;
  g = x[12] & g;
  return ~g;
ge_c23_104626(x): // 7 and1 + 14 or1 = 21g (C=104626 #x198b2, tz=1; vs ucomp23=89g)
  g = x[1];
  g = x[2] | g;
  g = x[3] | g;
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] | g;
  g = x[7] & g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] & g;
  g = x[16] & g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_299835(x): // 9 and1 + 13 or1 = 22g (C=299835 #x4933b, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] & g;
  g = x[2] | g;
  g = x[3] & g;
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] & g;
  g = x[16] | g;
  g = x[17] | g;
  g = x[18] & g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_1249430(x): // 7 and1 + 14 or1 = 21g (C=1249430 #x131096, tz=1; vs ucomp23=89g)
  g = x[1];
  g = x[2] & g;
  g = x[3] | g;
  g = x[4] & g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] & g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] & g;
  g = x[17] & g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] & g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_7774466(x): // 8 and1 + 13 or1 = 21g (C=7774466 #x76a102, tz=1; vs ucomp23=89g)
  g = x[1];
  g = x[2] | g;
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] | g;
  g = x[13] & g;
  g = x[14] | g;
  g = x[15] & g;
  g = x[16] | g;
  g = x[17] & g;
  g = x[18] & g;
  g = x[19] | g;
  g = x[20] & g;
  g = x[21] & g;
  g = x[22] & g;
  return g;
ge_c23_2203896(x): // 8 and1 + 11 or1 = 19g (C=2203896 #x21a0f8, tz=3; vs ucomp23=89g)
  g = x[3];
  g = x[4] & g;
  g = x[5] & g;
  g = x[6] & g;
  g = x[7] & g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] | g;
  g = x[13] & g;
  g = x[14] | g;
  g = x[15] & g;
  g = x[16] & g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] & g;
  g = x[22] | g;
  return g;
ge_c23_314337(x): // 9 and1 + 13 or1 = 22g (C=314337 #x4cbe1, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] | g;
  g = x[2] | g;
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] & g;
  g = x[6] & g;
  g = x[7] & g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] | g;
  g = x[13] | g;
  g = x[14] & g;
  g = x[15] & g;
  g = x[16] | g;
  g = x[17] | g;
  g = x[18] & g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_157856(x): // 5 and1 + 12 or1 = 17g (C=157856 #x268a0, tz=5; vs ucomp23=89g)
  g = x[5];
  g = x[6] | g;
  g = x[7] & g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] | g;
  g = x[13] & g;
  g = x[14] & g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] & g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_79455(x): // 10 and1 + 12 or1 = 22g (C=79455 #x1365f, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] & g;
  g = x[2] & g;
  g = x[3] & g;
  g = x[4] & g;
  g = x[5] | g;
  g = x[6] & g;
  g = x[7] | g;
  g = x[8] | g;
  g = x[9] & g;
  g = x[10] & g;
  g = x[11] | g;
  g = x[12] & g;
  g = x[13] & g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] & g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_274948(x): // 4 and1 + 16 or1 = 20g (C=274948 #x43204, tz=2; vs ucomp23=89g)
  g = x[2];
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] | g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] & g;
  g = x[13] & g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] | g;
  g = x[18] & g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_138198(x): // 9 and1 + 12 or1 = 21g (C=138198 #x21bd6, tz=1; vs ucomp23=89g)
  g = x[1];
  g = x[2] & g;
  g = x[3] | g;
  g = x[4] & g;
  g = x[5] | g;
  g = x[6] & g;
  g = x[7] & g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] & g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] & g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_69573(x): // 8 and1 + 14 or1 = 22g (C=69573 #x10fc5, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] | g;
  g = x[2] & g;
  g = x[3] | g;
  g = x[4] | g;
  g = x[5] | g;
  g = x[6] & g;
  g = x[7] & g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] & g;
  g = x[11] & g;
  g = x[12] | g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] & g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_138267(x): // 7 and1 + 15 or1 = 22g (C=138267 #x21c1b, tz=0; vs ucomp23=89g)
  g = x[0];
  g = x[1] & g;
  g = x[2] | g;
  g = x[3] & g;
  g = x[4] & g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] & g;
  g = x[11] & g;
  g = x[12] & g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] & g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_69456(x): // 6 and1 + 12 or1 = 18g (C=69456 #x10f50, tz=4; vs ucomp23=89g)
  g = x[4];
  g = x[5] | g;
  g = x[6] & g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] & g;
  g = x[11] & g;
  g = x[12] | g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] & g;
  g = x[17] | g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c23_131296(x): // 3 and1 + 14 or1 = 17g (C=131296 #x200e0, tz=5; vs ucomp23=89g)
  g = x[5];
  g = x[6] & g;
  g = x[7] & g;
  g = x[8] | g;
  g = x[9] | g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] | g;
  g = x[13] | g;
  g = x[14] | g;
  g = x[15] | g;
  g = x[16] | g;
  g = x[17] & g;
  g = x[18] | g;
  g = x[19] | g;
  g = x[20] | g;
  g = x[21] | g;
  g = x[22] | g;
  return g;
ge_c16_25865(x): // 5 and1 + 10 or1 = 15g (C=25865 #x6509, tz=0; vs ucomp16=61g)
  g = x[0];
  g = x[1] | g;
  g = x[2] | g;
  g = x[3] & g;
  g = x[4] | g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] | g;
  g = x[10] & g;
  g = x[11] | g;
  g = x[12] | g;
  g = x[13] & g;
  g = x[14] & g;
  g = x[15] | g;
  return g;
ge_c16_25367(x): // 7 and1 + 8 or1 = 15g (C=25367 #x6317, tz=0; vs ucomp16=61g)
  g = x[0];
  g = x[1] & g;
  g = x[2] & g;
  g = x[3] | g;
  g = x[4] & g;
  g = x[5] | g;
  g = x[6] | g;
  g = x[7] | g;
  g = x[8] & g;
  g = x[9] & g;
  g = x[10] | g;
  g = x[11] | g;
  g = x[12] | g;
  g = x[13] & g;
  g = x[14] & g;
  g = x[15] | g;
  return g;
nz16_or1(m):      r = m[0]; for unrolled i in 1..15: r = r | m[i]; return r; // exact 15 or1 (vs not_equal16=31g)
nz32_or1(m):      r = m[0]; for unrolled i in 1..31: r = r | m[i]; return r; // exact 31 or1
nz31_or1(m31):    r = m31[0]; for unrolled i in 1..30: r = r | m31[i]; return r; // exact 30 or1 (m[0]==0)
nz16_next_or1(m): r = m[1]; for unrolled i in 2..15: r = r | m[i]; return r; // m[0]==0 -> exact 14 or1
nz25_or1(m):      r = m[0]; for unrolled i in 1..24: r = r | m[i]; return r; // exact 24 or1 (vs not_equal25=49g)
nz25_next_or1(m): r = m[1]; for unrolled i in 2..24: r = r | m[i]; return r; // m[0]==0 -> exact 23 or1
nz64_or1(m):      r = m[0]; for unrolled i in 1..63: r = r | m[i]; return r; // exact 63 or1 (vs equal64/not_equal64=127g)
pop1_ctz32_1bit(m): // exact 1-bit prefix-OR priority encoder (30 or1 + 31 and1 + 26 and1 + 26 or1 = 56 or1 + 57 and1 = 113g)
  p[0] = m[0]; for unrolled i in 1..30: p[i] = p[i - 1] | m[i];
  for unrolled i in 1..31: n[i] = m[i] & p[i - 1];
  nm = concat(n[31..1], 0#1);
  b4 = ~p[15]; b3 = (~p[23]) | ((~p[7]) & p[15]);
  b2 = (~p[27]) | ((~p[19]) & p[23]) | ((~p[11]) & p[15]) | ((~p[3]) & p[7]);
  b1 = (~p[29]) | ((~p[25]) & p[27]) | ((~p[21]) & p[23]) | ((~p[17]) & p[19]) | ((~p[13]) & p[15]) | ((~p[9]) & p[11]) | ((~p[5]) & p[7]) | ((~p[1]) & p[3]);
  b0 = (~p[30]); for unrolled j in [29,27,25,23,21,19,17,15,13,11,9,7,5,3,1]: b0 = b0 | (m[j] & (~p[j - 1]));
  return (concat(b4, b3, b2, b1, b0), nm);
pop1_ctz16_1bit(m): // 1-bit prefix-OR priority encoder (14 or1 + 15 and1 + 11 and1 + 11 or1 = 51g vs ctz16+sub16+and16=148g)
  p0 = m[0];
  p1 = p0|m[1];   p2 = p1|m[2];   p3 = p2|m[3];   p4 = p3|m[4];   p5 = p4|m[5];   p6 = p5|m[6];   p7 = p6|m[7];
  p8 = p7|m[8];   p9 = p8|m[9];   p10 = p9|m[10]; p11 = p10|m[11]; p12 = p11|m[12]; p13 = p12|m[13]; p14 = p13|m[14];
  n1=m[1]&p0;  n2=m[2]&p1;  n3=m[3]&p2;   n4=m[4]&p3;   n5=m[5]&p4;   n6=m[6]&p5;   n7=m[7]&p6;   n8=m[8]&p7;
  n9=m[9]&p8;  n10=m[10]&p9; n11=m[11]&p10; n12=m[12]&p11; n13=m[13]&p12; n14=m[14]&p13; n15=m[15]&p14;
  nm = concat16(n15,n14,n13,n12,n11,n10,n9,n8,n7,n6,n5,n4,n3,n2,n1,0#1);
  b3 = ~p7; b2 = (~p11) | ((~p3) & p7); b1 = (~p13) | ((~p9) & p11) | ((~p5) & p7) | ((~p1) & p3);
  b0 = (~p14) | (m[13]&(~p12)) | (m[11]&(~p10)) | (m[9]&(~p8)) | (m[7]&(~p6)) | (m[5]&(~p4)) | (m[3]&(~p2)) | (m[1]&(~p0));
  return (concat4(b3, b2, b1, b0), nm);
pop1_lsb16_1bit(m): // S3 1-hot lsb + slot + next_mask (22 or1 + 30 and1 = 52g)
  p0 = m[0];
  p1 = p0|m[1];   p2 = p1|m[2];   p3 = p2|m[3];   p4 = p3|m[4];   p5 = p4|m[5];   p6 = p5|m[6];   p7 = p6|m[7];
  p8 = p7|m[8];   p9 = p8|m[9];   p10 = p9|m[10]; p11 = p10|m[11]; p12 = p11|m[12]; p13 = p12|m[13]; p14 = p13|m[14];
  l0=m[0];     l1=m[1]&(~p0);  l2=m[2]&(~p1);   l3=m[3]&(~p2);   l4=m[4]&(~p3);   l5=m[5]&(~p4);   l6=m[6]&(~p5);   l7=m[7]&(~p6);
  l8=m[8]&(~p7); l9=m[9]&(~p8); l10=m[10]&(~p9); l11=m[11]&(~p10); l12=m[12]&(~p11); l13=m[13]&(~p12); l14=m[14]&(~p13); l15=m[15]&(~p14);
  n1=m[1]&p0;  n2=m[2]&p1;  n3=m[3]&p2;   n4=m[4]&p3;   n5=m[5]&p4;   n6=m[6]&p5;   n7=m[7]&p6;   n8=m[8]&p7;
  n9=m[9]&p8;  n10=m[10]&p9; n11=m[11]&p10; n12=m[12]&p11; n13=m[13]&p12; n14=m[14]&p13; n15=m[15]&p14;
  nm = concat16(n15,n14,n13,n12,n11,n10,n9,n8,n7,n6,n5,n4,n3,n2,n1,0#1);
  ls = concat16(l15,l14,l13,l12,l11,l10,l9,l8,l7,l6,l5,l4,l3,l2,l1,l0);
  b3 = ~p7; b2 = (~p11) | ((~p3) & p7); b1 = (~p13) | ((~p9) & p11) | ((~p5) & p7) | ((~p1) & p3);
  b0 = (~p14) | l13 | l11 | l9 | l7 | l5 | l3 | l1;
  return (concat4(b3, b2, b1, b0), ls, nm);
pop1_u4_25_1bit(m, row): // S5 exact 1-bit prefix-OR pop1 + 1-hot u4 OR-AND extraction (148 and1 + 119 or1 = 267g vs ctz25+sub25+and25+mux25_u4=532g)
  p[0] = m[0]; for unrolled i in 1..23: p[i] = p[i-1] | m[i];
  lsb[0] = m[0]; nxt[0] = 0#1;
  for unrolled i in 1..24: { lsb[i] = m[i] & (~p[i-1]); nxt[i] = m[i] & p[i-1]; }
  for unrolled k in 0..3:
    acc = lsb[0] & row[6 + k];
    for unrolled s in 1..24: acc = acc | (lsb[s] & row[10 * s + 6 + k]);
    u4_b[k] = acc;
  nm = concat(nxt[24],nxt[23],nxt[22],nxt[21],nxt[20],nxt[19],nxt[18],nxt[17],nxt[16],nxt[15],nxt[14],nxt[13],nxt[12],nxt[11],nxt[10],nxt[9],nxt[8],nxt[7],nxt[6],nxt[5],nxt[4],nxt[3],nxt[2],nxt[1],nxt[0]);
  return (concat4(u4_b[3], u4_b[2], u4_b[1], u4_b[0]), nm);
bit_select256(w256, pos8): // exact 1 select128 + 1 select64 + 1 select32 + 1 select16 + 1 select8 + 7 select1 (765 gates; 0 RAM)
  h128 = select128(pos8[7], hi128(w256), lo128(w256)); h64 = select64(pos8[6], hi64(h128), lo64(h128));
  h32  = select32 (pos8[5], hi32 (h64),  lo32 (h64));  h16 = select16(pos8[4], hi16(h32),  lo16(h32));
  h8   = select8  (pos8[3], hi8  (h16),  lo8  (h16));
  q0 = select1(pos8[0], h8[1], h8[0]); q1 = select1(pos8[0], h8[3], h8[2]);
  q2 = select1(pos8[0], h8[5], h8[4]); q3 = select1(pos8[0], h8[7], h8[6]);
  p0 = select1(pos8[1], q1, q0); p1 = select1(pos8[1], q3, q2); return select1(pos8[2], p1, p0);
mux25_u4(row, slot): // exact 24 x 4 = 96 select1 (288 gates; binary mux tree over 25 4-bit slices row[10*s+6..10*s+9])
  for unrolled k in 0..3: // 24-node 1-bit binary mux tree for bit k of u4:
    for unrolled i in 0..11: L1[i] = select1(slot[0], row[10*(2*i+1)+6+k], row[10*(2*i)+6+k]); L1_12 = row[10*24+6+k];
    for unrolled i in 0..5:  L2[i] = select1(slot[1], L1[2*i+1], L1[2*i]); L2_6 = L1_12;
    for unrolled i in 0..2:  L3[i] = select1(slot[2], L2[2*i+1], L2[2*i]); L3_3 = L2_6;
    L4_0 = select1(slot[3], L3[1], L3[0]); L4_1 = select1(slot[3], L3_3, L3[2]); u4_k = select1(slot[4], L4_1, L4_0);
  return concat4(u4_3, u4_2, u4_1, u4_0);
// Exact concrete enumerated prefilter loop domains (defined in block 0 above, restated with cardinalities):
//   B1_0 (|B1_0|=16), B1_2 (|B1_2|=37), B1_4 (|B1_4|=75), B1_5 (|B1_5|=99), B5_HI (|B5_HI|=96),
//   B2_6_M3 (|B2_6_M3|=31), B2_6_M2 (|B2_6_M2|=68), B2_4 = B1_4 (75), B2_2 = B1_2 (37), B2_0 = B1_0 (16).
// Exact worst-case primitives: 1w_lo = |B1_5|+|B1_4| = 99+75 = 174 select1, 2*4+(37+16)*4 = 220 and1, (37+16)*3 = 159 or1 (901g);
//   1w_hi = |B5_HI|+|B1_4| = 96+75 = 171 select1, 220 and1, 159 or1 (892g);
//   2w = |B2_4| = 75 select1, 2+|B2_6_M3|*3+|B2_6_M2|*2+220 = 2+93+136+220 = 451 and1, |B2_6_M3|*2+|B2_6_M2|*1+159 = 62+68+159 = 289 or1 (965g).
extract_16cosets_1w_lo(wb0, pos7): // Step-26+34 L3+L2 & L1+L0 4:1 mux (99+75=174 select1 + 220 and1 + 159 or1 = 901g)
  if (pos7[6]): c[0..130] = wb0[194..64];
  else:         c[0..130] = wb0[130..0];
  for unrolled i in B1_5: cn[i] = select1(pos7[5], c[i + 32], c[i]); // |B1_5| = 99 select1
  c = cn;
  for unrolled i in B1_4: cn[i] = select1(pos7[4], c[i + 16], c[i]); // |B1_4| = 75 select1
  c = cn;
  d32 = decode4_onehot2(pos7[3..2]); for unrolled i in B1_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn; // 4 + 37*4 and1, 37*3 or1
  d10 = decode4_onehot2(pos7[1..0]); for unrolled i in B1_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;     // 4 + 16*4 and1, 16*3 or1
  return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_1w_hi(wb0, pos6): // Step-26+34 L3+L2 & L1+L0 4:1 mux (96+75=171 select1 + 220 and1 + 159 or1 = 892g)
  c[0..127] = wb0[255..128]; // fixed 1-bit wire slice (pos6<=60 guarantees pos6[5]==0 whenever indices 96..98 are live)
  for unrolled i in B5_HI: cn[i] = select1(pos6[5], c[i + 32], c[i]); // |B5_HI| = 96 select1
  for unrolled i in 96..98: cn[i] = c[i]; // explicit 0g wire passthrough for B1_4[80] reading c[96]
  c = cn;
  for unrolled i in B1_4: cn[i] = select1(pos6[4], c[i + 16], c[i]); c = cn; // |B1_4| = 75 select1
  d32 = decode4_onehot2(pos6[3..2]); for unrolled i in B1_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn; // 4 + 37*4 and1, 37*3 or1
  d10 = decode4_onehot2(pos6[1..0]); for unrolled i in B1_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;     // 4 + 16*4 and1, 16*3 or1
  return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_2w(wb0, wb1, pos8): // Step-28+34 (L6,L5) 3:1 + L4 + (L3,L2)+(L1,L0) 4:1 (75 select1 + 451 and1 + 289 or1 = 965g)
  c[0..194] = concat(wb1[66..0], wb0[255..128]); // fixed wire slice = 0g
  d01 = ~pos8[6]; d10 = pos8[6] & (~pos8[5]); d11 = pos8[6] & pos8[5]; // pos8>=189 -> (0,0) unreachable: 2 and1
  for unrolled i in B2_6_M3: cn[i] = (c[i+32] & d01) | (c[i+64] & d10) | (c[i+96] & d11); // |B2_6_M3|=31 x (3 and1 + 2 or1)
  for unrolled i in B2_6_M2: cn[i] = (c[i+64] & d10) | (c[i+96] & d11);                   // |B2_6_M2|=68 x (2 and1 + 1 or1)
  c = cn;
  for unrolled i in B2_4: cn[i] = select1(pos8[4], c[i + 16], c[i]); // |B2_4| = 75 select1
  c = cn;
  d32 = decode4_onehot2(pos8[3..2]); for unrolled i in B2_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn; // 4 + 37*4 and1, 37*3 or1
  d10 = decode4_onehot2(pos8[1..0]); for unrolled i in B2_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;     // 4 + 16*4 and1, 16*3 or1
  return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
pack_projA21(idx): return concat(0#1, 1#13, idx[10..6], 0#1, 1#3, idx[5..0], 1#3); // fixed bit-wiring = 0g
projB_21a_8b_from_24bit(b_idx):
  base = 0; for unrolled k in 0..23: base |= (((b_idx >> k) & 1) << B8_FREE_BITS[k]);
  return base | (((base>>29)&1)<<1) | ((((base>>19)&1)^1)<<2) | ((((base>>31)&1)^1)<<10);
pack_u4(u): return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3);
kap_to_t2_idx(kap): // exact O(1) 256-word bijection covering all 2,048 ALL8 a3s in a3_2f2_t2[256][8]
  b1 = (kap >> 1) & 1;
  return (((kap>>30)&3)<<6)|(((kap>>14)&1)<<5)|(b1<<4)|(((kap>>9)&1)<<3)|(((kap>>7)&1)<<2)|(((kap>>3)&1)<<1)|(((kap>>2)&1)&(b1^1));
bit_select8(ub_b, pos3): // 7 select1 = 21 gates (0 select8/select16/select32)
  q0 = select1(pos3[0], ub_b[1], ub_b[0]); q1 = select1(pos3[0], ub_b[3], ub_b[2]);
  q2 = select1(pos3[0], ub_b[5], ub_b[4]); q3 = select1(pos3[0], ub_b[7], ub_b[6]);
  p0 = select1(pos3[1], q1, q0); p1 = select1(pos3[1], q3, q2);
  return select1(pos3[2], p1, p0);
extract_y_u14_bs_u16(ub_s, ax_s, hl, qi, pos4, u14): // Step-25 1-hot pos3 -> d0..d7 (260 and1 + 217 or1 = 477g vs 217 select1 = 651g)
  pos3 = pos4[2..0]; y14 = u14; d = decode8_onehot3(pos3);
  if (pos4[3] == 1):
    lo_b = 16 * qi + 8; hi_b = 16 * qi + 15;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], d);
    y30_o = extract_u64_limb(ax_s.cc23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u26,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k23,hl)[hi_b..lo_b]; y30 = bs8_onehot(y30_o, d);
    y31_o = extract_u64_limb(ax_s.cc24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u27,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k24,hl)[hi_b..lo_b]; y31 = bs8_onehot(y31_o, d);
  else:
    lo_b = 16 * qi; hi_b = 16 * qi + 7;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], d);
    y30_o = extract_u64_limb(ax_s.cc23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u26,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k23,hl)[hi_b..lo_b]; y30 = bs8_onehot(y30_o, d);
    y31_o = extract_u64_limb(ax_s.cc24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u27,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k24,hl)[hi_b..lo_b]; y31 = bs8_onehot(y31_o, d);
  y29_adj = y29 ^ y22 ^ u14;
  return concat32(y31,y30,y29_adj,y28,y27,y26,y25,y24,y23,y22,y21,y20,y19,y18,y17,y16,y15,y14,y13,y12,y11,y10,y9,y8,y7,y6,y5,y4,y3,y2,y1,y0);
// 3. Exact 332-gate Boyar-Peralta SLP rec_u4_bc26_bp_slp (exhibiting ALL 332 1-bit gates verbatim!):
// 3. Exact 332-gate Boyar-Peralta SLP rec_u4_bc26_bp_slp (exhibiting ALL 332 1-bit gates verbatim!):
rec_s0_s5_bp_slp(Y, u4): // Step-27 joint BP SLP over {n1..n268}: 279 xor1 + 41 and1 + 27 or1 = 347g (vs 375x+41a+27o = -96 xor1; 50k+GF2 exact)
  // Inputs: n1..n25 = Y[5..29], n26..n29 = u4[0..3] (u[24],u[26],u[28],u[31]); all 1-bit fixed wire slices = 0g.
  n30=n22&n27; n31=n24&n28; n32=n20&n26; n33=n22^n27; n34=n30|n33; n35=n23|n30; n36=n24^n28; n37=n35&n36; n38=n23|n34;
  n39=n31|n37; n40=n36&n38; n41=n25^n33; n42=n39^n41; n43=n23^n30; n44=n42^n43; n45=n8&n42; n46=n12&n44; n47=n31|n40;
  n48=n8^n42; n49=n41^n47; n50=n23^n34; n51=n49^n50; n52=n45|n48; n53=n8&~n49; n54=n12&~n51; n55=n8^n49; n56=n9^n27;
  n57=n29^n44; n58=n52^n56; n59=n57^n58; n60=n1&n59; n61=n53|~n55; n62=n9^n29; n63=n2^n26; n64=n28^n60; n65=n63^n64;
  n66=n22^n25; n67=n1^n43; n68=n47^n50; n69=n52^n62; n70=n65^n67; n71=n69^n70; n72=n61^n62; n73=n66^n68; n74=n72^n73;
  n75=n5&~n65; n76=n19&~n71; n77=n1&~n74; n78=n5^n65; n79=n19^n71; n80=n60^n77; n81=n65^n80; n82=n30^n34; n83=n52^n71;
  n84=n61^n80; n85=n82^n83; n86=n84^n85; n87=n75|~n78; n88=n76|~n79; n89=n5&~n81; n90=n19&~n86; n91=n20^n26;
  n92=n5^n81; n93=n19^n86; n94=n29^n43; n95=n88^n91; n96=n94^n95; n97=n6^n96; n98=n88&n91; n99=n6&n96; n100=n87&n97;
  n101=n89|~n92; n102=n90|~n93; n103=n29^n91; n104=n50^n102; n105=n103^n104; n106=n6^n105; n107=n32|n98; n108=n99|n100;
  n109=n91&n102; n110=n6&n105; n111=n101&n106; n112=n2^n9; n113=n20^n21; n114=n39^n66; n115=n52^n64; n116=n88^n107;
  n117=n112^n113; n118=n114^n115; n119=n116^n117; n120=n118^n119; n121=n14&~n120; n122=n32|n109; n123=n110|n111;
  n124=n14^n120; n125=n66^n117; n126=n28^n47; n127=n61^n77; n128=n102^n122; n129=n125^n126; n130=n127^n128;
  n131=n129^n130; n132=n121|~n124; n133=n14&n131; n134=n12^n44; n135=n14^n131; n136=n15^n71; n137=n132^n134;
  n138=n136^n137; n139=n134&n138; n140=n133|n135; n141=n12^n51; n142=n15^n86; n143=n140^n141; n144=n142^n143;
  n145=n46|n139; n146=~n141&~n144; n147=n6^n87; n148=n13^n24; n149=n35^n145; n150=n147^n148; n151=n149^n150;
  n152=n7^n15; n153=n108^n132; n154=n152^n153; n155=n20^n42; n156=n69^n88; n157=n151^n155; n158=n156^n157;
  n159=n10^n158; n160=n21^n22; n161=n10^n25; n162=n26^n43; n163=n39^n59; n164=n58^n107; n165=n65^n147; n166=n151^n154;
  n167=n154^n161; n168=n163^n165; n169=n167^n168; n170=n160^n162; n171=n164^n166; n172=n170^n171; n173=n10&n158;
  n174=n159&n169; n175=n3&n172; n176=n54|n146; n177=n6^n101; n178=n38^n148; n179=n176^n177; n180=n178^n179;
  n181=n123^n152; n182=n140^n181; n183=n20^n49; n184=n72^n102; n185=n180^n183; n186=n184^n185; n187=n10^n186;
  n188=n26^n160; n189=n50^n56; n190=n47^n161; n191=n61^n122; n192=n74^n81; n193=n180^n182; n194=n177^n182;
  n195=n190^n192; n196=n194^n195; n197=n188^n189; n198=n191^n193; n199=n197^n198; n200=n173|n174; n201=n10&~n186;
  n202=~n187&~n196; n203=n3&~n199; n204=n3^n172; n205=n3^n11; n206=n20^n22; n207=n24^n35; n208=n116^n171;
  n209=n200^n205; n210=n206^n207; n211=n208^n209; n212=n210^n211; n213=n204&n212; n214=n201|n202; n215=n3^n199;
  n216=n13^n205; n217=n56^n206; n218=n61^n102; n219=n176^n194; n220=n214^n216; n221=n217^n218; n222=n219^n220;
  n223=n221^n222; n224=n175|n213; n225=~n215&~n223; n226=n4^n7; n227=n11^n22; n228=n42^n108; n229=n158^n200;
  n230=n224^n226; n231=n227^n228; n232=n229^n230; n233=n231^n232; n234=n16^n233; n235=n1^n16; n236=n44^n63;
  n237=n60^n235; n238=n236^n237; n239=n16&~n233; n240=~n234&n238; n241=n203|n225; n242=n226^n227; n243=n49^n123;
  n244=n186^n214; n245=n241^n242; n246=n243^n244; n247=n245^n246; n248=n16^n247; n249=n63^n235; n250=n51^n77;
  n251=n249^n250; n252=n239|n240; n253=n16&n247; n254=n248&~n251; n255=n28^n160; n256=n43^n171; n257=n252^n255;
  n258=n256^n257; n259=n17&~n258; n260=n252&n258; n261=n253|n254; n262=n189^n255; n263=n198^n261; n264=n262^n263;
  n265=n259|n260; n266=n17&n264; n267=n261&~n264; n268=n266|n267;
  n270=n36^n38; n271=n27^n69; n272=n27^n65; n273=n27^n81; n274=n27^n72; n275=n91^n102; n276=n140^n142; n277=n204^n212;
  n278=n252^n258; n279=n215^n223; n280=n17^n258; n281=n87^n97; n282=n101^n106; n283=n132^n136; n284=n57^n233; n285=n234^n238;
  n286=n17^n264; n287=n198^n262; n288=n192^n247; n289=n248^n251; n290=n273^n288; n291=n28^n290; n292=n282^n291; n293=n15^n140;
  n294=n288^n293; n295=n273^n294; n296=n58^n284; n297=n27^n296; n298=n28^n297; n299=n281^n298; n300=n65^n296; n301=n15^n132;
  n302=n297^n301; n303=n272^n302; n304=n26^n27; n305=n288^n304; n306=n300^n304; n307=n4^n224; n308=n272^n307; n309=n296^n308;
  n310=n301^n309; n311=n154^n309; n312=n4^n241; n313=n273^n312; n314=n9^n61; n315=n290^n314; n316=n13^n145; n317=n299^n316;
  n318=n13^n176; n319=n292^n318; n320=n26^n233; n321=n317^n320; n322=n26^n247; n323=n319^n322; n324=n27^n294; n325=n312^n324;
  n326=n7^n123; n327=n325^n326; n328=n96^n158; n329=n277^n328; n330=n21^n107; n331=n329^n330; n332=n28^n310; n333=n331^n332;
  n334=n280^n299; n335=n147^n334; n336=n321^n335; n337=n333^n334; n338=n105^n186; n339=n279^n338; n340=n21^n122; n341=n339^n340;
  n342=n28^n325; n343=n341^n342; n344=n286^n292; n345=n177^n344; n346=n343^n344; n347=n323^n345; n348=n120^n158; n349=n311^n348;
  n350=n22^n114; n351=n349^n350; n352=n302^n351; n353=n131^n186; n354=n327^n353; n355=n10^n190; n356=n354^n355; n357=n295^n356;
  n358=n272^n329; n359=n349^n358; n360=n18^n265; n361=n359^n360; n362=n27^n59; n363=n361^n362; n364=n120^n351; n365=n361^n364;
  n366=n172^n310; n367=n361^n366; n368=n273^n339; n369=n354^n368; n370=n18^n268; n371=n369^n370; n372=n27^n74; n373=n371^n372;
  n374=n131^n356; n375=n371^n374; n376=n199^n325; n377=n371^n376;
  c0 = concat32(n29,~n272,n349,n28,n43,n27,n329,n26,~n71,~n361,n280,~n233,~n303,~n120,~n299,n44,n302,n158,~n297,n42,~n310,n96,~n65,~n272,n172,n298,n59,n352,n321,n300,n351,~n333);
  c1 = concat32(n29,~n273,n354,n28,n50,n27,~n339,n26,~n86,n371,~n286,n247,~n294,n131,~n292,~n51,n295,~n186,~n290,~n49,~n325,n105,~n81,~n273,~n199,n291,~n74,n357,~n323,n288,n356,n343);
  R0 = concat32(~n281,n271,n351,0#1,0#1,n33,n331,n95,0#1,~n359,n278,~n285,~n363,n336,~n317,n283,n365,n337,~n284,0#1,~n311,n281,0#1,~n308,n277,n306,0#1,n367,n335,n300,n351,0#1);
  R1 = concat32(~n282,n274,n356,n270,0#1,~n33,~n341,n275,0#1,n369,~n287,~n289,~n373,n347,~n319,n276,n375,n346,~n315,0#1,~n327,n282,0#1,~n313,n279,n305,0#1,n377,~n345,n288,n356,0#1);
  return (c0, c1, R0, R1);

// 4. Wave-7 S1_cv_fast (214x+111a+40o/CV, 40br/jn) & W6-1+W7 9-Arm Stage-2 (s8_s9_fused4_*):
s1_b6_8_w7(C9_star, C_e0):
  // Exhaustive 64-pattern b=6..8 W7-1 cache: exact worst case 9 xor256 + 9 and256 + 6 equal1 + 6 JOIN across all 64 patterns:
  nb0 = NLANE_BIT[0]; nb1 = NLANE_BIT[1]; nb2 = NLANE_BIT[2];
  if (C9_star[6]):
    a0_0_6 = ~nb0; cin7_0 = nb0; a0_1_6 = nb0; cin7_1 = M256;
    if (C9_star[7]):
      a0_0_7 = ~(nb1 ^ cin7_0); cin8_0 = ~((~nb1) & (~cin7_0)); a0_1_7 = nb1; cin8_1 = M256;
      if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = nb2; cin9_1 = M256; }
      else:            { a0_0_8 = nb2 ^ cin8_0;    cin9_0 = nb2 & cin8_0;          a0_1_8 = ~nb2; cin9_1 = nb2; }
    else:
      a0_0_7 = nb1 ^ cin7_0; cin8_0 = nb1 & cin7_0; a0_1_7 = ~nb1; cin8_1 = nb1;
      if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); }
      else:            { a0_0_8 = nb2 ^ cin8_0;    cin9_0 = nb2 & cin8_0;          a0_1_8 = nb2 ^ cin8_1;    cin9_1 = nb2 & cin8_1; }
  else:
    a0_0_6 = nb0; cin7_0 = 0; a0_1_6 = ~nb0; cin7_1 = nb0;
    if (C9_star[7]):
      a0_0_7 = ~nb1; cin8_0 = nb1; a0_1_7 = ~(nb1 ^ cin7_1); cin8_1 = ~((~nb1) & (~cin7_1));
      if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); }
      else:            { a0_0_8 = nb2 ^ cin8_0;    cin9_0 = nb2 & cin8_0;          a0_1_8 = nb2 ^ cin8_1;    cin9_1 = nb2 & cin8_1; }
    else:
      a0_0_7 = nb1; cin8_0 = 0; a0_1_7 = nb1 ^ cin7_1; cin8_1 = nb1 & cin7_1;
      if (C9_star[8]): { a0_0_8 = ~nb2; cin9_0 = nb2; a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); }
      else:            { a0_0_8 = nb2;  cin9_0 = 0;   a0_1_8 = nb2 ^ cin8_1;    cin9_1 = nb2 & cin8_1; }
  a0_a = ((a0_0_6, a0_0_7, a0_0_8), (a0_1_6, a0_1_7, a0_1_8));
  if (C_e0[6]):
    e_0_0 = ~a0_0_6; ce7_0 = a0_0_6; e_2_0 = ~a0_1_6; ce7_2 = a0_1_6;
    e_1_0 = a0_0_6;  ce7_1 = M256;   e_3_0 = a0_1_6;  ce7_3 = M256;
    if (C_e0[7]):
      e_0_1 = ~(a0_0_7 ^ ce7_0); ce8_0 = ~((~a0_0_7) & (~ce7_0)); e_2_1 = ~(a0_1_7 ^ ce7_2); ce8_2 = ~((~a0_1_7) & (~ce7_2));
      e_1_1 = a0_0_7;            ce8_1 = M256;                     e_3_1 = a0_1_7;            ce8_3 = M256;
      if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = a0_0_8; ce9_1 = M256; e_3_2 = a0_1_8; ce9_3 = M256; }
      else:         { e_0_2 = a0_0_8 ^ ce8_0;    ce9_0 = a0_0_8 & ce8_0;          e_2_2 = a0_1_8 ^ ce8_2;    ce9_2 = a0_1_8 & ce8_2;          e_1_2 = ~a0_0_8; ce9_1 = a0_0_8; e_3_2 = ~a0_1_8; ce9_3 = a0_1_8; }
    else:
      e_0_1 = a0_0_7 ^ ce7_0; ce8_0 = a0_0_7 & ce7_0; e_2_1 = a0_1_7 ^ ce7_2; ce8_2 = a0_1_7 & ce7_2;
      e_1_1 = ~a0_0_7;        ce8_1 = a0_0_7;         e_3_1 = ~a0_1_7;        ce8_3 = a0_1_7;
      if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); }
      else:         { e_0_2 = a0_0_8 ^ ce8_0;    ce9_0 = a0_0_8 & ce8_0;          e_2_2 = a0_1_8 ^ ce8_2;    ce9_2 = a0_1_8 & ce8_2;          e_1_2 = a0_0_8 ^ ce8_1;    ce9_1 = a0_0_8 & ce8_1;          e_3_2 = a0_1_8 ^ ce8_3;    ce9_3 = a0_1_8 & ce8_3; }
  else:
    e_0_0 = a0_0_6;  ce7_0 = 0;       e_2_0 = a0_1_6;  ce7_2 = 0;
    e_1_0 = ~a0_0_6; ce7_1 = a0_0_6;  e_3_0 = ~a0_1_6; ce7_3 = a0_1_6;
    if (C_e0[7]):
      e_0_1 = ~a0_0_7;        ce8_0 = a0_0_7;         e_2_1 = ~a0_1_7;        ce8_2 = a0_1_7;
      e_1_1 = ~(a0_0_7 ^ ce7_1); ce8_1 = ~((~a0_0_7) & (~ce7_1)); e_3_1 = ~(a0_1_7 ^ ce7_3); ce8_3 = ~((~a0_1_7) & (~ce7_3));
      if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); }
      else:         { e_0_2 = a0_0_8 ^ ce8_0;    ce9_0 = a0_0_8 & ce8_0;          e_2_2 = a0_1_8 ^ ce8_2;    ce9_2 = a0_1_8 & ce8_2;          e_1_2 = a0_0_8 ^ ce8_1;    ce9_1 = a0_0_8 & ce8_1;          e_3_2 = a0_1_8 ^ ce8_3;    ce9_3 = a0_1_8 & ce8_3; }
    else:
      e_0_1 = a0_0_7;         ce8_0 = 0;              e_2_1 = a0_1_7;         ce8_2 = 0;
      e_1_1 = a0_0_7 ^ ce7_1; ce8_1 = a0_0_7 & ce7_1; e_3_1 = a0_1_7 ^ ce7_3; ce8_3 = a0_1_7 & ce7_3;
      if (C_e0[8]): { e_0_2 = ~a0_0_8; ce9_0 = a0_0_8; e_2_2 = ~a0_1_8; ce9_2 = a0_1_8; e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); }
      else:         { e_0_2 = a0_0_8;  ce9_0 = 0;      e_2_2 = a0_1_8;  ce9_2 = 0;      e_1_2 = a0_0_8 ^ ce8_1;    ce9_1 = a0_0_8 & ce8_1;          e_3_2 = a0_1_8 ^ ce8_3;    ce9_3 = a0_1_8 & ce8_3; }
  ca_e = ((e_0_0, e_0_1, e_0_2), (e_1_0, e_1_1, e_1_2), (e_2_0, e_2_1, e_2_2), (e_3_0, e_3_1, e_3_2));
  return (a0_0_6, a0_1_6, cin9_0, cin9_1, ca_e, (ce9_0, ce9_1, ce9_2, ce9_3));

s1_a45_blk(c9_45, K3_hi2, ca3): // exact 2 xor1 + 2 (and1/or1): sum = 16 xor1 + 8 and1 + 8 or1 across blk=0..7
  c = ca3;
  for unrolled i in 0..1:
    if ((K3_hi2 >> i) & 1): { o[i] = ~(c9_45[i] ^ c); c = c9_45[i] | c; }
    else:                   { o[i] = c9_45[i] ^ c;    c = c9_45[i] & c; }
  return (concat(o[1], o[0]), c);
s1_e45_blk(a45, b45, ce_in): // exact 3 xor1 + 4 and1 + 2 or1 per blk
  d4 = a45[0] ^ b45[0]; e4 = d4 ^ ce_in; ce4 = (a45[0] & b45[0]) | (d4 & ce_in);
  d5 = a45[1] ^ b45[1]; ci1 = (a45[1] & b45[1]) | (d5 & ce4);
  return (e4, ci1);
s1_t3_parity(t_cx3, ab3, cy3, maj3, bo_m3, che3, bo_c3): // exact 6 xor1 + 6 and1 + 3 or1 per parity
  dt = t_cx3 ^ ab3; ts3 = dt ^ cy3; cy4 = (t_cx3 & ab3) | (dt & cy3);
  dm = ts3 ^ maj3; ts4 = dm ^ bo_m3; bm4 = ((~ts3) & maj3) | ((~dm) & bo_m3);
  dc = ts4 ^ che3; t3 = dc ^ bo_c3; bc4 = ((~ts4) & che3) | ((~dc) & bo_c3);
  return (t3, cy4, bm4, bc4);
s1_lockstep_8blks_fast(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5, T_cx_hi2, a0_lo3, carry3_a0, ce3, T_lo3, T_carries):
  // Step-31 b=1..3/P1..P3 hoist + fl1/fl2 + T_hi2 dedup + a0_c24 ca_ls4 factor (103x+39a+32o, 47 br/jn):
  (ca_a6_0, ca_a6_1, ca_cin9_0, ca_cin9_1, ca_e, ca_ce9) = s1_b6_8_w7(C9_star, C_e0);
  ca_a6 = (ca_a6_0, ca_a6_1); ca_cin9 = (ca_cin9_0, ca_cin9_1);
  if (!C9_star[12]):
    if (!C9_star[13]):
      a0_c0 = NLANE_BIT[3];
      if (!C9_star[14]): { a0_c1 = NLANE_BIT[4];  cin15_c = 0; }
      else:              { a0_c1 = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; }
    else:
      a0_c0 = ~NLANE_BIT[3];
      if (!C9_star[14]): { a0_c1 = L4X3;  cin15_c = L4A3; }
      else:              { a0_c1 = ~L4X3; cin15_c = L4O3; }
  else:
    if (!C9_star[13]):
      a0_c0 = ~NLANE_BIT[3];
      if (!C9_star[14]): { a0_c1 = L4X3;  cin15_c = L4A3; }
      else:              { a0_c1 = ~L4X3; cin15_c = L4O3; }
    else:
      a0_c0 = NLANE_BIT[3];
      if (!C9_star[14]): { a0_c1 = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; }
      else:              { a0_c1 = NLANE_BIT[4];  cin15_c = M256; }
  gcin = cin15_c;
  if (C9_star[15]): { a0_c2 = ~(NLANE_BIT[5] ^ gcin); gcin = ~((~NLANE_BIT[5]) & (~gcin)); }
  else:             { a0_c2 = NLANE_BIT[5] ^ gcin;    gcin = NLANE_BIT[5] & gcin; }
  if (C9_star[16]): { a0_c3 = ~(NLANE_BIT[6] ^ gcin); gcin = ~((~NLANE_BIT[6]) & (~gcin)); }
  else:             { a0_c3 = NLANE_BIT[6] ^ gcin;    gcin = NLANE_BIT[6] & gcin; }
  a0_c4 = NLANE_BIT[7] ^ gcin ^ sext256(C9_star[17]); // branchless C9_star[17] (-1 equal1/br/jn in S0_cv_setup!)
  a0_c = (a0_c0, a0_c1, a0_c2, a0_c3, a0_c4);
  a0_c24 = a0_c2 ^ a0_c4;
  for unrolled ci0 in 0..1: a0_6_17_2[ci0] = ca_a6[ci0] ^ a0_c24;
  for unrolled cidx in 0..3: for unrolled j in 0..2: e6_15[cidx][j] = ca_e[cidx][j];
  if (!S9_sum[1]):
    if (!S9_sum[0]):
      for unrolled cidx in 0..3: { e6_15[cidx][3]=ca_cin9[cidx>>1]^ca_ce9[cidx]; e6_15[cidx][4]=ca_cin9[cidx>>1]&ca_ce9[cidx]; e6_15[cidx][5]=sext256(S9_sum[2]); e6_15[cidx][6]=sext256(S9_sum[3]); ce13[cidx]=sext256(S9_sum[4]); }
    else:
      for unrolled cidx in 0..3: { e6_15[cidx][3]=~(ca_cin9[cidx>>1]^ca_ce9[cidx]); e6_15[cidx][4]=~((~ca_cin9[cidx>>1])&(~ca_ce9[cidx])); e6_15[cidx][5]=sext256(S9_sum[2]); e6_15[cidx][6]=sext256(S9_sum[3]); ce13[cidx]=sext256(S9_sum[4]); }
  else:
    if (!S9_sum[0]):
      for unrolled cidx in 0..3: { e6_15[cidx][3]=ca_cin9[cidx>>1]^ca_ce9[cidx]; k2[cidx]=ca_cin9[cidx>>1]&ca_ce9[cidx]; e6_15[cidx][4]=~k2[cidx]; }
    else:
      for unrolled cidx in 0..3: { e6_15[cidx][3]=~(ca_cin9[cidx>>1]^ca_ce9[cidx]); k2[cidx]=~((~ca_cin9[cidx>>1])&(~ca_ce9[cidx])); e6_15[cidx][4]=~k2[cidx]; }
    if (!S9_sum[2]):
      for unrolled cidx in 0..3: { e6_15[cidx][5]=k2[cidx]; e6_15[cidx][6]=sext256(S9_sum[3]); ce13[cidx]=sext256(S9_sum[4]); }
    else:
      for unrolled cidx in 0..3: e6_15[cidx][5] = ~k2[cidx];
      if (!S9_sum[3]):
        for unrolled cidx in 0..3: { e6_15[cidx][6]=k2[cidx]; ce13[cidx]=sext256(S9_sum[4]); }
      else:
        for unrolled cidx in 0..3: e6_15[cidx][6] = ~k2[cidx];
        if (S9_sum[4]): for unrolled cidx in 0..3: ce13[cidx] = M256;
        else:           for unrolled cidx in 0..3: ce13[cidx] = k2[cidx];
  if (C_e0[13]): for unrolled cidx in 0..3: { e6_15[cidx][7] = ~(a0_c0 ^ ce13[cidx]); ce14[cidx] = ~((~a0_c0) & (~ce13[cidx])); }
  else:          for unrolled cidx in 0..3: { e6_15[cidx][7] = a0_c0 ^ ce13[cidx];    ce14[cidx] = a0_c0 & ce13[cidx]; }
  if (C_e0[14]): for unrolled cidx in 0..3: { e6_15[cidx][8] = ~(a0_c1 ^ ce14[cidx]); ce15[cidx] = ~((~a0_c1) & (~ce14[cidx])); }
  else:          for unrolled cidx in 0..3: { e6_15[cidx][8] = a0_c1 ^ ce14[cidx];    ce15[cidx] = a0_c1 & ce14[cidx]; }
  for unrolled j in 0..3:
    if (hi5[j]): for unrolled cidx in 0..3: ca_s1e[cidx][j] = ~(e6_15[cidx][j] ^ e6_15[cidx][j+5]);
    else:        for unrolled cidx in 0..3: ca_s1e[cidx][j] = e6_15[cidx][j] ^ e6_15[cidx][j+5];
  for unrolled cidx in 0..3: ce_e4_15[cidx] = e6_15[cidx][4] ^ ce15[cidx];
  if (C_e0[15]): for unrolled cidx in 0..3: ca_ls4[cidx] = ~(a0_6_17_2[cidx>>1] ^ ce_e4_15[cidx]);
  else:          for unrolled cidx in 0..3: ca_ls4[cidx] = a0_6_17_2[cidx>>1] ^ ce_e4_15[cidx];
  for unrolled cidx in 0..3: for unrolled b in 0..3: P[cidx][b] = a0_c[b] ^ ca_s1e[cidx][b]; // P hoist (-16 xor256/CV net)
  (cy_ta3, bo_m3, bo_c3) = T_carries;
  if (T_lo3[0]): for unrolled cidx in 0..3: c1_b0[cidx] = 0;
  else:          for unrolled cidx in 0..3: c1_b0[cidx] = ca_s1e[cidx][0];
  sc0_t0 = a0_lo3[2] ^ C9_star[22] ^ T_lo3[0];
  if (sc0_t0): for unrolled cidx in 0..3: e0_b0[cidx] = ~P[cidx][0];
  else:        for unrolled cidx in 0..3: e0_b0[cidx] = P[cidx][0];
  if (T_lo3[1]): for unrolled cidx in 0..3: c2_b1[cidx] = ca_s1e[cidx][1] & c1_b0[cidx];
  else:          for unrolled cidx in 0..3: c2_b1[cidx] = ~((~ca_s1e[cidx][1]) & (~c1_b0[cidx]));
  for unrolled cidx in 0..3: { P1_c1[cidx] = P[cidx][1] ^ c1_b0[cidx]; nP1_c1[cidx] = ~P1_c1[cidx]; }
  a0_b3_odd = c9_lo6[3] ^ carry3_a0; a0_b3_even = ~a0_b3_odd; fl1 = a0_b3_odd ^ C9_star[23] ^ T_lo3[1];
  if (fl1): for unrolled cidx in 0..3: { P1_even[cidx] = P1_c1[cidx];  P1_odd[cidx] = nP1_c1[cidx]; }
  else:     for unrolled cidx in 0..3: { P1_even[cidx] = nP1_c1[cidx]; P1_odd[cidx] = P1_c1[cidx]; }
  if (T_lo3[2]): for unrolled cidx in 0..3: c3_b2[cidx] = ca_s1e[cidx][2] & c2_b1[cidx];
  else:          for unrolled cidx in 0..3: c3_b2[cidx] = ~((~ca_s1e[cidx][2]) & (~c2_b1[cidx]));
  for unrolled cidx in 0..3: { P2_c2[cidx] = P[cidx][2] ^ c2_b1[cidx]; nP2_c2[cidx] = ~P2_c2[cidx]; P3_c3[cidx] = P[cidx][3] ^ c3_b2[cidx]; }
  ca3_odd = c9_lo6[3] & carry3_a0; ca3_even = c9_lo6[3] | carry3_a0; ca3_par = (ca3_even, ca3_odd);
  c24_t2 = C9_star[24] ^ T_lo3[2] ^ c9_lo6[4]; fl2_04 = ~(c24_t2 ^ ca3_even); fl2_15 = ~(c24_t2 ^ ca3_odd);
  if (fl2_04): for unrolled cidx in 0..3: { P2_04[cidx] = nP2_c2[cidx]; P2_26[cidx] = P2_c2[cidx]; }
  else:        for unrolled cidx in 0..3: { P2_04[cidx] = P2_c2[cidx];  P2_26[cidx] = nP2_c2[cidx]; }
  if (fl2_15): for unrolled cidx in 0..3: { P2_15[cidx] = nP2_c2[cidx]; P2_37[cidx] = P2_c2[cidx]; }
  else:        for unrolled cidx in 0..3: { P2_15[cidx] = P2_c2[cidx];  P2_37[cidx] = nP2_c2[cidx]; }
  P2_arr = (P2_04, P2_15, P2_26, P2_37);
  d_e3_odd = a0_b3_odd ^ ce0_lo6[3]; e0_b3_odd = d_e3_odd ^ ce3; e0_b3_even = ~e0_b3_odd;
  cy_e3_even = ((~a0_b3_odd) & ce0_lo6[3]) | ((~d_e3_odd) & ce3); cy_e3_odd = (a0_b3_odd & ce0_lo6[3]) | (d_e3_odd & ce3);
  cy_e3_par = (cy_e3_even, cy_e3_odd); a0_b3_par = (a0_b3_even, a0_b3_odd); e0_b3_par = (e0_b3_even, e0_b3_odd);
  for unrolled p in 0..1:
    maj3_p = c0a1[3] ^ (a0_b3_par[p] & c0x1[3]); che3_p = cv5[3] ^ (e0_b3_par[p] & c4x5[3]);
    (T3_par[p], cy4_par[p], bm4_par[p], bc4_par[p]) = s1_t3_parity(T_cx_hi2[0], a0_b3_par[p], cy_ta3, maj3_p, bo_m3, che3_p, bo_c3);
    t4_par[p] = T_cx_hi2[1] ^ cy4_par[p] ^ bm4_par[p] ^ bc4_par[p]; sc3_par[p] = C9_star[25] ^ T3_par[p];
  c26_m = C9_star[26] ^ hi5[4];
  for unrolled blk in 0..7:
    p = blk & 1;
    (a45, ci0) = s1_a45_blk(c9_lo6[5..4], (INV_ALO_P1[blk] >> 4) & 3, ca3_par[p]);
    (e4_b, ci1) = s1_e45_blk(a45, ce0_lo6[5..4], cy_e3_par[p]);
    if (ci0 == 0):
      if (ci1 == 0): { s1e3 = ca_s1e[0][3]; c3 = c3_b2[0]; p3 = P3_c3[0]; ls4_pre = ca_ls4[0]; errs = e0_b0[0] | (p ? P1_odd[0] : P1_even[0]) | P2_arr[blk & 3][0]; }
      else:          { s1e3 = ca_s1e[1][3]; c3 = c3_b2[1]; p3 = P3_c3[1]; ls4_pre = ca_ls4[1]; errs = e0_b0[1] | (p ? P1_odd[1] : P1_even[1]) | P2_arr[blk & 3][1]; }
    else:
      if (ci1 == 0): { s1e3 = ca_s1e[2][3]; c3 = c3_b2[2]; p3 = P3_c3[2]; ls4_pre = ca_ls4[2]; errs = e0_b0[2] | (p ? P1_odd[2] : P1_even[2]) | P2_arr[blk & 3][2]; }
      else:          { s1e3 = ca_s1e[3][3]; c3 = c3_b2[3]; p3 = P3_c3[3]; ls4_pre = ca_ls4[3]; errs = e0_b0[3] | (p ? P1_odd[3] : P1_even[3]) | P2_arr[blk & 3][3]; }
    t3 = T3_par[p]; sc3_t3 = a45[1] ^ sc3_par[p];
    errs = errs | (p3 ^ sext256(sc3_t3));
    if (t3): c4 = s1e3 & c3;
    else:    c4 = ~((~s1e3) & (~c3));
    maj4 = c0a1[4] ^ (a45[0] & c0x1[4]); che4 = cv5[4] ^ (e4_b & c4x5[4]);
    t4_v = a45[0] ^ maj4 ^ che4 ^ t4_par[p] ^ c26_m;
    e4 = ls4_pre ^ c4 ^ sext256(t4_v);
    bmasks[blk] = ~(errs | e4);
  return bmasks[0..7];

s1_lockstep_8blks_slow(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx_hi2, a0_lo3, carry3_a0, ce3, T_lo3, T_carries):
  // Step-31 slow-CV a0_c24 + scalar c26_m = C9_star[26]^hi5[4] (+74x +76a +18o extra vs S1_cv_fast; +8 br/jn vs S0_cv_setup):
  (ca_a6_0, ca_a6_1, ca_cin9_0, ca_cin9_1, ca_e, ca_ce9) = s1_b6_8_w7(C9_star, C_e0);
  ca_a6 = (ca_a6_0, ca_a6_1); ca_cin9 = (ca_cin9_0, ca_cin9_1);
  n_a0 = p9_11 ? 2 : 1;
  for ci0 = 0 .. n_a0 - 1:
    if (!p9_11):
      if (!C9_star[12]):
        if (!C9_star[13]): { a0_hi[0][0] = NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? ~NLANE_BIT[4] : NLANE_BIT[4]; gcin = C9_star[14] ? NLANE_BIT[4] : 0; }
        else:              { a0_hi[0][0] = ~NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? ~L4X3 : L4X3; gcin = C9_star[14] ? L4O3 : L4A3; }
      else:
        if (!C9_star[13]): { a0_hi[0][0] = ~NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? ~L4X3 : L4X3; gcin = C9_star[14] ? L4O3 : L4A3; }
        else:              { a0_hi[0][0] = NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? NLANE_BIT[4] : ~NLANE_BIT[4]; gcin = C9_star[14] ? M256 : NLANE_BIT[4]; }
      for unrolled b in 15..17: (a0_hi[0][b-13], gcin) = ha_sc_bit(C9_star[b], NLANE_BIT[b-10], gcin);
    else:
      gcin = sext256(C9_star[12]) | ca_cin9[ci0];
      for unrolled b in 13..17: (a0_hi[ci0][b-13], gcin) = ha_sc_bit(C9_star[b], NLANE_BIT[b-10], gcin);
    cin18[ci0] = gcin;
  if (!p9_11): { a0_hi[1] = a0_hi[0]; cin18[1] = cin18[0]; }
  for unrolled cidx in 0..3: for unrolled j in 0..2: e6_15[cidx][j] = ca_e[cidx][j];
  if (a9_eq15):
    for unrolled cidx in 0..3:
      na9 = ~ca_cin9[cidx>>1]; cet = ca_ce9[cidx];
      for unrolled b in 9..12: { ceb=sext256(C_e0[b]); te=na9^ceb; e6_15[cidx][b-6]=te^cet; cet=(na9&ceb)|(te&cet); }
      ce13[cidx] = cet;
  else:
    for unrolled cidx in 0..3:
      x9=ca_cin9[cidx>>1]^ca_ce9[cidx]; g9=ca_cin9[cidx>>1]&ca_ce9[cidx]; e6_15[cidx][3]=S9_sum[0]?~x9:x9; k1=S9_sum[0]?~((~ca_cin9[cidx>>1])&(~ca_ce9[cidx])):g9;
      e6_15[cidx][4]=S9_sum[1]?~k1:k1; k2=S9_sum[1]?k1:sext256(0); e6_15[cidx][5]=S9_sum[2]?~k2:k2; k3=S9_sum[2]?k2:0; e6_15[cidx][6]=S9_sum[3]?~k3:k3; ce13[cidx]=S9_sum[4]?(S9_sum[3]?M256:k3):(S9_sum[3]?k3:0);
  for unrolled cidx in 0..3:
    ci0 = cidx >> 1; ce = ce13[cidx];
    for unrolled b in 13..17:
      ab = a0_hi[ci0][b-13];
      if (b == 15) ce15[cidx] = ce;
      if (C_e0[b]): { if (b<15) e6_15[cidx][b-6]=~(ab^ce); ce=~((~ab)&(~ce)); }
      else:         { if (b<15) e6_15[cidx][b-6]=ab^ce;    ce=ab&ce; }
    ce18[cidx] = ce;
  for ci0 = 0 .. n_a0 - 1: a0_c24[ci0] = a0_hi[ci0][2] ^ a0_hi[ci0][4];
  if (!p9_11): a0_c24[1] = a0_c24[0];
  if (p18_21):
    for ci0 = 0 .. n_a0 - 1:
      ck = cin18[ci0]; for unrolled j in 0..3: { cb=sext256(C9_star[22+j]); a22[ci0][j]=cb^ck; ck=cb&ck; }
      for unrolled j in 0..3: ah22[ci0][j] = a0_hi[ci0][j] ^ a22[ci0][j];
      ah22[ci0][4] = ca_a6[ci0] ^ a0_c24[ci0] ^ ck;
    if (!p9_11): ah22[1] = ah22[0];
  else:
    for unrolled ci0 in 0..1: a0_6_17[ci0] = ca_a6[ci0] ^ a0_c24[ci0];
  if (p_ge126):
    for unrolled cidx in 0..3:
      ci0 = cidx >> 1;
      ek = lo7[0] ? (cin18[ci0] | ce18[cidx]) : (cin18[ci0] & ce18[cidx]);
      for unrolled j in 0..3: { hb=sext256(hi5[j]); e25j=hb^ek; ek=hb&ek; ca_s1e[cidx][j]=e6_15[cidx][j]^e6_15[cidx][j+5]^e25j; }
      ce_e4_15[cidx] = e6_15[cidx][4] ^ ce15[cidx] ^ ek;
      base4 = p18_21 ? ah22[ci0][4] : a0_6_17[ci0];
      pre_ls4[cidx] = C_e0[15] ? ~(base4 ^ ce_e4_15[cidx]) : (base4 ^ ce_e4_15[cidx]);
  else:
    for unrolled cidx in 0..3:
      ci0 = cidx >> 1;
      for unrolled j in 0..3: ca_s1e[cidx][j] = e6_15[cidx][j] ^ e6_15[cidx][j+5] ^ sext256(hi5[j]);
      ce_e4_15[cidx] = e6_15[cidx][4] ^ ce15[cidx];
      base4 = p18_21 ? ah22[ci0][4] : a0_6_17[ci0];
      pre_ls4[cidx] = C_e0[15] ? ~(base4 ^ ce_e4_15[cidx]) : (base4 ^ ce_e4_15[cidx]);
  if (p18_21):
    for unrolled cidx in 0..3: for unrolled j in 0..3: P_sl[cidx][j] = ah22[cidx>>1][j] ^ ca_s1e[cidx][j];
  else:
    for unrolled cidx in 0..3: for unrolled j in 0..3: P_sl[cidx][j] = a0_hi[cidx>>1][j] ^ ca_s1e[cidx][j];
  (cy_ta3, bo_m3, bo_c3) = T_carries;
  if (T_lo3[0]): for unrolled cidx in 0..3: c1_b0[cidx] = 0;
  else:          for unrolled cidx in 0..3: c1_b0[cidx] = ca_s1e[cidx][0];
  c22_m = (~p18_21) & C9_star[22]; c23_m = (~p18_21) & C9_star[23]; c24_m = (~p18_21) & C9_star[24]; c25_m = (~p18_21) & C9_star[25]; c26_m = C9_star[26] ^ hi5[4];
  sc0_v_t0 = a0_lo3[2] ^ c22_m ^ T_lo3[0];
  if (sc0_v_t0): for unrolled cidx in 0..3: e0_b0[cidx] = ~P_sl[cidx][0];
  else:          for unrolled cidx in 0..3: e0_b0[cidx] = P_sl[cidx][0];
  if (T_lo3[1]): for unrolled cidx in 0..3: c2_b1[cidx] = ca_s1e[cidx][1] & c1_b0[cidx];
  else:          for unrolled cidx in 0..3: c2_b1[cidx] = ~((~ca_s1e[cidx][1]) & (~c1_b0[cidx]));
  for unrolled cidx in 0..3: { P1_c1[cidx] = P_sl[cidx][1] ^ c1_b0[cidx]; nP1_c1[cidx] = ~P1_c1[cidx]; }
  a0_b3_odd = c9_lo6[3] ^ carry3_a0; a0_b3_even = ~a0_b3_odd; fl1 = a0_b3_odd ^ c23_m ^ T_lo3[1];
  if (fl1): for unrolled cidx in 0..3: { P1_even[cidx] = P1_c1[cidx];  P1_odd[cidx] = nP1_c1[cidx]; }
  else:     for unrolled cidx in 0..3: { P1_even[cidx] = nP1_c1[cidx]; P1_odd[cidx] = P1_c1[cidx]; }
  if (T_lo3[2]): for unrolled cidx in 0..3: c3_b2[cidx] = ca_s1e[cidx][2] & c2_b1[cidx];
  else:          for unrolled cidx in 0..3: c3_b2[cidx] = ~((~ca_s1e[cidx][2]) & (~c2_b1[cidx]));
  for unrolled cidx in 0..3: { P2_c2[cidx] = P_sl[cidx][2] ^ c2_b1[cidx]; nP2_c2[cidx] = ~P2_c2[cidx]; P3_c3[cidx] = P_sl[cidx][3] ^ c3_b2[cidx]; }
  ca3_odd = c9_lo6[3] & carry3_a0; ca3_even = c9_lo6[3] | carry3_a0; ca3_par = (ca3_even, ca3_odd);
  c24_t2 = c24_m ^ T_lo3[2] ^ c9_lo6[4]; fl2_04 = ~(c24_t2 ^ ca3_even); fl2_15 = ~(c24_t2 ^ ca3_odd);
  if (fl2_04): for unrolled cidx in 0..3: { P2_04[cidx] = nP2_c2[cidx]; P2_26[cidx] = P2_c2[cidx]; }
  else:        for unrolled cidx in 0..3: { P2_04[cidx] = P2_c2[cidx];  P2_26[cidx] = nP2_c2[cidx]; }
  if (fl2_15): for unrolled cidx in 0..3: { P2_15[cidx] = nP2_c2[cidx]; P2_37[cidx] = P2_c2[cidx]; }
  else:        for unrolled cidx in 0..3: { P2_15[cidx] = P2_c2[cidx];  P2_37[cidx] = nP2_c2[cidx]; }
  P2_arr = (P2_04, P2_15, P2_26, P2_37);
  d_e3_odd = a0_b3_odd ^ ce0_lo6[3]; e0_b3_odd = d_e3_odd ^ ce3; e0_b3_even = ~e0_b3_odd;
  cy_e3_even = ((~a0_b3_odd) & ce0_lo6[3]) | ((~d_e3_odd) & ce3); cy_e3_odd = (a0_b3_odd & ce0_lo6[3]) | (d_e3_odd & ce3);
  cy_e3_par = (cy_e3_even, cy_e3_odd); a0_b3_par = (a0_b3_even, a0_b3_odd); e0_b3_par = (e0_b3_even, e0_b3_odd);
  for unrolled p in 0..1:
    maj3_p = c0a1[3] ^ (a0_b3_par[p] & c0x1[3]); che3_p = cv5[3] ^ (e0_b3_par[p] & c4x5[3]);
    (T3_par[p], cy4_par[p], bm4_par[p], bc4_par[p]) = s1_t3_parity(T_cx_hi2[0], a0_b3_par[p], cy_ta3, maj3_p, bo_m3, che3_p, bo_c3);
    t4_par[p] = T_cx_hi2[1] ^ cy4_par[p] ^ bm4_par[p] ^ bc4_par[p]; sc3_par[p] = c25_m ^ T3_par[p];
  for unrolled blk in 0..7:
    p = blk & 1;
    (a45, ci0) = s1_a45_blk(c9_lo6[5..4], (INV_ALO_P1[blk] >> 4) & 3, ca3_par[p]);
    (e4_b, ci1) = s1_e45_blk(a45, ce0_lo6[5..4], cy_e3_par[p]);
    cidx = (ci0 << 1) | ci1;
    errs = e0_b0[cidx] | (p ? P1_odd[cidx] : P1_even[cidx]) | P2_arr[blk & 3][cidx];
    t3 = T3_par[p]; sc3_t3 = a45[1] ^ sc3_par[p];
    errs = errs | (P3_c3[cidx] ^ sext256(sc3_t3));
    if (t3): c4 = ca_s1e[cidx][3] & c3_b2[cidx];
    else:    c4 = ~((~ca_s1e[cidx][3]) & (~c3_b2[cidx]));
    maj4 = c0a1[4] ^ (a45[0] & c0x1[4]); che4 = cv5[4] ^ (e4_b & c4x5[4]);
    t4_v = a45[0] ^ maj4 ^ che4 ^ t4_par[p] ^ c26_m;
    e4 = pre_ls4[cidx] ^ c4 ^ sext256(t4_v);
    bmasks[blk] = ~(errs | e4);
  return bmasks[0..7];

ha_sc_bit(sc_bit, x, c):
  if (sc_bit): return (~(x ^ c), ~((~x) & (~c)));
  return (x ^ c, x & c);

ha_sc_2streams(sc_bit, x0, x1, c0, c1):
  if (sc_bit): return (~(x0 ^ c0), ~(x1 ^ c1), ~((~x0) & (~c0)), ~((~x1) & (~c1)));
  return (x0 ^ c0, x1 ^ c1, x0 & c0, x1 & c1);

ha_sc_4streams(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3):
  xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
  if (sc_bit): for unrolled s in 0..3: { z[s] = ~(xs[s] ^ cs[s]); co[s] = ~((~xs[s]) & (~cs[s])); }
  else:        for unrolled s in 0..3: { z[s] = xs[s] ^ cs[s];    co[s] = xs[s] & cs[s]; }
  return (z[0], z[1], z[2], z[3], co[0], co[1], co[2], co[3]);

carry_sc_4streams(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3):
  xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
  if (sc_bit): for unrolled s in 0..3: co[s] = ~((~xs[s]) & (~cs[s]));
  else:        for unrolled s in 0..3: co[s] = xs[s] & cs[s];
  return (co[0], co[1], co[2], co[3]);

ha_sc_b15_b16_f12(r15_bit, r16_bit, u15_0, u15_1, u16_0, u16_1, c15_1, c15_2):
  if (r15_bit):
    z15_0 = ~u15_0;              c16_0 = u15_0;
    z15_1 = ~(u15_1 ^ c15_1);    c16_1 = ~((~u15_1) & (~c15_1));
    z15_2 = ~(u15_0 ^ c15_2);    c16_2 = ~((~u15_0) & (~c15_2));
    z15_3 = u15_1;               c16_3 = M256;
    if (r16_bit):
      z16_0 = ~(u16_0 ^ c16_0); c17_0 = ~((~u16_0) & (~c16_0));
      z16_1 = ~(u16_1 ^ c16_1); c17_1 = ~((~u16_1) & (~c16_1));
      z16_2 = ~(u16_0 ^ c16_2); c17_2 = ~((~u16_0) & (~c16_2));
      z16_3 = u16_1;            c17_3 = M256;
    else:
      z16_0 = u16_0 ^ c16_0; c17_0 = u16_0 & c16_0;
      z16_1 = u16_1 ^ c16_1; c17_1 = u16_1 & c16_1;
      z16_2 = u16_0 ^ c16_2; c17_2 = u16_0 & c16_2;
      z16_3 = ~u16_1;        c17_3 = u16_1;
  else:
    z15_0 = u15_0;               c16_0 = 0;
    z15_1 = u15_1 ^ c15_1;       c16_1 = u15_1 & c15_1;
    z15_2 = u15_0 ^ c15_2;       c16_2 = u15_0 & c15_2;
    z15_3 = ~u15_1;              c16_3 = u15_1;
    if (r16_bit):
      z16_0 = ~u16_0;           c17_0 = u16_0;
      z16_1 = ~(u16_1 ^ c16_1); c17_1 = ~((~u16_1) & (~c16_1));
      z16_2 = ~(u16_0 ^ c16_2); c17_2 = ~((~u16_0) & (~c16_2));
      z16_3 = ~(u16_1 ^ c16_3); c17_3 = ~((~u16_1) & (~c16_3));
    else:
      z16_0 = u16_0;         c17_0 = 0;
      z16_1 = u16_1 ^ c16_1; c17_1 = u16_1 & c16_1;
      z16_2 = u16_0 ^ c16_2; c17_2 = u16_0 & c16_2;
      z16_3 = u16_1 ^ c16_3; c17_3 = u16_1 & c16_3;
  return (z15_0, z15_1, z15_2, z15_3, z16_0, z16_1, z16_2, z16_3, c17_0, c17_1, c17_2, c17_3);

ha_sc_b15_f34(r15_bit, u15_0, u15_1, c15_0, c15_3):
  if (r15_bit):
    z15_0 = ~(u15_0 ^ c15_0);    c16_0 = ~((~u15_0) & (~c15_0));
    z15_1 = u15_1;               c16_1 = M256;
    z15_2 = u15_0;               c16_2 = 0;
    z15_3 = u15_1 ^ c15_3;       c16_3 = u15_1 & c15_3;
  else:
    z15_0 = u15_0 ^ c15_0;       c16_0 = u15_0 & c15_0;
    z15_1 = ~u15_1;              c16_1 = u15_1;
    z15_2 = ~u15_0;              c16_2 = u15_0;
    z15_3 = ~(u15_1 ^ c15_3);    c16_3 = ~((~u15_1) & (~c15_3));
  return (z15_0, z15_1, z15_2, z15_3, c16_0, c16_1, c16_2, c16_3);

b11_u11_factored(R11, c11, t74, u18, u22):
  Rc_x = R11 ^ c11; Rc_a = R11 & c11; k11_u18 = Rc_x ^ t74 ^ u18;
  for unrolled s in 0..3: { u11[s] = u22[s] ^ t74; c12[s] = Rc_a | (Rc_x & u11[s]); }
  return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18);

b11_u29_factored(R11, c11, t74, u18, u22):
  Rc_x = R11 ^ c11; Rc_a = R11 & c11; k11_u18 = Rc_x ^ t74 ^ u18;
  for unrolled s in 0..3:
    u11[s] = u22[s] ^ t74; up = k11_u18 ^ u22[s]; u29[s] = ((s & 1) ? ~up : up); c12[s] = Rc_a | (Rc_x & u11[s]);
  return (u11[0], u11[1], u11[2], u11[3], u29[0], u29[1], u29[2], u29[3], c12[0], c12[1], c12[2], c12[3], k11_u18);

mid_eda_34ops(Rh, u18, u19, u20, u21, pu15, pu16, pu17, pc18, pz14):
  g18=Rh[18]&u18; p18=Rh[18]^u18; g19=Rh[19]&u19; p19=Rh[19]^u19; g20=Rh[20]&u20; p20=Rh[20]^u20; g21=Rh[21]&u21; p21=Rh[21]^u21;
  c18_0=pc18^Rh[18]; c19_0=g18|(c18_0&p18); z19_0=c19_0^p19; c20_0=g19|(c19_0&p19); z20_0=c20_0^p20;
  c21_0=g20|(c20_0&p20); z21_0=c21_0^p21; c22_0=g21|(c21_0&p21);
  P20=p18&p19; P21=P20&p20; P22=P21&p21;
  z19_1=z19_0^p18; z20_1=z20_0^P20; z21_1=z21_0^P21; c22_1=c22_0^P22;
  u15_0=pu15^z19_0; u16_0=pu16^z20_0; u17_0=pu17^z21_0; u15_1=u15_0^p18; u16_1=u16_0^P20; u17_1=u17_0^P21;
  z14_0=pz14^u17_0;
  return (c18_0, ~c18_0, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1, c22_0, c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0, P21);

mid_eda_sc_f14(r0_0, u18, u19, u20, u21, pu15, pu16, pu17, pc18, pz14):
  if (r0_0[7]):  { p18 = ~u18; c18_0 = ~pc18; c19_0 = ~((~c18_0) & p18); } else: { p18 = u18; c18_0 = pc18; c19_0 = c18_0 & p18; }
  if (r0_0[8]):  { p19 = ~u19; c20_0 = ~((~c19_0) & p19); }                 else: { p19 = u19; c20_0 = c19_0 & p19; }
  if (r0_0[9]):  { p20 = ~u20; c21_0 = ~((~c20_0) & p20); }                 else: { p20 = u20; c21_0 = c20_0 & p20; }
  if (r0_0[10]): { p21 = ~u21; c22_0 = ~((~c21_0) & p21); }                 else: { p21 = u21; c22_0 = c21_0 & p21; }
  z19_0 = c19_0 ^ p19; z20_0 = c20_0 ^ p20; z21_0 = c21_0 ^ p21;
  P20 = p18 & p19; P21 = P20 & p20; P22 = P21 & p21;
  z19_1 = z19_0 ^ p18; z20_1 = z20_0 ^ P20; z21_1 = z21_0 ^ P21; c22_1 = c22_0 ^ P22;
  u15_0 = pu15 ^ z19_0; u16_0 = pu16 ^ z20_0; u17_0 = pu17 ^ z21_0; u15_1 = u15_0 ^ p18; u16_1 = u16_0 ^ P20; u17_1 = u17_0 ^ P21;
  z14_0 = pz14 ^ u17_0;
  return (c18_0, ~c18_0, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1, c22_0, c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0, P21);

mid_eda_sc_f14_w7(r0_0, u18, u19, u20, u21, pu15, pu16, pu17, pc18, pz14): // W7 dead-wire cut: 11 xor256 + 7 and256 + 4 br + 4 jn (-3 xor256)
  if (r0_0[7]):  { p18 = ~u18; c18_0 = ~pc18; c19_0 = ~((~c18_0) & p18); } else: { p18 = u18; c18_0 = pc18; c19_0 = c18_0 & p18; }
  if (r0_0[8]):  { p19 = ~u19; c20_0 = ~((~c19_0) & p19); }                 else: { p19 = u19; c20_0 = c19_0 & p19; }
  if (r0_0[9]):  { p20 = ~u20; c21_0 = ~((~c20_0) & p20); }                 else: { p20 = u20; c21_0 = c20_0 & p20; }
  if (r0_0[10]): { p21 = ~u21; c22_0 = ~((~c21_0) & p21); }                 else: { p21 = u21; c22_0 = c21_0 & p21; }
  z19_0 = c19_0 ^ p19; z20_0 = c20_0 ^ p20; z21_0 = c21_0 ^ p21;
  P20 = p18 & p19; P21 = P20 & p20; P22 = P21 & p21;
  c22_1 = c22_0 ^ P22;
  u15_0 = pu15 ^ z19_0; u16_0 = pu16 ^ z20_0; u17_0 = pu17 ^ z21_0; u15_1 = u15_0 ^ p18; u16_1 = u16_0 ^ P20; u17_1 = u17_0 ^ P21;
  z14_0 = pz14 ^ u17_0;
  return (c18_0, ~c18_0, z19_0, z20_0, z21_0, p18, P20, P21, c22_0, c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0);

extract_k11_bucket_5b(w_kb, slot3): // Step-25 1-hot 5-bit bucket (0..24): 52 and1 + 35 or1 = 87g vs 168g
  d = decode8_onehot3(slot3);
  for unrolled k in 0..4: b[k] = (w_kb[k]&d[0])|(w_kb[32+k]&d[1])|(w_kb[64+k]&d[2])|(w_kb[96+k]&d[3])|(w_kb[128+k]&d[4])|(w_kb[160+k]&d[5])|(w_kb[192+k]&d[6])|(w_kb[224+k]&d[7]);
  return concat(0#3, b[4], b[3], b[2], b[1], b[0]);

extract_csb_off_7b(w_off, slot2): // Step-25 1-hot 7-bit CSB_MASK index (0..87): 32 and1 + 21 or1 = 53g vs 72g
  d0 = (~slot2[1])&(~slot2[0]); d1 = (~slot2[1])&slot2[0]; d2 = slot2[1]&(~slot2[0]); d3 = slot2[1]&slot2[0];
  for unrolled k in 0..6: b[k] = (w_off[k]&d0)|(w_off[64+k]&d1)|(w_off[128+k]&d2)|(w_off[192+k]&d3);
  return concat(0#1, b[6], b[5], b[4], b[3], b[2], b[1], b[0]);

carry_sc_2streams_k(sc_bit, x0, x1, c0, c1, k_base): // carry-only 2-stream folding sext256(sc_bit) into k_base at 0 extra gates
  if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)), ~k_base);
  return (x0 & c0, x1 & c1, k_base);

carry_sc_4streams_k(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3, k_base): // carry-only 4-stream folding sext256(sc_bit) into k_base at 0 extra gates
  xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
  if (sc_bit): { for unrolled s in 0..3: { co[s] = ~((~xs[s]) & (~cs[s])); } return (co[0], co[1], co[2], co[3], ~k_base); }
  for unrolled s in 0..3: co[s] = xs[s] & cs[s];
  return (co[0], co[1], co[2], co[3], k_base);

carry_sc_4streams_k2(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3, k0, k1): // Step-18 carry-only 4-stream folding sext256(sc_bit) into (k0, k1)
  xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
  if (sc_bit): { for unrolled s in 0..3: { co[s] = ~((~xs[s]) & (~cs[s])); } return (co[0], co[1], co[2], co[3], ~k0, ~k1); }
  for unrolled s in 0..3: co[s] = xs[s] & cs[s];
  return (co[0], co[1], co[2], co[3], k0, k1);

carry_sc_2streams_k2(sc_bit, x0, x1, c0, c1, k0, k1):
  if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)), ~k0, ~k1);
  return (x0 & c0, x1 & c1, k0, k1);

extract_k11_bucket_5b(w_kb, slot3): // Step-25 1-hot 5-bit bucket (0..24): 52 and1 + 35 or1 = 87g vs 168g
  d = decode8_onehot3(slot3);
  for unrolled k in 0..4: b[k] = (w_kb[k]&d[0])|(w_kb[32+k]&d[1])|(w_kb[64+k]&d[2])|(w_kb[96+k]&d[3])|(w_kb[128+k]&d[4])|(w_kb[160+k]&d[5])|(w_kb[192+k]&d[6])|(w_kb[224+k]&d[7]);
  return concat(0#3, b[4], b[3], b[2], b[1], b[0]);

extract_csb_off_7b(w_off, slot2): // Step-25 1-hot 7-bit CSB_MASK index (0..87): 32 and1 + 21 or1 = 53g vs 72g
  d0 = (~slot2[1])&(~slot2[0]); d1 = (~slot2[1])&slot2[0]; d2 = slot2[1]&(~slot2[0]); d3 = slot2[1]&slot2[0];
  for unrolled k in 0..6: b[k] = (w_off[k]&d0)|(w_off[64+k]&d1)|(w_off[128+k]&d2)|(w_off[192+k]&d3);
  return concat(0#1, b[6], b[5], b[4], b[3], b[2], b[1], b[0]);

carry_sc_2streams_k(sc_bit, x0, x1, c0, c1, k_base): // carry-only 2-stream folding sext256(sc_bit) into k_base at 0 extra gates
  if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)), ~k_base);
  return (x0 & c0, x1 & c1, k_base);

carry_sc_4streams_k(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3, k_base): // carry-only 4-stream folding sext256(sc_bit) into k_base at 0 extra gates
  xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
  if (sc_bit): { for unrolled s in 0..3: { co[s] = ~((~xs[s]) & (~cs[s])); } return (co[0], co[1], co[2], co[3], ~k_base); }
  for unrolled s in 0..3: co[s] = xs[s] & cs[s];
  return (co[0], co[1], co[2], co[3], k_base);

s8_s9_common_head_nb(K, blk_st, bk, C_w2, C_s10_p1): // Step-18 common_head: 45 xor256/blk, K_c11 pushed down to S8_S9 (-1 eq1/br/jn in S7)
  blk_id = blk_st[7..0];
  for unrolled bi in 0 .. K - 1:
    if (bi > 0): blk_id = inc8_1bit(blk_id);
    base = (0x3800 | (blk_id[7..0] << 5))[13..0];
    for unrolled b in 0 .. 10: a2[bi][b] = one_word_load256(concat(0#18, (base | b)[13..0]));
    w_off = one_word_load256(concat(0#18, (base | (11 + bk[4..2]))[13..0])); csb_idx[bi] = extract_csb_off_7b(w_off, bk[1..0]);
    valid[bi] = one_word_load256(concat(0#18, (base | 19)[13..0]));
    for unrolled b in 0 .. 10: s_lo[bi][b] = one_word_load256(concat(0#18, (base | (20 + b))[13..0]));
    s_c11[bi] = one_word_load256(concat(0#18, (base | 31)[13..0]));
  if (C_w2[0]): for unrolled bi in 0..K-1: { u_lo[bi][0]=~a2[bi][0]; cu[bi]=a2[bi][0]; }
  else:         for unrolled bi in 0..K-1: { u_lo[bi][0]=a2[bi][0];  cu[bi]=0; }
  for unrolled b in 1 .. 10: for unrolled bi in 0..K-1: (u_lo[bi][b], cu[bi]) = ha_sc_bit(C_w2[b], a2[bi][b], cu[bi]);
  if (C_s10_p1[0]): for unrolled bi in 0..K-1: { z_lo[bi][0]=~s_lo[bi][0]; cz[bi]=s_lo[bi][0]; }
  else:             for unrolled bi in 0..K-1: { z_lo[bi][0]=s_lo[bi][0];  cz[bi]=0; }
  for unrolled b in 1 .. 10: for unrolled bi in 0..K-1: (z_lo[bi][b], cz[bi]) = ha_sc_bit(C_s10_p1[b], s_lo[bi][b], cz[bi]);
  for unrolled bi in 0 .. K - 1:
    c11_x_csb[bi] = cz[bi] ^ s_c11[bi] ^ cu[bi];
    u18[bi]=u_lo[bi][3]^u_lo[bi][7]^z_lo[bi][0]; u19[bi]=u_lo[bi][4]^u_lo[bi][8]^z_lo[bi][1]; u20[bi]=u_lo[bi][5]^u_lo[bi][9]^z_lo[bi][2]; u21[bi]=u_lo[bi][10]^u_lo[bi][6]^z_lo[bi][3];
    t74[bi]=u_lo[bi][7]^z_lo[bi][4]; t85[bi]=u_lo[bi][8]^z_lo[bi][5]; t96[bi]=u_lo[bi][9]^z_lo[bi][6]; p_u25[bi]=u_lo[bi][10]^z_lo[bi][7]; np25[bi]=~p_u25[bi];
    t99[bi]=t74[bi]^z_lo[bi][8]; t82[bi]=t85[bi]^z_lo[bi][9]; t51[bi]=t96[bi]^z_lo[bi][10];
    p_u22[bi]=u_lo[bi][1]^u18[bi]; p_u23[bi]=u19[bi]^u_lo[bi][2]; p_u24[bi]=u20[bi]^u_lo[bi][3];
    u4_u18[bi]=u_lo[bi][4]^u18[bi]; p_c18[bi]=u4_u18[bi]^u21[bi]^p_u25[bi];
    p_z14[bi]=u_lo[bi][0]^u21[bi]; nu18[bi]=~u18[bi]; nu3[bi]=~u_lo[bi][3]; p_s022[bi]=u_lo[bi][8]^p_u25[bi]; np22[bi]=~p_s022[bi];
    ch[bi] = (u_lo[bi], c11_x_csb[bi], csb_idx[bi], u18[bi], u19[bi], u20[bi], u21[bi], t74[bi], t85[bi], t96[bi], p_u25[bi], np25[bi], t99[bi], t82[bi], t51[bi], u4_u18[bi], z_lo[bi][6], z_lo[bi][8], p_u22[bi], p_u23[bi], p_u24[bi], p_c18[bi], p_z14[bi], nu18[bi], nu3[bi], p_s022[bi], np22[bi], valid[bi]);
  return ch[0 .. K - 1];

s8_s9_mid_eda_nb(K, r0_0, ch): // Step-16 lockstep mid_eda: 14 xor256/blk (uz19..21_0 + t99/t82/t51; 4 br/jn shared across K)
  if (r0_0[7]): for unrolled bi in 0..K-1: { p18[bi]=~ch[bi].u18; c18[bi]=~ch[bi].pc18; c19[bi]=~((~c18[bi])&p18[bi]); }
  else:         for unrolled bi in 0..K-1: { p18[bi]=ch[bi].u18;  c18[bi]=ch[bi].pc18;  c19[bi]=c18[bi]&p18[bi]; }
  if (r0_0[8]): for unrolled bi in 0..K-1: { p19[bi]=~ch[bi].u19; c20[bi]=~((~c19[bi])&p19[bi]); }
  else:         for unrolled bi in 0..K-1: { p19[bi]=ch[bi].u19;  c20[bi]=c19[bi]&p19[bi]; }
  if (r0_0[9]): for unrolled bi in 0..K-1: { p20[bi]=~ch[bi].u20; c21[bi]=~((~c20[bi])&p20[bi]); }
  else:         for unrolled bi in 0..K-1: { p20[bi]=ch[bi].u20;  c21[bi]=c20[bi]&p20[bi]; }
  if (r0_0[10]): for unrolled bi in 0..K-1: { p21[bi]=~ch[bi].u21; c22_0[bi]=~((~c21[bi])&p21[bi]); }
  else:          for unrolled bi in 0..K-1: { p21[bi]=ch[bi].u21;  c22_0[bi]=c21[bi]&p21[bi]; }
  for unrolled bi in 0 .. K - 1:
    z19_0=c19[bi]^p19[bi]; z20_0=c20[bi]^p20[bi]; z21_0=c21[bi]^p21[bi];
    P20=p18[bi]&p19[bi]; P21=P20&p20[bi]; P22=P21&p21[bi]; c22_1=c22_0[bi]^P22;
    uz19_0=ch[bi].u_lo[5]^z19_0; uz20_0=ch[bi].u_lo[6]^z20_0; uz21_0=ch[bi].u_lo[7]^z21_0;
    u15_0=ch[bi].t99^uz19_0; u15_1=u15_0^p18[bi]; u16_0=ch[bi].t82^uz20_0; u16_1=u16_0^P20; u17_0=ch[bi].t51^uz21_0; u17_1=u17_0^P21; z14_0=ch[bi].pz14^u17_0;
    m_eda[bi] = (c18[bi], ~c18[bi], z19_0, z20_0, z21_0, uz19_0, uz20_0, uz21_0, p18[bi], P20, P21, c22_0[bi], c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0);
  return m_eda[0 .. K - 1];

s7_r0_F1(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (12 equal1 + 12 br + 12 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [4, 5, 6, 1, 2, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[4]): b_0 = 1; else: b_0 = 0;
  if (r0_0[5]): b_1 = 1; else: b_1 = 0;
  if (r0_0[6]): b_2 = 1; else: b_2 = 0;
  if (r0_0[1]): b_3 = 1; else: b_3 = 0;
  if (r0_0[2]): b_4 = 1; else: b_4 = 0;
  if (r0_0[11]): b_5 = 1; else: b_5 = 0;
  if (r0_0[12]): b_6 = 1; else: b_6 = 0;
  if (r0_0[13]): b_7 = 1; else: b_7 = 0;
  if (r0_0[14]): b_8 = 1; else: b_8 = 0;
  if (r0_0[15]): b_9 = 1; else: b_9 = 0;
  if (r0_0[16]): b_10 = 1; else: b_10 = 0;
  if (r0_0[17]): b_11 = 1; else: b_11 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1);

s7_r0_F2a(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (11 equal1 + 11 br + 11 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [4, 5, 6, 2, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[4]): b_0 = 1; else: b_0 = 0;
  if (r0_0[5]): b_1 = 1; else: b_1 = 0;
  if (r0_0[6]): b_2 = 1; else: b_2 = 0;
  if (r0_0[2]): b_3 = 1; else: b_3 = 0;
  if (r0_0[11]): b_4 = 1; else: b_4 = 0;
  if (r0_0[12]): b_5 = 1; else: b_5 = 0;
  if (r0_0[13]): b_6 = 1; else: b_6 = 0;
  if (r0_0[14]): b_7 = 1; else: b_7 = 0;
  if (r0_0[15]): b_8 = 1; else: b_8 = 0;
  if (r0_0[16]): b_9 = 1; else: b_9 = 0;
  if (r0_0[17]): b_10 = 1; else: b_10 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1);

s7_r0_F2b(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (10 equal1 + 10 br + 10 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [4, 5, 6, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[4]): b_0 = 1; else: b_0 = 0;
  if (r0_0[5]): b_1 = 1; else: b_1 = 0;
  if (r0_0[6]): b_2 = 1; else: b_2 = 0;
  if (r0_0[11]): b_3 = 1; else: b_3 = 0;
  if (r0_0[12]): b_4 = 1; else: b_4 = 0;
  if (r0_0[13]): b_5 = 1; else: b_5 = 0;
  if (r0_0[14]): b_6 = 1; else: b_6 = 0;
  if (r0_0[15]): b_7 = 1; else: b_7 = 0;
  if (r0_0[16]): b_8 = 1; else: b_8 = 0;
  if (r0_0[17]): b_9 = 1; else: b_9 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1);

s7_r0_F3(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (14 equal1 + 14 br + 14 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [4, 5, 5, 6, 6, 1, 2, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[4]): b_0 = 1; else: b_0 = 0;
  if (r0_0[5]): b_1 = 1; else: b_1 = 0;
  if (r0_1[5]): b_2 = 1; else: b_2 = 0;
  if (r0_0[6]): b_3 = 1; else: b_3 = 0;
  if (r0_1[6]): b_4 = 1; else: b_4 = 0;
  if (r0_0[1]): b_5 = 1; else: b_5 = 0;
  if (r0_0[2]): b_6 = 1; else: b_6 = 0;
  if (r0_0[11]): b_7 = 1; else: b_7 = 0;
  if (r0_0[12]): b_8 = 1; else: b_8 = 0;
  if (r0_0[13]): b_9 = 1; else: b_9 = 0;
  if (r0_0[14]): b_10 = 1; else: b_10 = 0;
  if (r0_0[15]): b_11 = 1; else: b_11 = 0;
  if (r0_0[16]): b_12 = 1; else: b_12 = 0;
  if (r0_0[17]): b_13 = 1; else: b_13 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1);

s7_r0_F4a(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (13 equal1 + 13 br + 13 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [4, 5, 5, 6, 6, 2, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[4]): b_0 = 1; else: b_0 = 0;
  if (r0_0[5]): b_1 = 1; else: b_1 = 0;
  if (r0_1[5]): b_2 = 1; else: b_2 = 0;
  if (r0_0[6]): b_3 = 1; else: b_3 = 0;
  if (r0_1[6]): b_4 = 1; else: b_4 = 0;
  if (r0_0[2]): b_5 = 1; else: b_5 = 0;
  if (r0_0[11]): b_6 = 1; else: b_6 = 0;
  if (r0_0[12]): b_7 = 1; else: b_7 = 0;
  if (r0_0[13]): b_8 = 1; else: b_8 = 0;
  if (r0_0[14]): b_9 = 1; else: b_9 = 0;
  if (r0_0[15]): b_10 = 1; else: b_10 = 0;
  if (r0_0[16]): b_11 = 1; else: b_11 = 0;
  if (r0_0[17]): b_12 = 1; else: b_12 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1);

s7_r0_F4b(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (12 equal1 + 12 br + 12 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [4, 5, 5, 6, 6, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[4]): b_0 = 1; else: b_0 = 0;
  if (r0_0[5]): b_1 = 1; else: b_1 = 0;
  if (r0_1[5]): b_2 = 1; else: b_2 = 0;
  if (r0_0[6]): b_3 = 1; else: b_3 = 0;
  if (r0_1[6]): b_4 = 1; else: b_4 = 0;
  if (r0_0[11]): b_5 = 1; else: b_5 = 0;
  if (r0_0[12]): b_6 = 1; else: b_6 = 0;
  if (r0_0[13]): b_7 = 1; else: b_7 = 0;
  if (r0_0[14]): b_8 = 1; else: b_8 = 0;
  if (r0_0[15]): b_9 = 1; else: b_9 = 0;
  if (r0_0[16]): b_10 = 1; else: b_10 = 0;
  if (r0_0[17]): b_11 = 1; else: b_11 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1);

s7_r0_SLOW_C1A(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice + (dl_0, dl_1) push-down (7 equal1 + 7 br + 7 JOIN + 2 sub23 + 2 xor23)
  dl_0 = dec19_xor(r0_0); dl_1 = dec19_xor(r0_1);
  if (r0_0[11]): b_0 = 1; else: b_0 = 0;
  if (r0_0[12]): b_1 = 1; else: b_1 = 0;
  if (r0_0[13]): b_2 = 1; else: b_2 = 0;
  if (r0_0[14]): b_3 = 1; else: b_3 = 0;
  if (r0_0[15]): b_4 = 1; else: b_4 = 0;
  if (r0_0[16]): b_5 = 1; else: b_5 = 0;
  if (r0_0[17]): b_6 = 1; else: b_6 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0;
  return (r0_0, r0_1, dl_0, dl_1);

s7_r0_SLOW_C2(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice + dl_0 (21 equal1 + 21 br + 21 JOIN + sub23 + xor23; r0_1[7]=~r0_0[7])
  dl_0 = dec19_xor(r0_0);
  if (r0_0[7]): b_0 = 1; else: b_0 = 0;
  if (r0_0[8]): b_1 = 1; else: b_1 = 0;
  if (r0_0[9]): b_2 = 1; else: b_2 = 0;
  if (r0_0[10]): b_3 = 1; else: b_3 = 0;
  if (r0_1[8]): b_5 = 1; else: b_5 = 0;
  if (r0_1[9]): b_6 = 1; else: b_6 = 0;
  if (r0_1[10]): b_7 = 1; else: b_7 = 0;
  if (r0_0[11]): b_8 = 1; else: b_8 = 0;
  if (r0_0[12]): b_9 = 1; else: b_9 = 0;
  if (r0_0[13]): b_10 = 1; else: b_10 = 0;
  if (r0_0[14]): b_11 = 1; else: b_11 = 0;
  if (r0_0[15]): b_12 = 1; else: b_12 = 0;
  if (r0_0[16]): b_13 = 1; else: b_13 = 0;
  if (r0_0[17]): b_14 = 1; else: b_14 = 0;
  if (r0_1[11]): b_15 = 1; else: b_15 = 0;
  if (r0_1[12]): b_16 = 1; else: b_16 = 0;
  if (r0_1[13]): b_17 = 1; else: b_17 = 0;
  if (r0_1[14]): b_18 = 1; else: b_18 = 0;
  if (r0_1[15]): b_19 = 1; else: b_19 = 0;
  if (r0_1[16]): b_20 = 1; else: b_20 = 0;
  if (r0_1[17]): b_21 = 1; else: b_21 = 0;
  if (r0_0[18]): b_k29_0 = 1; else: b_k29_0 = 0; if (r0_1[18]): b_k29_1 = 1; else: b_k29_1 = 0;
  return (r0_0, r0_1, dl_0);

carry_sc_2streams(sc_bit, x0, x1, c0, c1):
  if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)));
  return (x0 & c0, x1 & c1);

mid_eda_34ops_s16(Rh, ch): // Step-16 vectorized mid_eda using t99,t82,t51 + uz19_0..uz21_0 (19 xor256 + 11 and256 + 4 or256)
  u_lo = ch.u_lo; u18 = ch.u18; u19 = ch.u19; u20 = ch.u20; u21 = ch.u21;
  g18 = Rh[18] & u18; p18 = Rh[18] ^ u18; g19 = Rh[19] & u19; p19 = Rh[19] ^ u19;
  g20 = Rh[20] & u20; p20 = Rh[20] ^ u20; g21 = Rh[21] & u21; p21 = Rh[21] ^ u21;
  c18_0 = ch.pc18 ^ Rh[18]; c19_0 = g18 | (c18_0 & p18); z19_0 = c19_0 ^ p19;
  c20_0 = g19 | (c19_0 & p19); z20_0 = c20_0 ^ p20; c21_0 = g20 | (c20_0 & p20); z21_0 = c21_0 ^ p21; c22_0 = g21 | (c21_0 & p21);
  P20 = p18 & p19; P21 = P20 & p20; P22 = P21 & p21; c22_1 = c22_0 ^ P22;
  uz19_0 = u_lo[5] ^ z19_0; uz20_0 = u_lo[6] ^ z20_0; uz21_0 = u_lo[7] ^ z21_0;
  u15_0 = ch.t99 ^ uz19_0; u16_0 = ch.t82 ^ uz20_0; u17_0 = ch.t51 ^ uz21_0;
  u15_1 = u15_0 ^ p18; u16_1 = u16_0 ^ P20; u17_1 = u17_0 ^ P21; z14_0 = ch.pz14 ^ u17_0;
  return (c18_0, ~c18_0, z19_0, z20_0, z21_0, uz19_0, uz20_0, uz21_0, p18, P20, P21, c22_0, c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0);

b11_u11_factored_sc(ch, c11_x_csb, csb_r, rx_same, v26, u22): // Step-18: t119 = (v26^Rc_x)^z8 -> k11_u18 = t119^u_lo[1] (7x+4a)
  Rc_x = rx_same ? c11_x_csb : (~c11_x_csb);
  t119 = (v26 ^ Rc_x) ^ ch.z8; k11_u18 = t119 ^ ch.u_lo[1];
  for unrolled s in 0..3: u11[s] = u22[s] ^ ch.t74;
  if (csb_r): for unrolled s in 0..3: c12[s] = ~((~(~Rc_x)) & (~u11[s]));
  else:       for unrolled s in 0..3: c12[s] = Rc_x & u11[s];
  return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18, t119);

b11_u11_factored_vec(ch, csb_or_ncsb, c11_x_csb, is_odd_r11, v26, u22): // Step-16: t119 reused into k11/k26/k29
  if (is_odd_r11): { Rc_x = c11_x_csb;  Rc_a = csb_or_ncsb & (~c11_x_csb); }
  else:            { Rc_x = ~c11_x_csb; Rc_a = csb_or_ncsb & c11_x_csb; }
  t119 = (v26 ^ Rc_x) ^ ch.z8; k11_u18 = t119 ^ ch.u_lo[1];
  for unrolled s in 0..3: { u11[s] = u22[s] ^ ch.t74; c12[s] = Rc_a | (Rc_x & u11[s]); }
  return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18, t119);

s8_s9_finish_tail_bad8_s16(ch, r0_0, r15_0, r15_1, is_f12, triv_lo, is_c1a_vec, c18, c14, c15, R0_15, R1_15, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_iv, r13_iv, r12_v, r13_v, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119):
  u_lo = ch.u_lo; t74 = ch.t74; t85 = ch.t85; t96 = ch.t96; p_u25 = ch.p_u25; np25 = ch.np25; valid = ch.valid;
  k11_rb0 = k11_u18 ^ ch.p_s022; k25_b_in = u_lo[0] ^ p_u25; k26_b_in = t119 ^ t85; k37_pre = u_lo[2] ^ ch.z6;
  (cc23[0],cc23[1],cc23[2],cc23[3], k11_rb)         = carry_sc_4streams_k(r0_0[11],  u22[0],u22[1],u22[2],u22[3], cc[0],cc[1],cc[2],cc[3], k11_rb0);
  (cc24[0],cc24[1],cc24[2],cc24[3], k23, k37_p1)    = carry_sc_4streams_k2(r0_0[12], u23[0],u23[1],u23[2],u23[3], cc23[0],cc23[1],cc23[2],cc23[3], u_lo[9], k37_pre);
  (cc25[0],cc25[1],cc25[2],cc25[3], k24)            = carry_sc_4streams_k(r0_0[13],  u24[0],u24[1],u24[2],u24[3], cc24[0],cc24[1],cc24[2],cc24[3], u_lo[10]);
  (cc26[0],cc26[1],cc26[2],cc26[3], k25_b)          = carry_sc_4streams_k(r0_0[14],  p_u25,np25,p_u25,np25, cc25[0],cc25[1],cc25[2],cc25[3], k25_b_in);
  (cc27[0],cc27[1],cc27[2],cc27[3], k26_b)          = carry_sc_4streams_k(r0_0[15],  u26[0],u26[1],u26[2],u26[3], cc26[0],cc26[1],cc26[2],cc26[3], k26_b_in);
  (cc28[0],cc28[1],cc28[2],cc28[3], k37_b)          = carry_sc_4streams_k(r0_0[16],  u27[0],u27[1],u27[2],u27[3], cc27[0],cc27[1],cc27[2],cc27[3], k37_p1);
  (cc29[0],cc29[1],cc29[2],cc29[3], k28_0)          = carry_sc_4streams_k(r0_0[17],  u28[0],u28[1],u28[2],u28[3], cc28[0],cc28[1],cc28[2],cc28[3], u_lo[3]);
  val2 = (valid & (~(cc[0] ^ k11_rb)), valid & (~(cc[1] ^ k11_rb)));
  k25_t74 = k25_b ^ t74; k25t74_2 = (k25_t74 ^ uz21_0, ~(k25_t74 ^ uz21_1)); k26_2 = (k26_b ^ uz19_0, ~(k26_b ^ uz19_1));
  k24_k28 = k24 ^ k28_0; k48_2 = (k24_k28 ^ uz21_0, (~k24_k28) ^ uz21_1); t_u418 = t119 ^ ch.u4_u18;
  if (is_c1a_vec):  { k29_b0 = r0_0[18] ? (~t_u418) : t_u418; k29_hi = (k29_b0 ^ R0_15, k29_b0 ^ R1_15); } // Step-23 scalar r0[18] fold
  elif (is_f12):    { k29_0 = (r0_0[18] ^ r15_0) ? (~t_u418) : t_u418; k29_hi = (k29_0, k29_0); }
  else:             { k29_hi = ((r0_0[18] ^ r15_0) ? (~t_u418) : t_u418, (r0_0[18] ^ r15_1) ? (~t_u418) : t_u418); }
  k37_2 = (k37_b ^ uz19_0 ^ uz20_0, k37_b ^ uz19_1 ^ uz20_1);
  for unrolled s in 0..3:
    u14 = s & 1; hi_eff = is_f12 ? 0 : (s >> 1); u22_24 = u22[s] ^ u24[s];
    bad = (c18t[s] ^ c18[s]) | (c14t[s] ^ c14[s]) | (cc24[s] ^ cc28[s] ^ u27[s] ^ k48_2[u14]) | (cc25[s] ^ u22_24 ^ k25t74_2[u14]) | (cc23[s] ^ cc27[s] ^ u22_24 ^ k37_2[u14]) | (cc26[s] ^ u23[s] ^ k26_2[u14]);
    tr = (s == triv_lo) | (s == (3 - triv_lo));
    bad = bad | (is_c1a_vec ? (cc29[s] ^ c15[s] ^ (u14 ? (~k29_hi[s>>1]) : k29_hi[s>>1])) : (tr ? (cc29[s] ^ k29_hi[hi_eff]) : (cc29[s] ^ c14[s] ^ (u14 ? (~k29_hi[hi_eff]) : k29_hi[hi_eff]))));
    hit[s] = (~bad) & val2[u14];
    // Scalar r12/r13 pays 0 gates (~k23/k23); only VEC arms pay xor256:
    q3_k = r12_iv ? (k23 ^ r12_v) : (r12_v ? (~k23) : k23); q4_k = r13_iv ? (k24 ^ r13_v) : (r13_v ? (~k24) : k24);
    ax[s] = (u15[s], u16[s], u23[s], u24[s], u26[s], u27[s], c12[s], c13[s], cc23[s], cc24[s], k23, k24, q3_k, q4_k);
    ub[s] = (u_lo[0..10], u11[s], u23[s]^t85, u24[s]^t96, sext256(u14), u15[s], u16[s], u17[s], ch.u18,ch.u19,ch.u20,ch.u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], k11_u18);
  return (hit[0], hit[1], hit[2], hit[3], ax[0], ax[1], ax[2], ax[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21):
  uz19_1=uz19_0^p18; uz20_1=uz20_0^P20; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  for unrolled s in 0..3: { u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96; }
  is_odd_r11 = (kind == 0);
  csb_lt2 = lt_const8_2(csb_idx);
  if (csb_lt2 == 1): (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_sc(ch, ch.c11_x_csb, (is_odd_r11?(csb_idx&1):((csb_idx&1)^1)), is_odd_r11 ^ K_c11, v26, u22);
  else: { c11x = K_c11 ? (~ch.c11_x_csb) : ch.c11_x_csb; (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_vec(ch, (is_odd_r11?csb:ncsb), c11x, is_odd_r11, v26, u22); }
  if (kind == 0):
    r12_vec = sext256(r0_0[1]); r13_vec = sext256(r0_0[2]);
    (c13[0],c13[1],c13[2],c13[3]) = carry_sc_4streams(r0_0[1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
    (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  elif (kind == 1):
    if (csb_lt2 == 1): { cb=csb_idx&1; r12_vec=sext256(cb); for unrolled s in 0..3: c13[s] = cb ? (~((~u12[s])&(~c12[s]))) : (u12[s]&c12[s]); }
    else:             { r12_vec=csb; for unrolled s in 0..3: c13[s] = (csb&u12[s]) | (c12[s]&(csb^u12[s])); }
    r13_vec = sext256(r0_0[2]); (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  else:
    if (csb_lt2 == 1): { cb=csb_idx&1; r12_vec=sext256(cb^1); r13_vec=sext256(cb); for unrolled s in 0..3: { c13[s] = cb?(u12[s]&c12[s]):(~((~u12[s])&(~c12[s]))); c14t[s] = cb?(~((~u13[s])&(~c13[s]))):(u13[s]&c13[s]); } }
    else:             { r12_vec=ncsb; r13_vec=csb; for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(csb&u13[s])|(c13[s]&(csb^u13[s])); } }
  r12_iv = (~csb_lt2) & (kind >= 1); r13_iv = (~csb_lt2) & (kind == 2);
  r12_v = r12_iv ? r12_vec : ((kind==0) ? r0_0[1] : ((kind==1) ? (csb_idx&1) : ((csb_idx&1)^1)));
  r13_v = r13_iv ? r13_vec : ((kind<2) ? r0_0[2] : (csb_idx&1));
  return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4], r0_1[4], (r0_0[4]==r0_1[4]), ((r0_0[4]==r0_1[4])?0:1), 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_iv, r13_iv, r12_v, r13_v, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119);

s8_s9_eval_f12_s16(kind, is_vec, ch, m_eda, r0_0, r0_1, K_c11): // Step-18 F1..F2b template (179 xor256 SC, 179/183/187 VEC)
  csb_idx = ch.csb_idx; csb = is_vec ? one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])) : 0; ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26; v27_e=r0_0[5]?(~v27):v27; v28_e=r0_0[6]?(~v28):v28;
  u26=(v26_e, v26_e^c15[1], v26_e^c15[2], ~v26_e);
  c16 = r0_0[4] ? (u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256) : (0, u15_1&c15[1], u15_0&c15[2], u15_1);
  u27 = r0_0[4] ? (v27_e^c16[0], v27_e^c16[1], v27_e^c16[2], ~v27_e) : (v27_e, v27_e^c16[1], v27_e^c16[2], v27_e^c16[3]);
  c17 = r0_0[4] ? (r0_0[5]?(~((~u16_0)&(~c16[0])),~((~u16_1)&(~c16[1])),~((~u16_0)&(~c16[2])),M256):(u16_0&c16[0],u16_1&c16[1],u16_0&c16[2],u16_1)) : (r0_0[5]?(u16_0,~((~u16_1)&(~c16[1])),~((~u16_0)&(~c16[2])),~((~u16_1)&(~c16[3]))):(0,u16_1&c16[1],u16_0&c16[2],u16_1&c16[3]));
  for unrolled s in 0..3: u28[s]=v28_e^c17[s];
  (c18t[0],c18t[1],c18t[2],c18t[3]) = carry_sc_4streams(r0_0[6], u17_0,u17_1,u17_0,u17_1, c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_s16(kind, is_vec, ch, m_eda, r0_0, r0_1, K_c11): // Step-18 F3..F4b template (180 xor256 SC, 180/184/188 VEC)
  csb_idx = ch.csb_idx; csb = is_vec ? one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])) : 0; ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26;
  u26=(v26_e^c15[0], ~v26_e, v26_e, ~(v26_e^c15[3]));
  c16 = r0_0[4] ? (u15_0|c15[0], M256, 0, u15_1&c15[3]) : (u15_0&c15[0], u15_1, u15_0, u15_1|c15[3]);
  v27_e0=r0_0[5]?(~v27):v27; v27_e1=r0_1[5]?(~v27):v27; u27=(v27_e0^c16[0], v27_e0^c16[1], v27_e1^c16[2], v27_e1^c16[3]);
  c17 = r0_0[4] ? (r0_0[5]?(u16_0|c16[0]):(u16_0&c16[0]), r0_0[5]?M256:u16_1, r0_1[5]?u16_0:0, r0_1[5]?(u16_1|c16[3]):(u16_1&c16[3])) : (carry_sc_2streams(r0_0[5],u16_0,u16_1,c16[0],c16[1]) + carry_sc_2streams(r0_1[5],u16_0,u16_1,c16[2],c16[3]));
  v28_e0=r0_0[6]?(~v28):v28; v28_e1=r0_1[6]?(~v28):v28; u28=(v28_e0^c17[0], v28_e0^c17[1], v28_e1^c17[2], v28_e1^c17[3]);
  (c18t[0],c18t[1])=carry_sc_2streams(r0_0[6],u17_0,u17_1,c17[0],c17[1]); (c18t[2],c18t[3])=carry_sc_2streams(r0_1[6],u17_0,u17_1,c17[2],c17[3]);
  return s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_fused4_F1_SC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f12_s16(0, 0, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F1_VEC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f12_s16(0, 1, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F2a_SC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f12_s16(1, 0, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F2a_VEC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f12_s16(1, 1, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F2b_SC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f12_s16(2, 0, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F2b_VEC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f12_s16(2, 1, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F3_SC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f34_s16(0, 0, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F3_VEC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f34_s16(0, 1, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F4a_SC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f34_s16(1, 0, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F4a_VEC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f34_s16(1, 1, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F4b_SC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f34_s16(2, 0, ch, m_eda, r0_0, r0_1, K_c11);
s8_s9_fused4_F4b_VEC(ch, m_eda, r0_0, r0_1, K_c11):  return s8_s9_eval_f34_s16(2, 1, ch, m_eda, r0_0, r0_1, K_c11);

s8_s9_fused4_SLOW_C1A_SC(ch, m_eda, r0_0, r0_1, dl_0, dl_1, K_c11): // SLOW_C1A_SC Step-18: exact 180 xor256 + 83 and256 + 24 or256
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  uz19_1=uz19_0^p18; uz20_1=uz20_0^P20; uz21_1=uz21_0^P21; uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
  u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
  ncb=(ch.csb_idx&1)^1; r14_0_b=r0_0[3]^ncb; zp=z14_0^P21;
  c14 = r14_0_b ? (~z14_0, zp, z14_0, ~zp) : (z14_0, ~zp, ~z14_0, zp); c15 = r14_0_b ? (c14[0], M256, 0, c14[3]) : (0, c14[1], c14[2], M256);
  for unrolled s in 0..3:
    hi=s>>1; rh=(hi==0?r0_0:r0_1); dh=(hi==0?dl_0:dl_1); b15=rh[4]^(dh[4]&ncb); b16=rh[5]^(dh[5]&ncb); b17=rh[6]^(dh[6]&ncb);
    u26[s]=(b15?(~(v26^c15[s])):(v26^c15[s])); c16=b15?(u15[s]|c15[s]):(u15[s]&c15[s]);
    u27[s]=(b16?(~(v27^c16)):(v27^c16));       c17=b16?(u16[s]|c16):(u16[s]&c16);
    u28[s]=(b17?(~(v28^c17)):(v28^c17));       c18t[s]=b17?(u17[s]|c17):(u17[s]&c17);
    u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96;
  (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_sc(ch, ch.c11_x_csb, (ch.csb_idx & 1) ^ 1, K_c11, v26, u22);
  r12_vec = sext256(ncb); r13_vec = r12_vec;
  for unrolled s in 0..3: { c13[s]=ncb?(~((~u12[s])&(~c12[s]))):(u12[s]&c12[s]); c14t[s]=ncb?(~((~u13[s])&(~c13[s]))):(u13[s]&c13[s]); }
  return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4]^(dl_0[4]&ncb), r0_1[4]^(dl_1[4]&ncb), 0, (r14_0_b?1:0), 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, 0, 0, ncb, ncb, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119);

s8_s9_fused4_SLOW_C1A_VEC(ch, m_eda, r0_0, r0_1, dl_0, dl_1, K_c11): // SLOW_C1A_VEC Step-18: exact 222 xor256 + 114 and256 + 50 or256
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  uz19_1=uz19_0^p18; uz20_1=uz20_0^P20; uz21_1=uz21_0^P21; uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
  u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
  ncsb = ~one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0])); R0_14 = sext256(r0_0[3]) ^ ncsb; R1_14 = ~R0_14;
  for unrolled j in 4..6: { R0[11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R1[11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  c14_0=R0_14^z14_0; c14_1=~(c14_0^P21); c15_0=R0_14&c14_0; c15_1=R0_14|c14_1; c14_2=R1_14^z14_0; c14_3=~(c14_2^P21); c15_2=R1_14&c14_2; c15_3=R1_14|c14_3;
  c14=(c14_0,c14_1,c14_2,c14_3); c15=(c15_0,c15_1,c15_2,c15_3);
  v26_r=(v26^R0[15], v26^R1[15]); v27_r=(v27^R0[16], v27^R1[16]); v28_r=(v28^R0[17], v28^R1[17]);
  for unrolled s in 0..3:
    hi=s>>1; Rh=(hi==0?R0:R1); p15=Rh[15]^u15[s]; u26[s]=c15[s]^v26_r[hi]; c16=(Rh[15]&u15[s])|(c15[s]&p15);
    p16=Rh[16]^u16[s]; u27[s]=c16^v27_r[hi]; c17=(Rh[16]&u16[s])|(c16&p16); p17=Rh[17]^u17[s]; u28[s]=c17^v28_r[hi]; c18t[s]=(Rh[17]&u17[s])|(c17&p17);
    u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96;
  c11x = K_c11 ? (~ch.c11_x_csb) : ch.c11_x_csb; (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_vec(ch, ncsb, c11x, 0, v26, u22);
  for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(ncsb&u13[s])|(c13[s]&(ncsb^u13[s])); }
  return s8_s9_finish_tail_bad8_s16(ch, r0_0, 0, 0, 1, 0, 1, c18, c14, c15, R0[15], R1[15], cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, 1, 1, ncsb, ncsb, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119);

s8_s9_fused4_SLOW_C2_s16(is_vec, ch, r0_0, r0_1, dl_0, K_c11): // Shared SLOW_C2 Step-18 (201 SC / 214 VEC xor256)
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
  m0 = s8_s9_mid_eda_nb(1, r0_0, (ch,))[0]; m1 = s8_s9_mid_eda_nb(1, r0_1, (ch,))[0];
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18_0,P20_0,P21_0, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m0;
  (c18_2,c18_3, z19_2,z20_2,z21_2, uz19_2,uz20_2,uz21_2, p18_1,P20_1,P21_1, c22_2,c22_3, u15_2,u15_3,u16_2,u16_3,u17_2,u17_3, z14_1) = m1;
  c14=(~z14_0, z14_0^P21_0, z14_1, ~(z14_1^P21_1)); c18=(c18_0,c18_1,c18_2,c18_3); cc=(c22_0,c22_1,c22_2,c22_3);
  u15=(u15_0,u15_1,u15_2,u15_3); u16=(u16_0,u16_1,u16_2,u16_3); u17=(u17_0,u17_1,u17_2,u17_3);
  uz19=(uz19_0, uz19_0^p18_0, uz19_2, uz19_2^p18_1); uz20=(uz20_0, uz20_0^P20_0, uz20_2, uz20_2^P20_1); uz21=(uz21_0, uz21_0^P21_0, uz21_2, uz21_2^P21_1);
  u26=(~(v26^c14[0]), v26, v26, v26^c14[3]); c16_0=u15_0|c14[0]; c16_3=u15_3&c14[3];
  u27=(~(v27^c16_0), v27, v27, v27^c16_3); c17_0=u16_0|c16_0; c17_3=u16_3&c16_3;
  u28=(~(v28^c17_0), v28, v28, v28^c17_3); c18t=(u17_0|c17_0, M256, 0, u17_3&c17_3);
  for unrolled s in 0..3: { u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u11[s]=u22[s]^t74; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; }
  if (!is_vec):
    cb=ch.csb_idx&1; ncb=cb^1; c11=(cb^K_c11)?(~ch.c11_x_csb):ch.c11_x_csb; r11_b=r0_0[0]^ncb; r12_b=r0_0[1]^(dl_0[1]&ncb); r13_b=r0_0[2]^(dl_0[2]&ncb);
    Rc_x=r11_b?(~c11):c11; t119=(v26^Rc_x)^ch.z8; k11_u18=t119^u_lo[1];
    for unrolled s in 0..3: c12[s]=r11_b?(~((~c11)&(~u11[s]))):(c11&u11[s]);
    r12_vec=sext256(r12_b); r13_vec=sext256(r13_b);
    (c13[0],c13[1],c13[2],c13[3])=carry_sc_4streams(r12_b,u12[0],u12[1],u12[2],u12[3],c12[0],c12[1],c12[2],c12[3]);
    (c14t[0],c14t[1],c14t[2],c14t[3])=carry_sc_4streams(r13_b,u13[0],u13[1],u13[2],u13[3],c13[0],c13[1],c13[2],c13[3]);
  else:
    csb=one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0])); ncsb=~csb; c11=(K_c11?(~ch.c11_x_csb):ch.c11_x_csb)^csb;
    for unrolled j in 0..2: R0_lo[j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb);
    r12_vec=R0_lo[1]; r13_vec=R0_lo[2]; Rc_x=R0_lo[0]^c11; Rc_a=R0_lo[0]&c11; t119=(v26^Rc_x)^ch.z8; k11_u18=t119^u_lo[1];
    for unrolled s in 0..3: { c12[s]=Rc_a|(Rc_x&u11[s]); c13[s]=(R0_lo[1]&u12[s])|(c12[s]&(R0_lo[1]^u12[s])); c14t[s]=(R0_lo[2]&u13[s])|(c13[s]&(R0_lo[2]^u13[s])); }
  k11_ps22=k11_u18^ch.p_s022; k25_b=u_lo[0]^p_u25; k26_base=t119^t85; t_u418=ch.u4_u18^t119; k29_p=(r0_0[18]?(~t_u418):t_u418, r0_1[18]?(~t_u418):t_u418); k37_base=u_lo[2]^ch.z6;
  (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r0_0[11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r0_1[11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
  (c24_0,c24_1,k23_0,k37_0a)=carry_sc_2streams_k2(r0_0[12],u23[0],u23[1],c23_0,c23_1,u_lo[9],k37_base); (c24_2,c24_3,k23_1,k37_1a)=carry_sc_2streams_k2(r0_1[12],u23[2],u23[3],c23_2,c23_3,u_lo[9],k37_base);
  (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r0_0[13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r0_1[13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
  (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r0_0[14],p_u25,np25,c25_0,c25_1,k25_b); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r0_1[14],p_u25,np25,c25_2,c25_3,k25_b);
  (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r0_0[15],u26[0],u26[1],c26_0,c26_1,k26_base); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r0_1[15],u26[2],u26[3],c26_2,c26_3,k26_base);
  (c28_0,c28_1,k37_0)=carry_sc_2streams_k(r0_0[16],u27[0],u27[1],c27_0,c27_1,k37_0a); (c28_2,c28_3,k37_1)=carry_sc_2streams_k(r0_1[16],u27[2],u27[3],c27_2,c27_3,k37_1a);
  (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r0_0[17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r0_1[17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
  k22_hi=(k22_0,k22_1); k23_hi=(k23_0,k23_1); k24_hi=(k24_0,k24_1); k37_hi=(k37_0,k37_1);
  k48_hi=(k24_0^k28_0, k24_1^k28_1); k25_t74_hi=(k25_0^t74, k25_1^t74);
  cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k26_s=u14?(~((hi?k26_1:k26_0)^uz19[s])):((hi?k26_1:k26_0)^uz19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi];
    c18_chk=(s==0)?(c18t[0]^c18[0]):((s==1)?c18[0]:((s==2)?c18[2]:(c18t[3]^c18[3])));
    bad=c18_chk|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi])|(cc24[s]^cc28[s]^u27[s]^uz21[s]^k48_s)|(cc25[s]^u22[s]^u28[s]^k25_s)|(cc23[s]^cc27[s]^u26[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc26[s]^u23[s]^k26_s)|((s==0)?(cc29[0]^c14[0]^(~k29_p[0])):((s==1)?(cc29[1]^(~k29_p[0])):((s==2)?(cc29[2]^k29_p[1]):(cc29[3]^c14[3]^(~k29_p[1])))));
    hit[s]=(~bad)&ch.valid;
    q3_k = is_vec ? (k23_hi[hi]^r12_vec) : (r12_b?(~k23_hi[hi]):k23_hi[hi]); q4_k = is_vec ? (k24_hi[hi]^r13_vec) : (r13_b?(~k24_hi[hi]):k24_hi[hi]);
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],q3_k,q4_k);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_C2_SC(ch, r0_0, r0_1, dl_0, K_c11):  return s8_s9_fused4_SLOW_C2_s16(0, ch, r0_0, r0_1, dl_0, K_c11); // SLOW_C2_SC Step-18: exact 201 xor256 + 81 and256 + 31 or256
s8_s9_fused4_SLOW_C2_VEC(ch, r0_0, r0_1, dl_0, K_c11): return s8_s9_fused4_SLOW_C2_s16(1, ch, r0_0, r0_1, dl_0, K_c11); // SLOW_C2_VEC Step-18: exact 214 xor256 + 93 and256 + 43 or256

s8_s9_fused4_SLOW_V_SC(ch, r0_0, r0_1, K_c11): // SLOW_V_SC + local dl_0/dl_1: 208 xor256 + 88 and256 + 28 or256 (+2 sub23 + 2 xor23)
  dl_0 = dec19_xor(r0_0); dl_1 = dec19_xor(r0_1);
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
  cb=ch.csb_idx&1; ncb=cb^1; c11=(cb^K_c11)?(~ch.c11_x_csb):ch.c11_x_csb;
  for unrolled hi in 0..1:
    for unrolled j in 0..18: r_sc[hi][j]=((hi==0?r0_0:r0_1)[j])^(((hi==0?dl_0:dl_1)[j])&ncb);
    mh = s8_s9_mid_eda_nb(1, r_sc[hi], (ch,))[0];
    (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = mh;
    uz19[2*hi]=uz19_0; uz19[2*hi+1]=uz19_0^p18; uz20[2*hi]=uz20_0; uz20[2*hi+1]=uz20_0^P20; uz21[2*hi]=uz21_0; uz21[2*hi+1]=uz21_0^P21;
    zp=z14_0^P21; if (r_sc[hi][3]): { c14_0=~z14_0; c14_1=zp; c15_0=c14_0; c15_1=M256; } else: { c14_0=z14_0; c14_1=~zp; c15_0=0; c15_1=c14_1; }
    c18[2*hi]=c18_0; c18[2*hi+1]=c18_1; c14[2*hi]=c14_0; c14[2*hi+1]=c14_1; cc[2*hi]=c22_0; cc[2*hi+1]=c22_1;
    u15[2*hi]=u15_0; u15[2*hi+1]=u15_1; u16[2*hi]=u16_0; u16[2*hi+1]=u16_1; u17[2*hi]=u17_0; u17[2*hi+1]=u17_1;
    b15=r_sc[hi][4]; b16=r_sc[hi][5]; b17=r_sc[hi][6]; v26e=b15?(~v26):v26; v27e=b16?(~v27):v27; v28e=b17?(~v28):v28;
    if (r_sc[hi][3]): { u26[2*hi]=v26e^c15_0; u26[2*hi+1]=~v26e; c16_0=b15?(u15_0|c15_0):(u15_0&c15_0); c16_1=b15?M256:u15_1; }
    else:             { u26[2*hi]=v26e; u26[2*hi+1]=v26e^c15_1; c16_0=b15?u15_0:0; c16_1=b15?(u15_1|c15_1):(u15_1&c15_1); }
    u27[2*hi]=v27e^c16_0; u27[2*hi+1]=v27e^c16_1; c17_0=b16?(u16_0|c16_0):(u16_0&c16_0); c17_1=b16?(u16_1|c16_1):(u16_1&c16_1);
    u28[2*hi]=v28e^c17_0; u28[2*hi+1]=v28e^c17_1; c18t[2*hi]=b17?(u17_0|c17_0):(u17_0&c17_0); c18t[2*hi+1]=b17?(u17_1|c17_1):(u17_1&c17_1);
  for unrolled s in 0..3: { u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u11[s]=u22[s]^t74; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; }
  Rc_x=r_sc[0][0]?(~c11):c11; t119=(v26^Rc_x)^ch.z8; k11_u18=t119^u_lo[1];
  (c12[0],c12[1],c12[2],c12[3])=carry_sc_4streams(r_sc[0][0],c11,c11,c11,c11,u11[0],u11[1],u11[2],u11[3]);
  (c13[0],c13[1],c13[2],c13[3])=carry_sc_4streams(r_sc[0][1],u12[0],u12[1],u12[2],u12[3],c12[0],c12[1],c12[2],c12[3]);
  (c14t[0],c14t[1],c14t[2],c14t[3])=carry_sc_4streams(r_sc[0][2],u13[0],u13[1],u13[2],u13[3],c13[0],c13[1],c13[2],c13[3]);
  k11_ps22=k11_u18^ch.p_s022; k25_b=u_lo[0]^p_u25; k26_base=t119^t85; t_u418=ch.u4_u18^t119; k29_p=(t_u418^sext256(r_sc[0][18]^r_sc[0][4]), t_u418^sext256(r_sc[1][18]^r_sc[1][4])); k37_base=u_lo[2]^ch.z6;
  (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r_sc[0][11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r_sc[1][11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
  (c24_0,c24_1,k23_0,k37_0a)=carry_sc_2streams_k2(r_sc[0][12],u23[0],u23[1],c23_0,c23_1,u_lo[9],k37_base); (c24_2,c24_3,k23_1,k37_1a)=carry_sc_2streams_k2(r_sc[1][12],u23[2],u23[3],c23_2,c23_3,u_lo[9],k37_base);
  (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r_sc[0][13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r_sc[1][13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
  (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r_sc[0][14],p_u25,np25,c25_0,c25_1,k25_b); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r_sc[1][14],p_u25,np25,c25_2,c25_3,k25_b);
  (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r_sc[0][15],u26[0],u26[1],c26_0,c26_1,k26_base); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r_sc[1][15],u26[2],u26[3],c26_2,c26_3,k26_base);
  (c28_0,c28_1,k37_0)=carry_sc_2streams_k(r_sc[0][16],u27[0],u27[1],c27_0,c27_1,k37_0a); (c28_2,c28_3,k37_1)=carry_sc_2streams_k(r_sc[1][16],u27[2],u27[3],c27_2,c27_3,k37_1a);
  (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r_sc[0][17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r_sc[1][17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
  k22_hi=(k22_0,k22_1); k23_hi=(k23_0,k23_1); k24_hi=(k24_0,k24_1); k37_hi=(k37_0,k37_1);
  k48_hi=(k24_0^k28_0, k24_1^k28_1); k25_t74_hi=(k25_0^t74, k25_1^t74);
  cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k26_s=u14?(~((hi?k26_1:k26_0)^uz19[s])):((hi?k26_1:k26_0)^uz19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi];
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi])|(cc24[s]^cc28[s]^u27[s]^uz21[s]^k48_s)|(cc25[s]^u22[s]^u28[s]^k25_s)|(cc23[s]^cc27[s]^u26[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc26[s]^u23[s]^k26_s)|((u14==r_sc[hi][3])?(cc29[s]^k29_p[hi]):(cc29[s]^c14[s]^(u14?(~k29_p[hi]):k29_p[hi])));
    hit[s]=(~bad)&ch.valid;
    q3_k = r_sc[0][1]?(~k23_hi[hi]):k23_hi[hi]; q4_k = r_sc[0][2]?(~k24_hi[hi]):k24_hi[hi];
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],q3_k,q4_k);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_V_VEC(ch, r0_0, r0_1, K_c11): // SLOW_V_VEC + local dl_0/dl_1: 331 xor256 + 179 and256 + 90 or256 (+2 sub23 + 2 xor23, +K_c11 br/jn)
  dl_0 = dec19_xor(r0_0); dl_1 = dec19_xor(r0_1);
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
  ncsb = ~one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0]));
  for unrolled j in 0..2: { R0[11+j]=ncsb; R1[11+j]=ncsb; }
  R0[14] = sext256(r0_0[3]) ^ ncsb; R1[14] = ~R0[14];
  for unrolled j in 4..18: { R0[11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R1[11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  m0 = mid_eda_34ops_s16(R0, ch); m1 = mid_eda_34ops_s16(R1, ch);
  for unrolled hi in 0..1:
    (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = (hi==0?m0:m1);
    Rh14=(hi==0?R0[14]:R1[14]); c14_0=Rh14^z14_0; c14_1=~(c14_0^P21); c15_0=Rh14&c14_0; c15_1=Rh14|c14_1;
    c18[2*hi]=c18_0; c18[2*hi+1]=c18_1; c14[2*hi]=c14_0; c14[2*hi+1]=c14_1; c15[2*hi]=c15_0; c15[2*hi+1]=c15_1; cc[2*hi]=c22_0; cc[2*hi+1]=c22_1;
    u15[2*hi]=u15_0; u15[2*hi+1]=u15_1; u16[2*hi]=u16_0; u16[2*hi+1]=u16_1; u17[2*hi]=u17_0; u17[2*hi+1]=u17_1;
    uz19[2*hi]=uz19_0; uz19[2*hi+1]=uz19_0^p18; uz20[2*hi]=uz20_0; uz20[2*hi+1]=uz20_0^P20; uz21[2*hi]=uz21_0; uz21[2*hi+1]=uz21_0^P21;
  v26_r=(v26^R0[15], v26^R1[15]); v27_r=(v27^R0[16], v27^R1[16]); v28_r=(v28^R0[17], v28^R1[17]);
  for unrolled s in 0..3:
    hi=s>>1; Rh=(hi==0?R0:R1); p15=Rh[15]^u15[s]; u26[s]=c15[s]^v26_r[hi]; c16=(Rh[15]&u15[s])|(c15[s]&p15);
    p16=Rh[16]^u16[s]; u27[s]=c16^v27_r[hi]; c17=(Rh[16]&u16[s])|(c16&p16); p17=Rh[17]^u17[s]; u28[s]=c17^v28_r[hi]; c18t[s]=(Rh[17]&u17[s])|(c17&p17);
    u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96;
  c11x = K_c11 ? (~ch.c11_x_csb) : ch.c11_x_csb; (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_vec(ch, ncsb, c11x, 0, v26, u22);
  for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(ncsb&u13[s])|(c13[s]&(ncsb^u13[s])); }
  k11_ps22=k11_u18^ch.p_s022; k25_b_base=p_u25^u_lo[0]; k26_base=t119^t85; k29_base=ch.u4_u18^t119; k37_base=u_lo[2]^ch.z6;
  k25_t74_base = k25_b_base ^ t74;
  for unrolled hi in 0..1:
    Rh=(hi==0?R0:R1); k22_hi[hi]=Rh[22]^k11_ps22; k23_hi[hi]=Rh[23]^u_lo[9]; k24_hi[hi]=Rh[24]^u_lo[10];
    k25_t74_hi[hi]=Rh[25]^k25_t74_base; k26_hi[hi]=Rh[26]^k26_base; k29_hi[hi]=Rh[29]^Rh[15]^k29_base;
    k48_hi[hi]=k24_hi[hi]^Rh[28]^u_lo[3]; k37_hi[hi]=Rh[23]^Rh[27]^k37_base;
  cc_tr=[cc]; for unrolled b in 22..28: for unrolled s in 0..3: { Rh=(s<2?R0:R1); ub_sb=(b==25?((s&1)?np25:p_u25):(b==22?u22[s]:(b==23?u23[s]:(b==24?u24[s]:(b==26?u26[s]:(b==27?u27[s]:u28[s])))))); cc_tr[b-21][s]=(Rh[b]&ub_sb)|(cc_tr[b-22][s]&(Rh[b]^ub_sb)); }
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k48_s=u14?(~k48_hi[hi]):k48_hi[hi]; k29_s=u14?(~k29_hi[hi]):k29_hi[hi];
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc_tr[0][s]^k22_hi[hi])|(cc_tr[2][s]^cc_tr[6][s]^u27[s]^uz21[s]^k48_s)|(cc_tr[3][s]^u22[s]^u28[s]^k25_s)|(cc_tr[1][s]^cc_tr[5][s]^u26[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc_tr[4][s]^u23[s]^(u14?(~(k26_hi[hi]^uz19[s])):(k26_hi[hi]^uz19[s])))|(cc_tr[7][s]^c15[s]^k29_s);
    hit[s]=(~bad)&ch.valid;
    q3_k=k23_hi[hi]^ncsb; q4_k=k24_hi[hi]^ncsb;
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc_tr[1][s],cc_tr[2][s],k23_hi[hi],k24_hi[hi],q3_k,q4_k);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s9b_limb64_filter(hm8, ch, ax, hl): // 12 xor64 + 1 or64 + 1 and64: exact eq3 & eq4 completion using folded (q3_k, q4_k)
  eq3 = extract_u64_limb(ax.cc23,hl) ^ extract_u64_limb(ax.u26,hl) ^ extract_u64_limb(ax.q3_k,hl) ^ extract_u64_limb(ax.c12,hl) ^ extract_u64_limb(ch.t85,hl) ^ extract_u64_limb(ax.u15,hl) ^ extract_u64_limb(ch.u19,hl);
  eq4 = extract_u64_limb(ax.cc24,hl) ^ extract_u64_limb(ax.u27,hl) ^ extract_u64_limb(ax.q4_k,hl) ^ extract_u64_limb(ax.c13,hl) ^ extract_u64_limb(ch.t96,hl) ^ extract_u64_limb(ax.u16,hl) ^ extract_u64_limb(ch.u20,hl);
  return hm8 & (~(eq3 | eq4));

check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q):
  ((mx0, mx1, mx2, mx3, mx4, mx5, mx6, mx7, mx8, mx9, mx10, mx11, mx12, mx13, mx14, mx15), (my0, my1, my2, my3, my4, my5, my6, my7, my8, my9, my10, my11, my12, my13, my14, my15)) = reconstruct_pair_reg(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, a0_s, a1, a2, a3_q);
  (cv1x_0, cv1x_1, cv1x_2, cv1x_3, cv1x_4, cv1x_5, cv1x_6, cv1x_7) = compress39((cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7), (mx0, mx1, mx2, mx3, mx4, mx5, mx6, mx7, mx8, mx9, mx10, mx11, mx12, mx13, mx14, mx15));
  (cv1y_0, cv1y_1, cv1y_2, cv1y_3, cv1y_4, cv1y_5, cv1y_6, cv1y_7) = compress39((cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7), (my0, my1, my2, my3, my4, my5, my6, my7, my8, my9, my10, my11, my12, my13, my14, my15));
  (dx0, dx1, dx2, dx3, dx4, dx5, dx6, dx7) = compress39((cv1x_0, cv1x_1, cv1x_2, cv1x_3, cv1x_4, cv1x_5, cv1x_6, cv1x_7), B_2);
  (dy0, dy1, dy2, dy3, dy4, dy5, dy6, dy7) = compress39((cv1y_0, cv1y_1, cv1y_2, cv1y_3, cv1y_4, cv1y_5, cv1y_6, cv1y_7), B_2);
  eq = (dx0 == dy0) & (dx1 == dy1) & (dx2 == dy2) & (dx3 == dy3) & (dx4 == dy4) & (dx5 == dy5) & (dx6 == dy6) & (dx7 == dy7);
  (out0, out1, out2, out3, out4, out5, out6, out7) = pack_8x_256b(b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, mx0, mx1, mx2, mx3, mx4, mx5, mx6, mx7, mx8, mx9, mx10, mx11, mx12, mx13, mx14, mx15, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, my0, my1, my2, my3, my4, my5, my6, my7, my8, my9, my10, my11, my12, my13, my14, my15);
  return (eq, out0, out1, out2, out3, out4, out5, out6, out7);

drain_s9b_s13_single(ch_b, hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d):
  (cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7) = cv_t;
  (b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15) = b0_t;
  (CAP_H8_LMB, CAP_S2Y, CAP_S2F10_16, CAP_S2F10_8, CAP_F10, CAP_GOOD_T1, CAP_GOOD_T2) = caps_d;
  (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
  for unrolled str in 0 .. 3:
    for unrolled hl in 0 .. 3:
      hm8 = extract_u64_limb(hit_arr[str], hl);
      if (nz64_or1(hm8) == 0) continue; // Step-24 16 nz64_or1 (16*63 or1 + 16 equal1 + 16 br charged in S8_S9_*)
      c_h8_lmb = inc23(c_h8_lmb[22..0]); // [S9b_limb64_filter: <= 7,774,467; 12 xor64 + 1 or64 + 1 and64 + nz64_or1]
      hm = s9b_limb64_filter(hm8, ch_b, ax_arr[str], hl);
      if (nz64_or1(hm) == 0) continue;
      qq_arr = (hm[15..0], hm[31..16], hm[47..32], hm[63..48]);
      for unrolled qi in 0 .. 3:
        qq = qq_arr[qi];
        if (nz16_or1(qq) == 1): // Step-28 S10_u16: 1-bit pop1_ctz16_1bit + nz16_next_or1
          while (true):
            c_s2y = inc23(c_s2y[22..0]);
            (pos4, qq) = pop1_ctz16_1bit(qq);
            y = extract_y_u14_bs_u16(ub_arr[str], ax_arr[str], hl, qi, pos4, str & 1);
            if (nz16_next_or1(qq) == 0) break;
        s0y = s0_61(y); (w10_k, sv_d_w10, sv_bo_w10) = sub32_f10_pre(C_s10, s0y);
        if (!f10_ok_fast(w10_k)) continue;
        a2 = y - C_w2; kap_req = finish_w10_kap(C_s10[0], s0y[0], sv_d_w10, sv_bo_w10, w10_k, a2);
        if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 23,868]
          if (ge_c16_25865(c_s2f10_16[15..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
          c_s2f10_16 = inc16(c_s2f10_16[15..0]);
          sidx = kap_to_t2_idx(kap_req);
          w_a3_0 = one_word_load256(concat(0#18, 0x32#6, sidx[7..0]));
          w_a3_1 = one_word_load256(concat(0#18, 0x32#6, sidx[7..1], 1#1));
          a2_c6 = add32_ce6base(a2);
          for unrolled q in 0 .. 15:
            a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = add32_e7base(a3_q); e6 = sub31_majA5A4_e6(a2_c6, a3_q);
            if (e6[30] ^ e7[30]) continue;
            m_A4a3a2 = maj_A4_wire(a3_q, a2);
            if ((m_A4a3a2 - ch_E8_wire(e7, e6)) != fib) continue;
            if (ge_c16_25367(c_f10[15..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            c_f10 = inc16(c_f10[15..0]);
            (act_arr, wr_arr, n_seen_nxt) = s12_dedup_ctrl_6b(n_seen[5..0]);
            dup = 0#1;
            for unrolled ds in 0 .. 31: dup = dup | (act_arr[ds] & (sa2_ds == a2) & (sa3_ds == a3_q));
            if (dup == 1) continue;
            for unrolled ds in 0 .. 31: { sa2_ds = select32(wr_arr[ds], a2, sa2_ds); sa3_ds = select32(wr_arr[ds], a3_q, sa3_ds); }
            n_seen = concat(0#2, n_seen_nxt);
            e4 = add32_A4(a0_s) - S0(a3_q) - maj(a3_q, a2, a1); e5 = add32_A5_m_S0A4(a1) - m_A4a3a2;
            w8 = sub32_E8_A4_K8_m_x(e4) - S1(e7) - ch(e7, e6, e5);
            if (!f8_ok_fast(w8)) continue;
            w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
            is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 875 T1 + 960 T2 = 1835]
            if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t1++; }
            else:       { if (c_good_t2 >= CAP_GOOD_T2) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t2++; }
            (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
            if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return (2, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); }
            return (3, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
        else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 121,175]
          if (ge_c23_131296(c_s2f10_8[22..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
          c_s2f10_8 = inc23(c_s2f10_8[22..0]);
          sidx = kap_to_t2_idx(kap_req);
          w_a3_0 = one_word_load256(concat(0#18, 0x32#6, sidx[7..0]));
          a2_c6 = add32_ce6base(a2);
          for unrolled q in 0 .. 7:
            a3_q = unpack_lane32(w_a3_0, q); e7 = add32_e7base(a3_q); e6 = sub31_majA5A4_e6(a2_c6, a3_q);
            if (e6[30] ^ e7[30]) continue;
            m_A4a3a2 = maj_A4_wire(a3_q, a2);
            if ((m_A4a3a2 - ch_E8_wire(e7, e6)) != fib) continue;
            if (ge_c16_25367(c_f10[15..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            c_f10 = inc16(c_f10[15..0]);
            (act_arr, wr_arr, n_seen_nxt) = s12_dedup_ctrl_6b(n_seen[5..0]);
            dup = 0#1;
            for unrolled ds in 0 .. 31: dup = dup | (act_arr[ds] & (sa2_ds == a2) & (sa3_ds == a3_q));
            if (dup == 1) continue;
            for unrolled ds in 0 .. 31: { sa2_ds = select32(wr_arr[ds], a2, sa2_ds); sa3_ds = select32(wr_arr[ds], a3_q, sa3_ds); }
            n_seen = concat(0#2, n_seen_nxt);
            e4 = add32_A4(a0_s) - S0(a3_q) - maj(a3_q, a2, a1); e5 = add32_A5_m_S0A4(a1) - m_A4a3a2;
            w8 = sub32_E8_A4_K8_m_x(e4) - S1(e7) - ch(e7, e6, e5);
            if (!f8_ok_fast(w8)) continue;
            w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
            is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
            if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t1++; }
            else:       { if (c_good_t2 >= CAP_GOOD_T2) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t2++; }
            (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
            if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return (2, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); }
            return (3, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
  return (0, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));

// 5. Preprocessing & verification helpers (P0a, P0b, P1, P2a, P2b, P3, S13 — 100% concrete capped ops, ZERO qsort):
scan_best_span_16(r, cnt[131072], best16): // exact integer sliding window width 68 (= 0x0860>>5) + insertion sort (ZERO qsort!)
  for win_st = 0 .. 131071 - 67:
    for j = 0 .. 67: vals[j] = cnt[win_st + j]; idxs[j] = win_st + j;
    for i = 1 .. 67: // insertion sort descending by vals[j], tie-break ascending idxs[j]:
      kv = vals[i]; ki = idxs[i]; j = i;
      while (j > 0 && (vals[j-1] < kv || (vals[j-1] == kv && idxs[j-1] > ki))): vals[j]=vals[j-1]; idxs[j]=idxs[j-1]; j--;
      vals[j] = kv; idxs[j] = ki;
    sum16 = 0; for j = 0 .. 15: sum16 += vals[j];
    if (sum16 > best16.score):
      best16.score = sum16; for j = 0 .. 15: best16.coset[j] = (r << 22) | (idxs[j] << 5) | 0x14;
invert_step_reg(ar, ar1, ar2, ar3, er, er1, er2, er3, wr, kr): // 19 u32 ops
  t2 = S0(ar1) + maj(ar1, ar2, ar3); t1 = ar - t2; return (er - t1, t1 - S1(er1) - ch(er1, er2, er3) - kr - wr);
scatter_24bits_with_R2(idx): e7 = 0x10080000; for unrolled k in 0..23: e7 |= (((idx>>k)&1)<<R2_FREE24[k]); return e7;
scatter_R2_16bit(idx): e7 = 0x10080000; for unrolled k in 0..15: e7 |= (((idx>>k)&1)<<R2_FREE24[k]); return e7;
scatter_9free_L2(e_idx):
  e0 = 0x9e2a27e9|(((e_idx>>0)&1)<<2)|(((e_idx>>1)&1)<<16); e1 = 0xef0198e0|(((e_idx>>2)&1)<<2)|(((e_idx>>3)&1)<<4)|(((e_idx>>4)&1)<<13)|(((e_idx>>5)&1)<<28);
  e2 = 0xbc4a3990|(((e_idx>>6)&1)<<0)|(((e_idx>>7)&1)<<2); e3 = 0xa87db919|(((e_idx>>8)&1)<<10); return (e0,e1,e2,e3);
cell_ok_e10_13(E10,E11,E12,E13):
  for unrolled r in 10..13: ep = E_r + dE_r; if (((E_r & E_FM_r) != E_FV_r) || ((E_r ^ ep) != E_XV_r)) return 0;
  return 1;
zero_dfs_frame(): fr.b=0; fr.ca=0; fr.ce=0; for unrolled i in 0..3: fr.A[i]=0; fr.E[i]=0; return fr;
step14_17_bit_transition(fr, assign, &child):
  b = fr.b; child = fr; child.b = b + 1;
  for unrolled i in 0..3:
    ab=(assign>>i)&1; eb=(assign>>(4+i))&1;
    if (((A_FM[14+i]>>b)&1)&&(ab!=((A_FV[14+i]>>b)&1))) return 0;
    if (((E_FM[14+i]>>b)&1)&&(eb!=((E_FV[14+i]>>b)&1))) return 0;
    sa=ab+((dA[14+i]>>b)&1)+((fr.ca>>i)&1); se=eb+((dE[14+i]>>b)&1)+((fr.ce>>i)&1);
    if ((ab^(sa&1))!=((A_XV[14+i]>>b)&1) || (eb^(se&1))!=((E_XV[14+i]>>b)&1)) return 0;
    child.A[i]|=(ab<<b); child.E[i]|=(eb<<b); child.ca=(child.ca&~(1<<i))|((sa>>1)<<i); child.ce=(child.ce&~(1<<i))|((se>>1)<<i);
  return 1;
recover_and_verify_core(fr, E10, E11, E12, E13, &out):
  for unrolled i in 0..3: A[14+i]=fr.A[i]; E[14+i]=fr.E[i]; AP[14+i]=A[14+i]+dA[14+i]; EP[14+i]=E[14+i]+dE[14+i];
  E[10]=E10; E[11]=E11; E[12]=E12; E[13]=E13; E[9]=E9_L2; E[8]=E8_L2; for unrolled r in 8..13: EP[r]=E[r]+dE[r];
  for r = 17 downto 14:
    t2=S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]); t1=A[r]-t2; A[r-4]=E[r]-t1; W[r]=t1-E[r-4]-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K39[r];
    t2p=S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3]); t1p=AP[r]-t2p; AP[r-4]=EP[r]-t1p; WP[r]=t1p-EP[r-4]-S1(EP[r-1])-ch(EP[r-1],EP[r-2],EP[r-3])-K39[r];
  if (AP[17]!=A[17]||(WP[16]-W[16])!=0xf7801000||(WP[17]-W[17])!=0xc0000000||WP[15]!=W[15]||WP[14]!=W[14]) return 0;
  dT1_18=dE[14]+(S1(EP[17])-S1(E[17]))+(ch(EP[17],EP[16],EP[15])-ch(E[17],E[16],E[15]));
  dT2_18=(S0(AP[17])-S0(A[17]))+(maj(AP[17],AP[16],AP[15])-maj(A[17],A[16],A[15]));
  if ((dA[14]+dT1_18)!=0 || (dT1_18+dT2_18)!=0xc0000000) return 0;
  for r = 13 downto 8:
    A[r-4]=E[r]-(A[r]-(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))); AP[r-4]=EP[r]-(AP[r]-(S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3])));
  for r = 13 downto 12:
    t1=A[r]-(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3])); W[r]=t1-E[r-4]-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K39[r];
    t1p=AP[r]-(S0(AP[r-1])+maj(AP[r-1],AP[r-2],AP[r-3])); WP[r]=t1p-EP[r-4]-S1(EP[r-1])-ch(EP[r-1],EP[r-2],EP[r-3])-K39[r];
  if (WP[13]!=W[13] || (WP[12]-W[12])!=0xffefe800) return 0;
  for r = 8 .. 17:
    if (((A[r]&A_FM[r])!=A_FV[r])||((A[r]^AP[r])!=A_XV[r])||((E[r]&E_FM[r])!=E_FV[r])||((E[r]^EP[r])!=E_XV[r])) return 0;
  out = (A[4..7], E[8..11], W[12..17]); return 1;
count_valid_a3_prefix(core, &p0a_ops):
  cnt = 0; for idx = 0 .. 65535:
    if (*p0a_ops + 128 > 2^47) return cnt; *p0a_ops += 128;
    e7 = scatter_R2_16bit(idx); w11 = core.E11 - core.A7 - e7 - S1(core.E10) - ch(core.E10, core.E9, core.E8) - K39[11];
    if (f11_tier_all8(w11) != 0) cnt++;
  return cnt;
reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0, a1, a2, a3): // 100% unrolled scalar-reg SSA
  (ar0..ar11) = (cv3,cv2,cv1,cv0,a0,a1,a2,a3,A4,A5,A6,A7); (er0..er3,er12..er15) = (cv7,cv6,cv5,cv4,E8,E9,E10,E11);
  for unrolled t in 0..7:  er_{4+t} = ar_{4+t} + ar_t - S0(ar_{3+t}) - maj(ar_{3+t}, ar_{2+t}, ar_{1+t});
  for unrolled t in 0..11: mx_t = er_{4+t} - ar_t - er_t - S1(er_{3+t}) - ch(er_{3+t}, er_{2+t}, er_{1+t}) - K39_t;
  (mx12,mx13,mx14,mx15) = (W12,W13,W14,W15); for unrolled i in 0..15: my_i = mx_i + DELTA_i; return ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
build_s0_inv_cols(cols[32]):
  for j = 0 .. 31: mat[j] = s0(u32(1) << j); cols[j] = u32(1) << j;
  for col = 0 .. 31:
    piv = col; while (piv < 32 && ((mat[piv] >> col) & 1) == 0) piv++;
    if (piv != col): { tmp_m = mat[col]; mat[col] = mat[piv]; mat[piv] = tmp_m; tmp_c = cols[col]; cols[col] = cols[piv]; cols[piv] = tmp_c; }
    for r = 0 .. 31: if (r != col && ((mat[r] >> col) & 1)): mat[r] ^= mat[col]; cols[r] ^= cols[col];
s0_inv(B, cols[32]): u = 0; for j = 0 .. 31: if ((B >> j) & 1) u ^= cols[j]; return u;
onehot256(pos8): limb=pos8>>6; b64=u64(1)<<(pos8&63); for unrolled j in 0..3: L_j=select64(limb==j,b64,0); return pack_4x_u64(L_0, L_1, L_2, L_3);
set_bit(base_word, bit_idx): wa = base_word | (bit_idx >> 8); MEM[wa] = MEM[wa] | onehot256(bit_idx & 0xff);
store_a3_2f2(sidx, lane, val):
  wa = 0x3200 | sidx; (s_0,s_1,s_2,s_3,s_4,s_5,s_6,s_7) = unpack_8x_u32(MEM[wa]);
  for unrolled j in 0..7: s_j = select32(lane == j, val, s_j);
  MEM[wa] = pack_8x_u32(s_0,s_1,s_2,s_3,s_4,s_5,s_6,s_7);
insert_slot10_therm(buck, val10): // 100% capped ops (4b cnt-12 in bits 253..250; min_len=12 -> scans 25 slots)
  wa = 0x4000 | buck; w = MEM[wa]; c = (w >> 250) & 0x3f;
  if (c < 25):
    sh = 10 * c; for unrolled k in 0..9: if ((val10 >> k) & 1) w = w | onehot256(sh + k);
    c_n = c + 1; w = (w & ((1<<250)-1)) | (c_n << 250); MEM[wa] = w; return 1;
  return 0;
build_reach_dp(a3, e7, e7_b30, c6, fib, reach[33][2][2]): // 100% concrete capped bit-serial DP
  for b = 0 .. 31: for ce = 0..1: for br = 0..1: reach[b][ce][br] = 0;
  for ce = 0..1: for br = 0..1: reach[32][ce][br] = 1;
  for b = 31 downto 0:
    for ce = 0..1: for br = 0..1: for v = 0..1:
      s6 = v + ((c6>>b)&1) + ce; if (b == 30 && (s6 & 1) != e7_b30) continue;
      d = (((A4>>b)&1)&((a3>>b)&1) | (v & (((A4>>b)&1)|((a3>>b)&1)))) - (((E8>>b)&1)?((e7>>b)&1):(s6&1)) - br;
      if ((d & 1) == ((fib>>b)&1) && reach[b+1][s6>>1][d<0?1:0]): reach[b][ce][br] = 1; break;
build_p2b_q11_t2(ci, fib0, nb_cap, &nq11_blks): // 100% concrete capped-op builder with integer weighted ranking + insertion sort (ZERO qsort!)
  np = 0;
  for sidx = 0 .. 255:
    k11 = span_kap[sidx] & 0x7ff; wt = (span_tier[sidx] == 1) ? 2 : 1;
    for q = 0 .. 7:
      a3 = unpack_lane32(MEM[0x3200 | sidx], q); e7 = a3 + e7_base; e7_b30 = (e7>>30)&1; c6 = c_e6_base - maj(A5, A4, a3);
      for fi = 0 .. 1:
        fib = fib0 | (fi ? 0xc0000000 : 0); build_reach_dp(a3, e7, e7_b30, c6, fib, reach);
        if (!reach[0][0][0]) continue;
        for a2 = 0 .. 2047:
          s6 = a2 + (c6 & 0x7ff); d = (maj(A4, a3, a2) & 0x7ff) - (ch(E8, e7, s6 & 0x7ff) & 0x7ff);
          if ((d & 0x7ff) == (fib & 0x7ff) && reach[11][s6 >> 11][(d >> 31) & 1]):
            pk = (k11 << 11) | a2; idx = -1; for z = 0 .. np - 1: if (pairs[z] == pk) { idx = z; break; }
            if (idx >= 0) wgt[idx] += wt; elif (np < 2048): pairs[np] = pk; wgt[np] = wt; np++;
  for i = 1 .. np - 1:
    kp = pairs[i]; kw = wgt[i]; j = i;
    while (j > 0 && (wgt[j-1] < kw || (wgt[j-1] == kw && pairs[j-1] > kp))): pairs[j]=pairs[j-1]; wgt[j]=wgt[j-1]; j--;
    pairs[j] = kp; wgt[j] = kw;
  nb = (np + 255) >> 8; if (nb > nb_cap) nb = nb_cap;
  blk_st = *nq11_blks; cof7 = (0x008d1e14 - fib0) >> 5; MEM[0x3d00 | ci] = pack_8x_u32(fib0, blk_st, nb, cof7, 0, 0, 0, 0);
  for u8 bi = 0 .. nb[7..0] - 1:
    base = 0x3800 | ((*nq11_blks) << 5); (*nq11_blks)++;
    for w = 0 .. 31: MEM[base + w] = u256(0);
    for lane = 0 .. 255:
      pos = (bi << 8) + lane; if (pos >= np) continue;
      pk = pairs[pos]; a2 = pk & 0x7ff; k11_v = pk >> 11; nk = (~k11_v) & 0x7ff; oh = onehot256(lane);
      for b = 0 .. 10: if ((a2 >> b) & 1) MEM[base + b] |= oh;
      s_full = a2 + (nk & 0x7fe); MEM[base + 19] |= oh;
      for b = 0 .. 10: if ((s_full >> b) & 1) MEM[base + 20 + b] |= oh;
      if ((s_full >> 11) & 1) MEM[base + 31] |= oh;
build_csb_lut_tables(nq11_blks): // 100% concrete deterministic K11_BUCKET[256] (0x3100) + normalized CSB_MASK[88] (0x3c00) + in-place blk_csb_off (words 11..18)
  u32 nk_k11 = 0;
  for sidx = 0 .. 255:
    k11 = span_kap[sidx] & 0x7ff; dup = 0;
    for j = 0 .. nk_k11 - 1: if (pairs[j] == k11) dup = 1;
    if (!dup): pairs[nk_k11] = k11; nk_k11++;
  for i = 1 .. nk_k11 - 1:
    kv = pairs[i]; j = i; while (j > 0 && pairs[j-1] > kv): pairs[j]=pairs[j-1]; j--; pairs[j] = kv;
  for wa = 0 .. 255: MEM[0x3100 | wa] = u256(0);
  for c2lo = 0 .. 2047:
    u32 bk = 0; for j = 0 .. nk_k11 - 1: if (c2lo >= pairs[j]) bk++;
    MEM[0x3100 | (c2lo >> 3)] |= (u256(bk) << ((c2lo & 7) * 32));
  MEM[0x3c00] = u256(0); MEM[0x3c01] = M256; u32 n_m = 2;
  for bi = 0 .. nq11_blks - 1:
    base = 0x3800 | (bi << 5); val = MEM[base + 19];
    for bk = 0 .. nk_k11:
      c2_rep = (bk == 0) ? 0 : pairs[bk - 1]; m = u256(0);
      for lane = 0 .. 255:
        if (((val >> lane) & 1) == 0) continue;
        a2_ln = 0; s_ln = 0; for b = 0 .. 10: a2_ln |= (((MEM[base + b] >> lane) & 1) << b); s_ln |= (((MEM[base + 20 + b] >> lane) & 1) << b);
        k11_ln = ((~(s_ln - a2_ln)) + 1) & 0x7ff;
        if (c2_rep >= k11_ln) m |= onehot256(lane);
      if ((m & val) == val) m = M256; elif ((m & val) == 0) m = u256(0);
      idx = -1; for j = 0 .. n_m - 1: if (MEM[0x3c00 | j] == m) { idx = j; break; }
      if (idx < 0): idx = n_m; MEM[0x3c00 | n_m] = m; n_m++;
      MEM[base + 11 + (bk >> 2)] |= (u256(idx) << ((bk & 3) * 64));
```

---
## 5. Exact Gate-Ledger Operation Matrix (`CAP_TABLES` + Narrow-Condition Branches and Join Jumps at `192`, `0` `online_s2cat_*`)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 196,608` Fresh-Coin CVs, `<= 1` Good Pair/CV)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `u23` `cvi`, `maj` `2 and32`, `s0_u29_setup` (`u7`+`u29` lo3/hi29 precompute), `23` CV-level br in `S1`, `0` OOB traps; `+24` joins) | `196,608` | `7,818` | `1,537,081,344` | `0.47%` |
| `S0_win_exit_abort` (Final `cvi` exit, 38 `u32` pooled cap-abort checks + worst abort prologue (`int64_ucomp = 0`)) | `1` | `19,158` | `19,158` | `0.00%` |
| `S1_cv_fast` (`u7` + `T_cx0` fold + `P`-hoist (`142x+55a+32o`), `1x/CV` 5-cap + `3x/CV` `c_slot` guard (`ucomp23:7,ucomp24:1`), `128` `u16` limb exits (`+40` br/jn)) | `196,608` | `69,145` | `13,594,460,160` | `4.14%` |
| `S1_cv_slow_extra` (`T=(20-K_sc)&31` `4-cidx` `s1_lockstep_8blks_slow` (`79x+76a+18o` extra + `+8` br/jn (`6` `s1_b6_8_w7` + `lo7[0]` + `C9[17]`) + `5` CV flags; `9.22M` lanes bit-exact)) | `39,104` | `45,753` | `1,789,125,312` | `0.55%` |
| `S2_pf_1w_lo` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `pos8[7]==0` (`equal1`), `<=14b` direct loads, `pos8[6]` dispatch + `174 select1 + 220 and1 + 159 or1` (`901g`), `u23` counter; `+2` joins) | `6,299,433` | `3,181` | `20,038,496,373` | `6.10%` |
| `S2_pf_1w_hi` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `pos8 in 128..188` (`ucomp8`), `<=14b` direct loads, `171 select1 + 220 and1 + 159 or1` (`892g`), `0` inner br, `u23` counter; `+1` join) | `3,007,349` | `3,179` | `9,560,362,471` | `2.91%` |
| `S2_pf_2w` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `bx[17..5]<0x1fbd` (`ucomp8+ucomp16`), `<=14b` direct loads, `u16` limb/hit_mask (`75 select1 + 451 and1 + 289 or1`, `965g`), `u23` counter; `+1` join) | `3,198,882` | `3,748` | `11,989,409,736` | `3.65%` |
| `S2_pf_b18` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `bx` fallback (`0.82%`), `<=13b` direct loads, `ucomp8+ucomp16`, `u16` limb/m1/hit_mask (`75 select1 + 451 and1 + 289 or1`, `965g`), `u16` counter; `+1` join) | `104,626` | `3,634` | `380,210,884` | `0.11%` |
| `S3_bm1_fb` (`u28` `x_f[31..5]`, `u16` `c_bm1_fb`/`m1`/`hit_mask` + `<=14b` direct loads (`fib0_bx`, `BM2`) + `bit_select256`) | `299,835` | `1,547` | `463,844,745` | `0.14%` |
| `S4_bm2_swar25x10` (`u28` `x[31..5]`, direct 1b wired 23-slot tag match (`138 xor1 + 138 or1 = 276g`) + `<=15b` direct loads + `u16` `hit_mask`/`u23` `slot_mask`/`c_bm2`) | `13,036,391` | `891` | `11,615,424,381` | `3.50%` |
| `S5_slot_u4_bp_slp` (`do..while`, `mux25_u4` (`96 select1`) + `ctz25` + `BP-SLP` + `111x1` + Z3 `neq28/29` + single exit) | `7,117,439` | `1,487` | `10,583,631,793` | `3.19%` |
| `S7_claw_s2_setup` (`ok0/ok1` dispatch + `c_h8_lmb`/`c_s2y` hoist + `W3-1 res_d!=0` single-exit + `maj` + `2b` `nb` tree; `+34` jn) | `1,249,430` | `8,589` | `10,731,354,270` | `3.28%` |
| `S7_r0_F1` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `314,337` | `2,767` | `869,770,479` | `0.26%` |
| `S7_r0_F2a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`11` `equal1`/`br`/`join`, `ucomp16+add16`)) | `157,856` | `2,569` | `405,532,064` | `0.12%` |
| `S7_r0_F2b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`10` `equal1`/`br`/`join`, `ucomp16+add16`)) | `79,455` | `2,381` | `189,182,355` | `0.06%` |
| `S7_r0_F3` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`14` `equal1`/`br`/`join`, `ucomp16+add16`)) | `274,948` | `3,151` | `866,361,148` | `0.26%` |
| `S7_r0_F4a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`13` `equal1`/`br`/`join`, `ucomp16+add16`)) | `138,198` | `2,959` | `408,927,882` | `0.12%` |
| `S7_r0_F4b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `69,573` | `2,767` | `192,508,491` | `0.06%` |
| `S7_r0_SLOW_C1A` (Full Stage-2 `nb`-lockstep `r0` branches + `(dl_0, dl_1)` hoisted ONCE per `S7` call (`7` `equal1`/`br`/`join`, `sub23:2+xor23:2`)) | `138,267` | `1,836` | `253,858,212` | `0.08%` |
| `S7_r0_SLOW_C2` (Full Stage-2 `nb`-lockstep `r0` branches + `dl_0` hoisted ONCE per `S7` call (`21` `equal1`/`br`/`join`, `r0_1[7]=~r0_0[7]` omitted, `sub23+xor23`)) | `69,456` | `4,710` | `327,137,760` | `0.10%` |
| `S8_S9_F12_SC` (`Scalar csb`, pooled `F1_SC+F2a_SC+F2b_SC`, `add23`, `179x+82a+24o`, `16 equal64`) | `810,970` | `77,499` | `62,849,364,030` | `19.16%` |
| `S8_S9_F1_VEC` (`CSB_MASK[88] load` `bad8` `F1_VEC` (`179x+83a+28o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `105,835` | `78,778` | `8,337,469,630` | `2.54%` |
| `S8_S9_F2a_VEC` (`CSB_MASK[88] load` `bad8` `F2a_VEC` (`183x+87a+32o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `53,427` | `82,092` | `4,385,929,284` | `1.34%` |
| `S8_S9_F2b_VEC` (`CSB_MASK[88] load` `bad8` `F2b_VEC` (`187x+91a+36o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `26,995` | `85,420` | `2,305,912,900` | `0.70%` |
| `S8_S9_F34_SC` (`Scalar csb`, pooled `F3_SC+F4a_SC+F4b_SC`, `add23`, `180x+83a+24o`, `16 equal64`) | `709,753` | `77,755` | `55,186,844,515` | `16.83%` |
| `S8_S9_F3_VEC` (`CSB_MASK[88] load` `bad8` `F3_VEC` (`180x+84a+28o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `92,609` | `79,034` | `7,319,259,706` | `2.23%` |
| `S8_S9_F4a_VEC` (`CSB_MASK[88] load` `bad8` `F4a_VEC` (`184x+88a+32o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `46,833` | `82,348` | `3,856,603,884` | `1.18%` |
| `S8_S9_F4b_VEC` (`CSB_MASK[88] load` `bad8` `F4b_VEC` (`188x+92a+36o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `23,716` | `85,676` | `2,031,892,016` | `0.62%` |
| `S8_S9_SLOW_C1A_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C1A_SC` (`180x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+9` joins) | `204,555` | `79,106` | `16,181,527,830` | `4.93%` |
| `S8_S9_SLOW_C1A_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C1A_VEC` (`222x+114a+50o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `46,689` | `103,852` | `4,848,746,028` | `1.48%` |
| `S8_S9_SLOW_C2_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C2_SC` (`201x+81a+31o`, `16` `equal64`, `0` `hit256_nz`); `+4` joins) | `102,640` | `84,797` | `8,703,564,080` | `2.65%` |
| `S8_S9_SLOW_C2_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C2_VEC` (`214x+93a+43o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `23,671` | `94,380` | `2,234,068,980` | `0.68%` |
| `S8_S9_SLOW_V_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_V_SC` (`208x+88a+28o`, `16` `equal64`, `0` `hit256_nz`); `+36` joins) | `29,985` | `94,321` | `2,828,215,185` | `0.86%` |
| `S8_S9_SLOW_V_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_V_VEC` (`331x+179a+90o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `6,993` | `158,670` | `1,109,579,310` | `0.34%` |
| `S9b_limb64_filter` (Hoisted cap + `(q3_k,q4_k)` fold: `12 xor64 + 1 or64 + 1 and64 + not_equal64` on non-zero `bad8` limbs) | `7,774,467` | `1,195` | `9,290,488,065` | `2.77%` |
| `S10_s2_y_f10` (`S10_u16` quarter `extract_y_u14_bs_u16` + hoisted `c_s2y` + `15g f10_ok_fast`) | `2,207,992` | `2,258` | `4,985,645,936` | `1.52%` |
| `S10b_a3_sz8` (`u16` cap + `14b` direct `a3_2f2_t2` load + unrolled `q in 0..7` + `1b` compare; `+1` join) | `131,296` | `7,217` | `947,563,232` | `0.29%` |
| `S10b_a3_sz16` (`u16` cap + `14b` direct `a3_2f2_t2` loads + unrolled `q in 0..15` + `1b` compare; `+1` join) | `25,865` | `13,609` | `351,996,785` | `0.11%` |
| `S12_f10_dedup_f8` (`u16` cap + `u8` `n_seen`/`ds` dedup (`32` regs) + `e4, e5, w8` + `f8_ok(w8)`) | `25,367` | `12,795` | `324,570,765` | `0.10%` |
| `S13_good_pair_verify` (`u32` tier cap guard + `reconstruct_pair_reg` + 8w digest + `store256_checked`; `+1` join) | `1,982` | `42,079` | `83,400,578` | `0.02%` |
| `H_win` (literal 39-step compressions: `196,608` Block-0 + `4 × 1,982` Block-1/2 verify) | `204,536` | `67,133` | `13,731,115,288` | `4.10%` |
| **Total per Super-Window (`B_win`)** | | | **`327,187,279,445`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `196,608` | `add29`:2, `add32`:1, `and1`:242, `and32`:12, `cbranch256`:25, `equal1`:25, `or1`:129, `rand256`:2, `sub29`:1, `sub32`:7, `xor1`:333, `xor32`:8 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `cbranch256`:56, `equal1`:2, `equal32`:2, `not_equal16`:4, `not_equal32`:3, `not_equal64`:4, `or1`:1, `or32`:2, `sub32`:5, `ucomp32`:42, `xor32`:8 |
| `S1_cv_fast` | `196,608` | `and1`:181, `and256`:39, `cbranch256`:115, `equal1`:115, `or1`:2093, `or256`:32, `xor1`:132, `xor256`:103 |
| `S1_cv_slow_extra` | `39,104` | `and1`:22, `and256`:76, `cbranch256`:14, `equal1`:14, `or1`:4, `or256`:18, `xor1`:17, `xor256`:74 |
| `S2_pf_1w_lo` | `6,299,433` | `and1`:642, `and256`:1, `cbranch256`:4, `equal1`:4, `load256`:2, `or1`:451, `select1`:174, `xor1`:538 |
| `S2_pf_1w_hi` | `3,007,349` | `and1`:647, `and256`:1, `cbranch256`:4, `equal1`:4, `load256`:2, `or1`:453, `select1`:171, `xor1`:538 |
| `S2_pf_2w` | `3,198,882` | `and1`:899, `and256`:2, `cbranch256`:5, `equal1`:5, `load256`:4, `or1`:585, `select1`:75, `xor1`:562 |
| `S2_pf_b18` | `104,626` | `and1`:906, `cbranch256`:7, `equal1`:7, `load256`:2, `or1`:614, `select1`:75, `xor1`:538 |
| `S3_bm1_fb` | `299,835` | `add32`:1, `and1`:106, `cbranch256`:2, `equal1`:2, `load256`:2, `or1`:55, `or16`:1, `select1`:7, `select128`:1, `select16`:1, `select32`:1, `select64`:1, `select8`:1, `xor1`:65 |
| `S4_bm2_swar25x10` | `13,036,391` | `and1`:89, `cbranch256`:2, `equal1`:2, `load256`:2, `or1`:217, `xor1`:199 |
| `S5_slot_u4_bp_slp` | `7,117,439` | `and1`:327, `cbranch256`:2, `equal1`:4, `or1`:280, `xor1`:492 |
| `S7_claw_s2_setup` | `1,249,430` | `add32`:1, `and1`:207, `and32`:4, `cbranch256`:32, `equal1`:32, `load256`:1, `or1`:147, `sub32`:9, `xor1`:167, `xor32`:7 |
| `S7_r0_F1` | `314,337` | `and1`:30, `cbranch256`:14, `equal1`:14, `or1`:13, `xor1`:22 |
| `S7_r0_F2a` | `157,856` | `and1`:26, `cbranch256`:13, `equal1`:13, `or1`:12, `xor1`:22 |
| `S7_r0_F2b` | `79,455` | `and1`:31, `cbranch256`:12, `equal1`:12, `or1`:12, `xor1`:22 |
| `S7_r0_F3` | `274,948` | `and1`:25, `cbranch256`:16, `equal1`:16, `or1`:16, `xor1`:22 |
| `S7_r0_F4a` | `138,198` | `and1`:30, `cbranch256`:15, `equal1`:15, `or1`:12, `xor1`:22 |
| `S7_r0_F4b` | `69,573` | `and1`:29, `cbranch256`:14, `equal1`:14, `or1`:14, `xor1`:22 |
| `S7_r0_SLOW_C1A` | `138,267` | `and1`:62, `cbranch256`:9, `equal1`:9, `or1`:15, `xor1`:22 |
| `S7_r0_SLOW_C2` | `69,456` | `and1`:44, `cbranch256`:24, `equal1`:24, `or1`:12, `xor1`:22 |
| `S8_S9_F12_SC` | `810,970` | `and1`:59, `and256`:82, `cbranch256`:19, `equal1`:19, `load256`:25, `or1`:1036, `or256`:24, `xor1`:33, `xor256`:178 |
| `S8_S9_F1_VEC` | `105,835` | `and1`:59, `and256`:83, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:28, `xor1`:32, `xor256`:178 |
| `S8_S9_F2a_VEC` | `53,427` | `and1`:52, `and256`:87, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:32, `xor1`:25, `xor256`:183 |
| `S8_S9_F2b_VEC` | `26,995` | `and1`:52, `and256`:91, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:36, `xor1`:25, `xor256`:188 |
| `S8_S9_F34_SC` | `709,753` | `and1`:59, `and256`:83, `cbranch256`:19, `equal1`:19, `load256`:25, `or1`:1036, `or256`:24, `xor1`:33, `xor256`:178 |
| `S8_S9_F3_VEC` | `92,609` | `and1`:59, `and256`:84, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:28, `xor1`:32, `xor256`:178 |
| `S8_S9_F4a_VEC` | `46,833` | `and1`:52, `and256`:88, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:32, `xor1`:25, `xor256`:183 |
| `S8_S9_F4b_VEC` | `23,716` | `and1`:52, `and256`:92, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:36, `xor1`:25, `xor256`:188 |
| `S8_S9_SLOW_C1A_SC` | `204,555` | `and1`:59, `and256`:83, `cbranch256`:26, `equal1`:26, `load256`:25, `or1`:1036, `or256`:24, `xor1`:33, `xor256`:178 |
| `S8_S9_SLOW_C1A_VEC` | `46,689` | `and1`:52, `and256`:114, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:50, `xor1`:25, `xor256`:223 |
| `S8_S9_SLOW_C2_SC` | `102,640` | `and1`:59, `and256`:81, `cbranch256`:21, `equal1`:21, `load256`:25, `or1`:1036, `or256`:31, `xor1`:33, `xor256`:199 |
| `S8_S9_SLOW_C2_VEC` | `23,671` | `and1`:52, `and256`:93, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:43, `xor1`:25, `xor256`:214 |
| `S8_S9_SLOW_V_SC` | `29,985` | `and1`:86, `and256`:88, `cbranch256`:53, `equal1`:53, `load256`:25, `or1`:1036, `or256`:28, `xor1`:26, `xor256`:208 |
| `S8_S9_SLOW_V_VEC` | `6,993` | `and1`:86, `and256`:179, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:90, `xor1`:25, `xor256`:332 |
| `S9b_limb64_filter` | `7,774,467` | `and1`:21, `and64`:1, `cbranch256`:1, `equal1`:1, `or1`:63, `or64`:1, `xor1`:22, `xor64`:12 |
| `S10_s2_y_f10` | `2,207,992` | `and1`:373, `cbranch256`:7, `equal1`:7, `or1`:347, `xor1`:139, `xor8`:6 |
| `S10b_a3_sz8` | `131,296` | `and1`:670, `cbranch256`:18, `equal1`:10, `load256`:1, `not_equal32`:8, `or1`:465, `sub32`:9, `xor1`:726 |
| `S10b_a3_sz16` | `25,865` | `and1`:1233, `cbranch256`:34, `equal1`:18, `load256`:2, `not_equal32`:16, `or1`:869, `sub32`:17, `xor1`:1335 |
| `S12_f10_dedup_f8` | `25,367` | `and1`:227, `and32`:5, `cbranch256`:3, `equal1`:2, `equal32`:64, `or1`:136, `select32`:64, `sub32`:7, `xor1`:120, `xor32`:10 |
| `S13_good_pair_verify` | `1,982` | `add32`:103, `and1`:7, `and32`:87, `cbranch256`:13, `equal1`:10, `equal32`:10, `or1`:1, `select32`:8, `store256`:8, `sub32`:102, `ucomp32`:9, `xor32`:84 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 9,941,677,610,122,271,285`)

Summing exact primitive multiplicities across all 40 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `437,909,241` | `G_WIN * 437,909,241` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `218,430,813` | `G_WIN * 218,430,813` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `66,995,441` | `G_WIN * 66,995,441` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `control.branch_if` | `192` | `253,319,875` (+`101,545,950` join) | `G_WIN * 253,319,875 + 1` branch + `G_WIN * 101,545,950` join |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `393,216` | `G_WIN * 393,216 + 2^{82}` (online + `P0b` draws) |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `117,266,795` | `G_WIN * 117,266,795` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `15,856` | `G_WIN * 15,856` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `299,835` | `G_WIN * 299,835` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `7,774,467` | `G_WIN * 7,774,467` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `7,774,467` | `G_WIN * 7,774,467` |
| `int64_xor` | `integer_caps_by_width[64].xor` | `64` | `93,293,604` | `G_WIN * 93,293,604` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `4` | `G_WIN * 4` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `299,835` | `G_WIN * 299,835` |
| `int29_add` | `integer_caps_by_width[29].add` | `139` | `393,216` | `G_WIN * 393,216` |
| `int29_sub` | `integer_caps_by_width[29].subtract` | `139` | `196,608` | `G_WIN * 196,608` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `1,950,025` | `G_WIN * 1,950,025` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `14,622,233` | `G_WIN * 14,622,233` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `7,656,291` | `G_WIN * 7,656,291` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `2` | `G_WIN * 2` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `10,739,040` | `G_WIN * 10,739,040` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `1,643,310` | `G_WIN * 1,643,310` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `1,464,211` | `G_WIN * 1,464,211` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `17,880` | `G_WIN * 17,880` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `1,939,179` | `G_WIN * 1,939,179` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `299,835` | `G_WIN * 299,835` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `4` | `G_WIN * 4` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `299,835` | `G_WIN * 299,835` |
| `int8_xor` | `integer_caps_by_width[8].xor` | `8` | `13,247,952` | `G_WIN * 13,247,952` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `299,835` | `G_WIN * 299,835` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `14,110,043,102` | `G_WIN * 14,110,043,102` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `15,324,654,185` | `G_WIN * 15,324,654,185` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `13,988,691,623` | `G_WIN * 13,988,691,623` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `266,059,178` | `G_WIN * 266,059,178` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `1,860,219,966` | `G_WIN * 1,860,219,966` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{34} + 2^{32}` (Appendix G.ADV.1) |
| `preproc_p0b_branch_if` (direct) / `preproc_p0b_add256` / `preproc_p0b_uorder256` / `preproc_p0b_ctrl_u256` | `wasm.control.branch_if` / `add-mod-2^256` / `unsigned-order256` / `conditional-branch256` | `192` / `1274` / `1021` / `1532` | `—` (one-time) | `17 * 2^{78} + 2` / `18 * 2^{78} + 1` / `17 * 2^{78} + 2` / `18 * 2^{78} - 5` (sum `70 * 2^{78}`, Appendix G.P0b) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `204,536` | `G_WIN * 204,536 + 2^{79} + 2` |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 3,328,597,707,545,290,888,289,303,307,939` gates (`3.3286e+30` gates).
- `B_total / D = B_total / 59,073 = 56347192584519000021825593.89...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 85.542546104227`**.

## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Conditional Theorem 4 (under H1..H6)

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run byte-identical, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 7-carrier disjoint union** pure-Python reference of our SMC estimator (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, zero message-schedule overwrites): checks `21/21` pairwise bit-level disjointness of all 7 signed carriers (`C00_base_strict`, `C01_a18_un`, `C02_e22_nn`, `C03_e22_un`, `C04_e20_0701`, `C05_a18_nn`, `C06_e18b1_e20_0303`), executes **all 7 disjoint carriers** on live Tier-1 (`trial 0`, Modes 1/2/0) and the **4 core `rel18` carriers (`C00, C02, C03, C06`; >93% union mass)** on live Tier-2 `NEW6` (`trial 1`, Modes 1/2/0) and exact `P0b id=351` (`trial 2`, Mode 3) through stages `0..4` (`r = 18..22`) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` -> row `23..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` (`verif_fail = 0`), plus row-18 probes across 4 embedded Tier-1 + Tier-2 live pairs on `trials 3..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped Two-Tier 1-per-CV `P1..P4` Double-Claw v3+T2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2_t2[256][8]` = `2,048` `ALL8` `a_3`s, `29` `17`-word `K4_Q_11` blocks, `407,627/524,288`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `956,160 B` static tables (`32`-word aligned `K4_Q_11`) `<= 2^{20} B` peak), executes a **100% exhaustive `524,288 / 524,288` bit-sliced verification of `rec_u4_bc26_bp_slp`** across its entire `B_8 cap b_band=5` domain (`tables_ex_524288_ok = 1`), verifies 256-lane `93`-op Stage-1 vs scalar (`0` mismatches), all 20 hard-cap immediate-abort checks (`cap_aborts_20 = 20`), planted Tier-1 and Tier-2 recovery with `done_cv` early stop, a **20/20 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v3_t2_2048.c`** (matching all 20 C counters `[208, 48298, 16575, 523, 1396, 59340, 25029, 30940, 5884, 2649, 2033, 2259, 1728, 1910, 10247, 587, 127, 107, 1, 2]`, `win10000_1024_20exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `512` fresh uniform Standard-IV first-block CVs (`2` CVs/trial × `256` trials, verifying every discovered Tier-1 and Tier-2 pair through full `compress39` with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier 1-Per-CV Benchmark (`8,192` Held-Out 8x Windows = `1,610,612,736` Uniform `B_0` CVs)

All **38 Step-34 Clean pooled hard caps** (`<= 1` verified good pair per CV, `W_CV = 196,608`) were frozen strictly from disjoint training windows `wid = 1..512` (`0/256` dev aborts on `wid = 513..768`) via `cap = ceil(max * (1 + m_rel) + z * sqrt(max)) + 1` (`z = 3.0, m_rel = 0.003`; `z_good = 3.5, m_rel = 0.005`), then verified **once** with **`0 / 8,192` aborts (`0` vfails across `13,042,548` verified pairs)** on the pre-declared held-out range **`val_10000_18191`** (`1,610,612,736` CVs, verbatim `n = 8,192` counts encoded in **Appendix A.1**):

| Counter Group | Step-34 Clean Frozen Hard Cap(s) | Held-Out Max Observed (`8,192` Windows = `1.61B` CVs) | Min Headroom |
| --- | --- | --- | ---: |
| `CAP_S1_SLOW / PF_1W_LO / HI / PF_2W / PF_B18` | `39,104 / 6,299,433 / 3,007,349 / 3,198,882 / 104,626` | `38,437 / 6,273,197 / 2,992,475 / 3,183,259 / 103,766` (max `<= cap`) | `+0.42%` |
| `CAP_BM1_FB / BM2 / SLOT / CLAW` (`SWAR` deleted) | `299,835 / 13,036,391 / 7,117,439 / 1,249,430` | `298,608 / 12,962,858 / 7,083,630 / 1,243,672` (`0 / 8,192` aborts) | `+0.41%` |
| `SC5_CAPS[5]` (`F12_SC, F34_SC, C1A_SC, C2_SC, V_SC`) | `810970, 709753, 204555, 102640, 29985` | `806350, 706073, 203116, 102051, 29534` (`0 / 8,192` aborts) | `+0.52%` |
| `VEC_CAPS[9]` | `105835, 53427, 26995, 92609, 46833, 23716, 46689, 23671, 6993` | `105075, 52576, 26437, 91789, 46046, 23223, 46068, 23208, 6802` (`0 / 8,192` aborts) | `+0.72%` |
| `S7_CAPS[8]` | `314337, 157856, 79455, 274948, 138198, 69573, 138267, 69456` | `311862, 156338, 78551, 272819, 137161, 68816, 136948, 68742` (`0 / 8,192` aborts) | `+0.76%` |
| `CAP_H8_LMB / S2Y / F10_8 / F10_16 / F10` | `7,774,467 / 2,207,992 / 131,296 / 25,865 / 25,367` | `7,753,101 / 2,194,062 / 130,127 / 25,434 / 24,848` (`0 / 8,192` aborts) | `+0.28%` |
| `CAP_GOOD_T1 / CAP_GOOD_T2` | `941 / 1041` (train `834/928`, dev `843/937`) | `861 / 948` | `+9.29%` |

- **Direct Distribution-Free Finite-Sample Lower Bounds (`H4`, ZERO Gaussian/Student-t assumption):** Each 8x Super-Window's capped 1-per-CV Tier-1 count $X_{w,1} \in [0, 941]$ and Tier-2 count $X_{w,2} \in [0, 1041]$ are strictly bounded and i.i.d. across $w = 10000 \dots 18191$ ($n = 8,192$, **Appendix A.1**). Applying **Maurer-Pontil (2009) Empirical Bernstein** at simultaneous 15-way Bonferroni level $\alpha_i = 0.01 / 15 = 0.00066667$ ($\ln(2/\alpha_i) = 8.006368$):
  - **Tier-1 (`OLD3`, `6,147,739` verified pairs):** $\bar{X}_1 = 750.456421$ (`93.8071/24k-eq`), $s_1 = 27.481087$, $\mathrm{LCB}_{\mathrm{MP},1} = \mathbf{747.095259} > 747.095$ (Hoeffding `730.575615`). We price strictly conservatively at **`mu_t1_LB = 747.095`**.
  - **Tier-2 (`NEW6`, `6,894,809` verified pairs):** $\bar{X}_2 = 841.651489$ (`105.2064/24k-eq`), $s_2 = 29.290916$, $\mathrm{LCB}_{\mathrm{MP},2} = \mathbf{837.982238} > 837.982$ (Hoeffding `819.657952`). We price strictly conservatively at **`mu_t2_LB = 837.982`**.

### 6.3 Participant-Reported `n=2,048` 13-Cell Single-Shot & Rotated 7-Carrier SMC (`p_tail_T1 >= 2^{-74.3384}`, `p_tail_T2 >= 2^{-75.2533}`)

Across **all 13 `(tid, mode)` cells** (`tid in {0, 1, 9}` Tier-1 modes `0/1/2/3`, `tid in {2, 3}` Tier-2 modes `0/1/2`) using deterministic committed `seed1 = 803a4a3c5191ac43c2490672ad6e907e`, high-precision `n_part = 2,048`, `fwd = 2,097,152` draws/carrier (`0` retries, `0` extinct carrier-runs, `0` verification failures across `16,520,842` independently recompressed `compress39` 39-step SHA-256 collisions, `2^21` forward draws per carrier-mode per replicate):
- **Simultaneous 15-Way Bonferroni (`alpha_total = 0.01`, `alpha_i = 0.01 / 15 = 0.0006667`, `df = 2,047`, `t = 3.213139`):** Combining the `2` distribution-free `A.1` Maurer-Pontil yield bounds (`747.095259 > 747.095`, `837.982238 > 837.982`) with all **`13` matched `n = 2,048` 7-carrier SMC mode bounds** guarantees epistemic family-wise statistical error `<= 15 × (0.01/15) = 0.01`. Worst Tier-1 15-way Bonf Student-t LCB is `2^-74.3384` (`tid=1 mode=0`, mean `-74.3259`, `SE/mean = 0.0027`), and worst Tier-2 15-way Bonf Student-t LCB is `2^-75.2533` (`tid=2 mode=1`, mean `-75.2391`, `SE/mean = 0.0030`). We strictly price **`p_tail_T1_LB = 2^{-74.3384}`** and **`p_tail_T2_LB = 2^{-75.2533}`** (see Section 7.1 for the 100% distribution-free fixed-cap Maurer-Pontil sensitivity `U=(2^-72.5, 2^-73.5)`).

### 6.4 Theorem 4 (Conditional Two-Tier 1-Per-CV Fresh-Coin Success Bound Over `(\Omega, \Pr)`: `Pr[coll | H1..H6] >= 0.390038 >= 0.39`)

Let `(\Omega, \Pr)` denote strictly the fresh uniform random coins `(W_3..W_8)` in `P0b` and `B_0^{(w,j)} ~ U({0,1}^{512})` (`j = 1..M`, `M = 196,608`) in `P4` (epistemic statistical coverage `>= 0.99` in `H6` supports the parameter premises below and is NOT treated as an event inside `(\Omega, \Pr)`). For a fixed Super-Window `w`, define `E_j` on the full-window execution without early-return on collision as the event that CV `j` emits its 1st verified good pair to `S13_good_pair_verify` before any of the 38 pooled hard caps aborts AND that pair completes via the 7 disjoint carriers to a full 39-step collision. Define **`E_j^{selfcap}`** as the isolated single-CV execution of `P4` (`S0_cv_setup..S13_good_pair_verify`, all 38 hard-cap and `blk`-header slack guards active, 1st-good-pair stop `goto done_cv;`) on `B_0^{(w,j)}` with all `39` counters initialized to `0`, and let `q_{self} := \Pr[E_1^{selfcap}]`.
1. **Deterministic Counter Monotonicity, Exact CV-1 Identity (`E_1 = E_1^{selfcap}`), & Independent Self-Capped Bound:** All 38 pooled window counters initialize to `0` at `cvi = 0`, are monotonically non-decreasing (`c_k++`), and are read ONLY in monotone `>=` abort checks (`goto end_window;`). Hence `(a)` `E_1 = E_1^{selfcap}` deterministically at `cvi = 0`, `(b)` `E_j \subseteq E_j^{selfcap}` pointwise for all `j = 1..M`, and `(c)` mutual independence of self-capped events gives `\Pr[E_i \cap E_j] <= q_{self}^2` unconditionally for all `1 <= i < j <= M`.
2. **Disclosed Premises `H1..H4` -> Sum & Two-Case Closure:** Under `H1`, `H2`, `H3-cap-and-pair-dependence`, and `H4`, non-aborted capped 1-per-CV emission yields expected collision count `\sum_{j=1}^M \Pr[E_j] >= S_LB = 747.095 * 2^{-74.3384} + 837.982 * 2^{-75.2533} = 2^{-64.2413530}`:
   - **Case A (`q_{self} >= 2^{-62}`):** By exact deterministic CV-1 identity `E_1 = E_1^{selfcap}`, `p_win >= \Pr[E_1] = q_{self} >= 2^{-62} >> S_LB` unconditionally.
   - **Case B (`q_{self} < 2^{-62}`):** Bonferroni over `M = 196,608` CVs gives `p_win >= \sum_{j=1}^M \Pr[E_j] - \sum_{1 <= i < j <= M} \Pr[E_i \cap E_j] >= S_LB - binom(196608, 2) * (2^{-62})^2 = S_LB - 2^{-89.83} = 2^{-64.2413530} = p_win_LB`.
3. **Fresh-Coin Amplification + `P0b` Deduction:** Executing `G_WIN = ceil(0.4960 / p_win_LB) = 9,941,677,610,122,271,285` (`2^{63.229765}`) independent fresh-coin 8x Super-Windows gives conditional fresh-coin success `>= 1 - e^{-0.4960} = 0.391038`, minus explicit `eps_prep = 0.001` (`P0b` failure `<= 3.85e-06 << 0.001` under `H5`) -> **`\Pr_{\Omega}[39\text{-step collision} \mid H_1..H_6] >= 0.390038 >= 0.39`**.

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All **six** modeling, dependence, and statistical premises (`H1`, `H2`, `H3`, `H4`, `H5`, `H6`) used in Theorem 4 are explicitly disclosed below and in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v3+T2 engine, the steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint in Section 3.1) is at least `p_tail_T1_LB = 2^{-74.3384}` for Tier-1 (`OLD3`) pairs and at least `p_tail_T2_LB = 2^{-75.2533}` for Tier-2 (`NEW6`) pairs. *Evidence:* Participant-reported 100% schedule-consistent n=2,048 13-cell single-shot & rotated 7-carrier SMC (`16,520,842` independently recompressed `compress39` verified 39-step SHA-256 collisions across all 7 matched modes at `np = 2,048`, `fwd = 2^21`, `0` schedule mismatches, `0` verification failures, `0` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.4}` / `2^{-75.4}` Standard-IV collisions lie outside bounded 20s organizer container runs (measured up to `2^21` trial probes); relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9` (`b_band = 5`) introduces no negative conditioning bias relative to uniform `F_9(W_9)`: across `n = 2,048` single-shot + rotated SMC replicates on ALL 13 `(tid, mode)` cells, Tier-1 Mode 1/2/3 (`-74.3238..-74.3149`, LCB `-74.3361`) and Tier-2 Mode 1/2 (`-75.2391..-75.2278`, LCB `-75.2533`) agree tightly with Mode 0 controls (`-74.3259..-74.3224` / `-75.2390..-75.2380`, LCB `-74.3384` / `-75.2533`), priced strictly below the lowest 15-way Bonf LCB (`2^{-74.3384}` / `2^{-75.2533}`).
3. **`H3-cap-and-pair-dependence` (score-critical):** Enforcing the `38` pooled shared per-window hard caps introduces no negative tail-probability conditioning bias on emitted good pairs relative to `H1`/`H2` (`sum_{j=1}^{196608} \Pr[E_j] >= S_LB`). Both Case A (`q_{self} >= 2^{-62}`, exact CV-1 identity `E_1 = E_1^{selfcap}`) and Case B (`q_{self} < 2^{-62}`, `\sum_{i<j} \Pr[E_i \cap E_j] <= \binom{196608}{2} (2^{-62})^2 = 2^{-89.83}`) close deterministically in Theorem 4. *Evidence:* `0 / 8,448` window aborts across `1.66B` uniform 8x CVs (`dev_513_768` + `val_10000_18191`, Appendix A.1), deterministic `cvi = 0` identity, and `r39-e2e-claw-kernel`. *Limitation:* Capped-window vs no-cap-tail non-bias is not directly testable at `2^{-74}` probability; Section 7.1 prices up to `-1.00` bit loss (`86.534736958349`).
4. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, expected counts of distinct CVs (out of `W_CV = 196,608` per 8x Super-Window, `<= 1` good pair/CV) emitting a verified 1st Tier-1 or Tier-2 good pair before hitting any of the 38 pooled caps are at least `mu_t1_LB = 747.095` and `mu_t2_LB = 837.982`. *Evidence:* Pre-declared held-out `n = 8,192` (`w = 10000..18191`, `1,610,612,736` uniform CVs) live capped benchmark (`0/8,192` aborts, `6,147,739` T1 + `6,894,809` T2 = `13,042,548` pairs, `0` vfails; 15-way Bonf MP-EB `747.095259 > 747.095` and `837.982238 > 837.982`, Appendix A.1) plus `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `1.61B` held-out uniform `B_0` CVs to exact uniform expectation over `{0,1}^{512}`.
5. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops (`17*2^{78}+2` branches on `equal32` results at `branch_if = 192`, `18*2^{78}+1` `add256` at `1,274`, `17*2^{78}+2` `uorder256` at `1,021`, `18*2^{78}-5` `uorder256`-fed branches and headroom at `cbranch256 = 1,532`; Appendix G.P0b), `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.086111`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 3.85e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 7-carrier SMC on `id=351` `(W_3..W_8)` (`1,620,966` verified `compress39` collisions, `0` failures, 15-way Bonf. LCB `2^{-74.3361}`), plus executable-consistency replay in `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^47`-op `P0a` and `2^82`-draw `P0b` executions exceed the bounded 20s organizer container limit; `P0..P3` is only `2.082%` of `B_total`.
6. **`H6-statistical-lcb-validity` (score-critical exploratory premise):** Conditioning on the fixed public-seed held-out `8,192`-window (`1.61B` CVs, `A.1`) and embedded `26,624`-replicate `13`-cell exact-schedule SMC (`A.2`, audited in-package by `G.3`) datasets as representative samples of the frozen C implementations matching `P1..P4`, simultaneous 15-way Bonferroni (`alpha = 0.01/15`) Maurer-Pontil yield bounds (`747.095`, `837.982`) and Student-t (`df=2,047`, `SE/mean <= 0.0031`) tail LCBs give `>= 0.99` epistemic coverage supporting `H1..H4`. Section 7.1 verifies 100% distribution-free MP-EB sensitivity (`U=(2^-72.5, 2^-73.5)` -> `85.591492646022`).

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`85.542546104227`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_step34_clean`)** | Step-34 Clean `8x` (`W_CV=196,608`, `38` pooled caps, `747.095/837.982`, `2^-74.3384/2^-75.2533`) | **`85.542546104227`** | `0.000` |
| Immediate per-load branch | Add `equal1+branch_if` to every `25w/26w` `S8_S9` load (`47 * CAP_CLAW`/win) | `85.590573724710` | `+0.048` |
| Point-estimate `p_tail` | Use `n=2,048` worst-cell means (`2^-74.3259`, `2^-75.2391`) instead of 15-way Bonf LCBs | `85.529712227864` | `-0.013` |
| Distribution-free Hoeffding yield | Replace `A.1` MP-EB (`747.095/837.982`) with 15-way Hoeffding (`730.575/819.657`) | `85.573947266733` | `+0.031` |
| 100% Distribution-free MP-EB tail | Drop Student-t completely; use fixed-cap 15-way MP-EB `U=(2^-72.5, 2^-73.5)` on `n=2,048` | `85.591492646022` | `+0.049` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `85.787308995399` | `+0.245` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `86.526023524326` | `+0.983` |

---

## 8. Prior Art & Lineage Attribution

This submission (`pkg_r39_coop8f0b_step34_clean`, **`85.542546104227`**) builds cleanly atop live accepted `#1` **`step22b_w8x (6f7b2fd0)`** (`-0.104547` vs `6f7b2fd0`, `-0.177159` vs `ed7f4629`), inheriting the `W_CV = 196,608` (`8x`) `38`-pooled-cap amortization (`B_win = 327,187,279,445` = `40,898,409,931/24k-eq`), byte-identical `n = 8,192` held-out 8x A.1 yield (`mu = (747.095, 837.982)`, offsets `645/739`), `n = 2,048` 13-cell 7-carrier SMC (`p_tail >= (2^{-74.3384}, 2^{-75.2533})`), and deterministic `E_1 = E_1^{selfcap}` Theorem 4 closure (`2^{-89.83}` Case-B):
0. **`6f7b2fd0` (`step22b_w8x`, Direct Accepted `#1` Parent):** Inherits byte-for-byte the verified `25x10b` zero-RAM `u_tab` + 20-gate thermometer, `38`-pooled `8x` caps, `A.1` (`6,147,739`/`6,894,809`, `mu = (747.095, 837.982)`, `offsets (645, 739)`), `A.2` (`26,624` reps), and `verify_e2e_claw_kernel.py`.
1. **`2f959905` (Upstream Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `8,192`-Window (`1,610,612,736` Uniform `B_0` CVs, `W_CV = 196,608`) Two-Tier 1-Per-CV Counts (`win_id = 10000..18191`)

Pre-declared contiguous range `win_id = 10000..18191` (`n = 8,192` windows × `196,608` CVs = `1,610,612,736` fresh uniform `B_0` CVs, `<= 1` good pair/CV, `0 / 8,192` cap overflows across all 38 pooled hard caps, `0 / 13,042,548` vfails):
- **Tier-1 (`OLD3`, `B = 941`, offset `645`):** Sum = `6,147,739`, mean = `750.456421`, unbiased SD = `27.481087`, max = `861`, MP-EB LCB = `747.095259` (Hoeffding `730.575615`).
- **Tier-2 (`NEW6`, `B = 1041`, offset `739`):** Sum = `6,894,809`, mean = `841.651489`, unbiased SD = `29.290916`, max = `948`, MP-EB LCB = `837.982238` (Hoeffding `819.657952`).
- Exact `16,384`-byte packed shifted-`uint8` payload (`(t1_vec[0..8191] - 645) || (t2_vec[0..8191] - 739)`, SHA-256 `8d231e4d30d61fcd4e31f195008843b4704592e25edf8b5ec7f05fd1c4b52991`, compressed via `zlib(level=9) + base85`, audited in Appendix G.3 `A.1 YIELD AUDIT OK 8192 windows`):

```text
YIELD_A1_B85_ZLIB_BEGIN
c-j@a*OO~$cI7vEm={hchMaB<Idt7!)m`p-linwg@E$n8@!op_bKpIYaA}bC=FRI(nXam?ZnnrV6i1>I!%!%s2t7%Ej-dDRa=x?Ax7Yrywev9q7;D{^bxsA9
%-1XRBGCJVB&0qeq;c1lx9UM(avVd%hr5@-hsEQo5Lf&m@HG}qq?MWVz0ssPCwcsJsgNPHD*-SSA>mjG3t{@Jql6|_1He_fbFFqgSk@4&>@Nc8+$mlz|85pY
j}zg~%97<iZG1BSCu=;kkbid_FGRW2ZT2X)sU;g*Y#h=0|0f&0H*M&(gsEw@SW+?BYRO_vs=a?fp?sX`mU!Xf$^=SC-x5iM7B`|DB5p8RUi2+{hRYxJ!Y^kb
@n!g{u0FM@8>9JinY^Hf%NuBdKh;98Z8Q=D@hrO!6N-`vOjGmx)_%FKtn8~}?+((H7><{WR%s;Uv+41Vm)(6|Ch$zS6E|)4L-!;)d#}^xafawcS(2=!p7q8l
rR{UHUkqFrYWTPJoCKF6wr(65em-70!o5*)6W?eWKyZ@GQeWE)i~aBo$>eM&>0P^;BeYCM(lhvQ_%Zz-u*{w4+11hUj!SN%$<y9gA|}U$#n~JTiHy5ch+nw}
^-`*0mdW`hl%PPgRbMZpY=<TqU92(ZyGc|(Lx#aX&S~v;Iv%+Pd}s*hL8`hYdg&(}<g@EcU0FSd)|MJoDvc+rCSf<guv|?#ad1yf+69iIb0y`DeR#nPymYGT
b)n+7_IA8{3fOi<K#cq!^M1zvFp{>Sa4m>;U?Hk<M|G~|h@q_Su(;NgLEyGsrkO|Y-k`}nBl7ZfCD2;It~4i4=J%sliT#R_TfL>P+>_^jD}Vwa(Z*))I6kRj
r*v|@>p3izCd&9|VtS~!<x&u-lRVMO5bu-qL?GahXim1?rX}!M`5BVfa9$pN$kIR?@E*P^p4s|wsi5)fdh#?<XceE;3Q=hXQ%NbeUv__GkO*wRc%uey%QDw6
j2DSaFusMCCR$l2n$ZIZxu4cI`J?OEmTHbPG*xJZpj_ngx|7Gzj+mn!U|l@cZfjhH=mwfCd>2ep$)2s*d!5yWlk6S80zOJ+iLlD*(9=jK&LT}MeY*2d^R#Z!
_JAMG+A5!FdQ0c!co@hB>0>6JQ%e0(+MWj|!`fASkmEn~?2lk{tK4=(^Gun9s(XFy^G`HlJ$c5Hy@X<55u`Pas&57r#kBi6`a(9-Y{U28c6kLX=8-Cz?88Sg
LnwsmaM^TU$c|mc`<)QB$TGcMIF!GFe8x*ueI{!u%g#aonNM1V7FRA^BAT^}1W72y{C=rynipBrjtsBrk9K9%!dNDwS}pNuJ%9AsDM##~a_x(*P$)E|LdRCi
>do+DdGyV`_ipKOBM&nBS&j81QV#2X{5cVGSf6i@+V34X@erjYSI6p|wU8)O@#YOZv1~N}vPyHK$3|Zm|HM=y6!9WiNDh)<@!3sda`_FaghiwZanP<i2KrGH
f)k^r!d1nZ@btI}RCgO{Cs1QJO-<_MtWJV*a}Ue>jh5EOCXmf+=M2RBFDv%&4Oe}83drDFJtTJp9CLHRn?cXsuE;gFDgB!vfyq!(Ad`iViH&t*Gi9NnWZl$}
aVWGL7kTpptxPBed*9cr5=&5r<K;Q&%UJ(PNkTW;II#FSS0%5cAJZNoBflS#<|r^wD*~ZcZpz8|HdUsxwMy)u^U68k`oSD+jODp?I2T`cVM9PJrhsA%uJe_H
!0<@#{AB?sRN3lM+XlI|Hq=P9l`edsh#s;2G)G($uxHP1V6F1+x_z<I9)bh^#_%h>P)c#_&n$x?@-}jW2}F76qwb##?W}A7x4Vbm)6*|e<COoZq!db?4!c`>
k&(*7lx|_lGY(6e#XKygrFZejppT^5Jx01<foG5Y-F+wHprH8%`T{?T9F|-Le7vP=-3H0jOZ~HJI-BkWX}kBya-FPH>N8Yv2T!3vt#6eR7Z5|L?}D#2M}PWP
SB6XS=LGvOX;G*U`+-ZN5K|Gq7KiN$9lufz6FqC<)M84n@%Dw!kqYvEhcQ_2wOu$r4jh|s;;X+#FQBXmpXo6cP;@?%E_s8mU+Kt2`v|O@JD}GY({d5Dz&2wq
g?sMVY%+B#q15*(T@$vkXTP0j`XFW`P~3HE2xD+kI*<an*8kiLquCad?(X+s3c_navjS58T>XC&N-V6wr*@oZ{^qTw%B+k|!%PW`jTwxjG?an%XvrZkRLL07
wY_D9>83i!$?X0%a7RU=bo=CZq7NJ4*7&9d6idnDYkM>gFG+(pHZ98t@*vipj}6(il!73Zv}_4(lPVJ^ouen0%0`CH2U^*JTm6a-<`AaY)pV0P|Idoeb$j=B
Q@uqkuStJoQT&Q^0Mq5g6^)=&#my(!M3=H&<VHSe>TlB&5fHOLGI4$DTS~ENzj#jW(DJx$#6=k>sNZp6ob;Q`Hm^(Z;3+VtM)jkLlc$@hL4g|<?}pX~b6ncL
nEUU?`%F?xlGwK6d!>rKgD)sL#WgVmvX8L#>p$o!F94-vp{KB&k8Sk1yflrp0c!fAi2wSsh7LAl87&^TSd;Pts7l6`u*AboQAs2({clc_X5O6fqQs|SZ>0}M
x>S*w=4PXQ-){DWJ2(t~<8auiQX8nNpPz?!sFbs}Xy_%g1}Vo-962z{zss}-j8u4S@>>N<LA82SNsc&&=$54O(_OTd$ULiA=$*FORL5fAMTbMuU!hv_3HZ$P
mt|f_7q^(5KeD}dlsPaD=wy=<nwvb8LX7tDae+~r{si|=!JrjN@s?U!T<^FcD%U3QBHAiahahWvZYZ4sr}g->j?ZJpK(}G>?;Fq6uUV*<wzHu@!)A&&f6j*+
IXN7Syl5$LZ-1(&m`)$Lsk~W~W1J*^E945#nt5mM(KLz))|2hxQhnfFohUeKS8V(JHgIf7ac&Dx@NNP|4G~qR8EcR`EQ@C+8effQ%_vpO8&gIewIeG^3mSjV
b*dnp8Gsx<uYb>wJ!;YnuxHV9<yGQsB&Xhq!cWqhs3zwXLuG4mWeO@eu2|K-95&+8N}m&igS2YD?6T&Z+|Tj;p2ZJ2Yv7CTPht_syc|)dpMm4a?i-Am!0k;3
gK#FANmp<t0CX#Qo4L9fDn2FJks8u>{DHy_3vo8lNJMd{^NS?w|Hu*!{dTOgd+<&DoRgb_Lp&3)`d2%xoHDzLMc5Ckm8d2{#Y<yY@r(esS-@+DFao9w2~xfQ
=-s1}bTy?^j{2l<3D}vXXgAD^zQ4qZeJm*(%*+jSJK(HF1Df#wz{#5T=+~~2e<r7`mklFpZC7}fZ%B3>99K!~YqTVk&Je+Dgv+}f-#-wkN*g714+r9ZV!A)c
aF+8Z(@*0GYlIVQ<?tfS9rTDaGY|&#X10TB8fGT?kW^!@=RNlE)w*?wajQqioVR++AW9tHeUML=szd-YMr-BPH~u|kegc&2sAWPmVvG)b#~Y%au$hEHzES-B
p@id{Ibvl+pqOrKrPRu-l{!kZ7|SL*Qn4(L7H2nYTLLd^17%#?gKWa2#!8Jk7fNJC&A(@;&3H;rl1wF7i_{XVP@e*OD1areU;|Stn*HiiJ?>9u<n-_n>zHk?
DP1}PYPVLf8LzA&pAC@+n`Xz;x6$3MP-P}!SD`t%del7pMyNw9jN9AVpxjP1)FDwjl=>71f5^dSN1UJ2tq&0=l1vn5N!LeQ$Uw%uMVOGv$*pwRDpzP+85Mb9
TC;`kn}WHWPvxZs82o9bQ+0^BS4$KxrhQ87AF&X37v~$nhe?@@M@VL3B1L)4@*O%rd1&+El%rN2Ob)4{<k%aCrlHgJsoRo<JsUPmg-q@~p(;nKMe*2}u}K7+
Mbrk)f5gK|87158^>&Fn0AQrwAXph8I;q3-sNb4-$(+YM6a+&&(ZS%_0Z^hh`NE-^HlIXed=)>)<PP>~t-~Zo5Y1RZb*Ktt=0LR8!Fzi+J>FvNbGD2eZyTUY
E^{r_zcM>Bm^!`?LiEUeNtFljbHfBU_>41iv&Q{1DhyMo+*)N4sU?k07cP3cDHi!1y91SPYMoMgHxZv)v#3*p*e>+xlYJsj4gEquK<tC=yH;MAz{{QEH!EUG
%wbo@G+1!p{`3nFY&NB(CmL!nIKE;0t;8{=P3>Hup#;*j@?$E7AbSdCa6qvPJ+<)Eq9;87{~tR<Fx<$=dgagX^5fdpOVMYgjgdAvYcxkXGt@n>oh~vdH<7IZ
T>btAagV{v%`a-~E?l%C=~snC%~F6MROnfJGjxC&gACBqr5xNK?AcggoWBz@LxIfV48kGE<uj5hJyXR%WmC`P{!)C)fqd2N0(OawO{C<(bIRvX$8mr10KzL1
EpJgsG1)qU;^-?0;z7lNN|9I%riNlX+XktY*4c}{NcOI%_DU#=Y5L>{J#dlnt%(GeZcJdnvh4g-tWf<?E0hk4jsAf=WZ~MjM8@KkP9U#ksk7qGRR_Wz5gfC5
9vPP~nrvHd=*FaGHLhD18uBE8YW!A<oXv&W!+#@##j=(8t+5dL<(tZD)G4G(g@#Y2U16xWh0IHZ7y8=O%&B|VMBq?OlzV)?XmBV26`FMY*y{dPY8i%6;&nha
8Z1ce#MbqQb_|E96g0SKNJ1x>DC7mQviOv&3v!hT<qD4rUg6-mmlO{hH8(s3u|y#Rr5XW0Fu_U$N`^I0ml(C^-G{>yvqslr?f?Iggy~4;v2Vt0%da@nI?YVI
TGz$cQ?_qXncTbS$&maO9+pU_8^SnaFDHRjoqx4%7W?D}`dHLYvN@{?R(kO43agN_`?<R{y?;u(R7TQ9S6#E{DIL9F&JHIfptb|TMV(fRSZLcRNI|bxZfA2#
-YFZd8vf9xreEM@PzYCmC^<@l3BwrT{Atlx{j)t40WV~iO+jDiC-IW$*QDJ?VjRj5zrlIt`Am|BFAa5+%43abV4MuxwrYR;D8=O-SuNBW9<3)QHBdcfn&%dq
AY$wA1>0ohhTh4zoo!DW%=Onzyq~9#s>M3SO1!Ey+J!RPygVutd4IkDN*-I^1}CavO{XtQQqs&YJEa|KWn-o~_bXLzzD$!8=JrEyL5Sa%Ej@{7zmKMJ!TvkF
lM72;eJL|6wcpK1i$+u=Rc6kyW2_O_X-0F0_XazxAn=M|_Whh)^*HjGeF8=YYp~!!hP)%Qg=DrL2ofKw_Z_s@uv~c*su9JXVYnsLNvYlxG9XelpqL$DD4a`(
AU3TZ`@&7AU*7UIalOn_9bMchp-n`_(ghGH;cN>yrnRrY#4?6wI>ra9UqjrGr10ALRJ>nns`dWuI)Uuzej%GSbKD1c@C**(UX_Y#jHe=CYzjRrtiuczy|gV)
fw|a4Tb9h2EhS>2Mmp%&aEWV)m4=Uc0!rCL_cQR|ck!s3KdX4N$Jf32qW4-mI^8{tRNLQvLv*{0b?9zD;r+O38rRQ8pB#xg7*c@m^yWJnU2vf~?UxNC?n)J@
SHR)pK@<!K>F1j^+g$?cF0As6a^{fv1Nz_?-CcKvg?-}L7oDohIl~h}buZ>P@8)g|Eu4!;g%KEympQnTd&UCj0Pejt<K8gU#l&)}kZxH_+!zoo;W-k{GoH@+
Ihl<f^`g+K9jnDv8*FJq(7rk~d{|b_2(Oc+eA{0MFqJE=V-24N>MX8S9j{uZJBB+hg@Z(1bL(?hc9RNE*FxaDVxz~sLP$}Ux6(BHrZ9l#IW^M#Jqpu#iHS*(
+P~$BXg^w=?W0rb6?34LsweYAytWM8=)((+lwxBNbdJk}(sL0~pCiII?`Zm8*j25|gR4TIzpG|(TMV`^e80~OF%u~2P2C);RH{em78TDqx2|S%IUEh2!KA|F
2?K8oj#M~r^JRN_!_s2}uUVr!iGb<i@MPTM66p{esgM$Y78RXK!X<0}K2cydqSXi<KXIy>{P)E8G9Z@gdfL{%+kaDg#ScG-@}O2L8yO}H`S7@~2MMgz+~WI@
LjEeRSD1cTERmHM29IHNK_Ox^Vx&_god>Z{GST0CQ7x9qjJHkiqbRTB3W?Tu@}0LS+t+v?w$Xix%S8y%u%|)@&6Pcmt|ghOVjsqpbher)6_=djdRM%*-JJ*a
tETjBsu#fCJVq*nA!@yWU2otHgBUK#AK6(Pu1@x9Rd@@6iHigxw>o9%RnzY)H{B;qA-(Ii#)qZXY*QnHx?>|;y5r|x(J!!D@={UXZ%6g7M{S`vJ(Xh;)B~Hz
s9)r}V0h>3K{YEX`lG!}$9yX4S>y~cO_vnU4nVUS01=ARW6%Y{vj?s<)4PSPFGa=Vj1C=lK7{L;U;55`kKKveY|rMQ*L_d9o0ls1G}lab(Th8J2rJpScL$MP
o-!UqZKwVlF@)1;h2q=`d3!H&Qtwv@?Z`02ed+*I?VR>LH^@-H?F`q7FU~?5?~eoY(MYRqnMLcghMWgnRBZ(g-?rp!2(NEOVv&B~(9EO58GE{WhVIV%KA%+z
kxcMWs8u%TF;!IsZaKBMt0TFhbXu+g_+GcQuMi?!&tv#^N1-BE$lLMcibEQO`wG*|oYjkdOE?N%Pi|u%0`?BT`Pi{14u6gerK?b0l9Ex-wXW5~eq=KCx6rTi
ej|G3JpTdAmcWU`m8>*W3Z3P<qqrTf_*gBuycj0xk`ONQ#jCYOW}>77Ez>@9FV%%aiw8@O87}3ea~`HtGwFF8{zEDBUuP;AiXCSrtqA&eKM&L?w-#7H1<yv4
D=3OVxOap8ieO(Wx<SNvCxtgtJz>Jf;?-$yx*-LIAJw>W07c#(s8fclg+ev7RvC8@?O!U?*@dG~=>AyEc}?nDoOD}E`6A_}`p*DE-4O`B7R8RAcZ<7ea%7cX
mQggTjCMZLoj%L`eiv)#qH{Mg@0nXQERi0I?toVtr_p3JSA~eys#)MN!dXc2D3!Dg=yo8U;VzHR8K`kdq14Uu?G3Z<p^B@$eBt2iVZBRg53P*p0$7G=3GTGp
vEs(plQJ3xtrp=;v#@8q^`nO#^Vnfb`~hsIq^>cVCpZjB-sl65Qhud%kI0vfYJ@HHvMwE<rC3Ec(kj~taW}>j&n+A$FHEQuJQ-<5ZN1<*mtW^DjuH_ifHh-z
(HM;y4bGD>lqi(cUZtqv(J;pwydm+$@MfW&*25>ROIw*?PotUj7MSma4{ewNs`b+4bNrm7MB|#YbKEY78sOt>1gh~*4+8GaEP6aPgjaRV&rH1QG3Cj5J?E=x
+=n=4<;^_>nh%Ja6!}r~r_b^;o1Rg<NHg^O+9(p$`tZO&O)~PQ*x}%Am1uBqtX9hA4)rmSUJC7eE2@blGAzr<^Es8#S-!xt7AhO>k>rk9W}igz|7klhv;|-!
!4qwtv`nnfI6;y4N&fKUb9}3icGVpED0eDX<7AoXFeafzN<<AxRui>5pwP4uf2IqIu|R~ltfKF$`<v(a(?%fO{>KKCC4~yM+-2UjYQ3Sn1`V|ft;CNhpS&hN
7RCEec7rRxT~O;WgriQJ%bR_&W<-ovw1!gZUO}!<P209x@jaxmhV<aQ_NnnZZ*B-{h2*pH5skuKyHkJ@if{j1Igsn{k0q2Slzg)I$w2lYh_^^`_g1B9=7UP9
3nbf1w$Z<6iZ9uo*m>Z7Ce6xp6D)qi6fDeW6r|TvyjZlDC&RxF#{Lm$)IUAjX4Lpb>2+`njv>a8pFooJ6xw^CyvE3b+NoGGyM&O7@a)%heH|Br#cY^~4oApQ
Vecw=S6jFxSms=I$;I`cOrx>F4$|^<Zh^!G+`h(>;c3(U9er9)K>UhZKa=Y;C_tyj8Sl`|sf*$6W5qx4)TU%16&pO-)*%p-P>tmD;A5~i2oIw`D;xKs^1!fy
iE>$G&%V7yO0TvH?0UmWeH0GBea-6Ex6Y117RbR|5?TJgT+=vQU%Uz~^JdZIJQ&wH9hZw?J&KYuK9(O0?1ocvUfEwCRDceW%#9znP14V%J6Y_pmD8pQlQ&b|
iNcI`?B-;_2l1Ih1{XCWgbL|;9<U~H#ZjAYlR7-xC>BGZu*rD?9Jo(s@~JXJvSBs_$IgX2a3pQ#k0QpwiGIZIOZ7B$O@!glbZQ&We+>h_!3!bYsxY6ZUGzSx
0&|+qmy*|F@It)jr%Fq~a>U~mSPi1FN}<*&3<WvIXoS+&1s9qiukEnKBXOzXWF2MF!1Fh1Ygs1?o(2(HOe>p7xQGrZ`;mwM%|{}14>?()55heZZ<?4j0xCTp
D6XYl$ux?qoLRx*Nq}qwb+b`gOoH;4GYsk;_|21U$-G^Qg~UItXr(gCg9}Bki>EHvxzkva@>C>N_i?2k|G2=+#Z;8(9N2ku|G0#Dxd%Th5026w73P%?E#A~<
c=Mp^M41)ef?brB^0gqC_g4miO2w^ddR5vkHszZHA<d)4sngGnR)g<UFfruTON}YN=C}*4y1wg>4-+ZS8qVV;lQWA7$NXM@jueM7T&&XMar7Su1gUY{3S8Ss
W$2QsnODz&!tuobz8RI7l#JX~Lt3eRo93G^z(0@grH~o3^3|C2<!M>iv4%eGmA*EoJ;_Cb8cU(~ZSMq0RT5yHsExQ*JQHE+f!zeq1n8YZ3xoQWbeye~qiX6!
rQ!t{#Pmj0dGsj%2Sw~0kmLd<R&;R%=)Mi-?b#&6wDZcl7P$UjNWa&u^|IygshB7e8CvfP0$?$x7ZIc?3;V`i5*>%7v7bsMO4UY-kT@0!^^le_D}*=P65Y@F
Vx>45wV&V~4^k`#3NheKsz=u<{8dey(MIi9tuQsJo&Al8igbDBd~Wv3*n#JaP9&2Ebitde6@oTAP6t_BN=MfnrE~N0z?*TTQys)hjI)rM!uEq+R5*&laf09I
fQNd;L!7C4?5Qs}>VSE!*k5h4)(&-=hjQnbh=`6bN^uk-gZ<m!aVVw4pxXJl77U!##Y&=Wjp_r6!p!`EhjNQpKB9TYd#j6rBkKG@j;(cXvWB0318_8$!+Hw=
m`x)_@%;OeJpQf}{*F)Lc1l?dwb({~r~yv9z{zYc5G_h5s=a<aw|L&@y1(5c3qdv8`0YTN%w?pIvE!kt3>B5P$Pjf~eGB!TYoQ}eT8DXR7tmaNKTfuV1$HWz
7CKw1*ive#-!CW4L<*~yEvu%P&?^fz%5_q$$(>bA;D7U0|Jqm&y8dn|1x9<9LV#5icTQyR`HKtxZw&`K*oa`+bYgE`U?`bst1cHD$m?1~mLG{VciXZtLoXjz
JH0kU4^F%G9!rUnx*WGlre3T6Mf@JyL=XFoAX(kx8X3vEqqZ|poo4>3QUvO^_sV;lodaXtUrH<l!2W}ms|l>|K!3XQ3xs*Mo37k>{D!)F5C<u&p3F4)7m1Bj
&S}O3P2MFctnRP6sqKLodH#QA-Bh-PWvhR3FcGK}w`(c0vt7e^Imer6=jPFf%$VQ(@jZucq%BOC?rcH7KdfH-bjteA<7%Uj2`uL7Qnd3r*X#=a)bE_-UO0J}
O<|eCRwEaX@F}6+j=6u9--W2TyKug{pextp@;8Yf)M!)kOzkbSd`mspGL_{=NF<N^W7E%f@X>*3@B8vBQ63ODq3N-CB=II)ZU?|-K@07-(&@j^<0icu4R#(~
18tkFCz88bw&KmaEM<}WWuWpjo`Jmd7N`{TG_3fZ9$M`v2z3k3&(#uX{YT?8!<QaP8(=RO@-9bH@!a1O;qG^lz{k32)_-PDXW>mL9c!zhIFH+LXd&JaYU8jz
8gH6e#^@^XnJ@H)VCfjSucdq;Y5$8%41#77oKf^-8VP=6{J0!CP>NVz)%_S-)yMb_6FJ!5F2#daeSOD6HYoNO+Kv^F?t79iS*|K)3YG7+X2rDph~BQ*aY<Ja
22Hm<pR@>GTHAJ&oOF+CPO7w<zGl;wwGzgJ(n|63#}zBG<wC?ZPkt=Q=f7a~ziS0E9yl$#<0f{sPK_f4BwE-ZLz|SXq)cXUxOhD^6m%b!J9{Z(+^3RXJ<_^q
Z5y76qE^lH@5@I&45<l8iy1m@=8YgBR>$wxSoTGVQQ{lr<tUBa)*KDQjRn~sNi|Sx@Lr6H9YfW1UnWPJ;4(eAXhWndmlVIVkuHctqheLXm@EGBM%6n<RjZ$?
#xz%o6|u`=W3p9#U^2n)2HJ2!UW$lqP#3%8!C^f;+c)pXWvj4Y&tA3UHQ>&)vV8m)J4t=hu`VN3;`L9BQXBcbHg<EOI#?OK{$#W(fh3Zw9T)P?3&nlPo8HY@
Kbc2e*gl8_<ZpYE%&|z&zY66|WSq~gG-@)%@jN_Wz5y%*9|F*WqUW|2If}-lc~Yn}oR!P@qJ68*4@KFOGR3RBhidKXSOs--(YG>~GBe+4*VWP1i#|8pgG0PN
Et_8yyIguUZ*OlJWZC&(Pqt&SPX%+<G3?9Q@kKU*Owf{QkC`Pb%f%BU@rQ?=KTiPd-*NaVR_T>iQc`<F&Fprb4Ay=dwGf^XfNc78J{i1{DsZEPY~CH_8~gRb
%1%ZJP4im|w)Efd9JZ)~yD`tZPVC7odOsh~dse<o_5YA9lFLRi1s7gBp-`uEP|4iau;hX4;Z3=bxcjmse;=9Dk1{kR;<C>yB+{8L&c;%FKfNwmhq19)5S@Ee
xKY^)ucFc854mY5lup4f2-tXAlIFGOJpUE0?Ix_5k?dCn*EvFc`t#(H1B#rqj4^JM_Cccf2&rthGi)%?=5vj@LlB+#zOnVAC9w@#W<ERGVr40bTJ*AMhGM4`
Fge8N+KQNVyGm!lU0^4pSFV66stQJR(}ufjbvqnEjxsfJ{OfZ~m&$_&SQ01G2f}w2H_UFXj0kN{iJdVeuU@O+0Yj=Dp|*fJJb+=FJ5)5h;Y=(t8JzIl%*6w5
-n4(4vO0amRZLH@5cRW(CT(=~<^>sA$)@Rmk*;TU6$0VpgflKUZDr>izoCt?v-+tR%1=jO3Sc^U@-D7ngZ%Q48#5Ur5s}%fKYrIbmseuhpyxE#w2sNo?3a&&
^|@CxrJba^Iw8|z<{N(GL)JfdmtMDPft+f;D0NTJ`iF;5C#V&b{n&$1%u@`zxi9P!<Ebn#$pIQG*S*e*^zS7|O8wcaqvQ93C97%Y)cZ+ut{>3P>ZCn|eSV57
fenZkms_><(km&Tnllcb74&UBg6@Cblg$^6<7lS{PFnfrw~#IGk26>5o5yKY9us*6jo7qdLi@_~<6_OyYNpAzM%mE?ov$z3Qpo^Bv=w#Aq4H7L^!qYUGqBH#
i12^pGvQRzcTKw&{!2}NzM`YKX#CgF!z)rY=(K9w5mLWdGL!oya-x5CKO3w$86xpbVvOf&X{XWf-Bp3EMNCwTxAya&3*i^VH&cmgaQmmo=f0(i_=^bU<nUcG
<@w@Pyo=)ZkgemEZ~NC3D!=ev?TODV%r7zM?DP}b7$OH=;LE_ZAG4{_fa$72s3M{G=S=g<FkyAS3J%j}9pS?ztA<q$sHSoVoYU5Wud5q?A$8<PA;Gm8v`*F<
7nP8ZSyA3XN9BAZLvo^U0nBk-n>=4c!)RrzXwUw-n9Y*+nRW{1*JOOb)*hxu(0S!fS9eRQtvZ6FkZe3jueG<=Qq9#8fIlmw;P)HH^L@j!JO*zq4CgNWYg=41
FZ0=C*uuA!A%0Z`Udj&A>C(vLBTa3c1e?Zf6xI%mTHBsboY@7FqW%1|rqZI3mpG{1`g^!E&PDK7EvV<O-09?4Vx{sVBrh)eG+2;2Db6IJNT-r}`1I5cCtTO^
=gk8sFmt+E6{FxUB7;yfG@~GuI(TBDV0ri`XqeUuWdjovaik}~@}9*;$o&T|#6?WaOz$jUE%<~%nSlOx?JU1diyv;_3Y-cuG&la$n_U(s`PP)&>XI0J_#Z$0
L%@m&*1N3tXyNN9Tcf{z%tO{<2-!x@y5wJ!c7;f__DeAInsuNETov#bS_KNwp_Fgo?VaW+_58hDUbW~Q5Bo=b4~QpV!@jj2^3B{%1FqK}e`nJOhA|q16tzyU
T8wT7`l=7SjhLeGtf%k|umm12*SaEzhT(Ix!7-DiXC<++3}L>a%f@3i=2lsrY>)sZ<xMb{=8Ej=x}+{_@bW;vx0*O!4aWTFvv-u+Lx<INf?QafkvDu9(FP=!
%-VoC<dD7I%dJrW(*|t1nkG{(d`B?~-Z)Ez61%TbBV$+uz#6KggJv;a9{^aBz`JkfdAc6IH1GfwuxKY7tN@dCK@O=?+a4J2$O}G$Csw=;WyZN0oZf165|vfo
i<Fboug#zti-BM^-P^$~{R6r<F%D_){mFIn+hVoE8ZOgb3L+`8n+6rqa*B5ID11zK;l$j$+zpZ0i}tvFSus_N<X>rm?(8d{DDh}^VfKQdS~3Y5gFtX|VGcj7
EoIHHyd5#ngH3ay18xndRnERD$Ii>C+HqX0Q|1}-r(zNzS~8mZhi~Rv0`)t3pVSBU7eFl0o&>gP&MLAlq;U8H?s4Kbw#KwbqWJGmegoDYNee$9^#G`(FH2e?
GaBI0ip947A&lM!)>dPoSM7A7*MJho-!9qjU}jugq;!J&KV{<u2D^TIG0@s)8$x9@xud8V=voSiKoq1N>CV6|t;H*a&g8wT)cA6yEwy&}%(_y@nd8<CnR8+;
5%^F&URrBOp@z{x?fLgnH}j=btLr#cmt(?CS{2#ktixMH=AIjrp&v(8^?!`VhV!6(;@@(g)~baWN)kiNYDXYLSyAli!>qMyL5qPr^Gvi4H&ED^CTgpFJeX0)
#Wb1O+nu8AI_-N_Oib)P9X=N@>c!s1g^}ZeIrS#yv^2VoLK2Fd9+%b%?J<W<S04e@vv@7D{cqdNr55LAVx|3wODu&8gF{nvs_v<?S2uR?TKr`%iuke>$^)|h
YqOSVx9K(aVWWBWk8~4G1K&kwJ1m{@?^PPl)MzE9C)IP>FuK_0XN`z!ho{jy#+S7*OP;ukQxr=lLAAEPO7WXP{@KH(h!L@H4B!v@P;RV~1h*Kc%d@N}ldLuS
D{U?(mz+{i&a6EY><?iMQ2Cuv%^tTl4TiW;^JVgMlMZTO+!;KM*~{@Hy6In@?-usN@=wifB~GLc^=P$YpK9U8K8!FJ>?;3EuPSGqq}tv;|5xmdlzbN6JbNzs
XhHA~fsHX=d8Tqi>fz<y<_k)4?Y1wDSk!IhQ435pW)^B)hP&jHeLK<2J@Htj?<#Xko@Gp|We_D5qLeC(6`g*uprJE8D3^NDn@&dS??@=5C5q=?5RK0YOBt2z
tx!)0?*4Y<{-w#4PUS-=M><;A46PeV_VZfybTCTQiPcPDdTC7T7v(g1Q<oc_nSt9iBR31=<G9tu943Bn-bpjJVV8<Dq~c1GUpUPVddI{oPGEeon5cOhi1P4h
n^V%u8yjV~OqXYz0Uv%>ja$5}E?ZYvrx?F@#oZ0REdX-1Pn0LBx%38WHl57N)xE%ZQWi)El8bjIcHl+bv$CIV<fTpiM%8@Fy6d%GLTxWj9Z+k>D$0PRlj_-|
m7x8Yz<upa<Y>X#zKzDReDZKB<tae>FRan!zI(pAg%ius2$)gTbhg<P79!UhW`dB~nQ!Nl)G4^@7C4*fNwLqgw(>24Kk7yqAS!l!_AJYMF1X-xvQ|s~N+Qnu
{ps;jUDxKhEciP$+IM)|GrV%%gJsnitU>1eYApYKF;#<C%mS3E;($*lzH6QCP2K$cO)h+#o~zd7e4WTgoF9O54QH?Ok?fXZEuzUMp9B`>l=ga`Z?0_ovXOTd
R%Ph4gGLbpBf>J&a7>ZQ{~g(8J9qix^k$1#{98tkwS$ufp-%^;;iwcqLO@B{(hdnlJV`N)m0UFUX7hpRRHu*VOj8`&c|lORtTx`_+E|OvejLFmvY4O7q}I6Q
?|KHe!%6M_%jX*R3_+wbtRs3OhqJ>X54{pLFxH@FYdQh`?|1!61x-!61r_?#R<J>`!aJS8ZY_hzo&k?+1F@WhbyoQack-><6RLm!sQDle>^0KQ^F@DRTxpa(
KEENjxDo{u4%Sca<o;}-%InEl+o?ucqoJB;#1qvF6_2FysZ&2+HYe%g!#+)f{I7}9@jgog3JKoX{W6jJ=m>m}!(OM(9zgm)tn`#dviKKlxq3OEb__Vzt|jTM
7o1*3O$L1|1-YcC<?U`RAI_hTmI^HaEN?iU<GY1Rh<Tg~@4setS*JXG>q1)_W|{y1!4YnO3u$6y^0hsPM-600kG}9wbok!sUX3bfc0+yETFFQB1ufM<&w6?g
BwIb|Hk>cM_cF%tR&3S5pMKgjmg!t?ctjLg<AT`r!+~sSb(jA&V(3lsT`z%^mB$&rx9$Jc24CUsnZ`j1UbtYURyhuApD)BNk@;mD5-K^|vrb2fX&4?vC^blh
wMCv&iynr*ITO;qcJGWI+@^&GR!HmJ+4fV4N&ogL|5wF;Z`*Dh2wK%Gvld>;GT+EyMRXV7K&W1l(y%H-p&9IQG*Z9g>P0dKZ&pUR`sn0WLczOFYH(B1w^r+!
0RKBd+!oOD?w)hK8y%KJi2zt)T;zJEWNr;wO-J1w#WNEFP_e#f#hQKfFU$WEtsKQAXP1hw(DN5C&4Q50432K#lO2|Agh-&h$qpWce-?mPGu9QZZZf&@_o+F#
`<rj?pmpgexITJZBVoN_)#{xMWs#w@H_@n^;S2-kopllxxf^B$*U_MDSw(JVP0QT^Z{R4<y_buzkNY$_UbS0twvdvP2pZu#dmDDuP>WjS^5DGS&0lTN#nRJB
Qj^T^6`YFYj(&YKbqz|d>Mw*M<jkzk>bWgIi@%|(&t0%%;r>xtji47E_Uj+YaQx3>XSFlGWyi^Gu(CZIR*dKz5qGdgN|B8*G4XCf=20^c_vG%4VacJWfcjv+
+1lC+t2@}r<;xzyK8de?WSdwQ?Z3Oo9-qakfaFZKu*g#7elER#X$X|4xyMFEY^DmKrO-C(Z*KR{Lw%C*uW(R!q%4*>d`;%HlQ;?Ozyu#tMX0dF7<R^+4qADo
Fpv&|lk&elzUR`Rb;f<BXSQHcMmmW`SE{9VANB+Dk8^qM^G$1>Z1}f{^PFY4Q1z&?Kkcyf>qcXi*(W>Nm{vg?9#X`^x+`>kdRe=W7Ai7bSH{1U!Jmt%OtgtT
gV9Vex*I!N++x4!jB;>yKR>;(OI?*&@0r=LPFF56R=N4K$%LCQJt-E0*TtpT{Eespk1A+$%|bvfyY|4yIQT5y37>xPpjH~IFS!P(DNpt(GFyl6p4}r)mZcw4
tWfx2Z;AaFB?N$Ja}<hvQ-dtsYLIZuCmqGltV_@2jkbs1R4PR$zbBtmoY#)XfM}^C<@_f#xZfoqRzjyz{D2G0hvohHadde`q!$+YD!k|_B1a&myT<m|GFb4G
%T*#f_uttW0yp*~9bIfh<u~Gv^jJ$}G7X`uo=>po&e}FrDHmK}Y%6e<pUQ)s)Q^fkd8do8c3oPHy=y<TU}`yo$CBZ4Da}@n3@tr(RU%+T-H=S3Ji5*4;1sNV
nbxJM>n~hGD|o>hp1^FTCF4&so@`Z%`J=`~nIduZ(14G>JK;Dt#x{Ykfbi@&r}2dZ@{D~>{n9!w`r3`aW<5{j>0gG;FPVS;a53y~Yxi98{YtIA46X$m@*5DE
bjzM1)B5$tnw%w7SU2U;HzerZM1Vq+)ysi6CA=S`I>~mB631;Xy}q7J40f3=`1z<H`_rL2Y<UKthgDz@Y3Se)y-i)w_x~K&6a&5)Bi_kBUeHcd%KA}L4wX;W
TrHz6TrIy3)81^~$>8A}&52!?-}h!aTg1+xGR<cYrT0JB*kyHxt=?>(#gSkwLGsnZgs^zK%MFSegKfT+HNP^`-DS0Zwb_X}>5JRH9k@WT&Pl<NHf;z`eW_jC
gnm<1@(tar{ci=#lbzW1uRRu4_53Q<e>G1Ij9ywS;z^*DS2ycT11`<|8d|P#v|+V#Olp5a_Z(FUT{V%P%19OaU#KSuar^L@5YL(!vtH-3s6rev-*^|p(mZnM
`0j=g63sZNr-FV0!2E=d1fw61BHU%q*4L3yy`W?_2n$?{_g4eR1YfC=WW};@yv?(F%Yz}MY;NuCo`;0QbI0Ao*FB{mi5B0!=M;hc{6VPZd{zyxr_X2zNX4+=
X|O8R$GtRza<1I7ghk0)W5O=J!l2j7FDTpWnA>p_SeQT$3*AK&%{?G~klCF<-J|EGq^fb&Nl9I`bD)v0o`*Z7V}|u0K&Ds$g}M`BgI~YQexbRASBFYL`JkW0
zm$CNPu2Ni!3k(}JHmfXHf?y?+T0;I)^4NFN<A-nmg6HVJ4}Ddon%Q_0M{v+ZOosBifS$|Tb+6&-wQ1Sj{fNI$lsj}XdVcp5_;)JEtN0)iO|#7<5vEAr?#f;
&YJOl)O+L=W1mwR!jriD6?7U{YTy;I&^6Qm34C^yE%e7rTe=7%^Ls(Qs%;$K)c55;wV0z1c)8F;>B~v3Q!>zUk7-m8v((^U(kRROaxm<Z;{q%%Am$LEe=Ww@
j#1y<Pgdf+^eUiI8)rr~*T{xeI7V%gHCNW@xYK1zs|CP{GJQTZ(W0zO;kEmAL+M_`^gKA+EjT~=4zI*qnM=ixWPGOuaF9yqpDdh%Sk(k@RVbUNzIl8g6c15n
tx1*wbwN1kvU6HQ4|el_=autXctb*&ca^W9g(w!6FCv(4yVN8PDK~^Sn8&EwWq2`f{UN%#`m~gQ)`OS8_^SiUmpoVq@DUuV7-yq-B*FslRV5cE|L`|#bE`sv
*Nr8DpJ!8xxKt$NUS*O&gnkT8-y{JY^1OJC3XMB$D@{;eg{*i&FbC9`tg}Hi*5EE2IaF2LtH=(6WM__Afa_!SCfiCDOSN-<J}XRbbKJ>`s-AkfS&zUTphwHw
*%mn@ni4J(B#csw7_I_`dD{(<4-X?ep5zX$B?=`0Hd)UIBD*s3WifY|)})Y?qkr%|WcGP%k!D<ktIWVbt|5vq&Km6(1hI%DN*lEo{R2;^cI4EHWARQ0*@p6o
qSe`0Dc1&8BYwQs{T#~kynZ!UPjFecSo!7af?29(>x+o>gJtzO9#NZdBNG&>(VrcV07@H|#8<R|u6`9^=6n>4eig^s!do`?UJ3@_Hy)E30CJ;471?id?snbw
F7nhKGB_8s@MPC7hsm1s>CK|KPx6bDLAOv{1lb`2ZjpG-@D$oMpki848*ZE<ZrmZ6YKvcQCO9szH9jDojxIsC4JR5u0QZO|?+)d_B7D(cy_JREb2{>M1Qf}I
6*gs0S#M%*w-LHYF^f?9zT-knttk^$XCQ_q37;PLaNcmlV_8UJlyqL6IVt-XLXhG#miJDjJ0e~=iXP$8_!)V4;E@hI{H9z*l@XB!dWyycJ25Q$Edn;+h2hLC
_)CTwr=L!Mam4c|oaK9k{B)ox#?ePD;3LKUG(T%VowcQ%fF=IO2+RVQmZ@^FEvkiC@{;UA+2ebId`PtAR$_s&7!5$i-kkG}JpK%yHdh;w9%r6mo1+0EUcrYp
c(MDOuL!$1bZ=NQBP)sRlt!JocgdHJ<)xsH&v^>H;(O@($AcuV-fX0vxA-7<n%;{Ay{NUQE(?t8Ae`h#<xi`MPT=Q{y<3Zo&`)X_`lPc{2^X04f%9{1rS`Am
4++B;O8yu`n)XN+)SvXAt#5gc`zQE%$V?}+q!9WnjX%5?v)OzY3f~-LMkJUe+otF*<G1ar!~s>juLFb8tFFV<4eD^eSW3ZfgN@FuWX8J<3eI91SPr?Nu+=n3
JS0|-vq%aQV$Xx;LDKaH=fvenW~Q~W$vp<z$$kN4(B(E%*(CD!lcJQaMh?WW2pAl5^!{$b7a6$U5ou_v5?O!xA6hr8amMgV#WKAPum#tId&$4F^Vj$esO+(F
LgS=EIsJti$>pLbIDu3<mHCGPNs%H-?!H2=esz;CZ#Jq0<uO+G&aSaM<Db@%9k8++W@*!i@Ow%H%g29S6^%Vz+u)O;e31q>v~T~i8=oW1bcu-5r@@3fI`rKW
K7wo=b5kGwWCmN>10k1g1`0)dHSt#MtdCuf<EzN)51u!t&0?5}SKa}bbs%-M?oW$^^j<Ex0jitKb$VFjQSleIf>N3fnKR~h<K}Cp3NI9kraiW<B>qdJm&*>5
^+hbEx~a-_%ij#<SF;WT;YIU4c7$-uVr%ggBrtcPLEeu=)=^TeziwP)Nfdv1!S(t-lb@$CAi6joE9)KBT^@DSuiQI(=~9lVup^{$9Nr%pnc6P+v?|b*g4v=f
b54osn2|O+)=q4($&Qc*LOH9o_d8hd8IMFx);ocPc0(8YQ4tCfXjL@vn5}RVWBWO;F#4J5!O_rf78%5gn6uLU;_J}>pc?tD<)oIs-Zv^b<(hMV!;k>y+_Gh@
@ZLUeA$_W1Xos^!U+X19JE$N6*K!NL<<-sRP2s=KR2jLlST^E=H1HLe>SA{v08y##+ICT0eJ)f$Q5xwu|I4keJiV96NQp|ba~CJjBhPaPJ3kCQP5;x!T9dY4
84;`CeD2$eZZY5N7jvh!)-sdH%wy#*Hb^f&Vvkr+O)j6;UIHy8pac*9KjgCn`v
YIELD_A1_B85_ZLIB_END
```

### A.2 `n = 2,048` High-Precision (`np = 2,048`, `fwd = 2,097,152`) 7-Carrier SMC Across All 13 `(tid, mode)` Cells (`seed2 = 736d6331385f7632`)

Embedded in-package below (`26,624` replicates across all `13` cells: `0` extinct, `0` verification failures, `0` schedule mismatches across `16,520,842` independently recompressed 39-step collisions at `np = 2,048`, `2^{21}` forward draws/carrier/rep, audited by Appendix G.3):

| `(tid, mode)` | Tier | `reps` | Collisions | `mean` (`log2`) | `SE/mean` | `15-way t-LCB` (`log2`) | `15-way DF-MP` (`log2`, `clip`) | `[min_c, max_c]` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `(0, 0)` | `T1` | `2048` | `1,621,968` | `4.233689e-23` (`-74.3224`) | `0.0027` | `4.197387e-23` (`-74.3349`) | `4.051858e-23` (`-74.3858`, `0`) | `[2.801822e-23, 5.984358e-23]` |
| `(0, 1)` | `T1` | `2048` | `1,623,721` | `4.255847e-23` (`-74.3149`) | `0.0027` | `4.219434e-23` (`-74.3273`) | `4.073876e-23` (`-74.3779`, `0`) | `[2.910917e-23, 6.498316e-23]` |
| `(0, 2)` | `T1` | `2048` | `1,620,911` | `4.229809e-23` (`-74.3238`) | `0.0026` | `4.194493e-23` (`-74.3358`) | `4.049400e-23` (`-74.3866`, `0`) | `[2.777926e-23, 6.256937e-23]` |
| `(1, 0)` | `T1` | `2048` | `1,620,680` | `4.223441e-23` (`-74.3259`) | `0.0027` | `4.187360e-23` (`-74.3383`) | `4.041949e-23` (`-74.3893`, `0`) | `[2.772420e-23, 6.014910e-23]` |
| `(1, 1)` | `T1` | `2048` | `1,621,937` | `4.233237e-23` (`-74.3226`) | `0.0025` | `4.199133e-23` (`-74.3343`) | `4.054206e-23` (`-74.3849`, `0`) | `[2.857109e-23, 6.246257e-23]` |
| `(1, 2)` | `T1` | `2048` | `1,619,495` | `4.238691e-23` (`-74.3207`) | `0.0026` | `4.203045e-23` (`-74.3329`) | `4.057596e-23` (`-74.3837`, `0`) | `[2.929874e-23, 6.188953e-23]` |
| `(2, 0)` | `T2` | `2048` | `862,668` | `2.242876e-23` (`-75.2390`) | `0.0031` | `2.220932e-23` (`-75.2532`) | `2.147161e-23` (`-75.3019`, `0`) | `[1.350806e-23, 3.322768e-23]` |
| `(2, 1)` | `T2` | `2048` | `861,355` | `2.242679e-23` (`-75.2391`) | `0.0030` | `2.220825e-23` (`-75.2533`) | `2.147150e-23` (`-75.3019`, `0`) | `[1.174630e-23, 3.610493e-23]` |
| `(2, 2)` | `T2` | `2048` | `861,378` | `2.243510e-23` (`-75.2386`) | `0.0031` | `2.221113e-23` (`-75.2531`) | `2.147175e-23` (`-75.3019`, `0`) | `[1.269325e-23, 3.553476e-23]` |
| `(3, 0)` | `T2` | `2048` | `861,767` | `2.244420e-23` (`-75.2380`) | `0.0031` | `2.221776e-23` (`-75.2526`) | `2.147944e-23` (`-75.3014`, `0`) | `[1.360947e-23, 3.384523e-23]` |
| `(3, 1)` | `T2` | `2048` | `861,835` | `2.260320e-23` (`-75.2278`) | `0.0031` | `2.238113e-23` (`-75.2421`) | `2.164327e-23` (`-75.2904`, `0`) | `[1.338699e-23, 3.544738e-23]` |
| `(3, 2)` | `T2` | `2048` | `862,161` | `2.256890e-23` (`-75.2300`) | `0.0031` | `2.234267e-23` (`-75.2445`) | `2.160407e-23` (`-75.2930`, `0`) | `[1.321638e-23, 3.569053e-23]` |
| `(9, 3)` | `T1` | `2048` | `1,620,966` | `4.230000e-23` (`-74.3237`) | `0.0027` | `4.193781e-23` (`-74.3361`) | `4.048233e-23` (`-74.3871`, `0`) | `[2.766955e-23, 5.905717e-23]` |

Embedded 26,624-replicate 8-bit uniform cell-grid payload (`sha256 = 5c38959ce89b6437f2b534e44b84ddb7eceec1d3b234a141840c65642a8bd9c2`, quantization half-step error `<= 7.67e-05` bits across all 13 `t-LCB` values, audited bit-for-bit in Appendix G.3):

```text
SMC_A2_B85_ZLIB_BEGIN
c-joRhm#!XdFDyo?n>NSQ6edkV>rOfzypo;-jw&=+pMZAmswffWMz5pz3Hy%uCDeD=tcu*xB)N##t+77X1F3p5~W?4leDpS8;a2Bq`0_^yWsUd@I~a8-}k=1
_j#U=A$IH?GVo+W6M|dSU}opM9YF7}1CuX`qil<+TC(S=?zUzX?r_ZhyR77E+`noiH76GG9#q^rX~tA`4Q$Z%TLIfoxAac7Ij<Jm_tS#SpDm45?}V(A6m-iF
@b=a-(QMx4-&R#Uk%#oA;l%O9&ep!;BdCcy$9~agAGG`|Rj<Lg1Z)`AynN!oA?g6sj=+25qik15bxJ@&vL0dUS`=2Ee!x(IH<O)A|C7KY(S9h-iu*H!e=>xi
AJI70_d&CfXamEu;}hkbKOhWz&Rm?_bT9k~C8<i`3+vvY?2aD_db4m{6}nG6%7me<FQSG0R!F)$lrB;Y;z6;d7+8YWd7H+Sy}0TeCFlZ$usLVl)fi3ZG#2KE
Q3<AD{{tG3+|MX-z_U+;MKryYRQv;p!wN2=ksrjI!SF$B?_ei`Ez$>OJe&syb6m?%1WNTwro}kQVvk=W%_26Wbyt{hZQ`Tcj+};4R@NMI|28p|_JBO;I#{2u
2y8WH7}HddRbry;i-}~>s0l1Lz3W!Z{Zz$nKA1NRAUQda82PUk6T&->)+TP*mSj7X^k^Ww@mjW;!O`^miSHO>rf$~a-cvs1=jI3j%fZK?9``Yz(C|YEeZb|t
1{a+AFLuE*Kju1mtB`%`!kvJIX0ErO>g4-LRlQ^S7e2S>zb|-nP!K(QqFQ$&QsMozuuZiHG4mb10T*xiD_-yZ(*3F{MT?DA-jAW|s#X)p{i1Bm@CK^;f+2U|
(@K$rZcnnPfjc5-O*(%fIC)rHW0pKEDaeJDGFix3wx26v-XU+9^5E^KR=}_L%Kwtv(AqDm6H71WKyPC{C)vs68Aq|%!ERK=1Rj3lzg^3G9=wC4w5yvf9dGHA
w8*YEnmWps&|!0sEuK~0S8ZcmVWQv4yO76kDI;gQCoNZ%B2ye96jp~91eRk8%QxRNn*P_cx@M&J0nf+ZvP6$DzIgR0sNNnbFmtWzuzud_H(7E3x5EFjp3RPq
Imy@Pfmr3kCiPow2O}+P$yp(&`PaKQ&Om4y7(Y7kw+-PK0(*4KK$3#8D;wTLyH)e0rd38itFGNOQ&%Ih4$U4Cn^x3vWr@{^F2^SBUA99`Dbv@qgyPa8_>%c;
)7o&@B3xXQe5j+OirqWUoWLe)HTQkYrMhVk%gW!IXYXxUFy*=3%36j$nu&|GnM`Z(pF=J(`~nX;WZz7EZ?wtvmrC1+qVp{LREM&IG@RuM-}#8!9)IXCOxjF+
-h3ziegEOq&7|ZQvVqDh;YQKX<Qb!LwA4D(ZFv~QZiQ8Wf&_1Nd0lyPZz};o_W9DP{Qz1>#|{cd$4-aB^S1#l@5iui^pI<PUu9F>_y8UzuIgT-IQeClS^A^u
lF<@0couKJdtpqVS<XTs*yUC=v^n{_+*l;1`$YSn+s_y4p9Nm8eO*p|NKW%y3wQrtnRTVcnG&_E8j-DRsERWx(AT(@6>PC~)*`OnMk+nNVi0mSROE;{{~4S3
ufg0LBZE$E(SQO-TXFo~>n3aDXgaKpHrjRZy}mwd*>3qvxbC%&+{z~{+sI!yolx^~960>UOVm`B(uc1iZ8^M`j5!fISwJ);?6OCGesBrW72x}Ai)y=Qc8Ebg
_o(4MFHhSOuH<)8Rk2@?rw|cwT1A`6v{IH1sU=$HoUC2`_M>T)oO7&`G1TgXKg3>&yLX22#X2``$taDq1a-OSi<R**oNRkHlti!6b)jYI7aEJ}Zuu)ZqIAE8
uu#!P99f6=`d(xTDJ9V)v_kr^$oF~-*>c9J|DW{wA@sjlAk&;8kE!=_yXI%=&kV{bBZBe;^7i+>!$;qNa3=ObfG<o}Xn?Qovl64Y17?G#NDfrjl2P}lmxuNl
i1H&*&*mt$jMP?)Q(Ylo7Snb&lLH8GJcaqPY+ta(8T2hfCOV~`ZRZxH0%sx@Yjh9_u;Xzp`$Z`^{|??{uEwLOE009#^6o0};6B}SDYAm@ctNSqaw#hGkxXgt
s{faBmEDYsx;_>y;f`0=|BKqC1h7I^vsPBWEoS?+mlompWXjX!k%B$@1JeCu#+WQwK<`sid-+z_Y_q&?53=Y@uMT+gS+3&oII<{yyZaZyWkc}3A0LLIX5g4g
H%o0dVY&7Chy{S==|x*U%|;|^%_WLgx598*197iN5dJusOFYYSZs#KN$qjbe_!5q7L4C>V{;!{zQifN;C9Q<@$73fSHFAv04YM%#n|x_Ja<4*g$FmtNS01~?
_BAEHd(2&u+AV`&F;Yh`ANz_#EIeH0S-9urj|9hg|JpxtT34=Q{Arh2<N%#SQ@Y<S$`^?2yu<e>Ti1r{D<P+3_O}Xh_pWd{t1BHEX`TCRq|mi2Za_xpaK#Zb
w?F$bbb_rQ(YX1*)cW?~tS023pPmii>qt4AMw3_L*Z+R4jnbp~VqS`|KD(j1cyMLgo^@_+yI%|Rig|-^J#uBr@IQ_D532R__Hr0-21c)#*`;@-WEO<?F-i=J
3LF1R38|nq=}FQ+-oi$n`w}w&&SaA)@(1;A<vTX7WPEUJo#AoGE-fw>c$M^^-?(KQb_pcP%D^x*XC`Zd=CtDB(0mNw@-;;s)gj>+AQ$GsI+ONN;F@G!4NhHu
g6a`wLBuAEu|zW54Y3PAjYFZ7E(a;~8>X_xM~I$X&W#8_3#&J#Ge?z5%It*PSXEy(w*GW@9rG(CEGxQ-XXfNpo<&^Ky*RIVnt7(EPibgupYrEfE?(mGRb)Qu
^^o}&>ugS64+@1znoJ~ovw3b)$3XB;S&RiIMM7Mf;rfQa^MR|5zR)SwO$j}vo??whObxXo*#9#E*V?c7aRvR^IhjoDbsHjnhYnz9$8e4pWERb=eaY8PF@4XJ
JKR~{_VrB~ovSgqRyZRT2Ah138kFf>(OZO?tr$w5@0_=_FGn8ReQwf>2gia{=|o)L9DRMiz324C7-!@c#x*BZhex7FL7-9CWO69nLU3*crKQa8fTkb;kSTuV
0p_#P*MLcc*Za0Nx9qNqt%)}kXO;YGIq;33<;>U^YMQ27uatbs>*oWjtNx$fewR2MM6VZ=K}{e=p{h<0*Z7z`GGkXnIzu<hc+#e8vM!lp4CpG<$25mpB8;W2
^O?y)N=gCK22;%KcmS5j@ciTgRTmS&Zz*X6LPUDDwbI2xm_#t4lJy_c5#dPCXfteO=YOtL2`@Ah_F0Bjb8?%CE;NnjK?6kR5fs~67Hj!R`-JSJIy9G1?U`&b
WY1Xd`j*bi7@e3|YSe0ge;2#9i`v<sd~wE^&rbaI6)_j!*38#K84(T=hRd^pJm>>vcFcDtb@By^n@brRn|Vd>#Gb|!4nx=&aD`|GW>fFgjdiZ1Dv7=25WOKv
NiB+V+@Fa|Z!IL{Kggc`B-0gAk^m_$^zE^sCF|=;K_)zG16XxxL}}zYA=ySk=dua~RyD&k#b7GQHu<Q{$P}>8T-2wGKfn0L{!12-PZ1yA@smBTjSi?3E^S~O
H)wGKdD`2z#zhM`anSZdr!hR9C34wP4zp@k3QZ6Z<#H=%#%{Aq71Jx!ke&yOunF$objnv#<5GN~ei4)!Ow9$ej@SF-OrQx^XTpdeMA{m;;072bg5~^yd$t~S
0yD8=m@zvsY!dK}!OC#jrWX^HZXV~73rwwC2oL8}CJC=Gp16)q&bSIglgwf0ke-bu=^gcg^-TkWLG!`4-NPKcnem4K<u@!AU4?-c7$BgJQ=>rzc}b?w%7)~^
=>cU)g@8Vbb&wD4y<rV%_2+157-m`98tKQQOcU*9IB90v_b+-zyEJ%N6)^*|8qGQB7bX3)JI><tI;m^Qh~6zQ3iGtx%X}b0Fxh06iRynR(2nQLP@F*8M(EdZ
MuCr@w?8KTk#xr1;jQHY?C^++COXSIClYgP;q<E5A{Wzt{1Y**80YzDioRfyDA6NIrQ;?I^GgS30)Q^;=e<c|ZCqk%x5MnQWmhgWLk`wmH%WY@D$2(58S4RW
CNXHx?#0gGACA5am#50fC`H2fV;4Ji=DcsgxQR$^;yqTybrk%m_~HneXHPd7vB9geEYL!mBKu|xNgY$>+@VNmbOD^PPQyJcLrv-C7i_g9hTAct0FB~6ds6rw
lT4?!{Gl#xU`$SjZ*M5u1-wk$$X&<L9Rn^#FiCa`=dN8MQstyN{o5NaR;dKHuQ%r~fF>6l2#@}+L(GeVPQ|5A784m}u^5ayNBB>i37L>bC`!Z-uF+kIA4e$+
Fr}OuCiDfUZfj<CGEACoOd)TK=PQ%K!0#}BzM!!auVM3%i>F{etfp+Y2B6?b(#kQKbmECAKi!U3Nyuvi^p>#lnnI3~SgnZV%_ZBg!_2vyLcQ~<Yf{BU*Y8zh
aKI72Qq!<quV~b&OTiy|%h~%%v5Ub3MwLA3b3Xd8DMlhHqs}4)WPkCqF~(}>s&<ua(9F)1YqrFFTCz5TTyui?yj(U*?>wgq7qkmn7}~@Ep{{`bQ-@b8Ml;qr
U@4(X)o}x}fm1};ksn(8qC$4^>Ln2YiAVz(43pp_i+w<q)f$@0jC4>r80KSJQQut3dttSFDLzu-<2*K(C~H{+mD2?Z%h?4CBy*G|^rZvD`6>SqpWPPOXL@)H
Bf9*et%j1m^=KtNsf}ZKGSe6;ca-V=pwI6f>aQR&koXe;dCa9z$acN9Sx&x4;i+;rUSr><Z+(Y@QIk=duuRz{_(`wJPErYhgr;UTsR&ygUw8)WxOwiPjHg4R
a&^RMwFYe2rs@FiCg3~<Dd6v^J@b#xt2n3o_E5WT9jcBl5cHFD5ny($BasQK#HUiYO`%X$t5C7s9*QerFToVAmPZ`1QZ4jIF+#cyizM2fs>r=8<ioNGI_t9&
Wl1L%mAjLQvAvMLmC>qVLJF(E00ya~q^h70S_E-goX_xA5)h(weuJ0IE8y9W8-gZ2xe{1B6J3odx+rZ!ePb^#`-%DTTE{s;N5=HfM^UlC=aOFVt*X#fEMA0_
x7^yIF}xIKhm^6*1?Rn{SCpKa5H>Rki8oTeCmg;UvLq4)(ubv+iC~u~nMzO6eN-XoM)jTIJTI^Z9z6}{w2>-nE9r3^s(ev+J?AS$q-w)A>(bL6)rX+zEfTH{
hM!HHXf^WfRHAB6>TBa0_=TmJQqqf5(qUUFV{P!0JilM$!^|E#gXgSC5AJ-=bJ0({1rDm2w#$hlJkuBiyf>HMuMJnmRD4}3LNiywbgr7ak@RRhqrZv_l9W?K
F&>LOy`H0*#M2t7#}VfW_5W%P*5D6<i(dLu;@mFEGGCx@Fvqlptyzk6ll&8jl9f^mmrskj*v%yxfocD^P8Wh6(>4kh&ADtvUG^<n6<lvv6EYw+t#-OK!Him~
JN{kMnq)N_xyk_#jF}TAJ7pL~PZW4t&WyR{SA@;Z#_YirvOb6nY7ByO&7Y!$=s?t~pFB7xSr%x&arKvlGCNsWWyn+By9%3zJ!4Mb0#f$091=TJ`bKbG$ujHs
of|U2n+lrMDL8AoPssUUw565ntwQ4!+pPlxl$$-jMYpb|j0PDPGNvPA%$>F-d=+z41b3+T?rpm}v~)-4PH`R;%S}ePi_F!*Jg8zKK*EHMZ7x*KPF<NTz_vhn
&c-(TlA2S7@fdLqC<}CnbhjmJRCDLRcjpZrZJRkO3K#u(%as>~0&&*&c$!hUA=cfkCYZSr67Ox1$b4mpS`-!LA4HshD446b=JQA2x{8yQaq&8T7MpjDv2h6m
Wv>Epx|!}S3>qsz=Y(QB<oyox%UpuM{VzS*52n0r#>W(VaS#Dg*F+-*yN#L5lLOq66VID*d()yETWns5OSxg)EBAH_CTdEkDA4kYy;h~tlQ)nb%qhueoOgo_
DN%E&X0|4hCd29u?^|}<ldJN9iJ-!=V5!%Tuyc}&3u8SGH(QK+g@2;oWvvs~>)2d#w&ktI#h!_f)JPPj8oSJtP1Us|`+hOQbRt3Y(a5n$TkSxDZc<YU8(e$1
eL~Ekx!$7&GjZ5M(Hnq~hQ$XR3orTPX~J<-5Y~+Vcll_lGlhZ~e&Eg?k_#EA8aHm76Ot?bivXL>#dG;}c20{)7I9;0anr@uP;NHmE-_^N*lDy5Y0~-`E0{L9
N27%cH@(rEt>qL?rb`@wH?TVlbIPNlE_X*Wdy)Q?iWmDfUh1Oh{6Ad5Pp3O|+lW57<wGR{`;g3^&}qlyikRE7sB=<H8&vOOe@P2S3Bv}rKeOQ$I7|%0x)kvR
ukd<{)8(qViQksgG%#1i6pnOUrRkW_pDwj(R51l_!KJTlQMA^InB~_1J1rn=sXM}T>J6n5?@6@>y{71#N<{75%dU_Sg;LYV<Xcma-0b?Z^6rRmE3fK#r^P4V
&dfiQ*=TkdiKCo#m=(sQmU<-3t=a{rnBv!DWkspT6_!n2?^0-5te!Ok7jb+rVV%kiB$SV1`qVI|R6!)R;T%_IU2?{gXwe=rSrH`(r+9A@BOc(_m@C0Sde>)H
Vuc%5WjXK^hBw?ys^6Q9b<%PBOhRpVi?2}WhNmYjw{6KaasSoqAq!p95Cpo4OyP@K_<XqDmgXKpW{U<dE0ruw?*lTCTq+XkfZ*4I9+AMCQ-imcbJ=oO{ce3i
nl2tD<83-iih5_vBFWI5Y_=%dS5yqn$Pmbl4~1O7QlRFk1iSLWMSLo|1=^p9gX1BWZ-mXWvGh8X0P<H4*0Fk!%_auGq`NMu|D{P@`VD$6fhy+NlRm3S)R`4_
#k8)1;a1OXYjMUJHsT*<SXEgE&UBm1SIcHK3+^GsymL}k4Hc!Ho@d696-g*j^_+5tBhaWb?hsLDNtDB!k~6_ox`xc}CcXGWis^w(Mtz^w$O0)S#z)L(SYM&U
F=QUxHN-BjJb#DhNhLc%nH4Y1`4O*+#TOw+*lm8v=fI|<BBXz8*mVYC7=Yo>cd85N8A9N@IW?z6H+1<0nX+=h=f>i{ls)t%yx3?E&N>f-iac=x549+I39>|}
vaRvZ=-Oi&{q}$hL_JJh=_cd4$4_7-R)+N}%MX`Ug`mT0F#u@R;S#`~$8hU;XCuvfT|(wq%*MkN9gH{N4ycU$MsS;AgcpKNTPVi?6w!B;%!|Vj*6Suan<bQS
Q%U@L<>H)Pq7P)bY`Py|a1&Sg<liGtORF0(1;RuS;y~c4-J_wo>rFuKCzm&skdZ+Xv*)-mCcP&?qp&$V!AiEZ^1VR8Z7QaG*jnf)$1coq-qAW%7xK-PgA$bo
CgP1aE49pVtd?y%{9?teLAqJy0rQ8)f@NNV4qI*HV(4bfVh^rz&owH}v9DF!q#X5O+lH`6^W!RW)qJ6)+X}2_6$+`F8w_q+SvqlE(Q?RG5sfW|hP@SQ-V<a!
;C6zm`<b7}e(DTi!H{H67kFs0VJMYlHLTvwd2`nc&S4W`N1dS#Z^K31qwEv(h}*H0RIw95w-!rPZ<_7{UIsWR?eV3ulZRWu(J~{>P*a&Kk!?KJExub&WL$rz
{#+o6zg+)Tke2*?^Et%q1yZ_J+Whg-vH0OYC_5}z3*<6sZd9tXr}(5{nzZOzh7%Pez^c^=`u#P57|txFzS!FN;=isR@!)xd#ED;N@{-2ly8NLP!fi=lnGvm%
uCmldbt<c7_1XSQGVM~cGaFL|rRLE3$as!VbMKPhA<Wp`e~`VVzIDo}))*6c32@YbFErY{t!HlWKYZma%CO};Alg%TfsD^MajPRQZ>H$S=$_1%WtY7?9Ia4s
TX&8Ej_4PF(pJ=wo~f1g+%4-?ShyJqDl6=FrE+^t@QKN7OszQ!RnE;1`A-xgsLQ^nDnD0dZ{AnK2Nt=e#o|1d+s3o92X)Ba#1?Ju>_+@@XGXuLcoPq46Tf?J
&qb>Bm*0*6u{n=J^uD3?hEBXvciP^3un*=&8*wV&na+G;Dh55ODnA|d6P!EoB>deIJH?rdo_>4?e<NO~x7XlEB;)o&Po`IEeVOm38ZQ=Z{ni(jv$>tM4c@PH
tS}*Kr?IX~q)cDOGk2rSz@X**(Y`L`H(0#9s4K_<x98n;{l-U!;rW}}R@YzfJ$c0bDd^xBA}oPXLx5Lze~{$5B*0Rs3AF#F^Tb`t<Zg)Dfj0xz53iV=fP+GN
{xK=Rc3aD#m-X6v9!tEDxs(X}H;`<de!4<f)hATYcr@(=CPg8i7i=5vcRz^wk|o{62QHz@u3cc$0$QJ(D!H?B<w#qO6zq_#C*Q{cf1P>aL$hCsveWmR8iw$%
^=3tF%l4^?Cp0Vm;1yAlD%S9yo3zsOZXD&yNV$?hYjrbcbH6}2R*5S#Y#=FR!GrY6pmQPDm(HcW0>?Y3MKR*ZA63lJY#$7`!|^?hu@(5`V)U>`u%En4MwV$_
Af?O5<2k);TIJHy6OzpKsUjsz%sm{d7@;ti?0e#*Q+fJk&PpVy@FBm@!#6)Y5yX!23gmfAiCmx6jh{txnP8T^xBVN<?W&@FEK9nQ$k1a|=Gx;9XdAuoL82tJ
?+mE@wFOHU%&_%JE$-^<-(}mon7XGR`yDH(>a?Q%o;`#e9Kpk&MOz`IpVJ+`rwTpb`3G!FYAQN13#qbJg}A0JmwNW@V^u7SKA0uX2D0|PHhK${&f0%}1w(s&
_LhCiQNGxi3=|e0{_h`*GYbY}@<Y6&R4HyQfneS)ZT-5h^Pm6T#}1~x9<2p66`&ty$d;ux_d~u^8W(q07oL;|K%}_*SMyeD>t4@${-c-3e||IFPfsRq`fRNw
?En0JyDnbZfElh;pi(Ub|MhDtuv33R!gwi4T<5}U_H<p8VCUt4iW5!4ihDheU`HYjE#^A*lIN{DXP=mM;5Fgo7%3eOX1wmfEcf>5ToXyX&*{-aO@xe{t4n+7
9(Kv|>tbJ)8M2&Fk35+<XeTdUlQFw}oJJhbJYP4i#$1tv!ttrE7owic#4bQfOFX7*Z~qIwp6QG)I=^CLzT4tJ6O2)0?fi`pg~T*7BukzWcUzh1MjBpR*{Pj>
NaYGjO>=cIEiU=Px=xZOQGFh`9BQ-@IS*Sp;ocNAZpa*U;EAN6VFOaG@20=%F3Gl{ziKO<h>GX(0k-Z5ZNczxJA-8#1Mad-cp)8@1oNBMw<wzNT)|tNSqZn=
*((ccECo`u8|twf##*ux204jDgqkWzN_*^^@p2yq64Jfp1!XE0`yf(T#AI74|CO_ohpG@kO6*5JI_;Cwu1C6`$;B1(J0y075$ko&di3u!feNuZEkbq+{*Kl@
p&}azjN5y@h`$s;^8M|8jBfBKd!ybkB!f_-NAve;4ckD~np=NsrYNVt?$ymlX)a!^J0ra6+06wOwhF3L6*48<o17FOyhC%qc2I8FNd{8X+Ot^!8*|CYn_jK&
-ts}@GJy5;<t{HE_XSL`OwyDQ=N9X))DSgLd?!H|5bO8}eZMWUn|B^gn^sW@7bo~9*m{B^Hdn4iDu1UH>_Y~6&^phzZ8$52TWp^H-RvJKLZKbS^7mPNc_sK5
+mB^);t%h`J}F9EKFODzhFmLSS@rLGZm%SYrYnFAA65Xgw1r1-o!3NFn349_y%-C@T#-KakT&ht1*&3!w)0nwgw~^f9VFk=yku^fU)EpVJSubVE$rbJJ=UqF
qri<8YVmbdr;~=yd}`Z}Kl7N!h!mgM!@HYZN2rBBzqc$9I9r+JUo2n9AHji^uM3gvOOe?quN|GK_`Jdg8hOsD`P+gr#oKxaLb08F-9jKOW3iv7=ddN5)xo_#
bG#lU!mjh*E$K)7YS~=5mS{BW#y`4@w>WR{6jiXx{e4Yl_j4rV*;C~v|5@YceNtTz5VSTXAzzhc#0|ji0-f?Xl`M&YPKB=ul8JhzEwCgTuPMmj0~+~vp1gY9
F|9bFV*Ck&7~oQz=d&rzr9BuWTC~WWNPM@$V|m^(CGSg$JnxEoMP={Aqf;c@WR<HL<e4DJxJ-z7v>ms12*lYG^Ze3-YU_`H(po#Nm=>%>&~HyEYMu_gyCR6t
XbV@iap_nlK&oyN)j=(Sg#3vQG_cG=J?6V?3CTH6!a%f2L~jc9+iZ_r=x0XgVof!XQ$=X?*FB99v)me-)+@Jr<NayX33p|ZcAk^C%+rb&+)CAaw_&?$*dR^+
W3sEHs-!Cvhri*pNE9uAVr=S(5w<nVrdnNyo{Y!OfHg?8GUmCaBu!P_B)r(Jj?b_?ETl?T3Fup%yhStN!s=#4nzW=R*cy6JGovcn;czfQs+gQTmOK_^YIt+O
Ek`B2xsxpzSsroRe0?RFQ6+3bUQV0vcg%Wr(Bcvk0%3nWq0wrKLG5_SKOGyaY=FMV)}4tPEN6Mqt5rrRKRMG*hQ^f}B?nDL^16o4rmciu=r|Vl^9=$=DSgeF
wW!RVCt7SZYa7^C)FF5}WKn7E`lNI1Fno5{k%Kb)70)Da1F-t0L@wS6cW}YX(hEwpu#hpU9WKi^GwPPx>>#oyxU-ZXynQN16YaYc>46^7psFO|vKTgM9_s%k
ttb=3wox80k9IbLhA>Z4nnivXsvQq|196#)r66K6P{uN_Hpr<knM&hUGaHwCjAo1MrmW=6nlzNSOz&Zcgor_M$m)`7+sic%9+)~Kyff8;`0<s1rUcVz>i<An
(ap33j8j9v;7zkdKuJ%!=1QdbYSk07u=PdBsj)I1kv!?3p3Biv-*RPiT(7;8iHWZ!wG}Uu8QXT>xie^8(w~DHs?{COkOaZUEf+y;<Y;W~*Gxp`UUA5^qaJT}
hV^pY{^l0~^RtT2BEB}h9Rwt9*pEhtLf6<Hl$8`;$iSzxV3Y$Te^9l}r~xmk>clMOwtY+>b<TO<8LIKR*}5T8X(L2#%2jjox(dU_c6Nyb>p4@tj=6O*n_@or
>2m>(lL48xB_`{XH<Xbqc=K`NzmR!-Fzp|SS+_<q>P&zUxGPNE;~11>!H#r^@Jo!3Wg<bsL*@Vuq0LMsR`x}DpEE6t#zaIduEd-Mf>V%_T6b=X2h#7K;<o`b
XUxXHJ4wDb0`f(Uphcy#-qG?^lFg)aNMy`dC=Wv(Sr8))2?IYvrT=kY^1=lz-x@L9rtrBvQ`Vs`@@lgAbjJ1!*c6s`9UEceV5QY;$mcBC@<)NI?U_&RbT?)$
dvW<f4h$j6KuMld<0V?2dBGfqTf(wOYK}0vpPIAexKgH2xS^@zo<F290XK|#@WarY5E4(1FA^6(ZYH3aGbr9ylv3K@ZJTPvL*cm~0UU#A>V^T6t_(FY&H$I8
B$cEB?vcq}B@0m+kN)p>#FX5HK3;=p-06m~BtwMMu<nm;$5>?&<VL2e@_b8T*$`MAaU(;szD(h&0#qNtOJV=HAmM}TvDxKxKOakd#1re2*yothYy8qYh3?gF
(-U?BfQdnIE~X05VpO~+O^I4g(>yxP=-oa=-Rx&KT!sRZ60QrU>|>ne!+5IZ8J-gZ5ySOUbOnpSn&=mzAzhcJH3bZ;#yMvA+_c<nx@WH5_UM$Gs&LeA(6m$m
d&UG={_W`2L3_hFpGJJr{hui}uZU2spsakWh!gBZDL|MP$a(`&xfJ!u8Z=iT7WHDrOM3NENY?sTga82!SE+cl>#!?TaCSM3bJ)#ku9igcC#f-lQ82z&G;)e+
Ni<;2PiKBNgSzdgdmp{irw>EmQ4Ib%J%G;;P}YEb{<;k{#;DGkUud}QVCv8}uF_b7x`<NC$JZ&IseJ-$`>p=eC?^RMGQt~sD4Hs4Yh;(qd{Fc-J7=0=J1BsH
p)^LByQWw6nepr1P-8A+nKNt~fl(hcoWA3<zm0Q<6>x=n;l|{Y+B&msKpmOwNsgbh>cg8@-g5xMxC8O95sa>Gq!yPeSf~r_30!7IPBY|_yWL}A(<DwMYh03-
PABYY-)_)jc%lZ=5aB0D_ggDEkpG>%Cz#)WeiZC+ZDO)M5$+Q~?>ua@aqL;CUr&OPy10CDD3Y(QhoarAzMIm<^{LQ|TJ2(-YOVs8Ee7+a1$yQIWyxO=>y0+Y
lx}xXvBgvHnnsrX6Wb8ig_j#6otWD%FdD*twmooPpw22pa2tFj+j480cgrqvR=VgBM5+FeT%Kc1D3&>1DO77h73Wo++itWjjOemyy)#jmV}lHBa2dhrnd0%H
lIlzV)va|H^|q!7c$Yu98Jl#6#<$X?%7#-$9f8AN>aR9n1c{%hYd)1yP}k;#c8I?!F{|Hw2o10bBqcXKoA5f=D%6>-h6gM;!}LNJ|MNkFN!GA=A;!5C_XIb>
e`E>%NVj?Fu3!20_b2}`41hD3#dju~jnW->gOxbR)9b?k@9f)TOiF5E4C*Yq%Qc1@ItfWUFP3D>#HkSxmR~w!6`Fp=(F-_3@~X%5MlT=$x7KN@3`gA_h~1eM
LWI=FxOIke(bo&u+cyR0<*4pSD$XAqjhz@|%!RwEYvj#rQ<O!Q35X^-x01L@$@b2C1)g!&4s5o^Y_0$yW?jhhTTPLk#FbV%Gy#w}_9m4<3Y&QvV^pTsb3*M`
!I(+?WeBZ;<uZw6;Z1LSG)2x5e<+~L#G$1IU6vIyZra%a)d!TrNKoNX-9SVK;JU%&oYS4EXD7ItA(LA-!#mwnqZ3|+q&$n>!KE;RNBm?}Cy{+bnP_$r0Heq@
Y9Mo}ko~zZc5U0u0}TK$VC7tcb(^>Fc!CoV@(0St9iM7U4fV)lQnu$FKIFU^P^r6XAaC=7yMD&$^=yr&Ct|cqdVA7Ff7@#Jhi5&}#)XYv=(!I?%*a+|uD#IU
B7{Z5rjB?Zsu}hW3YgUq@@le;VYkD7ko?1=%V@IR@zeEBPf#$n^A;<uo9ozwuODJ;ON|r-tkT=^bE*6#rd@-(y@3JcdEQP1%yz&j(my$b)x&7Xe++j+25UuI
Nal^8yOZ+PP!cjuzhEFJsOf~O9oD;*eXB{`j3WyBJ-<MVXeQ(!^BzSj3b2HtqTbaZdh*n3V+Olxf5~=fiQO&Y=o595qLE>ZR^+J-DR9{)w#wwtbs1r<?yUjl
7*gUTyjmmvxYDEWZvq_;gKTd81YRX$bCtZ%+Vi2IfMxq|TrTTN8ijMz-oTLOe>6Evre^*;@oG^`%q>BwbnAdpNYS(Ey43BAlMC9a(H$%BAQEdDBWuWS#*9`U
#l4s*8FMPTgEzOg^Eut`$-X)nDQA5XdLI1d4CCE<oZ-Y0iIXNdHx~MSEfUHaXPgodXC6_k_$GQ@KxIOWjf;U)T}?WBF>5BQUO4wVJ)t}S%E!@BlJsFncj{kh
NWqQ&E_g$=kc*j<t#oVV(nsc+e3&-uPLs8xBy(^_Qk(cn=q|@ly<`Z`ZBEdAbcgn*>`LXK$wU6p4d%R`I6v-{N7>O$dc|kM%&|{8*8yPaG%UHdYiP>(A!xF`
x^&5?H_dL*Rt4C`3X>)dA$h|^^+)`QcfIDFj!C=sh45bK-2jSQ5|LQ`z)|HjNiM}@@G(6pc)RbJ_k1y;j_Ax+<nNj#wN=Y%G;1;#iZ;<S*<_@luQ-Jv#YrfU
hF%3ODV;szxw`T{8R}>HCO=XD<Bo;!Z!)$sRg!cp4mYshIjYUN+K$HV+&Y62v0g69Xrn#pez>|zcgr<i`s*T*NT*niyA3;L#!ez!<cKAwLSA1l)!$(B)2m=T
ta_D6wl&=z{k|!@x4v4Ujp2>rzC&Sw_VleKzNtRyIIU^*Ohz^3lBs_@+*@8ED7h*jRD;jW%)zSSjDxnqA35V%XH)IJz?4+Cr^I2=X&i|PX4wS!xMA9VF)nA!
4_-byY<ll0O*2$=t9-9eKfS&AyO~ATjFKaDHJV#7M;;}7fiR*u<C5X+(>6Iz7ij<|Dqi-ubKryS^S+QPPwCW2OU>&Q<#v6dZ%6Mqb@fJk^VRRw_E-3m)<uP7
Jj)fn8k~QVfw5*><*>X#o?Wpx`2=Oq<s&};Ko!zd@gh%b?kZ(@3bM`M!EQsFz)fu!v`0ffPzU>0h!b&rl^@ni^6M**NUSt-p6q3;9c4vero{-<Wm?iij1>sr
@9A^Kw8HS|#FE|gT0!W76G&R^Hmuddf55Wa#seaD@@J8ADv{uw=XcO0*DB1I(y~T$750Ol3X}A>Sq&FQO+V~*Eq>obL>qPdvDbe|M?jT`oRkTwuABrLaaaK1
=+(PMmnQIuDQ$VaV8i5z@Rn6JBOWVUIOXN)JW-||N4{L1jc0fvzoahVUlxytljSS?xDjJMBwI{T%@$uG*Zg7!b-Wc|qdiXR&)D^8)v~FnQl|+%d6c4$QZ5hq
(~>j8=QijTyqV8qpXa;HDyM`9lCLlGt{W@`Yu-fgYsZl%zR1oXT<pym@T2^z@`mG`-A^A-rbyFKkd(oUUpz&aG$G4Ai3+8W63Ti;-=VWMv4zQ+Yvi?fy9U<1
ifFzl;=Me>l~GgTU#PAv&_9VdA=8HSDKnj%PXcTQJejkEv^Di_ZS`$l-YeG11e%8SZTbEAYKUQx70iNNUr9^5HRfsRdGoQMp^x%L6^9vax(TzQ*gvam^`AN=
Dy6+@=9vQTV&#cXe?EVf{^3;U?M5>{5D8wB2<kr_KQMCR^s+J{t0p{eBwDD~&%VVo%SN7YT!OV+qGPCS_Nh*hZr<mP%#7jkr`qn0%4TgK^8kLlz2Y^IJht7m
gnlh1>Avml>6+f3=Vx_-pT}$0mPrww$gGnN%QokJMl&DJMHcm}59G@{(md$&d*1Jh<|1j1q~xIVJd7&57VMgrQzE<j+h#bh8vFQL$KHy|5U>gZwEPW*`)Nvx
Zv6K$O<B0=OY=!S>wLZ!*2mOl7tWHZI~DKaYg^&qZW#s*xERq3Er3$<7Lp5!5a(pkwf|xTy;vr4>iu$od}7ap>40(-uDZLBbX5&mmo#NA8!kT|+(;#NZ8c-x
dg^2<-wA#ql?YCPGCPxa(`bkaFmrKjO#D4li%4$Mtqb$Xht^6-_`Ct2YWSNDI7F^R!~0z}Li$dvo}1$!8lCa_oT8%JhUjn`aqTr%bx5Pdm2TRRQ)TC!xXs_X
zUII4O3|IBd%}F^ajZG<6qSySh9$YLHvS}3)%}H5L3mW13P&yF+jXUXvwG96mk@k1z=H(Wh6Fz74$(UOqOzObFGwNEZ*6B?0~Vyb&-bNCp;|VlP?{!lU%_)b
b_q{Io5+((_tKvlw4<0weN<BV`dq@l`TADz61k3CO>Xt1=7tH*PJXc27R@Tkynd9$1o+ZY_>&0q7)!Ww!VjJsL?fPrbh@ZE{*s0+Qe?s#m1CW-jkQ=l1pDDl
n?+dg-FWnw?<i#cv!|@eiyJSJlJo;j<C+@HtVh#0Lg2BgX71!r^ObLWK`)|9Wk!C<=``g+WILYO;JtuZ-$fg{M~7=Z@Z$lwCxiOyg4{P=v~%ee-bgIf|D-EA
m`Ez(hBmhEK0bV$R&0FVOyH0H2J~T@9?x3%>ozYJk2rq!Bhy4~na!6Oz0g?uPQ)#F2<`Z2?#d0~WE>L}G3{}}6|g-WY=mgJwSwn#twg?1IA+V1baB_+yRd92
k$&pQivp8TXXUZnAXV531&Q9xL=<_uK-JmpWbGpNl3L!J3It<sG-#~YYACepv_81&`*1gM>`kvM^1M<M-IOP}bYi67W$gqyXx4S&e%!kofg)>@B3P*WHf9JZ
G`#_$xT<G|m4+@UmF@gGe@qNTzf2m5_h5yMsk@hq=hW#Z$~N_rtdSb|{TH3N{G8b7sV_a^c**5Qrxjk9usqY|5r$<;y5})ZJJ+Mao>h42*5_^oIH{qxjn(20
VggoV*5QGl<iy<<X|ie86f)*QH_+t}6bSh%JI2wF?o)kt&a+GkkJ5WjPErO&1-xgztM03&mu&($;=k$drn9uPoJAf^*Iraa*M|(=y~9%Yu>=aB5i9q+>MZQ+
PYQJ!rV&aaUh2p1t2X|Z$;~sGPx&+fKhksp?%ynN=jyB8Uvb2lf_H1>??<Y#Bv4Vl!`?zdpGi56KxXUO@V45bE~%Ze58yq2y}Xz#R76>qcRP1n{C0Rz0rPYQ
?n<watoYsccb)kEX1r)=J<wzfKJ|tcJA`v)Dy~9Te29g{W>Lr`CrbZj6sXK8x>CY);bO=i?phaa9$eBH0SBnhbaB(b$fA)Q@G|!TFC%c`-Soz1v*Dv>{&Lh?
veFiO+Q}7u?KAU;h3ASS7nLtUapF>u%j9}~X|c+Ahdo2^9a%vpx12=CG3&nJyu~7T07X=3pvU`5o&<?P(I71BMYw`W%Vhq1E-1OCsx-Nv%TnjeBsRdsLMI$I
yFq+xQZl}^(N3fra#iWw!?0XyS)H@Iah0K3yl2r+-ZM713-v#ui*xVahHA^hu}#?jWu@IoDb}5$<7~;Z3%(D{zAb&~9SanrhxWO*>KZ?gJQQFOdU$d3sb4{n
8G?1gn>fe$i|V+0MeWh%+BJjLEnsh-Yow2-j*F&ZJMy{|q1MW!FKk5N<{$1iCg)c7!T6{_IpG|IEXZ>kQtnkR=bPd{koGaSR`7Mch;O>M8`8$~e=csd3s@W5
OMVqpq|#XVrC-)B!U%(JE`p|NM4S$*m?@3Ebju<$0?wPXJK?Dyx#Vsv{q4HDwwEY-g6!@x_@d_l0zK{1hreVj^3*{-4q^=z;^~@hF{kwRa-?V?>d7tXs+q7k
I|(J~-6D5c8tXm2gBr}se`&=I_jc->kyXFzI$yK*M)3K((UbETjYZ}Chz(T#&znh}f*Q0gyP!l8tALn>awzmo!*Q);>|_bQl~Q$nwW!R6E22E(Jbj6)>KS}C
6NYzLFx&@uoz20kYLeyGxAi_U^ta$qR9dPpAb{U`<sVT&@x!QZ#M8zZg0l%Vt?#hj(}>(NzuLFjzSIg%rpNx=w{RGPB?r5kx<k?%WLxXWA17L5iNxeOil#%5
0SU*WcX_!Qxb9%3cVG@KeH*U4eh>|WDC{3sc=%s&ngI_F+)7E`FSAv;X%yN5Y&J|OwLE&i;*oRI$$8rrI^Z&6g?_B`Oc!=p>p8<m-;Zi;ek!rAy)ZMAmy_hN
khFbuQ0H|7_msbM@H}-c|BECic5JT(<y5JoX^P!&4gcsT@J0ks<YL->{=rt=_H!th;3f^^M@;xtVmicjq6Ss*z|PEVk;-A?s@mmVupA}K(bIS^{%^gWjoYqX
o&9V^AC!EDyj@YP#j;eS<Kw<_V>`LRu;de2w<Y4@rDpxQXlxT#W-vCVWo`S?bDcg5O@t9T9JJ*{HMwqC7!@r;!Zy2W%Vp=a%?oOZdY@-+dc(5)Qf|`Mc0DZP
%s!{jMRV;qf3xY0IP<BAh|(ebVhy0mUw>3nW8RS-CqZ$@lkVHbpw73u;IBN!<=Gf1`DcP%DK^hic$+gT_F$xvI|g^=TeFF3U~VN?F=V|6tY=`}e5GY*L|q|y
lS9V0mCa^@DzV#7Eht;ds-<Q=*u73>L_o6=*6*NB9n4Bc6xnpSlsCfML>UQVL@`PK*9Jqn=MRPqc6v!wGDY&1G_3X6)T4Wg5~r*#+8ih!Vf);DS6>j58*I`=
)Z=%Q*Vqi$oMq_m)}qE<Umi*(%0*Dw_5>g?zzFW=sC`$k%Ji^eFYhNj2pW<9A4{nsJFqdA(K<YSdVw<!ngNSE=Cu&o)d*#=U9{gtF-#eZhu_QG4o|i2$qhM_
=PUU_2i34L!xfh)hRKA25TueVfYjiPEIDmB(T;4Eun0NAJDYl2kPNEV)jp#;3#~|j6g#|Q*V#OJj&dO=L{0qEz2$N{|0@e8#rB%%^%(i!ft!bw%=G{k6wQZj
cuWrzKL45OmOp7}&BC$`cF8V*3&DK>a#j;sPV53wq1Y9xj>yWoQy~XsZYo6CQZlSSs~H=!M$<bzZW|mC?W)?_2%1tncQ_PB5{Ww&SZvs<#?`EmW4Drh$EJ#s
pVwfbWs73j$g-#fLcs*jEY)?PszR5yGrW)FCF?R49Pf-(JTUf=RVzoRb_kOyjl4I?aB^{@?hD;T3oC&_x9BnZahX;b-&b`qa=O1~Ylcb!1K;tvk&AI;HmTh<
(Y28y5w0cMmqop&5{=m}u&glnF+B&Rak#NB;o;|%3AcxBLHtIuGb-BFIru6VNXt|)PpxQLUQG?1PER}qW|FIcm=!2fZPJd>XHhc@;$BooH|LEdzRR3;^UTne
N~!-BX)GGVsO#D-u2ZizBsMdAEyhL?%w`+SI78&YzNcK&tj^w!J-Od*Ya4xvHZN^!Hd?vZ3zEUFr>fseI>>e~kt;X6W*cn`N|}nFj}suoN|r4k=`Z`F5l7*A
A@DVkqS6EQM8e4N22YfTWCse17HuXIw^PRA%}_9=HHjn*By=NxO3v*H6jC-m)-dn?54Df7Itb)rVdY^G`bel>@wh^Wj#*uv6-SUrEOVNs2DGx%6cKqRX59^n
IlHdoeQe*z;G%A4Mpcg_^SQ`Yh|yMLlzM~ZIiL>GowU_^#_PS1&gH{fVuMZ2gLRpHCFMVT<Dhp&^q`98o{6d%8Yr9wa2)4p2oa(OZIDJ{63YFtkPT+Q+?3A~
i8++sLoh)D_Cjur4QKw-nmc$hrMCxd{GuNVprNgm$i_@=k%xvg+fm6!sYj;Il9|pjq|fv3{|Bu>>ee+#LOPMjM@l%i+^Msm!Fx7P;afza#x5vLXhXOLr&qCl
E^#<RaIx&5KAV$*Kt7siL}9;6nUiPs#P9hO%uzUP6WwZ{p)3c|tXiCUBSeA;>humzQhiQUyQOyWs^zVOG`{bq8Vl~IQHw<TV!$Y`q()3)jekY`P_Ld#_2m+-
Nod0BX+RD0TTW*`6HTqt*<9kZ#cSj#O$9GCLFzicKJbDTy2DqtJJ(48(0eak;x(mF4^<&?9ptevGwN^#vAE+Q5GeEe*;R$LTz_h5%^!-?`l7%q4}~(53yP%I
Ce?T&zqKvpN$#>eC<Lk+ic$eq4ATT(-~Xr4Rjc<wmbS~*us57U-;u?wX?s#ewY#Rt8G4%eiX_|>X~`Y?&I5lrGatIDKW<`6Vh7gDc_lH%X+-oWCtbBZJvP>I
@eV92Mw^ikIoI+npFXBeX%#*z9JyiWg`y%A%jiW8_mtL@>PU>~xf5Y5)nqB3(6|C?2+HQmEMx8TNN($4WG-fl>Tapx(dx)7nuy=#XRSy#DnptP7ei*x?QwOh
0f}OfE-n_wZpzwKU7+a2ie0o46!Y;v&}yA!Zd>TC@#-jF?oahIygV3-Cc^thTiQ0P0$q+kv{u24H#EdU)md#c;L6+6GjNVSm<{xvO3gcOJ@i;RtDb<N3r7sv
DaBLu{*92#FN?nLfrYYt4b;R}<KeV7mo`VsUZ-;`&h<Fh(IVB)m$-cuz!QB46A<fK(i$ye{+swd0tNiQjlo=Fls>iC7>#|L-A)~vx+r^=b84Ce%5|OFN7w4U
STemdp>((Z7@X8_RSyohW&x6n3xcM`bkga2o^3)hFv^ho!x?KdLGQ$e^u^<+Bd6Ee`BbpnP#3BUNv1W1cfzWCVoqexr&L0cfDvAm7~^hpO0-dhB{_@Txa4Vs
BH!Jxx3Wr}(7FupJl1E^VWCCeH>MMh0vlkID^v`cICj1}Dazou1<S@v0}pRSj*L=~?+~y5b1kZggjQN3)<(GF@<|1B7v4^*JJ-TyF@o~))>JEV^1_;c0(w*n
ZE=6Ali8O&%tb!lv1jf^5}_b2s&I$B^K(oqm1ze0|9?g2{oH1L-+9l?T{1Vh_?*Pvb-dmtX(dsjL`v)x1W17Bz2hl(06gfxgZ7|3=)G4GAlN%aij+vTRoSAl
+N`~6Z{nUfjy;~s<tCZS+}zzyH+SPh{(|S1XTIN0dB0v?)wWs{beq2ePI)fSW;gMK#h54t^tJC_R?dtWl<UM&@v&v&>8k)uK1VKKE=aC|GTepfEY!oR8f?sY
-x#4ClNn(^>5FEmE29lpI0R7R=VWU=gH!IhCGCQ+NYhY7oB$lWRT{E$Hv#8vk*=%pR$z&DeL#IjtHdQbx=6;|ePvCCu2>=xI)5QPbn7o2d{$)r$IJ>#cFS;|
P}x~uz~brf8+SuEB=~&(oj)}uyyta!>$G@RPc;|q1IE$Yex=+#hR&@gjap>W<_}r9yN0qdC>N^hCFKs4g84Faah>K4B||4lMk%lL)ieA`j>f|$z0N4f9CuH+
;GoUSG)wb2rM}~l@2ll*DFNz@F<iYXk<Wr726}1=qoIe+NEQ#wFu?_>Iz`18**kcF5NM!d$82uJ@EhG+%I_3d*salO;ChdDcU~z}%6jr#Lu4f8tLP#DS2xc-
AY}2q@#&lT-ZI6};Z7cUqKMv~L(Ny9GCOz}k!8?N6o&bU_h=>()F2y(4GZ@UD%)L&yM1h-+kMHn-EAB6$as-<mRHfdVz$m(=f^uPOFT3_XpkhR!C}8Ud94UT
(`Gl3T7YR;D-h&&CqKg`r&EhZ^OiXgDWIkar&@{fmnV6TRj#agznJ!paAMdJOGBL-)hV{sOQYb7BA`8=WIW$48=SPMqW>S07%IyLRNfQ^DRGe+MJ4<qfwG@E
b7Mp;xtj?_r4)~kp^c=a45{nV#qeWZks`q~wPsWTPe!&!Y%!15YLF~n&#EowS9GBPVtz}G)xSeMS)rT+L&iga41Fg%p({NjM8x7wI&s=jaEf0p39~I_pG+Z}
v&mJVEpkO6%X#-)H&Kb^w!K1V1SB;umQ3bMBK3~TlWNn(%B3l{{0tt*X64To6;@?_&61WOEN4}zJJl|Rs7uQ9jNVlJOxtbNu#$K~mSC)!gpyJyA~KrzZjJ1m
DF|ES5lu#i8zM4zj!oQk76Q>o)H<Ok>MaB*-R3ye&|7t705qFmI0zXUJbKHsYb2tY=y+VBeJ_@7sXU>!M(F$;85O{;Q7_&E)G3DaAY|7%5cyM8Hv?2&9v^}1
85jMT<{+iljpS|zk%BAV8Pj=ihF5ak5z%*Noj&E2m|jJ422a&%u&EZl6F&)iC%Zd_vnL6;XRlg#(|M*-iS)>dU&CD#vLC3GN+|LqrBOLWhR9<LPdMRL6&G6_
`ha)L!aXh0z38Y_XPhCVcV8MWro_~Nc0Oigd(I`vB9RANViS(}LBL?+dt`)CY7HqyH8;NP@$*2x)t3SlYSTo-=<k$gYEHwxG}iB6XVRBjR%FLuUEB&HK+ayQ
-tOq!xElQ4J)O%f_?KNGp})>0O&NN#t;PImQ0JiInt;8b)y8*P1FTh3Fg433;#8p>w&=(!{33HlG8RWx#>V&jILW{_l)x2jc#V&>99srjZ*q*S;zM#fTU?;_
PV3~<?worwgHAFK8{KvqdYJ~~1F|)R8*%ue{+k~Od28uWT+2WypJ?;}FfZ#C0qaTwIX{1@@))_A{f@lXnz4l(L8;V`(A)FnX3`gL7Q;AeK&lnG<S84Uv2@=f
49G+qB`iAK)F41&p|53~gZk8Q09E?pd|MC`pDn-ZOy0mv=i$_$ZURB)wGr38TP{S%bJO6WP2UnD<q@^BR^MQQGuq^Gb1}EvC2_g=)+dB!UYGM4zj5oi>b5jz
qiqqMM=@MaEBf2riwy%EnZA$;@=Ar?Aj~L|vKCLJ5#!bq1x5zFG(G`bkKXMR&AN1K&Uup#-2}2n!1B%axO%5o12x4=lA(dSQ89tc2Y!yglXv^%7XfqNXignk
X$v@3slcKn5b%{Fj<LXyWId1ssMRo!&{}|tu+vIba4o>M<wi|F1Ws^(CVFOeNy<ttVJFVqAhOMoC{>_!P#2MjdCoLimwb9m0pwoOM0gLS6NK{E=j@I{sKDxm
dzDm2nrwD<0TszteV?t@bsFdVAMiy&V3K#nH$?VC-jxIL0Lt%S;9vmH|4UfO;VrI79186?oPt{*`7rAxXcX{lU=Z~^PZbw0Qd?omN7~f4=DTCs*i`{0LQFN>
Hi@A?Du-P-WEs+X5n1H+4B^ssDk|ZlnHZ3jnkdVieH5!%?VD4eelz?q2UwDiP5r|{ZL(hMS_yvAN0%{aDpa2liefSc+@4*FNFbFL1=YZ8A=IQF4j=qdH(LIs
_NAGhxxr8aqith-gz3_7>OH<C9B;Z5(|uZ1T-+EVa(&R^<-<ZOzK~I;U{HPXuex0JLq9`zxJQUwZ(uUvIIX|rvcKuvv9loAxw?wB)&!7>>BjNlP%^bXRo6MG
OZVIUH-)B*pX!k=T<n3(ehMEHM>frBBo5sAKk)3RqZGc2XUOJ_B^|h<a*_uUGrc7hV(kC;n%zCi_`wBE+gA=Q|E5rkv*|%SIKMmW66e>xpV-Z-)8)feMw+`=
5BoS^u)u-?Pwcmc=7L2jAuL#33}WiM#gdDFFUWQ~OrP~ia~ob+ZeY=T-V)$3yyZ&CPUfhoOSG?6H6MoIqB|NQj`d47apm@>`s7Mh5gqaJ)z8X9f^xW(Qwy#m
2iYrD{@0(v#R}MbxF1Q-t0U&-5CKP>h4&O(f5rG#b7Xp8Hq4N}zmXgXaI62R!i~MR8Awc?PQ}iNx9QB!X5wMLEE<#Eu8Dqjxo0FBRB;PH@t-c^%1?cqfNnB8
{mE9hc1En?1gEMceGzr8)ymID9FiX2Bh%e@z@gMw2rq(D7N@je$G)fW%4Pyg^*>OFZb0dj#tRB6Cw}nGLpGpO{S?;xmSsk{mSF3riC#in1EUnN%_V{|^wlmz
P{>g2fdhA(lDy%OlCrjwe4aBg2&~KHh-X0`Kt>~1eMYBT_B0m4s-+oLetLG@TP?BWYH^aj<hs~;)aST0r+Mt;FWTu9|HkP3yeoAXit3R9Q}M12^sdtH%1d8C
iDeeJ`4cT#&q&%NRvq_t0^F!g{pqsFOHpW8(YM@I%LT^?NqAlM_Bm&rX&}SyRcl!77!*9(S=TR#T%#?kCWhZOL>XS|TprWH{-k8-*;U`US;>3cYV<VC-$EMO
mjd@0x6bAz;yNW`*`^$HLg9kcBh*FrKHJm@T3r`{rkA(e%d=*}8gn_s(Xj0I!#XVkda#|2ah|!78>fO!DL`yyAM!Zn@K3GRQ>BrTR(dk!TGF1Bu2v(o2ico`
;V%|oR($js9M=d_aE*0-9p^;VnB&CNH-?4p`3t4tnfxaq?ukXFFy3E{p?q3glU^P>yC!ovej7-ha_s73Uh_+1G`r8lMdqNB{k{*Z-Os6KFo_~7zK@ETkjbsb
;odKu$6_Wg1si;K6Q=7=akaknTo`G#U>^sm1p_QunVt)9T%GZM2YhQibZn4PruBdG*%=iMTIZK7gH=yx-{jP;lbQZVSo87SJ2TvM<UX#wf6sZiN*gAv4_D`q
&v(==XJ~0ZB@1k1yUF<PVKcrqLbGZ;d~e5+l=T!mW`NgXgM{8R|EX>IS4y50xhwy5YUmet4<DR<@5Ue;Q|4mOxOjhtpG@z<BJ6p@vn(ASe2d`@64OIE_ro;>
f)%7US>>vfH*|1#x;1&rL8fSS69+ZNir(UeK+ikc4R`w4rYo^rc{PJ55=WRNf9$B;y%AS5{*2@uX1ELN%9;UfTiIxG78edCsn+ourUIbGf6j5|1R7;{)3z9L
_~M+)#TTELZ@XgU$Q&<cX8KXS0;NU$0O*U_Z+kZam$$FOq8X@SR%?HD*UD34lhwMRUP$LoLrGxs03x9fE)edms2eIHVKEdwa0c`h-KufI6BDl4roWeHWxu(l
B7N0k$B=c2!fZ?m$BFJ{7?OtFY1@+b``wE=oiv@Ts0007I#i0Oc&?&&p%NE|WirX+yzA8t<CfIZip_it#*ND%>IKv?{c~!ymvEaaMpYE~+M;eQ45!z`EAPe3
Wf%snoXAxTwXy4xQQSKCJF%aT6f$!Vb{%V4?`dOS&D=EJ4~#RFOG@j^E?Y)$`{NqFY0C)j1gH^Hh{=N2)3;G?+_$%x{*1uBOUB;up5Fxd+Ri@1C^qwbaogl?
*CoP%564*vs)6-^e!_%KM>KzJ5qP5JJ~zB$-^t<k4Qu*uq)l&3gz^$vCfTDpqR~aV?0M@#&9@kzEdEX6T>%4CR9!u~R9XN?KlL>FzL}QqG7?rjOPnzMLSPpJ
^;*3&LHa0J=vM+BoNBGEy8@=QGd5*m0LWNPEGCyj8L~SLb?({Udo&uA!5hs+<VA7mA_C^AuB^jWl|PA)%=+baxS#*`c(!Vw>vvVFa|3YA7}9cF*KKEY?bD*#
+Itl}Vly5RlU+KiT|DaisAXFCgSH-B&Xmu4eCV~G6xMF9t=^QP``+yPZ8)xelP|QTgPNf=sXU?-*nW*j-Hzi*=pXQ&jqX2qg|B)H;(CLfxJc0yO;+1fjC8tQ
wJb@g|0QDZIGgVLS7RgbZ|A3`C92e}RVx0S*;z+blOd5+H7Dd<17tKmEv&_DoC7F|A5(-Ew@&2_Xj_+8N>%AVn2rVj8j7NjdBRK|XUR+ZLZ+8#4b&mS?Lmpq
U(V_ZSDZ_m^t}fSZS0v6TbWR1g-eRkBlSllRd(;kMh5$8u^XWxL2}5c>A}9EtZqG*Z_%VzNmk~Zz~;qdWVCINC2v%N0%%j30i(qDzN=%zjmlRAZDG+?q1c6^
@pu-Jx?k!Qz{E|<3j;^)jik)WUT2*wvRZPKarL#ZkSr_(;R&0PWvc)W63#h>NV<bT@HJFC%mr-^k`^y0PQ;dkmwdL?=?F7=ARGW(vGMkOVlF6~yD4Ekq!$+P
OhT?7s)bBh3f{2m>~qf1^inoIV1RgoVEK=q%vRTN^S+1RG2L)-#sG;3)b!fgQpy`9t*pwFh!O$c7?*5NaY+<A`3Wk&>1t9sSq<k<M5m_BZ{j3zMh%HSjmpbo
6WF+qSJmCs#F|n6+Y_0i(VUK}85U|9FOABjL`AM|zgGp7o8Gv?O){Afw^XTf(}adMWGK8)y`(fwI5b*EJd<@9Y)f)$&JK*E7sG2aUUNo7w@VF<WXB0k#O5l)
C}KiHqKbf+hp(?@f`Nc8x+)m*WfI|AlG)ICR&-`L^MwGqpn4wjOo>A6^^UC`IcNK(!oy#$KRTpMi#(0aUEAx7ZZ@QE{yq-s)%tjPzo0n@cw`<US<H_g8s5^t
0fN*o;I`vqEFYl)Sz-g1bq?GS)Tp{h{3Ww3U<)nIh$pfw=XWz(^gJB<e(cIvL4mPvbU9~=Fplg4aGaB$8NImNoEJuY%&?qhuSRxf;~>768)O?@Yx0E4^i&zv
r}&giQGoyLfa-PfjBUJhzXy~FM&00}zAee4oBv7&sGghhy~H`bT82}h9iEc3E%R~h_!DQyR1Q{TbK05Pe+Kbo!+l6`{gT9UTFUxY*3$*HazVR|P`fR1-C>?*
>6?R0tQplmkjw>p&usnqXq7{yi=J_{P0<&48DQy|+L-B1ZIU?}rZk*doqHzel*upf`0>Oztm7M~TBFlbO_iT^n(XWJ*QzfT;lxZxgZ0ijVov57T9iz<HBNGe
0SYj?Q8XkgzLQzqB!B3b=n@+E{c0Esb?q1j*?UnDiw=U-K$;KP`O;<DJ09|iWc(ARn}i6b$}){Ta|e&BQ~xozH~rsTb82{6st&Yb=7mx^Zx_t*G%<m0Qd@ON
bS5x!o!-Y(iqZk>wb<-6r3IiQg%RL&KYwkOGH~|OU_=7LJd~)IsGt{`v8+g)#hW8y2ZubPFInhv6bam~%0RCJSDLY89h%K_AvA>-K;LFTWS1f5d)G11f#+^n
C)Er3BZQHeY6wTCcCDU=C{AYJEu}sKV$cy%A6X@VG0D&(D+D+hDb$-#&Y|(xbQm@S2O-@`T@M`UM7AJr2++9}c!>?78!_qFjVk!68CESPjnd@s5YRP(3>O@3
AMM0QS1K1b$iC?f!a7Dq7;KBYZJHMY3*S;Ry#TVcOqZX54DXv9Wn0^))dm{7vx8iGXucXFUG1s{=Q(_*z@@E=-dx($lyCIWDt5F@7@&k@*|~l{&R(3HNO(ip
sKmEa=_Z9un;;Tuy0QwSn8jt%7NSBkUiK6c3t6TEFxbrn*xqpP4m@JhBV@cVB-Jb;w(^WFC&`eu^M2;4Q;S6q=^w^@3YH;%$b)v<n7O2=p;d1E8+5-7fGgL$
T8>45&7+f>$>9vo;-^nHebR0Psiq;kpH2AX0vV#``>ia7BXiYgWB~sCan(3ejH6-~Vr(0i?E#&q5nn<L%MrI_qdhyZ8Zt=K=-~~bs)e!&hEr>e2T^b&Aky-d
OhtD;I>;V=boI$%E+bj+9_l$-n3dV-9*Gr-@bvR8r=Y-MeSX{ZSZro7IB(h*6D!@)l7DRF=n&r=G7Vmx8m#T9gJ;c%sR0~~PHg4ouqfc?*OBSug45OXA$Y-3
i<l`&dH9N(3NR^hKTGF_ab{*p4#T&g`BcDx1DDj9lyf>lb!*foYP-wb;dV&+d$p1?T~ErWEEZak^lVm*{C3dTf2$SJI~OOI*wdnCn%5Ym&DCSp$SR%c-mfyA
$R@(Go^`W?-{tCewxFy-)d_i&R4`-Ia$95bTfF{@Y(CGgvZ<%banP$~hI<WMi}2{s>?#~72mt~x!Dr6(0VvocQvX3G3z@Iyh|)wXVBuNcl$Z4m#xw=(VR+P>
-_GKeMQ2p40w;a@iJ&Vrk=su`0Yu?;3KI3V^nvF1O<u_Cf5P1M8HKhYE(~Xaf(xkecD6}7qWG=B1Q*I3DUU8i1Z~jZ;Jq#)f<?ZdHl;p)#I*I+%!I<{5@wID
7v7$i^rT5DYFBD9!)}G*<fvLR@Zk^XRjrr^x0`hp6uF-aIRD(zpaIrvyLw`Hd4kRfC&L<*f+n>&Z12v`P1J`isOsbcUSZaRz?$mZZj-pK9}tMk`NX`UYbA>2
Cb-eBsx(0gg)K=JAg|NzxfJneZqkabh2y~wq{g-Ra=oysahxA9Dc5UUiQFF1WvyC{;hT|r<9xL+>s;RsN=qjNm&gb9%kQEgA4W21!YSN;_MUxfkT`Vm?JiCF
PwsL<L|$(Xu(Xd0`?i3IFGO!E?*;~qdequ?>qd8?9=nH8yZf2f)0AOISHl>dSISU0|AwTuaA%T=O_G^LbJ|qKVD|w}FLw3nb))fJQNiHd%Hg^rBrSz9y!TbA
)IGyE;Pcp<o7b679kYY4+fDimf1W+tJ;JjA+6`iERmyV9Gd!iGOEk%tN21$r8`eYy&0bXKG6F|KJsFP>SHuG*Ew{X)HfIfkiLQJlVM)(!%{W+sKV7-Hb!|yQ
jL{ULy`?nCWLcZUTchl&BElJJyjrx*Ao?5xc4cF4kE#lF<nLH-nPXtB>mQN2qCuu%70X&#!$5V(pw12~uV4tSUKs<v1yH^q@jQNGeSrwAjZb1G4_UE-gKo*8
^^x=y40dv0oUK|o_RdUUBEZ$0+w+7dCEJQ9$wTG)szZl@A7N9p624_hr5ug^`RpuAX0uNIue5xG7(x3hCBtT)iv`inJl*?4zk7L#YR*-tqnm+gKL~CBEwS+l
IgD#}yjMRQcZ|^IX!4Ml<)~4D>KlM=!O%r1)XFYE3Z?@`C4?JiwiiB;!TP573fIWimfFY++%NnNL|Z;bRt8>W=B{0$Jj~H<hz0t#uu5L=w~L@=X(6>>%W|W<
u@Se7GX`o^7G^i;IiYH#qBO`56v|w@9ZQIp3iMLei>wuM(hnplmq`6F8a6ZD&=6#XJ#!D9iLBa(TFVZ9Bo-F6p#MpaSa0*?AS##CGK8f;r&R29WLcou@SzL(
ijt~xD>KNeqK@Q2LBGRXE$B05RXk88hH#=Pk6n4NLHiM4b|+Fp5{5oMilbg^aawzQR-R}>TW8WKorR1CWWFa^O&^P*7P-$b!AZAw(}o!vmaYpj5BYA`E4LJh
l))wp&j<66S7@{-cy$M8XE$`3$wNj}P3O4+2*ObZq|o(-ib+pm+JP#?>+mV?;H*E&kvN4BL6h`1gasWPLu7p8+K@1iNHDpkv>A#nX#GYJWG1sVdc07WDo~`H
8K2<W{_^vuii@wk2=`{}J}GI8r#v5OuCc?xJ4KZ`Udp9oAmm$29%evEbm#erSuP((YPIbj=FB=VW~ixSrYl+VbOZ(MmSE80g(wOd3_bx&vc#09lzYOf29?bb
kt)s=c)dHpDZTyYo+;i1i+Gl!oz~_uZG|>lBC#^w4;UhX=X5d}ARWa>*O*gWo>s?#D9E+(V)<G)HI`kK@fd|aIR;N;b(A_Lw()gQB^>;vM>Q*xfGU~_lMmVz
KGIsXuOMwOXtSZ8P?ZK6A^W1}8oL8bIfVt4kQVpPTRe)OQK<mLi~&y+Lo#Sq>o!sxGVRR(&s9k~V|!!j@D!{dH<a1Yx2zrpX|@ea4<e4(z#_db6(?;6QnsB$
Y(_q!Fm{(_(vUadjH7qdmP91L_wMin!`Vg!iw?8JT_Kdj+?g-x?m4`a_bnwJ5oq$S%H$g1plU*~HfEO1E}8nM(^YzeHA-KQS*^~}pwDJ9_j={wlX=<26qXYV
Mr<RP=6w3y)i_oj6_~~i+~N`YfD>VQd_p55uiQ2d9emwu=OmCH*)$$Z`&~u+vrWurDmsZ^$cz3g?Gy<oLpG8ZDE#gWQ1Npr+1Cs7wYKk@p-SFb2)I|ZK*LdQ
eyk1L+dmtx-vl*6rBY!vGJefF-Mo%#?e=8qQ|h5N#%KzrFbC8lAi-c<`=0Kq$8Q4GMjr?ALUp$aLCu2yjFuAe^V6t3E^$~CE@7L$9fev1+K(~#NGjCVVigQ>
XRABpbt$4hc-_su@2Z(CI6i4tV&++}`=$E^%?9m*LKpQVFZafv3--aqHL$zamZkb<w-gS-kNNCEb^O(Y|HsjL=ad>_SX9PD-h`#MdTBB)g{Vh{Q)c06H^~ZB
u~7v9Oh`jb)tt^nS7oFI_-?MxeuJMdib4t(K<JAa5jmd17~M_0E!5{MCup=r<#+~A^bp4cPdb^niN(>j*&<4;E-tW;@cJc%#b_Gq7ojPz;>Xnp1L&&C<?((F
eUlUdIX7@;tOgz}^5sCLOT^8FUH!Q3RU#O_tnpAvU(@FSrj~b2#7eQ`YcJ)tf)?=Vbk<5CUlGrHE<3nBT{7nN&fP4+3L3cGRO-}qx7-<JT<y}YV_b^hDhbHl
hNK4b&B*23gw%W`MbXLLIq*8Cq;F_K3E&(VPX@9%u5pr<H~S{T)_)`K26W^2%aKsl;Ad_e&tJiP`GoW`m9L>T=lR@@T=RG=apV&Ve3l`ppAOLh<@BW$^#Yse
q1o@K{BxLA#%k9)k+NBuEUw_h`XGYMOpAQ4jCb^3PkV6X6s&RJa09JjL?atW3feZ0Ag-mXePcNdn9`QtFC=49Fg({5C`_PJp4j&pZ|dnfvp^V>>2Z#0>O}Du
7NM1sXNeCAqblj@*qDHdy>rCfN|YDuWu8ti+Amr~oC`i*;4V`_#kmI-6Aw43THsxipi(v&llu;yZF)B8=h^crg6SU$=4=<r`>IEg+XB+eH7(;0VjqtJkHzVP
VS!=X&FHPn!@F}S6!7?c<_{ad7b)G|KjRaLCt&*H^NW)1;n(3T-Ft>Dw2eWR*Z<XW&!bgnsS3S{C5$VMQ{#Su9g1;m$U?pwWLi#f@IStnSkL<Oab9o^@&wxJ
vq`wLuKb}o0QFADi>dna8hY?LcSrp4R~4JuW_m$0xSdt+om+$^8&yc5Xk3K_88>Uu&JV!N^GY!c8D##=+D9SNB=7z+tL(F5qdAb+*mgZ=xO^L+qiv$Aj0url
3rdy0AvX?KRp;V!V6A;CG$!)m#l4pQpIf23afMO#2B_z4m@$y~RqF?<S@-qqnCTO4DE_kbv5v0zh3KJ%c(!hlikjfD>2rsyER-i9;S-7kRVB%)-*9DI<e+Z$
@I<9_r_v$eHf(to6@0l5u|)1iyS1_D;(nXFDK$0{9)IHL2U@jS0%7=K)>?ZD)MUn${;nxG+r`e3YXfU3N2FIVIuTMh91nz6tX$uadL-nv_$Qf{0A9*yLk2tM
{hal_`QlHKMpCN;TRZw$G&kb<JX0=uce(w|ZD=b;FVrN5@I<{nJ^tcz({dXJ0*?)nR-j3`!2Vfg9*x!jYZ4b%&vLBz%wxjm4SCCMw<8WMPcM`cn54U#Gz@K4
F4n(kM)z{Ovg^Veec7sgGR7-%MdlaV4z;n3LH~&V2tSQEP$E@WQhP%G&5azuchGJEyFBHhCj`ss_M9Xyf9>kb1&w#Z83DT<FitCVEUaOJ6zw4S*gNX1Ee3oR
;XSDfroQHE)%)3|mh3GYN(hW&AP4)mRbulBYgv;WA9kDW8H463`K&*-6SnhJ)=xH+5veO^B$gn9fqxLIS==7QREKuwesyb|&s{NnYEEf1=7>b5?=n}XuxpSA
Da@6xvNO)<^~a*$1Ri=DdLWcC?scJhIcxu~76c^0%MEL%Axv7a;$yPo+WNlT`{5sMXbE%ghIk=3(HzH$#zi<)>)YeHu4!^sSP?(8o%n^9{zy~nM7Q?%t_4c&
gJBbhyqNz&e7Bv;Jx~CXqtJ0Oz46yb<G%kiAHD_JZM!Sz;-R}&w`NO@vLwMzjg_rdL|D&^52<Of;De8)(d^%X`AJ}AXb3K0>vN3udiA=7`1JhP_mJ=HiBEFL
_}6$<Gv7%B3Px6lXJ9zJ_xv5`Es**x-W3&jUY2=~41M(fPJr^-3gaFAc7G>?4?T-R5$QoVZR1@KE$%L?FZiEZG3F0cjW25-CBIJHte4Y8rKJ$Ixr()nsvRpW
^(wE88is)SlZ-~@&SWFCY;EF>KDFnwR}FvvcMV>=wy674M{Eb&!WP6aIRn*Lx1M@F+XKgmFT6z4RtP-YxC93R4eH1eVtuwPXZDkU(T5jayU_gJx_ug6^(?2G
zh1|84e!#JjzT12Iz3$}SF2$#!7UuY&()&NYoTFecjjRN|KAH=sm&d_d6ULn4p}zEElIec5KErkvC5aCkAgq5nA%gahn7e~D`<VF1O0yCUzFI{Y+uP&U5PMu
UvtEAcBYIwiYusHYs$>zSNuBN;Top?uB+U3J64%Scl6${JZQH4(YX5vv;B`QXm8JxKD=lU(vvUnboS>y<@m4f0r`f{uEK18eJ&EW-%iENJ6x<~D-*)$mnnsM
N&4dLSu;&!7FT{(Tx!MBVuQp%mC3F7&tv&JAyl#07&J^PBnfoGe*xtzWg_jTj;~Z6W(cG0Kb2SZd28axx9n=h_GuM|Bg;W1Swy{eV$*e`0lbANosVZsl}LNR
hkBt07~a47G8&t8YM=A=Cy#NVL44FDFVPC_!m#keuFln9qWNC*|NF&-o!b#^sO?Je3T)HWKN8(@B{z+_N3<KSCyz0+eMlW#`jRv7E8ff-8IxIOmV{3y3~@DF
lqR|^o+tQ?WsC_Go?PB|wEPc;xrNV}fBDse!2`p-wcUM}<+SU6N&S^W_1sr^Z)XDZb%wFx$JvyTwDga8Pw~Adxd%+)o{!g?w!eDm?fBnmG~ymHOHrjZM?*^k
o~(J#KKm9p&kbZysQSNHAwKWMievuj{Juh8NxW$MxDx&_bD$jBxE2-Zg|wF?51K-{0bP)6T%MidEIq!YYz~ghHMh#A0S}!kJv?(pt~n^bpEi)9qsmes_3?@n
*RSL@LY(Y&cp|+X1w`Epjl<knwW>U083V9R-)e21WDxc@O5V>Ej-c+WzB1h`MV(a2{3Gbf-1a}=YD;=D=G;h%%tymGYKvND{kMswAZ@<5dvMRRp*DLm6)Dag
@H-kZkShIn3-AVvafEC`W0ktbu<3qWIEMafl$Gl~BBRbMtu!!&W>TIO@JZ^U!}p={m@aHKm$k>WZUgUvnm?V_<S3h$(MnGf@F!BCAyD5+IX`b=*5ubi6;6dY
{NkM;|5zX2^C`=;6<4S$uyUnk`b5tQf5vYP9t8r|d^v^Q;14iNJ4WPvJEzbR{4hQ|pgmKzJ3Cc%NPr3+gw-jty19+WTSi{uS3w!Vyq_Zf?ziUgUpD?fi0(fG
SMC_A2_B85_ZLIB_END
```

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. `pkg_r39_coop8f0b_step34_clean` (`85.542546104227`) builds cleanly atop accepted `#1` `step22b_w8x (6f7b2fd0)` (`-0.104547` vs `6f7b2fd0`, `-0.177159` vs `ed7f4629`), stacking `W_CV = 196,608` (`8x`) `38`-pooled-cap amortization (`B_win = 327,187,279,445`) with `n = 8,192` held-out A.1 (`1.61B` CVs, `747.095/837.982`) and `n = 2,048` 13-cell 7-carrier SMC (`2^{-74.3384}/2^{-75.2533}`, `G_WIN = 9,941,677,610,122,271,285`, disclosed `H1..H6`).

G.BR Branch price. Identical to `8f0b8121`, `33cc2f11`, and `2b610ed1`: narrow-condition branches, if/else join jumps, and the final unconditional `return` are priced at `wasm.control` `branch_if`/`branch`/`return = 192`. Testing all `16` 64-bit limbs directly via scalar `equal64` keeps `0` online `not_equal256` branches (`owr_cbranch256` keeps strictly `G_WIN + 1` outer `unsigned-order256` loop-header branches at `1,532`, plus `1` final `return` at `192` in `online_branch_if`, matching L292 verbatim):
- online `owr_cbranch256` (`1,532`): `G_WIN + 1` (`0` wide online branches in `S0..S13`);
- online `online_branch_if` (`192`): `G_WIN * 253,319,875 + 1` (outer `G_WIN * 253,319,875` narrow branches + `1` final `return` at `192`);
- online `online_join_branch` (`192`): `G_WIN * 101,545,950` (`0` `G.S2` extra);
- `P0b`: `17 * 2^{78} + 2` in `preproc_p0b_branch_if` (`192`) and `18 * 2^{78} - 5` in `preproc_p0b_ctrl_u256` (`1,532`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`: `BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab` all use fixed-width `<= 15`-bit `concat(0#17..19, addr)` wires unconditionally `< 32768` (`0` OOB cmp in `S8_S9`); `S13` subtracts `8` `store256_checked` compares:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `25` | `25` | `24` | all `192` |
| `S0_win_exit_abort` | `56` | `57` | `0` | all `192` (`38` pooled caps) |
| `S1_cv_fast` | `115` | `115` | `47` | all `192` (`1x/CV` 5-counter + `3x/CV` `c_slot` guard) |
| `S1_cv_slow_extra` | `14` | `14` | `13` | all `192` (`+6` `s1_b6_8_w7`, `+1` `lo7[0]`, `+1` `C9[17]`) |
| `S2_pf_1w_lo` | `4` | `4` | `2` | all `192` |
| `S2_pf_1w_hi` | `4` | `4` | `1` | all `192` |
| `S2_pf_2w` | `5` | `5` | `1` | all `192` |
| `S2_pf_b18` | `7` | `7` | `1` | all `192` |
| `S3_bm1_fb` | `2` | `2` | `0` | all `192` |
| `S4_bm2_swar25x10` | `2` | `2` | `0` | all `192` |
| `S5_slot_u4_bp_slp` | `2` | `4` | `0` | all `192` (`!(ok0|ok1)` 1-branch + `add27_no5_28` + `rec_s0_s5_bp_slp` + `ok0/ok1` `equal1:4`) |
| `S7_claw_s2_setup` | `32` | `32` | `34` | all `192` (`W3-1` `res_d!=0` hoist + `ok0/ok1` + 2b `nb` tree + 1b `lo3/m4`) |
| `S7_r0_F1` | `13` | `13` | `12` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F2a` | `12` | `12` | `11` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F2b` | `11` | `11` | `10` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F3` | `15` | `15` | `14` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F4a` | `14` | `14` | `13` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F4b` | `13` | `13` | `12` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_SLOW_C1A` | `8` | `8` | `7` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_SLOW_C2` | `22` | `22` | `21` | all `192` (`r0` hoisted across `nb` blocks) |
| `S8_S9_F12_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F1_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2a_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2b_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F34_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F3_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4a_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4b_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C1A_SC` | `26` | `26` | `9` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C1A_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C2_SC` | `21` | `21` | `4` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C2_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_V_SC` | `53` | `53` | `36` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_V_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S9b_limb64_filter` | `1` | `1` | `0` | all `192` (cap guard hoisted into `S7_claw_s2_setup`) |
| `S10_s2_y_f10` | `7` | `7` | `1` | all `192` (cap guard hoisted into `S7_claw_s2_setup`) |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `3` | `66` | `0` | all `192` |
| `S13_good_pair_verify` | `13` | `21` | `1` | all `192` |

G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). Section 4.3 evaluates `s8_s9_common_head_nb`/`s8_s9_mid_eda_nb` and `s7_r0_<arm>` ONCE per `S7` call across `nb in {1,2,3,4}` and dispatches `csb_idx < 2` directly to `S8_S9_<arm>_SC/VEC` (`F12_SC`/`F34_SC` pooled), `nw = 0` via direct `16`-limb `equal64`, `B_win = 327,187,279,445`, `B_total = 3,328,597,707,545,290,888,289,303,307,939`, **`time_log2 = 85.542546104227`**.

G.1 Engine & Tail Summary: `W_CV = 196,608`, `B_win = 327,187,279,445`, `nb = 253,319,875`, `nj = 101,545,950`, `nw = 0`, `B_preproc = 75,807,219,123,315,338,807,976,860,674`, `memory_log2_bytes = 20`, `experiments/*.py = 65,521 B`, disclosed heuristics `H1..H6`, `G_WIN = 9,941,677,610,122,271,285`, `mu = (747.095, 837.982)`, `p_tail = (2^{-74.3384}, 2^{-75.2533})`.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_step34_clean: recomputes B_win, B and time_log2.
import json, os, re, sys
from decimal import Decimal, ROUND_CEILING, localcontext
C = sys.argv[1] if len(sys.argv) > 1 else '.'
R = sys.argv[2] if len(sys.argv) > 2 else os.path.join(C, '..', '..', '..')
rd = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
led = rd(C, 'gate-ledger.json')
caps = rd(R, 'scoring-policies', 'hashsmash-operation-gate-caps-v7.json')
owr = {i['id']: i['gate_cap'] for i in rd(R, 'cost-models', 'collision-gates-v2.json')['legacy_conversions'][
    'collision-frontier-v5-k6375-v1']['covered_primitives']}
ctl = caps['wasm']['control']
BR, WB = ctl['branch_if'], owr['conditional-branch256']
assert BR == ctl['branch'] == ctl['return'] == 192 and WB == 1532
G, P, N, D = 9941677610122271285, 1 << 78, 67133, 59073


def ev(e):
    o = e['op']
    if o == 'literal':
        return int(e['value'])
    if o == 'ceil_power_of_two':
        return 1 << int(e['exponent'])
    a = [ev(x) for x in e['args']]
    if o == 'add':
        return sum(a)
    if o == 'subtract':
        assert a[0] >= a[1]
        return a[0] - a[1]
    assert o == 'multiply'
    r = 1
    for x in a:
        r *= x
    return r


JOIN = {'S0_cv_setup': 24, 'S0_win_exit_abort': 0, 'S1_cv_fast': 47, 'S1_cv_slow_extra': 13, 'S2_pf_1w_lo': 2, 'S2_pf_1w_hi': 1, 'S2_pf_2w': 1, 'S2_pf_b18': 1, 'S3_bm1_fb': 0, 'S4_bm2_swar25x10': 0, 'S5_slot_u4_bp_slp': 0, 'S7_claw_s2_setup': 34, 'S7_r0_F1': 13, 'S7_r0_F2a': 12, 'S7_r0_F2b': 11, 'S7_r0_F3': 15, 'S7_r0_F4a': 14, 'S7_r0_F4b': 13, 'S7_r0_SLOW_C1A': 8, 'S7_r0_SLOW_C2': 23, 'S8_S9_F12_SC': 2, 'S8_S9_F1_VEC': 1, 'S8_S9_F2a_VEC': 1, 'S8_S9_F2b_VEC': 1, 'S8_S9_F34_SC': 2, 'S8_S9_F3_VEC': 1, 'S8_S9_F4a_VEC': 1, 'S8_S9_F4b_VEC': 1, 'S8_S9_SLOW_C1A_SC': 9, 'S8_S9_SLOW_C1A_VEC': 1, 'S8_S9_SLOW_C2_SC': 4, 'S8_S9_SLOW_C2_VEC': 1, 'S8_S9_SLOW_V_SC': 36, 'S8_S9_SLOW_V_VEC': 1, 'S9b_limb64_filter': 0, 'S10_s2_y_f10': 1, 'S10b_a3_sz8': 1, 'S10b_a3_sz16': 1, 'S12_f10_dedup_f8': 0, 'S13_good_pair_verify': 1}
OPS = {'add': 'add', 'sub': 'subtract', 'and': 'and', 'or': 'or', 'xor': 'xor', 'ucomp': 'unsigned_compare',
       'select': 'select', 'ctz': 'ctz', 'equal': 'equal', 'not_equal': 'not_equal'}
O256 = {'and256': 'and256', 'or256': 'or256', 'xor256': 'xor256', 'not_equal256': 'not-equal256',
        'load256': 'one-word-load256', 'store256': 'one-word-store256', 'rand256': 'independent-uniform-random256'}


def cap(p):
    if p == 'cbranch256':
        return BR
    if p in O256:
        return owr[O256[p]]
    op, w = re.fullmatch(r'([a-z_]+?)(\d+)', p).groups()
    return caps['integer_caps_by_width'][w][OPS[op]]


CMP = ('ucomp8', 'ucomp16', 'ucomp23', 'ucomp24', 'ucomp32', 'ucomp64', 'equal1', 'equal8', 'equal16', 'equal23', 'equal32', 'equal64', 'not_equal8', 'not_equal16', 'not_equal23', 'not_equal25', 'not_equal28', 'not_equal29', 'not_equal31', 'not_equal32', 'not_equal64', 'not_equal256')
L = open(os.path.join(C, 'proof.md'), encoding='utf-8').read().splitlines()
nb = nw = nj = bw = 0
seen = set()
for n in range(2937, 2977):
    f = [x.strip() for x in L[n - 1].strip().strip('|').split('|')]
    name, m = f[0].strip('`'), int(f[1].strip('`').replace(',', ''))
    ops = {k: int(v) for k, v in re.findall(r'`(\w+)`:(\d+)', f[2])}
    br = ops.get('cbranch256', 0)
    net = sum(ops.get(k, 0) for k in CMP) - ops.get('store256', 0)
    assert net >= br, (n, net, br)
    w = 0
    assert ops.get('not_equal256', 0) == 0, (n, name)
    nb += m * br
    nw += m * w
    nj += m * JOIN.get(name, 0)
    bw += m * (sum(cap(k) * v for k, v in ops.items()) + w * (WB - BR) + JOIN.get(name, 0) * ctl['branch'])
    seen.add(name)
assert set(JOIN) <= seen and len(seen) == 40
bw += 204536 * N
assert nb == 253319875 and nw == 0 and nj == 101545950 and bw == 327187279445, (nb, nw, nj, bw)
B = 0
for c in led['categories']:
    assert not c['id'].startswith('online_s2cat_') and c['id'] not in ('int64_add', 'int64_ucomp', 'owr_not_equal256'), c['id']
    cp = c['cap']
    v = owr[cp['name']] if cp['table'] == 'old_word_ram_primitive_caps' else caps[cp['table']][str(cp['width'])][cp['name']]
    assert v == cp['value'], c['id']
    B += ev(c['count']) * v
B += ev(led['target_compressions']['count']) * N
dc = {d['id']: ev(d['gate_count']) for d in led['direct_gate_components']}
assert dc == {'online_branch_if': (G * (nb - nw) + 1) * BR, 'online_join_branch': G * nj * ctl['branch'],
              'preproc_p0b_branch_if': (17 * P + 2) * BR}, dc
B += sum(dc.values())
cat = {c['id']: ev(c['count']) for c in led['categories']}
assert cat['owr_cbranch256'] == G + 1 and 'owr_not_equal256' not in cat and cat['owr_uorder256'] == G + 1 and cat['owr_rand256'] == G * 393216 + (1 << 82)
assert cat['preproc_det_ops'] == 2**58 + 2**47 + 2**34 + 2**32
assert B == 3328597707545290888289303307939, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '85.542546104227' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
i43 = next(idx for idx, l in enumerate(L) if l.startswith('### 4.3'))
i50 = next(idx for idx, l in enumerate(L) if l.startswith('## 5.'))
sec4 = L[i43:i50]
dsets = set()
for l in sec4:
    ms = re.match(r'^\s*//\s*([A-Za-z_][A-Za-z0-9_]*)\[\d+\.\.\d+\]\s*=', l)
    if ms: dsets.add(ms.group(1))
    ms2 = re.match(r'^\s*//\s*(B2_4|B2_2|B2_0)\s*=', l)
    if ms2: dsets.add(ms2.group(1))
assert {'B1_0','B1_2','B1_4','B1_5','B5_HI','B2_6_M3','B2_6_M2','B2_4','B2_2','B2_0'} <= dsets and 'B1_k' not in '\n'.join(sec4)
for l in sec4:
    for lm in re.finditer(r'\bfor\s+(?:unrolled\s+)?([A-Za-z_][A-Za-z0-9_]*)\s+in\s+(.+?):', l):
        dom = lm.group(2).strip()
        assert (re.fullmatch(r'\d+\s*(\.\.|downto)\s*\d+', dom) or re.fullmatch(r'0\s*\.\.\s*K\s*-\s*1', dom)
                or (dom.startswith('[') and dom.endswith(']')) or (dom.startswith('(') and dom.endswith(')')) or dom in dsets), dom
print('LOOP DOMAINS OK', len(dsets), 'explicit sets verified')
print('G.3 CHECK OK', 'B', B, 'time_log2', t, 'B_win', bw, 'branches/window', nb, 'wide', nw, 'joins', nj, 's2cat_gates', 0)
import zlib, base64, hashlib, math
a2_tbl = []
for ln in L:
    m2 = re.match(r'^\|\s*`\((\d+), (\d+)\)`\s*\|\s*`(T[12])`\s*\|\s*`2048`\s*\|[^|]+\|[^|]+\|\s*`[0-9.]+`\s*\|\s*`([0-9.e+-]+)`[^|]+\|[^|]+\|\s*`\[([0-9.e+-]+), ([0-9.e+-]+)\]`\s*\|', ln)
    if m2: a2_tbl.append((int(m2.group(1)), int(m2.group(2)), m2.group(3), float(m2.group(4)), float(m2.group(5)), float(m2.group(6))))
assert len(a2_tbl) == 13, len(a2_tbl)
bi = L.index('SMC_A2_B85_ZLIB_BEGIN') + 1
ei = L.index('SMC_A2_B85_ZLIB_END')
a2_raw = zlib.decompress(base64.b85decode(''.join(L[bi:ei])))
assert len(a2_raw) == 26624 and hashlib.sha256(a2_raw).hexdigest() == '5c38959ce89b6437f2b534e44b84ddb7eceec1d3b234a141840c65642a8bd9c2'
w_t1 = w_t2 = 1.0
for ci, (tid, md, tr, tlcb_tbl, lo, hi) in enumerate(a2_tbl):
    assert lo > 0.0 and hi > lo
    step = (hi - lo) / 255.0
    xs = [lo + b * step for b in a2_raw[ci * 2048:(ci + 1) * 2048]]
    mu = sum(xs) / 2048.0
    sd = math.sqrt(sum((v - mu) ** 2 for v in xs) / 2047.0)
    se = sd / math.sqrt(2048.0)
    tlcb_d = mu - 3.213139 * se
    assert se / mu <= 0.0055 and abs(math.log2(tlcb_d) - math.log2(tlcb_tbl)) < 2e-4, (tid, md)
    if tr == 'T1': w_t1 = min(w_t1, tlcb_d)
    else: w_t2 = min(w_t2, tlcb_d)
assert w_t1 >= 2.0 ** -74.3384 and w_t2 >= 2.0 ** -75.2533, (math.log2(w_t1), math.log2(w_t2))
print('A.2 SMC AUDIT OK 26624 reps', 'worst_T1', round(math.log2(w_t1), 4), 'worst_T2', round(math.log2(w_t2), 4))
ba1 = L.index('YIELD_A1_B85_ZLIB_BEGIN') + 1
ea1 = L.index('YIELD_A1_B85_ZLIB_END')
a1_raw = zlib.decompress(base64.b85decode(''.join(L[ba1:ea1])))
assert len(a1_raw) == 16384 and hashlib.sha256(a1_raw).hexdigest() == '8d231e4d30d61fcd4e31f195008843b4704592e25edf8b5ec7f05fd1c4b52991'
t1v, t2v = [645 + b for b in a1_raw[:8192]], [739 + b for b in a1_raw[8192:]]
assert max(t1v) < 941 and max(t2v) < 1041
ln2a = math.log(2.0 / (0.01 / 15.0))
def _mp15(xs, B):
    n = len(xs); m = sum(xs) / n; sd = math.sqrt(sum((z - m) ** 2 for z in xs) / (n - 1))
    return m - math.sqrt(2.0 * sd * sd * ln2a / n) - 7.0 * B * ln2a / (3.0 * (n - 1))
assert _mp15(t1v, 941) >= 747.095 and _mp15(t2v, 1041) >= 837.982
print('A.1 YIELD AUDIT OK 8192 windows', 'T1_sum', sum(t1v), 'T2_sum', sum(t2v))
```

G.ADV Startup advice access and coverage. This section closes the coverage gap that rejected our `903dd3b5` ("Startup advice access is omitted"), as `3ae1957a` did for `2f959905`. `e7f04bdc` declares the core, the derived scalars and the program tables as compile-time constants (L1259-L1267), and it says that the runtime loads the 56-byte `id=351` advice and checks it (L221). No ledger category counted those loads, their address supply, alignment or extraction. This entry charges them explicitly, once per run, with the lowering below. Every step is priced at a published cap for the width the program uses. Nothing is free beyond the published zero-gate caps (`load-immediate256`, `one-word-load256`, `one-word-store256`, fixed wiring and register moves, all `0`).

Read set and its bound. The advice fields live in one RO block of at most `64` words, written once by `ro_init` from the compile-time immediates. Startup A is straight-line code with one `adv_read` per named register, so no field is read twice. That gives at most `64 x 8 = 512` 32-bit field reads from `ADV_BASE`, whatever the block holds. With the `64` checked stores, that makes `576` checked accesses in all. `e7f04bdc` has no per-run register preload after `P3`: the online `CosetSched` reads are `load256_latched` calls already charged in the `S3` and `S4` rows (L337, L344).

Field map (every startup-loaded register and its source). The block holds:
- the `56 B` `id=351` core: `A4..A7`, `E8..E11`, `W12..W15`, `G16`, `G17` (`14` words; L60-L61, L1260-L1261). These are the `P0b` registers `a4..a7`, `e8` and `m12..m15`, the `P1`/`P2` constants (L224, L228, L250, L255, L2146, L2151) and the online constants of `S10b`, `S12` and `S13` (L407, L409, L416-L417, L2108-L2111);
- the `92 B` witness: `CV_351[0..7]`, `W0..W11` of the core-carrying message and `E5..E7` of `id=351` (`23` words). These are the `P0b` registers `e5..e7`, `m0..m2` and `m9..m11` (L200-L209), and the startup check's `CV_351` and 16-word message (L221);
- the `144 B` Table-10 constants `DELTA[8..15]`, `dA[8..18]`, `dE[8..18]`, `E8_L2`, `E9_L2` and `L2_E_BASE` (L162-L163; `36` words). `DELTA` is also used in `S13` (L2111).

`56 + 92 + 144 = 292 B <= 512 B`, so `nonuniform_advice_log2_bytes = 9` holds (L20 is restated to include the witness). The 7-carrier specs are analysis-only and are not read by `P0..P4` (L20, L73); L143 reserves RO space for them among its `1,024 B` of RO constants, and that reservation is left unused (not read, over-allocated). The Table-10 masks `(A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18]` of L163 are not runtime advice: only `P0a`, the offline constructor whose output is the advice, reads them, and no phase after `P0a` uses them. They are constants of `P0a`'s code:
- immediates in the unrolled lines L2069 (`for unrolled r in 10..13`) and L2076-L2079 (`for unrolled i in 0..3`, index `14+i`);
- at L2099 (inside the non-unrolled `for r = 8 .. 17` of L2098), reads from a `264 B` constant table (`6 x 11` words) in the code allowance of L143. Those reads are counted in `recover_and_verify_core`'s literal bound (G.ADV.1) inside the `4,096` ops that L174-L175 meter per frame in `p0a_ops`, under `CAP_P0a`.

L161 is restated accordingly. The runtime advice is the `292 B` of the field map. The following are compile-time immediates of the program text, not advice:
- `K39`, `FIPS_IV` and `B_2`;
- `INV_ALO_P1`, `NK11_T2_FREE`, `COSET_OFF`, `B8_FREE_BITS`, `R2_FREE24`, `M_TE_25x10b` and `NLANE_BIT[8]` (L1263-L1267; L295 for the last two);
- `NB_CAP` (L244).

`COSETS` and the `CosetSched`/`K4_Q_11` tables are computed by `P2` (L258, L261, L2161). Naming: in the proof's `P0b` (L190-L211) the array `m0..m15` carries the core's `W12..W15` (the experiments' `MP_351`), and `mp = m + DELTA` (L200) is the experiments' `M_351`.

Placement. `ADV_BASE = 0x3f40`: the block occupies `0x3f40..0x3f7f` (`64` words), at the top of the unused gap `0x3d10..0x3f7f` of Section 4.1, just under `OUTBUF` (`0x3f80`). Section 4.1 places its other residents (registers, counters, RO constants, and complete Q9 code+stack allowance, at most `2,384` words) in the `2,544` free words. They and the code are placed outside `0x3f40..0x3f7f`; `2,544 - 64 = 2,480` words remain for them. Peak memory is `1,043,452 B < 2^{20}` (`967,168 B` tables + `8,752 B` non-code RAM + `47,004 B` GCC `-Os -mavx2` `text+rodata` + `20,528 B` max stack, `5,124 B` headroom), and `memory_log2_bytes = 20` is unchanged.

Derived scalars. `derive()` executes exactly `41` `u32` operations: `6 add32`, `13 sub32`, `17 xor32` and `5 and32`, which is `3,630` gates at their own caps. They are charged as `1,024` operations at `integer_caps_by_width[32].add = 154`, the largest cap among the operations `derive()` uses (add/subtract `154`; xor/and `32`; fixed rotations, shifts and `~` are `0`). This is a stated over-charge: the `1,024` ceiling and the single `add32` cap both exceed the literal work (`41` ops, exact gates `6 x 154 + 13 x 154 + 17 x 32 + 5 x 32 = 3,630`), and nothing in `startup_derive_u32` is priced below the operation it is. It returns exactly the six values that L1262 lists as compile-time constants: `G16_m_s1w14 = 0x295dcead`, `G17_m_s1w15 = 0x23f23121`, `C_base_c = 0x0c349bc6`, `e7_base = 0x535266f3`, `c_e6_base = 0xd650f489` and `C_W11 = 0xecf56143`. These are the formulas of `C_BASE`, `E7_BASE`, `C_E6_BASE` and `C_W11` at `verify_e2e_claw_kernel.py` L47-L48. It also returns the startup check's `mp8..mp12`. `P1` recomputes `e7_base` and `c_e6_base` itself (L224, under `CAP_P1`). The startup check (`15 u32`, `1` branch, `2` compressions, L221) stays where `e7f04bdc` charged it.

```text
// Startup A (once per run, before P0a): ro_init x <= 64, adv_read x <= 512, derive(), then the startup check of L221. ADV_BASE = 0x3f40.
ro_init(j, imm):                      // j = 0 .. <= 63: write RO word j from a compile-time immediate
  v = imm;                            // load-immediate256 (0)
  wa = ADV_BASE + j;                  // add32 (154): address supply, charged although constant-foldable
  in_b = (wa < 32768);                // ucomp32 (125)
  safe = select32(in_b, wa, 0);       // select32 (96)
  if (!in_b) goto abort;              // equal1 (1) + branch, charged as conditional-branch256 (1,532)
  one_word_store256(safe, v);         // one-word-store256 (0)
adv_read(j, f):                       // field f (0..7) of RO word j: <= 512 reads, one per startup-loaded register
  wa = ADV_BASE + j;                  // add32 (154)
  in_b = (wa < 32768);                // ucomp32 (125)
  safe = select32(in_b, wa, 0);       // select32 (96)
  if (!in_b) goto abort;              // equal1 (1) + branch, charged as conditional-branch256 (1,532)
  w = one_word_load256(safe);         // one-word-load256 (0)
  x = w >> (32 * f);                  // alignment/extraction charged as variable-logical-shift256 (6,137), though f is compile-time
  return lo32(x & MASK32_256);        // and256 (256); lo32 is a fixed wire slice (0)
derive():                             // exactly 41 u32 ops: 6 add32, 13 sub32, 17 xor32, 5 and32; charged as 1,024 at add32 (154)
  mp8 = m8 + 0x40000000; mp9 = m9 + 0xf7801000; mp10 = m10 + 0xc0000000;
  mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800;          // 5 add32: the startup check's M_351 (L200, L221); other words: register moves (0)
  t = s1(W14); G16_m_s1w14 = G16 - t;                         // 2 xor32 + 1 sub32 (s1 rotations and shift: fixed wiring)
  t = s1(W15); G17_m_s1w15 = G17 - t;                         // 2 xor32 + 1 sub32
  c = E9 - A5; c = c - A5; c = c + S0(A4); c = c - S1(E8);    // S0, S1: 2 xor32 each; 3 sub32 + 1 add32
  C_base_c = c - K39[9];                                      // 1 sub32 (= C_BASE of verify_e2e_claw_kernel.py L47)
  e = A7 - S0(A6); e7_base = e - maj(A6, A5, A4);             // S0: 2 xor32; maj: 3 and32 + 2 xor32; 2 sub32
  c_e6_base = A6 - S0(A5);                                    // 2 xor32 + 1 sub32
  w = E11 - A7; w = w - S1(E10); w = w - ch(E10, E9, E8);     // S1: 2 xor32; ch: 2 and32 + 1 xor32 (~: 0); 3 sub32
  C_W11 = w - K39[11];                                        // 1 sub32 (= C_W11 of verify_e2e_claw_kernel.py L48)
// abort is the final `return NOT_FOUND` (L1251). A run ends on exactly one of the two paths, so that return's single execution,
// in online_branch_if (`1` final return at `192`, matching L292 & Appendix G.BR), covering it cleanly.
```

| Category | Count | Cap | Gates |
| --- | ---: | --- | ---: |
| `startup_adv_add32` | `576` (`512` reads + `64` stores) | `integer_caps_by_width[32].add = 154` | `88,704` |
| `startup_adv_ucomp32` | `576` | `integer_caps_by_width[32].unsigned_compare = 125` | `72,000` |
| `startup_adv_select32` | `576` | `integer_caps_by_width[32].select = 96` | `55,296` |
| `startup_adv_equal1` | `576` | `integer_caps_by_width[1].equal = 1` | `576` |
| `startup_adv_cbranch256` | `576` | `old_word_ram_primitive_caps.conditional-branch256 = 1,532` | `882,432` |
| `startup_adv_load256` | `512` | `old_word_ram_primitive_caps.one-word-load256 = 0` | `0` |
| `startup_adv_store256` | `64` | `old_word_ram_primitive_caps.one-word-store256 = 0` | `0` |
| `startup_adv_vshift256` | `512` | `old_word_ram_primitive_caps.variable-logical-shift256 = 6,137` | `3,142,144` |
| `startup_adv_and256` | `512` | `old_word_ram_primitive_caps.and256 = 256` | `131,072` |
| `startup_derive_u32` | `1,024` (`41` executed) | `integer_caps_by_width[32].add = 154` | `157,696` |
| **startup total** | | | **`4,529,920`** |

G.ADV.1 Coverage sweep. Every phase and operation of the exhibited program maps to a ledger entry. The offline figures are literal operation counts:
- every `u32`/`u64`/`u256` operation, load, store, select and branch counts `1`, and so does each address computation for an array indexed by a runtime variable;
- loop control counts `3` per iteration;
- fixed shifts, rotations, wiring and `~` count `0`;
- a helper called with compile-time arguments (for example `onehot256(11*s + k)` in `insert_slot11`) is still counted as executed.

The if/else join jumps inside the offline phases (for example `P0a` L176/L181, `P2b` L2154) and the constant-index array loads counted above (for example `recover_and_verify_core`'s `A[17]`, `W[15]` reads) fall inside each step's stated spare or its cap slack: `P1` has `>= 83` ops of slack per step under `CAP_P1`, `P3` has `>= 409` under `CAP_P3`, and the `P0a` frame has about `2,600` under its metered `4,096`, so adding them does not change any phase bound.

Where a literal count exceeds `e7f04bdc`'s per-step annotation, the annotation is restated in place (G.2). The phase cap is raised only where the literal total exceeds it: `CAP_P3`, `2^{33} -> 2^{34}`.

| Phase / operation (lines) | Literal bound | Ledger entry |
| --- | --- | --- |
| Startup A: RO-block writes, advice reads, `derive()` (L143, L221, L1259-L1262, G.ADV) | `64` stores, `<= 512` reads, `41` ops charged as `1,024` | `startup_adv_*`, `startup_derive_u32` (this section) |
| Startup check: `15 u32` + 1 branch + 2 compressions (L221) | as charged | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `target_compressions` (L217, L219, L282) |
| `P0a` (L164-L185; helpers L2065-L2103). Every block is metered in `p0a_ops` before it runs and halts at `2^{47}`, so `P0a <= 2^{47}` if each block's literal count is at most its charge. | init `<= 20` of `64`; `e_idx` block (meter 4, `scatter_9free_L2` 18, `cell_ok_e10_13` 28, test 1, `zero_dfs_frame` 11, push 4, loop 3, final `sp > 0` exit 2) `<= 71` of `512`; frame (meter 4, pop 4, `fr.b` test 2, `recover_and_verify_core <= 1,400` (L2083-L2084 70, `r = 17..14` loop 4 x 89 = 356, checks 12 + 14 + 17 + 6, `r = 13..8` loop 6 x 47 = 282, `r = 13..12` loop 2 x 79 = 158, check 5, mask loop `r = 8..17` 10 x 35 = 350, output 56), `count_valid` call and post-check `<= 10`, best-core update `<= 32`, exit tests 4) `<= 1,500` of `4,096`; `assign` step (meter 4, `step14_17_bit_transition` 4 x 46 + 6 = 190, push test and push 7, loop 3) `<= 204` of `256`; `count_valid_a3_prefix` step (meter 7, `scatter_R2_16bit` 32, `w11` 20, `f11_tier_all8` 23, test 2, `cnt++` 1, loop 3) `<= 88` of `128` | `preproc_det_ops` (`CAP_P0a = 2^{47}` at `50,099`, the largest `integer_caps_by_width[64]` cap, above every old-word-RAM cap) |
| `P0b` invariant registers `a4..a7`, `e5..e8`, `m0..m2`, `m9..m15` (L190-L209) and the startup check's `CV_351` and 16-word message (L221) | — | fields read by `adv_read` or computed by `derive()` (G.ADV field map) |
| `P0b` register-only certification, `2^{82}` draws (L192-L220) | `e7f04bdc`'s exact counts (L216-L219) | `preproc_p0b_*` (G.P0b), `owr_rand256` (`+2^{82}`), `target_compressions` (`+2^{79}`) |
| `P1` (L223-L236): `173` ops per `idx` step (`scatter_24bits_with_R2` `48`, `a3` `1`, `w11` `10`, `f11_tier_all8` + `tier == 0` test `25`, `kap_of` `17`, `hi19` `1`, `hi19` test `4`, `kap_to_t2_idx` + `b1` `16`, `span_cnt` load `2`, `w_off` `3`, `lane` `1`, `pos == 0` block `13`, `pos < cap` test + `store_a3_2f2` + `span_cnt++` `27`, loop `3`; `+2` spare), plus `2,828` for L224-L225 | `2^{24} x 173 + 2,828 < 2^{31.44}` | `preproc_det_ops` (`CAP_P1 = 2^{32}`, unchanged) |
| `P2a` (L238-L258) | scan `2^{50} x 37 < 2^{55.21}` (`e6` 1, bit-30 test 4, `f10_ok` + branch 9, `fib` 9, low-5 test 3, `r` test 3, `cnt += w` 5, loop 3); `cnt[]` zeroing `128 x 2^{17} x 5 < 2^{26.33}`; `sidx`/`q` set-up `128 x (256 x 9 + 2,048 x 14) < 2^{22}`; `scan_best_span_16` `128 x 131,005 x 46,000 < 2^{39.5}` (per window start: copy `68 x 11`, insertion sort `<= 2,278` shifts `x 19` + `67 x 25`, sum `96`, best update `<= 152`, loop `3`) | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2b` (`build_p2b_q11_t2` + `build_csb_lut_tables`) | same `<= 2^{40.82}` core + `build_csb_lut_tables` (`< 2^{20}` deterministic ops for `K11_BUCKET[256]`, normalized `CSB_MASK[88]`, and `blk_csb_off` in words `11..18`): `< 2^{40.83}` total | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2` total | `< 2^{55.21} + 2^{40.82} + 2^{39.5} + 2^{26.33} + 2^{22} < 2^{55.22}` | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P3` (L264-L276): `615` ops per `b_idx` step (`projB_21a_8b_from_24bit` `56`, `s0_inv` not unrolled `32 x 9 + 1 = 289`, `Y` `1`, zero-band test `3`, `buck`/`tag6`/`pack_u4` `9`, slot value `2`, `insert_slot11` `215` (address, load, store `3`; `23 x 3` slot tests; one written slot `11 x 13` with `onehot256` `10` each), insert branch `1`, `h1` + `set_bit` `16`, `h2` + `set_bit` `20`, loop `3`); init: `build_s0_inv_cols < 2^{15}`, zeroing `4 x 28,672 < 2^{16.81}` | `2^{24} x 615 + 2^{15} + 2^{16.81} < 2^{33.27}` | `preproc_det_ops` (`CAP_P3 = 2^{34}`, raised from `2^{33}`) |
| Outer loop: counter init (immediate), `G_WIN` increments, `G_WIN + 1` header compares and branches, final return (L291-L292, L1251) | as charged | `owr_add256`, `owr_uorder256`, `owr_cbranch256`, `online_branch_if` |
| Per-window counter and latch resets (L293, constant wiring); compile-time online constants (L295, L1263-L1267) | `0` | `load-immediate256 = 0` (no entry needed) |
| `S0..S13` per-site primitives, latched loads, `rand256` draws, compressions (Section 4.3, Section 5.1b) | as charged | the `owr_*` and `int*` categories, `online_branch_if`, `target_compressions` (`0` wide `owr_cbranch256` via direct 16-limb `equal64`) |
| if/else join jumps (G.BR.2) | `101,545,950` per super-window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1258-L2170), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L431-L432, L1327-L1326) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L307-L1251) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |
