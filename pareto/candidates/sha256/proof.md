# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Step-13 `bad8` + Scalar-`CSB` + `S7_r0` Lockstep Stack (`time_log2 = 85.993259585623`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This pure-algebraic derivative (`pkg_r39_coop8f0b_step13_opt`) breaks **`< 86.00`** atop live review `#1` **`33cc2f11`** (`step12_opt`, previous `86.096720681040`), `2b610ed1` (`86.170990988744`), and `c6cf8125` (`86.353613101938`) via **4 deterministic bit-exact reductions**: **(1) `bad8` deferred `z12/z13/u30/u31` + `u23/u24` cancel & `u22^u24` CSE + direct 16-limb `equal64` (`0` `hit256_nz_u32`) + `S9b_limb64_filter` + 1-bit `y[30..31]` recovery; (2) Normalized `CSB_MASK[88]` (`2,816 B`) with exact `81.6%` scalar-`csb` specialization (`S8_S9_<arm>_SC/VEC`), deleting `CSB_MASK` loads and vector `c12/c13/c14` muxing on `SC` calls; (3) Full Stage-2 `S7_r0_<arm>` lockstep hoisting all `r0_0/r0_1` scalar branches once per `S7` call across `nb in {1..4}`; and (4) `S2_pf_1w_lo/hi` split + `ucomp8`/`ucomp16` narrowing (`306/303 select1`)**, preserving exact `H1, H2, H4, H5, H6` (`ZERO H7`), `experiments/*.py` (`65,518 B`), and Appendix `A.1/A.2`. At **`time_log2 = 85.993259585623`** (`B_win = 45,564,083,685` vs `49,009,079,012`, **`-3,444,995,327` gates/SW = `-0.103461` bits** vs `33cc2f11`, **`-6,074,857,127` g/SW = `-0.177731` bits** vs `2b610ed1`, **`-13,147,458,643` g/SW = `-0.360354` bits** vs `c6cf8125`), complete freestanding GCC `-Os -mavx2` peak memory stays **`1,043,452 B <= 2^20 B` (`5,124 B = 5.00 KiB` headroom)**:
1. **`bad8` Deferred `z12/z13/u30/u31` + Direct 16-Limb `equal64` (`S9b_limb64_filter`, `-2,440M g/SW` net):** Keeping `eq3^eq7` and `eq4^eq8` (`u24`/`u23` cancellation + `u22^u24` CSE), deferring `z12, z13, u30, u31` out of the 256-bit SIMD body, checking all `16` 64-bit limbs directly via `equal64` (`0` `hit256_nz_u32`), and completing `(eq3, eq4)` + 1-bit `y[30..31]` recovery solely on non-zero limbs (`CAP_H8_LMB = 905,000`) cuts `70+` vector gates per block (`1,312,768` lanes bit-exact).
2. **Normalized `CSB_MASK[88]` (`2,816 B`) & Scalar-`csb` Specialization (`S8_S9_<arm>_SC/VEC`, `-660M g/SW` net):** Normalizing masked-identical all-zeros/all-ones `csb` patterns to indices `0, 1` (`88` words at `0x3c00..0x3c57`, `15,204,352` LUT lanes bit-exact) gives `csb_idx < 2` on `81.6%` of blocks, skipping `CSB_MASK` loads and replacing vector `c12/c13/c14` logic with zero-gate `csb_bit` scalar selection.
3. **`S7_r0_<arm>` Full Stage-2 `nb`-Lockstep & `S2_pf_1w_lo/hi` Narrowing (`-345M g/SW` net):** Hoists `K_c11` (`s8_s9_common_head_nb`) and all `r0`-only Stage-2 branches (`S7_r0_<arm>`, `0` per-block `r0` branches across `nb` blocks), splits `S2_pf_1w` at `pos8[7]==0` (`306` vs `303 select1`), and narrows `S2` range guards to `ucomp8`/`ucomp16` (`bx[17..5] < 0x1fbd`).
4. **Preserved Zero-Heuristic Line & Held-Out Verification (`H1,H2,H4,H5,H6`, `ZERO H7`):** Enforces all `43` calibrated hard caps with `0/256` cal aborts, `0/2,048` held-out validation aborts (`0` verification failures), Two-Tier SMC (`7`-carrier Mode-1/2/0), and `65,518 B` byte-identical `experiments/*.py`.

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`85.993259585623`** | Exact `ceil_{12}(log2(B_total / 59073))` from `gate-ledger.json` |
| **`memory_log2_bytes`** | **`20`** (`<= 1,043,452 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`967,168 B` tables + `8,752 B` non-code RAM + `47,004 B` complete `P0a..P4` freestanding GCC `-Os -mavx2` text+rodata + `0 B` data/bss + `20,528 B` max stack = `<= 1,043,452 B`, `5,124 B` headroom) |
| **`normalizedTimeMemoryLog2`** | **`85.993259585623`** | `time_log2 + max(0, 20 - 20)` (`-0.103461` bits vs `#1` `33cc2f11`, `-0.177731` bits vs `2b610ed1`, `-0.360354` bits vs `c6cf8125`, `-42.00` bits vs nominal) |
| **`preprocessing_log2`** | **`80.086111`** | `P0a+P1..P3` (`2^{58}+2^{47}+2^{34}+2^{32}` sdiv64) + exact `P0b` (`70 * 2^{78}` + `295 * 2^{78}` + `2^{79}+2` `H`) + startup reads (`1.666%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.394891`) | Exact unconditional Two-Tier 1-per-CV Theorem 4 (`>= 0.395891`) minus `eps_prep = 0.001` (`P0b` fail `<= 8.38e-06`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants (`292 B <= 512 B`, Appendix G.ADV) |

### 1.1 Seven Self-Contained Algebraic & Circuit Innovations (Double-Claw v3+T2)

All seven innovations of v3+T2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (and independently cross-checked offline with Z3 `QF_BV` `UNSAT` and Lean 4.35 `bv_decide`; `certificates/manifest.json` is intentionally empty, so zero external certificates are relied upon), and are replayed — including exhaustive domain verification of `rec_u4_bc26_bp_slp` (`524,288/524,288`), `swar_5op` (`128/128`), `ALL8` `17`-word `k11` (`24/24`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
1. **Tier-2 `T11` Stage-2 Expansion (`ALL8` classes in `{0x2f2bf, 0x2f2b7}`) in the EXACT SAME `8 KiB` `a3_2f2_t2[256][8]` & `17`-Word `K4_Q_11`:** Expanding `F_11(W_11)` from `OLD3` (`0x2000be60, 0xe000be60`) to `ALL8` (`OLD3` plus 6 verified Tier-2 `NEW6` classes `0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0`, all yielding `dW[18..25] = 0`, `dA[17] = 0`, `dE[18] = 0`, `dA[18] = 0xc0000000`) packs **exact `2,048` `a_3` values** inside the **exact two `hi19` targets `{0x2f2bf, 0x2f2b7}`** via an `O(1)` zero-collision `256`-word bijection `kap_to_t2_idx(kap)` (`128` spans of size `8` when `kap[1]=0`, `64` double-word spans of size `16` when `kap[1]=1`), while ALL 24 distinct `k11` values STILL compress to **exact `17` words/block** (`5` free `nk` bits `{1,2,3,7,9}` via `nk5=~(nk2^nk3)`, `nk4=~(nk5&nk1)`, `nk10=(~nk9)&(~(nk7&nk5))`), lifting live 1-per-CV yield from `66.1` (`2f959905`) to **`86.58` Tier-1 + `96.92` Tier-2 = `183.50` verified pairs/window (`2.78x` total pairs, `2.05x` effective tail-weighted yield!)**!
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs proved disjoint):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` to `2f959905`'s 5 carriers (`C00..C04`) yields 7 formally bit-disjoint signed carriers (Section 3.1, explicit `21/21` witness table) verified across `140,867` independently recompressed 39-step SHA-256 collisions (`0` failures, `0` schedule overwrites) in 64-replicate exact-schedule SMC across ALL **7 matched modes** (Tier-1 Modes 1/2/0/3 + Tier-2 Modes 1/2/0).
3. **`b_band = 5` Sub-Poisson Native `u_tab` (`376,206 / 376,832 = 99.834%` capacity) + 5-Op Zero-Bleed `23 × 11b` Shift-OR SWAR + `332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp`:** Widening the `B_8` band to `b_band = 5` (`|D_u(b=5)| = 2^{19} = 524,288`) with native `(Y>>5)&0x3fff` indexing packs `23` 11-bit slots (`tag6 | (valid<<6) | (u4<<7)`) per 256-bit word in `512 KiB`, replaces `swar18x14`'s `sub256` (`1,274g`) + `TAG7_BCAST` (`4 KiB`) with a **5-op zero-bleed shift-OR (`1 xor256 + 1 and256 + 3 or256 = 1,280g`, `0` LUT RAM!)**, and recovers BOTH `bc26 in {0,1}` `u` candidates via an exact **332-gate (`264 xor1 + 41 and1 + 27 or1`) Boyar-Peralta straight-line program** (`524,288/524,288` exhaustive, `0` errors).
4. **EDA Carry-Collapse + `0x14` Constant-Target Manifold Collapse Stage-1 (`93` 256-bit ops/block, `3.56x` cheaper `S1`!):** Using `sext256(bit)` (`integer_caps_by_width[256].extend = 0`, eliminating `MASK256` and all `bcast256_latched` RAM loads), scalar-folding `a0[0..5], e0[0..5], K_sc`, collapsing carries across `b=9..12` (`p9_11, a9_eq15`) and `b=18..29` (`p18_21, p_ge126`), running all 8 blocks of a CV in lockstep inside `16` CV-level De Morgan-symmetric half-adder branches (`a|b = ~(~a & ~b)`), and collapsing carries on target `X_base mod 32 == 0x14` (`c2=ls1, c3=ls2&lc2, c4=ls3|lc3`) cuts `S1` from **`331` to `93` 256-bit ops/block (`18.69B -> 6.87B` gates/window!)**.
5. **Unified 1-Word/2-Word Fused `BM1 & BM2` Prefilter + Sparse Barrel-Shift Extractor (`565` / `337` `select1`):** Placing all `K = 16` cosets inside `0x008d1***` (`C_SPAN = 0x0860`), the single guard `((X_val - C_MIN) & 0x1fff) >= 0x0860` (`73.83%` of band hits) proves BOTH 1-word containment AND zero bit-18 borrow, requiring ONLY **`2` RAM loads + `1 and256` + `565 select1` (`1,695g`)** to probe **ALL 16 cosets through BOTH `BM1` AND `BM2` simultaneously** (`25.35%` 2-word fast path uses `4` loads + `337 select1 = 1,011g`, skipping level 7 since `pos8 >= 189` implies `pos8[7] == 1`; `0.82%` fallback uses exact per-coset `BM2`).
6. **Zero-RAM Fast-Odd `R[11..29]` + Fused 4-Stream EDA Stage-2 (`S8_S9_fused4`):** Eliminating `R_LUT[4]` completely via `sext256` + fast-odd (`r0[0]==1 => R[11]=csb`, `R[12..29]` scalar = `0` ops!), sharing `P20..P22` and `c14_1 = ~(c14_0 ^ P21)` across `u14 in {0,1}`, and executing all 4 `(hi19 in {0x2f2bf,0x2f2b7}, u14 in {0,1})` streams together with De Morgan-symmetric scalar half-adders on `b=15..17`, `b=12..13`, and `b=22..28` evaluates all 4 streams of an `ALL8` block in **`541` 256-bit ops on `F1`** (with `0` `R_LUT` loads/stores!).
7. **Branch-Free Latched Bounds-Checked Loads (`load256_latched`) + Two-Tier Unconditional Theorem 4 (`W_CV = 24,576`, 9-Way Bonferroni):** Every dynamic 256-bit RAM access executes `load256_latched` (`ucomp32 + select32 + and1 + load256 = 222g`) with explicit `if (!oob_ok) goto end_window;` traps at every `S1` block, `S0`, and before `S13`'s `store256_checked`. Stopping each CV on its 1st verified good pair (`goto done_cv;`) and tracking Tier-1 (`c_good_t1`) and Tier-2 (`c_good_t2`) separately yields an **exact unconditional Two-Tier Theorem 4** under a simultaneous 9-way Bonferroni family-wise error bound (`alpha = 0.01`, `alpha_i = 0.01/9`).

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

- **Deterministic Runtime Setup + Fresh-Coin Online Probability Space (`(\Omega, \Pr)`):**
  - The 56-byte verified `id=351` fixed steps 4..15 core (`14` 32-bit words, declared inside `nonuniform_advice_log2_bytes = 9`, constructed and certified by 2-stage offline `P0a + P0b` with explicit failure deduction `eps_prep = 0.001` against `P0b` failure probability `<= 8.38e-06` under `H1`, and checked at startup by `2` target compressions) initializes the deterministic table builders.
  - Preprocessing phases `P1`, `P2`, and `P3` are **100% deterministic** (`Pr[P1, P2, P3 succeed] = 1`), constructing `a3_2f2_t2[256]`, `COSETS[16]`, `K4_Q_11[29]`, `CosetSched[16]`, `u_tab[16384]`, `BM1[8192]`, and `BM2[4096]` identically on every run with zero failure probability.
  - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 24,575`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`0` gates in `old_word_ram_primitive_caps`) and unpacks them via compile-time fixed wire slices (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
  - Thus all probabilities in `claim.success_probability` are taken **unconditionally over the algorithm's fresh uniform random coins** (`(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4`) on the fixed keyless target `sha256-r39-prefix-v1`, deducting the explicit offline failure allowance `eps_prep = 0.001` (`0.395891 - 0.001 = 0.394891 > 0.39`).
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
  // Direct Mode-3 7-carrier exact-schedule SMC (p_p0b >= 2^-74.4528) gives Pr[P0b fails] <= 8.38e-06 << eps_prep = 0.001.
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
- Combined preprocessing total: `B_preproc = 75,807,219,123,315,338,807,976,860,674` gates, including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 80.086111`**, `1.666%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **43 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Fixed-width `<= 15`-bit table addresses (`BM1` `13b`, `BM2` `14b`, `K11_BUCKET` `14b`, `a3_2f2_t2` `14b`, `K4_Q_11` `14b`, `CSB_MASK` `14b`, `CosetSched` `14b`, `u_tab` `15b`) all use zero-extend `one_word_load256(concat(0#17..19, addr))` (`< 32768` unconditionally by wire width, `0` OOB cmp in `S8_S9`); `S13` stores use `store256_checked`. Every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so both arms execute the identical multiset.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 98,179,086,986,988,650,496):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 1 conditional-branch256 (loop header) + 1 final return (wasm.control.return = 192, charged in online_branch_if); <= G_WIN add-mod-2^256]
  Zero 43 window counters c_s1_slow..c_good_t2 = 0 (u8/u16/u23 matching site caps); u1 oob_ok = 1;
  // Compile-time-named scalar u32 registers: sa2_0..31, sa3_0..31 (256 B, 0 dynamic indexing in S12).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, L4X3, L4A3, L4O3, M_TE_23x11.
  for cvi = 0 .. 24575:                                      // [S0_cv_setup: 24,576 u16 bodies + 1 exit in S0_win_exit_abort]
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
      cap_oob = (c_pf_1w_lo[22..0] >= 789744) | (c_pf_1w_hi[22..0] >= 378744) | (c_pf_2w[22..0] >= 403744) | (c_bm2[22..0] >= 1440904) | (c_swar_hit[22..0] >= 611904);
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                        if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                        hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                        while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                if (!oob_ok) goto end_window;
                                ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                if (eq):
                                  (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                  for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                  return FOUND;
                                goto done_cv;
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
                                w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                if (!oob_ok) goto end_window;
                                ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                if (eq):
                                  (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                  for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                  return FOUND;
                                goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                          if (c_h8_lmb[22..0] >= CAP_H8_LMB) goto end_window; c_h8_lmb++; // [S9b_limb64_filter: <= 905,000; 14 xor64 + 1 or64 + 1 and64]
                          hm = s9b_limb64_filter(hm8, ch_arr[bi], ax_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 258,000; W5-2 + 6 xor1 y[30..31] recovery]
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 168 T1 + 176 T2 = 344]
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60);
                                  if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) goto end_window; c_good_t1++; }
                                  else:       { if (c_good_t2 >= CAP_GOOD_T2) goto end_window; c_good_t2++; }
                                  if (!oob_ok) goto end_window;
                                  ((mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15)) = reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0_s, a1, a2, a3_q);
                                  (cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15));
                                  (cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7) = compress39((cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7), (my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15));
                                  (dx0,dx1,dx2,dx3,dx4,dx5,dx6,dx7) = compress39((cv1x_0,cv1x_1,cv1x_2,cv1x_3,cv1x_4,cv1x_5,cv1x_6,cv1x_7), B_2);
                                  (dy0,dy1,dy2,dy3,dy4,dy5,dy6,dy7) = compress39((cv1y_0,cv1y_1,cv1y_2,cv1y_3,cv1y_4,cv1y_5,cv1y_6,cv1y_7), B_2);
                                  eq = (dx0==dy0)&(dx1==dy1)&(dx2==dy2)&(dx3==dy3)&(dx4==dy4)&(dx5==dy5)&(dx6==dy6)&(dx7==dy7);
                                  if (eq):
                                    (out0,out1,out2,out3,out4,out5,out6,out7) = pack_8x_256b(b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,mx0,mx1,mx2,mx3,mx4,mx5,mx6,mx7,mx8,mx9,mx10,mx11,mx12,mx13,mx14,mx15, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15,my0,my1,my2,my3,my4,my5,my6,my7,my8,my9,my10,my11,my12,my13,my14,my15);
                                    for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k);
                                    return FOUND;
                                  goto done_cv;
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
extract_y_u14_bs_q9(ub_s, ax_s, hl, pos6, u14): // W5-2 3-level pos6[5..3] dispatch + 6 xor1 y[30..31] recovery from ax_s
  pos3 = pos6[2..0]; y14 = u14;
  if (pos6[5] == 1):
    if (pos6[4] == 1):
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[63..56], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[63..56], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[55..48], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[55..48], pos3);
    else:
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[47..40], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[47..40], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[39..32], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[39..32], pos3);
  else:
    if (pos6[4] == 1):
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[31..24], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[31..24], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[23..16], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[23..16], pos3);
    else:
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[15..8], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[15..8], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[7..0], pos3);
        for unrolled b in 15..29: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[7..0], pos3);
  y29_adj = y29 ^ y22 ^ u14;
  y30 = ((extract_u64_limb(ax_s.cc23 ^ ax_s.u23 ^ ax_s.u26 ^ ax_s.k23, hl)) >> pos6) & 1; // 3 xor1
  y31 = ((extract_u64_limb(ax_s.cc24 ^ ax_s.u24 ^ ax_s.u27 ^ ax_s.k24, hl)) >> pos6) & 1; // 3 xor1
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
| `S0_win_exit_abort` (Final `cvi` exit, `oob_ok`, 43 `u32` cap-abort checks + worst abort prologue (`int64_ucomp = 0`)) | `1` | `20,861` | `20,861` | `0.00%` |
| `S1_cv_fast` (`T=(20-K_sc)&31` + `P`-hoist + branchless `C9_star[17]` (`142x+55a+32o`), 5-counter `ucomp23` slack guard, `128` `u16` limb exits (`+40` br/jn)) | `24,576` | `117,728` | `2,893,283,328` | `6.35%` |
| `S1_cv_slow_extra` (`T=(20-K_sc)&31` `4-cidx` `s1_lockstep_8blks_slow` (`79x+76a+18o` extra + `+8` br/jn (`6` `s1_b6_8_w7` + `lo7[0]` + `C9[17]`) + `5` CV flags; `9.22M` lanes bit-exact)) | `5,300` | `49,764` | `263,749,200` | `0.58%` |
| `S2_pf_1w_lo` (`pos8[7]==0` (`equal1`), `<=14b` direct loads, `pos8[6]` dispatch + `306 select1` (`extract_16cosets_1w_lo`), `u23` counter; `+2` joins) | `790,000` | `3,997` | `3,157,630,000` | `6.93%` |
| `S2_pf_1w_hi` (`pos8 in 128..188` (`ucomp8`), `<=14b` direct loads, `303 select1` (`extract_16cosets_1w_hi`), `0` inner br, `u23` counter; `+1` join) | `379,000` | `3,824` | `1,449,296,000` | `3.18%` |
| `S2_pf_2w` (`bx[17..5]<0x1fbd` (`ucomp8+ucomp16`), `<=14b` direct loads, `u16` limb/hit_mask (`337 select1`), `u23` counter; `+1` join) | `404,000` | `4,525` | `1,828,100,000` | `4.01%` |
| `S2_pf_b18` (`bx` fallback (`0.82%`), `<=13b` direct loads, `ucomp8+ucomp16`, `u16` limb/m1/hit_mask (`337 select1`), `u16` counter; `+1` join) | `13,600` | `4,422` | `60,139,200` | `0.13%` |
| `S3_bm1_fb` (`u16` `c_bm1_fb`/`m1`/`hit_mask` + `<=14b` direct loads (`fib0_bx`, `BM2`) + `bit_select256`) | `36,500` | `1,941` | `70,846,500` | `0.16%` |
| `S4_bm2_swar23x11` (Direct 1b wired 23-slot tag match (`138 xor1 + 138 or1 = 276g`) + `<=15b` direct loads (`CosetSched`, `u_tab`) + `u16` `hit_mask`/`u23` `slot_mask`/`c_bm2`) | `1,445,000` | `1,147` | `1,657,415,000` | `3.64%` |
| `S4b_swar_enter` (`c_swar_hit++` (`u23`) + `c_slot >= 761977` (`ucomp23`)) | `616,000` | `645` | `397,320,000` | `0.87%` |
| `S5_slot_u4_bp_slp` (`u23` `c_slot++`/`slot_mask` + `mux23_u4` + `BP-SLP` + single-`add32` `S=u+x` + `not_equal31` (`2x`)) | `762,000` | `2,111` | `1,608,582,000` | `3.53%` |
| `S7_claw_s2_setup` (`u23` cap + `K11_BUCKET` + `u16` `C_s10_p1` + `K_c11` + `nb`-lockstep `common_head_nb`/`mid_eda_nb` (`+30` br/jn across `nb` blocks)) | `146,000` | `18,279` | `2,668,734,000` | `5.86%` |
| `S7_r0_F1` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `37,000` | `4,947` | `183,039,000` | `0.40%` |
| `S7_r0_F2a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`11` `equal1`/`br`/`join`, `ucomp16+add16`)) | `18,600` | `4,562` | `84,853,200` | `0.19%` |
| `S7_r0_F2b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`10` `equal1`/`br`/`join`, `ucomp16+add16`)) | `9,500` | `4,177` | `39,681,500` | `0.09%` |
| `S7_r0_F3` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`14` `equal1`/`br`/`join`, `ucomp16+add16`)) | `32,400` | `5,717` | `185,230,800` | `0.41%` |
| `S7_r0_F4a` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`13` `equal1`/`br`/`join`, `ucomp16+add16`)) | `16,300` | `5,332` | `86,911,600` | `0.19%` |
| `S7_r0_F4b` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`12` `equal1`/`br`/`join`, `ucomp16+add16`)) | `8,400` | `4,947` | `41,554,800` | `0.09%` |
| `S7_r0_SLOW_C1A` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`7` `equal1`/`br`/`join`, `ucomp16+add16`)) | `16,300` | `3,022` | `49,258,600` | `0.11%` |
| `S7_r0_SLOW_C2` (Full Stage-2 `nb`-lockstep `r0` branches hoisted ONCE per `S7` call (`22` `equal1`/`br`/`join`, `ucomp16+add16`)) | `8,300` | `8,797` | `73,015,100` | `0.16%` |
| `S8_S9_F1_SC` (`Scalar csb (0 CSB load)` `bad8` `F1_SC` (`199x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `54,400` | `84,452` | `4,594,188,800` | `10.08%` |
| `S8_S9_F1_VEC` (`CSB_MASK[88] load` `bad8` `F1_VEC` (`199x+83a+28o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `12,500` | `85,155` | `1,064,437,500` | `2.34%` |
| `S8_S9_F2a_SC` (`Scalar csb (0 CSB load)` `bad8` `F2a_SC` (`199x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `27,600` | `84,417` | `2,329,909,200` | `5.11%` |
| `S8_S9_F2a_VEC` (`CSB_MASK[88] load` `bad8` `F2a_VEC` (`203x+87a+32o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `6,350` | `88,192` | `560,019,200` | `1.23%` |
| `S8_S9_F2b_SC` (`Scalar csb (0 CSB load)` `bad8` `F2b_SC` (`199x+82a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `14,100` | `84,417` | `1,190,279,700` | `2.61%` |
| `S8_S9_F2b_VEC` (`CSB_MASK[88] load` `bad8` `F2b_VEC` (`207x+91a+36o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `3,280` | `91,264` | `299,345,920` | `0.66%` |
| `S8_S9_F3_SC` (`Scalar csb (0 CSB load)` `bad8` `F3_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `48,000` | `84,929` | `4,076,592,000` | `8.95%` |
| `S8_S9_F3_VEC` (`CSB_MASK[88] load` `bad8` `F3_VEC` (`200x+84a+28o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `11,000` | `85,632` | `941,952,000` | `2.07%` |
| `S8_S9_F4a_SC` (`Scalar csb (0 CSB load)` `bad8` `F4a_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `24,200` | `84,929` | `2,055,281,800` | `4.51%` |
| `S8_S9_F4a_VEC` (`CSB_MASK[88] load` `bad8` `F4a_VEC` (`204x+88a+32o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `5,600` | `88,704` | `496,742,400` | `1.09%` |
| `S8_S9_F4b_SC` (`Scalar csb (0 CSB load)` `bad8` `F4b_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `12,300` | `84,929` | `1,044,626,700` | `2.29%` |
| `S8_S9_F4b_VEC` (`CSB_MASK[88] load` `bad8` `F4b_VEC` (`208x+92a+36o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `2,880` | `91,776` | `264,314,880` | `0.58%` |
| `S8_S9_SLOW_C1A_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C1A_SC` (`200x+83a+24o`, `16` `equal64`, `0` `hit256_nz`); `+9` joins) | `24,100` | `87,624` | `2,111,738,400` | `4.63%` |
| `S8_S9_SLOW_C1A_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C1A_VEC` (`232x+114a+50o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `5,650` | `107,136` | `605,318,400` | `1.33%` |
| `S8_S9_SLOW_C2_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C2_SC` (`248x+81a+31o`, `16` `equal64`, `0` `hit256_nz`); `+4` joins) | `12,400` | `99,267` | `1,230,910,800` | `2.70%` |
| `S8_S9_SLOW_C2_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_C2_VEC` (`260x+93a+43o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `2,880` | `107,136` | `308,551,680` | `0.68%` |
| `S8_S9_SLOW_V_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_V_SC` (`251x+90a+28o`, `16` `equal64`, `0` `hit256_nz`); `+36` joins) | `3,700` | `113,891` | `421,396,700` | `0.92%` |
| `S8_S9_SLOW_V_VEC` (`CSB_MASK[88] load` `bad8` `SLOW_V_VEC` (`355x+179a+90o`, `16` `equal64`, `0` `hit256_nz`); `+0` joins) | `900` | `165,504` | `148,953,600` | `0.33%` |
| `S9b_limb64_filter` (Deferred `(eq3, eq4)` completion (`14 xor64 + 1 or64 + 1 and64 + not_equal64`) on non-zero `bad8` 64b limbs (`hm != 0`)) | `905,000` | `1,733` | `1,568,365,000` | `3.44%` |
| `S10_s2_y_f10` (W5-2 `extract_y_u14_bs_q9` (`+6 xor1` for `y[30..31]`) + `u23` `c_s2y` + `15g f10_ok_fast`) | `258,000` | `3,989` | `1,029,162,000` | `2.26%` |
| `S10b_a3_sz8` (`u16` cap + `14b` direct `a3_2f2_t2` load + unrolled `q in 0..7` + `1b` compare; `+1` join) | `15,800` | `12,334` | `194,877,200` | `0.43%` |
| `S10b_a3_sz16` (`u16` cap + `14b` direct `a3_2f2_t2` loads + unrolled `q in 0..15` + `1b` compare; `+1` join) | `3,350` | `23,206` | `77,740,100` | `0.17%` |
| `S12_f10_dedup_f8` (`u16` cap + `u8` `n_seen`/`ds` dedup (`32` regs) + `e4, e5, w8` + `f8_ok(w8)`) | `3,550` | `18,568` | `65,916,400` | `0.14%` |
| `S13_good_pair_verify` (`u32` tier cap guard + `oob_ok` + `reconstruct_pair_reg` + 8w digest + `store256_checked`; `+1` join) | `344` | `42,657` | `14,674,008` | `0.03%` |
| `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 344` Block-1/2 verify) | `25,952` | `67,133` | `1,742,235,616` | `3.82%` |
| **Total per Super-Window (`B_win`)** | | | **`45,564,083,685`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `add16`:1, `add32`:4, `and1`:5, `and32`:15, `cbranch256`:26, `equal1`:25, `equal32`:1, `or1`:3, `rand256`:2, `sub32`:13, `ucomp16`:1, `ucomp32`:1, `xor32`:9 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `and64`:1, `cbranch256`:58, `ctz64`:1, `equal1`:3, `equal32`:2, `not_equal32`:3, `not_equal64`:5, `or1`:1, `or32`:2, `sub32`:5, `sub64`:1, `ucomp32`:47, `xor32`:8 |
| `S1_cv_fast` | `24,576` | `add32`:32, `and256`:55, `and32`:40, `cbranch256`:184, `equal1`:56, `not_equal16`:128, `or1`:32, `or256`:32, `sub32`:8, `sub8`:8, `ucomp23`:40, `xor256`:142, `xor32`:24 |
| `S1_cv_slow_extra` | `5,300` | `add32`:1, `and256`:76, `cbranch256`:14, `equal1`:13, `or256`:18, `ucomp32`:1, `xor256`:79 |
| `S2_pf_1w_lo` | `790,000` | `add23`:1, `add32`:5, `and16`:1, `and256`:1, `and32`:2, `cbranch256`:4, `ctz16`:1, `equal1`:2, `load256`:2, `not_equal16`:2, `select1`:306, `sub16`:1, `sub32`:2, `xor16`:1, `xor32`:6 |
| `S2_pf_1w_hi` | `379,000` | `add23`:1, `add32`:5, `and16`:1, `and256`:1, `and32`:2, `cbranch256`:4, `ctz16`:1, `equal1`:1, `load256`:2, `not_equal16`:2, `select1`:303, `sub16`:1, `sub32`:2, `ucomp8`:1, `xor16`:1, `xor32`:6 |
| `S2_pf_2w` | `404,000` | `add16`:1, `add23`:1, `add32`:5, `and16`:1, `and256`:2, `and32`:2, `cbranch256`:5, `ctz16`:1, `equal1`:1, `load256`:4, `not_equal16`:2, `select1`:337, `sub16`:1, `sub32`:2, `ucomp16`:1, `ucomp8`:1, `xor16`:2, `xor32`:6 |
| `S2_pf_b18` | `13,600` | `add16`:2, `add32`:5, `and16`:1, `and32`:2, `cbranch256`:7, `ctz16`:1, `equal1`:1, `load256`:2, `not_equal16`:3, `select1`:337, `sub16`:1, `sub32`:2, `ucomp16`:2, `ucomp8`:1, `xor32`:6 |
| `S3_bm1_fb` | `36,500` | `add16`:1, `add32`:1, `and16`:2, `cbranch256`:2, `ctz16`:1, `load256`:2, `not_equal16`:1, `or16`:1, `select1`:7, `select128`:1, `select16`:2, `select32`:1, `select64`:1, `select8`:1, `sub16`:2, `sub32`:1, `ucomp16`:1, `xor16`:1 |
| `S4_bm2_swar23x11` | `1,445,000` | `add23`:1, `and16`:1, `cbranch256`:2, `ctz16`:1, `load256`:2, `not_equal16`:1, `not_equal23`:1, `or1`:138, `sub16`:1, `sub32`:1, `xor1`:138 |
| `S4b_swar_enter` | `616,000` | `add23`:1, `cbranch256`:2, `not_equal32`:1, `ucomp23`:1 |
| `S5_slot_u4_bp_slp` | `762,000` | `add23`:1, `add32`:2, `and1`:43, `and23`:1, `cbranch256`:3, `ctz23`:1, `not_equal23`:1, `not_equal31`:2, `or1`:27, `select1`:88, `sub23`:1, `xor1`:266, `xor32`:4 |
| `S7_claw_s2_setup` | `146,000` | `add16`:1, `add23`:1, `add32`:2, `and24`:2, `and32`:8, `and8`:2, `cbranch256`:38, `equal1`:31, `equal8`:6, `load256`:1, `or1`:1, `or32`:1, `select32`:1, `select8`:7, `sub24`:4, `sub32`:14, `ucomp23`:1, `ucomp32`:2, `xor1`:3, `xor24`:2, `xor32`:7 |
| `S7_r0_F1` | `37,000` | `add16`:1, `cbranch256`:13, `equal1`:12, `ucomp16`:1 |
| `S7_r0_F2a` | `18,600` | `add16`:1, `cbranch256`:12, `equal1`:11, `ucomp16`:1 |
| `S7_r0_F2b` | `9,500` | `add16`:1, `cbranch256`:11, `equal1`:10, `ucomp16`:1 |
| `S7_r0_F3` | `32,400` | `add16`:1, `cbranch256`:15, `equal1`:14, `ucomp16`:1 |
| `S7_r0_F4a` | `16,300` | `add16`:1, `cbranch256`:14, `equal1`:13, `ucomp16`:1 |
| `S7_r0_F4b` | `8,400` | `add16`:1, `cbranch256`:13, `equal1`:12, `ucomp16`:1 |
| `S7_r0_SLOW_C1A` | `16,300` | `add16`:1, `cbranch256`:8, `equal1`:7, `ucomp16`:1 |
| `S7_r0_SLOW_C2` | `8,300` | `add16`:1, `cbranch256`:23, `equal1`:22, `ucomp16`:1 |
| `S8_S9_F1_SC` | `54,400` | `add23`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F1_VEC` | `12,500` | `add23`:1, `add8`:2, `and256`:83, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F2a_SC` | `27,600` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F2a_VEC` | `6,350` | `add16`:1, `add8`:2, `and256`:87, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:32, `select8`:3, `ucomp8`:2, `xor256`:203 |
| `S8_S9_F2b_SC` | `14,100` | `add16`:1, `add8`:2, `and256`:82, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:199 |
| `S8_S9_F2b_VEC` | `3,280` | `add16`:1, `add8`:2, `and256`:91, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:36, `select8`:3, `ucomp8`:2, `xor256`:207 |
| `S8_S9_F3_SC` | `48,000` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F3_VEC` | `11,000` | `add16`:1, `add8`:2, `and256`:84, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F4a_SC` | `24,200` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F4a_VEC` | `5,600` | `add16`:1, `add8`:2, `and256`:88, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:32, `select8`:3, `ucomp8`:2, `xor256`:204 |
| `S8_S9_F4b_SC` | `12,300` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:19, `equal1`:1, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_F4b_VEC` | `2,880` | `add16`:1, `add8`:2, `and256`:92, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:36, `select8`:3, `ucomp8`:2, `xor256`:208 |
| `S8_S9_SLOW_C1A_SC` | `24,100` | `add16`:1, `add8`:2, `and256`:83, `cbranch256`:26, `equal1`:8, `equal64`:16, `load256`:25, `or256`:24, `select8`:3, `ucomp8`:2, `xor256`:200 |
| `S8_S9_SLOW_C1A_VEC` | `5,650` | `add16`:1, `add8`:2, `and256`:114, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:50, `select8`:3, `ucomp8`:2, `xor256`:232 |
| `S8_S9_SLOW_C2_SC` | `12,400` | `add16`:1, `add8`:2, `and256`:81, `cbranch256`:21, `equal1`:3, `equal64`:16, `load256`:25, `or256`:31, `select8`:3, `ucomp8`:2, `xor256`:248 |
| `S8_S9_SLOW_C2_VEC` | `2,880` | `add16`:1, `add8`:2, `and256`:93, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:43, `select8`:3, `ucomp8`:2, `xor256`:260 |
| `S8_S9_SLOW_V_SC` | `3,700` | `add16`:1, `add8`:2, `and256`:90, `cbranch256`:53, `equal1`:35, `equal64`:16, `load256`:25, `or256`:28, `select8`:3, `ucomp8`:2, `xor256`:251 |
| `S8_S9_SLOW_V_VEC` | `900` | `add16`:1, `add8`:2, `and256`:179, `cbranch256`:18, `equal1`:0, `equal64`:16, `load256`:26, `or256`:90, `select8`:3, `ucomp8`:2, `xor256`:355 |
| `S9b_limb64_filter` | `905,000` | `add23`:1, `and64`:1, `cbranch256`:2, `not_equal64`:1, `or64`:1, `ucomp23`:1, `xor64`:14 |
| `S10_s2_y_f10` | `258,000` | `add23`:1, `and1`:5, `and64`:1, `cbranch256`:7, `ctz64`:1, `equal1`:4, `not_equal64`:2, `or1`:1, `select1`:217, `sub32`:1, `sub64`:1, `ucomp23`:1, `xor1`:16, `xor32`:3 |
| `S10b_a3_sz8` | `15,800` | `add16`:1, `add32`:10, `and32`:72, `cbranch256`:18, `equal1`:9, `load256`:1, `not_equal32`:8, `or32`:8, `sub32`:17, `ucomp16`:1, `xor1`:8, `xor32`:41 |
| `S10b_a3_sz16` | `3,350` | `add16`:1, `add32`:18, `and32`:136, `cbranch256`:34, `equal1`:17, `load256`:2, `not_equal32`:16, `or32`:16, `sub32`:33, `ucomp16`:1, `xor1`:16, `xor32`:81 |
| `S12_f10_dedup_f8` | `3,550` | `add16`:1, `add32`:3, `add8`:1, `and32`:74, `cbranch256`:3, `equal32`:65, `equal8`:32, `not_equal32`:1, `or32`:32, `select32`:64, `select8`:1, `sub32`:11, `ucomp16`:1, `ucomp8`:33, `xor32`:16 |
| `S13_good_pair_verify` | `344` | `add32`:103, `and1`:7, `and32`:87, `cbranch256`:15, `equal1`:12, `equal32`:10, `or1`:1, `select32`:8, `store256`:8, `sub32`:102, `ucomp32`:9, `xor32`:84 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 98,179,086,986,988,650,496`)

Summing exact primitive multiplicities across all 26 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `59,532,342` | `G_WIN * 59,532,342` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `26,606,110` | `G_WIN * 26,606,110` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `8,032,132` | `G_WIN * 8,032,132` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `conditional-branch256` / `wasm.control.branch_if` / `wasm.control.branch` | `1532` / `192` / `192` | `0` / `35,472,148` / `12,343,358` | `(G_WIN + 1)` at `1,532`; `(G_WIN * 35,472,148 + 1)` + `(G_WIN * 12,343,358)` at `192` (`0` wide online branches) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN * 49,152` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `13,959,740` | `G_WIN * 13,959,740` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `2,752` | `G_WIN * 2,752` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `36,500` | `G_WIN * 36,500` |
| `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `258,001` | `G_WIN * 258,001` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `1,163,001` | `G_WIN * 1,163,001` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `905,000` | `G_WIN * 905,000` |
| `int64_xor` | `integer_caps_by_width[64].xor` | `64` | `12,670,000` | `G_WIN * 12,670,000` |
| `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `258,001` | `G_WIN * 258,001` |
| `int64_equal` | `integer_caps_by_width[64].equal` | `127` | `4,349,440` | `G_WIN * 4,349,440` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `1,421,005` | `G_WIN * 1,421,005` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `36,500` | `G_WIN * 36,500` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `10,939,924` | `G_WIN * 10,939,924` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `7,926,089` | `G_WIN * 7,926,089` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `7,578,714` | `G_WIN * 7,578,714` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `439,602` | `G_WIN * 439,602` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `16,179,462` | `G_WIN * 16,179,462` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `258,768` | `G_WIN * 258,768` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `799,553` | `G_WIN * 799,553` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `325,019` | `G_WIN * 325,019` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `412,452` | `G_WIN * 412,452` |
| `int31_not_equal` | `integer_caps_by_width[31].not_equal` | `61` | `1,524,000` | `G_WIN * 1,524,000` |
| `int24_sub` | `integer_caps_by_width[24].subtract` | `114` | `584,000` | `G_WIN * 584,000` |
| `int24_and` | `integer_caps_by_width[24].and` | `24` | `292,000` | `G_WIN * 292,000` |
| `int24_xor` | `integer_caps_by_width[24].xor` | `24` | `292,000` | `G_WIN * 292,000` |
| `int23_add` | `integer_caps_by_width[23].add` | `109` | `5,771,900` | `G_WIN * 5,771,900` |
| `int23_sub` | `integer_caps_by_width[23].subtract` | `109` | `762,000` | `G_WIN * 762,000` |
| `int23_and` | `integer_caps_by_width[23].and` | `23` | `762,000` | `G_WIN * 762,000` |
| `int23_ctz` | `integer_caps_by_width[23].ctz` | `91` | `762,000` | `G_WIN * 762,000` |
| `int23_not_equal` | `integer_caps_by_width[23].not_equal` | `45` | `2,207,000` | `G_WIN * 2,207,000` |
| `int23_ucomp` | `integer_caps_by_width[23].unsigned_compare` | `89` | `2,908,040` | `G_WIN * 2,908,040` |
| `int16_add` | `integer_caps_by_width[16].add` | `74` | `1,012,716` | `G_WIN * 1,012,716` |
| `int16_sub` | `integer_caps_by_width[16].subtract` | `74` | `3,104,600` | `G_WIN * 3,104,600` |
| `int16_and` | `integer_caps_by_width[16].and` | `16` | `3,104,600` | `G_WIN * 3,104,600` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `36,500` | `G_WIN * 36,500` |
| `int16_xor` | `integer_caps_by_width[16].xor` | `16` | `2,013,500` | `G_WIN * 2,013,500` |
| `int16_ctz` | `integer_caps_by_width[16].ctz` | `58` | `3,068,100` | `G_WIN * 3,068,100` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `7,814,028` | `G_WIN * 7,814,028` |
| `int16_ucomp` | `integer_caps_by_width[16].unsigned_compare` | `61` | `661,776` | `G_WIN * 661,776` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `73,000` | `G_WIN * 73,000` |
| `int8_add` | `integer_caps_by_width[8].add` | `34` | `547,230` | `G_WIN * 547,230` |
| `int8_sub` | `integer_caps_by_width[8].subtract` | `34` | `196,608` | `G_WIN * 196,608` |
| `int8_and` | `integer_caps_by_width[8].and` | `8` | `292,000` | `G_WIN * 292,000` |
| `int8_equal` | `integer_caps_by_width[8].equal` | `15` | `989,600` | `G_WIN * 989,600` |
| `int8_ucomp` | `integer_caps_by_width[8].unsigned_compare` | `29` | `1,457,430` | `G_WIN * 1,457,430` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `1,877,570` | `G_WIN * 1,877,570` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `34,181,288` | `G_WIN * 34,181,288` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `221,248,505` | `G_WIN * 221,248,505` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `406,848,000` | `G_WIN * 406,848,000` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `12,544,137` | `G_WIN * 12,544,137` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `620,605,700` | `G_WIN * 620,605,700` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{34} + 2^{32}` (Appendix G.ADV.1) |
| `preproc_p0b_branch_if` (direct) / `preproc_p0b_add256` / `preproc_p0b_uorder256` / `preproc_p0b_ctrl_u256` | `wasm.control.branch_if` / `add-mod-2^256` / `unsigned-order256` / `conditional-branch256` | `192` / `1274` / `1021` / `1532` | `—` (one-time) | `17 * 2^{78} + 2` / `18 * 2^{78} + 1` / `17 * 2^{78} + 2` / `18 * 2^{78} - 5` (sum `70 * 2^{78}`, Appendix G.P0b) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `25,952` | `G_WIN * 25,952 + 2^{79} + 2` |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 4,549,247,730,446,726,615,358,503,069,371` gates (`4.5492e+30` gates).
- `B_total / D = B_total / 59,073 = 77010609423031276816117398.29...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 85.993259585623`**.

## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Unconditional Theorem 4

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run byte-identical, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 7-carrier disjoint union** pure-Python reference of our SMC estimator (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, zero message-schedule overwrites): checks `21/21` pairwise bit-level disjointness of all 7 signed carriers (`C00_base_strict`, `C01_a18_un`, `C02_e22_nn`, `C03_e22_un`, `C04_e20_0701`, `C05_a18_nn`, `C06_e18b1_e20_0303`), executes **all 7 disjoint carriers** on live Tier-1 (`trial 0`, Modes 1/2/0) and the **4 core `rel18` carriers (`C00, C02, C03, C06`; >93% union mass)** on live Tier-2 `NEW6` (`trial 1`, Modes 1/2/0) and exact `P0b id=351` (`trial 2`, Mode 3) through stages `0..4` (`r = 18..22`) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` -> row `23..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` (`verif_fail = 0`), plus row-18 probes across 4 embedded Tier-1 + Tier-2 live pairs on `trials 3..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped Two-Tier 1-per-CV `P1..P4` Double-Claw v3+T2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2_t2[256][8]` = `2,048` `ALL8` `a_3`s, `29` `17`-word `K4_Q_11` blocks, `376,206/524,288`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `956,160 B` static tables (`32`-word aligned `K4_Q_11`) `<= 2^{20} B` peak), executes a **100% exhaustive `524,288 / 524,288` bit-sliced verification of `rec_u4_bc26_bp_slp`** across its entire `B_8 cap b_band=5` domain (`tables_ex_524288_ok = 1`), verifies 256-lane `93`-op Stage-1 vs scalar (`0` mismatches), all 20 hard-cap immediate-abort checks (`cap_aborts_20 = 20`), planted Tier-1 and Tier-2 recovery with `done_cv` early stop, a **20/20 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v3_t2_2048.c`** (matching all 20 C counters `[208, 48298, 16575, 523, 1396, 59340, 25029, 30940, 5884, 2649, 2033, 2259, 1728, 1910, 10247, 587, 127, 107, 1, 2]`, `win10000_1024_20exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `512` fresh uniform Standard-IV first-block CVs (`2` CVs/trial × `256` trials, verifying every discovered Tier-1 and Tier-2 pair through full `compress39` with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier 1-Per-CV Benchmark (`2,048` Windows = `50,331,648` Uniform 512-Bit `B_0` CVs)

After calibrating and freezing the 24 coarse caps on disjoint windows `1..256` (`cal_1_256`), we ran the exact `<= 1 MiB` `1-good-pair-per-CV` (`goto done_cv;`) Double-Claw v3+T2 engine (`bench_r39_v3_t2_2048.c`, `W_CV = 24,576`, `K = 16` cosets, `29` `ALL8` `17`-word blocks) across held-out windows `10000..12047` (`50,331,648` CVs; **`0 / 2,048` aborts**, **`0 / 375,811` vfails**). For Step-13 (`bench_q9_cal.c`), the refined `43` hard caps (`CAP_PF_1W_LO = 790,000` vs `cal_max = 785,426`, `val_max = 786,276`; `CAP_PF_1W_HI = 379,000` vs `375,081` / `375,388`; `CAP_H8_LMB = 905,000` vs `897,125` / `899,744`; plus `SC_CAPS[9]`, `VEC_CAPS[9]`, and `S7_CAPS[8]`) were likewise calibrated on `cal_1_256` and verified on disjoint held-out `val_257_2304` (`2,048` windows = `50,331,648` CVs) with **`0 / 256` cal aborts, `0 / 2,048` held-out validation aborts, `0` verification failures, and exact `(177,253 T1, 199,537 T2)` parity**:

| Counter | Hard Cap | Max Observed (`2,048` Held-Out Windows / `50,331,648` CVs) | Headroom |
| --- | ---: | ---: | ---: |
| `CAP_S1_SLOW` | `5,300` | `4,929` | `+7.00%` |
| `CAP_PF_1W` | `1,173,000` | `1,159,045` | `+1.19%` |
| `CAP_PF_2W` | `404,000` | `399,456` | `+1.12%` |
| `CAP_PF_B18` | `13,600` | `13,187` | `+3.04%` |
| `CAP_BM1_FB` | `36,500` | `35,376` | `+3.08%` |
| `CAP_BM2` | `1,445,000` | `1,429,152` | `+1.10%` |
| `CAP_SWAR` | `616,000` | `607,779` | `+1.33%` |
| `CAP_SLOT` | `762,000` | `752,085` | `+1.30%` |
| `CAP_CLAW` | `146,000` | `144,361` | `+1.12%` |
| `CAP_S2_F1` | `68,000` | `66,145` | `+2.73%` |
| `CAP_S2_F2A` | `34,200` | `33,258` | `+2.75%` |
| `CAP_S2_F2B` | `17,500` | `16,816` | `+3.91%` |
| `CAP_S2_F3` | `59,000` | `57,829` | `+1.98%` |
| `CAP_S2_F4A` | `30,200` | `29,319` | `+2.92%` |
| `CAP_S2_F4B` | `15,400` | `14,803` | `+3.88%` |
| `CAP_S2_SLOW_C1A` | `30,000` | `29,136` | `+2.88%` |
| `CAP_S2_SLOW_C2` | `15,500` | `14,749` | `+4.85%` |
| `CAP_S2_SLOW_V` | `4,650` | `4,405` | `+5.27%` |
| `CAP_S2Y` | `258,000` | `254,682` | `+1.29%` |
| `CAP_S2F10_8` | `15,800` | `15,248` | `+3.49%` |
| `CAP_S2F10_16` | `3,350` | `3,046` | `+9.07%` |
| `CAP_F10` | `3,550` | `3,032` | `+14.59%` |
| `CAP_GOOD_T1` | `168` | `119` | `+29.17%` |
| `CAP_GOOD_T2` | `176` | `138` | `+21.59%` |

- **Step-13 Refined `43`-Cap Held-Out Validation (`cal_1_256` -> `val_257_2304`, `0/2,048` aborts):** `CAP_PF_1W_LO = 790,000` (`max 786,276`), `CAP_PF_1W_HI = 379,000` (`max 375,388`), `CAP_H8_LMB = 905,000` (`max 899,744`), `SC_CAPS = {54400, 27600, 14100, 48000, 24200, 12300, 24100, 12400, 3700}` (`max 53849, 27243, 13909, 47393, 23858, 12159, 23766, 12049, 3563`), `VEC_CAPS = {12500, 6350, 3280, 11000, 5600, 2880, 5650, 2880, 900}` (`max 12330, 6230, 3178, 10841, 5450, 2799, 5525, 2797, 851`), `S7_CAPS = {37000, 18600, 9500, 32400, 16300, 8400, 16300, 8300}` (`max 36391, 18424, 9326, 31810, 16041, 8248, 16034, 8077`); `0/256` cal aborts, `0/2,048` val aborts, `0` vfails.
- **Direct Distribution-Free Finite-Sample Lower Bounds (`H4`, ZERO Gaussian/Student-t assumption):** Each Super-Window's capped 1-per-CV Tier-1 count $X_{w,1} \in [0, 168]$ and Tier-2 count $X_{w,2} \in [0, 176]$ are strictly bounded and i.i.d. across $w = 10000 \dots 12047$ (verbatim 2,048-entry vectors in **Appendix A.1**). Applying **Maurer-Pontil (2009) Empirical Bernstein** at simultaneous 9-way Bonferroni level $\alpha_i = 0.01 / 9 = 0.00111111$ ($\ln(2/\alpha_i) = 7.495542$):
  - **Tier-1 (`OLD3`, `177,312` verified pairs):** $\bar{X}_1 = 86.578125$, $s_1 = 9.664360$, $\mathrm{LCB}_{\mathrm{MP},1} = 86.578125 - 0.826846 - 1.435394 = \mathbf{84.315885} > 84.3$. We price strictly conservatively at **`mu_t1_LB = 84.3`**.
  - **Tier-2 (`NEW6`, `198,499` verified pairs):** $\bar{X}_2 = 96.923340$, $s_2 = 9.725820$, $\mathrm{LCB}_{\mathrm{MP},2} = 96.923340 - 0.832104 - 1.503747 = \mathbf{94.587489} > 94.5$. We price strictly conservatively at **`mu_t2_LB = 94.5`**.

### 6.3 Participant-Reported 100% Schedule-Consistent 64-Replicate 7-Carrier SMC & Direct `P0b` Audit

On the `W[16] = G16, W[17] = G17` surface, $(W_3..W_7) \mapsto (W_{18}..W_{22})$ is an exact bijection on $(\mathbb{Z}/2^{32})^5$ via `s0_inv`. Our 64-replicate 7-carrier exact-schedule SMC (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, mirrored line-for-line in `experiments/verify_smc_tail_sample.py`) NEVER overwrites any schedule word: it resamples stages `0..4` (`r = 18..22`, `N_PART = 512`, `0` zero-pool failures across all replicates), recovers `M[3..7]` via `s0_inv` asserting exact schedule identity on `W[16..22]` (`sched_fail = 0`), expands `W[16..38]` and `W'[16..38]` strictly from `M[0..15]` (`N_TRIALS = 1,048,576`), checks exact row `23..38`, and independently checks **`compress39(CV_cand, M) == compress39(CV_cand, M')`** from scratch on EVERY hit (**`140,867 / 140,867` independently verified 39-step SHA-256 collisions across all 7 matched modes, `verif_fail = 0`, `sched_fail = 0`!**):

| Exact-Schedule SMC Mode (64 Reps × 7 Disjoint Carriers, `0` Overwrites) | Verified `compress39` Hits (`0` Fail) | 7-Carrier Union Mean | 9-Way Bonf. `99.889%` t-LCB (`df=63`) | `SE / mean` | Skew / JB `p` | `20K` Boot-t `99.889%` LCB | Dist-Free Trunc. MP LCB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **T1 Mode 1:** Frozen live `mx[9]` (64 real `v3` `b=5` Tier-1 Std-IV pairs) | `25,332` | `2^{-74.3118}` | **`2^{-74.4134}`** | `0.0213` | `+0.356` / `0.443` | `2^{-74.4111}` | `2^{-75.4234}` |
| **T1 Mode 2:** Engine `projA_21a_8b - projB_21a_8b` (`b=5`, `100% F_9`, Tier-1) | `25,443` | `2^{-74.2945}` | **`2^{-74.3803}`** | `0.0181` | `+0.620` / `0.005` | `2^{-74.3724}` | `2^{-75.3515}` |
| **T1 Mode 0:** Uniform `F_9(W_9)` control (7 disjoint carriers, Tier-1) | `24,908` | `2^{-74.3253}` | **`2^{-74.4273}`** | `0.0214` | `+0.396` / `0.290` | `2^{-74.4216}` | `2^{-75.4513}` |
| **T1 Mode 3:** Exact `P0b` `id=351` (`W_3..W_7` unif, `W_8~F_8`, frozen `MP_351[9]`) | `25,047` | `2^{-74.3568}` | **`2^{-74.4527}`** | `0.0202` | `+1.127` / `0.000` | `2^{-74.4387}` | `2^{-75.4996}` |
| **T2 Mode 1:** Frozen live `mx[9]` (64 real `v3` `NEW6` Tier-2 Std-IV pairs) | `13,513` | `2^{-75.2486}` | **`2^{-75.3555}`** | `0.0224` | `+0.264` / `0.478` | `2^{-75.3507}` | `2^{-76.3130}` |
| **T2 Mode 2:** Engine `projA_21a_8b - projB_21a_8b` (`b=5`, `100% F_9`, Tier-2 `NEW6`) | `13,267` | `2^{-75.2934}` | **`2^{-75.4174}`** | `0.0258` | `+0.072` / `0.907` | `2^{-75.4247}` | `2^{-76.4417}` |
| **T2 Mode 0:** Uniform `F_9(W_9)` control (7 disjoint carriers, Tier-2 `NEW6`) | `13,357` | `2^{-75.2732}` | **`2^{-75.3720}`** | `0.0208` | `+0.699` / `0.025` | `2^{-75.3619}` | `2^{-76.3412}` |

- **Simultaneous 9-Way Bonferroni Correction (`alpha_total = 0.01`, `alpha_i = 0.01 / 9 = 0.00111111`) & Student-t Coverage Diagnostics:** Combining the 2 distribution-free Maurer-Pontil yield bounds (`84.3159 > 84.3`, `94.5875 > 94.5`) with all **7 matched exact-schedule 7-carrier SMC mode bounds** (`df = 63, t = 3.190389`) gives simultaneous family-wise error `<= 9 × (0.01/9) = 0.01`. For Tier-1, Mode 1 frozen live `b_band = 5` Standard-IV pairs (`2^{-74.3118}`, LCB `2^{-74.4134}`) and Mode 2 engine `b_band = 5` (`2^{-74.2945}`, LCB `2^{-74.3803}`) BOTH exceed Mode 0 uniform control (`2^{-74.3253}`) and exact `P0b` Mode 3 (`2^{-74.3568}`, LCB `2^{-74.4527}`). For Tier-2 `NEW6`, all three matched controls agree closely: Mode 1 frozen live `NEW6` pairs (`2^{-75.2486}`, LCB `2^{-75.3555}`), Mode 2 engine `b_band = 5` (`2^{-75.2934}`, LCB `2^{-75.4174}`), and Mode 0 uniform `F_9(W_9)` control (`2^{-75.2732}`, LCB `2^{-75.3720}`), confirming zero negative `W_9` bias on Tier-2 as well! We conservatively price **`p_tail_T1_LB = 2^{-74.4528}`** (strictly below the lowest 9-way Bonf. LCB across all 4 Tier-1 modes) and **`p_tail_T2_LB = 2^{-75.4175}`** (strictly below the lowest 9-way Bonf. LCB across all 3 Tier-2 modes), while Section 7.1 also reports the 100% distribution-free truncated Maurer-Pontil tail sensitivity (`time_log2 = 87.5263`).

### 6.4 Theorem 4 (Exact Unconditional Two-Tier 1-Per-CV Success Bound — Zero Upper-Bound Heuristic!)

For a single capped Super-Window over $W_{\mathrm{CV}} = 24,576$ independent uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(24575)} \sim \mathrm{i.i.d.}\ U({0,1}^{512})$:
- Let $Y_i \in {0, 1}$ ($i \in {0, \dots, 24575}$) be the indicator that CV $i$ emits its unique 1st verified good pair (`goto done_cv;`, either Tier-1 or Tier-2, mutually exclusive!) before any of the 43 Super-Window hard caps fire AND that pair yields a complete 39-step SHA-256 collision. Write $Y_i = Y_{i,1} + Y_{i,2}$ where $Y_{i,1} \cdot Y_{i,2} = 0$ identically (since `goto done_cv;` fires on the 1st verified pair!).
- Let $E_i \in {0, 1}$ be the indicator that CV $i$ running **alone** from zeroed cap counters against the exact same 24 thresholds emits its 1st verified good pair before hitting any threshold AND yields a complete 39-step collision.

**Proof (100% Unconditional in $p_{\mathrm{cv}} \in [0, 1]$ — Zero Upper Bound Required on $p_{\mathrm{cv}}$ or $p_{\mathrm{tail}}$):**
1. **Exact i.i.d. property of $E_0, \dots, E_{24575}$:** Disjoint `independent-uniform-random256()` draws and fixed read-only `P1..P3` tables imply $E_0, \dots, E_{24575} \sim \mathrm{i.i.d.}\ \mathrm{Bernoulli}(p_{\mathrm{cv}})$ for an unknown exact probability $p_{\mathrm{cv}} \in [0, 1]$.
2. **Exact identity at $i = 0$ and pointwise monotonicity for all $i$:** When CV $0$ starts, all 24 cap counters equal `0`, so **$Y_0 \equiv E_0$ pointwise** ($\Pr[Y_0 = 1] = p_{\mathrm{cv}}$). Because all 24 counters are monotone non-decreasing across CVs with zero other cross-CV state, **$Y_i \le E_i$ pointwise** for all $i$, so $\Pr[Y_i = 1 \wedge Y_j = 1] \le \Pr[E_i = 1 \wedge E_j = 1] = p_{\mathrm{cv}}^2$ for all $0 \le i < j < 24,576$.
3. **Two-tier first-moment lower bound:** Under `H1`, `H2`, `H4`, and `H6`, since $Y_{i,1}$ and $Y_{i,2}$ are mutually exclusive,
   $$S := \sum_{i=0}^{24575} \Pr[Y_i = 1] = \sum_{i=0}^{24575} \Pr[Y_{i,1} = 1] + \sum_{i=0}^{24575} \Pr[Y_{i,2} = 1] \ge S_{\mathrm{LB}} := \mu_{\mathrm{t1,LB}} \cdot p_{\mathrm{tail,T1,LB}} + \mu_{\mathrm{t2,LB}} \cdot p_{\mathrm{tail,T2,LB}} = 84.3 \cdot 2^{-74.4528} + 94.5 \cdot 2^{-75.4175} = 2^{-67.4005539}.$$
4. **Exact unconditional 2-case split on $p_{\mathrm{cv}} \in [0, 1]$:** Let $p_{\mathrm{win}} := \Pr[\exists i : Y_i = 1]$.
   - **Case 1 ($p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$):** $p_{\mathrm{win}} \ge \Pr[Y_0 = 1] = p_{\mathrm{cv}} \ge S_{\mathrm{LB}}$.
   - **Case 2 ($p_{\mathrm{cv}} < S_{\mathrm{LB}}$):** By degree-2 Bonferroni inclusion-exclusion, $p_{\mathrm{win}} \ge S - \binom{24,576}{2}\, p_{\mathrm{cv}}^2 > S_{\mathrm{LB}} - 301{,}977{,}600\, S_{\mathrm{LB}}^2$.
   Since $301{,}977{,}600\, S_{\mathrm{LB}}^2 = 7.958e-33 < 2^{-106}$, unconditionally for every $p_{\mathrm{cv}} \in [0, 1]$:
   $$p_{\mathrm{win}} \ge p_{\mathrm{win,LB}} := S_{\mathrm{LB}} - 2^{-106} = 5.133476134961e-21.$$
5. **Exact i.i.d. fresh-coin amplification + `P0b` offline failure deduction:** Executing $G_{\mathrm{WIN}} = \lceil 0.504 / p_{\mathrm{win,LB}} \rceil = 98,179,086,986,988,650,496$ (`2^{66.412050}`) independent fresh-coin Super-Windows yields online collision probability $1 - (1 - p_{\mathrm{win}})^{G_{\mathrm{WIN}}} \ge 1 - e^{-0.504} = 0.395891$. Deducting the explicit offline `P0b` failure allowance $\varepsilon_{\mathrm{prep}} = 0.001$ (actual `P0b` failure over $2^{78}$ `F_8`-passing trials inside $2^{82}$ draws under direct Mode-3 7-carrier SMC `p_p0b >= 2^{-74.4528}` is $\le e^{-2^{69}} + (1 - 2^{-74.4528})^{2^{78}} \le 8.38e-06 \ll 0.001$, while `P0a, P1, P2, P3` are deterministic with failure `0`):
   $$\Pr_{\mathrm{coins}}[\text{complete 39-step SHA-256 collision}] \ge 0.395891 - 0.001 = \mathbf{0.394891 > 0.39}.$$

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All five modeling and statistical premises (`H1`, `H2`, `H4`, `H5`, `H6`) are explicitly disclosed in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v3+T2 engine, the steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint in Section 3.1) is at least `p_tail_T1_LB = 2^{-74.4528}` for Tier-1 (`OLD3`) pairs and at least `p_tail_T2_LB = 2^{-75.4175}` for Tier-2 (`NEW6`) pairs. *Evidence:* Participant-reported 100% schedule-consistent 64-replicate 7-carrier SMC (`140,867` independently recompressed `compress39` verified 39-step SHA-256 collisions across all 7 matched modes, `0` schedule mismatches, `0` verification failures, `0` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.4}` / `2^{-75.4}` Standard-IV collisions lie outside bounded 20s organizer container runs (measured up to `2^20` trial probes); relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`100% F_9`, `b_band = 5`) introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)` on either Tier-1 (`OLD3`) or Tier-2 (`NEW6`). *Evidence:* Matched exact-schedule 64-replicate 7-carrier SMC across BOTH tiers: Tier-1 Mode 1 frozen live `b_band = 5` (`2^{-74.3118}`, LCB `2^{-74.4134}`), Mode 2 engine `b_band = 5` (`2^{-74.2945}`, LCB `2^{-74.3803}`), vs Mode 0 uniform control (`2^{-74.3253}`, LCB `2^{-74.4273}`); AND Tier-2 `NEW6` Mode 1 frozen live (`2^{-75.2486}`, LCB `2^{-75.3555}`), Mode 2 engine `b_band = 5` (`2^{-75.2934}`, LCB `2^{-75.4174}`), vs Mode 0 uniform control (`2^{-75.2732}`, LCB `2^{-75.3720}`), priced strictly below the lowest LCB across ALL modes (`2^{-74.4528}` / `2^{-75.4175}`). *Limitation:* Audited across 64 live Tier-1 pairs, 64 live Tier-2 pairs, and engine-sampled `W_9`, not exhaustively over all `2^{512}` first blocks.
3. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, the expected counts of distinct CVs (out of `W_CV = 24,576` per capped Super-Window, stopping at 1 good pair/CV) emitting a verified 1st Tier-1 or Tier-2 good pair before hitting any of the 24 hard caps are at least `mu_t1_LB = 84.3` and `mu_t2_LB = 94.5`. *Evidence:* Pre-declared held-out 2,048-window (`w = 10000..12047`, `50,331,648` fresh uniform `B_0` CVs) live capped benchmark (`0 / 2,048` cap overflows, `177,312` Tier-1 + `198,499` Tier-2 = `375,811` verified 1-per-CV pairs, `0` failures; distribution-free Maurer-Pontil LCBs at 9-way Bonf. `alpha = 0.01/9`: `84.3159 > 84.3` and `94.5875 > 94.5`, raw vectors in Appendix A.1) plus full capped bit-sliced executable reference `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `50,331,648` held-out uniform `B_0` CVs to the exact uniform expectation over `{0,1}^{512}`.
4. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops (`17*2^{78}+2` branches on `equal32` results at `branch_if = 192`, `18*2^{78}+1` `add256` at `1,274`, `17*2^{78}+2` `uorder256` at `1,021`, `18*2^{78}-5` `uorder256`-fed branches and headroom at `cbranch256 = 1,532`; Appendix G.P0b), `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.086111`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 8.38e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 7-carrier SMC on `id=351` `(W_3..W_8)` (`25,047` verified `compress39` collisions, `0` failures, 9-way Bonf. LCB `2^{-74.4527}`), plus executable-consistency replay in `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^47`-op `P0a` and `2^82`-draw `P0b` executions exceed the bounded 20s organizer container limit; `P0..P3` is only `1.226%` of `B_total`.
5. **`H6-statistical-lcb-validity` (score-critical):** The participant-reported `2,048`-window (`w = 10000..12047`) and `64 × 7` exact-schedule 7-carrier SMC datasets in Appendix A are faithful, unselected outputs of the fixed-design frozen C implementations (`bench_r39_v3_t2_2048.c`, `smc39_v3_b5_exact_sched_64.c`, `smc39_v3_t2_7c_64.c`, `smc39_v3_t2_m02_64.c`) matching the exhibited `P1..P4` algorithm, AND the simultaneous 9-way Bonferroni (`alpha_i = 0.01/9 = 0.00111111`, family-wise `alpha = 0.01`) bounds — finite-sample distribution-free Maurer-Pontil Empirical Bernstein (`84.3159 > 84.3`, `94.5875 > 94.5`) on the `2,048` bounded Super-Windows and `99.889%` one-sided Student-t (`df = 63, t = 3.190389`) across the `64` independent fixed-design exact-schedule SMC replicates (`N_PART = 512`, `0` zero-pool failures, `0` schedule/verification failures, unbiased multinomial resampling) — are valid conservative lower bounds on `mu_t1`, `mu_t2`, `p_tail_T1`, `p_tail_T2`, and `p_p0b`. *Evidence:* Complete raw arrays embedded verbatim in Appendix A; direct organizer-sandbox cross-validation in `r39-e2e-claw-kernel` (20/20 bit-exact replay of Held-Out Window `10000`'s first `1,024` CVs `[208, 48298, 16575, 523, 1396, 59340, 25029, 30940, 5884, 2649, 2033, 2259, 1728, 1910, 10247, 587, 127, 107, 1, 2]` + `512`-CV unplanted organizer-seeded natural-distribution live yield run with `nat_live_vfail = 0`) and `r39-smc-tail-probe` (7-carrier disjoint union exact-schedule SMC replay on live Tier-1, live Tier-2 `NEW6`, and `P0b id=351` domains with `all_carriers_ok = 1, sched_exact_ok = 1, verif_fail = 0`), alongside Jarque-Bera normality tests, 20,000-resample studentized bootstrap-t LCBs, and distribution-free truncated Maurer-Pontil sensitivity bounds (`Section 7.1`). *Limitation:* Full `50.3M`-CV and `64 × 7 × 1M`-trial C runs exceed the organizer sandbox time limit and lack an organizer holdout nonce, so faithful C execution and Student-t SMC coverage are explicitly disclosed together here.

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`85.993259585623`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_step13_opt`)** | Step-13 `bad8` + direct `equal64` (`S9b_limb64_filter`) + normalized `CSB_MASK[88]` `SC/VEC` + `S7_r0_*` lockstep + `S2_pf_1w_lo/hi`, 9-way Bonf. (`84.3/94.5`, `2^{-74.4528}/2^{-75.4175}`) | **`85.993259585623`** | `0.000` |
| Immediate per-load branch | Add `equal1 + branch_if` (`+193` gates) to EVERY `25w/26w` `S8_S9` dynamic `load256` (`6,847,040`/win) | `86.033828` | `+0.041` |
| Mode-1 mean `p_tail` | Use 64-rep Live Mode-1 point estimates (`2^{-74.3118}`, `2^{-75.2486}`) instead of 99.889% t-LCBs | `85.844672` | `-0.149` |
| Distribution-free Hoeffding yield | Replace Maurer-Pontil (`84.32/94.59`) with Hoeffding (`79.73/89.75`) | `86.070180` | `+0.077` |
| Distribution-free truncated MP tail | Drop Student-t completely; use finite-sample DF Maurer-Pontil on truncated SMC (`n = 64`) | `87.043542` | `+1.050` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `86.239429` | `+0.246` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `86.981188` | `+0.988` |

---

## 8. Prior Art & Lineage Attribution

This Step-13 `bad8` + scalar-`csb` + `S7_r0` lockstep pure-algebraic derivative (`pkg_r39_coop8f0b_step13_opt`) breaks **`< 86.00`** at **`85.993259585623`**: **`-0.103461` bits** (`-3,444,995,327` gates/SW) below live review `#1` **`33cc2f11`** (`step12_opt`, previous `86.096720681040`), **`-0.177731` bits** (`-6,074,857,127` gates/SW) below **`2b610ed1`** (`86.170990988744`), **`-0.360354` bits** (`-13,147,458,643` gates/SW) below **`c6cf8125`** (`86.353613101938`), **`-0.406323` bits** (`-15,073,341,125` gates/SW) below **`bc70a5f4`** (`86.399582524313`), **`-0.7017` bits** below **`4e3e58ec`**, and **`-42.00` bits** below `sha256-r39-nominal-v2`, crediting the full `mooselumph/hashsmash-pareto/sha256` lineage (`33cc2f11, 2b610ed1, c6cf8125, bc70a5f4, 269be7db, 77ef344f, ec36c064, 4e3e58ec, 8f0b8121, e7f04bdc, 3ae1957a, 2f959905, 1580e717, 76d8a279, d3a46ae6, af429d1e, 34f315ca, ed3c6548, 7178e6ba, 3a14a131, d09c92ee, 38d764c9`):
1. **`2f959905` (Direct Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `2,048`-Window (`50,331,648` Uniform `B_0` CVs) Two-Tier Capped 1-Per-CV Counts (`win_id = 10000..12047`)

Pre-declared contiguous range `win_id = 10000..12047` (`n = 2,048` windows × `24,576` CVs = `50,331,648` fresh uniform 512-bit `B_0` CVs, `0 / 2,048` cap overflows across all 20 hard caps, `0 / 375,811` verification failures).

#### A.1.1 Tier-1 (`OLD3`) 1-Per-CV Counts `good_t1_vec[0..2047]`
- Sum = `177,312`, mean = `86.578125`, unbiased SD = `9.664360`, 9-way Bonferroni (`alpha = 0.01/9, B = 168`) Maurer-Pontil LCB = `84.315885` (Hoeffding LCB = `79.731757`). Values (32 integers per row):
```text
75,75,86,85,79,83,82,107,106,89,78,83,93,91,82,80,95,85,77,100,73,83,86,87,75,94,77,112,80,99,69,80
95,82,87,96,80,88,81,89,79,95,90,71,70,86,80,85,97,95,88,100,79,99,88,80,98,91,94,100,90,88,84,88
83,83,90,89,85,82,108,102,89,95,80,112,88,108,93,87,84,78,103,91,86,82,77,87,84,91,85,79,119,72,83,78
94,79,85,92,87,95,95,68,81,81,90,95,75,87,84,77,74,79,110,92,94,94,91,85,82,77,82,81,73,62,78,88
79,92,78,90,82,99,106,89,94,96,82,78,67,88,74,98,79,74,89,90,79,81,86,107,101,93,79,62,73,79,99,83
92,102,83,79,79,92,72,81,92,79,77,101,74,85,79,86,89,83,97,82,109,88,77,89,82,80,88,91,77,72,95,96
84,86,87,83,79,105,103,86,91,95,80,86,94,89,75,84,91,100,72,78,80,76,86,97,85,74,97,84,79,102,83,85
91,87,81,83,79,92,89,72,85,74,83,93,76,101,102,84,72,84,92,74,91,91,87,79,96,78,73,88,82,87,88,76
84,72,80,90,92,102,79,80,95,89,82,79,96,91,86,84,77,84,97,87,94,69,96,95,94,81,72,99,68,107,87,75
92,80,92,78,94,81,89,68,89,80,86,79,82,83,74,93,90,103,77,77,69,86,86,81,80,72,94,78,79,81,91,111
87,87,91,80,80,86,76,92,78,94,92,76,78,77,81,78,78,85,92,94,109,83,61,90,81,80,86,87,71,75,89,70
72,70,68,69,89,82,107,99,84,100,81,98,72,103,104,74,84,77,93,94,78,90,80,92,81,90,91,80,90,72,88,103
94,81,73,83,93,101,102,68,87,77,93,92,88,81,85,99,69,102,93,87,94,77,77,100,100,97,90,87,82,68,78,92
64,92,99,109,97,111,69,86,93,78,78,82,84,93,76,81,91,91,107,92,88,64,105,81,90,80,87,81,72,74,94,78
88,92,84,100,96,91,94,88,60,83,92,76,93,83,87,106,87,104,67,93,77,83,76,90,82,85,85,75,88,92,73,88
71,89,89,83,97,91,82,77,97,87,98,93,81,94,81,97,93,86,93,78,83,88,74,85,104,80,89,91,77,90,82,75
71,86,76,102,85,79,102,80,91,78,88,85,87,98,96,104,96,95,91,85,86,92,75,105,93,90,93,69,85,81,80,72
86,91,90,83,89,81,87,102,59,97,98,94,91,110,85,89,95,103,74,109,84,86,80,83,74,79,91,74,79,74,98,93
83,88,85,82,96,101,82,92,97,79,86,81,109,71,99,75,78,82,82,78,88,93,97,90,101,91,97,88,87,85,76,82
73,97,83,92,81,86,91,79,95,78,79,106,81,80,95,95,93,95,66,89,100,83,90,103,80,80,82,82,104,90,90,88
82,98,80,78,87,74,85,104,83,94,105,85,85,81,74,87,106,89,89,74,87,81,84,79,98,72,98,99,95,83,88,92
78,88,85,93,81,79,99,74,106,98,88,109,87,79,82,82,80,78,77,94,100,84,94,83,99,93,72,76,91,90,100,91
85,91,77,95,72,83,76,88,100,82,98,89,100,82,89,94,92,89,83,79,77,110,96,103,84,74,84,92,84,89,100,91
72,93,86,88,101,88,89,94,82,87,83,95,84,100,86,100,99,76,80,93,78,90,82,96,84,86,81,79,80,95,80,90
83,91,84,95,84,82,94,84,106,76,79,77,70,88,73,82,88,106,93,92,83,75,81,99,82,93,78,79,81,75,80,86
77,98,81,92,86,82,56,78,71,89,84,86,80,95,85,91,91,80,83,88,80,78,81,81,76,101,85,84,92,90,103,98
77,104,63,66,96,77,87,90,109,89,89,100,93,93,75,86,106,73,77,75,85,91,90,85,91,75,71,71,82,87,104,87
87,115,104,86,90,102,86,93,85,91,97,83,102,89,86,88,68,87,95,81,87,94,91,78,97,92,89,82,99,80,77,75
96,88,88,90,84,87,89,84,86,76,70,92,100,83,72,63,97,80,82,103,80,88,66,67,97,97,78,77,101,76,88,68
90,84,77,95,108,91,94,76,74,83,92,81,86,72,92,115,77,83,85,89,81,98,79,85,60,99,85,65,75,87,92,88
72,87,91,79,98,74,81,87,78,93,92,95,98,96,89,91,96,116,82,96,88,95,103,82,80,94,72,96,76,87,86,94
90,77,94,100,88,88,91,87,68,65,80,72,100,88,106,70,82,86,96,105,91,101,82,87,82,106,84,95,88,75,96,79
80,78,72,90,85,64,85,88,92,69,86,70,93,98,89,93,84,93,88,90,86,89,88,75,95,83,94,71,84,97,93,82
86,93,96,90,70,91,94,82,80,96,83,98,89,84,77,81,83,98,75,83,71,93,77,77,95,97,92,88,81,91,78,98
98,77,92,84,98,68,75,82,82,92,112,87,76,111,97,65,74,77,77,83,86,86,104,92,84,92,86,96,84,92,98,107
93,94,92,87,88,88,90,80,72,86,100,89,62,98,76,59,68,88,96,86,67,86,97,85,78,95,89,74,85,85,96,87
78,97,104,86,96,75,90,87,90,86,75,98,82,79,97,100,74,93,74,87,81,92,93,94,88,83,95,89,87,73,98,85
79,94,78,79,86,110,89,101,79,92,81,100,70,95,83,91,68,80,103,92,71,84,91,93,100,90,77,95,87,88,78,83
86,85,80,72,100,95,92,82,67,82,83,89,116,74,88,90,96,97,83,95,87,80,94,80,82,95,90,85,84,92,108,86
82,77,78,80,81,93,94,78,82,87,91,94,87,101,89,90,79,81,76,71,77,85,92,81,93,74,97,88,71,73,85,90
78,101,82,90,110,94,84,93,82,95,84,88,86,88,95,82,81,91,83,98,81,84,82,87,96,93,89,82,85,78,83,90
76,76,94,73,96,94,67,86,75,75,82,91,70,91,92,88,81,89,89,99,90,95,82,89,71,74,97,89,98,104,97,84
86,70,87,89,83,108,102,98,84,85,84,94,95,85,88,96,75,92,76,86,84,101,101,87,91,92,78,104,73,67,86,96
75,115,90,109,81,92,93,89,82,94,91,93,87,89,72,69,85,88,106,81,71,82,94,95,106,86,90,98,78,104,76,82
100,99,82,96,86,78,108,99,82,89,106,88,92,85,93,90,68,89,90,81,82,86,84,82,84,99,85,91,87,102,95,87
80,94,80,90,110,88,75,94,87,88,86,77,100,89,86,79,82,100,85,68,76,79,85,93,89,83,81,87,89,66,94,86
84,89,74,82,91,81,92,74,87,68,69,104,85,90,63,95,83,93,91,67,97,83,98,63,67,96,86,107,103,104,61,87
85,89,82,75,99,86,88,76,83,90,94,77,75,98,73,70,80,88,80,80,84,84,88,67,89,93,92,84,107,81,88,94
96,81,79,89,94,78,90,80,79,111,90,67,73,94,101,84,86,70,100,98,79,96,76,87,87,68,75,91,77,104,95,95
84,101,83,80,82,85,87,76,86,84,88,90,76,92,80,92,84,96,86,94,82,95,106,90,80,89,65,88,90,79,96,77
61,74,95,73,94,85,84,109,83,87,79,79,86,87,95,87,85,104,80,81,65,81,98,77,97,87,98,73,100,92,86,106
67,89,80,90,84,79,79,74,85,85,77,88,77,90,78,105,66,70,80,99,91,73,84,92,89,92,76,84,95,84,86,79
91,95,83,106,92,87,84,78,79,99,93,95,87,63,97,83,77,75,83,103,78,69,80,90,92,93,85,85,94,92,97,99
81,87,79,87,86,88,72,95,80,95,89,85,84,87,92,84,94,87,94,70,74,80,71,99,84,89,85,68,93,76,102,100
99,91,85,87,81,83,95,79,83,68,71,75,86,78,76,99,82,84,103,98,79,93,88,89,83,79,72,77,76,72,84,88
93,81,77,79,103,85,88,76,109,76,87,78,93,88,91,83,94,76,88,86,94,116,86,80,93,92,92,79,96,86,99,87
74,80,94,87,99,97,86,90,72,92,98,105,81,96,93,79,98,81,81,90,74,94,98,90,77,91,92,80,105,84,88,70
93,93,83,91,87,63,92,79,93,67,83,84,74,91,96,90,80,95,77,72,96,86,93,92,114,71,106,90,90,97,74,92
97,100,94,79,94,92,67,99,82,89,95,96,99,80,84,83,85,87,93,78,94,111,93,93,82,86,80,85,99,71,99,94
88,76,76,91,85,99,84,91,82,96,69,96,85,79,78,82,80,93,69,104,73,78,87,78,86,93,77,99,87,107,102,101
110,81,85,77,74,95,98,89,83,74,82,84,92,92,83,97,82,73,97,88,83,108,76,86,96,83,79,83,82,96,88,98
77,94,72,99,81,98,84,94,94,76,87,83,76,84,86,93,88,85,88,80,82,89,88,87,90,70,86,87,106,80,92,81
91,91,99,84,86,79,91,78,78,112,90,83,98,79,84,90,93,76,87,78,93,85,88,90,74,69,88,96,81,76,86,110
86,95,75,102,87,79,82,88,96,74,78,88,92,77,79,80,86,83,95,84,74,79,73,98,83,83,85,98,74,82,79,82
```

#### A.1.2 Tier-2 (`NEW6`) 1-Per-CV Counts `good_t2_vec[0..2047]`
- Sum = `198,499`, mean = `96.923340`, unbiased SD = `9.725820`, 9-way Bonferroni (`alpha = 0.01/9, B = 176`) Maurer-Pontil LCB = `94.587489` (Hoeffding LCB = `89.750955`). Values (32 integers per row):
```text
91,102,97,106,88,101,84,113,86,94,107,107,109,96,75,88,103,94,98,92,128,98,92,110,110,106,106,106,98,101,104,97
102,114,84,100,113,110,80,78,102,86,92,86,121,102,100,86,92,93,105,98,95,99,94,102,105,94,114,84,88,106,96,85
91,92,87,93,114,96,88,93,91,118,89,123,100,83,86,95,96,87,90,91,88,96,105,94,103,104,103,104,100,81,78,82
99,93,95,93,104,85,93,105,93,109,101,91,76,84,88,74,103,98,95,81,114,109,95,99,96,103,83,84,88,97,88,101
100,92,94,104,95,94,112,97,101,89,85,93,84,112,93,104,104,105,101,86,97,101,111,100,102,106,105,116,89,88,111,81
103,86,110,86,88,100,92,110,114,90,101,96,91,110,81,99,88,112,96,97,83,89,102,80,101,78,96,102,107,93,93,83
102,114,74,90,102,104,91,108,85,92,91,96,92,84,85,100,88,91,87,88,96,92,97,87,105,97,91,109,109,106,89,93
102,96,94,103,107,90,107,93,110,107,96,104,112,95,98,97,87,100,99,101,101,100,86,109,96,88,93,108,93,95,81,96
89,82,109,98,103,79,104,86,90,96,109,96,95,97,100,93,84,100,103,96,93,105,101,113,89,85,95,103,93,111,90,87
89,101,98,108,86,99,101,109,96,87,99,97,116,97,91,110,98,104,99,92,93,88,94,101,120,98,86,87,108,102,101,88
87,108,88,102,92,96,106,88,97,87,106,104,93,97,97,99,100,88,92,93,79,79,94,103,90,97,89,92,88,107,105,73
104,100,102,102,114,91,104,104,104,99,110,109,91,104,97,88,104,92,96,102,91,89,99,106,99,87,84,103,117,97,101,81
107,89,101,106,104,100,110,96,87,90,94,91,102,95,100,89,96,94,104,73,118,94,81,100,75,96,103,87,94,106,94,102
82,88,95,91,110,102,109,95,113,97,89,111,83,92,90,109,92,94,117,106,117,96,113,91,93,110,89,82,88,88,89,94
100,99,97,77,111,109,96,98,92,88,110,81,88,97,105,94,90,93,101,89,86,99,94,91,98,91,110,101,98,82,96,108
114,92,93,105,97,89,99,99,100,89,101,125,96,100,93,76,112,99,103,100,89,91,85,91,99,94,105,98,90,98,98,107
96,95,123,86,92,92,101,92,92,96,99,94,94,83,80,99,98,86,96,90,87,91,87,101,95,109,90,104,90,97,107,92
111,76,83,87,97,97,84,85,104,112,105,114,83,95,106,100,99,107,108,87,95,100,96,108,100,100,97,97,107,101,84,92
101,89,90,95,86,95,81,101,87,103,91,89,90,121,91,87,104,98,89,76,104,93,97,111,85,99,86,83,94,97,100,103
100,106,101,96,122,101,94,100,107,108,93,83,112,94,98,87,108,79,99,90,122,98,84,93,102,100,96,100,103,87,123,91
94,114,93,93,78,104,96,87,113,91,76,76,95,97,103,98,85,104,106,104,78,88,114,97,86,100,122,111,104,96,117,99
85,110,112,112,112,109,101,97,105,87,89,93,91,95,101,91,91,81,96,106,97,89,104,103,88,99,81,86,92,98,101,107
92,97,92,117,93,83,88,93,102,91,119,87,74,100,101,92,103,80,83,100,92,121,84,87,94,94,107,95,93,88,87,103
104,84,95,86,91,92,100,96,102,88,106,99,81,125,82,95,116,115,89,97,108,86,104,93,102,112,106,83,108,89,103,103
104,95,98,111,98,100,89,88,97,101,104,116,95,108,86,90,99,82,98,108,102,104,111,82,94,112,92,91,97,95,103,112
94,116,104,117,101,91,77,112,100,120,98,97,97,99,88,95,96,89,94,101,91,121,100,102,81,84,108,100,113,87,87,90
115,96,113,85,106,95,96,97,103,89,80,87,111,103,94,94,105,96,98,101,95,90,100,99,90,111,110,103,103,109,85,105
106,90,98,109,95,100,90,96,79,99,92,77,110,111,99,98,109,114,91,86,104,80,101,93,104,97,84,101,83,85,98,114
97,99,82,100,102,96,92,111,129,97,100,103,91,103,97,86,96,95,85,100,82,81,109,95,95,102,82,82,101,100,102,104
78,93,102,89,99,86,85,103,92,111,116,97,97,90,111,108,98,85,90,97,90,115,102,83,105,98,87,74,86,99,100,123
89,91,99,101,91,97,95,89,106,96,130,87,82,89,93,100,112,98,100,94,97,93,108,99,88,99,110,96,99,79,108,97
101,81,87,115,96,123,114,95,99,109,95,115,94,89,98,91,94,93,103,97,84,102,96,94,91,79,84,116,98,109,96,103
117,84,106,73,94,102,73,100,90,78,94,91,86,87,81,114,103,98,105,99,80,103,101,97,104,92,99,85,124,90,101,118
108,94,95,111,100,105,84,94,84,102,99,86,95,109,111,82,99,97,97,101,101,93,90,111,112,93,79,96,96,95,97,100
100,110,102,106,97,104,87,91,108,106,106,111,81,117,89,105,94,85,89,102,97,111,107,99,90,102,95,84,101,99,86,113
107,101,83,88,88,99,104,99,103,101,109,107,87,80,96,105,90,97,107,99,123,99,102,112,94,104,96,91,96,105,99,92
85,102,99,83,68,122,99,100,113,109,106,98,104,104,103,102,109,90,102,102,99,99,91,85,102,100,100,107,86,88,105,98
73,93,104,103,85,89,91,99,95,95,88,103,99,96,101,97,101,98,100,96,102,87,104,109,104,85,90,89,91,111,101,101
92,104,92,89,114,100,83,104,92,79,97,98,77,104,102,89,107,81,105,104,110,114,97,98,100,91,92,86,97,103,94,96
111,119,84,89,108,99,98,105,103,102,92,96,92,104,92,102,94,78,87,92,102,102,103,90,82,96,106,86,89,96,82,102
82,104,123,97,106,94,111,103,96,105,88,111,81,93,99,113,80,95,100,97,92,107,109,97,98,111,96,95,100,109,91,108
94,87,86,110,107,88,93,90,91,111,91,106,106,95,98,95,114,91,92,113,101,80,89,92,100,89,101,110,103,114,85,92
75,91,98,96,94,100,93,83,102,98,89,94,91,93,97,94,88,86,107,76,93,91,97,89,94,94,78,80,92,96,91,138
86,78,94,109,105,97,76,85,110,92,86,99,96,97,100,101,102,83,100,92,108,94,102,104,103,102,88,93,103,111,103,91
110,102,92,82,88,99,94,93,97,101,84,99,105,92,101,124,95,111,84,88,89,115,91,96,94,98,91,107,91,74,108,107
90,104,94,95,111,101,102,96,92,96,101,106,91,83,103,100,89,89,104,85,91,86,95,86,91,100,113,103,118,87,97,107
118,107,91,91,97,103,103,85,91,99,85,105,96,93,97,99,76,115,104,96,91,92,101,80,107,107,113,98,95,114,108,107
99,94,96,89,84,104,90,97,81,89,92,107,93,93,89,90,105,97,89,92,85,99,96,76,97,102,93,105,81,102,99,93
98,96,93,94,91,109,96,114,84,102,88,109,95,100,114,92,91,99,90,94,113,102,92,99,85,111,96,97,101,112,97,96
106,109,88,103,94,93,94,99,110,99,102,101,92,109,97,100,94,89,98,101,109,93,95,106,101,95,102,104,92,113,90,98
109,81,90,99,84,92,99,116,103,81,89,111,103,81,93,92,85,109,97,93,83,67,94,91,87,98,84,87,85,96,114,111
90,108,97,98,101,87,100,111,110,90,91,101,96,96,83,95,108,91,96,106,99,104,98,83,102,104,90,97,106,103,99,102
88,96,94,83,90,108,92,92,91,100,102,108,94,96,89,90,108,114,106,93,93,90,88,115,97,94,81,101,93,70,91,91
101,94,85,102,90,109,83,100,98,98,82,98,104,114,105,91,96,70,108,104,103,97,98,102,101,94,69,97,112,95,95,99
93,108,92,99,110,98,94,105,78,88,82,89,91,114,103,85,92,97,94,103,103,99,90,105,95,93,90,101,110,100,113,90
96,105,104,94,96,93,95,96,99,97,92,97,98,89,98,86,90,73,81,95,102,116,104,105,92,89,102,88,78,105,81,86
97,109,102,97,112,102,101,95,107,86,95,90,103,88,86,94,105,88,83,104,87,103,105,102,113,90,87,90,84,110,106,103
90,94,108,100,98,93,90,82,89,84,100,93,86,110,120,97,101,90,94,95,85,106,85,92,94,98,89,96,79,93,92,101
93,110,96,96,94,110,92,114,78,93,88,105,83,98,79,89,91,89,88,79,95,87,130,101,92,95,90,107,77,95,108,112
111,94,105,101,105,81,95,89,102,107,98,98,93,78,96,94,97,92,115,102,109,107,107,105,92,95,107,90,81,107,89,85
87,99,86,100,92,93,104,96,106,100,95,104,91,96,105,99,126,99,78,92,117,91,107,84,95,89,81,95,114,71,98,97
118,90,100,93,89,100,101,75,110,90,77,114,105,96,107,108,102,98,113,113,94,100,88,104,95,107,111,111,103,100,100,80
87,98,110,86,82,103,103,102,93,90,110,120,105,99,118,89,107,95,120,93,97,88,102,82,89,88,88,76,104,92,113,84
101,99,101,86,105,103,90,81,96,99,104,85,82,110,108,105,116,90,91,126,81,88,83,103,89,80,103,83,106,84,98,110
```

### A.2 Raw `64`-Replicate 100% Schedule-Consistent 7-Carrier SMC Estimates & Stage Pool Diagnostics

Fixed design (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, mirrored in `experiments/verify_smc_tail_sample.py`): `REPS = 64` independent replicates, `N_PART = 512`, `stage_l = [512, 2048, 2048, 128, 256]`, `7` formally bit-disjoint signed carriers (`21/21` pairs disjoint), exact `s0_inv` bijection recovering `M[3..7]` from `W[18..22]` (`sched_fail = 0`), strict forward message expansion `W[16..38]` from `M[0..15]` (`N_TRIALS = 1,048,576` draws/replicate/carrier covering exact row `23..38`), independent full 39-step `compress39(CV_cand, M) == compress39(CV_cand, M')` check on EVERY hit (`140,867 / 140,867` PASS across all 7 matched modes, `verif_fail = 0`, `sched_fail = 0`, `zero_pool_fails = 0`).

#### Tier-1 Mode 1 (Frozen live mx[9] from 64 distinct v3 b_band=5 Tier-1 Standard-IV pairs, 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `25,332` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 4.26495979e-23` (`2^-74.3118`), `sd = 7.27281924e-24`, `se = 9.09102405e-25` (`se/mean = 0.0213`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `3.97492076e-23` (`2^-74.4134`).
- Distribution & resampling diagnostics: skewness = `+0.3563`, excess kurtosis = `-0.3216`, Jarque-Bera = `1.630` (`p = 0.4427`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-74.4024`, studentized bootstrap-t LCB = `2^-74.4111`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.6)`, `0/64` clipped) = `2^-75.4234`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[700, 1221, 530, 1905, 876]`; mean pool size: `[771.8, 1287.7, 679.2, 2047.6, 1022.0]`; mean stage `log2` survival: `[-18.4089, -13.9919, -15.1852, -5.0007, -8.0058]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
4.435686e-23,4.271193e-23,4.621196e-23,4.055693e-23,3.522396e-23,4.425184e-23,4.584026e-23,3.671465e-23
4.755166e-23,5.837041e-23,4.609767e-23,4.686180e-23,4.248074e-23,4.968062e-23,5.468913e-23,3.249573e-23
3.681479e-23,5.016571e-23,4.253207e-23,5.136222e-23,5.195774e-23,5.413909e-23,3.935732e-23,3.811163e-23
5.058777e-23,3.273477e-23,4.233782e-23,4.393537e-23,4.011752e-23,3.085942e-23,4.151680e-23,4.490546e-23
3.632813e-23,4.019444e-23,5.008858e-23,4.539268e-23,3.474156e-23,4.233128e-23,4.656415e-23,3.381592e-23
6.288494e-23,4.258444e-23,3.379614e-23,5.142002e-23,4.565823e-23,4.101604e-23,2.863738e-23,3.347005e-23
3.284764e-23,5.341399e-23,4.685972e-23,3.655550e-23,3.635604e-23,3.676712e-23,5.226789e-23,3.758326e-23
3.471827e-23,4.548592e-23,3.407242e-23,3.984146e-23,4.424636e-23,3.945359e-23,5.047810e-23,3.417137e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.2552,-74.3097,-74.1961,-74.3844,-74.5878,-74.2586,-74.2077,-74.5280,-74.1549,-73.8591,-74.1997,-74.1759,-74.3175,-74.0917,-73.9531,-74.7041
-74.5241,-74.0776,-74.3158,-74.0436,-74.0270,-73.9677,-74.4277,-74.4741,-74.0656,-74.6935,-74.3224,-74.2690,-74.4001,-74.7786,-74.3507,-74.2375
-74.5433,-74.3974,-74.0799,-74.2219,-74.6077,-74.3226,-74.1851,-74.6466,-73.7516,-74.3140,-74.6475,-74.0420,-74.2135,-74.3682,-74.8864,-74.6615
-74.6886,-73.9871,-74.1760,-74.5343,-74.5422,-74.5259,-74.0184,-74.4943,-74.6087,-74.2189,-74.6357,-74.4101,-74.2588,-74.4242,-74.0687,-74.6316
```

#### Tier-1 Mode 2 (Engine projA_21a_8b - projB_21a_8b b_band=5 [100% F_9] distribution, 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `25,443` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 4.31656276e-23` (`2^-74.2945`), `sd = 6.25486222e-24`, `se = 7.81857777e-25` (`se/mean = 0.0181`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `4.06711971e-23` (`2^-74.3803`).
- Distribution & resampling diagnostics: skewness = `+0.6203`, excess kurtosis = `+1.5500`, Jarque-Bera = `10.510` (`p = 0.0052`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-74.3751`, studentized bootstrap-t LCB = `2^-74.3724`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.6)`, `0/64` clipped) = `2^-75.3515`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[711, 1174, 419, 1954, 920]`; mean pool size: `[766.3, 1287.3, 676.6, 2042.5, 1026.2]`; mean stage `log2` survival: `[-18.4188, -13.9925, -15.1933, -5.0042, -7.9986]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
3.782579e-23,4.627267e-23,4.503854e-23,4.449629e-23,4.241161e-23,4.291830e-23,3.925267e-23,3.867462e-23
4.555081e-23,4.246840e-23,4.135233e-23,4.205588e-23,3.696815e-23,4.755287e-23,3.817635e-23,4.691619e-23
4.081566e-23,4.512331e-23,4.840170e-23,4.640308e-23,3.752847e-23,4.004395e-23,4.223012e-23,3.781431e-23
4.562928e-23,4.292573e-23,4.215433e-23,4.039717e-23,4.295200e-23,4.465214e-23,4.608813e-23,3.790157e-23
3.205337e-23,3.499849e-23,5.036551e-23,4.738501e-23,4.277311e-23,5.247275e-23,5.257313e-23,3.976359e-23
3.861090e-23,5.720857e-23,5.018534e-23,4.078676e-23,4.930229e-23,4.383165e-23,5.064692e-23,5.001122e-23
4.252951e-23,4.144203e-23,4.264814e-23,4.794408e-23,6.482047e-23,3.397469e-23,3.808903e-23,3.647532e-23
4.214625e-23,5.664560e-23,4.471512e-23,3.178876e-23,3.849331e-23,4.264383e-23,3.851410e-23,2.776887e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.4850,-74.1942,-74.2332,-74.2507,-74.3199,-74.3028,-74.4316,-74.4530,-74.2169,-74.3180,-74.3564,-74.3320,-74.5181,-74.1548,-74.4717,-74.1743
-74.3752,-74.2305,-74.1293,-74.1901,-74.4964,-74.4028,-74.3261,-74.4854,-74.2144,-74.3025,-74.3287,-74.3901,-74.3016,-74.2456,-74.2000,-74.4821
-74.7239,-74.5971,-74.0719,-74.1599,-74.3076,-74.0128,-74.0100,-74.4129,-74.4553,-73.8881,-74.0771,-74.3762,-74.1027,-74.2724,-74.0639,-74.0821
-74.3159,-74.3533,-74.3119,-74.1430,-73.7079,-74.6399,-74.4750,-74.5374,-74.3289,-73.9024,-74.2436,-74.7358,-74.4597,-74.3120,-74.4590,-74.9309
```

#### Tier-1 Mode 0 (Uniform F_9(W_9) control, 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `24,908` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 4.22522930e-23` (`2^-74.3253`), `sd = 7.23140931e-24`, `se = 9.03926164e-25` (`se/mean = 0.0214`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `3.93684169e-23` (`2^-74.4273`).
- Distribution & resampling diagnostics: skewness = `+0.3956`, excess kurtosis = `-0.5502`, Jarque-Bera = `2.477` (`p = 0.2899`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-74.4212`, studentized bootstrap-t LCB = `2^-74.4216`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.6)`, `0/64` clipped) = `2^-75.4513`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[704, 1185, 526, 1968, 894]`; mean pool size: `[774.0, 1275.0, 681.0, 2049.7, 1016.0]`; mean stage `log2` survival: `[-18.405, -14.0064, -15.1811, -4.9991, -8.0139]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
3.987915e-23,3.481661e-23,5.200957e-23,5.198698e-23,2.853461e-23,3.623915e-23,5.041209e-23,6.040657e-23
5.640703e-23,3.971190e-23,4.412106e-23,4.401810e-23,3.195695e-23,3.291537e-23,3.041568e-23,3.900515e-23
5.000469e-23,3.240471e-23,3.657850e-23,3.494310e-23,4.592321e-23,4.425384e-23,5.370764e-23,5.289358e-23
5.321525e-23,3.686387e-23,4.025969e-23,4.082299e-23,3.274469e-23,3.633384e-23,4.530446e-23,3.741091e-23
3.852439e-23,4.273151e-23,3.952735e-23,4.050441e-23,4.919029e-23,4.082891e-23,3.408143e-23,4.260371e-23
3.886417e-23,4.507566e-23,5.675485e-23,3.704089e-23,4.409995e-23,3.815296e-23,5.040762e-23,5.045886e-23
4.929794e-23,3.516326e-23,4.432216e-23,3.998436e-23,4.115869e-23,4.062231e-23,5.247621e-23,3.327999e-23
3.367515e-23,4.543684e-23,4.396025e-23,4.547533e-23,4.191202e-23,4.838077e-23,3.552801e-23,3.812557e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.4087,-74.6046,-74.0256,-74.0262,-74.8916,-74.5468,-74.0706,-73.8096,-73.9085,-74.4148,-74.2629,-74.2662,-74.7282,-74.6856,-74.7995,-74.4407
-74.0823,-74.7081,-74.5334,-74.5993,-74.2051,-74.2585,-73.9792,-74.0013,-73.9925,-74.5221,-74.3950,-74.3750,-74.6931,-74.5430,-74.2247,-74.5009
-74.4586,-74.3090,-74.4215,-74.3863,-74.1060,-74.3748,-74.6354,-74.3134,-74.4459,-74.2320,-73.8996,-74.5152,-74.2636,-74.4726,-74.0707,-74.0692
-74.1028,-74.5903,-74.2563,-74.4049,-74.3631,-74.3821,-74.0127,-74.6697,-74.6527,-74.2205,-74.2681,-74.2193,-74.3370,-74.1299,-74.5754,-74.4736
```

#### Tier-1 Mode 3 (Exact P0b id=351 domain: uniform W_3..W_7 + W_8 in F_8, frozen MP_351[9], 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `25,047` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 4.13406872e-23` (`2^-74.3568`), `sd = 6.66539736e-24`, `se = 8.33174670e-25` (`se/mean = 0.0202`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `3.86825359e-23` (`2^-74.4527`).
- Distribution & resampling diagnostics: skewness = `+1.1274`, excess kurtosis = `+2.3196`, Jarque-Bera = `27.906` (`p = 0.0000`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-74.4417`, studentized bootstrap-t LCB = `2^-74.4387`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-73.6)`, `0/64` clipped) = `2^-75.4996`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[718, 1214, 547, 1953, 903]`; mean pool size: `[768.5, 1287.7, 670.2, 2048.8, 1020.8]`; mean stage `log2` survival: `[-18.415, -13.9918, -15.205, -4.9998, -8.0064]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
3.937083e-23,4.298950e-23,3.682126e-23,3.723458e-23,3.730039e-23,5.298321e-23,3.481546e-23,4.641080e-23
3.779957e-23,5.102400e-23,3.442061e-23,3.665335e-23,3.447161e-23,3.889557e-23,3.600265e-23,4.059210e-23
4.194880e-23,3.350332e-23,6.684260e-23,3.691016e-23,4.201389e-23,5.082580e-23,4.115971e-23,3.885869e-23
4.130457e-23,5.447581e-23,4.367393e-23,3.111144e-23,3.863243e-23,2.950795e-23,3.793518e-23,3.928400e-23
4.754472e-23,3.568467e-23,4.312493e-23,4.832818e-23,4.474013e-23,4.248414e-23,5.819279e-23,4.326511e-23
4.568822e-23,4.697641e-23,3.899388e-23,4.721708e-23,4.479619e-23,3.476909e-23,3.741372e-23,4.097403e-23
4.123227e-23,4.493949e-23,4.797644e-23,3.892879e-23,3.003364e-23,3.286160e-23,3.842834e-23,3.630678e-23
3.923637e-23,4.301912e-23,3.973711e-23,4.741914e-23,3.460513e-23,4.320156e-23,3.737575e-23,4.453537e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-74.4272,-74.3004,-74.5238,-74.5077,-74.5052,-73.9988,-74.6046,-74.1899,-74.4860,-74.0532,-74.6211,-74.5304,-74.6189,-74.4447,-74.5562,-74.3831
-74.3357,-74.6600,-73.6636,-74.5203,-74.3335,-74.0588,-74.3631,-74.4461,-74.3580,-73.9587,-74.2776,-74.7669,-74.4545,-74.8432,-74.4808,-74.4304
-74.1551,-74.5690,-74.2958,-74.1315,-74.2428,-74.3174,-73.8635,-74.2911,-74.2125,-74.1724,-74.4411,-74.1650,-74.2410,-74.6065,-74.5008,-74.3696
-74.3606,-74.2364,-74.1420,-74.4435,-74.8178,-74.6879,-74.4622,-74.5441,-74.4322,-74.2994,-74.4139,-74.1589,-74.6134,-74.2933,-74.5022,-74.2494
```

#### Tier-2 Mode 1 (Frozen live mx[9] from 64 distinct v3 NEW6 Tier-2 Standard-IV pairs, 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `13,513` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 2.22800311e-23` (`2^-75.2486`), `sd = 3.98864058e-24`, `se = 4.98580073e-25` (`se/mean = 0.0224`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `2.06893667e-23` (`2^-75.3555`).
- Distribution & resampling diagnostics: skewness = `+0.2645`, excess kurtosis = `-0.5240`, Jarque-Bera = `1.478` (`p = 0.4776`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-75.3457`, studentized bootstrap-t LCB = `2^-75.3507`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-74.6)`, `0/64` clipped) = `2^-76.3130`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[708, 1216, 449, 1965, 927]`; mean pool size: `[764.6, 1282.2, 660.4, 2042.7, 1031.6]`; mean stage `log2` survival: `[-18.4223, -13.9978, -15.2292, -5.004, -7.9916]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
1.748382e-23,2.390225e-23,2.568197e-23,2.301668e-23,2.791880e-23,1.638174e-23,2.921368e-23,2.314244e-23
2.565926e-23,2.230767e-23,2.440602e-23,1.753005e-23,2.162820e-23,2.067084e-23,2.691674e-23,1.863988e-23
2.084362e-23,2.479720e-23,2.057220e-23,1.939089e-23,3.014094e-23,2.488554e-23,1.815266e-23,1.851010e-23
2.284507e-23,2.532897e-23,2.532719e-23,2.550633e-23,1.932047e-23,1.934827e-23,2.433553e-23,2.073862e-23
2.039048e-23,1.758628e-23,2.194251e-23,1.890504e-23,2.153238e-23,2.393637e-23,2.694450e-23,2.103379e-23
2.302287e-23,1.992454e-23,2.169069e-23,1.415322e-23,1.791422e-23,2.404716e-23,2.505675e-23,1.563545e-23
2.622347e-23,2.317477e-23,3.109383e-23,2.849521e-23,1.668830e-23,3.126137e-23,2.351370e-23,1.777561e-23
2.246511e-23,2.886449e-23,2.383963e-23,1.869508e-23,1.930076e-23,2.212441e-23,1.798003e-23,1.616633e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-75.5983,-75.1472,-75.0436,-75.2017,-74.9231,-75.6923,-74.8577,-75.1938,-75.0449,-75.2468,-75.1171,-75.5945,-75.2914,-75.3567,-74.9758,-75.5060
-75.3447,-75.0942,-75.3637,-75.4490,-74.8126,-75.0890,-75.5442,-75.5160,-75.2125,-75.0636,-75.0637,-75.0535,-75.4542,-75.4521,-75.1213,-75.3520
-75.3765,-75.5899,-75.2706,-75.4856,-75.2978,-75.1451,-74.9744,-75.3316,-75.2013,-75.4098,-75.2873,-75.9032,-75.5632,-75.1385,-75.0791,-75.7595
-75.0135,-75.1918,-74.7677,-74.8936,-75.6655,-74.7600,-75.1708,-75.5744,-75.2367,-74.8751,-75.1510,-75.5017,-75.4557,-75.2587,-75.5580,-75.7114
```

#### Tier-2 Mode 2 (Engine projA_21a_8b - projB_21a_8b b_band=5 [100% F_9] on 64 real v3 NEW6 pairs, 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `13,267` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 2.15988449e-23` (`2^-75.2934`), `sd = 4.45946622e-24`, `se = 5.57433277e-25` (`se/mean = 0.0258`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `1.98204159e-23` (`2^-75.4174`).
- Distribution & resampling diagnostics: skewness = `+0.0720`, excess kurtosis = `+0.2297`, Jarque-Bera = `0.196` (`p = 0.9066`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-75.4063`, studentized bootstrap-t LCB = `2^-75.4247`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-74.6)`, `0/64` clipped) = `2^-76.4417`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[708, 1217, 474, 1958, 896]`; mean pool size: `[768.5, 1283.5, 657.1, 2048.7, 1016.5]`; mean stage `log2` survival: `[-18.4152, -13.9965, -15.2334, -4.9998, -8.0129]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
2.464288e-23,1.804868e-23,2.390773e-23,2.023506e-23,1.441065e-23,2.034458e-23,2.371605e-23,1.622625e-23
1.349146e-23,2.604853e-23,1.772600e-23,2.415051e-23,2.277340e-23,1.999605e-23,2.025031e-23,2.369884e-23
2.405134e-23,2.513334e-23,2.657508e-23,1.886014e-23,1.577974e-23,1.226780e-23,1.721764e-23,2.815614e-23
1.637833e-23,2.419550e-23,2.031639e-23,2.385292e-23,2.418128e-23,2.032249e-23,1.642603e-23,2.352234e-23
2.082762e-23,1.327547e-23,1.924192e-23,2.147508e-23,2.318966e-23,2.134584e-23,2.886063e-23,3.176954e-23
2.236342e-23,2.168596e-23,1.314602e-23,2.461198e-23,1.428888e-23,2.028833e-23,2.420189e-23,2.298653e-23
2.765384e-23,2.327079e-23,3.424317e-23,1.814703e-23,2.584059e-23,2.345523e-23,1.563496e-23,2.089464e-23
2.415951e-23,2.217263e-23,2.174746e-23,2.058510e-23,2.038495e-23,2.411297e-23,2.815016e-23,2.141077e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-75.1032,-75.5525,-75.1469,-75.3875,-75.8772,-75.3797,-75.1585,-75.7060,-75.9723,-75.0231,-75.5785,-75.1323,-75.2170,-75.4046,-75.3864,-75.1595
-75.1382,-75.0747,-74.9943,-75.4890,-75.7463,-76.1095,-75.6205,-74.9109,-75.6926,-75.1296,-75.3817,-75.1502,-75.1305,-75.3813,-75.6884,-75.1703
-75.3458,-75.9956,-75.4601,-75.3017,-75.1909,-75.3104,-74.8752,-74.7367,-75.2432,-75.2876,-76.0097,-75.1050,-75.8895,-75.3837,-75.1292,-75.2036
-74.9369,-75.1858,-74.6285,-75.5446,-75.0347,-75.1744,-75.7596,-75.3412,-75.1318,-75.2556,-75.2835,-75.3627,-75.3768,-75.1345,-74.9112,-75.3060
```

#### Tier-2 Mode 0 (Uniform F_9(W_9) control on 64 real v3 NEW6 pairs, 7 disjoint carriers)
- `n = 64` independent replicates (`N_PART = 512`, `N_TRIALS = 1,048,576`, `0` zero-pool failures, `0` schedule mismatches, `0` `compress39` verification failures, `13,357` independently recompressed 39-step SHA-256 collisions across 7 pairwise-disjoint carriers).
- `mean = 2.19039656e-23` (`2^-75.2732`), `sd = 3.63690698e-24`, `se = 4.54613373e-25` (`se/mean = 0.0208`), one-sided 99.889% (9-way Bonferroni) Student-t LCB (`df = 63, t = 3.190389`) = `2.04535721e-23` (`2^-75.3720`).
- Distribution & resampling diagnostics: skewness = `+0.6990`, excess kurtosis = `+0.8992`, Jarque-Bera = `7.368` (`p = 0.0251`); 20,000-resample 99.889% percentile bootstrap LCB = `2^-75.3629`, studentized bootstrap-t LCB = `2^-75.3619`; distribution-free truncated Maurer-Pontil LCB (`Y_i = min(X_i, 2^-74.6)`, `0/64` clipped) = `2^-76.3412`.
- `C00_base_strict` per-stage (`r = 18..22`) min pool size across 64 reps: `[689, 1197, 537, 1958, 870]`; mean pool size: `[770.9, 1284.2, 659.7, 2045.5, 1024.6]`; mean stage `log2` survival: `[-18.4105, -13.9959, -15.2287, -5.002, -8.0015]`.
- Raw 64 replicate 7-carrier union values (plain decimal scientific notation, 8 per line):
```text
2.515116e-23,2.190882e-23,2.191817e-23,1.819128e-23,2.639929e-23,2.588660e-23,1.734845e-23,2.469440e-23
2.329735e-23,2.056178e-23,2.227938e-23,2.030349e-23,2.215565e-23,2.135785e-23,1.756947e-23,1.912054e-23
1.797589e-23,2.187220e-23,1.891557e-23,2.398224e-23,1.789781e-23,1.483510e-23,2.482924e-23,2.424678e-23
1.831133e-23,1.845396e-23,2.709074e-23,2.144444e-23,2.119088e-23,2.011910e-23,2.339801e-23,2.194659e-23
2.092552e-23,1.808543e-23,2.063319e-23,1.551658e-23,1.945479e-23,2.086815e-23,2.669524e-23,2.766657e-23
2.068635e-23,1.802258e-23,1.711245e-23,2.599392e-23,2.410183e-23,2.015872e-23,2.139003e-23,3.461695e-23
2.221065e-23,2.678320e-23,2.827286e-23,2.053743e-23,1.749063e-23,2.620082e-23,2.262927e-23,2.851029e-23
1.838872e-23,2.275299e-23,1.823920e-23,2.205423e-23,2.111321e-23,2.042357e-23,2.590660e-23,2.375827e-23
```
- Equivalent `log2` replicate values (16 per line):
```text
-75.0737,-75.2728,-75.2722,-75.5411,-75.0038,-75.0321,-75.6095,-75.1002,-75.1842,-75.3644,-75.2486,-75.3826,-75.2567,-75.3096,-75.5913,-75.4692
-75.5583,-75.2752,-75.4848,-75.1424,-75.5646,-75.8353,-75.0923,-75.1266,-75.5316,-75.5204,-74.9665,-75.3037,-75.3209,-75.3958,-75.1780,-75.2703
-75.3391,-75.5495,-75.3594,-75.7705,-75.4442,-75.3430,-74.9878,-74.9362,-75.3557,-75.5545,-75.6293,-75.0262,-75.1352,-75.3929,-75.3074,-74.6129
-75.2531,-74.9830,-74.9049,-75.3661,-75.5978,-75.0147,-75.2262,-74.8929,-75.5255,-75.2183,-75.5373,-75.2633,-75.3262,-75.3741,-75.0310,-75.1559
```

---

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. This Step-13 `bad8` + scalar-`csb` + `S7_r0` lockstep pure-algebraic derivative (`pkg_r39_coop8f0b_step13_opt`, **`85.993259585623`**) builds directly atop live `#1` **`33cc2f11`** (`step12_opt`, previous `86.096720681040`, `-3,444,995,327` gates/SW = `-0.103461` bits) and `2b610ed1` via deferred `z12/z13/u30/u31` (`bad8` + `16`-limb `equal64` + `S9b_limb64_filter` + `y[30..31]` recovery), normalized `CSB_MASK[88]` scalar-`csb` specialization (`S8_S9_<arm>_SC/VEC`), `S7_r0_<arm>` full Stage-2 `nb`-lockstep + `K_c11`, and `S2_pf_1w_lo/hi` + `ucomp8`/`ucomp16` narrowing. Preserves `G.ADV`, `G.P0b`, `G_WIN`, `H1,H2,H4,H5,H6` (`ZERO H7`), and `experiments/*.py` (`65,518 B`).

G.BR Branch price. Identical to `8f0b8121`, `33cc2f11`, and `2b610ed1`: narrow-condition branches, if/else join jumps, and the final unconditional `return` are priced at `wasm.control` `branch_if`/`branch`/`return = 192`. Testing all `16` 64-bit limbs directly via scalar `equal64` keeps `0` online `not_equal256` branches (`owr_cbranch256` keeps strictly `G_WIN + 1` outer `unsigned-order256` loop-header branches at `1,532`, plus `1` final `return` at `192` in `online_branch_if`, matching L292 verbatim):
- online `owr_cbranch256` (`1,532`): `G_WIN + 1` (`0` wide online branches in `S0..S13`);
- online `online_branch_if` (`192`): `G_WIN * 35,472,148 + 1` (outer `G_WIN * 35,472,148` narrow branches + `1` final `return` at `192`);
- online `online_join_branch` (`192`): `G_WIN * 12,343,358` (`0` `G.S2` extra);
- `P0b`: `17 * 2^{78} + 2` in `preproc_p0b_branch_if` (`192`) and `18 * 2^{78} - 5` in `preproc_p0b_ctrl_u256` (`1,532`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`: `BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab` all use fixed-width `<= 15`-bit `concat(0#17..19, addr)` wires unconditionally `< 32768` (`0` OOB cmp in `S8_S9`); `S13` subtracts `8` `store256_checked` compares:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `26` | `28` | `24` | all `192` |
| `S0_win_exit_abort` | `58` | `60` | `0` | all `192` |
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
| `S7_claw_s2_setup` | `38` | `40` | `34` | all `192` (`+3` `nb`, `+23` `common_head_nb`, `+4` `mid_eda_nb`) |
| `S7_r0_F1` | `13` | `13` | `12` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F2a` | `12` | `12` | `11` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F2b` | `11` | `11` | `10` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F3` | `15` | `15` | `14` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F4a` | `14` | `14` | `13` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_F4b` | `13` | `13` | `12` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_SLOW_C1A` | `8` | `8` | `7` | all `192` (`r0` hoisted across `nb` blocks) |
| `S7_r0_SLOW_C2` | `23` | `23` | `22` | all `192` (`r0` hoisted across `nb` blocks) |
| `S8_S9_F1_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F1_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2a_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2a_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2b_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F2b_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F3_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F3_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4a_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4a_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4b_SC` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_F4b_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C1A_SC` | `26` | `26` | `9` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C1A_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C2_SC` | `21` | `21` | `4` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_C2_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_V_SC` | `53` | `53` | `36` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S8_S9_SLOW_V_VEC` | `18` | `18` | `0` | all `192` (`14b` direct, `16 equal64`, `0` OOB) |
| `S9b_limb64_filter` | `2` | `2` | `0` | all `192` |
| `S10_s2_y_f10` | `7` | `7` | `3` | all `192` |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `3` | `132` | `0` | all `192` |
| `S13_good_pair_verify` | `15` | `23` | `1` | all `192` |

G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). Section 4.3 evaluates `s8_s9_common_head_nb`/`s8_s9_mid_eda_nb` and `s7_r0_<arm>` ONCE per `S7` call across `nb in {1,2,3,4}` and dispatches `csb_idx < 2` directly to `S8_S9_<arm>_{SC,VEC}`, `nw = 0` via direct `16`-limb `equal64`, `B_win = 45,564,083,685`, `B_total = 4,549,247,730,446,726,615,358,503,069,371`, **`time_log2 = 85.993259585623`**.

G.1 What stays unchanged vs `v4` / `8f0b8121` / `33cc2f11`: `G_WIN = 98,179,086,986,988,650,496`, `mu_t1_LB = 84.3`, `mu_t2_LB = 94.5`, `p_tail_T1_LB = 2^{-74.4528}`, `p_tail_T2_LB = 2^{-75.4175}`, `success_probability >= 0.394891 >= 0.39`, `B_preproc = 75,807,219,123,315,338,807,976,860,674` (`preprocessing_log2 = 80.086111`), `nonuniform_advice_log2_bytes = 9`, `memory_log2_bytes = 20`, Appendix A verbatim (`ZERO H7`), and all five premises H1, H2, H4, H5, H6.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_step13_opt: recomputes B_win, B and time_log2.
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
G, P, N, D = 98179086986988650496, 1 << 78, 67133, 59073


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
for n in range(2647, 2692):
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
bw += 25952 * N
assert nb == 35472148 and nw == 0 and nj == 12343358 and bw == 45564083685, (nb, nw, nj, bw)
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
assert B == 4549247730446726615358503069371, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '85.993259585623' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
print('G.3 CHECK OK', 'B', B, 'time_log2', t, 'B_win', bw, 'branches/window', nb, 'wide', nw, 'joins', nj, 's2cat_gates', 0)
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
| if/else join jumps (G.BR.2) | `12,343,358` per window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1258-L2170), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L431-L432, L1327-L1326) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L307-L1251) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |
