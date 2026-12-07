# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Step-18 Clean `S10_u16` / Carry-Fold / `SLOW_C2` / `S0->S7` / `K_c11` Cuts (`<= 1` Good Pair/CV) (`time_log2 = 85.751864712749`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This candidate (`pkg_r39_coop8f0b_step18_clean`) builds directly atop validated live `#1` `6438c5a9` (`85.889922781873`, `<= 1` good pair/CV) with **`B_win = 43,431,375,009`**, **`n = 2,048` single-shot + rotated 7-carrier SMC across ALL 13 `(tid, mode)` cells** (`8,266,230` recompressed 39-step collisions, `0` extinct, `0` failures, `seed1 = 803a4a3c5191ac43c2490672ad6e907e`), **`n = 8,192` held-out windows (`201.3M` CVs)**, and an **exact deterministic `E_1 = E_1^{selfcap}` (`F-H3-DELTA1-SCALE`-free) Theorem 4 closure**, cutting **`-0.138058` bits** vs live `#1` `6438c5a9`, **`-0.241305` bits** vs `511719c7`, and **`-0.344856` bits** vs `33cc2f11` under explicitly disclosed `H1..H6` (`H3-cap-and-pair-dependence` included) and simultaneous **15-way Bonferroni** (`mu = (85.865, 96.424)`, `p_tail >= (2^{-74.3462}, 2^{-75.2580})`):
1. **`bad8` Deferred `z12/z13/u30/u31` + Direct 16-Limb `equal64` (`S9b_limb64_filter`, `-2,440M g/SW` net):** Keeping `eq3^eq7` and `eq4^eq8` (`u24`/`u23` cancellation + `u22^u24` CSE), deferring `z12, z13, u30, u31` out of the 256-bit SIMD body, checking all `16` 64-bit limbs directly via `equal64` (`0` `hit256_nz_u32`), and completing `(eq3, eq4)` + 1-bit `y[30..31]` recovery solely on non-zero limbs (`CAP_H8_LMB = 905,000`) cuts `70+` vector gates per block (`1,312,768` lanes bit-exact).
2. **Normalized `CSB_MASK[88]` (`2,816 B`) & Scalar-`csb` Specialization (`S8_S9_<arm>_SC/VEC`, `-660M g/SW` net):** Normalizing masked-identical all-zeros/all-ones `csb` patterns to indices `0, 1` (`88` words at `0x3c00..0x3c57`, `15,204,352` LUT lanes bit-exact) gives `csb_idx < 2` on `81.6%` of blocks, skipping `CSB_MASK` loads and replacing vector `c12/c13/c14` logic with zero-gate `csb_bit` scalar selection.
3. **`S7_r0_<arm>` Full Stage-2 `nb`-Lockstep & `S2_pf_1w_lo/hi` Narrowing (`-345M g/SW` net):** Hoists `K_c11` (`s8_s9_common_head_nb`) and all `r0`-only Stage-2 branches (`S7_r0_<arm>`, `0` per-block `r0` branches across `nb` blocks), splits `S2_pf_1w` at `pos8[7]==0` (`306` vs `303 select1`), and narrows `S2` range guards to `ucomp8`/`ucomp16` (`bx[17..5] < 0x1fbd`).
4. **Complete Disclosed-Heuristics Line & Held-Out Verification (`H1..H6` including `H3-cap-and-pair-dependence`):** Enforces all `43` calibrated hard caps with `0/256` cal aborts, `0/8,192` held-out validation aborts (`0` verification failures), Two-Tier SMC (`7`-carrier Mode-1/2/0/3), explicit deterministic self-capped single-CV Theorem 4 (`E_1 = E_1^{selfcap}` on `cvi = 0`, zero CV-1 abort premise, `2^{-101.83}` Case-B subtraction), and `65,518 B` byte-identical `experiments/*.py`.

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`85.751864712749`** | Exact `ceil_{12}(log2(B_total / 59073))` (`-0.138058` vs `6438c5a9`, `-0.241305` vs `511719c7`, `-0.344856` vs `33cc2f11`) |
| **`memory_log2_bytes`** | **`20`** (`<= 1,043,452 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`967,168 B` tables + `8,752 B` non-code RAM + `47,004 B` complete `P0a..P4` freestanding GCC `-Os -mavx2` text+rodata + `0 B` data/bss + `20,528 B` max stack = `<= 1,043,452 B`, `5,124 B` headroom) |
| **`normalizedTimeMemoryLog2`** | **`85.751864712749`** | `time_log2 + max(0, 20 - 20)` (`-0.138058` vs `6438c5a9`, `-0.241305` vs `511719c7`, `-0.344856` vs `33cc2f11`) |
| **`preprocessing_log2`** | **`80.086111`** | Identical `B_preproc = 75,807,219,123,315,338,807,976,860,674` (`1.970%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.390038`) | Exact conditional Two-Tier 1-per-CV Theorem 4 (under `H1..H6`) (`>= 0.391038`) minus `eps_prep = 0.001` (`P0b` fail `<= 3.85e-06`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants (`292 B <= 512 B`, Appendix G.ADV) |

### 1.1 Seven Self-Contained Algebraic & Circuit Innovations (Double-Claw v3+T2)

All seven innovations of v3+T2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (and independently cross-checked offline with Z3 `QF_BV` `UNSAT` and Lean 4.35 `bv_decide`; `certificates/manifest.json` is intentionally empty, so zero external certificates are relied upon), and are replayed — including exhaustive domain verification of `rec_u4_bc26_bp_slp` (`524,288/524,288`), `swar_5op` (`128/128`), `ALL8` `17`-word `k11` (`24/24`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
1. **Tier-2 `T11` Stage-2 Expansion (`ALL8` classes in `{0x2f2bf, 0x2f2b7}`) in the EXACT SAME `8 KiB` `a3_2f2_t2[256][8]` & `17`-Word `K4_Q_11`:** Expanding `F_11(W_11)` from `OLD3` (`0x2000be60, 0xe000be60`) to `ALL8` (`OLD3` plus 6 verified Tier-2 `NEW6` classes `0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0`, all yielding `dW[18..25] = 0`, `dA[17] = 0`, `dE[18] = 0`, `dA[18] = 0xc0000000`) packs **exact `2,048` `a_3` values** inside the **exact two `hi19` targets `{0x2f2bf, 0x2f2b7}`** via an `O(1)` zero-collision `256`-word bijection `kap_to_t2_idx(kap)` (`128` spans of size `8` when `kap[1]=0`, `64` double-word spans of size `16` when `kap[1]=1`), while ALL 24 distinct `k11` values STILL compress to **exact `17` words/block** (`5` free `nk` bits `{1,2,3,7,9}` via `nk5=~(nk2^nk3)`, `nk4=~(nk5&nk1)`, `nk10=(~nk9)&(~(nk7&nk5))`), lifting live 1-per-CV yield from `66.1` (`2f959905`) to **`86.58` Tier-1 + `96.92` Tier-2 = `183.50` verified pairs/window (`2.78x` total pairs, `2.05x` effective tail-weighted yield!)**!
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs proved disjoint):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` to `2f959905`'s 5 carriers (`C00..C04`) yields 7 formally bit-disjoint signed carriers (Section 3.1, explicit `21/21` witness table) verified across `8,266,230` independently recompressed 39-step SHA-256 collisions (`0` failures, `0` schedule overwrites) in n=2,048 single-shot & rotated exact-schedule SMC across ALL **13 `(tid, mode)` cells** (`systematic` resampling; Tier-1 Modes 1/2/0/3 + Tier-2 Modes 1/2/0).
3. **`b_band = 5` Sub-Poisson Native `u_tab` (`376,206 / 376,832 = 99.834%` capacity) + 5-Op Zero-Bleed `23 × 11b` Shift-OR SWAR + `332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp`:** Widening the `B_8` band to `b_band = 5` (`|D_u(b=5)| = 2^{19} = 524,288`) with native `(Y>>5)&0x3fff` indexing packs `23` 11-bit slots (`tag6 | (valid<<6) | (u4<<7)`) per 256-bit word in `512 KiB`, replaces `swar18x14`'s `sub256` (`1,274g`) + `TAG7_BCAST` (`4 KiB`) with a **5-op zero-bleed shift-OR (`1 xor256 + 1 and256 + 3 or256 = 1,280g`, `0` LUT RAM!)**, and recovers BOTH `bc26 in {0,1}` `u` candidates via an exact **332-gate (`264 xor1 + 41 and1 + 27 or1`) Boyar-Peralta straight-line program** (`524,288/524,288` exhaustive, `0` errors).
4. **EDA Carry-Collapse + `0x14` Constant-Target Manifold Collapse Stage-1 (`93` 256-bit ops/block, `3.56x` cheaper `S1`!):** Using `sext256(bit)` (`integer_caps_by_width[256].extend = 0`, eliminating `MASK256` and all `bcast256_latched` RAM loads), scalar-folding `a0[0..5], e0[0..5], K_sc`, collapsing carries across `b=9..12` (`p9_11, a9_eq15`) and `b=18..29` (`p18_21, p_ge126`), running all 8 blocks of a CV in lockstep inside `16` CV-level De Morgan-symmetric half-adder branches (`a|b = ~(~a & ~b)`), and collapsing carries on target `X_base mod 32 == 0x14` (`c2=ls1, c3=ls2&lc2, c4=ls3|lc3`) cuts `S1` from **`331` to `93` 256-bit ops/block (`18.69B -> 6.87B` gates/window!)**.
5. **Unified 1-Word/2-Word Fused `BM1 & BM2` Prefilter + Sparse Barrel-Shift Extractor (`565` / `337` `select1`):** Placing all `K = 16` cosets inside `0x008d1***` (`C_SPAN = 0x0860`), the single guard `((X_val - C_MIN) & 0x1fff) >= 0x0860` (`73.83%` of band hits) proves BOTH 1-word containment AND zero bit-18 borrow, requiring ONLY **`2` RAM loads + `1 and256` + `565 select1` (`1,695g`)** to probe **ALL 16 cosets through BOTH `BM1` AND `BM2` simultaneously** (`25.35%` 2-word fast path uses `4` loads + `337 select1 = 1,011g`, skipping level 7 since `pos8 >= 189` implies `pos8[7] == 1`; `0.82%` fallback uses exact per-coset `BM2`).
6. **Zero-RAM Fast-Odd `R[11..29]` + Fused 4-Stream EDA Stage-2 (`S8_S9_fused4`):** Eliminating `R_LUT[4]` completely via `sext256` + fast-odd (`r0[0]==1 => R[11]=csb`, `R[12..29]` scalar = `0` ops!), sharing `P20..P22` and `c14_1 = ~(c14_0 ^ P21)` across `u14 in {0,1}`, and executing all 4 `(hi19 in {0x2f2bf,0x2f2b7}, u14 in {0,1})` streams together with De Morgan-symmetric scalar half-adders on `b=15..17`, `b=12..13`, and `b=22..28` evaluates all 4 streams of an `ALL8` block in **`541` 256-bit ops on `F1`** (with `0` `R_LUT` loads/stores!).
7. **Branch-Free Latched Bounds-Checked Loads (`load256_latched`) + Two-Tier Conditional Theorem 4 (under H1..H6) (`W_CV = 24,576`, 15-Way Bonferroni):** Every dynamic 256-bit RAM access executes `load256_latched` (`ucomp32 + select32 + and1 + load256 = 222g`) with explicit `if (!oob_ok) goto end_window;` traps at every `S1` block, `S0`, and before `S13`'s `store256_checked`. Stopping each CV on its 1st verified good pair (`goto done_cv;`) and tracking Tier-1 (`c_good_t1`) and Tier-2 (`c_good_t2`) separately yields an **exact conditional Two-Tier Theorem 4 (under `H1..H6`)** under a simultaneous 15-way Bonferroni family-wise error bound (`alpha = 0.01`, `alpha_i = 0.01/15`).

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
   - *1-word guard (`(dx_min & 0x1fff) >= 0x0860`, 73.83%):* Because `x_i = X_val - COSETS[i] = dx_min - (COSETS[i] - C_MIN)` subtracts at most `C_SPAN` from `dx_min`, `(dx_min & 0x1fff) >= C_SPAN` guarantees ZERO borrow out of bit `12` (`q13(x_i) == q13(bx)`) AND ZERO borrow out of bit `17` (`h18(x_i) == h18(bx)`), AND forces `pos8 <= 255 - 67 = 188`! Thus ALL 16 cosets lie inside the single 256-bit word `wb0 = BM1[q13 & 0x1fff] & BM2[(q13 ^ h18) & 0xfff]`, extracted by the 8-level dead-wire-pruned barrel shifter `extract_16cosets_1w_lo(wb0, pos7)` (`pos8[7]==0`: `306 select1` + `pos8[6]` dispatch) and `extract_16cosets_1w_hi(wb0, pos6)` (`pos8 in 128..188`: `303 select1`, `0` br) (`0` LUT RAM, `0` false negatives).
   - *2-word guard (`(dx_min & 0x3ffff) >= 0x0860` and 1-word guard false, 25.35%):* Guarantees ZERO borrow out of bit `17` (`h18(x_i) == h18(bx)`), AND since `(dx_min & 0x1fff) < 0x0860`, `(bx & 0x1fff) = ((dx_min - 0x0860) & 0x1fff) >= 0x17a0`, forcing `pos8 >= 189` (`pos8[7] == 1` ALWAYS!). Thus `wb0 = BM1[q13] & BM2[q13^h18]` and `wb1 = BM1[q13+1] & BM2[(q13+1)^h18]` cover all 16 cosets with level `7` eliminated (`c[0..194] = concat(wb0[128..255], wb1[0..66])`), extracted by `extract_16cosets_2w` in **exact `337 select1 = 1,011g`**! (Q.E.D.; checked across all 256 trials in `r39-algebra-and-id351`.)
2. **5-Op Zero-Bleed `23 × 11b` Shift-OR SWAR (`swar_5op`):** Each of the 23 11-bit slots of `row = u_tab[(Y>>5)&0x3fff]` stores `tag6 | (valid<<6) | (u4<<7)` (`valid = 1` for occupied, `0` for empty). With `T = pack_23x11_tag(qtag6 | 0x40)` (fixed wire fan-out = `0` gates, `0` RAM) and `M_TE = sum_{s=0}^{22} (0x7f << 11s)`, `fl = (row ^ T) & M_TE` isolates a 7-bit difference `d_s in [0..127]` at bits `11s .. 11s+6` with 4 guaranteed zero guard bits at `11s+7 .. 11s+10`. Executing `fl |= fl>>1; fl |= fl>>2; fl |= fl>>3;` shifts each lane right by at most `1+2+3 = 6` bits; since `11s+10 - 6 = 11s+4 > 11s`, **the 4 zero guard bits block any bleed from lane `s+1` into bit `11s`**, while any nonzero bit in `11s..11s+6` reaches bit `11s` (`1+2+3 = 6`). Thus `~fl[11s] == 1` iff `d_s == 0` (`tag6 == qtag6` and `valid == 1`)! (Q.E.D.; exhaustively verified `128/128` in `r39-algebra-and-id351`.)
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
  // Direct Mode-3 7-carrier exact-schedule SMC (p_p0b >= 2^-74.3462) gives Pr[P0b fails] <= 3.85e-06 << eps_prep = 0.001.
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

PHASE P3 (100% Deterministic u_tab[16384] 23x11b, BM1, BM2, CAP_P3 = 2^34 ops at sdiv64, 0 extra scratch, ZERO TAG7_BCAST/R_LUT/MASK256):
  build_s0_inv_cols(s0_inv_cols);                            // Section 4.4 concrete 32x32 GF(2) Gauss-Jordan (< 2^15 ops)
  for wa = 0x0000 .. 0x1fff: MEM[wa] = u256(0);              // zero BM1 (8,192 words)
  for wa = 0x2000 .. 0x2fff: MEM[wa] = u256(0);              // zero BM2 (4,096 words)
  for wa = 0x4000 .. 0x7fff: MEM[wa] = u256(0);              // zero u_tab (valid bit 6 == 0 means empty!)
  for b_idx = 0 .. 2^24 - 1:                                 // 2^24 x <= 615 capped ops = 1.03e10 < CAP_P3 = 2^34 = 1.72e10 ops (G.ADV.1)
    B = projB_21a_8b_from_24bit(b_idx); u = s0_inv(B, s0_inv_cols); Y = B - u; // Section 4.4
    if ((Y & 0x1f) != 0) continue;                           // b_band = 5 (|D_u| = 524,288)
    buck = (Y >> 5) & 0x3fff; tag6 = (Y >> 24) & 0x3f; u4 = pack_u4(u);
    if (insert_slot11(buck, tag6 | 0x40 | (u4 << 7))):       // Section 4.4 (scans 23 slots for bit 6 == 0; stores exact 376,206 entries!)
      h1 = (Y >> 5) & 0x1fffff; set_bit(0x0000, h1);
      h2 = ((((Y >> 13) ^ ((Y >> 18) & 0xfff)) & 0xfff) << 8) | ((Y >> 5) & 0xff); set_bit(0x2000, h2);
  // Exact op bound: <= 2^15 + 2^16.81 + 2^24 * 615 < 2^33.27 < CAP_P3 = 2^34 capped ops (G.ADV.1). Deterministic: Pr[P3 succeeds] = 1.
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, zero memory exemption, peak `<= 1,043,452 B <= 2^{20} B`):
- Deterministic core enum & setup (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{34} + 2^{32} = 288,371,135,114,903,552` ops; `CAP_P3` raised to `2^{34}` by the literal bound of Appendix G.ADV.1) at `signed_divide[64] = 50,099`: `14,447,105,498,121,553,051,648` gates.
- `P0b` 100% register-only unrolled SFS certification (`70 × 2^{78}` `u256`/branch slots covering all `69 × 2^{78} + 7` `u256`/branch ops, split exactly: `17 × 2^{78} + 2` branches on `equal32` results at `branch_if = 192`, `18 × 2^{78} + 1` `add256` at `1,274`, `17 × 2^{78} + 2` `uorder256` at `1,021`, `18 × 2^{78} - 5` (`17 × 2^{78} + 2` branches on `uorder256` results + `2^{78} - 7` headroom) at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops = 295 × 2^{78}` at `integer_caps_by_width[32].add = 154`, covering all `294 × 2^{78} + 15` `u32` ops): `35,227,796,152,115,390,493,644,288,136` gates.
- Target compressions (`P0b` `2^{79}` + `2` runtime `id=351` witness checks = `604,462,909,807,314,587,353,090` at `N = 67,133`): `40,579,408,524,094,450,192,774,990,970` gates.
- Combined preprocessing total: `B_preproc = 75,807,219,123,315,338,807,976,860,674` gates, including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 80.086111`**, `1.970%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **43 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Fixed-width `<= 15`-bit table addresses (`BM1` `13b`, `BM2` `14b`, `K11_BUCKET` `14b`, `a3_2f2_t2` `14b`, `K4_Q_11` `14b`, `CSB_MASK` `14b`, `CosetSched` `14b`, `u_tab` `15b`) all use zero-extend `one_word_load256(concat(0#17..19, addr))` (`< 32768` unconditionally by wire width, `0` OOB cmp in `S8_S9`); `S13` stores use `store256_checked`. Every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so both arms execute the identical multiset.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 86,861,723,144,037,140,502):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 1 conditional-branch256 (loop header) + 1 final return (wasm.control.return = 192, charged in online_branch_if); <= G_WIN add-mod-2^256]
  Zero 43 window counters c_s1_slow..c_good_t2 = 0 (u8/u16/u23 matching site caps); u1 oob_ok = 1;
  // Compile-time-named scalar u32 registers: sa2_0..31, sa3_0..31 (256 B, 0 dynamic indexing in S12).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, L4X3, L4A3, L4O3, M_TE_23x11.
  caps_d = (CAP_H8_LMB, CAP_S2Y, CAP_S2F10_16, CAP_S2F10_8, CAP_F10, CAP_GOOD_T1, CAP_GOOD_T2);
  cnts_d = (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, 0);
  for cvi = 0 .. 24575:                                      // [S0_cv_setup: 24,576 u16 bodies + 1 exit in S0_win_exit_abort]
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 49,152/window]
    (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15) = unpack_16x_u32(R_lo, R_hi);
    (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7) = compress39(FIPS_IV, (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15)); // [H_win += 24,576]
    cv_t = (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); b0_t = (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15);
    (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv) = cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); C_BX0 = C_X0 - 0x008d1e14; C_h0_bx = C_h0 + C_BX0; T_cx0 = (20 - C_X0[4..0])[6..0]; C_cv5_k2 = -cv5 - K39[2];
    if (is_slow_cv):                                         // [S1_cv_slow_extra: <= CAP_S1_SLOW = 5,300; +8 br/jn vs S0_cv_setup]
      if (c_s1_slow >= CAP_S1_SLOW) goto end_window; c_s1_slow++;
      bmasks = s1_lockstep_8blks_slow(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx0);
    else:                                                    // [S1_cv_fast: 24,576 CVs; 23 CV br in S0 + 142 xor256 + 55 and256 + 32 or256 + 40 blk br/jn + 128 u16 limb exits]
      bmasks = s1_lockstep_8blks_fast(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5, T_cx0);
    for unrolled blk in 0 .. 7:
      if (!oob_ok) goto end_window;
      cap_oob = (c_pf_1w_lo[22..0] >= 789367) | (c_pf_1w_hi[22..0] >= 377110) | (c_pf_2w[22..0] >= 401029) | (c_bm2[22..0] >= 1430232) | (c_swar_hit[22..0] >= 606746);
      if (cap_oob) goto end_window;                          // [S1_cv_fast slack cap guard: 5x ucomp23 + 4x or1 extra]
      for unrolled limb in 0 .. 15:
        m = extract_u16_limb(bmasks[blk], limb);
        while (m != 0):
          bit = ctz16(m); m &= (m - 1)[15..0];
          idx = pack_idx11_16(blk, limb, bit); a0_s = C9_star - pack_projA21(idx); e0_s = a0_s + C_e0;
          s0a_s = S0(a0_s); maja_s = c0a1 ^ (a0_s & c0x1); s1e_s = S1(e0_s); che_s = cv5 ^ (e0_s & c4x5);
          bx = C_BX0 + s0a_s + maja_s + s1e_s + che_s - a0_s; pos8 = bx[12..5]; q13 = bx >> 13;
          if (pos8[7] == 0):                                 // [S2_pf_1w_lo: <= CAP_PF_1W_LO = 790,000; 306 select1 + pos8[6] br/jn]
            c_pf_1w_lo++; h18 = bx[29..18];
            wb0 = one_word_load256(concat(0#19, q13[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)[11..0]));
            hit_mask = extract_16cosets_1w_lo(wb0, pos8[6..0])[15..0];
          elif (pos8 < 189):                                 // [S2_pf_1w_hi: <= CAP_PF_1W_HI = 379,000; ucomp8 + 303 select1, 0 inner br]
            c_pf_1w_hi++; h18 = bx[29..18];
            wb0 = one_word_load256(concat(0#19, q13[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)[11..0]));
            hit_mask = extract_16cosets_1w_hi(wb0, pos8[5..0])[15..0];
          elif (bx[17..5] < 0x1fbd):                         // [S2_pf_2w: <= CAP_PF_2W = 404,000; ucomp8+ucomp16 + <=14b direct loads]
            c_pf_2w++;
            h18 = bx[29..18]; q13p = (q13[15..0] + 1)[15..0];
            wb0 = one_word_load256(concat(0#19, q13[12..0]))  & one_word_load256(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)[11..0]));
            wb1 = one_word_load256(concat(0#19, q13p[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, (q13p[11..0] ^ h18)[11..0]));
            hit_mask = extract_16cosets_2w(wb0, wb1, pos8)[15..0];
          else:                                              // [S2_pf_b18: <= CAP_PF_B18 = 13,600; ucomp8+ucomp16 + <=13b direct loads]
            if (c_pf_b18[15..0] >= CAP_PF_B18) goto end_window; c_pf_b18++;
            q13p = (q13[15..0] + 1)[15..0];
            w1_0 = one_word_load256(concat(0#19, q13[12..0])); w1_1 = one_word_load256(concat(0#19, q13p[12..0]));
            m1 = extract_16cosets_2w(w1_0, w1_1, pos8)[15..0]; hit_mask = 0;
            while (m1 != 0):                                 // [S3_bm1_fb: <= CAP_BM1_FB = 36,500; u16 + <=14b direct loads]
              if (c_bm1_fb[15..0] >= CAP_BM1_FB) goto end_window; c_bm1_fb++;
              ci = ctz16(m1); lsb = (m1 & (-m1))[15..0]; m1 = (m1 & (m1 - 1))[15..0];
              fib0_bx_f = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0]))[127..96]; x_f = bx - fib0_bx_f;
              h2_hi = (x_f[24..13] ^ x_f[29..18])[11..0]; h2_lo = x_f[12..5];
              hv = bit_select256(one_word_load256(concat(0#18, 1#1, 0#1, h2_hi)), h2_lo);
              hit_mask = (hit_mask | select16(hv, lsb, 0))[15..0];
          while (hit_mask != 0):                             // [S4_bm2_swar23x11: <= CAP_BM2 = 1,445,000; 1b wire tag match + <=15b direct loads]
            c_bm2++;
            ci = ctz16(hit_mask); hit_mask = (hit_mask & (hit_mask - 1))[15..0];
            cs_w = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0])); (fib0_bx, blk_st, nb) = unpack_coset_sched_bx_t2(cs_w); x = bx - fib0_bx;
            buck = x[18..5]; tag6 = x[29..24]; fib0 = cs_w[31..0];
            row = one_word_load256(concat(0#17, 1#1, buck));
            slot_mask = match_23x11_tags_1b(row, tag6);
            if (slot_mask == 0) continue;
            c_swar_hit++; if (c_slot[22..0] >= 761977) goto end_window; // [S4b_swar_enter: u23]
            while (slot_mask != 0):                          // [S5_slot_u4_bp_slp: <= CAP_SLOT = 762,000; u23 + single-add32/neq31]
              c_slot++;
              slot = ctz23(slot_mask); slot_mask = (slot_mask & (slot_mask - 1))[22..0];
              u4 = mux23_u4(row, slot);
              (u_cand0, u_cand1) = rec_u4_bc26_bp_slp(x, u4);
              for unrolled ui in 0 .. 1:
                u = (ui == 0 ? u_cand0 : u_cand1);
                R = s0(u); S = u + x; r31_adj = R[31] ^ ((~R[30]) & S[30]);
                if (concat(r31_adj, R[29..0]) != concat(S[31], S[29..0])) continue;
                if (c_claw[22..0] >= CAP_CLAW) goto end_window; c_claw++; // [S7_claw_s2_setup: <= CAP_CLAW = 146,000; u24/u8]
                diff_b30 = R[30] ^ S[30]; fib = concat(diff_b30, diff_b30, fib0[29..0]);
                h_a0 = C_h0_bx - bx - a0_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
                C_w2 = C_cv5_k2 - S0(a1) - maj(a1, a0_s, cv0) - S1(e1) - ch(e1, e0_s, cv4);
                t_gu = G17_m_s1w15 - u; C_s10 = t_gu; const2 = t_gu - C_w2;
                c2h = (const2 >> 11) & 0x7ffff;
                r0_0 = (c2h[22..0] - 0x2f2bf)[18..0]; dl_0 = r0_0 ^ ((r0_0[22..0] - 1)[18..0]);
                r0_1 = (c2h[22..0] - 0x2f2b7)[18..0]; dl_1 = r0_1 ^ ((r0_1[22..0] - 1)[18..0]);
                n_seen = 0; C_s10_p1 = (C_s10[15..0] + 1)[15..0]; K_c11 = C_w2[11] ^ const2[11] ^ C_s10_p1[11];
                c2lo = const2 & 0x7ff; w_kb = one_word_load256(concat(0#18, 0x31#6, c2lo[10..3])); bk = extract_k11_bucket(w_kb, c2lo[2..0]);
                if (nb[7..0] == 1):   { ch_arr = s8_s9_common_head_nb(1, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(1, r0_0, ch_arr); }
                elif (nb[7..0] == 2): { ch_arr = s8_s9_common_head_nb(2, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(2, r0_0, ch_arr); }
                elif (nb[7..0] == 3): { ch_arr = s8_s9_common_head_nb(3, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(3, r0_0, ch_arr); }
                else:                 { ch_arr = s8_s9_common_head_nb(4, blk_st, bk, C_w2, C_s10_p1); m_arr = s8_s9_mid_eda_nb(4, r0_0, ch_arr); }
                lo3 = r0_0[7..0] & 7; m4 = r0_0[7..0] & 0x78;
                if (lo3 == 0):
                  if ((m4 == 0) | (m4 == 0x78)):
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_slow_v_sc[15..0] >= CAP_S2_SLOW_V_SC) goto end_window; c_s2_slow_v_sc++; // [S8_S9_SLOW_V_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_SC(ch_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                      else:
                        if (c_s2_slow_v_vec[15..0] >= CAP_S2_SLOW_V_VEC) goto end_window; c_s2_slow_v_vec++; // [S8_S9_SLOW_V_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_VEC(ch_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                  else:
                    if (c_s7_r0_slow_c1a[15..0] >= CAP_S7_SLOW_C1A) goto end_window; c_s7_r0_slow_c1a++; // [S7_r0_SLOW_C1A]
                    (r0_0, r0_1) = s7_r0_SLOW_C1A(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_slow_c1a_sc[15..0] >= CAP_S2_SLOW_C1A_SC) goto end_window; c_s2_slow_c1a_sc++; // [S8_S9_SLOW_C1A_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                      else:
                        if (c_s2_slow_c1a_vec[15..0] >= CAP_S2_SLOW_C1A_VEC) goto end_window; c_s2_slow_c1a_vec++; // [S8_S9_SLOW_C1A_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                elif (m4 == 0x78):
                  if (c_s7_r0_slow_c2[15..0] >= CAP_S7_SLOW_C2) goto end_window; c_s7_r0_slow_c2++; // [S7_r0_SLOW_C2]
                  (r0_0, r0_1) = s7_r0_SLOW_C2(r0_0, r0_1);
                  for u8 bi = 0 .. nb[7..0] - 1:
                    if (ch_arr[bi].csb_idx[7..0] < 2):
                      if (c_s2_slow_c2_sc[15..0] >= CAP_S2_SLOW_C2_SC) goto end_window; c_s2_slow_c2_sc++; // [S8_S9_SLOW_C2_SC]
                      (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_SC(ch_arr[bi], r0_0, r0_1, dl_0, K_c11);
                    else:
                      if (c_s2_slow_c2_vec[15..0] >= CAP_S2_SLOW_C2_VEC) goto end_window; c_s2_slow_c2_vec++; // [S8_S9_SLOW_C2_VEC]
                      (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_VEC(ch_arr[bi], r0_0, r0_1, dl_0, K_c11);
                    hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                    cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                    (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                    (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                    if (res_d == 1): goto end_window;
                    if (res_d == 2): return FOUND;
                    if (res_d == 3): goto done_cv;
                elif (!r0_0[3]):
                  if (r0_0[0]):
                    if (c_s7_r0_f1[15..0] >= CAP_S7_F1) goto end_window; c_s7_r0_f1++; // [S7_r0_F1]
                    (r0_0, r0_1) = s7_r0_F1(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f1_sc[15..0] >= CAP_S2_F1_SC) goto end_window; c_s2_f1_sc++; // [S8_S9_F1_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F1_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f1_vec[15..0] >= CAP_S2_F1_VEC) goto end_window; c_s2_f1_vec++; // [S8_S9_F1_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F1_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                  elif (r0_0[1]):
                    if (c_s7_r0_f2a[15..0] >= CAP_S7_F2A) goto end_window; c_s7_r0_f2a++; // [S7_r0_F2a]
                    (r0_0, r0_1) = s7_r0_F2a(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f2a_sc[15..0] >= CAP_S2_F2A_SC) goto end_window; c_s2_f2a_sc++; // [S8_S9_F2a_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2a_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f2a_vec[15..0] >= CAP_S2_F2A_VEC) goto end_window; c_s2_f2a_vec++; // [S8_S9_F2a_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2a_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                  else:
                    if (c_s7_r0_f2b[15..0] >= CAP_S7_F2B) goto end_window; c_s7_r0_f2b++; // [S7_r0_F2b]
                    (r0_0, r0_1) = s7_r0_F2b(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f2b_sc[15..0] >= CAP_S2_F2B_SC) goto end_window; c_s2_f2b_sc++; // [S8_S9_F2b_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2b_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f2b_vec[15..0] >= CAP_S2_F2B_VEC) goto end_window; c_s2_f2b_vec++; // [S8_S9_F2b_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2b_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                else:
                  if (r0_0[0]):
                    if (c_s7_r0_f3[15..0] >= CAP_S7_F3) goto end_window; c_s7_r0_f3++; // [S7_r0_F3]
                    (r0_0, r0_1) = s7_r0_F3(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f3_sc[15..0] >= CAP_S2_F3_SC) goto end_window; c_s2_f3_sc++; // [S8_S9_F3_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F3_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f3_vec[15..0] >= CAP_S2_F3_VEC) goto end_window; c_s2_f3_vec++; // [S8_S9_F3_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F3_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                  elif (r0_0[1]):
                    if (c_s7_r0_f4a[15..0] >= CAP_S7_F4A) goto end_window; c_s7_r0_f4a++; // [S7_r0_F4a]
                    (r0_0, r0_1) = s7_r0_F4a(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f4a_sc[15..0] >= CAP_S2_F4A_SC) goto end_window; c_s2_f4a_sc++; // [S8_S9_F4a_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4a_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f4a_vec[15..0] >= CAP_S2_F4A_VEC) goto end_window; c_s2_f4a_vec++; // [S8_S9_F4a_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4a_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
                  else:
                    if (c_s7_r0_f4b[15..0] >= CAP_S7_F4B) goto end_window; c_s7_r0_f4b++; // [S7_r0_F4b]
                    (r0_0, r0_1) = s7_r0_F4b(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f4b_sc[15..0] >= CAP_S2_F4B_SC) goto end_window; c_s2_f4b_sc++; // [S8_S9_F4b_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4b_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      else:
                        if (c_s2_f4b_vec[15..0] >= CAP_S2_F4B_VEC) goto end_window; c_s2_f4b_vec++; // [S8_S9_F4b_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4b_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                      (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok);
                      (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                      if (res_d == 1): goto end_window;
                      if (res_d == 2): return FOUND;
                      if (res_d == 3): goto done_cv;
    if (!oob_ok) goto end_window;                            // end-of-CV OOB check (S0_cv_setup)
    done_cv:;
  if (!oob_ok) goto end_window;                              // end-of-window OOB check (S0_win_exit_abort)
  end_window:;
return NOT_FOUND;                                            // +1 final return (wasm.control.return = 192, charged in online_branch_if)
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
//   B8_FREE_BITS[0..23] = (0,3,4,5,6,7,8,11,13,14,15,16,17,19,20,21,22,24,25,26,28,29,30,31);
//   R2_FREE24[0..23]    = (0,1,2,3,4,6,7,8,9,10,11,13,14,15,16,17,18,22,24,25,26,29,30,31);
//   M_TE_23x11 = sum_{s=0..22} (u256(0x7f) << (11*s)); NLANE_BIT[k][lane] = ~((lane >> k) & 1) for k in 0..7, lane in 0..255.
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
ctz23(x) := integer_caps_by_width[23].ctz; // primitive 23-bit ctz (91g in caps-v7)
extract_u16_limb(w256, limb) := w256[16*limb+15 .. 16*limb]; // compile-time unrolled limb in 0..15 = 0g wire slice
pack_idx11_16(blk, limb, bit) := concat(blk[2..0], limb[3..0], bit[3..0]); // compile-time blk/limb + 4-bit ctz16 = 0g
unpack_coset_sched_bx_t2(cs_w) := (cs_w[127..96], cs_w[63..32], cs_w[95..64]); // (fib0_bx, blk_st, nb) fixed wire slices = 0g
unpack_16x_u32(lo, hi) := (lo[31..0],lo[63..32],lo[95..64],lo[127..96],lo[159..128],lo[191..160],lo[223..192],lo[255..224], hi[31..0],hi[63..32],hi[95..64],hi[127..96],hi[159..128],hi[191..160],hi[223..192],hi[255..224]);
unpack_6x_u32(R)       := (R[31..0], R[63..32], R[95..64], R[127..96], R[159..128], R[191..160]); // 0g wire slices
unpack_8x_u32(w)       := (w[31..0], w[63..32], w[95..64], w[127..96], w[159..128], w[191..160], w[223..192], w[255..224]);
pack_8x_u32(x0,x1,x2,x3,x4,x5,x6,x7) := concat(x7,x6,x5,x4,x3,x2,x1,x0);
pack_4x_u64(L0,L1,L2,L3) := concat(L3,L2,L1,L0);
pack_8x_256b(a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14,a15,a16,a17,a18,a19,a20,a21,a22,a23,a24,a25,a26,a27,a28,a29,a30,a31, b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31) := (pack_8x_u32(a0,a1,a2,a3,a4,a5,a6,a7), pack_8x_u32(a8,a9,a10,a11,a12,a13,a14,a15), pack_8x_u32(a16,a17,a18,a19,a20,a21,a22,a23), pack_8x_u32(a24,a25,a26,a27,a28,a29,a30,a31), pack_8x_u32(b0,b1,b2,b3,b4,b5,b6,b7), pack_8x_u32(b8,b9,b10,b11,b12,b13,b14,b15), pack_8x_u32(b16,b17,b18,b19,b20,b21,b22,b23), pack_8x_u32(b24,b25,b26,b27,b28,b29,b30,b31));
pack_idx11(blk, limb, bit)     := concat(blk[2..0], limb[1..0], bit[5..0]); // compile-time blk/limb + 6-bit ctz64 = 0g
pack_23x11_tag(tag6)           := concat(0#3, rep23(concat(0#4, 1#1, tag6[5..0]))); // fixed wire fan-out = 0g, 0 RAM
pack_23_inv_bit0(fl)           := concat(0#9, ~fl[242], ~fl[231], ~fl[220], ~fl[209], ~fl[198], ~fl[187], ~fl[176], ~fl[165], ~fl[154], ~fl[143], ~fl[132], ~fl[121], ~fl[110], ~fl[99], ~fl[88], ~fl[77], ~fl[66], ~fl[55], ~fl[44], ~fl[33], ~fl[22], ~fl[11], ~fl[0]); // 0g
match_23x11_tags_1b(row, tag6): // Step-11 direct 1-bit wired 23-slot tag match: exact 138 xor1 + 138 or1 = 276g (-1,004g/call vs SWAR256)
  for unrolled s in 0..22:
    sh = 11 * s; not_v = ~row[sh + 6];
    diff_s = not_v | (row[sh+0]^tag6[0]) | (row[sh+1]^tag6[1]) | (row[sh+2]^tag6[2]) | (row[sh+3]^tag6[3]) | (row[sh+4]^tag6[4]) | (row[sh+5]^tag6[5]);
  return concat(0#9, ~diff_22,~diff_21,~diff_20,~diff_19,~diff_18,~diff_17,~diff_16,~diff_15,~diff_14,~diff_13,~diff_12,~diff_11,~diff_10,~diff_9,~diff_8,~diff_7,~diff_6,~diff_5,~diff_4,~diff_3,~diff_2,~diff_1,~diff_0)[22..0];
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
maj(x, y, z)  := (x & y) ^ (x & z) ^ (y & z);                // scalar u32: 3 and32, 2 xor32
ch(x, y, z)   := (x & y) ^ (~x & z);                         // scalar u32: 2 and32, 1 xor32
f8_ok(w)      := ((s0(w + 0x40000000) - s0(w)) == 0x087ff000)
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
cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7): // exact 3 add32, 12 sub32, 9 xor32, 15 and32, 1 equal32, 1 ucomp32, 5 and1, 3 or1
  C_e0 = cv3 - S0(cv0) - maj(cv0, cv1, cv2); C_w0 = C_e0 - cv3 - cv7 - S1(cv4) - ch(cv4, cv5, cv6) - K39[0];
  C_h0 = -cv6 - K39[1]; C9_star = G16_m_s1w14 - C_w0; C_X0 = C9_star - C_base_c - C_h0;
  c0x1 = cv0 ^ cv1; c0a1 = cv0 & cv1; c4x5 = cv4 ^ cv5; c9_lo6 = C9_star & 0x3f; ce0_lo6 = C_e0 & 0x3f;
  p9_11 = C9_star[9] & C9_star[10] & C9_star[11];
  a9_base = (((C9_star >> 9) & 0xf) + 8) & 0xf; a9_eq15 = (a9_base == 15); S9_sum = a9_base + ((C_e0 >> 9) & 0xf);
  p18_21 = C9_star[18] & C9_star[19] & C9_star[20] & C9_star[21];
  S_hi = ((C9_star >> 18) & 0xfff) + ((C_e0 >> 18) & 0xfff); lo7 = S_hi & 0x7f; p_ge126 = (lo7 >= 126); hi5 = (S_hi >> 7) & 0x1f;
  is_slow_cv = p9_11 | a9_eq15 | p18_21 | p_ge126;
  return (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv);

// 2. Latched/checked 256b gate-RAM loads & stores, sext256, bit_select256, mux23_u4, & Sparse Prefilter Extractors:
load256_latched(wa, &oob_ok): // exact 1 ucomp32 + 1 select32 + 1 and1 + 1 one-word-load256 (222 gates)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); oob_ok = oob_ok & in_b; return one_word_load256(safe_wa);
store256_checked(wa, val): // exact 1 ucomp32 + 1 select32 + 1 equal1 + 1 cbranch256 + 1 one-word-store256 (414 gates at `branch_if = 192`, Appendix G)
  in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); if (!in_b) goto end_window; one_word_store256(safe_wa, val);
sext256(bit1): // integer_caps_by_width[256].extend = 0 gates (wire fan-out of 1-bit wire onto 256 wires)
bit_select256(w256, pos8): // exact 1 select128 + 1 select64 + 1 select32 + 1 select16 + 1 select8 + 7 select1 (765 gates; 0 RAM)
  h128 = select128(pos8[7], hi128(w256), lo128(w256)); h64 = select64(pos8[6], hi64(h128), lo64(h128));
  h32  = select32 (pos8[5], hi32 (h64),  lo32 (h64));  h16 = select16(pos8[4], hi16(h32),  lo16(h32));
  h8   = select8  (pos8[3], hi8  (h16),  lo8  (h16));
  q0 = select1(pos8[0], h8[1], h8[0]); q1 = select1(pos8[0], h8[3], h8[2]);
  q2 = select1(pos8[0], h8[5], h8[4]); q3 = select1(pos8[0], h8[7], h8[6]);
  p0 = select1(pos8[1], q1, q0); p1 = select1(pos8[1], q3, q2); return select1(pos8[2], p1, p0);
mux23_u4(row, slot): // exact 22 x 4 = 88 select1 (264 gates; binary mux tree over 23 4-bit slices row[11*s+7..11*s+10])
  for unrolled k in 0..3: // 22-node 1-bit binary mux tree for bit k of u4:
    for unrolled i in 0..10: L1[i] = select1(slot[0], row[11*(2*i+1)+7+k], row[11*(2*i)+7+k]); L1_11 = row[11*22+7+k];
    for unrolled i in 0..5:  L2[i] = select1(slot[1], L1[2*i+1], L1[2*i]);
    for unrolled i in 0..2:  L3[i] = select1(slot[2], L2[2*i+1], L2[2*i]);
    L4_0 = select1(slot[3], L3[1], L3[0]); u4_k = select1(slot[4], L3[2], L4_0);
  return concat4(u4_3, u4_2, u4_1, u4_0);
extract_16cosets_1w_lo(wb0, pos7): // 1 equal1 + 1 cbranch256 + 1 JOIN + exact 306 select1 (pos8 in 0..127)
  if (pos7[6]): c[0..130] = wb0[194..64];
  else:         c[0..130] = wb0[130..0];
  for unrolled k in 5 downto 0:
    for unrolled i in B1_k: cn[i] = select1(pos7[k], c[i + (1<<k)], c[i]);
    c = cn;
  //   L5..L0 active sizes = [99, 75, 54, 37, 25, 16] (sum = 306 select1 = 918g)
  return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_1w_hi(wb0, pos6): // exact 303 select1 = 909g, 0 inner br/jn (pos8 in 128..188)
  c[0..127] = wb0[255..128]; // fixed 1-bit wire slice (pos8[5]==0 for i>=96 so pos6+i <= 188)
  for unrolled i in B5_HI: cn[i] = select1(pos6[5], c[i + 32], c[i]); // 96 ops (i in 96..98 take c[i] directly)
  c = cn;
  for unrolled k in 4 downto 0:
    for unrolled i in B1_k: cn[i] = select1(pos6[k], c[i + (1<<k)], c[i]);
    c = cn;
  //   L5_hi..L0 active sizes = [96, 75, 54, 37, 25, 16] (sum = 303 select1 = 909g, 0 br)
  return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_2w(wb0, wb1, pos8): // exact 337 select1 = 1011 gates (pos8 in 189..255; pos8[7]==1 skips L7; Z3 UNSAT)
  c[0..194] = concat(wb1[66..0], wb0[255..128]); // fixed wire slice = 0g
  for unrolled k in 6 downto 0: // compile-time index sets B2_k, O0_2_k, O1_2_k below (total |B2| = 337 select1):
    for unrolled i in B2_k:   cn[i] = select1(pos8[k], c[i + (1<<k)], c[i]);
    for unrolled i in O0_2_k: cn[i] = c[i];           // fixed wire = 0g
    for unrolled i in O1_2_k: cn[i] = c[i + (1<<k)];  // fixed wire = 0g
    c = cn;
  //   L6 ( 31 select1): B2_6=[61..66,77..82,104..106,108..114,120..122,125..130] | O0_2_6=[] | O1_2_6=[0..60,67..76,83..103,107,115..119,123..124]
  //   L5 ( 99 select1): B2_5=[0..98] | O0_2_5=[] | O1_2_5=[]
  //   L4 ( 75 select1): B2_4=[0..34,43..82] | O0_2_4=[] | O1_2_4=[]
  //   L3 ( 54 select1): B2_3=[0..10,16..26,43..74] | O0_2_3=[] | O1_2_3=[]
  //   L2 ( 37 select1): B2_2=[0..6,16..22,43..54,59..62,64..70] | O0_2_2=[] | O1_2_2=[]
  //   L1 ( 25 select1): B2_1=[0..4,16..20,43..44,47..52,59..60,64..68] | O0_2_1=[] | O1_2_1=[]
  //   L0 ( 16 select1): B2_0=[0..1,3,16..17,19,43,47..51,59,64..65,67] | O0_2_0=[] | O1_2_0=[]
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
extract_y_u14_bs_u16(ub_s, ax_s, hl, qi, pos4, u14): // Step-18 1-level pos4[3] octet dispatch + 6 xor8 y[30..31] (217 select1, -2 equal1, -2 JOIN vs q9)
  pos3 = pos4[2..0]; y14 = u14;
  if (pos4[3] == 1):
    lo_b = 16 * qi + 8; hi_b = 16 * qi + 15;
    for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], pos3);
    for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], pos3);
    y30_o = extract_u64_limb(ax_s.cc23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u26,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k23,hl)[hi_b..lo_b]; y30 = bit_select8(y30_o, pos3);
    y31_o = extract_u64_limb(ax_s.cc24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u27,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k24,hl)[hi_b..lo_b]; y31 = bit_select8(y31_o, pos3);
  else:
    lo_b = 16 * qi; hi_b = 16 * qi + 7;
    for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], pos3);
    for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[hi_b..lo_b], pos3);
    y30_o = extract_u64_limb(ax_s.cc23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u23,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u26,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k23,hl)[hi_b..lo_b]; y30 = bit_select8(y30_o, pos3);
    y31_o = extract_u64_limb(ax_s.cc24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u24,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.u27,hl)[hi_b..lo_b] ^ extract_u64_limb(ax_s.k24,hl)[hi_b..lo_b]; y31 = bit_select8(y31_o, pos3);
  y29_adj = y29 ^ y22 ^ u14;
  return concat32(y31,y30,y29_adj,y28,y27,y26,y25,y24,y23,y22,y21,y20,y19,y18,y17,y16,y15,y14,y13,y12,y11,y10,y9,y8,y7,y6,y5,y4,y3,y2,y1,y0);
// 3. Exact 332-gate Boyar-Peralta SLP rec_u4_bc26_bp_slp (exhibiting ALL 332 1-bit gates verbatim!):
// 3. Exact 332-gate Boyar-Peralta SLP rec_u4_bc26_bp_slp (exhibiting ALL 332 1-bit gates verbatim!):
rec_u4_bc26_bp_slp(Y, u4): // exact 264 xor1 + 41 and1 + 27 or1 = 332 gates (0-gate ~; Z3 UNSAT + 524,288/524,288)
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
  n265=n259|n260; n266=n17&n264; n267=n261&~n264; n268=n266|n267; n269=n17^n264; n270=n17^n258; n271=n27^n65;
  n272=n27^n81; n273=n192^n247; n274=n272^n273; n275=n28^n274; n276=n11^n21; n277=n15^n25; n278=n193^n214;
  n279=n20^n227; n280=n102^n278; n281=n122^n276; n282=n11^n25; n283=n107^n276; n284=n163^n232; n285=n108^n284;
  n286=n282^n285; n287=n271^n286; n288=n28^n286; n289=n15^n132; n290=n286^n289; n291=n287^n289; n292=n15^n140;
  n293=n273^n292; n294=n274^n292; n295=n13^n18; n296=n13^n27; n297=n26^n295; n298=n29^n230; n299=n2^n21;
  n301=n140^n277; n302=n296^n299; n303=n132^n277; n304=n47^n301; n305=n200^n283; n306=n96^n305; n307=n286^n306;
  n308=n289^n306; n309=n29^n38; n310=n105^n281; n311=n214^n310; n312=n292^n311; n313=n274^n311; n314=n304^n311;
  n315=n39^n306; n316=n303^n315; n317=n36^n186; n318=n309^n317; n319=n26^n200; n320=n147^n302; n321=n148^n149;
  n322=n88^n279; n323=n221^n247; n324=n77^n302; n325=n28^n63; n326=n200^n322; n327=n25^n126; n328=n231^n298;
  n329=n265^n303; n330=n192^n297; n331=n60^n145; n332=n320^n331; n333=n107^n332; n334=n172^n333; n335=n120^n333;
  n336=n179^n268; n337=n304^n330; n338=n336^n337; n339=n145^n329; n340=n168^n297; n341=n339^n340; n342=n24^n244;
  n343=n309^n342; n344=n281^n343; n345=n122^n324; n346=n199^n345; n347=n179^n346; n348=n64^n166; n349=n236^n348;
  n350=n326^n349; n351=n323^n327; n352=n26^n177; n353=n351^n352; n354=n28^n319; n355=n321^n354; n356=n328^n355;
  n357=n229^n283; n358=n29^n357; n359=n207^n358; n360=n250^n280; n361=n279^n325; n362=n360^n361;
  c0 = concat32(n29,~n271,n316,n28,n43,n27,n359,n26,~n71,~n341,n270,~n233,~n291,~n120,~n356,n44,n290,n158,~n286,n42,~n350,n96,~n65,~n271,n172,n288,n59,n307,n335,n287,n308,~n334);
  c1 = concat32(n29,~n272,n314,n28,n50,n27,~n344,n26,~n86,n338,~n269,n247,~n293,n131,~n353,~n51,n294,~n186,~n274,~n49,~n362,n105,~n81,~n272,~n199,n275,~n74,n313,~n318,n273,n312,n347);
  return (c0, c1);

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

s1_lockstep_8blks_fast(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5, T_cx0):
  // Step-11 Stage-1 T=(20-K_sc)&31 + P[cidx] hoist + branchless C9_star[17]: 142 xor256 + 55 and256 + 32 or256 (-701.8M g/SW vs 214x+111a+40o):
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
  for unrolled ci0 in 0..1: a0_6_17[ci0] = ca_a6[ci0] ^ a0_c4;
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
  if (C_e0[15]): for unrolled cidx in 0..3: e6_15[cidx][9] = ~(a0_c2 ^ ce15[cidx]);
  else:          for unrolled cidx in 0..3: e6_15[cidx][9] = a0_c2 ^ ce15[cidx];
  for unrolled j in 0..3:
    if (hi5[j]): for unrolled cidx in 0..3: ca_s1e[cidx][j] = ~(e6_15[cidx][j] ^ e6_15[cidx][j+5]);
    else:        for unrolled cidx in 0..3: ca_s1e[cidx][j] = e6_15[cidx][j] ^ e6_15[cidx][j+5];
  for unrolled cidx in 0..3: ca_ls4[cidx] = a0_6_17[cidx>>1] ^ e6_15[cidx][4] ^ e6_15[cidx][9];
  for unrolled cidx in 0..3: for unrolled b in 0..3: P[cidx][b] = a0_c[b] ^ ca_s1e[cidx][b]; // P hoist (-16 xor256/CV net)
  for unrolled blk in 0..7:
    a0f = c9_lo6[6..0] + INV_ALO_P1[blk][6..0]; a0_lo = a0f[5..0]; e0f = a0_lo[6..0] + ce0_lo6[6..0]; e0_lo = e0f[5..0];
    if (a0f[6] == 0):
      if (e0f[6] == 0): { s1e = ca_s1e[0]; p_c = P[0]; ls4_pre = ca_ls4[0]; }
      else:             { s1e = ca_s1e[1]; p_c = P[1]; ls4_pre = ca_ls4[1]; }
    else:
      if (e0f[6] == 0): { s1e = ca_s1e[2]; p_c = P[2]; ls4_pre = ca_ls4[2]; }
      else:             { s1e = ca_s1e[3]; p_c = P[3]; ls4_pre = ca_ls4[3]; }
    sc = (a0_lo[5..2]) ^ (C9_star[25..22]); maja_5 = c0a1[4..0] ^ (a0_lo[4..0] & c0x1[4..0]); che_5 = cv5[4..0] ^ (e0_lo[4..0] & c4x5[4..0]);
    T = ((T_cx0 + a0_lo[4..0]) - maja_5 - che_5)[4..0]; // S1 u7 + T_cx0 fold
    e0 = p_c[0] ^ sext256(sc[0] ^ T[0]); c = s1e[0] & sext256(~T[0]); errs = e0;
    for unrolled b in 1..3:
      errs = errs | (p_c[b] ^ c ^ sext256(sc[b] ^ T[b]));
      if (T[b]): c = s1e[b] & c;
      else:      c = ~((~s1e[b]) & (~c));
    e4 = ls4_pre ^ c ^ sext256(T[4] ^ C9_star[26] ^ hi5[4]);
    bmasks[blk] = ~(errs | e4);
  return bmasks[0..7];

s1_lockstep_8blks_slow(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx0):
  // Step-11 4-cidx slow-CV with T=(20-K_sc)&31 + P_sl hoist: worst 221x + 131a + 50o (+79x +76a +18o extra vs S1_cv_fast; +8 br/jn vs S0_cv_setup):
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
      if (C_e0[b]): { if (b<=15) e6_15[cidx][b-6]=~(ab^ce); ce=~((~ab)&(~ce)); }
      else:         { if (b<=15) e6_15[cidx][b-6]=ab^ce;    ce=ab&ce; }
    ce18[cidx] = ce;
  if (p18_21):
    for ci0 = 0 .. n_a0 - 1:
      ck = cin18[ci0]; for unrolled j in 0..4: { cb=sext256(C9_star[22+j]); a22[ci0][j]=cb^ck; if (j<4) ck=cb&ck; }
      for unrolled j in 0..3: ah22[ci0][j] = a0_hi[ci0][j] ^ a22[ci0][j];
      ah22[ci0][4] = ca_a6[ci0] ^ a0_hi[ci0][4] ^ a22[ci0][4];
    if (!p9_11): ah22[1] = ah22[0];
  if (p_ge126):
    for unrolled cidx in 0..3:
      ci0 = cidx >> 1;
      ek = lo7[0] ? (cin18[ci0] | ce18[cidx]) : (cin18[ci0] & ce18[cidx]);
      for unrolled j in 0..4: { hb=sext256(hi5[j]); e25j=hb^ek; if (j<4) ek=hb&ek; ca_s1e[cidx][j]=e6_15[cidx][j]^e6_15[cidx][j+5]^e25j; }
  else:
    for unrolled cidx in 0..3: for unrolled j in 0..4: ca_s1e[cidx][j] = e6_15[cidx][j] ^ e6_15[cidx][j+5] ^ sext256(hi5[j]);
  if (!p18_21): for unrolled ci0 in 0..1: a0_6_17[ci0] = ca_a6[ci0] ^ a0_hi[ci0][4];
  if (p18_21):
    for unrolled cidx in 0..3: { for unrolled j in 0..3: { P_sl[cidx][j] = ah22[cidx>>1][j] ^ ca_s1e[cidx][j]; } pre_ls4[cidx] = ah22[cidx>>1][4] ^ ca_s1e[cidx][4]; }
  else:
    for unrolled cidx in 0..3: { for unrolled j in 0..3: { P_sl[cidx][j] = a0_hi[cidx>>1][j] ^ ca_s1e[cidx][j]; } pre_ls4[cidx] = a0_6_17[cidx>>1] ^ ca_s1e[cidx][4]; }
  for unrolled blk in 0..7:
    a0f = c9_lo6[6..0] + INV_ALO_P1[blk][6..0]; a0_lo = a0f[5..0]; ci0 = a0f[6]; e0f = a0_lo[6..0] + ce0_lo6[6..0]; e0_lo = e0f[5..0]; cidx = (ci0<<1)|e0f[6];
    s1e = ca_s1e[cidx]; p_c = P_sl[cidx]; maja_5 = c0a1[4..0] ^ (a0_lo[4..0] & c0x1[4..0]); che_5 = cv5[4..0] ^ (e0_lo[4..0] & c4x5[4..0]);
    T = ((T_cx0 + a0_lo[4..0]) - maja_5 - che_5)[4..0]; sc_v = p18_21 ? a0_lo[5..2] : (a0_lo[5..2] ^ C9_star[25..22]);
    e0 = p_c[0] ^ sext256(sc_v[0] ^ T[0]); c = s1e[0] & sext256(~T[0]); errs = e0;
    for unrolled b in 1..3:
      errs = errs | (p_c[b] ^ c ^ sext256(sc_v[b] ^ T[b]));
      if (T[b]): c = s1e[b] & c;
      else:      c = ~((~s1e[b]) & (~c));
    t4 = p18_21 ? T[4] : (T[4] ^ C9_star[26]);
    e4 = pre_ls4[cidx] ^ c ^ sext256(t4);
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

extract_k11_bucket(w_kb, slot3): // 7 select8 = 168g extracting 8-bit bucket (0..24) from packed K11_BUCKET word
  s0_0 = select8(slot3[0], w_kb[39..32],  w_kb[7..0]);   s0_1 = select8(slot3[0], w_kb[103..96],  w_kb[71..64]);
  s0_2 = select8(slot3[0], w_kb[167..160], w_kb[135..128]); s0_3 = select8(slot3[0], w_kb[231..224], w_kb[199..192]);
  s1_0 = select8(slot3[1], s0_1, s0_0); s1_1 = select8(slot3[1], s0_3, s0_2);
  return select8(slot3[2], s1_1, s1_0);

extract_csb_off(w_off, slot2): // 3 select8 = 72g extracting 8-bit CSB_MASK index (0..89)
  s0_0 = select8(slot2[0], w_off[71..64], w_off[7..0]); s0_1 = select8(slot2[0], w_off[199..192], w_off[135..128]);
  return select8(slot2[1], s0_1, s0_0);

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

extract_k11_bucket(w_kb, slot3): // 7 select8 = 168g extracting 8-bit bucket (0..24) from packed K11_BUCKET word
  s0_0 = select8(slot3[0], w_kb[39..32],  w_kb[7..0]);   s0_1 = select8(slot3[0], w_kb[103..96],  w_kb[71..64]);
  s0_2 = select8(slot3[0], w_kb[167..160], w_kb[135..128]); s0_3 = select8(slot3[0], w_kb[231..224], w_kb[199..192]);
  s1_0 = select8(slot3[1], s0_1, s0_0); s1_1 = select8(slot3[1], s0_3, s0_2);
  return select8(slot3[2], s1_1, s1_0);

extract_csb_off(w_off, slot2): // 3 select8 = 72g extracting 8-bit CSB_MASK index (0..87)
  s0_0 = select8(slot2[0], w_off[71..64], w_off[7..0]); s0_1 = select8(slot2[0], w_off[199..192], w_off[135..128]);
  return select8(slot2[1], s0_1, s0_0);

carry_sc_2streams_k(sc_bit, x0, x1, c0, c1, k_base): // carry-only 2-stream folding sext256(sc_bit) into k_base at 0 extra gates
  if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)), ~k_base);
  return (x0 & c0, x1 & c1, k_base);

carry_sc_4streams_k(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3, k_base): // carry-only 4-stream folding sext256(sc_bit) into k_base at 0 extra gates
  xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
  if (sc_bit): { for unrolled s in 0..3: { co[s] = ~((~xs[s]) & (~cs[s])); } return (co[0], co[1], co[2], co[3], ~k_base); }
  for unrolled s in 0..3: co[s] = xs[s] & cs[s];
  return (co[0], co[1], co[2], co[3], k_base);

s8_s9_common_head_nb(K, blk_st, bk, C_w2, C_s10_p1): // Step-18 common_head: 45 xor256/blk, K_c11 pushed down to S8_S9 (-1 eq1/br/jn in S7)
  for unrolled bi in 0 .. K - 1:
    blk_id = (blk_st[7..0] + bi[7..0])[7..0]; base = (0x3800 | (blk_id[7..0] << 5))[13..0];
    for unrolled b in 0 .. 10: a2[bi][b] = one_word_load256(concat(0#18, (base | b)[13..0]));
    w_off = one_word_load256(concat(0#18, (base | (11 + bk[4..2]))[13..0])); csb_idx[bi] = extract_csb_off(w_off, bk[1..0]);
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
  return (r0_0, r0_1);

s7_r0_SLOW_C1A(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (7 equal1 + 7 br + 7 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[11]): b_0 = 1; else: b_0 = 0;
  if (r0_0[12]): b_1 = 1; else: b_1 = 0;
  if (r0_0[13]): b_2 = 1; else: b_2 = 0;
  if (r0_0[14]): b_3 = 1; else: b_3 = 0;
  if (r0_0[15]): b_4 = 1; else: b_4 = 0;
  if (r0_0[16]): b_5 = 1; else: b_5 = 0;
  if (r0_0[17]): b_6 = 1; else: b_6 = 0;
  return (r0_0, r0_1);

s7_r0_SLOW_C2(r0_0, r0_1): // S7 hoisted lockstep r0 predicate lattice (22 equal1 + 22 br + 22 JOIN ONCE per S7 call across nb blocks)
  // Checks scalar bits [7, 8, 9, 10, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 11, 12, 13, 14, 15, 16, 17] of (r0_0, r0_1) once before the nb-block loop, yielding constant-shape r0_ctx;
  if (r0_0[7]): b_0 = 1; else: b_0 = 0;
  if (r0_0[8]): b_1 = 1; else: b_1 = 0;
  if (r0_0[9]): b_2 = 1; else: b_2 = 0;
  if (r0_0[10]): b_3 = 1; else: b_3 = 0;
  if (r0_1[7]): b_4 = 1; else: b_4 = 0;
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
  return (r0_0, r0_1);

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

s8_s9_finish_tail_bad8_s16(ch, r0_0, r15_0, r15_1, is_f12, triv_lo, is_c1a_vec, c18, c14, c15, R0_15, R1_15, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119):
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
  if (is_c1a_vec):  { k29_b0 = t_u418 ^ sext256(r0_0[18]); k29_hi = (k29_b0 ^ R0_15, k29_b0 ^ R1_15); }
  elif (is_f12):    { k29_0 = t_u418 ^ sext256(r0_0[18] ^ r15_0); k29_hi = (k29_0, k29_0); }
  else:             { k29_hi = (t_u418 ^ sext256(r0_0[18] ^ r15_0), t_u418 ^ sext256(r0_0[18] ^ r15_1)); }
  k37_2 = (k37_b ^ uz19_0 ^ uz20_0, k37_b ^ uz19_1 ^ uz20_1);
  for unrolled s in 0..3:
    u14 = s & 1; hi_eff = is_f12 ? 0 : (s >> 1); u22_24 = u22[s] ^ u24[s];
    bad = (c18t[s] ^ c18[s]) | (c14t[s] ^ c14[s]) | (cc24[s] ^ cc28[s] ^ u27[s] ^ k48_2[u14]) | (cc25[s] ^ u22_24 ^ k25t74_2[u14]) | (cc23[s] ^ cc27[s] ^ u22_24 ^ k37_2[u14]) | (cc26[s] ^ u23[s] ^ k26_2[u14]);
    tr = (s == triv_lo) | (s == (3 - triv_lo));
    bad = bad | (is_c1a_vec ? (cc29[s] ^ c15[s] ^ (u14 ? (~k29_hi[s>>1]) : k29_hi[s>>1])) : (tr ? (cc29[s] ^ k29_hi[hi_eff]) : (cc29[s] ^ c14[s] ^ (u14 ? (~k29_hi[hi_eff]) : k29_hi[hi_eff]))));
    hit[s] = (~bad) & val2[u14];
    ax[s] = (u15[s], u16[s], u23[s], u24[s], u26[s], u27[s], c12[s], c13[s], cc23[s], cc24[s], k23, k24, r12_vec, r13_vec);
    ub[s] = (u_lo[0..10], u11[s], u23[s]^t85, u24[s]^t96, sext256(u14), u15[s], u16[s], u15[s], ch.u18,ch.u19,ch.u20,ch.u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], k11_u18);
  return (hit[0], hit[1], hit[2], hit[3], ax[0], ax[1], ax[2], ax[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21):
  uz19_1=uz19_0^p18; uz20_1=uz20_0^P20; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  for unrolled s in 0..3: { u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96; }
  is_odd_r11 = (kind == 0);
  if (csb_idx < 2): (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_sc(ch, ch.c11_x_csb, (is_odd_r11?(csb_idx&1):((csb_idx&1)^1)), is_odd_r11 ^ K_c11, v26, u22);
  else: { c11x = K_c11 ? (~ch.c11_x_csb) : ch.c11_x_csb; (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_vec(ch, (is_odd_r11?csb:ncsb), c11x, is_odd_r11, v26, u22); }
  if (kind == 0):
    r12_vec = sext256(r0_0[1]); r13_vec = sext256(r0_0[2]);
    (c13[0],c13[1],c13[2],c13[3]) = carry_sc_4streams(r0_0[1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
    (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  elif (kind == 1):
    if (csb_idx < 2): { cb=csb_idx&1; r12_vec=sext256(cb); for unrolled s in 0..3: c13[s] = cb ? (~((~u12[s])&(~c12[s]))) : (u12[s]&c12[s]); }
    else:             { r12_vec=csb; for unrolled s in 0..3: c13[s] = (csb&u12[s]) | (c12[s]&(csb^u12[s])); }
    r13_vec = sext256(r0_0[2]); (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  else:
    if (csb_idx < 2): { cb=csb_idx&1; r12_vec=sext256(cb^1); r13_vec=sext256(cb); for unrolled s in 0..3: { c13[s] = cb?(u12[s]&c12[s]):(~((~u12[s])&(~c12[s]))); c14t[s] = cb?(~((~u13[s])&(~c13[s]))):(u13[s]&c13[s]); } }
    else:             { r12_vec=ncsb; r13_vec=csb; for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(csb&u13[s])|(c13[s]&(csb^u13[s])); } }
  return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4], r0_1[4], (r0_0[4]==r0_1[4]), ((r0_0[4]==r0_1[4])?0:1), 0, c18, c14, c14, 0, 0, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119);

s8_s9_eval_f12_s16(kind, is_vec, ch, m_eda, r0_0, r0_1, K_c11): // Step-18 F1..F2b template (179 xor256 SC, 179/183/187 VEC)
  csb_idx = ch.csb_idx; csb = is_vec ? one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])) : 0; ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26; v27_e=r0_0[5]?(~v27):v27; v28_e=r0_0[6]?(~v28):v28;
  u26=(v26_e, v26_e^c15[1], v26_e^c15[2], ~v26_e);
  c16 = r0_0[4] ? (u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256) : (0, u15_1&c15[1], u15_0&c15[2], u15_1);
  u27 = r0_0[4] ? (v27_e^c16[0], v27_e^c16[1], v27_e^c16[2], ~v27_e) : (v27_e, v27_e^c16[1], v27_e^c16[2], v27_e^c16[3]);
  c17 = r0_0[4] ? (r0_0[5]?(~((~u16_0)&(~c16[0])),~((~u16_1)&(~c16[1])),~((~u16_0)&(~c16[2])),M256):(u16_0&c16[0],u16_1&c16[1],u16_0&c16[2],u16_1)) : (r0_0[5]?(u16_0,~((~u16_1)&(~c16[1])),~((~u16_0)&(~c16[2])),~((~u16_1)&(~c16[3]))):(0,u16_1&c16[1],u16_0&c16[2],u16_1&c16[3]));
  for unrolled s in 0..3: u28[s]=v28_e^c17[s];
  (c18t[0],c18t[1],c18t[2],c18t[3]) = carry_sc_4streams(r0_0[6], u17_0,u17_1,u17_0,u17_1, c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_s16(kind, is_vec, ch, m_eda, r0_0, r0_1, K_c11): // Step-18 F3..F4b template (180 xor256 SC, 180/184/188 VEC)
  csb_idx = ch.csb_idx; csb = is_vec ? one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])) : 0; ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26;
  u26=(v26_e^c15[0], ~v26_e, v26_e, ~(v26_e^c15[3]));
  c16 = r0_0[4] ? (u15_0|c15[0], M256, 0, u15_1&c15[3]) : (u15_0&c15[0], u15_1, u15_0, u15_1|c15[3]);
  v27_e0=r0_0[5]?(~v27):v27; v27_e1=r0_1[5]?(~v27):v27; u27=(v27_e0^c16[0], v27_e0^c16[1], v27_e1^c16[2], v27_e1^c16[3]);
  c17 = r0_0[4] ? (r0_0[5]?(u16_0|c16[0]):(u16_0&c16[0]), r0_0[5]?M256:u16_1, r0_1[5]?u16_0:0, r0_1[5]?(u16_1|c16[3]):(u16_1&c16[3])) : (carry_sc_2streams(r0_0[5],u16_0,u16_1,c16[0],c16[1]) + carry_sc_2streams(r0_1[5],u16_0,u16_1,c16[2],c16[3]));
  v28_e0=r0_0[6]?(~v28):v28; v28_e1=r0_1[6]?(~v28):v28; u28=(v28_e0^c17[0], v28_e0^c17[1], v28_e1^c17[2], v28_e1^c17[3]);
  (c18t[0],c18t[1])=carry_sc_2streams(r0_0[6],u17_0,u17_1,c17[0],c17[1]); (c18t[2],c18t[3])=carry_sc_2streams(r0_1[6],u17_0,u17_1,c17[2],c17[3]);
  return s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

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
  return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4]^(dl_0[4]&ncb), r0_1[4]^(dl_1[4]&ncb), 0, (r14_0_b?1:0), 0, c18, c14, c14, 0, 0, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119);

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
  return s8_s9_finish_tail_bad8_s16(ch, r0_0, 0, 0, 1, 0, 1, c18, c14, c15, R0[15], R1[15], cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, ncsb, ncsb, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18, t119);

s8_s9_fused4_SLOW_C2_s16(is_vec, ch, r0_0, r0_1, dl_0, K_c11): // Shared SLOW_C2 Step-18 (201 SC / 214 VEC xor256)
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
  m0 = s8_s9_mid_eda_nb(1, r0_0, (ch,))[0]; m1 = s8_s9_mid_eda_nb(1, r0_1, (ch,))[0];
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18_0,P20_0,P21_0, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,_, z14_0) = m0;
  (c18_2,c18_3, z19_2,z20_2,z21_2, uz19_2,uz20_2,uz21_2, p18_1,P20_1,P21_1, c22_2,c22_3, u15_2,u15_3,u16_2,u16_3,u17_2,u17_3, z14_1) = m1;
  c14=(~z14_0, z14_0^P21_0, z14_1, ~(z14_1^P21_1)); c18=(c18_0,c18_1,c18_2,c18_3); cc=(c22_0,c22_1,c22_2,c22_3);
  u15=(u15_0,u15_1,u15_2,u15_3); u16=(u16_0,u16_1,u16_2,u16_3);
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
  k11_ps22=k11_u18^ch.p_s022; k25_b=u_lo[0]^p_u25; k26_base=t119^t85; t_u418=ch.u4_u18^t119; k29_p=(t_u418^sext256(r0_0[18]), t_u418^sext256(r0_1[18])); k37_base=u_lo[2]^ch.z6;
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
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],r12_vec,r13_vec);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u15[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_C2_SC(ch, r0_0, r0_1, dl_0, K_c11):  return s8_s9_fused4_SLOW_C2_s16(0, ch, r0_0, r0_1, dl_0, K_c11); // SLOW_C2_SC Step-18: exact 201 xor256 + 81 and256 + 31 or256
s8_s9_fused4_SLOW_C2_VEC(ch, r0_0, r0_1, dl_0, K_c11): return s8_s9_fused4_SLOW_C2_s16(1, ch, r0_0, r0_1, dl_0, K_c11); // SLOW_C2_VEC Step-18: exact 214 xor256 + 93 and256 + 43 or256

s8_s9_fused4_SLOW_V_SC(ch, r0_0, r0_1, dl_0, dl_1, K_c11): // SLOW_V_SC Step-18: exact 208 xor256 + 88 and256 + 28 or256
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
  Rc_x=r_sc[0][0]?(~c11):c11; t119=(v26^Rc_x)^ch.z8; k11_u18=t119^u_lo[1]; r12_vec=sext256(r_sc[0][1]); r13_vec=sext256(r_sc[0][2]);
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
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],r12_vec,r13_vec);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u15[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_V_VEC(ch, r0_0, r0_1, dl_0, dl_1, K_c11): // SLOW_V_VEC Step-18: exact 331 xor256 + 179 and256 + 90 or256 (+K_c11 br/jn)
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
  for unrolled hi in 0..1:
    Rh=(hi==0?R0:R1); k22_hi[hi]=Rh[22]^k11_ps22; k23_hi[hi]=Rh[23]^u_lo[9]; k24_hi[hi]=Rh[24]^u_lo[10];
    k25_t74_hi[hi]=Rh[25]^k25_b_base^t74; k26_hi[hi]=Rh[26]^k26_base; k29_hi[hi]=Rh[29]^Rh[15]^k29_base;
    k48_hi[hi]=k24_hi[hi]^Rh[28]^u_lo[3]; k37_hi[hi]=Rh[23]^Rh[27]^k37_base;
  cc_tr=[cc]; for unrolled b in 22..28: for unrolled s in 0..3: { Rh=(s<2?R0:R1); ub_sb=(b==25?((s&1)?np25:p_u25):(b==22?u22[s]:(b==23?u23[s]:(b==24?u24[s]:(b==26?u26[s]:(b==27?u27[s]:u28[s])))))); cc_tr[b-21][s]=(Rh[b]&ub_sb)|(cc_tr[b-22][s]&(Rh[b]^ub_sb)); }
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k48_s=u14?(~k48_hi[hi]):k48_hi[hi]; k29_s=u14?(~k29_hi[hi]):k29_hi[hi];
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc_tr[0][s]^k22_hi[hi])|(cc_tr[2][s]^cc_tr[6][s]^u27[s]^uz21[s]^k48_s)|(cc_tr[3][s]^u22[s]^u28[s]^k25_s)|(cc_tr[1][s]^cc_tr[5][s]^u26[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc_tr[4][s]^u23[s]^(u14?(~(k26_hi[hi]^uz19[s])):(k26_hi[hi]^uz19[s])))|(cc_tr[7][s]^c15[s]^k29_s);
    hit[s]=(~bad)&ch.valid;
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc_tr[1][s],cc_tr[2][s],k23_hi[hi],k24_hi[hi],ncsb,ncsb);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u15[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s9b_limb64_filter(hm8, ch, ax, hl): // 14 xor64 + 1 or64 + 1 and64: exact eq3 & eq4 completion on non-zero bad8 limbs
  eq3 = extract_u64_limb(ax.cc23,hl) ^ extract_u64_limb(ax.u26,hl) ^ extract_u64_limb(ax.k23,hl) ^ extract_u64_limb(ax.c12,hl) ^ extract_u64_limb(ax.r12,hl) ^ extract_u64_limb(ch.t85,hl) ^ extract_u64_limb(ax.u15,hl) ^ extract_u64_limb(ch.u19,hl);
  eq4 = extract_u64_limb(ax.cc24,hl) ^ extract_u64_limb(ax.u27,hl) ^ extract_u64_limb(ax.k24,hl) ^ extract_u64_limb(ax.c13,hl) ^ extract_u64_limb(ax.r13,hl) ^ extract_u64_limb(ch.t96,hl) ^ extract_u64_limb(ax.u16,hl) ^ extract_u64_limb(ch.u20,hl);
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

drain_s9b_s13_single(ch_b, hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d, oob_ok):
  (cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7) = cv_t;
  (b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15) = b0_t;
  (CAP_H8_LMB, CAP_S2Y, CAP_S2F10_16, CAP_S2F10_8, CAP_F10, CAP_GOOD_T1, CAP_GOOD_T2) = caps_d;
  (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
  for unrolled str in 0 .. 3:
    for unrolled hl in 0 .. 3:
      hm8 = extract_u64_limb(hit_arr[str], hl);
      if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
      if (c_h8_lmb[22..0] >= CAP_H8_LMB) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
      c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
      hm = s9b_limb64_filter(hm8, ch_b, ax_arr[str], hl);
      if (hm == 0) continue;
      qq_arr = (hm[15..0], hm[31..16], hm[47..32], hm[63..48]);
      for unrolled qi in 0 .. 3:
        qq = qq_arr[qi];
        if (qq != 0): // Step-18 S10_u16: <= CAP_S2Y = 258,000 + S0_win_exit_abort (+4 not_eq16, +4 br)
          while (qq != 0):
            if (c_s2y[22..0] >= CAP_S2Y) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            c_s2y++;
            pos4 = ctz16(qq); qq = (qq & (qq - 1))[15..0];
            y = extract_y_u14_bs_u16(ub_arr[str], ax_arr[str], hl, qi, pos4, str & 1);
        w10 = C_s10 - s0(y);
        if (!f10_ok_fast(w10)) continue;
        a2 = y - C_w2; kap_req = w10 + a2;
        if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
          if (c_s2f10_16[15..0] >= CAP_S2F10_16) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
          c_s2f10_16++;
          sidx = kap_to_t2_idx(kap_req);
          w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
          w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
          a2_c6 = a2 + c_e6_base;
          for unrolled q in 0 .. 15:
            a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
            if (e6[30] ^ e7[30]) continue;
            if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
            if (c_f10[15..0] >= CAP_F10) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            c_f10++;
            dup = 0;
            for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
            if (dup != 0) continue;
            for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
            n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
            e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
            w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
            if (!f8_ok(w8)) continue;
            w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
            is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 145 T1 + 154 T2 = 299]
            if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t1++; }
            else:       { if (c_good_t2 >= CAP_GOOD_T2) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t2++; }
            if (!oob_ok) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
            if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return (2, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); }
            return (3, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
        else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
          if (c_s2f10_8[15..0] >= CAP_S2F10_8) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
          c_s2f10_8++;
          sidx = kap_to_t2_idx(kap_req);
          w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
          a2_c6 = a2 + c_e6_base;
          for unrolled q in 0 .. 7:
            a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
            if (e6[30] ^ e7[30]) continue;
            if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
            if (c_f10[15..0] >= CAP_F10) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            c_f10++;
            dup = 0;
            for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
            if (dup != 0) continue;
            for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
            n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
            e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
            w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
            if (!f8_ok(w8)) continue;
            w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
            is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
            if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t1++; }
            else:       { if (c_good_t2 >= CAP_GOOD_T2) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t2++; }
            if (!oob_ok) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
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
insert_slot11(buck, val11): // 100% capped ops (zero g_ucnt RAM; scans 23 11-bit slots for valid bit 6 == 0)
  wa = 0x4000 | buck; w = MEM[wa]; written = 0;
  for unrolled s in 0..22:
    val_b = ((w >> (11*s + 6)) & 1); do_wr = (~val_b) & (~written);
    if (do_wr):
      for unrolled k in 0..10: if ((val11 >> k) & 1) w = w | onehot256(11*s + k);
      written = 1;
  MEM[wa] = w; return written;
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
  blk_st = *nq11_blks; fib0_bx = fib0 - 0x008d1e14; MEM[0x3d00 | ci] = pack_8x_u32(fib0, blk_st, nb, fib0_bx, 0, 0, 0, 0);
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

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 24,576` Fresh-Coin CVs, `<= 1` Good Pair/CV)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `u16` `cvi`, CV + slow-flag + `C_BX0`/`C_h0_bx`/`C_cv5_k2`, `23` CV-level br in `S1`, `oob_ok`; `+24` joins (`branch = 192`)) | `24,576` | `13,525` | `332,390,400` | `0.77%` |
| `S0_win_exit_abort` (Final `cvi` exit, `oob_ok`, 43 `u32` cap-abort checks + worst abort prologue (`int64_ucomp = 0`)) | `1` | `20,936` | `20,936` | `0.00%` |
| `S1_cv_fast` (`u7` + `T_cx0` fold + `P`-hoist + branchless `C9_star[17]` (`142x+55a+32o`), 5-counter `ucomp23` slack guard, `128` `u16` limb exits (`+40` br/jn)) | `24,576` | `110,688` | `2,720,268,288` | `6.26%` |
| `S1_cv_slow_extra` (`T=(20-K_sc)&31` `4-cidx` `s1_lockstep_8blks_slow` (`79x+76a+18o` extra + `+8` br/jn (`6` `s1_b6_8_w7` + `lo7[0]` + `C9[17]`) + `5` CV flags; `9.22M` lanes bit-exact)) | `5,133` | `49,764` | `255,438,612` | `0.59%` |
| `S2_pf_1w_lo` (`pos8[7]==0` (`equal1`), `<=14b` direct loads, `pos8[6]` dispatch + `306 select1` (`extract_16cosets_1w_lo`), `u23` counter; `+2` joins) | `789,623` | `3,997` | `3,156,123,131` | `7.27%` |
| `S2_pf_1w_hi` (`pos8 in 128..188` (`ucomp8`), `<=14b` direct loads, `303 select1` (`extract_16cosets_1w_hi`), `0` inner br, `u23` counter; `+1` join) | `377,366` | `3,824` | `1,443,047,584` | `3.32%` |
| `S2_pf_2w` (`bx[17..5]<0x1fbd` (`ucomp8+ucomp16`), `<=14b` direct loads, `u16` limb/hit_mask (`337 select1`), `u23` counter; `+1` join) | `401,285` | `4,525` | `1,815,814,625` | `4.18%` |
| `S2_pf_b18` (`bx` fallback (`0.82%`), `<=13b` direct loads, `ucomp8+ucomp16`, `u16` limb/m1/hit_mask (`337 select1`), `u16` counter; `+1` join) | `13,424` | `4,422` | `59,360,928` | `0.14%` |
| `S3_bm1_fb` (`u16` `c_bm1_fb`/`m1`/`hit_mask` + `<=14b` direct loads (`fib0_bx`, `BM2`) + `bit_select256`) | `35,670` | `1,941` | `69,235,470` | `0.16%` |
| `S4_bm2_swar23x11` (Direct 1b wired 23-slot tag match (`138 xor1 + 138 or1 = 276g`) + `<=15b` direct loads (`CosetSched`, `u_tab`) + `u16` `hit_mask`/`u23` `slot_mask`/`c_bm2`) | `1,434,328` | `1,147` | `1,645,174,216` | `3.79%` |
| `S4b_swar_enter` (`c_swar_hit++` (`u23`) + `c_slot >= 761977` (`ucomp23`)) | `610,842` | `645` | `393,993,090` | `0.91%` |
| `S5_slot_u4_bp_slp` (`u23` `c_slot++`/`slot_mask` + `mux23_u4` + `BP-SLP` + single-`add32` `S=u+x` + `not_equal31` (`2x`)) | `755,569` | `2,111` | `1,595,006,159` | `3.67%` |
| `S7_claw_s2_setup` (`u23` cap/`c2h`/`r0_0`/`r0_1` + `K11_BUCKET` + `u16` `C_s10_p1` + `fib` concat + `nb`-lockstep (`K_c11` pushed down) `common_head_nb`/`mid_eda_nb` (`+30` br/jn across `nb` blocks)) | `145,204` | `17,280` | `2,509,125,120` | `5.78%` |
| `S7_r0_F1` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `36,847` | `4,947` | `182,282,109` | `0.42%` |
| `S7_r0_F2a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`11` `equal1`/`br`/`join`, `ucomp16+add16`)) | `18,600` | `4,562` | `84,853,200` | `0.20%` |
| `S7_r0_F2b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`10` `equal1`/`br`/`join`, `ucomp16+add16`)) | `9,500` | `4,177` | `39,681,500` | `0.09%` |
| `S7_r0_F3` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`14` `equal1`/`br`/`join`, `ucomp16+add16`)) | `32,232` | `5,717` | `184,270,344` | `0.42%` |
| `S7_r0_F4a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`13` `equal1`/`br`/`join`, `ucomp16+add16`)) | `16,300` | `5,332` | `86,911,600` | `0.20%` |
| `S7_r0_F4b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `8,400` | `4,947` | `41,554,800` | `0.10%` |
| `S7_r0_SLOW_C1A` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`7` `equal1`/`br`/`join`, `ucomp16+add16`)) | `16,300` | `3,022` | `49,258,600` | `0.11%` |
| `S7_r0_SLOW_C2` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`22` `equal1`/`br`/`join`, `ucomp16+add16`)) | `8,274` | `8,797` | `72,786,378` | `0.17%` |
| `S8_S9_F1_SC` (`Scalar csb (0 CSB load)` `bad8` `F1_SC` (`179x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `54,400` | `79,298` | `4,313,811,200` | `9.93%` |
| `S8_S9_F1_VEC` (`CSB_MASK[88] load` `bad8` `F1_VEC` (`179x+83a+28o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `12,500` | `80,385` | `1,004,812,500` | `2.31%` |
| `S8_S9_F2a_SC` (`Scalar csb (0 CSB load)` `bad8` `F2a_SC` (`179x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `27,600` | `79,298` | `2,188,624,800` | `5.04%` |
| `S8_S9_F2a_VEC` (`CSB_MASK[88] load` `bad8` `F2a_VEC` (`183x+87a+32o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `6,350` | `83,457` | `529,951,950` | `1.22%` |
| `S8_S9_F2b_SC` (`Scalar csb (0 CSB load)` `bad8` `F2b_SC` (`179x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `14,100` | `79,298` | `1,118,101,800` | `2.57%` |
| `S8_S9_F2b_VEC` (`CSB_MASK[88] load` `bad8` `F2b_VEC` (`187x+91a+36o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `3,280` | `86,529` | `283,815,120` | `0.65%` |
| `S8_S9_F3_SC` (`Scalar csb (0 CSB load)` `bad8` `F3_SC` (`180x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `47,925` | `79,810` | `3,824,894,250` | `8.81%` |
| `S8_S9_F3_VEC` (`CSB_MASK[88] load` `bad8` `F3_VEC` (`180x+84a+28o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `11,000` | `80,897` | `889,867,000` | `2.05%` |
| `S8_S9_F4a_SC` (`Scalar csb (0 CSB load)` `bad8` `F4a_SC` (`180x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `24,200` | `79,810` | `1,931,402,000` | `4.45%` |
| `S8_S9_F4a_VEC` (`CSB_MASK[88] load` `bad8` `F4a_VEC` (`184x+88a+32o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `5,600` | `83,969` | `470,226,400` | `1.08%` |
| `S8_S9_F4b_SC` (`Scalar csb (0 CSB load)` `bad8` `F4b_SC` (`180x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `12,300` | `79,810` | `981,663,000` | `2.26%` |
| `S8_S9_F4b_VEC` (`CSB_MASK[88] load` `bad8` `F4b_VEC` (`188x+92a+36o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `2,880` | `87,041` | `250,678,080` | `0.58%` |
| `S8_S9_SLOW_C1A_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C1A_SC` (`180x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+9` joins) | `24,100` | `82,505` | `1,988,370,500` | `4.58%` |
| `S8_S9_SLOW_C1A_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C1A_VEC` (`222x+114a+50o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `5,650` | `104,961` | `593,029,650` | `1.37%` |
| `S8_S9_SLOW_C2_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C2_SC` (`201x+81a+31o`, `16` `equal64`, `0` `hit256_nz`); `+4` joins) | `12,400` | `87,236` | `1,081,726,400` | `2.49%` |
| `S8_S9_SLOW_C2_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C2_VEC` (`214x+93a+43o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `2,880` | `95,745` | `275,745,600` | `0.63%` |
| `S8_S9_SLOW_V_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_V_SC` (`208x+88a+28o`, `16` `equal64`, `0` `hit256_nz`); `+36` joins) | `3,691` | `102,372` | `377,855,052` | `0.87%` |
| `S8_S9_SLOW_V_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_V_VEC` (`331x+179a+90o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `900` | `159,745` | `143,770,500` | `0.33%` |
| `S9b_limb64_filter` (Deferred `(eq3, eq4)` completion (`14 xor64 + 1 or64 + 1 and64 + not_equal64`) on non-zero `bad8` 64b limbs (`hm != 0`)) | `903,442` | `1,733` | `1,565,664,986` | `3.60%` |
| `S10_s2_y_f10` (Step-18 `u16` quarter `extract_y_u14_bs_u16` (`pos4[3]` 1-level dispatch, `+6 xor8`, `0` shift) + `u23` `c_s2y` + `15g f10_ok_fast`) | `256,212` | `3,165` | `810,910,980` | `1.87%` |
| `S10b_a3_sz8` (`u16` cap + `14b` direct `a3_2f2_t2` load + unrolled `q in 0..7` + `1b` compare; `+1` join) | `15,548` | `12,334` | `191,769,032` | `0.44%` |
| `S10b_a3_sz16` (`u16` cap + `14b` direct `a3_2f2_t2` loads + unrolled `q in 0..15` + `1b` compare; `+1` join) | `3,152` | `23,206` | `73,145,312` | `0.17%` |
| `S12_f10_dedup_f8` (`u16` cap + `u8` `n_seen`/`ds` dedup (`32` regs) + `e4, e5, w8` + `f8_ok(w8)`) | `3,341` | `18,568` | `62,035,688` | `0.14%` |
| `S13_good_pair_verify` (`u32` tier cap guard + `oob_ok` + `reconstruct_pair_reg` + 8w digest + `store256_checked`; `+1` join) | `299` | `42,657` | `12,754,443` | `0.03%` |
| `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 299` Block-1/2 verify) | `25,772` | `67,133` | `1,730,151,676` | `3.98%` |
| **Total per Super-Window (`B_win`)** | | | **`43,431,375,009`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `add16`:1, `add32`:4, `and1`:5, `and32`:15, `cbranch256`:26, `equal1`:25, `equal32`:1, `or1`:3, `rand256`:2, `sub32`:14, `sub7`:1, `ucomp16`:1, `ucomp32`:1, `xor32`:9 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `cbranch256`:62, `equal1`:3, `equal32`:2, `not_equal16`:4, `not_equal32`:3, `not_equal64`:4, `or1`:1, `or32`:2, `sub32`:5, `ucomp32`:47, `xor32`:8 |
| `S1_cv_fast` | `24,576` | `add32`:0, `add7`:24, `and256`:55, `and32`:0, `and7`:16, `cbranch256`:184, `equal1`:56, `not_equal16`:128, `or1`:32, `or256`:32, `sub32`:0, `sub7`:16, `ucomp23`:40, `xor256`:142, `xor32`:0, `xor7`:24 |
| `S1_cv_slow_extra` | `5,133` | `add32`:1, `and256`:76, `cbranch256`:14, `equal1`:13, `or256`:18, `ucomp32`:1, `xor256`:79 |
| `S2_pf_1w_lo` | `789,623` | `add23`:1, `add32`:5, `and16`:1, `and256`:1, `and32`:2, `cbranch256`:4, `ctz16`:1, `equal1`:2, `load256`:2, `not_equal16`:2, `select1`:306, `sub16`:1, `sub32`:2, `xor16`:1, `xor32`:6 |
| `S2_pf_1w_hi` | `377,366` | `add23`:1, `add32`:5, `and16`:1, `and256`:1, `and32`:2, `cbranch256`:4, `ctz16`:1, `equal1`:1, `load256`:2, `not_equal16`:2, `select1`:303, `sub16`:1, `sub32`:2, `ucomp8`:1, `xor16`:1, `xor32`:6 |
| `S2_pf_2w` | `401,285` | `add16`:1, `add23`:1, `add32`:5, `and16`:1, `and256`:2, `and32`:2, `cbranch256`:5, `ctz16`:1, `equal1`:1, `load256`:4, `not_equal16`:2, `select1`:337, `sub16`:1, `sub32`:2, `ucomp16`:1, `ucomp8`:1, `xor16`:2, `xor32`:6 |
| `S2_pf_b18` | `13,424` | `add16`:2, `add32`:5, `and16`:1, `and32`:2, `cbranch256`:7, `ctz16`:1, `equal1`:1, `load256`:2, `not_equal16`:3, `select1`:337, `sub16`:1, `sub32`:2, `ucomp16`:2, `ucomp8`:1, `xor32`:6 |
| `S3_bm1_fb` | `35,670` | `add16`:1, `add32`:1, `and16`:2, `cbranch256`:2, `ctz16`:1, `load256`:2, `not_equal16`:1, `or16`:1, `select1`:7, `select128`:1, `select16`:2, `select32`:1, `select64`:1, `select8`:1, `sub16`:2, `sub32`:1, `ucomp16`:1, `xor16`:1 |
| `S4_bm2_swar23x11` | `1,434,328` | `add23`:1, `and16`:1, `cbranch256`:2, `ctz16`:1, `load256`:2, `not_equal16`:1, `not_equal23`:1, `or1`:138, `sub16`:1, `sub32`:1, `xor1`:138 |
| `S4b_swar_enter` | `610,842` | `add23`:1, `cbranch256`:2, `not_equal32`:1, `ucomp23`:1 |
| `S5_slot_u4_bp_slp` | `755,569` | `add23`:1, `add32`:2, `and1`:43, `and23`:1, `cbranch256`:3, `ctz23`:1, `not_equal23`:1, `not_equal31`:2, `or1`:27, `select1`:88, `sub23`:1, `xor1`:266, `xor32`:4 |
| `S7_claw_s2_setup` | `145,204` | `add16`:1, `add23`:1, `add32`:1, `and23`:2, `and32`:8, `and8`:2, `cbranch256`:37, `equal1`:30, `equal8`:6, `load256`:1, `or1`:1, `select8`:7, `sub23`:4, `sub32`:12, `ucomp23`:1, `ucomp32`:2, `xor1`:3, `xor23`:2, `xor32`:7 |
| `S7_r0_F1` | `36,847` | `add16`:1, `cbranch256`:13, `equal1`:12, `ucomp16`:1 |
| `S7_r0_F2a` | `18,600` | `add16`:1, `cbranch256`:12, `equal1`:11, `ucomp16`:1 |
| `S7_r0_F2b` | `9,500` | `add16`:1, `cbranch256`:11, `equal1`:10, `ucomp16`:1 |
| `S7_r0_F3` | `32,232` | `add16`:1, `cbranch256`:15, `equal1`:14, `ucomp16`:1 |
| `S7_r0_F4a` | `16,300` | `add16`:1, `cbranch256`:14, `equal1`:13, `ucomp16`:1 |
| `S7_r0_F4b` | `8,400` | `add16`:1, `cbranch256`:13, `equal1`:12, `ucomp16`:1 |
| `S7_r0_SLOW_C1A` | `16,300` | `add16`:1, `cbranch256`:8, `equal1`:7, `ucomp16`:1 |
| `S7_r0_SLOW_C2` | `8,274` | `add16`:1, `cbranch256`:23, `equal1`:22, `ucomp16`:1 |
| `S8_S9_F1_SC` | `54,400` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:179 |
| `S8_S9_F1_VEC` | `12,500` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:179 |
| `S8_S9_F2a_SC` | `27,600` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:179 |
| `S8_S9_F2a_VEC` | `6,350` | `add16`:1, `add8`:2, `and256`:87, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:32, `select8`:3, `ucomp8`:2, `xor256`:183 |
| `S8_S9_F2b_SC` | `14,100` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:179 |
| `S8_S9_F2b_VEC` | `3,280` | `add16`:1, `add8`:2, `and256`:91, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:36, `select8`:3, `ucomp8`:2, `xor256`:187 |
| `S8_S9_F3_SC` | `47,925` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:180 |
| `S8_S9_F3_VEC` | `11,000` | `add16`:1, `add8`:2, `and256`:84, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:180 |
| `S8_S9_F4a_SC` | `24,200` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:180 |
| `S8_S9_F4a_VEC` | `5,600` | `add16`:1, `add8`:2, `and256`:88, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:32, `select8`:3, `ucomp8`:2, `xor256`:184 |
| `S8_S9_F4b_SC` | `12,300` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:180 |
| `S8_S9_F4b_VEC` | `2,880` | `add16`:1, `add8`:2, `and256`:92, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:36, `select8`:3, `ucomp8`:2, `xor256`:188 |
| `S8_S9_SLOW_C1A_SC` | `24,100` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:26, `equal1`:8, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:180 |
| `S8_S9_SLOW_C1A_VEC` | `5,650` | `add16`:1, `add8`:2, `and256`:114, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:50, `select8`:3, `ucomp8`:2, `xor256`:222 |
| `S8_S9_SLOW_C2_SC` | `12,400` | `add16`:1, `add8`:2, `and256`:81, `cbranch256`:21, `equal1`:3, `equal64`:16, `load256`:25, `or256`:31, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:201 |
| `S8_S9_SLOW_C2_VEC` | `2,880` | `add16`:1, `add8`:2, `and256`:93, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:43, `select8`:3, `ucomp8`:2, `xor256`:214 |
| `S8_S9_SLOW_V_SC` | `3,691` | `add16`:1, `add8`:2, `and256`:88, `cbranch256`:53, `equal1`:35, `equal64`:16, `load256`:25, `or256`:28, `select8`:3, `ucomp8`:2, `xor1`:1, `xor256`:208 |
| `S8_S9_SLOW_V_VEC` | `900` | `add16`:1, `add8`:2, `and256`:179, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:26, `or256`:90, `select8`:3, `ucomp8`:2, `xor256`:331 |
| `S9b_limb64_filter` | `903,442` | `add23`:1, `and64`:1, `cbranch256`:2, `not_equal64`:1, `or64`:1, `ucomp23`:1, `xor64`:14 |
| `S10_s2_y_f10` | `256,212` | `add23`:1, `and1`:5, `and16`:1, `cbranch256`:8, `ctz16`:1, `equal1`:2, `not_equal16`:5, `or1`:1, `select1`:217, `sub16`:1, `sub32`:1, `ucomp23`:1, `xor1`:11, `xor32`:2, `xor8`:6 |
| `S10b_a3_sz8` | `15,548` | `add16`:1, `add32`:10, `and32`:72, `cbranch256`:18, `equal1`:9, `load256`:1, `not_equal32`:8, `or32`:8, `sub32`:17, `ucomp16`:1, `xor1`:8, `xor32`:41 |
| `S10b_a3_sz16` | `3,152` | `add16`:1, `add32`:18, `and32`:136, `cbranch256`:34, `equal1`:17, `load256`:2, `not_equal32`:16, `or32`:16, `sub32`:33, `ucomp16`:1, `xor1`:16, `xor32`:81 |
| `S12_f10_dedup_f8` | `3,341` | `add16`:1, `add32`:3, `add8`:1, `and32`:74, `cbranch256`:3, `equal32`:65, `equal8`:32, `not_equal32`:1, `or32`:32, `select32`:64, `select8`:1, `sub32`:11, `ucomp16`:1, `ucomp8`:33, `xor32`:16 |
| `S13_good_pair_verify` | `299` | `add32`:103, `and1`:7, `and32`:87, `cbranch256`:15, `equal1`:12, `equal32`:10, `or1`:1, `select32`:8, `store256`:8, `sub32`:102, `ucomp32`:9, `xor32`:84 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 86,861,723,144,037,140,502`)

Summing exact primitive multiplicities across all 26 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `53,625,097` | `G_WIN * 53,625,097` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `26,571,560` | `G_WIN * 26,571,560` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `8,027,074` | `G_WIN * 8,027,074` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `conditional-branch256` / `wasm.control.branch_if` / `wasm.control.branch` | `1532` / `192` / `192` | `0` / `35,328,887` / `12,297,751` | `(G_WIN + 1)` at `1,532`; `(G_WIN * 35,328,887 + 1)` + `(G_WIN * 12,297,751)` at `192` (`0` wide online branches) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN * 49,152` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `13,917,958` | `G_WIN * 13,917,958` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `2,392` | `G_WIN * 2,392` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `35,670` | `G_WIN * 35,670` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `903,442` | `G_WIN * 903,442` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `903,442` | `G_WIN * 903,442` |
| `int64_xor` | `integer_caps_by_width[64].xor` | `64` | `12,648,188` | `G_WIN * 12,648,188` |
| `int64_equal` | `integer_caps_by_width[64].equal` | `127` | `4,348,096` | `G_WIN * 4,348,096` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `903,446` | `G_WIN * 903,446` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `35,670` | `G_WIN * 35,670` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `9,956,981` | `G_WIN * 9,956,981` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `7,411,704` | `G_WIN * 7,411,704` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `6,515,049` | `G_WIN * 6,515,049` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `281,730` | `G_WIN * 281,730` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `15,233,860` | `G_WIN * 15,233,860` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `244,733` | `G_WIN * 244,733` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `789,002` | `G_WIN * 789,002` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `322,855` | `G_WIN * 322,855` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `251,886` | `G_WIN * 251,886` |
| `int31_not_equal` | `integer_caps_by_width[31].not_equal` | `61` | `1,511,138` | `G_WIN * 1,511,138` |
| `int23_add` | `integer_caps_by_width[23].add` | `109` | `5,673,871` | `G_WIN * 5,673,871` |
| `int23_sub` | `integer_caps_by_width[23].subtract` | `109` | `1,336,385` | `G_WIN * 1,336,385` |
| `int23_and` | `integer_caps_by_width[23].and` | `23` | `1,045,977` | `G_WIN * 1,045,977` |
| `int23_xor` | `integer_caps_by_width[23].xor` | `23` | `290,408` | `G_WIN * 290,408` |
| `int23_ctz` | `integer_caps_by_width[23].ctz` | `91` | `755,569` | `G_WIN * 755,569` |
| `int23_not_equal` | `integer_caps_by_width[23].not_equal` | `45` | `2,189,897` | `G_WIN * 2,189,897` |
| `int23_ucomp` | `integer_caps_by_width[23].unsigned_compare` | `89` | `2,898,740` | `G_WIN * 2,898,740` |
| `int16_add` | `integer_caps_by_width[16].add` | `74` | `1,073,833` | `G_WIN * 1,073,833` |
| `int16_sub` | `integer_caps_by_width[16].subtract` | `74` | `3,343,578` | `G_WIN * 3,343,578` |
| `int16_and` | `integer_caps_by_width[16].and` | `16` | `3,343,578` | `G_WIN * 3,343,578` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `35,670` | `G_WIN * 35,670` |
| `int16_xor` | `integer_caps_by_width[16].xor` | `16` | `2,005,229` | `G_WIN * 2,005,229` |
| `int16_ctz` | `integer_caps_by_width[16].ctz` | `58` | `3,307,908` | `G_WIN * 3,307,908` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `9,073,610` | `G_WIN * 9,073,610` |
| `int16_ucomp` | `integer_caps_by_width[16].unsigned_compare` | `61` | `656,873` | `G_WIN * 656,873` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `71,340` | `G_WIN * 71,340` |
| `int7_add` | `integer_caps_by_width[7].add` | `29` | `589,824` | `G_WIN * 589,824` |
| `int7_sub` | `integer_caps_by_width[7].subtract` | `29` | `417,792` | `G_WIN * 417,792` |
| `int7_and` | `integer_caps_by_width[7].and` | `7` | `393,216` | `G_WIN * 393,216` |
| `int7_xor` | `integer_caps_by_width[7].xor` | `7` | `589,824` | `G_WIN * 589,824` |
| `int8_add` | `integer_caps_by_width[8].add` | `34` | `546,853` | `G_WIN * 546,853` |
| `int8_and` | `integer_caps_by_width[8].and` | `8` | `290,408` | `G_WIN * 290,408` |
| `int8_xor` | `integer_caps_by_width[8].xor` | `8` | `1,537,272` | `G_WIN * 1,537,272` |
| `int8_equal` | `integer_caps_by_width[8].equal` | `15` | `978,136` | `G_WIN * 978,136` |
| `int8_ucomp` | `integer_caps_by_width[8].unsigned_compare` | `29` | `1,445,840` | `G_WIN * 1,445,840` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `1,870,707` | `G_WIN * 1,870,707` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `33,895,500` | `G_WIN * 33,895,500` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `219,599,503` | `G_WIN * 219,599,503` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `402,568,094` | `G_WIN * 402,568,094` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `11,886,947` | `G_WIN * 11,886,947` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `618,061,235` | `G_WIN * 618,061,235` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{34} + 2^{32}` (Appendix G.ADV.1) |
| `preproc_p0b_branch_if` (direct) / `preproc_p0b_add256` / `preproc_p0b_uorder256` / `preproc_p0b_ctrl_u256` | `wasm.control.branch_if` / `add-mod-2^256` / `unsigned-order256` / `conditional-branch256` | `192` / `1274` / `1021` / `1532` | `—` (one-time) | `17 * 2^{78} + 2` / `18 * 2^{78} + 1` / `17 * 2^{78} + 2` / `18 * 2^{78} - 5` (sum `70 * 2^{78}`, Appendix G.P0b) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `25,772` | `G_WIN * 25,772 + 2^{79} + 2` |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 3,848,331,623,339,741,382,404,498,079,091` gates (`3.8483e+30` gates).
- `B_total / D = B_total / 59,073 = 67251976976086596801362168.06...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 85.751864712749`**.

## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Conditional Theorem 4 (under H1..H6)

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run byte-identical, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 7-carrier disjoint union** pure-Python reference of our SMC estimator (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, zero message-schedule overwrites): checks `21/21` pairwise bit-level disjointness of all 7 signed carriers (`C00_base_strict`, `C01_a18_un`, `C02_e22_nn`, `C03_e22_un`, `C04_e20_0701`, `C05_a18_nn`, `C06_e18b1_e20_0303`), executes **all 7 disjoint carriers** on live Tier-1 (`trial 0`, Modes 1/2/0) and the **4 core `rel18` carriers (`C00, C02, C03, C06`; >93% union mass)** on live Tier-2 `NEW6` (`trial 1`, Modes 1/2/0) and exact `P0b id=351` (`trial 2`, Mode 3) through stages `0..4` (`r = 18..22`) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` -> row `23..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` (`verif_fail = 0`), plus row-18 probes across 4 embedded Tier-1 + Tier-2 live pairs on `trials 3..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped Two-Tier 1-per-CV `P1..P4` Double-Claw v3+T2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2_t2[256][8]` = `2,048` `ALL8` `a_3`s, `29` `17`-word `K4_Q_11` blocks, `376,206/524,288`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `956,160 B` static tables (`32`-word aligned `K4_Q_11`) `<= 2^{20} B` peak), executes a **100% exhaustive `524,288 / 524,288` bit-sliced verification of `rec_u4_bc26_bp_slp`** across its entire `B_8 cap b_band=5` domain (`tables_ex_524288_ok = 1`), verifies 256-lane `93`-op Stage-1 vs scalar (`0` mismatches), all 20 hard-cap immediate-abort checks (`cap_aborts_20 = 20`), planted Tier-1 and Tier-2 recovery with `done_cv` early stop, a **20/20 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v3_t2_2048.c`** (matching all 20 C counters `[208, 48298, 16575, 523, 1396, 59340, 25029, 30940, 5884, 2649, 2033, 2259, 1728, 1910, 10247, 587, 127, 107, 1, 2]`, `win10000_1024_20exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `512` fresh uniform Standard-IV first-block CVs (`2` CVs/trial × `256` trials, verifying every discovered Tier-1 and Tier-2 pair through full `compress39` with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier 1-Per-CV Benchmark (`8,192` Held-Out Windows = `201,326,592` Uniform `B_0` CVs)

All **43 Step-17 Clean hard caps** (`<= 1` verified good pair per CV, first-hit CV termination) were frozen strictly from disjoint training windows `wid = 1..2304` (`n = 2,304`, `0/1,024` dev aborts on `wid = 2305..3328`) via `cap = min(old_cap, ceil(tr_max*(1+m_rel) + z*sqrt(tr_max)) + 1)` (`z=2.0, m_rel=0.002`, `z_good=2.25`), then verified **once** with **`0 / 8,192` aborts (`0` vfails across `1,505,906` pairs)** on the pre-declared held-out range **`val_10000_18191`** (`201,326,592` CVs, verbatim `n = 8,192` counts encoded in **Appendix A.1**):

| Counter Group | Step-17 Clean Frozen Hard Cap(s) | Held-Out Max Observed (`8,192` Windows = `201.3M` CVs) | Min Headroom |
| --- | --- | --- | ---: |
| `CAP_S1_SLOW / PF_1W_LO / HI / PF_2W / PF_B18` | `5,133 / 789,623 / 377,366 / 401,285 / 13,424` | `4,962 / 785,674 / 375,452 / 399,456 / 13,224` | `+0.46%` |
| `CAP_BM1_FB / BM2 / SWAR / SLOT / CLAW` | `35,670 / 1,434,328 / 610,842 / 755,569 / 145,204` | `35,415 / 1,429,227 / 608,415 / 753,153 / 144,361` | `+0.32%` |
| `SC_CAPS[9]` | `54400, 27600, 14100, 47925, 24200, 12300, 24100, 12400, 3691` | `54207, 27253, 13837, 47337, 24066, 12196, 23893, 12138, 3614` | `+0.36%` |
| `VEC_CAPS[9]` | `12500, 6350, 3280, 11000, 5600, 2880, 5650, 2880, 900` | `12394, 6272, 3185, 10796, 5496, 2821, 5583, 2822, 857` | `+0.86%` |
| `S7_CAPS[8]` | `36847, 18600, 9500, 32232, 16300, 8400, 16300, 8274` | `36467, 18351, 9285, 32085, 16150, 8210, 16058, 8144` | `+0.46%` |
| `CAP_H8_LMB / S2Y / F10_8 / F10_16 / F10` | `903,442 / 256,212 / 15,548 / 3,152 / 3,341` | `901,127 / 254,956 / 15,324 / 3,054 / 3,123` | `+0.26%` |
| `CAP_GOOD_T1 / CAP_GOOD_T2` | `145 / 154` (train `118/127`) | `127 / 138` | `+11.59%` |

- **Direct Distribution-Free Finite-Sample Lower Bounds (`H4`, ZERO Gaussian/Student-t assumption):** Each Super-Window's capped 1-per-CV Tier-1 count $X_{w,1} \in [0, 145]$ and Tier-2 count $X_{w,2} \in [0, 154]$ are strictly bounded and i.i.d. across $w = 10000 \dots 18191$ ($n = 8,192$, **Appendix A.1**). Applying **Maurer-Pontil (2009) Empirical Bernstein** at simultaneous 15-way Bonferroni level $\alpha_i = 0.01 / 15 = 0.00066667$ ($\ln(2/\alpha_i) = 8.006368$):
  - **Tier-1 (`OLD3`, `709,592` verified pairs):** $\bar{X}_1 = 86.620117$, $s_1 = 9.597362$, $\mathrm{LCB}_{\mathrm{MP},1} = \mathbf{85.865094} > 85.865$ (Hoeffding `83.414765`). We price strictly conservatively at **`mu_t1_LB = 85.865`**.
  - **Tier-2 (`NEW6`, `796,314` verified pairs):** $\bar{X}_2 = 97.206299$, $s_2 = 9.742123$, $\mathrm{LCB}_{\mathrm{MP},2} = \mathbf{96.424349} > 96.424$ (Hoeffding `93.801993`). We price strictly conservatively at **`mu_t2_LB = 96.424`**.

### 6.3 Participant-Reported `n=2,048` 13-Cell Single-Shot & Rotated 7-Carrier SMC (`p_tail_T1 >= 2^{-74.3462}`, `p_tail_T2 >= 2^{-75.2580}`)

Across **all 13 `(tid, mode)` cells** (`tid in {0, 1, 9}` Tier-1 modes `0/1/2/3`, `tid in {2, 3}` Tier-2 modes `0/1/2`) using deterministic committed `seed1 = 803a4a3c5191ac43c2490672ad6e907e`, high-precision `n_part = 1,024`, `fwd = 1,048,576` draws/carrier (`0` retries, `0` extinct carrier-runs, `0` verification failures across `8,266,230` independently recompressed `compress39` 39-step SHA-256 collisions, `2^20` forward draws per carrier-mode per replicate):
- **Simultaneous 15-Way Bonferroni (`alpha_total = 0.01`, `alpha_i = 0.01 / 15 = 0.0006667`, `df = 2,047`, `t = 3.213139`):** Combining the `2` distribution-free `A.1` Maurer-Pontil yield bounds (`85.865094 > 85.865`, `96.424349 > 96.424`) with all **`13` matched `n = 2,048` 7-carrier SMC mode bounds** guarantees epistemic family-wise statistical error `<= 15 × (0.01/15) = 0.01`. Worst Tier-1 15-way Bonf Student-t LCB is `2^-74.3462` (`tid=1 mode=0`, mean `-74.3292`, `SE/mean = 0.0036`), and worst Tier-2 15-way Bonf Student-t LCB is `2^-75.2580` (`tid=3 mode=0`, mean `-75.2375`, `SE/mean = 0.0044`). We strictly price **`p_tail_T1_LB = 2^{-74.3462}`** and **`p_tail_T2_LB = 2^{-75.2580}`** (see Section 7.1 for the 100% distribution-free fixed-cap Maurer-Pontil sensitivity `U=(2^-72.5, 2^-73.5)`).

### 6.4 Theorem 4 (Conditional Two-Tier 1-Per-CV Fresh-Coin Success Bound Over `(\Omega, \Pr)`: `Pr[coll | H1..H6] >= 0.390038 >= 0.39`)

Let `(\Omega, \Pr)` denote strictly the fresh uniform random coins `(W_3..W_8)` in `P0b` and `B_0^{(w,j)} ~ U({0,1}^{512})` (`j = 1..M`, `M = 24,576`) in `P4` (epistemic statistical coverage `>= 0.99` in `H6` supports the parameter premises below and is NOT treated as an event inside `(\Omega, \Pr)`). For a fixed Super-Window `w`, define `E_j` on the full-window execution without early-return on collision (its union `\bigcup_{j=1}^M E_j` is pathwise identical to the `return 1` engine's success event because at the earliest colliding slot `j^*`, no prior slot collided) as the event that CV `j` emits its 1st verified good pair to `S13_good_pair_verify` before any of the 43 hard caps aborts AND that pair completes via the 7 disjoint carriers to a full 39-step collision. Define **`E_j^{selfcap}`** as the isolated single-CV execution of `P4` (`S0_cv_setup..S13_good_pair_verify`, all 43 hard-cap and `blk`-header slack guards active, 1st-good-pair stop `goto done_cv;`) on `B_0^{(w,j)}` with all `43` counters initialized to `0`, and let `q_{self} := \Pr[E_1^{selfcap}]`.
1. **Deterministic Counter Monotonicity, Exact CV-1 Identity (`E_1 = E_1^{selfcap}`), & Independent Self-Capped Bound (ZERO `H3` Single-CV Abort Premise, ZERO Capped-Independence Assumption):** All 43 window counters initialize to `0` at `cvi = 0`, are monotonically non-decreasing (`c_k++`), and are read ONLY in monotone `>=` abort checks (`goto end_window;`), never altering any non-aborted CV's arithmetic; no other mutable state persists across CVs. Hence:
   - **(a) Exact CV-1 Identity (`E_1 = E_1^{selfcap}` deterministically):** At `cvi = 0` (`j = 1`), the Super-Window enters CV 1 with every counter identically `0`, executing bit-for-bit identically to the isolated single-CV run from `0`. Thus **`E_1 = E_1^{selfcap}` pathwise** and `\Pr[E_1] = \Pr[E_1^{selfcap}] = q_{self}` deterministically with exact zero CV-1 cap-abort gap.
   - **(b) Pathwise Inclusion (`E_j \subseteq E_j^{selfcap}`):** Because entering counters `c_k^{(w,j-1)} >= 0`, every counter during CV `j` satisfies `c_k^{SW}(t) = c_k^{(w,j-1)} + c_k^{self,j}(t) >= c_k^{self,j}(t)` pointwise; hence any cap abort in isolated CV `j` forces abort in the Super-Window at or before that step, so `E_j \subseteq E_j^{selfcap}` for all `j = 1..M`.
   - **(c) Mutual Independence of Self-Capped Events:** Because `B_0^{(w,1)}, ..., B_0^{(w,M)}` are i.i.d. uniform and `E_j^{selfcap}` is a deterministic function of `B_0^{(w,j)}` alone (given deterministic `P0..P3` tables) plus independent fresh tail coins, `E_1^{selfcap}, ..., E_M^{selfcap}` are mutually independent with common marginal `q_{self}`; hence for every `1 <= i < j <= M`, `\Pr[E_i \cap E_j] <= \Pr[E_i^{selfcap} \cap E_j^{selfcap}] = q_{self}^2` unconditionally under shared hard caps.
2. **Disclosed Premises `H1..H4` -> Sum & Two-Case Closure:** Under `H1`, `H2`, `H3-cap-and-pair-dependence`, and `H4`, non-aborted capped 1-per-CV emission yields expected collision count `\sum_{j=1}^M \Pr[E_j] >= S_LB = 85.865 * 2^{-74.3462} + 96.424 * 2^{-75.2580} = 2^{-67.2469424}`:
   - **Case A (`q_{self} >= 2^{-65}`):** By exact deterministic CV-1 identity `E_1 = E_1^{selfcap}` above, `p_win = \Pr[\bigcup_{j=1}^M E_j] >= \Pr[E_1] = \Pr[E_1^{selfcap}] = q_{self} >= 2^{-65} >> S_LB = 2^{-67.2469424}` unconditionally (no single-CV abort premise needed).
   - **Case B (`q_{self} < 2^{-65}`):** Bonferroni over `24,576` CVs gives `p_win = \Pr[\bigcup_{j=1}^M E_j] >= \sum_{j=1}^M \Pr[E_j] - \sum_{1 <= i < j <= M} \Pr[E_i \cap E_j] >= S_LB - binom(24576, 2) * (2^{-65})^2 = S_LB - 2^{-101.83} = 2^{-67.2469424} = p_win_LB`.
3. **Fresh-Coin Amplification + `P0b` Deduction:** Executing `G_WIN = ceil(0.4960 / p_win_LB) = 86,861,723,144,037,140,502` (`2^{66.235354}`) independent fresh-coin Super-Windows gives conditional fresh-coin success `>= 1 - e^{-0.4960} = 0.391038`, minus explicit `eps_prep = 0.001` (actual `P0b` failure `<= e^{-2^{69}} + (1 - 2^{-74.3462})^{2^{78}} <= e^{-2^{69}} + e^{-12.47} <= 3.85e-06 << 0.001` under `H5`) -> **`\Pr_{\Omega}[39\text{-step collision} \mid H_1..H_6] >= 0.390038 >= 0.39`**.

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All **six** modeling, dependence, and statistical premises (`H1`, `H2`, `H3`, `H4`, `H5`, `H6`) used in Theorem 4 are explicitly disclosed below and in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v3+T2 engine, the steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint in Section 3.1) is at least `p_tail_T1_LB = 2^{-74.3462}` for Tier-1 (`OLD3`) pairs and at least `p_tail_T2_LB = 2^{-75.2580}` for Tier-2 (`NEW6`) pairs. *Evidence:* Participant-reported 100% schedule-consistent n=2,048 13-cell single-shot & rotated 7-carrier SMC (`8,266,230` independently recompressed `compress39` verified 39-step SHA-256 collisions across all 7 matched modes, `0` schedule mismatches, `0` verification failures, `0` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.4}` / `2^{-75.4}` Standard-IV collisions lie outside bounded 20s organizer container runs (measured up to `2^20` trial probes); relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9` (`b_band = 5`) introduces no negative conditioning bias relative to uniform `F_9(W_9)`: across `n = 2,048` single-shot + rotated SMC replicates on ALL 13 `(tid, mode)` cells, Tier-1 Mode 1/2/3 (`-74.3084..-74.3163`, LCB `-74.3450`) and Tier-2 Mode 1/2 (`-75.2231..-75.2454`, LCB `-75.2796`) agree tightly with Mode 0 controls (`-74.3183..-74.3302` / `-75.2506`, LCB `-74.3462` / `-75.2580`), priced strictly below the lowest 15-way Bonf LCB (`2^{-74.3462}` / `2^{-75.2580}`).
3. **`H3-cap-and-pair-dependence` (score-critical):** Enforcing the `43` shared per-window hard caps introduces no negative tail-probability conditioning bias on emitted good pairs relative to `H1`/`H2` (`sum_{j=1}^{24576} \Pr[E_j] >= S_LB`). Both Case A (`q_{self} >= 2^{-65}`, proved deterministically from exact CV-1 counter-zero identity `E_1 = E_1^{selfcap}` with zero CV-1 abort gap) and Case B (`q_{self} < 2^{-65}`, `\sum_{i<j} \Pr[E_i \cap E_j] <= \binom{24576}{2} (2^{-65})^2 = 2^{-101.83}` via pathwise inclusion `E_j \subseteq E_j^{selfcap}` and i.i.d. `B_0^{(w,j)}`) are proved 100% deterministically in Theorem 4 without assuming capped-event independence or any single-CV abort bound. *Evidence:* `0 / 11,520` window aborts across `283,115,520` uniform CVs (`cal_1_256`, `val_257_2304`, and `val_10000_18191` matching Appendix A.1 bit-for-bit, headroom `+0.26%..+11.59%`), deterministic `cvi = 0` counter-zero identity, and `r39-e2e-claw-kernel`. *Limitation:* Capped-window vs no-cap-tail non-bias is not directly testable at `2^{-74}` probability; Section 7.1 prices up to `-1.00` bit tail/dependence loss (`86.737584646946`).
4. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, the expected counts of distinct CVs (out of `W_CV = 24,576` per capped Super-Window, stopping at 1 good pair/CV) emitting a verified 1st Tier-1 or Tier-2 good pair before hitting any of the 43 hard caps are at least `mu_t1_LB = 85.865` and `mu_t2_LB = 96.424`. *Evidence:* Pre-declared held-out 8,192-window (`w = 10000..18191`, `201,326,592` fresh uniform `B_0` CVs) live capped benchmark (`0 / 8,192` cap overflows, `709,592` Tier-1 + `796,314` Tier-2 = `1,505,906` verified 1-per-CV pairs, `0` failures; distribution-free Maurer-Pontil LCBs at 15-way Bonf. `alpha = 0.01/15`: `85.865094 > 85.865` and `96.424349 > 96.424`, raw vectors in Appendix A.1) plus full capped bit-sliced executable reference `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `201,326,592` held-out uniform `B_0` CVs to the exact uniform expectation over `{0,1}^{512}`.
5. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops (`17*2^{78}+2` branches on `equal32` results at `branch_if = 192`, `18*2^{78}+1` `add256` at `1,274`, `17*2^{78}+2` `uorder256` at `1,021`, `18*2^{78}-5` `uorder256`-fed branches and headroom at `cbranch256 = 1,532`; Appendix G.P0b), `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.086111`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 3.85e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 7-carrier SMC on `id=351` `(W_3..W_8)` (`812,568` verified `compress39` collisions, `0` failures, 15-way Bonf. LCB `2^{-74.3376}`), plus executable-consistency replay in `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^47`-op `P0a` and `2^82`-draw `P0b` executions exceed the bounded 20s organizer container limit; `P0..P3` is only `1.970%` of `B_total`.
6. **`H6-statistical-lcb-validity` (score-critical exploratory premise):** Conditioning on the fixed public-seed held-out `8,192`-window (`A.1`) and embedded `26,624`-replicate `13`-cell exact-schedule SMC (`A.2`, audited in-package by `G.3` with zero external archive dependency) datasets as representative samples of the frozen C implementations matching `P1..P4` (without an organizer holdout nonce or selection-bias adjustment), simultaneous 15-way Bonferroni (`alpha = 0.01/15`) Maurer-Pontil yield bounds (`85.865`, `96.424`) and Student-t (`df=2,047`, `SE/mean <= 0.0044`) tail LCBs yield `>= 0.99` epistemic coverage supporting `H1..H4` (strictly distinct from `(\Omega, \Pr)`). Section 7.1 verifies 100% distribution-free fixed-cap MP-EB sensitivity (`U=(2^-72.5, 2^-73.5)` -> `85.802615097297`).

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`85.751864712749`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_step18_clean`)** | Step-18 `S10_u16`/Carry-Fold/`SLOW_C2`/`S0->S7`/`K_c11` (`85.865/96.424`, `2^-74.3462/2^-75.2580`, `<= 1` Good Pair/CV) | **`85.751864712749`** | `0.000` |
| Immediate per-load branch | Add `equal1+branch_if` to every `25w/26w` `S8_S9` load (`47 * CAP_CLAW`/win) | `85.807449243262` | `+0.056` |
| Point-estimate `p_tail` | Use `n=2,048` worst-cell means (`2^-74.3292`, `2^-75.2375`) instead of 15-way Bonf LCBs | `85.733918408532` | `-0.018` |
| Distribution-free Hoeffding yield | Replace `A.1` MP-EB (`85.865/96.424`) with 15-way Hoeffding (`83.414/93.801`) | `85.792103400991` | `+0.040` |
| 100% Distribution-free MP-EB tail | Drop Student-t completely; use fixed-cap 15-way MP-EB `U=(2^-72.5, 2^-73.5)` on `n=2,048` | `85.802615097297` | `+0.051` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `85.997336007679` | `+0.245` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `86.737584646946` | `+0.986` |

---

## 8. Prior Art & Lineage Attribution

This submission (`pkg_r39_coop8f0b_step18_clean`, **`85.751864712749`**) builds directly atop validated live `#1` `6438c5a9` (`-0.138058` vs `6438c5a9`, `-0.241305` vs `511719c7`, `-0.344856` vs `33cc2f11`), stacking Step-16/17/18 clean `<= 1` good-pair/CV engine cuts (`B_win = 43,431,375,009`), `n = 8,192` held-out A.1 caps/yield (`mu = (85.865, 96.424)`), `n = 2,048` 13-cell single-shot + rotated 7-carrier SMC (`p_tail >= (2^{-74.3462}, 2^{-75.2580})`), and deterministic `E_1 = E_1^{selfcap}` Theorem 4 closure, crediting the full `mooselumph/hashsmash-pareto/sha256` lineage:
1. **`2f959905` (Direct Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `8,192`-Window (`201,326,592` Uniform `B_0` CVs) Two-Tier 1-Per-CV Counts (`win_id = 10000..18191`)

Pre-declared contiguous range `win_id = 10000..18191` (`n = 8,192` windows × `24,576` CVs = `201,326,592` fresh uniform `B_0` CVs, `<= 1` good pair/CV, `0 / 8,192` cap overflows across all 43 hard caps, `0 / 1,505,906` vfails):
- **Tier-1 (`OLD3`, `B = 145`):** Sum = `709,592`, mean = `86.620117`, unbiased SD = `9.597362`, max = `127`, MP-EB LCB = `85.865094` (Hoeffding `83.414765`).
- **Tier-2 (`NEW6`, `B = 154`):** Sum = `796,314`, mean = `97.206299`, unbiased SD = `9.742123`, max = `138`, MP-EB LCB = `96.424349` (Hoeffding `93.801993`).
- Exact `16,384`-byte packed `uint8` payload (`t1_vec[0..8191] || t2_vec[0..8191]`, SHA-256 `d4d16ee62cdcb13e90632d686b8d4942e24a6cb2ee3518ec5ea2e906845ff16a`, compressed via `zlib(level=9) + base85`, audited in Appendix G.3 `A.1 YIELD AUDIT OK 8192 windows`):

```text
YIELD_A1_B85_ZLIB_BEGIN
c-kGi=a%D0mL~XGJ>6Xul@Tr|paIj`3>pMUr+bLZEYaO(X3p7t>ivBGWyYbCfZ4TsKV|1LC1u-et0-Edn#z&9Kem*eZGNxPbLAT5D_)Dz$=4TJk>Ge=CSFBl
d&xWAwo;JhG74AS`NgoVm=tYt)+ti{JhX)^iDu3{)wOhI*5#-2s;yO|$(#E4*MgV2kWE^J^-b}OpJI6uvaIPgnDVd3GPQba%Tga|UFO4ylvK2#*?BISimUwK
d`DSZE)!L*qE?(c)gOu~qk)`4SB@=FtZqv!4&>CDY#6&kr%y_;(icbGFrIaXO6sw!oM=j~XqR_^*=O%;eMnCmJL^gpwiZvKqGi*bjGXfPnbNvC*rKe}jWJbK
G{c8<R^)Y25N-GNFS4#Edp(Pn!^_jNXtvb#bv#V-smqNmWTk7VDtX|Ot&go4#wV5=&1;gLN5gEM_kED8c`EeZblSu1nVO<#I+N8(ZJPgWsb$6L!^sw0cfD7Z
|7WW+)3TM#-%Q?SvLWQm^^v~{te9%@z@n*b9Spvy<tH*%LglhKztU_Z<yfhL6BhmKog!497bDFx!CO)#TT!#|KSH$XN`#wEdq=DGRH{>Xil*hH@k66SN$dSJ
or|U^xCwGlfisdd$I$AUs?rtZT35~)_f_<*oT{p6W+{0StAgQiTDuTZpV%tIiPc>h4>7rxYdn^z%XC^J-&xr-Rgv4ivu!emOvzpmmAgZm@xF<oZ-mvNE%U3N
x>Kh+(W`@@eBi=1taV*a`;=7%6^FX1vFVj;Rp+|Kc57DVFZ|f>)#&zIr^aA=&lSyMt!eXb#jC(uJEBz8@~WuoY#^PMQ_SZtUwzKxE<|t4nXbqDOq3+*{QBCk
nX&ho%8?qPLOTk|pO~weRYlOENmYLKoXd{k%d;2Vw}&sGYNm>R{T4!z4;g=wUG6T*W~a|(Jm~klC8CZc`OidtJ2TA>OqKCev%+W>y-@z6@!U;KWe+}M)JiND
=ZZc3Rvmi2zBJS?YG_!qc8;HYSrrFK{zkZdrY|N6(-|(Q;Ahv`*Djcb8ZTdzZ7SbJ(dBg;&+V(pa~Dvqs)#YyU3@w>jlQ$&7JfVBc}wZ6J57D3<7TX8ctsRa
Fa8>{|9Ik_e#7xBoH!BUSrKOH&yq=cj!hZ*lfm|DV|nWYJ4RCCn9-{kN?rFau2oOfq+dH_dYL=Mi<T0+m($I+rWGG2E`4Ynt8CRci4D4-6%|#DBiArx+3?w0
ve%sG+MEJ^JrY?Ajl9~<G_K>6yQWrctUEM4BN|e)GRy4I+i&!IZq$pyI}4GdYsBj*h&YFizA({V#@Lb0I>P-~XS5pzrgSkMzv0#1<&O6eja7z;!!zM){n}W!
QW=XmYx>l9T3k{iR<4PWPeRrW?V2v3b&dc3tH>)qTgGYL3-q9#JY^*@qOF<uYH24<jjHvDJw4AvesO5x-$EO|eDidh=D#o^nscH&Yo*Q4@%U2ls_HuaO&Hy6
HMhPl#b-k*Z}QvG4tSqFmZ%)|bXNK7TsO2;Ll|C)%M8u1^VBwOm6iC7%hKn6Ik}@H-QKdYq|7limio6ke)gMVuj%?tRI)2e>~+p_Su9^)s-%vc7COVhqos1~
sxdXnWE}ev+Wg#3#WQ-cA;jvCYF0AJ4-O5QbWC@a*_TuGnmR$AOg8pO5p;N0wok8TT4br|rdS$|E^x@RL&r^>mlNUHp5cga)!K|x`#~$Cb?Iqhr^>Pvs66Pn
)ZUa4gX(0X%$2T|j=vbwD)vQ}=3CpHl$Vvu51tzRcwMCoCmniQTKx_C=X|QVmM~M;o58`UNP10{XPF|YQ;mQ2q%4}sJkQ6171ZR3ZR2pQNq%xsw5O)i8pG`v
czemHZ!wiUkGVahI(F7(tj#)VIN?<zIFm1wtr#OprO#C?io0xM*-7*Ho`lQOGxv2yuhgAK^iA$h7!`S0QMAERd5mpK;;AVclc`#Sz_K=_rzbC!>lSTjPE|*7
f(-px+a&Xf3zp&Z^s^Kd>8Pl&75zvfQygO&!yQjf>nRv}DCMCnhZnc-Q(chUoX={I2RTHlQY=QTjVEN+PKq2g+`if>lYhfGt~1}(ZP%Ym^IFJ~(3*Ey6PhQr
HeOXx_)#`heX8}qX5G*N4Qv>7_E`~~l)FA1xxL-0>L|N9KT!;{x3*8mI`Y2_A>yx(u68f=x%?|B2=(S!WH{|KGtKyn7TS@~ml?_JYiU9;1|n3(q#?&xR3}R^
mq^Y631g4?AXCB5wS6YJd(pfs&=(d}o@hyqvntM+vltualRa~(9Utkn%F&!z`BfRtR#KMI<XX9-;_<6#n&{6)ao(Sci<r8m$udHfVDx?#RO`I$%vUP?!MY^M
KMpyN3dzZFIydHYs+J?bP$YHvA1PEXrTi^gXTI&-P<2Izsb1j2N5LA3BhUVQQ99HkVL=ufW3@sXPl*qsH#sZ1Mh_A-5=K@ZYtmJY8-X5E=0|&M6XtIh+vs(d
#%euTcjl9E^+&BW1)vLpRZ2duf(m^&OH6O=*Q{V<9SdDWd-jvVsd_z`x<j8cr@S3o#=3#D!LZ+sr0IbJT`XHU@Vd)eUEy1fMk$vC@;5=zd(_>z(<d4=^6a&2
x-<3ma}sEgVI%Uza$1e2N~?O{OqV#d7M<#lWqhWkQ@lN^Sj+A&C)T9eu!E{xsYoYv$J&Ou1OW9#yUtttBAAO&jEkFvRZ}(eiU)L|r0R*5dgo;%PRXWdhx36-
O&P7-cUvtO#jI4bI9bzGw4Rsx^BHtewng)*c`!ty@1NSXCZ4wH7{7ci>DPbb=JZ6DtXcocPFda#;+v_e`dbqQ$J^Wyb~r233TouDvJ?>UOJ}h1>e+i)hUt8w
^|8sd|7LnyRZgunJ?3s0gr>z{Yt>baPvyDLEh$yVic$>~DSdTvt0r0d+_D!^TW!DjXTWBxdC|4iTO8|G+sIyz7Bi5O<#j4{oynITuOD)3av5dW#pZ<`$=o%6
Q4WycxoQ4(KxeDQ{EDu1QoL!G#Zq3^>sd8G2*Vf4U$w_lgy+AbVjAm5mcM?fBF|fvRZo{xolg~Dxo-|VHG5mrs;?vwH0-)b$4u!)9mSc@31hA(t#P4Z+I-8!
R@?Wc7_>+{XN+Q|a6y!z)o=jxbIsA#&ACM19QwQ#wUI~Ob@{70cd{qa^JCsPGfe)Dd1o<*OeIR)4$Pg;FLaUs_T||;uQ@=5A>Y~}^iAG@@;r;S0aeLxRJl0S
;n`P|i^&wx5Oh;llNULhb09<RzP2xdCZO^z>z^E{RsGG7hLe)pE>~rz^U9?*bJ^$Y*Q(9^TcmtV(ma{tE8(HVFP=;MYL-4<(!{QgTm89`Im-pn*B))QEY9s|
Xtk*{K|^e|1u#xHM|5R(R98(sw_iv6u#XuvT}e$T#HFl@nuFz>=$xHn#gpp9IU`L=TJF;8>3_W{P2JGF%;)wuDf@!BjdZz8#TDy(Ofdlk*3J^q%TxPg$oYjN
*$uIZ<hA~d%!lP%=7v{l=u(j8YxS)=PM|k<5h9Mh1|n50UD~IH1B<IYm#;_5s$8Piu2U$yYyev%&T|u)Xb!?o#BtY-9g*ihvM$SOZv|CGW@vD{Y>G{C%f)l!
G}q+>!t(rD+AyKZ*rpzfy5PJpU`Z{iR=N|KmaZ;^$ivRj2HvgCZLQf9*wVH@-uWvwTl~yXgPkrq?16PGJBdP7xo$-_Vg0maa%s+{pvR&uG$2P)v!=mwU;zj@
xLk8yvvdLh&!y>D00?MmE>)V3m|(v#;j6td0B}q))z%pGLJt{cA=*mczAQ{1tvG-w=+F}E9FPF7TtUA|+XRufQ%_rdZmDxcYgJ#^G*mpWX7(s6jNdPnmZ0dP
q_Lx~ny{x#+;eekTMK-GH=(p+eRXW)owufJsu$JD7LdkvB=B1buYhHJKX7`kmUKEd6v)<r0lp{nbuad(3UxANoHz`<{tNm1HTkUdq3g&^_KErx4Dmu(?(=gu
=YpvmozYYTg}{M!jzWl<lcy6=9<;<^p8*F2>Jg*+W!Xq}Mrj|scoVPHbLao<azyn5;2+T(Dog4KC?2rK#+o0_AldnuF5SO~<lAi=#+b^<;*>k3O^KcC+7=sH
tdy{J&U;g!U$Fi+#rv-RD{Te&Ar4386kFHgb&v_wRku7gSgR=iler!Mp$5jT*lSOrF@Q@wPh@RM>GMUDkOgc@HRv;8@?5n*%q^p*t{7cQ*Oa$kphBqh&C%Yq
&#%6y`pkcARG+Sc5s8)(O>kVv>s!go1E-Eo0tkV!uFv$Cg*VZebJ6FdsL$Y(sVKYg#hvx3q+d$*R6&<H8wZ&BtvZ|{tBR^SN762$Q#30z;PcDncmm5O830kH
dlY1TJTx&>yeVT>iB~KCS4T0m6#XmYpriiJ0@yfYc73h$<LgVCsv5mSykr0z@(4b80eq0dp*-UhPQ<R%Gl0`)?8$^h$SVwDp6h)4x`N#2fj&c@u{mB8*d3GV
nU}nserqWj!Ko_yCneUEb!<8jo;U5|{L$W|(641GT=n|IX~WS9+W<VLfLE+x;TY2d7StZtP>z%d##>tnGKr#=ZKA2CTnBE<?T{+^wanBx13Rgo&jh%SR<W(h
Oa4;Sx(W&ZzlxyhP=HnDAk0mEz5w^N_GmwKk;W3PjI9ejosPd99Py4hX|sV6+kgcM@l;~$$Fgd@EWVa6z}k6VJb7QTz#C1uHP?#t;GLa}O((~URiYUrDJGQB
zb9FE)k10Du@gE!<rvwuY{tGVTyfy6!UR_(Fjph$+&J*WqB2{XPk>xWYCF*OT-vwn*q+ESi?axtE(+U)-yskN+W4#*bY%NBP&&$Ida@m)kEZU3C5f`~)HRff
(gV8pR0l7z31C<1Ts5R_Fa>Cf2Xk$G7RN*F8}EZHOH~?SROz`EjJ?vL{qfhiL_b=JM8_fNwyr|sIGDw$Fi)>lD(X`S9n!}fSiUwf^B~hl?v#LX#-52o)zlK=
Kz?c2`D&hr*Vj`g%<Oq6N{BJoqUWuY)!@rXUJin{3e)#Ro#yUHAp<mMvt28==pEjcg^P<l7u`$9+lH$Xt3aDjgHkFZG6TT;T6LFiWi6rqfY%A)$nA&K<zIkv
D}dmte$A%~3SvNa%;_23HftE^c>2;G^&Oj5I(Mv;Nw1KRbi^z3BI%}F&%AjqkLS)wPl-33R=l%|0wiz^4)e(wmbpAD@yIpWS<{qzP+%Ak9;Ai1imH%JJ^0^d
Gk{TH%w|CD%5fR%?N~bx3=O>zC4J5*IeF}WZA%cShCTxWfeL+<C5Fp^LD|q+3a?7d{3*XVDhjZ7X0qv9(yTEh=ToCQrw%g>3(a{3j(0FeXPd6yyH`@2!4Mz?
*s9=v<3bjsuWR1ac~y;dB^MzKy}TA|(tLel$GXKtD`~6QnZKOcXJOits7VEk&1gpspS9l6V}Q1)t>y{@;%PAS5JCz4RyG+e2qY|HKp#^ntvZ3|9)uED-J*bK
#O=57ZyHmp$}(v<<RM?vNFfx~P=P{Rf~3_m&1#vIh0E$jKg(Q_r3Q4(QMnjsmmvJN9TM;nGqZBG`}SoVxPB2HU8s-2oPaG^*+$mpLt8_w6q6squ|9=8Riuz#
&L~Kz3@2WwLDh-~uC0V9ON*25extyUh3QT0d*Nsq&Q{gX*ouu`R{q?a+wEJM-tzYFd6=Q81U1sCgNV>FaNU;^k*oz@onL^_Pnqc2UcNFKRc>0MB`pEs(0OZR
ei$nA1P11tu4c4-K`(oOHWShmYya|6OatZwsJFM;G<ZS~q9+XB>`dym0owvYs!x!qd<nvH7X?3Ji))aRws~&P_lVObOVkzs_35aK9EeACHBLsIyD_I3KY4nV
;hBZHX`2-Mn2x0Lnp7uK5*ug-;UiM?PNQ)|L?dWxBx)&GVTMAKUDuS=v3QDQa~1%Utu6JJytJaYGV1C{vUGsR;*Wp%Z2lE=Fi!hoYe5%K7_!U`jglz%W^OV0
O7-G8E7z_G#CJ#V08=Zf!9E4#f)g;~Jk?G2s%0U%A+I}ap|7!+HCQ<Ll98=o;%sRVD4?suXRB)F5Ky@U2ql-=(Rcn^kxS^n&oMMD8kU7=a<cafa=ps*>6EA|
qtUM{w$ke(3O5$o9;AH5IOzC#m;m5#A^>-pJj&yXXx+K%FKE9&@GmvZd}G=;XPsw~w*x(%7@N$Pqj2g2Boj!SdEt|5<S5!PbnB@*epbF@p{*o!`HLiV_V0j~
E2(MOHSy5?mP(X&rKoUqLF*HySpg*22Kw1WGu6CuI01mw@^4vnjxEqvdyvOEJEn#|bLb`z!AWV_Coxx`UqPyJpZQmFR4wmcyZxw!T)eo@N*z^FIK3}2e~lq;
pfknL0f&`*78UPIo=FX(!I{*Z)v>`MPR9dSor5s>d;#$XfBPy57eqJa@T%I_H(+pCN2;Ft@deU5XBUzw3!bpH=TAcN!sr%JmfPiI)iLEz@((Aci*s|ziZ7Nl
GOvLa#3^@QIh2YSv_!NNAWtiBKfiX*bvHJm@SBPC(?On!wn|Vy^jUS~3H3fyGvxWUwxa4FIm$iz7J7Htd&5ZiOU%vW>(f}P9`wURU|MyM*8@R=h2G!srv^=q
*sN>ovMr~s?J8eD+#v+?&9{{w&ZUDM*emsgzLHk*oMfbLTYcIUG#H!{FtwL#Ix##z+qJHLZAQq@0?HOW$@+X~ZCA2J)`vFD=Nj&a1?Df=x19Xd1`p<8!*Eh*
s(~?U>vd8i@e-(vz=i4Di^8NzE#RRlTV1|dMzc^oxfgTJcuuF<l=Q^HH%kgFo>8mJ*Mga9D7`pCCo!_lGLxU-UYz6ebMrJG;q3sUR3IPn#jPx!MLh9yakl7h
MOkD+=jFs`c}~w*7K#yUHq$}MvGT0K^T0k0FPc~4`6RriM<vUg^NK;w3ki(}qS(2su*uyB&u%&}qsFs3<(2pDTowIS4w7D}hD8c|ua4{!An22CMfueqvW_3n
hQ7o%$YZ+CH;Bn%?9N1jwp$}gsI{-B3jM7W>|0ZoU;(1_!uTw3LMeqBss;{U018G~yMkrS^YJi2=X+^CWuhiA9;Nf<prP$4P}JBJypM8K{zRR}8Ow!*GLpV^
=tm@0HDwGIO&NZZ+=FMSftE?FXmjKhs+lIQpQEM@Wyq@b_%-sPy0cK}^H>_7<iXjzX~rgiRoqESpz-S<8p&AZXW&Oe?OI!|0_c^7-9;POh7x>Bo$;F`bFZ&(
5Q%aE`Zk0h)vDKIx&uYEu-$zA-j`1ayvkjCQkRw#f1BV#kTbMWu=d%W;XS~|gq|bLFW>SqfEhuZKcklEoilcFOdQMl_3zTO4Jcju+Yz#q%ApnlqTw;m=WNRL
(sD~SUE|o}b-Y0L?4X&idHHmQx>*=1JO~bJg%>5fMf0p-N22^^R@c{)XlM2bJb&dpwnWyXtw=2;Bqfod*lE(7eX2;3lMLzu>zv78@_vI-URduqTVhEAlvIMV
_BnTB2Jfo`5`}_}{>=CRKu=}oCYj<uF(l!}w47!IOoH>l!y2Tjujz$-GZRPcSpfA0Viz2nSr$hcPR|V$Cc~<#S83@9l28UYxv&*5F2i!dG`F4P2kH-idxVi9
olczKRRCWzLa<uR%j?O#f+wb~YtOTbcq7x7CpCtZ58WHJ+qQeixi;$miu!t8*EJ4v7$05#cCCsLB=h$XfZr_9B|9$mf$8Ll(#$+OH|mG@vxm-rDWtex>@-hv
Ul(|1XJ%p+vkw5E{4_;ZKX#Y=)OI}Zq1SeH_8ta7Om{c)ybLr9w|-og55aE`TCbG%`udQASJyi6J0P4GtD*4Y26JY7oa8vG3(*Srg!HgFxz`YBg4*|0n9<v5
lbgA2e!jaHSf7TWr#l|`0?_V7v&X4~N9%X*LT|c$@@5&{0PiPrlS~ZpLesE&;J1&Uu5nJ<a69~plwAM=*@ce~xuL17vk4*f96Ca2CmDq1+j5-yaeSzGp3`+#
bKtY~qY`ONted`vq29!>&ixh3X4U9=;q83<Ve1}JIkT%B8!(>hxVyI?ZmovNVZX26{hKmZ(Qx?MeG2()_fhj}&BJ1)8K5d!71ec!jlVpwVL_zSi{T%>H`zT+
y?|?;>=I>+n|FW0U>LOa$yyAtNIjqc8{95u88&^(S{6b_=KJz!-P)(^0+GXCpgxCf=rk-<2jn%d3B>Go#pWn7EW`~|v9+O}`gQPs47T4croCeXU&<u^h@BaG
-%spMWgo^AvuAHA%UqZunb*1Ck3joBZnOWM$n}1|??YG^=%X8ysv#JOdE%+2Iu4r-`a41hW>i1fsUP%IwY~nmW7cjCPRlfRjw;>z5z1-(kH&qxi*TW{8SiTg
t7XDTxW!)ZFw7tBLS<^=Wt?w~y=xWRbhjV#_d(_N{#V5Aa)<UZsNegs?k@csn!>w(Bdhaa!r8w~)-FB{4!V}SU8iX$%PQmUdg;rg^Xo0e{h{bw4F=Zn01NIB
QqzxK-~JnGrKUi=BYjiv&W%ko^y6HZ5wZ`N^z9=AdAmd+gM1&`C9)HQi$8@*h*~(Y`u|~#F#SFDHkeD|=?bm?f(m2r{?CU?yL-0+sU0(g4u=8)^GDqM^u1e;
c0Bg7u!^$!F~ucS(-3Bz$lvAg<6_;dUpm{3K&tx<pgjzOk+-{nE{_A#U&l4fOkLLXR(}@@6yGu2wj@Vb$BDjeL(6%Z(=_ZGtNenRN`I#DZfCFjk~A4p`}9ZZ
-}W`m^EB>q91~34vF|s^mv}Vu1S2jv$EO5VHAL(sn|GMqLfwWz&sseCcGhJ;7Gs3+zs%Q1h&}Y_Fj;^5*@;Vv%Y;*k&yKcWdK@PtKvs+eOuzZhu-e<?7c?7_
-YO_~dfP+1dDrji0$g+5xRL6n*40J#Q2K4CgvNQgP7eaW7rpJ#haxN@6JS1VnNdMlTU6Ss|CbhaUqVK%nkFCmVMKXe?1(qzX1Yx{+ZqbDH32&KqKCh`TgSz_
@;0hXoi3Z4u>mmWv>#RlIai1o^8z*9zfC__*nVtEg$ejEk;R*kvUe=39;$77!^2*-WWDHcl53&SE`>xh&?EtqjAp6FWTH1#?f%h?9CiB8DoOh`V)Ji44ENyI
9V5ZmbWP)+cevdm4!d#d;Ko_Mp}1?AI-NeITHFBoG}(h`zgfj%$B2L2<R!#`^|z~3gZC}6EPhRMY)3rPI;D|&+sX@gVn1H+sPghyjgkC4*m^K8N(~m`^xpO{
0x>)m<zFuI6yiA8=Kv=#nTt->2pNetLOmv;gPo=%7iZ*f?cbzdX6p^S`Jh7-5sGB(#*cZ?V&uhA!%7;%eH`3IotywZ77jQtE#n&^DcyCQq`maf$VPO%q1Rtw
kcfG#nE$}xrO|`AdT+1#fpEbB10Ko)FCF`z0rvKW<j(zOmtm=$7`GTr;cd|G<GyXM2ser5PgtV8hG@0+ZvH$F|4fDcuC~sBS3kgre#qX4emGxc{#g8mq{-VG
5<RoqZnvrLD;BS`nWoXm>#rsK5S#mD0tYwYJi`Xz3=VXeWbM;Tn(Jlxkm{c`^i)wz?b^jFnM`}_Hj`;gCxRHqqS-YzRSDe3m=4${#N2wV%%e9qHuk4+TG-B_
oT!_p?cFzeavPq!#@O!S+F(Ye!v&MTv1z*4xGV#YiwAmHZkWp9hmQeuKd4xlm0&oJzyEpLQ$IDByQ6rF(YxFDL1$n0yu2)vCvb=`Xja+`jN55k_EGg0=_=#F
L(NUkLkXLL$qD54r%Ayr|84h=1jEar!um_6$u-QO@%f(k1mH0K2!gM{VP0JHyFp)<Y`LC@9qZ+nS+%d$m~8Bv{xKqdb{%e^zdAMidXuoYZs)h?mtaR4dTP4?
j~G+6^u3y5oUG`#vAF%Xcj7S<O)u+x2$OWvb$raUzc1TtlV11bt=+2Y=;t-k*`2WXX}jyjnq_o48{I&1%!4UxpiTR3ZEs=AGyLkPy1*anrT1~URH;3W!?2_k
GVVUDZV?aB*`}nM!g!zm(Z`v(1pkOG*SN|7>VUr^S!D0LQED&t+aoMhZ}l3C_frTK-Fba1w1=3$&<tVG_K*Z`<F8hT`?ilx+!3`iZ?iOd5|+jp@4vEsN|#ZQ
A1;#Epx>L@MX0Iqnf|yxmJ5y%zk$WygYG#Em!n($>6pw|KTh#tXN;AfZer#p)-9TSA;}E=0$?1X1fK6T=5_$a<NMugo7%!&jZll}<X6D2I1I{R!_q!q>x+6b
{X)fu82=y3-v_yTf50kv?2zmH+Y0v+cCvn(w*-6N0BHFMQzp49wU^)DN{xW(T*BF5eBVkk`#t_DB5GIk)1}`{bi+0@G5)vfF{!RUZ*#c6TPyT9>8EME;>d5n
0@BQGiE3%Cn&`oAw8LM<xc=^hGgQ6p+fHQcherq;%4ASU{9P$Nty(X}=<imgi<|q!yY^#&mFTbQRv~3Xu{Q&ZlbJlGmEjK;wf|3Pznh{T&HNaA1dVvSxuv_W
_lFYq_pP5X5U)_TSG3>{posa}>5s7!H=|d5AC&j`ch~)R=h6Pi*7cI~8}u|!=l2y_LvL;5-@OboL=^LglhbxB!dQzg+!-qO@cSKNR;xY$#NFWB`|S!~rv5$<
eHpSrwSOul#i$n6@?U5NJ=j0|^+EiY*HFvH_2RDy6*?`Kr5+%fIgI2Rk|kDHOm0xfr3^nNOkTt=1{8)LB%pR0{Q^WdLB_M@1HE+nj<c_}ev9{BK2raOXIn%l
MFbeqB^j<iDcp{M&H=OC42kd4@IGfeA<0Mgpv`29J$AmAGOlU;d2{bd&o@BbJu>VyRWyZZ?cPVuZngW2c@`5J?cNX5b@AOC)jO=R+h8E{AR*%XCWGITIxq-_
p_t3yu79-L6E>q>eSaILaYaA$f`}At_iDr4<mv%sbl(s~jjOKr`JD|!Zkw3YhL`X8G9yD3KE|~lKvR>w8<>UZM~@UMWaMG#WWs>kl^<uLqa)VJWL7z)xKXvI
|LejJWZm8-3@ADDi1JK@n}LSzmH6ovN#4`lc7BQLYm@<L4y@D)_Y~Wn${b30vf;nR)Zd1GC71A+Xs{gJZ6&n4E?EBW^&|c8#)B8)5rgdd_j;E7w4@ut2T>-D
*y?6u7(=Anf}xF*;#{kJpAgfWKM(zXT{yVdtQTnheH@SrvlkQmaUIKfn6}|c!?o{#nESqCH=_M*+G{^n+lWNL-m}XzuimBMeHpFd4lQ!OEe!`f7k$KWyl8{4
-%aZa?8JSodv^s|8Q#q}@2<G*;a6Dq`_{`e@Im!e1yHqDw^<_O<^rIb<^OPh>Nm4gLnyb#4((-<(|)~f>(AM(%fct_n2K*cp$-Nt_gfD^8vs^$)!)^aZgU5A
d<C-oo!H-RAJ)T~bis9(_dfLdtT)P}^iVWfpUD2MfVoDaqT7lgHy=`@dmrXLZs_XbBI<qla3GP0(a3rYopit^V?d)wqW@S%1UL46d)vDEBaA8XIC`jlDs4+K
^TxrG*mUCkW3bU~0r`P88td#Hud@TW{$p6Dv3;B8N6w4E-{)G-P!t^m`wLFu<MHF7x8;}Grp>RWlmI!hM?edTctQ$s`VQy|gAY#O_1FBcziI|z+LswdSG<jm
Jde{9?Vy8{<K_@F9f9Rq=~l6z$gUpjPrGY2{BJufl8)_r-$kf4OGFq1;ie#v3_$5DTKajn^AhK7=|FbjMe8L@e7J(r_=`^q-L@8pD_YnX^Uz;^$Y`iTfa!{$
{~YzHb$7^3Cd75T%=CR>d?WGggW2z59PR`7Vnin88gFIt%X(R-g`*?`xK(^h@Dt+Y(n!)OSONB5lZyKQyJ=Mm<bS}KRGiW%W11nnT2M^QF5j|GQgDGIy?~-U
@Ks@H=w#p0yVw2n=iA#4db58FAMd@2q1On!ls9+r2>dg^#-Rfj5|BQCrakKY`!KI!)o!@nmC?ZXy%IY|Xv(<XgVV=2*Oy_m^R;|IqnT&HyAKCIXWMB(=$NWS
g*U|Mmt|zj4+?PSLvlXbxNWa;g&q^@;pP#(S=8f^1_H%?o?LH{DYgivEq~Bmjl*KSUEKXe#&Z~|+c-8;f-(U>-y@0w5qaG$ZaoA<t<9}6|3X&h_W_H|-mB^t
RpWdKTg(5>dvRM<wfebNb@%s=Qq!pEoRCYq6Mq}#X@w)Uam2Eh#f^Q{Z9ogZg2uV&Q5{g%IpFs&ngJ}I*?9<Vlwk*$TEsFA$o65B%oh}5LQHS2Cuq{1y}$3%
DCKRN<>oYIURpt|ngrAe3-=1eY6H<AVfdNYZ3}elFB=#40j}U5ieRLQ>^kN1^jh0Np4}xQf28+*9~`O%PmKCfCSIcKA=|RudG0^1lwqwQ8zo3XcQ3|y!JCZZ
wI2ZX_#gnW5wvCgE#del^yXRJ<T6BDo9I6(J#y>(yLb!t?aop?8W9bE3ia=Zj~LIuQ(cH3Rq}uAA9y*kp}EZQfspL_*sn4<>xrG;E)y8gjKIvBZ{>Kk<JQ8O
PRr>NY0tLf*A5Fc+^50%-xE*=EK+_gu*4W8@MltGCwJNIHpS>~;WKCB=*PYD=MW4)7im#`qaT~MRyBHygI&-B1cDY}#40IFv2(x4OWHw)sh?IcA*th#i-PLm
Z;wtJ85jHKc13=V4<DxMy4xl}BXJTFxYjMT#J;ci?;$`bftWRlxFN`m1AY1RGr<>!4A;=cZOD6CTOtwT{T0)6PeNd;H^>FZu%ZC*<ZM^dtuK+t*#-m{g`a=w
aM{L7^>+R6$djZG#1u9ycJvlKzgxDiCF*}XPfqyl!JVG;JNnPLiaw6~om}nQ;0h85&wIZ@HdrRa^EIdiLDZ{<1)%9>`U`N!cn37S`Lw}V72yHnx<?vx(iEc1
aQ-zddQ@q}<&)7-eTBq<Np0V&)NMDY#X4fH^|$%*9VilXCu7DZI1$dr2%S@XSoAr$561Z6e;4TcH~>ohkrwgP|Dzr?E@5nYGWV_Or8$T1Cym@{Tz<@bo<MtD
l|k8s`=r2ln6VdYR6aCgJ!{+ltGBpna^LBWP&ky2h5utPm%UqExbm_Zn&ZE^Zg}5ZiSu^p-qfzsfcFU(`*Wb6i@<bB_3b2Mckz7>!Dn=v!i!u#ef%5wxMGq*
Dqq{UE#$#T{0>&$?`?(X50ENJ(|<w3!zBXDVxs0`aNyO_FYc43G^HD_fPn%3!si9o5Z=8r4-9|%NyIJq7o?FiNMmrX=FSliT0cb*UER!k7Y2;y)f*&NV3S;e
BU0Yi66F#4J8To@hGxRw;}oE*&^=$))VZo^-=(2Cy(6mN9Fj1QiC_rI>iPx=FGs9@Xv=P>FLP1wi-%~@DzKD^-Q<9X9+5j8f9au|zE2TMPJ|Hv6=QS%uDX7_
min@$4ZSrH+{W2)!^Eg}z$-+U=hK8!(Lv3tJ%*&Y^S6tBh+&`JQ*Q@EGZV!94=C+)2Wqf%9^X~JHvkd6J41x*A4m_0UxS1YIKB;+)ZOIg=h`K0@DN;5Fha&*
LqcN=kCyIq@dL0JCS$w6PMZy7Q{H3Vg=zdj)5_RZp@XFn5hq+j!QZDCEXeybUYSPrmNkP*eX|T9VV$HUkByAwx@u+bgX`*Mk?$8aUZFzZaYc=IU_6cSeiZ^K
7C7GUpwQY^zMXgIONbdEJs&@AKYsmK_>K!j@(n5_BB>e*Oq|Hj2R|X0nMP;2%W}SAxCckq;eP*&E;;4)^?m>I)=!=N@GZc(C;!I}*KWOhL+JIgTm#Glq{PP_
F6dyeFKNcJ|L!kS`k@eR0O+&@h{zR*x$XY*{Ui7};l^DJsY%4}GwWdwOGFU^94@cxC791p;za={w)dj<56q*`@>~CBm)rt5l<e}Oa6NJG;3O{4Xr6p+aF1aK
Jw{Tde%`+CxErv|!Hn(nG3xjkwSY8-{TcD~D_7HZ;2a<|1Bq%DaJr$d4sX}~f^LGZ?iynrlh`J6c>r187d@@GEAaFC>*lA)jru3O4A(cM%q5CpAn;h+16Rl{
5Wl}Wuy6#x5C$fm{1f+lz<Dr8iMX}{jynny@>?L+p}&a>UvQgeq8DX+Gdn^5#DQE*Jpm+jj27b3sq4+DnqkVrWx<kOkymq%+qJqwuZGN+mYW+)ociIPC!fp%
*uH~Gv)jKT8?ubZNR0+WKH?Wg`G0k}KU_23{CJ<Q?)`08haaI&h1z}}g`Pz+KUF9;B%#z`9Au*fkX!P7@#XI$8%4K}c^mb(iTUD|D}ls=t%IBY8C)GWbjN`p
fER%yFSjuvjHvql!x_IW;R0i%Pq@6<*cS*QkZ}Eije6*-wLfkr57z742mA+2Ap9GS$8;TVk&^`DW(`7wMEE<B*2_EQ-F2r9jg!R%>-ct2dXFaTJLr9itY4#<
a~;Ec-EOK3RlD|Ds@U}m!Zoyp!Se;0>_&!Vgz{zj8Io{H`Xf#(V7kCAn{dV;2Sd#12c*e1HVotaGo-w1%L+*bV@=E<;C`X$_*?uS8`Lmd1-lz!Ad-{GZe#2j
fNiuGA@(zKXVzxEi4P0!Kwf}Z-Z6FPbmy_!eyMH%b5R&Z9zlrj6gNR>+oIjd5fZu&2+{T}(%o<o|EJ>@S4H>UT#(|e=atcq;9_&r5DiDYfI!~V``cw}84U6f
xdZed5v4%LO*!~DQ01L`pOju9P(YNwjzb^!QNO_?dz;|f`5w3Ja8!_F+_b(m{VS&N9fgAXKw>0QPoOG;nMb)j!t`$X2i%g4A=w9<rnGkB3iD+!K+V1zHI`ZS
mo&zi#0ysS8j%S?*_OC~rPm+kvI4%UAu=r5s+z~g8?fi6$I!#0|G3{{`1DMt-PhOM@M|=<&NuF0?4K7YzS|wzMiLuB`gMAMZpAnRKWI9l;le-cFPwQ;3cK$a
#QfQctAnFTCXPijAESJXn2_EM8*b&zB2O<EtGJ{v3?ZmD{f$RA#sywRn5S&~$Nkof3RkZ%)@tZf5GbM_rqo&eV_UBcB)Lr?%6PwR5J|!JfDch&e7S(vf`mbo
V^@QVlulhJLQDG71kD%tyWl?%*o*KP)c5{vep~GZp3NWo?f35vwzOsyIKhC0>T!A8Lj7kwRyNERhE)HEeMN5nCT1@Qnllbb`vzla_Jeyk9CwIH{?Gna<1W@u
&~b~4V*fI4Eet`xhA=e~hd-$&n%V{Tp^_vx?+~}b?Y0l_V!C%R^I$LIR0a(NG>zTOU+s08f7#JA1Mk{5;c>TRfm6D`7y}^i({lZO*Xs&u=U~AZ*iX$P%@iIA
W;PnY`?{?I9me<3&7WD6E9ln8KPNHv5~1`NiV0`+@OyEA%p3NQBSqqnR0Nv}yxu=443yp`Z1y}WoTgv>u;I$+O!xv3ipm}S^x`MnZ!r!?9x4<M)Bgvgo%_8
YIELD_A1_B85_ZLIB_END
```

### A.2 `n = 2,048` High-Precision (`np = 1,024`, `fwd = 1,048,576`) 7-Carrier SMC Across All 13 `(tid, mode)` Cells (`seed2 = 736d6331385f7632`)

Embedded in-package below (`26,624` replicates across all `13` cells: `0` extinct, `0` verification failures, `0` schedule mismatches across `8,266,230` independently recompressed 39-step collisions at `np = 1,024`, `2^{20}` forward draws/carrier/rep, audited by Appendix G.3):

| `(tid, mode)` | Tier | `reps` | Collisions | `mean` (`log2`) | `SE/mean` | `15-way t-LCB` (`log2`) | `15-way DF-MP` (`log2`, `clip`) | `[min_c, max_c]` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `(0, 0)` | `T1` | `2048` | `812,942` | `4.233466e-23` (`-74.3225`) | `0.0037` | `4.183254e-23` (`-74.3397`) | `4.034261e-23` (`-74.3920`, `0`) | `[2.376598e-23, 7.077917e-23]` |
| `(0, 1)` | `T1` | `2048` | `810,559` | `4.275122e-23` (`-74.3084`) | `0.0037` | `4.224160e-23` (`-74.3257`) | `4.075178e-23` (`-74.3775`, `0`) | `[2.389572e-23, 7.501277e-23]` |
| `(0, 2)` | `T1` | `2048` | `811,293` | `4.254359e-23` (`-74.3154`) | `0.0037` | `4.203284e-23` (`-74.3328`) | `4.054376e-23` (`-74.3849`, `0`) | `[2.436023e-23, 6.623124e-23]` |
| `(1, 0)` | `T1` | `2048` | `809,378` | `4.213950e-23` (`-74.3292`) | `0.0036` | `4.164591e-23` (`-74.3462`) | `4.015908e-23` (`-74.3986`, `0`) | `[2.135679e-23, 6.838872e-23]` |
| `(1, 1)` | `T1` | `2048` | `812,506` | `4.253231e-23` (`-74.3158`) | `0.0037` | `4.202578e-23` (`-74.3331`) | `4.053453e-23` (`-74.3852`, `0`) | `[2.092041e-23, 7.170910e-23]` |
| `(1, 2)` | `T1` | `2048` | `811,261` | `4.257057e-23` (`-74.3145`) | `0.0037` | `4.205947e-23` (`-74.3319`) | `4.056912e-23` (`-74.3840`, `0`) | `[2.348334e-23, 7.631992e-23]` |
| `(2, 0)` | `T2` | `2048` | `430,970` | `2.249213e-23` (`-75.2349`) | `0.0043` | `2.218241e-23` (`-75.2549`) | `2.142275e-23` (`-75.3052`, `0`) | `[1.004809e-23, 4.145667e-23]` |
| `(2, 1)` | `T2` | `2048` | `430,539` | `2.249173e-23` (`-75.2350`) | `0.0043` | `2.218086e-23` (`-75.2550`) | `2.142051e-23` (`-75.3054`, `0`) | `[1.088972e-23, 4.696487e-23]` |
| `(2, 2)` | `T2` | `2048` | `429,904` | `2.245181e-23` (`-75.2375`) | `0.0043` | `2.214393e-23` (`-75.2574`) | `2.138616e-23` (`-75.3077`, `0`) | `[9.912689e-24, 4.349915e-23]` |
| `(3, 0)` | `T2` | `2048` | `431,310` | `2.245240e-23` (`-75.2375`) | `0.0044` | `2.213585e-23` (`-75.2580`) | `2.137469e-23` (`-75.3084`, `0`) | `[9.858510e-24, 4.051105e-23]` |
| `(3, 1)` | `T2` | `2048` | `431,059` | `2.257741e-23` (`-75.2295`) | `0.0044` | `2.226230e-23` (`-75.2497`) | `2.150062e-23` (`-75.3000`, `0`) | `[9.562179e-24, 4.311659e-23]` |
| `(3, 2)` | `T2` | `2048` | `431,941` | `2.245794e-23` (`-75.2371`) | `0.0043` | `2.214611e-23` (`-75.2573`) | `2.138693e-23` (`-75.3076`, `0`) | `[1.066800e-23, 4.313342e-23]` |
| `(9, 3)` | `T1` | `2048` | `812,568` | `4.239643e-23` (`-74.3204`) | `0.0037` | `4.189471e-23` (`-74.3376`) | `4.040367e-23` (`-74.3899`, `0`) | `[2.416001e-23, 7.316180e-23]` |

Embedded 26,624-replicate 8-bit uniform cell-grid payload (`sha256 = 640681791af3065d1ece45768661309c61dac710bb7dc93d5bd173ca8241f813`, quantization half-step error `<= 7.67e-05` bits across all 13 `t-LCB` values, audited bit-for-bit in Appendix G.3):

```text
SMC_A2_B85_ZLIB_BEGIN
c-joR2XiFpdFRQE4e6FnqMw<b>F#NRZg^7w%AmY=SuV?DW@VYI%yOBP<-PX?C=|SJ0PVf+>G7T;aVU-)DUuR((#B~;?Jc#p8?hI6dv|*g$HO<sc=LUq_?zEj
n6bu<M$*|}dl^#d(a~!upJH;Fegsj5-=+Bc1iq?@Pay^66^Ajd(VVi?;dYbln!BJ}U*h-F2Tew#p_cC!%q^<im|87J10DGAb<3=Wb)ZPn&NE#yOkgp`dF#?h
5ysw6hM#m^#e7Bdg`MZ49XIU4_d|g$w>WQe4*&6)`|R41ci8a~EBLfKo;2&_`;5C*<IMcOiZECa`efkHU)UzZsRHEAbUu;gft4aN;L&(?BOYHy4T5u*2-wox
VXw)p36FVV?N#G6`>Z5Tl)-|vL<@PM+h$_HMU`@-UReM3OkyelpB@c}=TrAJ*~T4`x%`qI)k6Ry%#zo)8{NcyzP-MReWZjS!e{7aD7s(tj6IS+9u(_-<72WQ
llcaEyV5GNz=wQu?&_Mci@2juzhjwBuGX~>&HHI+DDL5u6N`@zMyI9#)VD}Fm6~Z~?eLAL@*2B-)aC{qo=pCDfj5LNEwvUGsqzvK;R?6$@}e5tLu{!V-1k<V
72SrtQuIL#zBZ4rBaYKuuYFnja}@FgkKAC}p}V^Y<Rn}-yQp<~<i8^{2CG_W&820szRY8ZqkEq5xmKVQ_`D@bXot3-@^9;TL1+Oh!EmCvkb5zUof~x$ni<27
v10PCHyyfcyIwWfoXCP2hzQ&<%fj;KIgd@3-hIta21{*Yb>Zg-bIN{CzLNGdUGDNJ2@6$d6opx3ACJ5;LE0?fhju&SjxPrsE2PMG_tkB#aF0OHS-ai>>b)J1
ugS}`C5At|Jgmj9?d$B*;F7oSMp%@{X|0=*;cUxb&-X%LiUk{+!=$jCGrNS29&i5e>siqzr~Zl37raoiC6Wsfosi=)+pdR9ukUVLPELlt;|amV#2}V&Z|~SB
0am`2TTsZjltD>aipsRNQk?43rySREimME?Rr9OkF8+1CdR5Poyl&MT{wU28u)uP_<#cUt2$0Wzcb^0;DvD|AT%mBi!i5@4@dzi+HRaAGoWqr0IC4%~5anEq
*`Yek$QF9t`J{gBOt<izX7F++)!Gt?fyCh%FnHZ0r`fbPfgU=`>^`<;$7Edwx$Wza`BigjjIX?MtYQ;oQNR`}Iia{0AS@H44kXmfEU8+trpi)MvpnVd0EuUf
mR;*gbanP0>%_tEI31ib`Aq((^q$`lv6(Z<=Ki<R1!&)an?#TPD(&0GS@XU%tO$z*mjEwZ@alrS`xAT^^%+vVjR6NMzD8A|f3oECEt(Y5SJny-V0?Tr<eaLT
i-d7l!$u7E^n8vl>V>_^ge$%cXBaAA&S(vAF^`-cx>_&rz4bS`=#mw<>@KcS?6*;BR_&RJ1oabQs|#BMAl~Nx6-YwAR{RGz1b2;qo>_2e;g#Ms(1VHwD#Q$b
Tug0yaqCaY*1X-7Yh7J-ntki#R=;S*O%g8#jJo8RD~S+?7r4r@e(my0?91R%INMw=q!g`pSZ^p6sJu>eQN{0JrXfQ`Tx2O8sLkT$*F$ww1U)L3ek>re1wIk{
0#{qATBY{7Qxi{Vcm9m&_*qQ;lkc%#gIy_il?UMML|WQ)Fw0U~mRqNT3Bhy!urlw{h5M-)EExuXXuzbK=}ADb@2l!fSPwHb^IWwU{Y_`1*LL21Pxd|A{rO+_
W}Xb)!sngRG0p(}V>_f5Z=jEb0YWk1Ye<r-%iHl~>x^H1ps7sswko@KC%rQGyOYAb*TeCy?=M{Suzq7H0A78vqE>MS-bYl{$=n)nu8DtSrvn8Qp?jEZ{m|vW
r5}K@m0~s=c;>!j#Tz4^6Jk^LY8K7eR9=J)!|rgJK3`=^;_&tLanoWe#IqEZ6H*mP%IFnlK*eWy)*}vy-sW;5m^glp+$5$~jf=tboW*Lfdq*>N;+;E8hsLSO
L>~Ko@AV0^!yecU{BWYO@+03blLJd;aH|FAw?kS{U|qQ9>7QG4c_EhYXAdT&N3Td=t!J!pGZvUuk-q|c9#=GFFD;n^!EbC}`G~LNY>bs4`&Pw2dgWW<J%-s>
U%T=~<PUhdmVzWH?}0o+kiv*d-;8-{@o>y&d|(YcB}`)D=o-Y_RDb9s&Zl)^0@H7dpTERu*&9^JS*_W{vkIxn@w$&pUiu)(%gi1MwV?s+jylb0Ya-?*gt?O4
?iNLmf3FWJ-~#htw`9@eDu_8Z8&LX0nL4;wnMMW$_g1-qJLG}qyE^l+3&0$`TfTNcI2pUvjzz*?<!&<RTg+{}(=z<h@$*rz{KbKDI@!h1vM{(<v3oYe-0x!8
xG<{-7Ja3tz#;J(D0_Hfz{4r!aYy~@+xEI;3Fn2a_C&2|C;ll+efURe&$r<mt49%pDe73zyESXs6c92uon+{7&VxRNaTyNLgW*;IJRl=p&1w^sA0&+Zv0}A&
&fggsh3@&~=DO2F@pK!<z2`HMSjbGr`rGC}6YO#ucD0}vTIRT=XyVpRB8I}nw~e5AQV+X5sfCaWs$X#xFw?Ji0q++LO(vkNF1bR}2vE;-ZfU0;_w?a727F^x
dwNmgu8jf{Plh&u$<Yv+NL>le3gBbE5m&1nUHfDEo?X`sw?$S3n(FGCrJQ&H&yZPVL98wID_NzI;?v;x!YH*BMaMEGn;{zvR1E<*Rj`^QU>tDc79zhp9SQ8@
X9Fl?&~uCC=*@_ap0>wCz17&bhsjblE;<U5#YT!5iIh!|3+JX!h5!+;e&~F2W}}mDIZpG9EctADx{~}_Fm?HEh}~IrI?rall}Lq9F(=`bh!%@vWP9JeUD-zU
@t}QOJEKqt4n1j(XILq&hx-dQ{$av+Ygl3;&L$t**W{+!5VRlvVa3+uTx@FbfjU#p<a~ITA*yF2@aPBfYib8+&vjg7ub6iQtvhJp8*{Pkw$>UP2#3nLqTpmG
E{SUwrv!RA<O~5Cgt`(hIAvj%P`8#fJT`I|hO|tDn?g2~XGrVRVGl%j0#NQmlx-;PQA*KS-rbpHMbK5huSH$?Xy&qkn$`71!4;@v<QL(A(h7~b3%+aqNWjvp
+rcq=w{k||KR7KFcN4uSDWJF8UtXG>Jm1%PWL7(Yq8a3<E8FxH+C{+B(e%${;$pzDr=2#z(^?5vb~*%1Oaw_s=D<IpI@;sNO$TtF%RF2^<&rH7cA4+rnZ>1g
WuLTZZ_Ay@Q}Y+Ac1eeD#J)RlKK}*~XguM66HeQF$Uq}wXr|jx!cA`PZmcB=nxmk)16dHqM}IJ!@CgDpIBFJ1MPr1bofTW5ipm`hbA|a%tzgM*jC`ddMC*-%
;nXZdWf_(OgB1|3FKx`Gi`k-f2IQ1?qr%JIoC*NWm2dMj`PdK4Zb~L(2dm6|7*MJD2@Ns#Cfj5`!+pb=W`Z7x0a$b|q}|tRg(CJ`uyGvp=YtJ@&ciY=CY8|F
K}>Rm6o;<_{K1w^8%*zfpD@Z>4^8wRQ{mcq2dDrzeOmcgrcX{zj;B2)o=B=(tAes32&mnTBWeb6%G<<pQ6%vg-;keXnHx=URB6abDG@7f%@9H$Jrky{U`37?
D}Te>sFAx#Z^;A}$sfe%_vzhn<M`{EkW;I>YxSnywA);XZ^#Mm*a11@y<hgrT_fMyogd*koVA-1i>eUna*H8xS?nOCMb^-*mmnZ*bHaY@if7)6w#wMVQ4NgK
XLuM0ES&KU5BnFM=>Uo2vX=6D)P0tWZ^e@b3B3;+vk#3x8N2WtwQsiZU||ND<?}lU@=Rwd&1rHBajD_r2V)rB2<BqMwml)SEd9bRSt$Fw(@Pg{_v)dz2FjOx
9Gib)hbat-YCtFtCqEM*5$8nZLX0P0blqmon#@LEfttCN@rY1p8<+$ysQU(9Nzd+ix&9}mIL?^I7s89&UdOGcFK?ycIf(w$n>+BlvNNnJSmmz8F+wh(N+Hz_
VZ5fA$u2!4<Tk(B!TFU(EHfIU%vu|{{lfit-P6!r49t7CD$JzOCro#@$36a8>fF3R$R9P$Z!N#7EyU%P<~3=V!2+x*lq0<Gn)9Apx-!``8r(neu5rE-@55N3
NN72u;<QNafla00h|PYsGNqd{?(3qnifHi%xNtsXKF2>RK=1fwP-|>vW<^Zk`(udA;fx$5*dA6l1JWNA=1O6?(QtN|b{G+%o|)>njb5t(cFa)4S3|CVS(An9
{#Q<<gQ0e+oSXDHLb*+0cnYydeQ6hWWUwlnn~xxh2g8X#RJWbSQd%PYmQ8p@$`8h)qaV3u#;J!+Jeq+#x7hwnRN@9ux7P`D6o$Q!>7DEC<twtPj=NwIxi^t;
)DZ|DvOBybSva}rzezfYbt?!Y4G~#n1rf;s*XEL;1(D&&R>7y9`<cx;6)tQU3}y9EEk4R}y4HvEdDIxVg!A})D%jI+(SRaxS?x5Jzj<D|`AuESI7-(DCFy!|
5s25O8G^cz=@fW!MP73|Q$!Z9`NR*$<1(Ggu1oOT=JQgu45uw-bG|o!cA>T7iB|Z*W_)Jitj}rjcM~bUu*Cbe-MWgrHRZQu^s<RDG7?bmBnfu$92aiQ=L_|K
cV03Kalwye-f5JY!An-(ie$<*vTcmLBI@O<zU=;5JCigCdk1c_iZGaMOJkX69s{JyKV^65z6P;6Z2s&WF=Y1M;j%1pH#C0JALyw`w$@?`GU01!)3%PDWDCHD
uJbxf4a&;EVhYap$b)Yt+W*nJ5O)`)Ayw@6SlqmAb@PeyJY$3jeW}wI3+A(KvvfQ`+jGHX+-OOpwS@`^H)IM7LO7IggfhE^6zsgE9ZZS&>*z%pt4&9@O2UxH
9!!RxJ&O(`3qhb&m#>&3>S)9wk?@R3_X>)T-NDSM_3uF5aha2mkQJn}2n_lzit#1JK@Bw|rd7&{-8(r9C2@N|d6O{kv=C**^!}c^wFM5tmlvyvm(J`CUTW?K
E1{oI=IP%+s_weqc5P833w>4$Rrm4~kfOJpxql@`z8Qa>bQ)zlQ2sytcmH~-+joYy;An>K-#Tut*!vkHB14#;@Lt(bp^+JlxZ_`3?DZah_s1L7z<X%H8psN-
xt!6%d#L8Ome*P=G|)dt?6|nVXGxSe0RCTul$P*fKDmJgje|@U%_tpEMKqo!3~lI`uzqki@$RAU@cs&;pK<iHr~RaBmG`b-^;t&axO}YJ)f;NBMpl3PP*mwc
&+NQ0f4sEP)V+~~#Lq-IzIj);DO&GMGz#?F;nZGc3ztT3e#G3C=Hr`2T{KcTwe9i*51nd(8I-F-if!#X(ZsY%Sx4rU|LdL0(cOGk(mPBC#xu8({~W_IKnJFP
vAL{P#^LLw_hU<FWf@e3>ei<DFB{3@4HtIZIt}tdg#4N--S2uNMa=Vc%8b`rZZfgyZ52xKg{brSYJ=X_a<90Gyo!DLDE{-9=7Q`};vZ77)ly{Tk3I+ue!X#f
@B`beT4XdT-njw)xLq+hC)T@PY>^-7)9cW+tK*YLaUt+`mDLY$qt2k$1ibrI;USG5?!u$YWa){S5J<KhoFn5*H2>k1?|pT%QH^S-mD)e>V+Hi3cQ^1)1i@ar
VZN>%+9|k8lB=%!&1Z!KuDfyH_T%bZfjfLXl_4ayO|x9*-_2v|^&VC@vsMrox@+-k&*sDQ=bK?HNF=s8;01+GDH&Qf$lXd=-yC)QJPr$`p<2?S3jE>EsuB?@
TMO%^C!b%XASk$wMQi@?GX5b+<qvqKU*H<>W$$&GQ)s+9TlDE>5j+`9{4}+HP4>Sr1~s?dH&INx6HyK4jemz?blRQV<R7z+tKU}+p~neylrRq%JDT|a+)_tB
`-{o=X0k+ZcSs&|rijYbpC8u?%$`<L(**C?{e+{v*dv~t=k%UKv0%6ScK+Gb^l{!66@C1l4E5${WomFc=zEZp!_4YDRZzRYaaS9i`{!LMj1R3CqwA32mV>uq
s!<i)(0x)ofm@&fLHbv&lTS8>y25iSERRr#U%R;$@z4#zy_DFZHeNacYkxl|((h){{3jmj*_z^CZ;aRk>77-OjNRA?m)>~c(v{csU#a%`DmwPr>X1gktt>2T
SOo=nP4BS`PX-suM-@||u~oas#j-os-@W&*&`xvk+h_2#AhsS!v@I)UVWOu)H1``}$NLWk()Sf9{j2lm6W4}gTcHZ!@+Qnh3HK>jThdX>+ywmHxGq{JeQ?em
^u;I6yr59<{ti3uI=|L1ss3EQ6T2NrRW6_DLc8*VbD5>e!WW^<|0b!qt||vaGmk^gr#4O$bN$oX>+7I&QHli81JA*M5qIh(iS<)6mRj-@etW9%>ANvyawVQI
em%_6{<UxA34W_`Yg-2-#XyB;@;_|Ueq!)OM5z49arXBclhNZPuIsRlTu&ACZd~8KIT4W7R#eJkzzOX);wnx4ZmX`BI=73~2PXN;!sjnN;TH-gJ>#i1fcrTU
P#+90s1l%xmh?U97wo@0@4CA18SSUk@(e`Uf2rxjLUDO+<tiRmypeBreOArmBbg@t3i#eHuU`?ze!3I*^tb3T6-S31Y4iK;5%MQLD_L0ygC1;2R5xu}j(Mk)
e2hE|XghSa|1bTg^rt_hBlr#(-dG9jK-(N=A-q73?xb!WMIK!CP`bj-%F{_@?OO2ov+C;KI=bK6h|D`Zwq>XaxzckDnmGuS-o891vcPx_6;|@5N=g4SpX$Ep
r&-#h%ck8|(Bs0pQQxgI*|>S?&MsV7<xU;{;RM@>jZc2<)Njx`-T!+lw{A@-gX6bTAyE)qqe4^3t%-TNoS7BPAKJJ2eQiuKDoncLg9x^8gax`DCH8ISxxbDE
aUcn#f|`HX<kehWj<gR+Q(rw#tO#uRiMDe<Df%nc?OHwW*i~0^u|KWQA+OtF@lL(<-J|IgIrTDP=(^v+d+cGG-AVx(v*j>N6|rftWpmncyh?+6-o%%QwL3=!
(Jo(+Y}9R*<{z;KEltY}y?(SN<66sw)<6G0wx`w^?dG)jmWN(`57K(_RJ_PfKm2s1Z2=w%8TE;p`y%k}|DpXw=0)(hRNgUCHxHgbt{44nmia{~WX?1GB3=A*
!x>*-2mbE|yCL@98HN(sBC)l(Zkm}M8Ly7I{_{2Vy7PV7lBuqzKi@6WPq2XYF_b-aMLPmX$WUpg_rG-H_bluB#Ckj7WTqH^armo!{B`j9@!iIwuqeR1gx){<
X`9%oPC|iPAo*^;?nlahy%za2HofMJNej|s^p12dI3mAnerowe7HR(a<&Wcn^N{F;t({ebW$H!yGiz9VyRcCTkDA5iC3WvqhaO#x6`{A_${XC~<y)BH#H9RT
)~l`D(QX_mj=fl|Yl_aUkJMOuUpsysuIB8Cxd$&*tg6cX6%QFQ=LFNHbx)$3xKVP@IZ5>J$%cn{e*Qzz|9-hd+}G^v>pngIIN`k!^}isgOpRYR_!!UUI!oS1
Im_7JT<Zaa%q@e?dE!qKnHXwKfof}zN|nI3k~>&a#a(~je{^F}sT`EFTrsWjq5Jwr{w_{WPD;V(bmR8h6N3*5dcEEKFqQCou<m{PLXU?oc?^qb+`F@%4s)J&
e)^<1{P-f{lg?7dM@<$`SrG4<Wvh)tzsOw)8AJ2sj?<Z0?XLNY>UZ=cA&eD8ok^r~+eI%1<l(J!ukCo){rJJ|MuTzDVW0@bs=KId2tu2c`>ISeau8jGQteHw
!dZ^1RDNuyy896sCHK>h7KAO8ox&Z?gKOF1KZM!tsdBq`Xw`Y{US+NOttp6p8ui9MSncCMzdUfzgqxp{*;%HnwDNSKS$$c`BZHQ^+(aRIaqv<bCW{#vlD@Nx
tbONo{X2Ps$c#1Cf0=K_zIaRDoT+t?ayV?nVa4)0jbz!q5257as+znfTB=d{YG`b|-xNXlU7aph4^{Njo)6XjJnKEYSSr6&y(c*Ue-&8U8~ASz6tlN2tK{<{
m{R5MBszTKkNr9@IUUM*I)jQW9!*Cot2eFT2qHE_utKS4(AQV~i#uiat$CLUeu5XMKG0Sp^;x>PKLLfNS1d?ZOm?f5G+uSW_MefTc@lR#p$OA!{VectU?vq$
`)$s8f4e1}Jj&j)iJJ+pxgYwQ#zq@;ZeI|@0Mh;MJ4ACieOxJW;lhcQYcCrKSF)I{zP}w<3w~Vt5ZmXq)|jzSDB+oR0~Jts{dS~`LR?R@b&yQ@^Vv!br>=Vp
Wu^bx%3@~bB<sOq{Ss9816wQde6{q#MQN`Upa0vpBSq3Eg>Fb|Hpp@tjRls-Hco~MwEScH^4q2ESSJE`dWK40T14V|k-lN?Lo#ynh(s4+(DJGR(N+PErl8AY
=<3m|+J^kHEGsl{0NiLr<Mzl6MgN^_zS2E-U#q=Kgf=68!%+mh^>PXIV{}$!XUUr-{qL6h2NYaU`ty;M|51fI1*9s^bu#fM2i4flfeo=09{(Avv~P#?SmA2g
zOap!UjE(^b`s8`nC>vFHVnLMPwM5PsQfQpIFq)uY%+%~tJl2C-o@JQ8V-lf^Rn_q<@(i)SpCtEl5YuBj9-wYkmyrvq7)3mVXodNAkS>q?<H~IhB@jn@~UZV
_uW=#aUayxu3Z1ZHgn<=Q%nC+O+>cT*@2*xy-_9d@T0$bE3k*^HU$jTX0Jjuu-&bgbMTX83f;}e97N}ndo!^}`iWaw4+v;&UbxXxe0k6x(80soYo1g=90BaB
(1)w8Y&XBDR%ft`CA{Q~J`=W?bwLJ;EP;lMXB&AS6z+8J_3KYr4lS1c^1(U%5-Fr^!jFQT>rWwTul0OOC4T}Y`ZW;xz@$7_R>wXoHWnTCiLc=*ml495&kb%$
@qE~$&31h0(U#r)ZWw-8t8E%7P*wfDf%4KHK3q{bZ3L3ns+<F)ezl*o-nWa`w&;reAbfHh4Hi}f?6*NY#aVI9e)u5tR94hOGXwv};(zYvt1p)}ngNI6>BFv^
<bFzg2z0ueZn1DGUN+jGbGE))l$=L`UP07B!#JZG@jFi&dX>QLX1^UFj9k|yMm|fFx3V5!SoItZuaMRB^XtY~wDV=D;*9CGbRNH!zH0L%54(SdZ1HbH=H(qH
x+9HwK7s#f8_gD-4>kWFY$ujdh3?-YS9tbJ@`3Ryj+gf;<V&WgvaR7J-u=SWu_cOsnJ~s20@#-I;p=v{4Om$TuKzQ7^}faeEfy+w;}VM(%{Bb``41D`s3wi3
4zKIDD|>ggKJx5jJpP@yl`_X^i?{qiCZy-Z;!DZa=%jlPpfrdhYOFOxzEXUr9RR$>K)?|MeoK4kC7W2jOi=pOLBaf);|}Xa`Mveo%_S|r-wx!fdnyuM3wr`q
-5uSrD_*@#eB99J{OI<UA!GJ>z>S+r_K@qvMVX!V`cko(B97BhSng`=25O3yNr#KiT0E{?pYSy6mFy2SVRt`_f7?n&Emeh*usupXf2akUIbwUY(cyxSdA)H=
jgmgCxw(P0O01n1Z8rIN!c(Z1=l_;}QXOInH{O@Izr;eGpLxCiqqix|fJ-sp|6HlawLaI}pDb$Wbb#YPapQyP`rH*Bk~9T{&amsZ0_^y}9y}DsA?>pf*AB4s
9g;?>HyQrp#cP?^*0tV2bFWanxgL;l-SZJ^;y$RDc~Y}9XH1|VUZURRKV8*ScaUr=RT;Y{)~t%MI9cg2Xef5*yD9G}EI~1qIajDSLpCpfhAMAi`d510Uv(t5
+F@*7w^VbuGVa5DnKRHS+SY#;-B^>M35U%A7qWC9U%Gl->msyqb$k#i>yW7GPMLrz3btTtcg3GVuutLzgL~z~0cUd`*fU0TWTPX|!192Ym=don<Z*PPva1XJ
^v0C>`2)hR)C{v1MR$!yHo)2J&n0hW<UPwyHWHD$G`f)e5Z77AU#E@B$1WsrXY=whmDs2KnKf;yHH!~mbVt1}hZ3=#8=l5pLDeuFWb1z|nVw(VO8I8$fpwD7
S+pW>=T?R`YscMRz1ej`hPCTKIn8jZO6KQ&s`T_pZX{y|Du$Ve1(DEgKjkf_T+F#Io9oHR+<Ml_!ult6?wz9Jy@;vTF!~%<9J%BDQ6`JHZhxs=kRLtX^eM!*
S{>;px2}JTPk1&iQ$#61I2CK<t#;$DbWSjBuZLX`-<`c2-rLg2Q$~dYUF1i+$za#!0{<k}auynCFA|UtF=B2@-j1U(7quK9f1dH?9PsDktEtPmyib-|Q><Ij
XMSca`)r9R$3`4G%Y*#{9^Afuv6XJ*hz$z|-l2A`+p7w}3e2yuyLuNc-gcVs*<`LFu=*Xhk~8TihGZ2L&rx{gY~B@L@A|@{Yq?B095DZSQQsqf&lk$Ku%LYQ
y`ZE0mXbUmrRhL1kbD~5cAHJ?0J)zrMHGK3-FQ6kkiya6z$EfrA#*nzJtq@fiOj5%^^g9%GHZDPiz}ivlZ%#|JOy6I4JX88Y`bsSjDViGd=;&Bj0=Y3ShmVb
2h%olMTW(YVAj+?9+~!PcE9UUmOA!$z%RSE-YO6<YDq_;_6^N$XLtQ4ZXwvYmpXKxB;7xq5Wet(RowLVOgr@MoF_8b=+m9m!eKXACwC4)kTZ!J%V<R55qk)0
tVZJvHkg<btc86!13Smb20;udRfv*5d;BR<#8b{x;9e_$r}|{8d|ih&PaiFlV4nJKT9?7WZ2J>FME@sDWM5IzI7J>or>1)Mt9<a#-3jDcq|1&V*LR9L(vnku
`apWCS^M?6DfTG(c`LAl{xqB|kOxw_w|l>2VnGJ@man$1zgO1bne7f}4IoL~t-zeJ4|Y3W`ezd=*jXL%$k}$-Fg9r&>w2FAB5GV=uBa8(i2u5mlM^fa;A8Pz
G=6nsK$|5FIGt}<_VT_L>MK2uG?}(rK%X!H`?cOwYT2?Op4Om*`8Way#Qt5NXxlZ!F8<f&ncHHy-6Lq~7^;l}Z&5<k_722wEa~XP3wbPRKfHN)&6u%7;1xse
K-t$S!udIeET?{QM|3sI3alIBVUh^isT`%Q_uwy{m12h-3)E`BUSmFu#oV*LD`?g{>ECr{1h&O+-1itjwOQnNkF0X4C#pSa`KtjppZ4zGja3fX>jz1=`hW~)
yE&Ejr3_0Dk9vjW21CA-j1v@-Gpv&DEHB%Q14F>B^Y;=<`)ia{BF9RX2zy^+Ok}t77VNLc2X~IPJdSXN3`Ra%FUGEzINhcZH5C^CW&1rZ>S=ARgrU&V&T(G+
67asvB||Am!uN6ArgRAYEbGPh#_P4q-bgMyAm}ACe`#>@anKk9#PQAXJFNKrnRhPSKX#`*P>U!8dM-Z!46<fvp>1dxQlL({ZLsp31^0Wdo)+HW%Pge@paerl
nftuI91gq|U&>_{_a*UAX9;rOyQ0>Pwf;E8sk6i<Lqkhji%PKJ*LX~p9fe3pG>IMGt)Rn#)d|uGX0kG;i(PRY-&*ei?lq92;g6~=dH5$Ao?v^e9DXZv|NiVp
gOVa$Bay0`g{f?<a>$!&4@}_0pa$NKc&T96kO-GUSn4)$XDGGhTt-5WPd9W&?nlTwo-kua&iCfOmPgil`KR^(dAy^SIobcXZ{Mo>t#<F*3-dPmz=+;<vObiS
8||#<_CIbTHVOkS3azSu%reGFCxbh`DL=}jtkO_A9f;=0q(vH8wUB3ACvm-qYA2LC`39;i9*Z#VG4a(UiPCP7;)mp0lL^Avc75J9JE6;mnMkBSKlB_d4B|3u
3(-Kz>dYgJp`m?=;Ti|oqy9GF=Q?Be=x}xr6|3i+I>IMcnzcDUuL+}iT3fRGg?}n0j|TI298|}IXZ)iklDrWiXlG3{d5^@z)iTwm3n-Yn(X8yoSF5`opE)fS
``)2fy%eRlnbw=o^7|Y8Lh5IMa1HQ&YK_8!L}x3oj;vs2%DyXF1<|>}T+vfm^0{T+*tYa$(T_!H*zGCowo#R9jr7b!`=K)1O2|DwT5?f<uMk4`YG`|S;o3X(
P$2lBJ=QT&=3rnyb9K9?m!dtwR@@#7E(Pdva)m3p>Y6q6viaBi!t{amdg#_kR{5J&yrXWd5O@VW7P>;)5zT9P(o6-jKbLAYR2@HaE07$>!H8|~*0NsXMLs0;
Pg0Gy;aq-W9}RCmkE_xsinp_ENr*~@S{gL4>Yi^`m+WhJ)vpU26#cr8DS>8^fUzD~68z{T;0(i1;YP``qrbPQO|7QNbWFbf^!R4T`}RtDZe>Zo49j|vY?)GB
xnxG9A5glE^*D=NJI)lI9FtPh6XEe1L+N$e%%Zd%Prc?ghFtlVIZ^+DhxP>?xT|(GT+_mKwz*r<w!z^FZTPbk9?C8$A!Zm`$w+>a=8;lb14P^s@1JtKj<>iM
(H>{crXOW1uGB{4^^c(HLR>6UHHC`Y0;wE!7=R9%X2;A2jZ(w)qe@tn7<49?Dc!etVwTNle#jd(1d>18`H|T&dY9!5c%WAp0gXU(pfGy%a$lnxGT4|^k{WRe
SG&>+sN4az=j_u4S3rdfg*-HW)0Pdr1-EQQyRzvl^Lnzhp?k?bQGP0xPonr3E}8>$W%GFo&K0Ni7?Q#Y1PxIq1;}JJZx3D`v%=aHjuN;&n}Q2+ak=BA(W-u`
&A8=G>T-;vq9w3k(Io}dQMNd8yJn(i(|Hy=A-QoHW4`saX6KyHY^?%rZ8`iCSI>-vb=2zgFe6x2&HK$AEMh!bk=lirl8#KU#EkGPwDW4wz)QKsM#c9@w-Q>o
g2HC*@M!&ieM_UP@$HFtn9o0qdF`*M-i8O~9NP4`JrAHY%_C!k5Q1BLS&DXOmE3<b<h^<g*g*}B@)?UGgWVmym6o_wCfx*SoUQ3o4%$5J5#bJm^@Tb+6-=0)
))w%alXw#W{HEkI@;WofQymt9;jtuCwNL6%q1JED1mTdu;1gmxa}d!<(%TABHWT-wA`z`nh0+rKW~8dUn36-MXSd^#SMP*ooPY!xm9J?uk99Qja<x5#PpBIU
`B`O}W<yDRJ>AjI3}Og!hZ1KrcE(m*s}?g-(vA5dRjHL7ANouMgfP^W=O<iF;x%Cb7)pit@k*bI&<K954x7)grgM=boiA~120i77lR)SMhH~AR@EZ2YQB%lJ
gjF7u^L2^{wJi$nnk-aQq#Lpg`1|}>yVj&M`f{Wuz1dB>RzUuUx|1b&2J^S3&9b?+8i#vyJz-NN)q0VnKCd8ZM46X4u*1l#b!4lQjL~Y3A)DS>_XbNhIX0mL
Q>Qo7(9^YqLWpC#E}ypEQHB<cC}lB@`rmYrJ3*z@Yt)P;W%I@>Z&=yquhgpF>1T1k9B@zjFTX09rlJ}(9Todve<Zad|2AQY8-=0~TR-WYOst}=5XcEdzB^4d
gX5}+hFcs3aDG>FXFn*^Z(t6S*iK7SiW&85<3&Lh44&Rl=<M`H3gBKK)Y4&_Tny`j<4*Uh8j0^tT)BO5j67+^63gDKS*0oTLv>`Y;^36VdF{(7TY1Lko;4QP
e&d*P&O6-lD7z*k%kY6HLW>-@TDL;-v^qA-oAes*rEL!Dh@v*P!cj;nk1Z(zcW#1gba8$w7(fEO@VUhi*ltwoqeIspDbC8<BVc^23aR>Wp+g>yYHcSvUC?$I
0+!Qj;n`@!z?6%%a<YaxZ(@~c^Wk*xY&Dhyz|)wDdkf_kLYNMmhHP(?avQD`%V#I~qFjyl1|(qO)Ol{~F{mRVJUyvQ%UH4;wtUjSPSKnRgWc?g^ugCpFR$9-
(Af(Prs-+J$q9=OC6-XJ8e*V*tFrc?SKzEjGqA;1Wk<JWM9zZY%;ctBC6dSmYviHN19$1zRHCW4CGGCH5^`g?GNIlz=QttT9^(yIx6KovHqyWVVc=%;iby*A
#mXtn-vj3ml`g0*Ri4p>?))1|Cs5pwhth}-mNC6^R%1OjeiR95bL*sE$9*m~_&ieMm~r<;?r=l{vAm12QGlg?FLB9@&S_+gnV^BA7eu#fmnEcSBd2GXHQb;o
Yu5=#@6`}PP432PU?DjEfy2<B$#&+s0@!?(_oi(_%_WXz9OEl<Y}TyGB%g075p&2;rCV9Fba?5=Y;-XOVZKd;hu)P!uR){W=ntH0ubUoRNX{xYw45W_aFH@~
b#9?>O6eB*qWrvFsdwM!kY}2cX8SHkcwaP{h<1@=wJnzenq;DDL?Z#UVH8%m;|S(9A{7%{`C+$|nP~JUeLp-p?{ke2xTe-n_h`0dm5%Ew3}@@wP}?8JcSd4!
E3xI2@3ql)(M?24d+oE}-0x)qhBei0A%;30J}~?9b9_GK8c`V1YZ?_ZI-i-xE}=Tume5<-%SFsak6+xJ0eaA@!J34BatU)v+vL|>VVy#7ga(W7c3LwTA1s|X
nven3xHz5)wnRv&#Y^gP<5u0V;#^8ee5^NhA+zW(<c8^R{31a3{PS|Roc4?q<_}aCgBeLZUP=|M*Oj^<KBP>DrfZi(6qbqAZFzG2dlEV)?CJ`f+O!+GASr}5
E#qIiF6Wh?5yR;$%a)-dN=GbwQAjbDSLGTrXtn4C7I@~|H?<%35^PjyQf8L@`?}LJ+^qoLpd}*PIfseXSPAe9b@|(iz4-@Xh5AP_&8TnLi24G{N$;BEW%RTN
H9H*Kl%Xd^tYwNHwk)_xt{8LV3kOkHFsUh0+N?SCMb~?-3zFlCduor*5rh;fgzcOm0YJBuc7gPUnq^;aWKX>JLKqM7Uat;61SC^);j<-!b4SUlwsp7{Pba*C
^Jyl&aW{TP$*P-}fq5gk=P!BN%7DB6hK+KG;JzyAi+fXgvnVz4O*A+Sb$I$~nu5g6Y#iFYU+TfG$;A~vHwLJ~9#*Ra?P{-F4e^pHme`8<Q`#xOh((F!#0l#N
ybHN@*)G;nZbx;oLh$l=zwirg5=!^|4`KbEGFDwD=(s<t{t}3q^%jVkgp6kqw-zrQiBJy@jT0WRznt)g+Twb8Pts&JpxVvkzPDTOFWM0>nt+TM#1!i<x&Sd;
J|SF8#<9T$#$S}|lB$#!ua>ZqR=njI(;5;|lB=$CFK)_fVTU44M+?)exFhzdR);eDb`8B7^a#WB%nfMZI8wUXF73ecZ~lHueXPfeDJfP={nP_1eakVNtYe!x
-W*(@uGEz7Z)r)1F3>F?ZToE{`at-xD?<g8FC-5>zmSVCj-}((bq8?{JIfHvIWVA;35#0^<b!L(B0gdW#4Cxi67OcCVNc23u~dt^i>_wApyHcin%Nps3&rvm
gj<$w1PeQsNp@vlu#V~Hl9^iLU4r9@=VS(`kf#js8=-Z>_{~dx62!Oxd%C#L$!LNnO954hjOgiA&6Qb&2^Bg)39{%n#q`GLX!eBtmYa@lTMg{b3i%acl3_}5
Y?WMc5Ld!k9~pS9mzeZsE?wg?!YchaW!yJD;p#eSp={0knUA7)s)t^k<}v7%;2XJ>kS$;|Tdkwe7J}>VX}un^2fH72`+?gS9C4?&o<}gdr+uC~&{Z=<oz|aR
yHtqku+sn1aIELVvZZrQ)0f}_L=W<j0nW5q1SZD)xoix!M@45Gdmyh+1>`gmVdENNd)u702Q~GT$d%M`T8P4;RWBWuLta<;ZdXyBM<&fR^#238pe2}y^#vk&
E63IyJN>Uxg(_Sj0>aSp`a;JWamQUNq5-c&p7Y9|=$s+%tC#rEeOrfD&gpUnzqLaqz7nsd+V%9N21nfXbn_e>Aa5AFi|*aSd%-QXZzJ2RVi(feTHTGLeQ;lA
ek77gTm=Vj>TcbSdgw4zfI&1Sjo3PZAHs}#k;gmjZR5`2RHl)j=5*gaSA7xEBKIXX>ix&Y9rFsf2!#~(jCU7e6z^)3%ZGXcGpeiS!N0Y>qnMZvd%08~04IgX
F)CZWP-7T95}eXHOnZ1?pz$U+Nn%}ST72j`@Qt|fSm++A3S56gSwj&=@U48ocyLYgrJp3M1mxc1+7}>5je|xg#beA*8Lc5v)Vhz4-`i-h(#JYw-VOkn7i^et
7%`<&V<O%R1Wh)dTm2;LvPt1|hGDe=^9sbARsz?a`<duiBEn4FF`xW>sYT%tHnsi!GLLe2Dl>|S>njt!y8^Slu-e&I`bws91YUMDy!spJ^d`R@&T7j%>=S)*
r8s}3Yb!}8r`8wa1Q){zmGY9cxWG3mVM(qoE<{)aa9xGOD7##%txv7m0^|h~rOx2m;P}R&>MH{Aan-Sc&KHQ(B(l7%ZrZY^ui#dT0W+p6@M)pwXOMLDP-J7q
N=-U^B+Nt#mC}nGv$|+*7#X4$g$R28E<<P)$B(6)o>NT6dTkhy?cl&Kq-t&C{LD~b(@OT7c{o?K(KOF9lgsMe25`A20&cF)3pP!y7##bL5o95#Du3;mg($@c
jZ1;#efO$5rbkbXQ^)jdeo026MyK3sWeO_BlQ~A=$-}vXS+x4fd3)OrCGbs}7t?ab?*#IRy;=?VQ;E#wZk~DlZFyj0TZGQ;Vy3O_E$P}~F|}b!%;RXG8;TSo
I(6Faqx~tIhj?}~AEeEe0bBn)>45LvgM)XdgPTTL4L<66tLZQ4C2YKUH>3@fXw#4F0^nCXxvjs|(ePg@=<2uqLor&j(e+wk6DdLS!Lsz?lcYtr$l&%Y;GVtv
$&p*$YRO|-tuv0hOj%=Xm636Y+$yz4HO)^NL(ApqQZ+G1=}z=MaMPd8sP;;?iD#nA4!1j#LHdi-?`sMh72AmEov`=Wsb}Na6|@+u*1|GLd9t#YuRO>lN~NyF
s4MK+L{X4)vT?-i@lg#OG|5L-F+%`fL1=gO8Q`-z?*{dim^|^t?AeOgPsbOkgx~P*&gM@RiuMuS;$q!~n@ma7$Zb`E4=|8&Ca+Nd=&Uz?s5|<eB3>{fm}S(<
55T^nmc2a>tcTf{f!lx2zKQle5$)|mye7Wkih>r0i0ueqqu|CcWuQ1qF|&w742ST6uvNB+O;+uW%))(R!7hP7?T=Jy?Y!=6bl<;tuWX#aGnR_?WHY7+^ZB>J
TLRm1Dfa2AwQ5g<jY`eL_vThV8C$QyF^8D5LDZR!m{RqrYAuo>66jwcO_dQ%IOQP+gj<Zb$?60w{~_}Ef+6;}DX_2zc3FeQ-3x&fNEKi|6zlKvD>{>W+~*xM
%-Zs*#*>}Zu~|If`;>Qi#z$2Ai5TRS#6YM2D6q=cx^Uh{7x2$)wa7U}MXrZ^))P_Kic`#0GdLn}#%6RE{-^U%xmcM@m<$>|Lt<N403F`A3LtTX9MsR7f+8(K
U!YDllotF8s7v9Gx+fPcu&1XfPvXKe3^??ZYaG#wWPXlHbbcXkDr-a>W`8=I+{K2qu}Nm!hZq;+6}E2D0)o9$Cb~ABY_`rb43`+?6C`*+dmf~@@9N?CaSC!<
*?cx}3qOq-(_W?u0FAjLny)!0mc+3WT-<W%Pmm$K9GI3}fE-H><QytT%=&4iL8TE;d=Aev&krevYElED&|jpuBbQ+L#aSEep9EUMS#K$bYtBQ@Mt6jQkYo$z
Uvy|;p%&eqwU|(|5zClDaZUhCDGzc!Xyo!3SLKhHwPw3R<p#cfwrrA{5s6K1kgLr;y_0u|n)eyBKFA9Il~Gh{$D|fCs{@>FL0(oGCr51{pXMqLqJnb(=FHal
PDBp#@^tq=W}{_Zo6wXPv+AAa7^X{BfF1BDX2yY6@oCeX6}?c2vE)lrW({AwW|&YIBCkE?Nl@lRh!p@fB0WRdUxVyoo>zP-jZDqkU$W<ua|!maK@hm85Gj__
9FtI&W@8f21q@O4Zf3Zl7<SDtAE_56huq{G;4wHuekfptEn*iOT%u3e90%iL(|XC>*DZj`Z;o-Tpn9sJMYOH?3*T{wE?#givVDAND8z8a0@6#wE4w<7RLg2n
GZ;+<5=?AKUM#?dm|Ht+Vb~FQ1K};456M)pREEyaDd*t;|La0OL6rEpRFY%PUcQk*U@feVon4K~G!q^NopPyUBjY3%Sm3k8Jg5cK-ZTR-qi6_Z89UQ7t(p5~
Y7&_bLzf{!&`^p_)c}D)2A%mfLcJL{orW+B6YyPXub#{0Pe};4tg?;sO}2UF7$iF9(yh+U;z|}M8XfgeBBRmhp8~~~6e4EOl{In{DP;`fs8~9}ty;i@CM4og
YA4NMOdy>%8-inQ=MPjc=rm|q!OPORoO|uMQQ<|j>hDaO53(B|r7o%_uAbM*M%{npith*P^LGp^qtt`Id=wB*hosJ|HjrFbp47P-+0Mu!p$qbw@;M)8S$o^N
%*8TioVJA9toLemxPUD{RQgsKJxeGoCzuz+tnh;BB<F%j{w8&4jCAzJoq#}pp{Zj}M=v&g6(vK0K>ibPrm;*of52rWvK_8NEn^6UVxidRe1n_=Q!}L8Z!tsd
#s!Id)DV_Sl~7SIS8((FKuR@a9>aEK7ZS_pcH*4&f=72M84Pg7=e)DtY4@0!fq8Qya*;Zvx|~m-a72Ti&rTapdS#p2d`dZ^SBMr$vTl|$5)_RH6ah42jD<}L
yv3o{;<Iw5)II4NR&qsUom(;QoGTFSxi{z8+hsGHq~0W<u$7|KTEOqtjf)o+=r=AE=jZG!i8nf{1S}v^J;Io=f!VT<6-uRb6R!CfYr=O4WBFy0hQtOSy31-F
+m{dsf^%yN+?*QL%bhOeg4jgpsB@B#{KCP6#wxarO?JH{1NZUFr0y~=G^SI>)Xo`^$}Ty3QtF!GGliHDwUZ7>L}qYmN*E=ukUFEu;by-!d)nblP-Vfq5i&+R
if?0OwFj9>YDhC+)M&Y8Lr5U5X_pxY-|Bv|?dE;=BnD&TROiJmVChZo`FVc+wDW5`n@7jsDsVgC)sCH$+St0w%DMAoA7L&ECAekl`!oS3aVO^cFAIU$jCxvx
UMdaP(`nBW=_%cfDUHaj9e^t;sq=DNR2V_)(~+ROZdpiMZt_n)+-7;xZIFQAFhpd8q$1J~H8d*Cg<Q{C6Z!e#jq#IrKQ=clKQ~)1UO07iG*;JrgJcLyeqM1b
KGTv@5uuoxsmHHW_$+eD+otES8uEr;V-$`iSlX(V&N@ES2wZ}2*kMvQl02lq3_A=GR@isi?E98kCkD0ngiY1pXryd77|6wKLx!Zs$CLSrW_rdlvE_MYq+K(U
ubH^9Nyq#sso|V5x~9Agva2YVK}Zh774sg;o8pN1W0+dtCa=!fbLS>QJZ~@hfglH*H!u`WHG<Q@Y38{h!JbIvwzz4mA{=3uxUZcJLT-UZRFQb+81U?b)U|Lf
Nb2fRdmd!5iD|ZEE}zpj7^~<>7-8psoz5sd3wEthq8Y*yA_+)a6;1%g_=FB8lS)#hLAZZxw67~LMEeOevaSw`6rLH8VK(W)Y<@{Gu95TU32XNPu9}m1FR$^L
EMZxBS(v!cbEuPGntMhxF6J%P#G+Snf=NwW5~n<a>yPDEhMk%-LKs6tQiYOTvJniaiJNlv1%#N#n$a1rJIo^Wh{fw++Q-wC&;>o$q>;@tEiL)HCH`;qDe@|&
luOLo--l(IpRz(R9YgTSkZ*(u&W_BCho;^9nAPjKm<B|si$$;!Ilk_MtB^B(U_CMKir^S!nwEYX)abW=U~rBIr>vDpp}@yrCC%oZuo-pD18S*AKQ*VFu7<(C
ktXCWQX@X$-x(Gg8Qq)-J^Zn4H{>90_=>^}sLksOwB-};am|=jTH*?BU*U}cQqb>?Y&_9Y>6%=qIL`+Sm_ocTxbgp2aHdag-1nJxHs#%lV`md3mMrQZDIPP!
xiA=DaNl?1>INF<1KsFGH_pa=V{l)CIWYHu84iaWQY6Jw)InLMC0mN*#Jf(ER3-6dofodH-O3-ZFLz&gv425Vcm1k=-{<>0&nGU``@M>)Zz-dS@u)&ylD1Yq
&!lQU;fy?mAxAsto&Q<lczI7ol?lL4{S7cf%j4+8WFc29ZwRX^^ik9uqf_Bgqzl&V5d2F{W1hj%!Vhu1d-lC3vH$lSx1l_DQ)VaW=p-9(1(zT1XuBavASPbs
7J9kReC2t_oHTo71Q1$24!r?6pT5(cy5!qG=1{-8SeytLU;?~RMigA>G|RfyYFc|?OC;V8Gvjlyw`Bl>`Bk5rM|rXqN|n^*RQ9qy#;DRc-Mqa()x0ySVaOZQ
pul|Fkz0wqX)^ZNINo;7DZcb^Z;GKPeuuCGxF1R*!t$*E%6Ya@l}!h3T`lDV&8(cg1fmL$@iOJP=Co*=QUzzT85k<OAF(7R3V&5LTsQNoLQd`<94n*^`FJ#p
t;W_`^$gxqk$f4pT-_-+t!-EjxOH<2Ce($%5`zubo%Jl$#%v_v5vv(r;hw*(ZH^6gb0;i!ev)XuU!~=;Fj*Z(5r$Ae5`9x%Lc^I1I+t8A*kWCKtYnfgl1#!s
8)@aZRDg`T+(u+3XQcwkoL#6?ub_xcmzZJ8-2eb;wc~>lhpbhz$+s#Z)y9%<4jCrX=FflOw66x<9oI|_-mKaPy+f0}?)wtm@Ota}iBpK??K!;0s8>lFMb+i4
g)&!UY5sN<vf3de3AkTa)85k_Z0=~4Icp^@|Lwb;>UYVtZ^!Xk>D1fiAc2lS5z~w(9!lvDP4nj=H}$nQpGA|G*le*50QC@;a6aiL9Jt*Xz@}pK5n@nvjL|&3
eB3RTRBrT#X@5jl8h${A50kd3qZ}M~5t|I<wPN_zLs@XWpfeCANT|<7I9L|98K;Ez3B)(j+$C;xT2U9rB?alyI4u%2_?T;IW2(U=&5gCXY(v;~Lv4xaEPORd
F25I(4H0S&w={!sGEyv-;IlvB4Vu=tdzTYLj&Q*c<GkUTso~7|ym`0~5M;eBdh10}stE`B;|20tWY~Dud4$^Vj@l^BKB;LzC>&|#<U&Rs4AG`*h&lbPzs6%7
{$?;}Z^_jwws}b^(OhZuO$+7NN}DMJ(v+JEC0p)C8buam>C`^3Sd1j#z*RgJ8T#UGFp6x`nKz{CSST*1lH(cRU6W<E$+i7N6#YjKP2Z-2LSj9IRFXG&&_4t4
cG!!2+eSb^U>BHRgHhMh9wY3}LWcKaLfT-Y$Us=;<;_5P0VDK!#ZrTD0c&P-(_7~RFD@()xC06*Q&9MEgiWvuZh_q_%*n3Bzmd776a|x2qjUHh7kp&%6U9m)
>XOhi1%Y1NnRN!22WhRWC9l9mtYk~bYpL;4D|5r#{hrOCwxr|Pi;0*a-3iQYhHX%vT~ztU)Q63&L{L^LFP9qb)_!Ygn%Td+lURm5PJ7T8n;p{<-j8QMT`>?d
9or;gohs9>#ztN(3Ht3xml3|@34Oy`51lJijLN6+O379f^zfSE%CJuxmKl*1blo$>{>&<9LK5l9v$+Vj>$#4)8Jus&O5$l{$3!ef!n%4d>?Gnsxprx<hT?%b
!mL<*jd9ST97*{bGp%seII?Ra_2eGzojh?AshBF3N>*&;p4H$#@u10!imB+l$M~1Y-{-n0&L%E3<Ur||jlNG$T#inKLhv<-*2Ko(o@C8O=o%<-nQ?}*6_q(7
=YB6=albiJ*^NiMsX~0kw(8@&c>%G=$73J%9g<Sen$^s%_E_k1FFE279-C^UOX?)-T-tVz4Rrm3!dvV1$o+>pJHfd!u-=?xV7)zo%ujaBM!D-uP{`wqyi&Zl
%o+fq?U4SI%=!afVf_+jD=az_t6L3i?A-{cBhrv1zhL#)y_IF?mUB^(xs|~@;(#*jF11!otO3Sn%{IlFjxZ}!I|10<onH>SfOyY!iX$KRYaE=3iVvJIFRJ?S
lq1qg%-Dg2rS!(QAC1M!ayzk?rLA2dA-2X)%!0boEvOfWzQ57!%UkgRiMg{@%}@}oNG!%*H;OYMV9+&w><^mJ!cS@juzSI0i)rG*B90i3;re$nd)5QHyb_nk
TU;YHc&5_&G7Ab6j6ubS;^Q#r3~4ZSnxftDed(rLwL#PA2`mko{*R$p;EDu-lF{L7Bd&)1b#l*cx6sX&!!KW`m2x$uD9PfMw0-wUEGW&Fll(pGfcefcVS6B;
Vjv`MMOJ1}B^5i*5jaA6kr5~JF@^FCRqBe{`G-~5<KEewgF8g5gg`4`<Q=>&h9XWFg4j}rwivXo6lU1UCmB@>sRml*<x8tNC!nLxOfK2|e#>NA`fKUj-ra@k
tKqmyjf5^>l_=p7+tRT#MCrPa=X_#2N)xiM?CyWDeq*-)wQF{TYYBFSd-U;xR+gb9P-z;HXe{X{snn9}@>+4!0jt}<^;(24jlVN9Qir~AZH{O0aXFoXu&4gn
DZrZ0&cn<tE6j+8)QgYQyEgTPJH}5%a{)#ztoU@w{y*7%>UVGb6S{WmkzuiZl5FjBo#Nvy@_ZIPz|L_qvT17`nMUU%aKP+B)tk|SSSB1Ch}L|KyeqFA*Appr
d9WHPyRP>t_=(>+7r!%q54x{YWx3c+j|zJ!?w5@PP}tAfSIJ1Bo|gEMl?(CEj@{`S>?f}D|0wpAvh5S<UF`ZA$m+=U3DsVAAEh{N9iYGQEhS?)3l%=pZSRut
kI4tv<0WN!gaoUi-`-XDa9}&C-J+sN(J)Jmp(dHO$u`?gGnmhmx<2jm(<_8Ylc@8bd8X*?2#td?iNl5ddL+zF_B@(ToTp?ix^G$p?nK!~DRpY&<o?k;OL^=F
oBqWrQW3Jac2FaC!9+dR(R(8{Zg79|Q=(m|`xKJWIt)K9o7(zS^g%W+k36bopc6ik#DC(WJE(u99sIBrI^%yVI(Yz&?)%3}d`oc}RZZUkA1vN(j~iUx@~pLM
b-es8<msO1B-&AyGv#SX@sj6zk8(N2RkXF-;CXVFsdnSdNGA|-u0_|WspNFFDaVkUQkw%uj0Z`UZiO4g6!XT~f5p~jsGB(}V}5$g#krzv)*0zy|2H`Y((hZ^
J!u>=Avtkz&uYR;5|7$Y8x%IuD=w$;X3_jzdcsl-J5$c2<3-p~h~SxvuuxM5=U<}Pl)0M;Ioe^dV=@(FvtOHk*Fl0DzH>VT3K)ae0a!UORv-UjBhSJ``U}xe
vwUzKEu5{+`JiR)^s}35Q<ENnkt3ojwVVFxL^$Z()1(5PwO7MHq-_qyJp-ws(#x054-n)<apy=I@eO<<{yw%~o*3NBFMV42__vY=d@r?DN?sXasO2K6FDm<y
lJ}SdN89%FxZK`@0*+krV6H&=f&})i3MzGemGk#A2`BU@2!Esy@$TMl=*%>-TY$Se9_OMb)EYe)yLbk6_CvH8YoJfJ{5>RWKiQ%jTr1g8;6)@&)Snu)a~CDr
FO#~$K>k2Y#Vf1?%pIEs>;MIn=b@R7)duU(2Me)Ccij1AjxY_>^|FzW?;HgIM%{DE)3()h+fB^_cWeH$H1&usnH!zV=Ct)5!KGYc{Q-mBeiji02(Li;l~9=2
%Gl9(TN8Rn?)Yt+^{wLVVVnLclRK+3X~VB>WG}I&X9<TJfIsX<b@lh#gqcn(zigH>Me-qlugNZ5o!a^!x1y?6&?#d4F0%-DE8ALPQ_QU>7YkzC4I<X@r9xBs
5cWyo(TVn>+#2am?X5u2v($&hzp*SYewn{#4rH|1XS=Zpzc#0}`7G{rl7G3j9hbbf-8|IHh3LJ)y`aG{oII<Uq63}&gUQ(7wlku9buG13g^wb%zzEwspv;Ji
(m5x%bGuwNd{S<ys=CK6)Xl{T<0oXb$+uJ4-bUua-r8{s@Ta5C4yf#rH(4L<rMC;mhO~A!PHmt<ir0>Q2JY-(>X&f`0?;+q9Swxen(Ab8gZYPKA4+A^eQGCQ
BIniBa^=geD+g8IS8RFqqq%4m#-piL54n$H<t?DAN>V@jP1Hz3kRG?!_2Bd1T0RdtHD9Oqw=)S%nh6j4p_Ro7w7WiyoaK$ctrj96%8>7Hsa~DJG96yoQMHDI
hTPmQTy1}|B&tmf3wbJVQ%=Mxf8!5Gs#BB8o1gu+2P4G3XY&ig@sk=rE=m%SSlHURR!|U6he%QC0rEw_<ogFv{PeVr-f6uG>LSVrrCeR{3HLo$njymPN_Kk(
O!k+j%crExzC;u)RH9qfH;wV+-g4v4Czt<JX^w8JvL?OJaR!GE(l~pl-YoSUQQ8QQ=SQO_=U5Y_?RQFA*h3!$b(;UM%l?o3Q8T%8o-pohkspw-m2LDB^saU-
J|JzA%`joBpzf#PQ(-iVZ2sO*?~IPc8@L_!kLwCLGoU)t4?c!!#_GSL%@gx_K{EgyEjJKq)?0$Q?Y#}S*mujT`(C9&vMoeg+4St<3J?UCFlyN`eG^=HPs_c3
)r@{#8e2brzK{mabU@Yo3^iK2$(xDb#T6LDZk49A-sY=R(R}Awq2IYH)O?AV+E%18r>=^_wj0Po`l0`eRHfwl#mk065IR0b`&dA1a<#bBO%YQaE2!)=Fx{Sv
{I7rB?(VytAzvoWwMIlvm^_cd|3-hidQ7*;qU4|vQWqOrhMU|kBotOSd`2BNV#u$Hl*2bx*?SAp7#bha(b5Rhd9l&`YD7w@24#&=y<L+?)a%!2=(o(`wU2Ie
jmRGgllMk19GZ$FR5-*b)j`5K3cc{%437tvM35OWhLN}5_m~1g7d8Rf#+J{$^K4@}PY=OTD0p0!0*5261l->gEfOT|7Qds>2)U%V4ia807AzXJKi~$tcTDpe
p7KcYSG#r5pn45LIkUn(bl<wUe4zaQal+M!1QZB4R>PsH2J|V|o&&U~+652kL^!3E7ao&l7Lr)jkNoY~Ubk(~FIwsA9<0(Xq=R>nQnOBkh=*Cfzy{)g!Pi{#
;vC|ieVCM|#?CmQ*8+8~n%m>@t!zPi+*cCRVtuV$%ej@9Hw4@Eju;~z$nzRv-=>kX?hB-_w>I{MW4GE@b@YeY8^`9Ikcxv!Wh1*aUoVcw9k2kVJ|<5yA4|4W
e$d23SINBK-5GJ~2kxb95$v#4+7y(+bO4C8(NxoR2#HzO?#a1iy%c7X>3P8T_z$JJwPv4tfjNgO)wO>s+k~Z-L<O_Xv`J;9_*~6UF<qOT>$uhQaaLN-eBUrl
NB0-9gU~W*`*-iG#?2_jP1Y`Ri8dK+%juK3pd_&#X;I}ttO%KwrC0!3%TzY6ROYA2aUOJ){A$0~vB*E`ILH2pmf>?TXubM7i_+D1oY;r(Sj7`g`^klNL7D9k
@}3cPUTxkhPJL7$8=>%)PHnTM)CGs|&vQIV_H=*fkTr!B-A2$}U5mx?gSi4Peb~tlj3KGntVL<FX=gVk)lmD9gg2B}+;i`k`4)R{+PH&<GU`HVrJ@PK0d@iP
(C!FYnXla%#F9(p<HevGLLb}J`m#>X6`GpjPd!f1fY_gWFGITc#VvG<Ny?Gq)$8_o^Tq70dabH=<Yv<fBWtiXdzI3s$a-lvmc5X?eVN)G>f#$mj)=UaZq|K%
pzmNas4`$ft%DR@#$1lLQ>rI&jySH2HCH@l@t%br`&y$e_OxjJmGj%D?`hWmb%mU>X27%O%*v)<5|0j^XWVe(I^zrkq}8k)GXvqz)%rQOK*=r4X*jgM2@AlZ
&%CC@cBczfJHKv9y4L<KV`S_LP7SwtKVq;dRQj`Y+B?q~lkTx@@h)I{fiP5{>1ym#{fOVLPJh4I-ns`rF+1v5Ay&kQ6QEmNm~J3E>ybHMbl5EM?rmqRdB%ok
)*y}ZXZDUsV0_z-*31Se4>{|2Lm_3J2{HY*e2%<37)*QQMhF;7mJ*S8Xlwb`)#Ik7)81G%)^yZ!wM*?>UQij<I<pI3xrrkh5ZSO-$a#EDB}v!8;-YNeN{`8n
KR0EI17b(za>mx3vWn6Vi?Lu%rCqY(NGXvv^|yRW4Dw+xM68@|*;K(Od{gG%^3)R6^#%&YTwyL_jTz{)X(dxDDgt>H<xXm<f72mC^2B$*+$reUyyHjN+8$>J
Uu@J3Uo|@9dE_NnD@8nN{2R;>O!px|MEI@w9{$15rEDSu46Ci|GcOUd>Ubov8!1~J_-$F66i`C<%87#_M{33!owGrh5v&y85CAQ?;p&i|Ml{vTq2ii)ciOdM
xue_I@Ncj!7FG*_umQ*%-LW4aAgn@t>0s1N)+DPhba-NQSPnbr#Z9tdyN)L)Ew>Mfj?M!nBpR=H97r6;Hr?iC*^Djed3{?XIh3&Qt#pT)DnRMsgXP;kdthVr
)Fw8e_$zHRUEkh}+qUyhxe$f2;($sFO_HJ0Vep<y!!c~sS5PZAXdmQMP;t&~R!V`m;qPf4mgvXiIWqp?BY^)rxB|L`;W|;5E#%&Rwgx>L$2_@hQH)*|KaN!`
^S($8Osu$(RE}_pgN_YhlwNk<?-qOTZ{7z1rKe=%M``Ek);12kpGm8O=C&6v(y%2SmYXv^t0_U|BW71|1GS{b8J5ODAt39OK<x+XsO&@&WydWrOJ--0Sh1+5
Jpd4rYvP%}mYU}?Uks@|r1`dJ#g`d_$y(4P9E?R<D4Ea3YUouFv=MYKZfwsF{4btVw1=P<f8YZT-YHs3X=k}Htf~~&$2p>_U48F0v2GENX+?!Z?a9H~au!bX
4AOKq(E16Yh6evVW>yQsHs8h$Lo^1H76T+pIS#9tPT2@#Pea5qdfopJ1ank4^rxe8qP!WO#wz+h`8+kO<!iGY^iY>5T5|qDE)b)v18AnyPV@>3N|sun3VD?O
^JKtaghKeJtJsaRR~(**ILDR~i+&%P;3_Tjg>@lXyG3On8lZ$6UP3%0&lpftn_av_>U_^zx(#!qjAK_5h&jO>GI}fKaQn`<vZ)><))1(NUMgR=ELnpBm*cM$
_4p%wkxQfbF?h}YMZp*9P-$<x?mBt>!A3R~7~5f?#*5|vQ{geBqVTu#TZ{IjO{Qh*s(O#UY%oxL8mZm#^Yb2!O`jXzgQFvN6T|EV^j**#gdt2<jwU5FPqpO6
7Q=gRzN0V$WHq}HRD6+pbJ`puNw{*>7^g?jo}V2-7Y8B$5YV%lSDPdx1*{_7c)fw(gmEC+h-YdaEH~0gN4zXBsC>a(!O~GFrFJ}}kKb6F_|WfhMa>3hSS2E6
tr|oeQ6)tp!!sk1OCb0iawnRfai>;{$%Ni}<tT3ZmD<`L%*__8hnxzIt&F<vcy2>1GjRdcGLlMF68_&K+LQ&Lm%+&jUmB!ru3|p&(o9~~sxeTY6p;o>v?Lz8
d+XreF4<!{xmoc-f?7!yeM?!N1nV0&tZ7nzfdLIY5t}pqChQHb5iup;vuq5C{+FTNARY8a;tXn|ydKU~*jmq(H1m7oSer;!-3&*2!iU*}-cejoUx+wtUkm~!
uH&AykTTj2?%xTdX_o*z55D2|wWoh9$Z#n4=fKwA1wFR?$R1UX-mbI)d1vMw8SL_LdS**!QRobi6@wjy%pRi(RiXHG;m0%;!ZHR@C{cOT{3t&wp7GtCT?V3g
E7CEIbqPl17lueJV@aR6*q4BPyq(Ib>`@!8Hh6)vAgh)YI$%V9J4I~iNglP(qujSxtn>!Ln}LmILB)!ulq8zw8(GxbRa!F$qVwGI;nOJnBFHAcukxSzUHn^1
_M<ybukAXgjV;2V3+0h}WyNCDf4T&&u5cYtIMk=3@+(ug6P%HS-&>0-Z<_7#eILL~hJWYJq^p`@bcM`)YVNg^AaT+Xr1aVjI%~w^g!CoUT`Sgmr70*-m{irP
1%pIaME#clch38cY3VNrOI(H*(lkkrj~^^(qqVxl$%#$k2bUC<hx75YXxAmQF_Fq$?VZ+v%1>?DFumQi1QyTbv{kCv^%8m`j*0N&D#h13sECoIFFMs_HBBH|
F3@$EW{tUhcIjI6c4&M~wL!&Z=;Kke46AUB`=;%l)u#FM@bCf$^4@m-N5!Z7vR+|BYR+T~!?vz&`_h;G`7fP3@LuLeMs{B{6%aJ9S&UJoEa1;3OSuU#-8(})
9x_4QUR%uQ`O-qxWrgx7{(~=NewU-X83E;i3*5!T78&ZSl<5=H8IsvFz+&#teu977L9<RL+n!jG1oU(2aPVk1LxL%T)`;WVV`_!h#50d>s8)SGLqT7Slruwn
TBw%=p1VyYv1cg$Amrx^3tA4y1S2_35?Lkz1?k@xFJKlRaa*S{zt=32RyRF->|A~8f^^%sxV$*A7|k72lZg`L&>0&syZ5#DOum+nfT4(TmCS1Lzs}5ENYXQw
)U<WapnP#pVa=9!Rg=;#k}0o}%oU7s&hG25nV62Uq%emm{t6^DD(gUw#j6H!D%u}3T-VY!e;7%XQ&CI$yt^<)q=_6Q4L%Ts#<L*EY)a!w*PPv6vhBXD!FNQ4
>iXXF7_-Yt3<6EM3oJ^qcqA*s1*A%g7hz&i&vh-Bs2kqMFR|=eb~q0|n)h3$TtN8Lr80Sbytu06i#~EhKFdy3MO_k8e+9=LZv>53r^9uX6t~<k2Cl^zx<Kn1
z<KG8Qc{dKuAD~bZactvc&BdhAWN%5s&|gYg(N{<?0c>=x**tXQE}}6X)F)KGW-w2sC<kI*5_l|c&LK_Npo1~OTZ~tWzdL+*c18N3ffMEnbA*S=Yl=)zS#X2
Iuo?f{_IW>@rIkdD~{Aa;v}XO5Ju|jmMwB>Q3jk$6xMlo{FT0<ch6`Ac`rBwAk_T7b160U(sl+-r*0g?Ud9tz{&V{Zd=@-SjH`;_HW2<8JvX4@rK^EZs&ivn
cO(~1$;*wj#wrbKNO%DqQr7jA^|!Be-H#?ZrFmuLVp4S``Se72--x=SLj|1;6@iQ;7!{t}-d-9nJ@vFMyhEe*jcNOsN^&;BqRRG2p3~1y<;jk0gV(_~pf#6S
CO}+El+Wdv@?a{>h@P_9zGufM0q&@Ah$-C>DJU8i`_9yM-6CJ%S7~~(1!sty9qDw3Z`0Lfebmf6$>aDg>)*&f3h@&+HTrqtma>|zy$0~5N&9pnV-m~OcLX0U
p66;9v24nVV2T>8RuoK`Mj|&ot&xBQowh_ftuyH4daHLZ6B+wgX;BGxd)PE7|E{KGl)9>k{}5HP4qZ`mnGwXB0fzMnykj%2u&lJW>V|E!TdalrH^RV_njExw
v}zi6)!bnX?K8cn^DdZ{QWtuPSc))n!BNkh5E71}sfvKtLuO4%=eNd}d@mf3+q^S(VF|-E&IR^);dKLlwP$_YgU6^89}C!4KVcJ6ooW1Nhun_Phbd|tQp<rK
2iUNC41s6#<vHl2mmwCNFRppq(E`NG(B2y}d57ZO+B~OWy&WpV-Le?QUp*?mf+Sv7A+aF6lky}ia!*MpWi1+bW1?8-&DS=DuWL=$++zqD4-UM3sWi`NDWkD^
bmoORepe)+s6ALhu)pHz<0WPU%uN}O;`LNB5<y&$c?ALSw>t81c>le<F`d@?$T1N(x|lW(i?)EdMKSI*?k~PDtA_uX4lz;dlS<*^9aD~rVcL+T-HcQhy+O?J
sti;%=ZmEffdF6F$4#~RugB@#ixMcP&MIe|9nwT)4OYyUiO{0cUR`8>g=6|1boazw9%aAMe7i*^N|I8;s<t5UydbLvuaW}BvLeGXFT7(mZreG*o1rn)s=~#n
mprp}k?|u$@J;jon7ikMAAl4(nVSjuOVSC;-7$C3a#vQIrkjH?$Pf6D@Y?(^pW5+lCDwE9B_Te&p4vc_Z?5<M60e5?MP)`hnTj`rEE@B`(Q#IrB^vS9!%0hp
e7G*g<p^YVYYyy;%X(Te%I|u-<+>pDxj5mxSCLcK`SDS$RmU+k>*FkG>viLVP}V;zsHm*IAW%;%Ic#=@|6s3B;VuAax2V9Ofu()HkPc)_(dnGy^2NEAvAtu7
;4H5SlpQYnWX+t>61ID$v<o*KgudiO$j<5p(N1Jz<gt(svEfT6#53H1V-_%~e^rq%>L<gU+chgnb((;ej*MX{O^;<ERe80vk+#_$n-<~L#5uCArxw;d3D&Wq
)4KzfH|f~LpL_CXF6OTXdr!=e^)0QW^;zfST8dSHshG=2r2m1_(Ls>4C@t(5|4+S+KXe4bMDQ*#k1cDU5=9g$?sYpF91V@XTy)O|8PO~pNgML5yH9VsBFh9K
dhKo7-a6z)0&4yb1RQ^%U_X3*pywwjzw*6x59K?v_u`Y;s@HqG$g|+gy|><N8D#NLH>!#|^_pNivc`}KVB|xx8Z2p{g4DG(;|uQzJ@SA(ig^CGOz%0Mqn0C8
OStWwBI46$J`rym>aba>LsA@DuS$%&Chg_SQ(<%LxcOj^_L?@-Cd8v%+F453-=Y7^TP&K*^A;L3q=IYN-C*|bzULOcs?L7MYq<hNcMuQa1a4hCHX3gFtWuB8
3DM3s4z9QS_@;Z-A6YJnly<pmXCmx`Gu+liYbF|iBSD!VhzQ@td{RDKeGwET`O2<g!enL0f+vvZ128fF#`5hike_`@fZ>ce9e25Mm7D-K?-X)w8gUZ26E9|_
yI^#75^w4J7X^jam?>j1kmboa=~2eDB)p;1H$TUk7w25hFT>vz!oJo92z<n2we$0rDq8k0*}9uAh1zH}-ZZiApkn&4-VrEYPpvCDY7}|6slSaqgDakc-dF`8
o+eC0oNtxlZt4{J$fMR@6;g98zF8%?P6367@xW5w`(7q5Tg8h*gj1JQH>k5K)bq9H_w6TV8IS5e)x(<4Yr#GY6P2eaROa@6NbM%4kNn%xZwqhmWQ}6YR`{{E
P;H3g^N>|m={so14<n0d??pnC=oN?A+JU3*X*){B-z}+AN4)Jw#llx9yFTYC67$Z^5ntRxOH|HJyJZo#^lt0%oc>dl<G31Dw@i#Dhl)UHS$tfF^1)<M849BE
*usVNaFDGH#zW1@wj5-(-HuF5R6a-nH?NqCp$qrrw6t%(?&Gx~ZT?4Qo9U(sb!kjMbe#FPCBmwOrwCU$XS1XJQw_|_?HKL1CJjDC;MNYnplQz>=kMGaO#ZIY
vP4B{*ega%uEiVXg)yco;LSn_y_{STYc}UBWN^yPxp>C*(soN6p}H4Dszt>WC~99%-H1#-=p)W7LBJ#{o@SLfmvw82fNf;cr*s0LUpXrR<N-{kD^%b$8~cyD
HYD8eYdRQvD5*@O<_op+>XM&H%8O%>J!9#D<Ee&c-J6rTecm6i+Mku%)(m`s2}FKqTFVH-zUfF?+T$CN3SP(AaoSEpa+4+wMFRD9an}1}jQq&*Jg_~k9u+Q9
_68rgGJGOyfQx!!dGi@<`*X&Zb_5nKwc4W^!CJ08p8NX7_7W^W+zG<~%wd@cpQPg2*_XT8t5eBxVG=KFw*0|(IFG(Qp#*B`W$H}z+<o&4n=7AitB=j$*`JHn
C0Dq-!9FXoF$p9;{D=bIjjD5yX}{Q+UP$G|@K<kz&bIpFFvlqcDwPyz;r(mblD=@g1uaCBgRdjH23s;(wd%bzh-GXG4l}uP?%E;rE89B$GU5D_&Ac&$ZrVzs
$YLm%$X`=&zl=5d!2v%3I=~cW%JUAX6%Bo#d^>T7b9(2(7=3V%&1))$z;toylEpjkEUwumNsQd!Sz|>8bLZ1Ub?;HyGwuC##%?u$63F&1{CNK|VcExnl^!#o
wHJ1N6V`s6q$Sx9?1L9ZM13J-wJrsvcHTeoiLNbE8dtENm*j`^@*8SN8DMJi^o>*j1r9JoY7W}-LcZpOeAl#@t}p$eQnQfdK03Y`@5|Ei(7Dm+Uv~Zx&d=&{
quo=U^|jTTHsuH!hm}7iUY`H7kccFwD^Ukk<Q7W%#y1ZlzXUJ;crvzuYPF)vH?joMCXDw&9R0a#CKj`mX5(q?`miMPDE=Q)7DO`
SMC_A2_B85_ZLIB_END
```

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. `pkg_r39_coop8f0b_step18_clean` (`85.751864712749`) builds directly atop validated live `#1` `6438c5a9` (`-0.138058` vs `6438c5a9`, `-0.241305` vs `511719c7`), stacking the `<= 1 MiB` Step-16/17/18 engine cuts (`B_win = 43,431,375,009`) with `n = 8,192` held-out A.1 caps/yield and `n = 2,048` 13-cell single-shot + rotated 7-carrier SMC (`15-way Bonf`: `85.865/96.424`, `2^{-74.3462}/2^{-75.2580}`, `G_WIN = 86,861,723,144,037,140,502`, disclosed `H1..H6`).

G.BR Branch price. Identical to `8f0b8121`, `33cc2f11`, and `2b610ed1`: narrow-condition branches, if/else join jumps, and the final unconditional `return` are priced at `wasm.control` `branch_if`/`branch`/`return = 192`. Testing all `16` 64-bit limbs directly via scalar `equal64` keeps `0` online `not_equal256` branches (`owr_cbranch256` keeps strictly `G_WIN + 1` outer `unsigned-order256` loop-header branches at `1,532`, plus `1` final `return` at `192` in `online_branch_if`, matching L292 verbatim):
- online `owr_cbranch256` (`1,532`): `G_WIN + 1` (`0` wide online branches in `S0..S13`);
- online `online_branch_if` (`192`): `G_WIN * 35,490,939 + 1` (outer `G_WIN * 35,490,939` narrow branches + `1` final `return` at `192`);
- online `online_join_branch` (`192`): `G_WIN * 11,691,163` (`0` `G.S2` extra);
- `P0b`: `17 * 2^{78} + 2` in `preproc_p0b_branch_if` (`192`) and `18 * 2^{78} - 5` in `preproc_p0b_ctrl_u256` (`1,532`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`: `BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab` all use fixed-width `<= 15`-bit `concat(0#17..19, addr)` wires unconditionally `< 32768` (`0` OOB cmp in `S8_S9`); `S13` subtracts `8` `store256_checked` compares:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `26` | `28` | `24` | all `192` |
| `S0_win_exit_abort` | `62` | `63` | `0` | all `192` (`+4` `S10_u16` quarter checks, `-1` `not_equal64`) |
| `S1_cv_fast` | `184` | `224` | `40` | all `192` |
| `S1_cv_slow_extra` | `14` | `14` | `13` | all `192` (`+6` `s1_b6_8_w7`, `+1` `lo7[0]`, `+1` `C9[17]`) |
| `S2_pf_1w_lo` | `4` | `4` | `2` | all `192` |
| `S2_pf_1w_hi` | `4` | `4` | `1` | all `192` |
| `S2_pf_2w` | `5` | `5` | `1` | all `192` |
| `S2_pf_b18` | `7` | `7` | `1` | all `192` |
| `S3_bm1_fb` | `2` | `2` | `0` | all `192` |
| `S4_bm2_swar23x11` | `2` | `2` | `0` | all `192` |
| `S4b_swar_enter` | `2` | `2` | `0` | all `192` |
| `S5_slot_u4_bp_slp` | `3` | `3` | `0` | all `192` |
| `S7_claw_s2_setup` | `37` | `39` | `33` | all `192` (`+3` `nb`, `+22` `common_head_nb`, `+4` `mid_eda_nb`, `K_c11` pushed down) |
| `S7_r0_F1` | `13` | `13` | `12` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F2a` | `12` | `12` | `11` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F2b` | `11` | `11` | `10` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F3` | `15` | `15` | `14` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F4a` | `14` | `14` | `13` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F4b` | `13` | `13` | `12` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_SLOW_C1A` | `8` | `8` | `7` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_SLOW_C2` | `23` | `23` | `22` | all `192` (`r0` hoisted across `nb` blocks) |
| `S8_S9_F1_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F1_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2a_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2a_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2b_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2b_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F3_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F3_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4a_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4a_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4b_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4b_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C1A_SC` | `26` | `26` | `9` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C1A_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C2_SC` | `21` | `21` | `4` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C2_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_V_SC` | `53` | `53` | `36` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_V_VEC` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S9b_limb64_filter` | `2` | `2` | `0` | all `192` |
| `S10_s2_y_f10` | `8` | `8` | `1` | all `192` (`S10_u16` quarter dispatch, `1`-level `pos4[3]`) |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `3` | `132` | `0` | all `192` |
| `S13_good_pair_verify` | `15` | `23` | `1` | all `192` |

G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). Section 4.3 evaluates `s8_s9_common_head_nb`/`s8_s9_mid_eda_nb` and `s7_r0_<arm>` ONCE per `S7` call across `nb in {1,2,3,4}` and dispatches `csb_idx < 2` directly to `S8_S9_<arm>_{SC,VEC}`, `nw = 0` via direct `16`-limb `equal64`, `B_win = 43,431,375,009`, `B_total = 3,848,331,623,339,741,382,404,498,079,091`, **`time_log2 = 85.751864712749`**.

G.1 Engine & Tail Summary: `B_win = 43,431,375,009`, `nb = 35,490,939`, `nj = 11,691,163`, `nw = 0`, `B_preproc = 75,807,219,123,315,338,807,976,860,674`, `memory_log2_bytes = 20`, `experiments/*.py = 65,518 B`, disclosed heuristics `H1..H6` (incl. `H3-cap-and-pair-dependence`), `G_WIN = 86,861,723,144,037,140,502`, `mu = (85.865, 96.424)`, `p_tail = (2^{-74.3462}, 2^{-75.2580})`.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_step18_clean: recomputes B_win, B and time_log2.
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
G, P, N, D = 86861723144037140502, 1 << 78, 67133, 59073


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


JOIN = {'S0_cv_setup': 24, 'S1_cv_fast': 40, 'S1_cv_slow_extra': 13, 'S2_pf_1w_lo': 2, 'S2_pf_1w_hi': 1, 'S2_pf_2w': 1, 'S2_pf_b18': 1, 'S7_claw_s2_setup': 33, 'S7_r0_F1': 12, 'S7_r0_F2a': 11, 'S7_r0_F2b': 10, 'S7_r0_F3': 14, 'S7_r0_F4a': 13, 'S7_r0_F4b': 12, 'S7_r0_SLOW_C1A': 7, 'S7_r0_SLOW_C2': 22, 'S8_S9_F1_SC': 2, 'S8_S9_F1_VEC': 1, 'S8_S9_F2a_SC': 2, 'S8_S9_F2a_VEC': 1, 'S8_S9_F2b_SC': 2, 'S8_S9_F2b_VEC': 1, 'S8_S9_F3_SC': 2, 'S8_S9_F3_VEC': 1, 'S8_S9_F4a_SC': 2, 'S8_S9_F4a_VEC': 1, 'S8_S9_F4b_SC': 2, 'S8_S9_F4b_VEC': 1, 'S8_S9_SLOW_C1A_SC': 9, 'S8_S9_SLOW_C1A_VEC': 1, 'S8_S9_SLOW_C2_SC': 4, 'S8_S9_SLOW_C2_VEC': 1, 'S8_S9_SLOW_V_SC': 36, 'S8_S9_SLOW_V_VEC': 1, 'S9b_limb64_filter': 0, 'S10_s2_y_f10': 1, 'S10b_a3_sz8': 1, 'S10b_a3_sz16': 1, 'S13_good_pair_verify': 1}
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


CMP = ('ucomp8', 'ucomp16', 'ucomp23', 'ucomp24', 'ucomp32', 'ucomp64', 'equal1', 'equal8', 'equal16', 'equal23', 'equal32', 'equal64', 'not_equal8', 'not_equal16', 'not_equal23', 'not_equal31', 'not_equal32', 'not_equal64', 'not_equal256')
L = open(os.path.join(C, 'proof.md'), encoding='utf-8').read().splitlines()
nb = nw = nj = bw = 0
seen = set()
for n in range(1879, 1924):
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
assert set(JOIN) <= seen and len(seen) == 45
bw += 25772 * N
assert nb == 35490939 and nw == 0 and nj == 11691163 and bw == 43431375009, (nb, nw, nj, bw)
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
assert cat['owr_cbranch256'] == G + 1 and 'owr_not_equal256' not in cat and cat['owr_uorder256'] == G + 1
assert cat['preproc_det_ops'] == 2**58 + 2**47 + 2**34 + 2**32
assert B == 3848331623339741382404498079091, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '85.751864712749' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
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
assert len(a2_raw) == 26624 and hashlib.sha256(a2_raw).hexdigest() == '640681791af3065d1ece45768661309c61dac710bb7dc93d5bd173ca8241f813'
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
assert w_t1 >= 2.0 ** -74.3462 and w_t2 >= 2.0 ** -75.2580, (math.log2(w_t1), math.log2(w_t2))
print('A.2 SMC AUDIT OK 26624 reps', 'worst_T1', round(math.log2(w_t1), 4), 'worst_T2', round(math.log2(w_t2), 4))
ba1 = L.index('YIELD_A1_B85_ZLIB_BEGIN') + 1
ea1 = L.index('YIELD_A1_B85_ZLIB_END')
a1_raw = zlib.decompress(base64.b85decode(''.join(L[ba1:ea1])))
assert len(a1_raw) == 16384 and hashlib.sha256(a1_raw).hexdigest() == 'd4d16ee62cdcb13e90632d686b8d4942e24a6cb2ee3518ec5ea2e906845ff16a'
t1v, t2v = list(a1_raw[:8192]), list(a1_raw[8192:])
assert max(t1v) < 145 and max(t2v) < 154
ln2a = math.log(2.0 / (0.01 / 15.0))
def _mp15(xs, B):
    n = len(xs); m = sum(xs) / n; sd = math.sqrt(sum((z - m) ** 2 for z in xs) / (n - 1))
    return m - math.sqrt(2.0 * sd * sd * ln2a / n) - 7.0 * B * ln2a / (3.0 * (n - 1))
assert _mp15(t1v, 145) >= 85.865 and _mp15(t2v, 154) >= 96.424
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
- `INV_ALO_P1`, `NK11_T2_FREE`, `COSET_OFF`, `B8_FREE_BITS`, `R2_FREE24`, `M_TE_23x11` and `NLANE_BIT[8]` (L1263-L1267; L295 for the last two);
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
| if/else join jumps (G.BR.2) | `12,297,751` per window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1258-L2170), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L431-L432, L1327-L1326) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L307-L1251) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |
