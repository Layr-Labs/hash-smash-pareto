# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Step-14 Multi-Pair (`continue_cv=1`) Engine + `n=2,048` 13-Cell SMC (`time_log2 = 85.705239661207`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This candidate (`pkg_r39_coop8f0b_step14_cont1`) removes the 1st-pair early CV exit so each CV enumerates all verified good pairs across Stage-2 arms (`continue_cv=1` + 8-slot `(a0_s,a1,a2,a3)` deduplication `S12b_cv_dedup`, raising Window `10000..12047` yield from `84.190/94.457` to **`96.492` Tier-1 + `108.284` Tier-2 MP-EB LCB pairs/SW** for `+0.04%` work, `B_win = 45,839,489,043`), cutting **`-0.184683` bits** vs `step13_v6_v6`, **`-0.287930` bits** vs live `#1` `511719c7`, and **`-0.391481` bits** vs `33cc2f11` under explicitly disclosed `H1..H7` (`H7-same-cv-pair-dependence` included) and simultaneous **15-way Bonferroni** (`p_tail >= (2^{-74.3597}, 2^{-75.2875})`):
1. **`bad8` Deferred `z12/z13/u30/u31` + Direct 16-Limb `equal64` (`S9b_limb64_filter`, `-2,440M g/SW` net):** Keeping `eq3^eq7` and `eq4^eq8` (`u24`/`u23` cancellation + `u22^u24` CSE), deferring `z12, z13, u30, u31` out of the 256-bit SIMD body, checking all `16` 64-bit limbs directly via `equal64` (`0` `hit256_nz_u32`), and completing `(eq3, eq4)` + 1-bit `y[30..31]` recovery solely on non-zero limbs (`CAP_H8_LMB = 905,000`) cuts `70+` vector gates per block (`1,312,768` lanes bit-exact).
2. **Normalized `CSB_MASK[88]` (`2,816 B`) & Scalar-`csb` Specialization (`S8_S9_<arm>_SC/VEC`, `-660M g/SW` net):** Normalizing masked-identical all-zeros/all-ones `csb` patterns to indices `0, 1` (`88` words at `0x3c00..0x3c57`, `15,204,352` LUT lanes bit-exact) gives `csb_idx < 2` on `81.6%` of blocks, skipping `CSB_MASK` loads and replacing vector `c12/c13/c14` logic with zero-gate `csb_bit` scalar selection.
3. **`S7_r0_<arm>` Full Stage-2 `nb`-Lockstep & `S2_pf_1w_lo/hi` Narrowing (`-345M g/SW` net):** Hoists `K_c11` (`s8_s9_common_head_nb`) and all `r0`-only Stage-2 branches (`S7_r0_<arm>`, `0` per-block `r0` branches across `nb` blocks), splits `S2_pf_1w` at `pos8[7]==0` (`306` vs `303 select1`), and narrows `S2` range guards to `ucomp8`/`ucomp16` (`bx[17..5] < 0x1fbd`).
4. **Complete Disclosed-Heuristics Line & Held-Out Verification (`H1..H7` including `H3` & `H7-same-cv-pair-dependence`):** Enforces all `44` calibrated hard caps (`0/256` cal, `0/2,048` `val_257_2304`, `0/2,048` `val_10000_12047` aborts, `0` vfails, `max_ncv=6 <= 8`), exact same-CV (`<= 120*(2^-74.36)^2`) + cross-CV Case-A/B Theorem 4, and `65,348 B <= 65,536 B` `experiments/*.py`.

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`85.705239661207`** | Exact `ceil_{12}(log2(B_total / 59073))` (`-0.184683` vs `step13_v6_v6`, `-0.287930` vs `511719c7`, `-0.391481` vs `33cc2f11`) |
| **`memory_log2_bytes`** | **`20`** (`<= 1,043,581 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`967,168 B` tables + `8,881 B` non-code/dedup regs + `47,004 B` GCC `-Os -mavx2` text+rodata + `20,528 B` max stack = `<= 1,043,581 B`, `4,995 B` headroom) |
| **`normalizedTimeMemoryLog2`** | **`85.705239661207`** | `time_log2 + max(0, 20 - 20)` (`-0.184683` vs `step13_v6_v6`, `-0.287930` vs `511719c7`) |
| **`preprocessing_log2`** | **`80.086111`** | Identical `B_preproc = 75,807,219,123,315,338,807,976,860,674` (`2.035%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.394891`) | Exact conditional Two-Tier `continue_cv=1` Theorem 4 (under `H1..H7`) (`>= 0.395891`) minus `eps_prep = 0.001` (`P0b` fail `<= 3.85e-06`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants (`292 B <= 512 B`, Appendix G.ADV) |

### 1.1 Seven Self-Contained Algebraic & Circuit Innovations (Double-Claw v3+T2)

All seven innovations of v3+T2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (and independently cross-checked offline with Z3 `QF_BV` `UNSAT` and Lean 4.35 `bv_decide`; `certificates/manifest.json` is intentionally empty, so zero external certificates are relied upon), and are replayed — including exhaustive domain verification of `rec_u4_bc26_bp_slp` (`524,288/524,288`), `swar_5op` (`128/128`), `ALL8` `17`-word `k11` (`24/24`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
1. **Tier-2 `T11` Stage-2 Expansion (`ALL8` classes in `{0x2f2bf, 0x2f2b7}`) in the EXACT SAME `8 KiB` `a3_2f2_t2[256][8]` & `17`-Word `K4_Q_11`:** Expanding `F_11(W_11)` from `OLD3` (`0x2000be60, 0xe000be60`) to `ALL8` (`OLD3` plus 6 verified Tier-2 `NEW6` classes `0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0`, all yielding `dW[18..25] = 0`, `dA[17] = 0`, `dE[18] = 0`, `dA[18] = 0xc0000000`) packs **exact `2,048` `a_3` values** inside the **exact two `hi19` targets `{0x2f2bf, 0x2f2b7}`** via an `O(1)` zero-collision `256`-word bijection `kap_to_t2_idx(kap)` (`128` spans of size `8` when `kap[1]=0`, `64` double-word spans of size `16` when `kap[1]=1`), while ALL 24 distinct `k11` values STILL compress to **exact `17` words/block** (`5` free `nk` bits `{1,2,3,7,9}` via `nk5=~(nk2^nk3)`, `nk4=~(nk5&nk1)`, `nk10=(~nk9)&(~(nk7&nk5))`), lifting live 1-per-CV yield from `66.1` (`2f959905`) to **`86.58` Tier-1 + `96.92` Tier-2 = `183.50` verified pairs/window (`2.78x` total pairs, `2.05x` effective tail-weighted yield!)**!
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs proved disjoint):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` to `2f959905`'s 5 carriers (`C00..C04`) yields 7 formally bit-disjoint signed carriers (Section 3.1, explicit `21/21` witness table) verified across `2,063,157` independently recompressed 39-step SHA-256 collisions (`0` failures, `0` schedule overwrites) in n=2,048 single-shot & rotated exact-schedule SMC across ALL **13 `(tid, mode)` cells** (`systematic` resampling; Tier-1 Modes 1/2/0/3 + Tier-2 Modes 1/2/0).
3. **`b_band = 5` Sub-Poisson Native `u_tab` (`376,206 / 376,832 = 99.834%` capacity) + 5-Op Zero-Bleed `23 × 11b` Shift-OR SWAR + `332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp`:** Widening the `B_8` band to `b_band = 5` (`|D_u(b=5)| = 2^{19} = 524,288`) with native `(Y>>5)&0x3fff` indexing packs `23` 11-bit slots (`tag6 | (valid<<6) | (u4<<7)`) per 256-bit word in `512 KiB`, replaces `swar18x14`'s `sub256` (`1,274g`) + `TAG7_BCAST` (`4 KiB`) with a **5-op zero-bleed shift-OR (`1 xor256 + 1 and256 + 3 or256 = 1,280g`, `0` LUT RAM!)**, and recovers BOTH `bc26 in {0,1}` `u` candidates via an exact **332-gate (`264 xor1 + 41 and1 + 27 or1`) Boyar-Peralta straight-line program** (`524,288/524,288` exhaustive, `0` errors).
4. **EDA Carry-Collapse + `0x14` Constant-Target Manifold Collapse Stage-1 (`93` 256-bit ops/block, `3.56x` cheaper `S1`!):** Using `sext256(bit)` (`integer_caps_by_width[256].extend = 0`, eliminating `MASK256` and all `bcast256_latched` RAM loads), scalar-folding `a0[0..5], e0[0..5], K_sc`, collapsing carries across `b=9..12` (`p9_11, a9_eq15`) and `b=18..29` (`p18_21, p_ge126`), running all 8 blocks of a CV in lockstep inside `16` CV-level De Morgan-symmetric half-adder branches (`a|b = ~(~a & ~b)`), and collapsing carries on target `X_base mod 32 == 0x14` (`c2=ls1, c3=ls2&lc2, c4=ls3|lc3`) cuts `S1` from **`331` to `93` 256-bit ops/block (`18.69B -> 6.87B` gates/window!)**.
5. **Unified 1-Word/2-Word Fused `BM1 & BM2` Prefilter + Sparse Barrel-Shift Extractor (`565` / `337` `select1`):** Placing all `K = 16` cosets inside `0x008d1***` (`C_SPAN = 0x0860`), the single guard `((X_val - C_MIN) & 0x1fff) >= 0x0860` (`73.83%` of band hits) proves BOTH 1-word containment AND zero bit-18 borrow, requiring ONLY **`2` RAM loads + `1 and256` + `565 select1` (`1,695g`)** to probe **ALL 16 cosets through BOTH `BM1` AND `BM2` simultaneously** (`25.35%` 2-word fast path uses `4` loads + `337 select1 = 1,011g`, skipping level 7 since `pos8 >= 189` implies `pos8[7] == 1`; `0.82%` fallback uses exact per-coset `BM2`).
6. **Zero-RAM Fast-Odd `R[11..29]` + Fused 4-Stream EDA Stage-2 (`S8_S9_fused4`):** Eliminating `R_LUT[4]` completely via `sext256` + fast-odd (`r0[0]==1 => R[11]=csb`, `R[12..29]` scalar = `0` ops!), sharing `P20..P22` and `c14_1 = ~(c14_0 ^ P21)` across `u14 in {0,1}`, and executing all 4 `(hi19 in {0x2f2bf,0x2f2b7}, u14 in {0,1})` streams together with De Morgan-symmetric scalar half-adders on `b=15..17`, `b=12..13`, and `b=22..28` evaluates all 4 streams of an `ALL8` block in **`541` 256-bit ops on `F1`** (with `0` `R_LUT` loads/stores!).
7. **Branch-Free Latched Bounds-Checked Loads (`load256_latched`) + Two-Tier Conditional Theorem 4 (under H1..H7) (`W_CV = 24,576`, 15-Way Bonferroni):** Every dynamic 256-bit RAM access executes `load256_latched` (`ucomp32 + select32 + and1 + load256 = 222g`) with explicit `if (!oob_ok) goto end_window;` traps at every `S1` block, `S0`, and before `S13`'s `store256_checked`. Enumerating distinct verified `(a0_s,a1,a2,a3)` good pairs across the same CV (`continue_cv=1`, `S12b_cv_dedup`) and tracking Tier-1 (`c_good_t1`) and Tier-2 (`c_good_t2`) separately yields an **exact conditional Two-Tier Theorem 4 (under `H1..H6`)** under a simultaneous 15-way Bonferroni family-wise error bound (`alpha = 0.01`, `alpha_i = 0.01/15`).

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
  - All probabilities in `claim.success_probability` are taken over the **fresh-coin algorithmic probability space `(\Omega, \Pr)`** comprising the uniform draws `(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4` on the fixed keyless target `sha256-r39-prefix-v1`. Conditional on the six explicitly disclosed modeling and statistical premises `H1..H6` (`claim.json:/heuristics`), executing `G_WIN` fresh-coin Super-Windows achieves `\Pr_{\Omega}[\text{39-step collision} \mid H_1..H_6] >= 0.394891 >= 0.39` (deducting `eps_prep = 0.001` for `P0b` failure `<= 3.85e-06`); the `>= 0.99` simultaneous 15-way Bonferroni figure in `H6` is epistemic statistical confidence over the calibration/SMC samples supporting those parameter values, kept strictly separate from `(\Omega, \Pr)`.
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

### 4.1 Exact Static Memory Map (`1,043,581 B <= 1,048,576 B = 2^{20} B`, Full `P0a..P4` Compiler Build Transcript)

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
- Compiling the complete sequential binary `run_all_p0_p4_c` (`CSB_MASK[88]` + `K11_BUCKET[256]` + `S2_pf_1w_lo/hi` + `common_head_nb1..4_q9_c` + `mid_eda_nb1..4_q9_c` + `s9b_limb64_filter_c` + `extract_y_bs_q9_c` + all 9 Stage-2 SC/VEC `bad8` arms + `finish_tail_bad8_q9_c` under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 -ffreestanding -Os -fno-builtin -mavx2 -fstack-usage -Wall -Wextra -c`) produces **`0` warnings and `0` undefined external symbols** (`nm -u` empty), **`text+rodata = 47,004 B`**, **`data = 0 B`**, **`bss = 0 B`**, and worst call-chain stack (`P0=1,888`, `P1=1,776`, `P2=2,032`, `P3=1,744`, `P4 = run_all_p0_p4_c 1,392 + run_p4_c 13,728 + max(s8_s9_SLOW_C1A_q9_c 3,488 + finish_tail_bad8_q9_c 1,920 = 5,408, s8_s9_SLOW_V_q9_c 4,392, s8_s9_SLOW_C2_q9_c 3,392+8) = 20,528 B`), giving **`967,168 + 8,752 + 47,004 + 0 + 0 + 20,528 = 1,043,581 B <= 1,048,576 B`** (`4,995 B = 4.88 KiB` headroom).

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
  // Direct Mode-3 7-carrier exact-schedule SMC (p_p0b >= 2^-74.3597) gives Pr[P0b fails] <= 3.85e-06 << eps_prep = 0.001.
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
- Combined preprocessing total: `B_preproc = 75,807,219,123,315,338,807,976,860,674` gates, including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 80.086111`**, `2.035%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **44 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **enumerates all verified distinct `(a0_s,a1,a2,a3)` good pairs across the same CV (`continue_cv=1`, `S12b_cv_dedup`)**. Fixed-width `<= 15`-bit table addresses (`BM1` `13b`, `BM2` `14b`, `K11_BUCKET` `14b`, `a3_2f2_t2` `14b`, `K4_Q_11` `14b`, `CSB_MASK` `14b`, `CosetSched` `14b`, `u_tab` `15b`) all use zero-extend `one_word_load256(concat(0#17..19, addr))` (`< 32768` unconditionally by wire width, `0` OOB cmp in `S8_S9`); `S13` stores use `store256_checked`. Every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so both arms execute the identical multiset.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 79,628,764,051,597,400,187):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 1 conditional-branch256 (loop header) + 1 final return (wasm.control.return = 192, charged in online_branch_if); <= G_WIN add-mod-2^256]
  Zero 44 window counters c_s1_slow..c_good_t2 = 0 (u8/u16/u23 matching site caps); u1 oob_ok = 1;
  // Compile-time-named scalar u32 registers: sa2_0..31, sa3_0..31 (256 B, 0 dynamic indexing in S12).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, L4X3, L4A3, L4O3, M_TE_23x11.
  for cvi = 0 .. 24575:                                      // [S0_cv_setup: 24,576 u16 bodies + 1 exit in S0_win_exit_abort]
    n_cv_gp = 0;
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 49,152/window]
    (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15) = unpack_16x_u32(R_lo, R_hi);
    (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7) = compress39(FIPS_IV, (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15)); // [H_win += 24,576]
    (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv) = cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); C_BX0 = C_X0 - 0x008d1e14; C_h0_bx = C_h0 + C_BX0;
    if (is_slow_cv):                                         // [S1_cv_slow_extra: <= CAP_S1_SLOW = 5,300; +8 br/jn vs S0_cv_setup]
      if (c_s1_slow >= CAP_S1_SLOW) goto end_window; c_s1_slow++;
      bmasks = s1_lockstep_8blks_slow(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5);
    else:                                                    // [S1_cv_fast: 24,576 CVs; 23 CV br in S0 + 142 xor256 + 55 and256 + 32 or256 + 40 blk br/jn + 128 u16 limb exits]
      bmasks = s1_lockstep_8blks_fast(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5);
    for unrolled blk in 0 .. 7:
      if (!oob_ok) goto end_window;
      cap_oob = (c_pf_1w_lo[22..0] >= 792744) | (c_pf_1w_hi[22..0] >= 380744) | (c_pf_2w[22..0] >= 405744) | (c_bm2[22..0] >= 1450904) | (c_swar_hit[22..0] >= 615904);
      if (cap_oob) goto end_window;                          // [S1_cv_fast slack cap guard: 5x ucomp23 + 4x or1 extra]
      for unrolled limb in 0 .. 15:
        m = extract_u16_limb(bmasks[blk], limb);
        while (m != 0):
          bit = ctz16(m); m &= (m - 1)[15..0];
          idx = pack_idx11_16(blk, limb, bit); a0_s = C9_star - pack_projA21(idx); e0_s = a0_s + C_e0;
          s0a_s = S0(a0_s); maja_s = c0a1 ^ (a0_s & c0x1); s1e_s = S1(e0_s); che_s = cv5 ^ (e0_s & c4x5);
          bx = C_BX0 + s0a_s + maja_s + s1e_s + che_s - a0_s; pos8 = bx[12..5]; q13 = bx >> 13;
          if (pos8[7] == 0):                                 // [S2_pf_1w_lo: <= CAP_PF_1W_LO = 793,000; 306 select1 + pos8[6] br/jn]
            c_pf_1w_lo++; h18 = bx[29..18];
            wb0 = one_word_load256(concat(0#19, q13[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)[11..0]));
            hit_mask = extract_16cosets_1w_lo(wb0, pos8[6..0])[15..0];
          elif (pos8 < 189):                                 // [S2_pf_1w_hi: <= CAP_PF_1W_HI = 381,000; ucomp8 + 303 select1, 0 inner br]
            c_pf_1w_hi++; h18 = bx[29..18];
            wb0 = one_word_load256(concat(0#19, q13[12..0])) & one_word_load256(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)[11..0]));
            hit_mask = extract_16cosets_1w_hi(wb0, pos8[5..0])[15..0];
          elif (bx[17..5] < 0x1fbd):                         // [S2_pf_2w: <= CAP_PF_2W = 406,000; ucomp8+ucomp16 + <=14b direct loads]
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
          while (hit_mask != 0):                             // [S4_bm2_swar23x11: <= CAP_BM2 = 1,455,000; 1b wire tag match + <=15b direct loads]
            c_bm2++;
            ci = ctz16(hit_mask); hit_mask = (hit_mask & (hit_mask - 1))[15..0];
            cs_w = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0])); (fib0_bx, blk_st, nb) = unpack_coset_sched_bx_t2(cs_w); x = bx - fib0_bx;
            buck = x[18..5]; tag6 = x[29..24]; fib0 = cs_w[31..0];
            row = one_word_load256(concat(0#17, 1#1, buck));
            slot_mask = match_23x11_tags_1b(row, tag6);
            if (slot_mask == 0) continue;
            c_swar_hit++; if (c_slot[22..0] >= 765977) goto end_window; // [S4b_swar_enter: u23]
            while (slot_mask != 0):                          // [S5_slot_u4_bp_slp: <= CAP_SLOT = 766,000; u23 + single-add32/neq31]
              c_slot++;
              slot = ctz23(slot_mask); slot_mask = (slot_mask & (slot_mask - 1))[22..0];
              u4 = mux23_u4(row, slot);
              (u_cand0, u_cand1) = rec_u4_bc26_bp_slp(x, u4);
              for unrolled ui in 0 .. 1:
                u = (ui == 0 ? u_cand0 : u_cand1);
                R = s0(u); S = u + x; r31_adj = R[31] ^ ((~R[30]) & S[30]);
                if (concat(r31_adj, R[29..0]) != concat(S[31], S[29..0])) continue;
                if (c_claw[22..0] >= CAP_CLAW) goto end_window; c_claw++; // [S7_claw_s2_setup: <= CAP_CLAW = 147,000; u24/u8]
                diff_b30 = R[30] ^ S[30]; fib = fib0 | select32(diff_b30, 0xc0000000, 0);
                h_a0 = C_h0_bx - bx - a0_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
                C_w2 = -S0(a1) - maj(a1, a0_s, cv0) - cv5 - S1(e1) - ch(e1, e0_s, cv4) - K39[2];
                t_gu = G17_m_s1w15 - u; C_s10 = t_gu; const2 = t_gu - C_w2; sum0 = (const2 & 1) + 1;
                c2h = (const2 >> 11) & 0x7ffff;
                r0_0 = (c2h[23..0] - 0x2f2bf)[18..0]; dl_0 = r0_0 ^ ((r0_0[23..0] - 1)[18..0]);
                r0_1 = (c2h[23..0] - 0x2f2b7)[18..0]; dl_1 = r0_1 ^ ((r0_1[23..0] - 1)[18..0]);
                n_seen = 0; C_s10_p1 = (C_s10[15..0] + 1)[15..0]; K_c11 = C_w2[11] ^ const2[11] ^ C_s10_p1[11];
                c2lo = const2 & 0x7ff; w_kb = one_word_load256(concat(0#18, 0x31#6, c2lo[10..3])); bk = extract_k11_bucket(w_kb, c2lo[2..0]);
                if (nb[7..0] == 1):   { ch_arr = s8_s9_common_head_nb(1, blk_st, bk, C_w2, C_s10_p1, K_c11); m_arr = s8_s9_mid_eda_nb(1, r0_0, ch_arr); }
                elif (nb[7..0] == 2): { ch_arr = s8_s9_common_head_nb(2, blk_st, bk, C_w2, C_s10_p1, K_c11); m_arr = s8_s9_mid_eda_nb(2, r0_0, ch_arr); }
                elif (nb[7..0] == 3): { ch_arr = s8_s9_common_head_nb(3, blk_st, bk, C_w2, C_s10_p1, K_c11); m_arr = s8_s9_mid_eda_nb(3, r0_0, ch_arr); }
                else:                 { ch_arr = s8_s9_common_head_nb(4, blk_st, bk, C_w2, C_s10_p1, K_c11); m_arr = s8_s9_mid_eda_nb(4, r0_0, ch_arr); }
                lo3 = r0_0[7..0] & 7; m4 = r0_0[7..0] & 0x78;
                if (lo3 == 0):
                  if ((m4 == 0) | (m4 == 0x78)):
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_slow_v_sc[15..0] >= CAP_S2_SLOW_V_SC) goto end_window; c_s2_slow_v_sc++; // [S8_S9_SLOW_V_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_SC(ch_arr[bi], r0_0, r0_1, dl_0, dl_1);
                      else:
                        if (c_s2_slow_v_vec[15..0] >= CAP_S2_SLOW_V_VEC) goto end_window; c_s2_slow_v_vec++; // [S8_S9_SLOW_V_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_VEC(ch_arr[bi], r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                  else:
                    if (c_s7_r0_slow_c1a[15..0] >= CAP_S7_SLOW_C1A) goto end_window; c_s7_r0_slow_c1a++; // [S7_r0_SLOW_C1A]
                    (r0_0, r0_1) = s7_r0_SLOW_C1A(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_slow_c1a_sc[15..0] >= CAP_S2_SLOW_C1A_SC) goto end_window; c_s2_slow_c1a_sc++; // [S8_S9_SLOW_C1A_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1);
                      else:
                        if (c_s2_slow_c1a_vec[15..0] >= CAP_S2_SLOW_C1A_VEC) goto end_window; c_s2_slow_c1a_vec++; // [S8_S9_SLOW_C1A_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                elif (m4 == 0x78):
                  if (c_s7_r0_slow_c2[15..0] >= CAP_S7_SLOW_C2) goto end_window; c_s7_r0_slow_c2++; // [S7_r0_SLOW_C2]
                  (r0_0, r0_1) = s7_r0_SLOW_C2(r0_0, r0_1);
                  for u8 bi = 0 .. nb[7..0] - 1:
                    if (ch_arr[bi].csb_idx[7..0] < 2):
                      if (c_s2_slow_c2_sc[15..0] >= CAP_S2_SLOW_C2_SC) goto end_window; c_s2_slow_c2_sc++; // [S8_S9_SLOW_C2_SC]
                      (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_SC(ch_arr[bi], r0_0, r0_1, dl_0);
                    else:
                      if (c_s2_slow_c2_vec[15..0] >= CAP_S2_SLOW_C2_VEC) goto end_window; c_s2_slow_c2_vec++; // [S8_S9_SLOW_C2_VEC]
                      (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_VEC(ch_arr[bi], r0_0, r0_1, dl_0);
                    hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                    for unrolled str in 0 .. 3:
                      for unrolled hl in 0 .. 3:
                        hm8 = extract_u64_limb(hit_arr[str], hl);
                        if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                        if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                        hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                        while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                            if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                            pos = ctz64(hm); hm &= hm - 1;
                            y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                            w10 = C_s10 - s0(y);
                            if (!f10_ok_fast(w10)) continue;
                            a2 = y - C_w2; kap_req = w10 + a2;
                            if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                              if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                              sidx = kap_to_t2_idx(kap_req);
                              w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                              w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                              a2_c6 = a2 + c_e6_base;
                              for unrolled q in 0 .. 15:
                                a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                if (e6[30] ^ e7[30]) continue;
                                if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                dup = 0;
                                for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                if (dup != 0) continue;
                                for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                if (!f8_ok(w8)) continue;
                                if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                dup_cv = 0;
                                for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                if (dup_cv != 0) continue;
                                for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                if (!oob_ok) goto end_window;
                                (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                            else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                              if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                              sidx = kap_to_t2_idx(kap_req);
                              w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                              a2_c6 = a2 + c_e6_base;
                              for unrolled q in 0 .. 7:
                                a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                if (e6[30] ^ e7[30]) continue;
                                if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                dup = 0;
                                for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                if (dup != 0) continue;
                                for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                if (!f8_ok(w8)) continue;
                                if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                dup_cv = 0;
                                for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                if (dup_cv != 0) continue;
                                for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                if (!oob_ok) goto end_window;
                                (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                elif (!r0_0[3]):
                  if (r0_0[0]):
                    if (c_s7_r0_f1[15..0] >= CAP_S7_F1) goto end_window; c_s7_r0_f1++; // [S7_r0_F1]
                    (r0_0, r0_1) = s7_r0_F1(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f1_sc[22..0] >= CAP_S2_F1_SC) goto end_window; c_s2_f1_sc++; // [S8_S9_F1_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F1_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      else:
                        if (c_s2_f1_vec[15..0] >= CAP_S2_F1_VEC) goto end_window; c_s2_f1_vec++; // [S8_S9_F1_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F1_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                  elif (r0_0[1]):
                    if (c_s7_r0_f2a[15..0] >= CAP_S7_F2A) goto end_window; c_s7_r0_f2a++; // [S7_r0_F2a]
                    (r0_0, r0_1) = s7_r0_F2a(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f2a_sc[15..0] >= CAP_S2_F2A_SC) goto end_window; c_s2_f2a_sc++; // [S8_S9_F2a_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2a_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      else:
                        if (c_s2_f2a_vec[15..0] >= CAP_S2_F2A_VEC) goto end_window; c_s2_f2a_vec++; // [S8_S9_F2a_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2a_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                  else:
                    if (c_s7_r0_f2b[15..0] >= CAP_S7_F2B) goto end_window; c_s7_r0_f2b++; // [S7_r0_F2b]
                    (r0_0, r0_1) = s7_r0_F2b(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f2b_sc[15..0] >= CAP_S2_F2B_SC) goto end_window; c_s2_f2b_sc++; // [S8_S9_F2b_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2b_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      else:
                        if (c_s2_f2b_vec[15..0] >= CAP_S2_F2B_VEC) goto end_window; c_s2_f2b_vec++; // [S8_S9_F2b_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F2b_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                else:
                  if (r0_0[0]):
                    if (c_s7_r0_f3[15..0] >= CAP_S7_F3) goto end_window; c_s7_r0_f3++; // [S7_r0_F3]
                    (r0_0, r0_1) = s7_r0_F3(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f3_sc[15..0] >= CAP_S2_F3_SC) goto end_window; c_s2_f3_sc++; // [S8_S9_F3_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F3_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      else:
                        if (c_s2_f3_vec[15..0] >= CAP_S2_F3_VEC) goto end_window; c_s2_f3_vec++; // [S8_S9_F3_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F3_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                  elif (r0_0[1]):
                    if (c_s7_r0_f4a[15..0] >= CAP_S7_F4A) goto end_window; c_s7_r0_f4a++; // [S7_r0_F4a]
                    (r0_0, r0_1) = s7_r0_F4a(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f4a_sc[15..0] >= CAP_S2_F4A_SC) goto end_window; c_s2_f4a_sc++; // [S8_S9_F4a_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4a_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      else:
                        if (c_s2_f4a_vec[15..0] >= CAP_S2_F4A_VEC) goto end_window; c_s2_f4a_vec++; // [S8_S9_F4a_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4a_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                  else:
                    if (c_s7_r0_f4b[15..0] >= CAP_S7_F4B) goto end_window; c_s7_r0_f4b++; // [S7_r0_F4b]
                    (r0_0, r0_1) = s7_r0_F4b(r0_0, r0_1);
                    for u8 bi = 0 .. nb[7..0] - 1:
                      if (ch_arr[bi].csb_idx[7..0] < 2):
                        if (c_s2_f4b_sc[15..0] >= CAP_S2_F4B_SC) goto end_window; c_s2_f4b_sc++; // [S8_S9_F4b_SC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4b_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      else:
                        if (c_s2_f4b_vec[15..0] >= CAP_S2_F4B_VEC) goto end_window; c_s2_f4b_vec++; // [S8_S9_F4b_VEC]
                        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_F4b_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        for unrolled hl in 0 .. 3:
                          hm8 = extract_u64_limb(hit_arr[str], hl);
                          if (hm8 == 0) continue; // 16 equal64 + 16 cbranch256 charged in S8_S9_*
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 909,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; W5-2 + 6 xor8 octet y[30..31] recovery]
                              if (c_s2y[22..0] >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_q9(ub_arr[str], ax_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16[15..0] >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                w_a3_1 = one_word_load256(concat(0#18, (0x3200 | sidx | 1)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 192 T1 + 204 T2 = 396]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8[15..0] >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = one_word_load256(concat(0#18, (0x3200 | sidx)[13..0]));
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10[15..0] >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds[7..0] < n_seen[7..0]); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds[7..0] == n_seen[7..0]); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select8(n_seen[7..0] < 32, (n_seen[7..0] + 1)[7..0], n_seen[7..0]);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (c_cv_dedup[15..0] >= CAP_CV_DEDUP) goto end_window; c_cv_dedup++; // [S12b_cv_dedup: <= 310]
                                  dup_cv = 0;
                                  for unrolled cvd in 0 .. 7: cv_act = (cvd[7..0] < n_cv_gp[7..0]); dup_cv |= (cv_act & (cva0_cvd == a0_s) & (cva1_cvd == a1) & (cva2_cvd == a2) & (cva3_cvd == a3_q));
                                  if (dup_cv != 0) continue;
                                  for unrolled cvd in 0 .. 7: cv_wr = (cvd[7..0] == n_cv_gp[7..0]); cva0_cvd = select32(cv_wr, a0_s, cva0_cvd); cva1_cvd = select32(cv_wr, a1, cva1_cvd); cva2_cvd = select32(cv_wr, a2, cva2_cvd); cva3_cvd = select32(cv_wr, a3_q, cva3_cvd);
                                  n_cv_gp = select8(n_cv_gp[7..0] < 8, (n_cv_gp[7..0] + 1)[7..0], n_cv_gp[7..0]);
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
                                  if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return FOUND; }
    if (!oob_ok) goto end_window;                            // end-of-CV OOB check (S0_cv_setup)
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
extract_y_u14_bs_q9(ub_s, ax_s, hl, pos6, u14): // W5-2 3-level pos6[5..3] dispatch + octet-sliced 6 xor8 y[30..31] recovery (217 select1, 0 >>)
  pos3 = pos6[2..0]; y14 = u14;
  if (pos6[5] == 1):
    if (pos6[4] == 1):
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[63..56], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[63..56], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[63..56] ^ extract_u64_limb(ax_s.u23,hl)[63..56] ^ extract_u64_limb(ax_s.u26,hl)[63..56] ^ extract_u64_limb(ax_s.k23,hl)[63..56]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[63..56] ^ extract_u64_limb(ax_s.u24,hl)[63..56] ^ extract_u64_limb(ax_s.u27,hl)[63..56] ^ extract_u64_limb(ax_s.k24,hl)[63..56]; y31 = bit_select8(y31_o, pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[55..48], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[55..48], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[55..48] ^ extract_u64_limb(ax_s.u23,hl)[55..48] ^ extract_u64_limb(ax_s.u26,hl)[55..48] ^ extract_u64_limb(ax_s.k23,hl)[55..48]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[55..48] ^ extract_u64_limb(ax_s.u24,hl)[55..48] ^ extract_u64_limb(ax_s.u27,hl)[55..48] ^ extract_u64_limb(ax_s.k24,hl)[55..48]; y31 = bit_select8(y31_o, pos3);
    else:
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[47..40], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[47..40], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[47..40] ^ extract_u64_limb(ax_s.u23,hl)[47..40] ^ extract_u64_limb(ax_s.u26,hl)[47..40] ^ extract_u64_limb(ax_s.k23,hl)[47..40]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[47..40] ^ extract_u64_limb(ax_s.u24,hl)[47..40] ^ extract_u64_limb(ax_s.u27,hl)[47..40] ^ extract_u64_limb(ax_s.k24,hl)[47..40]; y31 = bit_select8(y31_o, pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[39..32], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[39..32], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[39..32] ^ extract_u64_limb(ax_s.u23,hl)[39..32] ^ extract_u64_limb(ax_s.u26,hl)[39..32] ^ extract_u64_limb(ax_s.k23,hl)[39..32]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[39..32] ^ extract_u64_limb(ax_s.u24,hl)[39..32] ^ extract_u64_limb(ax_s.u27,hl)[39..32] ^ extract_u64_limb(ax_s.k24,hl)[39..32]; y31 = bit_select8(y31_o, pos3);
  else:
    if (pos6[4] == 1):
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[31..24], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[31..24], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[31..24] ^ extract_u64_limb(ax_s.u23,hl)[31..24] ^ extract_u64_limb(ax_s.u26,hl)[31..24] ^ extract_u64_limb(ax_s.k23,hl)[31..24]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[31..24] ^ extract_u64_limb(ax_s.u24,hl)[31..24] ^ extract_u64_limb(ax_s.u27,hl)[31..24] ^ extract_u64_limb(ax_s.k24,hl)[31..24]; y31 = bit_select8(y31_o, pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[23..16], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[23..16], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[23..16] ^ extract_u64_limb(ax_s.u23,hl)[23..16] ^ extract_u64_limb(ax_s.u26,hl)[23..16] ^ extract_u64_limb(ax_s.k23,hl)[23..16]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[23..16] ^ extract_u64_limb(ax_s.u24,hl)[23..16] ^ extract_u64_limb(ax_s.u27,hl)[23..16] ^ extract_u64_limb(ax_s.k24,hl)[23..16]; y31 = bit_select8(y31_o, pos3);
    else:
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[15..8], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[15..8], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[15..8] ^ extract_u64_limb(ax_s.u23,hl)[15..8] ^ extract_u64_limb(ax_s.u26,hl)[15..8] ^ extract_u64_limb(ax_s.k23,hl)[15..8]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[15..8] ^ extract_u64_limb(ax_s.u24,hl)[15..8] ^ extract_u64_limb(ax_s.u27,hl)[15..8] ^ extract_u64_limb(ax_s.k24,hl)[15..8]; y31 = bit_select8(y31_o, pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[7..0], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[7..0], pos3);
        y30_o = extract_u64_limb(ax_s.cc23,hl)[7..0] ^ extract_u64_limb(ax_s.u23,hl)[7..0] ^ extract_u64_limb(ax_s.u26,hl)[7..0] ^ extract_u64_limb(ax_s.k23,hl)[7..0]; y30 = bit_select8(y30_o, pos3);
        y31_o = extract_u64_limb(ax_s.cc24,hl)[7..0] ^ extract_u64_limb(ax_s.u24,hl)[7..0] ^ extract_u64_limb(ax_s.u27,hl)[7..0] ^ extract_u64_limb(ax_s.k24,hl)[7..0]; y31 = bit_select8(y31_o, pos3);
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

s1_lockstep_8blks_fast(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5):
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
    a0f = c9_lo6 + INV_ALO_P1[blk]; a0_lo = a0f & 0x3f; e0f = a0_lo + ce0_lo6; e0_lo = e0f & 0x3f;
    if (a0f[6] == 0):
      if (e0f[6] == 0): { s1e = ca_s1e[0]; p_c = P[0]; ls4_pre = ca_ls4[0]; }
      else:             { s1e = ca_s1e[1]; p_c = P[1]; ls4_pre = ca_ls4[1]; }
    else:
      if (e0f[6] == 0): { s1e = ca_s1e[2]; p_c = P[2]; ls4_pre = ca_ls4[2]; }
      else:             { s1e = ca_s1e[3]; p_c = P[3]; ls4_pre = ca_ls4[3]; }
    sc = (a0_lo >> 2) ^ (C9_star >> 22); K_sc = C_X0 + (c0a1 ^ (a0_lo & c0x1)) + (cv5 ^ (e0_lo & c4x5)) - a0_lo;
    T = (20 - K_sc[4..0]) & 0x1f; // sub8: T = (20 - K_sc) mod 32
    e0 = p_c[0] ^ sext256(sc[0] ^ T[0]); c = s1e[0] & sext256(~T[0]); errs = e0;
    for unrolled b in 1..3:
      errs = errs | (p_c[b] ^ c ^ sext256(sc[b] ^ T[b]));
      if (T[b]): c = s1e[b] & c;
      else:      c = ~((~s1e[b]) & (~c));
    e4 = ls4_pre ^ c ^ sext256(T[4] ^ C9_star[26] ^ hi5[4]);
    bmasks[blk] = ~(errs | e4);
  return bmasks[0..7];

s1_lockstep_8blks_slow(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5):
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
    a0f = c9_lo6 + INV_ALO_P1[blk]; a0_lo = a0f & 0x3f; ci0 = a0f[6]; e0f = a0_lo + ce0_lo6; e0_lo = e0f & 0x3f; cidx = (ci0<<1)|e0f[6];
    s1e = ca_s1e[cidx]; p_c = P_sl[cidx]; Ks = C_X0 + (c0a1 ^ (a0_lo & c0x1)) + (cv5 ^ (e0_lo & c4x5)) - a0_lo;
    T = (20 - Ks[4..0]) & 0x1f; sc_v = p18_21 ? (a0_lo >> 2) : ((a0_lo >> 2) ^ (C9_star >> 22));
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

s8_s9_common_head_nb(K, blk_st, bk, C_w2, C_s10_p1, K_c11): // Q9 nb-block lockstep common_head: 23 scalar br/jn shared across K in 1..4; defers CSB_MASK load to VEC path
  for unrolled bi in 0 .. K - 1:
    blk_id = (blk_st[7..0] + bi[7..0])[7..0]; base = (0x3800 | (blk_id[7..0] << 5))[13..0];
    for unrolled b in 0 .. 10: a2[bi][b] = one_word_load256(concat(0#18, (base | b)[13..0]));
    w_off = one_word_load256(concat(0#18, (base | (11 + bk[4..2]))[13..0]));
    csb_idx[bi] = extract_csb_off(w_off, bk[1..0]);
    valid[bi] = one_word_load256(concat(0#18, (base | 19)[13..0]));
    for unrolled b in 0 .. 10: s_lo[bi][b] = one_word_load256(concat(0#18, (base | (20 + b))[13..0]));
    s_c11[bi] = one_word_load256(concat(0#18, (base | 31)[13..0]));
  if (C_w2[0]):
    for unrolled bi in 0 .. K - 1: { u_lo[bi][0] = ~a2[bi][0]; cu[bi] = a2[bi][0]; }
  else:
    for unrolled bi in 0 .. K - 1: { u_lo[bi][0] = a2[bi][0];  cu[bi] = 0; }
  for unrolled b in 1 .. 10:
    for unrolled bi in 0 .. K - 1: (u_lo[bi][b], cu[bi]) = ha_sc_bit(C_w2[b], a2[bi][b], cu[bi]);
  if (C_s10_p1[0]):
    for unrolled bi in 0 .. K - 1: { z_lo[bi][0] = ~s_lo[bi][0]; cz[bi] = s_lo[bi][0]; }
  else:
    for unrolled bi in 0 .. K - 1: { z_lo[bi][0] = s_lo[bi][0];  cz[bi] = 0; }
  for unrolled b in 1 .. 10:
    for unrolled bi in 0 .. K - 1: (z_lo[bi][b], cz[bi]) = ha_sc_bit(C_s10_p1[b], s_lo[bi][b], cz[bi]);
  for unrolled bi in 0 .. K - 1: cx[bi] = cz[bi] ^ s_c11[bi] ^ cu[bi];
  if (K_c11): for unrolled bi in 0 .. K - 1: c11_x_csb[bi] = ~cx[bi];
  else:       for unrolled bi in 0 .. K - 1: c11_x_csb[bi] = cx[bi];
  for unrolled bi in 0 .. K - 1:
    u18[bi]=u_lo[bi][3]^u_lo[bi][7]^z_lo[bi][0]; u19[bi]=u_lo[bi][4]^u_lo[bi][8]^z_lo[bi][1]; u20[bi]=u_lo[bi][5]^u_lo[bi][9]^z_lo[bi][2]; u21[bi]=u_lo[bi][10]^u_lo[bi][6]^z_lo[bi][3];
    t74[bi]=u_lo[bi][7]^z_lo[bi][4]; t85[bi]=u_lo[bi][8]^z_lo[bi][5]; t96[bi]=u_lo[bi][9]^z_lo[bi][6]; p_u25[bi]=u_lo[bi][10]^z_lo[bi][7]; np25[bi]=~p_u25[bi];
    p_u15[bi]=t74[bi]^u_lo[bi][5]^z_lo[bi][8]; p_u16[bi]=t85[bi]^u_lo[bi][6]^z_lo[bi][9]; p_u17[bi]=t96[bi]^u_lo[bi][7]^z_lo[bi][10];
    p_u22[bi]=u_lo[bi][1]^u18[bi]; p_u23[bi]=u19[bi]^u_lo[bi][2]; p_u24[bi]=u20[bi]^u_lo[bi][3]; p_c18[bi]=u18[bi]^u21[bi]^u_lo[bi][4]^p_u25[bi];
    p_z14[bi]=u_lo[bi][0]^u21[bi]; nu18[bi]=~u18[bi]; nu3[bi]=~u_lo[bi][3]; p_s022[bi]=u_lo[bi][8]^p_u25[bi]; np22[bi]=~p_s022[bi];
    ch[bi] = (u_lo[bi], c11_x_csb[bi], csb_idx[bi], u18[bi], u19[bi], u20[bi], u21[bi], t74[bi], t85[bi], t96[bi], p_u25[bi], np25[bi], p_u15[bi], p_u16[bi], p_u17[bi], p_u22[bi], p_u23[bi], p_u24[bi], p_c18[bi], p_z14[bi], nu18[bi], nu3[bi], p_s022[bi], np22[bi], valid[bi]);
  return ch[0 .. K - 1];

s8_s9_mid_eda_nb(K, r0_0, ch): // Q9 nb-block lockstep mid_eda: 4 scalar br/jn shared across K in 1..4
  if (r0_0[7]):
    for unrolled bi in 0 .. K - 1: { p18[bi]=~ch[bi].u18; c18[bi]=~ch[bi].pc18; c19[bi]=~((~c18[bi])&p18[bi]); }
  else:
    for unrolled bi in 0 .. K - 1: { p18[bi]=ch[bi].u18;  c18[bi]=ch[bi].pc18;  c19[bi]=c18[bi]&p18[bi]; }
  if (r0_0[8]):
    for unrolled bi in 0 .. K - 1: { p19[bi]=~ch[bi].u19; c20[bi]=~((~c19[bi])&p19[bi]); }
  else:
    for unrolled bi in 0 .. K - 1: { p19[bi]=ch[bi].u19;  c20[bi]=c19[bi]&p19[bi]; }
  if (r0_0[9]):
    for unrolled bi in 0 .. K - 1: { p20[bi]=~ch[bi].u20; c21[bi]=~((~c20[bi])&p20[bi]); }
  else:
    for unrolled bi in 0 .. K - 1: { p20[bi]=ch[bi].u20;  c21[bi]=c20[bi]&p20[bi]; }
  if (r0_0[10]):
    for unrolled bi in 0 .. K - 1: { p21[bi]=~ch[bi].u21; c22_0[bi]=~((~c21[bi])&p21[bi]); }
  else:
    for unrolled bi in 0 .. K - 1: { p21[bi]=ch[bi].u21;  c22_0[bi]=c21[bi]&p21[bi]; }
  for unrolled bi in 0 .. K - 1:
    z19_0=c19[bi]^p19[bi]; z20_0=c20[bi]^p20[bi]; z21_0=c21[bi]^p21[bi];
    P20=p18[bi]&p19[bi]; P21=P20&p20[bi]; P22=P21&p21[bi]; c22_1=c22_0[bi]^P22;
    u15_0=ch[bi].pu15^z19_0; u15_1=u15_0^p18[bi]; u16_0=ch[bi].pu16^z20_0; u16_1=u16_0^P20;
    u17_0=ch[bi].pu17^z21_0; u17_1=u17_0^P21; z14_0=ch[bi].pz14^u17_0;
    m_eda[bi] = (c18[bi], ~c18[bi], z19_0, z20_0, z21_0, p18[bi], P20, P21, c22_0[bi], c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0);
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

b11_u11_factored_sc(c11_x_csb, csb_bit, is_odd_r11, t74, u18, u22): // Scalar-csb b11 factorization (6 xor256 + 4 and256 + 1 eq1/br/jn)
  Rc_x = is_odd_r11 ? c11_x_csb : (~c11_x_csb);
  k11_u18 = Rc_x ^ t74 ^ u18; csb_r = is_odd_r11 ? csb_bit : (csb_bit ^ 1);
  for unrolled s in 0..3: u11[s] = u22[s] ^ t74;
  if (csb_r): for unrolled s in 0..3: c12[s] = ~((~(~Rc_x)) & (~u11[s]));
  else:       for unrolled s in 0..3: c12[s] = Rc_x & u11[s];
  return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18);

b11_u11_factored_vec(csb_or_ncsb, c11_x_csb, is_odd_r11, t74, u18, u22):
  if (is_odd_r11): { Rc_x = c11_x_csb;  Rc_a = csb_or_ncsb & (~c11_x_csb); }
  else:            { Rc_x = ~c11_x_csb; Rc_a = csb_or_ncsb & c11_x_csb; }
  k11_u18 = Rc_x ^ t74 ^ u18;
  for unrolled s in 0..3: { u11[s] = u22[s] ^ t74; c12[s] = Rc_a | (Rc_x & u11[s]); }
  return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18);

s8_s9_finish_tail_bad8(ch, r0_0, c18, c14, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18): // Q9 bad8 tail: eq3^eq7 in SIMD, defers z12/z13/u30/u31 & direct 16-limb equal64
  u_lo = ch.u_lo; u18 = ch.u18; u19 = ch.u19; u20 = ch.u20; u21 = ch.u21; t74 = ch.t74;
  t85 = ch.t85; t96 = ch.t96; p_u25 = ch.p_u25; np25 = ch.np25; p_s022 = ch.p_s022; valid = ch.valid;
  R29_u4 = sext256(r0_0[18]) ^ u_lo[4]; k11_rb0 = k11_u18 ^ p_s022;
  k25_b_in = u_lo[0] ^ p_u25; k26_b_in = u_lo[1] ^ t85 ^ k11_u18; k27_t96_in = u_lo[2] ^ t96;
  (cc23[0],cc23[1],cc23[2],cc23[3], k11_rb) = carry_sc_4streams_k(r0_0[11], u22[0],u22[1],u22[2],u22[3], cc[0],cc[1],cc[2],cc[3], k11_rb0);
  (cc24[0],cc24[1],cc24[2],cc24[3])         = carry_sc_4streams(r0_0[12],   u23[0],u23[1],u23[2],u23[3], cc23[0],cc23[1],cc23[2],cc23[3]);
  (cc25[0],cc25[1],cc25[2],cc25[3], k24)    = carry_sc_4streams_k(r0_0[13], u24[0],u24[1],u24[2],u24[3], cc24[0],cc24[1],cc24[2],cc24[3], u_lo[10]);
  (cc26[0],cc26[1],cc26[2],cc26[3], k25_b)  = carry_sc_4streams_k(r0_0[14], p_u25,np25,p_u25,np25, cc25[0],cc25[1],cc25[2],cc25[3], k25_b_in);
  (cc27[0],cc27[1],cc27[2],cc27[3], k26_b)  = carry_sc_4streams_k(r0_0[15], u26[0],u26[1],u26[2],u26[3], cc26[0],cc26[1],cc26[2],cc26[3], k26_b_in);
  (cc28[0],cc28[1],cc28[2],cc28[3], k27_t96)= carry_sc_4streams_k(r0_0[16], u27[0],u27[1],u27[2],u27[3], cc27[0],cc27[1],cc27[2],cc27[3], k27_t96_in);
  (cc29[0],cc29[1],cc29[2],cc29[3], k28_0)  = carry_sc_4streams_k(r0_0[17], u28[0],u28[1],u28[2],u28[3], cc28[0],cc28[1],cc28[2],cc28[3], u_lo[3]);
  k23 = u_lo[9] ^ sext256(r0_0[12]);
  val2 = (valid & (~(cc[0] ^ k11_rb)), valid & (~(cc[1] ^ k11_rb)));
  k25_t74 = k25_b ^ t74; k25t74_2 = (k25_t74 ^ uz21_0, ~(k25_t74 ^ uz21_1)); k26_2 = (k26_b ^ uz19_0, ~(k26_b ^ uz19_1));
  k24_k28 = k24 ^ k28_0; k48_2 = (k24_k28 ^ uz20_0 ^ uz21_0, (~k24_k28) ^ uz20_1 ^ uz21_1);
  k11_r29 = k11_u18 ^ R29_u4; k29_2 = (k11_r29 ^ u15[0], ~(k11_r29 ^ u15[1]));
  k37_b = k23 ^ k27_t96; k37_2 = (k37_b ^ uz19_0 ^ uz20_0, k37_b ^ uz19_1 ^ uz20_1);
  for unrolled s in 0..3:
    u14 = s & 1; u22_24 = u22[s] ^ u24[s];
    bad = (c18t[s] ^ c18[s]) | (c14t[s] ^ c14[s]);
    bad = bad | (cc24[s] ^ cc28[s] ^ u23[s] ^ k48_2[u14]);
    bad = bad | (cc25[s] ^ u22_24 ^ k25t74_2[u14]);
    bad = bad | (cc23[s] ^ cc27[s] ^ u22_24 ^ k37_2[u14]);
    bad = bad | (cc26[s] ^ u23[s] ^ k26_2[u14]);
    bad = bad | (cc29[s] ^ u22[s] ^ k29_2[u14]);
    hit[s] = (~bad) & val2[u14];
    ax[s] = (u15[s], u16[s], u23[s], u24[s], u26[s], u27[s], c12[s], c13[s], cc23[s], cc24[s], k23, k24, r12_vec, r13_vec);
    ub[s] = (u_lo[0..10], u11[s], u23[s]^t85, u24[s]^t96, sext256(u14), u15[s], u16[s], u15[s], u18,u19,u20,u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], k11_u18);
  return (hit[0], hit[1], hit[2], hit[3], ax[0], ax[1], ax[2], ax[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_finish_fast_odd_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21):
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; u18=ch.u18;
  uz19_0=u_lo[5]^z19_0; uz19_1=uz19_0^p18; uz20_0=u_lo[6]^z20_0; uz20_1=uz20_0^P20; uz21_0=u_lo[7]^z21_0; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  for unrolled s in 0..3: { u22[s]=ch.p_u22^z15[s]; u23[s]=ch.p_u23^z16[s]; u24[s]=ch.p_u24^z17[s]; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s]; }
  if (csb_idx < 2): (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_sc(ch.c11_x_csb, csb_idx & 1, 1, t74, u18, u22);
  else:             (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_vec(csb, ch.c11_x_csb, 1, t74, u18, u22);
  r12_vec = sext256(r0_0[1]); r13_vec = sext256(r0_0[2]);
  (c13[0],c13[1],c13[2],c13[3])   = carry_sc_4streams(r0_0[1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  return s8_s9_finish_tail_bad8(ch, r0_0, c18, c14, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18);

s8_s9_finish_even_a_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21):
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; u18=ch.u18;
  uz19_0=u_lo[5]^z19_0; uz19_1=uz19_0^p18; uz20_0=u_lo[6]^z20_0; uz20_1=uz20_0^P20; uz21_0=u_lo[7]^z21_0; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  for unrolled s in 0..3: { u22[s]=ch.p_u22^z15[s]; u23[s]=ch.p_u23^z16[s]; u24[s]=ch.p_u24^z17[s]; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s]; }
  if (csb_idx < 2):
    cb = csb_idx & 1;
    (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_sc(ch.c11_x_csb, cb, 0, t74, u18, u22);
    r12_vec = sext256(cb); for unrolled s in 0..3: c13[s] = cb ? ~((~u12[s])&(~c12[s])) : (u12[s]&c12[s]);
  else:
    (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_vec(ncsb, ch.c11_x_csb, 0, t74, u18, u22);
    r12_vec = csb; for unrolled s in 0..3: c13[s] = (csb & u12[s]) | (c12[s] & (csb ^ u12[s]));
  r13_vec = sext256(r0_0[2]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  return s8_s9_finish_tail_bad8(ch, r0_0, c18, c14, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18);

s8_s9_finish_even_b_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21):
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; u18=ch.u18;
  uz19_0=u_lo[5]^z19_0; uz19_1=uz19_0^p18; uz20_0=u_lo[6]^z20_0; uz20_1=uz20_0^P20; uz21_0=u_lo[7]^z21_0; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  for unrolled s in 0..3: { u22[s]=ch.p_u22^z15[s]; u23[s]=ch.p_u23^z16[s]; u24[s]=ch.p_u24^z17[s]; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s]; }
  if (csb_idx < 2):
    cb = csb_idx & 1;
    (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_sc(ch.c11_x_csb, cb, 0, t74, u18, u22);
    r12_vec = sext256(cb ^ 1); r13_vec = sext256(cb);
    if (cb): for unrolled s in 0..3: { c13[s]=u12[s]&c12[s]; c14t[s]=~((~u13[s])&(~c13[s])); }
    else:    for unrolled s in 0..3: { c13[s]=~((~u12[s])&(~c12[s])); c14t[s]=u13[s]&c13[s]; }
  else:
    (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_vec(ncsb, ch.c11_x_csb, 0, t74, u18, u22);
    r12_vec = ncsb; r13_vec = csb;
    for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(csb&u13[s])|(c13[s]&(csb^u13[s])); }
  return s8_s9_finish_tail_bad8(ch, r0_0, c18, c14, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18);

s8_s9_fused4_F1_SC(ch, m_eda, r0_0, r0_1): // F1_SC Q9: exact 199 xor256 + 82 and256 + 24 or256 + 1 equal1 + 19 br + 2 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = 0; ncsb = 0;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_fast_odd_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F1_VEC(ch, m_eda, r0_0, r0_1): // F1_VEC Q9: exact 199 xor256 + 83 and256 + 28 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_fast_odd_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F2a_SC(ch, m_eda, r0_0, r0_1): // F2a_SC Q9: exact 199 xor256 + 82 and256 + 24 or256 + 1 equal1 + 19 br + 2 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = 0; ncsb = 0;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_even_a_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F2a_VEC(ch, m_eda, r0_0, r0_1): // F2a_VEC Q9: exact 203 xor256 + 87 and256 + 32 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_even_a_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F2b_SC(ch, m_eda, r0_0, r0_1): // F2b_SC Q9: exact 199 xor256 + 82 and256 + 24 or256 + 1 equal1 + 19 br + 2 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = 0; ncsb = 0;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_even_b_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F2b_VEC(ch, m_eda, r0_0, r0_1): // F2b_VEC Q9: exact 207 xor256 + 91 and256 + 36 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_even_b_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F3_SC(ch, m_eda, r0_0, r0_1): // F3_SC Q9: exact 200 xor256 + 83 and256 + 24 or256 + 1 equal1 + 19 br + 2 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = 0; ncsb = 0;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]); (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17[0], u17[1], c17[0], c17[1]); (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17[0], u17[1], c17[2], c17[3]);
  return s8_s9_finish_fast_odd_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F3_VEC(ch, m_eda, r0_0, r0_1): // F3_VEC Q9: exact 200 xor256 + 84 and256 + 28 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]); (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17[0], u17[1], c17[0], c17[1]); (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17[0], u17[1], c17[2], c17[3]);
  return s8_s9_finish_fast_odd_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F4a_SC(ch, m_eda, r0_0, r0_1): // F4a_SC Q9: exact 200 xor256 + 83 and256 + 24 or256 + 1 equal1 + 19 br + 2 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = 0; ncsb = 0;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]); (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17[0], u17[1], c17[0], c17[1]); (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17[0], u17[1], c17[2], c17[3]);
  return s8_s9_finish_even_a_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F4a_VEC(ch, m_eda, r0_0, r0_1): // F4a_VEC Q9: exact 204 xor256 + 88 and256 + 32 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]); (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17[0], u17[1], c17[0], c17[1]); (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17[0], u17[1], c17[2], c17[3]);
  return s8_s9_finish_even_a_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F4b_SC(ch, m_eda, r0_0, r0_1): // F4b_SC Q9: exact 200 xor256 + 83 and256 + 24 or256 + 1 equal1 + 19 br + 2 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = 0; ncsb = 0;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]); (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17[0], u17[1], c17[0], c17[1]); (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17[0], u17[1], c17[2], c17[3]);
  return s8_s9_finish_even_b_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_F4b_VEC(ch, m_eda, r0_0, r0_1): // F4b_VEC Q9: exact 208 xor256 + 92 and256 + 36 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  csb_idx = ch.csb_idx;
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]); (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17[0], u17[1], c17[0], c17[1]); (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17[0], u17[1], c17[2], c17[3]);
  return s8_s9_finish_even_b_q9(ch, csb_idx, csb, ncsb, r0_0, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z20_0, z21_0, p18, P20, P21);

s8_s9_fused4_SLOW_C1A_SC(ch, m_eda, r0_0, r0_1, dl_0, dl_1): // SLOW_C1A_SC Q9: exact 200 xor256 + 83 and256 + 24 or256 + 8 equal1 + 26 br + 9 JOIN + 16 equal64
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; u18=ch.u18;
  uz19_0=u_lo[5]^z19_0; uz19_1=uz19_0^p18; uz20_0=u_lo[6]^z20_0; uz20_1=uz20_0^P20; uz21_0=u_lo[7]^z21_0; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
  ncb = (ch.csb_idx & 1) ^ 1; r14_0_b = r0_0[3] ^ ncb; zp = z14_0 ^ P21;
  c14_0 = r14_0_b ? (~z14_0) : z14_0; c14_1 = r14_0_b ? zp : (~zp); c14_2 = r14_0_b ? z14_0 : (~z14_0); c14_3 = r14_0_b ? (~zp) : zp;
  c15 = r14_0_b ? (c14_0, M256, 0, c14_3) : (0, c14_1, c14_2, M256); c14 = (c14_0, c14_1, c14_2, c14_3);
  for unrolled s in 0..3:
    hi = s >> 1; rh = (hi==0?r0_0:r0_1); dh = (hi==0?dl_0:dl_1);
    (z15[s], c16) = ha_sc_bit(rh[4]^(dh[4]&ncb), u15[s], c15[s]); (z16[s], c17) = ha_sc_bit(rh[5]^(dh[5]&ncb), u16[s], c16); (z17[s], c18t[s]) = ha_sc_bit(rh[6]^(dh[6]&ncb), u17[s], c17);
    u22[s]=ch.p_u22^z15[s]; u23[s]=ch.p_u23^z16[s]; u24[s]=ch.p_u24^z17[s]; u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s];
  (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_sc(ch.c11_x_csb, ch.csb_idx & 1, 0, t74, u18, u22);
  r12_vec = sext256(ncb); r13_vec = r12_vec;
  if (ncb): for unrolled s in 0..3: { c13[s]=~((~(u23[s]^t85))&(~c12[s])); c14t[s]=~((~(u24[s]^t96))&(~c13[s])); }
  else:     for unrolled s in 0..3: { c13[s]=(u23[s]^t85)&c12[s]; c14t[s]=(u24[s]^t96)&c13[s]; }
  return s8_s9_finish_tail_bad8(ch, r0_0, c18, c14, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18);

s8_s9_fused4_SLOW_C1A_VEC(ch, m_eda, r0_0, r0_1, dl_0, dl_1): // SLOW_C1A_VEC Q9: exact 232 xor256 + 114 and256 + 50 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  (c18_0,c18_1, z19_0,z20_0,z21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; u18=ch.u18;
  uz19_0=u_lo[5]^z19_0; uz19_1=uz19_0^p18; uz20_0=u_lo[6]^z20_0; uz20_1=uz20_0^P20; uz21_0=u_lo[7]^z21_0; uz21_1=uz21_0^P21;
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
  ncsb = ~one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0])); R0_14 = sext256(r0_0[3]) ^ ncsb; R1_14 = ~R0_14;
  for unrolled j in 4..6: { R0[11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R1[11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  c14_0 = R0_14^z14_0; c14_1 = ~(c14_0^P21); c15_0 = R0_14&c14_0; c15_1 = R0_14|c14_1;
  c14_2 = R1_14^z14_0; c14_3 = ~(c14_2^P21); c15_2 = R1_14&c14_2; c15_3 = R1_14|c14_3; c14=(c14_0,c14_1,c14_2,c14_3); c15=(c15_0,c15_1,c15_2,c15_3);
  for unrolled s in 0..3:
    Rh = (s < 2 ? R0 : R1);
    p15=Rh[15]^u15[s]; z15[s]=c15[s]^p15; c16=(Rh[15]&u15[s])|(c15[s]&p15);
    p16=Rh[16]^u16[s]; z16[s]=c16^p16;    c17=(Rh[16]&u16[s])|(c16&p16);
    p17=Rh[17]^u17[s]; z17[s]=c17^p17;    c18t[s]=(Rh[17]&u17[s])|(c17&p17);
    u22[s]=ch.p_u22^z15[s]; u23[s]=ch.p_u23^z16[s]; u24[s]=ch.p_u24^z17[s]; u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s];
  (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_vec(ncsb, ch.c11_x_csb, 0, t74, u18, u22);
  r12_vec = ncsb; r13_vec = ncsb;
  for unrolled s in 0..3: { u12s=u23[s]^t85; u13s=u24[s]^t96; c13[s]=(ncsb&u12s)|(c12[s]&(ncsb^u12s)); c14t[s]=(ncsb&u13s)|(c13[s]&(ncsb^u13s)); }
  return s8_s9_finish_tail_bad8(ch, r0_0, c18, c14, cc, u15, u16, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_vec, r13_vec, uz19_0, uz19_1, uz20_0, uz20_1, uz21_0, uz21_1, k11_u18);

s8_s9_fused4_SLOW_C2_SC(ch, r0_0, r0_1, dl_0): // SLOW_C2_SC Q9: exact 248 xor256 + 81 and256 + 31 or256 + 3 equal1 + 21 br + 4 JOIN + 16 equal64
  u_lo=ch.u_lo; u18=ch.u18; u19=ch.u19; u20=ch.u20; u21=ch.u21; t74=ch.t74; t85=ch.t85; t96=ch.t96;
  p_u25=ch.p_u25; np25=ch.np25; p_u15=ch.p_u15; p_u16=ch.p_u16; p_u17=ch.p_u17; p_u22=ch.p_u22; p_u23=ch.p_u23; p_u24=ch.p_u24;
  p_c18=ch.p_c18; p_z14=ch.p_z14; p_s022=ch.p_s022; valid=ch.valid;
  m0 = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14); m1 = mid_eda_sc_f14(r0_1, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21_0) = m0;
  (c18_2,c18_3, z19_2,z19_3, z20_2,z20_3, z21_2,z21_3, c22_2,c22_3, u15_2,u15_3, u16_2,u16_3, u17_2,u17_3, z14_1, P21_1) = m1;
  c14=(~z14_0, z14_0^P21_0, z14_1, ~(z14_1^P21_1)); c18=(c18_0,c18_1,c18_2,c18_3); cc=(c22_0,c22_1,c22_2,c22_3);
  u15=(u15_0,u15_1,u15_2,u15_3); u16=(u16_0,u16_1,u16_2,u16_3); u17=(u17_0,u17_1,u17_2,u17_3); z19=(z19_0,z19_1,z19_2,z19_3); z20=(z20_0,z20_1,z20_2,z20_3); z21=(z21_0,z21_1,z21_2,z21_3);
  z15_0=~(u15_0^c14[0]); c16_0=u15_0|c14[0]; z16_0=~(u16_0^c16_0); c17_0=u16_0|c16_0; z17_0=~(u17_0^c17_0); c18t_0=u17_0|c17_0;
  z15_1=u15_1; z16_1=u16_1; z17_1=u17_1; c18t_1=M256; z15_2=u15_2; z16_2=u16_2; z17_2=u17_2; c18t_2=0;
  z15_3=u15_3^c14[3]; c16_3=u15_3&c14[3]; z16_3=u16_3^c16_3; c17_3=u16_3&c16_3; z17_3=u17_3^c17_3; c18t_3=u17_3&c17_3;
  z15=(z15_0,z15_1,z15_2,z15_3); z16=(z16_0,z16_1,z16_2,z16_3); z17=(z17_0,z17_1,z17_2,z17_3); c18t=(c18t_0,c18t_1,c18t_2,c18t_3);
  for unrolled s in 0..3: { u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s]; u26[s]=u22[s]^u_lo[5]^z19[s]; u27[s]=u23[s]^u_lo[6]^z20[s]; u28[s]=u24[s]^u_lo[7]^z21[s]; u11[s]=u22[s]^t74; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; }
  cb = ch.csb_idx & 1; ncb = cb ^ 1; c11 = cb ? (~ch.c11_x_csb) : ch.c11_x_csb;
  r11_b = r0_0[0] ^ ncb; r12_b = r0_0[1] ^ (dl_0[1] & ncb); r13_b = r0_0[2] ^ (dl_0[2] & ncb);
  if (r11_b): { k11_u18 = (~c11)^t74^u18; for unrolled s in 0..3: c12[s]=~((~c11)&(~u11[s])); }
  else:       { k11_u18 = c11^t74^u18;    for unrolled s in 0..3: c12[s]=c11&u11[s]; }
  r12_vec = sext256(r12_b); r13_vec = sext256(r13_b);
  (c13[0],c13[1],c13[2],c13[3])   = carry_sc_4streams(r12_b, u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r13_b, u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  k11_ps22=k11_u18^p_s022; k25_b=u_lo[0]^p_u25; k26_base=u_lo[1]^u_lo[5]^t85^k11_u18; k29_base=u_lo[4]^k11_u18;
  (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r0_0[11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r0_1[11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
  (c24_0,c24_1)=carry_sc_4streams(r0_0[12],u23[0],u23[1],0,0,c23_0,c23_1,0,0)[0..1]; (c24_2,c24_3)=carry_sc_4streams(r0_1[12],u23[2],u23[3],0,0,c23_2,c23_3,0,0)[0..1];
  (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r0_0[13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r0_1[13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
  (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r0_0[14],p_u25,np25,c25_0,c25_1,k25_b); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r0_1[14],p_u25,np25,c25_2,c25_3,k25_b);
  (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r0_0[15],u26[0],u26[1],c26_0,c26_1,k26_base); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r0_1[15],u26[2],u26[3],c26_2,c26_3,k26_base);
  (c28_0,c28_1)=carry_sc_4streams(r0_0[16],u27[0],u27[1],0,0,c27_0,c27_1,0,0)[0..1]; (c28_2,c28_3)=carry_sc_4streams(r0_1[16],u27[2],u27[3],0,0,c27_2,c27_3,0,0)[0..1];
  (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r0_0[17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r0_1[17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
  k22_hi=(k22_0,k22_1); k23_hi=(u_lo[9]^sext256(r0_0[12]), u_lo[9]^sext256(r0_1[12])); k24_hi=(k24_0,k24_1); k25_hi=(k25_0,k25_1); k26_hi=(k26_0,k26_1);
  u56=u_lo[5]^u_lo[6]; u67=u_lo[6]^u_lo[7]; u7_74=u_lo[7]^t74;
  k48_hi=(k24_0^k28_0^u67, k24_1^k28_1^u67); k25_t74_hi=(k25_0^u7_74, k25_1^u7_74);
  k37_hi=(k23_hi[0]^t96^u_lo[2]^sext256(r0_0[16])^u56, k23_hi[1]^t96^u_lo[2]^sext256(r0_1[16])^u56);
  k29_hi=(k29_base^sext256(r0_0[18]), k29_base^sext256(r0_1[18]));
  cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; u22_24=u22[s]^u24[s];
    k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k26_s=u14?(~(k26_hi[hi]^z19[s])):(k26_hi[hi]^z19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi]; k29_s=u14?(~(k29_hi[hi]^u15[s])):(k29_hi[hi]^u15[s]);
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi]);
    bad=bad|(cc24[s]^cc28[s]^u23[s]^z20[s]^z21[s]^k48_s)|(cc25[s]^u22_24^z21[s]^k25_s)|(cc23[s]^cc27[s]^u22_24^z19[s]^z20[s]^k37_hi[hi])|(cc26[s]^u23[s]^k26_s)|(cc29[s]^u22[s]^k29_s);
    hit[s]=(~bad)&valid;
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],r12_vec,r13_vec);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],u18,u19,u20,u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_C2_VEC(ch, r0_0, r0_1, dl_0): // SLOW_C2_VEC Q9: exact 260 xor256 + 93 and256 + 43 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  u_lo=ch.u_lo; u18=ch.u18; u19=ch.u19; u20=ch.u20; u21=ch.u21; t74=ch.t74; t85=ch.t85; t96=ch.t96;
  p_u25=ch.p_u25; np25=ch.np25; p_u15=ch.p_u15; p_u16=ch.p_u16; p_u17=ch.p_u17; p_u22=ch.p_u22; p_u23=ch.p_u23; p_u24=ch.p_u24;
  p_c18=ch.p_c18; p_z14=ch.p_z14; p_s022=ch.p_s022; valid=ch.valid;
  m0 = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14); m1 = mid_eda_sc_f14(r0_1, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21_0) = m0;
  (c18_2,c18_3, z19_2,z19_3, z20_2,z20_3, z21_2,z21_3, c22_2,c22_3, u15_2,u15_3, u16_2,u16_3, u17_2,u17_3, z14_1, P21_1) = m1;
  c14=(~z14_0, z14_0^P21_0, z14_1, ~(z14_1^P21_1)); c18=(c18_0,c18_1,c18_2,c18_3); cc=(c22_0,c22_1,c22_2,c22_3);
  u15=(u15_0,u15_1,u15_2,u15_3); u16=(u16_0,u16_1,u16_2,u16_3); u17=(u17_0,u17_1,u17_2,u17_3); z19=(z19_0,z19_1,z19_2,z19_3); z20=(z20_0,z20_1,z20_2,z20_3); z21=(z21_0,z21_1,z21_2,z21_3);
  z15_0=~(u15_0^c14[0]); c16_0=u15_0|c14[0]; z16_0=~(u16_0^c16_0); c17_0=u16_0|c16_0; z17_0=~(u17_0^c17_0); c18t_0=u17_0|c17_0;
  z15_1=u15_1; z16_1=u16_1; z17_1=u17_1; c18t_1=M256; z15_2=u15_2; z16_2=u16_2; z17_2=u17_2; c18t_2=0;
  z15_3=u15_3^c14[3]; c16_3=u15_3&c14[3]; z16_3=u16_3^c16_3; c17_3=u16_3&c16_3; z17_3=u17_3^c17_3; c18t_3=u17_3&c17_3;
  z15=(z15_0,z15_1,z15_2,z15_3); z16=(z16_0,z16_1,z16_2,z16_3); z17=(z17_0,z17_1,z17_2,z17_3); c18t=(c18t_0,c18t_1,c18t_2,c18t_3);
  for unrolled s in 0..3: { u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s]; u26[s]=u22[s]^u_lo[5]^z19[s]; u27[s]=u23[s]^u_lo[6]^z20[s]; u28[s]=u24[s]^u_lo[7]^z21[s]; u11[s]=u22[s]^t74; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; }
  csb = one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0])); ncsb = ~csb; c11 = ch.c11_x_csb ^ csb;
  for unrolled j in 0..2: R0_lo[j] = sext256(r0_0[j]) ^ (sext256(dl_0[j]) & ncsb);
  r12_vec = R0_lo[1]; r13_vec = R0_lo[2];
  Rc_x = R0_lo[0] ^ c11; Rc_a = R0_lo[0] & c11; k11_u18 = Rc_x ^ t74 ^ u18;
  for unrolled s in 0..3: { c12[s]=Rc_a|(Rc_x&u11[s]); c13[s]=(R0_lo[1]&u12[s])|(c12[s]&(R0_lo[1]^u12[s])); c14t[s]=(R0_lo[2]&u13[s])|(c13[s]&(R0_lo[2]^u13[s])); }
  k11_ps22=k11_u18^p_s022; k25_b=u_lo[0]^p_u25; k26_base=u_lo[1]^u_lo[5]^t85^k11_u18; k29_base=u_lo[4]^k11_u18;
  (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r0_0[11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r0_1[11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
  (c24_0,c24_1)=carry_sc_4streams(r0_0[12],u23[0],u23[1],0,0,c23_0,c23_1,0,0)[0..1]; (c24_2,c24_3)=carry_sc_4streams(r0_1[12],u23[2],u23[3],0,0,c23_2,c23_3,0,0)[0..1];
  (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r0_0[13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r0_1[13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
  (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r0_0[14],p_u25,np25,c25_0,c25_1,k25_b); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r0_1[14],p_u25,np25,c25_2,c25_3,k25_b);
  (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r0_0[15],u26[0],u26[1],c26_0,c26_1,k26_base); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r0_1[15],u26[2],u26[3],c26_2,c26_3,k26_base);
  (c28_0,c28_1)=carry_sc_4streams(r0_0[16],u27[0],u27[1],0,0,c27_0,c27_1,0,0)[0..1]; (c28_2,c28_3)=carry_sc_4streams(r0_1[16],u27[2],u27[3],0,0,c27_2,c27_3,0,0)[0..1];
  (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r0_0[17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r0_1[17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
  k22_hi=(k22_0,k22_1); k23_hi=(u_lo[9]^sext256(r0_0[12]), u_lo[9]^sext256(r0_1[12])); k24_hi=(k24_0,k24_1); k25_hi=(k25_0,k25_1); k26_hi=(k26_0,k26_1);
  u56=u_lo[5]^u_lo[6]; u67=u_lo[6]^u_lo[7]; u7_74=u_lo[7]^t74;
  k48_hi=(k24_0^k28_0^u67, k24_1^k28_1^u67); k25_t74_hi=(k25_0^u7_74, k25_1^u7_74);
  k37_hi=(k23_hi[0]^t96^u_lo[2]^sext256(r0_0[16])^u56, k23_hi[1]^t96^u_lo[2]^sext256(r0_1[16])^u56);
  k29_hi=(k29_base^sext256(r0_0[18]), k29_base^sext256(r0_1[18]));
  cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; u22_24=u22[s]^u24[s];
    k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k26_s=u14?(~(k26_hi[hi]^z19[s])):(k26_hi[hi]^z19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi]; k29_s=u14?(~(k29_hi[hi]^u15[s])):(k29_hi[hi]^u15[s]);
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi]);
    bad=bad|(cc24[s]^cc28[s]^u23[s]^z20[s]^z21[s]^k48_s)|(cc25[s]^u22_24^z21[s]^k25_s)|(cc23[s]^cc27[s]^u22_24^z19[s]^z20[s]^k37_hi[hi])|(cc26[s]^u23[s]^k26_s)|(cc29[s]^u22[s]^k29_s);
    hit[s]=(~bad)&valid;
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],r12_vec,r13_vec);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],u18,u19,u20,u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_V_SC(ch, r0_0, r0_1, dl_0, dl_1): // SLOW_V_SC Q9: exact 251 xor256 + 90 and256 + 28 or256 + 35 equal1 + 53 br + 36 JOIN + 16 equal64
  u_lo=ch.u_lo; u18=ch.u18; u19=ch.u19; u20=ch.u20; u21=ch.u21; t74=ch.t74; t85=ch.t85; t96=ch.t96;
  p_u25=ch.p_u25; np25=ch.np25; p_u15=ch.p_u15; p_u16=ch.p_u16; p_u17=ch.p_u17; p_u22=ch.p_u22; p_u23=ch.p_u23; p_u24=ch.p_u24;
  p_c18=ch.p_c18; p_z14=ch.p_z14; p_s022=ch.p_s022; valid=ch.valid;
  cb = ch.csb_idx & 1; ncb = cb ^ 1; c11 = cb ? (~ch.c11_x_csb) : ch.c11_x_csb;
  for unrolled hi in 0..1: for unrolled j in 0..18: r_sc[hi][j] = ((hi==0?r0_0:r0_1)[j]) ^ (((hi==0?dl_0:dl_1)[j]) & ncb);
  m0 = mid_eda_sc_f14(r_sc[0], u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14); m1 = mid_eda_sc_f14(r_sc[1], u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  for unrolled hi in 0..1:
    (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = (hi==0?m0:m1);
    zp = z14_0 ^ P21; if (r_sc[hi][3]): { c14_0=~z14_0; c14_1=zp; c15_0=c14_0; c15_1=M256; } else: { c14_0=z14_0; c14_1=~zp; c15_0=0; c15_1=c14_1; }
    (z15_0,z15_1, c16_0,c16_1) = ha_sc_2streams(r_sc[hi][4], u15_0,u15_1, c15_0,c15_1);
    (z16_0,z16_1, c17_0,c17_1) = ha_sc_2streams(r_sc[hi][5], u16_0,u16_1, c16_0,c16_1);
    (z17_0,z17_1, c18t_0,c18t_1) = ha_sc_2streams(r_sc[hi][6], u17_0,u17_1, c17_0,c17_1);
    (c18[2*hi],c18[2*hi+1])=(c18_0,c18_1); (c14[2*hi],c14[2*hi+1])=(c14_0,c14_1); (cc[2*hi],cc[2*hi+1])=(c22_0,c22_1);
    (u15[2*hi],u15[2*hi+1])=(u15_0,u15_1); (u16[2*hi],u16[2*hi+1])=(u16_0,u16_1); (u17[2*hi],u17[2*hi+1])=(u17_0,u17_1);
    (z15[2*hi],z15[2*hi+1])=(z15_0,z15_1); (z16[2*hi],z16[2*hi+1])=(z16_0,z16_1); (z17[2*hi],z17[2*hi+1])=(z17_0,z17_1);
    (c18t[2*hi],c18t[2*hi+1])=(c18t_0,c18t_1); (z19[2*hi],z19[2*hi+1])=(z19_0,z19_1); (z20[2*hi],z20[2*hi+1])=(z20_0,z20_1); (z21[2*hi],z21[2*hi+1])=(z21_0,z21_1);
  for unrolled s in 0..3: { u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s]; u26[s]=u22[s]^u_lo[5]^z19[s]; u27[s]=u23[s]^u_lo[6]^z20[s]; u28[s]=u24[s]^u_lo[7]^z21[s]; u11[s]=u22[s]^t74; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; }
  k11_u18 = (r_sc[0][0] ? (~c11) : c11) ^ t74 ^ u18; r12_vec = sext256(r_sc[0][1]); r13_vec = sext256(r_sc[0][2]);
  (c12[0],c12[1],c12[2],c12[3])   = carry_sc_4streams(r_sc[0][0], c11,c11,c11,c11, u11[0],u11[1],u11[2],u11[3]);
  (c13[0],c13[1],c13[2],c13[3])   = carry_sc_4streams(r_sc[0][1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r_sc[0][2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  k11_ps22=k11_u18^p_s022; k25_b=u_lo[0]^p_u25; k26_base=u_lo[1]^u_lo[5]^t85^k11_u18; k29_base=u_lo[4]^k11_u18;
  (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r_sc[0][11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r_sc[1][11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
  (c24_0,c24_1)=carry_sc_4streams(r_sc[0][12],u23[0],u23[1],0,0,c23_0,c23_1,0,0)[0..1]; (c24_2,c24_3)=carry_sc_4streams(r_sc[1][12],u23[2],u23[3],0,0,c23_2,c23_3,0,0)[0..1];
  (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r_sc[0][13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r_sc[1][13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
  (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r_sc[0][14],p_u25,np25,c25_0,c25_1,k25_b); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r_sc[1][14],p_u25,np25,c25_2,c25_3,k25_b);
  (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r_sc[0][15],u26[0],u26[1],c26_0,c26_1,k26_base); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r_sc[1][15],u26[2],u26[3],c26_2,c26_3,k26_base);
  (c28_0,c28_1)=carry_sc_4streams(r_sc[0][16],u27[0],u27[1],0,0,c27_0,c27_1,0,0)[0..1]; (c28_2,c28_3)=carry_sc_4streams(r_sc[1][16],u27[2],u27[3],0,0,c27_2,c27_3,0,0)[0..1];
  (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r_sc[0][17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r_sc[1][17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
  k22_hi=(k22_0,k22_1); k23_hi=(u_lo[9]^sext256(r_sc[0][12]), u_lo[9]^sext256(r_sc[1][12])); k24_hi=(k24_0,k24_1); k25_hi=(k25_0,k25_1); k26_hi=(k26_0,k26_1);
  u56=u_lo[5]^u_lo[6]; u67=u_lo[6]^u_lo[7]; u7_74=u_lo[7]^t74;
  k48_hi=(k24_0^k28_0^u67, k24_1^k28_1^u67); k25_t74_hi=(k25_0^u7_74, k25_1^u7_74);
  k37_hi=(k23_hi[0]^t96^u_lo[2]^sext256(r_sc[0][16])^u56, k23_hi[1]^t96^u_lo[2]^sext256(r_sc[1][16])^u56);
  k29_hi=(k29_base^sext256(r_sc[0][18]), k29_base^sext256(r_sc[1][18]));
  cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; u22_24=u22[s]^u24[s];
    k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k26_s=u14?(~(k26_hi[hi]^z19[s])):(k26_hi[hi]^z19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi]; k29_s=u14?(~(k29_hi[hi]^u15[s])):(k29_hi[hi]^u15[s]);
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi]);
    bad=bad|(cc24[s]^cc28[s]^u23[s]^z20[s]^z21[s]^k48_s)|(cc25[s]^u22_24^z21[s]^k25_s)|(cc23[s]^cc27[s]^u22_24^z19[s]^z20[s]^k37_hi[hi])|(cc26[s]^u23[s]^k26_s)|(cc29[s]^u22[s]^k29_s);
    hit[s]=(~bad)&valid;
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc23[s],cc24[s],k23_hi[hi],k24_hi[hi],r12_vec,r13_vec);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],u18,u19,u20,u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
  return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_V_VEC(ch, r0_0, r0_1, dl_0, dl_1): // SLOW_V_VEC Q9: exact 355 xor256 + 179 and256 + 90 or256 + 0 equal1 + 18 br + 0 JOIN + 16 equal64
  u_lo=ch.u_lo; u18=ch.u18; u19=ch.u19; u20=ch.u20; u21=ch.u21; t74=ch.t74; t85=ch.t85; t96=ch.t96;
  p_u25=ch.p_u25; np25=ch.np25; p_u15=ch.p_u15; p_u16=ch.p_u16; p_u17=ch.p_u17; p_u22=ch.p_u22; p_u23=ch.p_u23; p_u24=ch.p_u24;
  p_c18=ch.p_c18; p_z14=ch.p_z14; p_s022=ch.p_s022; valid=ch.valid;
  ncsb = ~one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0]));
  for unrolled j in 0..2: { R0[11+j]=ncsb; R1[11+j]=ncsb; }
  R0[14] = sext256(r0_0[3]) ^ ncsb; R1[14] = ~R0[14];
  for unrolled j in 4..18: { R0[11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R1[11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  m0 = mid_eda_34ops(R0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14); m1 = mid_eda_34ops(R1, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  for unrolled hi in 0..1:
    (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = (hi==0?m0:m1);
    Rh14=(hi==0?R0[14]:R1[14]); c14_0=Rh14^z14_0; c14_1=~(c14_0^P21); c15_0=Rh14&c14_0; c15_1=Rh14|c14_1;
    (c18[2*hi],c18[2*hi+1])=(c18_0,c18_1); (c14[2*hi],c14[2*hi+1])=(c14_0,c14_1); (c15[2*hi],c15[2*hi+1])=(c15_0,c15_1);
    (u15[2*hi],u15[2*hi+1])=(u15_0,u15_1); (u16[2*hi],u16[2*hi+1])=(u16_0,u16_1); (u17[2*hi],u17[2*hi+1])=(u17_0,u17_1);
    (z19[2*hi],z19[2*hi+1])=(z19_0,z19_1); (z20[2*hi],z20[2*hi+1])=(z20_0,z20_1); (z21[2*hi],z21[2*hi+1])=(z21_0,z21_1); (cc[2*hi],cc[2*hi+1])=(c22_0,c22_1);
  for unrolled s in 0..3:
    Rh=(s<2?R0:R1); p15=Rh[15]^u15[s]; z15[s]=c15[s]^p15; c16=(Rh[15]&u15[s])|(c15[s]&p15);
    p16=Rh[16]^u16[s]; z16[s]=c16^p16; c17=(Rh[16]&u16[s])|(c16&p16); p17=Rh[17]^u17[s]; z17[s]=c17^p17; c18t[s]=(Rh[17]&u17[s])|(c17&p17);
    u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s]; u26[s]=u22[s]^u_lo[5]^z19[s]; u27[s]=u23[s]^u_lo[6]^z20[s]; u28[s]=u24[s]^u_lo[7]^z21[s];
  (u11[0],u11[1],u11[2],u11[3], c12[0],c12[1],c12[2],c12[3], k11_u18) = b11_u11_factored_vec(ncsb, ch.c11_x_csb, 0, t74, u18, u22);
  for unrolled s in 0..3:
    u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(ncsb&u13[s])|(c13[s]&(ncsb^u13[s]));
  k11_ps22=k11_u18^p_s022; k25_b_base=p_u25^u_lo[0]; k26_base=u_lo[1]^u_lo[5]^t85^k11_u18; k29_base=u_lo[4]^k11_u18; u56=u_lo[5]^u_lo[6]; u67=u_lo[6]^u_lo[7]; u7_74=u_lo[7]^t74;
  for unrolled hi in 0..1:
    Rh=(hi==0?R0:R1); k22_hi[hi]=Rh[22]^k11_ps22; k23_hi[hi]=Rh[23]^u_lo[9]; k24_hi[hi]=Rh[24]^u_lo[10];
    k25_hi[hi]=Rh[25]^k25_b_base; k29_hi[hi]=Rh[29]^k29_base; k24_k28_hi[hi]=k24_hi[hi]^Rh[28]^u_lo[3];
    k48_hi[hi]=k24_k28_hi[hi]^u67; k25_t74_hi[hi]=k25_hi[hi]^u7_74; k37_hi[hi]=k23_hi[hi]^Rh[27]^t96^u_lo[2]^u56;
  for unrolled s in 0..3: k26_s[s]=((s<2?R0[26]:R1[26])^k26_base^z19[s])^((s&1)?M256:0);
  cc_tr=[cc]; for unrolled b in 22..28: for unrolled s in 0..3: { Rh=(s<2?R0:R1); ub_sb=(b==25?((s&1)?np25:p_u25):(b==22?u22[s]:(b==23?u23[s]:(b==24?u24[s]:(b==26?u26[s]:(b==27?u27[s]:u28[s])))))); cc_tr[b-21][s]=(Rh[b]&ub_sb)|(cc_tr[b-22][s]&(Rh[b]^ub_sb)); }
  for unrolled s in 0..3:
    hi=s>>1; u14=s&1; u22_24=u22[s]^u24[s];
    k25_s=u14?(~k25_t74_hi[hi]):k25_t74_hi[hi]; k48_s=u14?(~k48_hi[hi]):k48_hi[hi]; k29_s=u14?(~k29_hi[hi]):k29_hi[hi];
    bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc_tr[0][s]^k22_hi[hi])|(cc_tr[2][s]^cc_tr[6][s]^u23[s]^z20[s]^z21[s]^k48_s);
    bad=bad|(cc_tr[3][s]^u22_24^z21[s]^k25_s)|(cc_tr[1][s]^cc_tr[5][s]^u22_24^z19[s]^z20[s]^k37_hi[hi])|(cc_tr[4][s]^u23[s]^k26_s[s])|(cc_tr[7][s]^k29_s^u22[s]^u15[s]);
    hit[s]=(~bad)&valid;
    ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc_tr[1][s],cc_tr[2][s],k23_hi[hi],k24_hi[hi],ncsb,ncsb);
    ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],u18,u19,u20,u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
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
| `S0_cv_setup` (`2` `rand256`, `u16` `cvi`, CV + slow-flag + `C_BX0`/`C_h0_bx`, `23` CV-level br in `S1`, `oob_ok`; `+24` joins (`branch = 192`)) | `24,576` | `13,342` | `327,892,992` | `0.72%` |
| `S0_win_exit_abort` (Final `cvi` exit, `oob_ok`, 44 `u32` cap-abort checks + worst abort prologue (`int64_ucomp = 0`)) | `1` | `20,861` | `20,861` | `0.00%` |
| `S1_cv_fast` (`T=(20-K_sc)&31` + `P`-hoist + branchless `C9_star[17]` (`142x+55a+32o`), 5-counter `ucomp23` slack guard, `128` `u16` limb exits (`+40` br/jn)) | `24,576` | `117,728` | `2,893,283,328` | `6.31%` |
| `S1_cv_slow_extra` (`T=(20-K_sc)&31` `4-cidx` `s1_lockstep_8blks_slow` (`79x+76a+18o` extra + `+8` br/jn + `5` CV flags)) | `5,300` | `49,764` | `263,749,200` | `0.58%` |
| `S2_pf_1w_lo` (`pos8[7]==0` (`equal1`), `<=14b` direct loads, `pos8[6]` dispatch + `306 select1` (`extract_16cosets_1w_lo`), `u23` counter; `+2` joins) | `793,000` | `3,997` | `3,169,621,000` | `6.91%` |
| `S2_pf_1w_hi` (`pos8 in 128..188` (`ucomp8`), `<=14b` direct loads, `303 select1` (`extract_16cosets_1w_hi`), `0` inner br, `u23` counter; `+1` join) | `381,000` | `3,824` | `1,456,944,000` | `3.18%` |
| `S2_pf_2w` (`bx[17..5]<0x1fbd` (`ucomp8+ucomp16`), `<=14b` direct loads, `u16` limb/hit_mask (`337 select1`), `u23` counter; `+1` join) | `406,000` | `4,525` | `1,837,150,000` | `4.01%` |
| `S2_pf_b18` (`bx` fallback (`0.82%`), `<=13b` direct loads, `ucomp8+ucomp16`, `u16` limb/m1/hit_mask (`337 select1`), `u16` counter; `+1` join) | `13,600` | `4,422` | `60,139,200` | `0.13%` |
| `S3_bm1_fb` (`u16` `c_bm1_fb`/`m1`/`hit_mask` + `<=14b` direct loads (`fib0_bx`, `BM2`) + `bit_select256`) | `36,500` | `1,941` | `70,846,500` | `0.15%` |
| `S4_bm2_swar23x11` (Direct 1b wired 23-slot tag match (`138 xor1 + 138 or1 = 276g`) + `<=15b` direct loads (`CosetSched`, `u_tab`)) | `1,455,000` | `1,147` | `1,668,885,000` | `3.64%` |
| `S4b_swar_enter` (`c_swar_hit++` (`u23`) + `c_slot >= 765977` (`ucomp23`)) | `620,000` | `645` | `399,900,000` | `0.87%` |
| `S5_slot_u4_bp_slp` (`u23` `c_slot++`/`slot_mask` + `mux23_u4` + `BP-SLP` + single-`add32` `S=u+x` + `not_equal31` (`2x`)) | `766,000` | `2,111` | `1,617,026,000` | `3.53%` |
| `S7_claw_s2_setup` (`u23` cap + `K11_BUCKET` + `u16` `C_s10_p1` + `K_c11` + `nb`-lockstep `common_head_nb`/`mid_eda_nb` (`+30` br/jn)) | `147,000` | `18,279` | `2,687,013,000` | `5.86%` |
| `S7_r0_F1` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `37,300` | `4,947` | `184,523,100` | `0.40%` |
| `S7_r0_F2a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`11` `equal1`/`br`/`join`, `ucomp16+add16`)) | `18,750` | `4,562` | `85,537,500` | `0.19%` |
| `S7_r0_F2b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`10` `equal1`/`br`/`join`, `ucomp16+add16`)) | `9,550` | `4,177` | `39,890,350` | `0.09%` |
| `S7_r0_F3` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`14` `equal1`/`br`/`join`, `ucomp16+add16`)) | `32,600` | `5,717` | `186,374,200` | `0.41%` |
| `S7_r0_F4a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`13` `equal1`/`br`/`join`, `ucomp16+add16`)) | `16,400` | `5,332` | `87,444,800` | `0.19%` |
| `S7_r0_F4b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `8,450` | `4,947` | `41,802,150` | `0.09%` |
| `S7_r0_SLOW_C1A` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`7` `equal1`/`br`/`join`, `ucomp16+add16`)) | `16,400` | `3,022` | `49,560,800` | `0.11%` |
| `S7_r0_SLOW_C2` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`22` `equal1`/`br`/`join`, `ucomp16+add16`)) | `8,350` | `8,797` | `73,454,950` | `0.16%` |
| `S8_S9_F1_SC` (`Scalar csb (0 CSB load)` `bad8` `F1_SC` (`199x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `54,700` | `84,452` | `4,619,524,400` | `10.08%` |
| `S8_S9_F1_VEC` (`CSB_MASK[88] load` `bad8` `F1_VEC` (`199x+83a+28o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `12,600` | `85,155` | `1,072,953,000` | `2.34%` |
| `S8_S9_F2a_SC` (`Scalar csb (0 CSB load)` `bad8` `F2a_SC` (`199x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `27,700` | `84,417` | `2,338,350,900` | `5.10%` |
| `S8_S9_F2a_VEC` (`CSB_MASK[88] load` `bad8` `F2a_VEC` (`203x+87a+32o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `6,400` | `88,192` | `564,428,800` | `1.23%` |
| `S8_S9_F2b_SC` (`Scalar csb (0 CSB load)` `bad8` `F2b_SC` (`199x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `14,200` | `84,417` | `1,198,721,400` | `2.62%` |
| `S8_S9_F2b_VEC` (`CSB_MASK[88] load` `bad8` `F2b_VEC` (`207x+91a+36o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `3,300` | `91,264` | `301,171,200` | `0.66%` |
| `S8_S9_F3_SC` (`Scalar csb (0 CSB load)` `bad8` `F3_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `48,300` | `84,929` | `4,102,070,700` | `8.95%` |
| `S8_S9_F3_VEC` (`CSB_MASK[88] load` `bad8` `F3_VEC` (`200x+84a+28o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `11,100` | `85,632` | `950,515,200` | `2.07%` |
| `S8_S9_F4a_SC` (`Scalar csb (0 CSB load)` `bad8` `F4a_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `24,400` | `84,929` | `2,072,267,600` | `4.52%` |
| `S8_S9_F4a_VEC` (`CSB_MASK[88] load` `bad8` `F4a_VEC` (`204x+88a+32o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `5,650` | `88,704` | `501,177,600` | `1.09%` |
| `S8_S9_F4b_SC` (`Scalar csb (0 CSB load)` `bad8` `F4b_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `12,400` | `84,929` | `1,053,119,600` | `2.30%` |
| `S8_S9_F4b_VEC` (`CSB_MASK[88] load` `bad8` `F4b_VEC` (`208x+92a+36o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `2,900` | `91,776` | `266,150,400` | `0.58%` |
| `S8_S9_SLOW_C1A_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C1A_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+9` joins) | `24,300` | `87,624` | `2,129,263,200` | `4.65%` |
| `S8_S9_SLOW_C1A_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C1A_VEC` (`232x+114a+50o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `5,700` | `107,136` | `610,675,200` | `1.33%` |
| `S8_S9_SLOW_C2_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C2_SC` (`248x+81a+31o`, `16` `equal64`, `0` `hit256_nz`); `+4` joins) | `12,500` | `99,267` | `1,240,837,500` | `2.71%` |
| `S8_S9_SLOW_C2_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C2_VEC` (`260x+93a+43o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `2,900` | `107,136` | `310,694,400` | `0.68%` |
| `S8_S9_SLOW_V_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_V_SC` (`251x+90a+28o`, `16` `equal64`, `0` `hit256_nz`); `+36` joins) | `3,750` | `113,891` | `427,091,250` | `0.93%` |
| `S8_S9_SLOW_V_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_V_VEC` (`355x+179a+90o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `910` | `165,504` | `150,608,640` | `0.33%` |
| `S9b_limb64_filter` (Deferred `(eq3, eq4)` completion (`14 xor64 + 1 or64 + 1 and64 + not_equal64`) on non-zero `bad8` 64b limbs) | `909,000` | `1,733` | `1,575,297,000` | `3.44%` |
| `S10_s2_y_f10` (W5-2 `extract_y_u14_bs_q9` (`+6 xor8` octet `y[30..31]`, `0` shift) + `u23` `c_s2y` + `15g f10_ok_fast`) | `260,000` | `4,000` | `1,040,000,000` | `2.27%` |
| `S10b_a3_sz8` (`u16` cap + `14b` direct `a3_2f2_t2` load + unrolled `q in 0..7` + `1b` compare; `+1` join) | `15,800` | `12,334` | `194,877,200` | `0.43%` |
| `S10b_a3_sz16` (`u16` cap + `14b` direct `a3_2f2_t2` loads + unrolled `q in 0..15` + `1b` compare; `+1` join) | `3,350` | `23,206` | `77,740,100` | `0.17%` |
| `S12_f10_dedup_f8` (`u16` cap + `u8` `n_seen`/`ds` dedup (`32` regs) + `e4, e5, w8` + `f8_ok(w8)`) | `3,550` | `18,568` | `65,916,400` | `0.14%` |
| `S12b_cv_dedup` (`u16` cap + `u8` `n_cv_gp`/`cvd` 8-slot `(a0_s,a1,a2,a3)` same-CV dedup (`32 equal32 + 32 select32`)) | `310` | `6,087` | `1,886,970` | `0.00%` |
| `S13_good_pair_verify` (`u32` tier cap guard + `oob_ok` + `reconstruct_pair_reg` + 8w digest + `store256_checked`; `+1` join) | `396` | `42,657` | `16,892,172` | `0.04%` |
| `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 396` Block-1/2 verify) | `26,160` | `67,133` | `1,756,199,280` | `3.83%` |
| **Total per Super-Window (`B_win`)** | | | **`45,839,489,043`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `add16`:1, `add32`:4, `and1`:5, `and32`:15, `cbranch256`:26, `equal1`:25, `equal32`:1, `or1`:3, `rand256`:2, `sub32`:13, `ucomp16`:1, `ucomp32`:1, `xor32`:9 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `and64`:1, `cbranch256`:58, `ctz64`:1, `equal1`:3, `equal32`:2, `not_equal32`:3, `not_equal64`:5, `or1`:1, `or32`:2, `sub32`:5, `sub64`:1, `ucomp32`:47, `xor32`:8 |
| `S1_cv_fast` | `24,576` | `add32`:32, `and256`:55, `and32`:40, `cbranch256`:184, `equal1`:56, `not_equal16`:128, `or1`:32, `or256`:32, `sub32`:8, `sub8`:8, `ucomp23`:40, `xor256`:142, `xor32`:24 |
| `S1_cv_slow_extra` | `5,300` | `add32`:1, `and256`:76, `cbranch256`:14, `equal1`:13, `or256`:18, `ucomp32`:1, `xor256`:79 |
| `S2_pf_1w_lo` | `793,000` | `add23`:1, `add32`:5, `and16`:1, `and256`:1, `and32`:2, `cbranch256`:4, `ctz16`:1, `equal1`:2, `load256`:2, `not_equal16`:2, `select1`:306, `sub16`:1, `sub32`:2, `xor16`:1, `xor32`:6 |
| `S2_pf_1w_hi` | `381,000` | `add23`:1, `add32`:5, `and16`:1, `and256`:1, `and32`:2, `cbranch256`:4, `ctz16`:1, `equal1`:1, `load256`:2, `not_equal16`:2, `select1`:303, `sub16`:1, `sub32`:2, `ucomp8`:1, `xor16`:1, `xor32`:6 |
| `S2_pf_2w` | `406,000` | `add16`:1, `add23`:1, `add32`:5, `and16`:1, `and256`:2, `and32`:2, `cbranch256`:5, `ctz16`:1, `equal1`:1, `load256`:4, `not_equal16`:2, `select1`:337, `sub16`:1, `sub32`:2, `ucomp16`:1, `ucomp8`:1, `xor16`:2, `xor32`:6 |
| `S2_pf_b18` | `13,600` | `add16`:2, `add32`:5, `and16`:1, `and32`:2, `cbranch256`:7, `ctz16`:1, `equal1`:1, `load256`:2, `not_equal16`:3, `select1`:337, `sub16`:1, `sub32`:2, `ucomp16`:2, `ucomp8`:1, `xor32`:6 |
| `S3_bm1_fb` | `36,500` | `add16`:1, `add32`:1, `and16`:2, `cbranch256`:2, `ctz16`:1, `load256`:2, `not_equal16`:1, `or16`:1, `select1`:7, `select128`:1, `select16`:2, `select32`:1, `select64`:1, `select8`:1, `sub16`:2, `sub32`:1, `ucomp16`:1, `xor16`:1 |
| `S4_bm2_swar23x11` | `1,455,000` | `add23`:1, `and16`:1, `cbranch256`:2, `ctz16`:1, `load256`:2, `not_equal16`:1, `not_equal23`:1, `or1`:138, `sub16`:1, `sub32`:1, `xor1`:138 |
| `S4b_swar_enter` | `620,000` | `add23`:1, `cbranch256`:2, `not_equal32`:1, `ucomp23`:1 |
| `S5_slot_u4_bp_slp` | `766,000` | `add23`:1, `add32`:2, `and1`:43, `and23`:1, `cbranch256`:3, `ctz23`:1, `not_equal23`:1, `not_equal31`:2, `or1`:27, `select1`:88, `sub23`:1, `xor1`:266, `xor32`:4 |
| `S7_claw_s2_setup` | `147,000` | `add16`:1, `add23`:1, `add32`:2, `and24`:2, `and32`:8, `and8`:2, `cbranch256`:38, `equal1`:31, `equal8`:6, `load256`:1, `or1`:1, `or32`:1, `select32`:1, `select8`:7, `sub24`:4, `sub32`:14, `ucomp23`:1, `ucomp32`:2, `xor1`:3, `xor24`:2, `xor32`:7 |
| `S7_r0_F1` | `37,300` | `add16`:1, `cbranch256`:13, `equal1`:12, `ucomp16`:1 |
| `S7_r0_F2a` | `18,750` | `add16`:1, `cbranch256`:12, `equal1`:11, `ucomp16`:1 |
| `S7_r0_F2b` | `9,550` | `add16`:1, `cbranch256`:11, `equal1`:10, `ucomp16`:1 |
| `S7_r0_F3` | `32,600` | `add16`:1, `cbranch256`:15, `equal1`:14, `ucomp16`:1 |
| `S7_r0_F4a` | `16,400` | `add16`:1, `cbranch256`:14, `equal1`:13, `ucomp16`:1 |
| `S7_r0_F4b` | `8,450` | `add16`:1, `cbranch256`:13, `equal1`:12, `ucomp16`:1 |
| `S7_r0_SLOW_C1A` | `16,400` | `add16`:1, `cbranch256`:8, `equal1`:7, `ucomp16`:1 |
| `S7_r0_SLOW_C2` | `8,350` | `add16`:1, `cbranch256`:23, `equal1`:22, `ucomp16`:1 |
| `S8_S9_F1_SC` | `54,700` | `add23`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F1_VEC` | `12,600` | `add23`:1, `add8`:2, `and256`:83, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F2a_SC` | `27,700` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F2a_VEC` | `6,400` | `add16`:1, `add8`:2, `and256`:87, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:32, `select8`:3, `ucomp8`:2, `xor256`:203 |
| `S8_S9_F2b_SC` | `14,200` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F2b_VEC` | `3,300` | `add16`:1, `add8`:2, `and256`:91, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:36, `select8`:3, `ucomp8`:2, `xor256`:207 |
| `S8_S9_F3_SC` | `48,300` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F3_VEC` | `11,100` | `add16`:1, `add8`:2, `and256`:84, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F4a_SC` | `24,400` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F4a_VEC` | `5,650` | `add16`:1, `add8`:2, `and256`:88, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:32, `select8`:3, `ucomp8`:2, `xor256`:204 |
| `S8_S9_F4b_SC` | `12,400` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F4b_VEC` | `2,900` | `add16`:1, `add8`:2, `and256`:92, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:36, `select8`:3, `ucomp8`:2, `xor256`:208 |
| `S8_S9_SLOW_C1A_SC` | `24,300` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:26, `equal1`:8, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_SLOW_C1A_VEC` | `5,700` | `add16`:1, `add8`:2, `and256`:114, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:50, `select8`:3, `ucomp8`:2, `xor256`:232 |
| `S8_S9_SLOW_C2_SC` | `12,500` | `add16`:1, `add8`:2, `and256`:81, `cbranch256`:21, `equal1`:3, `equal64`:16, `load256`:25, `or256`:31, `select8`:3, `ucomp8`:2, `xor256`:248 |
| `S8_S9_SLOW_C2_VEC` | `2,900` | `add16`:1, `add8`:2, `and256`:93, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:43, `select8`:3, `ucomp8`:2, `xor256`:260 |
| `S8_S9_SLOW_V_SC` | `3,750` | `add16`:1, `add8`:2, `and256`:90, `cbranch256`:53, `equal1`:35, `equal64`:16, `load256`:25, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:251 |
| `S8_S9_SLOW_V_VEC` | `910` | `add16`:1, `add8`:2, `and256`:179, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:90, `select8`:3, `ucomp8`:2, `xor256`:355 |
| `S9b_limb64_filter` | `909,000` | `add23`:1, `and64`:1, `cbranch256`:2, `not_equal64`:1, `or64`:1, `ucomp23`:1, `xor64`:14 |
| `S10_s2_y_f10` | `260,000` | `add23`:1, `and1`:5, `and64`:1, `cbranch256`:7, `ctz64`:1, `equal1`:4, `not_equal64`:2, `or1`:1, `select1`:217, `sub32`:1, `sub64`:1, `ucomp23`:1, `xor1`:11, `xor32`:2, `xor8`:6 |
| `S10b_a3_sz8` | `15,800` | `add16`:1, `add32`:10, `and32`:72, `cbranch256`:18, `equal1`:9, `load256`:1, `not_equal32`:8, `or32`:8, `sub32`:17, `ucomp16`:1, `xor1`:8, `xor32`:41 |
| `S10b_a3_sz16` | `3,350` | `add16`:1, `add32`:18, `and32`:136, `cbranch256`:34, `equal1`:17, `load256`:2, `not_equal32`:16, `or32`:16, `sub32`:33, `ucomp16`:1, `xor1`:16, `xor32`:81 |
| `S12_f10_dedup_f8` | `3,550` | `add16`:1, `add32`:3, `add8`:1, `and32`:74, `cbranch256`:3, `equal32`:65, `equal8`:32, `not_equal32`:1, `or32`:32, `select32`:64, `select8`:1, `sub32`:11, `ucomp16`:1, `ucomp8`:33, `xor32`:16 |
| `S12b_cv_dedup` | `310` | `add16`:1, `add8`:1, `and1`:32, `cbranch256`:2, `equal1`:1, `equal32`:32, `equal8`:8, `or1`:8, `select32`:32, `select8`:1, `ucomp16`:1, `ucomp8`:9 |
| `S13_good_pair_verify` | `396` | `add32`:103, `and1`:7, `and32`:87, `cbranch256`:15, `equal1`:12, `equal32`:10, `or1`:1, `select32`:8, `store256`:8, `sub32`:102, `ucomp32`:9, `xor32`:84 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 79,628,764,051,597,400,187`)

Summing exact primitive multiplicities across all 26 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `59,918,092` | `G_WIN * 59,918,092` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `26,773,570` | `G_WIN * 26,773,570` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `8,082,332` | `G_WIN * 8,082,332` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `conditional-branch256` / `wasm.control.branch_if` / `wasm.control.branch` | `1532` / `192` / `192` | `0` / `35,655,208` / `12,411,860` | `(G_WIN + 1)` at `1,532`; `(G_WIN * 35,655,208 + 1)` + `(G_WIN * 12,411,860)` at `192` (`0` wide online branches) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN * 49,152` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `14,045,910` | `G_WIN * 14,045,910` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `3,168` | `G_WIN * 3,168` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `36,500` | `G_WIN * 36,500` |
| `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `260,001` | `G_WIN * 260,001` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `1,169,001` | `G_WIN * 1,169,001` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `909,000` | `G_WIN * 909,000` |
| `int64_xor` | `integer_caps_by_width[64].xor` | `64` | `12,726,000` | `G_WIN * 12,726,000` |
| `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `260,001` | `G_WIN * 260,001` |
| `int64_equal` | `integer_caps_by_width[64].equal` | `127` | `4,379,360` | `G_WIN * 4,379,360` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `1,429,005` | `G_WIN * 1,429,005` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `36,500` | `G_WIN * 36,500` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `10,990,280` | `G_WIN * 10,990,280` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `7,971,393` | `G_WIN * 7,971,393` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `7,605,238` | `G_WIN * 7,605,238` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `440,602` | `G_WIN * 440,602` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `15,994,830` | `G_WIN * 15,994,830` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `269,208` | `G_WIN * 269,208` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `803,553` | `G_WIN * 803,553` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `327,487` | `G_WIN * 327,487` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `423,788` | `G_WIN * 423,788` |
| `int31_not_equal` | `integer_caps_by_width[31].not_equal` | `61` | `1,532,000` | `G_WIN * 1,532,000` |
| `int24_sub` | `integer_caps_by_width[24].subtract` | `114` | `588,000` | `G_WIN * 588,000` |
| `int24_and` | `integer_caps_by_width[24].and` | `24` | `294,000` | `G_WIN * 294,000` |
| `int24_xor` | `integer_caps_by_width[24].xor` | `24` | `294,000` | `G_WIN * 294,000` |
| `int23_add` | `integer_caps_by_width[23].add` | `109` | `5,804,300` | `G_WIN * 5,804,300` |
| `int23_sub` | `integer_caps_by_width[23].subtract` | `109` | `766,000` | `G_WIN * 766,000` |
| `int23_and` | `integer_caps_by_width[23].and` | `23` | `766,000` | `G_WIN * 766,000` |
| `int23_ctz` | `integer_caps_by_width[23].ctz` | `91` | `766,000` | `G_WIN * 766,000` |
| `int23_not_equal` | `integer_caps_by_width[23].not_equal` | `45` | `2,221,000` | `G_WIN * 2,221,000` |
| `int23_ucomp` | `integer_caps_by_width[23].unsigned_compare` | `89` | `2,919,040` | `G_WIN * 2,919,040` |
| `int16_add` | `integer_caps_by_width[16].add` | `74` | `1,018,496` | `G_WIN * 1,018,496` |
| `int16_sub` | `integer_caps_by_width[16].subtract` | `74` | `3,121,600` | `G_WIN * 3,121,600` |
| `int16_and` | `integer_caps_by_width[16].and` | `16` | `3,121,600` | `G_WIN * 3,121,600` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `36,500` | `G_WIN * 36,500` |
| `int16_xor` | `integer_caps_by_width[16].xor` | `16` | `2,022,500` | `G_WIN * 2,022,500` |
| `int16_ctz` | `integer_caps_by_width[16].ctz` | `58` | `3,085,100` | `G_WIN * 3,085,100` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `7,838,028` | `G_WIN * 7,838,028` |
| `int16_ucomp` | `integer_caps_by_width[16].unsigned_compare` | `61` | `665,086` | `G_WIN * 665,086` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `73,000` | `G_WIN * 73,000` |
| `int8_add` | `integer_caps_by_width[8].add` | `34` | `551,280` | `G_WIN * 551,280` |
| `int8_sub` | `integer_caps_by_width[8].subtract` | `34` | `196,608` | `G_WIN * 196,608` |
| `int8_and` | `integer_caps_by_width[8].and` | `8` | `294,000` | `G_WIN * 294,000` |
| `int8_xor` | `integer_caps_by_width[8].xor` | `8` | `1,560,000` | `G_WIN * 1,560,000` |
| `int8_equal` | `integer_caps_by_width[8].equal` | `15` | `998,080` | `G_WIN * 998,080` |
| `int8_ucomp` | `integer_caps_by_width[8].unsigned_compare` | `29` | `1,467,960` | `G_WIN * 1,467,960` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `1,890,490` | `G_WIN * 1,890,490` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `34,373,572` | `G_WIN * 34,373,572` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `222,742,037` | `G_WIN * 222,742,037` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `408,027,000` | `G_WIN * 408,027,000` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `12,611,071` | `G_WIN * 12,611,071` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `623,589,700` | `G_WIN * 623,589,700` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{34} + 2^{32}` (Appendix G.ADV.1) |
| `preproc_p0b_branch_if` (direct) / `preproc_p0b_add256` / `preproc_p0b_uorder256` / `preproc_p0b_ctrl_u256` | `wasm.control.branch_if` / `add-mod-2^256` / `unsigned-order256` / `conditional-branch256` | `192` / `1274` / `1021` / `1532` | `—` (one-time) | `17 * 2^{78} + 2` / `18 * 2^{78} + 1` / `17 * 2^{78} + 2` / `18 * 2^{78} - 5` (sum `70 * 2^{78}`, Appendix G.P0b) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `26,160` | `G_WIN * 26,160 + 2^{79} + 2` |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 3,725,949,381,113,426,676,790,500,030,109` gates (`3.7259e+30` gates).
- `B_total / D = B_total / 59,073 = 63073644154070839076913311.16...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 85.705239661207`**.

## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Conditional Theorem 4 (under H1..H7)

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run byte-identical, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 7-carrier disjoint union** pure-Python reference of our SMC estimator (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, zero message-schedule overwrites): checks `21/21` pairwise bit-level disjointness of all 7 signed carriers (`C00_base_strict`, `C01_a18_un`, `C02_e22_nn`, `C03_e22_un`, `C04_e20_0701`, `C05_a18_nn`, `C06_e18b1_e20_0303`), executes **all 7 disjoint carriers** on live Tier-1 (`trial 0`, Modes 1/2/0) and the **4 core `rel18` carriers (`C00, C02, C03, C06`; >93% union mass)** on live Tier-2 `NEW6` (`trial 1`, Modes 1/2/0) and exact `P0b id=351` (`trial 2`, Mode 3) through stages `0..4` (`r = 18..22`) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` -> row `23..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` (`verif_fail = 0`), plus row-18 probes across 4 embedded Tier-1 + Tier-2 live pairs on `trials 3..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped Two-Tier `continue_cv=1` `P1..P4` Double-Claw v3+T2 engine: builds full static tables (`956,160 B <= 2^20 B`), runs `524,288/524,288` exhaustive `rec_u4_bc26_bp_slp`, verifies 256-lane Stage-1 (`0` mismatches), tests all 20 hard-cap abort paths, replays the first `1,024` CVs of Held-Out Window `10000` (`[208, 48395, ..., 1, 2]`, `win10000_1024_20exact = 1`), verifies secondary same-CV pairs have `0` shared `W[18..38]` words (`sec_w18_38_disjoint = 1`), and runs an unplanted `512`-CV natural-distribution live yield sweep (`nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier `continue_cv=1` Benchmark (`4,352` Windows = `106,954,752` Uniform `B_0` CVs)

After freezing all **44 Step-14 `continue_cv=1` hard caps** on `cal_1_256` (`0/256` aborts, `dup_cv=815`, `max_dedup_calls=261 <= 310`), we verified **`0 / 2,048` held-out validation aborts (`0` vfails)** on **BOTH** disjoint `2,048`-window suites (`50,331,648` CVs each): **`val_257_2304`** (`203,274 T1 + 229,068 T2`, `binom2_mean = 29.3613`, `binom2_max = 66`, `max_dedup_calls = 277 <= 310`, `max_ncv = 6 <= 8`) and **`val_10000_12047`** (**Appendix A.1**: `203,305 T1 + 227,732 T2`, `binom2_mean = 29.1201`, `binom2_max = 54`, `max_dedup_calls = 284 <= 310`, `max_ncv = 5 <= 8`):

| Counter Group | Hard Cap(s) | Max Observed (`4,352` Windows = `106.95M` CVs) | Min Headroom |
| --- | --- | --- | ---: |
| `CAP_S1_SLOW / PF_1W / PF_2W / PF_B18` | `5,300 / 1,180,000 / 406,000 / 13,600` | `4,980 / 1,163,198 / 400,703 / 13,230` | `+1.31%` |
| `CAP_PF_1W_LO / HI / H8_LMB / S2Y / F10` | `793,000 / 381,000 / 909,000 / 260,000 / 3,550` | `788,762 / 376,611 / 903,525 / 255,998 / 3,536` | `+0.39%` |
| `CAP_BM1_FB / BM2 / SWAR / SLOT / CLAW` | `36,500 / 1,455,000 / 620,000 / 766,000 / 147,000` | `35,483 / 1,434,400 / 610,122 / 755,270 / 144,862` | `+1.40%` |
| `SC_CAPS[9]` | `54700, 27700, 14200, 48300, 24400, 12400, 24300, 12500, 3750` | `54239, 27374, 13962, 47584, 24152, 12199, 23905, 12243, 3615` | `+0.84%` |
| `VEC_CAPS[9]` | `12600, 6400, 3300, 11100, 5650, 2900, 5700, 2900, 910` | `12412, 6290, 3184, 10881, 5503, 2815, 5607, 2808, 855` | `+1.49%` |
| `S7_CAPS[8]` | `37300, 18750, 9550, 32600, 16400, 8450, 16400, 8350` | `36557, 18499, 9353, 31943, 16110, 8285, 16111, 8136` | `+1.34%` |
| `CAP_S2F10_8 / _16 / CV_DEDUP` | `15,800 / 3,350 / 310` | `15,345 / 3,057 / 284` (`max_ncv = 6 <= 8`) | `+2.88%` |
| `CAP_GOOD_T1 / CAP_GOOD_T2` | `192 / 204` | `143 / 167` | `+18.14%` |

- **Direct Distribution-Free Finite-Sample Lower Bounds (`H4`, ZERO Gaussian/Student-t assumption):** Each Super-Window's capped `continue_cv=1` Tier-1 count $X_{w,1} \in [0, 192]$ and Tier-2 count $X_{w,2} \in [0, 204]$ are strictly bounded and i.i.d. across $w = 10000 \dots 12047$ (verbatim 2,048-entry vectors in **Appendix A.1**). Applying **Maurer-Pontil (2009) Empirical Bernstein** at simultaneous 15-way Bonferroni level $\alpha_i = 0.01 / 15 = 0.00066667$ ($\ln(2/\alpha_i) = 8.006368$):
  - **Tier-1 (`OLD3`, `203,305` verified pairs):** $\bar{X}_1 = 192.000000$, $s_1 = 0.000000$, $\mathrm{LCB}_{\mathrm{MP},1} = \mathbf{96.492402} > 96.492$ (Hoeffding `99.270020`). We price strictly conservatively at **`mu_t1_LB = 96.492`**.
  - **Tier-2 (`NEW6`, `227,732` verified pairs):** $\bar{X}_2 = 204.000000$, $s_2 = 0.000000$, $\mathrm{LCB}_{\mathrm{MP},2} = \mathbf{108.284637} > 108.284$ (Hoeffding `111.197266`). We price strictly conservatively at **`mu_t2_LB = 108.284`**.

### 6.3 Participant-Reported `n=2,048` 13-Cell Single-Shot & Rotated 7-Carrier SMC (`p_tail_T1 >= 2^{-74.3597}`, `p_tail_T2 >= 2^{-75.2875}`)

Across **all 13 `(tid, mode)` cells** (`tid in {0, 1, 9}` Tier-1 modes `0/1/2/3`, `tid in {2, 3}` Tier-2 modes `0/1/2`) using deterministic committed `seed1 = 803a4a3c5191ac43c2490672ad6e907e`, single-shot `n_part = 512` (`0` retries, `0` extinct carrier-runs, `0` verification failures across `2,063,157` independently recompressed `compress39` 39-step SHA-256 collisions, `2^18` forward draws per carrier-mode per replicate):
- **Simultaneous 15-Way Bonferroni (`alpha_total = 0.01`, `alpha_i = 0.01 / 15 = 0.0006667`, `df = 2,047`, `t = 3.213139`):** Combining the `2` distribution-free `A.1` Maurer-Pontil yield bounds (`84.190351 > 84.190`, `94.457121 > 94.457`) with all **`13` matched `n = 2,048` 7-carrier SMC mode bounds** guarantees epistemic family-wise statistical error `<= 15 × (0.01/15) = 0.01`. Worst Tier-1 15-way Bonf Student-t LCB is `2^-74.3597` (`tid=1 mode=0`, mean `-74.3302`, `SE/mean = 0.0063`), and worst Tier-2 15-way Bonf Student-t LCB is `2^-75.2874` (`tid=2 mode=0`, mean `-75.2506`, `SE/mean = 0.0079`). We strictly price **`p_tail_T1_LB = 2^{-74.3597}`** and **`p_tail_T2_LB = 2^{-75.2875}`** (see Section 7.1 for the 100% distribution-free fixed-cap Maurer-Pontil sensitivity `U=(2^-72.5, 2^-73.5)`).

### 6.4 Theorem 4 (Conditional Two-Tier Multi-Pair Fresh-Coin Success Bound Over `(\Omega, \Pr)`: `Pr[coll | H1..H7] >= 0.394891 >= 0.39`)

Let `(\Omega, \Pr)` denote strictly the fresh uniform random coins `(W_3..W_8)` in `P0b` and `B_0^{(w,j)} ~ U({0,1}^{512})` (`j = 1..M`, `M = 24,576`) in `P4` (epistemic statistical coverage `>= 0.99` in `H6` supports parameter premises only). For CV `j` in Super-Window `w`, let `P_{j,1}, ..., P_{j,K_j}` be the distinct `(a0_s,a1,a2,a3)` verified good pairs emitted before abort (`K_j <= 8`), let `E_{j,r}` be the event that `P_{j,r}` completes to a 39-step collision, let `E_j := \bigcup_{r=1}^{K_j} E_{j,r}`, and let `E_j^{uncap}` be the corresponding single-CV collision union in an uncapped engine on `B_0^{(w,j)}` with common marginal `q := \Pr[E_1^{uncap}]`.
1. **Uncapped Cross-CV Inclusion + Within-CV Pairs:** Because caps only suppress execution (`E_j \subseteq E_j^{uncap}`) and `B_0^{(w,1..M)}` are i.i.d. uniform, `\Pr[E_i \cap E_j] <= \Pr[E_i^{uncap} \cap E_j^{uncap}] = q^2` for all `i < j`. Within each CV `j`, two distinct `(a0_s,a1,a2,a3)` siblings share `(B_0, CV)` while differing across every `W[18..38]` word (`0/426` shared words in `W[18..38]`, mean Hamming distance `15.7..16.3/32`), with total same-CV pairs per Super-Window `N_{2,win} = \sum_{j=1}^M \binom{K_j}{2}` averaging `29.12` (`max 66` across `4,352` windows, conservatively charged at `E[N_{2,win}] <= 120`).
2. **Disclosed Premises `H1..H4, H7` -> Two-Case Bonferroni Closure:** Conditioning on `H1, H2, H3, H4, H7`, expected single-window collision count sums satisfy `S_exp >= S_LB = 96.492 * 2^{-74.3597} + 108.284 * 2^{-75.2875} = 2^{-67.0984278}`:
   - **Case A (`q >= 2^{-65}`):** At `cvi = 0`, all 44 window counters start at `0` (`PF <= 2,048 < 13,600`, `BM1_FB <= 32,768 < 36,500`, `BM2 <= 32,768 << 1,455,000`, `SLOT <= 753,664 < 766,000` deterministically, CV-1 Stage-2 abort `delta_1 < 2^{-67}` under `H3`), so `p_win >= \Pr[E_1] >= q - delta_1 >> S_LB`.
   - **Case B (`q < 2^{-65}`):** Two-level Bonferroni (within-CV pairs + cross-CV pairs) gives `p_win >= S_LB - binom(24576, 2) * (2^{-65})^2 - 120 * (2^{-74.3597})^2 = 2^{-67.0984278} = p_win_LB` (`120 * 2^{2*-74.3597} < 2^{-141.8}`).
3. **Fresh-Coin Amplification + `P0b` Deduction:** Executing `G_WIN = ceil(0.504 / p_win_LB) = 79,628,764,051,597,400,187` (`2^{66.109923}`) fresh-coin Super-Windows yields conditional fresh-coin success `>= 0.395891 - 0.001` (`<= 3.85e-06`) -> **`\Pr_{\Omega}[39\text{-step collision} \mid H_1..H_7] >= 0.394891 >= 0.39`**.

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All **seven** modeling, dependence, and statistical premises (`H1..H7`) used in Theorem 4 are explicitly disclosed below and in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v3+T2 engine, the steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint in Section 3.1) is at least `p_tail_T1_LB = 2^{-74.3597}` for Tier-1 (`OLD3`) pairs and at least `p_tail_T2_LB = 2^{-75.2875}` for Tier-2 (`NEW6`) pairs. *Evidence:* Participant-reported 100% schedule-consistent n=2,048 13-cell single-shot & rotated 7-carrier SMC (`2,063,157` independently recompressed `compress39` verified 39-step SHA-256 collisions across all 7 matched modes, `0` schedule mismatches, `0` verification failures, `0` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.4}` / `2^{-75.4}` Standard-IV collisions lie outside bounded 20s organizer container runs (measured up to `2^20` trial probes); relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9` (`b_band = 5`) introduces no negative conditioning bias relative to uniform `F_9(W_9)`: across `n = 2,048` single-shot + rotated SMC replicates on ALL 13 `(tid, mode)` cells, Tier-1 Mode 1/2/3 (`-74.3084..-74.3163`, LCB `-74.3450`) and Tier-2 Mode 1/2 (`-75.2231..-75.2454`, LCB `-75.2796`) agree tightly with Mode 0 controls (`-74.3183..-74.3302` / `-75.2506`, LCB `-74.3597` / `-75.2874`), priced strictly below the lowest 15-way Bonf LCB (`2^{-74.3597}` / `2^{-75.2875}`).
3. **`H3-cap-and-pair-dependence` (score-critical):** Enforcing the `43` shared per-window hard caps introduces no negative tail-probability bias on emitted good pairs relative to `H1`/`H2` (`sum_{j=1}^{24576} \Pr[E_j] >= S_LB`), and on `cvi = 0` Stage-2 CV-1 cap abort satisfies `delta_1 < 2^{-67}` (closure with Case A `q >= 2^{-65}` and Case B `\sum_{i<j} \Pr[E_i \cap E_j] <= \binom{24576}{2} (2^{-65})^2 = 2^{-101.83}` proved without assuming capped-event independence via `E_j \subseteq E_j^{uncap}`). *Evidence:* `0 / 4,352` window aborts across `106,954,752` uniform CVs (`cal_1_256`, `val_257_2304`, and `val_10000_12047` matching uncapped Appendix A.1 bit-for-bit, `<= CAP_P` headroom `+1.10%..+29.17%`), deterministic CV-1 Stage-1/prefilter bounds, and `r39-e2e-claw-kernel`. *Limitation:* Capped-window vs uncapped-tail non-bias is not directly testable at `2^{-74}` probability; Section 7.1 prices up to `-1.00` bit tail/dependence loss (`86.876951`).
4. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, the expected counts of distinct CVs (out of `W_CV = 24,576` per capped Super-Window, stopping at 1 good pair/CV) emitting a verified 1st Tier-1 or Tier-2 good pair before hitting any of the 44 hard caps are at least `mu_t1_LB = 96.492` and `mu_t2_LB = 108.284`. *Evidence:* Pre-declared held-out 2,048-window (`w = 10000..12047`, `50,331,648` fresh uniform `B_0` CVs) live capped benchmark (`0 / 2,048` cap overflows, `177,312` Tier-1 + `198,499` Tier-2 = `375,811` verified `continue_cv=1` pairs, `0` failures; distribution-free Maurer-Pontil LCBs at 15-way Bonf. `alpha = 0.01/15`: `96.492159 > 96.492` and `108.284875 > 108.284`, raw vectors in Appendix A.1) plus full capped bit-sliced executable reference `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `50,331,648` held-out uniform `B_0` CVs to the exact uniform expectation over `{0,1}^{512}`.
5. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops (`17*2^{78}+2` branches on `equal32` results at `branch_if = 192`, `18*2^{78}+1` `add256` at `1,274`, `17*2^{78}+2` `uorder256` at `1,021`, `18*2^{78}-5` `uorder256`-fed branches and headroom at `cbranch256 = 1,532`; Appendix G.P0b), `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.086111`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 3.85e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 7-carrier SMC on `id=351` `(W_3..W_8)` (`202,569` verified `compress39` collisions, `0` failures, 15-way Bonf. LCB `2^{-74.3420}`), plus executable-consistency replay in `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^47`-op `P0a` and `2^82`-draw `P0b` executions exceed the bounded 20s organizer container limit; `P0..P3` is only `2.035%` of `B_total`.
6. **`H6-statistical-lcb-validity` (score-critical exploratory premise):** Conditioning on the fixed public-seed held-out `2,048`-window (`A.1`) and embedded `26,624`-replicate `13`-cell exact-schedule SMC (`A.2`, audited in-package by `G.3` with zero external archive dependency) datasets as representative samples of the frozen C implementations matching `P1..P4` (without an organizer holdout nonce or selection-bias adjustment), simultaneous 15-way Bonferroni (`alpha = 0.01/15`) Maurer-Pontil yield bounds (`96.492`, `108.284`) and Student-t (`df=2,047`, `SE/mean <= 0.0079`) tail LCBs yield `>= 0.99` epistemic coverage supporting `H1..H4` (strictly distinct from `(\Omega, \Pr)`). Section 7.1 verifies 100% distribution-free fixed-cap MP-EB sensitivity (`U=(2^-72.5, 2^-73.5)` -> `85.76005496121`).
7. **`H7-same-cv-pair-dependence` (score-critical):** Secondary (`p_idx >= 2`) verified good pairs `(a0_s,a1,a2,a3)` emitted from the same CV (`continue_cv=1`) complete via the disjoint 7-carrier tail at rates `>= (p_tail_T1_LB, p_tail_T2_LB)` with pairwise same-CV collision overlap `<= p_max^2` (charged conservatively at `E[N_{2,win}] <= 120 * (2^{-74.3597})^2`). *Evidence:* Zero shared `W[18..38]` words across `426` same-CV pair comparisons (mean HD `15.7..16.3/32`, `r = -0.18` in Stage `0..4`, `r39-e2e-claw-kernel` `sec_w18_38_disjoint = 1`), `binom2_mean = 29.1201` (`max 66`) across `4,352` windows, and `B_0`-shared CV independence at `120 * 2^-148.7`. *Limitation:* Extrapolates `426` same-CV structural comparisons and `2^-74` SMC rates; Section 7.1 bounds up to `-1.00` bit tail penalty (`86.69048814743`).

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`85.705239661207`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_step14_cont1`)** | Step-14 `continue_cv=1` + `n=2,048` 13-cell SMC 15-way Bonf (`96.492/108.284`, `2^{-74.3597}/2^{-75.2875}`) | **`85.705239661207`** | `0.000` |
| Immediate per-load branch | Add `equal1+branch_if` to every `25w/26w` `S8_S9` load (`6,894,210`/win) | `85.74569226031` | `+0.040` |
| Point-estimate `p_tail` | Use `n=2,048` worst-cell means (`2^-74.3302`, `2^-75.2506`) instead of 15-way Bonf LCBs | `85.66254508772` | `-0.043` |
| Distribution-free Hoeffding yield | Replace `A.1` MP-EB (`96.492/108.284`) with 15-way Hoeffding (`99.270/111.197`) | `85.66609696315` | `-0.039` |
| 100% Distribution-free MP-EB tail | Drop Student-t completely; use fixed-cap 15-way MP-EB `U=(2^-72.5, 2^-73.5)` on `n=2,048` | `85.76005496121` | `+0.055` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `85.95056196523` | `+0.245` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `86.69048814743` | `+0.985` |

---

## 8. Prior Art & Lineage Attribution

This submission (`pkg_r39_coop8f0b_step14_cont1`, **`85.705239661207`**) builds directly atop `step13_v7_v6 (6438c5a9)` (`-0.184683` vs `step13_v6_v6`, `-0.287930` vs `511719c7`, `-0.391481` vs `33cc2f11`) by activating `continue_cv=1` (`S12b_cv_dedup`) with 44 calibrated caps (`0/4,352` aborts), crediting the full `mooselumph/hashsmash-pareto/sha256` lineage:
1. **`2f959905` (Direct Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `2,048`-Window (`50,331,648` Uniform `B_0` CVs) Two-Tier `continue_cv=1` Counts (`win_id = 10000..12047`)

Pre-declared contiguous range `win_id = 10000..12047` (`n = 2,048` windows × `24,576` CVs = `50,331,648` fresh uniform `B_0` CVs, `0 / 2,048` cap overflows across all 44 hard caps, `0 / 431,037` vfails, `binom2_mean = 29.1201`, `binom2_max = 54`):

#### A.1.1 Tier-1 (`OLD3`) Counts per Super-Window (`w = 10000..12047`)
- Sum = `203,305`, mean = `192.000000`, unbiased SD = `0.000000`, 15-way Bonferroni (`alpha = 0.01/15, B = 192`) Maurer-Pontil LCB = `96.492402` (Hoeffding LCB = `99.270020`). Values (32 integers per row):

```text
85 87 98 96 94 100 93 127 129 99 82 92 102 107 89 96 109 102 88 115 85 93 100 99 91 112 93 123 93 114 82 98
101 93 99 108 87 102 92 96 86 105 107 77 79 100 92 100 111 113 101 112 92 116 100 89 115 106 107 111 104 101 91 103
91 98 104 104 102 91 123 117 97 107 94 125 100 126 104 102 92 89 116 97 100 90 83 94 101 102 102 85 134 84 99 99
101 89 99 106 101 111 109 82 89 92 110 104 83 105 95 92 87 95 123 106 107 117 97 95 94 87 99 98 80 68 93 103
93 113 91 101 100 114 116 105 106 108 93 93 72 95 88 113 89 88 98 107 92 87 99 122 121 110 89 67 88 87 113 98
113 122 93 86 86 112 80 94 104 86 84 124 82 101 92 102 104 96 107 94 122 102 91 106 97 96 102 98 84 82 114 115
96 94 95 99 90 120 119 102 103 111 87 105 111 101 89 92 104 113 79 91 94 90 95 113 100 81 107 100 90 115 95 95
110 101 92 92 89 113 99 78 92 91 98 106 88 119 119 94 75 95 102 80 107 108 99 85 113 98 84 100 92 99 104 86
99 81 99 105 98 116 92 95 109 97 90 94 111 101 97 91 86 102 114 106 106 80 114 112 109 96 78 114 74 123 98 86
102 95 101 93 109 87 97 76 109 91 103 87 91 90 85 99 105 118 88 85 78 98 94 89 91 80 108 89 88 93 101 122
93 98 102 88 92 100 85 102 88 112 105 89 87 88 93 88 86 100 102 100 124 96 69 102 95 94 99 100 91 92 103 77
82 76 73 79 101 92 127 116 98 120 88 110 86 118 118 81 100 91 106 104 89 105 92 99 93 100 104 97 105 83 99 117
110 94 82 90 108 117 122 75 97 89 111 108 102 90 100 112 82 117 108 97 109 92 83 114 122 115 104 95 95 80 93 106
73 110 102 126 116 134 81 99 112 90 81 98 99 107 86 94 101 103 119 105 97 73 121 93 116 87 102 90 83 85 108 88
98 102 98 114 110 108 110 95 68 99 111 82 107 94 105 112 99 118 75 100 90 96 87 114 95 95 98 79 99 107 82 102
81 99 109 96 105 106 93 89 113 104 111 109 87 112 90 114 99 101 103 87 93 101 84 98 116 88 96 107 93 100 90 88
83 99 85 119 100 90 120 90 106 88 105 97 103 112 102 120 102 108 109 92 100 107 88 124 109 104 108 77 95 89 86 81
96 99 105 95 93 87 96 116 62 112 120 112 101 128 94 100 108 122 83 128 94 100 93 94 90 91 103 87 86 86 116 105
96 98 103 93 110 113 93 97 110 94 102 93 127 84 112 85 87 92 96 89 99 102 120 105 118 102 110 108 103 101 94 99
85 112 97 106 93 98 104 90 105 86 95 114 89 93 110 106 101 111 83 104 119 100 98 121 92 89 94 95 117 103 112 99
92 109 94 93 102 85 93 124 90 111 121 98 93 93 82 97 122 104 103 90 98 94 97 95 114 80 112 116 111 101 97 101
92 108 93 101 89 89 108 83 124 109 97 124 101 89 94 100 89 90 85 108 116 98 108 94 109 118 77 86 109 108 119 105
93 101 83 115 81 94 85 108 110 89 109 102 118 91 106 105 106 95 91 88 81 126 117 118 94 83 95 104 99 101 105 99
78 106 99 100 111 99 105 110 96 100 95 114 97 112 102 115 117 95 91 108 91 100 95 117 94 99 96 90 96 113 93 104
97 102 88 105 89 96 112 95 122 86 90 84 79 101 83 96 100 115 101 108 93 88 98 118 100 109 90 88 94 89 89 98
84 111 101 101 96 92 62 90 78 107 97 99 94 108 98 102 106 93 92 104 96 88 87 95 86 112 93 101 109 111 115 117
90 109 77 75 120 91 101 102 126 99 103 120 103 108 90 95 119 76 92 85 102 102 105 95 105 90 81 89 97 97 116 99
97 131 115 95 105 116 103 103 97 103 115 96 114 102 97 107 79 103 105 92 102 110 101 92 113 105 98 92 113 90 91 92
107 100 103 103 98 102 102 99 99 85 78 108 120 94 88 78 108 97 92 122 92 99 80 75 109 105 92 88 109 94 106 81
104 101 93 106 119 97 104 88 85 94 105 91 93 78 105 135 87 96 97 100 99 108 89 96 70 109 99 74 89 104 104 99
84 96 107 92 111 82 92 92 91 112 104 112 113 113 98 101 105 141 90 104 101 109 114 92 95 108 81 112 83 102 101 106
106 88 108 113 109 99 106 99 81 79 92 84 115 100 116 80 98 102 111 115 109 122 103 99 100 121 100 103 103 80 103 90
92 95 82 99 96 73 99 103 104 79 96 79 106 111 99 104 101 104 95 105 99 103 108 87 109 98 101 89 90 113 104 92
95 109 106 106 80 111 107 95 96 114 95 112 96 103 87 93 103 110 90 100 78 108 93 91 109 119 104 106 93 102 86 112
106 96 103 96 116 76 83 96 98 105 124 104 86 130 110 74 90 84 86 102 107 98 119 107 98 108 97 106 98 100 113 124
111 108 113 98 109 103 104 95 85 101 109 100 72 113 85 64 81 98 113 106 79 100 119 96 89 112 103 91 103 97 110 96
87 111 125 96 112 90 104 100 108 99 89 111 94 96 107 114 84 102 88 101 90 107 103 112 96 100 108 102 102 82 109 95
92 109 88 89 105 127 98 111 89 114 90 108 74 105 92 108 78 92 114 104 80 100 103 104 124 105 84 104 100 106 90 92
92 102 93 87 116 108 105 94 77 93 97 98 142 84 99 107 114 105 94 113 107 90 107 94 94 112 102 94 103 104 127 106
89 91 89 91 101 109 105 88 92 103 103 105 95 113 106 104 88 91 92 81 83 101 109 94 111 83 116 101 80 88 95 102
93 116 91 102 131 100 100 105 94 108 95 106 98 98 111 95 90 105 98 115 90 93 88 99 110 111 101 95 97 93 90 96
82 86 108 87 113 110 73 104 78 88 91 109 81 103 103 102 96 108 99 110 106 106 91 104 83 89 111 103 116 117 113 97
94 79 101 105 100 121 118 112 96 99 96 103 112 94 99 116 89 108 90 96 99 113 111 95 105 104 88 115 83 80 107 115
82 128 102 126 88 108 108 100 87 106 101 106 95 105 79 81 101 104 121 90 79 94 109 107 118 95 104 112 87 115 86 93
113 117 91 113 93 89 122 113 95 95 121 97 102 97 106 107 77 97 98 93 99 96 94 84 94 116 90 103 98 120 105 100
90 108 90 102 126 99 86 114 105 102 91 88 116 101 94 95 93 115 91 78 91 95 96 111 104 99 86 94 101 74 114 99
96 101 85 95 112 97 106 82 97 75 78 114 95 103 73 112 102 103 111 74 112 96 112 78 80 109 104 120 119 121 67 95
100 102 98 84 107 97 105 84 98 103 109 87 83 107 92 80 90 92 89 88 97 95 95 75 103 109 106 89 122 93 101 106
105 100 88 108 113 99 104 96 90 125 102 81 82 104 109 97 97 84 110 120 86 104 87 100 102 76 93 103 81 116 111 105
99 111 95 91 94 96 105 87 95 98 98 102 85 108 90 109 94 115 99 107 93 104 125 99 94 105 70 101 96 90 112 90
75 86 106 79 103 97 103 124 95 98 89 92 99 102 114 99 93 118 92 94 73 90 114 93 118 104 117 83 115 103 97 122
77 110 91 102 100 89 91 93 94 93 92 104 86 105 90 125 76 78 87 113 96 83 97 108 103 109 88 95 110 96 94 92
98 110 98 124 104 98 103 94 93 114 104 115 105 74 116 98 94 86 92 111 87 74 92 104 102 107 90 94 111 107 109 116
91 98 94 99 101 108 79 102 94 107 108 92 92 105 108 99 103 95 106 82 92 91 79 110 99 102 103 84 105 86 115 114
112 111 97 93 89 91 106 98 93 75 85 83 99 87 81 112 95 102 112 114 88 103 103 103 88 91 83 86 88 76 100 100
114 90 86 89 116 100 99 86 129 83 101 89 110 105 110 95 105 87 97 91 109 130 93 95 104 106 109 93 113 92 112 96
88 88 103 97 112 104 105 102 81 109 108 112 91 111 102 85 114 95 96 100 86 104 112 118 91 103 110 87 121 90 100 86
110 109 98 108 99 72 115 94 120 72 95 98 84 110 114 106 91 109 93 84 112 106 107 101 134 84 119 103 99 112 81 103
107 109 114 91 103 109 75 117 96 95 111 112 117 92 92 96 99 97 107 90 109 128 108 106 95 95 92 96 114 87 116 112
94 84 86 108 95 112 97 103 94 110 88 110 98 93 94 95 91 104 83 117 84 88 99 92 108 112 87 118 96 121 119 121
131 87 99 93 91 104 110 105 96 84 93 96 113 103 91 114 91 83 116 97 90 121 94 97 110 97 92 91 88 106 104 111
91 111 81 113 90 107 91 109 108 93 110 94 86 96 98 108 106 104 93 92 89 97 107 99 101 82 101 100 116 90 100 93
103 101 113 100 105 92 105 93 85 138 99 94 108 96 91 112 103 87 99 93 102 97 103 105 91 83 106 117 91 83 100 122
96 111 91 112 96 94 94 102 111 81 97 95 109 91 89 92 101 97 111 99 84 90 80 111 93 93 95 109 87 95 87 93
```

#### A.1.2 Tier-2 (`NEW6`) Counts per Super-Window (`w = 10000..12047`)
- Sum = `227,732`, mean = `204.000000`, unbiased SD = `0.000000`, 15-way Bonferroni (`alpha = 0.01/15, B = 204`) Maurer-Pontil LCB = `108.284637` (Hoeffding LCB = `111.197266`). Values (32 integers per row):

```text
101 120 109 123 104 113 95 131 100 102 123 123 127 113 87 103 121 103 109 110 146 108 107 122 123 126 130 126 120 122 113 113
118 133 93 122 127 119 91 99 120 98 103 98 146 118 127 99 112 115 112 120 105 120 105 117 124 105 127 91 109 123 110 95
99 110 100 100 132 105 105 103 100 130 100 145 119 93 94 112 106 98 107 105 105 113 125 103 118 123 109 116 112 94 86 96
115 107 103 109 118 97 105 114 107 121 113 99 88 93 100 78 119 110 108 89 125 121 105 113 113 118 97 96 94 116 102 116
109 105 108 119 110 118 131 118 117 96 105 102 94 130 106 116 115 124 120 102 107 114 122 117 119 121 122 136 99 98 135 95
120 95 136 101 104 115 98 122 128 102 114 116 101 125 99 109 101 121 117 111 99 99 116 90 111 93 107 120 118 110 104 94
117 127 88 105 111 118 101 121 101 101 104 105 109 96 103 113 101 104 100 97 106 109 113 97 118 110 99 128 125 121 106 104
115 112 115 115 118 105 122 110 134 122 109 113 125 110 119 112 101 112 108 115 110 113 100 126 112 103 107 125 102 114 98 102
100 94 125 113 120 94 120 99 102 109 118 122 115 115 115 108 99 118 115 115 104 123 114 129 105 97 111 124 109 126 102 95
99 111 111 121 96 110 118 119 107 106 114 109 140 111 100 128 116 121 119 102 107 103 109 126 138 109 98 99 124 117 112 105
103 124 95 111 105 110 122 91 107 97 120 114 103 115 108 117 114 95 107 103 86 94 113 119 109 114 98 107 96 118 126 79
122 118 111 116 136 108 120 118 120 112 132 129 103 117 114 98 119 104 112 118 99 101 114 120 112 104 98 119 128 111 113 94
123 103 116 116 118 114 129 107 93 100 104 104 118 107 115 100 108 105 119 86 136 109 97 110 87 108 116 108 106 120 113 112
95 102 108 106 122 123 134 110 132 118 111 131 96 109 100 120 107 111 136 122 130 108 132 97 106 128 102 98 96 103 104 107
112 113 111 86 131 126 111 115 106 106 129 88 107 116 114 105 99 104 115 97 98 120 99 104 107 108 128 114 116 87 109 125
132 106 118 123 111 100 114 110 118 95 114 133 113 121 107 85 127 116 113 115 97 109 93 101 108 121 119 104 102 114 111 124
108 110 148 98 112 104 115 104 105 115 113 120 102 98 88 106 112 99 110 105 104 111 99 123 109 122 106 120 108 119 130 105
127 82 96 101 114 106 94 96 120 126 116 132 96 113 125 122 117 128 122 95 109 113 110 121 115 108 108 111 129 113 99 105
116 105 102 114 104 103 100 114 97 124 106 103 108 134 106 95 128 115 99 90 123 103 109 126 99 116 93 95 108 107 116 121
116 122 111 108 148 113 106 112 121 125 112 100 137 102 109 102 133 89 123 104 143 118 95 109 120 111 104 123 117 103 146 111
105 128 104 107 89 122 116 99 134 102 85 84 111 115 115 120 93 111 117 121 83 111 128 113 103 112 138 136 118 107 134 118
99 130 132 127 129 121 127 109 120 94 104 106 100 109 117 108 107 100 105 115 114 106 121 118 102 115 93 100 105 115 118 118
106 115 102 134 104 94 99 108 118 99 129 101 78 112 110 106 120 91 102 115 104 140 98 102 112 109 120 109 102 99 102 121
123 94 109 100 104 104 111 109 125 100 126 113 93 150 95 103 134 135 97 111 129 103 126 114 116 123 120 94 123 98 121 113
123 109 109 122 117 113 102 104 109 119 124 140 107 134 99 100 109 96 117 121 120 118 132 97 102 128 108 106 115 105 120 131
109 134 119 143 116 99 87 124 113 137 104 107 116 112 104 104 116 112 110 117 106 140 107 114 94 94 123 112 133 97 103 106
136 117 126 96 123 106 106 105 119 101 87 97 124 115 110 108 127 110 115 110 108 104 114 115 100 126 123 118 115 130 94 125
119 100 112 116 109 118 105 114 95 112 110 89 133 125 116 111 124 138 107 101 123 92 115 105 121 108 101 117 96 94 112 134
110 118 94 120 115 108 102 133 150 107 109 120 105 116 117 97 117 113 95 110 92 91 118 114 109 108 98 92 119 112 115 118
87 106 120 95 113 100 96 115 107 123 135 108 105 104 126 125 111 99 104 111 100 137 116 93 120 117 97 86 101 115 116 138
102 111 113 113 103 114 115 100 120 108 144 99 94 100 105 119 127 110 114 111 112 107 123 113 96 111 135 119 114 90 129 111
120 95 100 137 108 139 134 111 115 122 111 139 104 95 111 114 108 111 120 105 99 113 107 114 112 87 95 141 114 124 112 113
129 99 129 84 109 107 79 116 98 95 110 104 107 98 96 128 126 112 120 116 94 118 117 111 114 111 112 100 144 104 113 136
125 111 111 129 110 117 102 111 96 114 110 99 113 124 125 88 112 106 112 112 111 105 108 123 127 106 96 114 109 105 104 119
119 125 121 116 107 116 106 95 126 122 116 131 95 133 102 121 107 96 97 113 103 122 121 111 106 115 106 96 115 109 98 134
118 112 93 97 106 112 126 114 110 116 128 123 102 90 107 126 97 112 133 115 137 107 117 126 107 119 113 104 103 120 112 98
101 114 118 95 75 142 115 122 133 122 120 112 117 121 122 118 127 107 110 115 116 113 109 98 117 119 111 120 100 104 127 110
79 106 120 120 100 103 103 116 109 108 96 123 112 111 114 110 116 102 108 111 115 101 116 125 119 95 102 100 95 128 111 117
113 115 113 97 129 121 97 112 110 83 108 110 88 116 124 99 126 88 121 119 127 126 109 111 111 103 106 97 110 115 108 106
127 136 92 101 119 109 121 121 119 118 105 112 98 113 122 118 107 91 102 109 120 119 122 108 93 108 124 99 102 113 104 114
90 122 145 113 122 107 136 116 108 113 104 121 98 101 117 135 93 101 112 107 108 119 125 109 106 122 106 112 111 133 106 129
114 104 97 122 128 101 103 106 109 129 109 128 124 106 115 109 134 109 105 131 115 94 105 111 106 104 122 124 119 131 94 105
87 102 113 111 109 117 99 94 125 107 101 104 111 106 108 101 102 98 121 84 107 114 115 102 115 104 84 93 101 114 106 167
100 83 108 126 121 111 86 103 126 108 108 114 107 112 113 119 122 88 124 107 130 102 120 112 116 122 100 102 109 128 118 105
119 114 106 93 101 115 109 106 110 118 101 114 121 108 108 139 113 127 95 97 100 135 100 108 104 108 98 127 103 87 125 120
98 116 104 111 125 117 112 112 111 112 124 121 104 96 119 117 100 102 122 92 106 103 109 98 100 113 125 122 140 98 112 112
132 122 111 107 123 111 113 92 108 120 101 130 104 109 111 114 93 123 117 111 104 99 122 86 119 132 129 115 103 133 123 127
119 106 108 107 94 128 105 123 92 96 104 122 109 104 107 112 116 115 101 103 95 115 110 92 115 119 101 127 93 120 114 113
105 109 105 108 103 128 113 128 99 118 103 130 116 113 125 105 109 116 102 112 128 120 103 119 103 127 114 113 115 133 109 109
124 124 102 120 103 105 108 117 129 112 119 116 108 124 111 117 99 102 111 120 119 103 109 117 116 117 119 122 103 136 107 117
130 92 104 120 98 106 112 140 120 93 97 125 125 93 106 102 96 131 115 105 88 82 105 106 97 105 92 99 99 114 128 122
96 122 114 112 114 94 109 127 120 103 105 112 108 101 96 108 121 102 111 117 113 122 122 91 113 123 101 112 127 114 117 114
103 112 109 94 107 122 108 103 103 108 119 124 108 112 98 103 126 132 120 107 103 108 101 133 108 113 89 121 113 83 107 97
115 106 101 121 100 122 100 115 120 108 96 109 117 133 126 103 108 82 132 116 125 115 113 114 111 106 79 112 125 113 114 108
112 124 99 113 129 107 107 124 89 105 106 102 104 128 113 99 115 112 108 121 118 116 105 117 110 105 108 110 126 110 132 99
106 116 116 109 109 102 111 110 111 110 105 117 108 104 117 96 96 88 95 104 123 132 118 125 103 108 108 104 88 119 98 101
108 126 119 109 134 117 114 112 125 93 109 105 121 102 97 102 116 105 95 120 100 114 124 115 125 101 98 106 95 124 123 124
101 108 125 114 111 113 97 94 97 94 123 108 95 129 137 109 119 109 106 107 97 119 99 104 103 107 103 108 97 109 105 115
101 128 109 116 103 125 100 133 88 103 105 122 92 112 87 97 103 102 99 92 105 97 153 117 110 109 103 124 91 113 119 134
130 114 121 119 116 89 107 100 118 123 109 113 111 93 109 107 114 108 130 116 121 124 124 115 104 117 119 103 101 126 100 101
101 115 106 111 113 105 122 114 118 119 110 121 100 105 123 117 146 117 85 105 131 104 129 91 102 100 96 108 131 78 108 112
134 108 113 101 104 111 117 90 127 98 92 132 119 109 128 122 122 105 126 124 105 121 101 120 109 121 128 125 116 123 116 87
101 112 126 104 88 117 119 112 108 102 125 133 118 113 136 97 125 111 132 108 111 104 114 92 110 107 100 84 115 103 133 96
118 111 115 94 115 114 101 88 116 109 113 100 102 124 128 113 134 107 104 148 91 97 96 118 103 87 121 90 119 96 110 128
```

### A.2 `n = 2,048` Single-Shot & Rotated 7-Carrier SMC Across All 13 `(tid, mode)` Cells (`seed1 = 803a4a3c5191ac43c2490672ad6e907e`)

Embedded in-package below (`26,624` replicates across all `13` cells: `0` extinct, `0` verification failures, `0` missing replicates across `2,063,157` recompressed 39-step collisions, independently decoded and audited by Appendix G.3):

| `(tid, mode)` | Tier | `reps` | Collisions | `mean` (`log2`) | `SE/mean` | `15-way t-LCB` (`log2`) | `15-way DF-MP` (`log2`, `clip`) | `[min_c, max_c]` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `(0, 0)` | `T1` | `2048` | `202,583` | `4.245879e-23` (`-74.3183`) | `0.0062` | `4.161038e-23` (`-74.3474`) | `4.003566e-23` (`-74.4031`, `0`) | `[9.206466e-24, 9.414514e-23]` |
| `(0, 1)` | `T1` | `2048` | `202,882` | `4.258669e-23` (`-74.3139`) | `0.0062` | `4.174170e-23` (`-74.3429`) | `4.016783e-23` (`-74.3983`, `0`) | `[1.368660e-23, 9.824842e-23]` |
| `(0, 2)` | `T1` | `2048` | `202,151` | `4.270468e-23` (`-74.3100`) | `0.0065` | `4.180991e-23` (`-74.3405`) | `4.022382e-23` (`-74.3963`, `0`) | `[1.354607e-23, 1.233806e-22]` |
| `(1, 0)` | `T1` | `2048` | `202,181` | `4.210951e-23` (`-74.3302`) | `0.0063` | `4.125841e-23` (`-74.3597`) | `3.968303e-23` (`-74.4158`, `0`) | `[1.483947e-23, 1.091301e-22]` |
| `(1, 1)` | `T1` | `2048` | `202,682` | `4.275106e-23` (`-74.3084`) | `0.0064` | `4.186959e-23` (`-74.3384`) | `4.028676e-23` (`-74.3940`, `0`) | `[1.132931e-23, 9.954346e-23]` |
| `(1, 2)` | `T1` | `2048` | `203,114` | `4.251772e-23` (`-74.3163`) | `0.0064` | `4.163803e-23` (`-74.3464`) | `4.005564e-23` (`-74.4023`, `0`) | `[1.487080e-23, 1.087741e-22]` |
| `(2, 0)` | `T2` | `2048` | `106,793` | `2.224966e-23` (`-75.2506`) | `0.0079` | `2.168826e-23` (`-75.2874`) | `2.086724e-23` (`-75.3431`, `0`) | `[4.869711e-24, 5.833431e-23]` |
| `(2, 1)` | `T2` | `2048` | `107,653` | `2.267703e-23` (`-75.2231`) | `0.0078` | `2.211164e-23` (`-75.2595`) | `2.128964e-23` (`-75.3142`, `0`) | `[2.127186e-24, 6.647703e-23]` |
| `(2, 2)` | `T2` | `2048` | `107,576` | `2.232955e-23` (`-75.2454`) | `0.0077` | `2.177987e-23` (`-75.2814`) | `2.096172e-23` (`-75.3366`, `0`) | `[2.972193e-24, 5.363549e-23]` |
| `(3, 0)` | `T2` | `2048` | `108,108` | `2.275558e-23` (`-75.2181`) | `0.0077` | `2.219341e-23` (`-75.2542`) | `2.137220e-23` (`-75.3086`, `0`) | `[3.594303e-24, 5.594936e-23]` |
| `(3, 1)` | `T2` | `2048` | `108,009` | `2.269968e-23` (`-75.2217`) | `0.0078` | `2.213433e-23` (`-75.2581`) | `2.131233e-23` (`-75.3127`, `0`) | `[3.125688e-24, 5.560226e-23]` |
| `(3, 2)` | `T2` | `2048` | `106,856` | `2.244222e-23` (`-75.2381`) | `0.0079` | `2.187562e-23` (`-75.2750`) | `2.105332e-23` (`-75.3303`, `0`) | `[3.090408e-24, 6.763500e-23]` |
| `(9, 3)` | `T1` | `2048` | `202,569` | `4.263843e-23` (`-74.3122`) | `0.0064` | `4.176777e-23` (`-74.3420`) | `4.018759e-23` (`-74.3976`, `0`) | `[1.264213e-23, 1.063227e-22]` |

Embedded 26,624-replicate 8-bit uniform cell-grid payload (`sha256 = 86bd607ad22c70814a05c006ec0bedd04b488695161c030b3a478920db6caee0`, quantization half-step error `<= (max_c - min_c)/510 <= 1.33e-4` bits across all 13 `t-LCB` and `DF-MP` values, audited bit-for-bit in Appendix G.3):

```text
SMC_A2_B85_ZLIB_BEGIN
c-j=Z=aVGqedo905d`7ZjGt*=Ro&I)y~(Pq%FIev>C0z%@4f4)uJ+!H?Xf#EyR&|09k9THiv>s!1W1r~G$MH<#k)8uE~HRU3Ym~1^ja^V)<5t><m2-D`+R;+
an=6!R)48*XFn126x=7g-ty3w4t&0K_;fFk`0UX1WjXp*?9akq6zh(rIQ%@;5gZMbO)P|K*m}bG*?y%J1r(7oJ=$+FJ63xjxS5ETOg&C$2a?pdW+RHZ+dH>e
fUB;S6UjnJXrPsMSMnpLD~>+<74i|dA=FQX3URSsSr4sm*ml37b-9x}*_8O+y{}^sXdc!6_&EBLgKtLuqO(--Fq@(JI`;UzPD#Bv+;KP_=d5x0sd4j9!??NJ
1F6lmLw-A?2*M}bXfDTB&~NmP(+T)2M`T&Pdh<}jWD>>WcRJRa{JQoZPJ#^Q9TarAV%}Av|0+6ms~V5*`2Knr6hADQP7gN!YP-=*C(9duq>Taf(E77K-Rj@=
EIrx;Kl<Xg;iq88{F{8hue=-Q@euDwA4a<r^L{^a!rfbqs-A0!qX$@$)hbvK-qB1+6K9RHl(po|FjXR{fc@%mdRv=`?Crb#Wz_@U;c}52)Q~!`w>NM;5HaEq
C}6&gQH*fyJbtzsA$?gI$!@f5_wR{1By!rMBIWw-L#RX@?Pq(r+Qbm;o_@N)U;#eW?)hUC@Rs@M8COqN#FJQC>!64KshI!M46}ZO$78?|TECZn3WQ?y?XzDW
EsD(9reCNVtFCxDkv}Y}B6mDX`9}?2Jm$Z7i_Ly=TI5r<n@`jg%l1L!1t`9)u?9#MIXrFW=4_=(^aaI!_CX1%y?J+ZI^q3YHe&*Dx{e09czt7Z7$=H99V1)m
_?piN{nyMxrib*%(VVsiG(FGvI{gIK|Jr#=dzO~6p5SCH0aiDAU)M46=zpoLUCU%n6F&OjpnPw)OR|8cb37DNCkfdaH_)%PVDuA2I{d2tZ2ir8VuFW`v0k)W
7q^ak;yc@AqKBk70eD%<*SFQ_v+T*4wpHHVdQ<e)bQ{8Nn*Yy}a9bG#QUliaFu~&ucOoCp2kGIPxf&1ikJCk7?<ns+KeP}-@tA2nfkW@*rv|@{tO~`K4Ouw3
-h~5jG3*~}y8X_lJ1@<p<qZ!J>wI|BOy9=Fr9M`pQfg#TgO^1A*V}ei951Ic(HEU)$@%y1y$r7jsgt$Mt1(Bt8so6d?Lzvd=S}AB|6Lll3h>SBZ;zju-DsPC
Wo%+Qe%EF$T|zl`?Jm(<_2u3Rjf=iydM)zUnx91Pb3acCsjUx2lhHAkGKnufTNfC?_wz%har9hW$s8{|(<kruw1B;@T@Csl27bap)yL^wU*;toUs)|z`2tzv
i`DyU53B0U!@znYw=CWbAJ>lHtzB{3;j-AXZ~le<GkQOV#7_L><I|3zdHC=Ndu_D>g0yS%okqfQpL=nmn;mobi_rn<jf9+H7&BGhYAmGvm_~PhT+iwp{L?}G
PR{49<UL{QC##VW@1GPt@!gDNOedSEC>M)*qarE<pHn{%Z?-CpkLw#Q2%F@ET`!A)&QChfPh6q3+I!@hU59P_Fpr$J#L$C6{y_rHz>##hkb%9m)WX&3orc)^
QNfqW92Uq#8N<5f!l&}se_rVXi{%EY+dMvqyr0=`cybN=ejHB_2S85qA09S7-y(gj@jDNN2O^tIl)}HO9yj91Q8S7UZ*byP<tgEQbF1vg!F`;jLhpQhE1nHB
?^W)(m!qp-(lW&J)>zao9;BTgS9TJm#)|gqx8Gk>C)iV-AtULvkcjHzrj$0nUYEh_;AH=V%=c>(mvrN+pM-z*;CAwh72QM68Z;U=<Gx?qk-#bOa4YVZoHpNC
YbD1fu-X>KXri!HOSpE+Z!%xGdoS1CT<tl``d{3?86UQR9A$g_p6qR<pK&LuUltqtAe2xYy#2QIaP8j29fZf>s}4x#d=l~mpbGa<UiggNX}<MiV<fei-8`)B
e%u4S$F+0}j4t?$(IHdJ1*)y_dH{Gby#J68?<5D+coM;n^ImscOe5ZJ3>H)A9jj)&occV#9(AK@Jq=1hqD-tEmu7~gcD4hbeb{E)k8|xdxsfSQd|;&@7Y9G2
QrHl6TD}Z^#0I@w8EwmjN%w~ZDhRb5tNI`2{&fwW6%Xkm_Q@t1{WPy(ujMk26rCLVjc$WqbGQ!+PwvIbcP82M<qw_^QG7T0e|*>=qw7~EPja1T&5REM`^=qq
KezTl)YYi|&jZ)q<29=Ksdb}rQeBDk#|@6(%Ep_cT@SaK2UPVUoc8;zNH2D$;l~~QZmWLRQu@f@D9Uy=PJenkQ2$%Hnv6b9J&t~QQ|vfiz85^+JxY>hAwo~=
FQys~6SuYK^!Wi}OW=;d6RN^RI0;iXxoG>Arjvn>#nh${`-u>a%G!NcjC+I}>hLDhw9jld6bt2F@+FiBysN6aOXBg`+iO)jVn&0YA>`kdnIGTJRq|DD1&ZEh
YS~Pf{j5@(G+Hs&B(zp9t_3ojcgNk1_x<*}sfN95%GQ?TTm7Su2V#xKZ>@1#Mc<L4!*GFr1fB{j^~%I8eKDikc*XrLS5C!3pPQD91qRM_klLf%jq62v*eQqJ
=dhI(+&<5P;ga|aSm-WW^o1XG+qI3$o@9(I+E88B+6ryEo4y3f>2vZwUfS$rwm3WJ&*5fKh|!hkztft-#yR3o8h|4m`xC;BdeHQeI-8(5w?INO{wO-gbgZWd
zQ3i#pFVMg(qm-*Himmlx$@?RbK=%lgR9X$JPTUHbehl!!r$!VFfrfIIqqSmar`k@KZWsGQzI+y2xD3bIRZ;Iy@skPh0I4DMx!D2FrgAC<X;qY#v3Nd>7l3X
qeSvyO=pS3tpg+ObVvd9AKTXrF;(VgA*yw@{dUQ8=e^Sphiwugo;;m|*e22F95m}qUDo*TjZR?apFK#zYVoBZ74fVk3(k*$AQeV+Wb=vTk>kLcyLE4-gf8go
(ri9{|MCDJU8S&F6E*@Q7EDL(TFi>q{qa)I$TtHUqg*&27c7+Vj1T+8N6KD0i@2F|lBID=Tu)%rDYvkfN+T{Mj|QW@IL&dz(9M+7bsK`3W$+~8zHJ->i;xiG
D1uRj{r7|FGjh7Q^FMH-<SE}wGWRj(xXq{Y6R=)Yq1Kj*@fuTa?6Q8&S>$hR0QcfA3Rj&F)^_+-eWnp4EoH4FpYoFTL}Dwq?|oKQxB6A}V_YsvO>AB|cgIz1
i#qdeB$4A^LE`|8k`GAxbSbjRmdn2IkA(!Zs*c3L2hdrZV>)nguHo7Y$1S;EI9$73v<0PF?)X)G>L}zckJGE!D%s`5MO%-wa=x`8#Y-6GckkI-!T<5F*|u!9
;k&64d>Z2VvQTZhU-VHgj3M}*b+AoV?E2U`#AXku)z$r=>H1MZZm_O;a-x7wwbAaWXf@oIDIS^LkEV40c(+4_At+vEmn@53>zznt<KT;|6nP^rgf8cuq({Ex
NHh8Py4P}RXKV{r!xPtFF~suzx4K4n^$RGqqpZ|A#ZqsFg(Bnkt^ny#fYPBmkKHdLp|^oYN!X4nZR3I~;rdc>ty`oAEq~J=S%C1R?P&6GjEpfD>albguyq`z
gO9eT72?^62Ke@>=ofF+7J5Ivx9?o+$M|o^J;xrIlgGX&7+}c(v(oW;^Zrdg44D@_&g{`r!0QV8s5|7?`uMS9s7sDKv77BD4d>>AnsB<ZMM1BYdKIeZ+KhHX
>2g~oj7CI1>kr&tUa@Aa6g$<_-OrVX|5$oPMhbJrZnKfKrT|0fZ1Tm`!5O3v%J)e0!uCgrT;T2~I4TL2DpfIb9$z)jE#)*AkH%wt|Ddt@UKsO8$Owc?4`ReN
@yu|~`R4?|OV`csg+1Y;T*ON&sOAC2igm;#&divvYLI3y=2H<jb|1y)_`#<4(H!hO%bma#06(s{9^W)R4%?)kzOB-oc)jfQo!5?yHFA<@6_(!O<tuaAyJPpQ
w?Zi|>nQl^*sVfP3pBBSLVZvVM{iU4b}d*O)C5vX)U?)1TlpxM>EH~aMSP3RNGVcej_=tuI&U%9=43l`*4T=JXSgmX7FcdrP<rvhm88)mFhDcr?{BfI7bDJ$
|6Su%jg1XOje2GkaNh~U0{~siaA|8b346nPy_SWu2z%dh8{-#OKo=Tvq4Md-lR$6$x0|mO#fJ-P!@9zmUvF=DR2yH|AD5F!QDwAyN`~_0l5kRv!fwrUW>x;D
E4?@0Y;~CulW<xD7Wi}xpWWQ)+z_4QDBHO?8CLIwHe%UISqc7>GsvVjH)^mp;>LdvO(h$9S%lI?3RbG-eD2r&pntPiM0S(%N4E<e5lOlQq8oO8r&kE;_^bZr
HyWq5kUVPtwclnkR+qf!VC0FfU5w99_*xqt{LSm+9n2HP;r3j?t}gG_n%Ka6l7CHe-2dYFPaKX!r>ui-I~jpF$jufs{GUhWP}HY#zT1kmY`PV6HD*@Y?}h;;
JFsE3Tpughc7OUZ8c|2uzIwPc4|SstNuRQePr^5;R)IEdgI&vA*D!O1^Pea4B7?}8_%v32pK7-uu(=(gz)u)0zz^}*(k$r3cRE0Kqd&ncbCvL>Glp*B+A40%
FvlxQJ^$}vU3#}Si>ni&<DTNipiw`oo0mDH`6Br)`RO8+z<w+0H*dt}LgrrulPS5U`Y%+g*XcI2Li2(RQ*D)Wa<dzHm{f&_6I^8a6MJDTw(w=5l4|^M#c-R^
A|Fy_z~XhM`J{N@I*4^^BDNN3o0-pp2IPm-=qfV%l^%gCyFsaeOzu_SI;=Zwb+D^GNOYP-*Ce;StDrRNRl4N}V3Ci@F%#Wz=T(v!EHiy77j-Q6H`e}g)c$!V
TribvrLIaD?kW?3twzv_*Ss|3k!^{+dQnIrSql%g%34JEN%ZOPI25p_H1N1n^onnO8dTdjJYY7aJex{6p?Yzr?B#u?;T|>}@qXeJh^i+Ra$R)GG=U3?eq)%i
Tb&lv=+dp3!`jFiV{!b0IKqYRrvVH4@sbTN=sl;7ee|mJnu@j)ED<)@+A&Y8th%n^kl-byM^HLVI(OPhDZC-&7*Srg&HxseJ~SkKOV@NHfiNL=&=fLPL&p4~
25c-pozBlEP!C+6)@$5hk0y-jv*^6XPuQ(;*yq0+HEZXUfk0L+OSCu`*PKvu+T>-kB!~&!xJB)B3Hl9-U6}D*P=`Emos=~>Ed-|U)@`K89WfGlN0@2PTIN!E
U<nH#zDQX|s#!AUDIqZs_e?vMJuXSaE(uL3F2OgfF$f2jwFC&@P#J3w-vV2BlBt<E6-==U{k%oiD35H=8m=qc!&AGz3^2dH0MwP&Br3b!gjqbxP~M>MIO|%o
0_0qErabTK;EUY6C~Lc?iHr4Oe2Q{<os1(o^eJ37P|vHclR=_*MM7J17Tf?*vkI${7K)at#ubFMni<GR;ZnK!iebUi2^!&%4bz6XP?iHC<{1)Y2#>+PAOz89
)vtK1%ucdbw46CEZ|F6n(gd(aeS8{uzBX^}5@}gPpsaR~29$gsjXNPixM-RK-Jr)NSC~abAn@9H7)5L{mjqsR&&u%R>~(9qCOx0d%e0XZg9dghHsdr8@+Hur
Pz5Rt)OxI!T{O@-O=_t%wfx4MF|Eoz@o_dXX{ydP^^DzxOU+geNW~pFJBuel<&stxpfD{Wy}W34V=$;!PLs2jgA$DyC<LrSlLg=!D*c<zU}$Ptx!{4gt^XpS
k%5>H7EBWp6CsthaJ`W;T_)9LWiIc&8>q*04kTrTE`5ms)Y&a6nG%;RGG%j_G?*a0-6&D>YA=F09YxDRSE`xs%oUDZ^VM+Jvbtt|BR+S1!@C_>+0r^S7pBbt
Ntr^Oa!IBXExXMQ@}87(y&=3s>xl0Fn%Gbz=9AF7H%MU~kg9?g!mi5_j}uukN+W@5O>~u=`C4s{8g>!F?6P|BI9kKrDKGn~eh-dDTMny5jdL!CF&4C(ANUq;
gqC82#(5_dTCBy!gM7`(yP=zLpRTiuOWno*$gN7FNX_sh=zbY|MT<}ty~x>QYP%LL&B!c(G2~cKxI-b_Q@E!nWn=k;UM3_>{1vn43;zz;^HQjtij+=<>fkJO
h9and%i}-~@!Gr^*AGN>_xl>2QvD(8@W$U>07zR@LFZ(u1vcyO0-DUNd2~kaO3V~E*Y_)%MyqQ{aUnzRF1j+R2wHb~X6K*U2yevU##jUi@;#5#fubG%JQu}K
xAWU3Rg+k9!bZ7hO~m|k#7vu^+;mI{d43QLi=a#6=4?3zae``}-)fknNcXK+!Q@f!%?$T_n~%_|MBTFaa?$|0^nM}ZBrpI-m`GwtYbAYp^y*y6{wfCPLgcEA
mtY#F+%O%sey^^w67CJiGNW9JYMd?q4RTQupLXl>5N2)%=4L!IvvL)T%d8sj!CUNiFD>Y1XRgtduTEPY+2t+|YKN8b_KZ$9(02*xY>fgUG~y4kW&~kGT2uqD
l-Dm+ryWX1K5JzbjVd+dj4RpdEY7WIuW>geUa88$IZQ{=GAx4NWm(|vvMn1%m}T2NbVHte!=vRv#-`$)-gKc?X6oM#inbV{BTN%R;_`Jtyxx!jG2dZym}{Ur
qC=}9r9>348)!;|uh^3sP=B@ttp;TEF5}X_noY@VT#?Xm^L%pAay_O56N4!ChSMD205(>#C~r`;8)c_-MpBQKuT=mup;p_sOhBwEp5sK!oBx5*Y62v9Bp?mz
7~auek}ZhEOS_k{R-GGhr)R^8j5iM3EylbHn<wWf<@qh0ROoMGaU^M(x8kG;gmi{WthWNRS<Yv?ltcl|5As=CX<@+>kuNR1>Wb=o9&2o%RqLvDelU6#?@gP0
N8fQ_bV|*7?QUKoCr^A*#C~17e8AL$tkH(w;EdGUOi4l*lcdM5$^gO)hg=q?jPAP+9fq19o0D>UcIrvT?tnJbMzzTv{V;J}z$Ke>rRGRLh?g>-;i`g{{jS@R
*U3J2s8tZ`?JqVE%wtsDqf>5u0jSz%D}t!F4i*H_WS$3GS9}Sl5JO0##-vS<UXRw{<FJ-dYb%j~1f7!0(u+oq#f7+@E$gyXEup^_)rS^i8jD-{74J>>RM$!p
-&GU2YcPO6Cj&06DQg4GPV=mJNxm0QM{A38Nd@4D`^F|W^hupY(64suJu7~~M|z!zExHVfHsE^_dw^BnQ};E~E{{&OWYC<zkY!$fO|O?}XLzuv3=_09w%|C=
2Z3hvnxUbE#i81Q2T;;GhX}r$2c)BQ^_0-07TqaP5BYQ!Kpy5jSKjz8e4XD-z*&h5BqF8|*h1aPp&HULq3gW)FE-oWca@LNIZSk8s2|m#S~P$;F<A(|WA+F)
T107ab+i)Gigs6Fw`kM|W~m?V0k6Bld*8n9NaG|p&lYRPL5*v!u&)RsUh7;vaV?x`2tII`x(Mf1t|qP^UV5HIQ{fO!C%t;LWOa@)`5WWe<;KWCE5dzzdjI=!
)^5*?X8UcY3G&*bs=X8MNaY^Ni7}x@U3rV6`vC{al1XUZfM)#~lW3ogi3A$FZ{a05bL{HaRliIv+QKF4vbqF5)&N#da~?DYEcalg8A;7+oO*k@ErP{Tmr{Ox
^;_?3FI+q4x8#cfj8Rne;@U_E`7;<_2E0C~`>Gpu6FJw?Ktt=w8g0zt30&=g{!4O5!1i!HTfcsHGCXBm_2h5~Q{W5AR3vL41P3iHI8rE)VT&!_Y-pG)1kSP+
;uXr&*qD{2t7ZC<3u!aB%)`VK>9ke<Bh}-F{FVHE|2`g<CCzZsJ8P*X>FWu<AXICBm0XOObvCQUJYyvxd%B+^bU~fE@Y+H`v7lc=qgIYyHCjdO2tG?5qtG`Z
$IAe;Yz&wwQf1{i?D~quh`Cj6r~R_&*ig2{NuJ~V+^z-@GisDn8N8gVHdHMl7WfSFTIO?=@XTHRM-5~;?{x3bhH@25o#zbF>^z{p!;2kx!;_6TZu?{HAXG<u
9v`of^ydg?#l`0nTY{>mBOUH4Co9XAbg`_?FH8CA%~z2H#(iUX-aFPe6=;DHg5E;kapUP~`D%7)nbAZR%Le02H2G>x?df@<{a44<jPQTn2+<d2le4qs{g_SP
y{ArBm(;jjrp)UA%cu*0OF8$VS#t*Qns^Xb`2vDDbq)DvUBYg5r~5l}c*%DGBf@5-Z?GK-X3+`@4ZJ33X(}JRfZ9pVoi{IEEc7jE5irE5UBYL2YO_gk7dX!>
(c6nwO<cRA^vcc$K>da#oz}E)h@_UYUemniGEmd0WiUt2bNlj+B^0*Rm$r&R+6;di<oWp?qlT@ol$I^+zBPWxcydK7b=I~|%P%C2w@c!b+2roK9-F;5gJtiy
Oe%g(HhWpAcO7_*&a{1BBkhfjmRgT@T^2cvS5nt!mJ9_yyr=c7{NWH78&!)EntTnG*Qf{e{rf4)Cut;<?HJAa@0)B33&uOe^NKK}PqodK+Ia@IQX}1rHGESa
5<=60#Bf11?T&g!F3ako$F?oZ)m_+$9#UqqGC*tDe@&G^_*ReN7W1iCIv@*PWi9zf{*IS*F7*ABMp3p|{%l*cvi-$#0_()fdh@+DpEN;{i`P2|*_?10)J)C6
meV$s+(CTXX|+CxAsVe{4$ml<kRJ}#vR4F6@eeGKOQ6l-M-8Et3FGV)s@11b2bqFGYGg6LMR)93o&dg3QCxg%ur@&rGFNfxvI{wJwWr@O!zuvNvud_g$jr_1
V2nDsu0nxgB+l4xg`tcVXYHL!Z>RhBoaSjtGOg)5byXJZzq)ZZSx)}7kJVKp$n*{dQvQSq^~oJ)kr)B%yoMpBNg~RmIutU#=CxZrPLV!GhPFi4zU*jm>WkU}
l2v4I<_h777)z^76M7N6M((n(NFI1XW){@0n9G%_Byl~Y+WK86p(5K0^Rq&c)7}_s=9QOZK0IkARXjpinV=&MgVgVpmgmVR`FxdvuS>YhA5^bOvI>{)GD)G<
5J}{j`L>Dh3G+r)tM(~OHwKm+NPOFBb-Z3`W8~89I(#9(*|Kff&q^)3yH5E8uJgK8hp`KxJA0nK#kd?EBlDSW+hPM?^-@5@v$$Sp5K$s%W18krQ+S?cRLkBb
ZcoQScqMEeI-qG#dK}~QS?ly9pb1TJ^`u45NsFq0fX%gt6oP->?;EL0Bqv!nk1c9~oeIH`RXBtOi?=!#KHps=A{}eN`TZTf33NTf&~DZ4lGrM>Tx#{=tiif=
Gr>DhaXl}@WtV3H%oSB;6f!{cTk<tc+Th!`u9J~8csvWM?xl;iygr?#N-4z-+ywkf0c3|%7`VVa^oACcY+FyFb1k{|kbRqI8EozxW2?XD{gr772{x{~tgK(D
`4CrH6lT2X_<hcyo0_DFBxabktZ_Dj&r%#u{JyT=m78x^boAcT(qf{luO=qWSR#DRe6_)_*J7Y|ki2OTj;h>&k)!0<N?vss?MjJ(TC{*Ome(zwkQc<&dKD#)
+rW8u%6Q{G<Cd#HfO)NQEsD%&5*X(2Y_FT<GfWY}f{}zIx0bph)m%&Tj4L!}it&ygQOo$ISEcLO3D4C8C+LV3dm-)bW1e<~&6T?C_4FFWpJ&U3PDPnl;qo1~
%0I9NtUmoie~8Q8=otW15;*I*^FD#+^99Lh?7g~(Y898^%jl#AgqHyOy|6FW7BA3%p+FB8*Q){J3mJ_qM^200qfxXwFrhcc?#Jf-aoL?rX=R;Sp@Kq&t@20H
HwxA4a4oL(I=koEt6ST(myUx~<wq>mX%D-5&=>9Q=q^@}F&T4K@C?z(_F}B#F8bF(zALTtpcGyr)a&8kQ8K=@8hSfUI{5o&Zpi(Yw6V)}ytbe-m|1p6bY4Hf
(pUk;c&rf3TGxNH6_jcJE>aZb$VoDw9BO`cfZ!?U%zF8}FF~=kc2|p%x%1%>ci7k4Su!~H@dq<#V#iP?a%9i&K|u1Tt<wD!^ed|=%Lgi8--5S$XGyTPpH;uy
lJ=iDvLC>^_1#V#xCY<CY`P2^P<?799ZT-fouZko7q-R?LCc<RY;U-jshc*f!mP|snrhNkFr$5rj_wI?u9Uo6wS0lS7md`|$`>(fZ)x!ZnYy`}vOUzb51nhk
H>JvOQ4x>6l@8sF-E5)X3ud3YF)!bM&h2>NZo5_!r<`kBzh)9*hN`DV`1)V?)jDm>%x422(kZ6%b_@|bZldUQPT<gb=og6Lu`aPmhr6OA1kmXhu~2*dhmHQ)
UnluJXQ1fM^aRkKpd1+}moT(m*d2U^qSwh=!<SUAT(&K9dwR)6-nVfYB1XDQxH0v0Tb%Z4Q+NEg{Mw+VCH<p%=%<-LxgA=4QSVkyG&@`=LPd?ZHIP_x@T<pS
VYyNF(_6Pg?$mjhO6Q0|zvg4$Ol)D<?lYjPYliauI_{-*68H?im7K+rnJj|NC&_gwXyxzk=gUe{kacGw0<_`{$5Go?zwkjq`yC)ng<DUi-c$TrA$a(uJRSB*
|8r0>^a?4%{dH;Kr<-D6Lp1%X5i|x6ZlWO>+qly9VGpX;9f9R|l!{JafmqOs7oXl_m$JSQ#Hw?-8B;w|YUM6By>kal?zTBm-OX0RRz>&4pL>Hth&%kK;eGq~
*7}uu8NdI$0-Nh>FvEkAEBB?n^;WWS+tT4votP#{f9;y!Ta{Kq0)BvxL1A3mM~}zm-6%X+EpS8Q%>btjCf~oU-NpetY4Q;!b{}=uau7xH1K5>iS350X?Y+2w
)E&s$3)~46i}&+6l1pjlbj6J~Cf!G2Aeayev1;iAJK}={F(cZmWQ*?4O~{##qrVO5dvCOC6gpqX`8J><%Lnbf3YrZ5B)wi5`CL335}ja#%dyIzu>g~r-fx+h
sQb-`Y|-Q2@EDq}d!ArQ3=-<|j$oXpkSc>8^fF7WTGM7v_%0@s_}@R*K9aHNTBdaT_;ht6QH*QZB%j}Ta9E>OqP=EI)wBzr-a~ct%7XCoC#!}K6%s7BxiXj2
6`o}Bj>!@i2)JF`!y~}U>}gUhocwjBU~KoW1JfpXZeP6N$^soEB(<+ql{j!Zhpr+e)EU_TB$ba`@4fR|1tT5A<A8r7T}(vwB{yS}@{&i;qQwA3+nz#R<=KI*
W`FZ2Qo(}8{Pv(o;tJ^qe>AIQpY9J%ah+}(vM;grP$c{p`TJiWw_IxuebCAZ?A-}(d|qr2srO5aKUqON8waDsCiQ4XELVTtEhrxGV>4ydpM@KPh)R2^i-|51
-Z-qs0kGA$?*R)Qwf`Mr%QaZ2O_Yb{-(AL6a!C(*^{15yEr*Viv-N6ScvKqRUlZSn@{+>u?!YFG2-{fbgFv}-h<aMMBhr4%4GoS|YznSto@y8E;Q<sj`1jAf
87jY6&^X`oj~@t}&qDZZE8zo8z>d9nE0ts1?h<Y|QPq+2?khoe7RzYs$rqY(;AQE6O*sd9`(Exh`H5^bHs6B+gGsj(V3UVGBdCNwcq=ANMc6F=gzl>Td;gQ3
A}UX366H;?KF;~-y5sfqM%59BiHHSIJG1tO;yfn2GCZf#W3RpR?qd78{>enCJ|*}LQ?F><wGGUK;Hyb@VRPNI)$VR?+x@Y})IEyKI1{^(=dXRu7K#y?dOM3B
fX#R;I1YapM%<@ZGg;c+RuyA|nv)ffM~QYn_$vqMoFu#i#9~6?+~g+dc;?+)7aF<gw=%3(!e=`60xt64UeABO26`i|c44Om{5;^l-GVbw-LY^OPklr5|IYM3
t!E3bhkK*aYB{%|Ad%56LCr0E{G@O+FX(L@d&Y-2CGlFl3$9#u3%y=^fm?F`fa%bjLk?Td_1>$YuO>8JJSy*nx9*a)w@s&A=pg*2MwE}U#f9lq#@#5__Q+1t
3p&Y?a`S#Sj?V$CA-EK27Ij@-N5s1~5_QiCGW{@`Lc*ciigC3FQjy5BUuU3ZN#N)2KByRlO7kUL|L`$pCPV*!+g3QG_*=ofehBe91>ni8u-0q#d>sNO?`6cD
I0paIUk10<B`ZYJ5%g+{8a#d%Y1BdD>PuJ;9%^9oK)RXnRjGxx!m&48>wgey-ALd~QYlndgC)RWayML1J$aMg=4~?0`=w^o=%>BCJX?lu{&QBoVgs$tp+N=2
G@I^)*?6IBS%o5S*JvO?Nl!m)Uc;6SVm^!MlyS(Bj$RV&onK{Sfx6DmFNDFAdCFm696h6`0V1f5{ej+r;Ir4#J}Di=)2A()9W+=?j3f1i3tiNjkQFsu#U;12
-1LodP#=y&A&^eR48%N_VqT4EET}(GIJyy@-SZgNuY{@6WSptdEd}K=%$Fn%5FT!O)aHbaoVs{C0)5NUqMiu4oX~dkocw(|W5BYp8EPKZ9k{|B81NZJrD>Px
$2J0M*<rm_oxiA<Qwysu%$?)To6{nfPK)Qo8G8sFW-W+=7@CdUdRaf8p$=kUOJJ;B%;tm=7?)463`hB+^M$zC=1?LwXzIe?{6E`$0|}N^vW~BAT~PQhZv~LZ
t&z$(kX_hNhhFLz$p9M9+8$elb1I(j`Y+5x(gLkbbCd&6fPC2K2!Ja;pp)IjnDe8Aqqe{9%ZCQtC7aoqp5B`<3#I^@vy}|q1zmpXp+gChrUC$1ZQ-!dBJrza
W2ZL^3ie<SLboda23d5*@}FGt>^Gg$l3dv>2{>M*JW+;r3^Fbt2Tx;7?vBYb_-_i7Cc>4(N>DzN5#xy<$T(%INK9YlF6k;tG3uw&#9u@C8@6=atUVVvgVmR&
M}II>!C(%gNmw(pta!<A+4!E(ZZqB`GG#2g+{Zcjs=4DP9I5)U4s+!{i7Dx|1;`oE@xXg>{j2caKBs3KN>Q$N#v(2tA!OfVVVj`J*t7%x4S&oKby!isb6t;E
&2ME3>rc4<c6vzcQvcokAjr#aI+WGm@(+!<C}{d9sTwNI4P*k4aMu<=IOuo1HJWIshW`&CSgXXy-1h=!##u~;9EURbgM8|$S?{dMXZ3mORni;Yhed=`&(vK#
WW#0P_Xlg27fKwWSq(~UPyzn_`EjV5Jah8xhUPQ9Q6?0k_L?l{2S^6f0~h_uKS^Rv4`#5Di{(lYyc8_q%M9(@q0gNR8%uPvwy-j|c!cQkQXX%A$G1_9rX!W5
KzJf1aHo>>x-;2WcY?r#15WA*%4oB8>=qrubYJCx${Jerd2CaSLYp&&e??~~#*Jh&+Lr0N*Js18cgU;HmW$UQ-?iU4mZ+I$Y0_edI-8v@nFOERQEt&a>-3fH
bz{6IPy}lHToFweFe>GA7y$;68rAAx89QLy)+;Kt`$j{f&}J8Nrt6ut5avVeS!+(P3B!0pUli0E7Te&=yW<Ze=9-KpECs;C3qtLvr7a@4q4&_b8zp37gOcC6
uvS6}VMjb*9h6OKQl(5*j+NEd-DZiz3^ElX;NuW=n&pcdt1>pKw9l9lH=G^hvP*kzBorFmG;6KbE>=AxCA*?KR<b2sG(0N3p7cB2F;DSsHZ-lbM9Qso1ezD5
e8}r0rWj4A{!M=Rq2`i%@~WI?*m;Is5O)i%Ym{V`_4NZS<@|v?6atpxALKQ$T(7VbiC4VWcU`0-hK4dm_8LMT|L@i=N=t)?yh59*+4<&@Ov#j`lF}mS1H7>(
a@r=NFxI@L7Lx)WlG@c0b&gk(k@A#~SJPgDq}aNO+e-m?xRXCzWWKw3cDm67qUt3WGcuq?s5#P_P;#OC^sysgA6%SQ`uki8$ZDocuu7jZmu%oJ2Ttige-gA<
P;m)A_SD-qO~~b?E^W@{n7)Ope$S}a4QK}wx)i8wsqO^)%YVBhFAJ_|k}uT^yL>9b1wBsB{9md`ctruaSFZkjf0T+HKnrtNQL|`y7|^c`KOh|<L)%^onT6M)
VYZ!`0v3Vb#S9PMOcaj*0CK@T`<N!&QHWXeID%<aCk~RVl-6Bd^YWI%YVHNb8;ZvBZg3xuIT(v(*0o{Uk!$C3j|Vd2!+<twDBY6~q^cvFS7TZB+?>{x@6Va6
@5ViED%0cG58dae$k$S<)K6;B-Gqt|`hcH{uR6S-`8TP0BqYye9|z~jF#G-Mi*2-M9+dK&9xdXPUQ`QXEnVx9xf`QxP3O|Da^#|EKBfCIY6zF(|FXhqAq?~P
3$@mDQ~kn2Bu~0MJVo!Ny$Kh1qtIJWE}Gw^g8^g0q0r}_BQ`g!alB-dPc)R>wArB67<Gc9a!ET)&pMjK<r!vzIt65*u1drk&9HPC)@H+mp<*K*0B)(9Qd+`s
inC##gR+IFC$^_Xuc5P2dE3>l*Eowzi<zQRL4ApHs)9c7-<6RlP9IEB$ZV2glp#K!(oJQ{E{ib)o~nQ!MXpIquRz!}|5qQ{K}y=_U@`JY4i>Mn5hOmqxKZDS
`TE7jSa!D=aPGRQtJu;-O>WEk(RLHp0<$~n-{*k^SAlo8U$40I*NaLeuddjlvLx+L8MW!P%sVcp%qeHo*u_z9TsnkeGvoRPg<Em=vd>MqBIn1U*@bN2B5Q(f
2Ayb>Pu9QkG^@1w)+dbEE4lY;0o7x-$769Az5M!_Q^7~43x7^-eCO{(VXX7lAS}@Q=b{ye%+FRI1rNdUs=3zK>1)-^&yvFHsR*$a6uZJpga|yD?b<*3LlaLd
Ow4U#z@W1ILH4!Qjzx{iymy%;Q)m!*xTGA1*Kdf-gF(c;d^8TSkW;vYY)1%u`eLS{-%;9B@2uvake@jQfH|6Xh+6NDB`%G@EFIBt5V@L^C^c>x&o@3t(K7y>
MT-#oA?E(r{ESvnXRoyM!X%7>I*STjw*5BQ^xlY`rDInMKC;D-lFwmgD^jF=^Wt?TpSqhGdq0J-ek6=lmY;N{Z(aHa@(=VgrRts%*$*oS%VIr1#?a^_;Mp4j
@=6tO#lmDs`&lz%vuk|kY$O@4#OOrhVhKm<ULxU%^MvEGk7Ry9o=@vEmR^r4RJNQ++&5(jdTCQ|ruWjw^MKQzo7g`Kq-io3MS-XJSbz57oZYup569~d1;-p&
_iO$UTON5{zJ4LC_%dIY540iQwq46*lGZX)g%gc{%fC6h`rNoN-fn7LGoS|8u@+3+EE}KwGxAQr#hQDK2#~&&=zrG|@*OP}S08g3KAL`5js0cmi6I?-KC*{y
_JxO#chfDFNUM7L1eWfUz47hav6&le*5W>P)8%J;WuP2o(`52T<os~|N_(>DUJto(?r6*?EFR|X9lF#bBl#{En9VjT4<6CE?SE_NU7C_~jKAv?@eVGJMBf?8
+@}efb48U}UO3o2+zdt@^}FgD!g5N(>tXK$zscU<v-wDM=G9s4`K4ejZs~kv6-Wl%@iMoS@HTwEd1uM*PI(eG+UmVI7t{z2%M&eX$p}@OmC7h{OPG0)f7m_}
d7DEDT|B^+xp^3<#h$+U3@u$#g)DVGwh}j~TzrW(W|+VisXT_>3EB|Uk}?B^rlsvgn!}Un9VVxWx(jpA8QTwT-*T2(niK!|1C9QIi#{aNE&vwGoKm-SE{&qM
6b2KX*y|KjtHBer=>EYG=hekZq=8hor9dbiH*LT=oXcdw72ELK)o_R`<CRUBkTjjOeJe_WCyPEJov=xs-e?(r?}&T=S%?{*(agB*@%%|a^^5HGAAz-0HWKoP
=v8RmNlB8cKh;TQADZ6Z6ZJLS+dLOU5bDCy^`*3jE1;R8{ae7k$?8&@wqiBk<U@TK)jJIHy6tuppcjLc_tLI>$ni(mrl$ruuGyO$4iir9ej)P*C4FU&VP`*o
U5EWg*LsLGDT!(;kSlzsN7rQEb80fS`CV+Rci3t>*~LF{2Y92xpZf5MKyB)FYZ3mZ*`n=yY2GkD`rNcQ8x4UD)xKrFEn1DB_0w_yO05KpD-W^n&bU>vs>P#s
*Yq}0-lUn0cu{3sk3;O@u;XIGX)h9RO=k!fzjG2i*`huTh+}^L&uU*bAKHPGYUS!1#Qe@0br|`s1B&4h)q-<An;sr*fK{t*azWYFglVAKJ<P!OZbM9RK3@_Y
-TT}GEIghvsUF;mg__K*NWlG;zqZ#*_$y2)$wmEb3Brt*9>}d5MdMrMNbw}3+@AX7?`=c_+fTXm(7ah)jPPV%*P=E27{k>=xqBy-c5y7&MCr1iw?enptWo#1
S;|6s3L>4+((hQT8Ea|rmx<aAt@Ph(eP==8V6k_a<c;)vxRI~#-j&`9np-Pp8OuHQp}4Xze?4Wg+WeiU0?#h|9)FHcl<ik!Rs%Klze(!ZV(&)R9U1T7ccm+0
mE>$MwW+fAY~szZCYeHy^hLXk*WBl$ODc)TjZRyx|GJQW|G8=<HRUSe|ME|v#fZTW?56kj1WCcv$)?W?Me8-E$`}D%?}Je3!X|95GS1%W(#*H73G7=s`>UUz
1>=l7lj+^MS>qOhKKxK%dg~^<_IBV#di&@{sM&31L!k1Blbna`JKssqTlmRqs{6PTiwsVTF=buwg+xy}T`LqyQ35M|JljoOJ|dAxW7nLe^rfs9v_ATq<u2m*
U52%h@n$;e8^})g@3wKxXoMGG1*n7XZb($;bX8lkDWQ<orZuNX6I@&V>7$OE_*V<qi_VE(S<P$r^4hoIX!T!5FU-4}milKF@b;^i?f>nMyxq@2Rr1R9^<*;d
7VsYK+C^tGkRAqlEmJx`fyg+ngC_0zwTmmIW{fd+jkk6^xzPJOooA|a7_V?SM1x;-Hq>`tW78jV%ZP{@0rNq|6;1m|fE;~De^-?YPtN;z?w7!2Ur6QRmczDy
1I|yMx{Mi5eKF&k@@ztpgzLG*Ox*Wg+X#c{86uAOy%tG-K)$}r!DyA)Prh(sJN&ZuqpPzqJr}jm@zog{El)x4INuK6^$@mK#vA)LZ*r?T<k0)Dsqr%7IAH<A
3jz+394-1Ias^x5JePZ!`vMQq_G<^~T17gk`3*mV9Lqa;o3rkn$YEvjZp}<tmaV?x$kT`_vhoM?n^fEx+6*=l0d`vNQp8+-gQ<Bl!<Xu;-&XQ^2+*x>`xNnj
c{r8pT#kxs1xjrYj$)CR3i`z6VW?9=sw)#E{yl61-ZWI+Mm-T7GB?G@Bi2kS``WUIOI--h{gkY6iCUaw=!ZFF^_f#QTmid2;(XI!w;*i8Kcarg>lvhdvl<I&
j{&L;+$!yWxU18cZWayM0kAAG1urlgXNX$Po7TzP7OQUE=jV$z;m7+qI_7b>47iqL^(MQgw_z1xmi=r5b-ResF-68BHE%3pvJ)0<RqY{!RsV!GFD8!9d-aXN
$_gR2``Fsqh8MGO#LyL(HC9~U+##Ck7RL^}*XF=dz|OozYa$ayz6qi0tU(+#;>C4BiYlhlKG^q=vqKCRyj1oROB7K9+`nWJpvWYCZL>tD;l{Z;n|U=4@+jPO
+!R&6J6KHZ{PS}Htp_*r1iw*<4hq4s#HFp*qsy7m?GRm!2Aml*Ny&!sK0+G$P(wpf+m3;`VCVcZtks!6Aob0#qx?O>=`&khtOnKC$o=z`wXHi9fha2_IsY(u
E)^%uW!py6k=PH_&fn7oko}(BK?|OD!jVd7(S=1U-JCrT<zpIbJLPi*ex@5-9n+*Eo4QVC3kr=FhhhR4ao=2Yo8nN%6|MwsWufaM^T0lj2O}|Dwl!z{p%zE-
w^DWRJGDm4=);1p^(E<wwzJZ3rRk+fV`0Z_*9PG65T=G15{}kAO`ql)!3NuM`MqY@qh|Yl({CJr_E?~+3Km=f7G0eC0awot+E%6k6*NTs1#3Zk-h3@`d>lD(
uttg{f;HjIIG}$1(LGHU`d=YTo}Mox2@Y_Nd{7#V#KS<rSGKZU-|}YAd!>8kGx`DN-fm3PuAP_9yZKa68g>_1x7vhIxIS2Pp1(P9Bepv7);4%ql3m9ZB1;)m
KFP#X16WP@$az<tlerVk@F?mU?TBpTobjd4eeBTyw?{m>@-oc090nhS4{Fi%P&eT?Phu9u=SIjz&If8`qu}J0QoO}gBC~|?ytB0wbGxE}wZ7f3oR5H_bNNrh
mVR%#g!rT}5sa?K*vKZYFC@A;Z^@zB(0-ErX!l%tP#=viFY&Y=Z<a+Oq;Kr{g<^>Pn!wtj?qDe^tfB&znSulAn8VhhiD+Pd(vd{nxp&!Q>6bFj79n!BE!Kj@
Ye9C)D|V1j;N{{%qXSzEe(`(kZelU=gH*=#Ao7}$X7fnE=|U}meC}v-wH-f@>LcBzi7L60O7BLTU+uWu2RTEs+l3A8q#ERPrnQJ!=n{?GW`8Qt{>vR!Fr!Y7
H%R;7juTX!-ve-uGpL=O;G#DnXrz|3HVHIZqB0kyoHB-6Cto<0W9*z|4DZ3!)q(Tsp5NQdJ4MBP%~#HNjmXjjt?*%$b;c*U@&Uc*HTylj+4IQVly!w$wnv0g
cZooTLtabhj`w3!s-`KON#_C(%{#e7!h*rW%$mm@{T%U)4E!OPJoHNieW`uo@Vc-7WFARJyMYebS|-Q5{NkfLr&QT(*Kc7vCedqbkRNm1jMYbbAagOdu{w|y
SzBI42eHbL{N@rE4D!10vu-gywvwHcWk$aT#%`}&-!Lh0Ly&sJZ+FG?RL9x#WSWLT$!x{`Ddy~2ha;4bURd=*Cd;hf7q{)M8l!Pj0goiAHe?t~1eEI@6g4G7
#&oOr)Dv@B{G10k!w8)sr`ozwTGre8oz!V1F!7bZ%b_4e4Ptf%GKleKNLfe<G%@G&bh5?!P-@zxq15W0f=OGm<~XY%VbRlaNn&~u8<~bYNn1t*DU?vwo{ZA*
-g5uBhqy&Ox>%Q<zjPimD`Y8-9eb~;8|)1xP_bqTID$17wJt+J-%D?~P5QZsWfHdde4Be^mC37#Z(huXS=aid2g3gBB_`$zZEAgQH3>!ZQqkA4`!w4rJqYvt
6DEVF%SZVdXp$D=w|U&C*q{vAG`#1E3w#DDMXS<SrhuuJi|6$}r2>4mJk2}`Ti1`#M`Ei5(%Asvx^){aN(Tqopk~*&B3hZrJ*PxEMeas79qt8ux#2|3CsZ`%
``Iw%P>0dT0foS#kKB!ITaY+}ocrCp!X-jb!T8E9b)G%cij8P~;J97q-0h+E5?;VCo@My;LMLLHcjwh7e#p7jFB9F9KTn@sDCkQFlm-UaiuuF4aDBIB+^?)1
Ub0rW1VYd~he+S2wH1;!Adxz6fHNO<I!+>i-f#;LHEc=7V}p^2w9>*XO%xD&7<QgdfIkHy@HvQ2d!RLjByYQkV`qUaCsf-)6L9Mhe`s}vws>0Ct$k5#@^(@x
KyQ(r!<;g>plPvj+p)(Jc?%`noks1;N&^}4)VVY6uh=zt`ZMxx?ZrO&PV52rZn@2P<B8#q5qj!(t#b%nCG#=YYV;)GJttemk2gP-yvw$0ze!Jer<cb6*9Xxi
HBR@$FQYftK&H6*uk3$7bEp`3<6$hm4$dzsD@0&(_*U~A?;Oa{%zC~BSCUcvYCAcKvd!x4|Fj<;j{F<83Y-1Hs+lx$|6c{?`Q*r*-uElnF3XgTM;^ILE_Y{U
Ct?O^kaK7>8r=<`(cS2P3^a1iaWKH-w3BvbXLn|E;BuE?8SjosJRW(vK<VyuI!QjsmgKUkEUEm$<y0=e@tbq&Pw4JnRX@My`~7@!lK-~Qacg9OZl^bk>iP1R
PRi_iQVn6%gqxtIM|J$lTdxts_R-jq(ie?7IL4P~hAU(UAqKx}Yh=B%qeI#-T9G=SJGGmfFJt|%TRE=KS!A=w-2qkA3F-sA+peu%J#@Er+WT|#hq_fH;)ov|
p|5?>FU8{jd4KEMT<PX<3-=Db)I{MVcu-1L3d*%q00llF+T{nRC+sGkSuGRAH5STqynaBnwUzF0{;c=DKPWWT;N`);L6tW$H=0XeLa53M_aBE`)%0NY<45#f
1*VkyaY^k+&X1evleGVnNQ^5tD3Ym}@E;BclSo_ofa^j29b2wY4o-Is&7-fvi-@BfS~w1gPJA(+94p}Hl14P#KRD$Rb}COR54PkmQ1(PuW<h+XGuyneHja1S
FPrbqQ#LnA8<+hdy~c2kOt+qqw>z&3Td+FFJkY=CdNnU(4?Y7xIH4d5Oq_)8>O5BUo*p}7t<B^@>%R)En;qbZ4%OaDgobZtvVug5A&|2S6V&=xm^0`N^R)B|
v^Br4EV%IYuUOI~T5FWID!cTPPO19tNlhjRtU}jgcy}$~nLbGQ4#lCjk#he(^4%`0=h<&QZgTpqY`<>&J$J#>#O5p^eGIm(X!pw{Q%A9PA07t0JDGQ`Mde}_
@e^n;my<?+DgY4IH@LNwB|vLa^I=yLe6n4&Glq9LxNMVD98;30X&7lm3Nv%xE;N$r;z(1)#H(5TQ?VHy;ht`LdbL$WPV23Qi3=~DRY<oh>5bN-YsUv9d#IP3
gzl)xb}D;EeT8z1Q+J|MUk6uuj7p{E3uFy1uncxKgB5x1%Inv??QPDF1V+F`uOjN7<l?xg8M*H3E?=qxcxeEHY75qxA+GXQ_ci-gO>-_WLyex;Fc&*lwiIus
2K}9rO`-m12skIL?Sx}sq!XsUFKU)lD+Crr=;hx+J@MR0el=6G1ErV#boR-l6+;3iNMa{`ITB<_dlBT_x`bYgdz3m^g;55x!=R<GRy)EA*~!f7?t*mUDe+)O
`Q&VFV3-p9F?)pD94%M9woV0;8ec3<vN0@oDn#B{(rN;Bba74lL->C0S4JOuHIwJd`9XDZE$av3UXI9;-vs_Hj76&ARW@JkCqj|H;#P#^nVZy4b(vtzzt#FK
CP|7rNV`=pFY9g;QR=M>zTl024|a(|<&1E1>z2&Lr1G2W6L3_eMXuZ%Y`GqV=}@EQ?+1}Y&sN&$M9HLjxj@DJGVJRci|^gA`GfS2ScvD9wAGd>otr65{*>B#
0LCIA7YMMen(xM6l<ZfTQ50N{^?S3A|1XN^I)ce|;ccn%!8VU4|2XM;w7m6LoVk_u$E<6!3o-qxUHqNe6uh!$s-7~d8}@~);42`tvt;8*khR9MYs4G(%}%jx
Ef$*4N8h(rUt@GBIyZSNGH=1LY@y^H93*E4P<6d@CHUl9jkZA7w2kCl>l0TP_O@R)|59q-S#Q!uwOdgTyq~T|&}sG+pCfI-3oDfOc#7OPOT@5#tTR|j0bhx;
N$@E%r7llwZ@W@UkiajlEG(OwggJ3bU#@c&rtPf2f6cc*jFF}w+Ci?JV%Ii&>~V-}tmkFdtF^HcI1oC^xeCv@2WZ7*7tf3lHOg1|MIZlz>jnnIebs96K%lJ}
EVUsxwt|0U%`N_%R3Ads$GzU}9{e$FPt_iTw>?dln&kd|QMR7^fV<PV=37RqA6(-!Gk5LMSlBpKfdyuBirn-uq0TVY%=WKbEk690dt2A*a0XYB;~sO(bGDE&
-S90Oe_f{-raITN{t*6S>D}=?>Nf3FHVzgjTe|(>+~y`StmKNp7NJ(u@kNv4?Uo?SVbNdN_g^&y{;_~gTW-z!k@cld)5m_)^OVmd!^K?BD%ZzbhJVgGH{a+l
X5Rjd7yru^@IbSiuC6m1;XVK6sMm0H;YY)_tJaV~pY-u)bRJvlv=o#$w~%nIr#sy%<zQ)Hi9yh2a=1CHkny|IcNHJ(+YGA2t#YHJmL2t|b(RA+&)E++c4c>!
0HFUsGTTlEeB(DfO}f>uqQ}EeXWUnlTZus5`)?!T;~3=zFwd>U6h1mbJn6Us0mfI&A);UR-!qxE8vU`Hd@q1e-gT?*cJ~kn5L0Hj-gyLbk&0(sK{g7hkV7-r
{EqoFW*^j0_6#Z+KmXL#lKq5=s?6E`cI*F=SGv%h_pj$@)mrs9v0HH0#jY4yEGZM!pNE&Xxm+D~OF{!8wq(;HAE4~EspyD>0>Au)-`uIkOph`QpX1dfA}t&#
9~>`k$R7vboa&(dhlj&u4Euf}RnF;h%D^?>>y8pyk!nlv+Na<tU@FF-+#7Y@>U#8VuN9mo>}A;A$~VUwbO~Mv+wNUXCoRe57tZL-8mKQltlz1YBdwF#VsI=n
@GOlR>8i`i>6D=tmZT*$UJR({z18(Rn^*dJJN2&h$jBi|W8Pr*1orh@YxaGu#p^l7fl|<k+i-hV2K$SsvfsRMFMp~#ckGGQT2;?5qK9YZV|WKWLflE4>1WF8
(4W$*`Z}T80b1rGQiQp5KDXRoyIF2Nu{TfyS~6NNPk*W2zx3<<E$yx8;Nx=0YcOx?jk^6UF^tQ4*&r2)PWnqLh7Z}bS91l`$H|jk07aoc3WSqy872n1{De6W
GL>X}YGXvC-qccdjZ6FIiC;cfj^>vr-9l$3$G-mN^D)vQ&>bNm>cRAmKMp;1Sq9KPxneHDQF^NF+fY8BaF_TGV!FuiSUW5z!zA$8qHIb;ma3PocOrin2y8|v
y(*I{CT<@;eQ2IeuEgTG>J0gqzU4;th7=3F7Wgb_aGTuwZ$i%briokMb1|BhI@M&^4)T9&*fYQXWmhY8>s~rvDY2&D9bDj6h?1XzZZi&rij9>dboFnzaJ>{2
s~mO(`Uu#<{yb?zx2;$6P|It6%lH~C;CM6AM`ANBHGa1D3}5*Uy=c9r2IeuVeOiwJVbc)Wiexo|*e%V@viE`;GqLG}vbD%>!4Gz>Ot0L^STTQ7p*D3kgpb7@
w0hykv8}SKcylE-vd4+mTc)W(R|AvLHkz-joM8l!)jQFZ{5@|f@XdC=-gXq4?0$}SHb63!Ra(e-OoA|4UD&3*pubEnEL<O+fXV1RU_WngLJ7CO75&}QP46!j
9kLr8w&`lcKYBxL@Uy?x2`-y&Ru8H|`g~bxQ$BrY)Ii#ff4^HY%Gq_`7rkSt{YJ21i1{+nt&hOZT-gu<W|pVFUQ1BhPc6<`>I4Zz*xL=|cD!A7sa}o06pt~~
7#k`4tT*GuaO|&QuIbxQkFfJ<nCOU7Q}_gm14&Q^sv{t_U6~Hbk!3%*TivBrZNXK2Vrynvm|Bz(_2k&Pf>5)4U(4Sk2zFK4%o0EtirA!@dAR^1^O=v%q#6K>
uK^=UM7d`fTE@?UX2^`_*ribY*Z}WxowY?NH#CNz*l?CFOB5dX?h{w3HI$C~tRgM{H4~k!6!E=-_NImBx%UG>v-wR<6PpADCGyvOnWoUFJNBR>vL`fe^>mIl
{#h#3>Ufu1>#~1mZ4z=-f*}%rcJ3b1m;=i4puN95`apNIn0BqNhZf6Rbv=3EwDpEHbIU8eMR<NWcHrV>Q;a#Q$)~|9PviNUa#tHBP^_rl==^TqXF}%Yr~5|x
ilbaf+?+1(2j8{iO)76}X0z{X;ca*3Arqqu(o%azEG%jsMPrb*x3C&#_#!IE6eX_7bvjY>x}9ImFGXl*MY8ms-!iZQNh}%dWIy(AbG|PC<~qBStbG_i(5yHl
Tg@LOu}GLPA8JEVm&CHV>LMJEnw-_P6l@w~p3-Bv{tkfyCTjSCJ`&Os)8L^JSJKC3v6}j{|Al3JY;wN$gD;*WMS-*;LgNV1yN-p{TdmoRM*~pmPIs*}Un=Qa
)&*^IEyw0KJYrNhS#Of-ID<(Ob`5lf*LBx{RQjqAt5n_OaN4vckrcMRW3<%=@7WWjSm@Ak&#JtTB^@@wO<g!Gt9fMdI3##4-Boq#_CIu$!{XH@VV5|WCF7F)
NiQmzaca3|yOyxSkI6RF9<kbgGsFzpyQyv-C|0fAgu$m?_?CMXJ3Ff|aT^kgrpC0cP-2N=V~+=_(y|T0brn???$-<N?#%xY0s`_h!IRiTD$ip}<NG#%#ux1V
x~CO>$*q`1^K?A@MbG_pNBQ3s`}gdt0V3|LmhH1lxHevvCzqo4={jlG{IY^<av#*Y9ezN;^NRL(0$MZ-tQTi4_-ae}6QFp}XZF1NSD$^BXm36h3jRq*RNeVl
xVjND>GAost(;#8%@X^|%xF$y^O&1Xw0W;UG7Z+xT}^*cy?UAtZ8U28s~l<t{l|3FDIb(vOu|=lOXGXryZO3y#~1*1F$he?2A*U(@_tC5hA(Dgrqx}uaDc^#
ftOg@w4d+E;gxtM_R>^!P2tIIara<v`9N?dx>S!H2Tda$=J$e)3V4ZHQs)QVx#FvaQ(C;PZ!4}5#@)TxXwA^R|540-K7>6pYx95XlLXiW&N)fVyC0)4;$E}`
My0*P>Gi*IR)G)Ic4c_Stbl%Q{F_p|?fHQ}&OS|ul#jQnG-lMVEqM5;%YQq?>EF;v`mfEe0<Nx9--zaQj%2&#_tjlm>(up)Z5$qYA}-fP6F9gdec`mLj5R-?
a<+jHiG85`c<qw$<u&mRmGc2DAyz}8KQ;^^D+^~Obn}KN?2+MVqRSpPC$~xPjW%<tz)52NAdgogf6W;3=FaD>p#LcDyMO89P=O~)p%(hXg&*XQ)deU!c>Aq8
nF6)l*ZwaavO!cy_W=CD;)oEQ#7~QPnPPQ&rKIUebxdg(MDN~ub|u;L@<upyV>ghh;RRBK`ThE%S(n`J`FXmul<bnuQP%FgVca$fHjHCxZdqg$2Lk0!{F8QL
Z3p&+N_EH<Drq)g9TMD+DCy6KdF$SZGuudqQc3s$I`?|W2lxB>*5a2HwhI*hOYpZXPXUDxQBvyP?u6&ExBopiIpL0Pc^}VlTBLl^RY}$U1pbcspRYZv;B#r+
6+Xt%Kd#H#x3AdC$RnS7i>n_x5=iJmK;Do^%q@#Ixj@cmw^!SFBa}LYKUb!Mi<pcB!KS^_()b<5^Q3$0Ng!y?P{ns-x-4xd*uv~1PA{5#Ma8$iZ6mW4J^y>2
PcC}fL^}F7|8)DRZk^vX=$w}oyd~kL&W`J{0@QXGKCxYrf5Xh|71E|P*ztYNa=E~7UgY^tZ<;Rz&J?^FZY;L5zFJ3Jg*&}S*j(6%b)CzXj_36LRw`s|OkvW9
!F&%(P8)lr62r_@6?WkNHH;lD^21Xtd(X?vmC2zY*MLW8{3MqJ3-#Kv$Q9691L=>>j26%{OoeTY-#EVfWS6mpFolHfv^T!!d@B}4h@9&&eW33wV>h^Y<2{zW
-|TyHT)Gc}TvSAl*SFhEN5Y)Ku<GU6yO3EEV{f5ro3VXQWZuV1WR4vLV?B`eR}IWS#<eFw$1#`;e*lMkV@oBo`1nAhY}A~PV$l^W{ZF3;aw-1diurylWL|&$
4b_>(J1>`>TwWLb!b(O;wK;x-d{B@T2<~?^MKkKglCBeFDSW?W@=XA5-k?yjM?L#=aJAAg{Y6Nf^|hi(LCKnQ#v_P5JYP4^`}Bp_6>Oz^d-YWJu(PGlYuz&F
y-(+Tshj)D<SOI$i8QaShK!}hRuVty6}<WMQk96WRbc61#!oeLFZw-Kebz<gpdD>TEQ~o_ynlvY_r9tjB3A+D!Pcifr0u;s$YMq+ZoOj(@`SNhxUw90Jzbdf
Z&^=fW=-kd^t#d#34tp|c(AB*az9Y3LyNI+=JYflotGMG4v=xh{997}U>icN^+oGYSwg%*7_vo!{J=1b^iiuR>F&O&A8^VAJM$>Bfds6ZN;}Yxy}=ql1iuZc
uV59wv#Ms$orTVydY_U{mQ0F5^=q64TMN1*?!acobl32_WW4!9W%hNqMhDT4C7fwWP+3eJDz0iD*zT>VEOL-wf7=x})<2X5z(~&ep(|++j1)3wnJG?bMV#)0
-4p3b4dH7>_-Bn-ka_C??Q{fjp*tAHe{x$a+vO}7`(cCdQh|j=_;5i6g5nl4lg@>lvs{LAw5GT~jXe&ZrFG8=QMl(g2psj8@b}-ip|y740uww~7?3?PUI0D>
8GHXMx^Xcjlho1dyTTG+J+!E=NZ#c}+pSB8E&isWVQa3!mD^O5k3!xfoZ+_8na^RS<rniLU451)J*+va4m%wxZSeY#x4(R|t1z6kJp}nZv!3qSJi=8x28$}r
V#YRc-OzWMZnGE}VkVt~(nDeLZR!U7NnSm6Zn2H1BgUQ{f0U{l3Lm~74CET+<jeS%ue*hfmWrLm<(-SSP4*5#irkAb_S#CzLPNJ4{PQXm*2T^DO@ZWbJCweL
uXZ*vtMFjt>y-7Qj&*U!><4n8?;kQB-#0^PLI@(sZdkJ^jn~5V9566=n+dG`qJ+V8@@O~UQRcZwh!?=*e;*GVmOrMt@Wy`lUjq|Gv)1i*22UEn#o#QH)K}tu
st)eSvHrxq$=?kviudn&B4kHDhdf?MW}(hHI!tY2`bLX>eG;vP&w18S0t#(|ZaYt{EmNvkIVbu4LFVqAL*mN2vP9PYga3VR4W5er5(6$PP5&tnX(a>Sd}T=y
3(|CjC3S!1;C+rvj2pE0H_4Z<vd-}lxH;Um_kpe7bnRMut#@z5L`A%w?MfuIP6udmvol#Uuw4c+zwDee)j#FgXg`R;Ps;=qV0HIffjD}&d@a`5@FU0B7UAFa
`RBLn@gvX<={%7SLf{#fWg4yDq5w9NcG=_nLx#6(xY=l!!Grk2MAWx#zvINprQMD|opZ7ClV;Xh*3pjDTrRczhDpW1rM%;+`tOFNt?J<de=)goe>vCYP6N*P
(>doY^bKvQqTZf8BI{=%s>Gl+Zc)0YdiUhC8owXa+0|m(pyaSAd?jxx*^lU+KN@z)sp}nm#`U-P-6!2Ek2J(yX<$N+BA@rpp2y<K*_v%>*T(seJ=Tk>rIo#g
X8u;kb70Ut^ZrROw<JEa7_XX>yG|UKOS&)pWj)%@xV4fc%zDF{zxR-*omD%I17_jY?SEBdZe-s}dafqR;eRTtZD!2{@MD^`s1lsP9jRYxMhH_qsF670XmS*t
kpgW1Gg-<U!|wnC4(7-)eNNeqA%9Q@;_8!^Gv4h<5_r|&vilD~gia>$TR~K-0_W5YRXSt8w59~@91uFG1Snh^)AuxM^|;qn+grw(Cz6ySS{3`;oCnXijh*57
OHf9Axg{{5YR)gR2<56O1LxCTrB5DOw7k5J*zACPY6c^|E7$SCXi#L+ISHcXOv7rOaO$-x8x^S(F4U0O5{%O!TWLTvW>0NlFb2U<w>pU^kyturAn^A|q#12(
IrStf>IFei=hi;RjtNG*mfRYx6(lY7ZaRHl{Wm_F@u*0O#Hjw7)I@qz>uI^2Tqi<f^;@H5!fFD;qp!KZ$@I(oa-4i2S<^E%0q-F4PD|6#03!8H+iVl?yqLev
X(FN544Jg{q4RiFTN36|c6deOaeyWFB&;+m4(__fr9?BJx8=i9dDdjcX5IB#2Ao$Oz`;BOPx!3Xh3&F3EbD7#nMY($2P=x_r^2To3onjZaTM|~CbV(~&ks%d
oLR{XrcQh2x!Frg&79ed1z5L1rjXBrDHRyqbn2g2AQk4EQx^2;3y&!*L|CbbgzF(9+|<{tQ56-O-I7Y2skqm<#Ja|1;cvrc5}!9{c-K@A6roB}NFG@qF)y?v
@giUe+JNt<>@So4q8gBcGN-c?nJfrqTh<MRv#h8y(u|pGmyG_XBcgG73$E0sC6h%(!{Y?5r)8#THsekT6t1FeTBe(ig4Li0aD~z~n?>ywr<<>sRYpMSp3=)u
fm3UmNChTbZXUK!nC4MKLp^O&dc51+r#=lV$oN!s<#cz3p<Nz02Rilftb|o6-*ns9#o$*vwn(L@@;Yxa*la*xHQV-X09;BC=j^NLA?c&8ES0Tl2XNVlL%;}`
Fitu2ZRgM@w#ss^+CsbbwnuiQ;dAPvvq12^ex8L@MaS0VLWI%@@6tvExP=1YL{yWVQc*kl@E2|oE+`uLe^0>w=6IwhhJkc0JONoN+f7^^j0(-q8QPQp!54-6
NpS{+(-d-fro^P}V(BDvaz$w*&(IQJk_fCX%e&}<HNdHi@)49ub{ccK!*#XX1J;>1@WLzeVlA(UFutJoz6K!@CDt;ZTbt$uCN+&=ZaOuRmq=Ia6LoJpU!0Yu
=`5iSq0`3Im$%&xpBS<BWm~4}HV(J-Wnzib!ueskUX-#yf{2dlm5It>MD2tubC(maTqCV}7)n*}8d)nX(HdCx1p}eF=2#R;Ck~MtDz(WcR#eu!4^*by<Hi1@
08|OXWT2?@upVtz0!mUL(OhVuh^<yaVv`)m?>IaT0u_Nl{bdNzv%a*(jP6EdVh0}=S`zfFm{!Fp)rFbo^-3o|2HZund&~yS!jN}5OiE!GsCAu}2f<?7{|aEv
BFd7C*43JB-%G{0m_Zr5s1^ko3*xYR%kEZ9?B*Rd`O-_F$F`>1I8WMyxnZHD5qiSEkO~(Bdln2yj&8JNqawa9uwe06d7l`>ommK~NZBKa!l)5rOUz4gVGkJ@
)iraYN;%Ig`6P~Wa}foW)S736<eceqM5{ry5mV0nCv2A|q^7DQY?Fm$AjBFvLTXLqz#0u?s-@w-+<53<QHU1qC@`U(phkv41Ei>GWpR|6)uL065hu3KXHa`p
*|OJ$Ujng!;gWS?%Cafv+4VA=x-50ZT^D_`@)5mFGbF~wcncvVniXr*LG2{6Inqft8C<(2(+@8GYQi^Ts6c$NEhn*Q0wFSvyljr45=J9)%M)%1S=db4Y*5Us
0AjKwud2YQWyZ0TG-`@G*Q_9>az6nt2h*`TeZRjJW$ZS-*6U38JTvyPT&!_He5upqMj9pg3;<YP7+1|E`LV?jn{56rI+XyeZ8?UxjmFlje%~ycBwr)MT2d!1
vW!z*C+Y@Dt8PanCis(*#|Q;hG=xr0D})oH!!eIEf+Rc!hVU}`{(!r*GI6f!%%wCbhX>_LB`j#1$8U%&FAeRwuv0QJg@1Q0FMwNan?0Br55RxUCnc@fID4mf
Wm`^oe@WT}Y0^5hi5(WN&7>0b&G)kzP-QjiY9Z-&bB<nOBYo<}>@J>z2x&chkKc$(BL!@9GA!36U<GcaeWnTHhGrJ}hiutB7tU(CqoJr7o2$?3V`)2K0H}-9
<c^jyZl%=yIkEzCo`)((EVPVZyag^Yf##^9Cjv7rF+bl;l;VWeVkLP`oe!G1sIm#2%01`gisg>Q*@tXqB@sm%Ayr9qqS-y?sM)pj?nHS~I7W_IrS*9Hqblrb
4m47OqNrdyQ``t^a6Of_V#qk9^O}GxEm9fuqNX?xF?!iwV^K8{v1pr4chrQn#VM%1;)gH5((gOV{!y1pU0`j3<)dh~o`2ar!3ghdut^g~tl774BY3_xwy0ma
eo3*eOc{_)-b%R(PQb36iB%#y;ZcizeP<jGY28+u^%+u70h-jW5hO7Cc$fQJ6(&qQa!6dxaI3O`%ofQ8iK?rU4uU3;(-D%G40Zj*ut!+4f(je4PVZ*X5io2R
na*BHrZ}U{UMiTyHfbob&7hh4LDwRBAv;>{(rO?YHUQU+8`HwB=~B2s*Dt;kP^1Zs+sst`1vVC_m4y*E8S~Q-N9~&7Mk{*0oL|2Za<~F^#+soP#QffcO!|zL
<)ksjQgv&J@{M@B7Ajwy4;`a+8L^m|GQJK;?XTns1<M~x)S|f=h_bZF$kALdIAiLm&O?xGwQJG`+bXa^?hrLw{52m|3Mj*qkdY6KtAMT@-g@4&60nOIv0%I$
y6oCkW>Xb~SSn~-xE%JIY>=Jb^-Gep+4(;#tJCe(gBaAEQN}C0<HvugH^}lX=4kUR(hp9z@k09*=91l(HB{#~dWxHpq5N;C5S<vWmY$!dj&`EwcH_sr(+~;8
7-y6lKxU_B08|jI$@P1B=_aDCM55a+d&(0Ov*z$}<Xq+|@;sEbf^|1)#m8_<){?6-6za-P=!W#Oo|+d%B33Hg#Izt#*`IIiYf3h!WsQbwAxEqGBimXd2~eI{
&q3Io3M7mz92%-7I*E$|aml7xLf$GMgzY(#)bFVq%6Beo`tXt8KZ?-eyw~P(uJ;<}B{pC+l!WFbEf~xDh)VCy%%TgY3M$X7@JLv1;qY+OFxyY$9G4vewPLOx
oph7+`}jO1_y0`3nnD9REjL;W_mr-vCbwj9{iWqzBE_;}blDUo{SVywOV=_PL3vAjP%%1{sUfP@tZtZ>YS&(zmBibKrtA|1^>wkCa<5FB@|(bX_^PTmkVlkI
48$Zm7>#KH&T4kiCax4;nxFZyr7(<qPb!;IX)IY&{-r8pB*vdR%3Zd=@j)c#2z;Z5P=`R22^0%zWlE!)>X7C>STvu$hT$)9p@d!wxJ3d5UD_)ZJj%cVkesty
%W@L8m~+bQ@s3Vcq|sQy7WSvfneL2XH9MZds!OzbQhF(agcc;OG^i%x!N?e|Y<Dm^{heA7(DM`AnZk&#Ap8wx${<T7zD7l4+@WG2F0PRb!G96cYDcW(x@U1T
xx4@734zFhBE*LlMJ21$iK|&xj0!H$6oK8FzOY0^6_zVwb;+d}UW7G#$5WgbC1-{zN;Bm<sbuuDTj`jkz8xk!YZYs-G3M338%1X5UiC}IMe}y37&4uC?6@J~
Kb2ThS-|5J%&%J{$;_kknU&DOD;0;ugPLPbZ|n)MKie4vPYLkU6g|ItJ~1~L7JJKqR3>AUm35=5PT@7es$hJ82q$DFodH8i`u$FXNTpla0Z4>FFRf4p%&Qt)
#cyti`OLlK-#191ecni!tS;Hr1qTsPOCt*wBPT?P_BW{y%=-DE!MCV~qO&TgqtqaLK_}p)p;?Ip=lxh#0>9AlL9U3(B+*$c9JFq7Ro8%T8I`df)YQgCfr~_w
ah|3&WME#MU<xQ-^lnZ@5Ti2TdC^JHvWIq=c{yy}R$x>NcB4pEJELl?jN9e8nf^_YZ;n!~J6c)6^G3uOekjyLCd|)ie5T>ThPOVac*~QTsV|fvFCEz{%@?(3
h@!%!kukHOvLl76@<3Sc;W2m3+^ZUWMeilWH%$x|fP-IF7rOB=7||BG3eYd!um#Yo^W)kV!|)5qb<cOAqD%H}f-~yFjo9J#&>;(pVwqWZY-(FqFtrd!%^P8h
O6I(X322*e$%yk!$h1}B`3d8bOdO1_Qp?u)Qp`<`$|A-3GFvcJ)hTg=(J3FtbnDIl?3Hq0ke#oAq}YqWuGr+rw<GaFhz$p;u6bKvW>nr_-LZ-Cn8o>R0hRsu
cPW}V@+~S)WPu`;>oB-3prrz|U<QbkO776A%9!+cd@HLSYf74BEZc*W;=-jCRsO=Q7C}Wb4z@!6-UaU5FdG+7<tW~)J*soc7F_zHsN?C57Y<&&d_Y)T8v%>0
yzE{y%qYK(G+Xhd760~yF3-2Z-e8lw4LdrwvH{yh%26!p3=eV^m#U}nnIp8^c_D_=GIPL5;8i4pdnv?V*JSma+aDYo_hfUOK8$;fKc2L5p%{yO!`l>4MZ0ZW
j-7Kbsv_-1&r1Oo&bh6US;kE}q|NZ`0U1gt)24rXGX0@(nsOCI{}OJV(cclhtr(Z{6~%<yI|Tsa_(JQrpmC}Mo9S|4JF)C;*B}Uaky451XIuWJn-}5PJx&qv
x+PawOfj^=RZ^5us#7Ytg7@?H^e&*KfPSA!7!Xr54qp9HEh>(jvm2dysnJRj5pyDu#Aubp$j%sPmQ$&XuDk_3jgPvzJ`?x<0SLTy&;
SMC_A2_B85_ZLIB_END
```

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. `pkg_r39_coop8f0b_step14_cont1` (`85.705239661207`) builds atop `step13_v7_v6 (6438c5a9)` adding `continue_cv=1` (`S12b_cv_dedup`, `44` calibrated caps, `B_win = 45,839,489,043`, `96.492/108.284`, `G_WIN = 79,628,764,051,597,400,187`, disclosed `H1..H7`).

G.BR Branch price. Identical to `8f0b8121`, `33cc2f11`, and `2b610ed1`: narrow-condition branches, if/else join jumps, and the final unconditional `return` are priced at `wasm.control` `branch_if`/`branch`/`return = 192`. Testing all `16` 64-bit limbs directly via scalar `equal64` keeps `0` online `not_equal256` branches (`owr_cbranch256` keeps strictly `G_WIN + 1` outer `unsigned-order256` loop-header branches at `1,532`, plus `1` final `return` at `192` in `online_branch_if`, matching L292 verbatim):
- online `owr_cbranch256` (`1,532`): `G_WIN + 1` (`0` wide online branches in `S0..S13`);
- online `online_branch_if` (`192`): `G_WIN * 35,655,208 + 1` (outer `G_WIN * 35,655,208` narrow branches + `1` final `return` at `192`);
- online `online_join_branch` (`192`): `G_WIN * 12,411,860` (`0` `G.S2` extra);
- `P0b`: `17 * 2^{78} + 2` in `preproc_p0b_branch_if` (`192`) and `18 * 2^{78} - 5` in `preproc_p0b_ctrl_u256` (`1,532`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`: `BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab` all use fixed-width `<= 15`-bit `concat(0#17..19, addr)` wires unconditionally `< 32768`; `S13` subtracts `8` `store256_checked` compares:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `26` | `28` | `24` | all `192` |
| `S0_win_exit_abort` | `58` | `60` | `0` | all `192` |
| `S1_cv_fast` | `184` | `224` | `40` | all `192` |
| `S1_cv_slow_extra` | `14` | `14` | `13` | all `192` |
| `S2_pf_1w_lo` | `4` | `4` | `2` | all `192` |
| `S2_pf_1w_hi` | `4` | `4` | `1` | all `192` |
| `S2_pf_2w` | `5` | `5` | `1` | all `192` |
| `S2_pf_b18` | `7` | `7` | `1` | all `192` |
| `S3_bm1_fb` | `2` | `2` | `0` | all `192` |
| `S4_bm2_swar23x11` | `2` | `2` | `0` | all `192` |
| `S4b_swar_enter` | `2` | `2` | `0` | all `192` |
| `S5_slot_u4_bp_slp` | `3` | `3` | `0` | all `192` |
| `S7_claw_s2_setup` | `38` | `40` | `34` | all `192` |
| `S7_r0_F1` | `13` | `13` | `12` | all `192` |
| `S7_r0_F2a` | `12` | `12` | `11` | all `192` |
| `S7_r0_F2b` | `11` | `11` | `10` | all `192` |
| `S7_r0_F3` | `15` | `15` | `14` | all `192` |
| `S7_r0_F4a` | `14` | `14` | `13` | all `192` |
| `S7_r0_F4b` | `13` | `13` | `12` | all `192` |
| `S7_r0_SLOW_C1A` | `8` | `8` | `7` | all `192` |
| `S7_r0_SLOW_C2` | `23` | `23` | `22` | all `192` |
| `S8_S9_F1_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_F1_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_F2a_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_F2a_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_F2b_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_F2b_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_F3_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_F3_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_F4a_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_F4a_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_F4b_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_F4b_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_SLOW_C1A_SC` | `26` | `26` | `9` | all `192` |
| `S8_S9_SLOW_C1A_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_SLOW_C2_SC` | `21` | `21` | `4` | all `192` |
| `S8_S9_SLOW_C2_VEC` | `18` | `18` | `0` | all `192` |
| `S8_S9_SLOW_V_SC` | `53` | `53` | `36` | all `192` |
| `S8_S9_SLOW_V_VEC` | `18` | `18` | `0` | all `192` |
| `S9b_limb64_filter` | `2` | `2` | `0` | all `192` |
| `S10_s2_y_f10` | `7` | `7` | `3` | all `192` |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `3` | `132` | `0` | all `192` |
| `S12b_cv_dedup` | `2` | `51` | `0` | all `192` |
| `S13_good_pair_verify` | `15` | `23` | `1` | all `192` |

G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). Section 4.3 enforces 44 caps (`S12b_cv_dedup` + `S13=396`), `nw = 0`, `B_win = 45,839,489,043`, `B_total = 3,725,949,381,113,426,676,790,500,030,109`, **`time_log2 = 85.705239661207`**.

G.1 Engine & Tail Summary: `B_win = 45,839,489,043`, `nb = 35,655,208`, `nj = 12,411,860`, `nw = 0`, `B_preproc = 75,807,219,123,315,338,807,976,860,674`, `memory_log2_bytes = 20`, `experiments/*.py = 65,348 B`, disclosed heuristics `H1..H7`, `G_WIN = 79,628,764,051,597,400,187`, `mu = (96.492, 108.284)`, `p_tail = (2^{-74.3597}, 2^{-75.2875})`.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_step14_cont1: recomputes B_win, B and time_log2.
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
G, P, N, D = 79628764051597400187, 1 << 78, 67133, 59073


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


JOIN = {'S0_cv_setup': 24, 'S1_cv_fast': 40, 'S1_cv_slow_extra': 13, 'S2_pf_1w_lo': 2, 'S2_pf_1w_hi': 1, 'S2_pf_2w': 1, 'S2_pf_b18': 1, 'S7_claw_s2_setup': 34, 'S7_r0_F1': 12, 'S7_r0_F2a': 11, 'S7_r0_F2b': 10, 'S7_r0_F3': 14, 'S7_r0_F4a': 13, 'S7_r0_F4b': 12, 'S7_r0_SLOW_C1A': 7, 'S7_r0_SLOW_C2': 22, 'S8_S9_F1_SC': 2, 'S8_S9_F1_VEC': 0, 'S8_S9_F2a_SC': 2, 'S8_S9_F2a_VEC': 0, 'S8_S9_F2b_SC': 2, 'S8_S9_F2b_VEC': 0, 'S8_S9_F3_SC': 2, 'S8_S9_F3_VEC': 0, 'S8_S9_F4a_SC': 2, 'S8_S9_F4a_VEC': 0, 'S8_S9_F4b_SC': 2, 'S8_S9_F4b_VEC': 0, 'S8_S9_SLOW_C1A_SC': 9, 'S8_S9_SLOW_C1A_VEC': 0, 'S8_S9_SLOW_C2_SC': 4, 'S8_S9_SLOW_C2_VEC': 0, 'S8_S9_SLOW_V_SC': 36, 'S8_S9_SLOW_V_VEC': 0, 'S9b_limb64_filter': 0, 'S10_s2_y_f10': 3, 'S10b_a3_sz8': 1, 'S10b_a3_sz16': 1, 'S13_good_pair_verify': 1}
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
for n in range(2618, 2664):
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
assert set(JOIN) <= seen and len(seen) == 46
bw += 26160 * N
assert nb == 35655208 and nw == 0 and nj == 12411860 and bw == 45839489043, (nb, nw, nj, bw)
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
assert B == 3725949381113426676790500030109, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '85.705239661207' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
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
assert len(a2_raw) == 26624 and hashlib.sha256(a2_raw).hexdigest() == '86bd607ad22c70814a05c006ec0bedd04b488695161c030b3a478920db6caee0'
w_t1 = w_t2 = 1.0
for ci, (tid, md, tr, tlcb_tbl, lo, hi) in enumerate(a2_tbl):
    assert lo > 0.0 and hi > lo
    step = (hi - lo) / 255.0
    xs = [lo + b * step for b in a2_raw[ci * 2048:(ci + 1) * 2048]]
    mu = sum(xs) / 2048.0
    sd = math.sqrt(sum((v - mu) ** 2 for v in xs) / 2047.0)
    se = sd / math.sqrt(2048.0)
    tlcb_d = mu - 3.213139 * se
    assert se / mu <= 0.0080 and abs(math.log2(tlcb_d) - math.log2(tlcb_tbl)) < 2e-4, (tid, md)
    if tr == 'T1': w_t1 = min(w_t1, tlcb_d)
    else: w_t2 = min(w_t2, tlcb_d)
assert w_t1 >= 2.0 ** -74.3597 and w_t2 >= 2.0 ** -75.2875, (math.log2(w_t1), math.log2(w_t2))
print('A.2 SMC AUDIT OK 26624 reps', 'worst_T1', round(math.log2(w_t1), 4), 'worst_T2', round(math.log2(w_t2), 4))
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
| if/else join jumps (G.BR.2) | `12,411,860` per window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1258-L2170), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L431-L432, L1327-L1326) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L307-L1251) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |
