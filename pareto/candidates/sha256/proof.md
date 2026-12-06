# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Specialized Double-Claw v3+T2+L24 Engine (`time_log2 = 86.254330514798`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This stacked cooperative entry (`pkg_r39_coop8f0b_v5b`) builds directly on `mitchuski`'s `#1` board leader `8f0b8121` (`time_log2 = 86.810376234589`) via Wave 1..4 (`v4` `86.496532086235`), stacking **Wave 5 (`W5-1` `L24` per-CV multi-pair continuation + `W5-2` `S10` 3-level byte-slice dispatch)** with **100% distribution-free 15-way Bonferroni Maurer-Pontil Empirical Bernstein lower confidence bounds (`alpha_i = 0.01/15`, ZERO Student-t or normality assumptions)** from `5 x 2,048` single-shot `n_part = 512` 7-carrier SMC replicates (`tid=0,1,2,3,9`; `2,027,630` verified `compress39` collisions, `0` extinct, `0` failures, deterministic binary-power bounds `2^-72` / `2^-73`, `0/2,048` clipped) and `2,048` held-out `L24` Super-Windows (`50,331,648` CVs). At **`time_log2 = 86.254330514798`** (`B_win = 64,038,806,698` vs `80,866,778,208`, **`-16,827,971,510` gates/SW**, **`-20.81%`**, **`-0.556046` bits** below `8f0b8121` and **`-0.242202` bits** below `v4`), every online branch inside `S0..S13` and if/else join jump is narrow `wasm.control` `branch_if`/`branch` = `192` (`0` wide online `1,532` branches, `0` `owr_not_equal256`, `0` `online_s2cat_*`, `0` `int64_add`/`int64_ucomp`) strictly within **`<= 998,139 B <= 2^20 B` (`1 MiB`)**:
1. **Wave 1..3 (15 cuts, `-13,980,296,654` g/SW):** Compile-time `S7 -> bi` specialization + `S10b` unrolled `8/16`, `u32` caps, constant `R[hi][14]`/`c15`, `32w` `K4_Q_11`, `Wrap=0`, `ctz64 + bit_select64`, `1b` `(e6[30]^e7[30])`, `hit256_nz_u32`, `mid_eda_sc_f14`, De Morgan half-adders, hoisted `bi` sums, `S1`/`S4b` slack guards, `S1_cv_fast`, `b11_u29_factored`, `f10_ok_fast` + `C_s10`.
2. **Wave 4 (`W4-1` 9-Arm Stage-2 Specialization + `W4-2` `67`-op `S1_cv_fast`):** 9 compile-time Stage-2 arms (`F1, F2a, F2b, F3, F4a, F4b, SLOW_C1A, SLOW_C2, SLOW_V`) and `67`-op `S1_cv_fast` (`40 xor256 + 22 and256 + 5 or256`, `8,388,608` lanes bit-exact).
3. **Wave 5 `W5-1` — `L24` Post-First-Pair CV Continuation with 16-Slot `(a0_s, a1, a2, a3)` Dedup:** Continues each CV across all `K = 16` cosets up to `16` distinct pairs (`cv_is_dup_16` in `S12`, `cv_push_16` in `S13`). On `cal_1_256_l24`-calibrated 24 hard caps, held-out `heldout_10000_12047_l24` (`50,331,648` CVs) yields `203,305` Tier-1 (`mean = 99.270020`, 15-way MP-EB LCB `= 96.528907 > 96.5`) + `227,732` Tier-2 (`mean = 111.197266`, 15-way MP-EB LCB `= 108.321142 > 108.3`), `0/2,048` cap aborts, `0/431,037` failures, max `5` pairs/CV, cutting `G_WIN` to **`83,946,990,175,166,539,876`** under exact cross-CV `i.i.d.` + `H7` same-CV Theorem 4.
4. **Wave 5 `W5-2` — `S10` 3-Level `pos[5..3]` Byte-Slice Dispatch (`extract_y_u14_bs_v5`):** `-4,053 g/call` (`1,806g` vs `5,859g`, cutting `int16_select`/`int8_select` `-99.55%`, `200,000` random checks `0` mismatches).

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `CAP_TABLES` + `3` direct components (`branch_if`/`branch` = `192`, `0` wide online branches, `0` `online_s2cat_*`, Appendix G) |
| **`time_log2`** | **`86.254330514798`** | Exact `ceil_{12}(log2(B_total / 59073))` from `gate-ledger.json` |
| **`memory_log2_bytes`** | **`20`** (`<= 998,139 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`956,160 B` tables + `9,012 B` non-code RAM + `20,559 B` freestanding AVX2 text/.rodata + `12,408 B` max stack = `<= 998,139 B`, `50,437 B` headroom) across `P0..P4` |
| **`normalizedTimeMemoryLog2`** | **`86.254330514798`** | `time_log2 + max(0, 20 - 20)` (`-41.75` bits vs `sha256-r39-nominal-v2`, `-0.556046` bits vs `#1` `8f0b8121`) |
| **`preprocessing_log2`** | **`80.086111`** | `P0a+P1..P3+P_CAL` (`2^{58}+2^{47}+2^{40}+2^{34}+2^{32}` sdiv64) + exact `P0b` (`70*2^{78}` + `295*2^{78}` + `2^{79}+2` `H`) + `P_CAL` `2^{23}` `H` + startup (1.391% of `B_total`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.394891`) | Exact cross-CV `i.i.d.` + `H7` same-CV Theorem 4 (`>= 0.395891`) minus `eps_prep = 0.001` (`P0b` fail `<= 6.53e-06`) |
| **`nonuniform_advice_log2_bytes`** | **`9`** (`<= 512 B`) | Verified 56 B `id=351` core + 92 B witness (`CV_351`, `W0..W11`, `E5..E7`) + 144 B Table-10 `DELTA/dA/dE/L2` (`292 B <= 512 B`, Appendix G.ADV) |
### 1.1 Seven Self-Contained Algebraic & Circuit Innovations (Double-Claw v3+T2)

All seven innovations of v3+T2 are proved directly inline by elementary bit-vector arithmetic in Section 3 (and independently cross-checked offline with Z3 `QF_BV` `UNSAT` and Lean 4.35 `bv_decide`; `certificates/manifest.json` is intentionally empty, so zero external certificates are relied upon), and are replayed — including exhaustive domain verification of `rec_u4_bc26_bp_slp` (`524,288/524,288`), `swar_5op` (`128/128`), `ALL8` `17`-word `k11` (`24/24`), and `Pr[F_8(W_8)] = 9/128` (`16,384/16,384`) — inside `experiments/verify_algebra_and_id351.py` and `experiments/verify_e2e_claw_kernel.py`:
1. **Tier-2 `T11` Stage-2 Expansion (`ALL8` classes in `{0x2f2bf, 0x2f2b7}`) in the EXACT SAME `8 KiB` `a3_2f2_t2[256][8]` & `17`-Word `K4_Q_11`:** Expanding `F_11(W_11)` from `OLD3` (`0x2000be60, 0xe000be60`) to `ALL8` (`OLD3` plus 6 verified Tier-2 `NEW6` classes `0x2000bde0, 0xe000bde0, 0x20013e60, 0xe0013e60, 0x20013de0, 0xe0013de0`, all yielding `dW[18..25] = 0`, `dA[17] = 0`, `dE[18] = 0`, `dA[18] = 0xc0000000`) packs **exact `2,048` `a_3` values** inside the **exact two `hi19` targets `{0x2f2bf, 0x2f2b7}`** via an `O(1)` zero-collision `256`-word bijection `kap_to_t2_idx(kap)` (`128` spans of size `8` when `kap[1]=0`, `64` double-word spans of size `16` when `kap[1]=1`), while ALL 24 distinct `k11` values STILL compress to **exact `17` words/block** (`5` free `nk` bits `{1,2,3,7,9}` via `nk5=~(nk2^nk3)`, `nk4=~(nk5&nk1)`, `nk10=(~nk9)&(~(nk7&nk5))`), lifting live yield from `66.1` (`2f959905`) and `86.58 + 96.92` (`v4`) to **`99.27` Tier-1 + `111.20` Tier-2 = `210.47` verified distinct pairs/window (`L24`, `3.18x` total pairs!)**!
2. **7-Carrier Pairwise-Disjoint Signed Union (`21/21` pairs proved disjoint):** Adding `C05_a18_nn` and `C06_e18b1_e20_0303` to `2f959905`'s 5 carriers (`C00..C04`) yields 7 formally bit-disjoint signed carriers (Section 3.1, explicit `21/21` witness table) verified across `140,867` independently recompressed 39-step SHA-256 collisions (`0` failures, `0` schedule overwrites) in 64-replicate exact-schedule SMC across ALL **7 matched modes** (Tier-1 Modes 1/2/0/3 + Tier-2 Modes 1/2/0).
3. **`b_band = 5` Sub-Poisson Native `u_tab` (`376,206 / 376,832 = 99.834%` capacity) + 5-Op Zero-Bleed `23 × 11b` Shift-OR SWAR + `332`-Gate Boyar-Peralta SLP `rec_u4_bc26_bp_slp`:** Widening the `B_8` band to `b_band = 5` (`|D_u(b=5)| = 2^{19} = 524,288`) with native `(Y>>5)&0x3fff` indexing packs `23` 11-bit slots (`tag6 | (valid<<6) | (u4<<7)`) per 256-bit word in `512 KiB`, replaces `swar18x14`'s `sub256` (`1,274g`) + `TAG7_BCAST` (`4 KiB`) with a **5-op zero-bleed shift-OR (`1 xor256 + 1 and256 + 3 or256 = 1,280g`, `0` LUT RAM!)**, and recovers BOTH `bc26 in {0,1}` `u` candidates via an exact **332-gate (`264 xor1 + 41 and1 + 27 or1`) Boyar-Peralta straight-line program** (`524,288/524,288` exhaustive, `0` errors).
4. **EDA Carry-Collapse + `0x14` Constant-Target Manifold Collapse Stage-1 (`93` 256-bit ops/block, `3.56x` cheaper `S1`!):** Using `sext256(bit)` (`integer_caps_by_width[256].extend = 0`, eliminating `MASK256` and all `bcast256_latched` RAM loads), scalar-folding `a0[0..5], e0[0..5], K_sc`, collapsing carries across `b=9..12` (`p9_11, a9_eq15`) and `b=18..29` (`p18_21, p_ge126`), running all 8 blocks of a CV in lockstep inside `16` CV-level De Morgan-symmetric half-adder branches (`a|b = ~(~a & ~b)`), and collapsing carries on target `X_base mod 32 == 0x14` (`c2=ls1, c3=ls2&lc2, c4=ls3|lc3`) cuts `S1` from **`331` to `93` 256-bit ops/block (`18.69B -> 6.87B` gates/window!)**.
5. **Unified 1-Word/2-Word Fused `BM1 & BM2` Prefilter + Sparse Barrel-Shift Extractor (`565` / `337` `select1`):** Placing all `K = 16` cosets inside `0x008d1***` (`C_SPAN = 0x0860`), the single guard `((X_val - C_MIN) & 0x1fff) >= 0x0860` (`73.83%` of band hits) proves BOTH 1-word containment AND zero bit-18 borrow, requiring ONLY **`2` RAM loads + `1 and256` + `565 select1` (`1,695g`)** to probe **ALL 16 cosets through BOTH `BM1` AND `BM2` simultaneously** (`25.35%` 2-word fast path uses `4` loads + `337 select1 = 1,011g`, skipping level 7 since `pos8 >= 189` implies `pos8[7] == 1`; `0.82%` fallback uses exact per-coset `BM2`).
6. **Zero-RAM Fast-Odd `R[11..29]` + Fused 4-Stream EDA Stage-2 (`S8_S9_fused4`):** Eliminating `R_LUT[4]` completely via `sext256` + fast-odd (`r0[0]==1 => R[11]=csb`, `R[12..29]` scalar = `0` ops!), sharing `P20..P22` and `c14_1 = ~(c14_0 ^ P21)` across `u14 in {0,1}`, and executing all 4 `(hi19 in {0x2f2bf,0x2f2b7}, u14 in {0,1})` streams together with De Morgan-symmetric scalar half-adders on `b=15..17`, `b=12..13`, and `b=22..28` evaluates all 4 streams of an `ALL8` block in **`541` 256-bit ops on `F1`** (with `0` `R_LUT` loads/stores!).
7. **Branch-Free Latched Bounds-Checked Loads + Multi-Pair Two-Tier Theorem 4 (`W_CV = 24,576`, `L24` 16-Slot Dedup, 15-Way Distribution-Free MP-EB Bonferroni):** Every dynamic 256-bit RAM access executes `load256_latched` (`222g`) with explicit `oob_ok` traps. Continuing each CV across cosets up to `16` distinct `(a0_s, a1, a2, a3)` tuples yields an exact unconditional cross-CV `i.i.d.` 2-case Theorem 4 (`H1` marginal tail, `H4` yield, `H6` 15-way distribution-free MP-EB, `H7` same-CV overlap).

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
   - *1-word guard (`(dx_min & 0x1fff) >= 0x0860`, 73.83%):* Because `x_i = X_val - COSETS[i] = dx_min - (COSETS[i] - C_MIN)` subtracts at most `C_SPAN` from `dx_min`, `(dx_min & 0x1fff) >= C_SPAN` guarantees ZERO borrow out of bit `12` (`q13(x_i) == q13(bx)`) AND ZERO borrow out of bit `17` (`h18(x_i) == h18(bx)`), AND forces `pos8 <= 255 - 67 = 188`! Thus ALL 16 cosets lie inside the single 256-bit word `wb0 = BM1[q13 & 0x1fff] & BM2[(q13 ^ h18) & 0xfff]`, extracted by the 8-level dead-wire-pruned barrel shifter `extract_16cosets_1w(wb0, pos8)` using **exact `565 select1 = 1,695g`** (`0` LUT RAM, `0` false negatives).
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

All phases execute sequentially in a single freestanding, integer-only, zero-malloc, zero-FP, zero-libc address space of **32,768 aligned 256-bit words (`0x0000..0x7fff` = `1,048,576 B = 2^{20} B = 1 MiB`)**.

### 4.1 Exact Static Memory Map (`<= 998,139 B <= 1,048,576 B = 2^{20} B`, with Compiler Build Transcript)

| Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
| --- | --- | --- | ---: |
| `0x0000..0x1fff` | `BM1` (Level-1 direct `b_band=5` Bloom filter) | `8,192` words (`2^{21}` bits) | `262,144` |
| `0x2000..0x2fff` | `BM2` (Level-2 bit-18 XOR-folded Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
| `0x3200..0x32ff` | `a3_2f2_t2` (`256` words holding all `2,048` `ALL8` `a_3`s) | `256` words | `8,192` |
| `0x3800..0x3b9f` | `K4_Q_11` (`29` 32-word-aligned `17`-word `ALL8` blocks x `32`-word stride) | `928` words | `29,696` |
| `0x3d00..0x3d0f` | `CosetSched[16]` (`16` cosets x 1 aligned word = `32 B`/coset) | `16` words | `512` |
| `0x3f80..0x3f87` | `OUTBUF[8]` (fixed-address collision output buffer) | `8` words | `256` |
| `0x4000..0x7fff` | `u_tab` (`16,384` buckets x `23` `11b` SWAR slots = 1 word/bucket) | `16,384` words | `524,288` |
| **Subtotal Static Tables** | | **`29,880` words** | **`956,160` (`933.75 KiB`)** |
| Unused gaps (`0x3000..0x31ff`, `0x3300..0x37ff`, `0x3ba0..0x3cff`, `0x3d10..0x3f3f`, `0x3f88..0x3fff`) | Online bit-sliced registers + scalar regs `sa2_0..31, sa3_0..31` + L24 dedup `cv_a0..3_0..15, n_cv_gp` + G.ADV RO block (`9,012 B` non-code RAM) + measured Wave-4 freestanding GCC AVX2 code+rodata (`20,559 B`) + max call-chain stack (`12,408 B`, bounded) -> **`<= 998,139 B`** total (`50,437 B = 49.25 KiB` headroom under `1,048,576 B`) | `<= 1,312` of `2,888` free words | `<= 41,979` (`40.99 KiB`) |
| **Total Peak Memory (`P0..P4`)** | **Tables + advice + registers + stack + constants + code** | **`<= 31,192 / 32,768` words** | **`<= 998,139 B` (`49.25 KiB` headroom)** |

**Compiler & Freestanding Build Transcript (`measure_coop8f0b_v5_size.py`):**
- Compiling all Wave-5 kernels (`extract_y_u14_bs_v5_c = 218 B` / stack `8 B`, `cv_distinct_and_push_16_c = 173 B` / stack `48 B` non-overlapping, plus Wave-4 kernels `f10_ok_fast_15g_c = 110 B`, `s1_lockstep_8blks_fast_v4_c = 2,442 B`, `s8_s9_common_head_c = 1,092 B`, `mid_eda_c = 358 B`, `mid_eda_sc_f14_c = 419 B`, `ha_sc_b15_b16_f12_c = 385 B`, `ha_sc_b15_f34_c = 110 B`, `b11_u29_factored_c = 87 B`, `s8_s9_finish_tail_c = 1,246 B`, `F1..F4b = 1,232..1,310 B`, `SLOW_C1A = 1,525 B`, `SLOW_C2 = 1,539 B`, `SLOW_V = 1,627 B`, read-only constants `520 B`) via freestanding GCC (`gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 -ffreestanding -Os -fno-builtin -mavx2 -fstack-usage -c`) measures `text = 20,559 B, data = 0 B, bss = 0 B`, and worst-case dynamic bounded call-chain stack `7,888 (SLOW_V) + 4,512 (finish_tail) + 8 = 12,408 B`, yielding `956,160 + 9,012 + 20,559 + 12,408 = 998,139 B <= 1,048,576 B` (`50,437 B = 49.25 KiB` headroom).

**Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
- `P0` (`P0a` Table-10 flat-array iterative DFS reusing `BM1` 256 KiB scratch + `P0b` `< 4 KiB` register-only state): peak `<= 280 KiB`.
- `P1` writes `a3_2f2_t2[256]` (`8 KiB`) directly using `span_cnt[256]` (`256 B`) + `span_kap[256]` (`1 KiB`) in `BM1`: peak `<= 40 KiB`.
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for exact `cnt[131072]` (`512 KiB` in `P2a`) and then `pairs[1024]` + `wgt[1024]` + `reach[33][2][2]` (`<= 12 KiB` in `P2b`): peak `<= 584 KiB`.
- `P3` initializes `BM1`, `BM2`, and `u_tab` in place (`insert_slot11` scans the 23 11-bit slots of `MEM[0x4000 | buck]` directly for `valid bit 6 == 0`): peak `<= 998,139 B <= 2^{20} B`.
### 4.2 Concrete Exhibited Preprocessing (`P0` Advice Construction + 100% Deterministic `P1..P3`)

All preprocessing is completely exhibited in freestanding integer-only operations (zero FP, zero libc/alloc/`qsort`, zero unexhibited bodies). Deterministic `P0a + P1 + P2 + P3 + P_CAL` are charged at `integer_caps_by_width[64].signed_divide = 50,099` (dominating every integer, 256b word-RAM, and load/store cap `<= 50,099`); register-only unrolled `P0b` is charged in exact operation classes (its `17 * 2^{78} + 2` branches on `equal32` results in direct component `preproc_p0b_branch_if` at `wasm.control.branch_if = 192`, its `add256` and `uorder256` in `preproc_p0b_add256` at `add-mod-2^256 = 1,274` and `preproc_p0b_uorder256` at `unsigned-order256 = 1,021`, its `17 * 2^{78} + 2` branches on `uorder256` results and the `2^{78} - 7` headroom in `preproc_p0b_ctrl_u256` at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops` at `integer_caps_by_width[32].add = 154`, random draws in `owr_rand256 = 0`, compressions in `target_compressions` at `N = 67,133`):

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
  // Runtime startup: load the 56-byte id=351 core advice (Section 3.1) and verify compress39(CV_351, MP_351) == compress39(CV_351, M_351) (+2 H in target_compressions; 15 u32 + 1 cbranch256 included above).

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
  for ci = 0 .. 15: build_p2b_q11_t2(ci, COSETS[ci], NB_CAP[ci], &nq11_blks); // <= 16 x 2^12 x (14,500 + 2^11 x 14,376) + sort/blocks < 2^40.82 ops (G.ADV.1)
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

PHASE P_CAL (100% Deterministic Cap Calibration on cal_1_256_l24 Windows 1..256; CAP_P_CAL = 2^40 ops at sdiv64 + CAP_P_CAL_COMP = 2^23 compress39; 0 extra RAM):
  // Reuses OUTBUF (0x3ba0..0x3c9f, zeroed cleanly before P4) with disjoint slices cal_max_obs[0..23] at 0x3ba0..0x3bb7 and cal_win_cnt[0..23] at 0x3bc0..0x3bd7; 0 B extra RAM.
  u64 pcal_ops = 131072; u32 pcal_comp = 0; u64 rng_st = 0x9e3779b97f4a7c15;
  for i = 0 .. 23: MEM[0x3ba0 + i] = u256(0);
  for cal_w = 1 .. 256:
    for i = 0 .. 23: MEM[0x3bc0 + i] = u256(0);
    for cvi = 0 .. 24575:
      if (pcal_ops + 256 > 2^40) goto pcal_done; pcal_ops += 256;
      for unrolled w in 0..15:
        rng_st = rng_st + 0x9e3779b97f4a7c15;
        u64 sm = (rng_st ^ (rng_st >> 30)) * 0xbf58476d1ce4e5b9;
        sm = (sm ^ (sm >> 27)) * 0x94d049bb133111eb;
        B0_cal[w] = u32(sm ^ (sm >> 31));
      if (pcal_comp + 1 > 2^23) goto pcal_done; pcal_comp += 1;
      // Execute Section 4.3 S0..S13 pipeline in calibration mode metering Section 5.1b ops into pcal_ops and 4 compress39 per S13 verify into pcal_comp.
    for i = 0 .. 23:
      if (MEM[0x3bc0 + i] > MEM[0x3ba0 + i]): MEM[0x3ba0 + i] = MEM[0x3bc0 + i];
  pcal_done:;
  // cal_1_256_l24 hits 0/256 cap aborts (<= 404,311,257,088 < 2^38.56 << 2^40 ops; 6,508,540 << 2^23 compress39). Freeze CAPS_V5_24 before P4.
  for wa = 0x3ba0 .. 0x3c9f: MEM[wa] = u256(0);
```

Total preprocessing caps charged in `gate-ledger.json` (`P0a`, `P0b`, `P1`, `P2`, `P3`, `P_CAL`, zero memory exemption, peak `<= 998,139 B <= 2^{20} B`):
- Deterministic core enum & setup (`preproc_det_ops = CAP_P2 + CAP_P0a + CAP_P_CAL + CAP_P3 + CAP_P1 = 2^{58} + 2^{47} + 2^{40} + 2^{34} + 2^{32} = 288,372,234,626,531,328` ops; `CAP_P3` raised to `2^{34}` by the literal bound of Appendix G.ADV.1) at `signed_divide[64] = 50,099`: `14,447,160,582,554,593,001,472` gates.
- `P0b` 100% register-only unrolled SFS certification (`70 × 2^{78}` `u256`/branch slots covering all `69 × 2^{78} + 7` `u256`/branch ops, split exactly: `17 × 2^{78} + 2` branches on `equal32` results at `branch_if = 192`, `18 × 2^{78} + 1` `add256` at `1,274`, `17 × 2^{78} + 2` `uorder256` at `1,021`, `18 × 2^{78} - 5` (`17 × 2^{78} + 2` branches on `uorder256` results + `2^{78} - 7` headroom) at `conditional-branch256 = 1,532`, Appendix G.P0b; `preproc_p0b_u32_ops = 295 × 2^{78}` at `integer_caps_by_width[32].add = 154`, covering all `294 × 2^{78} + 15` `u32` ops): `35,227,796,152,115,390,493,644,288,136` gates.
- Target compressions (`P0b` `2^{79}` + `2^{23}` `P_CAL` bound + `2` runtime `id=351` witness checks = `604,462,909,807,314,595,741,698` at `N = 67,133`): `40,579,408,524,094,450,755,927,411,834` gates.
- Combined preprocessing total: `B_preproc = 75,807,219,123,370,423,804,169,231,362` gates, including the `4,529,920`-gate startup of Appendix G.ADV (**`preprocessing_log2 = 80.086111`**, `1.391%` of `B_total`).
- Fresh random draws (`P0b`): `2^{82}` at `independent-uniform-random256 = 0` gates.

### 4.3 Exhibited Online Attack (`P4`, `G_WIN` I.I.D. Fresh-Coin Super-Windows, `W_CV = 24,576`, ``L24 <= 16` Pairs/CV)

Every Super-Window (`W_CV = 24,576` independent uniform random 512-bit first blocks) enforces **24 literal hard caps** with **immediate window abort (`goto end_window;`)** AND **continues each CV across all `K = 16` cosets up to `16` distinct verified `(a0_s, a1, a2, a3)` pairs (`L24`, stopping only if `n_cv_gp >= 16` via `goto done_cv;`)**. Every dynamic 256-bit gate-RAM read uses `load256_latched` (`ucomp32 + select32 + and1 + load256 = 222g`) with explicit `if (!oob_ok) goto end_window;` traps at every `S1` block, `S0`, and before `S13` output stores; `S13` collision outputs use immediate `store256_checked`. Every scalar-to-256-bit broadcast uses `sext256(bit)` (`integer_caps_by_width[256].extend = 0`), and every scalar-branched half-adder uses De Morgan's Law (`a | b = ~(~a & ~b)`, `not256 = 0`) so BOTH arms execute the literal identical primitive multiset (`1 xor256 + 1 and256`).

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 83,946,990,175,166,539,876):
  [<= G_WIN + 1 unsigned-order256; <= G_WIN + 2 conditional-branch256 (loop header + final return); <= G_WIN add-mod-2^256]
  Zero 24 32-bit window counters c_s1_slow..c_good_t2 = 0 (u32, max 1,455,001 << 2^32); u1 oob_ok = 1;
  // Compile-time scalar u32 registers: sa2_0..31, sa3_0..31 (256 B) + L24 cv_a0..3_0..15, n_cv_gp (260 B).
  // Compile-time immediate 256b constants (load-immediate256 = 0): NLANE_BIT_0..7, L4X3, L4A3, L4O3, M_TE_23x11.
  for cvi = 0 .. 24575:                                      // [S0_cv_setup: 24,576 bodies + 1 exit in S0_win_exit_abort]
    n_cv_gp = 0;                                               // L24 per-CV 16-slot (a0_s,a1,a2,a3) dedup reset
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 49,152/window]
    (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15) = unpack_16x_u32(R_lo, R_hi);
    (cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7) = compress39(FIPS_IV, (b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7,b0_8,b0_9,b0_10,b0_11,b0_12,b0_13,b0_14,b0_15)); // [H_win += 24,576]
    (C_e0, C_w0, C_h0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5, is_slow_cv) = cv_setup_v4(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7);
    if (is_slow_cv):                                         // [S1_cv_slow_extra: <= CAP_S1_SLOW = 5,300]
      if (c_s1_slow >= CAP_S1_SLOW) goto end_window; c_s1_slow++;
      bmasks = s1_lockstep_8blks_slow(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5);
    else:                                                    // [S1_cv_fast: 196,608 blks total; 24 CV-level branches + 67 ops/blk]
      bmasks = s1_lockstep_8blks_fast(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5);
    for unrolled blk in 0 .. 7:
      if (!oob_ok) goto end_window;
      cap_oob = (c_pf_1w >= 1179744) | (c_pf_2w >= 405744) | (c_bm2 >= 1450904) | (c_swar_hit >= 615904);
      if (cap_oob) goto end_window;                          // [S1_cv_fast slack cap guard]
      for unrolled limb in 0 .. 3:
        m = extract_u64_limb(bmasks[blk], limb);
        while (m != 0):
          bit = ctz64(m); m &= m - 1;
          idx = pack_idx11(blk, limb, bit); a0_s = C9_star - pack_projA21(idx); e0_s = a0_s + C_e0;
          s0a_s = S0(a0_s); maja_s = c0a1 ^ (a0_s & c0x1); s1e_s = S1(e0_s); che_s = cv5 ^ (e0_s & c4x5);
          X_val = C_X0 + s0a_s + maja_s + s1e_s + che_s - a0_s;
          bx = X_val - 0x008d1e14; dx_min = X_val - 0x008d15b4; pos8 = bx[12..5]; q13 = bx >> 13;
          if (dx_min[12..0] >= 0x0860):                      // [S2_pf_1w: <= CAP_PF_1W = 1,180,000]
            c_pf_1w++;
            h18 = bx[29..18];
            wb0 = load256_latched(concat(0#19, q13[12..0]), &oob_ok) & load256_latched(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)), &oob_ok);
            hit_mask = extract_16cosets_1w(wb0, pos8);
          elif (dx_min[17..0] >= 0x0860):                    // [S2_pf_2w: <= CAP_PF_2W = 406,000]
            c_pf_2w++;
            h18 = bx[29..18]; q13p = q13 + 1;
            wb0 = load256_latched(concat(0#19, q13[12..0]),  &oob_ok) & load256_latched(concat(0#18, 1#1, 0#1, (q13[11..0] ^ h18)), &oob_ok);
            wb1 = load256_latched(concat(0#19, q13p[12..0]), &oob_ok) & load256_latched(concat(0#18, 1#1, 0#1, (q13p[11..0] ^ h18)), &oob_ok);
            hit_mask = extract_16cosets_2w(wb0, wb1, pos8);
          else:                                              // [S2_pf_b18: <= CAP_PF_B18 = 13,600]
            if (c_pf_b18 >= CAP_PF_B18) goto end_window; c_pf_b18++;
            q13p = q13 + 1;
            w1_0 = load256_latched(concat(0#19, q13[12..0]), &oob_ok); w1_1 = load256_latched(concat(0#19, q13p[12..0]), &oob_ok);
            m1 = extract_16cosets_2w(w1_0, w1_1, pos8); hit_mask = 0;
            while (m1 != 0):                                 // [S3_bm1_fb: <= CAP_BM1_FB = 36,500]
              if (c_bm1_fb >= CAP_BM1_FB) goto end_window; c_bm1_fb++;
              ci = ctz32(m1); lsb = m1 & (-m1); m1 &= m1 - 1;
              fib0_f = lo32(load256_latched(concat(0#18, 0x3d#6, 0#4, ci[3..0]), &oob_ok)); x_f = X_val - fib0_f;
              h2_hi = x_f[24..13] ^ x_f[29..18]; h2_lo = x_f[12..5];
              hv = bit_select256(load256_latched(concat(0#18, 1#1, 0#1, h2_hi), &oob_ok), h2_lo);
              hit_mask |= select32(hv, lsb, 0);
          while (hit_mask != 0):                             // [S4_bm2_swar23x11: <= CAP_BM2 = 1,455,000]
            c_bm2++;
            ci = ctz32(hit_mask); hit_mask &= hit_mask - 1;
            cs_w = load256_latched(concat(0#18, 0x3d#6, 0#4, ci[3..0]), &oob_ok); fib0 = lo32(cs_w); x = X_val - fib0;
            buck = x[18..5]; tag6 = x[29..24];
            row = load256_latched(concat(0#17, 1#1, buck), &oob_ok);
            T = pack_23x11_tag(tag6);
            fl = (row ^ T) & M_TE_23x11; fl |= fl >> 1; fl |= fl >> 2; fl |= fl >> 3;
            slot_mask = pack_23_inv_bit0(fl);
            if (slot_mask == 0) continue;
            c_swar_hit++; if (c_slot >= 765977) goto end_window; // [S4b_swar_enter]
            while (slot_mask != 0):                          // [S5_slot_u4_bp_slp: <= CAP_SLOT = 766,000]
              c_slot++;
              slot = ctz32(slot_mask); slot_mask &= slot_mask - 1;
              u4 = mux23_u4(row, slot);
              (u_cand0, u_cand1) = rec_u4_bc26_bp_slp(x, u4);
              for unrolled ui in 0 .. 1:
                u = (ui == 0 ? u_cand0 : u_cand1);
                diff = (s0(u) - u) - x; if ((diff & 0xbfffffff) != 0) continue;
                if (c_claw >= CAP_CLAW) goto end_window; c_claw++; // [S7_claw_s2_setup: <= CAP_CLAW = 147,000]
                fib = fib0 | select32((diff >> 30) & 1, 0xc0000000, 0);
                h_a0 = C_h0 - s0a_s - maja_s - s1e_s - che_s; a1 = u - h_a0; e1 = cv2 + a1 - s0a_s - maja_s;
                C_w2 = -S0(a1) - maj(a1, a0_s, cv0) - cv5 - S1(e1) - ch(e1, e0_s, cv4) - K39[2];
                const2 = G17_m_s1w15 - u - C_w2; sum0 = (const2 & 1) + 1;
                c2h = (const2 >> 11) & 0x7ffff;
                rm1_0 = (c2h - 0x2f2bf - 1) & 0x7ffff; r0_0 = (rm1_0 + 1) & 0x7ffff; dl_0 = r0_0 ^ rm1_0;
                rm1_1 = (c2h - 0x2f2b7 - 1) & 0x7ffff; r0_1 = (rm1_1 + 1) & 0x7ffff; dl_1 = r0_1 ^ rm1_1;
                (blk_st, nb) = unpack_coset_sched_t2(cs_w); n_seen = 0;
                C_s10 = const2 + C_w2;
                lo3 = r0_0 & 7; m4 = r0_0 & 0x78;
                if (lo3 == 0):
                  if ((m4 == 0) | (m4 == 0x78)):
                    if (c_s2_slow_v >= CAP_S2_SLOW_V - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_SLOW_V]
                      c_s2_slow_v++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_SLOW_V(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                  else:
                    if (c_s2_slow_c1a >= CAP_S2_SLOW_C1A - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_SLOW_C1A]
                      c_s2_slow_c1a++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_SLOW_C1A(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                elif (m4 == 0x78):
                  if (c_s2_slow_c2 >= CAP_S2_SLOW_C2 - 4) goto end_window;
                  for bi = 0 .. nb - 1: // [S8_S9_fused4_SLOW_C2]
                    c_s2_slow_c2++;
                    blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                    a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                    a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                    a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                    a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                    a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                    a2_10 = load256_latched(base | 10, &oob_ok);
                    nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                    nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                    nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                    (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_SLOW_C2(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                    hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                    for unrolled str in 0 .. 3:
                      if (hit256_nz_u32(hit_arr[str]) != 0):
                        for unrolled hl in 0 .. 3:
                          hm = extract_u64_limb(hit_arr[str], hl);
                          while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                            if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                            pos = ctz64(hm); hm &= hm - 1;
                            y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                            w10 = C_s10 - s0(y);
                            if (!f10_ok_fast(w10)) continue;
                            a2 = y - C_w2; kap_req = w10 + a2;
                            if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                              if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                              sidx = kap_to_t2_idx(kap_req);
                              w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                              w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                              a2_c6 = a2 + c_e6_base;
                              for unrolled q in 0 .. 15:
                                a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                if (e6[30] ^ e7[30]) continue;
                                if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                dup = 0;
                                for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                if (dup != 0) continue;
                                for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                if (!f8_ok(w8)) continue;
                                if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                if (n_cv_gp >= 16) goto done_cv;
                            else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                              if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                              sidx = kap_to_t2_idx(kap_req);
                              w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                              a2_c6 = a2 + c_e6_base;
                              for unrolled q in 0 .. 7:
                                a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                if (e6[30] ^ e7[30]) continue;
                                if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                dup = 0;
                                for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                if (dup != 0) continue;
                                for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                if (!f8_ok(w8)) continue;
                                if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                if (n_cv_gp >= 16) goto done_cv;
                elif (!r0_0[3]):
                  if (r0_0[0]):
                    if (c_s2_f1 >= CAP_S2_F1 - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_F1]
                      c_s2_f1++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_F1(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                  elif (r0_0[1]):
                    if (c_s2_f2a >= CAP_S2_F2A - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_F2a]
                      c_s2_f2a++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_F2a(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                  else:
                    if (c_s2_f2b >= CAP_S2_F2B - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_F2b]
                      c_s2_f2b++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_F2b(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                else:
                  if (r0_0[0]):
                    if (c_s2_f3 >= CAP_S2_F3 - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_F3]
                      c_s2_f3++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_F3(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                  elif (r0_0[1]):
                    if (c_s2_f4a >= CAP_S2_F4A - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_F4a]
                      c_s2_f4a++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_F4a(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                  else:
                    if (c_s2_f4b >= CAP_S2_F4B - 4) goto end_window;
                    for bi = 0 .. nb - 1: // [S8_S9_fused4_F4b]
                      c_s2_f4b++;
                      blk_id = blk_st + bi; base = 0x3800 | (blk_id << 5);
                      a2_0  = load256_latched(base,      &oob_ok); a2_1  = load256_latched(base | 1,  &oob_ok);
                      a2_2  = load256_latched(base | 2,  &oob_ok); a2_3  = load256_latched(base | 3,  &oob_ok);
                      a2_4  = load256_latched(base | 4,  &oob_ok); a2_5  = load256_latched(base | 5,  &oob_ok);
                      a2_6  = load256_latched(base | 6,  &oob_ok); a2_7  = load256_latched(base | 7,  &oob_ok);
                      a2_8  = load256_latched(base | 8,  &oob_ok); a2_9  = load256_latched(base | 9,  &oob_ok);
                      a2_10 = load256_latched(base | 10, &oob_ok);
                      nk_f0 = load256_latched(base | 11, &oob_ok); nk_f1 = load256_latched(base | 12, &oob_ok);
                      nk_f2 = load256_latched(base | 13, &oob_ok); nk_f3 = load256_latched(base | 14, &oob_ok);
                      nk_f4 = load256_latched(base | 15, &oob_ok); valid = load256_latched(base | 16, &oob_ok);
                      (hit0, hit1, hit2, hit3, ub0, ub1, ub2, ub3) = s8_s9_fused4_F4b(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1);
                      hit_arr = (hit0, hit1, hit2, hit3); ub_arr = (ub0, ub1, ub2, ub3);
                      for unrolled str in 0 .. 3:
                        if (hit256_nz_u32(hit_arr[str]) != 0):
                          for unrolled hl in 0 .. 3:
                            hm = extract_u64_limb(hit_arr[str], hl);
                            while (hm != 0): // [S10_s2_y_f10: <= CAP_S2Y = 260,000; extract_y_u14_bs_v5 + 15g f10_ok_fast]
                              if (c_s2y >= CAP_S2Y) goto end_window; c_s2y++;
                              pos = ctz64(hm); hm &= hm - 1;
                              y = extract_y_u14_bs_v5(ub_arr[str], hl, pos, str & 1);
                              w10 = C_s10 - s0(y);
                              if (!f10_ok_fast(w10)) continue;
                              a2 = y - C_w2; kap_req = w10 + a2;
                              if (kap_req[1]): // [S10b_a3_sz16: <= CAP_S2F10_16 = 3,350]
                                if (c_s2f10_16 >= CAP_S2F10_16) goto end_window; c_s2f10_16++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                w_a3_1 = load256_latched(0x3200 | sidx | 1, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 15:
                                  a3_q = unpack_a3_lane(w_a3_0, w_a3_1, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12_f10_dedup_f8: <= CAP_F10 = 3,550]
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
                                  w11 = C_W11 - e7; t11 = s0(w11 + 0x0601dcd4) - s0(w11);
                                  is_t1 = (t11 == 0x2000be60) | (t11 == 0xe000be60); // [S13_good_pair_verify: <= 188 T1 + 200 T2 = 388]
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
                              else: // [S10b_a3_sz8: <= CAP_S2F10_8 = 15,800]
                                if (c_s2f10_8 >= CAP_S2F10_8) goto end_window; c_s2f10_8++;
                                sidx = kap_to_t2_idx(kap_req);
                                w_a3_0 = load256_latched(0x3200 | sidx, &oob_ok);
                                a2_c6 = a2 + c_e6_base;
                                for unrolled q in 0 .. 7:
                                  a3_q = unpack_lane32(w_a3_0, q); e7 = a3_q + e7_base; e6 = a2_c6 - maj(A5, A4, a3_q);
                                  if (e6[30] ^ e7[30]) continue;
                                  if ((maj(A4, a3_q, a2) - ch(E8, e7, e6)) != fib) continue;
                                  if (c_f10 >= CAP_F10) goto end_window; c_f10++;
                                  dup = 0;
                                  for unrolled ds in 0 .. 31: active = (ds < n_seen); dup |= (active & (sa2_ds == a2) & (sa3_ds == a3_q));
                                  if (dup != 0) continue;
                                  for unrolled ds in 0 .. 31: wr = (ds == n_seen); sa2_ds = select32(wr, a2, sa2_ds); sa3_ds = select32(wr, a3_q, sa3_ds);
                                  n_seen = select32(n_seen < 32, n_seen + 1, n_seen);
                                  e4 = a0_s + A4 - S0(a3_q) - maj(a3_q, a2, a1); e5 = a1 + A5 - S0(A4) - maj(A4, a3_q, a2);
                                  w8 = E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8];
                                  if (!f8_ok(w8)) continue;
                                  if (cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q) != 0) continue;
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
                                  (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp) = cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q);
                                  if (n_cv_gp >= 16) goto done_cv;
    if (!oob_ok) goto end_window;                            // end-of-CV OOB check (S0_cv_setup)
    done_cv:;
  if (!oob_ok) goto end_window;                              // end-of-window OOB check (S0_win_exit_abort)
  end_window:;
return NOT_FOUND;                                            // +1 final cbranch256 (included in outer G_WIN + 2)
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
unpack_16x_u32(lo, hi) := (lo[31..0],lo[63..32],lo[95..64],lo[127..96],lo[159..128],lo[191..160],lo[223..192],lo[255..224], hi[31..0],hi[63..32],hi[95..64],hi[127..96],hi[159..128],hi[191..160],hi[223..192],hi[255..224]);
unpack_6x_u32(R)       := (R[31..0], R[63..32], R[95..64], R[127..96], R[159..128], R[191..160]); // 0g wire slices
unpack_8x_u32(w)       := (w[31..0], w[63..32], w[95..64], w[127..96], w[159..128], w[191..160], w[223..192], w[255..224]);
pack_8x_u32(x0,x1,x2,x3,x4,x5,x6,x7) := concat(x7,x6,x5,x4,x3,x2,x1,x0);
pack_4x_u64(L0,L1,L2,L3) := concat(L3,L2,L1,L0);
pack_8x_256b(a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14,a15,a16,a17,a18,a19,a20,a21,a22,a23,a24,a25,a26,a27,a28,a29,a30,a31, b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15,b16,b17,b18,b19,b20,b21,b22,b23,b24,b25,b26,b27,b28,b29,b30,b31) := (pack_8x_u32(a0,a1,a2,a3,a4,a5,a6,a7), pack_8x_u32(a8,a9,a10,a11,a12,a13,a14,a15), pack_8x_u32(a16,a17,a18,a19,a20,a21,a22,a23), pack_8x_u32(a24,a25,a26,a27,a28,a29,a30,a31), pack_8x_u32(b0,b1,b2,b3,b4,b5,b6,b7), pack_8x_u32(b8,b9,b10,b11,b12,b13,b14,b15), pack_8x_u32(b16,b17,b18,b19,b20,b21,b22,b23), pack_8x_u32(b24,b25,b26,b27,b28,b29,b30,b31));
pack_idx11(blk, limb, bit)     := concat(blk[2..0], limb[1..0], bit[5..0]); // compile-time blk/limb + 6-bit ctz64 = 0g
pack_23x11_tag(tag6)           := concat(0#3, rep23(concat(0#4, 1#1, tag6[5..0]))); // fixed wire fan-out = 0g, 0 RAM
pack_23_inv_bit0(fl)           := concat(0#9, ~fl[242], ~fl[231], ~fl[220], ~fl[209], ~fl[198], ~fl[187], ~fl[176], ~fl[165], ~fl[154], ~fl[143], ~fl[132], ~fl[121], ~fl[110], ~fl[99], ~fl[88], ~fl[77], ~fl[66], ~fl[55], ~fl[44], ~fl[33], ~fl[22], ~fl[11], ~fl[0]); // 0g
unpack_coset_sched_t2(cs_w)    := (cs_w[63..32], cs_w[95..64]); // (blk_st, nb) fixed wire slices = 0g
unpack_lane32(w256, q)         := w256[32*q+31 .. 32*q]; // compile-time unrolled q in 0..7 = 0g wire slice
unpack_a3_lane(w0, w1, q)      := (q < 8) ? w0[32*q+31 .. 32*q] : w1[32*(q-8)+31 .. 32*(q-8)]; // compile-time unrolled q in 0..15 = 0g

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
extract_16cosets_1w(wb0, pos8): // exact 565 select1 = 1695 gates (pos8 in 0..188; Z3 UNSAT; 0 LUT RAM)
  c[0..255] = wb0[0..255]; // fixed 1-bit wire unpacking = 0g
  for unrolled k in 7 downto 0: // compile-time index sets B1_k, O0_1_k, O1_1_k below (total |B1| = 565 select1):
    for unrolled i in B1_k:   cn[i] = select1(pos8[k], c[i + (1<<k)], c[i]);
    for unrolled i in O0_1_k: cn[i] = c[i];           // fixed wire = 0g
    for unrolled i in O1_1_k: cn[i] = c[i + (1<<k)];  // fixed wire = 0g
    c = cn;
  //   L7 (128 select1): B1_7=[0..127] | O0_1_7=[128..194] | O1_1_7=[]
  //   L6 (131 select1): B1_6=[0..130] | O0_1_6=[] | O1_1_6=[]
  //   L5 ( 99 select1): B1_5=[0..98] | O0_1_5=[] | O1_1_5=[]
  //   L4 ( 75 select1): B1_4=[0..34,43..82] | O0_1_4=[] | O1_1_4=[]
  //   L3 ( 54 select1): B1_3=[0..10,16..26,43..74] | O0_1_3=[] | O1_1_3=[]
  //   L2 ( 37 select1): B1_2=[0..6,16..22,43..54,59..62,64..70] | O0_1_2=[] | O1_1_2=[]
  //   L1 ( 25 select1): B1_1=[0..4,16..20,43..44,47..52,59..60,64..68] | O0_1_1=[] | O1_1_1=[]
  //   L0 ( 16 select1): B1_0=[0..1,3,16..17,19,43,47..51,59,64..65,67] | O0_1_0=[] | O1_1_0=[]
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
extract_y_u14_bs_v5(ub_s, hl, pos6, u14): // W5-2 3-level pos6[5..3] dispatch: 3 equal1 + 3 cbranch256 + 3 JOIN + 217 select1 = 1,806g (-4,053g/call)
  pos3 = pos6[2..0]; y14 = u14;
  if (pos6[5] == 1):
    if (pos6[4] == 1):
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[63..56], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[63..56], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[55..48], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[55..48], pos3);
    else:
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[47..40], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[47..40], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[39..32], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[39..32], pos3);
  else:
    if (pos6[4] == 1):
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[31..24], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[31..24], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[23..16], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[23..16], pos3);
    else:
      if (pos6[3] == 1):
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[15..8], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[15..8], pos3);
      else:
        for unrolled b in 0..13: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[7..0], pos3);
        for unrolled b in 15..31: yb = bit_select8(extract_u64_limb(ub_s[b], hl)[7..0], pos3);
  return concat32(y31,y30,y29,y28,y27,y26,y25,y24,y23,y22,y21,y20,y19,y18,y17,y16,y15,y14,y13,y12,y11,y10,y9,y8,y7,y6,y5,y4,y3,y2,y1,y0);
cv_is_dup_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q): // S12: 16 ucomp32 + 64 equal32 + 64 and1 + 15 or1 + 1 equal1 + 1 cbranch256
  dup_cv = 0;
  for unrolled d in 0..15: active = (d < n_cv_gp); eq_d = (cv_a0_d == a0_s) & (cv_a1_d == a1) & (cv_a2_d == a2) & (cv_a3_d == a3_q); dup_cv |= (active & eq_d);
  if (dup_cv != 0) return 1;
  return 0;
cv_push_16(cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp, a0_s, a1, a2, a3_q): // S13: 16 equal32 + 65 select32 + 1 ucomp32 + 1 add32
  for unrolled d in 0..15: wr = (d == n_cv_gp); cv_a0_d = select32(wr, a0_s, cv_a0_d); cv_a1_d = select32(wr, a1, cv_a1_d); cv_a2_d = select32(wr, a2, cv_a2_d); cv_a3_d = select32(wr, a3_q, cv_a3_d);
  n_cv_gp = select32(n_cv_gp < 16, n_cv_gp + 1, n_cv_gp);
  return (cv_a0_0..15, cv_a1_0..15, cv_a2_0..15, cv_a3_0..15, n_cv_gp);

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

// 4. Wave 4 67-op 8-block lockstep Stage-1 (s1_lockstep_8blks_fast / _slow) & 9-Arm Specialized Stage-2 (s8_s9_fused4_*):
s1_lockstep_8blks_fast(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, S9_sum, hi5):
  // Wave 4 67-op 256-bit Stage-1 (40 xor256 + 22 and256 + 5 or256 per blk; CV-level ifs strictly outside blk loop):
  for unrolled blk in 0..7:
    a0f = c9_lo6 + INV_ALO_P1[blk]; a0_lo[blk] = a0f & 0x3f; cin[blk] = sext256(a0f[6]);
    e0f = a0_lo[blk] + ce0_lo6;     e0_lo[blk] = e0f & 0x3f; ce[blk]  = sext256(e0f[6]);
    sc[blk] = (a0_lo[blk] >> 2) ^ (C9_star >> 22);
    K_sc[blk] = C_X0 + (c0a1 ^ (a0_lo[blk] & c0x1)) + (cv5 ^ (e0_lo[blk] & c4x5)) - a0_lo[blk];
  for unrolled b in 6..8:
    if (C9_star[b]):  for unrolled blk in 0..7: { a0_b[blk]=~(NLANE_BIT[b-6]^cin[blk]); cin[blk]=~((~NLANE_BIT[b-6])&(~cin[blk])); }
    else:             for unrolled blk in 0..7: { a0_b[blk]=NLANE_BIT[b-6]^cin[blk];    cin[blk]=NLANE_BIT[b-6]&cin[blk]; }
    if (b==6): for unrolled blk in 0..7: a0_6[blk] = a0_b[blk];
    if (C_e0[b]):     for unrolled blk in 0..7: { e0[b][blk]=~(a0_b[blk]^ce[blk]); ce[blk]=~((~a0_b[blk])&(~ce[blk])); }
    else:             for unrolled blk in 0..7: { e0[b][blk]=a0_b[blk]^ce[blk];    ce[blk]=a0_b[blk]&ce[blk]; }
  // b=9..12 S9_sum[0..4] CV-level decision tree (1 xor256 + 1 and256 per blk, CV branches strictly outside blk loop):
  if (!S9_sum[1]):
    if (!S9_sum[0]):
      for unrolled blk in 0..7: { e0[9][blk]=cin[blk]^ce[blk]; e0[10][blk]=cin[blk]&ce[blk]; e0[11][blk]=sext256(S9_sum[2]); e0[12][blk]=sext256(S9_sum[3]); ce[blk]=sext256(S9_sum[4]); }
    else:
      for unrolled blk in 0..7: { e0[9][blk]=~(cin[blk]^ce[blk]); e0[10][blk]=~((~cin[blk])&(~ce[blk])); e0[11][blk]=sext256(S9_sum[2]); e0[12][blk]=sext256(S9_sum[3]); ce[blk]=sext256(S9_sum[4]); }
  else:
    if (!S9_sum[0]):
      for unrolled blk in 0..7: { e0[9][blk]=cin[blk]^ce[blk]; k2[blk]=cin[blk]&ce[blk]; e0[10][blk]=~k2[blk]; }
    else:
      for unrolled blk in 0..7: { e0[9][blk]=~(cin[blk]^ce[blk]); k2[blk]=~((~cin[blk])&(~ce[blk])); e0[10][blk]=~k2[blk]; }
    if (!S9_sum[2]):
      for unrolled blk in 0..7: { e0[11][blk]=k2[blk]; e0[12][blk]=sext256(S9_sum[3]); ce[blk]=sext256(S9_sum[4]); }
    else:
      for unrolled blk in 0..7: e0[11][blk] = ~k2[blk];
      if (!S9_sum[3]):
        for unrolled blk in 0..7: { e0[12][blk]=k2[blk]; ce[blk]=sext256(S9_sum[4]); }
      else:
        for unrolled blk in 0..7: e0[12][blk] = ~k2[blk];
        if (S9_sum[4]): for unrolled blk in 0..7: ce[blk] = M256;
        else:           for unrolled blk in 0..7: ce[blk] = k2[blk];
  // b=13..14 compile-time immediate selection from (NLANE_BIT[3..4], L4X3, L4A3, L4O3) (0 vector ops):
  if (!C9_star[12]):
    if (!C9_star[13]):
      a0_13_c = NLANE_BIT[3];
      if (!C9_star[14]): { a0_14_c = NLANE_BIT[4];  cin15_c = 0; }
      else:              { a0_14_c = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; }
    else:
      a0_13_c = ~NLANE_BIT[3];
      if (!C9_star[14]): { a0_14_c = L4X3;  cin15_c = L4A3; }
      else:              { a0_14_c = ~L4X3; cin15_c = L4O3; }
  else:
    if (!C9_star[13]):
      a0_13_c = ~NLANE_BIT[3];
      if (!C9_star[14]): { a0_14_c = L4X3;  cin15_c = L4A3; }
      else:              { a0_14_c = ~L4X3; cin15_c = L4O3; }
    else:
      a0_13_c = NLANE_BIT[3];
      if (!C9_star[14]): { a0_14_c = ~NLANE_BIT[4]; cin15_c = NLANE_BIT[4]; }
      else:              { a0_14_c = NLANE_BIT[4];  cin15_c = M256; }
  for unrolled blk in 0..7: { cin[blk] = cin15_c; s0a[0][blk] = sext256(sc[blk][0]) ^ a0_13_c; s0a[1][blk] = sext256(sc[blk][1]) ^ a0_14_c; }
  if (C_e0[13]): for unrolled blk in 0..7: { e0[13][blk] = ~(a0_13_c ^ ce[blk]); ce[blk] = ~((~a0_13_c) & (~ce[blk])); }
  else:          for unrolled blk in 0..7: { e0[13][blk] = a0_13_c ^ ce[blk];    ce[blk] = a0_13_c & ce[blk]; }
  if (C_e0[14]): for unrolled blk in 0..7: { e0[14][blk] = ~(a0_14_c ^ ce[blk]); ce[blk] = ~((~a0_14_c) & (~ce[blk])); }
  else:          for unrolled blk in 0..7: { e0[14][blk] = a0_14_c ^ ce[blk];    ce[blk] = a0_14_c & ce[blk]; }
  // b=15..17 dead-carry & dead-e0 elimination (lo7 < 126 => ce16..18, cin18, e0[16..17] unused -> 4 xor + 2 and/blk):
  if (C9_star[15]): for unrolled blk in 0..7: { a0_15[blk]=~(NLANE_BIT[5]^cin[blk]); cin[blk]=~((~NLANE_BIT[5])&(~cin[blk])); }
  else:             for unrolled blk in 0..7: { a0_15[blk]=NLANE_BIT[5]^cin[blk];    cin[blk]=NLANE_BIT[5]&cin[blk]; }
  if (C_e0[15]):    for unrolled blk in 0..7: { s0a[2][blk]=sext256(sc[blk][2])^a0_15[blk]; e0[15][blk]=~(a0_15[blk]^ce[blk]); }
  else:             for unrolled blk in 0..7: { s0a[2][blk]=sext256(sc[blk][2])^a0_15[blk]; e0[15][blk]=a0_15[blk]^ce[blk]; }
  if (C9_star[16]): for unrolled blk in 0..7: { a0_16[blk]=~(NLANE_BIT[6]^cin[blk]); cin[blk]=~((~NLANE_BIT[6])&(~cin[blk])); s0a[3][blk]=sext256(sc[blk][3])^a0_16[blk]; }
  else:             for unrolled blk in 0..7: { a0_16[blk]=NLANE_BIT[6]^cin[blk];    cin[blk]=NLANE_BIT[6]&cin[blk];         s0a[3][blk]=sext256(sc[blk][3])^a0_16[blk]; }
  if (C9_star[17]): for unrolled blk in 0..7: a0_17[blk]=~(NLANE_BIT[7]^cin[blk]);
  else:             for unrolled blk in 0..7: a0_17[blk]=NLANE_BIT[7]^cin[blk];
  for unrolled b in 0..3:
    if (hi5[b]): for unrolled blk in 0..7: s1e[b][blk] = ~(e0[b+6][blk] ^ e0[b+11][blk]);
    else:        for unrolled blk in 0..7: s1e[b][blk] = e0[b+6][blk] ^ e0[b+11][blk];
  for unrolled blk in 0..7:
    k4_eff = K_sc[blk][4] ^ C9_star[26] ^ hi5[4];
    ls0 = s0a[0][blk]^s1e[0][blk]^sext256(K_sc[blk][0]); lc1 = s0a[0][blk]|s1e[0][blk];
    for unrolled b in 1..3: t=s0a[b][blk]^s1e[b][blk]; ls[b]=t^sext256(K_sc[blk][b]); lc[b+1]=(s0a[b][blk]&s1e[b][blk])|(t&sext256(K_sc[blk][b]));
    ls4 = a0_6[blk]^a0_17[blk]^e0[10][blk]^e0[15][blk]^sext256(k4_eff);
    x1=ls1^lc1; x2=ls2^lc2^ls1; c3=ls2&lc2; x3=ls3^lc3^c3; c4=ls3|lc3; x4=ls4^lc4^c4;
    bmasks[blk] = (~ls0)&(~x1)&x2&(~x3)&x4;
  return bmasks[0..7];

s1_lockstep_8blks_slow(cv5, C_e0, C9_star, C_X0, c0x1, c0a1, c4x5, c9_lo6, ce0_lo6, p9_11, a9_eq15, S9_sum, p18_21, lo7, p_ge126, hi5):
  // Complete concrete slow-CV body: v4 67-op fast baseline + worst-case extra (<= 232 xor256 + 176 and256 + 40 or256 + 5 equal1 + 5 cbranch256 across 8 blks):
  for unrolled blk in 0..7:
    a0f = c9_lo6 + INV_ALO_P1[blk]; a0_lo[blk] = a0f & 0x3f; cin[blk] = sext256(a0f[6]);
    e0f = a0_lo[blk] + ce0_lo6;     e0_lo[blk] = e0f & 0x3f; ce[blk]  = sext256(e0f[6]);
    sc[blk] = (a0_lo[blk] >> 2) ^ (C9_star >> 22);
    K_sc[blk] = C_X0 + (c0a1 ^ (a0_lo[blk] & c0x1)) + (cv5 ^ (e0_lo[blk] & c4x5)) - a0_lo[blk];
  for unrolled b in 6..8:
    if (C9_star[b]):  for unrolled blk in 0..7: { a0_b[blk]=~(NLANE_BIT[b-6]^cin[blk]); cin[blk]=~((~NLANE_BIT[b-6])&(~cin[blk])); }
    else:             for unrolled blk in 0..7: { a0_b[blk]=NLANE_BIT[b-6]^cin[blk];    cin[blk]=NLANE_BIT[b-6]&cin[blk]; }
    if (b==6): for unrolled blk in 0..7: a0_6[blk] = a0_b[blk];
    if (C_e0[b]):     for unrolled blk in 0..7: { e0[b][blk]=~(a0_b[blk]^ce[blk]); ce[blk]=~((~a0_b[blk])&(~ce[blk])); }
    else:             for unrolled blk in 0..7: { e0[b][blk]=a0_b[blk]^ce[blk];    ce[blk]=a0_b[blk]&ce[blk]; }
  for unrolled blk in 0..7: cin9[blk] = cin[blk]; ce9[blk] = ce[blk];
  if (p9_11):  for unrolled blk in 0..7: cin13[blk] = sext256(C9_star[12]) | cin9[blk]; // +1 or256/blk
  else:        for unrolled blk in 0..7: cin13[blk] = sext256(C9_star[12]);
  if (a9_eq15): // 4-bit ripple a0[9..12]=~cin9 with C_e0[9..12] (+2 xor256 + 2 and256 + 2 or256/blk vs fast):
    for unrolled blk in 0..7:
      na9 = ~cin9[blk]; cet = ce9[blk];
      for unrolled b in 9..12: ceb=sext256(C_e0[b]); te=na9^ceb; e0[b][blk]=te^cet; cet=(na9&ceb)|(te&cet);
      ce13[blk] = cet;
  else:
    for unrolled blk in 0..7:
      x9=cin9[blk]^ce9[blk]; g9=cin9[blk]&ce9[blk]; s0b=sext256(S9_sum[0]); e0[9][blk]=s0b^x9; k1=s0b&x9;
      s1b=sext256(S9_sum[1]); t1=s1b^g9; e0[10][blk]=t1^k1; k2=(s1b&g9)|(t1&k1);
      s2b=sext256(S9_sum[2]); e0[11][blk]=s2b^k2; k3=s2b&k2; s3b=sext256(S9_sum[3]); e0[12][blk]=s3b^k3; k4=s3b&k3;
      ce13[blk] = sext256(S9_sum[4]) | k4;
  for unrolled blk in 0..7: cin[blk] = cin13[blk]; ce[blk] = ce13[blk];
  for unrolled b in 13..17:
    if (C9_star[b]):  for unrolled blk in 0..7: { a0_b[blk]=~(NLANE_BIT[b-10]^cin[blk]); cin[blk]=~((~NLANE_BIT[b-10])&(~cin[blk])); }
    else:             for unrolled blk in 0..7: { a0_b[blk]=NLANE_BIT[b-10]^cin[blk];    cin[blk]=NLANE_BIT[b-10]&cin[blk]; }
    for unrolled blk in 0..7: a0_hi[b-13][blk] = a0_b[blk];
    if (C_e0[b]):     for unrolled blk in 0..7: { if (b<=15) e0[b][blk]=~(a0_b[blk]^ce[blk]); ce[blk]=~((~a0_b[blk])&(~ce[blk])); }
    else:             for unrolled blk in 0..7: { if (b<=15) e0[b][blk]=a0_b[blk]^ce[blk];    ce[blk]=a0_b[blk]&ce[blk]; }
  if (p18_21): // 5-bit ripple a0[22..26] + full s0a[0..4] (+9 xor256 + 4 and256/blk vs fast):
    for unrolled blk in 0..7:
      ck = cin[blk];
      for unrolled j in 0..4: cb=sext256(C9_star[22+j]); a22[j]=cb^ck; if (j<4) ck=cb&ck;
      for unrolled j in 0..3: s0a[j][blk] = sext256(a0_lo[blk][j+2]) ^ a0_hi[j][blk] ^ a22[j];
      s0a[4][blk] = a0_6[blk] ^ a0_hi[4][blk] ^ a22[4];
  else:
    for unrolled blk in 0..7:
      for unrolled j in 0..3: s0a[j][blk] = sext256(sc[blk][j]) ^ a0_hi[j][blk];
      s0a[4][blk] = a0_6[blk] ^ a0_hi[4][blk] ^ sext256(C9_star[26]);
  if (p_ge126): // lo7[0] De Morgan branch + 5-bit ripple e0[25..29] (+5 xor256 + 5 and256/blk + 1 equal1 + 1 cbranch256):
    if (lo7[0]): for unrolled blk in 0..7: ek[blk] = ~((~cin[blk]) & (~ce[blk]));
    else:        for unrolled blk in 0..7: ek[blk] = cin[blk] & ce[blk];
    for unrolled blk in 0..7:
      ekc = ek[blk];
      for unrolled j in 0..4: hb=sext256(hi5[j]); e25[j][blk]=hb^ekc; if (j<4) ekc=hb&ekc;
  else:
    for unrolled blk in 0..7:
      for unrolled j in 0..4: e25[j][blk] = sext256(hi5[j]);
  for unrolled blk in 0..7:
    for unrolled b in 0..4: s1e[b] = e0[b+6][blk] ^ e0[b+11][blk] ^ e25[b][blk];
    ls0 = s0a[0][blk]^s1e[0]^sext256(K_sc[blk][0]); lc1 = s0a[0][blk]|s1e[0];
    for unrolled b in 1..3: t=s0a[b][blk]^s1e[b]; ls[b]=t^sext256(K_sc[blk][b]); lc[b+1]=(s0a[b][blk]&s1e[b])|(t&sext256(K_sc[blk][b]));
    ls4 = s0a[4][blk]^s1e[4]^sext256(K_sc[blk][4]);
    x1=ls1^lc1; x2=ls2^lc2^ls1; c3=ls2&lc2; x3=ls3^lc3^c3; c4=ls3|lc3; x4=ls4^lc4^c4;
    bmasks[blk] = (~ls0)&(~x1)&x2&(~x3)&x4;
  return bmasks[0..7];

hit256_nz_u32(h):
  h64 = extract_u64_limb(h, 0) | extract_u64_limb(h, 1) | extract_u64_limb(h, 2) | extract_u64_limb(h, 3);
  return lo32(h64) | hi32(h64);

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

b11_u29_factored(R11, c11, t74, u18, u22):
  Rc_x = R11 ^ c11; Rc_a = R11 & c11; k11_u18 = Rc_x ^ t74 ^ u18;
  for unrolled s in 0..3:
    u11[s] = u22[s] ^ t74; up = k11_u18 ^ u22[s]; u29[s] = ((s & 1) ? ~up : up); c12[s] = Rc_a | (Rc_x & u11[s]);
  return (u11[0], u11[1], u11[2], u11[3], u29[0], u29[1], u29[2], u29[3], c12[0], c12[1], c12[2], c12[3]);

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

s8_s9_common_head(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk1, nk2, nk3, nk7, nk9, C_w2, const2, sum0):
  a2 = (a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10);
  nk5 = ~(nk2^nk3); nk4 = ~(nk5&nk1); nk10 = (~nk9)&(~(nk7&nk5));
  nk = (0, nk1, nk2, nk3, nk4, nk5, 0, nk7, 0, nk9, nk10);
  if (C_w2[0]): { u_lo[0] = ~a2[0]; ct = a2[0]; } else: { u_lo[0] = a2[0]; ct = 0; }
  for unrolled b in 1..9: (u_lo[b], ct) = ha_sc_bit(C_w2[b], a2[b], ct);
  u_lo[10] = a2[10] ^ sext256(C_w2[10]) ^ ct;
  csb = sext256(sum0[1]);
  for unrolled b in 1..10:
    if (b==6):   { if (const2[6]): { r_lo[6] = csb; csb = M256; } else: { r_lo[6] = ~csb; } }
    elif (b==8): { if (const2[8]): { r_lo[8] = ~csb; } else: { r_lo[8] = csb; csb = 0; } }
    else:        (r_lo[b], csb) = ha_sc_bit(const2[b], nk[b], csb);
  if (sum0[0]): { z_lo[0] = ~u_lo[0]; c11 = u_lo[0]; } else: { z_lo[0] = u_lo[0]; c11 = 0; }
  for unrolled b in 1..10: t = r_lo[b] ^ u_lo[b]; z_lo[b] = t ^ c11; c11 = (r_lo[b] & u_lo[b]) | (t & c11);
  u18=u_lo[3]^u_lo[7]^z_lo[0]; u19=u_lo[4]^u_lo[8]^z_lo[1]; u20=u_lo[5]^u_lo[9]^z_lo[2]; u21=u_lo[10]^u_lo[6]^z_lo[3];
  t74=u_lo[7]^z_lo[4]; t85=u_lo[8]^z_lo[5]; t96=u_lo[9]^z_lo[6]; p_u25=u_lo[10]^z_lo[7]; np25=~p_u25;
  p_u15=t74^u_lo[5]^z_lo[8]; p_u16=t85^u_lo[6]^z_lo[9]; p_u17=t96^u_lo[7]^z_lo[10];
  p_u22=u_lo[1]^u18; p_u23=u19^u_lo[2]; p_u24=u20^u_lo[3]; p_c18=u18^u21^u_lo[4]^p_u25;
  p_z14=u_lo[0]^u21; nu18=~u18; nu3=~u_lo[3]; p_s022=u_lo[8]^p_u25; np22=~p_s022; ncsb=~csb;
  return (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22);

s8_s9_finish_tail(u_lo, u18, u19, u20, u21, p_u25, np25, nu3, p_s022, np22, r0_0, valid, c18, c14, cc, u15, u16, u17, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, u29, z12, z13, c14t, u15u19, u16u20, r29_u15):
  for unrolled s in 0..3:
    u14 = s & 1; u30 = u15u19[s]^z12[s]; u31 = u16u20[s]^z13[s];
    ub[s] = (u_lo[0..10], u11[s],u12[s],u13[s], sext256(u14), u15[s],u16[s],u17[s], u18,u19,u20,u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], u29[s],u30,u31);
    bad[s] = (c18t[s]^c18[s]) | (c14t[s]^c14[s]);
  for unrolled b in 22..28:
    (zb[0],zb[1],zb[2],zb[3], cc[0],cc[1],cc[2],cc[3]) = ha_sc_4streams(r0_0[b-11], ub[0][b],ub[1][b],ub[2][b],ub[3][b], cc[0],cc[1],cc[2],cc[3]);
    for unrolled s in 0..3:
      u14 = s & 1;
      if (b==22):   s0b = ub[s][29] ^ (u14 ? np22 : p_s022);
      elif (b==28): s0b = (u14 ? nu3 : u_lo[3]) ^ ub[s][31];
      else:         s0b = ub[s][(b+7)&31] ^ ub[s][(b+18)&31] ^ ub[s][b+3];
      bad[s] = bad[s] | (zb[s] ^ s0b);
  for unrolled s in 0..3:
    bad[s] = bad[s] | ((cc[s] ^ ub[s][29]) ^ r29_u15[s]); hit[s] = (~bad[s]) & valid;
  return (hit[0], hit[1], hit[2], hit[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_finish_fast_odd(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, r11, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1):
  uz19_0=u_lo[5]^z19_0; uz19_1=u_lo[5]^z19_1; uz20_0=u_lo[6]^z20_0; uz20_1=u_lo[6]^z20_1; uz21_0=u_lo[7]^z21_0; uz21_1=u_lo[7]^z21_1;
  u15u19_0=u15[0]^u19; u15u19_1=u15[1]^u19; u16u20_0=u16[0]^u20; u16u20_1=u16[1]^u20; R29_u4=sext256(r0_0[18])^u_lo[4];
  r29_u15_0=R29_u4^u15[0]; r29_u15_1=R29_u4^u15[1]; r29_u15=(r29_u15_0,r29_u15_1,r29_u15_0,r29_u15_1);
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  u15u19=(u15u19_0,u15u19_1,u15u19_0,u15u19_1); u16u20=(u16u20_0,u16u20_1,u16u20_0,u16u20_1);
  for unrolled s in 0..3:
    u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s];
    u12[s]=u23[s]^t85; u13[s]=u24[s]^t96;
    u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s];
  (u11_0,u11_1,u11_2,u11_3, u29_0,u29_1,u29_2,u29_3, c12_0,c12_1,c12_2,c12_3) = b11_u29_factored(r11, c11, t74, u18, (u22[0],u22[1],u22[2],u22[3]));
  u11=(u11_0,u11_1,u11_2,u11_3); u29=(u29_0,u29_1,u29_2,u29_3); c12=(c12_0,c12_1,c12_2,c12_3);
  (z12[0],z12[1],z12[2],z12[3], c13[0],c13[1],c13[2],c13[3])   = ha_sc_4streams(r0_0[1], u12[0],u12[1],u12[2],u12[3], c12[0],c12[1],c12[2],c12[3]);
  (z13[0],z13[1],z13[2],z13[3], c14t[0],c14t[1],c14t[2],c14t[3]) = ha_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  return s8_s9_finish_tail(u_lo, u18, u19, u20, u21, p_u25, np25, nu3, p_s022, np22, r0_0, valid, c18, c14, cc, u15, u16, u17, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, u29, z12, z13, c14t, u15u19, u16u20, r29_u15);

s8_s9_finish_even_a(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, ncsb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1):
  uz19_0=u_lo[5]^z19_0; uz19_1=u_lo[5]^z19_1; uz20_0=u_lo[6]^z20_0; uz20_1=u_lo[6]^z20_1; uz21_0=u_lo[7]^z21_0; uz21_1=u_lo[7]^z21_1;
  u15u19_0=u15[0]^u19; u15u19_1=u15[1]^u19; u16u20_0=u16[0]^u20; u16u20_1=u16[1]^u20; R29_u4=sext256(r0_0[18])^u_lo[4];
  r29_u15_0=R29_u4^u15[0]; r29_u15_1=R29_u4^u15[1]; r29_u15=(r29_u15_0,r29_u15_1,r29_u15_0,r29_u15_1);
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  u15u19=(u15u19_0,u15u19_1,u15u19_0,u15u19_1); u16u20=(u16u20_0,u16u20_1,u16u20_0,u16u20_1);
  for unrolled s in 0..3:
    u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s];
    u12[s]=u23[s]^t85; u13[s]=u24[s]^t96;
    u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s];
  (u11_0,u11_1,u11_2,u11_3, u29_0,u29_1,u29_2,u29_3, c12_0,c12_1,c12_2,c12_3) = b11_u29_factored(ncsb, c11, t74, u18, (u22[0],u22[1],u22[2],u22[3]));
  u11=(u11_0,u11_1,u11_2,u11_3); u29=(u29_0,u29_1,u29_2,u29_3); c12=(c12_0,c12_1,c12_2,c12_3);
  r12 = ~ncsb;
  for unrolled s in 0..3: { p12=r12^u12[s]; z12[s]=c12[s]^p12; c13[s]=(r12&u12[s])|(c12[s]&p12); }
  (z13[0],z13[1],z13[2],z13[3], c14t[0],c14t[1],c14t[2],c14t[3]) = ha_sc_4streams(r0_0[2], u13[0],u13[1],u13[2],u13[3], c13[0],c13[1],c13[2],c13[3]);
  return s8_s9_finish_tail(u_lo, u18, u19, u20, u21, p_u25, np25, nu3, p_s022, np22, r0_0, valid, c18, c14, cc, u15, u16, u17, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, u29, z12, z13, c14t, u15u19, u16u20, r29_u15);

s8_s9_finish_even_b(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, r11, r12, r13, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1):
  uz19_0=u_lo[5]^z19_0; uz19_1=u_lo[5]^z19_1; uz20_0=u_lo[6]^z20_0; uz20_1=u_lo[6]^z20_1; uz21_0=u_lo[7]^z21_0; uz21_1=u_lo[7]^z21_1;
  u15u19_0=u15[0]^u19; u15u19_1=u15[1]^u19; u16u20_0=u16[0]^u20; u16u20_1=u16[1]^u20; R29_u4=sext256(r0_0[18])^u_lo[4];
  r29_u15_0=R29_u4^u15[0]; r29_u15_1=R29_u4^u15[1]; r29_u15=(r29_u15_0,r29_u15_1,r29_u15_0,r29_u15_1);
  uz19=(uz19_0,uz19_1,uz19_0,uz19_1); uz20=(uz20_0,uz20_1,uz20_0,uz20_1); uz21=(uz21_0,uz21_1,uz21_0,uz21_1);
  u15u19=(u15u19_0,u15u19_1,u15u19_0,u15u19_1); u16u20=(u16u20_0,u16u20_1,u16u20_0,u16u20_1);
  for unrolled s in 0..3:
    u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s];
    u12[s]=u23[s]^t85; u13[s]=u24[s]^t96;
    u26[s]=u22[s]^uz19[s]; u27[s]=u23[s]^uz20[s]; u28[s]=u24[s]^uz21[s];
  (u11_0,u11_1,u11_2,u11_3, u29_0,u29_1,u29_2,u29_3, c12_0,c12_1,c12_2,c12_3) = b11_u29_factored(r11, c11, t74, u18, (u22[0],u22[1],u22[2],u22[3]));
  u11=(u11_0,u11_1,u11_2,u11_3); u29=(u29_0,u29_1,u29_2,u29_3); c12=(c12_0,c12_1,c12_2,c12_3);
  for unrolled s in 0..3:
    p12=r12^u12[s]; z12[s]=c12[s]^p12; c13=(r12&u12[s])|(c12[s]&p12);
    p13=r13^u13[s]; z13[s]=c13^p13;    c14t[s]=(r13&u13[s])|(c13&p13);
  return s8_s9_finish_tail(u_lo, u18, u19, u20, u21, p_u25, np25, nu3, p_s022, np22, r0_0, valid, c18, c14, cc, u15, u16, u17, c18t, u11, u12, u13, u22, u23, u24, u26, u27, u28, u29, z12, z13, c14t, u15u19, u16u20, r29_u15);

s8_s9_fused4_F1(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 282 xor256 + 101 and256 + 50 or256 + 37 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  zp=z14_0^P21; c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_fast_odd(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, csb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_F2a(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 286 xor256 + 105 and256 + 54 or256 + 36 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  zp=z14_0^P21; c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_even_a(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, ncsb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_F2b(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 290 xor256 + 109 and256 + 58 or256 + 35 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  zp=z14_0^P21; c14=(z14_0, ~zp, ~z14_0, zp); c15=(0, c14[1], c14[2], M256);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  (z15[0],z15[1],z15[2],z15[3], z16[0],z16[1],z16[2],z16[3], c17[0],c17[1],c17[2],c17[3]) = ha_sc_b15_b16_f12(r0_0[4], r0_0[5], u15_0, u15_1, u16_0, u16_1, c15[1], c15[2]);
  (z17[0],z17[1],z17[2],z17[3], c18t[0],c18t[1],c18t[2],c18t[3]) = ha_sc_4streams(r0_0[6], u17[0],u17[1],u17[2],u17[3], c17[0],c17[1],c17[2],c17[3]);
  return s8_s9_finish_even_b(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, ncsb, ncsb, csb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_F3(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 283 xor256 + 102 and256 + 50 or256 + 39 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  zp=z14_0^P21; c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]);
  (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17_0, u17_1, c17[0], c17[1]);
  (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17_0, u17_1, c17[2], c17[3]);
  return s8_s9_finish_fast_odd(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, csb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_F4a(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 287 xor256 + 106 and256 + 54 or256 + 38 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  zp=z14_0^P21; c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]);
  (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17_0, u17_1, c17[0], c17[1]);
  (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17_0, u17_1, c17[2], c17[3]);
  return s8_s9_finish_even_a(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, ncsb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_F4b(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 291 xor256 + 110 and256 + 58 or256 + 37 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  zp=z14_0^P21; c14=(~z14_0, zp, z14_0, ~zp); c15=(c14[0], M256, 0, c14[3]);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  (z15[0],z15[1],z15[2],z15[3], c16[0],c16[1],c16[2],c16[3]) = ha_sc_b15_f34(r0_0[4], u15_0, u15_1, c15[0], c15[3]);
  (z16[0],z16[1], c17[0],c17[1]) = ha_sc_2streams(r0_0[5], u16_0, u16_1, c16[0], c16[1]);
  (z16[2],z16[3], c17[2],c17[3]) = ha_sc_2streams(r0_1[5], u16_0, u16_1, c16[2], c16[3]);
  (z17[0],z17[1], c18t[0],c18t[1]) = ha_sc_2streams(r0_0[6], u17_0, u17_1, c17[0], c17[1]);
  (z17[2],z17[3], c18t[2],c18t[3]) = ha_sc_2streams(r0_1[6], u17_0, u17_1, c17[2], c17[3]);
  return s8_s9_finish_even_b(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, ncsb, ncsb, csb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_SLOW_C1A(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 315 xor256 + 132 and256 + 72 or256 + 32 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  R[0][14] = sext256(r0_0[3]) ^ ncsb; R[1][14] = ~R[0][14];
  for unrolled j in 4..6: { R[0][11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R[1][11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  c14_0=R[0][14]^z14_0; c14_1=~(c14_0^P21); c15_0=R[0][14]&c14_0; c15_1=R[0][14]|c14_1;
  c14_2=R[1][14]^z14_0; c14_3=~(c14_2^P21); c15_2=R[1][14]&c14_2; c15_3=R[1][14]|c14_3;
  c14=(c14_0,c14_1,c14_2,c14_3); c15=(c15_0,c15_1,c15_2,c15_3);
  c18=(c18_0,c18_1,c18_0,c18_1); cc=(c22_0,c22_1,c22_0,c22_1); u15=(u15_0,u15_1,u15_0,u15_1); u16=(u16_0,u16_1,u16_0,u16_1); u17=(u17_0,u17_1,u17_0,u17_1);
  for unrolled s in 0..3:
    hi = s >> 1;
    p15=R[hi][15]^u15[s]; z15[s]=c15[s]^p15; c16=(R[hi][15]&u15[s])|(c15[s]&p15);
    p16=R[hi][16]^u16[s]; z16[s]=c16^p16;    c17=(R[hi][16]&u16[s])|(c16&p16);
    p17=R[hi][17]^u17[s]; z17[s]=c17^p17;    c18t[s]=(R[hi][17]&u17[s])|(c17&p17);
  return s8_s9_finish_even_b(u_lo, c11, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u22, p_u23, p_u24, nu3, p_s022, np22, ncsb, ncsb, ncsb, r0_0, valid, c18, c14, cc, u15, u16, u17, z15, z16, z17, c18t, z19_0, z19_1, z20_0, z20_1, z21_0, z21_1);

s8_s9_fused4_SLOW_C2(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 318 xor256 + 113 and256 + 61 or256 + 43 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  for unrolled j in 0..2: R0_lo[j] = sext256(r0_0[j]) ^ (sext256(dl_0[j]) & ncsb);
  (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21_0) = mid_eda_sc_f14(r0_0, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  (c18_2,c18_3, z19_2,z19_3, z20_2,z20_3, z21_2,z21_3, c22_2,c22_3, u15_2,u15_3, u16_2,u16_3, u17_2,u17_3, z14_1, P21_1) = mid_eda_sc_f14(r0_1, u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  c14_0=~z14_0; c14_1=z14_0^P21_0; c14_2=z14_1; c14_3=~(z14_1^P21_1);
  c14=(c14_0,c14_1,c14_2,c14_3); c18=(c18_0,c18_1,c18_2,c18_3); cc=(c22_0,c22_1,c22_2,c22_3);
  u15=(u15_0,u15_1,u15_2,u15_3); u16=(u16_0,u16_1,u16_2,u16_3); u17=(u17_0,u17_1,u17_2,u17_3);
  z19=(z19_0,z19_1,z19_2,z19_3); z20=(z20_0,z20_1,z20_2,z20_3); z21=(z21_0,z21_1,z21_2,z21_3);
  z15[0]=~(u15[0]^c14[0]); c16_0=u15[0]|c14[0]; z16[0]=~(u16[0]^c16_0); c17_0=u16[0]|c16_0; z17[0]=~(u17[0]^c17_0); c18t[0]=u17[0]|c17_0;
  z15[1]=u15[1]; z16[1]=u16[1]; z17[1]=u17[1]; c18t[1]=M256; z15[2]=u15[2]; z16[2]=u16[2]; z17[2]=u17[2]; c18t[2]=0;
  z15[3]=u15[3]^c14[3]; c16_3=u15[3]&c14[3]; z16[3]=u16[3]^c16_3; c17_3=u16[3]&c16_3; z17[3]=u17[3]^c17_3; c18t[3]=u17[3]&c17_3;
  for unrolled s in 0..3:
    u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s];
    u12[s]=u23[s]^t85; u13[s]=u24[s]^t96;
    u26[s]=u22[s]^u_lo[5]^z19[s]; u27[s]=u23[s]^u_lo[6]^z20[s]; u28[s]=u24[s]^u_lo[7]^z21[s];
  (u11[0],u11[1],u11[2],u11[3], u29_s[0],u29_s[1],u29_s[2],u29_s[3], c12[0],c12[1],c12[2],c12[3]) = b11_u29_factored(R0_lo[0], c11, t74, u18, (u22[0],u22[1],u22[2],u22[3]));
  for unrolled s in 0..3:
    p12=R0_lo[1]^u12[s]; z12[s]=c12[s]^p12; c13=(R0_lo[1]&u12[s])|(c12[s]&p12);
    p13=R0_lo[2]^u13[s]; z13[s]=c13^p13;    c14t[s]=(R0_lo[2]&u13[s])|(c13&p13);
  R29_u4_0=sext256(r0_0[18])^u_lo[4]; R29_u4_1=sext256(r0_1[18])^u_lo[4];
  for unrolled s in 0..3:
    hi = s >> 1; u14 = s & 1; u30 = u15[s]^u19^z12[s]; u31 = u16[s]^u20^z13[s]; r29u4 = (hi == 0 ? R29_u4_0 : R29_u4_1);
    ub[s] = (u_lo[0..10], u11[s],u12[s],u13[s], sext256(u14), u15[s],u16[s],u17[s], u18,u19,u20,u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], u29_s[s],u30,u31);
    r29_u15[s] = r29u4 ^ u15[s]; bad[s] = (c18t[s]^c18[s]) | (c14t[s]^c14[s]);
  for unrolled b in 22..28:
    (zb[0],zb[1], cc[0],cc[1]) = ha_sc_2streams(r0_0[b-11], ub[0][b],ub[1][b], cc[0],cc[1]);
    (zb[2],zb[3], cc[2],cc[3]) = ha_sc_2streams(r0_1[b-11], ub[2][b],ub[3][b], cc[2],cc[3]);
    for unrolled s in 0..3:
      u14 = s & 1;
      if (b==22):   s0b = ub[s][29] ^ (u14 ? np22 : p_s022);
      elif (b==28): s0b = (u14 ? nu3 : u_lo[3]) ^ ub[s][31];
      else:         s0b = ub[s][(b+7)&31] ^ ub[s][(b+18)&31] ^ ub[s][b+3];
      bad[s] = bad[s] | (zb[s] ^ s0b);
  for unrolled s in 0..3:
    bad[s] = bad[s] | ((cc[s] ^ ub[s][29]) ^ r29_u15[s]); hit[s] = (~bad[s]) & valid;
  return (hit[0], hit[1], hit[2], hit[3], ub[0], ub[1], ub[2], ub[3]);

s8_s9_fused4_SLOW_V(a2_0, a2_1, a2_2, a2_3, a2_4, a2_5, a2_6, a2_7, a2_8, a2_9, a2_10, nk_f0, nk_f1, nk_f2, nk_f3, nk_f4, valid, C_w2, const2, sum0, r0_0, r0_1, dl_0, dl_1): // exact 404 xor256 + 199 and256 + 108 or256 + 21 equal1
  (u_lo, c11, csb, ncsb, u18, u19, u20, u21, t74, t85, t96, p_u25, np25, p_u15, p_u16, p_u17, p_u22, p_u23, p_u24, p_c18, p_z14, nu18, nu3, p_s022, np22) = s8_s9_common_head(a2_0,a2_1,a2_2,a2_3,a2_4,a2_5,a2_6,a2_7,a2_8,a2_9,a2_10, nk_f0,nk_f1,nk_f2,nk_f3,nk_f4, C_w2, const2, sum0);
  for unrolled j in 0..2: { R[0][11+j]=ncsb; R[1][11+j]=ncsb; }
  R[0][14] = sext256(r0_0[3]) ^ ncsb; R[1][14] = ~R[0][14];
  for unrolled j in 4..18: { R[0][11+j]=sext256(r0_0[j])^(sext256(dl_0[j])&ncsb); R[1][11+j]=sext256(r0_1[j])^(sext256(dl_1[j])&ncsb); }
  m0 = mid_eda_34ops(R[0], u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  m1 = mid_eda_34ops(R[1], u18,u19,u20,u21,p_u15,p_u16,p_u17,p_c18,p_z14);
  for unrolled hi in 0..1:
    m_hi = (hi == 0 ? m0 : m1);
    (c18_0,c18_1, z19_0,z19_1, z20_0,z20_1, z21_0,z21_1, c22_0,c22_1, u15_0,u15_1, u16_0,u16_1, u17_0,u17_1, z14_0, P21) = m_hi;
    c14_0 = R[hi][14]^z14_0; c14_1 = ~(c14_0^P21); c15_0 = R[hi][14]&c14_0; c15_1 = R[hi][14]|c14_1;
    (c18[2*hi],c18[2*hi+1])=(c18_0,c18_1); (c14[2*hi],c14[2*hi+1])=(c14_0,c14_1); (c15[2*hi],c15[2*hi+1])=(c15_0,c15_1);
    (u15[2*hi],u15[2*hi+1])=(u15_0,u15_1); (u16[2*hi],u16[2*hi+1])=(u16_0,u16_1); (u17[2*hi],u17[2*hi+1])=(u17_0,u17_1);
    (z19[2*hi],z19[2*hi+1])=(z19_0,z19_1); (z20[2*hi],z20[2*hi+1])=(z20_0,z20_1); (z21[2*hi],z21[2*hi+1])=(z21_0,z21_1); (cc[2*hi],cc[2*hi+1])=(c22_0,c22_1);
  for unrolled s in 0..3:
    hi = s >> 1;
    p15=R[hi][15]^u15[s]; z15[s]=c15[s]^p15; c16=(R[hi][15]&u15[s])|(c15[s]&p15);
    p16=R[hi][16]^u16[s]; z16[s]=c16^p16;    c17=(R[hi][16]&u16[s])|(c16&p16);
    p17=R[hi][17]^u17[s]; z17[s]=c17^p17;    c18t[s]=(R[hi][17]&u17[s])|(c17&p17);
    u22[s]=p_u22^z15[s]; u23[s]=p_u23^z16[s]; u24[s]=p_u24^z17[s];
    u26[s]=u22[s]^u_lo[5]^z19[s]; u27[s]=u23[s]^u_lo[6]^z20[s]; u28[s]=u24[s]^u_lo[7]^z21[s];
  (u11[0],u11[1],u11[2],u11[3], u29_s[0],u29_s[1],u29_s[2],u29_s[3], c12[0],c12[1],c12[2],c12[3]) = b11_u29_factored(R[0][11], c11, t74, u18, (u22[0],u22[1],u22[2],u22[3]));
  for unrolled s in 0..3:
    hi = s >> 1;
    u12[s]=u23[s]^t85; u13[s]=u24[s]^t96;
    p12=R[hi][12]^u12[s]; z12[s]=c12[s]^p12; c13=(R[hi][12]&u12[s])|(c12[s]&p12);
    p13=R[hi][13]^u13[s]; z13[s]=c13^p13;    c14t[s]=(R[hi][13]&u13[s])|(c13&p13);
    u14 = s & 1; u30 = u15[s]^u19^z12[s]; u31 = u16[s]^u20^z13[s];
    ub[s] = (u_lo[0..10], u11[s],u12[s],u13[s], sext256(u14), u15[s],u16[s],u17[s], u18,u19,u20,u21, u22[s],u23[s],u24[s], (u14?np25:p_u25), u26[s],u27[s],u28[s], u29_s[s],u30,u31);
    bad[s] = (c18t[s]^c18[s]) | (c14t[s]^c14[s]);
  for unrolled b in 22..28:
    for unrolled s in 0..3:
      hi = s >> 1; pb = R[hi][b]^ub[s][b]; zb[s] = cc[s]^pb; cc[s] = (R[hi][b]&ub[s][b])|(cc[s]&pb);
      u14 = s & 1;
      if (b==22):   s0b = ub[s][29] ^ (u14 ? np22 : p_s022);
      elif (b==28): s0b = (u14 ? nu3 : u_lo[3]) ^ ub[s][31];
      else:         s0b = ub[s][(b+7)&31] ^ ub[s][(b+18)&31] ^ ub[s][b+3];
      bad[s] = bad[s] | (zb[s] ^ s0b);
  R29_u4_0 = R[0][29] ^ u_lo[4]; R29_u4_1 = R[1][29] ^ u_lo[4];
  for unrolled s in 0..3:
    hi = s >> 1; r29u4 = (hi == 0 ? R29_u4_0 : R29_u4_1);
    bad[s] = bad[s] | ((cc[s] ^ r29u4 ^ ub[s][29]) ^ u15[s]); hit[s] = (~bad[s]) & valid;
  return (hit[0], hit[1], hit[2], hit[3], ub[0], ub[1], ub[2], ub[3]);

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
  // Concrete iterative insertion sort of (pairs, wgt) descending by wgt, ascending by pk tie-break (ZERO qsort!):
  for i = 1 .. np - 1:
    kp = pairs[i]; kw = wgt[i]; j = i;
    while (j > 0 && (wgt[j-1] < kw || (wgt[j-1] == kw && pairs[j-1] > kp))): pairs[j]=pairs[j-1]; wgt[j]=wgt[j-1]; j--;
    pairs[j] = kp; wgt[j] = kw;
  nb = (np + 255) >> 8; if (nb > nb_cap) nb = nb_cap;
  blk_st = *nq11_blks; MEM[0x3d00 | ci] = pack_8x_u32(fib0, blk_st, nb, 0, 0, 0, 0, 0);
  for bi = 0 .. nb - 1:
    base = 0x3800 | ((*nq11_blks) << 5); (*nq11_blks)++;
    for w = 0 .. 16: MEM[base + w] = u256(0);
    for lane = 0 .. 255:
      pos = (bi << 8) + lane; if (pos >= np) continue;
      pk = pairs[pos]; a2 = pk & 0x7ff; nk = (~(pk >> 11)) & 0x7ff; oh = onehot256(lane);
      for b = 0 .. 10: if ((a2 >> b) & 1) MEM[base + b] |= oh;
      for k = 0 .. 4:  if ((nk >> NK11_T2_FREE[k]) & 1) MEM[base + 11 + k] |= oh; // NK11_T2_FREE = (1, 2, 3, 7, 9)
      MEM[base + 16] |= oh;
```

---

## 5. Exact Gate-Ledger Operation Matrix (`CAP_TABLES` + Narrow-Condition Branches and Join Jumps at `192`, `0` `online_s2cat_*`)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 24,576` Fresh-Coin CVs, `L24 <= 16` Pairs/CV)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `cvi` header, CV + slow-flag + scalars, `24` CV-level lockstep/W4 branches (`-2` dead `C_e0[16..17]`), `oob_ok`; `+25` joins (`branch = 192`)) | `24,576` | `13,563` | `333,324,288` | `0.52%` |
| `S0_win_exit_abort` (Final `cvi` exit, `oob_ok`, 24 `u32` cap-abort checks + worst abort prologue (`int64_ucomp = 0`)) | `1` | `14,838` | `14,838` | `0.00%` |
| `S1_cv_fast` (W4 `67`-op Stage-1 (`40 xor256 + 22 and256 + 5 or256` dead-carry-free), `oob_ok`, slack cap guard, 4 limb exits) | `196,608` | `20,345` | `3,999,989,760` | `6.25%` |
| `S1_cv_slow_extra` (`u32` Slow-CV cap guard + sound worst-case extra over W4 fast (`232 xor256 + 176 and256 + 40 or256`); `+5` joins) | `5,300` | `117,084` | `620,545,200` | `0.97%` |
| `S2_pf_1w` (Scalar `X_val`, 1w fused `BM1&BM2` + `565 select1`; `+1` join) | `1,180,000` | `5,996` | `7,075,280,000` | `11.05%` |
| `S2_pf_2w` (Scalar `X_val`, 2w fused `BM1&BM2` + `337 select1`; `+1` join) | `406,000` | `6,515` | `2,645,090,000` | `4.13%` |
| `S2_pf_b18` (Bit-18 fallback (`0.82%`), `2` `BM1` loads + `337 select1`; `+1` join) | `13,600` | `6,067` | `82,511,200` | `0.13%` |
| `S3_bm1_fb` (`u32` cap, `Wrap=0` `h2` slice/concat, `BM2` `load256_latched` + `bit_select256`) | `36,500` | `2,912` | `106,288,000` | `0.17%` |
| `S4_bm2_swar23x11` (`u32` counter, `Wrap=0` slices, `u_tab` load + 5-op zero-bleed SWAR) | `1,445,000` | `2,865` | `4,139,925,000` | `6.46%` |
| `S4b_swar_enter` (`c_swar_hit++` + `c_slot >= 765977` slack cap guard) | `616,000` | `726` | `447,216,000` | `0.70%` |
| `S5_slot_u4_bp_slp` (`c_slot++` + `ctz32` + `88`-`select1` `mux23_u4` + `332`-gate BP-SLP + `s0(u)-u`) | `762,000` | `2,646` | `2,016,252,000` | `3.15%` |
| `S7_claw_s2_setup` (`u32` cap + `C_s10` + 9-arm `bi` loop specialization (`lo3`, `m4`); `+4` joins) | `147,000` | `7,709` | `1,133,223,000` | `1.77%` |
| `S8_S9_fused4_F1` (W4 specialized `F1` (`282 xor256 + 101 and256 + 50 or256`) + `hit256_nz_u32`; `+37` joins) | `68,000` | `132,106` | `8,983,208,000` | `14.03%` |
| `S8_S9_fused4_F2a` (W4 specialized `F2a` (`286 xor256 + 105 and256 + 54 or256`) + `hit256_nz_u32`; `+36` joins) | `34,200` | `134,793` | `4,609,920,600` | `7.20%` |
| `S8_S9_fused4_F2b` (W4 specialized `F2b` (`290 xor256 + 109 and256 + 58 or256`) + `hit256_nz_u32`; `+35` joins) | `17,500` | `137,480` | `2,405,900,000` | `3.76%` |
| `S8_S9_fused4_F3` (W4 specialized `F3` (`283 xor256 + 102 and256 + 50 or256`) + `hit256_nz_u32`; `+39` joins) | `59,500` | `133,388` | `7,936,586,000` | `12.39%` |
| `S8_S9_fused4_F4a` (W4 specialized `F4a` (`287 xor256 + 106 and256 + 54 or256`) + `hit256_nz_u32`; `+38` joins) | `30,200` | `136,075` | `4,109,465,000` | `6.42%` |
| `S8_S9_fused4_F4b` (W4 specialized `F4b` (`291 xor256 + 110 and256 + 58 or256`) + `hit256_nz_u32`; `+37` joins) | `15,400` | `138,762` | `2,136,934,800` | `3.34%` |
| `S8_S9_fused4_SLOW_C1A` (W4 specialized `SLOW_C1A` (`315 xor256 + 132 and256 + 72 or256`) + `hit256_nz_u32`; `+32` joins) | `30,000` | `152,197` | `4,565,910,000` | `7.13%` |
| `S8_S9_fused4_SLOW_C2` (W4 specialized `SLOW_C2` (`318 xor256 + 113 and256 + 61 or256`) + `hit256_nz_u32`; `+43` joins) | `15,500` | `149,520` | `2,317,560,000` | `3.62%` |
| `S8_S9_fused4_SLOW_V` (W4 specialized `SLOW_V` (`404 xor256 + 199 and256 + 108 or256`) + `hit256_nz_u32`; `+21` joins) | `4,650` | `197,114` | `916,580,100` | `1.43%` |
| `S10_s2_y_f10` (W5-2 `extract_y_u14_bs_v5` (`3 equal1 + 3 cbranch256 + 3 JOIN + 217 select1`) + `C_s10 - s0(y)` + `15g f10_ok_fast`) | `260,000` | `4,988` | `1,296,880,000` | `2.03%` |
| `S10b_a3_sz8` (`u32` cap + unrolled `q in 0..7` + deferred `a2, kap_req` + `1b` compare; `+1` join) | `15,800` | `12,700` | `200,660,000` | `0.31%` |
| `S10b_a3_sz16` (`u32` cap + unrolled `q in 0..15` + deferred `a2, kap_req` + `1b` compare; `+1` join) | `3,350` | `23,794` | `79,709,900` | `0.12%` |
| `S12_f10_dedup_f8` (`u32` cap + unrolled 32-reg coset dedup + `e4, e5, w8` + `f8_ok(w8)` + `L24` `cv_is_dup_16`) | `3,550` | `29,912` | `106,187,600` | `0.17%` |
| `S13_good_pair_verify` (`u32` tier cap guard (`<= 388`) + `oob_ok` + `reconstruct_pair_reg` + 8w digest + `store256_checked` + `cv_push_16`; `+1` join) | `388` | `50,501` | `19,594,388` | `0.03%` |
| `H_win` (literal 39-step compressions: `24,576` Block-0 + `4 × 388` Block-1/2 verify) | `26,128` | `67,133` | `1,754,051,024` | `2.74%` |
| **Total per Super-Window (`B_win`)** | | | **`64,038,806,698`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `24,576` | `add32`:4, `and1`:5, `and32`:15, `cbranch256`:27, `equal1`:26, `equal32`:1, `or1`:3, `rand256`:2, `sub32`:12, `ucomp32`:2, `xor32`:9 |
| `S0_win_exit_abort` | `1` | `add32`:6, `and32`:6, `and64`:1, `cbranch256`:39, `ctz64`:1, `equal1`:3, `equal32`:2, `not_equal32`:3, `not_equal64`:5, `or1`:1, `or32`:2, `sub32`:5, `sub64`:1, `ucomp32`:28, `xor32`:8 |
| `S1_cv_fast` | `196,608` | `add32`:4, `and256`:22, `and32`:5, `cbranch256`:6, `equal1`:2, `not_equal64`:4, `or1`:3, `or256`:5, `sub32`:1, `ucomp32`:4, `xor1`:2, `xor256`:40, `xor32`:3 |
| `S1_cv_slow_extra` | `5,300` | `add32`:1, `and256`:176, `cbranch256`:6, `equal1`:5, `or256`:40, `ucomp32`:1, `xor256`:232 |
| `S2_pf_1w` | `1,180,000` | `add32`:6, `and1`:2, `and256`:1, `and32`:2, `and64`:1, `cbranch256`:3, `ctz64`:1, `load256`:2, `not_equal32`:1, `not_equal64`:1, `select1`:565, `select32`:2, `sub32`:4, `sub64`:1, `ucomp32`:3, `xor32`:7 |
| `S2_pf_2w` | `406,000` | `add32`:7, `and1`:4, `and256`:2, `and32`:2, `and64`:1, `cbranch256`:4, `ctz64`:1, `load256`:4, `not_equal32`:1, `not_equal64`:1, `select1`:337, `select32`:4, `sub32`:4, `sub64`:1, `ucomp32`:6, `xor32`:8 |
| `S2_pf_b18` | `13,600` | `add32`:7, `and1`:2, `and32`:2, `and64`:1, `cbranch256`:6, `ctz64`:1, `load256`:2, `not_equal32`:2, `not_equal64`:1, `select1`:337, `select32`:2, `sub32`:4, `sub64`:1, `ucomp32`:5, `xor32`:6 |
| `S3_bm1_fb` | `36,500` | `add32`:2, `and1`:2, `and32`:2, `cbranch256`:2, `ctz32`:1, `load256`:2, `not_equal32`:1, `or32`:1, `select1`:7, `select128`:1, `select16`:1, `select32`:4, `select64`:1, `select8`:1, `sub32`:3, `ucomp32`:3, `xor32`:1 |
| `S4_bm2_swar23x11` | `1,445,000` | `add32`:1, `and1`:2, `and256`:1, `and32`:1, `cbranch256`:2, `ctz32`:1, `load256`:2, `not_equal32`:2, `or256`:3, `select32`:2, `sub32`:2, `ucomp32`:2, `xor256`:1 |
| `S4b_swar_enter` | `616,000` | `add32`:1, `cbranch256`:2, `not_equal32`:1, `ucomp32`:1 |
| `S5_slot_u4_bp_slp` | `762,000` | `add32`:1, `and1`:41, `and32`:3, `cbranch256`:3, `ctz32`:1, `not_equal32`:3, `or1`:27, `select1`:88, `sub32`:5, `xor1`:264, `xor32`:4 |
| `S7_claw_s2_setup` | `147,000` | `add32`:6, `and32`:13, `cbranch256`:8, `equal1`:4, `equal32`:3, `or1`:1, `or32`:1, `select32`:1, `sub32`:20, `ucomp32`:3, `xor32`:9 |
| `S8_S9_fused4_F1` | `68,000` | `add32`:3, `and1`:17, `and256`:101, `cbranch256`:42, `equal1`:37, `load256`:17, `not_equal32`:4, `or256`:50, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:282 |
| `S8_S9_fused4_F2a` | `34,200` | `add32`:3, `and1`:17, `and256`:105, `cbranch256`:41, `equal1`:36, `load256`:17, `not_equal32`:4, `or256`:54, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:286 |
| `S8_S9_fused4_F2b` | `17,500` | `add32`:3, `and1`:17, `and256`:109, `cbranch256`:40, `equal1`:35, `load256`:17, `not_equal32`:4, `or256`:58, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:290 |
| `S8_S9_fused4_F3` | `59,500` | `add32`:3, `and1`:17, `and256`:102, `cbranch256`:44, `equal1`:39, `load256`:17, `not_equal32`:4, `or256`:50, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:283 |
| `S8_S9_fused4_F4a` | `30,200` | `add32`:3, `and1`:17, `and256`:106, `cbranch256`:43, `equal1`:38, `load256`:17, `not_equal32`:4, `or256`:54, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:287 |
| `S8_S9_fused4_F4b` | `15,400` | `add32`:3, `and1`:17, `and256`:110, `cbranch256`:42, `equal1`:37, `load256`:17, `not_equal32`:4, `or256`:58, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:291 |
| `S8_S9_fused4_SLOW_C1A` | `30,000` | `add32`:3, `and1`:17, `and256`:132, `cbranch256`:37, `equal1`:32, `load256`:17, `not_equal32`:4, `or256`:72, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:315 |
| `S8_S9_fused4_SLOW_C2` | `15,500` | `add32`:3, `and1`:17, `and256`:113, `cbranch256`:48, `equal1`:43, `load256`:17, `not_equal32`:4, `or256`:61, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:318 |
| `S8_S9_fused4_SLOW_V` | `4,650` | `add32`:3, `and1`:17, `and256`:199, `cbranch256`:26, `equal1`:21, `load256`:17, `not_equal32`:4, `or256`:108, `or32`:21, `or64`:12, `select32`:17, `ucomp32`:18, `xor256`:404 |
| `S10_s2_y_f10` | `260,000` | `add32`:1, `and1`:5, `and64`:1, `cbranch256`:10, `ctz64`:1, `equal1`:4, `not_equal64`:5, `or1`:1, `select1`:217, `sub32`:1, `sub64`:1, `ucomp32`:1, `xor1`:9, `xor32`:2 |
| `S10b_a3_sz8` | `15,800` | `add32`:11, `and1`:1, `and32`:72, `cbranch256`:18, `equal1`:9, `load256`:1, `not_equal32`:8, `or32`:8, `select32`:1, `sub32`:17, `ucomp32`:2, `xor1`:8, `xor32`:41 |
| `S10b_a3_sz16` | `3,350` | `add32`:19, `and1`:2, `and32`:136, `cbranch256`:34, `equal1`:17, `load256`:2, `not_equal32`:16, `or32`:16, `select32`:2, `sub32`:33, `ucomp32`:3, `xor1`:16, `xor32`:81 |
| `S12_f10_dedup_f8` | `3,550` | `add32`:5, `and1`:64, `and32`:74, `cbranch256`:4, `equal1`:1, `equal32`:161, `not_equal32`:1, `or1`:15, `or32`:32, `select32`:65, `sub32`:11, `ucomp32`:50, `xor32`:16 |
| `S13_good_pair_verify` | `388` | `add32`:104, `and1`:7, `and32`:87, `cbranch256`:16, `equal1`:12, `equal32`:26, `or1`:1, `select32`:73, `store256`:8, `sub32`:102, `ucomp32`:11, `xor32`:84 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 83,946,990,175,166,539,876`)

Summing exact primitive multiplicities across all 26 online sites gives `W_i(win)` below (`0` `int64_add`, `0` `int64_ucomp`, `0` `owr_not_equal256`, `0` `online_s2cat_*`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `90,816,020` | `G_WIN * 90,816,020` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `38,662,726` | `G_WIN * 38,662,726` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `20,898,540` | `G_WIN * 20,898,540` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_cbranch256` / `online_branch_if` (direct) / `online_join_branch` (direct) | `conditional-branch256` / `wasm.control.branch_if` / `wasm.control.branch` | `1532` / `192` / `192` | `29,292,847` br, `13,749,788` join | `(G_WIN + 1)` at `1,532`; `(G_WIN * 29,292,847 + 1)` + `(G_WIN * 13,749,788)` at `192` |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `49,152` | `G_WIN * 24,576 * 2` |
| `owr_load256` | `old_word_ram_primitive_caps.one-word-load256` | `0` | `11,670,850` | `G_WIN * 11,670,850` |
| `owr_store256` | `old_word_ram_primitive_caps.one-word-store256` | `0` | `3,104` | `G_WIN * 3,104` |
| `int128_select` | `integer_caps_by_width[128].select` | `384` | `36,500` | `G_WIN * 36,500` |
| `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `1,859,601` | `G_WIN * 1,859,601` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `1,859,601` | `G_WIN * 1,859,601` |
| `int64_or` | `integer_caps_by_width[64].or` | `64` | `3,299,400` | `G_WIN * 3,299,400` |
| `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `1,859,601` | `G_WIN * 1,859,601` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `3,686,037` | `G_WIN * 3,686,037` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `36,500` | `G_WIN * 36,500` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `16,065,644` | `G_WIN * 16,065,644` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `17,357,201` | `G_WIN * 17,357,201` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `12,155,542` | `G_WIN * 12,155,542` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `6,251,052` | `G_WIN * 6,251,052` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `18,336,658` | `G_WIN * 18,336,658` |
| `int32_ctz` | `integer_caps_by_width[32].ctz` | `137` | `2,243,500` | `G_WIN * 2,243,500` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `1,047,216` | `G_WIN * 1,047,216` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `8,725,053` | `G_WIN * 8,725,053` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `16,373,930` | `G_WIN * 16,373,930` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `12,149,924` | `G_WIN * 12,149,924` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `36,500` | `G_WIN * 36,500` |
| `int8_select` | `integer_caps_by_width[8].select` | `24` | `36,500` | `G_WIN * 36,500` |
| `int1_xor` | `integer_caps_by_width[1].xor` | `1` | `204,081,216` | `G_WIN * 204,081,216` |
| `int1_and` | `integer_caps_by_width[1].and` | `1` | `44,565,646` | `G_WIN * 44,565,646` |
| `int1_or` | `integer_caps_by_width[1].or` | `1` | `21,698,191` | `G_WIN * 21,698,191` |
| `int1_equal` | `integer_caps_by_width[1].equal` | `1` | `13,015,801` | `G_WIN * 13,015,801` |
| `int1_select` | `integer_caps_by_width[1].select` | `3` | `931,836,700` | `G_WIN * 931,836,700` |
| `preproc_det_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{58} + 2^{47} + 2^{40} + 2^{34} + 2^{32}` (`P0a, P1..P3, P_CAL`, Appendix G.ADV.1) |
| `preproc_p0b_branch_if` (direct) / `preproc_p0b_add256` / `preproc_p0b_uorder256` / `preproc_p0b_ctrl_u256` | `wasm.control.branch_if` / `add-mod-2^256` / `unsigned-order256` / `conditional-branch256` | `192` / `1274` / `1021` / `1532` | `—` (one-time) | `17 * 2^{78} + 2` / `18 * 2^{78} + 1` / `17 * 2^{78} + 2` / `18 * 2^{78} - 5` (sum `70 * 2^{78}`, Appendix G.P0b) |
| `preproc_p0b_u32_ops` | `integer_caps_by_width[32].add` | `154` | `—` (one-time) | `295 * 2^{78}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `26,128` | `G_WIN * 26,128 + 2^{79} + 2^{23} + 2` |
| `startup_adv_*` / `startup_derive_u32` (ten categories) | Appendix G.ADV | see G.ADV | `—` (one-time) | `4,529,920` gates |
#### Exact Ledger Totals
- `B_total = 5,451,672,617,094,897,031,243,190,229,007` gates (`5.4517e+30` gates).
- `B_total / D = B_total / 59,073 = 92287045132207557280706756.54...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 86.254330514798`**.
## 6. Empirical Evidence, Exact-Schedule 7-Carrier SMC Audit & Two-Tier Unconditional Theorem 4

### 6.1 Organizer-Replayed Deterministic Executable-Consistency Suite (`experiments/manifest.json`)

Four self-contained deterministic stdlib Python 3.12 scripts are replayed by the organizer's isolated `hashsmash-experiments-v1` runner (`<= 10s` slowest script, two-run byte-identical, total source `<= 64 KiB`). Per harness rules, these scripts serve strictly as **executable consistency and bounded cross-validation checks** rather than standalone full-attack probability or cost estimators:
1. `r39-algebra-and-id351`: Replays FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness and exact steps `4..18` differential trace, `P0a` `L2` 512-tuple membership + `b = 0..31` bit-serial carries + `r = 17..14` backward determinism, `P0b` `(W_3..W_7)` invariance + `s0_inv` bijection (`256/256`), exhaustive `2^{14} = 16,384`-case verification of `Pr[F_8(W_8)] = 9/128` (`1,152/16,384`), exhaustive `24/24` check of the `ALL8` `17`-word `k11` relations, exhaustive `128/128` verification of `swar_5op` zero-bleed, `21/21` pairwise bit-level disjointness of all 7 signed carriers, and all v3+T2 algebraic kernels: `r39_f9_21a_8b_exact` (`32,768/32,768`), `rec_u4_bc26_bp_slp` (`0` errors), `pf_extract_1w/2w` (`565`/`337` `select1`, `0` errors), `swar_5op` (`0` errors), zero-RAM `R[11..29]` (`0` errors), and `stage2_q11_scalar` (`16,384/16,384`, `0` errors).
2. `r39-live-std-iv-pairs`: Replays all 11 FIPS 180-4 39-step intermediate good-pair predicates plus `B_8` and `b_band = 5` membership on 16 distinct 128-byte Standard-IV 2-block good pairs (**8 Tier-1 `OLD3` + 8 Tier-2 `NEW6`** from Held-Out Windows `10000/10002`, submitted under a bounded 1-bit transport predicate strictly for distinctness and target hashing, NOT as full 39-step collisions) plus 240 fresh organizer-seeded Standard-IV first-block CVs checking `W_9` decoupling and exact `16/16` (`100%`) `F_9` pass rates.
- **`r39-smc-tail-probe` (`experiments/verify_smc_tail_sample.py`):** 100% schedule-consistent 7-carrier disjoint union SMC (`21/21` pairs proved disjoint, `all_carriers_ok = 1, sched_exact_ok = 1, verif_fail = 0`) + **`H7` same-CV sibling diffusion check** on real `WIN10000` clusters `cvi=1057` & `cvi=1423` (`h7_w4_11_diff = 1`, `h7_w18_38_eq = 0` across all `21` words `W_18..W_38`).
- **`r39-e2e-claw-kernel` (`experiments/verify_e2e_claw_kernel.py`):** Full `<= 1 MiB` `L24` multi-pair Double-Claw v5 Python reference (`<= 16` distinct `(a0_s,a1,a2,a3)` tuples/CV, `PROD_CAPS_V5`, `bs_v5_ok = 1` 64b byte-slice check, `524,288/524,288` BP-SLP, `l24_multi_ok = 1` on real clusters `cvi=1057` & `cvi=1423`, all `20` hard-cap aborts, **20/20 bit-exact `WIN10000_1024_L24_C` replay**, and `512`-CV natural `L24` live run with `nat_live_vfail = 0`).

### 6.2 Participant-Reported Held-Out Live Two-Tier `L24` Multi-Pair Benchmark (`2,048` Windows = `50,331,648` Uniform 512-Bit `B_0` CVs)

After calibrating and freezing all 24 hard caps in metered **`PHASE P_CAL`** (`cal_1_256_l24`, `0/256` aborts), we ran `bench_v5_l24_2048.c` (`continue_cv = 1`) across **held-out `win_id = 10000..12047` (`50,331,648` CVs)**: **`0 / 2,048` cap aborts**, **`0 / 431,037` verification failures**, max `5 <= 16` pairs/CV (`cv_gp_hist: 0:49,955,837, 1:324,625, 2:47,501, 3:3,347, 4:321, 5:17` -> `88.78%` single-pair CVs, `11.22%` multi-pair CVs; `59,638` unordered same-CV pairs across `2,048` windows):

| Counter | Hard Cap | Max Observed (`2,048` Held-Out Windows) | Headroom |
| --- | ---: | ---: | ---: |
| `CAP_S1_SLOW` | `5,300` | `4,929` | `+7.00%` |
| `CAP_PF_1W` | `1,180,000` | `1,162,903` | `+1.45%` |
| `CAP_PF_2W` | `406,000` | `400,703` | `+1.30%` |
| `CAP_PF_B18` | `13,600` | `13,230` | `+2.72%` |
| `CAP_BM1_FB` | `36,500` | `35,483` | `+2.79%` |
| `CAP_BM2` | `1,455,000` | `1,434,400` | `+1.42%` |
| `CAP_SWAR` | `620,000` | `610,060` | `+1.60%` |
| `CAP_SLOT` | `766,000` | `755,126` | `+1.42%` |
| `CAP_CLAW` | `147,000` | `144,862` | `+1.45%` |
| `CAP_S2_F1` | `68,000` | `66,452` | `+2.28%` |
| `CAP_S2_F2A` | `34,200` | `33,446` | `+2.20%` |
| `CAP_S2_F2B` | `17,500` | `16,884` | `+3.52%` |
| `CAP_S2_F3` | `59,500` | `58,062` | `+2.42%` |
| `CAP_S2_F4A` | `30,200` | `29,442` | `+2.51%` |
| `CAP_S2_F4B` | `15,400` | `14,872` | `+3.43%` |
| `CAP_S2_SLOW_C1A` | `30,000` | `29,267` | `+2.44%` |
| `CAP_S2_SLOW_C2` | `15,500` | `14,816` | `+4.41%` |
| `CAP_S2_SLOW_V` | `4,650` | `4,419` | `+4.97%` |
| `CAP_S2Y` | `260,000` | `255,998` | `+1.54%` |
| `CAP_S2F10_8` | `15,800` | `15,317` | `+3.06%` |
| `CAP_S2F10_16` | `3,350` | `3,057` | `+8.75%` |
| `CAP_F10` | `3,550` | `3,379` | `+4.82%` |
| `CAP_GOOD_T1` | `188` | `142` | `+24.47%` |
| `CAP_GOOD_T2` | `200` | `167` | `+16.50%` |

- **Distribution-Free Finite-Sample `15`-Way Bonferroni MP-EB Bounds (`H4`, ZERO Student-t):** Across `n = 2,048` i.i.d. windows (`X_{w,1} in [0, 188]`, `X_{w,2} in [0, 200]`, `alpha_i = 0.01/15`, `ln(2/alpha_i) = 8.006368`), raw vectors in **Appendix A.1**:
  - **Tier-1 (`OLD3`, `203,305` pairs):** mean `99.270020`, SD `11.596111`, **15-way MP-EB LCB `= 96.528907 > 96.5`** (Hoeffding `90.958209`). Priced **`mu_t1_LB = 96.5`**.
  - **Tier-2 (`NEW6`, `227,732` pairs):** mean `111.197266`, SD `11.884444`, **15-way MP-EB LCB `= 108.321142 > 108.3`** (Hoeffding `102.354914`). Priced **`mu_t2_LB = 108.3`**.

### 6.3 Participant-Reported `2,048`-Replicate Single-Shot + Rotation 7-Carrier SMC (`13` Modes × `2,048` Reps, Pre-Committed Seed, ZERO Student-t)

Replacing the small `n = 64` Student-t estimates completely, we executed **single-shot (`n_part = 512`, `2^{18}` forward draws/carrier-mode/rep, NO retry loop)** exact-schedule 7-carrier SMC across **4 live Standard-IV pairs (`tid = 0, 1` Tier-1 `OLD3`; `tid = 2, 3` Tier-2 `NEW6`) × 3 matched modes (`Mode 1` frozen live `W_9`, `Mode 2` engine `W_9`, `Mode 0` uniform `F_9(W_9)` control)** PLUS **`tid = 9` (`id=351` `P0b` `W_3..W_8` Mode 3)** — **`13` `(tid, mode)` evaluations × `2,048` independent replicates = `26,624` replicate runs** seeded from pre-committed `seed1 = 803a4a3c5191ac43c2490672ad6e907e`:
- **Zero failures / zero extinctions:** `0` missing replicates (`2,048/2,048` everywhere), `0` extinct carrier-runs (`completed == 7` everywhere), `0 / 2,027,630` full `compress39` verification failures.
- **Zero normality / Student-t assumption + zero sample-dependent range:** Every replicate tail estimator `X_r` is deterministically bounded into `[0, B]` with **fixed binary powers `B_T1 = 2^{-72}` (`tid = 0, 1, 9`) and `B_T2 = 2^{-73}` (`tid = 2, 3`)** prior to empirical mean/variance calculation (`E[min(X_r, B)] <= E[X_r]` unconditionally). **Actual clipping rate = `0 / 2,048` on ALL `13` `(tid, mode)` combinations!**
- **15-Way Simultaneous Distribution-Free Maurer-Pontil Empirical Bernstein (`alpha_i = 0.01 / 15`, family-wise `alpha = 0.01` over ALL 13 SMC modes + 2 `L24` yields):**
  - **Worst Tier-1 / `P0b` (`7` modes, `min` at `tid=1 Mode 0`):** `2^{-74.436551}` (`tid=9` Mode 3 `= 2^{-74.418061}`). We price strictly below at **`p_tail_T1_LB = 2^{-74.4366}`**.
  - **Worst Tier-2 (`6` modes, `min` at `tid=2 Mode 0`):** `2^{-75.362807}`. We price strictly below at **`p_tail_T2_LB = 2^{-75.3629}`**.

| `tid` / Pair | Mode | Reps | Collisions | Extinct / Clip (`B`) | Mean `log2` | 15-Way **DF MP-LCB** | 15-Way Hoeffding | Stream SHA-16 |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- |
| T1 Live #0 (`OLD3`) | 0 (Unif `F9`) | `2048` | `202,583` | `0` / `0` (`2^{-72}`) | `2^{-74.3183}` | **`2^{-74.423603}`** | `2^{-74.6777}` | `25b86a21bb1cb162` |
| T1 Live #0 (`OLD3`) | 1 (Frozen `W9`) | `2048` | `202,882` | `0` / `0` (`2^{-72}`) | `2^{-74.3139}` | **`2^{-74.418781}`** | `2^{-74.6721}` | `5037cdfe6724f941` |
| T1 Live #0 (`OLD3`) | 2 (Engine `W9`) | `2048` | `202,151` | `0` / `0` (`2^{-72}`) | `2^{-74.3100}` | **`2^{-74.416742}`** | `2^{-74.6670}` | `47acfa64f67baf8c` |
| T1 Live #1 (`OLD3`) | 0 (Unif `F9`) | `2048` | `202,181` | `0` / `0` (`2^{-72}`) | `2^{-74.3302}` | **`2^{-74.436551}`** | `2^{-74.6930}` | `5e941287053ee000` |
| T1 Live #1 (`OLD3`) | 1 (Frozen `W9`) | `2048` | `202,682` | `0` / `0` (`2^{-72}`) | `2^{-74.3084}` | **`2^{-74.414454}`** | `2^{-74.6650}` | `9c3c8fe7e8f129e9` |
| T1 Live #1 (`OLD3`) | 2 (Engine `W9`) | `2048` | `203,114` | `0` / `0` (`2^{-72}`) | `2^{-74.3163}` | **`2^{-74.422873}`** | `2^{-74.6751}` | `8b34e8b51c830285` |
| `id=351` (`P0b` SFS) | 3 (`P0b` SFS) | `2048` | `202,569` | `0` / `0` (`2^{-72}`) | `2^{-74.3122}` | **`2^{-74.418061}`** | `2^{-74.6699}` | `86d4a5180234761a` |
| T2 Live #2 (`NEW6`) | 0 (Unif `F9`) | `2048` | `106,793` | `0` / `0` (`2^{-73}`) | `2^{-75.2506}` | **`2^{-75.362807}`** | `2^{-75.5914}` | `2917b99654c688d6` |
| T2 Live #2 (`NEW6`) | 1 (Frozen `W9`) | `2048` | `107,653` | `0` / `0` (`2^{-73}`) | `2^{-75.2231}` | **`2^{-75.333502}`** | `2^{-75.5567}` | `a8b39c38ba8e3e9a` |
| T2 Live #2 (`NEW6`) | 2 (Engine `W9`) | `2048` | `107,576` | `0` / `0` (`2^{-73}`) | `2^{-75.2454}` | **`2^{-75.356201}`** | `2^{-75.5848}` | `92807a38b39b5aff` |
| T2 Live #3 (`NEW6`) | 0 (Unif `F9`) | `2048` | `108,108` | `0` / `0` (`2^{-73}`) | `2^{-75.2181}` | **`2^{-75.327843}`** | `2^{-75.5504}` | `3b1a61cfa0bb7f12` |
| T2 Live #3 (`NEW6`) | 1 (Frozen `W9`) | `2048` | `108,009` | `0` / `0` (`2^{-73}`) | `2^{-75.2217}` | **`2^{-75.331944}`** | `2^{-75.5549}` | `4ecb86b71375c3f2` |
| T2 Live #3 (`NEW6`) | 2 (Engine `W9`) | `2048` | `106,856` | `0` / `0` (`2^{-73}`) | `2^{-75.2381}` | **`2^{-75.349824}`** | `2^{-75.5756}` | `badf2a8e69b50f2f` |

### 6.4 Theorem 4 (Exact Cross-CV `i.i.d.` 2-Case Split + Same-CV `H7` Multi-Pair `L24` Success Bound)

For a single capped Super-Window over $W_{\mathrm{CV}} = 24,576$ independent uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(24575)} \sim \mathrm{i.i.d.}\ U(\{0,1\}^{512})$, let $Z_i \in \{0, 1\}$ ($0 \le i < 24,576$) be the indicator that CV $i$ emits at least one verified pair before any of the 24 hard caps fire AND at least one of its $\le 16$ distinct emitted tuples $u_{i,1}, \dots, u_{i,N_i}$ yields a complete 39-step collision; let $E_i \in \{0, 1\}$ be the same indicator for CV $i$ run **alone** from zeroed counters:
1. **Exact cross-CV independence & monotone coupling (ZERO cross-CV overlap assumption!):** $E_0, \dots, E_{24575} \sim \mathrm{i.i.d.}\ \mathrm{Bernoulli}(p_{\mathrm{cv}})$ for an unknown exact $p_{\mathrm{cv}} := \Pr[Z_0 = 1] \in [0, 1]$. Since all 24 counters are monotone non-decreasing across CVs, **$Z_0 \equiv E_0$ pointwise** and **$Z_i \le E_i$ pointwise** for every $i$, giving $\Pr[Z_i = 1 \wedge Z_j = 1] \le p_{\mathrm{cv}}^2$ for all $0 \le i < j < 24,576$.
2. **Within-CV reduction via `H7-same-cv-pair-overlap` ($\le 16$ tuples/CV):** Within each CV $i$, at most $16$ distinct tuples `(a0_s, a1, a2, a3)` occur (`11.22%` of all pairs; `1 - 16` unordered pairs $\le \binom{16}{2}$). By `H7` (distinct `(W_4..W_11)` and nonlinear divergence across all `21` words `W_18..W_38` under fresh tail draws), distinct tuples $u_{i,a} \ne u_{i,b}$ of CV $i$ satisfy $\Pr[\mathrm{coll}(u_{i,b}) \mid \mathrm{coll}(u_{i,a}), b \le N_i] \le 2^{-40}$, so by Bonferroni inclusion-exclusion within CV $i$, $\Pr[Z_i = 1] \ge (1 - 15 \cdot 2^{-40}) \sum_{j=1}^{N_i} \Pr[j \le N_i \wedge \mathrm{coll}(u_{i,j})]$. Summing over all $24,576$ CVs under `H1`, `H2`, `H4`, `H6`, `H7`:
   $$S_{\mathrm{win}} := \sum_{i=0}^{24575} \Pr[Z_i = 1] \ge (1 - 15 \cdot 2^{-40}) \cdot S_{\mathrm{LB}}, \quad S_{\mathrm{LB}} := 96.5 \cdot 2^{-74.4366} + 108.3 \cdot 2^{-75.3629} = 6.003788807154e-21.$$
3. **Exact unconditional 2-case split on $p_{\mathrm{cv}} \in [0, 1]$ (`v4` method):** Let $S_{\mathrm{eff}} := (1 - 15 \cdot 2^{-40}) S_{\mathrm{LB}}$ and $p_{\mathrm{win}} := \Pr[\exists i : Z_i = 1]$.
   - **Case 1 ($p_{\mathrm{cv}} \ge S_{\mathrm{eff}}$):** $p_{\mathrm{win}} \ge \Pr[Z_0 = 1] = p_{\mathrm{cv}} \ge S_{\mathrm{eff}}$.
   - **Case 2 ($p_{\mathrm{cv}} < S_{\mathrm{eff}}$):** $p_{\mathrm{win}} \ge S_{\mathrm{win}} - \binom{24576}{2} p_{\mathrm{cv}}^2 > S_{\mathrm{eff}} - 301{,}977{,}600\, S_{\mathrm{eff}}^2 > S_{\mathrm{eff}} - 2^{-106}$.
   Thus unconditionally in $p_{\mathrm{cv}} \in [0, 1]$, $p_{\mathrm{win}} \ge p_{\mathrm{win,LB}} := 6.003788807060e-21$, and $G_{\mathrm{WIN}} = \lceil 0.504 / p_{\mathrm{win,LB}} \rceil = 83,946,990,175,166,539,876$ (`2^{66.186112}`) yields online prob $\ge 1 - e^{-0.504} = 0.395891$; deducting $\varepsilon_{\mathrm{prep}} = 0.001$ (`P0b` fail `<= 6.53e-06`) gives **`>= 0.394891 > 0.39`**.

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane. All six modeling and statistical premises (`H1`, `H2`, `H4`, `H5`, `H6`, `H7`) are explicitly disclosed in `claim.json` with zero undeclared implicit heuristics:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the Double-Claw v5 engine, the marginal steps 18..38 collision probability across the 7 formally bit-disjoint signed carriers (`C00..C06`, `21/21` pairs proved disjoint) is at least `p_tail_T1_LB = 2^{-74.4366}` for Tier-1 (`OLD3`) and at least `p_tail_T2_LB = 2^{-75.3629}` for Tier-2 (`NEW6`). *Evidence:* 100% schedule-consistent single-shot `2,048`-replicate × `13`-mode 7-carrier SMC (`2,027,630` independently recompressed `compress39` collisions, `0` extinct, `0` failures, `0` clipped at `2^{-72}`/`2^{-73}`) + organizer `r39-smc-tail-probe`. *Limitation:* Extrapolates from SFS `(W_3..W_8)` / single-shot SMC (`n_part=512`) to full Standard-IV collisions; `-1.00`-bit sensitivity is `87.244264`.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`100% F_9`, `b_band = 5`) introduces no negative conditioning bias relative to uniform `F_9(W_9)` on either Tier-1 (`OLD3`) or Tier-2 (`NEW6`). *Evidence:* `2,048`-replicate single-shot matched modes across all 4 live pairs (`tid=0,1` Mode 1 `2^-74.3139`/`2^-74.3084`, Mode 2 `2^-74.3100`/`2^-74.3163` vs Mode 0 `2^-74.3183`/`2^-74.3302`; `tid=2,3` Mode 1 `2^-75.2231`/`2^-75.2217`, Mode 2 `2^-75.2454`/`2^-75.2381` vs Mode 0 `2^-75.2506`/`2^-75.2181`), priced strictly below the worst Mode-0/1/2 LCBs (`2^-74.4366` / `2^-75.3629`).
3. **`H4-superwindow-yield-stability` (score-critical):** Over fresh uniform `B_0 ~ U({0,1}^{512})`, expected distinct verified `(cvi, a0_s, a1, a2, a3)` yields per capped `L24` Super-Window (`24,576` CVs, `<= 16` pairs/CV) are at least `mu_t1_LB = 96.5` (`<= 188`) and `mu_t2_LB = 108.3` (`<= 200`). *Evidence:* `bench_v5_l24_2048.c` (`50.33M` CVs, `0/2,048` aborts, `203,305` T1 + `227,732` T2, `15`-way MP-EB LCBs `96.5289 > 96.5`, `108.3211 > 108.3`) anchored to `L24` `r39-e2e-claw-kernel` (`WIN10000_1024_L24_C` 20/20 + `cvi=1057`/`1423` multi-pair clusters + 512-CV natural run).
4. **`H5-advice-construction-cost` (supporting):** The 100%-exhibited 2-stage offline construction `P0a + P0b` (`P0a` flat-array iterative DFS `<= 2^{47}` ops at `sdiv64`, plus register-only unrolled `P0b` `<= 70*2^{78}` `u256`/branch ops (`17*2^{78}+2` branches on `equal32` results at `branch_if = 192`, `18*2^{78}+1` `add256` at `1,274`, `17*2^{78}+2` `uorder256` at `1,021`, `18*2^{78}-5` `uorder256`-fed branches and headroom at `cbranch256 = 1,532`; Appendix G.P0b), `<= 295*2^{78}` `u32` ops at `add32 = 154`, and `2^{79} + 2` target compressions, `preprocessing_log2 = 80.086111`) constructs and certifies the declared 56-byte `id=351` core (`nonuniform_advice_log2_bytes = 9 <= 512 B`) with `P0b` failure probability `<= 6.53e-06 << eps_prep = 0.001` (explicitly deducted from `success_probability`). *Evidence:* Direct zero-domain-gap exact-schedule Mode-3 7-carrier SMC on `id=351` `(W_3..W_8)` (`25,047` verified `compress39` collisions, `0` failures, 9-way Bonf. LCB `2^{-74.418061}`), plus executable-consistency replay in `r39-algebra-and-id351` and `r39-smc-tail-probe`. *Limitation:* Full `P0a/P0b` cannot run inside the bounded organizer container; `P0..P3` is only `1.391%` of `B_total`.
5. **`H6-statistical-lcb-validity` (score-critical):** All participant `2,048`-window (`win_id = 10000..12047`) and `2,048`-replicate single-shot SMC (`13` modes, `seed1 = 803a4a3c5191ac43c2490672ad6e907e`) datasets are faithful unselected outputs of the fixed implementations, and ALL `15` bounds are **100% distribution-free finite-sample Maurer-Pontil Empirical Bernstein LCBs** (`alpha_i = 0.01/15`, family-wise `alpha = 0.01`, **ZERO Student-t / normality assumption**, deterministic binary-power ranges `[0, 188]`, `[0, 200]`, `[0, 2^{-72}]`, `[0, 2^{-73}]` with `0` replicates clipped). *Evidence:* Organizer cross-replays (`r39-e2e-claw-kernel` `WIN10000` `L24` `20/20` + `r39-smc-tail-probe`) and Hoeffding sensitivity in Section `7.1` (`86.337083` / `86.580071`).
6. **`H7-same-cv-pair-overlap` (score-critical, tightly scoped to `11.22%` same-CV tuples):** Distinct `(a0_s, a1, a2, a3)` tuples emitted from the **same** CV `i` (`m <= 16`) satisfy `Pr[coll(u_{i,b}) | coll(u_{i,a}), b <= N_i] <= 2^{-40}`. Across distinct CVs, `B_0` independence is exact (ZERO heuristic). *Evidence:* (a) Different `(a0_s, a1, a2, a3)` nonlinearly alter `(W_4..W_11)` via `E_5..E_7` and diverge across all `21` words `W_18..W_38` under fresh tail `(W_8, W_9)` draws (`h7_w4_11_diff = 1`, `h7_w18_38_eq = 0` verified in `r39-smc-tail-probe` on `cvi=1057` & `cvi=1423`); (b) Section `7.1` proves even `100%` adversarial same-CV overlap (`1`-pair/CV fallback) gives `86.447393`, still `-0.248` bits below `4e3e58ec` (`86.695`).

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`86.254330514798`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline (`pkg_r39_coop8f0b_v5b`)** | `CAP_TABLES` + `192` br/jn (`0` wide), `L24` + `extract_y_u14_bs_v5`, 15-way **DF MP-EB** (`96.5/108.3`, `2^{-74.4366}/2^{-75.3629}`) | **`86.254330`** | `0.000` |
| Immediate per-load branch | Add `equal1 + branch_if` (`+193g`) to every dynamic `load256_latched` (`11,670,850`/win) | `86.303521` | `+0.049` |
| Mode-1 mean `p_tail` | Use 2,048-rep Mode-1 point estimates (`2^{-74.3084}`, `2^{-75.2231}`) | `86.123741` | `-0.131` |
| Distribution-free Hoeffding yield | Replace yield MP-EB with Hoeffding (`90.96/102.35`) | `86.337083` | `+0.083` |
| Zero same-CV `H7` lift (1-pair/CV) | Drop multi-pair `L24` lift completely (`mu=84.3/94.5`, 100% same-CV overlap) | `86.447393` | `+0.193` |
| Pure Hoeffding yield + tail (15-way) | Replace ALL 15 MP-EB LCBs with worst-case Hoeffding (`2^{-74.6930}/2^{-75.5914}`) | `86.580071` | `+0.326` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-0.25` bits worse than LCBs | `86.501135` | `+0.247` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail_T1, p_tail_T2` are `-1.00` bits worse than LCBs | `87.244264` | `+0.990` |

---

## 8. Prior Art & Lineage Attribution

This stacked entry (`pkg_r39_coop8f0b_v5b`) is **`-0.556046` bits** below `mitchuski`'s **`8f0b8121`** (`time_log2 = 86.810376234589`), **`-0.9781` bits** below `0xplemonade`'s **`e7f04bdc`**, **`-1.9053` bits** below **`2f959905`**, and **`-41.75` bits** below `sha256-r39-nominal-v2`, crediting the full `mooselumph/hashsmash-pareto/sha256` lineage:
1. **`2f959905` (Direct Parent, Double-Claw v2):** Exact 100% `F_9` zero-borrow `(21,8)` surface (`projA_21a_8b`, `projB_21a_8b`), `O(1)` `a3_2f2[256][8]` span partition, `17`-word `K4_Q_11`, branch-free `load256_latched` + explicit `oob_ok` traps, exact `P0a+P0b` accounting, and 1-per-CV unconditional Theorem 4.
2. **`1580e717` (Double-Claw v1):** Unified `<= 1 MiB` Double-Claw engine (`W_9` decoupling, `BM1`/`BM2`/`u_tab`, multi-FIB `2^{30}`-coset sharing, exact-schedule 64-rep multi-carrier SMC, and 100% `CAP_TABLES` accounting).
3. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903 & `d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** Foundational 39-step SHA-256 `k = 4` claw-and-list framework, `W_17` decoupling, 56-byte `id=351` fixed steps 4..15 core, and 39-step SFS witness.
4. **`34f315ca`, `ed3c6548`, `7178e6ba`, `3a14a131`, `d09c92ee`, `38d764c9`:** `K4` prefix-table methodology, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledgers, Maurer-Pontil/Bonferroni statistical hygiene, and multi-carrier SMC methodology.

---

## Appendix A. Verbatim Raw Empirical Datasets & Auditable Provenance

### A.1 Held-Out `2,048`-Window (`50,331,648` Uniform `B_0` CVs) `L24` Two-Tier Capped Counts (`win_id = 10000..12047`)

Pre-declared `win_id = 10000..12047` (`bench_v5_l24_2048.c`, `0/2,048` cap aborts, `0/431,037` vfail, max `5` pairs/CV).

#### A.1.1 Tier-1 (`OLD3`) `L24` Distinct Counts `good_t1_vec[0..2047]`
- Sum = `203,305`, mean = `99.270020`, SD = `11.596111`, 15-way (`alpha = 0.01/15, B = 188`) MP-EB LCB = `96.528907` (Hoeffding = `90.958209`). Values:
```text
85,87,98,96,94,100,93,127,129,99,82,92,102,107,89,96,109,102,88,115,85,93,100,99,91,112,93,123,93,114,82,98
101,93,99,108,87,102,92,96,86,105,107,77,79,100,92,100,111,113,101,112,92,116,100,89,115,106,107,111,104,101,91,103
91,98,104,104,102,91,123,117,97,107,94,125,100,126,104,102,92,89,116,97,100,90,83,94,101,102,102,85,134,84,99,99
101,89,99,106,101,111,109,82,89,92,110,104,83,105,95,92,87,95,123,106,107,117,97,95,94,87,99,98,80,68,93,103
93,113,91,101,100,114,116,105,106,108,93,93,72,95,88,113,89,88,98,107,92,87,99,122,121,110,89,67,88,87,113,98
113,122,93,86,86,112,80,94,104,86,84,124,82,101,92,102,104,96,107,94,122,102,91,106,97,96,102,98,84,82,114,115
96,94,95,99,90,120,119,102,103,111,87,105,111,101,89,92,104,113,79,91,94,90,95,113,100,81,107,100,90,115,95,95
110,101,92,92,89,113,99,78,92,91,98,106,88,119,119,94,75,95,102,80,107,108,99,85,113,98,84,100,92,99,104,86
99,81,99,105,98,116,92,95,109,97,90,94,111,101,97,91,86,102,114,106,106,80,114,112,109,96,78,114,74,123,98,86
102,95,101,93,109,87,97,76,109,91,103,87,91,90,85,99,105,118,88,85,78,98,94,89,91,80,108,89,88,93,101,122
93,98,102,88,92,100,85,102,88,112,105,89,87,88,93,88,86,100,102,100,124,96,69,102,95,94,99,100,91,92,103,77
82,76,73,79,101,92,127,116,98,120,88,110,86,118,118,81,100,91,106,104,89,105,92,99,93,100,104,97,105,83,99,117
110,94,82,90,108,117,122,75,97,89,111,108,102,90,100,112,82,117,108,97,109,92,83,114,122,115,104,95,95,80,93,106
73,110,102,126,116,134,81,99,112,90,81,98,99,107,86,94,101,103,119,105,97,73,121,93,116,87,102,90,83,85,108,88
98,102,98,114,110,108,110,95,68,99,111,82,107,94,105,112,99,118,75,100,90,96,87,114,95,95,98,79,99,107,82,102
81,99,109,96,105,106,93,89,113,104,111,109,87,112,90,114,99,101,103,87,93,101,84,98,116,88,96,107,93,100,90,88
83,99,85,119,100,90,120,90,106,88,105,97,103,112,102,120,102,108,109,92,100,107,88,124,109,104,108,77,95,89,86,81
96,99,105,95,93,87,96,116,62,112,120,112,101,128,94,100,108,122,83,128,94,100,93,94,90,91,103,87,86,86,116,105
96,98,103,93,110,113,93,97,110,94,102,93,127,84,112,85,87,92,96,89,99,102,120,105,118,102,110,108,103,101,94,99
85,112,97,106,93,98,104,90,105,86,95,114,89,93,110,106,101,111,83,104,119,100,98,121,92,89,94,95,117,103,112,99
92,109,94,93,102,85,93,124,90,111,121,98,93,93,82,97,122,104,103,90,98,94,97,95,114,80,112,116,111,101,97,101
92,108,93,101,89,89,108,83,124,109,97,124,101,89,94,100,89,90,85,108,116,98,108,94,109,118,77,86,109,108,119,105
93,101,83,115,81,94,85,108,110,89,109,102,118,91,106,105,106,95,91,88,81,126,117,118,94,83,95,104,99,101,105,99
78,106,99,100,111,99,105,110,96,100,95,114,97,112,102,115,117,95,91,108,91,100,95,117,94,99,96,90,96,113,93,104
97,102,88,105,89,96,112,95,122,86,90,84,79,101,83,96,100,115,101,108,93,88,98,118,100,109,90,88,94,89,89,98
84,111,101,101,96,92,62,90,78,107,97,99,94,108,98,102,106,93,92,104,96,88,87,95,86,112,93,101,109,111,115,117
90,109,77,75,120,91,101,102,126,99,103,120,103,108,90,95,119,76,92,85,102,102,105,95,105,90,81,89,97,97,116,99
97,131,115,95,105,116,103,103,97,103,115,96,114,102,97,107,79,103,105,92,102,110,101,92,113,105,98,92,113,90,91,92
107,100,103,103,98,102,102,99,99,85,78,108,120,94,88,78,108,97,92,122,92,99,80,75,109,105,92,88,109,94,106,81
104,101,93,106,119,97,104,88,85,94,105,91,93,78,105,135,87,96,97,100,99,108,89,96,70,109,99,74,89,104,104,99
84,96,107,92,111,82,92,92,91,112,104,112,113,113,98,101,105,141,90,104,101,109,114,92,95,108,81,112,83,102,101,106
106,88,108,113,109,99,106,99,81,79,92,84,115,100,116,80,98,102,111,115,109,122,103,99,100,121,100,103,103,80,103,90
92,95,82,99,96,73,99,103,104,79,96,79,106,111,99,104,101,104,95,105,99,103,108,87,109,98,101,89,90,113,104,92
95,109,106,106,80,111,107,95,96,114,95,112,96,103,87,93,103,110,90,100,78,108,93,91,109,119,104,106,93,102,86,112
106,96,103,96,116,76,83,96,98,105,124,104,86,130,110,74,90,84,86,102,107,98,119,107,98,108,97,106,98,100,113,124
111,108,113,98,109,103,104,95,85,101,109,100,72,113,85,64,81,98,113,106,79,100,119,96,89,112,103,91,103,97,110,96
87,111,125,96,112,90,104,100,108,99,89,111,94,96,107,114,84,102,88,101,90,107,103,112,96,100,108,102,102,82,109,95
92,109,88,89,105,127,98,111,89,114,90,108,74,105,92,108,78,92,114,104,80,100,103,104,124,105,84,104,100,106,90,92
92,102,93,87,116,108,105,94,77,93,97,98,142,84,99,107,114,105,94,113,107,90,107,94,94,112,102,94,103,104,127,106
89,91,89,91,101,109,105,88,92,103,103,105,95,113,106,104,88,91,92,81,83,101,109,94,111,83,116,101,80,88,95,102
93,116,91,102,131,100,100,105,94,108,95,106,98,98,111,95,90,105,98,115,90,93,88,99,110,111,101,95,97,93,90,96
82,86,108,87,113,110,73,104,78,88,91,109,81,103,103,102,96,108,99,110,106,106,91,104,83,89,111,103,116,117,113,97
94,79,101,105,100,121,118,112,96,99,96,103,112,94,99,116,89,108,90,96,99,113,111,95,105,104,88,115,83,80,107,115
82,128,102,126,88,108,108,100,87,106,101,106,95,105,79,81,101,104,121,90,79,94,109,107,118,95,104,112,87,115,86,93
113,117,91,113,93,89,122,113,95,95,121,97,102,97,106,107,77,97,98,93,99,96,94,84,94,116,90,103,98,120,105,100
90,108,90,102,126,99,86,114,105,102,91,88,116,101,94,95,93,115,91,78,91,95,96,111,104,99,86,94,101,74,114,99
96,101,85,95,112,97,106,82,97,75,78,114,95,103,73,112,102,103,111,74,112,96,112,78,80,109,104,120,119,121,67,95
100,102,98,84,107,97,105,84,98,103,109,87,83,107,92,80,90,92,89,88,97,95,95,75,103,109,106,89,122,93,101,106
105,100,88,108,113,99,104,96,90,125,102,81,82,104,109,97,97,84,110,120,86,104,87,100,102,76,93,103,81,116,111,105
99,111,95,91,94,96,105,87,95,98,98,102,85,108,90,109,94,115,99,107,93,104,125,99,94,105,70,101,96,90,112,90
75,86,106,79,103,97,103,124,95,98,89,92,99,102,114,99,93,118,92,94,73,90,114,93,118,104,117,83,115,103,97,122
77,110,91,102,100,89,91,93,94,93,92,104,86,105,90,125,76,78,87,113,96,83,97,108,103,109,88,95,110,96,94,92
98,110,98,124,104,98,103,94,93,114,104,115,105,74,116,98,94,86,92,111,87,74,92,104,102,107,90,94,111,107,109,116
91,98,94,99,101,108,79,102,94,107,108,92,92,105,108,99,103,95,106,82,92,91,79,110,99,102,103,84,105,86,115,114
112,111,97,93,89,91,106,98,93,75,85,83,99,87,81,112,95,102,112,114,88,103,103,103,88,91,83,86,88,76,100,100
114,90,86,89,116,100,99,86,129,83,101,89,110,105,110,95,105,87,97,91,109,130,93,95,104,106,109,93,113,92,112,96
88,88,103,97,112,104,105,102,81,109,108,112,91,111,102,85,114,95,96,100,86,104,112,118,91,103,110,87,121,90,100,86
110,109,98,108,99,72,115,94,120,72,95,98,84,110,114,106,91,109,93,84,112,106,107,101,134,84,119,103,99,112,81,103
107,109,114,91,103,109,75,117,96,95,111,112,117,92,92,96,99,97,107,90,109,128,108,106,95,95,92,96,114,87,116,112
94,84,86,108,95,112,97,103,94,110,88,110,98,93,94,95,91,104,83,117,84,88,99,92,108,112,87,118,96,121,119,121
131,87,99,93,91,104,110,105,96,84,93,96,113,103,91,114,91,83,116,97,90,121,94,97,110,97,92,91,88,106,104,111
91,111,81,113,90,107,91,109,108,93,110,94,86,96,98,108,106,104,93,92,89,97,107,99,101,82,101,100,116,90,100,93
103,101,113,100,105,92,105,93,85,138,99,94,108,96,91,112,103,87,99,93,102,97,103,105,91,83,106,117,91,83,100,122
96,111,91,112,96,94,94,102,111,81,97,95,109,91,89,92,101,97,111,99,84,90,80,111,93,93,95,109,87,95,87,93
```

#### A.1.2 Tier-2 (`NEW6`) `L24` Distinct Counts `good_t2_vec[0..2047]`
- Sum = `227,732`, mean = `111.197266`, SD = `11.884444`, 15-way (`alpha = 0.01/15, B = 200`) MP-EB LCB = `108.321142` (Hoeffding = `102.354914`). Values:
```text
101,120,109,123,104,113,95,131,100,102,123,123,127,113,87,103,121,103,109,110,146,108,107,122,123,126,130,126,120,122,113,113
118,133,93,122,127,119,91,99,120,98,103,98,146,118,127,99,112,115,112,120,105,120,105,117,124,105,127,91,109,123,110,95
99,110,100,100,132,105,105,103,100,130,100,145,119,93,94,112,106,98,107,105,105,113,125,103,118,123,109,116,112,94,86,96
115,107,103,109,118,97,105,114,107,121,113,99,88,93,100,78,119,110,108,89,125,121,105,113,113,118,97,96,94,116,102,116
109,105,108,119,110,118,131,118,117,96,105,102,94,130,106,116,115,124,120,102,107,114,122,117,119,121,122,136,99,98,135,95
120,95,136,101,104,115,98,122,128,102,114,116,101,125,99,109,101,121,117,111,99,99,116,90,111,93,107,120,118,110,104,94
117,127,88,105,111,118,101,121,101,101,104,105,109,96,103,113,101,104,100,97,106,109,113,97,118,110,99,128,125,121,106,104
115,112,115,115,118,105,122,110,134,122,109,113,125,110,119,112,101,112,108,115,110,113,100,126,112,103,107,125,102,114,98,102
100,94,125,113,120,94,120,99,102,109,118,122,115,115,115,108,99,118,115,115,104,123,114,129,105,97,111,124,109,126,102,95
99,111,111,121,96,110,118,119,107,106,114,109,140,111,100,128,116,121,119,102,107,103,109,126,138,109,98,99,124,117,112,105
103,124,95,111,105,110,122,91,107,97,120,114,103,115,108,117,114,95,107,103,86,94,113,119,109,114,98,107,96,118,126,79
122,118,111,116,136,108,120,118,120,112,132,129,103,117,114,98,119,104,112,118,99,101,114,120,112,104,98,119,128,111,113,94
123,103,116,116,118,114,129,107,93,100,104,104,118,107,115,100,108,105,119,86,136,109,97,110,87,108,116,108,106,120,113,112
95,102,108,106,122,123,134,110,132,118,111,131,96,109,100,120,107,111,136,122,130,108,132,97,106,128,102,98,96,103,104,107
112,113,111,86,131,126,111,115,106,106,129,88,107,116,114,105,99,104,115,97,98,120,99,104,107,108,128,114,116,87,109,125
132,106,118,123,111,100,114,110,118,95,114,133,113,121,107,85,127,116,113,115,97,109,93,101,108,121,119,104,102,114,111,124
108,110,148,98,112,104,115,104,105,115,113,120,102,98,88,106,112,99,110,105,104,111,99,123,109,122,106,120,108,119,130,105
127,82,96,101,114,106,94,96,120,126,116,132,96,113,125,122,117,128,122,95,109,113,110,121,115,108,108,111,129,113,99,105
116,105,102,114,104,103,100,114,97,124,106,103,108,134,106,95,128,115,99,90,123,103,109,126,99,116,93,95,108,107,116,121
116,122,111,108,148,113,106,112,121,125,112,100,137,102,109,102,133,89,123,104,143,118,95,109,120,111,104,123,117,103,146,111
105,128,104,107,89,122,116,99,134,102,85,84,111,115,115,120,93,111,117,121,83,111,128,113,103,112,138,136,118,107,134,118
99,130,132,127,129,121,127,109,120,94,104,106,100,109,117,108,107,100,105,115,114,106,121,118,102,115,93,100,105,115,118,118
106,115,102,134,104,94,99,108,118,99,129,101,78,112,110,106,120,91,102,115,104,140,98,102,112,109,120,109,102,99,102,121
123,94,109,100,104,104,111,109,125,100,126,113,93,150,95,103,134,135,97,111,129,103,126,114,116,123,120,94,123,98,121,113
123,109,109,122,117,113,102,104,109,119,124,140,107,134,99,100,109,96,117,121,120,118,132,97,102,128,108,106,115,105,120,131
109,134,119,143,116,99,87,124,113,137,104,107,116,112,104,104,116,112,110,117,106,140,107,114,94,94,123,112,133,97,103,106
136,117,126,96,123,106,106,105,119,101,87,97,124,115,110,108,127,110,115,110,108,104,114,115,100,126,123,118,115,130,94,125
119,100,112,116,109,118,105,114,95,112,110,89,133,125,116,111,124,138,107,101,123,92,115,105,121,108,101,117,96,94,112,134
110,118,94,120,115,108,102,133,150,107,109,120,105,116,117,97,117,113,95,110,92,91,118,114,109,108,98,92,119,112,115,118
87,106,120,95,113,100,96,115,107,123,135,108,105,104,126,125,111,99,104,111,100,137,116,93,120,117,97,86,101,115,116,138
102,111,113,113,103,114,115,100,120,108,144,99,94,100,105,119,127,110,114,111,112,107,123,113,96,111,135,119,114,90,129,111
120,95,100,137,108,139,134,111,115,122,111,139,104,95,111,114,108,111,120,105,99,113,107,114,112,87,95,141,114,124,112,113
129,99,129,84,109,107,79,116,98,95,110,104,107,98,96,128,126,112,120,116,94,118,117,111,114,111,112,100,144,104,113,136
125,111,111,129,110,117,102,111,96,114,110,99,113,124,125,88,112,106,112,112,111,105,108,123,127,106,96,114,109,105,104,119
119,125,121,116,107,116,106,95,126,122,116,131,95,133,102,121,107,96,97,113,103,122,121,111,106,115,106,96,115,109,98,134
118,112,93,97,106,112,126,114,110,116,128,123,102,90,107,126,97,112,133,115,137,107,117,126,107,119,113,104,103,120,112,98
101,114,118,95,75,142,115,122,133,122,120,112,117,121,122,118,127,107,110,115,116,113,109,98,117,119,111,120,100,104,127,110
79,106,120,120,100,103,103,116,109,108,96,123,112,111,114,110,116,102,108,111,115,101,116,125,119,95,102,100,95,128,111,117
113,115,113,97,129,121,97,112,110,83,108,110,88,116,124,99,126,88,121,119,127,126,109,111,111,103,106,97,110,115,108,106
127,136,92,101,119,109,121,121,119,118,105,112,98,113,122,118,107,91,102,109,120,119,122,108,93,108,124,99,102,113,104,114
90,122,145,113,122,107,136,116,108,113,104,121,98,101,117,135,93,101,112,107,108,119,125,109,106,122,106,112,111,133,106,129
114,104,97,122,128,101,103,106,109,129,109,128,124,106,115,109,134,109,105,131,115,94,105,111,106,104,122,124,119,131,94,105
87,102,113,111,109,117,99,94,125,107,101,104,111,106,108,101,102,98,121,84,107,114,115,102,115,104,84,93,101,114,106,167
100,83,108,126,121,111,86,103,126,108,108,114,107,112,113,119,122,88,124,107,130,102,120,112,116,122,100,102,109,128,118,105
119,114,106,93,101,115,109,106,110,118,101,114,121,108,108,139,113,127,95,97,100,135,100,108,104,108,98,127,103,87,125,120
98,116,104,111,125,117,112,112,111,112,124,121,104,96,119,117,100,102,122,92,106,103,109,98,100,113,125,122,140,98,112,112
132,122,111,107,123,111,113,92,108,120,101,130,104,109,111,114,93,123,117,111,104,99,122,86,119,132,129,115,103,133,123,127
119,106,108,107,94,128,105,123,92,96,104,122,109,104,107,112,116,115,101,103,95,115,110,92,115,119,101,127,93,120,114,113
105,109,105,108,103,128,113,128,99,118,103,130,116,113,125,105,109,116,102,112,128,120,103,119,103,127,114,113,115,133,109,109
124,124,102,120,103,105,108,117,129,112,119,116,108,124,111,117,99,102,111,120,119,103,109,117,116,117,119,122,103,136,107,117
130,92,104,120,98,106,112,140,120,93,97,125,125,93,106,102,96,131,115,105,88,82,105,106,97,105,92,99,99,114,128,122
96,122,114,112,114,94,109,127,120,103,105,112,108,101,96,108,121,102,111,117,113,122,122,91,113,123,101,112,127,114,117,114
103,112,109,94,107,122,108,103,103,108,119,124,108,112,98,103,126,132,120,107,103,108,101,133,108,113,89,121,113,83,107,97
115,106,101,121,100,122,100,115,120,108,96,109,117,133,126,103,108,82,132,116,125,115,113,114,111,106,79,112,125,113,114,108
112,124,99,113,129,107,107,124,89,105,106,102,104,128,113,99,115,112,108,121,118,116,105,117,110,105,108,110,126,110,132,99
106,116,116,109,109,102,111,110,111,110,105,117,108,104,117,96,96,88,95,104,123,132,118,125,103,108,108,104,88,119,98,101
108,126,119,109,134,117,114,112,125,93,109,105,121,102,97,102,116,105,95,120,100,114,124,115,125,101,98,106,95,124,123,124
101,108,125,114,111,113,97,94,97,94,123,108,95,129,137,109,119,109,106,107,97,119,99,104,103,107,103,108,97,109,105,115
101,128,109,116,103,125,100,133,88,103,105,122,92,112,87,97,103,102,99,92,105,97,153,117,110,109,103,124,91,113,119,134
130,114,121,119,116,89,107,100,118,123,109,113,111,93,109,107,114,108,130,116,121,124,124,115,104,117,119,103,101,126,100,101
101,115,106,111,113,105,122,114,118,119,110,121,100,105,123,117,146,117,85,105,131,104,129,91,102,100,96,108,131,78,108,112
134,108,113,101,104,111,117,90,127,98,92,132,119,109,128,122,122,105,126,124,105,121,101,120,109,121,128,125,116,123,116,87
101,112,126,104,88,117,119,112,108,102,125,133,118,113,136,97,125,111,132,108,111,104,114,92,110,107,100,84,115,103,133,96
118,111,115,94,115,114,101,88,116,109,113,100,102,124,128,113,134,107,104,148,91,97,96,118,103,87,121,90,119,96,110,128
```

### A.2 `2,048`-Replicate Single-Shot + Rotation 7-Carrier SMC Summary (`seed1 = 803a4a3c5191ac43c2490672ad6e907e`, Deterministic Binary-Power Clip `2^-72` / `2^-73`)

All `13` `(tid, mode)` evaluations ran single-shot `n_part = 512`, `2^18` forward draws/carrier-mode/rep, `2,048` independent reps (`0` missing, `0` extinct, `0` verification failures, `0/2,048` clipped across all 13 modes). Canonical `2,048`-entry floating-point stream hashes (`sha16`) and 15-way MP-EB LCBs match Table 6.3 verbatim:
```text
tid0_m0: n=2048 colls=202583 B=2^-72 clip=0 mean_log2=-74.318283 min_log2=-76.5236 max_log2=-73.1695 sd_rel=0.2814 mp15_log2=-74.423603 hoef15_log2=-74.677664 sha16=25b86a21bb1cb162
tid0_m1: n=2048 colls=202882 B=2^-72 clip=0 mean_log2=-74.313944 min_log2=-75.9516 max_log2=-73.1079 sd_rel=0.2795 mp15_log2=-74.418781 hoef15_log2=-74.672099 sha16=5037cdfe6724f941
tid0_m2: n=2048 colls=202151 B=2^-72 clip=0 mean_log2=-74.309952 min_log2=-75.9665 max_log2=-72.7793 sd_rel=0.2951 mp15_log2=-74.416742 hoef15_log2=-74.666985 sha16=47acfa64f67baf8c
tid1_m0: n=2048 colls=202181 B=2^-72 clip=0 mean_log2=-74.3302 min_log2=-75.8349 max_log2=-72.9564 sd_rel=0.2847 mp15_log2=-74.436551 hoef15_log2=-74.69297 sha16=5e941287053ee000
tid1_m1: n=2048 colls=202682 B=2^-72 clip=0 mean_log2=-74.308386 min_log2=-76.2243 max_log2=-73.089 sd_rel=0.2904 mp15_log2=-74.414454 hoef15_log2=-74.66498 sha16=9c3c8fe7e8f129e9
tid1_m2: n=2048 colls=203114 B=2^-72 clip=0 mean_log2=-74.316282 min_log2=-75.8319 max_log2=-72.9611 sd_rel=0.2914 mp15_log2=-74.422873 hoef15_log2=-74.675097 sha16=8b34e8b51c830285
tid9_m3: n=2048 colls=202569 B=2^-72 clip=0 mean_log2=-74.312192 min_log2=-76.0661 max_log2=-72.994 sd_rel=0.2876 mp15_log2=-74.418061 hoef15_log2=-74.669855 sha16=86d4a5180234761a
tid2_m0: n=2048 colls=106793 B=2^-73 clip=0 mean_log2=-75.250563 min_log2=-77.4424 max_log2=-73.86 sd_rel=0.3554 mp15_log2=-75.362807 hoef15_log2=-75.591351 sha16=2917b99654c688d6
tid2_m1: n=2048 colls=107653 B=2^-73 clip=0 mean_log2=-75.223115 min_log2=-78.6373 max_log2=-73.6715 sd_rel=0.3511 mp15_log2=-75.333502 hoef15_log2=-75.556676 sha16=a8b39c38ba8e3e9a
tid2_m2: n=2048 colls=107576 B=2^-73 clip=0 mean_log2=-75.245392 min_log2=-78.1547 max_log2=-73.9812 sd_rel=0.3467 mp15_log2=-75.356201 hoef15_log2=-75.584805 sha16=92807a38b39b5aff
tid3_m0: n=2048 colls=108108 B=2^-73 clip=0 mean_log2=-75.218126 min_log2=-77.8806 max_log2=-73.9202 sd_rel=0.3479 mp15_log2=-75.327843 hoef15_log2=-75.550393 sha16=3b1a61cfa0bb7f12
tid3_m1: n=2048 colls=108009 B=2^-73 clip=0 mean_log2=-75.221674 min_log2=-78.0821 max_log2=-73.9292 sd_rel=0.3508 mp15_log2=-75.331944 hoef15_log2=-75.554861 sha16=4ecb86b71375c3f2
tid3_m2: n=2048 colls=106856 B=2^-73 clip=0 mean_log2=-75.238131 min_log2=-78.0985 max_log2=-73.6466 sd_rel=0.3556 mp15_log2=-75.349824 hoef15_log2=-75.575624 sha16=badf2a8e69b50f2f
```

## Appendix G. Credited Base `8f0b8121`, Narrow-Condition Pricing (`branch_if = 192`), and Complete Elimination of `G.S2`

G.0 Lineage. This entry (`pkg_r39_coop8f0b_v5b`, **`time_log2 = 86.254330514798`**) is a direct credited derivative of `8f0b8121` (`86.810376234589`) via `v4` (`86.496532086235`), stacking `W5-1` (`L24`), `W5-2` (`extract_y_u14_bs_v5`), `P_CAL`, 15-way DF MP-EB bounds (`96.5/108.3`, `2^{-74.4366}/2^{-75.3629}`), and cross-CV `i.i.d.` + `H7` same-CV Theorem 4 for **`-0.556046` bits** vs `8f0b8121`.

G.BR Branch price. Identical to `8f0b8121`: narrow branches/joins at `192`; outer `G_WIN + 1` and `P0b` `uorder256` at `1,532`:
- online `owr_cbranch256` (`1,532`): `G_WIN + 1`;
- online `online_branch_if` (`192`): `G_WIN * 29,292,847 + 1`;
- online `online_join_branch` (`192`): `G_WIN * 13,749,788`;
- `P0b`: `17 * 2^{78} + 2` in `preproc_p0b_branch_if` (`192`) and `18 * 2^{78} - 5` in `preproc_p0b_ctrl_u256` (`1,532`).

G.BR.1 Per-site argument. Every Section 5.1b row has `net_compares >= cbranch256`:

| Row (Section 5.1b) | Branches | Net 1-bit compares | Joins | Note / price |
| --- | ---: | ---: | ---: | --- |
| `S0_cv_setup` | `27` | `29` | `25` | all `192` |
| `S0_win_exit_abort` | `39` | `41` | `0` | all `192` |
| `S1_cv_fast` | `6` | `10` | `0` | all `192` |
| `S1_cv_slow_extra` | `6` | `6` | `5` | all `192` |
| `S2_pf_1w` | `3` | `3` | `1` | all `192` |
| `S2_pf_2w` | `4` | `4` | `1` | all `192` |
| `S2_pf_b18` | `6` | `6` | `1` | all `192` |
| `S3_bm1_fb` | `2` | `2` | `0` | all `192` |
| `S4_bm2_swar23x11` | `2` | `2` | `0` | all `192` |
| `S4b_swar_enter` | `2` | `2` | `0` | all `192` |
| `S5_slot_u4_bp_slp` | `3` | `3` | `0` | all `192` |
| `S7_claw_s2_setup` | `8` | `10` | `4` | all `192` |
| `S8_S9_fused4_F1` | `42` | `42` | `37` | all `192` |
| `S8_S9_fused4_F2a` | `41` | `41` | `36` | all `192` |
| `S8_S9_fused4_F2b` | `40` | `40` | `35` | all `192` |
| `S8_S9_fused4_F3` | `44` | `44` | `39` | all `192` |
| `S8_S9_fused4_F4a` | `43` | `43` | `38` | all `192` |
| `S8_S9_fused4_F4b` | `42` | `42` | `37` | all `192` |
| `S8_S9_fused4_SLOW_C1A` | `37` | `37` | `32` | all `192` |
| `S8_S9_fused4_SLOW_C2` | `48` | `48` | `43` | all `192` |
| `S8_S9_fused4_SLOW_V` | `26` | `26` | `21` | all `192` |
| `S10_s2_y_f10` | `10` | `10` | `3` | all `192` |
| `S10b_a3_sz8` | `18` | `18` | `1` | all `192` |
| `S10b_a3_sz16` | `34` | `34` | `1` | all `192` |
| `S12_f10_dedup_f8` | `4` | `213` | `0` | all `192` |
| `S13_good_pair_verify` | `16` | `41` | `1` | all `192` |

G.BR.2 & G.S2 Zero Runtime Dispatch (`WBR = 0, WJN = 0`, `0` `online_s2cat_*`). `B_win = 64,038,806,698`, `B_total = 5,451,672,617,094,897,031,243,190,229,007`, **`time_log2 = 86.254330514798`**.

G.1 Key coordinates: `G_WIN = 83,946,990,175,166,539,876`, `mu_t1_LB = 96.5`, `mu_t2_LB = 108.3`, `p_tail_T1_LB = 2^{-74.4366}`, `p_tail_T2_LB = 2^{-75.3629}`, `success_probability >= 0.394891 >= 0.39`, `B_preproc = 75,807,219,123,370,423,804,169,231,362` (`preprocessing_log2 = 80.086111`), `nonuniform_advice_log2_bytes = 9`, `memory_log2_bytes = 20`, H1, H2, H4, H5, H6, H7.

G.3 Checker. Standalone stdlib Python 3 verification script:

```python
# Appendix G.3 checker for pkg_r39_coop8f0b_v5b
import json, os, re, sys
from decimal import Decimal, ROUND_CEILING, localcontext
C = sys.argv[1] if len(sys.argv) > 1 else '.'
R = sys.argv[2] if len(sys.argv) > 2 else os.path.join(C, '..', '..', '..')
rd = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
led = rd(C, 'gate-ledger.json')
caps = rd(R, 'scoring-policies', 'hashsmash-operation-gate-caps-v7.json')
owr = {i['id']: i['gate_cap'] for i in rd(R, 'cost-models', 'collision-gates-v2.json')['legacy_conversions']['collision-frontier-v5-k6375-v1']['covered_primitives']}
ctl = caps['wasm']['control']
BR, WB = ctl['branch_if'], owr['conditional-branch256']
assert BR == ctl['branch'] == ctl['return'] == 192 and WB == 1532
G, P, N, D = 83946990175166539876, 1 << 78, 67133, 59073
def ev(e):
    o = e['op']
    if o == 'literal': return int(e['value'])
    if o == 'ceil_power_of_two': return 1 << int(e['exponent'])
    a = [ev(x) for x in e['args']]
    if o == 'add': return sum(a)
    if o == 'subtract': assert a[0] >= a[1]; return a[0] - a[1]
    r = 1
    for x in a: r *= x
    return r
JOIN = {'S0_cv_setup': 25, 'S1_cv_slow_extra': 5, 'S2_pf_1w': 1, 'S2_pf_2w': 1, 'S2_pf_b18': 1, 'S7_claw_s2_setup': 4, 'S8_S9_fused4_F1': 37, 'S8_S9_fused4_F3': 39, 'S10b_a3_sz8': 1, 'S10b_a3_sz16': 1, 'S13_good_pair_verify': 1, 'S8_S9_fused4_F2a': 36, 'S8_S9_fused4_F2b': 35, 'S8_S9_fused4_F4a': 38, 'S8_S9_fused4_F4b': 37, 'S8_S9_fused4_SLOW_C1A': 32, 'S8_S9_fused4_SLOW_C2': 43, 'S8_S9_fused4_SLOW_V': 21, 'S10_s2_y_f10': 3}
OPS = {'add':'add','sub':'subtract','and':'and','or':'or','xor':'xor','ucomp':'unsigned_compare','select':'select','ctz':'ctz','equal':'equal','not_equal':'not_equal'}
O256 = {'and256':'and256','or256':'or256','xor256':'xor256','not_equal256':'not-equal256','load256':'one-word-load256','store256':'one-word-store256','rand256':'independent-uniform-random256'}
def cap(p):
    if p == 'cbranch256': return BR
    if p in O256: return owr[O256[p]]
    op, w = re.fullmatch(r'([a-z_]+?)(\d+)', p).groups()
    return caps['integer_caps_by_width'][w][OPS[op]]
CMP = ('ucomp32','ucomp64','equal1','equal32','not_equal32','not_equal64','not_equal256')
L = open(os.path.join(C, 'proof.md'), encoding='utf-8').read().splitlines()
nb = nw = nj = bw = 0; seen = set()
for n in range(2174, 2200):
    f = [x.strip() for x in L[n - 1].strip().strip('|').split('|')]
    name, m = f[0].strip('`'), int(f[1].strip('`').replace(',', ''))
    ops = {k: int(v) for k, v in re.findall(r'`(\w+)`:(\d+)', f[2])}
    br = ops.get('cbranch256', 0)
    net = sum(ops.get(k, 0) for k in CMP) - ops.get('load256', 0) - ops.get('store256', 0)
    assert net >= br and ops.get('not_equal256', 0) == 0
    nb += m * br; nj += m * JOIN.get(name, 0)
    bw += m * (sum(cap(k) * v for k, v in ops.items()) + JOIN.get(name, 0) * ctl['branch'])
    seen.add(name)
assert set(JOIN) <= seen and len(seen) == 26
bw += 26128 * N
assert nb == 29292847 and nw == 0 and nj == 13749788 and bw == 64038806698
B = 0
for c in led['categories']:
    assert not c['id'].startswith('online_s2cat_') and c['id'] not in ('int64_add', 'int64_ucomp', 'owr_not_equal256')
    cp = c['cap']; v = owr[cp['name']] if cp['table'] == 'old_word_ram_primitive_caps' else caps[cp['table']][str(cp['width'])][cp['name']]
    assert v == cp['value']; B += ev(c['count']) * v
B += ev(led['target_compressions']['count']) * N
dc = {d['id']: ev(d['gate_count']) for d in led['direct_gate_components']}
assert dc == {'online_branch_if': (G * nb + 1) * BR, 'online_join_branch': G * nj * ctl['branch'], 'preproc_p0b_branch_if': (17 * P + 2) * BR}
B += sum(dc.values())
assert B == 5451672617094897031243190229007
with localcontext() as x:
    x.prec = 128
    t = format(((Decimal(B) / D).ln() / Decimal(2).ln()).quantize(Decimal('1e-12'), rounding=ROUND_CEILING), '.12f')
assert t == '86.254330514798' == led['totals']['time_log2'] and str(B) == led['totals']['absolute_gate_work_bound']
print('G.3 CHECK OK', 'B', B, 'time_log2', t, 'B_win', bw, 'branches/window', nb, 'wide', nw, 'joins', nj, 's2cat_gates', 0)
```

G.ADV Startup advice access and coverage. This section closes the coverage gap that rejected our `903dd3b5` ("Startup advice access is omitted"), as `3ae1957a` did for `2f959905`. `e7f04bdc` declares the core, the derived scalars and the program tables as compile-time constants (L1304-L1312), and it says that the runtime loads the 56-byte `id=351` advice and checks it (L217). No ledger category counted those loads, their address supply, alignment or extraction. This entry charges them explicitly, once per run, with the lowering below. Every step is priced at a published cap for the width the program uses. Nothing is free beyond the published zero-gate caps (`load-immediate256`, `one-word-load256`, `one-word-store256`, fixed wiring and register moves, all `0`).

Read set and its bound. The advice fields live in one RO block of at most `64` words, written once by `ro_init` from the compile-time immediates. Startup A is straight-line code with one `adv_read` per named register, so no field is read twice. That gives at most `64 x 8 = 512` 32-bit field reads from `ADV_BASE`, whatever the block holds. With the `64` checked stores, that makes `576` checked accesses in all. `e7f04bdc` has no per-run register preload after `P3`: the online `CosetSched` reads are `load256_latched` calls already charged in the `S3` and `S4` rows (L355, L362).

Field map (every startup-loaded register and its source). The block holds:
- the `56 B` `id=351` core: `A4..A7`, `E8..E11`, `W12..W15`, `G16`, `G17` (`14` words; L59-L60, L1305-L1306). These are the `P0b` registers `a4..a7`, `e8` and `m12..m15`, the `P1`/`P2` constants (L220, L224, L246, L251, L2106, L2111) and the online constants of `S10b`, `S12` and `S13` (L424, L426, L433-L434, L2068-L2071);
- the `92 B` witness: `CV_351[0..7]`, `W0..W11` of the core-carrying message and `E5..E7` of `id=351` (`23` words). These are the `P0b` registers `e5..e7`, `m0..m2` and `m9..m11` (L196-L205), and the startup check's `CV_351` and 16-word message (L217);
- the `144 B` Table-10 constants `DELTA[8..15]`, `dA[8..18]`, `dE[8..18]`, `E8_L2`, `E9_L2` and `L2_E_BASE` (L160-L161; `36` words). `DELTA` is also used in `S13` (L2071).

`56 + 92 + 144 = 292 B <= 512 B`, so `nonuniform_advice_log2_bytes = 9` holds (L20 is restated to include the witness). The 7-carrier specs are analysis-only and are not read by `P0..P4` (L20, L72); L142 reserves RO space for them among its `1,024 B` of RO constants, and that reservation is left unused (not read, over-allocated). The Table-10 masks `(A_FM, A_FV, A_XV, E_FM, E_FV, E_XV)[8..18]` of L161 are not runtime advice: only `P0a`, the offline constructor whose output is the advice, reads them, and no phase after `P0a` uses them. They are constants of `P0a`'s code:
- immediates in the unrolled lines L2029 (`for unrolled r in 10..13`) and L2036-L2039 (`for unrolled i in 0..3`, index `14+i`);
- at L2059 (inside the non-unrolled `for r = 8 .. 17` of L2058), reads from a `264 B` constant table (`6 x 11` words) in the code allowance of L142. Those reads are counted in `recover_and_verify_core`'s literal bound (G.ADV.1) inside the `4,096` ops that L172-L173 meter per frame in `p0a_ops`, under `CAP_P0a`.

L159 is restated accordingly. The runtime advice is the `292 B` of the field map. The following are compile-time immediates of the program text, not advice:
- `K39`, `FIPS_IV` and `B_2`;
- `INV_ALO_P1`, `NK11_T2_FREE`, `COSET_OFF`, `B8_FREE_BITS`, `R2_FREE24`, `M_TE_23x11` and `NLANE_BIT[8]` (L1308-L1312; L312 for the last two);
- `NB_CAP` (L240).

`COSETS` and the `CosetSched`/`K4_Q_11` tables are computed by `P2` (L254, L257, L2121). Naming: in the proof's `P0b` (L186-L207) the array `m0..m15` carries the core's `W12..W15` (the experiments' `MP_351`), and `mp = m + DELTA` (L196) is the experiments' `M_351`.

Placement. `ADV_BASE = 0x3f40`: the block occupies `0x3f40..0x3f7f` (`64` words), at the top of the unused gap `0x3d10..0x3f7f` of L142, just under `OUTBUF` (`0x3f80`). L142 places its other residents (registers, counters, RO constants, at most `1,312` words including the `16 KiB` code allowance) in the `2,888` free words. They and the code are placed outside `0x3f40..0x3f7f`; `2,888 - 64 = 2,824` words remain for them. The block is not netted against L142's `1,024 B` RO-constant budget, so non-code RAM is at most `2,048 B` above L142's subtotal. Peak memory is `<= 985,731 + 12,408 = 998,139 B < 2^{20}`, restated in place at L16, L130, L142, L143, L152 and L296, and `memory_log2_bytes = 20` is unchanged.

Derived scalars. `derive()` executes exactly `41` `u32` operations: `6 add32`, `13 sub32`, `17 xor32` and `5 and32`, which is `3,630` gates at their own caps. They are charged as `1,024` operations at `integer_caps_by_width[32].add = 154`, the largest cap among the operations `derive()` uses (add/subtract `154`; xor/and `32`; fixed rotations, shifts and `~` are `0`). This is a stated over-charge: the `1,024` ceiling and the single `add32` cap both exceed the literal work (`41` ops, exact gates `6 x 154 + 13 x 154 + 17 x 32 + 5 x 32 = 3,630`), and nothing in `startup_derive_u32` is priced below the operation it is. It returns exactly the six values that L1307 lists as compile-time constants: `G16_m_s1w14 = 0x295dcead`, `G17_m_s1w15 = 0x23f23121`, `C_base_c = 0x0c349bc6`, `e7_base = 0x535266f3`, `c_e6_base = 0xd650f489` and `C_W11 = 0xecf56143`. These are the formulas of `C_BASE`, `E7_BASE`, `C_E6_BASE` and `C_W11` at `verify_e2e_claw_kernel.py` L47-L48. It also returns the startup check's `mp8..mp12`. `P1` recomputes `e7_base` and `c_e6_base` itself (L220, under `CAP_P1`). The startup check (`15 u32`, `1` branch, `2` compressions, L217) stays where `e7f04bdc` charged it.

```text
// Startup A (once per run, before P0a): ro_init x <= 64, adv_read x <= 512, derive(), then the startup check of L217. ADV_BASE = 0x3f40.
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
  mp11 = m11 + 0x0601dcd4; mp12 = m12 + 0xffefe800;          // 5 add32: the startup check's M_351 (L196, L217); other words: register moves (0)
  t = s1(W14); G16_m_s1w14 = G16 - t;                         // 2 xor32 + 1 sub32 (s1 rotations and shift: fixed wiring)
  t = s1(W15); G17_m_s1w15 = G17 - t;                         // 2 xor32 + 1 sub32
  c = E9 - A5; c = c - A5; c = c + S0(A4); c = c - S1(E8);    // S0, S1: 2 xor32 each; 3 sub32 + 1 add32
  C_base_c = c - K39[9];                                      // 1 sub32 (= C_BASE of verify_e2e_claw_kernel.py L47)
  e = A7 - S0(A6); e7_base = e - maj(A6, A5, A4);             // S0: 2 xor32; maj: 3 and32 + 2 xor32; 2 sub32
  c_e6_base = A6 - S0(A5);                                    // 2 xor32 + 1 sub32
  w = E11 - A7; w = w - S1(E10); w = w - ch(E10, E9, E8);     // S1: 2 xor32; ch: 2 and32 + 1 xor32 (~: 0); 3 sub32
  C_W11 = w - K39[11];                                        // 1 sub32 (= C_W11 of verify_e2e_claw_kernel.py L48)
// abort is the final `return NOT_FOUND` (L1296). A run ends on exactly one of the two paths, so that return's single execution,
// already in the online count G_WIN + 2, covers it.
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

The if/else join jumps inside the offline phases (for example `P0a` L174/L179, `P2b` L2114) and the constant-index array loads counted above (for example `recover_and_verify_core`'s `A[17]`, `W[15]` reads) fall inside each step's stated spare or its cap slack: `P1` has `>= 83` ops of slack per step under `CAP_P1`, `P3` has `>= 409` under `CAP_P3`, and the `P0a` frame has about `2,600` under its metered `4,096`, so adding them does not change any phase bound.

Where a literal count exceeds `e7f04bdc`'s per-step annotation, the annotation is restated in place (G.2). The phase cap is raised only where the literal total exceeds it: `CAP_P3`, `2^{33} -> 2^{34}`.

| Phase / operation (lines) | Literal bound | Ledger entry |
| --- | --- | --- |
| Startup A: RO-block writes, advice reads, `derive()` (L142, L217, L1304-L1307, G.ADV) | `64` stores, `<= 512` reads, `41` ops charged as `1,024` | `startup_adv_*`, `startup_derive_u32` (this section) |
| Startup check: `15 u32` + 1 branch + 2 compressions (L217) | as charged | `preproc_p0b_u32_ops`, `preproc_p0b_branch_if`, `target_compressions` (L213, L215, L299) |
| `P0a` (L162-L183; helpers L2025-L2063). Every block is metered in `p0a_ops` before it runs and halts at `2^{47}`, so `P0a <= 2^{47}` if each block's literal count is at most its charge. | init `<= 20` of `64`; `e_idx` block (meter 4, `scatter_9free_L2` 18, `cell_ok_e10_13` 28, test 1, `zero_dfs_frame` 11, push 4, loop 3, final `sp > 0` exit 2) `<= 71` of `512`; frame (meter 4, pop 4, `fr.b` test 2, `recover_and_verify_core <= 1,400` (L2043-L2044 70, `r = 17..14` loop 4 x 89 = 356, checks 12 + 14 + 17 + 6, `r = 13..8` loop 6 x 47 = 282, `r = 13..12` loop 2 x 79 = 158, check 5, mask loop `r = 8..17` 10 x 35 = 350, output 56), `count_valid` call and post-check `<= 10`, best-core update `<= 32`, exit tests 4) `<= 1,500` of `4,096`; `assign` step (meter 4, `step14_17_bit_transition` 4 x 46 + 6 = 190, push test and push 7, loop 3) `<= 204` of `256`; `count_valid_a3_prefix` step (meter 7, `scatter_R2_16bit` 32, `w11` 20, `f11_tier_all8` 23, test 2, `cnt++` 1, loop 3) `<= 88` of `128` | `preproc_det_ops` (`CAP_P0a = 2^{47}` at `50,099`, the largest `integer_caps_by_width[64]` cap, above every old-word-RAM cap) |
| `P0b` invariant registers `a4..a7`, `e5..e8`, `m0..m2`, `m9..m15` (L186-L205) and the startup check's `CV_351` and 16-word message (L217) | — | fields read by `adv_read` or computed by `derive()` (G.ADV field map) |
| `P0b` register-only certification, `2^{82}` draws (L188-L216) | `e7f04bdc`'s exact counts (L212-L215) | `preproc_p0b_*` (G.P0b), `owr_rand256` (`+2^{82}`), `target_compressions` (`+2^{79}`) |
| `P1` (L219-L232): `173` ops per `idx` step (`scatter_24bits_with_R2` `48`, `a3` `1`, `w11` `10`, `f11_tier_all8` + `tier == 0` test `25`, `kap_of` `17`, `hi19` `1`, `hi19` test `4`, `kap_to_t2_idx` + `b1` `16`, `span_cnt` load `2`, `w_off` `3`, `lane` `1`, `pos == 0` block `13`, `pos < cap` test + `store_a3_2f2` + `span_cnt++` `27`, loop `3`; `+2` spare), plus `2,828` for L220-L221 | `2^{24} x 173 + 2,828 < 2^{31.44}` | `preproc_det_ops` (`CAP_P1 = 2^{32}`, unchanged) |
| `P2a` (L234-L254) | scan `2^{50} x 37 < 2^{55.21}` (`e6` 1, bit-30 test 4, `f10_ok` + branch 9, `fib` 9, low-5 test 3, `r` test 3, `cnt += w` 5, loop 3); `cnt[]` zeroing `128 x 2^{17} x 5 < 2^{26.33}`; `sidx`/`q` set-up `128 x (256 x 9 + 2,048 x 14) < 2^{22}`; `scan_best_span_16` `128 x 131,005 x 46,000 < 2^{39.5}` (per window start: copy `68 x 11`, insertion sort `<= 2,278` shifts `x 19` + `67 x 25`, sum `96`, best update `<= 152`, loop `3`) | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2b` (L255-L258; `build_p2b_q11_t2` L2101-L2130, `build_reach_dp` L2093-L2100) | per `ci`: `4,096` (`sidx`, `q`, `fi`) steps of `build_reach_dp <= 14,500` plus `2,048` `a2` steps of `<= 14,376` (`s6` 2, `d` 12, test 10, duplicate scan over `np <= 2,048` pairs `<= 14,338`, update 9, loop 3); insertion sort of `<= 2,048` pairs `< 2^{25.3}`; `<= 4` block writes `x 50,300`. Over `16` cosets: `< 2^{40.82}` | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P2` total | `< 2^{55.21} + 2^{40.82} + 2^{39.5} + 2^{26.33} + 2^{22} < 2^{55.22}` | `preproc_det_ops` (`CAP_P2 = 2^{58}`) |
| `P3` (L260-L272): `615` ops per `b_idx` step (`projB_21a_8b_from_24bit` `56`, `s0_inv` not unrolled `32 x 9 + 1 = 289`, `Y` `1`, zero-band test `3`, `buck`/`tag6`/`pack_u4` `9`, slot value `2`, `insert_slot11` `215` (address, load, store `3`; `23 x 3` slot tests; one written slot `11 x 13` with `onehot256` `10` each), insert branch `1`, `h1` + `set_bit` `16`, `h2` + `set_bit` `20`, loop `3`); init: `build_s0_inv_cols < 2^{15}`, zeroing `4 x 28,672 < 2^{16.81}` | `2^{24} x 615 + 2^{15} + 2^{16.81} < 2^{33.27}` | `preproc_det_ops` (`CAP_P3 = 2^{34}`, raised from `2^{33}`) |
| `P_CAL` (L274-L293): `256` deterministic `splitmix64` Super-Windows `cal_1_256_l24` calibrating all 24 production caps inside idle `OUTBUF` (`0x3ba0..0x3bd7`), explicitly metered (`<= 2^{38.56}` ops, `6,508,540` `compress39`) | `< 2^{38.56}` ops, `6,508,540` `compress39` | `preproc_det_ops` (`CAP_P_CAL = 2^{40}`), `target_compressions` (`CAP_P_CAL_COMP = 2^{23}`) |
| Outer loop: counter init (immediate), `G_WIN` increments, `G_WIN + 1` header compares and branches, final return (L308-L309, L1296) | as charged | `owr_add256`, `owr_uorder256`, `owr_cbranch256`, `online_branch_if` |
| Per-window counter and latch resets (L310, constant wiring); compile-time online constants (L312, L1308-L1312) | `0` | `load-immediate256 = 0` (no entry needed) |
| `S0..S13` per-site primitives, latched loads, `rand256` draws, compressions (L313-L453, Section 5.1b) | as charged | the `owr_*` and `int*` categories, `online_branch_if`, `owr_cbranch256` (`S8_S9` `hit != 0`), `target_compressions` |
| if/else join jumps (G.BR.2) | `13,749,788` per window | `online_join_branch` |
| Helper bodies of Section 4.4 (L1303-L2130), inlined in the rows that call them | as charged in those rows | the rows' categories |
| Output: `pack_8x_256b` (fixed wiring) and the 8 `store256_checked` into `OUTBUF` (L449-L450, L1370-L1369) | as charged | `S13` row: `ucomp32`, `select32`, `equal1`, branch, `owr_store256` |
| End-of-CV / end-of-window traps, `abort` and `NOT_FOUND` return (L305-L1296) | as charged | `S0_cv_setup`, `S0_win_exit_abort` rows; `online_branch_if` |
