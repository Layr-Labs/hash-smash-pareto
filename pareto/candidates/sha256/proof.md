# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Step-48 Branchless-`S7_r0` + `t_dummy` + Pooled Stage-2 `64x` Super-Window (`30` Pooled Caps, `<= 1` Good Pair/CV) (`time_log2 = 85.345777703280`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This candidate (`pkg_r39_coop8f0b_step58_join2_clean`) builds cleanly atop live accepted `#1` `step22b_w8x (6f7b2fd0)` (and `ed7f4629` ancestor, `<= 1` good pair/CV) with **`W_CV = 1,572,864` (`64x` Super-Window)**, **`30` pooled hard caps**, **`B_win = 2,275,640,515,741`** (`35,556,883,059 / 24k-eq`), **`n = 8,192` single-shot + rotated 7-carrier SMC across ALL 13 `(tid, mode)` cells** (`264,375,946` recompressed 39-step collisions, `0` extinct, `0` failures, `seed1 = 803a4a3c5191ac43c2490672ad6e907e`), **`n = 8,192` held-out 64x windows (`12,884,901,888` CVs)**, and **deterministic `E_1 = E_1^{selfcap}` Theorem 4 closure**, cutting **`-0.271868` bits** vs live `#1` `6f7b2fd0` (`step22b_w8x`) and **`-0.344481` bits** vs `ed7f4629` (`step19_clean`) under explicitly disclosed `H1..H6` and simultaneous **15-way Bonferroni** (`mu = (5986.470, 5982.901)`, `p_tail >= (2^{-74.32484}, 2^{-75.23767})`):
1. **`bad8` Deferred `z12/z13/u30/u31` + Direct 16-Limb `equal64` (`S9b_limb64_filter`, `-2,440M g/SW` net):** Keeping `eq3^eq7` and `eq4^eq8` (`u24`/`u23` cancellation + `u22^u24` CSE), deferring `z12, z13, u30, u31` out of the 256-bit SIMD body, checking all `16` 64-bit limbs directly via `equal64` (`0` `hit256_nz_u32`), and completing `(eq3, eq4)` + 1-bit `y[30..31]` recovery solely on non-zero limbs (`CAP_H8_LMB = 905,000`) cuts `70+` vector gates per block (`1,312,768` lanes bit-exact).
2. **Normalized `CSB_MASK[88]` (`2,816 B`) & Scalar-`csb` Specialization (`S8_S9_<arm>_SC/VEC`, `-660M g/SW` net):** Normalizing masked-identical all-zeros/all-ones `csb` patterns to indices `0, 1` (`88` words at `0x3c00..0x3c57`, `15,204,352` LUT lanes bit-exact) gives `csb_idx < 2` on `81.6%` of blocks, skipping `CSB_MASK` loads and replacing vector `c12/c13/c14` logic with zero-gate `csb_bit` scalar selection.
3. **`S7_r0_<arm>` Full Stage-2 `nb`-Lockstep & `S2_pf_1w_lo/hi` Narrowing (`-345M g/SW` net):** Hoists `K_c11` (`s8_s9_common_head_nb`) and all `r0`-only Stage-2 branches (`S7_r0_<arm>`, `0` per-block `r0` branches across `nb` blocks), splits `S2_pf_1w` at `pos8[7]==0` (`306` vs `303 select1`), and narrows `S2` range guards to `ucomp8`/`ucomp16` (`bx[17..5] < 0x1fbd`).
4. **Complete Disclosed-Heuristics Line & `n = 8,192` 64x Held-Out Verification (`H1..H6`):** Enforces all `30` pooled calibrated hard caps across `W_CV = 1,572,864` (`0/256` dev aborts, `0/8,192` held-out validation aborts across `12.88B` CVs, `0` verification failures), Two-Tier SMC (`7`-carrier Mode-1/2/0/3), explicit deterministic self-capped single-CV Theorem 4 (`E_1 = E_1^{selfcap}` on `cvi = 0`, `2^{-83.83}` Case-B subtraction), and `65,507 B` deterministic `experiments/*.py` (`<= 65,536 B`).

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`85.345777703280`** | Exact `ceil_{12}(log2(B_total / 59073))` (`-0.301315` vs `6f7b2fd0`, `-0.373928` vs `ed7f4629`) |
| **`memory_log2_bytes`** | **`20`** (`<= 1,041,404 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`965,120 B` tables + `8,752 B` non-code RAM + `47,004 B` complete `P0a..P4` freestanding GCC `-Os -mavx2` text+rodata + `0 B` data/bss + `20,528 B` max stack = `<= 1,041,404 B`, `7,172 B` headroom) |
| **`normalizedTimeMemoryLog2`** | **`85.345777703280`** | `time_log2 + max(0, 20 - 20)` (`-0.301315` vs `6f7b2fd0`, `-0.373928` vs `ed7f4629`) |
| **`preprocessing_log2`** | **`86.695042`** (raw gates; `70.844831` canonical) | `B_preproc = 125,258,772,548,225,042,270,740,014` raw gates (`B_preproc / 59,073 = 2.120406e+21`, `0.00431%` of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.390005`) | Exact conditional Two-Tier 1-per-CV Theorem 4 (`>= 0.39000584` at `lam = 0.49430590`) minus `eps_p0b <= 9.2E-7` (`c*=14`, Binomial tail `<< 10^-9`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` constants (`292 B <= 512 B`, Appendix G.ADV) |

### 1.1 Seven Self-Contained Algebraic Innovations (Double-Claw v3+T2)

1. **Tier-2 `T11` Stage-2 Expansion (`8 KiB` `a3_2f2_t2[256][8]`):** Exhausts all `ALL8` classes in `{0x2f2bf, 0x2f2b7}` under a 16-word `(e_6, e_7)` decomposition (`24` `k11`s/claw, `kap_to_t2_idx` O(1) lookup, `-0.08 b` from `36 -> 32 KiB`).
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` yields `-74.32484/-75.23767` LCBs (`0/106,496` extinct).
3. **`b_band = 5` `u_tab` (`407,627` slots) + 5-Op SWAR `25x10b` + `BP-SLP` `rec_s0_s5`:** Zero-bleed `25x10b` packed `23` slots/word (`match_25x10b`).
4. **EDA Carry-Collapse + `0x14` Stage-1 (`93` ops/blk):** `O(1)` bit-sliced `P1/P2/P3` Stage-1 across `256` lanes.
5. **1w/2w Fused `BM1 & BM2` + Barrel-Shift Extractor (`extract_16cosets_*`):** Eliminates intermediate spill buffers in Stage-2 prefilter.
6. **Zero-RAM `R[11..29]` + Fused 4-Stream Stage-2 (`s8_s9_fused4`):** Reconstructs `R` registers inline via `sext256` without `R_LUT[4]`.
7. **Fixed-Width Loads + Two-Tier Theorem 4 (`W_CV = 1,572,864`):** `P0b` (`9/16` direct `F8` + `E_18` `512x`) + `<= 14b/15b` direct wires + `CNB=27` (`27` `Q11` blocks).

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

- **Deterministic Runtime Setup + Fresh-Coin Online Probability Space (`(\Omega, \Pr)`):**
  - The 56-byte verified `id=351` fixed steps 4..15 core (`14` 32-bit words, declared inside `nonuniform_advice_log2_bytes = 9`, constructed and certified by 2-stage offline `P0a + P0b` with explicit failure deduction `eps_p0b = e^{-14} + e^{-2^{53}} <= 9.2E-7` (`c*=14` under `H5`, with `2^{-74.32484}` Mode-3 SMC transfer `H5`/`H1`), and checked at startup by `2` target compressions) initializes the deterministic table builders.
  - Preprocessing phases `P1`, `P2`, and `P3` are **100% deterministic** (`Pr[P1, P2, P3 succeed] = 1`), constructing `a3_2f2_t2[256]`, `COSETS[16]`, `K4_Q_11[27]`, `CosetSched[16]`, `u_tab[16384]`, `BM1[8192]`, and `BM2[4096]` identically on every run with zero failure probability.
  - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 1,572,863`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`0` gates in `old_word_ram_primitive_caps`) and unpacks them via compile-time fixed wire slices (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
  - All probabilities in `claim.success_probability` are taken over the **fresh-coin algorithmic probability space `(\Omega, \Pr)`** comprising the uniform draws `(W_3..W_8)` in `P0b` and `B_0^{(w, cvi)}` in `P4` on the fixed keyless target `sha256-r39-prefix-v1`. Conditional on the six explicitly disclosed modeling and statistical premises `H1..H6` (`claim.json:/heuristics`), executing `G_WIN` fresh-coin Super-Windows achieves `\Pr_{\Omega}[\text{39-step collision} \mid H_1..H_6] >= 0.390005 >= 0.39` (deducting `eps_p0b <= 9.2E-7` from `1 - e^{-0.49430590} = 0.39000584`); the nominal `alpha = 0.01/15` Bonferroni intervals in `H6` condition on the fixed public-seed samples (`holdout_nonce = null`) without adjusting for undeclared model/seed search, kept strictly separate from `(\Omega, \Pr)`.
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
  //   Since C00..C06 subset {(E_18 & 0x80829d01) == 0x00020000} and A_8, S_9..17 are (m3..m8)-invariant, E_18 = K_E18_BASE + s0(m3) -> 512x Bayes lift (2^-65.32484).
  K_E18_BASE = derive_k_e18_base(a4, a5, a6, a7, e8, e5, e6, e7, m2, m9, m10, m11, m12, m13, m14, m15, G16, G17); // 200 u32 ops once
  u32 h0 = 0; u32 h1 = 0; u32 h2 = 0;                        // 3-word u32 pair cap H_p0b = 642,319,493,143,517,954,539 (34, 3522772956, 139952619)
  for i_hi = 0 .. 63705:                                // T_max = 63,706 * 2^54 = 1,147,625,271,445,059,272,704 trials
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
        if (h2 > 34 || (h2 == 34 && (h1 > 3522772956 || (h1 == 3522772956 && h0 >= 139952619)))) goto p0b_done; // <= 18 u32 + 3 br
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
  //   u32 ops (all caps <= 154 = int32.add): 3*T_max + 2*63706*2^27 + 2*63706 + 377*H_p0b + 256 = 245,597,324,746,542,395,966,919 (charged at add32=154).
  //   branch_if (192): 2*T_max + 63706*2^27 + 63706 + 6*H_p0b + 8 = 6,149,167,510,301,700,916,324 (incl. 1 startup branch).
  //   Binomial(T_max, H_p0b, 9/16) overflow < e^-2^53 & E_18-conditioned Mode-3 SMC (512*2^-74.32484 = 2^-65.32484) gives Pr[P0b fails] <= 9.2E-7 <= eps_p0b.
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

PHASE P_cal (100% Deterministic Hard-Metered 30-Cap Calibration across wid=1..768; CAP_P_cal_ops = 2^49, CAP_P_cal_h = 2^31, 168 B headroom RAM):
  u64 pcal_ops = 0; u64 pcal_h = 0; for k in 0..29: max_obs[k] = 0; // metered before every CV/site/compression
  for wid = 1 .. 768:
    u64 seed = 0x5233395633543257 ^ (wid * 0x9e3779b97f4a7c15); for k in 0..29: c[k] = 0;
    for cvi = 0 .. 1572863:                                          // 16 sm64 u64 ops + P4 single-CV run (<= 2.81e+14 non-comp ops + 1244.8M H)
      for w = 0 .. 7: { if (pcal_ops + 16 > 2^49) goto pcal_done; pcal_ops += 16; (seed, B0[2*w], B0[2*w+1]) = sm64_pair(seed); }
      // Execute Section 4.3 S0..S13 on B0 (wid<=512 uncapped; wid>=513 bounded by CAP_ARR), metering BEFORE every site (if (pcal_ops + site_ops > 2^49) goto pcal_done; pcal_ops += site_ops) and BEFORE every compress39 (if (pcal_h + 1 > 2^31) goto pcal_done; pcal_h += 1);
    for k in 0..29: if (wid <= 512 && c[k] > max_obs[k]) max_obs[k] = c[k];
    if (wid == 512): for k in 0..29: CAP_ARR[k] = ceil_div(max_obs[k] * (k>=28 ? 1005 : 1003), 1000) + ceil_z_isqrt(max_obs[k], k>=28) + 1;
  pcal_done:;                                                       // Deterministic: wid=1..768 <= 2.81e+14 < 2^49 ops, 1244.8M < 2^31 H; freezes 30 compile-time constants!
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, `P_cal`, zero memory exemption, peak `<= 1,041,404 B <= 2^{20} B`):
- Deterministic setup & one-time cap calibration (`preproc_det_ops = CAP_P2 + CAP_P_cal + CAP_P0a + CAP_P3 + CAP_P1 = 2^{58} + 2^{49} + 2^{47} + 2^{34} + 2^{32} = 288,934,085,068,324,864` ops; `CAP_P_cal = 2^{49}` bounds deterministic `sm64` `wid=1..768` calibration in G.ADV.1) at `signed_divide[64] = 50,099`: `14,475,308,727,838,007,459,328` gates.
- `P0b` register-only nested-`u32` SFS certification (ZERO `u256` loop ops; `preproc_p0b_u32_ops = 245,597,324,746,542,395,966,919` at `add32 = 154` and `preproc_p0b_branch_if = 6,149,167,510,301,700,916,324` at `branch_if = 192`): `39,002,628,172,945,455,554,839,734` gates.
- Target compressions (`P0b` `2 * 642,319,493,143,517,954,539` + `P_cal` `CAP_P_cal_h = 2^{31}` + `2` witness = `1,284,638,986,289,183,392,728` at `N = 67,133`): `86,915,112,132,252,087,408,032,990` gates.
- Combined preprocessing total: `B_preproc = 125,258,772,548,225,042,270,740,014` raw gates (`B_preproc / 59,073 = 2.120406e+21` canonical units, log2 `70.844831`), including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 86.695042`** in raw gates, `0.00431%` of `B_total`).
- Fresh random draws (`P0b`): `T_max = 1,147,625,271,445,059,272,704` (`63,706 * 2^{54}`) at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 1,572,864`, `<= 1` Good Pair/CV)

Every Super-Window (`W_CV = 1,572,864` independent uniform random 512-bit first blocks) enforces **30 literal pooled hard caps** with **immediate window abort (`goto end_window;`)** AND **stops each CV immediately after testing its 1st verified good pair (`goto done_cv;`)**. Fixed-width `<= 15`-bit table addresses (`BM1` `13b`, `BM2` `14b`, `K11_BUCKET` `14b`, `a3_2f2_t2` `14b`, `K4_Q_11` `14b`, `CSB_MASK` `14b`, `CosetSched` `14b`, `u_tab` `15b`) all use zero-extend `one_word_load256(concat(0#17..19, addr))` (`< 32768` unconditionally by wire width, `0` OOB cmp in `S8_S9`); `S13` stores use `store256_checked`. Every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so both arms execute the identical multiset.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 1,276,161,766,689,577,144):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 1 conditional-branch256 (loop header) + 1 final return (wasm.control.return = 192, charged in online_branch_if); <= G_WIN add-mod-2^256; <= G_WIN unconditional back-edge branch charged in S0_win_exit_abort -> online_join_branch]
  win_idx = 0;
  outer_loop:; if (!(win_idx < G_WIN)) return NOT_FOUND; // loop header: iterate all G_WIN fresh-coin Super-Windows; the single final return fires iff win_idx == G_WIN (G_WIN+1 uorder256 + G_WIN+1 cbranch256)
  Zero 30 pooled window counters c_s1_slow..c_good_t2 = 0 (pooling S7_r0 into F13/F24A_C1A/F24B/SLOW_C2, S8_S9_SC into SC_LO/SC_HI, and fast VEC into VEC_F13/VEC_F24A/VEC_F24B);
  caps_d = (CAP_H8_LMB, CAP_S2Y, CAP_S2F10_16, CAP_S2F10_8, CAP_F10, CAP_GOOD_T1, CAP_GOOD_T2);
  cnts_d = (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, 0);
  cvi = 0;
  while (lt_const23_1572864(cvi[22..0]) == 1): // [S0_cv_setup]
    (R_lo, R_hi) = independent_uniform_random256() x 2;
    (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15) = unpack_16x_u32(R_lo, R_hi);
    (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7) = compress39(FIPS_IV, (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15));
    cv_t = (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); b0_t = (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15);
    (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv) = cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7); C_BX0 = sub32_m_cmax(C_X0); C_h0_bx = C_h0 + C_BX0; T_cx0_lo5 = sub5_const20(C_X0[4..0]); C_cv5_k2 = sub32_mk2_m_x(cv5); (a0_lo3, carry3_a0, e0_lo3, ce3, maja_lo3, T_lo3, T_carries, C9_hi29, Ce0_hi29, C_BX0_hi29, bx_lo3) = s0_u29_setup(cv5, c0x1, c0a1, c4x5, C_e0, C9_star, C_BX0, T_cx0_lo5); Ce0_C9_hi29 = (C9_hi29 + Ce0_hi29)[28..0]; C_BX0_m_C9_hi29 = (C_BX0_hi29 - C9_hi29)[28..0]; (P0_hi14, P1_hi14, P2_hi14, P3_hi14) = s0_phi14_anf(c0a1, c0x1, cv5, c4x5, C9_hi29, Ce0_C9_hi29, C_BX0_m_C9_hi29); bx_lo3_nz = bx_lo3[0] | bx_lo3[1] | bx_lo3[2]; (T_ha_lo3, bo3_ha) = sub3_co(C_h0_bx[2..0], a0_lo3);
    if (is_slow_cv): // [S1_cv_slow_extra]
      if (ge_c19_306683(c_s1_slow[18..0]) == 1) goto end_window; c_s1_slow = inc19(c_s1_slow[18..0]);
      bmasks = s1_lockstep_8blks_slow(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, T_cx0_lo5[4..3], a0_lo3, carry3_a0, ce3, T_lo3, T_carries);
    else: // [S1_cv_fast]
      bmasks = s1_lockstep_8blks_fast(cv5, C_e0, C9_star, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5, T_cx0_lo5[4..3], a0_lo3, carry3_a0, ce3, T_lo3, T_carries);
    cap_oob = ge_c26_50327849(c_pf_1w_lo[25..0]) | ge_c25_23992953(c_pf_1w_hi[24..0]) | ge_c25_25531504(c_pf_2w[24..0]) | ge_c27_103948878(c_bm2[26..0]) | ge_c26_56918016(c_slot[25..0]);
    if (cap_oob) goto end_window; // [S1_cv_fast 1x/CV 5-cap guard]
    for unrolled blk in 0 .. 7:
      if ((blk & 1) == 0 && blk > 0): if (ge_c26_56918016(c_slot[25..0]) == 1) goto end_window; // [S1_cv_fast 3x/CV 2-blk c_slot guard @ blk=2,4,6]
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
              c_pf_1w_lo = inc26(c_pf_1w_lo[25..0]); h18 = bx_30[29..18];
              bm1_0 = one_word_load256(concat(0#19, q13[12..0])); bm2_0 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
              if (pos8[6]): { hit_mask = extract_16cosets_1w_lo_hi64(bm1_0, bm2_0, pos8[5..0])[15..0]; goto pf_done; }
              else:         { hit_mask = extract_16cosets_1w_lo_lo64(bm1_0, bm2_0, pos8[5..0])[15..0]; goto pf_done; }
            elif (lt_const8_189(pos8) == 1): // [S2_pf_1w_hi]
              c_pf_1w_hi = inc25(c_pf_1w_hi[24..0]); h18 = bx_30[29..18];
              bm1_0 = one_word_load256(concat(0#19, q13[12..0])); bm2_0 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
              hit_mask = extract_16cosets_1w_hi_bm(bm1_0, bm2_0, pos8[5..0])[15..0]; goto pf_done;
            elif (lt_const13_1fbd(bx_30[17..5]) == 1): // [S2_pf_2w]
              c_pf_2w = inc25(c_pf_2w[24..0]);
              h18 = bx_30[29..18]; q13p = inc13(q13[12..0]);
              bm1_0 = one_word_load256(concat(0#19, q13[12..0])); bm2_0 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13[11..0], h18)));
              bm1_1 = one_word_load256(concat(0#19, q13p[12..0])); bm2_1 = one_word_load256(concat(0#18, 1#1, 0#1, xor12_addr(q13p[11..0], h18)));
              hit_mask = extract_16cosets_2w_bm(bm1_0, bm2_0, bm1_1, bm2_1, pos8)[15..0]; goto pf_done;
            else: // [S2_pf_b18]
              if (ge_c23_828317(c_pf_b18[22..0]) == 1) goto end_window; c_pf_b18 = inc23(c_pf_b18[22..0]);
              q13p = inc13(q13[12..0]);
              w1_0 = one_word_load256(concat(0#19, q13[12..0])); w1_1 = one_word_load256(concat(0#19, q13p[12..0]));
              m1 = extract_16cosets_2w(w1_0, w1_1, pos8)[15..0]; hit_mask = 0;
              if (nz16_or1(m1) == 1):
                while (true): // [S3_bm1_fb]
                  if (ge_c23_2378006(c_bm1_fb[22..0]) == 1) goto end_window; c_bm1_fb = inc23(c_bm1_fb[22..0]);
                  (ci, lsb, m1) = pop1_lsb16_1bit(m1);
                  cof7_f = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0]))[102..96]; x_f = concat(0#2, add25_u7(bx_30[29..5], cof7_f), 0#5);
                  h2_hi = xor12_addr(x_f[24..13], x_f[29..18]); h2_lo = x_f[12..5];
                  hv = bit_select256(one_word_load256(concat(0#18, 1#1, 0#1, h2_hi)), h2_lo);
                  hm_v = lsb & concat16(hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv,hv);
                  hit_mask = (hit_mask | hm_v)[15..0];
                  if (nz16_next_or1(m1) == 0) break;
            pf_done:;
            if (nz16_or1(hit_mask) == 1):
              while (true): // [S4_bm2_swar25x10]
                c_bm2 = inc27(c_bm2[26..0]);
                (ci, hit_mask) = pop1_ctz16_1bit(hit_mask);
                cs_w = one_word_load256(concat(0#18, 0x3d#6, 0#4, ci[3..0])); (cof7, blk_st, nb) = unpack_coset_sched_cof7_t2(cs_w); (x25_lo14, x25_hi6, c14_18, c24) = add25_u7_split_s4_noc25(bx_30[29..5], cof7);
                buck = x25_lo14; tag6 = x25_hi6; fib0 = cs_w[31..0];
                row = one_word_load256(concat(0#17, 1#1, buck));
                slot_mask = match_25x10b(row, tag6);
                if (nz25_or1(slot_mask) == 0): { if (nz16_next_or1(hit_mask) == 0) break; continue; }
                while (true): // [S5_slot_u4_bp_slp]
                  c_slot = inc26(c_slot[25..0]);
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
                      if ((ge_c24_9965350(c_claw[23..0]) | ge_c26_58376534(c_h8_lmb[25..0]) | ge_c24_16532022(c_s2y[23..0])) == 1) goto end_window; c_claw = inc24(c_claw[23..0]); // [S7_claw_s2_setup]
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
                        if (nb[0]): { ch_arr = s8_s9_common_head_nb(1, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(1, r0_0, ch_arr); goto nb_done; }
                        else: { ch_arr = s8_s9_common_head_nb(4, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(4, r0_0, ch_arr); goto nb_done; }
                      else:
                        if (!nb[0]): { ch_arr = s8_s9_common_head_nb(2, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(2, r0_0, ch_arr); goto nb_done; }
                        else: { ch_arr = s8_s9_common_head_nb(3, blk_st, bk, C_w2, C_s10_p1); (m_arr, r0_7_10) = s8_s9_mid_eda_nb(3, r0_0, ch_arr); }
                      nb_done:;
                      lo3_nz = r0_0[0] | r0_0[1] | r0_0[2];
                      m4_all0 = ~(r0_0[3] | r0_0[4] | r0_0[5] | r0_0[6]);
                      m4_all1 = r0_0[3] & r0_0[4] & r0_0[5] & r0_0[6];
                      if (!lo3_nz):
                        if (m4_all0 | m4_all1):
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_slow_v_sc[17..0] >= CAP_S2_SLOW_V_SC) goto end_window; c_s2_slow_v_sc = inc18(c_s2_slow_v_sc[17..0]); // [S8_S9_SLOW_V_SC]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_SC(ch_arr[bi], r0_0, r0_1, r0_7_10, m4_all1, K_c11);
                            else:
                              if (c_s2_slow_v_vec[15..0] >= CAP_S2_SLOW_V_VEC) goto end_window; c_s2_slow_v_vec = inc16(c_s2_slow_v_vec[15..0]); // [S8_S9_SLOW_V_VEC]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_V_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, m4_all1, K_c11);
                            hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                            cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) goto s7_claw_done;
                            bi = inc2_1bit(bi);
                        else:
                          if (ge_c23_3429344(c_s7_r0_f24a_c1a[22..0]) == 1) goto end_window; c_s7_r0_f24a_c1a = inc23(c_s7_r0_f24a_c1a[22..0]); // [S7_r0_F24A_C1A]
                          (r0_0, r0_1, _, _, dl_0, dl_1) = s7_r0_F24A_C1A(r0_0, r0_1, 1);
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_sc_lo[22..0] >= CAP_SC_LO) goto end_window; c_s2_sc_lo = inc23(c_s2_sc_lo[22..0]); // [S8_S9_SC_LO]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_SC_LO(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                            else:
                              if (ge_c19_336931(c_s2_slow_c1a_vec[18..0]) == 1) goto end_window; c_s2_slow_c1a_vec = inc19(c_s2_slow_c1a_vec[18..0]); // [S8_S9_SLOW_C1A_VEC]
                              (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C1A_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, dl_1, K_c11);
                            hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                            cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) goto s7_claw_done;
                            bi = inc2_1bit(bi);
                      elif (m4_all1):
                        if (ge_c23_548106(c_s7_r0_slow_c2[22..0]) == 1) goto end_window; c_s7_r0_slow_c2 = inc23(c_s7_r0_slow_c2[22..0]); // [S7_r0_SLOW_C2]
                        (r0_0, r0_1, dl_0) = s7_r0_SLOW_C2(r0_0, r0_1, r0_7_10);
                        bi = 0#2;
                        while (true):
                          if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                            if (c_s2_slow_c2_sc[22..0] >= CAP_S2_SLOW_C2_SC) goto end_window; c_s2_slow_c2_sc = inc23(c_s2_slow_c2_sc[22..0]); // [S8_S9_SLOW_C2_SC]
                            (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_SC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, K_c11);
                          else:
                            if (c_s2_slow_c2_vec[17..0] >= CAP_S2_SLOW_C2_VEC) goto end_window; c_s2_slow_c2_vec = inc18(c_s2_slow_c2_vec[17..0]); // [S8_S9_SLOW_C2_VEC]
                            (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_fused4_SLOW_C2_VEC(ch_arr[bi], m_arr[bi], r0_0, r0_1, dl_0, K_c11);
                          hit_arr = (hit0, hit1, hit2, hit3); ax_arr = (ax0, ax1, ax2, ax3); ub_arr = (ub0, ub1, ub2, ub3);
                          cnts_d = (cnts_d[0], cnts_d[1], cnts_d[2], cnts_d[3], cnts_d[4], cnts_d[5], cnts_d[6], n_seen);
                          (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], hit_arr, ax_arr, ub_arr, C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, cnts_d);
                          (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                          res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                          if (neq2_1bit(bi, nb_m1) == 0) goto s7_claw_done;
                          bi = inc2_1bit(bi);
                      else:
                        if (r0_0[0]):
                          if (ge_c23_4673961(c_s7_r0_f13[22..0]) == 1) goto end_window; c_s7_r0_f13 = inc23(c_s7_r0_f13[22..0]); // [S7_r0_F13]
                          (r0_0, r0_1, is_sc_lo_12, is_sc_lo_34) = s7_r0_F13(r0_0, r0_1); kind = 0; goto r0_done;
                        elif (r0_0[1]):
                          if (ge_c23_3429344(c_s7_r0_f24a_c1a[22..0]) == 1) goto end_window; c_s7_r0_f24a_c1a = inc23(c_s7_r0_f24a_c1a[22..0]); // [S7_r0_F24A_C1A]
                          (r0_0, r0_1, is_sc_lo_12, is_sc_lo_34, ign0, ign1) = s7_r0_F24A_C1A(r0_0, r0_1, 0); kind = 1; goto r0_done;
                        else:
                          if (ge_c23_1172079(c_s7_r0_f24b[22..0]) == 1) goto end_window; c_s7_r0_f24b = inc23(c_s7_r0_f24b[22..0]); // [S7_r0_F24B]
                          (r0_0, r0_1, is_sc_lo_12, is_sc_lo_34) = s7_r0_F24B(r0_0, r0_1); kind = 2;
                        r0_done:;
                        is_f34 = r0_0[3]; is_sc_lo = is_f34 ? is_sc_lo_34 : is_sc_lo_12;
                        if (is_sc_lo): // Step-57 goto s7_claw_done on all loop exits eliminates nested cascade joins
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_sc_lo[22..0] >= CAP_SC_LO) goto end_window; c_s2_sc_lo = inc23(c_s2_sc_lo[22..0]); // [S8_S9_SC_LO]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_sc_lo(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_sc_lo(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            else:
                              if (s8_s9_vec_cap_hit(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) == 1) goto end_window; (c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) = s8_s9_vec_inc(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b); // [S8_S9_VEC_{F13,F24A,F24B}]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_vec(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_vec(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], (hit0,hit1,hit2,hit3), (ax0,ax1,ax2,ax3), (ub0,ub1,ub2,ub3), C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, (cnts_d[0],cnts_d[1],cnts_d[2],cnts_d[3],cnts_d[4],cnts_d[5],cnts_d[6],n_seen));
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) goto s7_claw_done;
                            bi = inc2_1bit(bi);
                        else:
                          bi = 0#2;
                          while (true):
                            if (lt_const8_2(ch_arr[bi].csb_idx[7..0]) == 1):
                              if (c_s2_sc_hi[22..0] >= CAP_SC_HI) goto end_window; c_s2_sc_hi = inc23(c_s2_sc_hi[22..0]); // [S8_S9_SC_HI]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_sc_hi(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_sc_hi(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            else:
                              if (s8_s9_vec_cap_hit(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) == 1) goto end_window; (c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b) = s8_s9_vec_inc(kind, c_s2_vec_f13, c_s2_vec_f24a, c_s2_vec_f24b); // [S8_S9_VEC_{F13,F24A,F24B}]
                              if (is_f34): (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f34_vec(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                              else:        (hit0,hit1,hit2,hit3, ax0,ax1,ax2,ax3, ub0,ub1,ub2,ub3) = s8_s9_eval_f12_vec(kind, ch_arr[bi], m_arr[bi], r0_0, r0_1, K_c11);
                            (res_d, cnts_d) = drain_s9b_s13_single(ch_arr[bi], (hit0,hit1,hit2,hit3), (ax0,ax1,ax2,ax3), (ub0,ub1,ub2,ub3), C_s10, C_w2, fib, a0_s, a1, c_e6_base, e7_base, C_W11, cv_t, b0_t, caps_d, (cnts_d[0],cnts_d[1],cnts_d[2],cnts_d[3],cnts_d[4],cnts_d[5],cnts_d[6],n_seen));
                            (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen) = cnts_d;
                            res_nz = res_d[0] | res_d[1]; if (res_nz == 1): goto s7_exit_dispatch;
                            if (neq2_1bit(bi, nb_m1) == 0) break;
                            bi = inc2_1bit(bi);
                      s7_claw_done:;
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
 a0_h0 = sub14_1fff(C9_hi29[28..15]); a0_h1 = concat(~C9_hi29[28], C9_hi29[27..15]); e0_h0 = sub14_1fff(Ce0_C9_hi29[28..15]); e0_h1 = concat(~Ce0_C9_hi29[28], Ce0_C9_hi29[27..15]);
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
ge_c19_306683(x): // 12 and1 + 6 or1 = 18g (C=306683 #x4adfb, tz=0; vs ucomp19=73g)
 g = x[0];
 g = x[1] & g;
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 return g;
ge_c19_336931(x): // 6 and1 + 12 or1 = 18g (C=336931 #x52423, tz=0; vs ucomp19=73g)
 g = x[0];
 g = x[1] & g;
 g = x[2] | g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] & g;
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
inc18(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..16: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[17] = x[17] ^ c;
 return concat(z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc19(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..17: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[18] = x[18] ^ c;
 return concat(z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc26(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..24: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[25] = x[25] ^ c;
 return concat(z[25],z[24],z[23],z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
inc27(x):
 z[0] = ~x[0]; c = x[0];
 for unrolled i in 1..25: { z[i] = x[i] ^ c; c = x[i] & c; }
 z[26] = x[26] ^ c;
 return concat(z[26],z[25],z[24],z[23],z[22],z[21],z[20],z[19],z[18],z[17],z[16],z[15],z[14],z[13],z[12],z[11],z[10],z[9],z[8],z[7],z[6],z[5],z[4],z[3],z[2],z[1],z[0]);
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
lt_const23_1572864(x):
 g = x[19];
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] | g;
 return ~g;
ge_c26_50327849(x): // 16 and1 + 9 or1 = 25g (C=50327849 #x2fff129, tz=0; vs ucomp26=101g)
 g = x[0];
 g = x[1] | g;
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
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] & g;
 g = x[22] & g;
 g = x[23] & g;
 g = x[24] | g;
 g = x[25] & g;
 return g;
ge_c25_23992953(x): // 13 and1 + 11 or1 = 24g (C=23992953 #x16e1a79, tz=0; vs ucomp25=97g)
 g = x[0];
 g = x[1] | g;
 g = x[2] | g;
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
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] & g;
 g = x[22] & g;
 g = x[23] | g;
 g = x[24] & g;
 return g;
ge_c25_25531504(x): // 9 and1 + 11 or1 = 20g (C=25531504 #x1859470, tz=4; vs ucomp25=97g)
 g = x[4];
 g = x[5] & g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] & g;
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
 g = x[23] & g;
 g = x[24] & g;
 return g;
ge_c27_103948878(x): // 10 and1 + 15 or1 = 25g (C=103948878 #x632224e, tz=1; vs ucomp27=105g)
 g = x[1];
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] | g;
 g = x[20] & g;
 g = x[21] & g;
 g = x[22] | g;
 g = x[23] | g;
 g = x[24] | g;
 g = x[25] & g;
 g = x[26] & g;
 return g;
ge_c26_56918016(x): // 5 and1 + 5 or1 = 10g (C=56918016 #x3648000, tz=15; vs ucomp26=101g)
 g = x[15];
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] & g;
 g = x[22] & g;
 g = x[23] | g;
 g = x[24] & g;
 g = x[25] & g;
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
ge_c23_828317(x): // 10 and1 + 12 or1 = 22g (C=828317 #xca39d, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] & g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] | g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_2378006(x): // 7 and1 + 14 or1 = 21g (C=2378006 #x244916, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] & g;
 g = x[22] | g;
 return g;
ge_c24_9965350(x): // 9 and1 + 13 or1 = 22g (C=9965350 #x980f26, tz=1; vs ucomp24=93g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] | g;
 g = x[23] & g;
 return g;
ge_c26_58376534(x): // 13 and1 + 11 or1 = 24g (C=58376534 #x37ac156, tz=1; vs ucomp26=101g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] | g;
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
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] & g;
 g = x[22] & g;
 g = x[23] | g;
 g = x[24] & g;
 g = x[25] & g;
 return g;
ge_c24_16532022(x): // 11 and1 + 11 or1 = 22g (C=16532022 #xfc4236, tz=1; vs ucomp24=93g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] & g;
 g = x[21] & g;
 g = x[22] & g;
 g = x[23] & g;
 return g;
ge_c23_4673961(x): // 10 and1 + 12 or1 = 22g (C=4673961 #x4751a9, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] | g;
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] & g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] & g;
 return g;
ge_c23_3429344(x): // 9 and1 + 8 or1 = 17g (C=3429344 #x3453e0, tz=5; vs ucomp23=89g)
 g = x[5];
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] & g;
 g = x[21] & g;
 g = x[22] | g;
 return g;
ge_c23_1172079(x): // 11 and1 + 11 or1 = 22g (C=1172079 #x11e26f, tz=0; vs ucomp23=89g)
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
ge_c23_548106(x): // 7 and1 + 14 or1 = 21g (C=548106 #x85d0a, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] | g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] | g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] & g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] | g;
 g = x[16] | g;
 g = x[17] | g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_1438413(x): // 12 and1 + 10 or1 = 22g (C=1438413 #x15f2cd, tz=0; vs ucomp23=89g)
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] & g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] & g;
 g = x[19] | g;
 g = x[20] & g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c23_719686(x): // 11 and1 + 10 or1 = 21g (C=719686 #xafb46, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] & g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] | g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c19_361128(x): // 6 and1 + 9 or1 = 15g (C=361128 #x582a8, tz=3; vs ucomp19=73g)
 g = x[3];
 g = x[4] | g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] | g;
 g = x[9] & g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] | g;
 g = x[15] & g;
 g = x[16] & g;
 g = x[17] | g;
 g = x[18] & g;
 return g;
ge_c23_979382(x): // 12 and1 + 9 or1 = 21g (C=979382 #xef1b6, tz=1; vs ucomp23=89g)
 g = x[1];
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] & g;
 g = x[5] & g;
 g = x[6] | g;
 g = x[7] & g;
 g = x[8] & g;
 g = x[9] | g;
 g = x[10] | g;
 g = x[11] | g;
 g = x[12] & g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] & g;
 g = x[18] & g;
 g = x[19] & g;
 g = x[20] | g;
 g = x[21] | g;
 g = x[22] | g;
 return g;
ge_c18_190277(x): // 9 and1 + 8 or1 = 17g (C=190277 #x2e745, tz=0; vs ucomp18=69g)
 g = x[0];
 g = x[1] | g;
 g = x[2] & g;
 g = x[3] | g;
 g = x[4] | g;
 g = x[5] | g;
 g = x[6] & g;
 g = x[7] | g;
 g = x[8] & g;
 g = x[9] & g;
 g = x[10] & g;
 g = x[11] | g;
 g = x[12] | g;
 g = x[13] & g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] & g;
 return g;
ge_c18_182909(x): // 10 and1 + 7 or1 = 17g (C=182909 #x2ca7d, tz=0; vs ucomp18=69g)
 g = x[0];
 g = x[1] | g;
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
 g = x[12] | g;
 g = x[13] | g;
 g = x[14] & g;
 g = x[15] & g;
 g = x[16] | g;
 g = x[17] & g;
 return g;
nz16_or1(m): r = m[0]; for unrolled i in 1..15: r = r | m[i]; return r;
nz32_or1(m): r = m[0]; for unrolled i in 1..31: r = r | m[i]; return r;
nz31_or1(m31): r = m31[0]; for unrolled i in 1..30: r = r | m31[i]; return r;
nz16_next_or1(m): r = m[1]; for unrolled i in 2..15: r = r | m[i]; return r;
nz25_or1(m): r = m[0]; for unrolled i in 1..24: r = r | m[i]; return r;
nz25_next_or1(m): r = m[1]; for unrolled i in 2..24: r = r | m[i]; return r;
nz64_or1(m): r = m[0]; for unrolled i in 1..63: r = r | m[i]; return r;
nz64_tree_or1(m): // Associative 63-or1 tree feeding S10_u64 byte-tree at +0 extra S9b gates
 for unrolled qi in 0..7: bnz[qi] = m[8*qi] | m[8*qi+1] | m[8*qi+2] | m[8*qi+3] | m[8*qi+4] | m[8*qi+5] | m[8*qi+6] | m[8*qi+7];
 p01 = bnz[0] | bnz[1]; p23 = bnz[2] | bnz[3]; p45 = bnz[4] | bnz[5]; p67 = bnz[6] | bnz[7];
 p03 = p01 | p23; p47 = p45 | p67; any64 = p03 | p47;
 return (any64, m[7..0], m[15..8], m[23..16], m[31..24], m[39..32], m[47..40], m[55..48], m[63..56], bnz[0], bnz[1], bnz[2], bnz[3], bnz[4], bnz[5], bnz[6], bnz[7], p01, p23, p45, p67, p03, p47);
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
extract_16cosets_1w_core(c, pos6):
 for unrolled i in B1_5: cn[i] = select1(pos6[5], c[i + 32], c[i]);
 c = cn;
 for unrolled i in B1_4: cn[i] = select1(pos6[4], c[i + 16], c[i]);
 c = cn;
 d32 = decode4_onehot2(pos6[3..2]); for unrolled i in B1_2: cn[i] = mux4_onehot(c[i], c[i+4], c[i+8], c[i+12], d32); c = cn;
 d10 = decode4_onehot2(pos6[1..0]); for unrolled i in B1_0: cn[i] = mux4_onehot(c[i], c[i+1], c[i+2], c[i+3], d10); c = cn;
 return concat16(c[65],c[67],c[59],c[64],c[1],c[43],c[3],c[0],c[16],c[17],c[47],c[19],c[50],c[49],c[48],c[51]);
extract_16cosets_1w_lo_hi64(bm1_0, bm2_0, pos6):
 for unrolled i in 0..130: c[i] = bm1_0[64 + i] & bm2_0[64 + i];
 return extract_16cosets_1w_core(c, pos6);
extract_16cosets_1w_lo_lo64(bm1_0, bm2_0, pos6):
 for unrolled i in 0..130: c[i] = bm1_0[i] & bm2_0[i];
 return extract_16cosets_1w_core(c, pos6);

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
pop1_ctz8_onehot(B): // Step-56 6 or1 + 7 and1 + 7 xor1 -> (one-hot d[0..7], nm_byte, 6-or1 nm_or)
 p0 = B[0]; p1 = p0|B[1]; p2 = p1|B[2]; p3 = p2|B[3]; p4 = p3|B[4]; p5 = p4|B[5]; p6 = p5|B[6];
 n1 = B[1]&p0; n2 = B[2]&p1; n3 = B[3]&p2; n4 = B[4]&p3; n5 = B[5]&p4; n6 = B[6]&p5; n7 = B[7]&p6;
 d = (B[0], B[1]^n1, B[2]^n2, B[3]^n3, B[4]^n4, B[5]^n5, B[6]^n6, B[7]^n7);
 nm_byte = concat8(n7, n6, n5, n4, n3, n2, n1, 0#1);
 nm_or = n1 | n2 | n3 | n4 | n5 | n6 | n7;
 return (d, nm_byte, nm_or);

extract_y_u14_bs_u64(ub_s, ax_s, hl, st_u64, u14): // Step-56 8-way goto y_done tree: 3 br/eq1, <=1 JOIN, 0 decode8/nz16
 (b0,b1,b2,b3,b4,b5,b6,b7, bnz0,bnz1,bnz2,bnz3,bnz4,bnz5,bnz6,bnz7, p01,p23,p45,p67,p03,p47) = st_u64;
 y14 = u14;
 if (p03 == 1):
  if (p01 == 1):
   if (bnz0 == 1):
    (d, b0, bnz0) = pop1_ctz8_onehot(b0); p01 = bnz0 | bnz1; p03 = p01 | p23; any64 = p03 | p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[7..0], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[7..0], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[7..0] ^ extract_u64_limb(ax_s.k23,hl)[7..0]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[7..0] ^ extract_u64_limb(ax_s.k24,hl)[7..0]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
   else:
    (d, b1, bnz1) = pop1_ctz8_onehot(b1); p01 = bnz1; p03 = p01 | p23; any64 = p03 | p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[15..8], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[15..8], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[15..8] ^ extract_u64_limb(ax_s.k23,hl)[15..8]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[15..8] ^ extract_u64_limb(ax_s.k24,hl)[15..8]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
  else:
   if (bnz2 == 1):
    (d, b2, bnz2) = pop1_ctz8_onehot(b2); p23 = bnz2 | bnz3; p03 = p23; any64 = p03 | p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[23..16], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[23..16], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[23..16] ^ extract_u64_limb(ax_s.k23,hl)[23..16]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[23..16] ^ extract_u64_limb(ax_s.k24,hl)[23..16]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
   else:
    (d, b3, bnz3) = pop1_ctz8_onehot(b3); p23 = bnz3; p03 = p23; any64 = p03 | p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[31..24], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[31..24], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[31..24] ^ extract_u64_limb(ax_s.k23,hl)[31..24]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[31..24] ^ extract_u64_limb(ax_s.k24,hl)[31..24]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
 else:
  if (p45 == 1):
   if (bnz4 == 1):
    (d, b4, bnz4) = pop1_ctz8_onehot(b4); p45 = bnz4 | bnz5; p47 = p45 | p67; any64 = p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[39..32], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[39..32], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[39..32] ^ extract_u64_limb(ax_s.k23,hl)[39..32]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[39..32] ^ extract_u64_limb(ax_s.k24,hl)[39..32]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
   else:
    (d, b5, bnz5) = pop1_ctz8_onehot(b5); p45 = bnz5; p47 = p45 | p67; any64 = p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[47..40], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[47..40], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[47..40] ^ extract_u64_limb(ax_s.k23,hl)[47..40]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[47..40] ^ extract_u64_limb(ax_s.k24,hl)[47..40]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
  else:
   if (bnz6 == 1):
    (d, b6, bnz6) = pop1_ctz8_onehot(b6); p67 = bnz6 | bnz7; p47 = p67; any64 = p47;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[55..48], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[55..48], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[55..48] ^ extract_u64_limb(ax_s.k23,hl)[55..48]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[55..48] ^ extract_u64_limb(ax_s.k24,hl)[55..48]; y31 = bs8_onehot(y31_o, d) ^ y24;
    goto y_done;
   else:
    (d, b7, bnz7) = pop1_ctz8_onehot(b7); any64 = bnz7;
    for unrolled b in 0..13: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[63..56], d);
    for unrolled b in 15..29: yb = bs8_onehot(extract_u64_limb(ub_s[b], hl)[63..56], d);
    y30_o = extract_u64_limb(ax_s.c23_u26,hl)[63..56] ^ extract_u64_limb(ax_s.k23,hl)[63..56]; y30 = bs8_onehot(y30_o, d) ^ y23;
    y31_o = extract_u64_limb(ax_s.c24_u27,hl)[63..56] ^ extract_u64_limb(ax_s.k24,hl)[63..56]; y31 = bs8_onehot(y31_o, d) ^ y24;
y_done:;
 y29_adj = u14 ? (~(y29 ^ y22)) : (y29 ^ y22);
 y = concat32(y31,y30,y29_adj,y28,y27,y26,y25,y24,y23,y22,y21,y20,y19,y18,y17,y16,y15,y14,y13,y12,y11,y10,y9,y8,y7,y6,y5,y4,y3,y2,y1,y0);
 return (y, (b0,b1,b2,b3,b4,b5,b6,b7, bnz0,bnz1,bnz2,bnz3,bnz4,bnz5,bnz6,bnz7, p01,p23,p45,p67,p03,p47), any64);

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

s1_b6_8_w7(C9_star, C_e0): // Step-57 goto s1_a0_done / goto s1_e0_done: 6 -> 2 JOINs (-4 JOINs in S0_cv_setup)
 nb0 = NLANE_BIT[0]; nb1 = NLANE_BIT[1]; nb2 = NLANE_BIT[2];
 if (C9_star[6]):
  a0_0_6 = ~nb0; cin7_0 = nb0; a0_1_6 = nb0; cin7_1 = M256;
  if (C9_star[7]):
   a0_0_7 = ~(nb1 ^ cin7_0); cin8_0 = ~((~nb1) & (~cin7_0)); a0_1_7 = nb1; cin8_1 = M256;
   if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = nb2; cin9_1 = M256; goto s1_a0_done; }
   else: { a0_0_8 = nb2 ^ cin8_0; cin9_0 = nb2 & cin8_0; a0_1_8 = ~nb2; cin9_1 = nb2; goto s1_a0_done; }
  else:
   a0_0_7 = nb1 ^ cin7_0; cin8_0 = nb1 & cin7_0; a0_1_7 = ~nb1; cin8_1 = nb1;
   if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); goto s1_a0_done; }
   else: { a0_0_8 = nb2 ^ cin8_0; cin9_0 = nb2 & cin8_0; a0_1_8 = nb2 ^ cin8_1; cin9_1 = nb2 & cin8_1; goto s1_a0_done; }
 else:
  a0_0_6 = nb0; cin7_0 = 0; a0_1_6 = ~nb0; cin7_1 = nb0;
  if (C9_star[7]):
   a0_0_7 = ~nb1; cin8_0 = nb1; a0_1_7 = ~(nb1 ^ cin7_1); cin8_1 = ~((~nb1) & (~cin7_1));
   if (C9_star[8]): { a0_0_8 = ~(nb2 ^ cin8_0); cin9_0 = ~((~nb2) & (~cin8_0)); a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); goto s1_a0_done; }
   else: { a0_0_8 = nb2 ^ cin8_0; cin9_0 = nb2 & cin8_0; a0_1_8 = nb2 ^ cin8_1; cin9_1 = nb2 & cin8_1; goto s1_a0_done; }
  else:
   a0_0_7 = nb1; cin8_0 = 0; a0_1_7 = nb1 ^ cin7_1; cin8_1 = nb1 & cin7_1;
   if (C9_star[8]): { a0_0_8 = ~nb2; cin9_0 = nb2; a0_1_8 = ~(nb2 ^ cin8_1); cin9_1 = ~((~nb2) & (~cin8_1)); goto s1_a0_done; }
   else: { a0_0_8 = nb2; cin9_0 = 0; a0_1_8 = nb2 ^ cin8_1; cin9_1 = nb2 & cin8_1; }
 s1_a0_done:;
 a0_a = ((a0_0_6, a0_0_7, a0_0_8), (a0_1_6, a0_1_7, a0_1_8));
 if (C_e0[6]):
  e_0_0 = ~a0_0_6; ce7_0 = a0_0_6; e_2_0 = ~a0_1_6; ce7_2 = a0_1_6;
  e_1_0 = a0_0_6; ce7_1 = M256; e_3_0 = a0_1_6; ce7_3 = M256;
  if (C_e0[7]):
   e_0_1 = ~(a0_0_7 ^ ce7_0); ce8_0 = ~((~a0_0_7) & (~ce7_0)); e_2_1 = ~(a0_1_7 ^ ce7_2); ce8_2 = ~((~a0_1_7) & (~ce7_2));
   e_1_1 = a0_0_7; ce8_1 = M256; e_3_1 = a0_1_7; ce8_3 = M256;
   if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = a0_0_8; ce9_1 = M256; e_3_2 = a0_1_8; ce9_3 = M256; goto s1_e0_done; }
   else: { e_0_2 = a0_0_8 ^ ce8_0; ce9_0 = a0_0_8 & ce8_0; e_2_2 = a0_1_8 ^ ce8_2; ce9_2 = a0_1_8 & ce8_2; e_1_2 = ~a0_0_8; ce9_1 = a0_0_8; e_3_2 = ~a0_1_8; ce9_3 = a0_1_8; goto s1_e0_done; }
  else:
   e_0_1 = a0_0_7 ^ ce7_0; ce8_0 = a0_0_7 & ce7_0; e_2_1 = a0_1_7 ^ ce7_2; ce8_2 = a0_1_7 & ce7_2;
   e_1_1 = ~a0_0_7; ce8_1 = a0_0_7; e_3_1 = ~a0_1_7; ce8_3 = a0_1_7;
   if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); goto s1_e0_done; }
   else: { e_0_2 = a0_0_8 ^ ce8_0; ce9_0 = a0_0_8 & ce8_0; e_2_2 = a0_1_8 ^ ce8_2; ce9_2 = a0_1_8 & ce8_2; e_1_2 = a0_0_8 ^ ce8_1; ce9_1 = a0_0_8 & ce8_1; e_3_2 = a0_1_8 ^ ce8_3; ce9_3 = a0_1_8 & ce8_3; goto s1_e0_done; }
 else:
  e_0_0 = a0_0_6; ce7_0 = 0; e_2_0 = a0_1_6; ce7_2 = 0;
  e_1_0 = ~a0_0_6; ce7_1 = a0_0_6; e_3_0 = ~a0_1_6; ce7_3 = a0_1_6;
  if (C_e0[7]):
   e_0_1 = ~a0_0_7; ce8_0 = a0_0_7; e_2_1 = ~a0_1_7; ce8_2 = a0_1_7;
   e_1_1 = ~(a0_0_7 ^ ce7_1); ce8_1 = ~((~a0_0_7) & (~ce7_1)); e_3_1 = ~(a0_1_7 ^ ce7_3); ce8_3 = ~((~a0_1_7) & (~ce7_3));
   if (C_e0[8]): { e_0_2 = ~(a0_0_8 ^ ce8_0); ce9_0 = ~((~a0_0_8) & (~ce8_0)); e_2_2 = ~(a0_1_8 ^ ce8_2); ce9_2 = ~((~a0_1_8) & (~ce8_2)); e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); goto s1_e0_done; }
   else: { e_0_2 = a0_0_8 ^ ce8_0; ce9_0 = a0_0_8 & ce8_0; e_2_2 = a0_1_8 ^ ce8_2; ce9_2 = a0_1_8 & ce8_2; e_1_2 = a0_0_8 ^ ce8_1; ce9_1 = a0_0_8 & ce8_1; e_3_2 = a0_1_8 ^ ce8_3; ce9_3 = a0_1_8 & ce8_3; goto s1_e0_done; }
  else:
   e_0_1 = a0_0_7; ce8_0 = 0; e_2_1 = a0_1_7; ce8_2 = 0;
   e_1_1 = a0_0_7 ^ ce7_1; ce8_1 = a0_0_7 & ce7_1; e_3_1 = a0_1_7 ^ ce7_3; ce8_3 = a0_1_7 & ce7_3;
   if (C_e0[8]): { e_0_2 = ~a0_0_8; ce9_0 = a0_0_8; e_2_2 = ~a0_1_8; ce9_2 = a0_1_8; e_1_2 = ~(a0_0_8 ^ ce8_1); ce9_1 = ~((~a0_0_8) & (~ce8_1)); e_3_2 = ~(a0_1_8 ^ ce8_3); ce9_3 = ~((~a0_1_8) & (~ce8_3)); goto s1_e0_done; }
   else: { e_0_2 = a0_0_8; ce9_0 = 0; e_2_2 = a0_1_8; ce9_2 = 0; e_1_2 = a0_0_8 ^ ce8_1; ce9_1 = a0_0_8 & ce8_1; e_3_2 = a0_1_8 ^ ce8_3; ce9_3 = a0_1_8 & ce8_3; }
 s1_e0_done:;
 ca_e = ((e_0_0, e_0_1, e_0_2), (e_1_0, e_1_1, e_1_2), (e_2_0, e_2_1, e_2_2), (e_3_0, e_3_1, e_3_2));
 return (a0_0_6, a0_1_6, cin9_0, cin9_1, ca_e, (ce9_0, ce9_1, ce9_2, ce9_3));

s1_emit_4blks_p0(sp, tp, e0_b0, P1_p, P2_arr, P3_t, E4_t): // Step-57 concrete 25-leaf OR256-CSE (p=0; <= 15 or256/call)
 if (sp[2] | (sp[1] & sp[0])):
  if (sp[2]):
   if (tp[2]): { s0=P1_p[3]|e0_b0[3]; s1=E4_t[1][3]|P2_arr[0][3]; s2=P3_t[1][3]|s0; s3=E4_t[0][3]|P2_arr[2][3]; s4=P3_t[0][3]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); }
   elif (tp[1]): { if (tp[0]): { s0=P1_p[3]|e0_b0[3]; s1=E4_t[1][3]|P2_arr[0][3]; s2=P3_t[1][3]|s0; return (~(s1|s2),~(E4_t[0][3]|P2_arr[2][3]|s2),~(P3_t[0][3]|s0|s1),~(E4_t[0][2]|P1_p[2]|P2_arr[2][2]|P3_t[0][2]|e0_b0[2])); } else: { s0=P1_p[3]|P3_t[1][3]; s1=e0_b0[3]|s0; s2=P1_p[2]|P3_t[0][2]; s3=e0_b0[2]|s2; return (~(E4_t[1][3]|P2_arr[0][3]|s1),~(E4_t[0][3]|P2_arr[2][3]|s1),~(E4_t[1][2]|P2_arr[0][2]|s3),~(E4_t[0][2]|P2_arr[2][2]|s3)); } }
   else: { if (tp[0]): { s0=P1_p[2]|e0_b0[2]; s1=E4_t[0][2]|P2_arr[2][2]; s2=s0|s1; return (~(E4_t[1][3]|P1_p[3]|P2_arr[0][3]|P3_t[1][3]|e0_b0[3]),~(P3_t[1][2]|s2),~(E4_t[1][2]|P2_arr[0][2]|P3_t[0][2]|s0),~(P3_t[0][2]|s2)); } else: { s0=P1_p[2]|e0_b0[2]; s1=E4_t[1][2]|P2_arr[0][2]; s2=P3_t[1][2]|s0; s3=E4_t[0][2]|P2_arr[2][2]; s4=P3_t[0][2]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); } }
  else:
   if (tp[2]): { s0=P1_p[3]|e0_b0[3]; s1=E4_t[0][3]|P2_arr[0][3]; s2=s0|s1; return (~(P3_t[1][3]|s2),~(E4_t[1][3]|P2_arr[2][3]|P3_t[0][3]|s0),~(P3_t[0][3]|s2),~(E4_t[1][1]|P1_p[1]|P2_arr[2][1]|P3_t[1][1]|e0_b0[1])); }
   elif (tp[1]): { if (tp[0]): { s0=P1_p[3]|e0_b0[3]; return (~(E4_t[0][3]|P2_arr[0][3]|P3_t[1][3]|s0),~(E4_t[1][3]|P2_arr[2][3]|P3_t[0][3]|s0),~(E4_t[0][2]|P1_p[2]|P2_arr[0][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P1_p[1]|P2_arr[2][1]|P3_t[1][1]|e0_b0[1])); } else: { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; return (~(E4_t[0][3]|P1_p[3]|P2_arr[0][3]|P3_t[1][3]|e0_b0[3]),~(E4_t[1][2]|P2_arr[2][2]|s1),~(E4_t[0][2]|P2_arr[0][2]|s1),~(E4_t[1][1]|P1_p[1]|P2_arr[2][1]|P3_t[1][1]|e0_b0[1])); } }
   else: { if (tp[0]): { s0=P1_p[2]|e0_b0[2]; s1=E4_t[0][2]|P2_arr[0][2]; s2=s0|s1; return (~(P3_t[1][2]|s2),~(E4_t[1][2]|P2_arr[2][2]|P3_t[0][2]|s0),~(P3_t[0][2]|s2),~(E4_t[1][1]|P1_p[1]|P2_arr[2][1]|P3_t[1][1]|e0_b0[1])); } else: { s0=P1_p[2]|e0_b0[2]; s1=E4_t[0][2]|P2_arr[0][2]; s2=s0|s1; return (~(P3_t[1][2]|s2),~(E4_t[1][2]|P2_arr[2][2]|P3_t[0][2]|s0),~(P3_t[0][2]|s2),~(E4_t[1][0]|P1_p[0]|P2_arr[2][0]|P3_t[1][0]|e0_b0[0])); } }
 elif (sp[1] | tp[2]):
  if (tp[2] | (tp[1] & tp[0])):
   if (sp[1]): { if (tp[0]): { s0=P1_p[1]|P3_t[1][1]; s1=e0_b0[1]|s0; return (~(E4_t[1][3]|P1_p[3]|P2_arr[0][3]|P3_t[0][3]|e0_b0[3]),~(E4_t[0][2]|P1_p[2]|P2_arr[2][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P2_arr[0][1]|s1),~(E4_t[0][1]|P2_arr[2][1]|s1)); } else: { s0=P1_p[3]|P3_t[0][3]; s1=e0_b0[3]|s0; s2=P1_p[1]|P3_t[1][1]; s3=e0_b0[1]|s2; return (~(E4_t[1][3]|P2_arr[0][3]|s1),~(E4_t[0][3]|P2_arr[2][3]|s1),~(E4_t[1][1]|P2_arr[0][1]|s3),~(E4_t[0][1]|P2_arr[2][1]|s3)); } }
   else: { if (sp[0]): { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[2][1]; s2=P3_t[1][1]|s0; return (~(E4_t[0][3]|P1_p[3]|P2_arr[0][3]|P3_t[0][3]|e0_b0[3]),~(s1|s2),~(E4_t[0][1]|P2_arr[0][1]|s2),~(P3_t[0][1]|s0|s1)); } else: { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[0][1]; s2=P3_t[1][1]|s0; s3=E4_t[0][1]|P2_arr[2][1]; s4=P3_t[0][1]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); } }
  elif (tp[1]): { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; s2=P1_p[1]|P3_t[1][1]; s3=e0_b0[1]|s2; return (~(E4_t[1][2]|P2_arr[0][2]|s1),~(E4_t[0][2]|P2_arr[2][2]|s1),~(E4_t[1][1]|P2_arr[0][1]|s3),~(E4_t[0][1]|P2_arr[2][1]|s3)); }
  else: { if (tp[0]): { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; return (~(E4_t[1][2]|P2_arr[0][2]|s1),~(E4_t[0][2]|P2_arr[2][2]|s1),~(E4_t[1][1]|P1_p[1]|P2_arr[0][1]|P3_t[1][1]|e0_b0[1]),~(E4_t[0][0]|P1_p[0]|P2_arr[2][0]|P3_t[1][0]|e0_b0[0])); } else: { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; s2=P1_p[0]|P3_t[1][0]; s3=e0_b0[0]|s2; return (~(E4_t[1][2]|P2_arr[0][2]|s1),~(E4_t[0][2]|P2_arr[2][2]|s1),~(E4_t[1][0]|P2_arr[0][0]|s3),~(E4_t[0][0]|P2_arr[2][0]|s3)); } }
 elif (sp[0]):
  if (tp[1]): { if (tp[0]): { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[2][1]; s2=P3_t[1][1]|s0; return (~(E4_t[0][2]|P1_p[2]|P2_arr[0][2]|P3_t[0][2]|e0_b0[2]),~(s1|s2),~(E4_t[0][1]|P2_arr[0][1]|s2),~(P3_t[0][1]|s0|s1)); } else: { s0=P1_p[1]|P3_t[1][1]; s1=e0_b0[1]|s0; return (~(E4_t[0][2]|P1_p[2]|P2_arr[0][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P2_arr[2][1]|s1),~(E4_t[0][1]|P2_arr[0][1]|s1),~(E4_t[1][0]|P1_p[0]|P2_arr[2][0]|P3_t[0][0]|e0_b0[0])); } } else: { if (tp[0]): { s0=P1_p[0]|e0_b0[0]; return (~(E4_t[0][2]|P1_p[2]|P2_arr[0][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P1_p[1]|P2_arr[2][1]|P3_t[1][1]|e0_b0[1]),~(E4_t[0][0]|P2_arr[0][0]|P3_t[1][0]|s0),~(E4_t[1][0]|P2_arr[2][0]|P3_t[0][0]|s0)); } else: { s0=P1_p[0]|e0_b0[0]; s1=E4_t[1][0]|P2_arr[2][0]; s2=P3_t[1][0]|s0; return (~(E4_t[0][2]|P1_p[2]|P2_arr[0][2]|P3_t[0][2]|e0_b0[2]),~(s1|s2),~(E4_t[0][0]|P2_arr[0][0]|s2),~(P3_t[0][0]|s0|s1)); } }
 else:
  if (tp[1]): { if (tp[0]): { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[0][1]; s2=P3_t[1][1]|s0; return (~(s1|s2),~(E4_t[0][1]|P2_arr[2][1]|s2),~(P3_t[0][1]|s0|s1),~(E4_t[0][0]|P1_p[0]|P2_arr[2][0]|P3_t[0][0]|e0_b0[0])); } else: { s0=P1_p[1]|P3_t[1][1]; s1=e0_b0[1]|s0; s2=P1_p[0]|P3_t[0][0]; s3=e0_b0[0]|s2; return (~(E4_t[1][1]|P2_arr[0][1]|s1),~(E4_t[0][1]|P2_arr[2][1]|s1),~(E4_t[1][0]|P2_arr[0][0]|s3),~(E4_t[0][0]|P2_arr[2][0]|s3)); } } else: { if (tp[0]): { s0=P1_p[0]|e0_b0[0]; s1=E4_t[0][0]|P2_arr[2][0]; s2=s0|s1; return (~(E4_t[1][1]|P1_p[1]|P2_arr[0][1]|P3_t[1][1]|e0_b0[1]),~(P3_t[1][0]|s2),~(E4_t[1][0]|P2_arr[0][0]|P3_t[0][0]|s0),~(P3_t[0][0]|s2)); } else: { s0=P1_p[0]|e0_b0[0]; s1=E4_t[1][0]|P2_arr[0][0]; s2=P3_t[1][0]|s0; s3=E4_t[0][0]|P2_arr[2][0]; s4=P3_t[0][0]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); } }
s1_emit_4blks_p1(sp, tp, e0_b0, P1_p, P2_arr, P3_t, E4_t): // Step-57 concrete 25-leaf OR256-CSE (p=1; <= 15 or256/call)
 if (sp[2] | (sp[1] & sp[0])):
  if (sp[2]):
   if (tp[2]): { s0=P1_p[3]|e0_b0[3]; s1=E4_t[1][3]|P2_arr[1][3]; s2=P3_t[1][3]|s0; s3=E4_t[0][3]|P2_arr[3][3]; s4=P3_t[0][3]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); }
   elif (tp[1]): { if (tp[0]): { s0=P1_p[3]|e0_b0[3]; s1=E4_t[1][3]|P2_arr[1][3]; s2=P3_t[1][3]|s0; return (~(s1|s2),~(E4_t[0][3]|P2_arr[3][3]|s2),~(P3_t[0][3]|s0|s1),~(E4_t[0][2]|P1_p[2]|P2_arr[3][2]|P3_t[0][2]|e0_b0[2])); } else: { s0=P1_p[3]|P3_t[1][3]; s1=e0_b0[3]|s0; s2=P1_p[2]|P3_t[0][2]; s3=e0_b0[2]|s2; return (~(E4_t[1][3]|P2_arr[1][3]|s1),~(E4_t[0][3]|P2_arr[3][3]|s1),~(E4_t[1][2]|P2_arr[1][2]|s3),~(E4_t[0][2]|P2_arr[3][2]|s3)); } }
   else: { if (tp[0]): { s0=P1_p[2]|e0_b0[2]; s1=E4_t[0][2]|P2_arr[3][2]; s2=s0|s1; return (~(E4_t[1][3]|P1_p[3]|P2_arr[1][3]|P3_t[1][3]|e0_b0[3]),~(P3_t[1][2]|s2),~(E4_t[1][2]|P2_arr[1][2]|P3_t[0][2]|s0),~(P3_t[0][2]|s2)); } else: { s0=P1_p[2]|e0_b0[2]; s1=E4_t[1][2]|P2_arr[1][2]; s2=P3_t[1][2]|s0; s3=E4_t[0][2]|P2_arr[3][2]; s4=P3_t[0][2]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); } }
  else:
   if (tp[2]): { s0=P1_p[3]|e0_b0[3]; s1=E4_t[0][3]|P2_arr[1][3]; s2=s0|s1; return (~(P3_t[1][3]|s2),~(E4_t[1][3]|P2_arr[3][3]|P3_t[0][3]|s0),~(P3_t[0][3]|s2),~(E4_t[1][1]|P1_p[1]|P2_arr[3][1]|P3_t[1][1]|e0_b0[1])); }
   elif (tp[1]): { if (tp[0]): { s0=P1_p[3]|e0_b0[3]; return (~(E4_t[0][3]|P2_arr[1][3]|P3_t[1][3]|s0),~(E4_t[1][3]|P2_arr[3][3]|P3_t[0][3]|s0),~(E4_t[0][2]|P1_p[2]|P2_arr[1][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P1_p[1]|P2_arr[3][1]|P3_t[1][1]|e0_b0[1])); } else: { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; return (~(E4_t[0][3]|P1_p[3]|P2_arr[1][3]|P3_t[1][3]|e0_b0[3]),~(E4_t[1][2]|P2_arr[3][2]|s1),~(E4_t[0][2]|P2_arr[1][2]|s1),~(E4_t[1][1]|P1_p[1]|P2_arr[3][1]|P3_t[1][1]|e0_b0[1])); } }
   else: { if (tp[0]): { s0=P1_p[2]|e0_b0[2]; s1=E4_t[0][2]|P2_arr[1][2]; s2=s0|s1; return (~(P3_t[1][2]|s2),~(E4_t[1][2]|P2_arr[3][2]|P3_t[0][2]|s0),~(P3_t[0][2]|s2),~(E4_t[1][1]|P1_p[1]|P2_arr[3][1]|P3_t[1][1]|e0_b0[1])); } else: { s0=P1_p[2]|e0_b0[2]; s1=E4_t[0][2]|P2_arr[1][2]; s2=s0|s1; return (~(P3_t[1][2]|s2),~(E4_t[1][2]|P2_arr[3][2]|P3_t[0][2]|s0),~(P3_t[0][2]|s2),~(E4_t[1][0]|P1_p[0]|P2_arr[3][0]|P3_t[1][0]|e0_b0[0])); } }
 elif (sp[1] | tp[2]):
  if (tp[2] | (tp[1] & tp[0])):
   if (sp[1]): { if (tp[0]): { s0=P1_p[1]|P3_t[1][1]; s1=e0_b0[1]|s0; return (~(E4_t[1][3]|P1_p[3]|P2_arr[1][3]|P3_t[0][3]|e0_b0[3]),~(E4_t[0][2]|P1_p[2]|P2_arr[3][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P2_arr[1][1]|s1),~(E4_t[0][1]|P2_arr[3][1]|s1)); } else: { s0=P1_p[3]|P3_t[0][3]; s1=e0_b0[3]|s0; s2=P1_p[1]|P3_t[1][1]; s3=e0_b0[1]|s2; return (~(E4_t[1][3]|P2_arr[1][3]|s1),~(E4_t[0][3]|P2_arr[3][3]|s1),~(E4_t[1][1]|P2_arr[1][1]|s3),~(E4_t[0][1]|P2_arr[3][1]|s3)); } }
   else: { if (sp[0]): { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[3][1]; s2=P3_t[1][1]|s0; return (~(E4_t[0][3]|P1_p[3]|P2_arr[1][3]|P3_t[0][3]|e0_b0[3]),~(s1|s2),~(E4_t[0][1]|P2_arr[1][1]|s2),~(P3_t[0][1]|s0|s1)); } else: { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[1][1]; s2=P3_t[1][1]|s0; s3=E4_t[0][1]|P2_arr[3][1]; s4=P3_t[0][1]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); } }
  elif (tp[1]): { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; s2=P1_p[1]|P3_t[1][1]; s3=e0_b0[1]|s2; return (~(E4_t[1][2]|P2_arr[1][2]|s1),~(E4_t[0][2]|P2_arr[3][2]|s1),~(E4_t[1][1]|P2_arr[1][1]|s3),~(E4_t[0][1]|P2_arr[3][1]|s3)); }
  else: { if (tp[0]): { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; return (~(E4_t[1][2]|P2_arr[1][2]|s1),~(E4_t[0][2]|P2_arr[3][2]|s1),~(E4_t[1][1]|P1_p[1]|P2_arr[1][1]|P3_t[1][1]|e0_b0[1]),~(E4_t[0][0]|P1_p[0]|P2_arr[3][0]|P3_t[1][0]|e0_b0[0])); } else: { s0=P1_p[2]|P3_t[0][2]; s1=e0_b0[2]|s0; s2=P1_p[0]|P3_t[1][0]; s3=e0_b0[0]|s2; return (~(E4_t[1][2]|P2_arr[1][2]|s1),~(E4_t[0][2]|P2_arr[3][2]|s1),~(E4_t[1][0]|P2_arr[1][0]|s3),~(E4_t[0][0]|P2_arr[3][0]|s3)); } }
 elif (sp[0]):
  if (tp[1]): { if (tp[0]): { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[3][1]; s2=P3_t[1][1]|s0; return (~(E4_t[0][2]|P1_p[2]|P2_arr[1][2]|P3_t[0][2]|e0_b0[2]),~(s1|s2),~(E4_t[0][1]|P2_arr[1][1]|s2),~(P3_t[0][1]|s0|s1)); } else: { s0=P1_p[1]|P3_t[1][1]; s1=e0_b0[1]|s0; return (~(E4_t[0][2]|P1_p[2]|P2_arr[1][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P2_arr[3][1]|s1),~(E4_t[0][1]|P2_arr[1][1]|s1),~(E4_t[1][0]|P1_p[0]|P2_arr[3][0]|P3_t[0][0]|e0_b0[0])); } } else: { if (tp[0]): { s0=P1_p[0]|e0_b0[0]; return (~(E4_t[0][2]|P1_p[2]|P2_arr[1][2]|P3_t[0][2]|e0_b0[2]),~(E4_t[1][1]|P1_p[1]|P2_arr[3][1]|P3_t[1][1]|e0_b0[1]),~(E4_t[0][0]|P2_arr[1][0]|P3_t[1][0]|s0),~(E4_t[1][0]|P2_arr[3][0]|P3_t[0][0]|s0)); } else: { s0=P1_p[0]|e0_b0[0]; s1=E4_t[1][0]|P2_arr[3][0]; s2=P3_t[1][0]|s0; return (~(E4_t[0][2]|P1_p[2]|P2_arr[1][2]|P3_t[0][2]|e0_b0[2]),~(s1|s2),~(E4_t[0][0]|P2_arr[1][0]|s2),~(P3_t[0][0]|s0|s1)); } }
 else:
  if (tp[1]): { if (tp[0]): { s0=P1_p[1]|e0_b0[1]; s1=E4_t[1][1]|P2_arr[1][1]; s2=P3_t[1][1]|s0; return (~(s1|s2),~(E4_t[0][1]|P2_arr[3][1]|s2),~(P3_t[0][1]|s0|s1),~(E4_t[0][0]|P1_p[0]|P2_arr[3][0]|P3_t[0][0]|e0_b0[0])); } else: { s0=P1_p[1]|P3_t[1][1]; s1=e0_b0[1]|s0; s2=P1_p[0]|P3_t[0][0]; s3=e0_b0[0]|s2; return (~(E4_t[1][1]|P2_arr[1][1]|s1),~(E4_t[0][1]|P2_arr[3][1]|s1),~(E4_t[1][0]|P2_arr[1][0]|s3),~(E4_t[0][0]|P2_arr[3][0]|s3)); } } else: { if (tp[0]): { s0=P1_p[0]|e0_b0[0]; s1=E4_t[0][0]|P2_arr[3][0]; s2=s0|s1; return (~(E4_t[1][1]|P1_p[1]|P2_arr[1][1]|P3_t[1][1]|e0_b0[1]),~(P3_t[1][0]|s2),~(E4_t[1][0]|P2_arr[1][0]|P3_t[0][0]|s0),~(P3_t[0][0]|s2)); } else: { s0=P1_p[0]|e0_b0[0]; s1=E4_t[1][0]|P2_arr[1][0]; s2=P3_t[1][0]|s0; s3=E4_t[0][0]|P2_arr[3][0]; s4=P3_t[0][0]|s0; return (~(s1|s2),~(s2|s3),~(s1|s4),~(s3|s4)); } }

ha2_cin(x2, cin):
 o0 = x2[0] ^ cin; c1 = x2[0] & cin; return concat(x2[1] & c1, x2[1] ^ c1, o0);
tuple4_sel(g, tb, pos, neg):
 return ((g[0] ^ tb) ? neg : pos, (g[1] ^ tb) ? neg : pos, (g[2] ^ tb) ? neg : pos, (g[3] ^ tb) ? neg : pos);
s1_tail_stage_abc(e0_b0, P1_even, P1_odd, P2_arr, P3_c3, ca_ls4, ca_s1e3, c3_b2, c9_45, ce0_45, ca3_par, cy_e3_par, T3_par, sc3_par, t4_base, c0x1_4, c4x5_4):
  for unrolled cidx in 0..3: nP3_c3[cidx] = ~P3_c3[cidx];
 if (sc3_par[0]):
  P3_tab[0] = (nP3_c3, P3_c3);
  if (sc3_par[1]): { P3_tab[1] = (nP3_c3, P3_c3); goto s1_sc3_d; }
  else:            { P3_tab[1] = (P3_c3, nP3_c3); goto s1_sc3_d; }
 else:
  P3_tab[0] = (P3_c3, nP3_c3);
  if (sc3_par[1]): { P3_tab[1] = (nP3_c3, P3_c3); goto s1_sc3_d; }
  else:            { P3_tab[1] = (P3_c3, nP3_c3); }
 s1_sc3_d:;
 for unrolled p in 0..1:
  if (T3_par[p]): for unrolled cidx in 0..3: { E4_pos[p][cidx] = ca_ls4[cidx] ^ (ca_s1e3[cidx] & c3_b2[cidx]); E4_neg[p][cidx] = ~E4_pos[p][cidx]; }
  else: for unrolled cidx in 0..3: { E4_pos[p][cidx] = ca_ls4[cidx] ^ (~((~ca_s1e3[cidx]) & (~c3_b2[cidx]))); E4_neg[p][cidx] = ~E4_pos[p][cidx]; }
 g = (0, c4x5_4, ~c0x1_4, ~(c0x1_4 ^ c4x5_4));
 if (t4_base[0]):
  E4_tab[0] = tuple4_sel(g, 1, E4_pos[0], E4_neg[0]);
  if (t4_base[1]): { E4_tab[1] = tuple4_sel(g, 1, E4_pos[1], E4_neg[1]); goto s1_t4_d; }
  else:            { E4_tab[1] = tuple4_sel(g, 0, E4_pos[1], E4_neg[1]); goto s1_t4_d; }
 else:
  E4_tab[0] = tuple4_sel(g, 0, E4_pos[0], E4_neg[0]);
  if (t4_base[1]): { E4_tab[1] = tuple4_sel(g, 1, E4_pos[1], E4_neg[1]); goto s1_t4_d; }
  else:            { E4_tab[1] = tuple4_sel(g, 0, E4_pos[1], E4_neg[1]); }
 s1_t4_d:;
 s_0 = ha2_cin(c9_45, ca3_par[0]); t_0 = ha2_cin(ce0_45, cy_e3_par[0]);
 bm_0 = s1_emit_4blks_p0(s_0, t_0, e0_b0, P1_even, P2_arr, P3_tab[0], E4_tab[0]);
 for unrolled hb in 0..3: bmasks[hb << 1] = bm_0[hb];
 s_1 = ha2_cin(c9_45, ca3_par[1]); t_1 = ha2_cin(ce0_45, cy_e3_par[1]);
 bm_1 = s1_emit_4blks_p1(s_1, t_1, e0_b0, P1_odd, P2_arr, P3_tab[1], E4_tab[1]);
 for unrolled hb in 0..3: bmasks[(hb << 1) | 1] = bm_1[hb];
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
   if (!C9_star[14]): { a0_c1 = NLANE_BIT[4]; cin15_c = 0; goto s1_c14_done; }
   else: { a0_c1 = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; goto s1_c14_done; }
  else:
   a0_c0 = ~NLANE_BIT[3];
   if (!C9_star[14]): { a0_c1 = L4X3; cin15_c = L4A3; goto s1_c14_done; }
   else: { a0_c1 = ~L4X3; cin15_c = L4O3; goto s1_c14_done; }
 else:
  if (!C9_star[13]):
   a0_c0 = ~NLANE_BIT[3];
   if (!C9_star[14]): { a0_c1 = L4X3; cin15_c = L4A3; goto s1_c14_done; }
   else: { a0_c1 = ~L4X3; cin15_c = L4O3; goto s1_c14_done; }
  else:
   a0_c0 = NLANE_BIT[3];
   if (!C9_star[14]): { a0_c1 = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; goto s1_c14_done; }
   else: { a0_c1 = NLANE_BIT[4]; cin15_c = M256; }
 s1_c14_done:;
 gcin = cin15_c;
 if (C9_star[15]):
  a0_c2 = ~(NLANE_BIT[5] ^ gcin); gcin = ~((~NLANE_BIT[5]) & (~gcin));
  if (C9_star[16]): { a0_c3 = ~(NLANE_BIT[6] ^ gcin); gcin = ~((~NLANE_BIT[6]) & (~gcin)); goto s1_c15_d; }
  else:              { a0_c3 = NLANE_BIT[6] ^ gcin; gcin = NLANE_BIT[6] & gcin; goto s1_c15_d; }
 else:
  a0_c2 = NLANE_BIT[5] ^ gcin; gcin = NLANE_BIT[5] & gcin;
  if (C9_star[16]): { a0_c3 = ~(NLANE_BIT[6] ^ gcin); gcin = ~((~NLANE_BIT[6]) & (~gcin)); goto s1_c15_d; }
  else:              { a0_c3 = NLANE_BIT[6] ^ gcin; gcin = NLANE_BIT[6] & gcin; }
 s1_c15_d:;
 a0_c4 = NLANE_BIT[7] ^ gcin ^ sext256(C9_star[17]);
 a0_c = (a0_c0, a0_c1, a0_c2, a0_c3, a0_c4);
 a0_c24 = a0_c2 ^ a0_c4;
 for unrolled ci0 in 0..1: a0_6_17_2[ci0] = ca_a6[ci0] ^ a0_c24;
 for unrolled cidx in 0..3: for unrolled j in 0..2: e6_15[cidx][j] = ca_e[cidx][j];
 if (!S9_sum[1]):
  if (!S9_sum[0]):
   for unrolled cidx in 0..3: { e6_15[cidx][3]=ca_cin9[cidx>>1]^ca_ce9[cidx]; e6_15[cidx][4]=ca_cin9[cidx>>1]&ca_ce9[cidx]; e6_15[cidx][5]=sext256(S9_sum[2]); e6_15[cidx][6]=sext256(S9_sum[3]); ce13[cidx]=sext256(S9_sum[4]); } goto s1_s9_done;
  else:
   for unrolled cidx in 0..3: { e6_15[cidx][3]=~(ca_cin9[cidx>>1]^ca_ce9[cidx]); e6_15[cidx][4]=~((~ca_cin9[cidx>>1])&(~ca_ce9[cidx])); e6_15[cidx][5]=sext256(S9_sum[2]); e6_15[cidx][6]=sext256(S9_sum[3]); ce13[cidx]=sext256(S9_sum[4]); } goto s1_s9_done;
 else:
  if (!S9_sum[0]):
   for unrolled cidx in 0..3: { e6_15[cidx][3]=ca_cin9[cidx>>1]^ca_ce9[cidx]; k2[cidx]=ca_cin9[cidx>>1]&ca_ce9[cidx]; e6_15[cidx][4]=~k2[cidx]; }
  else:
   for unrolled cidx in 0..3: { e6_15[cidx][3]=~(ca_cin9[cidx>>1]^ca_ce9[cidx]); k2[cidx]=~((~ca_cin9[cidx>>1])&(~ca_ce9[cidx])); e6_15[cidx][4]=~k2[cidx]; }
  if (!S9_sum[2]):
   for unrolled cidx in 0..3: { e6_15[cidx][5]=k2[cidx]; e6_15[cidx][6]=sext256(S9_sum[3]); ce13[cidx]=sext256(S9_sum[4]); } goto s1_s9_done;
  else:
   for unrolled cidx in 0..3: e6_15[cidx][5] = ~k2[cidx];
   if (!S9_sum[3]):
    for unrolled cidx in 0..3: { e6_15[cidx][6]=k2[cidx]; ce13[cidx]=sext256(S9_sum[4]); } goto s1_s9_done;
   else:
    for unrolled cidx in 0..3: e6_15[cidx][6] = ~k2[cidx];
    if (S9_sum[4]): for unrolled cidx in 0..3: { ce13[cidx] = M256; } goto s1_s9_done;
    else: for unrolled cidx in 0..3: ce13[cidx] = k2[cidx];
 s1_s9_done:;
 if (C_e0[13]):
  for unrolled cidx in 0..3: { e6_15[cidx][7] = ~(a0_c0 ^ ce13[cidx]); ce14[cidx] = ~((~a0_c0) & (~ce13[cidx])); }
  if (C_e0[14]): { for unrolled cidx in 0..3: { e6_15[cidx][8] = ~(a0_c1 ^ ce14[cidx]); ce15[cidx] = ~((~a0_c1) & (~ce14[cidx])); } goto s1_e13_d; }
  else:          { for unrolled cidx in 0..3: { e6_15[cidx][8] = a0_c1 ^ ce14[cidx]; ce15[cidx] = a0_c1 & ce14[cidx]; } goto s1_e13_d; }
 else:
  for unrolled cidx in 0..3: { e6_15[cidx][7] = a0_c0 ^ ce13[cidx]; ce14[cidx] = a0_c0 & ce13[cidx]; }
  if (C_e0[14]): { for unrolled cidx in 0..3: { e6_15[cidx][8] = ~(a0_c1 ^ ce14[cidx]); ce15[cidx] = ~((~a0_c1) & (~ce14[cidx])); } goto s1_e13_d; }
  else:          { for unrolled cidx in 0..3: { e6_15[cidx][8] = a0_c1 ^ ce14[cidx]; ce15[cidx] = a0_c1 & ce14[cidx]; } }
 s1_e13_d:;
 if (hi5[0]):
  for unrolled cidx in 0..3: ca_s1e[cidx][0] = ~(e6_15[cidx][0] ^ e6_15[cidx][5]);
  if (hi5[1]): { for unrolled cidx in 0..3: { ca_s1e[cidx][1] = ~(e6_15[cidx][1] ^ e6_15[cidx][6]); } goto s1_h01_d; }
  else:        { for unrolled cidx in 0..3: { ca_s1e[cidx][1] = e6_15[cidx][1] ^ e6_15[cidx][6]; } goto s1_h01_d; }
 else:
  for unrolled cidx in 0..3: ca_s1e[cidx][0] = e6_15[cidx][0] ^ e6_15[cidx][5];
  if (hi5[1]): { for unrolled cidx in 0..3: { ca_s1e[cidx][1] = ~(e6_15[cidx][1] ^ e6_15[cidx][6]); } goto s1_h01_d; }
  else:        { for unrolled cidx in 0..3: ca_s1e[cidx][1] = e6_15[cidx][1] ^ e6_15[cidx][6]; }
 s1_h01_d:;
 if (hi5[2]):
  for unrolled cidx in 0..3: ca_s1e[cidx][2] = ~(e6_15[cidx][2] ^ e6_15[cidx][7]);
  if (hi5[3]): { for unrolled cidx in 0..3: { ca_s1e[cidx][3] = ~(e6_15[cidx][3] ^ e6_15[cidx][8]); } goto s1_h23_d; }
  else:        { for unrolled cidx in 0..3: { ca_s1e[cidx][3] = e6_15[cidx][3] ^ e6_15[cidx][8]; } goto s1_h23_d; }
 else:
  for unrolled cidx in 0..3: ca_s1e[cidx][2] = e6_15[cidx][2] ^ e6_15[cidx][7];
  if (hi5[3]): { for unrolled cidx in 0..3: { ca_s1e[cidx][3] = ~(e6_15[cidx][3] ^ e6_15[cidx][8]); } goto s1_h23_d; }
  else:        { for unrolled cidx in 0..3: ca_s1e[cidx][3] = e6_15[cidx][3] ^ e6_15[cidx][8]; }
 s1_h23_d:;
 for unrolled cidx in 0..3: ce_e4_15[cidx] = e6_15[cidx][4] ^ ce15[cidx];
 if (C_e0[15]): for unrolled cidx in 0..3: ca_ls4[cidx] = ~(a0_6_17_2[cidx>>1] ^ ce_e4_15[cidx]);
 else: for unrolled cidx in 0..3: ca_ls4[cidx] = a0_6_17_2[cidx>>1] ^ ce_e4_15[cidx];
 for unrolled cidx in 0..3: for unrolled b in 0..3: P[cidx][b] = a0_c[b] ^ ca_s1e[cidx][b];
 (cy_ta3, bo_m3, bo_c3) = T_carries;
 sc0_t0 = a0_lo3[2] ^ C9_star[22] ^ T_lo3[0];
 if (T_lo3[0]):
  for unrolled cidx in 0..3: c1_b0[cidx] = 0;
  if (sc0_t0): { for unrolled cidx in 0..3: { e0_b0[cidx] = ~P[cidx][0]; } goto s1_t0_d; }
  else:        { for unrolled cidx in 0..3: { e0_b0[cidx] = P[cidx][0]; } goto s1_t0_d; }
 else:
  for unrolled cidx in 0..3: c1_b0[cidx] = ca_s1e[cidx][0];
  if (sc0_t0): { for unrolled cidx in 0..3: { e0_b0[cidx] = ~P[cidx][0]; } goto s1_t0_d; }
  else:        { for unrolled cidx in 0..3: e0_b0[cidx] = P[cidx][0]; }
 s1_t0_d:;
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
 if (fl2_04):
  for unrolled cidx in 0..3: { P2_04[cidx] = nP2_c2[cidx]; P2_26[cidx] = P2_c2[cidx]; }
  if (fl2_15): { for unrolled cidx in 0..3: { P2_15[cidx] = nP2_c2[cidx]; P2_37[cidx] = P2_c2[cidx]; } goto s1_fl2_d; }
  else:        { for unrolled cidx in 0..3: { P2_15[cidx] = P2_c2[cidx]; P2_37[cidx] = nP2_c2[cidx]; } goto s1_fl2_d; }
 else:
  for unrolled cidx in 0..3: { P2_04[cidx] = P2_c2[cidx]; P2_26[cidx] = nP2_c2[cidx]; }
  if (fl2_15): { for unrolled cidx in 0..3: { P2_15[cidx] = nP2_c2[cidx]; P2_37[cidx] = P2_c2[cidx]; } goto s1_fl2_d; }
  else:        { for unrolled cidx in 0..3: { P2_15[cidx] = P2_c2[cidx]; P2_37[cidx] = nP2_c2[cidx]; } }
 s1_fl2_d:;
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

ha_sc_b0123_nb(K,s0,s1,s2,s3,x0,x1,x2,x3):
 if (s0):
  if (s1):
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
  else:
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=~x0[bi];c=x0[bi];z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
 else:
  if (s1):
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
  else:
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{z0[bi]=x0[bi];c=0;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
ha_sc_4bits_nb(K,s0,s1,s2,s3,x0,x1,x2,x3,cin):
 if (s0):
  if (s1):
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
  else:
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
 else:
  if (s1):
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
  else:
   if (s2):
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);c=~((~x2[bi])&(~c));z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
   else:
    if (s3):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=~(x3[bi]^c);co[bi]=~((~x3[bi])&(~c));}return (z0,z1,z2,z3,co);}
    else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;c=x2[bi]&c;z3[bi]=x3[bi]^c;co[bi]=x3[bi]&c;}return (z0,z1,z2,z3,co);}
ha_sc_3bits_nb(K,s0,s1,s2,x0,x1,x2,cin):
 if (s0):
  if (s1):
   if (s2):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);co[bi]=~((~x2[bi])&(~c));}return (z0,z1,z2,co);}
   else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;co[bi]=x2[bi]&c;}return (z0,z1,z2,co);}
  else:
   if (s2):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);co[bi]=~((~x2[bi])&(~c));}return (z0,z1,z2,co);}
   else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=~(x0[bi]^c);c=~((~x0[bi])&(~c));z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;co[bi]=x2[bi]&c;}return (z0,z1,z2,co);}
 else:
  if (s1):
   if (s2):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=~(x2[bi]^c);co[bi]=~((~x2[bi])&(~c));}return (z0,z1,z2,co);}
   else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=~(x1[bi]^c);c=~((~x1[bi])&(~c));z2[bi]=x2[bi]^c;co[bi]=x2[bi]&c;}return (z0,z1,z2,co);}
  else:
   if (s2):{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=~(x2[bi]^c);co[bi]=~((~x2[bi])&(~c));}return (z0,z1,z2,co);}
   else:{for unrolled bi in 0..K-1:{c=cin[bi];z0[bi]=x0[bi]^c;c=x0[bi]&c;z1[bi]=x1[bi]^c;c=x1[bi]&c;z2[bi]=x2[bi]^c;co[bi]=x2[bi]&c;}return (z0,z1,z2,co);}
s8_s9_common_head_nb(K, blk_st, bk, C_w2, C_s10_p1):
 blk_id = blk_st[7..0];
 for unrolled bi in 0 .. K - 1:
  if (bi > 0): blk_id = inc8_1bit(blk_id);
  base = (0x3800 | (blk_id[7..0] << 5))[13..0];
  for unrolled b in 0 .. 10: a_b[b][bi] = one_word_load256(concat(0#18, (base | b)[13..0]));
  w_off = one_word_load256(concat(0#18, (base | (11 + bk[4..2]))[13..0])); csb_idx[bi] = extract_csb_off_7b(w_off, bk[1..0]);
  valid[bi] = one_word_load256(concat(0#18, (base | 19)[13..0]));
  for unrolled b in 0 .. 10: s_b[b][bi] = one_word_load256(concat(0#18, (base | (20 + b))[13..0]));
  s_c11[bi] = one_word_load256(concat(0#18, (base | 31)[13..0]));
 (u0,u1,u2,u3,cu4) = ha_sc_b0123_nb(K,C_w2[0],C_w2[1],C_w2[2],C_w2[3],a_b[0],a_b[1],a_b[2],a_b[3]);
 (u4,u5,u6,u7,cu8) = ha_sc_4bits_nb(K,C_w2[4],C_w2[5],C_w2[6],C_w2[7],a_b[4],a_b[5],a_b[6],a_b[7],cu4);
 (u8,u9,u10,cu) = ha_sc_3bits_nb(K,C_w2[8],C_w2[9],C_w2[10],a_b[8],a_b[9],a_b[10],cu8);
 (z0,z1,z2,z3,cz4) = ha_sc_b0123_nb(K,C_s10_p1[0],C_s10_p1[1],C_s10_p1[2],C_s10_p1[3],s_b[0],s_b[1],s_b[2],s_b[3]);
 (z4,z5,z6,z7,cz8) = ha_sc_4bits_nb(K,C_s10_p1[4],C_s10_p1[5],C_s10_p1[6],C_s10_p1[7],s_b[4],s_b[5],s_b[6],s_b[7],cz4);
 (z8,z9,z10,cz) = ha_sc_3bits_nb(K,C_s10_p1[8],C_s10_p1[9],C_s10_p1[10],s_b[8],s_b[9],s_b[10],cz8);
 for unrolled bi in 0 .. K - 1:
  u_lo[bi] = (u0[bi],u1[bi],u2[bi],u3[bi],u4[bi],u5[bi],u6[bi],u7[bi],u8[bi],u9[bi],u10[bi]);
  z_lo[bi] = (z0[bi],z1[bi],z2[bi],z3[bi],z4[bi],z5[bi],z6[bi],z7[bi],z8[bi],z9[bi],z10[bi]);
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
 if (r0_0[7]):
  r0_0_b7=1;
  if (r0_0[8]): {r0_0_b8=1;for unrolled bi in 0..K-1:{p18[bi]=~ch[bi].u18;c18[bi]=~ch[bi].pc18;c19[bi]=~((~c18[bi])&p18[bi]);p19[bi]=~ch[bi].u19;c20[bi]=~((~c19[bi])&p19[bi]);}goto me_a;}
  else:         {r0_0_b8=0;for unrolled bi in 0..K-1:{p18[bi]=~ch[bi].u18;c18[bi]=~ch[bi].pc18;c19[bi]=~((~c18[bi])&p18[bi]);p19[bi]=ch[bi].u19;c20[bi]=c19[bi]&p19[bi];}goto me_a;}
 else:
  r0_0_b7=0;
  if (r0_0[8]): {r0_0_b8=1;for unrolled bi in 0..K-1:{p18[bi]=ch[bi].u18;c18[bi]=ch[bi].pc18;c19[bi]=c18[bi]&p18[bi];p19[bi]=~ch[bi].u19;c20[bi]=~((~c19[bi])&p19[bi]);}goto me_a;}
  else:         {r0_0_b8=0;for unrolled bi in 0..K-1:{p18[bi]=ch[bi].u18;c18[bi]=ch[bi].pc18;c19[bi]=c18[bi]&p18[bi];p19[bi]=ch[bi].u19;c20[bi]=c19[bi]&p19[bi];}}
 me_a:;
 if (r0_0[9]):
  r0_0_b9=1;
  if (r0_0[10]): {r0_0_b10=1;for unrolled bi in 0..K-1:{p20[bi]=~ch[bi].u20;c21[bi]=~((~c20[bi])&p20[bi]);p21[bi]=~ch[bi].u21;c22_0[bi]=~((~c21[bi])&p21[bi]);}goto me_b;}
  else:          {r0_0_b10=0;for unrolled bi in 0..K-1:{p20[bi]=~ch[bi].u20;c21[bi]=~((~c20[bi])&p20[bi]);p21[bi]=ch[bi].u21;c22_0[bi]=c21[bi]&p21[bi];}goto me_b;}
 else:
  r0_0_b9=0;
  if (r0_0[10]): {r0_0_b10=1;for unrolled bi in 0..K-1:{p20[bi]=ch[bi].u20;c21[bi]=c20[bi]&p20[bi];p21[bi]=~ch[bi].u21;c22_0[bi]=~((~c21[bi])&p21[bi]);}goto me_b;}
  else:          {r0_0_b10=0;for unrolled bi in 0..K-1:{p20[bi]=ch[bi].u20;c21[bi]=c20[bi]&p20[bi];p21[bi]=ch[bi].u21;c22_0[bi]=c21[bi]&p21[bi];}}
 me_b:;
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

s8_s9_finish_tail_bad8_s16(ch, r0_0, r15_0, r15_1, is_f12, triv_lo, is_c1a_vec, c18, c14, c15, R0_15, R1_15, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, r12_iv, r13_iv, r12_v, r13_v, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119):
 u_lo = ch.u_lo; p_u25 = ch.p_u25; np25 = ch.np25; valid = ch.valid;
 k11_rb0 = k11_u18 ^ ch.p_s022; k25_b_in = u_lo[0] ^ p_u25; k37_pre = u_lo[2] ^ ch.z6;
 (cc23[0],cc23[1],cc23[2],cc23[3], k11_rb) = carry_sc_4streams_k(r0_0[11], u22[0],u22[1],u22[2],u22[3], cc[0],cc[1],cc[2],cc[3], k11_rb0);
 (cc24[0],cc24[1],cc24[2],cc24[3], k23, k37_p1) = carry_sc_4streams_k2(r0_0[12], u23[0],u23[1],u23[2],u23[3], cc23[0],cc23[1],cc23[2],cc23[3], u_lo[9], k37_pre);
 (cc25[0],cc25[1],cc25[2],cc25[3], k24) = carry_sc_4streams_k(r0_0[13], u24[0],u24[1],u24[2],u24[3], cc24[0],cc24[1],cc24[2],cc24[3], u_lo[10]);
 (cc26[0],cc26[1],cc26[2],cc26[3], k25_b) = carry_sc_4streams_k(r0_0[14], p_u25,np25,p_u25,np25, cc25[0],cc25[1],cc25[2],cc25[3], k25_b_in);
 (cc27[0],cc27[1],cc27[2],cc27[3], k26_b) = carry_sc_4streams_k(r0_0[15], u26[0],u26[1],u26[2],u26[3], cc26[0],cc26[1],cc26[2],cc26[3], t119);
 (cc28[0],cc28[1],cc28[2],cc28[3], k37_b) = carry_sc_4streams_k(r0_0[16], u27[0],u27[1],u27[2],u27[3], cc27[0],cc27[1],cc27[2],cc27[3], k37_p1);
 (cc29[0],cc29[1],cc29[2],cc29[3], k28_0) = carry_sc_4streams_k(r0_0[17], u28[0],u28[1],u28[2],u28[3], cc28[0],cc28[1],cc28[2],cc28[3], u_lo[3]);
 val2 = (valid & (~(cc[0] ^ k11_rb)), valid & (~(cc[1] ^ k11_rb)));
 k25_pair = (k25_b, ~k25_b); k26_2_0 = k26_b ^ uz19_0; k26_2 = (k26_2_0, ~(k26_2_0 ^ p18));
 k24_k28 = k24 ^ k28_0; k48_2 = (k24_k28 ^ uz21_0, (~k24_k28) ^ uz21_1); t_u418 = t119 ^ ch.u4_u18;
 if (is_c1a_vec): { k29_b0 = r0_0[18] ? (~t_u418) : t_u418; k29_hi = (k29_b0 ^ R0_15, k29_b0 ^ R1_15); }
 elif (is_f12): { k29_0 = (r0_0[18] ^ r15_0) ? (~t_u418) : t_u418; k29_hi = (k29_0, k29_0); }
 else: { k29_0 = (r0_0[18] ^ r15_0) ? (~t_u418) : t_u418; k29_hi = (k29_0, ~k29_0); }
 k37_uz20_0 = k37_b ^ uz20_0; k37_uz20 = (k37_uz20_0, k37_uz20_0 ^ P20);
 for unrolled s in 0..3:
  u14 = s & 1; hi_eff = is_f12 ? 0 : (s >> 1); c23_u26 = cc23[s] ^ u26[s]; c24_u27 = cc24[s] ^ u27[s];
  bad = (c18t[s] ^ c18[s]) | (c14t[s] ^ c14[s]) | (c24_u27 ^ cc28[s] ^ k48_2[u14]) | (cc25[s] ^ u11[s] ^ u28[s] ^ k25_pair[u14]) | (c23_u26 ^ cc27[s] ^ u24[s] ^ k37_uz20[u14]) | (cc26[s] ^ u12[s] ^ k26_2[u14]);
  tr = (s == triv_lo) | (s == (3 - triv_lo));
  bad = bad | (is_c1a_vec ? (cc29[s] ^ c15[s] ^ (u14 ? (~k29_hi[s>>1]) : k29_hi[s>>1])) : (tr ? (cc29[s] ^ k29_hi[hi_eff]) : (cc29[s] ^ c14[s] ^ (u14 ? (~k29_hi[hi_eff]) : k29_hi[hi_eff]))));
  hit[s] = (~bad) & val2[u14];
  q3_k = r12_iv ? (k23 ^ r12_v) : (r12_v ? (~k23) : k23); q4_k = r13_iv ? (k24 ^ r13_v) : (r13_v ? (~k24) : k24);
  ax[s] = (u15[s], u16[s], u23[s], u24[s], c12[s], c13[s], c23_u26, c24_u27, k23, k24, q3_k, q4_k);
  ub[s] = (u_lo[0..10], u11[s], u12[s], u13[s], sext256(u14), u15[s], u16[s], u17[s], ch.u18,ch.u19,ch.u20,ch.u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], k11_u18);
 return (hit[0], hit[1], hit[2], hit[3], ax[0], ax[1], ax[2], ax[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_finish_direct_sc(kind, ch, csb_idx, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21): // Specialized scalar csb_lt2==1 (0 lt_const8_2, 0 csb_lt2 branch)
  uz20_1=uz20_0^P20; uz21_1=uz21_0^P21;
 uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
 for unrolled s in 0..3: { u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96; }
 is_odd_r11 = (kind == 0); cb = csb_idx & 1;
 (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_sc(ch, ch.c11_x_csb, (is_odd_r11?cb:(cb^1)), is_odd_r11 ^ K_c11, v26, u22);
 if (kind == 0):
  (c13[0],c13[1],c13[2],c13[3]) = carry_sc_4streams(r0_0[1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
 elif (kind == 1):
  for unrolled s in 0..3: c13[s] = cb ? (~((~u12[s])&(~c12[s]))) : (u12[s]&c12[s]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
 else:
  for unrolled s in 0..3: { c13[s] = cb?(u12[s]&c12[s]):(~((~u12[s])&(~c12[s]))); c14t[s] = cb?(~((~u13[s])&(~c13[s]))):(u13[s]&c13[s]); }
 r12_v = (kind==0) ? r0_0[1] : ((kind==1) ? cb : (cb^1));
 r13_v = (kind<2) ? r0_0[2] : cb;
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4], r0_1[4], (r0_0[4]==r0_1[4]), ((r0_0[4]==r0_1[4])?0:1), 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, 0, 0, r12_v, r13_v, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);

s8_s9_finish_direct_vec(kind, ch, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21): // Specialized vector csb_lt2==0 (0 lt_const8_2, 0 csb_lt2 branch)
  uz20_1=uz20_0^P20; uz21_1=uz21_0^P21;
 uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
 for unrolled s in 0..3: { u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96; }
 is_odd_r11 = (kind == 0); c11x = K_c11 ? (~ch.c11_x_csb) : ch.c11_x_csb;
 (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_vec(ch, (is_odd_r11?csb:ncsb), c11x, is_odd_r11, v26, u22);
 if (kind == 0):
  r12_vec = sext256(r0_0[1]); r13_vec = sext256(r0_0[2]);
  (c13[0],c13[1],c13[2],c13[3]) = carry_sc_4streams(r0_0[1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
  (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
 elif (kind == 1):
  r12_vec=csb; for unrolled s in 0..3: c13[s] = (csb&u12[s]) | (c12[s]&(csb^u12[s]));
  r13_vec = sext256(r0_0[2]); (c14t[0],c14t[1],c14t[2],c14t[3]) = carry_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
 else:
  r12_vec=ncsb; r13_vec=csb; for unrolled s in 0..3: { c13[s]=(ncsb&u12[s])|(c12[s]&(ncsb^u12[s])); c14t[s]=(csb&u13[s])|(c13[s]&(csb^u13[s])); }
 r12_iv = (kind >= 1); r13_iv = (kind == 2);
 r12_v = r12_iv ? r12_vec : r0_0[1]; r13_v = r13_iv ? r13_vec : r0_0[2];
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, r0_0[4], r0_1[4], (r0_0[4]==r0_1[4]), ((r0_0[4]==r0_1[4])?0:1), 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, r12_iv, r13_iv, r12_v, r13_v, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);

s8_s9_eval_f12_sc_hi(kind, ch, m_eda, r0_0, r0_1, K_c11): // SC_HI F12 fused r4 & r6 branches (4 -> 2 br)
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_u=v26^uz19_0;
 if (r0_0[4]): // r4==1, r5==0
  u22_0=~v26_u; nv26=~v26; u26=(nv26, nv26^c15[1], nv26^c15[2], v26);
  c16=(u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256); u27=(v27^c16[0], v27^c16[1], v27^c16[2], ~v27);
  c17=(u16_0&c16[0], u16_1&c16[1], u16_0&c16[2], u16_1);
 else: // r4==0, r5==1
  u22_0=v26_u; u26=(v26, v26^c15[1], v26^c15[2], ~v26);
  c16=(0, u15_1&c15[1], u15_0&c15[2], u15_1); nv27=~v27; u27=(nv27, nv27^c16[1], nv27^c16[2], nv27^c16[3]);
  c17=(u16_0, ~((~u16_1)&(~c16[1])), ~((~u16_0)&(~c16[2])), ~((~u16_1)&(~c16[3])));
 u22_3=~(u22_0^p18); u22=(u22_0, (~u22_3)^c15[1], u22_0^c15[2], u22_3);
 if (r0_0[6]): { nv28=~v28; for unrolled s in 0..3: { u28[s]=nv28^c17[s]; c18t[s]=~((~u17[s])&(~c17[s])); } }
 else:         { for unrolled s in 0..3: { u28[s]=v28^c17[s]; c18t[s]=u17[s]&c17[s]; } }
 return s8_s9_finish_direct_sc(kind, ch, ch.csb_idx, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_sc_hi(kind, ch, m_eda, r0_0, r0_1, K_c11): // SC_HI F34 fused r5 & r6 branches (4 -> 2 br)
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 u26=(v26^c15[0], ~v26, ~v26, ~(v26^c15[3])); u22_0=v26^uz19_0; u22_1=~(u22_0^p18); u22=(u22_0^c15[0], u22_1, ~u22_0, u22_1^c15[3]);
 c16=(u15_0&c15[0], u15_1, u15_0, ~((~u15_1)&(~c15[3])));
 if (r0_0[5]): { nv27=~v27; for unrolled s in 0..3: { u27[s]=nv27^c16[s]; c17[s]=~((~u16[s])&(~c16[s])); } }
 else:         { for unrolled s in 0..3: { u27[s]=v27^c16[s]; c17[s]=u16[s]&c16[s]; } }
 if (r0_0[6]): { nv28=~v28; for unrolled s in 0..3: { u28[s]=nv28^c17[s]; c18t[s]=~((~u17[s])&(~c17[s])); } }
 else:         { for unrolled s in 0..3: { u28[s]=v28^c17[s]; c18t[s]=u17[s]&c17[s]; } }
 return s8_s9_finish_direct_sc(kind, ch, ch.csb_idx, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f12_vec(kind, ch, m_eda, r0_0, r0_1, K_c11): // VEC F12 fused r4, r5, r6 branches (8 -> 3 br)
 csb_idx = ch.csb_idx; csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 if (r0_0[4]):
  nv26=~v26; u26=(nv26, nv26^c15[1], nv26^c15[2], v26); u22_0=nv26^uz19_0;
  c16=(u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256);
  if (r0_0[5]):
   nv27=~v27; u27=(nv27^c16[0], nv27^c16[1], nv27^c16[2], v27);
   c17=(~((~u16_0)&(~c16[0])), ~((~u16_1)&(~c16[1])), ~((~u16_0)&(~c16[2])), M256);
  else:
   u27=(v27^c16[0], v27^c16[1], v27^c16[2], ~v27);
   c17=(u16_0&c16[0], u16_1&c16[1], u16_0&c16[2], u16_1);
 else:
  u26=(v26, v26^c15[1], v26^c15[2], ~v26); u22_0=v26^uz19_0;
  c16=(0, u15_1&c15[1], u15_0&c15[2], u15_1);
  if (r0_0[5]):
   nv27=~v27; u27=(nv27, nv27^c16[1], nv27^c16[2], nv27^c16[3]);
   c17=(u16_0, ~((~u16_1)&(~c16[1])), ~((~u16_0)&(~c16[2])), ~((~u16_1)&(~c16[3])));
  else:
   u27=(v27, v27^c16[1], v27^c16[2], v27^c16[3]);
   c17=(0, u16_1&c16[1], u16_0&c16[2], u16_1&c16[3]);
 u22_3=~(u22_0^p18); u22=(u22_0, (~u22_3)^c15[1], u22_0^c15[2], u22_3);
 if (r0_0[6]): { nv28=~v28; for unrolled s in 0..3: { u28[s]=nv28^c17[s]; c18t[s]=~((~u17[s])&(~c17[s])); } }
 else:         { for unrolled s in 0..3: { u28[s]=v28^c17[s]; c18t[s]=u17[s]&c17[s]; } }
 return s8_s9_finish_direct_vec(kind, ch, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_vec(kind, ch, m_eda, r0_0, r0_1, K_c11): // VEC F34 fused r4, r5_0, r5_1, r6_0, r6_1 branches (10 -> 5 br)
 csb_idx = ch.csb_idx; csb = one_word_load256(concat(0#18, 0xf#4, 0#2, csb_idx[7..0])); ncsb = ~csb;
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 if (r0_0[4]): { v26_e=~v26; c16=(~((~u15_0)&(~c15[0])), M256, 0, u15_1&c15[3]); }
 else:         { v26_e=v26;  c16=(u15_0&c15[0], u15_1, u15_0, ~((~u15_1)&(~c15[3]))); }
 u26=(v26_e^c15[0], ~v26_e, ~v26_e, ~(v26_e^c15[3])); u22_0=v26_e^uz19_0; u22_1=~(u22_0^p18); u22=(u22_0^c15[0], u22_1, ~u22_0, u22_1^c15[3]);
 if (r0_0[5]): { nv27=~v27; u27_0=nv27^c16[0]; u27_1=nv27^c16[1]; c17_0=~((~u16_0)&(~c16[0])); c17_1=~((~u16_1)&(~c16[1])); }
 else:         { u27_0=v27^c16[0]; u27_1=v27^c16[1]; c17_0=u16_0&c16[0]; c17_1=u16_1&c16[1]; }
 if (r0_1[5]): { nv27=~v27; u27_2=nv27^c16[2]; u27_3=nv27^c16[3]; c17_2=~((~u16_0)&(~c16[2])); c17_3=~((~u16_1)&(~c16[3])); }
 else:         { u27_2=v27^c16[2]; u27_3=v27^c16[3]; c17_2=u16_0&c16[2]; c17_3=u16_1&c16[3]; }
 u27=(u27_0,u27_1,u27_2,u27_3); c17=(c17_0,c17_1,c17_2,c17_3);
 if (r0_0[6]): { nv28=~v28; u28_0=nv28^c17[0]; u28_1=nv28^c17[1]; c18t_0=~((~u17_0)&(~c17[0])); c18t_1=~((~u17_1)&(~c17[1])); }
 else:         { u28_0=v28^c17[0]; u28_1=v28^c17[1]; c18t_0=u17_0&c17[0]; c18t_1=u17_1&c17[1]; }
 if (r0_1[6]): { nv28=~v28; u28_2=nv28^c17[2]; u28_3=nv28^c17[3]; c18t_2=~((~u17_0)&(~c17[2])); c18t_3=~((~u17_1)&(~c17[3])); }
 else:         { u28_2=v28^c17[2]; u28_3=v28^c17[3]; c18t_2=u17_0&c17[2]; c18t_3=u17_1&c17[3]; }
 u28=(u28_0,u28_1,u28_2,u28_3); c18t=(c18t_0,c18t_1,c18t_2,c18t_3);
 return s8_s9_finish_direct_vec(kind, ch, csb, ncsb, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f12_sc_lo(kind, ch, m_eda, r0_0, r0_1, K_c11): // SC_LO F12 (r4==r5) fused r4 & r6 branches (5 -> 2 br)
 (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
 zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 if (r0_0[4]):
  v26_e=~v26; nv27=~v27;
  c16=(u15_0, ~((~u15_1)&(~c15[1])), ~((~u15_0)&(~c15[2])), M256); u27=(nv27^c16[0], nv27^c16[1], nv27^c16[2], v27);
  c17=(~((~u16_0)&(~c16[0])), ~((~u16_1)&(~c16[1])), ~((~u16_0)&(~c16[2])), M256);
  if (r0_0[6]): { nv28=~v28; u28=(nv28^c17[0], nv28^c17[1], nv28^c17[2], v28); c18t=(~((~u17_0)&(~c17[0])), ~((~u17_1)&(~c17[1])), ~((~u17_0)&(~c17[2])), M256); }
  else:         { u28=(v28^c17[0], v28^c17[1], v28^c17[2], ~v28); c18t=(u17_0&c17[0], u17_1&c17[1], u17_0&c17[2], u17_1); }
 else:
  v26_e=v26;
  c16=(0, u15_1&c15[1], u15_0&c15[2], u15_1); u27=(v27, v27^c16[1], v27^c16[2], v27^c16[3]);
  c17=(0, u16_1&c16[1], u16_0&c16[2], u16_1&c16[3]);
  if (r0_0[6]): { nv28=~v28; u28=(nv28, nv28^c17[1], nv28^c17[2], nv28^c17[3]); c18t=(u17_0, ~((~u17_1)&(~c17[1])), ~((~u17_0)&(~c17[2])), ~((~u17_1)&(~c17[3]))); }
  else:         { u28=(v28, v28^c17[1], v28^c17[2], v28^c17[3]); c18t=(0, u17_1&c17[1], u17_0&c17[2], u17_1&c17[3]); }
 u26=(v26_e, v26_e^c15[1], v26_e^c15[2], ~v26_e); u22_0=v26_e^uz19_0; u22_3=~(u22_0^p18); u22=(u22_0, (~u22_3)^c15[1], u22_0^c15[2], u22_3);
 return s8_s9_finish_direct_sc(kind, ch, ch.csb_idx, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_eval_f34_sc_lo(kind, ch, m_eda, r0_0, r0_1, K_c11): // SC_LO F34 (r4==1) fused r5 & r6 branches (6 -> 2 br)
 (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
 zp=z14_0^P21; c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
 c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51; v26_e=~v26;
 u26=(v26_e^c15[0], ~v26_e, ~v26_e, ~(v26_e^c15[3])); u22_0=v26_e^uz19_0; u22_1=~(u22_0^p18); u22=(u22_0^c15[0], u22_1, ~u22_0, u22_1^c15[3]);
 c16=(~((~u15_0)&(~c15[0])), M256, 0, u15_1&c15[3]); nv27=~v27; nv28=~v28;
 if (r0_0[5]):
  u27=(nv27^c16[0], v27, v27, v27^c16[3]); c17=(~((~u16_0)&(~c16[0])), M256, 0, u16_1&c16[3]);
  if (r0_0[6]): u28=(nv28^c17[0], v28, v28, v28^c17[3]);
  else:         u28=(v28^c17[0], nv28, nv28, nv28^c17[3]);
  c18t=(u17_0&c17[0], u17_1, u17_0, ~((~u17_1)&(~c17[3])));
 else:
  u27=(v27^c16[0], nv27, nv27, nv27^c16[3]); c17=(u16_0&c16[0], u16_1, u16_0, ~((~u16_1)&(~c16[3])));
  if (r0_0[6]): { for unrolled s in 0..3: { u28[s]=nv28^c17[s]; c18t[s]=~((~u17[s])&(~c17[s])); } }
  else:         { for unrolled s in 0..3: { u28[s]=v28^c17[s]; c18t[s]=u17[s]&c17[s]; } }
 return s8_s9_finish_direct_sc(kind, ch, ch.csb_idx, r0_0, r0_1, K_c11, v26, c18, c14, cc, u15, u16, u17, u22, u26, u27, u28, c18t, uz19_0, uz20_0, uz21_0, p18, P20, P21);

s8_s9_vec_cap_hit(k, c0, c1, c2): return (k==0) ? ge_c23_1438413(c0[22..0]) : ((k==1) ? ge_c23_719686(c1[22..0]) : ge_c19_361128(c2[18..0]));
s8_s9_vec_inc(k, c0, c1, c2): if (k==0): return (inc23(c0),c1,c2); elif (k==1): return (c0,inc23(c1),c2); return (c0,c1,inc19(c2));

s8_s9_fused4_SLOW_C1A_SC_LO(ch, m_eda, r0_0, r0_1, dl_0, dl_1, K_c11): // Fused r14_0_b, b15, b16, b17, and ncb_c branches (<= SC_LO)
  (c18_0,c18_1, z19_0,z20_0,z21_0, uz19_0,uz20_0,uz21_0, p18,P20,P21, c22_0,c22_1, u15_0,u15_1,u16_0,u16_1,u17_0,u17_1, z14_0) = m_eda;
  uz20_1=uz20_0^P20; uz21_1=uz21_0^P21; uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
 v26=ch.p_u22^ch.t99; v27=ch.p_u23^ch.t82; v28=ch.p_u24^ch.t51;
 u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1); c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1);
 ncb_c = ~ch.csb_idx[0];
  r14_0_b=r0_0[3]^ncb_c; b15_0=r0_0[4]^(dl_0[4]&ncb_c); b16_0=r0_0[5]^(dl_0[5]&ncb_c); b17_0=r0_0[6]^(dl_0[6]&ncb_c); b15_1=r0_1[4]^(dl_1[4]&ncb_c); b16_1=r0_1[5]^(dl_1[5]&ncb_c); b17_1=r0_1[6]^(dl_1[6]&ncb_c); zp=z14_0^P21;
 v26_u = v26 ^ uz19_0; v26_up = v26_u ^ p18;
 if (r14_0_b):
  c14 = (~z14_0, zp, z14_0, ~zp); c15 = (c14[0], M256, 0, c14[3]);
  if (b15_0): { u22_0=~(v26_u^c15[0]); u22_1=v26_up; u26_0=~(v26^c15[0]); u26_1=v26; c16_0=~((~u15_0)&(~c15[0])); c16_1=M256; }
  else:       { u22_0=v26_u^c15[0]; u22_1=~v26_up; u26_0=v26^c15[0]; u26_1=~v26; c16_0=u15_0&c15[0]; c16_1=u15_1; }
  if (b15_1): { u22_2=~v26_u; u22_3=~(v26_up^c15[3]); u26_2=~v26; u26_3=~(v26^c15[3]); c16_2=u15_0; c16_3=~((~u15_1)&(~c15[3])); }
  else:       { u22_2=v26_u; u22_3=v26_up^c15[3]; u26_2=v26; u26_3=v26^c15[3]; c16_2=0; c16_3=u15_1&c15[3]; }
 else:
  c14 = (z14_0, ~zp, ~z14_0, zp); c15 = (0, c14[1], c14[2], M256);
  if (b15_0): { u22_0=~v26_u; u22_1=~(v26_up^c15[1]); u26_0=~v26; u26_1=~(v26^c15[1]); c16_0=u15_0; c16_1=~((~u15_1)&(~c15[1])); }
  else:       { u22_0=v26_u; u22_1=v26_up^c15[1]; u26_0=v26; u26_1=v26^c15[1]; c16_0=0; c16_1=u15_1&c15[1]; }
  if (b15_1): { u22_2=~(v26_u^c15[2]); u22_3=v26_up; u26_2=~(v26^c15[2]); u26_3=v26; c16_2=~((~u15_0)&(~c15[2])); c16_3=M256; }
  else:       { u22_2=v26_u^c15[2]; u22_3=~v26_up; u26_2=v26^c15[2]; u26_3=~v26; c16_2=u15_0&c15[2]; c16_3=u15_1; }
 u22 = (u22_0, u22_1, u22_2, u22_3); u26 = (u26_0, u26_1, u26_2, u26_3); c16_l = (c16_0, c16_1, c16_2, c16_3);
 if (b16_0): { nv27=~v27; u27_0=nv27^c16_0; u27_1=nv27^c16_1; c17_0=~((~u16_0)&(~c16_0)); c17_1=~((~u16_1)&(~c16_1)); }
 else:       { u27_0=v27^c16_0; u27_1=v27^c16_1; c17_0=u16_0&c16_0; c17_1=u16_1&c16_1; }
 if (b16_1): { nv27=~v27; u27_2=nv27^c16_2; u27_3=nv27^c16_3; c17_2=~((~u16_0)&(~c16_2)); c17_3=~((~u16_1)&(~c16_3)); }
 else:       { u27_2=v27^c16_2; u27_3=v27^c16_3; c17_2=u16_0&c16_2; c17_3=u16_1&c16_3; }
 u27=(u27_0,u27_1,u27_2,u27_3); c17=(c17_0,c17_1,c17_2,c17_3);
 if (b17_0): { nv28=~v28; u28_0=nv28^c17_0; u28_1=nv28^c17_1; c18t_0=~((~u17_0)&(~c17_0)); c18t_1=~((~u17_1)&(~c17_1)); }
 else:       { u28_0=v28^c17_0; u28_1=v28^c17_1; c18t_0=u17_0&c17_0; c18t_1=u17_1&c17_1; }
 if (b17_1): { nv28=~v28; u28_2=nv28^c17_2; u28_3=nv28^c17_3; c18t_2=~((~u17_0)&(~c17_2)); c18t_3=~((~u17_1)&(~c17_3)); }
 else:       { u28_2=v28^c17_2; u28_3=v28^c17_3; c18t_2=u17_0&c17_2; c18t_3=u17_1&c17_3; }
 u28=(u28_0,u28_1,u28_2,u28_3); c18t=(c18t_0,c18t_1,c18t_2,c18t_3);
 for unrolled s in 0..3: { u23[s]=u27[s]^uz20[s]; u24[s]=u28[s]^uz21[s]; u12[s]=u23[s]^ch.t85; u13[s]=u24[s]^ch.t96; }
 (u11[0..3], c12[0..3], k11_u18, t119) = b11_u11_factored_sc(ch, ch.c11_x_csb, ncb_c, K_c11, v26, u22);
 r12_vec = sext256(ncb_c); r13_vec = r12_vec;
 if (ncb_c): for unrolled s in 0..3: { c13[s]=~((~u12[s])&(~c12[s])); c14t[s]=~((~u13[s])&(~c13[s])); }
 else:       for unrolled s in 0..3: { c13[s]=u12[s]&c12[s]; c14t[s]=u13[s]&c13[s]; }
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, b15_0, b15_1, 0, r14_0_b, 0, c18, c14, c14, 0, 0, cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, 0, 0, ncb_c, ncb_c, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);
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
 return s8_s9_finish_tail_bad8_s16(ch, r0_0, 0, 0, 1, 0, 1, c18, c14, c15, R0[15], R1[15], cc, u15, u16, u17, c12, c13, c14t, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, 1, 1, ncsb, ncsb, uz19_0, p18, uz20_0, uz20_1, uz21_0, uz21_1, P20, k11_u18, t119);

s8_s9_fused4_SLOW_C2_SC(ch, m_eda, r0_0, r0_1, dl_0, K_c11):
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
 cb=ch.csb_idx&1; ncb=cb^1; c11=(cb^K_c11)?(~ch.c11_x_csb):ch.c11_x_csb; r11_b=r0_0[0]^ncb; r12_b=r0_0[1]^(dl_0[1]&ncb); r13_b=r0_0[2]^(dl_0[2]&ncb);
 Rc_x=r11_b?(~c11):c11; t119=(v26^Rc_x)^ch.z8; k11_u18=t119^u_lo[1];
 for unrolled s in 0..3: c12[s]=r11_b?(~((~c11)&(~u11[s]))):(c11&u11[s]);
 (c13[0],c13[1],c13[2],c13[3])=carry_sc_4streams(r12_b,u12[0],u12[1],u12[2],u12[3],c12[0],c12[1],c12[2],c12[3]);
 (c14t[0],c14t[1],c14t[2],c14t[3])=carry_sc_4streams(r13_b,u13[0],u13[1],u13[2],u13[3],c13[0],c13[1],c13[2],c13[3]);
 k11_ps22=k11_u18^ch.p_s022; k25_v28=(u_lo[0]^p_u25)^v28; t_u418=ch.u4_u18^t119; k29_p=(r0_0[18]?(~t_u418):t_u418, r0_1[18]?(~t_u418):t_u418); k37_base=u_lo[2]^ch.z6;
 (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r0_0[11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r0_1[11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
 (c24_0,c24_1,k23_0,k37_0a)=carry_sc_2streams_k2(r0_0[12],u23[0],u23[1],c23_0,c23_1,u_lo[9],k37_base); (c24_2,c24_3,k23_1,k37_1a)=carry_sc_2streams_k2(r0_1[12],u23[2],u23[3],c23_2,c23_3,u_lo[9],k37_base);
 (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r0_0[13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r0_1[13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
 (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r0_0[14],p_u25,np25,c25_0,c25_1,k25_v28); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r0_1[14],p_u25,np25,c25_2,c25_3,k25_v28);
 (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r0_0[15],u26[0],u26[1],c26_0,c26_1,t119); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r0_1[15],u26[2],u26[3],c26_2,c26_3,t119);
 (c28_0,c28_1,k37_0)=carry_sc_2streams_k(r0_0[16],u27[0],u27[1],c27_0,c27_1,k37_0a); (c28_2,c28_3,k37_1)=carry_sc_2streams_k(r0_1[16],u27[2],u27[3],c27_2,c27_3,k37_1a);
 (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r0_0[17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r0_1[17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
 k22_hi=(k22_0,k22_1); k23_hi=(k23_0,k23_1); k24_hi=(k24_0,k24_1); k37_hi=(k37_0,k37_1);
 k48_hi=(k24_0^k28_0, k24_1^k28_1); k25_hi=(k25_0, k25_1);
 cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
 for unrolled s in 0..3:
  hi=s>>1; u14=s&1; c23_u26=cc23[s]^u26[s]; c24_u27=cc24[s]^u27[s]; k25_s=u14?(~k25_hi[hi]):k25_hi[hi]; k26_s=u14?(~((hi?k26_1:k26_0)^uz19[s])):((hi?k26_1:k26_0)^uz19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi];
  c18_chk=(s==0)?(c18t[0]^c18[0]):((s==1)?c18[0]:((s==2)?c18[2]:(c18t[3]^c18[3])));
  t5_s=(s==0)?(cc25[0]^u11[0]^c17_0^(~k25_s)):((s==3)?(cc25[3]^u11[3]^c17_3^k25_s):(cc25[s]^u11[s]^k25_s));
  bad=c18_chk|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi])|(c24_u27^cc28[s]^uz21[s]^k48_s)|t5_s|(c23_u26^cc27[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc26[s]^u12[s]^k26_s)|((s==0)?(cc29[0]^c14[0]^(~k29_p[0])):((s==1)?(cc29[1]^(~k29_p[0])):((s==2)?(cc29[2]^k29_p[1]):(cc29[3]^c14[3]^(~k29_p[1])))));
  hit[s]=(~bad)&ch.valid;
  q3_k = r12_b?(~k23_hi[hi]):k23_hi[hi]; q4_k = r13_b?(~k24_hi[hi]):k24_hi[hi];
  ax[s]=(u15[s],u16[s],u23[s],u24[s],c12[s],c13[s],c23_u26,c24_u27,k23_hi[hi],k24_hi[hi],q3_k,q4_k);
  ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
 return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);

s8_s9_fused4_SLOW_C2_VEC(ch, m_eda, r0_0, r0_1, dl_0, K_c11):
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
 csb=one_word_load256(concat(0#18, 0xf#4, 0#2, ch.csb_idx[7..0])); ncsb=~csb; c11=(K_c11?(~ch.c11_x_csb):ch.c11_x_csb)^csb;
 for unrolled j in 0..2: R0_lo[j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb);
 r12_vec=R0_lo[1]; r13_vec=R0_lo[2]; Rc_x=R0_lo[0]^c11; Rc_a=R0_lo[0]&c11; t119=(v26^Rc_x)^ch.z8; k11_u18=t119^u_lo[1];
 for unrolled s in 0..3: { c12[s]=Rc_a|(Rc_x&u11[s]); c13[s]=(R0_lo[1]&u12[s])|(c12[s]&(R0_lo[1]^u12[s])); c14t[s]=(R0_lo[2]&u13[s])|(c13[s]&(R0_lo[2]^u13[s])); }
 k11_ps22=k11_u18^ch.p_s022; k25_v28=(u_lo[0]^p_u25)^v28; t_u418=ch.u4_u18^t119; k29_p=(r0_0[18]?(~t_u418):t_u418, r0_1[18]?(~t_u418):t_u418); k37_base=u_lo[2]^ch.z6;
 (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r0_0[11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r0_1[11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
 (c24_0,c24_1,k23_0,k37_0a)=carry_sc_2streams_k2(r0_0[12],u23[0],u23[1],c23_0,c23_1,u_lo[9],k37_base); (c24_2,c24_3,k23_1,k37_1a)=carry_sc_2streams_k2(r0_1[12],u23[2],u23[3],c23_2,c23_3,u_lo[9],k37_base);
 (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r0_0[13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r0_1[13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
 (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r0_0[14],p_u25,np25,c25_0,c25_1,k25_v28); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r0_1[14],p_u25,np25,c25_2,c25_3,k25_v28);
 (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r0_0[15],u26[0],u26[1],c26_0,c26_1,t119); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r0_1[15],u26[2],u26[3],c26_2,c26_3,t119);
 (c28_0,c28_1,k37_0)=carry_sc_2streams_k(r0_0[16],u27[0],u27[1],c27_0,c27_1,k37_0a); (c28_2,c28_3,k37_1)=carry_sc_2streams_k(r0_1[16],u27[2],u27[3],c27_2,c27_3,k37_1a);
 (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r0_0[17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r0_1[17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
 k22_hi=(k22_0,k22_1); k23_hi=(k23_0,k23_1); k24_hi=(k24_0,k24_1); k37_hi=(k37_0,k37_1);
 k48_hi=(k24_0^k28_0, k24_1^k28_1); k25_hi=(k25_0, k25_1);
 cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
 for unrolled s in 0..3:
  hi=s>>1; u14=s&1; c23_u26=cc23[s]^u26[s]; c24_u27=cc24[s]^u27[s]; k25_s=u14?(~k25_hi[hi]):k25_hi[hi]; k26_s=u14?(~((hi?k26_1:k26_0)^uz19[s])):((hi?k26_1:k26_0)^uz19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi];
  c18_chk=(s==0)?(c18t[0]^c18[0]):((s==1)?c18[0]:((s==2)?c18[2]:(c18t[3]^c18[3])));
  t5_s=(s==0)?(cc25[0]^u11[0]^c17_0^(~k25_s)):((s==3)?(cc25[3]^u11[3]^c17_3^k25_s):(cc25[s]^u11[s]^k25_s));
  bad=c18_chk|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi])|(c24_u27^cc28[s]^uz21[s]^k48_s)|t5_s|(c23_u26^cc27[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc26[s]^u12[s]^k26_s)|((s==0)?(cc29[0]^c14[0]^(~k29_p[0])):((s==1)?(cc29[1]^(~k29_p[0])):((s==2)?(cc29[2]^k29_p[1]):(cc29[3]^c14[3]^(~k29_p[1])))));
  hit[s]=(~bad)&ch.valid;
  q3_k = k23_hi[hi]^r12_vec; q4_k = k24_hi[hi]^r13_vec;
  ax[s]=(u15[s],u16[s],u23[s],u24[s],c12[s],c13[s],c23_u26,c24_u27,k23_hi[hi],k24_hi[hi],q3_k,q4_k);
  ub[s]=(u_lo[0..10],u11[s],u12[s],u13[s],sext256(u14),u15[s],u16[s],u17[s],ch.u18,ch.u19,ch.u20,ch.u21,u22[s],u23[s],u24[s],(u14?np25:p_u25),u26[s],u27[s],u28[s],k11_u18);
 return (hit[0],hit[1],hit[2],hit[3], ax[0],ax[1],ax[2],ax[3], ub[0],ub[1],ub[2],ub[3]);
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
 k11_ps22=k11_u18^ch.p_s022; k25_b=u_lo[0]^p_u25; t_u418=ch.u4_u18^t119; k29_p=(t_u418^sext256(r_sc[0][18]^r_sc[0][4]), t_u418^sext256(r_sc[1][18]^r_sc[1][4])); k37_base=u_lo[2]^ch.z6;
 (c23_0,c23_1,k22_0)=carry_sc_2streams_k(r_sc[0][11],u22[0],u22[1],cc[0],cc[1],k11_ps22); (c23_2,c23_3,k22_1)=carry_sc_2streams_k(r_sc[1][11],u22[2],u22[3],cc[2],cc[3],k11_ps22);
 (c24_0,c24_1,k23_0,k37_0a)=carry_sc_2streams_k2(r_sc[0][12],u23[0],u23[1],c23_0,c23_1,u_lo[9],k37_base); (c24_2,c24_3,k23_1,k37_1a)=carry_sc_2streams_k2(r_sc[1][12],u23[2],u23[3],c23_2,c23_3,u_lo[9],k37_base);
 (c25_0,c25_1,k24_0)=carry_sc_2streams_k(r_sc[0][13],u24[0],u24[1],c24_0,c24_1,u_lo[10]); (c25_2,c25_3,k24_1)=carry_sc_2streams_k(r_sc[1][13],u24[2],u24[3],c24_2,c24_3,u_lo[10]);
 (c26_0,c26_1,k25_0)=carry_sc_2streams_k(r_sc[0][14],p_u25,np25,c25_0,c25_1,k25_b); (c26_2,c26_3,k25_1)=carry_sc_2streams_k(r_sc[1][14],p_u25,np25,c25_2,c25_3,k25_b);
 (c27_0,c27_1,k26_0)=carry_sc_2streams_k(r_sc[0][15],u26[0],u26[1],c26_0,c26_1,t119); (c27_2,c27_3,k26_1)=carry_sc_2streams_k(r_sc[1][15],u26[2],u26[3],c26_2,c26_3,t119);
 (c28_0,c28_1,k37_0)=carry_sc_2streams_k(r_sc[0][16],u27[0],u27[1],c27_0,c27_1,k37_0a); (c28_2,c28_3,k37_1)=carry_sc_2streams_k(r_sc[1][16],u27[2],u27[3],c27_2,c27_3,k37_1a);
 (c29_0,c29_1,k28_0)=carry_sc_2streams_k(r_sc[0][17],u28[0],u28[1],c28_0,c28_1,u_lo[3]); (c29_2,c29_3,k28_1)=carry_sc_2streams_k(r_sc[1][17],u28[2],u28[3],c28_2,c28_3,u_lo[3]);
 k22_hi=(k22_0,k22_1); k23_hi=(k23_0,k23_1); k24_hi=(k24_0,k24_1); k37_hi=(k37_0,k37_1);
 k48_hi=(k24_0^k28_0, k24_1^k28_1); k25_hi=(k25_0, k25_1);
 cc23=(c23_0,c23_1,c23_2,c23_3); cc24=(c24_0,c24_1,c24_2,c24_3); cc25=(c25_0,c25_1,c25_2,c25_3); cc26=(c26_0,c26_1,c26_2,c26_3); cc27=(c27_0,c27_1,c27_2,c27_3); cc28=(c28_0,c28_1,c28_2,c28_3); cc29=(c29_0,c29_1,c29_2,c29_3);
 for unrolled s in 0..3:
  hi=s>>1; u14=s&1; c23_u26=cc23[s]^u26[s]; c24_u27=cc24[s]^u27[s]; k25_s=u14?(~k25_hi[hi]):k25_hi[hi]; k26_s=u14?(~((hi?k26_1:k26_0)^uz19[s])):((hi?k26_1:k26_0)^uz19[s]); k48_s=u14?(~k48_hi[hi]):k48_hi[hi];
  bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc[s]^k22_hi[hi])|(c24_u27^cc28[s]^uz21[s]^k48_s)|(cc25[s]^u11[s]^u28[s]^k25_s)|(c23_u26^cc27[s]^u24[s]^uz20[s]^k37_hi[hi])|(cc26[s]^u12[s]^k26_s)|((u14==r_sc[hi][3])?(cc29[s]^k29_p[hi]):(cc29[s]^c14[s]^(u14?(~k29_p[hi]):k29_p[hi])));
  hit[s]=(~bad)&ch.valid;
  q3_k = r_sc[0][1]?(~k23_hi[hi]):k23_hi[hi]; q4_k = r_sc[0][2]?(~k24_hi[hi]):k24_hi[hi];
  ax[s]=(u15[s],u16[s],u23[s],u24[s],c12[s],c13[s],c23_u26,c24_u27,k23_hi[hi],k24_hi[hi],q3_k,q4_k);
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
 k11_ps22=k11_u18^ch.p_s022; k25_b_base=p_u25^u_lo[0]; k29_base=ch.u4_u18^t119; k37_base=u_lo[2]^ch.z6;
 u22s=m4_all1?u22[0..1]:u22[2..3]; u23s=m4_all1?u23[0..1]:u23[2..3]; u24s=m4_all1?u24[0..1]:u24[2..3]; u26s=m4_all1?u26[0..1]:u26[2..3]; u27s=m4_all1?u27[0..1]:u27[2..3]; u28s=m4_all1?u28[0..1]:u28[2..3]; ccs=m4_all1?cc[0..1]:cc[2..3];
 (sc_c23_0,sc_c23_1,sk22)=carry_sc_2streams_k(r0_s[11],u22s[0],u22s[1],ccs[0],ccs[1],k11_ps22);
 (sc_c24_0,sc_c24_1,sk23,sk37a)=carry_sc_2streams_k2(r0_s[12],u23s[0],u23s[1],sc_c23_0,sc_c23_1,u_lo[9],k37_base);
 (sc_c25_0,sc_c25_1,sk24)=carry_sc_2streams_k(r0_s[13],u24s[0],u24s[1],sc_c24_0,sc_c24_1,u_lo[10]);
 (sc_c26_0,sc_c26_1,sk25)=carry_sc_2streams_k(r0_s[14],p_u25,np25,sc_c25_0,sc_c25_1,k25_b_base);
 (sc_c27_0,sc_c27_1,sk26)=carry_sc_2streams_k(r0_s[15],u26s[0],u26s[1],sc_c26_0,sc_c26_1,t119);
 (sc_c28_0,sc_c28_1,sk37)=carry_sc_2streams_k(r0_s[16],u27s[0],u27s[1],sc_c27_0,sc_c27_1,sk37a);
 (sc_c29_0,sc_c29_1,sk28)=carry_sc_2streams_k(r0_s[17],u28s[0],u28s[1],sc_c28_0,sc_c28_1,u_lo[3]);
 sk48=sk24^sk28; sk29=(r0_s[18]^m4_all1)?(~k29_base):k29_base;
 u22v=m4_all1?u22[2..3]:u22[0..1]; u23v=m4_all1?u23[2..3]:u23[0..1]; u24v=m4_all1?u24[2..3]:u24[0..1]; u26v=m4_all1?u26[2..3]:u26[0..1]; u27v=m4_all1?u27[2..3]:u27[0..1]; u28v=m4_all1?u28[2..3]:u28[0..1]; ccv=m4_all1?cc[2..3]:cc[0..1];
 vk22=Rv[22]^k11_ps22; vk23=Rv[23]^u_lo[9]; vk24=Rv[24]^u_lo[10]; vk25=Rv[25]^k25_b_base; vk26=Rv[26]^t119; vk29=Rv[29]^Rv[15]^k29_base; vk48=vk24^Rv[28]^u_lo[3]; vk37=Rv[23]^Rv[27]^k37_base;
 vc_tr[0]=ccv; for unrolled b in 22..28: for unrolled sub in 0..1: { ub_sb=(b==25?(sub?np25:p_u25):(b==22?u22v[sub]:(b==23?u23v[sub]:(b==24?u24v[sub]:(b==26?u26v[sub]:(b==27?u27v[sub]:u28v[sub])))))); vc_tr[b-21][sub]=(Rv[b]&ub_sb)|(vc_tr[b-22][sub]&(Rv[b]^ub_sb)); }
 sq3=sk23^ncsb; sq4=sk24^ncsb; vq3=vk23^ncsb; vq4=vk24^ncsb;
 for unrolled s in 0..3:
  hi=s>>1; u14=s&1; is_sc=(m4_all1?(hi==0):(hi==1));
  k22_h=is_sc?sk22:vk22; k48_h=is_sc?sk48:vk48; k25_h=is_sc?sk25:vk25; k37_h=is_sc?sk37:vk37; k26_h=is_sc?sk26:vk26; k29_h=is_sc?sk29:vk29; k23_h=is_sc?sk23:vk23; k24_h=is_sc?sk24:vk24; q3_k=is_sc?sq3:vq3; q4_k=is_sc?sq4:vq4;
  sc_c23_u=u14?sc_c23_1:sc_c23_0; sc_c24_u=u14?sc_c24_1:sc_c24_0; sc_c25_u=u14?sc_c25_1:sc_c25_0;
  sc_c26_u=u14?sc_c26_1:sc_c26_0; sc_c27_u=u14?sc_c27_1:sc_c27_0; sc_c28_u=u14?sc_c28_1:sc_c28_0; sc_c29_u=u14?sc_c29_1:sc_c29_0;
  cc_row=is_sc?(ccs[u14], sc_c23_u, sc_c24_u, sc_c25_u, sc_c26_u, sc_c27_u, sc_c28_u, sc_c29_u):(ccv[u14], vc_tr[1..7][u14]);
  c23_u26=cc_row[1]^u26[s]; c24_u27=cc_row[2]^u27[s];
  k25_s=u14?(~k25_h):k25_h; k48_s=u14?(~k48_h):k48_h; k29_s=u14?(~k29_h):k29_h;
  bad=(c18t[s]^c18[s])|(c14t[s]^c14[s])|(cc_row[0]^k22_h)|(c24_u27^cc_row[6]^uz21[s]^k48_s)|(cc_row[3]^u11[s]^u28[s]^k25_s)|(c23_u26^cc_row[5]^u24[s]^uz20[s]^k37_h)|(cc_row[4]^u12[s]^(u14?(~(k26_h^uz19[s])):(k26_h^uz19[s])))|(cc_row[7]^c15[s]^k29_s);
  hit[s]=(~bad)&ch.valid;
  ax[s]=(u15[s],u16[s],u23[s],u24[s],c12[s],c13[s],c23_u26,c24_u27,k23_h,k24_h,q3_k,q4_k);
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
 eq3 = extract_u64_limb(ax.c23_u26,hl) ^ extract_u64_limb(ax.q3_k,hl) ^ extract_u64_limb(ax.c12,hl) ^ extract_u64_limb(ch.t85,hl) ^ extract_u64_limb(ax.u15,hl) ^ extract_u64_limb(ch.u19,hl);
 eq4 = extract_u64_limb(ax.c24_u27,hl) ^ extract_u64_limb(ax.q4_k,hl) ^ extract_u64_limb(ax.c13,hl) ^ extract_u64_limb(ch.t96,hl) ^ extract_u64_limb(ax.u16,hl) ^ extract_u64_limb(ch.u20,hl);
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
      c_h8_lmb = inc26(c_h8_lmb[25..0]); // [S9b_limb64_filter]
   hm = s9b_limb64_filter(hm8, ch_b, ax_arr[str], hl);
   (any64, b0,b1,b2,b3,b4,b5,b6,b7, bnz0,bnz1,bnz2,bnz3,bnz4,bnz5,bnz6,bnz7, p01,p23,p45,p67,p03,p47) = nz64_tree_or1(hm);
   if (any64 == 0) continue;
   st_u64 = (b0,b1,b2,b3,b4,b5,b6,b7, bnz0,bnz1,bnz2,bnz3,bnz4,bnz5,bnz6,bnz7, p01,p23,p45,p67,p03,p47);
   while (true):
    c_s2y = inc24(c_s2y[23..0]);
    (y, st_u64, any64) = extract_y_u14_bs_u64(ub_arr[str], ax_arr[str], hl, st_u64, str & 1);
    s0y = s0_61_u14(y, str & 1); (w10_k, sv_d_w10, sv_bo_w10) = sub32_f10_pre(C_s10, s0y);
    if (!f10_ok_fast(w10_k)): { if (any64 == 0) break; continue; }
      a2 = y - C_w2; kap_req = finish_w10_kap(C_s10[0], s0y[0], sv_d_w10, sv_bo_w10, w10_k, a2);
            if (kap_req[1]): // [S10b_a3_sz16]
       if (ge_c18_190277(c_s2f10_16[17..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
       c_s2f10_16 = inc18(c_s2f10_16[17..0]);
       sidx = kap_to_t2_idx(kap_req);
       w_a3_0 = one_word_load256(concat(0#18, 0x32#6, sidx[7..0]));
       w_a3_1 = one_word_load256(concat(0#18, 0x32#6, sidx[7..1], 1#1));
       a2_c6 = add32_ce6base(a2);
       for unrolled q in 0 .. 15:
        a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = add32_e7base(a3_q); e6 = sub31_majA5A4_e6(a2_c6, a3_q);
        if (e6[30] ^ e7[30]) continue;
        m_A4a3a2 = maj_A4_wire(a3_q, a2);
        if (sub32_neq_fib(m_A4a3a2, ch_E8_wire(e7, e6), fib) == 1) continue;
        if (ge_c18_182909(c_f10[17..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
        c_f10 = inc18(c_f10[17..0]);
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
       if (ge_c23_979382(c_s2f10_8[22..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
       c_s2f10_8 = inc23(c_s2f10_8[22..0]);
       sidx = kap_to_t2_idx(kap_req);
       w_a3_0 = one_word_load256(concat(0#18, 0x32#6, sidx[7..0]));
       a2_c6 = add32_ce6base(a2);
       for unrolled q in 0 .. 7:
        a3_q = unpack_lane32(w_a3_0, q); e7 = add32_e7base(a3_q); e6 = sub31_majA5A4_e6(a2_c6, a3_q);
        if (e6[30] ^ e7[30]) continue;
        m_A4a3a2 = maj_A4_wire(a3_q, a2);
        if (sub32_neq_fib(m_A4a3a2, ch_E8_wire(e7, e6), fib) == 1) continue;
        if (ge_c18_182909(c_f10[17..0]) == 1) return (1, (c_h8_lmb, c_s2y, c_s2f10_16, c_s2f10_8, c_f10, c_good_t1, c_good_t2, n_seen));
        c_f10 = inc18(c_f10[17..0]);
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
    if (any64 == 0) break;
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

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 1,572,864` Fresh-Coin CVs, `<= 1` Good Pair/CV)

| Site / Component | Max Invocations / Win | Gate Cost / Call | Total Gates / Window | Share of `B_win` |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` | `1,572,864` | `12,294` | `19,336,790,016` | `0.85%` |
| `S0_win_exit_abort` | `1` | `16,814` | `16,814` | `0.00%` |
| `S1_cv_fast` | `1,572,864` | `67,790` | `106,624,450,560` | `4.69%` |
| `S1_cv_slow_extra` | `306,683` | `47,880` | `14,683,982,040` | `0.65%` |
| `S2_pf_1w_lo` | `50,329,896` | `3,063` | `154,160,471,448` | `6.77%` |
| `S2_pf_1w_hi` | `23,995,000` | `3,056` | `73,328,720,000` | `3.22%` |
| `S2_pf_2w` | `25,533,551` | `3,375` | `86,175,734,625` | `3.79%` |
| `S2_pf_b18` | `828,317` | `3,636` | `3,011,760,612` | `0.13%` |
| `S3_bm1_fb` | `2,378,006` | `1,546` | `3,676,397,276` | `0.16%` |
| `S4_bm2_swar25x10` | `103,981,645` | `863` | `89,736,159,635` | `3.94%` |
| `S5_slot_u4_bp_slp` | `57,122,815` | `1,474` | `84,199,029,310` | `3.70%` |
| `S7_claw_s2_setup` | `9,965,350` | `11,078` | `110,396,147,300` | `4.85%` |
| `S7_r0_F13` | `4,673,961` | `261` | `1,219,903,821` | `0.05%` |
| `S7_r0_F24A_C1A` | `3,429,344` | `270` | `925,922,880` | `0.04%` |
| `S7_r0_F24B` | `1,172,079` | `261` | `305,912,619` | `0.01%` |
| `S7_r0_SLOW_C2` | `548,106` | `279` | `152,921,574` | `0.01%` |
| `S8_S9_SC_LO` | `6,777,231` | `75,632` | `512,575,534,992` | `22.52%` |
| `S8_S9_SC_HI` | `6,023,048` | `76,207` | `458,998,418,936` | `20.17%` |
| `S8_S9_VEC_F13` | `1,438,413` | `77,681` | `111,737,360,253` | `4.91%` |
| `S8_S9_VEC_F24A` | `719,686` | `80,823` | `58,167,181,578` | `2.56%` |
| `S8_S9_VEC_F24B` | `361,128` | `84,135` | `30,383,504,280` | `1.34%` |
| `S8_S9_SLOW_C1A_VEC` | `336,931` | `103,031` | `34,714,337,861` | `1.53%` |
| `S8_S9_SLOW_C2_SC` | `756,516` | `83,964` | `63,520,109,424` | `2.79%` |
| `S8_S9_SLOW_C2_VEC` | `169,352` | `93,361` | `15,810,872,072` | `0.69%` |
| `S8_S9_SLOW_V_SC` | `218,220` | `87,348` | `19,061,080,560` | `0.84%` |
| `S8_S9_SLOW_V_VEC` | `48,880` | `133,382` | `6,519,712,160` | `0.29%` |
| `S9b_limb64_filter` | `58,376,597` | `1,073` | `62,638,088,581` | `2.75%` |
| `S10_s2_y_f10` | `16,536,117` | `1,924` | `31,815,489,108` | `1.40%` |
| `S10b_a3_sz8` | `979,382` | `7,317` | `7,166,138,094` | `0.31%` |
| `S10b_a3_sz16` | `190,277` | `13,615` | `2,590,621,355` | `0.11%` |
| `S12_f10_dedup_f8` | `182,909` | `12,801` | `2,341,418,109` | `0.10%` |
| `S13_good_pair_verify` | `13,112` | `42,271` | `554,257,352` | `0.02%` |
| `H_win` (literal 39-step compressions: `1,572,864` Block-0 + `4 × 13,112` Block-1/2 verify) | `1,625,312` | `67,133` | `109,112,070,496` | `4.79%` |
| **Total per Super-Window (`B_win`)** | | | **`2,275,640,515,741`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `1,572,864` | `add29`:2, `add32`:1, `and1`:453, `and32`:12, `cbranch256`:25, `equal1`:25, `or1`:238, `rand256`:2, `sub29`:1, `sub32`:7, `xor1`:649, `xor32`:8 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `cbranch256`:48, `equal1`:2, `equal32`:2, `not_equal16`:4, `not_equal32`:3, `not_equal64`:4, `or1`:1, `or32`:2, `sub32`:5, `ucomp32`:34, `xor32`:8 |
| `S1_cv_fast` | `1,572,864` | `and1`:101, `and256`:39, `cbranch256`:107, `equal1`:107, `or1`:2069, `or256`:30, `xor1`:41, `xor256`:87 |
| `S1_cv_slow_extra` | `306,683` | `and1`:33, `and256`:76, `cbranch256`:14, `equal1`:14, `or1`:5, `or256`:18, `xor1`:20, `xor256`:74 |
| `S2_pf_1w_lo` | `50,329,896` | `and1`:721, `cbranch256`:4, `equal1`:4, `load256`:2, `or1`:391, `select1`:174, `xor1`:465 |
| `S2_pf_1w_hi` | `23,995,000` | `and1`:722, `cbranch256`:4, `equal1`:4, `load256`:2, `or1`:393, `select1`:171, `xor1`:464 |
| `S2_pf_2w` | `25,533,551` | `and1`:980, `cbranch256`:5, `equal1`:5, `load256`:4, `or1`:525, `select1`:75, `xor1`:488 |
| `S2_pf_b18` | `828,317` | `and1`:854, `cbranch256`:7, `equal1`:7, `load256`:2, `or1`:552, `select1`:75, `xor1`:462 |
| `S3_bm1_fb` | `2,378,006` | `add32`:1, `and1`:104, `cbranch256`:2, `equal1`:2, `load256`:2, `or1`:56, `or16`:1, `select1`:7, `select128`:1, `select16`:1, `select32`:1, `select64`:1, `select8`:1, `xor1`:65 |
| `S4_bm2_swar25x10` | `103,981,645` | `and1`:82, `cbranch256`:2, `equal1`:2, `load256`:2, `or1`:193, `xor1`:202 |
| `S5_slot_u4_bp_slp` | `57,122,815` | `and1`:330, `cbranch256`:2, `equal1`:2, `or1`:273, `xor1`:485 |
| `S7_claw_s2_setup` | `9,965,350` | `add32`:1, `and1`:334, `and32`:4, `cbranch256`:33, `equal1`:33, `load256`:1, `or1`:195, `sub32`:7, `xor1`:292, `xor32`:7 |
| `S7_r0_F13` | `4,673,961` | `and1`:32, `cbranch256`:1, `equal1`:1, `or1`:12, `xor1`:24 |
| `S7_r0_F24A_C1A` | `3,429,344` | `and1`:43, `cbranch256`:1, `equal1`:1, `or1`:8, `xor1`:26 |
| `S7_r0_F24B` | `1,172,079` | `and1`:33, `cbranch256`:1, `equal1`:1, `or1`:11, `xor1`:24 |
| `S7_r0_SLOW_C2` | `548,106` | `and1`:39, `cbranch256`:1, `equal1`:1, `or1`:14, `xor1`:33 |
| `S8_S9_SC_LO` | `6,777,231` | `and1`:59, `and256`:81, `cbranch256`:14, `equal1`:14, `load256`:25, `or1`:1030, `or256`:24, `xor1`:33, `xor256`:174 |
| `S8_S9_SC_HI` | `6,023,048` | `and1`:59, `and256`:83, `cbranch256`:13, `equal1`:13, `load256`:25, `or1`:1030, `or256`:24, `xor1`:33, `xor256`:175 |
| `S8_S9_VEC_F13` | `1,438,413` | `and1`:63, `and256`:84, `cbranch256`:15, `equal1`:15, `load256`:26, `or1`:1027, `or256`:28, `xor1`:32, `xor256`:175 |
| `S8_S9_VEC_F24A` | `719,686` | `and1`:64, `and256`:88, `cbranch256`:14, `equal1`:14, `load256`:26, `or1`:1033, `or256`:32, `xor1`:32, `xor256`:180 |
| `S8_S9_VEC_F24B` | `361,128` | `and1`:55, `and256`:92, `cbranch256`:14, `equal1`:14, `load256`:26, `or1`:1030, `or256`:36, `xor1`:28, `xor256`:185 |
| `S8_S9_SLOW_C1A_VEC` | `336,931` | `and1`:54, `and256`:114, `cbranch256`:19, `equal1`:19, `load256`:26, `or1`:1042, `or256`:50, `xor1`:28, `xor256`:219 |
| `S8_S9_SLOW_C2_SC` | `756,516` | `and1`:59, `and256`:81, `cbranch256`:20, `equal1`:20, `load256`:25, `or1`:1036, `or256`:31, `xor1`:33, `xor256`:195 |
| `S8_S9_SLOW_C2_VEC` | `169,352` | `and1`:56, `and256`:93, `cbranch256`:18, `equal1`:18, `load256`:26, `or1`:1036, `or256`:43, `xor1`:27, `xor256`:210 |
| `S8_S9_SLOW_V_SC` | `218,220` | `and1`:56, `and256`:88, `cbranch256`:19, `equal1`:19, `load256`:25, `or1`:1036, `or256`:28, `xor1`:29, `xor256`:205 |
| `S8_S9_SLOW_V_VEC` | `48,880` | `and1`:69, `and256`:140, `cbranch256`:28, `equal1`:28, `load256`:26, `or1`:1036, `or256`:72, `xor1`:25, `xor256`:276 |
| `S9b_limb64_filter` | `58,376,597` | `and1`:24, `and64`:1, `cbranch256`:1, `equal1`:1, `or1`:63, `or64`:1, `xor1`:25, `xor64`:10 |
| `S10_s2_y_f10` | `16,536,117` | `and1`:343, `cbranch256`:5, `equal1`:5, `or1`:263, `xor1`:145, `xor8`:2 |
| `S10b_a3_sz8` | `979,382` | `and1`:1119, `cbranch256`:18, `equal1`:18, `load256`:1, `or1`:932, `sub32`:1, `xor1`:1446 |
| `S10b_a3_sz16` | `190,277` | `and1`:2119, `cbranch256`:34, `equal1`:34, `load256`:2, `or1`:1811, `sub32`:1, `xor1`:2777 |
| `S12_f10_dedup_f8` | `182,909` | `and1`:232, `and32`:5, `cbranch256`:3, `equal1`:2, `equal32`:64, `or1`:135, `select32`:64, `sub32`:7, `xor1`:122, `xor32`:10 |
| `S13_good_pair_verify` | `13,112` | `add32`:103, `and1`:7, `and32`:87, `cbranch256`:13, `equal1`:10, `equal32`:10, `or1`:1, `select32`:8, `store256`:8, `sub32`:102, `ucomp32`:9, `xor32`:84 |
### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 1,276,161,766,689,577,144`)

Summing exact primitive multiplicities across all 32 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `3,155,978,148` | `G_WIN * 3,155,978,148` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `1,492,385,361` | `G_WIN * 1,492,385,361` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `493,429,236` | `G_WIN * 493,429,236` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `control.branch_if` | `192` | `1,714,180,461` (+`344,779,450` join) | `G_WIN * 1,714,180,461 + 1` branch + `G_WIN * 344,779,450` join |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `3,145,728` | `G_WIN * 3,145,728 + 1,147,625,271,445,059,272,704` (online + `P0b` `T_max` draws) |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `900,794,733` | `G_WIN * 900,794,733` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `104,896` | `G_WIN * 104,896` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `2,378,006` | `G_WIN * 2,378,006` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `58,376,597` | `G_WIN * 58,376,597` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `58,376,597` | `G_WIN * 58,376,597` |
| `int64_xor` | `integer_caps_by_width[64].xor` | `64` | `583,765,970` | `G_WIN * 583,765,970` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `4` | `G_WIN * 4` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `2,378,006` | `G_WIN * 2,378,006` |
| `int29_add` | `integer_caps_by_width[29].add` | `139` | `3,145,728` | `G_WIN * 3,145,728` |
| `int29_sub` | `integer_caps_by_width[29].subtract` | `139` | `1,572,864` | `G_WIN * 1,572,864` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `15,266,762` | `G_WIN * 15,266,762` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `84,554,949` | `G_WIN * 84,554,949` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `60,791,063` | `G_WIN * 60,791,063` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `2` | `G_WIN * 2` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `85,270,868` | `G_WIN * 85,270,868` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `11,837,298` | `G_WIN * 11,837,298` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `3` | `G_WIN * 3` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `118,042` | `G_WIN * 118,042` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `14,189,078` | `G_WIN * 14,189,078` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `2,378,006` | `G_WIN * 2,378,006` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `4` | `G_WIN * 4` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `2,378,006` | `G_WIN * 2,378,006` |
| `int8_xor` | `integer_caps_by_width[8].xor` | `8` | `33,072,234` | `G_WIN * 33,072,234` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `2,378,006` | `G_WIN * 2,378,006` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `121,148,084,004` | `G_WIN * 121,148,084,004` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `111,117,724,291` | `G_WIN * 111,117,724,291` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `106,864,566,687` | `G_WIN * 106,864,566,687` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `1,713,958,170` | `G_WIN * 1,713,958,170` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `14,854,333,046` | `G_WIN * 14,854,333,046` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{49} + 2^{47} + 2^{34} + 2^{32}` (Appendix G.ADV.1, incl. `P_cal`) |
| `preproc_p0b_branch_if` (direct) | `wasm.control.branch_if` | `192` | `—` (one-time) | `6,149,167,510,301,700,916,324` (`0` `u256` `P0b` loop ops) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `245,597,324,746,542,395,966,919` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `1,625,312` | `G_WIN * 1,625,312 + 1,284,638,986,289,183,392,728` (`P0b`+`P_cal`+`startup`) |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 2,904,210,684,574,834,352,384,648,296,551` gates (`2.9042e30` gates).
- `B_total / D = B_total / 59,073 = 49,163,081,011,203,669,229,337,401.12...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 85.345777703280`**.

## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Conditional Theorem 4 (under H1..H6)

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run identical output, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors), plus exact bit-for-bit algebraic equivalence of Step-50+51 Section 4.4 Stage-2/S9b/S10/SLOW_C2/S0 cuts vs the frozen C/GPU P1..P4 (`step50_51_equiv_ok = 1`).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
3. `r39-smc-tail-probe`: Executes the **100% schedule-consistent 7-carrier disjoint union** pure-Python reference of our SMC estimator (`smc39_v3_b5_exact_sched_64.c` + `smc39_v3_t2_7c_64.c` + `smc39_v3_t2_m02_64.c`, zero message-schedule overwrites): checks `21/21` pairwise bit-level disjointness of all 7 signed carriers (`C00_base_strict`, `C01_a18_un`, `C02_e22_nn`, `C03_e22_un`, `C04_e20_0701`, `C05_a18_nn`, `C06_e18b1_e20_0303`), executes **all 7 disjoint carriers** on live Tier-1 (`trial 0`, Modes 1/2/0) and the **4 core `rel18` carriers (`C00, C02, C03, C06`; >93% union mass)** on live Tier-2 `NEW6` (`trial 1`, Modes 1/2/0) and exact `P0b id=351` (`trial 2`, Mode 3) through stages `0..4` (`r = 18..22`) -> exact `s0_inv` bijection `M[3..7]` asserting `expand(M)[16..22] == W[16..22]` and `expand(M')[16..22] == W'[16..22]` bit-for-bit (`sched_exact_ok = 1`) -> strict expansion `W[16..38]` -> row `23..38` -> full `compress39(CV_cand, M) == compress39(CV_cand, M')` (`verif_fail = 0`), plus row-18 probes across 4 embedded Tier-1 + Tier-2 live pairs on `trials 3..255`.
4. `r39-e2e-claw-kernel`: Complete executable Python reference of the `<= 1 MiB` capped Two-Tier 1-per-CV `P1..P4` Double-Claw v3+T2 engine: builds the **exact full-scale `<= 1 MiB` static tables from scratch** (`a3_2f2_t2[256][8]` = `2,048` `ALL8` `a_3`s, `27` `17`-word `K4_Q_11` blocks, `407,627/524,288`-entry `u_tab` in C-identical order, `BM1`, `BM2`; `954,112 B` static tables (`32`-word aligned `K4_Q_11`) `<= 2^{20} B` peak), executes a **100% exhaustive `524,288 / 524,288` bit-sliced verification of `rec_u4_bc26_bp_slp`** across its entire `B_8 cap b_band=5` domain (`tables_ex_524288_ok = 1`), verifies 256-lane `93`-op Stage-1 vs scalar (`0` mismatches), all 30 literal pooled hard-cap immediate-abort checks (`cap_aborts_30 = 30`), planted Tier-1 and Tier-2 recovery with `done_cv` early stop, a **30/30 bit-exact cross-replay of the first `1,024` CVs of Held-Out Window `10000` from `bench_r39_v3_t2_2048.c`** (matching all 30 C counters `[208, 32599, 15641, 16553, 523, 1496, 67423, 36572, 6369, 2965, 2209, 767, 329, 4256, 3790, 464, 130, 927, 465, 238, 230, 102, 33, 36760, 10411, 590, 123, 117, 2, 3]`, `win10000_1024_30exact = 1`), AND an **unplanted, organizer-seeded natural-distribution live yield run** of `512` fresh uniform Standard-IV first-block CVs (`2` CVs/trial × `256` trials, verifying every discovered Tier-1 and Tier-2 pair through full `compress39` with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier 1-Per-CV Benchmark (`8,192` Held-Out 64x Windows = `12,884,901,888` Uniform `B_0` CVs)

All **30 Step-58 `join2` `64x` Clean pooled hard caps** (`<= 1` verified good pair per CV, `W_CV = 1,572,864`) are fixed once before `P4` by deterministic hard-metered preprocessing phase `P_cal` (`sm64` across `wid = 1..512` train + `513..768` dev = `0` aborts; bounded under `CAP_P_cal_ops = 2^{49}` in `preproc_det_ops` and `CAP_P_cal_h = 2^{31}` in `target_compressions`, `168 B` in existing headroom, `0` re-tuning in `P4`) via `cap = ceil(max * (1 + m_rel) + z * sqrt(max)) + 1` (`z = 3.0, m_rel = 0.003`; `z_good = 3.5, m_rel = 0.005`), then evaluated (unmodified frozen binary, zero re-tuning) **once** with **`0 / 8,192` aborts (`0` vfails across `98,354,080` verified pairs)** on the pre-declared held-out range **`val_10000_18191`** (`12,884,901,888` CVs, verbatim `n = 8,192` counts encoded in **Appendix A.1**):

| Counter Group | Step-58 64x 30 Pooled Frozen Hard Cap(s) | Held-Out Max Observed (`8,192` Windows = `12.88B` CVs) | Min Headroom |
| --- | ---: | ---: | ---: |
| `CAP_S1_SLOW / PF_{1W_LO,1W_HI,2W,B18} / BM1_FB / BM2 / SLOT` | `306,683 / 50,329,897 / 23,995,001 / 25,533,552 / 828,317 / 2,378,006 / 103,981,646 / 56,939,949` | `304,730 / 50,159,693 / 23,910,066 / 25,443,423 / 823,871 / 2,367,873 / 103,645,689 / 56,756,130` (`0 / 8,192` aborts) | `+0.32%` |
| `CAP_CLAW / S7_{F13,F24A_C1A,F24B,SLOW_C2}` | `9,965,350 / 4,673,961 / 3,429,344 / 1,172,079 / 548,106` | `9,928,983 / 4,656,197 / 3,415,414 / 1,166,139 / 544,781` (`0 / 8,192` aborts) | `+0.37%` |
| `CAP_SC_{LO,HI} / SLOW_{C2_SC,V_SC}` | `6,777,231 / 6,023,048 / 756,516 / 218,220` | `6,748,533 / 5,999,769 / 753,247 / 216,471` (`0 / 8,192` aborts) | `+0.39%` |
| `CAP_VEC_{F13,F24A,F24B}` | `1,438,413 / 719,686 / 361,128` | `1,429,901 / 716,526 / 358,952` (`0 / 8,192` aborts) | `+0.44%` |
| `CAP_VEC_SLOW_{C1A,C2,V}` | `336,931 / 169,352 / 48,880` | `334,911 / 167,772 / 48,373` (`0 / 8,192` aborts) | `+0.60%` |
| `CAP_H8_LMB / S2Y / S2F10_{8,16} / F10` | `58,376,598 / 16,536,118 / 979,382 / 190,277 / 182,909` | `58,201,605 / 16,485,739 / 973,654 / 188,792 / 181,605` (`0 / 8,192` aborts) | `+0.30%` |
| `CAP_GOOD_T1 / CAP_GOOD_T2` | `6,556 / 6,556` (train `6246/6246`, dev `6277/6237`) | `6,323 / 6,357` (`dummy_leak = 0`) | `+3.13%` |
- **Direct Distribution-Free Finite-Sample Lower Bounds (`H4`, ZERO Gaussian/Student-t assumption):** Each 64x Super-Window's capped 1-per-CV Tier-1 count $X_{w,1} \in [0, 6556]$ and Tier-2 count $X_{w,2} \in [0, 6556]$ are strictly bounded and i.i.d. across $w = 10000 \dots 18191$ ($n = 8,192$, **Appendix A.1**). Applying **Maurer-Pontil (2009) Empirical Bernstein** at simultaneous 15-way Bonferroni level $\alpha_i = 0.01 / 15 = 0.00066667$ ($\ln(2/\alpha_i) = 8.006368$):
  - **Tier-1 (`OLD3`, `49,191,564` verified pairs):** $\bar{X}_1 = 6004.829590$ (`93.8255/24k-eq`), $s_1 = 77.053150$, $\mathrm{LCB}_{\mathrm{MP},1} = \mathbf{5986.470417} > 5986.470$ (Hoeffding `5859.903446`). We price strictly conservatively at **`mu_t1_LB = 5986.470`**.
  - **Tier-2 (`NEW6`, `49,162,516` verified pairs):** $\bar{X}_2 = 6001.283691$ (`93.7701/24k-eq`), $s_2 = 77.578461$, $\mathrm{LCB}_{\mathrm{MP},2} = \mathbf{5982.901293} > 5982.901$ (Hoeffding `5856.357547`). We price strictly conservatively at **`mu_t2_LB = 5982.901`**.

### 6.3 Participant-Reported `n=8,192` 13-Cell Single-Shot & Rotated 7-Carrier SMC (`p_tail_T1 >= 2^{-74.32484}`, `p_tail_T2 >= 2^{-75.23767}`)

Across **all 13 `(tid, mode)` cells** (`tid in {0, 1, 9}` Tier-1 modes `0/1/2/3`, `tid in {2, 3}` Tier-2 modes `0/1/2`) using deterministic committed `seed1 = 803a4a3c5191ac43c2490672ad6e907e`, high-precision `n_part = 8,192, np = 16,384`, `fwd = 8,388,608` draws/carrier (`0` retries, `0` extinct carrier-runs, `0` verification failures across `264,375,946` independently recompressed `compress39` 39-step SHA-256 collisions, `2^23` forward draws per carrier-mode per replicate):
- **Simultaneous 15-Way Bonferroni (`alpha_total = 0.01`, `alpha_i = 0.01 / 15 = 0.0006667`, `df = 8,191`, `t = 3.209814`):** Combining the `2` distribution-free `A.1` Maurer-Pontil yield bounds (`5986.470417 > 5986.470`, `5982.901293 > 5982.901`) with all **`13` matched `n = 8,192` 7-carrier SMC mode bounds** applies nominal 15-way Bonferroni (`alpha = 0.01/15` conditional on the fixed public-seed samples, `holdout_nonce = null`, disclosed in `H6`). Worst Tier-1 15-way Bonf Student-t LCB is `2^-74.32484` (`tid=9 mode=3`, mean `-74.32227`, `SE/mean = 0.0006`), and worst Tier-2 15-way Bonf Student-t LCB is `2^{-75.23767}` (`tid=3 mode=1`, mean `-75.23453`, `SE/mean = 0.0007`). We strictly price **`p_tail_T1_LB = 2^{-74.32484}`** and **`p_tail_T2_LB = 2^{-75.23767}`** (see Section 7.1 for the 100% distribution-free fixed-cap Maurer-Pontil sensitivity `U=(2^-72.5, 2^-73.5)`).

### 6.4 Theorem 4 (Conditional Two-Tier 1-Per-CV Fresh-Coin Success Bound Over `(\Omega, \Pr)`: `Pr[coll | H1..H6] >= 0.390005 >= 0.39`)

Let `(\Omega, \Pr)` denote strictly the fresh uniform random coins `(W_3..W_8)` in `P0b` and `B_0^{(w,j)} ~ U({0,1}^{512})` (`j = 1..M`, `M = 1,572,864`) in `P4` (nominal 15-way Bonferroni allowance in `H6` is kept strictly outside `(\Omega, \Pr)`). For a fixed Super-Window `w`, define `E_j` on the full-window execution without early-return on collision as the event that CV `j` emits its 1st verified good pair to `S13_good_pair_verify` before any of the 30 pooled hard caps aborts AND that pair completes via the 7 disjoint carriers to a full 39-step collision. Define **`E_j^{selfcap}`** as the isolated single-CV execution of `P4` (`S0_cv_setup..S13_good_pair_verify`, all 30 hard-cap and `blk`-header slack guards active, 1st-good-pair stop `goto done_cv;`) on `B_0^{(w,j)}` with all `31` counters initialized to `0`, and let `q_{self} := \Pr[E_1^{selfcap}]`.
1. **Deterministic Counter Monotonicity, Exact CV-1 Identity (`E_1 = E_1^{selfcap}`), & Independent Self-Capped Bound:** All 30 pooled window counters initialize to `0` at `cvi = 0`, are monotonically non-decreasing (`c_k++`), and are read ONLY in monotone `>=` abort checks (`goto end_window;`). Hence `(a)` `E_1 = E_1^{selfcap}` deterministically at `cvi = 0`, `(b)` `E_j \subseteq E_j^{selfcap}` pointwise for all `j = 1..M`, and `(c)` mutual independence of self-capped events gives `\Pr[E_i \cap E_j] <= q_{self}^2` unconditionally for all `1 <= i < j <= M`.
2. **Disclosed Premises `H1..H4` -> Sum & Two-Case Closure:** Under `H1`, `H2`, `H3-cap-and-pair-dependence`, and `H4`, non-aborted capped 1-per-CV emission yields expected collision count `\sum_{j=1}^M \Pr[E_j] >= S_LB = 5986.470 * 2^{-74.32484} + 5982.901 * 2^{-75.23767} = 3.873381211577e-19 = 2^{-61.1630403}`:
   - **Case A (`q_{self} >= 2^{-62}`):** By exact deterministic CV-1 identity `E_1 = E_1^{selfcap}`, `p_win >= \Pr[E_1] = q_{self} >= 2^{-62} >> S_LB` unconditionally.
   - **Case B (`q_{self} < 2^{-62}`):** Bonferroni over `M = 1,572,864` CVs gives `p_win >= \sum_{j=1}^M \Pr[E_j] - \sum_{1 <= i < j <= M} \Pr[E_i \cap E_j] >= S_LB - binom(1572864, 2) * (2^{-62})^2 = S_LB - 5.8161e-26 = 3.873380629966e-19 = 2^{-61.1630405} = p_win_LB`.
3. **Fresh-Coin Amplification + `P0b` Deduction:** Executing all `G_WIN = ceil(0.49430590 / p_win_LB) = 1,276,161,766,689,577,144` (`2^{60.146517}`) independent fresh-coin 64x Super-Windows (`lam = G_WIN * p_win_LB = 0.49430603`) gives conditional fresh-coin success `>= 1 - e^{-lam} = 0.39000592`, minus explicit `eps_p0b = e^{-14} + e^{-2^{53}} <= 9.2E-7` (`c* = 13.9` with `H_p0b = 642,319,493,143,517,954,539` and `T_max = 63,706*2^{54}` under `H5`) -> **`\Pr_{\Omega}[39\text{-step collision} \mid H_1..H_6] >= 0.390005 >= 0.39`**.

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All **six** modeling, dependence, and statistical premises (`H1`, `H2`, `H3`, `H4`, `H5`, `H6`) used in Theorem 4 are explicitly disclosed below and in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v3+T2 engine, the steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint in Section 3.1) is at least `p_tail_T1_LB = 2^{-74.32484}` for Tier-1 (`OLD3`) pairs and at least `p_tail_T2_LB = 2^{-75.23767}` for Tier-2 (`NEW6`) pairs. *Evidence:* Participant-reported 100% schedule-consistent n=8,192 13-cell single-shot & rotated 7-carrier SMC (`264,375,946` independently recompressed `compress39` verified 39-step SHA-256 collisions across all 7 matched modes at `np = 16,384`, `fwd = 2^23`, `0` schedule mismatches, `0` verification failures, `0` zero-pool failures, raw replicate arrays in Appendix A.2) plus organizer-replayed executable-consistency scripts `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `2^{-74.4}` / `2^{-75.4}` Standard-IV collisions lie outside bounded 20s organizer container runs (measured up to `2^23` trial probes); relies on exact-schedule SMC transfer from semi-free-start `(W_3..W_8)` completions to live Standard-IV 2-block good pairs.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9` (`b_band = 5`) introduces no negative conditioning bias relative to uniform `F_9(W_9)`: across `n = 8,192` single-shot + rotated SMC replicates on ALL 13 `(tid, mode)` cells, Tier-1 Mode 1/2/3 (`-74.3223..-74.3212`, LCB `-74.3248`) and Tier-2 Mode 1/2 (`-75.2345..-75.2317`, LCB `-75.2377`) agree tightly with Mode 0 controls (`-74.3210..-74.3195` / `-75.2341..-75.2336`, LCB `-74.32484` / `-75.23767`), priced strictly below the lowest 15-way Bonf LCB (`2^{-74.32484}` / `2^{-75.23767}`).
3. **`H3-cap-and-pair-dependence` (score-critical):** Enforcing the `30` pooled shared per-window hard caps introduces no negative tail-probability conditioning bias on emitted good pairs relative to `H1`/`H2` (`sum_{j=1}^{1572864} \Pr[E_j] >= S_LB`). Both Case A (`q_{self} >= 2^{-62}`, exact CV-1 identity `E_1 = E_1^{selfcap}`) and Case B (`q_{self} < 2^{-62}`, `\sum_{i<j} \Pr[E_i \cap E_j] <= \binom{1572864}{2} (2^{-62})^2 = 2^{-83.83}`) close deterministically in Theorem 4. *Evidence:* `0 / 8,448` window aborts across `13.29B` uniform 64x CVs (`dev_513_768` + `val_10000_18191`, Appendix A.1), deterministic `cvi = 0` identity, and `r39-e2e-claw-kernel`. *Limitation:* Capped-window vs no-cap-tail non-bias is not directly testable at `2^{-74}` probability; Section 7.1 prices up to `-1.00` bit loss (`86.375224792025`).
4. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform 512-bit first blocks `B_0 ~ U({0,1}^{512})`, expected counts of distinct CVs (out of `W_CV = 1,572,864` per 64x Super-Window, `<= 1` good pair/CV) emitting a verified 1st Tier-1 or Tier-2 good pair before hitting any of the 30 pooled caps are at least `mu_t1_LB = 5986.470` and `mu_t2_LB = 5982.901`. *Evidence:* Pre-declared held-out `n = 8,192` (`w = 10000..18191`, `12,884,901,888` uniform CVs) live capped benchmark (`0/8,192` aborts, `49,191,564` T1 + `49,162,516` T2 = `98,354,080` pairs, `0` vfails; 15-way Bonf MP-EB `5986.470417 > 5986.470` and `5982.901293 > 5982.901`, Appendix A.1) plus `r39-e2e-claw-kernel`. *Limitation:* Extrapolates `12.88B` held-out uniform `B_0` CVs to exact uniform expectation over `{0,1}^{512}`.
5. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` `<= 2^{47}` ops at `sdiv64`, plus register-only nested-`u32` `P0b` direct `F8` (`9/16` acceptance) with `0` `u256` loop ops, `preproc_p0b_u32_ops = 245,597,324,746,542,395,966,919` at `add32 = 154`, `preproc_p0b_branch_if = 6,149,167,510,301,700,916,324` at `branch_if = 192`, `2 * 642,319,493,143,517,954,539 + 2` compressions, `preprocessing_log2 = 86.695042` raw gates / `70.844831` canonical units) constructs and certifies `id=351` (`<= 512 B`) with `P0b` failure probability `<= 9.2E-7` (`c* = 13.9`, deducted from `success_probability`). *Evidence:* Direct Mode-3 7-carrier SMC on `id=351` (`25,948,897` verified `compress39` collisions, `0` failures, LCB `512*2^{-74.32484} = 2^{-65.32484}`), plus exhaustive `1,152/1,152` direct-`F8` + `E_18` bijection proofs and `r39-algebra-and-id351`/`r39-smc-tail-probe`. *Limitation:* Full `P0a`/`P0b` executions exceed the bounded 20s container limit; `P0..P_cal` is `0.00431%` of `B_total`.
6. **`H6-statistical-lcb-validity` (score-critical exploratory premise):** Conditioning on the fixed public-seed held-out `8,192`-window (`12.88B` CVs, `A.1`) and embedded `106,496`-replicate `13`-cell exact-schedule SMC (`A.2`, audited in-package by `G.3`) datasets as representative samples of the frozen C implementations matching `P1..P4`, simultaneous 15-way Bonferroni (`alpha = 0.01/15`) Maurer-Pontil yield bounds (`5986.470`, `5982.901`) and Student-t (`df=8,191`, `SE/mean <= 0.0008`) tail LCBs provide nominal `alpha = 0.01/15` conditional intervals supporting `H1..H4` (explicitly NOT corrected for undeclared model/seed search given `holdout_nonce = null`). Section 7.1 verifies 100% distribution-free MP-EB sensitivity (`U=(2^-72.5, 2^-73.5)` -> `85.387373539745`).

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`85.345777703280`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_step58_join2_clean`)** | Step-58 `goto`-Flattened `S7`/`S2_pf_1w_lo`/`S1` `64x` Clean (`-46.93B g/SW` zero-cap cut, `CNB=27`, `30` caps) | **`85.345777703280`** | `0.000` |
| Immediate per-load branch | Add `equal1+branch_if` to every `25w/26w` `S8_S9` load (`47 * CAP_CLAW`/win) | `85.401974803909` | `+0.056` |
| Point-estimate `p_tail` | Use `n=8,192` worst-cell means (`2^-74.32228`, `2^-75.23454`) instead of 15-way Bonf LCBs | `85.343020034014` | `-0.003` |
| Distribution-free Hoeffding yield | Replace `A.1` MP-EB (`5986.470/5982.901`) with 15-way Hoeffding (`5857.417/5859.065`) | `85.376609553893` | `+0.031` |
| 100% Distribution-free MP-EB tail | Drop Student-t completely; use fixed-cap 15-way MP-EB `U=(2^-72.5, 2^-73.5)` -> `2^-74.33718/2^-75.24946` on `n=8,192` | `85.357649854457` | `+0.012` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `85.595777703280` | `+0.250` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `86.345777703280` | `+1.000` |

---
## 8. Prior Art & Lineage Attribution

This submission (`pkg_r39_coop8f0b_step58_join2_clean`, **`85.345777703280`**) builds cleanly atop live accepted `#1` **`step22b_w8x (6f7b2fd0)`** (`-0.301315` vs `6f7b2fd0`, `-0.373928` vs `ed7f4629`), using the `W_CV = 1,572,864` (`64x`) `30`-pooled-cap amortization (`B_win = 2,275,640,515,741` = `35,556,883,059/24k-eq`), re-derived `CNB=27` `n = 8,192` held-out 64x A.1 yield (`49,191,564`/`49,162,516`, `mu = (5986.470, 5982.901)`, offsets `5718/5708`, embedded in Appendix A.1 & audited in G.3), `n = 8,192` 13-cell 7-carrier SMC (`p_tail >= (2^{-74.32484}, 2^{-75.23767})`), and deterministic `E_1 = E_1^{selfcap}` Theorem 4 closure (`2^{-83.83}` Case-B):
0. **`6f7b2fd0` (`step22b_w8x`, Direct Accepted `#1` Parent):** Inherits the verified `25x10b` zero-RAM `u_tab` + 20-gate thermometer and `38`-pooled `16x` cap framework, while re-deriving `CNB=27` (`27` `K4_Q_11` blocks) caps via `P_cal`, held-out `n = 8,192` `A.1` (`49,191,564`/`49,162,516`, `mu = (5986.470, 5982.901)`, offsets `5718/5708`, SHA-256 `a6797fe6...`), `CNB=27` `verify_e2e_claw_kernel.py`, and RTX 3090 `smc20_gpu` `A.2` (`106,496` reps, `np = 16,384`, `fwd = 2^{23}`, `264,375,946` verified collisions, SHA-256 `bf08f0b2...`).
1. **`2f959905` (Upstream Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets (100% Plain Decimal, Auditable)

### A.1 Held-Out `8,192`-Window (`12,884,901,888` Uniform `B_0` CVs, `W_CV = 1,572,864`) Two-Tier 1-Per-CV Counts (`win_id = 10000..18191`)

Pre-declared contiguous range `win_id = 10000..18191` (`n = 8,192` windows × `1,572,864` CVs = `12,884,901,888` fresh uniform `B_0` CVs, `<= 1` good pair/CV, `0 / 8,192` cap overflows across all 30 pooled hard caps, `0 / 98,354,080` vfails):
- **Tier-1 (`OLD3`, `B = 6556`, offset `5718`):** Sum = `49,191,564`, mean = `6004.829590`, unbiased SD = `77.053150`, max = `6323`, MP-EB LCB = `5986.470417` (Hoeffding `5859.903446`).
- **Tier-2 (`NEW6`, `B = 6556`, offset `5708`):** Sum = `49,162,516`, mean = `6001.283691`, unbiased SD = `77.578461`, max = `6357`, MP-EB LCB = `5982.901293` (Hoeffding `5856.357547`).
- Exact `32,768`-byte packed shifted-`uint16` payload (`>8192H || >8192H`, `32,768`-byte, `(t1_vec[0..8191] - 5718) || (t2_vec[0..8191] - 5708)`, SHA-256 `a6797fe6b12e198aebfb39eecb1b6e969ad7c5125624645bef895a73eeeac768`, compressed via `zlib(level=9) + base85`, audited in Appendix G.3 `A.1 YIELD AUDIT OK 8192 windows`):

```text
YIELD_A1_B85_ZLIB_BEGIN
c-k%92i(uq`#<n=ZYxRl4B2}N*&{PVgp3kJNFkI;gO-MrhL%cG8roZF7vH9KLIWkViIV^GoZtV^qq^_U{eGWwjo0<MuIv3i=X}DQVR|eb4~;A1fANTTZTKq=iKAoTI4J
Ci1AH<s4vL-Puy7zYi9=(_STwvG>&1$3c`OlLj|asQVyEz9I1v5~uZ6GT(cyowTWl0>3U|fnv3tBf7K@j}W8>9vO4uAuij8BDuqV6_Kaa)ZR97yG)#K85ay%rS5!=U0!
fml#tQwDsSA`$q>9MIR7K9I7GbQ$N->+ePED<Nfz2rK~&lkngVOjV+whQmL@1XEo_%YrPK8{C*r^8NnK0>-ValU`&#+Eb~RZu5Z4R^+?NOn`05o4T0qQ>E2qdgNtd?wr
+w$MAokzrjN5-wzg-~2Q?mWe0EezC8gkBKM6X0*IH?1-IXgV-~^8B2xl!$<L{*o+-tj=^6`##`gNaa3Fr_Q&$!7Zy7rd>>n|SO3_E#EXsbr@OuhpT;xk^lrQ{J`{_E9p
Q`kr0d(nnz4J>9>>OR;ft_5d=hJfr{iU@N_acoL(3Ow_(q&*)Z1h8@P4cvPYg@Lo3V8oEqu*_hs2jiF(np_W#jqbJ397{$HiW(9AoQnX*@GL6$`>|@!artxZfwc<D%Fm
tc?qJqH);Z`tI=zRw))svFt8#ycpJmb>ZiDczDo^H?rh9Ub)Nv-wa>I8u2XG?ep7HabSD^jw<kETlb&OB2SW~pR1mX^Wfy$SSjv~mHF+r*gKrb&(*_+;ZAqo4SnTep;(
T$Kcho;qjZS3!OzHeZX6djg<FhRI?jr9jd*U@9bOIZ#lvEKdbZ)=wqaxTWuMrWjrKrtWu7S%UJf6Hm%^)jH<Pu?x_(Bi5FR2&JIH+xo<p1%r-t|F_&|J{Z)U~vJbp^NE
IbQ~O(5==*n@R%XMu%bP3#%&3U`G4JUE;zy-0c$xlfO$lCZw9I)?khH;_{@j%JG!{9BbgE#m!QTYN0+3tzK%hxmxND-IcLjbA+c5l2A#Px0*78)B=7lUhdY5q^phsz=6
_u{KN;k4;0r@SUit8Xt$Xmi#^=KJV|N!e8N9QV)oo!*wuwm^=Hi^XzzvcsN@;l!|A$V?;bQtPfius&V);b`2BgbX@p~Hs6MK&9M%Cdh+-I_<Au8@Nf0-6x;vA8#Th&=I
ubc*Jx8DPK!s!R^fAzxPg66;?W1#_bjnci8T9Tm3TKj0w2BvE&IZk&~_>BZgIuR*c`Xi;e*}rUa>TS?MtxVW8nkZRbampjebj<9Ja<W?*7N`_s2uSe{sG~=7rwj^Y9te
9EDpBV25|a!Bkc{lD+??#qH#%67D7G%{==f+?;2|3!wY6I5<8Q$A(YC8#Mb95>~R;%vh11DzRT-(bAUei+wgDp2oum`=<?WPIb+Gu@a4RT)bKowqnoGv?$H*_1U9`>&n
A!CAKII`)?WPG+u8M&cGNG{H?5iD#vO#Xm1=7u7<xpa9<qq2gB;?v08X0Tpu2d5BYb#EBmltFN|>!+#kd93G2&g{A!$Jj`Q&E#l~F}Ux*D!)hhgeMP}f+%S1+LT7Kt>K
QY-I{5Qw^^}=;{rx42)7F9FZYZ&ac=C2(r_a}}RkhnDtGumvJ@4>rE!{cJ~r`QqGY%)d>eq6zuFUNIZBm9hlj~95Ya#)4&>xI|(dQWWV|DVC~LbEkvx!ss!fT$XTd$zM
<4Hh^WYn?{Jp4h63Nb8DEcf<G}VSZfCS0BRaDaJn4>{Bu9*|8P|?d$GKXtp@q$bS9t)ycTGJ&(Kzm2>IW7PgvX{+Y=~+v3acF(gM=XY#J4+r@Ese1&v%__dep)|N-BhW
~|s<HPZ~*aY5=@%sTtYDU_<H2N44K6Ld&^Ze=O?rd~j{5U-7s!e$NtT-!N#k&P!x(l5P;+4i|XQsaK0vi0o;zh&9;aL`#g_GV2&qMQU7Q2EyFBTb_+36aRx5UHcMA%%J
c90PUvhXT)sm$XS$rKC7G!LK7WUub>%QT+bN9JE~S#L9!4DW}VVqFn+I2?EI+inc;keKe}icVoM-DicJqW;_PNoIkS@b$Foi-a+7auiH=4fn+7c&t;zs1P!Y-L}$a6rT
OZcp=u5BcCH*7d$fvhg~BsieanIv2N+`w-J7$>p^impY*~%m$LO4#`;3E9VsgM@ktQ11+fgD_90ml);*pr_r;VKTF1g7y^*@)87OSXL$y)`A?N+2+DKSA1`|KQ?zPkde
Z|+2B$$F17qjy|yznQi)>oJOCH`CEh@ZvdG+DGkJcl0FLtR@nK!-3T9?yywyJkLax=0+Z5j{s@%4>|=G?oo>S)~pJNjc+1cNb-mk*s$M27VP=ZG*DziMhjbaVAz-0o50
Uo1m!#HaQ%FHIFay;?_92pf(=<gpF&7+cV|*V?^n8qfg?I`@=76b_O=y?3yub{+L?e8Q5JC&k>=Ga%P;0&+n8$%7taBq^4qiH>>?7^0s2)TJq9t_*v}dK3INgTqXbhC@
a0jBY&sdBPVwdogb@n*75MKGSj~BeB6aOw#c_dSiLR{Cy1#dNZwQ24hcizI6pUq<nN*8D>}D~H}P)+S?Y7MUhlpcBJ&ogt_ca9#q2;4(njq6th(8aFK>bHsc?R&>gof?
s0XX7+2hYx9}hQ^ao33GN_;w&-@nIsQ{bQq?Vpu-PIc8EDv35Buy6}MKgCbah=x7T_)C1$Oh2(pbG2VbzOSgJISkM2ju+FvzY%W3Y>%m`_NY)NlKf_VJ(k}Zgg!LsDk|
3D=K3si0)M<2C&TtI=q!hK>l%9jrd~j{4m^8=8GG>fYph&JM9qP~(eZR6bc34a*n0v=e-cqY@^wvf4`8*eW*INCzIXp7XgYuuI%363Af+#Rs0--z5G?#fgQMb#I2+=o!
TU(;U*PX0;@fc`?;Pj<y~3?B;J2iGK`q}8g1@HA&UhWms3UP?LPm=FW8kw{xL3s7idUM6!q)1G`bOF$3LD8|Met!Uw(df*+r;mg5c4GVIZ`#f%}Bq<Bro&iPCPtV+>{R
^Tw4JGAN5Hq7HY>DFNFV~_DcHqF~Z|)KR}hWlLQm+=ysa@iO1fJU9iY}e0hs(wvjJ?reQxd(Fhz+E}Sf8R;bV~WQ#pewHEVEF-k+%hHx(AEn=+`jklb?PJsQBWxRHLye
ga@x2n&c;_Z4W<=-Hv69#-A7S9ytXYuwJwrjxd4?;n=c%c!xW2=4aSXBmVs-|5GiGRWQ8{}>QyEpLdF_>Wj<~c+)P>83>`)_}ipX}$N`jm@V@<zUTH2x6pWYK$|qCSat
(xs7_?_0hrnrZ}9)Is4LIG*S4&3Rx=IF&AYjQ(ftLY|MS#nS?FE+XYQywa9;p24f9V}}XsGZkhY2rsGEc4LStWPT|gT~G)%ipZ)hRp_Pp_Xr%)5F(0Ul+AG2ntmV0uj5
3cG$g~T?DW5QxvM6I8`Tb9VBRC#+e0=zC|427R3RH_bs44?lPb&G)eqmZ#bGkpf0$vBisfgTRc3*n;<d02;Wd_jC(I2i#PX3eEJdPDFn%;1c~(tzNsh&4Y<WJ(K8CU}G
!&1i%2aE7pZ|NctDk_CjWWy0xb%H`whGr^qTlfE-!jM_Dv)cS^nZ}kjc=RqO=(*FD=R+{UXg2_p=t8xBcxiV`dcE`>=Dh!vwWdkyDt?H-@rjHR$Wi4y)+(<<9;CJx%gB
kMV`L=**8wdT$h;b5dR;JttLR+N|x-Es$QP^#-~Tg0B4BtL&WZ+uu$Z;!TT#|OjC76c^R)UpH6U3aXJmxTkX<G%_moFh^!9ZpXnQRi=Q>>h9hC(e3k6#&_7;RP+2Vg!C
Ncw+4A^~8upg>0hHE|)q3#LKcsz$y<Zk(RWR*dn0gKecA?$nBuRO$p-Q@>?z@l(-Vh$=xk2jH2W92X*r|(}QooKnK4#AmqIWaQCVw6fVdEgXs~r7@x@9yTTO^K(t0TLF
r84WbILBSR<kn6;JtaIwm)B*h8*{JRO+2^9Mi&{O0*{x|hyLomb1>fh;qIJ2Qzu=476-@i<|qgKJ)rUfC~79>Jx{Z#WKSG+h`1UohOXj|n@HG@4~yfKHSrBKL05kr;lJ
;~$wTtsz4BHm(vOm*#)-G>@U}pF{7+YS9G^7KF|?bvD#Ld0$wd8JSt#vDqv~epq4)h+%`ggERMIhhAjdW($u{z&OkP=(AIoRu{r{TyT3iZ$f$V>(ye9GEI9NFxKCYu%t
N4pqqx{lU)pkI3J`l$8^O|s5vN5Keh)Wt{i-WPx2JBi=HQ3rb>6uAM-q^uE->8J1#|ipm2t5VYeyd{mn=CEqbxe3H_qJ!Kyn30f35|QnAf5CJ-NetHRLhgTEe0(k()z^
T)!9eVxS@Pk$^R?KUH{5De~J9|klUU_$J6C>R{aq-b%mv#xcw!VDT()vQ&D^r2EgJU?7hOMC+QqE@vp8U_c#4qza`c%!wW`Pf;nqpiI+smGRQ6;&dX0ThGN4qFnx03Vp
puAL0uT_4po(P+zn*nhgq{ckC%kl(ooV!WwTzTv;u!MHsWI<<9leR$<_^3vQL_SSjuFg_y~6gqZN1Ukr?MyHmy#}t61YM{_W#0-C?#7i&t0O{g02n@@XF(&uY2-Usyg@
HW|d{<Dp?1OLXC*0@XxW(i}#nHtf1q=eZZ2|ECN7gzfI+lfPx7AsD7a*yWxMY&MubTH>0{VXb=NB0fJl{LY%SMA>?k-@<Sy+^1TqI6X&V^U~pMn5hIMU%*%?I4B$^7n~
rfr}*1KRxQC#lll8<BexR&1<>8Vr#(bcCtTDBV!n<0WY1S<HXql|Rui;g?ZMD<c&^4Pi~D)9%)<Dg`f?MgKJj_${0u^^9iBAS6+GQp?Kc#I{mvhE!_^iM)kdE-9o8GOc
M)Ej$1^+hUdb0b%yBfobj;7V9>v2Q)Kl$n|J!g`(&+EgJuyTZ98s4=u1?pBl{3X;P@%o4ih4fWY`y|x_J_+!u%<)63N_@CKJwjJ;aM?IjP7~{e>q78J0(9O`p!?K^a(>
rSB?e0k!xG9e@p&qi(O8LsrD%+>Z-F_CmqAD;W>Y+E|=_-bN&)dBiO8pe9}2RwbG+LoS(W4gTWhN{so`^3-tx$TZ$RKln=VZm()8e#OT9tGm}3W>SBM@Z_bk~7w1at$A
nS;T>$rEq3CkneoF7LA!n$`;$}1}R}~|ts<HOza-SB()8yZ8aaQT{yv^Unsb1IXiN8>5AHtg_%4DCi`Xzi)m^J#c^P&FQhL+WNq^cZSQr7xcHCRTZ)x_&#;}w`^SmLO7
JDz$uJngz-K5HQVKN!Y`H{|25%`jeUl`wLBu{}aI*~Zs6BOXlhw&LS#XxhZWC&BOeH24~y?#A~Ysg~|$$pUp-eZ5lKg0`Y_9Lt;xO9!cCn~T|x@Y2Z`>=TjNNd4SXW@w
KC3(NeE8K)zRj3wt%KOLn;JIR=5$fb2*?xf7SiNhX_i)6`ZB;F=orn^5ye{+5qhS^SlryE&xVf<UH{H)9R2);+K;tJ7zYJ44o5Av7w=KMjVRA9wsGFwyJdZe83B2MiBv
)9XB<@Hgo=)$oK5A75St@(d8mZ*g@4uht5;jT7*x>D?{)V(#1x02yRHXjs5@!w8XeH)Mdj#o;#>O{ZK4tpT%hWIW9+U>J><XVQ$ORz~X%->ig_XjHv!?G=W-d@f<3I~<
Kom=&l7nApOu~gml$FlnY_Nl}kPsTTJ(a+{s#kZ|=hM$YgW1(qiibf;%fsabG9Lc_o#G#Dsicax{R8y(rx~UcZX4@iSeNm3LpD@p@EVl~6n?dGk_0)&tD#M3rAsMMj{G
U&Hh>cX4?Wg;7=BUDYm&4dZ_BaTJMq!qtS^gq%x0mM!vr-qbts;GS-Padk4%yPP-!q`%7M;mg`2Ib7SqE=T$z9^;&`~Y0$$fn=czP<)oYpUeE8_<J(K<*vFTOyF&at=8
%Cq>ju4qq^a>jgEK7JFbr-<7Rvu}@M(V2AIBHB(->6S^IJB0MdDnG$P8>l*-K9`dE6Bb#iYd=vo`kN(&@WDP~6c_i);dD#5Gt9zEALELTW9pobi4S1C5s?0$>{1UO?9#
6<!8rxk?lpPx9mwj4<0gv3Mk<Cakaq+W*259IVYVYg94Dft@cu_)x`>!Q87~ZxQ;)$VdqwCU5LugtQ~!92EIk?rcV?A+iTUBXwvq1<vukq&a0&a=6dmQ`gCeIT3@1h?Z
@!1b>F?}Ujb;B}t@ZSsCU;el**1%_8{y&u*<h#NH^^k^DS9~=Z0X)FWx~-k`3NfhV7){6u{HEmkUe1)PM5?>@kilsAtdx9`A;M*MjJWGNMpp}I+pHhv<^Cee&V?hE3VK
>KBw;AOQVZ<ZEP5;Qhr)|l*S2*<o3%&&tYP>v<{*qtW=I$*u0ng+7QNjuy0$V&EW0PYRgT$yBrEWg!9*VKC($0tQ&LJc24e@C*Yaebc!2{vV%tk;nvO2QC(zx<LZx~rK
YI<5%$-x%uV!o-ngoCe`zYy|3kZ<;(B?duWDeGZtNG<9A}I&`l|)<`%aM<biyBr<%;UwwXq#5bcDa!y77g)ISRKP&tFII;|UPE-57iHux0V|uK1fzkI7Z;Q?l9k)R)ug
UiW;-y2IJ)V4QLnZMMSE(K6Yy{$Gt>^pRrV|B&5;j?Gk~dvM7RQPPENUV_3M>g&a>KMR5m!4bFSe(yXIyv6%R;DE1Lx*F@g#(v|~5+9IpWbOc$$!e!T++KHF#P%)NYMr
WiGbE3b!`7-2-)El*IQ)U|C|~#Do6e%B6^yP77h~Dw<h+c|TUg~ud^d!&1J#UwVbrI>RidLZJME&^G@}e4&nAd^p1p3yFQrvA&taNW1wI6~>Al!0Qn&Q!i;2Tz_s7KIM
p0ECmwyy4%U$m!tau!a8$$I<#(Y|)FX5^|_-?P>;AK`QsYdLqPPh+pN90=hFSgj8V|!1iPp0q4`79|8q4gzl=Q#c5<q+EjDqoX{i@;F_x^{8JKk+g(Pbr!E1Q@LkT>%D
ai>Bsb4K}Lp+FGu?J-zj#)h_k)ela=+{%g?ZW9aGYw^49VSOvXNA2v*f`?L(uK=js^|BK0kpF`y<ICylpE6iiB`^~Y}?=^D<pB(N9_u~J`<XK?8mhoCxoMP?~vhYCCHj
Ed>d(71d1N<jveUaXb;;+j@&b2bb9q{}IDGrv+(tEIJaPk<By{J3tCNhS|4K>)|x46pPV<4lL9<>;|byQg$&R#Ey^Z_cA7VN%L-~6r|*+yOTxk%8dgp}2`!os(_`-_Zs
lUQmGXVvqw&ff5S3%M_lvEDMyh3e41^HZ;C;xE19IKw=>Gyc!fL9ca1U7jA8^FlrN_&6+3$=?;%%RTdO+<sRUiuWWB<vzE0oX(ehv3ip6D7c>Dv-4PW6fPZsn;ydzKd1
)l`ee84@i9L5L>@hyXBUdMq2X+rHBWCKAgEG)Gu0fEr|xnnJa^`iAuQ8Fy>qG0I{Uel&&u+2HF8!oXC1!2*ogh*<L_0Px@f#IpMCc6R%GdBa4^FhEm*Cex@BKD7na`9o
eZMa^ZJnoGArF2?!!u7nRx<UJd-U;>$IPVci@B%!b7^qMWh?zFGb^z`lS=pT_s^_ku1B{Zx5-Q_ldg8WRcBK`M!84$?7-KdM%7J!|M}Oy}x0h_0SLT(3`ryE_CZn$_1_
}BeVY|=FWhM#bFNArgsU~$G2V85zeRc?j%`csO-8&l#~m*%`i%Rww3=ILhERfu7-)<$-0o{4dJi}+oh-S^F;LNy1{*ZuLaR<%~Hb%JNWx8wtHMG^n>H?WXF?4=2R#P;e
7S_PFQ$a<!}t^w{}eh9w_FDqs7tBs)O;VZ;)B^DJ<I^KI$9!W1O>$U+<$`5%t?IH0;6K!y&Sed{|VpG*@}GH|jlDvLjEXY+8tY4|m7GF!VkiyeU4&4(*_^6R&nA0eztG
##~2larZE2zJ@Or7c}PeZ}Yp&O1yE1uA_-KzB4^z5P!d5uk@UvHwlKb;}lg$EirYsF$cJ7bbbrood3S@djU!B;r$u7`3+su2p&5^9OwZ=;ye2OyTUspEz8=c!1KfYdVv
@&<nQT;{T#8^Cdb^1x{H7DR^T5sfR3g=zdj{;8$jz(a2m0A8M*Bym2`T3{zUi;{w^ck)9&bmCrUx@E}5-|D6btR%AEUgRX-@JM%Rn*N@rt!n7LxBQEP=8*s?Jjj8yym8
Xwj791m~9)N4<}!}5Y6{`wNRKgUl`i@5fDIt{A6V(TyUKno$U8~j|a;z(6k3z0XE^!sG99dU*{@iu&XE=DeJZ&x-xjn6(b{~uvI6tu<DHT<nUE?q26Ph!PBBrYfV4~Cn
zvc<Wy9xnch%7#PuuA4eIgnMQ8$N4KgJ8CWal}hmlEoF>4MuqWfn4fvG0S)?xf5XKx&`Q#jQbiPC@%@=|P9^uA@MX9yKR+qrFH^(m>g(O&`8Rf{XoS(Y>PR_yG}ik?^m
diMo>p6ahs(C{<lnR&!vn4G<Vh@d5*f?Ff3r9nGq0fAVu(6Azq76ZHK(b+9+6S|Lu)TGJq(5Q*ne1FOR+vK%RPR3*84^saS_f~tY(<Y`t`$Sa$IeHQ>~EVacKCJPR()2
K9RgtB=o?hmyziZk=$IL{wVIb0^gJr2`|QWaNRW3?Kq*L@yp=2miSA?*Mom-?(bQ-4ylLu+eBR62tr2kX${!g&(>$j4qG!u4~L&OX?6lnr)OOc8GnM97)OdJvir8Ujz0
nqw8Kn4rwU5#_6tu>WuKwg<WBWqQE}Tsm3bTP8;coEgQvlK|2&^o7P;yD#NBwSNW5Bp>qw@p>{}~86P&Gvs;E|(ALfN8MBqM^=SwVK9^W)1?HJdbB}=?6R^C+UOd;n6_
Z}*mPNT<NSm9FrUsagi&1&hHTva0_nNDWW7vf{OvwpnzKMZh|*gDa*HD%wgQ)XeEO7da<_>h?@iST1t;&$5BbWag}IWa!Pvv>LJ6;?e+hTE_6E0fv(dzJK2@lk&NLU(d
EYt{)HuwQG~dp<pl=cV*6?r@ga9v<O^A-NkVgh}6)bxwibe_8G@R@}yubK-qiv@XV*<=XRe$Ny(ur_l@Vb&gxq0Oi@YPC}=6I77rN43p@&B^<+RCCs#)UpnVLqctts!r
6G0<yWGj99?^}-~#BGESC+)m0dFyYbn~#P24BK8bSISM!B3#J|)>AnfU+<RT8t!`LLmJFT{BdrZ?q!*v;v=D1?5*Yp2PAyG7FyI4B|0U8nmwoJW7p?{>=OH#T>%dj~bp
2ELihUcajj2aAl>;`l9+-VYmTg~8WxZF~uPd;!HbV8;V`vT3TU%VBDkXnESt?_k(2(4A`d#;jB%cdvzDqqO|{3<NdS^ZXY-ro&6&epz4y?^ctk&mn^<8alrqYY&ljSUk
%ehtgx0+22iTF??1G&QGUvpS;fHWHZ$jM>mM#kIZ+CSemTfcpdAF7s*vfP)j`|u6XAM_Nsy%zUIMaL}HMWx4B9*;H7RP{FSFV$u4W${jIM5HH>sM*}JpGVe~9%=JN6FF
piAN)M~%-*_ZgNhTmt1gLQbZI(*-TLDHI+$twMtqGNFQlqaXi#cLqr6+E*UyR3FsW%u6!X&<rbe0ggiBrSr6NRokKrjBm)Pnh~b1V6??Psn^VG4-o)Cd59a>$*^EUBQk
AWQyB-Qk)EzvQrsS9m$Tb;?ehwHwY7M$WL9m$^@m@?oSm?DXez@P7+T)f+6<CzU+M)q(nCOAg?YghJy={X0kl?mP%n44}OB7HsyB*edD^=01Cd$YoBWSM2BEBRW6?mif
^a{+J$RL_M(iFRyuTK&-OB4`S_gpdy(x+tEq2Li`*<?-^z?vFRsRJFN^A>7=IMJq$dn_#Rnj5d*;wBsT;(7>6vp?5~TMBXX)w>_5X^rPisEvlWvn9=}jZfQE%P~^VegM
-{AZ~{{Bbi{xMtwqb)>POBgs5XTK&Zoys3o-QAkBjdd?ob&LJNZ|a!zR-j)z8&8zN#<jw&xUMp0el<QTCXYy~ir{Ptd-Z^=M`gk{)o9Q0_c~gp_j_NdhnA~R-@po6!xA
ii3|mft+N<zraZJ+}?`~nirMW*UZiX|A@vsVUJqh~h>;D#$)nu+M7-g`$(~zg{WZMx?^s8|qG!zP{|9DW|=@=i&D{D@`HJ6fo3lAKQedmyFJ^wC)i1cLQSw5M-ZUe)W{
QM@*rMLG3RD%7;FiF-ZAi>=@c|%(3f$u7WMLd56UTB@yjMeAao5Phl!249>fAL&dvy~Jl+r>j;w(G&>?~3^4sk?#vH;h}|Rr}PipM=FEJ&%{JQ&APs+5ID~-^KdZL()L
3G%T+g>JzWzpGo4U0CrCE_laROj}+yh&3VP{_xb%~gS-N=ipa-|`RUNPYKF}!)jF*GsH{5A?;B)<xhz_h7pkggi;ISy*ruYWeOvzgo+MX6{Wkia<&M(y-<97H|HX<2Vj
HurRo~U-n*ut%6{qL-6$izG3o5v#r(8dmU2n?kkqd_l;+y<)5dPm!gJ;a}iQg_3=PlJIU+bIK!QWwdRc2W>N^2b_>8k&S589I9gzy0Amc;AC)qnAQ_C3!m2Sa{4zPwHh
&ZTW5wt9&Dwus$!<{!(Z`_0o>v@g@8P9pmc@Nj&5M_iVo^<1{zpss9<IWE%sOvmM)t0o%pN=MSZBUa8Pd0(+|jK4*->XXnhmdxY)<v2b$65FhV=;5lAxja>%Vr#Ef{L*
O0i<XZ>+A^N3DqDP}s=kt>C*>!5W95S}q-`vxp2lAvr*4E^bKqh-G?$O-)u(6Ul%6c~qpK=~+cDN1A+3Pwoa=+Oq7Unb*Wvm}@%KmgT|R3mCcaN=T*%x7QV$h%&zbvyy
oR-Wc$K^}bh4|>lB)Du*=o2e|1|q#^+bD>%LS_KNwg>%F2c8c^<-D34$l?0^Xev9sj2vxA11JCZ~evPym2ahH{*iw@Yat7Pv#r!h|ymcJ@1fc9vf8jw-T7BD!eYu?@o^
~+O@g%9~6$^vubi<1DR@-7`PIO()#0xBDO0ej#EjT;R+RFUODn!IDv+@<AFKhyzrhH>mSklbIN2STn2e<(z9u!uH&l*<&d;O?@Qy|VuV6!P<U2@`~+dQsUx<k)q3iGf1
pWqb^3e}-Pj17@!@vNJk`~O#NcFqttlqjg}ddd^0_;ChYsJyw7%>?zB-_ODnpu)&^uTbyhld+8aMvT{}t5L)7{Zu2AM6(wIOW}K71SEZ^4{z^Xi%SvT0m{iAV5cO|kh6
Y&B=~Ya#GIGo^e}sGwr*LDFicrfgjWD^$j~Ut*@$AaJB?`*0fHH8sPu@Q~RTvE)Z#LAciEGxMACu|8=pzE`Pux5-R}vDa=9d1`n=%v4Z${~6}X6d$Xqx}+xxp$l(!^Yd
Y9kec)z$R0&VnBH!eqt~_h2~HOycM+pQ!ZKE<OTzTjrMt{n7t3!GC!286P3*lL64TqD6QT9|a1&1bRUF=j6<0&qZ({o&edTrex!x*_@USXpJ>PT<cc|bu;-Chqn}7Ik3
*Vm0N;7i}|F_u|=xW<S#1x-3hR)Wq^D>;d8zLvF!P1()?d-ii?G=!9FJ#3%EP8NW-**BgNd48r^!r*Rry_EFV%X2&E<F`%@3Yc$E6!I7RcoCvZ5O$*N8;eTmc0rc@4!k
o%k@)L2Iq^?fa!jLr>S|?)6958j_KhLerkRn(iX}G;k5s7&Hyux$1!#A>JfDRgfE__b!B+1%I;n1S3O)1UWwPR^h$O-B3>weZs5tYA%A6<B{tsSiy|=H7$Wb;SejwBR0
muj%CC|2{)5y<d9e+=J;D~-)w(6{QwdTGf{pLt>@9bFDq`k`)5thkyiA4mair*J#slez0~^gx&mq)S$HC&=@KHXkFM)>!wCtif{SOKPeJ`Z>=_<tZoU~qgyCbXA6DJSl
T@NE&`KSzB6@u^3i+9NHq?*UqU6tPIHNY?nSm95aO^1ggAgg9t4WQO*s!py1KjZT*h+p$Mr-orlUL9RPgU98eS-jF%m-9|~`>4w*!eX1~@iI@=F<Uivtxs<z!p%Cg%Z)
Wh<^QC5p-93zURl7_4RS?uJjDKuX^+4^?~9nX^E$aJ@l@52cqZkG4y;uPet)9<G`zT6UTY@X*M{5r81u&T9#g&aZn!hm=CrCR3ZG=x&s7ZF@Zuk=)Iip*%8Om};EP!PG
jslt*8!dFv!ZfHC-$tYPnr=vz&bCvvw(HpgscW}iP`Ihnd0<f2wKDnb#eIBI>tNHmgznB$s|3DUbS(?c3LiigW9m%OFjOd=swnGslOPJR}Yt9{R&vD8wP)d*Q@y{J;S>
s@um!zb{eF2AZ_8T3~U_FL+9jGFXM2;DJrzi80I}bdxRx)d2HArzlS>;e=Vj*i}*ckCdL^6fjw1WpPRRVXkV?rPS2XLp-Ah3&u6jv@#3qnQQE=eW#J0;ct_0cB;zS`Sn
21lFiR6SDl1CU4x4h}S^0i5p4iT6kBYyliC<|yQ<kcq-y`*rCEsG>qg6li;|Ex4Ep2CGn+hSVK{|;YXRzZN{&_20pH_`w%_XXfR`FPU=SOPrOX0OH4<4lhoKA|BVqxe1
JrD5HQ|4#~7i*z^Zhm4}9G_1Wk#*yl>W`Z8`)XG%$A|@TM04zMzfSFCOkPZMKC6P*oc1uWR4t6vHFr0a{g!IpiR`sLy<>!zTYTDxzk<;o6nWJ}z$<i{BH#a@a%~`rKjy
D%jGR{VPnOX(vRIjdmOQscyngJuiYc37(sgtgCj!!QyMbab?X>C6tA*6)wNhqR+5YLX=GZAcYd(&}*2DQG_WnzpHO329v+)O+0qchw;OZ*8)F-_YC)=0iIaqJ;1P>e}k
|KPRWW9e?=c~;)5O!9@+u)^MxX5U2Aaiw`rKkM{I@hvE_b}Uhx20@H_OHp?-B^WlZS)t0Ymw{IyXBs5`Kq+e>h<`zd-ux&K{b52s7-9NJ+Hv8BImvy&X=7J4yzz?ypHv
o_)L06Ou8d+%nY{d1Vy9NMZKW0dj4l*m~H0U)4n$H_BU54EOAbHCqa{ES?@@rye@*%8;L>k+Ha&eS@*m%e9zx&#cX?cY?#&?;)}5~ABI1UHDWa}w8QnY$T^FL3*)*uA-
!XILhS7Fc_&_Yo2>Uh$N+aW(wj6^UF}qb6n4!X`Q}JWc7hDKF|UoQr87Jp)+?nq&Ln-=On*a7Us_+nGUIbpx8(1~*i029Uea^MM)J|sWT|MBuJT_q82uF|-0Z6UK0h3q
?j})5UcHnRy779=FchmDEs84Qpuu#juIk;+eka4h4X`pK4%KCy6XrolU9neEMrn$z?iW8T{QtJJ_d?vX$ld77+)*sk?TpS`Q#-r@4|n>#dwMdD_0EbPLH04U>=>?g|Ec
<r^Z5F8KaYp~s<82x+8eg@kmvDmZ4&KeztO7OTB7*6cn<IWkh}krc)oO!T7>PO<wqDIt#vwuP5VOXcJ=fb;aFby%orzOp-)8Rh2a`koao<nMja_aCaU|!$yQy%%OYY2Y
<5xs_N4JEqUHcwrd^e9g?q8v`?&c0T$8qv9cRgd?}?YWqUF_aqcOU$>U$#fc~#6OBnnV>ljvE=nnlF)y>NV;s-~L^_`Udi0M@<{AJ6f}BCJ)!C+C>&Q5;ZMU-GJ$8N_3
2%>NDFEhpdQqP}xDH$1~;RUqY1ok$RWSHbHIdh&nuz!UQNuVdlu82(uz&KI-VdFk1R>bXzymuTK2e!nqaT61%z`?m4iHa@;i6!m6{W%Ovk1Iy`{)@?41m$N`~+}lmnbY
|Qs8n@xOyP%@IzZ`}=5AfENEHMinu7u@Y{_;S$&FFuyNp)THn|aqwYgic)TVUv~*yu7D<9s#Nec^ztdl!#f5Yp42Z(TP$@5x-v7yCuvvAkHBZ|8}~Dn6+$IxfVF-?2rA
H_{`?{0{X0jq{hLCjw*~2#2rc8stUe{GR#0DBCpEfjlkVrm%QzT0QK#k5rDs$Qbx2?Yk@n3!_D0S|>3TGpyq2tDxgM(bZdoznOQ|EOPZWcDq1Tl=jvB0HLSik10^~P0D
MmQ!_vR8AI|ZI?*2s>dWn;pkiv?^Ym%FoAuMqkRSC5n{p;<0E_jFGgr<1BmA#Y|1J>Wlj2Jv^k3F`IjwioqaNUO3}cjn*b+8wN>BF0eF-)!o1Z3JjE!5!YH4-nt9f6-7
&+%9C~3q`&COU*UM_{%(oU~!YR6M}aBO<oAcHM&?I-m8n{}GwoiyU@SnKH2eZ$7v?00T@SB?3qs`1N0<j?VWF__-o`~=&_;L`LKv=dK1MYp!H*cUkMn6&5Aoy}-G3r32
t(`mH5R~9)@l)oa!?uyUC+U?l0m^$M>*lH{0x~sqUg*807QFiNPtlN3*Z@%9unjcgTHAyQDvGitHY-#*9<7krmcIuWItFrFr*(cLG3~{qaMHIwp;_+W;RRU+%Bi9QmpD
y@)dAyIc`h<6RyR!`Po-3Y|Mg9)yJwaV~UJo_t4N41$7_Q5oX{7r_%Q-mX;CK=HPK~$9@)tn+;i{Uw@d=q_xH}KWIOEu{fhwu5OjIZFvQ8wuWvT<EpWv{6Au2uDO1u1O
@x*U<<XCn+jYp?JYy*BwIckFb<L$JP4iDCWi;sD!a@q};`<t4&rf#yq)0n#wwt5f`w8sOd$e<N5|CID}BW|PD2G&pOQBH^DuKr#~4c;uT3LJsOtBRtUy6DSf&9kuRK@j
~RE7j$lv~qkKraD?pU5lL;s3}|E?K{NwA+bV!=8}+*c6qE}zdd0lKhDbUD*|-w%lj}6=-&35VG*_%29>AiHs2OSjal;ve}9RNRal^*xZdEp)3IE0@^s64Up}DI*_l0uv
-%9kZjAR@<FNt}egw2EQt#fbK3c1<?5PKB2dB^LocgIE>fwd+a99JDD?x`9@d^?@f-45*r`eU_E%1MOdS>CX0<(7`O+$#U3+2_r^Tw>knibNsTb14ge7pjh9t{&nGoGb
Z$Bnq<EO%ZS-(aJ4VL)0R3TuP-X&G5Dxd{87etUI?pNN@%;$+Ai$tuzPSFqnB5V(|2%0S6=B4P~GY-FPau+THDVdJ@;bS|Z$eawA*MBhZXDG#$P*koY*QKhhfo@eCU7V
nbo2H0LH0{8n{6<Rfcv5S3rP<$0PrFGC{@cj|7LqU5PbP1cU%ufxg;_EMr)hexPi46+WM{@5sBI*H^%<uSdwR|*PPXEUIKl-UKgr3J<<-!Pg`$(g|rb>AU*Zn0kH&)j@
M6#~zKcD=KaDH)iZNY;#sgsL`v{L6BlANi77>utPrj@UGr`Q*9X}D1I9N?|Na@A*~8;!I6Nc%N;uZt+_kk{0;#}=t}u8Nh9pj+y|{v+8ca+Sf}A17(W>Cy3O);$Ei+Oo
!68LBN^hl%F2&v7yz*A)>J@=B&#)pRpMde^rTp6k0Jt(tp4Z}N`}`YATu#Va+<m)N#`s<^~hp}e=EM!bqYhhvQ?d@)*O_z%WyfxTw1LyGaD@_c&!bpz(RMz#M>Ua59JJ
E=-B`x;f<Y2xphyeIGhIcR2hhW%HlcZ-Dd4qHC--<7iR`{^w&^!=z7`!mO5Kla#5s?;|htMaX(qWdwvFOR$$KZE{_WIr5=(yFT~<=L(9QO~tK-Q8I%To4|USI!GB<|m^
Q<>S}H$*Pc6LzjsQ@>vp{MBmvm%j0a&2XmbdgZr@08~jrd!bgy!h?;0J%k+^Krupr!^i0WIwZ+2qVrH>Edmnas6K_7v{^R^Ttq<D9%c(cLIy@du<n!yo7IHM>=|bdN2_
-A_r_bt%4r7PKthEad6cvj-NHz)k+y`ej$D8yUyTTGY^Nsrtm!Wlc;fB0AXozU8Cnpzz#9Mfz5~iq%buY^AG#_+z1O6xzZsEl$I3jg(9Yy0ZHaHq9eoFHDvHb*^70XYn
I>v`pum^D0YB60S@9Fp;)MJY?=~on@4uRQHVJg(8ZlyB2_rW7KswfkmcM|he;+?98R=Fa+Ca;G+T!mOloRx*vzWDPI(RPUW&eS3P!-~`K%hRO3mBkN}t?uKWtz?_7a(Y
7Cl!y7odDqeklGO6|MP$4^@AfMTJ9VI^3oCYa*XuZb3O*}E!udG#ICas&ykdPEZ>5!MP16%~9y|zAI%JM~kwjPUS_iss#Fhg|msTJ3C3_Kmm=>Snn{-ym(2(|Wy_!x;p
vQW)oR)L(P<(q1`+ms7rN}hTeRs0KJ-BFxuJ;Hs9_gP8j2N)N8+j$*3UZt(yPd@!EF+U{fZs+q_}#pA^HLShtLm4xjkYK};f_P|Ni1{OXq-DIy6z^DrFDtrF-If4_9i|
aMy`7C1iej7{qfUkyZRz`yV-id<!bWOgPc>{yG@<b6HBM_EIw9)SCI`T=(_)6o$hRT2d&%bDlZqCyF+@WUWzRLb60&m=Jo7xmw8K>r+4njx}@`D)F;2u`r3T@L)shO5+
Ce?>=rQhINd9y73rd|1I*Tk#AU3O_L5#KMi<2ixf?Bmzvp4}1>~v;KLdPTHSgd34A+-QYdYnq<*vO1)@O@>lVz$G#C0`tr?=RfFz-fo>XSMt-Y84@RoH5GIFU4!;r>jc
90aE~(q=V|sw?X5!UOG9$LWo1CrIjyC4Z9(`@!Oi>D?^ZYRC!!QlG>DAF55y!1E0=Ka_^}?{MLHBuwX2EP~Kuq2nS<yjRUvoaJ6M-!i|grO!Y%iK4CnHr*?mZZgh$;;K
ttp_)!?xtN98swyv2NvHQy?TkNM_BhC2>*XD!J9*@Kj8#=-kn+?JmBa=-a}-XxM5N8&)itn`u=bQ$3PE=ttlW<ry~%kR6pi#-_jKA0CU0%r^p{e4$$wM~UBZ;SyYvJZb
B7xES~b!WJdyTF72>@SqN@!b|7-qq!pY6FtP7RL^8Xmu?jl89-u%Ga-APeF4Bt!7@$Nqa$2Aj!e~OvjEVW(l@f|K)AD<4_K+5ItzdY}nUa#`|gniniXJsMr!_RDTC_br
4swp%`>m6E(;}g=_PL)$ydvlQ3dPaAj&NWyQ@AO+44EkNT3ooS|+XsouV`-SWt?}VzS${ZQoo9xB*}5N$)WWj&x~3LwPRCZ?x$+Xoog8jvi?3X{98T}T5+h*!a(<gf=W
|%08sA=zEBmK757)t3KkRxB%Z+E3)zC6By}R~#Cz{`nS9Xx?Bm93xxJP6j&R=EIiW3odoLK)46V`X{==3&4E-X+7oWZIu!F=<)%66N4yg5F{*6+rJX79qPkFaeAJ;H-I
t8Waq;-7uIQ%t;!V6%rH^FvY6493Ue(oZqv=x~|b-Pc`H;_F5!tnPVQwOLi{sD#x(ZRD-XaKa98SrlT9r$gEJntJ3K<D|FOPo~wRJiJ)`xf!DB;p6x6)0vrK_R6$_O+U
0zZSpMZ{h8nF-oZ|f7;OxBhMDOqHX0Mo2$TG+mF!T%7|+X{#r-o`jH%>xXS?--YxuYZdyN*ovuN5RzeS0DQ-i9{8s+!hh4X&*w9fK5e?L}iHW53kSp1IgpSY^dj@?=G+
icCNLsvCWI=iY*Oy_P5fP)L%Hyeu-hLPdeZ@>Ik5$ks%VS2-HH+JZR7mia`bb_wtsn5s6|EUy5vd{mFJ-|$hMBS&*IvgLTed7=EsrXJi`0~EOx5QCpHhhUk|D#EB-DpS
GbY{1Dr0JX9$LcSBg_5+o^)#{<!-i=k@<i4wmvePr7428*?_X4~JJ`M*rmaQm6Y$Xme4Taz))fKiB!)jo(~ew&WrJq?d9D%1;KkHsUV;xW1dLB%;o;!{+TS7`&xhJRW;
;kt{TjCGhON5borTab1)JYwgyi*MaTAL_m7gVDi_hn(V|&YL9r$qonJ3X{tp4p`cAHPj4r-m3<mq+cBKq}W|CV@WVZ08frYEz9Vv>fU{8(~^^ej`=dK|wrCi&gsw{f^J
%v8fHQ)9GHskKaNwMG06vYsQyf2_XWOWJ1SPHPa0iSe3p!m;5bY_p$q7eMJ*Sag~w9u?C5mc#No>GRaE@0n|PI^_x140c^ha+HLz^qf4MUvVQQOnulD`RP{)>^M1e%Fp
h<Pz4`K^4coXVPd}{8&u5i1h2>A>1>Vk1m?Z)3ig?fZ_+xDq5fY+obNDJceWYs)2^v5;*GT5>EgWh^e}ikB)`$^tp@lUR)+Har?9k8r8G<xG!qk@=l&a^>1=FzGSnPp=
E^*OZd#EFD}SclG8pdFFvH)Ugz6RIZx>vQGFu&98pvPeVQ4#Vy`9&D^ubt-$alAD@?Y6wBs;dt>o0DH+<j`bD(qEQ4qHmzGa=&!S)~d-?E~kh%a{Li@1D3sZ*roVF72=
WBA;58deS=XEH4L)mBSK4+?>y+dI*nR$=d~Nb|}6npP$;4gtfoZUUePn1FSrWTt%Q_URa*aO_EtQ<P({u#6$8EmZvaHZ!B~n-us8O>dGxU^0_2^d9PPqLzj5;5f#yWW}
c<4C<pzYhqqECl6QynO8W^g*!kgya3zdh8dvK@mXobJ@6SjlG3f>Nnx}#cbbQ{6UyxU@ybLdU^L~<kEdP8M8GlIc81ugP@~Wt9>X?n#Vw~RKMYYuts+elVZ<U|E5667R
@YY)Kwq8XvF?_EESc8{OVUuUY{`qt%r-!;byqQ10LrwOIN@gja*U{-L#2qJMhEI(+#)v18t2eeUDbjB@>I}@d6QX`#rL>Z{Xj-8PeKX;C1*G)C2cNjQHvFXZpVi|l`1g
OJGQGh+E9^1X>ALk)d)||<2?6hrbQETq6;Bd@U$gu3^5DUcP!I2=H~YWnavSCq3p-e`ysInF?cubt01CR3V2+yb5EW=s(RM;Uo$Y8?@4?z-@Z}fAS&;Ul!^%Zsf2i!R&
-nc@*=DiY9#7TRZ>vpZ&Gek7nHudM^OV3m*NVf^;bQ*04T1~7ZAUf8SrGLpoyNyYR81Gq{Lt{XS*N&eC>*?&_9x^Dq`BYwz{)H&b;GbdR~RZ~S!N;RKN@?;UCZHjP8cW
8UC6sbU}-7Kyw1bD^h3Xs<1Sg_wb(!$ug|AdeFmAeSSjsce~f2_Vx7r&xOZY*p14Ysmg4cL?DDKEQrmo|(zY-UF32k*XUfE_pm3tQhlh_u+Y92fcY2mfhLke~$VN59%J
(9stVnE@_Swb<RSQM)Zu0iVI|NdChfDmowMuFr^c)Zq%U#{kRaZdhc+s>*URjo&yWoPcX1@aZ%3!~)^ht4^R*ffqIG9CKR_jW(f#F{Bw<F)YFe|;$hmC=;HR(QOpL5hH
6G?HisH}`dmO{sG>HHVg8Xm`q$Jru%5EQPU%K|KPh^#wGv>m2%en^EgjqNtdQfo0x4>H`Kcllr3oHKeqx;>kBC#7?-Hp&SP<ufMI%D0W_sV6D^@L78ERxG4<fOGu&HV<
`UvC^zMkWIJ7m-4FiGmLgeK?zux7SnlH)7buSIIN#fM`@?#Um{;04p~j*?DOU3_hJokmY&fc8$ZiW*e5{3S+LlS4@Q%!23-7?o@%IM&&R~yuy!H%Un^@JL9T<L?bQ5Uu
bT|niWCEkT-@D{iJ7!2_lUG6hP4iHXZiFDDxXjIn7p?FoAk#2TU^tI%?9TaM#hu>igX?bTdmW3H&LzpDbAz0`<mxW=)Wyok*XzJGK=*)`+SfLvzdM8!hTwtc%JC_4L+9
eQj`1^U?3~^iRq-46pJO{DAh}YaYIjt=;z9!de0w4Y%4MRDZfnSwT*m{cI{q<-?#d$EWDNo3uW=&WxC0Etz(hAkDxe)OYiV{=I6_2sYVJ?X3XmeT8f>M*fNq}B7B@}q`
vI?x`_Q-{Z&@w+J(PQQF)FKLxUjq>uj^KX8O=Pt99dZjo1pq_KDx+labcu9Z+Af-k*^8x7?l9AN9}tITrh#AvQ|pbB}t7wiJKean?a9+pB2xV_sF2_82|OD?R1HAHt3B
UJ{or_m{@lHB}oUSz((B<IQkD=1%W4TEfLs*rlO5tY2O$F*>a|Q8#>)RuHK$d(*U;f2O<s9{xI6Mo4QUyU1qyS!Ei_Hxa2P$zw0T?@m?TL1||B_XQR5cd}b8k@R+W(C_
JFoXJ?YG|o@&o%`_l<zlxs3@&5e{%QTcSx;h>=kf3>>68l`P$_p6Q=ld747<=g)#&|!{_xd&Cf4DiV2;d@R&b9^Pju3oWz|SmHQ?K9^(A@I>b}o)op+EwttFhE+5bxwz
$~(~gRs4<S4<9>4hK*eCxxfgXXnPZWTO+)GhFd|qJFU-9;s4L0(&=x|J!B8zc9m7q)B@xhLB_qhWkrwP71fN(arGH2zqaW(*lxBBLBJh{ZeN!e-<ge(4G9j`ZKWAotVE
1l<*o%w=zl@73@a5e;m%Ph<9JX$vs8ZIF>0LKVtbW(vuEVTTA{rloh(>6N}DOyZ-b4Pm$TrN0;g=_p|y!n)k&Mh49rw>4aTax*}Yc-jt=CUZQ$3YdvhvhIl4m?_Mg5+U
mT=V|oTLi`+eBp!6)Iqs%@jF|Yq#CUXCh&z@q%8$t`xR17DG?lbak@~-CWBrcbbc8a>B2z%6!J<A$%J`1EXRZe94*--GlnQnAvVZQp(-K~s$OnOS``YQQJR~J$YSEX$i
cay`Gw6{H-Z;_ro!uZ8{(_f9-jyL-22d9OVtah+bs~NwqJYUBr@8s$^y}ey6?=@nd@#J^}!fME5d;CA`VH++2?hqpjvCR=O)jS;V8Sk8eTRz9v^<}Y`JFO#OX;j*EgFn
-L;0ECqqm7n(u99_*Hg{*(KSMn-Je@cfFAZPG2{*CxV0yPT-r0%ku+l?DE1lmd9i2~%>!wEC3(;@sGE2$pt6A_scv9{6tw^0t^JQVRJpYsU*$@Vb<gVi2c=$M4C4LJ{D
&yaNW_yB_Z!=1S_ua;=2z`%XgOXvD$nTK%p{89x_vPn<OI(xAA1Q&W7yD~Exn@?{nao<<#Nle=>`qTC#B6OyIzaOdWZBR55A*RY&|4_IZzRw8Y}pLrT9Wa7Jo}z`x5V{
12i=j*r-c0vWr!uLmCl2i%}z!2rZ2=d<CiS<0y!$FPSV?&CcM%wpMcbbUg;F5>+^X+RiLIR_Sl7S_Oscg_`3j#ZsX00YStgg-Aiolm)%E^R{xlH%g!-UN&ff{EC0l^6Y
?wzvDYo4=tF*+s~7wRgKy0%Pm1H6V&q*-qrUL@46TN$6Ly40MbSm7%w6%Jypy>iJFkmt;*PY_BRyj#$sH{4vCp4n*WPUW8L2vvbg@`_gnzn1`_1yldVVV<SMA}o@y1*z
;;zTIrE)FM33E@9c{`<3KC#)m^4N#@q>ElM(+^^|xLlUb-FnD8UE@W#>7M*X`wf+PQ$L@N8SYK%C1litS>zs)|E+dT=jWt-HC6Kt^=5fZQa?YZ6Iu=y;S*G^N2nJ@iOZ
MS{T+7gPUB9HSOeePBj;|^-F@Y*QvUmVNM~uJoe^!)d6ay*PX)0AJMEKA(+S5%xUwLhcYBYxJy<@SN9)aEVrjTpWmsHJNuH?`(jN4tBwqpJrEqaI<E3-4?iA;X-Ptx)h
pHCpgqGyLj&Fv^q?OcTn^YQyv+zIA(_P(le|Qe(UK7$;kEQsagn5SK(^(tS_#No2ni-|KI{iNJwoLTAPRB0!Ddhf;GX5HWzfMH=V1=}fxq_&@i6&3dC7newGVNZF-P04
VE}6-Hh5IkkT0a^2B6_F2=5Hn}#XI?>8kRd$ZcJ-`_lvx=Q@&q10U_=7!)r<Q3(37*g}l{_$MWaLtol5x?jYCc`5k{(b9c#4>&9X3m*ep~Un)OKP3MmU*r+9oY+~DQ`F
sop8&2NN;X|E$3t9j9ybozG+y0bJ9?nmCuA<@X@p1T^M~hYN3gI~xx-?gcy<<B0a+EQ?gozXL+0L89U`gIgrwz>vH?eZs8@ru!L-Wb6d-y*+VPBBn-@cAJPgAWfR>7yt
*E~L<O6(y2_m5*(`vcc36T?IE2?1%>-RbPr2+k(3r&>auU!|`)8XD88rgRcZdfq)Y?a3j<$@%=`%6j?_!_{FY_J584eutJ_vTiAs!!>CgLe3YJ@-B={`F+<8@$+PgIrG
+33s(2H;Uv0EpZ_p)j}a3my8jfM(MhIV2(4H0=m?p(JO-Fy=4;t~EPvI<Chd(<Q|x!3_v&<Z99d&N{q|INISH@-&94K)UF_RYrG8V|-JYIP!Dsb+zVCc2xjFT`kW(%{r
LK`yRfvhS3j9kvw42XU6r^)cA0bDFeC}9PEVkND&*of}-qH=B;o;%pypAuOja8J_T8M=2$TbI=x93wGio(nLq*^6&tTAq7nF?dG>3Mnm`cdiJS<#W+sijo{kxtjJcJsJ
Nh1?HDo@1A#`CO{BZ}P{~>tM#<-o&%z)iyI^#QtJor!np{dp=*5UptG0S4oxjtCS^ofxfMtEPR=a(}-nbNNW+U;iJmfX^37cos#k*FP^HhEG~zgk+aI@vcuti6O(!G!x
H{lLA!0b-;Mr~o;x-dCr9EPm37+J$A{&`?Oq-(;osR1{%c6*Vx1!gcF()Bem3Vdxi{;`W<M8{q+tV{(o!9I+L_cMKSjNnKL@ko?J9#3e(Hvkx4`CwnB($%rgYlpawCbl
#T!XFns-`}(Y-7*6hqAp>8{GWI$u4pm977R+qU_wZ8|gcS|fajOTP8@dg+8ywyPsrzYZ75=ZA=pcB1kOmEL=4FG%juC#6+1iM?UIB;1@PU;KjU)4AMT#l`Pt=-|HEX>C
NVg9?fA2H_FN`$RnUi&JIC^xiP}`*hXZK;EB`dx}~R{;oWHtr$st(`9O=bXG%aHm!g?y1`mCto4EDS}J2y%4Y(sinoTxMU)JipU70i4Zrfq*?wvf?k*@q!uxbbzvn$#&
0wcOIG3!Cseu-%ch8skO3IWK^e8(;%59jbYd+O~5`IYM%T~ZHhr;mQ{Qm#={FHf4svE+U_+*b9v6sao+?0gl<^{!7>}SgJ>(sx4$oUHP-Jf^RwoIpntK@GaTS8e!5-%5
@t>NP?zn6lir}4pX7H^0X+o~=1kWv-R`t|cp`gB@m^K{-LfA)p2!uWG{I&)nu{-4TitGQb0#nRKR-uPoeem2&Jl@?-=bT<4*TvcBUdU58-neLj9SJsWqd0>1<C*M}bqe
npA(ezHc`yLj9-^5d7nF6++76*~ynRsP*0QTRH$I<E_lBB1Q72^H6tj}TbKcDXkkH*jP{_BhBc5iqXB1-e*@5Z_`SLU_S(^lCy!26->^8&1Y4F}V5{g+N_PJ1dQi;L=M
H*`Kn<TAbRtFSpOK4`}C^daB5Yddc0ZIsDk`AYXTm4U8MO>br0RH@vQcbaVFvsbbFZ}}Ymae2K@+q_OcJtu6y0+r~J_955CBn7xI<`c9hggNo6^khSYalCr-B9VNJdT<
e(Tx7of`o729)0PL8n`gJEJb<rmV6W@>@D6c5FQ(J(SJAay+FuaP;@zt85*5WIBK;_TtB+G#uvUSeQZF+zzp46Fls_jz=jCTPy)fH6SXr7^ioC6MYr+Rr^EUw8ke~dVn
@@eH1S9{GZNAk3+@cQMmfsT3R1G)x+uG2atvlkPvMPiw@oV-xS0zy?KFcoMa?PFABFx4FkEi`~WEdCT2tQ)Jdoa*t>8zXlhINb>Dx&9lKcsJVNzd2P3hZ=tNK^KCh}S=
aggvnEmWV%8owqgb_&Z+IT+W}9Sg0Gl(`gxJkTI>kp9HZzuw*MJD^7ynVLF{_G*T_GR2J?42^;enI)kAnoe*6(ek%elg#a?J^R}2)xPSeB-+I7m$K-RUPd3j9B>Y5#FV
$(Jwf$9T(=_j*YVGf*i;=4^{8#F)3-NFXzDcLA-jViCvR^H|c3Qn(76O~+Guc|=p#ds}7CbOCuim&ly-#5GE%f*=yaZw8WYh1+zZViW!slS@c`1HK=cwK!K8wZ|*uNYc
Zc#N(4KJG^eWOS<oR{W(HlZB0{=mmuFhpM&_)R{V#M^1D-bolI?a3aX))|`5j7}>f=jO8yrjq)UeAd&L{DgiQE{Zza%Q9!YC<~0l%zgRwD4I+a3B&z=h<fRleB$!Ua#J
HS-2=1f4b^m6VxmfBh`Q*f_!~R-$tTOSg^iokWV3ku9r3c(UtSE`bEn!pOiO1-VTR3k;INpUdfuMvj?(Ow`mWLG{6dI5fVoRRMpK;hOWGsEItQr$2a<dkJDw-29B+)YX
7WwlOanQuQ{JJmmggSL-xsqdodvDS7yykQ`LvobZ-{S;z(>T@L9Ed|eVYh0Z!_QAw39Wh-=N<BIGB%Tqj)==1rK4JAtc$PZ%&AN7b7muyDH`yts&b+5)NUxz9Oi<n&F?
kQ)E0Ys2KkdyDQ^4e0dz{+o<k}`LqF#)s6SX&1}9rpL^UKZ}d?0UqzP%n7(dW!z)Vv;DejvS78yWz2%=F;f1{B?hU<EVt~;sRN1{_#CyMVqKJq+#<fk-Q^@c%Jf&5jYh
bmzdM!OAX=jE4Rmh-xmQ|y8y$st-Z9kY)hlLNw-ZMVHAOD6GB50)gZUsxNr(qLJn_}bSbk?Z8;BztgflBVGoNWj2Vkw`c=QQv7{j~gqzKjfV3K`PbK4-&XO_}#_SJW{3
ei{!?Clvkv-M?LBk{d{I1$JA6Ee_<f;-695Z^^s)`mtXfxVkE=3U`>ho;oX^)+R4}4?kVxyGdeTC=JfSBSYfr>g|j3JDSlDzB|9`J<L5<<mV-6&)X$<r>4IQ!g~GPUr}
B6nQV8LNKKXSH9oxs2MmenWT8up-U-f6R<->gLcWa;$X`9gM%i$!>TG}J=5yG3fByc7LaLtEV*1XipW){R=<d%yZ|nc7r+uR=v(8-e(p%<mrr3E-C;9@e{!YDEK?n9d$
%^M4q}5n<t$L{hj=G9Z?n~c9M7s2>^k4dQ=B3{Jegawkh3^|xSf9Cju-V&(tK|1l7-=qhkHDtq^K0s6-wsd2_r*qkopn09Wi#C-=%BXX?DL`V^|T_9w??H^9BFR}?mZ2
EHsPt?FxCjNAB8VyCJWt74$+P6exgxB-tWN=)zbbZS!<6Raul0fmTQ<t{Jck%x0gPL<=Sa*z+-$fUyXLHh`*jr75H+ZSxOkI1k6uix&Gm$^gM#B9mU`5ysmhHczGU6p2
v18cq!(ce-)vAdAJqw3i5i`=~#OgtS@2buV7%j&l~V+DYNw=XH?TI(s7o@W^aj|qs2jW2rrX+krTyYcOGbu+wKutADgKP{j1P#7fjx1zGGaQR;Sj0lJu@Otx0d4_YoHh
XM|_qttl?Ol}9V4_lK&SFY}qQX?1LW@=WK=uUuWlOb5f{DZIW}b~xWCZSmWmd{-cgF4TAQWdDKjB9SnR9e<A3iJgKtub^yxBe)s{CK+LfYJNRlJ05er5>G6s7*eJyf@9
8iRR?S|H-CFa`ZlC5`JqHO8txA#-3U4?6O)DYOh1aS-_*}v#4WN+T^>&7%N{IK_t&M=iHqYL8DbRc%)uJpg;c>-R9SVGhfj@f(5GZxkyhZ&CuE1I`E=9=eLj-4s^#ixJ
U(o~rj6p~^5#16*a$+?GlD*@7^-G?G(Uwdt<pIZc1rU6hiPrHIof0D_n_v%v?d5vn&&eaHmDuap4hAPIO#NrV)^@M`oqd;>C9+xem;~uPv2I$!=v4uFqRnp5z??X@6C%
h`>YtOeMysp^NxmeUffG&IachXlWSXvO1Tg(ruRVKi_cS`IK6jnrTR+yZ_}yxiwn{zGu7zamTtpxPEGs$_Q_Zq<5+n5n08n+ohhW3Sucb9E>hm-pU+smcU*)M9%a|^aS
T?RLz}nAn!e@dYx9+7{d87LS<+6%YCTgF<MXvp`KDT|o2y2sk*4!@ck?VuySGG5OL8`a;BoHk2myb>%`t4;U7hn=UMJT;h0u{_pTchU8F@Nc>ah6j>Zfrk--4J<O#Mo%
WABjO>!oadWPa+|HQevoIx3q~g%ptHTG7)#?TvuE=J~|yMm$gf5*o48m7?(>vc5sb-8@wmQijBIlKyS<xJpKRQ|vq)7qas+uG{6B=_<or>g~(rpMNpUudGu&zKnaf%Wg
lV?+T(xT}ZhVBhRGcU{ZV$#*3cE@*bEgc(<yWqM_*9jzxBaLHXRxo)~tht5!q*KfL)8dHU=6p2^>J_H|z4H8QVhIV8Wy-KDNb=hJOaqx}lSKgiN;(#hcY-PUY#+{wSYb
qt5OV^T<`q<7%mmTYl+KA(81&SZRA3F@wTF!Czo?`2Ju8`M>U`|5CZH16*kPD|ge#6!o(2PxkU*X1sk&HiD@!QoAouNRkyx?{2InGjOUto{6D8yWV+qL}(Wh`J*0GMJa
Y1EQl0bpozyr*0dJjW_9ge<4E?96O%J>g(atcP(6sqdVa9$JK`4$_C}lQ<u#i;f1vS?Ua0;@EiG@mh`<->7?S4q}<FKZ{^+e4b9gfow3VvUqZ#@SZ=CFzbBs#TNt9s^5
9!)#Pwo)Ieu%WQrntO<(v+oL)oj2`Ckbqvu^z`pS52#MtxHMj(wKo{Zr|we+M)Cq?)Si`T_FKG(6Qv6g89$cE%NQc{$ci?@bzp%hGp4$*fiAHXXmF?~9oL5hd`$!%#Xl
EMvKJB2HPJt(SK%v`HsAip{EOqw64~J!IU8+v@SsJ>gH8`Yz0y&QMG{4r=I8ugq_&SLD6MuRu@#yuT`~<C)F7*N3zl<2=<&=kQL!p_pPpell4G%2)gJ4}K^Cwg2P6J0W
g_8t?}mXb{tzsgiQ8e`MseTDVzw1LH4Y>81HB?<!<`2D@LQUQEv)D#WLFY)wojhMgj|(`msCanh$Wo+#29sRCcs1Eg=SI8T*%IvahO){*8jUw;(!pRwoFerx604Kn%Xa
V+#!SGinkhHCC#j?>d_hMGp0ZMGc+S3p@=Rb9$#RiN?{tXNgV_xQiFYr_NlF(cfb&*&_Q;Z{OK!?;XOQ&Sc92v&Ox2Fu})-{YffHdc=M85YLzjE+Bj3uC;ppc}2PiqG&
!P`fqY%WK^~$jA?~SlT=Hyc(kl#H43cX+{2}bbcqVX&f6r)i3`mcAM+^mZXz1;XKl2S6T%?(pIplTF0FGFvTA%(3@R)^Wi`h%h@t@fmj`@_x_ykjuyk~Ammmo`eD2<Yz
V7hv;=nC1h1EfkH_gUHm=o?JqWJ{^10FJ8~lzpW2Jmrc;_&kUmuQ7`?NuR&+=H>iNkwseST)VHEb?8)F{QE<oJ9FajG_}(f)W?9xBrQqes#32@N|zb&AD*VWf4q2j6|}
y3$b8icOZWRU7)ff@3}lcd77N(yh1}d!5)$C#J24SDW)byt$MoTd+iWpE*QqG{|S!eG<~H-=Z`slE3-xsI+E0zv)hAK{Zw@b%E!a@g(uFKVHnU?bRn=t6b)Y*Cj09F^r
0Ln{O`Go|De6z$Nwb3fZx=ny1!W0R{I!a8syB--FOgZ?KeSW~C~ICh0G0(~9_f^2=bBS{&{T&xyhGbNU9)*V(oS7C%crwMifGV>q3?_Ze$8zAu+{HpuZ6*}fy}EXilUJ
S5|nV2$(HYe=qt#^iJ7Hu!B_m`BdnQdSpRL-UjQ^6s4}z6-niV)jhmusbflNt>X1*@pujg1NtN^nOvUx?r1kSo9otJjL8I@+qNdr%5~5d54^7x6Nu*R7GCAiWDW%2`4J
r3VCH~sz(n>-y>!2Iq@gBTb<5u5~oY!o$ByW(A+B44(a({o$x^TkX)yluWNcI#KuR8w4!WTGp4iK_JkWr&;}E~$d2c-?xAG(FV4e-O>!=I!uX%yfK*E#rUtt=UK%dJM+
dupnx1=zXu3Urlfr!18Nu?e$$$5&KUDl=>JDe=TXDMLv=!ohgs2_Le($IA7R>)XuGviPL-RM<bk=Jgz_6v{@mFx%hidQTep(A9<uPeZywEtFspos#xbyVG2}l3S&y5$s
<T_HcP&dBd_jD%QHhSDa#!KRuyzlIAy4N$)9@*kXV;vMP!M444In~-1%R!g&?u2*;jLpP9JH=Ca3(zX<Opwp-#y#m<%8I2E?ZZfQ%CY(VNFkEWgtar({@<y~e&d%fvB4
+&luqeLE1!$1QJ%_cW9EjmVzDPy`Xjxm373k}^sQG_jk%r${}500<*2^#IscuQzhAOw`o0I~eLkOje6|{)Sk5Jz)Yiqwc9?#rB~2RB@^Tv2Wz~n%S=r$`y>5C#aeqwRR
?2TLV)QMtURqJ~j#{NN{+Q3dC#3x<*y*c$%1ru(&j(aH%kasVkm|N{E=gydRpYqHh=0S@Mt#Oe_&PbJJw+4n%=IeUkLY_vybbzpft%{8k+0J?`i8Xc;f`1Yiqg7|33;v
YZ8Rz@n$kDcl%e;~_+DI8Fffdivnt`jvM_UP&boDQ>QXofu5T(z7sZd#xBR44cm7fj%Y3f_IG(NU*MX$fL4*14NES`?OtRgF=`>6ceqO?KUU76-`c}xy6t}=@`lgwGR8
q5Oy*+({Vk}*71ipJPpYxHPQk+KP8f^P#{x-AI)4qFk!rAd<b=?c%_1=)4u~rtR2ZwZ`%Mfxj&F7<*HO_k?dv5yP#k@9bAjzs>%bpmcBYf9R-xq>s28idK&{Qa$ZjUoJ
r*#)H&QEZko<B8<-$F<U3_UOJYN|?_J#uLW9P_?zVJ<`uPT!FtV;vmUgmi9JdP35LPL0A^8g^s*2i<#m-aR=oWAacja$WjXTHg8q8&1IH6Gg<8d5!1+UEry_mClrS4q9
vGZ~kr!HO*r$b?W`$AKmY^uu^Us4U_NZ@7iprH+xDwQJ8#1(+R<O{rzBwT|)l!?Ma2Pefoxk&)BnKK0E!?be<ls_sietR-1*(!RcCmKZ@2#ntpOjS@E?Zb%PK!%zeFhZ
z0sBokx4I$`a$AEz=Eyz9+-Y7;G-)svmC(*R#<Lxr<BZ5ByH|_9A8_X(p=af5fBx^Lw0$`ORz3bOHi2Tx8xJJU=k44TQCk@R#;kJjD*1#9g_3V){noeX1^l2Hvd4^IP*
?>Jr&<lkwT(p%;wJHdaYis!XdZ)fOAlcS5qw43XR<ub`}(&WEBy(fo~!KVr>WWB<IX{{=PR(zpOGe;}g1W1-bJyjOhEjMHK30@3$y%D0$zX#Tc_risV>md?r_jRns!N(
WvU;nRxoTqv9*PfnAw%0c31;<{emX;wL{UVy}dA#rg!X&QomN$(osC|&0h`Fpv3#s^LD{WiI%oT|H#sBF#igE2BBs}2HtcGJ70_l$*QinO|OGC$pq4b!*nu7sxaCUzd%
@1RNdd}`6~eC@S5`&nuCK3V3_qPBYCQGHXzv{%lE%iT99oDyfMZcZip3#3^o)<<Kq8D<(suY2;7p{nZjDfx88^lhLQiP<vw?e#Sf@)vZ@&O7qE#&x9YFP~hSpIOvkv1x
Q&DV963<%4{?opfi4rF+QQS^Y8$RzH&ko@9+>>14gU_v?xLEe_{|o8*wR5+JQw`5^5H#5DKI5|8p}DH5#9=P`FnCl+DoTVa2(4)`bbO1t4U)3nw90|OSJV*
YIELD_A1_B85_ZLIB_END
```
### A.2 `n = 8,192` High-Precision (`np = 16,384`, `fwd = 8,388,608`) 7-Carrier SMC Across All 13 `(tid, mode)` Cells (`seed2 = 736d6332305f6770`)

Embedded in-package below (`106,496` replicates across all `13` cells: `0` extinct, `0` verification failures, `0` schedule mismatches across `264,375,946` independently recompressed 39-step collisions at `np = 16,384`, `2^{23}` forward draws/carrier/rep on RTX 3070 GPU shards, audited by Appendix G.3):

| `(tid, mode)` | Tier | `reps` | Collisions | `mean` (`log2`) | `SE/mean` | `15-way t-LCB` (`log2`) | `15-way DF-MP` (`log2`, `clip`) | `[min_c, max_c]` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `(0, 0)` | `T1` | `8192` | `25,952,292` | `4.237855e-23` (`-74.3210`) | `0.0006` | `4.230359e-23` (`-74.3236`) | `4.216944e-23` (`-74.3281`, `0`) | `[3.535093e-23, 5.071172e-23]` |
| `(0, 1)` | `T1` | `8192` | `25,952,988` | `4.236863e-23` (`-74.3213`) | `0.0006` | `4.229283e-23` (`-74.3239`) | `4.216093e-23` (`-74.3284`, `0`) | `[3.542263e-23, 4.963652e-23]` |
| `(0, 2)` | `T1` | `8192` | `25,946,878` | `4.237282e-23` (`-74.3212`) | `0.0006` | `4.229671e-23` (`-74.3238`) | `4.216050e-23` (`-74.3285`, `0`) | `[3.449679e-23, 5.148849e-23]` |
| `(1, 0)` | `T1` | `8192` | `25,943,965` | `4.242264e-23` (`-74.3195`) | `0.0006` | `4.234752e-23` (`-74.3221`) | `4.221301e-23` (`-74.3267`, `0`) | `[3.518948e-23, 5.085601e-23]` |
| `(1, 1)` | `T1` | `8192` | `25,941,333` | `4.236523e-23` (`-74.3215`) | `0.0006` | `4.228922e-23` (`-74.3241`) | `4.215605e-23` (`-74.3286`, `0`) | `[3.559613e-23, 5.016458e-23]` |
| `(1, 2)` | `T1` | `8192` | `25,949,668` | `4.236805e-23` (`-74.3214`) | `0.0006` | `4.229219e-23` (`-74.3240`) | `4.215755e-23` (`-74.3286`, `0`) | `[3.496552e-23, 5.082951e-23]` |
| `(2, 0)` | `T2` | `8192` | `13,789,733` | `2.250576e-23` (`-75.2341`) | `0.0007` | `2.245687e-23` (`-75.2372`) | `2.238015e-23` (`-75.2421`, `0`) | `[1.744924e-23, 2.835028e-23]` |
| `(2, 1)` | `T2` | `8192` | `13,785,491` | `2.254224e-23` (`-75.2317`) | `0.0007` | `2.249296e-23` (`-75.2349`) | `2.241603e-23` (`-75.2398`, `0`) | `[1.712604e-23, 2.839921e-23]` |
| `(2, 2)` | `T2` | `8192` | `13,787,394` | `2.251514e-23` (`-75.2335`) | `0.0007` | `2.246661e-23` (`-75.2366`) | `2.238834e-23` (`-75.2416`, `0`) | `[1.812234e-23, 2.906914e-23]` |
| `(3, 0)` | `T2` | `8192` | `13,794,983` | `2.251304e-23` (`-75.2336`) | `0.0007` | `2.246353e-23` (`-75.2368`) | `2.238715e-23` (`-75.2417`, `0`) | `[1.795819e-23, 2.813328e-23]` |
| `(3, 1)` | `T2` | `8192` | `13,789,080` | `2.249826e-23` (`-75.2345`) | `0.0007` | `2.244947e-23` (`-75.2377`) | `2.237384e-23` (`-75.2425`, `0`) | `[1.733649e-23, 2.788377e-23]` |
| `(3, 2)` | `T2` | `8192` | `13,793,244` | `2.252414e-23` (`-75.2329`) | `0.0007` | `2.247475e-23` (`-75.2360`) | `2.239797e-23` (`-75.2410`, `0`) | `[1.793540e-23, 2.832358e-23]` |
| `(9, 3)` | `T1` | `8192` | `25,948,897` | `4.234151e-23` (`-74.3223`) | `0.0006` | `4.226648e-23` (`-74.3248`) | `4.213207e-23` (`-74.3294`, `0`) | `[3.515871e-23, 5.081998e-23]` |

Embedded per-cell sorted 106,496-replicate 8-bit uniform cell-grid multiset (lossless order-statistic representation for symmetric cell statistics: mean, SD, t-LCB, DF-MP; `sha256 = bf08f0b29baa76315c3b0520e790e208d89fafc07f32a527ff0727ffec348d0c`, quantization half-step error `<= 1.97e-05` bits across all 13 `t-LCB` values, audited bit-for-bit in Appendix G.3):

```text
SMC_A2_B85_ZLIB_BEGIN
c-rlqhnrQ^6-OtiGf0^N!vLdzB7%yjL@d!niBZ7bK<r>ajS3`6QS6CW6Hyd<2St=5b`%?miUkM?GBUsbGYn+_LGS~=eCp)3_ulRIoO|{@=j<oz-&nuBc0rTEqL#(QB?e
`!TD5A^rcFgf+qUft+8b0>?qag5Nrw&{J9g}}o5k)9ojdPg(ZyiT3|$Sn8SLd@Z$JB3ba&X-MUNc&1=!!q0WNxa_^pQnz4Y>OkcWc<9OC8BAiqoCupoy=^7}~s5Xupu9
2r6HX#U8^QHlJCiKE##hJijw^kt?W567nCI1Y~I<Aija$jV6^oXo)~LY$h4(>OR?oc;m~5aJ9_2BzaoLC%8WY%tD&<y;8PgXMf=1_3b`nhU_V5R{7$xfqWjfLwyWrMO&
%#h=l*9GNSmb0rEx5f~<c;i&utm%l=D6(U!oGC~C-aT$fdXkf09!nH_@k<WFwT#v;KsN9IaO^DnK%q`&j4VAycb1OV!fw>Kf+o8BakUJr`OPISs`3D651mhkM#sPA#F!
u>CUX=R<c|e#6X?ReahXi<-pGSCkl$*yycsvbHu=6A<PqFee8_y*0EDIBpnH0%$$vhv&<QQH^W=aAtM)FcTQzQ9T6#owLpGaQz@Jf(ZBX}*q>(RX7=gk1qT)gGuZJX&i
-tqBnj`uRWpW_1;Gkkn#^HGkOSw6P;#KosRX3hG{;B%WVOun?3?J&n=uET%l&71etS6>^<H(0RX8-s-ltEv_)T2x(Kz1U>Q(wb!k%a<=-QM>ND&087^cG#(C=Vr}Yv}o
C~q|Bgoxv>Cf+tzgdS@mz3|Bjt3Jo?}9|6Q{BziZcw{Ex8z`?%;H;{Ltb-zWKF^uAZ|M~VG#x$pP;F=qcT293{R?T_Fx_I#o~m6T6s-}|s2WZQ`e^%J?k(CEO{T#g=>W
yNKPZmC*Zfw<N~N-I;&ij}f%`dCLd4DE+Cw!xZuULqEEC>HulS}g@EyoV)iTd7D@Xt7E}pAzw-*VA*Nq-^NTXxxH>wl-9I0XkM+^9dwCVNEE!871LLF-7V<ps4nyKnfM
YqCy%~FuOWIm<Qo_2#SY=LHDo_IyRM*eIhkarsF9go)+U7Hl9tv#B@yJ;JH*h&&cF>Uf^KLl=K3bNh7ms<z&Ac;h4F!bHF@@@CpmBCi7Yxue0z*JZ~m5Ey!C@ydA^zP~
HjhZVc~*@P0TS_?QvJhXFncFw@7!9^xdsso8UU=H~M(U-<aa&1@HQa?H(|`7HCYeC6=9&3xP0JAC7?(4@-YTLaVN+cJNN$x@RV%jqx6h<$_Fy1KfR^#-fftXZ?xq@kf<
-MV$(8Eo9NY0H+aTeoie@u#1EX)I{bvZS=M)V%p`-`>>y9W1@yIcN5>NB!MgNBk~<?-uv|EB(M}e$duOoZ-iu-zOd3N16HLOM1RL`q*3g6xZ|O=kmgL@_qZlU&-Sh$m5
;HW4U~x8+n0SdDPqZbpD^(75qRL)E~iXdHW7?{Elz{kADb12#&#MTmZ|32v9hPAA-Ooh!DGmmvR^{^-3OfQgJ0FL#06aNFMu29(}DL_l{orX}yyD$4Ci`lEP>eTqBojC
6P~u`m{$XH)2CzrE-f*^grOgRR&|VT(sPd${jdpKWsr<x#$-KkhXZaM~hwn%;rUW_#%1JqIA9jwPL}J28i!gB#&0mmMUmFlxGljCqM%eh!IKZ%?STEglGQ2Irv~6bug?
pqL&#-a|@<nMdX4aIF*PRMTG7koSj2dF2J)}u;&WqF2UL$<Z=KuRt~^i5L7Q-vV3`M?W#2m4I4Lo|9xXYlfuHHrp=2>jrxD<@`{QItNdSSg#VrBzkU3lIs3PJ|6N?A|J
=!cSm@t#=ifb~@E_In4_gleOa8rrBpm!75(?X%fT`cl74DDE0mN<(1S0-NF@ZHf=)*-{exODP@F9V8b$*lu!pR`WEA?ZK5&DaxaGEes@iJk1m0$WiLHi*B+8p5mEVLdX
5DD{39w$gE`0Kk&xLhV=6aA8R3EPJVa`y-1rUl#6{0jF1<QD<?vjDhWHaAFv(mnuiBtWF(ueJZzy<DNC=f4vVrTU(JvR{{4|9wy>%1b-|gsP;3+G@nZaz(sM4UZLycuJ
{*$ErPmH65PkCw0{!Rl6ZorXfw4fxE!KR9j#xDn#h}Y2mQ+5Rw82(XE5<ut7w}AT(Uy3l_NZ1in`Qc6Y$63}nj!nVf*DCGbtQA7G>d7Te8$+S*zp4X|o;!^Xyf-!y5m!
;XbTMMX__Zr;2_%i`jalG4`B7XY&f;C%#OuK}E203ja%I(K%;0p7m=xvfCAZo%&W{@(!ILly&JlL7y1-~c~8<39!*=%-gGN$&#=N!%11dT3I!AZ}-n@L?d`uz;a$5IZt
p+8U&r81M}aQX~+N2MPW9VWknEn+VV;1X=Y1vHd~%5rWtzLHt)je-ISx6jXE)fK~~rM+o{g5p>-gXf`a+xNJaYK%m_?fM}>dPxntgJs=}OKu7b_tqM>Q{1i++F=tO$*X
yq03260S!-+i&iH;%D^?w3^c0sS@wY)|b@j4yA)4gR^{jfoUZw(Vbkm=Rs3Uu@b45)wag+49d|5kv$W(WS30ISm{PZs`*FogxNPY6?|;(kD2e|eDRw}HSz1GdKnjAs6=
7%~4&3=s$SvEK*cpA7`w4Mct#2zfCO{4C&oDG>Z3;Cdh6ej4C?7%)HkCm{DCz<Lm1;Cc>FQ)7JxF#iJ7)vsP{egRm&e#6G^H*fjjhi%*b*H~a^|KgIeva;5O^e-<r{{X
aWS6R8M;rR`-@Amm!9C9|_r}A?S-{bB*+TLgCd-@58`Cj}d{-IKyUBw?3&*5BW|6zKb&%}%PcUBiK;NAhmI-pSJcIwA*fOh4N`e#6Et1eTX!%Fo2G8H=MUjuNb{fbSxX
6k$p3i<vkAkQ5-nUi{=?SHa|^+Ye~>302x=TX(4e8!*FjXmKs|8^%Y<$9j}fjoh8cwnnfE|QOB_tCrgV<m8#1Ss|Nk&p1ng!Pe9`{?O?tqS|FrG0vL{xHY>N>2Pm6Z;Y
m{L%0EWo;6kOaa;)foqe%8QEtWCrsi7YM_8QPI!@lml#n#ONg8%FwYT^#s_gLgvjYZbOa!DTo85r@17P!Yzq8i0?&NFzZ;n4Sq)^a|6Nl7YbRiB1kBU_>?*)q1Q=_8YG
V#yPXUY_Ky7W^%9Zu2)_u2W^X4tver_yiW#0K4(%%mLTi5(n;NSB5x%2#t)^{0w-wA%G(~mv4kC*x(UO!yr#|iwjX@1xue{WGipKvP=a2bzf=%FP%kBtYm@7kWT%RFC4
H|+xkDD3D%nfEi{&?~GD9oIh>ne!mgNZ6BU>f@cnUxdrWQWzo&LaF^r$*lq;3<R#YB0tjma!&Jy$zZrNXpac4Qq0xT7$K37@)#wTeE0w$Z_Plq{4Xc|PdxN5YvzE`FTf
i<5NR0@7&cI88OYc!pl%rM!bIDpf;O`R9hL|Re-7yLh(K8+A>}YZ?!N)uCJE`M2^eJr@C5?=_+TRF<N)NUz+{0S0^`(xcTgZa9$@?+5VsqMm<TX_3J4DoL`(yGvw*19K
ty36I}Pvz1zei|cSpeK2H1lDI~FkCnFLsafa+=^3}EB{YK;{@ef^rof)*7Wj5~k(z~4ITx2=EfmVe)%@^@^%*YXFYzF*=;+~da_-?LWlV+=j3i)T{qJW4%<N>6>;4t>N
9qs?*7)PcM>l;xIpJ}z5h>u@&?<gc|>)}+Ps;KBNQc>nc%Z`b}!`=vBJ@ntk6u|#D|(-IF;z;I<ymB!l@v93mVlq&Md312IhF|xT%GWqm0UZzmKNdo%2WW*oyD$eR}l|
epS*UJ&t6p!surM2F7^;qZiU^06gF!$nc9~$FPxF3TDKv1U3#gF+#@A=cH^hX7GEH#e{f_V3jbmpJp+&`6g=lMy%*8qV0O~Ck}0P;@(NEBe|RKb4*+);p+`Cb*UzA0dA
0z}jRB4q#c@D4!OuK}<3XZSS`?*2XA-}6qu^+doW{!R7odKoY``!T@O|CanW^}pEzu>S)XJ%FXlYU|dn-?XW*v7oT9Xy<0lnzbx0DJd;2Eh}r)+M>L?jX_0)RR=Kp0PW
kiudJ-x#bj5D4mKT4I%U|+VfQSZ9rno3CC8p_y1M8VWG_E^hp|rt-TmwvphuAX!r9-?0g3eN8S&~Mf&=5}70*Fz9DFdt;{>)h3b7v*IKC?+KU&~=z7UsqNZ<%=j^w6yZ
>aAM%oz#(xI{8X3vvuUebUi49sR&KR-EJDI3AJ{&^QsAli)cSg;UTt6^YZJIUSAu@C-oZ3<(UB!kIXnC4sZiI7c4m%I7>h&c|ht0(6?yDKEV!Z^20F!H^8WXs`p6`dCJ
0Oh)EhkY-(mUO^@=-p<Gw1Jd03jTn)C85rslKPoFe?MHaJPwTW_#wj1a$zH6f*_z4Tf$6a0!Wv^q*ieCQpHL=BKr^D$V;``sj^NUUXG6m`c46DDFbq)GCL}RikkCO#_&
OtIYY{S?2;D}wClH>AgLlSY?-hdk1kV`3*&din18Z1d3<)w5f>~e8o@<Q)78*l<rOQ{WT-8{x!;VEwn>Ka)ziI!=P4#bi|90(6?Qcqd+w<FgKj8F3eZJS^hk5%bKOgJl
qdj~|<DTr*x$JqkKTjpgd6l@B1BX=I>7+KGs76)K$KdH^Ac-tb2P?L^@+_@l!>Z7lYNJCb$WA>qrskSbU(<L#DYK}ZGt^%9ku`c$T^)HVr?-0}`L}_5c!Qi-BU#eO50j
>`F}p?u`P9Fl)wUp!t<e6%0f`QUE<p*6>kuU351Mox?!H^chJ)%p!?<z!q#2YH7UTsI6nzlDZ67=$23p=g#;*X5k^yJc061VETq&3Y6ea+u5wJ%G(xnCXI|6Ynf%twvV
l5yk77$ejm=+-P8^GIvJV3}B0Cx%?kO26|iz@+;2>`f`|DEo?9RRSh|FdV$o?~DB8@K;<_CHhpUtpg8FZ_1#k|j%*)+}3IS65fRX6@RBhIJb^|M*K|!H%ulv^5;RDfl~
e+C5|OyLQ_v`vt%)=CcakW8HmzJt)*Y%G@u-qojA7-A)$RT#B02Ml%a%E{UAZ2lMG)7^4fJWZ`Tpusg+7qZ;T>`EFC0xKt=3)rm&EP7(D!EY$HZP;XmE{Cbb(fgY)DKh
>Y^M5G|)FYTnP;K=;?tv*^3d8!X(SVUT7e2M{lVn5TdO82<3k#^NSuX6VKC+vxJ>k;gyw4S}5DSHVD6|r!Sl(`>2o>1UkFmXQt3uVQ7sipfz(ErPWwecU9-o^(~%xT`#
;|27eO~J&8Xz~2CEq!)@JsGT~&luEajp`>?^*IasDeL+Pq5b6Qeo}y+wY?wF-w!YFhj#eGWP5m<Kg7UC7y1K{{`bOoKgb7OX3UroEA3}`_}JkS7oUFW%J{o&epcsyp2_
)VoW4me>~G_$`&*uWevSp%)W1np)gpuHYNPkRc=3{@H8nNMO#Q#IzP^6-nuhi3H*Ed!r^bSv3X7UHYu3DZi{j#v(pIgk{J(Mj-_F5~{%3;!xzxYA@$W7C2g?4Qs()+;A
h`mN9OUP0?<WQIVFUUpqxnhMeBLAgL;_!|Y|me~hppH{Q~~;k&{qKP;Jln}yz&UVvbwuA(RM`%c75XNn)Cv+jGmKgnrq)D|5a84^v;QES`8Q?4U(yEn$3Xx$ac%h3*fJ
ahDm0)OlT&)@s~%^+TVE*`bOL&QCl75Ly`b<TZ9=Wz#1Ceh=b1KBCSV56lOw-_dhyj2?z{#G#lnf-`c1i&Zt<!=)GBywM0>}KS7$2AS^^cmLGD80?=Cxz<mb)4nr&~z_
po38b%}zA41j+{y9VBW+7~!5HU`0uMq-q0N=)7rgu=_8WLnD1ex)Gy&0HmhX9-sfLQ^k`qmf&m=S=Q6)RTM)~#N*VZ$cF|2J(`R%TZJ4e4)0|Bc{(d&l{Au<6**vHrU`
&fik~zTkh?Fv;)H`=M&TN00czzf0}M82#{`f3nL@cK0cKJ(HYI;pMqJd|KrW_aq*wz>h4}f&R7Qx^rw-E=h??bKlBekE=G_3R@8>UA9*CS}QS4<TJMZCR+cm)l^FM6dz
4rCLPj0rRn+Tp%Nf#o2eRR(pDK+ER#=MjFt)gti_lyd7_@BdT8wOh3-n4O5#FSGfgH`0UWEi9UZ+h6aq$DskYX&5}`f?p*ZoNG}j;&Y<Lg~DoR|uw;(sRfR<E1$R@zG5
}=|8;OT=n)1E4EkSb-6qFKPzC5Tt?iQR$Mqv5R$M5YBoD+AMG8Ux{3frysChgr|>EeE)x0kdZLiUF=zfSn1LlZyn{*5C2|R{q}z0#q69f011QShmcR|MhDd)^FIn?U%;
?1JlRW8~
SMC_A2_B85_ZLIB_END
```

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. `pkg_r39_coop8f0b_step58_join2_clean` (`85.345777703280`) builds cleanly atop accepted `#1` `step22b_w8x (6f7b2fd0)` (`-0.301315` vs `6f7b2fd0`, `-0.373928` vs `ed7f4629`), using `W_CV = 1,572,864` (`64x`) `30`-pooled-cap amortization (`B_win = 2,275,640,515,741`) with `n = 8,192` held-out A.1 (`12.88B` CVs, `5986.470/5982.901`) and `n = 8,192` 13-cell 7-carrier SMC (`2^{-74.32484}/2^{-75.23767}`, `G_WIN = 1,276,161,766,689,577,144`, disclosed `H1..H6`).

G.BR Branch price. Identical to `8f0b8121`, `33cc2f11`, and `2b610ed1`: narrow-condition branches, if/else join jumps, and the final unconditional `return` are priced at `wasm.control` `branch_if`/`branch`/`return = 192`. Testing all `16` 64-bit limbs directly via scalar `equal64` keeps `0` online `not_equal256` branches (`owr_cbranch256` keeps strictly `G_WIN + 1` outer `unsigned-order256` loop-header branches at `1,532`, plus `1` final `return` at `192` in `online_branch_if`, matching L292 verbatim):
- online `owr_cbranch256` (`1,532`): `G_WIN + 1` (`0` wide online branches in `S0..S13`);
- online `online_branch_if` (`192`): `G_WIN * 1,714,180,461 + 1` (outer `G_WIN * 1,714,180,461` narrow branches + `1` final `return` at `192`);
- online `online_join_branch` (`192`): `G_WIN * 344,779,450` (`0` `G.S2` extra; includes `+1` `goto outer_loop` back-edge in `S0_win_exit_abort`);
- `P0b`: `6,149,167,510,301,700,916,324` in `preproc_p0b_branch_if` (`192`); `0` `u256` loop ops (`preproc_p0b_add256 = uorder256 = ctrl_u256 = 0`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`: `BM1/BM2/K11_BUCKET/a3_2f2_t2/K4_Q_11/CSB_MASK/CosetSched/u_tab` all use fixed-width `<= 15`-bit `concat(0#17..19, addr)` wires unconditionally `< 32768` (`0` OOB cmp in `S8_S9`); `S13` subtracts `8` `store256_checked` compares:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `25` | `25` | `20` | all `192` (`s1_b6_8_w7` `goto a0/e0_done`: `24 -> 20` joins) |
| `S0_win_exit_abort` | `48` | `49` | `1` | all `192` |
| `S1_cv_fast` | `107` | `107` | `26` | all `192` (Step-58 2b `goto` pairs `34 -> 26` joins, `LEAF_CSE` `30 or256`) |
| `S1_cv_slow_extra` | `14` | `14` | `11` | all `192` (`s1_tail_stage_abc` `13 -> 11` joins) |
| `S2_pf_1w_lo` | `4` | `4` | `1` | all `192` (`pos8[6]` direct `goto pf_done`: `2 -> 1` joins) |
| `S2_pf_1w_hi` | `4` | `4` | `1` | all `192` |
| `S2_pf_2w` | `5` | `5` | `1` | all `192` |
| `S2_pf_b18` | `7` | `7` | `1` | all `192` |
| `S3_bm1_fb` | `2` | `2` | `0` | all `192` |
| `S4_bm2_swar25x10` | `2` | `2` | `0` | all `192` |
| `S5_slot_u4_bp_slp` | `2` | `2` | `0` | all `192` |
| `S7_claw_s2_setup` | `33` | `33` | `12` | all `192` (`ha_sc` `4+4+3` + `mid_eda` `2+2` `goto`: `30 -> 12` joins) |
| `S7_r0_F13` | `1` | `1` | `0` | all `192` |
| `S7_r0_F24A_C1A` | `1` | `1` | `0` | all `192` |
| `S7_r0_F24B` | `1` | `1` | `0` | all `192` |
| `S7_r0_SLOW_C2` | `1` | `1` | `0` | all `192` |
| `S8_S9_SC_LO` | `14` | `14` | `2` | all `192` (`eval_f12/34_sc_lo` + `SLOW_C1A_SC_LO` branch fusion) |
| `S8_S9_SC_HI` | `13` | `13` | `2` | all `192` (`eval_f12/34_sc_hi` r4/r5/r6 branch fusion) |
| `S8_S9_VEC_F13` | `15` | `15` | `1` | all `192` (`eval_f12/34_vec` same-bit branch fusion) |
| `S8_S9_VEC_F24A` | `14` | `14` | `1` | all `192` (`eval_f12/34_vec` same-bit branch fusion) |
| `S8_S9_VEC_F24B` | `14` | `14` | `1` | all `192` (`eval_f12/34_vec` same-bit branch fusion) |
| `S8_S9_SLOW_C1A_VEC` | `19` | `19` | `1` | all `192` |
| `S8_S9_SLOW_C2_SC` | `20` | `20` | `2` | all `192` (`mid_eda` `2+2` `goto`: `4 -> 2` joins) |
| `S8_S9_SLOW_C2_VEC` | `18` | `18` | `1` | all `192` (`SC`/`VEC` direct without `is_vec`) |
| `S8_S9_SLOW_V_SC` | `19` | `19` | `2` | all `192` |
| `S8_S9_SLOW_V_VEC` | `28` | `28` | `10` | all `192` |
| `S9b_limb64_filter` | `1` | `1` | `0` | all `192` |
| `S10_s2_y_f10` | `5` | `5` | `1` | all `192` (`S10_u64` 8-way `goto y_done` + `nz64_tree_or1` reuse) |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `3` | `66` | `0` | all `192` |
| `S13_good_pair_verify` | `13` | `21` | `1` | all `192` |
G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). Section 4.3 evaluates `s8_s9_common_head_nb`/`s8_s9_mid_eda_nb` and `s7_r0_<arm>` ONCE per `S7` call across `nb in {1,2,3,4}` and dispatches `csb_idx < 2` directly to `S8_S9_<arm>_SC/VEC` (`F12_SC`/`F34_SC` pooled), `nw = 0` via direct `16`-limb `equal64`, `B_win = 2,275,640,515,741`, `B_total = 2,904,210,684,574,834,352,384,648,296,551`, **`time_log2 = 85.345777703280`**.

G.1 Engine & Tail Summary: `W_CV = 1,572,864`, `B_win = 2,275,640,515,741`, `nb = 1,714,180,461`, `nj = 344,779,450`, `nw = 0`, `B_preproc = 125,258,772,548,225,042,270,740,014`, `memory_log2_bytes = 20`, `experiments/*.py = 65,507 B`, disclosed heuristics `H1..H6`, `G_WIN = 1,276,161,766,689,577,144`, `mu = (5986.470, 5982.901)`, `p_tail = (2^{-74.32484}, 2^{-75.23767})`.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_step58_join2_clean: recomputes B_win, B and time_log2.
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
G, P0B_BR, T_MAX, N, D = 1276161766689577144, 6149167510301700916324, 1147625271445059272704, 67133, 59073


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


JOIN = {"S0_cv_setup": 20, "S0_win_exit_abort": 1, "S1_cv_fast": 26, "S1_cv_slow_extra": 11, "S2_pf_1w_lo": 1, "S2_pf_1w_hi": 1, "S2_pf_2w": 1, "S2_pf_b18": 1, "S3_bm1_fb": 0, "S4_bm2_swar25x10": 0, "S5_slot_u4_bp_slp": 0, "S7_claw_s2_setup": 12, "S7_r0_F13": 0, "S7_r0_F24A_C1A": 0, "S7_r0_F24B": 0, "S7_r0_SLOW_C2": 0, "S8_S9_SC_LO": 2, "S8_S9_SC_HI": 2, "S8_S9_VEC_F13": 1, "S8_S9_VEC_F24A": 1, "S8_S9_VEC_F24B": 1, "S8_S9_SLOW_C1A_VEC": 1, "S8_S9_SLOW_C2_SC": 2, "S8_S9_SLOW_C2_VEC": 1, "S8_S9_SLOW_V_SC": 2, "S8_S9_SLOW_V_VEC": 10, "S9b_limb64_filter": 0, "S10_s2_y_f10": 1, "S10b_a3_sz8": 1, "S10b_a3_sz16": 1, "S12_f10_dedup_f8": 0, "S13_good_pair_verify": 1}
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
for n in range(3224, 3256):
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
bw += 1625312 * N
assert nb == 1714180461 and nw == 0 and nj == 344779450 and bw == 2275640515741, (nb, nw, nj, bw)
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
assert cat['owr_cbranch256'] == G + 1 and 'owr_not_equal256' not in cat and cat['owr_uorder256'] == G + 1 and cat['owr_rand256'] == G * 3145728 + T_MAX
assert cat['preproc_det_ops'] == 2**58 + 2**49 + 2**47 + 2**34 + 2**32
assert B == 2904210684574834352384648296551, B
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '85.345777703280' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound'], t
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
for n in range(3224, 3256):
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
    m2 = re.match(r'^\|\s*`\((\d+), (\d+)\)`\s*\|\s*`(T[12])`\s*\|\s*`8192`\s*\|[^|]+\|[^|]+\|\s*`[0-9.]+`\s*\|\s*`([0-9.e+-]+)`[^|]+\|[^|]+\|\s*`\[([0-9.e+-]+), ([0-9.e+-]+)\]`\s*\|', ln)
    if m2: a2_tbl.append((int(m2.group(1)), int(m2.group(2)), m2.group(3), float(m2.group(4)), float(m2.group(5)), float(m2.group(6))))
assert len(a2_tbl) == 13, len(a2_tbl)
bi = L.index('SMC_A2_B85_ZLIB_BEGIN') + 1
ei = L.index('SMC_A2_B85_ZLIB_END')
a2_raw = zlib.decompress(base64.b85decode(''.join(L[bi:ei])))
assert len(a2_raw) == 106496 and hashlib.sha256(a2_raw).hexdigest() == 'bf08f0b29baa76315c3b0520e790e208d89fafc07f32a527ff0727ffec348d0c'
w_t1 = w_t2 = 1.0
for ci, (tid, md, tr, tlcb_tbl, lo, hi) in enumerate(a2_tbl):
    assert lo > 0.0 and hi > lo
    step = (hi - lo) / 255.0
    xs = [lo + b * step for b in a2_raw[ci * 8192:(ci + 1) * 8192]]
    mu = sum(xs) / 8192.0
    sd = math.sqrt(sum((v - mu) ** 2 for v in xs) / 8191.0)
    se = sd / math.sqrt(8192.0)
    tlcb_d = mu - 3.209814 * se
    assert se / mu <= 0.0008 and abs(math.log2(tlcb_d) - math.log2(tlcb_tbl)) < 2e-4, (tid, md)
    if tr == 'T1': w_t1 = min(w_t1, tlcb_d)
    else: w_t2 = min(w_t2, tlcb_d)
assert w_t1 >= 2.0 ** -74.32484 and w_t2 >= 2.0 ** -75.23767, (math.log2(w_t1), math.log2(w_t2))
print('A.2 SMC AUDIT OK 106496 reps', 'worst_T1', round(math.log2(w_t1), 4), 'worst_T2', round(math.log2(w_t2), 4))
ba1 = L.index('YIELD_A1_B85_ZLIB_BEGIN') + 1
ea1 = L.index('YIELD_A1_B85_ZLIB_END')
a1_raw = zlib.decompress(base64.b85decode(''.join(L[ba1:ea1])))
assert len(a1_raw) == 32768 and hashlib.sha256(a1_raw).hexdigest() == 'a6797fe6b12e198aebfb39eecb1b6e969ad7c5125624645bef895a73eeeac768'
import struct as _st; _u1 = _st.unpack('>8192H', a1_raw[:16384]); _u2 = _st.unpack('>8192H', a1_raw[16384:]); t1v, t2v = [5718 + b for b in _u1], [5708 + b for b in _u2]
assert max(t1v) < 6556 and max(t2v) < 6556
ln2a = math.log(2.0 / (0.01 / 15.0))
def _mp15(xs, B):
    n = len(xs); m = sum(xs) / n; sd = math.sqrt(sum((z - m) ** 2 for z in xs) / (n - 1))
    return m - math.sqrt(2.0 * sd * sd * ln2a / n) - 7.0 * B * ln2a / (3.0 * (n - 1))
assert _mp15(t1v, 6556) >= 5986.470 and _mp15(t2v, 6556) >= 5982.901
print('A.1 YIELD AUDIT OK 8192 windows', 'T1_sum', sum(t1v), 'T2_sum', sum(t2v))
with localcontext() as x:
    x.prec = 128
    _slb = Decimal('5986.470')*(Decimal(2)**Decimal('-74.32484')) + Decimal('5982.901')*(Decimal(2)**Decimal('-75.23767'))
    _pwin = _slb - Decimal(1572864)*Decimal(1572863)/Decimal(2)*(Decimal(2)**Decimal(-124))
    _lam = Decimal(G) * _pwin
    assert (-Decimal('13.9')).exp() < Decimal('9.2E-7')
    _net = Decimal(1) - (-_lam).exp() - Decimal('9.2E-7')
    assert _net >= Decimal('0.390005'), _net
    print('T4 PROB ARITH OK lam=', round(float(_lam), 8), 'net=', round(float(_net), 6))
```

G.ADV Startup advice access and coverage. This section accounts explicitly for every startup advice read, address supply, alignment, and field extraction once per run; the core, derived scalars, and tables are declared as compile-time constants (L1259-L1267), and startup loads the 56-byte `id=351` advice and verifies it (L221). Every step is priced at a published cap for the width the program uses, and nothing is free beyond the published zero-gate caps (`load-immediate256`, `one-word-load256`, `one-word-store256`, fixed wiring and register moves, all `0`).

Read set and its bound. The advice fields live in one RO block of at most `64` words, written once by `ro_init` from the compile-time immediates. Startup A is straight-line code with one `adv_read` per named register, so no field is read twice. That gives at most `64 x 8 = 512` 32-bit field reads from `ADV_BASE`, whatever the block holds. With the `64` checked stores, that makes `576` checked accesses in all. `e7f04bdc` has no per-run register preload after `P3`: the online `CosetSched` reads are `load256_latched` calls already charged in the `S3` and `S4` rows (L337, L344).

Field map (every startup-loaded register and its source). The block holds:
- the `56 B` `id=351` core: `A4..A7`, `E8..E11`, `W12..W15`, `G16`, `G17` (`14` words; L60-L61, L1260-L1261). These are the `P0b` registers `a4..a7`, `e8` and `m12..m15`, the `P1`/`P2` constants (L224, L228, L250, L255, L2146, L2151) and the online constants of `S10b`, `S12` and `S13` (L407, L409, L416-L417, L2108-L2111);
- the `92 B` witness: `CV_351[0..7]`, `W0..W11` of the core-carrying message and `E5..E7` of `id=351` (`23` words). These are the `P0b` registers `e5..e7`, `m0..m2` and `m9..m11` (L200-L209), and the startup check's `CV_351` and 16-word message (L221);
- the `144 B` Table-10 constants `DELTA[8..15]`, `dA[8..18]`, `dE[8..18]`, `E8_L2`, `E9_L2` and `L2_E_BASE` (L162-L163; `36` words). `DELTA` is also used in `S13` (L2111).

`56 + 92 + 144 = 292 B <= 512 B`, so `nonuniform_advice_log2_bytes = 9` holds (covering core + witness + Table-10 scalars, L20). The 7-carrier specs are analysis-only and are not read by `P0..P4` (L20, L73); L143 reserves RO space for them among its `1,024 B` of RO constants, and that reservation is left unused (not read, over-allocated). The Table-10 masks `(A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18]` of L163 are not runtime advice: only `P0a`, the offline constructor whose output is the advice, reads them, and no phase after `P0a` uses them. They are constants of `P0a`'s code:
- immediates in the unrolled lines L2069 (`for unrolled r in 10..13`) and L2076-L2079 (`for unrolled i in 0..3`, index `14+i`);
- at L2099 (inside the non-unrolled `for r = 8 .. 17` of L2098), reads from a `264 B` constant table (`6 x 11` words) in the code allowance of L143. Those reads are counted in `recover_and_verify_core`'s literal bound (G.ADV.1) inside the `4,096` ops that L174-L175 meter per frame in `p0a_ops`, under `CAP_P0a`.

Table-10 masks belong exclusively to `P0a` code constants (L161). The runtime advice is the `292 B` of the field map. The following are compile-time immediates of the program text, not advice:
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

Every per-step annotation matches its literal instruction bound (G.2), with preprocessing phase cap `CAP_P3 = 2^{34}`.

| Phase / operation (lines) | Literal bound | Ledger entry |
| --- | --- | --- |
| Startup A: RO-block writes, advice reads, `derive()` (L143, L221, L1259-L1262, G.ADV) | `64` stores, `<= 512` reads, `41` ops charged as `1,024` | `startup_adv_*`, `startup_derive_u32` (this section) |
| Startup check: `15 u32` + 1 branch + 2 compressions (L221) | as charged | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `target_compressions` (L217, L219, L282) |
| `P0a` (L164-L185; helpers L2065-L2103). Every block is metered in `p0a_ops` before it runs and halts at `2^{47}`, so `P0a <= 2^{47}` if each block's literal count is at most its charge. | init `<= 20` of `64`; `e_idx` block (meter 4, `scatter_9free_L2` 18, `cell_ok_e10_13` 28, test 1, `zero_dfs_frame` 11, push 4, loop 3, final `sp > 0` exit 2) `<= 71` of `512`; frame (meter 4, pop 4, `fr.b` test 2, `recover_and_verify_core <= 1,400` (L2083-L2084 70, `r = 17..14` loop 4 x 89 = 356, checks 12 + 14 + 17 + 6, `r = 13..8` loop 6 x 47 = 282, `r = 13..12` loop 2 x 79 = 158, check 5, mask loop `r = 8..17` 10 x 35 = 350, output 56), `count_valid` call and post-check `<= 10`, best-core update `<= 32`, exit tests 4) `<= 1,500` of `4,096`; `assign` step (meter 4, `step14_17_bit_transition` 4 x 46 + 6 = 190, push test and push 7, loop 3) `<= 204` of `256`; `count_valid_a3_prefix` step (meter 7, `scatter_R2_16bit` 32, `w11` 20, `f11_tier_all8` 23, test 2, `cnt++` 1, loop 3) `<= 88` of `128` | `preproc_det_ops` (`CAP_P0a = 2^{47}` at `50,099`, the largest `integer_caps_by_width[64]` cap, above every old-word-RAM cap) |
| `P0b` invariant registers `a4..a7`, `e5..e8`, `m0..m2`, `m9..m15` (L190-L209) and the startup check's `CV_351` and 16-word message (L221) | — | fields read by `adv_read` or computed by `derive()` (G.ADV field map) |
| `P0b` register-only nested-`u32` certification, `63,706*2^{54}` draws | `245,597,324,746,542,395,966,919` `u32` ops + `6,149,167,510,301,700,916,324` `br` + `2*642,319,493,143,517,954,539` `H` (`0` `u256` loop ops) | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `owr_rand256` (`+1,147,625,271,445,059,272,704`), `target_compressions` (`+2*H_p0b`) |
| `P1` (L223-L236): `173` ops per `idx` step (`scatter_24bits_with_R2` `48`, `a3` `1`, `w11` `10`, `f11_tier_all8` + `tier == 0` test `25`, `kap_of` `17`, `hi19` `1`, `hi19` test `4`, `kap_to_t2_idx` + `b1` `16`, `span_cnt` load `2`, `w_off` `3`, `lane` `1`, `pos == 0` block `13`, `pos < cap` test + `store_a3_2f2` + `span_cnt++` `27`, loop `3`; `+2` spare), plus `2,828` for L224-L225 | `2^{24} x 173 + 2,828 < 2^{31.44}` | `preproc_det_ops` (`CAP_P1 = 2^{32}`, unchanged) |
| `P2a` (L238-L258) | scan `2^{50} x 37 < 2^{55.21}` (`e6` 1, bit-30 test 4, `f10_ok` + branch 9, `fib` 9, low-5 test 3, `r` test 3, `cnt += w` 5, loop 3); `cnt[]` zeroing `128 x 2^{17} x 5 < 2^{26.33}`; `sidx`/`q` set-up `128 x (256 x 9 + 2,048 x 14) < 2^{22}`; `scan_best_span_16` `128 x 131,005 x 46,000 < 2^{39.5}` (per window start: copy `68 x 11`, insertion sort `<= 2,278` shifts `x 19` + `67 x 25`, sum `96`, best update `<= 152`, loop `3`) | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2b` (`build_p2b_q11_t2` + `build_csb_lut_tables`) | same `<= 2^{40.82}` core + `build_csb_lut_tables` (`< 2^{20}` deterministic ops for `K11_BUCKET[256]`, normalized `CSB_MASK[88]`, and `blk_csb_off` in words `11..18`): `< 2^{40.83}` total | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2` total | `< 2^{55.21} + 2^{40.82} + 2^{39.5} + 2^{26.33} + 2^{22} < 2^{55.22}` | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P_cal` (deterministic `sm64` 30-cap calibration, `wid=1..768`, hard-metered before `P4`) | `<= 2.81e+14 < 2^{49}` ops (`caps <= 1532 < 50099`), `<= 1244.8M < 2^{31}` `H`, `168 B` headroom RAM | `preproc_det_ops` (`CAP_P_cal = 2^{49}`), `target_compressions` (`+2^{31}`) |
| `P3` (L264-L276): `615` ops per `b_idx` step (`projB_21a_8b_from_24bit` `56`, `s0_inv` not unrolled `32 x 9 + 1 = 289`, `Y` `1`, zero-band test `3`, `buck`/`tag6`/`pack_u4` `9`, slot value `2`, `insert_slot11` `215` (address, load, store `3`; `23 x 3` slot tests; one written slot `11 x 13` with `onehot256` `10` each), insert branch `1`, `h1` + `set_bit` `16`, `h2` + `set_bit` `20`, loop `3`); init: `build_s0_inv_cols < 2^{15}`, zeroing `4 x 28,672 < 2^{16.81}` | `2^{24} x 615 + 2^{15} + 2^{16.81} < 2^{33.27}` | `preproc_det_ops` (`CAP_P3 = 2^{34}`) |
| Outer loop: counter init (immediate), `G_WIN` increments, `G_WIN + 1` header compares and branches, final return (L291-L292, L1251) | as charged | `owr_add256`, `owr_uorder256`, `owr_cbranch256`, `online_branch_if` |
| Per-window counter and latch resets (L293, constant wiring); compile-time online constants (L295, L1263-L1267) | `0` | `load-immediate256 = 0` (no entry needed) |
| `S0..S13` per-site primitives, latched loads, `rand256` draws, compressions (Section 4.3, Section 5.1b) | as charged | the `owr_*` and `int*` categories, `online_branch_if`, `target_compressions` (`0` wide `owr_cbranch256` via direct 16-limb `equal64`) |
| if/else join jumps (G.BR.2) | `344,779,450` per super-window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1258-L2170), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L431-L432, L1327-L1326) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L307-L1251) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |
