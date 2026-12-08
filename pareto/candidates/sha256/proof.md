# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Step-48 Branchless-`S7_r0` + `t_dummy` + Pooled Stage-2 `16x` Super-Window (`30` Pooled Caps, `<= 1` Good Pair/CV) (`time_log2 = 85.417234172344`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This candidate (`pkg_r39_coop8f0b_step49_w16x_clean`) builds cleanly atop live accepted `#1` `step22b_w16x (6f7b2fd0)` (and `ed7f4629` ancestor, `<= 1` good pair/CV) with **`W_CV = 393,216` (`16x` Super-Window)**, **`30` pooled hard caps**, **`B_win = 595,553,000,319`** (`37,365,743,911 / 24k-eq`), **`n = 2,048` single-shot + rotated 7-carrier SMC across ALL 13 `(tid, mode)` cells** (`66,106,471` recompressed 39-step collisions, `0` extinct, `0` failures, `seed1 = 803a4a3c5191ac43c2490672ad6e907e`), **`n = 8,192` held-out 16x windows (`3,221,225,472` CVs)**, and **deterministic `E_1 = E_1^{selfcap}` (`F-H3-DELTA1-SCALE`-free) Theorem 4 closure**, cutting **`-0.229858` bits** vs live `#1` `6f7b2fd0` (`step22b_w8x`) and **`-0.302471` bits** vs `ed7f4629` (`step19_clean`) under explicitly disclosed `H1..H6` and simultaneous **15-way Bonferroni** (`mu = (1495.825, 1494.538)`, `p_tail >= (2^{-74.32927}, 2^{-75.24240})`):
1. **`bad8` Deferred `z12/z13/u30/u31` + Direct 16-Limb `equal64` (`S9b_limb64_filter`, `-2,440M g/SW` net):** Keeping `eq3^eq7` and `eq4^eq8` (`u24`/`u23` cancellation + `u22^u24` CSE), deferring `z12, z13, u30, u31` out of the 256-bit SIMD body, checking all `16` 64-bit limbs directly via `equal64` (`0` `hit256_nz_u32`), and completing `(eq3, eq4)` + 1-bit `y[30..31]` recovery solely on non-zero limbs (`CAP_H8_LMB = 905,000`) cuts `70+` vector gates per block (`1,312,768` lanes bit-exact).
2. **Normalized `CSB_MASK[88]` (`2,816 B`) & Scalar-`csb` Specialization (`S8_S9_<arm>_SC/VEC`, `-660M g/SW` net):** Normalizing masked-identical all-zeros/all-ones `csb` patterns to indices `0, 1` (`88` words at `0x3c00..0x3c57`, `15,204,352` LUT lanes bit-exact) gives `csb_idx < 2` on `81.6%` of blocks, skipping `CSB_MASK` loads and replacing vector `c12/c13/c14` logic with zero-gate `csb_bit` scalar selection.
3. **`S7_r0_<arm>` Full Stage-2 `nb`-Lockstep & `S2_pf_1w_lo/hi` Narrowing (`-345M g/SW` net):** Hoists `K_c11` (`s8_s9_common_head_nb`) and all `r0`-only Stage-2 branches (`S7_r0_<arm>`, `0` per-block `r0` branches across `nb` blocks), splits `S2_pf_1w` at `pos8[7]==0` (`306` vs `303 select1`), and narrows `S2` range guards to `ucomp8`/`ucomp16` (`bx[17..5] < 0x1fbd`).
4. **Complete Disclosed-Heuristics Line & `n = 8,192` 16x Held-Out Verification (`H1..H6`):** Enforces all `30` pooled calibrated hard caps across `W_CV = 393,216` (`0/256` dev aborts, `0/8,192` held-out validation aborts across `3.22B` CVs, `0` verification failures), Two-Tier SMC (`7`-carrier Mode-1/2/0/3), explicit deterministic self-capped single-CV Theorem 4 (`E_1 = E_1^{selfcap}` on `cvi = 0`, `2^{-87.83}` Case-B subtraction), and `65,148 B` deterministic `experiments/*.py` (`<= 65,536 B`).

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`85.417234172344`** | Exact `ceil_{12}(log2(B_total / 59073))` (`-0.229858` vs `6f7b2fd0`, `-0.302471` vs `ed7f4629`) |
| **`memory_log2_bytes`** | **`20`** (`<= 1,041,404 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`965,120 B` tables + `8,752 B` non-code RAM + `47,004 B` complete `P0a..P4` freestanding GCC `-Os -mavx2` text+rodata + `0 B` data/bss + `20,528 B` max stack = `<= 1,041,404 B`, `7,172 B` headroom) |
| **`normalizedTimeMemoryLog2`** | **`85.417234172344`** | `time_log2 + max(0, 20 - 20)` (`-0.229858` vs `6f7b2fd0`, `-0.302471` vs `ed7f4629`) |
| **`preprocessing_log2`** | **`70.856052`** | Identical `B_preproc = 126,236,750,673,056,334,655,527,390` (`0.00414%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.390005`) | Exact conditional Two-Tier 1-per-CV Theorem 4 (`>= 0.39000584` at `lam = 0.49430590`) minus `eps_p0b <= 0.00000084` (`c*=14`, Binomial tail `<< 10^-9`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants (`292 B <= 512 B`, Appendix G.ADV) |

### 1.1 Seven Self-Contained Algebraic Innovations (Double-Claw v3+T2)

1. **Tier-2 `T11` Stage-2 Expansion (`8 KiB` `a3_2f2_t2[256][8]`):** Exhausts all `ALL8` classes in `{0x2f2bf, 0x2f2b7}` under a 16-word `(e_6, e_7)` decomposition (`24` `k11`s/claw, `kap_to_t2_idx` O(1) lookup, `-0.08 b` from `36 -> 32 KiB`).
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` yields `-74.32927/-75.24240` LCBs (`0/26,624` extinct).
3. **`b_band = 5` `u_tab` (`407,627` slots) + 5-Op SWAR `25x10b` + `BP-SLP` `rec_s0_s5`:** Zero-bleed `25x10b` packed `23` slots/word (`match_25x10b`).
4. **EDA Carry-Collapse + `0x14` Stage-1 (`93` ops/blk):** `O(1)` bit-sliced `P1/P2/P3` Stage-1 across `256` lanes.
5. **1w/2w Fused `BM1 & BM2` + Barrel-Shift Extractor (`extract_16cosets_*`):** Eliminates intermediate spill buffers in Stage-2 prefilter.
6. **Zero-RAM `R[11..29]` + Fused 4-Stream Stage-2 (`s8_s9_fused4`):** Reconstructs `R` registers inline via `sext256` without `R_LUT[4]`.
7. **Fixed-Width Loads + Two-Tier Theorem 4 (`W_CV = 393,216`):** `P0b` (`9/16` direct `F8` + `E_18` `512x`) + `<= 14b/15b` direct wires + `CNB=27` (`27` `Q11` blocks).

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

- **Deterministic Runtime Setup + Fresh-Coin Online Probability Space (`(\Omega, \Pr)`):**
  - The 56-byte verified `id=351` fixed steps 4..15 core (`14` 32-bit words, declared inside `nonuniform_advice_log2_bytes = 9`, constructed and certified by 2-stage offline `P0a + P0b` with explicit failure deduction `eps_p0b = e^{-14} + e^{-2^{53}} <= 0.00000084` (`c*=14` under `H5`, with `2^{-74.32572}` Mode-3 SMC transfer `H5`/`H1`), and checked at startup by `2` target compressions) initializes the deterministic table builders.
  - Preprocessing phases `P1`, `P2`, and `P3` are **100% deterministic** (`Pr[P1, P2, P3 succeed] = 1`), constructing `a3_2f2_t2[256]`, `COSETS[16]`, `K4_Q_11[27]`, `CosetSched[16]`, `u_tab[16384]`, `BM1[8192]`, and `BM2[4096]` identically on every run with zero failure probability.
  - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 196,607`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`0` gates in `old_word_ram_primitive_caps`) and unpacks them via compile-time fixed wire slices (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
  - All probabilities in `claim.success_probability` are taken over the **fresh-coin algorithmic probability space `(\Omega, \Pr)`** comprising the uniform draws `(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4` on the fixed keyless target `sha256-r39-prefix-v1`. Conditional on the six explicitly disclosed modeling and statistical premises `H1..H6` (`claim.json:/heuristics`), executing `G_WIN` fresh-coin Super-Windows achieves `\Pr_{\Omega}[\text{39-step collision} \mid H_1..H_6] >= 0.390005 >= 0.39` (deducting `eps_p0b <= 0.00000084` from `1 - e^{-0.49430590} = 0.39000584`); the nominal `alpha = 0.01/15` Bonferroni intervals in `H6` condition on the fixed public-seed samples (`holdout_nonce = null`) without adjusting for undeclared model/seed search, kept strictly separate from `(\Omega, \Pr)`.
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

All preprocessing phases (`P0a, P0b, P1, P2, P3`) AND the online search phase (`P4`) execute sequentially inside a **single `<= 2^{20} B` (`1,048,576 B`) RAM/code/stack ceiling** measured on the complete freestanding Step-13 GCC translation unit (`0` external symbols via `nm -u`, `<= 1,041,404 B` peak).

### 4.1 Exact Static Memory Map (`1,041,404 B <= 1,048,576 B = 2^{20} B`, Full `P0a..P4` Compiler Build Transcript)

| Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
| --- | --- | --- | ---: |
| `0x0000..0x1fff` | `BM1` (Level-1 direct `b_band=5` Bloom filter) | `8,192` words (`2^{23}` bits) | `262,144` |
| `0x2000..0x2fff` | `BM2` (Level-2 bit-18 XOR-folded Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
| `0x3100..0x31ff` | `K11_BUCKET` (`2,048` 8-bit `k11` threshold buckets packed `8`/word, `14b` direct) | `256` words | `8,192` |
| `0x3200..0x32ff` | `a3_2f2_t2` (`256` words holding all `2,048` `ALL8` `a_3`s) | `256` words | `8,192` |
| `0x3800..0x3b5f` | `K4_Q_11` (`27` 32-word `ALL8` blocks: `11 a2 + 8 csb_lut + val + 11 s_lo + s_c11`) | `864` words | `27,648` |
| `0x3c00..0x3c57` | `CSB_MASK` (`88` normalized unique 256-bit `csb` masks across `29` blocks, `14b` direct) | `88` words | `2,816` |
| `0x3d00..0x3d0f` | `CosetSched[16]` (`16` cosets x 1 aligned word = `32 B`/coset storing `(fib0, blk_st, nb, fib0_bx)`) | `16` words | `512` |
| `0x3f80..0x3f87` | `OUTBUF[8]` (fixed-address collision output buffer) | `8` words | `256` |
| `0x4000..0x7fff` | `u_tab` (`16,384` buckets x `23` `11b` SWAR slots = 1 word/bucket) | `16,384` words | `524,288` |
| **Subtotal Static Tables** | | **`30,160` words** | **`965,120` (`942.50 KiB`)** |
| Unused gaps (`0x3000..0x30ff`, `0x3300..0x37ff`, `0x3b60..0x3bff`, `0x3c58..0x3cff`, `0x3d10..0x3f3f`, `0x3f88..0x3fff`) | All live register working state counted in bytes (`5,680 B`: `144` vector words `4,608 B` + `1,072 B` scalars) + G.ADV RO block (`2,048 B`) + RO constants (`1,024 B`) + complete Q9 `P0a..P4` freestanding GCC `-Os -mavx2` `text+rodata` (`47,004 B`) + worst `.su` call-chain stack (`20,528 B`) -> **`1,041,404 B`** total (`7,172 B = 7.00 KiB` headroom) | `<= 2,384` of `2,544` free words | `<= 76,284` (`74.50 KiB`) |
| **Total Peak Memory (`P0..P4`)** | **Tables + advice + registers + stack + constants + full P0..P4 code** | **`<= 32,544 / 32,768` words** | **`<= 1,041,404 B` (`7.00 KiB` headroom)** |

**Complete Freestanding Step-13 `P0a..P4` Build Audit (GCC `-Os -mavx2`):**
- Compiling the complete sequential binary `run_all_p0_p4_c` (`CSB_MASK[88]` + `K11_BUCKET[256]` + `S2_pf_1w_lo/hi` + `common_head_nb1..4_q9_c` + `mid_eda_nb1..4_q9_c` + `s9b_limb64_filter_c` + `extract_y_bs_q9_c` + all 9 Stage-2 SC/VEC `bad8` arms + `finish_tail_bad8_q9_c` under `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 -ffreestanding -Os -fno-builtin -mavx2 -fstack-usage -Wall -Wextra -c`) produces **`0` warnings and `0` undefined external symbols** (`nm -u` empty), **`text+rodata = 47,004 B`**, **`data = 0 B`**, **`bss = 0 B`**, and worst call-chain stack (`P0=1,888`, `P1=1,776`, `P2=2,032`, `P3=1,744`, `P4 = run_all_p0_p4_c 1,392 + run_p4_c 13,728 + max(s8_s9_SLOW_C1A_q9_c 3,488 + finish_tail_bad8_q9_c 1,920 = 5,408, s8_s9_SLOW_V_q9_c 4,392, s8_s9_SLOW_C2_q9_c 3,392+8) = 20,528 B`), giving **`965,120 + 8,752 + 47,004 + 0 + 0 + 20,528 = 1,041,404 B <= 1,048,576 B`** (`7,172 B = 7.00 KiB` headroom).

**Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
- `P0` (`P0a` reuse of `BM1` + `P0b` `< 4 KiB`): peak `<= 280 KiB`.
- `P1` writes `a3_2f2_t2[256]` (`8 KiB`) directly using `BM1` scratch: peak `<= 40 KiB`.
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for `cnt[131072]` (`P2a`), then populates `K4_Q_11` (`0x3800..0x3b5f`), `CosetSched`, `K11_BUCKET[256]` (`0x3100..0x31ff`), and normalized `CSB_MASK[88]` (`0x3c00..0x3c57`) in `P2b`: peak `<= 595 KiB`.
- `P3` initializes `BM1`, `BM2`, and `u_tab` cleanly without overwriting `0x3100..0x3cff`: peak `<= 1,041,404 B <= 2^{20} B`.

### 4.2 Concrete Exhibited Preprocessing (`P0` Advice Construction + 100% Deterministic `P1..P3`)

All preprocessing is completely exhibited in freestanding integer-only operations (zero FP, zero libc/alloc/`qsort`, zero unexhibited bodies). Deterministic `P0a + P_cal + P1 + P2 + P3` are charged at `integer_caps_by_width[64].signed_divide = 50,099` (dominating every integer, 256b word-RAM, and load/store cap `<= 50,099`); register-only nested-`u32` `P0b` uses ZERO 256-bit loop ops (`preproc_p0b_add256 = preproc_p0b_uorder256 = preproc_p0b_ctrl_u256 = 0`) and is charged in exact scalar classes (`preproc_p0b_u32_ops` at `integer_caps_by_width[32].add = 154`, `preproc_p0b_branch_if` at `wasm.control.branch_if = 192`, random draws `T_max` in `owr_rand256 = 0`, and `2 * H_p0b` compressions in `target_compressions` at `N = 67,133`):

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

  // Stage P0b (Register-Only Nested-u32 39-Step SFS; 0 RAM/u256 loop ops; Direct F8 9/16 + E_18 512x Affine Bijection):
  //   Since C00..C06 subset {(E_18 & 0x80829d01) == 0x00020000} and A_8, S_9..17 are (m3..m8)-invariant, E_18 = K_E18_BASE + s0(m3) -> 512x Bayes lift (2^-65.32572).
  K_E18_BASE = derive_k_e18_base(a4, a5, a6, a7, e8, e5, e6, e7, m2, m9, m10, m11, m12, m13, m14, m15, G16, G17); // 200 u32 ops once
  u32 h0 = 0; u32 h1 = 0; u32 h2 = 0;                        // 3-word u32 pair cap H_p0b = 647,335,231,050,556,853,786 (35, 395623145, 1406881306)
  for i_hi = 0 .. 64202:                                // T_max = 64,203 * 2^54 = 1,156,578,427,504,271,818,752 trials
    for i_mid = 0 .. 134217727:
      for i_lo = 0 .. 134217727:
        R = independent_uniform_random256();                 // <= T_max rand256 draws total (0 gates; 196 bits used)
        (e18_raw, m4, m5, m6, m7, m8_raw) = unpack_6x_u32(R); // fixed bit-slice wiring = 0 gates
        idx = unpack_p0b_idx(R);                             // R[195..192], fixed wiring = 0 gates
        if (idx >= 9) continue;                              // exact 9/16 uniform acceptance
        is_b30 = (idx == 8) ? 1 : 0;                         // 1:8 split matching 128:1024 exact F8 distribution
        m8 = direct_f8_m8(m8_raw, is_b30);                   // Section 4.4 (<= 16 u32 ops + 1 br/jn -> 100% uniform F8(m8))
        e18_tgt = scatter_e18_23(e18_raw);                   // fixed 23->32 bit wiring into (0x80829d01, 0x00020000) = 0 gates
        m3 = s0_inv_reg(e18_tgt - K_E18_BASE);               // Section 4.4 (1 sub32 + 160 u32 branchless GF(2) inverse = 161 u32 ops)
        if (h2 > 35 || (h2 == 35 && (h1 > 395623145 || (h1 == 395623145 && h0 >= 1406881306)))) goto p0b_done; // <= 18 u32 + 3 br
        h0 = (h0 + 1) & 0xffffffff; if (h0 == 0) { h1 = (h1 + 1) & 0xffffffff; if (h1 == 0) h2 += 1; }
        mp8 = m8 + 0x40000000; mp9 = m9 + 0xf7801000; mp10 = m10 + 0xc0000000; mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800; // 5 add32
        e4 = e8 - a4 - S1(e7) - ch(e7, e6, e5) - K39_8 - m8; // 5 sub32, 3 xor32, 2 and32 = 10 u32 ops
        (a3, e3)   = invert_step_reg(a7, a6, a5, a4, e7, e6, e5, e4, m7, K39_7); // 8 unrolled calls x 19 = 152 u32 ops
        (a2, e2)   = invert_step_reg(a6, a5, a4, a3, e6, e5, e4, e3, m6, K39_6);
        (a1, e1)   = invert_step_reg(a5, a4, a3, a2, e5, e4, e3, e2, m5, K39_5);
        (a0, e0)   = invert_step_reg(a4, a3, a2, a1, e4, e3, e2, e1, m4, K39_4);
        (cv0, cv4) = invert_step_reg(a3, a2, a1, a0, e3, e2, e1, e0, m3, K39_3);
        (cv1, cv5) = invert_step_reg(a2, a1, a0, cv0, e2, e1, e0, cv4, m2, K39_2);
        (cv2, cv6) = invert_step_reg(a1, a0, cv0, cv1, e1, e0, cv4, cv5, m1, K39_1);
        (cv3, cv7) = invert_step_reg(a0, cv0, cv1, cv2, e0, cv4, cv5, cv6, m0, K39_0);
        (d0..d7)   = compress39((cv0..cv7), (m0..m15));      // +1 target compression
        (dp0..dp7) = compress39((cv0..cv7), (m0..m7, mp8..mp12, m13..m15)); // +1 target compression
        eq = (d0==dp0)&(d1==dp1)&(d2==dp2)&(d3==dp3)&(d4==dp4)&(d5==dp5)&(d6==dp6)&(d7==dp7); // 8 equal32 + 7 and32 = 15 u32 ops
        if (eq) goto p0b_done;                               // 1 branch_if
  p0b_done:;
  // Exact P0b worst-case op counts (ZERO u256 loop ops, ZERO RAM loads/stores):
  //   u32 ops (all caps <= 154 = int32.add): 3*T_max + 2*64203*2^27 + 2*64203 + 377*H_p0b + 256 = 247,515,117,405,807,111,043,808 (charged at add32=154).
  //   branch_if (192): 2*T_max + 64203*2^27 + 64203 + 6*H_p0b + 8 = 6,197,168,249,929,065,615,215 (incl. 1 startup branch).
  //   Binomial(T_max, H_p0b, 9/16) overflow < e^-2^53 & E_18-conditioned Mode-3 SMC (512*2^-74.32927 = 2^-65.32572) gives Pr[P0b fails] <= 0.00000084 <= eps_p0b.
  //   Runtime startup: load id=351 advice via unpack_core56(best_core) and verify compress39(CV_351, MP_351)==compress39(CV_351, M_351) (+2 H).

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

PHASE P2 (100% Deterministic Top-16 0x008d1*** Cosets (C_SPAN = 0x0860), 27 Tight 32-Word-Aligned 17-Word ALL8 K4_Q_11 Blocks & CosetSched[16], CAP_P2 = 2^58 ops at sdiv64, <= 584 KiB RAM in u_tab):
  // P2a: Exact deterministic 128-slice enumeration over ALL 2,048 x 2^32 = 2^43 (a2, a3) pairs in a3_2f2_t2 (cnt[131072] = 512 KiB in u_tab):
  //   Weight each valid (a2, a3) by w = (tier == 1 ? 2 : 1) reflecting exact Tier-1 vs Tier-2 tail ratio, selecting the top 16
  //   0x14-band cosets inside the best span-0x0860 window [C_MIN, C_MAX] = [0x008d15b4, 0x008d1e14] (exact integer insertion sort, ZERO qsort):
  //   COSETS[0..15] = (0x008d17b4, 0x008d1814, 0x008d17f4, 0x008d17d4, 0x008d1bb4, 0x008d1834, 0x008d1bf4, 0x008d1c14,
  //                    0x008d1e14, 0x008d1db4, 0x008d18b4, 0x008d1df4, 0x008d1614, 0x008d16b4, 0x008d15b4, 0x008d15f4);
  //   NB_CAP[0..15] = (4, 4, 3, 1, 2, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1) (exact 27 blocks = 864 words aligned at 0x3800..0x3b5f = 27,648 B).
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
  // P2b: Exact deterministic K4_Q_11[27] & CosetSched[16] builder (100% concrete helper build_p2b_q11_t2 in Section 4.4, ZERO qsort):
  nq11_blks = 0;
  for ci = 0 .. 15: build_p2b_q11_t2(ci, COSETS[ci], NB_CAP[ci], &nq11_blks); build_csb_lut_tables(nq11_blks); // <= 2^40.83 ops (G.ADV.1)
  // Exact op bound: <= 2^55.21 (P2a scan) + 2^39.5 (scan_best_span_16) + 2^26.33 (cnt[] zeroing) + 2^22 (set-up) + 2^40.82 (P2b) < 2^55.22 < CAP_P2 = 2^58 capped int/mem ops (G.ADV.1). Deterministic: Pr[P2 succeeds] = 1.

PHASE P3 (100% Deterministic u_tab[16384] 25x10b + Zero-Leak t_dummy, BM1, BM2, CAP_P3 = 2^34 ops at sdiv64, 0 extra scratch, ZERO THERM/TAG7):
  build_s0_inv_cols(s0_inv_cols);                            // Section 4.4 concrete 32x32 GF(2) Gauss-Jordan (< 2^15 ops)
  for wa = 0x0000 .. 0x1fff: MEM[wa] = u256(0);              // zero BM1 (8,192 words)
  for wa = 0x2000 .. 0x2fff: MEM[wa] = u256(0);              // zero BM2 (4,096 words)
  for wa = 0x4000 .. 0x7fff: MEM[wa] = u256(0);              // zero u_tab
  for b_idx = 0 .. 2^24 - 1:                                 // 2^24 x <= 615 capped ops = 1.03e10 < CAP_P3 = 2^34 ops (G.ADV.1)
    B = projB_21a_8b_from_24bit(b_idx); u = s0_inv(B, s0_inv_cols); Y = B - u; // Section 4.4
    if ((Y & 0x1f) != 0) continue;                           // b_band = 5 (|D_u| = 524,288)
    buck = (Y >> 5) & 0x3fff; tag6 = (Y >> 24) & 0x3f; u4 = pack_u4(u);
    if (insert_slot10_pad25(buck, tag6 | (u4 << 6))):        // Section 4.4 (exact 407,627 entries; 1,973 empty slots remain across 16,384 buckets)
      h1 = (Y >> 5) & 0x1fffff; set_bit(0x0000, h1);
      h2 = ((((Y >> 13) ^ ((Y >> 18) & 0xfff)) & 0xfff) << 8) | ((Y >> 5) & 0xff); set_bit(0x2000, h2);
  pad_utab_t_dummy();                                        // Fill all 1,973 slots (<25) with verified 0/1024-S6-leak dummy (tg, u4); zero thermometer needed!
  // Exact op bound: <= 2^15 + 2^16.81 + 2^24 * 615 + 2^25 < 2^33.27 < CAP_P3 = 2^34 capped ops (G.ADV.1). Deterministic: Pr[P3 succeeds] = 1.

PHASE P_cal (100% Deterministic Hard-Metered 30-Cap Calibration across wid=1..768; CAP_P_cal_ops = 2^47, CAP_P_cal_h = 2^29, 168 B headroom RAM):
  u64 pcal_ops = 0; u64 pcal_h = 0; for k in 0..29: max_obs[k] = 0; // metered before every CV/site/compression
  for wid = 1 .. 768:
    u64 seed = 0x5233395633543257 ^ (wid * 0x9e3779b97f4a7c15); for k in 0..29: c[k] = 0;
    for cvi = 0 .. 393215:                                          // 16 sm64 u64 ops + P4 single-CV run (<= 7.04e+13 non-comp ops + 311.2M H)
      for w = 0 .. 7: { if (pcal_ops + 16 > 2^47) goto pcal_done; pcal_ops += 16; (seed, B0[2*w], B0[2*w+1]) = sm64_pair(seed); }
      // Execute Section 4.3 S0..S13 on B0 (wid<=512 uncapped; wid>=513 bounded by CAP_ARR), metering BEFORE every site (if (pcal_ops + site_ops > 2^47) goto pcal_done; pcal_ops += site_ops) and BEFORE every compress39 (if (pcal_h + 1 > 2^29) goto pcal_done; pcal_h += 1);
    for k in 0..29: if (wid <= 512 && c[k] > max_obs[k]) max_obs[k] = c[k];
    if (wid == 512): for k in 0..29: CAP_ARR[k] = ceil_div(max_obs[k] * (k>=28 ? 1005 : 1003), 1000) + ceil_z_isqrt(max_obs[k], k>=28) + 1;
  pcal_done:;                                                       // Deterministic: wid=1..768 < 7.04e+13 < 2^47 ops, 311.2M < 2^29 H; freezes 30 compile-time constants!
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, `P_cal`, zero memory exemption, peak `<= 1,041,404 B <= 2^{20} B`):
- Deterministic setup & one-time cap calibration (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P_cal + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{47} + 2^{34} + 2^{32} = 288,511,872,603,258,880` ops; `CAP_P_cal = 2^{47}` bounds deterministic `sm64` `wid=1..768` calibration in G.ADV.1) at `signed_divide[64] = 50,099`: `14,454,156,305,550,666,629,120` gates.
- `P0b` register-only nested-`u32` SFS certification (ZERO `u256` loop ops; `preproc_p0b_u32_ops = 247,515,117,405,807,111,043,808` at `add32 = 154` and `preproc_p0b_branch_if = 6,197,168,249,929,065,615,215` at `branch_if = 192`): `39,307,184,384,480,675,698,867,712` gates.
- Target compressions (`P0b` `2 * 647,335,231,050,556,853,786` + `P_cal` `CAP_P_cal_h = 2^{29}` + `2` witness = `1,294,670,462,101,650,578,486` at `N = 67,133`): `86,915,112,132,252,087,408,032,990` gates.
- Combined preprocessing total: `B_preproc = 126,236,750,673,056,334,655,527,390` gates, including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 70.856052`**, `0.00414%` of `B_total`).
- Fresh random draws (`P0b`): `T_max = 1,156,578,427,504,271,818,752` (`64,203 * 2^{54}`) at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 393,216`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 393,216` independent uniform random 512-bit first blocks) enforces **30 literal pooled hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Fixed-width `<= 15`-bit table addresses (`BM1` `13b`, `BM2` `14b`, `K11_BUCKET` `14b`, `a3_2f2_t2` `14b`, `K4_Q_11` `14b`, `CSB_MASK` `14b`, `CosetSched` `14b`, `u_tab` `15b`) all use zero-extend `one_word_load256(concat(0#17..19, addr))` (`< 32768` unconditionally by wire width, `0` OOB cmp in `S8_S9`); `S13` stores use `store256_checked`. Every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so both arms execute the identical multiset.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 5,123,895,621,553,239,660):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 1 conditional-branch256 (loop header) + 1 final return (wasm.control.return = 192, charged in online_branch_if); <= G_WIN add-mod-2^256; <= G_WIN unconditional back-edge branch charged in S0_win_exit_abort -> online_join_branch]
  win_idx = 0;
  outer_loop:; if (!(win_idx < G_WIN)) return NOT_FOUND; // loop header: iterate all G_WIN fresh-coin Super-Windows; the single final return fires iff win_idx == G_WIN (G_WIN+1 uorder256 + G_WIN+1 cbranch256)
  Zero 30 pooled window counters c_s1_slow..c_good_t2 = 0 (pooling S7_r0 into F13/F24A_C1A/F24B/SLOW_C2, S8_S9_SC into SC_LO/SC_HI, and fast VEC into VEC_F13/VEC_F24A/VEC_F24B);
  caps_d = (CAP_H8_LMB, CAP_S2Y, CAP_S2F10_16, CAP_S2F10_8, CAP_F10, CAP_GOOD_T1, CAP_GOOD_T2);
  cnts_d = (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, 0);
  cvi = 0;
  while (lt_const23_393216(cvi[22..0]) == 1): // [S0_cv_setup]
    (R_lo, R_hi) = independent_uniform_random256() x 2;
    (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15) = unpack_16x_u32(R_lo, R_hi);
    (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7) = compress39(FIPS_IV, (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15));
    cv_t = (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); b0_t = (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15);
    (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv) = cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); C_BX0 = sub32_m_cmax(C_X0); C_h0_bx = C_h0 + C_BX0; T_cx0_lo5 = sub5_const20(C_X0[4..0]); C_cv5_k2 = sub32_mk2_m_x(cv5); (a0_lo3, carry3_a0, e0_lo3, ce3, maja_lo3, T_lo3, T_carries, C9_hi29, Ce0_hi29, C_BX0_hi29, bx_lo3) = s0_u29_setup(cv5, c0x1, c0a1, c4x5, C_e0, C9_star, C_BX0, T_cx0_lo5); Ce0_C9_hi29 = (C9_hi29 + Ce0_hi29)[28..0]; C_BX0_m_C9_hi29 = (C_BX0_hi29 - C9_hi29)[28..0]; (P0_hi14, P1_hi14, P2_hi14, P3_hi14) = s0_phi14_anf(c0a1, c0x1, cv5, c4x5, C9_hi29, Ce0_C9_hi29, C_BX0_m_C9_hi29); bx_lo3_nz = bx_lo3[0] | bx_lo3[1] | bx_lo3[2]; (T_ha_lo3, bo3_ha) = sub3_co(C_h0_bx[2..0], a0_lo3);
    if (is_slow_cv): // [S1_cv_slow_extra]
      if (ge_c17_77408(c_s1_slow[16..0]) == 1) goto end_window; c_s1_slow = inc17(c_s1_slow[16..0]);
      bmasks = s1_lockstep_8blks_slow(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx0_lo5[4..3], a0_lo3, carry3_a0, ce3, T_lo3, T_carries);
    else: // [S1_cv_fast]
      bmasks = s1_lockstep_8blks_fast(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5, T_cx0_lo5[4..3], a0_lo3, carry3_a0, ce3, T_lo3, T_carries);
    cap_oob = ge_c24_12590992(c_pf_1w_lo[23..0]) | ge_c23_6004412(c_pf_1w_hi[22..0]) | ge_c23_6388938(c_pf_2w[22..0]) | ge_c25_25977437(c_bm2[24..0]) | ge_c24_14221312(c_slot[23..0]);
    if (cap_oob) goto end_window; // [S1_cv_fast 1x/CV 5-cap guard]
    for unrolled blk in 0 .. 7:
      if ((blk & 1) == 0 && blk > 0): if (ge_c24_14221312(c_slot[23..0]) == 1) goto end_window; // [S1_cv_fast 3x/CV 2-blk c_slot guard @ blk=2,4,6]
      for unrolled limb in 0 .. 7:
        m = extract_u32_limb(bmasks[blk], limb);
        if (nz32_or1(m) == 1):
          while (true):
            (bit, m) = pop1_ctz32_1bit(m);
            idx = pack_idx11_32(blk, limb, bit); A_w = pack_projA21(idx);
            (a0_hi29, bo_a15) = sub_aw_hi29_bo15(C9_hi29, blk, limb, bit); a0_s = concat(a0_hi29, a0_lo3);
            (e0_hi29, bo_e15) = sub_aw_hi29_bo15(Ce0_C9_hi29, blk, limb, bit); e0_s = concat(e0_hi29, e0_lo3);
            maja_15 = c0a1[17..3] ^ (a0_hi29[14..0] & c0x1[17..3]); che_15 = cv5[17..3] ^ (e0_hi29[14..0] & c4x5[17..3]);
            (mc_15, cy_mc15) = add15_co(maja_15, che_15); (bx_aw_15, cy_aw15) = add_aw_hi15_co(C_BX0_m_C9_hi29[14..0], blk, limb, bit); (pre_15, cy_pre15) = add15_co(bx_aw_15, mc_15);
            (pre_27, cy_p27, ab15) = s2_pre27_phi14(pre_15, cy_mc15, cy_aw15, cy_pre15, bo_a15, bo_e15, P0_hi14, P1_hi14, P2_hi14, P3_hi14);
            s0a_26 = S0_26_from4(a0_s); s1e_26 = S1_26_from4(e0_s);
            (c5_a, c5_b) = s2_c5_pair(s0a_26[0], s1e_26[0], pre_27[1..0], bx_lo3_nz); (bx_01_hi25, c30_a) = add25_cin_co(s0a_26[25..1], s1e_26[25..1], c5_a); (bx_hi25, c30_b) = add25_cin_co(bx_01_hi25, pre_27[26..2], c5_b); bx_30 = concat(bx_hi25, 0#5); pos8 = bx_30[12..5]; q13 = bx_30[29..13];
            if (pos8[7] == 0): // [S2_pf_1w_lo]
              c_pf_1w_lo = inc24(c_pf_1w_lo[23..0]); h18 = bx_30[29..18];
              bm1_0 = one_word_load256(concat(0#19, q13[12..0])); bm2_0 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
              hit_mask = extract_16cosets_1w_lo_bm(bm1_0, bm2_0, pos8[6..0])[15..0];
            elif (lt_const8_189(pos8) == 1): // [S2_pf_1w_hi]
              c_pf_1w_hi = inc23(c_pf_1w_hi[22..0]); h18 = bx_30[29..18];
              bm1_0 = one_word_load256(concat(0#19, q13[12..0])); bm2_0 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
              hit_mask = extract_16cosets_1w_hi_bm(bm1_0, bm2_0, pos8[5..0])[15..0];
            elif (lt_const13_1fbd(bx_30[17..5]) == 1): // [S2_pf_2w]
              c_pf_2w = inc23(c_pf_2w[22..0]);
              h18 = bx_30[29..18]; q13p = inc13(q13[12..0]);
              bm1_0 = one_word_load256(concat(0#19, q13[12..0])); bm2_0 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
              bm1_1 = one_word_load256(concat(0#19, q13p[12..0])); bm2_1 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13p[11..0], h18)));
              hit_mask = extract_16cosets_2w_bm(bm1_0, bm2_0, bm1_1, bm2_1, pos8)[15..0];
            else: // [S2_pf_b18]
              if (ge_c23_208269(c_pf_b18[22..0]) == 1) goto end_window; c_pf_b18 = inc23(c_pf_b18[22..0]);
              q13p = inc13(q13[12..0]);
              w1_0 = one_word_load256(concat(0#19, q13[12..0])); w1_1 = one_word_load256(concat(0#19, q13p[12..0]));
              m1 = extract_16cosets_2w(w1_0, w1_1, pos8)[15..0]; hit_mask = 0;
              if (nz16_or1(m1) == 1):
                while (true): // [S3_bm1_fb]
                  if (ge_c23_597615(c_bm1_fb[22..0]) == 1) goto end_window; c_bm1_fb = inc23(c_bm1_fb[22..0]);
                  (ci, lsb, m1) = pop1_lsb16_1bit(m1);
                  cof7_f = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0]))[102..96]; x_f = concat(0#2, add25_u7(bx_30[29..5], cof7_f), 0#5);
                  h2_hi = xor12_addr(x_f[24..13], x_f[29..18]); h2_lo = x_f[12..5];
                  hv = bit_select256(one_word_load256(concat(0#18, 1#1, 0#1, h2_hi)), h2_lo);
                  hm_v = lsb & concat16(hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv);
                  hit_mask = (hit_mask | hm_v)[15..0];
                  if (nz16_next_or1(m1) == 0) break;
            if (nz16_or1(hit_mask) == 1):
              while (true): // [S4_bm2_swar25x10]
                c_bm2 = inc25(c_bm2[24..0]);
                (ci, hit_mask) = pop1_ctz16_1bit(hit_mask);
                cs_w = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0])); (cof7, blk_st, nb) = unpack_coset_sched_cof7_t2(cs_w); (x25_lo14, x25_hi6, c14_18, c24) = add25_u7_split_s4_noc25(bx_30[29..5], cof7);
                buck = x25_lo14; tag6 = x25_hi6; fib0 = cs_w[31..0];
                row = one_word_load256(concat(0#17, 1#1, buck));
                slot_mask = match_25x10b(row, tag6);
                if (nz25_or1(slot_mask) == 0): { if (nz16_next_or1(hit_mask) == 0) break; continue; }
                while (true): // [S5_slot_u4_bp_slp]
                  c_slot = inc24(c_slot[23..0]);
                  (u4, slot_mask) = pop1_u4_25_1bit(slot_mask, row);
                  x25 = add25_u7_finish_s5(x25_lo14, x25_hi6, bx_30[23..19], c14_18); c25 = bx_30[29] & c24; x = concat(0#2, x25, 0#5);
                  (bx_hi2, s0a_hi2) = finish_s2_top2_b30_31(bo_a15, bo_e15, ab15, P0_hi14, P1_hi14, P2_hi14, P3_hi14, cy_p27, c30_a, c30_b, a0_s, e0_s);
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
                      if ((ge_c23_2495874(c_claw[22..0]) | ge_c24_14612392(c_h8_lmb[23..0]) | ge_c23_4139072(c_s2y[22..0])) == 1) goto end_window; c_claw = inc23(c_claw[22..0]); // [S7_claw_s2_setup]
                      diff_b30 = R[30] ^ S[30]; fib = concat(diff_b30, diff_b30, fib0[29..0]);
                      bx_full = concat(bx_hi2, bx_30[29..5], 0#5); s0a_s = concat(s0a_hi2, s0a_26, S0_lo4(a0_s));
                      T_ha_hi29 = sub29_bin(C_h0_bx[31..3], a0_hi29, bo3_ha); h_a0 = concat(sub27_1bit(T_ha_hi29[28..2], bx_full[31..5]), T_ha_hi29[1..0], T_ha_lo3); a1 = u - h_a0; maja_hi14 = c0a1[31..18] ^ (a0_s[31..18] & c0x1[31..18]); maja_s = concat(maja_hi14, maja_15, maja_lo3); e1 = cv2 + a1 - s0a_s - maja_s;
                      C_w2 = C_cv5_k2 - S0(a1) - maj(a1, a0_s, cv0) - S1(e1) - ch(e1, e0_s, cv4);
                      t_gu = sub32_g17_m_x(u); C_s10 = t_gu; const2 = concat(0#2, sub30_1bit(t_gu[29..0], C_w2[29..0])); nb_m1 = nb_minus1_2b(nb[2..0]);
                      c2h = const2[29..11];
                      r0_0 = sub19_2f2bf(c2h[18..0]);
                      r0_1 = inc16_hi3(r0_0);
                      n_seen = 0; C_s10_p1 = inc12(C_s10[11..0]); K_c11 = C_w2[11] ^ const2[11] ^ C_s10_p1[11];
                      c2lo = const2[10..0]; w_kb = one_word_load256(concat(0#18, 0x31#6, c2lo[10..3])); bk = extract_k11_bucket_5b(w_kb, c2lo[2..0]);
                      if (!nb[1]):
                        if (nb[0]): { ch_arr = s8_s9_common_head_nb(1, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(1, r0_0, ch_arr); }
                        else: { ch_arr = s8_s9_common_head_nb(4, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(4, r0_0, ch_arr); }
                      else:
                        if (!nb[0]): { ch_arr = s8_s9_common_head_nb(2, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(2, r0_0, ch_arr); }
                        else: { ch_arr = s8_s9_common_head_nb(3, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(3, r0_0, ch_arr); }
                      lo3_nz = r0_0[0] | r0_0[1] | r0_0[2];
                      m4_all0 = ~(r0_0[3] | r0_0[4] | r0_0[5] | r0_0[6]);
                      m4_all1 = r0_0[3] & r0_0[4] & r0_0[5] & r0_0[6];
                      if (!lo3_nz):
                        if (m4_all0 | m4_all1):
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_slow_v_sc[15..0] >= CAP_S2_SLOW_V_SC) goto end_window; c_s2_slow_v_sc = inc16(c_s2_slow_v_sc[15..0]); // [S8_S9_SLOW_V_SC]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_SC(ch_arr[bi], r0_0, r0_1, r0_7_10, m4_all1, K_c11);
                            else:
                              if (c_s2_slow_v_vec[15..0] >= CAP_S2_SLOW_V_VEC) goto end_window; c_s2_slow_v_vec = inc16(c_s2_slow_v_vec[15..0]); // [S8_S9_SLOW_V_VEC]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, m4_all1, K_c11);
                            hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                            cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) break;
                            bi = inc2_1bit(bi);
                        else:
                          if (ge_c23_860137(c_s7_r0_f24a_c1a[22..0]) == 1) goto end_window; c_s7_r0_f24a_c1a = inc23(c_s7_r0_f24a_c1a[22..0]); // [S7_r0_F24A_C1A]
                          (r0_0, r0_1, _, _, dl_0, dl_1) = s7_r0_F24A_C1A(r0_0, r0_1, 1);
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_sc_lo[22..0] >= CAP_SC_LO) goto end_window; c_s2_sc_lo = inc23(c_s2_sc_lo[22..0]); // [S8_S9_SC_LO]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_SC_LO(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                            else:
                              if (ge_c17_85364(c_s2_slow_c1a_vec[16..0]) == 1) goto end_window; c_s2_slow_c1a_vec = inc17(c_s2_slow_c1a_vec[16..0]); // [S8_S9_SLOW_C1A_VEC]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                            hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                            cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) break;
                            bi = inc2_1bit(bi);
                      elif (m4_all1):
                        if (ge_c23_138276(c_s7_r0_slow_c2[22..0]) == 1) goto end_window; c_s7_r0_slow_c2 = inc23(c_s7_r0_slow_c2[22..0]); // [S7_r0_SLOW_C2]
                        (r0_0, r0_1, dl_0) = s7_r0_SLOW_C2(r0_0, r0_1, r0_7_10);
                        bi = 0#2;
                        while (true):
                          if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                            if (c_s2_slow_c2_sc[22..0] >= CAP_S2_SLOW_C2_SC) goto end_window; c_s2_slow_c2_sc = inc23(c_s2_slow_c2_sc[22..0]); // [S8_S9_SLOW_C2_SC]
                            (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, K_c11);
                          else:
                            if (c_s2_slow_c2_vec[15..0] >= CAP_S2_SLOW_C2_VEC) goto end_window; c_s2_slow_c2_vec = inc16(c_s2_slow_c2_vec[15..0]); // [S8_S9_SLOW_C2_VEC]
                            (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, K_c11);
                          hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                          cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                          (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                          (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                          res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                          if (neq2_1bit(bi, nb_m1) == 0) break;
                          bi = inc2_1bit(bi);
                      else:
                        if (r0_0[0]):
                          if (ge_c23_1171754(c_s7_r0_f13[22..0]) == 1) goto end_window; c_s7_r0_f13 = inc23(c_s7_r0_f13[22..0]); // [S7_r0_F13]
                          (r0_0, r0_1, is_sc_lo_12, is_sc_lo_34) = s7_r0_F13(r0_0, r0_1); kind = 0;
                        elif (r0_0[1]):
                          if (ge_c23_860137(c_s7_r0_f24a_c1a[22..0]) == 1) goto end_window; c_s7_r0_f24a_c1a = inc23(c_s7_r0_f24a_c1a[22..0]); // [S7_r0_F24A_C1A]
                          (r0_0, r0_1, is_sc_lo_12, is_sc_lo_34, ign0, ign1) = s7_r0_F24A_C1A(r0_0, r0_1, 0); kind = 1;
                        else:
                          if (ge_c23_294678(c_s7_r0_f24b[22..0]) == 1) goto end_window; c_s7_r0_f24b = inc23(c_s7_r0_f24b[22..0]); // [S7_r0_F24B]
                          (r0_0, r0_1, is_sc_lo_12, is_sc_lo_34) = s7_r0_F24B(r0_0, r0_1); kind = 2;
                        is_f34 = r0_0[3]; is_sc_lo = is_f34 ? is_sc_lo_34 : is_sc_lo_12;
                        if (is_sc_lo): // Explicit +1 branch/equal1/join in S7_claw_s2_setup for SC_LO vs SC_HI dispatch
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_sc_lo[22..0] >= CAP_SC_LO) goto end_window; c_s2_sc_lo = inc23(c_s2_sc_lo[22..0]); // [S8_S9_SC_LO]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_sc_lo(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_sc_lo(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            else:
                              if (s8_s9_vec_cap_hit(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) == 1) goto end_window; (c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) = s8_s9_vec_inc(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b); // [S8_S9_VEC_{F13,F24A,F24B}]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_s16(kind, 1, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_s16(kind, 1, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], (hit0,hit1,hit2,hit3), (ax0,ax1,ax2,ax3), (ub0,ub1,ub2,ub3), C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, (cnts_d[0],cnts_d[1],cnts_d[2],cnts_d[3],cnts_d[4],cnts_d[5],cnts_d[6],n_seen));
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) break;
                            bi = inc2_1bit(bi);
                        else:
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_sc_hi[22..0] >= CAP_SC_HI) goto end_window; c_s2_sc_hi = inc23(c_s2_sc_hi[22..0]); // [S8_S9_SC_HI]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_s16(kind, 0, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_s16(kind, 0, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            else:
                              if (s8_s9_vec_cap_hit(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) == 1) goto end_window; (c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) = s8_s9_vec_inc(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b); // [S8_S9_VEC_{F13,F24A,F24B}]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_s16(kind, 1, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_s16(kind, 1, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], (hit0,hit1,hit2,hit3), (ax0,ax1,ax2,ax3), (ub0,ub1,ub2,ub3), C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, (cnts_d[0],cnts_d[1],cnts_d[2],cnts_d[3],cnts_d[4],cnts_d[5],cnts_d[6],n_seen));
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) break;
                            bi = inc2_1bit(bi);
                  if (nz25_next_or1(slot_mask) == 0) break;
                if (nz16_next_or1(hit_mask) == 0) break;
            if (nz31_or1(m[31..1]) == 0) break;
    done_cv:;
    cvi = inc23(cvi[22..0]);
  end_window:;
  win_idx = win_idx + 1; // [<= G_WIN add-mod-2^256]
  goto outer_loop; // [+1 unconditional back-edge branch per window in S0_win_exit_abort -> online_join_branch; loop header returns NOT_FOUND iff win_idx == G_WIN]
s7_exit_dispatch:;
  is_res1 = (~res_d[1]) & res_d[0]; is_res2 = res_d[1] & (~res_d[0]);
  if (is_res1 == 1): goto end_window;
  if (is_res2 == 1): return FOUND;
  goto done_cv;
```
### 4.4 Complete Exhibited Helper Function Bodies (Zero Omitted Helpers, Zero Prose)

Every helper called anywhere in `P0..P4` has the exact, self-contained, freestanding integer capped-operation body below (zero prose specifications, zero library calls):

```text
//   INV_ALO_P1[0..7] = (0x39, 0x31, 0x29, 0x21, 0x19, 0x11, 0x09, 0x01); // ((~(7|(blk<<3)))&0x3f)+1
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
extract_u64_limb(w256, limb) := w256[64*limb+63 .. 64*limb];
extract_u16_limb(w256, limb) := w256[16*limb+15 .. 16*limb];
pack_idx11_16(blk, limb, bit) := concat(blk[2..0], limb[3..0], bit[3..0]);
extract_u32_limb(w256, limb) := w256[32*limb+31 .. 32*limb];
pack_idx11_32(blk, limb, bit) := concat(blk[2..0], limb[2..0], bit[4..0]);
unpack_coset_sched_bx_t2(cs_w) := (cs_w[127..96], cs_w[63..32], cs_w[95..64]);
unpack_16x_u32(lo, hi) := (lo[31..0],lo[63..32],lo[95..64],lo[127..96],lo[159..128],lo[191..160],lo[223..192],lo[255..224], hi[31..0],hi[63..32],hi[95..64],hi[127..96],hi[159..128],hi[191..160],hi[223..192],hi[255..224]);
unpack_6x_u32(R) := (R[31..0], R[63..32], R[95..64], R[127..96], R[159..128], R[191..160]);
unpack_8x_u32(w) := (w[31..0], w[63..32], w[95..64], w[127..96], w[159..128], w[191..160], w[223..192], w[255..224]);
pack_8x_u32(x0,x1,x2,x3,x4,x5,x6,x7) := concat(x7,x6,x5,x4,x3,x2,x1,x0);
concat4(b3,b2,b1,b0) := concat(b3,b2,b1,b0);
concat16(b15,b14,b13,b12,b11,b10,b9,b8,b7,b6,b5,b4,b3,b2,b1,b0) := concat(b15,b14,b13,b12,b11,b10,b9,b8,b7,b6,b5,b4,b3,b2,b1,b0);
concat32(b31,b30,b29,b28,b27,b26,b25,b24,b23,b22,b21,b20,b19,b18,b17,b16,b15,b14,b13,b12,b11,b10,b9,b8,b7,b6,b5,b4,b3,b2,b1,b0) := concat(b31,b30,b29,b28,b27,b26,b25,b24,b23,b22,b21,b20,b19,b18,b17,b16,b15,b14,b13,b12,b11,b10,b9,b8,b7,b6,b5,b4,b3,b2,b1,b0);
pack_4x_u64(L0,L1,L2,L3) := concat(L3,L2,L1,L0);
pack_8x_256b(a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14,a15,a16,a17,a18,a19,a20,a21,a22,a23,a24,a25,a26,a27,a28,a29,a30,a31, b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31) := (pack_8x_u32(a0,a1,a2,a3,a4,a5,a6,a7), pack_8x_u32(a8,a9,a10,a11,a12,a13,a14,a15), pack_8x_u32(a16,a17,a18,a19,a20,a21,a22,a23), pack_8x_u32(a24,a25,a26,a27,a28,a29,a30,a31), pack_8x_u32(b0,b1,b2,b3,b4,b5,b6,b7), pack_8x_u32(b8,b9,b10,b11,b12,b13,b14,b15), pack_8x_u32(b16,b17,b18,b19,b20,b21,b22,b23), pack_8x_u32(b24,b25,b26,b27,b28,b29,b30,b31));
pack_idx11(blk, limb, bit) := concat(blk[2..0], limb[1..0], bit[5..0]);
match_25x10b(row, tag6): // Zero-leak t_dummy pads all 25 slots -> uniform 25-slot tag match (0 thermometer ops, -33g/call vs prior thermometer)
 for unrolled s in 0..24:
  sh = 10 * s; diff_s = (row[sh+0]^tag6[0]) | (row[sh+1]^tag6[1]) | (row[sh+2]^tag6[2]) | (row[sh+3]^tag6[3]) | (row[sh+4]^tag6[4]) | (row[sh+5]^tag6[5]);
 return concat(0#7, ~diff_24,~diff_23,~diff_22,~diff_21,~diff_20,~diff_19,~diff_18,~diff_17,~diff_16,~diff_15,~diff_14,~diff_13,~diff_12,~diff_11,~diff_10,~diff_9,~diff_8,~diff_7,~diff_6,~diff_5,~diff_4,~diff_3,~diff_2,~diff_1,~diff_0)[24..0];
unpack_coset_sched_t2(cs_w) := (cs_w[63..32], cs_w[95..64]);
unpack_lane32(w256, q) := w256[32*q+31 .. 32*q];
unpack_a3_lane(w0, w1, q) := (q < 8) ? w0[32*q+31 .. 32*q] : w1[32*(q-8)+31 .. 32*(q-8)];
unpack_core56(core) := (core.A4, core.A5, core.A6, core.A7, core.E8, core.E9, core.E10, core.E11, core.W12, core.W13, core.W14, core.W15, core.W16, core.W17);
bind_p0b_core(core) := (core.A4, core.A5, core.A6, core.A7, core.E8, core.E9, core.E10, core.E11, core.W12, core.W13, core.W14, core.W15);

S0(x) := ((x>>2)|(x<<30)) ^ ((x>>13)|(x<<19)) ^ ((x>>22)|(x<<10));
S1(x) := ((x>>6)|(x<<26)) ^ ((x>>11)|(x<<21)) ^ ((x>>25)|(x<<7));
s0(x) := ((x>>7)|(x<<25)) ^ ((x>>18)|(x<<14)) ^ (x>>3);
s1(x) := ((x>>17)|(x<<15)) ^ ((x>>19)|(x<<13)) ^ (x>>10);
maj(x, y, z) := (x & (y ^ z)) ^ (y & z);
maj_A5A4(x) := (A5 & A4) ^ ((A5 ^ A4) & x);
cond_dec29(c, bit):
 o[0] = c[0] ^ bit; bo = (~c[0]) & bit;
 for unrolled i in 1..27: { o[i] = c[i] ^ bo; bo = (~c[i]) & bo; }
 o[28] = c[28] ^ bo;
 return concat(o[28..0]);
cond_inc29(c, bit):
 o[0] = c[0] ^ bit; cy = c[0] & bit;
 for unrolled i in 1..27: { o[i] = c[i] ^ cy; cy = c[i] & cy; }
 o[28] = c[28] ^ cy;
 return concat(o[28..0]);
add3_inc1_co(x3):
 o0 = ~x3[0]; cy = x3[0]; o1 = x3[1] ^ cy; cy = x3[1] & cy; o2 = x3[2] ^ cy; cy3 = x3[2] & cy;
 return (concat(o2, o1, o0), cy3);
add3_co(a3, b3):
 o0 = a3[0] ^ b3[0]; cy = a3[0] & b3[0];
 d1 = a3[1] ^ b3[1]; o1 = d1 ^ cy; cy = (a3[1] & b3[1]) | (d1 & cy);
 d2 = a3[2] ^ b3[2]; o2 = d2 ^ cy; cy = (a3[2] & b3[2]) | (d2 & cy);
 return (concat(o2, o1, o0), cy);
sub3_co(a3, b3):
 o0 = a3[0] ^ b3[0]; bo = (~a3[0]) & b3[0];
 d1 = a3[1] ^ b3[1]; o1 = d1 ^ bo; bo = ((~a3[1]) & b3[1]) | ((~d1) & bo);
 d2 = a3[2] ^ b3[2]; o2 = d2 ^ bo; bo = ((~a3[2]) & b3[2]) | ((~d2) & bo);
 return (concat(o2, o1, o0), bo);
sub5_const20(x5):
 o0 = x5[0]; tbo = x5[0]; o1 = x5[1] ^ tbo; tbo = x5[1] | tbo;
 o2 = ~(x5[2] ^ tbo); tbo = x5[2] & tbo; o3 = x5[3] ^ tbo; tbo = x5[3] | tbo; o4 = ~(x5[4] ^ tbo);
 return concat(o4, o3, o2, o1, o0);
s0_u29_setup(cv5, c0x1, c0a1, c4x5, C_e0, C9_star, C_BX0, T_cx0_lo5):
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
S0_26_from4(x):
 for unrolled i in 4..29: o[i-4] = x[(i+2)%32] ^ x[(i+13)%32] ^ x[(i+22)%32];
 return concat(o[25..0]);
S1_26_from4(x):
 for unrolled i in 4..29: o[i-4] = x[(i+6)%32] ^ x[(i+11)%32] ^ x[(i+25)%32];
 return concat(o[25..0]);
S0_lo4(x):
 for unrolled i in 0..3: o[i] = x[i+2] ^ x[i+13] ^ x[i+22];
 return concat(o[3..0]);
s2_c5_pair(s0_4, s1_4, pre_lo2, bx_lo3_nz):
 c_lo4 = bx_lo3_nz | pre_lo2[0]; c5_b = c_lo4 | pre_lo2[1]; ns4 = ~(pre_lo2[1] ^ c_lo4);
 return ((s0_4 & s1_4) | ((s0_4 | s1_4) & ns4), c5_b);
finish_s2_top2_b30_31(bo_a15, bo_e15, ab15, P0, P1, P2, P3, cy_p27, c30_a, c30_b, a0_s, e0_s):
  p12 = P0[12] ^ (bo_a15 & P1[12]) ^ (bo_e15 & P2[12]) ^ (ab15 & P3[12]);
  p13 = P0[13] ^ (bo_a15 & P1[13]) ^ (bo_e15 & P2[13]) ^ (ab15 & P3[13]);
 pre27 = p12 ^ cy_p27; pre28 = p13 ^ (p12 & cy_p27);
 s0_30 = a0_s[0] ^ a0_s[11] ^ a0_s[20]; s0_31 = a0_s[1] ^ a0_s[12] ^ a0_s[21];
 s1_30 = e0_s[4] ^ e0_s[9] ^ e0_s[23]; s1_31 = e0_s[5] ^ e0_s[10] ^ e0_s[24];
 d01 = s0_30 ^ s1_30; b01_30 = d01 ^ c30_a; b01_31 = s0_31 ^ s1_31 ^ ((s0_30 & s1_30) | (d01 & c30_a));
 dbx = b01_30 ^ pre27; bx30 = dbx ^ c30_b; bx31 = b01_31 ^ pre28 ^ ((b01_30 & pre27) | (dbx & c30_b));
 return (concat(bx31, bx30), concat(s0_31, s0_30));
sub14_1fff(x): o[0]=~x[0]; bo=~x[0]; for unrolled b in 1..12: { o[b]=~(x[b]^bo); bo=(~x[b])|bo; } o[13]=x[13]^bo; return concat(o[13..0]);
dec14(x): o[0]=~x[0]; bo=~x[0]; for unrolled b in 1..12: { o[b]=x[b]^bo; bo=(~x[b])&bo; } o[13]=x[13]^bo; return concat(o[13..0]);
add14_1fff(x): o[0]=~x[0]; cy=x[0]; for unrolled b in 1..12: { o[b]=~(x[b]^cy); cy=x[b]|cy; } o[13]=x[13]^cy; return concat(o[13..0]);
add14(a, b): o[0]=a[0]^b[0]; c=a[0]&b[0]; for unrolled i in 1..12: { d=a[i]^b[i]; o[i]=d^c; c=(a[i]&b[i])|(d&c); } o[13]=a[13]^b[13]^c; return concat(o[13..0]);
s0_phi14_anf(c0a1, c0x1, cv5, c4x5, C9_hi29, Ce0_C9_hi29, C_BX0_m_C9_hi29):
 a0_h0 = sub14_1fff(C9_hi29[28..15]); a0_h1 = dec14(a0_h0); e0_h0 = sub14_1fff(Ce0_C9_hi29[28..15]); e0_h1 = dec14(e0_h0);
 cbx = add14_1fff(C_BX0_m_C9_hi29[28..15]);
 mh0 = c0a1[31..18] ^ (a0_h0 & c0x1[31..18]); mh1 = c0a1[31..18] ^ (a0_h1 & c0x1[31..18]);
 ch0 = cv5[31..18] ^ (e0_h0 & c4x5[31..18]); ch1 = cv5[31..18] ^ (e0_h1 & c4x5[31..18]);
 bm0 = add14(cbx, mh0); bm1 = add14(cbx, mh1);
  P00 = add14(bm0, ch0); P10 = add14(bm1, ch0); P01 = add14(bm0, ch1); P11 = add14(bm1, ch1);
  P1 = P00 ^ P10; P2 = P00 ^ P01; P3 = concat(P1[13..1] ^ P01[13..1] ^ P11[13..1], 0#1);
  return (P00, P1, P2, P3);
add15_co(a, b): o[0]=a[0]^b[0]; c=a[0]&b[0]; for unrolled i in 1..14: { d=a[i]^b[i]; o[i]=d^c; c=(a[i]&b[i])|(d&c); } return (concat(o[14..0]), c);
add_aw_hi15_co(c, blk, limb, bit):
 o[0]=c[0]^bit[0]; cy=c[0]&bit[0]; for unrolled b in 1..4: { d=c[b]^bit[b]; o[b]=d^cy; cy=(c[b]&bit[b])|(d&cy); }
 if (limb & 1): { o[5]=~(c[5]^cy); cy=c[5]|cy; } else: { o[5]=c[5]^cy; cy=c[5]&cy; }
 for unrolled b in 6..8: { o[b]=~(c[b]^cy); cy=c[b]|cy; } o[9]=c[9]^cy; cy=c[9]&cy;
 for unrolled b in 10..11: { if ((limb>>(b-9))&1): { o[b]=~(c[b]^cy); cy=c[b]|cy; } else: { o[b]=c[b]^cy; cy=c[b]&cy; } }
 for unrolled b in 12..14: { if ((blk>>(b-12))&1): { o[b]=~(c[b]^cy); cy=c[b]|cy; } else: { o[b]=c[b]^cy; cy=c[b]&cy; } }
 return (concat(o[14..0]), cy);
s2_pre27_phi14(pre_15, cy_mc15, cy_aw15, cy_pre15, bo_a15, bo_e15, P0, P1, P2, P3):
  ab15 = bo_a15 & bo_e15; ph[0] = P0[0] ^ (bo_a15 & P1[0]) ^ (bo_e15 & P2[0]);
  for unrolled b in 1..11: ph[b] = P0[b] ^ (bo_a15 & P1[b]) ^ (bo_e15 & P2[b]) ^ (ab15 & P3[b]);
 ds = cy_mc15 ^ cy_aw15; c0 = ds ^ cy_pre15; c1 = (cy_mc15 & cy_aw15) | (ds & cy_pre15);
 o[0] = ph[0] ^ c0; c = ph[0] & c0; d1 = ph[1] ^ c1; o[1] = d1 ^ c; c = (ph[1] & c1) | (d1 & c);
 for unrolled b in 2..11: { o[b] = ph[b] ^ c; c = ph[b] & c; }
 return (concat(o[11..0], pre_15), c, ab15);
ch(x, y, z) := (x & y) ^ (~x & z);
sub32_neq_fib(a, b, fib):
 err = a[0] ^ b[0]; bo = (~a[0]) & b[0];
 d1 = a[1] ^ b[1]; err = err | (d1 ^ bo); bo = (~a[1]) & b[1];
 d2 = a[2] ^ b[2]; err = err | (~(d2 ^ bo)); bo = (~a[2]) | b[2];
 d3 = a[3] ^ b[3]; err = err | (d3 ^ bo); bo = (~a[3]) & b[3];
 d4 = a[4] ^ b[4]; err = err | (~(d4 ^ bo)); bo = (~a[4]) | b[4];
 for unrolled i in 5..30:
  di = a[i] ^ b[i]; fi = di ^ fib[i]; err = err | (fi ^ bo);
  bo = ((~a[i]) & b[i]) | ((~di) & fib[i]);
 err = err | (a[31] ^ b[31] ^ fib[31] ^ bo);
 return err;
maj_A4_wire(a3, a2) := concat((a3[31]|a2[31]),(a3[30]|a2[30]),(a3[29]&a2[29]),(a3[28]|a2[28]),(a3[27]&a2[27]),(a3[26]|a2[26]),(a3[25]&a2[25]),(a3[24]&a2[24]),(a3[23]|a2[23]),(a3[22]&a2[22]),(a3[21]&a2[21]),(a3[20]|a2[20]),(a3[19]&a2[19]),(a3[18]&a2[18]),(a3[17]&a2[17]),(a3[16]|a2[16]),(a3[15]&a2[15]),(a3[14]&a2[14]),(a3[13]&a2[13]),(a3[12]&a2[12]),(a3[11]&a2[11]),(a3[10]|a2[10]),(a3[9]|a2[9]),(a3[8]&a2[8]),(a3[7]|a2[7]),(a3[6]&a2[6]),(a3[5]&a2[5]),(a3[4]&a2[4]),(a3[3]|a2[3]),(a3[2]|a2[2]),(a3[1]|a2[1]),(a3[0]|a2[0]));
add32_A4(x):
 o[0]=~x[0]; cy=x[0]; o[1]=~(x[1]^cy); cy=x[1]|cy; o[2]=~(x[2]^cy); cy=x[2]|cy; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=x[5]^cy; cy=x[5]&cy; o[6]=x[6]^cy; cy=x[6]&cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=~(x[9]^cy); cy=x[9]|cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=x[13]^cy; cy=x[13]&cy; o[14]=x[14]^cy; cy=x[14]&cy; o[15]=x[15]^cy; cy=x[15]&cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=x[22]^cy; cy=x[22]&cy; o[23]=~(x[23]^cy); cy=x[23]|cy; o[24]=x[24]^cy; cy=x[24]&cy; o[25]=x[25]^cy; cy=x[25]&cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add32_A5_m_S0A4(x):
 o[0]=x[0]; o[1]=x[1]; o[2]=~x[2]; cy=x[2]; o[3]=x[3]^cy; cy=x[3]&cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=x[5]^cy; cy=x[5]&cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=~(x[8]^cy); cy=x[8]|cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=~(x[12]^cy); cy=x[12]|cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=x[22]^cy; cy=x[22]&cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=x[25]^cy; cy=x[25]&cy; o[26]=x[26]^cy; cy=x[26]&cy; o[27]=~(x[27]^cy); cy=x[27]|cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_E8_A4_K8_m_x(x):
 o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=x[2]^bo; bo=x[2]|bo; o[3]=~(x[3]^bo); bo=x[3]&bo; o[4]=~(x[4]^bo); bo=x[4]&bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=~(x[6]^bo); bo=x[6]&bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=~(x[8]^bo); bo=x[8]&bo; o[9]=~(x[9]^bo); bo=x[9]&bo; o[10]=~(x[10]^bo); bo=x[10]&bo; o[11]=x[11]^bo; bo=x[11]|bo; o[12]=x[12]^bo; bo=x[12]|bo; o[13]=x[13]^bo; bo=x[13]|bo; o[14]=~(x[14]^bo); bo=x[14]&bo; o[15]=~(x[15]^bo); bo=x[15]&bo; o[16]=~(x[16]^bo); bo=x[16]&bo; o[17]=~(x[17]^bo); bo=x[17]&bo; o[18]=x[18]^bo; bo=x[18]|bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=~(x[21]^bo); bo=x[21]&bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=~(x[23]^bo); bo=x[23]&bo; o[24]=x[24]^bo; bo=x[24]|bo; o[25]=x[25]^bo; bo=x[25]|bo; o[26]=~(x[26]^bo); bo=x[26]&bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=~(x[28]^bo); bo=x[28]&bo; o[29]=x[29]^bo; bo=x[29]|bo; o[30]=~(x[30]^bo); bo=x[30]&bo; o[31]=~(x[31]^bo);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
ge_c17_77408(x): // 6 and1 + 5 or1 = 11g (C=77408 #x12e60, tz=5; vs ucomp17=65g)
 g = x[5];
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] & g;
 return g;
ge_c17_85364(x): // 8 and1 + 6 or1 = 14g (C=85364 #x14d74, tz=2; vs ucomp17=65g)
 g = x[2];
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] & g;
 return g;
sub32_m_k39_0(x):
 o[0]=x[0]; o[1]=x[1]; o[2]=x[2]; o[3]=~x[3]; cy=x[3]; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=x[7]^cy; cy=x[7]&cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=x[10]^cy; cy=x[10]&cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=~(x[12]^cy); cy=x[12]|cy; o[13]=x[13]^cy; cy=x[13]&cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=~(x[18]^cy); cy=x[18]|cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=~(x[21]^cy); cy=x[21]|cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=x[25]^cy; cy=x[25]&cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=~(x[27]^cy); cy=x[27]|cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=~(x[29]^cy); cy=x[29]|cy; o[30]=x[30]^cy; cy=x[30]&cy; o[31]=~(x[31]^cy);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_mk1_m_x(x):
 o[0]=~x[0]; o[1]=~x[1]; o[2]=~x[2]; o[3]=~x[3]; o[4]=x[4]; bo=x[4]; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=~(x[6]^bo); bo=x[6]&bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=~(x[8]^bo); bo=x[8]&bo; o[9]=~(x[9]^bo); bo=x[9]&bo; o[10]=x[10]^bo; bo=x[10]|bo; o[11]=~(x[11]^bo); bo=x[11]&bo; o[12]=~(x[12]^bo); bo=x[12]&bo; o[13]=~(x[13]^bo); bo=x[13]&bo; o[14]=x[14]^bo; bo=x[14]|bo; o[15]=~(x[15]^bo); bo=x[15]&bo; o[16]=x[16]^bo; bo=x[16]|bo; o[17]=x[17]^bo; bo=x[17]|bo; o[18]=x[18]^bo; bo=x[18]|bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=x[20]^bo; bo=x[20]|bo; o[21]=x[21]^bo; bo=x[21]|bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=~(x[23]^bo); bo=x[23]&bo; o[24]=x[24]^bo; bo=x[24]|bo; o[25]=~(x[25]^bo); bo=x[25]&bo; o[26]=~(x[26]^bo); bo=x[26]&bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=x[29]^bo; bo=x[29]|bo; o[30]=x[30]^bo; bo=x[30]|bo; o[31]=~(x[31]^bo);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_g16_m_x(x):
 o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=~(x[2]^bo); bo=x[2]&bo; o[3]=~(x[3]^bo); bo=x[3]&bo; o[4]=x[4]^bo; bo=x[4]|bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=x[6]^bo; bo=x[6]|bo; o[7]=~(x[7]^bo); bo=x[7]&bo; o[8]=x[8]^bo; bo=x[8]|bo; o[9]=~(x[9]^bo); bo=x[9]&bo; o[10]=~(x[10]^bo); bo=x[10]&bo; o[11]=~(x[11]^bo); bo=x[11]&bo; o[12]=x[12]^bo; bo=x[12]|bo; o[13]=x[13]^bo; bo=x[13]|bo; o[14]=~(x[14]^bo); bo=x[14]&bo; o[15]=~(x[15]^bo); bo=x[15]&bo; o[16]=~(x[16]^bo); bo=x[16]&bo; o[17]=x[17]^bo; bo=x[17]|bo; o[18]=~(x[18]^bo); bo=x[18]&bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=x[21]^bo; bo=x[21]|bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=x[23]^bo; bo=x[23]|bo; o[24]=~(x[24]^bo); bo=x[24]&bo; o[25]=x[25]^bo; bo=x[25]|bo; o[26]=x[26]^bo; bo=x[26]|bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=~(x[29]^bo); bo=x[29]&bo; o[30]=x[30]^bo; bo=x[30]|bo; o[31]=x[31]^bo;
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_m_cbase(x):
 o[0]=x[0]; o[1]=~x[1]; cy=x[1]; o[2]=x[2]^cy; cy=x[2]&cy; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=~(x[4]^cy); cy=x[4]|cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=x[6]^cy; cy=x[6]&cy; o[7]=x[7]^cy; cy=x[7]&cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=x[15]^cy; cy=x[15]&cy; o[16]=~(x[16]^cy); cy=x[16]|cy; o[17]=~(x[17]^cy); cy=x[17]|cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=~(x[19]^cy); cy=x[19]|cy; o[20]=x[20]^cy; cy=x[20]&cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=~(x[23]^cy); cy=x[23]|cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=x[26]^cy; cy=x[26]&cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=~(x[29]^cy); cy=x[29]|cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_m_cmax(x):
 o[0]=x[0]; o[1]=x[1]; o[2]=~x[2]; cy=x[2]; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=~(x[8]^cy); cy=x[8]|cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=x[10]^cy; cy=x[10]&cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=x[16]^cy; cy=x[16]&cy; o[17]=~(x[17]^cy); cy=x[17]|cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=~(x[21]^cy); cy=x[21]|cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=~(x[27]^cy); cy=x[27]|cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=~(x[29]^cy); cy=x[29]|cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_mk2_m_x(x):
 o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=x[2]^bo; bo=x[2]|bo; o[3]=x[3]^bo; bo=x[3]|bo; o[4]=~(x[4]^bo); bo=x[4]&bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=x[6]^bo; bo=x[6]|bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=x[8]^bo; bo=x[8]|bo; o[9]=x[9]^bo; bo=x[9]|bo; o[10]=~(x[10]^bo); bo=x[10]&bo; o[11]=x[11]^bo; bo=x[11]|bo; o[12]=x[12]^bo; bo=x[12]|bo; o[13]=x[13]^bo; bo=x[13]|bo; o[14]=x[14]^bo; bo=x[14]|bo; o[15]=x[15]^bo; bo=x[15]|bo; o[16]=~(x[16]^bo); bo=x[16]&bo; o[17]=~(x[17]^bo); bo=x[17]&bo; o[18]=~(x[18]^bo); bo=x[18]&bo; o[19]=~(x[19]^bo); bo=x[19]&bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=~(x[21]^bo); bo=x[21]&bo; o[22]=x[22]^bo; bo=x[22]|bo; o[23]=x[23]^bo; bo=x[23]|bo; o[24]=x[24]^bo; bo=x[24]|bo; o[25]=~(x[25]^bo); bo=x[25]&bo; o[26]=x[26]^bo; bo=x[26]|bo; o[27]=~(x[27]^bo); bo=x[27]&bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=x[29]^bo; bo=x[29]|bo; o[30]=~(x[30]^bo); bo=x[30]&bo; o[31]=x[31]^bo;
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_g17_m_x(x):
 o[0]=~x[0]; o[1]=x[1]; bo=x[1]; o[2]=x[2]^bo; bo=x[2]|bo; o[3]=x[3]^bo; bo=x[3]|bo; o[4]=x[4]^bo; bo=x[4]|bo; o[5]=~(x[5]^bo); bo=x[5]&bo; o[6]=x[6]^bo; bo=x[6]|bo; o[7]=x[7]^bo; bo=x[7]|bo; o[8]=~(x[8]^bo); bo=x[8]&bo; o[9]=x[9]^bo; bo=x[9]|bo; o[10]=x[10]^bo; bo=x[10]|bo; o[11]=x[11]^bo; bo=x[11]|bo; o[12]=~(x[12]^bo); bo=x[12]&bo; o[13]=~(x[13]^bo); bo=x[13]&bo; o[14]=x[14]^bo; bo=x[14]|bo; o[15]=x[15]^bo; bo=x[15]|bo; o[16]=x[16]^bo; bo=x[16]|bo; o[17]=~(x[17]^bo); bo=x[17]&bo; o[18]=x[18]^bo; bo=x[18]|bo; o[19]=x[19]^bo; bo=x[19]|bo; o[20]=~(x[20]^bo); bo=x[20]&bo; o[21]=~(x[21]^bo); bo=x[21]&bo; o[22]=~(x[22]^bo); bo=x[22]&bo; o[23]=~(x[23]^bo); bo=x[23]&bo; o[24]=~(x[24]^bo); bo=x[24]&bo; o[25]=~(x[25]^bo); bo=x[25]&bo; o[26]=x[26]^bo; bo=x[26]|bo; o[27]=x[27]^bo; bo=x[27]|bo; o[28]=x[28]^bo; bo=x[28]|bo; o[29]=~(x[29]^bo); bo=x[29]&bo; o[30]=x[30]^bo; bo=x[30]|bo; o[31]=x[31]^bo;
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add32_e7base(x):
 o[0]=~x[0]; cy=x[0]; o[1]=~(x[1]^cy); cy=x[1]|cy; o[2]=x[2]^cy; cy=x[2]&cy; o[3]=x[3]^cy; cy=x[3]&cy; o[4]=~(x[4]^cy); cy=x[4]|cy; o[5]=~(x[5]^cy); cy=x[5]|cy; o[6]=~(x[6]^cy); cy=x[6]|cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=~(x[9]^cy); cy=x[9]|cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=x[12]^cy; cy=x[12]&cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=x[15]^cy; cy=x[15]&cy; o[16]=x[16]^cy; cy=x[16]&cy; o[17]=~(x[17]^cy); cy=x[17]|cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=~(x[24]^cy); cy=x[24]|cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=x[26]^cy; cy=x[26]&cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=x[31]^cy;
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add32_ce6base(x):
 o[0]=~x[0]; cy=x[0]; o[1]=x[1]^cy; cy=x[1]&cy; o[2]=x[2]^cy; cy=x[2]&cy; o[3]=~(x[3]^cy); cy=x[3]|cy; o[4]=x[4]^cy; cy=x[4]&cy; o[5]=x[5]^cy; cy=x[5]&cy; o[6]=x[6]^cy; cy=x[6]&cy; o[7]=~(x[7]^cy); cy=x[7]|cy; o[8]=x[8]^cy; cy=x[8]&cy; o[9]=x[9]^cy; cy=x[9]&cy; o[10]=~(x[10]^cy); cy=x[10]|cy; o[11]=x[11]^cy; cy=x[11]&cy; o[12]=~(x[12]^cy); cy=x[12]|cy; o[13]=~(x[13]^cy); cy=x[13]|cy; o[14]=~(x[14]^cy); cy=x[14]|cy; o[15]=~(x[15]^cy); cy=x[15]|cy; o[16]=x[16]^cy; cy=x[16]&cy; o[17]=x[17]^cy; cy=x[17]&cy; o[18]=x[18]^cy; cy=x[18]&cy; o[19]=x[19]^cy; cy=x[19]&cy; o[20]=~(x[20]^cy); cy=x[20]|cy; o[21]=x[21]^cy; cy=x[21]&cy; o[22]=~(x[22]^cy); cy=x[22]|cy; o[23]=x[23]^cy; cy=x[23]&cy; o[24]=x[24]^cy; cy=x[24]&cy; o[25]=~(x[25]^cy); cy=x[25]|cy; o[26]=~(x[26]^cy); cy=x[26]|cy; o[27]=x[27]^cy; cy=x[27]&cy; o[28]=~(x[28]^cy); cy=x[28]|cy; o[29]=x[29]^cy; cy=x[29]&cy; o[30]=~(x[30]^cy); cy=x[30]|cy; o[31]=~(x[31]^cy);
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub31_majA5A4_e6(a, a3):
 o[0]=~a[0]; bo=~a[0]; d=a[1]^a3[1]; o[1]=d^bo; bo=((~a[1])&a3[1])|((~d)&bo); o[2]=~(a[2]^bo); bo=(~a[2])|bo; o[3]=~(a[3]^bo); bo=(~a[3])|bo; d=a[4]^a3[4]; o[4]=d^bo; bo=((~a[4])&a3[4])|((~d)&bo); d=a[5]^a3[5]; o[5]=d^bo; bo=((~a[5])&a3[5])|((~d)&bo); o[6]=a[6]^bo; bo=(~a[6])&bo; d=a[7]^a3[7]; o[7]=d^bo; bo=((~a[7])&a3[7])|((~d)&bo); o[8]=a[8]^bo; bo=(~a[8])&bo; d=a[9]^a3[9]; o[9]=d^bo; bo=((~a[9])&a3[9])|((~d)&bo); d=a[10]^a3[10]; o[10]=d^bo; bo=((~a[10])&a3[10])|((~d)&bo); o[11]=a[11]^bo; bo=(~a[11])&bo; d=a[12]^a3[12]; o[12]=d^bo; bo=((~a[12])&a3[12])|((~d)&bo); o[13]=a[13]^bo; bo=(~a[13])&bo; d=a[14]^a3[14]; o[14]=d^bo; bo=((~a[14])&a3[14])|((~d)&bo); d=a[15]^a3[15]; o[15]=d^bo; bo=((~a[15])&a3[15])|((~d)&bo); d=a[16]^a3[16]; o[16]=d^bo; bo=((~a[16])&a3[16])|((~d)&bo); d=a[17]^a3[17]; o[17]=d^bo; bo=((~a[17])&a3[17])|((~d)&bo); o[18]=a[18]^bo; bo=(~a[18])&bo; o[19]=a[19]^bo; bo=(~a[19])&bo; o[20]=~(a[20]^bo); bo=(~a[20])|bo; o[21]=a[21]^bo; bo=(~a[21])&bo; d=a[22]^a3[22]; o[22]=d^bo; bo=((~a[22])&a3[22])|((~d)&bo); d=a[23]^a3[23]; o[23]=d^bo; bo=((~a[23])&a3[23])|((~d)&bo); o[24]=a[24]^bo; bo=(~a[24])&bo; d=a[25]^a3[25]; o[25]=d^bo; bo=((~a[25])&a3[25])|((~d)&bo); o[26]=~(a[26]^bo); bo=(~a[26])|bo; d=a[27]^a3[27]; o[27]=d^bo; bo=((~a[27])&a3[27])|((~d)&bo); o[28]=~(a[28]^bo); bo=(~a[28])|bo; o[29]=a[29]^bo; bo=(~a[29])&bo; o[30]=~(a[30]^bo); bo=(~a[30])|bo;
 return concat(0#1,o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
nb_minus1_2b(nb3) := concat(nb3[2] | (nb3[0] & nb3[1]), ~nb3[0]);
inc2_1bit(b2) := concat(b2[1] ^ b2[0], ~b2[0]);
neq2_1bit(a2, b2) := (a2[0] ^ b2[0]) | (a2[1] ^ b2[1]);
inc8_1bit(x8):
 z[0]=~x8[0]; c=x8[0]; for unrolled i in 1..6: { z[i]=x8[i]^c; c=x8[i]&c; } z[7]=x8[7]^c;
 return concat(z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
dec19_xor(x19):
 o[0] = 1#1; o[1] = ~x19[0]; for unrolled i in 2..18: o[i] = o[i-1] & (~x19[i-1]);
 return concat(o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
s0_61_u14(y, u14):
 for unrolled i in 0..28: if (i != 7 && i != 11 && i != 28) o[i] = y[(i+7)%32] ^ y[(i+18)%32] ^ y[i+3];
 o[7] = u14 ? (~(y[25] ^ y[10])) : (y[25] ^ y[10]); o[11] = u14 ? (~(y[29] ^ y[18])) : (y[29] ^ y[18]); o[28] = u14 ? (~(y[3] ^ y[31])) : (y[3] ^ y[31]);
 for unrolled i in 29..31: o[i] = y[(i+7)%32] ^ y[(i+18)%32];
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub32_f10_pre(c10, s0y):
 bo = (~c10[0]) & s0y[0]; w[0] = 0#1; sv_d[0] = 0#1; sv_bo[0] = 0#1;
 for unrolled i in 1..30:
  d = c10[i] ^ s0y[i]; sv_d[i] = d; sv_bo[i] = bo;
  if (i in [2,3,9,10,13,14,15,16,19,20,26,27,30]): w[i] = d ^ bo;
  else: w[i] = 0#1;
  bo = ((~c10[i]) & s0y[i]) | ((~d) & bo);
 w[31] = c10[31] ^ s0y[31] ^ bo;
 return (concat(w[31],w[30],w[29],w[28],w[27],w[26],w[25],w[24],w[23],w[22],w[21],w[20],w[19],w[18],w[17],w[16],w[15],w[14],w[13],w[12],w[11],w[10],w[9],w[8],w[7],w[6],w[5],w[4],w[3],w[2],w[1],w[0]), concat(sv_d[30..0]), concat(sv_bo[30..0]));
finish_w10_kap(c10_0, s0y_0, sv_d, sv_bo, w10_k, a2):
 w[0] = c10_0 ^ s0y_0;
 for unrolled i in 1..30: w[i] = (i in [2,3,9,10,13,14,15,16,19,20,26,27,30]) ? w10_k[i] : (sv_d[i] ^ sv_bo[i]);
 w[31] = w10_k[31];
 c = w[0] & a2[0]; k[0] = 0#1;
 for unrolled i in 1..30:
  d = w[i] ^ a2[i];
  if (i in [1,2,3,7,9,14,30]): k[i] = d ^ c;
  else: k[i] = 0#1;
  c = (w[i] & a2[i]) | (d & c);
 k[31] = w[31] ^ a2[31] ^ c;
 return concat(k[31],k[30],k[29],k[28],k[27],k[26],k[25],k[24],k[23],k[22],k[21],k[20],k[19],k[18],k[17],k[16],k[15],k[14],k[13],k[12],k[11],k[10],k[9],k[8],k[7],k[6],k[5],k[4],k[3],k[2],k[1],k[0]);
xor12_addr(a, b):
 for unrolled i in 0..11: o[i] = a[i] ^ b[i];
 return concat(o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
maj_A5A4_wire(a3) := concat(a3[31],1#1,0#1,1#1,a3[27],1#1,a3[25],0#1,a3[23],a3[22],0#1,1#1,0#1,0#1,a3[17],a3[16],a3[15],a3[14],0#1,a3[12],0#1,a3[10],a3[9],0#1,a3[7],0#1,a3[5],a3[4],1#1,1#1,a3[1],1#1);
ch_E8_wire(e7, e6) := concat(e7[31],e6[30],e6[29],e6[28],e7[27],e6[26],e6[25],e7[24],e7[23],e6[22],e6[21],e7[20],e6[19],e7[18],e6[17],e6[16],e6[15],e7[14],e7[13],e7[12],e7[11],e6[10],e6[9],e6[8],e7[7],e6[6],e6[5],e6[4],e6[3],e6[2],e6[1],e6[0]);
f8_ok(w) := ((s0(w + 0x40000000) - s0(w)) == 0x087ff000)
f8_ok_fast(w):
 q12 = w[19] ^ w[15]; q23 = w[9] ^ w[26]; q27 = w[2] ^ w[13]; t3_low = q12 & (~q23) & (~q27);
 b13 = w[20] ^ w[16] ^ w[31]; b24 = w[10] ^ w[27] ^ w[31]; b28 = w[3] ^ w[14] ^ w[31];
 return t3_low & ((~w[30]) | (b13 & (~b24) & (~b28)));
s12_dedup_ctrl_6b(n_seen6):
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
f10_ok(w) := ((s0(w + 0xc0000000) - s0(w)) == 0x087ff000);
f10_ok_fast(w):
 q12 = w[19] ^ w[15]; q23 = w[9] ^ w[26]; q27 = w[2] ^ w[13]; t3_low = (~q12) & q23 & q27;
 b13 = w[20] ^ w[16] ^ w[31]; b24 = w[10] ^ w[27] ^ w[31]; b28 = w[3] ^ w[14] ^ w[31];
 return t3_low & (w[30] | (b13 & (~b24) & (~b28)));
f11_tier_all8(w): d = s0(w + 0x0601dcd4) - s0(w);
 if (d==0x2000be60 || d==0xe000be60) return 1;
 if (d==0x2000bde0 || d==0xe000bde0 || d==0x20013e60 || d==0xe0013e60 || d==0x20013de0 || d==0xe0013de0) return 2;
 return 0;
kap_of(a3) := { e7 = a3 + e7_base; c6 = c_e6_base - maj(A5, A4, a3); return E10 - A6 - c6 - S1(E9) - ch(E9, E8, e7) - K39[10]; }
add4_co(a, b):
 o[0] = a[0] ^ b[0]; c = a[0] & b[0];
 for unrolled i in 1..3: { d = a[i] ^ b[i]; o[i] = d ^ c; c = (a[i] & b[i]) | (d & c); }
 return concat(c, o[3], o[2], o[1], o[0]);
add12(a, b):
 o[0] = a[0] ^ b[0]; c = a[0] & b[0];
 for unrolled i in 1..10: { d = a[i] ^ b[i]; o[i] = d ^ c; c = (a[i] & b[i]) | (d & c); }
 o[11] = a[11] ^ b[11] ^ c;
 return concat(o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7):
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

store256_checked(wa, val):
 in_b = (wa < 32768); safe_wa = select32(in_b, wa, 0); if (!in_b) goto end_window; one_word_store256(safe_wa, val);
sext256(bit1) := concat(bit1#256); // 0g static fixed-fanout bit-bus wiring (1 wire -> 256 wires; collision-gates-v2 fanout=0, zero Boolean gates)
add_aw_hi27_co(c, idx):
 o[0] = c[0] ^ idx[0]; cy = c[0] & idx[0];
 for unrolled b in 1..5: { d = c[b] ^ idx[b]; o[b] = d ^ cy; cy = (c[b] & idx[b]) | (d & cy); }
 for unrolled b in 6..8: { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
 o[9] = c[9] ^ cy; cy = c[9] & cy;
 for unrolled b in 10..14: { d = c[b] ^ idx[b - 4]; o[b] = d ^ cy; cy = (c[b] & idx[b - 4]) | (d & cy); }
 for unrolled b in 15..26: { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
 return (concat(o[26..0]), cy);
add27_co(a27, b27):
 o[0] = a27[0] ^ b27[0]; cy = a27[0] & b27[0];
 for unrolled i in 1..26: { d = a27[i] ^ b27[i]; o[i] = d ^ cy; cy = (a27[i] & b27[i]) | (d & cy); }
 return (concat(o[26..0]), cy);
add25_cin_co(a25, b25, cin):
 c = cin;
 for unrolled i in 0..24: { d = a25[i] ^ b25[i]; o[i] = d ^ c; c = (a25[i] & b25[i]) | (d & c); }
 return (concat(o[24..0]), c);
inc13(x):
 z[0] = ~x[0]; c = x[0]; for unrolled i in 1..11: { z[i] = x[i] ^ c; c = x[i] & c; } z[12] = x[12] ^ c; return concat(z[12..0]);
inc12(x):
 z[0] = ~x[0]; c = x[0]; for unrolled i in 1..10: { z[i] = x[i] ^ c; c = x[i] & c; } z[11] = x[11] ^ c; return concat(z[11..0]);
add27_no5_28(a27, b27):
 c = a27[0] & b27[0];
 for unrolled i in 1..25: { d = a27[i] ^ b27[i]; o[i] = (i == 23) ? 0#1 : (d ^ c); c = (a27[i] & b27[i]) | (d & c); }
 o[26] = a27[26] ^ b27[26] ^ c;
 return concat(o[26..1], 0#1);
ok0_1bit(r31a0, R0, S0_s):
 d = (r31a0 ^ S0_s[31]) | (R0[29] ^ S0_s[29]) | S0_s[27] | S0_s[23] | S0_s[12] | S0_s[9];
 for unrolled bi in [26,25,24,22,21,20,19,18,17,16,15,14,13,11,10,8,7,6,4,3]: d = d | (R0[bi] ^ S0_s[bi]);
 return (~d);
ok1_1bit(r31a1, R1, S1_s):
 d = (r31a1 ^ S1_s[31]) | S1_s[27] | S1_s[23] | S1_s[12] | S1_s[9];
 for unrolled bi in [29,28,26,25,24,22,21,20,19,18,17,16,15,14,13,11,10,8,7,6,4,3]: d = d | (R1[bi] ^ S1_s[bi]);
 return (~d);
add_aw_hi29(c, idx):
 o[0] = c[0] ^ idx[0]; cy = c[0] & idx[0];
 for unrolled b in 1..5: { d = c[b] ^ idx[b]; o[b] = d ^ cy; cy = (c[b] & idx[b]) | (d & cy); }
 for unrolled b in 6..8: { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
 o[9] = c[9] ^ cy; cy = c[9] & cy;
 for unrolled b in 10..14: { d = c[b] ^ idx[b - 4]; o[b] = d ^ cy; cy = (c[b] & idx[b - 4]) | (d & cy); }
 for unrolled b in 15..27: { o[b] = ~(c[b] ^ cy); cy = c[b] | cy; }
 o[28] = c[28] ^ cy;
 return concat(o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
decode4_onehot2(p2):
 return ((~p2[1])&(~p2[0]), (~p2[1])&p2[0], p2[1]&(~p2[0]), p2[1]&p2[0]);
mux4_onehot(x0, x1, x2, x3, d):
 return (x0&d[0]) | (x1&d[1]) | (x2&d[2]) | (x3&d[3]);
add32_skip_lo5(a, b):
 c = a[0] & b[0];
 for unrolled i in 1..4: c = (a[i] & b[i]) | ((a[i] | b[i]) & c);
 for unrolled i in 5..30: { d = a[i] ^ b[i]; o[i] = d ^ c; c = (a[i] & b[i]) | (d & c); }
 o[31] = a[31] ^ b[31] ^ c;
 return concat(o[31],o[30],o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5], 0#5);
sub29_bin(a29, b29, bin):
 bo = bin;
 for unrolled i in 0..27: { d = a29[i] ^ b29[i]; o[i] = d ^ bo; bo = ((~a29[i]) & b29[i]) | ((~d) & bo); }
 o[28] = a29[28] ^ b29[28] ^ bo; return concat(o[28..0]);
sub27_1bit(a27, b27):
 o[0] = a27[0] ^ b27[0]; bo = (~a27[0]) & b27[0];
 for unrolled i in 1..25: { d = a27[i] ^ b27[i]; o[i] = d ^ bo; bo = ((~a27[i]) & b27[i]) | ((~d) & bo); }
 o[26] = a27[26] ^ b27[26] ^ bo; return concat(o[26..0]);
add25_u7(a25, u7):
 o[0] = a25[0] ^ u7[0]; c = a25[0] & u7[0];
 for unrolled i in 1..6: { d = a25[i] ^ u7[i]; o[i] = d ^ c; c = (a25[i] & u7[i]) | (d & c); }
 for unrolled i in 7..23: { o[i] = a25[i] ^ c; c = a25[i] & c; }
 o[24] = a25[24] ^ c;
 return concat(o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
add25_u7_co(a25, u7):
 o[0] = a25[0] ^ u7[0]; c = a25[0] & u7[0];
 for unrolled i in 1..6: { d = a25[i] ^ u7[i]; o[i] = d ^ c; c = (a25[i] & u7[i]) | (d & c); }
 for unrolled i in 7..24: { o[i] = a25[i] ^ c; c = a25[i] & c; }
 return (concat(o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]), c);
add25_u7_split_s4_noc25(a25, u7):
 o[0] = a25[0] ^ u7[0]; c = a25[0] & u7[0];
 for unrolled i in 1..6: { d = a25[i] ^ u7[i]; o[i] = d ^ c; c = (a25[i] & u7[i]) | (d & c); }
 for unrolled i in 7..13: { o[i] = a25[i] ^ c; c = a25[i] & c; }
 for unrolled i in 14..18: { cy[i - 14] = c; c = a25[i] & c; }
 for unrolled i in 19..23: { o[i] = a25[i] ^ c; c = a25[i] & c; }
 o[24] = a25[24] ^ c;
 return (concat(o[13..0]), concat(o[24..19]), concat(cy[4..0]), c);
add25_u7_finish_s5(x14, x6, mid5, cy5):
 for unrolled i in 0..4: m[i] = mid5[i] ^ cy5[i];
 return concat(x6, m[4..0], x14);
add27_no5(a27, b27):
 c = a27[0] & b27[0];
 for unrolled i in 1..25: { d = a27[i] ^ b27[i]; o[i] = d ^ c; c = (a27[i] & b27[i]) | (d & c); }
 o[26] = a27[26] ^ b27[26] ^ c;
 return concat(o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1], 0#1);
sub30_1bit(a, b):
 o[0] = a[0] ^ b[0]; bo = (~a[0]) & b[0];
 for unrolled i in 1..28: { d = a[i] ^ b[i]; o[i] = d ^ bo; bo = ((~a[i]) & b[i]) | ((~d) & bo); }
 o[29] = a[29] ^ b[29] ^ bo;
 return concat(o[29],o[28],o[27],o[26],o[25],o[24],o[23],o[22],o[21],o[20],o[19],o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
unpack_coset_sched_cof7_t2(cs_w) := (cs_w[102..96], cs_w[63..32], cs_w[95..64]);
inc16(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..14: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[15] = x[15] ^ c;
 return concat(z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc23(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..21: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[22] = x[22] ^ c;
 return concat(z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc17(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..15: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[16] = x[16] ^ c;
 return concat(z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc24(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..22: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[23] = x[23] ^ c;
 return concat(z[23],z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc25(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..23: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[24] = x[24] ^ c;
 return concat(z[24],z[23],z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc16_hi3(x):
 return concat(inc16(x[18..3]), x[2..0]);
sub19_2f2bf(c2h):
 o[0] = ~c2h[0]; bo = ~c2h[0];
 for unrolled b in 1..5: { o[b] = ~(c2h[b] ^ bo); bo = (~c2h[b]) | bo; }
 o[6] = c2h[6] ^ bo; bo = (~c2h[6]) & bo;
 o[7] = ~(c2h[7] ^ bo); bo = (~c2h[7]) | bo;
 o[8] = c2h[8] ^ bo; bo = (~c2h[8]) & bo;
 o[9] = ~(c2h[9] ^ bo); bo = (~c2h[9]) | bo;
 o[10] = c2h[10] ^ bo; bo = (~c2h[10]) & bo;
 o[11] = c2h[11] ^ bo; bo = (~c2h[11]) & bo;
 for unrolled b in 12..15: { o[b] = ~(c2h[b] ^ bo); bo = (~c2h[b]) | bo; }
 o[16] = c2h[16] ^ bo; bo = (~c2h[16]) & bo;
 o[17] = ~(c2h[17] ^ bo); bo = (~c2h[17]) | bo;
 o[18] = c2h[18] ^ bo;
 return concat(o[18],o[17],o[16],o[15],o[14],o[13],o[12],o[11],o[10],o[9],o[8],o[7],o[6],o[5],o[4],o[3],o[2],o[1],o[0]);
sub_aw_hi29_bo15(c9, blk, limb, bit):
 o[0] = c9[0] ^ bit[0]; bo = (~c9[0]) & bit[0];
 for unrolled b in 1..4: { d = c9[b] ^ bit[b]; o[b] = d ^ bo; bo = ((~c9[b]) & bit[b]) | ((~d) & bo); }
 if (limb & 1): { o[5] = ~(c9[5] ^ bo); bo = (~c9[5]) | bo; } else: { o[5] = c9[5] ^ bo; bo = (~c9[5]) & bo; }
 for unrolled b in 6..8: { o[b] = ~(c9[b] ^ bo); bo = (~c9[b]) | bo; }
 o[9] = c9[9] ^ bo; bo = (~c9[9]) & bo;
 for unrolled b in 10..11: { if ((limb>>(b-9))&1): { o[b] = ~(c9[b] ^ bo); bo = (~c9[b]) | bo; } else: { o[b] = c9[b] ^ bo; bo = (~c9[b]) & bo; } }
 for unrolled b in 12..14: { if ((blk>>(b-12))&1): { o[b] = ~(c9[b] ^ bo); bo = (~c9[b]) | bo; } else: { o[b] = c9[b] ^ bo; bo = (~c9[b]) & bo; } }
 bo15 = bo;
 for unrolled b in 15..27: { o[b] = ~(c9[b] ^ bo); bo = (~c9[b]) | bo; }
 o[28] = c9[28] ^ bo; return (concat(o[28..0]), bo15);
decode8_onehot3(p3):
 t0 = (~p3[1]) & (~p3[0]); t1 = (~p3[1]) & p3[0]; t2 = p3[1] & (~p3[0]); t3 = p3[1] & p3[0];
 return ((~p3[2])&t0, (~p3[2])&t1, (~p3[2])&t2, (~p3[2])&t3, p3[2]&t0, p3[2]&t1, p3[2]&t2, p3[2]&t3);
bs8_onehot(byte8, d):
 return (byte8[0]&d[0])|(byte8[1]&d[1])|(byte8[2]&d[2])|(byte8[3]&d[3])|(byte8[4]&d[4])|(byte8[5]&d[5])|(byte8[6]&d[6])|(byte8[7]&d[7]);
lt_const23_393216(x):
 g = x[17];
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return ~g;
ge_c24_12590992(x): // 8 and1 + 11 or1 = 19g (C=12590992 #xc01f90, tz=4; vs ucomp24=93g)
 g = x[4];
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] & g;
 g = x[23] & g;
 return g;
ge_c23_6004412(x): // 14 and1 + 6 or1 = 20g (C=6004412 #x5b9ebc, tz=2; vs ucomp23=89g)
 g = x[2];
 g = x[3] & g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] & g;
 return g;
ge_c23_6388938(x): // 11 and1 + 10 or1 = 21g (C=6388938 #x617cca, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] & g;
 g = x[22] & g;
 return g;
ge_c25_25977437(x): // 11 and1 + 13 or1 = 24g (C=25977437 #x18c625d, tz=0; vs ucomp25=97g)
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] & g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 g = x[23] & g;
 g = x[24] & g;
 return g;
ge_c24_14221312(x): // 4 and1 + 3 or1 = 7g (C=14221312 #xd90000, tz=16; vs ucomp24=93g)
 g = x[16];
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] & g;
 g = x[23] & g;
 return g;
lt_const8_189(x):
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 return ~g;
lt_const8_2(x):
 g = x[1];
 g = x[2] | g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] | g;
 return ~g;
lt_const13_1fbd(x):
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
ge_c23_208269(x): // 9 and1 + 13 or1 = 22g (C=208269 #x32d8d, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_597615(x): // 11 and1 + 11 or1 = 22g (C=597615 #x91e6f, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] & g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_2495874(x): // 7 and1 + 14 or1 = 21g (C=2495874 #x261582, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] | g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] & g;
 g = x[22] | g;
 return g;
ge_c24_14612392(x): // 15 and1 + 5 or1 = 20g (C=14612392 #xdef7a8, tz=3; vs ucomp24=93g)
 g = x[3];
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] & g;
 g = x[23] & g;
 return g;
ge_c23_4139072(x): // 8 and1 + 8 or1 = 16g (C=4139072 #x3f2840, tz=6; vs ucomp23=89g)
 g = x[6];
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] & g;
 g = x[22] | g;
 return g;
ge_c23_1171754(x): // 8 and1 + 13 or1 = 21g (C=1171754 #x11e12a, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_860137(x): // 12 and1 + 10 or1 = 22g (C=860137 #xd1fe9, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] | g;
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_294678(x): // 10 and1 + 11 or1 = 21g (C=294678 #x47f16, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_138276(x): // 5 and1 + 15 or1 = 20g (C=138276 #x21c24, tz=2; vs ucomp23=89g)
 g = x[2];
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] & g;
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
ge_c23_360877(x): // 8 and1 + 14 or1 = 22g (C=360877 #x581ad, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_181398(x): // 7 and1 + 14 or1 = 21g (C=181398 #x2c496, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c17_91383(x): // 10 and1 + 6 or1 = 16g (C=91383 #x164f7, tz=0; vs ucomp17=65g)
 g = x[0];
 g = x[1] & g;
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] & g;
 return g;
ge_c23_246122(x): // 8 and1 + 13 or1 = 21g (C=246122 #x3c16a, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c16_48073(x): // 9 and1 + 6 or1 = 15g (C=48073 #xbbc9, tz=0; vs ucomp16=61g)
 g = x[0];
 g = x[1] | g;
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] & g;
 return g;
ge_c16_46822(x): // 9 and1 + 5 or1 = 14g (C=46822 #xb6e6, tz=1; vs ucomp16=61g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] & g;
 return g;
nz16_or1(m): r = m[0]; for unrolled i in 1..15: r = r | m[i]; return r;
nz32_or1(m): r = m[0]; for unrolled i in 1..31: r = r | m[i]; return r;
nz31_or1(m31): r = m31[0]; for unrolled i in 1..30: r = r | m31[i]; return r;
nz16_next_or1(m): r = m[1]; for unrolled i in 2..15: r = r | m[i]; return r;
nz25_or1(m): r = m[0]; for unrolled i in 1..24: r = r | m[i]; return r;
nz25_next_or1(m): r = m[1]; for unrolled i in 2..24: r = r | m[i]; return r;
nz64_or1(m): r = m[0]; for unrolled i in 1..63: r = r | m[i]; return r;
pop1_ctz32_1bit(m):
 p[0] = m[0]; for unrolled i in 1..30: p[i] = p[i - 1] | m[i];
 for unrolled i in 1..31: n[i] = m[i] & p[i - 1];
 nm = concat(n[31..1], 0#1);
 b4 = ~p[15]; b3 = (~p[23]) | ((~p[7]) & p[15]);
 b2 = (~p[27]) | ((~p[19]) & p[23]) | ((~p[11]) & p[15]) | ((~p[3]) & p[7]);
 b1 = (~p[29]) | ((~p[25]) & p[27]) | ((~p[21]) & p[23]) | ((~p[17]) & p[19]) | ((~p[13]) & p[15]) | ((~p[9]) & p[11]) | ((~p[5]) & p[7]) | ((~p[1]) & p[3]);
 b0 = (~p[30]); for unrolled j in [29,27,25,23,21,19,17,15,13,11,9,7,5,3,1]: b0 = b0 | (m[j] & (~p[j - 1]));
 return (concat(b4, b3, b2, b1, b0), nm);
pop1_ctz16_1bit(m):
 p0 = m[0];
 p1 = p0|m[1]; p2 = p1|m[2]; p3 = p2|m[3]; p4 = p3|m[4]; p5 = p4|m[5]; p6 = p5|m[6]; p7 = p6|m[7];
 p8 = p7|m[8]; p9 = p8|m[9]; p10 = p9|m[10]; p11 = p10|m[11]; p12 = p11|m[12]; p13 = p12|m[13]; p14 = p13|m[14];
 n1=m[1]&p0; n2=m[2]&p1; n3=m[3]&p2; n4=m[4]&p3; n5=m[5]&p4; n6=m[6]&p5; n7=m[7]&p6; n8=m[8]&p7;
 n9=m[9]&p8; n10=m[10]&p9; n11=m[11]&p10; n12=m[12]&p11; n13=m[13]&p12; n14=m[14]&p13; n15=m[15]&p14;
 nm = concat16(n15,n14,n13,n12,n11,n10,n9,n8,n7,n6,n5,n4,n3,n2,n1,0#1);
 b3 = ~p7; b2 = (~p11) | ((~p3) & p7); b1 = (~p13) | ((~p9) & p11) | ((~p5) & p7) | ((~p1) & p3);
 b0 = (~p14) | (m[13]&(~p12)) | (m[11]&(~p10)) | (m[9]&(~p8)) | (m[7]&(~p6)) | (m[5]&(~p4)) | (m[3]&(~p2)) | (m[1]&(~p0));
 return (concat4(b3, b2, b1, b0), nm);
pop1_lsb16_1bit(m):
 p0 = m[0];
 p1 = p0|m[1]; p2 = p1|m[2]; p3 = p2|m[3]; p4 = p3|m[4]; p5 = p4|m[5]; p6 = p5|m[6]; p7 = p6|m[7];
 p8 = p7|m[8]; p9 = p8|m[9]; p10 = p9|m[10]; p11 = p10|m[11]; p12 = p11|m[12]; p13 = p12|m[13]; p14 = p13|m[14];
 l0=m[0]; l1=m[1]&(~p0); l2=m[2]&(~p1); l3=m[3]&(~p2); l4=m[4]&(~p3); l5=m[5]&(~p4); l6=m[6]&(~p5); l7=m[7]&(~p6);
 l8=m[8]&(~p7); l9=m[9]&(~p8); l10=m[10]&(~p9); l11=m[11]&(~p10); l12=m[12]&(~p11); l13=m[13]&(~p12); l14=m[14]&(~p13); l15=m[15]&(~p14);
 n1=m[1]&p0; n2=m[2]&p1; n3=m[3]&p2; n4=m[4]&p3; n5=m[5]&p4; n6=m[6]&p5; n7=m[7]&p6; n8=m[8]&p7;
 n9=m[9]&p8; n10=m[10]&p9; n11=m[11]&p10; n12=m[12]&p11; n13=m[13]&p12; n14=m[14]&p13; n15=m[15]&p14;
 nm = concat16(n15,n14,n13,n12,n11,n10,n9,n8,n7,n6,n5,n4,n3,n2,n1,0#1);
 ls = concat16(l15,l14,l13,l12,l11,l10,l9,l8,l7,l6,l5,l4,l3,l2,l1,l0);
 b3 = ~p7; b2 = (~p11) | ((~p3) & p7); b1 = (~p13) | ((~p9) & p11) | ((~p5) & p7) | ((~p1) & p3);
 b0 = (~p14) | l13 | l11 | l9 | l7 | l5 | l3 | l1;
 return (concat4(b3, b2, b1, b0), ls, nm);
pop1_u4_25_1bit(m, row):
 p[0] = m[0]; for unrolled i in 1..23: p[i] = p[i-1] | m[i];
 lsb[0] = m[0]; nxt[0] = 0#1;
 for unrolled i in 1..24: { lsb[i] = m[i] & (~p[i-1]); nxt[i] = m[i] & p[i-1]; }
 for unrolled k in 0..3:
  acc = lsb[0] & row[6 + k];
  for unrolled s in 1..24: acc = acc | (lsb[s] & row[10 * s + 6 + k]);
  u4_b[k] = acc;
 nm = concat(nxt[24],nxt[23],nxt[22],nxt[21],nxt[20],nxt[19],nxt[18],nxt[17],nxt[16],nxt[15],nxt[14],nxt[13],nxt[12],nxt[11],nxt[10],nxt[9],nxt[8],nxt[7],nxt[6],nxt[5],nxt[4],nxt[3],nxt[2],nxt[1],nxt[0]);
 return (concat4(u4_b[3], u4_b[2], u4_b[1], u4_b[0]), nm);
bit_select256(w256, pos8):
 h128 = select128(pos8[7], hi128(w256), lo128(w256)); h64 = select64(pos8[6], hi64(h128), lo64(h128));
 h32 = select32 (pos8[5], hi32 (h64), lo32 (h64)); h16 = select16(pos8[4], hi16(h32), lo16(h32));
 h8 = select8 (pos8[3], hi8 (h16), lo8 (h16));
 q0 = select1(pos8[0], h8[1], h8[0]); q1 = select1(pos8[0], h8[3], h8[2]);
 q2 = select1(pos8[0], h8[5], h8[4]); q3 = select1(pos8[0], h8[7], h8[6]);
 p0 = select1(pos8[1], q1, q0); p1 = select1(pos8[1], q3, q2); return select1(pos8[2], p1, p0);
mux25_u4(row, slot):
 for unrolled k in 0..3:
  for unrolled i in 0..11: L1[i] = select1(slot[0], row[10*(2*i+1)+6+k], row[10*(2*i)+6+k]); L1_12 = row[10*24+6+k];
  for unrolled i in 0..5: L2[i] = select1(slot[1], L1[2*i+1], L1[2*i]); L2_6 = L1_12;
  for unrolled i in 0..2: L3[i] = select1(slot[2], L2[2*i+1], L2[2*i]); L3_3 = L2_6;
  L4_0 = select1(slot[3], L3[1], L3[0]); L4_1 = select1(slot[3], L3_3, L3[2]); u4_k = select1(slot[4], L4_1, L4_0);
 return concat4(u4_3, u4_2, u4_1, u4_0);
// Exact concrete enumerated prefilter loop domains (defined in block 0 above, restated with cardinalities):
//   B1_0 (|B1_0|=16), B1_2 (|B1_2|=37), B1_4 (|B1_4|=75), B1_5 (|B1_5|=99), B5_HI (|B5_HI|=96),
//   B2_6_M3 (|B2_6_M3|=31), B2_6_M2 (|B2_6_M2|=68), B2_4 = B1_4 (75), B2_2 = B1_2 (37), B2_0 = B1_0 (16).
// Exact worst-case primitives: 1w_lo = |B1_5|+|B1_4| = 99+75 = 174 select1, 2*4+(37+16)*4 = 220 and1, (37+16)*3 = 159 or1 (901g);
//   1w_hi = |B5_HI|+|B1_4| = 96+75 = 171 select1, 220 and1, 159 or1 (892g);
//   2w = |B2_4| = 75 select1, 2+|B2_6_M3|*3+|B2_6_M2|*2+220 = 2+93+136+220 = 451 and1, |B2_6_M3|*2+|B2_6_M2|*1+159 = 62+68+159 = 289 or1 (965g).
extract_16cosets_1w_lo_bm(bm1_0, bm2_0, pos7):
 if (pos7[6]): for unrolled i in 0..130: c[i] = bm1_0[64 + i] & bm2_0[64 + i];
 else:         for unrolled i in 0..130: c[i] = bm1_0[i] & bm2_0[i];
  for unrolled i in B1_5: cn[i] = select1(pos7[5], c[i + 32], c[i]); // |B1_5| = 99 select1
 c = cn;
  for unrolled i in B1_4: cn[i] = select1(pos7[4], c[i + 16], c[i]); // |B1_4| = 75 select1
 c = cn;
  d32 = decode4_onehot2(pos7[3..2]); for unrolled i in B1_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn; // 4 + 37*4 and1, 37*3 or1
  d10 = decode4_onehot2(pos7[1..0]); for unrolled i in B1_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;     // 4 + 16*4 and1, 16*3 or1
 return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_1w_hi_bm(bm1_0, bm2_0, pos6):
 for unrolled i in 0..127: c[i] = bm1_0[128 + i] & bm2_0[128 + i];
  for unrolled i in B5_HI: cn[i] = select1(pos6[5], c[i + 32], c[i]); // |B5_HI| = 96 select1
  for unrolled i in 96..98: cn[i] = c[i]; // explicit 0g wire passthrough for B1_4[80] reading c[96]
 c = cn;
  for unrolled i in B1_4: cn[i] = select1(pos6[4], c[i + 16], c[i]); c = cn; // |B1_4| = 75 select1
  d32 = decode4_onehot2(pos6[3..2]); for unrolled i in B1_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn; // 4 + 37*4 and1, 37*3 or1
  d10 = decode4_onehot2(pos6[1..0]); for unrolled i in B1_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;     // 4 + 16*4 and1, 16*3 or1
 return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_2w_bm(bm1_0, bm2_0, bm1_1, bm2_1, pos8):
 for unrolled i in 61..127: c[i] = bm1_0[128 + i] & bm2_0[128 + i];
 for unrolled i in 0..66: c[128 + i] = bm1_1[i] & bm2_1[i];
 d01 = ~pos8[6]; d10 = pos8[6] & (~pos8[5]); d11 = pos8[6] & pos8[5];
  for unrolled i in B2_6_M3: cn[i] = (c[i+32] & d01) | (c[i+64] & d10) | (c[i+96] & d11); // |B2_6_M3|=31 x (3 and1 + 2 or1)
  for unrolled i in B2_6_M2: cn[i] = (c[i+64] & d10) | (c[i+96] & d11);                   // |B2_6_M2|=68 x (2 and1 + 1 or1)
 c = cn;
  for unrolled i in B2_4: cn[i] = select1(pos8[4], c[i + 16], c[i]); // |B2_4| = 75 select1
 c = cn;
  d32 = decode4_onehot2(pos8[3..2]); for unrolled i in B2_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn; // 4 + 37*4 and1, 37*3 or1
  d10 = decode4_onehot2(pos8[1..0]); for unrolled i in B2_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;     // 4 + 16*4 and1, 16*3 or1
 return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_2w(w1_0, w1_1, pos8):
 for unrolled i in 61..127: c[i] = w1_0[128 + i];
 for unrolled i in 0..66:   c[128 + i] = w1_1[i];
 d01 = ~pos8[6]; d10 = pos8[6] & (~pos8[5]); d11 = pos8[6] & pos8[5];
  for unrolled i in B2_6_M3: cn[i] = (c[i+32] & d01) | (c[i+64] & d10) | (c[i+96] & d11);
  for unrolled i in B2_6_M2: cn[i] = (c[i+64] & d10) | (c[i+96] & d11);
 c = cn;
  for unrolled i in B2_4: cn[i] = select1(pos8[4], c[i + 16], c[i]);
 c = cn;
  d32 = decode4_onehot2(pos8[3..2]); for unrolled i in B2_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn;
  d10 = decode4_onehot2(pos8[1..0]); for unrolled i in B2_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;
 return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
pack_projA21(idx): return concat(0#1, 1#13, idx[10..6], 0#1, 1#3, idx[5..0], 1#3);
projB_21a_8b_from_24bit(b_idx):
 base = 0; for unrolled k in 0..23: base |= (((b_idx >> k) & 1) << B8_FREE_BITS[k]);
 return base | (((base>>29)&1)<<1) | ((((base>>19)&1)^1)<<2) | ((((base>>31)&1)^1)<<10);
pack_u4(u): return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3);
kap_to_t2_idx(kap):
 b1 = (kap >> 1) & 1;
 return (((kap>>30)&3)<<6)|(((kap>>14)&1)<<5)|(b1<<4)|(((kap>>9)&1)<<3)|(((kap>>7)&1)<<2)|(((kap>>3)&1)<<1)|(((kap>>2)&1)&(b1^1));
bit_select8(ub_b, pos3):
 q0 = select1(pos3[0], ub_b[1], ub_b[0]); q1 = select1(pos3[0], ub_b[3], ub_b[2]);
 q2 = select1(pos3[0], ub_b[5], ub_b[4]); q3 = select1(pos3[0], ub_b[7], ub_b[6]);
 p0 = select1(pos3[1], q1, q0); p1 = select1(pos3[1], q3, q2);
 return select1(pos3[2], p1, p0);
extract_y_u14_bs_u16(ub_s, ax_s, hl, qi, pos4, u14):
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
 y29_adj = u14 ? (~(y29 ^ y22)) : (y29 ^ y22);
 return concat32(y31,y30,y29_adj,y28,y27,y26,y25,y24,y23,y22,y21,y20,y19,y18,y17,y16,y15,y14,y13,y12,y11,y10,y9,y8,y7,y6,y5,y4,y3,y2,y1,y0);
rec_s0_s5_bp_slp(Y, u4):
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

s1_b6_8_w7(C9_star, C_e0):
 nb0 = NLANE_BIT[0]; nb1 = NLANE_BIT[1]; nb2 = NLANE_BIT[2];
 if (C9_star[6]):
  a0_0_6 = ~nb0; cin7_0 = nb0; a0_1_6 = nb0; cin7_1 = M256;
  if (C9_star[7]):
   a0_0_7 = ~(nb1 ^ cin7_0); cin8_0 = ~((~nb1) & (~cin7_0)); a0_1_7 = nb1; cin8_1 = M256;
   if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = nb2; cin9_1 = M256; }
   else: { a0_0_8 = nb2 ^ cin8_0; cin9_0 = nb2 & cin8_0; a0_1_8 = ~nb2; cin9_1 = nb2; }
  else:
   a0_0_7 = nb1 ^ cin7_0; cin8_0 = nb1 & cin7_0; a0_1_7 = ~nb1; cin8_1 = nb1;
   if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); }
   else: { a0_0_8 = nb2 ^ cin8_0; cin9_0 = nb2 & cin8_0; a0_1_8 = nb2 ^ cin8_1; cin9_1 = nb2 & cin8_1; }
 else:
  a0_0_6 = nb0; cin7_0 = 0; a0_1_6 = ~nb0; cin7_1 = nb0;
  if (C9_star[7]):
   a0_0_7 = ~nb1; cin8_0 = nb1; a0_1_7 = ~(nb1 ^ cin7_1); cin8_1 = ~((~nb1) & (~cin7_1));
   if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); }
   else: { a0_0_8 = nb2 ^ cin8_0; cin9_0 = nb2 & cin8_0; a0_1_8 = nb2 ^ cin8_1; cin9_1 = nb2 & cin8_1; }
  else:
   a0_0_7 = nb1; cin8_0 = 0; a0_1_7 = nb1 ^ cin7_1; cin8_1 = nb1 & cin7_1;
   if (C9_star[8]): { a0_0_8 = ~nb2; cin9_0 = nb2; a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); }
   else: { a0_0_8 = nb2; cin9_0 = 0; a0_1_8 = nb2 ^ cin8_1; cin9_1 = nb2 & cin8_1; }
 a0_a = ((a0_0_6, a0_0_7, a0_0_8), (a0_1_6, a0_1_7, a0_1_8));
 if (C_e0[6]):
  e_0_0 = ~a0_0_6; ce7_0 = a0_0_6; e_2_0 = ~a0_1_6; ce7_2 = a0_1_6;
  e_1_0 = a0_0_6; ce7_1 = M256; e_3_0 = a0_1_6; ce7_3 = M256;
  if (C_e0[7]):
   e_0_1 = ~(a0_0_7 ^ ce7_0); ce8_0 = ~((~a0_0_7) & (~ce7_0)); e_2_1 = ~(a0_1_7 ^ ce7_2); ce8_2 = ~((~a0_1_7) & (~ce7_2));
   e_1_1 = a0_0_7; ce8_1 = M256; e_3_1 = a0_1_7; ce8_3 = M256;
   if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = a0_0_8; ce9_1 = M256; e_3_2 = a0_1_8; ce9_3 = M256; }
   else: { e_0_2 = a0_0_8 ^ ce8_0; ce9_0 = a0_0_8 & ce8_0; e_2_2 = a0_1_8 ^ ce8_2; ce9_2 = a0_1_8 & ce8_2; e_1_2 = ~a0_0_8; ce9_1 = a0_0_8; e_3_2 = ~a0_1_8; ce9_3 = a0_1_8; }
  else:
   e_0_1 = a0_0_7 ^ ce7_0; ce8_0 = a0_0_7 & ce7_0; e_2_1 = a0_1_7 ^ ce7_2; ce8_2 = a0_1_7 & ce7_2;
   e_1_1 = ~a0_0_7; ce8_1 = a0_0_7; e_3_1 = ~a0_1_7; ce8_3 = a0_1_7;
   if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); }
   else: { e_0_2 = a0_0_8 ^ ce8_0; ce9_0 = a0_0_8 & ce8_0; e_2_2 = a0_1_8 ^ ce8_2; ce9_2 = a0_1_8 & ce8_2; e_1_2 = a0_0_8 ^ ce8_1; ce9_1 = a0_0_8 & ce8_1; e_3_2 = a0_1_8 ^ ce8_3; ce9_3 = a0_1_8 & ce8_3; }
 else:
  e_0_0 = a0_0_6; ce7_0 = 0; e_2_0 = a0_1_6; ce7_2 = 0;
  e_1_0 = ~a0_0_6; ce7_1 = a0_0_6; e_3_0 = ~a0_1_6; ce7_3 = a0_1_6;
  if (C_e0[7]):
   e_0_1 = ~a0_0_7; ce8_0 = a0_0_7; e_2_1 = ~a0_1_7; ce8_2 = a0_1_7;
   e_1_1 = ~(a0_0_7 ^ ce7_1); ce8_1 = ~((~a0_0_7) & (~ce7_1)); e_3_1 = ~(a0_1_7 ^ ce7_3); ce8_3 = ~((~a0_1_7) & (~ce7_3));
   if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); }
   else: { e_0_2 = a0_0_8 ^ ce8_0; ce9_0 = a0_0_8 & ce8_0; e_2_2 = a0_1_8 ^ ce8_2; ce9_2 = a0_1_8 & ce8_2; e_1_2 = a0_0_8 ^ ce8_1; ce9_1 = a0_0_8 & ce8_1; e_3_2 = a0_1_8 ^ ce8_3; ce9_3 = a0_1_8 & ce8_3; }
  else:
   e_0_1 = a0_0_7; ce8_0 = 0; e_2_1 = a0_1_7; ce8_2 = 0;
   e_1_1 = a0_0_7 ^ ce7_1; ce8_1 = a0_0_7 & ce7_1; e_3_1 = a0_1_7 ^ ce7_3; ce8_3 = a0_1_7 & ce7_3;
   if (C_e0[8]): { e_0_2 = ~a0_0_8; ce9_0 = a0_0_8; e_2_2 = ~a0_1_8; ce9_2 = a0_1_8; e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); }
   else: { e_0_2 = a0_0_8; ce9_0 = 0; e_2_2 = a0_1_8; ce9_2 = 0; e_1_2 = a0_0_8 ^ ce8_1; ce9_1 = a0_0_8 & ce8_1; e_3_2 = a0_1_8 ^ ce8_3; ce9_3 = a0_1_8 & ce8_3; }
 ca_e = ((e_0_0, e_0_1, e_0_2), (e_1_0, e_1_1, e_1_2), (e_2_0, e_2_1, e_2_2), (e_3_0, e_3_1, e_3_2));
 return (a0_0_6, a0_1_6, cin9_0, cin9_1, ca_e, (ce9_0, ce9_1, ce9_2, ce9_3));

s1_tree25(sp, tp):
 if (sp[2] | (sp[1] & sp[0])):
  if (sp[2]):
   if (tp[2]): return (4,4);
   elif (tp[1]): { if (tp[0]): return (4,3); else: return (4,2); }
   else: { if (tp[0]): return (4,1); else: return (4,0); }
  else:
   if (tp[2]): return (3,4);
   elif (tp[1]): { if (tp[0]): return (3,3); else: return (3,2); }
   else: { if (tp[0]): return (3,1); else: return (3,0); }
 elif (sp[1] | tp[2]):
  if (tp[2] | (tp[1] & tp[0])):
   if (sp[1]): { if (tp[0]): return (2,3); else: return (2,4); }
   else: { if (sp[0]): return (1,4); else: return (0,4); }
  elif (tp[1]): return (2,2);
  else: { if (tp[0]): return (2,1); else: return (2,0); }
 elif (sp[0]):
  if (tp[1]): { if (tp[0]): return (1,3); else: return (1,2); } else: { if (tp[0]): return (1,1); else: return (1,0); }
 else:
  if (tp[1]): { if (tp[0]): return (0,3); else: return (0,2); } else: { if (tp[0]): return (0,1); else: return (0,0); }
s1_emit_4blks_par(p, sp, tp, e0_b0, P1_p, P2_arr, P3_t, E4_t):
 (s_l, t_l) = s1_tree25(sp, tp);
 for unrolled hb in 0..3:
  blk = (hb << 1) | p; (cidx, a45_1, ae) = LEAF_META[p][s_l][t_l][hb];
    bmasks_p[hb] = ~(e0_b0[cidx] | P1_p[cidx] | P2_arr[blk & 3][cidx] | P3_t[a45_1][cidx] | E4_t[ae][cidx]);
 return bmasks_p[0..3];
ha2_cin(x2, cin):
 o0 = x2[0] ^ cin; c1 = x2[0] & cin; return concat(x2[1] & c1, x2[1] ^ c1, o0);
tuple4_sel(g, tb, pos, neg):
 return ((g[0] ^ tb) ? neg : pos, (g[1] ^ tb) ? neg : pos, (g[2] ^ tb) ? neg : pos, (g[3] ^ tb) ? neg : pos);
s1_tail_stage_abc(e0_b0, P1_even, P1_odd, P2_arr, P3_c3, ca_ls4, ca_s1e3, c3_b2, c9_45, ce0_45, ca3_par, cy_e3_par, T3_par, sc3_par, t4_base, c0x1_4, c4x5_4):
  for unrolled cidx in 0..3: nP3_c3[cidx] = ~P3_c3[cidx];
  for unrolled p in 0..1: if (sc3_par[p]): P3_tab[p] = (nP3_c3, P3_c3); else: P3_tab[p] = (P3_c3, nP3_c3);
 for unrolled p in 0..1:
  if (T3_par[p]): for unrolled cidx in 0..3: { E4_pos[p][cidx] = ca_ls4[cidx] ^ (ca_s1e3[cidx] & c3_b2[cidx]); E4_neg[p][cidx] = ~E4_pos[p][cidx]; }
  else: for unrolled cidx in 0..3: { E4_pos[p][cidx] = ca_ls4[cidx] ^ (~((~ca_s1e3[cidx]) & (~c3_b2[cidx]))); E4_neg[p][cidx] = ~E4_pos[p][cidx]; }
 g = (0, c4x5_4, ~c0x1_4, ~(c0x1_4 ^ c4x5_4));
 for unrolled p in 0..1: if (t4_base[p]): E4_tab[p] = tuple4_sel(g, 1, E4_pos[p], E4_neg[p]); else: E4_tab[p] = tuple4_sel(g, 0, E4_pos[p], E4_neg[p]);
 for unrolled p in 0..1:
  s_p = ha2_cin(c9_45, ca3_par[p]); t_p = ha2_cin(ce0_45, cy_e3_par[p]);
    bm_p = s1_emit_4blks_par(p, s_p, t_p, e0_b0, (p ? P1_odd : P1_even), P2_arr, P3_tab[p], E4_tab[p]);
  for unrolled hb in 0..3: bmasks[(hb << 1) | p] = bm_p[hb];
 return bmasks[0..7];
s1_t3_parity(t_cx3, ab3, cy3, maj3, bo_m3, che3, bo_c3):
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
   if (!C9_star[14]): { a0_c1 = NLANE_BIT[4]; cin15_c = 0; }
   else: { a0_c1 = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; }
  else:
   a0_c0 = ~NLANE_BIT[3];
   if (!C9_star[14]): { a0_c1 = L4X3; cin15_c = L4A3; }
   else: { a0_c1 = ~L4X3; cin15_c = L4O3; }
 else:
  if (!C9_star[13]):
   a0_c0 = ~NLANE_BIT[3];
   if (!C9_star[14]): { a0_c1 = L4X3; cin15_c = L4A3; }
   else: { a0_c1 = ~L4X3; cin15_c = L4O3; }
  else:
   a0_c0 = NLANE_BIT[3];
   if (!C9_star[14]): { a0_c1 = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; }
   else: { a0_c1 = NLANE_BIT[4]; cin15_c = M256; }
 gcin = cin15_c;
 if (C9_star[15]): { a0_c2 = ~(NLANE_BIT[5] ^ gcin); gcin = ~((~NLANE_BIT[5]) & (~gcin)); }
 else: { a0_c2 = NLANE_BIT[5] ^ gcin; gcin = NLANE_BIT[5] & gcin; }
 if (C9_star[16]): { a0_c3 = ~(NLANE_BIT[6] ^ gcin); gcin = ~((~NLANE_BIT[6]) & (~gcin)); }
 else: { a0_c3 = NLANE_BIT[6] ^ gcin; gcin = NLANE_BIT[6] & gcin; }
 a0_c4 = NLANE_BIT[7] ^ gcin ^ sext256(C9_star[17]);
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
    else: for unrolled cidx in 0..3: ce13[cidx] = k2[cidx];
 if (C_e0[13]): for unrolled cidx in 0..3: { e6_15[cidx][7] = ~(a0_c0 ^ ce13[cidx]); ce14[cidx] = ~((~a0_c0) & (~ce13[cidx])); }
 else: for unrolled cidx in 0..3: { e6_15[cidx][7] = a0_c0 ^ ce13[cidx]; ce14[cidx] = a0_c0 & ce13[cidx]; }
 if (C_e0[14]): for unrolled cidx in 0..3: { e6_15[cidx][8] = ~(a0_c1 ^ ce14[cidx]); ce15[cidx] = ~((~a0_c1) & (~ce14[cidx])); }
 else: for unrolled cidx in 0..3: { e6_15[cidx][8] = a0_c1 ^ ce14[cidx]; ce15[cidx] = a0_c1 & ce14[cidx]; }
 for unrolled j in 0..3:
  if (hi5[j]): for unrolled cidx in 0..3: ca_s1e[cidx][j] = ~(e6_15[cidx][j] ^ e6_15[cidx][j+5]);
  else: for unrolled cidx in 0..3: ca_s1e[cidx][j] = e6_15[cidx][j] ^ e6_15[cidx][j+5];
 for unrolled cidx in 0..3: ce_e4_15[cidx] = e6_15[cidx][4] ^ ce15[cidx];
 if (C_e0[15]): for unrolled cidx in 0..3: ca_ls4[cidx] = ~(a0_6_17_2[cidx>>1] ^ ce_e4_15[cidx]);
 else: for unrolled cidx in 0..3: ca_ls4[cidx] = a0_6_17_2[cidx>>1] ^ ce_e4_15[cidx];
 for unrolled cidx in 0..3: for unrolled b in 0..3: P[cidx][b] = a0_c[b] ^ ca_s1e[cidx][b];
 (cy_ta3, bo_m3, bo_c3) = T_carries;
 if (T_lo3[0]): for unrolled cidx in 0..3: c1_b0[cidx] = 0;
 else: for unrolled cidx in 0..3: c1_b0[cidx] = ca_s1e[cidx][0];
 sc0_t0 = a0_lo3[2] ^ C9_star[22] ^ T_lo3[0];
 if (sc0_t0): for unrolled cidx in 0..3: e0_b0[cidx] = ~P[cidx][0];
 else: for unrolled cidx in 0..3: e0_b0[cidx] = P[cidx][0];
 if (T_lo3[1]): for unrolled cidx in 0..3: c2_b1[cidx] = ca_s1e[cidx][1] & c1_b0[cidx];
 else: for unrolled cidx in 0..3: c2_b1[cidx] = ~((~ca_s1e[cidx][1]) & (~c1_b0[cidx]));
  for unrolled cidx in 0..3: { P1_c1[cidx] = P[cidx][1] ^ c1_b0[cidx]; nP1_c1[cidx] = ~P1_c1[cidx]; }
 a0_b3_odd = c9_lo6[3] ^ carry3_a0; a0_b3_even = ~a0_b3_odd; fl1 = a0_b3_odd ^ C9_star[23] ^ T_lo3[1];
  if (fl1): for unrolled cidx in 0..3: { P1_even[cidx] = P1_c1[cidx]; P1_odd[cidx] = nP1_c1[cidx]; }
  else: for unrolled cidx in 0..3: { P1_even[cidx] = nP1_c1[cidx]; P1_odd[cidx] = P1_c1[cidx]; }
 if (T_lo3[2]): for unrolled cidx in 0..3: c3_b2[cidx] = ca_s1e[cidx][2] & c2_b1[cidx];
 else: for unrolled cidx in 0..3: c3_b2[cidx] = ~((~ca_s1e[cidx][2]) & (~c2_b1[cidx]));
  for unrolled cidx in 0..3: { P2_c2[cidx] = P[cidx][2] ^ c2_b1[cidx]; nP2_c2[cidx] = ~P2_c2[cidx]; P3_c3[cidx] = P[cidx][3] ^ c3_b2[cidx]; }
 ca3_odd = c9_lo6[3] & carry3_a0; ca3_even = c9_lo6[3] | carry3_a0; ca3_par = (ca3_even, ca3_odd);
 c24_t2 = C9_star[24] ^ T_lo3[2] ^ c9_lo6[4]; fl2_04 = ~(c24_t2 ^ ca3_even); fl2_15 = ~(c24_t2 ^ ca3_odd);
  if (fl2_04): for unrolled cidx in 0..3: { P2_04[cidx] = nP2_c2[cidx]; P2_26[cidx] = P2_c2[cidx]; }
  else: for unrolled cidx in 0..3: { P2_04[cidx] = P2_c2[cidx]; P2_26[cidx] = nP2_c2[cidx]; }
  if (fl2_15): for unrolled cidx in 0..3: { P2_15[cidx] = nP2_c2[cidx]; P2_37[cidx] = P2_c2[cidx]; }
  else: for unrolled cidx in 0..3: { P2_15[cidx] = P2_c2[cidx]; P2_37[cidx] = nP2_c2[cidx]; }
  P2_arr = (P2_04, P2_15, P2_26, P2_37);
 d_e3_odd = a0_b3_odd ^ ce0_lo6[3]; e0_b3_odd = d_e3_odd ^ ce3; e0_b3_even = ~e0_b3_odd;
 cy_e3_even = ((~a0_b3_odd) & ce0_lo6[3]) | ((~d_e3_odd) & ce3); cy_e3_odd = (a0_b3_odd & ce0_lo6[3]) | (d_e3_odd & ce3);
 cy_e3_par = (cy_e3_even, cy_e3_odd); a0_b3_par = (a0_b3_even, a0_b3_odd); e0_b3_par = (e0_b3_even, e0_b3_odd);
 for unrolled p in 0..1:
  maj3_p = c0a1[3] ^ (a0_b3_par[p] & c0x1[3]); che3_p = cv5[3] ^ (e0_b3_par[p] & c4x5[3]);
  (T3_par[p], cy4_par[p], bm4_par[p], bc4_par[p]) = s1_t3_parity(T_cx_hi2[0], a0_b3_par[p], cy_ta3, maj3_p, bo_m3, che3_p, bo_c3);
  t4_par[p] = T_cx_hi2[1] ^ cy4_par[p] ^ bm4_par[p] ^ bc4_par[p]; sc3_par[p] = C9_star[25] ^ T3_par[p];
 c26_m = C9_star[26] ^ hi5[4]; c0a1_cv5_4 = c0a1[4] ^ cv5[4] ^ c26_m; t4_base = (c0a1_cv5_4 ^ t4_par[0], c0a1_cv5_4 ^ t4_par[1]);
 for unrolled cidx in 0..3: ca_s1e3[cidx] = ca_s1e[cidx][3];
  return s1_tail_stage_abc(e0_b0, P1_even, P1_odd, P2_arr, P3_c3, ca_ls4, ca_s1e3, c3_b2, c9_lo6[5..4], ce0_lo6[5..4], ca3_par, cy_e3_par, T3_par, sc3_par, t4_base, c0x1[4], c4x5[4]);

s1_lockstep_8blks_slow(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx_hi2, a0_lo3, carry3_a0, ce3, T_lo3, T_carries):
 (ca_a6_0, ca_a6_1, ca_cin9_0, ca_cin9_1, ca_e, ca_ce9) = s1_b6_8_w7(C9_star, C_e0);
 ca_a6 = (ca_a6_0, ca_a6_1); ca_cin9 = (ca_cin9_0, ca_cin9_1);
 n_a0 = p9_11 ? 2 : 1;
 for ci0 = 0 .. n_a0 - 1:
  if (!p9_11):
   if (!C9_star[12]):
    if (!C9_star[13]): { a0_hi[0][0] = NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? ~NLANE_BIT[4] : NLANE_BIT[4]; gcin = C9_star[14] ? NLANE_BIT[4] : 0; }
    else: { a0_hi[0][0] = ~NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? ~L4X3 : L4X3; gcin = C9_star[14] ? L4O3 : L4A3; }
      else:
    if (!C9_star[13]): { a0_hi[0][0] = ~NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? ~L4X3 : L4X3; gcin = C9_star[14] ? L4O3 : L4A3; }
    else: { a0_hi[0][0] = NLANE_BIT[3]; a0_hi[0][1] = C9_star[14] ? NLANE_BIT[4] : ~NLANE_BIT[4]; gcin = C9_star[14] ? M256 : NLANE_BIT[4]; }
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
   else: { if (b<15) e6_15[cidx][b-6]=ab^ce; ce=ab&ce; }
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
 else: for unrolled cidx in 0..3: c1_b0[cidx] = ca_s1e[cidx][0];
 c22_m = (~p18_21) & C9_star[22]; c23_m = (~p18_21) & C9_star[23]; c24_m = (~p18_21) & C9_star[24]; c25_m = (~p18_21) & C9_star[25]; c26_m = C9_star[26] ^ hi5[4];
 sc0_v_t0 = a0_lo3[2] ^ c22_m ^ T_lo3[0];
 if (sc0_v_t0): for unrolled cidx in 0..3: e0_b0[cidx] = ~P_sl[cidx][0];
 else: for unrolled cidx in 0..3: e0_b0[cidx] = P_sl[cidx][0];
 if (T_lo3[1]): for unrolled cidx in 0..3: c2_b1[cidx] = ca_s1e[cidx][1] & c1_b0[cidx];
 else: for unrolled cidx in 0..3: c2_b1[cidx] = ~((~ca_s1e[cidx][1]) & (~c1_b0[cidx]));
  for unrolled cidx in 0..3: { P1_c1[cidx] = P_sl[cidx][1] ^ c1_b0[cidx]; nP1_c1[cidx] = ~P1_c1[cidx]; }
 a0_b3_odd = c9_lo6[3] ^ carry3_a0; a0_b3_even = ~a0_b3_odd; fl1 = a0_b3_odd ^ c23_m ^ T_lo3[1];
  if (fl1): for unrolled cidx in 0..3: { P1_even[cidx] = P1_c1[cidx]; P1_odd[cidx] = nP1_c1[cidx]; }
  else: for unrolled cidx in 0..3: { P1_even[cidx] = nP1_c1[cidx]; P1_odd[cidx] = P1_c1[cidx]; }
 if (T_lo3[2]): for unrolled cidx in 0..3: c3_b2[cidx] = ca_s1e[cidx][2] & c2_b1[cidx];
 else: for unrolled cidx in 0..3: c3_b2[cidx] = ~((~ca_s1e[cidx][2]) & (~c2_b1[cidx]));
  for unrolled cidx in 0..3: { P2_c2[cidx] = P_sl[cidx][2] ^ c2_b1[cidx]; nP2_c2[cidx] = ~P2_c2[cidx]; P3_c3[cidx] = P_sl[cidx][3] ^ c3_b2[cidx]; }
 ca3_odd = c9_lo6[3] & carry3_a0; ca3_even = c9_lo6[3] | carry3_a0; ca3_par = (ca3_even, ca3_odd);
 c24_t2 = c24_m ^ T_lo3[2] ^ c9_lo6[4]; fl2_04 = ~(c24_t2 ^ ca3_even); fl2_15 = ~(c24_t2 ^ ca3_odd);
  if (fl2_04): for unrolled cidx in 0..3: { P2_04[cidx] = nP2_c2[cidx]; P2_26[cidx] = P2_c2[cidx]; }
  else: for unrolled cidx in 0..3: { P2_04[cidx] = P2_c2[cidx]; P2_26[cidx] = nP2_c2[cidx]; }
  if (fl2_15): for unrolled cidx in 0..3: { P2_15[cidx] = nP2_c2[cidx]; P2_37[cidx] = P2_c2[cidx]; }
  else: for unrolled cidx in 0..3: { P2_15[cidx] = P2_c2[cidx]; P2_37[cidx] = nP2_c2[cidx]; }
  P2_arr = (P2_04, P2_15, P2_26, P2_37);
 d_e3_odd = a0_b3_odd ^ ce0_lo6[3]; e0_b3_odd = d_e3_odd ^ ce3; e0_b3_even = ~e0_b3_odd;
 cy_e3_even = ((~a0_b3_odd) & ce0_lo6[3]) | ((~d_e3_odd) & ce3); cy_e3_odd = (a0_b3_odd & ce0_lo6[3]) | (d_e3_odd & ce3);
 cy_e3_par = (cy_e3_even, cy_e3_odd); a0_b3_par = (a0_b3_even, a0_b3_odd); e0_b3_par = (e0_b3_even, e0_b3_odd);
 for unrolled p in 0..1:
  maj3_p = c0a1[3] ^ (a0_b3_par[p] & c0x1[3]); che3_p = cv5[3] ^ (e0_b3_par[p] & c4x5[3]);
  (T3_par[p], cy4_par[p], bm4_par[p], bc4_par[p]) = s1_t3_parity(T_cx_hi2[0], a0_b3_par[p], cy_ta3, maj3_p, bo_m3, che3_p, bo_c3);
  t4_par[p] = T_cx_hi2[1] ^ cy4_par[p] ^ bm4_par[p] ^ bc4_par[p]; sc3_par[p] = c25_m ^ T3_par[p];
 c0a1_cv5_4 = c0a1[4] ^ cv5[4] ^ c26_m; t4_base = (c0a1_cv5_4 ^ t4_par[0], c0a1_cv5_4 ^ t4_par[1]);
 for unrolled cidx in 0..3: ca_s1e3[cidx] = ca_s1e[cidx][3];
  return s1_tail_stage_abc(e0_b0, P1_even, P1_odd, P2_arr, P3_c3, pre_ls4, ca_s1e3, c3_b2, c9_lo6[5..4], ce0_lo6[5..4], ca3_par, cy_e3_par, T3_par, sc3_par, t4_base, c0x1[4], c4x5[4]);

ha_sc_bit(sc_bit, x, c):
 if (sc_bit): return (~(x ^ c), ~((~x) & (~c)));
 return (x ^ c, x & c);

ha_sc_2streams(sc_bit, x0, x1, c0, c1):
 if (sc_bit): return (~(x0 ^ c0), ~(x1 ^ c1), ~((~x0) & (~c0)), ~((~x1) & (~c1)));
 return (x0 ^ c0, x1 ^ c1, x0 & c0, x1 & c1);

ha_sc_4streams(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3):
 xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
 if (sc_bit): for unrolled s in 0..3: { z[s] = ~(xs[s] ^ cs[s]); co[s] = ~((~xs[s]) & (~cs[s])); }
 else: for unrolled s in 0..3: { z[s] = xs[s] ^ cs[s]; co[s] = xs[s] & cs[s]; }
 return (z[0], z[1], z[2], z[3], co[0], co[1], co[2], co[3]);

carry_sc_4streams(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3):
 xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
 if (sc_bit): for unrolled s in 0..3: co[s] = ~((~xs[s]) & (~cs[s]));
 else: for unrolled s in 0..3: co[s] = xs[s] & cs[s];
 return (co[0], co[1], co[2], co[3]);

ha_sc_b15_f34(r15_bit, u15_0, u15_1, c15_0, c15_3):
 if (r15_bit):
  z15_0 = ~(u15_0 ^ c15_0); c16_0 = ~((~u15_0) & (~c15_0));
  z15_1 = u15_1; c16_1 = M256;
  z15_2 = u15_0; c16_2 = 0;
  z15_3 = u15_1 ^ c15_3; c16_3 = u15_1 & c15_3;
 else:
  z15_0 = u15_0 ^ c15_0; c16_0 = u15_0 & c15_0;
  z15_1 = ~u15_1; c16_1 = u15_1;
  z15_2 = ~u15_0; c16_2 = u15_0;
  z15_3 = ~(u15_1 ^ c15_3); c16_3 = ~((~u15_1) & (~c15_3));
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

carry_sc_4streams_k2(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3, k0, k1):
 xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
 if (sc_bit): { for unrolled s in 0..3: { co[s] = ~((~xs[s]) & (~cs[s])); } return (co[0], co[1], co[2], co[3], ~k0, ~k1); }
 for unrolled s in 0..3: co[s] = xs[s] & cs[s];
 return (co[0], co[1], co[2], co[3], k0, k1);

carry_sc_2streams_k2(sc_bit, x0, x1, c0, c1, k0, k1):
 if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)), ~k0, ~k1);
 return (x0 & c0, x1 & c1, k0, k1);

extract_k11_bucket_5b(w_kb, slot3):
 d = decode8_onehot3(slot3);
 for unrolled k in 0..4: b[k] = (w_kb[k]&d[0])|(w_kb[32+k]&d[1])|(w_kb[64+k]&d[2])|(w_kb[96+k]&d[3])|(w_kb[128+k]&d[4])|(w_kb[160+k]&d[5])|(w_kb[192+k]&d[6])|(w_kb[224+k]&d[7]);
 return concat(0#3, b[4], b[3], b[2], b[1], b[0]);

extract_csb_off_7b(w_off, slot2):
 d0 = (~slot2[1])&(~slot2[0]); d1 = (~slot2[1])&slot2[0]; d2 = slot2[1]&(~slot2[0]); d3 = slot2[1]&slot2[0];
 for unrolled k in 0..6: b[k] = (w_off[k]&d0)|(w_off[64+k]&d1)|(w_off[128+k]&d2)|(w_off[192+k]&d3);
 return concat(0#1, b[6], b[5], b[4], b[3], b[2], b[1], b[0]);

carry_sc_2streams_k(sc_bit, x0, x1, c0, c1, k_base):
 if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)), ~k_base);
 return (x0 & c0, x1 & c1, k_base);

carry_sc_4streams_k(sc_bit, x0, x1, x2, x3, c0, c1, c2, c3, k_base):
 xs = (x0, x1, x2, x3); cs = (c0, c1, c2, c3);
 if (sc_bit): { for unrolled s in 0..3: { co[s] = ~((~xs[s]) & (~cs[s])); } return (co[0], co[1], co[2], co[3], ~k_base); }
 for unrolled s in 0..3: co[s] = xs[s] & cs[s];
 return (co[0], co[1], co[2], co[3], k_base);

s8_s9_common_head_nb(K, blk_st, bk, C_w2, C_s10_p1):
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
 else: for unrolled bi in 0..K-1: { u_lo[bi][0]=a2[bi][0]; cu[bi]=0; }
 for unrolled b in 1 .. 10: for unrolled bi in 0..K-1: (u_lo[bi][b], cu[bi]) = ha_sc_bit(C_w2[b], a2[bi][b], cu[bi]);
 if (C_s10_p1[0]): for unrolled bi in 0..K-1: { z_lo[bi][0]=~s_lo[bi][0]; cz[bi]=s_lo[bi][0]; }
 else: for unrolled bi in 0..K-1: { z_lo[bi][0]=s_lo[bi][0]; cz[bi]=0; }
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

s8_s9_mid_eda_nb(K, r0_0, ch):
 if (r0_0[7]): { r0_0_b7=1; for unrolled bi in 0..K-1: { p18[bi]=~ch[bi].u18; c18[bi]=~ch[bi].pc18; c19[bi]=~((~c18[bi])&p18[bi]); } }
 else: { r0_0_b7=0; for unrolled bi in 0..K-1: { p18[bi]=ch[bi].u18; c18[bi]=ch[bi].pc18; c19[bi]=c18[bi]&p18[bi]; } }
 if (r0_0[8]): { r0_0_b8=1; for unrolled bi in 0..K-1: { p19[bi]=~ch[bi].u19; c20[bi]=~((~c19[bi])&p19[bi]); } }
 else: { r0_0_b8=0; for unrolled bi in 0..K-1: { p19[bi]=ch[bi].u19; c20[bi]=c19[bi]&p19[bi]; } }
 if (r0_0[9]): { r0_0_b9=1; for unrolled bi in 0..K-1: { p20[bi]=~ch[bi].u20; c21[bi]=~((~c20[bi])&p20[bi]); } }
 else: { r0_0_b9=0; for unrolled bi in 0..K-1: { p20[bi]=ch[bi].u20; c21[bi]=c20[bi]&p20[bi]; } }
 if (r0_0[10]): { r0_0_b10=1; for unrolled bi in 0..K-1: { p21[bi]=~ch[bi].u21; c22_0[bi]=~((~c21[bi])&p21[bi]); } }
 else: { r0_0_b10=0; for unrolled bi in 0..K-1: { p21[bi]=ch[bi].u21; c22_0[bi]=c21[bi]&p21[bi]; } }
 for unrolled bi in 0 .. K - 1:
  z19_0=c19[bi]^p19[bi]; z20_0=c20[bi]^p20[bi]; z21_0=c21[bi]^p21[bi];
    P20=p18[bi]&p19[bi]; P21=P20&p20[bi]; P22=P21&p21[bi]; c22_1=c22_0[bi]^P22;
  uz19_0=ch[bi].u_lo[5]^z19_0; uz20_0=ch[bi].u_lo[6]^z20_0; uz21_0=ch[bi].u_lo[7]^z21_0;
    u15_0=ch[bi].t99^uz19_0; u15_1=u15_0^p18[bi]; u16_0=ch[bi].t82^uz20_0; u16_1=u16_0^P20; u17_0=ch[bi].t51^uz21_0; u17_1=u17_0^P21; z14_0=ch[bi].pz14^u17_0;
    m_eda[bi] = (c18[bi], ~c18[bi], z19_0, z20_0, z21_0, uz19_0, uz20_0, uz21_0, p18[bi], P20, P21, c22_0[bi], c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0);
 return (m_eda[0 .. K - 1], (r0_0_b7, r0_0_b8, r0_0_b9, r0_0_b10));

s7_r0_F13(r0_0, r0_1):
 b_0 = r0_0[4]; b_2 = b_0 ^ r0_0[5];
 return (r0_0, r0_1, ~b_2, b_0);

s7_r0_F24A_C1A(r0_0, r0_1, is_c1a):
 b_3c = r0_0[3]; b_0 = r0_0[4]; b_1 = r0_0[5]; b_2 = b_1 ^ b_0;
 dl_0 = concat(0#12, (~b_3c)&(~b_0)&(~b_1), (~b_3c)&(~b_0), ~b_3c, 0xf#4);
 dl_1 = concat(0#12, b_3c&b_0&b_1, b_3c&b_0, b_3c, 0xf#4);
 return (r0_0, r0_1, ~b_2, b_0, dl_0, dl_1);

s7_r0_F24B(r0_0, r0_1):
 b_0 = r0_0[4]; b_2 = b_0 ^ r0_0[5];
 return (r0_0, r0_1, ~b_2, b_0);

s7_r0_SLOW_C2(r0_0, r0_1, r0_7_10):
 dl_0 = concat(0#16, (~r0_0[0]) & (~r0_0[1]), ~r0_0[0], 1#1);
 return (r0_0, r0_1, dl_0);
carry_sc_2streams(sc_bit, x0, x1, c0, c1):
 if (sc_bit): return (~((~x0) & (~c0)), ~((~x1) & (~c1)));
 return (x0 & c0, x1 & c1);

mid_eda_34ops_s16(Rh, ch):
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

b11_u11_factored_sc(ch, c11_x_csb, csb_r, rx_same, v26, u22):
 Rc_x = rx_same ? c11_x_csb : (~c11_x_csb);
 t119 = (v26 ^ Rc_x) ^ ch.z8; k11_u18 = t119 ^ ch.u_lo[1];
 for unrolled s in 0..3: u11[s] = u22[s] ^ ch.t74;
 if (csb_r): for unrolled s in 0..3: c12[s] = ~((~(~Rc_x)) & (~u11[s]));
 else: for unrolled s in 0..3: c12[s] = Rc_x & u11[s];
 return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18, t119);

b11_u11_factored_vec(ch, csb_or_ncsb, c11_x_csb, is_odd_r11, v26, u22):
 if (is_odd_r11): { Rc_x = c11_x_csb; Rc_a = csb_or_ncsb & (~c11_x_csb); }
 else: { Rc_x = ~c11_x_csb; Rc_a = csb_or_ncsb & c11_x_csb; }
 t119 = (v26 ^ Rc_x) ^ ch.z8; k11_u18 = t119 ^ ch.u_lo[1];
 for unrolled s in 0..3: { u11[s] = u22[s] ^ ch.t74; c12[s] = Rc_a | (Rc_x & u11[s]); }
 return (u11[0], u11[1], u11[2], u11[3], c12[0], c12[1], c12[2], c12[3], k11_u18, t119);

s8_s9_finish_tail_bad8_s16(ch, r0_0, r15_0, r15_1, is_f12, triv_lo, is_c1a_vec, c18, c14, c15, R0_15, R1_15, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_iv, r13_iv, r12_v, r13_v, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119):
 u_lo = ch.u_lo; t74 = ch.t74; t85 = ch.t85; t96 = ch.t96; p_u25 = ch.p_u25; np25 = ch.np25; valid = ch.valid;
 k11_rb0 = k11_u18 ^ ch.p_s022; k25_b_in = u_lo[0] ^ p_u25; k26_b_in = t119 ^ t85; k37_pre = u_lo[2] ^ ch.z6;
 (cc23[0],cc23[1],cc23[2],cc23[3], k11_rb) = carry_sc_4streams_k(r0_0[11], u22[0],u22[1],u22[2],u22[3], cc[0],cc[1],cc[2],cc[3], k11_rb0);
 (cc24[0],cc24[1],cc24[2],cc24[3], k23, k37_p1) = carry_sc_4streams_k2(r0_0[12], u23[0],u23[1],u23[2],u23[3], cc23[0],cc23[1],cc23[2],cc23[3], u_lo[9], k37_pre);
 (cc25[0],cc25[1],cc25[2],cc25[3], k24) = carry_sc_4streams_k(r0_0[13], u24[0],u24[1],u24[2],u24[3], cc24[0],cc24[1],cc24[2],cc24[3], u_lo[10]);
 (cc26[0],cc26[1],cc26[2],cc26[3], k25_b) = carry_sc_4streams_k(r0_0[14], p_u25,np25,p_u25,np25, cc25[0],cc25[1],cc25[2],cc25[3], k25_b_in);
 (cc27[0],cc27[1],cc27[2],cc27[3], k26_b) = carry_sc_4streams_k(r0_0[15], u26[0],u26[1],u26[2],u26[3], cc26[0],cc26[1],cc26[2],cc26[3], k26_b_in);
 (cc28[0],cc28[1],cc28[2],cc28[3], k37_b) = carry_sc_4streams_k(r0_0[16], u27[0],u27[1],u27[2],u27[3], cc27[0],cc27[1],cc27[2],cc27[3], k37_p1);
 (cc29[0],cc29[1],cc29[2],cc29[3], k28_0) = carry_sc_4streams_k(r0_0[17], u28[0],u28[1],u28[2],u28[3], cc28[0],cc28[1],cc28[2],cc28[3], u_lo[3]);
 val2 = (valid & (~(cc[0] ^ k11_rb)), valid & (~(cc[1] ^ k11_rb)));
 k25_t74 = k25_b ^ t74; k25t74_2 = (k25_t74 ^ uz21_0, ~(k25_t74 ^ uz21_1)); k26_2_0 = k26_b ^ uz19_0; k26_2 = (k26_2_0, ~(k26_2_0 ^ p18));
 k24_k28 = k24 ^ k28_0; k48_2 = (k24_k28 ^ uz21_0, (~k24_k28) ^ uz21_1); t_u418 = t119 ^ ch.u4_u18;
 if (is_c1a_vec): { k29_b0 = r0_0[18] ? (~t_u418) : t_u418; k29_hi = (k29_b0 ^ R0_15, k29_b0 ^ R1_15); }
 elif (is_f12): { k29_0 = (r0_0[18] ^ r15_0) ? (~t_u418) : t_u418; k29_hi = (k29_0, k29_0); }
 else: { k29_hi = ((r0_0[18] ^ r15_0) ? (~t_u418) : t_u418, (r0_0[18] ^ r15_1) ? (~t_u418) : t_u418); }
 k37_2_0 = (k37_b ^ uz19_0) ^ uz20_0; k37_2 = (k37_2_0, (k37_2_0 ^ p18) ^ P20);
 for unrolled s in 0..3:
  u14 = s & 1; hi_eff = is_f12 ? 0 : (s >> 1); u22_24 = u22[s] ^ u24[s];
  bad = (c18t[s] ^ c18[s]) | (c14t[s] ^ c14[s]) | (cc24[s] ^ cc28[s] ^ u27[s] ^ k48_2[u14]) | (cc25[s] ^ u22_24 ^ k25t74_2[u14]) | (cc23[s] ^ cc27[s] ^ u22_24 ^ k37_2[u14]) | (cc26[s] ^ u23[s] ^ k26_2[u14]);
  tr = (s == triv_lo) | (s == (3 - triv_lo));
  bad = bad | (is_c1a_vec ? (cc29[s] ^ c15[s] ^ (u14 ? (~k29_hi[s>>1]) : k29_hi[s>>1])) : (tr ? (cc29[s] ^ k29_hi[hi_eff]) : (cc29[s] ^ c14[s] ^ (u14 ? (~k29_hi[hi_eff]) : k29_hi[hi_eff]))));
  hit[s] = (~bad) & val2[u14];
  q3_k = r12_iv ? (k23 ^ r12_v) : (r12_v ? (~k23) : k23); q4_k = r13_iv ? (k24 ^ r13_v) : (r13_v ? (~k24) : k24);
  ax[s] = (u15[s], u16[s], u23[s], u24[s], u26[s], u27[s], c12[s], c13[s], cc23[s], cc24[s], k23, k24, q3_k, q4_k);
  ub[s] = (u_lo[0..10], u11[s], u23[s]^t85, u24[s]^t96, sext256(u14), u15[s], u16[s], u17[s], ch.u18,ch.u19,ch.u20,ch.u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], k11_u18);
 return (hit[0], hit[1], hit[2], hit[3], ax[0], ax[1], ax[2], ax[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21):
  uz20_1=uz20_0^P20; uz21_1=uz21_0^P21;
 uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
 for unrolled s in 0..3: { u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96; }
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
  else: { r12_vec=csb; for unrolled s in 0..3: c13[s] = (csb&u12[s]) | (c12[s]&(csb^u12[s])); }
  r13_vec = sext256(r0_0[2]); (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
 else:
  if (csb_lt2 == 1): { cb=csb_idx&1; r12_vec=sext256(cb^1); r13_vec=sext256(cb); for unrolled s in 0..3: { c13[s] = cb?(u12[s]&c12[s]):(~((~u12[s])&(~c12[s]))); c14t[s] = cb?(~((~u13[s])&(~c13[s]))):(u13[s]&c13[s]); } }
  else: { r12_vec=ncsb; r13_vec=csb; for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(csb&u13[s])|(c13[s]&(csb^u13[s])); } }
 r12_iv = (~csb_lt2) & (kind >= 1); r13_iv = (~csb_lt2) & (kind == 2);
 r12_v = r12_iv ? r12_vec : ((kind==0) ? r0_0[1] : ((kind==1) ? (csb_idx&1) : ((csb_idx&1)^1)));
 r13_v = r13_iv ? r13_vec : ((kind<2) ? r0_0[2] : (csb_idx&1));
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4], r0_1[4], (r0_0[4]==r0_1[4]), ((r0_0[4]==r0_1[4])?0:1), 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, r12_iv, r13_iv, r12_v, r13_v, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);

s8_s9_eval_f12_s16(kind, is_vec, ch, m_eda, r0_0, r0_1, K_c11):
 csb_idx = ch.csb_idx; csb = is_vec ? one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])) : 0; ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26; v27_e=r0_0[5]?(~v27):v27; v28_e=r0_0[6]?(~v28):v28;
 u26=(v26_e, v26_e^c15[1], v26_e^c15[2], ~v26_e); u22_0=v26_e^uz19_0; u22_3=~(u22_0^p18); u22=(u22_0, (~u22_3)^c15[1], u22_0^c15[2], u22_3);
 c16 = r0_0[4] ? (u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256) : (0, u15_1&c15[1], u15_0&c15[2], u15_1);
 u27 = r0_0[4] ? (v27_e^c16[0], v27_e^c16[1], v27_e^c16[2], ~v27_e) : (v27_e, v27_e^c16[1], v27_e^c16[2], v27_e^c16[3]);
 c17 = r0_0[4] ? (r0_0[5]?(~((~u16_0)&(~c16[0])),~((~u16_1)&(~c16[1])),~((~u16_0)&(~c16[2])),M256):(u16_0&c16[0],u16_1&c16[1],u16_0&c16[2],u16_1)) : (r0_0[5]?(u16_0,~((~u16_1)&(~c16[1])),~((~u16_0)&(~c16[2])),~((~u16_1)&(~c16[3]))):(0,u16_1&c16[1],u16_0&c16[2],u16_1&c16[3]));
 for unrolled s in 0..3: u28[s]=v28_e^c17[s];
 (c18t[0],c18t[1],c18t[2],c18t[3]) = carry_sc_4streams(r0_0[6], u17_0,u17_1,u17_0,u17_1, c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_s16(kind, is_vec, ch, m_eda, r0_0, r0_1, K_c11):
 csb_idx = ch.csb_idx; csb = is_vec ? one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])) : 0; ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26;
 u26=(v26_e^c15[0], ~v26_e, v26_e, ~(v26_e^c15[3])); u22_2=v26_e^uz19_0; u22_1=~(u22_2^p18); u22=(u22_2^c15[0], u22_1, u22_2, u22_1^c15[3]);
 c16 = r0_0[4] ? (u15_0|c15[0], M256, 0, u15_1&c15[3]) : (u15_0&c15[0], u15_1, u15_0, u15_1|c15[3]);
 v27_e0=r0_0[5]?(~v27):v27; v27_e1=r0_1[5]?(~v27):v27; u27=(v27_e0^c16[0], v27_e0^c16[1], v27_e1^c16[2], v27_e1^c16[3]);
 c17 = r0_0[4] ? (r0_0[5]?(u16_0|c16[0]):(u16_0&c16[0]), r0_0[5]?M256:u16_1, r0_1[5]?u16_0:0, r0_1[5]?(u16_1|c16[3]):(u16_1&c16[3])) : (r0_0[5] ? (u16_0|c16[0], u16_1|c16[1], u16_0&c16[2], u16_1&c16[3]) : (u16_0&c16[0], u16_1&c16[1], u16_0|c16[2], u16_1|c16[3]));
 v28_e0=r0_0[6]?(~v28):v28; v28_e1=r0_1[6]?(~v28):v28; u28=(v28_e0^c17[0], v28_e0^c17[1], v28_e1^c17[2], v28_e1^c17[3]);
 (c18t[0],c18t[1])=carry_sc_2streams(r0_0[6],u17_0,u17_1,c17[0],c17[1]); (c18t[2],c18t[3])=carry_sc_2streams(r0_1[6],u17_0,u17_1,c17[2],c17[3]);
  return s8_s9_finish_direct_s16(kind, ch, csb_idx, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f12_sc_lo(kind, ch, m_eda, r0_0, r0_1, K_c11): // r4 == r5: c17[3]=M256 (r4=1) or 0 (r4=0) -> 176x + 81a + 24o (<= SC_LO)
 (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
 zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=r0_0[4]?(~v26):v26; v27_e=r0_0[5]?(~v27):v27; v28_e=r0_0[6]?(~v28):v28;
 u26=(v26_e, v26_e^c15[1], v26_e^c15[2], ~v26_e); u22_0=v26_e^uz19_0; u22_3=~(u22_0^p18); u22=(u22_0, (~u22_3)^c15[1], u22_0^c15[2], u22_3);
 if (r0_0[4]):
  c16=(u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256); u27=(v27_e^c16[0], v27_e^c16[1], v27_e^c16[2], ~v27_e);
  c17=(~((~u16_0)&(~c16[0])), ~((~u16_1)&(~c16[1])), ~((~u16_0)&(~c16[2])), M256); u28=(v28_e^c17[0], v28_e^c17[1], v28_e^c17[2], ~v28_e);
  if (r0_0[6]): c18t=(~((~u17_0)&(~c17[0])), ~((~u17_1)&(~c17[1])), ~((~u17_0)&(~c17[2])), M256);
  else:         c18t=(u17_0&c17[0], u17_1&c17[1], u17_0&c17[2], u17_1);
 else:
  c16=(0, u15_1&c15[1], u15_0&c15[2], u15_1); u27=(v27_e, v27_e^c16[1], v27_e^c16[2], v27_e^c16[3]);
  c17=(0, u16_1&c16[1], u16_0&c16[2], u16_1&c16[3]); u28=(v28_e, v28_e^c17[1], v28_e^c17[2], v28_e^c17[3]);
  if (r0_0[6]): c18t=(u17_0, ~((~u17_1)&(~c17[1])), ~((~u17_0)&(~c17[2])), ~((~u17_1)&(~c17[3])));
  else:         c18t=(0, u17_1&c17[1], u17_0&c17[2], u17_1&c17[3]);
 return s8_s9_finish_direct_s16(kind, ch, ch.csb_idx, 0, M256, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_sc_lo(kind, ch, m_eda, r0_0, r0_1, K_c11): // r4 == 1: c16[1]=M256, c16[2]=0 -> 175x + 81a + 24o (<= SC_LO)
 (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
 zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=~v26;
 u26=(v26_e^c15[0], ~v26_e, v26_e, ~(v26_e^c15[3])); u22_2=v26_e^uz19_0; u22_1=~(u22_2^p18); u22=(u22_2^c15[0], u22_1, u22_2, u22_1^c15[3]);
 c16=(~((~u15_0)&(~c15[0])), M256, 0, u15_1&c15[3]); r5_1=r0_0[5]^1;
 v27_e0=r0_0[5]?(~v27):v27; v27_e1=r5_1?(~v27):v27; u27=(v27_e0^c16[0], ~v27_e0, v27_e1, v27_e1^c16[3]);
 v28_e0=r0_0[6]?(~v28):v28; v28_e1=(r0_0[6]^r0_0[5])?(~v28):v28;
 if (r0_0[5]): // r4==1, r5==1 guarantees r6==0 in F34
  c17=(~((~u16_0)&(~c16[0])), M256, 0, u16_1&c16[3]); u28=(v28_e0^c17[0], ~v28_e0, v28_e1, v28_e1^c17[3]);
  c18t=(u17_0&c17[0], u17_1, u17_0, ~((~u17_1)&(~c17[3])));
 else:
  c17=(u16_0&c16[0], u16_1, u16_0, ~((~u16_1)&(~c16[3]))); for unrolled s in 0..3: u28[s]=(s<2?v28_e0:v28_e1)^c17[s];
  (c18t[0],c18t[1])=carry_sc_2streams(r0_0[6],u17_0,u17_1,c17[0],c17[1]); (c18t[2],c18t[3])=carry_sc_2streams(r0_0[6]^r0_0[5],u17_0,u17_1,c17[2],c17[3]);
 return s8_s9_finish_direct_s16(kind, ch, ch.csb_idx, 0, M256, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);
s8_s9_vec_cap_hit(k, c0, c1, c2): return (k==0) ? ge_c23_360877(c0[22..0]) : ((k==1) ? ge_c23_181398(c1[22..0]) : ge_c17_91383(c2[16..0]));
s8_s9_vec_inc(k, c0, c1, c2): if (k==0): return (inc23(c0),c1,c2); elif (k==1): return (c0,inc23(c1),c2); return (c0,c1,inc17(c2));

s8_s9_fused4_SLOW_C1A_SC_LO(ch, m_eda, r0_0, r0_1, dl_0, dl_1, K_c11): // Unconditional c15[1]=M256,c15[2]=0 (r14_0_b==1) or c15[0]=0,c15[3]=M256 (r14_0_b==0) fold -> 175x + 81a + 24o (<= SC_LO)
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  uz20_1=uz20_0^P20; uz21_1=uz21_0^P21; uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
 ncb_c = ~ch.csb_idx[0];
  r14_0_b=r0_0[3]^ncb_c; b15_0=r0_0[4]^(dl_0[4]&ncb_c); b16_0=r0_0[5]^(dl_0[5]&ncb_c); b17_0=r0_0[6]^(dl_0[6]&ncb_c); b15_1=r0_1[4]^(dl_1[4]&ncb_c); b16_1=r0_1[5]^(dl_1[5]&ncb_c); b17_1=r0_1[6]^(dl_1[6]&ncb_c); zp=z14_0^P21;
 c14 = r14_0_b ? (~z14_0, zp, z14_0, ~zp) : (z14_0, ~zp, ~z14_0, zp); c15 = r14_0_b ? (c14[0], M256, 0, c14[3]) : (0, c14[1], c14[2], M256);
 v26_u = v26 ^ uz19_0; v26_up = v26_u ^ p18;
 u22 = r14_0_b ? ((b15_0?~(v26_u^c15[0]):(v26_u^c15[0])), (b15_0?v26_up:~v26_up), (b15_1?~v26_u:v26_u), (b15_1?~(v26_up^c15[3]):(v26_up^c15[3]))) : ((b15_0?~v26_u:v26_u), (b15_0?~(v26_up^c15[1]):(v26_up^c15[1])), (b15_1?~(v26_u^c15[2]):(v26_u^c15[2])), (b15_1?v26_up:~v26_up));
 if (r14_0_b):
  u26_0 = b15_0?~(v26^c15[0]):(v26^c15[0]); u26_1 = b15_0?v26:~v26; u26_2 = b15_1?~v26:v26; u26_3 = b15_1?~(v26^c15[3]):(v26^c15[3]);
  c16_0 = b15_0?~((~u15_0)&(~c15[0])):(u15_0&c15[0]); c16_1 = b15_0?M256:u15_1; c16_2 = b15_1?u15_0:0; c16_3 = b15_1?~((~u15_1)&(~c15[3])):(u15_1&c15[3]);
 else:
  u26_0 = b15_0?~v26:v26; u26_1 = b15_0?~(v26^c15[1]):(v26^c15[1]); u26_2 = b15_1?~(v26^c15[2]):(v26^c15[2]); u26_3 = b15_1?v26:~v26;
  c16_0 = b15_0?u15_0:0; c16_1 = b15_0?~((~u15_1)&(~c15[1])):(u15_1&c15[1]); c16_2 = b15_1?~((~u15_0)&(~c15[2])):(u15_0&c15[2]); c16_3 = b15_1?M256:u15_1;
 u26 = (u26_0, u26_1, u26_2, u26_3); c16_l = (c16_0, c16_1, c16_2, c16_3);
 for unrolled s in 0..3:
  hi=s>>1; b16=(hi?b16_1:b16_0); b17=(hi?b17_1:b17_0); c16=c16_l[s];
  u27[s]=(b16?(~(v27^c16)):(v27^c16)); c17=b16?~((~u16[s])&(~c16)):(u16[s]&c16);
  u28[s]=(b17?(~(v28^c17)):(v28^c17)); c18t[s]=b17?~((~u17[s])&(~c17)):(u17[s]&c17);
  u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96;
 (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_sc(ch, ch.c11_x_csb, ncb_c, K_c11, v26, u22);
 r12_vec = sext256(ncb_c); r13_vec = r12_vec;
 for unrolled s in 0..3: { c13[s]=ncb_c?(~((~u12[s])&(~c12[s]))):(u12[s]&c12[s]); c14t[s]=ncb_c?(~((~u13[s])&(~c13[s]))):(u13[s]&c13[s]); }
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, b15_0, b15_1, 0, r14_0_b, 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, 0, 0, ncb_c, ncb_c, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);

s8_s9_fused4_SLOW_C1A_VEC(ch, m_eda, r0_0, r0_1, dl_0, dl_1, K_c11):
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  uz19_1=uz19_0^p18; uz20_1=uz20_0^P20; uz21_1=uz21_0^P21; uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
 ncsb = ~one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0])); R0_14 = sext256(r0_0[3]) ^ ncsb; R1_14 = ~R0_14;
 for unrolled j in 4..6: { R0[11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R1[11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  c14_0=R0_14^z14_0; c14_1=~(c14_0^P21); c15_0=R0_14&c14_0; c15_1=R0_14|c14_1; c14_2=~c14_0; c14_3=~c14_1; c15_2=R1_14&c14_2; c15_3=R1_14|c14_3;
 c14=(c14_0,c14_1,c14_2,c14_3); c15=(c15_0,c15_1,c15_2,c15_3);
 v26_r=(v26^R0[15], v26^R1[15]); v27_r=(v27^R0[16], v27^R1[16]); v28_r=(v28^R0[17], v28^R1[17]);
 for unrolled s in 0..3:
  hi=s>>1; Rh=(hi==0?R0:R1); p15=Rh[15]^u15[s]; u26[s]=c15[s]^v26_r[hi]; c16=(Rh[15]&u15[s])|(c15[s]&p15);
  p16=Rh[16]^u16[s]; u27[s]=c16^v27_r[hi]; c17=(Rh[16]&u16[s])|(c16&p16); p17=Rh[17]^u17[s]; u28[s]=c17^v28_r[hi]; c18t[s]=(Rh[17]&u17[s])|(c17&p17);
  u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96;
 c11x = K_c11 ? (~ch.c11_x_csb) : ch.c11_x_csb; (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_vec(ch, ncsb, c11x, 0, v26, u22);
 for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(ncsb&u13[s])|(c13[s]&(ncsb^u13[s])); }
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, 0, 0, 1, 0, 1, c18, c14, c15, R0[15], R1[15], cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u22, u23, u24, u26, u27, u28, 1, 1, ncsb, ncsb, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);

s8_s9_fused4_SLOW_C2_s16(is_vec, ch, m_eda, r0_0, r0_1, dl_0, K_c11):
 u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 m0 = m_eda; (m1_a, r0_u1) = s8_s9_mid_eda_nb(1, r0_1, (ch,)); m1 = m1_a[0];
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

s8_s9_fused4_SLOW_C2_SC(ch, m_eda, r0_0, r0_1, dl_0, K_c11): return s8_s9_fused4_SLOW_C2_s16(0, ch, m_eda, r0_0, r0_1, dl_0, K_c11);
s8_s9_fused4_SLOW_C2_VEC(ch, m_eda, r0_0, r0_1, dl_0, K_c11): return s8_s9_fused4_SLOW_C2_s16(1, ch, m_eda, r0_0, r0_1, dl_0, K_c11);

s8_s9_mid_eda_const(r7, r8, r9, r10, ch):
 p18 = r7 ? (~ch.u18) : ch.u18; c18 = r7 ? (~ch.pc18) : ch.pc18; c19 = r7 ? (~((~c18) & p18)) : (c18 & p18);
 p19 = r8 ? (~ch.u19) : ch.u19; c20 = r8 ? (~((~c19) & p19)) : (c19 & p19); p20 = r9 ? (~ch.u20) : ch.u20; c21 = r9 ? (~((~c20) & p20)) : (c20 & p20);
 p21 = r10 ? (~ch.u21) : ch.u21; c22_0 = r10 ? (~((~c21) & p21)) : (c21 & p21);
  z19_0=c19^p19; z20_0=c20^p20; z21_0=c21^p21; P20=p18&p19; P21=P20&p20; P22=P21&p21; c22_1=c22_0^P22;
 uz19_0=ch.u_lo[5]^z19_0; uz20_0=ch.u_lo[6]^z20_0; uz21_0=ch.u_lo[7]^z21_0;
  u15_0=ch.t99^uz19_0; u15_1=u15_0^p18; u16_0=ch.t82^uz20_0; u16_1=u16_0^P20; u17_0=ch.t51^uz21_0; u17_1=u17_0^P21; z14_0=ch.pz14^u17_0;
  return (c18, ~c18, z19_0, z20_0, z21_0, uz19_0, uz20_0, uz21_0, p18, P20, P21, c22_0, c22_1, u15_0, u15_1, u16_0, u16_1, u17_0, u17_1, z14_0);
s8_s9_fused4_SLOW_V_SC(ch, r0_0, r0_1, r0_7_10, m4_all1, K_c11):
 u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 cb=ch.csb_idx&1; ncb=cb^1; if (cb^K_c11): c11=~ch.c11_x_csb; else: c11=ch.c11_x_csb;
 ncb_s = ncb; m4a1 = m4_all1;
 (rh_b[7], rh_b[8], rh_b[9], rh_b[10]) = r0_7_10;
 for unrolled j in 11..17: rh_b[j] = r0_0[j];
 cy=1; brw=1; for unrolled j in 7..17: { inc_b[j]=rh_b[j]^cy; cy=rh_b[j]&cy; dec_b[j]=rh_b[j]^brw; brw=(rh_b[j]^1)&brw; }
 lo_0=(ncb_s,ncb_s,ncb_s, m4a1^ncb_s, m4a1,m4a1,m4a1); lo_1=(ncb_s,ncb_s,ncb_s, m4a1^ncb_s^1, 0,0,0) | (ncb_s&m4a1 ? (0,0,0,0,1,1,1) : (0,0,0,0,0,0,0));
 r_sc[0] = lo_0 + ((ncb_s && !m4a1) ? (dec_b[7..17], r0_0[18]^brw) : (rh_b[7..17], r0_0[18]));
 r_sc[1] = lo_1 + ((!ncb_s && m4a1) ? (inc_b[7..17], r0_0[18]^cy) : (rh_b[7..17], r0_0[18]));
 for unrolled hi in 0..1:
  mh = s8_s9_mid_eda_const(r_sc[hi][7], r_sc[hi][8], r_sc[hi][9], r_sc[hi][10], ch);
    (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = mh;
    uz19[2*hi]=uz19_0; uz19[2*hi+1]=uz19_0^p18; uz20[2*hi]=uz20_0; uz20[2*hi+1]=uz20_0^P20; uz21[2*hi]=uz21_0; uz21[2*hi+1]=uz21_0^P21;
    zp=z14_0^P21; if (r_sc[hi][3]): { c14_0=~z14_0; c14_1=zp; c15_0=c14_0; c15_1=M256; } else: { c14_0=z14_0; c14_1=~zp; c15_0=0; c15_1=c14_1; }
  c18[2*hi]=c18_0; c18[2*hi+1]=c18_1; c14[2*hi]=c14_0; c14[2*hi+1]=c14_1; cc[2*hi]=c22_0; cc[2*hi+1]=c22_1;
  u15[2*hi]=u15_0; u15[2*hi+1]=u15_1; u16[2*hi]=u16_0; u16[2*hi+1]=u16_1; u17[2*hi]=u17_0; u17[2*hi+1]=u17_1;
  b15=r_sc[hi][4]; b16=r_sc[hi][5]; b17=r_sc[hi][6]; v26e=b15?(~v26):v26; v27e=b16?(~v27):v27; v28e=b17?(~v28):v28;
  if (r_sc[hi][3]): { u26[2*hi]=v26e^c15_0; u26[2*hi+1]=~v26e; c16_0=b15?(u15_0|c15_0):(u15_0&c15_0); c16_1=b15?M256:u15_1; }
  else: { u26[2*hi]=v26e; u26[2*hi+1]=v26e^c15_1; c16_0=b15?u15_0:0; c16_1=b15?(u15_1|c15_1):(u15_1&c15_1); }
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

s8_s9_fused4_SLOW_V_VEC(ch, m_eda, r0_0, r0_1, m4_all1, K_c11):
 u_lo=ch.u_lo; t74=ch.t74; t85=ch.t85; t96=ch.t96; p_u25=ch.p_u25; np25=ch.np25; v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 ncsb = ~one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0]));
 r0_s = m4_all1 ? r0_0 : r0_1; r0_v = m4_all1 ? r0_1 : r0_0; dl_v = dec19_xor(r0_v);
 Rv[14]=ncsb; for unrolled j in 4..18: Rv[11+j]=sext256(r0_v[j])^(sext256(dl_v[j])&ncsb);
 mv = mid_eda_34ops_s16(Rv, ch);
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  (vc18_0,vc18_1, vz19_0,vz20_0,vz21_0, vuz19_0,vuz20_0,vuz21_0, vp18,vP20,vP21, vc22_0,vc22_1, vu15_0,vu15_1,vu16_0,vu16_1,vu17_0,vu17_1, vz14_0) = mv;
  c14_sc0=ncsb^M256^z14_0; c14_sc1=~(c14_sc0^P21); c15_sc0=(~ncsb)&c14_sc0; c15_sc1=(~ncsb)|c14_sc1;
 if (m4_all1):
  nv26=~v26; nv27=~v27; nv28=~v28;
  u26_sc=(nv26^c15_sc0, nv26^c15_sc1); c16=(u15_0|c15_sc0, u15_1|c15_sc1);
  u27_sc=(nv27^c16[0], nv27^c16[1]); c17=(u16_0|c16[0], u16_1|c16[1]);
  u28_sc=(nv28^c17[0], nv28^c17[1]); c18t_sc=(u17_0|c17[0], u17_1|c17[1]);
 else:
  u26_sc=(v26^c15_sc0, v26^c15_sc1); c16=(u15_0&c15_sc0, u15_1&c15_sc1);
  u27_sc=(v27^c16[0], v27^c16[1]); c17=(u16_0&c16[0], u16_1&c16[1]);
  u28_sc=(v28^c17[0], v28^c17[1]); c18t_sc=(u17_0&c17[0], u17_1&c17[1]);
  c14_vc0=Rv[14]^vz14_0; c14_vc1=~(c14_vc0^vP21); c15_vc0=Rv[14]&c14_vc0; c15_vc1=Rv[14]|c14_vc1;
 v26_rv=v26^Rv[15]; v27_rv=v27^Rv[16]; v28_rv=v28^Rv[17];
 for unrolled sub in 0..1:
  uu15=sub?vu15_1:vu15_0; uu16=sub?vu16_1:vu16_0; uu17=sub?vu17_1:vu17_0; cc15=sub?c15_vc1:c15_vc0;
  p15=Rv[15]^uu15; u26_vc[sub]=cc15^v26_rv; c16v=(Rv[15]&uu15)|(cc15&p15);
  p16=Rv[16]^uu16; u27_vc[sub]=c16v^v27_rv; c17v=(Rv[16]&uu16)|(c16v&p16);
  p17=Rv[17]^uu17; u28_vc[sub]=c17v^v28_rv; c18t_vc[sub]=(Rv[17]&uu17)|(c17v&p17);
 c18=m4_all1?(c18_0,c18_1,vc18_0,vc18_1):(vc18_0,vc18_1,c18_0,c18_1); cc=m4_all1?(c22_0,c22_1,vc22_0,vc22_1):(vc22_0,vc22_1,c22_0,c22_1);
 c14=m4_all1?(c14_sc0,c14_sc1,c14_vc0,c14_vc1):(c14_vc0,c14_vc1,c14_sc0,c14_sc1); c15=m4_all1?(c15_sc0,c15_sc1,c15_vc0,c15_vc1):(c15_vc0,c15_vc1,c15_sc0,c15_sc1);
 u26=m4_all1?(u26_sc[0],u26_sc[1],u26_vc[0],u26_vc[1]):(u26_vc[0],u26_vc[1],u26_sc[0],u26_sc[1]);
 u27=m4_all1?(u27_sc[0],u27_sc[1],u27_vc[0],u27_vc[1]):(u27_vc[0],u27_vc[1],u27_sc[0],u27_sc[1]);
 u28=m4_all1?(u28_sc[0],u28_sc[1],u28_vc[0],u28_vc[1]):(u28_vc[0],u28_vc[1],u28_sc[0],u28_sc[1]);
 c18t=m4_all1?(c18t_sc[0],c18t_sc[1],c18t_vc[0],c18t_vc[1]):(c18t_vc[0],c18t_vc[1],c18t_sc[0],c18t_sc[1]);
 u15=m4_all1?(u15_0,u15_1,vu15_0,vu15_1):(vu15_0,vu15_1,u15_0,u15_1); u16=m4_all1?(u16_0,u16_1,vu16_0,vu16_1):(vu16_0,vu16_1,u16_0,u16_1); u17=m4_all1?(u17_0,u17_1,vu17_0,vu17_1):(vu17_0,vu17_1,u17_0,u17_1);
 uz19=m4_all1?(uz19_0,uz19_0^p18,vuz19_0,vuz19_0^vp18):(vuz19_0,vuz19_0^vp18,uz19_0,uz19_0^p18);
  uz20=m4_all1?(uz20_0,uz20_0^P20,vuz20_0,vuz20_0^vP20):(vuz20_0,vuz20_0^vP20,uz20_0,uz20_0^P20);
  uz21=m4_all1?(uz21_0,uz21_0^P21,vuz21_0,vuz21_0^vP21):(vuz21_0,vuz21_0^vP21,uz21_0,uz21_0^P21);
 for unrolled s in 0..3: { u22[s]=u26[s]^uz19[s]; u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^t85; u13[s]=u24[s]^t96; }
 c11x=K_c11?(~ch.c11_x_csb):ch.c11_x_csb; (u11[0..3],c12[0..3],k11_u18,t119)=b11_u11_factored_vec(ch,ncsb,c11x,0,v26,u22);
 for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(ncsb&u13[s])|(c13[s]&(ncsb^u13[s])); }
 k11_ps22=k11_u18^ch.p_s022; k25_b_base=p_u25^u_lo[0]; k26_base=t119^t85; k29_base=ch.u4_u18^t119; k37_base=u_lo[2]^ch.z6; k25_t74_base=k25_b_base^t74;
 u22s=m4_all1?u22[0..1]:u22[2..3]; u23s=m4_all1?u23[0..1]:u23[2..3]; u24s=m4_all1?u24[0..1]:u24[2..3]; u26s=m4_all1?u26[0..1]:u26[2..3]; u27s=m4_all1?u27[0..1]:u27[2..3]; u28s=m4_all1?u28[0..1]:u28[2..3]; ccs=m4_all1?cc[0..1]:cc[2..3];
 (sc_c23_0,sc_c23_1,sk22)=carry_sc_2streams_k(r0_s[11],u22s[0],u22s[1],ccs[0],ccs[1],k11_ps22);
 (sc_c24_0,sc_c24_1,sk23,sk37a)=carry_sc_2streams_k2(r0_s[12],u23s[0],u23s[1],sc_c23_0,sc_c23_1,u_lo[9],k37_base);
 (sc_c25_0,sc_c25_1,sk24)=carry_sc_2streams_k(r0_s[13],u24s[0],u24s[1],sc_c24_0,sc_c24_1,u_lo[10]);
 (sc_c26_0,sc_c26_1,sk25)=carry_sc_2streams_k(r0_s[14],p_u25,np25,sc_c25_0,sc_c25_1,k25_b_base);
 (sc_c27_0,sc_c27_1,sk26)=carry_sc_2streams_k(r0_s[15],u26s[0],u26s[1],sc_c26_0,sc_c26_1,k26_base);
 (sc_c28_0,sc_c28_1,sk37)=carry_sc_2streams_k(r0_s[16],u27s[0],u27s[1],sc_c27_0,sc_c27_1,sk37a);
 (sc_c29_0,sc_c29_1,sk28)=carry_sc_2streams_k(r0_s[17],u28s[0],u28s[1],sc_c28_0,sc_c28_1,u_lo[3]);
 sk25t=sk25^t74; sk48=sk24^sk28; sk29=(r0_s[18]^m4_all1)?(~k29_base):k29_base;
 u22v=m4_all1?u22[2..3]:u22[0..1]; u23v=m4_all1?u23[2..3]:u23[0..1]; u24v=m4_all1?u24[2..3]:u24[0..1]; u26v=m4_all1?u26[2..3]:u26[0..1]; u27v=m4_all1?u27[2..3]:u27[0..1]; u28v=m4_all1?u28[2..3]:u28[0..1]; ccv=m4_all1?cc[2..3]:cc[0..1];
 vk22=Rv[22]^k11_ps22; vk23=Rv[23]^u_lo[9]; vk24=Rv[24]^u_lo[10]; vk25t=Rv[25]^k25_t74_base; vk26=Rv[26]^k26_base; vk29=Rv[29]^Rv[15]^k29_base; vk48=vk24^Rv[28]^u_lo[3]; vk37=Rv[23]^Rv[27]^k37_base;
 vc_tr[0]=ccv; for unrolled b in 22..28: for unrolled sub in 0..1: { ub_sb=(b==25?(sub?np25:p_u25):(b==22?u22v[sub]:(b==23?u23v[sub]:(b==24?u24v[sub]:(b==26?u26v[sub]:(b==27?u27v[sub]:u28v[sub])))))); vc_tr[b-21][sub]=(Rv[b]&ub_sb)|(vc_tr[b-22][sub]&(Rv[b]^ub_sb)); }
 sq3=sk23^ncsb; sq4=sk24^ncsb; vq3=vk23^ncsb; vq4=vk24^ncsb;
 for unrolled s in 0..3:
  hi=s>>1; u14=s&1; is_sc=(m4_all1?(hi==0):(hi==1));
  k22_h=is_sc?sk22:vk22; k48_h=is_sc?sk48:vk48; k25t_h=is_sc?sk25t:vk25t; k37_h=is_sc?sk37:vk37; k26_h=is_sc?sk26:vk26; k29_h=is_sc?sk29:vk29; k23_h=is_sc?sk23:vk23; k24_h=is_sc?sk24:vk24; q3_k=is_sc?sq3:vq3; q4_k=is_sc?sq4:vq4;
  sc_c23_u=u14?sc_c23_1:sc_c23_0; sc_c24_u=u14?sc_c24_1:sc_c24_0; sc_c25_u=u14?sc_c25_1:sc_c25_0;
  sc_c26_u=u14?sc_c26_1:sc_c26_0; sc_c27_u=u14?sc_c27_1:sc_c27_0; sc_c28_u=u14?sc_c28_1:sc_c28_0; sc_c29_u=u14?sc_c29_1:sc_c29_0;
  cc_row=is_sc?(ccs[u14], sc_c23_u, sc_c24_u, sc_c25_u, sc_c26_u, sc_c27_u, sc_c28_u, sc_c29_u):(ccv[u14], vc_tr[1..7][u14]);
  k25_s=u14?(~k25t_h):k25t_h; k48_s=u14?(~k48_h):k48_h; k29_s=u14?(~k29_h):k29_h;
  bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc_row[0]^k22_h)|(cc_row[2]^cc_row[6]^u27[s]^uz21[s]^k48_s)|(cc_row[3]^u22[s]^u28[s]^k25_s)|(cc_row[1]^cc_row[5]^u26[s]^u24[s]^uz20[s]^k37_h)|(cc_row[4]^u23[s]^(u14?(~(k26_h^uz19[s])):(k26_h^uz19[s])))|(cc_row[7]^c15[s]^k29_s);
  hit[s]=(~bad)&ch.valid;
  ax[s]=(u15[s],u16[s],u23[s],u24[s],u26[s],u27[s],c12[s],c13[s],cc_row[1],cc_row[2],k23_h,k24_h,q3_k,q4_k);
  ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
 return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

sm64_pair(seed):
 ns = (seed + 0x9e3779b97f4a7c15) & M64; z = ((ns ^ (ns >> 30)) * 0xbf58476d1ce4e5b9) & M64;
 z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & M64; r = z ^ (z >> 31); return (ns, r & M32, (r >> 32) & M32);

ceil_div(a, b): return (a + b - 1) / b;

ceil_z_isqrt(v, is_good):
 z2 = is_good ? 49 : 36; prod = z2 * v; lo = 0; hi = prod;
 for it in 0..31: { mid = (lo + hi) >> 1; if (mid * mid >= prod): hi = mid; else: lo = mid + 1; }
 return (hi + 1) >> 1;

unpack_p0b_idx(R): return R[195..192];

direct_f8_m8(w_raw, is_b30):
  w = is_b30 ? (w_raw | 0x40000000) : (w_raw & 0xbfffffff);
  b13 = (w >> 2) & 1; b26 = (w >> 9) & 1; b19 = ((w >> 15) & 1) ^ 1;
  w = (w & 0xfbf7dfff) | (b13 << 13) | (b26 << 26) | (b19 << 19);
  if (is_b30): { x314 = ((w >> 3) ^ (w >> 14)) & 1; w = (w & 0x77efffff) | (x314 << 31) | ((x314 ^ ((w >> 10) & 1)) << 27) | ((x314 ^ ((w >> 16) & 1) ^ 1) << 20); }
  return w;

s9b_limb64_filter(hm8, ch, ax, hl):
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
   if (nz64_or1(hm8) == 0) continue;
      c_h8_lmb = inc24(c_h8_lmb[23..0]); // [S9b_limb64_filter]
   hm = s9b_limb64_filter(hm8, ch_b, ax_arr[str], hl);
   if (nz64_or1(hm) == 0) continue;
   qq_arr = (hm[15..0], hm[31..16], hm[47..32], hm[63..48]);
   for unrolled qi in 0 .. 3:
    qq = qq_arr[qi];
    if (nz16_or1(qq) == 1):
     while (true):
      c_s2y = inc23(c_s2y[22..0]);
      (pos4, qq) = pop1_ctz16_1bit(qq);
      y = extract_y_u14_bs_u16(ub_arr[str], ax_arr[str], hl, qi, pos4, str & 1);
      s0y = s0_61_u14(y, str & 1); (w10_k, sv_d_w10, sv_bo_w10) = sub32_f10_pre(C_s10, s0y);
      if (!f10_ok_fast(w10_k)): { if (nz16_next_or1(qq) == 0) break; continue; }
      a2 = y - C_w2; kap_req = finish_w10_kap(C_s10[0], s0y[0], sv_d_w10, sv_bo_w10, w10_k, a2);
            if (kap_req[1]): // [S10b_a3_sz16]
       if (ge_c16_48073(c_s2f10_16[15..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
       c_s2f10_16 = inc16(c_s2f10_16[15..0]);
       sidx = kap_to_t2_idx(kap_req);
       w_a3_0 = one_word_load256(concat(0#18, 0x32#6, sidx[7..0]));
       w_a3_1 = one_word_load256(concat(0#18, 0x32#6, sidx[7..1], 1#1));
       a2_c6 = add32_ce6base(a2);
       for unrolled q in 0 .. 15:
        a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = add32_e7base(a3_q); e6 = sub31_majA5A4_e6(a2_c6, a3_q);
        if (e6[30] ^ e7[30]) continue;
        m_A4a3a2 = maj_A4_wire(a3_q, a2);
        if (sub32_neq_fib(m_A4a3a2, ch_E8_wire(e7, e6), fib) == 1) continue;
        if (ge_c16_46822(c_f10[15..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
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
                is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify]
                if (is_t1): { if (c_good_t1 >= CAP_GOOD_T1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t1++; }
                else: { if (c_good_t2 >= CAP_GOOD_T2) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t2++; }
        (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
        if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return (2, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); }
        return (3, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
            else: // [S10b_a3_sz8]
       if (ge_c23_246122(c_s2f10_8[22..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
       c_s2f10_8 = inc23(c_s2f10_8[22..0]);
       sidx = kap_to_t2_idx(kap_req);
       w_a3_0 = one_word_load256(concat(0#18, 0x32#6, sidx[7..0]));
       a2_c6 = add32_ce6base(a2);
       for unrolled q in 0 .. 7:
        a3_q = unpack_lane32(w_a3_0, q); e7 = add32_e7base(a3_q); e6 = sub31_majA5A4_e6(a2_c6, a3_q);
        if (e6[30] ^ e7[30]) continue;
        m_A4a3a2 = maj_A4_wire(a3_q, a2);
        if (sub32_neq_fib(m_A4a3a2, ch_E8_wire(e7, e6), fib) == 1) continue;
        if (ge_c16_46822(c_f10[15..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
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
                else: { if (c_good_t2 >= CAP_GOOD_T2) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); c_good_t2++; }
        (eq, out0, out1, out2, out3, out4, out5, out6, out7) = check_r39_pair_and_pack(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, b0_0, b0_1, b0_2, b0_3, b0_4, b0_5, b0_6, b0_7, b0_8, b0_9, b0_10, b0_11, b0_12, b0_13, b0_14, b0_15, a0_s, a1, a2, a3_q);
        if (eq): { for unrolled k in 0 .. 7: store256_checked(0x3f80 + k, out_k); return (2, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen)); }
        return (3, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
      if (nz16_next_or1(qq) == 0) break;
 return (0, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));

scan_best_span_16(r, cnt[131072], best16):
 for win_st = 0 .. 131071 - 67:
  for j = 0 .. 67: vals[j] = cnt[win_st + j]; idxs[j] = win_st + j;
  for i = 1 .. 67:
   kv = vals[i]; ki = idxs[i]; j = i;
   while (j > 0 && (vals[j-1] < kv || (vals[j-1] == kv && idxs[j-1] > ki))): vals[j]=vals[j-1]; idxs[j]=idxs[j-1]; j--;
   vals[j] = kv; idxs[j] = ki;
  sum16 = 0; for j = 0 .. 15: sum16 += vals[j];
  if (sum16 > best16.score):
   best16.score = sum16; for j = 0 .. 15: best16.coset[j] = (r << 22) | (idxs[j] << 5) | 0x14;
scatter_e18_23(raw): e18 = 0x00020000; E18_F23 = [1, 2, 3, 4, 5, 6, 7, 9, 13, 14, 16, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30]; for unrolled k in 0..22: e18 |= (((raw>>k)&1)<<E18_F23[k]); return e18;

s0_inv_reg(y): S0I = [0x185744e9, 0x30ae89d2, 0x615d13a4, 0xdaed63a1, 0x9cd03a8e, 0x08fdcc39, 0x11fb9872, 0x23f730e4, 0x5fb92521, 0xbf724a42, 0x57ee6948, 0xafdcd290, 0x76b358ec, 0xf531f531, 0xc36917ae, 0xb78f9679, 0x4615d13e, 0x947ce695, 0x19a4740f, 0x2b1facf7, 0x4e681d07, 0x84877ee7, 0x385344eb, 0x70a689d6, 0xf91a5745, 0xc36917af, 0xb78f967b, 0x4615d13a, 0x8c2ba274, 0x290afdcd, 0x4a42bf73, 0x94857ee6]; u = 0; for unrolled j in 0..31: u ^= ((0 - ((y >> j) & 1)) & S0I[j]); return u;

fwd_step_ae(st, wr, kr): t1 = st[7] + S1(st[4]) + ch(st[4], st[5], st[6]) + kr + wr; t2 = S0(st[0]) + maj(st[0], st[1], st[2]); return (t1 + t2, st[0], st[1], st[2], st[3] + t1, st[4], st[5], st[6]);

derive_k_e18_base(a4, a5, a6, a7, e8, e5, e6, e7, m2, m9, m10, m11, m12, m13, m14, m15, G16, G17):
  a8 = e8 - a4 + S0(a7) + maj(a7, a6, a5);
  st = fwd_step_ae((a8, a7, a6, a5, e8, e7, e6, e5), m9, K39_9);
  st = fwd_step_ae(st, m10, K39_10); st = fwd_step_ae(st, m11, K39_11); st = fwd_step_ae(st, m12, K39_12);
  st = fwd_step_ae(st, m13, K39_13); st = fwd_step_ae(st, m14, K39_14); st = fwd_step_ae(st, m15, K39_15);
  st = fwd_step_ae(st, G16, K39_16); st = fwd_step_ae(st, G17, K39_17);
  return st[3] + st[7] + S1(st[4]) + ch(st[4], st[5], st[6]) + K39_18 + s1(G16) + m11 + m2;

invert_step_reg(ar, ar1, ar2, ar3, er, er1, er2, er3, wr, kr):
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
reconstruct_pair_reg(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7, a0, a1, a2, a3):
 (ar0..ar11) = (cv3,cv2,cv1,cv0,a0,a1,a2,a3,A4,A5,A6,A7); (er0..er3,er12..er15) = (cv7,cv6,cv5,cv4,E8,E9,E10,E11);
 for unrolled t in 0..7: er_{4+t} = ar_{4+t} + ar_t - S0(ar_{3+t}) - maj(ar_{3+t}, ar_{2+t}, ar_{1+t});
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
insert_slot10_pad25(buck, val10):
 wa = 0x4000 | buck; w = MEM[wa]; c = (w >> 250) & 0x3f;
 if (c < 25):
  sh = 10 * c; for unrolled k in 0..9: if ((val10 >> k) & 1) w = w | onehot256(sh + k);
  c_n = c + 1; w = (w & ((1<<250)-1)) | (c_n << 250); MEM[wa] = w; return 1;
 return 0;
pad_utab_t_dummy(): // Fill <25-slot buckets using rarest tags & 0/1024-S6-leak u4 verified across all 32 m=0..31 lanes
 for t = 0 .. 63: tf[t] = 0;
 for buck = 0 .. 16383:
  w = MEM[0x4000 | buck]; c = (w >> 250) & 0x3f;
  for s = 0 .. c - 1: tf[(w >> (10 * s)) & 0x3f]++;
 build_rtg_sorted(tf, rtg);
 for buck = 0 .. 16383:
  w = MEM[0x4000 | buck]; c = (w >> 250) & 0x3f;
  while (c < 25):
   tg = rarest_unused_tag(buck, rtg); u4 = zero_s6_leak_u4(buck, tg);
   insert_slot10_pad25(buck, tg | (u4 << 6)); c++;
  MEM[0x4000 | buck] = MEM[0x4000 | buck] & ((1<<250)-1); // clear metadata bits 255..250 -> all 25 slots valid-or-zero-leak
build_rtg_sorted(tf[64], rtg[64]):
 for i = 0 .. 63: rtg[i] = i;
 for i = 1 .. 63: { kv = rtg[i]; j = i; while (j > 0 && (tf[rtg[j-1]] > tf[kv] || (tf[rtg[j-1]] == tf[kv] && rtg[j-1] > kv))): { rtg[j]=rtg[j-1]; j--; } rtg[j]=kv; }
rarest_unused_tag(buck, rtg[64]):
 w = MEM[0x4000 | buck]; used = 0;
 for unrolled s in 0..24: { sh = 10 * s; tg_s = (w >> sh) & 0x3f; if (tg_s != 0 || ((w >> (sh + 6)) & 0xf) != 0): used |= (1 << tg_s); }
 for i = 0 .. 63: { tg = rtg[i]; if (((used >> tg) & 1) == 0) return tg; }
 return 0;
zero_s6_leak_u4(buck, tg):
 xb = (tg << 24) | (buck << 5);
 for u4 = 0 .. 15:
  ok = 1;
  for m = 0 .. 31:
   x_m = xb | m;
   (u0, u1, R0, R1) = rec_s0_s5_bp_slp(x_m, u4);
   if ((((s0(u0) - u0 - xb - (m << 19)) & 0x3fffffe0) == 0) || (((s0(u1) - u1 - xb - (m << 19)) & 0x3fffffe0) == 0)): { ok = 0; break; }
  if (ok == 1) return u4;
 return 0;
build_reach_dp(a3, e7, e7_b30, c6, fib, reach[33][2][2]):
 for b = 0 .. 31: for ce = 0..1: for br = 0..1: reach[b][ce][br] = 0;
 for ce = 0..1: for br = 0..1: reach[32][ce][br] = 1;
 for b = 31 downto 0:
  for ce = 0..1: for br = 0..1: for v = 0..1:
   s6 = v + ((c6>>b)&1) + ce; if (b == 30 && (s6 & 1) != e7_b30) continue;
   d = (((A4>>b)&1)&((a3>>b)&1) | (v & (((A4>>b)&1)|((a3>>b)&1)))) - (((E8>>b)&1)?((e7>>b)&1):(s6&1)) - br;
   if ((d & 1) == ((fib>>b)&1) && reach[b+1][s6>>1][d<0?1:0]): reach[b][ce][br] = 1; break;
build_p2b_q11_t2(ci, fib0, nb_cap, &nq11_blks):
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
build_csb_lut_tables(nq11_blks):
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

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 393,216` Fresh-Coin CVs, `<= 1` Good Pair/CV)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `u23` `cvi < 393,216` (`5g`), `maj` `2 and32`, `s0_u29_setup` (`u7`+`u29` lo3/hi29 precompute), `23` CV-level br in `S1`, `0` OOB traps; `+24` joins) | `393,216` | `13,114` | `5,156,634,624` | `0.87%` |
| `S0_win_exit_abort` (Final `cvi` exit, `30` `u32` pooled cap-abort checks + worst abort prologue + `goto outer_loop` back-edge join (`int64_ucomp = 0`)) | `1` | `16,814` | `16,814` | `0.00%` |
| `S1_cv_fast` (`u7` + `T_cx0` fold + `P`-hoist (`142x+55a+32o`), `1x/CV` 5-cap (`u24/u23/u23/u25/u24`) + `3x/CV` `14,221,312` `u24` `c_slot` guard, `128` `u16` limb exits (`+40` br/jn)) | `393,216` | `70,776` | `27,830,255,616` | `4.67%` |
| `S1_cv_slow_extra` (`T=(20-K_sc)&31` `4-cidx` `s1_lockstep_8blks_slow` (`u17` `c_s1_slow` `inc17` + `ge_c17`), `9.22M` lanes bit-exact) | `77,408` | `48,253` | `3,735,168,224` | `0.63%` |
| `S2_pf_1w_lo` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `pos8[7]==0` (`equal1`), `<=14b` direct loads, `pos8[6]` dispatch + `901g`, `u24` counter `inc24`; `+2` joins) | `12,593,039` | `3,251` | `40,939,969,789` | `6.87%` |
| `S2_pf_1w_hi` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `pos8 in 128..188` (`ucomp8`), `<=14b` direct loads, `892g`, `0` inner br, `u23` counter; `+1` join) | `6,006,459` | `3,052` | `18,331,712,868` | `3.08%` |
| `S2_pf_2w` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `bx[17..5]<0x1fbd` (`ucomp8+ucomp16`), `<=14b` direct loads, `u16` limb/hit_mask (`965g`), `u23` counter; `+1` join) | `6,390,985` | `3,371` | `21,544,010,435` | `3.62%` |
| `S2_pf_b18` (`u29` Order-B (`a0,e0,maja,che,mc,pre_bx`), `bx` fallback (`0.82%`), `<=13b` direct loads, `ucomp8+ucomp16`, `965g`, `u23` counter; `+1` join) | `208,269` | `3,636` | `757,266,084` | `0.13%` |
| `S3_bm1_fb` (`u28` `x_f[31..5]`, `u23` `c_bm1_fb` + `<=14b` direct loads (`fib0_bx`, `BM2`) + `bit_select256`) | `597,615` | `1,547` | `924,510,405` | `0.16%` |
| `S4_bm2_swar25x10` (`u28` `x[31..5]`, zero-leak `t_dummy` direct 25-slot tag match (`0` therm ops), `<=15b` direct loads + `u25` `c_bm2` `inc25`) | `26,010,204` | `859` | `22,342,765,236` | `3.75%` |
| `S5_slot_u4_bp_slp` (Hoisted `14,221,312` 2-blk guard worst-case `+204,800`; `mux25_u4` + `ctz25` + `BP-SLP` + Z3 `neq28/29` + `u24` `inc24`) | `14,426,111` | `1,470` | `21,206,383,170` | `3.56%` |
| `S7_claw_s2_setup` (`ok0/ok1` + `u24` `c_h8_lmb`/`u23` `c_s2y` + `is_sc_lo` branch (`+1 br/eq/jn`) + `maj` + `2b` `nb`; `+35` jn) | `2,495,874` | `15,481` | `38,638,625,394` | `6.49%` |
| `S7_r0_F13` (Pooled `F1+F3` Stage-2 `nb`-lockstep `r0` wiring (`1` `c_s7` cap br, `0` jn, `ge_c23` + `inc23`)) | `1,171,754` | `260` | `304,656,040` | `0.05%` |
| `S7_r0_F24A_C1A` (Pooled `F2a+F4a+SLOW_C1A` Stage-2 `nb`-lockstep `r0` + branchless `dl_0, dl_1` (`1` `c_s7` cap br, `0` jn, `ge_c23` + `inc23`)) | `860,137` | `275` | `236,537,675` | `0.04%` |
| `S7_r0_F24B` (Pooled `F2b+F4b` Stage-2 `nb`-lockstep `r0` wiring (`1` `c_s7` cap br, `0` jn, `ge_c23` + `inc23`)) | `294,678` | `260` | `76,616,280` | `0.01%` |
| `S7_r0_SLOW_C2` (Full Stage-2 `nb`-lockstep `r0` + `dl_0` hoisted ONCE per `S7` call (`1` `c_s7` cap br, `0` jn, `ge_c23`)) | `138,276` | `278` | `38,440,728` | `0.01%` |
| `S8_S9_SC_LO` (`Scalar csb`, pooled `F12(r4==r5)+F34(r4==1)+SLOW_C1A`, `176x+81a+24o`, `16 equal64`; `+2` joins) | `1,698,287` | `77,115` | `130,963,402,005` | `21.99%` |
| `S8_S9_SC_HI` (`Scalar csb`, pooled `F12(r4!=r5)+F34(r4==0, r5_1=~r5_0)`, `177x+83a+24o`, `18 br/eq`; `+2` joins) | `1,509,791` | `77,690` | `117,295,662,790` | `19.70%` |
| `S8_S9_VEC_F13` (`CSB_MASK[88]` load, pooled `F1+F3` VEC, `177x+84a+28o`, `16 equal64`; `+1` join) | `360,877` | `78,971` | `28,498,817,567` | `4.79%` |
| `S8_S9_VEC_F24A` (`CSB_MASK[88]` load, pooled `F2a+F4a` VEC `inc23`, `182x+88a+32o`, `16 equal64`; `+1` join) | `181,398` | `82,306` | `14,930,143,788` | `2.51%` |
| `S8_S9_VEC_F24B` (`CSB_MASK[88]` load, pooled `F2b+F4b` VEC `ge_c17` + `inc17`, `187x+92a+36o`, `16 equal64`; `+1` join) | `91,383` | `85,615` | `7,823,755,545` | `1.31%` |
| `S8_S9_SLOW_C1A_VEC` (`CSB_MASK[88]` load` `bad8` `SLOW_C1A_VEC` `ge_c17` + `inc17`, `221x+114a+50o`, `0` `hit256_nz`; `+1` join) | `85,364` | `103,535` | `8,838,161,740` | `1.48%` |
| `S8_S9_SLOW_C2_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_C2_SC` (`199x+81a+31o`, `16` `equal64`, `0` `hit256_nz`); `+4` joins) | `190,856` | `85,565` | `16,330,593,640` | `2.74%` |
| `S8_S9_SLOW_C2_VEC` (`CSB_MASK[88]` load` `bad8` `SLOW_C2_VEC` (`214x+93a+43o`, `16` `equal64`, `0` `hit256_nz`); `+1` join) | `43,150` | `94,572` | `4,080,781,800` | `0.69%` |
| `S8_S9_SLOW_V_SC` (`Scalar csb (0 CSB load)` `bad8` `SLOW_V_SC` (`208x+88a+28o`, `16` `equal64`, `0` `hit256_nz`); `+2` joins) | `55,333` | `88,110` | `4,875,390,630` | `0.82%` |
| `S8_S9_SLOW_V_VEC` (`CSB_MASK[88]` load` half-scalar `SLOW_V_VEC` (`279x+140a+72o`, `16` `equal64`); `+10` joins) | `12,590` | `134,150` | `1,688,948,500` | `0.28%` |
| `S9b_limb64_filter` (Hoisted cap + `u24` `inc24` + `(q3_k,q4_k)` fold: `12 xor64 + 1 or64 + 1 and64 + not_equal64` on non-zero `bad8` limbs) | `14,612,455` | `1,197` | `17,491,108,635` | `2.94%` |
| `S10_s2_y_f10` (`S10_u16` quarter `extract_y_u14_bs_u16` + hoisted `c_s2y` + `15g f10_ok_fast`) | `4,143,167` | `2,446` | `10,134,186,482` | `1.70%` |
| `S10b_a3_sz8` (`u23` cap + `14b` direct `a3_2f2_t2` load + unrolled `q in 0..7` + `1b` compare; `+1` join) | `246,122` | `7,317` | `1,800,874,674` | `0.30%` |
| `S10b_a3_sz16` (`u16` cap + `14b` direct `a3_2f2_t2` loads + unrolled `q in 0..15` + `1b` compare; `+1` join) | `48,073` | `13,609` | `654,225,457` | `0.11%` |
| `S12_f10_dedup_f8` (`u16` cap + `u8` `n_seen`/`ds` dedup (`32` regs) + `e4, e5, w8` + `f8_ok(w8)`) | `46,822` | `12,794` | `599,040,668` | `0.10%` |
| `S13_good_pair_verify` (`u32` tier cap guard + `reconstruct_pair_reg` + 8w digest + `store256_checked`; `+1` join) | `3,496` | `42,271` | `147,779,416` | `0.02%` |
| `H_win` (literal 39-step compressions: `393,216` Block-0 + `4 × 3,496` Block-1/2 verify) | `407,200` | `67,133` | `27,336,557,600` | `4.59%` |
| **Total per Super-Window (`B_win`)** | | | **`595,553,000,319`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `393,216` | `add29`:2, `add32`:1, `and1`:477, `and32`:12, `cbranch256`:25, `equal1`:25, `or1`:240, `rand256`:2, `sub29`:1, `sub32`:7, `xor1`:675, `xor32`:8 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `cbranch256`:48, `equal1`:2, `equal32`:2, `not_equal16`:4, `not_equal32`:3, `not_equal64`:4, `or1`:1, `or32`:2, `sub32`:5, `ucomp32`:34, `xor32`:8 |
| `S1_cv_fast` | `393,216` | `and1`:93, `and256`:39, `cbranch256`:107, `equal1`:107, `or1`:2055, `or256`:32, `xor1`:41, `xor256`:87 |
| `S1_cv_slow_extra` | `77,408` | `and1`:25, `and256`:76, `cbranch256`:14, `equal1`:14, `or1`:4, `or256`:18, `xor1`:18, `xor256`:74 |
| `S2_pf_1w_lo` | `12,593,039` | `and1`:719, `cbranch256`:4, `equal1`:4, `load256`:2, `or1`:391, `select1`:174, `xor1`:463 |
| `S2_pf_1w_hi` | `6,006,459` | `and1`:720, `cbranch256`:4, `equal1`:4, `load256`:2, `or1`:393, `select1`:171, `xor1`:462 |
| `S2_pf_2w` | `6,390,985` | `and1`:978, `cbranch256`:5, `equal1`:5, `load256`:4, `or1`:525, `select1`:75, `xor1`:486 |
| `S2_pf_b18` | `208,269` | `and1`:853, `cbranch256`:7, `equal1`:7, `load256`:2, `or1`:553, `select1`:75, `xor1`:462 |
| `S3_bm1_fb` | `597,615` | `add32`:1, `and1`:108, `cbranch256`:2, `equal1`:2, `load256`:2, `or1`:53, `or16`:1, `select1`:7, `select128`:1, `select16`:1, `select32`:1, `select64`:1, `select8`:1, `xor1`:65 |
| `S4_bm2_swar25x10` | `26,010,204` | `and1`:80, `cbranch256`:2, `equal1`:2, `load256`:2, `or1`:193, `xor1`:200 |
| `S5_slot_u4_bp_slp` | `14,426,111` | `and1`:328, `cbranch256`:2, `equal1`:2, `or1`:273, `xor1`:483 |
| `S7_claw_s2_setup` | `2,495,874` | `add32`:1, `and1`:330, `and32`:4, `cbranch256`:33, `equal1`:33, `load256`:1, `or1`:187, `sub32`:7, `xor1`:291, `xor32`:7 |
| `S7_r0_F13` | `1,171,754` | `and1`:30, `cbranch256`:1, `equal1`:1, `or1`:13, `xor1`:24 |
| `S7_r0_F24A_C1A` | `860,137` | `and1`:46, `cbranch256`:1, `equal1`:1, `or1`:10, `xor1`:26 |
| `S7_r0_F24B` | `294,678` | `and1`:32, `cbranch256`:1, `equal1`:1, `or1`:11, `xor1`:24 |
| `S7_r0_SLOW_C2` | `138,276` | `and1`:37, `cbranch256`:1, `equal1`:1, `or1`:15, `xor1`:33 |
| `S8_S9_SC_LO` | `1,698,287` | `and1`:59, `and256`:81, `cbranch256`:19, `equal1`:19, `load256`:25, `or1`:1036, `or256`:24, `xor1`:33, `xor256`:176 |
| `S8_S9_SC_HI` | `1,509,791` | `and1`:59, `and256`:83, `cbranch256`:18, `equal1`:18, `load256`:25, `or1`:1036, `or256`:24, `xor1`:33, `xor256`:177 |
| `S8_S9_VEC_F13` | `360,877` | `and1`:59, `and256`:84, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1037, `or256`:28, `xor1`:32, `xor256`:177 |
| `S8_S9_VEC_F24A` | `181,398` | `and1`:60, `and256`:88, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1043, `or256`:32, `xor1`:32, `xor256`:182 |
| `S8_S9_VEC_F24B` | `91,383` | `and1`:57, `and256`:92, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1033, `or256`:36, `xor1`:26, `xor256`:187 |
| `S8_S9_SLOW_C1A_VEC` | `85,364` | `and1`:54, `and256`:114, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:50, `xor1`:26, `xor256`:221 |
| `S8_S9_SLOW_C2_SC` | `190,856` | `and1`:59, `and256`:81, `cbranch256`:21, `equal1`:21, `load256`:25, `or1`:1036, `or256`:31, `xor1`:33, `xor256`:199 |
| `S8_S9_SLOW_C2_VEC` | `43,150` | `and1`:52, `and256`:93, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1036, `or256`:43, `xor1`:25, `xor256`:214 |
| `S8_S9_SLOW_V_SC` | `55,333` | `and1`:52, `and256`:88, `cbranch256`:19, `equal1`:19, `load256`:25, `or1`:1036, `or256`:28, `xor1`:27, `xor256`:208 |
| `S8_S9_SLOW_V_VEC` | `12,590` | `and1`:69, `and256`:140, `cbranch256`:28, `equal1`:28, `load256`:26, `or1`:1036, `or256`:72, `xor1`:25, `xor256`:279 |
| `S9b_limb64_filter` | `14,612,455` | `and1`:22, `and64`:1, `cbranch256`:1, `equal1`:1, `or1`:63, `or64`:1, `xor1`:23, `xor64`:12 |
| `S10_s2_y_f10` | `4,143,167` | `and1`:373, `cbranch256`:7, `equal1`:7, `or1`:347, `xor1`:135, `xor8`:6 |
| `S10b_a3_sz8` | `246,122` | `and1`:1115, `cbranch256`:18, `equal1`:18, `load256`:1, `or1`:936, `sub32`:1, `xor1`:1446 |
| `S10b_a3_sz16` | `48,073` | `and1`:2117, `cbranch256`:34, `equal1`:34, `load256`:2, `or1`:1809, `sub32`:1, `xor1`:2775 |
| `S12_f10_dedup_f8` | `46,822` | `and1`:229, `and32`:5, `cbranch256`:3, `equal1`:2, `equal32`:64, `or1`:133, `select32`:64, `sub32`:7, `xor1`:120, `xor32`:10 |
| `S13_good_pair_verify` | `3,496` | `add32`:103, `and1`:7, `and32`:87, `cbranch256`:13, `equal1`:10, `equal32`:10, `or1`:1, `select32`:8, `store256`:8, `sub32`:102, `ucomp32`:9, `xor32`:84 |
### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 5,123,895,621,553,239,660`)

Summing exact primitive multiplicities across all 32 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `801,149,551` | `G_WIN * 801,149,551` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `374,611,946` | `G_WIN * 374,611,946` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `124,665,198` | `G_WIN * 124,665,198` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `control.branch_if` | `192` | `456,897,617` (+`163,545,470` join) | `G_WIN * 456,897,617 + 1` branch + `G_WIN * 163,545,470` join |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `786,432` | `G_WIN * 786,432 + 1,156,578,427,504,271,818,752` (online + `P0b` `T_max` draws) |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `225,733,741` | `G_WIN * 225,733,741` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `27,968` | `G_WIN * 27,968` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `597,615` | `G_WIN * 597,615` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `14,612,455` | `G_WIN * 14,612,455` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `14,612,455` | `G_WIN * 14,612,455` |
| `int64_xor` | `integer_caps_by_width[64].xor` | `64` | `175,349,460` | `G_WIN * 175,349,460` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `4` | `G_WIN * 4` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `597,615` | `G_WIN * 597,615` |
| `int29_add` | `integer_caps_by_width[29].add` | `139` | `786,432` | `G_WIN * 786,432` |
| `int29_sub` | `integer_caps_by_width[29].subtract` | `139` | `393,216` | `G_WIN * 393,216` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `3,846,799` | `G_WIN * 3,846,799` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `21,202,176` | `G_WIN * 21,202,176` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `15,240,356` | `G_WIN * 15,240,356` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `2` | `G_WIN * 2` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `21,378,738` | `G_WIN * 21,378,738` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `3,031,570` | `G_WIN * 3,031,570` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `3` | `G_WIN * 3` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `31,498` | `G_WIN * 31,498` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `3,622,191` | `G_WIN * 3,622,191` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `597,615` | `G_WIN * 597,615` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `4` | `G_WIN * 4` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `597,615` | `G_WIN * 597,615` |
| `int8_xor` | `integer_caps_by_width[8].xor` | `8` | `24,859,002` | `G_WIN * 24,859,002` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `597,615` | `G_WIN * 597,615` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `30,325,516,650` | `G_WIN * 30,325,516,650` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `28,207,905,592` | `G_WIN * 28,207,905,592` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `26,615,182,035` | `G_WIN * 26,615,182,035` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `456,840,261` | `G_WIN * 456,840,261` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `3,717,420,630` | `G_WIN * 3,717,420,630` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{47} + 2^{34} + 2^{32}` (Appendix G.ADV.1, incl. `P_cal`) |
| `preproc_p0b_branch_if` (direct) | `wasm.control.branch_if` | `192` | `—` (one-time) | `6,197,168,249,929,065,615,215` (`0` `u256` `P0b` loop ops) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `247,515,117,405,807,111,043,808` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `407,200` | `G_WIN * 407,200 + 1,294,670,462,101,650,578,486` (`P0b`+`P_cal`+`startup`) |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 3,051,677,667,097,240,842,526,367,160,495` gates (`3.0517e+30` gates).
- `B_total / D = B_total / 59,073 = 51,659,432,686,629,100,308,539,724.76...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 85.417234172344`**.

## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Conditional Theorem 4 (under H1..H6)

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run identical output, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 7-carrier disjoint union** pure-Python reference of our SMC estimator (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, zero message-schedule overwrites): checks `21/21` pairwise bit-level disjointness of all 7 signed carriers (`C00_base_strict`, `C01_a18_un`, `C02_e22_nn`, `C03_e22_un`, `C04_e20_0701`, `C05_a18_nn`, `C06_e18b1_e20_0303`), executes **all 7 disjoint carriers** on live Tier-1 (`trial 0`, Modes 1/2/0) and the **4 core `rel18` carriers (`C00, C02, C03, C06`; >93% union mass)** on live Tier-2 `NEW6` (`trial 1`, Modes 1/2/0) and exact `P0b id=351` (`trial 2`, Mode 3) through stages `0..4` (`r = 18..22`) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` -> row `23..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` (`verif_fail = 0`), plus row-18 probes across 4 embedded Tier-1 + Tier-2 live pairs on `trials 3..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped Two-Tier 1-per-CV `P1..P4` Double-Claw v3+T2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2_t2[256][8]` = `2,048` `ALL8` `a_3`s, `27` `17`-word `K4_Q_11` blocks, `407,627/524,288`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `954,112 B` static tables (`32`-word aligned `K4_Q_11`) `<= 2^{20} B` peak), executes a **100% exhaustive `524,288 / 524,288` bit-sliced verification of `rec_u4_bc26_bp_slp`** across its entire `B_8 cap b_band=5` domain (`tables_ex_524288_ok = 1`), verifies 256-lane `93`-op Stage-1 vs scalar (`0` mismatches), all 30 literal pooled hard-cap immediate-abort checks (`cap_aborts_30 = 30`), planted Tier-1 and Tier-2 recovery with `done_cv` early stop, a **30/30 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v3_t2_2048.c`** (matching all 30 C counters `[208, 32599, 15641, 16553, 523, 1496, 67423, 36572, 6369, 2965, 2209, 767, 329, 4256, 3790, 464, 130, 927, 465, 238, 230, 102, 33, 36760, 10411, 590, 123, 117, 2, 3]`, `win10000_1024_30exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `512` fresh uniform Standard-IV first-block CVs (`2` CVs/trial × `256` trials, verifying every discovered Tier-1 and Tier-2 pair through full `compress39` with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier 1-Per-CV Benchmark (`8,192` Held-Out 16x Windows = `3,221,225,472` Uniform `B_0` CVs)

All **30 Step-49 16x Clean pooled hard caps** (`<= 1` verified good pair per CV, `W_CV = 393,216`) are fixed once before `P4` by deterministic hard-metered preprocessing phase `P_cal` (`sm64` across `wid = 1..512` train + `513..768` dev = `0` aborts; bounded under `CAP_P_cal_ops = 2^{47}` in `preproc_det_ops` and `CAP_P_cal_h = 2^{29}` in `target_compressions`, `168 B` in existing headroom, `0` re-tuning in `P4`) via `cap = ceil(max * (1 + m_rel) + z * sqrt(max)) + 1` (`z = 3.0, m_rel = 0.003`; `z_good = 3.5, m_rel = 0.005`), then evaluated (unmodified frozen binary, zero re-tuning) **once** with **`0 / 8,192` aborts (`0` vfails across `24,590,497` verified pairs)** on the pre-declared held-out range **`val_10000_18191`** (`3,221,225,472` CVs, verbatim `n = 8,192` counts encoded in **Appendix A.1**):

| Counter Group | Step-49 16x 30 Pooled Frozen Hard Cap(s) | Held-Out Max Observed (`8,192` Windows = `3.22B` CVs) | Min Headroom |
| --- | --- | --- | ---: |
| `CAP_S1_SLOW / PF_1W_LO / HI / PF_2W / PF_B18` | `77,408 / 12,590,992->12,593,040 / 6,004,412->6,006,460 / 6,388,938->6,390,986 / 208,269` | `76,597 / 12,544,811 / 5,982,752 / 6,364,985 / 206,734` (`0 / 8,192` aborts) | `+0.38%` |
| `CAP_BM1_FB / BM2 / SLOT(guard->wc) / CLAW` | `597,615 / 25,977,437->26,010,205 / 14,221,312->14,426,111 / 2,495,874` | `594,690 / 25,922,227 / 14,196,809 / 2,484,585` (`0 / 8,192` aborts) | `+0.34%` |
| `SC_POOLED[4]` (`SC_LO, SC_HI, SLOW_C2_SC, SLOW_V_SC`) | `1,698,287, 1,509,791, 190,856, 55,333` | `1,690,811, 1,503,842, 189,440, 54,712` (`0 / 8,192` aborts) | `+0.40%` |
| `VEC_POOLED[6]` (`F13, F24A, F24B, SLOW_C1A, C2, V`) | `360,877, 181,398, 91,383, 85,364, 43,150, 12,590` | `358,642, 180,126, 90,339, 84,363, 42,480, 12,377` (`0 / 8,192` aborts) | `+0.62%` |
| `S7_POOLED[4]` (`F13, F24A_C1A, F24B, SLOW_C2`) | `1,171,754, 860,137, 294,678, 138,276` | `1,165,684, 855,790, 292,461, 136,810` (`0 / 8,192` aborts) | `+0.51%` |
| `CAP_H8_LMB(guard->cap) / S2Y / F10_8 / F10_16 / F10` | `14,612,392->14,612,456 / 4,139,072->4,143,168 / 246,122 / 48,073 / 46,822` | `14,566,625 / 4,127,111 / 244,454 / 47,509 / 46,349` (`0 / 8,192` aborts) | `+0.31%` |
| `CAP_GOOD_T1 / CAP_GOOD_T2` | `1,766 / 1,730` (train `1615/1581`, dev `1601/1619`) | `1,645 / 1,639` (`dummy_leak = 0`) | `+5.55%` |
- **Direct Distribution-Free Finite-Sample Lower Bounds (`H4`, ZERO Gaussian/Student-t assumption):** Each 16x Super-Window's capped 1-per-CV Tier-1 count $X_{w,1} \in [0, 1766]$ and Tier-2 count $X_{w,2} \in [0, 1730]$ are strictly bounded and i.i.d. across $w = 10000 \dots 18191$ ($n = 8,192$, **Appendix A.1**). Applying **Maurer-Pontil (2009) Empirical Bernstein** at simultaneous 15-way Bonferroni level $\alpha_i = 0.01 / 15 = 0.00066667$ ($\ln(2/\alpha_i) = 8.006368$):
  - **Tier-1 (`OLD3`, `12,300,826` verified pairs):** $\bar{X}_1 = 1501.565674$ (`93.8479/24k-eq`), $s_1 = 38.730165$, $\mathrm{LCB}_{\mathrm{MP},1} = \mathbf{1495.825562} > 1495.825$ (Hoeffding `1462.526691`). We price strictly conservatively at **`mu_t1_LB = 1495.825`**.
  - **Tier-2 (`NEW6`, `12,289,671` verified pairs):** $\bar{X}_2 = 1500.203979$ (`93.7627/24k-eq`), $s_2 = 38.896807$, $\mathrm{LCB}_{\mathrm{MP},2} = \mathbf{1494.538607} > 1494.538$ (Hoeffding `1461.960808`). We price strictly conservatively at **`mu_t2_LB = 1494.538`**.

### 6.3 Participant-Reported `n=2,048` 13-Cell Single-Shot & Rotated 7-Carrier SMC (`p_tail_T1 >= 2^{-74.32927}`, `p_tail_T2 >= 2^{-75.24240}`)

Across **all 13 `(tid, mode)` cells** (`tid in {0, 1, 9}` Tier-1 modes `0/1/2/3`, `tid in {2, 3}` Tier-2 modes `0/1/2`) using deterministic committed `seed1 = 803a4a3c5191ac43c2490672ad6e907e`, high-precision `n_part = 2,048, np = 16,384`, `fwd = 8,388,608` draws/carrier (`0` retries, `0` extinct carrier-runs, `0` verification failures across `66,106,471` independently recompressed `compress39` 39-step SHA-256 collisions, `2^23` forward draws per carrier-mode per replicate):
- **Simultaneous 15-Way Bonferroni (`alpha_total = 0.01`, `alpha_i = 0.01 / 15 = 0.0006667`, `df = 2,047`, `t = 3.213139`):** Combining the `2` distribution-free `A.1` Maurer-Pontil yield bounds (`1495.825562 > 1495.825`, `1494.538607 > 1494.538`) with all **`13` matched `n = 2,048` 7-carrier SMC mode bounds** applies nominal 15-way Bonferroni (`alpha = 0.01/15` conditional on the fixed public-seed samples, `holdout_nonce = null`, disclosed in `H6`). Worst Tier-1 15-way Bonf Student-t LCB is `2^-74.32927` (`tid=0 mode=2`, mean `-74.32420`, `SE/mean = 0.0011`), and worst Tier-2 15-way Bonf Student-t LCB is `2^{-75.24240}` (`tid=3 mode=2`, mean `-75.23614`, `SE/mean = 0.0013`). We strictly price **`p_tail_T1_LB = 2^{-74.32927}`** and **`p_tail_T2_LB = 2^{-75.24240}`** (see Section 7.1 for the 100% distribution-free fixed-cap Maurer-Pontil sensitivity `U=(2^-72.5, 2^-73.5)`).

### 6.4 Theorem 4 (Conditional Two-Tier 1-Per-CV Fresh-Coin Success Bound Over `(\Omega, \Pr)`: `Pr[coll | H1..H6] >= 0.390005 >= 0.39`)

Let `(\Omega, \Pr)` denote strictly the fresh uniform random coins `(W_3..W_8)` in `P0b` and `B_0^{(w,j)} ~ U({0,1}^{512})` (`j = 1..M`, `M = 393,216`) in `P4` (nominal 15-way Bonferroni allowance in `H6` is kept strictly outside `(\Omega, \Pr)`). For a fixed Super-Window `w`, define `E_j` on the full-window execution without early-return on collision as the event that CV `j` emits its 1st verified good pair to `S13_good_pair_verify` before any of the 30 pooled hard caps aborts AND that pair completes via the 7 disjoint carriers to a full 39-step collision. Define **`E_j^{selfcap}`** as the isolated single-CV execution of `P4` (`S0_cv_setup..S13_good_pair_verify`, all 30 hard-cap and `blk`-header slack guards active, 1st-good-pair stop `goto done_cv;`) on `B_0^{(w,j)}` with all `31` counters initialized to `0`, and let `q_{self} := \Pr[E_1^{selfcap}]`.
1. **Deterministic Counter Monotonicity, Exact CV-1 Identity (`E_1 = E_1^{selfcap}`), & Independent Self-Capped Bound:** All 30 pooled window counters initialize to `0` at `cvi = 0`, are monotonically non-decreasing (`c_k++`), and are read ONLY in monotone `>=` abort checks (`goto end_window;`). Hence `(a)` `E_1 = E_1^{selfcap}` deterministically at `cvi = 0`, `(b)` `E_j \subseteq E_j^{selfcap}` pointwise for all `j = 1..M`, and `(c)` mutual independence of self-capped events gives `\Pr[E_i \cap E_j] <= q_{self}^2` unconditionally for all `1 <= i < j <= M`.
2. **Disclosed Premises `H1..H4` -> Sum & Two-Case Closure:** Under `H1`, `H2`, `H3-cap-and-pair-dependence`, and `H4`, non-aborted capped 1-per-CV emission yields expected collision count `\sum_{j=1}^M \Pr[E_j] >= S_LB = 1495.825 * 2^{-74.32927} + 1494.538 * 2^{-75.24240} = 9.647072281830e-20 = 2^{-63.1684707}`:
   - **Case A (`q_{self} >= 2^{-62}`):** By exact deterministic CV-1 identity `E_1 = E_1^{selfcap}`, `p_win >= \Pr[E_1] = q_{self} >= 2^{-62} >> S_LB` unconditionally.
   - **Case B (`q_{self} < 2^{-62}`):** Bonferroni over `M = 393,216` CVs gives `p_win >= \sum_{j=1}^M \Pr[E_j] - \sum_{1 <= i < j <= M} \Pr[E_i \cap E_j] >= S_LB - binom(393216, 2) * (2^{-62})^2 = S_LB - 3.6351e-27 = 9.647071918324e-20 = 2^{-63.1684708} = p_win_LB`.
3. **Fresh-Coin Amplification + `P0b` Deduction:** Executing all `G_WIN = ceil(0.49430590 / p_win_LB) = 5,123,895,621,553,239,660` (`2^{62.151947}`) independent fresh-coin 16x Super-Windows (`lam = G_WIN * p_win_LB = 0.49430590`) gives conditional fresh-coin success `>= 1 - e^{-lam} = 0.39000584`, minus explicit `eps_p0b = e^{-14} + e^{-2^{53}} <= 0.00000084` (`c* = 14` with `H_p0b = 647,335,231,050,556,853,786` and `T_max = 64,203*2^{54}` under `H5`) -> **`\Pr_{\Omega}[39\text{-step collision} \mid H_1..H_6] >= 0.390005 >= 0.39`**.

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All **six** modeling, dependence, and statistical premises (`H1`, `H2`, `H3`, `H4`, `H5`, `H6`) used in Theorem 4 are explicitly disclosed below and in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v3+T2 engine, the steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint in Section 3.1) is at least `p_tail_T1_LB = 2^{-74.32927}` for Tier-1 (`OLD3`) pairs and at least `p_tail_T2_LB = 2^{-75.24240}` for Tier-2 (`NEW6`) pairs. *Evidence:* Participant-reported 100% schedule-consistent n=2,048 13-cell single-shot & rotated 7-carrier SMC (`66,106,471` independently recompressed `compress39` verified 39-step SHA-256 collisions across all 7 matched modes at `np = 16,384`, `fwd = 2^23`, `0` schedule mismatches, `0` verification failures, `0` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.4}` / `2^{-75.4}` Standard-IV collisions lie outside bounded 20s organizer container runs (measured up to `2^23` trial probes); relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9` (`b_band = 5`) introduces no negative conditioning bias relative to uniform `F_9(W_9)`: across `n = 2,048` single-shot + rotated SMC replicates on ALL 13 `(tid, mode)` cells, Tier-1 Mode 1/2/3 (`-74.3242..-74.3203`, LCB `-74.3257`) and Tier-2 Mode 1/2 (`-75.2361..-75.2306`, LCB `-75.2424`) agree tightly with Mode 0 controls (`-74.3220..-74.3209` / `-75.2361..-75.2299`, LCB `-74.32927` / `-75.24240`), priced strictly below the lowest 15-way Bonf LCB (`2^{-74.32927}` / `2^{-75.24240}`).
3. **`H3-cap-and-pair-dependence` (score-critical):** Enforcing the `30` pooled shared per-window hard caps introduces no negative tail-probability conditioning bias on emitted good pairs relative to `H1`/`H2` (`sum_{j=1}^{393216} \Pr[E_j] >= S_LB`). Both Case A (`q_{self} >= 2^{-62}`, exact CV-1 identity `E_1 = E_1^{selfcap}`) and Case B (`q_{self} < 2^{-62}`, `\sum_{i<j} \Pr[E_i \cap E_j] <= \binom{393216}{2} (2^{-62})^2 = 2^{-87.83}`) close deterministically in Theorem 4. *Evidence:* `0 / 8,448` window aborts across `3.32B` uniform 16x CVs (`dev_513_768` + `val_10000_18191`, Appendix A.1), deterministic `cvi = 0` identity, and `r39-e2e-claw-kernel`. *Limitation:* Capped-window vs no-cap-tail non-bias is not directly testable at `2^{-74}` probability; Section 7.1 prices up to `-1.00` bit loss (`86.452822337405`).
4. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, expected counts of distinct CVs (out of `W_CV = 393,216` per 16x Super-Window, `<= 1` good pair/CV) emitting a verified 1st Tier-1 or Tier-2 good pair before hitting any of the 30 pooled caps are at least `mu_t1_LB = 1495.825` and `mu_t2_LB = 1494.538`. *Evidence:* Pre-declared held-out `n = 8,192` (`w = 10000..18191`, `3,221,225,472` uniform CVs) live capped benchmark (`0/8,192` aborts, `12,300,826` T1 + `12,289,671` T2 = `24,590,497` pairs, `0` vfails; 15-way Bonf MP-EB `1495.825562 > 1495.825` and `1494.538607 > 1494.538`, Appendix A.1) plus `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `3.22B` held-out uniform `B_0` CVs to exact uniform expectation over `{0,1}^{512}`.
5. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` `<= 2^{47}` ops at `sdiv64`, plus register-only nested-`u32` `P0b` direct `F8` (`9/16` acceptance) with `0` `u256` loop ops, `preproc_p0b_u32_ops = 247,515,117,405,807,111,043,808` at `add32 = 154`, `preproc_p0b_branch_if = 6,197,168,249,929,065,615,215` at `branch_if = 192`, `2 * 647,335,231,050,556,853,786 + 2` compressions, `preprocessing_log2 = 70.856052`) constructs and certifies `id=351` (`<= 512 B`) with `P0b` failure probability `<= 0.00000084` (`c* = 14`, deducted from `success_probability`). *Evidence:* Direct Mode-3 7-carrier SMC on `id=351` (`6,490,049` verified `compress39` collisions, `0` failures, LCB `512*2^{-74.32572} = 2^{-65.32572}`), plus exhaustive `1,152/1,152` direct-`F8` + `E_18` bijection proofs and `r39-algebra-and-id351`/`r39-smc-tail-probe`. *Limitation:* Full `P0a`/`P0b` executions exceed the bounded 20s container limit; `P0..P_cal` is `0.00414%` of `B_total`.
6. **`H6-statistical-lcb-validity` (score-critical exploratory premise):** Conditioning on the fixed public-seed held-out `8,192`-window (`3.22B` CVs, `A.1`) and embedded `26,624`-replicate `13`-cell exact-schedule SMC (`A.2`, audited in-package by `G.3`) datasets as representative samples of the frozen C implementations matching `P1..P4`, simultaneous 15-way Bonferroni (`alpha = 0.01/15`) Maurer-Pontil yield bounds (`1495.825`, `1494.538`) and Student-t (`df=2,047`, `SE/mean <= 0.0014`) tail LCBs provide nominal `alpha = 0.01/15` conditional intervals supporting `H1..H4` (explicitly NOT corrected for undeclared model/seed search given `holdout_nonce = null`). Section 7.1 verifies 100% distribution-free MP-EB sensitivity (`U=(2^-72.5, 2^-73.5)` -> `85.368656825300`).

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`85.417234172344`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_step49_w16x_clean`)** | Step-49 16x Clean `16x` (`-6.01B g/SW` branchless `S7_r0`/scalar cleanup, `CNB=27`, `30` caps) | **`85.417234172344`** | `0.000` |
| Immediate per-load branch | Add `equal1+branch_if` to every `25w/26w` `S8_S9` load (`47 * CAP_CLAW`/win) | `85.471059571578` | `+0.054` |
| Point-estimate `p_tail` | Use `n=2,048` worst-cell means (`2^-74.32421`, `2^-75.23614`) instead of 15-way Bonf LCBs | `85.411758305213` | `-0.005` |
| Distribution-free Hoeffding yield | Replace `A.1` MP-EB (`1495.825/1494.538`) with 15-way Hoeffding (`1462.527/1461.961`) | `85.449474324717` | `+0.032` |
| 100% Distribution-free MP-EB tail | Drop Student-t completely; use fixed-cap 15-way MP-EB `U=(2^-72.5, 2^-73.5)` -> `2^-74.28102/2^-75.19320` on `n=2,048` | `85.368656825300` | `-0.049` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `85.667224687452` | `+0.250` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `86.417204386886` | `+1.000` |

---
## 8. Prior Art & Lineage Attribution

This submission (`pkg_r39_coop8f0b_step49_w16x_clean`, **`85.417234172344`**) builds cleanly atop live accepted `#1` **`step22b_w16x (6f7b2fd0)`** (`-0.229858` vs `6f7b2fd0`, `-0.302471` vs `ed7f4629`), inheriting the `W_CV = 393,216` (`16x`) `38`-pooled-cap amortization (`B_win = 595,553,000,319` = `37,222,062,520/24k-eq`), re-derived `CNB=27` `n = 8,192` held-out 16x A.1 yield (`12,300,826`/`12,289,671`, `mu = (1495.825, 1494.538)`, offsets `645/659`, embedded in Appendix A.1 & audited in G.3), `n = 2,048` 13-cell 7-carrier SMC (`p_tail >= (2^{-74.32927}, 2^{-75.24240})`), and deterministic `E_1 = E_1^{selfcap}` Theorem 4 closure (`2^{-87.83}` Case-B):
0. **`6f7b2fd0` (`step22b_w8x`, Direct Accepted `#1` Parent):** Inherits the verified `25x10b` zero-RAM `u_tab` + 20-gate thermometer and `38`-pooled `16x` cap framework, while re-deriving `CNB=27` (`27` `K4_Q_11` blocks) caps via `P_cal`, held-out `n = 8,192` `A.1` (`12,300,826`/`12,289,671`, `mu = (1495.825, 1494.538)`, offsets `645/659`, SHA-256 `c5c30e1e...`), `CNB=27` `verify_e2e_claw_kernel.py`, and RTX 3090 `smc20_gpu` `A.2` (`26,624` reps, `np = 16,384`, `fwd = 2^{23}`, `66,106,471` verified collisions, SHA-256 `d0d94dfd...`).
1. **`2f959905` (Upstream Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `8,192`-Window (`3,221,225,472` Uniform `B_0` CVs, `W_CV = 393,216`) Two-Tier 1-Per-CV Counts (`win_id = 10000..18191`)

Pre-declared contiguous range `win_id = 10000..18191` (`n = 8,192` windows × `393,216` CVs = `3,221,225,472` fresh uniform `B_0` CVs, `<= 1` good pair/CV, `0 / 8,192` cap overflows across all 30 pooled hard caps, `0 / 24,590,497` vfails):
- **Tier-1 (`OLD3`, `B = 1766`, offset `1349`):** Sum = `12,300,826`, mean = `1501.565674`, unbiased SD = `38.730165`, max = `1645`, MP-EB LCB = `1495.825562` (Hoeffding `1462.526691`).
- **Tier-2 (`NEW6`, `B = 1730`, offset `1327`):** Sum = `12,289,671`, mean = `1500.203979`, unbiased SD = `38.896807`, max = `1639`, MP-EB LCB = `1494.538607` (Hoeffding `1461.960808`).
- Exact `32,768`-byte packed shifted-`uint16` payload (`>8192H || >8192H`, `32,768`-byte, `(t1_vec[0..8191] - 1349) || (t2_vec[0..8191] - 1327)`, SHA-256 `8df836ac9c73390d17060dbb5ced4dfce1f650445f29bb6c39b751cf04549e1d`, compressed via `zlib(level=9) + base85`, audited in Appendix G.3 `A.1 YIELD AUDIT OK 8192 windows`):

```text
YIELD_A1_B85_ZLIB_BEGIN
c-k$!2Y8=XmfrWl@y46j>%^%WJBjT$aqMLM*jYQ<?0q)7J7qO9s-s3xq9ju61RGdDkOV;jAbRh;_uhN&1VE5r??t3YN}@)TD9va`JDcD8lEeezUv4?=-h1w8Ul0|<1~I
`*&=Wl1cQF_W8iLi}a4;A|2d9G2U?fNk@`I}2l^{Hr3=RbQg7~00xDoUR7iqa8sGxsd&>pk|Yl5E!Nx@$Q+k*O_HFz=T4$^|}g3WweAACcvfgqDH;}|0%xE1UPZU+m&b
kG)j95m9tJm?Cp@a+cX>Ip^}H8Cgyn$jRD$O`KCESb4a@VY;^%HM>bi8<d7b_Kn`eqIj;wX}YRzsDFWijhtPe+DcmL2ghP6a-^IO>i%G%%>5+odrxg`K_XNMev{a|A+K
^OwSU2GU@Yw2VVup!M>Uv6~Qu4KjiZt1LX|3ywCq{f<qCI-lN5?;7D+e?{evp$>>EvF?hWZWI%&baM=Y03BXYloM-lZU_2d!1-pYS!AV{xfz#z+Hdx~OLqM9zNX1Y&2H
JHp+dl{*`5PLXg<3Jdn#^eL2LCU3pJmj`;CdV=%7XQbdK=h2Vx+d<67)G5q{5r3;0!nn!{O%OGax+<FVY$53KS@Xhl4=Y3BT%r>HDA%TwjNZS>TcnM2mdV0UfgVG#Bbb
(&}~KjEA;w1Y7An$XMw>ksj=2zA`XbpmjE5WI(xP#@PgoGJ=;Gr9Sw>AP2k>pvgS&_Xj_R0{u{>2o8?(eJ;IYgAZvD%O^*IDWu~nnB>!M4Q-Euc{Uin0#4QZp8`BNa6F
AUGJ&TX2p5At4GDo7d!cP4JtKo3!1n^+ETB&&u-}FYwaD~UBr6=*2!~=rQ0^e}*702wJr6+ZG32C*vGd)l$FJ&x6?*)HmaXvM{{ypgj5Uiqw9?`~@_HRqXoR;djM&6_8
i%9Dpi>^$l+q^&XcFMmH$fkiEatOR`o_>FKKK;=3et8c6b<cjS&hk1Fqt;#Krzio?=fB@(s~)pBopU>bc*%|f)Dt#o>y~xzmwj@tfNY>m}8!U^zKD+2BB&?v>f2?j$i`
Wui(`ytknZh@({T7GD;>h#+g?e7{47TqQNmfSj);U1A`ZVEFQ@^0Zn3nDVf=X?=(1Fg32F2#Vueq!>bhJs}8t+1Rne7w}c!`0pSqsc0s?ykiW;QX^guyc!BTY`Pm4KYI
&cCJVf$Y9Qee5NiidIdyFHj?>&riDtH?yD@8IIz;hf(dg%W%W*!9RB5+IsvIV5#ChZrXz(#tV3EpA`QTA2l8H65d*w^xzrIGn!n74>kbsnjW0j^5uGRW-nP^*dgGgwdM
%+&_m#o)1qcNc&m4!mZA>%o2IOa#JQJ{bY~m|#29J&H^m;dK!l%mRYl&}t(TsAZf#Vdha}c@Lv+0PfvDTFn|g#N02ykyUVd$nP%3$Y<1(;CqhQyMea|$Y!8{U@Tx&Ch>
POGSUVIu7P(37^N_B1l&mlhXQy~%D2Byk9x1ET1E<GrUvK{3MWdC&-3gTXW@Jn{f;6r>%HsF(JGQPu@AZ)qyKrn*}<rJNK8IlnT8IV=u-k;`hjje-(3gl4tnoK(iXv~i
ZyVUQ=q^U+Q#3j$p1-3o1=d$l-b9tw?h64pc`PFyo6kxVALLd4l{pJ@JrfipM3`y`oMG(qb7o58@TR;E|p&OF<t?8k=(n;-;bFw70M?e8>gU95;W*!?mDP@9SWWRmICN
jjD$}ydKz;tASK7astSsK$cX!pg*dn{24)B7sdK9r-Zch)&dm8pgs686xO2c`nRzmy!aQ)b@M$#iJOu{-9*nw?h_%2o4vd$f>ksIi2MtazdNouy42Dxk#1b<|KF_mKTj
59vSSPUqo@NI+3&cmkHJR^p0)EZBZ!w?R6nJM$g&Gy?ZdpK@0!{P1VmiSw9-1W4x{DSyUc*_O@Y<JNX4D>NPzqH)XQov6)(c!Y^sS^{F47srr`w@S3~+S9oiuP;fFk9*
s%8EvuhVu`Mj<@@j9EIt?idiyu|5s~Un4V(Gh!kw*D!7w6v?snaEe#IM~~N`bRrTQ2mRJV0qtkyd{+u?ZM0tj?|H^;;H*vo`gwk1XkUvo{YO53gZYj_$9CGkh-MN8%n?
Apn=@!9v-CijsNgl=Nu_;0R4AqYQReIi<~N~z4Ulbw?>b?(0bL@P)IjS4^sWcy6!_HyBp<Rmvv~gnvt37mdRY;*wEvXxV}PU{7^J0KfYTZD{~IJ!E8qt}5W{Z|w9%f@1
of)n`WD)EK<UlMStac@LETtZ@-C#elb>yTA5ZIMB=iuHm1wDv{MUg^6ZD@!(yD;<eZEZ#{uOk~VV+T>b3Ib=E^YTfy~rRp<iBNvt-;?0kHESmc;cOF5XxNugT3@9Vw97
>R>t2qfME$p&(os}h+2SriqBtz&rOV<giJ(v50qxO3kWu`r|O(o$GnYvR}3$DX;+AZPtZad$R21s1AMdIf$E_}C39RvvWkJAl$rKf-sj-rLpT>n@9yA_p<FEUwL_y(By
a&~iba1}2W%O@vjkUDX&Hr_-2|Fk=+KHx%`nziK(L4LmO=t{=Wy0(I{zQ@J~GUl2|gkFkf>K#6PJ+pR_M?M-u3i|MvAX8-Y_!r7Eo6~{g0tn5B)}f``K#W1Z=`G9csLc
?llBQrJHo4Cs#9eCNT6d?l|LRK%rCcrHxT`LBGfJ`Z1EYff0UTjWG(2CBva`MlMHtxd-Q^#m+Os2jI7ck()W2vc0B?;8+hQ`aFN*k@sjmX$7`!-tXh}50K1MWIETF*E3
53`{za8PcU8%@T3Ao1#^|MN6j;HH}h}h6KOoJL6fc4`gP*vu^Kwy)Ex6h`{XzY#7WQ@Z7}4wtZ`jnyii~pKt8qi%rHs<D`hu3@#|1#3-9uQq?gkn32HaOp-s#-&Z`up{
R6(+28EiKzmHksp~rY|j?wG+{%1asQh=g2_<x|8PJ&*b$z{F_{?7ycm*G)6G|_3P6Kuq%@P1_XQ|LVE^)-MV@o#|j7+4ho=|eah%C`sT8O5h*^jL-KnP9X9ilZHe{O7E
d2`GOQXxAWpHNJgZq17TVEcwK2g|oNd)*8ml0G48O#t1mM6AnE9o-*X_6gajqZZoU#2f@FF`~A$ilUAu<TtvSU%rO8pwX<h2{-)p{=i>rUg|RDjK%rE|UuFKieAmnFJ_
|Idj2I6T-SkLjCn*K@V&1ib^Axn{KuR|<do$l;gXu0HD?_?IrhPKBNcKLKLyO(Cs0YS%aCkQ(>9jAW?{TpGl6S|Td;zO;h_$cVO*i;f^H-;KB9M##bro89TFCzhWTnvM
*={=stOw}ZN&8V?4MXzsfLm*6Eu(6eevw_N+j{U2V~0YAB>HOa5IxhO!2#yd3O&UqYv5}Xt2UF}Zxnbxgf4rKs$|Z9eqb+$yMv5z9{lI62}W8g`V3C(p~n$+lVNx=fSh
(hpB=tM4l&9S^a=y=gK#Dc30!8J7SCG`on~k`#V2)qHwBLyfGflLUp?cMGIA|klulm?7Wwd@jJ8|Be<!mXrtNXy?x61r@O_`<_j5Q?&9@i%|3##DKhUlqD;>d~26G|51
2<EF{yG$szEcJ?)6i=Rb4uRdhc+p|8x1T4(E2FU{FqN}LCt+|c@1l!8Ek*d+~Kqh_0D&m)9DS)2%UF2&zo2WS$ua4?tBgG&CD7>y8-rrVklk<eD(DH1E6XLyL2cL4HR3
MtqqEQ1jH>+M^d&77y8gUBN?q487=Zzw3R*lve(K1T1-OqJ*>w$X5Ru%Z!yj;@VUayvgGq)j{Yx$c^7}Tf$<^6h^NQr%vZrGd;m71z&}o}I$*iM{I|S2buv~oSVVKSiY
r6x@U8HE5!g5KdJg=Opxz;{n1%zn@MaMhI-uYQW~*cV4(q=Mk?bwB?}2s$jPWTvxCHk%c*pBN#$$mogK<8f%`E(x1>P!t2Cd000KpKSrqQkjx-HW)3@m=cw^d-e4Lq*_
=OT0oLmMf!-YL0|{8Ru_j&IH}(5!;<s2k~-LFTJ~V+6>g4`u*wE%aQE)V~E>wX{6M>2Zh_MU3zT(A6<-gLkP}*82~^UhDg9Q>TUR-{S;Y;9U~^G8y|D@0g+16&vZfWX(
-l)lY1N&`s?qFt3LfN5CN2)|VXP7z-37^c$v4EYx_>7JzW@TSEVMO7CXgWg{U!4E`cGz*&2cF)s4ib|g?5)}-$av)&2opvT8Z!4cm!XIVGz0I|-Gc4%_Ty1I0#v&{4=|
Iaddi=nv$6xs0eVDM|;$O6mnz-TL@HuJNW&qjRjiGp**$lg6>`YYzszVu_LS8n~k2->d!FIfd@m{Brxff>r6^8~+zP%#w_mxTN_Jb!~Z$C1iYv`Y_u7dXO!EdvUMvQCR
R#qy!WhxBgn-J%(uw!qVBPPre^x|sPQfI5LwBNPb`=MDg&=HG~1$I^bA&$wrrUp8EO!rvzF*y0nT6u5JdtX$TfY!1CpvlhwP4YsAwOS;}!`qq1|)&3-nX^1`j3;M+HNi
OZ~a6YA2mJb8L-!k$I@4{JdT(-e?dAEhu+K(%&H|=M=OtB9y0Mlll$kog%$PdA3t@$kLQ8~;PYQ6Xz*v!%@5lF_EHyOx_=v@h2lb}#MJ$r*cLKFEpD=-g^HAA6NcCJ{c
o6Prudn2<Z!J!`HaTO_VXNLFq?c)Dgujvlv%Yt^|`wY+~vb%O6Q%&^Q3qAw<j)DJeDE}tXuluv?VH>SqrGn=K@Lp%X-oi|q8A&(9EY7VnP_u>c-vK-AM3am?$Jph*|D^
z770@<8t#yp76(k#I1Y?dM&yw|8Mv}Id@7vTcJ7N{zBzhOv!T52Evzt#d>7hHRxV!_3>;$(7AUb3FSp@G2d3BE2+N^tRXVgVxBnkRIKpJOhvj7xbj8NutPu$TRF`rX+i
8<0~aSR!J*Y~ytD7g&3%HhUVs3!YRLhvnPoC5lITD8-v1?Y?6ZY_IjEYv#d9aS3rb;gaMbqpg&W<%juge|3Cu+ma&%P4?qZv%<+lsmM$58a#Ke+(4e3}?oJzXXd7^b&?
$mW(py$g+jF8LF>Bku=~M1(OoEc)_~WPF9-kEl+^2o3X^_bk3FcxV_hLi@y#nBN*W)tk-Jb*v7bBwC#g-`+?(6k+&=$D1i!5U|;TC;7xuj+36zLBf8Pu`}n+-7KfN!ns
KA$Tz0iEX5Y{29;7l4366y~amYm#5<1Pu`*}BG{pO0bpd`4H0#!SK`wj4!gaW#)Hvrifl9Ug3Hqx&FN~G|e@Tua{Q?{4RLOt0E3z+dJt2)~&So>cgc%A{npVG3@dUFh8
G_z*v8Q~zG??Zpd_ie3-J*ma#t9JV~-z4_=27btz^|*E87<ilne&xVghOGSz4A&u#=}2f38h~V~7zpx!;1HZDwN>E--WTv`H&{vANP<)4w0^@k+Jp4G2n{zg-#kCFd{@
kG5)fxYy93NV#p}m#I}dtA@o51gwX;roplThzv9^a!^7$k*Dn;Xnx5PZLU3I|s&SqN5ioI$pbrNm!eJ6O6`E?hZu(rK{k#zIl>^-9c2<v@f)bi5_ZPxL=kN1+pI(jz;$
3p%WdUQeUO5eLj*xxHyuZ2E~(xFx|t0kEmP@OI47x`3L<S=jx+SmDRukWoTtiC_tSC+P&w5eyD1Y46Tfjg8F`2#-Dnbl6;8pcZpf()?Og-m_H`y=qXlac#4QC{GE9n|U
sqicLJ1jaS+GaTG|fUl7m;(S8a*e~!B_!hDg)PqwSu%wxiVT{p0s{$~T9IT_Y?AH5fz1zN!aMth^e!^&X8VZhBFZ>C!gmSm41R~jyANbR3TT(Ca={!^~2MfWk)}miD<L
eYS0=Cn%t$;U@tz>I=Z-RBGZNcOABP23{Y=8Z<Icdv52dz?&+c@7E!tBMW^zL1PcB8vh7h~$yzMK8#Ro|Z_(YouLVU8WP5!_?GgGfoN?QL~XQ|naryMD`D1C$F#b7^Fk
xJmCWU`>N&|Ah4*8%B~j_$o4+N?YlWk@hNN^WAMQ+hkjPbjaUl#CMU-THl90_3pkNUhcJyraM{;v+K^BK>wey>tr$KIa>oxBi+%^u^DQ-%==-!DPXtlV%5o>{t((qa#o
qUm)19dv6S~+><SxfZT%Olh#0Ufr^hzm`L#=F=TC!%gN#}R#2Ls%4eht{$w}xdyW45|R#up$8SZD;+j5*fdF(;*NsYs)OV(G5yj$&Mh5Re#K15$xm<9C)_&mV>i$3YMv
a^griM7DF&bLchf2I2!gKs6^{Wg@?%lum5t<3ZjUhf3HYQ}2??mbX&7W%f@OEQY(Rer;t`ozg$gnY2keJK(wnwc|}(VA>C&10?|aI1zH!{{9cd=>QA#C}-9ti`nGg7f=
>h>(8<7O#PGxo-@qP@t6F@}W%d6NA*e&nipg^TXy$I%B>M6q}H?y|x(i0^>L%H+m(#Ov?hFlXGAaWovdLR4fLfcWp->0;>|A8==s0z<$<ITcD%Sqz7zsYhc99aHx@9Tk
Ll_03BtYl|4W<p=9XRz)ro7y(fv$wJUTZPkq4oCjY;VT<e5*n~`*m)Z4bR1)00T95J-bf|}AC<b@hRvgdg(k8d4gS25>{_Lmm;B#yIXC)}3gP9QtNtK+m@fkwYgp98>@
%T87YehFA)W#jz@nrC~r*#a+Qjn4KRV}(8R8dU27o@Ck|vd1kSYK{TpEU+g*<u}>uvV4*@GFKt9YUj>}s&lr0d<BPedylisrU6@_HJs#-e_)HDtezM7wvsXXkhujQ)lT
%TJuNR{_ek|V*-h_0)>@tK1TkP%0)6t4;%?v`We1i;ztb>jhpe(6TzibP;Wz9z-4Bi%!L%QaWy4jii2=^3GR7QXyc51TS3#o_wjTTpx#?%j2>6y|`&=Iw{3U#<rp<9$p
8)Pc%Teod%4nxO;?=%^`KNrVZt%BV_6{B8eKs7Be|Cto-~cizOV}--m~q=J%$VpkP!81_%nd=X!M6V6^!pWb>f~J$-(Ry$Zv?0le8MeT*UtA{VFaFJ1JgJ%Q^W2hOG7<
>k3-!yVA7o`2R?P${_wTwHO(AVoZ-6Z?`NEO`1dX&&BD2paO5Lq)QwH@KZb-I#aDcV{*AUV)>sovg4RQ{C}9-&J);<<fmueGbr`u%L_!YP*LsQ1>g}VKr}2HuqikzGr_
VAFCPT@$py@C$<p7&(4Qp)K3`5_{^9~~~MHlPqJwBUdloxETZ=mG~?;$Pp-iFmuw+Y2O+(MET8DG1|>+~JQS0S0o;geWyey`Y?BOk>{zL8ft2fXX;_bLL{PNZOg&#D<)
R*`TdHih*+##pjeK7rmTyzYjBMLz3Gp_8ocG0d0F=!J}s=h%pL^L8CGX?N6aTMBQdXqgRVa&1f82fyZ-Pm=#KeG-}ZI4uv`e;mPhdEgvM?_&Diq_1wtZQL0bydtHyR@<
+0%r^vC@_tC0gM8YAMQ#kvONZa)m=AfWW9&8EZtqh*{r`eKi|jGtWCY`+GkdJzyTJO`!d+ku&{x9!1Zz__Y`-aF#3A6>2K7>HSKP#?f6Uo&2#Ph?($~qS(y59~fiC_(M
awUr+hBLY&+Ycm{uJJBr?s?O`R1zarQ1&X!@lv&*(%oI6Ya1)r>_Ca0bX4L`+2B5N{d8r>oJZk>=$#uT1)$QaH!-rANh*2?Vv39XFw{w`T%rPtWK`|cd_)0^l4laD5_^
0lDNSUEqkHTd(ffS@hKk|q6S`t(c=R?&E%ad^15$i@}nr41I)h6=dsLs)0+EN&o!%PPTqIm_|K54t;Ei30n-w&C`7X4dAvZI1kRN-V4pxn8i1}588`{PyO{L>(zhF&s*
$@bjF<*I2WXodBw)`jwk9qwWiuQ}fE&rYN@3mZ13URcVyw~aWOhk+tWWR>s9R*8S~H)^?$=|F&S5BYl=hOJ2FI3^)4s*`=xlm5((+y47wvKwQ?}Cg97pm?zT3>0lis1X
+M@8+P^1@5O#op9^R)YBorfIWq2&d*62bhZ92c_6Jb&)>u-oxRCusL2bR7-;FW<Cs82uQ%Hvx4x(4TuQ)mx#5PMV$eh#UfvTCf^MMhBTM8K|f1W8MxA(v90IjG4)dq4v
hfj~`{5L9Tss-Eix$_3u55nGVFWSk=OjiD|T|S<7mI_n{U?33Q_6HZr<&m^?J51Y6PNf6^(WTexCv!lBd_YXkTAqyq@Yk)7+%VbFB^(5oQ@Oe(PWPeS7^$C?~wrV3_>W
_|rF5I&=DA#{?(UEb8Utm7W!)z8_Z6-}fFDQN_e)`e5y|06K#1%njmS7|%QJ@h_FcabePQC@q|K$YtgN)aCue3F9BpqtZr^EuvklospgMci>39orDWdQPyGQvlW-NW)R
zbY-*6W>(Q@zkM;fE53x}rbDMajPeD$MLN4xgIm-A<w4fN2=tI=_W*dw4)nX;p%lFl1%+3*Wy|Mw49Q9X%F^f22;cMR0sDDFpL2HwDN{trPAHu~-+jR+v?;UgvzQTk;D
@3^I=D%E$_}^?@^`>xBe2cdL$T4P^lk8&LXT>K4h^jTMf>yq+}7+XP^`swDtSJn?~FmKeU6T5wa+V`{jnM<)PsX!0OxrvZTWTHf50v)8?vm5+17{hSpySrI1vmEfq6N*
`JDIdX-00deld&0L|ZotWnbtA&T@H)Xx|F7()nb0&?-u|P9WP%h5ZYuQ0i@@Tr%(xlsMvuvVEMN;b1reZLc#z2CrX7KIWKhh0zv}mwU+bBWC^*nn;7r<eYDXavJL>^l7
tv*Dz`#P;Y?Z#f&fkbh2(%fn^^w`UTLJgXwYp4$*7GQ8^pvlWW^qEbTTh&Q_pG=UpV<v;%tupT-lJs3^$WK7D$iMhg9p!ihz2-r#5&#hD#PP9l+vTJQdu*0*zkT`?Nj=
(fX1eI2qR%k>60Q^jYM$aoF!TjBEij<8Jj?Y*AeOKaf`ul4u%<{<OPQhI~WtFVJBI^=!UMhj5rJ~0m`wTmP{Q$>^|0fl@`idfLz(gig-tmW*YT{r$4d9DYMfDhnmE6{a
#e;Q<U$k%chC=?-50)3ktQ`N!AB7fX7-BEV@X4|SV6*m*|-*|6ovpp;q>TLk8RmS;{&vecn0ou=js=<*Ty8ZPt;w2>VU-Rt{pAON!iQO)V@mrxu40c4tYHbCU4T^mL(`
x>%MfP{uo1Op<j`9B%Tb2?TE5^}9Y4$Xw!dYoYT5)TAd%4Ou5pXxdXYMBEdjPKCaOE{%+)BGq<m@ng!=X(VpXxlVXJnmn-AG0;-2DSv?tY(7dmPs%&8y9})G2!eo>?-b
KU5<p>Gn1igZC7aPGiSR<~w;kW|?=V?+d-)_WRbK;~o2=+gt=#9kE8ckr`yudIt%McWiD8+)uElGS#t(uR6jk%KQvPK4*QOX`$tDbQan0#(`tdo*?NTf5_}PQ1BKUjdn
a}E!boN;R^GgV$F{rZ3p=O9cF5A)YW!q{cL?^BXx&;t2^sExuS$*NqB;sJ_Uxi8Fjb4=pD=-W{c1Uw9Q1{*mX{w_HDBP%~3Y1Dr9jASaaY=xTEnT53<Wk_ikn8M8|qXf
^#pFJi*Q>tu_MLJ<3U3$~T*^)%1DgEWm*Vq`u!8;u%KR&ii#<VKY8Knpsuyoi5n^pJZQp4KiE_y=!S(j<j4t!p``#l7^eew~egiROVg_?%B-q0ev#Sbe>a1@sziL`YJy
id@2oM8Tf>48Z^xEt^EQ}pJG3Yvwh$S6pKTqj<BEaW6Z<$pVo20eC!C>DRV)qF4OzlamO1f+W9oFXMmmJB4x`w!ne9Jzsv6l<g3#6&2dIK%bJtzsGnX}fatjO^o@*O1a
^tGQGFBqZ|t4%w3FZeBcMpN*Xj3xHO&z@anO7n-@eVLN#IluJ{Rb}$_&|#!a2&w%|Lg|KK2UJJe|>|xQ(B+XEe^<$&1Knl<#z5;C2An>PAlEY!7@B?o3*<9$_qbT^>P~
%hnZ>?PV$CGu;u=!K#QAc#D}UnX#4c<S|(Xzjp<F#HJPkZ9iCK0!IO3Rr;*F!KeG6z+rp&wPP$mu`t^~6^)*UY)|q{kK^{196_>T`&ecW1pgKo6rm}PR4F(mFw!nsUVt
j{$F4x7P}<6qo&h`^aB>i7?&Vz;R80bkm%&(fm<+Hz2_5z`qa@^0$HH|$*%@Hj0M#deX3o3rF7IG(n`?gnz2fP$4Q=8in5Wqnx7(g3!5#*6>v`SAc%|ScUfu!c93t2j8
F`mI(!J0p3Eg15Bl_0xw;BC8%UVLB<KGlVaK$nC=}49Kzu&-Zc`1jzLuK>rByh-cD*sv=D{{SUOhw-D6+16qX`}C9JE7kV=9Ye;sG<MBz8(hT$87CCY(Gnl<5{}F`XDq
o4PDPN&zp>#h_Ck~pC~qc2IxPs2H($I6^`XQg6{MWq0l7I|IGH~alSif`_3uo9SIM5Z1YZaMnkG?$rZjs$X@h<BNY|%-Qftkml$h_k@q{6Khge>F(B-Oj@yB^j8}V^|0
z6phnXUv<&7YYb4xL}(ue<uPh_jpP4*(xsABv&&i*JkRga9w@3sWh%J}`vmd*~Se+jJ8*mbMCuPaXULtDS2*}=63$U>CE-L)7gdPJ)XV5kAB?`_|g=k^qkF95?0sFdtT
U&Tcw(^pYS`+!fj$qL6J$Qtu1pI)=iRJu{Q@4pfDx%V?~hy73C@bDlIy~e1~wykUek~Q`RYVW`3(<9Q}_94eK<TzTp1%8x*MTBkVZScGb2)}?s>DEW35q##D-5%Ozvg$
j1cX=0DD?TK~K7H966fq?q-XKsZo1~dmKZkb{z|#p|k{GwdcYb-EPr|PhW-j6HOJ4P|@h02WJjvbb?}KeU_{fS8?&zKwXPi8<=4}SnT2}N8cK4n1{obo9&T%*^^!bss^
F`WAau?yHEG_4O;T|il$~U)@w&DDoQTGB*rSFr9af*in8`w3a`O5#Y!TypiIC7f3Yag>HZ{d*7tavbg-I2X1aO=45Ama5S{{9;7rP%^4c`5?eSAbv@xIeZ(Qg*opTgy7
U=M_P*2;OUdt9Wi%|A4(Io<4sFjMa|zuQ2D*=~-xt@SoZTSc*>61uoa<cM3V!4s1wi$ls+!w0#Pj9jhH~%KsbtM5kG&+Ls@&OQriBQwc<;ZR0J2o2iVu!L~D5{jyo5C5
+t6E5(N&W}LgWt^I~~xk%Ly@fW@dh2wzrAm_s*YeZJo9-wQrH((F&E7C-_?<hwhjQGY_0wiOO>h884af}huEwATzH-UUK&|{~qF^ZVVv#u0_mb&D7K^E4?V#e7HyxNOD
X2eeL&9~MsJGgGFt-f_!a!l<sILohkgf_ZYg&|>mj*qHCRs?Ijqssrln%%thl@#{&DC9xjsog*#A5yXRLdD+PfVYYc&jVX=eJ8u(R!+sYn6HuX;()Hn@f?a18RYl(oP*
O~yk6(DQtZ{AITET6i9P0+?Nr|eWb+$_4tK%6#W6@7j=XDO#&GA5?1F!X!J^R?vd#Q0c3ef6NB_|G&zIQ;=a^lQ%(|(S!=-JuFZ6)B{J!g;ObU3-LNWPdvz+_$ArdAlX
c##D0vaVa60e$bK{)`A97CtLitW%xR=9r&{qh{&Bumi+T15awtGPZ$??`$o3Pw>bUAD{jI5uJy**MCK+w3#dt@A#()WEA(_-4H=hXZ`u$PT^N(FVtWQ9i08oXf8`KWsa
8v#tD1MEYNXQt!d>eQ<x0SGrSY+LInlZ`no4;I;0!YuL@M0Ldit$I|nV^~idkK(a8!F#a~%|B9Xa)N9Y-b+FqFTrp7aB$ArXC%QfU(D8^{ZSkz~J?;d!$sV8xrh`7c-u
8ag&Mq4U1Uq;qFI*h`%Y8RW@yR3z=YeUDHIP%x@Da3nXe&+xvRci~kZ4QEL1xhkUS_65>o#B83Y6)LwJKmb<UFVM>={15X!1@Tfw$Rkugd49)^{1}|3jo<AM{@f2cqEE
OOC>gKps;#J^wE4!o2S(MyiEYCC<}$&2eaNI_EIWw~9FAUD2UifFgrE=OaEHb@balM?h@h=DdNw9gMV&ejhVl2{2B>0cAw);asluU7^@f_J<8cs5MN*{}wXRPF`)d&oh
*n5?MDpn5!%J4&8E)@4J~X;<@C-*v1z|tDE3?40u}6o&OVXD$-#M{*^1xzLU9+GukJPfT=<2cpuo#vO-fhJ9jt(YuVm|5-7ROkz6`imYrKrZ)=%+R*GLe><EcsYw)SIu
5Lk+6;GF9DftiVTch+2<M$3+T*sWlj;(&vo}*Rgx~v6`mslk)gY6rPegb-5ffntKsng9z@wPdPkix4hzB^?r)F`t`vc{O}7V>+X&t*M`VV)15TN2|Pr~f4+p$NPe*j4+
Py8{aAw(y8^U$F$b&()w2q&V8O%@*#>j51)YVTK)~0A1r4xas`b#E;I~Li)VPzL)PiYd2cC;*R%#O%pVE%keZ@ZNsjB>hfKz1*U`MRVtYOmA&8njzk(qVlsUL4QHL#^3
4pgQtEXb?ej*_i`n+16*@CfvD?3Lj_F5^Hk39L2KBlf6Q0VrPgt=j^s1muGd+rJ1CD@Zo2?HQG1q{tBr&WSS?LZk^C$d`2Zk$_svkKMs}KBd@lIa7Jl}HC*!8wC?>0u2
cOb$mYzGo9{Xfj{UAv&s8qNou_z&PiHmgH<3tzD-Hrrp+4wu%NHjU2Cn_$!<>;%K`S{X4>_O6E`3CCzvh`;72kjZYcAE*kDv#oqTNxMmVHuv&#3J99n-IaS(V(fJb>1U
oH__LMK4gf<PnEwzv=e#2=E<Mk1yU8lt;OMItn6cS2?`C9qLb{kaml+crZ_<S9+;V2|BCoHp4nBlxwLmRjbu<tSI?_e4yoz`@#Qd39Q<O0m4Tb-d@fAN==cwca;7eny2
eg|dN>r5FV0~6TYuWK-f5>MJMfx=`r}WSQ_`AV2>QY)BhiZwwS)}^C@^=rjS~f%T3jQx=*8A32bD)y4gcV75n3<IW&<0miSqX}Q+QUyClw0-5-+*l7B4d;6<ePy}xmd5
#KY|_OHjw{`GmXRGNFh{`)ppML*V3x)*;}UD>wcspk9msVs<I!K?K9m&?4Pn*t9Z8yh~Gzo&Ur^XZtL@IMjQsR8gP#Xf=Xmu)_G-qHS*0W_pvm_E^(|!J^4tXzJY9Tq}
o~M(<t*xnXlX7)@G!m$e!~Kd%h=tu-zHa9nQyV2aia`jfO7Dw%W%URpwcZvyXBdks1nrs~wwN<C~DOKje!(U~gsyV<_V5rZapt+h-l;IFNeeNRhKWd{g15vy<>)2|N@5
Az3<w2R_o)y1nRq#n2;+@lHDa@4DBnJj?mWafv;s3D#K8_+}(q(HE@QQ2tjuUbr(O6(^bK2$XE-FkqXUEQeiS*TY;V7^?{Qi}_7wmVZxc<^JiGHEzE~3Y_fcZ#z;n09B
4yD$e?@E^k;b5KKAxFx?sXy^J{cJP%eGW}Qgj8AsS0W!)Em@0_!yLy@0Lw)hUf`C=&hGa#Gwr<0bS1orgvtp93zn}-<tH2l!be1qeziWsp9%$lK04HTDObrHDo9j~yR9
iWffLM*T}G3vN;%-X?wKQrk3kzHYkp7D%!i<Pj|v&gEfbuh+GUg3<?J@Dl>_E4VSR1shDf#L-ybHlpr2%OyE9EJ0a9P9?G$HZZEGfF)$_R)IQC&3)@_yj+t_%FJ)IucT
`P1!*92&#?%!BhCJ)q4+#manRkezMBmfdhB#>sBPuLw;+CfV#&l<;?I)+D<xhH3djgk%S4btOh^%uFqMkz7BRBv|OdvCV2UkZBCDAe*tcO1N;l}2LoXx^4<uI=Dc^*1-
FSKUk9!$j-rq^u+;aO9hPg&_SC+=Q_w_r5&5*rm_fRjvYyU?Q3(*9aNO4zG?5o;0+?28ZExk&S#tbR3~d^16TC#LXZhL6Q~nK9e*gsij@ka!5#rLWYs~$Zuz2)3&R~YQ
ih-w^F+!o)FrTiaS8330y{;BoD`IDec!n#i*=JGymw<km)-}Ap?L5H|KCiNssns_1>)@~Wn;zf453#Z*p;kFiKVY<YXnBj-FWI6g?dSpXzG+Y40N?dMkwT=m1sU#jM0z
&xD-Uy%{aB}g`v9Cwa$J$B7OX=b9}dDp{*c*69D7-TCUuMT6vrAYv(AwVuFcMLQ!Gy_(ywgGPU!NM?ZfM#mttq%rsdnL$1%9D&N3&zS~)Yk?Fb!Zzej>|J9OU9II@$bL
3_mzO~9W^NJgq-;m$GJXRfI64Rk687u{iR)9Nv6O_A2}!-UdTvCMfuu#>qe%-J?uGi3+<l%DfYJe8IIYu-mX-*C)X_Lt~&)^^wP-f=ddA+&;*PU&^F_$gyB2YMZ&&33+
1gu@i0>DGT8eI>{H@CtqV?KN$tZ--ZB0hG>$p7Y*IZ`t!y3cseU`wSuhv3!^B+h#A4ca~K!0M@4+y^$H*A{V2YSJ|9~Lr{6e())=ukqBVF=R1aM`tx|M6D{9$P^uREl!
0)KeQ6LX%sSdL9;~XF>#6UT-?5s$hLiGs$v!w>PUOO$FZi_A5gZ+~JcI1rv~^zJo^jhg>to8Z8|RY}>~fWkW$g!pkD&e_Fi!hyl2tv+QSPI**-0m8!%v`mll{)z?6-g7
0aR$`_a^Tq;Hz>7)_`k<Zpq+Q>Nti@X8Q<@ubEz7I@hGtIpe3Xd;gBU=aV|0fNwaOyxbm>OYG?v9HBr)toNd`j&hH2&R&DZmfhwEd$n@qo7g#@1YPW?H*F87g`$(TiDx
qZ4Q9J%ib!KQ3l<|t=sVuEvZ0PFe;?VKcbd;8oijU1`$*`X09Myn?T3+{1h3j%zLRuAtGnJSt~y>?_e149E&<)Iz##&BPFow1zBA7F1I|FXVyi&B^%up<{)sI#3yvnA0
-sXa{({wUg86%aB%77<)Lw){Mq2^yY3F__wyn<RdP^_{wPi1>rN==&8}d!_Ra#&2+N_6)cWu8NwxliEzH<nw=`8#bymbbrAvwPW$0R5uOT2u~vK`CLe1(<zH;i=DxBMl
rs^Z<(^ehC<2{>Np6J@}5tgl_c<SCy-Bdb&P7)CH-3s6KtgMR|<Ey10T{|Y`N@iWEfOUxlJ^#Cy6ah;hvj4^Jj*)sUag1wWz^5M%)k`I;UZG$~${bAYjJY+Q8&hnh=bK
0j&jN@TTm{Sp$gK+W^C&dkT)x^6M-#t2P$CQSz*rem=n74sJ`EieJNh%D!<n(9(p8dWVE6ztN`7y9WId*2jR-k0=|B=q4*nwP>Fh&=6kE3TrFxn_BKZ7&BhHi`2@LQa}
Rp%N5@{;RDptVtApUz49fn?v9=PWtP&LeGT&bFUDj*Azy-{-rWkblW~>~tLvMFvze=6Afl%l`4i`~I@e1I380b7tyM-^jm1vJ@Ru0w$^uq<EbKcDp{Hkfp80t1-v6*$<
Jblk^>6-UMe`+y;ir)(KU^Y1w|K^T45~ELjlJZ8xuDh4;d@^U$G^HJ%0p=N)_SscS<GuqVYp_d)PhJoz$zr7J2=e-Mlh+e3Pu*+v}qDg8y!m(pN|I0?sHPhi<`iLFpXb
DeS?rSi7wf$W0gKU?Uz1FfKhcG6cDky_m#GaYFhLl)h?bG@ZbXNW1{teZ6u@11LvR<f>q3GOA#ve|j!%|JWtiVCszWhka%g_~KHwW>8fo9;T!XEI1Zv$(*{Kj4hQgZA^
MvjfWB&<5SJ>>bH~s^7z5Wr*iP+b_Z6D>&b5Tg!FVEl~Xh)eUJ!;<Fvy-s;@!M&>`r3YcY#exIj_a8;hK8~i`%bLS{0+7eWoWULzNyYfn2g|D%2Z3d{H^4%WK^S!m3ep
@ECfps!_axt7wq2-b@XvTehDJOG^F>W~<yMVZ>ljih!-!`M20TbtZfN4i*LBo*$+P?ZI_R_<&c@Z4Ghf+^n)dgE`$o~$^m#j7AJ2!L`EEF$Kyan@Dx(-7Qd#ds-6nRzS
D2fT6{$s$M3Dv5=p_BjLVx(I^D?YbI`p>bmzQNq*plpe=n1;Zh+;;RBTbL{OZUu>(WPa6nSa3#iq;p}<LEUcea=mbEuf1zg;Qqby+UkMs0V{ou=#u{uyu+N$QtCMGc}F
5YK(qdwwqG%F1hZ)Oc*@SQ)Ax-+-+Mpj)l=J5zJasSyKh1FO6Q_f+wL9?2Jw8e9lGCjZbqXcjwRLAj*R;Pj;WSS4pOg-ff>gP9D`o3xu%yggj!tnqTG@HSDdlFjd!b#*
87&Vbr^btfpLx_E~l|1ZsL?r=X86>H>=RD8mRj0qrF1!9YCPmi6&qg=UZ8A!=17I7Bua3ZIc1Udz)3J$b<XVtL14`yz~(AoNb%iS!k02M+@PJ>f0RiDrrD^+8xun+g9g
uR2JbMG*>?5QDzmNRJlnf^BMNADB9hn&nNa{)M2@Nkuzh^HGovbt(Up)`~Gl*JM}WS-gX4{b)f%(wVTTcbiwhio9I`Gj@e@Ep$WNGZLFUlNh3hApV9XN|EI3HF>Ig7ly
jka(6X`|`xXlwK6iHFBy?=BhkS<dp919q)HrQl+_O`l#TC_7UHRg3$M;UNs(M^ONVm-#<h7r_()EVzC%S|MSy60?J5J=zavO<i<(+)S%KYqNE#hq=;wcJ=RL0mvR_O)T
Yxx@3$86O);#=v2Gbgf`S=Pc-upZ$@xAhaYnmppK>@wBX0vEwXyRB<6p?#HEcb&9<XfISc>YL6Z*C~;Xt-Y)mNH2oz7}S@2rr4UzqVpn>oSk(G3RZ9;EHY24>i`}E#}(
(4bOZ5K<me*p<LxQya?I6`^Sge{?$W`?x)V-9;SwbI01{pRCW=NM@=hYUEg;2dw)=&$Rv)^qMm4gi3@PR7tM*8H$bSapy7wzaA{Cn4Vyqc!h&n$`GG{hzS6PYMfN&Q4b
o-2UJkMod)b81A>w|X3U(;hh>*uP^{8K=$x(*lkKNp(p0P}w6)ZrKnRf+r1u^U;8Qvp}S$#O@;?eT5rSsYZgb$C^R`_^^wGLR+3Kb5*tL6SAlPr%|M*9ok2MTAUNu`<c
C9Cb6#YU_s|_n9lg=fGuNE9?4AW3N*=(q8t{wyzhm_U7Qow6nTfq1bxXTc5mdoN-5x(;VNhUxBLHd0LRZG<zsj18*%5DQkSaZIgMn2bEa|S8cr}I5f|%BC>XZO|NqmD`
`huv8yGPxJFy0^JCjxyJyfAqFYd@)2%xk#imTfXSdH5`_|^{Yq`pfG35N#RWMLS&^d5D1w}8|@>9&5vew*y63=QW)jE>A*0}@iz?kM-##rz6uekEzDSLB%!3_7{+8q5>
*b7>p$C9W*)Gq6Z!}dJwMRpZq_rUR<zXYm2$1LAvm+3+>G91mY0F=#)eaWYd@+G@~X$D$NTc%>6LxCf1>)DzAIdH7F-rzHBToJrS<#&P~s<KgQJL$EM--9F5jHb0a<lS
gD)LwF2;wsR|o4f=k!d=5f@jQne;aP~JDw5>9Ezd_7^I6u(IHTk`I%(V%7TriH;qxb8w&?f@*&3#78@u8=0;e;3)4RTjma>zKLalCVSPT3=iB)OUmILMU%=@0FJ4%=AH
6i~ia4R-ZF@F!B#-dOB$Bt*d3vI3=?aD;e%_vg&=d78Fu5}@KtU;b)U5Rp-{pcMaI7R<OS30@xT*L`y0l#aH<0PNOGu9nPMJhgO)lz@K6&5cdZI|R@<YXFfWsPA*p6Aw
9?m9)Pvb4p~KGnYYpJLCFC8Zsx)0ly1(vW{dpI-o3GT5Bt^K<r^J>@KGV9b5qMSta0T;Ovd-k#eN&e-pA)S0OCsbkXytl7&i`4_IakZ+CS2t5^7r^-Dmjx|2PnRO8vP;
UCFGyhj@Elg9U2`fW)!cO0zMx4uk35hu3OvYm8z>WECbclUyhE|I1mHjQ>F_6!4$UAAHn8a#pkj3z$oE@*&zOFRnA%`2svT51?5Brd)WT-O_z3$-G`-Nk1ilC(;e^*(R
4UVx^4&8n4+YyeH%C{X*wF740#uMM~K5*qh`4@&9w~_1H?qkz#2CAN5o^qg91aFn=XPjq@IP&o3;naEBi24V>_?+v34j?hNI89F4x_QPLO}RawieQulU)3!YXK=vz6vr
)LVf0tjSdVXupYhEV&#yXrvRNuadDf9d1BO7BQfbSzUX$Bdy~2GX7OfH2W@>UaNHO0&1eXCvm2H$Zh72@8yF^YL<xA(G!6;5#7O5ZjexT?oRc;Mqgh<9v&dOb6a~}Uko
c)-;a)#McAUf{z?=<bJIM0u<k6oaxboP&ZDyj})oU6ND6SRyFM(aXH2<q<on7#ZVG*WcE>TcZUvt7<{=yOKKO;^4>V;}xD*JhI~d(strzGb9r+u@dYf6^5l^MkY422>Z
~k-bK()>C_(G1Eo6&uEq8>a4@OlI~E<t5)!S>Kj6@Z%2~Z7Dq>PaTim(q4t)1XmN%%ihwL|b>C&jF*ia#@!+0oG)Pll<(s3fnVZl2Bd&R>Dq1m)P;YV8(C(ly<c}OpEj
?FJqldho5Bg?!+dJSsI4=9AG~#TZ&1-4D+qc&qSBbdh{DV5@H7Zvv-q{Ur+e;qF+C9x!r=ZoVKqLyB^<3AX!vU`dRr`HlFU5IQfP4z=cr6EggOX)!7^oG$tXfy9!FUCZ
WHbLGSF@EZXoYdw;JIq6N<OcG!wq`waP5L#-*IypQx$(^kr&n3Obhv+jj{44h1(PRe?DQ(!>$jJ30_0?qLw(fEyGbp4X)d|>U`&EZU$*cg>sx@Z3)kD6z8CKAL&88NVe
<`BVb2f2m7sdo;G_g72!MX7~TZ1t3+~7@LHaY2k`1N-(`TSsIM4j#nQZw6#X@FpXi#FmmNQP&c6IB_62^!Z@X_ws-+kQw3pyZm1{dI@;-szi;ViMD+!)v+(Fin>Pss#U
NPj|-mPQV@0YCCtK!rtde5*&^|G6sW-iq`Qx1r3>XXh2kSBZ5I^8&bwLhNrT8)Q-`)%+2L|g#F6-R#cK)G6L=c;tMY#*p<tt6VqnT|^BL3>=bH*vw4ZP~6-n_~-4t4A)
g)vAL&%A-qzI<3BYWbmUqh4zcRwtVD+N11D-v;ozpwoE6`>Zxm7&awAsCz}E$`NN7hNltq06xm-n^t`G^BWvr|K0}nt(#ntQ-nz|p@yUw)FJs8g9q*P8>2bmlJE|8_WB
<jod%>HuzUjKJC+tg1MlZh!pR(EWFZuOxWbuKkElh*$Mc+zWU0+T9gnr-6C)r~=z)*1uRMmvG6SRB`4xa}vg#7pPJwu-{!<Oav>u->Zc2}`3vgUms85m*(u5y=JLgFHw
Bdq$BI)i10NV5JD${hWUi+|)A5q*3*iw2?{Rkgr!tQ9L4vJ%P-La}GLVQI{k%Y2GF(`i<WY-A!`Cy`v;w{l&fAksc;?O1a@A!eO1rJNR7_%HG<6j;)nS@*1tS-<T!**-
zGfm5Dq7~HTeZMUm4l{21h!Q<9L^IY{$wT0F>PpOhKToKv3cy+?H>kd1|EXF?PEFjq6`}TTfSKL9evy)T-UU8zAS%K1RZ+njxHmVN!OL&`LJ7<Nf<}8Q&4?$bVzl95p&
N0Zwuhq@0vH(d>e`1Yz$W>XJ><{XM>&p6x2hy$ZZw5+Je-k-URl;42t@;Hsu2R!#&-!-nbt}PdxEI&c<G$^@3$8>nW*D1YZL0y;RGUGXm~7#5=>6^XaPGF>_?k0(M{QG
RaBNGAJqmfwZ!Wb(Cyp^xdE`8`33W&42d<;c(&LPvPS*QH({a^zEY-_Uw%k6~q`cv?a>d^BdSvG^+^obJe*t=QaGw8;Z3dUv%hTz5*7ZX&!R02emaMyvGW#iN#pL>)HS
N7mUgO)2k!go2S8Rb)O-4m9@3zF=1Hu%fPPO$CY<arC&sX&B;rBBn<d!Yu{nlQ)9NXS*&*GGA{WqZBm)4mZou^&~E_a>VGLNnG{|x>)97}&LlTp4)mN>?~jn^&CQaJ5A
gkfH10IRBED}VAS_;h&{DS~0lw{6w6xIp_Q-+ott;({xyq*||e=B4d${mEYfMWdrnwQjS~)cy}7vc?gOE%tl0gRNpM6u*!Meb(@~s;cUS`n_-1j~$D!i0*g}dfj$rYp-
h=DavfSz2ef}?$~eBZ|Z%>Z0o_X8+;3F^&VwZMXolwdczzvnC8saiE-I^rLx~Bul516+=Lfeqq<GV1E5MM-Eii0+Nvh`6We?DfRpMKmHO-)XY9|B(_%15wpXv*`Ltn<$
V;U6B%Jsbd@CIr@(Xw?zxyNGug^OxNLe^(_PeX5M>xDt1>vi%u{Y#w+&Um=bHsGA<2p0E>rVnxjw7NU+dgyK5+4PGk<OFuca{GR-^jXcLmkF4srbDIj<xFnlNCR)VZu?
K+u@L^?#<i3p6Z%EtBwWJPCsfMH`-EKV=cMeUa%e{u#;W$v|~d*fFiP^m!QX#x}JR*&{Z&YGdL@^{jlw<L-4$ppM3jlWg%4Mhp&NVyX_AxKEeLdu?gd@ha#O#)iI`lWC
FM!(mN&OzXO{sd^+yC`5oU6j__WQG$}qoQ{iYe@KvA(B>-8w<9|n8TVw@XD>*N9H)sdvufX#w-@a7C=1Y3a*wzv4Oo6M8wW@J^ORw!A55c<G*+j}M&$8wg;aImZ`$DhT
irVGs9A8?}CmglVZA*@F>Xw`-uKeyHKQZBn>wP8oeCu<j{8@X9<(b?MH+oI2Q*fcd^gYQw66(r5ihWYV%nR0dbTj@ET1+}aryM-Kf-YAWD+&BAJ40aJ@vk@hl!*!2weo
$t{k)RnZI0usXSBCyQ)oN)Bl>l7GR3=o*9|NQs^PBM%NL#FBm4Ocp!yg(te^oX4n&azs$Q7{?XPnqR}Rlw->(;4*{8r+NqSaE1blwUbymk6YjG#&4*3`0`T$7AptXF&s
_gbQYdIO&I}IkckhuxlBOgKUQaHNo-9XYBX*>C{Bm0!UtxULP=D+Nk@RxyUvv;F;*1r5(DXxs5+~{IkC#Go|4umVTIcxu{tWB!lo9uiX)n&O#k7Cx;KIgmkJM(OhBLUK
#`LC0q#dUk99Pe=7yU<;Bsz;7#nY2wm8hV~{T(@jrnY!KJNs+uKg7<mn!!-GxyTEAYT(c;{x#wL_R~EKe*X2yJ*R<EQdoRFI$<?#kvEMl=SlIM9?)nLQ(n<Vt<Rz6>W4
;3}JHK7=NvgW`8ql7#jW5@=dS@7E2u$W(8K4|`OM}VvidtZd%YIJ60pB4P9bvAxgkt9^?ROr6H1w^m)z{%Dyz}&*0TV^!wAnhUoUTS!_FQ31-Q})2c1pEGR73a)XV-u$
&)jlF7kM2NO{2JiR7Yc6a_*dJ7S<t$J+@k_^3@*XWE)hkc2>+e#<*)eOEpPHp_F#oPCvP2yRDoBjsn{5$}0u%z3F+>VLE;14Xq+AqYdS>Gp+hu5qZpUFUii*D4_Mv{nU
yFzBPn8-b`6eIgXtFnq7awHs)|JOJjY6aDt72TZ&JNC3t#>&(8p>a?$#H3Mc|#$k|&R;761NR=cyV_gmmfy?6ZNgC^Ivl4g6|KI2^1a~ie>cmYoLc&s|slA=%so$;^{c
vb5u+4Ue+ZH1e2_Ef)X^W}NJkj59q{x;(1q(NsAoB>0{(9AKiDr=6~ig?=cQ%;`*U~Ay@N64ipCGT}FXN0OT97mGsZSANAR@L1ZVoX&D>u@ELXU|QjW#vf^SM=!+d>rT
89R$vOSj2zV=g^>i5)TbW9OHlJbF|oXItqYR(R_{U_VSkgjkCY>yb<|m-m<mpq^lLF<u$$&1*I)04_}_`1y^RO^=(5Z(pq4+W4rWc_KFn*g=l}u{q2ILRp{}m_oO@aca
BpVa_&&KV_j7@aYije{tlYuq$0naDLCz2XBT*+v6^)97Wt_f!<+<<fjFF9{HinJT70JTdVd~tuG^xY!JsNTsm>#gc6Ga1>qF&?`4P7it;65I%U?LJvk^MI4NvwtKjUjZ
{X|x~4c_-gd3_%)lzD&I<2v)5j^94#IJ6vid)zDNv7-m`eFvK{y<-`1oW2wG(Y(m%bQP%xgS(l|ZBjkte8<XPvUWp0UdTUnq{)CikX6p({*;!<&M4mwR9ozMnTM*UZTC
Owom<{Y+3A~I|MEEV%=<2R7Ko=@|3tZre+GW>wgV<Pj!MtunFg9r+UKA*U9bn`5j<FR4rz~b4^^q9$U8{C?byYBmWwJv-*e6I6>js2-5798K_L(xW<3|XMnoZ2U_EK)U
2s{8*J0V7(mG~S<hd*vZy`_GB`Y|k+gv3@&ohX%UZST6lrZ{yumd~bX(aKabF);j<gRQ}M0?b-pA5O0-DzOi<y<;FDMeX+1tI?veNw?I-8yrH>w90d@9SA!+d-tS)fM^
`pZu*oIAN|El3=Z1(iI+VJDO(RPiMLBSnU~SS=@7NpQBJU*?Vjmw7ljhjUGQC;GpBMpE!DCjG4<FW%I2)zlum`_KoelGqgvY!x7{Bum@xys)o{#Z>a;$65Y*MtG55{;`
=y1sUpc$ahBN+l*e|%wf`!iz{kMziK{GYb#&WbIm=4QcjS75>xpb|mKRT;;dZ2*cElBh54vv5A?7;AcYmxn8)$q2&Ej^j79U5xD^Z?t&i*c7*3&*NxPpNq_!E6=inoVr
iSa*!PNhJh8{lPEt2s-XX?P!NOOMX__plwDhA)bnAM-P{I&1}8a=dOl(lzV7=%IZL57=vpov9}6H_BO3b=H#<k#K@jW{S1_xpVOEJ38|rD_xb`$?$hft}3)hUtGlsbJ7
)CZ#p|{0Y03E`+9m<19DTtC$C!)idmD{9&J0AmAT%Z^3oK)nCI%G-#F%Vm|04^E@Qz)Q4p$zd&%CfcH4*Mfj+?%bPmIp_u(0tbi{C$J8S8xpV4p`8nxPvu-h5(70z1S4
~O&w4?X{20SVdSe4jx^IBVNRxT~PfBYmo4OAIJy!Ean=CIbi({hS*;bLS0P^$L9#E_SYMpS?nDwxi#5l-~o}ct%`BX9{?3yB^gdpML48iY<N`!zpJ>Px1eK$7fxE3jMC
p-_K5}r|;cn-@5B(hA95)4C^Wy%g2H;Yw+IBI&L=6QOBwUGJs`7b=1<?2O^x|FylHxb3i-k6{mYv1K&;BLcU-PRNhL(jik}{y7P-wm$ntj8**$?Is19CPs<Iq`_=}(!q
5J>E2OU4Hg-uF>`3+&d+_IM0f|Lwl^cE6u&FxvcDQ~YXtMb`V9h`^b>%B5gXRs^+^;$QyoULeMfQzj=8K_3gEQo+U3o>Zf>-JJxpk3I_C?*=57~;)?q>zQ489ev&2o$R
RW~8kmW(n-UtD$lk{)|9n!r5MyTv)U(c<WjS=%?t8MnvLDavn_E$cmIR`i9Q;MeDSS-sEIK`473DUv6BJ$QFoL*8c_(=K4WY<t@w#<<{TzYWpun4dIu%k?&P^1ZaIWar
c0CDy9e`3N<v-(jDR?XHF)TfFp@Yd$f;9YI{{yJIR?<l7G$>6oJt+Z<Y~Gak2nLARX=F#R*<lqecI#r563b9EE>^v?nF7mT#gHT{!a$+pbiuPj%GYIf!BGS@$w1pg6d8
0#64dK!~_(AC!TWz(0H?wYF{bom(s51CU|-ac%(|A_XFT%*33|7)Sx6k{EOUK_dpEqiUZ+amD>7{2K0d8@7#^`Ui>DSO9Nf#kk#mSfi6RAa0GoWy~%em>>5&|UhgPMXh
L^E2Jmv47=S&n>{*VJ+%1F#omeN`6wnT|WV1%DLiI=KnnJ&iZ*T$*$<O6{$J_eajp<JjX8aTiyk_TqCWX&)>nD^Y@(nu+^F3%Ex&hda5R4v+Eit(&aKUT<2bt<ehqeeL
*&qN?XqU+)sfyYS|T62V5Ci)eRIUJj$+e)e+^1j;|kL2VAkQ;8;+`o~5cs({T4aR>(zr2+or6q*Er=Pf^+qM4z};rS!Vb`Q}sF$0KVQeBQ^;iv8Flek$51JN{EYk!gh4
s_eI#V1;MF&qa8#<a*(8^jY$gQ(|2`ej((yh-J_-0vgfGpPjPdex{+K#%g>*G;zi%LrL+C6ZQw{>2kx46&ZGpMW656ZP;c4XY|gv#@9Q*5#=f|@`NW6C9&U?<;RdYJ=5
S*xD(|&LZqKFwAtR+P~S$&tkug>pvcf9_$JGDnk&<e0bw|=rky2m)wKp%Sr;>|5_XecMXl&oq#A(_kh>Kqs7gC`pYK*(ex_ZF>u=OMA4yq9^3x5m{;xnUJzwb}u&4%ZD
Yy*#nPJ`bp!8y~$cHzH&R<kr#~ZAqF}V6ABbC^%u6#-D<&Dm3T6%7OIL_)h57vF02Q%K0bua8<t(|do@L}6r@}09(VlT8R5&ck>7EY5cN2rgnr?;}kl6(_aB;*vkLxK0
d3t*&J-dm2ns{!+S&+FaQ`ndre^yu-EEM@!3vmK+?{z&C8U9o*?$=OV;zIR=t#Sx!H_gvrgtRrnwt%EEe6<5JI)lY{RhniZ$cb!3?3igV(T6D$DBev8^Ydh%J@soZ^%y
r+~<%PV)3K;Y=1r@WtUtR;-J_@|LQk}_sgA;xl-hGASN7))COIZ?n<Pwk_u{Wc_u~enV-9yJU6xh3#;o2_MwkNhb3Tx1}qw~l?gP*|D3WZvwk+T9+O-{Rbu|0|z(4@!m
UF7J`7RNTWI;ObJmhDEb)OVdtqv)ms){M})u#=Tr$JbMi_BmVki0`y_ToGUSaD|Q(R}Jz}^rAFZ>bmcpN6!sxdA<haO;E+R5_oW&PcAY>x3%dKS7B5h%_ne1Pcf^pMe!
-Ovtd^wt%lC``DT*y@R$4@_BuG=4CE~EKh2DZV67}UJ*l<VQ2^(>e}9L}{Wg4lVo&y2IK9F=akjCHyVhB(El9_Z19_b9vT{_7=Ud+0VIS4=V`XEWfD2Dumw3?8mb%5Jd
tFF-oU*<0FgyE%eec75+SPh%G%1`aJ8gp*@Q%ESM4fmZ4^nDBU$!F+l|%Lzyl-GTzF~`2p(<yiclGja#__Um*b=vwb7hmOGUPhaveQqV3v<r9@{?uhzUrqtG}@D;eeh$
~BYWSL_jx~ix5BrL3zny7zW<DI&-3}a9#fh7dSc`i$2+Pj^P=P4$DrFe-}~C}c6@_eD2rRMatq-4v2$#rpkJFK{<Fb1+BZy9$!>5o#yhss%73nyx`VD3xnvE$9j=sFA3
x&C|MRv@sA^)d<DZr9@`w}X7EqM>*-4lEbWP<|9Six#j<r0)cz0}N$m4g;_TC&n>#N<*B5HQj-GD2f>A5q{{5nmx{Ou!eQ8tZ>KCi2xM>K0!^_Ok}m7Y$h`ki`ip8Qs8
T{EM=kpC2#={ZeVe!@|L<LGCRjb&O;Uxo9e+|pQuj6Q;Hs%5@LmXDBs%s#lo5ifN>p6TcIZQ};_5B>a)vwjA16P&GZuCHR%F0zuYnvbe2AxOXTGobV|))?1`%kYi6-L=
k-`T1tb7Oe3z&4#QkciQ)u$t>f(tyK8QjbpUC$tah>?Uemb_4WoYJN85wyW5>{(+@Y2e1dc^Q;g%VQ=JDH>x?Yfc0Y7<Zi{1w^>nVU7<r!}PaIpC;Jxf)=dxuuj_0Uz#
~(khqQ2x<n?l<F6{E0fi_u0}KlIb4l*!nIJl>&>S+jL^)%ct?t%kt$q3tR!A)DX3D&cNut6A?mzEr;S1ok1-uDj;gp3^#qxKS*+;zf*e*k*Y5x$lkly%y^H#O|AXs;EJ
&mpja=yp<h(Vhm4o!+YD!OsaA6IWT|1&ZFpBJ@dEUS;~!m=Bu<U#lk$R);~(m-Hg_5JD~1Jg^X9`%AA*2OMT9{sc@B~azE{4Eh9bigpWhl9H9LIiZ%ObLV9kDY7Z+e_<
(Om#A(3i`;3+CNa_<%`<x@Bm4Dp;d|RNKJh{?+Q=#)Y_L9%N??2ngCcvP?@e8jxwm;Qc@e|u@qrK7=Ie#Wy8BR|jx@7M~hvNjKJAKAJkz^fi(RCVHp`-Gx_Biu%gR45I
{^lf9&9$%QxN8K(Iu<>Ned1FfI`1d89dwP?HphKt`#C{Vt}mbCd(D93`5XNtsb$CR-lk2zpH`IaO!gyG=WKFjPra=YyZP>Adrn9FJfKy_$!vF)R5WrC<LuZ<SHGzBJ*M
0F-TkbU6xQJg6jb)~H>@xD_3G>?XtZ~&0SNkS9hXe14yj_fW}R21YIcX{(P>Yz&b`lEQ~k8>LwZ_mo1YRXTIad8K)s)NwavFs+4xr(U#G>G^Jgx=`&+)HP1?t{i#C4+O
!xgn#5Y{edBFZ0JrP3B391CTDQ5=hskzs=sp$Dr3Bkw2)(yFS;%%ZV`Yfqu?Dr0HO-((8{1eCd6gl@bl2xl)Xp8H0GzI?-nikqSebGDDDL+B5jni<E`L0>-(i7E`W!3)
w15wKUr~
YIELD_A1_B85_ZLIB_END
```
### A.2 `n = 2,048` High-Precision (`np = 16,384`, `fwd = 8,388,608`) 7-Carrier SMC Across All 13 `(tid, mode)` Cells (`seed2 = 736d6332305f6770`)

Embedded in-package below (`26,624` replicates across all `13` cells: `0` extinct, `0` verification failures, `0` schedule mismatches across `66,106,471` independently recompressed 39-step collisions at `np = 16,384`, `2^{23}` forward draws/carrier/rep on RTX 3090 GPU, audited by Appendix G.3):

| `(tid, mode)` | Tier | `reps` | Collisions | `mean` (`log2`) | `SE/mean` | `15-way t-LCB` (`log2`) | `15-way DF-MP` (`log2`, `clip`) | `[min_c, max_c]` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `(0, 0)` | `T1` | `2048` | `6,494,553` | `4.234844e-23` (`-74.3220`) | `0.0011` | `4.219562e-23` (`-74.3273`) | `4.170916e-23` (`-74.3440`, `0`) | `[3.518816e-23, 4.919351e-23]` |
| `(0, 1)` | `T1` | `2048` | `6,491,378` | `4.237593e-23` (`-74.3211`) | `0.0011` | `4.222345e-23` (`-74.3263`) | `4.173734e-23` (`-74.3430`, `0`) | `[3.444489e-23, 4.916602e-23]` |
| `(0, 2)` | `T1` | `2048` | `6,485,999` | `4.228496e-23` (`-74.3242`) | `0.0011` | `4.213693e-23` (`-74.3293`) | `4.164651e-23` (`-74.3462`, `0`) | `[3.536383e-23, 4.975669e-23]` |
| `(1, 0)` | `T1` | `2048` | `6,485,960` | `4.238216e-23` (`-74.3209`) | `0.0011` | `4.223068e-23` (`-74.3261`) | `4.172987e-23` (`-74.3433`, `0`) | `[3.621264e-23, 5.080206e-23]` |
| `(1, 1)` | `T1` | `2048` | `6,488,599` | `4.237818e-23` (`-74.3210`) | `0.0011` | `4.222881e-23` (`-74.3261`) | `4.173803e-23` (`-74.3430`, `0`) | `[3.496361e-23, 4.975961e-23]` |
| `(1, 2)` | `T1` | `2048` | `6,489,643` | `4.240014e-23` (`-74.3203`) | `0.0011` | `4.224695e-23` (`-74.3255`) | `4.175301e-23` (`-74.3425`, `0`) | `[3.566775e-23, 5.000377e-23]` |
| `(2, 0)` | `T2` | `2048` | `3,446,643` | `2.247447e-23` (`-75.2361`) | `0.0013` | `2.237844e-23` (`-75.2422`) | `2.210300e-23` (`-75.2601`, `0`) | `[1.849113e-23, 2.759949e-23]` |
| `(2, 1)` | `T2` | `2048` | `3,442,672` | `2.248723e-23` (`-75.2352`) | `0.0014` | `2.238958e-23` (`-75.2415`) | `2.211834e-23` (`-75.2591`, `0`) | `[1.749363e-23, 2.709508e-23]` |
| `(2, 2)` | `T2` | `2048` | `3,448,047` | `2.255955e-23` (`-75.2306`) | `0.0013` | `2.246332e-23` (`-75.2368`) | `2.218722e-23` (`-75.2546`, `0`) | `[1.869592e-23, 2.766661e-23]` |
| `(3, 0)` | `T2` | `2048` | `3,447,328` | `2.257111e-23` (`-75.2299`) | `0.0013` | `2.247344e-23` (`-75.2361`) | `2.220316e-23` (`-75.2536`, `0`) | `[1.791874e-23, 2.698965e-23]` |
| `(3, 1)` | `T2` | `2048` | `3,449,292` | `2.255920e-23` (`-75.2306`) | `0.0014` | `2.245893e-23` (`-75.2371`) | `2.218845e-23` (`-75.2545`, `0`) | `[1.799844e-23, 2.694199e-23]` |
| `(3, 2)` | `T2` | `2048` | `3,446,308` | `2.247324e-23` (`-75.2361`) | `0.0013` | `2.237594e-23` (`-75.2424`) | `2.210143e-23` (`-75.2602`, `0`) | `[1.757644e-23, 2.746334e-23]` |
| `(9, 3)` | `T1` | `2048` | `6,490,049` | `4.238978e-23` (`-74.3206`) | `0.0011` | `4.224054e-23` (`-74.3257`) | `4.174995e-23` (`-74.3426`, `0`) | `[3.573855e-23, 4.974209e-23]` |

Embedded 26,624-replicate 8-bit uniform cell-grid payload (`sha256 = d0d94dfd2408c4405b6ef936e9d25d4e4df576a7a1740908e5e9ed98799c4738`, quantization half-step error `<= 2.31e-05` bits across all 13 `t-LCB` values, audited bit-for-bit in Appendix G.3):

```text
SMC_A2_B85_ZLIB_BEGIN
c-joRhm&O2mFCCLDt1E~yQ480j)ns|fN%|<yV2g2_b$En-sj8Am+z&w@1^(Ndsms|ZC6!SdxvfS4R1(-1i2UvxwEreX*AMGT16~Xf5DBo=fpYp`@Y|`ibexP
HU<A5<|-QVU8+GD&uyQ>sO$Z8E4vrvZX{7A=$g0^U)BUZbjbq=rCls-${k<%`+3Nw&k=0`X-DS%mqB-u;@pPWY(f2&2lBQfPxOk=4xHdix0k~`FMh|c@ej{>
QHRVzcOU&$fue3(T)q_!x%w?@dP~Yl9pW<CuRH%7Ir<so$7ivhT_gHea)@o|0oS~|ce?wr^MS5ne+2cDWDCGle#rDcne(v-0l-V&u2LQMIVf+W2SXR(9toe;
p<bs3)#C&HAc1lhIk?m{Zgx#~Li$Yg<=>dr9UzAb7&Y8JCs(Gvoy(IfZ#G3~V=n3x6=lAPJmygr8GVX_l-xk)W<pa2{7pmsej6;sZ-nl*MLM@_b<Uu9Uc8>{
Ststy&DP<E^(4YckoMnSq(RpN1~O0bJ2s2es96iIWcSrtLH3#_cn)F`L>T)(KIjxxV*^_!;W9x#=~2n5`_Utdrzb4TRD>Y{n=Y&v*eR+i5tulj2G!hKfk}VS
C@?v@yL*0e#!nH4CK8sqC(upoe-L+mG*Erw--&HP{GY!lLhHH~U}^_o9{u>98S-d~c7!n4<Vv2GcvA^|qLF-9_c?Ke{VqL3Fg415d>qQL%t!EZeyzA`+@d&Z
zQ+#{xz3fT$=r)Z*)TS?rj&*ZlZlC4_a7dZS{~TDc@N7LwkM|~IS<pUl?LFjJc@cp@(m*%F>abekQr9R!-)aBY9`feqGq?4XXNh+Z~m8F)yK!Mk%LewJX~0L
KF`}aLQw0ld0C$}R7dR$fiWsmyYdWQM<G9s(uCn^AU!Q<{LW%)OE;)jNTmZhYFSchpOxbN`HN~^a-^^)DsGj5!LJ8=tTu^ECIer}qT;P76%>gIClcaP>e-@d
wY7iEL`|<%S+!iuk(^~NiD3~(<?F@e9=Z$)ot%Hb(WBo5_SRgL)hdrM*>Q2jyHOu7RjD2dC9cMWF||I}Jy?YeNgLQ!QF8>o&-4n-r;A~+_IMh4^y_7}gY>xL
$rY`nTbTQLVKnjJ*UA}NGtNH_r1b*I0*<E&bu*E6l^D<%V!}v>$Bvi3q=Yc?l^J>Nr;0Ef)g^QiJ4yNuYjC5LH7rgDrc~H)KaiL5m0O-Qf3*9wR5SnQ9#d;#
dM9WF178fY7ya|=pBW9=tpB=qLt5u+CjZN-XP&W`b)~{~VN8Y#**-`6Y_jf+yic!Br=Vv)Va|J@{qGgr3*d{R&c4ytlbXHjy>de0GVCxnysF$@s{Tjs;db)Y
O@B-q=NtBn!2_-gHQ2aGVP3s&)rWuT@VtG0A^EAI3flxCeC(SInRuJsR%c=LcQ~YyTD#=-7GPpo;FYW`QR=F&IQNCm5^_H?c6vxC5&P?dHM=|5H;6rlPaZwl
nzpFrg8ycpL+D>J?s;8$=aO1;J=W-@=)g7*;$kjz?5dazDoPebO|l!Hw1L`5e>n}2M&eiQ;{CKvW)1s#yq@)7DttFZ)HMhGd)()r!rq8y&AS)QV7J)Sm;S}>
QRiS$fxhBZ_Uv~byfg99e{L)^tA8^7;i$LnmChS=QFz!Z0gkoVq)av*OJ*wuF{QOxPSxm0`tIkpo!#x!n_~~gpJx-Aa)9o^mBRSbDa&Adw&UjcG~{uIrfo29
D*_>Zk`~X>0AUiR*k_>0r~PMLZS(P*$gVHA5`oV0U`itx4Srr2Z{j`eiiVSY=#Nq54*lgM7}Z$%-1kAN$B(xfQnO~K+s0DEtTa<`aByET(GbNazYu-OMn%u|
BKikATvO1}Gd!?I^96m_0*3@gXyrC1v<8~#HxeJ(?8TzVmSxLmo~M%1?LKw6vK?{kD>V19b$ZnpqmKUI9y#|5@vW}k<k|TMkk92vGctm?eLDs@SE-d)_LS%*
U!ofQG;L%%a~4;S4S2;LdhhPta~-PevD`Od+u<)-H7Ib@d&`#Fv}^_UA{9G^p-~w2*iiN`RZ=<xWxjg}!XfQ*L1|#cH3!Y}0x$TeFb9A4ugMbfunCf_be`YU
B{V*YXQ_$!7JF$gLW25h(Q1Iq*vK;iLMIQPfM+Vov`UnE>RCgI3$U@{OV|V-$5@_!64solr?*1Xs)LSg{+`YcUha5J<Q|(-)p4g)LBioAlKib95!qZ{h&*!;
C))g)v!v&QwcfkGTyA=Un?b_R)1(Ib-yc7CVVA`7h8s!5#{hp*ftLdBo7wZ>Dx0FQuj)N6>Sh7B+X;^Kk0N5!9u$dP$<<xN)XBL(t0O46U$}{jrJm(st2-`n
1Ynngb)<Bf-*-f!s5Y(|%un>Z!Ni22h*&uvjALaz>wWci^K`O`MIV<tGWmDDKg8}l<W)u&?dJHCv=prTcE+rU6u?Nf9K#&uj$=Ms;$`a_nOX638sSCRR=B3q
)AD;(65bTI{)HWeXWRE<nyJIWvB#R~A@n`6($OuznPLF^B%bLe*Q}QTSU5dfe;kc*qPK+^m>x(x1I(6$#K_czfY1Af{+_xNwsW&mfRd}}$JV&sm23-+@OQMU
VL`CDym1?db{F2lt@qMm^Z_*gcvqI*b-rtZ8ikE-6R<Y>Y@!>EI?=!9YvuPM{$$`d*A3sWO8|C6=ha!q9+nCy(BGo$&by5_QXh0k&v$eMjNgzq{rA}I-5vFR
(rYx?4q?}k?2jX%g%^l>J9I7ztfp+$=X;5!k1De=vYtJ{9i;g$nmj<1ZttMs%5G`7VpHWx8(ld~D&>^zCp#3bJz9JCmBG9l3GX*{qlb|>pv}3Hm|@4I@KHR4
ikpfR+n1>KjIL1eJv5_IEaF(E)f$zYf2|DmZSoDi@DZTu8SXZ0wSGrwR~E~zRVN~euC&{l^>Xq%wWCF7H3y_{T%3QLt%;$SOT-S>J*ypf)kU%8264Az!AQr2
BJnkk$jdCd()4T*(d$|Mja=bMj@Pmry6!*vh23@V0Z&wtJ6uxPtqM5XH!MA>`lADDrQpeY>1ZSG0bS_WS#qI1|0i}wN^I)>6U;GRUhOoCe^AAeJJq%}WPG14
q`EV|a}0i-xtSOe_1&+p19?CCyX(q3{gM@IG`CcX2CW}*woB1CbiQ-%WGBhnbtK`qQE{OIMm^QLxqM2*i)EeEU1zN(^6SqSyV|ih(;m?2v(Z-jI4{e5GoZ$+
&+l7<1ugt=tsf4m13&Nd%y}Gc!P9QJReGAV`N8M6vfS3@ib%Z4uR5N6mJd2)X_Xg5)`6w3)I!88kSv4ixiuHb@1z!Xn!aLSOQcJ8Izn;o5)3wr>@{LQSN6w(
rBUEmnMPW@7o8YI5&xpKJjV!Uwm#}~>X$YLJ4#RgzN}@_T9UO`+aElP+hT6yGsR-`9u0viA(Hm8IVa{;1rb8lt%tNsl!Y4Ny}ZhP$tus`9Gn%4^1eI|5T4j9
r9sW(jRQTMay2KtsdIJTT93<at|XmOSFPwJ)vE%lbg~{I$+9_%NW1a0dGLPkkI`;%C9iiU1>Kgrc@318I{x)v#hs6LM)+|<Rk-CW9Y$&EW#C6E^{3TJ+U?BA
z^+$r!OZ9ab;GRAlo_J#-i7V;z-_)(D&*`JWJ=YgR6-C(LXbuni~Zv5h{@9d|65uNKNBO*)OxuJ)^U?a!N2%(b5d`HC4r?4ApM@%&fV)qUIf#i*>8=xg6&qV
;!*3WT!(#`N4TGz`FUGYwm1wc_px+K)4;#l^6sksewX=3;!3umYCPLoD#=WS0>9WPDY~R>_0~6<4|NG}lUHdCjHx<ewYWeNLdZ)J4P-Z9?TI8GldkS$cSRg;
W{VrXNjI)VpMQw<n$4JgkGa*1n!`z7I`!3Od<m4Rb+r8Arcry_p{4)F%x38$?R<)6^a5-r?Mur{Jgi)+q8Y0vw>J}Y^ctr4nI(m^&_QRqg~4hlC)&ugV-@D_
W*%<nqfbNLH1jc}{32be>~oe=#SX=mN=9_KeMf@s%lV(CZ2HXn+H@oTo>c<){VH>DhqEcmME8G{%-3RJx~KmI7GMb|HTC0EV&z%3JdxfJ)#dkX(gWS&9cM6i
r{lJFP)R-lxp!9rYX>)GKA2cTktI%UB`2dT+WDzSwX+8mpxktKt?>9;9Q8xD5#BZxZFz3GT&&2NNvk-a7}&G(i|Ke@qtTY=-kibzu-!kjmBBx*!%q(yEc+ng
3(GTo>NJ@_`ONhnTFV-9DC{hwZQ%px&Jrtdq?7-)Z$?xPmiye=Dw^H+*cLC{H#~EfVOnFoph0C{hPuvbCK3mIG3(L8nkCNkycgX_-!sMUVKT*yq*%Cy1D_N7
FOH#T9lH`qzvm*OEUeRVuU^T*)<H_Ps#wYqPZ6Y_bITi{EYrWmY=4?q>ek1*HXw#BNZNeY-9$|z0_#<3+`ac@iW}b!b(%r(XTH)ZPQSi0P?&=21%KcftwOG*
mKgEp#GnyNJ>31C;pxyh=M}M|0DYXUWHs?8>+r{)E#fm-Bqa2I=hghir(xbXUh~IFo%Z1m4z_q(V$Z(BvNAA^1<kAT6n5z&bFhm$J~ZCG70fW;b!b0VDVnT0
sXCLsi#)Kpfo@P8+N3mlMS37I*tb-6{^=LMe`<a+^Z%&AgjDiD$oc^drp8!&qdw{ii}&|)?Toy8Ad9RvH14P1!?97f^KNs=><Fg|#Xv@CIs945pl`#5g8_Q;
ezWo*y<8NkyS~P&X8XDyvv;yUdz%>crYhNyhvJWz>PG1IC`DRMElJ8BS$~~{<X%VJBP?(&i-kr3(d6{o%Qk~3ss6$nPV78)4u}zG-x_q!+yf83U2&~xeLk+@
pR@3-vKYD9w;NvC`4cFR#uC<nDwhFMxT*|U%Z^EskJT<MR-zfWt-Z4$GuIsI>BDaPVo-Nyys2#w!Y<EI?z`j2rqQf@q5J=!L)uv_<5}xH<c-yG+$jcV{bGLd
z;ATeaz1L>>T1puQM3F^I*8%G5Rgw7^}|XV-MNxtn^JZdw6|NqMUF?H7jQwNEbC6Vb<oE2Cbi&nCej^bHA+=YN?v-~`~7l0HdDfHN1awiW>B{vN1H^G%id2Z
*N|J>4LwM=d%L2BW5Z<puYk+L3}vBcjG3yu{KJ5t%pC$)B3~)z%f+%AfFsDWoBcg^0if9-X&6?>o3CnYgRJ0Pb$U9MmjWjLSs|sVOvd;X#{#EgDy9X6eoLS}
j@&M2Egcb8=0;!N$EpS&#N|eJSQdMPzTiQArE<1|*3HX1R(jNN(?4w7j!<XamN~{CB-VG${^HyZl&y_fs+!`x1A9G8DarK9nRXeamqLkLi=9Q_okc?f(0hz@
<G#}67BZNcm22rHyH)1X86Fa6`3o*isC_+ON-q=VuS&K_%74H;3k|$+WQMh7s~IHkwWa*I(~oYsu5e8~0(fp~a-4(^3L3T!i+7n(-u13rcFyzkR$_-1JUz&T
LZjwK0uG`qG5Ut0q-)X6C7oT?j!`<{^D;snZagi$0%I&yk;-IRKCd<y2JHvM-jWDEA6R7@y=m8Nxss!py~i%NRo|DZ<HUc{F;L=M&3&=Gmisb17Zv`+f<UEl
N@ojseNPp(89oad^?HORt~q=Y<WO=VvTtfPm0LM8HZIoE!X@n!ijxyk2dbvDBJHR_TLWn`%u^zMoN*_Zpcs$k^}#KvGD)hnSoccU2X3;sxgxY9I4~E}>p>B6
We{T;gYeG(#I<_(aRutBW1Y@`FnybHgYU2&$Iygb)X-4G#v3eDG(@ExgX}PE=l#42bAMpa=QR~5;W7XWgC@>zNm4hQf$4AK>aBuRivXZGsH0@$z7Gd6{&)Ip
LYl{dc2X9rkI!&5Jeb~vcn=yYsBE^#m&83aZ46JI7-g&tic-3yZ1U2lpuj=+;SlK7!BnRW1Y2gRJeSV!FFd<JX{DVA)TnCrRa<h2&Q!YC4+0DU)_X1dhp5pR
JH~mgEL7F$H9K+EzNY+)F!E?x!xx7>Cy?YuPt5<smPqZ-H{b(B2`<G79S(_Ve7mnS`Q+g``Rr#YR=aHVTrPl{%PIR+XJ<@aPszgp0}OC)$+Paz4Q_s`5(Ui1
KNUk)$rA%9?(y^OTgF7#BRSD~oC}rt$I)32RqV;A&MAH!yWpI_-4+>u(&$&D6-}p;vVeo&QJv;^S>c_<oG5y_B{rTck7ISW1SPSanWZY0YsMFG)@5it<Zq@Q
lWm`P=6I%0s?(4`q)pxqS;^Q;*K29s#&?lA*)#cI<rjo84~f=f)P`bX<4hAWyX*AWb;8^304HTr=!fc>5h~l7ddFk+6C&ZZCA*pbo`oCX8l%3fR~<m75tb#?
#KyKxty82IWIFrxO>0}okFRsRcxq*ymG;a<qHI1QgbEgE+-P9tC_vSUhRNrCVeZN5Cu5d@>au<X&5nz^uZnC9y_t%1qLr{Tv2X^%4*!)PcZ02q(RC6zBK(>F
K~dL3J$*(-1r=(!m^DbfSW<y{{g$mmU%xj<!YIGPf_ok^!ySv5=j?p-*1?HOK?+hN(%K(e!C5*#Oz!g6q%YHP@Tf;w`i%-OVw$>XmxZH(Bxh$!T3&zo<D%O|
vvB*dlFUN+)X@D?St+v&sbe#mesW`|y<<})gs_8d6l5ck!jZeV9%3wG=uQ(0jLI1XM;4xB8q6SK=6P+_;YNeqNu|;ox?msVT^|dMlq&&mLy=BKq$Hs&s??6m
ZMo_GDifta5@q4WZPbk+U6V{y!vc=@N)!oc<a^1RbJE)bF2?_a<zlxWi)G8?+$tqbjt^xS5+2bX<NEa#c58WFa7h(H$p)_urd32dfz`R1UG(!l5Rx_KVlm`k
HbTnZ8-oJc9xAy|R0JcdY^5@&a9ySJ8T=2j>^RdZDQ@4^u*pulm<5ZHQ|bFQeS{{9(*&yXcQumiMXP8EQab9qHAJ^5d=QLFaO)F`{3wN6W>iuHX)M_jDjSGH
GN!<|W9Pkl6VTn|9y4t<=E&4L!)>(Ilb$0P<#cL7^!m26m|B)D*-b&cxL}q#+0R`pidPirc`U9yu2O$5(Rz@$EoWaP0}HFuGpe8xz+$HADp8ojwSNMK%pyuY
6*d0lsoV1+ZY;u$aKwbGf_2wTjh~2tYYs~Z4cJX~{j~d2g?a<#10JX<QO?Upqu;EmiyFQ1Q@;8Gj&M`P4_Coub6%F*F56|%C51t~JmcnjL_A(BO!7qTZHtAO
sL-V-<+U&8CFdewz<SX}Pvsi?25TNWLASX4fb?C0JXRrqAR-4J4W(IYIjqkEs@K|YjS0!}{%>(xI&FvM{-Jn0D>?+x4_UgP^{tf2{CyAq#F?hEhk&_^Vr5K`
2D$;0);eeAduOO65@Z_w_`{oKyVLtCiEi3dT@Pe2t2+ENL*>$U?tLJT*x1XPqw{!^RPt-f3%f_DP#Gw>Pfc#eJih#oZ_dEeDek%Y@Vhs<nkJh_kxcNjRxTZH
fq=u=9CV(3PRYa?rxj8@n;<m~adj%qQ@w4(%D5Y`;Rw@4ibPvbNJI`vJd{+Dr9Sb@6eP1I?eW^Y^-atbE?3rJkwQ9R?{X3N@E6+g>r;w3@Y2@&?0FST(f>#p
gh5kDKMwv%b9u6LUu_g%!{og5eUoKT8#9cGg;3(M;ffwBgHHv&@a_bCOD&Pxq_$;KUUJD#hD&>7z1FEH(`F15m29UA&{XTu%IXijxs^BQ^>My63~J?9FU8*-
2&q-JMTKYjH1xG+{~mvh!|Dx4XPB*POCy2;OP``#6>5E3!XJ^LTc%0c9T!(?<H>pk);OdhiUYtDWnu)uVlH3Ul4__Fqw$_^_+1r0(>5()u4am}wk6BIeFKoQ
O)7R6V-vcj|3-E$bH&G?WAqcl{xS6>Y~x`U_*5NO{dZ;c;$NwelxqaH<O$+pGggv<idz#38*?*Lf^!Rao#`*BGKX60EsZV_eRZ0g&h7`%4I@}oXc9jel}D>*
Zjkh%EB*O@*G}cMJl+R9N{Ok~49!Q}?EJjdwd8Tp=e0aDi|^oiMMKr8SO5xujiOk`=F46`|L@V1mc2z_kww<U+9%9;Nyj9%r+-}VFo>KVYQX%qpgbf!sB_Ft
1}Ed2j+{I|c2pnmiKno3tx2n}RD>eWyxB(L56Oi;yQrg_pUd!-u`%$GjGVuw67!HnIhQkH%F<5U9p<9KX%gCI#hq(obE5|QjRmGb<rl$jTbbvk5<#V7pOXa6
8?|~1Rq#4?d{G)n7zEs+K}hAh&WL)q`EOzy`=~QVUvNxau_DpnTSJTY6seakV8So4BWKz8>8@CCj)l<D6FiED&f_@s2d`Pr2IAWXz~DLNCV7$f`09hr&pd8@
AXHPx_uf&4c|6Ku>c)?Z89rXLs5Oqp7pXYk94xX6<lF|AYY&#x+L<d-qwchJ=Ta=F{ncER&|iA$&k#v(5Oi|s^pya2O!bO0$R4LUmE&UUsXSmk#0)>SDYsx*
f%LjB2(gULzrAR)@LbS<ya#LFhMy;?LhE%7z?G<D1T|sSQWFR|1xY+GTf2JWMrz5dm8gJ-M;9U_KqCnt`TB1R6Nc2%%e)aqK$2P97&<dIyYE*kY^Z3|&m~Uy
hrlT&=?q3>L_Btu1>q$X?CCgLBMb<DIh=7gO@iO8O!B|<(uf!w<u%{mX<SQ-JbYKiAq0)rB&;shb}5NK1c%n5fqpy@i;5xMX;wKzVNKe_G8*?f(H-?%zl8aT
Up#JGm0k!%KGT6bE#~nnmj#Z$h=z^IspTBOG0+{j<}5h<DF~qBT>4>dZ6@G<CMvsx6d@ZA4XI}$iQ^$Mz+WLH*>NJ-JQBBz+9<&m%YNGW@)9b0Qz&u3LY3sH
1;=$gRx-sw?PPPd+RY>s)6xcn8M-}xFyy%m77>FXHa7ao9v(489@0zc@tbxL+s}&0O!9~pRRtq?_VSouKI@v8^<A2BSm(;R*Z7`4IgNZeDP_qqX`tGAQTaq{
l)fVlM)~+ryl4aY>6m@KB@`FU7qr*J9v)eL1GaO$44C{Xu7dxIEyRW+@q~Px8smAKkVFh_B7aCvpa0uG>x6A_t3X1Wb@0)j(UrFsu1%^xzQ#&m#u;uYBe?i-
MaFWtIKiQ5#%Y;RNxZ%!)?H+JCDV52l8$p);1vIv&oC_Iirpf-8WJ(nmO^n>c}oL4s+bRw9Pb^2g|eue$o}OS8=YwgD<GWQC$M<W8#Hoq8Qu@93|}ERtWtN{
;hI(GFmLm&lIov_>F3khS<aNqWW4s4IaF&{uObL%9&e+g^IB=0haFB0nmVFUc2e2cNh0$)_6EwWa-$PISR+_GJIcEb#NF`EM&>IzquuYARRU70*<$bu-US>C
;u)sqtSYw9a)>(#lz8>@DEFE|6cU`Bm1B=6h>GGqgih&w(giF(T4G{pIHl1lYsNAh-NE=3Lewd_Y^VO;H)NBXtAgtRRQ1Z4*qB)lz0Q1XWg)}FAbJt5TmZ@q
HM&C%an-{)G-Og0cii5?<rGF@f1B(SSk-<*DaT)61@Y(`Q?vey(kq?_>zYqrVu)bIoQ_}o@&`;Rboq4?Z1++ih7o#`FH^1JG&Ww;=A{Qp=OPO-A!Ehm!=V_$
yyhjZ4tNLT9WO?wZHn>WbpX_QiEr71RFVIxI0^g@i{G~@hZRneG%39XIs^wx-*X1DNhV||Q{684-GH?nxdLV|{~PXa7X`NzF+xmtq7SeCEyt&(E$3YV+*pfW
S0!}Y%nN~#C~$Hc!Q#?1axV&+RF|P$rpkh9QDY|%6I!(zr*G+#lm#Q_1<A`CIc<z=R85yE!rp5yFD|(Rb}VVJ3j=>`*#cEdc$qaX1TjATPrYY`7ZPa>Z^okG
1#T#Fzy%UTI#QfUD2*;mWrRH{Au(t?n(Qj+9Y(@OhB|zwCWA7meplfF))x8Zt_fDP0{xD+4)FpXO6r+1oDgcnX6BN=EUEoz3hF$l`FnPU&IaU9+mK33a182l
TKl0Fu%p#7LA8fgfv{gE+YN^S^kxZ6#lNY!l@E%3r~W<EDcIEg=ENBn-#NtUx1;VxN^c##YE6+OwiU4oWG(18IWV`n*K87%>K9F94zvmR<wqt7q%ht5MBJXC
QK)FHHJ=LyL*LCRN+nI}4+nHsCT{jdDR`aXM|8mNI`f6uopgEC-qp=&4rhQ&!55g0K{TyPgt(=G)OqcLu0hXGa$Wmk)lRypAa^j?yV1zg0+VRAw;%#-_p!1i
7M5g`^qw+yHFw)^H~<XIX%+2W#beC=R^kid8f=2SIL9zzoJ~z|>&G>FWPnY%F1Yy55{G$zw7%{YLXc?gVxv#jssnSr80kyZ%j?uc3yC?{8;1^)x#Z(CH_=L%
QSB%99MSgR$wE3^tmNAAZpvg|rs<@@U&}h%-_~4X_M4I-tW$>EJC^D6ZAh@)y6Y3M6_)$6A{XieE}OEXt@Iu0DvM-=L(o+DY0jVJq*lcn{dCc7heNkB^3+qs
i-QGpF65~$+o*ls_beuvn_YW<_A^9=Q?*fv0{8btwU!VJWIPa)@)^4#+NQ)cOi3a}r>e^ijXS~bv3N=0lFN@o?36vTdrNKXyLuj-Bh8hijR#uO9Uz^R2SOXN
gB5PTE8ViGLZ$hlU|nrIjA)G`cRc-~h!>UcBfktdz(=_5MhA5W-Zs=<OD((+cND3;z&6j<4WbWiYAF*++~RpUiN}ss+OcNCvKV$Z{ed*-pQ;fY`nAkfXrn{h
z|bdLwp39NcazI^Nnb1CZ=3R1r;x^dZxx{6F5HhW=F8@(@uJ?rmL`dFPH{;Pj_g?%V<Bt*UZ9l~`G|8yTvN7ZZZc+6YK|irRya2gkOw7){i=Ia9McKIvD=4Q
Y=HfKvtL_4cU@<b-q<z(U(2Hz5W8&+uF0!ir!Cf&G5%KNh+M1hIUbQ}QJjvHUBukx3sfx$2VIeL<rkYtQP{pV0#&Htlh<~fgs>vnStJ$+gTKASPa30JI!Pn#
Gm3|x#8JVz$YJ5<rFozec`)#VnI26VpGuo)O2vvJ!?*j-Sl8H{C50}|LeJ+*ven2KSJ%o<i0=S3uhpHAO^7)K%rfoWX$ih;Rtu#%hbwiAh_%P=`a`4Lisg3N
*X<6r=t-F701kBU+!2iG6w9SWixSkc<-zKlELyKdG#AYku+le3#h1+61=?T@y+*eR{?T2gf+@=*vKQ}Yu$>=mgw^_MJ)6)bEvWALI{BhVC*8aRLy!zBRWvms
JwazH6+MMrq_R_&`W77;7xPk_Irb7S$RY)0CKBJuPB4~bp9?>sBaUjyVbaRK2%L&8Kgxn)pU_~msZLoY>9U^@yMZE-ao6Nxxllbelyq2nGkDeeX_GAu-fV=#
MnrN)!;#(fT{Q+~G~SS0eH0u~3Eask{5ubyWH=nWkqPJ$&aq#+*JOcu5+s<7wgg<fo4O~m6IAJ7`UUb!p7l6*Cq-2@0|>_)x|5JN{Cuk1ki%r+0=dOvp3!yK
OI77ENP5t(yH_N|T|kKxa?8V(*7CF(o?D^wjgE(s`49Cc{l#WUi5{*(@p$DTph<3G>o9&0a;DM_ZY@qHrKJ|tb^QeYc&qqkNhb0obqnHoZKuL)S+XX@u4KbC
d0--quvlQiA?PiG9(EI2^Mq|ufuUf?OP6(FyT)`v3q55Sz6Dr?<7>7`9X^tT?*6oSQxQ$XOnxUoQ#4T2g-g%hl})YYT*^#&%?jGz6qyz(4~iZwse%Cf-i1iv
&DX2KCaojNPOhjf!Mv);`Tr7gDy!Xmvr#xc5zon$MD%(nqsoPoLsoB^BHkRB?9m!nMQcay*Qmn(3b|~U{&Lj9&HU&%WYjw9cZTB3XfW8V+xAj@&@)-UsbOi+
xZqc_WcRq;rVe)8T{Ss*(%og-2?aAzD*vL9MXM7{DOzBdv5P%1ToSFI$oHdFoC9^SqCj-{!LQP$*3O`o4$YAgVHWt-EEKaiEmceiyx8_~H*bbWF-qy}XgDOx
VjtfkIvShqcL1eEHm=a`#0`V6C=qRJToc@EdOd3j2sF9-Y{xiwwLpK?_9E8>=7MpH4&4P0Wf{FEgB2M*Z!dwiEk>zvC<iD{fI4LKWKqN$Wt7zWLa7G!Tk%rA
i$C-N+ZL@XcQ)xk6iI>@m$Bl}=6rQK&7D&_$aYbb2_$18TfbGXcX%1pqnl$vgE`Q+s?vHuBWfwRQ_IdeB#t?Vqv=D#Fao%}hQe8&vKd{V()f6nw68VG%B_wy
8%FX64|c&oS-1wp+sY8qJHm~vvx|U&+m%OSW)fp5QOjD*Q&D!CDfz5Vv3FC<Z4_A3al7$+BrMqDq>r6(!*(aT_uT0`!V1xaCK~bQEq#5~<n=(@QKy&qr#8lk
spnJ<UQUow=R=tga972)d+AkvimmFmXRO^$g3>iK@)DgL1m@UQ_Pk-LV7<Dj8S+J%u$jsp^+T_}5{oVfgDU&~*uAd0auRpm_^86pnht*-*I6_x4U`mIJAL?#
&mpkBy9Sak+wKU8$;$)_aqR|GYefV(Fw)0}td?*BSJVApPWN)r4eJigUz-G6PHdZ2Q!o1|nM5Ub;jZ`n)7wU)$QC#@?P^tqyU?6wZaRM*o($i6^O{$s?npRW
QYVj?4*~`lRDY#&fQgU|c#754h(0uYk+{5(Wqof#fI2;TiK+wYsx<x?vXD%t4x$}6x-$}tq~|Q91NXb7|MmVs5T9-y<tOKF1M+RY`i7_=H?MYPt~a%>mqkDl
RjEA`MsS6S4`WPkch!;eH<p&@lP0B7=oOtWRYwJ6FtQ{YYb6vu4QNdL<Z49@D70<ewXT9-L!BEYb#E_1a%i_~L$nta-uKM+=GmJxlU|t~nI)2mKxt8Kk0f;f
)ei84{$=r~${(<+mIy(#<+F%S<mGr?er|R~X5u(g6i7vGYYjos7L$zNE-lc<Xa<R_=qBsb!f@geH(1C<Gpgm<Z0^sqG9=@a*+4+`*9y3htjd2t%DD_Oz`O5u
Vm(&lDO${GXe)fR(V;o;RhmF~o&B0gbyYS4%e}rAp&2}gNMoM7s&S_6`O%}BPYN~_I%O_kNu$YgtFdLRZti`<mdGu&Mi<?O_Vw`l(KfEHf4%MNFD>bOgP@2L
4Higo=4x?ewG1}j(#?8?gr*<8TRVTnC!rTOYBZ>!>PDy?AMlBq)u2g{J0HNtTZ$)*vXQRFhbMQ;Aq~Ik{K{ORmoB)`fPcEJLU{(N7q%|j4v8-jBToWTgpm`@
@1(Aa;R!JB(4ur=L1~9YcnedP37d{Wvi;NrjB>zLHcdyw(44}{ryn}4QcZcdBCNPiH`7E{zB2PXOorZ2=k@?rudLOEgpu7VW|!0eUAT}?;6-~1iHf3<k^^tQ
DPLcDBJ46YRK&hj#0l&7Y$2xJ7FB>{vtE*jZUXyK%DZNR6I7S+$X+W#L}u8Nc8`jGqYMbGwEb52+Zrp~If-a5`}IH~+$lU*jwG4#!rjSYpA*yg;c)1Go@C_4
1We>?An@WvJ?Q2ZAm{i0l})4p%pVGhG-SFL{<QDmWa_26C&^^l;NTzi3{r-vJ>p`|h{9kZ9Fr*j23mb}cd4k?Vd<GWQ9MCec~pK#_T9z|vt&>*PZ@KE?+wNf
r!TtR&=;pdWvSm3Vd86rQ|)({a3?Hhko_fjq#lyp<GFypbnsoz)ME|%p<go2GFg-k6&ZBVGs+R7<H%;JR+<1H{q;IW)~Z7Uz>snDZ92BFa(EJUN@_?z&(+mg
ZwTyJ=;~?U_458{U~b>x?3CG&)cBlIqq!u1ZP78BryO0*s{fCvQ_g%*5{nqu^s@qvhMUJH(dRBMY<WE(3;L)`N%aMvOJ%ebU8A56Bj$Q=W>-)7SNdQGlVIIZ
1dC<=ATL~orFpyIl}mG6sj<glU*nGT^p<8=#U9(D=~tn;DAY7bnA*Ud&ddta?^W%xAVfaT<^K><ayb&R(6+W%9!J!kWzx#|+f^YDOA3%stgJQV__3fls{$=^
j{Fw!1d@rej?TDZ!|6bRhynS$);Ma+Jqk&pZyrjuSMMs4Rqbs-5}I;aG?-a+T*Br2_I3s!S&K~2z&Njgo+lG3j%U>b8|L`Y)i<8h)!aHiBCCIMO=2{}Cljn$
Z_<_`Z8(J@hgAO4M)d=4M3wuoOn{dM%s<qI#Jnq!WA@7-cjOiTU!QxBP5Zs`N-poK0A|&a?r=(u9^ZH!nQZw(W~Dv>d8ebqdeb{5*1?Ry6iv$+w6@p9D)!nd
w9Dw%snf`!I?vTp<$PN{ILi;_^D<Eje<D_-)<?bU^UByFRwA!XT#ddH$80)GO7QQ(-d%BP`(Ne(Bnsn{>hsCvIM(EDM%Jc)&&C#*1i&Z-A5PiS5+8Se+DwwZ
QiIk+EWO-uWz)z|DVKhne(_XuY;NB4aMmK%cf%^BTDtUh%<|EQvd88g%QumUt<h-@XhVlQp==Q29b?Ki<k>VNBBxEv4rkK1v@L1+u8X`Pw@*If<%~InZoHw#
<5{M6Q0r#PQ20k1Pbt6X7@Fr<^-iVltmxZpSmCeu5(YHwvRAdRB<(3z1DW~#8>if}Qf*ITFj;SoI<1RV9ALpM%rWnToCCx?e@|&MMho%Gz$GH`-NGn#fR{ql
Jsf+g0WcoSdbl*Ho?cU>ze#kB{K#}}vSQ58DyShe$#OuE9aW+WXNb&&{=42En<ZPn%k6nlVcHYxYnZLtJLs{^b10FOASOwxPiIsb<-4{k&M2Vs&uFoo;VT7~
_LUsHDRElddooo_>r9&TiZD9+FycmrZj7^G?V4B}GaFhi(U}}f-M2cx;WPFP^%(13I3~KJieL4JUpoP-V*VUk4yuL8ZR904jlHIo>U3C*^RapS+QN-7IRzz4
`_ZN?EwDtEOm^C;D0W{LDO~>{`z83al|C7hzZKUvEaZAa?jv$4@b25my``!qra?xO=kAg9B#K&Rik9<S6(9BAy7F%B{3CY+zH*x^!Q<Ajp-`q#hylPG<q)(O
e&e>sJSSJnO^PPf1K+X&sZhxgXHJKoXs_eAUaX=UBs=u;?5%wpb*nxSzyfv*x2FB+C)+PeI-DWQ_#{7|dEI^kukm4_vUKV#_BFo#UT27-(<ZPw8_9rQz-bxN
7QXelOoOR|(iu%ub%CV_p4+M;kW!%$r%zvH#Jc_ql=EiJd@jeFDb<KGeXpJBcC!oBiHriUIcP%~orEx8YROYdp@FiQA3@?m-J|HNJ0g<X!b!@7T!1zqBVD2^
=a)hby==j~=%7ko?ktf04Ww48PM27;w^&MK(n$wmqpp|(U_^KzszzEYgc)E*|0;a?djUI0QjnKVZ8a1hERe+wsX5chCt$C7lsWUK**C3fc~M)HU!%t2rwI<R
t4fsnLg%F7>#xn&^DPq!4(aO)#$h|k`s<8jeL_L=y%K_JZ=a_284x3__*qdd)<{CLlb_7=AJek;)!gtYKF&ot=ftj3XKtq!*oYyHQ^1$ZLtYc)VcF4DDSV|V
P`9~@GOxEHQN6iQ6wfMP%--tiFMvxJwP(gKJR`Pn8QdTxKTXz+7QZ&q$EPA`zR(}>;7~|Zw&x=eP|aa1^4Ao_VI}*=S%)O&|8t0#cv(p@l#x*pbJ2HFokI$6
9+qCV$Xg-FTlZC@9|e>hyC6fBT_BNIAbG|Xwv0_Oyzw#056x5h+a01&XPnW$mmEe|vlC+_R4XUEO696Lu?w69H!!NrE_-^7bNB&JOOgPKcc3p^F%<l|v0WMa
O*PpkvXM?xoVmJU^O9t4ixHWk$-)Gm{>OgtWO;l>MOl*JZx(HTHcLvs8H<$-R8PRZ7US9%Bj?Ey1%-#b2@|e6>1ojdM`~5T0yjdb=pkU<aP`6~^%Km8&=T`~
FS*<WlOKZQZxR64S~VV~ho=uB&cAcCO-fDqRtG1_nf15*{J&6)M&`?T^0`>cJ%{GbyaS4;F0hX^#W)`t(3rvBcU|L+6fblMfU=-#4hOD|q5H%wrbzIv_k^m4
MeM~5lOb(;#~;bODt$udnzWDiUXEP>3obV=w!&dNa{u{RR|a9E-IvwG#&k%@zHW0?W!KLrBPOx3kUkGdO&Zb2WAEUi%Y_r^L{?*oxkaD7kQK74BlcSo`6bDT
)AF`c0&=-pue9d(c`mvW5c@QdQv-Zn`eiwnxd4a+!#W!UWJRXlFk_nprSMI$tQ%S75T&~508u7h#L4|kmrQemwx9(U*_nHwW;BLexwSzvBIDDt?%tT^J*ItG
#4m%+FX8B4O^fY`Q+yG@jFCNePXf_^_VN3xD0{Z{PU*g4?$F|2(qyQ3o&(mP^X#x?rU5TWI6}NQLp@>N-nQN-+4N9la`UyBwq^dapS?<NDFPI&drvp3QY49T
f)seyG_IqV#isFO<i}U6E=+1+*2)!bg(tR|QYs#DkaJ#y*HA$uKx9!<B++buWS_pFp9*?}=OvR|J<TEvtEyqg_2MvBps`ugMc80X+eDF#QLC5S_Wfm4{Ce=F
#Aa8;Po1R`T|V|%xMedbc_JT{8l+n2BRoxS@$95L&Jrij3ofvjCMD5CXXA{@%GuVL^M-fzvhJ^#hJnK8U@=*Et>n=f5!SrPoV1=d_*nvcM=ctS%}&W0@r$Dv
J$2aJ8d&(leKyO7cp!o{=!^1)$pNc{9fbX?Y2(`23N#{*Uy6C+vZ6=26La}f=|}x3r2Z@%A-o|TI<>yArk>wkr<hF>h7RdQOyaWo%=br<!13T^KYL70KS^jY
^OL2vaLFy8rR=lm%UFI9<h(RrxNDKruNTx7_fIvCVvDITgIp2F99XxG?KE+h>?DO;W9J9U(x22xrxaT{!J1{nCQlq$oH2V`cBN+OdNXRaI-lUII1?v4(4x*f
bv`l{pz~(=ML4@W7A#Gt&JeU4%Cj*#treiKf8&D9p|`F7i-2uf*E#JM49v8DVEIIF$z+^odNow9<^zn9hn@sCO9diSGcl7Mmn*`R8dh%>NcgKqb6KY#l#Us_
T7OAmiJyjN3hGnmx_|B?5kxS(_O;e*;Ty-V%|+i8{{AaLd`@IxlVOHJUBKlQ>NuwR5`a0{dB>{kn^!r1rDvGMh<MnArzFEU6LP+HOw2q|$l)$)`BhZ~RG2YW
nG6Yo>%C+WUoD5+r|+w)D#*w2#U;NU$GGOTq98;H@voqr#kQ1|*4R@u0pfz$Uc}6~p<C*676PJ6^WAZ<{<bY5CvdB*HjFXw+)X7kKO(<k#tC2QIDh(^6rSfY
`j1*{+xzElF<vz?w90p6wq65WUBRAortn4CYlv<8L`l_Gcf=t`nzsSj>vdbO>?`Ad6`4C$ZgC@hQDoatRtY!MKfgb@8P3BHRrH3|PT`Mxou~v2Qg!+{OprmV
BF3f#E|_Vvr<@sARE<pOb3tQ1Z_7n9*n5`5jx*||n-c3qtGclgCb!%s__m-pz4X8PR3Sj2u@uPL1Y<e|CVx9ze)KOzS!eG4?tS*j#-o8Qj~!ZxR;<WF5py(v
kGh!RGoNS6^g=*pTY7}%6v;%DmWVcc1CiyPx|wF`yVN5&1>7Iem+M~;)+MH2a{U5ABcC03On1dN0J^$-kYjGdPe%U+yQ;fs4OYw-N1zd%RS0`1h^MH5ZALVC
>kpZ-n8oS6sBS8&grfN~pG>q_GCce!8xPq(=xvC&1=Qk53;C>tkL~JQ_h4_yVW(SFvE_95<QLv3Xb49NBH+&6-%B+yZwGA#z<;Ri+vX#)+FI?fa<`RUKLL6D
C+uR@W&3cVD~PO8HN|63O!*PyZm2EknulZZ$7PvD+FOk^JI}?t!GV7<?SgHE=rN2E(8(Tl)pO)S<1|0T`(YecksHiWsKEmJIk#!YS&gJ#T(uS^+a1BNNo2Xc
8lYG{)NBlH+IG*!GP2OhL;gISSy$JZmYvyD|Mqpk$M6L`wVEM8oe#Z=z?|jx;>a`QcDmwEE}))(h~rVru9Wtncn*Xe+eayE7=n%}RGTuak2XQ&1AFGSNp{J}
DP=Dig(jOu`E^X$jF590+YV7<tZR$aR5j}sSj8fw`+ohqgpu;q%Kf`K_DaH$OF57b3M)AkBgyn}S3xltq^X=M&N2x-praI23#bEhPje;o&l;NMl19VgE;US=
<1J&|`^fuEafzA99E3Vho>p|LdDvJ@b(5nBD$9DIh_!BstH8RC7cPmiwBb(me)N}Cm+@pS9NagkmfXHn2o9~<K4@Kgps(8_M^<g~=fB^)_o?G<N^Vf}X;~>(
DY&_TyEM|gUWf`?)i1nP0*>arlc)KA4AG2#$isF)Pa5&$djdl+q)WP2nYw7HV<{WHclD!-{-DSQ$RtfE%_d&40uiZ^^QX&;N{><mAbT}9!u^=bL-@g~8Tou6
<l~BZ7frcz!gj1(e;U0L+OD`g9P1s>BWT0f)r=5Cg$Z@A@bgb@kqVEFOE&J-=nnU$G1d21oonds#%54`g9j(PaUn9;d$cWgcGFVRbyvrfyBo3SCoG+e^Z45>
E2X(t<Ogc*qxDs;qiQNY-VyuaGOb&cND3!zikCC!Zyv_{jP6Y!UbOiGbU3L~FgMU0hVR87rLX+pft-ucFXM$YyREsEdNdmqE|bk%oIdoRV$6NM$?%Dj{9Zh1
SFA~z!GALFblQe9Vf)uFkiF`hZJA8T6k03gJVTtfijqitF(Ro&=+MCWut;Cjp((;7nfpal>nQ`SJet&Z?MGnr<C=?_E~uFY%h_q;R@2CchBxG}@#+5wfjYq1
!X!(CfMj^fem-_WmnYLbYS8W@;Tz$VN--{bF%QI?<(X?&PQJ>r6p49T*_aUPbB4QDprWEWXw~8yf9weqHF0G1YjadWx2p@Wdzp7W?ynHu>tXLaDq9Vl@V=MS
Qks<NGm0WNhca}9e_NpK7Imd20|pl}48ZqEgfQ1}gu_BY*u=BX9~WdNk##>I_tBk%*>sU%-%VOVzB~9Kv_d{q(w)SLs2FG+D)p$Bbo@&z%gBn^CsC2j=TAh+
C5y!8Q4l*3?aW?M;RHzmy`=1heNx#Yf|VZo<lBPk10ADBH7cwdQ-RcP{fNjd3#gl*#hu7X*<Sa@xr)W|4m`N6Ett--jrxi^K!9C1W1d?TWA8iin}&tF78WNH
hlP?qj(TsYKOM?yypfH;er~ZIs1`^#Ha_5;#rxMX;W68*1CCt~x%Zn|C#$Q(A8J=3jtE-79ZOpLzDx|OIvPZz+Z$LWbuaG^(0Vo!Ot&44`VznUb-JN1R3Y~a
FP*gpw~AHAdjUf%Y|EPK{8~)2T>n(_d}VIsYbn>)C>9Ps-xKegfa2lC&isxv6re`aN~FkY+sjJCmF``^9LxHl4Zm^aJe-{e%qhX3^_g{5qGk^}7lVF5F2eOV
+IrY5ny&}CN;6xZEj@Bf)~}J>s!9x5+{>yDxbL}xL1D<x&%f_yf5PRm{S{q`mU+*8@7qyPj^k6rXALf6ppgi#MkTJx;koWV?n5iyRHhL2pxv9*#5sQ>!qllf
=_#WIVtv=C`?vgJ;!$}yYDln>Pmb)9T}TrM>vA!tEC;~xN+{e(aD`sRqnNdGYqqaVXe@&`exYc8?0ke20`@-I*5n<JHGWMi7~uQO>ZTBZVjFT!Ztui83TRVE
R5*YUqGQ{?YpQu0bgj99H!MVPeG@$#7j=TshuYd)pd-qZ_G%;~zEQHj-*;Oh@j_-pN(G9Nr4IwK0E!+aW_5pa1EUrZ-t|vJ=@k|}&IYFiCsDd!<vNokMSarx
rk$Fg_ezoz*P1rBHdna*H&+ZP+>nYxK4t-?_cd~>SgTd!#gY=b`_f5C0;8ZEG+L}yh`=Jj8|y^o90x~mI_(|P8$|vO{{ITj^U0C(KG6Dh=em>25?v=-CPho+
ieg%FxjUOC=R5;o207={Xf)8sq0xwqoO2#v5GLn5I~%#&z)VpxNy(Nh`Oda%IaFQwuI{RIxW51&(EWD3zu)sb<*Ry+K}@Dmz607Kd2=IFiUCqMK<kNH7u1Lk
Kt^OrsZiG^TXrp4U1?Tvx@~u}U0xvr=?MIKVTJHk2%6j0U%GyHCoRPRuW&&9B?Sf5iZRnI^|dQ9mbA#=zNl2Aid|#o#r8W?hO^G5CttrxJ-_nK?ChIFb9Pjc
u}lW1XN*Lj(OOY+o%NPt`n8DDc^zE6{lqkNl~=JBAnOnMW{ulaK#eAnQc_56OeqX74$mfCUvFzYV~)b;aN^~v1QSeu0&m%)%x=04TC^K*``Re_d(!H+g|3;9
K7CD0W21UdV%2qCLJ05S_Co=g@q$&&2yKozg?TaI9J)CW*C5ZX{mkVbTm4DoP84Ud^S_|1{UqVhyg3zSddUHeRrG!n3OwQqqOIe>v{m2V$IFIpV=6I&O<mOU
-}|v7AOR(W5h0QMIxzXB5_?xblO~4aKfOw7A$B#6uH#QjQkGSESn%DqSdy0%idhFpdd+6gT?NI_@!-uL41mC-T$PUeD=w0NyIMHh6-;`0OK6|}K5_#3*cKO5
?CQ~`O!I=AT7SKu5d_9RwGmb3VF}~byUGZyZqXeoRim%t>@;r3P%69)sl(QB!vxz!9EI~#Ntz^0%mL?%RIdGQmy7FC15!!fWY-c-@3T@+UkrODbgyWW*>u-`
A=;XQHpnq{%Z4fLPdyHw@@-LNp6GDmQU4fmPrxqIFVp6`Jus(M2d<Gvu2hy}%6NR)Ja3F^9s46=$S{qs^dyF$LG%V>8a9LCQBX-$zR~TnTIb$)M_xv5NK7|}
1rKKNuU(gyf;2vCncicIp6D&-JPi^gAa2&oC44IMDu#!>H&AHF&Xi!L+tT7$xA@F6;=OW3RX!pfn>nnv+>DjUm%I}a^Y^S8wMZNVrVNX?fds|V*b6AP@ss+g
+waW`zmO%l%_IOC=wYc%#^H>e5F1PClmru9Q(UrFx#rIJ%&)tfG0C(8LL3kMb2cq_CtXo?7iHu$<I8W^lJ9z%Ivx0!>e8xTuy`#DQbI=H-?q_AT;}(kbWMFs
YKu1d7cD3i<fTWZZw@Xd#weaSJDT%4>EFrrk%lLJGx`_QurGtGl0)%XCtG=%{H|i$O4;h4DL+MHbKR!lyYEtD3nFA3v<N3_y=qP8A;}LMXwg>@!Id7KPpfw^
M>&3$Dka2vZeF=AXc%rY)LMb#n%?)OTC(@z(9j|W>vswlT!(T~7x<Ea`EO|7);vF+MaW_)nIDQ_p@T0#T<_F4%fe;PTEGPlVT2caOU#%&oF;a(Qyi0ZqzE`)
wy|j>rVctvzkJ&YvSj@?Wg4-GlbQxaQ_8A3IUFdtjhd-10<!SL8*Jwixp|eSe}P0DW4L~@F8X|drk(Lfl<>SvfsPT4GY&|1Q!vUNdz#KeN~gVt#kGdK@8);{
uXOaX1u{Y`|68d0V&QNsM)x9oC$LI+pWz@*{DowQDUtu6C@#q*5(Z?bmaM)DHOp-3W-68Mc6EMc@kh_iL@y&TM2i)LQ{EdH)ohHPe^;C0=DQLeY)<6kO1dA|
%xx}v36;`)p9(sf(-dhN;U(<M1Td_pXcxjU$s2wqdm80nH&xw0O!nL9oy$>IhGq6Md-PChc?_I>XFy1?-5}<n8R0`?by3D#1ub-X=xqsoMjQW#JQ*{~p2`O%
><;fd@B+yma|j4S(Bx{s4|ZQ4&A3Tn0rgravtM~8y5gp=FS)I=>xRl0Jq|NT^DcFQ4bVrYFGa$Ovo}PCwYYnwDK_Ec(vTL@N@Vl1@9W~M;mZZKiWD0V-K2I>
CZTO1{XG+qqOrJgOd6wUpzi=?vF=6Rn2E-+UzrbHnR^GX>089Nql6ieP!sg&u4b>WK4J+J`b4n7bz|fiqs{i0U$V&dYRYBgPV+A2#LAm`KzW-SjCS=}mLK?}
9PzbbKJ}cW_P)UcjGf8wz<--{Wl8@?c<ZX3Pa_M7{i20XMIi5Y06mumVPQf?#{c1LxHK`4bg=^hnM~g+ITzK{1G!!)UXq8klU$pglbi)9ug5p$n2)IB@eEgf
BHE#C3u#?(4nB5Jye}B<0VRiZAA|IcALc0d7W={6nmc%biJV?f&-{?X<Ni}sRWR^MUqS(s2^_=fB;F^V%nC;|h3pO4f4V2LCP==tpxYJ}EE>^<Xm3d%UdW4?
k=%5Wc>SC|fbi#fb+@z*9v-%iMk6=r07Rfqfr?A$VIPp*0k)3Wc&RX2NyyCtg;h`i^rC)9y7|a1AsYL}`=3p8cVm>K#Cd3iGb5T?Ou^TnpW$A5*&m-DrJmE%
yuJV`5x>A4vbe8AY3><tn$3h`^neypuCu&2&aj*a-|E4U%9pYgj`&a~hKGk9om;*>a|MN7NOs$iQSZnitnleFwi%U~ydYsfe9@(BjLYJRrJ5p^NQZ$UIh=JP
yTy}}1GT`Y+L+tVhllnn$JpAg&l@N~aY=kz<`GJ4qmqHeSKSO7n-oIAARgdZCbWcH_;}t%%@kLzpFCS>>+78{K4SM*&ZKOKc_zd{)|G5+U|zL+vW(;!8I|F=
nU@>jnI1#VL6)P?*guhVIz*~xQi=Q7LV??UL|aXPHmrOHMGKPa{>z<vuS?`#fk(aah#}$0a3(Dqr*WalcFBK%NZ61|>=ks<6*_Jvl3U-C=C*a2@N^=zjnLrf
jF;e@UtQva&*1yfme#LVET&$H($($>lUlRs5<lk>F%vgf-QNoJDjD{An(JQV+U$Cha-Z%h`oh*COrnf0e=7eZ-C1L;!DhkI22u-rjP7bCQ;JlxgLg{*{~;`q
L%#h`xaiSteKSlSO`nLRiZGw<InWz_B_+&U9*0kGk>n|^KwFO)y3NrbSiv&8be&Xn&&ob%$YtvLKjxyV9%Bv^AN^W{a{4UQ!Z&<VL`Ajf`G4fRr|=-ugCh%(
xS3HziC+sh{b-b*eaKDF?T+aAm^aGDe^QuTUVuM33f2^JA|qOH&$Vc|uzM^<%F(MzSJ>=(s$5gA=&VujI=X8NP0iV4a>?nP!9XnR6MUS&C^Jl}a)D6_ojxON
$DN5#L|YuI#4}!{f|mJkzHpwv#c;0WH5YFud9j`wW=?ARLiZM$#f>I|>>^NG3<WG4T&e!<^%F46QW~Zvj7QR_fwn&X<gX4Ef;-b>5tP%i4L^1J*mg5}%)YBc
QBd3_tbc2Do7wa!nmd+HYYUHrZ#-G%ZjoZmg>tJS%{vekt#-6J(-;E7NlZhZ^8*i_8`vo}jDJ9eYU6sdJEnU6)L|~Bt$w+c)uM%EiR=Ws<EZoN{*2!@t;b@j
_WbOblCIFQ=2R0Chg(F8SMuPnq07aH0Z~sd8<V6tw2cWfa!PXEOs!l@2NY&FGn3$%bAxlh)`<c4=%c-A18=;elm3r!c|1@^jZ|ldvU+K+y*i-{2IwnpK#pUN
n$!Bp8>XZ&@6>i#tM1g_1w)bdlg3@FcRHu&r(M;D-X*Q(i<#_$!!TG#_?AFRMN@oz-R9|QY>FdzLy(p7o+x&vEP)B78B>0ZeOG)*-*H`c;ZN_-=M;f<&1UTk
vNXgQ;(abqk%YX#ESV7Yf)+AzJS*BpC#Ra@PKar*vg@J4noFUiJAY=HGvXC!ZMl&QPg@+RN`T`JJhXXuo~Xt#DsUw#eOVqfzoaLx#6libWUC*Gt1u`^mgbA<
U7J<6(*e`Sb*+kJ8{_}i_FxTID&7l_o@|t7{SYxhDsg()MEK-c-Lo=~f`&Eq4cGK%dA2wX(*`Zxhhj(dJm8CZ$jj!k`LwPJtB40ymK?snt@oS(&A?c|DVnn{
-+${X{?mf<>h31XwO${5Cmqs?ekIb1nDFe<j6?q~wdILjXHmv43-00U<!DnAuY%$g)8)nE(8B7;FKIRPAK*hxyn?F5wDF6g?!d}bDQk~iB@Z0>upG3-hF2_i
EwSlxGF{&2#zmo7MNRzJC!gMlTNXr?lO?vr>0MVM<|&W2QyNmBXiIzI?QCcAd+C6=79}5kwo!mBw(0X*wNNB>eoCw_tspficP|^<&QcyYw<%!mgyn|-x9vwP
2_bOII!SBl9tvd&j|eeEje(jo(Jh&4<jl0XwVVq6EV!fDIz#iy@}&t^tmLHcdszF@j$Z?(!c6INM!vcoLsh@GTQlog%e9?~z>;p24u3a<rtcqwMT>CZzjKrh
sm6TVc<o{HzGGweN#i+h>&f0EJ3!M{8nH<*&3dKH<(d#v{rDHN{&?8B>q{m+w069@FM+15s0(`>4N1IbP=UAlqwT+~I4#GTl58LBh-@Om;wPrKLrg!uW11g7
Sc5hZxu%ne+A(6=VfGHrl&R54*5nDRhOoS^0G`9I=fr@P|9FaQ-rwvjp5PDGk5uXz75~{c)t;l!>^1D)wrkN}e56EDhQe=6<ta}_vxG7OaPHV~UuKWh3y%?z
$J9n_M^0!tyuj8qn=1X%nqYBQmHV#yxykAr;}>>4WYs=!bpX3$czzWh^}*iRMwM3>CoRIoGh+R>s+;k@vb?#n-IsOOMyQ@qdc1cT$9o`4t@_LUN_>aogV{ap
VrIklt5bp6xzzh;g5~`zc{`m0AoB{%v`N?GdVFVI4c)|`1GoK#_vv<XrMgr_y$W;AWUzI0jz9H?XWU-ELQ{`s@AU+=SM0^?7Gv+iWXgV#N#0dy5KEN7U_Gig
WMMz3G_eCFy3VVG+)vFCL^)uEqkiOGb#ca>S2Z2PP%)N0zgNu(cuHau-jlVq>mZ7n)1OBI!oNWeTuCY#^^~NIvf3NY*)y9bG}E}kw|QE9{*^y2tp#*7UrhRP
QkPE9s!1Br0?Qg75!~uoR_V8a#asuOB!oU)8I`SlOSf@k=aquoMhN@;h8qo!%(vI}0}~Kvo)?)u66bL=2UDl?WozLfJ)s)h@dY=I(}BeY2CIHW`FpMKZGXh7
)EqbZMHxXSgC$hmi+HHQ|2tM}Vl^zxlP45@v2p{s{<=7@duaS?<L94S^}B<#!*_+65a}6ruB~@Ie0kRe3VV&))$(ncrnCIJgT0WEvO9DqsO0`8p4=6bk~fT_
XCXf3atTK~9Isg<SDh857OJ8c)b+<#sIXmVK>b@NUzSes80PaXxdl9rA`+<9qhCtKE4aN9S=T7y;DPPcoARtdzaFPhsWSWJ@{>M+ZeEMyc8ty|w(Q~e(xi{i
p5l1yxVMbBG@i<zd6)Y7jN8ufV{#rzyPyA`-%&Qt@>k8V`vc6oic@gEQQ=Cb6d^Izwh8%!`pJ9Uv6w>hu}j$Mvo-KVle^jcbHxW}?wQ6~4@ZJN&A0DqNKu`t
4?-mE+|FAfYRqrfxuY)bM<&}ZecDyZ)`>I}6OM28Z@#Vf{T0XV_Vq#52zy=5N<0y=QIK9Xk(Q>*It6I|^h2(g6kqFE^(lY4r)(~Ryl;O0@m+JuXN%3SMN7*?
(c`M%W1JCHd~md(W#sn@iIi9SzewCi{^h+qsFsiVfm~g)&U9|v&DuIkLt~A`43WtV|IDz!@;3x&vf&}H=LqH7$i*j5+OaKNeKCC;e+~vdrK$+K0S&0lxgpWV
l;BrEo*Zg~rOVVaZ8qr_CKzrF+>#o<`rhZtATeY#U&M7*q8u0XV)WMjx^pIkk|eF?>IeK8sMXx-LD%m%YVwsU(ogGA)7CUYh0J9|R8Uby9}5$|cE2sJc4+pH
ENfv}F@Yq?U0L1%PYhUPqBXrjh((f<OF^`Ao6+rS*VT~jG@WPvxTF==GS@Kw7LUQrp31umdch%_73p^i;crL=<Uel_Uprss{^mmb>whmCLH~?r)0JDdK42#h
^Vpu9zzX85r|;>FTmO?4A4bD;?zVi$8ACs7W*a}<K+5?oPRX>>-jk*jp^M|VjRJ2HfxmW>S6LOR)KK@BWiZ1jbb`RhRrTyOv=z)+;gxWBN7tQ(HjmpNqK&%f
7`*S+>@6lTV!5VwOyEMH9ovMhR^c=J#@k<H5CLsEc?J?xDUGsxe5NmVV6yzC$1NwvOPoqS>(sMuXus~Wv39#m&k6whZBG;~oE;FBDmqdivEZL?Ul!YynR{5)
!VP%djPb9`ZXwbm9TM58v2S!&)fnej|3DX`Ykt2-C8jL^RDDBtU*2yAVdfDMw&_)6h|nZA50cP{1Nh+TA#bVQHi*GLl#?RVGmkTG2;d9)$=FgLy@;lDygb|D
9WZH+JM5VIq<wmvIgCn8_0<Q1HE+evjDzx|y@6T3@FSnw0D%pY6Eaybpg6Z&1q-~^#>0JcyaKysQbd*iQRu9rg$WIrZ-^w@tNZmGx|he6Sg`+)E9_}*_3_qW
D2ATW=QY?@6PwXVy#9kv-V1auhBPKU<txpBFYr%<ta?@UGf~8I;fsPFWD3m*NAd3iM`~o;I?97L{Z(JF6u!`EqcK#H<b8GK14%TCx(t`jB^r|pAb^~or3|7*
?S84!i0pqBlIE|<eDANgvqGuAZjEJi^iZp&piEd-&F$xG|ApkPSjWV=o-0DK%2eA^4#GQmai%O9-W&@ES}P%KXrZPyx-S0rlMobCbX2FXC{bAHmh+8X<`rke
`Gl_YwhWmFH3O!W#CdaUi~B=pI_{XevmVSmC8{1+NSL`+wyHF|nB4ZNX-XFqORZ(TpN(qaRiS9b7(ckR>y-;U2nTzP?cR63q&(^mj*7Jz30EM!e%c>)K2$un
etajLfzpXU#G5PExH8+VIQN0GcaCfR!TnN#^UKceiL%hSB|Cm+oD!WRU-{4<DA{sp{^3*JVMEiAMdyQ1ooyh2iy{8ZAO5Ms{tvw8z4cKgn2^Jsk}^Qq^tH5@
bF9(It2OC;rD7SqV++VaA=9r4nyWUz!D4UpPf-KpK~rX|u3j3+{EmyWNHAwAnd2`zBW>UQ&a;GK`ccvs{Om-#xHdIORv|$%6ah2NV7y{jCg~p@AFYtUldL~z
S6%PHI(AIeI4WmW%eo0zsY_L;PBw@D9~>_^S7q&3Rij#rziEb9hCQ$BS53BZ1PUC!p4t;Xfd8?AcV~?`d{7VfY0wR9{+krdRV_d9ZYBNfdZBH0>Z~Rr1h(Xw
{gR345Yqw;g>-ant}Y?!u<YL!$lHljpySonfg3j{0Ziw|=gZ!3zNaI-j@hg+%VnP$X(mRn8vtZ_fT#o64-J?;DT&H{ai<Mr98Btaw`^-+Z>LLnAMY%_w2jQo
x{EVz1xQtfMVdSKOAOukM+0#-$TdJjld!>EJSl0TOc&CCQDFh6EZSRA>%`x${o?FA+fk}GKw|5bmNzij9asizYQRJunF_fbbQV$Uw5XtC@B9AwoN-^I5zE7x
<Z@N{jss{TyF2L{7`+)s{jRx?zZ%o{Oi|RU&o*Lf5!S<@Z>2mzYr+V%IXoL;)-5cpj}tmP-ks1V&?ZYa(zfK#Vr)UgW`aJ$f;TzPOfOu3`~|%yWAMrK+4V0#
kIm|EskDI>D}w$o6;q$c)CwxqH4l#&m*IfVd}0A|aBz$=YX{=BO4eE{N0mB0VN)tYP&#ASaTeuF>FX2a%=Ai=WJ_wfV+OBjMd6#BRfK6tS;sgEJhh)^FfdiJ
#t&H4@XuWU%nHR{McAelfZSS^A?1gFe+CMKd^rj&l>7|d(K_{!qC2~~b^%0kWm3YRRyu$nrDR3XS^jR@%%rpoiK3Qu#+yVF5;nj$q~sBH_pYWAL_M%le9xmf
rOmi%Tn+E4S*6>!)7ZoOCic8uVGYiVLO$pAw(3;fsnJn{%7IM2EwiiG@=J|mc}MI&sel%XDRmh#=)P>YtI1IM=O;?Mr6StLN#{a#N=ove1u8rD{+2gUEyn)z
GGZUk$Q&BJVna8olIZU5JC@&X4AD0pfGPUxA;3Lk57O?bqQ^AqMAhbL@U!S@UO>S9W&sHO_zD*Ufjj{*aCsSVnX#>bqHKvcy!codgJv0?KinOZoVwrg4uX8P
SLU*N1qKOKAKl5wZMIAXVolx7C>{VJhsB@7d_X`ijS7I2L%J*q7|Cw(fsOsXF{frmX2X&pO;%MlIV6y-6JwgoE9q4v({-$SR=(E~8h~TC0IIGFuthQcKYmhK
Wz{HYcc1FgOT~Al?V~>AvG!-4CX$%9*t{~^UL+GSX;dFu-pNZ#LXJ0iAo^n7^53i^iD!A;!Nzorrqk_jc(@%_N^`7{ysw=VUlqeRL6g|DidS_OTF}Ycnl3(5
YDAlT#sl(lel8xDnesi7spyujlJ2Z;$t3LQk6k>gBB+P9v}KLu-~G|eR1`$E9_z%@t+mn}NWSGzDIz1|L=pGQEOe(#U}TWR+IAN=2noXjp_^lfSc0G73Ud~U
*3~ktnDHQa%2$b4(}3(teznE(Lwdsms@bkET%9yxzzg4}TZdL#xh<R_F%xpzqsDHx;VY2dE+?rR16S!9N?wHEK^LF>kXB~prd$@o4da@*E0pp9ob~J?4}~hC
1?oZ4e!Yu6fuQ9UE1`2Psxl|DKc}`<$wpwUf-{E@6SNCaKaIJ#`e`>5?=aU9L^!*lP`?MD$<7jI-L(^pR>X2~&0uhjw8ck_%XG2?PKbn@nfBBziA74Q$71LK
^V8R8h;+Ci7BJ7_sA=X<s<y8ZWPD`Jk2iKEo7BZ4{rr2*SQ>;^Cwd~HEpo*CcXV0>u^6~h5mnK0v7E7~zC`@12Em!klf@j-5x<|dYH>y@LZ;SuUt8xA3`(Xe
ubp>jex9VqS92~8&$Wx_f+Lw{sKaMXj`r`Q{FV2Eix!qYytQ&M4Dyu<%3K<+sb*|DzB^bZL9hHJkDZS>0NM)bL^X<vkfAiMR9ma3O{A%x!bum#P~$2c>N5_y
V33kl3QluGFlkfCilu?dH%YF^qQ%#&&ULa%i9iK@QjNvT#D__n!D`26rM_}8Vp?eIi<oX{(SasGnPOGFSE7=wy>PAbe6TTD#96znmvJ2NB+8Gpqj5^6NRZ(7
WN|Z4R0LkDyOz&KjA3U5UMvHeeTvUG&GiS>s#++l9aGE}jq}$ODqnTV+v%sOX_YlPG|89ANq#Dg`ncVMTcwh`t<D<mEkx#&61%5zD|EbbyOR>{@dGA=qG5xS
GcgC4`So8WoSt+iWZ9^D79TG!6jB0>9jno@p6en{F_>SK!gjNYY?Ru{dD*@yd;bohTV?_7%}RBhk1KJF7T*yn8KT=Ul1G(`e<_FAittnC6gd8_dTd+r!BH;e
5`GYyn?0gJJgpOdlbQaru#Il>l1uV%JqpvCYaJ9sX4KnsX=BwRcWse_t`cfp!5(JUpL*s8!IJ*TQ%i{fv08pMP<u39r}Aue|Aw-=fL=wcB{M*w>+h0Qm-~#A
x-jn@hLbwUMo>uO=<_>y&Eu(@KrfM(B1ldDsR0Y`yBEDtWgqHVv|G$px${S78A~@q=4K_bRU7CO#wE_jtL{Sw#$T!17^0jGzbVa%n<yrDv;l=I?L$>&srGdu
ko>ty9ak_QS<<;HI6ci*wAC^T2MFx)P{_<D?CLx%;4rDAOIQ|L-4uZqd{T=GwB;C<b)O2;lq;@(77OjQ@Eo4Bu9Mk2Ic8yS!Pn6U5~`InL-Lywuj-j7wpNCw
hZ@)-qv_{nTsH{?2g9vJC0rF4qyo<PA9cX5TU&+Ac_?Y}qGX9{XF23+|AeRGY*;i(6Q5?5iMRH>rM5*Z^Lodr0h}Qf+r)V~=Xh3?E9NnwMn_`=N~)BN$-d*6
r+9<)Ms(a#;)~iN3}(5D>Tt=rbW{%0XdlE+D%gZHr>Rlv+Os2JpLO&tKYDOxEU5tF$Ijl`g(&~knmjI|QtHbRJ<wK(I0l+xEPGj56Z8t|eX}$>Xcx73vFm6>
iS%+OlY%FYh`UDEG<&jcwU!htk}GGCW)c-$h}WTE#I#5WQhAc6-(9H^)%ppVx(D!7BTf}J2}nbVBII1WP6(eTLqxCXkcsRC;LXLn=uoVU^iKP9M?uPxydAY)
WYjXVb}s!`w5i7CRKkcFXZ^kp^u#`2&A;Cggy08q$?ermLT=kT74`VMV4B(sTUb5wgcIy6-3-nb$Y{-B7ML8gMfE5p8@J0vVLvpxKv0&2m=HOV`>BcO{KZfw
N<NM#=lIAWFS)n!{3qvJSMQSU`^<GxCH(zR`C^&G(Kv_!6w`Hiu2!Rvry^jq)bL73XX%Bx7Y?+i>3-3O)-*wOBG{KK6N&5nP1(h3?0Zf|b_#~Gvr{C2&HU|z
AtGg(4fN><0g$q34UgDVzgf5}RR~^937Iz~@$?(C`jw;L3OhyFRS9L=#WkZUBK$Ctbm-GAR65a=PmF24cl>rpDu@Ik%nt1|i3jj#K&f!eWHmlLBnu6{-r`_}
YCvJgn-vs?L?H957A<Is=ZHLA>l2T^qSChE&76j%;@>D>p5O`2IY_AHD1uQTU>JWF!65C~sl>y8)}y0`y@V>>Fz8Nv5nv7!wta}_o%PYjpR-*OnM0^0K-!=H
T-V!B)itYqCt-5~j`7I=$+s)h6M^(N#h+a<C(P!woe_aa3p+TM@HE_0OO_!WtjAn#1~)OWnxJg{kPXqnq?baV{m>9=RpnBVGnUV9A&uicj(IlH^}%O4_5uR<
ACY<IS`pa+mu64N`i*i`Uzaj@<Tom1G||Cg%&D$Vunt0N&q!tb=*>L3sU40^GTBQ?bGJtA>R<5vEj<#mM4<Bg>L)&el-bA$W{mtHOlXT|nYM-P2|)u8LbeA2
Nq>a8FZB;kn;!4lcZ0M1qT!FBE=fNorg_6S8ge^2ccc)xXXmzi>@<rj4-0+4*vywrqy5$oon@a|mz>0ABAeU&Z4DAaC9*sDqfUP)4NHcyo`O3u7riwxGZ~0T
EFa~<6B*R$)b1yvE&uf`kG*uuJd<9M+JMRpBi&#1=szCv?GdG$UoVd<w<YDF>*2!sZQwXeaV%8f5RhTndkTes6~TD-AzBFwf~MLF+y3E?!FB$H()-6|VRJMk
my)g$Er^6mn_2P28Po0-y9rZG&AZ7Z+#iN_Ec!O$0%9sf&4Z-#I%YF~nMCc#Vi=96Pq-kO^;vtZza12=k94@{Z-=ao)T74<rb?_aXoh8^%9YhdEaQtgg8I<y
)p00W=gNtJI`ifxcqE*wEmb*eJjHB|fFns$=TB50rp=hTKTdoy{F2aPP>-@gWJCdcsg2q@t4CBfVQl#nl1`XU_X9oGNYEs%kejwQ$vmfE>3Vuy#dp?k3VxJ4
V?+SN8Ta!Ygaw^V3Uw|=qcd!4A|T`eOVg?dWDCoENchUIO*OBrOmp=Pp@ZKk08zzSMXs06dz-WxW)q>Kdx|5}7qTDWT#aw-=Gd^$k{9%&;N?!>-(mNp1$^P0
VPZ@;-(X(-Ow|nJT<39~77e5F)%QsG@WK_nY-C_%MB0051#nzdn7rcOcM1);xlQpU(zP%9lyt%nHr4EcB=akZzJoon$*e?T(`F;K6ahbwq$Sc(tBb}38dL>G
?e@PfEC|T_Y^MD3Qs+CW?y)I7&O|xDfsX^2UfR&NO|<o#7pd!i{+-e*9ndC-=T?s0dPZR<_L9Tj?N7jb?|i~@XPSif+xfDbVJkuxm>peCmZcqC=(Y;T=T?!l
69i)^t-TYAX5F$}_0vFU=c{qbR$MZM+=8fl$~&_L8=HFzb(XUH<#N)Y^StQ4i=O7XOJjFLPuqNmXZ!qigRet7=-OiYN7GB%+yAN!vcL%bBZ+xVQj8D#UK1Op
mFL@X7ogQ2ssAq84hS;;@|q(I`tgxySR{>vrLx_JYK>?)1wtXAA2hQbB`!x#xhzhC_t}0M56!4-q6Dgja<zvpEEmE9Iu(^ZVe!b{%_-}mEsoafRg!NRG^Vv*
@~eE0P18-3d8Uv#EAd0Z#mI}v7&q>dj3<6W!RbwDcCS}tct`071nAbmv)dO1kKwgPOGgg>BH1b>dz2G5CZ(F|#8Xgy7#;Rb{mF+uW7QjFh3g?UfNMFowF?2y
r9h2z%QQYWea_=K0uT0tLa(&}O{uN951Sk3Y9Tt2(J!;5G}FPXG<kO&#F$vL#Z?VY>wLCoUV`N}bFQ23Izts=N|&o4E@Imqo0l9fwuUxLJT7OgZ0B(8I2=a2
_y_Ja2^NjQGP<Mx6xq1O`IF4fZHcX)?eKpZ<jrQkB(rDe(-+CA$7eKv?ln$ExnPoeQ}Bo}k&JpA3kwbR@c#qtdqRl
SMC_A2_B85_ZLIB_END
```

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. `pkg_r39_coop8f0b_step49_w16x_clean` (`85.417234172344`) builds cleanly atop accepted `#1` `step22b_w16x (6f7b2fd0)` (`-0.229858` vs `6f7b2fd0`, `-0.302471` vs `ed7f4629`), stacking `W_CV = 393,216` (`16x`) `38`-pooled-cap amortization (`B_win = 595,553,000,319`) with `n = 8,192` held-out A.1 (`3.22B` CVs, `1495.825/1494.538`) and `n = 2,048` 13-cell 7-carrier SMC (`2^{-74.32927}/2^{-75.24240}`, `G_WIN = 5,123,895,621,553,239,660`, disclosed `H1..H6`).

G.BR Branch price. Identical to `8f0b8121`, `33cc2f11`, and `2b610ed1`: narrow-condition branches, if/else join jumps, and the final unconditional `return` are priced at `wasm.control` `branch_if`/`branch`/`return = 192`. Testing all `16` 64-bit limbs directly via scalar `equal64` keeps `0` online `not_equal256` branches (`owr_cbranch256` keeps strictly `G_WIN + 1` outer `unsigned-order256` loop-header branches at `1,532`, plus `1` final `return` at `192` in `online_branch_if`, matching L292 verbatim):
- online `owr_cbranch256` (`1,532`): `G_WIN + 1` (`0` wide online branches in `S0..S13`);
- online `online_branch_if` (`192`): `G_WIN * 456,897,617 + 1` (outer `G_WIN * 456,897,617` narrow branches + `1` final `return` at `192`);
- online `online_join_branch` (`192`): `G_WIN * 163,545,470` (`0` `G.S2` extra; includes `+1` `goto outer_loop` back-edge in `S0_win_exit_abort`);
- `P0b`: `6,197,168,249,929,065,615,215` in `preproc_p0b_branch_if` (`192`); `0` `u256` loop ops (`preproc_p0b_add256 = uorder256 = ctrl_u256 = 0`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`: `BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab` all use fixed-width `<= 15`-bit `concat(0#17..19, addr)` wires unconditionally `< 32768` (`0` OOB cmp in `S8_S9`); `S13` subtracts `8` `store256_checked` compares:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `25` | `25` | `24` | all `192` |
| `S0_win_exit_abort` | `48` | `49` | `1` | all `192` (`30` pooled caps + `1` outer-loop back-edge jump) |
| `S1_cv_fast` | `107` | `107` | `39` | all `192` (`T3_par[p]` hoisted + `1x/CV` 5-cnt + `3x/CV` `c_slot` `14,221,312` + branchless `g`) |
| `S1_cv_slow_extra` | `14` | `14` | `13` | all `192` |
| `S2_pf_1w_lo` | `4` | `4` | `2` | all `192` |
| `S2_pf_1w_hi` | `4` | `4` | `1` | all `192` |
| `S2_pf_2w` | `5` | `5` | `1` | all `192` |
| `S2_pf_b18` | `7` | `7` | `1` | all `192` |
| `S3_bm1_fb` | `2` | `2` | `0` | all `192` |
| `S4_bm2_swar25x10` | `2` | `2` | `0` | all `192` (zero-leak `t_dummy`, `0` thermometer, `inc25`) |
| `S5_slot_u4_bp_slp` | `2` | `2` | `0` | all `192` |
| `S7_claw_s2_setup` | `33` | `33` | `35` | all `192` (`W3-1` `res_d!=0` hoist + `ok0/ok1` + 2b `nb` + `is_sc_lo`) |
| `S7_r0_F13` | `1` | `1` | `0` | all `192` (`c_s7` cap check only; direct 1-bit `r0` wiring) |
| `S7_r0_F24A_C1A` | `1` | `1` | `0` | all `192` (`c_s7` cap check only; branchless `dl_0, dl_1`) |
| `S7_r0_F24B` | `1` | `1` | `0` | all `192` (`c_s7` cap check only; direct 1-bit `r0` wiring) |
| `S7_r0_SLOW_C2` | `1` | `1` | `0` | all `192` (`c_s7` cap check only; direct `dl_0`) |
| `S8_S9_SC_LO` | `19` | `19` | `2` | all `192` (`14b` direct, `16 equal64`, `176x+81a`) |
| `S8_S9_SC_HI` | `18` | `18` | `2` | all `192` (`14b` direct, `F34 r5_1=~r5_0` merge `-1 br/eq`, `177x+83a`) |
| `S8_S9_VEC_F13` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`) |
| `S8_S9_VEC_F24A` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `inc23`) |
| `S8_S9_VEC_F24B` | `19` | `19` | `1` | all `192` (`14b` direct, `16 equal64`, `inc17`) |
| `S8_S9_SLOW_C1A_VEC` | `19` | `19` | `1` | all `192` |
| `S8_S9_SLOW_C2_SC` | `21` | `21` | `4` | all `192` |
| `S8_S9_SLOW_C2_VEC` | `19` | `19` | `1` | all `192` |
| `S8_S9_SLOW_V_SC` | `19` | `19` | `2` | all `192` (`14b` direct `ncb_s, rh_b`, `16 equal64`) |
| `S8_S9_SLOW_V_VEC` | `28` | `28` | `10` | all `192` |
| `S9b_limb64_filter` | `1` | `1` | `0` | all `192` |
| `S10_s2_y_f10` | `7` | `7` | `1` | all `192` |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `3` | `66` | `0` | all `192` |
| `S13_good_pair_verify` | `13` | `21` | `1` | all `192` |
G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). Section 4.3 evaluates `s8_s9_common_head_nb`/`s8_s9_mid_eda_nb` and `s7_r0_<arm>` ONCE per `S7` call across `nb in {1,2,3,4}` and dispatches `csb_idx < 2` directly to `S8_S9_<arm>_SC/VEC` (`F12_SC`/`F34_SC` pooled), `nw = 0` via direct `16`-limb `equal64`, `B_win = 595,553,000,319`, `B_total = 3,051,677,667,097,240,842,526,367,160,495`, **`time_log2 = 85.417234172344`**.

G.1 Engine & Tail Summary: `W_CV = 393,216`, `B_win = 595,553,000,319`, `nb = 456,897,617`, `nj = 163,545,470`, `nw = 0`, `B_preproc = 126,236,750,673,056,334,655,527,390`, `memory_log2_bytes = 20`, `experiments/*.py = 65,148 B`, disclosed heuristics `H1..H6`, `G_WIN = 5,123,895,621,553,239,660`, `mu = (1495.825, 1494.538)`, `p_tail = (2^{-74.32927}, 2^{-75.24240})`.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_step49_w16x_clean: recomputes B_win, B and time_log2.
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
G, P0B_BR, T_MAX, N, D = 5123895621553239660, 6197168249929065615215, 1156578427504271818752, 67133, 59073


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


JOIN = {"S0_cv_setup": 24, "S0_win_exit_abort": 1, "S1_cv_fast": 39, "S1_cv_slow_extra": 13, "S2_pf_1w_lo": 2, "S2_pf_1w_hi": 1, "S2_pf_2w": 1, "S2_pf_b18": 1, "S3_bm1_fb": 0, "S4_bm2_swar25x10": 0, "S5_slot_u4_bp_slp": 0, "S7_claw_s2_setup": 35, "S7_r0_F13": 0, "S7_r0_F24A_C1A": 0, "S7_r0_F24B": 0, "S7_r0_SLOW_C2": 0, "S8_S9_SC_LO": 2, "S8_S9_SC_HI": 2, "S8_S9_VEC_F13": 1, "S8_S9_VEC_F24A": 1, "S8_S9_VEC_F24B": 1, "S8_S9_SLOW_C1A_VEC": 1, "S8_S9_SLOW_C2_SC": 4, "S8_S9_SLOW_C2_VEC": 1, "S8_S9_SLOW_V_SC": 2, "S8_S9_SLOW_V_VEC": 10, "S9b_limb64_filter": 0, "S10_s2_y_f10": 1, "S10b_a3_sz8": 1, "S10b_a3_sz16": 1, "S12_f10_dedup_f8": 0, "S13_good_pair_verify": 1}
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
for n in range(2827, 2859):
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
assert set(JOIN) <= seen and len(seen) == 32
bw += 407200 * N
assert nb == 456897617 and nw == 0 and nj == 163545470 and bw == 595553000319, (nb, nw, nj, bw)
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
              'preproc_p0b_branch_if': P0B_BR * BR}, dc
B += sum(dc.values())
cat = {c['id']: ev(c['count']) for c in led['categories']}
assert cat['owr_cbranch256'] == G + 1 and 'owr_not_equal256' not in cat and cat['owr_uorder256'] == G + 1 and cat['owr_rand256'] == G * 786432 + T_MAX
assert cat['preproc_det_ops'] == 2**58 + 2**47 + 2**47 + 2**34 + 2**32
assert B == 3051677667097240842526367160495, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '85.417234172344' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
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
mult51b = {}
for n in range(2827, 2859):
    f = [x.strip() for x in L[n - 1].strip().strip('|').split('|')]
    mult51b[f[0].strip('`')] = int(f[1].strip('`').replace(',', ''))
h_specs = {'c_pf_1w_lo':('S2_pf_1w_lo',2048),'c_pf_1w_hi':('S2_pf_1w_hi',2048),'c_pf_2w':('S2_pf_2w',2048),'c_bm2':('S4_bm2_swar25x10',32768),'c_slot':('S5_slot_u4_bp_slp',204800),'c_h8_lmb':('S9b_limb64_filter',64),'c_s2y':('S10_s2_y_f10',4096)}
h_n = 0
for th, cn in re.findall(r'ge_c\d+_(\d+)\(\s*(c_[A-Za-z0-9_]+)\[', '\n'.join(sec4)):
    if cn in h_specs:
        sn, mb = h_specs[cn]
        assert int(th) - 1 + mb <= mult51b[sn], (cn, th, mb, mult51b[sn]); h_n += 1
assert h_n == 8, h_n
print('HOISTED GUARDS OK', h_n, 'sites worst-case verified')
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
assert len(a2_raw) == 26624 and hashlib.sha256(a2_raw).hexdigest() == 'd0d94dfd2408c4405b6ef936e9d25d4e4df576a7a1740908e5e9ed98799c4738'
w_t1 = w_t2 = 1.0
for ci, (tid, md, tr, tlcb_tbl, lo, hi) in enumerate(a2_tbl):
    assert lo > 0.0 and hi > lo
    step = (hi - lo) / 255.0
    xs = [lo + b * step for b in a2_raw[ci * 2048:(ci + 1) * 2048]]
    mu = sum(xs) / 2048.0
    sd = math.sqrt(sum((v - mu) ** 2 for v in xs) / 2047.0)
    se = sd / math.sqrt(2048.0)
    tlcb_d = mu - 3.213139 * se
    assert se / mu <= 0.0014 and abs(math.log2(tlcb_d) - math.log2(tlcb_tbl)) < 2e-4, (tid, md)
    if tr == 'T1': w_t1 = min(w_t1, tlcb_d)
    else: w_t2 = min(w_t2, tlcb_d)
assert w_t1 >= 2.0 ** -74.32927 and w_t2 >= 2.0 ** -75.24240, (math.log2(w_t1), math.log2(w_t2))
print('A.2 SMC AUDIT OK 26624 reps', 'worst_T1', round(math.log2(w_t1), 4), 'worst_T2', round(math.log2(w_t2), 4))
ba1 = L.index('YIELD_A1_B85_ZLIB_BEGIN') + 1
ea1 = L.index('YIELD_A1_B85_ZLIB_END')
a1_raw = zlib.decompress(base64.b85decode(''.join(L[ba1:ea1])))
assert len(a1_raw) == 32768 and hashlib.sha256(a1_raw).hexdigest() == '8df836ac9c73390d17060dbb5ced4dfce1f650445f29bb6c39b751cf04549e1d'
import struct as _st; _u1 = _st.unpack('>8192H', a1_raw[:16384]); _u2 = _st.unpack('>8192H', a1_raw[16384:]); t1v, t2v = [1349 + b for b in _u1], [1327 + b for b in _u2]
assert max(t1v) < 1766 and max(t2v) < 1730
ln2a = math.log(2.0 / (0.01 / 15.0))
def _mp15(xs, B):
    n = len(xs); m = sum(xs) / n; sd = math.sqrt(sum((z - m) ** 2 for z in xs) / (n - 1))
    return m - math.sqrt(2.0 * sd * sd * ln2a / n) - 7.0 * B * ln2a / (3.0 * (n - 1))
assert _mp15(t1v, 1766) >= 1495.825 and _mp15(t2v, 1730) >= 1494.538
print('A.1 YIELD AUDIT OK 8192 windows', 'T1_sum', sum(t1v), 'T2_sum', sum(t2v))
with localcontext() as x:
    x.prec = 128
    _slb = Decimal('1495.825')*(Decimal(2)**Decimal('-74.32927')) + Decimal('1494.538')*(Decimal(2)**Decimal('-75.24240'))
    _pwin = _slb - Decimal(393216)*Decimal(393215)/Decimal(2)*(Decimal(2)**Decimal(-124))
    _lam = Decimal(G) * _pwin
    assert (-Decimal('14')).exp() < Decimal('0.00000084')
    _net = Decimal(1) - (-_lam).exp() - Decimal('0.00000084')
    assert _net >= Decimal('0.390005'), _net
    print('T4 PROB ARITH OK lam=', round(float(_lam), 8), 'net=', round(float(_net), 6))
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

Placement. `ADV_BASE = 0x3f40`: the block occupies `0x3f40..0x3f7f` (`64` words), at the top of the unused gap `0x3d10..0x3f7f` of Section 4.1, just under `OUTBUF` (`0x3f80`). Section 4.1 places its other residents (registers, counters, RO constants, and complete Q9 code+stack allowance, at most `2,384` words) in the `2,544` free words. They and the code are placed outside `0x3f40..0x3f7f`; `2,544 - 64 = 2,480` words remain for them. Peak memory is `1,041,404 B < 2^{20}` (`965,120 B` tables + `8,752 B` non-code RAM + `47,004 B` GCC `-Os -mavx2` `text+rodata` + `20,528 B` max stack, `7,172 B` headroom), and `memory_log2_bytes = 20` is unchanged.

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
- fixed shifts, rotations, wiring (`sext256(bit1) := concat(bit1#256)`, `concat4/16/32`, static fanout=0 per `collision-gates-v2`) and `~` count `0`;
- a helper called with compile-time arguments (for example `onehot256(11*s + k)` in `insert_slot11`) is still counted as executed.

The if/else join jumps inside the offline phases (for example `P0a` L176/L181, `P2b` L2154) and the constant-index array loads counted above (for example `recover_and_verify_core`'s `A[17]`, `W[15]` reads) fall inside each step's stated spare or its cap slack: `P1` has `>= 83` ops of slack per step under `CAP_P1`, `P3` has `>= 409` under `CAP_P3`, and the `P0a` frame has about `2,600` under its metered `4,096`, so adding them does not change any phase bound.

Where a literal count exceeds `e7f04bdc`'s per-step annotation, the annotation is restated in place (G.2). The phase cap is raised only where the literal total exceeds it: `CAP_P3`, `2^{33} -> 2^{34}`.

| Phase / operation (lines) | Literal bound | Ledger entry |
| --- | --- | --- |
| Startup A: RO-block writes, advice reads, `derive()` (L143, L221, L1259-L1262, G.ADV) | `64` stores, `<= 512` reads, `41` ops charged as `1,024` | `startup_adv_*`, `startup_derive_u32` (this section) |
| Startup check: `15 u32` + 1 branch + 2 compressions (L221) | as charged | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `target_compressions` (L217, L219, L282) |
| `P0a` (L164-L185; helpers L2065-L2103). Every block is metered in `p0a_ops` before it runs and halts at `2^{47}`, so `P0a <= 2^{47}` if each block's literal count is at most its charge. | init `<= 20` of `64`; `e_idx` block (meter 4, `scatter_9free_L2` 18, `cell_ok_e10_13` 28, test 1, `zero_dfs_frame` 11, push 4, loop 3, final `sp > 0` exit 2) `<= 71` of `512`; frame (meter 4, pop 4, `fr.b` test 2, `recover_and_verify_core <= 1,400` (L2083-L2084 70, `r = 17..14` loop 4 x 89 = 356, checks 12 + 14 + 17 + 6, `r = 13..8` loop 6 x 47 = 282, `r = 13..12` loop 2 x 79 = 158, check 5, mask loop `r = 8..17` 10 x 35 = 350, output 56), `count_valid` call and post-check `<= 10`, best-core update `<= 32`, exit tests 4) `<= 1,500` of `4,096`; `assign` step (meter 4, `step14_17_bit_transition` 4 x 46 + 6 = 190, push test and push 7, loop 3) `<= 204` of `256`; `count_valid_a3_prefix` step (meter 7, `scatter_R2_16bit` 32, `w11` 20, `f11_tier_all8` 23, test 2, `cnt++` 1, loop 3) `<= 88` of `128` | `preproc_det_ops` (`CAP_P0a = 2^{47}` at `50,099`, the largest `integer_caps_by_width[64]` cap, above every old-word-RAM cap) |
| `P0b` invariant registers `a4..a7`, `e5..e8`, `m0..m2`, `m9..m15` (L190-L209) and the startup check's `CV_351` and 16-word message (L221) | — | fields read by `adv_read` or computed by `derive()` (G.ADV field map) |
| `P0b` register-only nested-`u32` certification, `64,203*2^{54}` draws | `247,515,117,405,807,111,043,808` `u32` ops + `6,197,168,249,929,065,615,215` `br` + `2*647,335,231,050,556,853,786` `H` (`0` `u256` loop ops) | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `owr_rand256` (`+1,156,578,427,504,271,818,752`), `target_compressions` (`+2*H_p0b`) |
| `P1` (L223-L236): `173` ops per `idx` step (`scatter_24bits_with_R2` `48`, `a3` `1`, `w11` `10`, `f11_tier_all8` + `tier == 0` test `25`, `kap_of` `17`, `hi19` `1`, `hi19` test `4`, `kap_to_t2_idx` + `b1` `16`, `span_cnt` load `2`, `w_off` `3`, `lane` `1`, `pos == 0` block `13`, `pos < cap` test + `store_a3_2f2` + `span_cnt++` `27`, loop `3`; `+2` spare), plus `2,828` for L224-L225 | `2^{24} x 173 + 2,828 < 2^{31.44}` | `preproc_det_ops` (`CAP_P1 = 2^{32}`, unchanged) |
| `P2a` (L238-L258) | scan `2^{50} x 37 < 2^{55.21}` (`e6` 1, bit-30 test 4, `f10_ok` + branch 9, `fib` 9, low-5 test 3, `r` test 3, `cnt += w` 5, loop 3); `cnt[]` zeroing `128 x 2^{17} x 5 < 2^{26.33}`; `sidx`/`q` set-up `128 x (256 x 9 + 2,048 x 14) < 2^{22}`; `scan_best_span_16` `128 x 131,005 x 46,000 < 2^{39.5}` (per window start: copy `68 x 11`, insertion sort `<= 2,278` shifts `x 19` + `67 x 25`, sum `96`, best update `<= 152`, loop `3`) | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2b` (`build_p2b_q11_t2` + `build_csb_lut_tables`) | same `<= 2^{40.82}` core + `build_csb_lut_tables` (`< 2^{20}` deterministic ops for `K11_BUCKET[256]`, normalized `CSB_MASK[88]`, and `blk_csb_off` in words `11..18`): `< 2^{40.83}` total | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2` total | `< 2^{55.21} + 2^{40.82} + 2^{39.5} + 2^{26.33} + 2^{22} < 2^{55.22}` | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P_cal` (deterministic `sm64` 30-cap calibration, `wid=1..768`, hard-metered before `P4`) | `<= 7.04e+13 < 2^{47}` ops (`caps <= 1532 < 50099`), `<= 311.2M < 2^{29}` `H`, `168 B` headroom RAM | `preproc_det_ops` (`CAP_P_cal = 2^{47}`), `target_compressions` (`+2^{29}`) |
| `P3` (L264-L276): `615` ops per `b_idx` step (`projB_21a_8b_from_24bit` `56`, `s0_inv` not unrolled `32 x 9 + 1 = 289`, `Y` `1`, zero-band test `3`, `buck`/`tag6`/`pack_u4` `9`, slot value `2`, `insert_slot11` `215` (address, load, store `3`; `23 x 3` slot tests; one written slot `11 x 13` with `onehot256` `10` each), insert branch `1`, `h1` + `set_bit` `16`, `h2` + `set_bit` `20`, loop `3`); init: `build_s0_inv_cols < 2^{15}`, zeroing `4 x 28,672 < 2^{16.81}` | `2^{24} x 615 + 2^{15} + 2^{16.81} < 2^{33.27}` | `preproc_det_ops` (`CAP_P3 = 2^{34}`, raised from `2^{33}`) |
| Outer loop: counter init (immediate), `G_WIN` increments, `G_WIN + 1` header compares and branches, final return (L291-L292, L1251) | as charged | `owr_add256`, `owr_uorder256`, `owr_cbranch256`, `online_branch_if` |
| Per-window counter and latch resets (L293, constant wiring); compile-time online constants (L295, L1263-L1267) | `0` | `load-immediate256 = 0` (no entry needed) |
| `S0..S13` per-site primitives, latched loads, `rand256` draws, compressions (Section 4.3, Section 5.1b) | as charged | the `owr_*` and `int*` categories, `online_branch_if`, `target_compressions` (`0` wide `owr_cbranch256` via direct 16-limb `equal64`) |
| if/else join jumps (G.BR.2) | `163,545,470` per super-window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1258-L2170), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L431-L432, L1327-L1326) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L307-L1251) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |